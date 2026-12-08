(sec-benchmarks)=
# Benchmark equivalence relations

The complexity of a classification problem is measured by locating its
equivalence relation among a few benchmark relations, which mark the
*Borel complexity degrees*, the classes of $\sim_B$. This entry collects
the reductions and non-reductions between the benchmarks of the previous
entries. Above $E_0$ the order is not linear, and in general it is far from
understood (Section 15.2 of {cite}`Gao2009`).

:::{figure} ../../figures/benchmarks.svg
:name: fig-benchmarks
:figclass: enc-figure
:alt: The benchmark equivalence relations from id(1) to the universal orbit equivalence relation, with an arrow from each relation to the relations strictly above it: the identity relations, E0, then three branches, E-infinity, =+ and isomorphism of countable graphs; E-l1, E-lp and E-lq; and E1
:width: 100%

The benchmark equivalence relations of {prf:ref}`thm-benchmark-reductions`. An arrow runs from a relation to a relation strictly above it in $\leq_B$; reductions obtained by composing arrows are not drawn. All the relations drawn are Borel except $\cong_{\mathrm{graphs}}$ and $E_{\mathrm{orb}}$. {prf:ref}`prop-benchmark-nonreductions` shows that $E_1$ is not below $E_{\mathrm{orb}}$, and that $E_{\ell^p}$ is not below $\cong_{\mathrm{graphs}}$.
:::

:::{prf:theorem}
:label: thm-benchmark-reductions

Write $\cong_{\mathrm{graphs}}$ for isomorphism of countable graphs and
$E_{\mathrm{orb}}$ for the universal orbit equivalence relation of
{prf:ref}`thm-universal-orbit-er`. Then:

1. $\mathrm{id}(1)<_B\mathrm{id}(2)<_B\cdots<_B\mathrm{id}(\mathbb{N})<_B\mathrm{id}(2^{\mathbb{N}})<_BE_0$;
1. $E_0<_BE_\infty<_B{=^+}<_B{\cong_{\mathrm{graphs}}}<_BE_{\mathrm{orb}}$;
1. $E_0<_BE_1$;
1. $E_0<_BE_{\ell^1}<_BE_{\ell^p}<_BE_{\ell^q}<_BE_{\mathrm{orb}}$ for
   $1<p<q<\infty$.
:::

:::{prf:proof}
(1) is {prf:ref}`cor-e0-successor`, and $E_0<_BE_\infty$ is
{prf:ref}`thm-e-infinity-not-hyperfinite`. By
{prf:ref}`prop-countable-below-jump`, $E_\infty\leq_B{=^+}$; the
reduction is strict since ${=^+}\sim_BE_\infty^+$
(Exercise 8.3.3 of {cite}`Gao2009`) and $E_\infty<_BE_\infty^+$ by
{prf:ref}`thm-jump-increases`. By {prf:ref}`rem-jump-orbit`, ${=^+}$ is
reducible to an orbit equivalence relation of a Borel action of $S_\infty$, hence to
$\cong_{\mathrm{graphs}}$ by {prf:ref}`thm-graphs-complete`; the converse
fails because $\cong_{\mathrm{graphs}}$ is not Borel
({prf:ref}`thm-complete-analytic`), while the preimage of the Borel
relation ${=^+}$ under the product of a Borel map with itself is Borel.
$\cong_{\mathrm{graphs}}$ and $E_{\ell^p}$ are orbit equivalence relations of
Polish group actions ({prf:ref}`def-logic-action` and
{prf:ref}`def-ellp`), so they are below $E_{\mathrm{orb}}$. Since
$E_{\ell^1}\leq_BE_{\mathrm{orb}}$ and $E_{\ell^1}$ is not below
$\cong_{\mathrm{graphs}}$ ({prf:ref}`cor-ellp-not-classifiable`),
$E_{\mathrm{orb}}\not\leq_B{\cong_{\mathrm{graphs}}}$. Since
$\cong_{\mathrm{graphs}}\leq_BE_{\mathrm{orb}}$ is not Borel and $E_{\ell^q}$
is Borel, $E_{\mathrm{orb}}\not\leq_BE_{\ell^q}$. (3): $E_0$ is hyperfinite, hence
hypersmooth, so $E_0\leq_BE_1$ ({prf:ref}`def-e1`). Applied to
$E=E_1$, {prf:ref}`thm-kechris-louveau` gives $E_1\not\leq_BE_0$, since
the other alternative, $E_1\sqsubseteq_BE_1$, holds. (4):
$E_0\leq_BE_{\ell^1}$ by {prf:ref}`prop-e0-below-ellp`, and
$E_{\ell^1}\not\leq_BE_0$ because $E_0\leq_B{\cong_{\mathrm{graphs}}}$ and
$E_{\ell^1}$ is not below $\cong_{\mathrm{graphs}}$
({prf:ref}`cor-ellp-not-classifiable`); the other inequalities are
{prf:ref}`thm-dougherty-hjorth` and the argument above.
:::

