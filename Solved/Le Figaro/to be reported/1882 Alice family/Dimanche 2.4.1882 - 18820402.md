# Dimanche 2.4.1882 — 18820402

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net. **Verification pending:** independent checks of this reading are still running.

![18820402](images/18820402.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1882/18820402.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

Teonb. ic iabmenab inlinlnt ei ie tenab ebcène ie gnelne ie oab gat ne tnl macame lnaci eo cemaoce négnoct mnb ce tlbie. Anbie.

---

## Solution

**Cipher method:** Key-phrase (polyphonic) substitution. The plain letter at alphabet position k is replaced by the k-th letter of the phrase ALICEESTBIENMONGENTIL…. A letter that occurs n times in the phrase carries a superscript n for its n-th occurrence, counted from A; no superscript means the 1st occurrence. Accented letters, word breaks and punctuation are kept.

**Key:** A-U → a l i c e e² s t b i² e³ n m o n² g e⁴ n³ t² i³ l² (phrase 'Alice est bien mon gentil …'); Y = o² (inferred); V, W, X, Z unknown

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | a | l | i | c | e | e² | s | t | b | i² | e³ | n | m | o | n² | g | e⁴ | n³ | t² | i³ | l² | ? | ? | ? | o² (?) | ? |

**Raw decryption**

> HENRI. J(E) TAIMERAI TOUJOURS ET JE SERAI FIDÈLE JE PLEURE JE NAI PAS LE SOU MADAME ?…? EN DEMANDE RÉPONDS MOI DE SUITE. ALICE.

**Plaintext (French)**

> Henri. Je t'aimerai toujours et je serai fidèle. Je pleure, je n'ai pas le sou, madame ?…? en demande. Réponds-moi de suite. Alice.

**English translation**

> Henri. I will love you always and I will be faithful. I am crying; I haven't a penny, and Madame … is asking for it. Answer me at once. Alice.

**Notes**

- This ad prints no superscripts. Each repeated phrase letter is read from its option list by context, and every letter of the reading is one of its options (checked by alice_solver.py).
- 'ic' (2nd word) decrypts to C/J/T + D. It is read 'je', with c printed for e; the scan clearly shows c.
- The name 'lnaci' is unread. Its options are B/U, L/O/R, A, D, C/J/T, and no French word fits. 'Blanc' would need 'lnaoi' (o printed as c); that is a guess and is not adopted.
- 'ebcène' = FIDÈLE uses e for F (second e of the phrase), as the phrase ALICEEST… requires.
- The signature 'Anbie' = ALICE, which is also the first word of the key phrase.
- Same writer and key as 18820407-G.

Solved by Daniel Navarro (dnl) - 07/12/2026
