# Dimanche 26.10.1890 — 18901026-VE3

> **🚩 To be reported** — solved 06/12/2026, not yet reported to apprendre-en-ligne.net.

![18901026-VE3](images/18901026-VE3.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1890/18901026-VE3.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

V. E. 3 — uzivgr ixcpih cfshpy uq osiv. Amit.

---

## Solution

**Cipher method:** Vigenère cipher with the four-letter key *CEAD* on the 25-letter alphabet without W: the letters of the enciphered words are shifted by 2, 4, 0 and 3 in turn, the cycle running on across words and starting again at C in each enciphered passage. Only some words are enciphered; the rest of the ad is in clear.

**Key:** Vigenère, key CEAD (shifts 2, 4, 0, 3) on the 25-letter alphabet without W

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Key C (+2) | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b |
| Key E (+4) | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c | d |
| Key A (+0) | a | b | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z |
| Key D (+3) | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c |

**Raw decryption**

> V. E. 3 — SUISEN ITALIE ABSENT UN MOIS. Amit.

**Plaintext (French)**

> V. E. 3 — Suis en Italie, absent un mois. Amit[iés].

**English translation**

> V. E. 3 — I am in Italy, away for a month. Regards.

**Notes**

- One of 6 ads headed *V. E. 3*, November 1889 - July 1892, with this key.

Solved by Daniel Navarro (dnl) - 06/12/2026
