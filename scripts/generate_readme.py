"""Build the public catalogue from reviewed JSON. Uses the Python standard library."""
import argparse
import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOPICS = {
    "depth": "Depth ambiguity and image lifting",
    "bleeding": "Depth bleeding",
    "occlusion": "Occlusion and invisible regions",
    "imbalance": "Class imbalance",
    "fusion": "Cross-modal alignment and fusion",
    "geometry": "Spatial detail and geometry",
    "cost": "Memory and computational efficiency",
    "time": "Temporal modeling and forecasting",
    "labels": "Annotation cost and supervision",
    "vocab": "Open-vocabulary perception",
    "instances": "Instance boundaries and panoptic occupancy",
    "generalization": "Generalization and robustness",
    "cooperation": "Cooperative perception and communication",
}
PRIORITY = "CVPR|ICCV|ECCV|NeurIPS|ICML|ICLR|AAAI|IJCAI|IEEE TPAMI|IJCV|IEEE TIP|IEEE TCSVT|IEEE T-RO|RSS|CoRL".split("|")
TASKS = {"3D": "3D occupancy prediction", "SSC": "Semantic scene completion",
         "4D": "4D perception and occupancy flow", "Forecast": "Occupancy forecasting and world models",
         "Generation": "Occupancy generation and simulation", "Embodied": "Indoor and embodied occupancy",
         "Completion": "Geometric LiDAR completion", "Related": "Occupancy compression and downstream uses",
         "Baseline": "Related baselines"}
UNPUBLISHED = {"arXiv", "Report"}


def read(name):
    return json.loads((ROOT / "data" / (name + ".json")).read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_text(record):
    for value in record.values():
        if isinstance(value, str):
            require(value.strip() and not any(c in value for c in "|\n\r<>"), repr(value))


def validate(papers, results):
    ids, urls, titles = {}, set(), set()
    for p in papers:
        check_text(p)
        key = p["id"]
        require(key not in ids and re.fullmatch("[a-z0-9-]+", key), key)
        ids[key] = p
        title = " ".join(p["title"].casefold().split())
        require(title and title not in titles, f"Missing or duplicate title for {key}")
        titles.add(title)
        require(p["paper"].startswith("https://") and p["paper"] not in urls, key)
        urls.add(p["paper"])
        if p.get("evidence"):
            require(p["evidence"].startswith("https://"), key)
        require(p["task"] in TASKS and 1990 <= p["year"] <= 2100, key)
        require(p["topics"] and set(p["topics"]) <= TOPICS.keys(), key)
        require(len(set(p["topics"])) == len(p["topics"]), key)
        require(p["status"] in {"Project", "Code", "Related", "Partial", "Demo", "Unverified"}, key)
        require((p["status"] == "Unverified") == (p["repo"] is None), key)
        if p["repo"]:
            require(re.fullmatch(r"[\w.-]+/[\w.-]+", p["repo"]), key)
        if p.get("branch"):
            require(p["repo"] and re.fullmatch(r"[\w.-]+", p["branch"]), key)
        if p.get("first_listed"):
            require(date.fromisoformat(p["first_listed"]) <= date.fromisoformat(p["updated"]), key)
        date.fromisoformat(p["updated"])
    seen = set()
    for r in results:
        check_text(r)
        k = r["method"]
        require(k in ids and r["source"].startswith("https://"), k)
        require(r["train_mask"] in {"Yes", "No", "?", "Pseudo", "No GT"}, k)
        metrics = [v for v in (r["miou"], r["rayiou"]) if v is not None]
        require(metrics and all(0 <= v <= 100 for v in metrics), k)
        require((r["fps"] is None and r["device"] is None) or (r["device"] and r["fps"] > 0), k)
        key = tuple(r[f] for f in ("dataset", "split", "classes", "modality", "variant",
                                   "backbone", "resolution", "train_mask"))
        require(key not in seen, key)
        seen.add(key)


def order(p):
    venue = p["venue"]
    rank = PRIORITY.index(venue) if venue in PRIORITY else len(PRIORITY)
    return (-p["year"], rank, venue, p["method"].lower())


def link(p):
    return f"[{p['method']}]({p['paper']})"


def venue(p):
    label = f"{p['venue']} {p['year']}"
    return f"[{label}]({p['evidence']})" if p.get("evidence") else label


def code(p):
    repo = p["repo"]
    if not repo:
        return "—"
    branch = "/tree/" + p["branch"] if p.get("branch") else ""
    return (f"[{p['status']}](https://github.com/{repo}{branch}) "
            f"[![Stars](https://img.shields.io/github/stars/{repo}?style=flat&label=%E2%98%85)]"
            f"(https://github.com/{repo}/stargazers)")


def table(head, rows):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] +
                     ["| " + " | ".join("—" if v is None else str(v) for v in row) + " |" for row in rows])


