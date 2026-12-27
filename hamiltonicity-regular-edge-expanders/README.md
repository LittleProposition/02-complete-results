# Hamiltonicity of regular edge expanders

[PDF](hamiltonicity-regular-edge-expanders.pdf) · [LaTeX source](hamiltonicity-regular-edge-expanders.tex)

*Anonymous working draft, December 2026. The proof awaits independent review.*

## Original problem

[Domagoj Bradač and Oliver Janzer, *Hamiltonicity of regular sublinear expanders*, Conjecture 8.1 (2026)](https://arxiv.org/html/2605.15043v1#S8) asks whether a polynomial bound in $\gamma^{-1}\log n$ on the degree suffices to force a Hamilton cycle in every regular edge expander.

## Theorem

Let $G$ be a simple $d$-regular graph on $n$ vertices, where $n$ is sufficiently large. Let $\gamma>0$ and suppose that

$$
e_G(S,V(G)\setminus S)\geq \gamma d|S|
\qquad(1\leq |S|\leq 2n/3).
$$

The draft proves that $G$ has a Hamilton cycle whenever

$$
d\geq (\gamma^{-1}\log n)^{200}.
$$

Thus a single cycle visits every vertex exactly once. The parameter $\gamma$ may depend on $n$. The result includes graphs arbitrarily close to bipartite, even if the two parts of a maximum cut have different sizes. For fixed positive $\gamma$, the degree threshold is polylogarithmic in $n$.

## Proof outline

A maximum cut preserves at least half of every edge boundary. Its crossing edges support a balanced absorber and disjoint connecting paths. The remaining vertices are distributed over a circle of random layers. Between consecutive layers, a scalar correction to the weights of same-colour edges balances the two crossing graphs, and flows on those graphs make the weight matrix doubly stochastic. Independent perfect matchings sampled from these matrices form a cycle cover. Cutting crossing edges near the first layer leaves sparse, balanced endpoints that can be joined through the absorber.

## Keywords and related searches

Hamilton cycles · Hamiltonicity · regular graphs · edge expansion · sublinear expanders · Bradač–Janzer Conjecture 8.1 · near-bipartite graphs · maximum cuts · balanced absorption · random walk bridges · spectral subsampling · Lovász local lemma · fractional perfect matchings · network flows · Birkhoff–von Neumann theorem

## Authorship and verification

The manuscript is anonymous. OpenAI’s ChatGPT developed the proposed proof, performed internal checks and prepared the text at a user’s request. The draft has not undergone external peer review or formal verification.

To build the PDF, run `pdflatex hamiltonicity-regular-edge-expanders.tex` three times with a standard TeX Live installation. The bibliography is included in the source.
