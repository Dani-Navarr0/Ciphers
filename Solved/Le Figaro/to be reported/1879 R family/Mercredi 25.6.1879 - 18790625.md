# Mercredi 25.6.1879 — 18790625

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net.

![18790625](images/18790625.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1879/18790625.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

0037905 030020527 080029 3052089 1 9002089 R.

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

> VIEN LUNDI RUE ANDRE 1 EURE R.

**Plaintext (French)**

> Vien[s] lundi rue André, 1 [h]eure. R.

**English translation**

> Come on Monday, rue André, at 1 o'clock. R.

**Notes**

- 0037905 = VIEN (the S, 09, is missing). 9002089 = EURE: the clear h used in 18790406 and 18791005 is absent on the scan.
- '1' is read as a clear numeral (1 heure).
- Rue André is also the meeting place in 18791005-SigneR.

Solved by Daniel Navarro (dnl) - 07/12/2026
