# Mardi 22.8.1882 — 18820822-B

> **🚩 To be reported** — solved 06/12/2026, not yet reported to apprendre-en-ligne.net.

![18820822-B](images/18820822-B.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1882/18820822-B.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

B. — C9045g7 t6d947 t73v987 193g b68574.

---

## Solution

**Cipher method:** Partial substitution with digits: the five most common French consonants and the five vowels become digits (L M N R S = 1 2 3 4 5, A E I O U = 6 7 8 9 0) and every other letter is left as it is. The header *B.* (the addressee) and, from 1884, the signature *A.* are in clear.

**Key:** L M N R S A E I O U → 1 2 3 4 5 6 7 8 9 0, other letters unchanged

| Plain | L | M | N | R | S | A | E | I | O | U | all other letters |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 0 | unchanged |

**Raw decryption**

> B. — Coursge tadore tenvoie long baiser.

**Plaintext (French)**

> B. — Courage, t'adore, t'envoie long baiser.

**English translation**

> B. — Courage. I adore you; I send you a long kiss.

**Notes**

- `C9045g7` decrypts to *Coursge*: the encoder wrote `5` (S) for `6` (A) in *Courage*.
- One of 11 ads (1882-1886) addressed to *B.* with this key. They read as a story: in 1882-1883 the writer says *tu* (*t'adore*, *baiser fou*); from 1884 the ads are signed *A.* and use the formal *vous*, and the last one, on New Year's Day 1886, ends with *Adieu*.

Solved by Daniel Navarro (dnl) - 06/12/2026
