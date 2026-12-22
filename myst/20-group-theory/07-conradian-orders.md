(sec-conradian)=
# Conradian orders

A Conradian left order is one built out of Archimedean orders of abelian
pieces, in the way the orders of the Klein bottle group are built from
$\mathbb{Z}$ and $\mathbb{Z}$. The condition can be tested on pairs of
elements, which makes it local, and the groups admitting such an order are
exactly the locally indicable ones. Every bi-order is Conradian, so this class
lies between the bi-orderable and the left-orderable groups.

:::{prf:definition} Conradian order
:label: def-conradian

Let $<$ be a left order of a group $G$. A convex jump $(C,D)$ is
*Conradian* if $C$ is normal in $D$ and the induced order of $D/C$ is
Archimedean; an order-preserving embedding $D/C\to(\mathbb{R},+)$, which
exists by {prf:ref}`lem-archimedean-left-bi`, is a *Conrad
homomorphism*. The order is *Conradian* if all its convex jumps are
Conradian.
:::

:::{prf:example}
:label: ex-klein-four-orders

In the Klein bottle group $K=\langle x,y\mid xyx^{-1}=y^{-1}\rangle$, the
subgroup $\langle y\rangle$ is convex for every left order. Hence every left
order of $K$ is the lexicographic order of
{prf:ref}`prop-left-extensions` for $1\to\langle y\rangle\to K\to
K/\langle y\rangle\to1$, so $K$ has exactly four left orders; their convex
subgroups are $\{1\}\subset\langle y\rangle\subset K$, and all of them are
Conradian.
:::

:::{prf:theorem} Conrad's condition
:label: thm-conrad-condition

A left order $<$ of a group $G$ is Conradian if and only if for all
$g,h>1$ there is $n>0$ with $g<hg^n$.
:::

:::{prf:corollary}
:label: cor-bi-conradian

Every bi-order is Conradian, and the restriction of a Conradian order to a
subgroup is Conradian. A left order of $G$
that restricts to a bi-order of a subgroup of finite index $n$ is Conradian,
and then $g<hg^n$ for all $g,h>1$.
:::

:::{prf:proof}
In a bi-order, $g<hg$ for all $g,h>1$, which is the condition of
{prf:ref}`thm-conrad-condition` with $n=1$; and that condition passes to
subgroups.
:::

:::{prf:proposition}
:label: prop-conrad-two

If $<$ is a Conradian left order and $g,h>1$, then $g<hg^2$.
:::

:::{prf:theorem}
:label: thm-conradian-finite-subsets

For $X\subseteq G$ let $C(X)$ be the smallest subsemigroup of $G$ containing
$X$ and containing $x^{-1}yx^2$ whenever it contains $x$ and $y$. A group $G$
admits a Conradian left order if and only if for every finite subset
$\{x_1,\dots,x_n\}$ of $G\setminus\{1\}$ there are signs $\varepsilon_i$ with
$1\notin C(\{x_1^{\varepsilon_1},\dots,x_n^{\varepsilon_n}\})$; and it admits
one if and only if each of its finitely generated subgroups does.
:::

:::{prf:theorem} Burns–Hale theorem for Conradian orders
:label: thm-conradian-burns-hale

A group $G$ admits a Conradian left order if and only if every non-trivial
finitely generated subgroup of $G$ has a non-trivial homomorphism to a group
with a Conradian left order.
:::

:::{prf:proposition}
:label: prop-conradian-abelian-quotient

If $G\neq\{1\}$ is finitely generated and Conradian left-ordered, then it has
a proper convex normal subgroup $C$ with $G/C$ a finitely generated
torsion-free abelian group.
:::

:::{prf:proof}
With positive generators and $x_n$ the largest of them, the union $C$ of the
convex subgroups not containing $x_n$ gives a convex jump $(C,G)$, which is
Conradian, so $G/C$ embeds in $(\mathbb{R},+)$.
:::

:::{prf:theorem}
:label: thm-conradian-locally-indicable

A group admits a Conradian left order if and only if it is locally indicable.
:::

:::{prf:proof}
A non-trivial finitely generated subgroup of a Conradian left-ordered group
is Conradian left-ordered by {prf:ref}`cor-bi-conradian`, so it maps
onto a non-trivial finitely generated torsion-free abelian group by
{prf:ref}`prop-conradian-abelian-quotient`, and hence onto
$\mathbb{Z}$. Conversely, if every such subgroup maps onto $\mathbb{Z}$, then
{prf:ref}`thm-conradian-burns-hale` applies.
:::

:::{prf:remark}
:label: rem-conradian-classes

Bi-orderable groups are locally indicable, and locally indicable groups are
left-orderable (Corollaries {prf:ref}`cor-bi-locally-indicable`
and {prf:ref}`cor-locally-indicable-left`). The Klein bottle group is locally
indicable but not bi-orderable. A
locally indicable group may have left orders that are not Conradian: the
Dehornoy order of the braid group $B_n$ is not Conradian for $n\geq3$, while $B_3$ and $B_4$ are locally
indicable and so have Conradian orders too.
The analogue of {prf:ref}`thm-conradian-burns-hale` for bi-orders fails:
every non-trivial finitely generated subgroup of a locally indicable group
maps onto a bi-orderable group, yet not all locally indicable groups are
bi-orderable.
:::

% history

Conradian orders are named after Conrad, whose paper on right-ordered groups of 1959 shows that
two properties of a right order are equivalent. The first is that for all positive $a$ and $b$
some power of $ab$ is greater than $ba$. The second is that in every convex jump the smaller
subgroup is normal in the larger one, with a quotient that embeds in the ordered group of real
numbers (Theorem 4.1 of {cite}`Conrad1959`). The condition of {prf:ref}`thm-conrad-condition` is
one of the equivalent forms that Botto Mura and Rhemtulla list in 1977 under Conrad's name
(Theorem 7.4.1 of {cite}`BottoMuraRhemtulla1977`).

The link with locally indicable groups is due to Brodskiĭ, whose paper of 1984 on groups with
one defining relation shows that a group is locally indicable exactly when it has a subnormal
system with torsion-free abelian factors {cite:p}`Brodskii1984`. Clay and Rolfsen credit
{prf:ref}`thm-conradian-locally-indicable` to Brodskiĭ, with later proofs by Rhemtulla and
Rolfsen {cite:p}`RhemtullaRolfsen2002` and by Navas {cite:p}`Navas2010`; according to Navas,
Rhemtulla and Rolfsen found it independently (Section 3.2 of {cite}`Navas2010`). Navas also
proved that the exponent $2$ suffices in Conrad's condition, {prf:ref}`prop-conrad-two`, and
derived from it the criterion with finite sets of {prf:ref}`thm-conradian-finite-subsets`
(Propositions 3.7 and 3.10 of {cite}`Navas2010`).

Bergman gave in 1991 right-orderable groups that are not locally indicable, and so have no
Conradian order {cite:p}`Bergman1991`. The Dehornoy order of the braid groups comes from a paper
of 1994 {cite:p}`Dehornoy1994`. Rhemtulla and Rolfsen used Conrad's condition to show that, for
$n\geq5$, no one-sided order of the braid group $B_n$ restricts to a bi-order of the pure braid
group (Corollary 1.5 of {cite}`RhemtullaRolfsen2002`).

The text follows Chapter 9 of the book of Clay and Rolfsen {cite:p}`ClayRolfsen2016`. A
different exposition, for right orders, is in the book of Glass (Section 6.6 of
{cite}`Glass1999`).
