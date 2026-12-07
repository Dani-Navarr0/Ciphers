# Samedi 18.6.1881 — 18810618-83

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net. **Verification pending:** independent checks of this reading are still running.

![18810618-83](images/18810618-83.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1881/18810618-83.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

83. 78d3hg. o4c4. b38. 82ge8h8. 5x738. 7gbde8. f4bde4. 1368eg. f808hg. 4. b8eh423. h3. b8c2g. xc. 0873g. h.

---

## Solution

**Cipher method:** Simple substitution of the Italian text by a mixed alphabet of digits and letters. Words are separated by full stops.

**Key:** A=8 B=0 C=7 D=2 E=4 F=1 G=6 I=3 L=5 M=b N=c O=g P=d R=e S=f T=h U=x

| Plain | A | B | C | D | E | F | G | I | L | M | N | O | P | R | S | T | U |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 8 | 0 (o) | 7 | 2 | 4 | 1 | 6 | 3 | 5 | b | c | g | d | e | f | h | x |

**Raw decryption**

> 83. CAPITO. BENE. MIA. ADORATA. LUCIA. COMPRA. SEMPRE. FIGARO. SABATO.E. MARTEDI. TI. MANDO. UN. BACIO. T.

**Plaintext (French, Catalan, Italian)**

> 83. Capito. Bene, mia adorata Lucia. Compra sempre Figaro sabato e martedì. Ti mando un bacio. T.

**English translation**

> 83. Understood. Good, my adored Lucia. Always buy the Figaro on Saturday and Tuesday. I send you a kiss. T.

**Notes**

- Found by running the CCT annealer in 8 languages; French and English gave nothing. Only Italian gave text.
- A one-to-one key, 17 symbols over 85: all 15 tokens are Italian words and the message is coherent (Lucia should buy the Figaro on the days his ads appear). No rule behind the key was found.
- 1 (F) and 6 (G) each occur only once, both in FIGARO.
- o4c4: the printer set the letter o for the digit 0 (B). The scan shows a small o.

Solved by Daniel Navarro (dnl) - 07/12/2026
