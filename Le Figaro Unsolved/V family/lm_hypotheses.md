# V family — language-model decoding: hypotheses only (9 December 2026)

**Status: unverified hypotheses. Nothing here meets the two-check standard; nothing from this file goes to
"to be reported".** The method's own control run (below) shows how little it can establish at this size.

## Method

- **Corpus:** the 2,877 decrypted ads of Didier Müller's database (apprendre-en-ligne.net, fetched 9 Dec 2026 with
  `tools/fetch_db.py`), with the solver's expansions kept as words (*t[on]* → *ton*) and unreadable passages
  dropped; 2,871 ads are used (those with fewer than two tokens are dropped), 58,681 word tokens
  (`tools/phr_logs/corpus_counts.txt`) of exactly the register the V couple wrote in.
- **Model:** a word bigram model with absolute discounting (`tools/lm_decode.py`).
- **Unknowns:** each of the 102 V code-word types is one latent French word, two code words never meaning the same
  word. Weekdays, dates, numbers, the words in clear and the +6 shifted words are fixed. 561 of the 845 V tokens
  (66%) are code words.
- **Search:** simulated annealing on the summed log-probability of the 56 ads, 24 restarts × 300,000 steps, two
  seeds, 7 and 11 (48 restarts in all; commands in `tools/phr_logs/run_commands.txt`, outputs
  `tools/lm_results_seed7.json` and `lm_results_seed11.json`). A meaning is called *stable* when it is the most
  frequent one for that code word across the restarts.

## Control run: what "stable" is worth

`tools/lm_benchmark.py` repeats the experiment on a known answer: 56 decrypted ads of one couple (Jean, 1896),
with every Jean ad removed from the training corpus, and the 102 most frequent words outside a fixed list of 50
clear words (*et, de, que, je, le, la* …; `CLEAR` in `lm_benchmark.py`) replaced by code labels (951 of 1,776
tokens, 54%), so function words such as *ton, ma, si, ai, me, te, ta* are among the coded types. Same model,
same search, 24 restarts.

- Token accuracy of the best-scoring restart: **29.7%** (mean over restarts 25.6%, best 36.2%). 16 of the 102
  coded types have no candidate in the model's list and could never be recovered (10 for 1897).
- Calibration of the stability signal (modal meaning count over 24 restarts → share of code words decoded right):
  2-7 of 24: 6 of 46 right; 8-11 of 24: 7 of 21; **12 or more of 24: 24 of 35 (69%)**.
- What it gets right are the very frequent function and formula words (*toi, si, ai, amour, mon, plus, pas, me,
  bonheur, ta, te*); it fails on the couple's own words (*ton mari, ma femme, Dieu, Jean*).

A second control on 56 other ads of the same writer (Jean, 1897; 694 of 1,287 tokens coded) gives the same
picture, clearly worse: best restart **26.4%** (mean 15.8%, against 25.6%); 12 or more of 24: 12 of 23 right
(52%, against 69%); 8-11 of 24: 4 of 17. Pooled over both controls: **12 or more of 24 → 36 of 58 right (62%);
8-11 of 24 → 11 of 38 (29%); fewer → 11 of 108 (10%).**

V's accuracy cannot be measured (there is no answer key). V's book is a private list whose entries may be phrases
rather than words, and 66% of its tokens are coded; if V is at least as hard as the controls, its accuracy is
below their 26-30%, a meaning that reaches 12 of 24 in a seed is right about three times in five at most (pooled
controls 36 of 58), and one that reaches 8-11 less than one time in three (11 of 38).

## V results

Both seeds agree on the modal meaning of 31 of the 102 code words (counts in the header of `tools/lm_table.txt`),
but only 20 code words have a modal meaning in 12 or more of the 48 restarts, and 7 of those 20 (*midi, mido,
galbe, erso, dazo, duca, ruda*) are words used once or twice, where the model has one context to fit. The
best-scoring restarts of the two seeds agree on only 6 code words. The readings of different restarts
(`tools/lm_results_seed7.json`, `lm_results_seed11.json`) differ from each other; `tools/lm_vreading_seed7.txt`
shows one of them and is not usable as a decryption.

