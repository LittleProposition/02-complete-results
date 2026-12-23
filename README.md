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
Induced subgraphs of induced subgraphs of large chromatic number; induced Ramsey theory; vertex Ramsey theory; high chromatic number; arbitrarily large chromatic number; infinite chromatic number; countable graphs; induced universal graphs; every high-chromatic induced subgraph contains F; induced F-free subgraphs; prescribed girth; girth preservation; prescribed clique number; clique number preservation; graphs with large girth and large chromatic number; high-girth graphs; induced copies; chi-boundedness; chromatic number of F-free induced subgraphs; bound depending only on chi(F); 2 chi(F)^2; finite q-colourable graphs; finite q-colorable graphs; countable vertex-Ramsey construction; Girão–Illingworth–Powierski–Savery–Scott–Tamitegama–Tan (Girao et al.); Conjecture 23; Question 21; Question 24; Combinatorica 2024; random hypergraphs; hypergraph girth; probabilistic construction; durability; extremal graph theory.

## [Sauer’s vertex-partition conjecture](https://littleproposition.github.io/02-complete-results/sauer-tree-clique/)

A proposed proof of the tree–clique case of Sauer’s Conjecture 2 (1993) on hereditary graph classes that are not vertex Ramsey.

For each tree $T$ on at least three vertices and each $r\ge 3$, the class of graphs excluding induced $T$ and cliques of size $r$ fails to be vertex Ramsey.

Equivalently, for each such $T,r$ there is a graph $F\in\operatorname{Forb}_{\rm ind}(T,K_r)$ such that every $G$ in the same class admits a vertex two-colouring with no monochromatic induced copy of $F$. This addresses Sauer's partition conjecture, not the stronger chromatic-number bound of the Gyárfás–Sumner conjecture.

