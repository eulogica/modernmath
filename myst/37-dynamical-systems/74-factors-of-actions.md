(sec-factors-of-measure-preserving-actions)=
# Factors of measure-preserving actions

A factor of a measure-preserving action of a group is a second action of the same group together with a measure-preserving map between the
two spaces that carries the first action to the second one up to null sets. So a factor shows what remains of an action if only some of the
measurable sets can be observed. For example, let the integers act on a torus, the product of two circles, by the powers of a rotation of
both circles. The projection to the first circle is a factor map to the action by the powers of the rotation of that circle. It divides the
torus into the circles that lie over the points of the first one, and it divides the measure of the torus into the uniform measures on these
circles. The rotation of the torus takes each of these measures to the measure over the image point. On standard Borel spaces with finite
measures every factor divides the measure in this way, and each element of a group that preserves the measure permutes the parts up to a
null set.

This page contains, as its main results, the theorem that a factor map from a nonsingular action of a countable monoid satisfies its
equations on a conull set that the monoid maps into itself ({prf:ref}`thm-factor-maps-of-actions-on-invariant-sets`), and the corresponding
theorem for isomorphisms ({prf:ref}`thm-isomorphisms-of-actions-on-invariant-sets`); the construction of a factor from an invariant
$\sigma$-algebra, for nonsingular actions of countable monoids ({prf:ref}`thm-factors-of-actions-given-by-sigma-algebras`); the
characterisation of the factor maps between standard Borel spaces that are isomorphisms
({prf:ref}`thm-factor-maps-of-actions-that-are-isomorphisms`); and, for actions of groups that preserve a finite measure on a standard Borel
space, the theorem that each element of the group permutes the fibre measures of a factor up to a null set
({prf:ref}`thm-equivariance-of-fibre-measures`) and the theorem that, if the action is ergodic, either almost no fibre measure has an atom,
or there is a number $n$ such that almost every fibre measure is the uniform distribution on $n$ points
({prf:ref}`thm-fibres-of-ergodic-extensions`).

It also contains the definition of factor maps ({prf:ref}`def-factor-map-of-actions`) with their rules
({prf:ref}`prop-rules-for-factor-maps-of-actions`); the test on a set of generators ({prf:ref}`thm-factor-maps-and-generators`) and the
comparison with the factor maps of single maps ({prf:ref}`cor-factor-maps-of-maps-and-actions`); the almost invariant sets of a factor
({prf:ref}`thm-almost-invariant-sets-of-a-factor`); a lemma on statements that hold almost everywhere
({prf:ref}`lem-conull-sets-mapped-into-themselves-by-a-monoid`); isomorphisms of actions ({prf:ref}`def-isomorphism-of-actions` and
{prf:ref}`prop-isomorphism-of-actions-is-an-equivalence-relation`) and their comparison with the isomorphisms of single maps
({prf:ref}`cor-isomorphic-maps-and-actions`); the comparison of two factors of the same action
({prf:ref}`cor-comparison-of-factors-of-actions`); and the fibre measures ({prf:ref}`def-fibre-measures`) with examples
({prf:ref}`ex-fibre-measures`) and with their images under maps over the base ({prf:ref}`prop-images-of-fibre-measures`).

