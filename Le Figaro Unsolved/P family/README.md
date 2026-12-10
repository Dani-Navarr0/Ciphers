# Le Figaro — P family (1896), unsolved

26 personal ads (and a probable 27th), 10 June - 29 July 1896, headed *P* and signed *C.*: the 20 ads of Müller's database (24 June - 29 July;
the file 18960707-Jean holds two P ads) and 6 more found on the Figaro page images (10-20 June; a probable 7th on 28 June; see [ads.md](ads.md)). They mix
heavily abbreviated clear French with code words from a private codebook. The structure is partly read; the meaning of
the code words is not. It is the sister of the [V family](<../V family/README.md>) (August-October 1896), which has the
same design. The ad files and scans stay in [Le Figaro Unsolved](<../README.md>).

- [ads.md](ads.md): the 20 ads of the database, with links to their files, and the 6 ads of 10-20 June 1896 with crops.
- [tests_2026-12-10.md](tests_2026-12-10.md) (10 Dec 2026): six independent tests, each claim checked by three skeptics;
  what holds, what was refuted, transcription checks, the best reading of each ad.
- [tools/openers_check.py](tools/openers_check.py): the weekday test of the opening words.
- Earlier P work is in the V family folder: [structure.md](<../V family/structure.md>) (end), [codebooks_checked.md](<../V family/codebooks_checked.md>),
  [tools/p_ads.txt](<../V family/tools/p_ads.txt>), [tools/p_dates.py](<../V family/tools/p_dates.py>), [tools/ptest.py](<../V family/tools/ptest.py>).

## What is read

**Dates (strong).** The *ba·o* words are dates with V's formula, day = 18 + 17 × vowel + consonant (b 0 … z 16),
counted from day 1 = **Wednesday 10 June 1896**: *bado* 29 June, *bajo* 2 July, *balo* 4 July, *bamo* 5 July,
*baro* 8 July. All six fall between one day before and four days after publication, two on the publication day.
Day 1 was fitted on the same six words, and it is the date of the first P ad found since (10 June 1896, page 4): the
count starts on the day the series began.

**Weekdays (strong, new).** The opening words, put in alphabetical order (*Abat < Achat < Agar < Amas < Aval < Avant
< Avar*), are the weekdays **Tuesday to Monday**, the order of V's *Abo … Ako*. Each names the day the ad was
written; the ad was printed that day or the next. This fits 11 of the 12 ads that open with one of these words. The
exception, 18960708-P (*Avant*, printed on a Wednesday), may be the clear word *avant*. A random assignment of the
seven words to the seven days fits as well in 0.08% of cases. The idea came after looking at the dates (a free search
over all orders reaches 11 of 12 with p ≈ 0.02), so it was then **tested on ads read afterwards**: the four June ads
that open with a weekday word all fit (*Aval* printed Sun 14 and Sat 20 June, *Avar* Tue 16 June, *Achat* Wed 17
June; lags 1, 0, 1, 0). A random weekday word would fit all four with probability (2/7)^4 = 0.7%. Remaining caveats:
*Agar/Amas* and *Aval/Avant* are told apart only by the alphabetical order, and the lag window comes from V. In one ad
the word reads oddly as a day ("*Achat* qui me rend heur[eux]", 17 June). `python -I tools/openers_check.py`

**Words hidden with a letter shift (certain).** *sdagotk* + 14 = GROUCHY (24 June, 9 July); *ymdcquemf* + 14 =
MARQ(U)ISAT (8 July); *oazctqdu* + 14 = CONQ(U)ERI (7 July); *ajpdgzpnz* + 5 = FOUIL(L)EUSE (19 July). In the three
+14 words the U is misprinted. The shift changes from 14 to 5 on 19 July 1896, the day 1 of V's date count.

**Clear text.** Most of each ad is clear French in heavy abbreviations; roughly 30% of the words belong to the code
families below. The ad of 10 July is entirely clear after
its weekday word: "te suppl(ie) [de] tâcher [de] t'arr(anger) autrem(ent). Renc(ontre) que dés(ires) si ard(emment)
me par(aît) b(ien) diff(icile). Souh(aite) suc(cès) du pl(us) prof(ond) de m(on) c(œur)." C. writes *tu* to P.

**Code words.** Families with a numbered consonant, as in V: *aca·o* (acaro, acapo, acamo), *aba·o*, *adi·o*, *gu·o*
(guro, guto, guxo, guvo), *re·an* (reman, retan, revan), *ca·on* (caron, caton), *co··o* (cobro, colmo, corno, cosio),
*e·ir* (epir, evir). P's code words are real words in some language more often than chance (unlike V's), but the book
is not a published real-word code: P has far more pairs of code words one letter apart than any such code would.

## What is not read

No P code word has a proven meaning. The best leads, all unproven: *cam* = TOI (suggestive), *retan* = a masculine
noun such as RENDEZ-VOUS ("Attends premier *retan* qui sera …"), *revan* = RÉPONSE?, *corno* / *colmo* = BAISERS?
("par mille *colmo*"), *acamo* a verb (*acamorais*). Inferring meanings from context was benchmarked on decrypted ads
and is right only about 12% of the time at P's size, so these stay hypotheses.

## What would unlock more

The columns of 10-23 June and 30 July - 3 August 1896 have now been read (6 new P ads; on 31 July a clear ad headed
and signed *V*, see the [V family](<../V family/ads.md>)). The days of 28 June - 26 July without a known P ad have also been read (one
probable P ad, 28 June); 18 July cannot be read: Gallica's copy lacks pages 5-6 (see [ads.md](ads.md)). A phrase written once in clear and once in code would prove a
meaning, as it did twice for V.
