(sec-borel-degrees-of-quadrant-shifts)=
# Borel degrees of quadrant shifts

For quadrant shifts in at least two dimensions, enlarging the alphabet from two letters to countably many increases the Borel degree of the common-future relation. Passing to Cantor space as alphabet increases it again. Adding one direction of translation suffices to encode all these alphabets in binary.

Write $B_d=S_d(2)$, $I_d=S_d(\mathbb N)$ and $C_d=S_d(2^{\mathbb N})$ as in {prf:ref}`def-quadrant-common-future`. Thus $I_d$ uses the discrete alphabet of natural numbers. The order and strict order are those of {prf:ref}`def-borel-reduction`.

:::{prf:theorem} Alphabet and dimension
:label: thm-quadrant-shift-hierarchy

For every $d\geq2$,
$$
 B_d<_B I_d<_B C_d\leq_B B_{d+1}.
$$
Moreover, if a Borel map $f$ sends $C_d$-related pairs to $I_d$-related pairs, there are a topological embedding $\eta$ reducing $E_1$ to $C_d$ and a single $a\in\mathbb N^d$ such that $T^a f(\eta(r))$ is independent of $r$.
:::

For the first two forward reductions apply an injection of alphabets at each site, using a Borel injection for the second. For the reverse direction the last assertion explains why no reduction of $C_d$ to $I_d$ can exist. Take two constant sequences with distinct values in $2^{\mathbb N}$. They are $E_1$-inequivalent, whereas their images under $f\eta$ have a common future. The harder inputs are the construction of this embedded copy, the exclusion of a binary coding in the same dimension for $I_d$, and the binary coding in the next dimension for $C_d$.

:::{prf:definition} Residual arrays
:label: def-residual-quadrant-array

Write $R_D$ for $B_D$ restricted to free arrays $x$ satisfying the following condition. For each $c\in\mathbb Z^D$ with both a positive and a negative entry, and each nonzero $h\in\mathbb Z^D$ with $c\cdot h=0$, there exists $m\in\mathbb Z$ such that for every $n\in\mathbb N$ there is $u\in\mathbb N^D$ with
$$
 \min_i u_i\geq n,\qquad c\cdot u=m,\qquad x(u+h^+)\ne x(u+h^-).
$$
Here $h^+$ and $h^-$ are the coordinatewise positive and negative parts, so $h=h^+-h^-$. All quantifiers are countable, making this a Borel restriction.
:::

The order of quantifiers matters. The affine level $m$ may depend on the displacement, but the disagreements must persist arbitrarily far out on that one level.

:::{prf:theorem} Decomposition of the binary degree
:label: thm-quadrant-residual-decomposition

For $d\geq2$ and $D=d+1$, writing $\sqcup$ for disjoint sum and $\times$ for coordinatewise product, one has
$$
 B_D\sim_B C_d\sqcup R_D,\qquad I_d\not\leq_B R_D,\qquad
 B_d\times E_1\leq_B R_D<_B B_D .
$$
Also $C_d\times E_1\leq_B B_D$ and $C_2\times E_1\sim_B C_2$.
:::

:::{prf:corollary} The remaining comparison
:label: cor-residual-quadrant-comparison

For $d\geq2$, $B_d<_B B_{d+1}$ and $I_d<_B B_{d+1}$. Moreover $C_d<_B B_{d+1}$ holds if and only if $C_d$ and $R_{d+1}$ are Borel incomparable.
:::

:::{prf:proof}
The first two strict inequalities follow by transitivity from {prf:ref}`thm-quadrant-shift-hierarchy`. Since $I_d\leq_B C_d$ but $I_d\not\leq_B R_{d+1}$, the direction $C_d\leq_B R_{d+1}$ is impossible. By {prf:ref}`thm-quadrant-residual-decomposition`, $B_{d+1}\leq_B C_d$ implies $R_{d+1}\leq_B C_d$. Conversely, given the latter reduction, map both summands into $C_d$ and prepend a constant summand bit to every letter. A shift preserves the bit, so the two images cannot have a common future across summands. This reduces the sum to $C_d$.
:::