**Conventions.** Actions of semigroups, actions by measurable maps, the preimages $s^{-1}(A)=\{x\in X:sx\in A\}$, invariant measures,
nonsingular actions, and ergodic actions are as on [](#sec-ergodic-group-actions), and $\mathcal{I}_S(\mu)$ is the $\sigma$-algebra of the
almost invariant sets of an action of a semigroup $S$ ({prf:ref}`def-almost-invariant-sigma-algebra`). We have $\mathbb{N}=\{0,1,2,\dots\}$.
A measurable set is conull if its complement is a null set. The image of a measure $\mu$ under a measurable map $\varphi$ is
$\varphi_{*}\mu$, and $\delta_x$ is the point mass at $x$. Kernels are as in {prf:ref}`def-transition-kernel`. The circle group is
$\mathbb{T}=\mathbb{R}/\mathbb{Z}$, and $\lambda$ is its Haar measure with $\lambda(\mathbb{T})=1$. A measurable space is countably
separated if there is a sequence of measurable sets such that any two different points are separated by one of them
({prf:ref}`def-countably-generated`). Standard Borel spaces have this property ({prf:ref}`prop-countably-generated`).

(sec-fac-factor-maps)=
## Factor maps

:::{prf:definition} Factor maps of actions
:label: def-factor-map-of-actions

Let a semigroup $S$ act by measurable maps on two measure spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$. A *factor map* from the
action on $X$ to the action on $Y$ is a measure-preserving map $\varphi\colon X\to Y$ such that, for every $s\in S$,
$\varphi(sx)=s\varphi(x)$ for almost every $x\in X$. If there is one, then the action on $Y$ is a *factor* of the action on $X$, and the
action on $X$ is an *extension* of the action on $Y$.
:::

For example, let $\alpha\in\mathbb{T}$, let the group $\mathbb{Z}$ act on $\mathbb{T}$, with the measure $\lambda$, by
$(n,u)\mapsto u+n\alpha$, and let $m\neq0$ be an integer. The map $u\mapsto mu$ preserves $\lambda$
({prf:ref}`ex-measure-preserving-maps`(2)), and it takes $u+n\alpha$ to $mu+n(m\alpha)$. So it is a factor map to the action
$(n,u)\mapsto u+n(m\alpha)$.

A measure-preserving map $\varphi$ is a factor map if and only if, for every $s\in S$, it is a factor map from the map $x\mapsto sx$ to the
map $y\mapsto sy$ in the sense of {prf:ref}`def-factor-map`. The null set on which the equation fails may depend on $s$. For the iterates of
a single nonsingular map one obtains the factor maps of [](#sec-factors-and-isomorphisms-of-measure-preserving-maps)
({prf:ref}`cor-factor-maps-of-maps-and-actions`). If the action on $X$ preserves $\mu$, then every factor preserves its measure $\nu$, and
if the action on $X$ is ergodic, then so is every factor ({prf:ref}`prop-factors-of-ergodic-actions`(1)). In the same way mixing along a
filter passes to factors ({prf:ref}`thm-factors-of-mixing-actions`).

:::{prf:proposition} Rules for factor maps of actions
:label: prop-rules-for-factor-maps-of-actions

Let a semigroup $S$ act by measurable maps on the measure spaces $(X,\mu)$ and $(Y,\nu)$, and let $\varphi$ be a factor map from the action
on $X$ to the action on $Y$.

1. The identity map of $X$ is a factor map from the action on $X$ to itself. If $\psi$ is a factor map from the action on $Y$ to an action
   of $S$ on a measure space, then $\psi\circ\varphi$ is a factor map.
1. Let a semigroup $R$ act on $X$ and on $Y$, and let $\alpha\colon R\to S$ be a map with $rx=\alpha(r)x$ and $ry=\alpha(r)y$ for all
   $r\in R$, $x\in X$, and $y\in Y$, for example a homomorphism that defines the actions of $R$. Then $\varphi$ is a factor map for the
   actions of $R$. If $S^1$ is the monoid that arises from $S$ by adjoining an identity element, and if this element acts on $X$ and on $Y$
   as the identity map, then $\varphi$ is a factor map for the actions of $S^1$.
1. If $\varphi$ is bijective with a measurable inverse, and if $\varphi(sx)=s\varphi(x)$ for all $s\in S$ and $x\in X$, then $\varphi^{-1}$
   is a factor map from the action on $Y$ to the action on $X$.
1. If $\mu(X)=1$, then the constant map from $X$ to a space $\{y\}$ with one point, the measure $\delta_y$, and the action $sy=y$ is a
   factor map.
1. Let $\mu$ be s-finite, and let $\varphi'$ be a factor map from an action of $S$ on a measure space $(X',\mu')$ with an s-finite measure
   to an action of $S$ on $(Y',\nu')$. As the images of $\mu$ and $\mu'$ the measures $\nu$ and $\nu'$ are s-finite. The map
   $(x,x')\mapsto(\varphi(x),\varphi'(x'))$ is a factor map from the action $s(x,x')=(sx,sx')$ on $X\times X'$, with the measure
   $\mu\otimes\mu'$, to the action $s(y,y')=(sy,sy')$ on $Y\times Y'$, with the measure $\nu\otimes\nu'$.
1. Let $S$ act by measurable maps on a measure space $(X',\mu')$ with an s-finite measure, and let $S$ act on $X\times X'$ as in (5), with
   the measure $\mu\otimes\mu'$. If $\mu'(X')=1$, then the projection $(x,x')\mapsto x$ is a factor map to the action on $X$. If $\mu(X)=1$,
   then the projection $(x,x')\mapsto x'$ is a factor map to the action on $X'$.
:::

:::{prf:proof}
Items (1), (4), and (5) are statements about the maps $x\mapsto sx$ and $y\mapsto sy$ for a single element $s\in S$. So they follow from
{prf:ref}`prop-rules-for-factor-maps`(1) and from {prf:ref}`prop-factor-maps-of-products`(3) and (1).

(2) The semigroup $R$ acts by measurable maps, because $r$ acts as $\alpha(r)$ does. For $r\in R$ and almost every $x\in X$ we have
$\varphi(rx)=\varphi(\alpha(r)x)=\alpha(r)\varphi(x)=r\varphi(x)$. For the identity element of $S^1$ the equation holds at every point.

(3) The map $\varphi^{-1}$ is measure-preserving by {prf:ref}`prop-rules-for-measure-preserving-maps`(4). For $y\in Y$ and
$x=\varphi^{-1}(y)$ we have $\varphi(sx)=s\varphi(x)=sy$, that is, $\varphi^{-1}(sy)=s\varphi^{-1}(y)$.

(6) Let $\mu'(X')=1$. For a measurable set $A\subseteq X$ we have $(\mu\otimes\mu')(A\times X')=\int_A\mu'(X')\,d\mu=\mu(A)$ by the
definition of the product measure. So the first projection takes $\mu\otimes\mu'$ to $\mu$, and it satisfies the equations at every point.
If $\mu(X)=1$, then $\mu$ is s-finite, and the claim is {prf:ref}`prop-factor-maps-of-products`(2) for each $s\in S$.
:::

In (3) it is enough that $\varphi$ is a factor map and is bijective with a measurable inverse. If $\varphi(sx)=s\varphi(x)$ for all $x$
outside a null set $N$, then $\varphi^{-1}(sy)=s\varphi^{-1}(y)$ for all $y$ outside $\varphi(N)$, and $\varphi(N)$ is a null set, because
its preimage is $N$.

By (2), a factor map for the actions of a group is a factor map for the actions of every subgroup. Conversely, it is enough to check the
equations for a set of generators, if these act by nonsingular maps.

:::{prf:theorem} Factor maps and generators
:label: thm-factor-maps-and-generators

Let a monoid $S$ act by measurable maps on two measure spaces $(X,\mu)$ and $(Y,\nu)$, let $\varphi\colon X\to Y$ be measure-preserving, and
let $E\subseteq S$ be a set such that, for every $s\in E$, $\varphi(sx)=s\varphi(x)$ for almost every $x\in X$.

1. If $E$ generates $S$ as a monoid, and if the map $x\mapsto sx$ is nonsingular for $\mu$ for every $s\in E$, then $\varphi$ is a factor
   map.
1. If $S$ is a group that is generated by $E$ as a group, and if, for every $s\in E$, both $s$ and its inverse act on $X$ by maps that are
   nonsingular for $\mu$, then $\varphi$ is a factor map.
:::

:::{prf:proof}
(1) Let $S'$ be the set of the elements $s\in S$ that act on $X$ by a nonsingular map and satisfy $\varphi(sx)=s\varphi(x)$ for almost every
$x$. It contains $E$ and the identity element. Let $s,t\in S'$. The map $x\mapsto s(tx)$ is nonsingular
({prf:ref}`prop-nonsingular-maps`(1)). The equation $\varphi(sy)=s\varphi(y)$ holds for almost every $y\in X$, and since $x\mapsto tx$ is
nonsingular, it holds for $y=tx$ for almost every $x$. So $\varphi(stx)=s\varphi(tx)=st\varphi(x)$ for almost every $x$, and $st\in S'$.
Hence $S'=S$.

(2) Let $s\in E$, and let $r$ be the inverse of $s$. The equation $\varphi(sy)=s\varphi(y)$ holds for $y=rx$ for almost every $x$, since
$x\mapsto rx$ is nonsingular. It says that $\varphi(x)=s\varphi(rx)$, that is, $r\varphi(x)=\varphi(rx)$. So the elements of $E$ and their
inverses satisfy the hypotheses of (1), and they generate $S$ as a monoid.
:::

The proof of (1) applies to a semigroup without an identity element as well, if $E$ generates it as a semigroup. The condition that the
generators act by nonsingular maps cannot be omitted, not even for the monoid $\mathbb{N}$: after {prf:ref}`prop-rules-for-factor-maps`
there are two maps $T$ and $S$ of a space with three points for which the identity map is a factor map from $T$ to $S$, but not from $T^2$
to $S^2$.

:::{prf:corollary} Factor maps of maps and of the actions that they generate
:label: cor-factor-maps-of-maps-and-actions

Let $T\colon X\to X$ and $R\colon Y\to Y$ be measurable maps of the measure spaces $(X,\mu)$ and $(Y,\nu)$, let $T$ be nonsingular for
$\mu$, and let $\varphi\colon X\to Y$ be a map.

1. The map $\varphi$ is a factor map from $T$ to $R$ if and only if it is a factor map from the action of the additive monoid $\mathbb{N}$
   on $X$ by the iterates of $T$ to its action on $Y$ by the iterates of $R$.
1. Let $T$ and $R$ be bijective with measurable inverses, and let $T^{-1}$ be nonsingular for $\mu$ as well. Then $\varphi$ is a factor map
   from $T$ to $R$ if and only if it is a factor map from the action of the group $\mathbb{Z}$ on $X$ by the powers of $T$ to its action on
   $Y$ by the powers of $R$.
:::

:::{prf:proof}
In both cases the element $1$ acts as $T$ and as $R$, and so a factor map of the actions is a factor map from $T$ to $R$. The set $\{1\}$
generates the monoid $\mathbb{N}$ and the group $\mathbb{Z}$, and so the converse is {prf:ref}`thm-factor-maps-and-generators`.
:::

If $\varphi$ is a factor map to an action on $(Y,\mathcal{B},\nu)$, then the sets $\varphi^{-1}(B)$ with $B\in\mathcal{B}$ are the
measurable sets that can be observed in the factor. The factor recognises which of them are almost invariant.

:::{prf:theorem} Almost invariant sets of a factor
:label: thm-almost-invariant-sets-of-a-factor

Let a semigroup $S$ act by measurable maps on the measure spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$, let $\varphi$ be a factor
map from the action on $X$ to the action on $Y$, and let $B\in\mathcal{B}$. Then $\varphi^{-1}(B)\in\mathcal{I}_S(\mu)$ if and only if
$B\in\mathcal{I}_S(\nu)$.
:::

:::{prf:proof}
Let $s\in S$. The set $s^{-1}(\varphi^{-1}(B))$ consists of the points $x$ with $\varphi(sx)\in B$, and so it is equal almost everywhere to
$\varphi^{-1}(s^{-1}(B))$. Hence it is equal almost everywhere to $\varphi^{-1}(B)$ if and only if $\varphi^{-1}(s^{-1}(B))=\varphi^{-1}(B)$
almost everywhere. By {prf:ref}`prop-measures-of-preimages`(3) this means that $s^{-1}(B)=B$ almost everywhere.
:::

(sec-fac-countable-monoids)=
## Countable monoids

If the acting monoid is countable, then the exceptional null sets of all its elements can be removed at once, so that the monoid still acts
on the remaining set.

:::{prf:lemma} Conull sets that a countable monoid maps into themselves
:label: lem-conull-sets-mapped-into-themselves-by-a-monoid

Let a countable monoid $S$ act on a measure space $(X,\mathcal{A},\mu)$ such that the action is nonsingular for $\mu$, and let a statement
about the points of $X$ hold almost everywhere. Then there is a conull set $X_0\in\mathcal{A}$ with $sx\in X_0$ for all $s\in S$ and
$x\in X_0$ such that the statement holds at every point of $X_0$.
:::

:::{prf:proof}
The points at which the statement fails are contained in a null set $N$. For every $s\in S$ the set $s^{-1}(N)$ is a null set, and so
$X_0=X\setminus\bigcup_{s\in S}s^{-1}(N)$ is conull. Let $x\in X_0$ and $s\in S$. For every $t\in S$ we have $t(sx)=(ts)x\notin N$, and
hence $sx\in X_0$. The identity element shows that $X_0\cap N=\varnothing$, and so the statement holds on $X_0$.
:::

If $S$ is a group, then $sX_0=X_0$ for every $s\in S$. For a countable semigroup without an identity element the lemma holds too: one
adjoins an identity element that acts as the identity map. For the same reason {prf:ref}`thm-factor-maps-of-actions-on-invariant-sets`,
{prf:ref}`thm-factors-of-actions-given-by-sigma-algebras`, and {prf:ref}`thm-isomorphisms-of-actions-on-invariant-sets` hold for all
countable semigroups, because factor maps for the actions of $S$ are factor maps for the actions of $S^1$
({prf:ref}`prop-rules-for-factor-maps-of-actions`(2)).

:::{prf:theorem} Factor maps of actions on invariant sets
:label: thm-factor-maps-of-actions-on-invariant-sets

Let a countable monoid $S$ act by measurable maps on the measure spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$, let the action on
$X$ be nonsingular for $\mu$, and let $\varphi\colon X\to Y$ be measure-preserving. Then $\varphi$ is a factor map if and only if there is a
conull set $X_0\in\mathcal{A}$ with $sx\in X_0$ and $\varphi(sx)=s\varphi(x)$ for all $s\in S$ and $x\in X_0$.
:::

:::{prf:proof}
If there is such a set, then $\varphi$ is a factor map. Conversely let $\varphi$ be a factor map. Since $S$ is countable, almost every
$x\in X$ satisfies $\varphi(sx)=s\varphi(x)$ for every $s\in S$, and we apply {prf:ref}`lem-conull-sets-mapped-into-themselves-by-a-monoid`
to this statement.
:::

The theorem fails for uncountable groups. Let the group $\mathbb{T}$ act on $X=Y=\mathbb{T}$, with the measure $\lambda$, by the
translations $(s,x)\mapsto s+x$. Let $u\in\mathbb{T}$ with $u\neq0$, and let $\varphi(0)=u$ and $\varphi(x)=x$ for $x\neq0$. For every
$s\in\mathbb{T}$ we have $\varphi(s+x)=s+\varphi(x)$ if $x\neq0$ and $x\neq-s$. So $\varphi$ is a factor map. But a conull set that every
translation maps into itself is equal to $\mathbb{T}$, and $\varphi(s+0)=s\neq s+u=s+\varphi(0)$ if $s\neq0$. In this example $\varphi$ is
equal almost everywhere to the identity map, which satisfies the equations at every point.

A factor can be described on the space $X$ alone, by the $\sigma$-algebra of the sets that it observes. For a factor map $\varphi$ to an
action on $(Y,\mathcal{B},\nu)$ the $\sigma$-algebra $\mathcal{C}=\{\varphi^{-1}(B):B\in\mathcal{B}\}$ is invariant in the following sense:
for $s\in S$ and $C\in\mathcal{C}$ the set $s^{-1}(C)$ is equal almost everywhere to a set in $\mathcal{C}$. The next theorem is a converse
for countable monoids.

:::{prf:theorem} Factors of actions given by sigma-algebras
:label: thm-factors-of-actions-given-by-sigma-algebras

Let $(X,\mathcal{A})$ be a countably generated measurable space, for example a standard Borel space, let $\mu$ be a $\sigma$-finite measure
on $\mathcal{A}$, and let a countable monoid $S$ act on $X$ such that the action is nonsingular for $\mu$. Let
$\mathcal{C}\subseteq\mathcal{A}$ be a $\sigma$-algebra on $X$ such that, for all $s\in S$ and $C\in\mathcal{C}$, the set $s^{-1}(C)$ is
equal almost everywhere to a set in $\mathcal{C}$. Then there are a standard Borel space $Y$, an action of $S$ on $Y$ by measurable maps,
and a measurable map $\varphi\colon X\to Y$ with the following properties:

1. $\varphi(sx)=s\varphi(x)$ for all $s\in S$ and $x\in X$; in particular $\varphi$ is a factor map to the action on $Y$ with the measure
   $\varphi_{*}\mu$;
1. for every measurable set $B\subseteq Y$ the set $\varphi^{-1}(B)$ is equal almost everywhere to a set in $\mathcal{C}$, and every set in
   $\mathcal{C}$ is equal almost everywhere to a set $\varphi^{-1}(B)$ with a measurable set $B\subseteq Y$.
:::

:::{prf:proof}
We first ignore the action. {prf:ref}`thm-factors-given-by-sigma-algebras`, applied to the identity map of $X$, gives a standard Borel space
$Y_0$ and a measurable map $\varphi_0\colon X\to Y_0$ with the property (2) for $\varphi_0$ and $Y_0$ in the place of $\varphi$ and $Y$. The
map $\varphi$ will record the values of $\varphi_0$ at all points $tx$ with $t\in S$.

Let $Y=Y_0^S$ with the product $\sigma$-algebra. This is a standard Borel space, since $S$ is countable. For $s\in S$ and $y\in Y$ let
$(sy)_t=y_{ts}$. For $r,s\in S$ we have $(r(sy))_t=(sy)_{tr}=y_{trs}=((rs)y)_t$, and the identity element of $S$ acts as the identity map.
So this is an action, and it is an action by measurable maps. The map $\varphi\colon X\to Y$ with $\varphi(x)_t=\varphi_0(tx)$ is
measurable, and $\varphi(sx)_t=\varphi_0(tsx)=\varphi(x)_{ts}=(s\varphi(x))_t$. So (1) holds.

The $\sigma$-algebra of $Y$ is generated by the sets $\{y:y_t\in B\}$ with $t\in S$ and measurable $B\subseteq Y_0$. Hence the
$\sigma$-algebra of the sets $\varphi^{-1}(B')$ with measurable $B'\subseteq Y$ is generated by the sets $t^{-1}(\varphi_0^{-1}(B))$
({prf:ref}`prop-measurable-maps`(3)). The set $\varphi_0^{-1}(B)$ is equal almost everywhere to a set $C\in\mathcal{C}$. Since $t$ acts by a
nonsingular map, $t^{-1}(\varphi_0^{-1}(B))$ is equal almost everywhere to $t^{-1}(C)$ ({prf:ref}`prop-nonsingular-maps`(2)), and so to a
set in $\mathcal{C}$. The sets in $\mathcal{A}$ that are equal almost everywhere to a set in $\mathcal{C}$ form a $\sigma$-algebra
({prf:ref}`prop-negligible-sets`(4)), and therefore it contains all sets $\varphi^{-1}(B')$.

Conversely let $C\in\mathcal{C}$. There is a measurable set $B\subseteq Y_0$ such that $\varphi_0^{-1}(B)$ is equal almost everywhere to
$C$. For the identity element $e$ of $S$ we have $\varphi(x)_e=\varphi_0(x)$, and so $\varphi_0^{-1}(B)=\varphi^{-1}(\{y\in Y:y_e\in B\})$.
:::

On standard Borel spaces the $\sigma$-algebra determines the factor up to an isomorphism modulo null sets
({prf:ref}`cor-comparison-of-factors-of-actions`).

(sec-fac-isomorphisms)=
## Isomorphisms

An isomorphism modulo null sets between single maps is a bijection between conull sets that the maps send into themselves
({prf:ref}`def-isomorphism-modulo-null-sets`). For an uncountable group the equations of a factor map need not hold on such a set, and so
the following definition uses maps of the whole spaces that are inverse to each other almost everywhere.

:::{prf:definition} Isomorphic actions
:label: def-isomorphism-of-actions

Let a semigroup $S$ act by measurable maps on the measure spaces $(X,\mu)$ and $(Y,\nu)$. An *isomorphism modulo null sets* between the two
actions is a pair that consists of a factor map $\varphi\colon X\to Y$ from the action on $X$ to the action on $Y$ and of a factor map
$\psi\colon Y\to X$ from the action on $Y$ to the action on $X$ such that $\psi(\varphi(x))=x$ for almost every $x\in X$ and
$\varphi(\psi(y))=y$ for almost every $y\in Y$. If there is one, then the actions are *isomorphic modulo null sets*. A factor map $\varphi$
*is* an isomorphism modulo null sets if there is $\psi$ such that $(\varphi,\psi)$ is one.
:::

The map $\psi$ is determined by $\varphi$ up to a null set. If $(\varphi,\psi')$ is an isomorphism modulo null sets as well, then
$\psi'(y)=\psi(\varphi(\psi'(y)))=\psi(y)$ for almost every $y\in Y$, because $\psi'$ is measure-preserving and so $\psi(\varphi(x))=x$
holds for $x=\psi'(y)$ for almost every $y$.

:::{prf:proposition} Isomorphism of actions is an equivalence relation
:label: prop-isomorphism-of-actions-is-an-equivalence-relation

Isomorphism modulo null sets is a reflexive, symmetric, and transitive relation between the actions of a semigroup $S$ by measurable maps on
measure spaces. If the actions of $S$ on $(X,\mu)$ and $(Y,\nu)$ are isomorphic modulo null sets, then the first one is ergodic for $\mu$ if
and only if the second one is ergodic for $\nu$.
:::

:::{prf:proof}
The identity map with itself is an isomorphism, and if $(\varphi,\psi)$ is an isomorphism, then so is $(\psi,\varphi)$. Let $(\varphi,\psi)$
be an isomorphism between the actions on $X$ and $Y$, and let $(\varphi',\psi')$ be one between the actions on $Y$ and $W$. By
{prf:ref}`prop-rules-for-factor-maps-of-actions`(1) the maps $\varphi'\circ\varphi$ and $\psi\circ\psi'$ are factor maps. Since $\varphi$ is
measure-preserving, $\psi'(\varphi'(y))=y$ holds for $y=\varphi(x)$ for almost every $x\in X$, and so
$\psi(\psi'(\varphi'(\varphi(x))))=\psi(\varphi(x))=x$ for almost every $x$. In the same way $\varphi'(\varphi(\psi(\psi'(w))))=w$ for
almost every $w\in W$. The last claim follows from {prf:ref}`prop-factors-of-ergodic-actions`(1), applied to $\varphi$ and to $\psi$.
:::

