# Le Figaro round 4 — findings so far (11 Dec 2026)

Pivot away from the V and P families to the other 680 unsolved ads. Saved because the session's credits are running low; nothing here is reported to Müller yet and no reading below is a verified solution.

## Status of the work

- A Claude Code workflow with 4 codebook-research agents and 15 cluster solvers was launched on the first computer. Only one solver (small-codes, Finding 2) had returned when this note was pushed. The workflow and its cache cannot be resumed from another computer: re-run the clusters listed under "Other leads" and the three books below.
- The work files were in that computer's temporary folder and are not in the repo (round-3 rule: no tools in the repo). They are easy to rebuild: a JSON of all unsolved ads parsed from the ad files, one context file per book listing every code group with its neighbouring clear words, and a lookup tool that turns a scan's OCR into page → column → bold headwords and decodes page.entry groups.
- Lookup tool check: on Landais 1860 (archive.org bub_gb_nST0CrtfIkEC) it decodes 5 of the 8 solved AIM groups correctly (vous, penser, plaire, toujours, chagrin). Column and entry detection on OCR is imperfect, so a candidate book should also be checked by eye on the page images.
- CCT: clone it and build the C engines (`python -m pip install ziglang`, `python scripts/native_tools.py build`).

## Finding 1: about 130 unsolved ads are dictionary codes (page + entry), in at least three books

| Book | Ads | Years | Format | Size inferred |
|---|---|---|---|---|
| A | 33: families 5225, 444, 77, 90, plus 18790807 and 18861007 | 1879 and 1886 | 5 digits = 3-digit page + 2-digit entry (1886 drops the leading 0: 1026 = 01026) | pages 10-708, entries 0-42 |
| B | 18: family 17 (Nov 1878 - Mar 1879, incl. untagged 18790221, 18790223, 18790227, 18790309, 18790517) and TANT (1880) | 1878-1880 | page.entry, several entries as 126.27.18 or 185.14..22 | pages 0-354, entries 1-39 |
| C | 49 untagged ads (and 18940719-M); see [Book C family](<Book C family/README.md>) | Nov 1892 - Jan 1894 | page,entry with a comma | pages 1-391, entries 1-56 (a few to 80) |

- **Book A is one book for four families.** 29 code groups recur across the families 5225, 444, 77 and 90, for example 01026 in all four and 13720, 02133 and 70119 in three. Frequent groups: 10:26 (10 times, "je 01026"), 137:20 ("mon 13720"), 701:19 ("la 70119").
- **Book B and Book C are different books.** They share 2 exact groups where chance predicts 1.5, and 36 pages where chance predicts 37.
- The 38 family (1881) uses 4-5 digit groups with entries up to 96, possibly another book.
- **Ruled out:** Landais, *Petit dictionnaire des dictionnaires* (1860), the book that solved the AIM ad. Positive control: 5 of the 8 AIM groups decode correctly with the tool. On Book C it hits a common ad word for 12% of groups, and on Book B for 7%, which is noise.
- **Candidates being tested when the session paused:**
  - Larousse, *Nouveau dictionnaire de la langue française*, 3rd ed. 1856 (Gallica bpt6k6112540k, 714 printed pages) for Book A. The dictionary itself ends near page 700 and a Latin-phrases section runs to page 708, so the page range fits. Page 137 is CRO-CRU and page 496 REN, two columns of about 25-30 bold headwords. **Excluded on 11 Dec 2026:** Book A has *cœur* at 137:20 and *vie* at 701:19 (see [Book A family](<Book A family/README.md>): alphabetical fit against Landais, 12 context readings, page fingerprints for finding the book).
  - Bescherelle, *Dictionnaire classique et élémentaire* (1844-45, Gallica bpt6k63573705, 353 printed pages) for Book B, whose highest page is 354. **Excluded on 13 Dec 2026** (see Finding 8).
- **How to test:** Gallica's page OCR is reachable at `https://gallica.bnf.fr/RequestDigitalElement?O=<ark>&E=ALTO&Deb=<view>`. Page images are at `https://gallica.bnf.fr/iiif/ark:/12148/<ark>/f<view>/full/1800,/0/native.jpg` and printed page numbers at `https://gallica.bnf.fr/services/Pagination?ark=<ark>`. The texteBrut and ContentSearch pages are blocked by Cloudflare. Archive.org OCR (`_djvu.xml`) works.
- Müller's systems page lists another dictionary code: N.-C. Louis, *Le dictionnaire français chiffré* (1871 or 1881, sources disagree), 5-digit groups, used by the LS ads of 1880. It is a candidate for Book A if a scan can be found.

## Finding 2: four small private codes characterised (small-codes solver; not yet adversarially verified)

- **J. N. 22, I N 22 and W 2 are one correspondence (1881-1898).** The numbers form a closed list: 13 25 50 75 100 90 40 10. W 2 uses the same list divided by 10, plus 11 (p = 0.024 by chance). The order is preferred but not fixed, like stock closing phrases. 90 behaves as a noun for the addressee and 100 as a verb ("à sa 90 qu'il 100"). The later ads fall only on 31 Dec - 1 Jan and 7-9 July (vœux, a name-day). No token meaning is proven.
- **516 (1888-89):** a fixed token frame ABC - variable - 600 - UL - MP, with MP always last (signature-like). Not a cipher.
- **Psée 2 (= Pensée 2, 1888-89):** clear French plus tokens. "XaY" uses only the digits 1-7 (p = 5e-4), so X and Y are weekdays. "tlb + day" points to the publication day in 6 of 8 ads if 1 = Sunday. The e-series (ec, eb, ey, en, ep) are actions. No meaning is proven.

## Other leads not yet worked

