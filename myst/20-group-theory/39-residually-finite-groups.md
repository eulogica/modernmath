(sec-residually-finite-groups)=
# Residually finite groups and Hopfian groups

A group is residually finite if every element other than the identity has a nontrivial image under some homomorphism to a finite group. The
group of the integers is an example: a nonzero integer $k$ is not divisible by $m=|k|+1$, so its residue modulo $m$ is not zero. In the same
way an invertible matrix with integer entries that is not the unit matrix can be told from it by its residue modulo a suitable $m$. In a
residually finite group any finite number of elements remain distinct in some finite quotient.

A group is Hopfian if it is not isomorphic to a quotient of itself by a nontrivial normal subgroup. Finite groups have this property,
because they have more elements than their proper quotients. The two notions are related: a finitely generated residually finite group is
Hopfian. The proof counts homomorphisms to finite groups. The theorem gives a criterion for isomorphism: if a finitely generated residually
finite group maps onto a second group, and the second one maps onto the first, then the two groups are isomorphic.

This page contains, as its main results, the theorem that finitely generated groups of matrices over commutative rings are residually finite
({prf:ref}`thm-malcev-linear-groups`); the theorem that finitely generated residually finite groups are Hopfian
({prf:ref}`thm-residually-finite-hopfian`), with the case of free groups and of groups of matrices ({prf:ref}`cor-hopfian-groups`) and the
criterion for isomorphism ({prf:ref}`cor-mutual-epimorphisms`); and the theorem that the automorphism group of a finitely generated
residually finite group is residually finite, with a statement on semidirect products ({prf:ref}`thm-automorphisms-residually-finite`).

It also contains the definition of residually finite groups ({prf:ref}`def-residually-finite`) with equivalent conditions
({prf:ref}`prop-residually-finite-characterisations`); the finite quotients of infinite residually finite groups
({prf:ref}`cor-infinite-residually-finite-groups`); subgroups, products, and extensions by finite index
({prf:ref}`prop-residually-finite-permanence`); finitely generated abelian groups ({prf:ref}`prop-abelian-residually-finite`), free groups
({prf:ref}`prop-free-groups-residually-finite`), and the groups $\operatorname{GL}_n(\mathbb{Z})$ and $\operatorname{SL}_n(\mathbb{Z})$ with
their congruence quotients ({prf:ref}`prop-sln-residually-finite`); the finite quotients of finitely generated commutative rings
({prf:ref}`lem-finite-quotients-of-finitely-generated-rings`); groups that are not residually finite ({prf:ref}`ex-not-residually-finite`
and {prf:ref}`ex-extension-not-residually-finite`); the homomorphisms from a finitely generated group to a finite group
({prf:ref}`lem-homomorphisms-to-a-finite-group`); the definition of Hopfian groups ({prf:ref}`def-hopfian-group`) with examples
({prf:ref}`ex-hopfian-groups`); and a group with two generators and one relation that is not Hopfian
({prf:ref}`prop-baumslag-solitar-non-hopfian`).

**Conventions.** Groups are written multiplicatively with identity $1$, except those that are called additive groups. For elements $g$ and
$h$ of a group we write $[g,h]=ghg^{-1}h^{-1}$. The index of a subgroup $H$ of $G$ is $[G:H]$, and it may be infinite. Homomorphisms are
composed from right to left. For a set $S$ let $F(S)$ be the free group with basis $S$. Finitely generated groups are those of
{prf:ref}`def-generating-set`. Rings have a unit element, and homomorphisms of rings preserve it. The unit matrix with $n$ rows is $1_n$,
and $\mathbb{N}=\{0,1,2,\dots\}$.

(sec-residually-finite-definition)=
## Definition and first properties

:::{prf:definition} Residually finite group
:label: def-residually-finite

A group $G$ is *residually finite* if for every $g\in G$ with $g\neq1$ there are a finite group $F$ and a homomorphism $f\colon G\to F$ with
$f(g)\neq1$.
:::

Every finite group is residually finite, because one can take the identity map for $f$. The additive group $\mathbb{Z}$ is residually finite
by the example at the beginning of the page. A group that is isomorphic to a residually finite group is residually finite.

:::{prf:proposition} Equivalent conditions
:label: prop-residually-finite-characterisations

For a group $G$ the following conditions are equivalent:

1. $G$ is residually finite;
1. the intersection of all normal subgroups of finite index in $G$ is $\{1\}$;
1. the intersection of all subgroups of finite index in $G$ is $\{1\}$;
1. for every finite set $E\subseteq G$ there is a homomorphism from $G$ to a finite group that is injective on $E$;
1. $G$ is isomorphic to a subgroup of a product of a family of finite groups;
1. the canonical homomorphism from $G$ to its profinite completion $\widehat{G}$ is injective.
:::

:::{prf:proof}
Let $K$ be the intersection of all normal subgroups of finite index in $G$.

(1)$\Leftrightarrow$(2). If $f$ is a homomorphism from $G$ to a finite group, then $\ker f$ is a normal subgroup, and its index is the order
of $f(G)$, which is finite. Conversely, a normal subgroup $N$ of finite index is the kernel of the homomorphism $G\to G/N$ to a finite
group. So $K$ is the set of the elements that every homomorphism from $G$ to a finite group takes to $1$, and (1) says that $K=\{1\}$.

(2)$\Leftrightarrow$(3). By {prf:ref}`prop-subgroup-core` every subgroup of finite index in $G$ contains a normal subgroup of finite index
in $G$. So the intersection in (3) is equal to $K$.

(1)$\Rightarrow$(4). For every pair $(x,y)$ of distinct elements of $E$ let $f_{x,y}$ be a homomorphism from $G$ to a finite group $F_{x,y}$
with $f_{x,y}(xy^{-1})\neq1$. Let $f$ be the homomorphism from $G$ to the product of the groups $F_{x,y}$ whose components are the
$f_{x,y}$. This product is a finite group, since there are finitely many pairs. If there is no pair, it is the trivial group. For distinct
$x,y\in E$ we have $f_{x,y}(x)\neq f_{x,y}(y)$, and so $f(x)\neq f(y)$.