def method_table(group):
    return table(["Method", "Publication", "Input", "Problem", "Key idea", "Representation", "Code"],
                 [(link(p), venue(p), p["modality"], p["problem"],
                   p["idea"], p["representation"], code(p)) for p in group])


def overview(papers, results):
    latest = max(p["updated"] for p in papers)
    new = [p for p in papers if p["updated"] == latest]
    implementations = sum(p["status"] == "Code" for p in papers)
    out = ["# Awesome 3D Occupancy Prediction",
           "A problem-oriented reading list for autonomous driving. Method names link to papers or author records. "
           "The problem column condenses each abstract. Title-only records are marked explicitly.",
           f"**{len(papers)} papers** · **{implementations} entries with code** · **{len(results)} benchmark configurations**",
           "[Conference tracker](Conferences.md) · [Candidates](Candidates.md) · "
           "[By research problem](Research_Problems.md) · [Leaderboard](Leaderboard.md) · "
           "[Surveys](#surveys) · [Datasets](#benchmarks-and-datasets) · [Contributing](CONTRIBUTING.md)",
           "## Latest updates",
           f"**{latest}** · {len(new)} entries added or revised, including " +
           ", ".join(link(p) for p in new[:4]) + ".",
           "**Inputs** · C = camera, L = LiDAR, R = radar, Occ = occupancy history. "
           "Inputs refer to inference. LiDAR supervision alone does not imply fusion at inference.",
           "**Links** · Code = public implementation, Project = project page only, "
           "Partial = some model components available, Demo = replay or visualization only, "
           "Related = related code or baseline, — = no verified public repository. Stars update via Shields.io."]
    recent = sorted((p for p in new if p.get("first_listed")), key=lambda p: p["first_listed"], reverse=True)
    if recent:
        out[5] = f"**{latest}** · {len(new)} entries added or revised. New arXiv listings this round include " + ", ".join(
            f"{link(p)} ({p['first_listed']})" for p in recent) + "."
    groups = {}
    highlights = []
    for conf in ("AAAI", "ICLR"):
        group = [p for p in papers if p["venue"] == conf and p["year"] == latest_year(papers)]
        if group:
            highlights.append(f"[{conf} {group[0]['year']} · {len(group)} papers](Conferences.md#{conf.lower()}-{group[0]['year']})")
    out.insert(5, " · ".join(highlights))
    for task, title in TASKS.items():
        group = [p for p in papers if p["task"] == task and p["venue"] not in UNPUBLISHED]
        if group:
            groups[title] = group
    groups["Preprints and technical reports"] = [p for p in papers if p["venue"] in UNPUBLISHED]
    out.insert(4, " · ".join(f"[{k}](#{k.lower().replace(' ', '-')})" for k in groups))
    for title, group in groups.items():
        out.append("## " + title)
        if title == TASKS["3D"]:
            years = sorted({p["year"] for p in group}, reverse=True)
            out.append(" · ".join(f"[{y}](#{y})" for y in years))
            for year in years:
                out.extend([f"### {year}", method_table([p for p in group if p["year"] == year])])
        else:
            if title == TASKS["Baseline"]:
                out.append("Included for later occupancy evaluations. See the leaderboard for the evaluating paper.")
            if title.startswith("Preprints"):
                out.append("Entries move to the published sections once a venue is confirmed. " +
                           " · ".join(f"{p['method']} ({TASKS[p['task']]})" for p in group if p["task"] != "3D"))
            out.append(method_table(group))
    out.extend(["## Surveys",
        "- [A Survey on Occupancy Perception for Autonomous Driving](https://arxiv.org/abs/2405.05173) — sensor fusion and scene representations.\n"
        "- [Vision-based 3D Occupancy Prediction in Autonomous Driving](https://arxiv.org/abs/2405.02595) — feature extraction, deployment and label efficiency.",
        "## Benchmarks and datasets",
        table(["Benchmark", "Focus", "Resources"], [
            ("[Occ3D](https://arxiv.org/abs/2304.14365)", "Visibility-aware occupancy on nuScenes and Waymo", "[Data and tools](https://github.com/Tsinghua-MARS-Lab/Occ3D)"),
            ("[OpenOccupancy](https://arxiv.org/abs/2303.03991)", "Dense surrounding semantic occupancy on nuScenes", "[Data and tools](https://github.com/JeffWang987/OpenOccupancy)"),
            ("[Cam4DOcc](https://arxiv.org/abs/2311.17663)", "Camera-only forecasting of future occupancy", "[Data and tools](https://github.com/haomo-ai/Cam4DOcc)")]),
        "[Compare reported configurations](Leaderboard.md) · [Paper metadata](data/papers.json) · [Benchmark data](data/benchmarks.json)"])
    return out


