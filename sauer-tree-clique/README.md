# Vertex partitions with a forbidden tree and clique

[Read the article summary](https://littleproposition.github.io/02-complete-results/sauer-tree-clique/) · [Direct PDF](https://littleproposition.github.io/02-complete-results/sauer-tree-clique/sauer-tree-clique.pdf)

**Working draft — December 2026**

## Original problem

Fix a tree T on at least three vertices and an integer r ≥ 3. Sauer asked whether the class of graphs with no induced copy of T and no clique of size r always fails to be vertex Ramsey.

- [N. Sauer, Vertex partition problems, Conjecture 2, p. 369 (1993)](https://old.renyi.hu/bolyai_archivum/BJMT-1.PDF#page=370)

## Main result

We prove that, for every tree $T$ on at least three vertices and every integer $r\ge 3$, there is a graph $F$ with no induced copy of $T$ and no clique $K_r$ such that every graph $G$ with these exclusions admits a vertex two-colouring with no monochromatic induced copy of $F$. Equivalently, the hereditary class $\operatorname{Forb}_{\mathrm{ind}}(T,K_r)$ is not vertex Ramsey.

## Proof method

The proof uses dense graph templates with sparse planted tree patterns and a finite, deterministic verification of the remaining cases.

## Scope

The Gyárfás–Sumner conjecture would imply this partition property. The draft addresses the partition property alone and leaves the chromatic-number bound unresolved.

## Manuscript

- [PDF](sauer-tree-clique.pdf)
- [LaTeX source](sauer-tree-clique.tex)
- [Python verification program](sauer_certificate.py)

The finite certificate can be checked using Python 3.10 or later, without additional dependencies:

```sh
python3 sauer_certificate.py
```

The program is also embedded in the LaTeX source and is extracted when the manuscript is compiled.

## Keywords

Sauer's conjecture; vertex Ramsey classes; forbidden induced subgraphs; induced trees; clique-free graphs; Gyárfás–Sumner conjecture; graph theory; combinatorics.

## AI disclosure

This manuscript was prepared with AI assistance. This is a preliminary working draft; detailed verification and manuscript preparation are ongoing.
