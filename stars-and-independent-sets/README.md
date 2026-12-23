# Stars and independent sets in clique-free graphs

[Read the article summary](https://littleproposition.github.io/02-complete-results/stars-and-independent-sets/) · [PDF](stars-and-independent-sets.pdf) · [LaTeX source](stars-and-independent-sets.tex)

*Working draft — December 2026*

## The Erdős–Fajtlowicz and Erdős–Pach problem

Does every $n$-vertex $K_4$-free graph in which every independent set has a common neighbour have maximum degree at least $cn$ for some absolute constant $c>0$?

The answer is no. This draft gives matching bounds on the minimum possible maximum degree. The condition on independent sets is called **property I**. Equivalently, every independent set lies in the open neighbourhood of a vertex.

## Main result

Write $f_r(n)$ for the minimum maximum degree of an $n$-vertex $K_r$-free graph with property I. For every fixed integer $r\ge 4$, Theorem 1.1 gives

$$
f_r(n)=\Theta_r\left(\frac{n(\log\log n)^2}{\log n}\right).
$$

The construction is $K_4$-free. The matching lower bound holds for every fixed forbidden clique size $r\ge 4$.

## How large must the independent sets be?

Let $f_r(n,k)$ denote the corresponding minimum when every independent set of size **at most** $k$ must have a common neighbour. Theorem 1.2 gives the following bounds for fixed $r\ge 4$.

- If $k\ge(1+\varepsilon)\log n/\log\log n$ for a fixed $\varepsilon>0$, then $f_r(n,k)=\Theta_{r,\varepsilon}(n(\log\log n)^2/\log n)$.
- If $k/\sqrt{\log n}\to\infty$ and $k\le\log n/\log\log n$, then $f_r(n,k)=(1+o(1))n^{1-1/k}$.

In particular, at $k=\lfloor\log n/\log\log n\rfloor$ the minimum is asymptotic to $n/\log n$.

## Proof method

The upper bound uses a blow-up of a triangle-free Ramsey graph and two families of common neighbours. The lower bound uses a random vertex sample and a logarithmic bound on the independence number of clique-free graphs.

## Original problems and background

- [P. Erdős, On some problems in graph theory, combinatorial analysis and combinatorial number theory, Problem 11, p. 9 (1984)](https://www.renyi.hu/~p_erdos/1984-11.pdf#page=9)
- [P. Erdős and J. Pach, Remarks on stars and independent sets, pp. 307–308 (1985)](https://users.renyi.hu/~p_erdos/1985-29.pdf#page=1)
- [J. Pach, Graphs whose every independent set has a common neighbour (1981)](https://doi.org/10.1016/0012-365X(81)90221-1)

## Keywords

Erdős–Fajtlowicz problem (Erdos–Fajtlowicz), Erdős–Pach problem (Erdos–Pach), Problem 11 (1984), Remarks on stars and independent sets, property I, K4-free graphs, Kr-free graphs, bounded clique number, every independent set has a common neighbor, common neighbour, minimum maximum degree, sublinear maximum degree, triangle-free Ramsey graphs, extremal graph theory.

## AI disclosure

The proof was developed with ChatGPT. This preliminary manuscript awaits independent verification.
