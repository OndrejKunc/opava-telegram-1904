"""Find possible code values from the German gloss without fixing any code."""
from bisect import bisect_right
from itertools import accumulate
from pathlib import Path
import sys


def align(codes, words, start, unique, first_only=False):
    """Match fixed word boundaries. A fragment may be a whole word."""
    mapping = start.copy()
    used = set(mapping.values())

    def search(i, wi, offset):
        if i == len(codes):
            if wi == len(words):
                yield mapping.copy()
            return
        if wi == len(words) or len(words)-wi > len(codes)-i:
            return
        code = codes[i]
        word = words[wi]
        assigned = code in mapping
        endings = [offset+len(mapping[code])] if assigned else range(offset+1,len(word)+1)
        for end in endings:
            if end > len(word):
                continue
            piece = word[offset:end]
            if assigned and piece != mapping[code]:
                continue
            if not assigned:
                if unique and piece in used:
                    continue
                mapping[code] = piece
                if unique:
                    used.add(piece)
            completed = end == len(word)
            for match in search(i+1,wi+int(completed),0 if completed else end):
                yield match
                if first_only:
                    return
            if not assigned:
                del mapping[code]
                if unique:
                    used.remove(piece)
    yield from search(0,0,0)


def gloss_words(joined, shared_entry):
    words = ['heute','abends','trifft','deutscher','kaiser','teschen','ein','und',
             shared_entry or 'reist']
    words += ['gleichentags'] if joined else ['gleichen','tags']
    words += ['zurück','verdächtige','personen','überwachen','und','von',
              shared_entry or 'reise','zurückhalten']
    return words


def solve_free(codes, joined, shared_entry, unique, merge_at=None, whole_cipher=False):
    words = gloss_words(joined, shared_entry)
    if merge_at is not None:
        words[merge_at:merge_at+2] = [''.join(words[merge_at:merge_at+2])]
    text = ''.join(words)
    ends = list(accumulate(map(len, words)))
    first,second = [i for i,code in enumerate(codes) if code == '488']
    prefix = codes[:first]
    middle = codes[first+1:second]
    last = codes[second:]

    def words_between(begin, end):
        cuts = [begin] + [e for e in ends if begin < e < end] + [end]
        return tuple(text[i:j] for i,j in zip(cuts,cuts[1:]) if i < j)

    fits = set()
    for b in range(ends[-len(last)-1],len(text)-len(last)+1):
        for suffix in align(last,words_between(b,len(text)),{},unique):
            value = suffix['488']
            a = text.find(value,0,b)
            while a >= 0:
                after = a+len(value)
                if (a >= len(prefix) and after <= ends[bisect_right(ends,a)]
                        and text.startswith(suffix[middle[0]],after)):
                    pre = words_between(0,a)
                    mid = words_between(after,b)
                    if len(pre) <= len(prefix) and len(mid) <= len(middle):
                        for m in align(middle,mid,suffix,unique):
                            if whole_cipher:
                                for full in align(prefix,pre,m,unique):
                                    fits.add(tuple(sorted(full.items())))
                            elif not unique or next(align(prefix,pre,m,unique,True),None):
                                fits.add(tuple(sorted(m.items())))
                a = text.find(value,a+1,b)
    return [dict(s) for s in fits]


if __name__ == '__main__':
    codes = Path(sys.argv[1]).read_text().split()
    for shared_entry in (None,'reis','reise','reisen','reist'):
        for joined in False,True:
            for unique in False,True:
                fits = solve_free(codes,joined,shared_entry,unique)
                print('shared',shared_entry,'joined',joined,'unique',unique,'central readings',len(fits))
                if fits:
                    for k in ('488','193','522','765','607','779'):
                        print(k,sorted({v[k] for v in fits}))