- 1893 MAY / M 4 / M 1 / R 1 ads (18930511-R … 18930515-R1) and 18881215, 18891002-BB: 4-digit groups, the Brunswik/Sittler format (Brunswik PDF in `V family/`; Müller's "Brunswik-300" = subtract 300).
  - **Brunswik excluded (11 Dec 2026).** The whole Brunswik PDF was OCR'd (Windows built-in OCR; 8,588 of 10,000 groups, checked against the groups read by eye earlier: clôture 1826, consignation 2126, lundi 5294, mitoyen 5594, est 3532, être 3574, retour 7414). Every transform word = Brunswik[(g − k) mod 10000] for k = 0…9999, also with the 4 digits reversed or the two halves swapped, was scored by word frequency in Müller's decrypted ads. **Positive control:** 18790806-67 (Brunswik-300 family 12/23/34…, 1879; ciphertext *8897 406 8890, 6137 1646. 9025 400 6846 8562*) comes out at k = 300 as *venir vendredi nouveau cachette vivre pour toi*, Müller's plaintext. The low groups 406 and 400 are "je" forms, not words. For the 68 groups of the five 1893 R/M ads, and for the 40 groups of 18881215 + 18891002-BB, no k gives French: the best scores are as low as random keys and read as word salad. These ads use another book, or a key that is not a constant.
  - They are linked: 7924 is in 18881215, 18930512-R and M 4; 7834 is in BB and MAY; 18881215 and BB both open with 2126.
- MIG / B. M. A. (144 ads): runs of 1, 5, 9 and 3, a signal code, not a cipher.
- B4 / M9 / SOL (70 ads): letter+digit tokens (g2, n8, M1) with religious vocabulary (Lux, Ancre, foi), probably a private table.
- 1896 J à j ads: page + column a-d + entry; the same writer wrote "Use donc dictionnaire" in clear (18960728-Jaj).
  - 11 Dec 2026: Müller's 36 decrypted J à j ads (Jul 1896 - Jun 1897) are all letter ciphers, so the dictionary ads (18960625, 18960723, 18960903) are probably the partner's replies. 18960625 writes the column as *gh, gb, dh, db* (left/right × top/bottom), so a-d are most likely the four quarters of a two-column page, with at most 15 entries each. Pages run to 532. Landais 1860 is excluded: 321d5, used in both later ads, falls on its K page (Kératotomie-Kyste), and no group lands on love-letter vocabulary.

## Finding 3: letter ciphers screened (12 Dec 2026)

Ads whose ciphertext is mostly letters with few real French words were picked out automatically (share of words of 4+ letters found in a lexicon of Müller's decrypted ads + Landais headwords), then tested with a French quadgram model built from the decrypted ads. Each test was first run on a control: a French text of the same length enciphered with the same system, which the test recovered exactly (real French scores about −3.7 per quadgram; random text −7 to −8).

- **Solved (probable): 18960523-EARI**, mixed-alphabet substitution, *Suis bien tris[te]. Touj[ours] à toi q. ma vie.* Now in [Solved/Le Figaro](<../Solved/Le Figaro/README.md>). 11 other keys score as well on its 24 letters; this one is chosen because its key is a keyword-type mixed alphabet (plain R S T U V = cipher g h j k l), checked as explained in the ad file.
- **Not French under these systems** (best score −4.5 or worse): TRE (18930913, 18930919), Mm (18930908, 18930918), 18940826, KET, KSV, 18821030, 18990701-P, 18811007, P5P5 (18761202), Valentin (18781010), CRAD (18960910).
  - Systems tried: Caesar, atbash and reversal (26 letters); Vigenère and Beaufort, periods 1-6, 25- and 26-letter alphabets, read forwards and backwards; every French word of 3-12 letters (28,786 keys) as a Vigenère or Beaufort key; one-to-one substitution with word breaks (annealing, 40 restarts); structured transpositions (rail fence, alternate ends and its inverse, every k-th letter, columnar up to width 7 with all column orders).
  - CRAD (167 letters in 12 numbered pieces) has IC 0.043 and no period up to 20, joined or restarting at each piece. Per-piece shifts from the numbers, progressive shifts and autokey (ciphertext or plaintext, Vigenère or Beaufort, primer from the number or 1-2 free letters) all stay at random level. The numbers probably point into a key text or table.
  - 18940826 (*E.e.t.ugeen2scen…*) and Mm 18930918 have French-like letter counts (IC 0.095 and 0.064), so they are probably transpositions of a kind not covered above. The Mm and TRE ads fall in the weeks of the decrypted *Mme Paris* ads (28 Aug - 13 Sep 1893) and may answer them.
  - 18990701-P: the scan shows word breaks the transcription lacks (*Ywnsvii yjxii vwjxyiif Gwzcxjwnyzyatnwyjr*). Caesar −5 gives fragments (*brux… tu t voir*) but no reading.

## Finding 4: writers' documented systems applied to their unsolved ads (13 Dec 2026)

Didier Müller's [systems page](https://apprendre-en-ligne.net/crypto/Figaro/codes.php) gives, for each cipher system, its table and the tags of the writers who used it. Each such table was applied to the unsolved ads with the same tag, and the words that came out were checked against a lexicon (Müller's decrypted ads + Landais headwords).

- **Solved (probable): 18900709-Po** with Müller's system *Po* (digits 0-8 = S U O I E A P T R, a = P, d = V, n = F): *Tu rev[iens] (?) p[eu]t[-être] prem[ier] ao[ût] (?). Préfère te voir [à] Paris. B.* Digit 9 (= M) and cipher v are not in the table and are read from context.
- **Solved (probable): 18920908-43**, one enciphered word: *Fgtnkpi* = DERLING under the Caesar −2 that Müller lists for tag 43. The meaning (name? *darling*?) is unclear.
  - Both are now in [Solved/Le Figaro](<../Solved/Le Figaro/README.md>).
- **18860127-U**: U's table (*unique*, confirmed on U's decrypted ads of 1884) gives *… est ma … ma … que j'adore* but not the rest (*mod* → HLK), so the key changed by 1886. Not solved.
  - Correction (22 Dec 2026): *unique* (Müller's system 2140) is the key of the [1881-1887 one writer](<../Solved/Le Figaro/1881-1887 one writer/README.md>) family, and it reads that writer's ads of January 1886 (18860124-T, 18860128-I), so the key had not changed. Every group decodes: *MO VR CI BL EST MA SX MA HLK Q.QW QUE JADORE* (*s.sw* is one group on the scan; *w* is not a symbol of the key, perhaps a turned *m*). What is missing is the expansion of the abbreviations. *Mo[n] vr[ai] ci[el] bl[eu] est ma …* is possible (the writer was then in Nice) but not checked. Not solved.
- **TRE (18930913, 18930919)**: TR's ads of Sept-Dec 1893 use several Caesar shifts (1-4), changing after a null *a* that is enciphered with the text (TR 16.9.1893: *lclqwtpg oqpc wpzbhfb* = *jajourne mona voyagea*, shifts 2 then 1). A search over all splits of the words into up to 4 sections, each with its own shift (1-25) and optional mirror writing, decodes the TR control exactly (score −4.6 to −5.3) but leaves TRE at −6.6 to −6.8 (random level). TRE does not use TR's system.
- Also negative with a control: shift sequences of length 1-4 from 0-4 (TR *TRm* type), letter by letter, restarting at each word, or one per word, for TRE, Mm, KET, KSV, EC, EVA, Marion, JS, 18940826, 18990701-P and the *13* words.

**The 13 ads (1894-1900).** Müller's decrypted *13 B* ads of Sept 1896 mix plain abbreviations with words in Caesar −1 (18960903: *oqctdms qdetrdq* = *prudent refuser*). The later 13 ads keep a few enciphered words (*qdjcqdoaft, oattt, msnh, fjfrw, frfjot, jyfrfjfto assotjdqr, qdrqdt, aftjqdr*); 26.12.1899 says *Chif. indiq.* (cipher indicated). These words are not Caesar (any shift, either direction, mirrored), not periodic shifts of period 1-3, not a single substitution (best −4.55), and no dictionary word is the Vigenère/Beaufort key. *oattt* (three t's) suggests they are not plain words; perhaps abbreviations run together, or digits.

