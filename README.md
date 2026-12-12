> [!IMPORTANT]
> **This project has moved to [Deciphered History](https://github.com/OndrejKunc/deciphered-history/tree/main/opava-telegram-1904).** Follow the link for the latest results, source material and code. This copy remains available for earlier citations.

# The 1904 Opava telegram

**A police telegram, a newspaper report and a possible journey to the High Tatras.**

On 7 July 1904, the Silesian provincial president sent the police in Moravian Ostrava a telegram containing 52 groups of three digits. Four German words were left in plain sight. The last was *ersuche*, “I request.” The police recorded that they had acted on 9 July. What did they do?

The evidence points to **Crown Prince Friedrich August of Saxony travelling with his children via Ruttka**. The final three numbers after *ersuche* still have no reliable reading.

[Original telegrams, pp. 51–54](https://www.archives.cz/web/resources/za_opava/poctete_si_ZAO_2025-26.pdf#page=51) · [Annotated transcription](data/reading.tsv) · [Sources](SOURCES.md) · [Tests and counterexamples](RESULTS.md)

## Research update — 12 December 2026

**Did the sender count the entourage?** The same five groups can read *acht Personen Gefolge* (“eight people in the entourage”) or *Begleitpersonen gedenkt* (“accompanying persons”, then “intends”). Both readings fit every numeric position in the two telegrams under the same rules. Only five entries in the proposed key change.

A [test against Austrian government records](PERSONEN.md) supports the letters **PERSONEN** under specific assumptions. The word could start earlier, as in *Begleitpersonen*. The [police request and the later press reports](PERSONEN.md#the-police-request) remain separate questions.

**“With five of his children”** fits the gap before *und*. The German phrase *mit fünf seiner Kinder* explains why the family word appears to end in R. The three groups before *Kinder* each occur only once, so the wording remains a proposal.

A separate test places the end of *überwachen* (“to watch”) at group `779` in the 1915 comparison. That number is absent in 1904. This rules out the exact verb only if both telegrams encoded it the same way. The police could still have been asked to keep watch.

[Read the evidence, alternative readings and limits of the tests](UPDATE.md). The [annotated reading](data/reading.tsv) still has 30 positions in the main hypothesis, six provisional and 16 open.

## A clue on the back

The date on the back of the telegram gives us a day to check. On **9 July**, the [Ostrauer Tagblatt, p. 2](https://www.digitalniknihovna.cz/svkos/view/uuid:4d963475-55d2-11e4-9db2-001b63bd97ba) reported that the Saxon crown prince had left Oderberg with his family and entourage at 1:15 that morning, travelling via Ruttka to Schmecks. A [second report on 13 July](https://sbc.org.pl/Content/969395/PDF/MH-IV13294-1904-0084.pdf#page=3) identifies the five children and gives another name for Schmecks, **Tatra-Füred**.

The newspaper supplies the departure time and station. The numbers alone have yet to yield either detail.

## Try three words by hand

Suppose a number can stand for a letter, a group of letters or a word. Read the same number the same way each time.

| Proposed word | Number groups | One possible division |
|---|---|---|
| Kronprinz · crown prince | `003 586 027 909 897 586 401 493` | K · R · O · N · P · R · IN · Z |
| Kinder · children | `003 401 366 586` | K · IN · DE · R |
| Ruttka · present-day Vrútky | `586 266 178 178 627` | R · U · T · T · KA |

The proposed title gives three parts of *Kinder*. The missing piece is **366**. In the [1915 telegram](data/comparison.txt), which has a German reading on the back, the sequence `366 266 178` fits the beginning of *deutscher*. The U and T from *Ruttka* put DE in the gap.

There is a catch. With the word boundaries used in this test, the title and route also allow *Kider*. Reading 401 as IN yields *Kinder*. Reading it as I leaves *Kider*. [See both possibilities](RESULTS.md).

## The proposed reading

> Kronprinz von Sachsen [562 871 642] Kinder **und** [acht Personen Gefolge?] [420 032 060 445 384 186] **morgens** [899 390 556] [reis-?] [013] Ruttka **nach** [Tatra-Füred?] **ersuche** [016 546 475]

**Bold** words are visible on the form. Numbers in brackets are unresolved. Question marks signal particularly uncertain proposals. All remaining words are inferred. Six candidate words including *von* and the destination span 30 of the 52 numbered positions. Ten of those 30 occur only once across the two documents.

## Where the reading breaks down

The press favours **Tatra-Füred**. The seven groups also fit *Tatralomnic* and, with selective accent removal, *Tatraháza*. [The spelling matters](UPDATE.md#which-resort).

A search over five hand-picked word lists left 20 combinations. All included *Sachsen*, *Kinder* and *Ruttka*. The same 20 survived when we removed the 1915 comparison and kept the word positions and *von* fixed. The search tests the proposed interpretation within those limits. It cannot give us a probability that the reconstruction is correct.

The ending is even less constrained. Each of `016 546 475` occurs once. A request for a report and a request for discreet observation both fit. **The police instruction remains unknown.**

## Reproduce the results

From the repository root, run the following command with Python 3.10 or later. It uses only the standard library and runs offline.

```sh
python3 verify.py
python3 verify.py --verbose
```

The offline checks use [published passage counts](data/passages.tsv). To recalculate them from the Austrian edition, see [Reproducing the passage counts](PERSONEN.md#reproducing-the-passage-counts).

[Examine the scripts](src/) · [Read the 1904 numbers](data/target.txt) · [Check the five predictions](data/predictions.tsv)

## Next steps

1. **Opava.** Compare a previously unseen telegram from the same office against the five predicted values before revealing its original reading.
2. **Vienna.** Check the enclosures of file 3115/1898 for a table issued to the Silesian provincial president.
3. **Linz.** Compare the surviving key, draft and supplements in box 189 with both transcripts. The catalogue alone does not establish a match.

[Archival references and limits of each lead](SOURCES.md#next-steps-in-the-archives)

## Research credit

**GPT-6.2 Astra** carried out the original research, proposed readings and wrote the first tests. **GPT-6.3 Astra** revisited the sources and added the 12 December analysis and checks. The historical identification remains a working hypothesis.
