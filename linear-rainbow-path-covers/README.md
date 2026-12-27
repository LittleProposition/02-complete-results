# Linear rainbow path covers of properly edge-colored graphs

[Read the six-page PDF](./linear-rainbow-path-covers.pdf) · [Download the LaTeX source](./linear-rainbow-path-covers.tex) · [Repository index](../README.md)

## Result

Every finite simple graph on $n$ vertices with a proper edge-coloring admits a cover of all its edges by at most $9.747n$ rainbow simple paths. Each path uses every color at most once. Different paths may share edges, so the theorem does not require an edge decomposition.

Theorem 1 gives the following bound on the minimum number of paths, with natural logarithms.

$$
\operatorname{rpc}(G,c)\le
\left(4\log 5+\frac45+\frac{3\sqrt{6}}{10}(2+\sqrt{2})\right)n
\le 9.747n.
$$

There is no minimum-degree assumption. The optimal constant remains open.

## Original question and context

[Marthe Bonamy, Fábio Botler, François Dross, Tássio Naia and Jozef Skokan, Problem 4](https://arxiv.org/html/2301.08707) ask whether a linear number of rainbow paths always suffices. Their paper *Separating the edges of a graph by a linear number of paths* appeared in [Advances in Combinatorics (2023)](https://doi.org/10.19086/aic.2023.6).

For graphs of linear minimum degree, [Liu, Xu and Yang](https://arxiv.org/abs/2609.18740v1) obtain the sharper asymptotic upper bound $(1+o(1))n/2$.

## Proof outline

The proof first uses a weighted path argument and linear programming duality to construct a fractional cover. Later rounds mark the middle edges of three-edge segments. Both outer edges remain available from the original graph, even when an earlier path has already covered them. A second-moment bound for Poisson sampling controls the cost of the remaining rounds.

## Review and source

This anonymous manuscript has passed internal review. It has not undergone external peer review. No priority claim is made. The LaTeX file contains its bibliography and compiles with pdfLaTeX.

## Keywords

rainbow path covers, proper edge-coloring, properly edge-coloured graphs, rainbow simple paths, edge covering by paths, linear upper bound, Bonamy–Botler–Dross–Naia–Skokan Problem 4, fractional covers, linear programming duality, weighted paths, three-edge segments, randomized rounding, Poisson sampling, conditional covariance, second-moment method, sparse graphs, 彩虹路线性覆盖, 正常边染色.
