# Dimanche 7.7.1878 — 18780707-GDMP

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net. **Verification pending:** independent checks of this reading are still running.

![18780707-GDMP](images/18780707-GDMP.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1878/18780707-GDMP.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

G. D. M. P. r. ad. N'as-tu p. reçu mon 9086930782750110, il me tarde b. d. t. rev., tu es touj. ma p. reine, merci. Ecr. enc. long. ici si tu v. q. j. t'a. com. au t. du p. ch. bleu.

---

## Solution

**Cipher method:** Variable-length digit code with 0 as a suffix (the mirror of the 1879 R prefix code). Join all digits of the enciphered part into one stream, ignoring spaces, hyphens and full stops. Split the stream before every nonzero digit, so each symbol is one nonzero digit plus the zeros that follow it. Then map each symbol to its letter. Word breaks are not marked.

**Key:** 1-9 = R O S I T A U L N; 10 30 40 50 60 70 80 90 = E D M V C F H P (20 and B G J K Q X Y Z not seen). The single digits 1-6 spell ROSITA.

| Plain | A | C | D | E | F | H | I | L | M | N | O | P | R | S | T | U | V |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 6 | 60 | 30 | 10 | 70 | 80 | 4 | 8 | 40 | 9 | 2 | 90 | 1 | 3 | 5 | 7 | 50 |

B, G, J, K, Q, X, Y and Z do not occur, and the code 20 is not seen. In code order, 1-9 = R O S I T A U L N and 10, 30-90 = E D M V C F H P.

**Raw decryption**

> G. D. M. P. r. ad. N'as-tu p. reçu mon PLANDULOUVRE, il me tarde b. d. t. rev., tu es touj. ma p. reine, merci. Ecr. enc. long. ici si tu v. q. j. t'a. com. au t. du p. ch. bleu.

**Plaintext (French)**

> G. D. M. P. r. ad. (?) N'as-tu p[as] reçu mon plan du Louvre ? Il me tarde b[ien] d[e] t[e] rev[oir], tu es touj[ours] ma p[etite] reine, merci. Écr[is] enc[ore] long[uement] ici si tu v[eux] q[ue] j[e] t'a[ime] com[me] au t[emps] du p[etit] ch[apeau] bleu (?).

**English translation**

> G. D. M. P. Didn't you receive my plan of the Louvre? I long to see you again, you are still my little queen, thank you. Write again at length here if you want me to love you as in the days of the little blue hat (?).

**Notes**

- Only '9086930782750110' is enciphered: 90 8 6 9 30 7 8 2 7 50 1 10 = PLANDULOUVRE. It fits the clear context 'mon ...'.
- The expansions of the clear abbreviations (especially 't'a. com. au t. du p. ch. bleu' and 'r. ad.') are guesses, marked (?).

Solved by Daniel Navarro (dnl) - 07/12/2026