:::{prf:theorem} Isomorphisms of actions on invariant sets
:label: thm-isomorphisms-of-actions-on-invariant-sets

Let a countable monoid $S$ act by measurable maps on the measure spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$, let the action on
$X$ be nonsingular for $\mu$, and let $\varphi\colon X\to Y$ and $\psi\colon Y\to X$ be measure-preserving maps. The following are
equivalent:

- (a) $(\varphi,\psi)$ is an isomorphism modulo null sets between the two actions;
- (b) there are conull sets $X_0\in\mathcal{A}$ and $Y_0\in\mathcal{B}$ such that $sx\in X_0$ and $sy\in Y_0$ for all $s\in S$, $x\in X_0$,
  and $y\in Y_0$, the maps $\varphi$ and $\psi$ restrict to mutually inverse bijections between $X_0$ and $Y_0$, and
  $\varphi(sx)=s\varphi(x)$ for all $s\in S$ and $x\in X_0$.
:::

:::{prf:proof}
Let (b) hold. Then $\varphi$ is a factor map, and the maps are inverse to each other almost everywhere. Let $s\in S$, let $y\in Y_0$, and
let $x=\psi(y)$. We have $x\in X_0$ and $\varphi(x)=y$, and since $sx\in X_0$, we obtain
$\psi(sy)=\psi(s\varphi(x))=\psi(\varphi(sx))=sx=s\psi(y)$. So $\psi$ is a factor map.

