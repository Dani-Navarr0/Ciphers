# V family — codebooks checked (9 December 2026)

The two PDFs in this folder were read and tested against the V code. Neither is the V codebook as far as the
tests below go.

## Brunswik, *Dictionnaire pour la correspondance télégraphique secrète* (2nd ed., Paris, Berger-Levrault, 1869)

[PDF](<Dictionnaire_pour_la_correspondance_télégraphique_[...]Brunswik_Benoît_bpt6k164245m_compressed.pdf>) (Gallica
bpt6k164245m). The compressed PDF has no text layer; its 167 page images were extracted and read.

**How it works.** Every word or phrase is a 4-digit group, 0000-9999:

- 0000-0099 letters and letter groups (0000 a, 0001 ai, ... 0051 dr, 0055 fr, ... 0099 z), for spelling;
- 0100-0199 conjugations: a verb's group is followed by a group for tense, person, active/passive and
  affirmative/negative (0100 present 1st person, 0103 past, 0106 future, ...);
- from 0200 an alphabetical dictionary (0200 *a, à* ... 1000 *baiser* ...), with numbers on page 109;
- secrecy comes from "modifications" agreed between the correspondents: transposing digits (A, B, C), adding or
  subtracting a constant (D, E) or both (F).

It has no method for turning numbers into syllables or pronounceable words.

**Test against V.** The V numbers run in blocks of 17: *a·o* = 1-17, *ba·o* = 18-34, *be·a* = 35-51, *bi·u* =
52-68, *bo·i* = 69-85. Continuing that order over the plain consonant-vowel syllables (a, ba ... bu, ca ... cu, da
... mi ... nu ...) gives each plain-syllable code word one number:

| Code word | Number | Brunswik group |
|---|---|---|
| *milo* | 739 | aristocrate |
| *mijo* | 737 | aride |
| *mito* | 745 | armée |
| *miso* | 744 | arme |
| *mivo* | 746 | armement |
| *mixo* | 747 | armer |
| *ceco*, *cego* | 121, 124 | passive future / conditional, 2nd person |

The *mi* words are among the most frequent V words (closing formulas such as *galda milo larzo*); these readings
are nonsense, so Brunswik read directly with this numbering is ruled out. Leaving out *bu* (every later number 17
lower) gives *mico* 716 *arbre* ... *mizo* 731 *argenter* (*milo* 722 *architecte*, *mijo* 720 *archiduc*),
also nonsense. The three *ce·o / co·a* words always follow another code word, the way Brunswik's conjugation groups
follow a verb. With *bu* they would be passive 2nd-person forms (0121, 0124), which do not fit; without *bu* they
would be 0104 (active past, 2nd person) and 0107 (active future, 2nd person), which could fit (*drico cego ako azo*
= "tu [drico]-ras lundi 17"?), but the *mi* words fail in both variants.

**Not tested:** Brunswik through one of its own modifications (a constant added to every group, or the digits
transposed). That needs the whole 10,000-entry list transcribed. Two observations make it unlikely:

- V writes in clear many common words that Brunswik has: *toujours, moi, tu, adore, attends, pense, nouvelles,
  retour, chéri, cher, encore, avec, mais, que, pour, tout*; and it hides *viens* with the +6 shift. A writer
  using a general dictionary would have encoded them.
- V code words that occur together have neighbouring numbers (*drivo drixo drizo*, *frasa frava fraxa frata*,
  *mijo milo*). In an alphabetical dictionary neighbours are alphabetical neighbours, which rarely occur together
  in a sentence; in a private book ordered by theme or by phrase they would.

### Brunswik re-tested (10 December 2026)

Script [tools/brunswik_test.py](tools/brunswik_test.py) (groups read by eye, with the PDF page index) and
[tools/brunswik_digitwise.py](tools/brunswik_digitwise.py). Details in [tests_2026-12-10.md](tests_2026-12-10.md).

- **Groups read:** *être* 3574, *retour* 7414, *amour* 0562, *ange* 0594, *mon* 5626, *moi* 5615, *ton* 8274,
  *toi* 8262, *toujours* 8296, *sage* 7564, *baiser* 0999, *vouloir* 8765, *soir* 7820, *matin* 5450, *cœur* 1841,
  *lettre* 5177, *réponse* 7317, *attendre* 0860, *un* 8479, *est* 3532, *soit* 7821. PDF page index p holds groups
  (p - 33) × 100 … +99 for 0200-8799.
