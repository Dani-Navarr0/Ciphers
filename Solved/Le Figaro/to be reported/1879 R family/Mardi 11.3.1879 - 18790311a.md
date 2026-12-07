# Mardi 11.3.1879 — 18790311a

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net.

![18790311a](images/18790311a.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1879/18790311a.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

02900227 09 001 508790021 9001 0390505909 R.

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

> JEUDI ST BRIEUC ET (R)ENNES R.

**Plaintext (French)**

> Jeudi Saint-Brieuc et Rennes. R.

**English translation**

> Thursday: Saint-Brieuc and Rennes. R.

**Notes**

- ST is printed as two groups, 09 001 (abbreviation St).
- 508790021 = BRIEUC.

Solved by Daniel Navarro (dnl) - 07/12/2026
