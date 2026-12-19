"""Local Resumo scoring, evidence validation and report export. Python 3.9+."""
import argparse
from collections import Counter
import html
import io
import json
import math
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile
from zlib import error as CompressionError

LIMIT = 10 * 1024 * 1024
TEXT_LIMIT = 200_000
SKILLS = ("javascript typescript php laravel python java c# sql mysql postgresql mongodb html css react vue angular node express api rest graphql docker kubernetes aws azure gcp linux git ci/cd devops testing qa figma analytics excel").split() + [
    "power bi", "tableau", "seo", "crm", "salesforce", "project management", "agile", "scrum", "leadership"]
ACTIONS = "built led created improved reduced increased delivered designed managed launched optimized automated implemented developed migrated supported streamlined coordinated".split()
VAGUE = ["responsible for", "hardworking", "team player", "detail-oriented", "various tasks", "helped with"]
STOP = set("and the with for you our are that this will from have has into your their about using".split())
HEADINGS = {
    "summary": "summary|profile|objective|professional summary|career summary",
    "experience": "experience|employment|work history|professional experience",
    "education": "education|degree|university|college|bachelor|master|phd|diploma",
    "skills": "skills|technical skills|core competencies|technologies",
    "certifications": "certifications?|licenses?|accreditations?",
    "projects": "projects?|portfolio|selected work", "awards": "awards?|honors?|achievements?",
}
DISCLAIMER = "ATS readability estimates text parsing readiness. Employers use different systems. Lexical matches and numeric tokens alone cannot establish qualifications, outcomes or hiring odds."


def local_name(value):
    if not re.fullmatch(r"[\w][\w .-]{0,110}", value) or value.endswith((".", " ")):
        raise ValueError("Use a plain filename in the authorized working directory.")
    if re.fullmatch(r"CON|PRN|AUX|NUL|(?:COM|LPT)[1-9¹²³]", value.split(".", 1)[0].rstrip().upper()):
        raise ValueError("Use a regular filename rather than a reserved device name.")
    return Path(value)


def read_bytes(name):
    path = local_name(name)
    if path.is_symlink() or not path.is_file():
        raise ValueError("Input must be a regular local file.")
    with os.fdopen(os.open(path, os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0)), "rb") as f:
        info = os.fstat(f.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_size > LIMIT:
            raise ValueError("File exceeds the 10 MiB limit or is not regular.")
        data = f.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError("File exceeds the 10 MiB limit.")
    return data


def extract(name):
    data = read_bytes(name)
    suffix = Path(name).suffix.lower()
    if suffix in (".txt", ".md"):
        text = data.decode("utf-8-sig")
    elif suffix == ".docx":
        with ZipFile(io.BytesIO(data)) as archive:
            parts = [p for p in archive.infolist() if p.filename == "word/document.xml"]
            if len(parts) != 1 or parts[0].file_size > 2_000_000:
                raise ValueError("DOCX body missing, ambiguous or too large.")
            xml = archive.read(parts[0]).decode("utf-8-sig")
            if "<!DOCTYPE" in xml or "<!ENTITY" in xml or "\x00" in xml:
                raise ValueError("Unsupported XML declaration in DOCX.")
            root = ET.fromstring(xml)
            ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
            if root.tag != ns + "document":
                raise ValueError("Invalid Word document.")
            tokens = {ns + "p": "\n", ns + "tab": "\t", ns + "br": "\n"}
            text = "".join((n.text or "") if n.tag == ns + "t" else tokens.get(n.tag, "")
                           for n in root.iter())
    elif suffix == ".pdf":
        if not data.startswith(b"%PDF-") or not shutil.which("pdftotext"):
            raise ValueError("Provide a text PDF and local pdftotext, or supply extracted text.")
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp, "resume.txt")
            run = subprocess.run(["pdftotext", "-enc", "UTF-8", "-", str(target)], input=data,
                                 stderr=subprocess.DEVNULL, timeout=20, check=False)
            if run.returncode or not target.exists() or target.stat().st_size > TEXT_LIMIT * 4:
                raise ValueError("PDF extraction failed or exceeded the text limit.")
            text = target.read_text(encoding="utf-8").replace("\f", "\n")
    else:
        raise ValueError("Supported sources are TXT, MD, DOCX and text PDF.")
    text = text.strip()
    if not text or len(text) > TEXT_LIMIT or re.search(r"[\x00-\x08\x0b\x0e-\x1f]", text):
        raise ValueError("Provide readable nonempty text up to 200,000 characters. Scans need local OCR.")
    return text


