# Dimanche 13.2.1876 — 18760213-bonjour

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net. **Verification pending:** independent checks of this reading are still running.

![18760213-bonjour](images/18760213-bonjour.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1876/18760213-bonjour.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

BONJOUR. Ecr. vite à p. ami. 613b2ab elac454. Je t'a. c45j45a m38m.

---

## Solution

**Cipher method:** Partial substitution with digits and letters. A E I O U = 1 2 3 4 5, B C D F = 6 7 8 9, R S T V = a b c d (case ignored), and P = e (uncertain). All other letters are in clear.

**Key:** A E I O U B C D F = 1-9; R S T V = a b c d; P = e (?); other letters unchanged

| Plain | A | B | C | D | E | F | I | O | P (?) | R | S | T | U | V (?) | other letters |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 1 | 6 | 7 | 8 | 2 | 9 | 3 | 4 | e | a | b | c | 5 | d | unchanged |

**Raw decryption**

> BONJOUR. Ecr. vite à p. ami. BAISERS PARTOU?(?). Je t'a. TOUJOUR ?MIDM?.

**Plaintext (French)**

> Bonjour. Écr[is] vite à p. ami. Baisers partout (?). Je t'a[ime] toujour[s] ?m38m?.

**English translation**

> Good morning. Write quickly to p. ami. Kisses everywhere (?). I love you always ?...?

**Notes**

- 613b2ab = BAISERS and c45j45a = TOUJOUR[S] follow the same key as 18760206 (a=R, b=S, c=T, 4=O, 5=U).
- e1ac454 reads ?ARTOUO. 'Partout' needs e=P and a final c (T) instead of the printed 4, so either the writer or the printer made an error. That word is marked (?).
- m38m reads MIDM under the key, which is not French. It is left unread.

Solved by Daniel Navarro (dnl) - 07/12/2026
