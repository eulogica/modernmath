(sec-group-actions)=
# Group actions and the class equation

A group acts on a set when each of its elements permutes the points of the set, and products in the group correspond to compositions of
permutations. Such an action divides the set into orbits. The size of an orbit is the index of a subgroup, the stabiliser of a point of the
orbit. For finite groups this fact makes it possible to prove theorems by counting. For example, the rotations of a cube can move any
vertex to any other, and the stabiliser of a vertex consists of the three rotations about the diagonal through this vertex. So the group of
rotations has $8\cdot3=24$ elements.

Every group acts on itself by conjugation, and then the orbits are the conjugacy classes. Counting the elements of a finite group class by
class gives the class equation, and counting pairs of commuting elements gives the number of classes. The last theorem of the page is
Cauchy's theorem: if a prime number $p$ divides the order of a finite group, then the group has an element of order $p$.

This page contains the following statements.

* {prf:ref}`thm-lagrange`: Lagrange's theorem on the order and the index of a subgroup.
* {prf:ref}`def-transitive-faithful`: transitive actions, faithful actions, and fixed points.
* {prf:ref}`thm-orbit-stabiliser`: the orbit–stabiliser theorem.
* {prf:ref}`prop-transitive-actions-cosets`: every transitive action is an action on cosets.
* {prf:ref}`prop-subgroup-core`: the core of a subgroup.
* {prf:ref}`cor-smallest-prime-index`: subgroups whose index is the smallest prime divisor of the order.
* {prf:ref}`thm-orbit-counting`: the number of orbits.
* {prf:ref}`def-conjugacy-class`: conjugacy classes, centralisers, and normalisers.
* {prf:ref}`prop-number-of-conjugates`: the number of conjugates of an element or of a subgroup.
* {prf:ref}`thm-class-equation`: the class equation.
* {prf:ref}`thm-commuting-pairs`: the number of commuting pairs.
* {prf:ref}`thm-cauchy-prime-order`: Cauchy's theorem on elements of prime order.
* {prf:ref}`ex-alternating-group-four`: a group of order $12$ without a subgroup of order $6$.

Groups are written multiplicatively with identity $1$. They may be infinite, unless a statement says that they are finite. The number of
elements of a set $X$ is denoted by $|X|$, and it is a cardinal number if $X$ is infinite. The number $|G|$ is the *order* of the group
$G$. For a subgroup $H$ of $G$ let $G/H$ be the set of the left cosets $gH$ with $g\in G$. The *index* of $H$ in $G$ is
$[G:H]=|G/H|$. It is also the number of right cosets $Hg$, because $g\mapsto g^{-1}$ induces a bijection from the left cosets to the right
cosets. Actions, orbits $G\cdot x$, and stabilisers $G_x$ are those of {prf:ref}`def-g-space` and {prf:ref}`def-orbits`, for groups and
sets without a topology. The group $\operatorname{Sym}(X)$ consists of all permutations of $X$, with the product
$(\sigma\tau)(x)=\sigma(\tau(x))$, and $S_n=\operatorname{Sym}(\{1,\dots,n\})$.

:::{prf:theorem} Lagrange's theorem
:label: thm-lagrange

Let $H$ be a subgroup of a group $G$.

1. Every left coset of $H$ has $|H|$ elements, and $|G|=[G:H]\cdot|H|$. In particular, if $G$ is finite, then $|H|$ and $[G:H]$ divide
   $|G|$.
1. If $K$ is a subgroup of $H$, then $[G:K]=[G:H]\cdot[H:K]$.
1. If $G$ is finite, then the order of every element $g$ of $G$ divides $|G|$, and $g^{|G|}=1$.

:::

:::{prf:proof}
Two left cosets of $H$ are equal or disjoint. Let $T\subseteq G$ be a set that contains exactly one element of every left coset of $H$.

