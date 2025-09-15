# checkers/zn.py
# Usage (n: order of the cyclic group):
#   sage -python -m checkers.zn --n 9
# Optionally override k (half size of the generating set):
#   sage -python -m checkers.zn --n 13 --k 3
# 
# Search all 2-e.c. / 2-e.c. critical Cayley graphs on the cyclic group of order n.

from sage.all import *
import itertools
from typing import Optional

from src.sage_cayley_utils import (
    full_gen_from_half,
    canonical_half_ok,
    cayley_cyclic_by_indices,
)
from src.utils import check_column_combinations, is_critical_2_ec


def run_cyclic(n: int, k: Optional[int] = None) -> int:
    """
    Enumerate canonical half-sets of size k for Z_n, build Cayley graphs,
    and print whether any 2-e.c. / 2-e.c. critical graphs appear.
    Returns the number of 2-e.c. graphs (including critical).
    """
    if k is None:
        k = n // 4  # half size of the generating set

    print("Order:", n, "Group:", f"Z{n}\n")

    cnt_enum = 0      # enumerated half-sets (after canonical filter)
    num_two_ec = 0    # total number of 2-e.c. graphs
    num_critical = 0  # total number of critical 2-e.c. graphs

    for gen_idx in itertools.combinations(range(1, n), k):
        if not canonical_half_ok(n, gen_idx):
            continue
        cnt_enum += 1

        full_gen_idx = full_gen_from_half(n, gen_idx)
        Grf0 = cayley_cyclic_by_indices(n, full_gen_idx)

        result = is_critical_2_ec(Grf0, check_column_combinations)
        if result == 1:
            num_two_ec += 1
            num_critical += 1
            print("Found at No.", cnt_enum)
            print("Generating set:", full_gen_idx)
            print("The graph is 2-ec critical.\n")
        elif result == 0:
            num_two_ec += 1
            print("Found at No.", cnt_enum)
            print("Generating set:", full_gen_idx)
            print("The graph is 2-ec, but not 2-ec critical.\n")

    print("Total 2-ec graphs:", num_two_ec)
    print("Total 2-ec critical graphs:", num_critical)
    print()

    if num_critical == 0:
        print(f"Non-existence for 2-ec critical Cayley graphs on Z_{n}!\n")
    if num_two_ec == 0:
        print(f"Non-existence for 2-ec Cayley graphs on Z_{n}!\n")

    return num_two_ec


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser(description="Search 2-e.c. / 2-e.c. critical Cayley graphs on the cyclic group of order n (Z_n).")
    p.add_argument("--n", type=int, required=True, help="Order n for Z_n.")
    p.add_argument("--k", type=int, default=None, help="Half size of the generating set (default: n//4).")
    args = p.parse_args()

    run_cyclic(args.n, args.k)
