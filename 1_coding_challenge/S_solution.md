# Solution description for SX txt files
Si.txt files
    - monoalphabetic substitutions
## S1 - by hand failed
- firstly I decided to do simple atbash, these were the results:
```
atbash decoded: YTPFLBUWULBTKNUWJCFUPNUXTZWIUXBJUJLBFSBZRTNTSBFPURHZWJZEPTLFUNBTPLLPFULZNFTWJFVZSBFPZWXVPCSLTXPUSBZVYFNNUXFNZWZLBFJFNVPZIFJUYFLBTJLBULZNNLZRRLUKXBLLTJUCLUHFURTWXLFDLZWLBFNUYFRUWXKUXFUNLBFNFVPFLYFNNUXFUWJVTKWLBTETMLFWFUVBRFLLFPUSSFUPNLBFWVTKWLLBFRFLLFPNTMLBFNFVPFLYFNNUXFLBFNCYITRLBULTVVKPNYTNLTMLFWZWLBFYFNNUXFSPTIUIRCNLUWJNMTPLBFRFLLFPLBULTVVKPNYTNLTMLFWZWLBFRUWXKUXFLBFNFVTWJMTPLBFNFVTWJUWJNTTWLBFYULVBZNWFGFPSFPMFVLNTLBFUWURCNLYKNLLFNLFUVBXKFNNUXUZWNLNBTPLVTYYTWETPJNUWJUXUZWNLSUZPNTMRFLLFPNLBULRZHFLTNLUWJLTXFLBFPUNZYSRFNKINLZLKLZTWVUWNVPUYIRFLBFURSBUIFLZWYTPFEUCNLBUWLBFPFUPFXPUZWNTMNUWJTWFGFPCIFUVBTWFUPLBCFLZLVUWWTLBZJFLBFMUVLLBULNTYFRFLLFPNUPFVTYYTWUWJTLBFPNUPFPUPFLBULNZWXRFEFUHWFNNZNFWTKXB
```
It didn't work

- then I realised that we have 699 letters so quiet a lot, so calculating some letter frequencies might be useful, in cyphered text:
```json
{
'U': 13.447782546494993, 'O': 12.732474964234623, 
'F': 9.871244635193133, 'M': 8.726752503576538, 
'G': 7.1530758226037205, 'D': 6.723891273247497, 
'Y': 6.723891273247497, 'K': 5.865522174535051, 
'A': 4.291845493562231, 'E': 3.5765379113018603, 
'C': 3.004291845493562, 'B': 2.8612303290414878, 
'I': 2.8612303290414878, 'Q': 2.8612303290414878, 
'P': 1.859799713876967, 'H': 1.7167381974248928, 
'N': 1.4306151645207439, 'R': 1.2875536480686696, 
'X': 1.2875536480686696, 'V': 0.7153075822603719, 
'S': 0.5722460658082975, 'T': 0.28612303290414876, 
'W': 0.14306151645207438, 'J': 0.0, 'L': 0.0, 'Z': 0.0
}
```
And decided to take 3 most frequent out of them, compare them with english alphabet frequencies:
```json
{
    'E' : 12.0,'T' : 9.10,
    'A' : 8.12,'O' : 7.68,
    'I' : 7.31,'N' : 6.95,
    'S' : 6.28,'R' : 6.02,
    'H' : 5.92,'D' : 4.32,
    'L' : 3.98,'U' : 2.88,
    'C' : 2.71,'M' : 2.61,
    'F' : 2.30,'Y' : 2.11,
    'W' : 2.09,'G' : 2.03,
    'P' : 1.82,'B' : 1.49,
    'V' : 1.11,'K' : 0.69,
    'X' : 0.17,'Q' : 0.11,
    'J' : 0.10,'Z' : 0.07 
}
```

And simply calculate shift i.e between U and E (for U and E we need to shift U by 
10 to get E) and use this shift value as if it was a caesar shift, I got following 
results:

