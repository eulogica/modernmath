(sec-abelian)=
# Abelian Polish groups

Abelian Polish groups are TSI, and so CLI: they have a
complete invariant metric. There are universal and surjectively universal abelian Polish groups,
and the non-Archimedean ones are the closed subgroups of products of countable
discrete abelian groups. Their actions can nevertheless be complicated:
$\mathbb{Z}^{\mathbb{N}}$ already has an action with a non-Borel orbit
equivalence relation ({prf:ref}`thm-solecki`).

:::{prf:theorem} Complete invariant metrics
:label: thm-klee-abelian

Every abelian Polish group admits a compatible two-sided invariant metric, and
every such metric is complete. Consequently every
complete linear metric space can be metrized as a complete space of type (F).
:::

:::{prf:proof}
In an abelian group every set is invariant under conjugation, so the first
statement is the case of {prf:ref}`thm-klee` for any countable
neighbourhood basis of the identity, and the second is the completeness part
of that theorem.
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

There are universal abelian Polish groups. If $N$ is the closure of the commutator subgroup
of the Graev metric group of {prf:ref}`thm-graev`, then the quotient by $N$,
its topological abelianisation ({prf:ref}`def-topological-abelianisation`),
is a surjectively universal abelian Polish group. The additive groups of $\ell^1$ and of
$C(0,1)$ are weakly universal for the abelian Polish groups.
:::

:::{prf:theorem} Abelian non-Archimedean groups
:label: thm-abelian-non-archimedean

For a topological group $G$ the following are equivalent.

1. $G$ is an abelian non-Archimedean Polish group.
1. $G$ is isomorphic to a closed subgroup of a product $\prod_nA_n$ of
   countable discrete abelian groups.
1. $G$ is isomorphic to the inverse limit of an inverse sequence
   $A_0\leftarrow A_1\leftarrow\cdots$ of countable discrete abelian groups.
:::

:::{prf:theorem} Universal abelian non-Archimedean groups
:label: thm-abelian-non-archimedean-universal

There is a universal abelian non-Archimedean Polish group, namely the product
$A_\infty^{\mathbb{N}}$ of countably many copies of the universal countable
abelian group $A_\infty=\bigl(\bigoplus_p\mathbb{Z}[p^\infty]^{(\mathbb{N})}\bigr)
\oplus\mathbb{Q}^{(\mathbb{N})}$, where $p$ ranges over the primes,
$\mathbb{Z}[p^\infty]$ is the quasicyclic $p$-group, and $B^{(\mathbb{N})}$ is
the direct sum of countably many copies of $B$.
There is also a surjectively universal abelian non-Archimedean Polish group.
:::

% history

Banach asked in the book of 1932 on linear operations a question on the metrization of linear
metric spaces {cite:p}`Banach1932`. Klee answered it in 1952 with a theorem on groups: an
abelian metrizable group that has a complete metric has a complete invariant metric. The
consequence for linear metric spaces in {prf:ref}`thm-klee-abelian` is the answer to the
question of Banach ((2.4) and (2.6) of {cite}`Klee1952`).

Kechris asked in 1994 whether some Polish group has every Polish group as a quotient
{cite:p}`Kechris1994`. Shakhmatov, Pelant, and Watson proved in 1995 that this holds within the
class of abelian groups, also for complete metric groups of a given weight
{cite:p}`ShakhmatovPelantWatson1995`. Shkarin constructed in 1999 an abelian group that contains
every separable metrizable abelian group as a subgroup {cite:p}`Shkarin1999`. For the statement
that the additive groups of $\ell^1$ and $C(0,1)$ are weakly universal, Gao refers (Section 2.5
of {cite}`Gao2009`) to an article with Pestov of 2003, which shows that every abelian Polish
group is a quotient of a closed subgroup of the unitary group of a separable Hilbert space
{cite:p}`GaoPestov2003`.

The results on non-Archimedean groups are from the paper of Gao and Xuan of 2014
{cite:p}`GaoXuan2014`. They are the abelian case of the theorems on groups with a two-sided
invariant metric in [](#sec-tsi). For universal groups the abelian case is different: there is a
universal abelian non-Archimedean Polish group, but no universal non-Archimedean Polish group
with a two-sided invariant metric.
