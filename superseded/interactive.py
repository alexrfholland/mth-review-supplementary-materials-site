"""Build the data for the interactive pages from the lift package.

Usage: python3 interactive.py <lift package folder> <pair scale ratings CSV>

The lift package (lift.parquet, look_at_sets.csv) comes from the lift protocol
(package_20261217 or a later rerun). The scale ratings CSV holds the agreed
space, time and complexity bands for rated pairs. The script writes
interactive/agent-styles.json and records hashes in interactive/manifest.json,
which check_site.py validates. Needs pandas and pyarrow.
"""
import csv, json, re, sys
from hashlib import sha256
from pathlib import Path
import pandas as pd

pkg, scales = Path(sys.argv[1]), Path(sys.argv[2])
# page key -> look_at set in the lift package
SETS = {"atlas": "atlas", "seeds": "seeds_all", "design_zotero": "design_seeds_plus_zotero",
        "design_snowball": "design_pattern"}
WEIGHTS = ["none", "cluster", "policy", "cluster_2020", "policy_2020"]
norm = lambda s: re.sub(r"[^a-z ]", "", s.lower().replace("-", " "))

with open("data/styles.csv", encoding="utf-8", newline="") as f:
    styles = {norm(r["name"]): r for r in csv.DictReader(f)}
L = pd.read_parquet(pkg / "lift.parquet")
L = L[(L.look_for == "pair") & (L.period == "all")]
label = lambda sid: sid.removeprefix("style.").replace("_", " ")
human = set(L[L.barred_human_only].decision_style_id.map(label))
fam = {}
for sid in L.decision_style_id.unique():
    s = styles.get(norm(label(sid))) or styles.get(norm(label(sid).replace("anothers", "another's")))
    assert s, sid
    fam[label(sid)] = (s["family"], s["group"])

data = {}
for page_set, look_at in SETS.items():
    for w in WEIGHTS:
        d = L[(L.look_at == look_at) & (L.weighting == w) & (L.lift_low >= 1)]
        d = d.sort_values(["lift_low", "lift"], ascending=False)
        out = {}
        for r in d.itertuples():
            k = r.agent_kind_id.removeprefix("kind."); s = label(r.decision_style_id)
            out.setdefault(k, []).append([s, fam[s][0], round(r.lift, 1), int(r.n), s in human, round(r.lift_low, 2)])
        data[f"{page_set}|{w}"] = out
kinds = sorted(L.agent_kind_id.str.removeprefix("kind.").unique())
with open(scales, encoding="utf-8", newline="") as f:
    sc = {f"{r['agent_kind_id'].removeprefix('kind.')}|{label(r['decision_style_id'])}":
          [r["complexity"], r["spatial"], r["temporal"]] for r in csv.DictReader(f)}
P = {"data": data, "kinds": kinds, "grp": {s: g for s, (f_, g) in sorted(fam.items())}, "sc": sc,
     "source": {"package": pkg.name, "scales": scales.name}}
out = Path("interactive/agent-styles.json")
out.write_text(json.dumps(P, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
files = ["interactive.py", "interactive/agent-styles.json", "interactive/agent-styles.html", "interactive/style-trends.html"]
Path("interactive/manifest.json").write_text(json.dumps(
    {f: sha256(Path(f).read_bytes()).hexdigest() for f in files if Path(f).exists()}, indent=2) + "\n", encoding="utf-8")
print(f"Wrote {out}: {sum(len(v) for d in data.values() for v in d.values())} pairs across {len(data)} views")
