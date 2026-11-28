(sec-tsi)=
# TSI groups

A Polish group is TSI when it admits a compatible metric invariant under both
left and right translations. Klee characterised these groups by the existence
of a neighbourhood basis of the identity invariant under conjugation, and
showed that such a metric is automatically complete. Abelian and compact
Polish groups are TSI; $\mathrm{SL}(2,\mathbb{R})$ is not. Graev's metrics on
free groups give a surjectively universal TSI group.

:::{prf:definition} TSI group
:label: def-tsi

A metric $d$ on a group $G$ is *two-sided invariant* if
$d(g_1hg_2,g_1kg_2)=d(h,k)$ for all $g_1,g_2,h,k\in G$
(Section 2.1 of {cite}`Gao2009`). A Polish group is *TSI* if it admits a
compatible two-sided invariant metric (Section 1 of {cite}`GaoXuan2014`). Hjorth
calls such groups *invariantly metrizable*
(Definition 7.1 and Section 7.2 of {cite}`Hjorth2000`).
:::

:::{prf:lemma}
:label: lem-invariant-metrics

Let $d$ be a left-invariant metric on a group $G$. The following are
equivalent ((1.2) of {cite}`Klee1952`).

1. $d$ is right-invariant.
1. $d(g^{-1},h^{-1})=d(g,h)$ for all $g,h\in G$.
1. $d(fgf^{-1},fhf^{-1})=d(g,h)$ for all $f,g,h\in G$.

A metric $d$ on $G$ is two-sided invariant if and only if
$d(h_1h_2,k_1k_2)\leq d(h_1,k_1)+d(h_2,k_2)$ for all $h_1,h_2,k_1,k_2\in G$
((1.3) of {cite}`Klee1952`; Exercise 2.1.6 of {cite}`Gao2009`).
:::

:::{prf:proof}
If $d$ is right-invariant, then
$d(g^{-1},h^{-1})=d(g^{-1}g,h^{-1}g)=d(1_G,h^{-1}g)=d(h,g)$. If $d$ is invariant
under inversion, then $d(fgf^{-1},fhf^{-1})=d(gf^{-1},hf^{-1})=d(fg^{-1},fh^{-1})
=d(g^{-1},h^{-1})=d(g,h)$. If $d$ is invariant under conjugation, then
$d(gf,hf)=d(f(gf)f^{-1},f(hf)f^{-1})=d(fg,fh)=d(g,h)$ ((1.2) of {cite}`Klee1952`).
:::

:::{prf:theorem} Klee
:label: thm-klee

A metrizable group $G$ admits a compatible two-sided invariant metric if and
only if the identity has a countable neighbourhood basis $\{V_n\}$ with
$gV_ng^{-1}=V_n$ for all $g\in G$ and all $n$ ((1.5) of {cite}`Klee1952`; Theorem 2.3 of {cite}`GaoXuan2014`; Exercise 2.1.4 of {cite}`Gao2009`; Theorem 7.3 of {cite}`Hjorth2000`). If $G$ is Polish, every compatible two-sided
invariant metric on $G$ is complete ((2.3) and (2.4) of {cite}`Klee1952`; Corollary 1.2.2 of {cite}`BeckerKechris1996`; Lemma 7.4 of {cite}`Hjorth2000`).
:::

:::{prf:proof}
For the second statement, let $d$ be a compatible two-sided invariant metric.
Then $d(x,y)=d(x^{-1},y^{-1})$ by {prf:ref}`lem-invariant-metrics`, so the
metric $D=d+d\circ(\text{inversion})$ of {prf:ref}`prop-completion` is
$2d$, and the completion of $(G,d)$ is a Polish group in which $G$ is a dense
subgroup that is Polish in the relative topology. By {prf:ref}`prop-closed-subgroups`, $G$ is the whole
completion, so $d$ is complete (Corollary 1.2.2 of {cite}`BeckerKechris1996`; (2.3) of {cite}`Klee1952`).
:::

:::{prf:proposition}
:label: prop-tsi-examples

Every abelian Polish group and every compact metrizable group is TSI
(Section 9.A of {cite}`Kechris1995`; (2.4) of {cite}`Klee1952`; Exercise 2.1.5 of {cite}`Gao2009`). The group $\mathrm{SL}(2,\mathbb{R})$ is not TSI
(Exercise 2.1.9 of {cite}`Gao2009`); it is locally compact, so locally compact
Polish groups need not be TSI (Section 1 of {cite}`GaoXuan2014`).
:::

:::{prf:proposition}
:label: prop-tsi-closure

Closed subgroups of TSI Polish groups, and quotients of TSI Polish groups by
closed normal subgroups, are TSI (Section 2 of {cite}`GaoXuan2014`; Exercise 2.2.8 of {cite}`Gao2009`).
:::

:::{prf:theorem} Graev
:label: thm-graev

Let $(X,d)$ be a metric space and $F(X)$ the free group on $X$. The Graev metric
$\delta$ on $F(X)$ is a two-sided invariant metric extending $d$, $F(X)$ is a
topological group in the topology of $\delta$, and $F(X)$ is separable if $X$
is (Theorem 2.6.6 of {cite}`Gao2009`). For the free group on the Baire space
$\mathbb{N}^{\mathbb{N}}$ with its usual ultrametric, the completion is a Polish
group, the *Graev metric group*, which is surjectively universal for the
TSI Polish groups (Definition 2.6.7 and Theorem 2.6.8 of {cite}`Gao2009`). Gao
attributes this universality to Shakhmatov, Pelant and Watson
(Section 2.6 of {cite}`Gao2009`).
:::

:::{prf:theorem} Gao–Xuan
:label: thm-gao-xuan

For a topological group $G$ the following are equivalent
(Theorem 1.1 of {cite}`GaoXuan2014`).

1. $G$ is a TSI non-Archimedean Polish group.
1. $G$ is isomorphic to a closed subgroup of a product $\prod_n\Gamma_n$ of
   countable discrete groups.
1. $G$ is isomorphic to the inverse limit of an inverse sequence
   $\Gamma_0\leftarrow\Gamma_1\leftarrow\cdots$ of countable discrete groups.
1. $G$ is Polish and admits a compatible two-sided invariant ultrametric.

Gao and Xuan note that Megrelishvili and Shlossberg obtained the theorem
independently.
:::

:::{prf:proof}
If $G$ is TSI and non-Archimedean, {prf:ref}`thm-klee` gives a basis of
conjugation-invariant neighbourhoods of the identity, and the subgroups they
generate form a basis of open normal subgroups $V_n$. Each $G/V_n$ is countable
and discrete, and $g\mapsto(gV_n)_n$ embeds $G$ as a closed subgroup of
$\prod_nG/V_n$. On such a product, $d(f,g)=2^{-k}$, with $k$ least such that
$f(k)\neq g(k)$, is a two-sided invariant ultrametric
(Section 2 of {cite}`GaoXuan2014`).
:::

:::{prf:proposition}
:label: prop-transitive-tsi

A transitive closed subgroup of $S_\infty$ is TSI if and only if it is countable,
and then it is discrete (Proposition 2.6 of {cite}`GaoXuan2014`).
:::

:::{prf:theorem} Gao–Xuan
:label: thm-tsi-non-archimedean-universal

There is no universal TSI non-Archimedean Polish group, but there is a
surjectively universal one (Theorems 1.2 and 1.3 of {cite}`GaoXuan2014`). There are
both a universal and a surjectively universal compact non-Archimedean Polish
group (Proposition 3.2 and Theorem 4.1 of {cite}`GaoXuan2014`), results Gao and Xuan
describe as folklore.
:::
