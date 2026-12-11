"""Exact K-map answers for checking the notes: prime implicants, essentials, minimum-cost SOP/POS.
Cost = gates + gate inputs, complemented inputs available (course convention)."""
import itertools


def primes(n, ones, dc=()):
    cur = {(m, 0) for m in set(ones) | set(dc)}
    out = set()
    while cur:
        nxt, used = set(), set()
        for a in cur:
            for b in cur:
                if a[1] == b[1]:
                    d = a[0] ^ b[0]
                    if d and d & (d - 1) == 0:
                        nxt.add((a[0] & ~d, a[1] | d))
                        used |= {a, b}
        out |= cur - used
        cur = nxt
    # drop implicants made only of don't-cares
    return {p for p in out if cells(n, p) & set(ones)}


def cells(n, imp):
    v, m = imp
    return {x for x in range(2 ** n) if (x & ~m) == v}


def nlits(n, imp):
    return n - bin(imp[1]).count("1")


def cost(n, sol):
    # one AND/OR per term with >1 literal, plus the output gate if >1 term
    terms = [nlits(n, q) for q in sol]
    gates = sum(1 for t in terms if t > 1)
    inputs = sum(t for t in terms if t > 1)
    if len(sol) > 1:
        gates += 1
        inputs += len(sol)
    return gates + inputs


def tex(n, imp, names=None, pos=False):
    names = names or [f"x_{i+1}" for i in range(n)]
    v, m = imp
    out = []
    for i in range(n):
        b = 1 << (n - 1 - i)
        if m & b:
            continue
        one = bool(v & b)
        bar = one if pos else not one
        out.append(f"\\bar {names[i]}" if bar and len(names[i]) == 1 else (f"\\bar{{{names[i]}}}" if bar else names[i]))
    return ("+".join(out) if pos else "".join(out)) or ("0" if pos else "1")


def analyse(n, ones, dc=()):
    ones = set(ones)
    P = sorted(primes(n, ones, dc))
    epi = [p for p in P if any(all(m not in cells(n, q) for q in P if q != p) for m in cells(n, p) & ones)]
    best, bc = [], None
    for k in range(1, len(P) + 1):
        for s in itertools.combinations(P, k):
            if set().union(*[cells(n, q) for q in s]) >= ones:
                c = cost(n, s)
                if bc is None or c < bc:
                    bc, best = c, [s]
                elif c == bc:
                    best.append(s)
    return P, epi, best, bc


def report(label, n, ones, dc=()):
    zeros = set(range(2 ** n)) - set(ones) - set(dc)
    P, E, S, c = analyse(n, ones, dc)
    print(f"== {label}")
    print("  SOP PIs:", ", ".join(tex(n, p) for p in P))
    print("  SOP EPIs:", ", ".join(tex(n, p) for p in E))
    for s in S:
        print("  min SOP:", " + ".join(tex(n, p) for p in s), " cost", c)
    P, E, S, c = analyse(n, zeros, dc)
    print("  POS PIs:", ", ".join("(" + tex(n, p, pos=True) + ")" for p in P))
    print("  POS EPIs:", ", ".join("(" + tex(n, p, pos=True) + ")" for p in E))
    for s in S:
        print("  min POS:", "".join("(" + tex(n, p, pos=True) + ")" for p in s), " cost", c)


if __name__ == "__main__":
    report("PS3 Q1", 3, [1, 2, 3, 5])
    report("PS3 Q2 = Fall25 Q1", 4, [0, 2, 8, 9, 10, 15], [1, 3, 6, 7])
    report("PS3 Q4 two or three 1s", 4, [m for m in range(16) if bin(m).count("1") in (2, 3)])
    report("lecture no EPI", 4, [0, 2, 4, 5, 10, 11, 13, 15])
    report("lecture dc", 4, [4, 6, 8, 10, 11, 12, 15], [3, 5, 7, 9])
    report("PS3 Q5 f", 4, [0, 2, 4, 6, 7, 9], [10, 11])
    report("PS3 Q5 g", 4, [2, 4, 9, 10, 15], [0, 13, 14])
    report("PS3 Q10", 4, [0, 1, 2, 3, 4, 6, 8, 9, 12])
    report("PS3 Q7", 4, [0, 3, 4, 7, 9, 10, 13, 14])
    report("PS5 Q1", 3, [0, 2, 3, 4, 5, 7])
