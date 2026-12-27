(sec-glasner-weiss)=
# The universal minimal flow of $S_\infty$

The group of all permutations of the integers has a metrizable, explicitly
described universal minimal flow: the space of linear orders.

:::{prf:definition} The flow of linear orders
:label: def-lo

Let $S_\infty$ be the group of all permutations of $\mathbb{N}$, with the
topology of pointwise convergence. Let $\mathrm{LO}(\mathbb{N})$ be the set of
linear orders on $\mathbb{N}$, viewed as a closed, hence compact, subset of
$\{0,1\}^{\mathbb{N}\times\mathbb{N}}$. The group $S_\infty$ acts on
$\mathrm{LO}(\mathbb{N})$ by transporting orders: $a\mathrel{(g\cdot{<})}b$ if
and only if $g^{-1}(a)<g^{-1}(b)$. This makes $\mathrm{LO}(\mathbb{N})$ an
$S_\infty$-flow. For a group $G$, the left orders of $G$, the linear orders of
the set $G$ invariant under left multiplication, form the space
$\mathrm{LO}(G)$; see also {prf:ref}`def-space-of-orders`.
:::

:::{figure} ../../figures/transported-order.svg
:name: fig-transported-order
:figclass: enc-figure
:alt: A linear order on the numbers 1 to 6, listed from least to greatest, and the order transported by a permutation g, which lists g(a) where the first order lists a
:width: 100%

{prf:ref}`def-lo`: a linear order $<$ on $\mathbb{N}$, restricted to $\{1,\dots,6\}$ and listed from least to greatest, a permutation $g\in S_\infty$ that permutes $\{1,\dots,6\}$ and fixes every other number, and the transported order $g\cdot{<}$. Since $a\mathrel{(g\cdot{<})}b$ if and only if $g^{-1}(a)<g^{-1}(b)$, the order $g\cdot{<}$ lists $g(a)$ where $<$ lists $a$.
:::

:::{prf:theorem} Universality of the flow of linear orders
:label: thm-glasner-weiss

The universal minimal flow of $S_\infty$ is $\mathrm{LO}(\mathbb{N})$.
:::

:::{prf:remark}
:label: rem-glasner-weiss

This flow is uniquely ergodic. A short proof derives the theorem from
extreme amenability of $\mathrm{Aut}(\mathbb{Q},<)$; see
{prf:ref}`ex-lo-coprecompact`.
:::

% history

Pestov proved in 1998 that $S_\infty$ is not extremely amenable, and in fact that it acts
effectively on its universal minimal flow (Theorem 6.5 of {cite}`Pestov1998`). This settled in
the negative the second part of a question of Furstenberg, whose first part concerned the
unitary group (Remark 2.4.3 of {cite}`Pestov2006`). Pestov and Kechris then asked for explicit
minimal flows of $S_\infty$.

Glasner and Weiss answered in 2002 with a description of the universal minimal flow itself
{cite:p}`GlasnerWeiss2002`. They present it as a symbolic system on pairs of distinct integers,
show that it is the space of linear orders, describe all its symbolic factors, and prove that it
is uniquely ergodic (Theorem 8.1 of {cite}`GlasnerWeiss2002`); hence every minimal
$S_\infty$-flow is uniquely ergodic. Glasner gave a short account of the result at the Prague
symposium of 2001 {cite:p}`Glasner2002Orders`.

The shorter proof from the extreme amenability of $\mathrm{Aut}(\mathbb{Q},<)$ is due to Pestov
{cite:p}`PestovRemarks2002`, and is repeated in the monograph of 2006 (Section 6.3 of
{cite}`Pestov2006`), where it is remarked that it applies to the permutation group of any
infinite set. It is one of the models for the theory of Kechris, Pestov, and Todorcevic
{cite:p}`KPT2005`, which computes the universal minimal flows of many automorphism groups as
spaces of linear orders ([](#sec-kpt)).
