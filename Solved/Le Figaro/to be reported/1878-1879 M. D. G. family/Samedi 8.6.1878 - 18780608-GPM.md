# Samedi 8.6.1878 — 18780608-GPM

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net. **Verification pending:** independent checks of this reading are still running.

![18780608-GPM](images/18780608-GPM.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1878/18780608-GPM.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

G. P. M. Suis à Paris dep. q. q. j. trist. de pens. q. tu n. viens pas. Que faire? t'emb. 105 70643404404. rép. vit. à init. p. r. Théât. Franc.

---

## Solution

**Cipher method:** Variable-length digit code with 0 as a suffix (the mirror of the 1879 R prefix code). Join all digits of the enciphered part into one stream, ignoring spaces, hyphens and full stops. Split the stream before every nonzero digit, so each symbol is one nonzero digit plus the zeros that follow it. Then map each symbol to its letter. Word breaks are not marked.

**Key:** 1-9 = R O S I T A U L N; 10 30 40 50 60 70 80 90 = E D M V C F H P (20 and B G J K Q X Y Z not seen). The single digits 1-6 spell ROSITA.

| Plain | A | C | D | E | F | H | I | L | M | N | O | P | R | S | T | U | V |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 6 | 60 | 30 | 10 | 70 | 80 | 4 | 8 | 40 | 9 | 2 | 90 | 1 | 3 | 5 | 7 | 50 |

B, G, J, K, Q, X, Y and Z do not occur, and the code 20 is not seen. In code order, 1-9 = R O S I T A U L N and 10, 30-90 = E D M V C F H P.

**Raw decryption**

> G. P. M. Suis à Paris dep. q. q. j. trist. de pens. q. tu n. viens pas. Que faire? t'emb. ET FAISMIMI. rép. vit. à init. p. r. Théât. Franc.

**Plaintext (French)**

> G. P. M. Suis à Paris dep[uis] q[uel]q[ues] j[ours], trist[e] de pens[er] q[ue] tu n[e] viens pas. Que faire ? T'emb[rasse] et fais mimi. Rép[onds] vit[e] à init[iales], p[oste] r[estante] (?), Théât[re]-Franç[ais].

**English translation**

> G. P. M. Have been in Paris for a few days, sad to think that you are not coming. What to do? I kiss you, and 'fais mimi' (give me a kiss). Answer quickly to [these] initials, poste restante (?), Théâtre-Français [post office].

**Notes**

- Only '105 70643404404' is enciphered: 10 5 = ET, 70 6 4 3 40 4 40 4 = FAISMIMI. This is the only ad that shows 70 = F.
- 'Faire mimi' is a familiar, childish French phrase for a kiss or cuddle. The English rendering is approximate.
- The expansions of the clear abbreviations (p. r. = poste restante, etc.) are my reading, not part of the cipher.

Solved by Daniel Navarro (dnl) - 07/12/2026
