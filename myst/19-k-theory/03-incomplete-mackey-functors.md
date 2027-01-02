(sec-incomplete-mackey-functors)=
# Incomplete Mackey functors


A Mackey functor assigns a module to every subgroup of a finite group, together with restriction maps to smaller subgroups and transfer maps
to larger ones. An incomplete Mackey functor has transfer maps only for those pairs of subgroups that a transfer system permits. For
example, let $G$ be a group of prime order $p$. A Mackey functor over the field $\mathbb Q$ consists of two rational vector spaces $M(1)$
and $M(G)$, a linear action of $G$ on $M(1)$, and two linear maps, the restriction $r\colon M(G)\to M(1)$ and the transfer $t\colon M(1)\to
M(G)$, such that $g\,r(y)=r(y)$, $t(gx)=t(x)$, and $r(t(x))=\sum_{g\in G}gx$. Every $\mathbb Q[G]$-module $V$ gives such a functor, with
$M(1)=V$, with the space $M(G)=V^G$ of the fixed vectors, with the inclusion as the restriction, and with the transfer $x\mapsto\sum_{g\in
G}gx$. In general $M$ is determined up to isomorphism by the $\mathbb Q[G]$-module $M(1)$ and the vector space $M(G)/t(M(1))$. If the
transfer is left out, then a linear map $r$ with values in the fixed vectors remains, and it is not determined up to isomorphism by the two
spaces $M(1)$ and $M(G)$.

This page contains, as its main results, the theorem that the incomplete Mackey functors over a commutative ring in which the order of the
group is invertible are the same as the contravariant functors on a category of maps between orbits, which are selected by the left class of
the transfer system ({prf:ref}`thm-incomplete-mackey-functors-and-orbit-maps`); the decomposition of the Mackey functors for the complete
transfer system into modules over group rings ({prf:ref}`cor-splitting-of-mackey-functors`); the formula for the global dimension in terms
of the reduced homology of intervals of subgroups ({prf:ref}`thm-global-dimension-of-incomplete-mackey-functors`), which is the global
dimension of an incidence algebra ({prf:ref}`cor-mackey-functors-and-incidence-algebras`); the theorem that the global dimension does not
increase if the transfer system is enlarged, and that it is zero only for the complete transfer system
({prf:ref}`thm-enlarging-the-transfer-system-of-mackey-functors`); and the comparison of coefficient systems with the ordered set of the
subgroups and with the ordered set of their conjugacy classes ({prf:ref}`thm-global-dimension-of-coefficient-systems`).

It also contains the orbit category ({prf:ref}`def-orbit-category`) and the description of its morphisms by cosets
({prf:ref}`prop-maps-between-orbits`); the subcategory that belongs to a transfer system ({prf:ref}`def-orbit-maps-of-a-transfer-system`)
with its properties ({prf:ref}`prop-orbit-maps-of-a-transfer-system`); admissible maps of finite sets with a group action
({prf:ref}`def-admissible-map-of-g-sets` and {prf:ref}`lem-admissible-maps-of-g-sets`); the category of admissible spans
({prf:ref}`def-span-category-of-a-transfer-system` and {prf:ref}`prop-span-category-of-a-transfer-system`); the definition of incomplete
Mackey functors and coefficient systems ({prf:ref}`def-incomplete-mackey-functor`) and their descriptions as functors that preserve products
({prf:ref}`prop-product-preserving-functors-on-spans`), as modules over an algebra ({prf:ref}`prop-mackey-functors-as-modules`), and by
restriction, conjugation, and transfer maps between modules that belong to the subgroups
({prf:ref}`prop-mackey-functors-in-terms-of-subgroups`); examples ({prf:ref}`ex-mackey-functors`); the action of the incomplete Burnside
rings with the projection formulas ({prf:ref}`prop-projection-formulas-for-spans`); the invariance of the global dimension of abelian
categories ({prf:ref}`lem-global-dimension-of-equivalent-abelian-categories`); and examples of global dimensions
({prf:ref}`ex-global-dimensions-of-incomplete-mackey-functors`).

**Conventions.** Let $G$ be a finite group. We use $G$-sets, orbits, stabilisers $G_x$, and $G$-maps as in {prf:ref}`def-orbits`. Every
$G$-map $f$ satisfies $G_x\leq G_{f(x)}$. If $H$ is a subgroup of $G$, then $G/H$ is the $G$-set of the left cosets $gH$, and $H$ itself is
one of its points, with the stabiliser $H$. The stabiliser of $gH$ is $gHg^{-1}$. For $J\leq H$ the *projection* $G/J\to G/H$ is the $G$-map
$gJ\mapsto gH$. Let $\mathcal O$ be a $G$-transfer system ({prf:ref}`def-transfer-system-of-a-group`). We write $L\leq_{\mathcal O}H$ if $L$
is admissible in $H$, and $J\preceq_{\mathcal O}H$ if the pair $(J,H)$ belongs to the left class of $\mathcal O$, so that $J\leq H$ and the
least admissible subgroup $c_H(J)$ of $H$ that contains $J$ is $H$ ({prf:ref}`prop-left-class-of-a-transfer-system`). Rings have a unit
element. For a commutative ring $k$ we denote by $\mathbf{Mod}_k$ the category of all $k$-modules, and an integer stands also for its image
in $k$. The composite of $u\colon X\to Y$ and $f\colon Y\to Z$ is written $fu$. For a ring $B$ the symbol $\operatorname{gldim}B$ denotes
the right global dimension ({prf:ref}`def-global-dimension-of-a-ring`), and $\operatorname{gldim}(\mathcal A)$ is the global dimension of an
abelian category $\mathcal A$ ({prf:ref}`def-global-dimension`).

(sec-orbit-maps-and-transfer-systems)=
## Maps between orbits

:::{prf:definition} Orbit category
:label: def-orbit-category

Let $G$ be a finite group. The *orbit category* $\mathcal O_G$ of $G$ is the category of {prf:ref}`ex-ei-categories`(3). Its objects are the
$G$-sets $G/H$ for all subgroups $H$ of $G$, and its morphisms are the $G$-maps between them.
:::

:::{prf:proposition} Maps between orbits and cosets
:label: prop-maps-between-orbits

Let $G$ be a finite group, and let $J$, $K$, and $H$ be subgroups of $G$.

1. The map $f\mapsto f(J)$ is a bijection from the set of the $G$-maps $f\colon G/J\to G/H$ onto the set of the cosets $gH$ with $J\leq
   gHg^{-1}$. The map $f$ with $f(J)=gH$ is given by $f(xJ)=xgH$.
1. If $u\colon G/J\to G/K$ and $f\colon G/K\to G/H$ are $G$-maps with $u(J)=aK$ and $f(K)=gH$, then $fu(J)=agH$.
1. A $G$-map $f\colon G/J\to G/H$ is an isomorphism of $\mathcal O_G$ if and only if $G_x=G_{f(x)}$ for one point $x$ of $G/J$, and then
   this holds for all points $x$. If $f(J)=gH$, then this condition says that $J=gHg^{-1}$. The objects $G/J$ and $G/H$ are isomorphic if
   and only if $J$ and $H$ are conjugate in $G$.
1. For $g\in N_G(H)$ let $f_g\colon G/H\to G/H$ be the $G$-map with $f_g(H)=gH$. Then $f_gf_a=f_{ag}$ for $g,a\in N_G(H)$, and the map
   $gH\mapsto f_{g^{-1}}$ is an isomorphism from the group $N_G(H)/H$ onto the automorphism group of $G/H$ in $\mathcal O_G$. Let $\mathcal
   D$ be a subcategory of $\mathcal O_G$ that contains the object $G/H$ and all its automorphisms, let $k$ be a commutative ring, and let
   $F\colon\mathcal D^{\mathrm{op}}\to\mathbf{Mod}_k$ be a functor. Then

   $$
     gH\cdot x=F(f_g)(x)\qquad(g\in N_G(H),\ x\in F(G/H))
   $$

   is an action of the group $N_G(H)/H$ on the $k$-module $F(G/H)$ by $k$-linear maps.
:::

:::{prf:proof}
(1) This is {prf:ref}`prop-fixed-points-of-g-sets`(1) for the $G$-set $G/H$, with the description of $(G/H)^J$ in
{prf:ref}`prop-fixed-points-of-g-sets`(3). Moreover $f(xJ)=xf(J)$.

(2) We have $fu(J)=f(aK)=af(K)=agH$.

(3) Since $G/H$ is transitive, $f$ is surjective. So $f$ is bijective if and only if $|G/J|=|G/H|$, that is, $|J|=|H|$, and the inverse of a
bijective $G$-map is a $G$-map. The groups $G_x$ and $G_{f(x)}$ are conjugate to $J$ and to $H$, and $G_x\leq G_{f(x)}$. So they are equal
if and only if $|J|=|H|$. For $x=J$ we have $G_x=J$ and $G_{f(x)}=gHg^{-1}$. If $J=gHg^{-1}$ for some $g\in G$, then the map with $f(J)=gH$
exists by (1).

(4) The map $f_g$ exists by (1), because $gHg^{-1}=H$. By (1) and (3) every automorphism of $G/H$ is of the form $f_g$ with $g\in N_G(H)$,
and $f_g=f_a$ if and only if $gH=aH$. The rule $f_gf_a=f_{ag}$ is (2). Hence $f_{g^{-1}}f_{a^{-1}}=f_{a^{-1}g^{-1}}=f_{(ga)^{-1}}$, and
$gH\mapsto f_{g^{-1}}$ is an isomorphism of groups. For the functor $F$ we get $F(f_a)F(f_g)=F(f_gf_a)=F(f_{ag})$. So $aH\cdot(gH\cdot
x)=agH\cdot x$, and $H$ acts as the identity.
:::

:::{prf:definition} Orbit maps of a transfer system
:label: def-orbit-maps-of-a-transfer-system

Let $G$ be a finite group, and let $\mathcal O$ be a $G$-transfer system. A morphism $f\colon G/J\to G/H$ of the orbit category $\mathcal
O_G$ belongs to $\mathcal C_{\mathcal O}$ if

$$
G_x\preceq_{\mathcal O}G_{f(x)}\qquad\text{for all }x\in G/J.
$$

In words, no proper subgroup of $G_{f(x)}$ that is admissible in $G_{f(x)}$ contains $G_x$. We regard $\mathcal C_{\mathcal O}$ as a
subcategory of $\mathcal O_G$ with the same objects. For the fact that it is a subcategory see also
{prf:ref}`prop-orbit-maps-of-a-transfer-system`(1).
:::

:::{prf:proposition} Properties of the orbit maps of a transfer system
:label: prop-orbit-maps-of-a-transfer-system

Let $G$ be a finite group, and let $\mathcal O$ be a $G$-transfer system.

1. A morphism $f\colon G/J\to G/H$ of $\mathcal O_G$ with $f(J)=gH$ belongs to $\mathcal C_{\mathcal O}$ if and only if $J\preceq_{\mathcal
   O}gHg^{-1}$. The isomorphisms of $\mathcal O_G$ belong to $\mathcal C_{\mathcal O}$, and composites of morphisms of $\mathcal C_{\mathcal
   O}$ belong to $\mathcal C_{\mathcal O}$. A morphism of $\mathcal C_{\mathcal O}$ is invertible in $\mathcal C_{\mathcal O}$ if and only
   if it is an isomorphism of $\mathcal O_G$.
1. For subgroups $J\leq H$ of $G$ the projection $G/J\to G/H$ belongs to $\mathcal C_{\mathcal O}$ if and only if $J\preceq_{\mathcal O}H$.
1. We have $\mathcal C_{\mathcal O}=\mathcal O_G$ if and only if $\mathcal O$ is the trivial transfer system. All morphisms of $\mathcal
   C_{\mathcal O}$ are isomorphisms if and only if $\mathcal O$ is the complete transfer system. For two $G$-transfer systems $\mathcal O_1$
   and $\mathcal O_2$ we have $\mathcal O_1\subseteq\mathcal O_2$ if and only if $\mathcal C_{\mathcal O_2}\subseteq\mathcal C_{\mathcal
   O_1}$.
1. The category $\mathcal C_{\mathcal O}$ is an EI category with finitely many objects, and all its morphisms are epimorphisms. The
   automorphism group of $G/H$ in $\mathcal C_{\mathcal O}$ is isomorphic to $N_G(H)/H$, and its order divides the order of $G$.