```
shift=10, decoded: 'LQUEYIPNPYIQZWPNAHEPUWPMQKNBPMIAPAYIERIKSQWQRIEUPSCKNAKFUQYEPWIQUYYUEPYKWEQNAEOKRIEUKNMOUHRYQMUPRIKOLEWWPMEWKNKYIEAEWOUKBEAPLEYIQAYIPYKWWYKSSYPZMIYYQAPHYPCEPSQNMYEGYKNYIEWPLESPNMZPMEPWYIEWEOUEYLEWWPMEPNAOQZNYIQFQXYENEPOISEYYEUPRREPUWYIENOQZNYYIESEYYEUWQXYIEWEOUEYLEWWPMEYIEWHLBQSYIPYQOOZUWLQWYQXYENKNYIELEWWPMERUQBPBSHWYPNAWXQUYIESEYYEUYIPYQOOZUWLQWYQXYENKNYIESPNMZPMEYIEWEOQNAXQUYIEWEOQNAPNAWQQNYIELPYOIKWNEDEUREUXEOYWQYIEPNPSHWYLZWYYEWYEPOIMZEWWPMPKNWYWIQUYOQLLQNFQUAWPNAPMPKNWYRPKUWQXSEYYEUWYIPYSKCEYQWYPNAYQMEYIEUPWKLRSEWZBWYKYZYKQNOPNWOUPLBSEYIEPSRIPBEYKNLQUEFPHWYIPNYIEUEPUEMUPKNWQXWPNAQNEDEUHBEPOIQNEPUYIHEYKYOPNNQYIKAEYIEXPOYYIPYWQLESEYYEUWPUEOQLLQNPNAQYIEUWPUEUPUEYIPYWKNMSEFEPCNEWWKWENQZMI'

shift=5, decoded: 'GLPZTDKIKTDLURKIVCZKPRKHLFIWKHDVKVTDZMDFNLRLMDZPKNXFIVFAPLTZKRDLPTTPZKTFRZLIVZJFMDZPFIHJPCMTLHPKMDFJGZRRKHZRFIFTDZVZRJPFWZVKGZTDLVTDKTFRRTFNNTKUHDTTLVKCTKXZKNLIHTZBTFITDZRKGZNKIHUKHZKRTDZRZJPZTGZRRKHZKIVJLUITDLALSTZIZKJDNZTTZPKMMZKPRTDZIJLUITTDZNZTTZPRLSTDZRZJPZTGZRRKHZTDZRCGWLNTDKTLJJUPRGLRTLSTZIFITDZGZRRKHZMPLWKWNCRTKIVRSLPTDZNZTTZPTDKTLJJUPRGLRTLSTZIFITDZNKIHUKHZTDZRZJLIVSLPTDZRZJLIVKIVRLLITDZGKTJDFRIZYZPMZPSZJTRLTDZKIKNCRTGURTTZRTZKJDHUZRRKHKFIRTRDLPTJLGGLIALPVRKIVKHKFIRTMKFPRLSNZTTZPRTDKTNFXZTLRTKIVTLHZTDZPKRFGMNZRUWRTFTUTFLIJKIRJPKGWNZTDZKNMDKWZTFIGLPZAKCRTDKITDZPZKPZHPKFIRLSRKIVLIZYZPCWZKJDLIZKPTDCZTFTJKIILTDFVZTDZSKJTTDKTRLGZNZTTZPRKPZJLGGLIKIVLTDZPRKPZPKPZTDKTRFIHNZAZKXIZRRFRZILUHD'

shift=21, decoded: 'WBFPJTAYAJTBKHAYLSPAFHAXBVYMAXTLALJTPCTVDBHBCTPFADNVYLVQFBJPAHTBFJJFPAJVHPBYLPZVCTPFVYXZFSCJBXFACTVZWPHHAXPHVYVJTPLPHZFVMPLAWPJTBLJTAJVHHJVDDJAKXTJJBLASJANPADBYXJPRJVYJTPHAWPDAYXKAXPAHJTPHPZFPJWPHHAXPAYLZBKYJTBQBIJPYPAZTDPJJPFACCPAFHJTPYZBKYJJTPDPJJPFHBIJTPHPZFPJWPHHAXPJTPHSWMBDJTAJBZZKFHWBHJBIJPYVYJTPWPHHAXPCFBMAMDSHJAYLHIBFJTPDPJJPFJTAJBZZKFHWBHJBIJPYVYJTPDAYXKAXPJTPHPZBYLIBFJTPHPZBYLAYLHBBYJTPWAJZTVHYPOPFCPFIPZJHBJTPAYADSHJWKHJJPHJPAZTXKPHHAXAVYHJHTBFJZBWWBYQBFLHAYLAXAVYHJCAVFHBIDPJJPFHJTAJDVNPJBHJAYLJBXPJTPFAHVWCDPHKMHJVJKJVBYZAYHZFAWMDPJTPADCTAMPJVYWBFPQASHJTAYJTPFPAFPXFAVYHBIHAYLBYPOPFSMPAZTBYPAFJTSPJVJZAYYBJTVLPJTPIAZJJTAJHBWPDPJJPFHAFPZBWWBYAYLBJTPFHAFPFAFPJTAJHVYXDPQPANYPHHVHPYBKXT'
```

