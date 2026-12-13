# Vendredi 7.10.1881 — 18811007

> **🚩 To be reported** — solved 13/12/2026 (probable reading, verification pending), not yet reported to apprendre-en-ligne.net.

![18811007](images/18811007.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1881/18811007.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

LTTLNNDLI. — Nljr sjvpla 17. ladedm? lmjdt. sivqivqt. vq lrjrcl. t. p. m.

---

## Solution

**Cipher method:** reciprocal letter pairs, and each word written backwards (mirror writing). The pairs are those of Didier Müller's system 2210 *ARISTE* on his [systems page](https://apprendre-en-ligne.net/crypto/Figaro/codes.php) (A-D, B-C, E-L, I-J, O-Q, U-V, Y-Z; other letters unchanged), found for the ARISTE ad of 12.4.1878. Mirror writing is a system Müller also documents (4001 *miroir*). The heading *LTTLNNDLI* is the addressee's name.

**Key:** A↔D, E↔L, I↔J, O↔Q, U↔V, Y↔Z (B↔C in Müller's table, see notes), then read each word from right to left.

| Cipher | After the pairs | Read backwards |
|---|---|---|
| LTTLNNDLI | ETTENNAEJ | JEANNETTE |
| Nljr | NEIR | RIEN |
| sjvpla | SIUPED | DEPUIS |
| ladedm | EDALAM | MALADE |
| lmjdt | EMIAT | TAIME |
| sivqivqt | S?UOJUOT | TOUJOU?S |
| vq | UO | OU |
| lrjrcl | ERIRBE | EBRIRE (écrire) |

**Raw decryption**

> JEANNETTE. — RIEN DEPUIS 17. MALADE ? TAIME. TOUJOURS. OU ECRIRE. T. P. M.

**French plaintext**

> Jeannette. — Rien depuis [le] 17. Malade ? [Je] t'aime toujours. Où écrire ? T. p. m.

**English translation**

> Jeannette. — Nothing since the 17th. [Are you] ill? [I] love you always. Where [should I] write? T. p. m.

**Notes**

- Found by applying every table of Müller's systems page to every unsolved word, forwards and backwards: under the ARISTE pairs read backwards, *sjvpla* and *ladedm* give DEPUIS and MALADE. The same key then reads every other word of the ad, including the heading.
- Two letters do not follow Müller's table. In *sivqivqt* the second letter is printed as a dotless *ı*, for R (TOUJOURS), probably a damaged or wrongly set r. In *lrjrcl* cipher c gives B where C is wanted (*ébrire* for *écrire*), so this writer seems to keep C in clear. Neither changes the reading.
- *t. p. m.* is left as printed: the pairs leave T, P and M unchanged. It is probably a signature or an abbreviation (*tout pour moi*? *ton petit mari*?).
- Earlier screening of this ad with Caesar, Vigenère, substitution and transposition tests had found nothing ([Round 4 notes](<../../../../Le Figaro Unsolved/Round 4 notes.md>), Finding 3). Those tests did not combine a substitution with backwards reading.
- Scan checked: transcription matches, except the dotless *ı* noted above.

Solved by Daniel Navarro (dnl) - 13/12/2026