1. Let $f\colon G/J\to G/K$ be a noninvertible morphism of $\mathcal C_{\mathcal O}$, and let $H$ be the stabiliser of the point $f(J)$ of
   $G/K$. Then $J\preceq_{\mathcal O}H$ and $J\neq H$, and the map

   $$
     [Z,u,v]\longmapsto G_{u(J)}
   $$

   is an isomorphism from the partially ordered set $F(f)$ of the proper factorisations of $f$ in $\mathcal C_{\mathcal O}$ onto the open
   interval

   $$
     (J,H)_{\mathcal O}=\{W\leq G:J\preceq_{\mathcal O}W\preceq_{\mathcal O}H,\ J\neq W\neq H\},
   $$

   ordered by inclusion. This order agrees with $\preceq_{\mathcal O}$ on the interval.
:::

:::{prf:proof}
(1) For $g\in G$ we have $G_{gx}=gG_xg^{-1}$ and $G_{f(gx)}=gG_{f(x)}g^{-1}$. By {prf:ref}`prop-left-class-of-a-transfer-system`(6) the
condition of the definition holds for all points $x$ of the transitive set $G/J$ if it holds for one of them. For $x=J$ it says that
$J\preceq_{\mathcal O}gHg^{-1}$. If $f$ is an isomorphism, then $G_x=G_{f(x)}$, and so $f$ and its inverse belong to $\mathcal C_{\mathcal
O}$. If $u$ and $f$ are morphisms of $\mathcal C_{\mathcal O}$ for which $fu$ is defined, then $G_x\preceq_{\mathcal
O}G_{u(x)}\preceq_{\mathcal O}G_{fu(x)}$ for all $x$. The relation $\preceq_{\mathcal O}$ is transitive by
{prf:ref}`prop-left-class-of-a-transfer-system`(1).

(2) This is (1) for $g=1$.

(3) By (1) and (2), and since a morphism $f$ with $f(J)=gH$ exists only if $J\leq gHg^{-1}$, all morphisms of $\mathcal O_G$ belong to
$\mathcal C_{\mathcal O}$ if and only if $\preceq_{\mathcal O}$ is the inclusion $\leq$. By {prf:ref}`prop-maps-between-orbits`(3) all
morphisms of $\mathcal C_{\mathcal O}$ are isomorphisms if and only if $\preceq_{\mathcal O}$ is the equality. By (1) and (2) we have
$\mathcal C_{\mathcal O_2}\subseteq\mathcal C_{\mathcal O_1}$ if and only if $J\preceq_{\mathcal O_2}H$ implies $J\preceq_{\mathcal O_1}H$
for all subgroups $J$ and $H$. So the three assertions follow from {prf:ref}`prop-left-class-of-a-transfer-system`(5) and (4).

(4) By {prf:ref}`ex-ei-categories`(3) the morphisms of $\mathcal O_G$ are surjective, and hence they are epimorphisms in $\mathcal O_G$ and
in every subcategory; the endomorphisms of $G/H$ form a finite group whose order divides $|G|$. By (1) this group is contained in $\mathcal
C_{\mathcal O}$, and it is isomorphic to $N_G(H)/H$ by {prf:ref}`prop-maps-between-orbits`(4).

(5) The stabiliser of the point $J$ of $G/J$ is $J$. So $J\preceq_{\mathcal O}H$, and $J\neq H$ by {prf:ref}`prop-maps-between-orbits`(3).

Let $(Z,u,v)$ be a proper factorisation of $f$, and let $W=G_{u(J)}$. Since $u$ and $v$ belong to $\mathcal C_{\mathcal O}$ and $vu=f$, we
have $J\preceq_{\mathcal O}W\preceq_{\mathcal O}H$. Since $u$ and $v$ are not invertible, {prf:ref}`prop-maps-between-orbits`(3) shows that
$J\neq W\neq H$. So $W$ is an element of $(J,H)_{\mathcal O}$.

Let $(Z',u',v')$ be a second proper factorisation, and let $W'=G_{u'(J)}$. If $(Z,u,v)\leq(Z',u',v')$, then there is a morphism $h\colon
Z\to Z'$ with $hu=u'$, and so $W\leq G_{hu(J)}=W'$. Conversely, let $W\leq W'$. Then $W\preceq_{\mathcal O}W'$ by
{prf:ref}`prop-intervals-of-the-left-class`(1). Since $Z$ is transitive and the stabiliser of $u(J)$ is contained in the stabiliser of
$u'(J)$, there is a $G$-map $h\colon Z\to Z'$ with $h(u(J))=u'(J)$. It belongs to $\mathcal C_{\mathcal O}$, because the condition of the
definition holds for the point $u(J)$. We have $hu=u'$ and $v'h=v$, because these $G$-maps between transitive sets agree at the points $J$
and $u(J)$, respectively; indeed $v'h(u(J))=v'u'(J)=f(J)=v(u(J))$. Hence $(Z,u,v)\leq(Z',u',v')$. So the map is well defined, it is
injective, and it preserves and reflects the order.

Let $W$ be an element of $(J,H)_{\mathcal O}$. Let $u\colon G/J\to G/W$ be the projection, and let $v\colon G/W\to G/K$ be the $G$-map with
$v(W)=f(J)$, which exists because $W$ is contained in the stabiliser $H$ of $f(J)$. Then $vu=f$. By (1) both maps belong to $\mathcal
C_{\mathcal O}$, and they are not invertible, because $J\neq W\neq H$. The stabiliser of $u(J)=W$ is $W$. So the map is surjective. The last
assertion is {prf:ref}`prop-intervals-of-the-left-class`(1).
:::

(sec-admissible-spans)=
## Admissible spans

:::{prf:definition} Admissible map
:label: def-admissible-map-of-g-sets

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, and let $U$ and $Y$ be finite $G$-sets. A $G$-map $p\colon U\to Y$ is
*admissible* for $\mathcal O$ if $G_u\leq_{\mathcal O}G_{p(u)}$ for all $u\in U$.
:::

:::{prf:lemma} Properties of admissible maps
:label: lem-admissible-maps-of-g-sets

Let $G$ be a finite group, and let $\mathcal O$ be a $G$-transfer system.

1. Injective $G$-maps between finite $G$-sets are admissible. Composites of admissible maps are admissible.
1. Let $p\colon U\to Y$ be a $G$-map between finite $G$-sets, and let $U$ be the disjoint union of $G$-invariant subsets $U_1,\dots,U_n$.
   Then $p$ is admissible if and only if the restrictions of $p$ to $U_1,\dots,U_n$ are admissible.
1. A $G$-map $p\colon G/L\to G/H$ with $p(L)=gH$ is admissible if and only if $L\leq_{\mathcal O}gHg^{-1}$. If $p$ is admissible and belongs
   to $\mathcal C_{\mathcal O}$, then $p$ is an isomorphism.
1. Let $p\colon U\to Y$ be an admissible map, and let $l\colon X\to Y$ be a $G$-map of finite $G$-sets. The $G$-set $P=\{(x,u)\in X\times
   U:l(x)=p(u)\}$ with its two projections is a pullback of $l$ and $p$ in the category of finite $G$-sets, and the projection $P\to X$ is
   admissible.
:::

:::{prf:proof}
(1) If $p$ is injective and $gp(u)=p(u)$, then $p(gu)=p(u)$, and so $gu=u$. Hence $G_u=G_{p(u)}$. The relation $\leq_{\mathcal O}$ is
reflexive and transitive.

(2) This is clear from the definition.

(3) The stabilisers of $xL$ and of $p(xL)=xgH$ are the conjugates of $L$ and of $gHg^{-1}$ by $x$, and the relation $\leq_{\mathcal O}$ is
invariant under conjugation. If moreover $p$ belongs to $\mathcal C_{\mathcal O}$, then $L\preceq_{\mathcal O}gHg^{-1}$ by
{prf:ref}`prop-orbit-maps-of-a-transfer-system`(1), and so $L=gHg^{-1}$ by {prf:ref}`prop-left-class-of-a-transfer-system`(3). Hence $p$ is
an isomorphism by {prf:ref}`prop-maps-between-orbits`(3).

(4) Two $G$-maps $a\colon Z\to X$ and $b\colon Z\to U$ with $la=pb$ define the $G$-map $z\mapsto(a(z),b(z))$ to $P$, and it is the only one
with these components. The stabiliser of $(x,u)\in P$ is $G_x\cap G_u$. Let $y=l(x)=p(u)$. Then $G_u\leq_{\mathcal O}G_y$ and $G_x\leq G_y$.
By the second property of a transfer system in {prf:ref}`def-transfer-system-on-a-lattice` it follows that $G_x\cap G_u\leq_{\mathcal
O}G_x$.
:::

