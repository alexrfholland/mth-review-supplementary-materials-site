# Publishing the review supplement

The [supplementary materials](https://alexrfholland.github.io/mth-review-supplementary-materials-site/) link to the separately published [live model](https://more-than-human-participation-atlas.gigglycarp1.chatgpt.site/). The remaining pages document the methods and the fixed datasets. Updating this site leaves the Atlas unchanged.

## Edit and check

Edit the Quarto pages in the root or in `appendices/`. Build and validate a checkout with Quarto and Python 3.

```sh
quarto render .
python3 check_site.py
```

## Refresh tables

The public UTF-8 CSV files under `data/` supply every table. The cluster and policy tables share a file. The Seeds page shows 31 design works and 80 distinct taxonomy works in `seed-bibliography.csv`. For the latter use the retained agency sample and the “Published classifications and taxonomies” memberships in sections 2.2 (agents) and 2.4 (decision styles) of the input catalogue. Section 2.3 covers agent functions. Preserve both labels on a shared work in the `classification` field, separated by `; `. The citation search protocol links directly to `seeds.csv` for the complete search and screening data. The bibliography follows the review’s F1 Great Tables layout with purple design, grey agent taxonomy and orange decision-style taxonomy badges. Its publication years follow the cited editions, including [Førde et al. (2026)](https://doi.org/10.18261/njus.6.1.1) and [Vacanti et al. (2023)](https://doi.org/10.30682/diiddsi23t1s). The register retains the original citation years.

The Additional references page uses the 887 works in the frozen v3 input CSV that the input catalogue assigns to the internal Zotero folder (IN05). Match work identifiers to the corpus snapshot before export. Give all 887 works the Zotero badge. For the Atlas via seed snowballing badge, match the forward and backward routes in both frozen search runs to the displayed Atlas after resolving work identifiers. The badge covers 353 works. Another six entered the search only as starting works, which brings the search overlap to 359. Zotero adds 528 works. Keep the input years, use the review bibliography and catalogue for author and publication details, and carry over matching badges from the Seeds page. Export only the eight public bibliography fields to `data/additional-references.csv`.

The review uses Great Tables 1.1.0 with pandas 3.1.0 on Python 3.12 to refresh the table includes. In an environment with those packages, run the following after changing the CSVs or generator.

```sh
python3 tables.py
quarto render .
python3 check_site.py
```

Commit the CSVs, generated includes in `appendices/_tables/` and manifest together. The manifest covers the source CSVs, generator and table markup. Validation checks these hashes, row counts, release totals and links. Review the counts in the prose and tests when a new edition uses different data.

## Refresh the interactive pages

`agent-styles.qmd` and `style-trends.qmd` frame two self-contained pages in `interactive/`. The agent kind page reads `interactive/agent-styles.json`. Rebuild that file from a lift package (`lift.parquet` from the lift protocol) and the agreed pair scale ratings, then render and validate:

```sh
python3 interactive.py <lift package folder> <pair scale ratings CSV>
quarto render .
python3 check_site.py
```

`interactive.py` needs pandas and pyarrow. It also records hashes in `interactive/manifest.json`, so run it again after editing either page. Commit the pages, JSON and manifest together.

GitHub Actions checks pull requests. A push to main deploys the validated website to GitHub Pages. [Check deployment history](https://github.com/alexrfholland/mth-review-supplementary-materials-site/actions).

The upstream citation search, coding, network and lift analyses have separate workflows. This repository builds the website from the resulting snapshots.
