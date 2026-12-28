"""Small formal checks for the abstract endpoints of the one-parameter bounds. No cubic is reconstructed."""
from itertools import combinations


def rank(vectors, prime):
    pivots = {}
    for vector in vectors:
        v = {a: c % prime for a, c in vector.items() if c % prime}
        while v:
            pivot = min(v)
            if pivot not in pivots:
                inv = pow(v[pivot], -1, prime)
                pivots[pivot] = {a: (c * inv) % prime for a, c in v.items()}
                break
            mul = v[pivot]
            for a, c in pivots[pivot].items():
                w = (v.get(a, 0) - mul*c) % prime
                if w:
                    v[a] = w
                elif a in v:
                    del v[a]
    return len(pivots)


def quad_reading(basis, forms):
    for u in basis:
        yield {o: sum(c*u.get(i, 0)*u.get(j, 0) for c, i, j in form)
               for o, form in enumerate(forms)}
    for u, v in combinations(basis, 2):
        yield {o: sum(c*(u.get(i, 0)*v.get(j, 0)+v.get(i, 0)*u.get(j, 0))
                      for c, i, j in form) for o, form in enumerate(forms)}


def verify(p, prime):
    A = [{i: 1} for i in range(p-1)]
    B = [{p+i: 1} for i in range(p-1)]
    a = p-2
    z = 2*p
    left = A+B+[{2*p-1: 1}]
    right = A+B+[{p-1: 1}]
    strips = [[(1, i, 2*p-1)] for i in range(p-1)] + [[(1, p-1, p+i)] for i in range(p-1)]
    forms = strips + [[(1, z, z), (-1, z, a)], [(1, z, a)]]
    first = A[:-1]+B+[{z: 1}]
    second = A[:-1]+B+[{z: 1, a: 1}]
    readings = [list(quad_reading(T, forms)) for T in [left, right, first, second]]
    assert [rank(v, prime) for v in readings] == [p-1, p-1, 1, 1]
    assert rank(sum(readings, []), prime) == 2*p
    assert rank(list(quad_reading(A+B, forms)), prime) == 0
    single = strips + [[(1, z, z)]]
    seq = [list(quad_reading(T, single)) for T in [left, right, A+B+[{z: 1}]]]
    assert [rank(v, prime) for v in seq] == [p-1, p-1, 1]
    assert rank(sum(seq, []), prime) == 2*p-1


if __name__ == "__main__":
    for p in [7, 8, 9, 10, 12]:
        for prime in [2, 3, 5]:
            verify(p, prime)
            print(f"side={p} characteristic={prime} two={2*p} single={2*p-1}")
