# Paper 5 — Linear-Size Circuits for Directional Affine Dispersers

**Files:** [PDF](main.pdf) (11 pages) · [Hexagon](https://hexagonmath.org/2612.08343v1) · [LaTeX source](main.tex) · [Bibliography](refs.bib)

## What is proved

| Theorem | Statement |
| --- | --- |
| **[Theorem 1.1](main.pdf#page=2)**<br>Linear-size directional affine dispersers | Fix $0 < \alpha < 1$ and let $k = \lceil n^\alpha \rceil$. For all sufficiently large $n$, there exists a Boolean function $`f \colon \mathbb{F}_2^n \to \mathbb{F}_2`$ with $`C_{B_2}(f) = O(n/\alpha)`$ (with an absolute constant in the $O$-notation, and depth $O(\log n)$ for fixed $\alpha$) such that for every $`h \in \mathbb{F}_2^n \setminus \{0\}`$, the directional derivative $`D_h f(x) = f(x) \oplus f(x + h)`$ is a $k$-affine disperser. |

In particular, $f$ itself is a $k$-affine disperser (if $f$ is constant on $x_0 + W$ with $\dim W = k \ge 1$, then $D_h f \equiv 0$ on $x_0 + W$ for every nonzero $h \in W$). Setting $\alpha = 1/2$ yields a Boolean function of $B_2$-circuit size $O(n)$ and depth $O(\log n)$ whose directional derivatives are all $\lceil \sqrt{n} \rceil$-affine dispersers.

The construction is probabilistic (non-explicit): $f(x) = \mathbf{1}\!\left[\sum_{i=1}^m a_i(x) \not\equiv 0 \pmod 3\right]$ for $m = Cn$ ($3 \mid m$), where each linear form $a_i$ is sampled independently as the sum of $t + 1 = O(1/\alpha)$ random rows of a zero-padded Spielman linear-time error-correcting code $G \colon \mathbb{F}_2^n \to \mathbb{F}_2^N$ ($N = O(n)$).

## Why it is surprising and relation to prior work

Affine dispersers for sublinear dimension $k = o(n)$ have been the central target functions for explicit circuit lower bounds over the full binary basis $B_2$, from the $3n - o(n)$ bound of Demenkov and Kulikov (2011), through $(3 + 1/86)n - o(n)$ (Find, Golovnev, Hirsch, and Kulikov, 2016) and $3.1n - o(n)$ (Li and Yang, 2022), to the recent $4n - O(\log n)$ lower bound of Mishra and Santhanam (2026). Mishra and Santhanam (2026, Section 1.5) explicitly asked whether affine dispersers for dimension $k = o(n)$ can be computed by linear-size $B_2$-circuits.

Theorem 1.1 answers this question affirmatively for every polynomial sublinear dimension $k = \lceil n^\alpha \rceil$ ($0 < \alpha < 1$), and even simultaneously for all nonzero directional derivatives of $f$. Consequently, neither the $k$-affine disperser property nor its directional-derivative strengthening at $k = \lceil n^\alpha \rceil$ can by itself force superlinear $B_2$-circuit lower bounds. Reaching subpolynomial dimension $k = n^{o(1)}$ (such as polylogarithmic $k$) in strictly linear size $O(n)$, making the construction explicit, or tightening the constant in $O(n/\alpha)$ remains open. No exhaustive historical priority survey of recent literature has been completed.

## What it depends on

This manuscript is completely self-contained apart from one classical external construction and standard concentration bounds (Chebyshev's and Chernoff's inequalities):

- **Spielman (1996, Section II and Theorem 19):** binary linear error-correcting codes of constant rate and constant relative distance encodable by $O(n)$ XOR gates in depth $O(\log n)$.

## Verification status

This result was obtained on December 13, 2026. The manuscript is AI-generated and its proof has been checked only by AI agents; it has not yet undergone human verification or formalization (e.g., in Lean).

## How to cite

This manuscript is an AI-generated research note checked only by AI agents. If you refer to it, please cite it as:

```bibtex
@misc{acn2026dispersers,
  author       = {{JetBrains Research, Algorithms and Complexity Theory Lab}},
  title        = {Linear-Size Circuits for Directional Affine Dispersers},
  year         = {2026},
  howpublished = {\url{https://github.com/jet-complexity/ai-complexity-notes/tree/main/papers/05-linear-size-directional-affine-dispersers}},
  note         = {AI-generated manuscript in \texttt{ai-complexity-notes}, December 2026}
}
```