It didn't work again.

- Having calculated those frequencies I decided to just create a simple mapping, 
so U is mapped to E, O to T etc. (going in order, from highest frequencies to lowest)

```
decoded: 'UIRETSANATSIFOANMPEAROALIHNGALSMAMTSEYSHCIOIYSERACVHNMHBRITEAOSIRTTREATHOEINMEDHYSERHNLDRPYTILRAYSHDUEOOALEOHNHTSEMEODRHGEMAUETSIMTSATHOOTHCCTAFLSTTIMAPTAVEACINLTEXTHNTSEOAUECANLFALEAOTSEOEDRETUEOOALEANMDIFNTSIBIWTENEADSCETTERAYYEAROTSENDIFNTTSECETTEROIWTSEOEDRETUEOOALETSEOPUGICTSATIDDFROUIOTIWTENHNTSEUEOOALEYRIGAGCPOTANMOWIRTSECETTERTSATIDDFROUIOTIWTENHNTSECANLFALETSEOEDINMWIRTSEOEDINMANMOIINTSEUATDSHONEKERYERWEDTOITSEANACPOTUFOTTEOTEADSLFEOOALAHNOTOSIRTDIUUINBIRMOANMALAHNOTYAHROIWCETTEROTSATCHVETIOTANMTILETSERAOHUYCEOFGOTHTFTHINDANODRAUGCETSEACYSAGETHNUIREBAPOTSANTSEREARELRAHNOIWOANMINEKERPGEADSINEARTSPETHTDANNITSHMETSEWADTTSATOIUECETTEROAREDIUUINANMITSEROARERARETSATOHNLCEBEAVNEOOHOENIFLS'
```

And again it didn't work.

- since in cyphered text U has frequency ```13.4``` and O has ```12.73``` I decided to
simply set:
    - U to E 
    - O to T 
which seemed a reasonable decision, however didn't give me much yet. 
Thus I also decided to calculate frequencies of all 2-grams, I got:
```json
{
    'OY': 4.7277936962750715, 'YU': 3.151862464183381, 
    'UO': 2.5787965616045847, 'UM': 2.292263610315186, 
    'FD': 2.148997134670487, 'UF': 2.148997134670487, 
    'MO': 2.148997134670487, 'UK': 2.005730659025788, 
    ...
}
```
I compared what I got with table from: https://homepages.math.uic.edu/~leon/mcs425-s08/handouts/char_freq2.pdf

And saw that most frequent 2-grams are 
```json
{
    'th': 330, 'he': 302, 
    'an': 181, 'in': 179,
    'er': 169, 'nd': 146,
    're': 133, 'ed': 126
}
```

Since I already set O to T, and OY and TH are most frequent 2-grams, a reasonbale 
decision was to set Y to H. And this also works really well with second most frequent
2-grams: YU and HE, since we set Y to H, and U is already set to E, YU = HE 

Currently I have mappings:
- U => E
- O => T
- Y => H

I did the same for 3-grams and got:
```json
{
    'OYU': 2.8694404591104736, 
    'UOY': 1.1477761836441895, 
    'OYF': 1.1477761836441895, 
    'FDQ': 1.1477761836441895,
}
```

