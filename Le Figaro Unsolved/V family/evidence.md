# V family: what is proven, with evidence anyone can check (9 December 2026)

This file lists only results that follow from the printed ads, without guessing meanings. Ad references are
the file names in [ads.md](ads.md) (e.g. 0806 = 18960806-V). Ads are quoted as printed.

## 1. The weekday and date code (certain)

- The first word of the ads from 4 Aug to 13 Sept follows the weekday of writing: *Abo* Tuesday, *Aco* Wednesday,
  *Ado* Thursday, *Afo* Friday, *Ago* Saturday, *Ajo* Sunday, *Ako* Monday (35 of 35 ads).
- The *ba·o / be·a / bi·u / bo·i* words are dates. Consonants b c d f g j k l m n p r s t v x z count 0-16 and the
  vowel a e i o counts 0-3: day = 18 + 17 × vowel + consonant, day 1 = Sunday 19 July 1896. From 11 Aug to
  17 Sept the second word of nearly every ad is its own publication date (*bako* = 11 Aug in 0811, *balo* = 12 Aug
  in 0812, …). After a day without an ad, the next ad also names the missed day (0818: *baso bato* = 17 and 18 Aug).
- Small numbers: *a·o* words = 1-17 in the same consonant order (*de alo amo* = "de 8 [à] 9"; 0920 *bivu a apo* =
  "22 Sept à 11").

## 2. Words hidden with a letter shift (certain)

Plain = cipher + 6: *yhliony* EN ROUTE (0806), *zyl zlcmyol wbuox* FER FRISEUR CHAUD and *xicanm* DOIGTS (0820),
*hycay* NEIGE (0828), *muay* SAGE (0811), *lyjim* REPOS and *vihbyom* BONHEU(R) (1001), *zuvly* FABRE (0818),
*pcyh* VIEN(S) (0830). With one misprinted letter: *utay* = A(Z→N)GE = ANGE (0822), *lioay* = ROUGE (0815).

## 3. Code word ↔ clear word in the same context (found by a program, not by choice)

A script compared every word of the 56 ads with its neighbours and listed the places where the same neighbours
surround a code word in one ad and a clear word in another (script [tools/swaps.py](tools/swaps.py), re-runnable
over [tools/v_ads.txt](tools/v_ads.txt)). Three cases are clean:

| Neighbours | Code word | Clear word | Conclusion |
|---|---|---|---|
| *drivo* _ *milo* | 0808 *Ago ezi erzo mir larso galbo drivo **drizo** milo larzo* (also 0825, 0902, 1008, 1014: *drizo milo*) | 1004 *… cabro driko mijo drivo **être** milo larzo …* | *drizo* = ÊTRE |
| *drito larso* _ *ca·ro* | 0806 *… drito larso **flebo** cagro drivo …*; 0830 *… drito larso **flebo** cabro erxo …* | 1004 *Ago drito larso **ret.** cabro driko …* | *flebo* = RET[OUR] |
| *drilo* _ *frapa* | 0918 *… drivo drixo mizo drizo galbo larzo drilo **miro** frapa* | 0812 *… et flero nula drilo **un** frapa …* | *miro* is a determiner (UN, MON …) |

The phrase *drivo drizo milo* occurs 5 times, so the ÊTRE case rests on a fixed phrase, not a single ad.
The RETOUR case matches three neighbouring words (*drito larso* before, a *ca·ro* word after) in three ads.

Weaker cases: *cher **nuba*** (1003) and *cher **nlea*** (1015): *nuba* is a word of address after CHER;
*plein frapa **confiance** mifo* (0813) and *larvo frapa **frasa** mifo* (0830): *frasa* fills the place of a noun
such as CONFIANCE.

## 4. Readings that follow from these, not yet proven

These fit every context but have no code ↔ clear swap yet: *drilo* = SOIS (before SAGE 0811, 0826, ANGE 0809,
0822, UN 0812), *drivo* = VEUX, *milo* = À TOI ("[je] veux être à toi"), *frapa* = AMOUR, *miro* = MON,
*miso* = TON. See [structure.md](structure.md). They should not be reported as solved.

## 3b. Word-class matches (same script with `-n`, 9 December 2026)

`python -I tools/swaps.py -n` first replaces the proven words (*drizo* → ÊTRE, *flebo* → RETOUR) and expands the
clear abbreviations (*touj* → TOUJOURS, *ret* → RETOUR …), then repeats the search. With three matching neighbours:

| Neighbours | Code word | Clear (or proven) word | What it shows |
|---|---|---|---|
| *drivo* _ *galda milo* | 0806 *cagro drivo **fleco** galda milo* | 1008 *erdo drivo **drizo** (ÊTRE) galda milo* | *fleco* takes the place of ÊTRE: an infinitive or a word like ÊTRE |
| *drito larso* _ *cagro* | 0807 *drito larso **alepo** cagro* (= *flepo*, as in 0903) | 0806 *drito larso **flebo** (RETOUR) cagro* | *flepo* is a noun in the place of RETOUR (DÉPART? ARRIVÉE?) |
| *drido* _ *drivo* | 0916 *pens. drido **desdo** drivo maint.* | 0912 *tu drido **plutôt** drivo drizo* | *desdo* is an adverb in the place of PLUTÔT |

These give word classes, not meanings. *flebo* (RETOUR) and *flepo* are entries 1 and 11 of the *fle* page, so that
page holds nouns of this kind.
