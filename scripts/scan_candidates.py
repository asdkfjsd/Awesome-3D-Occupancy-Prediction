"""Collect review candidates. Only public bibliographic metadata is retained."""
import argparse
import datetime as dt
import html
import json
import re
import time
import unicodedata
import urllib.parse as url
import urllib.request as http
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
HOSTS = {"ICLR": "iclr.cc", "NeurIPS": "neurips.cc", "ICML": "icml.cc",
         "ECCV": "eccv.ecva.net", "ICCV": "iccv.thecvf.com", "CVPR": "cvpr.thecvf.com"}
QUERY = re.compile(r"\boccupancy\b|scene completion|[a-z]occ\b|\bocc3d\b|(?-i:\bOcc[A-Z][a-z])", re.I)
EXCLUDE = re.compile(r"occupancy (measure|ratio|distribution|reward|estimation in buildings)|"
                     r"reinforcement learning|offline rl|parking|room occupancy|human occupancy|"
                     r"wireless|spectrum occupancy|occupanc[y] weighting|\boccupancy models for control|"
                     r"human motion synthesis|radio occupancy|biodiversity|spectral occupancy|occupancy routing|"
                     r"flow occupancy models|occupancy-based quantile|robotic manipulation|occupancy time|"
                     r"occupancy monitoring|room-level|occupancy models: a general|plant manipulation|"
                     r"\boccam|\bsoccer", re.I)
CONTEXT = re.compile(r"\b[34]D|semantic|forecast|driv|vehicle|lidar|scene completion|panoptic|world model|"
                     r"gaussian|camera|autonomous|radar|voxel|bird.s.eye|cooperativ|monocular|"
                     r"occupancy (prediction|perception|grid|mapping|network|flow)|embodied|multi.view|"
                     r"vision.based|multi.agent|temporal|open.vocabulary|occupancy.world", re.I)


def norm(s):
    return re.sub("[^a-z0-9]", "", unicodedata.normalize("NFKC", s).lower())


def relevant(title):
    return bool(QUERY.search(title) and CONTEXT.search(title) and not EXCLUDE.search(title))


def clean(s):
    s = " ".join(html.unescape(s).split())
    return re.sub(r"[|<>\[\]\x60\\*_]", " ", s).strip()[:320]


def fetch(addr):
    req = http.Request(addr, headers={"User-Agent": "Awesome-3D-Occupancy-Prediction/1.0 (+https://github.com/asdkfjsd/Awesome-3D-Occupancy-Prediction)"})
    for i in range(2):
        try:
            with http.urlopen(req, timeout=35) as r:
                data = r.read(75000001)
                if len(data) > 75000000:
                    raise ValueError("feed too large")
                return data
        except OSError:
            if i:
                raise
            time.sleep(5)


def arxiv(raw, *, search_abstract=False):
    root = ET.fromstring(raw)
    if not root.tag.endswith("}feed"):
        raise ValueError("invalid Atom response")
    for entry in root.findall("{*}entry"):
        title = entry.findtext("{*}title", "")
        arx = re.search(r"/abs/(\d{4}\.\d{4,5})", entry.findtext("{*}id", ""))
        summary = entry.findtext("{*}summary", "")
        abstract_hit = (search_abstract and not EXCLUDE.search(title)
                        and re.search(r"semantic occupancy|occupancy forecasting|\bOcc3D\b", summary, re.I)
                        and re.search(r"autonomous driving|nuScenes|SemanticKITTI|Occ3D|roadside", summary, re.I))
        if not arx or not (relevant(title) or abstract_hit):
            continue
        if re.search(r"discounted state occupancy|occupancy measure", summary, re.I):
            continue
        note = entry.findtext("{*}comment", "")
        hit = re.search(r"\b(AAAI|ICLR|NeurIPS|ICML|CVPR|ICCV|ECCV|IJCAI)[ '\-’]*(?:20)?(2\d)\b", note, re.I)
        label = "arXiv" if not hit else "arXiv · " + hit[1].upper() + " 20" + hit[2] + " mention"
        yield label, title, "https://arxiv.org/abs/" + arx[1]


def conference(venue, year, raw):
    feed = json.loads(raw)
    records = feed["results"]
    if len(records) < feed.get("count", len(records)):
        print(f"Partial {venue} {year} program, also check proceedings")
    for rec in records:
        title = rec["name"]
        if not relevant(title):
            continue
        path = rec.get("virtualsite_url") or ""
        if not re.fullmatch(r"/virtual/\d{4}/(?:poster|oral|spotlight|paper)/\d+", path):
            continue
        yield f"{venue} {year}", title, "https://" + HOSTS[venue] + path


def crossref(raw):
    for rec in json.loads(raw)["message"]["items"]:
        title = (rec.get("title") or [""])[0]
        book = " ".join(rec.get("container-title", []))
        doi = rec.get("DOI", "")
        if not relevant(title) or not re.fullmatch(r"10\.\d+/[a-zA-Z0-9._/-]+", doi):
            continue
        if "workshop" in book.lower():
            continue
        venue = re.search(r"\b(AAAI|CVPR|ICCV|ICRA|IROS|IJCAI)\b", book)
        if venue:
            year = rec["published"]["date-parts"][0][0]
            yield f"{venue[1]} {year} · DOI", title, "https://doi.org/" + doi


