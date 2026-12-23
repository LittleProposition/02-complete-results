# Sparse regular triangle-free graphs whose degree equals their independence number

[Article summary](https://littleproposition.github.io/02-complete-results/sparse-regular-triangle-free/) · [PDF, 18 pages](sparse-regular-triangle-free.pdf) · [LaTeX source](sparse-regular-triangle-free.tex)

*Anonymous working draft · December 2026 · Awaiting independent verification*

## Erdős’s question on triangle-free regular graphs

Can a triangle-free graph be regular of degree $\lfloor n^{1/2+\varepsilon}\rfloor$ while its largest independent set has exactly that size? In [1985, on page 211](https://www.renyi.hu/~p_erdos/1985-26.pdf#page=11), Paul Erdős said he expected a negative answer and offered 100 dollars for a proof or disproof.

## Proposed answer

**Yes.** Theorem 1 of this draft states that for every sufficiently small fixed $\varepsilon>0$ there are infinitely many integers $n$ for which an $n$-vertex triangle-free graph $G$ satisfies

$$
\delta(G)=\Delta(G)=\alpha(G)=\left\lfloor n^{1/2+\varepsilon}\right\rfloor.
$$

The first two quantities are the minimum and maximum degrees. The third is the independence number. In a triangle-free graph the neighbours of any vertex form an independent set, so the equality says that **every open neighbourhood is a maximum independent set**. Both the degree and the size of a largest stable set must equal the prescribed integer.

## The earlier extremal formulation

In [1966, on pages 149–150](https://users.renyi.hu/~p_erdos/1966-13.pdf#page=2), Erdős considered the maximum edge count $f(n,u)$ of a triangle-free graph with independence number at most $u$. Each degree is at most $u$, so $f(n,u)\le nu/2$. Equality forces every vertex to have degree $u$, and its neighbourhood then certifies $\alpha(G)=u$.

The proposed result therefore gives $f(n,u)=nu/2$ for $u=\lfloor n^{1/2+\varepsilon}\rfloor$ along an infinite sequence of orders. This is the equality case of a Ramsey–Turán problem for triangles.

## Guide to the proof

- **Sections 2–4** use the moment curve over a finite field to select the vertices. The construction reserves affine lines for transferring single units of degree between vertices.
- **Section 5** adapts the two random blow-ups of Hefty, Horn, King and Pfender. A bias in the edge probabilities separates the neighbourhood sizes of selected and omitted pairs of labels. An integral flow then corrects the degrees.
- **Sections 6–7** locate large independent sets near two stars and use local expansion to prove the exact upper bound on their size.

## Original problems and related work

- [P. Erdős, Problems and Results on Chromatic Numbers in Finite and Infinite Graphs (1985), p. 211](https://www.renyi.hu/~p_erdos/1985-26.pdf#page=11)
- [P. Erdős, On the Construction of Certain Graphs (1966), pp. 149–150, equation (1)](https://users.renyi.hu/~p_erdos/1966-13.pdf#page=2)
- [A. F. Sidorenko, Triangle-free regular graphs (1991)](https://doi.org/10.1016/0012-365X(91)90114-H)
- [S. Brandt, Triangle-free graphs whose independence number equals the degree (2010)](https://www.sciencedirect.com/science/article/pii/S0012365X09002817)
- [Z. Hefty, P. Horn, D. King and F. Pfender, Improving R(3,k) in just two bites](https://arxiv.org/abs/2510.19718)

## Keywords

**Problem and notation**

Paul Erdős · Paul Erdos · Erdős problem (1985, p. 211) · Erdos 100 dollar problem · On the Construction of Certain Graphs (1966) · prescribed degree · α(G) = d(G) · alpha(G) = d · d = floor(n^(1/2 + epsilon)) · I(G) = u · f(n,u) = nu/2

**Graph theory**

sparse regular triangle-free graphs · triangle-free regular graphs · K3-free graphs · independence number equals the degree · largest stable set · maximum independent set · every neighbourhood is a maximum independent set · every neighborhood is a maximum independent set · Ramsey–Turán theory · triangle-free Ramsey graphs · extremal graph theory

**Related work and methods**

Sidorenko (1991) · Brandt (2010) · Hefty–Horn–King–Pfender · R(3,k) · random graph blow-ups · moment curve over finite fields · Cayley graphs · Weil bound · spectral expansion · degree transfers · integral max-flow

## AI disclosure

The proof was developed with ChatGPT. This preliminary manuscript awaits independent verification.
