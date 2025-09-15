#!/usr/bin/env bash
set -euo pipefail
mkdir -p results

# Cyclic Z_n
sage -python -m checkers.zn --n 9  | tee results/zn_n09.txt
sage -python -m checkers.zn --n 10 | tee results/zn_n10.txt
sage -python -m checkers.zn --n 11 | tee results/zn_n11.txt
sage -python -m checkers.zn --n 14 | tee results/zn_n14.txt

# Dihedral D_n (n = group order)
sage -python -m checkers.dn --n 10 | tee results/dn_n10.txt
sage -python -m checkers.dn --n 14 | tee results/dn_n14.txt

# Elementary abelian Z3 × Z3
sage -python -m checkers.n9_z3z3    | tee results/z3z3_n09.txt
