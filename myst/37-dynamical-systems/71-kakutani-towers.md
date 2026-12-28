(sec-kakutani-towers)=
# Kakutani towers

A Kakutani tower over a map of a space is a larger system, in which a column of finitely many levels stands above every point of the space.
A point climbs through its column one level at a time, and from the top of the column above $y$ it goes to the bottom of the column above
the image of $y$ under the map. For example, let the map be a cyclic permutation of three points, and let the columns have the heights $1$,
$2$, and $4$. Then the tower has seven points, and they are permuted cyclically. If the map $S$ preserves a measure, then the tower has an
invariant measure as well, which is the given measure on each level, and its total mass is the integral of the height. The construction
reverses the passage from a map to the map that it induces on a set: the tower map induces $S$ on the lowest level, and a map $T$ can be
recovered, under conditions that are given below, from the map that it induces on a set $A$ and from the return times to $A$.

This page contains, as its main results, the theorem that the tower map preserves the measure of the tower if and only if $S$ preserves the
given measure ({prf:ref}`thm-invariant-measures-of-kakutani-towers`); the theorem that the tower map is nonsingular, conservative,
quasi-ergodic, or ergodic if and only if $S$ is ({prf:ref}`thm-ergodicity-of-kakutani-towers`); the theorem that a conservative map which
preserves a measure is a factor of the tower over the map that it induces on a set visited by almost every orbit
({prf:ref}`thm-tower-over-the-induced-map`), with the case of finite measures
({prf:ref}`cor-tower-over-the-induced-map-for-finite-measures`); the theorem that it is isomorphic to this tower if it is bijective with a
measurable inverse ({prf:ref}`thm-bijective-maps-as-kakutani-towers`), with the case of finite measures
({prf:ref}`cor-bijective-maps-as-kakutani-towers-for-finite-measures`) and that of ergodic maps that preserve a finite measure
({prf:ref}`cor-ergodic-maps-as-kakutani-towers`); and the theorem that a bijective, conservative, and ergodic map $T$ with a measurable
inverse is a tower over $S$ if and only if $S$ is induced by $T$, up to isomorphism ({prf:ref}`thm-kakutani-towers-and-induced-maps`), with
the statement that Kakutani equivalence is an equivalence relation ({prf:ref}`prop-kakutani-equivalence-is-an-equivalence-relation`) and its
description by towers over one map ({prf:ref}`cor-kakutani-equivalence-and-towers`).

It also contains the definition of Kakutani towers ({prf:ref}`def-kakutani-tower`); their total mass
({prf:ref}`prop-mass-of-a-kakutani-tower`); the preimages under the tower map ({prf:ref}`prop-preimages-under-tower-maps`) and its iterates
({prf:ref}`prop-iterates-of-tower-maps`); the return to the base ({prf:ref}`cor-return-to-the-base-of-a-tower`); the invariant probability
measure of a tower of finite mass ({prf:ref}`cor-normalised-measure-of-a-kakutani-tower`); the representation of a bijective, conservative,
and aperiodic map that preserves a measure and has a measurable inverse, on a countably separated space, by a tower all of whose heights are
at least a given number ({prf:ref}`cor-kakutani-towers-with-large-heights`); the definition of Kakutani equivalence
({prf:ref}`def-kakutani-equivalence`); and examples ({prf:ref}`ex-kakutani-towers`).