def hits(lower, terms):
    return [term for term in terms if term in lower]


def keywords(text):
    words = re.findall(r"[a-z][a-z+#./-]{2,}", text.lower(), re.ASCII)
    return [w for w, _ in Counter(w for w in words if w not in STOP).most_common(35)]


def rounded(value):
    return min(100, max(0, math.floor(value + 0.5)))


def category(weight, raw, evidence):
    return {"weight": weight, "score": rounded(raw), "evidence": evidence}


def assess(resume, job="", title=""):
    lower = resume.lower()
    email = bool(re.search(r"\b[\w.%+-]+@[\w.-]+\.[a-z]{2,}\b", lower, re.ASCII))
    phone = bool(re.search(r"\+?\d[\d\s().-]{7,}", resume, re.ASCII))
    linkedin = "linkedin.com/in/" in lower
    sections = {"contact": email or phone or linkedin}
    sections.update({k: bool(re.search(r"\b(?:" + pattern + r")\b", lower, re.ASCII))
                     for k, pattern in HEADINGS.items()})
    count = sum(sections.values())
    bullets = len(re.findall(r"(?:^|\n)\s*[-*•]", resume))
    nums = len(re.findall(r"\b\d+[%+]?|\$[\d,.]+", resume))
    words = len(re.findall(r"\b\w+\b", resume))
    sentences = max(1, len(re.findall(r"[.!?](?:\s|$)", resume)))
    long = sum(len(line.strip()) > 140 for line in resume.splitlines())
    acts = len(hits(lower, ACTIONS))
    vague = len(hits(lower, VAGUE))
    skills = hits(lower, SKILLS)
    complex_layout = bool(re.search(r"\|.{2,}\||\t{2,}|_{4,}|={4,}", resume))
    density = min(1, (nums + acts) / (max(4, bullets * 1.7) if bullets else 10))
    fit = 12 if 320 <= words <= 900 else (-18 if words < 180 else -8)
    contact = email * 35 + phone * 25 + linkedin * 20 + sections["contact"] * 20
    spaces = len(re.findall(r" {3,}", resume))
    typos = len(hits(lower, ["teh", "recieve", "managment", "experiance"]))
    structure = f"{count}/8 section signals, {bullets} bullets, {long} long lines, complex layout signal {complex_layout}"
    ats = category(20, 58 + count*4 + 10*(bullets >= 5) + min(12, contact/8) - 16*complex_layout - min(12, long*2),
                   f"{structure}, contact signal {contact}/100")
    scores = {
        "ATS Readability": ats,
        "Resume Completeness": category(15, count/8*100*.78 + contact*.22, f"{count}/8 sections. Email {email}, phone {phone}, LinkedIn {linkedin}"),
        "Content Quality": category(20, 54 + min(acts*4, 24) - vague*9 + fit + min(10, sentences), f"{acts} distinct action terms, {vague} vague phrases, {words} words, {sentences} sentence units"),
        "Experience Impact": category(20, 42 + min(nums*9, 36) + min(acts*3, 18) + density*18, f"{nums} numeric tokens, {acts} action terms, {bullets} bullets"),
        "Skills Clarity": category(10, 42 + min(len(skills)*7, 35) + sections["skills"]*17 + (len(skills) >= 8)*8, f"{len(skills)} vocabulary hits, skills heading signal {sections['skills']}"),
        "Grammar & Tone": category(10, 90 - spaces*4 - typos*8 - min(10, long), f"{spaces} spacing runs, {typos} spelling flags, {long} long lines"),
        "Formatting": category(5, 66 + min(bullets*2, 18) + fit - complex_layout*16 - min(10, long*2), f"{structure}, {words} words"),
    }
    gaps = []
    if job:
        job_skills = hits(job.lower(), SKILLS)
        matched = hits(lower, job_skills)
        terms = keywords(job)
        found = hits(lower, terms)
        roles = len(hits(lower, keywords(title + " " + job)[:12]))
        coverage = len(found)/len(terms) if terms else .6
        skill_ratio = len(matched)/len(job_skills) if job_skills else min(.75, len(skills)/10)
        exp = len(hits(lower, ["developed", "managed", "led", "implemented", "supported"]))
        edu = len(hits(lower, ["degree", "certified", "certification"]))
        title_hit = bool(title and title != "0" and title.lower() in lower)
        gaps = list(dict.fromkeys([s for s in job_skills if s not in matched] +
                                  [w for w in terms if w not in found][:14]))[:18]
        scores = {
            "Skills Match": category(30, skill_ratio*82 + min(len(skills),8)*2.2, f"{len(matched)}/{len(job_skills)} job vocabulary hits, {len(skills)} resume terms"),
            "Experience Relevance": category(25, 45 + roles*5 + exp*4, f"{roles} role terms and {exp} action terms"),
            "Keyword Match": category(15, coverage*88 + min(roles,6)*2, f"{len(found)}/{len(terms)} keywords and {roles} role terms"),
            "ATS Readability": dict(ats, weight=10),
            "Education & Certification": category(10, 50 + sections["education"]*25 + sections["certifications"]*20 + edu*5, f"Education signal {sections['education']}, certification signal {sections['certifications']}, {edu} credential terms"),
            "Tailoring Quality": category(10, 36 + len(matched)*6 + roles*4 + len(found)*1.4 + title_hit*10, f"{len(matched)} skill hits, {roles} role hits, {len(found)} keywords, title signal {title_hit}"),
        }
    overall = rounded(sum(v["score"]*v["weight"] for v in scores.values())/100)
    order = sorted(scores, key=lambda k: scores[k]["score"])
    return {"mode": "job" if job else "resume", "overall": overall, "categories": scores,
            "sections_detected": [s for s in sections if sections[s]], "keyword_gaps": gaps,
            "summary": f"Weighted {'job alignment' if job else 'resume quality'} score {overall}/100. Review {order[0]} first.",
            "strengths": [f"Highest category: {order[-1]} ({scores[order[-1]]['score']}/100)."],
            "weaknesses": [f"Lowest category: {order[0]} ({scores[order[0]]['score']}/100)."],
            "recommendations": [f"Check {k} against the source evidence: {scores[k]['evidence']}." for k in order[:2]],
            "findings": [], "disclaimer": DISCLAIMER}


