# Complete results

The main results are complete. I plan to prepare the formal papers later. The drafts below are available for review.

These are preliminary manuscripts. Their claims await independent verification.

## [Induced subgraphs and prescribed girth](https://littleproposition.github.io/02-complete-results/induced-subgraphs-and-prescribed-girth/)

Girão et al. ask about preserving girth (Conjecture 23), bounding the chromatic number in terms of $\chi(F)$ alone (Question 24), and constructing a countable graph with a universal induced-subgraph property (Question 21).

For every graph $F$ containing an edge, the construction preserves clique number and gives arbitrarily large chromatic number. Every induced $F$-free subgraph has chromatic number at most $2\chi(F)^2$. When $F$ contains a cycle, the construction also preserves girth.

[Article](https://littleproposition.github.io/02-complete-results/induced-subgraphs-and-prescribed-girth/) · [PDF](https://littleproposition.github.io/02-complete-results/induced-subgraphs-and-prescribed-girth/induced-subgraphs-and-prescribed-girth.pdf) · [TeX](./induced-subgraphs-and-prescribed-girth/induced-subgraphs-and-prescribed-girth.tex) · [Notes](./induced-subgraphs-and-prescribed-girth/README.md)

**Problem and background**  
[Girão, Illingworth, Powierski, Savery, Scott, Tamitegama and Tan, Induced subgraphs of induced subgraphs of large chromatic number, Conjecture 23 and Questions 21 and 24 (2024)](https://doi.org/10.1007/s00493-023-00061-4)

## [Sauer’s vertex-partition conjecture](https://littleproposition.github.io/02-complete-results/sauer-tree-clique/)

A proposed proof of the tree–clique case of Sauer’s Conjecture 2 (1993) on hereditary graph classes that are not vertex Ramsey.

For each tree $T$ on at least three vertices and each $r\ge 3$, the class of graphs excluding induced $T$ and cliques of size $r$ fails to be vertex Ramsey.

[Article](https://littleproposition.github.io/02-complete-results/sauer-tree-clique/) · [PDF](https://littleproposition.github.io/02-complete-results/sauer-tree-clique/sauer-tree-clique.pdf) · [TeX](./sauer-tree-clique/sauer-tree-clique.tex) · [Verifier](./sauer-tree-clique/sauer_certificate.py) · [Notes](./sauer-tree-clique/README.md)

**Problem and background**  
[N. Sauer, Vertex partition problems, Conjecture 2, p. 369 (1993)](https://old.renyi.hu/bolyai_archivum/BJMT-1.PDF#page=370)

## [The bipartite multiplication table problem](https://littleproposition.github.io/02-complete-results/bipartite-multiplication-table/)

The draft addresses the eventual form of Conjecture 1.1 of Narayanan, Sahasrabudhe and Tomon on distinct induced edge counts.

For all sufficiently large $n$, the balanced complete bipartite graph $K_{n,n}$ minimises the number of distinct induced edge counts among bipartite graphs with $n^2$ edges.

[Article](https://littleproposition.github.io/02-complete-results/bipartite-multiplication-table/) · [PDF](https://littleproposition.github.io/02-complete-results/bipartite-multiplication-table/bipartite_multiplication_full_proof.pdf) · [Notes](./bipartite-multiplication-table/README.md)

**Problem and background**  
[Narayanan, Sahasrabudhe and Tomon, The multiplication table problem for bipartite graphs, Conjecture 1.1 (2017)](https://arxiv.org/abs/1410.4532)

## [Stars and independent sets in clique-free graphs](https://littleproposition.github.io/02-complete-results/stars-and-independent-sets/)

Erdős and Fajtlowicz (Problem 11, 1984) and Erdős and Pach (1985) asked whether a $K_4$-free graph in which every independent set has a common neighbour must have a vertex of linear degree.

For every fixed $r\ge 4$, the minimum maximum degree of an $n$-vertex $K_r$-free graph with this property is $\Theta_r(n(\log\log n)^2/\log n)$. The draft also determines the asymptotic threshold for the size of the independent sets one needs to consider.

[Article](https://littleproposition.github.io/02-complete-results/stars-and-independent-sets/) · [PDF](https://littleproposition.github.io/02-complete-results/stars-and-independent-sets/stars-and-independent-sets.pdf) · [TeX](./stars-and-independent-sets/stars-and-independent-sets.tex) · [Notes](./stars-and-independent-sets/README.md)

**Problem and background**  
[Erdős, Problem 11 (1984)](https://www.renyi.hu/~p_erdos/1984-11.pdf#page=9) · [Erdős and Pach, Remarks on stars and independent sets, pp. 307–308 (1985)](https://users.renyi.hu/~p_erdos/1985-29.pdf#page=1)

## [Even cycle lengths forced by an interval of odd lengths](https://littleproposition.github.io/02-complete-results/odd-even-cycle-lengths/)

The draft proposes a proof of the full Faudree–Flandrin–Jacobson–Lehel–Schelp conjecture for every fixed integer $t\ge 1$. Among $n$-vertex graphs containing every odd cycle length from $2t+1$ to $n$, the minimum number of distinct even cycle lengths is $\Theta_t(n^{1/(2t+1)})$.

More generally, let $r=2t+1$. If a graph contains an $r$-cycle and a cycle missing at most one vertex, then it has $O_r((k+1)^r)$ distinct cycle lengths in total, where $k$ counts distinct even cycle lengths.

[Article](https://littleproposition.github.io/02-complete-results/odd-even-cycle-lengths/) · [PDF](https://littleproposition.github.io/02-complete-results/odd-even-cycle-lengths/odd-even-cycle-lengths.pdf) · [TeX](./odd-even-cycle-lengths/odd-even-cycle-lengths.tex) · [Notes and keywords](./odd-even-cycle-lengths/README.md)

**Problem and background**  
[R. J. Faudree, E. Flandrin, M. S. Jacobson, J. Lehel and R. H. Schelp, Even Cycles in Graphs with Many Odd Cycles, Graphs and Combinatorics 16 (2000), 399–410](https://doi.org/10.1007/s003730070004)

## [Graphs with nearly twice as many edges as vertices and Turán number below n³ᐟ²](https://littleproposition.github.io/02-complete-results/turan-number-below-three-halves/)

A counterexample to the upper bound in Erdős’s 1988 conjecture on the number of edges in graphs with Turán number below n³ᐟ².

For every sufficiently large $k$, the construction gives a 2-degenerate bipartite graph $F$ on $k$ vertices with $2k-6\lceil\log_2 k\rceil-3$ edges and $\operatorname{ex}(n,F)=O_k(n^{3/2-\varepsilon_k})$ for some $\varepsilon_k>0$. This disproves the proposed upper bound $t(k)\le 2k-\Omega(k^{1/3})$.

[Article](https://littleproposition.github.io/02-complete-results/turan-number-below-three-halves/) · [PDF](https://littleproposition.github.io/02-complete-results/turan-number-below-three-halves/turan-number-below-three-halves.pdf) · [TeX](https://github.com/LittleProposition/02-complete-results/blob/main/turan-number-below-three-halves/turan-number-below-three-halves.tex) · [Notes and keywords](https://github.com/LittleProposition/02-complete-results/blob/main/turan-number-below-three-halves/README.md)

**Original conjecture**  
[Paul Erdős, Problems and Results in Combinatorial Analysis and Graph Theory (1988), p. 88, equations (10)–(11)](https://users.renyi.hu/~p_erdos/1988-27.pdf#page=8)

## [A short proof of an extremal bound for clique covers and sparse edge sets](./clique-cover-sparse-edges/README.md)

A short proof of Erdős's upper bound on the ratio of the vertex clique cover number $f(G)=\chi(\overline G)$ to the maximum size $h(G)$ of a sparse edge set (no two edges in a common clique).

For $n$-vertex graphs without isolated vertices, $\max_G f(G)/h(G)=\Theta(n/(\log n)^3)$. Any graph sequence attaining this order of magnitude has $f(G)=\Theta(n/\log n)$ and $h(G)=\Theta((\log n)^2)$.

[PDF](./clique-cover-sparse-edges/clique-cover-sparse-edges.pdf) · [TeX](./clique-cover-sparse-edges/clique-cover-sparse-edges.tex) · [Notes and keywords](./clique-cover-sparse-edges/README.md)

**Original problem**  
[P. Erdős, On the covering of the vertices of a graph by cliques (1982), Theorem 1](https://www.renyi.hu/~p_erdos/1982-20.pdf) · [Erdős (1984), Section 9, equation (11)](https://old.renyi.hu/~p_erdos/1984-11.pdf#page=7)


---

[Manuscripts in preparation](https://github.com/LittleProposition/01-manuscripts-in-preparation) · **Complete results** · [Partial results](https://github.com/LittleProposition/03-partial-results)
