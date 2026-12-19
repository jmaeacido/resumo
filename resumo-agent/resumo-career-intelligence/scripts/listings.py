"""Group verified listing URLs and order locally reviewed listings. Reads JSON on stdin."""
import json
import sys
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


def canonical(link):
    if not isinstance(link, str) or len(link) > 4096 or any(c.isspace() or ord(c) < 32 for c in link) or "\\" in link:
        raise ValueError("Invalid source URL")
    url = urlsplit(link)
    if url.scheme not in ("http", "https") or not url.hostname or url.username is not None or url.password is not None:
        raise ValueError("Expected a public http(s) job link")
    query = [(k, v) for k, v in parse_qsl(url.query, keep_blank_values=True)
             if not k.lower().startswith("utm_") and k.lower() not in ("gclid", "fbclid")]
    return urlunsplit((url.scheme, url.netloc.lower(), url.path, urlencode(query), url.fragment))


def rank(batch):
    if not isinstance(batch, dict) or batch.get("status") not in ("ok", "partial", "unavailable"):
        raise ValueError("Malformed listing batch")
    rows = batch.get("listings")
    if not isinstance(rows, list) or len(rows) > 200:
        raise ValueError("Supply at most 200 locally reviewed listings")
    if batch["status"] == "unavailable" and rows:
        raise ValueError("Use partial status for retained verified listings")
    result = {"coverage": batch["status"], "ranked": [], "needs_review": [], "excluded": [], "duplicates": 0}
    seen = set()
    for r in rows:
        if not isinstance(r, dict) or set(r) != {"title", "employer", "url", "eligibility", "score", "preferences_met"}:
            raise ValueError("Invalid listing fields")
        if any(not isinstance(r[k], str) or not r[k].strip() for k in ("title", "employer")):
            raise ValueError("Missing listing identity")
        url = canonical(r["url"])
        score = r["score"]
        if score is not None and (type(score) is not int or not 0 <= score <= 100):
            raise ValueError("Invalid job-mode score")
        if type(r["preferences_met"]) is not int or not 0 <= r["preferences_met"] <= 7:
            raise ValueError("Invalid preference count")
        state = r["eligibility"]
        if state not in ("eligible", "unknown", "excluded"):
            raise ValueError("Invalid eligibility")
        if url in seen:
            result["duplicates"] += 1
            continue
        seen.add(url)
        group = "excluded" if state == "excluded" else "needs_review" if state == "unknown" or score is None else "ranked"
        result[group].append(r)
    result["ranked"].sort(key=lambda row: (-row["score"], -row["preferences_met"], row["title"].casefold()))
    return result


if __name__ == "__main__":
    try:
        raw = sys.stdin.buffer.read(1_000_001)
        if len(raw) > 1_000_000:
            raise ValueError("Listing batch too large")
        print(json.dumps(rank(json.loads(raw)), ensure_ascii=False, indent=2))
    except (ValueError, TypeError, RecursionError):
        sys.exit("Invalid listing batch. Verify the fields or request pasted listings.")