def findings(name, resume, job):
    if not name.lower().endswith(".json"):
        raise ValueError("Review file must be JSON.")
    data = json.loads(read_bytes(name))
    if not isinstance(data, list) or len(data) > 100:
        raise ValueError("Supply a review array of up to 100 findings.")
    allowed = {"strength", "weakness", "recommendation", "optimization", "requirement"}
    for item in data:
        if not isinstance(item, dict) or set(item) != {"kind", "priority", "status", "text", "resume_quote", "job_quote"}:
            raise ValueError("Invalid finding fields.")
        if any(not isinstance(v, str) or len(v) > 700 or v != v.strip() or any(ord(c) < 32 for c in v)
               for v in item.values()):
            raise ValueError("Use short single-line strings in review fields.")
        kind, rq, jq = item["kind"], item["resume_quote"], item["job_quote"]
        status = item["status"]
        if kind not in allowed or not item["text"] or item["priority"] not in ("high", "medium", "low"):
            raise ValueError("Invalid finding kind, text or priority.")
        if kind == "requirement":
            if not jq or status not in ("matched", "partial", "unconfirmed"):
                raise ValueError("A requirement needs a job quote and match status.")
        elif status != "observed":
            raise ValueError("Non-requirement findings use observed status.")
        if not rq and not (kind == "requirement" and status == "unconfirmed"):
            raise ValueError("This finding needs resume evidence.")
        if rq not in resume or jq not in job:
            raise ValueError("A quotation does not occur in its declared source.")
    return sorted(data, key=lambda entry: ("high", "medium", "low").index(entry["priority"]))


def blocks(report):
    yield "Executive summary", [report["summary"]]
    yield "Category breakdown", [f"{key} — {v['score']}/100 ({v['weight']}%). {v['evidence']}."
                                 for key, v in report["categories"].items()]
    yield "Detected sections", [", ".join(report["sections_detected"]) or "None detected"]
    if report["mode"] == "job":
        yield "Keyword gaps", [", ".join(report["keyword_gaps"]) or "No vocabulary gaps detected"]
    for kind, title in [("strength", "Strengths"), ("weakness", "Weaknesses"), ("requirement", "Qualifications"),
                        ("recommendation", "Prioritized recommendations"), ("optimization", "Proposed edits")]:
        lines = []
        for f in report["findings"]:
            if f["kind"] == kind:
                line = f"{f['priority'].capitalize()} · {f['status']} · {f['text']}"
                for label in ("resume", "job"):
                    if f[label + "_quote"]:
                        line += f" — {label}: “{f[label + '_quote']}”"
                lines.append(line)
        fallback = {"strength": "strengths", "weakness": "weaknesses", "recommendation": "recommendations"}
        if not lines and kind in fallback:
            lines = report[fallback[kind]]
        if lines:
            yield title, lines
    yield "Interpretation", [report["disclaimer"]]