Most frequent 3-grams are (from: https://calmcode.io/datasets/english_3grams):
```json
the,77534223
and,30997177
ing,30679488
ent,17902107
```
Here I saw that ```OYU``` based on my previous mappings indeed is ```THE```,
however ```UOY = ETH``` is not ```AND```, so at least I was kinda sure that I mapped U,O,Y correctly.


And for 4-grams:
```json
{
    'OYFO': 0.8620689655172413, 'OYUM': 0.8620689655172413, 
    'UOYU': 0.7183908045977011, 'BUMM': 0.5747126436781609,
    'UMMF': 0.7183908045977011, 'MMFC': 0.7183908045977011, 
    'DOYU': 0.7183908045977011, 'IUOO': 0.7183908045977011, 
    'UOOU': 0.7183908045977011, 'OOUK': 0.7183908045977011, 
}
```
In 4-grams we could see that OYU are really frequent in them 
(U => E, O => T, Y => H). So making a substitution for ```OYFO```, we get: ```TH_T```
which looks very similar to ```THAT``` which makes setting F=>A a pretty reasonable 
decision.

Now having four reasonable substitutions:
- U => E
- O => T
- Y => H
- F => A

Another 4-grams worth looking at:
- ```OYUM``` => ```THE_```
- ```DOYU``` => ```_THE```
- ```IUOO``` => ```_ETT```



Then I checked some 5-grams cause we could see that in 4-grams there was a lot of OUY 
letters, so maybe in 5-grams they would return and we could guess the word

```json
{
    'UMMFC': 0.7194244604316548, 'IUOOU': 0.7194244604316548, 
    'UOOUK': 0.7194244604316548, 'BUMMF': 0.5755395683453237, 
    'MMFCU': 0.5755395683453237, 'OYUMU': 0.5755395683453237, 
    'YUMUE': 0.5755395683453237, 'ADOYU': 0.4316546762589928,
}
```
- ```OYUMU``` => ```THE_E``` - we had ```OYUM``` in 4-gram and now we also have it but 
with one additional letter at the end, and resulting word is very similar to english 
word ```THERE```, thus we can set M => R

- U => E
- O => T
- Y => H
- F => A
- M => R

Since now we know F => A, and in 3-grams we had: ```FDQ: 1.1477761836441895``` which starts with F, and since ```and: 30997177``` is one of the most frequent ones we 
can gues that ```FDQ = AND```, so we have another mappings:

- U => E
- O => T
- Y => H
- F => A
- M => R
- D => N
- Q => D

## S1 - automated by hill climbing
However at this point with such manual solving I got stuck and couldn't work out
next mappings so after some more research I decided to use standard **hill climbing** method (https://wildonblog.wordpress.com/2018/05/22/hill-climbing-on-substitution-ciphers/), 
it should work since in S1 we have 699 letters so quite a lot.

Code for this is script ```hill_climb.py```.

1) We need a few megabytes of english text so that we can create a map of frequencies of 4-grams,
instead of simple probabilites we take log probabilites because when calculating scores we would get really
small numbers, and log probs counter this
2) Once we have log probs, scoring function is very simple: we take every 4-gram of our ciphered text (after applying mapping to it) and
add probabilities of these 4-grams in our text, probabilites we have from step 1)
3) To start our algorithm we need an initial mapping, and good candidate for it is simply calculating frequencies of letters in ciphered 
text and setting most frequent letters from ciphered text to most frequent letters in English
4) After all this setup we do a simple loop:
    - for given mapping we randomly change mappings for two letters
    - we calculate score for this new mapping
    - if score is higher than the current score we save this mapping and update score and set failed_mappings to 0
    - if score is less, we undo the change made to the mapping and increase number of failed_mappings 
    - once failed_mappings are greater than N (so our random changes didn't improve the mapping), we end current loop and 
    check if our mapping is the best
5) After loop ends we return mapping and decipher the text

Deciphered text I got using this method:
```
MORE THAN A THOUSAND YEARS AGO IN BAGHDAD THE PHILOSOPHER ALKINDI WROTE A SHORT TREATISE ON DECIPHERING CRYPTOGRAPHIC MESSAGES IN IT HE 
DESCRIBED A METHOD THAT IS STILL TAUGHT TODAY TAKE A LONG TEXT IN THE SAME LANGUAGE AS THE SECRET MESSAGE AND COUNT HOW OFTEN EACH LETTER 
APPEARS THEN COUNT THE LETTERS OF THE SECRET MESSAGE THE SYMBOL THAT OCCURS MOST OFTEN IN THE MESSAGE PROBABLY STANDS FOR THE LETTER THAT 
OCCURS MOST OFTEN IN THE LANGUAGE THE SECOND FOR THE SECOND AND SOON THE MATCH IS NEVER PERFECT SO THE ANALYST MUST TEST EACH GUESS 
AGAINST SHORT COMMONWORDS AND AGAINST PAIRS OF LETTERS THAT LIKE TO STAND TOGETHER A SIMPLE SUBSTITUTION CAN SCRAMBLE THE ALPHABET IN MORE 
WAYS THAN THERE ARE GRAINS OF SAND ON EVERY BEACH ON EARTH YET IT CANNOT HIDE THE FACT THAT SOME LETTERS ARE COMMON AND OTHERS ARE RARE 
THAT SINGLE WEAKNESS IS ENOUGH
```

Mapping:
```
ciphered letters: ABCDEFGHIJKLMNOPQRSTUVWXYZ 
english letter:   IMGNCAOPLZRQSFTUDBKVEWXYHJ 
```

## S2 - hill climbing
After solving S1, since I already implemented hill climbing and S2 had 282 letters and no spaces and punctuation
I also run my hill_climb.py script and got:

Deciphered text:
```
IN FIFTEEN EIGHTY SIX MARY QUEEN OF SCOTS WROTE TO ANTHONY BABINGTON FROM HER PRISON 
USING A CIPHER OF SYMBOLS AND CODEWORDS HER LETTERS PASSED THROUGH THE HANDS OF THOMAS 
PHELIPPES WHO BROKE THE CIPHER BY COUNTING SYMBOLS THE DECRYPTED LETTERS PROVED THAT 
SHE HAD APPROVED A PLOT AGAINST ELIZABETH AND SHE WAS EXECUTED THE FOLLOWING YEAR
```

Mapping:
```
ciphered letters: ABCDEFGHIJKLMNOPQRSTUVWXYZ 
english letters:  THDKCJZMELVUGOFQWXRBNYASPI
```

## S3 

### After running hill climb
```
cipher: ABCDEFGHIJKLMNOPQRSTUVWXYZ
plain:  BANZOEFIDWXHPVQYKMRULGCJST
IN GANWARU NINETEEN SEVENTEEN PRITISH CODEPREAKERS IN ROOM FORTU READ A BERMAN TELEBRAM THAT OFFERED MEXICO AN ALLIANCE IF AMERICA ENTERED THE YAR
```
We can see that this is almost solved, but mapping is still not good enough, since there
are too few letters, so either we correct it by hand or use the knowledge about spaces and
do some word scoring on top of 4-gram scoring.


### Word scoring
By using word scoring (we don't remove whitespaces, and on top of 4grams we count words from 
corpus and calculate their probabilites, then from ciphered text we count 4grams and words, our final score is 4gram score plus word score * weight so that word scores don't dominate,
because we want them to nudge our solver into right direction, not overtake our 4gram solution)
```
cipher: ABCDEFGHIJKLMNOPQRSTUVWXYZ
plain:  GANQOEFIDUXHBVPWKMRYLJCZST
IN JANUARY NINETEEN SEVENTEEN BRITISH CODEBREAKERS IN ROOM FORTY READ A GERMAN TELEGRAM THAT OFFERED MEXICO AN ALLIANCE IF AMERICA ENTERED THE WAR
```

### Manual solving
Since word spaces are kept we can deduce a lot by looking at the cipher and using some
manual tools.

Ciphered text:
```
HC VBCJBST CHCFZFFC YFNFCZFFC MSHZHYL WEIFMSFBQFSY HC SEER GESZT SFBI B AFSRBC ZFUFASBR ZLBZ EGGFSFI RFKHWE BC BUUHBCWF HG BRFSHWB FCZFSFI ZLF PBS
```

Since we know spaces are kept, we can see that there is ```B``` letter which is alone, thus we can pretty safely
assume that there is a mapping: ```B => A```


We can also see that we have a few 2-grams which must be proper english words: ```HC, BC, HG```

Most common 2 letter english words are:
```
to, of, in, it, is, as, at, be, we, he, so, on, an, or, do, if, up, by, my, me, go, no, am, us
```

- Letter frequencies:
```json
// ciphered letters frequencies
{
    'F': 18.548387096774192, 'B': 11.29032258064516, 
    'S': 10.483870967741936, 'C': 9.67741935483871, 
    'H': 7.258064516129033, 'Z': 7.258064516129033,
}
// english frequencies
{
    'E': 12.0, 'T': 9.1, 
    'A': 8.12, 'O': 7.68, 
    'I': 7.31, 'N': 6.95,
}
```
So we can set ```F => E```

- 2-grams


```json
// ciphered letters frequencies
{
    'FS': 4.9504950495049505, 'BC': 3.9603960396039604,
    'ZF': 3.9603960396039604, 'FC': 3.9603960396039604, 
    'SF': 3.9603960396039604, 'HC': 2.9702970297029703, 
    'BS': 1.9801980198019802, 'FF': 1.9801980198019802, 
}
// english
{
    'th': 330, 'he': 302, 
    'an': 181, 'in': 179,
    'er': 169, 'nd': 146,
    're': 133, 'ed': 126
}
```

We have ```BC``` as most frequent starting with A (B => A) and in english we have ```AN``` as most frequent starting with A so we can set  ```C => N```

We set ```C => N```, and we can see our ciphered text starts with ```HC```, so reasonable
guess would be to set H => I, and we would get ```HC => IN```

Our current mapping is:

- B => A
- F => E
- C => N
- H => I

By using utility function ```do_simple_replacing``` with above mapping we get:

