"""Package the current supplement and point old public bookmarks at their successors."""
from html import escape
import json
from pathlib import Path
import shutil

root = Path(__file__).resolve().parent
site = root / "_site"
shutil.copytree(root / "site", site, dirs_exist_ok=True)
# Earlier versions keep an address of their own, with no links from the current pages.
shutil.copytree(root / "archive", site / "archive", dirs_exist_ok=True)

# These links also appear in the Atlas guide and earlier manuscript drafts.
atlas = "https://more-than-human-participation-atlas.gigglycarp1.chatgpt.site/"
routes = {
    "live": atlas + "guide.html",
    "agent-styles": "tables/pairs.html",
    "interactive/agent-styles": "tables/pairs.html",
    "style-trends": "G_atlas_analysis/tables/style-trends.html",
    "interactive/style-trends": "G_atlas_analysis/tables/style-trends.html",
    "appendices/protocol": "index.html#protocols",
    "appendices/flow": "index.html#appendices",
    "appendices/coding": "index.html#appendix-b",
    "appendices/corpus": "index.html#appendix-c",
    "appendices/network": "index.html#method-e1-1-network-construction-protocol",
    "appendices/mapping": "index.html#groups-clusters-and-topics",
    "appendices/scoring": "index.html#method-semantic-scoring-protocol",
    "appendices/patterns": "index.html#atlas-design-pattern",
    "appendices/lift": "index.html#method-g3-1-agent-style-pairs-protocol",
    "appendices/scales": "index.html#method-g3-2-goal-scales-protocol",
    "appendices/flows": "index.html#relations-between-clusters",
    "appendices/earlier-ranks": "tables/pairs.html?leaders=Top+five",
    "appendices/additional-references": "tables/zotero-additional-design-inputs.html",
    "appendices/seeds": "index.html#seeds",
    "appendices/s3": "tables/seed-works.html",
    "appendices/s1": "tables/earlier-accounts.html",
    "appendices/s2": "tables/decisions-in-the-two-seeds.html",
    "appendices/s4": "tables/design-seed.html",
    "appendices/s5": "tables/seed-taxonomies.html",
    **{"appendices/" + key: "tables/" + key + ".html"
       for key in ("agents", "styles", "pairs", "clusters", "policy")},
}
for old, target in routes.items():
    prefix = "../" * old.count("/")
    dest = site / (old + ".html")
    dest.parent.mkdir(parents=True, exist_ok=True)
    link = target if target.startswith("https:") else prefix + target
    dest.write_text(f"""<!doctype html>
<html lang="en-GB"><meta charset="utf-8"><title>Supplementary materials</title>
<a href="{escape(link)}">Open the supplementary materials</a>
<script>
const page = {json.dumps(old)};
const params = new URLSearchParams(location.search);
let url = new URL(document.querySelector("a").href);
if (page === "appendices/seeds") {{
  const type = params.get("comparison");
  if (type === "Design") url = new URL("../tables/design-seed.html", location.href);
  if (["Agency", "Agent", "Style", "Both"].includes(type)) url = new URL("../tables/seed-taxonomies.html", location.href);
  if (["Design", "Agency"].includes(type)) params.delete("comparison");
}}
if (page === "appendices/patterns" && location.hash === "#policy") url.hash = "research-and-policy-attention";
if (page === "appendices/coding" && location.hash === "#coding") url.hash = "method-b1-agent-taxonomy-coding-protocol";
if (page === "appendices/coding" && location.hash === "#methods") url.hash = "method-c1-seed-comparison-protocol";
if (url.origin === location.origin) {{
  for (const [key, value] of params) url.searchParams.set(key, value);
}}
location.replace(url.href);
</script></html>\n""", encoding="utf-8")

# Old CSV bookmarks with equivalent current datasets use the same release files.
(site / "data").mkdir(exist_ok=True)
for old, current in {
    "additional-references": "zotero-additional-design-inputs.table", "seeds": "seed-works.table",
    "seed-bibliography": "seed-works.table",
    "s1": "earlier-accounts.table", "s2": "decisions-in-the-two-seeds.table",
    **{name: name for name in ("agents", "styles", "pairs", "clusters")},
}.items():
    source = site / "tables/data" / (current + ".csv")
    # A retired table has no current dataset, so its old bookmark goes with it.
    if source.is_file():
        shutil.copyfile(source, site / "data" / (old + ".csv"))