def render(report, fmt):
    if fmt == "json":
        return (json.dumps(report, ensure_ascii=False, indent=2) + "\n").encode()
    title = "Job Match" if report["mode"] == "job" else "Resume Score"
    if fmt == "md":
        lines = [f"# Resumo · {title}", ""]
        for heading, items in blocks(report):
            lines.extend([f"## {heading}", ""])
            for s in items:
                escaped = re.sub(r"([\\`*_{}\[\]()<>#!|~])", r"\\\1", s)
                lines.append("- " + escaped)
            lines.append("")
        return "\n".join(lines).encode()
    body = "".join("<section><h2>" + heading + "</h2><ul>" +
                   "".join("<li>" + html.escape(s) + "</li>" for s in items) +
                   "</ul></section>" for heading, items in blocks(report))
    page = f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'">
<title>Resumo · {title}</title><style>
body{{font:16px/1.55 system-ui,sans-serif;max-width:52rem;margin:3rem auto;padding:0 1.5rem;color:#152c39}}
h1,h2{{color:#15564d}}h2{{font-size:1.15rem;border-bottom:1px solid #bccdc9}}
li{{margin:.45rem 0;overflow-wrap:anywhere}}@media print{{body{{margin:0}} li{{break-inside:avoid}}}}
</style><main><h1>Resumo · {title}</h1>{body}</main></html>"""
    if fmt == "html":
        return page.encode()
    binary = shutil.which("libreoffice")
    if not binary:
        raise ValueError("PDF export needs local LibreOffice. Export HTML and print to PDF instead.")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        source = root / "report.html"
        source.write_text(page, encoding="utf-8")
        subprocess.run([binary, "-env:UserInstallation=" + (root / "profile").as_uri(), "--headless",
                        "--convert-to", "pdf", "--outdir", str(root), str(source)],
                       capture_output=True, check=True, timeout=45)
        pdf = source.with_suffix(".pdf").read_bytes()
        if not pdf.startswith(b"%PDF-"):
            raise ValueError("Local PDF conversion failed.")
        return pdf


def save(name, data):
    path = local_name(name)
    with os.fdopen(os.open(path, os.O_EXCL | os.O_CREAT | os.O_WRONLY | getattr(os, "O_BINARY", 0), 0o600), "wb") as f:
        try:
            f.write(data)
            f.flush()
        except OSError:
            f.close()
            path.unlink()
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["resume", "job", "extract"])
    parser.add_argument("resume")
    parser.add_argument("--job")
    parser.add_argument("--title", default="")
    parser.add_argument("--review")
    parser.add_argument("--format", choices=["json", "md", "html", "pdf"])
    parser.add_argument("--out", help="New filename in the current private workspace.")
    args = parser.parse_args()
    if (args.mode == "job") != bool(args.job):
        parser.error("Job mode requires --job. Other modes accept only a resume.")
    if args.mode == "extract" and (args.format or args.review or args.title):
        parser.error("Extraction produces plain text. Review, format and title options require scoring.")
    args.format = args.format or "json"
    if args.format == "pdf" and not args.out:
        parser.error("Supply a new .pdf filename with --out.")
    if len(args.title) > 255:
        parser.error("Title exceeds 255 characters.")
    text = extract(args.resume)
    if args.mode == "extract":
        data = text.encode()
        suffix = ".txt"
    else:
        job = extract(args.job) if args.job else ""
        report = assess(text, job, args.title.strip())
        if args.review:
            report["findings"] = findings(args.review, text, job)
            for kind, key in (("strength", "strengths"), ("weakness", "weaknesses"), ("recommendation", "recommendations")):
                observations = [f["text"] for f in report["findings"] if f["kind"] == kind]
                if observations:
                    report[key] = observations
            for item in report["findings"]:
                if item["kind"] == "requirement" and item["priority"] == "high" and item["status"] != "matched":
                    report["summary"] = f"Weighted job alignment score {report['overall']}/100. Priority qualification to verify: {item['text']}"
                    break
        data = render(report, args.format)
        suffix = "." + args.format
    if args.out:
        if Path(args.out).suffix.lower() != suffix:
            raise ValueError("Output extension must match the selected format.")
        save(args.out, data)
    else:
        sys.stdout.buffer.write(data)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, BadZipFile, CompressionError, ET.ParseError, subprocess.SubprocessError,
            RuntimeError, NotImplementedError, RecursionError) as exc:
        message = str(exc) if type(exc) is ValueError else "Check file type, text encoding, local software and destination."
        sys.exit("Resumo could not complete the request. " + message)
