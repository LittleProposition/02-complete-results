# The optimal sparse graph regularization bound

[Read the PDF](sparse-graph-regularization.pdf) · [Download the TeX source](sparse-graph-regularization.tex)

How many edges can one guarantee in a regular or almost-regular subgraph of a graph with at least $n\log n$ edges, measured in terms of the subgraph's own order $m$? The optimal order is

$$
m\sqrt{\frac{\log m}{\log\log m}}.
$$

All logarithms have base 2. A graph $H$ is $K$-almost-regular if $\Delta(H)\le K\delta(H)$. The subgraph may be obtained by deleting both vertices and edges.

## Theorem

Write $f(m)=\sqrt{\log m/\log\log m}$ for $m\ge4$.

- **Guarantee.** There is an absolute constant $c>0$ such that, for every integer $m_0\ge4$ and all $n\ge n_0(m_0)$, every simple $n$-vertex graph with at least $n\log n$ edges contains a regular subgraph of some order $m\ge m_0$ with at least $cmf(m)$ edges.
- **Matching examples.** For each fixed $K\ge1$ and all sufficiently large $n$, there is an $n$-vertex bipartite graph with at least $n\log n$ edges in which every $K$-almost-regular subgraph of order $m\ge4$ has at most $150mf(m)$ edges.

The host graph may determine the order $m$. The constants are independent of the requested minimum order. Even allowing $m$ to grow arbitrarily slowly, no positive absolute multiple of $m\sqrt{\log m}$ can be guaranteed for a fixed degree ratio.

## Background and proof

[Erdős and Simonovits (1970), p. 389](https://users.renyi.hu/~p_erdos/1970-22.pdf#page=13) asked for a bound of order $m\log m$ with $m$ tending to infinity. [Alon (2008), Proposition 2.1](https://web.math.princeton.edu/~nalon/PDFS/extremalII1.pdf#page=2) disproved this conjecture with an upper bound of order $m\sqrt{\log m}$ for fixed $K$. [Janzer and Sudakov (2023), Theorems 5.3 and 6.3](https://doi.org/10.1017/fmp.2023.19) proved a lower bound of $\varepsilon(m_0)m\sqrt{\log m}/(\log\log m)^{3/2}$ for $K=64$.

The guarantee is a direct consequence of [Chakraborti, Janzer, Methuku and Montgomery, *Regular subgraphs at every density*, Theorem 1.4](https://arxiv.org/pdf/2411.11785v2#page=2). The matching examples adapt the [layered random construction in their proof of Proposition 5.1](https://arxiv.org/pdf/2411.11785v2#page=13). Keeping all layers large allows a separate estimate showing that every set of $m\le\sqrt n$ vertices spans fewer than $8m$ edges. A second estimate and the degree-ratio condition control all larger orders in the same graph.

## Review status

Anonymous draft. The proof and references have been checked internally. The manuscript has not undergone independent external peer review. No claim of priority is made.

## Keywords

Erdős–Simonovits regularization, sparse graphs, almost-regular subgraphs, balanced subgraphs, regular subgraphs, Erdős–Sauer problem, layered random bipartite graphs, extremal graph theory.
