# Samedi 3.8.1895 — 18950803-NE

> **🚩 To be reported** — solved 21/12/2026, not yet reported to apprendre-en-ligne.net.

![18950803-NE](images/18950803-NE.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1895/18950803-NE.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

NE.—. Czq. axs. tzc. kic. kzr. udc. jrh. vps. ymy. blx. qlv. lqe. z.

---

## Solution

**Cipher method:** shift cipher with a repeating key of 37 shifts, the key of the CRAD ad of 10.9.1896 (18960910-CRAD, read by *mh* in Müller's database; key table worked out in this repo, see [1878-1896 decrypted by others](<../../1878-1896 decrypted by others/Jeudi 10.9.1896 - 18960910-CRAD.md>)). Each letter is moved forward by the shift at its position. The three-letter groups do not follow word breaks.

**Key:** the 37 shifts below. This ad starts with the last shift of the key (shift 37 = 9 on the *C* of *Czq*) and then runs from shift 1 to shift 36; it has exactly 37 letters.

| Position | 1-10 | 11-20 | 21-30 | 31-37 |
|---|---|---|---|---|
| Shift (forward, to decrypt) | 5 2 3 7 2 4 8 12 2 4 | 2 8 5 2 6 5 2 4 2 4 | 5 1 2 2 1 5 3 8 7 2 | 4 5 6 3 4 5 9 |

| Cipher | Czq | axs | tzc | kic | kzr | udc | jrh | vps | ymy | blx | qlv | lqe | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain | LES | DEU | XHO | MME | SET | AIE | NTL | AQU | AND | ETE | SPA | RTI | E |

**Raw decryption**

> NE. LESDEUXHOMMESETAIENTLAQUANDETESPARTIE

**French plaintext**

> NE. — Les deux hommes étaient là quand [vous] êtes partie.

**English translation**

> NE. — The two men were there when you left.

**Notes**

- All 37 letters decrypt with no exception. Quadgram score −4.08 per quadgram; the other 73 key offsets and directions give −6.5 or worse.
- Why this ad starts at the last shift of the key is not known. A key that is really 38 shifts long is ruled out by the CRAD ad, where the 37 shifts repeat four times without a gap.
- *partie* (feminine): the ad is addressed to a woman, as in 18940706-NE (*votre voiture*).
- Scan checked: transcription matches.

Solved by Daniel Navarro (dnl) - 21/12/2026, with the key of 18960910-CRAD (reading credited to *mh* in Müller's database)