(4)$\Rightarrow$(1). For $g\neq1$ a homomorphism that is injective on $\{1,g\}$ takes $g$ to an element other than $1$.

(2)$\Rightarrow$(5). The homomorphism from $G$ to $\prod_NG/N$, where $N$ runs over the normal subgroups of finite index, whose components
are the quotient maps, has the kernel $K$. So it is injective if (2) holds.

(5)$\Rightarrow$(1). Let $h$ be an injective homomorphism from $G$ to $\prod_{i\in I}F_i$, where the groups $F_i$ are finite. If $g\neq1$,
then $h(g)$ has a component other than $1$. The composition of $h$ with the projection to the corresponding factor takes $g$ to this
component.

(2)$\Leftrightarrow$(6). The components of the canonical homomorphism $G\to\widehat{G}$ are the quotient maps $G\to G/N$ for the normal
subgroups $N$ of finite index. So its kernel is $K$.
:::

Condition (2) has a topological form. The cosets of the normal subgroups of finite index form a basis of the profinite topology of $G$, and
this topology is Hausdorff if and only if $G$ is residually finite (see also {prf:ref}`ex-hausdorff-linear-topologies`).

:::{prf:corollary} Infinite residually finite groups
:label: cor-infinite-residually-finite-groups

Let $G$ be an infinite residually finite group. For every $m\in\mathbb{N}$ there is a normal subgroup $N$ of finite index in $G$ with
$[G:N]\geq m$. In particular $G$ is not simple ({prf:ref}`def-composition-series`).
:::

:::{prf:proof}
Let $E$ be a set of $m$ elements of $G$. By {prf:ref}`prop-residually-finite-characterisations` there is a homomorphism $f$ from $G$ to a
finite group that is injective on $E$. The index of $N=\ker f$ is the order of $f(G)$, which is finite and at least $m$. For $m=2$ we get a
normal subgroup $N\neq G$ of finite index. Since $G$ is infinite, $N\neq\{1\}$. So $G$ is not simple.
:::

:::{prf:proposition} Subgroups, products, and finite index
:label: prop-residually-finite-permanence

1. Every subgroup of a residually finite group is residually finite.
1. The product $\prod_{i\in I}G_i$ of a family of groups is residually finite if and only if every $G_i$ is residually finite.
1. Let $H$ be a subgroup of finite index in a group $G$. Then $G$ is residually finite if and only if $H$ is residually finite.
:::

:::{prf:proof}
(1) If $H$ is a subgroup of $G$ and $h\in H$ is not $1$, then the restriction to $H$ of a homomorphism $f$ from $G$ to a finite group with
$f(h)\neq1$ is a homomorphism with this property.

(2) Each $G_i$ is isomorphic to a subgroup of the product, so one direction follows from (1). Conversely, let every $G_i$ be residually
finite, and let $g=(g_i)_{i\in I}$ be an element of the product with $g\neq1$. There is an index $j$ with $g_j\neq1$, and there is a
homomorphism $f$ from $G_j$ to a finite group with $f(g_j)\neq1$. The composition of the projection to $G_j$ with $f$ takes $g$ to $f(g_j)$.

(3) One direction follows from (1). Conversely, let $H$ be residually finite. If $U$ is a subgroup of finite index in $H$, then
$[G:U]=[G:H][H:U]$ is finite by {prf:ref}`thm-lagrange`. So the intersection of all subgroups of finite index in $G$ is contained in the
intersection of all subgroups of finite index in $H$, which is $\{1\}$ by {prf:ref}`prop-residually-finite-characterisations`. By the same
proposition $G$ is residually finite.
:::

It follows from (1) and (2) that a direct sum of residually finite groups, that is, the subgroup of the product that consists of the
families with only finitely many components other than $1$, is residually finite.

(sec-residually-finite-examples)=
## Abelian groups, free groups, and groups of matrices

:::{prf:proposition} Finitely generated abelian groups
:label: prop-abelian-residually-finite

Every finitely generated abelian group is residually finite.
:::

:::{prf:proof}
By {prf:ref}`thm-structure-of-modules-over-pid`(1) for the principal ideal domain $\mathbb{Z}$, such a group is isomorphic to a finite
product of groups $\mathbb{Z}$ and $\mathbb{Z}/a\mathbb{Z}$ with $a\geq2$. The first group is residually finite, because a nonzero integer
$k$ has a nonzero residue modulo $|k|+1$. The other groups are finite. So the product is residually finite by
{prf:ref}`prop-residually-finite-permanence`(2).
:::

By {prf:ref}`prop-residually-finite-permanence`(3) every group that has a finitely generated abelian subgroup of finite index is residually
finite as well. The hypothesis that the group is finitely generated cannot be omitted: the additive group $\mathbb{Q}$ is not residually
finite ({prf:ref}`ex-not-residually-finite`).

:::{prf:proposition} Free groups
:label: prop-free-groups-residually-finite

Every free group is residually finite. More precisely, let $S$ be a set, let $w\in F(S)$ with $w\neq1$, and let $n$ be the smallest length
of a word in $S$ that represents $w$. Then there is a homomorphism from $F(S)$ to the group of the permutations of $\{0,1,\dots,n\}$ that
does not take $w$ to the identity.
:::

:::{prf:proof}
Let $x_1^{\varepsilon_1}x_2^{\varepsilon_2}\cdots x_n^{\varepsilon_n}$ be a word of length $n$ that represents $w$, with $x_j\in S$ and
$\varepsilon_j\in\{1,-1\}$. Then $n\geq1$. There is no $j<n$ with $x_j=x_{j+1}$ and $\varepsilon_j=-\varepsilon_{j+1}$, since otherwise one
could omit two letters. We look for permutations $\sigma_s$ of $\{0,\dots,n\}$, for $s\in S$, with

