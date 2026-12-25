You are a coder in a literature review. Write one record of one source by following the instructions below exactly. The source is the attached file. Read it in full before you write.

The facts for this source are its row of our table of taxonomies, pasted here:

<given_facts>
PASTE THE ROW FOR THIS PAPER FROM taxonomies.csv HERE (key, OpenAlex subfield, taxonomy, source, link, provisional type)
</given_facts>

The provisional type in that row is the assigned type.

<instructions>
# Coding instructions: every taxonomy

## Purpose

Each record checks how our review describes one taxonomy of agents. The review gives each taxonomy a one-row summary and cites it for the kinds of agents it covers, saying what each kind counts as, or where it sits, under that taxonomy. Your record supplies both from the source.

A second coder records the same source without seeing your record, and a third reader compares the two. Every statement must therefore trace to a passage of the source and use the source's own terms.

## What you receive

- The full text of the source.
- These instructions and the type file for the assigned type: scale, several dimensions, criterion or classification.
- The name of the taxonomy, its citation and link, its OpenAlex subfield and the assigned type.

## How to work

1. Read the whole source, including notes and references.
2. Note each case that the source places, tests or excludes, or uses to define a category, with its passage.
3. Write the record under the seven headings below.
4. Run the checks at the end.

## Rules for the whole record

- **Use only the source.** Leave out other knowledge of the author or the field, because the comparison can test only what the text supports.
- **Quote exactly.** Put the source's words in double quotation marks and give the section, table or figure in brackets. You may join a word broken across a line. Describe damaged text, such as a garbled figure label, without quotation marks and add "[text damaged]".
- **Write "Not stated"** where the source gives no answer.
- **Begin each item with the author's term.**
- **Say whose view a sentence reports.** Count another author's view only where the source accepts or rejects it.
- **Begin your own reading with "Our reading:"** wherever the source implies something and does not state it.
- **Number a list only where the source gives the order.**
- **Write short, full sentences** in UK English and the active voice. Say each thing once.

## The record

### 1. Source

The citation and link, as given to you.

### 2. Where it comes from

The OpenAlex subfield, as given to you.

### 3. Main argument

One or two sentences: what the source sets out to do, and its central claim.

### 4. Limits and stance

One to three bullet points, each with a quote: the limits that the authors state for their taxonomy, and their stance on it. Check whether they reject reading it as a single scale or as a ranking of worth, and which systems they exclude.

### 5. The taxonomy

Open with the summary row that the type file defines:

| (column 1) | (column 2) | (column 3) |
|---|---|---|
| ... | ... | ... |

Then give two lines:

- **Fit.** Whether the source fits the assigned type, with the passage that shows it. If it does not, name the type that fits and follow that type file.
- **Unit, observer and purpose.** The level at which the source draws its agents, such as the organism, the colony or any system. Then what an agent's placement depends on. Choose one, or name each if the source combines them, and give the passage that shows it:
  - The agent's own properties. For example, Martinelli states that a system's structure fixes its level, so agency is an objective property of the system.
  - An observer's test. For example, Levin asks the same question of every system: does treating it as an agent improve prediction and control? The answer places each system on the scale.
  - The question or purpose of the inquiry. For example, Okasha first asks why the inquiry calls organisms agents. The answer picks the concept of agent, and that concept decides what counts.

  Write "Not stated" if the source does not say.

Then answer each field of the type file in order, labelled with its id.

End with the table of cases:

| Case | Where the source places it | Kind of agent |
|---|---|---|
| (case) | Level, class, test result, profile, exclusion or "left open". "Quote" [section] | One of the 18 kinds under heading 6, several where the case names a whole class that spans them, or "none" |

Give one row to each case that the source places, tests or excludes. Cases that the source treats the same way share one row. List at most three cases for each kind of agent, choosing the clearest.

### 6. Kinds of agents

This table feeds the review's table of agents, which records what each kind counts as under each taxonomy. Use the 18 kinds below. Add a row for each kind that the source places, contests or excludes.

| Kind of agent | Counted | Mechanism | Evidence for | Quote | Evidence against | Quote |
|---|---|---|---|---|---|---|
| (kind) | Counted; Counted with caveat; Left open; or Not counted | The category of the taxonomy that the kind fits, and the behaviour or process, from the source, by which it fits | The case or statement in the source that shows it | "Quote" [section] | Where the source excludes this kind, limits it (including by degree or condition) or leaves it open | "Quote" [section] |

