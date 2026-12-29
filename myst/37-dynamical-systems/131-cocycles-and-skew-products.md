(sec-cocycles-and-skew-products)=
# Cocycles and skew products

A skew product over a measure-preserving action is an action on a product space that moves the first coordinate as the given action does and
moves the second coordinate in a way that depends on the first. The dependence is recorded by a cocycle, a function of a group element and a
point that satisfies an identity of the form of the chain rule. For example, let the map $S$ interchange the two points $0$ and $1$, and let
an automorphism $T$ of a probability space $Y$ be applied to the second coordinate whenever the first coordinate is $0$. This gives the map
$F(0,y)=(1,Ty)$, $F(1,y)=(0,y)$ of $\{0,1\}\times Y$. It preserves the product measure, its square acts as $T$ on each of the two copies of
$Y$, and it is ergodic if and only if $T$ is.

This page contains, as its main results, the theorem that a skew product is ergodic if and only if the action on the second coordinate is,
as soon as the counting extension of the cocycle is ergodic ({prf:ref}`thm-ergodicity-from-the-counting-extension`), with the description of
the invariant sets of the counting extension of a skew product ({prf:ref}`cor-counting-extension-of-a-skew-product`); the statement that
cohomologous cocycles give isomorphic skew products ({prf:ref}`prop-cohomologous-functions-give-isomorphic-skew-products`); the
approximation of the cocycles of a free action with a hyperfinite orbit relation by coboundaries
({prf:ref}`prop-approximation-by-coboundaries`) in the Polish space of all cocycles ({prf:ref}`prop-space-of-cocycles`); the decomposition
of the Koopman representation of a skew product into that of the base and a twisted representation
({prf:ref}`prop-twisted-representation-of-a-skew-product`), whose matrix coefficients are given by the distribution of the values of the
cocycle ({prf:ref}`prop-matrix-coefficients-and-labels`); and the identity that characterises the isomorphisms of skew products that respect
the bases ({prf:ref}`prop-field-identity-for-conjugate-skew-products`).

It also contains the definition of cocycles of an action ({prf:ref}`def-cocycle-of-an-action`) and the rules for them
({prf:ref}`prop-strict-cocycles`); the cocycle of a function over a bijection ({prf:ref}`def-cocycle-of-a-function`), which gives all
cocycles of an action of the integers ({prf:ref}`prop-cocycles-of-one-automorphism`); the definition of skew products
({prf:ref}`def-skew-product-by-a-cocycle`), the invariance of the product measure ({prf:ref}`prop-skew-product-preserves-the-measure`),
factor maps between skew products ({prf:ref}`prop-factor-maps-of-skew-products`), and the continuous dependence on the action on the second
coordinate ({prf:ref}`prop-continuity-of-skew-products-in-the-fibre-map`); the counting extension ({prf:ref}`def-counting-extension`) and
examples ({prf:ref}`ex-skew-products-over-two-points` and {prf:ref}`ex-skew-products-on-the-torus`); countable Borel equivalence relations
that preserve a measure ({prf:ref}`def-pmp-equivalence-relation`) and criteria for them
({prf:ref}`prop-criteria-for-pmp-equivalence-relations`); transversals of finite relations
({prf:ref}`prop-finite-subrelations-and-transversals`); complete sections of small measure ({prf:ref}`prop-small-complete-sections`); and
the cocycles of an equivalence relation ({prf:ref}`def-cocycle-of-an-equivalence-relation`), which are the cocycles of a free action whose
orbit relation it is ({prf:ref}`prop-relation-cocycle-of-a-free-action`).

