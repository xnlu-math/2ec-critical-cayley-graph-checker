# checkers/n9_z3z3.py
# Cayley graphs on the elementary abelian group Z3 x Z3 (as the vector space F_3^2).
# Uses Sage's VectorSpace over GF(3); no cyclic-group helpers are used.

from sage.all import *
import itertools

from src.utils import check_column_combinations, is_critical_2_ec

def vec_tuple(v):
    """Pretty printer: Sage vector -> Python tuple of ints."""
    return tuple(int(x) for x in v)

def inverse_pairs_F3_2(V):
    """
    Partition the 8 nonzero vectors of V = F_3^2 into 4 inverse pairs {v, -v}.
    Returns:
        pairs_vec : list of pairs of Sage vectors [(v1, -v1), ...]
        pairs_print : same pairs but as tuples for readable printing
    """
    zero = V.zero()
    seen = set()
    pairs_vec = []
    pairs_print = []
    for v in V:
        if v == zero:
            continue
        w = -v
        # canonicalize the pair for de-duplication using tuple ordering
        a, b = sorted((vec_tuple(v), vec_tuple(w)))
        if (a, b) in seen:
            continue
        seen.add((a, b))
        pairs_vec.append((V(a), V(b)))
        pairs_print.append((a, b))
    # Expect exactly 4 pairs
    return pairs_vec, pairs_print

def cayley_graph_F3_2(V, selected_pairs_vec):
    """
    Build the (simple, undirected) Cayley graph of the additive group (V, +),
    where S = union of the chosen inverse pairs.
    Vertices are labeled by Python tuples (a,b) with a,b in {0,1,2}.
    """
    verts = [vec_tuple(v) for v in V]  # 9 vertices
    S = []
    for (v, w) in selected_pairs_vec:
        S.append(v); S.append(w)

    G = Graph()  # Sage Graph
    G.add_vertices(verts)

    for x in V:
        xt = vec_tuple(x)
        for s in S:
            y = x + s
            yt = vec_tuple(y)
            if xt != yt:
                G.add_edge(xt, yt)

    return G

def main():
    print("Order:", 9, "Group:", "Z3 x Z3 (elementary abelian)")

    V = VectorSpace(GF(3), 2)              # the group (additively)
    pairs_vec, pairs_print = inverse_pairs_F3_2(V)  # 4 inverse pairs

    cnt_enum = 0    # combinations tested
    cnt_found = 0   # graphs that are 2-e.c. (including critical)

    # Default: degree 4, i.e., choose exactly 2 inverse pairs (|S| = 4 elements)
    for idxs in itertools.combinations(range(len(pairs_vec)), 2):
        cnt_enum += 1
        selected_pairs_vec = [pairs_vec[i] for i in idxs]
        G = cayley_graph_F3_2(V, selected_pairs_vec)

        result = is_critical_2_ec(G, check_column_combinations)
        if result == 1:
            cnt_found += 1
            print("Found at No.", cnt_enum)
            print("Generating pairs:", [pairs_print[i] for i in idxs])
            print("The graph is critical 2-ec.")
            print()
        elif result == 0:
            cnt_found += 1
            print("Found at No.", cnt_enum)
            print("Generating pairs:", [pairs_print[i] for i in idxs])
            print("The graph is 2-ec., but not critical 2-ec.")

    if cnt_found == 0:
        print(f"Non-existence for 2-ec. Cayley graphs on Z3 x Z3!\n")

if __name__ == "__main__":
    main()
