# Paper 2 — Deterministic #SAT for Boolean Formulas of Superpolynomial Size and Near-Linear-Width Branching Programs

**Files:** [PDF](main.pdf) (44 pages) · [Hexagon](https://hexagonmath.org/2612.07895v1) · [LaTeX source](main.tex) · [Bibliography](refs.bib)

## What is proved

The same deterministic multitape Turing machine works for every fixed $0<\gamma<1/12$ and every fixed integer $k\ge 1$, without advice, randomness, or oracles, returning the exact count for every $n\ge 1$.

| Theorem | Statement |
| --- | --- |
| **[Theorem 1.1](main.pdf#page=3)**<br>Exact counting for Boolean formulas | For every fixed $0<\gamma<1/12$, counts satisfying assignments of $n$-variable Boolean formulas with at most $n^{\gamma\frac{\log\log n}{\log\log\log n}}$ leaves in time $2^{n-n^{1-o(1)}}$ (much faster than $2^n/n^k$ for every fixed $k$). |
| **[Theorem 1.2](main.pdf#page=4)**<br>Exact counting for near-linear-width branching programs | For fixed $0<\varepsilon<1$ and $0<c<1/12$, counts accepted inputs of non-oblivious deterministic branching programs of width at most $n^{1-\varepsilon}$ and length at most $n^{c\varepsilon\frac{\log\log n}{\log\log\log n}}$, and nondeterministic or parity programs of width at most $n^{1/2-\varepsilon}$ and length at most $n^{2c\varepsilon\frac{\log\log n}{\log\log\log n}}$, in time $2^{n-n^{1-o(1)}}$. |
| **[Theorem 1.3](main.pdf#page=4)**<br>Exact counting for wide-gate circuits | There is a function $m(n)=n^{1-o(1)}$ such that, for fixed $0<c<1/12$, circuits of arbitrary size and depth at most $\lfloor c\frac{\log\log n}{\log\log\log n}\rfloor$ with arbitrary Boolean gates of fan-in at most $m(n)$ (evaluated in time at most $\sigma$ per entry) are counted in time $2^{n-n^{1-o(1)}}+\mathrm{poly}(\lvert C\rvert)^2\sigma 2^{m(n)}$. |
| **[Theorem 1.4](main.pdf#page=4)**<br>Exact counting for circuits of logarithmic treewidth | For fixed $0\le\alpha<1$ and $0<c<1/12$, arbitrary-depth binary circuits with gate treewidth at most $\alpha\log n$ and at most $n^{(1-\alpha)c\frac{\log\log n}{\log\log\log n}}$ gates are counted in time $2^{n-n^{1-o(1)}}+\mathrm{poly}(\lvert C\rvert)\cdot 2^{n^{1-o(1)}}$. |

Gate treewidth omits raw input variables. More precisely, Theorems 3.1 and 4.1–4.7 save $n/2^{(\log n)^{2/3+4\gamma+o(1)}}$ in the exponent in the superpolynomial regimes and $n/2^{(\log n)^{2/3+o(1)}}$ for fixed polynomial size ($n^k$) or fixed wide-gate depth $H$. By Williams's method, Theorem 1.1 immediately implies $`\mathsf{NE}\not\subseteq\mathsf{NC}^{1}_{\text{non-uniform}}`$ (and quantitative worst-case formula lower bounds in Section 7, Theorem 7.2); strictly stronger average-case oracle-free lower bounds in smaller nondeterministic time are proved directly in [Paper 4](../04-nsubexp-not-in-nc1/), Theorem 4.4(1), while [Paper 1](../01-formula-branching-program-lower-bounds/) proves almost exponential all-length correlation bounds in $\mathsf{E}^{\mathsf{NP}}$.

**Bounded-depth binary circuits and restricted counts (Theorem 3.1, Corollary 4.5).** Unfolding a depth-$d$ binary circuit into $2^d$ leaves immediately extends Theorem 1.1 to single-output binary circuits of arbitrary size and depth at most $c\log n\cdot\frac{\log\log n}{\log\log\log n}$ ($0<c<1/12$). The machine of Theorem 3.1 also outputs exact restricted counts for every assignment outside a prescribed set of $s$ variables when its parameter selection succeeds.

**Planar circuits and larger treewidth (Theorem 5.1, Proposition 5.2).** For arbitrary-depth binary circuits (at most two gate inputs and two direct input reads per gate), a small-cut algorithm counts circuits of gate treewidth at most $n^\alpha$ ($0\le\alpha<1$) and at most $n^{2-\alpha-o(1)}$ gates, as well as planar or fixed-$`K_j`$-minor-free gate graphs with at most $n^{3/2-o(1)}$ gates, in time $2^{n-n^{1-o(1)}}\mathrm{poly}(\lvert C\rvert)$.

**Generic reductions (Section 6).** Bounded-depth threshold, symmetric, and modular circuits; layered and general nondeterministic branching programs; circuits with reused gates; weighted Max-Formula-SAT; two-block QBF; Fourier coefficients and influences.

**Formal statements.** Theorem 1.1 uses Theorem 3.1. Theorem 1.2 uses Corollary 4.4. Theorem 1.3 uses Theorem 4.1 (and Theorem 4.2 for higher fan-in). Theorem 1.4 uses Theorem 4.7.

All bounds are purely asymptotic with very large thresholds and sublinear savings in the exponent; no algorithm has been implemented in code.

## Why it is surprising and relation to prior work

Published deterministic `#SAT` algorithms stop below quadratic size $n^{2-\varepsilon}$ over all two-input gates (Chen, Kabanets, Kolokolova, Shaltiel, and Zuckerman, 2015) and below cubic size $n^{3-16\varepsilon}$ for De Morgan formulas (Tal, 2015). More importantly, a deterministic algorithm solving $n^k$-size formula SAT in time $2^{n - n\cdot 2^{-(\log n)^{2/3+o(1)}}} \ll 2^n / n^k$:

- **Directly conflicts with Hypothesis 1.2 of Abboud and Bringmann (2018)** (which conjectures no Word-RAM algorithm solves $n^{3+\Omega(1)}$-size De Morgan formula SAT in time $O(2^n/n^\varepsilon)$).
- **Triggers published algorithm-to-lower-bound theorems** (Williams, 2013, 2014; Abboud, Hansen, Vassilevska Williams, and Williams, 2016; Bathie and Williams, 2024) implying $`\mathsf{NE}\not\subseteq\mathsf{NC}^{1}_{\text{non-uniform}}`$, $\mathsf{E}^{\mathsf{NP}} \not\subseteq \mathsf{NC}^1$, and $\mathsf{NTIME}[2^n]$ outside polynomial-size constant-depth threshold circuits. (It does *not* contradict SETH or $\mathsf{NC}$-SETH, since the exponent saving is $o(n)$.)

An algorithm with consequences this strong either represents a major advance or hides an error that AI audits did not detect. Note also that published algorithms remain stronger in several regimes: linear-size formulas (Santhanam, 2010; Seto and Tamaki, 2013), constant-depth $\mathsf{AC}^0$ (Impagliazzo, Matthews, and Paturi, 2012), subexponential $\mathsf{ACC}^0$ (Williams, 2014), constant gate treewidth (Lokshtanov, Mikhailin, Paturi, and Pudlák, 2018), general non-layered branching programs of size $n^{2-\varepsilon}$ (Chen et al., 2015), and QBF with three or more blocks (Santhanam and Williams, 2015). No exhaustive historical priority survey has been completed.

## What it depends on

- **Anthropic Crypto-Notes Note 161** (`referee.tex`, revision `a9d52cd`) and **[Paper 1](../01-formula-branching-program-lower-bounds/):** the changed-parameter referee lemma, filtered-lists NOF protocol, and treewidth/cut decompositions — made explicit and deterministic here via conditional expectations, Gaussian elimination, and transcript-indexed tables.
- **[Paper 3](../03-nof-polynomially-many-players/):** the multitape polynomial-ratio rectangular-product algorithm used to sum player verifier tables exactly over $\mathbb{Z}$.
- **Published graph algorithms:** Arnborg, Corneil, and Proskurowski (1987); Alon, Seymour, and Thomas (1990); Robertson and Seymour (1995) / Bodlaender et al. (2016).

The proof in Section 7 uses [Chen and Ren, Theorem D.3](https://eccc.weizmann.ac.il/report/2020/010/revision/1/) to obtain hard witness tables and [Murray and Williams, Lemma 4.1](https://people.csail.mit.edu/rrw/easy-witness-nqp.pdf#page=13) to turn them into formula lower bounds.

**Where to check first:** Because this paper's consequences conflict directly with Abboud–Bringmann Hypothesis 1.2, checking the changed-parameter referee lemma and the explicit/searched derandomization of the filtered-lists protocol (Section 3) is the single highest-priority audit target in the repository.

## How to cite

This manuscript is an AI-generated research note checked only by AI agents. If you refer to it, please cite it as:

```bibtex
@misc{acn2026counting,
  author       = {{JetBrains Research, Algorithms and Complexity Theory Lab}},
  title        = {Deterministic {{\#SAT}} for {Boolean} Formulas of Superpolynomial Size and Near-Linear-Width Branching Programs},
  year         = {2026},
  howpublished = {\url{https://github.com/jet-complexity/ai-complexity-notes/tree/main/papers/02-exact-formula-counting}},
  note         = {AI-generated manuscript in \texttt{ai-complexity-notes}, December 2026}
}
```
