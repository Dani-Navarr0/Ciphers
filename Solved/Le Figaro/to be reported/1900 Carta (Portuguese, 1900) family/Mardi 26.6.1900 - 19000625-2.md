# Mardi 26.6.1900 — 19000625-2

> **🚩 To be reported** — solved 09/12/2026, not yet reported to apprendre-en-ligne.net. **Verification pending:** independent checks of this reading are still running.

![19000625-2](images/19000625-2.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1900/19000625-2.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

2, 7, 15, 7 9. 2, 1, 8, 2. 17, 10, 9, 4 9, 13, 17. 8, 6 4, 5, 5, 9, 2, 13, 7, 5, 9, 2, 17, 9 17, 10, 4, 13, 17, 9.

---

## Solution

**Cipher method:** Letters replaced by numbers from a fixed table (numbers 1-23, an arbitrary permutation of the 23-letter Portuguese alphabet); commas join the letters of a word, spaces separate words

**Key:** C=1 N=2 I=4 M=5 U=6 A=7 O=8 E=9 R=10 S=13 D=15 T=17 H=21 L=23 (3 11 12 14 16 18 19 20 22 unattested = B F G J P Q V X Z)

| Plain | A | C | D | E | H | I | L | M | N | O | R | S | T | U |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 7 | 1 | 15 | 9 | 21 | 4 | 23 | 5 | 2 | 8 | 10 | 13 | 17 | 6 |

Numbers 3, 11, 12, 14, 16, 18, 19, 20, 22 do not occur in the two ads; they must stand for B F G J P Q V X Z (the other nine letters of the 23-letter Portuguese alphabet) in an unknown order.

**Raw decryption**

> NADA E. NCON. TREI EST. OU IMMENSAMENTE TRISTE.

**Plaintext (Portuguese)**

> Nada encontrei. Estou immensamente [= imensamente] triste.

**English translation**

> I found nothing. I am immensely sad.

**Notes**

- The site's heading '2' is the first number of the first word (2, 7, 15, 7 = NADA); the ad has no heading and no signature.
- The printed full stops fall inside words (E. NCON. TREI = encontrei; EST. OU = estou): only spaces are word breaks.
- Evidence: the CCT substitution annealer (numbers as symbols, two ads jointly, 58 letters, 14 symbols) converges to this exact key in 8 of 8 Portuguese passes; the Spanish run gave the same key with 4=I/9=E swapped, the Italian and English runs the same key with 5, 6 and 23 differing (rare symbols). 'immensamente' with double m is the Portuguese spelling before the 1911 reform.
- Every number of this ad is in the table; no transcription doubt (scan checked).

Solved by Daniel Navarro (dnl) - 09/12/2026
