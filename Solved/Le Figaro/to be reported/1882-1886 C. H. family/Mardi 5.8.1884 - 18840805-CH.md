# Mardi 5.8.1884 — 18840805-CH

> **🚩 To be reported** — solved 06/12/2026, not yet reported to apprendre-en-ligne.net.

![18840805-CH](images/18840805-CH.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1884/18840805-CH.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

C. H. — Lipdtx Espère encore yaoltghbqol

---

## Solution

**Cipher method:** Vigenère cipher with the four-letter key *CEAD* on the 25-letter alphabet without W: the letters of the enciphered passage are shifted by 2, 4, 0 and 3 in turn, starting again at C in each passage (in 1882 the key is *ECAD*). The enciphered passages are written without spaces, at the end of ads that are otherwise in clear; the writer sometimes drops a step of the key.

**Key:** Vigenère, key CEAD (shifts 2, 4, 0, 3; ECAD in 1882) on the 25-letter alphabet without W

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Key C (+2) | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b |
| Key E (+4) | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c | d |
| Key A (+0) | a | b | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z |
| Key D (+3) | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c |

**Raw decryption**

> C. H. — JEPARS Espère encore VVOIRCH EZMOI

**Plaintext (French)**

> C. H. — Je pars. Espère encore v[ous] voir chez moi.

**English translation**

> C. H. — I am leaving. I still hope to see you at my home.

**Notes**

- In `yaoltghbqol` the key skips one step after *vvoirch*; the end then reads *ezmoi*.
- One of 5 ads headed *C. H.*, November 1882 - June 1886, with this key. The *V. E. 3* ads of 1889-1892 use the same key and alphabet.

Solved by Daniel Navarro (dnl) - 06/12/2026
