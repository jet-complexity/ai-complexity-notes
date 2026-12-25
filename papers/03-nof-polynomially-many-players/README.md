# Paper 3 — Number-on-the-Forehead Lower Bounds in $\mathsf{E}^{\mathsf{NP}}$ for Polynomially Many Players

**Files:** [PDF](main.pdf) (57 pages) · [Hexagon](https://hexagonmath.org/2612.07901v1) · [LaTeX source](main.tex) · [Bibliography](refs.bib)

## What is proved

Theorems 1.1 and 1.3 hold for one language $L\in\mathsf{E}^{\mathsf{NP}}$ at all sufficiently large lengths. Theorem 1.2 uses a separate total advice-free, oracle-free language $`L'\in\mathsf{NTIME}[2^{2^{O(\sqrt{\log_2 N})}}]`$ at infinitely many lengths. Correlation is absolute and measured on uniform inputs. The constant $\eta>0$ in Theorems 1.1 and 1.3 may depend on the fixed parameters.

| Theorem | Statement |
| --- | --- |
| **[Theorem 1.1](main.pdf#page=4)**<br>Communication lower bounds for polynomially many players | Fix $`0<\delta<1/\log_2 20`$ and $k=\lfloor N^\delta\rfloor$. For any partition into $k$ blocks of at least $\lfloor N/(32k)\rfloor$ bits each, randomized number-on-the-forehead protocols communicating at most $N^\eta$ bits in the worst case have correlation at most $2^{-N^\eta}$ with $`L_N`$. Coins are input-independent and the transcript determines the output. |
| **[Theorem 1.2](main.pdf#page=4)**<br>Oracle-free NOF lower bounds for superpolylogarithmically many players | Set $`K(N)=2^{(\lceil\log_2\log_2 N\rceil)^2}`$. For one total advice-free, oracle-free language $`L'\in\mathsf{NTIME}[2^{2^{O(\sqrt{\log_2 N})}}]`$ and infinitely many lengths $N$, simultaneously for every $2\le k\le K(N)$ and every partition into $k$ blocks of at least $\lfloor N/k\rfloor$ bits each, unrestricted randomized $k$-player NOF protocols of worst-case cost at most $K(N)$ bits have correlation at most $2^{-K(N)}$ with $`L'_N`$. Coins are input-independent (public or private) and the output may be given by the transcript or by a designated player. *(Pending independent AI audits.)* |
| **[Theorem 1.3](main.pdf#page=4)**<br>Length lower bounds for oblivious branching programs | Fix $`0<\delta<1/\log_2 40`$ and $c>0$. Deterministic oblivious programs of width at most $N^c$ and length at most $\lfloor N^\delta\rfloor\lfloor 7N/8\rfloor$ have correlation at most $2^{-N^\eta}$ with $`L_N`$, even with one prescribed parity per layer. |
| **[Theorem 1.4](main.pdf#page=5)**<br>Rectangular matrix multiplication with polynomial bit overhead | For fixed $0<\theta<1/2$ and $1\le m\le N^\theta$, a uniform deterministic RAM multiplies an $N\times m$ matrix by an $m\times N$ matrix in time $`N^2\mathrm{poly}_\theta(1+\log N,w)`$ over signed $w$-bit integers or modulo a supplied positive $w$-bit integer. |
| **[Theorem 1.5](main.pdf#page=5)**<br>Exact summation of multi-factor tables | Fix $`\gamma>\log_2 10`$, $k\ge2$ and $L\ge 2^{160}k^\gamma b$. A uniform deterministic RAM computes $`\sum_{\lambda\in\{0,1\}^b}\prod_{i=1}^k X_i(x,\lambda)`$ for all $k$-tuples of $L$-bit words in time $`2^{kL}\mathrm{poly}_\gamma(kL,w)`$ over the same domains. Each factor may read all other words and at most $L/(8k)$ specified bits of its own word for each $\lambda$. |

Sections 6 and 7 give the full cost and width tradeoffs for $L\in\mathsf{E}^{\mathsf{NP}}$, including adaptive affine views, symmetric gates, and bounds for few players. Section 8 gives the self-contained proof of Theorem 1.2 (note that unlike the rest of the paper, Section 8 was added before completing independent AI audits). While Theorem 1.3 allows arbitrary polynomial width when each layer's query is fixed in advance, [Paper 1](../01-formula-branching-program-lower-bounds/) handles non-oblivious branching programs and proves a superpolynomial length lower bound at width $N^{1-\varepsilon}$ for every fixed $0<\varepsilon<1$; the multi-factor table summation algorithm of Theorem 1.5 is also used in [Paper 2](../02-exact-formula-counting/) for deterministic exact counting.

**Formal statements.** Theorem 1.1 uses Theorem 7.2. Theorem 1.2 uses Theorem 8.1. Theorem 1.3 uses Theorem 7.3. Theorem 1.4 uses Theorem 3.1. Theorem 1.5 uses Theorem 4.1.

## Why it is surprising and relation to prior work

Classical NOF discrepancy methods (Babai, Nisan, and Szegedy, 1992) degrade as $4^{-k}$ and vanish at $k = \frac{1}{2}\log N$, while explicit lower bounds beyond $\log N$ players remain $\Omega(\log N)$ (Podolskii and Sherstov, 2020). Note that the classic $\log N$ barrier is formulated for *explicit* (polynomial-time) functions, whereas Theorem 1.1 places its language in $\mathsf{E}^{\mathsf{NP}}$ and Theorem 1.2 places its language in $`\mathsf{NTIME}[2^{2^{O(\sqrt{\log_2 N})}}]`$ (well inside $\mathsf{NSUBEXP}$, without any oracle), leaving deterministic $\mathsf{E}$, polynomial player counts without an oracle, all-length oracle-free hardness, and explicit $\mathsf{P}$/$\mathsf{NP}$ functions open. Even in $\mathsf{E}^{\mathsf{NP}}$, direct diagonalization over $k$-player protocols is blocked by doubly exponential protocol counts; here fast multi-factor table summation replaces brute-force enumeration and supplies the shared hardness engine used by Papers 1, 2, and 4.

No comprehensive literature survey has yet checked whether earlier constructions achieve polynomially-many-player NOF bounds in $\mathsf{E}^{\mathsf{NP}}$ or oracle-free superpolylogarithmic-player bounds in $\mathsf{NSUBEXP}$, and no optimality claim is made for the constants or endpoints ($\theta = 1/2$, $`\gamma = \log_2 10`$, $`\delta = 1/\log_2 20`$).

## What it depends on

Unlike Papers 1, 2, and 4, this paper does **not** depend on Anthropic Crypto-Notes Note 161 or on any shallow-formula referee decomposition. Its external inputs are:

- **Uznański (arXiv:2610.10494, 2026):** polynomial-product splittings and matched-sector separations behind $\omega(1, \theta, 1) = 2$ for $\theta \le 1/2$, adapted here into a finite RAM algorithm with strictly polynomial bit-complexity overhead.
- **Ben-Sasson and Sudan (2008):** recursive Reed–Solomon proximity testing for the short recursive degree verifier.
- **Chen, Lyu, and Williams (2020)** and **Žák (1983):** almost-everywhere finite diagonalization and the unary nondeterministic time hierarchy.
- **Weil (1948):** finite-field character-sum bounds for the trace multiplier.
- **Dinur (2007):** polynomial-time assignment tester used for coordinate-plane degree testing in Section 8.
- **Ball, Podolskii, and Prior (arXiv:2612.15483v1, 2026):** three-query locally decodable encoding used in Section 8 to transfer a hard header without advice.

## How to cite

This manuscript is an AI-generated research note checked only by AI agents. If you refer to it, please cite it as:

```bibtex
@misc{acn2026nof,
  author       = {{JetBrains Research, Algorithms and Complexity Theory Lab}},
  title        = {Number-on-the-Forehead Lower Bounds in {$\mathsf{E}^{\mathsf{NP}}$} for Polynomially Many Players},
  year         = {2026},
  howpublished = {\url{https://github.com/jet-complexity/ai-complexity-notes/tree/main/papers/03-nof-polynomially-many-players}},
  note         = {AI-generated manuscript in \texttt{ai-complexity-notes}, December 2026}
}
```