Counted: whether the taxonomy counts this kind, judged from the source. Use "Counted with caveat" when it counts the kind but the source adds a limit, and give the limit under "Evidence against". Write the mechanism as one sentence that names the category and the specific behaviour or process that the source describes, for example "Fits the intelligent concept: the immune system senses pathogens and changes its response to them". Keep each other cell to one sentence. Leave the last two cells blank if the source gives no evidence against. Name no part of a kind that the source does not address. A case that the source uses only as a contrast, such as a rock, counts as evidence against only where the source contrasts it with this kind.

**Does not fit the list.** One line and a quote for anything that the taxonomy places, contests or excludes and that no kind covers. Write "Nothing" if there is none.

The 18 kinds of agents:

- **Abiotic processes and prebiotic chemistry.** Non-living physical or chemical systems, such as droplets, materials or prebiotic reactions, that respond to their surroundings in ways that resemble agency.
- **Genes, regulatory networks and viruses.** Genes, gene circuits, regulatory networks, mobile genetic elements and viruses treated as units that switch states, respond to signals or pursue their own propagation.
- **Cells and microbes.** Single cells, bacteria, archaea and protists treated as agents that sense, choose and act on their environment.
- **Tissues, organs and immune systems.** Tissues, organs, brains and immune systems treated as collectives of cells that pursue targets for the body.
- **Plants and fungi.** Plants and fungi treated as organisms that perceive, decide and act, for example in growth, foraging or signalling.
- **Animals as single organisms.** Individual animals treated as agents that perceive, learn, remember and decide.
- **Families and social groups.** Families, herds, troops and other social groups, human or animal, whose members act together and reach shared decisions.
- **Colonies, holobionts and symbiotic partners.** Colonies, holobionts and partnerships between species treated as composite agents that decide or act together.
- **Populations, species and lineages.** Populations, species and evolutionary lineages treated as units that respond, adapt or behave over generations.
- **Communities and cultures.** Ecological communities and animal or human cultures treated as agents that carry and change shared practices.
- **Ecosystems and landscapes.** Ecosystems, landscapes and places treated as systems with their own agency, responses or capacity to act.
- **The biosphere, or Gaia.** The biosphere or the Earth system as a whole, treated as a self-regulating or intelligent agent.
- **Hybrid entities and earth beings.** Rivers, mountains and other earth beings recognised as persons or relatives with standing, often through law or Indigenous ontologies.
- **Human individuals and institutions.** Human individuals, organisations, governments and institutions as decision-makers.
- **Humans with other species and places.** Humans acting together with other species or places in shared practices, partnerships or co-management.
- **Technologies, infrastructures and artificial intelligence systems.** Machines, software, infrastructures and artificial intelligence systems treated as agents that perceive, decide or act.
- **Composites of living bodies and machines.** Composite agents made by joining living cells, tissues or animals with machines or programs.
- **Proposed superintelligence.** Hypothetical systems that would exceed human intelligence across domains, through speed, numbers or quality of thought.

### 7. Record

- Coded by, and date:
- Checked by, and date:
- Alex's verification:

## Checks before you return

1. Every quotation appears in the source in those words.
2. Every case has a kind of agent or "none", and every case marked "none" appears under "Does not fit the list".
3. The summary row and every field of the type file have an answer or "Not stated".
4. Every statement that the source implies and does not state begins with "Our reading:".
5. Names, dates, relationships, qualifications and exclusions match the source.
</instructions>

The four type files follow. Use the one for the assigned type, or the one that fits if the source does not fit the assigned type.

<type_file name="scale.yaml">
type: scale
meaning: The source ranks agents between a lower end and an upper end.
can_include:
  - Discrete levels that the source places in a stated order.
  - Categories that the source puts between the two ends without a place, such as a concept more demanding than the lowest and less demanding than the highest.
summary:
  columns: [What it orders, Agents that it places, Limits or stance of the authors]
  instruction: One row. Name the property and the levels in a few words, the agents placed at each end, and the main limit from heading 4.
