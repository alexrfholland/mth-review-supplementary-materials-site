# Publishing the review supplement

This repository contains the Quarto source and public snapshots for the [supplementary materials](https://alexrfholland.github.io/mth-review-supplementary-materials-site/). The [interactive Atlas](https://more-than-human-participation-atlas.gigglycarp1.chatgpt.site/) has a separate release cycle.

Edit the prose in `index.qmd` and `appendices/*.qmd`. Keep approved public fields in the UTF-8 CSV files under `data/`. The pre-render step runs `tables.py` to build the tables and filters. The cluster and policy pages draw on the same CSV. The site needs only Quarto and Python 3 with its standard library.

Run the complete build from the repository root.

```sh
quarto render .
python3 check_site.py
```

To preview the result locally use `quarto preview .`. On a new release, review changed counts, ranks, descriptions, dates, interpretive notes and corresponding validation checks together. Keep identifiers for clusters stable. A filtered page can be shared using its URL. Each CSV download always contains the full table.

GitHub Actions checks pull requests. Each push to main builds and validates the site, then deploys the rendered directory to GitHub Pages. Check the deployment in [Actions](https://github.com/alexrfholland/mth-review-supplementary-materials-site/actions). To rerun the current release choose the build and deploy workflow on main.

The site uses fixed research snapshots. Rebuilding the site regenerates the tables from the supplied data. The upstream literature search, coding, Atlas and lift estimates have their own workflows.
