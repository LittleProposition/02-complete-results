# Colouring triangle-free degenerate graphs of bounded maximum degree

[Read the PDF](./colouring-degenerate-triangle-free-graphs.pdf) · [LaTeX source](./colouring-degenerate-triangle-free-graphs.tex)

## Result

A graph is *d-degenerate* if each nonempty subgraph has a vertex of degree at most d. Equivalently, its vertices can be ordered so that each vertex has at most d earlier neighbours.

For every triangle-free $d$-degenerate graph $G$ with $d\ge 1$ and maximum degree $\Delta$, the manuscript proves

$$
\chi(G)\le \frac{C d}{\log(2+d/\log(e+\Delta))}.
$$

The constant $C$ is absolute. There is no restriction on the number of vertices. All logarithms are natural.

- For each fixed $\varepsilon>0$, the condition $\Delta\le\exp(d^{1-\varepsilon})$ implies $\chi(G)=O_\varepsilon(d/\log d)$.
- In particular, $\Delta\le d^4$ gives $\chi(G)=O(d/\log d)$ with an absolute implicit constant.
- Triangle-free graphs excluding an ordinary (weak) $K_t$ immersion satisfy $\chi(G)=O(t/\log t)$. This order of magnitude is best possible.

## Problem and earlier bounds

Bradač, Fox, Steiner, Sudakov and Zhang asked the maximum-degree question in [Problem 6.2 of *Coloring small locally sparse degenerate graphs and related problems*](https://arxiv.org/html/2601.15245v1#S6). Their [Theorem 1.1](https://arxiv.org/html/2601.15245v1#S1.SS1) gives $\chi(G)\le C_0d/\log(d/\log n)$ for graphs of order $2\le n\le 2^{cd}$, with absolute constants $c,C_0>0$. [Molloy's list-colouring theorem](https://arxiv.org/abs/1701.09133) gives the bound $(1+o(1))\Delta/\log\Delta$ in terms of maximum degree alone.

## Proof

The algorithm samples one colour at a time in a degeneracy order. Triangle-freeness makes the overlap of the weights on an edge a martingale until the earlier endpoint is processed. These overlaps bound the expected loss of a potential measuring available colour mass. The proof uses [Chen, Chen and Yang's clique update in the Shearer region](https://arxiv.org/html/2608.20644v1#S2) to control all the martingales simultaneously. The conditional distributions may depend on the entire history.

The immersion application combines the [minimum-degree theorem of DeVos et al.](https://arxiv.org/abs/1101.2630) with the [two-part decomposition of van den Heuvel and Wood, Theorem 31](https://arxiv.org/pdf/1704.06536#page=23).

## Review status

Anonymous preliminary manuscript. The proof and references have been checked internally. The manuscript has not undergone external peer review.

## Keywords

Triangle-free graphs, degeneracy, chromatic number, maximum degree, Problem 6.2, martingale concentration, Shearer region, Lovász local lemma, clique immersions.