$$
\sigma_{x_j}^{\varepsilon_j}(j)=j-1\qquad\text{for }j=1,\dots,n.
$$ (eq-permutations-for-a-word)

Fix $s\in S$. For the indices $j$ with $x_j=s$, condition {eq}`eq-permutations-for-a-word` prescribes $\sigma_s(j)=j-1$ if
$\varepsilon_j=1$, and $\sigma_s(j-1)=j$ if $\varepsilon_j=-1$.

These prescriptions do not contradict each other. A point $i$ could receive two different values only if $\sigma_s(i)=i-1$ and
$\sigma_s(i)=i+1$ were both prescribed. Then $x_i=x_{i+1}=s$, $\varepsilon_i=1$, and $\varepsilon_{i+1}=-1$, which is excluded. Nor are two
different points sent to the same point $i$. These could only be the points $i+1$ and $i-1$, and then $x_{i+1}=x_i=s$,
$\varepsilon_{i+1}=1$, and $\varepsilon_i=-1$, which is excluded too. So the prescriptions define an injective map from a subset $D$ of
$\{0,\dots,n\}$ to $\{0,\dots,n\}$. The complements of $D$ and of its image have the same number of elements. Hence the map extends to a
permutation $\sigma_s$. If $s$ is none of the $x_j$, then $D=\varnothing$, and we can take the identity.

Let $f$ be the homomorphism from $F(S)$ to the group of the permutations of $\{0,\dots,n\}$ with $f(s)=\sigma_s$ for all $s\in S$. By
{eq}`eq-permutations-for-a-word` the permutation $f(w)=\sigma_{x_1}^{\varepsilon_1}\cdots\sigma_{x_n}^{\varepsilon_n}$ takes $n$ to $0$. So
it is not the identity. As the group of the permutations of $\{0,\dots,n\}$ is finite, $F(S)$ is residually finite.
:::

For free groups with finite bases more is true: finite quotients whose order is a power of a given prime number suffice to detect every
nontrivial element (see also {prf:ref}`prop-free-group-completions`). Every group is a quotient of a free group, for example the group
$\mathbb{Q}$, which is not residually finite. So a quotient of a residually finite group need not be residually finite.

:::{prf:proposition} Integral matrices and congruence quotients
:label: prop-sln-residually-finite

Let $n\geq1$. For an integer $m\geq1$ let $K_m$ be the kernel of the homomorphism
$\operatorname{GL}_n(\mathbb{Z})\to\operatorname{GL}_n(\mathbb{Z}/m\mathbb{Z})$ that takes a matrix to the matrix of the residues of its
entries modulo $m$.

1. The group $K_m$ is a normal subgroup of finite index in $\operatorname{GL}_n(\mathbb{Z})$, and its index is at most $m^{n^2}$. It
   consists of the matrices $A\in\operatorname{GL}_n(\mathbb{Z})$ for which all entries of $A-1_n$ are divisible by $m$.
1. If $M$ is an infinite set of integers $m\geq1$, then $\bigcap_{m\in M}K_m=\{1_n\}$.
1. The group $\operatorname{GL}_n(\mathbb{Z})$ and all its subgroups, in particular $\operatorname{SL}_n(\mathbb{Z})$, are residually
   finite.
1. If $n\geq2$, then the index of $\operatorname{SL}_n(\mathbb{Z})\cap K_m$ in $\operatorname{SL}_n(\mathbb{Z})$ is at least $m$ for every
   $m\geq1$. So $\operatorname{SL}_n(\mathbb{Z})$ is infinite, and it has finite quotients of arbitrarily large order.
:::

:::{prf:proof}
(1) The reduction of the entries is a homomorphism of groups by {prf:ref}`prop-linear-groups-bases-and-homomorphisms`(3). There are
$m^{n^2}$ matrices with $n$ rows and $n$ columns over $\mathbb{Z}/m\mathbb{Z}$. So the image of the homomorphism has at most this number of
elements, and the index of the kernel is the number of elements of the image. The description of $K_m$ is the definition of the kernel.

(2) Let $A$ be in this intersection. An entry of $A-1_n$ is divisible by all $m\in M$, and $M$ contains numbers that are larger than its
absolute value. So the entry is $0$, and $A=1_n$.

(3) If $A\in\operatorname{GL}_n(\mathbb{Z})$ is not $1_n$, then by (2) there is an $m$ with $A\notin K_m$, and the homomorphism to the
finite group $\operatorname{GL}_n(\mathbb{Z}/m\mathbb{Z})$ does not take $A$ to $1$. The statement on subgroups is
{prf:ref}`prop-residually-finite-permanence`(1).

(4) Let $E$ be the matrix with the entry $1$ in the first row and the second column and with all other entries $0$. Then $E^2=0$, and for
$k\in\mathbb{Z}$ the matrix $1_n+kE$ is in $\operatorname{SL}_n(\mathbb{Z})$. For $k,l\in\{0,\dots,m-1\}$ with $k\neq l$ the matrix
$(1_n+kE)(1_n+lE)^{-1}=1_n+(k-l)E$ is not in $K_m$, because $k-l$ is not divisible by $m$. So the matrices $1_n+kE$ with $0\leq k<m$ are in
$m$ different cosets of $\operatorname{SL}_n(\mathbb{Z})\cap K_m$. As $m$ is arbitrary, the group $\operatorname{SL}_n(\mathbb{Z})$ is
infinite.
:::

For other rings than $\mathbb{Z}$ the residues modulo $m$ are replaced by the residues modulo ideals. The next lemma says that finitely
generated commutative rings have enough finite quotients.

:::{prf:lemma} Finite quotients of finitely generated commutative rings
:label: lem-finite-quotients-of-finitely-generated-rings

Let $A$ be a commutative ring that is generated, as a ring, by finitely many elements, and let $a\in A$ with $a\neq0$. Then there is an
ideal $I$ of $A$ with $a\notin I$ for which the ring $A/I$ is finite.
:::

