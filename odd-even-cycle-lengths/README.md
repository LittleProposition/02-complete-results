# Even cycle lengths forced by an interval of odd lengths

[Article](https://littleproposition.github.io/02-complete-results/odd-even-cycle-lengths/) · [PDF](https://littleproposition.github.io/02-complete-results/odd-even-cycle-lengths/odd-even-cycle-lengths.pdf) · [LaTeX source](./odd-even-cycle-lengths.tex)

Anonymous working draft. The proposed proof was developed with ChatGPT and awaits independent verification.

## Main result

The draft proposes a proof of the full Faudree–Flandrin–Jacobson–Lehel–Schelp conjecture for every fixed integer $t\ge 1$. Among $n$-vertex graphs containing every odd cycle length from $2t+1$ to $n$, the minimum number of distinct even cycle lengths is $\Theta_t(n^{1/(2t+1)})$.

More generally, let $r=2t+1$. If a graph contains an $r$-cycle and a cycle missing at most one vertex, then it has $O_r((k+1)^r)$ distinct cycle lengths in total, where $k$ counts distinct even cycle lengths.

## Original problem

[R. J. Faudree, E. Flandrin, M. S. Jacobson, J. Lehel and R. H. Schelp, Even Cycles in Graphs with Many Odd Cycles, Graphs and Combinatorics 16 (2000), 399–410](https://doi.org/10.1007/s003730070004)

The conjecture appears on page 403. For $t=1$, the original lower bound was $\Omega(n^{1/6})$ and the proposed sharp bound is $\Omega(n^{1/3})$. The draft also adapts Example 3 to give a matching construction for every order.

## Keywords

odd cycle lengths, even cycle lengths, cycle spectrum, odd cycle length intervals, distinct cycle lengths, odd pancyclic graphs, parity of cycles, Faudree–Flandrin–Jacobson–Lehel–Schelp conjecture, Hamiltonian graphs, almost spanning cycles, triangles, interlacing chords, path lengths, additive combinatorics, Plünnecke–Ruzsa inequalities, extremal graph theory.
