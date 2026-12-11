# Notices

The code and the documentation of this repository are released under the MIT licence
(`LICENSE`). Three data files are derived from other people's resources and keep the terms of
those resources. The calibration statistics were computed on texts that are not redistributed
here.

## Data files derived from other resources

### `scripts/data/fr_lexicon.tsv`: CC BY-SA 4.0

A table of 61,425 French word forms, each with its two most likely readings (part of speech,
lemma, weight). It is built by `calibration/tools/build_fr_lexicon.py` from two sources:

- **Lexique 3.83** (New, Pallier, Brysbaert and Ferrand, 2004, "Lexique 2: A new French lexical
  database", *Behavior Research Methods, Instruments, & Computers* 36(3), 516–524;
  <http://www.lexique.org>), licensed CC BY-SA 4.0. It supplies forms, lemmas, categories and
  frequencies.
- **UD_French-GSD**, training and development parts (Universal Dependencies;
  <https://github.com/UniversalDependencies/UD_French-GSD>), licensed CC BY-SA 4.0. It supplies
  the reading each form takes most often in running text.

Both sources are share-alike, so the derived file is distributed under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) and not under the MIT licence.

### `scripts/data/en_lexicon.tsv`

A table of 25,318 English word forms with the counts of their two most frequent coarse parts of
speech. It is built by `calibration/tools/build_brown.py` from the tagged **Brown Corpus**
(W. N. Francis and H. Kučera, *A Standard Corpus of Present-Day Edited American English*, Brown
University, 1964; revised 1971 and 1979), in the copy distributed with NLTK data. The file
holds counts of word and tag pairs and no running text.

Two statements about the corpus's terms exist, and they are not the same. The README
distributed with the corpus says: "Distributed with the permission of the copyright holder,
redistribution permitted." The NLTK data index lists the package with the note "May be used for
non-commercial purposes." If the second statement matters for your use, rebuild the lexicon
from a tagged corpus whose terms suit you; `build_brown.py` shows the format the analyzer
reads.

### `scripts/data/exemplars.json`: each excerpt under its own licence

Thirty-two excerpts of 150 to 280 words from texts published by human authors between 2012 and
2019, which `scripts/blind_read.py` prints before drafting and mixes with a draft for the blind
read. Every excerpt is under a Creative Commons licence that allows redistribution with
attribution (CC BY 2.0, 2.5 or 4.0, CC0 1.0, and CC BY-SA 3.0 for the three passages from
French Wikipedia), so this file is not under the MIT licence: each record keeps the licence of
its source, named in its `licence` field, with the evidence for it in `licence_evidence`. The
excerpts are consecutive paragraphs of the original. Reference markers and citations in
brackets were removed; nothing else was changed.

Two records carry a weaker statement than the others. The source of `fr-sci-5` says "Creative
Commons Attribution License" without a version. The pages of `fr-abs-1` and `fr-abs-2` state CC
BY 4.0 in a licence line dated 2022 for articles first published in 2013 and 2014.

- `en-sci-1` Dagdelen J, Montoya J, de Jong M, Persson K (2017). "Computational prediction of new auxetic materials". *Nature communications*. <https://doi.org/10.1038/s41467-017-00399-6>. CC BY 4.0.
- `en-sci-2` Jara M, García-Roa R, Escobar LE, Torres-Carvajal O, Pincheira-Donoso D (2019). "Alternative reproductive adaptations predict asymmetric responses to climate change in lizards". *Scientific reports*. <https://doi.org/10.1038/s41598-019-41670-8>. CC BY 4.0.
- `en-sci-3` Bradford JB, Schlaepfer DR, Lauenroth WK, Yackulic CB, Duniway M, Hall S, Jia G, Jamiyansharav K, Munson SM, Wilson SD, Tietjen B (2017). "Future soil moisture and temperature extremes imply expanding suitability for rainfed agriculture in temperate drylands". *Scientific reports*. <https://doi.org/10.1038/s41598-017-13165-x>. CC BY 4.0.
- `en-sci-4` Piggott KL, Patel A, Wong A, Martin L, Patel A, Patel M, Liu Y, Dhesy-Thind S, You JJ (2019). "Breaking silence: a survey of barriers to goals of care discussions from the perspective of oncology practitioners". *BMC cancer*. <https://doi.org/10.1186/s12885-019-5333-x>. CC BY 4.0.
- `en-sci-5` O'Neill DE, Southern DA, Norris CM, O'Neill BJ, Curran HJ, Graham MM (2017). "Acute coronary syndrome patients admitted to a cardiology vs non-cardiology service: variations in treatment & outcome". *BMC health services research*. <https://doi.org/10.1186/s12913-017-2294-0>. CC BY 4.0.
- `en-sci-6` Im SH, Cho JY, Dubinsky JM, Varma S (2018). "Taking an educational psychology course improves neuroscience literacy but does not reduce belief in neuromyths". *PloS one*. <https://doi.org/10.1371/journal.pone.0192163>. CC BY 4.0.
- `en-abs-1` Périé C, de Blois S (2016). "Dominant forest tree species are potentially vulnerable to climate change over large portions of their range even at high latitudes". *PeerJ*. <https://doi.org/10.7717/peerj.2218>. CC BY 4.0.
- `en-abs-2` Dobrowski SZ, Parks SA (2016). "Climate change velocity underestimates climate change exposure in mountainous regions". *Nature communications*. <https://doi.org/10.1038/ncomms12349>. CC BY 4.0.
- `en-abs-3` Weber KS, Jensen JL, Johnson SM (2015). "Anticipation of Personal Genomics Data Enhances Interest and Learning Environment in Genomics and Molecular Biology Undergraduate Courses". *PloS one*. <https://doi.org/10.1371/journal.pone.0133486>. CC BY 4.0.
- `en-abs-4` Moran KR, Del Valle SY (2016). "A Meta-Analysis of the Association between Gender and Protective Behaviors in Response to Respiratory Epidemics and Pandemics". *PloS one*. <https://doi.org/10.1371/journal.pone.0164541>. CC0 1.0.
- `en-gen-1` de Kraker ME, Stewardson AJ, Harbarth S (2016). "Will 10 Million People Die a Year due to Antimicrobial Resistance by 2050?". *PLoS medicine*. <https://doi.org/10.1371/journal.pmed.1002184>. CC BY 4.0.
- `en-gen-2` Balasegaram M, Kolb P, McKew J, Menon J, Olliaro P, Sablinski T, Thomas Z, Todd MH, Torreele E, Wilbanks J (2017). "An open source pharma roadmap". *PLoS medicine*. <https://doi.org/10.1371/journal.pmed.1002276>. CC BY 4.0.
- `en-gen-3` Patel V (2017). "Talking sensibly about depression". *PLoS medicine*. <https://doi.org/10.1371/journal.pmed.1002257>. CC BY 4.0.
- `en-gen-4` Weissgerber TL, Garovic VD, Milin-Lazovic JS, Winham SJ, Obradovic Z, Trzeciakowski JP, Milic NM (2016). "Reinventing Biostatistics Education for Basic Scientists". *PLoS biology*. <https://doi.org/10.1371/journal.pbio.1002430>. CC BY 4.0.
- `en-gen-5` Wikinews contributors (2016). "Judge rules Air Canada Flight 624 victims can sue Transport Canada". *Wikinews (en)*. <https://en.wikinews.org/w/index.php?oldid=4272379>. CC BY 2.5.
- `en-gen-6` Wikinews contributors (2019). "Louisiana declares state of emergency as Tropical Storm Barry approaches U.S. coast". *Wikinews (en)*. <https://en.wikinews.org/w/index.php?oldid=4513225>. CC BY 2.5.
- `fr-sci-1` Mavoungou JF, Makanga BK, Acapovi-Yao G, Desquesnes M, M'Batchi B (2012). "Chorologie des Tabanidae (Diptera) dans la réserve de biosphère Ipassa-Makokou (Gabon) en saison des pluies". *Parasite (Paris, France)*. <https://doi.org/10.1051/parasite/2012192165>. CC BY 2.0.
- `fr-sci-2` Salou E, Rayaissé JB, Laveissière C, Sanon A, Solano P (2012). "Interactions comportementales et rythmes d’activité de Glossina palpalis gambiensis et G. tachinoides (Diptera : Glossinidae) en galerie forestière au Burkina Faso". *Parasite (Paris, France)*. <https://doi.org/10.1051/parasite/2012193217>. CC BY 2.0.
- `fr-sci-3` Beaucournu JC, Degeilh B, Mergey T, Muñoz-Leal S, González-Acuña D (2012). "Le genre Tunga Jarocki, 1838 (Siphonaptera : Tungidae). I – Taxonomie, phylogénie, écologie, rôle pathogène". *Parasite (Paris, France)*. <https://doi.org/10.1051/parasite/2012194297>. CC BY 2.0.
- `fr-sci-4` Das Neves Martins Pires PH, Marega A, Creagh JM (2018). "Contributions des tradipraticiens de santé au traitement antirétroviral : Étude de cas à Nampula, Mozambique". *African journal of primary health care & family medicine*. <https://doi.org/10.4102/phcfm.v10i1.1031>. CC BY 4.0.
- `fr-sci-5` Bouchet N (2015). "ISO 15189: 2012 : Quels changements pour les laboratoires africains?". *African journal of laboratory medicine*. <https://doi.org/10.4102/ajlm.v4i1.181>. CC BY (version not stated in the article).
- `fr-sci-6` Diouf AA, Diallo D, Niang PY, Niass A, Koulimaya-Gombet CE, Diallo M, Moreau JC, Diouf A (2019). "Sexualité des femmes ménopausées en Afrique sub-saharienne: exemple du Sénégal". *The Pan African medical journal*. <https://doi.org/10.11604/pamj.2019.32.1.17755>. CC BY 2.0.
- `fr-abs-1` Jamal Chaaouan, Ali Faleh, Abdelhamid Sadiki, Haytham Mesrar (2013). "Télédétection, SIG et modélisation de l'érosion hydrique dans le bassin versant de l'oued Amzaz, Rif Central". *Revue Française de Photogrammétrie et de Télédétection*. <https://doi.org/10.52638/rfpt.2013.26>. CC BY 4.0.
- `fr-abs-2` Claire Dupaquier, Annie Desbrosse, Pierre Maurel, Laure-Elise Ruoso, Roelof Plant, Jean-Philippe Roussillon (2014). "Apports de l'imagerie Pléiades à la Gestion Intégrée des Zones Côtières - Application au territoire de Thau -". *Revue Française de Photogrammétrie et de Télédétection*. <https://doi.org/10.52638/rfpt.2014.125>. CC BY 4.0.
- `fr-abs-3` Kambiré R, Lingué K, Courtin F, Sidibé I, Kiendrébéogo D, N'gouan KE, Blé L, Kaba D, Koffi M, Solano P, Bucheton B, Jamonneau V (2012). "La Trypanosomose Humaine Africaine dans l’espace ivoiro-burkinabé : optimisation des stratégies de surveillance épidémiologique". *Parasite (Paris, France)*. <https://doi.org/10.1051/parasite/2012194389>. CC BY 2.0.
- `fr-abs-4` Bakohariliva HA, Rafehivola IH, Raobelle EN, Raharivelo A, Rajaonarison BH (2018). "Etat des lieux des soins de premier recours des malades mentaux à Antananarivo : étude rétrospective". *The Pan African medical journal*. <https://doi.org/10.11604/pamj.2018.29.1.11168>. CC BY 2.0.
- `fr-gen-1` Wikinews contributors (2013). "Espace : un objet absorbé par un trou noir observé en direct". *Wikinews (fr)*. <https://fr.wikinews.org/w/index.php?oldid=578322>. CC BY 2.5.
- `fr-gen-2` Wikinews contributors (2014). "Impact cosmique : l'ONU presse les nations d'agir". *Wikinews (fr)*. <https://fr.wikinews.org/w/index.php?oldid=571141>. CC BY 2.5.
- `fr-gen-3` Wikinews contributors (2014). "Ebola : l'OMS déclare l’état d’urgence à l’échelle mondiale". *Wikinews (fr)*. <https://fr.wikinews.org/w/index.php?oldid=559306>. CC BY 2.5.
- `fr-gen-4` Wikipedia contributors (2019). "Domestication du cheval". *Wikipedia (fr)*. <https://fr.wikipedia.org/w/index.php?oldid=159632453>. CC BY-SA 3.0.
- `fr-gen-5` Wikipedia contributors (2019). "Algorithme de colonies de fourmis". *Wikipedia (fr)*. <https://fr.wikipedia.org/w/index.php?oldid=164051143>. CC BY-SA 3.0.
- `fr-gen-6` Wikipedia contributors (2019). "Bertrand Russell". *Wikipedia (fr)*. <https://fr.wikipedia.org/w/index.php?oldid=165667690>. CC BY-SA 3.0.

## Texts used for statistics, not redistributed

`scripts/data/calibration.json` and `scripts/data/markers_<lang>.json` hold percentile bands,
weights, thresholds, pass rates and word lists. They were computed from the texts below.
`references/calibration.md` gives the counts and the method, and `calibration/README.md`
explains how to fetch the texts again.

Human text, all dated before 2020:

- PubMed Central, open-access research articles in English and in French, 2015–2019
  (Introduction and Discussion sections), through the NCBI E-utilities.
- arXiv abstracts, 2017–2019, through the arXiv API.
- The Brown Corpus, 1961 (informative genres and the "learned" category).
- The Conversation, English and French editions, 2015–2019.
- Wikinews, English and French, 2012–2019.
- Wikipedia featured articles, English and French, in their revision of 31 December 2019.
- OpenEdition Journals, French articles and abstracts in the humanities and social sciences,
  2012–2019.
- HAL, French abstracts, 2015–2019.

AI text: 308 texts written for this project by two tiers of one model family (the Sonnet and
Haiku tiers of Claude), in answer to ordinary requests on the topics of the human texts, and 23
more that were kept out of the calibration and used as a check.

The measurement files attached to the releases hold one row of numbers per text and per
length, labelled with the identifier of the source document. They contain no running text.

## Research

The patterns the skill looks for come from eleven papers on machine-generated text, its
detection and its linguistic features, and from about 120 further papers read for version
3.0. They are listed or named, with what each contributed and what did not survive a check
against the papers themselves, in `references/research-digest.md`.

## Examples

The notes in `examples/G-write-discussion-blind-read-en/notes.md` were made, for a benchmark,
from the Discussion of Bradford JB, Schlaepfer DR, Lauenroth WK, et al. (2017), "Future soil
moisture and temperature extremes imply expanding suitability for rainfed agriculture in
temperate drylands", *Scientific Reports* 7, https://doi.org/10.1038/s41598-017-13165-x,
published under CC BY 4.0. The notes reword the passage; the drafts and the final text in
that folder were written from the notes by a model and are no part of the article. The other
examples use invented studies.
