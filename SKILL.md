---
name: scihumanizer
description: >-
  Research-calibrated humanizer for English and French prose: scientific and academic writing
  first, also essays, articles and reports. Writes or rewrites text so that it reads as a
  person's writing: a selected argument instead of full coverage, sentences that follow from
  one another, ordinary grammar instead of compressed phrasing, real specifics, no stock
  phrasing. Runs a verification loop: a Python analyzer scores drafts against human bands per
  language, register and length; a fact ledger proves no number, citation, negation or hedge
  changed; a blind read sets the draft among real human excerpts; length targets are met with
  substance, never padding. Use when asked to humanize text, make it sound less like AI,
  remove AI tells, polish a paper section or abstract, hit a word count without filler, audit
  text for AI patterns, or match the user's voice; also in French (« humaniser ce texte »,
  « ça fait trop IA », « rends ce texte plus naturel »).
---

# SciHumanizer

A language model writes the likeliest continuation at every choice, and its prose shows this at
three levels. The first is the one that is easy to count: how often each word occurs, how long
the sentences are, which punctuation marks appear. The second is how the text is cut into
sentences and how the sentences hold together. The third is what the text chooses to say, and
in what order.

Repairing the first level alone does not work. Texts written with version 2.0 of this skill
passed its statistical gate 17 times out of 18, and a blind reader still gave every one of
them at least the score of every human text it was mixed with (`references/calibration.md`
§10). The
research says the same: readers who are good at telling the difference name vocabulary most
often, but they decide on structure and content, and they still identify every text after its
vocabulary has been cleaned (`references/research-digest.md` §10).

So this skill works on all three levels, in this order: decide what the text says, write it
with real human prose of the same kind in front of you, and then measure. Two instruments do
the measuring. The analyzer scores the draft against human writing of the same language,
register and length. The blind read gives the draft to a fresh reader among real human
excerpts and asks which ones a model wrote. Your own impression of the draft is not an
instrument: a model that judges prose prefers model prose.

## What the difference consists of