def sources(today):
    query = dict(search_query='ti:occupancy OR ti:"scene completion"', sortBy="lastUpdatedDate",
                 sortOrder="descending", max_results=100)
    yield "arXiv", "https://export.arxiv.org/api/query?" + url.urlencode(query), arxiv
    for venue, host in HOSTS.items():
        # Track the latest edition and the upcoming one when its decisions can appear.
        years = [today.year]
        if venue in ("ICLR", "ICML", "CVPR") and today.month >= 11:
            years.append(today.year + 1)
        if today.month <= 3:
            years.append(today.year - 1)
        for year in years:
            if (venue == "ECCV" and year % 2) or (venue == "ICCV" and not year % 2):
                continue
            addr = f"https://{host}/static/virtual/data/{venue.lower()}-{year}-orals-posters.json"
            yield f"{venue} {year}", addr, lambda b, v=venue, y=year: conference(v, y, b)
    query["search_query"] = '(abs:occupancy OR abs:"scene completion") AND (co:AAAI OR co:ICLR)'
    yield "arXiv venue mentions", "https://export.arxiv.org/api/query?" + url.urlencode(query), arxiv
    # World models can predict occupancy without mentioning it in the title.
    query = dict(search_query='abs:"semantic occupancy" OR abs:"occupancy forecasting" OR abs:"Occ3D"',
                 sortBy="submittedDate", sortOrder="descending", max_results=40)
    yield "arXiv abstracts", "https://export.arxiv.org/api/query?" + url.urlencode(query), lambda b: arxiv(b, search_abstract=True)
    for prefix in ("10.1609", "10.1109", "10.24963"):
        for term in ("occupancy", "scene completion"):
            query = {"filter": f"prefix:{prefix},from-pub-date:{today.year-1}-01-01",
                     "query.title": term, "rows": 100, "select": "title,DOI,URL,container-title,published"}
            yield f"Crossref {prefix} {term}", "https://api.crossref.org/works?" + url.urlencode(query), crossref


def write_queue(rows, papers, ignored):
    known = {p["paper"] for p in papers} | {p.get("evidence") for p in papers} | set(ignored)
    accepted = {(norm(p["method"].split(" (")[0]), f"{p['venue']} {p['year']}") for p in papers
                if p["venue"] not in {"arXiv", "Report"}}
    titles = {norm(p["title"]) for p in papers if p.get("title") and p["venue"] not in {"arXiv", "Report"}}
    unique = {}
    for label, title, addr in rows:
        title = clean(title)
        if not title or addr in known or not re.fullmatch(r"https://[a-zA-Z0-9.-]+/[a-zA-Z0-9._/=-]+", addr):
            continue
        prefix = norm(title.partition(":")[0])
        if ":" in title and (prefix, label.split(" · ")[0]) in accepted:
            continue
        key = norm(title)
        if key in titles:
            continue
        if key not in unique or unique[key][0].startswith("arXiv") and not label.startswith("arXiv"):
            unique[key] = (label, title, addr)
    def order(record):
        label, title, _ = record
        year = re.search(r"20\d{2}", label)
        return (-(int(year[0]) if year else 0), label, title.lower())
    rows = sorted(unique.values(), key=order)
    data = json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
    md = ["# Papers awaiting review", "", "[Verified catalogue](README.md) · [Conference tracker](Conferences.md)", "",
          "GitHub Actions scans public metadata daily. These are keyword matches. A conference name in an arXiv comment "
          "is a lead only. Check the official venue, abstract, scope and repository before adding a paper.", "",
          f"**{len(rows)} candidates**", "", "| Source | Title |", "|---|---|"]
    md += [f"| {label} | [{title}]({addr}) |" for label, title, addr in rows]
    (DATA / "candidates.json").write_bytes(data.encode())
    (ROOT / "Candidates.md").write_bytes(("\n".join(md) + "\n").encode())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    read = lambda name: json.loads((DATA / (name + ".json")).read_text(encoding="utf8"))
    rows = read("candidates")
    ok = 0
    if not args.offline:
        for name, addr, parse in sources(dt.datetime.now(dt.timezone.utc).date()):
            try:
                hits = list(parse(fetch(addr)))
                print(name, len(hits), "matches")
                rows.extend(hits)
                ok += bool(hits)
            except (OSError, ValueError, KeyError, TypeError, ET.ParseError) as exc:
                print("Source unavailable", name, type(exc).__name__)
            if name.startswith("Crossref"):
                time.sleep(1)
            if name == "arXiv venue mentions":
                time.sleep(3)
        if not ok:
            raise SystemExit("No working feeds with matches. Kept the prior queue.")
    write_queue(rows, read("papers"), read("dismissed"))


if __name__ == "__main__":
    main()
