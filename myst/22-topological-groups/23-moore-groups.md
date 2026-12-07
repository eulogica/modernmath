(sec-moore-groups)=
# Moore groups

A Moore group is a locally compact group all of whose irreducible unitary
representations are finite-dimensional. Abelian and compact groups are Moore groups,
and so are their finite extensions. Moore showed that Moore groups are the projective
limits of Lie groups that have an open subgroup of finite index with compact quotient
by its centre, and Robertson that every Moore group has a characteristic subgroup of
finite index whose derived group has compact closure. The group C*-algebra of a
second countable Moore group is a separable preliminary C*-algebra
({prf:ref}`def-type-i-continuous-trace`), so the Fell and Pedersen ranks of
[](#sec-spectral-ranks) apply to it; they are determined in
[](#sec-ranks-moore-groups). This entry recalls the structure theory used
there, and the formula of Archbold and Kaniuth for the upper multiplicities of the
irreducible representations of a Moore group.

:::{prf:definition} Moore groups
:label: def-moore-group

A locally compact group is a *Moore group* if all its irreducible unitary
representations are finite-dimensional (p. 594 of {cite}`Robertson1969`),
p. 401 of {cite}`Moore1972`. A locally compact group $G$ is *maximally almost
periodic* if there is a continuous injective homomorphism of $G$ into a compact group,
and it is a *$Z$-group* if $G/Z(G)$ is compact, where $Z(G)$ is the centre of $G$
(pp. 401–402 of {cite}`Moore1972`). We write $G_F$ for the set of elements of $G$ whose
conjugacy class has compact closure (p. 695 of {cite}`ArchboldKaniuth1999`).
:::

:::{prf:example}
:label: ex-moore-groups

1. Every abelian locally compact group is a Moore group, since its irreducible
   unitary representations are its characters ({prf:ref}`thm-unitary-dual`).
2. Every compact group is a Moore group. If $K$ is a second countable compact group,
   then $C^*(K)$ is the direct sum of the matrix algebras $M_{\dim\pi}(\mathbb C)$,
   $\pi\in\widehat K$, and $\widehat K$ is discrete; this is a form of the Peter–Weyl
   theorem (p. 169 of {cite}`Pahor1993`). More generally every $Z$-group is a Moore group
   (p. 402 of {cite}`Moore1972`).
3. A locally compact group has a finite bound on the dimensions of its irreducible
   unitary representations if and only if it has an open abelian subgroup of finite index
   (Theorem 1 of {cite}`Moore1972`). This applies, for instance, to every semidirect product
   $B\rtimes F$ of an abelian locally compact group $B$ by a finite group $F$, in which
   $B$ is an open abelian subgroup of finite index.

:::

:::{prf:theorem} Structure of Moore groups
:label: thm-moore-groups

Let $G$ be a locally compact group.

1. If $H$ is an open subgroup of $G$ of finite index, then $G$ is a Moore group if and
   only if $H$ is Proposition 2.1 of {cite}`Moore1972`.
2. (Moore) A Lie group is a Moore group if and only if it has an open subgroup of
   finite index that is a $Z$-group (Theorem 2 of {cite}`Moore1972`). The group $G$ is a Moore
   group if and only if it is a projective limit of Lie groups that are Moore groups, that
   is, if and only if it has compact normal subgroups $H_\alpha$, directed by inclusion and
   with trivial intersection, such that every $G/H_\alpha$ is a Lie group and a Moore
   group (p. 402 and Theorem 3 of {cite}`Moore1972`).
3. (Robertson) The group $G$ is a Moore group if and only if it has a characteristic
   subgroup $H$ of finite index that is maximally almost periodic and whose derived group
   has compact closure (Theorem 1 of {cite}`Robertson1969`); one may take $H=G_F$
   (p. 596 of {cite}`Robertson1969`). The class of Moore groups is closed under closed
   subgroups, quotients, projective limits and finite extensions
   (pp. 594–595 of {cite}`Robertson1969`).
4. Every Moore group is of type I (p. 402 of {cite}`Moore1972`). Hence, if $G$ is a second
   countable Moore group, then $C^*(G)$ is a separable preliminary C*-algebra and the kernel
   map $\widehat G\to\operatorname{Prim}(C^*(G))$ is a homeomorphism
   ({prf:ref}`thm-unitary-dual`).

:::

:::{prf:theorem} Pahor
:label: thm-pahor

Let $G$ be a second countable locally compact group of type I with a compact normal
subgroup $K$ such that $G/K$ is abelian. Then $C^*(G)$ is a direct sum of homogeneous
C*-algebras (Corollary 4 of {cite}`Pahor1993`). Hence $\widehat G$ is a disjoint union of open
subsets on each of which the dimension of the irreducible representations is constant.
:::

:::{prf:theorem} Archbold and Kaniuth
:label: thm-archbold-kaniuth

Let $G$ be a Moore group. Then $G_F$ is an open subgroup of finite index whose derived
group has compact closure (p. 695 of {cite}`ArchboldKaniuth1999`). If $\pi\in\widehat G$ and
$\sigma$ is an irreducible subrepresentation of $\pi|_{G_F}$, then the upper multiplicity
of $\pi$ as a representation of $C^*(G)$ ({prf:ref}`thm-upper-multiplicity`) is

$$
M_U(\pi)=m\bigl(\pi,\operatorname{Ind}_{G_F}^G\sigma\bigr)
$$

(Theorem 2.1 of {cite}`ArchboldKaniuth1999`), and $M_U(\pi)^2\leq[G:G_F]$
(Corollary 2.3 of {cite}`ArchboldKaniuth1999`).
:::