**Conventions.** We write $\mathbb{N}=\{0,1,2,\dots\}$. The letters $G$ and $\Gamma$ stand for countable groups with the identity element
$e$; a countable set may be finite. Countable sets and groups carry the $\sigma$-algebra of all their subsets, and products of measurable
spaces the product $\sigma$-algebra. Actions are actions from the left. An *automorphism* of a measure space is a bijection of the space
onto itself that is measurable, has a measurable inverse, and preserves the measure; its inverse then preserves the measure as well. So a
group that acts on a measure space by measurable maps that preserve the measure ({prf:ref}`def-ergodic-action`) acts by automorphisms. An
automorphism $S$ defines the action $(n,x)\mapsto S^nx$ of the group $\mathbb{Z}$, and $S$ is ergodic if and only if this action is, as
[](#sec-ergodic-group-actions) explains. Conversely every action of $\mathbb{Z}$ by automorphisms is of this form. Factor maps between two
automorphisms, and isomorphisms modulo null sets, are those between the actions of $\mathbb{Z}$ that they define; it suffices that the
condition holds for the element $1$ ({prf:ref}`cor-factor-maps-of-maps-and-actions` and {prf:ref}`cor-isomorphic-maps-and-actions`). We
write $Sx$ for $S(x)$. Hilbert spaces are complex, with inner products that are linear in the first variable.

On [](#sec-multiplicative-cocycles) cocycles are studied over single maps, which need not be invertible, and their values lie in a monoid.
Here the values lie in groups, and the time is an element of $G$.

(sec-cocycles-of-actions)=
## Cocycles of actions and of functions

:::{prf:definition} Cocycles of an action
:label: def-cocycle-of-an-action

Let $G$ act on a probability space $(X,\mu)$ by automorphisms, and let $\Gamma$ be a countable group.

1. A *cocycle* of the action with values in $\Gamma$ is a measurable map $c\colon G\times X\to\Gamma$ such that, for all $g,h\in G$,

   $$
     c(gh,x)=c(g,hx)\,c(h,x)
   $$ (eq-cocycle-identity-of-an-action)

   for almost every $x\in X$. It is *strict* if {eq}`eq-cocycle-identity-of-an-action` holds for all $g,h\in G$ and all $x\in X$. Two
   cocycles $c$ and $c'$ are identified if, for every $g\in G$, $c(g,x)=c'(g,x)$ for almost every $x$.
1. For a cocycle $c$ and a measurable map $b\colon X\to\Gamma$ let

   $$
     (b\cdot c)(g,x)=b(gx)\,c(g,x)\,b(x)^{-1}\qquad(g\in G,\ x\in X).
   $$

   A cocycle $c'$ is *cohomologous* to $c$ if there is a measurable map $b$ such that, for every $g\in G$, $c'(g,x)=(b\cdot c)(g,x)$ for
   almost every $x$. A cocycle is a *coboundary* if it is cohomologous to the constant cocycle with the value $e$, that is, if
   $c(g,x)=b(gx)b(x)^{-1}$ for every $g$ and almost every $x$. Then $b$ is a *transfer function* of $c$.
:::

A map $c\colon G\times X\to\Gamma$ is measurable if and only if the map $c(g,\cdot)$ is measurable for every $g\in G$, because $G$ is
countable. A map $c$ with $c(g,x)=\varphi(g)$ for a map $\varphi\colon G\to\Gamma$ is a cocycle if and only if $\varphi$ is a homomorphism.

:::{prf:proposition} Rules for cocycles
:label: prop-strict-cocycles

Let $G$ act on a probability space $(X,\mu)$ by automorphisms, and let $c$ be a cocycle of the action with values in $\Gamma$.

1. For every $g\in G$ we have $c(e,x)=e$ and $c(g^{-1},x)=c(g,g^{-1}x)^{-1}$ for almost every $x\in X$, and for every $x\in X$ if $c$ is
   strict.
1. The set $X_0$ of the points $x\in X$ with $c(gh,kx)=c(g,hkx)\,c(h,kx)$ for all $g,h,k\in G$ is measurable, invariant, and conull. The map
   $c'$ with $c'(g,x)=c(g,x)$ for $x\in X_0$ and $c'(g,x)=e$ for $x\notin X_0$ is a strict cocycle. So every cocycle is identified with a
   strict one.
1. For every measurable map $b\colon X\to\Gamma$ the map $b\cdot c$ is a cocycle, and it is strict if $c$ is. If $b'\colon X\to\Gamma$ is
   another measurable map, then $(bb')\cdot c=b\cdot(b'\cdot c)$, where $bb'$ is the pointwise product. So to be cohomologous is an
   equivalence relation on the set of the cocycles with values in $\Gamma$.
:::

:::{prf:proof}
(1) The identity {eq}`eq-cocycle-identity-of-an-action` for $g=h=e$ gives $c(e,x)=c(e,x)c(e,x)$, so $c(e,x)=e$. For the elements $g$ and
$g^{-1}$ it gives $c(g,g^{-1}x)\,c(g^{-1},x)=c(e,x)=e$. For given $g$ these identities hold for almost every $x$, and for every $x$ if $c$
is strict.

(2) For $g,h\in G$ let $N_{g,h}$ be the set of the points $x$ at which {eq}`eq-cocycle-identity-of-an-action` fails. It is measurable, since
both sides are measurable functions of $x$ with values in a countable set, and it is a null set. The set $X_0$ consists of the points $x$
with $kx\notin N_{g,h}$ for all $g,h,k\in G$. So $X\setminus X_0$ is the union of the countably many sets $k^{-1}N_{g,h}$, which are null
sets, because the action preserves $\mu$. If $x\in X_0$ and $l\in G$, then $lx\in X_0$, because $kl$ runs over $G$ with $k$. So $X_0$ is
invariant. The map $c'$ is measurable. For $x\in X_0$ also $hx\in X_0$, and the identity for $c'$ at $x$ is that for $c$, which holds, as
one sees with $k=e$. For $x\notin X_0$ also $hx\notin X_0$, and all three values are $e$. Finally $c'(g,x)=c(g,x)$ for every $g$ and every
$x$ in the conull set $X_0$.

(3) The map $b\cdot c$ is measurable. If {eq}`eq-cocycle-identity-of-an-action` holds for $g$ and $h$ at $x$, then

$$
\begin{aligned}
(b\cdot c)(g,hx)\,(b\cdot c)(h,x)&=b(ghx)\,c(g,hx)\,b(hx)^{-1}\,b(hx)\,c(h,x)\,b(x)^{-1}\\
&=b(ghx)\,c(gh,x)\,b(x)^{-1}=(b\cdot c)(gh,x).
\end{aligned}
$$

This proves the first statement. The second is immediate from the definition. With the constant map $e$ and with $b^{-1}$, the pointwise
inverse, it shows that the relation is reflexive and symmetric, and it is transitive by the second statement.
:::

:::{prf:definition} The cocycle of a function
:label: def-cocycle-of-a-function

Let $S\colon X\to X$ be a bijection of a set, let $\Gamma$ be a group, which need not be countable, and let $f\colon X\to\Gamma$ be a
function. For $n\in\mathbb{N}$ and $x\in X$ let

$$
f^{(n)}(x)=f(S^{n-1}x)\cdots f(Sx)\,f(x),\qquad f^{(-n)}(x)=f^{(n)}(S^{-n}x)^{-1},
$$

with $f^{(0)}(x)=e$. The family of the functions $f^{(n)}\colon X\to\Gamma$ with $n\in\mathbb{Z}$ is the *cocycle* of $f$ over $S$. For
$n\in\mathbb{N}$ it agrees with the cocycle over $S$ with the generator $f$ of {prf:ref}`def-multiplicative-cocycle`. If $\Gamma$ is abelian
and written additively, for example if $\Gamma$ is $\mathbb{Z}$ or $\mathbb{R}$, then

$$
f^{(n)}(x)=\sum_{k=0}^{n-1}f(S^kx),\qquad f^{(-n)}(x)=-\sum_{k=1}^{n}f(S^{-k}x)\qquad(n\in\mathbb{N}),
$$

so that $f^{(n)}$ is the $n$th Birkhoff sum of $f$ under $S$ ({prf:ref}`def-birkhoff-sum`).
:::

:::{prf:proposition} Cocycles of one automorphism
:label: prop-cocycles-of-one-automorphism

Let $S\colon X\to X$ be a bijection of a set, let $\Gamma$ be a group, and let $f\colon X\to\Gamma$ be a function.

1. $f^{(m+n)}(x)=f^{(m)}(S^nx)\,f^{(n)}(x)$ for all $m,n\in\mathbb{Z}$ and $x\in X$.
1. Let $S$ be an automorphism of a probability space $(X,\mu)$, and let $\Gamma$ be countable. If $f$ is measurable, then $(n,x)\mapsto
   f^{(n)}(x)$ is a strict cocycle of the action of $\mathbb{Z}$ that $S$ defines. Every strict cocycle $c$ of this action arises in this
   way from exactly one function, which is $f=c(1,\cdot)$.
1. Let $b\colon X\to\Gamma$ be a function, and let $f'(x)=b(Sx)f(x)b(x)^{-1}$. Then

   $$
     f'^{(n)}(x)=b(S^nx)\,f^{(n)}(x)\,b(x)^{-1}\qquad(n\in\mathbb{Z},\ x\in X).
   $$

   In the situation of (2) let $f$, $f'$, and $b$ be measurable, and suppose only that $f'(x)=b(Sx)f(x)b(x)^{-1}$ for almost every $x$. Then
   the last equation holds for every $n$ and almost every $x$. So, for abelian $\Gamma$, functions that are cohomologous for $S$ in the
   sense of {prf:ref}`def-coboundary-of-a-map` with a measurable transfer function have cohomologous cocycles.
:::

:::{prf:proof}
(1) The map $F(x,h)=(Sx,f(x)h)$ of $X\times\Gamma$ into itself is a bijection, with the inverse $(x,h)\mapsto(S^{-1}x,f(S^{-1}x)^{-1}h)$. We
claim that

$$
F^n(x,h)=(S^nx,f^{(n)}(x)h)\qquad(n\in\mathbb{Z},\ x\in X,\ h\in\Gamma).
$$ (eq-iterates-on-the-group)

For $n\in\mathbb{N}$ this follows by induction from $f^{(n+1)}(x)=f(S^nx)f^{(n)}(x)$. So $F^n(S^{-n}x,h)=(x,f^{(n)}(S^{-n}x)h)$ for
$n\in\mathbb{N}$, and therefore $F^{-n}(x,h)=(S^{-n}x,f^{(n)}(S^{-n}x)^{-1}h)$, which is the claim for $-n$. The equation $F^{m+n}=F^mF^n$
at the point $(x,e)$ now gives (1).

(2) If $f$ is measurable, then so are the functions $f^{(n)}$, and (1) says that they form a strict cocycle. Its value for $n=1$ is $f$.
Conversely let $c$ be a strict cocycle and $f=c(1,\cdot)$. Then $c(0,x)=e$ by {prf:ref}`prop-strict-cocycles`(1), and
$c(n+1,x)=c(1,S^nx)c(n,x)=f(S^nx)c(n,x)$. So $c(n,x)=f^{(n)}(x)$ for $n\in\mathbb{N}$, by induction. By {prf:ref}`prop-strict-cocycles`(1)
also $c(-n,x)=c(n,S^{-n}x)^{-1}=f^{(-n)}(x)$.

(3) Let $F$ be as in the proof of (1), let $F'$ be the corresponding map for $f'$, and let $\Theta(x,h)=(x,b(x)h)$. Then $\Theta
F(x,h)=(Sx,b(Sx)f(x)h)=(Sx,f'(x)b(x)h)=F'\Theta(x,h)$. So $\Theta F=F'\Theta$, and hence $\Theta F^n=F'^n\Theta$ for every $n\in\mathbb{Z}$,
because $F$ and $F'$ are bijections. At the point $(x,e)$ this is the equation in (3), by {eq}`eq-iterates-on-the-group`. If the equation
for $f'$ holds only almost everywhere, let $X_1$ be the set of the points $x$ such that it holds at $S^kx$ for every $k\in\mathbb{Z}$. This
set is measurable, invariant under $S$, and conull. The first part of (3), applied to the restrictions of $S$, $f$, $f'$, and $b$ to $X_1$,
gives the equation for all $n$ at every point of $X_1$. For abelian $\Gamma$ the condition $f'=f+b\circ S-b$ is that of
{prf:ref}`def-coboundary-of-a-map`.
:::

(sec-skew-products-of-actions)=
## Skew products

:::{prf:definition} Skew products
:label: def-skew-product-by-a-cocycle

Let $G$ act on a probability space $(X,\mu)$ by automorphisms, and let $(Y,\nu)$ be a measure space with a $\sigma$-finite measure.

1. A *cocycle of automorphisms* of $(Y,\nu)$ over the action is a family $\alpha$ of automorphisms $\alpha(g,x)$ of $(Y,\nu)$, with $g\in G$
   and $x\in X$, such that the map $X\times Y\to Y$, $(x,y)\mapsto\alpha(g,x)y$, is measurable for every $g\in G$ and

   $$
     \alpha(gh,x)=\alpha(g,hx)\,\alpha(h,x)\qquad(g,h\in G,\ x\in X).
   $$

   The *skew product* of the action by $\alpha$ is the space $X\times Y$ with the measure $\mu\otimes\nu$ and with the action

   $$
     g(x,y)=(gx,\alpha(g,x)y)
   $$

   of $G$. The action on $X$ is its *base*, and $Y$ is its *fibre*.
1. Let a countable group $\Gamma$ act on $(Y,\nu)$ by automorphisms, and let $c$ be a strict cocycle of the action on $X$ with values in
   $\Gamma$. The *skew product by the cocycle* $c$ of the actions on $X$ and on $Y$ is the skew product by $\alpha(g,x)y=c(g,x)y$, that is,
   the action

   $$
     g(x,y)=(gx,c(g,x)y).
   $$
1. Let $S$ be an automorphism of $(X,\mu)$. For a measurable function $f\colon X\to\Gamma$, with $\Gamma$ as in (2), the *skew product* over
   $S$ by $f$ is the map $(x,y)\mapsto(Sx,f(x)y)$. In particular, for a measurable function $f\colon X\to\mathbb{Z}$ and an automorphism $T$
   of $(Y,\nu)$ we write $S\ltimes_fT$ for the map

   $$
     (x,y)\mapsto(Sx,T^{f(x)}y)
   $$

   of $X\times Y$ into itself.
1. Let $\psi$ be a measurable flow on $Y$ that preserves $\nu$, and let $f\colon X\to\mathbb{R}$ be measurable. The *skew product with the
   flow* $\psi$ *in the fibre* is the map $(x,y)\mapsto(Sx,\psi_{f(x)}(y))$ of $X\times Y$ into itself.
:::

That these formulas define actions by automorphisms of the product is part of the next proposition. On [](#sec-product-measures) the name
skew product stands for something more general: for the maps $(x,y)\mapsto(\varphi(x),\psi(x,y))$ between products such that almost all maps
$\psi(x,\cdot)$ take a given measure to the same measure ({prf:ref}`prop-skew-products`). There is no group and no cocycle there.

:::{prf:proposition} Invariance of the product measure
:label: prop-skew-product-preserves-the-measure

Let $G$ act on a probability space $(X,\mu)$ by automorphisms, and let $(Y,\nu)$ be a measure space with a $\sigma$-finite measure.

1. Let $\alpha$ be a cocycle of automorphisms of $(Y,\nu)$ over the action. Then $g(x,y)=(gx,\alpha(g,x)y)$ is an action of $G$ on $X\times
   Y$ by automorphisms of $\mu\otimes\nu$. If $\nu(Y)=1$, then the projection $(x,y)\mapsto x$ is a factor map from it to the action on $X$.
1. If, for every $g\in G$ with $g\neq e$, $gx\neq x$ for almost every $x\in X$, then in (1), for every $g\neq e$, $g(x,y)\neq(x,y)$ for
   almost every $(x,y)$.
1. Let $\Gamma$ act on $(Y,\nu)$ by automorphisms, and let $c$ and $c'$ be strict cocycles with values in $\Gamma$. Then $(g,x)\mapsto
   c(g,x)$ defines a cocycle of automorphisms of $(Y,\nu)$. If $c(g,x)=c'(g,x)$ for every $g\in G$ and almost every $x$, then every $g\in G$
   acts in the same way at almost every point in the skew products by $c$ and by $c'$.
1. Let $S$ be an automorphism of $(X,\mu)$. Let $F$ be one of the maps $F(x,y)=(Sx,f(x)y)$ and $F(x,y)=(Sx,\psi_{f(x)}(y))$ of
   {prf:ref}`def-skew-product-by-a-cocycle`(3) and (4). Then $F$ is an automorphism of $(X\times Y,\mu\otimes\nu)$, and for every
   $n\in\mathbb{Z}$

   $$
     F^n(x,y)=(S^nx,f^{(n)}(x)y)\qquad\text{or}\qquad F^n(x,y)=(S^nx,\psi_{f^{(n)}(x)}(y)),
   $$

   respectively. In particular $(S\ltimes_fT)^n(x,y)=(S^nx,T^{f^{(n)}(x)}y)$.
:::

:::{prf:proof}
(1) From $\alpha(e,x)=\alpha(e,x)\alpha(e,x)$ we see that the bijection $\alpha(e,x)$ is the identity map. For $g,h\in G$ we have

$$
\begin{aligned}
g(h(x,y))&=(ghx,\alpha(g,hx)\alpha(h,x)y)\\
&=(ghx,\alpha(gh,x)y)=(gh)(x,y).
\end{aligned}
$$

So this is an action. Each $g$ acts by a measurable map, which preserves $\mu\otimes\nu$ by {prf:ref}`prop-skew-products`, applied to
$\varphi(x)=gx$ and $\psi(x,y)=\alpha(g,x)y$. It is an automorphism, because $g^{-1}$ acts by the inverse map. If $\nu(Y)=1$, then
$(\mu\otimes\nu)(A\times Y)=\mu(A)$ for every measurable set $A\subseteq X$, so the projection preserves the measures, and it commutes with
the actions.

(2) If $g(x,y)=(x,y)$, then $gx=x$. The set of these points is contained in $N\times Y$ for a null set $N$ of $\mu$.

(3) The map $(x,y)\mapsto c(g,x)y$ is measurable, because on each of the countably many sets $\{x:c(g,x)=h\}\times Y$ with $h\in\Gamma$ it
is the map $(x,y)\mapsto hy$ ({prf:ref}`prop-measurable-in-pieces`). The identity for a cocycle of automorphisms is that for $c$. If
$c(g,\cdot)$ and $c'(g,\cdot)$ agree outside a null set $N$, then the two maps agree outside $N\times Y$.

(4) In the first case $f^{(n)}(x)$ is a strict cocycle of the action of $\mathbb{Z}$ by the powers of $S$
({prf:ref}`prop-cocycles-of-one-automorphism`(2)). By (3) and (1) it defines an action of $\mathbb{Z}$ on $X\times Y$ by automorphisms, in
which $1$ acts by $F$. So $n$ acts by $F^n$, which is the claim. In the second case let $\alpha(n,x)=\psi_{f^{(n)}(x)}$. The map
$(x,y)\mapsto\psi_{f^{(n)}(x)}(y)$ is measurable, because the flow is measurable as a map on $\mathbb{R}\times Y$ and the function $f^{(n)}$
is measurable. By {prf:ref}`prop-cocycles-of-one-automorphism`(1) and the law of the flow,
$\alpha(m,S^nx)\alpha(n,x)=\psi_{f^{(m)}(S^nx)+f^{(n)}(x)}=\alpha(m+n,x)$. So $\alpha$ is a cocycle of automorphisms, and the claim follows
from (1) in the same way.
:::

:::{prf:proposition} Skew products by cohomologous cocycles
:label: prop-cohomologous-functions-give-isomorphic-skew-products

Let $G$ act on a probability space $(X,\mu)$ by automorphisms, let $(Y,\nu)$ be a measure space with a $\sigma$-finite measure, let $\Gamma$
act on $(Y,\nu)$ by automorphisms, let $S$ be an automorphism of $(X,\mu)$, and let $T$ be an automorphism of $(Y,\nu)$.

1. Let $c$ and $c'$ be strict cocycles with values in $\Gamma$, and let $b\colon X\to\Gamma$ be a measurable map such that, for every $g\in
   G$, $c'(g,x)=b(gx)c(g,x)b(x)^{-1}$ for almost every $x$. Then $\Theta(x,y)=(x,b(x)y)$ is an automorphism of $(X\times Y,\mu\otimes\nu)$,
   and it is an isomorphism modulo null sets from the skew product by $c$ to the skew product by $c'$.
1. Let $f$, $f'$, and $b$ be measurable functions $X\to\mathbb{Z}$ with $f'(x)=f(x)+b(Sx)-b(x)$ for almost every $x$. Then
   $\Theta(x,y)=(x,T^{b(x)}y)$ is an isomorphism modulo null sets from $S\ltimes_fT$ to $S\ltimes_{f'}T$. In particular, if
   $f(x)=b(Sx)-b(x)$ for almost every $x$, then $S\ltimes_fT$ is isomorphic modulo null sets to the map $(x,y)\mapsto(Sx,y)$.
1. Let $f$, $f'$, and $b$ be measurable functions $X\to\mathbb{Z}$ with $f(x)+f'(x)=b(x)-b(Sx)$ for almost every $x$. Then
   $\Theta(x,y)=(x,T^{b(x)}y)$ is an isomorphism modulo null sets from $S\ltimes_fT$ to $S\ltimes_{f'}T^{-1}$.
1. Suppose that there is a measurable set $B\subseteq Y$ with $\nu(B)>0$ and $\nu(Y\setminus B)>0$. If the strict cocycle $c$ is a
   coboundary, then the skew product by $c$ is not ergodic.
:::

:::{prf:proof}
(1) The map $\Theta$ is measurable, since it is given by $(x,y)\mapsto(x,hy)$ on $\{x:b(x)=h\}\times Y$, and so is its inverse
$(x,y)\mapsto(x,b(x)^{-1}y)$. It preserves $\mu\otimes\nu$ by {prf:ref}`prop-skew-products`. We write $g\cdot'(x,y)$ for the skew product by
$c'$. Then

$$
\Theta(g(x,y))=(gx,b(gx)c(g,x)y),\qquad g\cdot'\Theta(x,y)=(gx,c'(g,x)b(x)y),
$$

and the two sides agree for every $x$ outside a null set and every $y$. So $\Theta$ is a factor map. The automorphism $\Theta$ takes null
sets to null sets. So the equation at the point $\Theta^{-1}(p)$ holds for almost every $p$, and it says that
$g\cdot'p=\Theta(g\Theta^{-1}(p))$. Hence $\Theta^{-1}(g\cdot'p)=g\Theta^{-1}(p)$ for almost every $p$, and $\Theta^{-1}$ is a factor map as
well.

(2) By {prf:ref}`prop-cocycles-of-one-automorphism`(3) we have $f'^{(n)}(x)=f^{(n)}(x)+b(S^nx)-b(x)$ for every $n\in\mathbb{Z}$ and almost
every $x$. So (1) applies to $G=\Gamma=\mathbb{Z}$, to the action of $\mathbb{Z}$ on $Y$ by the powers of $T$, and to the cocycles of $f$
and $f'$. If $f(x)=b(Sx)-b(x)$ for almost every $x$, then the assumption holds for $f'=0$ and with $-b$ in the place of $b$.

(3) By definition $S\ltimes_{f'}T^{-1}$ is the map $(x,y)\mapsto(Sx,T^{-f'(x)}y)$, that is, $S\ltimes_{-f'}T$. Since
$-f'(x)=f(x)+b(Sx)-b(x)$ for almost every $x$, the claim follows from (2).

(4) By (1) the skew product by $c$ is isomorphic modulo null sets to the action $g(x,y)=(gx,y)$, by a map $\Theta$ that is an automorphism
of the product. The set $X\times B$ is invariant for this action, and neither it nor its complement is a null set. For the skew product by
$c$ the set $\Theta^{-1}(X\times B)$ is almost invariant, because $\Theta$ is a factor map, and it has the same two properties.
:::

:::{prf:proposition} Factor maps of skew products
:label: prop-factor-maps-of-skew-products

Let $G$ act on a probability space $(X,\mu)$ by automorphisms, and let $\Gamma$ act on the measure spaces $(Y,\nu)$ and $(Y',\nu')$, with
$\sigma$-finite measures, by automorphisms.

1. Let $c$ be a strict cocycle of the action on $X$ with values in $\Gamma$, and let $\varphi\colon Y\to Y'$ be a factor map from the action
   of $\Gamma$ on $Y$ to that on $Y'$. Then $(x,y)\mapsto(x,\varphi(y))$ is a factor map from the skew product by $c$ with the fibre $Y$ to
   that with the fibre $Y'$. If $\varphi$ is an isomorphism modulo null sets, then so is this map.
1. Let $S$ be an automorphism of $(X,\mu)$, let $f\colon X\to\mathbb{Z}$ be measurable, let $T$ and $T'$ be automorphisms of $(Y,\nu)$ and
   $(Y',\nu')$, and let $\varphi\colon Y\to Y'$ be a factor map from $T$ to $T'$. Then $(x,y)\mapsto(x,\varphi(y))$ is a factor map from
   $S\ltimes_fT$ to $S\ltimes_fT'$. In particular, if $T$ and $T'$ are isomorphic modulo null sets, then so are $S\ltimes_fT$ and
   $S\ltimes_fT'$.
1. Let $G$ act on a second probability space $(X',\mu')$ by automorphisms, let $\pi\colon X\to X'$ be a factor map from the action on $X$ to
   that on $X'$, and let $c'$ be a strict cocycle of the action on $X'$ with values in $\Gamma$. Then $(g,x)\mapsto c'(g,\pi(x))$ is a
   cocycle of the action on $X$. If $c$ is a strict cocycle with which it is identified, then $(x,y)\mapsto(\pi(x),y)$ is a factor map from
   the skew product by $c$ to the skew product by $c'$, both with the fibre $Y$.
:::

:::{prf:proof}
(1) The map $(x,y)\mapsto(x,\varphi(y))$ takes $\mu\otimes\nu$ to $\mu\otimes\nu'$ by {prf:ref}`prop-skew-products`. Since $\Gamma$ is
countable, there is a null set $N\subseteq Y$ such that $\varphi(hy)=h\varphi(y)$ for all $h\in\Gamma$ and $y\in Y\setminus N$. For $g\in
G$, $x\in X$, and $y\in Y\setminus N$ the map takes $g(x,y)=(gx,c(g,x)y)$ to $(gx,c(g,x)\varphi(y))=g(x,\varphi(y))$. So it is a factor map.
If $(\varphi,\psi)$ is an isomorphism modulo null sets, then the maps $(x,y)\mapsto(x,\varphi(y))$ and $(x,y')\mapsto(x,\psi(y'))$ are
factor maps, and their compositions are the identity maps almost everywhere.

(2) A factor map from $T$ to $T'$ is a factor map for the actions of $\mathbb{Z}$ by their powers. Indeed, the set of the points $y$ with
$\varphi(T^{k+1}y)=T'\varphi(T^ky)$ for all $k\in\mathbb{Z}$ is conull, and there $\varphi(T^ny)=T'^n\varphi(y)$ for all $n\in\mathbb{Z}$.
So (2) follows from (1) for the cocycle of $f$ and the element $1$ of $\mathbb{Z}$.

(3) For $g,h\in G$ and almost every $x$ we have $h\pi(x)=\pi(hx)$, and therefore

$$
c'(gh,\pi(x))=c'(g,h\pi(x))\,c'(h,\pi(x))=c'(g,\pi(hx))\,c'(h,\pi(x)).
$$

So this is a cocycle, and there is a strict cocycle with which it is identified ({prf:ref}`prop-strict-cocycles`(2)). The map
$(x,y)\mapsto(\pi(x),y)$ takes $\mu\otimes\nu$ to $\mu'\otimes\nu$ by {prf:ref}`prop-skew-products`. For $g\in G$, for almost every $x$, and
for every $y$, it takes $g(x,y)=(gx,c(g,x)y)$ to $(\pi(gx),c(g,x)y)=(g\pi(x),c'(g,\pi(x))y)=g(\pi(x),y)$.
:::

:::{prf:proposition} Continuity in the action on the fibre
:label: prop-continuity-of-skew-products-in-the-fibre-map

Let $G$ act on a probability space $(X,\mu)$ by automorphisms, and let $(Y,\nu)$ be a probability space.

1. Let $\alpha$ and $\alpha_1,\alpha_2,\dots$ be cocycles of automorphisms of $(Y,\nu)$ over the action, let $g\in G$, and let
   $F(x,y)=(gx,\alpha(g,x)y)$ and $F_n(x,y)=(gx,\alpha_n(g,x)y)$. For measurable sets $A\subseteq X$ and $B\subseteq Y$

   $$
     (\mu\otimes\nu)\bigl(F_n(A\times B)\mathbin{\triangle}F(A\times B)\bigr)
     =\int_A\nu\bigl(\alpha_n(g,x)B\mathbin{\triangle}\alpha(g,x)B\bigr)\,d\mu(x).
   $$ (eq-distance-of-skew-products-on-rectangles)

   If $\nu(\alpha_n(g,x)B\mathbin{\triangle}\alpha(g,x)B)\to0$ for every measurable set $B\subseteq Y$ and almost every $x\in X$, then
   $(\mu\otimes\nu)(F_n(E)\mathbin{\triangle}F(E))\to0$ for every measurable set $E\subseteq X\times Y$.
1. Let $c$ be a strict cocycle with values in $\Gamma$, and let $\rho$ and $\rho_1,\rho_2,\dots$ be actions of $\Gamma$ on $(Y,\nu)$ by
   automorphisms such that $\nu(\rho_n(h)B\mathbin{\triangle}\rho(h)B)\to0$ for every $h\in\Gamma$ and every measurable set $B\subseteq Y$.
   Then the conclusion of (1) holds for $F(x,y)=(gx,\rho(c(g,x))y)$ and $F_n(x,y)=(gx,\rho_n(c(g,x))y)$, for every $g\in G$.
1. Let $S$ be an automorphism of $(X,\mu)$, let $f\colon X\to\mathbb{Z}$ be measurable, and let $T$ and $T_1,T_2,\dots$ be automorphisms of
   $(Y,\nu)$ such that $\nu(T_nB\mathbin{\triangle}TB)\to0$ for every measurable set $B\subseteq Y$. Then
   $(\mu\otimes\nu)\bigl((S\ltimes_fT_n)(E)\mathbin{\triangle}(S\ltimes_fT)(E)\bigr)\to0$ for every measurable set $E\subseteq X\times Y$.
   The same holds for the skew products by a measurable function $f\colon X\to\mathbb{R}$ with flows $\psi$ and $\psi_1,\psi_2,\dots$ in the
   fibre that preserve $\nu$, if $\nu((\psi_n)_tB\mathbin{\triangle}\psi_tB)\to0$ for every $t\in\mathbb{R}$ and every measurable set
   $B\subseteq Y$.
1. Let $\Gamma$ act on $(Y,\nu)$ by automorphisms, let $c$ and $c'$ be strict cocycles with values in $\Gamma$, let $g\in G$, and let
   $F(x,y)=(gx,c(g,x)y)$ and $F'(x,y)=(gx,c'(g,x)y)$. Then $(\mu\otimes\nu)(F(E)\mathbin{\triangle}F'(E))\leq\mu(\{x\in X:c(g,x)\neq
   c'(g,x)\})$ for every measurable set $E\subseteq X\times Y$.
:::

:::{prf:proof}
(1) By the cocycle identity $\alpha_n(g,x)^{-1}=\alpha_n(g^{-1},gx)$. So $\{(x,y):y\in\alpha_n(g,x)B\}$ is the set of the points $(x,y)$
with $\alpha_n(g^{-1},gx)y\in B$, which is measurable. The same holds for $\alpha$, and by {prf:ref}`thm-tonelli` the integrand in
{eq}`eq-distance-of-skew-products-on-rectangles` is a measurable function of $x$. For $x'=gx$ the section of $F_n(A\times B)$ over $x'$ is
$\alpha_n(g,x)B$ if $x\in A$, and it is empty otherwise, and similarly for $F$. So by {prf:ref}`thm-tonelli` the left side of
{eq}`eq-distance-of-skew-products-on-rectangles` is the integral of $\nu(\alpha_n(g,g^{-1}x')B\mathbin{\triangle}\alpha(g,g^{-1}x')B)$ over
$x'\in gA$, which is equal to the right side, because $g$ preserves $\mu$.

Under the assumption of the second statement the integrals in {eq}`eq-distance-of-skew-products-on-rectangles` tend to $0$ by dominated
convergence ({prf:ref}`thm-dominated-convergence`), since the integrands are at most $1$. So the conclusion holds for $E=A\times B$, and
then for finite disjoint unions of such sets. Let $E$ be an arbitrary measurable set and $\varepsilon>0$. The rectangles $A\times B$ form a
semiring that generates the product $\sigma$-algebra, so there is a finite disjoint union $E'$ of them with
$(\mu\otimes\nu)(E\mathbin{\triangle}E')<\varepsilon$ ({prf:ref}`thm-approximation-by-generators`). Since $F_n$ and $F$ are automorphisms,
we get

$$
(\mu\otimes\nu)(F_n(E)\mathbin{\triangle}F(E))\leq2\varepsilon+(\mu\otimes\nu)(F_n(E')\mathbin{\triangle}F(E')),
$$

and the last term tends to $0$.

(2) This is (1) for $\alpha(g,x)=\rho(c(g,x))$ and $\alpha_n(g,x)=\rho_n(c(g,x))$. The assumption of (1) holds for every $x$.

(3) We show that the actions of $\mathbb{Z}$ on $Y$ by the powers of $T_n$ and of $T$ satisfy the assumption of (2). For $k\in\mathbb{N}$
this follows by induction from

$$
\nu(T_n^{k+1}B\mathbin{\triangle}T^{k+1}B)\leq\nu\bigl(T_n(T_n^kB)\mathbin{\triangle}T_n(T^kB)\bigr)+\nu\bigl(T_n(T^kB)\mathbin{\triangle}T(T^kB)\bigr),
$$

where the first term on the right is $\nu(T_n^kB\mathbin{\triangle}T^kB)$. Moreover
$\nu(T_n^{-1}B\mathbin{\triangle}T^{-1}B)=\nu(B\mathbin{\triangle}T_nT^{-1}B)=\nu(T(T^{-1}B)\mathbin{\triangle}T_n(T^{-1}B))\to0$, so the
argument applies to $T_n^{-1}$ and $T^{-1}$ as well. Now (2), for the cocycle of $f$ and the element $1$ of $\mathbb{Z}$, gives the first
statement. The second is (1) for the element $1$ of $\mathbb{Z}$ and for the cocycles of automorphisms in the proof of
{prf:ref}`prop-skew-product-preserves-the-measure`(4), for which $\alpha_n(1,x)=(\psi_n)_{f(x)}$ and $\alpha(1,x)=\psi_{f(x)}$.

(4) Let $D=\{x:c(g,x)\neq c'(g,x)\}$. A point of $F(E)\setminus F'(E)$ has the form $F(x,y)$ with $(x,y)\in E$ and $F(x,y)\neq F'(x,y)$, so
$x\in D$. The same holds with $F$ and $F'$ interchanged. So $F(E)\mathbin{\triangle}F'(E)\subseteq gD\times Y$, and this set has the measure
$\mu(D)$.
:::

Let $X$ and $Y$ be standard Borel spaces. Then the convergence $T_n\to T$ in (3) is that of the weak topology on the group of the
automorphisms of $(Y,\nu)$ ({prf:ref}`def-automorphism-group-of-a-probability-space`). This topology is metrisable
({prf:ref}`thm-automorphism-group-is-polish`), and so for given $S$ and $f$ the map $T\mapsto S\ltimes_fT$ is continuous for the weak
topologies.

(sec-counting-extension)=
## The counting extension

Whether a skew product is ergodic depends on the cocycle and on the action on the fibre. There is one fibre that decides for all others,
namely the group $\Gamma$ itself with its counting measure.

:::{prf:definition} Counting extension
:label: def-counting-extension

Let $G$ act on a probability space $(X,\mu)$ by automorphisms, let $c$ be a strict cocycle with values in the countable group $\Gamma$, and
let $\lambda$ be the counting measure of $\Gamma$. The *counting extension* of the action by $c$ is the skew product by $c$ with the action
of $\Gamma$ on $(\Gamma,\lambda)$ by left translations, that is, the action

$$
g(x,h)=(gx,c(g,x)h)
$$

of $G$ on $(X\times\Gamma,\mu\otimes\lambda)$. For an automorphism $S$ of $(X,\mu)$ and a measurable function $f\colon X\to\mathbb{Z}$ it is
given by the automorphism

$$
R(x,l)=(Sx,l+f(x))
$$

of $X\times\mathbb{Z}$.
:::

The measure $\mu\otimes\lambda$ is $\sigma$-finite, and it is infinite if $\Gamma$ is infinite. The counting extension commutes with the
right translations $(x,h)\mapsto(x,hk)$ with $k\in\Gamma$.

:::{prf:theorem} Ergodicity and the counting extension
:label: thm-ergodicity-from-the-counting-extension

Let $G$ act on a probability space $(X,\mu)$ by automorphisms, let $c$ be a strict cocycle with values in $\Gamma$ whose counting extension
is ergodic, and let $\Gamma$ act on a measure space $(Y,\nu)$ with a $\sigma$-finite measure by automorphisms.

1. For every measurable set $E\subseteq X\times Y$ that is invariant under the skew product by $c$ there is a measurable set $B\subseteq Y$
   that is invariant under $\Gamma$ such that $E=X\times B$ almost everywhere.
1. The skew product by $c$ is ergodic if and only if the action of $\Gamma$ on $Y$ is ergodic.
1. In particular, let $S$ be an automorphism of $(X,\mu)$, and let $f\colon X\to\mathbb{Z}$ be a measurable function such that the map
   $R(x,l)=(Sx,l+f(x))$ of $X\times\mathbb{Z}$ is ergodic. Then, for every automorphism $T$ of $(Y,\nu)$, the map $S\ltimes_fT$ is ergodic
   if and only if $T$ is.
:::

:::{prf:proof}
(1) For $y\in Y$ let

$$
E_{(y)}=\{(x,h)\in X\times\Gamma:(x,hy)\in E\}.
$$

This set is measurable, because for every $h\in\Gamma$ the set $\{(x,y):(x,hy)\in E\}$ is measurable and so are its sections. It is
invariant under the counting extension: for $g\in G$ the point $(gx,c(g,x)h)$ lies in $E_{(y)}$ if and only if $(gx,c(g,x)hy)=g(x,hy)$ lies
in $E$, that is, if and only if $(x,hy)\in E$. Since the counting extension is ergodic, $E_{(y)}$ or its complement is a null set of
$\mu\otimes\lambda$. For $E^y=\{x\in X:(x,y)\in E\}$ this means that either $\mu(E^{hy})=0$ for all $h\in\Gamma$, or $\mu(E^{hy})=1$ for all
$h\in\Gamma$. So the set $B=\{y\in Y:\mu(E^y)=1\}$, which is measurable by {prf:ref}`thm-tonelli`, is invariant under $\Gamma$, and
$\mu(E^y)=0$ for $y\notin B$. Hence $\mu(E^y\mathbin{\triangle}(X\times B)^y)=0$ for every $y\in Y$, and $E=X\times B$ almost everywhere by
{prf:ref}`prop-null-sets-in-products`(1).

(2) Since $G$ and $\Gamma$ are countable groups, it suffices to consider invariant sets in the place of almost invariant sets
({prf:ref}`cor-ergodicity-and-invariant-sets-for-actions`). The actions preserve the measures
({prf:ref}`prop-skew-product-preserves-the-measure`). Let the action on $Y$ be ergodic, let $E$ be a measurable set that is invariant under
the skew product, and let $B$ be as in (1). Then $\nu(B)=0$ or $\nu(Y\setminus B)=0$, so $E$ or its complement is a null set. Conversely let
the skew product be ergodic, and let $B\subseteq Y$ be measurable and invariant under $\Gamma$. Then $X\times B$ is invariant under the skew
product. So $(\mu\otimes\nu)(X\times B)=\nu(B)$ or $(\mu\otimes\nu)(X\times(Y\setminus B))=\nu(Y\setminus B)$ is $0$.

(3) This is (2) for the cocycle of $f$ over $S$ and the action of $\mathbb{Z}$ on $Y$ by the powers of $T$. An automorphism is ergodic if
and only if the action of $\mathbb{Z}$ that it defines is.
:::

:::{prf:corollary} The counting extension of a skew product
:label: cor-counting-extension-of-a-skew-product

Let $G$ act on a probability space $(X,\mu)$ by automorphisms, let $c$ be a strict cocycle with values in $\Gamma$, and let $\Gamma$ act on
a probability space $(Y,\nu)$ by automorphisms.

1. The map $(g,(x,y))\mapsto c(g,x)$ is a strict cocycle of the skew product by $c$. Its counting extension is the action
   $g(x,y,h)=(gx,c(g,x)y,c(g,x)h)$ on $X\times Y\times\Gamma$, and the map

   $$
     J(x,y,h)=(x,h^{-1}y,h)
   $$

   is an automorphism of the measure space $X\times Y\times\Gamma$ with $J(g(x,y,h))=(gx,h^{-1}y,c(g,x)h)$. So in the new coordinates
   $(x,u,h)=J(x,y,h)$ the action is $g(x,u,h)=(gx,u,c(g,x)h)$, the counting extension of the action on $X$ in the variables $x$ and $h$ and
   the identity in the variable $u$.
1. Let the counting extension of the action on $X$ by $c$ be ergodic. Then a measurable set $E\subseteq X\times Y\times\Gamma$ is almost
   invariant under the action in (1) if and only if there is a measurable set $D\subseteq Y$ with

   $$
     E=\{(x,y,h)\in X\times Y\times\Gamma:h^{-1}y\in D\}\quad\text{almost everywhere.}
   $$
:::

:::{prf:proof}
(1) The first statements are clear from the definitions. The map $J$ is a bijection with the inverse $(x,u,h)\mapsto(x,hu,h)$. Both maps are
measurable, and $J$ preserves the measure by {prf:ref}`prop-skew-products`, applied to $\psi((x,h),y)=h^{-1}y$ on the product of
$X\times\Gamma$ and $Y$. Moreover the second coordinate of $J(g(x,y,h))$ is $(c(g,x)h)^{-1}c(g,x)y=h^{-1}y$.

(2) By (1) it is to be shown that a measurable set $E\subseteq X\times Y\times\Gamma$ is almost invariant under the action
$g(x,u,h)=(gx,u,c(g,x)h)$ if and only if $E=\{(x,u,h):u\in D\}$ almost everywhere for a measurable set $D\subseteq Y$. The sets of the
second kind are invariant. Let $E$ be almost invariant. By {prf:ref}`cor-ergodicity-and-invariant-sets-for-actions` we may assume that $E$
is invariant. Then for every $u\in Y$ the set $E^u=\{(x,h):(x,u,h)\in E\}$ is invariant under the counting extension of the action on $X$.
So it is a null set, or its complement is one. Let $D$ be the set of the points $u$ for which the complement of $E^u$ is a null set. It is
measurable by {prf:ref}`thm-tonelli`, and $E=\{(x,u,h):u\in D\}$ almost everywhere by {prf:ref}`prop-null-sets-in-products`(1).
:::

:::{prf:example} A base with two points
:label: ex-skew-products-over-two-points

Let $X=\{0,1\}$ with $\mu(\{0\})=\mu(\{1\})=\frac12$, let $S$ interchange the two points, and let $T$ be an automorphism of a probability
space $(Y,\nu)$. The map $S$ is ergodic.

1. Let $f(0)=1$ and $f(1)=0$. Then $F=S\ltimes_fT$ is the map $F(0,y)=(1,Ty)$, $F(1,y)=(0,y)$ of the introduction, and $F^2(x,y)=(x,Ty)$.
   The counting extension is $R(0,l)=(1,l+1)$, $R(1,l)=(0,l)$. It has only one orbit, because it takes $(0,l)$ to $(1,l+1)$ and then to
   $(0,l+1)$, and so it is ergodic. By {prf:ref}`thm-ergodicity-from-the-counting-extension`(3) the map $F$ is ergodic if and only if $T$
   is.
1. Let $f(0)=f(1)=1$. Then $S\ltimes_fT$ is the product map $(x,y)\mapsto(Sx,Ty)$. The counting extension $R(x,l)=(Sx,l+1)$ has two orbits,
   which consist of the points with even $x+l$ and of those with odd $x+l$, and it is not ergodic. The product map can fail to be ergodic
   for an ergodic map $T$: for $Y=X$ and $T=S$ the set $\{(0,0),(1,1)\}$ is invariant.
1. Let $f(0)=1$ and $f(1)=-1$. Then $f(x)=b(Sx)-b(x)$ for $b(x)=x$. So $S\ltimes_fT$ is isomorphic to $(x,y)\mapsto(Sx,y)$, for every $T$,
   by the map $(x,y)\mapsto(x,T^{-b(x)}y)$ ({prf:ref}`prop-cohomologous-functions-give-isomorphic-skew-products`(2)).
:::

:::{prf:example} Skew products on the torus
:label: ex-skew-products-on-the-torus

Let $X=Y=\mathbb{R}/\mathbb{Z}$ with Lebesgue measure, let $a\in\mathbb{R}$, let $Sx=x+a$, and let $\psi_t(y)=y+t$, which is a measurable
flow. For a measurable function $f\colon X\to\mathbb{R}$ the skew product with the flow $\psi$ in the fibre is the map

$$
(x,y)\mapsto(x+a,y+f(x))
$$

of the torus $(\mathbb{R}/\mathbb{Z})^2$. It preserves Lebesgue measure ({prf:ref}`prop-skew-product-preserves-the-measure`(4)). For the
function $f$ with $f(x)\in[0,1)$ and $x=f(x)+\mathbb{Z}$ this is the map $(x,y)\mapsto(x+a,x+y)$.
:::

(sec-pmp-equivalence-relations)=
## Equivalence relations that preserve a measure

The orbits of an action of a countable group are the classes of an equivalence relation, and many properties of the action depend on this
relation only. In this subsection $X$ is a standard Borel space, $\mu$ is a probability measure on its Borel sets, and $E$ is a countable
Borel equivalence relation on $X$ ({prf:ref}`def-countable-er`). The class of $x$ is $[x]_E$, and the saturation of a set $A$ is $[A]_E$. A
countable group acts on $X$ *by Borel maps* if the map $x\mapsto gx$ is Borel for each of its elements $g$.

:::{prf:definition} Equivalence relations that preserve a measure
:label: def-pmp-equivalence-relation

Let $E$ be a countable Borel equivalence relation on a standard Borel space $X$, and let $\mu$ be a probability measure on the Borel sets of
$X$. The relation $E$ *preserves* $\mu$, and $\mu$ is *invariant* under $E$, if $\mu(\theta(A))=\mu(A)$ for every Borel set $A\subseteq X$
and every injective Borel map $\theta\colon A\to X$ with $\theta(x)\mathrel{E}x$ for all $x\in A$. Such a relation is called
*measure-preserving*, or *pmp* for short.
:::

The set $\theta(A)$ is a Borel set by {prf:ref}`thm-lusin-souslin`.

:::{prf:proposition} Criteria for invariance
:label: prop-criteria-for-pmp-equivalence-relations

Let $E$ be a countable Borel equivalence relation on a standard Borel space $X$, and let $\mu$ be a probability measure on the Borel sets of
$X$.

1. The following are equivalent:

   - (a) $E$ preserves $\mu$;
   - (b) there is an action of a countable group on $X$ by Borel maps that preserve $\mu$ whose orbit equivalence relation is $E$;
   - (c) every action of a countable group on $X$ by Borel maps whose orbit equivalence relation is $E$ preserves $\mu$;
   - (d) for every Borel function $k\colon E\to[0,\infty]$

     $$
         \int\sum_{y\in[x]_E}k(x,y)\,d\mu(x)=\int\sum_{y\in[x]_E}k(y,x)\,d\mu(x).
     $$ (eq-mass-transport)
1. If $E$ preserves $\mu$, then so does every countable Borel equivalence relation $F\subseteq E$.
1. Let $E$ preserve $\mu$. If $N\subseteq X$ is a Borel set with $\mu(N)=0$, then $[N]_E$ is a Borel set with $\mu([N]_E)=0$. So every Borel
   set of measure $1$ contains an $E$-invariant Borel set of measure $1$.
:::

:::{prf:proof}
(1) Assume (a), and let a countable group $G$ act by Borel maps with the orbit equivalence relation $E$. For $g\in G$ and a Borel set $A$
the map $x\mapsto g^{-1}x$ on $A$ is injective and Borel, and $g^{-1}x\mathrel{E}x$. So $\mu(g^{-1}A)=\mu(A)$. This is (c). By the
Feldman–Moore theorem ({prf:ref}`thm-feldman-moore`) there is an action as in (c), so (c) implies (b).

Assume (b), let $G$ act as described there, and let $g_0,g_1,\dots$ be a sequence that runs over $G$, possibly with repetitions. For
$i\in\mathbb{N}$ let $A_i$ be the Borel set of the points $x$ with $g_ix\neq g_jx$ for all $j<i$. For every $(x,y)\in E$ there is exactly
one $i$ with $x\in A_i$ and $y=g_ix$, namely the least $i$ with $y=g_ix$. So

$$
\sum_{y\in[x]_E}k(x,y)=\sum_i1_{A_i}(x)k(x,g_ix),
$$

which is a Borel function of $x$. The same holds for the function $(x,y)\mapsto k(y,x)$. Since $g_i$ preserves $\mu$,

$$
\int\sum_{y\in[x]_E}k(x,y)\,d\mu(x)=\sum_i\int_{A_i}k(x,g_ix)\,d\mu(x)=\sum_i\int_{g_iA_i}k(g_i^{-1}y,y)\,d\mu(y).
$$

For a point $y$ the map $i\mapsto g_i^{-1}y$ is a bijection from the set of the indices $i$ with $y\in g_iA_i$ onto $[y]_E$, by the choice
of the sets $A_i$. So the last sum is $\int\sum_{x\in[y]_E}k(x,y)\,d\mu(y)$, and this is (d).

Assume (d), and let $\theta\colon A\to X$ be as in {prf:ref}`def-pmp-equivalence-relation`. Let $k(x,y)=1$ if $x\in A$ and $y=\theta(x)$,
and $k(x,y)=0$ otherwise. This is a Borel function on $E$. The left side of {eq}`eq-mass-transport` is $\mu(A)$. The inner sum on the right
side is the number of the points $y\in A$ with $\theta(y)=x$, which is $1$ for $x\in\theta(A)$ and $0$ otherwise. So the right side is
$\mu(\theta(A))$.

(2) This is immediate from {prf:ref}`def-pmp-equivalence-relation`.

(3) Let $G$ act as in (b). Then $[N]_E=\bigcup_{g\in G}gN$ is a countable union of Borel null sets. If $A$ is a Borel set of measure $1$,
then $X\setminus[X\setminus A]_E$ is an $E$-invariant Borel subset of $A$ of measure $1$.
:::

Equation {eq}`eq-mass-transport` is often read as a balance of mass. The point $x$ sends the mass $k(x,y)$ to the point $y$ of its class,
and in the mean every point sends as much as it receives.

:::{prf:proposition} Finite relations and their transversals
:label: prop-finite-subrelations-and-transversals

Let $F$ be a finite Borel equivalence relation on a standard Borel space $X$ that preserves the probability measure $\mu$ on the Borel sets
of $X$.

1. The relation $F$ has a Borel transversal $Z$, and the number $|[x]_F|$ of the points of a class is a Borel function of $x$. For every
   $s\geq1$ there are Borel maps $x_{s,1},\dots,x_{s,s}$ from $Z_s=\{z\in Z:|[z]_F|=s\}$ to $X$ with $x_{s,1}(z)=z$ and
   $[z]_F=\{x_{s,1}(z),\dots,x_{s,s}(z)\}$ for all $z\in Z_s$. They are called *position maps*.
1. Let $Z$ and the maps $x_{s,i}$ be as in (1). The sets $x_{s,i}(Z_s)$ with $s\geq1$ and $1\leq i\leq s$ are Borel sets, which are disjoint
   and have the union $X$. We have $\mu(x_{s,i}(A))=\mu(A)$ for every Borel set $A\subseteq Z_s$, and

   $$
     \int f\,d\mu=\int_Z\sum_{y\in[z]_F}f(y)\,d\mu(z)
   $$

   for every Borel function $f\colon X\to[0,\infty]$. In particular $\int_Z|[z]_F|\,d\mu(z)=1$ and $\mu(Z)=\int|[x]_F|^{-1}d\mu(x)$.
1. Let $q\colon X\to Q$ be a Borel map into a countable set. Then $Z$ is the union of countably many disjoint Borel sets on each of which
   $|[z]_F|$ is constant, with a value $s$, and the maps $z\mapsto q(x_{s,i}(z))$ with $1\leq i\leq s$ are constant. If $F$ is contained in
   the orbit equivalence relation of an action of a countable group $G$ by Borel maps, then these sets can be chosen such that, moreover, on
   each of them there are $g_1,\dots,g_s\in G$ with $x_{s,i}(z)=g_iz$ for all $i$.
1. Let $\mu$ be atomless, and let $\mathcal{P}$ be a partition of $Z$ into countably many Borel sets, each of which is contained in one of
   the sets $Z_s$. Let $L$ be a countable set, and for every $P\in\mathcal{P}$ let $(p_P(l))_{l\in L}$ be a family of numbers in $[0,1]$
   with the sum $1$. Then there is a Borel map $r\colon X\to L$ that is constant on every $F$-class such that

   $$
     \mu(\{x\in x_{s,i}(P):r(x)=l\})=p_P(l)\,\mu(P)
   $$

   for all $P\in\mathcal{P}$, $l\in L$, and $1\leq i\leq s$, where $P\subseteq Z_s$. In particular, if $L$ is finite and $p_P(l)=1/|L|$,
   then $r$ takes every value on the same proportion of $x_{s,i}(P)$, for every position $i$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-isomorphism-theorem` there is an injective Borel map from $X$ to $2^{\mathbb{N}}$. The lexicographic order of
$2^{\mathbb{N}}$ is a closed subset of the square, so it defines a linear order $\leq$ on $X$ that is a Borel subset of $X\times X$. By
{prf:ref}`thm-feldman-moore` there are Borel maps $h_0,h_1,\dots$ of $X$ into itself with $[x]_F=\{h_kx:k\in\mathbb{N}\}$ for every $x$. Let
$Z$ be the set of the points $x$ with $x\leq h_kx$ for all $k$. It is a Borel set, and it is a transversal, because every class is finite
and so has exactly one least point.

We define Borel sets $Z=D_1\supseteq D_2\supseteq\cdots$ and Borel maps $x_i\colon D_i\to X$ by recursion, with $x_1(z)=z$. Let $D_{i+1}$ be
the set of the points $z\in D_i$ for which $[z]_F$ has a point greater than $x_i(z)$, and let $x_{i+1}(z)$ be the least of these points.
Then $D_{i+1}$ is the union of the Borel sets $\{z\in D_i:h_kz>x_i(z)\}$ with $k\in\mathbb{N}$, and $x_{i+1}(z)=h_kz$ on the Borel set of
the points $z\in D_{i+1}$ such that $h_kz>x_i(z)$, and $h_kz\leq h_lz$ for every $l$ with $h_lz>x_i(z)$. These sets cover $D_{i+1}$, so
$x_{i+1}$ is Borel ({prf:ref}`prop-measurable-in-pieces`). For $z\in Z$ the points $x_1(z)<x_2(z)<\cdots$ are those of $[z]_F$ in their
order. So $Z_s=D_s\setminus D_{s+1}$ is a Borel set, and the restrictions $x_{s,i}$ of $x_i$ to $Z_s$ have the required properties. The set
$\{x\in X:|[x]_F|=s\}=\bigcup_kh_k^{-1}(Z_s)$ is a Borel set as well.

(2) Suppose that $x_{s,i}(z)=x_{t,j}(w)$. Then $z$ and $w$ belong to the same class, so $z=w$ and $s=t$, and $i=j$, because the $s$ points
$x_{s,1}(z),\dots,x_{s,s}(z)$ of a class with $s$ points are different. So the maps $x_{s,i}$ are injective, and their images are disjoint.
The union of the images contains every class. The images of Borel sets are Borel sets by {prf:ref}`thm-lusin-souslin`, and
$\mu(x_{s,i}(A))=\mu(A)$ by {prf:ref}`def-pmp-equivalence-relation`. Hence

$$
\int f\,d\mu=\sum_{s,i}\int_{x_{s,i}(Z_s)}f\,d\mu=\sum_{s,i}\int_{Z_s}f(x_{s,i}(z))\,d\mu(z)=\int_Z\sum_{y\in[z]_F}f(y)\,d\mu(z).
$$

The last two equations are the cases $f(x)=1$ and $f(x)=|[x]_F|^{-1}$.

(3) For each $s$ the map $z\mapsto(q(x_{s,i}(z)))_{1\leq i\leq s}$ from $Z_s$ to the countable set $Q^s$ is Borel. The sets on which it is
constant, for all $s$, have the first property. For the second let $g_0,g_1,\dots$ be a sequence that runs over $G$, and divide these sets
further according to the least indices $j_1,\dots,j_s$ with $x_{s,i}(z)=g_{j_i}z$.

(4) For every $P\in\mathcal{P}$ there is a partition of $P$ into Borel sets $P_l$ with $l\in L$ and $\mu(P_l)=p_P(l)\mu(P)$, by
{prf:ref}`cor-atomless-partitions`(1). (If $L$ is finite, one completes the family $p_P$ by zeros and adds the resulting null sets to one of
the sets $P_l$.) Let $r(x)=l$ if the point of $Z\cap[x]_F$ belongs to $P_l$ for some $P$. This function is constant on the classes. It is
Borel, because $\{x:r(x)=l\}$ is the union of the Borel sets $x_{s,i}(P_l)$ with $P\in\mathcal{P}$, $P\subseteq Z_s$, and $1\leq i\leq s$.
By (2) we have $x_{s,i}(P)\cap\{r=l\}=x_{s,i}(P_l)$, and this set has the measure $\mu(P_l)$.
:::

:::{prf:proposition} Complete sections of small measure
:label: prop-small-complete-sections

Let $E$ be a countable Borel equivalence relation on a standard Borel space $X$ that preserves the probability measure $\mu$ on the Borel
sets of $X$, and suppose that the class of almost every point is infinite.

1. If a Borel set $A\subseteq X$ meets every $E$-class in at most one point, then $\mu(A)=0$.
1. There are Borel sets $X=A_0\supseteq A_1\supseteq A_2\supseteq\cdots$, each of which meets every $E$-class, with $\mu(A_n)\to0$. So for
   every $\varepsilon>0$ there is a Borel complete section $A$ for $E$ with $\mu(A)<\varepsilon$.
:::

:::{prf:proof}
(1) We apply {eq}`eq-mass-transport` to the function $k(x,y)=1_A(x)$. The inner sum on the left side is infinite for almost every $x\in A$,
and the inner sum on the right side is the number of the points of $A\cap[x]_E$, which is at most $1$. So the left side is at most $1$, and
$\mu(A)=0$.

(2) By {prf:ref}`thm-isomorphism-theorem` we may assume that $X$ is a Borel subset of $2^{\mathbb{N}}$. For $x\in X$ let $x|n$ be the word
of the first $n$ terms of $x$, and let $t_n(x)$ be the lexicographically least of the words $y|n$ with $y\in[x]_E$. It depends only on the
class of $x$. Let

$$
A_n=\{x\in X:x|n=t_n(x)\}.
$$

Then $A_0=X$, and $A_n$ meets every class. By {prf:ref}`thm-feldman-moore` there are Borel maps $h_0,h_1,\dots$ with
$[x]_E=\{h_kx:k\in\mathbb{N}\}$ for all $x$. So $A_n$ is the set of the points $x$ such that, for every $k$, the word $x|n$ is not greater
than $(h_kx)|n$, and this is a Borel set.

Let $w$ be the word of the first $n$ letters of $t_{n+1}(x)$. We claim that $w=t_n(x)$. There is $y\in[x]_E$ with $y|n=t_n(x)$. If $w$ were
different from $t_n(x)$, then it would be greater, and $t_{n+1}(x)$ would be greater than $y|(n+1)$, a contradiction. The claim shows that
$A_{n+1}\subseteq A_n$. If $x$ and $y$ are points of $A=\bigcap_nA_n$ in the same class, then $x|n=t_n(x)=t_n(y)=y|n$ for all $n$, so $x=y$.
By (1) we have $\mu(A)=0$, and hence $\mu(A_n)\to0$ ({prf:ref}`prop-measure-properties`(5)).
:::

(sec-space-of-cocycles)=
## The space of cocycles

A cocycle of a free action can be read as a function on the orbit equivalence relation. In this form cocycles can be restricted to smaller
relations.

:::{prf:definition} Cocycles of an equivalence relation
:label: def-cocycle-of-an-equivalence-relation

Let $E$ be a countable Borel equivalence relation on a standard Borel space $X$. A *cocycle* of $E$ with values in $\Gamma$ is a Borel map
$\widetilde{c}\colon E\to\Gamma$ such that

$$
\widetilde{c}(x,z)=\widetilde{c}(x,y)\,\widetilde{c}(y,z)
$$

for all points $x$, $y$, $z$ of the same class. So $\widetilde{c}(x,x)=e$ and $\widetilde{c}(y,x)=\widetilde{c}(x,y)^{-1}$.
:::

:::{prf:proposition} Cocycles of a free action
:label: prop-relation-cocycle-of-a-free-action

Let $G$ act on a standard Borel space $X$ by Borel maps such that $gx\neq x$ for all $x\in X$ and all $g\neq e$. Let $\mu$ be a probability
measure on the Borel sets of $X$ that the action preserves, and let $E$ be the orbit equivalence relation. Then the equation

$$
\widetilde{c}(gx,x)=c(g,x)\qquad(g\in G,\ x\in X)
$$

defines a bijection $c\mapsto\widetilde{c}$ from the set of the strict cocycles of the action with values in $\Gamma$ onto the set of the
cocycles of $E$ with values in $\Gamma$. If $b\colon X\to\Gamma$ is a Borel map, then the cocycle $b\cdot c$ corresponds to $(y,x)\mapsto
b(y)\,\widetilde{c}(y,x)\,b(x)^{-1}$.
:::

:::{prf:proof}
Since the action is free at every point, the Borel map $(g,x)\mapsto(gx,x)$ from $G\times X$ to $X\times X$ is injective. Its image is $E$.
So $E$ is a Borel set, and this map is a Borel isomorphism from $G\times X$ onto $E$ ({prf:ref}`thm-lusin-souslin`). Hence the equation
defines a bijection between the Borel maps $G\times X\to\Gamma$ and the Borel maps $E\to\Gamma$. Any three points of the same class have the
form $ghx$, $hx$, $x$, and for them the equation in {prf:ref}`def-cocycle-of-an-equivalence-relation` is $c(gh,x)=c(g,hx)c(h,x)$. The last
statement is clear.
:::

A free action in the sense of {prf:ref}`def-pmp-actions` satisfies $gx\neq x$ only for almost every $x$. The set of the points $x$ with
$gx\neq x$ for all $g\neq e$ is then an invariant Borel set of measure $1$, and the proposition applies to the action on this set.

:::{prf:proposition} The space of cocycles
:label: prop-space-of-cocycles

Let $G$ act on a probability space $(X,\mu)$ by automorphisms. Let $Z^1(G,X;\Gamma)$ be the set of the cocycles of the action with values in
$\Gamma$, where two cocycles are the same element if they are identified in the sense of {prf:ref}`def-cocycle-of-an-action`. Let
$g_0,g_1,\dots$ be a sequence that runs over $G$, and let

$$
\rho(c,c')=\sum_{i}2^{-i}\mu(\{x\in X:c(g_i,x)\neq c'(g_i,x)\}).
$$

1. The function $\rho$ is a complete metric on $Z^1(G,X;\Gamma)$. A sequence $(c_n)$ converges to $c$ if and only if $\mu(\{x:c_n(g,x)\neq
   c(g,x)\})\to0$ for every $g\in G$. So the topology does not depend on the choice of the sequence $(g_i)$.
1. If the measure $\mu$ is separable, for example if $X$ is a standard Borel space with its Borel sets, then $Z^1(G,X;\Gamma)$ is a Polish
   space.
1. The group $L^0(\mu;\Gamma)$ of the classes of the measurable maps $b\colon X\to\Gamma$, with the pointwise product, acts on
   $Z^1(G,X;\Gamma)$ by $(b,c)\mapsto b\cdot c$. The action is continuous as a map on the product. Its orbits are the classes of
   cohomologous cocycles.
:::

:::{prf:proof}
(1) We give $\Gamma$ the metric with $d(h,h')=1$ for $h\neq h'$. It is complete and separable, so the strongly measurable functions
$X\to\Gamma$ are the measurable maps ({prf:ref}`thm-strongly-measurable-separable-range`), and $L^0(\mu;\Gamma)$ is a complete metric space
for $\rho_\mu(u,v)=\mu(\{u\neq v\})$ ({prf:ref}`thm-metric-of-convergence-in-measure`). The map $c\mapsto(c(g_i,\cdot))_{i\in\mathbb{N}}$ is
injective from $Z^1(G,X;\Gamma)$ to the product $L^0(\mu;\Gamma)^{\mathbb{N}}$, on which $\sum_i2^{-i}\rho_\mu(u_i,v_i)$ is a complete
metric that defines the product topology. So $\rho$ is a metric, and it remains to show that the image is closed. Let $(c_n)$ be a sequence
of cocycles such that $c_n(g,\cdot)$ converges in $L^0(\mu;\Gamma)$ for every $g\in G$, and let $c(g,\cdot)$ be a measurable function in the
class of the limit. For $g,h\in G$ the set of the points at which $c(gh,x)\neq c(g,hx)c(h,x)$ is contained in the union of a null set and of
the three sets on which

$$
c_n(gh,x)\neq c(gh,x),\qquad c_n(g,hx)\neq c(g,hx),\qquad\text{or}\qquad c_n(h,x)\neq c(h,x).
$$

Since $h$ preserves $\mu$, the measures of these sets tend to $0$ as $n\to\infty$. So $c$ is a cocycle, and $c_n\to c$. The description of
the convergent sequences is that of convergence in the product.

(2) Let $\mathcal{D}$ be a countable family of measurable sets that is dense in the space of all measurable sets with the pseudometric
$d_\mu(A,B)=\mu(A\mathbin{\triangle}B)$. It exists by {prf:ref}`def-separable-measure`, and for a standard Borel space by
{prf:ref}`prop-separable-measure-criterion`(1). The simple maps are dense in $L^0(\mu;\Gamma)$
({prf:ref}`thm-metric-of-convergence-in-measure`(3)). Let $u$ be a simple map with the values $h_1,\dots,h_m$ on the sets $A_1,\dots,A_m$ of
a partition of $X$, and let $D_1,\dots,D_m\in\mathcal{D}$. Let $v(x)=h_i$ if $x\in D_i$ and $x\notin D_j$ for all $j<i$, and $v(x)=e$ if $x$
belongs to none of the sets $D_i$. If $x\in A_i$ and $x$ lies in none of the sets $A_j\mathbin{\triangle}D_j$, then $x\in D_i$ and $x\notin
D_j$ for $j\neq i$, so $v(x)=u(x)$. Hence $\rho_\mu(u,v)\leq\sum_jd_\mu(A_j,D_j)$, which can be made arbitrarily small. There are countably
many maps $v$ of this kind. So $L^0(\mu;\Gamma)$ is separable, and it is a Polish space. Its power $L^0(\mu;\Gamma)^{\mathbb{N}}$ and the
closed subspace in (1) are Polish by {prf:ref}`prop-polish-operations`.

(3) That this is an action on $Z^1(G,X;\Gamma)$ with these orbits is {prf:ref}`prop-strict-cocycles`(3). For $g\in G$ and $x\in X$ the
elements $(b\cdot c)(g,x)$ and $(b'\cdot c')(g,x)$ can differ only if $b(gx)\neq b'(gx)$, or $c(g,x)\neq c'(g,x)$, or $b(x)\neq b'(x)$. So
the measure of the set of the points $x$ at which they differ is at most $2\mu(\{b\neq b'\})+\mu(\{c(g,\cdot)\neq c'(g,\cdot)\})$. This
shows the continuity.
:::

:::{prf:proposition} Approximation by coboundaries
:label: prop-approximation-by-coboundaries

Let $G$ act on a standard Borel space $X$ by Borel maps that preserve the probability measure $\mu$ on its Borel sets, such that $gx\neq x$
for all $x\in X$ and all $g\neq e$, and suppose that the orbit equivalence relation $E$ is hyperfinite. Let $c$ be a strict cocycle with
values in $\Gamma$.

1. For every finite set $G_0\subseteq G$ and every $\varepsilon>0$ there are a finite Borel equivalence relation $F\subseteq E$, a finite
   set $K\subseteq G$, and a Borel map $d\colon X\to\Gamma$ with only finitely many values such that:

   - (a) if $gx\mathrel{F}x$ for some $x\in X$, then $g\in K$;
   - (b) $c(g,x)=d(gx)\,d(x)^{-1}$ for all $g\in G$ and $x\in X$ with $gx\mathrel{F}x$;
   - (c) $\mu(\{x\in X:gx\mathrel{F}x\})\geq1-\varepsilon$ for every $g\in G_0$.
1. Let $F$ and $d$ be as in (1), and let $r\colon X\to\Gamma$ be a Borel map that is constant on every $F$-class. Then the coboundary

   $$
     c'(g,x)=d(gx)\,r(gx)\,\bigl(d(x)\,r(x)\bigr)^{-1}
   $$

   satisfies $c'(g,x)=c(g,x)$ whenever $gx\mathrel{F}x$. So $\mu(\{x:c'(g,x)\neq c(g,x)\})\leq\varepsilon$ for every $g\in G_0$.
1. The coboundaries are dense in $Z^1(G,X;\Gamma)$. More generally, for every cocycle $c_0$ the set of the cocycles that are cohomologous to
   $c_0$ is dense in $Z^1(G,X;\Gamma)$.
:::

:::{prf:proof}
(1) Let $F_0\subseteq F_1\subseteq\cdots$ be finite Borel equivalence relations with the union $E$. For every $g\in G$ the sets
$\{x:gx\mathrel{F_n}x\}$ increase to $X$. So there is $n$ with $\mu(\{x:gx\mathrel{F_n}x\})\geq1-\varepsilon/2$ for all $g\in G_0$
({prf:ref}`prop-measure-properties`(4)). The relation $F_n$ preserves $\mu$ ({prf:ref}`prop-criteria-for-pmp-equivalence-relations`), so by
{prf:ref}`prop-finite-subrelations-and-transversals`(1) it has a Borel transversal $Z$. Let $z(x)$ be the point of $Z\cap[x]_{F_n}$. The map
$x\mapsto z(x)$ is Borel ({prf:ref}`def-selector`). Let $\widetilde{c}$ be the cocycle of $E$ that belongs to $c$
({prf:ref}`prop-relation-cocycle-of-a-free-action`), and let $d_0(x)=\widetilde{c}(x,z(x))$. If $x\mathrel{F_n}y$, then $z(x)=z(y)$ and

$$
d_0(x)\,d_0(y)^{-1}=\widetilde{c}(x,z(x))\,\widetilde{c}(z(x),y)=\widetilde{c}(x,y).
$$

Let $g_0,g_1,\dots$ and $h_0,h_1,\dots$ be sequences that run over $G$ and over $\Gamma$. For $m\in\mathbb{N}$ let $W_m$ be the set of the
points $x$ such that all $u,v\in[x]_{F_n}$ satisfy $d_0(u)\in\{h_0,\dots,h_m\}$ and $u\in\{g_0v,\dots,g_mv\}$. It is $F_n$-invariant. It is
a Borel set, because by {prf:ref}`thm-feldman-moore` the points of $[x]_{F_n}$ are the values at $x$ of a sequence of Borel maps. Since the
classes of $F_n$ are finite, the sets $W_m$ increase to $X$. So there is $m$ with $\mu(W_m)\geq1-\varepsilon/2$. Let $F$ be the relation
with $x\mathrel{F}y$ if and only if $x=y$, or $x\mathrel{F_n}y$ and $x,y\in W_m$. It is a finite Borel equivalence relation. Let
$K=\{e,g_0,\dots,g_m\}$, and let $d(x)=d_0(x)$ for $x\in W_m$ and $d(x)=e$ for $x\notin W_m$. Then $d$ has finitely many values.

Let $gx\mathrel{F}x$. If $gx=x$, then $g=e\in K$, and $c(e,x)=e=d(x)d(x)^{-1}$. Otherwise $x$ and $gx$ belong to $W_m$ and to the same class
of $F_n$. So $gx=g_ix$ for some $i\leq m$, and $g=g_i\in K$, because the action is free at $x$. Moreover
$d(gx)d(x)^{-1}=\widetilde{c}(gx,x)=c(g,x)$. This proves (a) and (b). For $g\in G_0$ the set $\{x:gx\mathrel{F}x\}$ contains
$\{x:gx\mathrel{F_n}x\}\cap W_m$, whose measure is at least $1-\varepsilon$.

(2) If $gx\mathrel{F}x$, then $r(gx)=r(x)$, and $c'(g,x)=d(gx)r(x)r(x)^{-1}d(x)^{-1}=c(g,x)$. The rest follows from (c).

(3) By {prf:ref}`prop-strict-cocycles`(2) it suffices to consider strict cocycles $c$ and $c_0$. Let $G_0\subseteq G$ be finite and
$\varepsilon>0$. We apply (1) to $c$, which gives $F$ and $d$, and to $c_0$, which gives $F'$ and $d'$. Let $b(x)=d(x)d'(x)^{-1}$. If
$gx\mathrel{F}x$ and $gx\mathrel{F'}x$, then

$$
\begin{aligned}
(b\cdot c_0)(g,x)&=d(gx)\,d'(gx)^{-1}\,d'(gx)\,d'(x)^{-1}\,d'(x)\,d(x)^{-1}\\
&=d(gx)\,d(x)^{-1}=c(g,x).
\end{aligned}
$$

So $\mu(\{x:(b\cdot c_0)(g,x)\neq c(g,x)\})\leq2\varepsilon$ for every $g\in G_0$. By the definition of the metric in
{prf:ref}`prop-space-of-cocycles` every neighbourhood of $c$ contains such a cocycle $b\cdot c_0$, if $G_0$ is large enough and
$\varepsilon$ is small enough. The coboundaries are the case in which $c_0$ is constant with the value $e$.
:::

The proposition applies to every free action, in the sense of {prf:ref}`def-pmp-actions`, whose orbit equivalence relation is hyperfinite on
an invariant Borel set of measure $1$: one removes a null set. The orbit equivalence relation of every action of a countable amenable group
is of this kind ({prf:ref}`thm-hyperfinite-almost-everywhere`(2)).

(sec-twisted-representations)=
## Twisted representations

In this subsection $L^2(\mu;H)$ is the Hilbert space of the classes of the strongly measurable functions $f\colon X\to H$ with
$\int\|f\|^2\,d\mu<\infty$ and with the inner product $\int\langle f(x),f'(x)\rangle\,d\mu(x)$ ({prf:ref}`def-bochner-lp`). We apply
{prf:ref}`thm-bochner-lp`, which is about real spaces, to $H$ with the real inner product $\operatorname{Re}\langle\cdot,\cdot\rangle$,
which defines the same norm. For complex functions item (5) of that theorem follows, for $p=2$, from the real case applied to the real and
the imaginary parts, since $\|f\|^2=\|\operatorname{Re}f\|^2+\|\operatorname{Im}f\|^2$ in $L^2(\nu)$ and in $L^2(\mu\otimes\nu)$. For a
measurable set $A\subseteq X$ and $v\in H$ let $1_A\otimes v$ be the function with the value $v$ on $A$ and the value $0$ on $X\setminus A$.
For a probability space $(Y,\nu)$ let $L^2_0(\nu)$ be the space of the functions in $L^2(\nu)$ with the integral $0$. Unitary
representations of $G$ and of $\Gamma$ are those of the discrete groups.

:::{prf:proposition} The Koopman representation of a skew product
:label: prop-twisted-representation-of-a-skew-product

Let $G$ act on a probability space $(X,\mu)$ by automorphisms, let $c$ be a cocycle with values in $\Gamma$, and let $\tau$ be a unitary
representation of $\Gamma$ on a Hilbert space $H$.

1. The equation

   $$
     (V_\tau(g)f)(x)=\tau(c(g,g^{-1}x))\,f(g^{-1}x),
   $$

   or, in other words, $(V_\tau(g)f)(gx)=\tau(c(g,x))f(x)$, for $g\in G$, $f\in L^2(\mu;H)$, and almost every $x\in X$, defines a unitary
   representation $V_\tau$ of $G$ on $L^2(\mu;H)$, the representation *twisted* by $c$ and $\tau$.
1. Let $c'=b\cdot c$ for a measurable map $b\colon X\to\Gamma$, and let $V'_\tau$ be the representation twisted by $c'$ and $\tau$. Then
   $(Wf)(x)=\tau(b(x))f(x)$ defines a unitary operator $W$ on $L^2(\mu;H)$ with $WV_\tau(g)=V'_\tau(g)W$ for every $g\in G$.
1. Let $c$ be strict, let $\Gamma$ act on a probability space $(Y,\nu)$ by automorphisms, and let $\kappa$ and $\kappa_0$ be the Koopman
   representation of $\Gamma$ on $L^2(\nu)$ and its restriction to $L^2_0(\nu)$. The isometric isomorphism $L^2(\mu\otimes\nu)\to
   L^2(\mu;L^2(\nu))$, $f\mapsto(x\mapsto f(x,\cdot))$, takes the Koopman representation of the skew product by $c$ to $V_\kappa$. In the
   orthogonal decomposition

   $$
     L^2(\mu\otimes\nu)=L^2(\mu)\oplus L^2(\mu;L^2_0(\nu)),
   $$

   where $L^2(\mu)$ stands for the functions of $x$ alone, both summands are invariant. On the first the Koopman representation of the skew
   product is that of the action on $X$, and on the second it is $V_{\kappa_0}$.
:::

:::{prf:proof}
(1) Let $f\colon X\to H$ be strongly measurable. For $g\in G$ and $h\in\Gamma$ the function $V_\tau(g)f$ is equal to $\tau(h)f(g^{-1}x)$ on
the set of the points $x$ with $c(g,g^{-1}x)=h$. These sets are measurable, and there are countably many of them. So $V_\tau(g)f$ is
measurable and has a separable range, because $f$ has one, and it is strongly measurable
({prf:ref}`thm-strongly-measurable-separable-range`). Since $g$ preserves $\mu$ and the operators $\tau(h)$ are unitary,
$\int\|V_\tau(g)f\|^2\,d\mu=\int\|f\|^2\,d\mu$. If $c(g,\cdot)$ or $f$ is changed on a null set, then $V_\tau(g)f$ changes only on a null
set. For $g,g'\in G$ and almost every $x$

$$
\begin{aligned}
(V_\tau(g)V_\tau(g')f)(gg'x)&=\tau(c(g,g'x))\,(V_\tau(g')f)(g'x)\\
&=\tau(c(g,g'x)\,c(g',x))\,f(x)=(V_\tau(gg')f)(gg'x).
\end{aligned}
$$

So $V_\tau(g)V_\tau(g')=V_\tau(gg')$, and $V_\tau(e)$ is the identity operator by {prf:ref}`prop-strict-cocycles`(1). Hence the operators
$V_\tau(g)$ are isometric and invertible, that is, unitary.

(2) As in (1) one sees that $W$ is a well-defined isometric operator, and it has the inverse $f\mapsto\tau(b(x)^{-1})f(x)$. For $g\in G$ and
almost every $x$

$$
\begin{aligned}
(WV_\tau(g)f)(gx)&=\tau(b(gx)\,c(g,x))f(x)\\
&=\tau(c'(g,x)\,b(x))f(x)=(V'_\tau(g)Wf)(gx).
\end{aligned}
$$

(3) The map is an isometric isomorphism by {prf:ref}`thm-bochner-lp`(5). Let $\pi$ be the Koopman representation of the skew product. For
$f\in L^2(\mu\otimes\nu)$, $g\in G$, and almost every $(x,y)$ we have

$$
(\pi(g)f)(x,y)=f(g^{-1}x,c(g^{-1},x)y)=f\bigl(g^{-1}x,c(g,g^{-1}x)^{-1}y\bigr)
$$

by {prf:ref}`prop-strict-cocycles`(1). As a function of $y$ this is $\kappa(c(g,g^{-1}x))f(g^{-1}x,\cdot)$, which proves the first claim.
The space $L^2(\nu)$ is the orthogonal sum of the constant functions and of $L^2_0(\nu)$, and both are invariant under $\kappa$
({prf:ref}`prop-rules-for-the-koopman-representation`(3)). So $L^2(\mu;L^2(\nu))$ is the orthogonal sum of the spaces of the functions with
values in the first and in the second summand. Both are invariant under $V_\kappa$. The first corresponds to the functions of $x$ alone, on
which $\kappa$ acts as the identity, so that $(\pi(g)f)(x)=f(g^{-1}x)$, and on the second $V_\kappa$ is $V_{\kappa_0}$.
:::

In $\ell^1(\Gamma)$ let $\delta_h$ be the function with the value $1$ at $h$ and the value $0$ elsewhere. The convolution
$(m*m')(h)=\sum_{k\in\Gamma}m(hk^{-1})m'(k)$ makes $\ell^1(\Gamma)$ a Banach algebra, in which $\delta_h*\delta_k=\delta_{hk}$. For
$m\in\ell^1(\Gamma)$ and a unitary representation $\tau$ of $\Gamma$ let $\tau(m)=\sum_hm(h)\tau(h)$, a series that converges in norm. Then
$\tau(m*m')=\tau(m)\tau(m')$ and $\|\tau(m)\|\leq\|m\|_1$. Let $\mathbb{C}[G]$ be the space of the functions $p\colon G\to\mathbb{C}$ that
vanish outside a finite set, and for a unitary representation $V$ of $G$ let $V(p)=\sum_gp(g)V(g)$.

:::{prf:proposition} Matrix coefficients and the values of the cocycle
:label: prop-matrix-coefficients-and-labels

Let $G$ act on a probability space $(X,\mu)$ by automorphisms, and let $c$ be a cocycle with values in $\Gamma$. For $p\in\mathbb{C}[G]$ and
measurable sets $A,B\subseteq X$ let $M_c(p;A,B)$ be the function on $\Gamma$ with

$$
M_c(p;A,B)(h)=\sum_{g\in G}p(g)\,\mu(\{x\in A:gx\in B,\ c(g,x)=h\})\qquad(h\in\Gamma).
$$

1. $M_c(p;A,B)$ belongs to $\ell^1(\Gamma)$, and its norm is at most $\sum_g|p(g)|\,\mu(A\cap g^{-1}B)\leq\|p\|_1$. For measurable sets
   $A',B'\subseteq X$

   $$
     \|M_c(p;A,B)-M_c(p;A',B')\|_1\leq\|p\|_1\bigl(\mu(A\mathbin{\triangle}A')+\mu(B\mathbin{\triangle}B')\bigr).
   $$
1. For a second cocycle $c'$ with values in $\Gamma$

   $$
     \|M_c(p;A,B)-M_{c'}(p;A,B)\|_1\leq2\sum_{g\in G}|p(g)|\,\mu(\{x:c(g,x)\neq c'(g,x)\}).
   $$

   So, for given $p$, $A$, and $B$, the map $c\mapsto M_c(p;A,B)$ from $Z^1(G,X;\Gamma)$ to $\ell^1(\Gamma)$ is continuous.
1. Let $\tau$ be a unitary representation of $\Gamma$ on $H$, and let $V_\tau$ be the representation twisted by $c$ and $\tau$. For $v,w\in
   H$

   $$
     \langle V_\tau(p)(1_A\otimes v),1_B\otimes w\rangle=\langle\tau(M_c(p;A,B))v,w\rangle.
   $$
1. In the situation of (3), for every $k\in\Gamma$

   $$
     \langle V_\tau(p)(1_A\otimes(v-\tau(k)v)),1_B\otimes w\rangle=\langle\tau(M_c(p;A,B)*(\delta_e-\delta_k))v,w\rangle,
   $$

   and the absolute value of this number is at most $\|M_c(p;A,B)*(\delta_e-\delta_k)\|_1\,\|v\|\,\|w\|$.
1. Let $\tau$ have no invariant vector except $0$, and let $\mathcal{D}$ be a family of measurable subsets of $X$ such that for every
   measurable set $A$ and every $\varepsilon>0$ there is $D\in\mathcal{D}$ with $\mu(A\mathbin{\triangle}D)<\varepsilon$. Then the vectors
   $1_D\otimes(v-\tau(k)v)$ with $D\in\mathcal{D}$, $v\in H$, and $k\in\Gamma$ span a dense subspace of $L^2(\mu;H)$.
:::

:::{prf:proof}
(1) For $g\in G$ the function $h\mapsto\mu(\{x\in A:gx\in B,\ c(g,x)=h\})$ has nonnegative values with the sum $\mu(A\cap g^{-1}B)$. This
gives the first statement. The set $\{x\in A:gx\in B\}$ changes by a set of measure at most
$\mu(A\mathbin{\triangle}A')+\mu(B\mathbin{\triangle}B')$ if $A$ and $B$ are replaced by $A'$ and $B'$, because $g$ preserves $\mu$. If a
set $C$ is replaced by $C'$, then the numbers $\mu(\{x\in C:c(g,x)=h\})$ change by at most $\mu(\{x\in C\mathbin{\triangle}C':c(g,x)=h\})$,
and the sum of these bounds over $h$ is $\mu(C\mathbin{\triangle}C')$.

(2) Let $D_g=\{x:c(g,x)\neq c'(g,x)\}$. For given $g$ the numbers $\mu(\{x\in A:gx\in B,\ c(g,x)=h\})$ and $\mu(\{x\in A:gx\in B,\
c'(g,x)=h\})$ differ at most by $\mu(\{x\in D_g:c(g,x)=h\})+\mu(\{x\in D_g:c'(g,x)=h\})$. The sum of these bounds over $h$ is $2\mu(D_g)$.
Since $p$ vanishes outside a finite set, the continuity follows from {prf:ref}`prop-space-of-cocycles`(1).

(3) Both sides are linear in $p$, so let $p$ be the function with $p(g)=1$ that vanishes elsewhere. Since $g$ preserves $\mu$,

$$
\begin{aligned}
\langle V_\tau(g)(1_A\otimes v),1_B\otimes w\rangle&=\int1_B(gx)\,1_A(x)\,\langle\tau(c(g,x))v,w\rangle\,d\mu(x)\\
&=\sum_{h\in\Gamma}\mu(\{x\in A:gx\in B,\ c(g,x)=h\})\,\langle\tau(h)v,w\rangle,
\end{aligned}
$$

and the last sum is $\langle\tau(M_c(p;A,B))v,w\rangle$.

(4) This is (3) for the vector $v-\tau(k)v=\tau(\delta_e-\delta_k)v$, together with
$\tau(m)\tau(\delta_e-\delta_k)=\tau(m*(\delta_e-\delta_k))$ and $\|\tau(m)\|\leq\|m\|_1$.

(5) Let $w\in H$ be orthogonal to all vectors $v-\tau(k)v$. Then $\langle v,w-\tau(k)^*w\rangle=0$ for all $v\in H$, so $\tau(k)^*w=w$, and
$\tau(k)w=w$ for every $k\in\Gamma$. By assumption $w=0$. So the vectors $v-\tau(k)v$ span a dense subspace $H'$ of $H$. The functions $1_D$
with $D\in\mathcal{D}$ span a dense subspace of $L^2(\mu)$, because the simple functions are dense and
$\|1_A-1_D\|_2^2=\mu(A\mathbin{\triangle}D)$. So the sums of functions $1_D\otimes u$ with $D\in\mathcal{D}$ and $u\in H$ are dense in
$L^2(\mu;H)$ ({prf:ref}`thm-bochner-lp`(2)). Since $\|1_D\otimes u-1_D\otimes u'\|\leq\|u-u'\|$, one may take $u\in H'$.
:::

Suppose that $\|M_c(p_n;A,B)*(\delta_e-\delta_k)\|_1\to0$ for all sets $A,B\in\mathcal{D}$ and all $k\in\Gamma$. Then $V_\tau(p_n)\to0$ in
the weak operator topology for every representation $\tau$ without invariant vectors except $0$ for which the operators $V_\tau(p_n)$ are
uniformly bounded. If the numbers $\|p_n\|_1$ are bounded, this holds for all these $\tau$ at once, and the condition concerns the action on
$X$ and the cocycle only.

(sec-isomorphisms-over-the-bases)=
## Isomorphisms that respect the bases

:::{prf:proposition} Isomorphisms of skew products over the bases
:label: prop-field-identity-for-conjugate-skew-products

Let $G$ act on two probability spaces $(X_1,\mu_1)$ and $(X_2,\mu_2)$ by automorphisms, and let $\alpha_1$ and $\alpha_2$ be cocycles of
automorphisms of the probability spaces $(Y_1,\nu_1)$ and $(Y_2,\nu_2)$ over these actions. Let $R\colon X_1\to X_2$ be a factor map of the
actions. For every $x\in X_1$ let $\Phi(x)\colon Y_1\to Y_2$ be a measure-preserving bijection such that the maps $(x,y)\mapsto\Phi(x)y$
from $X_1\times Y_1$ to $Y_2$ and $(x,y)\mapsto\Phi(x)^{-1}y$ from $X_1\times Y_2$ to $Y_1$ are measurable. Let $\Psi(x,y)=(Rx,\Phi(x)y)$.

1. The map $\Psi\colon X_1\times Y_1\to X_2\times Y_2$ is measure-preserving.
1. Suppose that there is a countable family of measurable subsets of $Y_2$ that separates the points of $Y_2$, for example that $Y_2$ is a
   standard Borel space. Then $\Psi$ is a factor map from the skew product by $\alpha_1$ to the skew product by $\alpha_2$ if and only if,
   for every $g\in G$ and almost every $x\in X_1$,

   $$
     \Phi(gx)\,\alpha_1(g,x)\,\Phi(x)^{-1}=\alpha_2(g,Rx)
   $$ (eq-field-identity)

   almost everywhere on $Y_2$.
1. Suppose that in (2) the map $R$ is an isomorphism modulo null sets of the two actions. Then $\Psi$ is an isomorphism modulo null sets of
   the two skew products if and only if {eq}`eq-field-identity` holds for every $g\in G$ and almost every $x\in X_1$.
1. For the skew products by strict cocycles $c_1$ and $c_2$ with values in countable groups $\Gamma_1$ and $\Gamma_2$ that act on
   $(Y_1,\nu_1)$ and $(Y_2,\nu_2)$ by automorphisms $\rho_1(h)$ and $\rho_2(h)$, equation {eq}`eq-field-identity` is

   $$
     \Phi(gx)\,\rho_1(c_1(g,x))\,\Phi(x)^{-1}=\rho_2(c_2(g,Rx)).
   $$
:::

:::{prf:proof}
(1) This is {prf:ref}`prop-skew-products`, applied to $\varphi=R$ and $\psi(x,y)=\Phi(x)y$.

(2) For $g\in G$ and $(x,y)\in X_1\times Y_1$ we have

$$
\begin{aligned}
\Psi(g(x,y))&=(R(gx),\Phi(gx)\alpha_1(g,x)y),\\
g\Psi(x,y)&=(gRx,\alpha_2(g,Rx)\Phi(x)y).
\end{aligned}
$$

The first coordinates agree for almost every $x$. The second coordinates are measurable functions of $(x,y)$ with values in $Y_2$. The set
of the points at which they agree is measurable, because they agree if and only if they belong to the same sets of a countable family that
separates the points of $Y_2$. So $\Psi$ is a factor map if and only if, for every $g\in G$, for almost every $x$ the equation
$\Phi(gx)\alpha_1(g,x)y=\alpha_2(g,Rx)\Phi(x)y$ holds for almost every $y\in Y_1$ ({prf:ref}`prop-null-sets-in-products`(1)). The map
$\Phi(x)$ and its inverse are measurable and preserve the measures, so they take null sets to null sets. With $y=\Phi(x)^{-1}y'$ the
condition on $y$ says that {eq}`eq-field-identity` holds at almost every $y'\in Y_2$.

(3) If $\Psi$ is an isomorphism modulo null sets, then it is a factor map, and {eq}`eq-field-identity` holds by (2). Conversely let
{eq}`eq-field-identity` hold, so that $\Psi$ is a factor map by (2). Let $R'\colon X_2\to X_1$ be a factor map with $R'Rx=x$ for almost
every $x\in X_1$ and $RR'x'=x'$ for almost every $x'\in X_2$. The map

$$
\Psi'(x',y')=(R'x',\Phi(R'x')^{-1}y')
$$

from $X_2\times Y_2$ to $X_1\times Y_1$ is measurable, and it preserves the measures by {prf:ref}`prop-skew-products`. For almost every
$x\in X_1$ and all $y\in Y_1$ we have $\Psi'(\Psi(x,y))=(R'Rx,\Phi(R'Rx)^{-1}\Phi(x)y)=(x,y)$. For almost every $x'\in X_2$ and all $y'\in
Y_2$ we have $\Psi(\Psi'(x',y'))=(RR'x',\Phi(R'x')\Phi(R'x')^{-1}y')=(x',y')$. Let $g\in G$. The preimages of null sets under $\Psi$,
$\Psi'$, and the action are null sets. So for almost every $q\in X_2\times Y_2$

$$
\Psi'(gq)=\Psi'(g\Psi(\Psi'(q)))=\Psi'(\Psi(g\Psi'(q)))=g\Psi'(q).
$$

Hence $\Psi'$ is a factor map, and $(\Psi,\Psi')$ is an isomorphism modulo null sets.

(4) This is the definition of the two cocycles of automorphisms.
:::

If the spaces are standard, then every isomorphism of two skew products that carries the one base to the other has the form
$\Psi(x,y)=(Rx,\Phi(x)y)$ almost everywhere; see {prf:ref}`prop-conjugacy-over-a-factor`. For a function $f\colon X\to\mathbb{Z}$,
automorphisms $T$ and $T'$ of $Y$, and $R=\mathrm{id}$ the equation says that $\Phi(Sx)\,T^{f(x)}=T'^{f(x)}\,\Phi(x)$. It holds, for
example, if $\Phi$ is constant and its value is an isomorphism from $T$ to $T'$, as in {prf:ref}`prop-factor-maps-of-skew-products`(2).

% history

Anzai studied ergodic skew products on the torus in 1951 {cite:p}`Anzai1951`. We have not seen his paper, and we follow the accounts of
Mackey and of Feldman and Moore, who refer to it. In Mackey's account the base is a rotation of the circle by an irrational angle, and the
fibre is the circle (pp. 196–197 of {cite}`Mackey1966`). Mackey described in 1966 the one-cocycles of an action with values in a group and
the relation of being cohomologous (pp. 192–193 of {cite}`Mackey1966`), the action on the product of the space with the group that a cocycle
defines (p. 194 of {cite}`Mackey1966`), and the correspondence between the cocycles of an action of $\mathbb{Z}$ and functions, which is
{prf:ref}`prop-cocycles-of-one-automorphism`(2) (p. 195 of {cite}`Mackey1966`). He presented Anzai's transformations as a special case of
his construction. In 1974 Meilijson considered the skew products $S\ltimes_fT$ over a Bernoulli shift $S$ and gave conditions on $f$ under
which $S\ltimes_fT$ is a Kolmogorov automorphism whenever $T$ is ergodic (pp. 266–267 of {cite}`Meilijson1974`).

Feldman and Moore treated countable equivalence relations in the place of actions in 1977. They showed that the invariance of a measure can
be read off the relation, and that every countable group which generates the relation gives the same notion (Corollary 1 to Proposition 2.2,
p. 294 of {cite}`FeldmanMoore1977`). The two sides of {eq}`eq-mass-transport` are the integrals of $k$ for the left and the right counting
measure of the relation, which they introduced (Theorem 2, p. 293 of {cite}`FeldmanMoore1977`). They defined cocycles of a relation (Section
5, pp. 304–305 of {cite}`FeldmanMoore1977`), remarked that every cocycle of a free action comes from its orbit equivalence relation (Section
7 of {cite}`FeldmanMoore1977`), and studied the relation on the product with the group that a cocycle defines (Section 8, pp. 315–316 of
{cite}`FeldmanMoore1977`). In the same year Parthasarathy and Schmidt gave the cocycles of an action with values in a locally compact
abelian group the topology of convergence in measure (p. 39 of {cite}`ParthasarathySchmidt1977`). For an ergodic action with a hyperfinite
orbit relation, which need not preserve the measure, they proved that the coboundaries are dense (Theorem 4.8, p. 47 of
{cite}`ParthasarathySchmidt1977`), and for one ergodic automorphism they concluded that the functions whose skew product with the group is
ergodic form a dense $G_\delta$ set (Remark 4.9, p. 47 of {cite}`ParthasarathySchmidt1977`). They refer to Schmidt's lectures on cocycles
{cite:p}`Schmidt1977`, which we have not seen.

The proof of {prf:ref}`prop-small-complete-sections` follows the leftmost branch of the tree of the initial segments of the points of a
class. This device occurs in a paper of Slaman and Steel of 1988 on functions on the Turing degrees (Section 3, Lemma 1, pp. 49–50 of
{cite}`SlamanSteel1988`). The survey of Cornfeld and Sinai says that cohomologous cocycles of an automorphism give isomorphic skew products
(p. 24 of {cite}`CornfeldSinai1989`). Danilenko compared in 1998 the cocycles of an ergodic equivalence relation with values in locally
compact second countable groups, by means of the automorphisms of the relation that preserve their cohomology classes (pp. 125–126 of
{cite}`Danilenko1998`).

Kechris's book of 2010 develops the subject for actions of countable groups and values in Polish groups. The rules in
{prf:ref}`prop-strict-cocycles` (pp. 129–130 of {cite}`Kechris2010`), the cocycles of free actions (pp. 132–133 of {cite}`Kechris2010`), and
the Polish space of cocycles (p. 148 of {cite}`Kechris2010`) are found there. It credits to Parthasarathy and Schmidt the theorem that every
cohomology class is dense if the relation is hyperfinite (Corollary 26.3, p. 154 of {cite}`Kechris2010`), which contains
{prf:ref}`prop-approximation-by-coboundaries`(3). It describes the skew products by cocycles with values in the automorphism group of the
fibre together with a theorem of Rokhlin, by which every ergodic extension of an action on a standard probability space has this form up to
isomorphism (p. 69 of {cite}`Kechris2010`).

Lemańczyk and Parreau, who call a measurable map into the automorphisms of the fibre a Rokhlin cocycle, wrote in 2012 that a systematic
study of the properties that pass from the base to skew products with an abelian group acting on the fibre was begun by Rudolph (pp. 763–764
of {cite}`LemanczykParreau2012`). They decompose the spectral type of such a skew product along the characters of the group (Section 4.1, p.
773 of {cite}`LemanczykParreau2012`), as in {prf:ref}`prop-twisted-representation-of-a-skew-product`. They also give a necessary and
sufficient condition for its ergodicity in terms of the characters $\chi$ for which $\chi\circ f$ is a coboundary, a result that they credit
to an earlier paper (Proposition 4, p. 775 of {cite}`LemanczykParreau2012`).

Two preprints of Lupini, which have not been refereed, use the results of this page. The approximation on finite subrelations in
{prf:ref}`prop-approximation-by-coboundaries`(1), the equal division of transversals in
{prf:ref}`prop-finite-subrelations-and-transversals`(4), {prf:ref}`prop-matrix-coefficients-and-labels`, and the equation in
{prf:ref}`prop-field-identity-for-conjugate-skew-products`(4) occur in his study of the conjugacy of mixing actions (Section 3 of
{cite}`LupiniMixingActions2026`). In his construction of Kolmogorov automorphisms he uses the ergodicity of a counting extension to prove
that skew products are ergodic (Section 4 of {cite}`LupiniKolmogorov2026`) and to recover the automorphism in the fibre (Section 7 of
{cite}`LupiniKolmogorov2026`). We have not found {prf:ref}`thm-ergodicity-from-the-counting-extension` in this generality in the works that
we have read.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. Mathlib has the theorem that a map
$(x,y)\mapsto(\varphi(x),\psi(x,y))$ between products preserves the product measures if $\varphi$ and almost all maps $\psi(x,\cdot)$
preserve the measures, in `Mathlib/MeasureTheory/Measure/Prod.lean` (by Floris van Doorn). The cocycle of a function over a single map, for
natural exponents, is defined in `TauCeti/Dynamics/Cocycle/Basic.lean` (by the Tau Ceti contributors), with the cocycle identity. Cocycles
of group actions, the counting extension, equivalence relations that preserve a measure, and the twisted representations have no links.
