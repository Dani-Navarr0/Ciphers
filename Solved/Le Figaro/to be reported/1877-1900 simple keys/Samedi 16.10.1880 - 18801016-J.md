# Samedi 16.10.1880 — 18801016-J

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net.

![18801016-J](images/18801016-J.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1880/18801016-J.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

J. 19979. — Reçu toutes lettres. Otqd vjzvbfvjvkp gntg pv wlgn vk klwvj. xv ptgjv. — E.

---

## Solution

**Cipher method:** Simple substitution with a mixed alphabet (letters for letters), word breaks kept

**Key:** A=t C=b E=v F=d H=f I=g J=x M=j N=k O=l P=z R=n S=o T=p U=q V=w (cipher a-s run through the alphabet without A E J P V Y Z)

**18801016-J — mixed alphabet (one-off), 16 letters seen**

| Plain | A | C | E | F | H | I | J | M | N | O | P | R | S | T | U | V |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | t | b | v | d | f | g | x | j | k | l | z | n | o | p | q | w |

B D G K L Q W X Y Z not seen. The 11 pairs C-U fit the pattern a-s = B C D F G H I K L M N O Q R S T U W X (the alphabet without A E J P V Y Z, in order); A E V J P are written t v w x z.

**Raw decryption**

> J. 19979. — Reçu toutes lettres. SAUF EMPECHEMENT IRAI TE VOIR EN NOVEM. JE TAIME. — E.

**Plaintext (French)**

> J. 19979. — Reçu toutes lettres. Sauf empêchement, [j']irai te voir en novem[bre]. Je t'aime. — E.

**English translation**

> J. 19979. — Received all letters. Unless something prevents me, I will come to see you in November. I love you. — E.

**Notes**

- Found by word pattern: vjzvbfvjvkp (pattern ABCADEABAFG) matches exactly one French word, EMPECHEMENT, in the 90k-word CCT list; its letters then give pv = TE, vk = EN, xv/ptgjv = JE T'AIME, and the rest follows (gntg = IRAI, wlgn = VOIR, klwvj = NOVEM, Otqd = SAUF).
- Evidence against overfitting: 39 enciphered letters, 16 key pairs, every word a French word, and 11 of the 16 pairs (C F H I M N O R S T U -> b d f g j k l n o p q) are in alphabetical order on both sides, which a random key would not show (chance about 1/11!). The keyword or rule behind t v w x z for A E V J P was not identified.
- J = x rests on the single word xv = JE. NOVEM = novem[bre] is an abbreviation.
- 19979 in the heading is clear (not used by the key). Run 1 had concluded that vjzvbfvjvkp matched no dictionary word; the larger Leipzig French list has EMPECHEMENT.
- Other ads of this cluster do not read with this key (18811007 tested).

Solved by Daniel Navarro (dnl) - 07/12/2026
