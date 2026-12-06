# Le Figaro — Solved cipher ads

249 personal-column cipher ads from *Le Figaro* that are listed as not decrypted on [apprendre-en-ligne.net](https://apprendre-en-ligne.net/crypto/Figaro/annonces.php), solved by Daniel Navarro (dnl) on 06/12/2026 with the [Cipher Cracker Toolkit](https://github.com/Dani-Navarr0/Cipher-Cracker-Toolkit-CCT-).

Each file keeps the original scan and transcription and adds a report: cipher method, key, raw decryption, French plaintext and English translation. `(?)` marks a word whose reading is uncertain.

A one-line summary of every reported solution (`reference - "plaintext" - key`) is in [solutions_list.txt](solutions_list.txt). The 17 ads marked 🚩 are solved but not reported yet; they are in [to be reported](<to be reported/README.md>), with their own list.

## Families and keys

| Family | Years | Ads | Cipher | Key (plain → cipher) |
|---|---|---|---|---|
| [One writer](#one-writer-1881-1887) | 1881-1887 | 171 | substitution with digits and letters | A-Z → `7 1 3 4 6 2 a m 5 n d 0 8 c r b s e t f p j h l g k` |
| [B.](#b-family) | 1882-1886 | 11 | vowels and L M N R S become digits | L M N R S A E I O U → `1 2 3 4 5 6 7 8 9 0`, other letters unchanged |
| [L. R. G.](#l-r-g-family) | 1879-1882 | 11 | ten frequent letters become digits, no spaces | L T I S A N E R O U → `0 1 2 3 4 5 6 7 8 9` (1882: O and U swapped), other letters unchanged |
| [47 / 2 F.](#47-and-2-f-family) | 1879-1889 | 22 | substitution with digits and letters, word breaks kept | A-Z → `4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q` |
| 🚩 [Berthe](#berthe-family) | 1881-1882 | 5 | simple substitution, word breaks kept | A-Z → `l k n f h j o p q e · x u g i v y c d b s r · · t z` (K W X unused) |
| 🚩 [Y7](#y7-family) | 1889 | 3 | Caesar +11 on the 25-letter alphabet without W | A-Z → `l m n o p q r s t u v x y z a b c d e f g h i j k` (no W), B also 3 |
| 🚩 [MI](#mi-family) | 1893 | 4 | backward alphabet and digits; code names in clear | A-Q → `r q p o n m l k j i h g f e d c b`, R-Z → `9 8 7 6 5 4 3 2 1` |
| 🚩 [Lili](#lili-family) | 1889-1890 | 3 | vowels and N become digits, other letters shifted by one | A E I O U N → `1 2 3 4 5 0`, other letters → the next letter |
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

### MI family

🚩 Not reported yet. 4 ads headed *MI*, September-October 1893, that mix code names in clear (*and, Bar, Bean, Cari, Coal, Dra de sam, Bran*) with enciphered words. A to Q are written with the alphabet backwards from r, and R to Z with the digits backwards.

The ads are in [to be reported/1893 MI family](<to be reported/1893 MI family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | r | q | p | o | n | m | l | k | j | i | h | g | f | e | d | c | b | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 |

### Lili family

🚩 Not reported yet. 3 ads to or from *Lili*, December 1889 - February 1890. The vowels and N become digits and every other letter is replaced by the next letter of the alphabet; many words are abbreviated.

The ads are in [to be reported/1889-1890 Lili family](<to be reported/1889-1890 Lili family/README.md>).

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 1 | c | d | e | 2 | g | h | i | 3 | k | l | m | n | 0 | 4 | q | r | s | t | u | 5 | w | x | y | z |

### Simple keys

17 ads with keys of their own: Caesar shifts (some on the 25-letter alphabet without W), Atbash and variants, and a vowel substitution. The key of each ad is in the table below. Two more Caesar ads (18880812-97, +11, and 18990802-SB26, -1) are solved but not reported yet (🚩, in [to be reported/1880-1899 simple keys](<to be reported/1880-1899 simple keys/README.md>)).

The ads and their scans are in [1880-1899 simple keys](<1880-1899 simple keys/README.md>).

## Ads

| # | Date | Reference | Family | Key | File |
|---|---|---|---|---|---|
| 1 | Dimanche 9.3.1879 | 18790309b | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Dimanche 9.3.1879 - 18790309b.md](<1879-1889 47 and 2 F. family/Dimanche 9.3.1879 - 18790309b.md>) |
| 2 | Mardi 11.3.1879 | 18790311b | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mardi 11.3.1879 - 18790311b.md](<1879-1889 47 and 2 F. family/Mardi 11.3.1879 - 18790311b.md>) |
| 3 | Mardi 18.3.1879 | 18790318 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Mardi 18.3.1879 - 18790318.md](<1879-1889 47 and 2 F. family/Mardi 18.3.1879 - 18790318.md>) |
| 4 | Jeudi 10.4.1879 | 18790410 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Jeudi 10.4.1879 - 18790410.md](<1879-1889 47 and 2 F. family/Jeudi 10.4.1879 - 18790410.md>) |
| 5 | Vendredi 8.8.1879 | 18790808-LGR | [L. R. G.](#l-r-g-family) | 0-9 = M T I S A N E R O U, other letters unchanged | [Vendredi 8.8.1879 - 18790808-LGR.md](<1879-1882 L. R. G. family/Vendredi 8.8.1879 - 18790808-LGR.md>) |
| 6 | Dimanche 10.8.1879 | 18790810 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Dimanche 10.8.1879 - 18790810.md](<1879-1889 47 and 2 F. family/Dimanche 10.8.1879 - 18790810.md>) |
| 7 | Samedi 16.8.1879 | 18790816-LRG | [L. R. G.](#l-r-g-family) | 0-9 = M T I S A N E R O U, other letters unchanged | [Samedi 16.8.1879 - 18790816-LRG.md](<1879-1882 L. R. G. family/Samedi 16.8.1879 - 18790816-LRG.md>) |
| 8 | Vendredi 29.8.1879 | 18790829-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Vendredi 29.8.1879 - 18790829-LRG.md](<1879-1882 L. R. G. family/Vendredi 29.8.1879 - 18790829-LRG.md>) |
| 9 | Mardi 2.9.1879 | 18790902-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Mardi 2.9.1879 - 18790902-LRG.md](<1879-1882 L. R. G. family/Mardi 2.9.1879 - 18790902-LRG.md>) |
| 10 | Lundi 15.9.1879 | 18790915-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Lundi 15.9.1879 - 18790915-LRG.md](<1879-1882 L. R. G. family/Lundi 15.9.1879 - 18790915-LRG.md>) |
| 11 | Jeudi 25.9.1879 | 18790925-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Jeudi 25.9.1879 - 18790925-LRG.md](<1879-1882 L. R. G. family/Jeudi 25.9.1879 - 18790925-LRG.md>) |
| 12 | Dimanche 5.10.1879 | 18791005-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Dimanche 5.10.1879 - 18791005-LRG.md](<1879-1882 L. R. G. family/Dimanche 5.10.1879 - 18791005-LRG.md>) |
| 13 | Mercredi 15.10.1879 | 18791015 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mercredi 15.10.1879 - 18791015.md](<1879-1889 47 and 2 F. family/Mercredi 15.10.1879 - 18791015.md>) |
| 14 | Mercredi 3.12.1879 | 18791203 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mercredi 3.12.1879 - 18791203.md](<1879-1889 47 and 2 F. family/Mercredi 3.12.1879 - 18791203.md>) |
| 15 | Mardi 30.12.1879 | 18791230-4 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mardi 30.12.1879 - 18791230-4.md](<1879-1889 47 and 2 F. family/Mardi 30.12.1879 - 18791230-4.md>) |
| 16 | Lundi 5.7.1880 | 18800705-LRG | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R O U, other letters unchanged | [Lundi 5.7.1880 - 18800705-LRG.md](<1879-1882 L. R. G. family/Lundi 5.7.1880 - 18800705-LRG.md>) |
| 17 | Vendredi 3.12.1880 | 18801203-EFGH | [Simple key](#simple-keys) | Atbash on 25-letter alphabet without W | [Vendredi 3.12.1880 - 18801203-EFGH.md](<1880-1899 simple keys/Vendredi 3.12.1880 - 18801203-EFGH.md>) |
| 18 | Mercredi 2.2.1881 | 18810202 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mercredi 2.2.1881 - 18810202.md](<1879-1889 47 and 2 F. family/Mercredi 2.2.1881 - 18810202.md>) |
| 19 | Jeudi 9.6.1881 | 18810609-8 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) | [Jeudi 9.6.1881 - 18810609-8.md](<1881-1887 one writer/Jeudi 9.6.1881 - 18810609-8.md>) |
| 20 | Dimanche 31.7.1881 | 18810731-LB48 | [Simple key](#simple-keys) | Atbash | [Dimanche 31.7.1881 - 18810731-LB48.md](<1880-1899 simple keys/Dimanche 31.7.1881 - 18810731-LB48.md>) |
| 21 | Mercredi 12.10.1881 | 18811012 | 🚩 [Berthe](#berthe-family) | A-Z = l k n f h j o p q e ? x u g i v y c d b s r ? ? t z (K, W, X not used) | [Mercredi 12.10.1881 - 18811012.md](<to be reported/1881-1882 Berthe family/Mercredi 12.10.1881 - 18811012.md>) |
| 22 | Lundi 7.11.1881 | 18811107 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Lundi 7.11.1881 - 18811107.md](<1879-1889 47 and 2 F. family/Lundi 7.11.1881 - 18811107.md>) |
| 23 | Samedi 19.11.1881 | 18811119-ZZ | 🚩 [Berthe](#berthe-family) | A-Z = l k n f h j o p q e ? x u g i v y c d b s r ? ? t z (K, W, X not used) (reading partly uncertain) | [Samedi 19.11.1881 - 18811119-ZZ.md](<to be reported/1881-1882 Berthe family/Samedi 19.11.1881 - 18811119-ZZ.md>) |
| 24 | Jeudi 9.3.1882 | 18820309-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) (reading partly uncertain) | [Jeudi 9.3.1882 - 18820309-7.md](<1881-1887 one writer/Jeudi 9.3.1882 - 18820309-7.md>) |
| 25 | Samedi 11.3.1882 | 18820311-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) | [Samedi 11.3.1882 - 18820311-7.md](<1881-1887 one writer/Samedi 11.3.1882 - 18820311-7.md>) |
| 26 | Samedi 6.5.1882 | 18820506-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) (reading partly uncertain) | [Samedi 6.5.1882 - 18820506-7.md](<1881-1887 one writer/Samedi 6.5.1882 - 18820506-7.md>) |
| 27 | Samedi 20.5.1882 | 18820520 | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Samedi 20.5.1882 - 18820520.md](<1882-1886 B family/Samedi 20.5.1882 - 18820520.md>) |
| 28 | Jeudi 1.6.1882 | 18820601-5 | 🚩 [Berthe](#berthe-family) | A-Z = l k n f h j o p q e ? x u g i v y c d b s r ? ? t z (K, W, X not used) (reading partly uncertain) | [Jeudi 1.6.1882 - 18820601-5.md](<to be reported/1881-1882 Berthe family/Jeudi 1.6.1882 - 18820601-5.md>) |
| 29 | Dimanche 4.6.1882 | 18820604-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Dimanche 4.6.1882 - 18820604-B.md](<1882-1886 B family/Dimanche 4.6.1882 - 18820604-B.md>) |
| 30 | Mardi 13.6.1882 | 18820613-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) | [Mardi 13.6.1882 - 18820613-7.md](<1881-1887 one writer/Mardi 13.6.1882 - 18820613-7.md>) |
| 31 | Jeudi 15.6.1882 | 18820615-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (early variant, a few symbols differ) (reading partly uncertain) | [Jeudi 15.6.1882 - 18820615-7.md](<1881-1887 one writer/Jeudi 15.6.1882 - 18820615-7.md>) |
| 32 | Samedi 1.7.1882 | 18820701-5 | 🚩 [Berthe](#berthe-family) | A-Z = l k n f h j o p q e ? x u g i v y c d b s r ? ? t z (K, W, X not used) | [Samedi 1.7.1882 - 18820701-5.md](<to be reported/1881-1882 Berthe family/Samedi 1.7.1882 - 18820701-5.md>) |
| 33 | Samedi 8.7.1882 | 18820708-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Samedi 8.7.1882 - 18820708-B.md](<1882-1886 B family/Samedi 8.7.1882 - 18820708-B.md>) |
| 34 | Vendredi 14.7.1882 | 18820714-M | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R U O, other letters unchanged | [Vendredi 14.7.1882 - 18820714-M.md](<1879-1882 L. R. G. family/Vendredi 14.7.1882 - 18820714-M.md>) |
| 35 | Mardi 18.7.1882 | 18820718 | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R U O, other letters unchanged | [Mardi 18.7.1882 - 18820718.md](<1879-1882 L. R. G. family/Mardi 18.7.1882 - 18820718.md>) |
| 36 | Samedi 22.7.1882 | 18820722 | [L. R. G.](#l-r-g-family) | 0-9 = L T I S A N E R U O, other letters unchanged | [Samedi 22.7.1882 - 18820722.md](<1879-1882 L. R. G. family/Samedi 22.7.1882 - 18820722.md>) |
| 37 | Mardi 22.8.1882 | 18820822-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Mardi 22.8.1882 - 18820822-B.md](<1882-1886 B family/Mardi 22.8.1882 - 18820822-B.md>) |
| 38 | Vendredi 8.9.1882 | 18820908-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Vendredi 8.9.1882 - 18820908-B.md](<1882-1886 B family/Vendredi 8.9.1882 - 18820908-B.md>) |
| 39 | Dimanche 24.12.1882 | 18821224-5 | 🚩 [Berthe](#berthe-family) | A-Z = l k n f h j o p q e ? x u g i v y c d b s r ? ? t z (K, W, X not used) | [Dimanche 24.12.1882 - 18821224-5.md](<to be reported/1881-1882 Berthe family/Dimanche 24.12.1882 - 18821224-5.md>) |
| 40 | Lundi 1.1.1883 | 18830101-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Lundi 1.1.1883 - 18830101-B.md](<1882-1886 B family/Lundi 1.1.1883 - 18830101-B.md>) |
| 41 | Vendredi 19.1.1883 | 18830119-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Vendredi 19.1.1883 - 18830119-B.md](<1882-1886 B family/Vendredi 19.1.1883 - 18830119-B.md>) |
| 42 | Mardi 20.2.1883 | 18830220-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 20.2.1883 - 18830220-7.md](<1881-1887 one writer/Mardi 20.2.1883 - 18830220-7.md>) |
| 43 | Samedi 24.2.1883 | 18830224-8 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 24.2.1883 - 18830224-8.md](<1881-1887 one writer/Samedi 24.2.1883 - 18830224-8.md>) |
| 44 | Dimanche 25.2.1883 | 18830225-YOU | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 25.2.1883 - 18830225-YOU.md](<1881-1887 one writer/Dimanche 25.2.1883 - 18830225-YOU.md>) |
| 45 | Mercredi 28.2.1883 | 18830228-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 28.2.1883 - 18830228-7.md](<1881-1887 one writer/Mercredi 28.2.1883 - 18830228-7.md>) |
| 46 | Jeudi 1.3.1883 | 18830301-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 1.3.1883 - 18830301-7.md](<1881-1887 one writer/Jeudi 1.3.1883 - 18830301-7.md>) |
| 47 | Vendredi 1.6.1883 | 18830601-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 1.6.1883 - 18830601-7.md](<1881-1887 one writer/Vendredi 1.6.1883 - 18830601-7.md>) |
| 48 | Dimanche 3.6.1883 | 18830603-8 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 3.6.1883 - 18830603-8.md](<1881-1887 one writer/Dimanche 3.6.1883 - 18830603-8.md>) |
| 49 | Mardi 5.6.1883 | 18830605-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 5.6.1883 - 18830605-7.md](<1881-1887 one writer/Mardi 5.6.1883 - 18830605-7.md>) |
| 50 | Jeudi 7.6.1883 | 18830607-8 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 7.6.1883 - 18830607-8.md](<1881-1887 one writer/Jeudi 7.6.1883 - 18830607-8.md>) |
| 51 | Mardi 12.6.1883 | 18830612-5 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 12.6.1883 - 18830612-5.md](<1881-1887 one writer/Mardi 12.6.1883 - 18830612-5.md>) |
| 52 | Dimanche 25.11.1883 | 18831125-J | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 25.11.1883 - 18831125-J.md](<1881-1887 one writer/Dimanche 25.11.1883 - 18831125-J.md>) |
| 53 | Mardi 27.11.1883 | 18831127-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 27.11.1883 - 18831127-A.md](<1881-1887 one writer/Mardi 27.11.1883 - 18831127-A.md>) |
| 54 | Jeudi 29.11.1883 | 18831129-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 29.11.1883 - 18831129-R.md](<1881-1887 one writer/Jeudi 29.11.1883 - 18831129-R.md>) |
| 55 | Vendredi 30.11.1883 | 18831130-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 30.11.1883 - 18831130-D.md](<1881-1887 one writer/Vendredi 30.11.1883 - 18831130-D.md>) |
| 56 | Samedi 1.12.1883 | 18831201-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 1.12.1883 - 18831201-I.md](<1881-1887 one writer/Samedi 1.12.1883 - 18831201-I.md>) |
| 57 | Lundi 3.12.1883 | 18831203-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 3.12.1883 - 18831203-N.md](<1881-1887 one writer/Lundi 3.12.1883 - 18831203-N.md>) |
| 58 | Mardi 4.12.1883 | 18831204-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 4.12.1883 - 18831204-D.md](<1881-1887 one writer/Mardi 4.12.1883 - 18831204-D.md>) |
| 59 | Mercredi 26.12.1883 | 18831226-J | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 26.12.1883 - 18831226-J.md](<1881-1887 one writer/Mercredi 26.12.1883 - 18831226-J.md>) |
| 60 | Vendredi 28.12.1883 | 18831228-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 28.12.1883 - 18831228-A.md](<1881-1887 one writer/Vendredi 28.12.1883 - 18831228-A.md>) |
| 61 | Dimanche 30.12.1883 | 18831230-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 30.12.1883 - 18831230-R.md](<1881-1887 one writer/Dimanche 30.12.1883 - 18831230-R.md>) |
| 62 | Mardi 1.1.1884 | 18840101-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Mardi 1.1.1884 - 18840101-B.md](<1882-1886 B family/Mardi 1.1.1884 - 18840101-B.md>) |
| 63 | Samedi 5.1.1884 | 18840105-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 5.1.1884 - 18840105-D.md](<1881-1887 one writer/Samedi 5.1.1884 - 18840105-D.md>) |
| 64 | Mardi 8.1.1884 | 18840108-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 8.1.1884 - 18840108-I.md](<1881-1887 one writer/Mardi 8.1.1884 - 18840108-I.md>) |
| 65 | Mercredi 9.1.1884 | 18840109-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 9.1.1884 - 18840109-N.md](<1881-1887 one writer/Mercredi 9.1.1884 - 18840109-N.md>) |
| 66 | Samedi 12.1.1884 | 18840112-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 12.1.1884 - 18840112-D.md](<1881-1887 one writer/Samedi 12.1.1884 - 18840112-D.md>) |
| 67 | Samedi 12.1.1884 | 18840112-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 12.1.1884 - 18840112-E.md](<1881-1887 one writer/Samedi 12.1.1884 - 18840112-E.md>) |
| 68 | Dimanche 13.1.1884 | 18840113-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Dimanche 13.1.1884 - 18840113-B.md](<1882-1886 B family/Dimanche 13.1.1884 - 18840113-B.md>) |
| 69 | Dimanche 13.1.1884 | 18840113-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 13.1.1884 - 18840113-E.md](<1881-1887 one writer/Dimanche 13.1.1884 - 18840113-E.md>) |
| 70 | Mardi 15.1.1884 | 18840115-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 15.1.1884 - 18840115-S.md](<1881-1887 one writer/Mardi 15.1.1884 - 18840115-S.md>) |
| 71 | Mercredi 16.1.1884 | 18840116-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 16.1.1884 - 18840116-T.md](<1881-1887 one writer/Mercredi 16.1.1884 - 18840116-T.md>) |
| 72 | Jeudi 17.1.1884 | 18840117-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 17.1.1884 - 18840117-T.md](<1881-1887 one writer/Jeudi 17.1.1884 - 18840117-T.md>) |
| 73 | Samedi 19.1.1884 | 18840119-U | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 19.1.1884 - 18840119-U.md](<1881-1887 one writer/Samedi 19.1.1884 - 18840119-U.md>) |
| 74 | Dimanche 20.1.1884 | 18840120-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 20.1.1884 - 18840120-I.md](<1881-1887 one writer/Dimanche 20.1.1884 - 18840120-I.md>) |
| 75 | Lundi 21.1.1884 | 18840121-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 21.1.1884 - 18840121-E.md](<1881-1887 one writer/Lundi 21.1.1884 - 18840121-E.md>) |
| 76 | Lundi 21.1.1884 | 18840121-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 21.1.1884 - 18840121-L.md](<1881-1887 one writer/Lundi 21.1.1884 - 18840121-L.md>) |
| 77 | Vendredi 25.1.1884 | 18840125-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 25.1.1884 - 18840125-I.md](<1881-1887 one writer/Vendredi 25.1.1884 - 18840125-I.md>) |
| 78 | Lundi 28.1.1884 | 18840128-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 28.1.1884 - 18840128-S.md](<1881-1887 one writer/Lundi 28.1.1884 - 18840128-S.md>) |
| 79 | Mardi 19.2.1884 | 18840219-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 19.2.1884 - 18840219-H.md](<1881-1887 one writer/Mardi 19.2.1884 - 18840219-H.md>) |
| 80 | Dimanche 24.2.1884 | 18840224-0 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 24.2.1884 - 18840224-0.md](<1881-1887 one writer/Dimanche 24.2.1884 - 18840224-0.md>) |
| 81 | Mardi 26.2.1884 | 18840226-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 26.2.1884 - 18840226-T.md](<1881-1887 one writer/Mardi 26.2.1884 - 18840226-T.md>) |
| 82 | Mercredi 27.2.1884 | 18840227-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 27.2.1884 - 18840227-E.md](<1881-1887 one writer/Mercredi 27.2.1884 - 18840227-E.md>) |
| 83 | Jeudi 28.2.1884 | 18840228-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 28.2.1884 - 18840228-L.md](<1881-1887 one writer/Jeudi 28.2.1884 - 18840228-L.md>) |
| 84 | Vendredi 29.2.1884 | 18840229-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 29.2.1884 - 18840229-D.md](<1881-1887 one writer/Vendredi 29.2.1884 - 18840229-D.md>) |
| 85 | Lundi 3.3.1884 | 18840303-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 3.3.1884 - 18840303-E.md](<1881-1887 one writer/Lundi 3.3.1884 - 18840303-E.md>) |
| 86 | Mardi 4.3.1884 | 18840304-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 4.3.1884 - 18840304-H.md](<1881-1887 one writer/Mardi 4.3.1884 - 18840304-H.md>) |
| 87 | Jeudi 6.3.1884 | 18840306-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 6.3.1884 - 18840306-O.md](<1881-1887 one writer/Jeudi 6.3.1884 - 18840306-O.md>) |
| 88 | Vendredi 7.3.1884 | 18840307-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 7.3.1884 - 18840307-L.md](<1881-1887 one writer/Vendredi 7.3.1884 - 18840307-L.md>) |
| 89 | Samedi 8.3.1884 | 18840308-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 8.3.1884 - 18840308-L.md](<1881-1887 one writer/Samedi 8.3.1884 - 18840308-L.md>) |
| 90 | Mardi 11.3.1884 | 18840311-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 11.3.1884 - 18840311-A.md](<1881-1887 one writer/Mardi 11.3.1884 - 18840311-A.md>) |
| 91 | Mercredi 12.3.1884 | 18840312-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 12.3.1884 - 18840312-N.md](<1881-1887 one writer/Mercredi 12.3.1884 - 18840312-N.md>) |
| 92 | Jeudi 13.3.1884 | 18840313-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 13.3.1884 - 18840313-D.md](<1881-1887 one writer/Jeudi 13.3.1884 - 18840313-D.md>) |
| 93 | Vendredi 14.3.1884 | 18840314-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 14.3.1884 - 18840314-E.md](<1881-1887 one writer/Vendredi 14.3.1884 - 18840314-E.md>) |
| 94 | Samedi 15.3.1884 | 18840315-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 15.3.1884 - 18840315-H.md](<1881-1887 one writer/Samedi 15.3.1884 - 18840315-H.md>) |
| 95 | Mardi 18.3.1884 | 18840318-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 18.3.1884 - 18840318-O.md](<1881-1887 one writer/Mardi 18.3.1884 - 18840318-O.md>) |
| 96 | Mercredi 19.3.1884 | 18840319-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 19.3.1884 - 18840319-T.md](<1881-1887 one writer/Mercredi 19.3.1884 - 18840319-T.md>) |
| 97 | Dimanche 23.3.1884 | 18840323a-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 23.3.1884 - 18840323a-E.md](<1881-1887 one writer/Dimanche 23.3.1884 - 18840323a-E.md>) |
| 98 | Dimanche 23.3.1884 | 18840323b-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 23.3.1884 - 18840323b-E.md](<1881-1887 one writer/Dimanche 23.3.1884 - 18840323b-E.md>) |
| 99 | Dimanche 27.4.1884 | 18840427-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 27.4.1884 - 18840427-H.md](<1881-1887 one writer/Dimanche 27.4.1884 - 18840427-H.md>) |
| 100 | Mardi 29.4.1884 | 18840429-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 29.4.1884 - 18840429-O.md](<1881-1887 one writer/Mardi 29.4.1884 - 18840429-O.md>) |
| 101 | Jeudi 1.5.1884 | 18840501-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 1.5.1884 - 18840501-T.md](<1881-1887 one writer/Jeudi 1.5.1884 - 18840501-T.md>) |
| 102 | Samedi 3.5.1884 | 18840503-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 3.5.1884 - 18840503-E.md](<1881-1887 one writer/Samedi 3.5.1884 - 18840503-E.md>) |
| 103 | Lundi 5.5.1884 | 18840505-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 5.5.1884 - 18840505-L.md](<1881-1887 one writer/Lundi 5.5.1884 - 18840505-L.md>) |
| 104 | Samedi 31.5.1884 | 18840531-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 31.5.1884 - 18840531-A.md](<1881-1887 one writer/Samedi 31.5.1884 - 18840531-A.md>) |
| 105 | Samedi 31.5.1884 | 18840531-J | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 31.5.1884 - 18840531-J.md](<1881-1887 one writer/Samedi 31.5.1884 - 18840531-J.md>) |
| 106 | Lundi 2.6.1884 | 18840602-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 2.6.1884 - 18840602-R.md](<1881-1887 one writer/Lundi 2.6.1884 - 18840602-R.md>) |
| 107 | Mercredi 4.6.1884 | 18840604-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 4.6.1884 - 18840604-D.md](<1881-1887 one writer/Mercredi 4.6.1884 - 18840604-D.md>) |
| 108 | Jeudi 5.6.1884 | 18840605-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 5.6.1884 - 18840605-I.md](<1881-1887 one writer/Jeudi 5.6.1884 - 18840605-I.md>) |
| 109 | Dimanche 8.6.1884 | 18840608-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 8.6.1884 - 18840608-N.md](<1881-1887 one writer/Dimanche 8.6.1884 - 18840608-N.md>) |
| 110 | Lundi 9.6.1884 | 18840609-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 9.6.1884 - 18840609-D.md](<1881-1887 one writer/Lundi 9.6.1884 - 18840609-D.md>) |
| 111 | Lundi 9.6.1884 | 18840609-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 9.6.1884 - 18840609-E.md](<1881-1887 one writer/Lundi 9.6.1884 - 18840609-E.md>) |
| 112 | Mercredi 11.6.1884 | 18840611-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 11.6.1884 - 18840611-S.md](<1881-1887 one writer/Mercredi 11.6.1884 - 18840611-S.md>) |
| 113 | Jeudi 12.6.1884 | 18840612-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 12.6.1884 - 18840612-T.md](<1881-1887 one writer/Jeudi 12.6.1884 - 18840612-T.md>) |
| 114 | Vendredi 13.6.1884 | 18840613-U | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 13.6.1884 - 18840613-U.md](<1881-1887 one writer/Vendredi 13.6.1884 - 18840613-U.md>) |
| 115 | Dimanche 5.10.1884 | 18841005-J | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 5.10.1884 - 18841005-J.md](<1881-1887 one writer/Dimanche 5.10.1884 - 18841005-J.md>) |
| 116 | Jeudi 6.11.1884 | 18841106 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Jeudi 6.11.1884 - 18841106.md](<1879-1889 47 and 2 F. family/Jeudi 6.11.1884 - 18841106.md>) |
| 117 | Jeudi 13.11.1884 | 18841113-78 | [Simple key](#simple-keys) | Caesar -2 | [Jeudi 13.11.1884 - 18841113-78.md](<1880-1899 simple keys/Jeudi 13.11.1884 - 18841113-78.md>) |
| 118 | Dimanche 14.12.1884 | 18841214 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 14.12.1884 - 18841214.md](<1881-1887 one writer/Dimanche 14.12.1884 - 18841214.md>) |
| 119 | Mardi 16.12.1884 | 18841216-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 16.12.1884 - 18841216-R.md](<1881-1887 one writer/Mardi 16.12.1884 - 18841216-R.md>) |
| 120 | Samedi 20.12.1884 | 18841220-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 20.12.1884 - 18841220-E.md](<1881-1887 one writer/Samedi 20.12.1884 - 18841220-E.md>) |
| 121 | Dimanche 21.12.1884 | 18841221-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 21.12.1884 - 18841221-S.md](<1881-1887 one writer/Dimanche 21.12.1884 - 18841221-S.md>) |
| 122 | Mercredi 24.12.1884 | 18841224-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 24.12.1884 - 18841224-A.md](<1881-1887 one writer/Mercredi 24.12.1884 - 18841224-A.md>) |
| 123 | Mercredi 24.12.1884 | 18841224-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 24.12.1884 - 18841224-R.md](<1881-1887 one writer/Mercredi 24.12.1884 - 18841224-R.md>) |
| 124 | Jeudi 25.12.1884 | 18841225-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 25.12.1884 - 18841225-D.md](<1881-1887 one writer/Jeudi 25.12.1884 - 18841225-D.md>) |
| 125 | Samedi 27.12.1884 | 18841227-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 27.12.1884 - 18841227-O.md](<1881-1887 one writer/Samedi 27.12.1884 - 18841227-O.md>) |
| 126 | Dimanche 28.12.1884 | 18841228-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 28.12.1884 - 18841228-R.md](<1881-1887 one writer/Dimanche 28.12.1884 - 18841228-R.md>) |
| 127 | Samedi 7.2.1885 | 18850207 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 7.2.1885 - 18850207.md](<1881-1887 one writer/Samedi 7.2.1885 - 18850207.md>) |
| 128 | Lundi 9.2.1885 | 18850209-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 9.2.1885 - 18850209-E.md](<1881-1887 one writer/Lundi 9.2.1885 - 18850209-E.md>) |
| 129 | Lundi 9.2.1885 | 18850209-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 9.2.1885 - 18850209-M.md](<1881-1887 one writer/Lundi 9.2.1885 - 18850209-M.md>) |
| 130 | Mercredi 11.2.1885 | 18850211-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 11.2.1885 - 18850211-M.md](<1881-1887 one writer/Mercredi 11.2.1885 - 18850211-M.md>) |
| 131 | Jeudi 12.2.1885 | 18850212-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 12.2.1885 - 18850212-E.md](<1881-1887 one writer/Jeudi 12.2.1885 - 18850212-E.md>) |
| 132 | Vendredi 13.2.1885 | 18850213-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 13.2.1885 - 18850213-A.md](<1881-1887 one writer/Vendredi 13.2.1885 - 18850213-A.md>) |
| 133 | Samedi 14.2.1885 | 18850214-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 14.2.1885 - 18850214-D.md](<1881-1887 one writer/Samedi 14.2.1885 - 18850214-D.md>) |
| 134 | Dimanche 15.2.1885 | 18850215-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 15.2.1885 - 18850215-D.md](<1881-1887 one writer/Dimanche 15.2.1885 - 18850215-D.md>) |
| 135 | Lundi 16.2.1885 | 18850216-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 16.2.1885 - 18850216-R.md](<1881-1887 one writer/Lundi 16.2.1885 - 18850216-R.md>) |
| 136 | Mardi 17.2.1885 | 18850217-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 17.2.1885 - 18850217-E.md](<1881-1887 one writer/Mardi 17.2.1885 - 18850217-E.md>) |
| 137 | Mercredi 18.2.1885 | 18850218-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 18.2.1885 - 18850218-T.md](<1881-1887 one writer/Mercredi 18.2.1885 - 18850218-T.md>) |
| 138 | Vendredi 1.5.1885 | 18850501-F | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 1.5.1885 - 18850501-F.md](<1881-1887 one writer/Vendredi 1.5.1885 - 18850501-F.md>) |
| 139 | Lundi 4.5.1885 | 18850504-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 4.5.1885 - 18850504-E.md](<1881-1887 one writer/Lundi 4.5.1885 - 18850504-E.md>) |
| 140 | Lundi 4.5.1885 | 18850504-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 4.5.1885 - 18850504-M.md](<1881-1887 one writer/Lundi 4.5.1885 - 18850504-M.md>) |
| 141 | Mardi 5.5.1885 | 18850505-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 5.5.1885 - 18850505-M.md](<1881-1887 one writer/Mardi 5.5.1885 - 18850505-M.md>) |
| 142 | Jeudi 28.5.1885 | 18850528-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 28.5.1885 - 18850528-H.md](<1881-1887 one writer/Jeudi 28.5.1885 - 18850528-H.md>) |
| 143 | Samedi 30.5.1885 | 18850530-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 30.5.1885 - 18850530-O.md](<1881-1887 one writer/Samedi 30.5.1885 - 18850530-O.md>) |
| 144 | Dimanche 31.5.1885 | 18850531-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 31.5.1885 - 18850531-T.md](<1881-1887 one writer/Dimanche 31.5.1885 - 18850531-T.md>) |
| 145 | Mercredi 3.6.1885 | 18850603-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 3.6.1885 - 18850603-E.md](<1881-1887 one writer/Mercredi 3.6.1885 - 18850603-E.md>) |
| 146 | Samedi 6.6.1885 | 18850606-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 6.6.1885 - 18850606-D.md](<1881-1887 one writer/Samedi 6.6.1885 - 18850606-D.md>) |
| 147 | Samedi 6.6.1885 | 18850606-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 6.6.1885 - 18850606-L.md](<1881-1887 one writer/Samedi 6.6.1885 - 18850606-L.md>) |
| 148 | Dimanche 7.6.1885 | 18850607-H | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 7.6.1885 - 18850607-H.md](<1881-1887 one writer/Dimanche 7.6.1885 - 18850607-H.md>) |
| 149 | Mardi 9.6.1885 | 18850609-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 9.6.1885 - 18850609-O.md](<1881-1887 one writer/Mardi 9.6.1885 - 18850609-O.md>) |
| 150 | Mercredi 10.6.1885 | 18850610-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 10.6.1885 - 18850610-L.md](<1881-1887 one writer/Mercredi 10.6.1885 - 18850610-L.md>) |
| 151 | Mardi 16.6.1885 | 18850616-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 16.6.1885 - 18850616-L.md](<1881-1887 one writer/Mardi 16.6.1885 - 18850616-L.md>) |
| 152 | Jeudi 18.6.1885 | 18850618-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 18.6.1885 - 18850618-A.md](<1881-1887 one writer/Jeudi 18.6.1885 - 18850618-A.md>) |
| 153 | Vendredi 19.6.1885 | 18850619-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 19.6.1885 - 18850619-N.md](<1881-1887 one writer/Vendredi 19.6.1885 - 18850619-N.md>) |
| 154 | Samedi 20.6.1885 | 18850620-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 20.6.1885 - 18850620-D.md](<1881-1887 one writer/Samedi 20.6.1885 - 18850620-D.md>) |
| 155 | Dimanche 21.6.1885 | 18850621-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 21.6.1885 - 18850621-E.md](<1881-1887 one writer/Dimanche 21.6.1885 - 18850621-E.md>) |
| 156 | Mardi 23.6.1885 | 18850623-J | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 23.6.1885 - 18850623-J.md](<1881-1887 one writer/Mardi 23.6.1885 - 18850623-J.md>) |
| 157 | Jeudi 25.6.1885 | 18850625-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 25.6.1885 - 18850625-E.md](<1881-1887 one writer/Jeudi 25.6.1885 - 18850625-E.md>) |
| 158 | Vendredi 3.7.1885 | 18850703-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Vendredi 3.7.1885 - 18850703-B.md](<1882-1886 B family/Vendredi 3.7.1885 - 18850703-B.md>) |
| 159 | Mardi 20.10.1885 | 18851020-22 | [Simple key](#simple-keys) | Caesar -2 | [Mardi 20.10.1885 - 18851020-22.md](<1880-1899 simple keys/Mardi 20.10.1885 - 18851020-22.md>) |
| 160 | Samedi 28.11.1885 | 18851128-P | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 28.11.1885 - 18851128-P.md](<1881-1887 one writer/Samedi 28.11.1885 - 18851128-P.md>) |
| 161 | Lundi 30.11.1885 | 18851130-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 30.11.1885 - 18851130-O.md](<1881-1887 one writer/Lundi 30.11.1885 - 18851130-O.md>) |
| 162 | Mardi 1.12.1885 | 18851201-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 1.12.1885 - 18851201-S.md](<1881-1887 one writer/Mardi 1.12.1885 - 18851201-S.md>) |
| 163 | Jeudi 3.12.1885 | 18851203-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 3.12.1885 - 18851203-T.md](<1881-1887 one writer/Jeudi 3.12.1885 - 18851203-T.md>) |
| 164 | Samedi 5.12.1885 | 18851205-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 5.12.1885 - 18851205-R.md](<1881-1887 one writer/Samedi 5.12.1885 - 18851205-R.md>) |
| 165 | Vendredi 1.1.1886 | 18860101-B | [B.](#b-family) | L M N R S A E I O U = 1 2 3 4 5 6 7 8 9 0, other letters unchanged | [Vendredi 1.1.1886 - 18860101-B.md](<1882-1886 B family/Vendredi 1.1.1886 - 18860101-B.md>) |
| 166 | Dimanche 3.1.1886 | 18860103-R | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 3.1.1886 - 18860103-R.md](<1881-1887 one writer/Dimanche 3.1.1886 - 18860103-R.md>) |
| 167 | Lundi 4.1.1886 | 18860104-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 4.1.1886 - 18860104-D.md](<1881-1887 one writer/Lundi 4.1.1886 - 18860104-D.md>) |
| 168 | Vendredi 8.1.1886 | 18860108-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 8.1.1886 - 18860108-I.md](<1881-1887 one writer/Vendredi 8.1.1886 - 18860108-I.md>) |
| 169 | Dimanche 10.1.1886 | 18860110-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 10.1.1886 - 18860110-N.md](<1881-1887 one writer/Dimanche 10.1.1886 - 18860110-N.md>) |
| 170 | Lundi 18.1.1886 | 18860118-D | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 18.1.1886 - 18860118-D.md](<1881-1887 one writer/Lundi 18.1.1886 - 18860118-D.md>) |
| 171 | Jeudi 21.1.1886 | 18860121-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 21.1.1886 - 18860121-E.md](<1881-1887 one writer/Jeudi 21.1.1886 - 18860121-E.md>) |
| 172 | Vendredi 22.1.1886 | 18860122-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 22.1.1886 - 18860122-S.md](<1881-1887 one writer/Vendredi 22.1.1886 - 18860122-S.md>) |
| 173 | Vendredi 22.1.1886 | 18860122-2Fev | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Vendredi 22.1.1886 - 18860122-2Fev.md](<1879-1889 47 and 2 F. family/Vendredi 22.1.1886 - 18860122-2Fev.md>) |
| 174 | Dimanche 24.1.1886 | 18860124-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Dimanche 24.1.1886 - 18860124-T.md](<1881-1887 one writer/Dimanche 24.1.1886 - 18860124-T.md>) |
| 175 | Jeudi 28.1.1886 | 18860128-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 28.1.1886 - 18860128-I.md](<1881-1887 one writer/Jeudi 28.1.1886 - 18860128-I.md>) |
| 176 | Samedi 30.1.1886 | 18860130-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 30.1.1886 - 18860130-L.md](<1881-1887 one writer/Samedi 30.1.1886 - 18860130-L.md>) |
| 177 | Mardi 2.2.1886 | 18860202-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 2.2.1886 - 18860202-E.md](<1881-1887 one writer/Mardi 2.2.1886 - 18860202-E.md>) |
| 178 | Dimanche 7.3.1886 | 18860307-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Dimanche 7.3.1886 - 18860307-2F.md](<1879-1889 47 and 2 F. family/Dimanche 7.3.1886 - 18860307-2F.md>) |
| 179 | Dimanche 28.3.1886 | 18860328-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 28.3.1886 - 18860328-T.md](<1881-1887 one writer/Dimanche 28.3.1886 - 18860328-T.md>) |
| 180 | Mardi 30.3.1886 | 18860330-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 30.3.1886 - 18860330-A.md](<1881-1887 one writer/Mardi 30.3.1886 - 18860330-A.md>) |
| 181 | Jeudi 1.4.1886 | 18860401-B | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 1.4.1886 - 18860401-B.md](<1881-1887 one writer/Jeudi 1.4.1886 - 18860401-B.md>) |
| 182 | Samedi 3.4.1886 | 18860403-L | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 3.4.1886 - 18860403-L.md](<1881-1887 one writer/Samedi 3.4.1886 - 18860403-L.md>) |
| 183 | Lundi 5.4.1886 | 18860405-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Lundi 5.4.1886 - 18860405-E.md](<1881-1887 one writer/Lundi 5.4.1886 - 18860405-E.md>) |
| 184 | Mardi 6.4.1886 | 18860406-A | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 6.4.1886 - 18860406-A.md](<1881-1887 one writer/Mardi 6.4.1886 - 18860406-A.md>) |
| 185 | Jeudi 8.4.1886 | 18860408-U | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 8.4.1886 - 18860408-U.md](<1881-1887 one writer/Jeudi 8.4.1886 - 18860408-U.md>) |
| 186 | Samedi 10.4.1886 | 18860410-S | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 10.4.1886 - 18860410-S.md](<1881-1887 one writer/Samedi 10.4.1886 - 18860410-S.md>) |
| 187 | Samedi 8.5.1886 | 18860508-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Samedi 8.5.1886 - 18860508-2F.md](<1879-1889 47 and 2 F. family/Samedi 8.5.1886 - 18860508-2F.md>) |
| 188 | Samedi 15.5.1886 | 18860515-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Samedi 15.5.1886 - 18860515-2F.md](<1879-1889 47 and 2 F. family/Samedi 15.5.1886 - 18860515-2F.md>) |
| 189 | Samedi 29.5.1886 | 18860529-P | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 29.5.1886 - 18860529-P.md](<1881-1887 one writer/Samedi 29.5.1886 - 18860529-P.md>) |
| 190 | Lundi 31.5.1886 | 18860531-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Lundi 31.5.1886 - 18860531-E.md](<1881-1887 one writer/Lundi 31.5.1886 - 18860531-E.md>) |
| 191 | Mercredi 2.6.1886 | 18860602-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mercredi 2.6.1886 - 18860602-T.md](<1881-1887 one writer/Mercredi 2.6.1886 - 18860602-T.md>) |
| 192 | Vendredi 4.6.1886 | 18860604-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 4.6.1886 - 18860604-I.md](<1881-1887 one writer/Vendredi 4.6.1886 - 18860604-I.md>) |
| 193 | Samedi 5.6.1886 | 18860605-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 5.6.1886 - 18860605-T.md](<1881-1887 one writer/Samedi 5.6.1886 - 18860605-T.md>) |
| 194 | Mardi 8.6.1886 | 18860608-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 8.6.1886 - 18860608-M.md](<1881-1887 one writer/Mardi 8.6.1886 - 18860608-M.md>) |
| 195 | Jeudi 10.6.1886 | 18860610-O | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 10.6.1886 - 18860610-O.md](<1881-1887 one writer/Jeudi 10.6.1886 - 18860610-O.md>) |
| 196 | Dimanche 13.6.1886 | 18860613-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 13.6.1886 - 18860613-T.md](<1881-1887 one writer/Dimanche 13.6.1886 - 18860613-T.md>) |
| 197 | Vendredi 26.11.1886 | 18861126-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 26.11.1886 - 18861126-E.md](<1881-1887 one writer/Vendredi 26.11.1886 - 18861126-E.md>) |
| 198 | Samedi 27.11.1886 | 18861127-P | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 27.11.1886 - 18861127-P.md](<1881-1887 one writer/Samedi 27.11.1886 - 18861127-P.md>) |
| 199 | Mardi 30.11.1886 | 18861130-I | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 30.11.1886 - 18861130-I.md](<1881-1887 one writer/Mardi 30.11.1886 - 18861130-I.md>) |
| 200 | Jeudi 2.12.1886 | 18861202-N | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 2.12.1886 - 18861202-N.md](<1881-1887 one writer/Jeudi 2.12.1886 - 18861202-N.md>) |
| 201 | Samedi 4.12.1886 | 18861204-G | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 4.12.1886 - 18861204-G.md](<1881-1887 one writer/Samedi 4.12.1886 - 18861204-G.md>) |
| 202 | Mercredi 15.12.1886 | 18861215-M | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mercredi 15.12.1886 - 18861215-M.md](<1881-1887 one writer/Mercredi 15.12.1886 - 18861215-M.md>) |
| 203 | Vendredi 17.12.1886 | 18861217-G | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 17.12.1886 - 18861217-G.md](<1881-1887 one writer/Vendredi 17.12.1886 - 18861217-G.md>) |
| 204 | Vendredi 17.12.1886 | 18861217-U | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Vendredi 17.12.1886 - 18861217-U.md](<1881-1887 one writer/Vendredi 17.12.1886 - 18861217-U.md>) |
| 205 | Samedi 18.12.1886 | 18861218-E | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 18.12.1886 - 18861218-E.md](<1881-1887 one writer/Samedi 18.12.1886 - 18861218-E.md>) |
| 206 | Dimanche 19.12.1886 | 18861219-T | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 19.12.1886 - 18861219-T.md](<1881-1887 one writer/Dimanche 19.12.1886 - 18861219-T.md>) |
| 207 | Jeudi 23.12.1886 | 18861223-1 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 23.12.1886 - 18861223-1.md](<1881-1887 one writer/Jeudi 23.12.1886 - 18861223-1.md>) |
| 208 | Jeudi 30.12.1886 | 18861230-1 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Jeudi 30.12.1886 - 18861230-1.md](<1881-1887 one writer/Jeudi 30.12.1886 - 18861230-1.md>) |
| 209 | Samedi 1.1.1887 | 18870101-2 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Samedi 1.1.1887 - 18870101-2.md](<1881-1887 one writer/Samedi 1.1.1887 - 18870101-2.md>) |
| 210 | Mardi 4.1.1887 | 18870104-3 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 4.1.1887 - 18870104-3.md](<1881-1887 one writer/Mardi 4.1.1887 - 18870104-3.md>) |
| 211 | Vendredi 7.1.1887 | 18870107-F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Vendredi 7.1.1887 - 18870107-F.md](<1879-1889 47 and 2 F. family/Vendredi 7.1.1887 - 18870107-F.md>) |
| 212 | Samedi 8.1.1887 | 18870108-4 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Samedi 8.1.1887 - 18870108-4.md](<1881-1887 one writer/Samedi 8.1.1887 - 18870108-4.md>) |
| 213 | Mardi 11.1.1887 | 18870111-5 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Mardi 11.1.1887 - 18870111-5.md](<1881-1887 one writer/Mardi 11.1.1887 - 18870111-5.md>) |
| 214 | Jeudi 13.1.1887 | 18870113-6 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 13.1.1887 - 18870113-6.md](<1881-1887 one writer/Jeudi 13.1.1887 - 18870113-6.md>) |
| 215 | Mardi 18.1.1887 | 18870118-7 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Mardi 18.1.1887 - 18870118-7.md](<1881-1887 one writer/Mardi 18.1.1887 - 18870118-7.md>) |
| 216 | Jeudi 20.1.1887 | 18870120-8 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k (reading partly uncertain) | [Jeudi 20.1.1887 - 18870120-8.md](<1881-1887 one writer/Jeudi 20.1.1887 - 18870120-8.md>) |
| 217 | Vendredi 21.1.1887 | 18870121-9 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Vendredi 21.1.1887 - 18870121-9.md](<1881-1887 one writer/Vendredi 21.1.1887 - 18870121-9.md>) |
| 218 | Dimanche 23.1.1887 | 18870123-1 | [One writer](#one-writer-1881-1887) | substitution A-Z = 71346 2am5n d08cr bsetf pjhlg k | [Dimanche 23.1.1887 - 18870123-1.md](<1881-1887 one writer/Dimanche 23.1.1887 - 18870123-1.md>) |
| 219 | Mardi 25.1.1887 | 18870125-2 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Mardi 25.1.1887 - 18870125-2.md](<1879-1889 47 and 2 F. family/Mardi 25.1.1887 - 18870125-2.md>) |
| 220 | Mardi 25.1.1887 | 18870125-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mardi 25.1.1887 - 18870125-2F.md](<1879-1889 47 and 2 F. family/Mardi 25.1.1887 - 18870125-2F.md>) |
| 221 | Vendredi 20.4.1888 | 18880420-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Vendredi 20.4.1888 - 18880420-2F.md](<1879-1889 47 and 2 F. family/Vendredi 20.4.1888 - 18880420-2F.md>) |
| 222 | Vendredi 3.8.1888 | 18880803-930 | [Simple key](#simple-keys) | Caesar +11 (reading partly uncertain) | [Vendredi 3.8.1888 - 18880803-930.md](<1880-1899 simple keys/Vendredi 3.8.1888 - 18880803-930.md>) |
| 223 | Dimanche 12.8.1888 | 18880812-97 | 🚩 [Simple key](#simple-keys) | Caesar +11 (reading partly uncertain) | [Dimanche 12.8.1888 - 18880812-97.md](<to be reported/1880-1899 simple keys/Dimanche 12.8.1888 - 18880812-97.md>) |
| 224 | Dimanche 28.10.1888 | 18881028-Fin | [Simple key](#simple-keys) | Caesar +1 on 25-letter alphabet without W | [Dimanche 28.10.1888 - 18881028-Fin.md](<1880-1899 simple keys/Dimanche 28.10.1888 - 18881028-Fin.md>) |
| 225 | Dimanche 6.1.1889 | 18890106 | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Dimanche 6.1.1889 - 18890106.md](<1879-1889 47 and 2 F. family/Dimanche 6.1.1889 - 18890106.md>) |
| 226 | Mercredi 9.1.1889 | 18890109-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) | [Mercredi 9.1.1889 - 18890109-2F.md](<1879-1889 47 and 2 F. family/Mercredi 9.1.1889 - 18890109-2F.md>) |
| 227 | Jeudi 6.6.1889 | 18890606-2F | [47 / 2 F.](#47-and-2-f-family) | A-Z = 4 6 z 3 m y n l 8 h j 5 1 b 2 g i 0 7 v 9 k kk s x q (words kept) (reading partly uncertain) | [Jeudi 6.6.1889 - 18890606-2F.md](<1879-1889 47 and 2 F. family/Jeudi 6.6.1889 - 18890606-2F.md>) |
| 228 | Vendredi 8.11.1889 | 18891108-Y7 | 🚩 [Y7](#y7-family) | Caesar +11 on the 25-letter alphabet without W (A→L, B→M ... Z→K), B also written 3 (reading partly uncertain) | [Vendredi 8.11.1889 - 18891108-Y7.md](<to be reported/1889 Y7 family/Vendredi 8.11.1889 - 18891108-Y7.md>) |
| 229 | Lundi 11.11.1889 | 18891111-Y7 | 🚩 [Y7](#y7-family) | Caesar +11 on the 25-letter alphabet without W (A→L, B→M ... Z→K), B also written 3 (reading partly uncertain) | [Lundi 11.11.1889 - 18891111-Y7.md](<to be reported/1889 Y7 family/Lundi 11.11.1889 - 18891111-Y7.md>) |
| 230 | Vendredi 15.11.1889 | 18891115-Y7 | 🚩 [Y7](#y7-family) | Caesar +11 on the 25-letter alphabet without W (A→L, B→M ... Z→K), B also written 3 (reading partly uncertain) | [Vendredi 15.11.1889 - 18891115-Y7.md](<to be reported/1889 Y7 family/Vendredi 15.11.1889 - 18891115-Y7.md>) |
| 231 | Mercredi 11.12.1889 | 18891211-LILI | 🚩 [Lili](#lili-family) | A E I O U N = 1 2 3 4 5 0, other letters → next letter (B=c, C=d ... Y=z) (reading partly uncertain) | [Mercredi 11.12.1889 - 18891211-LILI.md](<to be reported/1889-1890 Lili family/Mercredi 11.12.1889 - 18891211-LILI.md>) |
| 232 | Dimanche 26.1.1890 | 18900126-Lili2 | 🚩 [Lili](#lili-family) | A E I O U N = 1 2 3 4 5 0, other letters → next letter (B=c, C=d ... Y=z) (reading partly uncertain) | [Dimanche 26.1.1890 - 18900126-Lili2.md](<to be reported/1889-1890 Lili family/Dimanche 26.1.1890 - 18900126-Lili2.md>) |
| 233 | Lundi 3.2.1890 | 18900203-LILI | 🚩 [Lili](#lili-family) | A E I O U N = 1 2 3 4 5 0, other letters → next letter (B=c, C=d ... Y=z) (reading partly uncertain) | [Lundi 3.2.1890 - 18900203-LILI.md](<to be reported/1889-1890 Lili family/Lundi 3.2.1890 - 18900203-LILI.md>) |
| 234 | Samedi 4.10.1890 | 18901004-MH | [Simple key](#simple-keys) | Caesar +1 on 25-letter alphabet without W (reading partly uncertain) | [Samedi 4.10.1890 - 18901004-MH.md](<1880-1899 simple keys/Samedi 4.10.1890 - 18901004-MH.md>) |
| 235 | Samedi 30.7.1892 | 18920730-H | [Simple key](#simple-keys) | Caesar +1 on 25-letter alphabet without W | [Samedi 30.7.1892 - 18920730-H.md](<1880-1899 simple keys/Samedi 30.7.1892 - 18920730-H.md>) |
| 236 | Jeudi 4.8.1892 | 18920804 | [Simple key](#simple-keys) | Caesar +1 on 25-letter alphabet without W | [Jeudi 4.8.1892 - 18920804.md](<1880-1899 simple keys/Jeudi 4.8.1892 - 18920804.md>) |
| 237 | Jeudi 14.9.1893 | 18930914-MI | 🚩 [MI](#mi-family) | A-Q = r q p o n m l k j i h g f e d c b, R-Z = 9 8 7 6 5 4 3 2 1 | [Jeudi 14.9.1893 - 18930914-MI.md](<to be reported/1893 MI family/Jeudi 14.9.1893 - 18930914-MI.md>) |
| 238 | Samedi 23.9.1893 | 18930923-MI | 🚩 [MI](#mi-family) | A-Q = r q p o n m l k j i h g f e d c b, R-Z = 9 8 7 6 5 4 3 2 1 (reading partly uncertain) | [Samedi 23.9.1893 - 18930923-MI.md](<to be reported/1893 MI family/Samedi 23.9.1893 - 18930923-MI.md>) |
| 239 | Vendredi 29.9.1893 | 18930929-MI | 🚩 [MI](#mi-family) | A-Q = r q p o n m l k j i h g f e d c b, R-Z = 9 8 7 6 5 4 3 2 1 (reading partly uncertain) | [Vendredi 29.9.1893 - 18930929-MI.md](<to be reported/1893 MI family/Vendredi 29.9.1893 - 18930929-MI.md>) |
| 240 | Mercredi 4.10.1893 | 18931004-MI | 🚩 [MI](#mi-family) | A-Q = r q p o n m l k j i h g f e d c b, R-Z = 9 8 7 6 5 4 3 2 1 (reading partly uncertain) | [Mercredi 4.10.1893 - 18931004-MI.md](<to be reported/1893 MI family/Mercredi 4.10.1893 - 18931004-MI.md>) |
| 241 | Jeudi 2.8.1894 | 18940802-GO | [Simple key](#simple-keys) | reversed alphabet, cipher = 23 - plain (A written Z) | [Jeudi 2.8.1894 - 18940802-GO.md](<1880-1899 simple keys/Jeudi 2.8.1894 - 18940802-GO.md>) |
| 242 | Jeudi 11.7.1895 | 18950711-AF | [Simple key](#simple-keys) | Caesar -1 (I written K) (reading partly uncertain) | [Jeudi 11.7.1895 - 18950711-AF.md](<1880-1899 simple keys/Jeudi 11.7.1895 - 18950711-AF.md>) |
| 243 | Mercredi 15.7.1896 | 18960715 | [Simple key](#simple-keys) | Caesar +1 | [Mercredi 15.7.1896 - 18960715.md](<1880-1899 simple keys/Mercredi 15.7.1896 - 18960715.md>) |
| 244 | Lundi 17.8.1896 | 18960817 | [Simple key](#simple-keys) | Caesar +1 | [Lundi 17.8.1896 - 18960817.md](<1880-1899 simple keys/Lundi 17.8.1896 - 18960817.md>) |
| 245 | Dimanche 23.8.1896 | 18960823 | [Simple key](#simple-keys) | Caesar +1 | [Dimanche 23.8.1896 - 18960823.md](<1880-1899 simple keys/Dimanche 23.8.1896 - 18960823.md>) |
| 246 | Samedi 19.12.1896 | 18961219-Pierre | [Simple key](#simple-keys) | vowels only: A>B E>F I>K O>P U>X | [Samedi 19.12.1896 - 18961219-Pierre.md](<1880-1899 simple keys/Samedi 19.12.1896 - 18961219-Pierre.md>) |
| 247 | Mercredi 11.5.1898 | 18980511 | [Simple key](#simple-keys) | Caesar +1 | [Mercredi 11.5.1898 - 18980511.md](<1880-1899 simple keys/Mercredi 11.5.1898 - 18980511.md>) |
| 248 | Mercredi 2.8.1899 | 18990802-SB26 | 🚩 [Simple key](#simple-keys) | Caesar -1 (reading partly uncertain) | [Mercredi 2.8.1899 - 18990802-SB26.md](<to be reported/1880-1899 simple keys/Mercredi 2.8.1899 - 18990802-SB26.md>) |
| 249 | Samedi 14.10.1899 | 18991014-P | [Simple key](#simple-keys) | Caesar +5 (reading partly uncertain) | [Samedi 14.10.1899 - 18991014-P.md](<1880-1899 simple keys/Samedi 14.10.1899 - 18991014-P.md>) |
