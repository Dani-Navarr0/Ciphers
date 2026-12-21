# Samedi 7.8.1880 — 18800807-7

> **🚩 To be reported** — solved 21/12/2026 (whole ad), not yet reported to apprendre-en-ligne.net.

![18800807-7](images/18800807-7.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1880/18800807-7.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

7 — 32. 16. 23. 12. 24 — 30. 16. 19. 23 — 21. 29. 17. 18. 23 — 8. 14. 29 — 10. 29. 31 — 21. 8. 31. 19 - 19. 29. 24 - 15. 23.

---

## Solution

**Cipher method:** each letter is written as a number; words are separated by dashes and letters by dots. Didier Müller's [systems page](https://apprendre-en-ligne.net/crypto/Figaro/codes.php) gives this table as system 2309 *7* (used by *15* and *7*), with the plain letter for 15 left blank. The ad itself is still listed as not decrypted.

**Key (cipher → plain):**

| Cipher | 8 | 10 | 12 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 23 | 24 | 25 | 26 | 27 | 29 | 30 | 31 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain | A | B | C | D | V | E | U | F | T | G | S | R | I | Q | J | P | O | L | N | M |

The table has a simple structure: A to M are the even numbers from 8 to 32 (A = 8, B = 10 ... M = 32), and N to V are the odd numbers counting down from 31 (N = 31, O = 29 ... U = 17, V = 15). Müller's table fits it everywhere; 15 = V, blank in his table, follows from it.

| Cipher | 32.16.23.12.24 | 30.16.19.23 | 21.29.17.18.23 | 8.14.29 | 10.29.31 | 21.8.31.19 | 19.29.24 | 15.23 |
|---|---|---|---|---|---|---|---|---|
| Plain | MERCI | LETR | SOUFR | ADO | BON | SANT | TOI | VR |

**Raw decryption**

> 7 — MERCI — LETR — SOUFR — ADO — BON — SANT — TOI — VR.

**French plaintext**

> 7 — Merci let[t]r[e]. Souffr[e]. Ado[re]. Bon[ne] sant[é] … toi. Vr…

**English translation**

> 7 — Thank you for the letter. [I] suffer. [I] adore [you]. Good health … you. Vr…

**Notes**

- The key was first found here without the table, by a word-pattern search over the vocabulary of Müller's decrypted ads (the 8 words with their repeated numbers, e.g. 23 at the end of three words). The best solution, *merci letr soufr ado bon sant toi*, gave the even-up / odd-down structure above, and that is exactly Müller's table for writer 7. The two independent routes agree on all 15 numbers of this ad that his table fills in (the ad's 16th number, 15, is blank there).
- 15 is blank in Müller's table; the structure gives V, so the last word is *VR*. It is not expanded (*v[ot]r[e]*? a signature?).
- The abbreviations are those of writer 7's decrypted ads of 1880 (*Ador[e]*, *Sant[é] bon moral*, *tris[te]*). How *bon sant[é]* and *toi* connect is not certain.
- The same key reads the enciphered word of 18810924-7 (*morte*).
- Scan checked: transcription matches.

Solved by Daniel Navarro (dnl) - 21/12/2026, with Müller's table for writer 7 (system 2309)
