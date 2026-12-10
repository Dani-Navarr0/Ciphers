# The V and P families (Le Figaro, June - October 1896): report for Didier Müller

Daniel Navarro Leiva, December 2026. Working files, scripts and scan crops are in the GitHub repository
https://github.com/Dani-Navarr0/Ciphers, folders `Le Figaro Unsolved/V family` and `Le Figaro Unsolved/P family`.

## 1. Summary

- **Neither family is decrypted.** Both use a private codebook. Their structure is read: dates, weekdays, small numbers
  and the words hidden with a letter shift. In V, two code words are proven by the same phrase printed once in code
  and once in clear: *drizo* = ÊTRE and *flebo* = RETOUR. No other content code word in V or P can be proven from the
  ads we have.
- **The two families are built the same way**, and they follow each other in time: P runs 10 June - 29 July 1896, V
  runs 31 July - 16 October 1896. They are probably the same correspondents with a new codebook, but this is not proven.
- **We found 14 ads that are not in your database** on the Figaro page images (Gallica): 7 P ads of June 1896, a
  clear V ad of 31 July 1896, and a clear exchange "A. V. 14" / "G. M." of 18-29 October 1896 (6 ads). They are
  listed with their sources in section 5.
- **Two transcription points and one misprint** are given in section 6.

## 2. The V family (56 ads, 4 August - 16 October 1896)

The 56 ads are the 54 signed *V.* in your database (4 August - 14 October 1896) and the 2 headed *A* (15-16 October), which use the same code words.

**What is read (certain):**

- **Code words** are a stem, a consonant and an ending (*lar·o*, *dri·o*, *fra·a*, *mi·o*, *gal·a* …). The consonant
  numbers the entry within its stem, 1-17, in the order b c d f g j k l m n p r s t v x z.
- **Weekday of writing.** The first word gives the day the ad was written: *Abo* Tuesday, *Aco* Wednesday, *Ado*
  Thursday, *Afo* Friday, *Ago* Saturday, *Ajo* Sunday, *Ako* Monday. This holds in 35 of 35 ads, 4 August - 13
  September.
- **Dates.** The words *ba·o, be·a, bi·u, bo·i* are dates: day = 18 + 17 × vowel (a 0, e 1, i 2, o 3) + consonant (b 0
  … z 16), counted from day 1 = Sunday 19 July 1896. From 11 August to 17 September the second word is the ad's own
  date in 23 of 34 ads (*bako* = 11 August, *balo* = 12 August …); others give the day before or two dates. Some ads
  name meeting dates ahead.
- **Small numbers.** The other *a·o* words are numbers 1-17, used for hours ("de *alo amo*" = from 8 to 9).
- **Hidden words**, with each letter moved back six places (plain = cipher + 6): *yhliony* EN ROUTE, *muay* SAGE,
  *hycay* NEIGE, *lyjim* REPOS, *vihbyom* BONHEU(R), *zuvly* FABRE, *pcyh* VIEN(S), *zyl zlcmyol wbuox* FER FRISEUR
  CHAUD, *xicanm* DOIGTS. Two of them have one misprinted letter: *utay* ANGE and *lhoay* ROUGE.
- **Two meanings proven by code/clear swaps:**
  - *drivo **drizo** milo* (five times) against *drivo **être** milo* (4 October) gives *drizo* = ÊTRE.
  - *drito larso **flebo** ca·ro* (6 and 30 August, and *flepo* on 3 September) against *drito larso **ret.** cabro*
    (4 October) gives *flebo* = RETOUR.

**What was ruled out:**

- **Brunswik (1869).** The group numbers were read on the scans (être 3574, retour 7414, mon 5626, ton 8274 …). If the
  codebook used Brunswik with a constant added and pages of 17 entries, the two proven words would have to differ by
  a multiple of 17; they do not ((7414 − 3574) + 16 = 3856, which leaves 14). The book's own modifications were also
  tried (digits changed or moved, 480,000 combinations): none puts *mon* and *ton* in adjacent entries, as *miro* and
  *miso* would need. That second test assumes those two readings.
- **An alphabetical codebook** is unlikely. Code words of the same stem that stand next to each other in an ad have
  close entry numbers: a mean gap of 3.02, against 4.99 by chance (p = 0.0005) and 5.84 for an alphabetical book. If
  the book were alphabetical, *drizo* = ÊTRE at entry 17 would also rule out the guesses *drilo* = SOIS and *drivo* =
  VEUX. The book is more probably ordered by phrase or theme.
- **Statistical decoding.** It cannot prove meanings at this size. On decrypted ads whose answer was known, a
  language-model decoder recovered 26-30% of the hidden words. A phrase-matching method recovered neither ÊTRE nor
  RETOUR when they were hidden from it.

