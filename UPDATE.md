# With five of his children?

12 December 2026 · [Overview](README.md) · [Earlier tests](RESULTS.md) · [Sources](SOURCES.md)

The proposed opening now reads *Kronprinz von Sachsen [mit fünf seiner?] Kinder*, “Crown Prince of Saxony [with five of his?] children.” The last letter of *Kinder* is the clue. The three words before it remain uncertain.

## A reconstruction to test

> *Kronprinz von Sachsen* [mit fünf seiner?] *Kinder* **und** [acht Personen Gefolge?] [420 032 060 445 384 186] **morgens** [Oderberg?] [556] [reis-?] [013] *Ruttka* **nach** [Tatra-Füred?] **ersuche** [016 546 475]

**Bold** words are visible on the form. *Italics* mark earlier inferences. Brackets hold tentative readings or unresolved numbers. The [annotated transcript](data/reading.tsv) keeps the original classification of all 52 positions. **No additional code value has been independently confirmed.**

## Why the R matters

The last group before the visible *und* is `586`. Both possible divisions of *Kronprinz* over the first eight groups give it the value R. Fitting *Ruttka* to the five groups before *nach* gives the same answer independently.

The earlier example *mit seinen fünf* would normally take the dative plural *Kindern*, ending in N. The proposed *mit fünf seiner Kinder* ends in R. The [alignment test](src/consistency.py) tries every way of dividing each proposed sentence across the first 21 groups, keeping the words in order. With no values fixed, *mit seinen fünf Kindern* has no solution. With `522` fixed to *von*, the new sentence has four divisions. All four put *mit · fünf · seiner* at `562 871 642`.

Each of those three numbers occurs once across the two telegrams. *Nebst fünf seiner* and *samt fünf seiner* also fit. A telegraphic style could omit an inflection altogether.

