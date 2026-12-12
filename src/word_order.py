"""Identify the end of the verb before the second und without a route or 1904 key."""
from collections import Counter
from consistency import B, N, align


def repeats(codes):
    return [(x+1, y+1, code) for x,code in enumerate(codes)
            for y in range(x+1,len(codes)) if codes[y]==code]


def main():
    assert repeats(B) == [(12, 24, '488'), (13, 26, '193'),
                          (15, 22, '607'), (17, 27, '765')]
    # If und is encoded with an identical sequence both times, it is
    # a single group. There are no repeated adjacent pairs in 1915.
    pairs = Counter(zip(B,B[1:]))
    assert len(pairs)==27 and max(pairs.values())==1
    print('Repeated positions (one-based):',repeats(B))
    after = 'von reise zurückhalten'.split()
    before = 'heute abends trifft deutscher kaiser teschen ein'.split()
    for when in ['gleichen tags','gleichentags']:
        middle = ('reist '+when+' zurück verdächtige personen überwachen').split()
        size_fits = [(i,j,s) for i,j,s in repeats(B) if i-1>=len(before)
                     and j-i-1>=len(middle) and len(B)-j>=len(after)]
        print(when,'by length:',size_fits)
        valid = []
        for i,j,s in size_fits:
            # When counts coincide every word in this interval is whole.
            # A repeated token in the tail has to fit inside a tail word.
            # Do not require agreement between reist and Reise here.
            if j-i-1==len(middle):
                forced = dict(zip(B[i:j-1],middle,strict=True))
                if any(c in forced and not any(forced[c] in w for w in after)
                       for c in B[j:] if c!='193'):
                    assert forced['765']=='gleichentags' and '765' in B[j:]
                    print('discard',s,': 765 would be gleichentags and occur after und')
                    continue
            valid.append((i,j,s))
        assert valid==[(12,24,'488')]
        final = B[valid[0][1]-2]
        print('Last group before second und:',final)
        assert final=='779' and final not in N
        # Treat the remaining portion as an independent local window.
        # Neither the exact gloss of the first seven words nor an
        # assignment for 193 is used. The four forms below allow
        # different places for the first en.
        for form in ('reist','reise','reis','reisen'):
            wording = ' '.join([form]+middle[1:])
            opts = list(align(B[12:23], wording, {'607':'en'}, False))
            pieces = {d['779'] for d in opts}
            assert pieces=={'überwachen'}
            print('If 607=en:',when,form,len(opts),sorted(pieces))
    print('Number of occurrences of 016, 546, 475 in 1915:',[B.count(x) for x in N[-3:]])


if __name__ == '__main__':
    main()
