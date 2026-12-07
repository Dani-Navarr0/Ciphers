# Jeudi 23.1.1879 — 18790123-11

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net.

![18790123-11](images/18790123-11.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1879/18790123-11.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

11. 22. 44. 66. 55. 88. 99. 77.00. 222. 444. 089103304909. 444. Caen. R.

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

> 11. 22. 44. 66. 55. 88. 99. 77.00. 222. 444. RECLAMES. 444. Caen. R.

**Plaintext (French)**

> 11. 22. 44. 66. 55. 88. 99. 77. 00. 222. 444. Réclames. 444. Caen. R.

**English translation**

> 11. 22. 44. 66. 55. 88. 99. 77. 00. 222. 444. Claim (or: advertisements). 444. Caen. R.

**Notes**

- Only 089103304909 = RECLAMES is read with the key (the same word is in 18790306).
- The doubled numbers 11 22 44 66 55 88 99 77 00 222 444 use every digit except 3. With the key they give nothing (CC DD .. OO BB FF EE II); they are kept as printed and their meaning is unknown. 444 appears twice, perhaps as a poste-restante mark; I cannot confirm this.
- Drop capital '11.' on the scan.

Solved by Daniel Navarro (dnl) - 07/12/2026