:::{prf:definition} Category of admissible spans
:label: def-span-category-of-a-transfer-system

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, and let $k$ be a commutative ring. For finite $G$-sets $X$ and $Y$ an
*admissible span* from $X$ to $Y$ is a triple $(l,U,r)$ of a finite $G$-set $U$, a $G$-map $l\colon U\to X$, and an admissible map $r\colon
U\to Y$. By {prf:ref}`lem-admissible-maps-of-g-sets`(1) and (4) these are the spans of {prf:ref}`def-span` for the category of finite
$G$-sets with the class of all $G$-maps on the left and the class of the admissible maps on the right. Two admissible spans $(l,U,r)$ and
$(l',U',r')$ are *isomorphic* if there is an isomorphism $h\colon U\to U'$ of $G$-sets with $l'h=l$ and $r'h=r$. Let $\mathcal S_{\mathcal
O}(X,Y)$ be the set of the isomorphism classes $[l,U,r]$. This is a set, because every finite $G$-set is isomorphic to one whose underlying
set is $\{1,\dots,n\}$ for some $n\geq0$. It is a commutative monoid with the addition

$$
[l,U,r]+[l',U',r']=[l\sqcup l',\,U\sqcup U',\,r\sqcup r'],
$$

in which $l\sqcup l'$ and $r\sqcup r'$ are the maps on the disjoint union with the given restrictions, and the class of the empty span is
the neutral element $0$. The composite of $[l,U,r]\in\mathcal S_{\mathcal O}(X,Y)$ and $[m,V,n]\in\mathcal S_{\mathcal O}(Y,Z)$ is

$$
[m,V,n]\,[l,U,r]=[l\pi_U,\,P,\,n\pi_V],\qquad P=\{(u,v)\in U\times V:r(u)=m(v)\},
$$ (eq-composite-of-admissible-spans)

where $\pi_U$ and $\pi_V$ are the projections of $P$.

The *category of admissible spans* $\mathrm{Span}_{\mathcal O}(G;k)$ has the finite $G$-sets as objects. Its $k$-module of morphisms from
$X$ to $Y$ is $k\otimes_{\mathbb Z}\mathcal S_{\mathcal O}(X,Y)^{\mathrm{gp}}$, where $\mathcal S_{\mathcal O}(X,Y)^{\mathrm{gp}}$ is the
group completion of $\mathcal S_{\mathcal O}(X,Y)$. The composition is the $k$-bilinear extension of {eq}`eq-composite-of-admissible-spans`.
For the fact that this is a category see also {prf:ref}`prop-span-category-of-a-transfer-system`(1). We write $[l,U,r]$ also for the image
of the class in the $k$-module.

For a $G$-map $f\colon X\to Y$ of finite $G$-sets let

$$
r_f=[f,X,1_X]\in\mathrm{Span}_{\mathcal O}(G;k)(Y,X),
$$

and if $f$ is admissible, let

$$
t_f=[1_X,X,f]\in\mathrm{Span}_{\mathcal O}(G;k)(X,Y).
$$
:::

:::{prf:proposition} Properties of the category of admissible spans
:label: prop-span-category-of-a-transfer-system

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, and let $k$ be a commutative ring.

1. The composition of admissible spans induces a composition that makes $\mathrm{Span}_{\mathcal O}(G;k)$ a $k$-linear category, in which
   the identity of $X$ is $[1_X,X,1_X]$. The $k$-module of the morphisms from $X$ to $Y$ is free, and the classes $[l,U,r]$ of the
   admissible spans with transitive $U$ form a basis. Every such class contains a span with $U=G/L$ for a subgroup $L$ of $G$.
1. We have $[l,U,r]=t_rr_l$ for every admissible span. If $u\colon W\to X$ and $f\colon X\to Y$ are $G$-maps of finite $G$-sets, then
   $r_ur_f=r_{fu}$, and $t_ft_u=t_{fu}$ if $u$ and $f$ are admissible. Moreover $r_{1_X}=t_{1_X}=1$. If $f$ is bijective, then $r_f$ is an
   isomorphism with the inverse $t_f=r_{f^{-1}}$.
1. Let $l\colon X\to Y$ be a $G$-map of finite $G$-sets, let $p\colon U\to Y$ be an admissible map, and let $\pi_X$ and $\pi_U$ be the
   projections of $P=\{(x,u)\in X\times U:l(x)=p(u)\}$. Then

   $$
     r_l\,t_p=t_{\pi_X}\,r_{\pi_U}.
   $$
1. The empty set is a zero object. Let $i$ and $j$ be the inclusions of finite $G$-sets $X$ and $Y$ in $X\sqcup Y$. Then $X\sqcup Y$ is a
   biproduct of $X$ and $Y$ with the injections $t_i$ and $t_j$ and the projections $r_i$ and $r_j$. So $\mathrm{Span}_{\mathcal O}(G;k)$ is
   an additive category.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-bicategory-of-spans` the finite $G$-sets, the admissible spans, and the morphisms of spans form a bicategory. So
isomorphic spans have isomorphic composites, and the composition of the isomorphism classes is associative, with the classes $[1_X,X,1_X]$
as identities. If $U$ is the disjoint union of two invariant subsets, then the set $P$ in {eq}`eq-composite-of-admissible-spans` is the
disjoint union of the two corresponding subsets, and the same holds for $V$. If $U$ or $V$ is empty, then so is $P$. So the composition of
classes is additive in both variables. By {prf:ref}`thm-universal-property-of-the-group-completion`(2) it extends uniquely to a biadditive
map of the group completions, and then to a $k$-bilinear map, which is associative because it is associative on generators.

Let $U_1,\dots,U_n$ be the orbits of $U$. Then $[l,U,r]$ is the sum of the classes of the spans $(l|_{U_i},U_i,r|_{U_i})$, which are
admissible by {prf:ref}`lem-admissible-maps-of-g-sets`(2). An isomorphism of spans maps orbits onto orbits. So the classes of these spans
are determined by $[l,U,r]$ up to their order, and $\mathcal S_{\mathcal O}(X,Y)$ is the free commutative monoid on the set of the classes
with a transitive $U$. Its group completion is the free abelian group on this set. A transitive finite $G$-set is isomorphic to $G/L$, where
$L$ is the stabiliser of one of its points, by {prf:ref}`prop-transitive-actions-cosets`(2).

(2) In each of the following cases we use {eq}`eq-composite-of-admissible-spans`, and one of the two maps of the pullback is an identity, so
that $P$ is identified with one of the two apices by a projection. The composite of $r_l=[l,U,1_U]$ and $t_r=[1_U,U,r]$ is $[l,U,r]$. The
composite of $r_f=[f,X,1_X]$ and $r_u=[u,W,1_W]$ is $[fu,W,1_W]=r_{fu}$. The composite of $t_u=[1_W,W,u]$ and $t_f=[1_X,X,f]$ is
$[1_W,W,fu]=t_{fu}$. If $f$ is bijective, then $f$ is an isomorphism from the span $(f,X,1_X)$ to the span $(1_Y,Y,f^{-1})$. So
$r_f=t_{f^{-1}}$, and for the inverse map we get $r_{f^{-1}}=t_f$. Finally $r_fr_{f^{-1}}=r_{f^{-1}f}=1$ and $r_{f^{-1}}r_f=r_{ff^{-1}}=1$.

(3) By {eq}`eq-composite-of-admissible-spans` the composite of $t_p=[1_U,U,p]$ and $r_l=[l,X,1_X]$ is the class $[\pi_U,P,\pi_X]$, up to the
order of the factors in $P$. By (2) it is $t_{\pi_X}r_{\pi_U}$.

(4) A $G$-set with a map to the empty set is empty. So all morphisms to and from $\emptyset$ are zero, and $\emptyset$ is a zero object. The
maps $i$ and $j$ are admissible by {prf:ref}`lem-admissible-maps-of-g-sets`(1). By (3) we have $r_it_i=1_X$ and $r_jt_j=1_Y$, since $i$ and
$j$ are injective, and $r_jt_i=0$ and $r_it_j=0$, since the images of $i$ and $j$ are disjoint. By (2) the sum
$t_ir_i+t_jr_j=[i,X,i]+[j,Y,j]$ is the class of the identity span of $X\sqcup Y$. These are the equations of a biproduct in
{prf:ref}`def-additive-category`.
:::

(sec-definition-of-incomplete-mackey-functors)=
## Incomplete Mackey functors and their descriptions

:::{prf:definition} Incomplete Mackey functors and coefficient systems
:label: def-incomplete-mackey-functor

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, and let $k$ be a commutative ring.

1. An *$\mathcal O$-Mackey functor* over $k$ is a $k$-linear functor

   $$
     M\colon\mathrm{Span}_{\mathcal O}(G;k)\longrightarrow\mathbf{Mod}_k .
   $$

   The morphisms of $\mathcal O$-Mackey functors are the natural transformations, and the category of $\mathcal O$-Mackey functors over $k$
   is denoted by $\mathrm{Mack}_{\mathcal O}(G;k)$. An *incomplete Mackey functor* is an $\mathcal O$-Mackey functor for some transfer
   system $\mathcal O$. If $\mathcal O$ is the complete transfer system, then all $G$-maps of finite $G$-sets are admissible, and an
   $\mathcal O$-Mackey functor is called a *Mackey functor* for $G$ over $k$.
1. Let $M$ be an $\mathcal O$-Mackey functor, and let $f\colon X\to Y$ be a $G$-map of finite $G$-sets. The map $M(r_f)\colon M(Y)\to M(X)$
   is the *restriction* along $f$. If $f$ is admissible, then the map $M(t_f)\colon M(X)\to M(Y)$ is the *transfer* along $f$. For subgroups
   $J\leq H$ of $G$ and the projection $q\colon G/J\to G/H$ we write

   $$
     \begin{aligned}
     \operatorname{res}^H_J&=M(r_q)\colon M(G/H)\to M(G/J),\\
     \operatorname{tr}_J^H&=M(t_q)\colon M(G/J)\to M(G/H),
     \end{aligned}
   $$

   where the transfer $\operatorname{tr}_J^H$ is defined if $J\leq_{\mathcal O}H$.
1. A *coefficient system* for $G$ over $k$ is a functor $\mathcal O_G^{\mathrm{op}}\to\mathbf{Mod}_k$. The category of coefficient systems
   and natural transformations is denoted by $\mathrm{Coeff}(G;k)$.
:::

Every finite $G$-set is isomorphic to a disjoint union of finitely many orbits $G/H$. So by
{prf:ref}`prop-span-category-of-a-transfer-system`(4) a natural transformation between $\mathcal O$-Mackey functors is determined by its
components at the $G$-sets $G/H$, and the natural transformations between two of these functors form a set. The definition by functors that
preserve finite products, without coefficients in the category of spans, gives the same notion.

:::{prf:proposition} Functors that preserve products
:label: prop-product-preserving-functors-on-spans

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, and let $k$ be a commutative ring. Let $\mathcal S_{\mathcal O}(G)$ be
the category whose objects are the finite $G$-sets and whose morphisms from $X$ to $Y$ are the isomorphism classes of admissible spans, that
is, the elements of $\mathcal S_{\mathcal O}(X,Y)$. In this category $\emptyset$ is a terminal object, and $X\sqcup Y$ is a product of $X$
and $Y$ with the projections $r_i$ and $r_j$ of {prf:ref}`prop-span-category-of-a-transfer-system`(4). Composition with the canonical
functor $\mathcal S_{\mathcal O}(G)\to\mathrm{Span}_{\mathcal O}(G;k)$ is an isomorphism from $\mathrm{Mack}_{\mathcal O}(G;k)$ to the
category of the functors $\mathcal S_{\mathcal O}(G)\to\mathbf{Mod}_k$ that preserve finite products.
:::

:::{prf:proof}
In the proof of {prf:ref}`prop-span-category-of-a-transfer-system` it was shown that $\mathcal S_{\mathcal O}(G)$ is a category, that its
composition is additive in both variables, that every morphism to or from $\emptyset$ is the class $0$ of the empty span, and that
$r_it_i=1$, $r_jt_j=1$, $r_jt_i=0$, $r_it_j=0$, and $t_ir_i+t_jr_j=1$. So $\emptyset$ is a terminal object. For $a\in\mathcal S_{\mathcal
O}(Z,X)$ and $b\in\mathcal S_{\mathcal O}(Z,Y)$ the element $h=t_ia+t_jb$ satisfies $r_ih=a$ and $r_jh=b$. Conversely these equations imply
$h=(t_ir_i+t_jr_j)h=t_ia+t_jb$. So $X\sqcup Y$ is a product.

A $k$-linear functor on the additive category $\mathrm{Span}_{\mathcal O}(G;k)$ preserves the zero object and biproducts. Hence its
composite with the canonical functor preserves finite products. Conversely, let $M\colon\mathcal S_{\mathcal O}(G)\to\mathbf{Mod}_k$ be a
functor that preserves finite products. Then $M(\emptyset)=0$. The class $0$ in $\mathcal S_{\mathcal O}(X,Y)$ is a composite of morphisms
$X\to\emptyset\to Y$, and so $M(0)=0$. Since $M(X\sqcup Y)$ is a product of $M(X)$ and $M(Y)$ with the projections $M(r_i)$ and $M(r_j)$,
the relations $r_it_i=1$, $r_jt_i=0$, $r_jt_j=1$, and $r_it_j=0$ show that $M(t_i)$ and $M(t_j)$ are the canonical injections. Hence

$$
M(t_i)M(r_i)+M(t_j)M(r_j)=1.
$$

Let $a,b\in\mathcal S_{\mathcal O}(X,Y)$, and let now $i$ and $j$ be the two inclusions of $Y$ in $Y\sqcup Y$. The map $\nabla\colon Y\sqcup
Y\to Y$ that is the identity on both summands is admissible by {prf:ref}`lem-admissible-maps-of-g-sets`(1) and (2), and $t_\nabla
t_i=t_\nabla t_j=1$. For $h=t_ia+t_jb$ we get $t_\nabla h=a+b$ and

$$
M(h)=\bigl(M(t_i)M(r_i)+M(t_j)M(r_j)\bigr)M(h)=M(t_i)M(a)+M(t_j)M(b).
$$

So $M(a+b)=M(t_\nabla)M(h)=M(a)+M(b)$. By {prf:ref}`thm-universal-property-of-the-group-completion`(2) the homomorphisms $\mathcal
S_{\mathcal O}(X,Y)\to\mathrm{Hom}_k(M(X),M(Y))$ of monoids extend uniquely to $k$-linear maps on the $k$-modules of morphisms of
$\mathrm{Span}_{\mathcal O}(G;k)$. These maps define a $k$-linear functor, because the composition is $k$-bilinear and compatible on
generators. So every functor that preserves finite products comes from exactly one $\mathcal O$-Mackey functor. A family of $k$-linear maps
$M(X)\to N(X)$ that is compatible with the classes of spans is compatible with their linear combinations. So the natural transformations are
the same.
:::

:::{prf:proposition} Incomplete Mackey functors as modules
:label: prop-mackey-functors-as-modules

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, and let $k$ be a commutative ring. Let $\mathcal A$ be the full
subcategory of $\mathrm{Span}_{\mathcal O}(G;k)$ on the finitely many objects $G/H$ with $H\leq G$, and let $A_{\mathcal O}(G;k)$ be the
algebra of the $k$-linear category $\mathcal A$ in the sense of {prf:ref}`def-category-algebra`(1).

1. The $k$-module $A_{\mathcal O}(G;k)$ is free of finite rank. The classes $[l,G/L,r]$, for all subgroups $L$, $H$, and $K$ of $G$, all
   $G$-maps $l\colon G/L\to G/H$, and all admissible maps $r\colon G/L\to G/K$, form a basis.
1. Restriction to $\mathcal A$ is a $k$-linear equivalence from $\mathrm{Mack}_{\mathcal O}(G;k)$ to the category of left $\mathcal
   A$-modules. The functor

   $$
     M\longmapsto\bigoplus_{H\leq G}M(G/H)
   $$

   is a $k$-linear equivalence from $\mathrm{Mack}_{\mathcal O}(G;k)$ to the category of left $A_{\mathcal O}(G;k)$-modules. Here a morphism
   $a\colon G/H\to G/K$ of $\mathcal A$ acts on the summand $M(G/H)$ as the map $M(a)$ and on the other summands as zero.
1. Let $\mathcal O$ be the trivial transfer system. Then the elements $r_f$ for the morphisms $f\colon G/K\to G/H$ of $\mathcal O_G$ form a
   basis of $\mathcal A(G/H,G/K)$. The functor that maps $M$ to the functor $G/H\mapsto M(G/H)$, $f\mapsto M(r_f)$ is a $k$-linear
   equivalence from $\mathrm{Mack}_{\mathcal O}(G;k)$ to $\mathrm{Coeff}(G;k)$.
1. The category $\mathrm{Mack}_{\mathcal O}(G;k)$ is abelian. A sequence $M'\to M\to M''$ of $\mathcal O$-Mackey functors is exact if and
   only if the sequence $M'(G/H)\to M(G/H)\to M''(G/H)$ is exact for every subgroup $H$ of $G$.
:::

:::{prf:proof}
(1) This follows from {prf:ref}`prop-span-category-of-a-transfer-system`(1), because $G$ has only finitely many subgroups, and there are
only finitely many maps between two finite sets.

(2) The inclusion $I\colon\mathcal A\to\mathrm{Span}_{\mathcal O}(G;k)$ is an additive, full, and faithful functor to an additive category.
Every finite $G$-set is the disjoint union of its orbits, and these are isomorphic to objects of $\mathcal A$ by
{prf:ref}`prop-transitive-actions-cosets`(2). So by {prf:ref}`prop-span-category-of-a-transfer-system`(4) every object of
$\mathrm{Span}_{\mathcal O}(G;k)$ is a direct sum of finitely many objects of $\mathcal A$; the empty set is the empty direct sum. Let
$J\colon\mathcal A\to\mathrm{Mat}(\mathcal A)$ be the additive envelope. By {prf:ref}`cor-characterisation-of-the-additive-envelope` there
is an additive equivalence $\widetilde I\colon\mathrm{Mat}(\mathcal A)\to\mathrm{Span}_{\mathcal O}(G;k)$ with $\widetilde IJ\cong I$.
Composition with $\widetilde I$ is an equivalence of the categories of additive functors to $\mathbf{Mod}_k$, and so is composition with $J$
by {prf:ref}`thm-universal-property-of-the-additive-envelope`. Hence restriction to $\mathcal A$ is an equivalence from the category of
additive functors $\mathrm{Span}_{\mathcal O}(G;k)\to\mathbf{Mod}_k$ to the category of additive functors $\mathcal A\to\mathbf{Mod}_k$.

Let $M$ be an additive functor on $\mathrm{Span}_{\mathcal O}(G;k)$ whose restriction to $\mathcal A$ is $k$-linear, and let $X$ be the
direct sum of objects $X_1,\dots,X_n$ that are isomorphic to objects of $\mathcal A$, with injections $s_m$ and projections $p_m$. For $c\in
k$ we have $c1_X=\sum_ms_m(c1_{X_m})p_m$. Since the maps $M(s_m)$ and $M(p_m)$ are $k$-linear, it follows that
$M(c1_X)=c\sum_mM(s_m)M(p_m)=c1_{M(X)}$. So $M$ is $k$-linear by {prf:ref}`prop-linear-functors`(1). Hence the equivalence restricts to an
equivalence between the full subcategories of the $k$-linear functors, which are the $\mathcal O$-Mackey functors and the left $\mathcal
A$-modules. This gives the first assertion, and the second one follows from {prf:ref}`thm-modules-over-category-algebras`(2).

(3) By {prf:ref}`lem-admissible-maps-of-g-sets`(3) an admissible map $r\colon G/L\to G/K$ with $r(L)=gK$ satisfies $L=gKg^{-1}$, so it is
bijective. By {prf:ref}`prop-span-category-of-a-transfer-system`(2) we get $[l,G/L,r]=t_rr_l=r_{r^{-1}}r_l=r_{lr^{-1}}$. So the classes
$r_f=[f,G/K,1]$ with $f\colon G/K\to G/H$ are the elements of the basis in {prf:ref}`prop-span-category-of-a-transfer-system`(1), and
different maps $f$ give different classes, because an isomorphism $h$ from $(f,G/K,1)$ to $(f',G/K,1)$ satisfies $1h=1$ and $f'h=f$. Since
$r_ur_f=r_{fu}$, the category $\mathcal A$ is isomorphic to the free $k$-linear category $k[\mathcal O_G^{\mathrm{op}}]$. So by
{prf:ref}`thm-free-linear-category`(2) the $k$-linear functors on $\mathcal A$ are the functors on $\mathcal O_G^{\mathrm{op}}$, with the
same natural transformations, and the assertion follows from (2).

(4) By (2) the category is equivalent to a category of modules, which is abelian. A sequence of modules of the form in (2) is exact if and
only if it is exact in each summand.
:::

In particular an $\mathcal O$-Mackey functor consists of the modules $M(G/H)$, with maps between them that satisfy certain relations. The
following proposition lists generators and relations. The last relation is the *double coset formula*.

:::{prf:proposition} Modules at the subgroups and the double coset formula
:label: prop-mackey-functors-in-terms-of-subgroups

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, and let $k$ be a commutative ring. Consider families that consist of a
$k$-module $M(H)$ for every subgroup $H$ of $G$ and of $k$-linear maps

$$
c_g\colon M(H)\to M(gHg^{-1}),\quad\operatorname{res}^H_J\colon M(H)\to M(J),\quad\operatorname{tr}^H_L\colon M(L)\to M(H)
$$

for all $g\in G$ and all subgroups $J\leq H$ and $L\leq_{\mathcal O}H$, with the following properties.

- (a) For $h\in H$ the map $c_h\colon M(H)\to M(H)$ is the identity. For $a,g\in G$ we have $c_ac_g=c_{ag}$ on $M(H)$, where $c_a$ is the
  map on $M(gHg^{-1})$.
- (b) We have $\operatorname{res}^H_H=1$ and $\operatorname{res}^J_K\operatorname{res}^H_J=\operatorname{res}^H_K$ for $K\leq J\leq H$. We
  have $\operatorname{tr}^H_H=1$ and $\operatorname{tr}^H_J\operatorname{tr}^J_L=\operatorname{tr}^H_L$ for $L\leq_{\mathcal
  O}J\leq_{\mathcal O}H$.
- (c) For $g\in G$ we have $c_g\operatorname{res}^H_J=\operatorname{res}^{gHg^{-1}}_{gJg^{-1}}c_g$ if $J\leq H$, and
  $c_g\operatorname{tr}^H_L=\operatorname{tr}^{gHg^{-1}}_{gLg^{-1}}c_g$ if $L\leq_{\mathcal O}H$.
- (d) Let $K\leq H$ and $L\leq_{\mathcal O}H$, and let $R\subseteq H$ contain exactly one element of every double coset $KhL$ with $h\in H$.
  Then $K\cap hLh^{-1}\leq_{\mathcal O}K$ for $h\in R$, and

  $$
    \operatorname{res}^H_K\operatorname{tr}^H_L=\sum_{h\in R}\operatorname{tr}^K_{K\cap hLh^{-1}}\;c_h\;\operatorname{res}^L_{h^{-1}Kh\cap L}.
  $$ (eq-double-coset-formula)

A morphism of such families is a family of $k$-linear maps $M(H)\to N(H)$ that are compatible with the maps $c_g$, $\operatorname{res}^H_J$,
and $\operatorname{tr}^H_L$. Every $\mathcal O$-Mackey functor $M$ gives such a family, with $M(H)=M(G/H)$, with the restrictions and
transfers of {prf:ref}`def-incomplete-mackey-functor`, and with $c_g=M(r_f)$ for the $G$-map $f\colon G/gHg^{-1}\to G/H$ that maps the point
$gHg^{-1}$ to $gH$. This defines an equivalence from $\mathrm{Mack}_{\mathcal O}(G;k)$ to the category of these families.
:::

:::{prf:proof}
By {prf:ref}`prop-mackey-functors-as-modules`(2) it suffices to show that the construction is an isomorphism from the category of left
$\mathcal A$-modules to the category of the families, where $\mathcal A$ is the category of that proposition. A $G$-map $f$ between orbits
is described by the coset $f(J)=gH$ as in {prf:ref}`prop-maps-between-orbits`(1), and composites are computed by
{prf:ref}`prop-maps-between-orbits`(2).

*A formula for pullbacks.* Let $l\colon G/K\to G/H$ be a $G$-map, let $p\colon G/L\to G/H$ be an admissible map, and let $P$ be the pullback
in {prf:ref}`lem-admissible-maps-of-g-sets`(4). Let $P_1,\dots,P_n$ be the orbits of $P$. For every $m$ we choose an isomorphism $\varphi_m$
from $G/D_m$ to $P_m$ with a subgroup $D_m$, and we denote its composites with the projections by $a_m\colon G/D_m\to G/K$ and $b_m\colon
G/D_m\to G/L$. By {prf:ref}`prop-span-category-of-a-transfer-system`(1) to (3) we have

$$
r_l\,t_p=\sum_{m=1}^nt_{a_m}r_{b_m}.
$$ (eq-orbits-of-a-pullback)

Now let $K\leq H$ and $L\leq_{\mathcal O}H$, and let $l$ and $p$ be the projections. Then $P=\{(xK,yL):xH=yH\}$. Every orbit of $P$ contains
a point $(K,hL)$ with $h\in H$. Two such points $(K,hL)$ and $(K,h'L)$ lie in the same orbit if and only if $h'L=xhL$ for some $x\in K$,
that is, $KhL=Kh'L$. So the points $(K,hL)$ with $h\in R$ represent the orbits, and the stabiliser of $(K,hL)$ is $D_h=K\cap hLh^{-1}$. We
take the isomorphism from $G/D_h$ to the orbit that maps $D_h$ to $(K,hL)$. Then the first map $a_h$ is the projection $G/D_h\to G/K$. It is
admissible, so that $D_h\leq_{\mathcal O}K$ by {prf:ref}`lem-admissible-maps-of-g-sets`(3). The second map is given by $b_h(D_h)=hL$. It is
the composite of the projection $G/D_h\to G/hLh^{-1}$ and the map $G/hLh^{-1}\to G/L$ with $hLh^{-1}\mapsto hL$.

*From modules to families.* Let $M$ be a left $\mathcal A$-module. If $h\in H$, then $c_h$ belongs to the identity of $G/H$. The composite
of the maps with $agHg^{-1}a^{-1}\mapsto a(gHg^{-1})$ and $gHg^{-1}\mapsto gH$ is the map with $agH(ag)^{-1}\mapsto agH$. This gives (a),
and (b) follows from {prf:ref}`prop-span-category-of-a-transfer-system`(2). Let $J\leq H$, let $f\colon G/gHg^{-1}\to G/H$ and $f'\colon
G/gJg^{-1}\to G/J$ be the maps that define $c_g$ on $M(H)$ and on $M(J)$, and let $q\colon G/J\to G/H$ and $q'\colon G/gJg^{-1}\to
G/gHg^{-1}$ be the projections. Then $qf'=fq'$, since both maps have the value $gH$ at the point $gJg^{-1}$. So $r_{f'}r_q=r_{q'}r_f$. If
$J\leq_{\mathcal O}H$, then $f^{-1}q=q'f'^{-1}$ gives $t_{f^{-1}}t_q=t_{q'}t_{f'^{-1}}$, that is, $r_ft_q=t_{q'}r_{f'}$. This proves (c).
Finally (d) is {eq}`eq-orbits-of-a-pullback` for the projections $l$ and $p$, because the description of $b_h$ and (c) give

$$
M(r_{b_h})=\operatorname{res}^{hLh^{-1}}_{D_h}c_h=c_h\operatorname{res}^L_{h^{-1}D_hh},\qquad h^{-1}D_hh=h^{-1}Kh\cap L.
$$

*From families to modules.* Let a family with the properties (a) to (d) be given. For a $G$-map $f\colon G/J\to G/H$ with $f(J)=gH$ let

$$
R_f=\operatorname{res}^{gHg^{-1}}_Jc_g\colon M(H)\to M(J),
$$

and if $f$ is admissible, so that $J\leq_{\mathcal O}gHg^{-1}$, let

$$
T_f=c_{g^{-1}}\operatorname{tr}^{gHg^{-1}}_J\colon M(J)\to M(H).
$$

By (a) these maps do not change if $g$ is replaced by $gh$ with $h\in H$. Let $u\colon G/J\to G/K$ and $f\colon G/K\to G/H$ be $G$-maps with
$u(J)=aK$ and $f(K)=gH$. Then (a), (b), and (c) give

$$
\begin{aligned}
R_uR_f&=\operatorname{res}^{aKa^{-1}}_J\,c_a\operatorname{res}^{gHg^{-1}}_K\,c_g\\
&=\operatorname{res}^{aKa^{-1}}_J\operatorname{res}^{agHg^{-1}a^{-1}}_{aKa^{-1}}\,c_ac_g=R_{fu},
\end{aligned}
$$

and if $u$ and $f$ are admissible, then

$$
\begin{aligned}
T_fT_u&=c_{g^{-1}}\operatorname{tr}^{gHg^{-1}}_K\,c_{a^{-1}}\operatorname{tr}^{aKa^{-1}}_J\\
&=c_{g^{-1}}c_{a^{-1}}\operatorname{tr}^{agHg^{-1}a^{-1}}_{aKa^{-1}}\operatorname{tr}^{aKa^{-1}}_J=T_{fu}.
\end{aligned}
$$

If $f$ is an isomorphism, then $J=gHg^{-1}$, and $R_f=c_g$ and $T_f=c_{g^{-1}}$ are inverse to each other.

We claim that in the situation of {eq}`eq-orbits-of-a-pullback`

$$
R_lT_p=\sum_{m=1}^nT_{a_m}R_{b_m}.
$$ (eq-orbits-of-a-pullback-for-a-family)

The summand for $m$ does not depend on the choice of $\varphi_m$, because $T_{a\psi}R_{b\psi}=T_aT_\psi R_\psi R_b=T_aR_b$ for an
isomorphism $\psi$. If $l$ and $p$ are projections, then {eq}`eq-orbits-of-a-pullback-for-a-family` is (d), by the description of the maps
$a_h$ and $b_h$ above. In general there are subgroups $K_0$ and $L_0$ of $H$ and isomorphisms $\alpha\colon G/K\to G/K_0$ and $\beta\colon
G/L\to G/L_0$ such that $l=l_0\alpha$ and $p=p_0\beta$ for the projections $l_0\colon G/K_0\to G/H$ and $p_0\colon G/L_0\to G/H$. Indeed, if
$l(K)=gH$, then we take $K_0=g^{-1}Kg$ and $\alpha(K)=gK_0$, and similarly for $p$. The map $p_0=p\beta^{-1}$ is admissible. The map
$(x,y)\mapsto(\alpha(x),\beta(y))$ is an isomorphism from $P$ to the pullback of $l_0$ and $p_0$. So we may use the maps $\alpha a_m$ and
$\beta b_m$ for the orbits of the latter, and we obtain

$$
\begin{aligned}
R_lT_p&=R_\alpha R_{l_0}T_{p_0}T_\beta=\sum_{m=1}^nR_\alpha T_{\alpha a_m}R_{\beta b_m}T_\beta\\
&=\sum_{m=1}^nR_\alpha T_\alpha T_{a_m}R_{b_m}R_\beta T_\beta=\sum_{m=1}^nT_{a_m}R_{b_m}.
\end{aligned}
$$

We define a $k$-linear map on the module of morphisms of $\mathcal A$ by $[l,G/L,r]\mapsto T_rR_l$ on the basis. For an isomorphism
$\psi\colon G/L'\to G/L$ we have $T_{r\psi}R_{l\psi}=T_rR_l$ as above, so this is well defined. It respects identities. Let $[l,G/L,r]$ and
$[m,G/L',n]$ be composable elements of the basis. Then $t_nr_mt_rr_l$ is the sum of the elements $t_{na_i}r_{lb_i}$, where $a_i$ and $b_i$
are the maps in {eq}`eq-orbits-of-a-pullback` for $r_mt_r$. By the rules for $R$ and $T$ and by {eq}`eq-orbits-of-a-pullback-for-a-family`
the sum of the maps $T_{na_i}R_{lb_i}$ is $T_nR_mT_rR_l$. So we have defined a left $\mathcal A$-module.

The two constructions are inverse to each other. If we start with a family, then the module has the restrictions
$R_q=\operatorname{res}^H_J$ and the transfers $T_q=\operatorname{tr}^H_J$ for the projections $q$, and the maps $R_f=c_g$ for the maps $f$
that define $c_g$. If we start with a left $\mathcal A$-module $M$, then every $G$-map between orbits is a composite of a projection $q'$
and a map $f$ that defines a map $c_g$. So $M(r_{fq'})=M(r_{q'})M(r_f)$ is the map $R_{fq'}$ of the family, and
$M(t_{fq'})=M(t_f)M(t_{q'})=c_g^{-1}M(t_{q'})$ is the map $T_{fq'}$ if $fq'$ is admissible. Since the elements $t_rr_l$ form a basis, the
module is recovered. For the same reason a family of $k$-linear maps is a morphism of modules if and only if it is a morphism of families.
:::

:::{prf:example} Fixed points, Burnside rings, and groups of prime order
:label: ex-mackey-functors

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, and let $k$ be a commutative ring.

1. Let $V$ be a left $kG$-module. For a finite $G$-set $X$ let $M_V(X)$ be the $k$-module of the $G$-maps $\varphi\colon X\to V$. An
   admissible span $(l,U,r)$ from $X$ to $Y$ acts by

   $$
     (M_V[l,U,r]\varphi)(y)=\sum_{u\in r^{-1}(y)}\varphi(l(u))\qquad(y\in Y).
   $$

   This is again a $G$-map, since $r^{-1}(gy)=g\,r^{-1}(y)$ for $g\in G$, and it is additive in the span. For a composite
   {eq}`eq-composite-of-admissible-spans` the value at $z\in Z$ is the sum of the elements $\varphi(l(u))$ over the pairs $(u,v)\in P$ with
   $n(v)=z$. If the sum over $u$ is taken first, then this is the value of the composite of the two maps. So we have defined an $\mathcal
   O$-Mackey functor $M_V$. The map $\varphi\mapsto\varphi(H)$ identifies $M_V(G/H)$ with $V^H=\{x\in V:hx=x\text{ for all }h\in H\}$. Under
   this identification $\operatorname{res}^H_J$ is the inclusion $V^H\to V^J$, the map $c_g$ is $x\mapsto gx$, and

   $$
     \operatorname{tr}^H_J(x)=\sum_{hJ\in H/J}hx\qquad(x\in V^J,\ J\leq_{\mathcal O}H).
   $$
1. The functor $X\mapsto\mathrm{Span}_{\mathcal O}(G;k)(G/G,X)$ is an $\mathcal O$-Mackey functor. A span from $G/G$ to $G/H$ is an
   admissible map $p\colon U\to G/H$, since there is only one map $U\to G/G$. So by {prf:ref}`prop-g-sets-over-an-orbit`(1) and
   {prf:ref}`prop-admissible-sets-and-the-incomplete-burnside-ring`(5) the value at $G/H$ is identified with the incomplete Burnside ring
   $B_{\mathcal O}(H;k)$ by means of $[U]\mapsto[p^{-1}(H)]$. By {prf:ref}`prop-g-sets-over-an-orbit`(3) and (4) the restriction along a map
   $f\colon G/K\to G/H$ is the map $f^*$ of {prf:ref}`def-change-of-groups-for-burnside-rings`, and $\operatorname{tr}^H_K$ is the induction
   $\operatorname{ind}^H_K$ for $K\leq_{\mathcal O}H$.
1. Let $G$ have prime order $p$. The only subgroups are $1$ and $G$, and the only $G$-transfer systems are the trivial and the complete one.
   By {prf:ref}`prop-mackey-functors-in-terms-of-subgroups` a Mackey functor for the complete transfer system consists of a left $kG$-module
   $M(1)$, a $k$-module $M(G)$, and $k$-linear maps $\operatorname{res}\colon M(G)\to M(1)$ and $\operatorname{tr}\colon M(1)\to M(G)$ with

   $$
     g\operatorname{res}(y)=\operatorname{res}(y),\quad\operatorname{tr}(gx)=\operatorname{tr}(x),\quad\operatorname{res}(\operatorname{tr}(x))=\sum_{g\in G}gx
   $$

   for $g\in G$, $x\in M(1)$, and $y\in M(G)$. For the trivial transfer system the map $\operatorname{tr}$ and the last two relations are
   omitted.
:::

(sec-burnside-rings-and-spans)=
## Burnside rings and projection formulas

:::{prf:proposition} Projection formulas
:label: prop-projection-formulas-for-spans

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, and let $k$ be a commutative ring. For a subgroup $H$ of $G$ let
$\mathrm{End}(G/H)=\mathrm{Span}_{\mathcal O}(G;k)(G/H,G/H)$.

1. There is a unique $k$-linear map

   $$
     \beta_H\colon B_{\mathcal O}(H;k)\longrightarrow\mathrm{End}(G/H)
   $$

   such that $\beta_H([p^{-1}(H)])=t_pr_p=[p,U,p]$ for every admissible map $p\colon U\to G/H$. It is an injective homomorphism of
   $k$-algebras. In particular $\beta_H([H/L])=t_qr_q$ for $L\leq_{\mathcal O}H$ and the projection $q\colon G/L\to G/H$.
1. Let $f\colon G/K\to G/H$ be a $G$-map, and let $b\in B_{\mathcal O}(H;k)$. Then

   $$
     r_f\,\beta_H(b)=\beta_K(f^*(b))\,r_f .
   $$
1. If $f\colon G/K\to G/H$ is an admissible map and $b\in B_{\mathcal O}(H;k)$, then

   $$
     \beta_H(b)\,t_f=t_f\,\beta_K(f^*(b)).
   $$
:::

:::{prf:proof}
(1) By {prf:ref}`prop-g-sets-over-an-orbit`(1) and {prf:ref}`prop-admissible-sets-and-the-incomplete-burnside-ring`(5) the map $(U,p)\mapsto
p^{-1}(H)$ is a bijection from the isomorphism classes of the admissible maps $p\colon U\to G/H$, as finite $G$-sets over $G/H$, onto the
isomorphism classes of the admissible finite $H$-sets. Isomorphic pairs $(U,p)$ define the same class $[p,U,p]$, which is $t_pr_p$ by
{prf:ref}`prop-span-category-of-a-transfer-system`(2). By {prf:ref}`prop-g-sets-over-an-orbit`(2) this bijection is compatible with disjoint
unions. The fibre over $H$ of the projection $q\colon G/L\to G/H$ is the $H$-set $H/L$. By
{prf:ref}`prop-admissible-sets-and-the-incomplete-burnside-ring`(2) the classes $[H/L]$, where $L$ runs through representatives of the
conjugacy classes in $H$ of the subgroups $L\leq_{\mathcal O}H$, form a basis of the $k$-module $B_{\mathcal O}(H;k)$. Let $\beta_H$ be the
$k$-linear map with $\beta_H([H/L])=t_qr_q$ for these $L$. Every admissible finite $H$-set is a disjoint union of sets that are isomorphic
to these sets $H/L$. So $\beta_H$ has the required values, and it is the only such map.

The elements $\beta_H([H/L])=[q,G/L,q]$ are elements of the basis in {prf:ref}`prop-span-category-of-a-transfer-system`(1). They are
different: let $L$ and $L'$ be two of the representatives, with projections $q$ and $q'$, and let $h\colon G/L\to G/L'$ be an isomorphism
with $q'h=q$ and $h(L)=aL'$. Then $aH=H$ and $L=aL'a^{-1}$, so that $L$ and $L'$ are conjugate in $H$. Hence $\beta_H$ is injective.

The unit element $[H/H]$ belongs to the identity of $G/H$, and is mapped to $1$. Let $p\colon U\to G/H$ and $p'\colon U'\to G/H$ be
admissible maps, let $\pi$ and $\pi'$ be the projections of $P=\{(u',u)\in U'\times U:p'(u')=p(u)\}$ to $U$ and $U'$, and let
$s=p\pi=p'\pi'$. By {prf:ref}`prop-span-category-of-a-transfer-system`(2) and (3) we have

$$
t_{p'}r_{p'}\,t_pr_p=t_{p'}t_{\pi'}\,r_{\pi}r_p=t_sr_s .
$$

By {prf:ref}`prop-g-sets-over-an-orbit`(2) the fibre $s^{-1}(H)$ is isomorphic to the product $p'^{-1}(H)\times p^{-1}(H)$, whose class is
the product of the classes. So $\beta_H$ is a homomorphism of $k$-algebras.

(2) Both sides are $k$-linear in $b$. So we may assume that $b=[p^{-1}(H)]$ for an admissible map $p\colon U\to G/H$. Let $\pi$ and $\rho$
be the projections of $P=\{(x,u)\in G/K\times U:f(x)=p(u)\}$ to $G/K$ and to $U$, so that $p\rho=f\pi$. The map $\pi$ is admissible by
{prf:ref}`lem-admissible-maps-of-g-sets`(4), and $[\pi^{-1}(K)]=f^*(b)$ by {prf:ref}`prop-g-sets-over-an-orbit`(3). By
{prf:ref}`prop-span-category-of-a-transfer-system`(2) and (3) we get

$$
r_f\,t_pr_p=t_\pi r_\rho r_p=t_\pi r_{p\rho}=t_\pi r_{f\pi}=t_\pi r_\pi\,r_f=\beta_K(f^*(b))\,r_f .
$$

(3) With the same notation the map $\rho$ is admissible, because it is obtained from $f$ by pullback, and

$$
t_pr_p\,t_f=t_pt_\rho r_\pi=t_{p\rho}r_\pi=t_{f\pi}r_\pi=t_f\,t_\pi r_\pi=t_f\,\beta_K(f^*(b)).
$$
:::

(sec-reduction-to-orbit-maps)=
## Reduction to maps between orbits

:::{prf:theorem} Incomplete Mackey functors and maps between orbits
:label: thm-incomplete-mackey-functors-and-orbit-maps

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, and let $k$ be a commutative ring in which the order of $G$ is
invertible. For a subgroup $H$ of $G$ let $e_H\in B_{\mathcal O}(H;k)$ be the top idempotent ({prf:ref}`prop-top-idempotent`), and let
$\varepsilon_H=\beta_H(e_H)\in\mathrm{End}(G/H)$ be its image under the homomorphism of {prf:ref}`prop-projection-formulas-for-spans`(1).

1. Let $M$ be an $\mathcal O$-Mackey functor over $k$, and let

   $$
     I_M(H)=\sum_{\substack{L\leq_{\mathcal O}H\\L\neq H}}\operatorname{tr}^H_L\bigl(M(G/L)\bigr)\subseteq M(G/H).
   $$

   The map $M(\varepsilon_H)$ is an idempotent endomorphism of $M(G/H)$ with the kernel $I_M(H)$. So $M(G/H)$ is the direct sum of $I_M(H)$
   and the image $\overline M(H)$ of $M(\varepsilon_H)$, and $\overline M(H)$ is mapped isomorphically onto $M(G/H)/I_M(H)$.
1. For a morphism $f\colon G/K\to G/H$ of $\mathcal C_{\mathcal O}$ let $\overline M(f)\colon\overline M(H)\to\overline M(K)$ be the map
   $x\mapsto M(\varepsilon_K)M(r_f)(x)$. This is a functor $\overline M\colon\mathcal C_{\mathcal O}^{\mathrm{op}}\to\mathbf{Mod}_k$ with
   the values $\overline M(G/H)=\overline M(H)$, and $M\mapsto\overline M$ is a $k$-linear equivalence from $\mathrm{Mack}_{\mathcal
   O}(G;k)$ to the category of all functors $\mathcal C_{\mathcal O}^{\mathrm{op}}\to\mathbf{Mod}_k$. In terms of the quotients in (1), the
   map $\overline M(f)$ is induced by the restriction $M(r_f)$.
1. The element $\varepsilon=\sum_{H\leq G}\varepsilon_H$ is a full idempotent of the algebra $A=A_{\mathcal O}(G;k)$ of
   {prf:ref}`prop-mackey-functors-as-modules`. The $k$-linear map

   $$
     \Phi\colon k(\mathcal C_{\mathcal O}^{\mathrm{op}})\longrightarrow\varepsilon A\varepsilon,\qquad f^{\mathrm{op}}\longmapsto\varepsilon_K\,r_f=\varepsilon_K\,r_f\,\varepsilon_H,
   $$

   for the morphisms $f\colon G/K\to G/H$ of $\mathcal C_{\mathcal O}$, is an isomorphism of $k$-algebras. So $A$ and $k(\mathcal
   C_{\mathcal O}^{\mathrm{op}})$ are Morita equivalent over $k$.
:::

:::{prf:proof}
The orders of all subgroups of $G$ divide the order of $G$, and so they are invertible in $k$. Hence {prf:ref}`prop-top-idempotent` applies
to all subgroups. The element $\varepsilon_H$ is idempotent, because $\beta_H$ is a homomorphism of algebras.

*Three rules.* First, by {prf:ref}`prop-top-idempotent`(2) the element $1-e_H$ is a linear combination of the classes $[H/L]$ with
$L\leq_{\mathcal O}H$ and $L\neq H$. Let $q_L\colon G/L\to G/H$ be the projection. By {prf:ref}`prop-projection-formulas-for-spans`(1) there
are $\lambda_L\in k$ with

$$
1_{G/H}-\varepsilon_H=\sum_{\substack{L\leq_{\mathcal O}H\\L\neq H}}\lambda_L\,t_{q_L}r_{q_L}.
$$ (eq-complement-of-the-top-idempotent)

Secondly, let $v\colon G/L\to G/H$ be an admissible map that is not bijective. If $v(L)=gH$, then $L\leq_{\mathcal O}gHg^{-1}$ by
{prf:ref}`lem-admissible-maps-of-g-sets`(3), and $v^*(e_H)=0$ by {prf:ref}`prop-top-idempotent`(4). So
{prf:ref}`prop-projection-formulas-for-spans`(3) gives

$$
\varepsilon_H\,t_v=t_v\,\beta_L(v^*(e_H))=0 .
$$ (eq-top-idempotent-and-transfers)

Thirdly, let $f\colon G/K\to G/H$ be a $G$-map with $f(K)=gH$, and let $H'=gHg^{-1}$. By {prf:ref}`prop-orbit-maps-of-a-transfer-system`(1)
the map $f$ belongs to $\mathcal C_{\mathcal O}$ if and only if $c_{H'}(K)=H'$. By {prf:ref}`prop-projection-formulas-for-spans`(2) and
{prf:ref}`prop-top-idempotent`(4) we get

$$
\varepsilon_K\,r_f\,\varepsilon_H=\beta_K\bigl(e_K\,f^*(e_H)\bigr)\,r_f=\begin{cases}\varepsilon_K\,r_f&\text{if }f\in\mathcal C_{\mathcal O},\\0&\text{if }f\notin\mathcal
C_{\mathcal O}.\end{cases}
$$ (eq-top-idempotents-and-restrictions)

(1) The map $M(\varepsilon_H)$ is idempotent, and so its kernel is the image of $1-M(\varepsilon_H)$. By
{eq}`eq-complement-of-the-top-idempotent` this image is contained in $I_M(H)$. By {eq}`eq-top-idempotent-and-transfers`, applied to the
projections, the map $M(\varepsilon_H)$ is zero on $I_M(H)$.

(3) The elements $1_{G/H}$ are idempotents of $A$ with sum $1$, and the product of two different ones is $0$. We have
$\varepsilon_H\in1_{G/H}A1_{G/H}$. The elements $t_{q_L}r_{q_L}=t_{q_L}1_{G/L}r_{q_L}$ in {eq}`eq-complement-of-the-top-idempotent` belong
to $A1_{G/L}A$, and $L$ is a proper subgroup of $H$. So {prf:ref}`lem-triangular-families-of-idempotents`, for the set of the subgroups of
$G$ with the order of inclusion, shows that $\varepsilon$ is a full idempotent and that $\varepsilon A\varepsilon$ is the direct sum of the
modules $\varepsilon_KA\varepsilon_H$ for $H,K\leq G$.

By {prf:ref}`prop-mackey-functors-as-modules`(1) the module $\varepsilon_KA\varepsilon_H$ is spanned by the elements
$\varepsilon_K\,t_vr_u\,\varepsilon_H$ for the $G$-maps $u\colon G/L\to G/H$ and the admissible maps $v\colon G/L\to G/K$. If $v$ is not
bijective, then this element is zero by {eq}`eq-top-idempotent-and-transfers`. If $v$ is bijective, then $t_vr_u=r_{v^{-1}}r_u=r_{uv^{-1}}$
by {prf:ref}`prop-span-category-of-a-transfer-system`(2). So $\varepsilon_KA\varepsilon_H$ is spanned by the elements
$\varepsilon_Kr_f\varepsilon_H$ for the $G$-maps $f\colon G/K\to G/H$. By {eq}`eq-top-idempotents-and-restrictions` it is spanned by the
elements $\varepsilon_Kr_f=\varepsilon_Kr_f\varepsilon_H$ with $f\in\mathcal C_{\mathcal O}$. These elements are linearly independent.
Indeed, by {eq}`eq-complement-of-the-top-idempotent` for the group $K$ and by {prf:ref}`prop-span-category-of-a-transfer-system`(2) we have

$$
\varepsilon_K\,r_f=r_f-\sum_{\substack{L\leq_{\mathcal O}K\\L\neq K}}\lambda_L\,[fq_L,G/L,q_L].
$$

The element $r_f=[f,G/K,1]$ belongs to the basis of {prf:ref}`prop-span-category-of-a-transfer-system`(1). Different maps $f$ give different
elements of the basis, because an isomorphism $h$ from the span $(f,G/K,1)$ to the span $(f',G/K,1)$ satisfies $1h=1$ and $f'h=f$. The other
elements of the basis in this sum are classes of spans whose apex has more than $|G/K|$ elements. So if a linear combination of the elements
$\varepsilon_Kr_f$ is zero, then the coefficient of every element $r_f$ in the basis shows that all coefficients are zero. Hence $\Phi$ is
an isomorphism of $k$-modules.

Let $f\colon G/K\to G/H$ and $u\colon G/J\to G/K$ be morphisms of $\mathcal C_{\mathcal O}$. By {eq}`eq-top-idempotents-and-restrictions` we
have

$$
\Phi(u^{\mathrm{op}})\,\Phi(f^{\mathrm{op}})=\varepsilon_J\,r_u\,\varepsilon_K\,\varepsilon_K\,r_f=\varepsilon_J\,r_u\,r_f=\varepsilon_J\,r_{fu}=\Phi((fu)^{\mathrm{op}})=\Phi(u^{\mathrm{op}}f^{\mathrm{op}}).
$$

If the domain of $f$ is different from the codomain of $u$, then both products are zero, because $\varepsilon_K\varepsilon_{K'}=0$ for
$K\neq K'$. The identity of $G/H$ is mapped to $\varepsilon_H$, and so $\Phi$ maps the unit element to $\varepsilon$. So $\Phi$ is an
isomorphism of $k$-algebras. The last assertion follows from {prf:ref}`thm-full-idempotents-and-morita-equivalence`(3).

(2) By {prf:ref}`prop-mackey-functors-as-modules`(2) the functor $M\mapsto N=\bigoplus_HM(G/H)$ is a $k$-linear equivalence from
$\mathrm{Mack}_{\mathcal O}(G;k)$ to the category of left $A$-modules. By (3) and {prf:ref}`thm-full-idempotents-and-morita-equivalence`(1)
and (3) the functor $N\mapsto\varepsilon N$ is a $k$-linear equivalence to the category of left $\varepsilon A\varepsilon$-modules. By means
of $\Phi$ these are the left modules over $k(\mathcal C_{\mathcal O}^{\mathrm{op}})$. By {prf:ref}`thm-modules-over-category-algebras`(5)
they correspond to the functors $\mathcal C_{\mathcal O}^{\mathrm{op}}\to\mathbf{Mod}_k$, where a module $N'$ is mapped to the functor with
the values $\Phi(1_{G/H})N'$. For $N'=\varepsilon N$ this value is $\varepsilon_HN=\overline M(H)$, and $f^{\mathrm{op}}$ acts by
$\varepsilon_Kr_f$. This is the functor $\overline M$. By {eq}`eq-top-idempotents-and-restrictions` the map $M(\varepsilon_K)M(r_f)$
vanishes on the kernel $I_M(H)$ of $M(\varepsilon_H)$. So $M(r_f)$ maps $I_M(H)$ into the kernel $I_M(K)$ of $M(\varepsilon_K)$, and for
$x\in\overline M(H)$ the elements $M(r_f)(x)$ and $\overline M(f)(x)$ have the same class modulo $I_M(K)$.
:::

For the trivial transfer system we have $\varepsilon_H=1$, and the theorem agrees with {prf:ref}`prop-mackey-functors-as-modules`(3). The
other extreme case is the following one.

:::{prf:corollary} Splitting of Mackey functors
:label: cor-splitting-of-mackey-functors

Let $G$ be a finite group, and let $k$ be a commutative ring in which the order of $G$ is invertible. Let $H_1,\dots,H_n$ be representatives
of the conjugacy classes of subgroups of $G$, and let $W_i=N_G(H_i)/H_i$. For a Mackey functor $M$ for $G$ over $k$ (for the complete
transfer system) and a subgroup $H$ of $G$ let

$$
\overline M(H)=M(G/H)\Big/\sum_{L<H}\operatorname{tr}^H_L\bigl(M(G/L)\bigr),
$$

where $L$ runs through the proper subgroups of $H$. The maps $c_g$ of {prf:ref}`prop-mackey-functors-in-terms-of-subgroups` for $g\in
N_G(H)$ induce an action of the group $N_G(H)/H$ on $\overline M(H)$.

1. The functor $M\mapsto(\overline M(H_1),\dots,\overline M(H_n))$ is a $k$-linear equivalence from the category of Mackey functors for $G$
   over $k$ to the product of the categories of left $kW_i$-modules for $i=1,\dots,n$.
1. If $k$ is a field, then every subobject of a Mackey functor $M$ for $G$ over $k$ is a direct summand of $M$, and the global dimension of
   the category of Mackey functors for $G$ over $k$ is $0$.
:::

:::{prf:proof}
(1) Let $\mathcal O$ be the complete transfer system. Then the morphisms of $\mathcal C=\mathcal C_{\mathcal O}$ are the isomorphisms of
$\mathcal O_G$, by {prf:ref}`prop-orbit-maps-of-a-transfer-system`(1) and (3). Let $\mathcal C'$ be the full subcategory of $\mathcal C$ on
the objects $G/H_1,\dots,G/H_n$. By {prf:ref}`prop-maps-between-orbits`(3) every object of $\mathcal C$ is isomorphic to an object of
$\mathcal C'$, and there are no morphisms between different objects of $\mathcal C'$. So the inclusion $\mathcal C'\to\mathcal C$ is an
equivalence by {prf:ref}`thm-equivalence-criterion`, and restriction to $\mathcal C'$ is an equivalence of the categories of contravariant
functors to $\mathbf{Mod}_k$. A functor $\mathcal C'^{\mathrm{op}}\to\mathbf{Mod}_k$ consists of $k$-modules $F(G/H_i)$ and of maps $F(f)$
for the automorphisms $f$ of $G/H_i$. By {prf:ref}`prop-maps-between-orbits`(4) this is the same as an action of $W_i$ on each $F(G/H_i)$ by
$k$-linear maps, that is, a structure of a left $kW_i$-module, and the natural transformations are the families of homomorphisms of modules.
So the assertion follows from {prf:ref}`thm-incomplete-mackey-functors-and-orbit-maps`(2). In the description by quotients the coset $gH$ of
$g\in N_G(H)$ acts by the map that $M(r_{f_g})=c_g$ induces.

(2) The order of $W_i$ divides the order of $G$ by {prf:ref}`prop-orbit-maps-of-a-transfer-system`(4). So $kW_i$ is semisimple by
{prf:ref}`thm-maschke`, and every submodule of a left $kW_i$-module is a direct summand by {prf:ref}`thm-semisimple-ring`. By (1) the same
holds for Mackey functors. In particular every short exact sequence of Mackey functors splits. By {prf:ref}`prop-global-dimension` the
global dimension is at most $0$. It is not smaller, because the category contains nonzero objects.
:::

(sec-global-dimension-of-incomplete-mackey-functors)=
## Global dimension

:::{prf:lemma} Global dimension of equivalent abelian categories
:label: lem-global-dimension-of-equivalent-abelian-categories

Let $F\colon\mathcal A\to\mathcal B$ be an equivalence between abelian categories. Then

$$
\mathrm{Ext}^n_{\mathcal A}(X,Y)\cong\mathrm{Ext}^n_{\mathcal B}(FX,FY)
$$

for all objects $X$ and $Y$ of $\mathcal A$ and all integers $n\geq0$, and $\operatorname{gldim}(\mathcal A)=\operatorname{gldim}(\mathcal
B)$.
:::

:::{prf:proof}
Let $F'$ be a quasi-inverse of $F$. By {prf:ref}`prop-adjoint-equivalence` each of the functors $F$ and $F'$ is a left and a right adjoint
of the other one. So both are exact and additive by {prf:ref}`cor-adjoints-abelian`. Applied to complexes in each degree they preserve
quasi-isomorphisms and commute with the shift. So they induce functors between the derived categories that are quasi-inverse to each other,
and $\mathrm{Hom}(X,Y[n])\cong\mathrm{Hom}(FX,FY[n])$. These are the groups $\mathrm{Ext}^n$ by {prf:ref}`def-ext-groups`. Since every
object of $\mathcal B$ is isomorphic to an object $FX$, the global dimensions are equal by {prf:ref}`def-global-dimension`.
:::

:::{prf:theorem} Global dimension of incomplete Mackey functors
:label: thm-global-dimension-of-incomplete-mackey-functors

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, and let $k$ be a field in which the order of $G$ is invertible. For
subgroups $J\preceq_{\mathcal O}H$ of $G$ let

$$
(J,H)_{\mathcal O}=\{W\leq G:J\preceq_{\mathcal O}W\preceq_{\mathcal O}H,\ J\neq W\neq H\},
$$

ordered by inclusion. The global dimension of the abelian category $\mathrm{Mack}_{\mathcal O}(G;k)$ is the largest element of the set that
consists of $0$ and of all integers $n\geq1$ with

$$
\widetilde H_{n-2}((J,H)_{\mathcal O};k)\neq0\quad\text{for some subgroups }J\preceq_{\mathcal O}H\text{ of }G\text{ with }J\neq H.
$$
:::

:::{prf:proof}
By {prf:ref}`thm-incomplete-mackey-functors-and-orbit-maps`(2), {prf:ref}`lem-global-dimension-of-equivalent-abelian-categories`, and
{prf:ref}`thm-modules-over-category-algebras`(5) the global dimension of $\mathrm{Mack}_{\mathcal O}(G;k)$ is equal to
$\operatorname{gldim}k\mathcal C_{\mathcal O}$. By {prf:ref}`prop-orbit-maps-of-a-transfer-system`(4) the category $\mathcal C_{\mathcal O}$
satisfies the assumptions of {prf:ref}`cor-global-dimension-and-factorisations`: it is not empty, because it contains the object $G/G$, all
its morphisms are epimorphisms, and the orders of its automorphism groups divide the order of $G$, so that they are invertible in $k$. So
$\operatorname{gldim}k\mathcal C_{\mathcal O}$ is the largest element of the set $\{0\}\cup\{n\geq1:\widetilde H_{n-2}(F(f);k)\neq0\text{
for some noninvertible }f\}$, where $f$ runs through the morphisms of $\mathcal C_{\mathcal O}$. By
{prf:ref}`prop-orbit-maps-of-a-transfer-system`(5) every $F(f)$ is isomorphic to an interval $(J,H)_{\mathcal O}$ with $J\preceq_{\mathcal
O}H$ and $J\neq H$. By part (2) of this proposition the projection $f\colon G/J\to G/H$ belongs to $\mathcal C_{\mathcal O}$ for every such
pair, and for this map $F(f)$ is isomorphic to $(J,H)_{\mathcal O}$.
:::

:::{prf:corollary} Mackey functors and incidence algebras
:label: cor-mackey-functors-and-incidence-algebras

Let $G$ be a finite group, let $\mathcal O$ be a $G$-transfer system, and let $k$ be a field in which the order of $G$ is invertible. Let
$\operatorname{Sub}_{\ell,\mathcal O}(G)$ be the set of the subgroups of $G$ with the partial order $\preceq_{\mathcal O}$.

1. We have $\operatorname{gldim}(\mathrm{Mack}_{\mathcal O}(G;k))=\operatorname{gldim}I(\operatorname{Sub}_{\ell,\mathcal O}(G),k)$.
1. All closed intervals of $\operatorname{Sub}_{\ell,\mathcal O}(G)$ are lattices.
1. If $\ell+1$ is the greatest number of elements of a chain of $\operatorname{Sub}_{\ell,\mathcal O}(G)$, then the global dimension of
   $\mathrm{Mack}_{\mathcal O}(G;k)$ is at most $\ell$.
1. If $k'$ is a field with the same characteristic as $k$, then the global dimensions of $\mathrm{Mack}_{\mathcal O}(G;k)$ and of
   $\mathrm{Mack}_{\mathcal O}(G;k')$ are equal.
:::

:::{prf:proof}
The set in {prf:ref}`thm-global-dimension-of-incomplete-mackey-functors` is the set in
{prf:ref}`thm-global-dimension-of-an-incidence-algebra`(1) for the partially ordered set $\operatorname{Sub}_{\ell,\mathcal O}(G)$, because
by {prf:ref}`prop-intervals-of-the-left-class`(1) the orders $\preceq_{\mathcal O}$ and $\leq$ agree on its intervals. This proves (1).
Assertion (2) is {prf:ref}`prop-intervals-of-the-left-class`(3). Assertion (3) follows from
{prf:ref}`prop-bounds-for-the-global-dimension-of-an-incidence-algebra`(1), and (4) from
{prf:ref}`thm-global-dimension-of-an-incidence-algebra`(3).
:::

:::{prf:theorem} Enlarging the transfer system
:label: thm-enlarging-the-transfer-system-of-mackey-functors

Let $G$ be a finite group, and let $k$ be a field in which the order of $G$ is invertible.

1. If $\mathcal O_1\subseteq\mathcal O_2$ are $G$-transfer systems, then

   $$
     \operatorname{gldim}\bigl(\mathrm{Mack}_{\mathcal O_2}(G;k)\bigr)\leq\operatorname{gldim}\bigl(\mathrm{Mack}_{\mathcal O_1}(G;k)\bigr).
   $$
1. For every $G$-transfer system $\mathcal O$ the global dimension of $\mathrm{Mack}_{\mathcal O}(G;k)$ is finite. It is $0$ if and only if
   $\mathcal O$ is the complete transfer system.
:::

:::{prf:proof}
By {prf:ref}`cor-mackey-functors-and-incidence-algebras`(3) the global dimension is finite. By part (1) of the same corollary it is equal to
$\operatorname{gldim}I(\operatorname{Sub}_{\ell,\mathcal O}(G),k)$. So the other assertions are those of
{prf:ref}`cor-global-dimension-and-transfer-systems` for the lattice $\operatorname{Sub}(G)$ of the subgroups of $G$.
:::

:::{prf:theorem} Global dimension of coefficient systems
:label: thm-global-dimension-of-coefficient-systems

Let $G$ be a finite group, and let $k$ be a field. Let $\operatorname{Sub}(G)$ be the set of the subgroups of $G$, ordered by inclusion, and
let $\operatorname{Sub}(G)/G$ be the partially ordered set of their conjugacy classes ({prf:ref}`def-conjugacy-classes-of-subgroups`).

1. The global dimension of the category $\mathrm{Coeff}(G;k)$ of coefficient systems is finite if and only if the order of $G$ is invertible
   in $k$, and then it is equal to $\operatorname{gldim}I(\operatorname{Sub}(G),k)$.
1. Let $\mathbb F_8$ be a field with eight elements, let $G$ be the group of the maps $x\mapsto ax+b$ from $\mathbb F_8$ to $\mathbb F_8$
   with $a,b\in\mathbb F_8$ and $a\neq0$, which has the order $56$, and suppose that the characteristic of $k$ is neither $2$ nor $7$. Then
   the global dimension of $\mathrm{Coeff}(G;k)$ is $3$, whereas $\operatorname{gldim}I(\operatorname{Sub}(G)/G,k)=2$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-modules-over-category-algebras`(5) the global dimension of $\mathrm{Coeff}(G;k)$ is $\operatorname{gldim}k\mathcal
O_G$. By {prf:ref}`ex-ei-categories`(3) the orbit category is an EI category in which the orders of all automorphism groups divide $|G|$.
The automorphism group of $G/1$ is isomorphic to $G$ by {prf:ref}`prop-maps-between-orbits`(4). So the orders of all automorphism groups are
invertible in $k$ if and only if $|G|$ is, and the first assertion follows from
{prf:ref}`cor-finite-global-dimension-of-ei-category-algebras`(1).

Let the order of $G$ be invertible in $k$, and let $\mathcal O$ be the trivial transfer system. By
{prf:ref}`prop-mackey-functors-as-modules`(3) and {prf:ref}`lem-global-dimension-of-equivalent-abelian-categories` the categories
$\mathrm{Coeff}(G;k)$ and $\mathrm{Mack}_{\mathcal O}(G;k)$ have the same global dimension. By
{prf:ref}`prop-left-class-of-a-transfer-system`(5) the order $\preceq_{\mathcal O}$ is the inclusion. So the formula is
{prf:ref}`cor-mackey-functors-and-incidence-algebras`(1).

(2) The order $56=2^3\cdot7$ is invertible in $k$. So the assertion follows from (1) and {prf:ref}`prop-subgroups-of-an-affine-group`.
:::

:::{prf:example} Cyclic groups and normal subgroups of prime order
:label: ex-global-dimensions-of-incomplete-mackey-functors

Let $G$ be a finite group, and let $k$ be a field in which the order of $G$ is invertible.

1. If $G$ is cyclic, then the global dimension of $\mathrm{Coeff}(G;k)$ is the number of the prime numbers that divide the order of $G$, by
   {prf:ref}`thm-global-dimension-of-coefficient-systems`(1) and {prf:ref}`ex-global-dimensions-of-incidence-algebras`(3).
1. Let $G\neq1$. The global dimension of $\mathrm{Coeff}(G;k)$ is $1$ if and only if $G$ is cyclic of prime power order. If this holds, then
   the global dimension of $\mathrm{Mack}_{\mathcal O}(G;k)$ is $1$ for every $G$-transfer system $\mathcal O$ that is not complete. Indeed,
   if $G$ is cyclic of prime power order, then the subgroups of $G$ form a chain by
   {prf:ref}`ex-global-dimensions-of-incidence-algebras`(3). For every $\mathcal O$ the closed intervals of
   $\operatorname{Sub}_{\ell,\mathcal O}(G)$ are ordered by inclusion ({prf:ref}`prop-intervals-of-the-left-class`(1)), and so they are
   chains. By {prf:ref}`prop-bounds-for-the-global-dimension-of-an-incidence-algebra`(3) the global dimension is at most $1$, and by
   {prf:ref}`thm-enlarging-the-transfer-system-of-mackey-functors`(2) it is not $0$ if $\mathcal O$ is not complete. By
   {prf:ref}`prop-mackey-functors-as-modules`(3) the trivial transfer system, which is not complete because $G\neq1$, gives the assertion on
   $\mathrm{Coeff}(G;k)$. Conversely, let the global dimension of $\mathrm{Coeff}(G;k)$ be $1$. By
   {prf:ref}`thm-global-dimension-of-coefficient-systems`(1) and {prf:ref}`prop-bounds-for-the-global-dimension-of-an-incidence-algebra`(3)
   the interval from $1$ to $G$ in $\operatorname{Sub}(G)$ is a chain. Let $C$ be the largest cyclic subgroup in this chain. It contains
   every element of $G$, and so $G=C$ is cyclic. By (1) its order is a prime power.
1. Let $G$ be cyclic of order $pq$ for different prime numbers $p$ and $q$, with the subgroups $P$ of order $p$ and $Q$ of order $q$. The
   relation that consists of the equality and of the pairs $1\leq_{\mathcal O}P$ and $Q\leq_{\mathcal O}G$ is a $G$-transfer system. By
   {prf:ref}`cor-mackey-functors-and-incidence-algebras`(1) and {prf:ref}`ex-global-dimension-and-transfer-systems` the global dimensions
   for the trivial transfer system, for $\mathcal O$, and for the complete one are $2$, $1$, and $0$.
1. Let $N$ be a normal subgroup of $G$ of prime order, and let $\mathcal O$ be the transfer system of
   {prf:ref}`ex-transfer-system-of-a-normal-subgroup`, so that $J\leq_{\mathcal O}H$ if and only if $H\cap N\leq J\leq H$. Then the global
   dimension of $\mathrm{Mack}_{\mathcal O}(G;k)$ is $1$. Indeed, we have $J\preceq_{\mathcal O}H$ if and only if $J\leq H$ and $JN=HN$. If
   moreover $J\neq H$, then $N$ is not contained in $J$, since otherwise $J=JN=HN$ contains $H$. So $J\cap N=1$ and $|JN|=|J|\,|N|$. Suppose
   that $J\preceq_{\mathcal O}W\preceq_{\mathcal O}H$ with $J\neq W\neq H$. Then $|J|\,|N|=|JN|=|WN|=|W|\,|N|$, and so $J=W$, a
   contradiction. Hence the chains of $\operatorname{Sub}_{\ell,\mathcal O}(G)$ have at most two elements, and the global dimension is at
   most $1$ by {prf:ref}`cor-mackey-functors-and-incidence-algebras`(3). It is not $0$, because $1$ is not admissible in $N$. In contrast,
   if $G$ is cyclic and $n$ is the number of the prime numbers that divide its order, then the global dimension of $\mathrm{Coeff}(G;k)$ is
   $n$ by (1).
:::

% history

The axioms of Mackey functors were first formulated in the early 1970s by Dress and by Green, as Webb reports in his survey (Section 1 of
{cite}`Webb2000`). Green's paper of 1971 has the families of modules for the subgroups of $G$ with restrictions, transfers, and
conjugations. They are called $G$-functors there, and the modules are algebras, whose multiplication may be zero (Section 1.3, pp. 43–44
of {cite}`Green1971`). Dress gave the definition by a pair of functors on the finite $G$-sets in 1973, under the name of Mackey functor
(Section 2, p. 193, and Section 4, p. 201 of {cite}`Dress1973`). The same paper shows that the two notions agree (Proposition 5.1, p. 209
of {cite}`Dress1973`), which is the case of the complete transfer system in {prf:ref}`prop-mackey-functors-in-terms-of-subgroups`. Earlier
notions were the Frobenius functors of representation theory and Bredon's coefficient systems from 1967 {cite:p}`Bredon1967`, (p. 513 of
{cite}`BarnesHillKedziorek2026`). The approach by functors on a category that is constructed from the finite $G$-sets is due to Lindner
{cite:p}`Lindner1976`, (Section 2 of {cite}`Webb2000`). The orbit category, whose contravariant functors are the coefficient systems, is
described for compact Lie groups in the book of tom Dieck of 1987 (Chapter I, (10.1), p. 72 of {cite}`tomDieck1987`).

