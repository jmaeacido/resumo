"""Run from stdin inside the offline container described in the pre-release audit."""
from pathlib import Path
from zipfile import ZipFile
import json
import os
import subprocess
import sys
import tempfile

assert not Path("/var/www/resumo").exists()
with tempfile.TemporaryDirectory() as scratch:
    os.chdir(scratch)
    skill = Path(scratch, "resumo-career-intelligence")
    with ZipFile("/release.zip") as archive:
        assert archive.testzip() is None
        archive.extractall(skill)
    script = skill / "scripts/resumo.py"
    Path("resume.txt").write_text("Volunteer. Prepared reports in Excel.")
    Path("job.txt").write_text("Required: Excel and a CPA.")
    for args in [["resume", "resume.txt"], ["job", "resume.txt", "--job", "job.txt"]]:
        command = [sys.executable, "-I", str(script), *args]
        data = subprocess.check_output(command)
        assert data == subprocess.check_output(command)
        print(args[0], json.loads(data)["overall"])
        for fmt in ["md", "html"]:
            assert b"Executive summary" in subprocess.check_output([*command, "--format", fmt])
    data = subprocess.check_output([sys.executable, "-I", str(skill / "scripts/listings.py")],
                                   input=b'{"status":"unavailable","listings":[]}')
    assert json.loads(data)["coverage"] == "unavailable"
    print("offline archive smoke passed", sys.version.split()[0])