```c
// partially decoded
IN _AN_A__ NINE_EEN _E_EN_EEN __I_I__ ___E__EA_E__ IN ____ _____ _EA_ A _E__AN _E_E__A_ __A_ ___E_E_ _E_I__ AN A__IAN_E I_ A_E_I_A EN_E_E_ __E _A_

// original ciphered
HC VBCJBST CHCFZFFC YFNFCZFFC MSHZHYL WEIFMSFBQFSY HC SEER GESZT SFBI B AFSRBC ZFUFASBR ZLBZ EGGFSFI RFKHWE BC BUUHBCWF HG BRFSHWB FCZFSFI ZLF PBS
```

We can easily see that ```CHCFZFFC``` probably is ```NINETEEN```, so we get another mapping Z => T

After applying updated mapping we get:

```c
// partially decoded
IN _AN_A__ NINETEEN _E_ENTEEN __ITI__ ___E__EA_E__ IN ____ ___T_ _EA_ A _E__AN TE_E__A_ T_AT ___E_E_ _E_I__ AN A__IAN_E I_ A_E_I_A ENTE_E_ T_E _A_

// original
HC VBCJBST CHCFZFFC YFNFCZFFC MSHZHYL WEIFMSFBQFSY HC SEER GESZT SFBI B AFSRBC ZFUFASBR ZLBZ EGGFSFI RFKHWE BC BUUHBCWF HG BRFSHWB FCZFSFI ZLF PBS
```

Now we can see that: ```T_AT = ZLBZ``` so we can guess that L => H

Current mapping is:
- B => A
- F => E
- C => N
- H => I
- Z => T
- L => H

We apply our mapping again:

```c
// decoded
IN _AN_A__ NINETEEN _E_ENTEEN __ITI_H ___E__EA_E__ IN ____ ___T_ _EA_ A _E__AN TE_E__A_ THAT ___E_E_ _E_I__ AN A__IAN_E I_ A_E_I_A ENTE_E_ THE _A_

// original
HC VBCJBST CHCFZFFC YFNFCZFFC MSHZHYL WEIFMSFBQFSY HC SEER GESZT SFBI B AFSRBC ZFUFASBR ZLBZ EGGFSFI RFKHWE BC BUUHBCWF HG BRFSHWB FCZFSFI ZLF PBS
```
From ```_E_ENTEEN = YFNFCZFFC``` we can safely guess that ```_E_ENTEEN = SEVENTEEN```, so we get mappings:
Y => S, N => V

We get:

```c
// decoded
IN _AN_A__ NINETEEN SEVENTEEN __ITISH ___E__EA_E_S IN ____ ___T_ _EA_ A _E__AN TE_E__A_ THAT ___E_E_ _E_I__ AN A__IAN_E I_ A_E_I_A ENTE_E_ THE _A_

// original
HC VBCJBST CHCFZFFC YFNFCZFFC MSHZHYL WEIFMSFBQFSY HC SEER GESZT SFBI B AFSRBC ZFUFASBR ZLBZ EGGFSFI RFKHWE BC BUUHBCWF HG BRFSHWB FCZFSFI ZLF PBS
```

This might be not the safest guess but ```__ITISH = MSHZHYL``` and this looks really similar to the word ```BRITISH```,
so we make mapping: M => B, S => R and see what we will get:


```c
// decoded
IN _AN_AR_ NINETEEN SEVENTEEN BRITISH ___EBREA_ERS IN R___ __RT_ REA_ A _ER_AN TE_E_RA_ THAT ___ERE_ _E_I__ AN A__IAN_E I_ A_ERI_A ENTERE_ THE _AR

// original
HC VBCJBST CHCFZFFC YFNFCZFFC MSHZHYL WEIFMSFBQFSY HC SEER GESZT SFBI B AFSRBC ZFUFASBR ZLBZ EGGFSFI RFKHWE BC BUUHBCWF HG BRFSHWB FCZFSFI ZLF PBS
```

This time we can see ```ENTERE_ = FCZFSFI```, ```ENTERE_ = ENTERED``` so we get I => D


```c
// decoded
IN _AN_AR_ NINETEEN SEVENTEEN BRITISH __DEBREA_ERS IN R___ __RT_ READ A _ER_AN TE_E_RA_ THAT ___ERED _E_I__ AN A__IAN_E I_ A_ERI_A ENTERED THE _AR

// original
HC VBCJBST CHCFZFFC YFNFCZFFC MSHZHYL WEIFMSFBQFSY HC SEER GESZT SFBI B AFSRBC ZFUFASBR ZLBZ EGGFSFI RFKHWE BC BUUHBCWF HG BRFSHWB FCZFSFI ZLF PBS
```

