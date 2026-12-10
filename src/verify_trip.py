"""Cross-check the Opava telegram with newspaper anchors, retaining ambiguous cuts."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys


def align(codes, text, fixed):
    """Split text into nonempty pieces, cutting at every space. Allow homophones."""
    words = text.split()
    letters = ''.join(words)
    ends = set()
    pos = 0
    for word in words:
        pos += len(word)
        ends.add(pos)
    optional = sorted(set(range(1, pos)) - ends)
    for extra in combinations(optional, len(codes) - len(words)):
        stops = [0] + sorted(ends.union(extra))
        key = fixed.copy()
        for code, start, end in zip(codes, stops, stops[1:]):
            value = letters[start:end]
            if key.setdefault(code, value) != value:
                break
        else:
            yield key


def render(codes, key):
    return ''.join(key.get(c, '[' + c + ']' if c.isdigit() else c) for c in codes)


def extend(keys, codes, text):
    return [result for key in keys for result in align(codes, text, key)]


def main():
    target, known = [Path(p).read_text().split() for p in sys.argv[1:3]]
    assert len(known) == 28 and len(target) == 56
    assert [target[i] for i in (21, 33, 44, 52)] == ['und', 'morgens', 'nach', 'ersuche']
    title, land = target[:8], target[9:14]
    withheld, via, destination = target[17:21], target[39:44], target[45:52]
    route = extend([{}], via, 'ruttka')
    print('Route anchor', route)
    assert len(route) == 1
    # Do not prescribe any internal code boundaries, including the location of von.
    alone = extend([{}], target[:14], 'kronprinz von sachsen')
    print('Opening without 1915', len(alone), Counter(k['522'] for k in alone))
    alone = extend(alone, via, 'ruttka')
    alone = extend(alone, withheld, 'kinder')
    print('Opening with Ruttka and Kinder', len(alone), Counter(k['522'] for k in alone))
    alone = extend(alone, destination, 'tatrafüred')
    assert {k['522'] for k in alone} == {'von'}
    print('1904 alone, full anchors', len(alone), Counter(k['366'] for k in alone))
    prefix = 'heute abends trifft deutscher kaiser teschen ein'
    early = extend(route, known[:11], prefix)
    print('1915 prefix fits', len(early), '366 values', sorted({k['366'] for k in early}))
    options = extend(early, title, 'kronprinz')
    predictions = sorted({render(withheld, key) for key in options})
    print('Held-out 003 401 366 586', predictions)
    assert 'kinder' in predictions
    keys = [k for k in options if render(withheld, k) == 'kinder']
    keys = extend(keys, land, 'sachsen')
    keys = extend(keys, destination, 'tatrafüred')
    print('Place and title alignments including 1915 prefix', len(keys))
    for window in (title, land, withheld, via, destination):
        print(' '.join(window), sorted({'|'.join(k[c] for c in window) for k in keys}))
    core = title + land + withheld + via + destination
    stable = {c:keys[0][c] for c in dict.fromkeys(core) if len({k[c] for k in keys}) == 1}
    print('Fixed inside the anchors', stable)
    print('All occurrences of those fixed groups', sum(c in stable for c in target))
    print('All occurrences inside five anchors', len(core))
    print('Including von', len(core)+1)
    print('Unseen elsewhere', [c for c in target if c.isdigit() and target.count(c)==1 and c not in known and c not in core])

    # The following is a witness, not a claim that the entire key is unique.
    key = {}
    pieces = ('heute abends trifft de u t sch er kaiser teschen ein und reis gleich en tags '
              'zurück verdächt i ge person en überwachen und von reis zurück halten').split()
    assert len(known) == len(pieces)
    for code, value in zip(known, pieces):
        assert key.setdefault(code, value) == value
    assert ''.join(pieces) == ''.join((prefix+' und reis gleichen tags zurück verdächtige '
                                      'personen überwachen und von reis zurückhalten').split())
    for window, text in [(title,'kronprinz'), (land,'sachsen'), (withheld,'kinder'),
                         (via,'ruttka'), (destination,'tatrafüred')]:
        key = next(k for k in align(window, text, key)
                   if len(set(k.values())) == len(k) and all(len(k[c]) <= 2 for c in window))
    assert render(target[:14], key) == 'kronprinzvonsachsen'
    assert render(target[39:52], key) == 'ruttkanachtatrafüred'
    print('Shared key example', ' '.join(key.get(c, '['+c+']' if c.isdigit() else c) for c in target))
    print('Shared codes', {c: key[c] for c in sorted(set(target) & set(known))})
    print('Example assigned numeric occurrences', sum(c in key for c in target))
    # Hold the last two words of the 1915 middle section intact as German words.
    # Count the possible renderings ending in -en given the reis/und/zurück anchors.
    middle = extend([stable], known[17:23], 'verdächtige personen überwachen')
    print('1915 readings (679, 836, 607)', Counter(tuple(k[c] for c in known[19:22]) for k in middle))
    print('Possible 679 if 836 607 = Personen',
          sorted({k['679'] for k in middle if k['836'] == 'person'}))


if __name__ == '__main__':
    main()

