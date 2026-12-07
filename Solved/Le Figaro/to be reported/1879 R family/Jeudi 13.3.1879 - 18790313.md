# Jeudi 13.3.1879 — 18790313

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net.

![18790313](images/18790313.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1879/18790313.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

3 030870039 003905208927 096708 097 05600200393002 9108709 5002889001 013089 0460020370509 R.

---

## Solution

**Cipher method:** Variable-length (prefix) digit substitution, like a straddling checkerboard with 0 as the only escape digit: 1-9 = nine letters, 01-09 = nine more letters, 001-003 = T U V. The 0-prefixed letters follow the alphabet (G J L M N P Q R S T U V; H and K are not in that series). Words are kept as words.

**Key:** 1-9 = C D A - B O I F E; 01-09 = G J L M N P Q R S; 001-003 = T U V (0 is the escape digit); h and x printed in clear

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

**Raw decryption**

> ALRIVE VENDREDI SOIR SI NOUVEAU ECRIS BUFFET GARE MOULINS R.

**Plaintext (French)**

> A(l)rive [arrive] vendredi soir. Si nouveau, écris buffet gare Moulins. R.

**English translation**

> [I] arrive Friday evening. If [there is anything] new, write [to the] station buffet, Moulins. R.

**Notes**

- The drop capital 3 is the first digit: 3 030870039 as printed gives ALRIVE. ARRIVE needs 3 08 08 7 003 9, so the printed 3 after the first 0 stands for 8 (the glyph is broken on the scan).
- 5002889001 = BUFFET, 0460020370509 = MOULINS.

Solved by Daniel Navarro (dnl) - 07/12/2026
