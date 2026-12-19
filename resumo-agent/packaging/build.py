"""Build and verify a reproducible Agensi website submission. No runtime dependencies."""
import hashlib
import io
from pathlib import Path
import re
import sys
from zipfile import ZIP_STORED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "resumo-career-intelligence"
FILES = ("CHANGELOG.md", "LICENSE", "README.md", "SKILL.md", "references/assessment.md",
         "references/discovery.md", "references/reports.md", "scripts/listings.py", "scripts/resumo.py")
NAME = "resumo-agent-v1.0.0.zip"


def frontmatter(text):
    # Strict YAML subset: only three unique keys with single-line plain string values.
    header = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not header:
        raise ValueError("Missing frontmatter")
    fields = {}
    for line in header[1].splitlines():
        entry = re.fullmatch(r"(name|description|license): ([A-Za-z][A-Za-z0-9 .,/-]*)", line)
        if not entry or entry[1] in fields:
            raise ValueError("Invalid release frontmatter")
        fields[entry[1]] = entry[2]
    if (set(fields) != {"name", "description", "license"} or fields["name"] != SKILL.name
            or len(fields["description"]) > 1024 or fields["license"] != "See LICENSE"):
        raise ValueError("Metadata mismatch")


def build():
    result = io.BytesIO()
    with ZipFile(result, "w", compression=ZIP_STORED) as archive:
        for name in FILES:
            path = SKILL / name
            if path.resolve() != path or not path.is_file():
                raise ValueError("Unsafe or missing package member: " + name)
            content = path.read_text(encoding="utf-8").replace("\r\n", "\n")
            if name == "SKILL.md":
                frontmatter(content)
            if name.endswith(".md"):
                for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", content):
                    resolved = (path.parent / target).resolve().relative_to(SKILL).as_posix()
                    if resolved not in FILES:
                        raise ValueError("Unpackaged reference: " + target)
            if name.endswith(".py") and len(content.encode()) > 20_000:
                raise ValueError("Script exceeds the marketplace review guideline")
            info = ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, content.encode())
    data = result.getvalue()
    with ZipFile(io.BytesIO(data)) as archive:
        if tuple(archive.namelist()) != FILES or archive.testzip() or len(FILES) > 1000 or len(data) > 50_000_000:
            raise ValueError("Invalid website archive")
    return data


if __name__ == "__main__":
    output = ROOT / "dist"
    output.mkdir(exist_ok=True)
    data = build()
    digest = hashlib.sha256(data).hexdigest()
    (output / NAME).write_bytes(data)
    (output / (NAME + ".sha256")).write_bytes(f"{digest}  {NAME}\n".encode())
    print(f"{len(FILES)} files, {len(data)} bytes, SHA-256 {digest}")
