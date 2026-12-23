(sec-moore-groups)=
# Moore groups

A Moore group is a locally compact group all of whose irreducible unitary
representations are finite-dimensional. Abelian and compact groups are Moore groups,
and so are their finite extensions. Moore groups are the projective
limits of Lie groups that have an open subgroup of finite index with compact quotient
by its centre, and every Moore group has a characteristic subgroup of
finite index whose derived group has compact closure. The group C*-algebra of a
second countable Moore group is a separable preliminary C*-algebra
({prf:ref}`def-type-i-continuous-trace`), so the Fell and Pedersen ranks of
[](#sec-spectral-ranks) apply to it; they are determined in
[](#sec-ranks-moore-groups). This entry recalls the structure theory used
there, and a formula for the upper multiplicities of the
irreducible representations of a Moore group.

:::{prf:definition} Moore groups
:label: def-moore-group

A locally compact group is a *Moore group* if all its irreducible unitary
representations are finite-dimensional. A locally compact group $G$ is *maximally almost
periodic* if there is a continuous injective homomorphism of $G$ into a compact group,
and it is a *$Z$-group* if $G/Z(G)$ is compact, where $Z(G)$ is the centre of $G$. We write $G_F$ for the set of elements of $G$ whose
conjugacy class has compact closure.
:::

:::{prf:example}
:label: ex-moore-groups

1. Every abelian locally compact group is a Moore group, since its irreducible
   unitary representations are its characters ({prf:ref}`thm-unitary-dual`).
2. Every compact group is a Moore group. If $K$ is a second countable compact group,
   then $C^*(K)$ is the direct sum of the matrix algebras $M_{\dim\pi}(\mathbb C)$,
   $\pi\in\widehat K$, and $\widehat K$ is discrete; this is a form of the Peter–Weyl
   theorem. More generally every $Z$-group is a Moore group.
3. A locally compact group has a finite bound on the dimensions of its irreducible
   unitary representations if and only if it has an open abelian subgroup of finite index. This applies, for instance, to every semidirect product
   $B\rtimes F$ of an abelian locally compact group $B$ by a finite group $F$, in which
   $B$ is an open abelian subgroup of finite index.

:::

:::{prf:theorem} Structure of Moore groups
:label: thm-moore-groups

Let $G$ be a locally compact group.

1. If $H$ is an open subgroup of $G$ of finite index, then $G$ is a Moore group if and
   only if $H$ is.
2.  A Lie group is a Moore group if and only if it has an open subgroup of
   finite index that is a $Z$-group. The group $G$ is a Moore
   group if and only if it is a projective limit of Lie groups that are Moore groups, that
   is, if and only if it has compact normal subgroups $H_\alpha$, directed by inclusion and
   with trivial intersection, such that every $G/H_\alpha$ is a Lie group and a Moore
   group.
3.  The group $G$ is a Moore group if and only if it has a characteristic
   subgroup $H$ of finite index that is maximally almost periodic and whose derived group
   has compact closure; one may take $H=G_F$. The class of Moore groups is closed under closed
   subgroups, quotients, projective limits, and finite extensions.
4. Every Moore group is of type I. Hence, if $G$ is a second
   countable Moore group, then $C^*(G)$ is a separable preliminary C*-algebra and the kernel
   map $\widehat G\to\operatorname{Prim}(C^*(G))$ is a homeomorphism
   ({prf:ref}`thm-unitary-dual`).

:::

:::{prf:theorem} Compact normal subgroups with abelian quotient
:label: thm-pahor

Let $G$ be a second countable locally compact group of type I with a compact normal
subgroup $K$ such that $G/K$ is abelian. Then $C^*(G)$ is a direct sum of homogeneous
C*-algebras. Hence $\widehat G$ is a disjoint union of open
subsets on each of which the dimension of the irreducible representations is constant.
:::

:::{prf:theorem} Upper multiplicities
:label: thm-archbold-kaniuth

Let $G$ be a Moore group. Then $G_F$ is an open subgroup of finite index whose derived
group has compact closure. If $\pi\in\widehat G$ and
$\sigma$ is an irreducible subrepresentation of $\pi|_{G_F}$, then the upper multiplicity
of $\pi$ as a representation of $C^*(G)$ ({prf:ref}`thm-upper-multiplicity`) is

$$
M_U(\pi)=m\bigl(\pi,\operatorname{Ind}_{G_F}^G\sigma\bigr),
$$

and $M_U(\pi)^2\leq[G:G_F]$.
:::

% history

In 1936 Freudenthal determined the connected groups with a countable basis that have enough
almost periodic functions to separate their points: they are the products of a compact group and
a vector group {cite:p}`Freudenthal1936AlmostPeriodic`. Weil extended this to all connected
locally compact groups {cite:p}`Weil1940`. For connected groups the condition is equivalent to
the finite dimension of all irreducible unitary representations. Groups with a finite bound on
these dimensions were studied by Kaplansky in 1949 {cite:p}`Kaplansky1949Groups`. Thoma settled
the discrete case, for countable groups in 1964 {cite:p}`Thoma1964` and for all discrete groups
in 1968 {cite:p}`Thoma1968`: a discrete group is of type I if and only if it has an abelian
subgroup of finite index. The $Z$-groups, also called central groups, were studied by Grosser
and Moskowitz, who proved structure theorems that include those on compact and on abelian groups
{cite:p}`GrosserMoskowitz1967Central` and that the irreducible unitary representations are
finite-dimensional {cite:p}`GrosserMoskowitz1967Representation`.

The structure of the groups that are now named after Moore was found by Moore and by Robertson.
Moore's paper, published in 1972, contains the characterisation by a bound on the dimensions in
{prf:ref}`ex-moore-groups`(3), whose proof rests on the theorem of Thoma, and items (1) and (2)
of {prf:ref}`thm-moore-groups` {cite:p}`Moore1972`. Robertson's note, which already uses the
name Moore group, appeared in 1969. It takes the results of Moore further and gives the
characterisation in item (3) {cite:p}`Robertson1969`. The survey of earlier work in this History
follows the introduction of the paper of Moore.

{prf:ref}`thm-pahor` was proved by Pahor in 1993 {cite:p}`Pahor1993`, as a consequence of a
decomposition of the C*-algebra of a group along a compact normal subgroup; it improves an
earlier theorem of Raeburn {cite:p}`Raeburn1982`. Upper multiplicities of irreducible
representations were introduced for C*-algebras by Archbold in 1994 {cite:p}`Archbold1994`, and
the formula of {prf:ref}`thm-archbold-kaniuth` is due to Archbold and Kaniuth
{cite:p}`ArchboldKaniuth1999`.
