# Vendredi 29.8.1879 — 18790829-SigneR

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net.

![18790829-SigneR](images/18790829-SigneR.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1879/18790829-SigneR.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

2605059 093050019 Caen 7050779001 53709908 R.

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

> DONNE SANTE Caen INQIET BAISER R.

**Plaintext (French)**

> Donne [nouvelles] santé. Caen. Inq[u]iet. Baiser. R.

**English translation**

> Send [news of your] health. Caen. Worried. A kiss. R.

**Notes**

- 7050779001 = INQIET: the U is left out after Q (07). This is the only Q in the family.
- The masculine form inquiet suggests the writer is a man.

Solved by Daniel Navarro (dnl) - 07/12/2026
