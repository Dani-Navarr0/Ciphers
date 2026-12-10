# Le Figaro — V family (1896), unsolved

56 personal ads in a private codebook code: 54 signed *V.* (4 August - 14 October 1896) and 2 headed *A* (15-16 October 1896) that use the same code words. The code is not broken: its structure and its dates are read, but the meaning of its content words is not. The ad files and scans stay in [Le Figaro Unsolved](<../README.md>); this folder holds the analysis so far.

**Why the V family cannot be solved from the ads alone.** The V ads use a private codebook: each code word stands for a word or phrase from a list the two correspondents kept and never published. Its structure can be read, and so can everything built on numbers: the dates, weekdays and hours, and the words hidden with a letter shift. The meaning of a content code word, though, can only be shown where the same phrase appears once in code and once in clear. That happens twice in the 56 ads (*drizo* = ÊTRE, *flebo* = RETOUR; [evidence.md](evidence.md)). The book is not a published one: Brunswik's 1869 code and alphabetical dictionaries were tested against these anchors and ruled out ([tests_2026-12-10.md](tests_2026-12-10.md)). So there is no external list to look meanings up in. About two-thirds of the words in the ads (561 of 845) are code, written with 102 different code words, and almost all of those appear only a few times. That leaves too few contexts to pin down meanings by statistics. Language-model and phrase-matching methods, tested on decrypted ads where the answer is known, recover at best 26–30% of hidden words, mostly common function words, and blindly recover neither of the two proven ones ([lm_hypotheses.md](lm_hypotheses.md)). Meanings guessed this way stay guesses. Searches for more text from the couple found none: Gallica's full-text search of the 1890–1899 press, Müller's database through 1900, and the Figaro columns of 17 October – 8 November 1896. The clear A. V. 14 / G. M. ads of 18–29 October contain no code ([to_check_by_hand.md](to_check_by_hand.md)). Without new material (the codebook, or more ads mixing code and clear text), the content words of the V family can be guessed but not proven.

- [ads.md](ads.md): the 56 ads, with links to their files.
- [readings.md](readings.md): the best current reading of each ad.
- [codes.md](codes.md): every code word, with its meaning where known and the confidence.
- [to_check_by_hand.md](to_check_by_hand.md): sources and checks that need a person (Gallica, codebooks, doubtful words on the scans).
- [codebooks_checked.md](codebooks_checked.md) (9 Dec 2026): Brunswik (1869) and Sittler tested against the V code (not the V book as far as tested), and what has been published on these ads (nothing decrypted, no codebook identified).
- [structure.md](structure.md) (9 Dec 2026; shifted words added in a second session: MARQUISAT, CONQUÉRIR, FOUILLEUSE (+5 on 19 July = V day 1), CRUEL?): which code words follow which, fixed phrases (*drivo drixo mijo*, *driso drilo* SAGE, *drito larso … ca·ro*), and the words written in clear.
- [tests_2026-12-10.md](tests_2026-12-10.md) (10 Dec 2026): seven independent tests, each claim checked by three skeptics. No new code-word meaning. Kept: *bign* (0912) = *bigu* = 12 Sept (a misprint); all 56 transcriptions match the print; Brunswik excluded under its own modifications; an alphabetical book excludes the SOIS / SUIS / VEUX guesses; neighbouring code words have close slots (a book ordered by phrase or theme); slots do not follow first-use order.
- [lm_hypotheses.md](lm_hypotheses.md) (9 Dec 2026): language-model decoding trained on the 2,877 decrypted Figaro ads. **Unverified hypotheses only** (controls on a known couple reach 26-30% accuracy): at word level *ezi* = matin?, *erzo* = a word before a date?, *larco* = soir?, *capro* = Figaro?, weaker *frapa* = amour?; at phrase level only *larco* and (weakly) *frapa* recur. The phrase-level variant and the joint decoding with the P series are a **negative result**: the controls recover 3 of 59 coded phrases, and the "stable" closing-word readings are the corpus's own formulas (*ton mari*). Scripts in [tools](tools).

## What is read

**Code words.** Each one is a stem, then one consonant, then a fixed ending: *lar·o* (larpo, larvo, larzo …), *dri·o*, *fra·a*, *mi·o*, *er·o*, *fle·o*, *gal·a*, *nu·a* and others. The consonant numbers the entry within the stem, 1-17, in the order b c d f g j k l m n p r s t v x z. A stem seems to behave like a word class: *fra* and *gal* words follow clear prepositions (nouns?), and *mi* words often stand just before a *fra* word (possessives?). Code words that occur together sit next to each other in the book, so the book is ordered by theme, not alphabetically. Some code words take a plural *-s* (fraxas, flegos, fleros). No published code with words of this shape was found; the codebook looks homemade.

**Dates (certain).** The words *ba·o, be·a, bi·u, bo·i* are dates. The day number is 18 + 17 × vowel (a 0, e 1, i 2, o 3) + consonant number (b 0 … z 16), counted from day 1 = Sunday 19 July 1896.

- From 11 August to 17 September the second word of nearly every ad is its own publication date (bako = 11 Aug, balo = 12 Aug …); two ads give the day before.
- After a Monday without an ad, the next ad also names the missed days (18 Aug: baso, bato = 17 and 18 Aug).
- Some dates point ahead, to meetings: 11 Sept names 21 and 24 Sept; 20 Sept reads *… bivu a apo* = "… 22 Sept à 11 [h]".
- From 22 September the first word is a date two or three days ahead (bobi = 25 Sept, boci = 26 Sept …).

**Weekdays and numbers (certain).** The first word is the weekday the ad was written: Abo Tuesday, Aco Wednesday, Ado Thursday, Afo Friday, Ago Saturday, Ajo Sunday, Ako Monday. Other *a·o* words are small numbers, probably hours (*de alo amo* = from 8 to 9).

**Words in a simple cipher.** Words the codebook lacks are written with each letter moved back six places (plain = cipher + 6): *yhliony* EN ROUTE, *zyl zlcmyol wbuox … xicanm* FER FRISEUR CHAUD … DOIGTS, *hycay* NEIGE, *muay* SAGE, *lyjim* REPOS, *vihbyom* BONHEU(R), *lhoay* ROUGE (misprint), *zuvly* FABRE.

**Clear words** are mixed in: *merci, avec, plaisir, confiance, jaloux, chéri, désires-tu, plutôt, vérité, après-midi, dépêche*. The person addressed is a man (*cher*, *chéri*).

## Related

The P series (24 June - 29 July 1896, signed *C.*) uses the same design: stem-and-consonant code words, the same date code (day 1 = Wednesday 10 June 1896) and shifted words (*sdagotk* = GROUCHY). Its stems are different, so it uses another codebook. The ad filed as 18960707-Jean belongs to the P series. Its analysis is in [P family](<../P family/README.md>) (10 Dec 2026: its opening words are weekdays, as in V).

On **31 July 1896**, four days before the first coded V ad, the Figaro printed a clear ad headed and signed *V* ("Merci exq. l. et souv. hier …", see [ads.md](ads.md)); it has no code words.

## What would unlock the rest

More text from the same couple: ads from 19 July - 3 August 1896 (day 1 of the date count is 19 July) or after 16 October 1896, or an ad that repeats a formula partly in clear. The code words that recur most are *galda milo larzo*, *drivo drixo mijo*, *mito frata*, *att … mivo* and *et flero nula*.
