# Le Figaro — Solved cipher ads

446 personal-column cipher ads from *Le Figaro* that are listed as not decrypted on [apprendre-en-ligne.net](https://apprendre-en-ligne.net/crypto/Figaro/annonces.php), solved by Daniel Navarro (dnl) between 06/12/2026 and 21/12/2026 with the [Cipher Cracker Toolkit](https://github.com/Dani-Navarr0/Cipher-Cracker-Toolkit-CCT-). Ads of the same list solved by other people are kept in this folder too, in their family folders, and listed apart under [Solved by others](#solved-by-others).

Each file keeps the original scan and transcription and adds a report: cipher method, key, raw decryption, French plaintext and English translation. `(?)` marks a word whose reading is uncertain.

A one-line summary of every reported solution (`reference - "plaintext" - key`) is in [solutions_list.txt](solutions_list.txt).

## Families and keys

| Family | Years | Ads | Cipher | Key (plain → cipher) |
|---|---|---|---|---|
| [One writer](#one-writer-1881-1887) | 1881-1887 | 173 | substitution with digits and letters | A-Z → `7 1 3 4 6 2 a m 5 n d 0 8 c r b s e t f p j h l g k` |
| [B.](#b-family) | 1882-1886 | 11 | vowels and L M N R S become digits | L M N R S A E I O U → `1 2 3 4 5 6 7 8 9 0`, other letters unchanged |
| [L. R. G.](#l-r-g-family) | 1879-1882 | 11 | ten frequent letters become digits, no spaces | L T I S A N E R O U → `0 1 2 3 4 5 6 7 8 9` (1882: O and U swapped), other letters unchanged |
| [47 / 2 F.](#47-and-2-f-family) | 1879-1889 | 22 | substitution with digits and letters, word breaks kept | A-Z → `4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q` |
| [VTA](#vta-family) | 1877-1879 | 21 | homophonic substitution with letters, digits and +; English and French | A-Y (I = J) → `m n o/0 p 8/7 q/9 r s t/u z/u v/g + 5/6 x y a l/c/1 4/3/9/a 2/1 d e f g h` |
| [4747](#4747-family) | 1879 | 3 | letters become their position in the alphabet without W, plus two | A-Z (no W) → `3 4 5 ... 27` |
| [C. H.](#c-h-family) | 1882-1886 | 5 | Vigenère, key CEAD (1882: ECAD), alphabet without W; passages at the end of clear ads | shifts +2 +4 +0 +3 in turn, from C in each passage |
| [Berthe](#berthe-family) | 1881-1882 | 5 | simple substitution, word breaks kept | A-Z → `l k n f h j o p q e · x u g i v y c d b s r · · t z` (K W X unused) |
| [Y7](#y7-family) | 1889 | 3 | Caesar +11 on the 25-letter alphabet without W | A-Z → `l m n o p q r s t u v x y z a b c d e f g h i j k` (no W), B also 3 |
| [CHERY](#chery-family) | 1889 | 2 | Caesar shift written in numbers, alphabet without W | A-N → `12-25`, O-Z (no W) → `1-11` |
| [222](#222-family) | 1889-1893 | 4 | vowels become digits, other letters shifted back by one | A E I O U → `1 2 3 4 5`, other letters → the previous letter |
| [V. E. 3](#v-e-3-family) | 1889-1892 | 6 | Vigenère, key CEAD, alphabet without W; some words in clear | shifts +2 +4 +0 +3 in turn, from C in each passage |
| [MI](#mi-family) | 1893 | 4 | backward alphabet and digits; code names in clear | A-Q → `r q p o n m l k j i h g f e d c b`, R-Z → `9 8 7 6 5 4 3 2 1` |
| [Louis](#louis-family) | 1884-1885 | 4 | reversed alphabet running through the digits | A → `o`, B-K → `9 8 7 6 5 4 3 2 1 0`, L-W → `m l k j i h g f e d c b`, Z → `q` |
| [Lili](#lili-family) | 1889-1890 | 3 | vowels and N become digits, other letters shifted by one | A E I O U N → `1 2 3 4 5 0`, other letters → the next letter |
| [25](#25-family) | 1894 | 5 | Vigenère, key CD, alphabet without W | shifts +2 and +3 alternately |
| [NE](#ne-family) | 1894-1895 | 2 | repeating key of 37 shifts, three-letter groups (the key of 18960910-CRAD) | forward shifts to decrypt: 5 2 3 7 2 4 8 12 2 4 2 8 5 2 6 5 2 4 2 4 5 1 2 2 1 5 3 8 7 2 4 5 6 3 4 5 9 |
| [2 (1898)](#2-family-1898-1899) | 1898-1899 | 5 | letters become their alphabet position plus a constant; the heading number is A | A-Z → `2 3 4 ... 27` (heading 2.); A = 5 (heading 5.), A = 3 (heading 3.) |
| [Souci](#souci-family) | 1875 | 2 | letters become numbers from an arbitrary table: frequent letters 0-9, others two-digit numbers | R E M U A S I T N → `0 1 2 3 4 5 7 8 9`; P V Q C D → `11 13 17 20 24` |
| [Bonjour](#bonjour-family) | 1876 | 2 | vowels and B C D F become digits, R S T V become other letters, the rest in clear | A E I O U B C D F → `1-9`; R S T V → `a b c d`; P → `e` (?); other letters unchanged |
| [2 S](#2-s-family) | 1876 | 4 | Verse key: La Fontaine verse under the alphabet; cipher = verse letter + occurrence number | verse "L'absence est le plus grand des maux" under the 25-letter alphabet without W; repeated letters numbered (e, e2, e3 ...): l=A a=B b=C s=D e=E n=F c=G e2=H e3=I s2=J t=K l2=L e4=M p=N l3=O u=P s3=Q g=R r=S a2=T n2=U d=V d2=X e5=Y s4=Z |
| [24 J](#24-j-family) | 1876-1877 | 4 | Verse key: La Fontaine verse under the alphabet; cipher = verse letter + occurrence number | verse "L'absence est le plus grand des maux" under a..z (26 letters; W is not used); repeated letters numbered (e, e2, e3 ...): l=A a=B b=C s=D e=E n=F c=G e2=H e3=I s2=J t=K l2=L e4=M p=N l3=O u=P s3=Q g=R r=S a2=T n2=U d=V d2=W e5=X s4=Y m=Z |
| [M. A.](#m-a-family) | 1877-1878 | 4 | Verse key: La Fontaine verse under the alphabet; cipher = verse letter + occurrence number | verse "La cigale ayant chanté tout l'été" under a..z (26 letters); repeated letters numbered (e, e2, e3 ...): l=A a=B c=C i=D g=E a2=F l2=G e=H a3=I y=J a4=K n=L t=M c2=N h=O a5=P n2=Q t2=R e2=S t3=T o=U u=V t4=W l3=X e3=Y t5=Z |
| [R letters](#r-letters-family) | 1877-1880 | 3 | simple substitution of letters by letters (mixed alphabet), in comma-separated groups | A-Y → `s u t r v · x h i · · n o l m k/j · a c g b f · x d` (P is k in 1877, j in 1879; x is G in 1877, X in 1879) |
| [SALAM](#salam-family) | 1878 | 2 | words written backwards; French and English | each enciphered word reversed (*Reih* → hier) |
| [M. D. G.](#m-d-g-family) | 1878-1879 | 5 | digit code: nine letters are single digits, eight are a digit followed by 0 (1-6 spell ROSITA) | R O S I T A U L N → `1-9`; E D M V C F H P → `10 30 40 50 60 70 80 90` |
| [Gand](#gand-family) | 1878-1879 | 3 | letters become their position in the alphabet without W, plus six; numbers run together | A-Z (no W) → `7-31` |
| [R](#r-family) | 1879 | 19 | digit code: nine letters are single digits, nine are 0 + a digit, T U V are 00 + a digit; word breaks kept | C D A B O I F E → `1 2 3 5 6 7 8 9`; G J L M N P Q R S → `01-09`; T U V → `001-003` |
| [N. D. J.](#n-d-j-family) | 1879-1883 | 12 | polyphonic substitution: 13 symbols, seven of which stand for two letters each; punctuation is random | `1` E/V, `2` L/T, `3` N/H, `4` C, `5` I, `6` U/F, `7` D/P, `8` O/J, `9` B/Q, `0` R, `n` A, `d` M, `j` S |
| [L. C. 15](#l-c-15-family) | 1879-1881 | 16 | substitution by digits and lower-case letters, words run together; OU and EU have one symbol each | A-Z → `3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n`, OU → `i`, EU → `1` (K W Y not seen) |
| [Alice](#alice-family) | 1882 | 2 | key phrase written over the alphabet (*Alice est bien mon gentil …*); repeated phrase letters carry superscripts | A-U → `a l i c e e² s t b i² e³ n m o n² g e⁴ n³ t² i³ l²` |
| [X. à W.](#x-à-w-family) | 1882-1883 | 3 | Monoalphabetic substitution with a few homophones (A = c/e, E = s/x, N = m/u) and doubled letters as single symbols (aa = V, cc = X, dd = Y?); false word breaks | cipher → plain: b R, c A, d O, e A, f G, g D, h T, j M, l P, m N, o Q, q U, r I, s E, t S, u N, x E, aa V, cc X, dd Y(?); i, n unread |
| [Jane](#jane-family) | 1886 | 2 | letters become their alphabet position counted from A = 0, with extra numbers for the vowels | B-Y → `1-24`; A → `25`, `30-39`; E → `4`, `40-49`; I → `8`, `50-59`; O → `14`, `60-69`; U → `20`, `70-79` |
| [AVRIL](#avril-family) | 1887-1893 | 3 | word-initial code: each word is reduced to its first letter, written as its position in the alphabet; a few short words in clear | number = alphabet position (A=1 … V=22) of the first letter of each word |
| [FFCC](#ffcc-family) | 1898 | 2 | Caesar shift +5 on the 25-letter alphabet without W (cipher = plain + 5); only some words enciphered | Caesar +5 on the 25-letter alphabet without W: A-Z -> f g h i j k l m n o p q r s t u v x y z a b c d e |
| [AIM](#aim-family) | 1882 | 1 | Dictionary code (Landais, Petit dictionnaire des dictionnaires français illustré, 1860): page.n = n-th bold entry of the left column, page A n = n-th bold entry of the right column | Landais 1860 (archive.org bub_gb_nST0CrtfIkEC): page.n left column, pageAn right column, n = bold headword count |
| [No cipher (flagged)](#no-cipher-flagged-for-review) | 1884-1898 | 3 | ⚠ no cipher: abbreviations or phonetic spelling only (flagged for review) | no key |
| [Carta](#carta-family-portuguese-1900) | 1900 | 2 | letters become numbers from a fixed table (1-23, the 23-letter Portuguese alphabet in an arbitrary order); commas join the letters of a word; Portuguese | C N I M U A O E R S D T H L → `1 2 4 5 6 7 8 9 10 13 15 17 21 23` (3 11 12 14 16 18 19 20 22 = B F G J P Q V X Z, order unknown) |
| [Simple keys](#simple-keys) | 1876-1900 | 63 | Caesar shifts, Atbash, vowel substitution, free substitutions and others | one key per ad, see the table below |

### One writer, 1881-1887

173 ads, many headed by initials or by a number (1-9 in 1887): a husband writing to his wife in French and English. The 1881-1882 ads use an early variant of the key in which a few symbols differ, and the printer sometimes set the letter o for the digit 0.

The ads and their scans are in [1881-1887 one writer](<1881-1887 one writer/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 7 | 1 | 3 | 4 | 6 | 2 | a | m | 5 | n | d | 0 | 8 | c | r | b | s | e | t | f | p | j | h | l | g | k |

### B. family

11 ads to *B.*, 1882-1886: a love affair that turns formal and ends with *Adieu* on New Year's Day 1886. The vowels and the consonants L M N R S become digits; every other letter is left as it is.

The ads and their scans are in [1882-1886 B family](<1882-1886 B family/README.md>).

| Plain | L | M | N | R | S | A | E | I | O | U | other letters |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 0 | unchanged |

### L. R. G. family

11 ads, 1879-1882. In 1879-1880 a woman writes to *L. R. G.* from Arcachon, where she takes sea baths on doctor's orders; the 1882 ads use the same digits with 8 and 9 swapped. The ten most frequent French letters become digits, every other letter is left as it is, and the words are run together. Q is written with the digit for U, and two 1879 ads use 0 for M.

The ads and their scans are in [1879-1882 L. R. G. family](<1879-1882 L. R. G. family/README.md>).

| Cipher | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | other letters |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain, 1879-1880 | L | T | I | S | A | N | E | R | O | U | unchanged |
| Plain, 1882 | L | T | I | S | A | N | E | R | U | O | unchanged |

### 47 and 2 F. family

22 ads, 1879-1889, apparently one couple. The 1879 ads are signed 47, 74, 4718, 8471 or 1847 (the digits of A, S, M, I: *AS, SA, ASMI, IASM, MIAS*); from 1881 most ads are headed *2 F.* or *2 Fév.* in clear. One ad (18790810) is in English. Ten letters become digits and the others become other letters; the word breaks are kept, but many words are abbreviated, telegram style, so some later readings are partly uncertain. The printer often set the letter o for the digit 0 (R).

The ads and their scans are in [1879-1889 47 and 2 F. family](<1879-1889 47 and 2 F. family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 4 | 6 | z | 3 | m | y | n | l | 8 | h | j | 5 | 1 | b | 2 | g | i | 0 | 7 | v | 9 | k | kk | s | x | q |

### VTA family

21 ads, August 1877 - January 1879: 19 to *V. T. A.* and 2 signed *Valentin*. A man writes in English to a woman he calls *petite chose* and *ma chère petite femme*, and signs with a place and a day (*Shirley monday*, *Mar. sat.*, *Woking thursday*). Only parts of each ad are enciphered, some of them in French. A homophonic substitution of letters by letters, digits and +: E is 8 or 7, N is 5 or 6, S is 4, 3, 9 or a, T is 2 or 1, and 1 is also R. Spelling and printing errors are frequent, so several readings are uncertain. A third *Valentin* ad, 18781010, uses the same symbols but could not be read.

The ads and their scans are in [1877-1879 VTA family](<1877-1879 VTA family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I, J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | m | n | o, 0 | p | 8, 7 | q, 9 | r | s | t, u | z, u | v, g | + | 5, 6 | x | y | a | l, c, 1 | 4, 3, 9, a | 2, 1 | d | e | f | g | h |

### 4747 family

3 ads headed *4747*, November-December 1879: *Bébé. Viens. Je suis fou de désespoir.* Each letter is written as its position in the 25-letter alphabet without W, plus two (A = 3 ... Z = 27), and the heading itself reads *BEBE*. The signature recalls the 47 / 74 / 4718 ads of the [47 and 2 F. family](<1879-1889 47 and 2 F. family/README.md>), which use another key.

The ads and their scans are in [1879 4747 family](<1879 4747 family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |

### C. H. family

5 ads headed *C. H.*, November 1882 - June 1886, mostly in clear (*Suis bien triste. Pense toujours à vous*), each ending with an enciphered passage written without spaces (*Serai ici journée du dix-sept*; *Je pars*; *Tâchez d'éviter sans refuser*). A Vigenère cipher on the 25-letter alphabet without W with the key *CEAD* (*ECAD* in 1882), the same key as the [V. E. 3](#v-e-3-family) ads of 1889-1892; the writer sometimes drops a step of the key, so two passages are only partly read.

The ads and their scans are in [1882-1886 C. H. family](<1882-1886 C. H. family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Key C (+2) | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b |
| Key E (+4) | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c | d |
| Key A (+0) | a | b | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z |
| Key D (+3) | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c |

### Berthe family

5 ads, 1881-1882, headed *Berami*, *ZZ* and then *5*: a man writing to *Berthe*. A simple substitution of letters by letters that keeps the word breaks; K, W and X do not occur.

The ads and their scans are in [1881-1882 Berthe family](<1881-1882 Berthe family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | L | M | N | O | P | Q | R | S | T | U | V | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | l | k | n | f | h | j | o | p | q | e | x | u | g | i | v | y | c | d | b | s | r | t | z |

### Y7 family

3 ads headed *Y7*, November 1889. A Caesar shift of 11 on the 25-letter alphabet without W; B is also written 3. Almost every word is abbreviated, so the readings are partly uncertain.

The ads and their scans are in [1889 Y7 family](<1889 Y7 family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | l | m / 3 | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c | d | e | f | g | h | i | j | k |

### CHERY family

2 ads headed *Chery*, October-November 1889: a man in Rome (*Suis Rome : désire nouvelles : écris, amie*) and the woman's answer (*je suis affolée, mais je ne peux t'aimer davantage*). The 25-letter alphabet without W is numbered from O (O = 1 ... Z = 11, A = 12 ... N = 25); full stops join the numbers of a word and colons separate the words, with a few letters and words in clear.

The ads and their scans are in [1889 CHERY family](<1889 CHERY family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |

### 222 family

4 ads: 1 headed *J. L. X.*, October 1889 (*Merc[i] ... mill[e] b[aisers] tend[res]*, every word cut short, partly uncertain), 2 headed *222*, October-November 1890 (*Vous ne pouvez comprendre comme je suis malheureux*), and 1 headed *Bob 24*, October 1893 (*Ne pars pas, ville choléra*). Only some words are enciphered in the 1893 ad. The vowels A E I O U become 1 2 3 4 5 and every other letter is replaced by the one before it in the alphabet, the mirror image of the [Lili](#lili-family) key; the printer often set 1 for l, 0 for o and 9 for q.

The ads and their scans are in [1889-1893 222 family](<1889-1893 222 family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 1 | a | b | c | 2 | e | f | g | 3 | i | j | k | l | m | 4 | o (0) | p | q (9) | r | s | 5 | u | v | w | x | y |

### V. E. 3 family

6 ads headed *V. E. 3*, November 1889 - July 1892, arranging meetings and news (*Suis en Italie, absent un mois*; *Lundi, pas avant 6 1/2*). Only some words are enciphered, with a Vigenère cipher on the 25-letter alphabet without W and the key *CEAD* (shifts 2, 4, 0, 3), which starts again at C in each enciphered passage. The [C. H.](#c-h-family) ads of 1882-1886 use the same key.

The ads and their scans are in [1889-1892 V. E. 3 family](<1889-1892 V. E. 3 family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Key C (+2) | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b |
| Key E (+4) | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c | d |
| Key A (+0) | a | b | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z |
| Key D (+3) | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c |

### MI family

4 ads headed *MI*, September-October 1893, that mix code names in clear (*and, Bar, Bean, Cari, Coal, Dra de sam, Bran*) with enciphered words. A to Q are written with the alphabet backwards from r, and R to Z with the digits backwards.

The ads and their scans are in [1893 MI family](<1893 MI family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | r | q | p | o | n | m | l | k | j | i | h | g | f | e | d | c | b | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 |

### Louis family

4 ads: 3 to *Louis*, July-August 1884, from a woman separated from him (*Tant fait souffrir que suis malade ... Abandonnez projet ou je me tue*; *Lettre à Douai*), and 1 to *Léon*, January 1885, in the same tone (*Désespé[rée] p[ar] silence. Oublierais-tu ?*). A reversed alphabet that runs through the digits: A = o, B to K = 9 down to 0, L to W = m down to b, Z = q. One ad is only partly read.

The ads and their scans are in [1884-1885 Louis family](<1884-1885 Louis family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | o | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | m | l | k | j | i | h | g | f | e | d | c | b | q |

### Lili family

3 ads to or from *Lili*, December 1889 - February 1890. The vowels and N become digits and every other letter is replaced by the next letter of the alphabet; many words are abbreviated.

The ads and their scans are in [1889-1890 Lili family](<1889-1890 Lili family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 1 | c | d | e | 2 | g | h | i | 3 | k | l | m | n | 0 | 4 | q | r | s | t | u | 5 | w | x | y | z |

### 25 family

5 ads headed *25.*, September-October 1894, between a husband and wife: *Tous bien, enfants superbes, je t'aime et t'envoie baisers.* A Vigenère cipher with the two-letter key *CD*: the letters are shifted by 2 and 3 alternately along the 25-letter alphabet without W, the alternation running on across words. A few letters are wrong.

The ads and their scans are in [1894 25 family](<1894 25 family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Odd letters (+2) | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b |
| Even letters (+3) | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c |

### NE family

Two ads headed *NE* (July 1894, August 1895), written in three-letter groups. Both decrypt, with no exception, with the 37-shift key of the CRAD ad of 10.9.1896, which Müller's database lists as decrypted by *mh* (the key table was worked out in this repo from mh's reading, see [1878-1896 decrypted by others](<1878-1896 decrypted by others/README.md>)). The NE and CRAD ads are probably one correspondence.

The ads and their scans are in [1894-1895 NE family](<1894-1895 NE family/README.md>).

### 2 family, 1898-1899

5 ads by one writer, July 1898 - February 1899: short, pressing love notes (*Dis-moi ce que tu as. Pourquoi me fais-tu souffrir ?*). Each letter is written as its position in the alphabet plus a constant, and the heading number is the cipher for A: the three ads headed *2.* (July-October 1898) have A = 2 ... Z = 27, the one headed *5.* (September 1898) has A = 5 and the one headed *3.* (February 1899) has A = 3; spaces separate the numbers of a word and colons or full stops separate the words, most of them abbreviated.

The ads and their scans are in [1898-1899 2 family](<1898-1899 2 family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |

### Souci family

Two ads of August-September 1875 from one couple. SOUCI is mostly in clear with a few number words. The ad headed 5 is fully enciphered and written by a man: 'Serai Pari[s] vendredi. Écri[s]. Sui[s] inquiet. … T'aime.' Each letter is a number from a fixed, non-alphabetic table: frequent letters get the numbers 0-9 and the others two-digit numbers. Dots join the numbers of a word and dashes separate words. The writer leaves out silent final letters (écri, sui, pari).

The ads and their scans are in [1875 Souci family](<1875 Souci family/README.md>).

| Plain | A | C | D | E | I | M | N | P | Q | R | S | T | U | V |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 4 | 20 | 24 | 1 | 7 | 2 | 9 | 11 | 17 | 0 | 5 | 8 | 3 | 13 |

(6, 28 and 57 occur but are not resolved; 57 = L would give 'le' / 'Plesier', 6 = O would give 'over', neither confirmed. Letters B F G H J K L O W X Y Z are not attested.)

### Bonjour family

Two ads headed Bonjour, from 6 and 13 February 1876: a love note ('Lundi fenêtre. Mardi ... Tu es ma vie, je baise ...'; 'Baisers partout. Je t'aime toujours'). The vowels A E I O U become 1-5, the consonants B C D F become 6-9 and R S T V become a b c d. Every other consonant (H J L M N ...) is left in clear. Words are abbreviated, and a few words are still unread.

The ads and their scans are in [1876 Bonjour family](<1876 Bonjour family/README.md>).

| Plain | A | B | C | D | E | F | I | O | P (?) | R | S | T | U | V (?) | other letters |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 1 | 6 | 7 | 8 | 2 | 9 | 3 | 4 | e | a | b | c | 5 | d | unchanged |

### 2 S family

Four ads to 2 S., signed P. A. A. (once P. A. B.), July - October 1876. The three of September - October use the same verse as the 24 J ads, but written under the alphabet without W. Key: the La Fontaine verse 'L'absence est le plus grand des maux' written under the alphabet, repeated letters numbered by occurrence. The ad of 6 July has one word written in the same way (*e4slno2sns2* = VENDREDI) with another key text, which has not been identified.

The ads and their scans are in [1876 2 S family](<1876 2 S family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | l | a | b | s | e | n | c | e2 | e3 | s2 | t | l2 | e4 | p | l3 | u | s3 | g | r | a2 | n2 | d | d2 | e5 | s4 |

### 24 J family

Four ads to 24 J., signed 13 O, December 1876 - January 1877. Place names and a few words are enciphered; the rest is in clear. Key: the La Fontaine verse 'L'absence est le plus grand des maux' written under the alphabet, repeated letters numbered by occurrence.

The ads and their scans are in [1876-1877 24 J family](<1876-1877 24 J family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | l | a | b | s | e | n | c | e2 | e3 | s2 | t | l2 | e4 | p | l3 | u | s3 | g | r | a2 | n2 | d | d2 | e5 | s4 | m |

### M. A. family

Four ads to M. A., signed 19 F., June 1877 - April 1878. Only a few words (place names and a phrase) are enciphered; the rest is in clear. Key: the La Fontaine verse 'La cigale ayant chanté tout l'été' written under the alphabet, repeated letters numbered by occurrence.

The ads and their scans are in [1877-1878 M. A. family](<1877-1878 M. A. family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | l | a | c | i | g | a2 | l2 | e | a3 | y | a4 | n | t | c2 | h | a5 | n2 | t2 | e2 | t3 | o | u | t4 | l3 | e3 | t5 |

### R letters family

Three ads headed R. with one or more numbers: R. 4. (November 1877), R, 2, (August 1879) and R. 3, 8, 9, (November 1880). All are written in comma-separated letter groups that are not real word breaks. One substitution of letters by letters reads them: good news and a journey that mentions Portugal (1877); two sea baths, no friends and deadly boredom (1879); wishes, love, kisses and 't'adore' (1880). The key follows no rule that we found and differs in two places between the ads: P is k in 1877 and j in 1879, and x is G in 1877 but X in 1879.

The ads and their scans are in [1877-1880 R letters family](<1877-1880 R letters family/README.md>).

| Plain | A | B | C | D | E | G | H | I | L | M | N | O | P | R | S | T | U | V | X | Y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | s | u | t | r | v | x (1877) | h | i | n | o | l | m | k (1877), j (1879) | a | c | g | b | f | x (1879) | d |

Unread cipher letters: e (1877 and 1880), y (1877), and r in the 1877 ad (r = D in 1879-1880).

### SALAM family

2 ads headed *Salam!*, May-June 1878, in a mix of French and English (*Hier, le rayon ; to-day, absence ! Tenebrosity !*; *C'est une dette !*). The enciphered words are simply written backwards (*Reih* = hier, *tse'c* = c'est, *elioté'd* = d'étoile); clear English words and French abbreviations are mixed in, so some abbreviations stay unread. A third Salam ad, 18780611 (*Xuey* = yeux), is too short to be read and stays unsolved.

The ads and their scans are in [1878 SALAM family](<1878 SALAM family/README.md>).

| Cipher | Reih | el | noyar | ecnecsba | ytis orbénet | Xuey | tse'c | etted | elioté'd |
|---|---|---|---|---|---|---|---|---|---|
| Plain | hier | le | rayon | abscence | tenébrosity | yeux | c'est | dette | d'étoile |

### M. D. G. family

5 ads, June 1878 to May 1879, headed G. P. M., G. D. M. P., M. D. G. and G. D. M. (the same initials in different orders). A man writes to Rose (*Quelle déception, ma Rose aimée*; *Merci petite Rose chérie, navré de te savoir malade*), and the May 1879 ad answers in the feminine (*Navrée ... aime-moi et ne désespère*). In the two 1878 G. ads only one or two words are enciphered (*mon plan du Louvre*, *t'emb. et fais mimi*). It is a variable-length digit code: nine letters are single digits and eight are a digit followed by 0. The printed spaces do not follow the code, so one symbol can be split across a space (`106 0 14` = E C R I).

The ads and their scans are in [1878-1879 M. D. G. family](<1878-1879 M. D. G. family/README.md>).

| Plain | A | C | D | E | F | H | I | L | M | N | O | P | R | S | T | U | V |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 6 | 60 | 30 | 10 | 70 | 80 | 4 | 8 | 40 | 9 | 2 | 90 | 1 | 3 | 5 | 7 | 50 |

B, G, J, K, Q, X, Y and Z do not occur, and the code 20 is not seen. In code order, 1-9 = R O S I T A U L N and 10, 30-90 = E D M V C F H P.

### Gand family

3 ads, December 1878 to January 1879, signed 8471, 4718 and 7184. These are the rotating tags used by the 1879 ads of the 47 and 2 F. family, and the closings are in the same style (*mil. ba. ard.*, compare *ard. b.* in 18790309b), but the key is different. Each letter is written as its position in the 25-letter alphabet without W, plus six (A = 7 ... Z = 31). The numbers run together inside each word. One ad is in English (*All my heart, all my love*). The other two give a place and a day: *Gand vendredi*, *Gand jeudi probable* (Gand = Ghent).

The ads and their scans are in [1878-1879 Gand family](<1878-1879 Gand family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 |

### R family

19 ads, January-October 1879, all signed R. A man (he writes INQUIET, masculine) travels through Cherbourg, Caen, Le Mans, Angers, Nantes, Saint-Brieuc, Rennes, Moulins, Bourges, Tours and Lille. He sets meetings and poste-restante letters with a woman, apparently Marthe (18790727). Each letter becomes a digit code: nine letters are single digits, nine are 0 + a digit and T, U, V are 00 + a digit. Word breaks are kept; town names, the letters h and x, and some numbers are printed in clear.

The ads and their scans are in [1879 R family](<1879 R family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | L | M | N | O | P | Q | R | S | T | U | V | X |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 3 | 5 | 1 | 2 | 9 | 8 | 01 | h (clear) | 7 | 02 | 03 | 04 | 05 | 6 | 06 | 07 | 08 | 09 | 001 | 002 | 003 | x (clear) |

As a grid (row prefix + column digit):

| Prefix | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| (none) | C | D | A | - | B | O | I | F | E |
| 0 | G | J | L | M | N | P | Q | R | S |
| 00 | T | U | V | | | | | | |

K, W, Y and Z are not attested; the single digit 4 never occurs as a letter.

### N. D. J. family

12 ads, June 1879 - November 1883. The first two are headed N. D. J. A couple write to each other in French. He is 'tout à fait fou de ma Dja'. She signs once as 'ta petite fem[me]'. The ads mention letters to Cambrai, 'je t'adore', 'je brûle de te revoir' and 'mille bais[ers]'. The cipher is a polyphonic substitution: only 13 symbols are used, the digits 1-9 and 0 and the letters n, d, j. Seven of them stand for two letters each (1 = E or V, 2 = L or T, 3 = N or H, 6 = U or F, 7 = D or P, 8 = O or J, 9 = B or Q), and the reader picks the letter that makes sense. Commas, spaces and full stops are put in at random and do not mark word breaks.

The ads and their scans are in [1879-1883 N. D. J. family](<1879-1883 N. D. J. family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | n | 9 | 4 | 7 | 1 | 6 | · | 3 (?) | 5 | 8 | · | 2 | d | 3 | 8 | 7 | 9 | 0 | j | 2 | 6 | 1 | · | · | · | · |

| Cipher | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 0 | n | d | j |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain | E, V | L, T | N, H (?) | C | I | U, F | D, P | O, J | B, Q | R | A | M | S |

Use counts in the 12 readings: 1 = E 74 / V 9; 2 = T 32 / L 15; 3 = N 11 / H 1; 6 = U 21 / F 3; 7 = D 25 / P 10; 8 = O 18 / J 18; 9 = B 15 / Q 3; 0 = R 30; n = A 51; d = M 21; j = S 27; 4 = C 9; 5 = I 41. G, K, W, X, Y, Z do not occur.

### L. C. 15 family

14 ads headed *L. C. 15* (one transcribed *L. G. 15*), August 1879 - April 1881: love messages in very short French, with the words run together and cut short (*Vais bien. T'adore. Reçu lettre. Rentre lundi Paris.*). The 1879 writer is a man (*revenu*, *seul*). Each letter is replaced by a digit or a different lower-case letter; one symbol stands for OU (i) and one for EU (1), and S has two symbols (0 and o). Many ads end with *V. b. M. b.* Two ads of 1879-1880 (18791021, 18801010) are only partly read. Six later ads with the same heading (August 1881 - July 1882), in a second key, are listed under [Solved by others](#solved-by-others).

The ads and their scans are in [1879-1882 L. C. 15 family](<1879-1882 L. C. 15 family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | L | M | N | O | P | Q | R | S | T | U | V | X | Z | OU | EU |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 3 | s | h | p | m | 4 | b | r | 7 | u | 2 | y | g | t | 8 | a | 6 | 0, o | 9 | d | 5 | q | n | i | 1 |

### Alice family

Two ads signed *Anbie* (= Alice), 2 and 7 April 1882. Alice writes to Henri that she will always love him and stay faithful, that she has no money, and that she cannot write because an ad costs eight francs a line. The key is a phrase written over the alphabet; it reads *Alice est bien mon gentil …*. A phrase letter that stands for several plain letters gets a superscript 2 or 3 for its second or third occurrence. Only the second ad prints these superscripts.

The ads and their scans are in [1882 Alice family](<1882 Alice family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | a | l | i | c | e | e² | s | t | b | i² | e³ | n | m | o | n² | g | e⁴ | n³ | t² | i³ | l² | ? | ? | ? | o² (?) | ? |

### X. à W. family

Four unsigned ads of October 1882 - March 1883 by one writer (the last is headed 'X. à W. Passe p. r.'), love notes in French. One simple substitution key serves them, with two quirks that had hidden it: the printed word breaks are false (they cut words in the middle), and a doubled cipher letter stands for a single plain letter (aa = V, cc = X). A, E and N have two cipher letters each. In 18830226 the writer exchanged R and S (b = S, t = R): 'Envoie-moi journal piqué, poste rest[ante]. — Je t'adore.' (a pin-pricked newspaper, a 19th-century way to send a hidden message). Three ads are read; in the fourth, 18821030 ('... n'aime au monde que toi'), the first half is still unread, so it stays unsolved.

The ads and their scans are in [1882-1883 X. à W. family](<1882-1883 X. à W. family/README.md>).

| Plain | A | D | E | G | I | M | N | O | P | Q | R | S | T | U | V | X | Y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | c / e | g | s / x | f | r | j | m / u | d | l | o | b | t | h | q | aa | cc | dd (?) |

Doubled cipher letters are one plain letter (aa = V, cc = X, dd = Y?). Cipher i and n are unread; B C F H J K L W Z are not attested. Printed word breaks are false.

### Jane family

2 ads signed Jane, 6 and 8 September 1886. The 6 September ad is a love note (Je t'aime et vis dans ta pensée. Mon cœur saigne et souffre de notre séparation à perpétuité). The 8 September ad follows it: the newspaper is too small for all the kisses, caresses and feelings 'que j'envoie Hôtel de Genève'. Each letter is written as its position in the alphabet counted from A = 0 (B = 1 ... V = 21). The vowels can also be written as any number in a range: A = 25 or 30-39, E = 40-49, I = 50-59, O = 60-69, U = 70-79. Doubled letters are written only once.

The ads and their scans are in [1886 Jane family](<1886 Jane family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 25, 30-39 | 1 | 2 | 3 | 4, 40-49 | 5 | 6 | 7 | 8, 50-59 | 9 | (10) | 11 | 12 | 13 | 14, 60-69 | 15 | 16 | 17 | 18 | 19 | 20, 70-79 | 21 | (22) | (23) | (24) | ? |

(K W X Y do not occur and are inferred from the position rule. Z does not occur: 25 is used for A. 0 is never used.)

### AVRIL family

Love ads headed *AVRIL* (1887-1893), 20 in all. Each number is the position in the alphabet (A=1) of the first letter of one word, so the ads are strings of word initials, with a few short words printed in clear (*Les jours*, *est*, *de*, *que*, *es*, *A*). The system is certain, but initials rarely fix the words: only the 3 ads whose reading is essentially forced are given here (*Les jours s[ont] l[ongs] l[oin] d[e] v[ous]*, *M[on] c[œur] e[st] t[out] à t[oi]*); the other 17 stay unsolved because several sentences fit their initials equally well.

The ads and their scans are in [1887-1893 AVRIL family](<1887-1893 AVRIL family/README.md>).

| Number | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Initial of word | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |

Numbers used in the 20 ads: 1-6, 8-10, 12-14, 16-22 (7, 11, 15, 23-26 never occur).

### FFCC family

2 ads of one writer, May and September 1898, both signed Tds (tendresses) and in the same style (Tjrs trist ss t. / Trist. ss. nouv. de t.): headed 130.68. and FFCC. Most of each ad is in clear, abbreviated; the end is enciphered with a Caesar shift of 5 on the 25-letter alphabet without W. The May ad says that her fears seem vain after seeing the husband today; the September ad gives a place: Rarécourt, Clermont-en-Argonne.

The ads and their scans are in [1898 FFCC family](<1898 FFCC family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c | d | e |

### AIM family

Lover signing R. Y. to A. I. M. (1881-1882): chosen words replaced by page and entry numbers in Napoléon Landais' Petit dictionnaire des dictionnaires français illustré (1860); the other words are in clear. Didier Müller's system 8201 (AIM); this ad has no identifier in his database.

The ads are in [1882 AIM family](<1882 AIM family/README.md>).

| Code | Page | Column | Entry | Word |
|---|---|---|---|---|
| 575A4 | 575 | right | 4 | Vous |
| 15.28 | 15 | left | 28 | Aimer |
| 114A27 | 114 | right | 27 | Cœur |
| 406A9 | 406 | right | 9 | Penser (verb) |
| 46.7 | 46 | left | 7 | Avec |
| 66A2 | 66 | right | 2 | Bonheur |
| 419.5 | 419 | left | 5 | Plaire |
| 543A1 | 543 | right | 1 | Toujours |
| 98 9 | 98 | left | 9 | Chagrin |

### No cipher, flagged for review

⚠ **No cipher.** These ads are not enciphered: the readings expand abbreviations and spellings, they are not decryptions. 18840529 is in Italian abbreviations and 18950110-Loute is in French spelled as it sounds (baby talk). In 18980929-F the words are cut to their consonants or first letters, telegram style (*Vs* = vous, *avz* = avez, *rdzvs* = rendez-vous), with three uncertain tokens. Didier Müller's database does count such readings as decrypted, so they are reported with the others.

The ads are in [1884-1898 no cipher (flagged)](<1884-1898 no cipher (flagged)/README.md>).

**18980929-F — abbreviations, no cipher**

| Printed | Vs | avz | calm. | inq. | mort. | i. | sr. | exct | rdzvs | j. | t a. | 1. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reading | vous | avez | calmé | inquiétude | mortelle | i[rai] / j[e] (?) | s[û]r[ement] / s[e]r[ai] (?) | ex[a]ct (?) | r[en]d[e]z-v[ou]s | j[e] | t'a[ime] (?) | 1 (signature or number) |

### Carta family (Portuguese, 1900)

Two unsigned ads of 26 June and 15 July 1900 written in Portuguese by someone in Paris: 'Nada encontrei. Estou immensamente triste.' and 'Leia carta amanhã no Matin' (read [my] letter tomorrow in Le Matin, the Paris daily that also carried personal ads). The site took the first number of the first ad ('2,') as a heading; it is the N of NADA. Each letter is a number from a fixed table (1-23 = the 23-letter Portuguese alphabet of 1900, A B C D E F G H I J L M N O P Q R S T U V X Z, in an arbitrary order); commas join the letters of a word and spaces separate words (the printer's full stops fall inside words and are not breaks). The CCT annealer converges to this one key in 8/8 Portuguese passes and the Spanish, Italian and English runs reach the same key up to one or two rare symbols; 'immensamente' is the pre-1911 spelling.

The ads are in [1900 Carta family](<1900 Carta family/README.md>).

| Plain | A | C | D | E | H | I | L | M | N | O | R | S | T | U |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 7 | 1 | 15 | 9 | 21 | 4 | 23 | 5 | 2 | 8 | 10 | 13 | 17 | 6 |

Numbers 3, 11, 12, 14, 16, 18, 19, 20, 22 do not occur in the two ads; they must stand for B F G J P Q V X Z (the other nine letters of the 23-letter Portuguese alphabet) in an unknown order.

### Simple keys

63 ads with keys of their own: Caesar shifts (some on the 25-letter alphabet without W), Atbash and variants, vowels or a few letters written as digits, free substitutions, a pair swap, a transposition and words written backwards. The key of each ad is in the table below.

The ads and their scans are in [1876-1900 simple keys](<1876-1900 simple keys/README.md>).

## Ads

| # | Date | Reference | Family | Key | File |
|---|---|---|---|---|---|
| 1 | Jeudi 26.8.1875 | 18750826-Souci | [Souci](#souci-family) | R=0 E=1 M=2 U=3 A=4 S=5 I=7 T=8 N=9 P=11 V=13 Q=17 C=20 D=24 (6, 28, 57 unresolved) (reading partly uncertain) | [Jeudi 26.8.1875 - 18750826-Souci.md](<1875 Souci family/Jeudi 26.8.1875 - 18750826-Souci.md>) |
| 2 | Jeudi 23.9.1875 | 18750923-5 | [Souci](#souci-family) | R=0 E=1 M=2 U=3 A=4 S=5 I=7 T=8 N=9 P=11 V=13 Q=17 C=20 D=24 (6, 28, 57 unresolved) (reading partly uncertain) | [Jeudi 23.9.1875 - 18750923-5.md](<1875 Souci family/Jeudi 23.9.1875 - 18750923-5.md>) |
| 3 | Dimanche 6.2.1876 | 18760206-bonjour | [Bonjour](#bonjour-family) | A E I O U B C D F = 1-9; R S T V = a b c d; P = e (?); other letters unchanged (reading partly uncertain) | [Dimanche 6.2.1876 - 18760206-bonjour.md](<1876 Bonjour family/Dimanche 6.2.1876 - 18760206-bonjour.md>) |
| 4 | Dimanche 13.2.1876 | 18760213-bonjour | [Bonjour](#bonjour-family) | A E I O U B C D F = 1-9; R S T V = a b c d; P = e (?); other letters unchanged (reading partly uncertain) | [Dimanche 13.2.1876 - 18760213-bonjour.md](<1876 Bonjour family/Dimanche 13.2.1876 - 18760213-bonjour.md>) |
| 5 | Jeudi 6.7.1876 | 18760706-2S | [2 S](#2-s-family) | key text under the alphabet, repeated letters numbered; text not identified. Values from this ad: e4=V s=E l=N n=D o2=R s2=I; one enciphered word, *e4slno2sns2* = VENDREDI (probable reading) | [Jeudi 6.7.1876 - 18760706-2S.md](<1876 2 S family/Jeudi 6.7.1876 - 18760706-2S.md>) |
| 6 | Samedi 2.9.1876 | 18760902-Jean | [Simple key](#simple-keys) | DIX key (reply ad 18760907-DIX) with v = S and D, s = G, 5 = Z; word breaks misplaced (probable reading) | [Samedi 2.9.1876 - 18760902-Jean.md](<1876-1900 simple keys/Samedi 2.9.1876 - 18760902-Jean.md>) |
| 7 | Vendredi 15.9.1876 | 18760915-2S | [2 S](#2-s-family) | verse "L'absence est le plus grand des maux" under the 25-letter alphabet without W; repeated letters numbered (e, e2, e3 ...): l=A a=B b=C s=D e=E n=F c=G e2=H e3=I s2=J t=K l2=L e4=M p=N l3=O u=P s3=Q g=R r=S a2=T n2=U d=V d2=X e5=Y s4=Z | [Vendredi 15.9.1876 - 18760915-2S.md](<1876 2 S family/Vendredi 15.9.1876 - 18760915-2S.md>) |
| 8 | Vendredi 6.10.1876 | 18761006-2S | [2 S](#2-s-family) | verse "L'absence est le plus grand des maux" under the 25-letter alphabet without W; repeated letters numbered (e, e2, e3 ...): l=A a=B b=C s=D e=E n=F c=G e2=H e3=I s2=J t=K l2=L e4=M p=N l3=O u=P s3=Q g=R r=S a2=T n2=U d=V d2=X e5=Y s4=Z (reading partly uncertain) | [Vendredi 6.10.1876 - 18761006-2S.md](<1876 2 S family/Vendredi 6.10.1876 - 18761006-2S.md>) |
| 9 | Samedi 7.10.1876 | 18761007-2S | [2 S](#2-s-family) | verse "L'absence est le plus grand des maux" under the 25-letter alphabet without W; repeated letters numbered (e, e2, e3 ...): l=A a=B b=C s=D e=E n=F c=G e2=H e3=I s2=J t=K l2=L e4=M p=N l3=O u=P s3=Q g=R r=S a2=T n2=U d=V d2=X e5=Y s4=Z (reading partly uncertain) | [Samedi 7.10.1876 - 18761007-2S.md](<1876 2 S family/Samedi 7.10.1876 - 18761007-2S.md>) |
| 10 | Mardi 5.12.1876 | 18761205-24J | [24 J](#24-j-family) | verse "L'absence est le plus grand des maux" under a..z (26 letters; W is not used); repeated letters numbered (e, e2, e3 ...): l=A a=B b=C s=D e=E n=F c=G e2=H e3=I s2=J t=K l2=L e4=M p=N l3=O u=P s3=Q g=R r=S a2=T n2=U d=V d2=W e5=X s4=Y m=Z | [Mardi 5.12.1876 - 18761205-24J.md](<1876-1877 24 J family/Mardi 5.12.1876 - 18761205-24J.md>) |
| 11 | Mercredi 20.12.1876 | 18761220-24J | [24 J](#24-j-family) | verse "L'absence est le plus grand des maux" under a..z (26 letters; W is not used); repeated letters numbered (e, e2, e3 ...): l=A a=B b=C s=D e=E n=F c=G e2=H e3=I s2=J t=K l2=L e4=M p=N l3=O u=P s3=Q g=R r=S a2=T n2=U d=V d2=W e5=X s4=Y m=Z | [Mercredi 20.12.1876 - 18761220-24J.md](<1876-1877 24 J family/Mercredi 20.12.1876 - 18761220-24J.md>) |
| 12 | Vendredi 5.1.1877 | 18770105-24J | [24 J](#24-j-family) | verse "L'absence est le plus grand des maux" under a..z (26 letters; W is not used); repeated letters numbered (e, e2, e3 ...): l=A a=B b=C s=D e=E n=F c=G e2=H e3=I s2=J t=K l2=L e4=M p=N l3=O u=P s3=Q g=R r=S a2=T n2=U d=V d2=W e5=X s4=Y m=Z | [Vendredi 5.1.1877 - 18770105-24J.md](<1876-1877 24 J family/Vendredi 5.1.1877 - 18770105-24J.md>) |
| 13 | Mercredi 10.1.1877 | 18770110-24J | [24 J](#24-j-family) | verse "L'absence est le plus grand des maux" under a..z (26 letters; W is not used); repeated letters numbered (e, e2, e3 ...): l=A a=B b=C s=D e=E n=F c=G e2=H e3=I s2=J t=K l2=L e4=M p=N l3=O u=P s3=Q g=R r=S a2=T n2=U d=V d2=W e5=X s4=Y m=Z (reading partly uncertain) | [Mercredi 10.1.1877 - 18770110-24J.md](<1876-1877 24 J family/Mercredi 10.1.1877 - 18770110-24J.md>) |
| 14 | Dimanche 10.6.1877 | 18770610-MA | [M. A.](#m-a-family) | verse "La cigale ayant chanté tout l'été" under a..z (26 letters); repeated letters numbered (e, e2, e3 ...): l=A a=B c=C i=D g=E a2=F l2=G e=H a3=I y=J a4=K n=L t=M c2=N h=O a5=P n2=Q t2=R e2=S t3=T o=U u=V t4=W l3=X e3=Y t5=Z | [Dimanche 10.6.1877 - 18770610-MA.md](<1877-1878 M. A. family/Dimanche 10.6.1877 - 18770610-MA.md>) |
| 15 | Mercredi 20.6.1877 | 18770620-MA | [M. A.](#m-a-family) | verse "La cigale ayant chanté tout l'été" under a..z (26 letters); repeated letters numbered (e, e2, e3 ...): l=A a=B c=C i=D g=E a2=F l2=G e=H a3=I y=J a4=K n=L t=M c2=N h=O a5=P n2=Q t2=R e2=S t3=T o=U u=V t4=W l3=X e3=Y t5=Z | [Mercredi 20.6.1877 - 18770620-MA.md](<1877-1878 M. A. family/Mercredi 20.6.1877 - 18770620-MA.md>) |
| 16 | Jeudi 21.6.1877 | 18770621-LABUNOW | [Simple key](#simple-keys) | Reciprocal letter pairs M-A G-E R-O L-I P-U T-Y (key word = the signature MA-GE-RO-LI-PU-TY), other letters unchanged | [Jeudi 21.6.1877 - 18770621-LABUNOW.md](<1876-1900 simple keys/Jeudi 21.6.1877 - 18770621-LABUNOW.md>) |
| 17 | Dimanche 26.8.1877 | 18770826-MA | [M. A.](#m-a-family) | verse "La cigale ayant chanté tout l'été" under a..z (26 letters); repeated letters numbered (e, e2, e3 ...): l=A a=B c=C i=D g=E a2=F l2=G e=H a3=I y=J a4=K n=L t=M c2=N h=O a5=P n2=Q t2=R e2=S t3=T o=U u=V t4=W l3=X e3=Y t5=Z | [Dimanche 26.8.1877 - 18770826-MA.md](<1877-1878 M. A. family/Dimanche 26.8.1877 - 18770826-MA.md>) |
| 18 | Mardi 28.8.1877 | 18770828-VTAJ | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Mardi 28.8.1877 - 18770828-VTAJ.md](<1877-1879 VTA family/Mardi 28.8.1877 - 18770828-VTAJ.md>) |
| 19 | Samedi 1.9.1877 | 18770901-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Samedi 1.9.1877 - 18770901-VTA.md](<1877-1879 VTA family/Samedi 1.9.1877 - 18770901-VTA.md>) |
| 20 | Vendredi 14.9.1877 | 18770914-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Vendredi 14.9.1877 - 18770914-VTA.md](<1877-1879 VTA family/Vendredi 14.9.1877 - 18770914-VTA.md>) |
| 21 | Mardi 18.9.1877 | 18770918-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Mardi 18.9.1877 - 18770918-VTA.md](<1877-1879 VTA family/Mardi 18.9.1877 - 18770918-VTA.md>) |
| 22 | Jeudi 27.9.1877 | 18770927-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Jeudi 27.9.1877 - 18770927-VTA.md](<1877-1879 VTA family/Jeudi 27.9.1877 - 18770927-VTA.md>) |
| 23 | Mercredi 3.10.1877 | 18771003-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Mercredi 3.10.1877 - 18771003-VTA.md](<1877-1879 VTA family/Mercredi 3.10.1877 - 18771003-VTA.md>) |
| 24 | Jeudi 4.10.1877 | 18771004-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Jeudi 4.10.1877 - 18771004-VTA.md](<1877-1879 VTA family/Jeudi 4.10.1877 - 18771004-VTA.md>) |
| 25 | Mardi 9.10.1877 | 18771009-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Mardi 9.10.1877 - 18771009-VTA.md](<1877-1879 VTA family/Mardi 9.10.1877 - 18771009-VTA.md>) |
| 26 | Vendredi 12.10.1877 | 18771012-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Vendredi 12.10.1877 - 18771012-VTA.md](<1877-1879 VTA family/Vendredi 12.10.1877 - 18771012-VTA.md>) |
| 27 | Mercredi 17.10.1877 | 18771017-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Mercredi 17.10.1877 - 18771017-VTA.md](<1877-1879 VTA family/Mercredi 17.10.1877 - 18771017-VTA.md>) |
| 28 | Samedi 20.10.1877 | 18771020-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Samedi 20.10.1877 - 18771020-VTA.md](<1877-1879 VTA family/Samedi 20.10.1877 - 18771020-VTA.md>) |
| 29 | Mardi 23.10.1877 | 18771023-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Mardi 23.10.1877 - 18771023-VTA.md](<1877-1879 VTA family/Mardi 23.10.1877 - 18771023-VTA.md>) |
| 30 | Mercredi 31.10.1877 | 18771031-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Mercredi 31.10.1877 - 18771031-VTA.md](<1877-1879 VTA family/Mercredi 31.10.1877 - 18771031-VTA.md>) |
| 31 | Mardi 6.11.1877 | 18771106-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Mardi 6.11.1877 - 18771106-VTA.md](<1877-1879 VTA family/Mardi 6.11.1877 - 18771106-VTA.md>) |
| 32 | Jeudi 8.11.1877 | 18771108-R | [R letters](#r-letters-family) | R letters key, 1877 variant: P = k, x = G; cipher letters e, r, y unread (reading partly uncertain) | [Jeudi 8.11.1877 - 18771108-R.md](<1877-1880 R letters family/Jeudi 8.11.1877 - 18771108-R.md>) |
| 33 | Vendredi 9.11.1877 | 18771109-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Vendredi 9.11.1877 - 18771109-VTA.md](<1877-1879 VTA family/Vendredi 9.11.1877 - 18771109-VTA.md>) |
| 34 | Dimanche 11.11.1877 | 18771111-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Dimanche 11.11.1877 - 18771111-VTA.md](<1877-1879 VTA family/Dimanche 11.11.1877 - 18771111-VTA.md>) |
| 35 | Vendredi 7.12.1877 | 18771207-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Vendredi 7.12.1877 - 18771207-VTA.md](<1877-1879 VTA family/Vendredi 7.12.1877 - 18771207-VTA.md>) |
| 36 | Jeudi 20.12.1877 | 18771220-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Jeudi 20.12.1877 - 18771220-VTA.md](<1877-1879 VTA family/Jeudi 20.12.1877 - 18771220-VTA.md>) |
| 37 | Samedi 22.12.1877 | 18771222-VTA | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Samedi 22.12.1877 - 18771222-VTA.md](<1877-1879 VTA family/Samedi 22.12.1877 - 18771222-VTA.md>) |
| 38 | Vendredi 1.2.1878 | 18780201-VESPER | [Simple key](#simple-keys) | Digits 1-9 = L A N D R E C I S (keyword LANDRECIES, the town in the Nord). All other letters are in clear. | [Vendredi 1.2.1878 - 18780201-VESPER.md](<1876-1900 simple keys/Vendredi 1.2.1878 - 18780201-VESPER.md>) |
| 39 | Samedi 23.2.1878 | 18780223-KY | [Simple key](#simple-keys) | A=4, D=0, E=6, I=2, M=8, O=3, U=5 (?). All other letters (P L R Y G V T S) are in clear. (reading partly uncertain) | [Samedi 23.2.1878 - 18780223-KY.md](<1876-1900 simple keys/Samedi 23.2.1878 - 18780223-KY.md>) |
| 40 | Jeudi 18.4.1878 | 18780418-MA | [M. A.](#m-a-family) | verse "La cigale ayant chanté tout l'été" under a..z (26 letters); repeated letters numbered (e, e2, e3 ...): l=A a=B c=C i=D g=E a2=F l2=G e=H a3=I y=J a4=K n=L t=M c2=N h=O a5=P n2=Q t2=R e2=S t3=T o=U u=V t4=W l3=X e3=Y t5=Z | [Jeudi 18.4.1878 - 18780418-MA.md](<1877-1878 M. A. family/Jeudi 18.4.1878 - 18780418-MA.md>) |
| 41 | Samedi 25.5.1878 | 18780525-SALAM | [SALAM](#salam-family) | Each enciphered word written backwards (hier -> Reih, d'étoile -> elioté'd); no substitution (reading partly uncertain) | [Samedi 25.5.1878 - 18780525-SALAM.md](<1878 SALAM family/Samedi 25.5.1878 - 18780525-SALAM.md>) |
| 42 | Samedi 8.6.1878 | 18780608-GPM | [M. D. G.](#m-d-g-family) | 1-9 = R O S I T A U L N; 10 30 40 50 60 70 80 90 = E D M V C F H P (20 and B G J K Q X Y Z not seen). The single digits 1-6 spell ROSITA. | [Samedi 8.6.1878 - 18780608-GPM.md](<1878-1879 M. D. G. family/Samedi 8.6.1878 - 18780608-GPM.md>) |
| 43 | Vendredi 28.6.1878 | 18780628-SALAM | [SALAM](#salam-family) | Each enciphered word written backwards (hier -> Reih, d'étoile -> elioté'd); no substitution (reading partly uncertain) | [Vendredi 28.6.1878 - 18780628-SALAM.md](<1878 SALAM family/Vendredi 28.6.1878 - 18780628-SALAM.md>) |
| 44 | Dimanche 7.7.1878 | 18780707-GDMP | [M. D. G.](#m-d-g-family) | 1-9 = R O S I T A U L N; 10 30 40 50 60 70 80 90 = E D M V C F H P (20 and B G J K Q X Y Z not seen). The single digits 1-6 spell ROSITA. | [Dimanche 7.7.1878 - 18780707-GDMP.md](<1878-1879 M. D. G. family/Dimanche 7.7.1878 - 18780707-GDMP.md>) |
| 45 | Samedi 28.9.1878 | 18780928-MDG | [M. D. G.](#m-d-g-family) | 1-9 = R O S I T A U L N; 10 30 40 50 60 70 80 90 = E D M V C F H P (20 and B G J K Q X Y Z not seen). The single digits 1-6 spell ROSITA. (reading partly uncertain) | [Samedi 28.9.1878 - 18780928-MDG.md](<1878-1879 M. D. G. family/Samedi 28.9.1878 - 18780928-MDG.md>) |
| 46 | Samedi 9.11.1878 | 18781109-MDG | [M. D. G.](#m-d-g-family) | 1-9 = R O S I T A U L N; 10 30 40 50 60 70 80 90 = E D M V C F H P (20 and B G J K Q X Y Z not seen). The single digits 1-6 spell ROSITA. | [Samedi 9.11.1878 - 18781109-MDG.md](<1878-1879 M. D. G. family/Samedi 9.11.1878 - 18781109-MDG.md>) |
| 47 | Samedi 14.12.1878 | 18781214 | [Gand](#gand-family) | A-Z (no W) → 7-31 (position + 6 on the 25-letter alphabet); numbers run together inside words | [Samedi 14.12.1878 - 18781214.md](<1878-1879 Gand family/Samedi 14.12.1878 - 18781214.md>) |
| 48 | Jeudi 26.12.1878 | 18781226-Valentin | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Jeudi 26.12.1878 - 18781226-Valentin.md](<1877-1879 VTA family/Jeudi 26.12.1878 - 18781226-Valentin.md>) |
| 49 | Vendredi 27.12.1878 | 18781227 | [Gand](#gand-family) | A-Z (no W) → 7-31 (position + 6 on the 25-letter alphabet); numbers run together inside words | [Vendredi 27.12.1878 - 18781227.md](<1878-1879 Gand family/Vendredi 27.12.1878 - 18781227.md>) |
| 50 | Mardi 14.1.1879 | 18790114-Valentin | [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Mardi 14.1.1879 - 18790114-Valentin.md](<1877-1879 VTA family/Mardi 14.1.1879 - 18790114-Valentin.md>) |
| 51 | Mercredi 15.1.1879 | 18790115 | [Gand](#gand-family) | A-Z (no W) → 7-31 (position + 6 on the 25-letter alphabet); numbers run together inside words (reading partly uncertain) | [Mercredi 15.1.1879 - 18790115.md](<1878-1879 Gand family/Mercredi 15.1.1879 - 18790115.md>) |
| 52 | Jeudi 23.1.1879 | 18790123-11 | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear (reading partly uncertain) | [Jeudi 23.1.1879 - 18790123-11.md](<1879 R family/Jeudi 23.1.1879 - 18790123-11.md>) |
| 53 | Jeudi 30.1.1879 | 18790130 | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear | [Jeudi 30.1.1879 - 18790130.md](<1879 R family/Jeudi 30.1.1879 - 18790130.md>) |
| 54 | Jeudi 13.2.1879 | 18790213 | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear (reading partly uncertain) | [Jeudi 13.2.1879 - 18790213.md](<1879 R family/Jeudi 13.2.1879 - 18790213.md>) |
| 55 | Jeudi 27.2.1879 | 18790227-9 | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear (reading partly uncertain) | [Jeudi 27.2.1879 - 18790227-9.md](<1879 R family/Jeudi 27.2.1879 - 18790227-9.md>) |
| 56 | Mardi 4.3.1879 | 18790304 | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear | [Mardi 4.3.1879 - 18790304.md](<1879 R family/Mardi 4.3.1879 - 18790304.md>) |
| 57 | Jeudi 6.3.1879 | 18790306 | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear (reading partly uncertain) | [Jeudi 6.3.1879 - 18790306.md](<1879 R family/Jeudi 6.3.1879 - 18790306.md>) |
| 58 | Dimanche 9.3.1879 | 18790309b | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Dimanche 9.3.1879 - 18790309b.md](<1879-1889 47 and 2 F. family/Dimanche 9.3.1879 - 18790309b.md>) |
| 59 | Mardi 11.3.1879 | 18790311a | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear | [Mardi 11.3.1879 - 18790311a.md](<1879 R family/Mardi 11.3.1879 - 18790311a.md>) |
| 60 | Mardi 11.3.1879 | 18790311b | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mardi 11.3.1879 - 18790311b.md](<1879-1889 47 and 2 F. family/Mardi 11.3.1879 - 18790311b.md>) |
| 61 | Jeudi 13.3.1879 | 18790313 | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear | [Jeudi 13.3.1879 - 18790313.md](<1879 R family/Jeudi 13.3.1879 - 18790313.md>) |
| 62 | Mardi 18.3.1879 | 18790318 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Mardi 18.3.1879 - 18790318.md](<1879-1889 47 and 2 F. family/Mardi 18.3.1879 - 18790318.md>) |
| 63 | Jeudi 20.3.1879 | 18790320 | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear | [Jeudi 20.3.1879 - 18790320.md](<1879 R family/Jeudi 20.3.1879 - 18790320.md>) |
| 64 | Vendredi 28.3.1879 | 18790328 | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear | [Vendredi 28.3.1879 - 18790328.md](<1879 R family/Vendredi 28.3.1879 - 18790328.md>) |
| 65 | Dimanche 6.4.1879 | 18790406 | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear | [Dimanche 6.4.1879 - 18790406.md](<1879 R family/Dimanche 6.4.1879 - 18790406.md>) |
| 66 | Jeudi 10.4.1879 | 18790410 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Jeudi 10.4.1879 - 18790410.md](<1879-1889 47 and 2 F. family/Jeudi 10.4.1879 - 18790410.md>) |
| 67 | Jeudi 24.4.1879 | 18790424 | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear | [Jeudi 24.4.1879 - 18790424.md](<1879 R family/Jeudi 24.4.1879 - 18790424.md>) |
| 68 | Vendredi 2.5.1879 | 18790502 | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear | [Vendredi 2.5.1879 - 18790502.md](<1879 R family/Vendredi 2.5.1879 - 18790502.md>) |
| 69 | Samedi 10.5.1879 | 18790510-GDM | [M. D. G.](#m-d-g-family) | 1-9 = R O S I T A U L N; 10 30 40 50 60 70 80 90 = E D M V C F H P (20 and B G J K Q X Y Z not seen). The single digits 1-6 spell ROSITA. (reading partly uncertain) | [Samedi 10.5.1879 - 18790510-GDM.md](<1878-1879 M. D. G. family/Samedi 10.5.1879 - 18790510-GDM.md>) |
| 70 | Vendredi 16.5.1879 | 18790516 | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear | [Vendredi 16.5.1879 - 18790516.md](<1879 R family/Vendredi 16.5.1879 - 18790516.md>) |
| 71 | Mardi 3.6.1879 | 18790603-NDJ | [N. D. J.](#n-d-j-family) | 1 = E/V, 2 = L/T, 3 = N/H, 4 = C, 5 = I, 6 = U/F, 7 = D/P, 8 = O/J, 9 = B/Q, 0 = R, n = A, d = M, j = S (G K W X Y Z unattested); commas/spaces/stops are nulls (reading partly uncertain) | [Mardi 3.6.1879 - 18790603-NDJ.md](<1879-1883 N. D. J. family/Mardi 3.6.1879 - 18790603-NDJ.md>) |
| 72 | Vendredi 6.6.1879 | 18790606-NDJ | [N. D. J.](#n-d-j-family) | 1 = E/V, 2 = L/T, 3 = N/H, 4 = C, 5 = I, 6 = U/F, 7 = D/P, 8 = O/J, 9 = B/Q, 0 = R, n = A, d = M, j = S (G K W X Y Z unattested); commas/spaces/stops are nulls (reading partly uncertain) | [Vendredi 6.6.1879 - 18790606-NDJ.md](<1879-1883 N. D. J. family/Vendredi 6.6.1879 - 18790606-NDJ.md>) |
| 73 | Mercredi 25.6.1879 | 18790625 | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear (reading partly uncertain) | [Mercredi 25.6.1879 - 18790625.md](<1879 R family/Mercredi 25.6.1879 - 18790625.md>) |
| 74 | Dimanche 27.7.1879 | 18790727 | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear | [Dimanche 27.7.1879 - 18790727.md](<1879 R family/Dimanche 27.7.1879 - 18790727.md>) |
| 75 | Vendredi 8.8.1879 | 18790808-LGR | [L. R. G.](#l-r-g-family) | 0-9 = M T I S A N E R O U, other letters unchanged | [Vendredi 8.8.1879 - 18790808-LGR.md](<1879-1882 L. R. G. family/Vendredi 8.8.1879 - 18790808-LGR.md>) |
| 76 | Samedi 9.8.1879 | 18790809-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together | [Samedi 9.8.1879 - 18790809-LC15.md](<1879-1882 L. C. 15 family/Samedi 9.8.1879 - 18790809-LC15.md>) |
| 77 | Dimanche 10.8.1879 | 18790810 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Dimanche 10.8.1879 - 18790810.md](<1879-1889 47 and 2 F. family/Dimanche 10.8.1879 - 18790810.md>) |
| 78 | Mardi 12.8.1879 | 18790812-SigneR | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear | [Mardi 12.8.1879 - 18790812-SigneR.md](<1879 R family/Mardi 12.8.1879 - 18790812-SigneR.md>) |
| 79 | Jeudi 14.8.1879 | 18790814-R | [R letters](#r-letters-family) | R key with P = j, x = X, r = D | [Jeudi 14.8.1879 - 18790814-R.md](<1877-1880 R letters family/Jeudi 14.8.1879 - 18790814-R.md>) |
| 80 | Samedi 16.8.1879 | 18790816-LRG | [L. R. G.](#l-r-g-family) | 0-9 = M T I S A N E R O U, other letters unchanged | [Samedi 16.8.1879 - 18790816-LRG.md](<1879-1882 L. R. G. family/Samedi 16.8.1879 - 18790816-LRG.md>) |
| 81 | Vendredi 29.8.1879 | 18790829-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Vendredi 29.8.1879 - 18790829-LRG.md](<1879-1882 L. R. G. family/Vendredi 29.8.1879 - 18790829-LRG.md>) |
| 82 | Vendredi 29.8.1879 | 18790829-SigneR | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear | [Vendredi 29.8.1879 - 18790829-SigneR.md](<1879 R family/Vendredi 29.8.1879 - 18790829-SigneR.md>) |
| 83 | Mardi 2.9.1879 | 18790902-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Mardi 2.9.1879 - 18790902-LRG.md](<1879-1882 L. R. G. family/Mardi 2.9.1879 - 18790902-LRG.md>) |
| 84 | Lundi 15.9.1879 | 18790915-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Lundi 15.9.1879 - 18790915-LRG.md](<1879-1882 L. R. G. family/Lundi 15.9.1879 - 18790915-LRG.md>) |
| 85 | Lundi 15.9.1879 | 18790915-OR | [Simple key](#simple-keys) | Caesar +9 on the 25-letter alphabet without W (plain = cipher - 9) | [Lundi 15.9.1879 - 18790915-OR.md](<1876-1900 simple keys/Lundi 15.9.1879 - 18790915-OR.md>) |
| 86 | Mercredi 17.9.1879 | 18790917-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together | [Mercredi 17.9.1879 - 18790917-LC15.md](<1879-1882 L. C. 15 family/Mercredi 17.9.1879 - 18790917-LC15.md>) |
| 87 | Mercredi 24.9.1879 | 18790924-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together | [Mercredi 24.9.1879 - 18790924-LC15.md](<1879-1882 L. C. 15 family/Mercredi 24.9.1879 - 18790924-LC15.md>) |
| 88 | Jeudi 25.9.1879 | 18790925-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Jeudi 25.9.1879 - 18790925-LRG.md](<1879-1882 L. R. G. family/Jeudi 25.9.1879 - 18790925-LRG.md>) |
| 89 | Dimanche 5.10.1879 | 18791005-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Dimanche 5.10.1879 - 18791005-LRG.md](<1879-1882 L. R. G. family/Dimanche 5.10.1879 - 18791005-LRG.md>) |
| 90 | Dimanche 5.10.1879 | 18791005-SigneR | [R](#r-family) | 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear | [Dimanche 5.10.1879 - 18791005-SigneR.md](<1879 R family/Dimanche 5.10.1879 - 18791005-SigneR.md>) |
| 91 | Mardi 7.10.1879 | 18791007-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together (reading partly uncertain) | [Mardi 7.10.1879 - 18791007-LC15.md](<1879-1882 L. C. 15 family/Mardi 7.10.1879 - 18791007-LC15.md>) |
| 92 | Mercredi 15.10.1879 | 18791015 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mercredi 15.10.1879 - 18791015.md](<1879-1889 47 and 2 F. family/Mercredi 15.10.1879 - 18791015.md>) |
| 93 | Mercredi 15.10.1879 | 18791015-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together (reading partly uncertain) | [Mercredi 15.10.1879 - 18791015-LC15.md](<1879-1882 L. C. 15 family/Mercredi 15.10.1879 - 18791015-LC15.md>) |
| 94 | Mardi 21.10.1879 | 18791021-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together (reading partly uncertain) | [Mardi 21.10.1879 - 18791021-LC15.md](<1879-1882 L. C. 15 family/Mardi 21.10.1879 - 18791021-LC15.md>) |
| 95 | Mardi 25.11.1879 | 18791125-4747 | [4747](#4747-family) | A=3 B=4 C=5 ... V=24 X=25 Y=26 Z=27 (alphabet without W, position + 2) | [Mardi 25.11.1879 - 18791125-4747.md](<1879 4747 family/Mardi 25.11.1879 - 18791125-4747.md>) |
| 96 | Mercredi 3.12.1879 | 18791203 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mercredi 3.12.1879 - 18791203.md](<1879-1889 47 and 2 F. family/Mercredi 3.12.1879 - 18791203.md>) |
| 97 | Mercredi 10.12.1879 | 18791210-4747 | [4747](#4747-family) | A=3 B=4 C=5 ... V=24 X=25 Y=26 Z=27 (alphabet without W, position + 2) | [Mercredi 10.12.1879 - 18791210-4747.md](<1879 4747 family/Mercredi 10.12.1879 - 18791210-4747.md>) |
| 98 | Vendredi 19.12.1879 | 18791219-4747 | [4747](#4747-family) | A=3 B=4 C=5 ... V=24 X=25 Y=26 Z=27 (alphabet without W, position + 2) | [Vendredi 19.12.1879 - 18791219-4747.md](<1879 4747 family/Vendredi 19.12.1879 - 18791219-4747.md>) |
| 99 | Mardi 30.12.1879 | 18791230-4 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mardi 30.12.1879 - 18791230-4.md](<1879-1889 47 and 2 F. family/Mardi 30.12.1879 - 18791230-4.md>) |
| 100 | Dimanche 29.2.1880 | 18800229 | [Simple key](#simple-keys) | 18800229: A=5 B=z C=2 E=1 G=3 H=v I=7 (v in BIENTOT) M=s N=0 O=8 R=h T=9 U=d V=i (reading partly uncertain) | [Dimanche 29.2.1880 - 18800229.md](<1876-1900 simple keys/Dimanche 29.2.1880 - 18800229.md>) |
| 101 | Lundi 22.3.1880 | 18800322 | [N. D. J.](#n-d-j-family) | 1 = E/V, 2 = L/T, 3 = N/H, 4 = C, 5 = I, 6 = U/F, 7 = D/P, 8 = O/J, 9 = B/Q, 0 = R, n = A, d = M, j = S (G K W X Y Z unattested); commas/spaces/stops are nulls (reading partly uncertain) | [Lundi 22.3.1880 - 18800322.md](<1879-1883 N. D. J. family/Lundi 22.3.1880 - 18800322.md>) |
| 102 | Lundi 5.7.1880 | 18800705-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Lundi 5.7.1880 - 18800705-LRG.md](<1879-1882 L. R. G. family/Lundi 5.7.1880 - 18800705-LRG.md>) |
| 103 | Samedi 7.8.1880 | 18800807-7 | [Simple key](#simple-keys) | Müller's system 2309 *7*: A-M = 8, 10 ... 32 (even), N-V = 31, 29 ... 15 (odd, counting down); 15 = V is blank in his table; every letter of the ad enciphered | [Samedi 7.8.1880 - 18800807-7.md](<1876-1900 simple keys/Samedi 7.8.1880 - 18800807-7.md>) |
| 104 | Samedi 28.8.1880 | 18800828-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together (reading partly uncertain) | [Samedi 28.8.1880 - 18800828-LC15.md](<1879-1882 L. C. 15 family/Samedi 28.8.1880 - 18800828-LC15.md>) |
| 105 | Dimanche 5.9.1880 | 18800905-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together (reading partly uncertain) | [Dimanche 5.9.1880 - 18800905-LC15.md](<1879-1882 L. C. 15 family/Dimanche 5.9.1880 - 18800905-LC15.md>) |
| 106 | Dimanche 12.9.1880 | 18800912-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together (reading partly uncertain) | [Dimanche 12.9.1880 - 18800912-LC15.md](<1879-1882 L. C. 15 family/Dimanche 12.9.1880 - 18800912-LC15.md>) |
| 107 | Dimanche 19.9.1880 | 18800919-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together (reading partly uncertain) | [Dimanche 19.9.1880 - 18800919-LC15.md](<1879-1882 L. C. 15 family/Dimanche 19.9.1880 - 18800919-LC15.md>) |
| 108 | Dimanche 26.9.1880 | 18800926-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together (reading partly uncertain) | [Dimanche 26.9.1880 - 18800926-LC15.md](<1879-1882 L. C. 15 family/Dimanche 26.9.1880 - 18800926-LC15.md>) |
| 109 | Dimanche 3.10.1880 | 18801003-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together | [Dimanche 3.10.1880 - 18801003-LC15.md](<1879-1882 L. C. 15 family/Dimanche 3.10.1880 - 18801003-LC15.md>) |
| 110 | Dimanche 10.10.1880 | 18801010-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together (reading partly uncertain) | [Dimanche 10.10.1880 - 18801010-LC15.md](<1879-1882 L. C. 15 family/Dimanche 10.10.1880 - 18801010-LC15.md>) |
| 111 | Samedi 16.10.1880 | 18801016-J | [Simple key](#simple-keys) | A=t C=b E=v F=d H=f I=g J=x M=j N=k O=l P=z R=n S=o T=p U=q V=w (cipher a-s run through the alphabet without A E J P V Y Z) | [Samedi 16.10.1880 - 18801016-J.md](<1876-1900 simple keys/Samedi 16.10.1880 - 18801016-J.md>) |
| 112 | Mardi 19.10.1880 | 18801019-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together (reading partly uncertain) | [Mardi 19.10.1880 - 18801019-LC15.md](<1879-1882 L. C. 15 family/Mardi 19.10.1880 - 18801019-LC15.md>) |
| 113 | Mardi 26.10.1880 | 18801026-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together (reading partly uncertain) | [Mardi 26.10.1880 - 18801026-LC15.md](<1879-1882 L. C. 15 family/Mardi 26.10.1880 - 18801026-LC15.md>) |
| 114 | Vendredi 5.11.1880 | 18801105-R | [R letters](#r-letters-family) | R key with r = D (reading partly uncertain) | [Vendredi 5.11.1880 - 18801105-R.md](<1877-1880 R letters family/Vendredi 5.11.1880 - 18801105-R.md>) |
| 115 | Jeudi 25.11.1880 | 18801125-7 | [Simple key](#simple-keys) | Atbash on the 25-letter alphabet without W (reading partly uncertain) | [Jeudi 25.11.1880 - 18801125-7.md](<1876-1900 simple keys/Jeudi 25.11.1880 - 18801125-7.md>) |
| 116 | Vendredi 3.12.1880 | 18801203-EFGH | [Simple key](#simple-keys) | Atbash on 25-letter alphabet without W | [Vendredi 3.12.1880 - 18801203-EFGH.md](<1876-1900 simple keys/Vendredi 3.12.1880 - 18801203-EFGH.md>) |
| 117 | Mercredi 2.2.1881 | 18810202 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mercredi 2.2.1881 - 18810202.md](<1879-1889 47 and 2 F. family/Mercredi 2.2.1881 - 18810202.md>) |
| 118 | Jeudi 14.4.1881 | 18810414 | [N. D. J.](#n-d-j-family) | 1 = E/V, 2 = L/T, 3 = N/H, 4 = C, 5 = I, 6 = U/F, 7 = D/P, 8 = O/J, 9 = B/Q, 0 = R, n = A, d = M, j = S (G K W X Y Z unattested); commas/spaces/stops are nulls | [Jeudi 14.4.1881 - 18810414.md](<1879-1883 N. D. J. family/Jeudi 14.4.1881 - 18810414.md>) |
| 119 | Dimanche 24.4.1881 | 18810424 | [N. D. J.](#n-d-j-family) | 1 = E/V, 2 = L/T, 3 = N/H, 4 = C, 5 = I, 6 = U/F, 7 = D/P, 8 = O/J, 9 = B/Q, 0 = R, n = A, d = M, j = S (G K W X Y Z unattested); commas/spaces/stops are nulls (reading partly uncertain) | [Dimanche 24.4.1881 - 18810424.md](<1879-1883 N. D. J. family/Dimanche 24.4.1881 - 18810424.md>) |
| 120 | Dimanche 24.4.1881 | 18810424-LC15 | [L. C. 15](#l-c-15-family) | A-Z → 3 s h p m 4 b r 7 u · 2 y g t 8 a 6 0/o 9 d 5 · q · n (K W Y not seen), OU = i, EU = 1; words run together (reading partly uncertain) | [Dimanche 24.4.1881 - 18810424-LC15.md](<1879-1882 L. C. 15 family/Dimanche 24.4.1881 - 18810424-LC15.md>) |
| 121 | Mardi 17.5.1881 | 18810517 | [One writer](#one-writer-1881-1887) | A-Z → 7 1 3 4 6 2 a m 5 n d 0 8 c r b s e t f p j h l g k; 1881 variant: O also 9 / l, U = i (reading partly uncertain) | [Mardi 17.5.1881 - 18810517.md](<1881-1887 one writer/Mardi 17.5.1881 - 18810517.md>) |
| 122 | Mardi 7.6.1881 | 18810607-8 | [One writer](#one-writer-1881-1887) | A-Z → 7 1 3 4 6 2 a m 5 n d 0 8 c r b s e t f p j h l g k; 1881 variant: O also 9 / l, U = i (reading partly uncertain) | [Mardi 7.6.1881 - 18810607-8.md](<1881-1887 one writer/Mardi 7.6.1881 - 18810607-8.md>) |
| 123 | Jeudi 9.6.1881 | 18810609-8 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) | [Jeudi 9.6.1881 - 18810609-8.md](<1881-1887 one writer/Jeudi 9.6.1881 - 18810609-8.md>) |
| 124 | Samedi 18.6.1881 | 18810618-83 | [Simple key](#simple-keys) | A=8 B=0 C=7 D=2 E=4 F=1 G=6 I=3 L=5 M=b N=c O=g P=d R=e S=f T=h U=x | [Samedi 18.6.1881 - 18810618-83.md](<1876-1900 simple keys/Samedi 18.6.1881 - 18810618-83.md>) |
| 125 | Vendredi 1.7.1881 | 18810701-ANONYME | [Simple key](#simple-keys) | A=r C=n D=t E=l G=v I=d J=x L=s M=p N=e O=i P=b R=h S=a T=g U=j V=k (reading partly uncertain) | [Vendredi 1.7.1881 - 18810701-ANONYME.md](<1876-1900 simple keys/Vendredi 1.7.1881 - 18810701-ANONYME.md>) |
| 126 | Vendredi 29.7.1881 | 18810729-TELLY | [Simple key](#simple-keys) | Alternate letters from both ends: plain = c1 c67 c2 c66 ... c34 | [Vendredi 29.7.1881 - 18810729-TELLY.md](<1876-1900 simple keys/Vendredi 29.7.1881 - 18810729-TELLY.md>) |
| 127 | Dimanche 31.7.1881 | 18810731-LB48 | [Simple key](#simple-keys) | Atbash | [Dimanche 31.7.1881 - 18810731-LB48.md](<1876-1900 simple keys/Dimanche 31.7.1881 - 18810731-LB48.md>) |
| 128 | Jeudi 18.8.1881 | 18810818 | [Simple key](#simple-keys) | A E I O U = 1 2 3 4 5, M N R = 7 8 9, other letters in clear | [Jeudi 18.8.1881 - 18810818.md](<1876-1900 simple keys/Jeudi 18.8.1881 - 18810818.md>) |
| 129 | Samedi 24.9.1881 | 18810924-7 | [Simple key](#simple-keys) | Müller's system 2309 *7*: A-M = 8, 10 ... 32 (even), N-V = 31, 29 ... 15 (odd, counting down); 15 = V is blank in his table; one enciphered word, m 29.23.19.16 = MORTE, the rest clear abbreviations (expansion partly uncertain) | [Samedi 24.9.1881 - 18810924-7.md](<1876-1900 simple keys/Samedi 24.9.1881 - 18810924-7.md>) |
| 130 | Vendredi 7.10.1881 | 18811007 | [Simple key](#simple-keys) | Reciprocal pairs A-D B-C E-L I-J O-Q U-V Y-Z (Müller's system *ARISTE*), each word written backwards (probable reading) | [Vendredi 7.10.1881 - 18811007.md](<1876-1900 simple keys/Vendredi 7.10.1881 - 18811007.md>) |
| 131 | Mercredi 12.10.1881 | 18811012 | [Berthe](#berthe-family) | A-Z = l k n f h j o p q e ? x u g i v y c d b s r ? ? t z (K, W, X not used) | [Mercredi 12.10.1881 - 18811012.md](<1881-1882 Berthe family/Mercredi 12.10.1881 - 18811012.md>) |
| 132 | Dimanche 16.10.1881 | 18811016-J | [Simple key](#simple-keys) | Atbash on the 25-letter alphabet without W | [Dimanche 16.10.1881 - 18811016-J.md](<1876-1900 simple keys/Dimanche 16.10.1881 - 18811016-J.md>) |
| 133 | Lundi 7.11.1881 | 18811107 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Lundi 7.11.1881 - 18811107.md](<1879-1889 47 and 2 F. family/Lundi 7.11.1881 - 18811107.md>) |
| 134 | Samedi 19.11.1881 | 18811119-ZZ | [Berthe](#berthe-family) | A-Z = l k n f h j o p q e ? x u g i v y c d b s r ? ? t z (K, W, X not used) (reading partly uncertain) | [Samedi 19.11.1881 - 18811119-ZZ.md](<1881-1882 Berthe family/Samedi 19.11.1881 - 18811119-ZZ.md>) |
| 135 | Samedi 7.1.1882 | 18820107 | [AIM](#aim-family) | Landais 1860 (archive.org bub_gb_nST0CrtfIkEC): page.n left column, pageAn right column, n = bold headword count | [Samedi 7.1.1882 - 18820107.md](<1882 AIM family/Samedi 7.1.1882 - 18820107.md>) |
| 136 | Samedi 11.2.1882 | 18820211 | [N. D. J.](#n-d-j-family) | 1 = E/V, 2 = L/T, 3 = N/H, 4 = C, 5 = I, 6 = U/F, 7 = D/P, 8 = O/J, 9 = B/Q, 0 = R, n = A, d = M, j = S (G K W X Y Z unattested); commas/spaces/stops are nulls | [Samedi 11.2.1882 - 18820211.md](<1879-1883 N. D. J. family/Samedi 11.2.1882 - 18820211.md>) |
| 137 | Jeudi 9.3.1882 | 18820309-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) (reading partly uncertain) | [Jeudi 9.3.1882 - 18820309-7.md](<1881-1887 one writer/Jeudi 9.3.1882 - 18820309-7.md>) |
| 138 | Samedi 11.3.1882 | 18820311-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) | [Samedi 11.3.1882 - 18820311-7.md](<1881-1887 one writer/Samedi 11.3.1882 - 18820311-7.md>) |
| 139 | Dimanche 2.4.1882 | 18820402 | [Alice](#alice-family) | A-U → a l i c e e² s t b i² e³ n m o n² g e⁴ n³ t² i³ l² (phrase 'Alice est bien mon gentil …'); Y = o² (inferred); V, W, X, Z unknown (reading partly uncertain) | [Dimanche 2.4.1882 - 18820402.md](<1882 Alice family/Dimanche 2.4.1882 - 18820402.md>) |
| 140 | Mercredi 5.4.1882 | 18820405 | [N. D. J.](#n-d-j-family) | 1 = E/V, 2 = L/T, 3 = N/H, 4 = C, 5 = I, 6 = U/F, 7 = D/P, 8 = O/J, 9 = B/Q, 0 = R, n = A, d = M, j = S (G K W X Y Z unattested); commas/spaces/stops are nulls | [Mercredi 5.4.1882 - 18820405.md](<1879-1883 N. D. J. family/Mercredi 5.4.1882 - 18820405.md>) |
| 141 | Jeudi 6.4.1882 | 18820406 | [Simple key](#simple-keys) | Atbash on the 25-letter alphabet without W (reading partly uncertain) | [Jeudi 6.4.1882 - 18820406.md](<1876-1900 simple keys/Jeudi 6.4.1882 - 18820406.md>) |
| 142 | Vendredi 7.4.1882 | 18820407-2 | [N. D. J.](#n-d-j-family) | 1 = E/V, 2 = L/T, 3 = N/H, 4 = C, 5 = I, 6 = U/F, 7 = D/P, 8 = O/J, 9 = B/Q, 0 = R, n = A, d = M, j = S (G K W X Y Z unattested); commas/spaces/stops are nulls (reading partly uncertain) | [Vendredi 7.4.1882 - 18820407-2.md](<1879-1883 N. D. J. family/Vendredi 7.4.1882 - 18820407-2.md>) |
| 143 | Vendredi 7.4.1882 | 18820407-G | [Alice](#alice-family) | A-U → a l i c e e² s t b i² e³ n m o n² g e⁴ n³ t² i³ l² (phrase 'Alice est bien mon gentil …'); Y = o² (inferred); V, W, X, Z unknown | [Vendredi 7.4.1882 - 18820407-G.md](<1882 Alice family/Vendredi 7.4.1882 - 18820407-G.md>) |
| 144 | Jeudi 13.4.1882 | 18820413 | [Simple key](#simple-keys) | Atbash on the 25-letter alphabet without W | [Jeudi 13.4.1882 - 18820413.md](<1876-1900 simple keys/Jeudi 13.4.1882 - 18820413.md>) |
| 145 | Samedi 15.4.1882 | 18820415 | [N. D. J.](#n-d-j-family) | 1 = E/V, 2 = L/T, 3 = N/H, 4 = C, 5 = I, 6 = U/F, 7 = D/P, 8 = O/J, 9 = B/Q, 0 = R, n = A, d = M, j = S (G K W X Y Z unattested); commas/spaces/stops are nulls | [Samedi 15.4.1882 - 18820415.md](<1879-1883 N. D. J. family/Samedi 15.4.1882 - 18820415.md>) |
| 146 | Mardi 18.4.1882 | 18820418 | [Simple key](#simple-keys) | Atbash on the 25-letter alphabet without W (reading partly uncertain) | [Mardi 18.4.1882 - 18820418.md](<1876-1900 simple keys/Mardi 18.4.1882 - 18820418.md>) |
| 147 | Samedi 6.5.1882 | 18820506-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) (reading partly uncertain) | [Samedi 6.5.1882 - 18820506-7.md](<1881-1887 one writer/Samedi 6.5.1882 - 18820506-7.md>) |
| 148 | Samedi 20.5.1882 | 18820520 | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Samedi 20.5.1882 - 18820520.md](<1882-1886 B family/Samedi 20.5.1882 - 18820520.md>) |
| 149 | Jeudi 1.6.1882 | 18820601-5 | [Berthe](#berthe-family) | A-Z = l k n f h j o p q e ? x u g i v y c d b s r ? ? t z (K, W, X not used) (reading partly uncertain) | [Jeudi 1.6.1882 - 18820601-5.md](<1881-1882 Berthe family/Jeudi 1.6.1882 - 18820601-5.md>) |
| 150 | Dimanche 4.6.1882 | 18820604-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Dimanche 4.6.1882 - 18820604-B.md](<1882-1886 B family/Dimanche 4.6.1882 - 18820604-B.md>) |
| 151 | Mardi 13.6.1882 | 18820613-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) | [Mardi 13.6.1882 - 18820613-7.md](<1881-1887 one writer/Mardi 13.6.1882 - 18820613-7.md>) |
| 152 | Jeudi 15.6.1882 | 18820615-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) (reading partly uncertain) | [Jeudi 15.6.1882 - 18820615-7.md](<1881-1887 one writer/Jeudi 15.6.1882 - 18820615-7.md>) |
| 153 | Samedi 1.7.1882 | 18820701-5 | [Berthe](#berthe-family) | A-Z = l k n f h j o p q e ? x u g i v y c d b s r ? ? t z (K, W, X not used) | [Samedi 1.7.1882 - 18820701-5.md](<1881-1882 Berthe family/Samedi 1.7.1882 - 18820701-5.md>) |
| 154 | Samedi 8.7.1882 | 18820708-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Samedi 8.7.1882 - 18820708-B.md](<1882-1886 B family/Samedi 8.7.1882 - 18820708-B.md>) |
| 155 | Vendredi 14.7.1882 | 18820714-M | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R U O, other letters unchanged | [Vendredi 14.7.1882 - 18820714-M.md](<1879-1882 L. R. G. family/Vendredi 14.7.1882 - 18820714-M.md>) |
| 156 | Mardi 18.7.1882 | 18820718 | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R U O, other letters unchanged | [Mardi 18.7.1882 - 18820718.md](<1879-1882 L. R. G. family/Mardi 18.7.1882 - 18820718.md>) |
| 157 | Samedi 22.7.1882 | 18820722 | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R U O, other letters unchanged | [Samedi 22.7.1882 - 18820722.md](<1879-1882 L. R. G. family/Samedi 22.7.1882 - 18820722.md>) |
| 158 | Samedi 12.8.1882 | 18820812 | [N. D. J.](#n-d-j-family) | 1 = E/V, 2 = L/T, 3 = N/H, 4 = C, 5 = I, 6 = U/F, 7 = D/P, 8 = O/J, 9 = B/Q, 0 = R, n = A, d = M, j = S (G K W X Y Z unattested); commas/spaces/stops are nulls (reading partly uncertain) | [Samedi 12.8.1882 - 18820812.md](<1879-1883 N. D. J. family/Samedi 12.8.1882 - 18820812.md>) |
| 159 | Mardi 22.8.1882 | 18820822-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Mardi 22.8.1882 - 18820822-B.md](<1882-1886 B family/Mardi 22.8.1882 - 18820822-B.md>) |
| 160 | Vendredi 8.9.1882 | 18820908-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Vendredi 8.9.1882 - 18820908-B.md](<1882-1886 B family/Vendredi 8.9.1882 - 18820908-B.md>) |
| 161 | Lundi 23.10.1882 | 18821023 | [X. à W.](#x-à-w-family) | cipher → plain: b R, c A, d O, e A, f G, g D, h T, j M, l P, m N, o Q, q U, r I, s E, t S, u N, x E, aa V, cc X, dd Y(?); i, n unread (reading partly uncertain) | [Lundi 23.10.1882 - 18821023.md](<1882-1883 X. à W. family/Lundi 23.10.1882 - 18821023.md>) |
| 162 | Samedi 11.11.1882 | 18821111-CH | [C. H.](#c-h-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3; ECAD in 1882) on the 25-letter alphabet without W | [Samedi 11.11.1882 - 18821111-CH.md](<1882-1886 C. H. family/Samedi 11.11.1882 - 18821111-CH.md>) |
| 163 | Dimanche 24.12.1882 | 18821224-5 | [Berthe](#berthe-family) | A-Z = l k n f h j o p q e ? x u g i v y c d b s r ? ? t z (K, W, X not used) | [Dimanche 24.12.1882 - 18821224-5.md](<1881-1882 Berthe family/Dimanche 24.12.1882 - 18821224-5.md>) |
| 164 | Lundi 1.1.1883 | 18830101-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Lundi 1.1.1883 - 18830101-B.md](<1882-1886 B family/Lundi 1.1.1883 - 18830101-B.md>) |
| 165 | Vendredi 19.1.1883 | 18830119-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Vendredi 19.1.1883 - 18830119-B.md](<1882-1886 B family/Vendredi 19.1.1883 - 18830119-B.md>) |
| 166 | Mardi 20.2.1883 | 18830220-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 20.2.1883 - 18830220-7.md](<1881-1887 one writer/Mardi 20.2.1883 - 18830220-7.md>) |
| 167 | Samedi 24.2.1883 | 18830224-8 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 24.2.1883 - 18830224-8.md](<1881-1887 one writer/Samedi 24.2.1883 - 18830224-8.md>) |
| 168 | Dimanche 25.2.1883 | 18830225-YOU | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 25.2.1883 - 18830225-YOU.md](<1881-1887 one writer/Dimanche 25.2.1883 - 18830225-YOU.md>) |
| 169 | Lundi 26.2.1883 | 18830226 | [X. à W.](#x-à-w-family) | the X. à W. key with R and S exchanged in this ad (b = S, t = R), plus i = J, n = L; j = M in the text but J in the signature (reading partly uncertain) | [Lundi 26.2.1883 - 18830226.md](<1882-1883 X. à W. family/Lundi 26.2.1883 - 18830226.md>) |
| 170 | Mercredi 28.2.1883 | 18830228-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 28.2.1883 - 18830228-7.md](<1881-1887 one writer/Mercredi 28.2.1883 - 18830228-7.md>) |
| 171 | Jeudi 1.3.1883 | 18830301-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 1.3.1883 - 18830301-7.md](<1881-1887 one writer/Jeudi 1.3.1883 - 18830301-7.md>) |
| 172 | Dimanche 4.3.1883 | 18830304-X | [X. à W.](#x-à-w-family) | cipher → plain: b R, c A, d O, e A, f G, g D, h T, j M, l P, m N, o Q, q U, r I, s E, t S, u N, x E, aa V, cc X, dd Y(?); i, n unread (reading partly uncertain) | [Dimanche 4.3.1883 - 18830304-X.md](<1882-1883 X. à W. family/Dimanche 4.3.1883 - 18830304-X.md>) |
| 173 | Mardi 27.3.1883 | 18830327 | [N. D. J.](#n-d-j-family) | 1 = E/V, 2 = L/T, 3 = N/H, 4 = C, 5 = I, 6 = U/F, 7 = D/P, 8 = O/J, 9 = B/Q, 0 = R, n = A, d = M, j = S (G K W X Y Z unattested); commas/spaces/stops are nulls (reading partly uncertain) | [Mardi 27.3.1883 - 18830327.md](<1879-1883 N. D. J. family/Mardi 27.3.1883 - 18830327.md>) |
| 174 | Vendredi 1.6.1883 | 18830601-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 1.6.1883 - 18830601-7.md](<1881-1887 one writer/Vendredi 1.6.1883 - 18830601-7.md>) |
| 175 | Dimanche 3.6.1883 | 18830603-8 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 3.6.1883 - 18830603-8.md](<1881-1887 one writer/Dimanche 3.6.1883 - 18830603-8.md>) |
| 176 | Mardi 5.6.1883 | 18830605-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 5.6.1883 - 18830605-7.md](<1881-1887 one writer/Mardi 5.6.1883 - 18830605-7.md>) |
| 177 | Jeudi 7.6.1883 | 18830607-8 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 7.6.1883 - 18830607-8.md](<1881-1887 one writer/Jeudi 7.6.1883 - 18830607-8.md>) |
| 178 | Mardi 12.6.1883 | 18830612-5 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 12.6.1883 - 18830612-5.md](<1881-1887 one writer/Mardi 12.6.1883 - 18830612-5.md>) |
| 179 | Vendredi 20.7.1883 | 18830720-GIVE | [Simple key](#simple-keys) | Caesar on the 25-letter alphabet without W: +1 on the odd 5-letter groups, +2 on the even groups (digits not enciphered) (reading partly uncertain) | [Vendredi 20.7.1883 - 18830720-GIVE.md](<1876-1900 simple keys/Vendredi 20.7.1883 - 18830720-GIVE.md>) |
| 180 | Mercredi 25.7.1883 | 18830725 | [Simple key](#simple-keys) | Caesar +4 on the 25-letter alphabet without W (reading partly uncertain) | [Mercredi 25.7.1883 - 18830725.md](<1876-1900 simple keys/Mercredi 25.7.1883 - 18830725.md>) |
| 181 | Jeudi 15.11.1883 | 18831115 | [N. D. J.](#n-d-j-family) | 1 = E/V, 2 = L/T, 3 = N/H, 4 = C, 5 = I, 6 = U/F, 7 = D/P, 8 = O/J, 9 = B/Q, 0 = R, n = A, d = M, j = S (G K W X Y Z unattested); commas/spaces/stops are nulls (reading partly uncertain) | [Jeudi 15.11.1883 - 18831115.md](<1879-1883 N. D. J. family/Jeudi 15.11.1883 - 18831115.md>) |
| 182 | Dimanche 25.11.1883 | 18831125-J | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 25.11.1883 - 18831125-J.md](<1881-1887 one writer/Dimanche 25.11.1883 - 18831125-J.md>) |
| 183 | Mardi 27.11.1883 | 18831127-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 27.11.1883 - 18831127-A.md](<1881-1887 one writer/Mardi 27.11.1883 - 18831127-A.md>) |
| 184 | Jeudi 29.11.1883 | 18831129-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 29.11.1883 - 18831129-R.md](<1881-1887 one writer/Jeudi 29.11.1883 - 18831129-R.md>) |
| 185 | Vendredi 30.11.1883 | 18831130-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 30.11.1883 - 18831130-D.md](<1881-1887 one writer/Vendredi 30.11.1883 - 18831130-D.md>) |
| 186 | Samedi 1.12.1883 | 18831201-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 1.12.1883 - 18831201-I.md](<1881-1887 one writer/Samedi 1.12.1883 - 18831201-I.md>) |
| 187 | Lundi 3.12.1883 | 18831203-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 3.12.1883 - 18831203-N.md](<1881-1887 one writer/Lundi 3.12.1883 - 18831203-N.md>) |
| 188 | Mardi 4.12.1883 | 18831204-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 4.12.1883 - 18831204-D.md](<1881-1887 one writer/Mardi 4.12.1883 - 18831204-D.md>) |
| 189 | Mercredi 26.12.1883 | 18831226-J | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 26.12.1883 - 18831226-J.md](<1881-1887 one writer/Mercredi 26.12.1883 - 18831226-J.md>) |
| 190 | Vendredi 28.12.1883 | 18831228-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 28.12.1883 - 18831228-A.md](<1881-1887 one writer/Vendredi 28.12.1883 - 18831228-A.md>) |
| 191 | Dimanche 30.12.1883 | 18831230-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 30.12.1883 - 18831230-R.md](<1881-1887 one writer/Dimanche 30.12.1883 - 18831230-R.md>) |
| 192 | Mardi 1.1.1884 | 18840101-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Mardi 1.1.1884 - 18840101-B.md](<1882-1886 B family/Mardi 1.1.1884 - 18840101-B.md>) |
| 193 | Samedi 5.1.1884 | 18840105-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 5.1.1884 - 18840105-D.md](<1881-1887 one writer/Samedi 5.1.1884 - 18840105-D.md>) |
| 194 | Mardi 8.1.1884 | 18840108-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 8.1.1884 - 18840108-I.md](<1881-1887 one writer/Mardi 8.1.1884 - 18840108-I.md>) |
| 195 | Mercredi 9.1.1884 | 18840109-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 9.1.1884 - 18840109-N.md](<1881-1887 one writer/Mercredi 9.1.1884 - 18840109-N.md>) |
| 196 | Samedi 12.1.1884 | 18840112-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 12.1.1884 - 18840112-D.md](<1881-1887 one writer/Samedi 12.1.1884 - 18840112-D.md>) |
| 197 | Samedi 12.1.1884 | 18840112-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 12.1.1884 - 18840112-E.md](<1881-1887 one writer/Samedi 12.1.1884 - 18840112-E.md>) |
| 198 | Dimanche 13.1.1884 | 18840113-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Dimanche 13.1.1884 - 18840113-B.md](<1882-1886 B family/Dimanche 13.1.1884 - 18840113-B.md>) |
| 199 | Dimanche 13.1.1884 | 18840113-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 13.1.1884 - 18840113-E.md](<1881-1887 one writer/Dimanche 13.1.1884 - 18840113-E.md>) |
| 200 | Mardi 15.1.1884 | 18840115-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 15.1.1884 - 18840115-S.md](<1881-1887 one writer/Mardi 15.1.1884 - 18840115-S.md>) |
| 201 | Mercredi 16.1.1884 | 18840116-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 16.1.1884 - 18840116-T.md](<1881-1887 one writer/Mercredi 16.1.1884 - 18840116-T.md>) |
| 202 | Jeudi 17.1.1884 | 18840117-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 17.1.1884 - 18840117-T.md](<1881-1887 one writer/Jeudi 17.1.1884 - 18840117-T.md>) |
| 203 | Samedi 19.1.1884 | 18840119-U | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 19.1.1884 - 18840119-U.md](<1881-1887 one writer/Samedi 19.1.1884 - 18840119-U.md>) |
| 204 | Dimanche 20.1.1884 | 18840120-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 20.1.1884 - 18840120-I.md](<1881-1887 one writer/Dimanche 20.1.1884 - 18840120-I.md>) |
| 205 | Lundi 21.1.1884 | 18840121-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 21.1.1884 - 18840121-E.md](<1881-1887 one writer/Lundi 21.1.1884 - 18840121-E.md>) |
| 206 | Lundi 21.1.1884 | 18840121-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 21.1.1884 - 18840121-L.md](<1881-1887 one writer/Lundi 21.1.1884 - 18840121-L.md>) |
| 207 | Vendredi 25.1.1884 | 18840125-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 25.1.1884 - 18840125-I.md](<1881-1887 one writer/Vendredi 25.1.1884 - 18840125-I.md>) |
| 208 | Lundi 28.1.1884 | 18840128-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 28.1.1884 - 18840128-S.md](<1881-1887 one writer/Lundi 28.1.1884 - 18840128-S.md>) |
| 209 | Mardi 19.2.1884 | 18840219-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 19.2.1884 - 18840219-H.md](<1881-1887 one writer/Mardi 19.2.1884 - 18840219-H.md>) |
| 210 | Dimanche 24.2.1884 | 18840224-0 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 24.2.1884 - 18840224-0.md](<1881-1887 one writer/Dimanche 24.2.1884 - 18840224-0.md>) |
| 211 | Mardi 26.2.1884 | 18840226-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 26.2.1884 - 18840226-T.md](<1881-1887 one writer/Mardi 26.2.1884 - 18840226-T.md>) |
| 212 | Mercredi 27.2.1884 | 18840227-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 27.2.1884 - 18840227-E.md](<1881-1887 one writer/Mercredi 27.2.1884 - 18840227-E.md>) |
| 213 | Jeudi 28.2.1884 | 18840228-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 28.2.1884 - 18840228-L.md](<1881-1887 one writer/Jeudi 28.2.1884 - 18840228-L.md>) |
| 214 | Vendredi 29.2.1884 | 18840229-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 29.2.1884 - 18840229-D.md](<1881-1887 one writer/Vendredi 29.2.1884 - 18840229-D.md>) |
| 215 | Lundi 3.3.1884 | 18840303-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 3.3.1884 - 18840303-E.md](<1881-1887 one writer/Lundi 3.3.1884 - 18840303-E.md>) |
| 216 | Mardi 4.3.1884 | 18840304-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 4.3.1884 - 18840304-H.md](<1881-1887 one writer/Mardi 4.3.1884 - 18840304-H.md>) |
| 217 | Jeudi 6.3.1884 | 18840306-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 6.3.1884 - 18840306-O.md](<1881-1887 one writer/Jeudi 6.3.1884 - 18840306-O.md>) |
| 218 | Vendredi 7.3.1884 | 18840307-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 7.3.1884 - 18840307-L.md](<1881-1887 one writer/Vendredi 7.3.1884 - 18840307-L.md>) |
| 219 | Samedi 8.3.1884 | 18840308-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 8.3.1884 - 18840308-L.md](<1881-1887 one writer/Samedi 8.3.1884 - 18840308-L.md>) |
| 220 | Mardi 11.3.1884 | 18840311-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 11.3.1884 - 18840311-A.md](<1881-1887 one writer/Mardi 11.3.1884 - 18840311-A.md>) |
| 221 | Mercredi 12.3.1884 | 18840312-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 12.3.1884 - 18840312-N.md](<1881-1887 one writer/Mercredi 12.3.1884 - 18840312-N.md>) |
| 222 | Jeudi 13.3.1884 | 18840313-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 13.3.1884 - 18840313-D.md](<1881-1887 one writer/Jeudi 13.3.1884 - 18840313-D.md>) |
| 223 | Vendredi 14.3.1884 | 18840314-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 14.3.1884 - 18840314-E.md](<1881-1887 one writer/Vendredi 14.3.1884 - 18840314-E.md>) |
| 224 | Samedi 15.3.1884 | 18840315-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 15.3.1884 - 18840315-H.md](<1881-1887 one writer/Samedi 15.3.1884 - 18840315-H.md>) |
| 225 | Mardi 18.3.1884 | 18840318-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 18.3.1884 - 18840318-O.md](<1881-1887 one writer/Mardi 18.3.1884 - 18840318-O.md>) |
| 226 | Mercredi 19.3.1884 | 18840319-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 19.3.1884 - 18840319-T.md](<1881-1887 one writer/Mercredi 19.3.1884 - 18840319-T.md>) |
| 227 | Dimanche 23.3.1884 | 18840323a-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 23.3.1884 - 18840323a-E.md](<1881-1887 one writer/Dimanche 23.3.1884 - 18840323a-E.md>) |
| 228 | Dimanche 23.3.1884 | 18840323b-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 23.3.1884 - 18840323b-E.md](<1881-1887 one writer/Dimanche 23.3.1884 - 18840323b-E.md>) |
| 229 | Lundi 31.3.1884 | 18840331-CH | [C. H.](#c-h-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3; ECAD in 1882) on the 25-letter alphabet without W (reading partly uncertain) | [Lundi 31.3.1884 - 18840331-CH.md](<1882-1886 C. H. family/Lundi 31.3.1884 - 18840331-CH.md>) |
| 230 | Lundi 7.4.1884 | 18840407-K2K | [Simple key](#simple-keys) | A E I O U = 3 5 2 4 7, all letters in clear (reading partly uncertain) | [Lundi 7.4.1884 - 18840407-K2K.md](<1876-1900 simple keys/Lundi 7.4.1884 - 18840407-K2K.md>) |
| 231 | Dimanche 27.4.1884 | 18840427-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 27.4.1884 - 18840427-H.md](<1881-1887 one writer/Dimanche 27.4.1884 - 18840427-H.md>) |
| 232 | Mardi 29.4.1884 | 18840429-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 29.4.1884 - 18840429-O.md](<1881-1887 one writer/Mardi 29.4.1884 - 18840429-O.md>) |
| 233 | Jeudi 1.5.1884 | 18840501-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 1.5.1884 - 18840501-T.md](<1881-1887 one writer/Jeudi 1.5.1884 - 18840501-T.md>) |
| 234 | Samedi 3.5.1884 | 18840503-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 3.5.1884 - 18840503-E.md](<1881-1887 one writer/Samedi 3.5.1884 - 18840503-E.md>) |
| 235 | Lundi 5.5.1884 | 18840505-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 5.5.1884 - 18840505-L.md](<1881-1887 one writer/Lundi 5.5.1884 - 18840505-L.md>) |
| 236 | Mardi 20.5.1884 | 18840520-AZ15 | [Simple key](#simple-keys) | Caesar −8 (= +17) on the 25-letter alphabet without W (A→r) | [Mardi 20.5.1884 - 18840520-AZ15.md](<1876-1900 simple keys/Mardi 20.5.1884 - 18840520-AZ15.md>) |
| 237 | Jeudi 29.5.1884 | 18840529 | [No cipher (flagged)](#no-cipher-flagged-for-review) | ⚠ No key: Italian abbreviations, no cipher (flagged for review). fin. ades. nient. ricev. = fino adesso niente ricevuto, par. dom. = parto domani, abr. d. c. = abbracci di cuore; af. ciam not read (probable reading) | [Jeudi 29.5.1884 - 18840529.md](<1884-1898 no cipher (flagged)/Jeudi 29.5.1884 - 18840529.md>) |
| 238 | Samedi 31.5.1884 | 18840531-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 31.5.1884 - 18840531-A.md](<1881-1887 one writer/Samedi 31.5.1884 - 18840531-A.md>) |
| 239 | Samedi 31.5.1884 | 18840531-J | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 31.5.1884 - 18840531-J.md](<1881-1887 one writer/Samedi 31.5.1884 - 18840531-J.md>) |
| 240 | Lundi 2.6.1884 | 18840602-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 2.6.1884 - 18840602-R.md](<1881-1887 one writer/Lundi 2.6.1884 - 18840602-R.md>) |
| 241 | Mercredi 4.6.1884 | 18840604-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 4.6.1884 - 18840604-D.md](<1881-1887 one writer/Mercredi 4.6.1884 - 18840604-D.md>) |
| 242 | Jeudi 5.6.1884 | 18840605-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 5.6.1884 - 18840605-I.md](<1881-1887 one writer/Jeudi 5.6.1884 - 18840605-I.md>) |
| 243 | Dimanche 8.6.1884 | 18840608-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 8.6.1884 - 18840608-N.md](<1881-1887 one writer/Dimanche 8.6.1884 - 18840608-N.md>) |
| 244 | Lundi 9.6.1884 | 18840609-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 9.6.1884 - 18840609-D.md](<1881-1887 one writer/Lundi 9.6.1884 - 18840609-D.md>) |
| 245 | Lundi 9.6.1884 | 18840609-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 9.6.1884 - 18840609-E.md](<1881-1887 one writer/Lundi 9.6.1884 - 18840609-E.md>) |
| 246 | Mercredi 11.6.1884 | 18840611-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 11.6.1884 - 18840611-S.md](<1881-1887 one writer/Mercredi 11.6.1884 - 18840611-S.md>) |
| 247 | Jeudi 12.6.1884 | 18840612-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 12.6.1884 - 18840612-T.md](<1881-1887 one writer/Jeudi 12.6.1884 - 18840612-T.md>) |
| 248 | Vendredi 13.6.1884 | 18840613-U | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 13.6.1884 - 18840613-U.md](<1881-1887 one writer/Vendredi 13.6.1884 - 18840613-U.md>) |
| 249 | Dimanche 27.7.1884 | 18840727-LOUIS | [Louis](#louis-family) | A=o, B-K = 9 8 7 6 5 4 3 2 1 0, L-W = m l k j i h g f e d c b, Z=q (reversed alphabet through the digits) (reading partly uncertain) | [Dimanche 27.7.1884 - 18840727-LOUIS.md](<1884-1885 Louis family/Dimanche 27.7.1884 - 18840727-LOUIS.md>) |
| 250 | Mercredi 30.7.1884 | 18840730-CH | [C. H.](#c-h-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3; ECAD in 1882) on the 25-letter alphabet without W (reading partly uncertain) | [Mercredi 30.7.1884 - 18840730-CH.md](<1882-1886 C. H. family/Mercredi 30.7.1884 - 18840730-CH.md>) |
| 251 | Vendredi 1.8.1884 | 18840801-Louis | [Louis](#louis-family) | A=o, B-K = 9 8 7 6 5 4 3 2 1 0, L-W = m l k j i h g f e d c b, Z=q (reversed alphabet through the digits) | [Vendredi 1.8.1884 - 18840801-Louis.md](<1884-1885 Louis family/Vendredi 1.8.1884 - 18840801-Louis.md>) |
| 252 | Mardi 5.8.1884 | 18840805-CH | [C. H.](#c-h-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3; ECAD in 1882) on the 25-letter alphabet without W | [Mardi 5.8.1884 - 18840805-CH.md](<1882-1886 C. H. family/Mardi 5.8.1884 - 18840805-CH.md>) |
| 253 | Mercredi 6.8.1884 | 18840806-ArH | [Simple key](#simple-keys) | Caesar +1 on the 25-letter alphabet without W (reading partly uncertain) | [Mercredi 6.8.1884 - 18840806-ArH.md](<1876-1900 simple keys/Mercredi 6.8.1884 - 18840806-ArH.md>) |
| 254 | Dimanche 10.8.1884 | 18840810-Louis | [Louis](#louis-family) | A=o, B-K = 9 8 7 6 5 4 3 2 1 0, L-W = m l k j i h g f e d c b, Z=q (reversed alphabet through the digits) (reading partly uncertain) | [Dimanche 10.8.1884 - 18840810-Louis.md](<1884-1885 Louis family/Dimanche 10.8.1884 - 18840810-Louis.md>) |
| 255 | Dimanche 5.10.1884 | 18841005-J | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 5.10.1884 - 18841005-J.md](<1881-1887 one writer/Dimanche 5.10.1884 - 18841005-J.md>) |
| 256 | Jeudi 9.10.1884 | 18841009-K4 | [Simple key](#simple-keys) | A E I O U = 6 5 4 3 2, M = 7, R = 8, N = 0; every other letter → the next letter of the alphabet (reading partly uncertain) | [Jeudi 9.10.1884 - 18841009-K4.md](<1876-1900 simple keys/Jeudi 9.10.1884 - 18841009-K4.md>) |
| 257 | Jeudi 6.11.1884 | 18841106 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Jeudi 6.11.1884 - 18841106.md](<1879-1889 47 and 2 F. family/Jeudi 6.11.1884 - 18841106.md>) |
| 258 | Jeudi 13.11.1884 | 18841113-78 | [Simple key](#simple-keys) | Caesar -2 | [Jeudi 13.11.1884 - 18841113-78.md](<1876-1900 simple keys/Jeudi 13.11.1884 - 18841113-78.md>) |
| 259 | Dimanche 14.12.1884 | 18841214 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 14.12.1884 - 18841214.md](<1881-1887 one writer/Dimanche 14.12.1884 - 18841214.md>) |
| 260 | Mardi 16.12.1884 | 18841216-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 16.12.1884 - 18841216-R.md](<1881-1887 one writer/Mardi 16.12.1884 - 18841216-R.md>) |
| 261 | Samedi 20.12.1884 | 18841220-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 20.12.1884 - 18841220-E.md](<1881-1887 one writer/Samedi 20.12.1884 - 18841220-E.md>) |
| 262 | Dimanche 21.12.1884 | 18841221-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 21.12.1884 - 18841221-S.md](<1881-1887 one writer/Dimanche 21.12.1884 - 18841221-S.md>) |
| 263 | Mercredi 24.12.1884 | 18841224-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 24.12.1884 - 18841224-A.md](<1881-1887 one writer/Mercredi 24.12.1884 - 18841224-A.md>) |
| 264 | Mercredi 24.12.1884 | 18841224-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 24.12.1884 - 18841224-R.md](<1881-1887 one writer/Mercredi 24.12.1884 - 18841224-R.md>) |
| 265 | Jeudi 25.12.1884 | 18841225-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 25.12.1884 - 18841225-D.md](<1881-1887 one writer/Jeudi 25.12.1884 - 18841225-D.md>) |
| 266 | Samedi 27.12.1884 | 18841227-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 27.12.1884 - 18841227-O.md](<1881-1887 one writer/Samedi 27.12.1884 - 18841227-O.md>) |
| 267 | Dimanche 28.12.1884 | 18841228-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 28.12.1884 - 18841228-R.md](<1881-1887 one writer/Dimanche 28.12.1884 - 18841228-R.md>) |
| 268 | Jeudi 15.1.1885 | 18850115-LEON | [Louis](#louis-family) | A=o, B-K = 9 8 7 6 5 4 3 2 1 0, L-V = m l k j i h g f e d c, X=b, Z=q (reading partly uncertain) | [Jeudi 15.1.1885 - 18850115-LEON.md](<1884-1885 Louis family/Jeudi 15.1.1885 - 18850115-LEON.md>) |
| 269 | Samedi 7.2.1885 | 18850207 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 7.2.1885 - 18850207.md](<1881-1887 one writer/Samedi 7.2.1885 - 18850207.md>) |
| 270 | Lundi 9.2.1885 | 18850209-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 9.2.1885 - 18850209-E.md](<1881-1887 one writer/Lundi 9.2.1885 - 18850209-E.md>) |
| 271 | Lundi 9.2.1885 | 18850209-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 9.2.1885 - 18850209-M.md](<1881-1887 one writer/Lundi 9.2.1885 - 18850209-M.md>) |
| 272 | Mercredi 11.2.1885 | 18850211-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 11.2.1885 - 18850211-M.md](<1881-1887 one writer/Mercredi 11.2.1885 - 18850211-M.md>) |
| 273 | Jeudi 12.2.1885 | 18850212-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 12.2.1885 - 18850212-E.md](<1881-1887 one writer/Jeudi 12.2.1885 - 18850212-E.md>) |
| 274 | Vendredi 13.2.1885 | 18850213-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 13.2.1885 - 18850213-A.md](<1881-1887 one writer/Vendredi 13.2.1885 - 18850213-A.md>) |
| 275 | Samedi 14.2.1885 | 18850214-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 14.2.1885 - 18850214-D.md](<1881-1887 one writer/Samedi 14.2.1885 - 18850214-D.md>) |
| 276 | Dimanche 15.2.1885 | 18850215-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 15.2.1885 - 18850215-D.md](<1881-1887 one writer/Dimanche 15.2.1885 - 18850215-D.md>) |
| 277 | Lundi 16.2.1885 | 18850216-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 16.2.1885 - 18850216-R.md](<1881-1887 one writer/Lundi 16.2.1885 - 18850216-R.md>) |
| 278 | Mardi 17.2.1885 | 18850217-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 17.2.1885 - 18850217-E.md](<1881-1887 one writer/Mardi 17.2.1885 - 18850217-E.md>) |
| 279 | Mercredi 18.2.1885 | 18850218-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 18.2.1885 - 18850218-T.md](<1881-1887 one writer/Mercredi 18.2.1885 - 18850218-T.md>) |
| 280 | Vendredi 1.5.1885 | 18850501-F | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 1.5.1885 - 18850501-F.md](<1881-1887 one writer/Vendredi 1.5.1885 - 18850501-F.md>) |
| 281 | Lundi 4.5.1885 | 18850504-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 4.5.1885 - 18850504-E.md](<1881-1887 one writer/Lundi 4.5.1885 - 18850504-E.md>) |
| 282 | Lundi 4.5.1885 | 18850504-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 4.5.1885 - 18850504-M.md](<1881-1887 one writer/Lundi 4.5.1885 - 18850504-M.md>) |
| 283 | Mardi 5.5.1885 | 18850505-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 5.5.1885 - 18850505-M.md](<1881-1887 one writer/Mardi 5.5.1885 - 18850505-M.md>) |
| 284 | Jeudi 28.5.1885 | 18850528-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 28.5.1885 - 18850528-H.md](<1881-1887 one writer/Jeudi 28.5.1885 - 18850528-H.md>) |
| 285 | Samedi 30.5.1885 | 18850530-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 30.5.1885 - 18850530-O.md](<1881-1887 one writer/Samedi 30.5.1885 - 18850530-O.md>) |
| 286 | Dimanche 31.5.1885 | 18850531-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 31.5.1885 - 18850531-T.md](<1881-1887 one writer/Dimanche 31.5.1885 - 18850531-T.md>) |
| 287 | Mercredi 3.6.1885 | 18850603-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 3.6.1885 - 18850603-E.md](<1881-1887 one writer/Mercredi 3.6.1885 - 18850603-E.md>) |
| 288 | Samedi 6.6.1885 | 18850606-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 6.6.1885 - 18850606-D.md](<1881-1887 one writer/Samedi 6.6.1885 - 18850606-D.md>) |
| 289 | Samedi 6.6.1885 | 18850606-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 6.6.1885 - 18850606-L.md](<1881-1887 one writer/Samedi 6.6.1885 - 18850606-L.md>) |
| 290 | Dimanche 7.6.1885 | 18850607-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 7.6.1885 - 18850607-H.md](<1881-1887 one writer/Dimanche 7.6.1885 - 18850607-H.md>) |
| 291 | Mardi 9.6.1885 | 18850609-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 9.6.1885 - 18850609-O.md](<1881-1887 one writer/Mardi 9.6.1885 - 18850609-O.md>) |
| 292 | Mercredi 10.6.1885 | 18850610-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 10.6.1885 - 18850610-L.md](<1881-1887 one writer/Mercredi 10.6.1885 - 18850610-L.md>) |
| 293 | Mardi 16.6.1885 | 18850616-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 16.6.1885 - 18850616-L.md](<1881-1887 one writer/Mardi 16.6.1885 - 18850616-L.md>) |
| 294 | Jeudi 18.6.1885 | 18850618-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 18.6.1885 - 18850618-A.md](<1881-1887 one writer/Jeudi 18.6.1885 - 18850618-A.md>) |
| 295 | Vendredi 19.6.1885 | 18850619-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 19.6.1885 - 18850619-N.md](<1881-1887 one writer/Vendredi 19.6.1885 - 18850619-N.md>) |
| 296 | Samedi 20.6.1885 | 18850620-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 20.6.1885 - 18850620-D.md](<1881-1887 one writer/Samedi 20.6.1885 - 18850620-D.md>) |
| 297 | Dimanche 21.6.1885 | 18850621-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 21.6.1885 - 18850621-E.md](<1881-1887 one writer/Dimanche 21.6.1885 - 18850621-E.md>) |
| 298 | Mardi 23.6.1885 | 18850623-J | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 23.6.1885 - 18850623-J.md](<1881-1887 one writer/Mardi 23.6.1885 - 18850623-J.md>) |
| 299 | Jeudi 25.6.1885 | 18850625-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 25.6.1885 - 18850625-E.md](<1881-1887 one writer/Jeudi 25.6.1885 - 18850625-E.md>) |
| 300 | Vendredi 3.7.1885 | 18850703-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Vendredi 3.7.1885 - 18850703-B.md](<1882-1886 B family/Vendredi 3.7.1885 - 18850703-B.md>) |
| 301 | Samedi 18.7.1885 | 18850718-12 | [Simple key](#simple-keys) | free monoalphabetic substitution; cipher o g k j r l u q f d i = plain R E C U B I N T O J S | [Samedi 18.7.1885 - 18850718-12.md](<1876-1900 simple keys/Samedi 18.7.1885 - 18850718-12.md>) |
| 302 | Mardi 20.10.1885 | 18851020-22 | [Simple key](#simple-keys) | Caesar -2 | [Mardi 20.10.1885 - 18851020-22.md](<1876-1900 simple keys/Mardi 20.10.1885 - 18851020-22.md>) |
| 303 | Samedi 28.11.1885 | 18851128-P | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 28.11.1885 - 18851128-P.md](<1881-1887 one writer/Samedi 28.11.1885 - 18851128-P.md>) |
| 304 | Lundi 30.11.1885 | 18851130-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 30.11.1885 - 18851130-O.md](<1881-1887 one writer/Lundi 30.11.1885 - 18851130-O.md>) |
| 305 | Mardi 1.12.1885 | 18851201-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 1.12.1885 - 18851201-S.md](<1881-1887 one writer/Mardi 1.12.1885 - 18851201-S.md>) |
| 306 | Jeudi 3.12.1885 | 18851203-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 3.12.1885 - 18851203-T.md](<1881-1887 one writer/Jeudi 3.12.1885 - 18851203-T.md>) |
| 307 | Samedi 5.12.1885 | 18851205-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 5.12.1885 - 18851205-R.md](<1881-1887 one writer/Samedi 5.12.1885 - 18851205-R.md>) |
| 308 | Vendredi 1.1.1886 | 18860101-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Vendredi 1.1.1886 - 18860101-B.md](<1882-1886 B family/Vendredi 1.1.1886 - 18860101-B.md>) |
| 309 | Dimanche 3.1.1886 | 18860103-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 3.1.1886 - 18860103-R.md](<1881-1887 one writer/Dimanche 3.1.1886 - 18860103-R.md>) |
| 310 | Lundi 4.1.1886 | 18860104-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 4.1.1886 - 18860104-D.md](<1881-1887 one writer/Lundi 4.1.1886 - 18860104-D.md>) |
| 311 | Vendredi 8.1.1886 | 18860108-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 8.1.1886 - 18860108-I.md](<1881-1887 one writer/Vendredi 8.1.1886 - 18860108-I.md>) |
| 312 | Dimanche 10.1.1886 | 18860110-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 10.1.1886 - 18860110-N.md](<1881-1887 one writer/Dimanche 10.1.1886 - 18860110-N.md>) |
| 313 | Lundi 18.1.1886 | 18860118-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 18.1.1886 - 18860118-D.md](<1881-1887 one writer/Lundi 18.1.1886 - 18860118-D.md>) |
| 314 | Jeudi 21.1.1886 | 18860121-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 21.1.1886 - 18860121-E.md](<1881-1887 one writer/Jeudi 21.1.1886 - 18860121-E.md>) |
| 315 | Vendredi 22.1.1886 | 18860122-2Fev | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Vendredi 22.1.1886 - 18860122-2Fev.md](<1879-1889 47 and 2 F. family/Vendredi 22.1.1886 - 18860122-2Fev.md>) |
| 316 | Vendredi 22.1.1886 | 18860122-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 22.1.1886 - 18860122-S.md](<1881-1887 one writer/Vendredi 22.1.1886 - 18860122-S.md>) |
| 317 | Dimanche 24.1.1886 | 18860124-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 24.1.1886 - 18860124-T.md](<1881-1887 one writer/Dimanche 24.1.1886 - 18860124-T.md>) |
| 318 | Jeudi 28.1.1886 | 18860128-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 28.1.1886 - 18860128-I.md](<1881-1887 one writer/Jeudi 28.1.1886 - 18860128-I.md>) |
| 319 | Samedi 30.1.1886 | 18860130-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 30.1.1886 - 18860130-L.md](<1881-1887 one writer/Samedi 30.1.1886 - 18860130-L.md>) |
| 320 | Mardi 2.2.1886 | 18860202-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 2.2.1886 - 18860202-E.md](<1881-1887 one writer/Mardi 2.2.1886 - 18860202-E.md>) |
| 321 | Dimanche 7.3.1886 | 18860307-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Dimanche 7.3.1886 - 18860307-2F.md](<1879-1889 47 and 2 F. family/Dimanche 7.3.1886 - 18860307-2F.md>) |
| 322 | Dimanche 28.3.1886 | 18860328-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 28.3.1886 - 18860328-T.md](<1881-1887 one writer/Dimanche 28.3.1886 - 18860328-T.md>) |
| 323 | Mardi 30.3.1886 | 18860330-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 30.3.1886 - 18860330-A.md](<1881-1887 one writer/Mardi 30.3.1886 - 18860330-A.md>) |
| 324 | Jeudi 1.4.1886 | 18860401-B | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 1.4.1886 - 18860401-B.md](<1881-1887 one writer/Jeudi 1.4.1886 - 18860401-B.md>) |
| 325 | Samedi 3.4.1886 | 18860403-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 3.4.1886 - 18860403-L.md](<1881-1887 one writer/Samedi 3.4.1886 - 18860403-L.md>) |
| 326 | Lundi 5.4.1886 | 18860405-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 5.4.1886 - 18860405-E.md](<1881-1887 one writer/Lundi 5.4.1886 - 18860405-E.md>) |
| 327 | Mardi 6.4.1886 | 18860406-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 6.4.1886 - 18860406-A.md](<1881-1887 one writer/Mardi 6.4.1886 - 18860406-A.md>) |
| 328 | Jeudi 8.4.1886 | 18860408-U | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 8.4.1886 - 18860408-U.md](<1881-1887 one writer/Jeudi 8.4.1886 - 18860408-U.md>) |
| 329 | Samedi 10.4.1886 | 18860410-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 10.4.1886 - 18860410-S.md](<1881-1887 one writer/Samedi 10.4.1886 - 18860410-S.md>) |
| 330 | Jeudi 15.4.1886 | 18860415-ArH | [Simple key](#simple-keys) | Caesar +1 (cipher = plain + 1), the key of the earlier Ar H ad 18840806-ArH; printed 're' stands for the cipher letter v twice (reading partly uncertain) | [Jeudi 15.4.1886 - 18860415-ArH.md](<1876-1900 simple keys/Jeudi 15.4.1886 - 18860415-ArH.md>) |
| 331 | Samedi 8.5.1886 | 18860508-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Samedi 8.5.1886 - 18860508-2F.md](<1879-1889 47 and 2 F. family/Samedi 8.5.1886 - 18860508-2F.md>) |
| 332 | Samedi 15.5.1886 | 18860515-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Samedi 15.5.1886 - 18860515-2F.md](<1879-1889 47 and 2 F. family/Samedi 15.5.1886 - 18860515-2F.md>) |
| 333 | Samedi 29.5.1886 | 18860529-P | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 29.5.1886 - 18860529-P.md](<1881-1887 one writer/Samedi 29.5.1886 - 18860529-P.md>) |
| 334 | Lundi 31.5.1886 | 18860531-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 31.5.1886 - 18860531-E.md](<1881-1887 one writer/Lundi 31.5.1886 - 18860531-E.md>) |
| 335 | Mercredi 2.6.1886 | 18860602-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 2.6.1886 - 18860602-T.md](<1881-1887 one writer/Mercredi 2.6.1886 - 18860602-T.md>) |
| 336 | Vendredi 4.6.1886 | 18860604-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 4.6.1886 - 18860604-I.md](<1881-1887 one writer/Vendredi 4.6.1886 - 18860604-I.md>) |
| 337 | Samedi 5.6.1886 | 18860605-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 5.6.1886 - 18860605-T.md](<1881-1887 one writer/Samedi 5.6.1886 - 18860605-T.md>) |
| 338 | Mardi 8.6.1886 | 18860608-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 8.6.1886 - 18860608-M.md](<1881-1887 one writer/Mardi 8.6.1886 - 18860608-M.md>) |
| 339 | Jeudi 10.6.1886 | 18860610-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 10.6.1886 - 18860610-O.md](<1881-1887 one writer/Jeudi 10.6.1886 - 18860610-O.md>) |
| 340 | Dimanche 13.6.1886 | 18860613-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 13.6.1886 - 18860613-T.md](<1881-1887 one writer/Dimanche 13.6.1886 - 18860613-T.md>) |
| 341 | Mardi 29.6.1886 | 18860629-CH | [C. H.](#c-h-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3; ECAD in 1882) on the 25-letter alphabet without W (reading partly uncertain) | [Mardi 29.6.1886 - 18860629-CH.md](<1882-1886 C. H. family/Mardi 29.6.1886 - 18860629-CH.md>) |
| 342 | Lundi 6.9.1886 | 18860906-Jane | [Jane](#jane-family) | Letter = alphabet position from A = 0 (B=1 ... Y=24); vowels also A = 25/30-39, E = 40-49, I = 50-59, O = 60-69, U = 70-79 | [Lundi 6.9.1886 - 18860906-Jane.md](<1886 Jane family/Lundi 6.9.1886 - 18860906-Jane.md>) |
| 343 | Mercredi 8.9.1886 | 18860908-Jane | [Jane](#jane-family) | Letter = alphabet position from A = 0 (B=1 ... Y=24); vowels also A = 25/30-39, E = 40-49, I = 50-59, O = 60-69, U = 70-79 (reading partly uncertain) | [Mercredi 8.9.1886 - 18860908-Jane.md](<1886 Jane family/Mercredi 8.9.1886 - 18860908-Jane.md>) |
| 344 | Vendredi 26.11.1886 | 18861126-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 26.11.1886 - 18861126-E.md](<1881-1887 one writer/Vendredi 26.11.1886 - 18861126-E.md>) |
| 345 | Samedi 27.11.1886 | 18861127-P | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 27.11.1886 - 18861127-P.md](<1881-1887 one writer/Samedi 27.11.1886 - 18861127-P.md>) |
| 346 | Mardi 30.11.1886 | 18861130-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 30.11.1886 - 18861130-I.md](<1881-1887 one writer/Mardi 30.11.1886 - 18861130-I.md>) |
| 347 | Jeudi 2.12.1886 | 18861202-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 2.12.1886 - 18861202-N.md](<1881-1887 one writer/Jeudi 2.12.1886 - 18861202-N.md>) |
| 348 | Samedi 4.12.1886 | 18861204-G | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 4.12.1886 - 18861204-G.md](<1881-1887 one writer/Samedi 4.12.1886 - 18861204-G.md>) |
| 349 | Mercredi 15.12.1886 | 18861215-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 15.12.1886 - 18861215-M.md](<1881-1887 one writer/Mercredi 15.12.1886 - 18861215-M.md>) |
| 350 | Vendredi 17.12.1886 | 18861217-G | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 17.12.1886 - 18861217-G.md](<1881-1887 one writer/Vendredi 17.12.1886 - 18861217-G.md>) |
| 351 | Vendredi 17.12.1886 | 18861217-U | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 17.12.1886 - 18861217-U.md](<1881-1887 one writer/Vendredi 17.12.1886 - 18861217-U.md>) |
| 352 | Samedi 18.12.1886 | 18861218-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 18.12.1886 - 18861218-E.md](<1881-1887 one writer/Samedi 18.12.1886 - 18861218-E.md>) |
| 353 | Dimanche 19.12.1886 | 18861219-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 19.12.1886 - 18861219-T.md](<1881-1887 one writer/Dimanche 19.12.1886 - 18861219-T.md>) |
| 354 | Jeudi 23.12.1886 | 18861223-1 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 23.12.1886 - 18861223-1.md](<1881-1887 one writer/Jeudi 23.12.1886 - 18861223-1.md>) |
| 355 | Jeudi 30.12.1886 | 18861230-1 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 30.12.1886 - 18861230-1.md](<1881-1887 one writer/Jeudi 30.12.1886 - 18861230-1.md>) |
| 356 | Samedi 1.1.1887 | 18870101-2 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 1.1.1887 - 18870101-2.md](<1881-1887 one writer/Samedi 1.1.1887 - 18870101-2.md>) |
| 357 | Mardi 4.1.1887 | 18870104-3 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 4.1.1887 - 18870104-3.md](<1881-1887 one writer/Mardi 4.1.1887 - 18870104-3.md>) |
| 358 | Vendredi 7.1.1887 | 18870107-F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Vendredi 7.1.1887 - 18870107-F.md](<1879-1889 47 and 2 F. family/Vendredi 7.1.1887 - 18870107-F.md>) |
| 359 | Samedi 8.1.1887 | 18870108-4 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 8.1.1887 - 18870108-4.md](<1881-1887 one writer/Samedi 8.1.1887 - 18870108-4.md>) |
| 360 | Mardi 11.1.1887 | 18870111-5 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 11.1.1887 - 18870111-5.md](<1881-1887 one writer/Mardi 11.1.1887 - 18870111-5.md>) |
| 361 | Jeudi 13.1.1887 | 18870113-6 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 13.1.1887 - 18870113-6.md](<1881-1887 one writer/Jeudi 13.1.1887 - 18870113-6.md>) |
| 362 | Mardi 18.1.1887 | 18870118-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 18.1.1887 - 18870118-7.md](<1881-1887 one writer/Mardi 18.1.1887 - 18870118-7.md>) |
| 363 | Jeudi 20.1.1887 | 18870120-8 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 20.1.1887 - 18870120-8.md](<1881-1887 one writer/Jeudi 20.1.1887 - 18870120-8.md>) |
| 364 | Vendredi 21.1.1887 | 18870121-9 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 21.1.1887 - 18870121-9.md](<1881-1887 one writer/Vendredi 21.1.1887 - 18870121-9.md>) |
| 365 | Dimanche 23.1.1887 | 18870123-1 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 23.1.1887 - 18870123-1.md](<1881-1887 one writer/Dimanche 23.1.1887 - 18870123-1.md>) |
| 366 | Mardi 25.1.1887 | 18870125-2 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Mardi 25.1.1887 - 18870125-2.md](<1879-1889 47 and 2 F. family/Mardi 25.1.1887 - 18870125-2.md>) |
| 367 | Mardi 25.1.1887 | 18870125-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mardi 25.1.1887 - 18870125-2F.md](<1879-1889 47 and 2 F. family/Mardi 25.1.1887 - 18870125-2F.md>) |
| 368 | Lundi 18.4.1887 | 18870418-AVRIL | [AVRIL](#avril-family) | number = alphabet position (A=1) of the first letter of each word (reading partly uncertain) | [Lundi 18.4.1887 - 18870418-AVRIL.md](<1887-1893 AVRIL family/Lundi 18.4.1887 - 18870418-AVRIL.md>) |
| 369 | Vendredi 20.4.1888 | 18880420-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Vendredi 20.4.1888 - 18880420-2F.md](<1879-1889 47 and 2 F. family/Vendredi 20.4.1888 - 18880420-2F.md>) |
| 370 | Vendredi 3.8.1888 | 18880803-930 | [Simple key](#simple-keys) | Caesar +11 (reading partly uncertain) | [Vendredi 3.8.1888 - 18880803-930.md](<1876-1900 simple keys/Vendredi 3.8.1888 - 18880803-930.md>) |
| 371 | Dimanche 12.8.1888 | 18880812-97 | [Simple key](#simple-keys) | Caesar +11 (reading partly uncertain) | [Dimanche 12.8.1888 - 18880812-97.md](<1876-1900 simple keys/Dimanche 12.8.1888 - 18880812-97.md>) |
| 372 | Dimanche 28.10.1888 | 18881028-Fin | [Simple key](#simple-keys) | Caesar +1 on 25-letter alphabet without W | [Dimanche 28.10.1888 - 18881028-Fin.md](<1876-1900 simple keys/Dimanche 28.10.1888 - 18881028-Fin.md>) |
| 373 | Dimanche 6.1.1889 | 18890106 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Dimanche 6.1.1889 - 18890106.md](<1879-1889 47 and 2 F. family/Dimanche 6.1.1889 - 18890106.md>) |
| 374 | Mercredi 9.1.1889 | 18890109-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mercredi 9.1.1889 - 18890109-2F.md](<1879-1889 47 and 2 F. family/Mercredi 9.1.1889 - 18890109-2F.md>) |
| 375 | Jeudi 6.6.1889 | 18890606-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Jeudi 6.6.1889 - 18890606-2F.md](<1879-1889 47 and 2 F. family/Jeudi 6.6.1889 - 18890606-2F.md>) |
| 376 | Samedi 19.10.1889 | 18891019-CHERY | [CHERY](#chery-family) | alphabet without W numbered from O: O=1 P=2 ... Z=11, A=12 B=13 ... N=25 | [Samedi 19.10.1889 - 18891019-CHERY.md](<1889 CHERY family/Samedi 19.10.1889 - 18891019-CHERY.md>) |
| 377 | Mardi 22.10.1889 | 18891022-JLX | [222](#222-family) | A E I O U = 1 2 3 4 5, other letters → the previous letter (B=a, C=b ... Z=y) (reading partly uncertain) | [Mardi 22.10.1889 - 18891022-JLX.md](<1889-1893 222 family/Mardi 22.10.1889 - 18891022-JLX.md>) |
| 378 | Mercredi 23.10.1889 | 18891023-PO | [Simple key](#simple-keys) | Digits and letters, Müller's system *POYA*: 0=T 1=C 3=I 4=L 5=E 7=P 8=R f=O m=S o=T q=V t=M z=A (probable reading) | [Mercredi 23.10.1889 - 18891023-PO.md](<1876-1900 simple keys/Mercredi 23.10.1889 - 18891023-PO.md>) |
| 379 | Vendredi 1.11.1889 | 18891101-VE3 | [V. E. 3](#v-e-3-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3) on the 25-letter alphabet without W | [Vendredi 1.11.1889 - 18891101-VE3.md](<1889-1892 V. E. 3 family/Vendredi 1.11.1889 - 18891101-VE3.md>) |
| 380 | Vendredi 8.11.1889 | 18891108-CHERY | [CHERY](#chery-family) | alphabet without W numbered from O: O=1 P=2 ... Z=11, A=12 B=13 ... N=25 (reading partly uncertain) | [Vendredi 8.11.1889 - 18891108-CHERY.md](<1889 CHERY family/Vendredi 8.11.1889 - 18891108-CHERY.md>) |
| 381 | Vendredi 8.11.1889 | 18891108-Y7 | [Y7](#y7-family) | Caesar +11 on the 25-letter alphabet without W (A→L, B→M ... Z→K), B also written 3 (reading partly uncertain) | [Vendredi 8.11.1889 - 18891108-Y7.md](<1889 Y7 family/Vendredi 8.11.1889 - 18891108-Y7.md>) |
| 382 | Lundi 11.11.1889 | 18891111-Y7 | [Y7](#y7-family) | Caesar +11 on the 25-letter alphabet without W (A→L, B→M ... Z→K), B also written 3 (reading partly uncertain) | [Lundi 11.11.1889 - 18891111-Y7.md](<1889 Y7 family/Lundi 11.11.1889 - 18891111-Y7.md>) |
| 383 | Vendredi 15.11.1889 | 18891115-Y7 | [Y7](#y7-family) | Caesar +11 on the 25-letter alphabet without W (A→L, B→M ... Z→K), B also written 3 (reading partly uncertain) | [Vendredi 15.11.1889 - 18891115-Y7.md](<1889 Y7 family/Vendredi 15.11.1889 - 18891115-Y7.md>) |
| 384 | Mercredi 11.12.1889 | 18891211-LILI | [Lili](#lili-family) | A E I O U N = 1 2 3 4 5 0, other letters → next letter (B=c, C=d ... Y=z) (reading partly uncertain) | [Mercredi 11.12.1889 - 18891211-LILI.md](<1889-1890 Lili family/Mercredi 11.12.1889 - 18891211-LILI.md>) |
| 385 | Dimanche 26.1.1890 | 18900126-Lili2 | [Lili](#lili-family) | A E I O U N = 1 2 3 4 5 0, other letters → next letter (B=c, C=d ... Y=z) (reading partly uncertain) | [Dimanche 26.1.1890 - 18900126-Lili2.md](<1889-1890 Lili family/Dimanche 26.1.1890 - 18900126-Lili2.md>) |
| 386 | Lundi 3.2.1890 | 18900203-LILI | [Lili](#lili-family) | A E I O U N = 1 2 3 4 5 0, other letters → next letter (B=c, C=d ... Y=z) (reading partly uncertain) | [Lundi 3.2.1890 - 18900203-LILI.md](<1889-1890 Lili family/Lundi 3.2.1890 - 18900203-LILI.md>) |
| 387 | Jeudi 19.6.1890 | 18900619-GEO | [Simple key](#simple-keys) | Caesar +9 on the 25-letter alphabet without W (A→j, B→k ... F→o ... Z→i); decrypt = cipher − 9 (reading partly uncertain) | [Jeudi 19.6.1890 - 18900619-GEO.md](<1876-1900 simple keys/Jeudi 19.6.1890 - 18900619-GEO.md>) |
| 388 | Mardi 1.7.1890 | 18900701-VE3 | [V. E. 3](#v-e-3-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3) on the 25-letter alphabet without W | [Mardi 1.7.1890 - 18900701-VE3.md](<1889-1892 V. E. 3 family/Mardi 1.7.1890 - 18900701-VE3.md>) |
| 389 | Mercredi 9.7.1890 | 18900709-Po | [Simple key](#simple-keys) | Digits 0-8 = S U O I E A P T R, 9 = M (?), a = P, d = V, n = F (Müller's system *Po*; 9 and v read from context) (probable reading) | [Mercredi 9.7.1890 - 18900709-Po.md](<1876-1900 simple keys/Mercredi 9.7.1890 - 18900709-Po.md>) |
| 390 | Samedi 4.10.1890 | 18901004-MH | [Simple key](#simple-keys) | Caesar +1 on 25-letter alphabet without W (reading partly uncertain) | [Samedi 4.10.1890 - 18901004-MH.md](<1876-1900 simple keys/Samedi 4.10.1890 - 18901004-MH.md>) |
| 391 | Mardi 7.10.1890 | 18901007-AVRIL | [AVRIL](#avril-family) | number = alphabet position (A=1) of the first letter of each word (reading partly uncertain) | [Mardi 7.10.1890 - 18901007-AVRIL.md](<1887-1893 AVRIL family/Mardi 7.10.1890 - 18901007-AVRIL.md>) |
| 392 | Samedi 18.10.1890 | 18901018-222 | [222](#222-family) | A E I O U = 1 2 3 4 5, other letters → previous letter (B=a, C=b ... Z=y) (reading partly uncertain) | [Samedi 18.10.1890 - 18901018-222.md](<1889-1893 222 family/Samedi 18.10.1890 - 18901018-222.md>) |
| 393 | Dimanche 26.10.1890 | 18901026-VE3 | [V. E. 3](#v-e-3-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3) on the 25-letter alphabet without W | [Dimanche 26.10.1890 - 18901026-VE3.md](<1889-1892 V. E. 3 family/Dimanche 26.10.1890 - 18901026-VE3.md>) |
| 394 | Samedi 1.11.1890 | 18901101-222 | [222](#222-family) | A E I O U = 1 2 3 4 5, other letters → previous letter (B=a, C=b ... Z=y) (reading partly uncertain) | [Samedi 1.11.1890 - 18901101-222.md](<1889-1893 222 family/Samedi 1.11.1890 - 18901101-222.md>) |
| 395 | Vendredi 5.6.1891 | 18910605-243S | [Simple key](#simple-keys) | homophonic substitution: A=w E=x I=0/o O=y/i U=z C=7 L=9 M=3(?) N=4 Q=8 S=1 V=5/6(?) Z=2(?), B G P R T in clear (reading partly uncertain) | [Vendredi 5.6.1891 - 18910605-243S.md](<1876-1900 simple keys/Vendredi 5.6.1891 - 18910605-243S.md>) |
| 396 | Jeudi 11.6.1891 | 18910611-VE3 | [V. E. 3](#v-e-3-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3) on the 25-letter alphabet without W | [Jeudi 11.6.1891 - 18910611-VE3.md](<1889-1892 V. E. 3 family/Jeudi 11.6.1891 - 18910611-VE3.md>) |
| 397 | Vendredi 30.10.1891 | 18911030-COCO | [Simple key](#simple-keys) | Caesar +15 on the 25-letter alphabet without W (A→p, B→q ... J→z, K→a ... Z→o); decrypt = cipher − 15 (reading partly uncertain) | [Vendredi 30.10.1891 - 18911030-COCO.md](<1876-1900 simple keys/Vendredi 30.10.1891 - 18911030-COCO.md>) |
| 398 | Samedi 26.12.1891 | 18911226-VE3 | [V. E. 3](#v-e-3-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3) on the 25-letter alphabet without W (reading partly uncertain) | [Samedi 26.12.1891 - 18911226-VE3.md](<1889-1892 V. E. 3 family/Samedi 26.12.1891 - 18911226-VE3.md>) |
| 399 | Jeudi 21.7.1892 | 18920721-VE3 | [V. E. 3](#v-e-3-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3) on the 25-letter alphabet without W | [Jeudi 21.7.1892 - 18920721-VE3.md](<1889-1892 V. E. 3 family/Jeudi 21.7.1892 - 18920721-VE3.md>) |
| 400 | Samedi 30.7.1892 | 18920730-H | [Simple key](#simple-keys) | Caesar +1 on 25-letter alphabet without W | [Samedi 30.7.1892 - 18920730-H.md](<1876-1900 simple keys/Samedi 30.7.1892 - 18920730-H.md>) |
| 401 | Jeudi 4.8.1892 | 18920804 | [Simple key](#simple-keys) | Caesar +1 on 25-letter alphabet without W | [Jeudi 4.8.1892 - 18920804.md](<1876-1900 simple keys/Jeudi 4.8.1892 - 18920804.md>) |
| 402 | Jeudi 8.9.1892 | 18920908-43 | [Simple key](#simple-keys) | Caesar −2 (cipher a = plain y), one enciphered word, the shift Müller lists for tag 43 (probable reading; meaning of *Derling* unclear) | [Jeudi 8.9.1892 - 18920908-43.md](<1876-1900 simple keys/Jeudi 8.9.1892 - 18920908-43.md>) |
| 403 | Dimanche 1.1.1893 | 18930101-AVRIL | [AVRIL](#avril-family) | number = alphabet position (A=1) of the first letter of each word (reading partly uncertain) | [Dimanche 1.1.1893 - 18930101-AVRIL.md](<1887-1893 AVRIL family/Dimanche 1.1.1893 - 18930101-AVRIL.md>) |
| 404 | Samedi 10.6.1893 | 18930610-Mimi | [Simple key](#simple-keys) | Caesar −9 on the 26-letter alphabet (plain = cipher + 9) | [Samedi 10.6.1893 - 18930610-Mimi.md](<1876-1900 simple keys/Samedi 10.6.1893 - 18930610-Mimi.md>) |
| 405 | Samedi 5.8.1893 | 18930805-DOS | [Simple key](#simple-keys) | Caesar −2 on the 25-letter alphabet without W (cipher = plain − 2: R→p, V→t, Y→v); decrypt = cipher + 2 | [Samedi 5.8.1893 - 18930805-DOS.md](<1876-1900 simple keys/Samedi 5.8.1893 - 18930805-DOS.md>) |
| 406 | Jeudi 14.9.1893 | 18930914-MI | [MI](#mi-family) | A-Q = r q p o n m l k j i h g f e d c b, R-Z = 9 8 7 6 5 4 3 2 1 | [Jeudi 14.9.1893 - 18930914-MI.md](<1893 MI family/Jeudi 14.9.1893 - 18930914-MI.md>) |
| 407 | Samedi 23.9.1893 | 18930923-MI | [MI](#mi-family) | A-Q = r q p o n m l k j i h g f e d c b, R-Z = 9 8 7 6 5 4 3 2 1 (reading partly uncertain) | [Samedi 23.9.1893 - 18930923-MI.md](<1893 MI family/Samedi 23.9.1893 - 18930923-MI.md>) |
| 408 | Vendredi 29.9.1893 | 18930929-MI | [MI](#mi-family) | A-Q = r q p o n m l k j i h g f e d c b, R-Z = 9 8 7 6 5 4 3 2 1 (reading partly uncertain) | [Vendredi 29.9.1893 - 18930929-MI.md](<1893 MI family/Vendredi 29.9.1893 - 18930929-MI.md>) |
| 409 | Mercredi 4.10.1893 | 18931004-MI | [MI](#mi-family) | A-Q = r q p o n m l k j i h g f e d c b, R-Z = 9 8 7 6 5 4 3 2 1 (reading partly uncertain) | [Mercredi 4.10.1893 - 18931004-MI.md](<1893 MI family/Mercredi 4.10.1893 - 18931004-MI.md>) |
| 410 | Dimanche 8.10.1893 | 18931008-Bob24 | [222](#222-family) | A E I O U = 1 2 3 4 5, other letters → previous letter (B=a, C=b ... Z=y) | [Dimanche 8.10.1893 - 18931008-Bob24.md](<1889-1893 222 family/Dimanche 8.10.1893 - 18931008-Bob24.md>) |
| 411 | Vendredi 13.10.1893 | 18931013-JT | [Simple key](#simple-keys) | Atbash on the 26-letter alphabet (A↔Z, B↔Y ... M↔N) | [Vendredi 13.10.1893 - 18931013-JT.md](<1876-1900 simple keys/Vendredi 13.10.1893 - 18931013-JT.md>) |
| 412 | Vendredi 6.7.1894 | 18940706-NE | [NE](#ne-family) | repeating key of 37 shifts (forward to decrypt): 5 2 3 7 2 4 8 12 2 4 2 8 5 2 6 5 2 4 2 4 5 1 2 2 1 5 3 8 7 2 4 5 6 3 4 5 9 (the key of 18960910-CRAD); starts at shift 1 on *Ple*; *Irai G.* in clear | [Vendredi 6.7.1894 - 18940706-NE.md](<1894-1895 NE family/Vendredi 6.7.1894 - 18940706-NE.md>) |
| 413 | Jeudi 2.8.1894 | 18940802-GO | [Simple key](#simple-keys) | reversed alphabet, cipher = 23 - plain (A written Z) | [Jeudi 2.8.1894 - 18940802-GO.md](<1876-1900 simple keys/Jeudi 2.8.1894 - 18940802-GO.md>) |
| 414 | Lundi 3.9.1894 | 18940903-GO | [Simple key](#simple-keys) | Reversed alphabet without v and w: A=z B=y C=x D=u E=t ... U=d V=c (plain + cipher = 23 for D-V, A=z) (reading partly uncertain) | [Lundi 3.9.1894 - 18940903-GO.md](<1876-1900 simple keys/Lundi 3.9.1894 - 18940903-GO.md>) |
| 415 | Dimanche 9.9.1894 | 18940909-25 | [25](#25-family) | Vigenère, key CD (shifts 2, 3 alternately) on the 25-letter alphabet without W (reading partly uncertain) | [Dimanche 9.9.1894 - 18940909-25.md](<1894 25 family/Dimanche 9.9.1894 - 18940909-25.md>) |
| 416 | Mardi 11.9.1894 | 18940911-25 | [25](#25-family) | Vigenère, key CD (shifts 2, 3 alternately) on the 25-letter alphabet without W (reading partly uncertain) | [Mardi 11.9.1894 - 18940911-25.md](<1894 25 family/Mardi 11.9.1894 - 18940911-25.md>) |
| 417 | Dimanche 16.9.1894 | 18940916-25 | [25](#25-family) | Vigenère, key CD (shifts 2, 3 alternately) on the 25-letter alphabet without W (reading partly uncertain) | [Dimanche 16.9.1894 - 18940916-25.md](<1894 25 family/Dimanche 16.9.1894 - 18940916-25.md>) |
| 418 | Jeudi 20.9.1894 | 18940920-25 | [25](#25-family) | Vigenère, key CD (shifts 2, 3 alternately) on the 25-letter alphabet without W | [Jeudi 20.9.1894 - 18940920-25.md](<1894 25 family/Jeudi 20.9.1894 - 18940920-25.md>) |
| 419 | Mercredi 3.10.1894 | 18941003-25 | [25](#25-family) | Vigenère, key CD (shifts 2, 3 alternately) on the 25-letter alphabet without W (reading partly uncertain) | [Mercredi 3.10.1894 - 18941003-25.md](<1894 25 family/Mercredi 3.10.1894 - 18941003-25.md>) |
| 420 | Samedi 19.1.1895 | 18950110-Loute | [No cipher (flagged)](#no-cipher-flagged-for-review) | ⚠ No key: phonetic spelling (baby talk), no cipher (flagged for review). ador = adorée, a binto = à bientôt, li pti = le petit, mile car. = mille caresses; nic = Nic (?) (probable reading) | [Samedi 19.1.1895 - 18950110-Loute.md](<1884-1898 no cipher (flagged)/Samedi 19.1.1895 - 18950110-Loute.md>) |
| 421 | Jeudi 11.7.1895 | 18950711-AF | [Simple key](#simple-keys) | Caesar -1 (I written K) (reading partly uncertain) | [Jeudi 11.7.1895 - 18950711-AF.md](<1876-1900 simple keys/Jeudi 11.7.1895 - 18950711-AF.md>) |
| 422 | Samedi 3.8.1895 | 18950803-NE | [NE](#ne-family) | repeating key of 37 shifts (forward to decrypt): 5 2 3 7 2 4 8 12 2 4 2 8 5 2 6 5 2 4 2 4 5 1 2 2 1 5 3 8 7 2 4 5 6 3 4 5 9 (the key of 18960910-CRAD); starts at shift 37 | [Samedi 3.8.1895 - 18950803-NE.md](<1894-1895 NE family/Samedi 3.8.1895 - 18950803-NE.md>) |
| 423 | Samedi 23.5.1896 | 18960523-EARI | [Simple key](#simple-keys) | mixed alphabet: plain O-Z = b c d g h j k l m n o p; plain A-N partly known (A=a B=e E=u I=r J=s M=w N=z) (probable reading) | [Samedi 23.5.1896 - 18960523-EARI.md](<1876-1900 simple keys/Samedi 23.5.1896 - 18960523-EARI.md>) |
| 424 | Lundi 22.6.1896 | 18960622-Iy | [Simple key](#simple-keys) | vowels A E I O U = 1 2 3 4 5, consonants in clear | [Lundi 22.6.1896 - 18960622-Iy.md](<1876-1900 simple keys/Lundi 22.6.1896 - 18960622-Iy.md>) |
| 425 | Mercredi 15.7.1896 | 18960715 | [Simple key](#simple-keys) | Caesar +1 | [Mercredi 15.7.1896 - 18960715.md](<1876-1900 simple keys/Mercredi 15.7.1896 - 18960715.md>) |
| 426 | Lundi 17.8.1896 | 18960817 | [Simple key](#simple-keys) | Caesar +1 | [Lundi 17.8.1896 - 18960817.md](<1876-1900 simple keys/Lundi 17.8.1896 - 18960817.md>) |
| 427 | Dimanche 23.8.1896 | 18960823 | [Simple key](#simple-keys) | Caesar +1 | [Dimanche 23.8.1896 - 18960823.md](<1876-1900 simple keys/Dimanche 23.8.1896 - 18960823.md>) |
| 428 | Mercredi 9.9.1896 | 18960909-57E | [Simple key](#simple-keys) | Caesar -1 on the 25-letter alphabet without W (each letter replaced by the one before it: R=q, E=d, X=v) | [Mercredi 9.9.1896 - 18960909-57E.md](<1876-1900 simple keys/Mercredi 9.9.1896 - 18960909-57E.md>) |
| 429 | Vendredi 18.9.1896 | 18960918-23 | [Simple key](#simple-keys) | null letters: every second letter of each enciphered word is a null (keep the 1st, 3rd, 5th …) | [Vendredi 18.9.1896 - 18960918-23.md](<1876-1900 simple keys/Vendredi 18.9.1896 - 18960918-23.md>) |
| 430 | Dimanche 4.10.1896 | 18961004-LL | [Simple key](#simple-keys) | Caesar +2 on the 25-letter alphabet without W (A=c B=d ... V=y X=z Y=a Z=b) (reading partly uncertain) | [Dimanche 4.10.1896 - 18961004-LL.md](<1876-1900 simple keys/Dimanche 4.10.1896 - 18961004-LL.md>) |
| 431 | Jeudi 19.11.1896 | 18961119-Irma | [Simple key](#simple-keys) | A=w E=3 I=1 O=5 U=s C=9 L=o N=8 R=4; other letters clear; 78 in italics = clear number | [Jeudi 19.11.1896 - 18961119-Irma.md](<1876-1900 simple keys/Jeudi 19.11.1896 - 18961119-Irma.md>) |
| 432 | Samedi 19.12.1896 | 18961219-Pierre | [Simple key](#simple-keys) | vowels only: A>B E>F I>K O>P U>X | [Samedi 19.12.1896 - 18961219-Pierre.md](<1876-1900 simple keys/Samedi 19.12.1896 - 18961219-Pierre.md>) |
| 433 | Mercredi 11.5.1898 | 18980511 | [Simple key](#simple-keys) | Caesar +1 | [Mercredi 11.5.1898 - 18980511.md](<1876-1900 simple keys/Mercredi 11.5.1898 - 18980511.md>) |
| 434 | Jeudi 12.5.1898 | 18980512 | [FFCC](#ffcc-family) | Caesar +5 on the 25-letter alphabet without W: A-Z -> f g h i j k l m n o p q r s t u v x y z a b c d e (reading partly uncertain) | [Jeudi 12.5.1898 - 18980512.md](<1898 FFCC family/Jeudi 12.5.1898 - 18980512.md>) |
| 435 | Samedi 2.7.1898 | 18980702-2 | [2 (1898)](#2-family-1898-1899) | A=2 B=3 C=4 ... Z=27 (alphabet position + 1) (reading partly uncertain) | [Samedi 2.7.1898 - 18980702-2.md](<1898-1899 2 family/Samedi 2.7.1898 - 18980702-2.md>) |
| 436 | Samedi 3.9.1898 | 18980903-FFCC | [FFCC](#ffcc-family) | Caesar +5 on the 25-letter alphabet without W: A-Z -> f g h i j k l m n o p q r s t u v x y z a b c d e | [Samedi 3.9.1898 - 18980903-FFCC.md](<1898 FFCC family/Samedi 3.9.1898 - 18980903-FFCC.md>) |
| 437 | Samedi 17.9.1898 | 18980917 | [2 (1898)](#2-family-1898-1899) | A=5 B=6 C=7 ... Z=30 (alphabet position + 4; the heading 5. is the number for A) (reading partly uncertain) | [Samedi 17.9.1898 - 18980917.md](<1898-1899 2 family/Samedi 17.9.1898 - 18980917.md>) |
| 438 | Jeudi 29.9.1898 | 18980929-F | [No cipher (flagged)](#no-cipher-flagged-for-review) | ⚠ No key: abbreviations only, no cipher (flagged for review). Vs = vous, avz = avez, calm. = calmé, inq. = inquiétude, mort. = mortelle, exct = exact, rdzvs = rendez-vous (reading partly uncertain) | [Jeudi 29.9.1898 - 18980929-F.md](<1884-1898 no cipher (flagged)/Jeudi 29.9.1898 - 18980929-F.md>) |
| 439 | Dimanche 16.10.1898 | 18981016-2 | [2 (1898)](#2-family-1898-1899) | A=2 B=3 C=4 ... Z=27 (alphabet position + 1) | [Dimanche 16.10.1898 - 18981016-2.md](<1898-1899 2 family/Dimanche 16.10.1898 - 18981016-2.md>) |
| 440 | Samedi 22.10.1898 | 18981022-2 | [2 (1898)](#2-family-1898-1899) | A=2 B=3 C=4 ... Z=27 (alphabet position + 1) | [Samedi 22.10.1898 - 18981022-2.md](<1898-1899 2 family/Samedi 22.10.1898 - 18981022-2.md>) |
| 441 | Jeudi 23.2.1899 | 18990223 | [2 (1898)](#2-family-1898-1899) | A=3 B=4 C=5 ... Z=28 (alphabet position + 2; the heading 3. is the number for A) (reading partly uncertain) | [Jeudi 23.2.1899 - 18990223.md](<1898-1899 2 family/Jeudi 23.2.1899 - 18990223.md>) |
| 442 | Mercredi 2.8.1899 | 18990802-SB26 | [Simple key](#simple-keys) | Caesar -1 (reading partly uncertain) | [Mercredi 2.8.1899 - 18990802-SB26.md](<1876-1900 simple keys/Mercredi 2.8.1899 - 18990802-SB26.md>) |
| 443 | Samedi 14.10.1899 | 18991014-P | [Simple key](#simple-keys) | Caesar +5 (reading partly uncertain) | [Samedi 14.10.1899 - 18991014-P.md](<1876-1900 simple keys/Samedi 14.10.1899 - 18991014-P.md>) |
| 444 | Mardi 26.6.1900 | 19000625-2 | [Carta](#carta-family-portuguese-1900) | C=1 N=2 I=4 M=5 U=6 A=7 O=8 E=9 R=10 S=13 D=15 T=17 H=21 L=23 (3 11 12 14 16 18 19 20 22 unattested = B F G J P Q V X Z) | [Mardi 26.6.1900 - 19000625-2.md](<1900 Carta family/Mardi 26.6.1900 - 19000625-2.md>) |
| 445 | Dimanche 15.7.1900 | 19000715 | [Carta](#carta-family-portuguese-1900) | C=1 N=2 I=4 M=5 U=6 A=7 O=8 E=9 R=10 S=13 D=15 T=17 H=21 L=23 (3 11 12 14 16 18 19 20 22 unattested = B F G J P Q V X Z) (reading partly uncertain) | [Dimanche 15.7.1900 - 19000715.md](<1900 Carta family/Dimanche 15.7.1900 - 19000715.md>) |
| 446 | Mardi 2.10.1900 | 19001002-ABM | [Simple key](#simple-keys) | Word reversal: each enciphered word written backwards; the compound street name N.-D.-de-Lorette reversed as one word (reading partly uncertain) | [Mardi 2.10.1900 - 19001002-ABM.md](<1876-1900 simple keys/Mardi 2.10.1900 - 19001002-ABM.md>) |

## Solved by others

Ads of Müller's not-decrypted list that were solved by other people, not by Daniel Navarro. They are kept in this folder so that the unsolved list stays correct, and they are not counted above.

### Anxo (@jgs): L. C. 15, second key (1881-1882)

Six ads headed *L. C. 15* (August 1881 - July 1882) use a second key, found by Anxo (@jgs): lower-case letters for single letters and the digits 2-9 for the vowel pairs OI OU EU AU AI ON IN EN. It also yields a Swiss itinerary, Ragaz - Berne - Genève, in date order over August-September 1881. MLENDB (30.8.1881) and VOY IN TT M S (18.9.1881) are not read. Anxo submits his readings himself. The ads are in [1879-1882 L. C. 15 family](<1879-1882 L. C. 15 family/README.md>), with the first key's ads.

| Plain | A | B | C | D | E | F | G | H | I | J | L | M | N | O | P | Q | R | S | T | U | V | Y | Z | OI | OU | EU | AU | AI | ON | IN | EN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | i | o | d | v | n | b | u | l | m | w | c | a | p | s | g | h | t | r | e | y | z | q | k | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |

| # | Date | Reference | Family | Key | File |
|---|---|---|---|---|---|
| 1 | Mardi 16.8.1881 | 18810816-LC15 | [L. C. 15](#l-c-15-family) | second key: a=M b=F c=L d=C e=T g=P h=Q i=A k=Z l=H m=I n=E o=B p=N q=Y r=S s=O t=R u=G v=D w=J y=U z=V, 2=OI 3=OU 4=EU 5=AU 6=AI 7=ON 8=IN 9=EN; words run together (reading partly uncertain; solved by Anxo, @jgs) | [Mardi 16.8.1881 - 18810816-LC15.md](<1879-1882 L. C. 15 family/Mardi 16.8.1881 - 18810816-LC15.md>) |
| 2 | Mardi 30.8.1881 | 18810830-LC15 | [L. C. 15](#l-c-15-family) | second key: a=M b=F c=L d=C e=T g=P h=Q i=A k=Z l=H m=I n=E o=B p=N q=Y r=S s=O t=R u=G v=D w=J y=U z=V, 2=OI 3=OU 4=EU 5=AU 6=AI 7=ON 8=IN 9=EN; words run together (reading partly uncertain; solved by Anxo, @jgs) | [Mardi 30.8.1881 - 18810830-LC15.md](<1879-1882 L. C. 15 family/Mardi 30.8.1881 - 18810830-LC15.md>) |
| 3 | Dimanche 18.9.1881 | 18810918-LC15 | [L. C. 15](#l-c-15-family) | second key: a=M b=F c=L d=C e=T g=P h=Q i=A k=Z l=H m=I n=E o=B p=N q=Y r=S s=O t=R u=G v=D w=J y=U z=V, 2=OI 3=OU 4=EU 5=AU 6=AI 7=ON 8=IN 9=EN; words run together (reading partly uncertain; solved by Anxo, @jgs) | [Dimanche 18.9.1881 - 18810918-LC15.md](<1879-1882 L. C. 15 family/Dimanche 18.9.1881 - 18810918-LC15.md>) |
| 4 | Mercredi 28.9.1881 | 18810928-LC15 | [L. C. 15](#l-c-15-family) | second key: a=M b=F c=L d=C e=T g=P h=Q i=A k=Z l=H m=I n=E o=B p=N q=Y r=S s=O t=R u=G v=D w=J y=U z=V, 2=OI 3=OU 4=EU 5=AU 6=AI 7=ON 8=IN 9=EN; words run together (reading partly uncertain; solved by Anxo, @jgs) | [Mercredi 28.9.1881 - 18810928-LC15.md](<1879-1882 L. C. 15 family/Mercredi 28.9.1881 - 18810928-LC15.md>) |
| 5 | Mardi 18.10.1881 | 18811018-LC15 | [L. C. 15](#l-c-15-family) | second key: a=M b=F c=L d=C e=T g=P h=Q i=A k=Z l=H m=I n=E o=B p=N q=Y r=S s=O t=R u=G v=D w=J y=U z=V, 2=OI 3=OU 4=EU 5=AU 6=AI 7=ON 8=IN 9=EN; words run together (reading partly uncertain; solved by Anxo, @jgs) | [Mardi 18.10.1881 - 18811018-LC15.md](<1879-1882 L. C. 15 family/Mardi 18.10.1881 - 18811018-LC15.md>) |
| 6 | Dimanche 2.7.1882 | 18820702-LC15 | [L. C. 15](#l-c-15-family) | second key: a=M b=F c=L d=C e=T g=P h=Q i=A k=Z l=H m=I n=E o=B p=N q=Y r=S s=O t=R u=G v=D w=J y=U z=V, 2=OI 3=OU 4=EU 5=AU 6=AI 7=ON 8=IN 9=EN; words run together (reading partly uncertain; solved by Anxo, @jgs) | [Dimanche 2.7.1882 - 18820702-LC15.md](<1879-1882 L. C. 15 family/Dimanche 2.7.1882 - 18820702-LC15.md>) |

### Didier Müller (dm): 18830702

18830702 is on Müller's list of ads not yet decrypted, but his database already gives its reading (credit *dm*): *Cessez toutes poursuites contre Madame Ruils et faites tous vos efforts pour le très agréable chef suprême*. There is no cipher, only vowels left out. It is not reported. The ad is in [1883 decrypted by Müller](<1883 decrypted by Müller/README.md>).

| # | Date | Reference | Family | Key | File |
|---|---|---|---|---|---|
| 1 | Lundi 2.7.1883 | 18830702 | Decrypted by Müller | no key: vowels left out; reading by Didier Müller (dm), already in his database | [Lundi 2.7.1883 - 18830702.md](<1883 decrypted by Müller/Lundi 2.7.1883 - 18830702.md>) |

### Decrypted by others in Müller's database (1878-1896)

Six ads that were in this repo's unsolved list were, on 21/12/2026, no longer on Müller's list of ads not yet decrypted: his database gives a reading for each. Four are credited to Didier Müller (*dm*), one to Anxo (*jgs*, KSV) and one to *mh* (CRAD). Two of them have no cipher (abbreviated words). The KSV method was checked here on every letter, and for CRAD the key (37 repeating shifts) was worked out here from mh's reading. The Valentin reading is partial. None is reported. The ads are in [1878-1896 decrypted by others](<1878-1896 decrypted by others/README.md>).

| # | Date | Reference | Family | Key | File |
|---|---|---|---|---|---|
| 1 | Jeudi 10.10.1878 | 18781010-Valentin | Decrypted by others | method not given; partial reading (Dresde, lundi minuit ... safe enough ... thought all time), marked uncertain; solved by Didier Müller (dm) | [Jeudi 10.10.1878 - 18781010-Valentin.md](<1878-1896 decrypted by others/Jeudi 10.10.1878 - 18781010-Valentin.md>) |
| 2 | Jeudi 16.7.1885 | 18850716-KSV | Decrypted by others | drop the b, swap adjacent letters in pairs, shift −1 / −2 alternating every ten letters (checked here on all 50 letters); solved by Anxo (jgs) | [Jeudi 16.7.1885 - 18850716-KSV.md](<1878-1896 decrypted by others/Jeudi 16.7.1885 - 18850716-KSV.md>) |
| 3 | Dimanche 11.4.1886 | 18860411-52 | Decrypted by others | no cipher: abbreviated words; solved by Didier Müller (dm) | [Dimanche 11.4.1886 - 18860411-52.md](<1878-1896 decrypted by others/Dimanche 11.4.1886 - 18860411-52.md>) |
| 4 | Vendredi 23.4.1886 | 18860423-52 | Decrypted by others | no cipher: abbreviated words (partly unexpanded); solved by Didier Müller (dm) | [Vendredi 23.4.1886 - 18860423-52.md](<1878-1896 decrypted by others/Vendredi 23.4.1886 - 18860423-52.md>) |
| 5 | Jeudi 19.5.1887 | 18870519-AVRIL | Decrypted by others | numbers = alphabet rank of each word's first letter (1=A ... 26=Z); reading uncertain; solved by Didier Müller (dm) | [Jeudi 19.5.1887 - 18870519-AVRIL.md](<1878-1896 decrypted by others/Jeudi 19.5.1887 - 18870519-AVRIL.md>) |
| 6 | Jeudi 10.9.1896 | 18960910-CRAD | Decrypted by others | shift back by a repeating 37-shift key 5 2 3 7 2 4 8 12 2 4 2 8 5 2 6 5 2 4 2 4 5 1 2 2 1 5 3 8 7 2 4 5 6 3 4 5 9 (key derived here from mh's reading; fits all 167 letters); solved by mh | [Jeudi 10.9.1896 - 18960910-CRAD.md](<1878-1896 decrypted by others/Jeudi 10.9.1896 - 18960910-CRAD.md>) |
