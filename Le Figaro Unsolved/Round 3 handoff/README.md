# Le Figaro round 3 — handoff (9 Dec 2026)

Status of the third solving round on the unsolved ads, written so that a new session on another computer can continue it. The round ran on 9 Dec 2026 as one Claude Code workflow (solver agent per cluster, then two independent checks per reading: a mechanical re-decryption and an adversarial review). The run was cut off by a usage limit at 15:10, resumed at 16:20 and stopped at about 17:05 when the session ended; **10 of its 13 clusters are not finished** (list below).

## Results saved and pushed (all in `Solved/Le Figaro/to be reported/`)

| Ad | Folder | Reading | Checks |
|---|---|---|---|
| 19000625-2 | 1900 Carta family | Portuguese, numbers 1-23 = letters: *Nada encontrei. Estou immensamente triste.* | both confirmed |
| 19000715 | 1900 Carta family | same key: *Leia carta amanhã no Matin* | both confirmed |
| 18980929-F | 1898 no cipher (flagged) | telegram abbreviations, no cipher; **flagged for Daniel's decision** before reporting | both confirmed |

Tried and returned to unsolved (one check judged the reading doubtful): **18951003-LF37** (*Nztv* = Nice by Caesar −9 with the initial in clear: only 3 enciphered letters) and **18930317-EG** (*vient vous voir*, numbers increasing with the alphabet: nine numbers, no second ad to confirm the key).

## Clusters

Status: **done** = solver finished and its readings were checked; **to redo** = interrupted or never started, nothing saved. The hint is what the solver was told; refs are the ad references in `Le Figaro Unsolved`.

### number-words — done

Ads: 18761114-DEFG, 18770412-OPQ, 18771006-OPQ, 18771009-OPQ, 18790819-CHARLES, 18800807-7, 18821010-LINETTE, 18930317-EG, 19000625-2, 19000715, 18911202-21

Hint: Words written as numbers: dots or commas join the letters of a word, dashes/spaces/colons separate words. OPQ x3 (1877) share one key ('Mit schmerzen' is German, so the writer may be German). 18800807-7 uses numbers 8-32 only. 19000625-2 and 19000715 (1900) look like one writer (7 most frequent). Try alphabet position + k (26 and 25 letters, forward and backward; the solved 2 family uses the heading number as A, the 4747 family A=3), the AVRIL word-initial rule, then simple substitution of numbers with word breaks. An earlier run on these found nothing; check the scans.

Unsolved after this round:

- **18761114-DEFG**: Four number words (19.14.2.4 — 15.7 — 16.12.5.4.7.8 — 24.7), 16 letters, 11 distinct numbers, then '20 et 21' probably dates in clear (14 Nov 1876 was a Tuesday; 20-21 the following Monday-Tuesday). Tested: alphabet position + k on 26 and 25 letters, forward and backward, k from -5 to 39 (best score 23 vs ~95 for French); keyword-mixed alphabets, 65,416 keywords, bases 0/1, forward/reversed (nothi…
- **18770412-OPQ**: Seven number words, 34 letters; with the two October ads 62 letters and 19 distinct numbers (7 and 2 are the most frequent, 10 and 9 times). Three words start with 20.7 (20.7.3.5.2.1, 20.7.14, 20.7.3.2) and 15.2.14.20.2 / 15.7.14.20.2 recur across the ads, so the three O. P. Q. ads share one key, but every search fails: shifts (26/25 letters, both directions), keyword alphabets (65,416 keywords),…
- **18771006-OPQ**: Same key as 18770412-OPQ (shared words); see that entry. Clear French around the numbers ('Merci let[tre] 19 ... samed[i] mercred[i] ... 10 h 1/4 t'ad[ore]. Mit schmerzen') gives no crib for the number words 24.7.4.2.7.8, 5.8.2, 6.13.7.3.6.1. Unsolved: arbitrary table, too little text.
- **18771009-OPQ**: Same key as 18770412-OPQ; two number words (23.5.9.14, 15.7.14.20.2) between clear '16 ou 17' and '10 h. 1/4'; unsolved for the same reasons.
- **18790819-CHARLES**: Clear French ('Je t'attends depuis 5 jours, train sept quinze mat., ici viens imméd., besoin press.') followed by 28 numbers (6.18.22. 3.8.14.2 11 3.22.6.20.3.9.3.14 3.14 22.1.2.1.3 23 2 13 14 3), 15 distinct, 3 seven times. Not the 1879 keys (R prefix code needs 0s, N. D. J. needs n d j, 4747 A=3 and Gand A=7 read nothing), no shift, no keyword alphabet, annealer in 18 languages no convergence; a…
- **18800807-7**: Heading 7, eight number words with numbers 8-32 only (exactly 25 values: the obvious key A=8..Z=32 on the 25-letter alphabet without W reads nothing, nor any other shift forward or backward, nor the heading-as-A rule of the 2 family). Keyword alphabets numbered from 8 (and 0/1), forward and reversed: nothing (best score 33). Annealer in 18 languages: no convergence, 31 letters with 20 distinct sym…
- **18821010-LINETTE**: 25 numbers run together without word breaks (19.3.2.16.6.2.23.4.3.14.2.17.2.5.19.18.6.2.7.9.1.10.19.3.16), 15 distinct, 2 six times. No shift (26/25 letters, both directions), no keyword alphabet (65,416 keywords), annealer in 18 languages no convergence; not the 1882 keys (One writer, L. R. G., B, N. D. J., Alice) which use letters; an order-preserving key would make 2 = A or B at 24%, impossible…
- **18911202-21**: Headed 21. (the drop-cap 2 and 1. of the scan), about 90 symbols: the numbers 1 2 3 4 6 7 8 9 11 14 19 21 26 30 39 48 and the letters d j p, with random punctuation (full stops, commas, semicolons, spaces) like the N. D. J. family, but the N. D. J. key does not fit (no 0, 5 or n; 9 is the most frequent symbol) and the One writer key has no 9. The CCT annealer with numbers as symbols and with every…

### numbers-1883 — done

Ads: 18830421-P37, 18830426-P37, 18830430-P37, 18830427-pella, 18830510-pella, 18830517-pella

Hint: April-May 1883, two headings (P. 37. B. and Pella d'occa.) with clear French followed by number lists mostly 2-37 with a few large numbers (53, 59, 103, 109, 120, 138, 184). Same weeks, same style: maybe one writer. Numbers may be alphabet positions (with a shift, or two numberings), word initials (AVRIL system), or a small code. Decide which with the data; read only what one rule supports.

Unsolved after this round:

- **18830421-P37**: Not read. Clear 'Bien portant, mais triste,' then '53-' (a number set off by a dash, as in 18830426-P37, 18830430-P37 and 18830510-pella) and 16 numbers (4 5 6 2 3 10 15 6 9 4 109 14 138 9 4 2). No alphabet-position key (A=1+k forward/backward, 26 or 25 letters, with or without wrap, lead number as shift), no keyword-numbered alphabet (136,450 tested), no periodic shift, no key-text position (own…
- **18830426-P37**: Not read. 'Huit francs la ligne, 13. —' then 30 numbers (38 37 7 6 3 7 2 9 6 120 2 4 14 10 4 7 6 3 7 7 10 3 12 2 9 3 10 4 4 10; 12 distinct). The longest ad: every single-rule key was scored on it alone: Caesar with wrap (all shifts, 26/25 letters, both directions) best 16.8 per letter (French 95-98, random 3); periodic shifts period 1-3 best 40.5; a free simple substitution of its 12 symbols reac…
- **18830430-P37**: Not read. 'Merci, venez plus vite. 51 —' then 12 numbers, all distinct (28 4 50 29 32 33 31 6 14 1 16 5), with a cluster 28-33 not seen in the other ads (28,29 / 31,32,33 nearly consecutive). Too short for any statistical attack on its own; none of the rule-based keys reads it (Caesar/wrap best 27.4; residue models n = n+26/25 junk). Shares the system of the cluster; unsolvable without the key (bo…
- **18830427-pella**: Not read. 'Aff. marche bien. Faut du temps. Tous b. santé.' then 12 numbers (3 103 20 7 14 14 7 27 28 7 14 20; pattern ABCDEEDFGDEC with 7 and 14 three times each). No rule-based key reads it (best Caesar reading AARELLEZAELR at 65 is nonsense; standard A=1 gives C?TGNNG??GNT). Shares 3, 7, 14, 20 with 18830517-pella and 18830426-P37, so one system for the cluster, but the joint solves are noise.…
- **18830510-pella**: Not read. 'Tous b. santé: tri: écris. 48—' then 16 184 74 59 6 11 40 25 — 2 7 3 60 25 12 3, then 'suis tr: inq:' in clear. The first group is mostly large numbers (16 184 74 59 ... 40 25), the second mostly the cluster's frequent small ones; the big numbers (103 109 120 138 184 only once each across the cluster) behave like rare letters or whole words. No rule-based key reads either group; the 59…
- **18830517-pella**: Not read. 'Désesp.' then 11 numbers (3 9 10 3 7 14 7 9 59 14 37), 'si pas' in clear, then 13 numbers (25 23 9 20 3 25 7 3 37 20 37 34 23). The clear words around the runs and the word-like run lengths fit letters, but no alphabet-position, keyword-alphabet, periodic, residue, digit-level, key-text or solved-family key reads it; the free simple solve of its 11 symbols (fitness 597) and the joint so…

### letters-1889-1893 — to redo

Ads: 18900727-KET, 18920908-43, 18921103-Marion, 18921216-Violette, 18930608-EVA, 18930610-Mimi, 18930913-TRE, 18930919-TRE, 18931030-JS, 18900130-F21

Hint: Letter ciphers 1890-1893. 18921103-Marion ('Korqtivg quiwort Pôle Nord nkdiq') and 18921216-Violette ('Tivg ce soir qwort au POLE NORD') share 'tivg' and 'qwort'/'quiwort': one key (progressive or periodic?). 18930610-Mimi has 'givg'. TRE x2 one writer. Screen Caesar/Atbash/affine on 26 and 25 letters, Vigenère/Beaufort with short keys (incl. the solved keys CEAD and CD without W), progressive shifts, keyword alphabets, and substitution where there is enough text.

### letters-1894-1900 — done

Ads: 18940706-NE, 18950803-NE, 18951003-LF37, 18960804-EC, 18980929-F, 18981031-19, 18990701-P, 18960910-CRAD, 18940611-I, 18991007-DM, 18991024-DM, 18960523-EARI, 18970803-L5, 18951014

Hint: Letter ciphers 1894-1900, mostly short enciphered words inside clear ads. NE x2 are 3-letter groups. 18960910-CRAD is long (groups preceded by numbers 1-34: maybe a shift keyed by the number). DM x2 one writer (1899). 18951003-LF37 'parti hier pour Nztv' = one place name. Screen Caesar/Atbash/affine (25/26), Vigenère/Beaufort keyed by the numbers where given, FFCC's Caesar +5 without W, keyword alphabets.

Unsolved after this round:

- **18940706-NE**: Fifteen 3-letter groups and a final 2-letter group (hki. wsl. yfs. ... jz.) after the clear 'Irai G. Ple.'; 47 letters, IoC 0.041 (random level, not a monoalphabetic substitution). Tested: Caesar/Atbash/affine on 26 and 25 letters, all solved family keys, word and group reversal, column reading of the groups, CCT annealer (French and English, fits at the random-text baseline), all 26^3 Vigenère an…
- **18950803-NE**: Same writer and system as 18940706-NE (NE., twelve 3-letter groups and a final 'z'); 37 letters, IoC 0.036. Every test listed for 18940706-NE was run on it alone and jointly with the 1894 ad: nothing reads. Likely a code of 3-letter groups.
- **18960804-EC**: 23 letters in six words (Np csini yb aadvrbmm bi hxbr). No word pattern in the French+English list matches 'aadvrbmm'; 'csini' and 'hxbr' have candidates but no consistent key. Tested: Caesar/Atbash/affine (26/25), the solved family keys, Vigenère/Beaufort keys to length 3 (restarting per word or continuous, 26 and 25 letters), Porta to length 3, CCT annealer French/English (fits at the random bas…
- **18981031-19**: Mixed ad: 'ky-qutsprfa-nous tadpvavp' is enciphered, the rest is clear ('peut-être bientôt. peut-[être] devons rester et resterons. Au rev[oir] pl[us] tard. 85.'). 18 enciphered letters. 'tadpvavp' (pattern ABCDEBED) matches no French or English word, so it is not a monoalphabetic substitution of a dictionary word; 'qutsprfa' has 79 pattern candidates but none consistent. Tested: Caesar/Atbash/aff…
- **18990701-P**: Two unbroken 19-letter words (38 letters, IoC 0.077, 15 distinct letters: i, y, w, j most frequent). The Caesar +5 key of the solved 18991014-P (also signed P.) does not read it (TRINQDDTESDDQRESTDDA). Tested: Caesar/Atbash/affine on 26 letters (w is present, so not the 25-letter alphabet), family keys, Vigenère/Beaufort to length 3, Porta to length 3, CCT annealer on the plain text and on transpo…
- **18960910-CRAD**: Twelve letter groups preceded by the numbers 1, 13, 22, 33, 8, 25, 8, 24, 4, 20, 34, 17 (167 letters). IoC 0.043 (random level) and no period from 1 to 40 (periodic IoC never above noise), only one repeated trigram (ALF at distance 16): polyalphabetic with a non-periodic key, or a code. Tested with the numbers as keys: Caesar shift of each group by its number (both signs, any constant offset, 26 a…
- **18940611-I**: 'rm.lc.tb.gw da.' before the clear 'J'y vais. Prière jour reçu. Tr. a.': five two-letter groups, 10 letters. No key tested (Caesar/Atbash/affine, family keys, Vigenère to length 3) gives French; the groups are most likely initials or a private code (compare the AVRIL word-initial code). Too short to solve.
- **18991007-DM**: Abbreviations rather than a cipher: 't'env. mil. Kis.' = t'env[oie] mil[le] kis[ses], 'H.S.' a signature; but 'Cri. N.LMMc. trbplf. tsptr.' cannot be expanded with confidence (trb recurs in 18991024-DM; Cri. may be ch[é]ri). No letter key (Caesar/Atbash/affine, family keys including Irma/Pierre partial substitutions, Vigenère) reads these tokens. Only the writer's private abbreviations would resol…
- **18991024-DM**: Same writer as 18991007-DM. 'te des. fol. Mil. amit.' = te dés[ire] fol[lement]. Mil[le] amit[iés]; 'Rllyd cridn. MMe trb.' is not readable (consonant skeleton or private abbreviations; 'cridn' may contain ch[é]ri d[o]n[c], unverifiable). No letter key reads it. Not a cipher; no reading claimed for the unclear tokens.
- **18960523-EARI**: Groups hkrh. eruz. jgrh. jbks. a. jbr. d. wa lru. (26 letters). A joint word-pattern search with one consistent substitution over the six longer groups gives only the English nonsense DIED VERY USED UNIT UNE PER, so the groups are not whole French words under one key (abbreviations or another system). Tested: Caesar/Atbash/affine, family keys, Vigenère/Beaufort to length 3 (per word and continuous…
- **18970803-L5**: 'L.5. M cz méF dz! écr. vit. n^le Vr. g^d yu Umid ver B.A.' is clear French abbreviation (écr[is] vit[e] n[ouve]lle, g[ran]d) mixed with tokens (cz, méF, dz, yu, Umid, ver) that no tested key reads (Caesar/Atbash/affine, family keys, z=e vowel substitutions, Vigenère). Probably private abbreviations or a partial substitution too short to fix; no reading claimed. Scan checked: the superscripts n^le…
- **18951014**: 'L. pompadour t.v. fag^t, al. om. d^s f^x p. crèp p.j. do. g^t.' is written with ordinary French superscript abbreviations (d^s = dans, g^t, f^x) and a clear word (pompadour); it looks like an abbreviated message or a dress/colour description rather than a cipher. No key (Caesar/Atbash/affine, family keys, Vigenère) reads the tokens; the expansions (fag^t = fagot?, f^x = faux?) cannot be verified.…

### mixed-1887-1900 — to redo

Ads: 18870726-4, 18891023-PO, 18900709-Po, 18900724-Z, 18910127-9, 18910210-Fy, 18960509-AVZ, 18960523-AVZ, 18960613-AVZ, 18930530-Chav, 18930602-Chav, 18930606-Chav, 18990804-TiteLive, 18990922-TITELIVE

Hint: Ads mixing digits and letters 1887-1900. PO x2 one writer (1889-90), AVZ x3 one writer (1896: 'Tx6z', 'rky4c5', 'nky4nh', 'W6zgy ahb 84gkfnn4r', 'g4r bks5y ; xn4r 84s5y'), Chav x3 one writer (1893, with ^m superscripts: 'smzrg.tgpc. pcrg.r^m c1g'), TITE LIVE x2 (1899: 'N73zh', 'hz404h', 'nogoh', 'n 73 z h'). Try the solved family keys (One writer, 47, Louis, MI, 222, Lili, B., L. R. G., Irma-type vowel substitutions), vowel-digit schemes, then joint substitution per writer.

### transposition — to redo

Ads: 18930908-Mm, 18930918-Mm, 18960918-23, 18940826, 18750617-fleur

Hint: Letter strings whose letter frequencies look like French: 18930918-Mm 'Miappmoimrittjverrtuavdmoarje', 18960918-23 '23. Oui rsatilmpe utnkinqaulelmpeonat 24.', 18940826 'E.e.t.ugeen2scenevcfsunoerueuinarey'. 18930908-Mm 'Prvissnqorwgaettunijavxojkvdppr' may be substitution. 18750617-fleur 'Ae i (2) Fro (2) éeac le Sr (2) eF. i (2) o (2) P roé Pm so (2) P.' has (2) marks = doubled letters or a verse-key occurrence number (see the 1876-78 verse keys in the brief). Try rail fence, columnar (small widths), route, reversal, verse keys, and letter-frequency tests first.

Round 4 (09/12/2026): **18960918-23 solved**: every second letter is a null. *rsatilmpe* → R A I M E and *utnkinqaulelmpeonat* → U N I Q U E M E N T, so it reads "23. Oui. R. aime uniquement 24." (now in Solved/Le Figaro/to be reported). The same test (decimation by 2-5, both directions) and cyclic decimation of the whole string give nothing for 18930918-Mm, 18930908-Mm and 18940826. Columnar (widths 2-7) and rail fence (2-6 rails) give nothing either. 18930918-Mm, even letters: MAPOMITVRTADORE (ends in T'ADORE, possibly by chance). The Mm ads (8 and 18 Sep 1893) fall in the weeks of the decrypted "Mme Paris" ads (28 Aug-13 Sep 1893, signed J. E.: "V[ous] a[ime]", "Suis fou", "Venez jeudi"), so they may be the same writer.

### P5P5 — to redo

Ads: 18761014-R, 18761015-P, 18761104-P, 18761202-P5P5

Hint: 1876 ads headed 'R 5p5' / 'P 5p5' / 'P 5P5' (the first two are almost identical texts), letters + digits with word breaks: '1f6o3 v5pl4fa g8l1 eg81z3g3 p 85g 91nfi3co5o ... 1l2 p1u1o53o'. One key for all four. 1876 is the year of the verse keys (2 S, 24 J): test a verse written under the alphabet with occurrence numbers, vowel-digit schemes, then joint substitution of symbols with word breaks (French).

### LC15-late — to redo

Ads: 18810816-LC15, 18810830-LC15, 18810918-LC15, 18810928-LC15, 18811018-LC15, 18820702-LC15

Hint: The 1879-1881 L. C. 15 ads are solved (key: A-Z -> 3 s h p m 4 b r 7 u . 2 y g t 8 a 6 0/o 9 d 5 . q . n, OU = i, EU = 1; see Solved/Le Figaro/1879-1881 L. C. 15 family). These six, Aug 1881 - Jul 1882, use other symbols: 'r i a n v m g i t m r v 4 w 3 t r t i u i k; a o', 'Tigik? etmrec2peivghwia; ac9vo', 'Ont pn; zsq8eear9e25dw2?6ndtmeeivao', 'unpnz; tnzgitrianv? antdeivead4tao', 'w2o7l4t9b8eiv9otw4pasdde7btnte9vo', '5uadliutdtync8wyremdwytwia6ivste3w3t'. The groups 'eiv', 'tdeivea', 'eivao', 'eiv9o' recur. Same couple, same kind of message (t'adore, vais bien, reçu lettre, V. b. M. b.). Try a new substitution key solved jointly, the old key plus reversal or a shift, a transposition of the old-key plaintext, or a new key on reversed text.

### singles-letters — to redo

Ads: 18760305-V, 18800722-FILS, 18810523, 18811007, 18840417, 18821030, 18850716-KSV, 18840529

Hint: Short letter ciphers in single ads, each with its own key. 18810523 'Bonic do. a visol liblinis. car sav. nin tsigat do.' has no e or u: maybe a vowel permutation. 18811007 has the repeated trigram ivq-ivq. 18840529 'X. fin. ades. nient. ricev. af. ciam par. dom. abr. d. c. Z.' may be Italian abbreviations in clear. 18850716-KSV is 50 letters without breaks. Try Atbash-25, Caesar without W, the solved mixed alphabets, vowel permutations, keyword alphabets, Vigenère CEAD/CD without W; substitution only with enough text, and say so when a reading is fitted to noise.

### singles-mixed — to redo

Ads: 18760902-Jean, 18800910-F5, 18810409-Favte, 18821026, 18830607, 18860127-U, 18860323-JUIN, 18820304-ABM, 18830830-ABM, 18780611-SALAM, 18781126, 18801016-GA, 18831030-AA2

Hint: Single ads mixing digits and letters. 18760902-Jean states 'replace acute accent by f, grave by a' (1876: test verse keys). 18860127-U partly reads with the One writer key (6tf = EST, sp6 = QUE) but was judged doubtful. 18820304-ABM and 18830830-ABM share the heading of the solved reversed-word ad 19001002-ABM. 18780611-SALAM: words reversed (Xuey = yeux) but the rest are abbreviations. 18781126 is a long unbroken digit string (Nov 1878): test the 1879 R prefix code (1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V) with all segmentations and the M. D. G. suffix code. 18801016-GA mixes Roman numerals and digits. Try known family keys, vowel-digit schemes, then substitution.

### abbrev-mixed — to redo

Ads: 18880630-GA, 18880705-GA, 18880711-GA, 18851129-52, 18851208-52, 18851214-52, 18851222-52, 18810820-7, 18810924-7, 18910127-9

Hint: Ads that are mostly abbreviated clear French with a few enciphered or code tokens: GA 1888 ('mmbb. rl2 vtb. att. imp. tatts quand. rev.'), 52 1885 ('R2L vu T riesu SBMEAS jus 7 X puis EEL ou E il FAA PNPPDN'), 7 1881 ('2.9ve23 m29r pars XX O y rest esp t voir ai 32'), 9 1891 ('9 j 1 m i A 5 G D m f D 5 4 g 1 m k 5 m a écr 4 j k E y 6'). Decide per ad whether the odd tokens are a cipher (one key), code words, or abbreviations; read only what a rule supports; many will stay unsolved.

### 13-family — to redo

Ads: 18940624-13, 18970212-13, 18970302-13, 18970320-13, 18970502-13, 18970513-13, 18970731-13, 18980120-13, 18980208-13, 18980306-13, 18980330-13, 18980503-13, 18980602-13, 18980622-13, 18980722-13, 18980811-13, 18980827-13, 18981026-13, 18990222-13, 18990308-13, 18990402-13, 18990417-13, 18990510-13, 18990529-13, 18990623-13, 18990824-13, 18990916-13, 18991003-13, 18991020-13, 18991111-13, 18991202-13, 18991218-13, 18991226-13, 18991231-13, 19000218-13, 19000404-13, 19000523-13, 19000609-13

Hint: 1894-1900 ads headed 13: telegraphic clear French between lovers with a few enciphered words: 'fjfrw', 'aftjqdr', 'jyfrfjfto assotjdqr', 'oattt', 'qdjcqdoaft', 'frfjot', 'qdrqdt', 'msnh', 'minctch', 'renh', 'by'/'yx' recurring. Collect every enciphered token, test one shared key (Caesar/Atbash on 25/26, keyword alphabet, substitution with word breaks; expect je t'aime, adore, baisers, embrasse, toujours, chéri), and read only what the key supports. The 1899-1900 ads say 'écrivons journal compr.' and 'Chif. indiq. pos.': the cipher may change. Most ads are just clear abbreviations: not solutions unless an enciphered part is read.

### numbers-1875-79 — to redo

Ads: 18750103-J, 18750328, 18760114, 18790220, 18790222, 18790225, 18790308, 18790403-M, 18790411, 18790412-CAIN, 18790413b, 18790415, 18790512-XZ

Hint: 1875-1879 ads of numbers (some with letters): '7. 11. 48. 6. 1. 9. 224. 774. 9999. 28. 12. 3.', 'B. 9. 4. 26. 30. 109. 28. 77. 9. 14.', '186. m.8. + 84. 695. 1008. 409. 628. 377. 995.'. Numbers above 26 with small ones suggest a code (book or list) rather than letters; decide with the data (alphabet positions, word initials, digit pairs) and do not force readings. Say clearly which ads are codes.

## Partial progress of the interrupted solvers (not saved anywhere else)

- **letters-1889-1893**: interrupted twice; got as far as simple-key screens (Caesar/Atbash/affine 25 and 26, CEAD/CD), a periodic-key test and the annealer on the Marion/Violette/Mimi group; no reading reported.
- **mixed-1887-1900**: interrupted; applied the solved family keys mechanically to all 14 ads, AVZ pattern search with abbreviations, number parsing (random level) and an extended-alphabet test; no reading reported.
- **transposition**: interrupted early (scans read, looked for the transposition simple-key entry in the Solved README); nothing tested yet.
- **P5P5**: interrupted at the start (found the 7 Dec notes of an earlier attempt); nothing new tested.

## How to continue

1. Pull the Ciphers repo. The tools of this round (corpus extractor, builder, renderer, checks) were local to the old computer and are not in the repo by Daniel's choice; rebuild what is needed. `Le Figaro Unsolved/README.md` lists the 765 unsolved ads; each ad file has the transcription and the scan.
2. Re-run the 10 clusters marked **to redo** with the same hints. Give each solver the families and keys already in `Solved/Le Figaro/README.md` (including the 1876-78 La Fontaine verse keys, AVRIL word initials, FFCC Caesar +5 without W, X. à W., Irma-type vowel substitutions, the Landais 1860 dictionary code of the AIM ads) and Didier Müller's database (2,877 decrypted ads, POST to annonces.php with break=1) to check for published solutions first.
3. Only readings confirmed by both independent checks go to `Solved/Le Figaro/to be reported/<years> <family> family/` with the 🚩 banner and report section, a row in the to-be-reported README and the Solved README, a line in both `solutions_list.txt` files (the main one in `Solved/Le Figaro/` holds every solution), and the row removed from `Le Figaro Unsolved/README.md`. Readings that are only abbreviations with no cipher are included but flagged like 18980929-F.
4. Commits: Daniel is the sole author: no Co-Authored-By lines. Do not add a tool or work folder to the repo.
5. Before running the CCT engines, rebuild the native library if `native.library()` returns None: `python scripts/native_tools.py build` in the CCT repo (on 9 Dec the DLL was older than VERSION 4 and every agent failed until rebuilt).

## Gaps found in the CCT this round

- **Stale native library blocks figlib.solve and figlib.score** (letters-1894-1900): After today's commit e60bb3c (Gromark solver) scripts/native/__init__.py expects cct_native_version() == 4, but scripts/native/build/cct_native.dll (built 7 Dec) returns 3, so every CCT engine call raises NativeUnavailable ('The C engines are not built'). C:\Python314 has no ziglang; the PATH python (3.15) has ziglang 0.17.1. Without touching the C…
- **Vigenère/Beaufort/Porta key search on short, partially enciphered ads** (letters-1894-1900): Needed keys of length 1-3 on the 25-letter alphabet without W, restarting at each enciphered word or running through, with a random-text baseline of the same length to judge the n-gram score. The CCT Vigenère tools work on one continuous 26-letter text; I wrote vig_short.py and crad3.py in the scratch folder.
- **Numbered-group ciphers (per-group keys derived from a printed number)** (letters-1894-1900): CRAD prints a number before each group. No CCT tool tests 'shift each group by its number', 'progressive shift from the number', 'number spelled out as the group's Vigenère key', or compares the IoC of groups sharing a number. Done in crad1.py/crad2.py/crad3.py.
- **Null-model baseline for the substitution annealer on short texts** (letters-1894-1900): For 18-84 letter ads the annealer's fitness alone cannot tell a reading from noise. I annealed random letters with the same word shape and only accepted fits well above that baseline (none were). A built-in 'random baseline' option in Substitution Solver 13 / figlib.solve would make this routine.
- **Word Pattern Attack with a French word list** (letters-1894-1900): The CCT word list is English only; the joint pattern search for E.A.R.I. and the single-word searches for tadpvavp/qutsprfa/aadvrbmm used figlib.words() (French+English) in pattern.py.
- **CCT native library out of date for every figlib user** (numbers-1883): scripts/native/build/cct_native.dll is version 3 (built 2026-12-07) while scripts/native/__init__.py has VERSION = 4 since commit e60bb3c (2026-12-08, Gromark). native.library() returns None and figlib.score()/solve() raise NativeUnavailable ('The C engines are not built'). I did not touch the repo: I compiled the current sources with the PATH pyth…
- **Key-text (book) cipher by letter position: number = position of the letter in a key text, key slid over a long text** (numbers-1883): No CCT tool decrypts numbers as positions in a key text or slides a candidate text (every line start of a book) and scores each window. Written here as keytext.py / keytext_small.py (13,366 fable windows tested).
- **Substitution solver with mixed constraints: part of the symbol set a bijection (one numbered alphabet), the rest free homophones** (numbers-1883): Substitution Solver 13 is either simple (<= 26 symbols, permutation) or fully homophonic. Numbers 1-26 as one alphabet plus free large numbers needed a custom annealer (anneal_mixed.py, Python over the C n-gram scorer, 150k steps per restart).
- **Numbers as positions in a keyword-mixed alphabet (keyword + rest of alphabet, 25/26 letters, numbered from 0 or 1, forward or backward), brute-forced over a dictionary** (numbers-1883): Caesar/Affine for numbers covers only the plain alphabet order. keyword_alpha.py tested 136,450 keyword alphabets from Dictionaries/french.txt in 1.4 s; a menu option would make this a standard first test for number ads.
- **Significance check for short homophonic ciphers: is the best fitness above what noise gives?** (numbers-1883): On synthetic French of the same lengths and symbol structure (36 symbols, 82-109 letters) the annealer fails and scores 701-724, the same range as the ads (655-717), while simple keys are recovered exactly (192-197). A built-in calibration ('this fitness is what random keys reach for this size') would stop false solutions; done by hand in calibrate…
- **Number pre-processing: reduce numbers modulo an alphabet size (two numberings n and n+26 as one symbol) before solving** (numbers-1883): Text formatter 81 converts numbers to letters with an offset but cannot fold numbers modulo 25/26/27; done in residue.py.
- **Multi-language reading of a substitution: try every n-gram language and rank by convergence and dictionary hits** (number-words): The 1900 pair reads only in Portuguese; the French annealer gave a confident-looking non-text optimum. The CCT substitution solver takes one language at a time and its word list is English-only (the Dictionaries folder now has 18 languages but the solver does not use them to count dictionary words). A 'scan all languages' mode that reports, per lan…
- **Order-preserving numeric keys (alphabet numbered in order with extra numbers for some letters)** (number-words): The Jane 1886 key and the EG 1893 key are straight alphabets numbered in order in which some letters own several numbers. No CCT tool searches this key class: Caesar/affine on numbers assumes one number per letter, the annealer ignores the order constraint. A solver that enumerates dictionary readings under 'number order = alphabet order' (crosswor…
- **Keyword-alphabet dictionary attack on number ciphers with an arbitrary base** (number-words): Numbers = position in a keyword-mixed alphabet counted from base b (0, 1, or the smallest number used), forward or reversed, 26 or 25 letters, with a large keyword list and language scoring. CCT's keyword_alphabet.py only builds the alphabet; there is no attack mode. Scripted by hand (keyword_test.py, 65,416 keywords, 5 minutes in Python).
- **Partially enciphered ads: fix some symbols as known plaintext in the annealer** (number-words): Ad 18911202-21 mixes numbers with the letters d, j, p that may be in clear (as in the Irma/Pierre 1896 ads). The substitution engine cannot pin a symbol to a given letter, so this hypothesis could not be tested in C.
- **Polyphonic substitution solver (one symbol = two letters)** (number-words): The N. D. J.-like random punctuation of 18911202-21 suggests a polyphonic key; the CCT simple/homophonic solvers cannot model one-to-many symbols (already reported by the earlier number-words run).
- **Environment note, not a cipher gap: the built C library was stale** (number-words): scripts/native/build/cct_native.dll reports version 3 while native/__init__.py expects 4 after the latest commit, so figlib.solve/score raised NativeUnavailable. I built a private copy with ziglang (Python 3.15) into agents/number-words/build and pointed CCT_NATIVE_LIBRARY at it; the CCT repo was not touched. The repo's DLL needs a rebuild (menu 91…

## Session of 9 Dec 2026, evening (laptop): three of the "to redo" clusters looked at

- **LC15-late** (6 ads, 180 symbols, 31 distinct): the old L. C. 15 key does not read them in either direction and
  the new texts use letters the old key never used (e, v, w, c, k, z, l); no Caesar shift on the letters reads them.
  Repeats: *rianv* (0816, 0928), *git* (0816, 0928), *eiv* x4 (+ *6iv*). The 1882 ad ends *e3w3t*, the shape
  A-B-C-B of the old closing "V. b. M. b.". A joint homophonic solve (figlib.solve) gives French-looking noise;
  an annealer with the crib *eiv* = T'AD (e=T, i=A, v=D) and at most 2 symbols per letter does not converge.
  Unsolved; next try: cribs "REÇ LET" / "V B M B" at the ends, or a transposition of a new-key text.
- **letters-1889-1893, Mimi** ("Kv givg cx cvkg driu r gc cvm kru ai v elzk"): a word-frequency annealer (2,877
  decrypted ads as vocabulary) finds many unrelated optima: not a confident simple substitution, or too short.
- **13 family, the 1899-1900 tokens** (*fjfrw, aftjqdr, jyfrfjfto assotjdqr, oattt, qdjcqdoaft, frfjot, qdrqdt*):
  57 letters but only 12 distinct, 9 of them carrying almost everything (f t j r q d o a s), and *oattt* has a
  triple letter. This fits **numbers written with one letter per digit** better than words (no Caesar or Atbash
  reads them). The same ads say "Chif. indiq. pos." (26 Dec 1899) and "J'éc[ris] ts les mar[dis] Le Journal, avez
  p[as] compr[is]" (9 Jun 1900): the numbers may point to messages in *Le Journal*. Needs the key or Le Journal
  (Tuesdays 1899-1900) to go further.