:::{prf:proof}
The set $\mathfrak{b}=\{x\in A:xa=0\}$ is an ideal of $A$, and $1\notin\mathfrak{b}$. By {prf:ref}`cor-maximal-ideals-exist` there is a
maximal ideal $\mathfrak{m}$ of $A$ with $\mathfrak{b}\subseteq\mathfrak{m}$. By {prf:ref}`thm-nullstellensatz-jacobson-rings` the field
$A/\mathfrak{m}$ is finite. By {prf:ref}`cor-noetherian-permanence`(3) the ring $A$ is Noetherian.

There is a $k\geq1$ with $a\notin\mathfrak{m}^k$. Otherwise $a$ is in the intersection $N$ of the ideals $\mathfrak{m}^k$. By
{prf:ref}`thm-krull-intersection`(1), for the ideal $\mathfrak{m}$ and the module $A$, there is a $c\in\mathfrak{m}$ with $(1-c)N=0$. So
$(1-c)a=0$, that is, $1-c\in\mathfrak{b}\subseteq\mathfrak{m}$. Then $1\in\mathfrak{m}$, a contradiction.

It remains to show that $A/\mathfrak{m}^k$ is finite. For $0\leq i<k$ the ideal $\mathfrak{m}^i$ is generated by finitely many elements
({prf:ref}`prop-chain-conditions`). So $\mathfrak{m}^i/\mathfrak{m}^{i+1}$ is a vector space of finite dimension over the finite field
$A/\mathfrak{m}$, and it is a finite set. The number of elements of $A/\mathfrak{m}^k$ is the product of the numbers of elements of these
$k$ quotients.
:::

:::{prf:theorem} Mal'cev's theorem on linear groups
:label: thm-malcev-linear-groups

Let $R$ be a commutative ring, and let $n\geq1$. Every finitely generated subgroup $G$ of $\operatorname{GL}_n(R)$ is residually finite. If
$G$ is infinite, then it has normal subgroups of arbitrarily large finite index, and it is not simple.
:::

:::{prf:proof}
Let $G$ be generated by $g_1,\dots,g_r$, and let $A$ be the subring of $R$ that is generated by the entries of the matrices $g_i$ and
$g_i^{-1}$ for $i=1,\dots,r$. It is generated by finitely many elements. Every element of $G$ is a product of matrices $g_i$ and $g_i^{-1}$.
So its entries are in $A$, and the same holds for its inverse. Hence $G$ is a subgroup of $\operatorname{GL}_n(A)$.

Let $g\in G$ with $g\neq1_n$. The matrix $g-1_n$ has an entry $a\neq0$. By {prf:ref}`lem-finite-quotients-of-finitely-generated-rings` there
is an ideal $I$ of $A$ with $a\notin I$ such that $A/I$ is finite. The group $\operatorname{GL}_n(A/I)$ is finite, and the reduction of the
entries modulo $I$ is a homomorphism from $\operatorname{GL}_n(A)$ to this group by
{prf:ref}`prop-linear-groups-bases-and-homomorphisms`(3). It does not take $g$ to the unit matrix, because the residue of $a$ is not zero.
So $G$ is residually finite. The statement on infinite groups is {prf:ref}`cor-infinite-residually-finite-groups`.
:::

(sec-groups-not-residually-finite)=
## Groups that are not residually finite

:::{prf:example} Divisible groups, simple groups, and rational matrices
:label: ex-not-residually-finite

1. A group $D$ is *divisible* if for every $g\in D$ and every integer $m\geq1$ there is an $h\in D$ with $h^m=g$. Let $f$ be a homomorphism
   from a divisible group $D$ to a finite group $F$ with $m$ elements. If $g=h^m$, then $f(g)=f(h)^m=1$. So $f$ is trivial, and a divisible
   group $D\neq\{1\}$ is not residually finite. This applies to the additive groups $\mathbb{Q}$ and $\mathbb{Q}/\mathbb{Z}$ and to the
   multiplicative group of the complex numbers other than $0$.
1. An infinite simple group is not residually finite, by {prf:ref}`cor-infinite-residually-finite-groups`. An example is the group
   $\operatorname{PSL}_2(\mathbb{Q})$, the quotient of $\operatorname{SL}_2(\mathbb{Q})$ by the group of the matrices $1_2$ and $-1_2$. It
   is simple by {prf:ref}`thm-simplicity-projective-special-linear-groups`(3), and it is infinite, because $\operatorname{SL}_2(\mathbb{Q})$
   is infinite.
1. The group $\operatorname{GL}_2(\mathbb{Q})$ is not residually finite. Indeed the matrices

   $$
     \begin{pmatrix}1&x\\0&1\end{pmatrix}\qquad(x\in\mathbb{Q})
   $$

   form a subgroup that is isomorphic to the additive group $\mathbb{Q}$, and {prf:ref}`prop-residually-finite-permanence`(1) applies. So a
   group of matrices over a field that is not finitely generated need not be residually finite (compare
   {prf:ref}`thm-malcev-linear-groups`).
:::

:::{prf:example} An extension that is not residually finite
:label: ex-extension-not-residually-finite

Let $A$ be a finite group that is not commutative, for example the group of the permutations of three points. Let $B$ be the group of the
maps $b\colon\mathbb{Z}\to A$ with $b(i)=1$ for all but finitely many $i$, with pointwise multiplication. For $k\in\mathbb{Z}$ let
$\tau_k(b)(i)=b(i-k)$. The set $G=B\times\mathbb{Z}$ is a group with the multiplication

