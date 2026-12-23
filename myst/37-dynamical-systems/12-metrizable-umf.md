(sec-metrizable)=
# Metrizable universal minimal flows

For Polish groups, a metrizable universal minimal flow is always of a very
concrete form: the completion of a homogeneous space by an extremely amenable
subgroup. Conclusions for the other minimal flows of these groups are drawn in
[](#sec-meagre-orbits), which also treats groups with a universal minimal flow that is not metrizable.

:::{prf:definition} Co-precompact subgroups
:label: def-coprecompact

Let $H$ be a closed subgroup of $G$. Equip $G/H$ with the uniformity whose
basic entourages are the sets $\{(gH,vgH) : g\in G,\ v\in V\}$, for $V$ a
neighbourhood of the identity, and let $\widehat{G/H}$ be its completion. The
subgroup $H$ is *co-precompact* if $\widehat{G/H}$ is compact. In that case
the action of $G$ on $G/H$ extends to $\widehat{G/H}$, which becomes a
$G$-flow.
:::

:::{prf:proposition}
:label: prop-coprecompact-ea

If $H\leq G$ is closed, co-precompact, and extremely amenable, then every
minimal subflow of $\widehat{G/H}$ is isomorphic to $M(G)$.
:::

:::{prf:proof}
Let $X$ be a minimal $G$-flow. Since $H$ is extremely amenable
({prf:ref}`def-ea`), it fixes a point $x_0\in X$. The map $gH\mapsto gx_0$ is
well defined and uniformly continuous, so it extends to a $G$-map
$\widehat{G/H}\to X$, which maps every minimal subflow onto $X$. Thus every
minimal subflow of $\widehat{G/H}$ is a universal minimal flow, and
{prf:ref}`thm-ellis` identifies it with $M(G)$.
:::

:::{figure} ../../figures/completion-pattern.svg
:name: fig-completion-pattern
:figclass: enc-figure
:alt: From G to its quotient by H and the completion, and from both onto a minimal flow X
:width: 100%

The argument of {prf:ref}`prop-coprecompact-ea`. The extremely amenable subgroup $H$ fixes a point $x_0$ of a minimal flow $X$. The map $gH\mapsto gx_0$ is uniformly continuous, so it extends to a $G$-map from the completion $\widehat{G/H}$ to $X$. The image of every minimal subflow of $\widehat{G/H}$ is closed and invariant, hence all of $X$. Several other proofs use the same argument; their links name this figure.
:::

:::{prf:example}
:label: ex-lo-coprecompact

Identify $\mathbb{N}$ with $\mathbb{Q}$. Then $H=\mathrm{Aut}(\mathbb{Q},<)$ is
a closed, co-precompact, extremely amenable subgroup of $S_\infty$
({prf:ref}`thm-pestov-ea`), and $\widehat{S_\infty/H}$ is
$\mathrm{LO}(\mathbb{N})$, which is minimal. This recovers
{prf:ref}`thm-glasner-weiss`.
:::

:::{prf:theorem} Universal minimal flows with a $G_\delta$ orbit
:label: thm-mnt

Let $G$ be a Polish group. If $M(G)$ is metrizable and contains a $G_\delta$
orbit $Gx_0$, then the stabiliser $G_{x_0}$ is closed, co-precompact, and
extremely amenable, and $M(G)$ is isomorphic to $\widehat{G/G_{x_0}}$.
:::

:::{prf:theorem} Metrizable universal minimal flows
:label: thm-bymt

Let $G$ be a Polish group with metrizable universal minimal flow. Then $M(G)$
has a comeagre orbit. Consequently, there is a closed, co-precompact,
extremely amenable subgroup $G^*\leq G$ such that
$M(G)\cong\widehat{G/G^*}$.
:::

:::{prf:remark} Closed subgroups of the symmetric group
:label: rem-zucker

For closed subgroups $G$ of $S_\infty$ there is a combinatorial characterisation of when $M(G)$ is metrizable. If it is, then every
minimal $G$-flow has a point with comeagre orbit. The Generic Point
Problem asks whether this holds for every Polish group with metrizable universal
minimal flow, and {prf:ref}`thm-bymt` is its positive solution.
:::

% history

The method of {prf:ref}`prop-coprecompact-ea` is due to Pestov, who introduced it in a paper of
2002 in order to compute the universal minimal flow of $S_\infty$ from the group
$\mathrm{Aut}(\mathbb{Q},<)$, as in {prf:ref}`ex-lo-coprecompact` {cite:p}`PestovRemarks2002`.
The proof given here follows the monograph of 2006 (Theorem 6.2.9 of {cite}`Pestov2006`). Pestov
states the result for the universal equivariant compactification of $G/H$, which is
$\widehat{G/H}$ when $H$ is co-precompact (Lemma 6.3.5 of {cite}`Pestov2006`).

Kechris, Pestov, and Todorcevic began the systematic study of metrizable universal minimal flows,
for automorphism groups of countable structures {cite:p}`KPT2005`, and Nguyen Van Thé extended
their framework to all precompact expansions in 2013 {cite:p}`NguyenVanThe2013`. In 2014 Angel,
Kechris, and Lyons asked whether a Polish group with metrizable universal minimal flow always has
a comeagre orbit in it, the Generic Point Problem (Question 15.2 of
{cite}`AngelKechrisLyons2014`). Melleray, Nguyen Van Thé, and Tsankov proved {prf:ref}`thm-mnt`,
which describes the flow when there is such an orbit {cite:p}`MNT2016`. At the same time, and
independently, Zucker solved the problem for the closed subgroups of $S_\infty$ and
characterised by finite Ramsey degrees when their universal minimal flows are metrizable
{cite:p}`Zucker2016`. Ben Yaacov, Melleray, and Tsankov answered the question for all Polish
groups in 2017 with {prf:ref}`thm-bymt` {cite:p}`BYMT2017`. Zucker then gave a second, direct
proof {cite:p}`Zucker2018`.
