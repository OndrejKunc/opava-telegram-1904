"""Reproduce the 1904/1915 comparison. German spellings are normalized."""
from collections import Counter
from pathlib import Path

project = Path(__file__).resolve().parents[1]
from unanchored import align, gloss_words


def read(name):
    return (project / 'data' / (name + '.txt')).read_text(encoding='utf-8').split()


def projection(keys, codes):
    return {tuple(d[c] for c in codes) for d in keys}


def extend(keys, codes, text, unique):
    return [out for d in keys for out in align(codes, text.split(), d, unique)]


def main():
    target, known = read('target'), read('comparison')
    opening = {}
    for codes, pieces in [(target[:14], 'k r o n p r in z von s a ch s en'),
                          (target[17:21], 'k in de r'), (target[39:44], 'r u t t ka')]:
        for code, piece in zip(codes, pieces.split(), strict=True):
            assert opening.setdefault(code, piece) == piece
    party = target[22:27]
    ending = target[53:]
    assert party == '056 836 607 679 109'.split()
    assert ending == '016 546 475'.split()
    counts = Counter(known + target)
    unknown = target[14:17] + party + target[27:33] + target[34:39] + ending
    assert len(unknown) == 22
    print('Without another occurrence:', [c for c in unknown if counts[c] == 1])
    print('With a second occurrence:', [c for c in unknown if counts[c] > 1])
    assert all(counts[c] == 1 for c in ending)
    parties = 523 - 522
    print('Parties:', parties, 'Guests:', 754 - 740, 'Other than family:', 754 - 740 - 1 - 5)
    assert parties == 1
    for joined in (False, True):
        for unique in (False, True):
            # No assumed code boundaries within 1915. Force only five cross-year
            # values from the three 1904 windows above, including the route.
            assert set(opening).intersection(known) == set("366 266 178 522 607".split())
            keys = list(align(known, gloss_words(joined, 'reis'), opening, unique))
            print('joined:', joined, 'unique:', unique, '1915 fits:', len(keys))
            assert projection(keys, ['193']) == {('reis',)}
            if unique:
                assert projection(keys, ['779']) == {('überwachen',)}
            for noun in ('gefolge', 'begleitung', 'geleit', 'eskorte', 'entourage'):
                trial = extend(keys, party, 'acht personen ' + noun, unique)
                print(noun, len(trial), sorted(projection(trial, party)))
                if noun == 'begleitung':
                    assert not trial
            fits = extend(keys, party, 'acht personen gefolge', unique)
            assert projection(fits, party) == {('acht','person','en','ge','folge')}
            assert projection(fits, ['779']) == {('überwachen',)}
            for other in ('sieben', 'neun', 'zehn'):
                assert len(extend(keys, party, other + ' personen gefolge', unique)) == len(fits)
            # A common complete assignment for the first 49 numeric occurrences.
            # The unattested parts are examples only. Numerals denote quantities.
            keys49 = fits
            for window, hypothesis in [(target[14:17], 'mit seinen fünf'),
                                       (target[27:33], 'am 9 juli 1 uhr 15'),
                                       (target[34:39], 'oder berg durch reis über'),
                                       (target[45:52], 'tatrafüred')]:
                keys49 = extend(keys49, window, hypothesis, unique)
            assert keys49
            print('Fits including illustrative parts:', len(keys49))
            # Each witness uses exactly the SAME key through "ersuche".
            common = keys49[0]
            assert sum(c in common for c in target) == 49
            assert not set(common).intersection(ending)
            for request in ('um unauffällige überwachung', 'um sofortigen bericht',
                            'um entsprechende vorsorge', 'verdächtige personen überwachen'):
                choices = extend([common], ending, request, unique)
                print('ersuche', request, 'compatible:', bool(choices))
                if request.endswith('überwachen'):
                    assert bool(choices) == (not unique)
                else:
                    assert len(choices) == 1
                    assert all(c in choices[0] for c in target if c.isdigit())
            if unique:
                # The last group might be a signature. The remaining two
                # positions still cannot discriminate among these requests.
                for request in ('um überwachung', 'um bericht', 'um vorsorge'):
                    assert len(extend([common], ending[:2], request, unique)) == 1


if __name__ == '__main__':
    main()

