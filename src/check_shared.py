"""Cross-check the shared symbols. Python 3.10+, standard library only."""
from collections import Counter
from itertools import permutations, product
from pathlib import Path

project = Path(__file__).resolve().parents[1]
from unanchored import align, gloss_words, solve_free
from verify_trip import extend


def read(name):
    return (project / 'data' / (name + '.txt')).read_text(encoding='utf-8').split()


def hypotheses(target, shared):
    # Derive cuts from 1904 alone, without hypothesizing where the letters
    # or word boundaries fell in the known 1915 plaintext.
    first = [{}]
    for codes, text in [(target[:14], 'kronprinz von sachsen'), (target[17:21], 'kinder'),
                        (target[39:44], 'ruttka'), (target[45:52], 'tatrafüred')]:
        first = extend(first, codes, text)
    party = extend(first, target[23:27], 'personen gefolge')
    travel = extend(party, target[37:38], 'reis')
    for keys in (first, party, travel):
        indices = tuple(i for i, c in enumerate(shared) if c in keys[0])
        values = {tuple(d[shared[i]] for i in indices) for d in keys}
        yield indices, values


def comparison(known, joined, shared, wanted):
    # solve_free enumerates the repeated part of 1915 with no prescribed
    # values and checks that a prefix exists. Project all compatible prefixes
    # separately so millions of complete parses need not be materialized.
    tail_keys = solve_free(known, joined, 'reis', False)
    first = known.index('488')
    words = gloss_words(joined, 'reis')
    assert all(d['193'] == 'reis' and d['488'] in {'und', 'nd', 'd'} for d in tail_keys)
    assert words[7:9] == ['und', 'reis']
    assert len(set(known[:first])) == first and not set(known[:first]) & set(known[first:])

    def project(key, codes):
        return tuple(key[c] if key[c] in wanted else None for c in codes)

    left = [c for c in shared if c in known[:first]]
    right = [c for c in shared if c not in left]
    index = [(left+right).index(c) for c in shared]
    # The first 'reis' occurs only after 'und'. The start of 488 may fall
    # inside 'und'. The pieces before it must end at that cut.
    results = set()
    for piece in {d['488'] for d in tail_keys}:
        part = 'und'[:-len(piece)]
        prefix = words[:7] + ([part] if part else [])
        heads = {project(d, left) for d in align(known[:first], prefix, {}, False)}
        tails = {project(d, right) for d in tail_keys if d['488'] == piece}
        for a in heads:
            for b in tails:
                results.add(tuple((a + b)[i] for i in index))
    return results


def main():
    target, known = read('target'), read('comparison')
    shared = sorted(set(target).intersection(known))
    assert shared == '178 193 266 366 522 607 679 836'.split()
    trials = list(hypotheses(target, shared))
    wanted = {v for _, options in trials for option in options for v in option}
    counts = Counter(known)
    print('Reference order', *shared)
    for joined in (False, True):
        right = comparison(known, joined, shared, wanted)
        print('Joined time expression:', joined)
        for indices, options in trials:
            # Enumerate injections rather than counting a permutation once
            # for every possible filling-in of the unused slots.
            good, matched = set(), set()
            candidates = set(permutations(range(8), len(indices)))
            for d in right:
                for option in options:
                    slots = [[i for i, val in enumerate(d) if val == piece] for piece in option]
                    for p in product(*slots):
                        if p in candidates:
                            good.add(p)
                            if p == indices:
                                matched.add(option)
            print('Symbols, compatible assignments, total:', len(indices), len(good), len(candidates))
            print('Compatible orders:', [' '.join(shared[i] for i in p) for p in sorted(good)])
            assert indices in good
            if len(indices) == 8:
                def same_counts(p):
                    return all(counts[shared[i]] == counts[shared[j]] for i, j in enumerate(p))
                print('Keeping 1915 multiplicity:', sum(map(same_counts, good)), '/',
                      sum(map(same_counts, candidates)))
                assert len(matched) == 1
                fixed = dict(zip(shared, next(iter(matched))))
                print('Shared mapping:', fixed)
                for c in shared:
                    held = {x:y for x,y in fixed.items() if x != c}
                    values = {d[c] for d in align(known, gloss_words(joined, 'reis'), held, False)}
                    print('Withheld', c, sorted(values))
                    assert fixed[c] in values


if __name__ == '__main__':
    main()

