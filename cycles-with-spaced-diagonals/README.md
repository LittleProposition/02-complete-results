# Cycles with equally spaced diagonals

**Main theorem.** For each fixed odd integer `k >= 3`, there is a constant `C(k)` such that every `n`-vertex graph with at least `C(k) n^(1+1/(k+1))` edges contains `H_{k,t}` for an odd `t >= 3`, with `t = O((1+log n)^2)`. Here `H_{k,t}` is the cycle of length `2kt` together with the `t` diagonals joining vertices at positions `ik` and `ik+kt` for `0 <= i < t`.

This addresses the general question in the concluding remarks of Bradač–Methuku–Sudakov, [The extremal number of cycles with all diagonals](https://doi.org/10.1093/imrn/rnae074), *International Mathematics Research Notices* (2024). In particular, for `k=3` the sufficient edge threshold is `O(n^(5/4))`. The theorem concerns the existence of a suitable odd `t`; it does not prescribe a fixed `t`.

- [TeX source](main.tex)
- [PDF](main.pdf)

The proof recursively partitions an auxiliary graph on edges, records vertex-forbidden sets that would obstruct cycles, then rules out the resulting obstruction using even-walk trace estimates and an enlarged forbidden-set counting lemma.

**Keywords:** extremal graph theory; Turán numbers; chorded cycles; every k-th diagonal; equally spaced diagonals; Bradač–Methuku–Sudakov; Erdős's cycle problem; opposite-edge auxiliary graph; even cycles; vertex-forbidden sets; proper odd cycles; bipartite graphs; trace moments; heavy-light matrix decomposition; K_{s,s}-free graphs.