(1) The map $h\mapsto gh$ is a bijection from $H$ to $gH$. Every element of $G$ lies in $tH$ for exactly one $t\in T$, so it can be written
as $th$ with $t\in T$ and $h\in H$ in exactly one way. Hence $|G|=|T|\cdot|H|$.

(2) Let $U\subseteq H$ be a set that contains exactly one element of every left coset of $K$ in $H$. If $g=th$ with $t\in T$ and $h\in H$,
and if $h\in uK$ with $u\in U$, then $gK=tuK$. Let $tuK=t'u'K$ with $t,t'\in T$ and $u,u'\in U$. Then $tH=t'H$, so $t=t'$. It follows that
$uK=u'K$, and so $u=u'$. Hence $(t,u)\mapsto tuK$ is a bijection from $T\times U$ to $G/K$.

(3) The order $m$ of $g$ is the order of the subgroup $\{1,g,\dots,g^{m-1}\}$. It divides $|G|$ by (1), and $g^m=1$.
:::

:::{prf:definition} Transitive actions, faithful actions, and fixed points
:label: def-transitive-faithful

Let a group $G$ act on a set $X$. The action is *transitive* if $X$ is not empty and $G\cdot x=X$ for one, and hence for every,
$x\in X$. The *kernel* of the action is the set of all $g\in G$ with $g\cdot x=x$ for every $x\in X$. It is the intersection of the
stabilisers. The action is *faithful* if its kernel is $\{1\}$. For $g\in G$ let $X^g=\{x\in X:g\cdot x=x\}$. The *fixed points*
of the action are the elements of the set $X^G=\bigcap_{g\in G}X^g$.
:::

For $g\in G$ the map $\pi(g)\colon x\mapsto g\cdot x$ is a permutation of $X$, because $\pi(g^{-1})$ is its inverse, and
$\pi\colon G\to\operatorname{Sym}(X)$ is a homomorphism. Conversely, every homomorphism $\pi\colon G\to\operatorname{Sym}(X)$ defines an
action of $G$ on $X$ by $g\cdot x=\pi(g)(x)$. So an action of $G$ on $X$ is the same as a homomorphism from $G$ to $\operatorname{Sym}(X)$.
The kernel of the action is the kernel of this homomorphism. In particular it is a normal subgroup, and a group that acts faithfully on
$X$ is isomorphic to a subgroup of $\operatorname{Sym}(X)$.

:::{prf:theorem} Orbit–stabiliser theorem
:label: thm-orbit-stabiliser

Let a group $G$ act on a set $X$.

1. If $x\in X$, then $|G\cdot x|=[G:G_x]$ and $|G|=|G\cdot x|\cdot|G_x|$. In particular, if $G$ is finite, then the number of elements of
   every orbit divides $|G|$.
1. If $R\subseteq X$ contains exactly one element of every orbit, then $|X|=\sum_{x\in R}[G:G_x]$.

:::

:::{prf:proof}
(1) By {prf:ref}`def-orbits` the map $gG_x\mapsto g\cdot x$ is a bijection from $G/G_x$ to $G\cdot x$. The second equation follows from
{prf:ref}`thm-lagrange`(1).

(2) The set $X$ is the disjoint union of the orbits $G\cdot x$ with $x\in R$. Now apply (1).
:::

:::{prf:proposition} Transitive actions and cosets
:label: prop-transitive-actions-cosets

Let $G$ be a group.

1. Let $H$ be a subgroup of $G$. The group $G$ acts transitively on $G/H$ by $g\cdot aH=gaH$, and the stabiliser of $aH$ is $aHa^{-1}$.
1. Let $G$ act transitively on a set $X$, and let $x\in X$. Then $gG_x\mapsto g\cdot x$ is a bijective $G$-map from $G/G_x$ to $X$.
1. Let $H$ and $K$ be subgroups of $G$. There is a bijective $G$-map from $G/H$ to $G/K$ if and only if $H=gKg^{-1}$ for some $g\in G$.

:::

