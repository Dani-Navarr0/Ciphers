# Jeudi 6.3.1879 — 18790306

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net.

![18790306](images/18790306.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1879/18790306.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

0 0399520827 09304927 05305001909 089103304909 039001089 910870837 06600208 09304927 043001705 0019 5701909 R.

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

> VEEBDRDI SAMEDI NANTES RECLAMES LETRE ECRIRAI POUR SAMEDI MATIN TE BIGES R.

**Plaintext (French)**

> Veebdrdi [vendredi?](?) samedi Nantes. Réclames let[t]re. Écrirai pour samedi matin. Te biges. R.

**English translation**

> Friday(?) [and] Saturday [at] Nantes. Claim [the] letter. [I] will write for Saturday morning. [I] kiss you. R.

**Notes**

- First word: the drop capital 0 + 0399520827 (scan checked) = 00399520827 = VEEBDRDI. VENDREDI would be 003905208927 (as in 18790313); the word is a context guess and is marked (?).
- 039001089 = LETRE: one T is missing.
- BIGES: from biger (to kiss), as TE BIGE in 18790502.
- 'Réclames lettre': probably 'ask for / collect the letter' at the post office; the exact sense is uncertain.

Solved by Daniel Navarro (dnl) - 07/12/2026
