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
({prf:ref}`thm-ellis`) is a single point (Section 1(D) of {cite}`KPT2005`).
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

:::{prf:remark} The first examples
:label: rem-herer-christensen

Historically, the first extremely amenable groups were the groups
$L^0(\varphi,\mathbb{R})$ of Herer and Christensen
{cite}`HererChristensen1975`, built from a pathological submeasure $\varphi$.
They have no nontrivial continuous unitary representations; being abelian,
they are amenable, and together the two properties make them extremely
amenable. Natural examples came later: see [](#sec-gromov-milman),
[](#sec-pestov) and [](#sec-kpt), and the monograph {cite}`Pestov2006`.
:::

:::{prf:proposition} Pestov {cite}`Pestov2006,PestovRemarks2002`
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
universal property of $M(G)$ gives the factor map. All three facts are standard
{cite}`Pestov2006,PestovRemarks2002`; the argument for (1) and (3) is that of
Lemma 2.1 of {cite}`LupiniPointwise2026`.
:::

:::{figure} ../../figures/kernel-pattern.svg
:name: fig-kernel-pattern
:figclass: enc-figure
:alt: An exact sequence with extremely amenable kernel N, and a minimal flow X on which G acts through the quotient G/N
:width: 100%

Part (1) of {prf:ref}`prop-ea-normal`. In a minimal $G$-flow $X$, the points fixed by the extremely amenable normal subgroup $N$ form a nonempty, closed and invariant set, hence all of $X$. So $G$ acts through $G/N$, and $M(G)$ is $M(G/N)$. Several other proofs use the same argument; their links name this figure.
:::