:::{prf:proof}
(1) If $aH=bH$, then $gaH=gbH$, so the action is well defined. It is transitive because $aH=a\cdot H$. We have $gaH=aH$ if and only if
$a^{-1}ga\in H$.

(2) The map is a bijection onto $G\cdot x=X$ by {prf:ref}`def-orbits`, and $(hg)\cdot x=h\cdot(g\cdot x)$.

(3) Let $f\colon G/H\to G/K$ be a bijective $G$-map, and let $f(H)=gK$. An element of $G$ fixes $H\in G/H$ if and only if it fixes $f(H)$.
By (1) these stabilisers are $H$ and $gKg^{-1}$, so they are equal. Conversely, let $H=gKg^{-1}$. By (1) this is the stabiliser of the point
$gK$ of $G/K$, and (2) gives a bijective $G$-map from $G/H$ to $G/K$.
:::

:::{prf:proposition} The core of a subgroup
:label: prop-subgroup-core

Let $H$ be a subgroup of a group $G$. The *core* of $H$ in $G$ is the intersection $H_G=\bigcap_{g\in G}gHg^{-1}$.

1. The core $H_G$ is the kernel of the action of $G$ on $G/H$. It is the largest normal subgroup of $G$ that is contained in $H$.
1. The group $G/H_G$ is isomorphic to a subgroup of $\operatorname{Sym}(G/H)$. If the index $n=[G:H]$ is finite, then $[G:H_G]$ is finite
   and divides $n!$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-transitive-actions-cosets`(1) the stabilisers of the points of $G/H$ are the conjugates of $H$. So $H_G$ is the
kernel of the action. It is a normal subgroup, and $H_G\subseteq H$. If $N$ is a normal subgroup of $G$ with $N\subseteq H$, then
$N=gNg^{-1}\subseteq gHg^{-1}$ for all $g\in G$, so $N\subseteq H_G$.

(2) The action defines a homomorphism from $G$ to $\operatorname{Sym}(G/H)$ with kernel $H_G$. This proves the first claim. If $n$ is finite,
then $\operatorname{Sym}(G/H)$ has $n!$ elements, and the second claim follows from {prf:ref}`thm-lagrange`(1).
:::

For $H=\{1\}$ the core is trivial. So the action of $G$ on itself by left multiplication is faithful, and $G$ is isomorphic to a subgroup of
$\operatorname{Sym}(G)$. This is Cayley's theorem ({prf:ref}`cor-cayley`). In particular, every finite group of order $n$ is isomorphic to
a subgroup of $S_n$.

:::{prf:corollary} Subgroups of smallest prime index
:label: cor-smallest-prime-index

Let $G$ be a finite group, let $p$ be the smallest prime number that divides $|G|$, and let $H$ be a subgroup of index $p$. Then $H$ is a
normal subgroup of $G$. In particular, every subgroup of index $2$ of a finite group is normal.
:::

:::{prf:proof}
By {prf:ref}`prop-subgroup-core`(2) the index $m=[G:H_G]$ divides $p!$. It also divides $|G|$, so no prime number smaller than $p$
divides $m$. The number $p!$ is the product of $p$ and of $(p-1)!$, and all prime divisors of $(p-1)!$ are smaller than $p$. Hence $m$ divides
$p$. By {prf:ref}`thm-lagrange`(2) we have $m=p\cdot[H:H_G]$, so $H=H_G$.
:::

A subgroup $H$ of index $2$ is normal in infinite groups as well, because $G\setminus H$ is both a left coset and a right coset of $H$.

:::{prf:theorem} Orbit counting
:label: thm-orbit-counting

Let a finite group $G$ act on a finite set $X$.

1. The number of orbits is the average number of points that an element of $G$ fixes, that is,

   $$
   \frac{1}{|G|}\sum_{g\in G}|X^g|.
   $$

1. If the action is transitive and $X$ has at least two elements, then some $g\in G$ has no fixed point, that is, $X^g=\varnothing$.
1. If $H$ is a subgroup of $G$ and $H\ne G$, then the conjugates $gHg^{-1}$ with $g\in G$ do not cover $G$.

:::

:::{prf:proof}
(1) We count the pairs $(g,x)\in G\times X$ with $g\cdot x=x$ in two ways. Their number is
$$
\sum_{g\in G}|X^g|=\sum_{x\in X}|G_x|=\sum_{x\in X}\frac{|G|}{|G\cdot x|},
$$
where the last equation is {prf:ref}`thm-orbit-stabiliser`(1). For an orbit $Y$ the sum of $1/|G\cdot x|$ over the elements $x$ of $Y$ is
$1$. So the right-hand side is $|G|$ times the number of orbits.

(2) By (1) the average of the numbers $|X^g|$ is $1$. Since $|X^1|=|X|\ge2$, one of these numbers is smaller than $1$.

(3) By {prf:ref}`prop-transitive-actions-cosets`(1) the group $G$ acts transitively on $G/H$, and the stabilisers are the conjugates
of $H$. The set $G/H$ has at least two elements. So by (2) some element of $G$ lies in no conjugate of $H$.
:::

Part (1) is often called *Burnside's lemma*, or the *Cauchy–Frobenius lemma*. It gives, for example, the number of colourings of the faces of a cube
with a given number of colours, where two colourings that differ by a rotation are counted as one.

:::{prf:definition} Conjugacy classes, centralisers, and normalisers
:label: def-conjugacy-class

Let $G$ be a group. Then $G$ acts on the set $G$ by *conjugation*, $g\cdot x=gxg^{-1}$. The orbits of this action are the
*conjugacy classes* of $G$, and two elements in the same class are *conjugate*. The stabiliser of $x$ is the *centraliser*
$C_G(x)=\{g\in G:gx=xg\}$. The set of fixed points is the *centre* $Z(G)$. It consists of the elements whose conjugacy class has only
one element, and it is also the kernel of the action. The centraliser of a subset $S$ of $G$ is $C_G(S)=\bigcap_{x\in S}C_G(x)$.

In the same way $G$ acts on the set of its subgroups by $g\cdot H=gHg^{-1}$. Two subgroups in the same orbit are *conjugate*. The
stabiliser of $H$ is the *normaliser* $N_G(H)=\{g\in G:gHg^{-1}=H\}$. It is the largest subgroup of $G$ in which $H$ is a normal
subgroup.
:::

:::{prf:proposition} Number of conjugates
:label: prop-number-of-conjugates

Let $G$ be a group, let $x\in G$, and let $H$ be a subgroup of $G$.

1. The number of conjugates of $x$ is $[G:C_G(x)]$.
1. The number of conjugates of $H$ is $[G:N_G(H)]$. If $H$ has finite index, then this number is finite, and it divides $[G:H]$.
1. The centraliser $C_G(H)$ is a normal subgroup of $N_G(H)$. The group $N_G(H)/C_G(H)$ is isomorphic to a subgroup of the group
   $\operatorname{Aut}(H)$ of all automorphisms of $H$.

:::

:::{prf:proof}
The equations in (1) and (2) are {prf:ref}`thm-orbit-stabiliser`(1) for the two actions by conjugation. The last claim of (2) follows from
$H\subseteq N_G(H)$ and {prf:ref}`thm-lagrange`(2). For (3) consider the homomorphism from $N_G(H)$ to $\operatorname{Aut}(H)$ that maps
$g$ to the automorphism $h\mapsto ghg^{-1}$. Its kernel is $C_G(H)$, because $C_G(H)\subseteq N_G(H)$.
:::

:::{prf:theorem} Class equation
:label: thm-class-equation

Let $G$ be a finite group, and let $x_1,\dots,x_r$ contain exactly one element of every conjugacy class of $G$ that has at least two
elements. Then
$$
|G|=|Z(G)|+\sum_{i=1}^r[G:C_G(x_i)].
$$
Every number $[G:C_G(x_i)]$ is a divisor of $|G|$ and is larger than $1$.
:::

:::{prf:proof}
The group $G$ is the disjoint union of its conjugacy classes. The classes with one element are the sets $\{x\}$ with $x\in Z(G)$. The class of
$x_i$ has $[G:C_G(x_i)]$ elements by {prf:ref}`prop-number-of-conjugates`(1), and this number divides $|G|$ by
{prf:ref}`thm-lagrange`(1).
:::

:::{prf:theorem} Number of commuting pairs
:label: thm-commuting-pairs

Let $G$ be a finite group with $k$ conjugacy classes. The number of pairs $(g,h)\in G\times G$ with $gh=hg$ is $k\cdot|G|$. So the
probability that two elements of $G$ commute, if they are chosen at random and independently of each other, is $k/|G|$.
:::

:::{prf:proof}
We apply {prf:ref}`thm-orbit-counting`(1) to the action of $G$ on itself by conjugation. The number of orbits is $k$, and the points that
$g$ fixes are the elements $h$ with $gh=hg$. So $k\cdot|G|$ is the number of pairs $(g,h)$ with $gh=hg$. There are $|G|^2$ pairs in all.
:::

:::{prf:theorem} Cauchy's theorem on elements of prime order
:label: thm-cauchy-prime-order

Let $G$ be a finite group, and let $p$ be a prime number that divides $|G|$. Then the number of elements $g$ of $G$ with $g^p=1$ is divisible
by $p$. In particular $G$ has an element of order $p$.
:::

:::{prf:proof}
Let $X$ be the set of all $(g_1,\dots,g_p)\in G^p$ with $g_1g_2\cdots g_p=1$. The elements $g_1,\dots,g_{p-1}$ can be chosen arbitrarily, and
they determine $g_p$. So $|X|=|G|^{p-1}$, and this number is divisible by $p$ because $p-1\ge1$. If $(g_1,\dots,g_p)\in X$, then
$$
g_2\cdots g_pg_1=g_1^{-1}(g_1g_2\cdots g_p)g_1=1.
$$
Hence $\sigma(g_1,\dots,g_p)=(g_2,\dots,g_p,g_1)$ defines a permutation $\sigma$ of $X$ with $\sigma^p=1$. So the cyclic group $C$ of order $p$
acts on $X$, and a generator of $C$ acts as $\sigma$. By {prf:ref}`thm-orbit-stabiliser`(1) every orbit has $1$ or $p$ elements. The orbits
with one element consist of the fixed points of $\sigma$, which are the elements $(g,\dots,g)$ with $g^p=1$. The other orbits together have a
number of elements that is divisible by $p$. So the number of elements $g$ with $g^p=1$ is congruent to $|X|$ modulo $p$, and it is divisible
by $p$.

One of these elements is $1$, so there are at least $p\ge2$ of them. An element $g\ne1$ with $g^p=1$ has order $p$.
:::

:::{prf:example} The alternating group of degree four
:label: ex-alternating-group-four

Let $A_4$ be the subgroup of $S_4$ that consists of the identity, the eight cycles of length $3$, and the three elements $(1\,2)(3\,4)$,
$(1\,3)(2\,4)$, and $(1\,4)(2\,3)$. These are the even permutations of $\{1,2,3,4\}$ ({prf:ref}`def-alternating-group`). The group $A_4$ has
order $12$.

1. The centraliser of $x=(1\,2\,3)$ in $S_4$ is $\{1,x,x^2\}$. Indeed, if $g$ commutes with $x$, then $g$ maps the only point $4$ that
   $x$ fixes to itself. Since $g(x(i))=x(g(i))$, the element $g$ is determined by $g(1)$, so there are at most three possibilities. The same
   holds for every cycle of length $3$. So the conjugacy class of a cycle of length $3$ in $A_4$ has $12/3=4$ elements, and there are two such
   classes. The conjugates of $(1\,2)(3\,4)$ under $x$ and $x^2$ are the other two elements of the same form. So the class equation of $A_4$ is

   $$
   12=1+3+4+4.
   $$

   There are four classes, and two random elements of $A_4$ commute with probability $1/3$.
1. A normal subgroup is a union of conjugacy classes, and one of them is $\{1\}$. By {prf:ref}`thm-lagrange` its order divides $12$.
   The only sums of this kind that divide $12$ are $1$, $1+3=4$, and $12$. So $A_4$ has exactly three normal subgroups: $\{1\}$, the group
   $V$ of order $4$ that consists of $1$, $(1\,2)(3\,4)$, $(1\,3)(2\,4)$, and $(1\,4)(2\,3)$, and $A_4$.
1. By {prf:ref}`cor-smallest-prime-index` a subgroup of $A_4$ of order $6$ would be normal. So $A_4$ has no subgroup of order $6$,
   although $6$ divides $12$. This shows that the converse of Lagrange's theorem is false.

:::

% history

In the preface of his book of 1897 Burnside wrote that the theory of finite groups may be said to
date from the time of Cauchy. He credited to Cauchy the theorem on elements of prime order, with a
reference to a memoir of 1844 (Preface and §76 of {cite}`Burnside1897`). At the beginning of his
paper of 1872 Sylow quoted this theorem as known (p. 584 of {cite}`Sylow1872`). Burnside derived
it from the class equation together with the theorem of Sylow (§77 of {cite}`Burnside1897`). The
proof on this page, by cyclic permutations of a sequence, is the one in the book of Hungerford,
which credits it to J. H. McKay. It shows more than existence, namely that the number of solutions
of $g^p=1$ is a multiple of $p$ (Chapter II, Theorem 5.2 of {cite}`Hungerford1980`).

The formula for the number of orbits ({prf:ref}`thm-orbit-counting`(1)) is in the first edition of
Burnside's book, first for transitive groups and then in general (§118 of {cite}`Burnside1897`).
Burnside says there that it is the first of a series of similar formulas that are due to
Frobenius, and refers to a paper of Frobenius of 1887 (§119 of {cite}`Burnside1897`). So the usual
name *Burnside's lemma* does not describe its origin. Erdős and Turán counted the commuting pairs
({prf:ref}`thm-commuting-pairs`) in 1968, in a series of papers on the statistics of the symmetric
groups (Theorem IV of {cite}`ErdosTuran1968`).

The page follows the book of Robinson, where groups act from the right and cosets are right cosets
(Sections 1.3 and 1.6 of {cite}`Robinson1996`). The book names {prf:ref}`thm-lagrange`(1) after
Lagrange, and the statement that every group is isomorphic to a group of permutations after Cayley
(1.3.6 and 1.6.8 of {cite}`Robinson1996`).

% formalisation-note

Most statements of this page are in Mathlib. The class equation was formalised by Johan Commelin and Eric Rodriguez, and the bijections between
orbits and cosets by Chris Hughes and Thomas Browning. The formulas in Mathlib measure the size of a set by a natural number that is $0$ for
infinite sets. So the formulas with orders and indices have to be read with care when a group or an index is infinite.

Four results of this page were not found in Mathlib, but they are in Tau Ceti, by the Tau Ceti contributors. {prf:ref}`prop-transitive-actions-cosets`(3) is in
the file `CosetRepresentation.lean` of the folder `TauCeti/Algebra/GroupAction`. The file
`ConjugatesOfSet.lean` of the folder `TauCeti/GroupTheory/Subgroup` contains {prf:ref}`thm-orbit-counting`(3) for subgroups of finite index, and the file
`Conjugates.lean` of the folder `TauCeti/Algebra/Group/Subgroup` contains {prf:ref}`prop-number-of-conjugates`(2). The class equation of $A_4$ is in
the file `Dixon/ClassData/Alternating/Four.lean` of the folder `TauCeti/RepresentationTheory/CharacterTable`.
