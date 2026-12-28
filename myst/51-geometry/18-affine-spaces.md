(sec-affine-spaces)=
# Affine spaces, affine maps, and affine subspaces

An affine space is a set of points on which the vectors of a vector space act as translations, so that for any two points exactly one vector
takes the first to the second; it is what remains of a vector space when its zero vector is forgotten. For example, the plane
$P=\{x\in\mathbb{R}^3:x_1+x_2+x_3=1\}$ is not a subspace of $\mathbb{R}^3$, since it does not contain $0$. But the difference of two
points of $P$ is in the subspace $V$ of the vectors with $v_1+v_2+v_3=0$, and $p+v$ is in $P$ for every $p\in P$ and $v\in V$. So $P$ is an affine space over $V$. No point of $P$ is
distinguished, and every choice of a point $o$ of $P$ gives a bijection $p\mapsto p-o$ from $P$ to $V$.

This page contains affine spaces over a module ({prf:ref}`def-affine-space`); affine maps with their linear parts
({prf:ref}`def-affine-map` and {prf:ref}`prop-linear-parts-of-affine-maps`); the group of the affine automorphisms, which is
the semidirect product of the translations and the linear automorphisms ({prf:ref}`thm-affine-group`); affine subspaces with their
directions, intersections, and parallelism ({prf:ref}`def-affine-subspace` and
{prf:ref}`prop-affine-subspaces-and-directions`); the affine span of a set ({prf:ref}`prop-affine-span`); images and preimages
under affine maps ({prf:ref}`prop-images-of-affine-subspaces`); the intersection and the span of two affine subspaces, with the
dimension formula ({prf:ref}`thm-two-affine-subspaces`); and the solutions of systems of linear equations
({prf:ref}`ex-linear-systems-and-affine-subspaces`).

**Conventions.** On this page $R$ is a ring with unit element, which need not be commutative, and modules are left modules over $R$
({prf:ref}`def-semimodule`). Dimensions are defined only if $R$ is a field. They are cardinal numbers, and their sums are sums of
cardinals ({prf:ref}`def-cardinal-operations`). For subsets of a module, $+$ is the sum of sets, and $Rv=\{rv:r\in R\}$.

(sec-affine-spaces-and-affine-maps)=
## Affine spaces and affine maps

:::{prf:definition} Affine space
:label: def-affine-space

Let $V$ be a module. An *affine space over $V$* is a nonempty set $P$, whose elements are called *points*, with a map
$P\times V\to P$, $(p,v)\mapsto p+v$, such that

1. $p+0=p$ and $(p+u)+v=p+(u+v)$ for all $p\in P$ and $u,v\in V$;
1. for all $p,q\in P$ there is exactly one $v\in V$ with $p+v=q$. This vector is the *difference* of $q$ and $p$ and is denoted by
   $q-p$.

The module $V$ is the *module of vectors* of $P$. For $v\in V$ the map $\tau_v\colon P\to P$, $\tau_v(p)=p+v$, is the
*translation* by $v$. Every module $V$ is regarded as an affine space over itself, with its addition as the map. If $R$ is a field, the
*dimension* of $P$ is $\dim P=\dim V$.
:::

By (1) the additive group of $V$ acts on $P$, and by (2) and $P\neq\emptyset$ this action is transitive, and only $\tau_0$ has a fixed
point. For points $p,q,s$ and vectors $u,v$ we have the rules

$$
\begin{gathered}
p+(q-p)=q,\qquad(p+v)-p=v,\qquad p-p=0,\qquad p-q=-(q-p),\\
(q-p)+(s-q)=s-p,\qquad(p+u)-(q+v)=(p-q)+u-v .
\end{gathered}
$$

The first three are contained in the definition. The fifth holds because $p+((q-p)+(s-q))=q+(s-q)=s$, and it gives the fourth for $s=p$. The
last one holds because $(q+v)+((p-q)+u-v)=(q+(p-q))+u=p+u$. If a point $o$ is chosen, then $v\mapsto o+v$ is a bijection from $V$ to $P$
with the inverse $p\mapsto p-o$.

The empty set is not an affine space here, although there is also the convention that it is one. The Euclidean affine spaces of
{prf:ref}`def-euclidean-space` are the affine spaces over real inner product spaces, with the distance $\|q-p\|$ in addition.

:::{prf:definition} Affine map
:label: def-affine-map

Let $P$ and $P'$ be affine spaces over the modules $V$ and $V'$. A map $f\colon P\to P'$ is *affine* if there is a linear map
$\vec f\colon V\to V'$ with

$$
f(p+v)=f(p)+\vec f(v)\qquad\text{for all }p\in P\text{ and }v\in V.
$$