**Size of the problem.** 561 of the 845 words in the ads are code, written with 102 different code words, most of
them used only a few times. Without the codebook or more text that mixes code and clear words, the content code
words can be guessed but not proven.

## 3. The P family (27 ads, 10 June - 29 July 1896)

The 27 ads are the 20 in your database (24 June - 29 July; the image filed as 18960707-Jean holds two P ads) and 7
found on the page images (10-28 June, section 5). The ads are headed *P* and signed *C.*

- **Dates.** The *ba·o* date words use V's formula with day 1 = **Wednesday 10 June 1896** (*bado* 29 June, *bajo* 2
  July, *balo* 4 July, *bamo* 5 July, *baro* 8 July). Day 1 was first fitted from these five date words alone (six
  uses, since *balo* appears twice). The first P ad found afterwards is printed on exactly that day, 10 June: the count
  starts on the day the series began.
- **Weekday of writing (new).** The opening words, put in alphabetical order (*Abat < Achat < Agar < Amas < Aval <
  Avant < Avar*), are the weekdays **Tuesday to Monday**, the same order as V's *Abo … Ako*. Each names the day the ad
  was written; it is printed that day or the next.
  - In your 20 ads this fits 11 of the 12 that open with one of these words. The exception is 8 July *Avant*, perhaps
    simply the clear word *avant*. A random assignment of the seven words to the seven days fits as well in 0.08% of
    cases.
  - The rule was then tested on the June ads found later, and all four fit: *Aval* (Saturday) printed Sun 14 and Sat
    20 June, *Avar* (Monday) printed Tue 16 June, *Achat* (Wednesday) printed Wed 17 June. The chance of that is
    (2/7)⁴ = 0.7%.
  - This explains why *Achat* opens ads printed on Thursdays 25 June, 9 July and 23 July: they were written on the
    Wednesday.
- **Hidden words.** *sdagotk* + 14 = GROUCHY (24 June and 9 July), *ymdcquemf* + 14 = MARQ(U)ISAT (8 July), *oazctqdu*
  + 14 = CONQ(U)ERI (7 July). On 19 July the shift changes: *ajpdgzpnz* + 5 = FOUIL(L)EUSE. 19 July 1896 is day 1 of
  V's date count.
- **Code words** come in families with a numbered consonant, as in V: *aca·o, aba·o, adi·o, gu·o, re·an, ca·on,
  co··o, e·ir*.
  - P's book is not a published real-word telegraph code. P has 28 pairs of code words that differ by one letter,
    which such codes avoid, and *guxo* is a word in none of the telegraph languages.
  - No P code word has a proven meaning. Inferring meanings from context was tested on decrypted ads where the answer
    was known: the top guess was right only 12% of the time at P's size.
  - Remaining leads, unproven: *cam* = TOI. *retan* is a masculine noun ("Attends premier *retan* qui sera …"), perhaps
    RENDEZ-VOUS. *revan* and *caton* are things awaited "avec imp[atience]".
- **Clear text.** The ad of 10 July is entirely clear after its weekday word.

## 4. Ties between P and V

| | P (10 June - 29 July) | V (31 July - 16 October) |
|---|---|---|
| Code words | stem + numbered consonant (b … z = 1-17) + ending | the same |
| Date code | day = 18 + 17 × vowel + consonant; day 1 = 10 June (the first ad) | the same formula; day 1 = 19 July |
| First word | weekday of writing, *Abat … Avar* (alphabetical) = Tue … Mon | weekday of writing, *Abo … Ako* = Tue … Mon |
| Hidden words | Caesar +14, then +5 from 19 July | Caesar +6 |
| Heading / signature | P … C. | V … V. |

- P's last ad is 29 July. A **clear ad headed and signed V appears on 31 July**, and the coded V series starts on 4
  August, with no overlap between the two series.
- The P ad of 19 July changes its shift on the day that V later uses as day 1.
- The writer of the 31 July V ad abbreviates as C. does in P: "Merci **exq.** l. et **souv.**" (31 July), against
  "mon cœur garde **souv. exq.**" (16 June) and "merci **exq.** surpr." (14 July).
- The stems differ (P *aca, gu, re, co*; V *lar, dri, fra, mi*), so a new codebook was used.

**Conclusion:** most likely one couple who renewed their codebook and signature in late July 1896. This is a strong
circumstantial link, not a proof.

## 5. Ads not in your database (read on the Gallica page images)

Each ad was transcribed by two independent readers who agreed letter for letter, and checked again on a crop. The
date was read on the issue's masthead. "Page" is the newspaper page. The crops are in this repository
(`P family/images/`, `V family/scans/18960731-V.png`).