Thévenaz and Webb proved in 1990 that every Mackey functor for $G$ over a field is a direct sum of simple Mackey functors if the order of
$G$ is invertible in the field (Theorem 9.1 of {cite}`ThevenazWebb1990`). The same paper contains the example of the fixed points of a
module (Section 6 of {cite}`ThevenazWebb1990`). In 1995 they studied Mackey functors as the modules over an algebra, the Mackey algebra,
which is free of finite rank over the ring of coefficients (Propositions 3.1 and 3.2, p. 1874 of {cite}`ThevenazWebb1995`). In the same year
Greenlees and May showed that all rational Mackey functors are projective and injective, and they determined the homomorphisms between the
summands that belong to the idempotents of the rational Burnside rings by modules over the group rings of the groups $N_G(H)/H$ (Appendix A,
Proposition A.2, p. 146, and Theorem A.9, p. 149 of {cite}`GreenleesMay1995`). They contrast this with rational coefficient systems, whose
global dimension they describe as $1$ for cyclic groups of prime power order and as at least $2$ otherwise (Appendix A, p. 146 of
{cite}`GreenleesMay1995`).

Mackey functors without all transfers were studied by Lewis in connection with equivariant spectra that are indexed on incomplete universes,
as Blumberg and Hill report. They showed in 2015 that the homotopy groups of algebras over certain operads have transfers for the admissible
sets of the operad, with a double coset formula, and called these structures incomplete Mackey functors (Proposition 7.4, Corollary 7.5, and
Remark 7.7 in the version arXiv:1309.1750 of {cite}`BlumbergHill2015`). The definition by spans whose second map is admissible is in a later
paper of the same authors (Definitions 2.20 and 2.23 in the version arXiv:2104.10521 of {cite}`BlumbergHill2022`). Already in 2004 Bley and
Boltje had defined Mackey systems, which are equivalent to transfer systems if the group is finite, in order to generalise Mackey functors
{cite:p}`BleyBoltje2004`, (Remark 2.2, p. 516 of {cite}`BarnesHillKedziorek2026`). Barnes, Hill, and Kędziorek decomposed the category of
rational incomplete Mackey functors by means of the idempotents of the incomplete Burnside ring of $G$. For disk-like transfer systems the
factors are categories of contravariant functors on parts of the orbit categories of the normalisers of subgroups, and for the complete
transfer system this is the decomposition of Greenlees and May (Theorems B, C, and D, pp. 514–515 of {cite}`BarnesHillKedziorek2026`).

