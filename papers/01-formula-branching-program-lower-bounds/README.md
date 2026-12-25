# Paper 1 — Superpolynomial Lower Bounds in $\mathsf{E}^{\mathsf{NP}}$ for Boolean Formulas and Near-Linear-Width Branching Programs

**Files:** [PDF](main.pdf) (47 pages) · [Hexagon](https://hexagonmath.org/2612.07881v1) · [LaTeX source](main.tex) · [Bibliography](refs.bib)

## What is proved

| Theorem | Statement |
| --- | --- |
| **[Theorem 1.1](main.pdf#page=4)**<br>Superpolynomial formula lower bound for $\mathsf{E}^{\mathsf{NP}}$ | There is a language $\mathcal{L}\in\mathsf{E}^{\mathsf{NP}}$ such that, for all sufficiently large $N$, every Boolean formula with at most $N^{\frac{1}{12}\frac{\log\log N}{\log\log\log N}}$ leaves has correlation at most $2^{-N^{1-o(1)}}$ with $`\mathcal{L}_N`$ on uniformly random $N$-bit inputs. |
| **[Theorem 1.2](main.pdf#page=4)**<br>Superpolynomial length lower bound for near-linear-width branching programs | There are a language in $\mathsf{E}^{\mathsf{NP}}$ and a constant $c>0$ such that, for every fixed $\varepsilon,\varepsilon^\prime>0$, correlation is at most $2^{-N^{1-\varepsilon^\prime}}$ against deterministic branching programs of width at most $N^{1-\varepsilon}$ and length at most $N^{c\varepsilon(\log\log N)/(\log\log\log N)}$. For nondeterministic and parity programs, the bounds are $N^{1/2-\varepsilon}$ and $N^{2c\varepsilon(\log\log N)/(\log\log\log N)}$. The programs need not be oblivious. The deterministic width corresponds to $(1-\varepsilon)\log N$ bits of memory. |
| **[Theorem 1.3](main.pdf#page=5)**<br>Depth lower bound for wide-gate circuits of arbitrary size | There are a language in $\mathsf{E}^{\mathsf{NP}}$, a constant $c>0$, and a function $m(N)=N^{1-o(1)}$ such that every circuit of arbitrary size and depth at most $c\frac{\log\log N}{\log\log\log N}$ has correlation at most $2^{-N^{1-o(1)}}$ with the language. Each gate may compute any Boolean function of at most $m(N)$ inputs. |
| **[Theorem 1.4](main.pdf#page=5)**<br>Lower bounds for arbitrary-depth circuits of logarithmic treewidth | For every fixed $0\le\alpha<1$, binary circuits of arbitrary depth with gate treewidth at most $\alpha\log N$ and at most $N^{\frac{1-\alpha}{12}\frac{\log\log N}{\log\log\log N}}$ gates have correlation at most $2^{-N^{1-o(1)}}$ with a fixed language in $\mathsf{E}^{\mathsf{NP}}$. At treewidth $(1-y)\log N$, the bound covers every polynomial size if $y(\log\log N)/(\log\log\log N)\to\infty$. |

The correlation bounds hold for all sufficiently large $N$ under the uniform distribution. Gate treewidth excludes raw input wires. Theorem 1.1 also covers binary circuits of depth at most $\frac{1}{12}(\log N)\frac{\log\log N}{\log\log\log N}$ and formulas whose leaves are $`\mathbb F_2`$-polynomials of degree at most $2^{\lfloor(\log N)^{2/3}\rfloor}$. Whereas Theorem 1.1 bounds correlation at every sufficiently large length in $\mathsf{E}^{\mathsf{NP}}$, [Paper 2](../02-exact-formula-counting/) and [Paper 4](../04-nsubexp-not-in-nc1/) remove the $\mathsf{NP}$ oracle for smaller superpolynomial formula sizes on infinitely many lengths (for exact computation via counting, and for average-case correlation via witness derandomization, respectively).

**Oblivious branching programs (Theorems 6.16 and 6.18).** At length $N^{1+o(1)}$, a language in $\mathsf{E}^{\mathsf{NP}}$ has correlation at most $2^{-N^{1-\varepsilon}}$ for every fixed $\varepsilon>0$ against oblivious nondeterministic and parity programs of width $N^{1-o(1)}$ and deterministic programs of width $2^{N^{1-o(1)}}$. For every fixed $0<\gamma<1/2$, a second language in the same class has correlation at most $2^{-N^{\Omega(1)}}$ against oblivious nondeterministic and parity programs of width $N^{1/2+\gamma}$ and length $N^{1+\delta}/4$ for some $\delta>0$ depending on $\gamma$.

**Unrestricted XORs between levels (Theorems 4.1–4.2).** There are a language in $\mathsf{E}^{\mathsf{NP}}$ and a function $m(N)=N^{1-o(1)}$ such that, for every fixed $k\ge 1$, circuits of width at most $N^k$ with at most $\frac{\log\log N}{3\log\log\log N}$ levels of arbitrary gates of fan-in at most $m(N)$ have correlation at most $2^{-N^{1-o(1)}}$ with the language. Each gate input above the bottom level may be the XOR of any subset of the preceding level’s outputs. These XORs do not count toward the depth. The XORs may be replaced by $`\mathbb F_2`$-polynomials of any fixed degree. Bottom inputs may have degree up to $2^{\lfloor(\log N)^{2/3}\rfloor}$, and a decision tree may query the top outputs adaptively under the bounds of Theorem 4.1. For fixed height and fixed $\varepsilon>0$, Theorem 4.2 allows fan-in $N^{1-\varepsilon}$ and bottom input degree $N^\nu$ for some $\nu>0$.

**Extensions of Theorem 1.3.** Theorem 6.6 allows input polynomials over $`\mathbb F_2`$ of degree at most $(\log N)^\nu$ for some constant $\nu>0$. Corollaries 6.5 and 6.14 cover symmetric and threshold gates and exact computation with a top OR.

**Planar circuits and larger treewidth (Theorem 5.5).** For every fixed $0\le\alpha<1$, binary circuits of gate treewidth at most $N^\alpha$ and size at most $N^{2-\alpha-o(1)}$ have correlation at most $2^{-N^{1-o(1)}}$ with a fixed language in $\mathsf{E}^{\mathsf{NP}}$. For planar or fixed-$`K_j`$-minor-free gate graphs, the size bound is $N^{3/2-o(1)}$, or $N^{2-o(1)}$ if only $O(N)$ wires read inputs directly. This also covers symmetric and real threshold gates of polynomial fan-in with unrestricted threshold weights.

**Formal statements.** Theorem 1.1 uses Theorems 4.3 and 4.1. Theorem 1.2 uses Theorem 6.10 and Corollaries 6.11–6.12. Theorem 1.3 follows from Lemma 6.1 and Theorem 6.2. Theorem 1.4 uses Theorems 5.1 and 5.9.

## Why it is surprising and relation to prior work

Separating $\mathsf{E}^{\mathsf{NP}}$ from $`\mathsf{NC}^{1}_{\text{non-uniform}}`$ (superlogarithmic binary depth, or superpolynomial formula size) has been a major open target of Williams's algorithmic method (Williams, 2014; Bathie and Williams, 2024). Over the full binary basis, the best explicit formula bound in $\mathsf{P}$ remains Nechiporuk's $\Omega(N^2/\log N)$ (1966), and Håstad's $N^{3-o(1)}$ (1998) is for De Morgan formulas. Similarly, superpolynomial length lower bounds at near-linear width $N^{1-\varepsilon}$ (far above Barrington's constant width and Savitch's $\log^2 N$ depth) have remained open even in $\mathsf{E}^{\mathsf{NP}}$, and prior bounded-treewidth circuit work (Jansen and Sarma, 2014; Lokshtanov, Mikhailin, Paturi, and Pudlák, 2018) stopped below treewidth $\alpha \log N$.

Because these claims would settle longstanding open problems, any flaw in the underlying communication protocol chain would invalidate them. No exhaustive historical priority survey of recent literature has been completed.

## What it depends on

- **Anthropic Crypto-Notes Note 161** (`referee.tex`, commit `a9d52cd5`): the referee decomposition and short exposing maps for shallow functions (Section 2.2), extended here via simultaneous global list filtering (**Theorem 3.2**), extension-field slot packing, and the disjoint-matching shift identity (**Theorem 3.6**).
- **[Paper 3](../03-nof-polynomially-many-players/):** uniform referee dimensions, the single-exponential list lemma, and the four hard languages in $\mathsf{E}^{\mathsf{NP}}$ ($`\mathcal{L}_{\mathrm{mix}}, \mathcal{L}_{\mathrm{scl}}, \mathcal{L}_{\mathrm{wid}}, \mathcal{L}_{\mathrm{tm}}`$) obtained via fourth-moment linear-view hardness and fast rectangular-product summation.
- **Alon, Seymour, and Thomas (1990), Theorem 1.2:** weighted separators for $`K_j`$-minor-free graphs (Section 5.2).

## How to cite

This manuscript is an AI-generated research note checked only by AI agents. If you refer to it, please cite it as:

```bibtex
@misc{acn2026formulas,
  author       = {{JetBrains Research, Algorithms and Complexity Theory Lab}},
  title        = {Superpolynomial Lower Bounds in {$\mathsf{E}^{\mathsf{NP}}$} for Boolean Formulas and Near-Linear-Width Branching Programs},
  year         = {2026},
  howpublished = {\url{https://github.com/jet-complexity/ai-complexity-notes/tree/main/papers/01-formula-branching-program-lower-bounds}},
  note         = {AI-generated manuscript in \texttt{ai-complexity-notes}, December 2026}
}
```
