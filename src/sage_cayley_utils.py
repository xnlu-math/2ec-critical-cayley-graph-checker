# src/sage_cayley_utils.py
# Run with Sage's Python

from sage.all import *
from typing import Iterable, Sequence, List, Tuple

def full_gen_from_half(n: int, half: Sequence[int]) -> List[int]:
    """
    Given a 'half' set for C_n (a subset of {1, ..., n-1} with no 0),
    return the inverse-closed completion:
        S = half \cup {(-i) mod n : i in half}, excluding 0.
    The result is a sorted list of indices in 1..n-1.

    Example:
        n = 13, half = (1, 3, 4)  ->  [1, 3, 4, 9, 10, 12]
    """
    S = set()
    for i in half:
        if i % n == 0:
            continue
        a = i % n
        b = (n-i) % n 
        if a != 0:
            S.add(a)
        if b != 0:
            S.add(b)
    return sorted(S)

def canonical_half_ok(n: int, half: Sequence[int]) -> bool:
    """
    Duplicate-avoidance filter.
    Returns True if the tuple passes the canonical filter; False otherwise.
    """
    if not half:
        return False
    sym_half = tuple((n - i) % n for i in half)  # 0 never appears because half excludes 0
    return max(half) <= min(sym_half)

def cayley_cyclic_by_indices(n: int, full_idx: Iterable[int]):
    """
    Build the (simple, undirected) Cayley graph of the cyclic permutation group C_n
    from the given full symmetric index set `full_idx` (values in 1..n-1).

    The return value is a Sage Graph (simple, undirected).
    """
    Grp = CyclicPermutationGroup(n)
    gen = [Grp[int(i)] for i in full_idx]
    Grf = Grp.cayley_graph(generators=gen, simple=True)
    return Grf.to_undirected()

def cayley_cyclic_from_half(n: int, half: Sequence[int]):
    """
    Convenience wrapper: complete `half` to an inverse-closed set and
    return the corresponding Cayley graph.
    """
    return cayley_cyclic_by_indices(n, full_gen_from_half(n, half))
