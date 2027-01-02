(sec-ergodic-components-of-actions)=
# Ergodic decomposition for group actions

The ergodic decomposition of a measurable action of a countable group on a standard Borel space writes every invariant probability measure
as a mixture of ergodic ones, its ergodic components. They are the conditional probabilities given the sets that are invariant up to null
sets. For example, let a finite group $G$ act on a standard Borel space by measurable maps that preserve a probability measure. For almost
every point $x$ the component at $x$ is the measure $\frac1{|G|}\sum_{g\in G}\delta_{gx}$, the uniform distribution on the orbit of $x$.

This page contains, as its main results, the theorem that almost all component measures of an invariant probability measure on a standard
Borel space are invariant for a countable semigroup ({prf:ref}`thm-component-measures-are-invariant`); the random ergodic theorem, for the
products of independent random elements of a countable semigroup that acts on a probability space and preserves the measure
({prf:ref}`thm-random-ergodic-theorem`); the ergodic decomposition of an invariant probability measure on a standard Borel space for a
countable semigroup ({prf:ref}`thm-ergodic-decomposition-for-countable-semigroups`) and its uniqueness
({prf:ref}`thm-uniqueness-of-the-ergodic-decomposition`); one such decomposition for all invariant probability measures at once
({prf:ref}`thm-simultaneous-ergodic-decomposition-for-countable-semigroups`), and the bijection between these measures and the probability
measures on the set of the ergodic ones ({prf:ref}`cor-mixtures-of-ergodic-measures-for-countable-semigroups`); and the ergodic
decomposition for a Borel action of a Polish group ({prf:ref}`thm-ergodic-decomposition-for-polish-groups`).

It also contains the $\sigma$-algebra of the almost invariant sets ({prf:ref}`def-almost-invariant-sigma-algebra`) with its rules
({prf:ref}`prop-rules-for-the-almost-invariant-sigma-algebra`), the comparison with the invariant sets
({prf:ref}`prop-almost-invariant-and-invariant-sigma-algebras`), and the functions that are measurable for it
({prf:ref}`thm-functions-measurable-for-almost-invariant-sets`); preimages and products of almost invariant sets
({prf:ref}`prop-preimages-of-almost-invariant-sets`); the component measures ({prf:ref}`def-component-measures`), their laws
({prf:ref}`thm-laws-of-the-component-measures`), and the component measures of an ergodic measure
({prf:ref}`thm-component-measures-of-an-ergodic-measure`); the theorem that an ergodic probability measure on a countably generated space is
not a mixture of other invariant ones ({prf:ref}`thm-ergodic-measures-are-not-mixtures`); the invariant sets of random products
({prf:ref}`thm-invariant-sets-of-random-products`); and examples, among them an action of a group for which there is no such decomposition
({prf:ref}`ex-ergodic-components`).

