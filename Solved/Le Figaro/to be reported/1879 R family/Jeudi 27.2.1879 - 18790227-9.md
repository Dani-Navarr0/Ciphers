# Jeudi 27.2.1879 — 18790227-9

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net.

![18790227-9](images/18790227-9.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1879/18790227-9.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

9 10857 06309 03709 001600209 03909 0260020809 8701 30 86 0990837 09304927 Le Mans R.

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

> ECRBI PAS LIS TOUS LES JOURS FIGARO SERAI SAMEDI Le Mans R.

**Plaintext (French)**

> Écrbi [écris?](?) pas, lis tous les jours Figaro. Serai samedi Le Mans. R.

**English translation**

> [Don't] write(?), read the Figaro every day. [I] will be at Le Mans on Saturday. R.

**Notes**

- The drop capital 9 is the first digit: 910857 = ECRBI. The writer's ECRIS is 9108709 elsewhere, so the word is probably 'écris' ('n'écris pas' = don't write), but it is not produced mechanically; marked (?).
- FIGARO is printed in three groups, 8701 30 86 (87013086 in 18790424). 001600209 = TOUS, 0260020809 = JOURS.

Solved by Daniel Navarro (dnl) - 07/12/2026
