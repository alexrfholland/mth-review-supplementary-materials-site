# Template 2. Agents and decision styles (24 December 2026)

Take the concepts that score highly, read their semantic definitions and the passages that scored, say whether each match is correct, in a small table, then make the assessment.

Do this after Template 1 (`template_1_what_each_work_says.md`), when you have read the whole text. `scored/<code>.md` lists the concepts that score highest for this work: up to five agents and up to ten decision styles, each with its semantic definition, score and the passage that scored. A score shows that the wording is close. It is no evidence that the match is right.

## Step 1. Check what scored highly: `scored`

After you finish Template 1 for a work, run `python3 around.py <code>`. It prints each scored passage with the three passages before it and the three after it. Read all of that output, even though you have read the whole text: judge each concept with its passage in front of you. Read further when you still cannot tell what the authors describe, who acts and who decides. If the passage is a table, list or summary, also find the section that discusses the same case.

Make two separate judgements, one object for each concept: {`concept`, `score`, `quote`: the words in the scored passage that come closest to the definition, or an empty string, `id`: the scored passage, `context`: one sentence on what the surrounding text is about and what it adds or changes, `context_ids`: the ids of the surrounding passages that you used, `passage_fits`: yes, partly or no, `why`: one sentence that compares the scored passage, read in its context, with the definition, `work_shows`: yes, partly or no, for the work as a whole, `better_quote` and `better_id`: a passage elsewhere that shows the concept better, or empty strings}.

- `passage_fits` concerns only the scored passage in its context. Answer no for reference lists, author notes, shared words without a decision, and passing mentions.
- For a kind of agent, answer yes when the passage treats that kind as an agent, as the definition says, and partly when it only appears as a subject, a user or an object of care.
- The authors' own procedure for searching, sorting and coding literature is not a decision style of the work. Answer no.

## Step 2. Add what the scores missed: `missed`

Any agent or decision style that the work shows and the list leaves out: {`concept`, `quote`, `id`, `why`}. Use the names and definitions in `concepts.md`. If none fits, give the work's own term under `outside`.

## Step 3. Assess: `assessment`

One object for each decision style with `work_shows` yes or partly, or added in Step 2: {`concept`, `agent`: who decides this way, `status`: commitment, proposed or reported, `case`: own (what the authors did or propose), reviewed (a project or study that the work reviews) or background (an example from biology, philosophy or elsewhere that no design project involved), `control`: one of the six labels below, `why`: one sentence, `quote`, `id`}. Then `overall`: the label that fits the typical own or reviewed case, with one sentence, and `exception`: the own or reviewed case in which other beings decide most, or an empty string. Background cases never decide either.

- humans decide, using information about other beings
- humans decide, without information about other beings
- humans represent other beings
- other beings choose between options that humans set
- other beings decide for themselves
- the work shows no decision (use this also when humans only learn from other beings or send them signals)

## Record

Add the keys `scored`, `missed` (a list, which may be empty), `outside` (a list, which may be empty) and `assessment` ({`styles`: the list, `overall`: {`control`, `why`, `quote`, `id`}, `exception`: {`text`, `quote`, `id`}}) to the same JSON object as Template 1. The wording rules of Template 1 apply here too.
