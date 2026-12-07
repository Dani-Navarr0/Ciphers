# Jeudi 9.10.1884 — 18841009-K4

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net. **Verification pending:** independent checks of this reading are still running.

![18841009-K4](images/18841009-K4.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1884/18841009-K4.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

K. 4. — t675e4 6 m'i5285 r 25 u2 5d8486t e5w6ou n5 10 e2 c32m5w68e e5t 40w6m4e5t 50 w34u285 g587.55. U30 h538h5t.

---

## Solution

**Cipher method:** Vowels and M, R, N become digits. Every other letter is replaced by the next letter of the alphabet, capitals too (U30 = TON). Word breaks are kept.

**Key:** A E I O U = 6 5 4 3 2, M = 7, R = 8, N = 0; every other letter → the next letter of the alphabet

| Plain | A | B | C | D | E | F | G | H | I | L | M | N | O | Q | R | S | T | U | V |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 6 | c | d | e | 5 | g | h | i | 4 | m | 7 | 0 (o) | 3 | r | 8 | t | u (U) | 2 | w |

**Raw decryption**

> K. 4. — SAMEDI A L'HEURE Q UE TU ECRIRAS DEVANT ME 10 DU BOULEVARD DES INVALIDES EN VOITURE FERM.EE. TON GEORGES.

**Plaintext (French, Catalan, Italian)**

> K. 4. — Samedi, à l'heure que tu écriras, devant (l)e(?) 10 du boulevard des Invalides, en voiture fermée. Ton Georges.

**English translation**

> K. 4. — Saturday, at the time you will write [to me], in front of No. 10 boulevard des Invalides, in a closed carriage. Your Georges.

**Notes**

- Found by the CCT substitution annealer (French 5-grams, about 81 symbols), then reduced to this rule: 8 digit values plus one shift.
- n5 decrypts to ME by the rule. Read as LE(?), assuming the printer set n for m. n° is also possible.
- 10 is the house number in clear. 'r 25' is QUE written in two pieces. In e5w6ou the letter o stands for the digit 0; both give N.
- The key is like the later Lili family (vowels as digits, other letters +1), but the digits differ.
- Same heading letter K as 18840407-K2K, but the key and the language differ.

Solved by Daniel Navarro (dnl) - 07/12/2026