This time we can try ```TE_E_RA_ = ZFUFASBR``` and ```TE_E_RA_ = TELEGRAM```, since before it we have READ so it would make sense,
we would get: U => L, A => G, R => M:

```c
// decoded
IN _AN_AR_ NINETEEN SEVENTEEN BRITISH __DEBREA_ERS IN R__M __RT_ READ A GERMAN TELEGRAM THAT ___ERED ME_I__ AN ALLIAN_E I_ AMERI_A ENTERED THE _AR

// original
HC VBCJBST CHCFZFFC YFNFCZFFC MSHZHYL WEIFMSFBQFSY HC SEER GESZT SFBI B AFSRBC ZFUFASBR ZLBZ EGGFSFI RFKHWE BC BUUHBCWF HG BRFSHWB FCZFSFI ZLF PBS
```
So far our guesses are spot on, since decoded text makes more and more sense. This time we can make many more reasonable mappings:
- ```IF = I_ = HG``` --> G => F
- ```AMERICA = AMERI_A = BRFSHWB``` --> W => C
- ```WAR = _AR = PBS``` --> P => W

```c
// decoded
IN _AN_AR_ NINETEEN SEVENTEEN BRITISH C_DEBREA_ERS IN R__M F_RT_ READ A GERMAN TELEGRAM THAT _FFERED ME_IC_ AN ALLIANCE IF AMERICA ENTERED THE WAR

// original
HC VBCJBST CHCFZFFC YFNFCZFFC MSHZHYL WEIFMSFBQFSY HC SEER GESZT SFBI B AFSRBC ZFUFASBR ZLBZ EGGFSFI RFKHWE BC BUUHBCWF HG BRFSHWB FCZFSFI ZLF PBS
```
- ```CODEBREAKERS = C_DEBREA_ERS = WEIFMSFBQFSY``` --> E => O, Q => K

```c
// decoded
IN _AN_AR_ NINETEEN SEVENTEEN BRITISH CODEBREAKERS IN ROOM FORT_ READ A GERMAN TELEGRAM THAT OFFERED ME_ICO AN ALLIANCE IF AMERICA ENTERED THE WAR

// original
HC VBCJBST CHCFZFFC YFNFCZFFC MSHZHYL WEIFMSFBQFSY HC SEER GESZT SFBI B AFSRBC ZFUFASBR ZLBZ EGGFSFI RFKHWE BC BUUHBCWF HG BRFSHWB FCZFSFI ZLF PBS
```
- ```MEXICO = ME_ICO = RFKHWE``` --> K => X

```c
// decoded
IN _AN_AR_ NINETEEN SEVENTEEN BRITISH CODEBREAKERS IN ROOM FORT_ READ A GERMAN TELEGRAM THAT OFFERED MEXICO AN ALLIANCE IF AMERICA ENTERED THE WAR

// original
HC VBCJBST CHCFZFFC YFNFCZFFC MSHZHYL WEIFMSFBQFSY HC SEER GESZT SFBI B AFSRBC ZFUFASBR ZLBZ EGGFSFI RFKHWE BC BUUHBCWF HG BRFSHWB FCZFSFI ZLF PBS
```

We must decrypt ```_AN_AR_ = VBCJBST```, each letter needed is different, my guess is  ```JANUARY = _AN_AR_ = VBCJBST```,
- V => J
- J => U
- T => Y

Final decrypted message is:

```c
// decoded
IN JANUARY NINETEEN SEVENTEEN BRITISH CODEBREAKERS IN ROOM FORTY READ A GERMAN TELEGRAM THAT OFFERED MEXICO AN ALLIANCE IF AMERICA ENTERED THE WAR

// original
HC VBCJBST CHCFZFFC YFNFCZFFC MSHZHYL WEIFMSFBQFSY HC SEER GESZT SFBI B AFSRBC ZFUFASBR ZLBZ EGGFSFI RFKHWE BC BUUHBCWF HG BRFSHWB FCZFSFI ZLF PBS

// mapping
ciphered letters: ABCDEFGHIJKLMNOPQRSTUVWXYZ
english letters:  GAN_OEFIDUXHBV_WKMRYLJC_ST
```

## S4 - with polish letters
We also have whitespaces so we used solver from S3 with whitespaces enabled and polish corpus and we got:

