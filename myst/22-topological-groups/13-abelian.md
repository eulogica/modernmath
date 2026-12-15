(sec-abelian)=
# Abelian Polish groups

Abelian Polish groups are TSI, and so CLI. Klee proved that they have a
complete invariant metric, answering a question of Banach on linear metric
spaces. There are universal and surjectively universal abelian Polish groups,
and the non-Archimedean ones are the closed subgroups of products of countable
discrete abelian groups. Their actions can nevertheless be complicated:
$\mathbb{Z}^{\mathbb{N}}$ already has an action with a non-Borel orbit
equivalence relation ({prf:ref}`thm-solecki`).

:::{prf:theorem} Klee
:label: thm-klee-abelian

Every abelian Polish group admits a compatible two-sided invariant metric, and
every such metric is complete ((2.4) of {cite}`Klee1952`). Klee deduces that every
complete linear metric space can be metrized as a complete space of type (F),
answering a question of Banach ((2.6) of {cite}`Klee1952`).
:::

:::{prf:proof}
In an abelian group every set is invariant under conjugation, so the first
statement is the case of {prf:ref}`thm-klee` for any countable
neighbourhood basis of the identity, and the second is the completeness part
of that theorem ((2.4) of {cite}`Klee1952`).
:::

:::{prf:example}
:label: ex-abelian

The additive groups $\mathbb{R}^n$ and $\mathbb{C}^n$, the circle group, the
additive groups of separable Banach spaces such as $\ell^1$, and countable
products of countable discrete abelian groups, such as $\mathbb{Z}^{\mathbb{N}}$,
are abelian Polish groups ({prf:ref}`ex-polish-groups`,
{prf:ref}`prop-products`); the last two are not locally compact
({prf:ref}`ex-lc-groups`).
:::

:::{prf:proposition}
:label: prop-abelian-universal

There are universal abelian Polish groups; Gao cites Shkarin for this
(Section 2.5 of {cite}`Gao2009`). If $N$ is the closure of the commutator subgroup
of the Graev metric group of {prf:ref}`thm-graev`, then the quotient by $N$,
its topological abelianisation ({prf:ref}`def-topological-abelianisation`),
is a surjectively universal abelian Polish group
(Exercise 2.6.5 of {cite}`Gao2009`), a result Gao attributes to Shakhmatov, Pelant
and Watson. Gao also records that the additive groups of $\ell^1$ and of
$C(0,1)$ are weakly universal for the abelian Polish groups
(Section 2.5 of {cite}`Gao2009`).
:::

:::{prf:theorem} Gao–Xuan
:label: thm-abelian-non-archimedean

For a topological group $G$ the following are equivalent
(Corollary 2.5 of {cite}`GaoXuan2014`).

1. $G$ is an abelian non-Archimedean Polish group.
1. $G$ is isomorphic to a closed subgroup of a product $\prod_nA_n$ of
   countable discrete abelian groups.
1. $G$ is isomorphic to the inverse limit of an inverse sequence
   $A_0\leftarrow A_1\leftarrow\cdots$ of countable discrete abelian groups.
:::

:::{prf:theorem} Gao–Xuan
:label: thm-abelian-non-archimedean-universal

There is a universal abelian non-Archimedean Polish group, namely the product
$A_\infty^{\mathbb{N}}$ of countably many copies of the universal countable
abelian group $A_\infty=\bigl(\bigoplus_p\mathbb{Z}[p^\infty]^{(\mathbb{N})}\bigr)
\oplus\mathbb{Q}^{(\mathbb{N})}$, where $p$ ranges over the primes,
$\mathbb{Z}[p^\infty]$ is the quasicyclic $p$-group and $B^{(\mathbb{N})}$ is
the direct sum of countably many copies of $B$ (Theorem 3.3 of {cite}`GaoXuan2014`).
There is also a surjectively universal abelian non-Archimedean Polish group
(Corollary 4.2 of {cite}`GaoXuan2014`).
:::
