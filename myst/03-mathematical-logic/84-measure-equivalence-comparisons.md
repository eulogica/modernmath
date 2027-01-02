(sec-measure-equivalence-comparisons)=
# Measure equivalence and sequence space comparisons

Two probability measures are equivalent if they have the same null sets. Which classification problems can be solved by assigning a measure class? For real sequences modulo a summable power of the difference the cut-off is the exponent two. For unitary representations the answer already changes on passing from the integers to the free group on countably many generators.

We construct a reduction from countable products of shift orbits to null difference ({prf:ref}`thm-wang-shift-null`) and give the comparisons with measures and operators ({prf:ref}`thm-wang-measure-threshold` and {prf:ref}`thm-wang-operators`).

:::{prf:definition} Sequence and measure relations
:label: def-wang-benchmarks

On all real sequences let $E_{c_0}$ mean that the difference tends to zero, $E_{\ell^\infty}$ that it is bounded, and $E_{\ell^p}$ for real $1\leq p<\infty$ that the sum of the $p$th powers of its absolute values is finite. Write $M$ for mutual absolute continuity of Borel probability measures on Cantor space with the evaluation $\sigma$-algebra. Let $E_\infty$ denote the full shift orbit relation of the free group $F_2$ on $2^{F_2}$, including points with stabilisers. For a relation $E$, its jump $E^+$ compares the sets of classes enumerated by two sequences, as in {prf:ref}`def-jump`.
:::

:::{prf:theorem} Shift orbits and null difference
:label: thm-wang-shift-null

There is a Borel reduction of $E_\infty^{\mathbb N}$ to $E_{c_0}$ with values in $[0,1]^{\mathbb N}$.
:::

:::{prf:proof}
First consider one copy of the shift. Give each orbit the graph metric from the two generators and their inverses, and put the distance between orbits equal to infinity. A ball of radius $r$ is obtained by applying the finitely many words of length at most $r$. In particular the ball sizes have a uniform finite bound and testing whether a ball meets a given Borel set is Borel.

For each $n\geq1$ colour the points with finitely many colours so that distinct points at distance at most $2n$ have different colours. To do so, enumerate the coordinates of the shift and give each point the shortest initial string distinguishing it from all its distinct neighbours within distance $2n$. This countable colouring is Borel by the finite word test. Process its colour classes in order, assigning each point the least new colour unused among its previously processed neighbours. The points processed at any one step are pairwise at distance greater than $2n$. Each step is Borel and the ball size bound gives a finite palette.

Let $\mathcal P_n$ record the first $n$ coordinates and all the finite colours through stage $n$. These finite Borel partitions refine one another and separate points. For each cell $C$ of $\mathcal P_n$ give $x$ the coordinate

$$
 f_{n,C}(x)=\max\{0,1-d(x,C)/n\},
$$

with value zero at infinite distance. Concatenate the finite blocks in order. Points in one orbit at distance $D$ have differences bounded by $D/n$ throughout block $n$, by the triangle inequality.

Conversely, suppose the differences tend to zero. For all sufficiently large $n$ consider the cell $C_n$ containing $x$. Its coordinate at $x$ is one, so its coordinate at $y$ eventually exceeds $3/4$. Choose $z_n\in C_n$ within distance $n/4$ of $y$. Then $z_n,z_{n+1}$ lie in $C_n$ and are at distance at most $(2n+1)/4<2n$. The colour at stage $n$ forces equality. The eventual common point is $x$ since the partitions separate points, so $x$ belongs to the orbit of $y$.

For a sequence of inputs apply this map in each row $i$, multiplying the row by $2^{-i}$. Enumerate the pairs of indices bijectively. If each row difference tends to zero, only finitely many rows can exceed any fixed positive tolerance and in each of these only finitely many entries can do so. Conversely a null difference on the combined sequence gives a null difference in each row.
:::

:::{prf:theorem} Exponent threshold and jump obstructions
:label: thm-wang-measure-threshold

For $1\leq p\leq\infty$ we have $E_{\ell^p}\leq_B M$ exactly when $p\leq2$. For every real $1\leq p<\infty$ $E_{\ell^p}$ and $E_\infty$ are incomparable. Furthermore,

$$
 E_{c_0}\nleq_B M,\qquad
 E_{c_0}\nleq_B (E_{\ell^\infty})^+,\qquad
 M\nleq_B (E_{\ell^\infty})^+ .
$$
:::

We use these comparisons without proof. The first obstruction concerns a single sequence. The last two persist even when one may assign an entire countable set of bounded difference classes.

:::{prf:corollary} Two incomparable relations
:label: cor-wang-null-jump

Null difference and the jump of bounded difference are incomparable. For every $2<p\leq\infty$, measure equivalence and $E_{\ell^p}$ are also incomparable.
:::

