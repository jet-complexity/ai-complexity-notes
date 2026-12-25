# Paper 4 — Subexponential Nondeterministic Time Is Average-Case Hard for $\mathsf{NC}^1$

**Files:** [PDF](main.pdf) (38 pages) · [Hexagon](https://hexagonmath.org/2612.07902v1) · [LaTeX source](main.tex) · [Bibliography](refs.bib)

## What is proved

| Theorem | Statement |
| --- | --- |
| **[Theorem 1.1](main.pdf#page=3)**<br>Oracle-free nondeterministic time outside $`\mathsf{NC}^{1}_{\text{non-uniform}}`$ | For every nondecreasing unbounded computable function $`f\colon\mathbb{N}_{\ge 1}\to\mathbb{N}_{\ge 1}`$, we have $`\mathsf{NTIME}\left[2^{N^{f(N)\cdot(\log\log\log N)/(\log\log N)}}\right]\not\subseteq\mathsf{NC}^{1}_{\text{non-uniform}}`$ (with uniform correlation at most $N^{-a}$ against $N^a$-leaf Boolean formulas on an infinite set of lengths). In particular, $`\mathsf{NSUBEXP}\not\subseteq\mathsf{NC}^{1}_{\text{non-uniform}}`$. |
| **[Theorem 1.2](main.pdf#page=4)**<br>Nondeterministic time with one advice bit | For every $f$ as in Theorem 1.1 and $`T_f(N)=2^{N^{f(N)\cdot(\log\log\log N)/(\log\log N)}}`$, we have $`(\mathsf{NTIME}[T_f]\cap\mathsf{coNTIME}[T_f])/1\not\subseteq\mathsf{NC}^{1}_{\text{non-uniform}}`$. |
| **[Theorem 1.3](main.pdf#page=4)**<br>Either $`\mathsf{P}\not\subseteq\mathsf{NC}^{1}_{\text{non-uniform}}`$ or $\mathsf{NSUBEXP}\not\subseteq\mathsf{P}/\mathsf{poly}$ | At least one of the following holds: (1) the $\mathsf{P}$-complete Circuit Value problem requires Boolean formulas with more than $N^{\eta\frac{\log\log N}{\log\log\log N}}$ leaves for some $\eta>0$ and infinitely many $N$ (in particular, $`\mathsf{P}\not\subseteq\mathsf{NC}^{1}_{\text{non-uniform}}`$); or (2) $\mathsf{NTIME}[2^{N^{o(1)}}]\not\subseteq\mathsf{P}/\mathsf{poly}$ (in particular, $\mathsf{NSUBEXP}\not\subseteq\mathsf{P}/\mathsf{poly}$, and even on average with correlation at most $N^{-a}$ against $N^a$-gate circuits on infinitely many lengths). |

Compared with companion manuscripts, [Paper 1](../01-formula-branching-program-lower-bounds/) bounds correlation at every sufficiently large length for a language in $\mathsf{E}^{\mathsf{NP}}$, whereas Theorem 1.1 removes the $\mathsf{NP}$ oracle on infinitely many lengths. Taking $r(i)=2^{\lfloor i/2\rfloor}$ in Theorem 4.4(1) also gives correlation at most $N^{-b(\log\log N)^{1/4}}$ against $N^{b(\log\log N)^{1/4}}$-leaf formulas in less nondeterministic time than the counting-based exact-computation lower bounds in [Paper 2](../02-exact-formula-counting/), Theorem 7.2.

**Extension to $O(\log N)$-fan-in gates (Theorem 6.5, Proposition 6.6).** In the same time bound $`T_f(N)`$, Theorem 6.5 extends the $N^{-a}$ correlation bound from formulas to arbitrary-size circuits of $\lambda$ levels of arbitrary Boolean gates of fan-in at most $m$ whenever $2\le m\le a\log N$ and $\lambda\lceil\log m\rceil\le a\log N$ (roughly $m^\lambda\le N^a$; at $m=a\log N$ this rules out $\Theta(\log N/\log\log N)$ levels of arbitrary $(a\log N)$-input gates). Proposition 6.6 shows that fan-in $O(\sqrt{R(N)}\log N)$ is the ceiling for this two-length construction.

**Formal statements.** Theorem 1.1 uses Theorem 4.4. Theorem 1.2 uses Theorems 5.3–5.4. Theorem 1.3 uses Theorems 7.7–7.8 (with the all-length $\mathsf{E}^{\mathsf{NP}}$ tradeoff in Theorem 7.2 and single-valued dichotomy in Theorem 7.10).

## Why it is surprising and relation to prior work

Building on Williams's algorithmic method (2014), Murray and Williams (2020) and Chen (2025) established worst-case and average-case separations of nondeterministic quasipolynomial time from $\mathsf{ACC}^0$. Separating oracle-free subexponential nondeterministic time from $`\mathsf{NC}^{1}_{\text{non-uniform}}`$ (arbitrary polynomial-size formulas over all binary gates) has remained a central open problem, as has proving quantitative dichotomies linking superpolynomial formula lower bounds for $\mathsf{CVP}$ directly to oracle-free $\mathsf{NTIME}[2^{N^{o(1)}}] \not\subseteq \mathsf{P}/\mathsf{poly}$.

Because the unconditional separations here inherit the companion wide-gate communication engine, they are only as solid as that underlying chain. No exhaustive literature survey of recent 2020–2026 papers on $(\mathsf{NTIME}\cap\mathsf{coNTIME})/1$ or $\mathsf{CVP}$ dichotomies has been completed.

## What it depends on

- **[Paper 1](../01-formula-branching-program-lower-bounds/) and [Paper 3](../03-nof-polynomially-many-players/):** three imported inputs stated in Section 2 (the whole-tree communication protocol for wide-gate circuits, the explicit unary verifier defining accepting witness table sets $`W_h`$, and the all-length $\mathsf{E}^{\mathsf{NP}}$ formula correlation lower bound).
- **Chen (2025, Sections 9.1–9.2):** uniform $\mathsf{TC}^0$ finite-field arithmetic and downward self-reducible polynomial sequences encoding padded $\mathsf{PSPACE}$ languages (re-instantiated here for three padded languages).
- **Nisan and Wigderson (1994)** and **Spira (1971):** combinatorial designs and formula balancing.

## How to cite

This manuscript is an AI-generated research note checked only by AI agents. If you refer to it, please cite it as:

```bibtex
@misc{acn2026ntime,
  author       = {{JetBrains Research, Algorithms and Complexity Theory Lab}},
  title        = {Subexponential Nondeterministic Time Is Average-Case Hard for {$\mathsf{NC}^1$}},
  year         = {2026},
  howpublished = {\url{https://github.com/jet-complexity/ai-complexity-notes/tree/main/papers/04-nsubexp-not-in-nc1}},
  note         = {AI-generated manuscript in \texttt{ai-complexity-notes}, December 2026}
}
```
