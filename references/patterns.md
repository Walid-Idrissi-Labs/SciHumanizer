# Pattern catalog

Open this file when you revise, for the dimensions and sentences that the report, the checklist
or the blind read name. Do not read it as a list of things to avoid while drafting: a draft
written against a list of banned forms swaps each form for its neighbour, and a draft written
to a template is easier to recognise than one written without it (research-digest §10).

Each pattern gives the **signature** (with evidence), the **check** (what an instrument
reports), the **fix**, and the **over-correction** to avoid. Examples are illustrative. Where
an "after" uses a detail, that detail is stated as present in the source. French versions:
`french.md`.

Sections P and T come first because they are what remains when everything else has been fixed.
In the blind benchmark (`calibration.md` §10), texts that passed every rate in sections A to G
were still ranked above every human text by a blind reader, and the cues the reader quoted
were almost all of these two kinds.

### P. Plan and content

**P1. Coverage instead of selection.** *Signature:* the text contains every move its genre is
known for, in the textbook order. A model introduction claims the topic is important, reviews,
states a gap, announces the study; a model discussion restates, interprets, lists limitations,
looks ahead. Human introductions use 5.3 of the 10 standard steps on average and 28% leave out
a whole move; where the human author left a step out, 86 to 96% of model versions of the same
introduction put it in, and 58 to 84% of them open on a claim of importance (46% of human
ones; another 32% of human introductions open directly on earlier work, which models almost
never do). A reader told about the scheme identified 90% of introductions from structure
alone (Sadallah et al. 2026). *Check:* read the plan against the notes: is each paragraph there
because the notes need it, or because texts of this kind have one? Does the first sentence
claim importance, and do the notes say so? *Fix:* keep the moves the source supports and no
others. A named earlier study from the notes is a better first sentence than a claim that the
field matters. *Over-correction:* deleting moves the author did write; replacing one fixed
order with another ("literature first, always"); following any list of moves, this one
included.

**P2. Paragraphs of one shape.** *Signature:* each paragraph runs through the same steps in the
same order (limit, consequence, remedy; or claim, support, support, wrap-up), at about the
same length. In human essays a supporting point is followed by another supporting point about
half the time, in model essays about a third of the time, with "support then proposal" twice
as common (Kim et al. 2026); human biology introductions return to the literature after
stating a gap instead of running once through the scheme. *Check:* write one line per
paragraph saying what it does; `para_words_cv`; the blind reader's cues. *Fix:* give each
item the space its content needs. One limitation can be a clause inside the sentence about the
result it limits; another may need a paragraph. Give a remedy or an outlook only where the
source has one. *Over-correction:* breaking a logical order for variety.
> Before: "The first limitation is the sample size. This matters because small samples widen the intervals. Future work should recruit more sites. The second limitation is ..."
> After: "With 12 sites the intervals are wide (Table 2), and the sites were not chosen at random: all lie within 40 km of the coast, so the inland estimate rests on the model alone."

**P3. Saying what it means, and the tidy ending.** *Signature:* after a result or an example
comes a sentence that tells the reader what it shows, why it matters or what the lesson is;
paragraphs and the whole text close on a summary, a hopeful reflection or an open question.
It accounts for 18% of the edits professional writers make to model text, and with missing
specifics it is one of the two faults that stay as frequent in the best model texts as in the
worst (Chakrabarty et al. 2024). Expert readers: "AI-generated text always ends with a neat conclusion, instead of just
ending the article naturally" (Russell et al. 2025). *Check:* `generic_close_share` and the
listed paragraph endings; cover the last sentence of each paragraph and ask whether a fact
was lost. *Fix:* delete the sentence. A peer reader draws the conclusion. *Over-correction:*
cutting an interpretation the source itself makes (that is a claim, and meaning is fixed), or
ending so abruptly that the reader cannot tell the argument has finished.
> Before: "...and the clinic closed in March. The lesson is clear: access depends on funding."
> After: "...and the clinic closed in March."

