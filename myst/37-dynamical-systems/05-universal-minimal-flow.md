(sec-umf)=
# The universal minimal flow

Every topological group has a canonical minimal flow that maps onto all
others. Computing it, or deciding whether it is trivial or metrizable, is one
of the central problems of the subject.

:::{prf:definition} Universal minimal flow
:label: def-umf

A minimal $G$-flow $M$ ({prf:ref}`def-minimal`) is *universal* if every
minimal $G$-flow is a factor of $M$.
:::

:::{prf:theorem} Existence and uniqueness
:label: thm-ellis

Every topological group $G$ has a universal minimal flow, and any two
universal minimal flows of $G$ are isomorphic. It is denoted $M(G)$.
:::

:::{prf:proof}
*Existence.* By {prf:ref}`prop-minimal-subflow`, $S(G)$ contains a minimal
subflow $M$. Let $Y$ be a minimal $G$-flow and $y\in Y$. Then $(Y,y)$ is an
ambit, so {prf:ref}`prop-greatest-ambit` gives a $G$-map
$\pi\colon S(G)\to Y$. The image $\pi(M)$ is a subflow of $Y$, so $\pi(M)=Y$
by minimality. Uniqueness is the subtle part; it is given here without proof.
:::

:::{prf:corollary}
:label: cor-umf-in-ambit

Every minimal subflow of the greatest ambit $S(G)$ is isomorphic to $M(G)$.
:::

:::{prf:example}
:label: ex-umf-compact

If $G$ is compact, then $M(G)$ is $G$ acting on itself by left translation.
Indeed, this flow is minimal, and for a minimal $G$-flow $Y$ and $y\in Y$ the
map $g\mapsto gy$ is a $G$-map onto the orbit $Gy$, which is compact and dense,
hence equal to $Y$.
:::

:::{prf:remark} Ellis's problem
:label: rem-ellis-problem

The greatest ambit maps canonically onto the enveloping semigroup
$E(M(G))$ of the universal minimal flow. Ellis's problem asks whether this map is always an isomorphism. It is not: for a nontrivial extremely amenable group ([](#sec-ea)) the universal minimal flow, and hence its
enveloping semigroup, is trivial, while the greatest ambit
is not.
:::

% history

Ellis introduced the universal minimal flow in a note of 1960, under the name of universal
minimal set {cite:p}`Ellis1960`. The groups there are discrete, and the flow is found as a
minimal subset of the Stone–Čech compactification of the group. The note proves existence,
uniqueness, and that the group acts freely on it. The uniqueness rests on the enveloping
semigroup, which Ellis introduced in the same year {cite:p}`Ellis1960Semigroup`.

The argument works for every topological group once the greatest ambit takes the place of the
Stone–Čech compactification. Gutman and Li remark this for the proof in Ellis's lectures of 1969
{cite:p}`Ellis1969`, which also treat discrete groups only, and they describe the later proofs
(Section 1 of {cite}`GutmanLi2013`). Auslander proved uniqueness in a second way, without the
semigroup, by finding a minimal flow whose surjective $G$-maps to itself are all isomorphisms
{cite:p}`Auslander1988`. Uspenskij wrote out the proof by semigroups for topological groups in
an appendix (Section 3 of {cite}`Uspenskij2000`). The short proof of Gutman and Li uses neither
{cite:p}`GutmanLi2013`: it applies to every class of flows that is closed under projective
limits and has universal objects.

In the same lectures Ellis asked whether the greatest ambit is isomorphic to the enveloping
semigroup of the universal minimal flow {cite:p}`Ellis1969`. Pestov observed in 1998 that
extremely amenable groups answer the question in the negative {cite:p}`Pestov1998`; so does the
group of integers, by a theorem that Glasner proved about the same time {cite:p}`Glasner1998`.
{prf:ref}`cor-umf-in-ambit` is stated as in the paper of Kechris, Pestov, and Todorcevic
(Corollary 1.4 of {cite}`KPT2005`).
