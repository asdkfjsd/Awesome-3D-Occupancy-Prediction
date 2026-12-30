# Maintaining the catalogue

Edit [papers.json](data/papers.json) and [benchmarks.json](data/benchmarks.json). The catalogue pages are generated. Python 3.9+ is sufficient.

```sh
python scripts/scan_candidates.py --offline
python scripts/generate_readme.py
python scripts/generate_readme.py --check
git diff --check
```

## Papers

- Check the abstract, publisher proceedings or journal record, and the authors' project. Prefer a stable paper URL. Write the problem in a short phrase using the abstract's terminology. Summarize the mechanism in your own words.
- Keep the same ID when a preprint gets accepted. Use the conference year or journal issue year when assigned. Use the online year until the issue is available. For example, [DAOcc](https://doi.org/10.1109/TCSVT.2025.3610634) appeared online in 2025 and in the February 2026 issue.
- Use an author qualifier for names shared by different papers. Search by title, arXiv identifier and authors before adding a record. Set `updated` to the revision date in YYYY-MM-DD format.
- Choose one primary task and one or more topics defined in [the generator](scripts/generate_readme.py). Sections sort by descending year. The editable `PRIORITY` list places selected major venues first within a year. This is a reading order.
- List inference inputs. Mark a public implementation as Code, a documentation-only repository as Project and a related implementation as Related. Use Partial for model components without a complete pipeline, Demo for replay or visualization, and Unverified with a null repo if no public project is confirmed. Set `branch` when the release lives on a specific Git branch. Inspect the files before marking a release. Code availability does not imply that training has been reproduced.
- Use `first_listed` for the arXiv announcement date when highlighting a first appearance. Keep it distinct from submission dates, revisions and the date a record joined this catalogue. Mark title-only entries explicitly and point to the author's publication list until the paper is available.
- Recheck new papers, acceptance notices and code releases regularly. Record meaningful changes only.

## Daily conference watch

[GitHub Actions](https://github.com/asdkfjsd/Awesome-3D-Occupancy-Prediction/actions/workflows/occ-watch.yml) runs at 01:00 UTC (09:00 in China). Use Run workflow to retry. Only the candidate queue and its Markdown view are committed automatically. The job needs no personal token. GitHub may delay scheduled runs or disable schedules in public repositories after 60 days of inactivity.

The scanner checks recent arXiv titles, driving-related abstracts and venue mentions, public conference programs, and Crossref records. Some programs are partial or published late. Check run logs for source failures. Keep prior candidates across outages. A keyword match alone does not establish relevance, acceptance or code availability.

Before promotion, verify the paper and link the acceptance record through the optional `evidence` field. Add the full `title` to catch alternate copies. Put out-of-scope URLs in [dismissed.json](data/dismissed.json). Run the offline command above to refresh the queue. The online scan can also be run with `python scripts/scan_candidates.py`.

## Evaluation

Use one row per configuration. Record dataset, split, label set size, inference modality, training visibility mask, backbone, image size, paper URL and table number. Keep different training schedules, re-evaluations and supervision sources separate. Leave unknown measurements null. Give the hardware for every FPS value. Add a new grouping field before mixing forecasting horizons or incompatible evaluation protocols.

Only public metadata and independently traceable results belong here. Keep notes, manuscripts, private experiment logs and credentials out of commits.