```
cipher: AĄBCĆDEĘFGHIJKLŁMNŃOÓPRSŚTUWYZŹŻ
plain:  BSŚCDŃZATMWĄŻŁŹJHGURĘÓĆPKYIELOFN

N PZĄŁCIĄ TYKIÓR ŁBIENIĘŻKET TZBYŁBIEKTEPO ŁZĄPIEPO ZOWĄ MAZIAC ZESENKWI OŁTNOZBYĆ OWALDONACIE NIZCIWUN CIEMIERWIES ECIPMY. BZOLIĆ TO BA HOMORÓ TEOZII HEZMĄTARSI, A CIE KAMES KTATYKTYWI. ZABEM B SEZBYM ZUFYRWIM I JECZYWIEM BYPADKWIM RBYTAĆ HOTEM NIAŁOMOGRI CIEMIERWIES AZMII HZBEB HZANIE KIEŁEM DAT.
```

Which was not ideal, running solver without whitespaces enabled we got:
```
cipher: AĄBCĆDEĘFGHIJKLŁMNŃOÓPRSŚTUWYZŹŻ
plain:  ZJFNLŹRATMKUĄDŃHPŚÓCŁĘĆGSYIEBOŻW

W GRUDNIU TYSIĘC DZIEWIŁĄSET TRZYDZIESTEGO DRUGIEGO ROKU MARIAN REJEWSKI ODTWORZYĆ OKABLOWANIE WIRNIKÓW NIEMIECKIEJ ENIGMY. ZROBIĆ TO ZA POMOCĘ TEORII PERMUTACJI, A NIE SAMEJ STATYSTYKI. RAZEM Z JERZYM RÓŻYCKIM I HENRYKIEM ZYGALSKIM CZYTAĆ POTEM WIADOMOŚCI NIEMIECKIEJ ARMII PRZEZ PRAWIE SIEDEM LAT.
```
This time we got much better result. But still there were some mistakes in it.

We can manually improve our mapping:

```json
{
    "cipher": "AĄBCĆDEĘFGHIJKLŁMNŃOÓPRSŚTUWYZŹŻ",
    "polish": "ZJĘNBŃRATMKUŹDĆŻPÓŚCĄHLGSYIEFOŁW"
}
```
- We can see from ```TYSIHC = FTŚUPO```, that P => Ą instead of mapping as H, 
- ```DZIEWIĄŹSET = KAUWŻUÓJŚWF```, Ó => Ę, J => Ć
- ```ODTWORZYL = ZKFŻZEATR```, R => Ł
- ```OKAFBOWANIE = ZHĘYĆZŻĘCUW```, Y => B, Ć => L
- ```WIRNIKŚW = ŻUECUHŃŻ```, Ń => Ó
- ```ŻENRYKIEM = ŁWCETHUWG```, Ł => H
- ```WIADOMOÓCI = ŻUĘKZGZNOU```, N => Ś

```json
{
    "cipher":           "AĄBCĆDEĘFGHIJKLŁMNŃOÓPRSŚTUWYZŹŻ",
    "updatedpolish":    "ZJĘNLŃRATMKUĆDĆHPŚÓCĘĄŁGSYIEBOŁW"
}
```

After these changes we get:
```c
// decoded
W GRUDNIU TYSIĄC DZIEWIĘĆSET TRZYDZIESTEGO DRUGIEGO ROKU MARIAN REJEWSKI ODTWORZYŁ OKABLOWANIE WIRNIKÓW NIEMIECKIEJ ENIGMY ZROBIŁ TO ZA POMOCĄ TEORII PERMUTACJI A NIE SAMEJ STATYSTYKI RAZEM Z JERZYM RÓŁYCKIM I HENRYKIEM ZYGALSKIM CZYTAŁ POTEM WIADOMOŚCI NIEMIECKIEJ ARMII PRZEZ PRAWIE SIEDEM LAT

// ciphered
Ż SEIKCUI FTŚUPO KAUWŻUÓJŚWF FEATKAUWŚFWSZ KEISUWSZ EZHI GĘEUĘC EWĄWŻŚHU ZKFŻZEATR 
ZHĘYĆZŻĘCUW ŻUECUHŃŻ CUWGUWOHUWĄ WCUSGT. AEZYUR FZ AĘ MZGZOP FWZEUU MWEGIFĘOĄU, Ę CUW 
ŚĘGWĄ ŚFĘFTŚFTHU. EĘAWG A ĄWEATG EŃŹTOHUG U ŁWCETHUWG ATSĘĆŚHUG OATFĘR MZFWG ŻUĘKZGZNOU 
CUWGUWOHUWĄ ĘEGUU MEAWA MEĘŻUW ŚUWKWG ĆĘF.
```