:::{prf:definition} Bernoulli jump
:label: def-quadrant-bernoulli-jump

For a Borel equivalence relation $E$ on $X$ and a countable abelian group $H$, its *Bernoulli jump* $E^{[H]}$ on $X^H$ relates $x,y$ if some $c\in H$ satisfies $x(g+c)\mathrel E y(g)$ for every $g\in H$.
:::

:::{prf:theorem} Comparisons with benchmark relations
:label: thm-quadrant-benchmarks

Let $R$ be the planar relation of {prf:ref}`thm-planar-antidiagonal-shifts`, one of $I_d,C_d$ for $d\geq2$, or $B_d$ for $d\geq3$. Each of these shifts may also be restricted to its free part. Then $E_1<_B R$, and $R$ is Borel incomparable with each of $E_0^{\mathbb N}$ and $E_1^{\mathbb N}$.

For any $d\geq2$ commuting Borel selfmaps of a standard Borel space their common-future relation lies strictly below each of $E_1^{[\mathbb Z^{d-1}]}$, $E_1^+$ and bounded difference on real sequences. In dimension three one also has $B_3<_B E_1^{[\mathbb Z]}$.
:::

One direction of both incomparabilities has a short explanation. For the array spaces, each equality of translates defines a closed set of pairs. Their union is therefore $F_\sigma$, also in the relative topology of the free part, which is a countable intersection of open sets. By {prf:ref}`thm-e0-power-not-sigma3`, $E_0^{\mathbb N}$ cannot reduce to such a relation. Neither can $E_1^{\mathbb N}$, since replacing each bit by the corresponding constant Cantor sequence reduces $E_0$ to $E_1$ and the reduction works in each coordinate.

% history

The comparison manuscript and Lean files in Wang's 2026 repository {cite:p}`WangAboveE12026` give
the hierarchy, residual decomposition, and benchmark comparisons. They are also Theorems 1.4, 1.5,
and 1.6 of Wang's preprint of 1 December 2026 (pp. 2–3 of {cite}`Wang2026`). Neither work has been
refereed. Both attribute the reduction of $C_d$ to $B_{d+1}$ to Schneider, whose preprint contains
it (Lemmas 10.9 and 10.10, pp. 69–71 of {cite}`Schneider2026`). Both leave open whether this
particular bound is strict (p. 3 of {cite}`Wang2026`).

Clemens and Coskey define the jump $E^{[\Gamma]}$ for every countable group $\Gamma$ (Definition
1.2, p. 2250015-2 of {cite}`ClemensCoskey2022`). Exposition by LogicArtificialis.

% formalisation-note

The Lean statements cover the
[shift hierarchy](https://github.com/RayjunWang/AboveE1/blob/debc5542529c921213e2445eb5dd9cf26d687148/Solutions/ComparisonFullShift.lean#L9-L21),
[residual decomposition](https://github.com/RayjunWang/AboveE1/blob/debc5542529c921213e2445eb5dd9cf26d687148/Solutions/ComparisonFinalBenchmarks.lean#L8-L16)
and
[benchmark comparisons](https://github.com/RayjunWang/AboveE1/blob/debc5542529c921213e2445eb5dd9cf26d687148/Solutions/ComparisonFinalBenchmarks.lean#L18-L29).
A
[further comparison theorem](https://github.com/RayjunWang/AboveE1/blob/debc5542529c921213e2445eb5dd9cf26d687148/Solutions/ComparisonOtherBenchmarks.lean#L113-L125)
includes equivalence modulo null sequences and summable symmetric difference. Mathlib supplies
[standard Borel products](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Constructions/Polish/Basic.lean#L155-L158).
Tau Ceti treats
[Borel reductions of equivalence relations](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/SetTheory/Descriptive/BorelReducibility.lean#L213-L219)
and their
[composition](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/SetTheory/Descriptive/BorelReducibility.lean#L240).