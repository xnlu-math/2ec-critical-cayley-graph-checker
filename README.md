# Code for searching 2‑e.c. / 2‑e.c. critical Cayley graphs of small orders (supporting material)

SageMath programs that verify the non‑existence / existence of **2‑e.c.** (2‑existentially closed) and **2‑e.c. critical Cayley graphs** for small orders.

**Groups and orders covered**
- Cyclic groups $\mathbb{Z}_n$, especially for $n \in \\{9,10,11,14\\}$.
- Dihedral groups $D_n$ where n is the group order, especially for $n=10, 14$. (Sage uses `DihedralGroup(n/2)` internally).
- The elementary abelian group $\mathbb{Z}_3 \times \mathbb{Z}_3$.

These scripts enumerate inverse‑closed generating sets (by canonical representatives where applicable), build simple undirected Cayley graphs, and test the 2‑e.c. property and criticality.

## Prerequisite

- **SageMath** (tested with Sage 10.7 on macOS arm64). 
- NumPy is required by `src/utils.py` and is bundled with Sage.

```bash
# Sanity check
sage -v
sage -python -c "import numpy, sage.all; print('OK')"
```

## Usage

Run the following commands from repo root.
```bash
# Cyclic groups Z_n
# non-existence for both 2-e.c. and 2-e.c. critical Cayley graphs
sage -python -m checkers.zn --n 9
# non-existence for both 2-e.c. and 2-e.c. critical Cayley graphs
sage -python -m checkers.zn --n 10
# non-existence for both 2-e.c. and 2-e.c. critical Cayley graphs
sage -python -m checkers.zn --n 11
# non-existence for 2-e.c. critical Cayley graphs (and all examples of 2-e.c. Cayley graphs on Z_14)
sage -python -m checkers.zn --n 14

# Dihedral groups D_n  (n is the group order; must be even)
# non-existence for both 2-e.c. and 2-e.c. critical Cayley graphs
sage -python -m checkers.dn --n 10
# non-existence for 2-e.c. critical Cayley graphs (and all examples of 2-e.c. Cayley graphs on D_14)
sage -python -m checkers.dn --n 14

# Elementary abelian group Z3 × Z3
# all examples for 2-e.c. Cayley graphs of order 9
sage -python -m checkers.n9_z3z3
```

Each run ends with:
```
Total 2-ec graphs: <number> 
Total 2-ec critical graphs: <number>
```
The totals refer to generating sets that produce 2-e.c. (critical) graphs (**not isomorphism classes**). 

Run ``run_all.sh``, that writes outputs under ``results/`` (via ``tee``).


## Contact
[Xiao-Nan Lu](https://xnlu-math.github.io/) 
