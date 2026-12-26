# AI Complexity Notes

In the Algorithms and Complexity Theory Lab at JetBrains Research, we work a lot with AI to obtain results on problems we care about. Usually, we put a great deal of effort into getting a result close to our research interests, and then spend even more time writing it down carefully so that it is clear both to ourselves and to every reader. Recently, however, we have accumulated too many results that we believe could help others and meaningfully advance our understanding of complexity theory (and lower bounds in particular). Because of their sheer volume and technical difficulty, we simply cannot keep up with working through all of them ourselves, yet keeping them hidden feels wrong. So we decided to create this repository and publish all such AI manuscripts on Hexagon.

**Everyone should feel completely free to use these results in any form.** We have tried to make the statements of all main theorems easy to read. Unfortunately, we do not yet understand the proofs ourselves, though we hope that over time they will become simpler and our understanding of them will grow. The proofs were checked only by AI agents, so they may contain errors. If you find one, please [open an issue](https://github.com/jet-complexity/ai-complexity-notes/issues).

We also wrote up a candid, behind-the-scenes account of how we organize our work with AI agents and how we built an internal research repository where our agents collaborate on open problems (including the mistakes we made along the way) in [`HOW_WE_WORK.md`](HOW_WE_WORK.md).

---

## Lab Members

In alphabetical order:

- Grigorii Braulov (JetBrains Research, Neapolis University Pafos)
- Nikolai Chukhin (JetBrains Research)
- Alexander S. Kulikov (JetBrains Research)
- Maksim Levitskii (JetBrains Research, Neapolis University Pafos)
- Georgie Levtsov (JetBrains Research, Neapolis University Pafos)
- Ivan Mihajlin (JetBrains Research)
- Alexander V. Smal (JetBrains Research)

---

## Selected results

| Theorem | Statement |
| --- | --- |
| **[Paper 4, Theorem 1.1](papers/04-nsubexp-not-in-nc1/main.pdf#page=3)**<br>Oracle-free nondeterministic time outside $`\mathsf{NC}^{1}_{\text{non-uniform}}`$ | For every nondecreasing unbounded computable function $`f\colon\mathbb{N}_{\ge 1}\to\mathbb{N}_{\ge 1}`$, we have $`\mathsf{NTIME}\left[2^{N^{f(N)\cdot(\log\log\log N)/(\log\log N)}}\right]\not\subseteq\mathsf{NC}^{1}_{\text{non-uniform}}`$. In particular, $`\mathsf{NSUBEXP}\not\subseteq\mathsf{NC}^{1}_{\text{non-uniform}}`$. |
| **[Paper 1, Theorem 1.1](papers/01-formula-branching-program-lower-bounds/main.pdf#page=4)**<br>Superpolynomial formula lower bound for $\mathsf{E}^{\mathsf{NP}}$ | There is a language $\mathcal{L}\in\mathsf{E}^{\mathsf{NP}}$ such that, for all sufficiently large $N$, every Boolean formula with at most $N^{\frac{1}{12}\frac{\log\log N}{\log\log\log N}}$ leaves has correlation at most $2^{-N^{1-o(1)}}$ with $`\mathcal{L}_N`$ on uniformly random $N$-bit inputs. |
| **[Paper 2, Theorem 1.1](papers/02-exact-formula-counting/main.pdf#page=3)**<br>Exact counting for Boolean formulas | For each fixed $0<\gamma<1/12$ and all sufficiently large $n$, one deterministic algorithm counts satisfying assignments of Boolean formulas with at most $n^{\gamma(\log\log n)/(\log\log\log n)}$ leaves in time $2^{n-n^{1-o(1)}}$. |
| **[Paper 3, Theorem 1.1](papers/03-nof-polynomially-many-players/main.pdf#page=4)**<br>Communication lower bounds for polynomially many players | One language in $\mathsf{E}^{\mathsf{NP}}$ works for every fixed $`0<\delta<1/\log_2 20`$. For $k=\lfloor N^\delta\rfloor$ and some $\eta>0$, randomized number-on-the-forehead protocols using at most $N^\eta$ bits have absolute uniform correlation at most $2^{-N^\eta}$ at all sufficiently large lengths. Each block has at least $\lfloor N/(32k)\rfloor$ bits, coins are input-independent and the transcript determines the output. |
| **[Paper 5, Theorem 1.1](papers/05-linear-size-directional-affine-dispersers/main.pdf#page=2)**<br>Linear-size affine dispersers | There exists a $k$-affine disperser with $k = o(n)$ computable by Boolean circuits over $B_2$ of linear size $O(n)$. |

## Manuscripts

1. **Superpolynomial Lower Bounds in $\mathsf{E}^{\mathsf{NP}}$ for Boolean Formulas and Near-Linear-Width Branching Programs** (47 pages) — [PDF](papers/01-formula-branching-program-lower-bounds/main.pdf) · [Hexagon](https://hexagonmath.org/2612.07881v1) · [Overview](papers/01-formula-branching-program-lower-bounds/)

   [Theorems 1.1–1.4](papers/01-formula-branching-program-lower-bounds/#what-is-proved) cover Boolean formulas, branching programs, wide-gate circuits of arbitrary size, and circuits of bounded treewidth.

2. **Deterministic #SAT for Boolean Formulas of Superpolynomial Size and Near-Linear-Width Branching Programs** (44 pages) — [PDF](papers/02-exact-formula-counting/main.pdf) · [Hexagon](https://hexagonmath.org/2612.07895v1) · [Overview](papers/02-exact-formula-counting/)

   [Theorems 1.1–1.4](papers/02-exact-formula-counting/#what-is-proved) cover Boolean formulas, branching programs, wide-gate circuits, and circuits of bounded treewidth. The formula algorithm conflicts with Hypothesis 1.2 of Abboud and Bringmann (2018) and triggers Williams's algorithm-to-lower-bound framework (Section 7).

3. **Number-on-the-Forehead Lower Bounds in $\mathsf{E}^{\mathsf{NP}}$ for Polynomially Many Players** (57 pages) — [PDF](papers/03-nof-polynomially-many-players/main.pdf) · [Hexagon](https://hexagonmath.org/2612.07901v1) · [Overview](papers/03-nof-polynomially-many-players/)

   [Theorems 1.1–1.5](papers/03-nof-polynomially-many-players/#what-is-proved) give communication and oblivious branching-program lower bounds in $\mathsf{E}^{\mathsf{NP}}$, an oracle-free companion communication bound in $`\mathsf{NTIME}[2^{2^{O(\sqrt{\log_2 N})}}]`$ for superpolylogarithmically many players (Section 8, pending independent AI audits), and algorithms for rectangular matrix multiplication and multi-factor table summation.

4. **Subexponential Nondeterministic Time Is Average-Case Hard for $\mathsf{NC}^1$** (38 pages) — [PDF](papers/04-nsubexp-not-in-nc1/main.pdf) · [Hexagon](https://hexagonmath.org/2612.07902v1) · [Overview](papers/04-nsubexp-not-in-nc1/)

   [Theorems 1.1–1.3](papers/04-nsubexp-not-in-nc1/#what-is-proved) give the oracle-free separation highlighted above, its average-case and single-valued versions, and quantitative tradeoffs between formula lower bounds for Circuit Value and lower bounds for unrestricted circuits (with an extension to $O(\log N)$-fan-in gates in Section 6).

5. **Linear-Size Circuits for Directional Affine Dispersers** (11 pages) — [PDF](papers/05-linear-size-directional-affine-dispersers/main.pdf) · [Hexagon](https://hexagonmath.org/2612.08343v1) · [Overview](papers/05-linear-size-directional-affine-dispersers/)

   [Theorem 1.1](papers/05-linear-size-directional-affine-dispersers/#what-is-proved) gives a probabilistic construction of $B_2$-circuits of size $O(n/\alpha)$ whose nonzero directional derivatives are all $\lceil n^\alpha \rceil$-affine dispersers.

---

## License

Everything in this repository is available under the [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/) (see [`LICENSE`](LICENSE)): you may share, adapt and build on it, including commercially, as long as you credit the source and note any changes.