**P series (heading P, signed C.):**

| Printed | Gallica | Page | Ad, as printed |
|---|---|---|---|
| Wed 10 June 1896 | bpt6k283673j | 4 | P Après si pénibles journ. att. et esp. un peu reste tendrem. tien avec mille b. C. |
| Fri 12 June 1896 | bpt6k2836759 | 5 | P Tendres pens. et souh. de m. cœur t'acc. carne att. caton avec imp. ibis surt. cam C. |
| Sun 14 June 1896 | bpt6k2836772 | 5 | P Aval merci du bien que me fais irai chercher civil boule plus souv. post. t'ad. C |
| Tue 16 June 1896 | bpt6k283679t | 6 | P Avar mon cœur garde souv. exq. d'ador. jour. En att. revan com. conv. am. in. cam C. |
| Wed 17 June 1896 | bpt6k283680r | 5 | P Achat qui me rend heur. suis et serai touj. av. t. et à t. de qque façon que voudras ibis C. |
| Sat 20 June 1896 | bpt6k283683w | 5 | P aval av. exq. gwendo approuve idée convers. casa av. m. tâche pass. caron guvo ibis av. corno C |
| Sun 28 June 1896 | bpt6k283691g | 5 | P. Pensée te quitte pas tendres amitiés. C. (one line, in clear; very probably P) |

**V, in clear:**

| Printed | Gallica | Page | Ad, as printed |
|---|---|---|---|
| Fri 31 July 1896 | bpt6k283724h | 6 | V Merci exq. l. et souv. hier qui me f. t. de b. par am. p. t. fer. ef. p. suivre tes b. cons. V. |

**The "A. V. 14" / "G. M." exchange, in clear.** It begins two days after the last coded ad (18961016-A). These ads
have no code words and no proven link to V. "A. V. 14" looks like a reply-box form (compare "Écrire A. V. 14, au
Figaro", 28 July 1878).

| Printed | Gallica | Page | Ad, as printed |
|---|---|---|---|
| Sun 18 Oct 1896 | bpt6k283803r | 5 | A: V: 14. Avez lettre bureau indiqué. G. M. |
| Tue 20 Oct 1896 | bpt6k283805h | 6 | A. V. 14. Avez lettre bureau indiqué. G. M. |
| Thu 22 Oct 1896 | bpt6k2838078 | 6 | A: V: 14. Avez lettre bureau indiqué. G. M. |
| Fri 23 Oct 1896 | bpt6k283808n | 6 | A. V. 14. Suis aller il n'y a rien bien. A. V. |
| Sat 24 Oct 1896 | bpt6k2838091 | 5 | A V. 14. — Allez bureau aujourd'hui samedi. Trouverez lettre et explication. G. M. |
| Thu 29 Oct 1896 | bpt6k283814g | 6 | A V. 14. Avez-vous pas lu le Figaro samedi? Avez bureau indiqué lettres et explication, G. M. |

## 6. Transcription points

- **18960912-V** prints *bign*, which is the date word ***bigu*** set with an upside-down u: day 56 = Saturday 12
  September 1896, the ad's own date. The next word, *bijo*, is probably *biju* (13 September).
- **18960729-P** prints ***reyan***, not *revan*, probably a compositor's slip for *revan*.
- All 56 V/A transcriptions and the P transcriptions were compared with the scans letter by letter. The odd forms
  (*zionaly, myvyl, nbyke, utay, lhoay* …) are printed that way; they are misprints of 1896, not reading errors.

## 7. What was searched (negative results)

- **Gallica full-text search**, press 1890-1899, for V code words (*larzo, drizo, frapa, flebo*). The only matches
  are the known Figaro ads; the hits in other papers were OCR noise.
- **Your database, 1896-1900.** No ad outside the 56 known ones uses V code words.
- **Figaro personal columns read on the page images:**
  - 10 June - 3 August 1896: every day except 18 July (Gallica's copy has only pages 1-4) and nine July days that
    hold known P ads and were not read in full (2, 7-10, 12, 14, 28, 29 July).
  - 17 October - 8 November 1896.
- **No published codebook** with this design (stem + 17 numbered consonants + ending) was found.

## 8. Questions

1. Do you know of any other copy of Le Figaro of 18 July 1896, pages 5-6 (the personal column)?
2. Have readers ever sent you anything on these ads, or a codebook with syllable code words of this kind?
3. Would you like the new ads (section 5) added to your database? We can send the crops.

Accuracy: high for everything marked as read, proven or measured (the scripts are in `V family/tools/` and
`P family/tools/`); the P-V link and the leads in section 3 are stated as unproven.
