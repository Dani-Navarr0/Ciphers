# Jeudi 13.2.1879 — 18790213

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net.

![18790213](images/18790213.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1879/18790213.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

11 22 44 66 55 88 9108709 0 37 03039 R.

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

> 11 22 44 66 55 88 ECRIS LILLE R.

**Plaintext (French)**

> 11 22 44 66 55 88. Écris Lille. R.

**English translation**

> 11 22 44 66 55 88. Write [to] Lille. R.

**Notes**

- LILLE is printed in three groups, 0 37 03039 (scan checked); the same word is 03703039 in 18790424 and 18790516.
- The heading 11 22 44 66 55 88 is not read by the key (it would give CC DD ...). It is kept as printed; the same series heads 18790123-11 and its meaning is unknown.

Solved by Daniel Navarro (dnl) - 07/12/2026