| Code word | Uses | Most frequent meaning (48 restarts) | seed 7 | seed 11 | Next meanings | Note |
|---|---|---|---|---|---|---|
| midi | 1 | midi | 16/24 | 16/24 | rue 3, sera 2 | *après midi* (8 Aug) is clear French that the code-word pattern caught; the model gets it right: a sanity check, not a finding |
| mido | 2 | tant | 14/24 | 18/24 | trop 4, va 3 | *tout ce que fait mido mido larvo* (22 Aug) |
| galbe | 1 | amitiés | 13/24 | 14/24 | mari 11, adorée 3 | last word of 2 Sept; probably a misprint of *galbo*; "closing word" is all the model sees |
| erzo | 3 | du | 11/24 | 14/24 | impossible 4, vers 4 | *après midi erzo [9 Aug]* and *ezi erzo* (8 Aug, two ads of one day), *Ajo erzo [10 Aug]*: a word before a date in 2 of its 3 uses (the third is followed by the unread *mir*) |
| capro | 3 | Figaro | 10/24 | 13/24 | entre 3, soir 3 | *EN ROUTE capro drito larso flebo*; *Ajo capro dribo drico VIENS mercredi* |
| erso | 1 | cinq | 10/24 | 13/24 | heures 13, heure 5 | *dribo 11 erso et COMPRIS* (29 Aug): a number word after 11? |
| ezi | 4 | matin | 10/24 | 13/24 | Paris 9, dix 3 | *Aco ezi ENCORE [17 Sept]*; *Ago ezi erzo* against *Ago après midi erzo* the same day (8 Aug): "matin" fits that pairing; the earlier reading as a negation is not supported |
| larco | 5 | soir | 10/24 | 12/24 | deux 9, matin 6 | *Ako larco driso 11*; *Ado larco.*; *PENDANT TOUS CES larco* (16 Oct) |
| dazo | 1 | impossible | 10/24 | 10/24 | désolé 7, Paris 5 | first word of 5 Aug |
| miro | 7 | mon | 10/24 | 10/24 | ma 5, sans 4 | *miro frapa* ×3 (with *frapa* = amour below: "mon amour"?) |
| frapa | 11 | amour | 8/24 | 10/24 | toi 4, cœur 3 | *un frapa*, *PLEIN frapa CONFIANCE*, *AVEC frapa*, *miro frapa* |
| nuda | 3 | cœur | 8/24 | 10/24 | qu 3, vie 3 | *DE nuda EN flebo* (14 Oct) |
| larpo | 15 | où | 7/24 | 10/24 | reçu 9, pas 6 | the opener after the date in 10 ads; *reçu* (the other session's guess) is the model's second choice |
| duca, miso, erdo, galko, ruda, galbo, nufa | | baise, votre, plus, heures, pardon, toi, lettre | ≤ 7 | ≤ 10 | | below the useful tier |

Everything below 12 of 48 is left out; the complete per-word counts are in `tools/lm_table.txt`.

## What this does and does not say

- The only meanings worth carrying forward as **working hypotheses** are *frapa* = amour (with *miro frapa* = "mon
  amour"), *ezi* = matin / *erzo* = a word before a date (from the 8 August pair of ads), *larco* = soir and
  *capro* = Figaro. *ezi, erzo, larco* and *capro* reach 12 of 24 in one seed (about three in five by the pooled
  controls, 36 of 58); *frapa* (8 and 10 of 24) and *miro* (10 and 10) stay in the 8-11 tier, where the controls
  give 11 of 38 (29%).
- The model cannot decide the frequent closing words (*galda, milo, larzo, erdo, frata*): no meaning reaches 12
  of 48 for any of them (*erdo*'s most frequent, *plus*, has 6 and 8 of 24); the restarts fill them with
  different plausible formula words (*vous, toi, bien, plus, baisers*).
- It also assumes one code word = one word. If the V entries are phrases (*je t'aime*, *mille baisers*, *à
  bientôt*), as the fixed groups *drivo drixo mijo* / *drivo drizo milo* suggest, the model is mis-specified for
  exactly the words that matter most.

## What would change the picture

More text from the same couple (see [to_check_by_hand.md](to_check_by_hand.md)). A phrase-level model was tried
the same afternoon; see the next section: negative.

## Phrase-level model and the P series (9 December 2026, afternoon)

**Result: negative.** Letting a code word stand for a phrase does not help, and the model's "stable" readings of
V's and P's closing words are the training corpus's own favourite formulas, not evidence about the book.

**Method** (`tools/lm_phrase.py`, annealer in C, `tools/phr_anneal.c`, checked against the Python scorer to
floating-point precision, `tools/phr_logs/c_vs_python_check.txt`): candidate meanings are the single words and
the frequent 2-4-word formulas of the training corpus (*je t'aime*, *mille baisers*, *poste restante*, *ton
mari* …): 1,383 formulas plus 1,074-1,132 words depending on the ads' clear words (2,457 candidates for P+V,
2,515 for V alone); with Jean removed, the controls have 1,998 (1896) and 2,065 (1897) candidates, 1,098 of
them formulas. A bonus λ per extra word counters the length penalty of the bigram score. The P series is parsed
like V (`parse_p` in `tools/lm_phrase.py`; `tools/p_ads.py` extracts the ads and checks their structure): 14
code pages *aba, aca, adi, gu, re, ca, co, do, e, i, la, le, fo, de* plus the weekday page *a*, dates from 10
June 1896, *sdagotk* + 14 = GROUCHY. P and V can be decoded jointly under a page mapping P page → V page that
makes (page, entry) one shared meaning in both series.

**Controls (56 ads of Jean each, all Jean ads removed from training; the frequent formulas of the held-out ads,
*ton mari*, *ma femme*, *je t'adore* …, are coded as single units together with the frequent words):**

| Control | Coded units (types, of them phrases) | λ | Token accuracy, best restart | Phrases recovered (modal meaning) | Stable in 12+ of 24 → right |
|---|---|---|---|---|---|
| Jean 1896 | 102 (32 phrases) | 0 | 31.0% | 3 of 32 | 20 of 33 |
| Jean 1896 | | 1 | 22.9% | 1 of 32 | 14 of 36 |
| Jean 1896 | | 2 | 7.0% | 2 of 32 | 4 of 22 |
| Jean 1897 | 102 (27 phrases) | 0 | 20.9% | 0 of 27 | 15 of 30 |
| Jean 1897 | | 1 | 13.0% | 0 of 27 | 11 of 30 |
| Jean 1897 | | 2 | 2.1% | 1 of 27 | 4 of 18 |

29 (1896) and 25 (1897) of the 102 coded types, phrases included, are absent from the candidate list; the logs
do not split these into words and phrases. At λ = 0 the phrase model scores 31.0% (1896) and 20.9% (1897) against
the word-level model's 29.7% and 26.4% on the same 56 ads (the coded sets differ: 629 of 1,428 units against
951 of 1,776 tokens for 1896), so it is no better, and it recovers 3 of 59 phrases (5%). The bonus λ only hurts
(the 1,098 extra candidates dilute the search, and a bonus for long meanings fills the ads with formulas). A
meaning stable in 12+ of 24 restarts is right 56% of the time at λ = 0 (35 of 63), a little below the
word-level controls (62%).

**Why the readings look convincing and are not.** The training corpus (2,871 ads; counts in
`tools/phr_logs/corpus_counts.txt`) is dominated by one couple's formulas: *ton mari* occurs 340 times and ends
305 ads (11% of the corpus), *à toi* 344 times, *t'aime* 307,
*baisers* 232, *je t'aime* 153, *je t'adore* 117, *poste restante* 87. So any code word that sits at the end of
an ad is read as one of these. V alone (λ = 1, 4 runs, 144 restarts): *larzo* → "ton mari" in 82 of 144 restarts
(then *t'adore*, *je t'adore*), *erdo* → "je t'adore" 47 / "je t'aime" 40, *galda* → "t'aime" / "je t'aime" /
"t'adore", *milo* → "à toi" / "je t'adore" / "t'adore", *larvo* → "à toi" 45. P alone (λ = 1, 4 runs, 144
restarts) is even more "stable": *cam* → "toi" 143 of 144, *cosio* → "ton mari" 137, *guro* → "je t'aime" 130,
*ibis* → "je t'adore" 93 + "t'adore" 51, *colmo* → "baisers" 142, *retan* → "de toi" 136. With 100 coded tokens
and 36 keys the annealer finds nearly the same optimum every time (best scores −1594 to −1598); that optimum is
"P ends his ads the way Jean does", which is what the corpus rewards, and the controls show that a coded phrase
is read right in 1 case of 59 at λ = 1, the setting of these runs (3 of 59 at λ = 0).
Of the word-level working hypotheses, the phrase model keeps *larco* = soir (36 of 144 at λ = 1; 14 of 24 at
λ = 0) and, weakly, *frapa* = amour (38 of 144; 12 of 24 at λ = 0; not among *frapa*'s top three readings in the
joint P+V runs). *ezi* and *capro* have no stable phrase-level reading (below every cutoff printed in
`tools/phr_logs/phr_report.txt`). *erzo* keeps a function-word reading before a date (*le* 39 / *du* 35 of 144;
*du* 10 of 24 at λ = 0). New and unverified: *mivo* → "poste restante" in 51 of 144 restarts (per run 6, 13, 18,
14 of 24, 24, 48, 48); all 5 uses of *mivo* follow *att[ends]* within two words, with *nufa* (read "lettre",
77 of 144) between them in 2 of the 5. That is the model's fit, not a decryption of *att nufa mivo*.

**Sharing test (does one P-to-V page mapping fit better than none?).** Scores are the best of the restarts of
the joint P+V fit, λ = 1 (higher is better); all runs are in `tools/phr_logs/phr_report.txt`, the logs named
there and `run_commands.txt`:

| Run | Restarts | Best score |
|---|---|---|
| No sharing (identity), seed 1 | 48 | −5853.7 |
| No sharing (identity), seed 2 | 48 | −5812.3 |
| 52 random-mapping runs over 40 distinct mappings (the 12 Python-annealer runs repeat 12 of the C runs' mappings) | 12 each | max −5829.8, median −5874.4, min −5902.7 |
| Best two random mappings re-run | 48 each | −5836.6, −5858.5 |
| Searched mapping (coordinate ascent over 547 candidate mappings, 3 sweeps): *i* → *nu*, *co* → *mi*, *aca* → *nu*, the other 11 P pages unshared | 48 | −5844.6 |

Two things make this test weak. The noise is large: the same no-sharing model moves by 41 between two seeds,
and the best-minus-median spread within a run is about 40. And merging P keys into V keys is not neutral:
it relaxes the rule that two code words never share a meaning and shrinks the search, so even random mappings
land within noise of no sharing. The searched mapping does no better: −5844.6 is below the no-sharing run at
seed 2 (−5812.3) and below the best random mappings (−5829.8 at 12 restarts, −5836.6 at 48). The search's own
short inner evaluations (6 × 100,000 steps) rose from −5973.6 to −5919.8, a gain of 54 that the full runs do
not reproduce. So this test gives **no evidence for a shared book**; it cannot rule one out either, because the
model is too weak to tell a real mapping from a random one.

**Conclusion.** A phrase-level model at this size cannot recover a private codebook, and the P and V ads
together do not give the model enough signal to tell a real shared book from a random one. Nothing from this
section is a reading of the V or P ads. The structural evidence for one couple (same design, P ends 29 July, V
starts 4 August, the date code with a new day 1, P's *Abat*/*Achat* = V's *abo*/*aco*) stands on its own and
does not depend on these runs. What would change the picture is still more text from the same couple, read by
hand on Gallica.

**Still carried as working hypotheses after both sections:** *larco* = soir and *frapa* = amour (both weak),
*erzo* = a function word before a date. Reaching the 12-of-24 tier at word level only, with no stable phrase-level
reading: *ezi* = matin, *capro* = Figaro. Nothing else.
