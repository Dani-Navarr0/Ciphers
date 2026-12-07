# Dimanche 5.10.1879 — 18791005-SigneR

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net.

![18791005-SigneR](images/18791005-SigneR.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1879/18791005-SigneR.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

0430827 001086709 h900208909 080029 3052089. — R.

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

> MARDI TROIS HEURES RUE ANDRE. — R.

**Plaintext (French)**

> Mardi trois heures, rue André. R.

**English translation**

> Tuesday at three o'clock, rue André. R.

**Notes**

- h900208909 = HEURES with the h in clear.

Solved by Daniel Navarro (dnl) - 07/12/2026
