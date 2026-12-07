# Samedi 9.11.1878 — 18781109-MDG

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net. **Verification pending:** independent checks of this reading are still running.

![18781109-MDG](images/18781109-MDG.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1878/18781109-MDG.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

M. D. G. — 40101604 901054510 12310 6080101410 96 50 110 30 10 510 3650241 40863010 91039010 110 90873 510 50 241 4604.

---

## Solution

**Cipher method:** Variable-length digit code with 0 as a suffix (the mirror of the 1879 R prefix code). Join all digits of the enciphered part into one stream, ignoring spaces, hyphens and full stops. Split the stream before every nonzero digit, so each symbol is one nonzero digit plus the zeros that follow it. Then map each symbol to its letter. Word breaks are not marked.

**Key:** 1-9 = R O S I T A U L N; 10 30 40 50 60 70 80 90 = E D M V C F H P (20 and B G J K Q X Y Z not seen). The single digits 1-6 spell ROSITA.

| Plain | A | C | D | E | F | H | I | L | M | N | O | P | R | S | T | U | V |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 6 | 60 | 30 | 10 | 70 | 80 | 4 | 8 | 40 | 9 | 2 | 90 | 1 | 3 | 5 | 7 | 50 |

B, G, J, K, Q, X, Y and Z do not occur, and the code 20 is not seen. In code order, 1-9 = R O S I T A U L N and 10, 30-90 = E D M V C F H P.

**Raw decryption**

> M. D. G. — MERCI PETITE ROSE CHERIE NAVRE DE TE SAVOIR MLADE NESPERE PLUS TE VOIR ICI.

**Plaintext (French)**

> M. D. G. — Merci, petite Rose chérie. Navré de te savoir m[a]lade. N'espère plus te voir ici.

**English translation**

> M. D. G. — Thank you, dear little Rose. So sorry to hear that you are ill. [I] no longer hope to see you here.

**Notes**

- '40863010' = 40 8 6 30 10 = MLADE: the writer left out the A of malade.
- Printed groups cut across words (e.g. '96 50 110 30 10 510' = NAVRE DE TE), which confirms that the spaces are not part of the code.
- The scan matches the transcription. The mark between 901054510 and 12310 is noise.

Solved by Daniel Navarro (dnl) - 07/12/2026