Let (a) hold. Since $\varphi$ is a factor map and $\nu=\varphi_{*}\mu$, the action on $Y$ is nonsingular for $\nu$
({prf:ref}`prop-images-of-invariant-measures`). By {prf:ref}`lem-conull-sets-mapped-into-themselves-by-a-monoid` there is a conull set
$X_1\in\mathcal{A}$ with $sx\in X_1$ for all $s\in S$ and $x\in X_1$ such that $\psi(\varphi(x))=x$ and $\varphi(sx)=s\varphi(x)$ for all
$s\in S$ and $x\in X_1$. Since $\psi$ is measure-preserving, we have $\psi(y)\in X_1$ for almost every $y\in Y$. So the lemma gives a conull
set $Y_0\in\mathcal{B}$ with $sy\in Y_0$ for all $s\in S$ and $y\in Y_0$ such that $\varphi(\psi(y))=y$ and $\psi(y)\in X_1$ for every
$y\in Y_0$. Let $X_0=X_1\cap\varphi^{-1}(Y_0)$. This set is conull. If $x\in X_0$ and $s\in S$, then $sx\in X_1$ and
$\varphi(sx)=s\varphi(x)\in Y_0$, and so $sx\in X_0$. We have $\varphi(X_0)\subseteq Y_0$ by definition. If $y\in Y_0$, then
$\psi(y)\in X_1$ and $\varphi(\psi(y))=y\in Y_0$, and so $\psi(y)\in X_0$. Hence $\varphi$ and $\psi$ restrict to mutually inverse
bijections between $X_0$ and $Y_0$.
:::

The proof that (b) implies (a) does not use that $S$ is countable or that the action on $X$ is nonsingular. For the converse the action on
$X$ has to be nonsingular. For example, let $X=\{0,1,2\}$ with the $\sigma$-algebra that is generated by $\{0\}$, let $Y=\{0,1\}$ with all
subsets, and let $\mu$ and $\nu$ be the point masses at $0$. Let $T(0)=T(1)=1$, $T(2)=2$, and $R(0)=R(1)=1$, and let $\mathbb{N}$ act by the
iterates of $T$ and $R$. The maps $\varphi$ and $\psi$ with $\varphi(0)=0$, $\varphi(1)=\varphi(2)=1$, $\psi(0)=0$, and $\psi(1)=1$ satisfy
$\varphi(T^n(0))=R^n(0)$ and $\psi(R^n(0))=T^n(0)$ for every $n$, and so they form an isomorphism modulo null sets. But the only conull set
that $T$ maps into itself is $X$, and $\varphi$ is not injective.

