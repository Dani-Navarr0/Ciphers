# Dimanche 29.2.1880 — 18800229

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net. **Verification pending:** independent checks of this reading are still running.

![18800229](images/18800229.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1880/18800229.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

2v1h 5031, 98d9 s80 z80v1dh, s5 i71, 5 zv10989. T7jj.

---

## Solution

**Cipher method:** Monoalphabetic substitution by digits and lower-case letters (one-off mixed alphabet). Word breaks and punctuation are kept. One irregular symbol: v = H, but v = I in BIENTOT.

**Key:** 18800229: A=5 B=z C=2 E=1 G=3 H=v I=7 (v in BIENTOT) M=s N=0 O=8 R=h T=9 U=d V=i

**18800229 — one-off digit/letter substitution, word breaks kept**

| Plain | A | B | C | E | G | H | I | M | N | O | R | T | U | V |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 5 | z | 2 | 1 | 3 | v | 7 (v in BIENTOT) | s | 0 | 8 | h | 9 | d | i |

| Cipher | 0 | 1 | 2 | 3 | 5 | 7 | 8 | 9 | d | h | i | s | v | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain | N | E | C | G | A | I | O | T | U | R | V | M (or S) | H (I in BIENTOT) | B |

Other letters do not occur. 4 and 6 are not used. The signature T7jj is not read.

**Raw decryption**

> CHER ANGE, TOUT MON BONHEUR, MA VIE, A BIENTOT. T7jj.

**Plaintext (French)**

> Cher ange, tout mon(?) bonheur, ma(?) vie, à bientôt. T7jj.

**English translation**

> Dear angel, all my happiness, my life, see you soon. T7jj.

**Notes**

- Word breaks are kept, so every cipher word must be a French word. I ran a word-pattern search over the 30,000 most frequent words of the CCT French list (one symbol = one letter, with only the v of zv10989 left free). It gives 68 consistent readings, and all of them read CHER ANGE / TOUT / BONHEUR / A BIENTOT. Only s (M or S) and the 3-letter word i71 (VIE, LIE, ILE ...) vary. Script: C:\Users\daniel.navarro\Documents\Figaro_work\agents\family-leftovers\pattern0229.py.
- With a strictly one-to-one key there is no reading at all, even with 60,000 words (pattern0229_strict.py). The writer used v for H in CHER and BONHEUR, but for I in BIENTOT (7 = I in VIE). This is a slip, or one symbol standing for two letters, as in the N. D. J. ads.
- s = M (mon, ma) is chosen from the sense: the note speaks in the first person to 'cher ange'. s = S gives 'tout son bonheur, sa vie'. The 5-gram score does not decide it (son/sa 93.4, mon/ma 87.6), so mon and ma are marked (?).
- The signature T7jj is not read. T and j are not symbols of the key; with 7 = I it would read 'Tijj'.
- This is not the N. D. J. key, although that family was active at the same time (18800322 is three weeks later). There, 0 = R, 5 = I, n = A and d = M; only 1 = E and 8 = O agree. A scan of the corpus found no other ad whose digit words read with this key.
- As an independent check, the CCT annealer (which ignores word breaks) returns HIER ANDE TOUT SON CONIEUR ... ACIENTOT. That has the same skeleton (TOUT, -ON, -IENTOT), but the word-pattern search is the evidence for the reading.
- I checked the scan at 3x zoom. Every symbol matches the transcription, including the v of zv10989 and the 'T7jj.' signature.

Solved by Daniel Navarro (dnl) - 07/12/2026