The [13 July report](https://sbc.org.pl/Content/969395/PDF/MH-IV13294-1904-0084.pdf#page=3) counts three princes and two princesses. Another daughter, Anna, was living with her mother that July. This gives “five **of** his children” a historical rationale. An [1871 report about the Russian tsar](https://jbc.bj.uj.edu.pl/Content/756153/0077_NDIGCZAS040199_109788362.pdf#page=4) provides a period example of the exact German phrase. [Family sources and references](SOURCES.md#additional-evidence-from-the-december-update).

## What could the police have been asked to do?

The [1915 transcript](data/comparison.txt) comes with a [German reading](RESULTS.md#1-start-with-the-documents) that includes *Verdächtige Personen überwachen und von Reise zurückhalten*. Can we transfer the verb *überwachen* to 1904?

The [word order test](src/word_order.py) uses the existing manual transcription. No fresh photograph was available to recheck the 1915 numbers. The argument assumes the recorded word order, a fixed meaning for each group, a nonempty fragment of one word per group, no padding and identical encoding of both occurrences of *und*. It requires no identification of the 1904 traveller.

1. No adjacent pair repeats in the 28 groups. Each *und* must therefore be a single repeated group.
2. After the second *und* we need at least three groups for *von Reise zurückhalten*. This eliminates `193` and `765`, whose second occurrences are at positions 26 and 27.
3. The two occurrences of `607` leave six intervening groups for seven words. Joining *gleichen Tags* as *gleichentags* would force one group per word and make `765` stand for *gleichentags*. It recurs in the tail where that word cannot fit.
4. Only `488` at positions 12 and 24 remains. Group `779` immediately before the second *und* must end *überwachen*. Adding `607` = EN makes `779` the entire verb in all eight local variants tested. The first three steps leave *reist* and *Reise* distinct. The [full alignment](RESULTS.md#1-start-with-the-documents) still needs a shared form.

**The 1904 telegram contains no `779`.** This excludes the literal verb only if its encoding was identical in both years. A different division, another code for the same word or a changed key could defeat the test. The noun *Überwachung* and other ways of requesting surveillance remain possible.

None of `016 546 475` occurs elsewhere. Even granting a hypothetical signature, *um Bericht, Thun* and *um Vorsorge, Thun* fit the same first 49 positions and differ only at `546`. Without a signature, *um sofortigen Bericht* and *um unauffällige Überwachung* both fit. These examples demonstrate ambiguity. The police instruction remains unknown.

## Pencil marks and the station

The [photograph test](src/marks.py) detects 11 long red strokes at both thresholds (red minus green above 43 or 52). Row bands and the assignment to numbered groups were chosen by inspection. Only numerical positions count.

| Row | Strokes after positions | Interpretation under the proposal |
|---|---|---|
| 1 | 8, 9 | After *Kronprinz* and *von* |
| 2 | 14–19 | After *Sachsen*, each of three possible words and twice inside *Kinder* |
| 3 | 24, 26 | After *Personen* and *Gefolge* |
| 4 | 34 | After `899 390`, before `556` |
| 5–7 | None detected | No division of the request |

Two strokes split *K · IN · DE · R* after K and IN. This makes the strokes unreliable as word boundaries. Their author and date are unknown.

The [9 July newspaper](https://www.digitalniknihovna.cz/svkos/view/uuid:4d963475-55d2-11e4-9db2-001b63bd97ba) suggests *Oderberg* after *morgens*. Holding the 16 proposed values for *Kronprinz von Sachsen*, *Kinder* and *Ruttka* fixed and requiring distinct fragments for different numbers leaves six divisions of *Oderberg*. Only *Oder · berg* has both parts in the modern word list below. The code can also represent fragments that never occur as separate words.

Under the same assumptions, the normalized 1915 text with *reis* and *gleichen Tags* has 796 divisions. The combined reading of `836 607` is *personen* in 516, *onen* in 98, *rsonen* in 91 and *sonen* in 91. Only *Personen* appears in the list. Allowing different numbers to mean the same thing yields 3,288 divisions and other words. Each count describes how many divisions fit the assumptions.

## Which resort?

A [1905 yearbook, p. 148](https://epa.oszk.hu/02600/02600/00032/pdf/EPA02600_jahrbuch_des_ukv_1905_32_148-173.pdf#page=1) records *Tátra-Lomnic* for 1904. Dropping the acute accent and hyphen gives **T · A · T · RA · LO · MN · IC**, even with the two-character limit. The [original grid](RESULTS.md#3-change-the-words) tested longer spellings ending in *-nicz* and *-nitz*.

The earlier *Tatraháza* example drops the first acute accent but retains the second. With distinct values, *Tatrahaza* fails even without the length limit. Allowing multiple codes for A restores it. The press still favours **Tatra-Füred**.

## Could the numbers encode alphabetical order?

[The numbering test](src/numbering.py) checks bijections of the form `(a × hundreds + b × tens + c × units + offset) mod 1000`. None of the 384,000 admissible coefficient triples preserves cyclic alphabetical order even for the ten proposed single letters. Adding an offset only rotates the order. Permuting digit positions and relabelling digits within each position also fails because no choice of leading position keeps all occurrences of each digit together. An irregularly ordered codebook remains possible.

## Reproduce the update

Run `python3 verify.py --verbose` from the repository root with Python 3.10 or later. This includes the new consistency, word order and numbering tests. Two optional checks use external files.

```sh
python3 src/consistency.py de_50k.txt
python3 src/marks.py karban.webp
```

- [Hermit Dave, FrequencyWords, German OpenSubtitles 2018](https://github.com/hermitdave/FrequencyWords/blob/525f9b560de45753a5ea01069454e72e9aa541c6/content/2018/de/de_50k.txt). The [extract](data/lexicon.tsv) retains selected counts, adds ranks and marks absent strings with a dash. It is shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The first command checks the extract against the exact upstream file. Modern subtitles serve only as a vocabulary check.
- [Pavel Karban, Novinky](https://www.novinky.cz/clanek/veda-skoly-telegram-odeslany-policii-za-cisare-pana-nejde-precist-archivari-nerozlousknou-sifru-40546597). Save the [1200 × 970 photograph](https://d15-a.sdn.cz/d_15/c_img_oe_A/kOzmiQlmfoQAuLGVIExUyIi/8a8d/zemsky-archiv-opava-telegram-sifra.jpeg?fl=cro,0,0,2466,1995%7Cres,1200,,1%7Cwebp,75) as `karban.webp`. The second command requires Pillow and NumPy and checks SHA-256 `75f24f48357ccb064ef035e29690101db73f99aae07a5c91df6f55793c22d685` before measuring.
