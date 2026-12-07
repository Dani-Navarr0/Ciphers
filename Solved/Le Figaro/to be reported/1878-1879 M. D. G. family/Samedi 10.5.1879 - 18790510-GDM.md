# Samedi 10.5.1879 — 18790510-GDM

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net. **Verification pending:** independent checks of this reading are still running.

![18790510-GDM](images/18790510-GDM.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1879/18790510-GDM.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

G. D. M. — 96 50 110 10 40561 57 10 3 71 36 9 10 6 3 40 4 19 10 5 106 0 14 3 90235 10 11035 695 10 64 40 10 4024 105 9 10 30 108 103 90 10 110.

---

## Solution

**Cipher method:** Variable-length digit code with 0 as a suffix (the mirror of the 1879 R prefix code). Join all digits of the enciphered part into one stream, ignoring spaces, hyphens and full stops. Split the stream before every nonzero digit, so each symbol is one nonzero digit plus the zeros that follow it. Then map each symbol to its letter. Word breaks are not marked.

**Key:** 1-9 = R O S I T A U L N; 10 30 40 50 60 70 80 90 = E D M V C F H P (20 and B G J K Q X Y Z not seen). The single digits 1-6 spell ROSITA.

| Plain | A | C | D | E | F | H | I | L | M | N | O | P | R | S | T | U | V |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 6 | 60 | 30 | 10 | 70 | 80 | 4 | 8 | 40 | 9 | 2 | 90 | 1 | 3 | 5 | 7 | 50 |

B, G, J, K, Q, X, Y and Z do not occur, and the code 20 is not seen. In code order, 1-9 = R O S I T A U L N and 10, 30-90 = E D M V C F H P.

**Raw decryption**

> G. D. M. — NAVREE MTARTUESURSANEASMIRNE TECRIS POSTE RESTANTE AIME MOI ET NE DESESPERE.

**Plaintext (French)**

> G. D. M. — Navrée. MTAR (?) tu es [s]ur (?) SANE (?) à Smirne (?). T'écris poste restante. Aime-moi et ne désespère.

**English translation**

> G. D. M. — Grieved. [MTAR?] you are on (?) [SANE?] at Smyrna (?). [I] write to you poste restante. Love me and do not despair.

**Notes**

- The key reads every symbol, but the middle passage MTARTUESURSANEASMIRNE is not understood. Reading it as 'tu es [s]ur ... à Smirne' (Smirne, Italian spelling of Smyrna/Izmir) is a guess, so it is marked (?).
- The start (Navrée) and the end (t'écris poste restante, aime-moi et ne désespère) read clearly. 'Navrée' is feminine, so this is probably Rose's answer to the M. D. G. ads.
- '106 0 14' = 10 60 1 4 = E C R I: the symbol 60 is split across a printed space.
- The transcription has '108 103'. The scan shows '103 103', which gives DESESPERE.

Solved by Daniel Navarro (dnl) - 07/12/2026
