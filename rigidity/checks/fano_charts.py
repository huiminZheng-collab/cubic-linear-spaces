"""Independent finite checks for Section 12. Python 3.9+ and no packages.

For each Grassmannian graph chart, linearize the ORIGINAL cubic restriction.
Compute the nullspace of its coefficient matrix over each prime field.
At a vertex, specialize the original restriction by those null vectors and
extract all quadratic equations, without hard-coding alternating relations.
Then compute graded quotient dimensions by sparse elimination through the
first vanishing degree. This does not verify the classification theorem.
"""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement as mons
from math import comb


def echelon(rows, p):
    piv = {}
    for row in rows:
        v = {key: c % p for key, c in row.items() if c % p}
        while v:
            h = max(v)
            if h not in piv:
                a = pow(v[h], -1, p)
                piv[h] = {j: c * a % p for j, c in v.items()}
                break
            a = v[h]
            for j, c in piv[h].items():
                w = (v.get(j, 0) - a * c) % p
                if w:
                    v[j] = w
                else:
                    v.pop(j, None)
    return piv


def graph(r, missing, unused=1):
    edges = list(combinations(range(r + 1), 2))
    terms = [(i, j, r + 1 + e) for e, (i, j) in enumerate(edges)]
    survivors = sorted(set(range(r + 1 + len(edges) + unused)) - set(missing))
    variables = [(x, s) for x in missing for s in survivors]
    pos = {v: j for j, v in enumerate(variables)}
    # Substitution of each missing variable by a graph of a linear map.
    # Keys of equations are cubic monomials in the surviving coordinates.
    def coefficients(d):
        out = defaultdict(lambda: defaultdict(int))
        for term in terms:
            hidden = [x for x in term if x in missing]
            if len(hidden) != d:
                continue
            other = [x for x in term if x not in missing]
            if d == 1:
                for u in survivors:
                    out[tuple(sorted(other + [u]))][pos[hidden[0], u]] += 1
            elif d == 2:
                for u in survivors:
                    for v in survivors:
                        key = tuple(sorted(other + [u, v]))
                        out[key][pos[hidden[0], u], pos[hidden[1], v]] += 1
        return list(out.values())
    assert all(set(t).intersection(missing) for t in terms)
    return len(variables), coefficients(1), coefficients(2)


def tangent(chart, p):
    size, equations, _ = chart
    piv = echelon(equations, p)
    free = sorted(set(range(size)) - set(piv))
    values = {x: {i: 1} for i, x in enumerate(free)}
    for x, row in sorted(piv.items()):
        a = defaultdict(int)
        for y, c in row.items():
            if y == x:
                continue
            for i, b in values[y].items():
                a[i] -= c * b
        values[x] = {i: b % p for i, b in a.items() if b % p}
    return len(free), values


def vertex_hilbert(r, chart, p):
    n, values = tangent(chart, p)
    assert n == comb(r, 2)
    rels = []
    for row in chart[2]:
        q = defaultdict(int)
        for (x, y), c in row.items():
            for i, a in values[x].items():
                for j, b in values[y].items():
                    q[tuple(sorted((i, j)))] += c * a * b
        if q:
            rels.append(q)
    dims = [1, n]
    for d in range(2, r // 2 + 2):
        rows = ({tuple(sorted(pair + extra)): c for pair, c in q.items()}
                for extra in mons(range(n), d - 2) for q in rels)
        dims.append(comb(n+d-1, d) - len(echelon(rows, p)))
    assert dims == [comb(r, 2*i) for i in range(len(dims))]
    return dims


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    for r in range(4, 8):
        # x_0 survives at the vertex. At the edge, x_0, x_1 survive
        # while y_01 (the first edge, number r+1) is eliminated.
        vertex = graph(r, set(range(1, r+1)))
        edge = graph(r, set(range(2, r+2)))
        for p in (2, 3, 5):
            assert tangent(edge, p)[0] == 0
            dims = vertex_hilbert(r, vertex, p)
            length = sum(dims)
            assert length == 2**(r-1)
            print('r', r, 'p', p, 'edge tangent 0', 'vertex Hilbert', dims,
                  'local length', length, 'total', comb(r+1, 2)+(r+1)*length)