$$
(b,k)(b',k')=(b\,\tau_k(b'),k+k').
$$

We identify $b\in B$ with $(b,0)$, and we put $t=(1,1)$, so that $tbt^{-1}=\tau_1(b)$. The group $G$ is finitely generated, and the normal
subgroup $B$ and the quotient $G/B$ are residually finite, but $G$ is not residually finite.

For $x\in A$ and $i\in\mathbb{Z}$ let $x_i\in B$ be the map with the value $x$ at $i$ and the value $1$ elsewhere. Then
$t^kx_it^{-k}=x_{i+k}$ for $k\in\mathbb{Z}$. These elements generate $B$. So $G$ is generated by $t$ and the finitely many elements $x_0$
with $x\in A$. The group $B$ is a subgroup of a product of finite groups, and $G/B$ is isomorphic to $\mathbb{Z}$. So both are residually
finite, by {prf:ref}`prop-residually-finite-permanence` and {prf:ref}`prop-abelian-residually-finite`. Now let $x,y\in A$ with $xy\neq yx$,
and let $f$ be a homomorphism from $G$ to a finite group with $m$ elements. Then $f(t^m)=1$, and hence $f(x_0)=f(t^mx_0t^{-m})=f(x_m)$.
Since $m\geq1$, the elements $x_m$ and $y_0$ commute. So $f([x_0,y_0])=[f(x_m),f(y_0)]=f([x_m,y_0])=1$. But $[x_0,y_0]\neq1$, because its
value at $0$ is $[x,y]\neq1$. So $G$ is not residually finite.
:::

(sec-residually-finite-automorphisms)=
## Homomorphisms to finite groups and automorphisms

:::{prf:lemma} Homomorphisms to a finite group
:label: lem-homomorphisms-to-a-finite-group

Let $G$ be a group that is generated by a finite set $X$, and let $F$ be a finite group.

1. There are at most $|F|^{|X|}$ homomorphisms from $G$ to $F$.
1. Let $K$ be the intersection of the kernels of all homomorphisms from $G$ to $F$. Then $K$ is a normal subgroup of finite index in $G$,
   and $\alpha(K)=K$ for every automorphism $\alpha$ of $G$.
:::

:::{prf:proof}
(1) A homomorphism from $G$ to $F$ is determined by its restriction to the generating set $X$, and there are $|F|^{|X|}$ maps from $X$ to
$F$.

(2) Let $\Phi$ be the set of all homomorphisms from $G$ to $F$, which is finite by (1). The group $K$ is the kernel of the homomorphism
$g\mapsto(f(g))_{f\in\Phi}$ from $G$ to the finite group $\prod_{f\in\Phi}F$. So it is a normal subgroup of finite index. Let $\alpha$ be an
automorphism of $G$. The map $f\mapsto f\circ\alpha^{-1}$ is a permutation of $\Phi$, with the inverse $f\mapsto f\circ\alpha$. Since
$\alpha(\ker f)=\ker(f\circ\alpha^{-1})$, the group $\alpha(K)$ is the intersection of the kernels of the homomorphisms $f\circ\alpha^{-1}$
with $f\in\Phi$, which is $K$.
:::

:::{prf:theorem} Automorphism groups and semidirect products
:label: thm-automorphisms-residually-finite

Let $G$ be a finitely generated residually finite group.

1. The group $\operatorname{Aut}(G)$ of the automorphisms of $G$ is residually finite.
1. Let $P$ be a group that has $G$ as a normal subgroup, and let $Q$ be a residually finite subgroup of $P$ with $P=GQ$ and $G\cap Q=\{1\}$.
   Then $P$ is residually finite.
:::

:::{prf:proof}
Let $h\in G$ with $h\neq1$. There is a homomorphism $f$ from $G$ to a finite group $F$ with $f(h)\neq1$. Let $K$ be the intersection of the
kernels of all homomorphisms from $G$ to $F$. Then $h\notin K$. By {prf:ref}`lem-homomorphisms-to-a-finite-group` the group $K$ is a normal
subgroup of finite index in $G$, and $\alpha(K)=K$ for every $\alpha\in\operatorname{Aut}(G)$.

(1) Let $\alpha\in\operatorname{Aut}(G)$ be not the identity. There is a $g\in G$ with $\alpha(g)\neq g$. We choose $K$ as above for
$h=g^{-1}\alpha(g)$. Every $\beta\in\operatorname{Aut}(G)$ induces an automorphism $\overline{\beta}$ of $G/K$, because $\beta(K)=K$, and
$\beta\mapsto\overline{\beta}$ is a homomorphism from $\operatorname{Aut}(G)$ to the finite group $\operatorname{Aut}(G/K)$. Since
$g^{-1}\alpha(g)\notin K$, we have $\overline{\alpha}(gK)\neq gK$. So $\overline{\alpha}$ is not the identity.

(2) Every element of $P$ has exactly one representation $hq$ with $h\in G$ and $q\in Q$, and $hq\mapsto q$ is a homomorphism from $P$ to
$Q$, because $G$ is a normal subgroup. Let $p=hq$ be an element of $P$ other than $1$. If $q\neq1$, then there is a homomorphism from $Q$ to
a finite group that does not take $q$ to $1$. Its composition with $P\to Q$ does not take $p$ to $1$.

If $q=1$, then $p=h\neq1$, and we choose $K$ as above for $h$. For $u\in P$ the map $g\mapsto ugu^{-1}$ is an automorphism of $G$. So
$uKu^{-1}=K$, and $K$ is a normal subgroup of $P$. The group $P/K$ is the product of its finite normal subgroup $G/K$ and its subgroup
$QK/K$. So $QK/K$ has at most $[G:K]$ cosets in $P/K$. It is isomorphic to $Q$, since $Q\cap K=\{1\}$. By
{prf:ref}`prop-residually-finite-permanence`(3) the group $P/K$ is residually finite. As $hK\neq K$, there is a homomorphism from $P/K$ to a
finite group that does not take $hK$ to $1$, and its composition with $P\to P/K$ does not take $p$ to $1$.
:::

In (2) the group $P$ is a semidirect product of $G$ and $Q$. The hypothesis that $G$ is finitely generated cannot be omitted there: in
{prf:ref}`ex-extension-not-residually-finite` the residually finite group $B$ and the infinite cyclic group that is generated by $t$ have a
semidirect product that is not residually finite. It follows that $B$ is not finitely generated.

(sec-hopfian-groups)=
## Hopfian groups

:::{prf:definition} Hopfian group
:label: def-hopfian-group

A group $G$ is *Hopfian* if every surjective homomorphism from $G$ to $G$ is injective.
:::

Equivalently, $G$ is not isomorphic to $G/N$ for any normal subgroup $N\neq\{1\}$ of $G$. Indeed, if $\varphi\colon G\to G$ is surjective
with the kernel $N$, then $G/N$ is isomorphic to $G$. Conversely, the composition of the quotient map $G\to G/N$ with an isomorphism from
$G/N$ to $G$ is a surjective homomorphism from $G$ to $G$ with the kernel $N$.

:::{prf:example} Hopfian and other groups
:label: ex-hopfian-groups

1. Finite groups are Hopfian, because a surjective map from a finite set to itself is injective. Simple groups are Hopfian: if $G$ is simple
   and $\varphi\colon G\to G$ is surjective, then $\ker\varphi\neq G$, since $G\neq\{1\}$, and so $\ker\varphi=\{1\}$.
1. The additive group $\mathbb{Q}$ is Hopfian. A homomorphism $\varphi\colon\mathbb{Q}\to\mathbb{Q}$ satisfies $\varphi(x)=x\varphi(1)$ for
   all $x\in\mathbb{Q}$, because $n\varphi(m/n)=\varphi(m)=m\varphi(1)$ for all integers $m$ and $n\geq1$. If $\varphi$ is surjective, then
   $\varphi(1)\neq0$, and $\varphi$ is injective. So $\mathbb{Q}$ is a Hopfian group that is not residually finite
   ({prf:ref}`ex-not-residually-finite`).
1. Let $S$ be an infinite set, and let $s_0,s_1,s_2,\dots$ be distinct elements of $S$. The homomorphism from $F(S)$ to $F(S)$ that takes
   $s_0$ to $1$, $s_{i+1}$ to $s_i$ for $i\geq0$, and every other element of $S$ to itself is surjective, and $s_0$ is in its kernel. So
   $F(S)$ is not Hopfian, but it is residually finite by {prf:ref}`prop-free-groups-residually-finite`. In the same way the direct sum of
   infinitely many copies of $\mathbb{Z}$ is not Hopfian. It is residually finite by {prf:ref}`prop-abelian-residually-finite` and
   {prf:ref}`prop-residually-finite-permanence`.
1. The additive group $\mathbb{Q}/\mathbb{Z}$ is neither Hopfian nor residually finite. The homomorphism $x\mapsto2x$ is surjective, and the
   class of $\frac12$ is in its kernel. The second statement is in {prf:ref}`ex-not-residually-finite`.
:::

:::{prf:theorem} Finitely generated residually finite groups are Hopfian
:label: thm-residually-finite-hopfian

Let $G$ be a finitely generated group, and let $\varphi\colon G\to G$ be a surjective homomorphism.

1. If $k\in\ker\varphi$, then $f(k)=1$ for every homomorphism $f$ from $G$ to a finite group.
1. If $G$ is residually finite, then $\varphi$ is an isomorphism. So every finitely generated residually finite group is Hopfian.
:::

:::{prf:proof}
(1) Let $F$ be a finite group. By {prf:ref}`lem-homomorphisms-to-a-finite-group`(1) the set $\Phi$ of the homomorphisms from $G$ to $F$ is
finite. The map $f\mapsto f\circ\varphi$ from $\Phi$ to $\Phi$ is injective, because $\varphi$ is surjective. So it is bijective. Hence for
every $f\in\Phi$ there is an $f'\in\Phi$ with $f=f'\circ\varphi$, and $f(k)=f'(\varphi(k))=f'(1)=1$ for $k\in\ker\varphi$.

(2) If $\ker\varphi$ contained an element $k\neq1$, there would be a homomorphism $f$ from $G$ to a finite group with $f(k)\neq1$, in
contradiction to (1).
:::

Neither hypothesis on $G$ can be omitted. The free groups with infinite bases in {prf:ref}`ex-hopfian-groups` are residually finite and not
Hopfian, and {prf:ref}`prop-baumslag-solitar-non-hopfian` gives a group with two generators that is not Hopfian. The converse is false: the
group $\mathbb{Q}$ is Hopfian and not residually finite.

:::{prf:corollary} Free groups and groups of matrices
:label: cor-hopfian-groups

1. Finitely generated abelian groups, free groups with finite bases, and finitely generated subgroups of $\operatorname{GL}_n(R)$, where $R$
   is a commutative ring and $n\geq1$, are Hopfian.
1. Let $G$ be a free group with a basis of $n$ elements, or a free abelian group with a basis of $n$ elements, where $n\geq0$. Then every
   generating set of $G$ with $n$ elements is a basis of $G$.
:::

:::{prf:proof}
(1) These groups are finitely generated, and they are residually finite by {prf:ref}`prop-abelian-residually-finite` and
{prf:ref}`prop-free-groups-residually-finite` and by {prf:ref}`thm-malcev-linear-groups`. So {prf:ref}`thm-residually-finite-hopfian`
applies.

(2) Let $S$ be a basis with $n$ elements, and let $Y$ be a generating set with $n$ elements. A bijection from $S$ to $Y$ extends to a
homomorphism $\varphi\colon G\to G$. It is surjective, because its image contains $Y$. By (1) it is an automorphism of $G$. So it takes the
basis $S$ to a basis, and $\varphi(S)=Y$.
:::

:::{prf:corollary} Epimorphisms in both directions
:label: cor-mutual-epimorphisms

Let $G$ and $H$ be groups, and let $p\colon G\to H$ and $q\colon H\to G$ be surjective homomorphisms. If $G$ is Hopfian, in particular if
$G$ is finitely generated and residually finite, then $p$ and $q$ are isomorphisms.
:::

:::{prf:proof}
By {prf:ref}`thm-residually-finite-hopfian` a finitely generated residually finite group is Hopfian. So let $G$ be Hopfian. The homomorphism
$q\circ p\colon G\to G$ is surjective, and so it is injective. Hence $p$ is injective, and $p$ is an isomorphism. Then $q=(q\circ p)\circ
p^{-1}$ is a composition of isomorphisms.
:::

No hypothesis on $H$ is needed. If $G$ is not Hopfian, the statement fails already for $H=G$, with a surjective homomorphism $p$ that is not
injective and the identity for $q$.

(sec-non-hopfian-group)=
## A group with two generators and one relation that is not Hopfian

:::{prf:proposition} A Baumslag–Solitar group
:label: prop-baumslag-solitar-non-hopfian

Let $G$ be the group with the presentation $\langle a,t\mid ta^2t^{-1}=a^3\rangle$, and denote the images of the generators in $G$ by $a$
and $t$ as well. There is a surjective homomorphism $\varphi\colon G\to G$ with $\varphi(a)=a^2$ and $\varphi(t)=t$, and the element

$$
w=[tat^{-1},a]
$$

of $G$ is in its kernel and is not $1$. So $G$ is a finitely presented group that is not Hopfian and not residually finite. Every
homomorphism from $G$ to a finite group takes $w$ to $1$.
:::

:::{prf:proof}
In $G$ we have $ta^4t^{-1}=(ta^2t^{-1})^2=a^6=(a^2)^3$. So the elements $a^2$ and $t$ satisfy the relation of the presentation, and by
{prf:ref}`thm-von-dyck` there is a homomorphism $\varphi\colon G\to G$ with $\varphi(a)=a^2$ and $\varphi(t)=t$. Its image contains $t$ and
$a^2$, and so it contains $ta^2t^{-1}=a^3$ and $a=a^3a^{-2}$. Hence $\varphi$ is surjective. Moreover
$\varphi(w)=[ta^2t^{-1},a^2]=[a^3,a^2]=1$.

To show that $w\neq1$, we let $G$ act on the set $Z=\mathbb{Z}\times\mathbb{N}$. Let $\alpha$ be the permutation of $Z$ with
$\alpha(i,n)=(i+1,n)$. Let $\sigma$ be a bijection from $\{0,1\}\times\mathbb{N}$ to $\{0,1,2\}\times\mathbb{N}$ with

$$
\sigma(0,0)=(0,0),\qquad\sigma(1,0)=(0,1),\qquad\sigma(0,1)=(1,0),\qquad\sigma(1,1)=(2,0).
$$

There is such a bijection, because the complements of the four points and of their four images are countable and infinite. Every integer has
exactly one representation $2k+c$ with $k\in\mathbb{Z}$ and $c\in\{0,1\}$, and exactly one representation $3k+d$ with $k\in\mathbb{Z}$ and
$d\in\{0,1,2\}$. So there is a permutation $\theta$ of $Z$ with

$$
\theta(2k+c,n)=(3k+d,m)\qquad\text{if }k\in\mathbb{Z}\text{ and }\sigma(c,n)=(d,m).
$$

With the same notation

$$
\theta\alpha^2(2k+c,n)=\theta(2(k+1)+c,n)=(3(k+1)+d,m)=\alpha^3\theta(2k+c,n).
$$

So $\theta\alpha^2\theta^{-1}=\alpha^3$. By {prf:ref}`thm-von-dyck` there is a homomorphism from $G$ to the group of the permutations of $Z$
that takes $a$ to $\alpha$ and $t$ to $\theta$.

Let $\beta=\theta\alpha\theta^{-1}$. From the values of $\sigma$, with $k=0$, we get $\theta(0,0)=(0,0)$, $\theta(1,0)=(0,1)$,
$\theta(0,1)=(1,0)$, and $\theta(1,1)=(2,0)$. Hence

$$
\alpha\beta(0,0)=\alpha\theta\alpha(0,0)=\alpha\theta(1,0)=\alpha(0,1)=(1,1),
$$

$$
\beta\alpha(0,0)=\beta(1,0)=\theta\alpha(0,1)=\theta(1,1)=(2,0).
$$

So $\alpha\beta\neq\beta\alpha$, and the image $[\beta,\alpha]$ of $w$ is not the identity. Therefore $w\neq1$.

It follows that $\varphi$ is surjective and not injective, and $G$ is not Hopfian. As $w\in\ker\varphi$,
{prf:ref}`thm-residually-finite-hopfian` gives the last statement, and it shows that the finitely generated group $G$ is not residually
finite.
:::

By {prf:ref}`thm-malcev-linear-groups` the group $G$ of {prf:ref}`prop-baumslag-solitar-non-hopfian` is not isomorphic to a subgroup of
$\operatorname{GL}_n(R)$ for any commutative ring $R$ and any $n\geq1$. The element $w$ is a nontrivial element that no finite quotient of
$G$ can detect.

% history

Hopf proved in 1931, with topological arguments, that the fundamental groups of closed orientable surfaces are not isomorphic to proper
quotients of themselves {cite:p}`Hopf1931Flaechen`, (p. 52 of {cite}`CeccheriniSilbersteinCoornaert2010`). Hopfian groups are named after
him. He asked whether a finitely generated group can be isomorphic to a proper quotient of itself. The question is recorded in a paper of
Magnus of 1935, where the free groups with finite bases are shown to be Hopfian {cite:p}`Magnus1935` (see the account of Linton and
Nyberg-Brodda pp. 38–39 of {cite}`LintonNybergBrodda2025`). For free groups the result can also be derived from the transformations that
Nielsen introduced in 1921 {cite:p}`Nielsen1921`, (p. 14 of {cite}`LyndonSchupp2001`). That free groups are residually finite was proved by
Levi in 1933 {cite:p}`Levi1933`, according to (p. 34 of {cite}`LintonNybergBrodda2025`) and to the notes of Ceccherini-Silberstein and
Coornaert (p. 52 of {cite}`CeccheriniSilbersteinCoornaert2010`).

In 1940 Mal'cev called a group $G$ the limit of a sequence $G_1,G_2,\dots$ of groups if there are homomorphisms $G\to G_i$ such that every
element of $G$ other than $1$ has a nontrivial image in all but finitely many of the $G_i$ (p. 415 of {cite}`Malcev1940`). He proved that
every finitely generated group of matrices over a field is the limit of finite groups of matrices of the same size (Theorems VII and VIII,
pp. 416–417 of {cite}`Malcev1940`), and he concluded that such a group is not simple if it is infinite (p. 417 of {cite}`Malcev1940`). He
also showed that no finitely generated group of matrices over a field is isomorphic to a proper quotient of itself (Theorem XII, p. 420 of
{cite}`Malcev1940`). His proof of this uses ascending chains of normal subgroups and not finite quotients.
{prf:ref}`thm-residually-finite-hopfian`, for all finitely generated residually finite groups, is not stated in that paper, but it is
commonly attributed to Mal'cev, for example in (6.1.11, p. 165 of {cite}`Robinson1996`) and (p. 52 of
{cite}`CeccheriniSilbersteinCoornaert2010`). The proof of {prf:ref}`thm-malcev-linear-groups` for integral domains by means of finite
quotients of rings is in the appendix by Nica to the book of Druţu and Kapovich (p. 780 of {cite}`DrutuKapovich2018`), which states the
theorem for all commutative rings (Theorem 7.115, p. 247 of {cite}`DrutuKapovich2018`). The argument with annihilators and Krull's
intersection theorem on this page covers rings with zero divisors.

