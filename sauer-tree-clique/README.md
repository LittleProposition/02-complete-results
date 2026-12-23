# Vertex partitions with a forbidden tree and clique

**Working draft — December 2026**

This manuscript presents a proof of Sauer's vertex-partition conjecture in the tree–clique case (Conjecture 2 in *Vertex partition problems*, 1993). We prove that, for every tree $T$ on at least three vertices and every integer $r\ge 3$, there is a graph $F$ with no induced copy of $T$ and no clique $K_r$ such that every graph $G$ with these exclusions admits a vertex two-colouring with no monochromatic induced copy of $F$. Equivalently, the hereditary class $\operatorname{Forb}_{\mathrm{ind}}(T,K_r)$ is not vertex Ramsey. This is the weaker partition conclusion implied by the Gyárfás–Sumner conjecture, without assuming a chromatic-number bound.

The proof uses dense graph templates with sparse planted tree patterns and a finite, deterministic verification of the remaining cases.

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