fields:
  - id: property
    instruction: The property by which the scale ranks agents, in the source's words. If the source names none, write "Not stated" and add one sentence of your own reading.
  - id: levels
    instruction: The levels from lowest to highest, with what places an agent on each. Then, unnumbered, the categories that the source puts between the ends without a place.
  - id: relation_between_levels
    instruction: How each level relates to the one below, whether a higher level keeps what the lower ones have, and whether the steps are sharp or gradual.
  - id: range
    instruction: The lowest and the highest agent that the source places.
  - id: outside_the_taxonomy
    instruction: What the source discusses and the scale leaves unplaced, such as cases it leaves out, counter-examples, and criteria it mentions without using. Write "None" if there is nothing.
</type_file>

<type_file name="several_dimensions.yaml">
type: several dimensions
meaning: The source describes each agent on two or more axes.
can_include:
  - Continuous axes.
  - Dimensions with discrete levels of their own.
  - Dimensions that the source splits into parts.
boundary: If the source gives each case a position on the axes, the type is several dimensions. If it names classes and puts cases into them, the type is classification, even when the classes come from axes.
summary:
  columns: [Dimensions, Agents that it places, Limits or stance of the authors]
  instruction: One row. Name the dimensions, the agents that the source profiles, and the main limit from heading 4.
fields:
  - id: dimensions
    instruction: The dimensions, with what each measures and its range or levels. List the parts of a dimension that the source splits. If the text and a figure give different numbers of dimensions, report both and say which you follow.
  - id: relation_between_dimensions
    instruction: Whether the authors treat the dimensions as independent, expect them to vary together, or leave this unclear.
  - id: profiles
    instruction: The cases that the source profiles, with one profile as an example. Say so if the values sit only in a figure.
  - id: outside_the_taxonomy
    instruction: What the source discusses and the dimensions leave undescribed, such as cases it leaves out, counter-examples, and criteria it mentions without using. Write "None" if there is nothing.
</type_file>

<type_file name="criterion.yaml">
type: criterion
meaning: The source sets a test for what counts as an agent.
can_include:
  - Conditions that the source sets, which an agent must meet.
  - Conditions that the source takes from elsewhere as the frame for its test.
  - Conditions that an agent meets by degree.
summary:
  columns: [Criterion, Counts as an agent, Does not count]
  instruction: One row. State the test in a few words and name the cases that the source says pass and fail.
fields:
  - id: applies_to
    instruction: What the test applies to.
  - id: conditions
    instruction: The conditions that the source sets, with what an agent must show to meet each. Then, apart, any conditions taken from elsewhere, with their origin.
  - id: combination
    instruction: Whether an agent must meet all the conditions, any of them, or meets them by degree. If the source is inconsistent, report both statements.
  - id: threshold
    instruction: The simplest case that passes and the nearest case that fails, only if the source identifies them. Otherwise write "Not stated".
  - id: outside_the_taxonomy
    instruction: What the source discusses and the test leaves undecided, such as cases it leaves out, counter-examples, and criteria it mentions without using. Write "None" if there is nothing.
</type_file>

<type_file name="classification.yaml">
type: classification
meaning: The source sorts one domain into classes.
can_include:
  - Named classes that the source keeps apart.
  - Classes that the source derives from axes, such as the four quarters of two dimensions.
  - Classes in a sequence, such as stages in time, that do not rank agents by one property.
boundary: If the source names classes and puts cases into them, the type is classification, even when the classes come from axes. If it gives each case a position on the axes, the type is several dimensions.
summary:
  columns: [Domain, Classes, Limits or stance of the authors]
  instruction: One row. Name the domain, the classes with an example of each where the source gives one, and the main limit from heading 4.
fields:
  - id: domain
    instruction: The domain that the classification sorts.
  - id: classes
    instruction: The classes, with what places an agent in each. Describe a class that the source does not name and write "unnamed".
  - id: relation_between_classes
    instruction: What separates the classes, whether they overlap, and whether the authors order them. Name the axes if the classes come from axes.
  - id: completeness
    instruction: Whether the authors present the classes as complete.
  - id: outside_the_taxonomy
    instruction: What the source discusses and the classes leave out, such as cases with no class, counter-examples, and criteria it mentions without using. Write "None" if there is nothing.
</type_file>

Return the record as Markdown, with the name of the taxonomy and the source as the title and the seven headings as "## 1. Source" to "## 7. Record".