The words “residually finite” belong to a general terminology of P. Hall, which Gruenberg used in 1957 in his study of soluble groups (p. 29
of {cite}`Gruenberg1957`). Gruenberg proved that free products of residually finite groups are residually finite {cite:p}`Gruenberg1957`,
(Theorem 7.114, p. 247 of {cite}`DrutuKapovich2018`). Baumslag proved in 1963 that the automorphism group of a finitely generated residually
finite group is residually finite {cite:p}`Baumslag1963`, (Theorem IV.4.8, p. 196 of {cite}`LyndonSchupp2001`). Residual finiteness also has
an algorithmic side: a finitely presented residually finite group has a solvable word problem (Theorem IV.4.6, p. 195 of
{cite}`LyndonSchupp2001`).

The first finitely generated group that is not Hopfian was found by B. H. Neumann in 1950 {cite:p}`Neumann1950`, and Higman gave a finitely
presented one in 1951 {cite:p}`Higman1951`, (p. 39 of {cite}`LintonNybergBrodda2025`). In 1962 Baumslag and Solitar found examples with two
generators and one relation {cite:p}`BaumslagSolitar1962`, among them the group of {prf:ref}`prop-baumslag-solitar-non-hopfian` (see p. 197
of {cite}`LyndonSchupp2001` and pp. 40–41 of {cite}`LintonNybergBrodda2025`). Lyndon and Schupp derive $w\neq1$ from Britton's lemma, and
the action on $\mathbb{Z}\times\mathbb{N}$ replaces this lemma here. For integers $m$ and $n$ other than $0$ let $G_{m,n}$ be the group with
the generators $a$ and $t$ and the relation $ta^mt^{-1}=a^n$. Meskin proved in 1972 that $G_{m,n}$ is residually finite if and only if
$|m|=1$, $|n|=1$, or $|m|=|n|$, and so corrected a statement of Baumslag and Solitar {cite:p}`Meskin1972`, (p. 41 of
{cite}`LintonNybergBrodda2025`). The group $G_{2,4}$ is Hopfian and not residually finite (p. 52 of
{cite}`CeccheriniSilbersteinCoornaert2010`).

