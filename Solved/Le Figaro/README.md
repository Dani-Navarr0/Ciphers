# Le Figaro — Solved cipher ads

300 personal-column cipher ads from *Le Figaro* that are listed as not decrypted on [apprendre-en-ligne.net](https://apprendre-en-ligne.net/crypto/Figaro/annonces.php), solved by Daniel Navarro (dnl) on 06/12/2026 with the [Cipher Cracker Toolkit](https://github.com/Dani-Navarr0/Cipher-Cracker-Toolkit-CCT-).

Each file keeps the original scan and transcription and adds a report: cipher method, key, raw decryption, French plaintext and English translation. `(?)` marks a word whose reading is uncertain.

A one-line summary of every reported solution (`reference - "plaintext" - key`) is in [solutions_list.txt](solutions_list.txt). The 68 ads marked 🚩 are solved but not reported yet; they are in [to be reported](<to be reported/README.md>), with their own list.

## Families and keys

| Family | Years | Ads | Cipher | Key (plain → cipher) |
|---|---|---|---|---|
| [One writer](#one-writer-1881-1887) | 1881-1887 | 171 | substitution with digits and letters | A-Z → `7 1 3 4 6 2 a m 5 n d 0 8 c r b s e t f p j h l g k` |
| [B.](#b-family) | 1882-1886 | 11 | vowels and L M N R S become digits | L M N R S A E I O U → `1 2 3 4 5 6 7 8 9 0`, other letters unchanged |
| [L. R. G.](#l-r-g-family) | 1879-1882 | 11 | ten frequent letters become digits, no spaces | L T I S A N E R O U → `0 1 2 3 4 5 6 7 8 9` (1882: O and U swapped), other letters unchanged |
| [47 / 2 F.](#47-and-2-f-family) | 1879-1889 | 22 | substitution with digits and letters, word breaks kept | A-Z → `4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q` |
| 🚩 [VTA](#vta-family) | 1877-1879 | 21 | homophonic substitution with letters, digits and +; English and French | A-Y (I = J) → `m n o/0 p 8/7 q/9 r s t/u z/u v/g + 5/6 x y a l/c/1 4/3/9/a 2/1 d e f g h` |
| 🚩 [4747](#4747-family) | 1879 | 3 | letters become their position in the alphabet without W, plus two | A-Z (no W) → `3 4 5 ... 27` |
| 🚩 [C. H.](#c-h-family) | 1882-1886 | 5 | Vigenère, key CEAD (1882: ECAD), alphabet without W; passages at the end of clear ads | shifts +2 +4 +0 +3 in turn, from C in each passage |
| 🚩 [Berthe](#berthe-family) | 1881-1882 | 5 | simple substitution, word breaks kept | A-Z → `l k n f h j o p q e · x u g i v y c d b s r · · t z` (K W X unused) |
| 🚩 [Y7](#y7-family) | 1889 | 3 | Caesar +11 on the 25-letter alphabet without W | A-Z → `l m n o p q r s t u v x y z a b c d e f g h i j k` (no W), B also 3 |
| 🚩 [CHERY](#chery-family) | 1889 | 2 | Caesar shift written in numbers, alphabet without W | A-N → `12-25`, O-Z (no W) → `1-11` |
| 🚩 [222](#222-family) | 1890-1893 | 3 | vowels become digits, other letters shifted back by one | A E I O U → `1 2 3 4 5`, other letters → the previous letter |
| 🚩 [V. E. 3](#v-e-3-family) | 1889-1892 | 6 | Vigenère, key CEAD, alphabet without W; some words in clear | shifts +2 +4 +0 +3 in turn, from C in each passage |
| 🚩 [MI](#mi-family) | 1893 | 4 | backward alphabet and digits; code names in clear | A-Q → `r q p o n m l k j i h g f e d c b`, R-Z → `9 8 7 6 5 4 3 2 1` |
| 🚩 [Louis](#louis-family) | 1884 | 3 | reversed alphabet running through the digits | A → `o`, B-K → `9 8 7 6 5 4 3 2 1 0`, L-W → `m l k j i h g f e d c b`, Z → `q` |
| 🚩 [Lili](#lili-family) | 1889-1890 | 3 | vowels and N become digits, other letters shifted by one | A E I O U N → `1 2 3 4 5 0`, other letters → the next letter |
| 🚩 [25](#25-family) | 1894 | 5 | Vigenère, key CD, alphabet without W | shifts +2 and +3 alternately |
| 🚩 [2 (1898)](#2-family-1898) | 1898 | 3 | letters become their alphabet position plus one | A-Z → `2 3 4 ... 27` |
| [Simple keys](#simple-keys) | 1880-1899 | 17 (+2 🚩) | Caesar shifts, Atbash, vowel substitution | one key per ad, see the table below |

### One writer, 1881-1887

171 ads, many headed by initials or by a number (1-9 in 1887): a husband writing to his wife in French and English. The 1881-1882 ads use an early variant of the key in which a few symbols differ, and the printer sometimes set the letter o for the digit 0.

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

🚩 Not reported yet. 21 ads, August 1877 - January 1879: 19 to *V. T. A.* and 2 signed *Valentin*. A man writes in English to a woman he calls *petite chose* and *ma chère petite femme*, and signs with a place and a day (*Shirley monday*, *Mar. sat.*, *Woking thursday*). Only parts of each ad are enciphered, some of them in French. A homophonic substitution of letters by letters, digits and +: E is 8 or 7, N is 5 or 6, S is 4, 3, 9 or a, T is 2 or 1, and 1 is also R. Spelling and printing errors are frequent, so several readings are uncertain. A third *Valentin* ad, 18781010, uses the same symbols but could not be read.

The ads are in [to be reported/1877-1879 VTA family](<to be reported/1877-1879 VTA family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I, J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | m | n | o, 0 | p | 8, 7 | q, 9 | r | s | t, u | z, u | v, g | + | 5, 6 | x | y | a | l, c, 1 | 4, 3, 9, a | 2, 1 | d | e | f | g | h |

### 4747 family

🚩 Not reported yet. 3 ads headed *4747*, November-December 1879: *Bébé. Viens. Je suis fou de désespoir.* Each letter is written as its position in the 25-letter alphabet without W, plus two (A = 3 ... Z = 27), and the heading itself reads *BEBE*. The signature recalls the 47 / 74 / 4718 ads of the [47 and 2 F. family](<1879-1889 47 and 2 F. family/README.md>), which use another key.

The ads are in [to be reported/1879 4747 family](<to be reported/1879 4747 family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |

### C. H. family

🚩 Not reported yet. 5 ads headed *C. H.*, November 1882 - June 1886, mostly in clear (*Suis bien triste. Pense toujours à vous*), each ending with an enciphered passage written without spaces (*Serai ici journée du dix-sept*; *Je pars*; *Tâchez d'éviter sans refuser*). A Vigenère cipher on the 25-letter alphabet without W with the key *CEAD* (*ECAD* in 1882), the same key as the [V. E. 3](#v-e-3-family) ads of 1889-1892; the writer sometimes drops a step of the key, so two passages are only partly read.

The ads are in [to be reported/1882-1886 C. H. family](<to be reported/1882-1886 C. H. family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Key C (+2) | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b |
| Key E (+4) | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c | d |
| Key A (+0) | a | b | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z |
| Key D (+3) | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c |

### Berthe family

🚩 Not reported yet. 5 ads, 1881-1882, headed *Berami*, *ZZ* and then *5*: a man writing to *Berthe*. A simple substitution of letters by letters that keeps the word breaks; K, W and X do not occur.

The ads are in [to be reported/1881-1882 Berthe family](<to be reported/1881-1882 Berthe family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | L | M | N | O | P | Q | R | S | T | U | V | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | l | k | n | f | h | j | o | p | q | e | x | u | g | i | v | y | c | d | b | s | r | t | z |

### Y7 family

🚩 Not reported yet. 3 ads headed *Y7*, November 1889. A Caesar shift of 11 on the 25-letter alphabet without W; B is also written 3. Almost every word is abbreviated, so the readings are partly uncertain.

The ads are in [to be reported/1889 Y7 family](<to be reported/1889 Y7 family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | l | m / 3 | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c | d | e | f | g | h | i | j | k |

### CHERY family

🚩 Not reported yet. 2 ads headed *Chery*, October-November 1889: a man in Rome (*Suis Rome : désire nouvelles : écris, amie*) and the woman's answer (*je suis affolée, mais je ne peux t'aimer davantage*). The 25-letter alphabet without W is numbered from O (O = 1 ... Z = 11, A = 12 ... N = 25); full stops join the numbers of a word and colons separate the words, with a few letters and words in clear.

The ads are in [to be reported/1889 CHERY family](<to be reported/1889 CHERY family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |

### 222 family

🚩 Not reported yet. 3 ads: 2 headed *222*, October-November 1890 (*Vous ne pouvez comprendre comme je suis malheureux*), and 1 headed *Bob 24*, October 1893 (*Ne pars pas, ville choléra*). Only some words are enciphered in the 1893 ad. The vowels A E I O U become 1 2 3 4 5 and every other letter is replaced by the one before it in the alphabet, the mirror image of the [Lili](#lili-family) key; the printer often set 1 for l, 0 for o and 9 for q.

The ads are in [to be reported/1890-1893 222 family](<to be reported/1890-1893 222 family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 1 | a | b | c | 2 | e | f | g | 3 | i | j | k | l | m | 4 | o (0) | p | q (9) | r | s | 5 | u | v | w | x | y |

### V. E. 3 family

🚩 Not reported yet. 6 ads headed *V. E. 3*, November 1889 - July 1892, arranging meetings and news (*Suis en Italie, absent un mois*; *Lundi, pas avant 6 1/2*). Only some words are enciphered, with a Vigenère cipher on the 25-letter alphabet without W and the key *CEAD* (shifts 2, 4, 0, 3), which starts again at C in each enciphered passage. The [C. H.](#c-h-family) ads of 1882-1886 use the same key.

The ads are in [to be reported/1889-1892 V. E. 3 family](<to be reported/1889-1892 V. E. 3 family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Key C (+2) | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b |
| Key E (+4) | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c | d |
| Key A (+0) | a | b | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z |
| Key D (+3) | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c |

### MI family

🚩 Not reported yet. 4 ads headed *MI*, September-October 1893, that mix code names in clear (*and, Bar, Bean, Cari, Coal, Dra de sam, Bran*) with enciphered words. A to Q are written with the alphabet backwards from r, and R to Z with the digits backwards.

The ads are in [to be reported/1893 MI family](<to be reported/1893 MI family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | r | q | p | o | n | m | l | k | j | i | h | g | f | e | d | c | b | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 |

### Louis family

🚩 Not reported yet. 3 ads to *Louis*, July-August 1884: a woman separated from him (*Tant fait souffrir que suis malade ... Abandonnez projet ou je me tue*; *Lettre à Douai*). A reversed alphabet that runs through the digits: A = o, B to K = 9 down to 0, L to W = m down to b, Z = q. One ad is only partly read.

The ads are in [to be reported/1884 Louis family](<to be reported/1884 Louis family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | o | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | m | l | k | j | i | h | g | f | e | d | c | b | q |

### Lili family

🚩 Not reported yet. 3 ads to or from *Lili*, December 1889 - February 1890. The vowels and N become digits and every other letter is replaced by the next letter of the alphabet; many words are abbreviated.

The ads are in [to be reported/1889-1890 Lili family](<to be reported/1889-1890 Lili family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 1 | c | d | e | 2 | g | h | i | 3 | k | l | m | n | 0 | 4 | q | r | s | t | u | 5 | w | x | y | z |

### 25 family

🚩 Not reported yet. 5 ads headed *25.*, September-October 1894, between a husband and wife: *Tous bien, enfants superbes, je t'aime et t'envoie baisers.* A Vigenère cipher with the two-letter key *CD*: the letters are shifted by 2 and 3 alternately along the 25-letter alphabet without W, the alternation running on across words. A few letters are wrong.

The ads are in [to be reported/1894 25 family](<to be reported/1894 25 family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Odd letters (+2) | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b |
| Even letters (+3) | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c |

### 2 family, 1898

🚩 Not reported yet. 3 ads headed *2.*, July-October 1898: short, pressing love notes (*Dis-moi ce que tu as. Pourquoi me fais-tu souffrir ?*). Each letter is written as its position in the alphabet plus one (A = 2 ... Z = 27); spaces separate the numbers of a word and colons or full stops separate the words, most of them abbreviated.

The ads are in [to be reported/1898 2 family](<to be reported/1898 2 family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |

### Simple keys

17 ads with keys of their own: Caesar shifts (some on the 25-letter alphabet without W), Atbash and variants, and a vowel substitution. The key of each ad is in the table below. Two more Caesar ads (18880812-97, +11, and 18990802-SB26, -1) are solved but not reported yet (🚩, in [to be reported/1880-1899 simple keys](<to be reported/1880-1899 simple keys/README.md>)).

The ads and their scans are in [1880-1899 simple keys](<1880-1899 simple keys/README.md>).

## Ads

| # | Date | Reference | Family | Key | File |
|---|---|---|---|---|---|
| 1 | Mardi 28.8.1877 | 18770828-VTAJ | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Mardi 28.8.1877 - 18770828-VTAJ.md](<to be reported/1877-1879 VTA family/Mardi 28.8.1877 - 18770828-VTAJ.md>) |
| 2 | Samedi 1.9.1877 | 18770901-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Samedi 1.9.1877 - 18770901-VTA.md](<to be reported/1877-1879 VTA family/Samedi 1.9.1877 - 18770901-VTA.md>) |
| 3 | Vendredi 14.9.1877 | 18770914-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Vendredi 14.9.1877 - 18770914-VTA.md](<to be reported/1877-1879 VTA family/Vendredi 14.9.1877 - 18770914-VTA.md>) |
| 4 | Mardi 18.9.1877 | 18770918-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Mardi 18.9.1877 - 18770918-VTA.md](<to be reported/1877-1879 VTA family/Mardi 18.9.1877 - 18770918-VTA.md>) |
| 5 | Jeudi 27.9.1877 | 18770927-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Jeudi 27.9.1877 - 18770927-VTA.md](<to be reported/1877-1879 VTA family/Jeudi 27.9.1877 - 18770927-VTA.md>) |
| 6 | Mercredi 3.10.1877 | 18771003-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Mercredi 3.10.1877 - 18771003-VTA.md](<to be reported/1877-1879 VTA family/Mercredi 3.10.1877 - 18771003-VTA.md>) |
| 7 | Jeudi 4.10.1877 | 18771004-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Jeudi 4.10.1877 - 18771004-VTA.md](<to be reported/1877-1879 VTA family/Jeudi 4.10.1877 - 18771004-VTA.md>) |
| 8 | Mardi 9.10.1877 | 18771009-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Mardi 9.10.1877 - 18771009-VTA.md](<to be reported/1877-1879 VTA family/Mardi 9.10.1877 - 18771009-VTA.md>) |
| 9 | Vendredi 12.10.1877 | 18771012-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Vendredi 12.10.1877 - 18771012-VTA.md](<to be reported/1877-1879 VTA family/Vendredi 12.10.1877 - 18771012-VTA.md>) |
| 10 | Mercredi 17.10.1877 | 18771017-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Mercredi 17.10.1877 - 18771017-VTA.md](<to be reported/1877-1879 VTA family/Mercredi 17.10.1877 - 18771017-VTA.md>) |
| 11 | Samedi 20.10.1877 | 18771020-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Samedi 20.10.1877 - 18771020-VTA.md](<to be reported/1877-1879 VTA family/Samedi 20.10.1877 - 18771020-VTA.md>) |
| 12 | Mardi 23.10.1877 | 18771023-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Mardi 23.10.1877 - 18771023-VTA.md](<to be reported/1877-1879 VTA family/Mardi 23.10.1877 - 18771023-VTA.md>) |
| 13 | Mercredi 31.10.1877 | 18771031-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Mercredi 31.10.1877 - 18771031-VTA.md](<to be reported/1877-1879 VTA family/Mercredi 31.10.1877 - 18771031-VTA.md>) |
| 14 | Mardi 6.11.1877 | 18771106-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Mardi 6.11.1877 - 18771106-VTA.md](<to be reported/1877-1879 VTA family/Mardi 6.11.1877 - 18771106-VTA.md>) |
| 15 | Vendredi 9.11.1877 | 18771109-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Vendredi 9.11.1877 - 18771109-VTA.md](<to be reported/1877-1879 VTA family/Vendredi 9.11.1877 - 18771109-VTA.md>) |
| 16 | Dimanche 11.11.1877 | 18771111-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Dimanche 11.11.1877 - 18771111-VTA.md](<to be reported/1877-1879 VTA family/Dimanche 11.11.1877 - 18771111-VTA.md>) |
| 17 | Vendredi 7.12.1877 | 18771207-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Vendredi 7.12.1877 - 18771207-VTA.md](<to be reported/1877-1879 VTA family/Vendredi 7.12.1877 - 18771207-VTA.md>) |
| 18 | Jeudi 20.12.1877 | 18771220-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Jeudi 20.12.1877 - 18771220-VTA.md](<to be reported/1877-1879 VTA family/Jeudi 20.12.1877 - 18771220-VTA.md>) |
| 19 | Samedi 22.12.1877 | 18771222-VTA | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h | [Samedi 22.12.1877 - 18771222-VTA.md](<to be reported/1877-1879 VTA family/Samedi 22.12.1877 - 18771222-VTA.md>) |
| 20 | Jeudi 26.12.1878 | 18781226-Valentin | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Jeudi 26.12.1878 - 18781226-Valentin.md](<to be reported/1877-1879 VTA family/Jeudi 26.12.1878 - 18781226-Valentin.md>) |
| 21 | Mardi 14.1.1879 | 18790114-Valentin | 🚩 [VTA](#vta-family) | homophonic: A=m B=n C=o/0 D=p E=8/7 F=q/9 G=r H=s I,J=t/u K=z/u L=v/g M=+ N=5/6 O=x P=y Q=a R=l/c/1 S=4/3/9/a T=2/1 U=d V=e W=f X=g Y=h (reading partly uncertain) | [Mardi 14.1.1879 - 18790114-Valentin.md](<to be reported/1877-1879 VTA family/Mardi 14.1.1879 - 18790114-Valentin.md>) |
| 22 | Dimanche 9.3.1879 | 18790309b | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Dimanche 9.3.1879 - 18790309b.md](<1879-1889 47 and 2 F. family/Dimanche 9.3.1879 - 18790309b.md>) |
| 23 | Mardi 11.3.1879 | 18790311b | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mardi 11.3.1879 - 18790311b.md](<1879-1889 47 and 2 F. family/Mardi 11.3.1879 - 18790311b.md>) |
| 24 | Mardi 18.3.1879 | 18790318 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Mardi 18.3.1879 - 18790318.md](<1879-1889 47 and 2 F. family/Mardi 18.3.1879 - 18790318.md>) |
| 25 | Jeudi 10.4.1879 | 18790410 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Jeudi 10.4.1879 - 18790410.md](<1879-1889 47 and 2 F. family/Jeudi 10.4.1879 - 18790410.md>) |
| 26 | Vendredi 8.8.1879 | 18790808-LGR | [L. R. G.](#l-r-g-family) | 0-9 = M T I S A N E R O U, other letters unchanged | [Vendredi 8.8.1879 - 18790808-LGR.md](<1879-1882 L. R. G. family/Vendredi 8.8.1879 - 18790808-LGR.md>) |
| 27 | Dimanche 10.8.1879 | 18790810 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Dimanche 10.8.1879 - 18790810.md](<1879-1889 47 and 2 F. family/Dimanche 10.8.1879 - 18790810.md>) |
| 28 | Samedi 16.8.1879 | 18790816-LRG | [L. R. G.](#l-r-g-family) | 0-9 = M T I S A N E R O U, other letters unchanged | [Samedi 16.8.1879 - 18790816-LRG.md](<1879-1882 L. R. G. family/Samedi 16.8.1879 - 18790816-LRG.md>) |
| 29 | Vendredi 29.8.1879 | 18790829-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Vendredi 29.8.1879 - 18790829-LRG.md](<1879-1882 L. R. G. family/Vendredi 29.8.1879 - 18790829-LRG.md>) |
| 30 | Mardi 2.9.1879 | 18790902-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Mardi 2.9.1879 - 18790902-LRG.md](<1879-1882 L. R. G. family/Mardi 2.9.1879 - 18790902-LRG.md>) |
| 31 | Lundi 15.9.1879 | 18790915-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Lundi 15.9.1879 - 18790915-LRG.md](<1879-1882 L. R. G. family/Lundi 15.9.1879 - 18790915-LRG.md>) |
| 32 | Jeudi 25.9.1879 | 18790925-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Jeudi 25.9.1879 - 18790925-LRG.md](<1879-1882 L. R. G. family/Jeudi 25.9.1879 - 18790925-LRG.md>) |
| 33 | Dimanche 5.10.1879 | 18791005-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Dimanche 5.10.1879 - 18791005-LRG.md](<1879-1882 L. R. G. family/Dimanche 5.10.1879 - 18791005-LRG.md>) |
| 34 | Mercredi 15.10.1879 | 18791015 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mercredi 15.10.1879 - 18791015.md](<1879-1889 47 and 2 F. family/Mercredi 15.10.1879 - 18791015.md>) |
| 35 | Mardi 25.11.1879 | 18791125-4747 | 🚩 [4747](#4747-family) | A=3 B=4 C=5 ... V=24 X=25 Y=26 Z=27 (alphabet without W, position + 2) | [Mardi 25.11.1879 - 18791125-4747.md](<to be reported/1879 4747 family/Mardi 25.11.1879 - 18791125-4747.md>) |
| 36 | Mercredi 3.12.1879 | 18791203 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mercredi 3.12.1879 - 18791203.md](<1879-1889 47 and 2 F. family/Mercredi 3.12.1879 - 18791203.md>) |
| 37 | Mercredi 10.12.1879 | 18791210-4747 | 🚩 [4747](#4747-family) | A=3 B=4 C=5 ... V=24 X=25 Y=26 Z=27 (alphabet without W, position + 2) | [Mercredi 10.12.1879 - 18791210-4747.md](<to be reported/1879 4747 family/Mercredi 10.12.1879 - 18791210-4747.md>) |
| 38 | Vendredi 19.12.1879 | 18791219-4747 | 🚩 [4747](#4747-family) | A=3 B=4 C=5 ... V=24 X=25 Y=26 Z=27 (alphabet without W, position + 2) | [Vendredi 19.12.1879 - 18791219-4747.md](<to be reported/1879 4747 family/Vendredi 19.12.1879 - 18791219-4747.md>) |
| 39 | Mardi 30.12.1879 | 18791230-4 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mardi 30.12.1879 - 18791230-4.md](<1879-1889 47 and 2 F. family/Mardi 30.12.1879 - 18791230-4.md>) |
| 40 | Lundi 5.7.1880 | 18800705-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Lundi 5.7.1880 - 18800705-LRG.md](<1879-1882 L. R. G. family/Lundi 5.7.1880 - 18800705-LRG.md>) |
| 41 | Vendredi 3.12.1880 | 18801203-EFGH | [Simple key](#simple-keys) | Atbash on 25-letter alphabet without W | [Vendredi 3.12.1880 - 18801203-EFGH.md](<1880-1899 simple keys/Vendredi 3.12.1880 - 18801203-EFGH.md>) |
| 42 | Mercredi 2.2.1881 | 18810202 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mercredi 2.2.1881 - 18810202.md](<1879-1889 47 and 2 F. family/Mercredi 2.2.1881 - 18810202.md>) |
| 43 | Jeudi 9.6.1881 | 18810609-8 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) | [Jeudi 9.6.1881 - 18810609-8.md](<1881-1887 one writer/Jeudi 9.6.1881 - 18810609-8.md>) |
| 44 | Dimanche 31.7.1881 | 18810731-LB48 | [Simple key](#simple-keys) | Atbash | [Dimanche 31.7.1881 - 18810731-LB48.md](<1880-1899 simple keys/Dimanche 31.7.1881 - 18810731-LB48.md>) |
| 45 | Mercredi 12.10.1881 | 18811012 | 🚩 [Berthe](#berthe-family) | A-Z = l k n f h j o p q e ? x u g i v y c d b s r ? ? t z (K, W, X not used) | [Mercredi 12.10.1881 - 18811012.md](<to be reported/1881-1882 Berthe family/Mercredi 12.10.1881 - 18811012.md>) |
| 46 | Lundi 7.11.1881 | 18811107 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Lundi 7.11.1881 - 18811107.md](<1879-1889 47 and 2 F. family/Lundi 7.11.1881 - 18811107.md>) |
| 47 | Samedi 19.11.1881 | 18811119-ZZ | 🚩 [Berthe](#berthe-family) | A-Z = l k n f h j o p q e ? x u g i v y c d b s r ? ? t z (K, W, X not used) (reading partly uncertain) | [Samedi 19.11.1881 - 18811119-ZZ.md](<to be reported/1881-1882 Berthe family/Samedi 19.11.1881 - 18811119-ZZ.md>) |
| 48 | Jeudi 9.3.1882 | 18820309-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) (reading partly uncertain) | [Jeudi 9.3.1882 - 18820309-7.md](<1881-1887 one writer/Jeudi 9.3.1882 - 18820309-7.md>) |
| 49 | Samedi 11.3.1882 | 18820311-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) | [Samedi 11.3.1882 - 18820311-7.md](<1881-1887 one writer/Samedi 11.3.1882 - 18820311-7.md>) |
| 50 | Samedi 6.5.1882 | 18820506-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) (reading partly uncertain) | [Samedi 6.5.1882 - 18820506-7.md](<1881-1887 one writer/Samedi 6.5.1882 - 18820506-7.md>) |
| 51 | Samedi 20.5.1882 | 18820520 | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Samedi 20.5.1882 - 18820520.md](<1882-1886 B family/Samedi 20.5.1882 - 18820520.md>) |
| 52 | Jeudi 1.6.1882 | 18820601-5 | 🚩 [Berthe](#berthe-family) | A-Z = l k n f h j o p q e ? x u g i v y c d b s r ? ? t z (K, W, X not used) (reading partly uncertain) | [Jeudi 1.6.1882 - 18820601-5.md](<to be reported/1881-1882 Berthe family/Jeudi 1.6.1882 - 18820601-5.md>) |
| 53 | Dimanche 4.6.1882 | 18820604-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Dimanche 4.6.1882 - 18820604-B.md](<1882-1886 B family/Dimanche 4.6.1882 - 18820604-B.md>) |
| 54 | Mardi 13.6.1882 | 18820613-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) | [Mardi 13.6.1882 - 18820613-7.md](<1881-1887 one writer/Mardi 13.6.1882 - 18820613-7.md>) |
| 55 | Jeudi 15.6.1882 | 18820615-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) (reading partly uncertain) | [Jeudi 15.6.1882 - 18820615-7.md](<1881-1887 one writer/Jeudi 15.6.1882 - 18820615-7.md>) |
| 56 | Samedi 1.7.1882 | 18820701-5 | 🚩 [Berthe](#berthe-family) | A-Z = l k n f h j o p q e ? x u g i v y c d b s r ? ? t z (K, W, X not used) | [Samedi 1.7.1882 - 18820701-5.md](<to be reported/1881-1882 Berthe family/Samedi 1.7.1882 - 18820701-5.md>) |
| 57 | Samedi 8.7.1882 | 18820708-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Samedi 8.7.1882 - 18820708-B.md](<1882-1886 B family/Samedi 8.7.1882 - 18820708-B.md>) |
| 58 | Vendredi 14.7.1882 | 18820714-M | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R U O, other letters unchanged | [Vendredi 14.7.1882 - 18820714-M.md](<1879-1882 L. R. G. family/Vendredi 14.7.1882 - 18820714-M.md>) |
| 59 | Mardi 18.7.1882 | 18820718 | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R U O, other letters unchanged | [Mardi 18.7.1882 - 18820718.md](<1879-1882 L. R. G. family/Mardi 18.7.1882 - 18820718.md>) |
| 60 | Samedi 22.7.1882 | 18820722 | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R U O, other letters unchanged | [Samedi 22.7.1882 - 18820722.md](<1879-1882 L. R. G. family/Samedi 22.7.1882 - 18820722.md>) |
| 61 | Mardi 22.8.1882 | 18820822-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Mardi 22.8.1882 - 18820822-B.md](<1882-1886 B family/Mardi 22.8.1882 - 18820822-B.md>) |
| 62 | Vendredi 8.9.1882 | 18820908-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Vendredi 8.9.1882 - 18820908-B.md](<1882-1886 B family/Vendredi 8.9.1882 - 18820908-B.md>) |
| 63 | Samedi 11.11.1882 | 18821111-CH | 🚩 [C. H.](#c-h-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3; ECAD in 1882) on the 25-letter alphabet without W | [Samedi 11.11.1882 - 18821111-CH.md](<to be reported/1882-1886 C. H. family/Samedi 11.11.1882 - 18821111-CH.md>) |
| 64 | Dimanche 24.12.1882 | 18821224-5 | 🚩 [Berthe](#berthe-family) | A-Z = l k n f h j o p q e ? x u g i v y c d b s r ? ? t z (K, W, X not used) | [Dimanche 24.12.1882 - 18821224-5.md](<to be reported/1881-1882 Berthe family/Dimanche 24.12.1882 - 18821224-5.md>) |
| 65 | Lundi 1.1.1883 | 18830101-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Lundi 1.1.1883 - 18830101-B.md](<1882-1886 B family/Lundi 1.1.1883 - 18830101-B.md>) |
| 66 | Vendredi 19.1.1883 | 18830119-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Vendredi 19.1.1883 - 18830119-B.md](<1882-1886 B family/Vendredi 19.1.1883 - 18830119-B.md>) |
| 67 | Mardi 20.2.1883 | 18830220-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 20.2.1883 - 18830220-7.md](<1881-1887 one writer/Mardi 20.2.1883 - 18830220-7.md>) |
| 68 | Samedi 24.2.1883 | 18830224-8 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 24.2.1883 - 18830224-8.md](<1881-1887 one writer/Samedi 24.2.1883 - 18830224-8.md>) |
| 69 | Dimanche 25.2.1883 | 18830225-YOU | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 25.2.1883 - 18830225-YOU.md](<1881-1887 one writer/Dimanche 25.2.1883 - 18830225-YOU.md>) |
| 70 | Mercredi 28.2.1883 | 18830228-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 28.2.1883 - 18830228-7.md](<1881-1887 one writer/Mercredi 28.2.1883 - 18830228-7.md>) |
| 71 | Jeudi 1.3.1883 | 18830301-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 1.3.1883 - 18830301-7.md](<1881-1887 one writer/Jeudi 1.3.1883 - 18830301-7.md>) |
| 72 | Vendredi 1.6.1883 | 18830601-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 1.6.1883 - 18830601-7.md](<1881-1887 one writer/Vendredi 1.6.1883 - 18830601-7.md>) |
| 73 | Dimanche 3.6.1883 | 18830603-8 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 3.6.1883 - 18830603-8.md](<1881-1887 one writer/Dimanche 3.6.1883 - 18830603-8.md>) |
| 74 | Mardi 5.6.1883 | 18830605-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 5.6.1883 - 18830605-7.md](<1881-1887 one writer/Mardi 5.6.1883 - 18830605-7.md>) |
| 75 | Jeudi 7.6.1883 | 18830607-8 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 7.6.1883 - 18830607-8.md](<1881-1887 one writer/Jeudi 7.6.1883 - 18830607-8.md>) |
| 76 | Mardi 12.6.1883 | 18830612-5 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 12.6.1883 - 18830612-5.md](<1881-1887 one writer/Mardi 12.6.1883 - 18830612-5.md>) |
| 77 | Dimanche 25.11.1883 | 18831125-J | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 25.11.1883 - 18831125-J.md](<1881-1887 one writer/Dimanche 25.11.1883 - 18831125-J.md>) |
| 78 | Mardi 27.11.1883 | 18831127-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 27.11.1883 - 18831127-A.md](<1881-1887 one writer/Mardi 27.11.1883 - 18831127-A.md>) |
| 79 | Jeudi 29.11.1883 | 18831129-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 29.11.1883 - 18831129-R.md](<1881-1887 one writer/Jeudi 29.11.1883 - 18831129-R.md>) |
| 80 | Vendredi 30.11.1883 | 18831130-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 30.11.1883 - 18831130-D.md](<1881-1887 one writer/Vendredi 30.11.1883 - 18831130-D.md>) |
| 81 | Samedi 1.12.1883 | 18831201-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 1.12.1883 - 18831201-I.md](<1881-1887 one writer/Samedi 1.12.1883 - 18831201-I.md>) |
| 82 | Lundi 3.12.1883 | 18831203-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 3.12.1883 - 18831203-N.md](<1881-1887 one writer/Lundi 3.12.1883 - 18831203-N.md>) |
| 83 | Mardi 4.12.1883 | 18831204-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 4.12.1883 - 18831204-D.md](<1881-1887 one writer/Mardi 4.12.1883 - 18831204-D.md>) |
| 84 | Mercredi 26.12.1883 | 18831226-J | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 26.12.1883 - 18831226-J.md](<1881-1887 one writer/Mercredi 26.12.1883 - 18831226-J.md>) |
| 85 | Vendredi 28.12.1883 | 18831228-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 28.12.1883 - 18831228-A.md](<1881-1887 one writer/Vendredi 28.12.1883 - 18831228-A.md>) |
| 86 | Dimanche 30.12.1883 | 18831230-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 30.12.1883 - 18831230-R.md](<1881-1887 one writer/Dimanche 30.12.1883 - 18831230-R.md>) |
| 87 | Mardi 1.1.1884 | 18840101-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Mardi 1.1.1884 - 18840101-B.md](<1882-1886 B family/Mardi 1.1.1884 - 18840101-B.md>) |
| 88 | Samedi 5.1.1884 | 18840105-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 5.1.1884 - 18840105-D.md](<1881-1887 one writer/Samedi 5.1.1884 - 18840105-D.md>) |
| 89 | Mardi 8.1.1884 | 18840108-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 8.1.1884 - 18840108-I.md](<1881-1887 one writer/Mardi 8.1.1884 - 18840108-I.md>) |
| 90 | Mercredi 9.1.1884 | 18840109-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 9.1.1884 - 18840109-N.md](<1881-1887 one writer/Mercredi 9.1.1884 - 18840109-N.md>) |
| 91 | Samedi 12.1.1884 | 18840112-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 12.1.1884 - 18840112-D.md](<1881-1887 one writer/Samedi 12.1.1884 - 18840112-D.md>) |
| 92 | Samedi 12.1.1884 | 18840112-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 12.1.1884 - 18840112-E.md](<1881-1887 one writer/Samedi 12.1.1884 - 18840112-E.md>) |
| 93 | Dimanche 13.1.1884 | 18840113-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Dimanche 13.1.1884 - 18840113-B.md](<1882-1886 B family/Dimanche 13.1.1884 - 18840113-B.md>) |
| 94 | Dimanche 13.1.1884 | 18840113-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 13.1.1884 - 18840113-E.md](<1881-1887 one writer/Dimanche 13.1.1884 - 18840113-E.md>) |
| 95 | Mardi 15.1.1884 | 18840115-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 15.1.1884 - 18840115-S.md](<1881-1887 one writer/Mardi 15.1.1884 - 18840115-S.md>) |
| 96 | Mercredi 16.1.1884 | 18840116-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 16.1.1884 - 18840116-T.md](<1881-1887 one writer/Mercredi 16.1.1884 - 18840116-T.md>) |
| 97 | Jeudi 17.1.1884 | 18840117-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 17.1.1884 - 18840117-T.md](<1881-1887 one writer/Jeudi 17.1.1884 - 18840117-T.md>) |
| 98 | Samedi 19.1.1884 | 18840119-U | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 19.1.1884 - 18840119-U.md](<1881-1887 one writer/Samedi 19.1.1884 - 18840119-U.md>) |
| 99 | Dimanche 20.1.1884 | 18840120-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 20.1.1884 - 18840120-I.md](<1881-1887 one writer/Dimanche 20.1.1884 - 18840120-I.md>) |
| 100 | Lundi 21.1.1884 | 18840121-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 21.1.1884 - 18840121-E.md](<1881-1887 one writer/Lundi 21.1.1884 - 18840121-E.md>) |
| 101 | Lundi 21.1.1884 | 18840121-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 21.1.1884 - 18840121-L.md](<1881-1887 one writer/Lundi 21.1.1884 - 18840121-L.md>) |
| 102 | Vendredi 25.1.1884 | 18840125-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 25.1.1884 - 18840125-I.md](<1881-1887 one writer/Vendredi 25.1.1884 - 18840125-I.md>) |
| 103 | Lundi 28.1.1884 | 18840128-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 28.1.1884 - 18840128-S.md](<1881-1887 one writer/Lundi 28.1.1884 - 18840128-S.md>) |
| 104 | Mardi 19.2.1884 | 18840219-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 19.2.1884 - 18840219-H.md](<1881-1887 one writer/Mardi 19.2.1884 - 18840219-H.md>) |
| 105 | Dimanche 24.2.1884 | 18840224-0 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 24.2.1884 - 18840224-0.md](<1881-1887 one writer/Dimanche 24.2.1884 - 18840224-0.md>) |
| 106 | Mardi 26.2.1884 | 18840226-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 26.2.1884 - 18840226-T.md](<1881-1887 one writer/Mardi 26.2.1884 - 18840226-T.md>) |
| 107 | Mercredi 27.2.1884 | 18840227-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 27.2.1884 - 18840227-E.md](<1881-1887 one writer/Mercredi 27.2.1884 - 18840227-E.md>) |
| 108 | Jeudi 28.2.1884 | 18840228-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 28.2.1884 - 18840228-L.md](<1881-1887 one writer/Jeudi 28.2.1884 - 18840228-L.md>) |
| 109 | Vendredi 29.2.1884 | 18840229-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 29.2.1884 - 18840229-D.md](<1881-1887 one writer/Vendredi 29.2.1884 - 18840229-D.md>) |
| 110 | Lundi 3.3.1884 | 18840303-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 3.3.1884 - 18840303-E.md](<1881-1887 one writer/Lundi 3.3.1884 - 18840303-E.md>) |
| 111 | Mardi 4.3.1884 | 18840304-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 4.3.1884 - 18840304-H.md](<1881-1887 one writer/Mardi 4.3.1884 - 18840304-H.md>) |
| 112 | Jeudi 6.3.1884 | 18840306-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 6.3.1884 - 18840306-O.md](<1881-1887 one writer/Jeudi 6.3.1884 - 18840306-O.md>) |
| 113 | Vendredi 7.3.1884 | 18840307-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 7.3.1884 - 18840307-L.md](<1881-1887 one writer/Vendredi 7.3.1884 - 18840307-L.md>) |
| 114 | Samedi 8.3.1884 | 18840308-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 8.3.1884 - 18840308-L.md](<1881-1887 one writer/Samedi 8.3.1884 - 18840308-L.md>) |
| 115 | Mardi 11.3.1884 | 18840311-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 11.3.1884 - 18840311-A.md](<1881-1887 one writer/Mardi 11.3.1884 - 18840311-A.md>) |
| 116 | Mercredi 12.3.1884 | 18840312-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 12.3.1884 - 18840312-N.md](<1881-1887 one writer/Mercredi 12.3.1884 - 18840312-N.md>) |
| 117 | Jeudi 13.3.1884 | 18840313-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 13.3.1884 - 18840313-D.md](<1881-1887 one writer/Jeudi 13.3.1884 - 18840313-D.md>) |
| 118 | Vendredi 14.3.1884 | 18840314-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 14.3.1884 - 18840314-E.md](<1881-1887 one writer/Vendredi 14.3.1884 - 18840314-E.md>) |
| 119 | Samedi 15.3.1884 | 18840315-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 15.3.1884 - 18840315-H.md](<1881-1887 one writer/Samedi 15.3.1884 - 18840315-H.md>) |
| 120 | Mardi 18.3.1884 | 18840318-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 18.3.1884 - 18840318-O.md](<1881-1887 one writer/Mardi 18.3.1884 - 18840318-O.md>) |
| 121 | Mercredi 19.3.1884 | 18840319-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 19.3.1884 - 18840319-T.md](<1881-1887 one writer/Mercredi 19.3.1884 - 18840319-T.md>) |
| 122 | Dimanche 23.3.1884 | 18840323a-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 23.3.1884 - 18840323a-E.md](<1881-1887 one writer/Dimanche 23.3.1884 - 18840323a-E.md>) |
| 123 | Dimanche 23.3.1884 | 18840323b-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 23.3.1884 - 18840323b-E.md](<1881-1887 one writer/Dimanche 23.3.1884 - 18840323b-E.md>) |
| 124 | Lundi 31.3.1884 | 18840331-CH | 🚩 [C. H.](#c-h-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3; ECAD in 1882) on the 25-letter alphabet without W (reading partly uncertain) | [Lundi 31.3.1884 - 18840331-CH.md](<to be reported/1882-1886 C. H. family/Lundi 31.3.1884 - 18840331-CH.md>) |
| 125 | Dimanche 27.4.1884 | 18840427-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 27.4.1884 - 18840427-H.md](<1881-1887 one writer/Dimanche 27.4.1884 - 18840427-H.md>) |
| 126 | Mardi 29.4.1884 | 18840429-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 29.4.1884 - 18840429-O.md](<1881-1887 one writer/Mardi 29.4.1884 - 18840429-O.md>) |
| 127 | Jeudi 1.5.1884 | 18840501-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 1.5.1884 - 18840501-T.md](<1881-1887 one writer/Jeudi 1.5.1884 - 18840501-T.md>) |
| 128 | Samedi 3.5.1884 | 18840503-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 3.5.1884 - 18840503-E.md](<1881-1887 one writer/Samedi 3.5.1884 - 18840503-E.md>) |
| 129 | Lundi 5.5.1884 | 18840505-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 5.5.1884 - 18840505-L.md](<1881-1887 one writer/Lundi 5.5.1884 - 18840505-L.md>) |
| 130 | Samedi 31.5.1884 | 18840531-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 31.5.1884 - 18840531-A.md](<1881-1887 one writer/Samedi 31.5.1884 - 18840531-A.md>) |
| 131 | Samedi 31.5.1884 | 18840531-J | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 31.5.1884 - 18840531-J.md](<1881-1887 one writer/Samedi 31.5.1884 - 18840531-J.md>) |
| 132 | Lundi 2.6.1884 | 18840602-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 2.6.1884 - 18840602-R.md](<1881-1887 one writer/Lundi 2.6.1884 - 18840602-R.md>) |
| 133 | Mercredi 4.6.1884 | 18840604-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 4.6.1884 - 18840604-D.md](<1881-1887 one writer/Mercredi 4.6.1884 - 18840604-D.md>) |
| 134 | Jeudi 5.6.1884 | 18840605-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 5.6.1884 - 18840605-I.md](<1881-1887 one writer/Jeudi 5.6.1884 - 18840605-I.md>) |
| 135 | Dimanche 8.6.1884 | 18840608-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 8.6.1884 - 18840608-N.md](<1881-1887 one writer/Dimanche 8.6.1884 - 18840608-N.md>) |
| 136 | Lundi 9.6.1884 | 18840609-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 9.6.1884 - 18840609-D.md](<1881-1887 one writer/Lundi 9.6.1884 - 18840609-D.md>) |
| 137 | Lundi 9.6.1884 | 18840609-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 9.6.1884 - 18840609-E.md](<1881-1887 one writer/Lundi 9.6.1884 - 18840609-E.md>) |
| 138 | Mercredi 11.6.1884 | 18840611-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 11.6.1884 - 18840611-S.md](<1881-1887 one writer/Mercredi 11.6.1884 - 18840611-S.md>) |
| 139 | Jeudi 12.6.1884 | 18840612-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 12.6.1884 - 18840612-T.md](<1881-1887 one writer/Jeudi 12.6.1884 - 18840612-T.md>) |
| 140 | Vendredi 13.6.1884 | 18840613-U | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 13.6.1884 - 18840613-U.md](<1881-1887 one writer/Vendredi 13.6.1884 - 18840613-U.md>) |
| 141 | Dimanche 27.7.1884 | 18840727-LOUIS | 🚩 [Louis](#louis-family) | A=o, B-K = 9 8 7 6 5 4 3 2 1 0, L-W = m l k j i h g f e d c b, Z=q (reversed alphabet through the digits) (reading partly uncertain) | [Dimanche 27.7.1884 - 18840727-LOUIS.md](<to be reported/1884 Louis family/Dimanche 27.7.1884 - 18840727-LOUIS.md>) |
| 142 | Mercredi 30.7.1884 | 18840730-CH | 🚩 [C. H.](#c-h-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3; ECAD in 1882) on the 25-letter alphabet without W (reading partly uncertain) | [Mercredi 30.7.1884 - 18840730-CH.md](<to be reported/1882-1886 C. H. family/Mercredi 30.7.1884 - 18840730-CH.md>) |
| 143 | Vendredi 1.8.1884 | 18840801-Louis | 🚩 [Louis](#louis-family) | A=o, B-K = 9 8 7 6 5 4 3 2 1 0, L-W = m l k j i h g f e d c b, Z=q (reversed alphabet through the digits) | [Vendredi 1.8.1884 - 18840801-Louis.md](<to be reported/1884 Louis family/Vendredi 1.8.1884 - 18840801-Louis.md>) |
| 144 | Mardi 5.8.1884 | 18840805-CH | 🚩 [C. H.](#c-h-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3; ECAD in 1882) on the 25-letter alphabet without W | [Mardi 5.8.1884 - 18840805-CH.md](<to be reported/1882-1886 C. H. family/Mardi 5.8.1884 - 18840805-CH.md>) |
| 145 | Dimanche 10.8.1884 | 18840810-Louis | 🚩 [Louis](#louis-family) | A=o, B-K = 9 8 7 6 5 4 3 2 1 0, L-W = m l k j i h g f e d c b, Z=q (reversed alphabet through the digits) (reading partly uncertain) | [Dimanche 10.8.1884 - 18840810-Louis.md](<to be reported/1884 Louis family/Dimanche 10.8.1884 - 18840810-Louis.md>) |
| 146 | Dimanche 5.10.1884 | 18841005-J | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 5.10.1884 - 18841005-J.md](<1881-1887 one writer/Dimanche 5.10.1884 - 18841005-J.md>) |
| 147 | Jeudi 6.11.1884 | 18841106 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Jeudi 6.11.1884 - 18841106.md](<1879-1889 47 and 2 F. family/Jeudi 6.11.1884 - 18841106.md>) |
| 148 | Jeudi 13.11.1884 | 18841113-78 | [Simple key](#simple-keys) | Caesar -2 | [Jeudi 13.11.1884 - 18841113-78.md](<1880-1899 simple keys/Jeudi 13.11.1884 - 18841113-78.md>) |
| 149 | Dimanche 14.12.1884 | 18841214 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 14.12.1884 - 18841214.md](<1881-1887 one writer/Dimanche 14.12.1884 - 18841214.md>) |
| 150 | Mardi 16.12.1884 | 18841216-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 16.12.1884 - 18841216-R.md](<1881-1887 one writer/Mardi 16.12.1884 - 18841216-R.md>) |
| 151 | Samedi 20.12.1884 | 18841220-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 20.12.1884 - 18841220-E.md](<1881-1887 one writer/Samedi 20.12.1884 - 18841220-E.md>) |
| 152 | Dimanche 21.12.1884 | 18841221-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 21.12.1884 - 18841221-S.md](<1881-1887 one writer/Dimanche 21.12.1884 - 18841221-S.md>) |
| 153 | Mercredi 24.12.1884 | 18841224-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 24.12.1884 - 18841224-A.md](<1881-1887 one writer/Mercredi 24.12.1884 - 18841224-A.md>) |
| 154 | Mercredi 24.12.1884 | 18841224-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 24.12.1884 - 18841224-R.md](<1881-1887 one writer/Mercredi 24.12.1884 - 18841224-R.md>) |
| 155 | Jeudi 25.12.1884 | 18841225-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 25.12.1884 - 18841225-D.md](<1881-1887 one writer/Jeudi 25.12.1884 - 18841225-D.md>) |
| 156 | Samedi 27.12.1884 | 18841227-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 27.12.1884 - 18841227-O.md](<1881-1887 one writer/Samedi 27.12.1884 - 18841227-O.md>) |
| 157 | Dimanche 28.12.1884 | 18841228-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 28.12.1884 - 18841228-R.md](<1881-1887 one writer/Dimanche 28.12.1884 - 18841228-R.md>) |
| 158 | Samedi 7.2.1885 | 18850207 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 7.2.1885 - 18850207.md](<1881-1887 one writer/Samedi 7.2.1885 - 18850207.md>) |
| 159 | Lundi 9.2.1885 | 18850209-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 9.2.1885 - 18850209-E.md](<1881-1887 one writer/Lundi 9.2.1885 - 18850209-E.md>) |
| 160 | Lundi 9.2.1885 | 18850209-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 9.2.1885 - 18850209-M.md](<1881-1887 one writer/Lundi 9.2.1885 - 18850209-M.md>) |
| 161 | Mercredi 11.2.1885 | 18850211-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 11.2.1885 - 18850211-M.md](<1881-1887 one writer/Mercredi 11.2.1885 - 18850211-M.md>) |
| 162 | Jeudi 12.2.1885 | 18850212-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 12.2.1885 - 18850212-E.md](<1881-1887 one writer/Jeudi 12.2.1885 - 18850212-E.md>) |
| 163 | Vendredi 13.2.1885 | 18850213-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 13.2.1885 - 18850213-A.md](<1881-1887 one writer/Vendredi 13.2.1885 - 18850213-A.md>) |
| 164 | Samedi 14.2.1885 | 18850214-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 14.2.1885 - 18850214-D.md](<1881-1887 one writer/Samedi 14.2.1885 - 18850214-D.md>) |
| 165 | Dimanche 15.2.1885 | 18850215-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 15.2.1885 - 18850215-D.md](<1881-1887 one writer/Dimanche 15.2.1885 - 18850215-D.md>) |
| 166 | Lundi 16.2.1885 | 18850216-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 16.2.1885 - 18850216-R.md](<1881-1887 one writer/Lundi 16.2.1885 - 18850216-R.md>) |
| 167 | Mardi 17.2.1885 | 18850217-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 17.2.1885 - 18850217-E.md](<1881-1887 one writer/Mardi 17.2.1885 - 18850217-E.md>) |
| 168 | Mercredi 18.2.1885 | 18850218-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 18.2.1885 - 18850218-T.md](<1881-1887 one writer/Mercredi 18.2.1885 - 18850218-T.md>) |
| 169 | Vendredi 1.5.1885 | 18850501-F | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 1.5.1885 - 18850501-F.md](<1881-1887 one writer/Vendredi 1.5.1885 - 18850501-F.md>) |
| 170 | Lundi 4.5.1885 | 18850504-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 4.5.1885 - 18850504-E.md](<1881-1887 one writer/Lundi 4.5.1885 - 18850504-E.md>) |
| 171 | Lundi 4.5.1885 | 18850504-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 4.5.1885 - 18850504-M.md](<1881-1887 one writer/Lundi 4.5.1885 - 18850504-M.md>) |
| 172 | Mardi 5.5.1885 | 18850505-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 5.5.1885 - 18850505-M.md](<1881-1887 one writer/Mardi 5.5.1885 - 18850505-M.md>) |
| 173 | Jeudi 28.5.1885 | 18850528-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 28.5.1885 - 18850528-H.md](<1881-1887 one writer/Jeudi 28.5.1885 - 18850528-H.md>) |
| 174 | Samedi 30.5.1885 | 18850530-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 30.5.1885 - 18850530-O.md](<1881-1887 one writer/Samedi 30.5.1885 - 18850530-O.md>) |
| 175 | Dimanche 31.5.1885 | 18850531-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 31.5.1885 - 18850531-T.md](<1881-1887 one writer/Dimanche 31.5.1885 - 18850531-T.md>) |
| 176 | Mercredi 3.6.1885 | 18850603-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 3.6.1885 - 18850603-E.md](<1881-1887 one writer/Mercredi 3.6.1885 - 18850603-E.md>) |
| 177 | Samedi 6.6.1885 | 18850606-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 6.6.1885 - 18850606-D.md](<1881-1887 one writer/Samedi 6.6.1885 - 18850606-D.md>) |
| 178 | Samedi 6.6.1885 | 18850606-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 6.6.1885 - 18850606-L.md](<1881-1887 one writer/Samedi 6.6.1885 - 18850606-L.md>) |
| 179 | Dimanche 7.6.1885 | 18850607-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 7.6.1885 - 18850607-H.md](<1881-1887 one writer/Dimanche 7.6.1885 - 18850607-H.md>) |
| 180 | Mardi 9.6.1885 | 18850609-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 9.6.1885 - 18850609-O.md](<1881-1887 one writer/Mardi 9.6.1885 - 18850609-O.md>) |
| 181 | Mercredi 10.6.1885 | 18850610-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 10.6.1885 - 18850610-L.md](<1881-1887 one writer/Mercredi 10.6.1885 - 18850610-L.md>) |
| 182 | Mardi 16.6.1885 | 18850616-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 16.6.1885 - 18850616-L.md](<1881-1887 one writer/Mardi 16.6.1885 - 18850616-L.md>) |
| 183 | Jeudi 18.6.1885 | 18850618-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 18.6.1885 - 18850618-A.md](<1881-1887 one writer/Jeudi 18.6.1885 - 18850618-A.md>) |
| 184 | Vendredi 19.6.1885 | 18850619-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 19.6.1885 - 18850619-N.md](<1881-1887 one writer/Vendredi 19.6.1885 - 18850619-N.md>) |
| 185 | Samedi 20.6.1885 | 18850620-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 20.6.1885 - 18850620-D.md](<1881-1887 one writer/Samedi 20.6.1885 - 18850620-D.md>) |
| 186 | Dimanche 21.6.1885 | 18850621-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 21.6.1885 - 18850621-E.md](<1881-1887 one writer/Dimanche 21.6.1885 - 18850621-E.md>) |
| 187 | Mardi 23.6.1885 | 18850623-J | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 23.6.1885 - 18850623-J.md](<1881-1887 one writer/Mardi 23.6.1885 - 18850623-J.md>) |
| 188 | Jeudi 25.6.1885 | 18850625-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 25.6.1885 - 18850625-E.md](<1881-1887 one writer/Jeudi 25.6.1885 - 18850625-E.md>) |
| 189 | Vendredi 3.7.1885 | 18850703-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Vendredi 3.7.1885 - 18850703-B.md](<1882-1886 B family/Vendredi 3.7.1885 - 18850703-B.md>) |
| 190 | Mardi 20.10.1885 | 18851020-22 | [Simple key](#simple-keys) | Caesar -2 | [Mardi 20.10.1885 - 18851020-22.md](<1880-1899 simple keys/Mardi 20.10.1885 - 18851020-22.md>) |
| 191 | Samedi 28.11.1885 | 18851128-P | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 28.11.1885 - 18851128-P.md](<1881-1887 one writer/Samedi 28.11.1885 - 18851128-P.md>) |
| 192 | Lundi 30.11.1885 | 18851130-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 30.11.1885 - 18851130-O.md](<1881-1887 one writer/Lundi 30.11.1885 - 18851130-O.md>) |
| 193 | Mardi 1.12.1885 | 18851201-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 1.12.1885 - 18851201-S.md](<1881-1887 one writer/Mardi 1.12.1885 - 18851201-S.md>) |
| 194 | Jeudi 3.12.1885 | 18851203-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 3.12.1885 - 18851203-T.md](<1881-1887 one writer/Jeudi 3.12.1885 - 18851203-T.md>) |
| 195 | Samedi 5.12.1885 | 18851205-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 5.12.1885 - 18851205-R.md](<1881-1887 one writer/Samedi 5.12.1885 - 18851205-R.md>) |
| 196 | Vendredi 1.1.1886 | 18860101-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Vendredi 1.1.1886 - 18860101-B.md](<1882-1886 B family/Vendredi 1.1.1886 - 18860101-B.md>) |
| 197 | Dimanche 3.1.1886 | 18860103-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 3.1.1886 - 18860103-R.md](<1881-1887 one writer/Dimanche 3.1.1886 - 18860103-R.md>) |
| 198 | Lundi 4.1.1886 | 18860104-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 4.1.1886 - 18860104-D.md](<1881-1887 one writer/Lundi 4.1.1886 - 18860104-D.md>) |
| 199 | Vendredi 8.1.1886 | 18860108-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 8.1.1886 - 18860108-I.md](<1881-1887 one writer/Vendredi 8.1.1886 - 18860108-I.md>) |
| 200 | Dimanche 10.1.1886 | 18860110-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 10.1.1886 - 18860110-N.md](<1881-1887 one writer/Dimanche 10.1.1886 - 18860110-N.md>) |
| 201 | Lundi 18.1.1886 | 18860118-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 18.1.1886 - 18860118-D.md](<1881-1887 one writer/Lundi 18.1.1886 - 18860118-D.md>) |
| 202 | Jeudi 21.1.1886 | 18860121-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 21.1.1886 - 18860121-E.md](<1881-1887 one writer/Jeudi 21.1.1886 - 18860121-E.md>) |
| 203 | Vendredi 22.1.1886 | 18860122-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 22.1.1886 - 18860122-S.md](<1881-1887 one writer/Vendredi 22.1.1886 - 18860122-S.md>) |
| 204 | Vendredi 22.1.1886 | 18860122-2Fev | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Vendredi 22.1.1886 - 18860122-2Fev.md](<1879-1889 47 and 2 F. family/Vendredi 22.1.1886 - 18860122-2Fev.md>) |
| 205 | Dimanche 24.1.1886 | 18860124-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 24.1.1886 - 18860124-T.md](<1881-1887 one writer/Dimanche 24.1.1886 - 18860124-T.md>) |
| 206 | Jeudi 28.1.1886 | 18860128-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 28.1.1886 - 18860128-I.md](<1881-1887 one writer/Jeudi 28.1.1886 - 18860128-I.md>) |
| 207 | Samedi 30.1.1886 | 18860130-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 30.1.1886 - 18860130-L.md](<1881-1887 one writer/Samedi 30.1.1886 - 18860130-L.md>) |
| 208 | Mardi 2.2.1886 | 18860202-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 2.2.1886 - 18860202-E.md](<1881-1887 one writer/Mardi 2.2.1886 - 18860202-E.md>) |
| 209 | Dimanche 7.3.1886 | 18860307-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Dimanche 7.3.1886 - 18860307-2F.md](<1879-1889 47 and 2 F. family/Dimanche 7.3.1886 - 18860307-2F.md>) |
| 210 | Dimanche 28.3.1886 | 18860328-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 28.3.1886 - 18860328-T.md](<1881-1887 one writer/Dimanche 28.3.1886 - 18860328-T.md>) |
| 211 | Mardi 30.3.1886 | 18860330-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 30.3.1886 - 18860330-A.md](<1881-1887 one writer/Mardi 30.3.1886 - 18860330-A.md>) |
| 212 | Jeudi 1.4.1886 | 18860401-B | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 1.4.1886 - 18860401-B.md](<1881-1887 one writer/Jeudi 1.4.1886 - 18860401-B.md>) |
| 213 | Samedi 3.4.1886 | 18860403-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 3.4.1886 - 18860403-L.md](<1881-1887 one writer/Samedi 3.4.1886 - 18860403-L.md>) |
| 214 | Lundi 5.4.1886 | 18860405-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 5.4.1886 - 18860405-E.md](<1881-1887 one writer/Lundi 5.4.1886 - 18860405-E.md>) |
| 215 | Mardi 6.4.1886 | 18860406-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 6.4.1886 - 18860406-A.md](<1881-1887 one writer/Mardi 6.4.1886 - 18860406-A.md>) |
| 216 | Jeudi 8.4.1886 | 18860408-U | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 8.4.1886 - 18860408-U.md](<1881-1887 one writer/Jeudi 8.4.1886 - 18860408-U.md>) |
| 217 | Samedi 10.4.1886 | 18860410-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 10.4.1886 - 18860410-S.md](<1881-1887 one writer/Samedi 10.4.1886 - 18860410-S.md>) |
| 218 | Samedi 8.5.1886 | 18860508-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Samedi 8.5.1886 - 18860508-2F.md](<1879-1889 47 and 2 F. family/Samedi 8.5.1886 - 18860508-2F.md>) |
| 219 | Samedi 15.5.1886 | 18860515-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Samedi 15.5.1886 - 18860515-2F.md](<1879-1889 47 and 2 F. family/Samedi 15.5.1886 - 18860515-2F.md>) |
| 220 | Samedi 29.5.1886 | 18860529-P | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 29.5.1886 - 18860529-P.md](<1881-1887 one writer/Samedi 29.5.1886 - 18860529-P.md>) |
| 221 | Lundi 31.5.1886 | 18860531-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 31.5.1886 - 18860531-E.md](<1881-1887 one writer/Lundi 31.5.1886 - 18860531-E.md>) |
| 222 | Mercredi 2.6.1886 | 18860602-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 2.6.1886 - 18860602-T.md](<1881-1887 one writer/Mercredi 2.6.1886 - 18860602-T.md>) |
| 223 | Vendredi 4.6.1886 | 18860604-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 4.6.1886 - 18860604-I.md](<1881-1887 one writer/Vendredi 4.6.1886 - 18860604-I.md>) |
| 224 | Samedi 5.6.1886 | 18860605-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 5.6.1886 - 18860605-T.md](<1881-1887 one writer/Samedi 5.6.1886 - 18860605-T.md>) |
| 225 | Mardi 8.6.1886 | 18860608-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 8.6.1886 - 18860608-M.md](<1881-1887 one writer/Mardi 8.6.1886 - 18860608-M.md>) |
| 226 | Jeudi 10.6.1886 | 18860610-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 10.6.1886 - 18860610-O.md](<1881-1887 one writer/Jeudi 10.6.1886 - 18860610-O.md>) |
| 227 | Dimanche 13.6.1886 | 18860613-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 13.6.1886 - 18860613-T.md](<1881-1887 one writer/Dimanche 13.6.1886 - 18860613-T.md>) |
| 228 | Mardi 29.6.1886 | 18860629-CH | 🚩 [C. H.](#c-h-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3; ECAD in 1882) on the 25-letter alphabet without W (reading partly uncertain) | [Mardi 29.6.1886 - 18860629-CH.md](<to be reported/1882-1886 C. H. family/Mardi 29.6.1886 - 18860629-CH.md>) |
| 229 | Vendredi 26.11.1886 | 18861126-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 26.11.1886 - 18861126-E.md](<1881-1887 one writer/Vendredi 26.11.1886 - 18861126-E.md>) |
| 230 | Samedi 27.11.1886 | 18861127-P | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 27.11.1886 - 18861127-P.md](<1881-1887 one writer/Samedi 27.11.1886 - 18861127-P.md>) |
| 231 | Mardi 30.11.1886 | 18861130-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 30.11.1886 - 18861130-I.md](<1881-1887 one writer/Mardi 30.11.1886 - 18861130-I.md>) |
| 232 | Jeudi 2.12.1886 | 18861202-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 2.12.1886 - 18861202-N.md](<1881-1887 one writer/Jeudi 2.12.1886 - 18861202-N.md>) |
| 233 | Samedi 4.12.1886 | 18861204-G | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 4.12.1886 - 18861204-G.md](<1881-1887 one writer/Samedi 4.12.1886 - 18861204-G.md>) |
| 234 | Mercredi 15.12.1886 | 18861215-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 15.12.1886 - 18861215-M.md](<1881-1887 one writer/Mercredi 15.12.1886 - 18861215-M.md>) |
| 235 | Vendredi 17.12.1886 | 18861217-G | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 17.12.1886 - 18861217-G.md](<1881-1887 one writer/Vendredi 17.12.1886 - 18861217-G.md>) |
| 236 | Vendredi 17.12.1886 | 18861217-U | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 17.12.1886 - 18861217-U.md](<1881-1887 one writer/Vendredi 17.12.1886 - 18861217-U.md>) |
| 237 | Samedi 18.12.1886 | 18861218-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 18.12.1886 - 18861218-E.md](<1881-1887 one writer/Samedi 18.12.1886 - 18861218-E.md>) |
| 238 | Dimanche 19.12.1886 | 18861219-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 19.12.1886 - 18861219-T.md](<1881-1887 one writer/Dimanche 19.12.1886 - 18861219-T.md>) |
| 239 | Jeudi 23.12.1886 | 18861223-1 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 23.12.1886 - 18861223-1.md](<1881-1887 one writer/Jeudi 23.12.1886 - 18861223-1.md>) |
| 240 | Jeudi 30.12.1886 | 18861230-1 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 30.12.1886 - 18861230-1.md](<1881-1887 one writer/Jeudi 30.12.1886 - 18861230-1.md>) |
| 241 | Samedi 1.1.1887 | 18870101-2 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 1.1.1887 - 18870101-2.md](<1881-1887 one writer/Samedi 1.1.1887 - 18870101-2.md>) |
| 242 | Mardi 4.1.1887 | 18870104-3 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 4.1.1887 - 18870104-3.md](<1881-1887 one writer/Mardi 4.1.1887 - 18870104-3.md>) |
| 243 | Vendredi 7.1.1887 | 18870107-F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Vendredi 7.1.1887 - 18870107-F.md](<1879-1889 47 and 2 F. family/Vendredi 7.1.1887 - 18870107-F.md>) |
| 244 | Samedi 8.1.1887 | 18870108-4 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 8.1.1887 - 18870108-4.md](<1881-1887 one writer/Samedi 8.1.1887 - 18870108-4.md>) |
| 245 | Mardi 11.1.1887 | 18870111-5 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 11.1.1887 - 18870111-5.md](<1881-1887 one writer/Mardi 11.1.1887 - 18870111-5.md>) |
| 246 | Jeudi 13.1.1887 | 18870113-6 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 13.1.1887 - 18870113-6.md](<1881-1887 one writer/Jeudi 13.1.1887 - 18870113-6.md>) |
| 247 | Mardi 18.1.1887 | 18870118-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 18.1.1887 - 18870118-7.md](<1881-1887 one writer/Mardi 18.1.1887 - 18870118-7.md>) |
| 248 | Jeudi 20.1.1887 | 18870120-8 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 20.1.1887 - 18870120-8.md](<1881-1887 one writer/Jeudi 20.1.1887 - 18870120-8.md>) |
| 249 | Vendredi 21.1.1887 | 18870121-9 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 21.1.1887 - 18870121-9.md](<1881-1887 one writer/Vendredi 21.1.1887 - 18870121-9.md>) |
| 250 | Dimanche 23.1.1887 | 18870123-1 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 23.1.1887 - 18870123-1.md](<1881-1887 one writer/Dimanche 23.1.1887 - 18870123-1.md>) |
| 251 | Mardi 25.1.1887 | 18870125-2 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Mardi 25.1.1887 - 18870125-2.md](<1879-1889 47 and 2 F. family/Mardi 25.1.1887 - 18870125-2.md>) |
| 252 | Mardi 25.1.1887 | 18870125-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mardi 25.1.1887 - 18870125-2F.md](<1879-1889 47 and 2 F. family/Mardi 25.1.1887 - 18870125-2F.md>) |
| 253 | Vendredi 20.4.1888 | 18880420-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Vendredi 20.4.1888 - 18880420-2F.md](<1879-1889 47 and 2 F. family/Vendredi 20.4.1888 - 18880420-2F.md>) |
| 254 | Vendredi 3.8.1888 | 18880803-930 | [Simple key](#simple-keys) | Caesar +11 (reading partly uncertain) | [Vendredi 3.8.1888 - 18880803-930.md](<1880-1899 simple keys/Vendredi 3.8.1888 - 18880803-930.md>) |
| 255 | Dimanche 12.8.1888 | 18880812-97 | 🚩 [Simple key](#simple-keys) | Caesar +11 (reading partly uncertain) | [Dimanche 12.8.1888 - 18880812-97.md](<to be reported/1880-1899 simple keys/Dimanche 12.8.1888 - 18880812-97.md>) |
| 256 | Dimanche 28.10.1888 | 18881028-Fin | [Simple key](#simple-keys) | Caesar +1 on 25-letter alphabet without W | [Dimanche 28.10.1888 - 18881028-Fin.md](<1880-1899 simple keys/Dimanche 28.10.1888 - 18881028-Fin.md>) |
| 257 | Dimanche 6.1.1889 | 18890106 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Dimanche 6.1.1889 - 18890106.md](<1879-1889 47 and 2 F. family/Dimanche 6.1.1889 - 18890106.md>) |
| 258 | Mercredi 9.1.1889 | 18890109-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mercredi 9.1.1889 - 18890109-2F.md](<1879-1889 47 and 2 F. family/Mercredi 9.1.1889 - 18890109-2F.md>) |
| 259 | Jeudi 6.6.1889 | 18890606-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Jeudi 6.6.1889 - 18890606-2F.md](<1879-1889 47 and 2 F. family/Jeudi 6.6.1889 - 18890606-2F.md>) |
| 260 | Samedi 19.10.1889 | 18891019-CHERY | 🚩 [CHERY](#chery-family) | alphabet without W numbered from O: O=1 P=2 ... Z=11, A=12 B=13 ... N=25 | [Samedi 19.10.1889 - 18891019-CHERY.md](<to be reported/1889 CHERY family/Samedi 19.10.1889 - 18891019-CHERY.md>) |
| 261 | Vendredi 1.11.1889 | 18891101-VE3 | 🚩 [V. E. 3](#v-e-3-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3) on the 25-letter alphabet without W | [Vendredi 1.11.1889 - 18891101-VE3.md](<to be reported/1889-1892 V. E. 3 family/Vendredi 1.11.1889 - 18891101-VE3.md>) |
| 262 | Vendredi 8.11.1889 | 18891108-Y7 | 🚩 [Y7](#y7-family) | Caesar +11 on the 25-letter alphabet without W (A→L, B→M ... Z→K), B also written 3 (reading partly uncertain) | [Vendredi 8.11.1889 - 18891108-Y7.md](<to be reported/1889 Y7 family/Vendredi 8.11.1889 - 18891108-Y7.md>) |
| 263 | Vendredi 8.11.1889 | 18891108-CHERY | 🚩 [CHERY](#chery-family) | alphabet without W numbered from O: O=1 P=2 ... Z=11, A=12 B=13 ... N=25 (reading partly uncertain) | [Vendredi 8.11.1889 - 18891108-CHERY.md](<to be reported/1889 CHERY family/Vendredi 8.11.1889 - 18891108-CHERY.md>) |
| 264 | Lundi 11.11.1889 | 18891111-Y7 | 🚩 [Y7](#y7-family) | Caesar +11 on the 25-letter alphabet without W (A→L, B→M ... Z→K), B also written 3 (reading partly uncertain) | [Lundi 11.11.1889 - 18891111-Y7.md](<to be reported/1889 Y7 family/Lundi 11.11.1889 - 18891111-Y7.md>) |
| 265 | Vendredi 15.11.1889 | 18891115-Y7 | 🚩 [Y7](#y7-family) | Caesar +11 on the 25-letter alphabet without W (A→L, B→M ... Z→K), B also written 3 (reading partly uncertain) | [Vendredi 15.11.1889 - 18891115-Y7.md](<to be reported/1889 Y7 family/Vendredi 15.11.1889 - 18891115-Y7.md>) |
| 266 | Mercredi 11.12.1889 | 18891211-LILI | 🚩 [Lili](#lili-family) | A E I O U N = 1 2 3 4 5 0, other letters → next letter (B=c, C=d ... Y=z) (reading partly uncertain) | [Mercredi 11.12.1889 - 18891211-LILI.md](<to be reported/1889-1890 Lili family/Mercredi 11.12.1889 - 18891211-LILI.md>) |
| 267 | Dimanche 26.1.1890 | 18900126-Lili2 | 🚩 [Lili](#lili-family) | A E I O U N = 1 2 3 4 5 0, other letters → next letter (B=c, C=d ... Y=z) (reading partly uncertain) | [Dimanche 26.1.1890 - 18900126-Lili2.md](<to be reported/1889-1890 Lili family/Dimanche 26.1.1890 - 18900126-Lili2.md>) |
| 268 | Lundi 3.2.1890 | 18900203-LILI | 🚩 [Lili](#lili-family) | A E I O U N = 1 2 3 4 5 0, other letters → next letter (B=c, C=d ... Y=z) (reading partly uncertain) | [Lundi 3.2.1890 - 18900203-LILI.md](<to be reported/1889-1890 Lili family/Lundi 3.2.1890 - 18900203-LILI.md>) |
| 269 | Mardi 1.7.1890 | 18900701-VE3 | 🚩 [V. E. 3](#v-e-3-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3) on the 25-letter alphabet without W | [Mardi 1.7.1890 - 18900701-VE3.md](<to be reported/1889-1892 V. E. 3 family/Mardi 1.7.1890 - 18900701-VE3.md>) |
| 270 | Samedi 4.10.1890 | 18901004-MH | [Simple key](#simple-keys) | Caesar +1 on 25-letter alphabet without W (reading partly uncertain) | [Samedi 4.10.1890 - 18901004-MH.md](<1880-1899 simple keys/Samedi 4.10.1890 - 18901004-MH.md>) |
| 271 | Samedi 18.10.1890 | 18901018-222 | 🚩 [222](#222-family) | A E I O U = 1 2 3 4 5, other letters → previous letter (B=a, C=b ... Z=y) (reading partly uncertain) | [Samedi 18.10.1890 - 18901018-222.md](<to be reported/1890-1893 222 family/Samedi 18.10.1890 - 18901018-222.md>) |
| 272 | Dimanche 26.10.1890 | 18901026-VE3 | 🚩 [V. E. 3](#v-e-3-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3) on the 25-letter alphabet without W | [Dimanche 26.10.1890 - 18901026-VE3.md](<to be reported/1889-1892 V. E. 3 family/Dimanche 26.10.1890 - 18901026-VE3.md>) |
| 273 | Samedi 1.11.1890 | 18901101-222 | 🚩 [222](#222-family) | A E I O U = 1 2 3 4 5, other letters → previous letter (B=a, C=b ... Z=y) (reading partly uncertain) | [Samedi 1.11.1890 - 18901101-222.md](<to be reported/1890-1893 222 family/Samedi 1.11.1890 - 18901101-222.md>) |
| 274 | Jeudi 11.6.1891 | 18910611-VE3 | 🚩 [V. E. 3](#v-e-3-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3) on the 25-letter alphabet without W | [Jeudi 11.6.1891 - 18910611-VE3.md](<to be reported/1889-1892 V. E. 3 family/Jeudi 11.6.1891 - 18910611-VE3.md>) |
| 275 | Samedi 26.12.1891 | 18911226-VE3 | 🚩 [V. E. 3](#v-e-3-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3) on the 25-letter alphabet without W (reading partly uncertain) | [Samedi 26.12.1891 - 18911226-VE3.md](<to be reported/1889-1892 V. E. 3 family/Samedi 26.12.1891 - 18911226-VE3.md>) |
| 276 | Jeudi 21.7.1892 | 18920721-VE3 | 🚩 [V. E. 3](#v-e-3-family) | Vigenère, key CEAD (shifts 2, 4, 0, 3) on the 25-letter alphabet without W | [Jeudi 21.7.1892 - 18920721-VE3.md](<to be reported/1889-1892 V. E. 3 family/Jeudi 21.7.1892 - 18920721-VE3.md>) |
| 277 | Samedi 30.7.1892 | 18920730-H | [Simple key](#simple-keys) | Caesar +1 on 25-letter alphabet without W | [Samedi 30.7.1892 - 18920730-H.md](<1880-1899 simple keys/Samedi 30.7.1892 - 18920730-H.md>) |
| 278 | Jeudi 4.8.1892 | 18920804 | [Simple key](#simple-keys) | Caesar +1 on 25-letter alphabet without W | [Jeudi 4.8.1892 - 18920804.md](<1880-1899 simple keys/Jeudi 4.8.1892 - 18920804.md>) |
| 279 | Jeudi 14.9.1893 | 18930914-MI | 🚩 [MI](#mi-family) | A-Q = r q p o n m l k j i h g f e d c b, R-Z = 9 8 7 6 5 4 3 2 1 | [Jeudi 14.9.1893 - 18930914-MI.md](<to be reported/1893 MI family/Jeudi 14.9.1893 - 18930914-MI.md>) |
| 280 | Samedi 23.9.1893 | 18930923-MI | 🚩 [MI](#mi-family) | A-Q = r q p o n m l k j i h g f e d c b, R-Z = 9 8 7 6 5 4 3 2 1 (reading partly uncertain) | [Samedi 23.9.1893 - 18930923-MI.md](<to be reported/1893 MI family/Samedi 23.9.1893 - 18930923-MI.md>) |
| 281 | Vendredi 29.9.1893 | 18930929-MI | 🚩 [MI](#mi-family) | A-Q = r q p o n m l k j i h g f e d c b, R-Z = 9 8 7 6 5 4 3 2 1 (reading partly uncertain) | [Vendredi 29.9.1893 - 18930929-MI.md](<to be reported/1893 MI family/Vendredi 29.9.1893 - 18930929-MI.md>) |
| 282 | Mercredi 4.10.1893 | 18931004-MI | 🚩 [MI](#mi-family) | A-Q = r q p o n m l k j i h g f e d c b, R-Z = 9 8 7 6 5 4 3 2 1 (reading partly uncertain) | [Mercredi 4.10.1893 - 18931004-MI.md](<to be reported/1893 MI family/Mercredi 4.10.1893 - 18931004-MI.md>) |
| 283 | Dimanche 8.10.1893 | 18931008-Bob24 | 🚩 [222](#222-family) | A E I O U = 1 2 3 4 5, other letters → previous letter (B=a, C=b ... Z=y) | [Dimanche 8.10.1893 - 18931008-Bob24.md](<to be reported/1890-1893 222 family/Dimanche 8.10.1893 - 18931008-Bob24.md>) |
| 284 | Jeudi 2.8.1894 | 18940802-GO | [Simple key](#simple-keys) | reversed alphabet, cipher = 23 - plain (A written Z) | [Jeudi 2.8.1894 - 18940802-GO.md](<1880-1899 simple keys/Jeudi 2.8.1894 - 18940802-GO.md>) |
| 285 | Dimanche 9.9.1894 | 18940909-25 | 🚩 [25](#25-family) | Vigenère, key CD (shifts 2, 3 alternately) on the 25-letter alphabet without W (reading partly uncertain) | [Dimanche 9.9.1894 - 18940909-25.md](<to be reported/1894 25 family/Dimanche 9.9.1894 - 18940909-25.md>) |
| 286 | Mardi 11.9.1894 | 18940911-25 | 🚩 [25](#25-family) | Vigenère, key CD (shifts 2, 3 alternately) on the 25-letter alphabet without W (reading partly uncertain) | [Mardi 11.9.1894 - 18940911-25.md](<to be reported/1894 25 family/Mardi 11.9.1894 - 18940911-25.md>) |
| 287 | Dimanche 16.9.1894 | 18940916-25 | 🚩 [25](#25-family) | Vigenère, key CD (shifts 2, 3 alternately) on the 25-letter alphabet without W (reading partly uncertain) | [Dimanche 16.9.1894 - 18940916-25.md](<to be reported/1894 25 family/Dimanche 16.9.1894 - 18940916-25.md>) |
| 288 | Jeudi 20.9.1894 | 18940920-25 | 🚩 [25](#25-family) | Vigenère, key CD (shifts 2, 3 alternately) on the 25-letter alphabet without W | [Jeudi 20.9.1894 - 18940920-25.md](<to be reported/1894 25 family/Jeudi 20.9.1894 - 18940920-25.md>) |
| 289 | Mercredi 3.10.1894 | 18941003-25 | 🚩 [25](#25-family) | Vigenère, key CD (shifts 2, 3 alternately) on the 25-letter alphabet without W (reading partly uncertain) | [Mercredi 3.10.1894 - 18941003-25.md](<to be reported/1894 25 family/Mercredi 3.10.1894 - 18941003-25.md>) |
| 290 | Jeudi 11.7.1895 | 18950711-AF | [Simple key](#simple-keys) | Caesar -1 (I written K) (reading partly uncertain) | [Jeudi 11.7.1895 - 18950711-AF.md](<1880-1899 simple keys/Jeudi 11.7.1895 - 18950711-AF.md>) |
| 291 | Mercredi 15.7.1896 | 18960715 | [Simple key](#simple-keys) | Caesar +1 | [Mercredi 15.7.1896 - 18960715.md](<1880-1899 simple keys/Mercredi 15.7.1896 - 18960715.md>) |
| 292 | Lundi 17.8.1896 | 18960817 | [Simple key](#simple-keys) | Caesar +1 | [Lundi 17.8.1896 - 18960817.md](<1880-1899 simple keys/Lundi 17.8.1896 - 18960817.md>) |
| 293 | Dimanche 23.8.1896 | 18960823 | [Simple key](#simple-keys) | Caesar +1 | [Dimanche 23.8.1896 - 18960823.md](<1880-1899 simple keys/Dimanche 23.8.1896 - 18960823.md>) |
| 294 | Samedi 19.12.1896 | 18961219-Pierre | [Simple key](#simple-keys) | vowels only: A>B E>F I>K O>P U>X | [Samedi 19.12.1896 - 18961219-Pierre.md](<1880-1899 simple keys/Samedi 19.12.1896 - 18961219-Pierre.md>) |
| 295 | Mercredi 11.5.1898 | 18980511 | [Simple key](#simple-keys) | Caesar +1 | [Mercredi 11.5.1898 - 18980511.md](<1880-1899 simple keys/Mercredi 11.5.1898 - 18980511.md>) |
| 296 | Samedi 2.7.1898 | 18980702-2 | 🚩 [2 (1898)](#2-family-1898) | A=2 B=3 C=4 ... Z=27 (alphabet position + 1) (reading partly uncertain) | [Samedi 2.7.1898 - 18980702-2.md](<to be reported/1898 2 family/Samedi 2.7.1898 - 18980702-2.md>) |
| 297 | Dimanche 16.10.1898 | 18981016-2 | 🚩 [2 (1898)](#2-family-1898) | A=2 B=3 C=4 ... Z=27 (alphabet position + 1) | [Dimanche 16.10.1898 - 18981016-2.md](<to be reported/1898 2 family/Dimanche 16.10.1898 - 18981016-2.md>) |
| 298 | Samedi 22.10.1898 | 18981022-2 | 🚩 [2 (1898)](#2-family-1898) | A=2 B=3 C=4 ... Z=27 (alphabet position + 1) | [Samedi 22.10.1898 - 18981022-2.md](<to be reported/1898 2 family/Samedi 22.10.1898 - 18981022-2.md>) |
| 299 | Mercredi 2.8.1899 | 18990802-SB26 | 🚩 [Simple key](#simple-keys) | Caesar -1 (reading partly uncertain) | [Mercredi 2.8.1899 - 18990802-SB26.md](<to be reported/1880-1899 simple keys/Mercredi 2.8.1899 - 18990802-SB26.md>) |
| 300 | Samedi 14.10.1899 | 18991014-P | [Simple key](#simple-keys) | Caesar +5 (reading partly uncertain) | [Samedi 14.10.1899 - 18991014-P.md](<1880-1899 simple keys/Samedi 14.10.1899 - 18991014-P.md>) |
