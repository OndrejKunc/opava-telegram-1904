"""Test two alphabetic numbering schemes on the inferred anchors, Python 3.10+."""
from itertools import product
from math import gcd
from collections import defaultdict
from consistency import base_key


def coefficient_sets():
    # For L(x,y,z) mod 1000 to enumerate all addresses exactly once, all
    # nonconstant Fourier coefficients of its histogram must vanish.
    # Each is the product of three geometric sums. One factor vanishes
    # iff the relevant root has order >1 dividing 10. Only gcds matter.
    by_gcd = defaultdict(list)
    for a in range(1000):
        by_gcd[gcd(a, 1000)].append(a)
    for ds in product(by_gcd, repeat=3):
        if all(any((10*j*d) % 1000 == 0 and j*d % 1000 for d in ds)
               for j in by_gcd if j != 1000):
            yield tuple(by_gcd[d] for d in ds)


def alphabet():
    return {unit: tuple(map(int, code)) for code, unit in base_key().items()}


def possible_order(values, assignments):
    # A rotation of the alphabetical list must have contiguous equal
    # leading digits if only digit positions and their labels are permuted.
    def contiguous(vals):
        return sum(x != y for x,y in zip(vals, vals[1:] + vals[:1])) <= len(set(vals))
    return [i for i in range(3) if contiguous([assignments[v][i] for v in values])]


def main():
    key = alphabet()
    letters = sorted(k for k in key if len(k)==1)
    all_units = sorted(key)
    print("Lexicographic leading digit, letters / all:",
          possible_order(letters,key), possible_order(all_units,key))
    # Check all triples in each admissible gcd class.
    # A cyclically increasing sequence has one descent. An arbitrary
    # additive constant chooses its starting point. Descending order is
    # included by negating all three coefficients.
    sets = list(coefficient_sets())
    print('gcd classes:',len(sets))
    assert len(letters)==10 and len(all_units)==16
    groups = [letters, all_units]
    for values in groups:
        coords = [key[v] for v in values]
        deltas = [(i-x, j-y, k-z) for (x,y,z),(i,j,k) in zip(coords,coords[1:])]
        count, fits = 0, []
        for s in sets:
            # One independent direct permutation check per gcd class.
            a,b,c = (ls[0] for ls in s)
            assert len({(a*x+b*y+c*z)%1000 for x,y,z in product(range(10),repeat=3)}) == 1000
            for a,b,c in product(*s):
                count += 1
                dist = 0
                for x,y,z in deltas:
                    dist += (a*x+b*y+c*z)%1000
                    if dist>=1000:
                        break
                else:
                    fits.append((a,b,c))
        assert count==384000 and not fits
        print(values, count, 'coefficient triples;', len(fits), 'cyclic fits', fits[:12])


if __name__ == '__main__':
    main()