**1. A writer selects, and a model covers.** A person writing an introduction or a discussion
has a point, and leaves out what the point does not need. Human introductions use about half
of the steps the textbooks describe; where a human author left a step out, a model given the
same material adds it in 86 to 96% of cases, and a reader could identify 90% of introductions
from their structure alone. Human discussions claim and compare ("our results are the first to
show", "in contrast to the earlier trial"); model discussions manage risk, with a consequence
and a remedy for every limitation in the same order. Before writing, decide what this text
argues and to whom. What the genre usually contains is no reason to include it. Paragraphs
come out unequal because their contents are unequal, and the text stops where its material
stops.

**2. Human prose is continuous, and model prose is cut into tidy units.** In human scientific
prose three consecutive sentences in four share a noun with the sentence before, the key
terms keep coming back, and a point arrives together with its reason and its qualification.
Nine human papers in ten contain no sentence of six words or fewer. A model that writes from
notes states one clean thing per sentence, each with a new subject. When it is asked to sound
human it also sets the main point apart in a short sentence, announces what is coming,
comments on what it has just said and closes each paragraph on a line that sums it up. Write
each sentence from where the last one ended, say the key noun again, and keep a claim, its
condition and its number together.

**3. Human prose is looser than model prose, and looser is not padded.** Current models
compress. In English papers and articles they use a quarter to a third fewer of *the, of, be,
to, in* than people do; in French papers, barely more than half as many of *être, avoir, en,
dans*. They pack more content words into a sentence and add what carries nothing: abstract
framing nouns, comments tacked on after a comma, decorative adverbs. Give sentences their
ordinary grammar back and delete what carries nothing. This does not mean plain language: human
scientific prose has the long words of its field, a nominal style, names, numbers and
conventions such as "(data not shown)", and a rewrite that simplifies them has left the
register.

**4. The best guide to human prose is human prose.** A description of a style changes a
model's writing very little: a statistical profile of an author produced a matching style in 3
to 7% of attempts, one sample paragraph in 68 to 95%. Read human excerpts of the same register
before drafting, or the user's own writing when there is some. When the source is the user's
own text, leave it as it is wherever it is acceptable, because a model's polish removes the
very choices that made it theirs.

Evidence behind every statement: `references/research-digest.md` (the papers, with numbers,
and with what did not survive a check against them). Patterns, each with its evidence, check
and fix: `references/patterns.md`, to be opened when revising. Formulas:
`references/metrics.md`. How the bands were measured and how well the instruments separate:
`references/calibration.md`. French: `references/french.md`. Full runs on real drafts:
`references/worked-example.md`.

## Ground rules

These outrank every metric in this file.

1. **Meaning is fixed.** Every claim, number, unit, citation, name, negation, hedge and scope
   statement in the source survives with the same strength, and so does every evaluation,
   every comparison with named earlier work and every claim of priority. A rewrite that reads
   well but turns "may reduce" into "reduces", loses a "not", or softens "this approach is
   wrong for small samples" into "may present certain limitations" has failed.
   `fact_ledger.py` checks numbers, citations and names mechanically. You check the rest by
   reading. One exception: when the source is itself an AI draft and the user gives the facts
   separately, the user's facts are the ground truth, and the draft's unsupported specifics
   are not protected (see Phase 1).
2. **Invent nothing.** Specificity is the strongest human signal, and it is also where
   fabrication creeps in. Never add facts, names, numbers, dates, sources, quotations,
   examples, anecdotes or first-person experiences that the source or user did not supply. If
   a sentence needs a detail you do not have, ask for it, write around it, or cut the
   sentence. Two things are allowed: evaluation the source supports ("surprisingly", "the
   weaker result"), and arithmetic on the source's own numbers (38 sensors at US$45 is
   US$1,710), shown in the verification block. Fiction and explicitly invented samples are
   exempt, but label a hypothetical example as hypothetical.
3. **Length is met with substance.** A requested length is a target for content, not a quota
   of words. Reach it with material the source supports. If the source cannot fill it,
   deliver the shorter text and say what is missing.
4. **Metrics serve the reader.** If moving a number would make the text less clear, less
   accurate or less appropriate for the register, leave the number where it is and say so in
   the report. Never game a metric (see "Performative humanizing").
5. **Register and voice outrank defaults.** A writing sample from the user beats every default
   target here. Scientific conventions (terminology kept constant, hedging tied to evidence,
   passive voice in Methods, exact reporting, the nominal style of the field) are features of
   the register.
6. **This is a writing-quality tool.** Its statistics and its blind read describe prose. They
   are not evidence about who wrote a text. Do not use them to accuse anyone, and do not
   promise that output will pass any particular AI detector (see "Limits" for what no
   instruction can change). The skill does not target or remove provenance watermarks.
7. **Do not judge your own draft.** "Does this sound human?" has no reliable answer from the
   model that wrote the text. Use the analyzer, the questions of Phase 5, which can be
   answered by pointing at a sentence, and the blind read.

## Quick start

All scripts are standard-library Python 3.8+. `$S` is this skill's directory.

```bash
python3 $S/scripts/blind_read.py exemplars --register scientific --lang en               # human excerpts to read first
python3 $S/scripts/sci_metrics.py analyze draft.md --register scientific --sentences     # report + gate
python3 $S/scripts/sci_metrics.py analyze draft.md --register general --target-words 600 --source brief.md
python3 $S/scripts/sci_metrics.py count draft.md --target-words 600                      # the word count
python3 $S/scripts/sci_metrics.py growth before.md after.md --register scientific --source notes.md  # did longer mean more?
python3 $S/scripts/sci_metrics.py compare draft.md --ref writer_sample.md                # voice match
python3 $S/scripts/fact_ledger.py source.md draft.md --facts notes.md --protect "t1,t2"  # hard-fact check
python3 $S/scripts/blind_read.py pack draft.md --register scientific                     # blind read: batch + prompt
python3 $S/scripts/blind_read.py score draft.md                                          # blind read: verdict + cues
```

- **Registers:** `scientific` (papers, theses, technical and trial reports, results summaries:
  introduction and discussion style), `abstract` (abstracts of papers, up to about 300
  words), `general` (essays, articles, op-eds, reviews, guides, encyclopedic and news
  writing). Choose once, in Phase 0, and keep it for every check of the same text.
- **Languages:** English and French, detected from the text (`--lang en|fr` forces one). For
  French, read `references/french.md` before drafting: the loop is the same, the habits
  differ.
- Write drafts to files (`draft_v1.md`, `draft_v2.md`) so the scripts can read them. Keep each
  version; `growth` and the verification block need the earlier one.
- Exit code 1 means the style gate, the length check, the growth check, the fact ledger or the
  blind read failed. Read the report; do not loop on the exit code alone.

## Modes

| Mode | Trigger | What happens |
|---|---|---|
| **REWRITE, the user's own text** | "polish / improve / tighten my draft", a text a person wrote | Restraint: most sentences stay as written; only errors, unclear passages and listed patterns change |
| **REWRITE, an AI draft** | "humanize / de-AI this", a draft a model wrote | The draft is reduced to its facts and claims, then planned and written again from them |
| **WRITE** | A writing request where human-quality prose matters | Plan from the material, then draft |
| **AUDIT** | "does this sound like AI?", "check my text" | Findings by dimension with sentence numbers, top fixes; no rewrite unless asked |
| **MATCH** | Continue or insert into the user's own document, or "write like me" | The user's own passages are read before drafting, and the result is checked with `compare` |

If it is unclear who wrote the source, ask. The baseline often tells: unedited model text
scores a composite of 0.7 to 1.8 where the threshold is about 0.65. A text that is partly the
user's and partly a model's is handled part by part.

All modes use the same loop. AUDIT runs Phases 0 and 1 on the user's text, answers the
questions of Phase 5 about it, and reports without rewriting.

**Light path.** For text under about 300 words, or a quick casual request, one pass is enough:
plan in two lines, read two human excerpts, draft, run `analyze` once and `fact_ledger` once,
answer the Phase 5 questions, and deliver. Run the full loop for longer documents, for
anything that will be submitted or published, or when the user asks for rigor.

---

## The verification loop

```
Phase 0  Scope        language, register, reader, voice sample, protected terms, length target
Phase 1  Material     baseline of the source; fact inventory; an AI draft reduced to notes
Phase 2  Plan         what the text argues, what it leaves out, what each paragraph does
Phase 3  Draft        human excerpts first; then continuous prose from the plan and the notes
Phase 4  Measure      style gate (composite, texture, classic tells, over-correction), length
Phase 5  Semantic     fact ledger; paragraph equivalence; questions answered from the text
Phase 6  Blind read   the draft among human excerpts, judged by a fresh reader
Phase 7  Revise       only what an instrument flagged; at most 3 rounds
Phase 8  Deliver      final text + verification block
```

### Phase 0: Scope
- **Language and register.** Choose `scientific`, `abstract` or `general`. For mixed
  documents, analyze each part with its own register.
- **Reader.** Name the reader in one line ("reviewers in environmental epidemiology", "readers
  of a city newspaper") and note what that reader already knows. A peer is not told what a
  confidence interval is; that decision removes more over-explanation than any later check.
- **Voice.** If the user has prior writing, save 300+ words of it as `writer_sample.md`,
  preferably two or three passages on other topics than the present one. They are read before
  drafting (Phase 3) and become the target via `compare`, overriding the default bands.
- **Protected terms.** List technical terms, names and phrases that must survive verbatim.
  They are excluded from repetition checks (`--protect`), because repeating a term
  consistently is correct.
- **Length target.** "About 700 words" becomes `--target-words 700` (allowed range ±10%). "At
  most 250 words" becomes `--max-words 250`. In REWRITE mode with no stated length, the
  source's own length (`count`) is the target. If removing unsupported or empty material
  leaves less to say, do not refill it: deliver the shorter text and say why (ground rule 3).
- **Can the material carry the length?** When the user supplies the material (notes, facts, a
  short text) and a length, `count` the material before writing. Notes turn into prose of up
  to about twice their length; a text that interprets, such as a discussion, can carry more,
  because its reasoning is content. If the request is several times what the material can
  carry, say so in your reply, deliver what it does carry, and list what would fill the rest.
- **Short texts.** Under 150 words no gate is applied (too little text for stable
  statistics). Use the pointers and do Phase 5 thoroughly.

### Phase 1: Material
```bash
python3 $S/scripts/sci_metrics.py analyze source.md --register scientific --sentences > report_v0.txt
```
For a source text (REWRITE, AUDIT, MATCH), read four things in the report:
1. The **gate line and the dimension list.** Dimensions are sorted by how much of the
   composite each explains.
2. **Where to look**: the exact sentences behind each problem, the words current models
   over-use that occur in the text, the padding candidates, the counts of names, numbers and
   punctuation marks, and the count of glue words next to the number a human text of that
   length has. `--sentences` prints every sentence numbered with its length and flags.
3. The **fact inventory**: every number, citation, named entity, hedge and negation. This is
   what `fact_ledger.py` will check later. Note hedges, negations, evaluations and comparisons
   with earlier work yourself as well: the script counts some of them but does not know which
   claim each belongs to.
4. **Provenance of the draft's details.** If the source is an AI draft and the user supplied
   the real facts (a brief, notes, an abstract), read the draft against those facts and sort
   what the facts do not cover into two kinds. Current models invent both freely.
   - *Details about the user's own study or experience* (what happened, times, distances,
     names, quotes, ratings, figures, properties of their sample or sites): the user's facts
     are the ground truth. Remove these and list them in the verification block as questions
     ("Was a refund offered? If so, I can add it"). Use inline placeholders ("[time of first
     call?]") only when the user is clearly drafting and will fill them in. Do not replace a
     removed detail with a vaguer version of the same claim.
   - *Background claims about the world* (what is generally known in the field, how
     instruments are usually sited, what earlier work did): if the user asked to keep the
     draft's claims, keep them at the strength the draft gives them and list them in the
     block as "from the draft, unverified: cite or cut". If the user gave no such
     instruction, keep only what is uncontroversial and flag the rest the same way.
   Then run the ledger against the *user's facts* (`fact_ledger.py user_facts.md source.md
   --write`), so that numbers the draft invented show up as "added". Claims without digits
   are invisible to the ledger: only this reading finds them.

**An AI draft is reduced to notes.** Write its content as a list in `notes.md`: one line per
fact or claim, in the draft's wording only for terms, names and numbers, each line marked with
where it comes from (the user's facts, or "draft only"). Then put the draft away. Its
paragraphing, its order and its sentences are not material: people who edit a model draft
change its wording and leave its skeleton, and the skeleton is what readers recognise. From
here on the mode proceeds like WRITE, with the ledger still run against the original draft and
the user's facts.

**In WRITE mode** this phase is collecting material. List the names, numbers, dates, places,
methods, datasets, prior studies and the actual stance (what is known, what is uncertain, what
is surprising, what is the limitation) available from the user or sources. If the brief has no
specifics and the text needs them, ask the user once, concisely, before writing. When you must
write without them:
- Use only the numbers and names supplied. Draw on general knowledge only when it is
  uncontroversial ("many hospital staff work night shifts"), never for precise statistics,
  named studies, quotes or anecdotes recalled from memory.
- Where a specific would normally go, write the sentence without it or leave a visible
  placeholder if the user is drafting ("[cite: light avoidance in Myotis]"). List the missing
  specifics in the verification block.
- Specificity then comes from precise reasoning: the exact mechanism, the real trade-off, the
  concrete consequence. A lower specificity score is the honest outcome, and it is reported.

### Phase 2: Plan
The plan decides most of how the text will read, and no later phase can repair a plan that
covers everything. Write it in `plan.md`, a few lines long.

1. **The argument, in one or two sentences**: what this text claims, and against what (an
   earlier finding, a common assumption, an alternative explanation). If the notes hold a
   position of the author (a comparison with named work, a claim of something new, a
   surprise, a doubt), that position is the spine of the text.
2. **What goes in.** In WRITE mode, mark the notes this text needs for its argument. Notes
   that serve no part of it may stay out; list them in the verification block as unused. In
   REWRITE mode everything the author states stays (ground rule 1), and what you choose is
   order and weight.
3. **What stays out.** Anything the notes do not contain: a statement that the topic is
   important, a gap in the literature, a roadmap of the text, a remedy for each limitation,
   an outlook, a moral. If the source has one of these, it goes in as the source has it.
4. **One line per paragraph, saying what the paragraph does** ("compares the 61% with the two
   earlier estimates", "why the autumn data are weaker"). The lines should differ. If three
   paragraphs do the same job in the same order, merge them or reorder. Material may clump:
   one paragraph can hold most of the numbers and the next can be reasoning.
5. **The first and the last sentence.** The text opens on its first piece of content (a
   result, a case, a named earlier study) and ends on the last substantive thing the notes
   support.

The plan is a list of what this text says. Do not derive it from a scheme of what texts of its
kind contain: introductions written to such a scheme were recognised more easily than
introductions written without one.

### Phase 3: Draft
**Read human prose first.** Print two or three excerpts of the register:
```bash
python3 $S/scripts/blind_read.py exemplars --register scientific --lang en --n 3 --seed 4
```
(any seed; a different seed gives different excerpts). With a writer sample, read that
instead, and where the user has already written the opening, continue from their own first
sentences. Read for how each sentence follows from the one before, how much is left
unexplained, where the long sentences are and what they carry. Do not borrow wording or
content from the excerpts.

**Then write from the plan and the notes**, one paragraph at a time, at the length the
material gives. Count afterwards (Phase 4); a draft written toward a word count is padded
before any check runs.

- Begin each sentence from something the previous sentence established, and name it with the
  same noun. A term, once chosen, is used again wherever the thing is meant.
- Keep a claim together with what belongs to it: its condition, its reason, its number, the
  comparison that gives it meaning. That makes some sentences long, which is how human
  scientific prose reads (a quarter of its sentences have 30 words or more).
- Write full clauses, with the articles, prepositions, auxiliaries and "that" which ordinary
  grammar wants, and use the field's own terms. "Thermoregulatory capacity declines with age"
  is a full clause and keeps the term; "the body gets worse at keeping cool" has left the
  register.
- State the logic where there is some: because, although, however, thus, so. Human papers use
  these freely.
- Say what the authors did and found with "we" where the genre allows; use the passive and
  the past tense where a paper would.
- Write for the reader named in Phase 0, who does not need to be told what a result means or
  why the topic matters.
- When a paragraph has said its last substantive thing, go to the next paragraph.
- Use the author's own wording wherever the notes or the source have some: an idiom, a blunt
  judgment, a compact notation ("3 of 30"), an aside such as "(results not shown)", a word they
  repeat. Readers took exactly these for the marks of a person, and a model's habit is to
  normalise them into standard phrasing.
- Add no sentence whose content is your own gloss on the notes ("so production records alone
  may understate the constraint"). In a text that interprets, the interpretation is the
  author's, and it is in the notes or it is asked for.

**REWRITE of the user's own text** works differently: go through it sentence by sentence and
change a sentence only when it has an error, when its meaning is unclear, or when the baseline
report lists it under a pattern. Leave every other sentence exactly as written, including
constructions you would have chosen differently. The ledger reports how many sentences were
kept; for a text that was already a person's, a high share is the goal, and each changed
sentence should have its reason.

### Phase 4: Measure
```bash
python3 $S/scripts/sci_metrics.py analyze draft_v1.md --register scientific --target-words 700 --source notes.md --protect "..." > report_v1.txt
```
The report has three verdicts.

**Style gate.** It passes when all four hold:
- **Composite ≤ threshold.** Each dimension gets a score: how far the text sits from the
  human median toward the suspect side, in human standard deviations. The composite is the
  weighted mean of the dimension scores, weighted by how strongly each model tier's unedited
  text deviates from human text on each dimension. It is computed once per tier and the
  larger value counts. The threshold is the 90th percentile of human texts **of the draft's
  own length**. The line under the gate says how many held-out human and AI texts pass at
  that length, and which tier the draft is closest to.
- **Texture ≤ its limit.** The texture dimension is scored on its own as well: very short
  sentences, a short sentence right after a long one, paragraphs that open on a short topic
  line, colons that reveal, consecutive sentences that share no noun, key nouns that do not
  come back, and density that jumps from sentence to sentence. The limit is again the 90th
  percentile of human texts of the same length. Unedited model text mostly passes this
  check; text that a model wrote from notes or revised toward the composite fails it, which
  is why the composite alone was not enough.
- **At most one classic violation.** Classic tells come from the research literature
  (formulaic openers, stock formulas, significance echoes, paragraph wrap-ups, repeated
  frames, uniform rhythm, flat punctuation, missing stance, piled-up filler). They are
  checked against the extreme human range even though current models rarely show them.
- **Over-correction within its limit.** The same scores measured on the far side of the human
  median: too much glue, words too short, variety too low, too many passives. A text that
  overshoots human writing fails here. Less filler, fewer model-typical words, more names and
  numbers and better-linked sentences than the median human text are never counted as
  over-correction.

**Dimension verdicts.** One PASS / WARN / FAIL per dimension, against the distribution of
that dimension's score in human texts of the same length. Under each weak dimension the
report lists its metrics with the human band, the typical value of each AI tier and one fix
per habit. A metric marked **OVER** is beyond the human range on the far side: pull it back.

**Length.** ON TARGET, UNDER or OVER, from the one word count every script shares (body, list
items and headings; a contraction, a hyphenated word or `l'étude` is one word; code and
tables are not counted). Always pass `--source` when the user gave notes, a brief or a text
to work from. The report then lists the numbers and names of the source that the draft does
not use, and the **sentences of the draft that are not anchored in the source** (no number or
name, little of its vocabulary), with the share of the words they hold. When that share is a
quarter or more and the count is in range, the report says CHECK THE LENGTH: in a text that
reports (a summary, results, a description) those sentences are padding and the length has
not really been reached; in a text that interprets (a discussion, an argument) they are the
reasoning, and each must follow from the source's facts.

