# Protocol: tagging design works by method group, agent kinds and decision styles

3 December 2026. For the more-than-human design mini review.

## Purpose

To see, for each group of design methods, which agents the design literature has in mind and which decision styles it engages, and whether those decision styles are the beings' own or human decisions about them. This feeds the internal diversity check and the comparison of design methods with decision styles.

## Inputs

- One reading pack per design work in `packs/` (index: `packs_index.csv`). Each pack has the work's abstract or opening, its strongest agent kinds and its strongest decision styles, each with the passage that scored highest. Percentiles are among all seed paragraphs, so 0.95 means the passage is in the top 5% of all seed paragraphs for that agent kind or decision style.
- The agents and decision styles mini review, read only: `agents_decision_styles_review/agents_decision_styles_review.qmd` (definitions of agent kinds, families of decision styles, and each family's "possibilities").

## Method groups

1. Computational and generative design, with indicators and bioindicators.
2. Sensing and interfaces (animal-computer interaction, sensors, perspective-taking devices).
3. Proxies, representation and guardianship (human speakers, guardians, rights of nature, legal personhood).
4. Personas, role-play and live-action role-play.
5. Participatory frameworks and ladders.
6. Applied experiments, habitat structures and biodesign (including co-habitation over time).
7. Attentiveness and ethnographic methods (multispecies ethnography, noticing, moving-image methods).
8. Speculation and imagining futures (design fiction, scenarios, provocations, commons and governance tools such as DAOs).
9. Other: name a new group if none fits, and say why.

## For each work, record

1. **Method groups:** the one or two groups the work mainly uses, describes or reviews. Use 9 only when none fits.
2. **Agents it has in mind:** the agent kinds the work actually discusses (our agent kinds), in order of prominence, with a few words on the beings named (for example "dogs, cats", "rivers", "urban birds").
3. **Decision styles engaged:** the decision styles from the pack that the passages genuinely show (ignore word matches), each marked:
   - **B** the beings decide by this style themselves (for example an animal refuses a device);
   - **H** humans decide about the beings by this style (for example a guardian speaks for a river);
   - **D** design reasoning or practice by designers.
4. **Support or override:** one sentence on whether the work's methods support the beings' own decision styles, override them, or leave them out, using the mini review's "possibilities" for the family where useful.
5. **Note:** anything odd, such as a pack whose passages are reference lists or a work that is not design.

## Output

Write one Markdown file per coder, `tags_<your range>.md`. Use the [coding template](design-methods.template.md) once for each work, in pack order.

End the file with a short list of any new method groups you propose (group 9), with the works that need them.

## Rules

- Judge from the pack only; do not browse. If the pack does not show something, say "not shown".
- Write "agent kinds" and "decision styles"; UK spelling; plain prose; no em-dashes.
- Edit nothing outside this folder.