- **The modifications, as the preface (PDF page index 11, printed p. vi) defines them:** A, B, C move digits; D raises
  or lowers one digit by 1-9; E changes two digits; F is a move plus D or E. The "+25" above is only E's worked
  example, not a rule that adds a constant to every group.
- **Results:** with an added constant and V's pages as blocks of 17, the proven anchors fail ((7414 - 3574) + 16 is
  14 more than a multiple of 17). Under every digit-wise D/E combined with any digit order (480,000 transforms), MON
  and TON never land 1 apart, so Brunswik is excluded if *miro* = MON and *miso* = TON; the ÊTRE/RETOUR test passes
  only at chance (0.052 against 1/17). Read with a constant, the neighbours of the anchors are nonsense (*drilo* =
  *étonnement* before ANGE and SAGE).
- **Correction to the paragraph above:** Brunswik does have single groups for some verb forms (*est* 3532, *soit*
  7821), so "one V word for a form of ÊTRE" does not by itself argue against Brunswik.

## Sittler, *Dictionnaire abréviatif chiffré*

[PDF](DictAbrevChiffre.pdf): Daniel Tant's one-page description for ARCSI, with one sample page. The dictionary
has 100 unnumbered pages of 99 alphabetical entries (numbered 00-99 on each page); the correspondents number the
pages as they like, and letters and syllables (*G (lettre)*, *Ga (syll.)*) are entries, so text can be coded
letter by letter or syllable by syllable. It is a numeric code; nothing in the description turns numbers into
syllables, and V's 17-entry stems do not fit 99-entry pages. Not the V book as far as this description shows;
the "Correspondance secrète" part of the book itself was not available.

## Published work (web search, 9 December 2026)

- **No published decryption** of the V, A or P ads was found (searches on the code words, Klaus Schmeh's blog,
  Elonka Dunin).
- **Didier Müller's database** (apprendre-en-ligne.net, queried for 1896): V 54 ads (4.8-14.10.1896), A 2 ads
  (15-16.10.1896), P 20 ads (24.6-29.7.1896; the 7.7.1896 scan, filed as 18960707-Jean, shows two P ads signed C.).
  None is decrypted, and no cipher system is assigned to them (the systems page lists Brunswik for 76 other ads).
- **Dunin, Müller and Schmeh, "French encrypted newspaper advertisements in the 19th century", HistoCrypt 2024,
  pp. 69-75** (https://apprendre-en-ligne.net/auteur/articles/HistoCrypt_2024.pdf; the University of Tartu record of
  NEALT Proceedings 53 is the same paper). Brunswik is the only codebook identified so far ("used 76 times"). The P ad
  of 27.6.1896 is shown as an unsolved example: "The message in Figure 3.3 appears to be mainly made of French words,
  which, however, don't form a meaningful sentence. Perhaps, they come from a codebook." The V series is not
  mentioned.
- **Sittler:** Tant (ARCSI) and the Crypto Museum page (https://cryptomuseum.com/crypto/codebook/sittler/index.htm)
  describe a 4-digit code (page + entry), editions 1868-1898, with three pages of instructions for "correspondance
  secrète"; no syllable or word method is described. The book itself could not be read (Gallica and Google Books
  blocked automated access).
- **No codebook built from 17 consonants or blocks of 17** was found. The nearest number-to-syllable system,
  Boucher de Boucherville's *Dictionnaire du langage des nombres* (Quebec, 1889), uses 9 consonants and 10 vowel
  forms per 2-digit group (https://www.jmcvey.net/cable/boucher_1889/index.htm); it does not match V.
- **Lead for the P series (not V):** several P words are ordinary words of the eight telegraph languages (*acaro*,
  *adito*, *corno* in Italian; *ibis*, *lemon*), so P may use a code made of real words, such as the official
  telegraph vocabulary of 1894; not tested.

## Conclusion

V's book is most likely a small private list of words or phrases, ordered by theme, numbered in blocks of 17 and
written with syllables (see [structure.md](structure.md)).
