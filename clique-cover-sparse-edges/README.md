# A short proof of an extremal bound for clique covers and sparse edge sets

[PDF](./clique-cover-sparse-edges.pdf) · [LaTeX source](./clique-cover-sparse-edges.tex)

Anonymous working draft. The proof was developed with ChatGPT and awaits independent verification.

## Main result

For an $n$-vertex graph $G$ without isolated vertices, let $f(G)$ denote the minimum number of cliques covering all vertices, equivalently the chromatic number $\chi(\overline G)$ of the complement, and let $h(G)$ denote the maximum size of an edge set such that no two of its edges are contained in a common clique (a sparse edge set).

The draft gives a short, complete proof of the sharp bound
$$\max_G \frac{f(G)}{h(G)}=\Theta\left(\frac{n}{(\log n)^3}\right).$$

The upper bound also holds for disconnected graphs without isolated vertices, and the lower bound holds even for connected graphs. Furthermore, attaining this extremal order of magnitude necessarily implies
$$f(G)=\Theta(n/\log n),\qquad h(G)=\Theta((\log n)^2).$$

## Original problem and background

- [P. Erdős, On the covering of the vertices of a graph by cliques, J. Math. Res. Exposition 2 (1982), 93–96](https://www.renyi.hu/~p_erdos/1982-20.pdf), Theorem 1. Erdős announced the order of magnitude and omitted the upper-bound proof.
- [P. Erdős, On some problems in graph theory, combinatorial analysis and combinatorial number theory (1984), Section 9, equations (10)–(11)](https://old.renyi.hu/~p_erdos/1984-11.pdf#page=7), where he described the matching upper bound as open.
- [A. V. Kostochka, Maximum set of edges no two covered by a clique, Combinatorica 5 (1985), 229–235](https://doi.org/10.1007/BF02579366).
- [A. V. Kostochka, Upper bounds on the chromatic number of graphs (1988), Theorem 3.2](https://www.mathnet.ru/eng/mt539).
- [A. V. Kostochka and D. R. Woodall, Sparse sets in the complements of graphs with given girth, Discrete Mathematics 233 (2001), 163–174](https://kostochk.web.illinois.edu/docs/2004/dm01w.pdf).

The draft supplies a direct proof of the announced upper bound; it does not claim priority over any earlier proof.

## Keywords

Erdős conjecture 1984, Erdos conjecture, Erdős 1982 clique covering problem, Erdős problem on clique covers and independent edges, Choudum–Parthasarathy conjecture, Brigham–Dutton, Kostochka, Kostochka–Woodall, covering vertices by cliques, vertex clique cover number, chromatic number of the complement, sparse edge sets, edge clique independence number, clique-independent edges, pairwise clique-incompatible edges, maximum set of edges no two covered by a clique, ratio of clique cover number to sparse edge set size, $f(G)/h(G)$, $n/\log^3 n$, $n/(\log n)^3$, sharp asymptotic upper bound, order of magnitude, Ramsey numbers, Erdős–Szekeres Ramsey bound, independent sets, random graphs, extremal graph theory, probabilistic combinatorics.