As $P\neq\emptyset$ and $\vec f(v)=f(p+v)-f(p)$, the map $\vec f$ is unique. It is the *linear part* of $f$. An *affine
isomorphism* is a bijective affine map, and an *affine automorphism* of $P$ is an affine isomorphism from $P$ to $P$.
:::

The condition says that $f(q)-f(p)=\vec f(q-p)$ for all $p,q\in P$. The translations of $P$ are affine with the linear part
$\mathrm{id}_V$, because the addition of $V$ is commutative, and constant maps are affine with the linear part $0$. A map $f\colon V\to V'$
between modules is affine if and only if it is $v\mapsto g(v)+c$ with a linear map $g$ and $c\in V'$. Then $g=\vec f$ and $c=f(0)$, so the
linear maps are the affine maps with $f(0)=0$. By {prf:ref}`thm-isometric-maps-affine` the maps between Euclidean affine spaces that
preserve distances are affine.

:::{prf:proposition} Linear parts of affine maps
:label: prop-linear-parts-of-affine-maps

Let $P$, $P'$, and $P''$ be affine spaces over the modules $V$, $V'$, and $V''$.

1. Let $p\in P$ and $p'\in P'$, and let $g\colon V\to V'$ be a linear map. There is exactly one affine map $f\colon P\to P'$ with
   $f(p)=p'$ and $\vec f=g$. It is given by $f(q)=p'+g(q-p)$ for $q\in P$.
1. If $f\colon P\to P'$ and $h\colon P'\to P''$ are affine maps, then $h\circ f$ is affine, and its linear part is $\vec h\circ\vec f$.
1. An affine map $f$ is injective, surjective, or bijective if and only if $\vec f$ has the same property. If $f$ is an affine
   isomorphism, then $f^{-1}$ is affine, and its linear part is the inverse of $\vec f$.
1. Two affine maps $f,h\colon P\to P'$ have the same linear part if and only if there is a vector $w\in V'$ with $h(q)=f(q)+w$ for all
   $q\in P$. In particular $f$ is constant if and only if $\vec f=0$.
:::

:::{prf:proof}
(1) If $f$ is such a map, then $f(q)=f(p+(q-p))=p'+g(q-p)$. Conversely, let $f$ be defined by this formula. Then $f(p)=p'+g(0)=p'$. As
$(q+v)-p=(q-p)+v$, we have $f(q+v)=p'+g(q-p)+g(v)=f(q)+g(v)$. So $f$ is affine with the linear part $g$.

(2) We have $h(f(p+v))=h(f(p)+\vec f(v))=h(f(p))+\vec h(\vec f(v))$, and $\vec h\circ\vec f$ is linear.

