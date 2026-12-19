from pathlib import Path
from zipfile import ZipFile
import ast, hashlib, re, shutil, subprocess, sys, tempfile
import yaml
r = Path.cwd()
members = {"SKILL.md","LICENSE","README.md","CHANGELOG.md","scripts/resumo.py","scripts/listings.py",
           "references/assessment.md","references/discovery.md","references/reports.md"}
patterns = rb'-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----|sk-[a-zA-Z0-9]{20,}|ghp_[a-zA-Z0-9]{20,}|AKIA[0-9A-Z]{16}|/var/www/resumo|resumo\.kaila-app\.com'
for release in sorted((r/"dist").glob("*.zip")):
    with ZipFile(release) as z:
        assert set(z.namelist()) == members and len(z.infolist()) == len(members) and z.testzip() is None
        for m in z.infolist():
            raw=z.read(m)
            assert not re.search(patterns,raw)
            t=raw.decode("utf8")
            if m.filename == "SKILL.md":
                meta=yaml.safe_load(t.split("---\n",2)[1])
                assert meta["name"] == "resumo-career-intelligence" and 0<len(meta["description"])<=1024
            if m.filename.endswith(".py"):
                tree=ast.parse(t)
                imports=sorted({a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n,ast.Import) for a in n.names} |
                               {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n,ast.ImportFrom)})
                assert set(imports)<=sys.stdlib_module_names
                print(release.name, m.filename, imports)
            if release.name.endswith("1.0.1.zip"):
                assert raw==(r/"resumo-career-intelligence"/m.filename).read_bytes()
    print(release.name, release.stat().st_size, hashlib.sha256(release.read_bytes()).hexdigest())
with tempfile.TemporaryDirectory() as tmp:
    dest=Path(tmp)
    for sub in ("resumo-career-intelligence","packaging"):
        shutil.copytree(r/sub,dest/sub)
    subprocess.run([sys.executable,"-I","packaging/build.py"],cwd=dest,check=True)
    for file in (dest/"dist").iterdir():
        assert file.read_bytes()==(r/"dist"/file.name).read_bytes()
print("Independent staging rebuild identical, manifests, text files, source bytes and metadata checked.")
