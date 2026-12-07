"""strategies.py: Python reference for the two Mastermind guessing strategies (30 November 2026).

Codes are tuples of colour indices 0-5 (red orange yellow green blue purple), 4 pegs, 1,296 codes in lexicographic
order. Both strategies open with red red orange orange (Knuth's 1122).

consistent: each later guess is the lexicographically first code consistent with all feedback so far.
split:      the second guess is a consistent code chosen at random; from the third guess on, each guess is a consistent
            code with the most distinct feedback results over the consistent codes (the 'most parts' criterion), ties
            broken at random. (Scoring the second guess as well gives mean 4.469, worst 6, but after the opening up to
            256 codes remain and the Soar agents would need minutes for that one decision.)

usage: python3 strategies.py   (prints mean and worst number of guesses over all 1,296 secrets for both strategies)
"""
import collections, itertools, random

COLOURS = ['red', 'orange', 'yellow', 'green', 'blue', 'purple']
P, C = 4, 6
ALL = list(itertools.product(range(C), repeat=P))
FIRST = (0, 0, 1, 1)
SCORE_FROM = 2   # split: the guess with this 0-based index and later ones are chosen by part count


def score(code, guess):
    b = sum(x == y for x, y in zip(code, guess))
    cc, gc = collections.Counter(code), collections.Counter(guess)
    return b, sum(min(cc[k], gc[k]) for k in cc) - b


def consistent(hist):
    return [c for c in ALL if all(score(c, g) == fb for g, fb in hist)]


def parts(g, cands):
    return len({score(y, g) for y in cands})


def play_consistent(secret):
    hist, g, seq = [], FIRST, []
    while True:
        seq.append(g); fb = score(secret, g); hist.append((g, fb))
        if fb == (4, 0):
            return seq
        g = consistent(hist)[0]


def play_split(secret, rng):
    hist, g, seq = [], FIRST, []
    while True:
        seq.append(g); fb = score(secret, g); hist.append((g, fb))
        if fb == (4, 0):
            return seq
        cands = consistent(hist)
        if len(seq) < SCORE_FROM:
            g = rng.choice(cands); continue
        p = {x: parts(x, cands) for x in cands}
        m = max(p.values())
        g = rng.choice([x for x in cands if p[x] == m])


if __name__ == '__main__':
    a = [len(play_consistent(s)) for s in ALL]
    print('consistent: mean %.3f worst %d' % (sum(a) / len(a), max(a)))
    rng = random.Random(1)
    b = [len(play_split(s, rng)) for s in ALL]
    print('split (most parts): mean %.3f worst %d' % (sum(b) / len(b), max(b)))