(3) Let $p\in P$. The maps $\alpha\colon V\to P$, $\alpha(v)=p+v$, and $\beta\colon V'\to P'$, $\beta(v')=f(p)+v'$, are bijective, and
$f\circ\alpha=\beta\circ\vec f$. This gives the first statement. Let $f$ be bijective, let $g$ be the inverse of $\vec f$, which is linear,
and let $p'\in P'$ and $v'\in V'$. Then $f(f^{-1}(p')+g(v'))=p'+v'$, so $f^{-1}(p'+v')=f^{-1}(p')+g(v')$.

(4) As the addition of $V'$ is commutative, the translation $\tau_w$ of $P'$ by $w\in V'$ is affine with the linear part
$\mathrm{id}_{V'}$. If $h(q)=f(q)+w$ for all $q$, then $h=\tau_w\circ f$, and $\vec h=\vec f$ by (2). Conversely, let
$\vec h=\vec f$, let $p\in P$, and let $w=h(p)-f(p)$. Then $\tau_w\circ f$ and $h$ have the same linear part and the same value at $p$,
so they are equal by (1). A constant map has the linear part $0$, and if $\vec f=0$, then $f(q)=f(p)+\vec f(q-p)=f(p)$ for all $q$.
:::

:::{prf:theorem} The affine group as a semidirect product
:label: thm-affine-group

Let $P$ be an affine space over the module $V$. Let $\operatorname{GL}(V)$ be the group of the bijective linear maps from $V$ to $V$, and
let $\operatorname{GA}(P)$ be the set of the affine automorphisms of $P$.

1. With the composition of maps $\operatorname{GA}(P)$ is a group, the *affine group* of $P$, and $f\mapsto\vec f$ is a
   surjective homomorphism from $\operatorname{GA}(P)$ to $\operatorname{GL}(V)$. Its kernel is the set of the translations. The map
   $v\mapsto\tau_v$ is an isomorphism from the additive group of $V$ to this kernel, and
   $f\circ\tau_v\circ f^{-1}=\tau_{\vec f(v)}$ for $f\in\operatorname{GA}(P)$ and $v\in V$.
1. Let $o\in P$. The map $f\mapsto\vec f$ is an isomorphism from the group of all $f\in\operatorname{GA}(P)$ with $f(o)=o$ to
   $\operatorname{GL}(V)$.
1. Let $o\in P$. The set $V\times\operatorname{GL}(V)$ is a group $V\rtimes\operatorname{GL}(V)$ with the multiplication

   $$
   (v,g)(w,h)=(v+g(w),gh),
   $$

   and $f\mapsto(f(o)-o,\vec f)$ is an isomorphism from $\operatorname{GA}(P)$ to this group. Its inverse takes $(v,g)$ to the map
   $q\mapsto o+g(q-o)+v$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-linear-parts-of-affine-maps`(2) and (3) compositions and inverses of affine automorphisms are affine
automorphisms, and $f\mapsto\vec f$ is a homomorphism to $\operatorname{GL}(V)$. By items (1) and (3) of that proposition every
$g\in\operatorname{GL}(V)$ is the linear part of an affine automorphism, which can be chosen with a fixed point $o$. By item (4), for
$\mathrm{id}_P$ and $f$, the affine automorphisms with the linear part $\mathrm{id}_V$ are the translations. We have
$\tau_v\circ\tau_w=\tau_{v+w}$, and $\tau_v(p)=p$ only for $v=0$. Finally $f(f^{-1}(p)+v)=p+\vec f(v)$ for $p\in P$.

(2) By {prf:ref}`prop-linear-parts-of-affine-maps`(1) and (3) there is for every $g\in\operatorname{GL}(V)$ exactly one affine
automorphism $f$ with $f(o)=o$ and $\vec f=g$.

(3) Let $\varphi(f)=(f(o)-o,\vec f)$. By {prf:ref}`prop-linear-parts-of-affine-maps`(1) and (3) there is for every pair $(v,g)$
exactly one $f\in\operatorname{GA}(P)$ with $f(o)=o+v$ and $\vec f=g$, namely $q\mapsto(o+v)+g(q-o)=o+g(q-o)+v$. So $\varphi$ is a
bijection to $V\times\operatorname{GL}(V)$ with the given inverse. For $f,h\in\operatorname{GA}(P)$ we have

$$
f(h(o))=f\bigl(o+(h(o)-o)\bigr)=f(o)+\vec f(h(o)-o),
$$

so $f(h(o))-o=(f(o)-o)+\vec f(h(o)-o)$, that is, $\varphi(f\circ h)=\varphi(f)\varphi(h)$. As $\operatorname{GA}(P)$ is a group and
$\varphi$ is bijective, $V\times\operatorname{GL}(V)$ is a group with this multiplication, and $\varphi$ is an isomorphism.
:::

For $P=\mathbb{R}$ the elements of the affine group are the maps $x\mapsto ax+b$ with $a\neq0$, and the maps with $a>0$ form the group of
{prf:ref}`ex-modular-function-of-affine-group`. In general the isomorphism in (3) depends on the point $o$: for $o+d$ in place of $o$ the
vector $f(o)-o$ becomes $f(o)-o+\vec f(d)-d$. The isomorphism in (1) between $V$ and the group of translations depends on no choice.

(sec-affine-subspaces)=
## Affine subspaces

:::{prf:definition} Affine subspace, direction, and parallel subspaces
:label: def-affine-subspace

Let $P$ be an affine space over the module $V$. An *affine subspace* of $P$ is a subset $S$ of $P$ such that $p+r(q-s)\in S$ for all
$p,q,s\in S$ and $r\in R$. The *direction* $\operatorname{dir}(S)$ of $S$ is the submodule of $V$ that is generated by the differences
$q-p$ with $p,q\in S$. So the empty set is an affine subspace with the direction $0$, and $P$ is one with the direction $V$. Two affine
subspaces $S$ and $T$ are *parallel* if $T=\tau_v(S)$ for some $v\in V$.

If $R$ is a field, the *dimension* of a nonempty affine subspace $S$ is $\dim S=\dim\operatorname{dir}(S)$. An affine subspace of
dimension $1$ is a *line*, and one of dimension $2$ is a *plane*.
:::

The empty set is admitted so that every intersection of affine subspaces is an affine subspace. It has no dimension on this page; both
$-1$ and $-\infty$ are in use for it. In {prf:ref}`def-euclidean-lines` affine subspaces are nonempty, and by item (1) of the next
proposition they are the nonempty affine subspaces defined here. If $R$ is a partially ordered ring, every affine subspace of a module is a
convex set in the sense of {prf:ref}`def-convex-set`, because $ax+by=y+a(x-y)$ for $a+b=1$. The empty set is convex, too.

:::{prf:proposition} Affine subspaces and their directions
:label: prop-affine-subspaces-and-directions

Let $P$ be an affine space over the module $V$. For $p\in P$ and a submodule $W$ of $V$ let $p+W=\{p+w:w\in W\}$.

1. The set $p+W$ is an affine subspace with the direction $W$. If $S$ is an affine subspace and $p\in S$, then

   $$
   \operatorname{dir}(S)=\{q-p:q\in S\}\qquad\text{and}\qquad S=p+\operatorname{dir}(S),
   $$

   and $S$ is an affine space over $\operatorname{dir}(S)$ with the map $(q,w)\mapsto q+w$.
1. Let $S$ and $T$ be affine subspaces with a common point. Then $S\subseteq T$ if and only if
   $\operatorname{dir}(S)\subseteq\operatorname{dir}(T)$. So $S=T$ if and only if $\operatorname{dir}(S)=\operatorname{dir}(T)$.
1. The intersection of a family $(S_i)_{i\in I}$ of affine subspaces, which is $P$ for $I=\emptyset$, is an affine subspace. If it is not
   empty, its direction is $\bigcap_{i\in I}\operatorname{dir}(S_i)$, which is $V$ for $I=\emptyset$.
1. Two affine subspaces $S$ and $T$ are parallel if and only if $\operatorname{dir}(S)=\operatorname{dir}(T)$ and either both are empty
   or both are not empty. So parallelism is an equivalence relation, and parallel affine subspaces are equal or disjoint.
1. Suppose that there is an element $r\in R$ such that $r$ and $1-r$ are units. Then a subset $S$ of $P$ is an affine subspace if and
   only if $p+t(q-p)\in S$ for all $p,q\in S$ and $t\in R$.
:::

:::{prf:proof}
(1) For $w,w',w''\in W$ and $r\in R$ we have $(p+w)+r((p+w')-(p+w''))=p+(w+r(w'-w''))\in p+W$, and the differences of points of $p+W$ are
the elements of $W$. Let $S$ be an affine subspace, let $p\in S$, and let $W=\{q-p:q\in S\}$. If $q,q'\in S$ and $r\in R$, then
$q+r(q'-p)\in S$, so $(q-p)+r(q'-p)\in W$. For $r=1$ this says that $W$ is closed under addition, and for $q=p$ that it is closed under
multiplication by $r$. As $0=p-p\in W$, the set $W$ is a submodule. It contains all differences $q-q'=(q-p)-(q'-p)$ of points of $S$, so
$W=\operatorname{dir}(S)$, and $S=p+W$. If $q\in S$ and $w\in\operatorname{dir}(S)$, then $q+w\in q+\operatorname{dir}(S)=S$, and the
difference of two points of $S$ is in $\operatorname{dir}(S)$. So $S$ is an affine space over $\operatorname{dir}(S)$.

(2) If $p$ is a common point, then $S=p+\operatorname{dir}(S)$ and $T=p+\operatorname{dir}(T)$ by (1), and $v\mapsto p+v$ is injective.

(3) The condition in the definition passes to intersections. Let $p$ be a point of the intersection. By (1) a vector $v$ is in the direction
of the intersection if and only if $p+v\in S_i$ for every $i$, that is, $v\in\operatorname{dir}(S_i)$ for every $i$.

(4) Let $T=\tau_v(S)$. Then $S$ and $T$ are both empty or both not empty, and they have the same direction, because $(q+v)-(p+v)=q-p$.
Conversely, let $S$ and $T$ have the same direction $W$. If both are empty, then $T=\tau_0(S)$. If $p\in S$ and $q\in T$, then
$T=q+W=\tau_{q-p}(p+W)=\tau_{q-p}(S)$. So parallelism is an equivalence relation, and parallel subspaces with a common point are equal by
(2).

(5) An affine subspace satisfies the condition; take $s=p$ in the definition. Conversely, let $S$ satisfy the condition. If $S$ is empty,
it is an affine subspace. Otherwise let $p\in S$ and $W=\{q-p:q\in S\}$. Then $0\in W$, and $tw\in W$ for $w\in W$ and $t\in R$. Let
$u,v\in W$. The points $a=p+(1-r)^{-1}u$ and $b=p+r^{-1}v$ are in $S$, and hence also $a+r(b-a)$. Its difference with $p$ is

$$
(a-p)+r\bigl((b-p)-(a-p)\bigr)=(1-r)(a-p)+r(b-p)=u+v,
$$

so $u+v\in W$. Hence $W$ is a submodule, and $S=p+W$ is an affine subspace by (1).
:::

A field has an element $r$ as in (5) if and only if it has more than two elements. For the field $\mathbb{F}_2$ with two elements the
condition in (5) holds for every subset of an affine space, since $p+t(q-p)$ is $p$ or $q$. But $\{0,e_1,e_2\}$ is not an affine subspace
of $\mathbb{F}_2^2$ with the standard basis $e_1,e_2$, because $e_1+(e_2-0)=e_1+e_2$.

:::{prf:proposition} Affine span
:label: prop-affine-span

Let $P$ be an affine space over the module $V$, and let $X$ be a subset of $P$. The *affine span* $\operatorname{aff}(X)$ of $X$ is the
intersection of all affine subspaces of $P$ that contain $X$. The affine span of a family of points is the affine span of the set of its
members.

1. The set $\operatorname{aff}(X)$ is the least affine subspace of $P$ that contains $X$. Its direction is the submodule of $V$ that is
   generated by the differences $q-p$ with $p,q\in X$. We have $\operatorname{aff}(\emptyset)=\emptyset$. If $p\in X$, then
   $\operatorname{aff}(X)=p+W$, where $W$ is the submodule that is generated by the vectors $q-p$ with $q\in X$.
1. If $X\subseteq Y\subseteq P$, then $\operatorname{aff}(X)\subseteq\operatorname{aff}(Y)$. We have $\operatorname{aff}(X)=X$ if and
   only if $X$ is an affine subspace.
1. If $(X_i)_{i\in I}$ is a family of subsets of $P$, then
   $\operatorname{aff}\bigl(\bigcup_iX_i\bigr)=\operatorname{aff}\bigl(\bigcup_i\operatorname{aff}(X_i)\bigr)$. This is the least affine
   subspace that contains all the affine subspaces $\operatorname{aff}(X_i)$.
1. If two affine maps from $P$ to an affine space $P'$ agree on $X$, then they agree on $\operatorname{aff}(X)$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-affine-subspaces-and-directions`(3) the set $\operatorname{aff}(X)$ is an affine subspace, and by its
definition it is contained in every affine subspace that contains $X$. The empty set is an affine subspace, so
$\operatorname{aff}(\emptyset)=\emptyset$, with the direction $0$. Let $p\in X$, and let $W$ be as in the statement. Then $p+W$ is an
affine subspace with the direction $W$, and it contains $X$. If $T$ is an affine subspace that contains $X$, then
$T=p+\operatorname{dir}(T)$, and $\operatorname{dir}(T)$ contains the vectors $q-p$ with $q\in X$. So $W\subseteq\operatorname{dir}(T)$
and $p+W\subseteq T$. This proves $\operatorname{aff}(X)=p+W$. As $q-q'=(q-p)-(q'-p)$, the differences of all points of $X$ generate the
same submodule $W$.

(2) Both statements follow from the first statement in (1).

(3) An affine subspace contains all the sets $X_i$ if and only if it contains all the sets $\operatorname{aff}(X_i)$. So both sides are the
least affine subspace with this property.

(4) Let $f$ and $h$ agree on $X$. We may assume that there is a point $p\in X$. The set of all $v\in V$ with $\vec f(v)=\vec h(v)$ is a
submodule, and it contains $q-p$ for $q\in X$, because $\vec f(q-p)=f(q)-f(p)$ and $\vec h(q-p)=h(q)-h(p)$. So it contains the submodule $W$
of (1), and $f(p+w)=f(p)+\vec f(w)=h(p)+\vec h(w)=h(p+w)$ for $w\in W$.
:::

So $X\mapsto\operatorname{aff}(X)$ is a closure operator on the subsets of $P$ ({prf:ref}`def-closure-operator`). For finitely many
points of a Euclidean affine space the affine span is the one of {prf:ref}`prop-affine-combinations`, which describes it by affine
combinations.

:::{prf:proposition} Images and preimages of affine subspaces
:label: prop-images-of-affine-subspaces

Let $f\colon P\to P'$ be an affine map between affine spaces over the modules $V$ and $V'$.

1. If $S$ is an affine subspace of $P$, then $f(S)$ is an affine subspace of $P'$ with the direction $\vec f(\operatorname{dir}(S))$.
   If $S$ and $T$ are parallel affine subspaces of $P$, then $f(S)$ and $f(T)$ are parallel.
1. If $X$ is a subset of $P$, then $f(\operatorname{aff}(X))=\operatorname{aff}(f(X))$.
1. If $S'$ is an affine subspace of $P'$, then $f^{-1}(S')$ is an affine subspace of $P$. If $f^{-1}(S')$ is not empty, its direction is
   $\vec f^{-1}(\operatorname{dir}(S'))$. In particular a nonempty fibre $f^{-1}(\{p'\})$ with $p'\in P'$ has the direction $\ker\vec f$.
:::

:::{prf:proof}
(1) This is clear for $S=\emptyset$. If $p\in S$, then $S=p+\operatorname{dir}(S)$, so $f(S)=f(p)+\vec f(\operatorname{dir}(S))$, and
{prf:ref}`prop-affine-subspaces-and-directions`(1) applies. If $T=\tau_v(S)$, then $f(T)=\tau_{\vec f(v)}(f(S))$.

(2) This is clear for $X=\emptyset$. Let $p\in X$, and let $W$ be the submodule that is generated by the vectors $q-p$ with $q\in X$. Then
$\vec f(W)$ is generated by the vectors $\vec f(q-p)=f(q)-f(p)$. By {prf:ref}`prop-affine-span`(1), for $X$ and for $f(X)$, we have
$f(\operatorname{aff}(X))=f(p+W)=f(p)+\vec f(W)=\operatorname{aff}(f(X))$.

(3) The empty set is an affine subspace. Let $f(p)\in S'$. For $v\in V$ the point $f(p+v)=f(p)+\vec f(v)$ is in
$S'=f(p)+\operatorname{dir}(S')$ if and only if $\vec f(v)\in\operatorname{dir}(S')$. So $f^{-1}(S')=p+\vec f^{-1}(\operatorname{dir}(S'))$,
and {prf:ref}`prop-affine-subspaces-and-directions`(1) applies. The direction of $\{p'\}$ is $0$.
:::

(sec-two-affine-subspaces)=
## Two affine subspaces

:::{prf:theorem} Intersection and span of two affine subspaces
:label: thm-two-affine-subspaces

Let $S$ and $T$ be nonempty affine subspaces of an affine space $P$ over the module $V$, with the directions $U=\operatorname{dir}(S)$ and
$W=\operatorname{dir}(T)$, and let $p\in S$ and $q\in T$.

1. We have $S\cap T\neq\emptyset$ if and only if $q-p\in U+W$. In this case $S\cap T$ has the direction $U\cap W$.
1. The direction of $\operatorname{aff}(S\cup T)$ is $U+W+R(q-p)$. It is $U+W$ if $S\cap T\neq\emptyset$.
1. If $U+W=V$, then $S\cap T\neq\emptyset$. If $U\cap W=0$, then $S$ and $T$ have at most one common point. So $S$ and $T$ have exactly
   one common point if $V$ is the direct sum of $U$ and $W$.
1. Let $R$ be a field. Then

   $$
   \begin{aligned}
   \dim\operatorname{aff}(S\cup T)+\dim(S\cap T)&=\dim S+\dim T&&\text{if }S\cap T\neq\emptyset,\\
   \dim\operatorname{aff}(S\cup T)+\dim(U\cap W)&=\dim S+\dim T+1&&\text{if }S\cap T=\emptyset.
   \end{aligned}
   $$
:::

:::{prf:proof}
(1) If $s\in S\cap T$, then $q-p=(s-p)+(q-s)\in U+W$. Conversely, let $q-p=u+w$ with $u\in U$ and $w\in W$. Then $p+u=q+(-w)$ is a point
of $S$ and of $T$. The direction is given by {prf:ref}`prop-affine-subspaces-and-directions`(3).

(2) By {prf:ref}`prop-affine-span`(1) the direction is generated by the vectors $s-p$ with $s\in S$, which form $U$, and the vectors
$t-p=(t-q)+(q-p)$ with $t\in T$. One of the latter is $q-p$, so they generate together the submodule $W+R(q-p)$. If $S\cap T\neq\emptyset$,
then $q-p\in U+W$ by (1).

(3) The first statement follows from (1). If $U\cap W=0$ and $S\cap T\neq\emptyset$, then $S\cap T$ has the direction $0$ by (1), so it
has only one point by {prf:ref}`prop-affine-subspaces-and-directions`(1).

(4) By {prf:ref}`cor-dimension-formulas` we have $\dim(U+W)+\dim(U\cap W)=\dim U+\dim W$. If $S\cap T\neq\emptyset$, this is the
first formula, by (1) and (2). If $S\cap T=\emptyset$, then $q-p\notin U+W$ by (1). So $R(q-p)$ has the dimension $1$ and the intersection
$0$ with $U+W$, because $R$ is a field, and the same corollary gives $\dim(U+W+R(q-p))=\dim(U+W)+1$. With (2) this is the second formula.
:::

If one of the subspaces is empty, then $\operatorname{aff}(S\cup\emptyset)=S$. For example, two lines in a space of dimension $3$ span a
plane if they have exactly one common point or are parallel and distinct. Otherwise they are equal, or they are disjoint with $U\cap W=0$.
In the second case their affine span is the whole space. If two lines in a plane are disjoint, the second formula gives
$\dim(U\cap W)=3-\dim\operatorname{aff}(S\cup T)\geq1$, so they are parallel. Two planes in a space of dimension $4$ can have exactly
one common point.

:::{prf:example} Systems of linear equations
:label: ex-linear-systems-and-affine-subspaces

Let $K$ be a field, and let $m,n\geq1$.

1. Let $A\in M_{m,n}(K)$ and $b\in K^m$. The set $S_b=\{x\in K^n:Ax=b\}$ is an affine subspace of $K^n$. If it is not empty, its
   direction is $\{x\in K^n:Ax=0\}$, and its dimension is $n-\operatorname{rank}A$.
1. For a fixed matrix $A$ the nonempty sets among the $S_b$ with $b\in K^m$ are parallel to each other, and every point of $K^n$ is in
   exactly one of them.
1. Every affine subspace of $K^n$ is the set of the solutions of a system of finitely many linear equations. For a nonempty affine
   subspace of dimension $d<n$ the least number of equations in such a system is $n-d$.
:::

:::{prf:proof}
(1) The map $f\colon K^n\to K^m$, $f(x)=Ax$, is linear, so $f(x+v)=f(x)+f(v)$, and $f$ is affine with $\vec f=f$. The set $S_b$ is the
fibre $f^{-1}(\{b\})$.
{prf:ref}`prop-images-of-affine-subspaces`(3) gives the first two statements, and {prf:ref}`thm-solutions-of-linear-systems`(2)
gives the dimension.

(2) The nonempty sets $S_b$ have the same direction, so they are parallel by {prf:ref}`prop-affine-subspaces-and-directions`(4).
The point $x$ is in $S_b$ only for $b=Ax$.

(3) The empty set is the set of the solutions of $0x_1+\dots+0x_n=1$, and $K^n$ is that of $0x_1+\dots+0x_n=0$. Let $S$ be a nonempty
affine subspace of dimension $d<n$, let $x_0\in S$, and let $W=\operatorname{dir}(S)$. By {prf:ref}`cor-dimension-formulas` the
quotient $K^n/W$ has the dimension $n-d$. So there is a surjective linear map $g\colon K^n\to K^{n-d}$ with the kernel $W$, the
composition of the quotient map and an isomorphism. Let $A$ be its matrix, and let $b=Ax_0$. By (1) the set of the solutions of $Ax=b$ is
an affine subspace with the direction $W$. It contains $x_0$, so it is $S$ by {prf:ref}`prop-affine-subspaces-and-directions`(2).
These are $n-d$ equations. If $S$ is the set of the solutions of a system of $m$ equations with the matrix $A$, then
$d=n-\operatorname{rank}A\geq n-m$ by (1), so $m\geq n-d$.
:::

By {prf:ref}`thm-solutions-of-linear-systems`(1) the set $S_b$ is not empty if and only if
$\operatorname{rank}(A\mid b)=\operatorname{rank}A$. For example, the plane $P$ at the beginning of this page is the set of the solutions
of one equation in three unknowns.

% history

The word affine is older than the notion of an affine space. In 1827 Möbius studied correspondences between the points of two planes for
which corresponding points have the same coefficients in their barycentric expressions, and hence corresponding areas have the same ratios
(Section 145, pp. 192–193 of {cite}`Moebius1827`). He called this relation affinity, and he quoted the passage of Euler on curves from which
he took the name (Section 147, pp. 194–195 of {cite}`Moebius1827`). Grassmann calculated in 1862 with points and with line segments of given
length and direction: the sum of a point and such a segment is a point, and the difference of two points is such a segment
(No. 222, with the corollary, and No. 226 of {cite}`Grassmann1862`).

In the second volume of the book of Veblen and Young, from 1918, the affine geometry of a plane is the geometry that belongs to a group: the
group of all projective collineations of a projective plane that map a given line, the line at infinity, to itself
(Section 35, pp. 71–72 of {cite}`VeblenYoung1918`). There the translations form a normal subgroup of the affine group
(Section 39, Theorem 11, p. 79 of {cite}`VeblenYoung1918`), which follows for planes from the last formula in {prf:ref}`thm-affine-group`(1).

Also in 1918 Weyl gave axioms for points and vectors, for real scalars and any finite dimension. His axioms for vectors are those of a
real vector space, and those for points say that two points determine a vector, that for a point $A$ and a vector there is exactly one
point $B$ such that the vector is the one from $A$ to $B$, and that the vectors from $A$ to $B$ and from $B$ to $C$ have as their sum the
vector from $A$ to $C$ (Chapter I, Section 2, pp. 15–16 of {cite}`Weyl1918`). For a nonempty set of points these axioms amount to
{prf:ref}`def-affine-space`. He defined the linear sets of points of any dimension, and called two of them parallel if they arise from
the same vectors at two points (Chapter I, Section 2, pp. 17–18 of {cite}`Weyl1918`). His affine maps preserve the relations between points and
vectors, and they are injective (Chapter I, Section 2, p. 19 of {cite}`Weyl1918`). For the systematic treatment of affine geometry in any
dimension he named Grassmann's book of 1844 as the pioneering work (p. 228, note 4 to Chapter I of {cite}`Weyl1918`).

Artin called the cosets of the subspaces of a vector space linear varieties and gave each of them a direction and a dimension. For two of
them, over a field that need not be commutative, he proved the criterion for a common point, the description of the least linear variety
that contains both, and the dimension formulas, and he described the linear varieties by systems of linear equations
(Chapter I, Section 5, pp. 26–27 of {cite}`Artin1957`). The definitions and most results on this page are in the book of Gallier on curves and
surfaces, mostly for real vector spaces (Chapter 2 and Section B.3 of {cite}`Gallier1999`), and again in the book manuscript of Gallier and
Quaintance (Chapter 24 of {cite}`GallierQuaintance2026`). In both, affine maps and affine subspaces are defined by affine combinations, two
affine subspaces are parallel if their directions are equal, and the empty set is an affine space and an affine subspace. Loomis and
Sternberg define affine subspaces as the translates $a+N$ of the subspaces of a vector space, so that they are not empty, and prove or
leave as exercises the statements on intersections, images, preimages, and spans
(Chapter 1, Section 4, pp. 52–56 of {cite}`LoomisSternberg1990`). Boyd and Vandenberghe define affine sets in $\mathbb{R}^n$ by the lines
through two of their points, as in {prf:ref}`prop-affine-subspaces-and-directions`(5), and remark that all of them are given by
systems of linear equations (Section 2.1.2, pp. 21–22 of {cite}`BoydVandenberghe2004`). The criterion with lines is an exercise in the book of
Axler for real and complex vector spaces (Exercise 9 of Section 3E, p. 103 of {cite}`Axler2024`), and a problem in the book of Gallier for
every field with at least three elements (Problem 15, pp. 54–55 of {cite}`Gallier1999`). This book is cited here by the pages of the
electronic version of the author. The text of Gallier and Quaintance is a manuscript that has not been refereed.

% formalisation-note

The links go to the files on affine spaces in Mathlib: `Mathlib/Algebra/Torsor/Defs.lean` (Joseph Myers and Yury Kudryashov),
`Mathlib/LinearAlgebra/AffineSpace/AffineMap.lean`, `Mathlib/LinearAlgebra/AffineSpace/AffineSubspace/Defs.lean`, and
`Mathlib/LinearAlgebra/AffineSpace/AffineSubspace/Basic.lean` (Joseph Myers),
`Mathlib/LinearAlgebra/AffineSpace/AffineEquiv.lean` (Yury Kudryashov), and
`Mathlib/LinearAlgebra/AffineSpace/Dimension.lean` (Xavier Allamigeon, Arne Kuhrs, Louis Theran, Vlad Tsyrklevich, and Juni Vogt).
An affine space over a module is there a torsor under its additive group, with a map written with the vector on the left and with the
difference of points as a second operation. It is not empty, and the empty set is an affine subspace, as on this page. The dimension of the
empty affine subspace is $\bot$ there, below all cardinals, and it is not defined here. The structure of the affine group as a semidirect
product is proved in Tau Ceti (`TauCeti/LinearAlgebra/AffineSpace/AffineEquiv.lean` and
`TauCeti/LinearAlgebra/AffineSpace/AffineGroup/SemidirectProduct.lean`, The Tau Ceti contributors), in the same generality. The
second statement of {prf:ref}`thm-two-affine-subspaces`(3) is in `TauCeti/LinearAlgebra/AffineSpace/Transverse.lean` (Codex,
adapted from the library Mei). The dimension formulas of {prf:ref}`thm-two-affine-subspaces`(4) and the criterion of
{prf:ref}`prop-affine-subspaces-and-directions`(5) were found in neither library. Of
{prf:ref}`ex-linear-systems-and-affine-subspaces` only item (3) for linear subspaces was found, in
`TauCeti/LinearAlgebra/Dual/Codimension.lean` (The Tau Ceti contributors).
