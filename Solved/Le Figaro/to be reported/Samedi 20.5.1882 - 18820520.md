# Samedi 20.5.1882 — 18820520

> **🚩 To be reported** — solved 06/12/2026, not yet reported to apprendre-en-ligne.net.

![18820520](images/18820520.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1882/18820520.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

B d75917 p65 t7 v984 p645 103d8 5984 p904 c839 j9045 t73v987 p735775 c64475575 b685745.

---

## Solution

**Cipher method:** Partial substitution with digits: the five most common French consonants and the five vowels become digits (L M N R S = 1 2 3 4 5, A E I O U = 6 7 8 9 0) and every other letter is left as it is. The header *B.* (the addressee) and, from 1884, the signature *A.* are in clear.

**Key:** L M N R S A E I O U → 1 2 3 4 5 6 7 8 9 0, other letters unchanged

| Plain | L | M | N | R | S | A | E | I | O | U | all other letters |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 0 | unchanged |

**Raw decryption**

> B desole pas te voir pars lundi soir pour cino jours tenvoie pensees carresses baisers.

**Plaintext (French)**

> B. Désolé [de ne] pas te voir. Pars lundi soir pour cinq jours. T'envoie pensées, caresses, baisers.

**English translation**

> B. Sorry not to see you. Leaving on Monday evening for five days. I send you thoughts, caresses, kisses.

**Notes**

- `c839` decrypts to *cino*: the encoder wrote `9` (O) where the Q of *cinq* belongs; Q has no digit in this key.
- *Carresses* is spelled with a double R in the original.
- One of 11 ads (1882-1886) addressed to *B.* with this key. They read as a story: in 1882-1883 the writer says *tu* (*t'adore*, *baiser fou*); from 1884 the ads are signed *A.* and use the formal *vous*, and the last one, on New Year's Day 1886, ends with *Adieu*.

Solved by Daniel Navarro (dnl) - 06/12/2026
