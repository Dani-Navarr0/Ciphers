# Mardi 22.10.1889 — 18891022-JLX

> **🚩 To be reported** — solved 08/12/2026, not yet reported to apprendre-en-ligne.net.

![18891022-JLX](images/18891022-JLX.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1889/18891022-JLX.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

J. L. X. L2qb. c. blq. L3kka s2mc. l1kf. u3k. i1k.

---

## Solution

**Cipher method:** vowels as digits, other letters shifted back by one (222 family key)

**Key:** A E I O U = 1 2 3 4 5, other letters → the previous letter (B=a, C=b ... Z=y)

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 1 | a | b | c | 2 | e | f | g | 3 | i | j | k | l | m | 4 | o | p | q | r | s | 5 | u | v | w | x | y |

**Raw decryption**

> J. L. X. MERC. D. CAR. MILLB TEND. MALG. VIL. JAL.

**Plaintext (French)**

> J. L. X. Merc[i] d[e] car[esses], mill[e] b[aisers] tend[res], malg[ré] vil[s] jal[oux].

**English translation**

> J. L. X. Thanks for the caresses, a thousand tender kisses, despite vile jealous people.

**Notes**

- The 222 key is fixed (no free choices); with vowels 1-5 fixed, a +1 consonant shift is the only one of the 26 shifts that gives more than 2 tokens starting French words (MERC, CAR, MILL B, TEND, MALG, VIL, JAL).
- Scan: b1q (digit 1 = A), not blq, so the third token is CAR.
- Every word is cut short: only 'mill[e] b[aisers] tend[res]' is certain; 'merc[i] d[e] car[esses]' and 'malg[ré] vil[s] jal[oux]' are the most natural completions, not proven (merc. could also be mercredi).
- Heading J. L. X. in clear; one year before the first 222 ads (1890-1893), same key.

Solved by Daniel Navarro (dnl) - 08/12/2026