**Other one-word ciphers tried (no reading):** Chav (May-June 1893; digits 1-4 and × inside words; under shift +2 the frequent c g m s become e i o u, but no consistent reading), AVZ (1896, digits 4 5 6 8; the long word *84gkfnn4r* fits only *portillon* or *personne(l/s)*, with no consistent key), Marion *Korqtivg*, EVA, EC, F21 *kiliqbgoiq*, FILS *Mbgcsf* (neither of FILS's documented systems, no-W atbash and mirror writing, gives a word).

**Second pass, every unsolved word against every table (13 Dec 2026).** Each word of 5+ symbols that is not French was decoded with all 97 one-row tables of Müller's systems page, every Caesar shift (26 and 25 letters) and atbash, forwards and backwards, and kept when the result is a word of the decrypted ads. Besides the already documented +6 words of the V family, this found:

- **Solved (probable): 18811007** (listed as negative in Finding 3): ARISTE's reciprocal pairs (A-D B-C E-L I-J O-Q U-V Y-Z) with each word written backwards: *Jeannette. — Rien depuis 17. Malade ? T'aime toujours. Où écrire ? T. p. m.* Finding 3's tests did not combine substitution with backwards reading.
- **Solved (probable): 18891023-PO** with Müller's POYA table: *Po. R[eçu] (?) tes let[tres]. Merci. Recevr[as] let[tre] sam[edi] post[e] rest[ante]. B.*
  - Both are now in [Solved/Le Figaro](<../Solved/Le Figaro/README.md>).
- **Solved (probable): 18760902-Jean**, the ad DIX answers on 7.9.1876. It uses DIX's key, except that cipher v stands for both S and D (DIX's reply complains *remplace 1er 5 1er v par autres parce que répètes*), s = G, 5 = Z, and the word breaks are misplaced: *Vous ai écrit [m]ercredi. Soldat a-t-il écri[t] ? Soignez-v[ous].* DIX answers *Pas vous inquiéter. Soldat écrivant paraît rien savoir.* Moved to to be reported.
- 18780419-5 *iqvrs* = JOURS under the ARISTE pairs is a lone match; the rest of the ad is plain abbreviations, so it says nothing.
- Whole-ad check (same tables, forwards or mirrored; at least 2 and 40% of an ad's unknown words of 3+ symbols must become words of the decrypted ads): nothing beyond the above. The only hits are two short-word coincidences (e.g. 18970502-13 *asp sis*, 18931116 *psq tjs*) and the partial U ad.

**Third pass (13 Dec 2026), all negative:**

- *Near-key check.* Every unsolved ad was decoded with every Müller table (forwards and mirrored) and the whole decoding scored with quadgrams, so that a table that is only partly right (as for Jean/DIX) still shows. Control: 18760902-Jean under the DIX table scores −4.18. No other ad comes within 0.6 (next best −4.80, noise).
- *Re-segmentation.* Each ad's letters were joined and re-split into frequent words of the decrypted ads (dynamic programming), forwards and reversed, as for the 1876 M and R ads. Control: an M ad of 17.8.1876 re-splits into *ai un peu gagné hier reçu deux lettres reviendrai Paris*. No unsolved ad is a re-split text.
- *P/R digit ads of autumn 1876* (18761014-R, 18761015-P = same text, 18761104-P, 18761202-P5P5): 176 symbols, 25 different. Not a simple substitution, as written or with each word mirrored (best −5.2; the solver succeeds on texts of this length). R's decrypted ads of the same months are re-split plain text, so these use another system. Also negative in English (writer R mixes in English phrases), with a rough English quadgram model built from the English comments of Python's standard library: control text recovered nearly right, P/R text best −5.7, random level.
- *Tag 4, 18870726-4*: its decrypted siblings use Müller's *unique* table (18870108-4, French) and table *1* (18870328-4, English). Neither reads this ad; it is too short for the solver.
- *SALAM 18780611*: clear abbreviations plus mirror writing (*Xuey* = YEUX), but *mei*, *reibe* do not resolve; not provable.
- *Mm 18930918* (29 letters: a3 d1 e2 i3 j2 m4 o2 p2 r4 t3 u1 v2; no s, n, l, c) looks like a transposed short French message (e.g. *j'irai mardi* fits), but no transposition order was found.
- *Ad 19, 18981031*: *tadpvavp* matches no French word pattern, so it is not a word-for-word substitution; no decrypted 19 ads to compare against.

## Finding 5: vowel-pair symbols, repo keys, the 2 S ads (13 Dec 2026)

- **Solved (probable): 18760706-2S.** The ad is in clear except *Le e4slno2sns2 pas après 3*. The word is written like the later 2 S key (key text under the alphabet, repeated letters numbered), but with another key text: the verse *L'absence est le plus grand des maux* has no O. The 8 tokens have the pattern ABCDEBDF, and VENDREDI is the only day or month name with it (7.7.1876, the day after the ad, was a Friday). It is also by far the most frequent of the 23 lexicon words with that pattern. Reported, now in [Solved/Le Figaro](<../Solved/Le Figaro/README.md>). The key text is still unknown: it has its first N at position 4, its first S at 5, its 2nd S at 9, its first L at 14, its 2nd O at 18 and its 4th E at 22 (26 letters) or 21 (no W), counting from 1.
- **18760905-2S** (*llzizirs*, *Vezslel21*, *i21214vl354*): the six values above and the verse keys of the 2 S and 24 J ads (both alphabets, with *L'absence* and *La cigale*) give nothing. *llzizirs* has no lexicon word with its pattern, so it is not the same system, or the doubled *ll* is a misprint.
- **Symbols for vowel pairs (the second L. C. 15 key).** Earlier substitution tests gave each symbol one letter. A new solver also lets digits stand for OU EU AI ON IN EN OI AU AN.
  - Control 1: the six ads in Anxo's second L. C. 15 key, joined. The true key scores −5.93 per symbol, while wrong keys reach −5.04. Short texts with words run together and cut short cannot be solved with quadgrams, so a negative result on such ads means nothing.
  - Control 2: a decrypted 1876 ad (18760802, 176 letters) enciphered with vowels as digits (some vowel pairs as one digit) and consonants as letters. It is recovered almost exactly, with spaces (−4.66) and without (−3.99).
  - **P/R digit ads of autumn 1876** (18761014-R, 18761104-P, 18761202-P5P5): digits are 107 of 265 symbols, about the share of vowels in French. With digits limited to vowels or vowel pairs and letters to consonants, the best keys score −5.70 with spaces and −4.54 without, against −4.66 and −3.99 for the control, and read as word salad. Negative.
- **Keys of the repo's solved ads applied to every unsolved ad.** The earlier near-key sweep used only the tables on Müller's systems page. The 54 distinct key tables in this repo's solved ads were applied to all unsolved ads, forwards and mirrored, with the same word test. Only 3-letter coincidences came out (e.g. *psq tjs* = *pro ris*). Negative.
- **Book B and Bescherelle 1844-45: not tested here** (tested later from a PDF the user downloaded, see Finding 8). Gallica (bpt6k63573705) blocks this computer with Cloudflare, and archive.org has no copy of the *Dictionnaire classique et élémentaire* (only the *Nouveau dictionnaire classique* of 1864, already excluded). Note also that Book B uses ranges (*185.14..22*, *310.24..32*, *332.5..15*). They look more like page.line passages of a book than dictionary entries.
- AVRIL (17 ads): word initials, as the AVRIL family README says. Not decidable.

## Finding 6: plain-text ads and a stale entry (13 Dec 2026)

- **18830702 is already decrypted by Müller** (credit dm): *Cessez toutes poursuites contre Madame Ruils et faites tous vos efforts pour le très agréable chef suprême* (vowels dropped; "à une lettre près, la même annonce que le 1.7.1883"). It was not solved here and is not reported as ours. On 13 Dec 2026 it was moved to [Solved/Le Figaro/1883 decrypted by Müller](<../Solved/Le Figaro/1883 decrypted by Müller/README.md>) and listed under *Solved by others*. It is the only unsolved reference found in Müller's decrypted list (checked against decrypted.json of 11-13 Dec 2026).
- **Solved (probable), no cipher (flagged):** 18840529 (Italian abbreviations: *Fino adesso niente ricevuto … Parto domani. Abbracci di cuore*; *af. ciam* not read) and 18950110-Loute (baby talk: *Adorée, à bientôt. Le petit Nic (?). 18. Mille caresses*). Reported, now in [Solved/Le Figaro](<../Solved/Le Figaro/README.md>), following the precedent of 18980929-F.
- **18920808-AC** (*Oublp, étéabs, envsouv, attrépprom15, revavbon*) is also plain text run together, but too ambiguous to report: *été abs[ent]* and *att[ends] rép[onse] prom[ise] 15* are likely; *Oubl p*, *env souv* (envoie souvenirs? envie souvent?) and *rev av bon* (reviens avec bonheur? revoir avant bon…?) have several readings.
- **18921103-Marion / 18921216-Violette** (*Korqtivg quiwort Pôle Nord nkdiq*; *Tivg ce soir qwort au POLE NORD*) are one correspondence (shared *tivg* and *-wort*). The Pôle Nord was an ice rink in Paris that opened in 1892. With the *i* dropped, *Korqtvg* under Caesar −2 gives IMPORTE, but no other word reads with any shift, with *i* dropped or given any letter. This is a coincidence (about 3,600 tries).
- **2 S key text:** 57 well-known French verses and proverbs (La Fontaine, Ronsard, Lamartine, Hugo, Corneille, songs) do not fit the constraints of Finding 5.

## Finding 7: anchored readings and Book C sources (13 Dec 2026), all negative

- **Stale entries:** every unsolved ad was matched against Müller's decrypted ads by date and tag. Apart from 18830702 (Finding 6), the matches are different ads of the same day (18790413a/b/c, 18890623a/b-MIG, 18860403-22 vs 18860403-JN22, etc.).
- **R74, 18960305:** Müller decrypted 38 R74 ads of 1896, all abbreviations. The unsolved one reads *Charm[ante] M. Ne pense qu'à v[ou]s. Vendr[edi] 3 h[eures] Vict[…]* and then a run of initials (*m. b. m. t. q. i e. s. d. à. p. a. vs.*). Müller leaves such runs unread in the sibling ads (*m b b t*), so this one cannot be decided either.
- **Nic / MM, May 1893 (6 ads):** plain abbreviations, except the numbers *1.576*, *1.883*, *46334*, apparently meeting places in the writers' private code (*a tu comp. chif. Y.*). Müller's readings of 18930512-Nic and 18930513-MM do not contain these numbers. Not readable without the code.
- **GA, 1888-89 (5 ads):** private abbreviations (*rl2/rl3/rl4*, *tatts*, *vb mb*, *mmbb*), probably *reçu lettre n°*, *t'attends*, *vous baise / mille baisers*. No decrypted GA ad confirms them, so nothing is reported. The 1880 G. A. ad (Roman and Arabic numerals, about 25 symbols) is too short to solve.
- **Book C sources:**
  - archive.org has no monolingual French dictionary of 1850-1893 with 380-480 scans, apart from specialised ones (topography, argot, synonyms …).
  - Landais' other editions there are 618-1,414 scans.
  - New hypothesis: the French→foreign half of a **bilingual pocket dictionary**. Its density (two columns, about 50-60 headwords a page) fits Book C's entries up to 56. Tested: the *Nouveau dictionnaire de poche français-anglais* (Leipzig, Holtze, 1884, nouveaudictionn68unkngoog). Its French half runs from scan 17 to 329, about 312 pages, against 391 for Book C. Excluded. Other French-English or French-German pocket dictionaries (Bellows, Nugent, Mola 1874 …) are untested.
- **Gallica** (needed for Bescherelle 1844 / Book B and for many French dictionaries) blocks this computer with Cloudflare. A browser or another network may get through.

## Finding 8: Book B is not Bescherelle 1844-45 (13 Dec 2026)

Bescherelle, *Dictionnaire classique et élémentaire* (Gallica bpt6k63573705, PDF of 382 pages downloaded by the user; printed page = PDF page − 16). Each page was cut into its two columns at the column rule, and both columns were read with the Windows OCR. Every Book B group was then decoded three ways: n-th headword of the page, n-th headword of the left or right column, and n-th text line.

- The word list ends on printed page 332 (*Zone*, *Zoo*). Pages 333-354 are an appendix of irregular-verb conjugations. Book B uses pages 332-354 often (346.16, 346.23.24, 345.22..25, 354.6, 332.5..15), so its book has words on those pages.
- The most frequent groups do not give words that fit their context. 185.14 (5 uses, always at the end of an ad) gives *Ineffaçable / Inepte / Indivisible* (by eye on the scan, left column 14th headword). 242.25 (5 uses, also at the end) gives *Picorer / Piège / Pigne*. 24.7 (3 uses) gives *Analogiquement / Anciennement*.
- The other groups read as noise under all three counts: *Agenouilloir, Tirailler, Total, Volte, Enclos, Hermine …*

Excluded.

## Finding 9: Book C is not one of two French-German pocket dictionaries (13 Dec 2026)

Book C needs about 391 pages of French: 202 of its 586 groups are on pages above 255, and 98 above 315.

- *Nouveau dictionnaire de poche français-allemand et allemand-français*, 7th edition (Second Empire; Google Books PDF of 548 pages downloaded by the user, read from its OCR text layer). The French half is printed pages 1-255 (*Zèle*, *Zone* on p. 255), with *aimer* on p. 9 and *attendre* on p. 24. Too short. Excluded.
- A. Molé, *Nouveau dictionnaire de poche français-allemand et allemand-français à l'usage des écoles* (Brunswick, Westermann, 1874; archive.org nouveaudictionna00mola). The French half is about 315 pages (scans 17-331), with *aimer* on p. 10 and *attendre* on p. 26. Too short. Excluded.
- Both put *aimer* and *attendre* close to Book C's 10,51 and 28,11, so the bilingual pocket-dictionary hypothesis (Finding 7) still holds. What is needed is a French half of about 391 pages: a larger or later edition, or another pair of languages.

## Finding 10: four more Book C candidates excluded (13 Dec 2026)

Chosen by the user from archive.org. Screened with the archive.org OCR (_djvu.xml) and page-number files: where *aimer*, *attendre*, *partout / pensée* and the last Z words fall. Book C needs *aimer* ≈ p. 10, *attendre* ≈ p. 28, *partout / pensée* ≈ p. 270, and French up to ≈ p. 391.

| Item | Book | aimer | attendre | partout / pensée | French part ends | Verdict |
|---|---|---|---|---|---|---|
| nouveaudictionn00molgoog | Molé, *Nouveau dictionnaire de poche français-allemand* (Westermann, 1894) | 11 | 27 | 219 / 222 | ≈ 316 | excluded |
| schulundreisetas00cava | *Nouveau dictionnaire de poche français-allemand* (Leipzig, Holtze, 1868) | 10 | - | pensée 236, rendez-vous 277 | ≈ 338 | excluded |
| dictionnaireinte00hami | Hamilton & Legros, *Dictionnaire international français-anglais* (Paris, Fouraut, 1883) | 37 | 68 | - | p. 408 is still in E | excluded (far too large) |
| cihm_29352 | Larousse, *Dictionnaire complet illustré* (Montréal, Beauchemin, 1890) | ≈ 31 | - | - | beyond 630 | excluded (far too large) |

nouveaudictionn68unkngoog (Holtze 1884, French-English) was already excluded in Finding 7. Note: the three French-German pocket dictionaries (1868, 1874, 1894) all put *aimer* at p. 10-11 and *attendre* at p. 26-27, like Book C. But their French halves (255-338 pages) are too short, and their *p* words come too early (*pensée* p. 222-236 against Book C's ≈ 271).

## Finding 11: Zay 1869 is the closest Book C candidate so far, but not the same pagination (13 Dec 2026)

Zay, *Nouveau dictionnaire français-allemand et allemand-français* (Paris, André-Guédon, 1869; archive.org nouveaudictionna00zayx, 828 scans; PDF downloaded by the user). Printed pages were read from the running heads (scan − 34, drifting to − 36; archive.org's own page labels are 2-4 pages off).

| Word | Zay 1869 | Book C |
|---|---|---|
| aimer | p. 13 | 10,51 |
| attendre | p. 33 | 28,11 |
| partout / pensée | 276 / 281 | 271,16 falls between them (weak) |
| rendez-vous | 325 | 316,32 (probable) |
| end of the French part | 387 | 391 |
| headwords per page | median 57 | entries up to 56 |

- The density and the length fit Book C (much better than the Molé and Holtze pocket dictionaries). The page breaks do not: Zay p. 10 is *Affaire - Affligé* and p. 28 is *Argumentateur - Arquebuser*, so 10,51 and 28,11 cannot be *aimer* and *attendre*. The offset changes along the book (about −3 near A, −5 to −10 in P-R, +4 at the end).
- **Lead:** another edition of Zay (1870s-1890s, possibly reset with about 3 fewer pages of front matter or A words and a few more pages in S-Z) could be Book C. Test it with the same screening: *aimer* on p. 10, *attendre* on p. 28, French part ending near p. 391.
- **Also excluded:** Sachs, *Encyklopädisches französisch-deutsches Wörterbuch* (Toussaint-Langenscheidt), vol. 1, 1883 (archive.org 11645933bsb; PDF downloaded by the user). The dictionary starts at scan 55. *aimer* is about p. 18 (scan 72), *attendre* about p. 53, *pensée* about p. 525, and the French part runs to about scan 784 (*VOU-YUL*), about 730 pages. Far too large, like Hamilton and Larousse.
- **Also excluded:** Thibaut, *Dictionnaire français-allemand et allemand-français* (Brunswick, Westermann, 1893; archive.org b24877670; PDF downloaded by the user). Page 1 is scan 13. *aimer* is about p. 12, *attendre* p. 32-33, *pensée* about p. 363, and the French part ends about p. 530 (*zone - zythum*, scan 542). About a third too long for Book C.

## Finding 12: unsolved list matched to Müller's database; NE solved with CRAD's key (21 Dec 2026)

- **Unsolved list matched to Müller's database.** On 21/12/2026 his database had 4054 ads, 3259 decrypted, so 795 not decrypted (the query *Non décryptées* returned 795). This repo's 747 unsolved files included 6 that are no longer on that list, because his database now gives a reading: 18781010-Valentin (dm, partial and uncertain), 18850716-KSV (jgs), 18860411-52 and 18860423-52 (dm, abbreviations, no cipher), 18870519-AVRIL (dm, word initials, uncertain), 18960910-CRAD (mh). They were moved to [1878-1896 decrypted by others](<../Solved/Le Figaro/1878-1896 decrypted by others/README.md>), not reported. The other 54 of Müller's 795 are already in this repo's Solved folders, as solutions of this repo that he has not yet listed.
- **Why Finding 3 missed KSV and CRAD.** KSV is a swap of adjacent letter pairs followed by Caesar shifts of −1 and −2 alternating every ten letters: transposition combined with substitution was not tested. CRAD is a repeating key of **37** small shifts, beyond the periods (up to 20) that were tested. The key was worked out here from mh's reading and fits all 167 letters.
- **Solved: 18940706-NE and 18950803-NE** with CRAD's 37-shift key (*Un homme en chapeau de paille a couru derrière votre voiture*; *Les deux hommes étaient là quand êtes partie*). Every letter decrypts. The transcription *Imp* in 18940706-NE is *lmp* on the scan. Moved to [Solved, NE family](<../Solved/Le Figaro/1894-1895 NE family/README.md>). The NE ads of 1894-95 and CRAD of 1896 are probably one correspondence.
- **Negative, with controls:**
  - *KSV-type sweep.* Run on the 100 unsolved ads that have at least 12 letters of non-French words. Transforms tried: none, reversal, pair swap, reversal + pair swap, each with an optional single null dropped. These were followed by two alternating shifts (any of 26 × 26) in blocks of 1-12 letters, applied in either direction. Each ad was also scored on three shuffles of its own letters. Controls: KSV and the first 40 letters of CRAD are recovered exactly, each scoring 1.8 above its shuffle level. Apart from NE (found through the CRAD key), no ad scores more than 0.45 above its shuffles, and the readings are word salad.
  - *CRAD key on every ad*, on the raw letter stream (no word filter, which had broken the alignment on NE's *udc*), every offset and both directions, best window of 15-33 letters: only the two NE ads come out (−3.5 and −4.2; next best −4.74, noise).
  - No other unsolved ad is written in dotted three-letter groups like NE.
- **Book leads:** archive.org has only the 1869 Zay (already compared in Finding 11) and no copy of N.-C. Louis, *Le dictionnaire français chiffré*. Both need Gallica or Google Books.

## Finding 13: writer 7's table (Müller system 2309) and a cell-exact re-sweep of the systems page (21 Dec 2026)

- **Solved: 18800807-7 and 18810924-7** (moved to [Solved, simple keys](<../Solved/Le Figaro/1876-1900 simple keys/README.md>)). 18800807-7 is all numbers with dashes between words. A word-pattern search over the vocabulary of Müller's decrypted ads (beam search; the same numbers end three words) gave *merci letr soufr ado bon sant toi* + *VR*. The key it implies has a structure: A-M = 8, 10 ... 32 and N-V = 31, 29 ... 15. It is exactly Müller's system 2309 *7* (writers 15 and 7), whose plain cell for 15 is blank; the structure gives 15 = V. In 18810924-7 only one word is enciphered: *m 29.23.19.16* = MORTE.
- **Why the earlier systems sweeps missed it:** system 2309 has a blank cell, so a parse that drops empty cells shifts every later letter by one. The systems page was re-parsed here cell by cell (132 systems, 118 with tables; tag lists taken from the cells after each table, whose first number is the count of ads). All 118 tables were applied to all unsolved ads, forwards and mirrored, with numbers matched as whole tokens. Nothing else new: the hits are tables that change only a few letters, or ads that are mostly clear text (18890129-MIG).
- **18810820-7** (same writer) is not decidable: *m29r* = MOR, *32* = M; *2.9ve23* gives OVER if the dot is a misprint (writer 7 also wrote in English), but the rest is abbreviations.
- **13 family (38 ads, 1894-1900):** the enciphered words (*qdjcqdoaft, oattt, fjfrw, jyfrfjfto, assotjdqr, frfjot, qdrqdt, aftjqdr*) use 15 different letters, too many for digits written as letters, and *oattt* has a triple letter, so they are not plain French words under a substitution. 19000609-13 reads *J'éc ts les mar Le Journal avz p compr qdrqdt*: the writers also corresponded in *Le Journal*, so some of these words may be names or texts printed there. Not pursued further.
  - The Finding 12 sweeps had skipped this family (their filter dropped ads with numbers of two or more digits, such as the tag *13*). Rerun on the 13 family's enciphered words (KSV-type pair swap / reversal / one null + alternating shifts in blocks of 1-12, and CRAD's 37-shift key at every offset), word by word and all joined (52 letters): every result is at the level of the same letters shuffled (margins −0.35 to +0.26). Negative.

## Finding 14: reconstructing Book C from Zay 1869 by re-paginating it, negative (21 Dec 2026)

Idea (user): another edition of Zay keeps the headwords in the same order and only moves the page breaks, so Zay 1869 could be re-paginated to reconstruct Book C.

- **Zay headword list:** 19,617 French headwords extracted from the archive.org OCR (nouveaudictionna00zayx_djvu.xml), using the left margin compared with neighbouring lines (the pages are skewed) and the column gap found from the line positions. That is about 48-51 a page, a little below the median of 57 counted by eye, because of OCR misses. Printed pages come from the running heads. AIMER p. 13.75, ATTENDRE 33.55, HEURE 212.3, LIBRE 237.9, MESSAGE 251.7, PARTOUT 276.7, PENSEE 281.8, RENDEZ-VOUS 325.7, SILENCE 345.9, SOUFFRANCE 351.5, UN 376.3, ZONE 388.0 (page + fraction of the page).
- **No straight re-pagination fits.** The line through *aimer* (10,51) and *attendre* (28,11) has slope 1.144: Zay needs 19.8 pages where Book C needs 17.3. Carried forward, it would put Book C p. 340 beyond Zay's last page, yet Book C goes to p. 391. A same-text edition with different front matter or a uniform change of density is excluded. If the weaker readings of the Book C README were right, Zay − Book C would rise from +3 (aimer) to about +18 (heure) and fall back to +1 (un). That would need an edition that differs section by section. These readings were chosen near the Landais line, so the smooth shape is not evidence.
- **Fitting the page mapping from context alone fails a holdout test.** Each group's candidates (Zay headwords near the mapped position) were scored by how well they fit the clear words next to the group. Inflected forms were matched to headwords by stem, using word and word-pair counts from Müller's 3,259 decrypted ads, with *j/v/m/t/q* etc. expanded. *aimer* and *attendre* were held out. (1) A free, slowly drifting offset curve (Viterbi) grabs frequent words (*ma*, *rien*, *tout*, *non*) and puts 10,51 in AGACER-AGGRAVER. (2) Straight lines Zay = a + b × Book C: the best score is 3.5 SD above the mean, but the near-best lines spread from a = 5 to 10.5 and put *aimer* on Zay p. 15-20 instead of 13.75. (3) A smooth 6-knot curve with 12 restarts: nearly equal scores (645.9, 644.9, 643.7) for completely different curves, knots from −13 to +22.5 pages, and offsets of +1.5 to +10.5 predicted at *aimer* (true +2.9). The clear words around the groups are too few and too common to pin down the mapping, so Book C cannot be reconstructed from context; it needs the actual edition, or more certain anchors spread through the book.
- **Later Zay printings exist:** booksellers list André-Guédon printings of 1872 and 1887 (the 1887 listing names P.-Arsène Mouqueron); the Library of Congress has the 1869 edition (loc.gov/item/37011294). Their pagination was not checked. The 1887 printing is the one to look for (Google Books, HathiTrust, Gallica): the test is *aimer* on p. 10 (entry 51), *attendre* on p. 28 (entry 11), *rendez-vous* near 316.

## Finding 15: an undocumented all-digit family of 1887-1888, characterised; three systems excluded (21 Dec 2026)

- **The ads (11, untagged):** 18870814, 18870821, 18870904, 18870912, 18870920 (Aug-Sep 1887) and 18880809, 18880817, 18880824, 18880901, 18880914, 18880921 (Aug-Sep 1888). They are digits only, with spaces (word breaks?) and a few stray letters (*g* at the end of three tokens, possibly misprints for 9). Shared tokens: *61* (11 times), *68201* (7, twice in a row at the end of 18880901), *62761* (5, mostly the last word), *08* (4), *632267*, *6992828*, *6402*, *8620*, *28368*, *16*, *261* (2 each). Most tokens start with 6. Digit counts (**corrected 22 Dec 2026**): 6 106, 2 95, 1 62, 0 38, 3 35, 8 34, 7 33, 9 21, 4 8, 5 6, in all 438 digits in 96 tokens, 64 distinct, reading the printed *!* as 1 and the final *g* as 9 (see Finding 16). The counts first given here (2 148, 6 125, 1 109 ..., adding up to 719) were wrong. No earlier note in the repo mentions this family.
- **Not a straddling checkerboard:** no set of 1-3 prefix digits splits every token (the best, {4}, leaves *77014*).
- **Not one digit per letter with several letters per digit (keypad-like), word lengths kept:** annealing over letter → digit maps, scored by the tokens that become words of Müller's decrypted ads. Control: a 55-word French text encoded with a random map is recovered (only words that the map makes identical, like *moi/toi*, are confused). On the family the best maps read as nonsense (*TACHE*, *POSTE*, most long tokens unmatched). Their score (245, against 177 for random digit strings) comes from the repeated tokens.
- **Not alphabet positions run together** (like the Gand family), any offset −1 … 39, 25 or 26 letters, either direction: at most 7 of the 60 distinct tokens split into a word, all trivial (*TJ*, *TT*, *DE*).
- **Müller's decrypted ads of the same weeks** do not help. The 9xx ads of July-October 1888 (911-930, 93, 97) are Caesar letter ciphers (system 1011 *AL*), and the 1887 ads are tags 01, 10 and Marie.
- **Still open** (the variable-length code was excluded on 22 Dec 2026, see Finding 16; a codebook remains): a variable-length code whose parse is ambiguous (as in the Souci family, frequent letters one digit, the others two digits but not on a regular prefix), or a codebook. *62761* as a closing word and *68201 68201* as a doubled ending are the best footholds.

## Finding 16: the 1887-1888 all-digit family is not a letter code with 1-2 digit numbers (22 Dec 2026)

- **Scans re-read:** *6222!2*, *2!65* and *23!68* have a damaged or misprinted 1 (622212, 2165, 23168). The final *g* in three tokens is a 9 from another font. In 18870904 the start reads *61 201*.
- **Method:** each letter gets any number of one or two digits, with no prefix rule, and the score of a token is the sum over all ways of splitting it. Words are scored with a model built from Müller's decrypted ads plus a French word list. Keys are searched by annealing. Spaces are taken as word breaks.
- **Controls:** four held-out texts of the same size (89 words, 362-488 digits; 10 or 5 one-digit letters) were all recovered almost letter for letter by both runs made on each, at −6.7 to −8.1 per word. The family stays at −10.4 per word, with word salad that changes from run to run. **Excluded**, with one number per letter.
- **Also excluded:** several numbers per letter, and numbers for letter pairs (*ou, on, en, qu* ...). One control of each kind was recovered (the letter-pair one with a few errors). The family gives −950 to −1016 in 8 runs, all different and unreadable.
- **Weaker tests, also negative:** mirror writing, English, German, Spanish, Italian, Portuguese, each with one run and a model made only from a word list. That model still recovers two of the French controls. No control was made in the other languages.
- **What is left:** a codebook, a cipher whose spaces are not word breaks, or a system that is not letter by letter.

## Finding 17: a solver for short ads with run-together words; 7 ads solved (22 Dec 2026)

- **Why these were missed:** earlier sweeps scored letter groups (quadgrams), which fails on 25-35 letters, and used known tables. The new solver scores an ad by the sum over all ways of cutting it into words, so words run together and abbreviations are allowed. Two controls (61 letters with word breaks, 77 without) are recovered.
- **Solved, moved to [to be reported](<../Solved/Le Figaro/to be reported/README.md>):**
  - 18821010-LINETTE: *Rien dévoilé. Meurs de chagrin.* (A E I O U = 1-5)
  - 18830426-P37: *... suis à Lugano, en Suisse italienne.*
  - 18860323-JUIN: *Inquiet. Pas vu hier. Que deviens-tu ? T'aime.* The transcription had a digit 1 for a letter l.
  - 18770412-OPQ: *Demain, jeudi, Miroménil, deux heures et demie*, found by hand. The same table reads 18771006-OPQ (*Plesier*, *Pari*) and 18771009-OPQ (*jeudi*), each with one number still open.
  - 18800910-F5: not a cipher but Walloon (*... si volti mi binamé*).
- **None of the four number and letter tables read any other unsolved ad in this test.** It counted only words of 4 letters or more, and ads with 8 decoded letters or more, so it missed 18761114-DEFG (Finding 18).
- **Sweep:** 53 ads with at least 18 separate numbers or 22 enciphered letters, and 46 of them again in mirror writing, each against two shuffled copies. The V and P families of 1896 and the dictionary, MIG, B4, M9, SOL, R1 and BB ads were left out. Nothing else is readable. Each ad had only about 4 seconds of search, so a negative here is weak for ads under about 40 letters. LINETTE itself was missed by the sweep at that setting and found only in a longer run.
- **18911202-21** (73 symbols, d j p in clear) is far from random (11 above its shuffles) but does not read in French, Spanish, Italian, English or German. It is the best remaining target of this kind.
- **Leads, not solved:**
  - *Tite Live* (18990804, 18990922): *lui hz404h* fits *lui écrire* (h = E, z = C, 4 = R, 0 = I). Then *nogoh* = PITIE and *N73zh* = PLACE is the only fit in the word list, with *d3* = ?A (*va lui écrire*?). *Place* makes poor sense in the second ad (*Silence. n73zh p. fê. b. cruel*). *Forcé* would suit it, but needs 3 = R as well as 4 = R. Only 18 symbols, so not reported.
  - *DIA* (18790724, 18790730): both ads have a group with *811* (*811634951*, *824811*, *64805273811*). The table of the later DIA ads (Aug 1879 on) writes A, S and M as letters, so it cannot be the one used in these all-digit groups.
  - 18830517-pella and 18790819-CHARLES (24 and 28 numbers): several readings score the same. Not decidable without another ad.
  - 18870611-Marie is printed letter by letter with *è* and *à*, so it is probably word initials (*... j. s. à v. ...* = *je suis à vous*?), as in the AVRIL ads.

## Finding 18: DEFG read with the O. P. Q. table; other short-ad leads negative (22 Dec 2026)

- **Solved (probable): 18761114-DEFG**, moved to [to be reported](<../Solved/Le Figaro/to be reported/README.md>). With the number table of the O. P. Q. ads, *19.14.2.4 — 15.7 — 16.12.5.4.7.8 — 24.7* = PUIS JE ?HASER LE: *Puis-je cha[s]ser le 20 et 21 sans rien perdre de toi*. Only 16 = C is new, and it occurs once. The ad supports P = 19 and S = 4, which rested on 18771006-OPQ alone.
- **How to read the scores below:** the solver's score, higher (closer to 0) is better, against copies of the same ad with its symbols shuffled. A real reading should beat all the shuffled copies and also make sense.
- **AVZ** (18960509, 18960523, 18960613; scans checked): not one simple substitution with whole French words. No key makes all 11 groups words, or all but 2. With 3 left unread the best result (−153.7, not readable) is worse than one of 5 shuffled copies (−149.0). Four control sets of 11 words were all recovered. The search keeps only the best 3,000 partial keys and does not know every abbreviation. The free solver's *de juillet* for *84gkfnn4r* is not supported by the other groups.
- **pella** (18830427, 18830510, 18830517 as one table): −124.6; 2 of 6 shuffled copies do better (−122.5, −122.7). *Pierre chéri* fits *103.20.7.14.14.7.27.28.7.14.20* but gives nothing in the other two ads.
- **P37:** the key of 18830426-P37 does not read 18830421 or 18830430. Solved alone, 18830421 scores below all 4 shuffled copies (−25.4 against −23.6 to −24.4). 18830430 has 12 numbers, all different, so any phrase of 12 different letters fits; it cannot be solved alone.
- **EVA** (18930608): −44.1 against −45.6 to −53.0 for 13 shuffled copies, but the best readings are not French. **EC:** −50.3, one of 3 shuffled copies does better (−50.0).
- **Suz** (18960609, 18960723, all digits):
  - Not letter positions run together (A = any number from −2 to 40, forwards or backwards, 25 or 26 letters): best −5.17 per letter, against −2.82 for a control, which was read correctly.
  - Probably not one digit per group of letters (telephone-keypad type): −2.40 to −2.46 per digit, against −1.98 to −2.15 for 3 controls of the same length. This is weaker, because the solver did not recover the controls' text either.
- **18930317-EG:** no alphabet with a constant step (A1Z26 with any start and any step, 25 or 26 letters) gives three words.
- **18911202-21**, rerun with the numbers barred from standing for the clear letters d, j and p. Tried with and without the commas as word breaks, and with the opening *21* read as a number (the *2* is the large capital that starts every ad). Scores −189 to −194 against −194 to −211 for 6 shuffled copies, but nothing readable. Repeated runs (*4 21 9* twice, *26 7* three times) can explain the margin without a reading, because shuffling breaks them up.
- **DIA** (18790724, 18790730; scans checked): Müller's table for the later DIA ads (his system 2137, *DJA*) does not read these two; it gives *oeeuncbie* for *811634951*.
- **CHARLES:** the numbers are not positions in the ad's own clear text (with or without the *5* and *CHARLES*, counted from 0 or 1), nor in *CHARLES* repeated.
- **Headers made of consecutive letters:** apart from D. E. F. G. and O. P. Q., only XYZ (April-May 1877), ABCD and EFGH (1880) have one. Müller lists XYZ as mirror writing (his system 4001) and ABCD with its own alphabet (2213), so neither uses the O. P. Q. number table.
- **ABM** (23 and 21 mixed letters and digits) and **18781126** (47 digits and a final *2*; the scan does not show clearly whether the *2* is separate) were not tested further: too short to choose between a substitution and a transposition.
- **Longer sweep of short ads:** 31 unsolved ads of 23-40 symbols, 20 seconds per run (the earlier sweep gave 4), each against 3 shuffled copies. None reads. The margins over the best shuffle run from −7.7 to +6.9, and the readings are not French. Two apparent hits (18910127-9, 18860109, margin about +30) were an error in the sweep's input files: they held the page heading *Correspondances personnelles*, not the ad. The earlier sweep used the same files, so it never tested these two ads.
  - **18910127-9**, tested properly: the scan has the symbols run together (*9j1miA5GDmfD54g1mk5ma écr4jkEy6*), with *ma écr* probably *m'a écr[it]* in clear. Neither one substitution for all symbols nor clear letters with the digits free gives a reading; the shuffled copies score as well. Probably word initials, as in the AVRIL ads.
  - **18860109** is probably not a cipher: *A. A? A. B. H. K. L. N. Souhᵗˢ sinc. C. FIJ. au revʳ. P. 37*, in an ad of 9 January: *souhaits sincères … au revoir*, with ordinary superscript abbreviations and initials that are probably names. *P. 37* is the tag of the 1883 P37 ads; that this is the same writer is not confirmed. Added to [to be reported](<../Solved/Le Figaro/to be reported/README.md>) as no cipher (flagged).
- **18960715-Jaj, partial lead:** Müller's system 2102 (*J2*: 1 2 3 4 5 = A E I O U, consonants in clear), which he lists for the tag *Jàj*, reads two of the five groups: *D3s2t1t* = DISETAT (*Dis état*?) and *13mt5t45j* = *aim[es-]tu touj[ours]*, in the style of Müller's 18960806-Jaj (*M'aim[es-]tu encor[e] ?*). *31910b* and *3731d* hold digits that are not in J2. They may be references to the partner's dictionary written in another order (page 319, entry 10, quarter b; page 373, entry 1, quarter d). This is a guess and is not checked. *6r* is not read.
- **Tags matched to Müller's systems:** each unsolved ad whose tag is in the user list of one of the 111 systems on Müller's page had that system's table applied, and the result was read by eye. The earlier re-sweep scored the tables instead, which can miss short ads. Apart from 18960715-Jaj (above) and 18860127-U (see the correction under its entry in this file), nothing reads.
- **The one-writer key on every unsolved ad of 1880-1888:** no other ad reads, so 18860127-U is the only unsolved ad of that family.
- **18911216-25** (the third ad whose sweep file held the column heading; scan checked): letters mixed with numbers up to 595, probably a book code. The letter solvers cannot test it, and no other 1890-1892 ad is tagged 25 (the 1894 *25* ads use a Vigenère cipher).