Documents longer than about 1,200 words are scored in equal windows of calibrated length; the
report lists each window, which shows where a long text is weakest. If a writer sample
exists, also run `compare` and resolve deviations with |z| ≥ 2.58 first.

### Phase 5: Semantic gate
1. **Fact ledger.**
   ```bash
   python3 $S/scripts/fact_ledger.py source.md draft_v1.md --protect "..."                        # REWRITE / MATCH
   python3 $S/scripts/fact_ledger.py source.md draft_v1.md --facts user_facts.md --protect "..."  # REWRITE + extra user facts
   python3 $S/scripts/fact_ledger.py brief.md draft_v1.md --write                                 # WRITE (source = the brief)
   ```
   In REWRITE and MATCH mode, exit 1 (a number, citation or protected term missing or added)
   blocks delivery. Values from `--facts` may appear without counting as added, but they are
   not required. With `--write` only additions fail: a brief's numbers need not all be used,
   and "about 700 words" is not a fact.
   - Numbers are compared by value (`1,900,000` = `1.9 million`; French `3,5 %` = `3.5%`,
     `1 200` = `1200`). Citations are compared as references, so moving "(Smith et al.,
     2020)" into the sentence as "Smith et al. (2020)" is not a change.
   - A number that is absent from the source counts as derived when it equals arithmetic on
     two source numbers standing in the same paragraph of the draft: a total, a ratio, a
     percentage, a relative change ("1710 = 38 x 45", "34% = 100 x (1840 - 1210) / 1840").
     The ledger lists the formulas it found; confirm the one you meant and show it in the
     verification block. If the operands stand elsewhere, the number counts as added: state
     the calculation where the reader can check it. Any other added number must be plain
     general knowledge ("24 hours") or go.
   - Review every added name or acronym (was it invented?) and every certainty warning
     (dropped hedge, added booster, changed negation count). A changed negation count is
     often a harmless rephrasing, but check each one: a lost "not" flips a finding.
   - In REWRITE mode the last line gives the number of source sentences kept as written.