**Conventions.** The conventions are those of [](#sec-factors-and-isomorphisms-of-measure-preserving-maps) and
[](#sec-return-times-and-induced-maps). In particular $\mathbb{N}=\{0,1,2,\dots\}$, measure spaces satisfy no condition of finiteness, a set
is conull if its complement is a null set, $\tau_A(x)$ is the return time of a point $x$ to a set $A$ under a map $T$, and
$T_A\colon X\to X$ is the induced map, which fixes the points with $\tau_A(x)=\infty$ ({prf:ref}`def-return-time-and-induced-map`). A
measurable subset $A$ of a measure space $(X,\mathcal{A},\mu)$ carries the subspace measure $\mu_A$, that is, the restriction of $\mu$ to
the measurable subsets of $A$ ({prf:ref}`prop-subspace-measure`(1)). The set $\{1,2,\dots\}$ carries the $\sigma$-algebra of all its
subsets.

(sec-kakutani-tower-over-a-map)=
## The tower over a map

:::{prf:definition} Kakutani tower
:label: def-kakutani-tower

Let $S\colon Y\to Y$ be a measurable map of the measure space $(Y,\mathcal{B},\nu)$, and let $h\colon Y\to\{1,2,\dots\}$ be a measurable
function. Let

$$
Y_h=\{(y,k)\in Y\times\mathbb{N}:k<h(y)\},
$$

and for $E\subseteq Y_h$ and $k\in\mathbb{N}$ let $E_k=\{y\in Y:(y,k)\in E\}$. A set $E\subseteq Y_h$ is *measurable* if $E_k\in\mathcal{B}$
for every $k\in\mathbb{N}$, and then

$$
\nu_h(E)=\sum_{k\geq0}\nu(E_k).
$$

The *tower map* $S_h\colon Y_h\to Y_h$ is given by

$$
S_h(y,k)=(y,k+1)\quad\text{if }k+1<h(y),\qquad S_h(y,k)=(S(y),0)\quad\text{if }k+1=h(y).
$$

The space $Y_h$ with the measure $\nu_h$ and the map $S_h$ is the *Kakutani tower* over $S$ with the *height function* $h$. The set
$Y\times\{0\}$ is the *base* of the tower, and $\{(y,k):h(y)>k\}$ is its *level* with the number $k\in\mathbb{N}$.
:::

The operation $E\mapsto E_k$ commutes with countable unions, and $(Y_h\setminus E)_k=\{h>k\}\setminus E_k$. So the measurable subsets of
$Y_h$ form a $\sigma$-algebra, and $\nu_h$ is countably additive. The set $Y_h$ is a measurable subset of $Y\times\mathbb{N}$, and $\nu_h$
is the restriction of the product of $\nu$ and the counting measure on $\mathbb{N}$: for a measurable set $E\subseteq Y\times\mathbb{N}$ the
product measure is the integral of the number of the integers $k$ with $(y,k)\in E$ ({prf:ref}`def-product-measure`).

Kakutani towers have to be distinguished from Rokhlin towers ({prf:ref}`def-rokhlin-tower`): a Rokhlin tower is a finite sequence of
disjoint preimages of one set under a map of a given space, so that its columns have the same height and its levels need not cover the
space, while a Kakutani tower is a new space, the union of its levels, and the heights of its columns can vary from point to point.

:::{prf:proposition} Total mass of a tower
:label: prop-mass-of-a-kakutani-tower

In the situation of {prf:ref}`def-kakutani-tower`, $\nu_h(Y_h)=\int h\,d\nu$.
:::

:::{prf:proof}
The function $h$ is the sum of the functions $1_{\{h>k\}}$ with $k\in\mathbb{N}$, and $(Y_h)_k=\{h>k\}$. So
$\int h\,d\nu=\sum_{k\geq0}\nu(\{h>k\})=\nu_h(Y_h)$ by {prf:ref}`prop-integral-of-nonnegative-functions`(2).
:::

:::{prf:proposition} Preimages under the tower map
:label: prop-preimages-under-tower-maps

In the situation of {prf:ref}`def-kakutani-tower`, for every $E\subseteq Y_h$ and every $k\in\mathbb{N}$

$$
\big(S_h^{-1}(E)\big)_k=E_{k+1}\cup\big(\{h=k+1\}\cap S^{-1}(E_0)\big).
$$

In particular $S_h$ is measurable.
:::

:::{prf:proof}
Let $y\in Y$. If $h(y)>k+1$, then $S_h(y,k)=(y,k+1)$ is in $E$ if and only if $y\in E_{k+1}$. If $h(y)=k+1$, then $S_h(y,k)=(S(y),0)$ is in
$E$ if and only if $S(y)\in E_0$. If $h(y)\leq k$, then $(y,k)\notin Y_h$. The set $E_{k+1}$ is contained in $\{h>k+1\}$, and so the formula
holds. If $E$ is measurable, then so are the sets on the right.
:::

The two sets on the right-hand side are disjoint, because $E_{k+1}\subseteq\{h>k+1\}$.

The tower map takes $\{(y,k):k+1<h(y)\}$ bijectively onto the complement of the base, and it takes the highest point above $y$ to
$(S(y),0)$. So $S_h$ is injective if and only if $S$ is, and surjective if and only if $S$ is. If $S$ is bijective and $S^{-1}$ is
measurable, then $S_h^{-1}$ is measurable as well, because $(S_h(E))_{k+1}=E_k\cap\{h>k+1\}$ and
$(S_h(E))_0=S\big(\bigcup_{k\geq0}(E_k\cap\{h=k+1\})\big)$ for $E\subseteq Y_h$ and $k\in\mathbb{N}$.

:::{prf:proposition} Iterates of the tower map
:label: prop-iterates-of-tower-maps

In the situation of {prf:ref}`def-kakutani-tower`, let $h_j(y)=\sum_{i=0}^{j-1}h(S^i(y))$ for $y\in Y$ and $j\in\mathbb{N}$. Let
$(y,k)\in Y_h$ and $n\in\mathbb{N}$. There is exactly one $j\in\mathbb{N}$ with $h_j(y)\leq k+n<h_{j+1}(y)$, and

$$
S_h^n(y,k)=\big(S^j(y),\,k+n-h_j(y)\big).
$$
:::

:::{prf:proof}
We have $h_0(y)=0$ and $h_{j+1}(y)-h_j(y)=h(S^j(y))\geq1$. So the numbers $h_j(y)$ increase strictly from $0$ to $\infty$, and for every
$m\in\mathbb{N}$ there is exactly one $j$ with $h_j(y)\leq m<h_{j+1}(y)$. The formula is proved by induction on $n$. For $n=0$ we have
$j=0$, since $k<h(y)=h_1(y)$. Let it hold for $n$, let $m=k+n$, and let $j$ belong to $m$. The height above $S^j(y)$ is $h_{j+1}(y)-h_j(y)$.
If $m+1<h_{j+1}(y)$, then $S_h$ moves the point $(S^j(y),m-h_j(y))$ to $(S^j(y),m+1-h_j(y))$, and $j$ belongs to $m+1$ as well. If
$m+1=h_{j+1}(y)$, then $S_h$ moves it to $(S^{j+1}(y),0)$, and $j+1$ belongs to $m+1$.
:::

:::{prf:corollary} Return to the base
:label: cor-return-to-the-base-of-a-tower

In the situation of {prf:ref}`def-kakutani-tower`, let $y\in Y$. Then $S_h^n(y,0)=(y,n)$ for $0\leq n<h(y)$, and $S_h^{h(y)}(y,0)=(S(y),0)$.
So the return time of the point $(y,0)$ to the base under $S_h$ is $h(y)$, and the map induced by $S_h$ on the base takes $(y,0)$ to
$(S(y),0)$.
:::

:::{prf:proof}
The two equations are {prf:ref}`prop-iterates-of-tower-maps` for $k=0$, with $j=0$ and with $n=h(y)=h_1(y)$ and $j=1$. The point $(y,n)$ is
not in the base for $1\leq n<h(y)$, and $(S(y),0)$ is.
:::

The map $y\mapsto(y,0)$ is a bijection from $Y$ onto the base, it takes $\nu$ to the restriction of $\nu_h$ to the base, and by the
corollary it takes $S$ to the restriction of the induced map. So $S$ can be recovered from the tower.

(sec-kakutani-towers-invariant-measures)=
## Invariant measures and ergodicity

The tower map and the map $S$ share the properties that ergodic theory studies first: they preserve their measures, are conservative, or are
ergodic at the same time.

:::{prf:theorem} Invariant measures of towers
:label: thm-invariant-measures-of-kakutani-towers

In the situation of {prf:ref}`def-kakutani-tower`, the tower map $S_h$ preserves $\nu_h$ if and only if $S$ preserves $\nu$.
:::

:::{prf:proof}
Let $E\subseteq Y_h$ be measurable. The sets $\{h=k+1\}$ with $k\in\mathbb{N}$ form a partition of $Y$, and $E_{k+1}$ does not meet
$\{h=k+1\}$, since $E_{k+1}\subseteq\{h>k+1\}$. So by {prf:ref}`prop-preimages-under-tower-maps`

$$
\begin{aligned}
\nu_h(S_h^{-1}(E))&=\sum_{k\geq0}\nu(E_{k+1})+\sum_{k\geq0}\nu\big(\{h=k+1\}\cap S^{-1}(E_0)\big)\\
&=\sum_{k\geq1}\nu(E_k)+\nu(S^{-1}(E_0)).
\end{aligned}
$$

If $S$ preserves $\nu$, then this is $\nu_h(E)$. Conversely let $S_h$ preserve $\nu_h$, and let $B\in\mathcal{B}$. For $E=B\times\{0\}$ the
formula says that $\nu(B)=\nu_h(E)=\nu_h(S_h^{-1}(E))=\nu(S^{-1}(B))$.
:::

:::{prf:corollary} Invariant probability measure of a tower
:label: cor-normalised-measure-of-a-kakutani-tower

In the situation of {prf:ref}`def-kakutani-tower`, let $S$ preserve $\nu$, and let $0<\int h\,d\nu<\infty$. Then

$$
\widehat\nu_h=\Big(\int h\,d\nu\Big)^{-1}\nu_h
$$

is a probability measure that is invariant under $S_h$. It does not change if $\nu$ is replaced by $c\nu$ with $0<c<\infty$.
:::

:::{prf:proof}
The total mass is $1$ by {prf:ref}`prop-mass-of-a-kakutani-tower`, and the measure is invariant by
{prf:ref}`thm-invariant-measures-of-kakutani-towers` and {prf:ref}`prop-rules-for-measure-preserving-maps`(6). We have $(c\nu)_h=c\,\nu_h$
and $\int h\,d(c\nu)=c\int h\,d\nu$.
:::

Since $h\geq1$, the condition $\int h\,d\nu<\infty$ implies that $\nu$ is finite. If $\nu$ is finite and $\int h\,d\nu=\infty$, then the
tower is a system with an infinite measure over a system with a finite one.

:::{prf:theorem} Ergodicity of towers
:label: thm-ergodicity-of-kakutani-towers

In the situation of {prf:ref}`def-kakutani-tower`, the following hold.

1. The map $S_h$ is nonsingular for $\nu_h$ if and only if $S$ is nonsingular for $\nu$.
1. The map $S_h$ is conservative for $\nu_h$ if and only if $S$ is conservative for $\nu$.
1. The map $S_h$ is quasi-ergodic for $\nu_h$ if and only if $S$ is quasi-ergodic for $\nu$.
1. The map $S_h$ is ergodic for $\nu_h$ if and only if $S$ is ergodic for $\nu$.
:::

:::{prf:proof}
(1) A measurable set $N\subseteq Y_h$ is a null set if and only if all the sets $N_k$ are null sets. If $S$ is nonsingular and $N$ is a null
set, then all the sets in {prf:ref}`prop-preimages-under-tower-maps` for $E=N$ are null sets, and so is $S_h^{-1}(N)$. Conversely let $S_h$
be nonsingular, and let $B\in\mathcal{B}$ be a null set. For $E=B\times\{0\}$ the proposition says that the set $S^{-1}(B)$ is the union of
the null sets $(S_h^{-1}(E))_k$ with $k\in\mathbb{N}$.

(2) Let $S$ be conservative, and let $E\subseteq Y_h$ be measurable with $\nu_h(E)>0$. Then $\nu(E_k)>0$ for some $k$, and there are
$y\in E_k$ and $j\geq1$ with $S^j(y)\in E_k$. By {prf:ref}`prop-iterates-of-tower-maps` for $n=h_j(y)\geq1$ we have
$S_h^n(y,k)=(S^j(y),k)\in E$, because $k<h(S^j(y))$. With (1) it follows that $S_h$ is conservative. Conversely let $S_h$ be conservative,
and let $B\in\mathcal{B}$ with $\nu(B)>0$. There are $y\in B$ and $n\geq1$ with $S_h^n(y,0)\in B\times\{0\}$. By the same proposition
$S_h^n(y,0)=(S^j(y),0)$ with $h_j(y)=n\geq1$. So $j\geq1$ and $S^j(y)\in B$. Since $S$ is nonsingular by (1), it is conservative.

(3) By (1) we can assume that both maps are nonsingular. Let $E\subseteq Y_h$ be measurable. By the definition of $S_h$ the equation
$S_h^{-1}(E)=E$ says that for every $y\in Y$ the points $(y,0),\dots,(y,h(y)-1)$ are all in $E$ or all outside $E$, and that the last one is
in $E$ if and only if $(S(y),0)$ is. So the sets $E$ with $S_h^{-1}(E)=E$ are the sets

$$
\widetilde F=\{(y,k)\in Y_h:y\in F\}\qquad\text{with }F\in\mathcal{B},\ S^{-1}(F)=F .
$$

We have $\nu_h(\widetilde F)=\sum_{k\geq0}\nu(F\cap\{h>k\})$, and the first term is $\nu(F)$. So $\widetilde F$ is a null set if and only if
$F$ is, and the same holds for $Y_h\setminus\widetilde F$ and $Y\setminus F$. The claim follows with
{prf:ref}`thm-ergodicity-and-invariant-sets`(1). (4) follows from (3) and {prf:ref}`thm-invariant-measures-of-kakutani-towers`.
:::

(sec-tower-over-an-induced-map)=
## The tower over an induced map

Let $T\colon X\to X$ be a measurable map, and let $A\in\mathcal{A}$. We take for $S$ the restriction of the induced map $T_A$ to $A$ and for
the height the return time to $A$. The point $(x,k)$ of the tower then stands for the point $T^k(x)$ that the orbit of $x\in A$ reaches
after $k$ steps, before it returns to $A$.

:::{prf:theorem} The tower over the induced map
:label: thm-tower-over-the-induced-map

Let $T\colon X\to X$ be conservative for the measure $\mu$ on $X$ and preserve $\mu$. Let $A\in\mathcal{A}$, and suppose that for almost
every $x\in X$ there is $n\in\mathbb{N}$ with $T^n(x)\in A$. Let $S\colon A\to A$ be the restriction of $T_A$, let $h(x)=\tau_A(x)$ for the
points $x\in A$ with $\tau_A(x)<\infty$, and let $h(x)=1$ for the other points of $A$. Then $S$ preserves $\mu_A$, and

$$
\pi\colon A_h\to X,\qquad\pi(x,k)=T^k(x),
$$

is a factor map from the tower map $S_h$, for the measure $(\mu_A)_h$, to $T$, for the measure $\mu$.
:::

:::{prf:proof}
By {prf:ref}`prop-measurability-of-return-times` the maps $S$ and $h$ are measurable. By {prf:ref}`thm-induced-maps-of-conservative-maps`
the set $N=\{x\in A:\tau_A(x)=\infty\}$ is a null set, and $S$ preserves $\mu_A$. For $E\in\mathcal{A}$ and $k\in\mathbb{N}$ we have
$(\pi^{-1}(E))_k=\{x\in A:h(x)>k,\ T^k(x)\in E\}$. These sets are measurable, and so is $\pi$. Since $h=\tau_A$ on $A\setminus N$,

$$
(\mu_A)_h(\pi^{-1}(E))=\sum_{k\geq0}\mu\big(\{x\in A:\tau_A(x)>k,\ T^k(x)\in E\}\big)=\mu(E),
$$

where the second equation is {prf:ref}`thm-measure-from-the-levels-over-a-set`, in which $V$ is a conull set.

Let $(x,k)\in A_h$. If $k+1<h(x)$, then $\pi(S_h(x,k))=T^{k+1}(x)=T(\pi(x,k))$. If $k+1=h(x)$ and $x\notin N$, then $k+1=\tau_A(x)$, and
$\pi(S_h(x,k))=T_A(x)=T^{k+1}(x)=T(\pi(x,k))$. The remaining points are those of $N\times\{0\}$, and they form a null set.
:::

In particular $\int h\,d\mu_A=\mu(X)$, which is contained in {prf:ref}`thm-measure-from-the-levels-over-a-set` as well. The condition on the
orbits cannot be omitted, since $\pi(z)$ lies in $\bigcup_{n\geq0}T^{-n}(A)$ for almost every point $z$ of the tower. The theorem can fail
for maps that are not conservative: for the map $x\mapsto x+1$ of $\mathbb{Z}$ with counting measure and $A=\mathbb{N}$ all return times are
$1$, and the tower is the map $x\mapsto x+1$ of $\mathbb{N}$, which does not preserve counting measure.

:::{prf:corollary} The tower over the induced map for finite measures
:label: cor-tower-over-the-induced-map-for-finite-measures

Let $T\colon X\to X$ preserve the finite measure $\mu$, and let $A\in\mathcal{A}$ with $\mu\big(\bigcup_{n\geq0}T^{-n}(A)\big)=\mu(X)$. With
$S$, $h$, and $\pi$ as in {prf:ref}`thm-tower-over-the-induced-map`, $\pi$ is a factor map from $S_h$, for the measure $(\mu_A)_h$, to $T$,
for the measure $\mu$, and the tower has the total mass $(\mu_A)_h(A_h)=\mu(X)$. If $\mu(X)>0$, then $\pi$ is also a factor map from $S_h$
to $T$ for the invariant probability measures $\widehat{(\mu_A)}_h$ and $\mu(X)^{-1}\mu$.
:::

:::{prf:proof}
The map $T$ is conservative by {prf:ref}`thm-finite-invariant-measures-are-conservative`(2), and since $\mu$ is finite, the condition on $A$
says that almost every orbit visits $A$. So {prf:ref}`thm-tower-over-the-induced-map` applies. A measure-preserving map leaves the total
mass unchanged, and so $\int h\,d\mu_A=(\mu_A)_h(A_h)=\mu(X)$. The last claim follows with {prf:ref}`prop-rules-for-factor-maps`(2) for
$c=\mu(X)^{-1}$.
:::

By {prf:ref}`cor-normalised-measure-of-a-kakutani-tower` the measure $\widehat{(\mu_A)}_h$ is also the normalised measure of the tower over
the probability space $A$ with the measure $\mu(A)^{-1}\mu_A$. The condition on $A$ holds if $T$ is ergodic for $\mu$ and $\mu(A)>0$
({prf:ref}`thm-orbits-of-ergodic-maps`).

:::{prf:theorem} Bijective maps as Kakutani towers
:label: thm-bijective-maps-as-kakutani-towers

Let $T\colon X\to X$ be bijective, let $T^{-1}$ be measurable, and let $T$ be conservative for the measure $\mu$ on $X$ and preserve $\mu$.
Let $A\in\mathcal{A}$, and suppose that for almost every $x\in X$ there is $n\in\mathbb{Z}$ with $T^n(x)\in A$. Let $S$, $h$, and $\pi$ be
as in {prf:ref}`thm-tower-over-the-induced-map`. Then there are a conull set $Z_0\subseteq A_h$ and a conull set $X_0\in\mathcal{A}$ such
that $\pi$ restricts to an isomorphism modulo null sets $Z_0\to X_0$ from $S_h$ to $T$. Its inverse takes a point $x\in X_0$ to
$(T^{-k}(x),k)$, where $k$ is the least number in $\mathbb{N}$ with $T^{-k}(x)\in A$.
:::

:::{prf:proof}
By {prf:ref}`prop-visits-in-both-directions-of-time` for almost every $x\in X$ there is $n\in\mathbb{N}$ with $T^n(x)\in A$. So
{prf:ref}`thm-tower-over-the-induced-map` applies to $T$ and $A$. Let $A_0$ be the set of the points of $A$ that return to $A$ infinitely
often. It is measurable, and $\mu(A\setminus A_0)=0$ by {prf:ref}`thm-poincare-recurrence`(1).

We have $\tau_A(x)<\infty$ and $T_A(x)\in A_0$ for every $x\in A_0$. Hence $Z_0=\{(x,k)\in A_h:x\in A_0\}$ satisfies
$S_h(Z_0)\subseteq Z_0$, and the proof of {prf:ref}`thm-tower-over-the-induced-map` shows that $\pi(S_h(z))=T(\pi(z))$ for every $z\in Z_0$.
The complement of $Z_0$ is a null set.

Let $(y,k)\in Z_0$ and $x=\pi(y,k)=T^k(y)$. Then $T^{-k}(x)=y\in A$, and $T^{-i}(x)=T^{k-i}(y)\notin A$ for $0\leq i<k$, because
$1\leq k-i<\tau_A(y)$. So $k$ is the least number in $\mathbb{N}$ with $T^{-k}(x)\in A$. Hence $\pi$ is injective on $Z_0$, and its inverse
on $X_0=\pi(Z_0)$ is as claimed.

If $E\subseteq Z_0$ is measurable, then so is $\pi(E)=\bigcup_{k\geq0}T^k(E_k)$, because $T^{-1}$ is measurable. In particular
$X_0\in\mathcal{A}$, and the inverse map $X_0\to Z_0$ is measurable. The set $\pi^{-1}(X\setminus X_0)$ does not meet $Z_0$, so it is a null
set, and since $\pi$ is measure-preserving, $\mu(X\setminus X_0)=0$. We have $T(X_0)=\pi(S_h(Z_0))\subseteq X_0$. Finally, for a measurable
set $B\subseteq X_0$ the set $Z_0\cap\pi^{-1}(B)$ has the measure $(\mu_A)_h(\pi^{-1}(B))=\mu(B)$.
:::

A set $A\in\mathcal{A}$ that meets the orbit $\{T^n(x):n\in\mathbb{Z}\}$ of almost every point $x$ is also called a complete section of $T$.
So the theorem says that $T$ is isomorphic to the tower over the map that it induces on an arbitrary complete section. If $T$ is not
bijective, then the tower over the induced map can be a proper extension of $T$ ({prf:ref}`ex-kakutani-towers`(3)).

:::{prf:corollary} Bijective maps and finite measures
:label: cor-bijective-maps-as-kakutani-towers-for-finite-measures

Let $T\colon X\to X$ be bijective, let $T^{-1}$ be measurable, and let $T$ preserve the finite measure $\mu$. Let $A\in\mathcal{A}$, and
suppose that for almost every $x\in X$ there is $n\in\mathbb{Z}$ with $T^n(x)\in A$. Let $S$, $h$, and $\pi$ be as in
{prf:ref}`thm-tower-over-the-induced-map`. Then $\pi$ restricts to an isomorphism modulo null sets from $S_h$, for the measure $(\mu_A)_h$,
to $T$, for the measure $\mu$, and its inverse takes a point $x$ to $(T^{-k}(x),k)$, where $k$ is the least number in $\mathbb{N}$ with
$T^{-k}(x)\in A$.
:::

:::{prf:proof}
The map $T$ is conservative by {prf:ref}`thm-finite-invariant-measures-are-conservative`(2), and
{prf:ref}`thm-bijective-maps-as-kakutani-towers` applies.
:::

:::{prf:corollary} Ergodic maps as Kakutani towers
:label: cor-ergodic-maps-as-kakutani-towers

Let $T\colon X\to X$ be bijective, let $T^{-1}$ be measurable, and let $T$ be ergodic for the finite measure $\mu$. Let $A\in\mathcal{A}$
with $\mu(A)>0$, and let $S$ and $h$ be as in {prf:ref}`thm-tower-over-the-induced-map`. Then $T$ is isomorphic modulo null sets to the
Kakutani tower over $S$ with the height function $h$, for the measure $(\mu_A)_h$.
:::

:::{prf:proof}
By {prf:ref}`thm-orbits-of-ergodic-maps` almost every orbit visits $A$, and
{prf:ref}`cor-bijective-maps-as-kakutani-towers-for-finite-measures` applies.
:::

If $\mu$ is infinite and $T$ is conservative and ergodic for $\mu$, then the same conclusion holds, by {prf:ref}`thm-orbits-of-ergodic-maps`
and {prf:ref}`thm-bijective-maps-as-kakutani-towers`. In both cases $S$ is ergodic for $\mu_A$
({prf:ref}`thm-ergodicity-of-induced-maps`(1)), and $\int h\,d\mu_A=\mu(X)$. If $\mu$ is infinite and $\sigma$-finite, one can choose $A$
with $0<\mu(A)<\infty$. So a conservative and ergodic map with such a measure, bijective and with a measurable inverse, is a tower over an
ergodic map that preserves a finite measure, with a height function that is not integrable.

:::{prf:corollary} Towers with large heights
:label: cor-kakutani-towers-with-large-heights

Let $(X,\mathcal{A})$ be a countably separated measurable space, let $T\colon X\to X$ be bijective, let $T^{-1}$ be measurable, let $T$ be
conservative and aperiodic for the measure $\mu$ on $X$ and preserve $\mu$, and let $N\geq1$ be an integer. Then $T$ is isomorphic modulo
null sets to a Kakutani tower all of whose heights are at least $N$.
:::

:::{prf:proof}
By {prf:ref}`thm-separated-sets-visited-by-almost-every-orbit` there is a set $C\in\mathcal{A}$ with $C\cap T^{-j}(C)=\varnothing$ for
$1\leq j<N$ which almost every orbit visits infinitely often, because $T$ is aperiodic. Let $A$ be the set of the points of $C$ that return
to $C$ infinitely often. Every visit to $C$ of an orbit that visits $C$ infinitely often is a visit to $A$. So almost every orbit visits
$A$, and $\tau_A(x)<\infty$ for every $x\in A$. Since $A\cap T^{-j}(A)=\varnothing$ for $1\leq j<N$, we have $\tau_A\geq N$ on $A$. The
claim follows from {prf:ref}`thm-bijective-maps-as-kakutani-towers`.
:::

The Rokhlin lemma ({prf:ref}`thm-rokhlin-lemma`) can be read off from such a tower if the measure is finite: one cuts the column above each
point of the base into blocks of $n$ consecutive levels, and if all the heights are much greater than $n$, then the points that are left
over form a set of small measure.

(sec-kakutani-equivalence)=
## Kakutani equivalence

By {prf:ref}`cor-return-to-the-base-of-a-tower` the map $S$ is induced by every tower over $S$. The next theorem says that, up to
isomorphism, these towers are the only maps that induce $S$ on a set of positive measure, among the conservative and ergodic maps that are
bijective and have a measurable inverse.

:::{prf:theorem} Kakutani towers and induced maps
:label: thm-kakutani-towers-and-induced-maps

Let $T\colon X\to X$ be bijective, let $T^{-1}$ be measurable, and let $T$ be conservative and ergodic for $\mu$. Let $S\colon Y\to Y$ be a
measurable map of a measure space $(Y,\mathcal{B},\nu)$ with $\nu(Y)>0$. The following are equivalent:

- (a) there is a measurable function $h\colon Y\to\{1,2,\dots\}$ such that $T$ is isomorphic modulo null sets to the Kakutani tower over $S$
  with the height function $h$;
- (b) there is a set $A\in\mathcal{A}$ with $\mu(A)>0$ such that $S$ is isomorphic modulo null sets to the restriction of $T_A$ to $A$, for
  the measure $\mu_A$.
:::

:::{prf:proof}
Let (a) hold, and let $\varphi\colon Z_0\to X_0$ be an isomorphism modulo null sets from $S_h$ to $T$, with conull sets $Z_0\subseteq Y_h$
and $X_0\in\mathcal{A}$. Let $Y_0=\{y\in Y:(y,0)\in Z_0\}$, let $\chi(y)=\varphi(y,0)$ for $y\in Y_0$, and let $A=\chi(Y_0)$. Then $Y_0$ is
conull, $A\in\mathcal{A}$, the map $\chi\colon Y_0\to A$ is bijective, $\chi$ and $\chi^{-1}$ are measurable, and
$\mu(\chi(B))=\nu_h(B\times\{0\})=\nu(B)$ for every measurable set $B\subseteq Y_0$. In particular $\mu(A)=\nu(Y)>0$. Let $y\in Y_0$. For
every $n\in\mathbb{N}$ the point $S_h^n(y,0)$ is in $Z_0$, and $T^n(\chi(y))=\varphi(S_h^n(y,0))$. Since $\varphi$ is injective, this point
is in $A$ if and only if $S_h^n(y,0)$ is in the base. So by {prf:ref}`cor-return-to-the-base-of-a-tower` we have $(S(y),0)\in Z_0$, that is,
$S(y)\in Y_0$, and $\tau_A(\chi(y))=h(y)$ and $T_A(\chi(y))=\varphi(S(y),0)=\chi(S(y))$. Hence $\chi$ is an isomorphism modulo null sets
from $S$ to the restriction of $T_A$.

Let (b) hold. Let $R$ be the restriction of $T_A$ to $A$, and let $g\colon A\to\{1,2,\dots\}$ be the height function that is called $h$ in
{prf:ref}`thm-tower-over-the-induced-map`. Almost every orbit under $T$ visits $A$ ({prf:ref}`thm-orbits-of-ergodic-maps`), and so $T$ is
isomorphic modulo null sets to $R_g$ by {prf:ref}`thm-bijective-maps-as-kakutani-towers`. Let $\chi\colon Y_0\to A_1$ be an isomorphism
modulo null sets from $S$ to $R$. Let $h(y)=g(\chi(y))$ for $y\in Y_0$ and $h(y)=1$ for $y\in Y\setminus Y_0$. This function is measurable.
The map $(y,k)\mapsto(\chi(y),k)$ is a bijection from $\{(y,k)\in Y_h:y\in Y_0\}$ onto $\{(x,k)\in A_g:x\in A_1\}$. These sets are conull,
$S_h$ and $R_g$ map them into themselves, and the map intertwines $S_h$ and $R_g$, because $\chi(S(y))=R(\chi(y))$ and $h(y)=g(\chi(y))$ for
$y\in Y_0$. It is measurable in both directions, and it respects the measures, because $\chi$ does so on every level. So $S_h$ and $R_g$ are
isomorphic modulo null sets, and (a) follows with {prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`.
:::

Two maps that induce isomorphic maps on suitable sets need not be isomorphic. For example, a cyclic permutation of two points and the
identity map of one point both induce the identity map on a set with one point. Ergodic maps with this property are equivalent in the
following weaker sense.

:::{prf:definition} Kakutani equivalence
:label: def-kakutani-equivalence

Let $T_1\colon X_1\to X_1$ and $T_2\colon X_2\to X_2$ be bijective maps with measurable inverses that are ergodic for the probability
measures $\mu_1$ on $X_1$ and $\mu_2$ on $X_2$. They are *Kakutani equivalent* if there are measurable sets $A_1\subseteq X_1$ and
$A_2\subseteq X_2$ of positive measure such that the restrictions of the induced maps $(T_1)_{A_1}$ to $A_1$ and $(T_2)_{A_2}$ to $A_2$ are
isomorphic modulo null sets, for the probability measures $\mu_1(A_1)^{-1}(\mu_1)_{A_1}$ and $\mu_2(A_2)^{-1}(\mu_2)_{A_2}$.
:::

The numbers $\mu_1(A_1)$ and $\mu_2(A_2)$ need not be equal. The classification of ergodic maps up to this equivalence is the subject of
{prf:ref}`rem-kakutani`. That the relation is transitive has to be proved: if $T_1$ and $T_2$ are Kakutani equivalent, and $T_2$ and $T_3$
are as well, then the two sets on which $T_2$ induces the given maps can be different, and even disjoint. The proof moves a part of the
first set into the second one by an iterate of $T_2$.

:::{prf:proposition} Kakutani equivalence is an equivalence relation
:label: prop-kakutani-equivalence-is-an-equivalence-relation

Kakutani equivalence is a reflexive, symmetric, and transitive relation between the bijective maps with measurable inverses that are ergodic
for a probability measure.
:::

:::{prf:proof}
Every map induces itself on the whole space. So the relation is reflexive and symmetric by
{prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`.

We first show how an isomorphism transports induced maps. Let $R$ and $S$ be measurable maps of measure spaces, let $\chi\colon X_0\to Y_0$
be an isomorphism modulo null sets from $R$ to $S$, let $D\subseteq Y_0$ be measurable, and let $C=\chi^{-1}(D)$. For $x\in X_0$ and
$j\in\mathbb{N}$ we have $R^j(x)\in X_0$ and $S^j(\chi(x))=\chi(R^j(x))$, and this point is in $D$ if and only if $R^j(x)\in C$. So
$\tau_D(\chi(x))=\tau_C(x)$ and $S_D(\chi(x))=\chi(R_C(x))$ for every $x\in C$, where the return times are those under $S$ and $R$. Hence
$\chi$ restricts to an isomorphism modulo null sets from the restriction of $R_C$ to $C$ to the restriction of $S_D$ to $D$, for the
restrictions of the measures.

For $i=1,2,3$ let $T_i\colon X_i\to X_i$ be bijective with a measurable inverse and ergodic for the probability measure $\mu_i$. Let $T_1$
and $T_2$ be Kakutani equivalent by means of the sets $A_1$ and $A_2$ and the isomorphism $\chi\colon A_1'\to A_2'$, and $T_2$ and $T_3$ by
means of the sets $B_2$ and $B_3$ and the isomorphism $\psi\colon B_2'\to B_3'$. Here $A_i'$ and $B_i'$ are conull subsets of $A_i$ and
$B_i$. By {prf:ref}`thm-orbits-of-ergodic-maps` almost every orbit under $T_2$ visits $B_2'$, and so there is $n\in\mathbb{N}$ such that the
set $D=A_2'\cap T_2^{-n}(B_2')$ has positive measure. Let $D'=T_2^n(D)$, which is a measurable subset of $B_2'$, let
$D_1=\chi^{-1}(D)\subseteq A_1$, and let $D_3=\psi(D')\subseteq B_3$. We compare the restrictions of the four maps

$$
(T_1)_{D_1},\qquad(T_2)_D,\qquad(T_2)_{D'},\qquad(T_3)_{D_3}
$$

to the sets $D_1$, $D$, $D'$, and $D_3$. By {prf:ref}`prop-inducing-in-steps` the map $(T_1)_{D_1}$ is induced by $(T_1)_{A_1}$ on $D_1$,
and $(T_2)_D$ is induced by $(T_2)_{A_2}$ on $D$. So the first two restrictions are isomorphic modulo null sets, by the transport for
$\chi$. In the same way the last two are, by the transport for $\psi$. The map $T_2^n$ is bijective with a measurable inverse, preserves
$\mu_2$, and commutes with $T_2$. So it is an isomorphism from $T_2$ to $T_2$, and the transport for it shows that the second and the third
restriction are isomorphic modulo null sets.

In each of these three steps the measures are positive multiples of the restrictions of $\mu_1$, $\mu_2$, and $\mu_3$. An isomorphism
preserves the total mass. So $\mu_1(D_1)$ and $\mu_3(D_3)$ are positive, since $\mu_2(D)=\mu_2(D')$ is, and after division by the total
masses the maps are isomorphisms for the normalised measures. By {prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation` the
restrictions of $(T_1)_{D_1}$ and $(T_3)_{D_3}$ are isomorphic modulo null sets for these measures, that is, $T_1$ and $T_3$ are Kakutani
equivalent.
:::

:::{prf:corollary} Kakutani equivalence and towers
:label: cor-kakutani-equivalence-and-towers

Let $T_1$ and $T_2$ be bijective maps with measurable inverses that are ergodic for the probability measures $\mu_1$ and $\mu_2$. The
following are equivalent:

- (a) $T_1$ and $T_2$ are Kakutani equivalent;
- (b) there are a map $S\colon Y\to Y$ that preserves a probability measure $\nu$ on $Y$, and measurable functions
  $h_1,h_2\colon Y\to\{1,2,\dots\}$ with finite integrals for $\nu$, such that for $i=1,2$ the map $T_i$, for the measure $\mu_i$, is
  isomorphic modulo null sets to the tower map $S_{h_i}$, for the normalised measure $\widehat\nu_{h_i}$.
:::

:::{prf:proof}
The maps $T_1$ and $T_2$ are conservative by {prf:ref}`thm-finite-invariant-measures-are-conservative`(2), and so
{prf:ref}`thm-kakutani-towers-and-induced-maps` applies to them. We use two properties of an isomorphism modulo null sets. It is also one
for the multiples of the two measures by the same number $c$ with $0<c<\infty$, and the two measures have the same total mass.

Let (b) hold, let $i\in\{1,2\}$, and let $c_i=\big(\int h_i\,d\nu\big)^{-1}$. The normalised measure of the tower is
$\widehat\nu_{h_i}=c_i\,\nu_{h_i}=(c_i\nu)_{h_i}$. So $T_i$ is isomorphic to the tower over $S$ for the measure $c_i\nu$ on $Y$. By
{prf:ref}`thm-kakutani-towers-and-induced-maps` there is a set $A_i$ with $\mu_i(A_i)>0$ such that $S$, for the measure $c_i\nu$, is
isomorphic to the restriction of $(T_i)_{A_i}$ to $A_i$, for the measure $(\mu_i)_{A_i}$. The total masses are $c_i=\mu_i(A_i)$. We divide
both measures by this number. So $S$, for the measure $\nu$, is isomorphic to the restriction of $(T_i)_{A_i}$ for the measure
$\mu_i(A_i)^{-1}(\mu_i)_{A_i}$. This holds for $i=1$ and for $i=2$, and (a) follows with
{prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`.

Let (a) hold, with the sets $A_1$ and $A_2$. Let $S$ be the restriction of $(T_1)_{A_1}$ to $Y=A_1$, and let
$\nu=\mu_1(A_1)^{-1}(\mu_1)_{A_1}$. This probability measure is invariant under $S$ by {prf:ref}`cor-induced-maps-for-finite-measures`. For
$i=1,2$ the map $S$, for the measure $\nu$, is isomorphic to the restriction of $(T_i)_{A_i}$ to $A_i$, for the measure
$\mu_i(A_i)^{-1}(\mu_i)_{A_i}$. We multiply both measures by $b_i=\mu_i(A_i)$. By {prf:ref}`thm-kakutani-towers-and-induced-maps` for the
measure $b_i\nu$ on $Y$ there is a measurable function $h_i\colon Y\to\{1,2,\dots\}$ such that $T_i$, for the measure $\mu_i$, is isomorphic
to $S_{h_i}$, for the measure $(b_i\nu)_{h_i}=b_i\,\nu_{h_i}$. The total masses are $1=b_i\int h_i\,d\nu$
({prf:ref}`prop-mass-of-a-kakutani-tower`). So $\int h_i\,d\nu$ is finite, and $b_i\,\nu_{h_i}=\widehat\nu_{h_i}$.
:::

The map $S$ in (b) is ergodic for $\nu$: the tower map $S_{h_1}$ is ergodic, because it is isomorphic to $T_1$
({prf:ref}`prop-ergodicity-under-isomorphism`), and so $S$ is ergodic by {prf:ref}`thm-ergodicity-of-kakutani-towers`(4).

For example, let $T$ be a bijective map with a measurable inverse that is ergodic for a probability measure $\mu$. Then $T$ is Kakutani
equivalent to every tower over $T$ whose height function $h$ is integrable, for the normalised measure. The tower map is bijective with a
measurable inverse and ergodic, as $T$ is ({prf:ref}`thm-ergodicity-of-kakutani-towers`(4)), and it induces $T$ on the base, while $T$
induces itself on the whole space. Here the two sets have the measures $\big(\int h\,d\mu\big)^{-1}$ and $1$.

(sec-kakutani-towers-examples)=
## Examples

:::{prf:example} Kakutani towers
:label: ex-kakutani-towers

1. Let $S\colon Y\to Y$ be ergodic for a probability measure $\nu$, and let the height be constant, $h=q$ with an integer $q\geq1$. Then
   $S_h$ is ergodic for $\nu_h$, and $S_h^q(y,k)=(S(y),k)$. If $q\geq2$, then $S_h^q$ is not ergodic. If $Y$ has one point, then $S_h$ is a
   cyclic permutation of $q$ points.
1. Let $\lambda$ be the Haar measure on $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ with $\lambda(\mathbb{T})=1$, let $E_2(u)=2u$, and let
   $h(u)=\lfloor\frac1x\rfloor$ if $u$ is the class of $x\in(0,1)$, and $h(0)=1$. Then the tower over $E_2$ with the height function $h$ is
   conservative and ergodic for the infinite measure $\lambda_h$.
1. Let $A\subset\mathbb{T}$ be the image of $[\frac12,1)$. The Kakutani tower over the restriction of the induced map $(E_2)_A$ to $A$, with
   the height function of {prf:ref}`thm-tower-over-the-induced-map`, is an extension of $E_2$, but it is not isomorphic to $E_2$ modulo null
   sets.
:::

:::{prf:proof}
(1) The first claim is {prf:ref}`thm-ergodicity-of-kakutani-towers`(4), and the second one is {prf:ref}`prop-iterates-of-tower-maps`. So the
base is invariant under $S_h^q$. Its measure is $1$, and the measure of its complement is $q-1$.

(2) The map $E_2$ is ergodic for $\lambda$ ({prf:ref}`ex-eigenvalues-on-the-circle`(2)), and conservative by
{prf:ref}`thm-finite-invariant-measures-are-conservative`(2). So the tower is conservative and ergodic by
{prf:ref}`thm-ergodicity-of-kakutani-towers`. For $k\geq2$ the set $\{h\geq k\}$ is the image of $(0,\frac1k]$, and hence
$\lambda_h(\mathbb{T}_h)=\int h\,d\lambda=\sum_{k\geq1}\lambda(\{h\geq k\})=\sum_{k\geq1}\frac1k=\infty$.

(3) The tower is an extension of $E_2$ by {prf:ref}`cor-tower-over-the-induced-map-for-finite-measures` and
{prf:ref}`thm-orbits-of-ergodic-maps`. Let $S$ be the restriction of the induced map, and suppose that $\varphi\colon Z_0\to X_0$ is an
isomorphism modulo null sets from $S_h$ to $E_2$. Let $L=\{(u,1):u\in A,\ h(u)\geq2\}$ be the level of the tower with the number $1$. By
{prf:ref}`ex-return-times`(2) its measure is $\sum_{k\geq2}2^{-k-1}=\frac14$. The preimage of $L$ under $S_h$ consists of the points $(u,0)$
with $h(u)\geq2$, and $S_h$ is injective on it. Let $D=\varphi(L\cap Z_0)$ and $G=X_0\cap E_2^{-1}(D)$. If $x\in G$, then
$\varphi(S_h(\varphi^{-1}(x)))=E_2(x)\in D$, and so $\varphi^{-1}(x)\in S_h^{-1}(L)$. Hence $E_2$ is injective on $G$. The set $E_2^{-1}(D)$
has the measure $\lambda(D)=\frac14$, it is invariant under the rotation $r$ by the class of $\frac12$, and $G$ is equal to it almost
everywhere. So $G\cap r^{-1}(G)$ has the measure $\frac14$. It contains a point $u$, and $u$ and $r(u)$ are two points of $G$ with the same
image under $E_2$. This is a contradiction.
:::

% history

The towers have their origin in the theory of flows. In the search for ergodic flows with a purely continuous spectrum, von Neumann
considered in 1932 the following flows: a point moves upwards with unit speed below the graph of a function $f$ on the unit interval, which
has values between two positive constants, and when it reaches the graph above $u$, it jumps to the base point $u+\gamma$ modulo $1$ (p. 636
of {cite}`vonNeumann1932Operatorenmethode`). Ambrose put an arbitrary invertible measure-preserving transformation in the place of this
rotation. He proved in 1941 that every measurable, ergodic flow on a finite and complete measure space is isomorphic to such a flow built
under a function, if some measurable set is neither a null set nor the complement of one (pp. 723–725 of {cite}`Ambrose1941`). Ambrose and
Kakutani extended the theorem in 1942 to flows on finite measure spaces that need not be ergodic, under conditions of separability (p. 25 of
{cite}`AmbroseKakutani1942`). Cornfeld and Sinai trace the idea of such representations back to Poincaré's first return map for the
transversals of a vector field (p. 26 of {cite}`CornfeldSinai1989`).

Kakutani's paper of 1943 on induced transformations calls a transformation ergodic if for all sets $B$ and $C$ of positive measure some
image of $B$ under a positive power of the transformation meets $C$ in a set of positive measure (p. 636 of {cite}`Kakutani1943`). In the
words of this page such a transformation is conservative and ergodic, and in this paragraph the word has Kakutani's meaning. An ergodic
transformation is called a derivative of another one if it is isomorphic to a transformation induced by it (p. 637 of {cite}`Kakutani1943`).
According to a result that he credits to von Neumann, two ergodic transformations have a common derivative if and only if both are
derivatives of a third one, and in this case he calls them equivalent (Lemma 4, p. 638 of {cite}`Kakutani1943`). He remarks that the
transitivity of this relation is not obvious, and states it as a lemma (Lemma 6, p. 638 of {cite}`Kakutani1943`). The step from $D$ to $D'$
in the proof of {prf:ref}`prop-kakutani-equivalence-is-an-equivalence-relation` is another lemma of his: a transformation induces isomorphic
transformations on two sets of positive measure if one of them is the image of the other one under a power of the transformation (Lemma 5,
p. 638 of {cite}`Kakutani1943`). His isomorphisms preserve the measures, which he does not normalise; with normalised measures one obtains
the relation of {prf:ref}`def-kakutani-equivalence`. The main theorem of the paper says that two ergodic transformations are equivalent if
and only if the flows that are built over them under integrable functions are the same up to isomorphism (p. 640 of {cite}`Kakutani1943`);
the results are stated without proofs. Weiss's article on the work of Rokhlin describes the tower over a set of positive measure for an
ergodic transformation and calls it Kakutani's skyscraper (p. 620 of {cite}`Weiss1989Rokhlin`).

Cornfeld and Sinai define the integral automorphism $T^f$ that belongs to an automorphism $T$ of a probability space and an integrable
function $f$ with positive integer values, which is the tower with the normalised measure. They state that $T$ is recovered as the
automorphism that $T^f$ induces on the base, and that the integral and the induced automorphisms of an ergodic automorphism are ergodic (p.
25 of {cite}`CornfeldSinai1989`). They define the equivalence of two ergodic automorphisms of Lebesgue spaces by isomorphic induced
automorphisms, with normalised measures, or by isomorphic integral automorphisms, and state that the two conditions are equivalent and that
the relation is transitive (Definition 5.1, p. 51 of {cite}`CornfeldSinai1989Entropy`).

In the survey of Danilenko and Silva the tower is a discrete analogue of the flow built under a function. For invertible nonsingular
transformations of standard Borel spaces with $\sigma$-finite measures they state, without a proof, that the tower is nonsingular, and that
it is conservative or ergodic if and only if the transformation is. They define the transformation that a conservative transformation
induces on a set of positive measure (p. 235 of {cite}`DanilenkoSilva2023`), and represent the given transformation as the tower over the
induced one, with the return time as height function (pp. 240–241 of {cite}`DanilenkoSilva2023`). For a conservative transformation that
preserves the measure this is {prf:ref}`thm-bijective-maps-as-kakutani-towers`, in which almost every orbit meets the set; for an arbitrary
set the tower represents the part of the space that consists of the orbits which meet it. Nicol and Petersen describe the tower over the
induced transformation and towers with a general height function (pp. 24–25 of {cite}`NicolPetersen2023`).

% formalisation-note

The formalisation links on this page point to Tau Ceti. Towers over a map, their measure, and the return to the base are in
`TauCeti/Dynamics/Ergodic/KakutaniTower.lean`. The tower over the induced map is in `KakutaniTower/Induced.lean`, in the same directory, and
the isomorphism for bijective maps is in `KakutaniTower/Invertible.lean` (all by the Tau Ceti contributors). In the Lean code the tower is a
subset of $Y\times\mathbb{N}$, and the tower map is defined on all of $Y\times\mathbb{N}$. The values of the measure of the tower and its
invariance are stated for s-finite measures $\nu$. The tower over an induced map has the whole space $X$ as its base, with the restriction
of $\mu$ to $A$, and the results on it are stated for finite measures $\mu$. The code treats neither the converse in
{prf:ref}`thm-invariant-measures-of-kakutani-towers` nor the ergodicity of towers ({prf:ref}`thm-ergodicity-of-kakutani-towers`), and
Kakutani equivalence is defined neither there nor in Mathlib. So the statements of [](#sec-kakutani-equivalence),
{prf:ref}`cor-kakutani-towers-with-large-heights`, and {prf:ref}`ex-kakutani-towers` have no links either.
