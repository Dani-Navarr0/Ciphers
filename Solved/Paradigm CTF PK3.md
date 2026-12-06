# Paradigm CTF PK3 Solution

**Ciphertext:**

>HWZTRPPVHZLHRBQBQOMZBACNOTHLYGBATBTKHERQHRVZWWXCTZLRRVZCROHCIOTBVJKCALNKFJHEIMKUHJPFNVBCGQYNZMOHGBUTDPTJTDSUBOLYPLSKIEMANXMFNDBCTNRTLLVQOXUBPAXQUVDNXUMCIFOGETZWHJDIWDBWQFXAOMWBBCQXYZFZBTRIQMYOFFMVWSFLPTHFFQUINGLAMSQJOPUESPIQGZZCTJVRLQMIIRROOGBWNPQMXFQDVFTCVGNRIXQKUYYKBRTWPCDHLAWC

## Encryption

**Double Vigenère** (KRYPTOS alphabet): the text is enciphered with one key, then again with the other

Keys: **ORDINATE** and **PENTIMENTO**

Together they act as one 40-letter key (40 = the least common multiple of 8 and 10): **BFPNBZITCSGKFENPJQHQVMWIQNUBWFAVXOZATKBJ**

**Plaintext:**
>SEVENTH MONTH I WROTE TO FIFTEEN CORRESPONDENTS IN SIX COUNTRIES SEEKING ANY WORD OF THE ITEM MOST KNEW NOTHING A FEW HAD HEARD LEGENDS OF A NEEDLE FINE ENOUGH TO SPLIT A HAIR OR PIERCE GLASS AT LAST A VIENNESE ANATOMIST SAID HE SAW SUCH AN INSTRUMENT USED AT A SURGICAL DEMONSTRATION IN BERN I WROTE TO HIS ADDRESS NO ANSWER CAME I WROTE AGAIN

>Seventh month. I wrote to fifteen correspondents in six countries seeking any word of the item. Most knew nothing. A few had heard legends of a needle fine enough to split a hair or pierce glass. At last a Viennese anatomist said he saw such an instrument used at a surgical demonstration in Bern. I wrote to his address. No answer came. I wrote again.

## How it was found

1. Unknown Cipher Analyzer (menu 1): IoC 0.0386 (flat, like random letters), no period from 2 to 30, no instant attack reads as English.
2. Column IoC for periods 31-70: period 40 stands out (z = 4.62 vs shuffled copies; pooled column IoC 0.069, English-like; every other period z <= 1.74).
3. Vigenère on the KRYPTOS tableau at period 40, key letters from letter frequencies (the analyzer's keyed-tableau attack): fitness 129.3; n-gram hill-climb of the 40 key letters: fitness 196.2, readable with a few wrong letters (7 letters per key slot).
4. Corrected reading checked exactly: all 7 letters in every one of the 40 key slots imply the same key letter (280/280), and decrypting with that key reproduces the plaintext.
5. The 40-letter key splits exactly into a key of length 8 plus a key of length 10 (positions in the KRYPTOS alphabet added). Of the 676 possible splits, one gives two dictionary words: ORDINATE and PENTIMENTO. Decrypting with PENTIMENTO and then ORDINATE reproduces the plaintext.