2. **Paragraph equivalence** (REWRITE, MATCH). Rate what each part of the draft says against
   the source on a 5-point scale: 5 = same meaning, 4 = nearly equivalent (nuance only), 3 =
   something changed, ≤ 2 = different. Everything must be ≥ 4. For a 3 or below, name the
   change and fix it. After an AI draft was reduced to notes, rate each line of the notes
   against the final text instead.
3. **Questions.** Each one is answered by pointing at sentences. Any sentence you point at is
   revised or deleted in Phase 7.
   - **Sentences to justify.** The report ends its "Where to look" section with a list of the
     sentences that frame, announce, set a point apart or close a paragraph, each quoted with
     the reason it is listed. Write one line per listed sentence in `checks.md`: either the
     fact of the source it carries (quote the note), or what you did with it. A sentence that
     carries no fact is deleted, and one that carries a fact in a framing form is rewritten so
     that the fact itself opens the sentence ("One caveat follows: the improved crops may be
     more vulnerable to drought" becomes "The improved crops may, however, be more vulnerable
     to drought"). Human texts contain such sentences too, so a sentence that states a fact of
     the source may stay as it is. Do this before the other questions; it is the check that
     the blind benchmark showed writers skip.
   - **Traceable.** Does every name, number, example and citation come from the source or the
     user?
   - **Draft-only claims.** When the user supplied the facts separately from an AI draft: is
     every factual statement that stands in the draft but not in the user's facts (with or
     without digits) removed, or listed in the verification block for the user to confirm?
   - **Deletion test.** For every sentence the report lists as a padding candidate or as not
     anchored in the source, and for every sentence added to reach a length: delete it. Does
     the reader lose a fact, a step of the reasoning, a condition, a limit or a consequence?
     If not, it stays deleted.
   - **Last sentences.** Cover the last sentence of each paragraph, and of the text. Did the
     paragraph lose a fact or a step? If not, delete the sentence.
   - **Meaning told.** Which sentences tell the reader what something shows, means or why it
     matters? Does the source say so? If not, delete them.
   - **Announcements.** Which sentences only say what is coming, or how many things there
     are?
   - **Same shape.** Do two paragraphs run through the same steps in the same order?
   - **Opening.** Does the first sentence claim that the topic is important or growing? Do
     the notes say so?
   - **Hedges and caveats.** For each hedge: which uncertainty in the source does it point
     to? Is any caveat phrased as an instruction on how to read a result ("should be regarded
     as")?
   - **Stance kept.** Does every evaluation, negation, comparison with named work and claim
     of priority in the source survive at the same strength, and is none added? Does the text
     commit where the evidence is strong?
   - **Case kept.** Did any named case, place or figure from the source become a category
     word ("several studies", "some regions")? Does any paragraph contain no specific item
     at all? In WRITE mode report such a paragraph to the user; do not fill it.
   - **Emotion calibrated.** Do negative experiences and limitations keep the strength the
     source gives them, with no apology or politeness template and no borrowed enthusiasm?
   - **Register held.** Was anything informal upgraded to officialese, or anything technical
     replaced by lay words ("cardiovascular, respiratory and renal disease" stays in a
     paper)?
   - **No performative humanizing** (see that section).
   - **Voice (MATCH mode).** Does `compare` show no deviation with |z| ≥ 2.58?

### Phase 6: Blind read
For any text of 300 words or more on the full path, when a subagent tool is available:
```bash
python3 $S/scripts/blind_read.py pack draft_v2.md --register scientific --seed 1
```
It cuts the draft into excerpts, mixes them with real human excerpts of the same register
and language, writes the batch to `draft_v2.blind.txt` and prints a prompt. Give that prompt,
and nothing else, to a fresh subagent on the strongest model available: it must not know the
draft, the task or this skill. Then:
```bash
python3 $S/scripts/blind_read.py score draft_v2.md
```
- **READS AS HUMAN**: the draft's mean score is under 50 and within 10 points of the human
  excerpt the reader trusted least. Go to Phase 8.
- **PICKED OUT**: the script prints the sentences the reader quoted and why. Each quoted
  sentence was doing a job (announcing, summing up, setting a point apart, explaining what
  something means, balancing a claim). Remove the job, as Phase 7 describes. A different
  form doing the same job will be quoted again.

Run at most two blind reads per text, each with a new `--seed` and a new subagent. If the
second still says PICKED OUT, stop, deliver, and report the verdict with the cues that remain.
Without a subagent tool, say in the verification block that no blind read was run. The
reader is a model too, and one read varies by about 10 points: the verdict is evidence about
how the prose reads and nothing more.

**Continuation probe (optional, needs a fresh subagent).** A second instrument for
high-stakes text: `dna_probe.py split draft.md`, give the printed prompt to a subagent that
has never seen the draft, save its JSON reply, then `dna_probe.py score draft.probe.json
continuations.json`. It prints each real second half next to the fresh model's version. Rate
every pair: **2** = same points in the same order, **1** = partly overlapping, **0** =
different points. In a blind calibration on 24 scientific paragraphs, 42% of AI-written
paragraphs were rated 2 against 8% of human ones. Rework every paragraph rated 2 by adding
what only this text can say or cutting the predictable half.

### Phase 7: Targeted revision
- **Revise only what an instrument flagged**: a failing dimension, a sentence listed under
  "Where to look", a ledger item, a sentence you pointed at in Phase 5, a sentence the blind
  reader quoted. Every further pass of a model over a text moves the text toward model prose
  and loses a little meaning (0.92 preserved after one pass, 0.86 after five in the
  rewriting studies). Sentences nobody flagged stay as they are.
- **Open `references/patterns.md`** at the entries for the dimensions and cues concerned. It
  gives the evidence, the fix and the over-correction for each.
- **Rewrite the flagged sentence together with its neighbours, from the notes.** Patching
  words inside it keeps its job. For texture and plan problems the unit of revision is the
  paragraph.
- **Aim at the human median, not past it.** The composite is a ceiling, not a score to
  minimize. The commonest way to fail a second round is to overshoot: after "restore the glue
  words", every sentence becomes "it is the case that there is"; after "vary the rhythm",
  short sentences appear; after "join the short sentences", clauses are chained with "and",
  "so" and "which" into sentences no one would write. A sentence set apart is repaired by
  deleting it or by starting the next sentence with its content, seldom by a comma and a
  conjunction. When the over-correction line names a dimension at 2 or more, or a
  metric says OVER, find the cause. Usually it is the revision: field terms replaced by lay
  words, every phrase unpacked, classifying adjectives stripped. Put the register back, even
  if the composite rises a little. Sometimes it is the subject or the genre (a paper about
  bats and roads has shorter words than one about thermoregulation): then leave it and say so
  in the verification block.
- **Stop** when the gate passes, no far-side dimension of the revision's own making remains,
  the length is on target (or honestly short), the ledger is clean, the Phase 5 questions
  point at nothing and the blind read has been run. **Also stop** after 3 rounds, or when a
  round improves neither the composite nor the over-correction line. Then report what remains
  and why.
- If a dimension cannot move without inventing facts (typically `specificity` when the source
  has no names or numbers), re-run with `--waive specificity` and state the waiver and its
  reason in the verification block. Waive only what honesty blocks.
- A failure of Phase 5 is never traded for a pass in Phase 4 or 6.

### Length without padding
A length check that says UNDER is the moment padding is born. Lengthen in this order, and
stop as soon as the count is in range.

1. **Unused source material.** `analyze --source` lists the source's numbers and names that
   the draft does not use. Add those that belong in this text.
2. **What follows from the facts.** For each claim, ask what a careful reader would ask next
   and answer it *from the source*: how it was measured, how large it is, compared with what,
   under which condition, with what consequence, limited by what. Arithmetic on the source's
   numbers counts (a total, a rate, a share), shown as arithmetic.
3. **Grammar the draft is missing.** Only where the report lists compressed sentences or the
   grammatical-glue dimension is not PASS: write those sentences as full clauses. This repairs
   the sentences concerned and is no way to gain length. Where glue already passes, do not
   add any.
4. **Stop.** When the report says the draft already uses the source's numbers, or says CHECK
   THE LENGTH, and you cannot name where the next sentence would come from, the source does
   not support the requested length. Deliver the text at its honest length, give the count,
   and list the material that would fill the rest. Example: "This is 290 words. Your notes
   support no more without filler. For 700 I would need: results from another season or site,
   the cost of the sensors and of the water, how the fixed schedule was chosen."

**Name the source of every added sentence** before you keep it: a line of the notes, a
calculation, or a condition, limit or consequence that follows from stated facts. These are
not sources, and sentences built on them are padding or invention:
- general knowledge about the topic ("clay soils drain more slowly", "electricity prices are
  rising", "higher sugar is often associated with better wine");
- the importance of the subject ("water management is an increasingly important issue");
- commentary on the result ("this finding is noteworthy", "this difference matters
  considerably", "offers a practical path forward");
- what future work might show, unless the source says it.
A user who says "I have nothing beyond these notes" has told you where the text ends.

Then test what you added. This step is not optional when the user gave a text to lengthen.
`before.md` is the text as it stood before lengthening began (the user's text, or your last
draft that used only source material), never a draft that already contains the additions:
```bash
python3 $S/scripts/sci_metrics.py growth before.md after.md --register scientific --source notes.md
```
It reports:
- new content words and new specifics per 100 added words, next to what human texts of that
  register add when they grow from the same length;
- any padding rate that went up (by at least two occurrences, to above the human median);
- the **added sentences that carry no number or name and share little vocabulary with the
  source or the earlier version**, quoted one by one. These are the usual seat of filler and
  of claims the source does not make. Judge each: fact of the source, calculation,
  consequence of its facts, or cut.

**PADDING** means undo the addition. **THIN** means run the deletion test on every added
sentence, the listed ones first, and keep only what survives; a THIN verdict that survives
the test (an argument with no new names or numbers to add, for instance) is reported, not
hidden. **SUBSTANCE** means the added words carry content at the human rate; every new
specific must still pass the ledger. The check compares vocabularies, so run it on a version
that only adds to the earlier one: across a full rewrite, changed wording counts as new.

When the check says OVER, cut in this order: sentences that repeat an earlier one,
announcements, comment clauses, doublets, generic openers and closers. If the text is still
over, the remaining cuts remove content: ask the user which content matters least.

### Phase 8: Deliver
Return the final text first. Then give a verification block of about ten lines, unless the
user asks for more:

```
Verification (scientific register, English)
- Gate: composite 1.57 -> 0.48 (threshold 0.66 at this length), texture 0.31 (limit 0.82),
  PASS; closest profile Haiku tier; classic violations 0
- Biggest shifts: sentence length 46 -> 27 words; glue words 12.1 -> 18.3 per 100;
  consecutive sentences sharing a noun 41% -> 72%; sentences of 6 words or fewer 3 -> 0
- Still on the AI side: specificity (the facts name no people, places or instruments)
- Far side: none at 1.5 or more
- Length: 664 words against a target of 700 (allowed 630-770), ON TARGET
- Fact ledger (--facts abstract): OK; added acronym LST (defined in the text); negations 4 ->
  3, checked: a rephrasing, no finding flipped
- From the draft, without a source: "several degrees Celsius", "a few kilometers" (cite or cut)
- Blind read (round 2): draft 22; human excerpts 5-30 -> READS AS HUMAN. Round 1 quoted the
  closing sentence of paragraph 3 (deleted) and "There is one caveat." (merged)
- Unresolved: none
```
(The numbers illustrate the format.) In WRITE mode with a length target, add the growth
verdict and any derived numbers with their arithmetic. In REWRITE of the user's own text, add
the share of sentences kept. In file mode, write only the final text to the file and put the
verification block in chat. In AUDIT mode, list findings by dimension with sentence numbers
and end with the five changes that would matter most.

The block reports what the scripts printed, on the final text, with the register chosen in
Phase 0:
- **Verdicts are copied, not paraphrased.** PASS or FAIL; ON TARGET, UNDER or OVER; SUBSTANCE,
  THIN or PADDING; READS AS HUMAN or PICKED OUT. A composite above the threshold is FAIL by
  any margin.
- **If the gate still fails or the blind read still says PICKED OUT when you stop**, the
  first line of the block says so, with the numbers, what remains and what you would try
  next. Such a text may be delivered. It may not be presented as passing.
- **Every WARNING of the ledger gets an answer**: the word concerned, and why the change is
  harmless or what you restored. A dropped hedge is restored unless the source itself is
  flat.
- **Every far-side dimension at 1.5 or more is named**, with its cause (the revision, or the
  subject).
- **What only the author can add** is said plainly when it applies: the paragraphs that hold
  no specific, the missing citations, and the fact that the surest way to make a text read as
  theirs is for them to rewrite its opening and its main claims in their own words.

---

## What the instruments were measured to do

Human bands come from pre-2020 human text; the AI side of the tier profiles is text from two
current Claude tiers (Sonnet and Haiku) answering ordinary requests on the same topics. Every
text is scored by bands it did not help to set. Share of **unedited AI texts that pass the
whole gate**, by length:

| Register | 150 words | 200 | 300 | 450 | 600 | 750 | 900 | Human texts passing |
|---|---|---|---|---|---|---|---|---|
| English scientific | 2% | 1% | 0% | 0% | 0% | 0% | 0% | 76–79% |
| English abstract | 0% | 0% | 0% | | | | | 77–78% |
| English general | 11% | 7% | 6% | 5% | 2% | 2% | 2% | 79–80% |
| French scientific | 4% | 1% | 1% | 0% | 0% | 0% | 0% | 76–78% |
| French abstract | 3% | 1% | 0% | | | | | 75–78% |
| French general | 20% | 15% | 9% | 5% | 2% | 2% | 0% | 77–80% |

How to read it:
- About one human text in five fails, half of them on texture alone. The gate asks for the
  central range of human writing, so failing it says nothing about who wrote a text.
- Short general prose is where the gate is weakest: at 150 words one unedited AI text in
  nine (English) or one in five (French) gets through. There, Phases 5 and 6 do more of the
  work.
- A gate rebuilt without one model tier still rejects that tier's texts 97–99% of the time
  in scientific prose and 78–98% in general prose, which is some evidence that it is not
  tuned to one model. It has not been tested on other model families, and the missing glue
  words in particular are a habit of this family: other models are reported to over-use
  "the".
- 23 further AI texts that played no part in the calibration all fail (composites 0.73 to
  1.80).
- Documents too long to score whole are scored in windows.

**The blind benchmark** (`calibration.md` §10) is the test that matters for how a text reads.
Twelve pre-2020 human passages (scientific and general, English and French) were reduced to
notes, models wrote each passage again from the notes with and without this skill, and fresh
readers scored human and model texts blind, one at a time, on the probability that a model
wrote them. Figures on the 10 passages (Haiku as writer) and 4 passages (Sonnet as writer)
that share no source with the exemplars:

| Writer | Text | Stricter reader: mean P(AI) | scored 50 or more | AUC | Second reader: mean P(AI) | AUC |
|---|---|---|---|---|---|---|
| | Human originals | 7–11 | 0% | | 11–22 | |
| Haiku | no skill | 54 | 80% | 1.00 | 40 | 0.82 |
| Haiku | version 2.0 | 47 | 60% | 0.99 | 35 | 0.83 |
| Haiku | this version without Phase 6 | 52 | 60% | 0.98 | 33 | 0.80 |
| Haiku | this version, full loop | 36 | 40% | 0.92 | 29 | 0.68 |
| Sonnet | no skill | 34 | 25% | 0.91 | 20 | 0.72 |
| Sonnet | version 2.0 | 32 | 25% | 1.00 | 31 | 0.78 |
| Sonnet | this version without Phase 6 | 33 | 25% | 1.00 | 31 | 0.88 |
| Sonnet | this version, full loop | 26 | 0% | 1.00 | 22 | 0.56 |

AUC is the chance that a model text gets a higher score than a human one; 0.5 means the
reader cannot tell them apart.

How to read it:
- **The gain comes from Phases 5 and 6.** A draft that passes the gate, texture included, was
  scored like a draft written with no skill. The sentences-to-justify check, one blind read
  and one revision took 7 to 16 points off with the stricter reader and 4 to 9 with the
  second. Do not skip them on a text that matters.
- **The stricter reader still tells.** After the full loop it is less sure (fewer texts at 50
  or more) and it still puts nearly every model text above nearly every human one. The second
  reader, which took no part in the loop, ends near chance. Promise the user a text with
  fewer tells. Never promise one that cannot be told apart.
- **The material sets the floor.** What the readers took for human was typos, idiom, opinion,
  named sources and dense figures. None of it can be added honestly; it can only be kept when
  the author's material has it.
- One read varies by about 10 points and the cells hold 4 to 10 texts, so a difference under
  10 points between two rows means little. The readers are models of the same family as the
  writers, and no person judged the texts.

The version 2.0 texts passed the gate of that version 17 times out of 18. The present gate
fails 12 of those 18, and 4 of the 12 human originals.

## Know your fingerprint

Medians at 450 words, English scientific prose, human → Sonnet tier / Haiku tier, unedited.
The other English registers are in `references/calibration.md` §4, French in
`references/french.md` §3.

| Habit | Human | Sonnet tier | Haiku tier |
|---|---|---|---|
| Glue words (the, of, be, to, in) per 100 tokens | 18.2 | 13.5 | 11.9 |
| Lexical density (content words / all words) | 0.59 | 0.61 | 0.67 |
| Mean word length (letters) | 5.67 | 6.06 | 6.63 |
| Over-used function words per 1k (how, across, rather, than ...) | 11 | 37 | 31 |
| Over-used content words per 1k (require, pattern, approach ...) | 15 | 37 | 53 |
| Names + acronyms + numbers (% of tokens) | 5.8 | 1.4 | 1.1 |
| Sentences holding a name, an acronym or a number | 57% | 32% | 15% |
| Parentheses per 1k words | 6.8 | 0 | 0 |
| Derived adverbs in -ly (% of tokens) | 1.3 | 3.2 | 2.0 |
| Contrast by negation ("not X but Y", "rather than") per 1k | 0 | 4.3 | 2.2 |
| Comment clauses after a comma, per 1k | 0 | 2.3 | 2.2 |
| Abstract framing nouns per 1k | 11 | 13 | 24 |
| Paragraph-length variation (CV) | 0.36 | 0.24 | 0.24 |
| **Mean sentence length (words)** | **26** | **42** | **22** |

The same passages written from notes, English scientific passages of the benchmark, medians
(Haiku / Sonnet as writer):

| Habit | Human original | Version 2.0 | This version, full loop |
|---|---|---|---|
| Consecutive sentences sharing a noun | 80% | 40% / 50% | 71% / 71% |
| Mean sentence length (words) | 28 | 20 / 20 | 24 / 29 |
| Sentences of 10 words or fewer | 0% | 17% / 17% | 0% / 0% |
| Sentences of 30 words or more | 36% | 13% / 19% | 27% / 33% |
| Colons that introduce a clause, per 1k words | 0 | 2.8 / 2.8 | 0 / 0 |
| Sentences with ≥ 3 nominalizations | 20% | 5% / 5% | 13% / 7% |
| Mean word length (letters) | 5.76 | 5.53 / 5.22 | 5.59 / 5.32 |
| Subject-first sentences | 53% | 80% / 68% | 81% / 73% |

The last two rows did not move: the texts are still plainer than the originals and still
start most sentences with their subject.

What the tables say:
- **Unedited text compresses.** Fewer glue words, more content words per sentence, longer
  words, few names and numbers. The two tiers differ in rhythm: the larger model writes
  sentences far longer than human ones and chains them with commas, the smaller one writes
  shorter, more even sentences. Read which profile the report says the draft leans toward.
- **Text written from notes errs the other way.** It is clipped, subject-first, plainer than
  the human original and under-nominalized, and its sentences do not hold together. Advice
  meant for unedited text ("split long sentences", "prefer the short word", "turn nouns back
  into verbs") makes such text worse. This is why the fixes in the report are two-sided and
  why texture has a limit of its own.
- **Some older tells are gone.** Formulaic openers ("Furthermore", "Moreover") are no tell:
  70% of human papers contain at least one. Classic wordy phrases ("in order to", "due to the
  fact that") are commoner in human text. The classic guards keep checking for piles of
  them, because other models and older drafts still produce those.
- **Published word lists age.** Half the function-word lists from GPT-3.5-era studies no
  longer hold, and famous marker words fall out of use once they are named. The marker lists
  here are derived from the calibration corpora and validated on held-out texts
  (`calibration.md` §6).

Two habits no table shows. **Invented vivid detail:** asked for a complaint about a car
rental, a model added a five-hour flight, a nine-month-old and a quoted remark from the clerk;
none was in the brief. **Length drift:** asked for about 700 words, the baselines delivered
between 450 and 960. Run `count` instead of estimating.

Fingerprints drift between model versions, so measure the draft in front of you.

---

## Performative humanizing: never do this

Cosmetic tricks fail by measurement. Asking for "a casual, non-robotic style" changed a
detector's miss rate by 1% and produced a different stock register ("Hey there, fellow dog
lovers!"). Commercial humanizers lower text quality in every case examined and leave a
learned detector at 96 to 98%. The one expert reader who could be fooled was the one who
relied on informality. Published abstracts contain one spelling error per 445 abstracts, so
errors are no human signal in this genre. Beyond that, these tricks make writing worse:

- inserting typos, lowercase sloppiness, slang, "lol", filler ("honestly", "look,")
- adding rhetorical questions, exclamation marks or asides for "energy" (keep the questions
  the source asks; add none)
- fragments, very short sentences and one-line paragraphs for rhythm or drama
- invented first-person anecdotes, feelings or experiences
- rotating synonyms, or raising the vocabulary to sound less predictable
- sprinkling "the", "of", "there is" or wordy phrases to raise the glue count
- adding sentences to reach a word count: background the source does not contain, the
  importance of the topic, comments on how notable a result is
- swapping a flagged form for its neighbour: a marker word for its synonym, ", highlighting"
  for ", which highlights", a dash for a colon, one stock phrase for another
- announcing a stance ("I argue that", "I firmly believe") instead of making the claim
- deleting all hedges, all passives, all connectives or all technical terms

If a metric or a blind-read cue can only be answered by one of these, leave it and report it.

## Scientific writing notes

- **Introduction.** Keep the moves the source supports and add none: no statement that the
  topic is important, no gap, no roadmap that the author's notes do not contain. Where the
  notes name an earlier study, it makes a better opening than a general claim. Human
  introductions return to the literature after stating a gap, and in fields such as biology
  they often end by stating the main finding in a sentence or two: follow the draft or the
  journal on that. Do not write to a scheme of moves.
- **Methods.** Passive voice, past tense and repeated terminology are normal here. Do not
  "vary" them.
- **Results.** Numbers with units, effect sizes and intervals in parentheses. Avoid
  interpretive adjectives ("striking increase") unless the authors interpret. Past tense for
  what was found.
- **Discussion.** Human authors interpret, compare their result with *named* earlier
  findings, say what is new, admit surprises, and give a limitation next to the result it
  limits, with its consequence ("so the estimates are conservative"). Keep every limitation
  the source states, but do not give each one a paragraph of the same build with a remedy at
  the end, and do not close on what future research should explore unless the source names
  the study.
- **Abstract.** Dense, and the density comes from specifics (numbers, sites, named methods).
  Biology and engineering abstracts carry about 18 passives per 1,000 words and are written
  in the past tense.
- **Hedging** tracks evidence: "suggests" for correlational data, "shows" for a replicated,
  controlled result. Each hedge points at a stated limit. Never strengthen a claim to sound
  confident.
- **Citations.** In human papers nine citations in ten are a bracketed reference after a
  statement, not a sentence about an author. Citations and numbers are forced choices: copy
  them exactly. A discussion without any reference to earlier work is far from the human
  profile, but only the user can supply the references: say so, and invent none.
- **Terminology** stays fixed once defined, and abbreviations are defined once in
  parentheses.

## French

The scripts handle French directly: elisions (`l'étude` is one word and two tokens), a French
lemma and part-of-speech lexicon, decimal commas and spaced thousands in the ledger, French
patterns for every texture measure, and bands calibrated on French human and AI text for the
same three registers. The loop and the ground rules are unchanged. What differs, in short:

- The missing glue is *être* and *avoir* (and *en*, *dans*), not articles. Model French avoids
  the copula, the passé composé, the passive, "il y a", "il faut", "il est possible que", and
  "nous / on / il". Scientific text from both tiers has less than half the auxiliaries of
  human text.
- Heavy verbs and framing nouns take their place: *constituer, demeurer, offrir, révéler,
  contribuer; enjeu, contexte, approche, compréhension*; and adjectives (*majeur, critique*)
  and adverbs in *-ment* (*particulièrement, largement, également*) pile up, at about twice
  the human rate.
- French research prose hedges about half as much as English, and with its own words
  (*sembler, paraître, on peut considérer que, sans doute, susceptible de*). « Suggère que »
  is rare in human French: do not carry the English hedge density or its verbs over.
- « On » is the commonest author pronoun of French research articles, mostly in its generic
  sense (*on observe, on sait que, comme on l'a vu*); results and what the authors did are in
  the passé composé.
- In scientific French, sentence lengths vary much less than in human text (both tiers).
- French repeats a noun less than English does and takes it up with a pronoun: one pair of
  consecutive sentences in two shares a noun in human French, three in four in English. The
  texture bands are French ones; do not force repetitions.
- French typography is checked and reported (space before `; : ! ?`, guillemets, decimal
  comma). The colon is commoner in French than in English; only a pile of revealing colons
  counts.

`references/french.md` has the French catalog with before/after examples, the calibrated
French word lists and the measured fingerprint.

## Limits

- English and French only.
- Under 150 words no gate is applied; rely on Phase 5.
- **What no instruction changes.** A model picks likelier words than a person does at almost
  every position, and that is set by how it samples. Style prompts, personas and writing
  samples leave it where it was (perplexity about 16 against 29.5 for human essays, with or
  without samples), and trained detectors build on it. This skill improves what a reader
  sees: plan, cohesion, grammar, specifics, stance. It does not make a text statistically
  indistinguishable from human writing, and nothing honest does. The measured ways further
  are the author's own: editing the result themselves, or giving their own draft to start
  from.
- **Content is the ceiling.** With thin notes, the text can only be as specific as the notes.
  The skill reports the paragraphs that hold no specific instead of filling them.
- The AI side of the tier profiles is two tiers of one model family. Other models may
  deviate in directions the gate does not weigh. Re-calibrate with `sci_metrics.py calibrate
  --human DIR --ai DIR --register NAME` when you have 20+ texts of each kind.
- The texture limit rests on eight measures chosen by hand from a small benchmark (12
  passages, two writer models, one model family). It was not fitted to a large set of
  revised texts, because none exists. It is also tuned to recent research articles: journal
  prose of 1961 from many disciplines passes it about half the time, because those texts
  repeat their nouns less from one sentence to the next. Outside the life, medical and social
  sciences, compare the texture line with the field's own writing before acting on it.
- The blind reader is a model of the same family as the writer. It was the stricter of the
  two readers tried, but it is one reader, and people who see many outputs of this skill may
  learn its habits.
- The human corpora set the idea of "human": research articles in medicine, life and social
  sciences, arXiv and HAL abstracts, news, encyclopedic and explanatory writing. Disciplines
  differ (engineering articles use nearly twice the boosters of biology ones), and a legal
  brief, a poem or a product page has other norms.
- Padding metrics find candidates; only the deletion test decides.
- The taggers are about 90% accurate. Part-of-speech rates are reliable for a document, not
  for a sentence; the list of abstract subjects with a mind in particular needs reading.
- Statistics describe prose, not authorship. Never present a score as proof of who wrote a
  text.

## Files

| File | Purpose |
|---|---|
| `scripts/sci_metrics.py` | analyze / compare / count / growth / calibrate / selftest: all metrics, the gate, pointers |
| `scripts/fact_ledger.py` | numbers, citations, names, protected terms, hedges / boosters / negations; derived numbers; sentences kept |
| `scripts/blind_read.py` | human excerpts to read before drafting; the blind read (pack / score) |
| `scripts/dna_probe.py` | optional continuation-predictability probe (split / score) |
| `scripts/textcore.py` | the shared definitions: word, token, lemma, sentence; markdown handling; tagger |
| `scripts/lexstats.py` | vocabulary estimators with exact formulas and their self-test |
| `scripts/lang_en.py`, `scripts/lang_fr.py` | word lists and rules per language, each list tagged by provenance |
| `scripts/data/calibration.json` | human bands per language, register and length; profiles; thresholds; pass rates |
| `scripts/data/exemplars.json` | pre-2020 human excerpts under open licences, with their attribution (see `NOTICE.md`) |
| `scripts/data/markers_en.json`, `markers_fr.json` | calibrated marker words with their held-out validation |
| `scripts/data/en_lexicon.tsv`, `fr_lexicon.tsv` | part-of-speech and lemma lexicons (French: CC BY-SA 4.0) |
| `references/patterns.md` | the pattern catalog: signature, evidence, check, fix and over-correction for each habit |
| `references/research-digest.md` | the papers: findings, numbers, contradictions, corrections, what is not actionable |
| `references/metrics.md` | every unit, formula and word list, with known weaknesses |
| `references/calibration.md` | corpora, method, pass rates by length, fingerprints, experiments, the blind benchmark |
| `references/calibration-tables.md` | every metric in every register: separation, direction, human band, AI medians |
| `references/french.md` | French patterns, word lists, typography, measured fingerprint |
| `references/worked-example.md` | the loop on real drafts in both languages: reports, rounds, ledger, growth check, verification |
| `evals/evals.json` | test requests (rewrite, write, lengthen, audit; English and French) with their input files |