Two preprints of Lupini, which have not been refereed, use facts of this page. The preprint {cite:p}`LupiniEpimorphism2026` on the
algorithmic search for epimorphisms onto finitely generated groups with an abelian subgroup of finite index recognises isomorphic groups by
epimorphisms in both directions, as in {prf:ref}`cor-mutual-epimorphisms`. The preprint {cite:p}`LupiniOperatorPlanes2026` on operator
spaces uses the finite quotients of $\operatorname{SL}_3(\mathbb{Z})$ ({prf:ref}`prop-sln-residually-finite`) to find infinitely many
irreducible representations of finite dimension. No statement of this page depends on these preprints.

% formalisation-note

Residually finite groups are formalised in Mathlib by Thomas Browning in `Mathlib/GroupTheory/ResiduallyFinite.lean`, where the definition
is condition (2) of {prf:ref}`prop-residually-finite-characterisations`. The file also shows that finite groups, subgroups of residually
finite groups, and products of two residually finite groups are residually finite. The criterion with the profinite completion is in the
file `Completion.lean`, by Adam Topaz, in the directory `Mathlib/Topology/Algebra/Category/ProfiniteGrp`. Tau Ceti has
{prf:ref}`thm-residually-finite-hopfian`(2) in `TauCeti/GroupTheory/ResiduallyFinite.lean`, the residual finiteness of free groups in
`TauCeti/GroupTheory/FreeGroup/ResiduallyP.lean`, bases of free groups with finitely many elements in
`TauCeti/GroupTheory/FreeGroup/Hopfian.lean`, and the congruence subgroups of $\operatorname{SL}_n$ in the file `Congruence/Kernel.lean` of
the directory `TauCeti/LinearAlgebra/Matrix/SpecialLinearGroup` (all by the Tau Ceti contributors). There is no word for Hopfian groups in
these files: the theorems say that a surjective endomorphism is injective. The passage to a group with a residually finite subgroup of
finite index, Mal'cev's theorem on linear groups, the theorem on automorphism groups, and the group of
{prf:ref}`prop-baumslag-solitar-non-hopfian` are not covered by the linked declarations.
