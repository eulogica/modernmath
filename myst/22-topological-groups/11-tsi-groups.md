(sec-tsi)=
# TSI groups

A Polish group is TSI when it admits a compatible metric invariant under both left and right
translations. These are the Polish groups with a neighbourhood basis of the identity invariant
under conjugation, and such a metric is automatically complete. Abelian and compact Polish
groups are TSI; $\mathrm{SL}(2,\mathbb{R})$ is not. Graev's metrics on free groups give a
surjectively universal TSI group.

:::{prf:definition} TSI group
:label: def-tsi

A metric $d$ on a group $G$ is *two-sided invariant* if
$d(g_1hg_2,g_1kg_2)=d(h,k)$ for all $g_1,g_2,h,k\in G$. A Polish group is *TSI* if it admits a
compatible two-sided invariant metric. Elsewhere such groups are called *invariantly metrizable*.
:::

:::{prf:lemma}
:label: lem-invariant-metrics

Let $d$ be a left-invariant metric on a group $G$. The following are
equivalent.

1. $d$ is right-invariant.
1. $d(g^{-1},h^{-1})=d(g,h)$ for all $g,h\in G$.
1. $d(fgf^{-1},fhf^{-1})=d(g,h)$ for all $f,g,h\in G$.

A metric $d$ on $G$ is two-sided invariant if and only if
$d(h_1h_2,k_1k_2)\leq d(h_1,k_1)+d(h_2,k_2)$ for all $h_1,h_2,k_1,k_2\in G$.
:::

:::{prf:proof}
If $d$ is right-invariant, then
$d(g^{-1},h^{-1})=d(g^{-1}g,h^{-1}g)=d(1_G,h^{-1}g)=d(h,g)$. If $d$ is invariant
under inversion, then $d(fgf^{-1},fhf^{-1})=d(gf^{-1},hf^{-1})=d(fg^{-1},fh^{-1})
=d(g^{-1},h^{-1})=d(g,h)$. If $d$ is invariant under conjugation, then
$d(gf,hf)=d(f(gf)f^{-1},f(hf)f^{-1})=d(fg,fh)=d(g,h)$.
:::

:::{prf:theorem} Existence and completeness of two-sided invariant metrics
:label: thm-klee

A metrizable group $G$ admits a compatible two-sided invariant metric if and
only if the identity has a countable neighbourhood basis $\{V_n\}$ with
$gV_ng^{-1}=V_n$ for all $g\in G$ and all $n$. If $G$ is Polish, every compatible two-sided
invariant metric on $G$ is complete.
:::

:::{prf:proof}
For the second statement, let $d$ be a compatible two-sided invariant metric.
Then $d(x,y)=d(x^{-1},y^{-1})$ by {prf:ref}`lem-invariant-metrics`, so the
metric $D=d+d\circ(\text{inversion})$ of {prf:ref}`prop-completion` is
$2d$, and the completion of $(G,d)$ is a Polish group in which $G$ is a dense
subgroup that is Polish in the relative topology. By {prf:ref}`prop-closed-subgroups`, $G$ is the whole
completion, so $d$ is complete.
:::

:::{prf:proposition}
:label: prop-tsi-examples

Every abelian Polish group and every compact metrizable group is TSI. The group $\mathrm{SL}(2,\mathbb{R})$ is not TSI; it is locally compact, so locally compact
Polish groups need not be TSI.
:::

:::{prf:proposition}
:label: prop-tsi-closure

Closed subgroups of TSI Polish groups, and quotients of TSI Polish groups by
closed normal subgroups, are TSI.
:::

:::{prf:theorem} Graev metrics
:label: thm-graev

Let $(X,d)$ be a metric space and $F(X)$ the free group on $X$. The Graev metric
$\delta$ on $F(X)$ is a two-sided invariant metric extending $d$, $F(X)$ is a
topological group in the topology of $\delta$, and $F(X)$ is separable if $X$
is. For the free group on the Baire space
$\mathbb{N}^{\mathbb{N}}$ with its usual ultrametric, the completion is a Polish
group, the *Graev metric group*, which is surjectively universal for the
TSI Polish groups.
:::

