# Jeudi 24.4.1879 — 18790424

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net.

![18790424](images/18790424.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1879/18790424.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

0 4909 0890108900109 29 04605 0970390519 9108709 03703039 04703039 53 70990809 87013086 02900227 R.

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

> MES REGRETS DE MON SILENCE ECRIS LILLE MILLE BAISERS FIGARO JEUDI R.

**Plaintext (French)**

> Mes regrets de mon silence. Écris Lille. Mille baisers. Figaro jeudi. R.

**English translation**

> My regrets for my silence. Write [to] Lille. A thousand kisses. [Read the] Figaro [on] Thursday. R.

**Notes**

- The drop capital 0 is the first digit: 0 4909 = 04909 = MES.
- BAISERS is printed in two groups, 53 70990809.

Solved by Daniel Navarro (dnl) - 07/12/2026