**Conventions.** The conventions are those of [](#sec-ergodic-group-actions). In particular $s^{-1}(A)=\{x\in X:sx\in A\}$ for an element
$s$ of a semigroup that acts on $X$ and a set $A\subseteq X$, and $\mathbb{N}=\{0,1,2,\dots\}$. The set of the probability measures on a
measurable space $X$ is denoted by $\mathcal{P}(X)$, with the $\sigma$-algebra of {prf:ref}`def-measurable-space-of-measures`. The integral
$\int\kappa(z)\,d\pi(z)$ of a measurable family of measures ({prf:ref}`def-integral-of-family-of-measures`) for a probability measure $\pi$
is also called the mixture of the measures $\kappa(z)$ for $\pi$. The point mass at $x$ is $\delta_x$. A countable set is finite or
infinite, and as a measurable space it carries all its subsets. For a finite measure $\mu$ and a $\sigma$-algebra $\mathcal{J}$ of
measurable sets, $\mathbb{E}_\mu(f\mid\mathcal{J})$ is the conditional expectation for the measure $\mu$, and
$\mu(B\mid\mathcal{J})=\mathbb{E}_\mu(1_B\mid\mathcal{J})$. As for conditional expectations in general, a function with values in a Banach
space is called measurable for $\mathcal{J}$ if it is strongly measurable for $\mathcal{J}$ ({prf:ref}`def-strongly-measurable-map`).

(sec-eca-almost-invariant-sets)=
## The sigma-algebra of the almost invariant sets

The sets that every element of a semigroup changes only by a null set form a $\sigma$-algebra. An action that preserves the measure is
ergodic if and only if every set in it is null or conull. If a countable semigroup preserves a probability measure on a standard Borel
space, then the conditional probabilities given this $\sigma$-algebra are the ergodic parts of the measure.

:::{prf:definition} The sigma-algebra of the almost invariant sets
:label: def-almost-invariant-sigma-algebra

Let a semigroup $S$ act on a measure space $(X,\mathcal{A},\mu)$ by measurable maps. The *$\sigma$-algebra of the almost invariant sets* of
the action is

$$
\mathcal{I}_S(\mu)=\{A\in\mathcal{A}:s^{-1}(A)=A\text{ almost everywhere for }\mu\text{, for every }s\in S\} .
$$
:::

:::{prf:proposition} Rules for the almost invariant sets
:label: prop-rules-for-the-almost-invariant-sigma-algebra

Let a semigroup $S$ act on a measure space $(X,\mathcal{A},\mu)$ by measurable maps.

1. The family $\mathcal{I}_S(\mu)$ is a $\sigma$-algebra. It is contained in $\mathcal{A}$, and it contains every set $A\in\mathcal{A}$ with
   $s^{-1}(A)=A$ for every $s\in S$.
1. If $\nu$ is a measure on $\mathcal{A}$ with $\mu\ll\nu$, then $\mathcal{I}_S(\nu)\subseteq\mathcal{I}_S(\mu)$. So two equivalent measures
   have the same almost invariant sets. In particular $\mathcal{I}_S(c\mu)=\mathcal{I}_S(\mu)$ for $0<c\leq\infty$.
1. Let the action preserve $\mu$. It is ergodic for $\mu$ if and only if $\mu(A)=0$ or $\mu(X\setminus A)=0$ for every
   $A\in\mathcal{I}_S(\mu)$.
1. Let $S^1=S\cup\{1\}$ be the monoid that arises from $S$ by adjoining an identity element, and let $1$ act on $X$ as the identity map.
   Then $\mathcal{I}_{S^1}(\mu)=\mathcal{I}_S(\mu)$.
:::

:::{prf:proof}
(1) Preimages commute with complements and with countable unions. So the family is a $\sigma$-algebra by {prf:ref}`prop-negligible-sets`(4).
The other claims are clear from the definition.

(2) If $s^{-1}(A)\mathbin{\triangle}A$ is a null set of $\nu$, then it is a null set of $\mu$. The measures $\mu$ and $c\mu$ have the same
null sets.

(3) This is {prf:ref}`prop-criteria-for-ergodic-actions`(3).

(4) The preimage of a set under the identity map is the set itself.
:::

By (2) the almost invariant sets of a finite measure $\mu\neq0$ are those of the probability measure $\mu(X)^{-1}\mu$.

:::{prf:proposition} Almost invariant and invariant sets
:label: prop-almost-invariant-and-invariant-sigma-algebras

Let a semigroup $S$ act on a measure space $(X,\mathcal{A},\mu)$ by measurable maps, and let one of the conditions (a) and (b) of
{prf:ref}`cor-ergodicity-and-invariant-sets-for-actions` hold; for example, let $S$ be a countable group. Let $\mathcal{J}$ be the family of
the sets $A\in\mathcal{A}$ with $s^{-1}(A)=A$ for every $s\in S$.

1. The family $\mathcal{J}$ is a $\sigma$-algebra with $\mathcal{J}\subseteq\mathcal{I}_S(\mu)$, and every set in $\mathcal{I}_S(\mu)$ is
   equal almost everywhere to a set in $\mathcal{J}$.
1. Let $\mu$ be finite, let $V$ be a Banach space, and let $f\in L^1(\mu;V)$. Then
   $\mathbb{E}_\mu(f\mid\mathcal{I}_S(\mu))=\mathbb{E}_\mu(f\mid\mathcal{J})$ almost everywhere.
1. Let $T\colon X\to X$ be measurable, and let $S=\mathbb{N}$ act on $X$ by $(n,x)\mapsto T^n(x)$. Then $\mathcal{J}$ is the
   $\sigma$-algebra $\mathcal{I}_T$ of the invariant sets of $T$ ({prf:ref}`def-invariant-sigma-algebra`).
:::

:::{prf:proof}
(1) Preimages commute with complements and unions, and so $\mathcal{J}$ is a $\sigma$-algebra. It is contained in $\mathcal{I}_S(\mu)$ by
{prf:ref}`prop-rules-for-the-almost-invariant-sigma-algebra`(1). The last claim is {prf:ref}`cor-ergodicity-and-invariant-sets-for-actions`.

(2) The function $g=\mathbb{E}_\mu(f\mid\mathcal{J})$ is measurable for $\mathcal{I}_S(\mu)$. Let $A\in\mathcal{I}_S(\mu)$, and let
$B\in\mathcal{J}$ be equal to $A$ almost everywhere. Then $\int_Ag\,d\mu=\int_Bg\,d\mu=\int_Bf\,d\mu=\int_Af\,d\mu$. So $g$ is a conditional
expectation of $f$ given $\mathcal{I}_S(\mu)$, and conditional expectations are unique
({prf:ref}`thm-existence-of-conditional-expectations`(1)).

(3) If $T^{-1}(A)=A$, then $T^{-n}(A)=A$ for every $n\in\mathbb{N}$.
:::

So for the action of $\mathbb{N}$ by the powers of a single map the conditional expectations that follow can be taken given the invariant
sets of the map, and the component measures are, at almost every point, the ergodic components of
[](#sec-ergodic-measures-ergodic-decomposition). For this action {prf:ref}`thm-ergodic-decomposition-for-countable-semigroups` is
{prf:ref}`thm-ergodic-decomposition`(2). For a group that is not countable the invariant sets can be too few, as
{prf:ref}`ex-ergodic-components`(4) shows.

:::{prf:theorem} Functions that are measurable for the almost invariant sets
:label: thm-functions-measurable-for-almost-invariant-sets

Let a semigroup $S$ act on a measure space $(X,\mathcal{A},\mu)$ such that the action is nonsingular for $\mu$. Let $E$ be a metric space,
and let $f\colon X\to E$ be almost everywhere strongly measurable. The function $f$ is equal almost everywhere to a function that is
strongly measurable for $\mathcal{I}_S(\mu)$ if and only if, for every $s\in S$, $f(sx)=f(x)$ for almost every $x\in X$.
:::

:::{prf:proof}
Let $f=g$ almost everywhere, where $g$ is strongly measurable for $\mathcal{I}_S(\mu)$. The set $g(X)$ is separable
({prf:ref}`thm-strongly-measurable-separable-range`(1)). Let $U_1,U_2,\dots$ be the open balls with a rational radius around the points of a
countable dense subset of $g(X)$. For two different points of $g(X)$ there is $n$ such that $U_n$ contains exactly one of them. The sets
$g^{-1}(U_n)$ are in $\mathcal{I}_S(\mu)$. So for $s\in S$ and almost every $x$ we have $g(sx)\in U_n$ if and only if $g(x)\in U_n$, for
every $n$, and hence $g(sx)=g(x)$. Since $x\mapsto sx$ is nonsingular, $f(sx)=g(sx)$ for almost every $x$
({prf:ref}`prop-nonsingular-maps`(2)). So $f(sx)=g(sx)=g(x)=f(x)$ for almost every $x$.

Conversely, let $f(sx)=f(x)$ for almost every $x$, for every $s\in S$, and let $f=g$ almost everywhere, where $g$ is strongly measurable for
$\mathcal{A}$. As before, $g(sx)=f(sx)=f(x)=g(x)$ for almost every $x$. If $B\subseteq E$ is a Borel set, then $s^{-1}(g^{-1}(B))$ is the
set of the points $x$ with $g(sx)\in B$, and so it is equal almost everywhere to $g^{-1}(B)$. Hence $g^{-1}(B)\in\mathcal{I}_S(\mu)$. So $g$
is measurable for $\mathcal{I}_S(\mu)$, and it is strongly measurable for $\mathcal{I}_S(\mu)$ by
{prf:ref}`thm-strongly-measurable-separable-range`(1), because $g(X)$ is separable.
:::

:::{prf:proposition} Preimages and products of almost invariant sets
:label: prop-preimages-of-almost-invariant-sets

Let a semigroup $S$ act on two measure spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$ by measurable maps, and let
$A\in\mathcal{I}_S(\mu)$ and $B\in\mathcal{I}_S(\nu)$.

1. Let $\varphi\colon X\to Y$ be a quasi-measure-preserving map such that, for every $s\in S$, $\varphi(sx)=s\varphi(x)$ for almost every
   $x\in X$. Then $\varphi^{-1}(B)\in\mathcal{I}_S(\mu)$.
1. Let $\nu$ be s-finite, and let $S$ act on $X\times Y$ by $s(x,y)=(sx,sy)$. Then the sets $A\times Y$, $X\times B$, and $A\times B$ are in
   $\mathcal{I}_S(\mu\otimes\nu)$.
:::

:::{prf:proof}
(1) Let $s\in S$. The set $s^{-1}(\varphi^{-1}(B))$ consists of the points $x$ with $\varphi(sx)\in B$, and so it is equal almost everywhere
to $\varphi^{-1}(s^{-1}(B))$. The set $s^{-1}(B)\mathbin{\triangle}B$ is a null set of $\nu$, and its preimage
$\varphi^{-1}(s^{-1}(B))\mathbin{\triangle}\varphi^{-1}(B)$ is a null set of $\mu$. So $s^{-1}(\varphi^{-1}(B))=\varphi^{-1}(B)$ almost
everywhere.

(2) If $\mu(N)=0$, then $(\mu\otimes\nu)(N\times Y)=\int_N\nu(Y)\,d\mu=0$, and if $\nu(N)=0$, then
$(\mu\otimes\nu)(X\times N)=\int\nu(N)\,d\mu=0$. So the two projections are quasi-measure-preserving. They commute with the action, and so
$A\times Y$ and $X\times B$ are almost invariant by (1). Their intersection is $A\times B$, and $\mathcal{I}_S(\mu\otimes\nu)$ is a
$\sigma$-algebra ({prf:ref}`prop-rules-for-the-almost-invariant-sigma-algebra`(1)).
:::

A product can have many more almost invariant sets. Let the group with two elements act on $\{0,1\}$, with the uniform measure, by
exchanging the two points. The action is ergodic, and so $\mathcal{I}_S(\mu)=\{\emptyset,\{0,1\}\}$. But the diagonal of $\{0,1\}^2$ is
invariant, and its measure is $\frac12$.

(sec-eca-component-measures)=
## The component measures

:::{prf:definition} Component measures
:label: def-component-measures

Let $(X,\mathcal{A})$ be a standard Borel space, let a semigroup $S$ act on $X$ by measurable maps, and let $\mu$ be a probability measure
on $\mathcal{A}$. The *component measures* of $\mu$ for $S$ are a regular conditional probability of $\mu$ given $\mathcal{I}_S(\mu)$. This
is a family $(\mu_x)_{x\in X}$ of probability measures on $\mathcal{A}$ such that, for every $B\in\mathcal{A}$, the function
$x\mapsto\mu_x(B)$ is measurable for $\mathcal{I}_S(\mu)$ and $\mu_x(B)=\mu(B\mid\mathcal{I}_S(\mu))(x)$ for almost every $x$.
:::

Such a family exists, and if $(\mu_x)$ and $(\mu'_x)$ are two of them, then $\mu_x=\mu'_x$ for almost every $x$
({prf:ref}`thm-existence-of-conditional-distributions`(2)). The definition does not require that $\mu$ is invariant. If $\mu$ is invariant
and $S$ is countable, the component measures are also called the ergodic components of $\mu$, because almost all of them are invariant and
ergodic ({prf:ref}`thm-ergodic-decomposition-for-countable-semigroups`).

:::{prf:theorem} Laws of the component measures
:label: thm-laws-of-the-component-measures

Let a semigroup $S$ act on a standard Borel space $(X,\mathcal{A})$ by measurable maps, let $\mu$ be a probability measure on $\mathcal{A}$,
and let $(\mu_x)_{x\in X}$ be its component measures.

1. Let $V$ be a Banach space, and let $f\colon X\to V$ be strongly measurable and integrable for $\mu$. For almost every $x\in X$ the
   function $f$ is integrable for $\mu_x$, and $\int f\,d\mu_x=\mathbb{E}_\mu(f\mid\mathcal{I}_S(\mu))(x)$.
1. We have $\mu(B)=\int\mu_x(B)\,d\mu(x)$ for every $B\in\mathcal{A}$, and $\int f\,d\mu=\int\big(\int f\,d\mu_x\big)\,d\mu(x)$ for every
   $f$ as in (1) and for every measurable function $f\colon X\to[0,\infty]$.
1. If $A\in\mathcal{I}_S(\mu)$, then $\mu_x(A)=1_A(x)$ for almost every $x\in X$.
1. Let $\nu_x$, for $x\in X$, be measures on $\mathcal{A}$ such that $\nu_x$ is a probability measure for almost every $x$, and such that,
   for every $B\in\mathcal{A}$, $\nu_x(B)=\mu(B\mid\mathcal{I}_S(\mu))(x)$ for almost every $x$. Then $\nu_x=\mu_x$ for almost every
   $x\in X$.
1. Let $Z$ be a countably separated measurable space, and let $h\colon X\to Z$ be measurable for $\mathcal{I}_S(\mu)$. For almost every
   $x\in X$ we have $h(y)=h(x)$ for $\mu_x$-almost every $y\in X$.
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-conditional-expectations-as-integrals`(2) for the identity map $\eta$ of $X$ and a constant map $\xi$.

(2) The formula for $\mu(B)$ is part of {prf:ref}`prop-conditional-probabilities-on-atoms`. The map $x\mapsto\mu_x$ from $X$ to
$\mathcal{P}(X)$ is measurable by {prf:ref}`prop-maps-into-space-of-measures`(1). So the formula says that $\mu=\int\mu_x\,d\mu(x)$, and
{prf:ref}`thm-integrals-of-families-of-measures`(1) gives the formula for functions with values in $[0,\infty]$. For $f$ as in (1) it
follows from (1), since $f$ and $\mathbb{E}_\mu(f\mid\mathcal{I}_S(\mu))$ have the same integral
({prf:ref}`prop-rules-for-conditional-expectations`(1)).

(3) The function $1_A$ is measurable for $\mathcal{I}_S(\mu)$. So it is its own conditional expectation
({prf:ref}`prop-rules-for-conditional-expectations`(1)).

(4) The $\sigma$-algebra $\mathcal{A}$ is generated by countably many sets ({prf:ref}`prop-countably-generated`(3)). Their finite
intersections, together with $X$, form a countable $\pi$-system $\mathcal{C}$ that generates $\mathcal{A}$. For almost every $x$ we have
$\nu_x(C)=\mu_x(C)$ for every $C\in\mathcal{C}$, and $\nu_x$ is a probability measure. For these $x$ the two measures are equal by
{prf:ref}`thm-uniqueness-of-measures`.

(5) Let $B_1,B_2,\dots$ be measurable sets that separate the points of $Z$. By (3), almost every $x$ satisfies
$\mu_x(h^{-1}(B_n))=1_{B_n}(h(x))$ for every $n$. For such $x$ and every $n$, the set of the points $y$ such that $B_n$ contains both $h(x)$
and $h(y)$ or neither of them has the measure $1$ for $\mu_x$. The intersection of these sets is $\{y\in X:h(y)=h(x)\}$.
:::

:::{prf:theorem} The component measures are invariant
:label: thm-component-measures-are-invariant

Let a countable semigroup $S$ act on a standard Borel space $X$ by measurable maps, let $\mu$ be a probability measure on $X$ that is
invariant under $S$, and let $(\mu_x)_{x\in X}$ be its component measures. For almost every $x\in X$ the measure $\mu_x$ is invariant under
$S$.
:::

:::{prf:proof}
Let $s\in S$, let $B\subseteq X$ be measurable, and let $A\in\mathcal{I}_S(\mu)$. Since $A=s^{-1}(A)$ almost everywhere,

$$
\int_A1_{s^{-1}(B)}\,d\mu=\mu(A\cap s^{-1}(B))=\mu(s^{-1}(A)\cap s^{-1}(B))=\mu(A\cap B)=\int_A1_B\,d\mu .
$$

So $1_{s^{-1}(B)}$ and $1_B$ have the same conditional expectation given $\mathcal{I}_S(\mu)$, and
$\mu_x(s^{-1}(B))=\mu(B\mid\mathcal{I}_S(\mu))(x)$ for almost every $x$. By {prf:ref}`thm-laws-of-the-component-measures`(4), applied to the
images $\nu_x$ of $\mu_x$ under the map $y\mapsto sy$, we have $\nu_x=\mu_x$ for almost every $x$. This means that the map preserves
$\mu_x$. Since $S$ is countable, almost every $x$ has this property for all $s\in S$.
:::

:::{prf:theorem} The component measures of an ergodic measure
:label: thm-component-measures-of-an-ergodic-measure

Let a semigroup $S$ act on a standard Borel space $X$ by measurable maps, let $\mu$ be a probability measure on $X$ that is ergodic for $S$,
and let $(\mu_x)_{x\in X}$ be its component measures. Then $\mu_x=\mu$ for almost every $x\in X$.
:::

:::{prf:proof}
Every $A\in\mathcal{I}_S(\mu)$ has the measure $0$ or $1$ ({prf:ref}`prop-rules-for-the-almost-invariant-sigma-algebra`(3)). So
$\int_A\mu(B)\,d\mu=\mu(A)\mu(B)=\mu(A\cap B)$ for every measurable set $B\subseteq X$, and the constant function $\mu(B)$ is a conditional
expectation of $1_B$ given $\mathcal{I}_S(\mu)$. The claim follows from {prf:ref}`thm-laws-of-the-component-measures`(4) with $\nu_x=\mu$.
:::

Conversely, an invariant probability measure $\mu$ with $\mu_x=\mu$ for almost every $x$ is ergodic, because then $\mu(A)=\mu_x(A)=1_A(x)$
for every $A\in\mathcal{I}_S(\mu)$ and almost every $x$. In these statements $S$ need not be countable.

An ergodic probability measure is an extreme point of the set of the invariant ones
({prf:ref}`thm-ergodic-measures-of-actions-are-extreme-points`), and so it is not a proper convex combination of two others. If the space is
countably generated, it is not a mixture of infinitely many others either.

:::{prf:theorem} Ergodic measures are not mixtures of other invariant measures
:label: thm-ergodic-measures-are-not-mixtures

Let a semigroup $S$ act on a countably generated measurable space $X$ by measurable maps, and let $\mu$ be a probability measure on $X$ that
is ergodic for $S$. Let $(Z,\pi)$ be a probability space, and let $\kappa\colon Z\to\mathcal{P}(X)$ be a measurable map such that
$\mu=\int\kappa(z)\,d\pi(z)$ and such that $\kappa(z)$ is invariant under $S$ for almost every $z\in Z$. Then $\kappa(z)=\mu$ for almost
every $z\in Z$.
:::

:::{prf:proof}
Let $D\subseteq Z$ be measurable, and let $\nu_D(A)=\int_D\kappa(z)(A)\,d\pi(z)$ for every measurable set $A\subseteq X$. By
{prf:ref}`thm-integrals-of-families-of-measures`(1), for the restriction of $\pi$ to $D$, this defines a measure $\nu_D$ on $X$. We have
$\nu_D(A)\leq\mu(A)$ and $\nu_D(X)=\pi(D)$. For $s\in S$ we have $\kappa(z)(s^{-1}(A))=\kappa(z)(A)$ for almost every $z$, and so $\nu_D$ is
invariant under $S$. By {prf:ref}`thm-absolutely-continuous-invariant-measures-of-actions` it is a multiple of $\mu$, and hence
$\nu_D=\pi(D)\mu$. So $\int_D\kappa(z)(A)\,d\pi(z)=\int_D\mu(A)\,d\pi(z)$ for every measurable set $D\subseteq Z$, and $\kappa(z)(A)=\mu(A)$
for almost every $z$ ({prf:ref}`prop-rules-for-integrable-functions`(5)).

The $\sigma$-algebra of $X$ is generated by countably many sets. Their finite intersections, together with $X$, form a countable
$\pi$-system $\mathcal{C}$ that generates it. For almost every $z$ we have $\kappa(z)(A)=\mu(A)$ for every $A\in\mathcal{C}$, and then
$\kappa(z)=\mu$ by {prf:ref}`thm-uniqueness-of-measures`.
:::

The condition that $X$ is countably generated cannot be omitted. Let $X=[0,1]$ with the $\sigma$-algebra of the countable sets and their
complements, let $S$ act trivially, and let $\mu(A)=0$ if $A$ is countable and $\mu(A)=1$ otherwise. This measure is ergodic, because it has
only the values $0$ and $1$. It is the mixture $\int\delta_x\,dx$ for Lebesgue measure on $[0,1]$, and the invariant measures $\delta_x$ are
different from $\mu$.

(sec-eca-random-products)=
## Random products

That almost all component measures are ergodic follows from a theorem on averages, which connects these measures with the action. For the
powers of one map it is Birkhoff's ergodic theorem. For a countable semigroup it can be replaced by a theorem on random products
$\omega_{n-1}\cdots\omega_1\omega_0$ of elements that are chosen independently with a fixed distribution. These products are described by a
single map on a larger space.

:::{prf:theorem} Invariant sets of random products
:label: thm-invariant-sets-of-random-products

Let a countable semigroup $S$ act on a probability space $(X,\mathcal{A},\mu)$ by maps that preserve $\mu$. Let $p$ be a probability measure
on $S$ such that the set $\{s\in S:p(\{s\})>0\}$ generates $S$ as a semigroup or, if $S$ is a group, as a group. Let $\Omega=S^{\mathbb{N}}$
be the space of the sequences $\omega=(\omega_0,\omega_1,\dots)$ in $S$ with the product measure $P=\bigotimes_{n\in\mathbb{N}}p$, and let

$$
T\colon\Omega\times X\to\Omega\times X,\qquad T(\omega,x)=\big((\omega_1,\omega_2,\dots),\,\omega_0x\big) .
$$

1. The map $T$ preserves $P\otimes\mu$.
1. A measurable set $D\subseteq\Omega\times X$ satisfies $T^{-1}(D)=D$ almost everywhere if and only if there is $A\in\mathcal{I}_S(\mu)$
   such that $D=\Omega\times A$ almost everywhere.
1. The map $T$ is ergodic for $P\otimes\mu$ if and only if the action of $S$ is ergodic for $\mu$.
:::

:::{prf:proof}
(1) The map $\omega\mapsto(\omega_1,\omega_2,\dots)$ takes $P$ to $P$ by {prf:ref}`prop-rules-for-infinite-products`(2). The map
$(\omega,x)\mapsto\omega_0x$ is measurable, because $S$ is countable ({prf:ref}`prop-maps-into-products`(4)), and for every
$\omega\in\Omega$ the map $x\mapsto\omega_0x$ preserves $\mu$. So $T$ preserves $P\otimes\mu$ by {prf:ref}`prop-skew-products`.

(2) *Notation.* Let $n\geq0$. For a word $w=(w_0,\dots,w_{n-1})\in S^n$ let $p(w)=\prod_{k<n}p(\{w_k\})$, let $wx=w_{n-1}\cdots w_1w_0x$ for
$x\in X$, with $wx=x$ if $n=0$, and let $\Omega_w=\{\omega\in\Omega:\omega_k=w_k\text{ for }k<n\}$. If we identify $\Omega$ with
$S^n\times\Omega$ by $\omega\mapsto\big((\omega_0,\dots,\omega_{n-1}),(\omega_n,\omega_{n+1},\dots)\big)$, then $P$ becomes a product
measure, by {prf:ref}`prop-rules-for-infinite-products`(4), whose value on $\{w\}\times C$ is $p(w)P(C)$. On $\Omega_w\times X$ we have
$T^n(\omega,x)=\big((\omega_n,\omega_{n+1},\dots),wx\big)$.

*The condition is sufficient.* Let $A\in\mathcal{I}_S(\mu)$. The set $T^{-1}(\Omega\times A)$ is the union of the sets
$\Omega_{(s)}\times s^{-1}(A)$ with $s\in S$, and so it is equal to $\Omega\times A$ almost everywhere. If $D=\Omega\times A$ almost
everywhere, then $T^{-1}(D)=T^{-1}(\Omega\times A)=\Omega\times A=D$ almost everywhere ({prf:ref}`prop-nonsingular-maps`(2)).

*The condition is necessary.* Let $T^{-1}(D)=D$ almost everywhere. By {prf:ref}`thm-almost-invariant-sets` we may assume that $T^{-1}(D)=D$.
Then $1_D\circ T^n=1_D$ for every $n$. The function $h(x)=P(\{\omega\in\Omega:(\omega,x)\in D\})$ is measurable
({prf:ref}`lem-measures-of-sections`), and $0\leq h\leq1$. Since $1_D=1_D\circ T^n$, Tonelli's theorem ({prf:ref}`thm-tonelli`) gives

$$
(P\otimes\mu)\big(D\cap(\Omega_w\times B)\big)=p(w)\int_Bh(wx)\,d\mu(x)
$$

for all $n\geq0$, $w\in S^n$, and $B\in\mathcal{A}$.

First we show that $h(sx)=h(x)$ for almost every $x$, if $p(\{s\})>0$. The sum of these equations over all words of length $1$ gives
$\int_Bh\,d\mu=\int_B\sum_sp(\{s\})h(sx)\,d\mu(x)$ for every $B\in\mathcal{A}$, and so $h(x)=\sum_sp(\{s\})h(sx)$ for almost every $x$. Let
$c=\int h^2\,d\mu$. Then $\int h(x)\sum_sp(\{s\})h(sx)\,d\mu(x)=c$, and $\int h(sx)^2\,d\mu(x)=c$ for every $s\in S$, because $x\mapsto sx$
preserves $\mu$. Hence

$$
\sum_{s\in S}p(\{s\})\int\big(h(sx)-h(x)\big)^2\,d\mu(x)=c-2c+c=0 .
$$

All terms on the left are nonnegative, and the claim follows.

Next, $1_D(\omega,x)=h(x)$ for almost every $(\omega,x)$. Let $w\in S^n$ and $B\in\mathcal{A}$. If $p(w)>0$, then $h(wx)=h(x)$ for almost
every $x$, by the first step and because the preimages of null sets under the maps $x\mapsto sx$ are null sets. So the functions $1_D$ and
$(\omega,x)\mapsto h(x)$ have the same integral $p(w)\int_Bh\,d\mu$ over $\Omega_w\times B$. If $p(w)=0$, both integrals are $0$. The sets
$\Omega_w\times B$ form, together with the empty set, a $\pi$-system that contains $\Omega\times X$ and generates the $\sigma$-algebra of
$\Omega\times X$. By {prf:ref}`thm-existence-of-conditional-expectations`(4), for this $\sigma$-algebra, $(\omega,x)\mapsto h(x)$ is a
conditional expectation of $1_D$ given the $\sigma$-algebra of all measurable sets. So is $1_D$, and the two functions are equal almost
everywhere.

Let $A=\{x\in X:h(x)=1\}$. By the second step $h(x)\in\{0,1\}$ for almost every $x$, and $D=\Omega\times A$ almost everywhere. By the first
step $s^{-1}(A)=A$ almost everywhere for every $s$ with $p(\{s\})>0$, and by {prf:ref}`prop-criteria-for-ergodic-actions`(2) for every
$s\in S$. So $A\in\mathcal{I}_S(\mu)$.

(3) We have $(P\otimes\mu)(\Omega\times A)=\mu(A)$ for every $A\in\mathcal{A}$. So by (2) every measurable set $D$ with $T^{-1}(D)=D$ almost
everywhere is null or conull if and only if this holds for every set in $\mathcal{I}_S(\mu)$. The first condition says that $T$ is ergodic
({prf:ref}`thm-ergodicity-and-invariant-sets`(1)), and the second one that the action of $S$ is
({prf:ref}`prop-rules-for-the-almost-invariant-sigma-algebra`(3)).
:::

:::{prf:theorem} Random ergodic theorem
:label: thm-random-ergodic-theorem

Let a countable semigroup $S$ act on a probability space $(X,\mathcal{A},\mu)$ by maps that preserve $\mu$. Let $p$ be a probability measure
on $S$ such that the set $\{s\in S:p(\{s\})>0\}$ generates $S$ as a semigroup or, if $S$ is a group, as a group, and let
$P=\bigotimes_{n\in\mathbb{N}}p$ be the product measure on $\Omega=S^{\mathbb{N}}$. Let $V$ be a Banach space, and let $f\in L^1(\mu;V)$.
For almost every $(\omega,x)\in\Omega\times X$ with respect to $P\otimes\mu$,

$$
\frac1n\Big(f(x)+\sum_{k=1}^{n-1}f(\omega_{k-1}\cdots\omega_1\omega_0x)\Big)\to\mathbb{E}_\mu(f\mid\mathcal{I}_S(\mu))(x)\quad\text{as }n\to\infty .
$$
:::

:::{prf:proof}
Let $T$ be the map of {prf:ref}`thm-invariant-sets-of-random-products`, and let $F(\omega,x)=f(x)$. This function is integrable for
$P\otimes\mu$, and $F(T^k(\omega,x))=f(\omega_{k-1}\cdots\omega_0x)$ for $k\geq1$. By Birkhoff's ergodic theorem
({prf:ref}`thm-birkhoff-ergodic-theorem`) the averages converge almost everywhere to $\mathbb{E}_{P\otimes\mu}(F\mid\mathcal{I}_T)$. We show
that this function is equal almost everywhere to $G(\omega,x)=g(x)$, where $g=\mathbb{E}_\mu(f\mid\mathcal{I}_S(\mu))$.

For every $s\in S$ we have $g(sx)=g(x)$ for almost every $x$ ({prf:ref}`thm-functions-measurable-for-almost-invariant-sets`). Since $S$ is
countable, $G(T(\omega,x))=g(\omega_0x)=g(x)=G(\omega,x)$ for almost every $(\omega,x)$. By {prf:ref}`thm-almost-invariant-functions`(2)
there is an $\mathcal{I}_T$-measurable function $G'$ with $G'=G$ almost everywhere. Let $D\in\mathcal{I}_T$. By
{prf:ref}`thm-invariant-sets-of-random-products`(2) there is $A\in\mathcal{I}_S(\mu)$ with $D=\Omega\times A$ almost everywhere, and by
Fubini's theorem ({prf:ref}`thm-bochner-fubini`)

$$
\begin{aligned}
\int_DG'\,d(P\otimes\mu)&=\int_{\Omega\times A}G\,d(P\otimes\mu)=\int_Ag\,d\mu=\int_Af\,d\mu\\
&=\int_{\Omega\times A}F\,d(P\otimes\mu)=\int_DF\,d(P\otimes\mu) .
\end{aligned}
$$

So $G'$ is a conditional expectation of $F$ given $\mathcal{I}_T$, and conditional expectations are unique
({prf:ref}`thm-existence-of-conditional-expectations`(1)).
:::

So for almost every sequence $\omega$ the averages converge at almost every point $x$, and the limit does not depend on $\omega$. If the
action is ergodic, the limit is $\int f\,d\mu$. If the additive semigroup of the positive integers acts by the powers of a map and
$p(\{1\})=1$, the theorem is Birkhoff's ergodic theorem for this map, since the averages then do not depend on $\omega$.

(sec-eca-decomposition)=
## The ergodic decomposition

By the random ergodic theorem the number $\mu_x(B)$ is, for almost every $x$, the limit of the frequencies with which the random products
lead from $x$ into the set $B$. The proof of the next theorem shows that, for almost every $x$, this limit is the same at almost every point
for the measure $\mu_x$ itself, and this makes $\mu_x$ ergodic.

:::{prf:theorem} Ergodic decomposition for countable semigroups
:label: thm-ergodic-decomposition-for-countable-semigroups

Let a countable semigroup $S$ act on a standard Borel space $X$ by measurable maps, let $\mu$ be a probability measure on $X$ that is
invariant under $S$, and let $(\mu_x)_{x\in X}$ be its component measures. For almost every $x\in X$ the measure $\mu_x$ is invariant under
$S$ and ergodic for $S$.
:::

:::{prf:proof}
By {prf:ref}`prop-adjoining-an-identity-to-an-action` and {prf:ref}`prop-rules-for-the-almost-invariant-sigma-algebra`(4) we may adjoin an
identity element to $S$. So $S$ is not empty, and there is a probability measure $p$ on $S$ with $p(\{s\})>0$ for every $s\in S$. Let
$\Omega$ and $P$ be as in {prf:ref}`thm-random-ergodic-theorem`. The $\sigma$-algebra of $X$ is generated by countably many sets
({prf:ref}`prop-countably-generated`(3)). Their finite intersections, together with $X$, form a countable $\pi$-system $\mathcal{C}$ that
generates it. For $C\in\mathcal{C}$ and $n\geq1$ let

$$
a_n(C)(\omega,y)=\frac1n\Big(1_C(y)+\sum_{k=1}^{n-1}1_C(\omega_{k-1}\cdots\omega_1\omega_0y)\Big) .
$$

*Exceptional sets.* Let $C\in\mathcal{C}$, and let $N_C$ be the set of the pairs $(\omega,y)\in\Omega\times X$ for which $a_n(C)(\omega,y)$
does not converge to $\mu_y(C)$. The functions $a_n(C)$ are measurable, because they are the averages of a measurable function along the map
$T$ of {prf:ref}`thm-invariant-sets-of-random-products`. So $N_C$ is measurable ({prf:ref}`prop-coincidence-and-convergence-sets`). By
{prf:ref}`thm-random-ergodic-theorem`, $N_C$ is a null set of $P\otimes\mu$. By Tonelli's theorem and
{prf:ref}`thm-laws-of-the-component-measures`(2), applied to the measurable function $u(y)=P(\{\omega:(\omega,y)\in N_C\})$,

$$
\int(P\otimes\mu_x)(N_C)\,d\mu(x)=\int\int u\,d\mu_x\,d\mu(x)=\int u\,d\mu=(P\otimes\mu)(N_C)=0 .
$$

So $(P\otimes\mu_x)(N_C)=0$ for almost every $x$.

*Ergodicity.* By the first step, by {prf:ref}`thm-laws-of-the-component-measures`(5) for the functions $y\mapsto\mu_y(C)$, and by
{prf:ref}`thm-component-measures-are-invariant`, almost every $x\in X$ has the following properties: $\mu_x$ is invariant under $S$, and for
every $C\in\mathcal{C}$ we have $(P\otimes\mu_x)(N_C)=0$, and $\mu_y(C)=\mu_x(C)$ for $\mu_x$-almost every $y$. Let $x$ be such a point, and
let $\nu=\mu_x$. For every $C\in\mathcal{C}$ we have $a_n(C)(\omega,y)\to\nu(C)$ for almost every $(\omega,y)$ with respect to
$P\otimes\nu$. By {prf:ref}`thm-random-ergodic-theorem` for the measure $\nu$, the limit is also $\nu(C\mid\mathcal{I}_S(\nu))(y)$. So
$\nu(C\mid\mathcal{I}_S(\nu))=\nu(C)$ almost everywhere for $\nu$.

Let $A\in\mathcal{I}_S(\nu)$. Then $\nu(A\cap C)=\int_A\nu(C)\,d\nu=\nu(A)\nu(C)$ for every $C\in\mathcal{C}$. The two finite measures
$B\mapsto\nu(A\cap B)$ and $B\mapsto\nu(A)\nu(B)$ agree on $\mathcal{C}$, and so they are equal ({prf:ref}`thm-uniqueness-of-measures`). For
$B=A$ we obtain $\nu(A)=\nu(A)^2$. So $\nu(A)\in\{0,1\}$, and $\nu$ is ergodic by
{prf:ref}`prop-rules-for-the-almost-invariant-sigma-algebra`(3).
:::

Together with {prf:ref}`thm-laws-of-the-component-measures`(2) this gives the ergodic decomposition $\mu=\int\mu_x\,d\mu(x)$ of an invariant
probability measure $\mu$ as a mixture of ergodic ones. In particular, if a countable semigroup that acts on a standard Borel space by
measurable maps has an invariant probability measure, then it has an ergodic one. The next theorem says that there is only one such
decomposition.

:::{prf:theorem} Uniqueness of the ergodic decomposition
:label: thm-uniqueness-of-the-ergodic-decomposition

Let a countable semigroup $S$ act on a standard Borel space $X$ by measurable maps, let $\mu$ be a probability measure on $X$ that is
invariant under $S$, and let $(\mu_x)_{x\in X}$ be its component measures. Let $(Z,\pi)$ be a probability space, and let
$\kappa\colon Z\to\mathcal{P}(X)$ be a measurable map such that $\mu=\int\kappa(z)\,d\pi(z)$ and such that $\kappa(z)$ is ergodic for $S$
for almost every $z\in Z$.

1. For almost every $z\in Z$ we have $\mu_y=\kappa(z)$ for $\kappa(z)$-almost every $y\in X$.
1. The image of $\pi$ under $\kappa$ is equal to the image of $\mu$ under the map $x\mapsto\mu_x$, as a measure on $\mathcal{P}(X)$.
:::

:::{prf:proof}
(1) As in the proof of {prf:ref}`thm-ergodic-decomposition-for-countable-semigroups` we may assume that $S$ is not empty, and we choose $p$,
$\Omega$, $P$, and $\mathcal{C}$, and define the functions $a_n(C)$ and the null sets $N_C$ of $P\otimes\mu$ in the same way. By Tonelli's
theorem and {prf:ref}`thm-integrals-of-families-of-measures`(1),

$$
\int(P\otimes\kappa(z))(N_C)\,d\pi(z)=\int\int u\,d\kappa(z)\,d\pi(z)=\int u\,d\mu=(P\otimes\mu)(N_C)=0,
$$

where $u(y)=P(\{\omega:(\omega,y)\in N_C\})$. So for almost every $z\in Z$ the measure $\kappa(z)$ is ergodic, and
$(P\otimes\kappa(z))(N_C)=0$ for every $C\in\mathcal{C}$. Let $z$ have these properties, and let $C\in\mathcal{C}$. The sets in
$\mathcal{I}_S(\kappa(z))$ have the measure $0$ or $1$ for $\kappa(z)$. So the constant $\kappa(z)(C)$ is a conditional expectation of $1_C$
given $\mathcal{I}_S(\kappa(z))$, and $a_n(C)(\omega,y)\to\kappa(z)(C)$ for almost every $(\omega,y)$ with respect to $P\otimes\kappa(z)$,
by {prf:ref}`thm-random-ergodic-theorem`. The limit is also $\mu_y(C)$. So $\mu_y(C)=\kappa(z)(C)$ for $\kappa(z)$-almost every $y$
({prf:ref}`prop-null-sets-in-products`). Since $\mathcal{C}$ is countable, $\kappa(z)$-almost every $y$ satisfies this for every
$C\in\mathcal{C}$, and then $\mu_y=\kappa(z)$ by {prf:ref}`thm-uniqueness-of-measures`.

(2) Let $Q\subseteq\mathcal{P}(X)$ be measurable. The set $Q'=\{y\in X:\mu_y\in Q\}$ is measurable
({prf:ref}`prop-maps-into-space-of-measures`(1)). By (1), for almost every $z$ we have $\kappa(z)(Q')=1$ if $\kappa(z)\in Q$, and
$\kappa(z)(Q')=0$ otherwise. Hence $\mu(Q')=\int\kappa(z)(Q')\,d\pi(z)=\pi(\{z\in Z:\kappa(z)\in Q\})$.
:::

In particular, let $\mathcal{E}$ be a measurable subset of $\mathcal{P}(X)$ all of whose members are ergodic for $S$. By (2), for the
inclusion $\kappa$ of $\mathcal{E}$, two probability measures on $\mathcal{E}$ with the same mixture are equal.

The component measures were defined by means of $\mu$. For a countable semigroup they can be chosen for all invariant probability measures
at once.

:::{prf:theorem} Simultaneous ergodic decomposition
:label: thm-simultaneous-ergodic-decomposition-for-countable-semigroups

Let a countable semigroup $S$ act on a standard Borel space $X$ by measurable maps, and suppose that there is a probability measure on $X$
that is invariant under $S$. Let $\mathcal{E}_S(X)$ be the set of the probability measures on $X$ that are ergodic for $S$.

1. The set $\mathcal{E}_S(X)$ is a nonempty measurable subset of $\mathcal{P}(X)$.
1. There is a measurable map $\varepsilon\colon X\to\mathcal{E}_S(X)$ such that, for every probability measure $\mu$ on $X$ that is
   invariant under $S$, the measures $\varepsilon(x)$, $x\in X$, are component measures of $\mu$ for $S$.
:::

:::{prf:proof}
As in the proof of {prf:ref}`thm-ergodic-decomposition-for-countable-semigroups` we may adjoin an identity element to $S$. By
{prf:ref}`prop-adjoining-an-identity-to-an-action` and {prf:ref}`prop-rules-for-the-almost-invariant-sigma-algebra`(4) this changes neither
the invariant nor the ergodic probability measures, nor their almost invariant sets. We choose $p$, $\Omega$, $P$, and the countable
$\pi$-system $\mathcal{C}$, and define the measurable functions $a_n(C)$ in the same way. They do not depend on an invariant measure. For
$C\in\mathcal{C}$ and $x\in X$ let

$$
\varphi_C(x)=\int\limsup_{n\to\infty}a_n(C)(\omega,x)\,dP(\omega)\in[0,1] .
$$

The function $\varphi_C$ is measurable by {prf:ref}`prop-operations-on-measurable-functions`(3) and {prf:ref}`lem-measures-of-sections`.

*The components.* Let $\mu$ be an invariant probability measure on $X$, and let $(\mu_x)_{x\in X}$ be its component measures. Let
$C\in\mathcal{C}$. By {prf:ref}`thm-random-ergodic-theorem` we have $a_n(C)(\omega,x)\to\mu_x(C)$ for almost every $(\omega,x)$ with respect
to $P\otimes\mu$. So for $\mu$-almost every $x$ this holds for $P$-almost every $\omega$ ({prf:ref}`prop-null-sets-in-products`), and then
$\varphi_C(x)=\mu_x(C)$. Since $\mathcal{C}$ is countable, $\mu$-almost every $x$ satisfies

$$
\varphi_C(x)=\mu_x(C)\quad\text{for every }C\in\mathcal{C} .
$$

(1) By {prf:ref}`thm-ergodic-decomposition-for-countable-semigroups` the set $\mathcal{E}_S(X)$ is not empty. A measure
$\nu\in\mathcal{P}(X)$ is invariant if and only if $\nu(s^{-1}(C))=\nu(C)$ for every $s\in S$ and every $C\in\mathcal{C}$
({prf:ref}`thm-uniqueness-of-measures`). These are countably many conditions, and each of them defines a measurable subset of
$\mathcal{P}(X)$. So the set of the invariant probability measures is measurable. We show that an invariant $\nu\in\mathcal{P}(X)$ is
ergodic if and only if

$$
\nu(\{x\in X:\varphi_C(x)=\nu(C)\text{ for every }C\in\mathcal{C}\})=1 .
$$

Let $(\nu_x)_{x\in X}$ be the component measures of $\nu$. By the preceding step the condition says that, for $\nu$-almost every $x$,
$\nu_x(C)=\nu(C)$ for every $C\in\mathcal{C}$, that is, $\nu_x=\nu$ ({prf:ref}`thm-uniqueness-of-measures`). If $\nu$ is ergodic, this holds
by {prf:ref}`thm-component-measures-of-an-ergodic-measure`. Conversely, $\nu_x$ is ergodic for $\nu$-almost every $x$
({prf:ref}`thm-ergodic-decomposition-for-countable-semigroups`), and so $\nu$ is ergodic if $\nu_x=\nu$ for $\nu$-almost every $x$. The set
of the pairs $(\nu,x)\in\mathcal{P}(X)\times X$ with $\varphi_C(x)=\nu(C)$ for every $C\in\mathcal{C}$ is measurable
({prf:ref}`prop-operations-on-measurable-functions`(2)). Hence the left-hand side of the condition is a measurable function of
$\nu\in\mathcal{P}(X)$ by {prf:ref}`lem-integrals-against-a-kernel`(1), applied to the kernel $\nu\mapsto\nu$ from $\mathcal{P}(X)$ to $X$.
So $\mathcal{E}_S(X)$ is measurable.

(2) The space $X$ is isomorphic to a Polish space with its Borel sets. So $\mathcal{P}(X)$ is a standard Borel space by
{prf:ref}`thm-polish-space-of-measures`(3) and {prf:ref}`thm-borel-sets-of-space-of-measures`. The countable product $[0,1]^{\mathcal{C}}$
is a standard Borel space as well. The maps

$$
\begin{aligned}
\theta&\colon\mathcal{P}(X)\to[0,1]^{\mathcal{C}},&\nu&\mapsto(\nu(C))_{C\in\mathcal{C}},\\
\varphi&\colon X\to[0,1]^{\mathcal{C}},&x&\mapsto(\varphi_C(x))_{C\in\mathcal{C}},
\end{aligned}
$$

are measurable ({prf:ref}`prop-maps-into-products`(1)), and $\theta$ is injective ({prf:ref}`thm-uniqueness-of-measures`). By
{prf:ref}`thm-lusin-souslin` the set $E=\theta(\mathcal{E}_S(X))$ is measurable, and $\theta$ restricts to an isomorphism of measurable
spaces from $\mathcal{E}_S(X)$ to $E$. Let $e_0\in\mathcal{E}_S(X)$. For $x\in\varphi^{-1}(E)$ let $\varepsilon(x)$ be the measure
$e\in\mathcal{E}_S(X)$ with $\theta(e)=\varphi(x)$, and for the other $x\in X$ let $\varepsilon(x)=e_0$. The map
$\varepsilon\colon X\to\mathcal{E}_S(X)$ is measurable.

Let $\mu$ be an invariant probability measure on $X$ with the component measures $(\mu_x)_{x\in X}$. For $\mu$-almost every $x$ we have
$\varphi(x)=\theta(\mu_x)$ by the first step, and $\mu_x\in\mathcal{E}_S(X)$ by
{prf:ref}`thm-ergodic-decomposition-for-countable-semigroups`. For these $x$ we have $x\in\varphi^{-1}(E)$ and $\varepsilon(x)=\mu_x$. Let
$B\subseteq X$ be measurable. The measurable function $x\mapsto\varepsilon(x)(B)$ is equal $\mu$-almost everywhere to $x\mapsto\mu_x(B)$,
and this function is measurable for $\mathcal{I}_S(\mu)$ and a conditional expectation of $1_B$ given $\mathcal{I}_S(\mu)$. A measurable set
that is equal almost everywhere to a set in $\mathcal{I}_S(\mu)$ is itself in $\mathcal{I}_S(\mu)$, because the elements of $S$ preserve
$\mu$ ({prf:ref}`prop-nonsingular-maps`(2)). So $x\mapsto\varepsilon(x)(B)$ is also measurable for $\mathcal{I}_S(\mu)$. Hence the measures
$\varepsilon(x)$ are component measures of $\mu$.
:::

If $e\in\mathcal{E}_S(X)$, then $\varepsilon(x)=e$ for $e$-almost every $x\in X$, by
{prf:ref}`thm-component-measures-of-an-ergodic-measure`. So the ergodic probability measures are concentrated on the sets
$\{x\in X:\varepsilon(x)=e\}$. These are pairwise disjoint, and they are measurable, because the sets with one element are measurable in the
standard Borel space $\mathcal{P}(X)$.

:::{prf:corollary} Invariant measures of a countable semigroup as mixtures
:label: cor-mixtures-of-ergodic-measures-for-countable-semigroups

Let $S$, $X$, $\mathcal{E}_S(X)$, and $\varepsilon$ be as in {prf:ref}`thm-simultaneous-ergodic-decomposition-for-countable-semigroups`. The
map

$$
m\mapsto\int e\,dm(e)
$$

is a bijection from the set of the probability measures on $\mathcal{E}_S(X)$ onto the set of the probability measures on $X$ that are
invariant under $S$. Its inverse is $\mu\mapsto\varepsilon_{*}\mu$.
:::

:::{prf:proof}
Let $m$ be a probability measure on $\mathcal{E}_S(X)$. The mixture $\mu=\int e\,dm(e)$ is a probability measure
({prf:ref}`thm-integrals-of-families-of-measures`(2)), and it is invariant, since

$$
\mu(s^{-1}(A))=\int e(s^{-1}(A))\,dm(e)=\int e(A)\,dm(e)=\mu(A)
$$

for every $s\in S$ and every measurable set $A\subseteq X$. The measures $\varepsilon(x)$ are component measures of $\mu$. So
{prf:ref}`thm-uniqueness-of-the-ergodic-decomposition`(2), for the inclusion $\kappa$ of $\mathcal{E}_S(X)$ in $\mathcal{P}(X)$, says that
$m=\varepsilon_{*}\mu$. Conversely, let $\mu$ be an invariant probability measure on $X$. Then

$$
\int e\,d(\varepsilon_{*}\mu)(e)=\int\varepsilon(x)\,d\mu(x)=\mu
$$

by {prf:ref}`thm-integrals-of-families-of-measures`(5) and {prf:ref}`thm-laws-of-the-component-measures`(2). So the two maps are inverse to
each other.
:::

For a single map see {prf:ref}`thm-simultaneous-ergodic-decomposition` and {prf:ref}`thm-mixtures-of-ergodic-measures`. There the map
$\varepsilon$ is measurable for the $\sigma$-algebra of the invariant sets of the map.

A Polish group has a countable dense subgroup, and by {prf:ref}`thm-sets-invariant-under-a-dense-set` such a subgroup has the same almost
invariant sets. So the results for countable groups extend to Polish groups, and in particular to the locally compact groups with a
countable base.

:::{prf:theorem} Ergodic decomposition for Polish groups
:label: thm-ergodic-decomposition-for-polish-groups

Let $G$ be a Polish group, let $X$ be a standard Borel space on which $G$ acts such that the map $G\times X\to X$, $(g,x)\mapsto gx$, is a
Borel map, and let $\mu$ be a probability measure on $X$ that is invariant under $G$.

1. If $\Gamma$ is a dense subgroup of $G$, then $\mathcal{I}_\Gamma(\mu)=\mathcal{I}_G(\mu)$. So $\mu$ has the same component measures for
   $\Gamma$ and for $G$.
1. Let $(\mu_x)_{x\in X}$ be the component measures of $\mu$ for $G$. For almost every $x\in X$ the measure $\mu_x$ is invariant under $G$
   and ergodic for $G$.
:::

:::{prf:proof}
By {prf:ref}`thm-topological-realisation` there is a Polish topology on $X$ that generates the $\sigma$-algebra of $X$ and for which the
action of $G$ is continuous. We fix it. The finite measure $\mu$ is inner regular ({prf:ref}`thm-tightness-polish`(1)).

(1) Let $A\in\mathcal{I}_\Gamma(\mu)$. The set of the elements $g\in G$ with $g^{-1}(A)=A$ almost everywhere contains $\Gamma$, and it is
closed by {prf:ref}`thm-sets-invariant-under-a-dense-set`(1). So it is $G$, and $A\in\mathcal{I}_G(\mu)$. The other inclusion is clear.

(2) Since $G$ is separable, it has a countable dense subset, and the subgroup $\Gamma$ that this set generates is countable and dense. By
(1) and {prf:ref}`thm-ergodic-decomposition-for-countable-semigroups`, for almost every $x$ the measure $\nu=\mu_x$ is invariant under
$\Gamma$ and ergodic for $\Gamma$. Let $\nu$ be such a measure. The elements of $G$ that preserve $\nu$ form a closed set
({prf:ref}`prop-elements-that-preserve-a-finite-measure`), which contains $\Gamma$. So $\nu$ is invariant under $G$. Since
$\mathcal{I}_G(\nu)\subseteq\mathcal{I}_\Gamma(\nu)$, the measure $\nu$ is ergodic for $G$ by
{prf:ref}`prop-rules-for-the-almost-invariant-sigma-algebra`(3).
:::

The decomposition into ergodic measures of $G$ is unique in the sense of {prf:ref}`thm-uniqueness-of-the-ergodic-decomposition`, because, by
{prf:ref}`thm-dense-subgroups-act-ergodically` for a topology as in the proof, an ergodic probability measure of $G$ is ergodic for every
dense subgroup of $G$. For an arbitrary group of measurable maps the theorem fails, even if every element moves only finitely many points.
This is item (3) of the following example. By {prf:ref}`ex-almost-invariant-sets-without-invariant-versions`(2) the group in this item is a
standard Borel group, and its action is a Borel action. So the theorem does not extend to all standard Borel groups. Item (4) shows that
almost invariant sets cannot be replaced by invariant sets for all Polish groups.

:::{prf:example} Ergodic components
:label: ex-ergodic-components

1. Let every element of a semigroup $S$ act as the identity map on a standard Borel space $X$, and let $\mu\in\mathcal{P}(X)$. Every
   measurable set is invariant, and $\mu_x=\delta_x$ for almost every $x\in X$.
1. Let a finite group $G$ act on a standard Borel space $X$ by measurable maps, and let $\mu\in\mathcal{P}(X)$ be invariant under $G$. Then
   $\mu_x=\frac1{|G|}\sum_{g\in G}\delta_{gx}$ for almost every $x\in X$.
1. Let $G$ be the group of all bijections $g$ of $[0,1]$ such that $gx\neq x$ for only finitely many $x\in[0,1]$. Lebesgue measure on
   $[0,1]$ is invariant under $G$, and its component measures are $\mu_x=\delta_x$ for almost every $x$. They are not invariant under $G$.
   No probability measure on the Borel sets of $[0,1]$ is ergodic for $G$.
1. Let the group $S_\infty$ of all permutations of $\mathbb{N}$ act on $X=\{0,1\}^{\mathbb{N}}$ by $(gx)_n=x_{g^{-1}(n)}$. For $0<r<1$ let
   $\beta_r$ be the product measure on $X$ for which each coordinate has the value $1$ with the probability $r$. Let $0<p<q<1$, and let
   $\mu=\frac12(\beta_p+\beta_q)$. This measure is invariant under $S_\infty$, and every measurable set $A\subseteq X$ with $g^{-1}(A)=A$
   for all $g\in S_\infty$ is null or conull for $\mu$. But $\mu$ is not ergodic. The measures $\beta_p$ and $\beta_q$ are ergodic, and
   there is a measurable set $A_p$ with $\mu(A_p)=\frac12$ such that $\mu_x=\beta_p$ for almost every $x\in A_p$ and $\mu_x=\beta_q$ for
   almost every $x\in X\setminus A_p$.
:::

:::{prf:proof}
(1) For every measurable set $B$ we have $\delta_x(B)=1_B(x)$, and $1_B$ is its own conditional expectation given the $\sigma$-algebra of
all measurable sets. So the claim follows from {prf:ref}`thm-laws-of-the-component-measures`(4).

(2) Let $\nu_x=\frac1{|G|}\sum_{g\in G}\delta_{gx}$, and let $B\subseteq X$ be measurable. The function
$x\mapsto\nu_x(B)=\frac1{|G|}\sum_g1_B(gx)$ is measurable, and it has the same value at $x$ and at $hx$ for every $h\in G$. So it is
measurable for $\mathcal{I}_G(\mu)$. For $A\in\mathcal{I}_G(\mu)$ we have

$$
\begin{aligned}
\int_A\nu_x(B)\,d\mu(x)&=\frac1{|G|}\sum_{g\in G}\mu(A\cap g^{-1}(B))\\
&=\frac1{|G|}\sum_{g\in G}\mu(g^{-1}(A)\cap g^{-1}(B))=\mu(A\cap B) .
\end{aligned}
$$

So $\nu_x(B)=\mu(B\mid\mathcal{I}_G(\mu))(x)$ for almost every $x$, and the claim follows from
{prf:ref}`thm-laws-of-the-component-measures`(4).

(3) Lebesgue measure is invariant, and every Borel set is almost invariant for it, by
{prf:ref}`ex-almost-invariant-sets-without-invariant-versions`(2). So the component measures are the same as in (1). The measure $\delta_x$
is not invariant, because some $g\in G$ moves $x$. Let $\nu$ be a probability measure on the Borel sets of $[0,1]$ that is invariant under
$G$. Any two points are exchanged by an element of $G$, and so all points have the same measure, which is $0$. Hence finite sets are null
sets, and every Borel set is almost invariant for $\nu$. The function $t\mapsto\nu([0,t])$ is continuous, because points are null sets, and
it has the values $0$ at $0$ and $1$ at $1$. So $\nu([0,t])=\frac12$ for some $t$, and $\nu$ is not ergodic.

(4) Let $0<r<1$, and let $g\in S_\infty$. The image of $\beta_r$ under $x\mapsto gx$ has the values of $\beta_r$ on the sets that are given
by conditions on finitely many coordinates. So $\beta_r$ is invariant under $S_\infty$ ({prf:ref}`thm-infinite-product-measures`), and $\mu$
is invariant.

Let $A_r$ be the set of the points $x\in X$ with $\frac1n\sum_{k<n}x_k\to r$. By the strong law of large numbers
({prf:ref}`thm-strong-law-of-large-numbers`) $\beta_r(A_r)=1$. Let $X_0$ be the set of the sequences $x\in X$ in which both $0$ and $1$
occur infinitely often. It contains $A_r$, because $0<r<1$, and so $\mu(X_0)=1$. For $x,y\in X_0$ there is a permutation of $\mathbb{N}$
that maps $\{n:x_n=1\}$ onto $\{n:y_n=1\}$, and it maps $x$ to $y$. So a set that is invariant under $S_\infty$ contains $X_0$ or is
disjoint from it, and if it is measurable, then it is null or conull for $\mu$.

The set $A_p$ is disjoint from $A_q$. So it has the measure $1$ for $\beta_p$ and $0$ for $\beta_q$, and so has $g^{-1}(A_p)$ for every
$g\in S_\infty$. So $A_p$ is almost invariant for $\mu$, and $\mu(A_p)=\frac12$. Hence $\mu$ is not ergodic.

The measure $\beta_r$ is ergodic. To see this, let $A\subseteq X$ be measurable and almost invariant for $\beta_r$, and let $\varepsilon>0$.
By {prf:ref}`thm-approximation-by-generators` there are $n$ and a set $C$ that is given by a condition on the coordinates
$x_0,\dots,x_{n-1}$ such that $\beta_r(A\mathbin{\triangle}C)<\varepsilon$. Let $g$ be the permutation that exchanges $k$ and $n+k$ for
$k<n$ and fixes all other numbers. The set $g^{-1}(C)$ is given by a condition on the coordinates $x_n,\dots,x_{2n-1}$. So
$\beta_r(C\cap g^{-1}(C))=\beta_r(C)\beta_r(g^{-1}(C))=\beta_r(C)^2$. We have $\beta_r(g^{-1}(A)\mathbin{\triangle}g^{-1}(C))<\varepsilon$
and $g^{-1}(A)=A$ almost everywhere. Hence $\beta_r(A)$ differs from $\beta_r(C\cap g^{-1}(C))=\beta_r(C)^2$ by less than $2\varepsilon$,
and $\beta_r(C)^2$ differs from $\beta_r(A)^2$ by less than $2\varepsilon$. Since $\varepsilon$ is arbitrary, $\beta_r(A)=\beta_r(A)^2$, and
$\beta_r(A)\in\{0,1\}$.

Let $\nu_x=\beta_p$ for $x\in A_p$, and $\nu_x=\beta_q$ for $x\in X\setminus A_p$. For a measurable set $B$ the function $x\mapsto\nu_x(B)$
is measurable for $\mathcal{I}_{S_\infty}(\mu)$. Let $A\in\mathcal{I}_{S_\infty}(\mu)$. This set is almost invariant for $\beta_p$ and for
$\beta_q$, by {prf:ref}`prop-rules-for-the-almost-invariant-sigma-algebra`(2), and so $\beta_p(A)$ and $\beta_q(A)$ are $0$ or $1$. Hence

$$
\begin{aligned}
\int_A\nu_x(B)\,d\mu(x)&=\tfrac12\beta_p(A)\beta_p(B)+\tfrac12\beta_q(A)\beta_q(B)\\
&=\tfrac12\beta_p(A\cap B)+\tfrac12\beta_q(A\cap B)=\mu(A\cap B) .
\end{aligned}
$$

So $\nu_x=\mu_x$ for almost every $x$ by {prf:ref}`thm-laws-of-the-component-measures`(4).
:::

The action in (4) is continuous. So the measure $\mu$ has ergodic component measures also by
{prf:ref}`thm-ergodic-decomposition-for-polish-groups`, although all measurable invariant sets are null or conull for it. That $\beta_r$ is
ergodic for the permutations that move only finitely many numbers is a case of the Hewitt–Savage zero-one law
({prf:ref}`thm-hewitt-savage`). The proof above uses only
permutations of this kind.

% history

The history of the ergodic decomposition for a single map is told on [](#sec-ergodic-measures-ergodic-decomposition). In 1932 von Neumann
decomposed every flow that preserves a finite measure on a complete separable metric space, after passing to an equivalent flow, into
ergodic flows (Satz 2, pp. 617–618 of {cite}`vonNeumann1932Operatorenmethode`). A note of Varadarajan of 1962 turns to groups. For a
countable group that acts on a standard Borel space and has an invariant probability measure it announces that the conditional expectations
given the invariant sets can be chosen in the same way for all invariant probability measures, that they are given by a map of the space,
without a set that is null for all these measures, onto the set of the ergodic probability measures, and that every invariant probability
measure is the mixture of the ergodic ones for exactly one probability measure on their set (Theorems 2 to 4, pp. 347–348 of
{cite}`Varadarajan1962`). A remark that was added in proof says that the results have been extended to separable locally compact groups (p.
350 of {cite}`Varadarajan1962`). Varadarajan's paper of 1963 has such a map and the unique representation as a mixture for locally compact
groups with a countable base (Theorem 4.2, p. 208, and Theorem 4.4, p. 211 of {cite}`Varadarajan1963`). For such groups, among them the
countable ones, {prf:ref}`thm-ergodic-decomposition-for-countable-semigroups`, {prf:ref}`thm-uniqueness-of-the-ergodic-decomposition`, and
{prf:ref}`thm-ergodic-decomposition-for-polish-groups` follow from these results. For countable groups
{prf:ref}`thm-simultaneous-ergodic-decomposition-for-countable-semigroups` and
{prf:ref}`cor-mixtures-of-ergodic-measures-for-countable-semigroups` follow from the theorems of the note of 1962. According to the paper of
1963, Farrell had reached results that are close to some of its own (pp. 191–192 of {cite}`Varadarajan1963`); Farrell's paper is of 1962
{cite:p}`Farrell1962`, and we have not seen it. Kallenberg credits to both of them the insight that the $\sigma$-algebra of the invariant
sets is the basis of the decomposition (p. 877 of {cite}`Kallenberg2021`), and proves the theorem for measurable actions of $\mathbb{R}^d$
(Proposition 25.22 and Theorem 25.24, pp. 573–575 of {cite}`Kallenberg2021`).

For measures that are only quasi-invariant, Greschonig and Schmidt state the ergodic decomposition for Borel actions of locally compact
groups with a countable base on standard Borel spaces, and they call it a part of the folklore (Theorem 1.1, pp. 495–496 of
{cite}`GreschonigSchmidt2000`). They define ergodic measures by the sets that are invariant up to null sets, as here. Their paper of 2000
has two proofs for countable groups. For such a group they find one map from the space to the ergodic measures that gives the conditional
expectations given the invariant sets, for all quasi-invariant probability measures with the same Radon–Nikodym derivatives (Theorem 1.5,
pp. 497–498 of {cite}`GreschonigSchmidt2000`). They sketch the extension to locally compact groups by means of a countable dense subgroup
(p. 496, and Proposition 5.1 and Theorem 5.2, pp. 511–512 of {cite}`GreschonigSchmidt2000`). The proof of
{prf:ref}`thm-ergodic-decomposition-for-polish-groups` makes the same reduction.

According to Yoshimoto, Pitt proved the first random ergodic theorem in 1942, and Ulam and von Neumann found it independently (pp. 1–2 of
{cite}`Yoshimoto2013`). In Pitt's theorem one of two bijective maps that preserve a finite measure is applied at each step, and the choices
are independent, with fixed probabilities. For almost every sequence of choices the averages of an integrable function converge almost
everywhere, and also in $L^p$ if the function is in $L^p$ (Theorem 8, pp. 342–343 of {cite}`Pitt1942`); the theorem does not say what the
limit is. Pitt adds that the proof applies, with trivial changes, to a random choice from a set of maps that carries a measure (p. 342 of
{cite}`Pitt1942`). Ulam and von Neumann announced the theorem in 1945 in an abstract, which we have not seen {cite:p}`UlamvonNeumann1945`,
and their proof was not published (p. 247 of {cite}`Kakutani1951`). Kakutani's paper of 1951 has a measurable family of bijective maps that
preserve a probability measure, and a probability measure on the set of the parameters. It proves that for almost every sequence of
parameters the averages of a function in $L^p$, with $p\geq1$, along the random products converge almost everywhere and in $L^p$ (Theorem 1,
p. 249 of {cite}`Kakutani1951`). The proof applies the ergodic theorems to one map of a product space, which is the analogue of the map $T$
of {prf:ref}`thm-invariant-sets-of-random-products` for sequences that are indexed by the integers (pp. 248–250 of {cite}`Kakutani1951`).
The family is called ergodic if every measurable set that almost every map of the family changes only by a null set is null or conull, and
Kakutani proves that this holds if and only if the map of the product space is ergodic (p. 250 and Theorem 3, p. 258 of
{cite}`Kakutani1951`).

In 1954 Ryll-Nardzewski gave a short proof for maps that need not be bijective, with sequences that are indexed by the positive integers,
that is, with the map $T$. The paper shows that a measurable function on the product space that is almost invariant under the map of this
space depends only on the point of the original space, up to a null set, and is almost invariant under almost every map of the family. Hence
the limit of the averages of an integrable function does not depend on the parameters, and the family is ergodic if and only if the map of
the product space is (pp. 298–301 of {cite}`RyllNardzewski1954`). For countably many maps these are the main parts of
{prf:ref}`thm-invariant-sets-of-random-products`. {prf:ref}`thm-random-ergodic-theorem` treats countably many maps, writes the limit as a
conditional expectation, and admits functions with values in a Banach space.

For groups that are not locally compact the invariant sets can be too few. Bufetov reports an example of Kolmogorov, with a reference to a
paper of Fomin of 1950: the group of all permutations of the integers acts on the sequences of zeros and ones that are indexed by the
integers, and every invariant set is null or conull for the mean of two different Bernoulli measures without atoms, although this mean is
not an extreme point of the set of the invariant probability measures (Sections 1.3.2 and 5.1 of the arXiv version of {cite}`Bufetov2014`).
{prf:ref}`ex-ergodic-components`(4) is of this kind. The note of Varadarajan of 1962 already refers to an example of Kolmogorov, with the
same reference, and says that it indicates that the decomposition may fail for groups that are not countable (p. 349 of
{cite}`Varadarajan1962`). We have not seen the paper of Fomin {cite:p}`Fomin1950`.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. The main files are in the directory `TauCeti/Dynamics/Ergodic/Action`
(by the Tau Ceti contributors, as are all files of Tau Ceti that are named here). The $\sigma$-algebra of the almost invariant sets is
defined in `AEInvariants.lean`, its behaviour under products is in `AEInvariants/Prod.lean` and under the adjunction of an identity element
in `WithOne.lean`, and the component measures are in `ComponentKernel.lean`. There a set acts on the space, without a multiplication, and
the component measures are defined for finite measures. They are the values of the kernel `condExpKernel` of
`Mathlib/Probability/Kernel/Condexp.lean` (by Rémy Degenne), and the last of their laws is stated for this kernel in
`TauCeti/Probability/Kernel/ConditionalExpectation.lean`. That an almost invariant set is equal almost everywhere to an invariant one is
proved for countable groups in `TauCeti/MeasureTheory/Group/CountableAction.lean`. The invariant sets of random products, the random ergodic
theorem, the ergodicity of the component measures of an action, the uniqueness of the decomposition, one decomposition for all invariant
measures, and the theorem on Polish groups are not in these files; for a single map the ergodicity of the components is proved in
`TauCeti/Probability/Ergodic/Decomposition.lean`. That an ergodic measure is not a mixture of other invariant measures is proved in
`TauCeti/MeasureTheory/Group/ErgodicExtreme.lean`. A theorem of `TauCeti/Probability/Ergodic/Bernoulli/Action.lean` contains the ergodicity
of the product measures in {prf:ref}`ex-ergodic-components`(4).