:::{prf:theorem} TSI non-Archimedean groups
:label: thm-gao-xuan

For a topological group $G$ the following are equivalent.

1. $G$ is a TSI non-Archimedean Polish group.
1. $G$ is isomorphic to a closed subgroup of a product $\prod_n\Gamma_n$ of
   countable discrete groups.
1. $G$ is isomorphic to the inverse limit of an inverse sequence
   $\Gamma_0\leftarrow\Gamma_1\leftarrow\cdots$ of countable discrete groups.
1. $G$ is Polish and admits a compatible two-sided invariant ultrametric.

:::

:::{prf:proof}
If $G$ is TSI and non-Archimedean, {prf:ref}`thm-klee` gives a basis of
conjugation-invariant neighbourhoods of the identity, and the subgroups they
generate form a basis of open normal subgroups $V_n$. Each $G/V_n$ is countable
and discrete, and $g\mapsto(gV_n)_n$ embeds $G$ as a closed subgroup of
$\prod_nG/V_n$. On such a product, $d(f,g)=2^{-k}$, with $k$ least such that
$f(k)\neq g(k)$, is a two-sided invariant ultrametric.
:::

:::{prf:proposition}
:label: prop-transitive-tsi

A transitive closed subgroup of $S_\infty$ is TSI if and only if it is countable,
and then it is discrete.
:::

:::{prf:theorem} Universal TSI non-Archimedean groups
:label: thm-tsi-non-archimedean-universal

There is no universal TSI non-Archimedean Polish group, but there is a
surjectively universal one. There are
both a universal and a surjectively universal compact non-Archimedean Polish
group.
:::

% history

Van Dantzig proved in 1932, for groups with a countable basis, that a two-sided invariant metric
exists if and only if $y_ix_iy_i^{-1}\to1$ whenever $x_i\to1$, and noted that commutative and
compact groups have this property {cite:p}`VanDantzig1932`. The form of {prf:ref}`thm-klee`,
with neighbourhoods that are invariant under conjugation, and the completeness of the metric are
due to Klee {cite:p}`Klee1952`, who refers to the work of van Dantzig, Birkhoff, and Kakutani,
and answered with the second result a question of Banach on linear metric spaces.

Graev extended a metric on a set to a two-sided invariant metric on the free group in 1948
{cite:p}`Graev1948`, on the basis of the earlier work of Markoff on free topological groups
({cite}`Markoff1945`; Section 2.6 of {cite}`Gao2009`). Shakhmatov, Pelant, and Watson proved in
1995 that there is a surjectively universal group for the Polish groups with a two-sided
invariant metric {cite:p}`ShakhmatovPelantWatson1995`. The version for the free group on the
Baire space is that of Gao (Theorem 2.6.8 of {cite}`Gao2009`), who credits the result to them.

The description of the non-Archimedean groups in {prf:ref}`thm-gao-xuan` is a theorem of Gao and
Xuan {cite:p}`GaoXuan2014`. They note that Megrelishvili and Shlossberg found it independently
{cite:p}`MegrelishviliShlossberg2013`, and that a part of it was in an article of Hjorth and
Kechris of 1997 {cite:p}`HjorthKechris1997`. Gao and Xuan also proved the results on universal
groups in {prf:ref}`thm-tsi-non-archimedean-universal`. The absence of a universal group follows
from a theorem of Camm of 1953 on simple groups with two generators {cite:p}`Camm1953`. The
statements on compact groups are recorded in the same paper without a claim to novelty.

The name TSI is used in the paper of Gao and Xuan. Hjorth speaks of invariantly metrizable
groups (Section 7.2 of {cite}`Hjorth2000`). That compact metrizable groups are TSI is also in
the book of Kechris (Section 9.A of {cite}`Kechris1995`), and the proof of the completeness of
the metric follows Becker and Kechris (Corollary 1.2.2 of {cite}`BeckerKechris1996`).
