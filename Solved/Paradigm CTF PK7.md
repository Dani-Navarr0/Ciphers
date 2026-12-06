# Paradigm CTF PK7 Solution

**Ciphertext:**

>FNRHTKRHSEDEJMBOWBDSCSDDXLICXULMBYQXWTGUIVNDYZBEQLVHFFFIDAKDCCJKWGOOUESCYELYMRAKIUJCUSEAXUQTYKOBVYDYMRBYWOTQEESCQSMDYDQJNPSWRSUOFMFJDYXSHCXNHVJVBYMZOZOATHTEOVLOQWZITHTEAFMKGLASTBZRDMFRJPKWJOXZXPJCBOVAZEPKAEJPPSIUJODXTXERWTLTTYMRENBJGTNMLBDJMYJDDLRCXCQCHYMJMHBEOLXEUFNJKBPRSHTEYXB

## Encryption

Two layers, applied in this order. Letters are numbered by their position in the KRYPTOS alphabet (K = 0, R = 1, Y = 2, P = 3, T = 4, O = 5, S = 6, A = 7, B = 8 ... Z = 25) in both.

1. **Vigenère** (KRYPTOS alphabet), key **ANNEAL**
2. **Hill cipher**, 3 x 3, key **ALCHEMIST** written into the matrix row by row:

   | | | |
   |---|---|---|
   | A = 7 | L = 17 | C = 9 |
   | H = 14 | E = 11 | M = 18 |
   | I = 15 | S = 6 | T = 4 |

   Each block of 3 letters (as a column of numbers) is multiplied by this matrix, modulo 26.

To decrypt: multiply each 3-letter block by the inverse matrix (rows 10 16 3 / 8 9 0 / 9 11 15), then subtract ANNEAL.

**Plaintext:**
>THREE WEEKS IN WE RISE BEFORE THE SUN AND EACH NEEDLE IS DONE BY NOON THE WHITESMITH SHOWS ME HIS TECHNIQUE FOR PURIFYING HIS METAL BEFORE DRAWING IT INTO A FINE WIRE HE HAS ME REPEAT THE SAME STEP FOUR TIMES WITH SLIGHT VARIATIONS STILL MY HAND FALTERS I AM PATIENT BUT I KNOW THIS IS NOT MY CALLING I HAVE MADE PEACE WITH IT AND WILL GO HOME SOON

>Three weeks in. We rise before the sun, and each needle is done by noon. The Whitesmith shows me his technique for purifying his metal before drawing it into a fine wire. He has me repeat the same step four times with slight variations. Still my hand falters. I am patient, but I know this is not my calling. I have made peace with it and will go home soon.

## How it was found

1. Unknown Cipher Analyzer (CCT): IoC 0.0393 (flat), no period from 2 to 69. Running keys from the solved plaintexts, stacked word keys and autokey were tried and ruled out.
2. The text has 9 repeated trigrams where random text of this length has about 2 (more than any of 2,000 random samples). Written in rows of 12, the repeats line up: all six occurrences of YMR and HTE start at positions 3 more than a multiple of 6. So there is a period of 6 on 3-letter blocks, although single letters show no period: a Hill cipher on 3-letter blocks combined with a 6-letter key.
3. Row test in KRYPTOS numbering: for each of the 17,576 possible rows, the combination of each ciphertext block is fitted to English letter frequencies with one constant for even blocks and one for odd blocks. Two rows stand out (chi-squared 39 and 42; all rows average 227); the best three rows in the best order give fitness 209.6, "reads as English". The straight numbering gives nothing (best chi-squared 86).
4. The constants are the key ANNEAL, and the inverse of the three rows is the matrix ALCHEMIST.
5. Checked by re-encrypting the plaintext (ANNEAL, then the ALCHEMIST matrix): the result equals the ciphertext exactly.