For the standard atomless probability space the notion agrees with the conjugacy of {prf:ref}`def-pmp-actions`: two actions of a countable
group on this space that preserve the measure are isomorphic modulo null sets if and only if they are conjugate. For let $(\varphi,\psi)$ be
an isomorphism modulo null sets. By {prf:ref}`thm-isomorphisms-of-actions-on-invariant-sets` the map $\varphi$ restricts to an isomorphism
modulo null sets of the measure spaces, and by {prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`, for the identity maps, $\varphi$ is
equal almost everywhere to a Borel isomorphism $\theta$ of the space onto itself that preserves the measure. Since the actions preserve the
measure, $\theta(gx)=g\theta(x)$ for every element $g$ of the group and almost every $x$. So $\theta$ carries one action to the other one up
to null sets. Conversely a measure-preserving Borel isomorphism $\theta$ with these equations and its inverse form an isomorphism modulo
null sets, by {prf:ref}`prop-rules-for-factor-maps-of-actions`(3) and the remark after it.

:::{prf:corollary} Isomorphic maps and isomorphic actions
:label: cor-isomorphic-maps-and-actions

Let $(X,\mu)$ and $(Y,\nu)$ be nonempty measure spaces, let $T\colon X\to X$ be nonsingular for $\mu$, and let $R\colon Y\to Y$ be
measurable.

1. The maps $T$ and $R$ are isomorphic modulo null sets if and only if the actions of the monoid $\mathbb{N}$ by the iterates of $T$ and by
   the iterates of $R$ are isomorphic modulo null sets.
1. Let $T$ and $R$ be bijective with measurable inverses, and let $T^{-1}$ be nonsingular for $\mu$ as well. Then $T$ and $R$ are isomorphic
   modulo null sets if and only if the actions of the group $\mathbb{Z}$ by the powers of $T$ and by the powers of $R$ are.
:::

:::{prf:proof}
Let $(\varphi,\psi)$ be an isomorphism modulo null sets between the actions of $\mathbb{N}$ or of $\mathbb{Z}$. Since $1$ acts as $T$ and as
$R$, we have $\varphi(T(x))=R(\varphi(x))$ for almost every $x$. So $T$ and $R$ are isomorphic modulo null sets by
{prf:ref}`thm-isomorphism-by-almost-inverse-maps`.

Conversely let $T$ and $R$ be isomorphic modulo null sets. By the same theorem there are measure-preserving maps $\varphi\colon X\to Y$ and
$\psi\colon Y\to X$ and conull sets $X_0$ and $Y_0$ with $T(X_0)\subseteq X_0$ and $R(Y_0)\subseteq Y_0$ such that $\varphi$ and $\psi$
restrict to mutually inverse bijections between $X_0$ and $Y_0$ and $\varphi(T(x))=R(\varphi(x))$ for every $x\in X_0$. By induction
$\varphi(T^n(x))=R^n(\varphi(x))$ for all $n\in\mathbb{N}$ and $x\in X_0$. So the condition (b) of
{prf:ref}`thm-isomorphisms-of-actions-on-invariant-sets` holds for the actions of $\mathbb{N}$, and $(\varphi,\psi)$ is an isomorphism
modulo null sets between them. This proves (1). In particular $\varphi$ is a factor map from $T$ to $R$, and $\psi$ is a factor map from $R$
to $T$. In (2) $\varphi$ is a factor map for the actions of $\mathbb{Z}$ by {prf:ref}`cor-factor-maps-of-maps-and-actions`(2). So $R$ and
$R^{-1}$ are nonsingular for $\nu$ ({prf:ref}`prop-images-of-invariant-measures`), and by the same corollary $\psi$ is a factor map for the
actions of $\mathbb{Z}$ as well. The two maps are inverse to each other almost everywhere.
:::

For standard Borel spaces the map $\psi$ need not be given: a factor map from a nonsingular action is an isomorphism as soon as it is
injective on a conull set. This holds for all semigroups, countable or not.

:::{prf:theorem} Factor maps of actions that are isomorphisms
:label: thm-factor-maps-of-actions-that-are-isomorphisms

Let a semigroup $S$ act by measurable maps on the standard Borel spaces $(X,\mathcal{A})$ and $(Y,\mathcal{B})$ with the measures $\mu$ and
$\nu$. Let $X$ be nonempty, let the action on $X$ be nonsingular for $\mu$, and let $\varphi$ be a factor map from the action on $X$ to the
action on $Y$. The following are equivalent:

- (a) $\varphi$ is an isomorphism modulo null sets;
- (b) there is a conull set $X_1\in\mathcal{A}$ on which $\varphi$ is injective;
- (c) for every $A\in\mathcal{A}$ there is $B\in\mathcal{B}$ with $\varphi^{-1}(B)=A$ almost everywhere.
:::

:::{prf:proof}
We apply {prf:ref}`thm-factor-maps-that-are-isomorphisms` to $\varphi$ as a factor map from the identity map of $X$ to the identity map of
$Y$. It says that (b) and (c) are equivalent, and that they are equivalent to the following condition: there are conull sets
$X_0\in\mathcal{A}$ and $Y_0\in\mathcal{B}$ such that $\varphi$ restricts to a bijection from $X_0$ to $Y_0$ which is an isomorphism modulo
null sets of the measure spaces. We compare this condition with (a).

Let (a) hold with the map $\psi$. Then $\psi(\varphi(x))=x$ for every point $x$ outside a null set, and $\varphi$ is injective on the
complement of this null set. So (b) holds.

Conversely let $X_0$ and $Y_0$ be as in the condition. Let $\psi\colon Y\to X$ be equal to the inverse of the bijection on $Y_0$ and
constant on $Y\setminus Y_0$. This map is measure-preserving by {prf:ref}`prop-factor-maps-defined-almost-everywhere`(2), applied to the
inverse and to the identity maps of $Y$ and $X$. We have $\psi(\varphi(x))=x$ for $x\in X_0$ and $\varphi(\psi(y))=y$ for $y\in Y_0$. Let
$s\in S$. Since the action on $X$ is nonsingular, almost every $x\in X_0$ satisfies $sx\in X_0$ and $\varphi(sx)=s\varphi(x)$, and then

$$
\psi(s\varphi(x))=\psi(\varphi(sx))=sx=s\psi(\varphi(x)) .
$$

The set of the points $y\in Y$ with $\psi(sy)\neq s\psi(y)$ is measurable by {prf:ref}`thm-measurable-diagonal`, because $X$ is countably
separated ({prf:ref}`prop-countably-generated`). Its preimage under $\varphi$ is a null set of $\mu$, and so it is a null set of $\nu$.
Hence $\psi$ is a factor map.
:::

A factor of an action is given by a map to another space, and different maps can describe the same factor. On standard Borel spaces they do
so if they observe the same sets.

:::{prf:corollary} Comparison of factors of an action
:label: cor-comparison-of-factors-of-actions

Let a semigroup $S$ act on a nonempty measure space $(X,\mathcal{A},\mu)$ such that the action is nonsingular for $\mu$, and for $i=1,2$ let
$\varphi_i$ be a factor map to an action of $S$ by measurable maps on a measure space $(Y_i,\mathcal{B}_i,\nu_i)$. Let $Y_2$ be a standard
Borel space.

1. There is a factor map $\theta$ from the action on $Y_1$ to the action on $Y_2$ with $\theta\circ\varphi_1=\varphi_2$ almost everywhere if
   and only if for every $B\in\mathcal{B}_2$ there is $B'\in\mathcal{B}_1$ with $\varphi_1^{-1}(B')=\varphi_2^{-1}(B)$ almost everywhere.
   Every measurable map $\theta\colon Y_1\to Y_2$ with $\theta\circ\varphi_1=\varphi_2$ almost everywhere is a factor map, and any two such
   maps are equal almost everywhere for $\nu_1$.
1. Let $Y_1$ be a standard Borel space as well, and suppose that every set $\varphi_1^{-1}(B')$ with $B'\in\mathcal{B}_1$ is equal almost
   everywhere to a set $\varphi_2^{-1}(B)$ with $B\in\mathcal{B}_2$, and conversely. Then there is an isomorphism modulo null sets
   $(\theta,\theta')$ between the actions on $Y_1$ and $Y_2$ with $\theta\circ\varphi_1=\varphi_2$ and $\theta'\circ\varphi_2=\varphi_1$
   almost everywhere.
:::

:::{prf:proof}
The spaces $Y_1$ and $Y_2$ are not empty, since $X$ is not empty. (1) We regard $\varphi_1$ and $\varphi_2$ as factor maps from the identity
map of $X$ to the identity maps of $Y_1$ and $Y_2$. By {prf:ref}`thm-comparison-of-factors`(1) and (2) there is a measurable map $\theta$
with $\theta\circ\varphi_1=\varphi_2$ almost everywhere if and only if the condition on the sets holds, such a map is measure-preserving,
and two such maps are equal almost everywhere. For $s\in S$ the maps $\varphi_1$ and $\varphi_2$ are factor maps from the nonsingular map
$x\mapsto sx$ of $X$ to the maps $y\mapsto sy$ of $Y_1$ and $Y_2$. So $\theta$ is a factor map from the one of these two maps to the other
one by item (2) of that theorem. Hence it is a factor map of the actions.

(2) By (1) there are factor maps $\theta$ and $\theta'$ with the two equations. We have
$\theta'\circ\theta\circ\varphi_1=\theta'\circ\varphi_2=\varphi_1$ almost everywhere. The identity map of $Y_1$ has the same property, and
by the uniqueness in (1), for the pair $\varphi_1,\varphi_1$, we obtain $\theta'(\theta(y))=y$ for almost every $y\in Y_1$. In the same way
$\theta(\theta'(y))=y$ for almost every $y\in Y_2$.
:::

The isomorphism in (2) is compatible with the two factor maps. Two factors can also be isomorphic without having the same sets: the two
projections of a product $X'\times X'$ of an action with itself are an example, if $\mu'(X')=1$ and $\mu'$ has not only the values $0$ and
$1$. Together with {prf:ref}`thm-factors-of-actions-given-by-sigma-algebras` the corollary shows the following. For a countable monoid that
acts by nonsingular maps on a standard Borel space with a $\sigma$-finite measure, the factors on standard Borel spaces correspond to the
invariant $\sigma$-algebras, if factors are identified by means of isomorphisms as in (2), and $\sigma$-algebras if they have the same
members up to null sets.

(sec-fac-fibre-measures)=
## The fibre measures of a factor

Let $\pi\colon X\to Z$ be a measure-preserving map. The fibres $\pi^{-1}(z)$ are often null sets. If $X$ is a standard Borel space, then the
measure on $X$ can nevertheless be divided into measures on the fibres.

:::{prf:definition} Fibre measures
:label: def-fibre-measures

Let $X$ be a nonempty standard Borel space with a finite measure $\mu$. Let $Z$ be a countably separated measurable space, for example a
standard Borel space, let $\pi\colon X\to Z$ be measurable, and let $\varrho=\pi_{*}\mu$. A family $(\mu_z)_{z\in Z}$ of probability
measures on $X$ is a family of *fibre measures* of $\mu$ over $\pi$ if $z\mapsto\mu_z$ is a kernel from $Z$ to $X$ and

$$
\mu\big(A\cap\pi^{-1}(C)\big)=\int_C\mu_z(A)\,d\varrho(z)
$$

for all measurable sets $A\subseteq X$ and $C\subseteq Z$. Such a family is also called a *disintegration* of $\mu$ over the factor $\pi$.
:::

By {prf:ref}`thm-disintegration-along-a-map`(1) there is such a family, and if $(\mu_z)$ and $(\mu'_z)$ are two of them, then $\mu_z=\mu'_z$
for $\varrho$-almost every $z$. We therefore speak of *the* fibre measures of $\mu$ over $\pi$, and a statement about $\mu_z$ for almost
every $z$ does not depend on the choice. By item (2) of the same theorem the condition in the definition says that

$$
\mu=\int\mu_z\,d\varrho(z)\qquad\text{and}\qquad\mu_z\big(\pi^{-1}(z)\big)=1\text{ for }\varrho\text{-almost every }z\in Z .
$$

The condition on $Z$ is needed only for the second equation, which can fail without it, as the example after
{prf:ref}`thm-disintegration-along-a-map` shows. The existence and the uniqueness of the measures hold for every measurable space $Z$, and
so do {prf:ref}`prop-images-of-fibre-measures`, {prf:ref}`thm-equivariance-of-fibre-measures`, and
{prf:ref}`thm-fibres-of-ergodic-extensions`, with the same proofs.

If $\mu(X)=1$, then the kernel $z\mapsto\mu_z$ is a regular conditional distribution of the identity map of $X$ given $\pi$
({prf:ref}`thm-existence-of-conditional-distributions`(1)). So $\int f\,d\mu_{\pi(x)}$ is the conditional expectation of $f$ given $\pi$ at
the point $x$, for every $f\in L^1(\mu)$ and almost every $x\in X$ ({prf:ref}`thm-conditional-expectations-as-integrals`).

:::{prf:example} Fibre measures
:label: ex-fibre-measures

1. If $Z=\{c\}$ has only one point and $\mu(X)=1$, then $\mu_c=\mu$.
1. If $Z=X$ and $\pi$ is the identity map, then $\mu_x=\delta_x$ for $\mu$-almost every $x$.
1. Let $Z$ and $W$ be nonempty standard Borel spaces, let $\varrho$ be a finite measure on $Z$, and let $\vartheta$ be a probability measure
   on $W$. The fibre measures of $\varrho\otimes\vartheta$ over the projection $Z\times W\to Z$ are the measures $\delta_z\otimes\vartheta$,
   for $\varrho$-almost every $z$.
1. The fibre measures of $\lambda$ over the map $\pi\colon\mathbb{T}\to\mathbb{T}$, $\pi(u)=2u$, are the measures
   $\lambda_z=\frac12(\delta_u+\delta_{u'})$, where $u$ and $u'=u+\frac12$ are the two solutions of the equation $2u=z$, for almost every
   $z$.
:::

:::{prf:proof}
In each case we show that the given measures satisfy the equation of {prf:ref}`def-fibre-measures`. They form a probability kernel; in (4)
this holds because $u$ can be chosen as a measurable function of $z$. (1) We have $\varrho=\delta_c$. For $C=Z$ the equation is
$\mu(A)=\mu_c(A)$. (2) We have $\varrho=\mu$, and $\mu(A\cap C)=\int_C1_A\,d\mu$. (3) For measurable $A\subseteq Z\times W$ and
$C\subseteq Z$ let $A_z=\{w\in W:(z,w)\in A\}$. Then $(\varrho\otimes\vartheta)(A\cap(C\times W))=\int_C\vartheta(A_z)\,d\varrho(z)$, and
$\vartheta(A_z)=(\delta_z\otimes\vartheta)(A)$.

(4) The maps $\pi$ and $u\mapsto u+\frac12$ preserve $\lambda$ ({prf:ref}`ex-measure-preserving-maps`), and $\pi(u+\frac12)=\pi(u)$.
Therefore

$$
\lambda\big(A\cap\pi^{-1}(C)\big)=\int_{\pi^{-1}(C)}\tfrac12\big(1_A(u)+1_A(u+\tfrac12)\big)\,d\lambda(u)
=\int_{\pi^{-1}(C)}\lambda_{\pi(u)}(A)\,d\lambda(u)
$$

for all Borel sets $A,C\subseteq\mathbb{T}$. Since $\pi$ takes $\lambda$ to $\lambda$, the last integral is
$\int_C\lambda_z(A)\,d\lambda(z)$.
:::

:::{prf:proposition} Images of fibre measures
:label: prop-images-of-fibre-measures

Let $\mu$, $\pi\colon X\to Z$, and $\varrho$ be as in {prf:ref}`def-fibre-measures`. Let $X'$ be a nonempty standard Borel space, and let
$\pi'\colon X'\to Z$ and $\eta\colon X\to X'$ be measurable maps with $\pi'\circ\eta=\pi$. Then for $\varrho$-almost every $z\in Z$ the
image $\eta_{*}\mu_z$ is the fibre measure of $\eta_{*}\mu$ over $\pi'$ at $z$.
:::

:::{prf:proof}
We have $\pi'_{*}(\eta_{*}\mu)=\pi_{*}\mu=\varrho$, and $z\mapsto\eta_{*}\mu_z$ is a probability kernel. For measurable sets $A\subseteq X'$
and $C\subseteq Z$ the preimage of $A\cap\pi'^{-1}(C)$ under $\eta$ is $\eta^{-1}(A)\cap\pi^{-1}(C)$, and so

$$
\eta_{*}\mu\big(A\cap\pi'^{-1}(C)\big)=\int_C\mu_z(\eta^{-1}(A))\,d\varrho(z)=\int_C\eta_{*}\mu_z(A)\,d\varrho(z) .
$$

The claim follows from the uniqueness of the fibre measures.
:::

Now let a group act on both spaces such that $\pi$ is a factor map. If its equations hold at every point, then an element $g$ takes the
fibre over $z$ to the fibre over $gz$. If $g$ preserves $\mu$, one expects that it also takes the measure $\mu_z$ to $\mu_{gz}$.

:::{prf:theorem} Equivariance of the fibre measures
:label: thm-equivariance-of-fibre-measures

Let $\mu$, $\pi\colon X\to Z$, and $\varrho$ be as in {prf:ref}`def-fibre-measures`. Let a group $G$ act by measurable maps on $X$ and on
$Z$, let the action on $X$ preserve $\mu$, and let $\pi$ be a factor map from the action on $X$ to the action on $Z$, for the measures $\mu$
and $\varrho$. For $g\in G$ let $g_{*}\mu_z$ be the image of $\mu_z$ under the map $x\mapsto gx$. Then for every $g\in G$ we have
$g_{*}\mu_z=\mu_{gz}$ for $\varrho$-almost every $z\in Z$.
:::

:::{prf:proof}
The action on $Z$ preserves $\varrho$ ({prf:ref}`prop-factors-of-ergodic-actions`(1)). Let $g\in G$, and for $z\in Z$ let
$\eta_z=g_{*}\mu_{g^{-1}z}$, where $g^{-1}$ is the inverse of $g$. Then $z\mapsto\eta_z$ is a probability kernel from $Z$ to $X$, because
$\eta_z(A)=\mu_{g^{-1}z}(g^{-1}A)$ for measurable $A\subseteq X$, with $g^{-1}A=\{x\in X:gx\in A\}$. Let $C\subseteq Z$ be measurable. Since
$z\mapsto gz$ preserves $\varrho$, the substitution $z=gz'$ gives

$$
\int_C\eta_z(A)\,d\varrho(z)=\int_{g^{-1}C}\mu_{z'}(g^{-1}A)\,d\varrho(z')=\mu\big(g^{-1}A\cap\pi^{-1}(g^{-1}C)\big) .
$$

The set $\pi^{-1}(g^{-1}C)$ consists of the points $x$ with $g\pi(x)\in C$. It is equal almost everywhere to the set of the points $x$ with
$\pi(gx)\in C$, that is, to $g^{-1}\pi^{-1}(C)$. So the last number is $\mu(g^{-1}(A\cap\pi^{-1}(C)))=\mu(A\cap\pi^{-1}(C))$. By the
uniqueness of the fibre measures $\eta_z=\mu_z$ for almost every $z$. Since $z\mapsto gz$ preserves $\varrho$, it follows that
$\eta_{gz}=\mu_{gz}$ for almost every $z$, and $\eta_{gz}=g_{*}\mu_z$.
:::

If $G$ is countable, then by {prf:ref}`lem-conull-sets-mapped-into-themselves-by-a-monoid` there is a conull set $Z_0\subseteq Z$ with
$gZ_0=Z_0$ and $g_{*}\mu_z=\mu_{gz}$ for all $g\in G$ and $z\in Z_0$. For monoids the theorem fails. The map $\pi(u)=2u$ of $\mathbb{T}$ is
a factor map from $\pi$ to $\pi$, and so it is one for the action of $\mathbb{N}$ by the iterates of $\pi$. With the fibre measures
$\lambda_z$ of {prf:ref}`ex-fibre-measures`(4) we have $\pi_{*}\lambda_z=\delta_z$, but $\lambda_{\pi(z)}=\frac12(\delta_z+\delta_{z+1/2})$.

For a group that preserves $\mu$, the theorem shows that the number $\mu_{\pi(x)}(\{x\})$, the measure of a point within its fibre, does not
change along the orbits, up to null sets. If the action is ergodic, this number is constant almost everywhere, and it determines the kind of
the fibre measures.

:::{prf:theorem} The fibres of an ergodic extension
:label: thm-fibres-of-ergodic-extensions

Let $\mu$, $\pi\colon X\to Z$, and $\varrho$ be as in {prf:ref}`def-fibre-measures`, and let $\mu(X)>0$. Let a group $G$ act by measurable
maps on $X$ and on $Z$, let the action on $X$ be ergodic for $\mu$, and let $\pi$ be a factor map from the action on $X$ to the action on
$Z$, for the measures $\mu$ and $\varrho$. Then exactly one of the following holds:

- (a) for $\varrho$-almost every $z\in Z$ the measure $\mu_z$ has no atoms;
- (b) there is an integer $n\geq1$ such that for $\varrho$-almost every $z\in Z$ the measure $\mu_z$ is the uniform distribution on a set
  with $n$ elements.
:::

:::{prf:proof}
The function $(z,x)\mapsto\mu_z(\{x\})$ on $Z\times X$ is measurable. This is {prf:ref}`lem-integrals-against-a-kernel`(1) for the kernel
$(z,x)\mapsto\mu_z$ from $Z\times X$ to $X$ and the set of the points $((z,x),x')$ with $x'=x$, which is measurable by
{prf:ref}`thm-measurable-diagonal`, since $X$ is countably separated ({prf:ref}`prop-countably-generated`). So the function

$$
h(x)=\mu_{\pi(x)}(\{x\})
$$

on $X$ is measurable. Let $g\in G$. For almost every $x\in X$ we have $\pi(gx)=g\pi(x)$ and $g_{*}\mu_{\pi(x)}=\mu_{g\pi(x)}$, since
$\varrho$ is the image of $\mu$ under $\pi$. For such $x$

$$
h(gx)=\mu_{g\pi(x)}(\{gx\})=\mu_{\pi(x)}(\{x'\in X:gx'=gx\})=h(x) .
$$

By {prf:ref}`thm-invariant-functions-of-ergodic-actions` there is a number $c\in[0,1]$ with $h(x)=c$ for almost every $x\in X$. By the
equation in {prf:ref}`def-fibre-measures` the image of $\mu$ under the map $x\mapsto(\pi(x),x)$ and the measure
$D\mapsto\int\mu_z(\{x\in X:(z,x)\in D\})\,d\varrho(z)$ on $Z\times X$ agree on the sets $C\times A$, and so they are equal
({prf:ref}`thm-uniqueness-of-measures`). The set of the pairs $(z,x)$ with $\mu_z(\{x\})\neq c$ is a null set for the first of them, and
hence for the second one. So for $\varrho$-almost every $z$ we have $\mu_z(\{x\})=c$ for $\mu_z$-almost every $x$. Let $z$ be such a point.

If $c=0$, then a point $x$ with $\mu_z(\{x\})>0$ would belong to a null set of $\mu_z$, which is impossible. So $\mu_z$ has no atoms by
{prf:ref}`prop-atoms-of-measures`(3). If $c>0$, let $F$ be the set of the points $x$ with $\mu_z(\{x\})=c$. It has at most $1/c$ elements,
and $\mu_z(F)=1$. So $c|F|=1$, and $\mu_z$ is the uniform distribution on $F$. The number $n=|F|=1/c$ does not depend on $z$. Since
$\varrho(Z)>0$, the two cases exclude each other.
:::

For example, let $\alpha$ be the class of an irrational number, and let $m\geq1$ be an integer. The rotation $u\mapsto u+\alpha$ of
$\mathbb{T}$ is ergodic ({prf:ref}`ex-eigenvalues-on-the-circle`(1)), and $u\mapsto mu$ is a factor map from it to the rotation
$u\mapsto u+m\alpha$. Here (b) holds with $n=m$, since the fibre measures are uniform on the solutions $u$ of $mu=z$, as in
{prf:ref}`ex-fibre-measures`(4). If the rotation of the torus in the example at the beginning of the page is ergodic, then it is an example
for (a).

For monoids the theorem fails. Let $T$ be the one-sided Bernoulli shift whose base is the set $\{0,1\}$ with the measure
$\frac13\delta_0+\frac23\delta_1$ ({prf:ref}`def-bernoulli-shift`), and let $\mu$ be its measure on $\{0,1\}^{\mathbb{N}}$. The map $T$ is
ergodic ({prf:ref}`cor-bernoulli-shifts-are-ergodic`), and it is a factor map from $T$ to $T$. For a letter $a$ and a sequence $z$ let $az$
be the sequence $(a,z_0,z_1,\dots)$. The map $(a,z)\mapsto az$ takes the product of $\frac13\delta_0+\frac23\delta_1$ and $\mu$ to $\mu$
({prf:ref}`prop-rules-for-infinite-products`(4)), and $T(az)=z$. So the fibre measures of $\mu$ over $T$ are the measures
$\frac13\delta_{0z}+\frac23\delta_{1z}$, for almost every $z$. They have atoms, but they are not uniform distributions.

% history

Von Neumann considered in 1932 flows on complete and separable metric spaces with a measure, that is, actions of $\mathbb{R}$, for which the
group law holds up to null sets that depend on the times. He called two flows isomorphic if a measure-preserving bijection between conull
sets carries one to the other up to null sets (pp. 588–590 of {cite}`vonNeumann1932Operatorenmethode`). Mackey's paper of 1962 on point
realisations starts from the algebra of the measurable sets modulo null sets of a finite measure on a standard Borel space. If a locally
compact group with a countable base acts on this algebra in a measurable way, then the action comes from a Borel action of the group with a
finite quasi-invariant measure (p. 327 and Theorem 1, p. 330 of {cite}`Mackey1962`). An isomorphism between the algebras of two Borel
actions of the group on standard Borel spaces with such measures, if it is compatible with the actions, comes from an isomorphism of the
actions between invariant conull Borel sets (Theorem 2, p. 333 of {cite}`Mackey1962`). So
{prf:ref}`thm-isomorphisms-of-actions-on-invariant-sets` has a counterpart for these uncountable groups. According to Mackey the case of the
countable groups follows easily from results of Halmos and von Neumann (p. 327 of {cite}`Mackey1962`).

Furstenberg's paper of 1967 on disjointness defines factors for single maps that preserve a probability measure. A factor is given there by
a measure-preserving map that commutes with the transformations, and the paper remarks that every factor comes from an invariant
$\sigma$-algebra (p. 3 of {cite}`Furstenberg1967`). Kechris states, for the actions of a countable group that preserve the measure of a
standard atomless probability space, that the atomless factors correspond to the invariant atomless subalgebras of the measure algebra, and
refers to Mackey for it (p. 69 of {cite}`Kechris2010`). For the actions of a countable group on standard probability spaces the book of Kerr
and Li proves that every invariant $\sigma$-algebra comes from a factor, up to null sets, by means of a map to a product of copies of
$\{0,1\}$ (Theorem 1.7, p. 6 of {cite}`KerrLi2016`). {prf:ref}`thm-factors-of-actions-given-by-sigma-algebras` has the same construction for
monoids and for nonsingular actions. Host and Kra state for the factors of an invertible map that preserves the measure of a standard
probability space that they are ordered in the same way as their $\sigma$-algebras, and that the $\sigma$-algebra determines the factor up
to isomorphism as a factor (p. 35 of {cite}`HostKra2018`). {prf:ref}`cor-comparison-of-factors-of-actions` is the corresponding statement
for actions.

The division of a measure into measures on the elements of a partition was used by Rokhlin for Lebesgue spaces. His paper of 1961 on
endomorphisms recalls that every measurable partition of such a space has a system of measures of this kind, which he calls canonical, and
that this system is unique up to null sets (pp. 502–503 of {cite}`Rokhlin1961`). The general theorems on disintegration are treated on
[](#sec-disintegration-of-measures). Furstenberg and Katznelson used the disintegration over a factor in 1978, in their proof of the
multiple recurrence theorem for commuting maps. They consider a countable commutative group that preserves the measure, and they state that
the transformations of the group permute the measures of the disintegration (p. 276 of {cite}`FurstenbergKatznelson1978`). Furstenberg's
book of 1981 proves this for commutative groups and for probability measures on compact metric spaces: the existence and uniqueness of the
measures are his Theorem 5.8, and the equivariance is his Proposition 5.9 (pp. 103 and 108–110 of {cite}`Furstenberg1981`). In that book a
homomorphism of measure-preserving systems is a map between the algebras of measurable sets modulo null sets, and the maps of points are the
standard examples (Definition 5.4, p. 101 of {cite}`Furstenberg1981`). Glasner's book of 2003 observes the equivariance for the actions of
countable groups on standard probability spaces (p. 159 of {cite}`Glasner2003`), and remarks that it follows from the invariance of the
measure and the uniqueness of the disintegration (p. 177 of {cite}`Glasner2003`).

A theorem of Rokhlin, which Furstenberg, Katznelson, and Ornstein report for invertible ergodic maps, says that an ergodic extension can be
identified with a skew product of the factor and one probability space, and then the fibre measures are copies of the measure of this space
(pp. 541–542 of {cite}`FurstenbergKatznelsonOrnstein1982`). They refer for it to the English translation of Rokhlin's survey of 1949 on the
metric theory of dynamical systems {cite:p}`Rokhlin1949Selected`, in which we have not looked it up. Kechris reports the theorem for the
ergodic actions of countable groups (p. 69 of {cite}`Kechris2010`). That the fibre measures either have no atoms or are uniformly
distributed on sets with the same number of elements is stated by Glasner, Host, and Rudolph for the ergodic joinings of two invertible
ergodic maps, considered as extensions of one of the two maps (p. 134 of {cite}`GlasnerHostRudolph1992`). Glasner's book proves it for the
ergodic actions of countable groups on standard probability spaces, as a step in the proof of Rokhlin's theorem for these actions (Theorem
3.18, pp. 69–70 of {cite}`Glasner2003`). {prf:ref}`thm-fibres-of-ergodic-extensions` is the corresponding statement for the actions of all
groups.

{prf:ref}`def-factor-map-of-actions` is the one of Kechris (p. 68 of {cite}`Kechris2010`), without conditions on the semigroup and the
spaces. Kerr and Li require the equations at every point of an invariant conull set (Definitions 1.4 and 1.6, pp. 5–6 of
{cite}`KerrLi2016`), which is the same for countable groups by {prf:ref}`thm-factor-maps-of-actions-on-invariant-sets` and
{prf:ref}`thm-isomorphisms-of-actions-on-invariant-sets`.

% formalisation-note

The formalisation links on this page point to Tau Ceti, to the directory `TauCeti/Dynamics/Ergodic/Action`. Factor maps are in
`Factor.lean`, the identity element that is adjoined to a semigroup is in `WithOne.lean`, the test on generators is in
`Factor/Generators.lean`, the almost invariant sets of a factor are in `Factor/Descent.lean`, and the fibre measures are in
`Factor/Disintegration.lean`. Isomorphisms are in `IsomorphicModNull.lean`, and their comparison with the isomorphisms of single maps is in
`IsomorphicModNull/Generators.lean`. {prf:ref}`lem-conull-sets-mapped-into-themselves-by-a-monoid` is in
`TauCeti/MeasureTheory/Measure/QuasiMeasurePreserving.lean`. All these files are by the Tau Ceti contributors. The fibre measures are
defined there as Mathlib's conditional distribution of the identity map given $\pi$. This notion, and the fibre measures over the identity
map, are in `Mathlib/Probability/Kernel/CondDistrib.lean` (by Rémy Degenne). The theorems on $\sigma$-algebras, on factor maps that are
isomorphisms, and on the fibres of ergodic extensions and the corollary on the comparison of factors have no links here.
