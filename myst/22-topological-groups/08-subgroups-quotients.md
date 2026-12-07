(sec-subgroups-quotients)=
# Subgroups, quotients and homomorphisms

A subgroup of a Polish group is Polish in the relative topology exactly when it
is closed, and the quotient of a Polish group by a closed subgroup is a Polish
space, which is a Polish group when the subgroup is normal. Both facts rest on
the Baire category theorem: two dense $G_\delta$ cosets must meet. Subgroups
that carry a Polish group topology of their own, finer than the relative one,
are a different matter: they are the Polish subgroups, usually called
Polishable, of the entries on Borel complexity ([](#sec-polish-subgroups)).

:::{prf:proposition}
:label: prop-closed-subgroups

Let $G$ be a Polish group and $H$ a subgroup of $G$ with the relative
topology. Then $H$ is Polish if and only if $H$ is $G_\delta$ in $G$, if and
only if $H$ is closed in $G$ (Proposition 2.2.1 of {cite}`Gao2009`; Proposition 1.2.1 of {cite}`BeckerKechris1996`; Exercise 9.6 of {cite}`Kechris1995`).
:::

:::{prf:proof}
A subspace of a Polish space is Polish if and only if it is $G_\delta$
({prf:ref}`thm-gdelta-polish`). If $H$ is $G_\delta$, replace $G$ by the
closure of $H$, a closed subgroup and so a Polish group, in which $H$ is a
dense $G_\delta$. Then every coset of $H$ is a dense $G_\delta$, so by the
Baire category theorem ({prf:ref}`thm-baire-category`) any two cosets
meet, and $H$ is the whole closure (Proposition 1.2.1 of {cite}`BeckerKechris1996`).
:::

:::{prf:corollary}
:label: cor-complete-metric

Let $G$ be a Polish group and $d$ a compatible left-invariant metric on $G$.
Then $D(h,k)=d(h,k)+d(h^{-1},k^{-1})$ is a compatible complete metric on $G$
(Corollary 2.2.2 of {cite}`Gao2009`; Corollary 1.2.2 of {cite}`BeckerKechris1996`).
:::

:::{prf:proof}
By {prf:ref}`prop-completion` the completion of $(G,D)$ is a Polish
group containing $G$ as a dense subgroup, which is Polish and so closed by
{prf:ref}`prop-closed-subgroups`; hence $G$ is the whole completion
(Corollary 2.2.2 of {cite}`Gao2009`).
:::

:::{prf:example}
:label: ex-rationals

The additive group of $\mathbb{Q}$ with its usual topology is not Polish, since
it is a subgroup of $\mathbb{R}$ that is not closed
(Example 2.2.4 of {cite}`Gao2009`).
:::

:::{prf:theorem} Sierpiński
:label: thm-sierpinski

Let $X$ be a Polish space, $Y$ a metrizable space and $\pi\colon X\to Y$ a
continuous open surjection. Then $Y$ is Polish (Theorem 2.2.9 of {cite}`Gao2009`).
:::

:::{prf:theorem}
:label: thm-quotients

Let $G$ be a Polish group and $H$ a closed subgroup of $G$. Then the space $G/H$
of cosets of $H$, with the quotient topology, is a Polish space, and the
projection $G\to G/H$ is continuous and open. If $H$ is normal, then $G/H$ is a
Polish group (Theorem 2.2.10 of {cite}`Gao2009`; Proposition 1.2.3 of {cite}`BeckerKechris1996`).
:::

:::{prf:proof}
If $d$ is a compatible right-invariant metric on $G$, then
$d^*(gH,kH)=\inf\{d(u,v):u\in gH,\ v\in kH\}$ is a compatible metric on $G/H$
(Section 1.2 of {cite}`BeckerKechris1996`). Thus $G/H$ is metrizable, and it is the
image of $G$ by a continuous open map, so it is Polish by
{prf:ref}`thm-sierpinski`.
:::

:::{prf:theorem} Dixmier
:label: thm-dixmier

Let $G$ be a Polish group and $H$ a closed subgroup. There is a Borel map
$s\colon G/H\to G$ such that $s(gH)\in gH$ for every $g\in G$; in particular,
there is a Borel set that meets every coset of $H$ in exactly one point
(Theorem 1.2.4 of {cite}`BeckerKechris1996`).
:::

:::{prf:proposition}
:label: prop-index

Let $G$ be a Polish group and $H$ a closed subgroup. Then the index of $H$ in $G$
is either countable or $2^{\aleph_0}$, and it is countable if and only if $H$
is clopen. An open subgroup of $G$ is clopen, and has countable index. A meagre
subgroup of $G$ has index $2^{\aleph_0}$
(Section 1.2 of {cite}`BeckerKechris1996`; Exercise 2.2.6 of {cite}`Gao2009`).
Becker and Kechris credit the argument for meagre subgroups to Solecki.
:::

:::{prf:proposition}
:label: prop-continuous-image

Let $\varphi\colon G\to H$ be a continuous homomorphism of Polish groups. Then
the induced map $G/\ker\varphi\to H$ is a continuous injection of the Polish
group $G/\ker\varphi$ into $H$, and its range $\varphi(G)$ is a Borel subgroup of
$H$ (Section 1.2 of {cite}`BeckerKechris1996`).
:::

:::{prf:proposition}
:label: prop-extension-dense

Let $G$ and $H$ be Polish groups and $S$ a dense subgroup of $G$. Every
continuous homomorphism from $S$ to $H$ extends uniquely to a continuous
homomorphism from $G$ to $H$ (Section 1.2 of {cite}`BeckerKechris1996`).
:::

:::{prf:proof}
Let $d$ be a compatible left-invariant metric on $H$ and $D$ the complete metric
of {prf:ref}`cor-complete-metric`. If $s_n\in S$ converge to $g\in G$,
the left-invariance of a metric on $G$ shows that $\varphi(s_n)$ is
$D$-Cauchy, and one puts $\varphi(g)=\lim_n\varphi(s_n)$
(Section 1.2 of {cite}`BeckerKechris1996`).
:::
