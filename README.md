# Complete results

The main results are complete. I plan to prepare the formal papers later. The drafts below are available for review.

These are preliminary manuscripts. Their claims await independent verification.

## [Induced subgraphs and prescribed girth](https://littleproposition.github.io/02-complete-results/induced-subgraphs-and-prescribed-girth/)

Girão et al. ask about preserving girth (Conjecture 23), bounding the chromatic number in terms of $\chi(F)$ alone (Question 24), and constructing a countable graph with a universal induced-subgraph property (Question 21).

For every graph $F$ containing an edge, the construction preserves clique number and gives arbitrarily large chromatic number. Every induced $F$-free subgraph has chromatic number at most $2\chi(F)^2$. When $F$ contains a cycle, the construction also preserves girth.

The countable result (Question 21) asserts that for every $q\ge2$, there exists a countable graph of clique number $q$ and infinite chromatic number in which every induced subgraph of infinite chromatic number contains every finite $q$-colourable graph as an induced subgraph. The construction uses a probabilistic hypergraph lemma.

[Article](https://littleproposition.github.io/02-complete-results/induced-subgraphs-and-prescribed-girth/) · [PDF](https://littleproposition.github.io/02-complete-results/induced-subgraphs-and-prescribed-girth/induced-subgraphs-and-prescribed-girth.pdf) · [TeX](./induced-subgraphs-and-prescribed-girth/induced-subgraphs-and-prescribed-girth.tex) · [Notes](./induced-subgraphs-and-prescribed-girth/README.md)

**Problem and background**  
[Girão, Illingworth, Powierski, Savery, Scott, Tamitegama and Tan, Induced subgraphs of induced subgraphs of large chromatic number, Conjecture 23 and Questions 21 and 24 (2024)](https://doi.org/10.1007/s00493-023-00061-4)

**Keywords and related searches**  
Induced subgraphs of induced subgraphs of large chromatic number; Girão–Illingworth–Powierski–Savery–Scott–Tamitegama–Tan (Girao et al.); Combinatorica 2024; Conjecture 23; Questions 21 and 24; induced vertex Ramsey theory; high chromatic number; countable graphs of infinite chromatic number; induced universal graphs; induced F-free subgraphs; prescribed girth; prescribed clique number; graphs of large girth and chromatic number; chi-boundedness; bound 2 chi(F)^2; finite q-colourable graphs; random hypergraphs.

## [Sauer’s vertex-partition conjecture](https://littleproposition.github.io/02-complete-results/sauer-tree-clique/)

A proposed proof of the tree–clique case of Sauer’s Conjecture 2 (1993) on hereditary graph classes that are not vertex Ramsey.

For each tree $T$ on at least three vertices and each $r\ge 3$, the class of graphs excluding induced $T$ and cliques of size $r$ fails to be vertex Ramsey.

Equivalently, for each such $T,r$ there is a graph $F\in\operatorname{Forb}_{\rm ind}(T,K_r)$ such that every $G$ in the same class admits a vertex two-colouring with no monochromatic induced copy of $F$. This addresses Sauer's partition conjecture, not the stronger chromatic-number bound of the Gyárfás–Sumner conjecture.

[Article](https://littleproposition.github.io/02-complete-results/sauer-tree-clique/) · [PDF](https://littleproposition.github.io/02-complete-results/sauer-tree-clique/sauer-tree-clique.pdf) · [TeX](./sauer-tree-clique/sauer-tree-clique.tex) · [Verifier](./sauer-tree-clique/sauer_certificate.py) · [Notes](./sauer-tree-clique/README.md)

**Problem and background**  
[N. Sauer, Vertex partition problems, Conjecture 2, p. 369 (1993)](https://old.renyi.hu/bolyai_archivum/BJMT-1.PDF#page=370)

**Keywords and related searches**  
Sauer's vertex-partition conjecture; N. Sauer, Vertex partition problems (1993), Conjecture 2; hereditary graph classes; forbidden induced tree and clique; vertex Ramsey classes; non-vertex-Ramsey classes; induced vertex Ramsey theory; vertex two-colouring; monochromatic induced subgraphs; induced T-free graphs; K_r-free graphs; Forb_ind(T,K_r); Gyárfás–Sumner conjecture (Gyarfas–Sumner); chi-bounded classes; tree–clique case; deterministic verification.

## [The bipartite multiplication table problem](https://littleproposition.github.io/02-complete-results/bipartite-multiplication-table/)

The draft addresses the eventual form of Conjecture 1.1 of Narayanan, Sahasrabudhe and Tomon on distinct induced edge counts.

For all sufficiently large $n$, the balanced complete bipartite graph $K_{n,n}$ minimises the number of distinct induced edge counts among bipartite graphs with $n^2$ edges.

Writing $M(G)=\{e(G[U]):U\subseteq V(G)\}$ and $T(n,n)=|\{ij:1\le i,j\le n\}|$, the exact claimed minimum is $|M(G)|\ge T(n,n)+1$ for $e(G)=n^2$, with equality attained by $K_{n,n}$. This is the eventual version of the original conjecture, not a statement for every finite $n$.

[Article](https://littleproposition.github.io/02-complete-results/bipartite-multiplication-table/) · [PDF](https://littleproposition.github.io/02-complete-results/bipartite-multiplication-table/bipartite_multiplication_full_proof.pdf) · [Notes](./bipartite-multiplication-table/README.md)

**Problem and background**  
[Narayanan, Sahasrabudhe and Tomon, The multiplication table problem for bipartite graphs, Conjecture 1.1 (2017)](https://arxiv.org/abs/1410.4532)

**Keywords and related searches**  
Multiplication table problem for bipartite graphs; Narayanan–Sahasrabudhe–Tomon conjecture; Conjecture 1.1 (Combinatorica 2017, arXiv:1410.4532); Erdős multiplication table problem (Erdos multiplication table); rectangular multiplication table; T(n,n)+1; induced edge counts; distinct induced subgraph sizes; induced edge spectrum M(G); balanced complete bipartite graph K_n,n; bipartite graphs with n^2 edges; exact extremal bound for sufficiently large n; Ford's divisor-distribution estimates; Green–Sawhney; subset sums; weighted subset sums; twin classes; parity of induced edge counts; additive combinatorics.

## [Stars and independent sets in clique-free graphs](https://littleproposition.github.io/02-complete-results/stars-and-independent-sets/)

Erdős and Fajtlowicz (Problem 11, 1984) and Erdős and Pach (1985) asked whether a $K_4$-free graph in which every independent set has a common neighbour must have a vertex of linear degree.

For every fixed $r\ge 4$, the minimum maximum degree of an $n$-vertex $K_r$-free graph with this property is $\Theta_r(n(\log\log n)^2/\log n)$. The draft also determines the asymptotic threshold for the size of the independent sets one needs to consider.

This is a negative answer to the Erdős–Fajtlowicz–Pach linear-maximum-degree question: the construction is $K_4$-free and every independent set is contained in an open neighbourhood. For the variant requiring common neighbours only for independent sets of size at most $k$, the draft gives $f_r(n,k)=\Theta_{r,\varepsilon}(n(\log\log n)^2/\log n)$ when $k\ge(1+\varepsilon)\log n/\log\log n$, and $f_r(n,k)=(1+o(1))n^{1-1/k}$ when $k/\sqrt{\log n}\to\infty$ and $k\le\log n/\log\log n$.

[Article](https://littleproposition.github.io/02-complete-results/stars-and-independent-sets/) · [PDF](https://littleproposition.github.io/02-complete-results/stars-and-independent-sets/stars-and-independent-sets.pdf) · [TeX](./stars-and-independent-sets/stars-and-independent-sets.tex) · [Notes](./stars-and-independent-sets/README.md)

**Problem and background**  
[Erdős, Problem 11 (1984)](https://www.renyi.hu/~p_erdos/1984-11.pdf#page=9) · [Erdős and Pach, Remarks on stars and independent sets, pp. 307–308 (1985)](https://users.renyi.hu/~p_erdos/1985-29.pdf#page=1)

**Keywords and related searches**  
Erdős–Fajtlowicz problem (Erdos-Fajtlowicz); Erdős–Pach problem; Problem 11 (1984); Remarks on stars and independent sets (1985); Pach, Graphs whose every independent set has a common neighbour (1981); property I; property I_k; every independent set has a common neighbour (common neighbor); independent sets contained in open neighbourhoods; K4-free graphs; K_r-free graphs; sublinear maximum degree; f_r(n,k); n (log log n)^2 / log n; critical independent-set size log n/log log n; restricted-size independent sets; n^(1−1/k); triangle-free Ramsey graphs; graph blow-ups.

## [Even cycle lengths forced by an interval of odd lengths](https://littleproposition.github.io/02-complete-results/odd-even-cycle-lengths/)

The draft proposes a proof of the full Faudree–Flandrin–Jacobson–Lehel–Schelp conjecture for every fixed integer $t\ge 1$. Among $n$-vertex graphs containing every odd cycle length from $2t+1$ to $n$, the minimum number of distinct even cycle lengths is $\Theta_t(n^{1/(2t+1)})$.

More generally, let $r=2t+1$. If a graph contains an $r$-cycle and a cycle missing at most one vertex, then it has $O_r((k+1)^r)$ distinct cycle lengths in total, where $k$ counts distinct even cycle lengths.

In particular, taking $t=1$, every $n$-vertex graph containing all possible odd cycle lengths must have $\Omega(n^{1/3})$ distinct even cycle lengths, matching the known construction; the original lower bound was $\Omega(n^{1/6})$.

[Article](https://littleproposition.github.io/02-complete-results/odd-even-cycle-lengths/) · [PDF](https://littleproposition.github.io/02-complete-results/odd-even-cycle-lengths/odd-even-cycle-lengths.pdf) · [TeX](./odd-even-cycle-lengths/odd-even-cycle-lengths.tex) · [Notes and keywords](./odd-even-cycle-lengths/README.md)

**Problem and background**  
[R. J. Faudree, E. Flandrin, M. S. Jacobson, J. Lehel and R. H. Schelp, Even Cycles in Graphs with Many Odd Cycles, Graphs and Combinatorics 16 (2000), 399–410](https://doi.org/10.1007/s003730070004)

**Keywords and related searches**  
Even Cycles in Graphs with Many Odd Cycles; Faudree–Flandrin–Jacobson–Lehel–Schelp conjecture (2000); odd cycles force even cycles; containing every odd cycle length; odd pancyclicity; cycle length spectrum; distinct even cycle lengths; interval of odd lengths 2t+1 to n; Omega(n^(1/3)); original Omega(n^(1/6)) bound; Theta_t(n^(1/(2t+1))); Hamiltonian graphs; nearly spanning cycles; interlacing chords; path lengths; Plünnecke–Ruzsa inequalities; cycle-length counting.

## [Graphs with nearly twice as many edges as vertices and Turán number below n³ᐟ²](https://littleproposition.github.io/02-complete-results/turan-number-below-three-halves/)

A counterexample to the upper bound in Erdős’s 1988 conjecture on the number of edges in graphs with Turán number below n³ᐟ².

For every sufficiently large $k$, the construction gives a 2-degenerate bipartite graph $F$ on $k$ vertices with $2k-6\lceil\log_2 k\rceil-3$ edges and $\operatorname{ex}(n,F)=O_k(n^{3/2-\varepsilon_k})$ for some $\varepsilon_k>0$. This disproves the proposed upper bound $t(k)\le 2k-\Omega(k^{1/3})$.

Here $t(k)$ is the maximum number of edges in a $k$-vertex graph $F$ with $\operatorname{ex}(n,F)=o(n^{3/2})$. The construction has $2k-O(\log k)$ edges, contradicting the conjectured deficit of order $k^{1/3}$.

[Article](https://littleproposition.github.io/02-complete-results/turan-number-below-three-halves/) · [PDF](https://littleproposition.github.io/02-complete-results/turan-number-below-three-halves/turan-number-below-three-halves.pdf) · [TeX](https://github.com/LittleProposition/02-complete-results/blob/main/turan-number-below-three-halves/turan-number-below-three-halves.tex) · [Notes and keywords](https://github.com/LittleProposition/02-complete-results/blob/main/turan-number-below-three-halves/README.md)

**Original conjecture**  
[Paul Erdős, Problems and Results in Combinatorial Analysis and Graph Theory (1988), p. 88, equations (10)–(11)](https://users.renyi.hu/~p_erdos/1988-27.pdf#page=8)

**Keywords and related searches**  
Erdős 1988 conjecture (Erdos); Problems and Results in Combinatorial Analysis and Graph Theory, p. 88, equations (10)–(11); Turán number below n^(3/2) (Turan number); bipartite extremal numbers; ex(n,F)=o(n^(3/2)); ex(n,F)=O(n^(3/2-epsilon)); t(k); 2k−Omega(k^(1/3)); 2k−O(log k); nearly twice as many edges as vertices; 2-degenerate bipartite graphs; C4-free graphs; counterexample to the conjectured upper bound.

## [A short proof of an extremal bound for clique covers and sparse edge sets](./clique-cover-sparse-edges/README.md)

A short proof of Erdős's upper bound on the ratio of the vertex clique cover number $f(G)=\chi(\overline G)$ to the maximum size $h(G)$ of a sparse edge set (no two edges in a common clique).

For $n$-vertex graphs without isolated vertices, $\max_G f(G)/h(G)=\Theta(n/(\log n)^3)$. Any graph sequence attaining this order of magnitude has $f(G)=\Theta(n/\log n)$ and $h(G)=\Theta((\log n)^2)$.

Erdős announced the order of magnitude in 1982 without a proof of the upper bound, and described the matching upper bound as open in 1984. The working draft provides a short direct proof and does not claim priority over an earlier proof.

[PDF](./clique-cover-sparse-edges/clique-cover-sparse-edges.pdf) · [TeX](./clique-cover-sparse-edges/clique-cover-sparse-edges.tex) · [Notes and keywords](./clique-cover-sparse-edges/README.md)

**Original problem**  
[P. Erdős, On the covering of the vertices of a graph by cliques (1982), Theorem 1](https://www.renyi.hu/~p_erdos/1982-20.pdf) · [Erdős (1984), Section 9, equation (11)](https://old.renyi.hu/~p_erdos/1984-11.pdf#page=7)

**Keywords and related searches**  
Erdős clique-cover problem (Erdos conjecture 1982/1984); On the covering of the vertices of a graph by cliques (1982), Theorem 1; 1984 Section 9, equation (11); Choudum–Parthasarathy conjecture; Kostochka (1985, 1988); Kostochka–Woodall (2001); vertex clique cover number; chromatic number of the complement; sparse edge sets; edge clique independence number; no two edges in a common clique; extremal ratio f(G)/h(G); n/(log n)^3; f(G)=Theta(n/log n); h(G)=Theta(log^2 n); graphs without isolated vertices; Erdős–Szekeres Ramsey bound; G(n,1/2).

## [The chromatic number of graphs without regular subgraphs](./chromatic-number-without-regular-subgraphs/)

The draft addresses the question of Janzer, Steiner and Sudakov on the maximum chromatic number of a graph with no nonempty regular subgraph of a prescribed degree.

For each fixed integer $k\ge3$, let $g_k(n)$ be the maximum ordinary chromatic number of an $n$-vertex graph containing no nonempty $k$-regular subgraph (not necessarily induced). The manuscript claims $g_k(n)=\Theta_k(\log\log n)$, matching the known upper bound and improving the earlier $\Omega(\log\log n/\log\log\log n)$ lower bound for $k\ge4$. The construction also covers $k=3$; it uses a layered graph, a Borsuk–Ulam argument and random blow-ups.

[PDF](./chromatic-number-without-regular-subgraphs/chromatic-number-without-regular-subgraphs.pdf) · [TeX](./chromatic-number-without-regular-subgraphs/chromatic-number-without-regular-subgraphs.tex) · [Notes](./chromatic-number-without-regular-subgraphs/README.md)

**Problem and background**  
[Janzer, Steiner and Sudakov, Chromatic number and regular subgraphs (BLMS 2026)](https://doi.org/10.1112/blms.70262) · [Janzer and Sudakov, Resolution of the Erdős–Sauer problem on regular subgraphs (2023)](https://doi.org/10.1017/fmp.2023.19)

**Keywords and related searches**  
Chromatic number and regular subgraphs; Janzer–Steiner–Sudakov (BLMS 2026); Erdős–Sauer problem (Erdos-Sauer); graphs without k-regular subgraphs; forbidden regular subgraphs; 3-regular subgraphs; ordinary chromatic number; g_k(n); Theta(log log n); log log n/log log log n; graph degeneracy; layered graphs; random blow-ups; Borsuk–Ulam theorem; Hall's theorem; extremal graph theory.

## [Fractional colouring of clique-free degenerate graphs](./clique-free-degenerate-graphs/)

A proposed resolution of Problem 6.4 of Bradač, Fox, Steiner, Sudakov and Zhang on the fractional chromatic number of clique-free degenerate graphs.

For fixed $r\ge4$, the manuscript gives $\chi_f(G)\le\chi_f^{\rm DP}(G)\le(4+o_r(1))d/\log^{(r-2)}d$ for every $K_r$-free $d$-degenerate graph $G$, where $\log^{(j)}$ is the $j$-fold iterated logarithm. Together with the known lower-bound construction, this would determine the extremal order $\Theta_r(d/\log^{(r-2)}d)$, in particular $\Theta(d/\log\log d)$ for $K_4$-free graphs. The draft also gives an exponential lower bound on the order of a graph in this class with ordinary chromatic number $d+1$.

[PDF](./clique-free-degenerate-graphs/clique-free-degenerate-graphs.pdf) · [TeX](./clique-free-degenerate-graphs/clique-free-degenerate-graphs.tex) · [Notes](./clique-free-degenerate-graphs/README.md)

**Problem and background**  
[Bradač, Fox, Steiner, Sudakov and Zhang, Coloring small locally sparse degenerate graphs and related problems, Problem 6.4 (2026)](https://arxiv.org/abs/2601.15245) · [Dhawan, Nguyen and Rathi, Fractional DP-colorings of d-degenerate locally sparse graphs (2026)](https://arxiv.org/abs/2609.10978)

**Keywords and related searches**  
Bradač–Fox–Steiner–Sudakov–Zhang (Bradac et al.); Coloring small locally sparse degenerate graphs and related problems; Problem 6.4; arXiv:2601.15245; fractional colouring (fractional coloring); fractional DP-colouring; clique-free degenerate graphs; K_4-free graphs; K_r-free graphs; d-degenerate graphs; fractional chromatic number; F_r(d); d/log log d; iterated logarithm d/log^(r−2) d; random independent sets; clique records; locally sparse graphs.

## [A geometric construction for the quasi-Ramsey problem of Erdős and Pach](./quasi-ramsey/)

The draft proposes a solution of the logarithmic-gap problem for the Erdős–Pach quasi-Ramsey numbers at the critical density 1/2, in both fixed- and variable-order formulations.

Let $R^*_{1/2}(k)$ be the least $N$ such that every red–blue colouring of $K_N$ contains exactly $k$ vertices inducing minimum degree at least $(k-1)/2$ in one colour. The variant $R_{1/2}(k)$ allows any order $\ell\ge k$, with threshold $(\ell-1)/2$. The manuscript gives a random colouring on $\Omega(k\log k)$ vertices avoiding both properties, which, together with the upper bound of Kang, Long, Patel and Regts, shows that both $R_{1/2}(k)$ and $R^*_{1/2}(k)$ have order $\Theta(k\log k)$. The construction uses geometrically decreasing edge-probability biases.

[PDF](./quasi-ramsey/quasi-ramsey.pdf) · [TeX](./quasi-ramsey/quasi-ramsey.tex) · [Notes](./quasi-ramsey/README.md)

**Problem and background**  
[Erdős and Pach, On a quasi-Ramsey problem (1983)](https://doi.org/10.1002/jgt.3190070117) · [Kang, Long, Patel and Regts, On a Ramsey-type problem of Erdős and Pach (2017)](https://arxiv.org/abs/1411.4459)

**Keywords and related searches**  
Erdős–Pach quasi-Ramsey problem (Erdos-Pach); On a quasi-Ramsey problem (1983); Kang–Long–Patel–Regts (BLMS 2017); arXiv:1411.4459; quasi-Ramsey numbers; fixed quasi-Ramsey number R*(k); variable quasi-Ramsey number R(k); minimum degree (k−1)/2; critical density 1/2; red–blue colouring; k log k; k log k/log log k; geometric construction; biased random graph; graph discrepancy; Hoeffding's inequality.


## [Six-cycles in subgraphs of eight-cycle-free bipartite graphs](./verstraete-c8-free-c6-free/)

A proposed counterexample to Verstraëte's conjecture on subgraphs of graphs avoiding even cycles, in the parameter case $(\ell,k)=(3,4)$: whether every $C_8$-free bipartite graph contains a $C_6$-free subgraph retaining a positive absolute fraction of its edges.

For sufficiently large primes $p$, the draft constructs $p^4$-regular bipartite graphs $G_p$ containing neither $C_4$ nor $C_8$, with $\operatorname{ex}(G_p,C_6)=o(e(G_p))$ as $p\to\infty$. Here $\operatorname{ex}(G_p,C_6)$ is the largest edge count among $C_6$-free subgraphs of $G_p$. The proposed construction uses finite nilpotent groups, coset graphs, a truncated associative algebra encoding polynomial six-step relations, and Leibman's polynomial multiple recurrence theorem. The algebraic verification is included; the proof awaits independent review.

[PDF](./verstraete-c8-free-c6-free/main.pdf) · [TeX](./verstraete-c8-free-c6-free/main.tex) · [Notes](./verstraete-c8-free-c6-free/README.md)

**Problem and background**  
[Kühn and Osthus, Four-cycles in graphs without a given even cycle (2005)](https://doi.org/10.1002/jgt.20048) · [Verstraëte, Extremal problems for cycles in graphs, Conjecture VIII (2016)](https://mathweb.ucsd.edu/~jverstra/PAPERS/cycles-survey-final-revision.pdf) · [Conlon–Mulrenin–Pohoata, Two counterexamples to a conjecture about even cycles (2026)](https://arxiv.org/abs/2603.24515)

**Keywords and related searches**  
Verstraëte conjecture (Verstraete conjecture); extremal problems for cycles in graphs; Conjecture VIII (2016), c(4,3); Kühn–Osthus (2005); Conlon–Mulrenin–Pohoata (arXiv:2603.24515); $(\ell,k)=(3,4)$; C8-free bipartite graphs; C6-free subgraphs; C4-free graphs; robust six-cycles; positive edge fraction; relative Turán number ex(G,C6); high-girth subgraphs; finite nilpotent groups; coset graphs; Leibman's polynomial multiple recurrence; truncated associative algebra; 无八圈图、无六圈子图.


## [The multicolour Turán conjecture for colour-critical graphs](./multicolour-turan-colour-critical-graphs/)

A proposed full solution of Keevash–Saks–Sudakov–Verstraëte's 2004 multicolour Turán conjecture (Conjecture 1.3).

For a fixed $r$-colour-critical graph $H$ with $h=e(H)$ and $k\ge h$, let $\operatorname{ex}_k(n,H)$ denote the largest sum of edges in $k$ simple graphs on a common $n$-vertex set with no rainbow copy of $H$. The candidate theorem gives, for sufficiently large $n$, $\operatorname{ex}_k(n,H)=\max\{(h-1)\binom n2,\,kt_{r-1}(n)\}$, together with the extremal configurations of $h-1$ complete graphs and empty remaining colours or $k$ identical balanced Turán graphs. The argument addresses the previously open $r\ge5$ cases by random permutation, capacity-prefix inequalities and minimum-deficit positive-density patterns. The proof awaits independent verification.

[PDF](./multicolour-turan-colour-critical-graphs/main.pdf) · [TeX](./multicolour-turan-colour-critical-graphs/main.tex) · [Notes](./multicolour-turan-colour-critical-graphs/README.md)

**Problem and background**  
[Keevash–Saks–Sudakov–Verstraëte, Multicolour Turán problems (2004), Conjecture 1.3](https://doi.org/10.1016/j.aam.2003.08.005) · [Chakraborti–Kim–Lee–Liu–Seo](https://arxiv.org/abs/2204.02575) · [Li–Ma–Zheng (2025)](https://arxiv.org/abs/2407.14905)

**Keywords and related searches**  
Keevash–Saks–Sudakov–Verstraëte (Verstraete); Multicolour Turán problems (multicolor Turan); Conjecture 1.3; colour-critical graphs (color-critical); rainbow subgraphs; graph systems; simply coloured multigraphs; ex_k(n,H); r-colour-critical H; r≥5; k≥h; Turán extremal configurations; (h−1) binom(n,2); k t_{r−1}(n); graph packing; Li–Ma–Zheng; 多色极值图论.

## [Regular Hamiltonian graphs with a bounded number of Hamilton cycles](./regular-hamiltonian-graphs-few-hamilton-cycles/)

A negative answer to Problem 3 of Haxell, Seamone and Verstraëte (2006/2007) on exponential Hamilton-cycle counts in high-degree regular Hamiltonian graphs.

For every fixed integer $d\ge3$, the construction gives arbitrarily large simple $d$-regular Hamiltonian graphs with exactly $((d-1)!)^d$ Hamilton cycles. In particular, the minimum number of Hamilton cycles among $n$-vertex $d$-regular Hamiltonian graphs is $\Theta_d(1)$ for all sufficiently large admissible $n$. The construction uses a banded bipartite graph with a unique prescribed Hamilton path, forced traversal of complete-graph blocks, and degree completion. No high-connectivity claim is made; the manuscript is preliminary and priority has not been established.

[PDF](./regular-hamiltonian-graphs-few-hamilton-cycles/main.pdf) · [TeX](./regular-hamiltonian-graphs-few-hamilton-cycles/main.tex) · [Notes](./regular-hamiltonian-graphs-few-hamilton-cycles/README.md)

**Problem and background**  
[Haxell–Seamone–Verstraëte, Independent dominating sets and Hamiltonian cycles (2007), Problem 3](https://mathweb.ucsd.edu/~jverstra/PAPERS/independent-final.pdf#page=11) · [Jooken (2024)](https://arxiv.org/abs/2310.17469) · [Goedgebeur et al.](https://arxiv.org/abs/2211.08105)

**Keywords and related searches**  
Haxell–Seamone–Verstraëte (Verstraete); Independent dominating sets and Hamiltonian cycles; Problem 3; Hamiltonian regular graphs; d-regular graphs; Hamilton cycle counting; minimum number of Hamilton cycles; exponential lower bound counterexample; constant number of Hamilton circuits; h(n,d)=Theta_d(1); unique Hamilton path; two-edge cuts; degree completion; Jooken (2024); 正则 Hamilton 图、Hamilton 圈计数.

## [Counting rainbow walks in properly edge-coloured graphs](./rainbow-walk-counting/)

A short proof of the rainbow-walk counting conjecture of Keevash, Mubayi, Sudakov and Verstraëte (2006/2007).

For a properly edge-coloured graph $G$ on $n$ vertices of average degree $d\ge k$, the number of ordered rainbow walks of length $k$ is at least $n(d)_k=nd(d-1)\cdots(d-k+1)$. The proof uses partial injections on oriented edges with fixed local colour-rank jumps, and obtains the sharper linear-interpolation bound and equality characterization. An application gives the sharp edge bound $e(G)\le(n/2)\log_2 n$ when every cycle uses at most half as many colours as edges (or every even cycle in a bipartite graph), with cube equality. This is not a result for graphs merely avoiding rainbow cycles. Preliminary manuscript; priority not established.

[PDF](./rainbow-walk-counting/main.pdf) · [TeX](./rainbow-walk-counting/main.tex) · [Notes](./rainbow-walk-counting/README.md)

**Problem and background**  
[Keevash–Mubayi–Sudakov–Verstraëte, Rainbow Turán Problems (2007), Section 4(3)](https://mathweb.ucsd.edu/~jverstra/PAPERS/rainbowturan.pdf)

**Keywords and related searches**  
Keevash–Mubayi–Sudakov–Verstraëte (Verstraete); Rainbow Turán Problems (Rainbow Turan); rainbow walk conjecture; proper edge-colouring (edge-coloring); average degree d; ordered rainbow walks; falling factorial n(d)_k; Blakley–Roy inequality; monotone trails; increasing walks; local rank jumps; partial injections; linear interpolation; half-colour cycle condition; hypercube equality; 彩虹游走计数.



## [Regular subgraphs at the k-core threshold](./regular-subgraphs-k-core-threshold/)

A proposed counterexample to Bollobás–Kim–Verstraëte's strict threshold-separation conjecture (2005/2006, Conjecture 1.3).

Let $c_k$ be the threshold for the emergence of a nonempty $k$-core in $G(n,c/n)$. The draft proposes that for every sufficiently large fixed integer $k$ and every fixed $\varepsilon>0$, $G(n,(c_k+\varepsilon)/n)$ contains a nonempty $k$-regular subgraph with high probability. This would establish equality of the two thresholds for sufficiently large fixed $k$ and refute strict separation; it does not settle small $k$. The proof combines critical branching-process estimates, a deletion-selection lemma and Tutte's $f$-factor theorem. Preliminary candidate proof awaiting independent verification.

[PDF](./regular-subgraphs-k-core-threshold/main.pdf) · [TeX](./regular-subgraphs-k-core-threshold/main.tex) · [Notes](./regular-subgraphs-k-core-threshold/README.md)

**Problem and background**  
[Bollobás–Kim–Verstraëte, Regular subgraphs of random graphs (2006), Conjecture 1.3](https://mathweb.ucsd.edu/~jverstra/revised-regular.pdf) · [Pretti–Weigt (2006)](https://arxiv.org/abs/cond-mat/0603819) · [Mitsche–Molloy–Prałat (2020)](https://arxiv.org/abs/1804.04173)

**Keywords and related searches**  
Bollobás–Kim–Verstraëte conjecture (Bollobas–Kim–Verstraete); Regular subgraphs of random graphs; Conjecture 1.3; k-core threshold; k-regular subgraphs; threshold separation; threshold equality; Erdős–Rényi random graph; G(n,c/n); c_k; sufficiently large fixed k; configuration model; critical branching process; Tutte f-factor; Mitsche–Molloy–Prałat; Pretti–Weigt; 随机图正则子图、k-core 阈值.


## [A finite-template theorem for the minimum triangle density](./finite-template-minimum-triangle-density/)

Let $f_a(n)$ be the minimum number of triangles in an $n$-vertex graph with independence number at most $a$, and let $c_a=\lim_{n\to\infty}f_a(n)/\binom{n}{3}$. The draft proposes that for every fixed positive integer $a$, there is a computable integer $M(a)$ such that $c_a$ is attained by a weighted clique blow-up of a graph $H$ with $\alpha(H)\le a$ and at most $M(a)$ vertices. Thus $c_a$ is given by a finite polynomial optimization depending only on $a$, not on $n$, and is an exactly computable real algebraic number. No polynomial-time assertion is made.

Preliminary candidate proof awaiting independent verification.

[PDF](./finite-template-minimum-triangle-density/main.pdf) · [TeX](./finite-template-minimum-triangle-density/main.tex) · [Notes](./finite-template-minimum-triangle-density/README.md)

**Problem and background**  
[Erdős (1962), original problem](https://www.renyi.hu/~p_erdos/1962-14.pdf) · [Pikhurko–Vaughan, Minimum number of k-cliques in graphs with bounded independence number](https://arxiv.org/abs/1203.4393)

**Keywords and related searches**  
Erdős (Erdos) 1962; minimum triangle density; minimum number of triangles; graphs with bounded independence number; (3,a+1)-Ramsey multiplicity; f(n,3,a+1); c_a; asymptotic extremal graph theory; finite-template theorem; weighted graphs; clique blow-ups; finite-dimensional polynomial optimization; effective computability; real algebraic numbers; Pikhurko–Vaughan; 最小三角形密度、有限模板、独立数.


## [Near-optimal growth of unavoidable even cycle-length sequences](./unavoidable-even-cycle-lengths/)

Liu–Montgomery, A solution to Erdős and Hajnal’s odd cycle problem (JAMS), Corollary 1.3 and the growth-rate question following it. For an increasing sequence of even integers $(s_i)$, the manuscript proves that an eventual inequality $\log s_{i+1}\le c s_i/((\log s_i)^3(\log\log s_i)^3)$, for an absolute $c>0$, suffices for unavoidability at sufficiently high constant average degree. In particular, the condition $s_{i+1}\le\exp(s_i^\alpha)$ suffices for every fixed $\alpha<1$. The pure exponential boundary is not claimed.

Preliminary manuscript; internally reviewed, not externally peer reviewed.

[PDF](./unavoidable-even-cycle-lengths/main.pdf) · [TeX](./unavoidable-even-cycle-lengths/main.tex) · [Notes](./unavoidable-even-cycle-lengths/README.md)

**Problem and background**  
[Liu–Montgomery, A solution to Erdős and Hajnal's odd cycle problem, Corollary 1.3 and §2.4.4](https://rhmontgomery.warwick.ac.uk/papers/22oddcycleproblem.pdf) · [Sudakov–Verstraëte, Cycle lengths in sparse graphs](https://arxiv.org/abs/0707.2117)

**Keywords and related searches**  
Liu–Montgomery (Hong Liu, Richard Montgomery); Erdős–Hajnal odd cycle problem; Corollary 1.3; JAMS; unavoidable even cycle lengths; cycle length sequences; average degree threshold; near-optimal growth rate; exponent 1−o(1); exp(s_i^α); log s_{i+1}; consecutive even cycles; sublinear expanders; path adjusters; high-girth obstruction; 圈长击中、不可避免序列.

## [Linearly many cycle lengths in expanding graphs](./cycle-lengths-in-expanders/)

Friedman and Krivelevich (Combinatorica, 2021) conjectured a linear dependence of the number of different cycle lengths on the vertex-expansion parameter. For $0<\alpha\le1$, the manuscript proves $|L(G)|\ge\alpha n/13440$ for every $n$-vertex $\alpha$-expander with $n\ge\max\{N,\alpha^{-13}\}$, where $N$ is absolute. The order $\Theta(\alpha n)$ is sharp, as witnessed by complete bipartite graphs.

Preliminary manuscript; internally reviewed, not externally peer reviewed.

[PDF](./cycle-lengths-in-expanders/main.pdf) · [TeX](./cycle-lengths-in-expanders/main.tex) · [Notes](./cycle-lengths-in-expanders/README.md)

**Problem and background**  
[Friedman–Krivelevich, Cycle lengths in expanding graphs, Theorem 2 and §5 (Combinatorica 2021)](https://doi.org/10.1007/s00493-020-4434-0) · [arXiv](https://arxiv.org/abs/1912.11011)

**Keywords and related searches**  
Friedman–Krivelevich conjecture; Limor Friedman; Michael Krivelevich; Cycle lengths in expanding graphs; Combinatorica 2021; distinct cycle lengths; cycle spectrum; alpha-expander; vertex expansion; linear dependence; Ω(αn); pruning; interlaced paths; path-expander matching; cyclic-group stabilizer; 扩张图圈长谱.

## [A tight edge Erdős–Pósa function for long cycles](./long-cycles-edge-erdos-posa/)

The edge Erdős–Pósa problem for long cycles asks for the smallest simultaneous bound on $\tau_\ell(G)$, the minimum number of edges meeting every simple cycle of length at least $\ell$, in terms of the maximum edge-disjoint packing number $\nu_\ell(G)$. The manuscript proves $\sup_{\nu_\ell(G)\le k}\tau_\ell(G)=\Theta(k\ell+k\log(2k))$ for $k\ge1,\ell\ge3$, with absolute constants. It also proves the stronger mixed-colour cycle packing–covering theorem $\tau_{\rm mix}=O(\nu_{\rm mix}\log(2\nu_{\rm mix}))$.

Preliminary manuscript; internally reviewed, not externally peer reviewed.

[PDF](./long-cycles-edge-erdos-posa/main.pdf) · [TeX](./long-cycles-edge-erdos-posa/main.tex) · [Notes](./long-cycles-edge-erdos-posa/README.md)

**Problem and background**  
[Bruhn–Heinlein–Joos, Long cycles have the edge-Erdős–Pósa property (Combinatorica 2019)](https://arxiv.org/abs/1607.01903) · [Cames van Batenburg–Joret–Ulmer, Erdős–Pósa from Ball Packing (SIDMA 2020)](https://doi.org/10.1137/19M1309225) · [Mousset et al., A tight Erdős–Pósa function for long cycles (JCTB 2017)](https://doi.org/10.1016/j.jctb.2017.01.004)

**Keywords and related searches**  
Erdős–Pósa (Erdos Posa); long cycles; edge-Erdős–Pósa property; Bruhn–Heinlein–Joos; packing–covering duality; edge-disjoint long cycles; minimum edge transversal; Θ(kℓ+k log k); mixed-colour cycles; non-monochromatic cycles; Gomory–Hu tree; splitting-off; hypergraph splitting; circle rank; SIDMA; Combinatorica 2019; 长圈边打包、边击中.


## [Cycles with equally spaced diagonals](./cycles-with-spaced-diagonals/)

For every fixed odd integer $k\ge3$, the manuscript proves that $C(k)n^{1+1/(k+1)}$ edges force a cycle of length $2kt$ with all $t$ equally spaced opposite chords, for some odd $t\ge3$ with $t=O((1+\log n)^2)$. This gives the $O(n^{5/4})$ threshold for $k=3$ and answers the general question of Bradač–Methuku–Sudakov (IMRN 2024, §5).

Preliminary manuscript; internally reviewed, not externally peer reviewed.

[PDF](./cycles-with-spaced-diagonals/main.pdf) · [TeX](./cycles-with-spaced-diagonals/main.tex) · [Notes](./cycles-with-spaced-diagonals/README.md)

**Problem and background**  
[Bradač–Methuku–Sudakov, The extremal number of cycles with all diagonals (IMRN 2024), §5](https://doi.org/10.1093/imrn/rnae074)

**Keywords and related searches**  
Bradač–Methuku–Sudakov (Bradac); IMRN 2024; extremal graph theory; Turán number; chorded cycles; every k-th diagonal; equally spaced diagonals; Erdős cycle problem; opposite-edge auxiliary graph; proper odd cycles; vertex-forbidden sets; recursive decomposition; even-walk trace estimates; heavy-light matrix; $n^{1+1/(k+1)}$; 等间隔对角弦圈.


## [The extremal number of long bipartite Möbius ladders](./fixed-length-mobius-ladders/)

For every fixed odd integer $\ell\ge2^{260}$, the manuscript proves $\mathrm{ex}(n,M_\ell)\le20000\sqrt\ell\,n^{3/2}$ for all sufficiently large $n$, where $M_\ell$ is the $2\ell$-cycle with all opposite-vertex chords. The matching $C_4$-free lower bound gives $\Theta_\ell(n^{3/2})$. This answers Problem 5.1 of Bradač–Methuku–Sudakov for sufficiently large fixed odd lengths.

Preliminary manuscript; internally reviewed, not externally peer reviewed.

[PDF](./fixed-length-mobius-ladders/main.pdf) · [TeX](./fixed-length-mobius-ladders/main.tex) · [Notes](./fixed-length-mobius-ladders/README.md)

**Problem and background**  
[Bradač–Methuku–Sudakov, The extremal number of cycles with all diagonals (IMRN 2024), Problem 5.1](https://doi.org/10.1093/imrn/rnae074)

**Keywords and related searches**  
Bradač–Methuku–Sudakov (Bradac); Problem 5.1; IMRN 2024; Möbius ladder (Mobius ladder); bipartite Möbius ladder; cycle with all diagonals; chorded cycles; fixed cycle length; Turán number (Turan number); $n^{3/2}$; opposite-edge auxiliary graph; four-cycles; vertex splitting; conditional entropy; random walks; prescribed lengths; 固定长度全对角弦圈.


## [The extremal degree threshold for cyclic clique minors](./cyclic-clique-minor-threshold/)

A cyclic $K_k$-minor is obtained from a Hamiltonian subgraph by contracting cycle edges, or equivalently by partitioning a cycle into $k$ consecutive nonempty paths that are pairwise joined by edges. The manuscript proves the sharp order $f(k)=\Theta(k\sqrt{\log k})$ for the minimum-degree forcing threshold, with the upper bound valid also under average degree. This answers the question of Dvořák–Martins–Thomassé–Trotignon in Lollipops, dense cycles and chords.

Preliminary manuscript; internally reviewed, not externally peer reviewed.

[PDF](./cyclic-clique-minor-threshold/main.pdf) · [TeX](./cyclic-clique-minor-threshold/main.tex) · [Notes](./cyclic-clique-minor-threshold/README.md)

**Problem and background**  
[Dvořák–Martins–Thomassé–Trotignon, Lollipops, dense cycles and chords](https://arxiv.org/abs/2502.04726)

**Keywords and related searches**  
Dvořák–Martins–Thomassé–Trotignon (Dvorak, Thomasse); Lollipops, dense cycles and chords; cyclic clique minor; cyclic K_k-minor; clique minor threshold; average degree; minimum degree; Hamiltonian subgraph; Kostochka–Thomason bound; $k\sqrt{\log k}$; random groups; sublinear expansion; Haxell hypergraph matching theorem; protected shortest paths; path linkage; 圈团子式.


## [Linear rainbow path covers of properly edge-colored graphs](./linear-rainbow-path-covers/)

Every finite simple graph on $n$ vertices with a proper edge-coloring admits a cover of all its edges by at most $9.747n$ rainbow simple paths. Each path uses every color at most once. Different paths may share edges, so the theorem does not require an edge decomposition.

This anonymous manuscript has passed internal review. It has not undergone external peer review.

[PDF](./linear-rainbow-path-covers/linear-rainbow-path-covers.pdf) · [TeX](./linear-rainbow-path-covers/linear-rainbow-path-covers.tex) · [Notes](./linear-rainbow-path-covers/README.md)

**Original question**  
[Bonamy–Botler–Dross–Naia–Skokan, Problem 4](https://arxiv.org/html/2301.08707), *Separating the edges of a graph by a linear number of paths* (2023).

**Keywords and related searches**  
rainbow path covers, proper edge-coloring, properly edge-coloured graphs, rainbow simple paths, edge covering by paths, linear upper bound, Bonamy–Botler–Dross–Naia–Skokan Problem 4, fractional covers, linear programming duality, weighted paths, three-edge segments, randomized rounding, Poisson sampling, conditional covariance, second-moment method, sparse graphs, 彩虹路线性覆盖, 正常边染色.


## [Stability and simultaneous bounds for judicious partitions of graphs](./judicious-partitions/)

For every finite simple graph with $m$ edges and integer $k\ge2$, the manuscript proves that a single partition into $k$ classes simultaneously bounds the largest internal edge count $M$, the total crossing edges, and $kM+S$, where $S$ is the sum of the internal edge counts. Writing $t=\sqrt{2m+1/4}-1/2$, the three bounds are $M\le m/k^2+(k-1)t/(2k^2)$, $\operatorname{cut}\ge (k-1)m/k+(k-1)t/(2k)-(k-2)^2/(8k)$, and $kM+S\le2m/k$. For $m\ge\binom{k+1}{2}$ it gives a parity improvement, a quantitative gap away from extremal cliques, and a deterministic polynomial-time construction.

Supplied anonymous manuscript; proof checked internally, not externally peer reviewed.

[PDF](./judicious-partitions/judicious-stability.pdf) · [TeX](./judicious-partitions/judicious-stability.tex) · [Notes](./judicious-partitions/README.md)

**Original problems**  
[Bollobás–Scott, Problems and results on judicious partitions (2002), Problems 1 and 4](https://people.maths.ox.ac.uk/scott/Papers/judprob.pdf); [Kuang–Wang, Tight bounds for judicious 3-partitions of graphs, Problems 1.2 and 1.7](https://arxiv.org/abs/2509.20994).

**Keywords and related searches**  
Bollobás–Scott (Bollobas–Scott); judicious partitions; judicious k-partitions; simultaneous partition bounds; Max k-Cut; Edwards bound; maximum internal edge count; sharp constants; stability; extremal cliques; parity refinement; optimal coefficient k/2; Kuang–Wang; deterministic polynomial-time algorithm; conditional expectation; 局部最优划分.


## [The optimal sparse graph regularization bound](./sparse-graph-regularization/)

Every $n$-vertex graph with at least $n\log n$ edges contains a regular subgraph of growing order $m$ with at least $cm\sqrt{\log m/\log\log m}$ edges, with an absolute constant $c>0$. This lower bound follows from Chakraborti–Janzer–Methuku–Montgomery, Theorem 1.4. A modification of their layered random construction gives a matching upper bound for every fixed degree ratio, uniformly over all subgraph orders. This determines the sharp order of the sparse regularization guarantee after Alon's disproof of the original Erdős–Simonovits conjecture.

Anonymous manuscript checked internally; external peer review remains pending.

[PDF](./sparse-graph-regularization/sparse-graph-regularization.pdf) · [TeX](./sparse-graph-regularization/sparse-graph-regularization.tex) · [Notes](./sparse-graph-regularization/README.md)

**Original problem and background**  
[Erdős–Simonovits (1970), p. 389](https://users.renyi.hu/~p_erdos/1970-22.pdf); [Alon (2008), Proposition 2.1](https://doi.org/10.1016/j.disc.2007.08.090); [Janzer–Sudakov (2023), Theorem 6.3](https://doi.org/10.1017/fmp.2023.19); [Chakraborti–Janzer–Methuku–Montgomery, Theorem 1.4 and Proposition 5.1](https://arxiv.org/abs/2411.11785).

**Keywords and related searches**  
Erdős–Simonovits regularization; sparse graph regularisation; almost-regular subgraphs; balanced subgraphs; regular subgraphs; Alon construction; Erdős–Sauer problem; Chakraborti–Janzer–Methuku–Montgomery; layered random bipartite graphs; sharp asymptotic bound; 稀疏图正则化; 近正则子图.


## [Colouring triangle-free degenerate graphs of bounded maximum degree](./colouring-degenerate-triangle-free-graphs/)

For every triangle-free $d$-degenerate graph of maximum degree $\Delta$, the manuscript proves $\chi(G)\le C d/\log(2+d/\log(e+\Delta))$ independently of the number of vertices. In particular, $\Delta\le\exp(d^{1-\varepsilon})$ gives $\chi(G)=O_\varepsilon(d/\log d)$, answering Problem 6.2 of Bradač–Fox–Steiner–Sudakov–Zhang. A martingale argument using the Shearer region controls colour choices along a degeneracy order. It also yields the optimal order $O(t/\log t)$ for triangle-free graphs excluding an ordinary $K_t$ immersion.

Anonymous manuscript checked internally; external peer review remains pending.

[PDF](./colouring-degenerate-triangle-free-graphs/colouring-degenerate-triangle-free-graphs.pdf) · [TeX](./colouring-degenerate-triangle-free-graphs/colouring-degenerate-triangle-free-graphs.tex) · [Notes](./colouring-degenerate-triangle-free-graphs/README.md)

**Original problem and background**  
[Bradač–Fox–Steiner–Sudakov–Zhang, *Coloring small locally sparse degenerate graphs and related problems*, Problem 6.2](https://arxiv.org/html/2601.15245v1#S6); [Chen–Chen–Yang, Shearer-region clique updates](https://arxiv.org/html/2608.20644v1#S2); [DeVos et al., complete graph immersion](https://arxiv.org/abs/1101.2630); [van den Heuvel–Wood, Theorem 31](https://arxiv.org/abs/1704.06536).

**Keywords and related searches**  
Bradač–Fox–Steiner–Sudakov–Zhang Problem 6.2; triangle-free graphs; degenerate graphs; graph coloring; graph colouring; Johansson theorem; local maximum degree; chromatic number; martingales; Shearer region; Lovász local lemma; clique immersion; Lescure–Meyniel conjecture; 无三角形图染色; 退化度; 团浸入.

## [Hamiltonicity of regular edge expanders](./hamiltonicity-regular-edge-expanders/)

The new anonymous manuscript studies [Bradač–Janzer Conjecture 8.1 (2026)](https://arxiv.org/html/2605.15043v1#S8). It presents a proposed proof of Hamiltonicity for general regular edge expanders under the degree condition $d\ge(\gamma^{-1}\log n)^{200}$, including the near-bipartite case.

Anonymous manuscript checked internally; external peer review remains pending.

[PDF](./hamiltonicity-regular-edge-expanders/hamiltonicity-regular-edge-expanders.pdf) · [TeX](./hamiltonicity-regular-edge-expanders/hamiltonicity-regular-edge-expanders.tex) · [Notes](./hamiltonicity-regular-edge-expanders/README.md)

**Original problem and background**  
[Bradač–Janzer, *Hamiltonicity of regular sublinear expanders*, Conjecture 8.1 (2026)](https://arxiv.org/html/2605.15043v1#S8); [Müyesser, *Hamiltonicity of mildly pseudorandom regular graphs*](https://arxiv.org/abs/2609.35766).

**Keywords and related searches**  
Bradač–Janzer (Bradac–Janzer) Conjecture 8.1; Hamiltonicity; Hamilton cycles; regular graphs; edge expansion; sublinear expanders; polylogarithmic degree; near-bipartite graphs; maximum cut; balanced absorber; spectral sampling; random walk bridges; fractional perfect matchings; network flows; 正则扩张图; 哈密顿圈.

---

[Manuscripts in preparation](https://github.com/LittleProposition/01-manuscripts-in-preparation) · **Complete results** · [Partial results](https://github.com/LittleProposition/03-partial-results)
