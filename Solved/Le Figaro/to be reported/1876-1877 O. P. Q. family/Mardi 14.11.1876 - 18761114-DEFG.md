# Mardi 14.11.1876 — 18761114-DEFG

> **🚩 To be reported** — solved 22/12/2026 (probable reading; one number, 16, occurs only here), not yet reported to apprendre-en-ligne.net.

![18761114-DEFG](images/18761114-DEFG.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1876/18761114-DEFG.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

D. E. F. G. — 19.14.2.4 — 15.7 — 16.12.5.4.7.8 — 24.7 — 20 et 21 sans rien perdre de toi, abandonne tout; si tu veux. Ecris, viens.

---

## Solution

**Cipher method:** the number table of the O. P. Q. ads of 1877 (see 18770412-OPQ). Only the first four words are enciphered; the rest is in clear. Like *O. P. Q.*, the header *D. E. F. G.* is a run of consecutive letters of the alphabet.

**Key (cipher → plain):**

| Cipher | 2 | 4 | 5 | 7 | 8 | 12 | 14 | 15 | 16 | 19 | 24 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain | I | S | A | E | R | H | U | J | C (?) | P | L |

| Cipher | 19.14.2.4 | 15.7 | 16.12.5.4.7.8 | 24.7 |
|---|---|---|---|---|
| Plain | PUIS | JE | ?HASER | LE |

**Raw decryption**

> D. E. F. G. — PUIS — JE — ?HASER — LE — 20 et 21 sans rien perdre de toi, abandonne tout; si tu veux. Ecris, viens.

**French plaintext**

> D. E. F. G. — Puis-je cha[s]ser le 20 et 21 sans rien perdre de toi, abandonne tout; si tu veux. Écris, viens.

**English translation**

> D. E. F. G. — May I go hunting on the 20th and 21st without losing anything of you? Give up everything (or: I give up everything), if you wish. Write, come.

**Notes**

- Ten of the eleven numbers are in the table of the O. P. Q. ads, and each gives the letter needed for PUIS, JE and LE. The table was found on 18770412-OPQ, five months later, independently of this ad.
- 16 occurs only here. CHASSER is the only word in this repo's French word list (about 93,000 words) that fits ?HASER or ?HASSER, so 16 = C, with one S written. A doubled letter written single is common in these ads: *souf[f]rais* and *ces[s]e* in 18761126-MINETTE (same month), *Ples[s]ier* in 18771006-OPQ. *Abandonne* can be read as an imperative or as *[j']abandonne*.
- The ad supports two values that rested on one ad only: P = 19 and S = 4 (from PLESIER in 18771006-OPQ).
- 14.11.1876 was a Tuesday; the 20th and 21st were a Monday and a Tuesday (computed with Python's `datetime`).
- Control: the table was applied to the 50 ads of the unsolved list (as it stood before 22/12/2026) that have dotted groups of numbers from 1 to 30. Apart from the O. P. Q. ads, this is the only one that gives a phrase. The others give at most one word of three letters or more; for example 18911202-21 gives REUS among groups such as NONUS? and SRT??N?.
- Scan checked: the numbers match. The scan has a semicolon after *tout* where the transcription had a comma; corrected above.

Solved by Daniel Navarro (dnl) - 22/12/2026