[Article](https://littleproposition.github.io/02-complete-results/sauer-tree-clique/) · [PDF](https://littleproposition.github.io/02-complete-results/sauer-tree-clique/sauer-tree-clique.pdf) · [TeX](./sauer-tree-clique/sauer-tree-clique.tex) · [Verifier](./sauer-tree-clique/sauer_certificate.py) · [Notes](./sauer-tree-clique/README.md)

**Problem and background**  
[N. Sauer, Vertex partition problems, Conjecture 2, p. 369 (1993)](https://old.renyi.hu/bolyai_archivum/BJMT-1.PDF#page=370)

**Keywords and related searches**  
Sauer's vertex-partition conjecture; Sauer's conjecture; N. Sauer, *Vertex partition problems* (1993), Conjecture 2; forbidden induced subgraphs; forbidden induced tree and clique; hereditary graph classes; vertex Ramsey classes; non-vertex-Ramsey classes; vertex-Ramsey property; induced vertex Ramsey theory; vertex partitions; vertex two-colouring; vertex two-coloring; monochromatic induced subgraph; avoiding monochromatic induced copies; induced T-free graphs; K_r-free graphs; Forb_ind(T,K_r); induced trees; tree-free graphs; clique-free graphs; Gyárfás–Sumner conjecture (Gyarfas–Sumner); chromatic boundedness; chi-bounded classes; tree-clique case; dense graph templates; planted trees; finite deterministic verification; graph Ramsey theory; structural graph theory; extremal combinatorics. The vertex-partition result is distinct from the full Gyárfás–Sumner chromatic-number conjecture.

## [The bipartite multiplication table problem](https://littleproposition.github.io/02-complete-results/bipartite-multiplication-table/)

The draft addresses the eventual form of Conjecture 1.1 of Narayanan, Sahasrabudhe and Tomon on distinct induced edge counts.

For all sufficiently large $n$, the balanced complete bipartite graph $K_{n,n}$ minimises the number of distinct induced edge counts among bipartite graphs with $n^2$ edges.

Writing $M(G)=\{e(G[U]):U\subseteq V(G)\}$ and $T(n,n)=|\{ij:1\le i,j\le n\}|$, the exact claimed minimum is $|M(G)|\ge T(n,n)+1$ for $e(G)=n^2$, with equality attained by $K_{n,n}$. This is the eventual version of the original conjecture, not a statement for every finite $n$.

[Article](https://littleproposition.github.io/02-complete-results/bipartite-multiplication-table/) · [PDF](https://littleproposition.github.io/02-complete-results/bipartite-multiplication-table/bipartite_multiplication_full_proof.pdf) · [Notes](./bipartite-multiplication-table/README.md)

**Problem and background**  
[Narayanan, Sahasrabudhe and Tomon, The multiplication table problem for bipartite graphs, Conjecture 1.1 (2017)](https://arxiv.org/abs/1410.4532)

**Keywords and related searches**  
Multiplication table problem for bipartite graphs; multiplication-table theorem for bipartite graphs; Narayanan–Sahasrabudhe–Tomon conjecture; Narayanan Sahasrabudhe Tomon Conjecture 1.1; *The multiplication table problem for bipartite graphs* (Combinatorica 2017, arXiv:1410.4532); Erdős multiplication table problem (Erdos multiplication table problem); square multiplication table; rectangular multiplication table; multiplication-table density; P(A,B); T(A,B); T(n,n)+1; induced subgraphs; induced edge counts; distinct induced edge counts; distinct induced subgraph sizes; induced edge spectrum M(G); bipartite graph extremal problem; balanced complete bipartite graph K_n,n; n^2 edges; minimum number of induced subgraph sizes; exact extremal bound for sufficiently large n; extremal graph theory; additive combinatorics; analytic number theory; Ford's divisor-distribution estimates; integers with a divisor in an interval; Green–Sawhney; subset sums; weighted subset sums; twin classes; equal neighbourhoods; random-integer models; Poisson process; random walks; binary matrices; parity of induced edge counts; probabilistic combinatorics.

## [Stars and independent sets in clique-free graphs](https://littleproposition.github.io/02-complete-results/stars-and-independent-sets/)

Erdős and Fajtlowicz (Problem 11, 1984) and Erdős and Pach (1985) asked whether a $K_4$-free graph in which every independent set has a common neighbour must have a vertex of linear degree.

For every fixed $r\ge 4$, the minimum maximum degree of an $n$-vertex $K_r$-free graph with this property is $\Theta_r(n(\log\log n)^2/\log n)$. The draft also determines the asymptotic threshold for the size of the independent sets one needs to consider.

This is a negative answer to the Erdős–Fajtlowicz–Pach linear-maximum-degree question: the construction is $K_4$-free and every independent set is contained in an open neighbourhood. For the variant requiring common neighbours only for independent sets of size at most $k$, the draft gives $f_r(n,k)=\Theta_{r,\varepsilon}(n(\log\log n)^2/\log n)$ when $k\ge(1+\varepsilon)\log n/\log\log n$, and $f_r(n,k)=(1+o(1))n^{1-1/k}$ when $k/\sqrt{\log n}\to\infty$ and $k\le\log n/\log\log n$.

[Article](https://littleproposition.github.io/02-complete-results/stars-and-independent-sets/) · [PDF](https://littleproposition.github.io/02-complete-results/stars-and-independent-sets/stars-and-independent-sets.pdf) · [TeX](./stars-and-independent-sets/stars-and-independent-sets.tex) · [Notes](./stars-and-independent-sets/README.md)

**Problem and background**  
[Erdős, Problem 11 (1984)](https://www.renyi.hu/~p_erdos/1984-11.pdf#page=9) · [Erdős and Pach, Remarks on stars and independent sets, pp. 307–308 (1985)](https://users.renyi.hu/~p_erdos/1985-29.pdf#page=1)

**Keywords and related searches**  
Erdős–Fajtlowicz problem (Erdos-Fajtlowicz); Erdős–Pach problem (Erdos-Pach); P. Erdős, Problem 11 (1984); P. Erdős and J. Pach, *Remarks on stars and independent sets* (1985); J. Pach, *Graphs whose every independent set has a common neighbour* (1981); stars and independent sets; property I; property I_k; graph property I; every independent set has a common neighbour; every independent set has a common neighbor; independent sets with common neighbors; common neighbourhood of an independent set; independent sets contained in open neighbourhoods; maximal independent sets; K4-free graphs; K_4-free graphs; Kr-free graphs; K_r-free graphs; bounded clique number; forbidden cliques; maximum degree; minimum possible maximum degree; sublinear maximum degree; graphs of sublinear maximum degree; f_r(n); f_r(n,k); n (log log n)^2 / log n; Theta(n (log log n)^2 / log n); critical independent-set size log n/log log n; n^(1−1/k); restricted-size independent sets; triangle-free Ramsey graphs; graph blow-ups; random sampling; logarithmic independence bounds; extremal graph theory; probabilistic combinatorics.

## [Even cycle lengths forced by an interval of odd lengths](https://littleproposition.github.io/02-complete-results/odd-even-cycle-lengths/)

The draft proposes a proof of the full Faudree–Flandrin–Jacobson–Lehel–Schelp conjecture for every fixed integer $t\ge 1$. Among $n$-vertex graphs containing every odd cycle length from $2t+1$ to $n$, the minimum number of distinct even cycle lengths is $\Theta_t(n^{1/(2t+1)})$.

More generally, let $r=2t+1$. If a graph contains an $r$-cycle and a cycle missing at most one vertex, then it has $O_r((k+1)^r)$ distinct cycle lengths in total, where $k$ counts distinct even cycle lengths.

In particular, taking $t=1$, every $n$-vertex graph containing all possible odd cycle lengths must have $\Omega(n^{1/3})$ distinct even cycle lengths, matching the known construction; the original lower bound was $\Omega(n^{1/6})$.

[Article](https://littleproposition.github.io/02-complete-results/odd-even-cycle-lengths/) · [PDF](https://littleproposition.github.io/02-complete-results/odd-even-cycle-lengths/odd-even-cycle-lengths.pdf) · [TeX](./odd-even-cycle-lengths/odd-even-cycle-lengths.tex) · [Notes and keywords](./odd-even-cycle-lengths/README.md)

**Problem and background**  
[R. J. Faudree, E. Flandrin, M. S. Jacobson, J. Lehel and R. H. Schelp, Even Cycles in Graphs with Many Odd Cycles, Graphs and Combinatorics 16 (2000), 399–410](https://doi.org/10.1007/s003730070004)

**Keywords and related searches**  
Even cycles in graphs with many odd cycles; Faudree–Flandrin–Jacobson–Lehel–Schelp conjecture; Faudree Flandrin Jacobson Lehel Schelp (Graphs and Combinatorics, 2000, p. 403); odd cycles force even cycles; containing every odd cycle length; all possible odd cycle lengths; interval of odd cycle lengths; odd pancyclic graphs; odd pancyclicity; cycle length spectrum; cycle spectrum; distinct cycle lengths; distinct even cycle lengths; parity of cycles; odd cycles and even cycles; number of even cycle lengths; Omega(n^(1/3)); Theta(n^(1/3)); original Omega(n^(1/6)) bound; Theta_t(n^(1/(2t+1))); fixed t; odd cycle length 2t+1; odd cycle intervals; Hamiltonian graphs; nearly spanning cycles; almost spanning cycles; triangles; interlacing chords; path lengths; additive combinatorics; Plünnecke–Ruzsa inequalities (Plunnecke–Ruzsa); cycle-length counting; extremal graph theory.

## [Graphs with nearly twice as many edges as vertices and Turán number below n³ᐟ²](https://littleproposition.github.io/02-complete-results/turan-number-below-three-halves/)

A counterexample to the upper bound in Erdős’s 1988 conjecture on the number of edges in graphs with Turán number below n³ᐟ².

For every sufficiently large $k$, the construction gives a 2-degenerate bipartite graph $F$ on $k$ vertices with $2k-6\lceil\log_2 k\rceil-3$ edges and $\operatorname{ex}(n,F)=O_k(n^{3/2-\varepsilon_k})$ for some $\varepsilon_k>0$. This disproves the proposed upper bound $t(k)\le 2k-\Omega(k^{1/3})$.

Here $t(k)$ is the maximum number of edges in a $k$-vertex graph $F$ with $\operatorname{ex}(n,F)=o(n^{3/2})$. The construction has $2k-O(\log k)$ edges, contradicting the conjectured deficit of order $k^{1/3}$.

[Article](https://littleproposition.github.io/02-complete-results/turan-number-below-three-halves/) · [PDF](https://littleproposition.github.io/02-complete-results/turan-number-below-three-halves/turan-number-below-three-halves.pdf) · [TeX](https://github.com/LittleProposition/02-complete-results/blob/main/turan-number-below-three-halves/turan-number-below-three-halves.tex) · [Notes and keywords](https://github.com/LittleProposition/02-complete-results/blob/main/turan-number-below-three-halves/README.md)

**Original conjecture**  
[Paul Erdős, Problems and Results in Combinatorial Analysis and Graph Theory (1988), p. 88, equations (10)–(11)](https://users.renyi.hu/~p_erdos/1988-27.pdf#page=8)

**Keywords and related searches**  
Paul Erdős (Erdos) 1988 conjecture; *Problems and Results in Combinatorial Analysis and Graph Theory* (1988), p. 88, equations (10)–(11); graphs with Turán number below n^(3/2); graphs with Turan number below n^1.5; bipartite Turán numbers; bipartite extremal numbers; extremal graph theory; forbidden bipartite subgraphs; ex(n,F)=o(n^(3/2)); ex(n,F)=O(n^(3/2-epsilon)); t(k); maximum number of edges of a k-vertex graph with sub-n^(3/2) Turán number; 2k−Omega(k^(1/3)); 2k−O(log k); nearly twice as many edges as vertices; k-vertex graphs; 2-degenerate bipartite graphs; degeneracy; sparse forbidden graphs; C4-free graphs; subdivided binary trees; codegrees; extremal constructions; counterexample; disproof of the 1988 conjectured upper bound; subquadratic extremal numbers.

## [A short proof of an extremal bound for clique covers and sparse edge sets](./clique-cover-sparse-edges/README.md)

A short proof of Erdős's upper bound on the ratio of the vertex clique cover number $f(G)=\chi(\overline G)$ to the maximum size $h(G)$ of a sparse edge set (no two edges in a common clique).

For $n$-vertex graphs without isolated vertices, $\max_G f(G)/h(G)=\Theta(n/(\log n)^3)$. Any graph sequence attaining this order of magnitude has $f(G)=\Theta(n/\log n)$ and $h(G)=\Theta((\log n)^2)$.

Erdős announced the order of magnitude in 1982 without a proof of the upper bound, and described the matching upper bound as open in 1984. The working draft provides a short direct proof and does not claim priority over an earlier proof.

[PDF](./clique-cover-sparse-edges/clique-cover-sparse-edges.pdf) · [TeX](./clique-cover-sparse-edges/clique-cover-sparse-edges.tex) · [Notes and keywords](./clique-cover-sparse-edges/README.md)

**Original problem**  
[P. Erdős, On the covering of the vertices of a graph by cliques (1982), Theorem 1](https://www.renyi.hu/~p_erdos/1982-20.pdf) · [Erdős (1984), Section 9, equation (11)](https://old.renyi.hu/~p_erdos/1984-11.pdf#page=7)

**Keywords and related searches**  
Erdős conjecture 1984 (Erdos conjecture); Erdős 1982 clique covering problem; P. Erdős, *On the covering of the vertices of a graph by cliques* (1982), Theorem 1; *On some problems in graph theory, combinatorial analysis and combinatorial number theory* (1984), Section 9, equation (11); Choudum–Parthasarathy conjecture; Brigham–Dutton; Kostochka (1985, 1988); Kostochka–Woodall (2001); covering vertices by cliques; vertex clique cover number; chromatic number of the complement; chi(complement G); sparse edge sets; edge clique independence number; clique-independent edges; pairwise clique-incompatible edges; no two edges in a common clique; maximum set of edges no two covered by a clique; size of a largest sparse set of edges; extremal ratio f(G)/h(G); max f(G)/h(G); n/log^3 n; n/(log n)^3; Theta(n/log^3 n); f(G)=Theta(n/log n); h(G)=Theta(log^2 n); sharp asymptotic upper bound; graphs without isolated vertices; connected graphs; Ramsey numbers; Erdős–Szekeres Ramsey bound (Erdos-Szekeres); independent sets; random graph G(n,1/2); extremal graph theory; probabilistic combinatorics. A direct proof of the announced upper bound, without a priority claim.


---

[Manuscripts in preparation](https://github.com/LittleProposition/01-manuscripts-in-preparation) · **Complete results** · [Partial results](https://github.com/LittleProposition/03-partial-results)
