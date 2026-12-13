# Samedi 23.5.1896 — 18960523-EARI

> **🚩 To be reported** — solved 12/12/2026 (probable reading, verification pending), not yet reported to apprendre-en-ligne.net.

![18960523-EARI](images/18960523-EARI.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1896/18960523-EARI.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

E.A.R.I.Mai.hkrh.eruz.jgrh.jbks.a. jbr. d. wa lru.

---

## Solution

**Cipher method:** monoalphabetic substitution with a mixed alphabet. Plain O to Z are written with the letters B C D G H J K L M N O P in alphabetical order (the letters of the alphabet without A E F I Q R S T U V W X Y Z). Plain A to N are written with those 14 letters, in an order only partly recovered. *E.A.R.I.* (heading) and *Mai* (May, the month of the ad) are in clear.

**Key (plain → cipher), as far as the ad shows it:**

| Plain | A | B | E | I | J | M | N | O | Q | R | S | T | U | V |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | a | e | u | r | s | w | z | b | d | g | h | j | k | l |

Predicted by the structure, not seen in the ad: P = c, W = m, X = n, Y = o, Z = p. Plain C, D, F, G, H, K, L take the cipher letters f, i, q, t, v, x, y in an unknown order.

| Cipher | Plain |
|---|---|
| hkrh | SUIS |
| eruz | BIEN |
| jgrh | TRIS |
| jbks | TOUJ |
| a | A |
| jbr | TOI |
| d | Q |
| wa lru | MA VIE |

**Raw decryption**

> E. A. R. I. MAI. SUIS BIEN TRIS. TOUJ. A. TOI. Q. MA VIE.

**French plaintext**

> E. A. R. I. Mai. Suis bien tris[te]. Touj[ours] à toi q[ue] (?) ma vie.

**English translation**

> E. A. R. I. May. [I] am very sad. Always yours … (?) my life.

**Notes**

- Found with a substitution solver (simulated annealing, one-to-one key, word breaks kept) on a French model built from the decrypted ads of the site. The solver recovers a known 38-letter test text under a random key, so this length is solvable.
- The 24 enciphered letters alone do not settle the reading: 11 other keys score about as well (for example *rier dest aver amin ame ou les*). What singles this one out is its key: plain R S T U V are cipher g h j k l, consecutive letters of the alphabet without I. That is the mark of a mixed alphabet. No other high-scoring key has a run longer than 2.
- The structure is then checked independently: if plain O-Z take B C D G H J K L M N O P, the cipher letters left for plain A-N are exactly A E F I Q R S T U V W X Y Z, and all 7 cipher letters the reading gives for plain A-N (a, e, u, r, s, w, z) are among them.
- The structure also predicts the separate *d.*: cipher d = plain Q, so *q.* (que?). The end *à toi q. ma vie* is not fully clear, hence (?). *a.* is read as *à*.
- No ad headed E. A. R. I. is decrypted on the site, so there is no outside check yet: probable reading.
- Scan checked: transcription matches.

Solved by Daniel Navarro (dnl) - 12/12/2026
