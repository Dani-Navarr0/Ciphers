# Jeudi 20.3.1879 — 18790320

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net.

![18790320](images/18790320.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1879/18790320.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

0 0033709 3 05305001909 04604905001 00108606 50898 0608909 00167 04703039 5370990809 3 02900227. R.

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

> VAIS A NANTES MOMENT TROP BREF PRES TOI MILLE BAISERS A JEUDI. R.

**Plaintext (French)**

> Vais à Nantes. Moment trop bref. Près [de] toi. Mille baisers. À jeudi. R.

**English translation**

> [I] am going to Nantes. Moment too short. Near you. A thousand kisses. Until Thursday. R.

**Notes**

- The scan shows a drop capital 0 followed by a faint small 0, then 033709. One 0 is superfluous: with both, the word would begin 000, which the code does not have. 0033709 = VAIS, as in 18790328.

Solved by Daniel Navarro (dnl) - 07/12/2026
