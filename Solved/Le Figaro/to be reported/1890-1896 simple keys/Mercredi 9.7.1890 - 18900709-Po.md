# Mercredi 9.7.1890 — 18900709-Po

> **🚩 To be reported** — solved 13/12/2026 (probable reading, verification pending), not yet reported to apprendre-en-ligne.net.

![18900709-Po](images/18900709-Po.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1890/18900709-Po.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

Po. 71 84v. 647. a849. 52. A84n484 74 d238 A5830. B.

---

## Solution

**Cipher method:** substitution in which the most frequent letters are written as digits and a few others as letters. The table is the one Didier Müller's [systems page](https://apprendre-en-ligne.net/crypto/Figaro/codes.php) gives as system 2135 *Po* (1 occurrence, used by *Po*), where digit 9 is left as "?". The ad itself is still listed as not decrypted.

**Key (cipher → plain):**

| Cipher | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | a/A | d | n | v |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain | S | U | O | I | E | A | P | T | R | M (?) | P | V | F | ? |

9 = M and v are not in Müller's table: they are read from context (see notes).

| Cipher | Plain |
|---|---|
| 71 | TU |
| 84v | RE? (rev[iens] ?) |
| 647 | PET (p[eu]t[-être]) |
| a849 | PREM (?) |
| 52 | AO (ao[ût]) |
| A84n484 | PREFERE |
| 74 | TE |
| d238 | VOIR |
| A5830 | PARIS |

**Raw decryption**

> PO. TU RE?. PET. PREM. AO. PREFERE TE VOIR PARIS. B.

**French plaintext**

> Po. Tu rev[iens] (?) p[eu]t[-être] prem[ier] ao[ût] (?). Préfère te voir [à] Paris. B.

**English translation**

> Po. You are coming back (?) perhaps on the first of August (?). [I] would rather see you in Paris. B.

**Notes**

- The table fits every symbol of the ad except 9 and v. The words it gives (*tu*, *te*, *voir*, *Paris*, *préfère*) are whole French words, which a wrong table would not produce.
- Digit 9 occurs only in *a849* = PRE?. Plain S, T and V have other symbols (0, 7, d), so *près* and *prêt* are excluded. *prem[ier]* with *ao[ût]* (the ad is from 9 July) makes the most sense, so 9 = M is probable, not certain.
- Cipher v occurs only in *84v* = RE?. It is not in Müller's table. If v is in clear, *rev[iens]*. The letters of the table may follow a shift (cipher d = V and n = F are both plain + 18), which would make cipher v = N, *ren[tres]*. Either way the sense is "you come back".
- The ad is signed *B.*, like the POYA ads of September-December 1889, which Müller decrypted. Po may be the same writer, but POYA uses a different table (there 5 = E, 7 = P), so it gives no check on 9.
- Scan checked: transcription matches.

Solved by Daniel Navarro (dnl) - 13/12/2026