The global dimension of the category of rational incomplete Mackey functors is the subject of a preprint of Barnes, Bohmann, Hill, and
Kędziorek, which has not been refereed. The statements here refer to its version 1 of 4 May 2026, which was the only version in December 2026.
It shows that for a finite abelian group $G$ the global dimension of rational coefficient systems is the number of the cyclic factors of
prime power order of $G$ (Corollary 6.8, p. 19 of {cite}`BarnesBohmannHillKedziorek2026`), and that the global dimension of rational
incomplete Mackey functors decreases weakly if a disk-like transfer system of a finite abelian group is enlarged to another one (Theorem
7.1, pp. 21–22 of {cite}`BarnesBohmannHillKedziorek2026`). Conjecture 8.1 of this preprint says that for every finite group the global
dimension is a monotone function on the set of all transfer systems, and that it is $0$ only for the complete transfer system. Conjecture
8.2 says that there is a group $G$ for which the global dimension of the rational incidence algebra of the partially ordered set of the
conjugacy classes of subgroups and the global dimension of the category of rational coefficient systems are different (Conjectures 8.1 and
8.2, p. 23 of {cite}`BarnesBohmannHillKedziorek2026`).

The reduction to maps between orbits, the formula for the global dimension by intervals, its interpretation by an incidence algebra, the
monotonicity, and the example of the group of order $56$ are results of Lupini, from a preprint that has not been refereed (Theorems 1.1,
1.2, 3.1, and 4.1, and Corollary 4.2 of {cite}`LupiniMackeyFunctors2026`). They contain proofs of the two conjectures, over every field in
which the order of the group is invertible. The preprint states them for fields; the reduction to maps between orbits is proved on this page
for commutative rings in which the order of the group is invertible, by the same argument. The preprint also combines its results with those
of Kim on incidence algebras (Theorem 1, p. 3, and Corollary 1, p. 4 of {cite}`Kim2026`): the global dimension of the category of $\mathcal
O$-Mackey functors is at most the order dimension of the left class of $\mathcal O$, and at most the order dimension of the lattice of the
subgroups of $G$ (Section 5 of {cite}`LupiniMackeyFunctors2026`).

% formalisation-note

Neither Mathlib nor Tau Ceti defines Mackey functors, transfer systems, or the orbit category of a finite group. Mathlib contains spans with
one class of morphisms for each of the two legs, as in {prf:ref}`def-span`, in the file `Mathlib/CategoryTheory/Bicategory/Span/Basic.lean`
(by Robin Carlier). The files `TauCeti/CategoryTheory/Preadditive/CategoryAlgebra.lean` and `TauCeti/RingTheory/GlobalDimension.lean` of Tau
Ceti (by the Tau Ceti contributors) contain the algebra of a preadditive category and the global dimension of a ring. The category of
admissible spans with its addition, the projection formulas, the reduction to maps between orbits, and the results on the global dimension
of Mackey functors and coefficient systems are not covered. The declarations of Tau Ceti with the name `OrbitCategory` concern a different
notion, the orbit category of a category with a shift.
