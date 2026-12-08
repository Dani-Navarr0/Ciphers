# Vendredi 20.7.1883 — 18830720-GIVE

> **🚩 To be reported** — solved 08/12/2026, not yet reported to apprendre-en-ligne.net.

![18830720-GIVE](images/18830720-GIVE.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1883/18830720-GIVE.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

GIVE. Mfdpf. xtvqx. uqmfj. pfg30. ftqfo. uggu5. bddpn. rcipg. outbo. ueguu. ffncs. cuugv. fo.

---

## Solution

**Cipher method:** Caesar shifts on the 25-letter alphabet without W (per ad: constant +1; or +1/+2 alternating by 5-letter group)

**Key:** Caesar on the 25-letter alphabet without W: +1 on the odd 5-letter groups, +2 on the even groups (digits not enciphered)

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher, odd groups (+1) | b | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a |
| Cipher, even groups (+2) | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b |

**Raw decryption**

> GIVE. LECOE URTOU TPLEI NDE30 ESPEN SEES5 ACCOM PAGNE NTSAN SCESS EEMBR ASSET EN.

**Plaintext (French)**

> GIVE. Le cœur tout plein de [30]es pensées [5]accompagnent sans cesse. E. embrasse ten[drement].

**English translation**

> GIVE. The heart quite full of [30]… thoughts [5]… go with you ceaselessly. E. kisses tenderly. (Probably: '…de [?], [t/m]es pensées [m'/t']accompagnent sans cesse': my/your thoughts go with me/you ceaselessly.)

**Notes**

- Found by a free period-9 Vigenère climb on 25 letters whose key came out CBBBBCCCC (only shifts 1 and 2); the shift actually changes with each printed 5-letter group: 1,2,1,2,...
- Group 2 xtvqx gives URTOU only on the 25-letter alphabet (x-2 = U without W); on 26 letters it gives VRTOV.
- French 5-gram score of the decryption 96 (French sentence ~95; other shift pairs 28). Every group reads under the rule: LE COEUR TOUT PLEI|N DE|ES PEN|SEES|ACCOM|PAGNE|NT SAN|S CESS|E EMBR|ASSE T|EN.
- Unclear: the digits 30 (group 4) and 5 (group 6) are printed inside the groups; '30 ES' may hide a word such as 'tes/mes' (misprint?) or a number; the ending EMBRASSETEN (embrasse t... en / et embrasse ...) is not fully understood.

Solved by Daniel Navarro (dnl) - 08/12/2026
