# Vendredi 8.9.1882 — 18820908-B

> **🚩 To be reported** — solved 06/12/2026, not yet reported to apprendre-en-ligne.net.

![18820908-B](images/18820908-B.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1882/18820908-B.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

B 57468 5627d8 t4683 v75837t t6827 f9117273t.

---

## Solution

**Cipher method:** Partial substitution with digits: the five most common French consonants and the five vowels become digits (L M N R S = 1 2 3 4 5, A E I O U = 6 7 8 9 0) and every other letter is left as it is. The header *B.* (the addressee) and, from 1884, the signature *A.* are in clear.

**Key:** L M N R S A E I O U → 1 2 3 4 5 6 7 8 9 0, other letters unchanged

| Plain | L | M | N | R | S | A | E | I | O | U | all other letters |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 0 | unchanged |

**Raw decryption**

> B serai samedi train vesinet taime follement.

**Plaintext (French)**

> B. Serai samedi [au] train [du] Vésinet. T'aime follement.

**English translation**

> B. I will be at the Le Vésinet train on Saturday. I love you madly.

**Notes**

- *Vésinet* is Le Vésinet, a town west of Paris on the Saint-Germain railway line.
- One of 11 ads (1882-1886) addressed to *B.* with this key. They read as a story: in 1882-1883 the writer says *tu* (*t'adore*, *baiser fou*); from 1884 the ads are signed *A.* and use the formal *vous*, and the last one, on New Year's Day 1886, ends with *Adieu*.

Solved by Daniel Navarro (dnl) - 06/12/2026
