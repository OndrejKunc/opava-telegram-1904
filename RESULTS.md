# How to check the reading

[Overview](README.md) · [Transcripts and proposed values](data/) · [Source register](SOURCES.md)

## 1. Start with the documents

The [1904 transcription](data/target.txt) preserves the line breaks and leading zeros of the numerical text. It omits punctuation, later marks and administrative fields. The [annotated version](data/reading.tsv) lists all 56 tokens in order. The 52 numbers have their own ordinal positions. A fragment in this table illustrates a consistent split, which need not be unique.

The [1915 comparison](data/comparison.txt) contains 28 numbers. Here is the working German transcription of the reverse, with capitalization and punctuation standardized.

> Heute abends trifft deutscher Kaiser Teschen ein und reist gleichen Tags zurück. Verdächtige Personen überwachen und von Reise zurückhalten.

The last sentence belongs to 1915. There is no basis for transferring its instruction to 1904.

The model gives each number a nonempty piece of a word. Repeated numbers have a fixed value, including across years when linked. Different numbers can share a value unless a run explicitly forbids it. The model excludes padding and pieces crossing word boundaries. A different codebook design could invalidate these assumptions.

**A necessary adjustment.** The literal German words *reist* and *Reise* produce zero compatible segmentations in [the alignment search](src/unanchored.py). The main comparison uses the common form *reis*. Other shared forms also work. Both *gleichen Tags* and *gleichentags* are tested in the permutation calculation. The surviving gloss may paraphrase the coded message.

## 2. Recover the missing letters

[verify_trip.py](src/verify_trip.py) fits *Ruttka* to the five groups before *nach*. There is one split. With U and T fixed, 17 ways of dividing the first seven German words over the first 11 numbers of 1915 all give 366 = DE. Fitting *Kronprinz* over the first eight numbers in 1904 then leaves two renderings of the family word, *Kider* and *Kinder*. Selecting *Kinder* fixes the split IN in the title.

This is a reconstruction of the reasoning after seeing both documents. There was no blind test.

## 3. Change the words

[challenge.py](src/challenge.py) lists the candidates. [grid.py](src/grid.py) varies all five words together. The product of 28 titles, 31 names or countries, 26 family terms and controls, 34 intermediate stops and 31 destinations is 23,786,672 tuples. Most fail immediately. Without a length cap only Ruttka, Troppau and Sillein pass the first local pattern. The algorithm prunes whole branches without trying every tuple individually.

| Limit per group in the five candidate words | 1904 only | With the normalized 1915 reading |
|---|---:|---:|
| Two characters | 2 | 2 |
| No length limit | 20 | 20 |

The [comparison without 1915](src/ablation.py) keeps 522 = *von* and the five windows fixed. Both runs leave the same set of word tuples. Under the two-character limit, only the destination varies. Without a limit, the entire result is the product of the following lists.

| Slot | Surviving strings |
|---|---|
| Title | Kronprinz, Kronprinzen, Kronprinzessin, Kronprinzpaar |
| Origin | Sachsen |
| Family | Kinder |
| Via | Ruttka |
| Destination | Tatrafüred, Tatraháza, Tatralomnicz, Tatralomnitz, Tatraszéplak |

These include inflected forms and spelling variants. The input lists were selected after the hypothesis emerged. The two-character limit is experimental. Other word boundaries, vocabulary and grammatical structures remain outside the search.

**Two counterexamples.** Changing only the unique code 493 from Z to ZESSIN changes the title to *Kronprinzessin* when longer fragments are allowed. The following two destinations even work with distinct code values and a two-character limit. The calculation standardizes the prefix to Tatra and preserves diacritics in the second part.

| Candidate | 178 | 504 | 178 | 232 | 066 | 961 | 599 |
|---|---|---|---|---|---|---|---|
| Tatra-Füred | T | A | T | RA | F | ÜR | ED |
| Tátraháza | T | A | T | RA | H | Á | ZA |

These counts describe the original candidate lists. The [12 December spelling test](UPDATE.md#which-resort) adds a shorter period spelling of *Tátra-Lomnic* outside that grid and checks how the treatment of accents affects *Tátraháza*.

## 4. Change the shared code numbers

[check_shared.py](src/check_shared.py) tests how many assignments of the shared numbers remain compatible if their identities between the two messages are permuted. It preserves repetitions inside each message. This tests a different property from changing the words.

| Proposed 1904 text | Compatible assignments | Assignments tested |
|---|---:|---:|
| Title, von Sachsen, Kinder, Ruttka, Tatra-Füred | 4 | 6,720 |
| Also Personen Gefolge | 2 | 40,320 |
| Also reis- | 2 | 40,320 |
| Last row with frequencies in 1915 preserved | 2 | 1,440 |

For the first row five values occupy five of eight positions. The other three are unconstrained. With all eight values there are two compatible assignments, the actual numbering and a cycle of 178, 266 and 366. Holding seven values and solving for the eighth recovers six individually. Codes 178 and 679 allow six and eleven readings respectively. The ratio 2/40,320 is not an error rate.

## 5. Try to complete the request

[verify_request.py](src/verify_request.py) constructs example completions using the same assignments for the first 49 numerical positions. The extra words, dates and times in that script are illustrative. The three unused groups admit, among other possibilities, *um sofortigen Bericht* and *um unauffällige Überwachung*. Neither is evidence of what the police did.

The [follow-up analysis](UPDATE.md) revisits the illustrative *mit seinen fünf* in that script. It also checks the ending with a different opening, a possible signature and a constraint from the order of the German words in 1915.

The proposed eight companions come from a rise of 14 in guest numbers for one additional party, less one prince and five children. The train and hotel parties could differ. Several alternative numbers and nouns fit the telegram.

## 6. Test a new document

Use a previously unseen numerical transcript, one three-digit group per token. Save its hash and the first output before reading the plaintext. The [prediction list](data/predictions.tsv) separates five core values from three exploratory ones.

```sh
python3 src/predict.py new.txt
python3 src/predict.py new.txt --extended
```

Record contradictions and repetitions as well as matches. If no proposed numbers occur, the test is inconclusive. The 1918 case in the source register already has a published German reading and could only be a retrospective comparison.
