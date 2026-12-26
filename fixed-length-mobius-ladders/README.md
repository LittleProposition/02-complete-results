# The extremal number of long bipartite Möbius ladders

**Main theorem.** For every fixed odd integer `l >= 2^260` and all sufficiently large `n` (depending on `l`),

`ex(n, M_l) <= 20000 sqrt(l) n^(3/2)`.

Here `M_l` is the bipartite Möbius ladder formed by adding all opposite-vertex chords to a cycle of length `2l`. As `M_l` contains a 4-cycle, the standard C4-free lower bound gives the sharp order `ex(n, M_l) = Theta_l(n^(3/2))`. This addresses Problem 5.1 of Bradač–Methuku–Sudakov, [The extremal number of cycles with all diagonals](https://doi.org/10.1093/imrn/rnae074), *International Mathematics Research Notices* (2024).

- [TeX source](main.tex)
- [PDF](main.pdf)

The proof uses opposite-edge auxiliary graphs, vertex splitting with labels, elimination of high-codegree four-cycles, entropy increments for reversible random walks, and robust paths of consecutive prescribed lengths. The result concerns every sufficiently large fixed **odd** length; it does not assert an optimal cutoff.

**Keywords:** extremal graph theory; Turán number; Möbius ladder; cycle with all diagonals; chorded cycles; bipartite graphs; four-cycles; fixed cycle length; auxiliary graph; random walk; conditional entropy; prescribed length; Bradač–Methuku–Sudakov Problem 5.1; Erdős; C4-free graphs.
