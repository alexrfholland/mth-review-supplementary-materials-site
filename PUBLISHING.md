# Supplementary materials

[Read the supplement](https://alexrfholland.github.io/mth-review-supplementary-materials-site/)

The authors edit the six appendices in the review repository. Its publication script exports the linked pages, figures, tables and supporting files into `site/`. Changes to those files belong in the review sources.

GitHub Pages runs `quarto render .` and `python3 check_site.py`. Quarto builds the missing-page notice and runs `build_site.py` to copy the release and redirect earlier bookmarks. The workflow publishes only `_site/`.

`superseded/` preserves the earlier site sources as they stood at commit `38af9ec`. The build leaves this directory outside the published site.
