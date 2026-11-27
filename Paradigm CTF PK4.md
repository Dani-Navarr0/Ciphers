# Paradigm CTF PK4 Solution

**Ciphertext:**

>YOVISYUAFKUQNRJQLZTAZTMQOUKELJKCYUWIDSPSWRJRUEZNIFPUMUHQFFVBGOBEPWNTZGKVUTOVFSADUJUAYGWKQYOGNKHZVQMEWHSJGJFOBPHXKAPEXPWRJTSPSIJLCSXYTLDFBNZNPUAZNBZPKRFCUZDDZHZULZVPVWCXSIUVSCCFATGSJPNIGCJVTMUPTCGRTOFRXWCYKOMXOJKCECRUCKBDCIYJ

## Encryption

Three layers, applied in this order:

1. **Columnar Transposition**, 8 columns: the plaintext is written in rows of 8 and the columns are read in the order 6, 2, 3, 5, 1, 4, 0, 7 (columns numbered from 0). As a key string in the toolkit's keyword form: **64125307**
2. **Vigenère** (KRYPTOS alphabet), key **VERDIGRIS**
3. **Vigenère** (KRYPTOS alphabet), key **OCHRE**

(The two Vigenère layers can be applied in either order; together they act as one 45-letter key.)

**Plaintext:**
>TWO YEARS IN THE NEEDLES TRAIL LED ME TO A CRAFTSMAN NAMED THE WHITESMITH ON THE ROAD TO HIS ALPINE WORKSHOP I REREAD HIS PERFUNCTORY LETTERS HE MET ME AT THE GATES AND LED ME TO A STONE BARN STACKED WITH WINTER FODDER ONE OF HIS NEEDLES IS HIDDEN IN THE BARN I HAVE BEGUN TO WORK

>Two years in, the needle's trail led me to a craftsman named the Whitesmith. On the road to his alpine workshop I reread his perfunctory letters. He met me at the gates and led me to a stone barn stacked with winter fodder. One of his needles is hidden in the barn. I have begun to work.

## How it was found

1. Unknown Cipher Analyzer (using CCT): IoC 0.0382 (flat, like random letters), no period from 2 to 30, no instant attack reads as English.
2. Column IoC for periods 2-56: period 45 stands out (z = 4.2; 1 of 3,000 shuffled copies reaches it). Annealing a plain 45-letter key does not give English, so the key is applied to text that is still transposed.
3. PK3's 40-letter key turned out to be two words added together (ORDINATE + PENTIMENTO), so period 45 was read as two keys of lengths 9 and 5.
4. Every column order of widths 2-7 in the four layouts, each with a 9 + 5 double key on the KRYPTOS tableau annealed by 5-gram score (a C kernel written for this, checked on planted ciphers): no order reads as English, but the best results all share one key pair, and one of its 26 equivalent forms is two dictionary words, VERDIGRIS and OCHRE.
5. Removing VERDIGRIS and OCHRE from the ciphertext leaves a text with IoC 0.0739 and English letter counts: a pure transposition.
6. Unknown Cipher Analyzer on that text: exhaustive columnar, width 8, order [6, 2, 3, 5, 1, 4, 0, 7], Write Rows / Read Columns, fitness 209.2, "reads as English".
7. Checked by re-encrypting the plaintext (columnar, then VERDIGRIS, then OCHRE): the result equals the ciphertext exactly.
