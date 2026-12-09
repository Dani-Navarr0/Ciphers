# V family — language-model decoding: hypotheses only (9 December 2026)

**Status: unverified hypotheses. Nothing here meets the two-check standard; nothing from this file goes to
"to be reported".** The method's own control run (below) shows how little it can establish at this size.

## Method

- **Corpus:** the 2,877 decrypted ads of Didier Müller's database (apprendre-en-ligne.net, fetched 9 Dec 2026 with
  `tools/fetch_db.py`), with the solver's expansions kept as words (*t[on]* → *ton*) and unreadable passages
  dropped: 61,552 word tokens of exactly the register the V couple wrote in.
- **Model:** a word bigram model with absolute discounting (`tools/lm_decode.py`).
- **Unknowns:** each of the 102 V code-word types is one latent French word, two code words never meaning the same
  word. Weekdays, dates, numbers, the words in clear and the +6 shifted words are fixed. 561 of the 845 V tokens
  (66%) are code words.
- **Search:** simulated annealing on the summed log-probability of the 56 ads, 24 restarts × 300,000 steps, two
  seeds (48 restarts in all). A meaning is called *stable* when it is the most frequent one for that code word
  across the restarts.

## Control run: what "stable" is worth

`tools/lm_benchmark.py` repeats the experiment on a known answer: 56 decrypted ads of one couple (Jean, 1896),
with every Jean ad removed from the training corpus, and the 102 most frequent content words replaced by code
labels (951 of 1,776 tokens, 54%). Same model, same search, 24 restarts.

- Token accuracy of the best-scoring restart: **29.7%** (mean over restarts 25.6%, best 36.2%).
- Calibration of the stability signal (modal meaning count over 24 restarts → share of code words decoded right):
  2-7 of 24: 6 of 46 right; 8-11 of 24: 7 of 21; **12 or more of 24: 24 of 35 (69%)**.
- What it gets right are the very frequent function and formula words (*toi, si, ai, amour, mon, plus, pas, me,
  bonheur, ta, te*); it fails on the couple's own words (*ton mari, ma femme, Dieu, Jean*).

A second control on 56 other ads of the same writer (Jean, 1897; 694 of 1,287 tokens coded) gives the same
picture, a little worse: best restart **26.4%** (mean 15.8%); 12 or more of 24: 12 of 23 right (52%); 8-11 of
24: 4 of 17. Pooled over both controls: **12 or more of 24 → 36 of 58 right (62%); 8-11 of 24 → 11 of 38 (29%);
fewer → 11 of 110 (10%).**

V is harder than these controls: V's book is a private list whose entries may be phrases rather than words, and
66% of its tokens are coded. So for V the true accuracy is below 30%, and a meaning that reaches 12 of 24 in a
seed has at best a three-in-five chance of being right; one that reaches 8-11 has less than one in three.

## V results

Both seeds agree on the modal meaning of 31 of the 102 code words, but only 20 code words have a modal meaning
in 12 or more of the 48 restarts, and most of those are words used once or twice (where the model has one
context to fit). The best-scoring restarts of the two seeds agree on only 6 code words. The full readings
(`tools/lm_vreading_seed7.txt`) differ from restart to restart and are not usable as decryptions.

| Code word | Uses | Most frequent meaning (48 restarts) | seed 7 | seed 11 | Next meanings | Note |
|---|---|---|---|---|---|---|
| midi | 1 | midi | 16/24 | 16/24 | rue 3, sera 2 | *après midi* (8 Aug) is clear French that the code-word pattern caught; the model gets it right: a sanity check, not a finding |
| mido | 2 | tant | 14/24 | 18/24 | trop 4, va 3 | *tout ce que fait mido mido larvo* (22 Aug) |
| galbe | 1 | amitiés | 13/24 | 14/24 | mari 11, adorée 3 | last word of 2 Sept; probably a misprint of *galbo*; "closing word" is all the model sees |
| erzo | 3 | du | 11/24 | 14/24 | impossible 4, vers 4 | *après midi erzo [9 Aug]* and *ezi erzo* (8 Aug, two ads of one day), *Ajo erzo [10 Aug]*: a word before a date |
| capro | 3 | Figaro | 10/24 | 13/24 | entre 3, soir 3 | *EN ROUTE capro drito larso flebo*; *Ajo capro dribo drico VIENS mercredi* |
| erso | 1 | cinq | 10/24 | 13/24 | heures 13, heure 5 | *dribo 11 erso et COMPRIS* (29 Aug): a number word after 11? |
| ezi | 4 | matin | 10/24 | 13/24 | Paris 9, dix 3 | *Aco ezi ENCORE [17 Sept]*; *Ago ezi erzo* against *Ago après midi erzo* the same day (8 Aug): "matin" fits that pairing; the earlier reading as a negation is not supported |
| larco | 5 | soir | 10/24 | 12/24 | deux 9, matin 6 | *Ako larco driso 11*; *Ado larco.*; *PENDANT TOUS CES larco* (16 Oct) |
| dazo | 1 | impossible | 10/24 | 10/24 | désolé 7, Paris 5 | first word of 5 Aug |
| miro | 7 | mon | 10/24 | 10/24 | ma 5, sans 4 | *miro frapa* ×4 (with *frapa* = amour below: "mon amour"?) |
| frapa | 11 | amour | 8/24 | 10/24 | toi 4, cœur 3 | *un frapa*, *PLEIN frapa CONFIANCE*, *AVEC frapa*, *miro frapa* |
| nuda | 3 | cœur | 8/24 | 10/24 | qu 3, vie 3 | *DE nuda EN flebo* (14 Oct) |
| larpo | 15 | où | 7/24 | 10/24 | reçu 9, pas 6 | the opener after the date in 10 ads; *reçu* (the other session's guess) is the model's second choice |
| duca, miso, erdo, galko, ruda, galbo, nufa | | baise, votre, plus, heures, pardon, toi, lettre | ≤ 7 | ≤ 10 | | below the useful tier |

Everything below 12 of 48 is left out; the complete per-word counts are in `tools/lm_table.txt`.

## What this does and does not say

- The only meanings worth carrying forward as **working hypotheses** are *frapa* = amour (with *miro frapa* = "mon
  amour"), *ezi* = matin / *erzo* = a word before a date (from the 8 August pair of ads), *larco* = soir and
  *capro* = Figaro. Each has, by the control runs, roughly a one-in-three to three-in-five chance of being right.
- The model cannot decide the frequent closing words (*galda, milo, larzo, erdo, frata*): every restart fills
  them with a different plausible formula word (*vous, toi, bien, plus, baisers*).
- It also assumes one code word = one word. If the V entries are phrases (*je t'aime*, *mille baisers*, *à
  bientôt*), as the fixed groups *drivo drixo mijo* / *drivo drizo milo* suggest, the model is mis-specified for
  exactly the words that matter most.

## What would change the picture

More text from the same couple (see [to_check_by_hand.md](to_check_by_hand.md)), or a phrase-level model with a
small set of candidate formulas, which would need an independent check before any reading is reported.
