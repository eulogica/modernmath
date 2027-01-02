(sec-benchmarks)=
# Benchmark equivalence relations

The complexity of a classification problem is measured by locating its
equivalence relation among a few benchmark relations, which mark the
*Borel complexity degrees*, the classes of $\sim_B$. This page collects
the reductions and non-reductions between the benchmarks of the previous
pages. Above $E_0$ the order is not linear, and in general it is far from
understood.

:::{figure} ../../figures/benchmarks.svg
:name: fig-benchmarks
:figclass: enc-figure
:alt: The benchmark equivalence relations from id(1) to the universal orbit equivalence relation, with an arrow from each relation to the relations strictly above it: the identity relations, E0, then three branches, E-infinity, =+, and isomorphism of countable graphs; E-l1, E-lp, and E-lq; and E1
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
reduction is strict since ${=^+}\sim_BE_\infty^+$ and $E_\infty<_BE_\infty^+$ by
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
   other relation of {prf:ref}`thm-benchmark-reductions`. It is not Borel
   reducible to any countable Borel equivalence relation.
1. For $1\leq p<\infty$, $E_{\ell^p}$ is not Borel reducible to
   ${=^+}$, to $E_\infty$, or to $\cong_{\mathrm{graphs}}$.
1. $E_\infty$ is not Borel reducible to $E_1$.
:::

:::{prf:proof}
(2) follows from {prf:ref}`cor-ellp-not-classifiable`, since $E_\infty$
and ${=^+}$ are below $\cong_{\mathrm{graphs}}$, which is the orbit equivalence
relation of the logic action of $S_\infty$. (3) If $E_\infty\leq_BE_1$, then
$E_\infty$ would be hypersmooth ({prf:ref}`def-e1`), hence hyperfinite,
since a countable Borel equivalence relation that is hypersmooth is hyperfinite; this contradicts
{prf:ref}`thm-e-infinity-not-hyperfinite`.
:::

:::{prf:remark}
:label: rem-roadmap

Many more benchmarks are known, among them the relation $E_{\ell^\infty}$,
to which every $K_\sigma$ equivalence relation is Borel reducible
({prf:ref}`thm-rosendal`), the relation
$E_{c_0}$, the countable power $E_0^{\mathbb{N}}$, and the measure equivalence
relation $\equiv_m$ ({prf:ref}`prop-pi03-reductions`), and isometry of Polish metric spaces, which is
Borel bireducible with $E_{\mathrm{orb}}$
({prf:ref}`thm-clemens-gao-kechris`). Among countable Borel equivalence relations
alone, $\leq_B$ contains every Borel partial order
({prf:ref}`thm-adams-kechris`).
:::

:::{prf:remark} Benchmarks in mathematics
:label: rem-benchmarks-in-mathematics

Classification problems from other areas sit at these benchmarks.
Isomorphism of torsion-free abelian groups of rank one is Borel bireducible with
$E_0$ ({prf:ref}`thm-baer-rank-one`), and isomorphism of finitely generated
groups ({prf:ref}`thm-thomas-velickovic`), topological conjugacy of subshifts
of $k^{\mathbb{Z}}$ ({prf:ref}`thm-subshift-dichotomy`), conformal equivalence of
Riemann surfaces ({prf:ref}`thm-riemann-universal`), and arithmetical
equivalence ({prf:ref}`thm-computability-universal`) are Borel bireducible with
$E_\infty$. Between them lie the isomorphism relations of torsion-free abelian
groups of finite rank, which form a strictly increasing sequence
({prf:ref}`thm-thomas-rank`). Isomorphism of countable torsion-free abelian
groups is Borel complete ({prf:ref}`thm-paolini-shelah`), as is isomorphism of
AF algebras ({prf:ref}`thm-af-borel-complete`). Isomorphism of separable
C*-algebras ({prf:ref}`thm-sabok`), homeomorphism of compact metrizable
spaces ({prf:ref}`thm-zielinski-compact-homeomorphism`), and linear isometry of separable Banach
spaces ({prf:ref}`thm-melleray-isometry`) are Borel bireducible with
$E_{\mathrm{orb}}$, while conjugacy of ergodic measure-preserving
transformations is not Borel ({prf:ref}`thm-conjugacy-not-borel`).
:::

% history

The first benchmarks came from two dichotomies. Silver proved in 1980 that a coanalytic
equivalence relation has either countably many classes or at least as many as
$\mathrm{id}(2^{\mathbb{N}})$ {cite:p}`Silver1980`, and Harrington, Kechris, and Louveau proved in
1990 that $E_0$ is reducible to every Borel equivalence relation that is not smooth
{cite:p}`HKL1990`. In the meantime Friedman and Stanley had introduced the jump and compared
classes of countable structures, among which isomorphism of countable graphs is the most
complicated {cite:p}`FriedmanStanley1989`. The universal countable relation $E_\infty$ and the
theorem that a countable hypersmooth relation is hyperfinite, used in
{prf:ref}`prop-benchmark-nonreductions`, are from the paper of Dougherty, Jackson, and Kechris of
1994 {cite:p}`DJK1994`. The relation $E_{\mathrm{orb}}$ is due to Becker and Kechris
{cite:p}`BeckerKechris1996`.

Kechris proved in 1992 that $E_1$ is not reducible to a countable Borel equivalence relation; the
paper says that this had been known in some form in ergodic theory, and that Jackson and Louveau
had proved it independently, by Baire category (p. 287 of {cite}`Kechris1992`). That $E_1$ is not
reducible to an orbit equivalence relation is a theorem of Kechris and Louveau of 1997
{cite:p}`KechrisLouveau1997`; see also Theorem 10.6.1 of {cite}`Gao2009`. Dougherty and Hjorth
proved in 1999 that the relations $E_{\ell^p}$ increase strictly with $p$
{cite:p}`DoughertyHjorth1999`. Their position relative to isomorphism of countable structures is
an application of Hjorth's theory of turbulence {cite:p}`Hjorth2000`. Rosendal showed that
$E_{\ell^\infty}$ is the most complicated $K_\sigma$ equivalence relation {cite:p}`Rosendal2005`.

Louveau and Veličković showed in 1994 that the order $\leq_B$ is complicated, by embedding in it
the inclusion of sets of natural numbers modulo finite sets {cite:p}`LouveauVelickovic1994`.
Adams and Kechris showed in 2000, by the ergodic theory of linear algebraic groups, that the
countable Borel equivalence relations alone are already as complicated as the inclusion of Borel
sets of reals {cite:p}`AdamsKechris2000`.

The text gathers results that are proved on earlier pages, where their history is told. The choice
of the benchmarks is close to that of Gao, whose book ends with a chapter on them. The remark that
the order is not linear above $E_0$ and is far from understood is made there (Section 15.2 of
{cite}`Gao2009`), with a roadmap of the Borel reductions known at the time (Figure 15.1 of
{cite}`Gao2009`).