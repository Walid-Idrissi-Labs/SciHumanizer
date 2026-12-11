# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[semantic versioning](https://semver.org/).

## [3.0.0] - 2026-12-11

Texts written with version 2.0 passed its gate and were still picked out by a blind reader
nearly every time. This version works on what that reader went by.

### Added

- A blind benchmark (`references/calibration.md` §10): twelve human passages reduced to notes,
  rewritten by two models with and without the skill, and scored blind by fresh readers. For
  the smaller writer model the full loop lowers the stricter reader's mean score from 47
  (version 2.0) to 36, for the larger one from 32 to 26; human originals score 7 to 11.
- A plan before drafting (Phase 2), and a reduction of any AI draft to notes, so that the
  draft's facts are kept and its plan is not.
- `scripts/blind_read.py` and Phase 6: the draft is cut into excerpts, mixed with human
  passages of the register and scored by a fresh reader. `scripts/data/exemplars.json` holds
  32 human passages (English and French, three registers) under CC BY, CC0 or CC BY-SA, also
  read before drafting.
- Texture: eight measures of how a text is cut into sentences and how the sentences hold
  together (very short sentences, short sentences after long ones, short paragraph openers,
  colons before the point, consecutive sentences that share a noun, repetition of key nouns,
  spread of density and of word length). Their score has a limit of its own, the fourth
  condition of the gate.
- Rhetorical formulas: contrast by negation, demonstrative openers, corrective framing,
  enumeration, comment clauses, abstract subjects with verbs that need a mind, paragraph ends
  without a specific.
- "Sentences to justify": the report lists the sentences that frame, announce, set a point
  apart or close, and Phase 5 asks which fact of the source each one carries.
- `references/patterns.md`, the catalogue of patterns with before and after, moved out of
  `SKILL.md` and extended.
- About 120 further papers in the research digest (§10): what readers go by, grammar,
  detectors, rewriting and imitation, human norms in English and French.
- A seventh worked example with the plan, the blind reader's verdict and the answers
  sentence by sentence.

### Changed

- `SKILL.md` was rewritten around three levels (words, texture, content). A seventh ground
  rule: the model that wrote a draft does not judge whether it sounds human.
- The gate has four conditions. About one human text in five now fails it (one in seven
  before), and 12 of the 18 benchmark texts written with version 2.0 fail it.
- All bands and thresholds were recomputed (`scripts/data/calibration.json`).
- Advice that pushed text the wrong way is now two-sided: splitting long sentences,
  preferring short words and unpacking nominalisations made text written from notes more
  clipped and plainer than human text.
- French: human norms from corpus studies (*on* and *nous*, hedges, « suggérer »), a texture
  section and a section on modalisation in `references/french.md`.
- The final texts of worked examples B, C, E and F fail the new texture limit. They are kept
  unchanged and labelled as such.

### Known limits

- The stricter reader of the benchmark still ranks nearly every model text above nearly every
  human one after the full loop. The skill reduces what a reader goes by; it does not make a
  text impossible to tell from human writing.
- The texture limit is tuned to recent research articles: journal prose of 1961 passes it
  about half the time.

## [2.0.0] - 2026-10-10

First public release.

### Added

- French: the analyzer, the fact ledger and the calibration handle French directly (elisions, a
  lemma and part-of-speech lexicon, decimal commas and spaced thousands, typography checks), with
  bands for the same three registers. `references/french.md` holds the French catalogue.
- A modern English general corpus (The Conversation, Wikinews, Wikipedia, 2012–2019) next to the
  Brown texts of 1961.
- Length rules: the material is counted before writing, and a length that the source cannot carry
  is reported instead of filled. `analyze --source` lists the facts of the source that a draft does
  not use and the sentences that are not anchored in it. The new `growth` command says whether a
  longer version added content (SUBSTANCE, THIN or PADDING).
- `count`: one word count shared by every script and every rule.
- An over-correction limit, so that a text which overshoots human writing on the far side fails.
- Derived numbers in the fact ledger: a number absent from the source is accepted when it is
  arithmetic on source numbers that stand in the same paragraph, and the formula is printed.
- Six worked examples with every draft (`examples/`), nine eval requests, a test suite, and the
  calibration tools with their reports (`calibration/`).
- Packaging as a plugin with its own marketplace entry.

### Changed

- Every metric is now compared at equal length. Texts are measured in windows of 150 to 900 words,
  and bands, weights and thresholds are set separately for each length.
- Vocabulary is measured on lemmas at fixed sample sizes, with exact estimators
  (`scripts/lexstats.py`), because the earlier measures drifted with text length.
- The composite score is the weighted mean of the dimension scores for each calibrated model
  profile, and the larger value counts. It replaces an unweighted root mean square. Thresholds come
  from out-of-fold human scores.
- Marker words are selected from the calibration corpora by log-odds with an informative prior and
  validated on held-out texts. The hand-written marker lists are gone.
- The research digest was rewritten from the papers themselves. Eleven points of the first version
  did not survive that reading; they are listed in its section 11.
- The scripts read UTF-8 with or without a byte-order mark, fall back to Windows-1252, and no
  longer fail on consoles that cannot print accented characters.

### Removed

- `scripts/lexicons.py`, replaced by `textcore.py`, `lang_en.py` and `lang_fr.py`.

## [1.0.0] - 2026-09-26

Not published. English only: the instructions, the analyzer with one set of bands per register,
the fact ledger and the continuation probe, calibrated on PubMed Central, arXiv and Brown texts.

[3.0.0]: https://github.com/Walid-Idrissi-Labs/SciHumanizer/releases/tag/v3.0.0
[2.0.0]: https://github.com/Walid-Idrissi-Labs/SciHumanizer/releases/tag/v2.0.0
