# checkers/dn.py
# Usage (n: order of the dihedral group):
#   sage -python -m checkers.dn --n 10
# 
# Search all 2-e.c. / 2-e.c. critical Cayley graphs on the dihedral group of order n.
# Here n is the group order (so n must be even); Sage's DihedralGroup(m) has order 2m,
# hence we set m = n // 2. 
# This script enumerates inverse-closed generating sets by splitting choices into:
#   - rotation pairs {r^i, r^{-i}} for i in 1..floor((m-1)/2),
#   - (optionally) the self-inverse rotation r^{m/2} when m is even,
#   - reflections {r^j s : j = 0..m-1}, each self-inverse.

from sage.all import *
import itertools

from src.utils import check_column_combinations, is_critical_2_ec


def powerset(iterable):
    """All subsets of an iterable (as tuples)."""
    items = list(iterable)
    for r in range(len(items) + 1):
        for comb in itertools.combinations(items, r):
            yield comb


def run_dihedral(n: int) -> int:
    """
    Enumerate inverse-closed generating sets for the dihedral group of order n
    (so n = 2m with m >= 3). For each set S, build the simple, undirected Cayley graph
    and test 2-e.c./ 2-e.c. criticality. 
    Returns the number of graphs that are 2-e.c.
    """
    if n % 2 != 0 or n < 6:
        raise ValueError("n must be even with n >= 6.")

    m = n // 2
    G = DihedralGroup(m)        # |G| = 2m = n
    r = G.gen(0)                # rotation of order m
    s = G.gen(1)                # reflection (order 2)

    print("Order:", n, "Group:", f"D{n}\n")

    # rotation-pair representatives: i = 1..floor((m-1)/2)
    rot_pair_exps = range(1, (m - 1) // 2 + 1)
    # self-inverse rotation r^(m/2) exists only when m is even
    has_mid = (m % 2 == 0)
    mid_exp = (m // 2) if has_mid else None

    # reflections are r^j s for j = 0..m-1 (each self-inverse)
    refl_exps = range(m)

    cnt_enum = 0          # enumerated generating sets (after building full S)
    num_two_ec = 0        # total number of 2-e.c. graphs
    num_critical = 0      # total number of critical 2-e.c. graphs

    for R in powerset(rot_pair_exps):                       # choose rotation pairs
        mid_choices = ([False, True] if has_mid else [False])
        for use_mid in mid_choices:                         # optionally include r^(m/2)
            for T in powerset(refl_exps):                   # choose reflections
                S = []

                # add rotation pairs {r^i, r^{-i}}
                for i in R:
                    S.append(r**i)
                    S.append(r**(-i))

                # add r^(m/2) if applicable and selected
                if use_mid:
                    S.append(r**mid_exp)

                # add reflections {r^j s}
                for j in T:
                    S.append((r**j) * s)

                if not S:
                    continue  # skip empty "generating set"
                cnt_enum += 1

                X = G.cayley_graph(generators=S, simple=True).to_undirected()
                result = is_critical_2_ec(X, check_column_combinations)

                if result == 1:
                    num_two_ec += 1
                    num_critical += 1
                    print("Found at No.", cnt_enum)
                    print("Generating set size:", len(S))
                    print("Rotation pairs R:", list(R), "| include r^(m/2):", use_mid)
                    print("Reflections indices:", list(T))
                    print("The graph is 2-ec critical.\n")
                elif result == 0:
                    num_two_ec += 1
                    print("Found at No.", cnt_enum)
                    print("Generating set size:", len(S))
                    print("Rotation pairs R:", list(R), "| include r^(m/2):", use_mid)
                    print("Reflections indices:", list(T))
                    print("The graph is 2-ec, but not 2-ec critical.\n")

    print("Total 2-ec graphs:", num_two_ec)
    print("Total 2-ec critical graphs:", num_critical)
    print()

    if num_critical == 0:
        print(f"Non-existence for 2-ec critical Cayley graphs on D_{n}!\n")
    if num_two_ec == 0:
        print(f"Non-existence for 2-ec Cayley graphs on D_{n}!\n")

    return num_two_ec


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="Search 2-e.c. / 2-e.c. critical Cayley graphs on the dihedral group of order n (D_n).")
    p.add_argument("--n", type=int, required=True, help="Order n for D_n (must be even).")
    args = p.parse_args()
    run_dihedral(args.n)