**P4. The general for the particular.** *Signature:* a named case becomes a category ("in one
Bavarian district" becomes "in some regions"), an example from the notes is replaced by a more
typical one, a claim is supported by "research shows". Readers trained with feedback kept only
one cue: a shift from specific referents to general qualities (Milička et al. 2025). Model
arguments also converge: 3.4% of the main arguments of model essays were unique within a
debate, against 65.3% of human ones (Kim et al. 2026). *Check:* `specific_sentence_share`; the
ledger's missing names and numbers; sentences not anchored in the source. *Fix:* put the case
back. In WRITE mode, build each paragraph on an item of the notes; where a paragraph has none,
say so to the user instead of filling it. *Over-correction:* inventing the specific.

**P5. Managing risk instead of claiming.** *Signature:* caveats phrased as instructions on how
to read a result ("should be regarded as", "does not by itself establish", "must be
interpreted with caution"); every statement balanced by its qualification; hedges that point
at complexity instead of at a reason. Model essays carry twice the "performed hesitancy" of
human ones, expert or not (Bakhshi 2026), and the discussion example written with the previous
version of this skill phrases its main caveat this way, where the human discussions of the
benchmark never do. Human discussions claim and compare: "our results are the first to
illustrate", "in contrast to". *Check:* `corrective_framing_per1k` and the listed sentences;
for each hedge, the uncertainty in the source it points to. *Fix:* state the limit once, as a
fact about the study, next to the result it limits. *Over-correction:* dropping a caveat the
source makes, or strengthening a claim.
> Before: "Until a more direct test is available, the 61% should be regarded as an upper limit for the effect of lighting alone."
> After: "Lit and unlit sections also differed in traffic, so the 61% is an upper limit for the effect of lighting alone."

### T. Texture

**T1. The point set apart.** *Signature:* a sentence of a few words that delivers a verdict or
turns the argument, usually right after a long one ("Targeted screening changed this
picture.", "This matters most under climate change.", "There is no ambiguity at all."). It is
what a model produces when asked to vary its rhythm, and it was the cue blind readers quoted
most. In human scientific prose the median share of sentences of six words or fewer is zero,
and nine papers in ten have none. *Check:* `very_short_share`, `punch_share`, the listed
sentences. *Fix:* the point belongs in the sentence that establishes it, with its reason:
"Targeted screening changed this picture: ..." becomes "When screening was restricted to
carriers of the variant, the detection rate rose from 2% to 11%." *Over-correction:* welding
everything into 50-word sentences. General prose tolerates more short sentences than papers
do (one human article in ten has 9% or more).

**T2. Announcing.** *Signature:* a sentence whose job is to say what is coming or how many
things there are ("There is a caveat.", "Two outcomes are possible.", "The first is money.",
"Three points follow."), and paragraphs that open on a short line naming their topic. *Check:*
`enumeration_per1k`, `para_first_short_share`, the listed sentences. *Fix:* delete the
announcement and begin with the first item; open the paragraph on content. Human writers do
write "First, ... Second, ..." when the reader must hold a fixed list (two hypotheses, three
arms of a trial); keep it there. *Over-correction:* removing a count the source gives.

**T3. Broken chains.** *Signature:* each sentence starts from scratch with a new subject, so
the text reads as a list of statements. In the human originals of the benchmark, 75 to 80% of
consecutive sentences shared a noun; in texts written from the same content with the previous
version of this skill, 36 to 44%, lower than the human original in every one of 14 pairs. The
key terms also came back less often. *Check:* `noun_link_share`, `noun_repeat_share`, and the
list of sentences that share no noun with the one before. *Fix:* start the sentence from what
the previous one established, and name it with the same noun. Not a synonym, not "this
approach", not a bare "this". Join two sentences when the second only completes the first.
*Over-correction:* repeating a noun in every clause, or forcing a link where the text really
turns to something else (a new paragraph does that).
> Before: "Sediment cores were taken at 14 sites. Microplastic counts varied widely. Rivers appear to be the main source."
> After: "Sediment cores were taken at 14 sites, and the number of microplastic particles per core varied from 3 to 410. The cores with the highest counts all came from sites within 5 km of a river mouth."

**T4. The comment on a finished statement.** *Signature:* a statement is complete, and then
something is attached that says what it means: ", highlighting ...", ", which suggests ...",
a colon and a restatement, a dash, or a following sentence "This shows that ...". The forms are
interchangeable: forbid one and a model writes the next (texts from version 2.0 had
", which" in place of ", -ing"). *Check:* `participial_clause_per1k`,
`comment_relative_per1k`, `colon_clause_per1k`, `demonstrative_opener_share`. *Fix:* decide
whether the comment is a claim. If it is, give it a sentence with its reason; if it only
points at significance, cut it. *Over-correction:* changing the form and keeping the comment.

**T5. Contrast by negation.** *Signature:* a claim made by denying an alternative nobody
raised: "not X but Y", "X, not Y", "rather than", "it is not just A, it is B". Three to four
per 1,000 words in the larger tier's unedited text against a human median of zero; "it's not
X, it's Y" is over-used more than sixfold in some models. *Check:*
`contrast_negation_per1k`. *Fix:* say what is the case. Keep the negation when the source
argues against a position someone holds, and then name who. *Over-correction:* removing real
negations (a lost "not" flips a finding).

**T6. Abstract subjects with a mind.** *Signature:* "the framework seeks", "the analysis
struggles with", "this essay hopes". All nine current models in one comparison did this more
than people (Clark et al. 2026). *Check:* the listed hits (the measure is rough: read each).
*Fix:* give the verb to whoever did it (we, the authors, the participants), or use a plain
verb. "The results show", "Table 2 lists" and "this study examines" are ordinary and stay.

**T7. Alternating texture.** *Signature:* plain short sentences alternate with dense long
ones, so that content-word density and word length jump from sentence to sentence. Unedited
text from the larger tier is more even than human text, and revised text is less even: the
same measure fails on opposite sides. *Check:* `density_sd`, `word_len_sd` (two-sided). *Fix:*
spread the content, and the small words, over neighbouring sentences.

### A. Sentence architecture

**A1. Sentence length off the human band.** *Signature, long profile:* one sentence carries four
or five ideas joined by commas, relative clauses and participles (42 words on average against 26).
*Signature, short profile:* a run of clipped sentences of similar length, one claim each (22
words, with little variation). *Check:* `sent_len_mean`, `long_share`, `short_share`,
`comma_per_sentence`; the dimension is two-sided. *Fix, long:* split at the logical joints and
make the logic explicit (because, but, so, which means); one main idea per sentence, two at
most. *Fix, short:* join sentences that belong to one thought, with the relation stated.
*Over-correction:* chopping everything to 12 words, or welding everything into 40.
> Before: "Coral bleaching, which is triggered by prolonged marine heatwaves that disrupt the symbiosis between corals and their photosynthetic algae, can lead to widespread mortality, particularly in shallow reef systems, thereby threatening the biodiversity and coastal protection that reefs provide."
> After: "Prolonged marine heatwaves break the symbiosis between corals and their photosynthetic algae. Shallow reefs suffer most, and when the corals die, so do the biodiversity and the coastal protection that the reef provided."

**A2. Uniform rhythm.** *Signature:* sentence lengths cluster tightly, with runs of similar
length. Lower sentence-length variance is a consensus finding. In the calibration it is clear in
abstracts and in French scientific prose (both tiers), mild for the smaller tier in English, and
absent for the larger tier in English general prose. *Check:* `sent_len_cv`, `masd_norm`,
`uniform_run_max` and its location. *Fix:* let length follow the content. A
sentence that carries a condition, a comparison and a number is long; one that states a single
fact is shorter. Where the report shows a uniform run, merge two of its sentences that belong
to one thought. *Over-correction:* creating the variation with very short sentences. In the
benchmark that is what revision did, and readers named it first (T1): most human papers have no
sentence of six words or fewer.

**A3. Subject-first monotony.** *Signature:* nearly every sentence starts with its grammatical
subject. *Check:* `subject_initial_share`, `varied_opener_share`, `skeleton_entropy`. *Fix:* open
some sentences with the frame that governs them: the condition ("If the dose is halved, ..."),
the time ("Between 2012 and 2015, ..."), the contrast ("Unlike the field trials, ..."), the cause
("Because the sensors drift, ..."). *Over-correction:* inverted syntax everywhere, or dangling
participles.

**A4. Uniform paragraphs.** *Signature:* every paragraph has three or four sentences of similar
length. *Check:* `para_words_cv`, `para_sents_cv`. *Fix:* let an argument with its evidence run
long and a side point stay short; do not cut the text into equal blocks. *Over-correction:*
one-sentence paragraphs in a scientific text, or a short paragraph placed for effect.

### B. Words and grammar

**B1. Compressed prose (missing glue).** *Signature:* noun stacks and abstract subjects doing
action verbs, with the small words stripped out: few articles, few "of" phrases, few forms of
"be", few "there is" or "it is". This is the most consistent signal measured: the five
commonest English grammatical words are a quarter to a half rarer in model text, in every
register and both tiers, and a human text has more of them than an AI text in about nine
comparisons out of ten (95% on whole documents). *Check:* `glue_per100`, `lexical_density`,
`aux_pct`, `of_per100`, and the list of compressed sentences.
*Fix:* say it as a clause. Give the noun stack its prepositions ("the quality of the data on
patient outcomes"), let simple statements be simple ("X is common in Y"), use the passive where
a paper would. Keep the optional "that" after reporting verbs ("we found that the effect
disappeared"): models drop optional words, people keep them when what follows is long.
*Over-correction:* "it is the case that there is". Glue has a human median too; past the 90th
percentile the text reads as filler, and the report says OVER. A second over-correction is to
avoid "be" by giving an abstract subject a verb that needs a mind (T6).
> Before: "Machine-learning models increasingly guide clinical decisions, yet performance often degrades across hospitals, raising questions about how reliably such tools generalize beyond training sites."
> After: "Machine-learning models are now used in clinical decisions, but their performance often drops when they are moved to another hospital. It is not clear how well they generalize beyond the sites where they were trained."

**B2. Over-used words (calibrated list).** *Signature:* a small set of words appears two to four
times as often as in human text on the same topics. Function words: *rather, how, across, than,
or, where, toward, what, through, without, itself, beyond, yet, within, might, single.* Content
words: *require, pattern, represent, approach, substantial(ly), actually, particular(ly),
specific, reflect, create, broad, suggest, shape, shift, kind, structure, attention, establish,
condition, system, decade, practical, mechanism, remain, address, challenge, capture, multiple,
quality, framework, reveal, offer, extend, enable, manage, examine, matter.* Under-used:
*as, also, there, on, by, we, will, after, all, such, very*, and the workhorse words *study, use,
show, example, include, lead.* *Check:* `markers.*`, and the report lists the hits. *Fix:* most
hits come from a few constructions. "How / what / whether" clauses used as abstract objects
("understanding how X shapes Y") become plain noun phrases or statements ("the effect of X on
Y"); "rather than", "across" and "through" become "not", "in" and "by"; "requires", "reflects",
"remains", "offers" become what is actually the case. *Over-correction:* treating the list as
banned words, or swapping each for a synonym (the synonym is the next marker). It is a rate:
bring it toward the human median.

**B3. Long and upgraded words; thesaurus prose.** *Signature:* plain words upgraded (use →
utilize, show → elucidate) and, in the larger tier's scientific prose, the same entity given
several names ("participants... respondents... the cohort"). *Check:* `word_len_mean`,
`long_word_pct`, `content_types_at_50`, `content_mattr25`. *Fix:* undo the upgrade (utilize back
to use), and keep one term per concept, repeated as the field repeats it. Repeating the term is
also what holds consecutive sentences together (T3). *Over-correction:* replacing the field's
own terms with lay words. Human scientific prose averages 5.7 letters per word; a rewrite at
4.8 has lost its register, and in the benchmark version 2.0 of this skill wrote
shorter words than the human originals did (5.2 to 5.3 against 5.7).
> Before: "Participants completed the survey. Respondents were then allocated to the intervention, after which subjects underwent reassessment and the cohort's outcomes were juxtaposed with the comparator arm."
> After: "Participants completed the survey and were then randomized. After the intervention we assessed them again and compared their outcomes with those of the control group."

**B4. Modifier load.** *Signature:* stacked adverbs and evaluative adjectives (dramatically,
increasingly, fundamentally, particularly; robust, comprehensive, nuanced, critical). *Check:*
`deriv_adv_pct`, `adj_pct`, `promo_per1k`, and the report's list of most-used adverbs. *Fix:*
delete modifiers that only intensify. Keep those that classify or quantify (randomized, thermal,
twice, only). If the source has the number the adverb gestures at, use the number.
*Over-correction:* stripping adjectives that carry technical meaning.
> Source facts: F1 0.91 vs 0.84 (best baseline); best on 5 of 6 benchmarks; worst on the smallest (n = 212).
> Before: "The proposed method delivers remarkably robust performance, dramatically outperforming existing approaches across a comprehensive range of benchmarks."
> After: "The method reached an F1 of 0.91 against 0.84 for the strongest baseline and won on five of six benchmarks; it lost on the smallest one (n = 212)."

**B5. Nominalization clusters.** *Signature:* actions turned into nouns and stacked ("the
implementation of the optimization of..."). In scientific prose, sentences with three or more
nominalizations are 1.6 to 2.2 times as common in model text. *Check:* `nominal_heavy_share`,
`nominalization_per1k`, plus the listed sentences. *Fix:* only when the report puts the text far above
the human band: find the actor, then give it the verb. *Over-correction:* stripping nominal
style. It is the normal style of science: about one human sentence in six has three or more
nominalizations, and texts written from notes with version 2.0 of this skill had one
in twenty-five. Terms of art that are nouns (transcription, inflammation) stay nouns.
> Before: "The implementation of the new timetable resulted in a reduction in the utilization of peak-hour trains and an improvement in commuter satisfaction."
> After: "After the new timetable started, fewer commuters took peak-hour trains, and those who did were more satisfied."

**B6. Category words instead of specifics.** *Signature:* "several studies", "various
stakeholders", "multiple regions", "researchers have found". Model text carries a fifth to a
quarter of the names, acronyms and numbers of human scientific text, and about a third of those
of human articles. *Check:* `specificity_pct`, `propn_pct`, `num_pct`. *Fix:* replace the
category with the specific *from the source*. If the source has none, ask or cut the claim.
Never invent a name, number or citation to raise this metric.
> Source facts: Pereira et al. 2016 (Lisbon); Zhang 2019 and Liu 2020 (two Chinese cohorts).
> Before: "Several studies across multiple regions have documented similar effects in diverse populations."
> After: "Similar effects were reported in Lisbon (Pereira et al., 2016) and in two Chinese cohorts (Zhang, 2019; Liu, 2020)."

**B7. Stock phrases.** *Signature:* formulas the research names ("it is important to note that",
"it can be observed that", "in conclusion", "not only... but also") and practitioner-documented
LLM vocabulary (delve, pivotal, crucial role, landscape, tapestry, testament, shed light, pave
the way, in recent years, valuable insights into). Rare in current Claude output, common in
other models and older drafts. *Check:* `stock_per1k` (classic guard) and the hit list. *Fix:*
replace each with the specific claim it stands in for, or delete it. Some words are legitimate
in context ("landscape" in ecology, "robust" in statistics). *Over-correction:* replacing one
cliché with a synonym cliché (a banned word is replaced by its neighbour: "tapestry" by
"mosaic"), or deleting the ordinary bundles of academic prose. "On the other hand", "in the
case of", "as a result of" and "it is possible that" are among the commonest four-word
sequences in human research articles.

### C. Cohesion and logic

**C1. Formulaic sentence openers.** *Signature:* "Furthermore,", "Moreover,", "Additionally,",
"Overall,", "Notably,", "In conclusion,". The most-cited tell in the older literature; in the
calibration, human papers use them as often as model texts do, so only a pile of them counts.
*Check:* `formulaic_initial_share` (classic guard), plus the listed sentences. *Fix:* delete
the connective when the relation is obvious. *Over-correction:* removing them all. Human
research articles open about four sentences per 1,000 words with a conjunction or a linking
adverb, "However" first (0.8 per 1,000 words), then "Thus". A text with none has lost links
that a human writer states, and in the benchmark version 2.0 of this skill used
"However" less often than the human originals did.

**C2. Statements side by side instead of related.** *Signature:* facts accumulate without the
relation between them being said. *Check:* `logical_connective_share`, `human_fw_per1k`. *Fix:*
where two statements stand in a relation of cause, contrast, condition or concession, say which.
> Before: "Sales increased in December. Online orders accounted for most of the growth. In-store sales did not change."
> After: "Sales rose in December, mostly because of online orders, but in-store sales did not change."

**C3. Balance formulas.** See T5 (contrast by negation).

### D. Stance and evaluation

**D1. Missing stance.** *Signature:* neutral, non-committal voice. Human writers commit, doubt,
evaluate and appear ("we", "I"). *Check:* `stance_per1k` (classic guard), `self_mention_per1k`.
*Fix:* where the source supports it, say which result is strongest, which is surprising, and
what the limitation is. Let the authors act where the source says they did or found something
("we measured", "we found"). Keep every comparison with named earlier work, every claim of
priority ("the first", "not previously shown") and every approximate number ("about 60%") the
source makes. *Over-correction:* manufactured opinions; enthusiasm the source does not
contain; and announcing a stance instead of taking it ("I argue that", "I believe", "I
predict" at the head of sentences). Commit in the claim itself.

**D2. Formulaic versus calibrated hedging.** *Signature:* blanket hedges that attach to nothing
("may potentially", "could possibly") alongside flat claims where uncertainty is real. *Check:*
`double_hedge_per1k`, `hedges_per1k`. *Fix:* one hedge per uncertain claim, tied to the reason
for the uncertainty (the sample, the design, a measurement). A hedge that points at nothing in
the source ("the relationship is complex", "remains to be fully understood") goes. Current
models hedge more than the human median in scientific text, so the question is what each hedge
is attached to, not how many there are. See also P5.
> Source facts: HR 0.85, 95% CI 0.71–1.02.
> Before: "The results may suggest that the intervention could potentially have some effect on relapse."
> After: "The intervention probably reduced relapse (HR 0.85), although the confidence interval (0.71–1.02) includes no effect."

**D3. Sanitized or templated emotion.** *Signature:* negative experience turned into politeness
or apology templates, or generic enthusiasm. In one benchmark pair the AI continuation of an
angry review read "I apologize for the inconvenience... We strive to provide exceptional service".
*Check:* `critical_per1k`, `promo_per1k`. *Fix:* keep the grievance and its strength, and name
what went wrong concretely, using the facts given. *Over-correction:* insults or theatrics the
writer did not express.
> Source facts: movers arrived four hours late, broke a table leg, and the company refused a refund for two weeks.
> Before: "While the move presented some challenges, the team worked diligently, and the company was responsive to our feedback."
> After: "The movers showed up four hours late and broke a leg off our table. Then the company spent two weeks refusing a refund."

**D4. Comparisons without a basis.** *Signature:* "more robust", "more nuanced", "most
importantly", with nothing compared. In general prose the larger tier uses nearly twice as many
comparatives as human writers, the smaller tier half as many again. *Check:*
`comparative_per1k` (reported). *Fix:* keep a comparison only with its basis ("twice as fast as
the 2019 pipeline"). Otherwise cut it.

**D5. Audience blindness.** *Signature:* the same text regardless of reader. *Fix:* decide what
this reader already knows and needs. Experts get field terms and denser sentences; newcomers get
definitions and shorter ones.

### E. Punctuation

**E1. Comma-and-period monoculture.** *Signature:* nearly all punctuation is commas and
periods. Nine human papers in ten contain parentheses (about 7 per 1,000 words); none of the
larger tier's scientific texts does, and one in six of the smaller tier's. *Check:*
`punct_entropy_nodash`, `nonbasic_share_nodash`, `per1k.parenthesis`. *Fix:* use parentheses where a paper would:
for abbreviations, exact values, sample sizes and brief asides ("(n = 212)", "(OECD data)"), and
a semicolon between two tightly linked clauses. *Over-correction:* adding colons. A colon that
reveals the point after a build-up is a tell of its own (T4), and version 2.0 of this
skill produced two to four of them per 1,000 words against none in the human originals.
> Before: "The Organisation for Economic Co-operation and Development reported that unemployment fell to 5.1 percent, which was lower than the previous year, and this decline was concentrated among younger workers."
> After: "Unemployment fell to 5.1% (OECD figures); most of the decline came among younger workers."

**E2. Dashes.** *Signature:* unconstrained model essays carry 7 to 10 em dashes per 1,000 words,
and the same models write almost none when asked for plain prose (Freeburg 2026). Three
quarters of the smaller Claude tier's English texts contain at least one, almost none of the
larger tier's; among human texts, 17% of papers and 63% of articles. *Check:* `em_dash_per1k`;
dashes are excluded from the variety metrics on purpose. *Fix:* keep dashes rare in papers.
*Over-correction:* removing a dash the writer used, or replacing each dash with a colon.

### F. Document shape

**F1. Stock openings.** *Signature:* "In recent years,", "The rapid advancement of...", "X has
emerged as a...". *Check:* `stock_opener`. *Fix:* open with the specific subject of this text:
its question, its tension or its first concrete fact from the source.
> Source facts: the study found microplastics in 94% of 312 Baltic sediment samples.
> Before: "In recent years, microplastics have emerged as a pervasive environmental concern with far-reaching implications."
> After: "Microplastics were present in 94% of the 312 Baltic sediment samples we analyzed."

**F2. Predictable endings.** *Signature:* "In conclusion...", "future research should
explore...", "paves the way for...", or a last paragraph that repeats the first. AI text is most
predictable toward the end of a document, and 30% of the larger tier's scientific texts end on
such a formula (6% of human ones). *Check:* `formulaic_ending`, `intro_outro_overlap`,
`paragraph_wrapup_share`. *Fix:* stop on the last substantive point the source supports. Do
not add a moral, an outlook, or "remains an open question" (a quarter of model essays end that
way, against 3% of expert human ones). See P3.

**F3. Templated arguments.** See P2 (paragraphs of one shape).

**F4. Hallucinated specifics and drift.** *Signature:* plausible but wrong names and numbers, and
invented vivid detail when writing from a brief. *Check:* `fact_ledger.py` (added numbers,
citations and names). Invented events and descriptions carry no digits, so the ledger cannot see
them: re-read against the brief. *Fix:* delete anything not traceable, or mark it as a
placeholder for the user to confirm.

**F5. Hybrid seams (MATCH mode).** *Signature:* abrupt style shifts where new text meets the
user's own. *Check:* `compare` between the new part and the surrounding text. *Fix:* match the
surrounding measured profile.

### G. Padding

Padding is text that can be deleted without the reader losing a fact, a step of reasoning, a
condition, a limit or a consequence. The analyzer points at candidates; the deletion test
decides. None of the papers behind this skill measures padding directly. The verbose chatbot
answer they describe belongs to older models; what current models add is listed here.

**G1. Comment clauses after a comma.** *Signature:* ", highlighting the need for...", ", making
it...", ", thereby reducing...". Human scientific text: median 0 per 1,000 words; models 2 to 5.
*Check:* `participial_clause_per1k` (classic guard), with sentence numbers. *Fix:* cut the
clause, or state the consequence as a claim with its reason. *Over-correction:* keeping the
comment and changing its form (T4). Participles that open a sentence ("Using a mixed model,
we ...") or modify a noun ("data collected in 2018") are ordinary method description; only a
pile of them counts.

**G2. Abstract framing nouns.** *Signature:* role, challenge, framework, landscape, dynamics,
implications, potential: nouns that frame content without being content. A little over twice
the human rate in the smaller tier's scientific prose, four times in its general prose, and 1.5
to 3 times in French. *Check:* `shell_noun_per1k`. *Fix:* replace the frame with the thing
("plays a role in the regulation of" → "regulates"; "the challenge of X" → "X is hard because
...").

**G3. Announcements and restatements.** *Signature:* "It is worth noting that", "As mentioned
above", "In other words"; a sentence most of whose content words already stood together in an
earlier one; a closing sentence about significance. *Check:* `metadiscourse_per1k`,
`restatement_share`, `significance_echo_per1k`. *Fix:* say the thing once.

**G4. Doublets, stacked hedges, lists of three.** *Signature:* "robust and reliable", "may
potentially", "accuracy, efficiency and scalability". Model essays carry about twice as many
three-part lists as expert human ones (7.1 against 3.7 per essay), and instruction-tuned models
join nouns with "and" about twice as often as people do. *Check:* `binomial_per1k`,
`double_hedge_per1k`, `triad_lists_per1k`. *Fix:* keep the word that carries the meaning; keep
lists the content requires (all study sites, all outcomes) and cut decorative ones.

**G5. Wordy phrases: a guard, not a target.** "In order to", "due to the fact that", "as well
as" are *more* frequent in human scientific prose than in model prose. Shorten them where
nothing is lost, but zero is not the goal, and piling them up to gain length fails the classic
guard. *Check:* `wordy_per1k`.

### H. Formatting artifacts
Bold phrases scattered through prose, bullets with bold lead-ins, title-case headings and emoji
in documents that do not use them are chatbot formatting, not writing. The analyzer reports them
under `format`. Use headings and lists only where the document type calls for them.
