# Vendredi 29.7.1881 — 18810729-TELLY

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net.

![18810729-TELLY](images/18810729-TELLY.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1881/18810729-TELLY.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

TELLY. — Csmlvcpoidcieeaoecijtnupiotdsdetiemauiaieuelpseesrerdtjrresmrziaate.

---

## Solution

**Cipher method:** Pure transposition (2-column zigzag: odd letters forward, then even letters backward)

**Key:** Alternate letters from both ends: plain = c1 c67 c2 c66 ... c34

**18810729-TELLY — alternate letters from both ends (2-column zigzag transposition)**

Plaintext letters P1..P67 were written as P1 P3 P5 ... P67, then P66 P64 ... P2 (the even-position letters backwards). To decrypt, take the ciphertext letters alternately from the start and from the end: C1 C67 C2 C66 C3 C65 ... C34.

| Plain position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | ... | 2k-1 | 2k | ... | 66 | 67 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher position | 1 | 67 | 2 | 66 | 3 | 65 | 4 | 64 | ... | k | 68-k | ... | 35 | 34 |

Same as writing the plaintext in rows of two letters and reading down the first column, then up the second.

**Raw decryption**

> TELLY. — CESTMALAVIEZPROMISDECRIREJETADOREECRISJETENSUPPLIEOUTEDISADIEUTAIME.

**Plaintext (French)**

> TELLY. — C'est mal, aviez promis d'écrire. Je t'adore. Écris, je t'en supplie, ou [je] te dis adieu. T'aime.

**English translation**

> TELLY. — It is wrong of you, [you] had promised to write. I adore you. Write, I beg you, or I say goodbye to you. Love you.

**Notes**

- All 67 letters are used; the rule leaves no free choice (one fixed permutation of the whole text), and the result is fluent French end to end.
- The scan shows 'Csmlvepoid' (6th letter e); the transcription's c would give AVICZ instead of AVIEZ.
- The vous/tu mix (aviez ... écris, je t'en supplie) is as printed.
- Found by the CCT route screen (tool 43 family 'columns_snake', width 2) with the French 5-gram model.

Solved by Daniel Navarro (dnl) - 07/12/2026