:::{prf:proof}
By {prf:ref}`thm-wang-measure-threshold` the two claimed comparisons in the forward directions fail. For the reverse of the second, $E_{\ell^p}$ reduces to bounded difference by {prf:ref}`prop-ellp-below-ell-infinity` for finite $p$ and by identity at infinity. Constant sequences then reduce bounded difference to its jump. A reduction from $M$ would contradict the last obstruction.

For the first pair, $E_1$ is $K_\sigma$ by {prf:ref}`def-ell-infinity`, so it reduces to bounded difference by {prf:ref}`thm-rosendal`, hence to its jump. Null difference is the orbit relation of the Polish group $c_0$ with the supremum norm acting by addition on real sequences with the product topology. Thus a reduction of the jump to null difference would contradict {prf:ref}`thm-e1-orbit`.
:::

:::{prf:theorem} Operators and representations
:label: thm-wang-operators

On complex $\ell^2$ let $U$ be unitary equivalence of all bounded linear operators, and $R_\Gamma$ unitary equivalence of all unitary representations of a countable discrete group $\Gamma$. Use the Borel structures of pointwise norm convergence on vectors, and for representations also pointwise in the group. With $F_\omega$ the free group on countably infinitely many generators,

$$
 R_{\mathbb Z}\sim_B M <_B R_{F_\omega}\sim_B U .
$$
:::

We use the classification and strictness statements without proof. One reduction in the chain is immediate. Map a representation of the integers to the image of $1$. A unitary intertwining these operators intertwines every integer power, including negative powers, and evaluation at $1$ is continuous.

% history

Ruijun Wang's preprint of October 2026 {cite:p}`WangBenchmarkPreprint2026`, which has not been
refereed, gives the comparisons. {prf:ref}`thm-wang-shift-null` is part of its Theorem 1.1,
{prf:ref}`thm-wang-measure-threshold` combines parts of its Theorems 1.1, 1.4, 1.5, and 1.6, and
{prf:ref}`thm-wang-operators` its Theorems 1.7 and 1.8 (pp. 2–3 of
{cite}`WangBenchmarkPreprint2026`). Wang's repository contains these results with proofs in Lean
(Theorems 1.1–1.6 of {cite}`WangBenchmark2026`). The proof with finite blocks follows the
construction in Section 5.1 of the preprint (pp. 19–20 of {cite}`WangBenchmarkPreprint2026`).

Several of these comparisons answer older questions. Kanovei asked whether $E_\infty$ reduces to
$E_{c_0}$, to $E_{\ell^1}$, or to another $E_{\ell^p}$ (Question 5.6.1, p. 70 of
{cite}`Kanovei2008`). Thomas proved that it does not reduce to $E_{\ell^2}$, and credits Kechris
with the observation (Theorem 6.12, p. 1779 of {cite}`Thomas2015`). Gao records as open whether
$E_{\ell^p}$ reduces to $M$ for $p>2$, and whether $E_{c_0}$ does (pp. 200 and 349 of
{cite}`Gao2009`). For $p\leq2$ the reduction is older: Dougherty and Hjorth reduce $E_{\ell^p}$ to
$E_{\ell^2}$ (Theorem 1.1, p. 1836 of {cite}`DoughertyHjorth1999`), and Kakutani's theorem on the
equivalence of product measures (Section 10, Corollary 1, p. 222 of {cite}`Kakutani1948`) gives a
reduction of square summable difference to $M$, as in the work of Kechris and Sofronidis (pp.
1463–1464 of {cite}`KechrisSofronidis2001`).

That $R_{\mathbb Z}$ and $M$ are bireducible is a known consequence of the spectral theorem (pp.
35–36 of {cite}`Kechris2010`). Ding and Gao asked whether $U$ reduces to $M$ (p. 735 of
{cite}`DingGao2014`), and Thomas asked whether $R_{F_\omega}$ and $M$ are bireducible (Question
8.2, p. 1784 of {cite}`Thomas2015`). {prf:ref}`thm-wang-operators` answers both questions in the
negative. The exposition is by LogicArtificialis.

% formalisation-note

Wang's Lean files specify the
[relations and measurable structures](https://github.com/RayjunWang/Benchmark/blob/1bad77adaa0164b08451e193c76aef83cf4dfc89/Definitions/Def_BenchmarkRelations.lean#L35-L79),
prove the
[shift reductions](https://github.com/RayjunWang/Benchmark/blob/1bad77adaa0164b08451e193c76aef83cf4dfc89/ShiftNullReduction.lean#L24-L35),
and assemble the
[six comparisons](https://github.com/RayjunWang/Benchmark/blob/1bad77adaa0164b08451e193c76aef83cf4dfc89/MainTheorems.lean#L10-L25).
Mathlib defines
[absolute continuity](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Measure/AbsolutelyContinuous.lean#L49-L50).
Tau Ceti defines
[Borel reducibility](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/SetTheory/Descriptive/BorelReducibility.lean#L213-L214).