def latest_year(papers):
    return max(p["year"] for p in papers if p["venue"] in {"AAAI", "ICLR"})


def conferences(papers):
    out = ["# Conference tracker", "[Catalogue](README.md) · [Unreviewed candidates](Candidates.md)",
           "The tables cover all tasks in this catalogue. Click the venue to check its evidence. "
           "AAAI 2027 entries use author announcements or publication lists pending the full proceedings. "
           "ICLR 2027 links point to the decision notes. We matched forum and decision IDs from "
           "[the decision export](https://huggingface.co/datasets/ngocquanofficial/iclr2027-submissions) "
           "and [the accepted-paper index](https://github.com/23whguo/iclr-2027-accepted-papers). "
           "Both reflect OpenReview data. Conditional offers and unconfirmed submissions are excluded.",
           "The daily scan uses public metadata from arXiv, Crossref and conference programs. "
           "Coverage depends on when each source publishes its records. Missing papers can be submitted through a pull request."]
    groups = defaultdict(list)
    for p in papers:
        if p["venue"] in {*PRIORITY, "ACRA"} and not p["venue"].startswith("IEEE ") and p["venue"] != "IJCV":
            groups[p["year"], p["venue"]].append(p)
    keys = sorted(groups, key=lambda k: (-k[0], k[1]))
    out.insert(2, " · ".join(f"[{v} {y}](#{v.lower()}-{y})" for y, v in keys))
    for key in keys:
        group = groups[key]
        out.extend([f"## {key[1]} {key[0]}", table(["Method", "Venue", "Task", "Problem", "Key idea", "Code"],
            [(link(p), venue(p), TASKS[p["task"]], p["problem"], p["idea"], code(p)) for p in group])])
    return out


def problems(papers):
    out = ["# Papers by research problem", "[Catalogue](README.md) · [Leaderboard](Leaderboard.md)",
           "A paper can appear under multiple topics. Each row links directly to the paper."]
    for key, title in TOPICS.items():
        group = [p for p in papers if key in p["topics"]]
        if group:
            out.extend([f"## {title}", table(["Paper", "Publication", "Problem", "Approach"],
                [(link(p), f"{p['venue']} {p['year']}", p["problem"], p["idea"]) for p in group])])
    out.insert(3, " · ".join(f"[{title}](#{title.lower().replace(' ', '-')})" for key, title in TOPICS.items()
                             if any(key in p["topics"] for p in papers)))
    return out