:::{prf:proposition}
:label: prop-benchmark-nonreductions

1. $E_1$ is not Borel reducible to any orbit equivalence relation of a Borel
   action of a Polish group, in particular not to $E_{\mathrm{orb}}$ or to any
   other relation of {prf:ref}`thm-benchmark-reductions`
   (Theorem 10.6.1 of {cite}`Gao2009`), {cite}`KechrisLouveau1997`. It is not Borel
   reducible to any countable Borel equivalence relation
   (Theorem 8.1.6 of {cite}`Gao2009`).
1. For $1\leq p<\infty$, $E_{\ell^p}$ is not Borel reducible to
   ${=^+}$, to $E_\infty$ or to $\cong_{\mathrm{graphs}}$.
1. $E_\infty$ is not Borel reducible to $E_1$.
:::

:::{prf:proof}
(2) follows from {prf:ref}`cor-ellp-not-classifiable`, since $E_\infty$
and ${=^+}$ are below $\cong_{\mathrm{graphs}}$, which is the orbit equivalence
relation of the logic action of $S_\infty$. (3) If $E_\infty\leq_BE_1$, then
$E_\infty$ would be hypersmooth ({prf:ref}`def-e1`), hence hyperfinite,
since a countable Borel equivalence relation that is hypersmooth is hyperfinite
(Theorem 8.1.5 of {cite}`Gao2009`); this contradicts
{prf:ref}`thm-e-infinity-not-hyperfinite`.
:::

:::{prf:remark}
:label: rem-roadmap

Many more benchmarks are known, among them the relation $E_{\ell^\infty}$,
to which every $K_\sigma$ equivalence relation is Borel reducible
({prf:ref}`thm-rosendal`) (Theorem 8.4.2 of {cite}`Gao2009`), the relation
$E_{c_0}$, the countable power $E_0^{\mathbb{N}}$ and the measure equivalence
relation $\equiv_m$ ({prf:ref}`prop-pi03-reductions`)
(Section 8.5 of {cite}`Gao2009`), and isometry of Polish metric spaces, which is
Borel bireducible with $E_{\mathrm{orb}}$
({prf:ref}`thm-clemens-gao-kechris`); Gao's roadmap of the Borel reductions
among them is Figure 15.1 of {cite}`Gao2009`. Among countable Borel equivalence relations
alone, $\leq_B$ contains every Borel partial order
({prf:ref}`thm-adams-kechris`) {cite}`AdamsKechris2000`.
:::

:::{prf:remark} Benchmarks in mathematics
:label: rem-benchmarks-in-mathematics

Classification problems from other areas sit at these benchmarks.
Isomorphism of torsion-free abelian groups of rank one is Borel bireducible with
$E_0$ ({prf:ref}`thm-baer-rank-one`), and isomorphism of finitely generated
groups ({prf:ref}`thm-thomas-velickovic`), topological conjugacy of subshifts
of $k^{\mathbb{Z}}$ ({prf:ref}`thm-subshift-dichotomy`), conformal equivalence of
Riemann surfaces ({prf:ref}`thm-riemann-universal`) and arithmetical
equivalence ({prf:ref}`thm-computability-universal`) are Borel bireducible with
$E_\infty$. Between them lie the isomorphism relations of torsion-free abelian
groups of finite rank, which form a strictly increasing sequence
({prf:ref}`thm-thomas-rank`). Isomorphism of countable torsion-free abelian
groups is Borel complete ({prf:ref}`thm-paolini-shelah`), as is isomorphism of
AF algebras ({prf:ref}`thm-af-borel-complete`). Isomorphism of separable
C*-algebras ({prf:ref}`thm-sabok`), homeomorphism of compact metrizable
spaces ({prf:ref}`thm-zielinski-compact-homeomorphism`) and linear isometry of separable Banach
spaces ({prf:ref}`thm-melleray-isometry`) are Borel bireducible with
$E_{\mathrm{orb}}$, while conjugacy of ergodic measure-preserving
transformations is not Borel ({prf:ref}`thm-conjugacy-not-borel`).
:::
