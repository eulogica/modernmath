(sec-ea)=
# Extreme amenability

The simplest possible universal minimal flow is a single point. Groups with
this property are far from locally compact, and they arise from concentration
of measure and from structural Ramsey theory.

:::{prf:definition} Extremely amenable group
:label: def-ea

A topological group $G$ is *extremely amenable* if every $G$-flow has a fixed
point, that is, a point $x$ with $gx=x$ for all $g\in G$. This is also called
the *fixed point on compacta property*.
:::

:::{prf:proposition}
:label: prop-ea-trivial-umf

A topological group $G$ is extremely amenable if and only if $M(G)$
({prf:ref}`thm-ellis`) is a single point.
:::

:::{prf:proof}
If $G$ is extremely amenable, a fixed point of $M(G)$ is a subflow, so $M(G)$
is a point by minimality. Conversely, if $M(G)$ is a point, let $X$ be a
$G$-flow. By {prf:ref}`prop-minimal-subflow` it contains a minimal subflow
$Y$, which is a factor of $M(G)$ and hence a single fixed point.
:::

:::{prf:remark}
:label: rem-ea-amenable

A topological group is *amenable* if every $G$-flow carries a $G$-invariant
regular Borel probability measure. Extremely amenable groups are amenable: the
Dirac measure at a fixed point is invariant.
:::

:::{prf:remark} Groups of measurable functions
:label: rem-herer-christensen

Extremely amenable groups arise as groups
$L^0(\varphi,\mathbb{R})$ of measurable functions built from a pathological submeasure $\varphi$.
They have no nontrivial continuous unitary representations; being abelian,
they are amenable, and together the two properties make them extremely
amenable. Other examples are
in [](#sec-gromov-milman),
[](#sec-pestov), and [](#sec-kpt).
:::

:::{prf:proposition} Extremely amenable normal subgroups
:label: prop-ea-normal

Let $G$ be a Hausdorff topological group.

1. If $N$ is a closed extremely amenable normal subgroup of $G$, then $N$ acts
   trivially on every minimal $G$-flow, and $M(G)$ is $M(G/N)$ with $G$ acting
   through the quotient map. In particular, if $G/N$ is compact, then $M(G)$ is
   $G/N$ with $G$ acting by left translation.
2. If $G$ is a dense subgroup of a compact group $Q$, with the induced
   topology, then $M(G)$ is $Q$ with $G$ acting by left translation.
3. If $\iota\colon G\to Q$ is a continuous homomorphism with dense image in a
   compact group $Q$, then left translation through $\iota$ makes $Q$ a minimal
   $G$-flow, and there is a factor map $M(G)\to Q$.
:::

:::{prf:proof}
(1) In a minimal $G$-flow $X$, the set of $N$-fixed points is nonempty by
extreme amenability, closed, and $G$-invariant because $N$ is normal, so it
is all of $X$. The action of $G$ therefore factors through $G/N$, and the
factored action is continuous because the quotient map $G\to G/N$ is open.
Thus minimal $G$-flows and minimal $G/N$-flows are the same. When $G/N$ is
compact, its universal minimal flow is $G/N$ itself
({prf:ref}`ex-umf-compact`). (2) The right uniform structure of $G$ is the one
induced by the unique uniform structure of $Q$, so every bounded right uniformly
continuous function on $G$ extends uniquely to a continuous function on $Q$.
Hence $S(G)=Q$, which is a minimal $G$-flow because $G$ is dense, and
{prf:ref}`cor-umf-in-ambit` gives $M(G)=Q$. (3) Every $G$-orbit in $Q$ is
dense because $\iota(G)$ is dense, so $Q$ is a minimal $G$-flow, and the
universal property of $M(G)$ gives the factor map.
:::

:::{figure} ../../figures/kernel-pattern.svg
:name: fig-kernel-pattern
:figclass: enc-figure
:alt: An exact sequence with extremely amenable kernel N, and a minimal flow X on which G acts through the quotient G/N
:width: 100%

Part (1) of {prf:ref}`prop-ea-normal`. In a minimal $G$-flow $X$, the points fixed by the extremely amenable normal subgroup $N$ form a nonempty, closed, and invariant set, hence all of $X$. So $G$ acts through $G/N$, and $M(G)$ is $M(G/N)$. Several other proofs use the same argument; their links name this figure.
:::

% history

The fixed point property of {prf:ref}`def-ea` was first studied for semigroups, in papers of
Granirer of 1965 {cite:p}`Granirer1965` and of Mitchell of 1966 {cite:p}`Mitchell1966`. Mitchell
spoke of common fixed points on compacta. The name “extremely amenable” is Granirer's: a group
is amenable when every affine action on a compact convex set has a fixed point, and here the
convexity is dropped. Granirer's second paper, of 1967, asked which topological groups have the
property, and excluded the locally compact abelian groups other than the trivial one
{cite:p}`Granirer1967`. Mitchell observed in 1970 that no nontrivial example was known, and
asked whether there is one {cite:p}`Mitchell1970`.

The first examples were found by Herer and Christensen in 1975, in a paper on submeasures that
arose from a problem of Maharam in measure theory {cite:p}`HererChristensen1975`. They are the
groups of {prf:ref}`rem-herer-christensen`, and the fixed point is obtained from the absence of
unitary representations (Theorem 4 of {cite}`HererChristensen1975`). The unitary group of a
Hilbert space followed in 1983 ([](#sec-gromov-milman)), and the automorphism group of the
ordered rational numbers in 1998 ([](#sec-pestov)). Pestov's monograph describes the early
history (Remarks 2.1.12 of {cite}`Pestov2006`).

{prf:ref}`prop-ea-trivial-umf` is stated by Kechris, Pestov, and Todorcevic (Section 1(D) of
{cite}`KPT2005`). The facts in {prf:ref}`prop-ea-normal` come from the work of Pestov
{cite:p}`PestovRemarks2002, Pestov2006`, where part (2) is an example (Example 6.1.8 of
{cite}`Pestov2006`). The proofs of parts (1) and (3) are those of a preprint of Lupini, which
has not been refereed (Lemma 2.1 of {cite}`LupiniPointwise2026`).