def leaderboard(results):
    out = ["# Occupancy leaderboard", "[Catalogue](README.md) · [Research problems](Research_Problems.md) · [Data](data/benchmarks.json)",
           "Each row describes one configuration. Scores are percentages. Follow the source link for the exact protocol. "
           "A dash means no matching value was verified. FPS depends on the hardware and implementation.",
           "**mIoU** measures semantic overlap on voxels. **[RayIoU](https://arxiv.org/abs/2312.17118)** measures "
           "semantic agreement at the first occupied surface along a ray, averaged over 1, 2 and 4 m tolerances.",
           "**Train mask** refers to camera visibility during training. Pseudo denotes a self-generated mask, "
           "No GT means no ground-truth visibility mask, and ? means unconfirmed. Evaluation visibility can differ. "
           "The 15-class group excludes *others* and *other flat*.",
           "Within each group, rows with RayIoU are sorted by RayIoU. Rows reporting only mIoU follow in descending mIoU order. "
           "Supervision, frame counts (F) and training epochs (ep) vary. Do not compare ranks across groups."]
    groups = defaultdict(list)
    for r in results:
        groups[r["dataset"], r["split"], r["classes"], r["modality"], r["train_mask"]].append(r)
    for (dataset, split, classes, mod, mask), rows in sorted(groups.items(),
            key=lambda x: (x[0][0], x[0][1], -x[0][2], x[0][3], x[0][4] == "?", x[0][4])):
        rows.sort(key=lambda r: (-(r["rayiou"] if r["rayiou"] is not None else -1), -(r["miou"] or 0)))
        out.extend([f"## {dataset} {split} · {classes} classes · {mod} · Train mask {mask}",
                    table(["Configuration", "Backbone", "Image H×W", "mIoU", "RayIoU", "FPS", "Hardware", "Source"],
                    [(r["variant"], r["backbone"], r["resolution"], r["miou"], r["rayiou"], r["fps"],
                      r["device"], f"[{r['location']}]({r['source']})") for r in rows])])
    out.extend(["## Reading the results",
        "- DAOcc uses separate runs for its visible-mask mIoU and its no-mask RayIoU. The FPS here uses the PyTorch configuration.\n"
        "- StreamOcc (Moon) reports a no-mask RayIoU table. Its training mask for that row is unclear.\n"
        "- RayLift reports its masked mIoU in Table 7. Its no-mask RayIoU and mIoU come from Table 1.\n"
        "- FMC + HRW scores are zero-shot, class-agnostic supervision results. The visibility mask for training is unconfirmed.\n"
        "- QueryOcc uses the input resolution from the supplement and model configuration. QueryOcc+ adds LiDAR supervision and feature distillation during training.\n"
        "- The PreWorld scores measure current occupancy. Future forecasting needs a separate evaluation horizon.\n"
        "- COTR retraining and BEVFormer and RenderOcc re-evaluations link to the papers that reported those specific numbers."])
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Fail if the generated files are stale")
    args = parser.parse_args()
    papers = sorted(read("papers"), key=order)
    results = read("benchmarks")
    validate(papers, results)
    pages = {"README.md": overview(papers, results), "Research_Problems.md": problems(papers),
             "Conferences.md": conferences(papers),
             "Leaderboard.md": leaderboard(results)}
    for path, blocks in pages.items():
        body = "\n\n".join(blocks) + "\n"
        anchors = {s.lower().replace(" ", "-") for s in re.findall(r"^#+ (.*)$", body, re.M)}
        for target in re.findall(r"\]\(([^)]+)\)", body):
            if target.startswith("#"):
                require(target[1:] in anchors, target)
            elif not target.startswith("https://"):
                file, _, anchor = target.partition("#")
                require(file in pages or (ROOT / file).is_file(), target)
                if anchor:
                    require(any(b.lower().replace(" ", "-") == "##-" + anchor for b in pages[file]), target)
        dest = ROOT / path
        if args.check:
            require(dest.exists() and dest.read_text(encoding="utf-8") == body, "Stale page " + path)
        else:
            dest.write_bytes(body.encode("utf-8"))
    print(f"{len(papers)} papers, {len(results)} configurations, {len(pages)} pages")


if __name__ == "__main__":
    main()
