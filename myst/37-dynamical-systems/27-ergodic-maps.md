(sec-ergodic-maps)=
# Ergodic maps

A map that preserves a measure is called ergodic if the space cannot be divided into two invariant measurable sets of positive measure. For
example, a permutation of a finite set with the uniform measure is ergodic if and only if it consists of a single cycle. The rotation of a
circle by a rational multiple of the full angle is not ergodic, because some sets made of finitely many short arcs are invariant under it.
Every measurable real function that is invariant under an ergodic map is constant almost everywhere, and two different ergodic probability
measures of the same map live on disjoint sets.

This page contains, as its main results, the theorem that ergodicity can be tested on the sets that are equal to their preimages, without an
exceptional null set ({prf:ref}`thm-ergodicity-and-invariant-sets`); the theorem that a given set of positive measure is visited infinitely
often by almost every orbit of a conservative ergodic map ({prf:ref}`thm-orbits-of-ergodic-maps`); the description of ergodicity by
invariant functions ({prf:ref}`thm-ergodicity-and-invariant-functions`); the invariance of the density of one invariant measure with respect
to another ({prf:ref}`thm-density-of-an-invariant-measure`); and the theorem that an ergodic finite measure is, up to a factor, the only
invariant measure that is absolutely continuous with respect to it ({prf:ref}`thm-invariant-measures-absolutely-continuous-to-ergodic`).

It also contains the definition of ergodic and quasi-ergodic maps ({prf:ref}`def-ergodic-map`); sets that a map sends into themselves
({prf:ref}`prop-subinvariant-sets-of-ergodic-maps`); the rules for changes of the measure, inverses, and iterates
({prf:ref}`prop-rules-for-ergodic-maps`) and for factors ({prf:ref}`prop-factors-of-ergodic-maps`); the invariance of the absolutely
continuous and the singular part of an invariant measure ({prf:ref}`prop-lebesgue-decomposition-of-invariant-measures`); the mutual
singularity of ergodic measures, for finite measures ({prf:ref}`cor-ergodic-measures-are-mutually-singular`) and for $\sigma$-finite
measures of a bijective map ({prf:ref}`prop-ergodic-measures-of-bijective-maps`); and examples ({prf:ref}`ex-ergodic-maps` and
{prf:ref}`ex-densities-of-infinite-invariant-measures`).

**Conventions.** The conventions are those of [](#sec-measure-preserving-maps) and [](#sec-conservative-maps-recurrence). In particular
$\mathcal{A}_\mu$ is the domain of the completion of a measure $\mu$ on $\mathcal{A}$, and $\mu(A)$ is also written for the value of the
completion at $A\in\mathcal{A}_\mu$; $\mathbb{N}=\{0,1,2,\dots\}$; and $T^{-n}(A)$ is the preimage of $A$ under the $n$th iterate $T^n$ of a
map $T\colon X\to X$. The measure with the density $f$ with respect to $\nu$ is written $f\nu$.

(sec-em-definition)=
## Ergodicity and invariant sets

:::{prf:definition} Ergodic and quasi-ergodic maps
:label: def-ergodic-map

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $T\colon X\to X$ be nonsingular for $\mu$.

1. A set $A\in\mathcal{A}_\mu$ is *invariant* under $T$ if $T^{-1}(A)=A$, and *almost invariant* if $T^{-1}(A)=A$ almost everywhere.
1. The map $T$ is *quasi-ergodic* for $\mu$ if $\mu(A)=0$ or $\mu(X\setminus A)=0$ for every almost invariant set $A\in\mathcal{A}_\mu$.
1. The map $T$ is *ergodic* for $\mu$, and the measure $\mu$ is *ergodic* for $T$, if $T$ preserves $\mu$ and is quasi-ergodic for $\mu$.
1. A set $A\in\mathcal{A}_\mu$ is *conull* if $\mu(X\setminus A)=0$. A map on $X$ is *constant almost everywhere* if it is equal almost
   everywhere to a constant map.
:::

Both notions are often called ergodic, and quasi-ergodic maps are then called ergodic nonsingular maps. Here the word ergodic is reserved
for maps that preserve the measure. The zero measure is ergodic for every measurable map. Often only probability measures are called
ergodic, which excludes it. The word quasi-ergodic also has an older meaning: a flow is called quasi-ergodic if it has a dense orbit.

:::{prf:theorem} Ergodicity and invariant sets
:label: thm-ergodicity-and-invariant-sets

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $T\colon X\to X$ be nonsingular for $\mu$.

1. The map $T$ is quasi-ergodic for $\mu$ if and only if $\mu(A)=0$ or $\mu(X\setminus A)=0$ for every $A\in\mathcal{A}$ with $T^{-1}(A)=A$.
1. Let $T$ preserve $\mu$, and let $\mu(X)=1$. If $T$ is ergodic, then $\mu(A)\in\{0,1\}$ for every almost invariant set
   $A\in\mathcal{A}_\mu$. Conversely $T$ is ergodic if $\mu(A)\in\{0,1\}$ for every $A\in\mathcal{A}$ with $T^{-1}(A)=A$.
:::

:::{prf:proof}
(1) An invariant set in $\mathcal{A}$ is almost invariant, so the condition is necessary. Conversely, let $A\in\mathcal{A}_\mu$ be almost
invariant. By {prf:ref}`thm-almost-invariant-sets` there is $B\in\mathcal{A}$ with $T^{-1}(B)=B$ that is equal to $A$ almost everywhere. If
the condition holds, then $B$ is null or conull, and so is $A$.

(2) If $\mu(X)=1$, then $\mu(X\setminus A)=0$ means that $\mu(A)=1$. So the claims follow from the definition and from (1).
:::

A set $A$ with $T^{-1}(A)=A$ contains, with a point $x$, every point $y$ such that $T^m(x)=T^n(y)$ for some $m,n\in\mathbb{N}$, and the sets
$A\subseteq X$ with $T^{-1}(A)=A$ are the unions of classes of this equivalence relation. If $T$ is bijective, the classes are the orbits of
the action of the group $\mathbb{Z}$ by the powers of $T$. So for a Borel isomorphism $T$ of a standard Borel space and a Borel probability
measure for which $T$ is nonsingular, the theorem says that $T$ is quasi-ergodic if and only if the measure is ergodic for the equivalence
relation whose classes are these orbits; compare {prf:ref}`def-ergodic`, where ergodicity is a property of a measure and an equivalence
relation. If $T$ preserves an atomless probability measure on such a space, then $T$ is ergodic if and only if this action of $\mathbb{Z}$
is ergodic; compare {prf:ref}`def-pmp-actions`.

:::{prf:proposition} Sets that a map sends into themselves
:label: prop-subinvariant-sets-of-ergodic-maps

Let $(X,\mathcal{A},\mu)$ be a measure space, let $T\colon X\to X$ be quasi-ergodic for $\mu$, and let $A\in\mathcal{A}_\mu$ be a set such
that $T^{-1}(A)\subseteq A$ almost everywhere, or $A\subseteq T^{-1}(A)$ almost everywhere, or $T(A)\subseteq A$ almost everywhere. Suppose
that one of the following holds:

1. $T$ preserves $\mu$, and $\mu(A)<\infty$;
1. $T$ is conservative for $\mu$.

Then $\mu(A)=0$ or $\mu(X\setminus A)=0$.
:::

:::{prf:proof}
If $T(A)\setminus A$ is negligible, then so is $A\setminus T^{-1}(A)$, which is contained in $T^{-1}(T(A)\setminus A)$. So the third
condition implies the second one, and it is enough to show that $A$ is almost invariant in the first two cases.

Suppose that (1) holds. The sets $A$ and $T^{-1}(A)$ have the same finite measure by {prf:ref}`prop-measures-of-preimages`(1). If one of
them is contained in the other almost everywhere, their difference is therefore a null set, and they are equal almost everywhere. Under the
hypothesis (2) the set $A$ is almost invariant by {prf:ref}`thm-conservative-criteria`(d) and (e).
:::

Some hypothesis of this kind is needed. The map $x\mapsto x+1$ of $\mathbb{Z}$ is ergodic for counting measure
({prf:ref}`ex-ergodic-maps`(3)) and maps $\mathbb{N}$ into itself, but neither $\mathbb{N}$ nor its complement is a null set.

:::{prf:theorem} Orbits of ergodic maps
:label: thm-orbits-of-ergodic-maps

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $T\colon X\to X$ be nonsingular for $\mu$. The following are equivalent:

- (a) $T$ is quasi-ergodic and conservative for $\mu$;
- (b) for every $A\in\mathcal{A}$ with $\mu(A)>0$ and almost every $x\in X$ we have $T^n(x)\in A$ for infinitely many $n\in\mathbb{N}$.

In particular (b) holds if $\mu$ is finite and $T$ is ergodic for $\mu$.
:::

:::{prf:proof}
Let (a) hold, and let $A\in\mathcal{A}$ with $\mu(A)>0$. The set $V=\bigcup_{n\geq0}T^{-n}(A)$ satisfies $T^{-1}(V)\subseteq V$ and
$\mu(V)\geq\mu(A)>0$. By {prf:ref}`prop-subinvariant-sets-of-ergodic-maps` we have $\mu(X\setminus V)=0$. So for almost every $x$ there is
$k$ with $T^k(x)\in A$, and (b) follows from {prf:ref}`thm-poincare-recurrence`(2).

Let (b) hold. If $A\in\mathcal{A}$ has positive measure, then almost every point of $A$ returns to $A$. So $T$ is conservative by
{prf:ref}`thm-conservative-criteria`. Let $B\in\mathcal{A}$ with $T^{-1}(B)=B$ and $\mu(B)>0$. For almost every $x\in X$ there is $n$ with
$T^n(x)\in B$, and then $x\in T^{-n}(B)=B$. So $\mu(X\setminus B)=0$, and $T$ is quasi-ergodic by
{prf:ref}`thm-ergodicity-and-invariant-sets`(1). A map that preserves a finite measure is conservative by
{prf:ref}`thm-finite-invariant-measures-are-conservative`(2).
:::

(sec-em-rules)=
## Rules for ergodic maps

:::{prf:proposition} Changes of the measure, inverses, and iterates
:label: prop-rules-for-ergodic-maps

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $T\colon X\to X$ be a measurable map.

1. If $T$ is quasi-ergodic for $\mu$ and nonsingular for a measure $\nu$ on $\mathcal{A}$ with $\nu\ll\mu$, then $T$ is quasi-ergodic for
   $\nu$. If $T$ is ergodic for $\mu$, then it is ergodic for $c\mu$ for every $c\in[0,\infty]$.
1. Let $T$ be bijective, and let $T^{-1}$ be measurable. If $T$ is quasi-ergodic for $\mu$ and $T^{-1}$ is nonsingular for $\mu$, then
   $T^{-1}$ is quasi-ergodic for $\mu$. If $T$ is ergodic for $\mu$, then so is $T^{-1}$.
1. Let $n\in\mathbb{N}$. If $T$ is nonsingular for $\mu$ and $T^n$ is quasi-ergodic for $\mu$, then $T$ is quasi-ergodic for $\mu$. If $T$
   preserves $\mu$ and $T^n$ is ergodic for $\mu$, then $T$ is ergodic for $\mu$.
:::

:::{prf:proof}
(1) Let $A\in\mathcal{A}$ with $T^{-1}(A)=A$. One of the sets $A$ and $X\setminus A$ is a null set of $\mu$, and hence of $\nu$. So the
first statement follows from {prf:ref}`thm-ergodicity-and-invariant-sets`(1). It implies the second one, because $c\mu\ll\mu$ and $T$
preserves $c\mu$ by {prf:ref}`prop-rules-for-measure-preserving-maps`(6).

(2) A set $A\in\mathcal{A}$ that is equal to its preimage $T(A)$ under $T^{-1}$ satisfies $T^{-1}(A)=A$, and so it is null or conull if $T$
is quasi-ergodic. The first statement follows from this with {prf:ref}`thm-ergodicity-and-invariant-sets`(1). If $T$ is ergodic, then
$T^{-1}$ preserves $\mu$ by {prf:ref}`prop-rules-for-measure-preserving-maps`(4), and so it is nonsingular, and the second statement follows
from the first one.

(3) If $A\in\mathcal{A}_\mu$ is almost invariant under $T$, then $T^{-n}(A)=A$ almost everywhere by {prf:ref}`prop-nonsingular-maps`(3). So
$A$ is almost invariant under $T^n$, and it is null or conull.
:::

The converse of (3) fails: the exchange of two points is ergodic for the uniform measure, but its square, the identity, is not
({prf:ref}`ex-ergodic-maps`(2)).

:::{prf:proposition} Factors of ergodic maps
:label: prop-factors-of-ergodic-maps

Let $\varphi\colon X\to Y$ be a measure-preserving map between the measure spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$, and let
$T\colon X\to X$ and $S\colon Y\to Y$ be measurable maps with $\varphi(T(x))=S(\varphi(x))$ for almost every $x\in X$.

1. If $T$ is quasi-ergodic for $\mu$, then $S$ is quasi-ergodic for $\nu$. If $T$ is ergodic for $\mu$, then $S$ is ergodic for $\nu$.
1. Let $\varphi$ be bijective, and let $\varphi^{-1}$ be measurable. Then $T$ is quasi-ergodic for $\mu$ if and only if $S$ is quasi-ergodic
   for $\nu$, and $T$ is ergodic for $\mu$ if and only if $S$ is ergodic for $\nu$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-images-of-invariant-measures` the map $S$ is nonsingular for $\nu=\varphi_{*}\mu$, and it preserves $\nu$ if $T$
preserves $\mu$. Let $B\in\mathcal{B}$ with $S^{-1}(B)=B$. Then

$$
T^{-1}(\varphi^{-1}(B))=\varphi^{-1}(S^{-1}(B))=\varphi^{-1}(B)
$$

almost everywhere. So $\varphi^{-1}(B)$ or $\varphi^{-1}(Y\setminus B)$ is a null set, and hence $B$ or $Y\setminus B$ is one. The claim
follows with {prf:ref}`thm-ergodicity-and-invariant-sets`(1).

(2) The map $\varphi^{-1}$ is measure-preserving by {prf:ref}`prop-rules-for-measure-preserving-maps`(4). The set of the points $y\in Y$
with $\varphi^{-1}(S(y))\neq T(\varphi^{-1}(y))$ is the preimage under $\varphi^{-1}$ of the set of the points $x\in X$ with
$S(\varphi(x))\neq\varphi(T(x))$, and so it is negligible. Hence (1) applies to $\varphi^{-1}$ as well.
:::

(sec-em-functions)=
## Invariant functions

:::{prf:theorem} Ergodicity and invariant functions
:label: thm-ergodicity-and-invariant-functions

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $T\colon X\to X$ be nonsingular for $\mu$.

1. Let $T$ be quasi-ergodic, let $Z$ be a nonempty countably separated measurable space, and let $g\colon X\to Z$ be a map that is
   measurable for $\mathcal{A}_\mu$. If $g\circ T=g$ almost everywhere, then $g$ is constant almost everywhere.
1. Let $T$ be quasi-ergodic, let $E$ be a nonempty metric space, and let $g\colon X\to E$ be almost everywhere strongly measurable. If
   $g\circ T=g$ almost everywhere, then $g$ is constant almost everywhere.
1. If every bounded measurable function $g\colon X\to\mathbb{R}$ with $g\circ T=g$ is constant almost everywhere, then $T$ is quasi-ergodic.
   In particular, if $T$ preserves $\mu$, if $\mu$ is finite, and if $0<p\leq\infty$, then $T$ is ergodic if and only if the constant
   functions are the only elements $g$ of $L^p(\mu)$ with $g\circ T=g$.
:::

:::{prf:proof}
If $\mu(X)=0$, then every map on $X$ is equal almost everywhere to every constant map. So we assume that $\mu(X)>0$.

(1) Let $B_1,B_2,\dots$ be measurable subsets of $Z$ that separate the points of $Z$. The set $A_k=g^{-1}(B_k)$ is in $\mathcal{A}_\mu$, and
$T^{-1}(A_k)=(g\circ T)^{-1}(B_k)=A_k$ almost everywhere. So $A_k$ is null or conull. Let $C_k=B_k$ if $A_k$ is conull, and
$C_k=Z\setminus B_k$ otherwise. Then $g(x)\in C_k$ for almost every $x$, and so $g(x)\in\bigcap_kC_k$ for almost every $x$. The set
$\bigcap_kC_k$ has at most one point, because no set $B_k$ separates two of its points. Since $\mu(X)>0$, it is not empty, and $g$ is equal
almost everywhere to its only point.

(2) By {prf:ref}`thm-strongly-measurable-separable-range`(2) there are a measurable map $h\colon X\to E$ with $h=g$ almost everywhere and a
separable set $F\subseteq E$ with $h(x)\in F$ for almost every $x$. The closure $\overline F$ is separable by
{prf:ref}`prop-separable-sets`(2), and it is not empty. We change $h$ on the null set $h^{-1}(E\setminus\overline F)$ to a constant map with
a value in $\overline F$; then $h$ is a measurable map from $X$ to $\overline F$ ({prf:ref}`prop-measurable-in-pieces`(1)). By
{prf:ref}`prop-nonsingular-maps`(2) we have $h\circ T=g\circ T=g=h$ almost everywhere. The Borel sets of a separable metric space are
countably generated and separate points, and so $\overline F$ is countably separated ({prf:ref}`prop-countably-generated-cantor` and
{prf:ref}`prop-countably-generated`(1)). By (1) the map $h$ is constant almost everywhere, and so is $g$.

(3) Let $A\in\mathcal{A}$ with $T^{-1}(A)=A$. The function $1_A$ is bounded and measurable, and $1_A\circ T=1_A$. If it is equal almost
everywhere to a constant, then $A$ is null or conull. So $T$ is quasi-ergodic by {prf:ref}`thm-ergodicity-and-invariant-sets`(1). If $\mu$
is finite, then $1_A\in L^p(\mu)$. This gives one implication of the last statement. The other one follows from (1) for $Z=\mathbb{R}$ or
$Z=\mathbb{C}$, since separable metric spaces are countably separated, as was shown in the proof of (2).
:::

Item (1) applies to functions with values in $[-\infty,\infty]$, in a separable metric space, or in a standard Borel space. If $T$ preserves
a probability measure, then (3) for $p=2$ says that $T$ is ergodic if and only if the number $1$ is a simple eigenvalue of the operator
$g\mapsto g\circ T$ on $L^2(\mu)$ ({prf:ref}`prop-invariant-measures-and-integrals`).

(sec-em-densities)=
## Invariant measures and their densities

:::{prf:proposition} The Lebesgue decomposition of invariant measures
:label: prop-lebesgue-decomposition-of-invariant-measures

Let $X$ be a measurable space, let $\mu$ be a finite measure and $\nu$ a $\sigma$-finite measure on $X$, and let $T\colon X\to X$ preserve
both $\mu$ and $\nu$. Then $T$ preserves the absolutely continuous part and the singular part of $\mu$ with respect to $\nu$.
:::

:::{prf:proof}
Let $\mu=\mu_a+\mu_s$ be the Lebesgue decomposition with respect to $\nu$ ({prf:ref}`thm-lebesgue-decomposition`), and let $N$ be a
measurable set with $\nu(N)=0$ and $\mu_s(X\setminus N)=0$. The set $N'=T^{-1}(N)$ has $\nu(N')=0$, and so $\mu_a(N')=0$. Hence

$$
\mu_s(N')=\mu(N')=\mu(N)=\mu_s(N)=\mu_s(X),
$$

and since $\mu$ is finite, $\mu_s(X\setminus N')=0$. So {prf:ref}`thm-lebesgue-decomposition`(3) holds for $N$ and for $N'$, that is,
$\mu_s=\mu|_N$ and $\mu_s=\mu|_{T^{-1}(N)}$. By {prf:ref}`prop-restriction-and-gluing-of-measure-preserving-maps`(1) the map $T$ takes
$\mu|_{T^{-1}(N)}$ to $\mu|_N$. So it preserves $\mu_s$, and it preserves $\mu_a$ because $\mu_a(A)=\mu(A)-\mu_s(A)$ for every measurable
set $A$.
:::

:::{prf:theorem} The density of an invariant measure
:label: thm-density-of-an-invariant-measure

Let $X$ be a measurable space, let $\nu$ be a $\sigma$-finite measure on $X$, and let $T\colon X\to X$ preserve $\nu$.

1. Let $\mu$ be a finite measure that is preserved by $T$. Then $\frac{d\mu}{d\nu}\circ T=\frac{d\mu}{d\nu}$ almost everywhere for $\nu$.
1. Let $\nu$ be finite, and let $\mu$ be a measure with $\mu\ll\nu$ that is preserved by $T$. Then
   $\frac{d\mu}{d\nu}\circ T=\frac{d\mu}{d\nu}$ almost everywhere for $\nu$.
1. If $f\colon X\to[0,\infty]$ is measurable and $f\circ T=f$ almost everywhere for $\nu$, then $T$ preserves $f\nu$.
:::

:::{prf:proof}
(1) and (2) In (1) the derivative of $\mu$ is the derivative of the absolutely continuous part of $\mu$, which is preserved by $T$ according
to {prf:ref}`prop-lebesgue-decomposition-of-invariant-measures`. So we may assume in both cases that $\mu\ll\nu$, and that $\mu$ or $\nu$ is
finite. Let $f=\frac{d\mu}{d\nu}$; then $\mu=f\nu$. For $0<c<\infty$ we show that $T^{-1}(\{f>c\})=\{f>c\}$ almost everywhere for $\nu$.

If $\mu$ is finite, let $A=\{f>c\}$; then $c\,\nu(A)\leq\mu(A)\leq\mu(X)$. Otherwise $\nu$ is finite, and we let $A=\{f\leq c\}$; then
$\mu(A)\leq c\,\nu(A)$. In both cases $\mu(A)$ and $\nu(A)$ are finite. The sets $D=A\setminus T^{-1}(A)$ and $D'=T^{-1}(A)\setminus A$ have
the same measure for $\nu$, because $\nu(A)=\nu(T^{-1}(A))<\infty$, and in the same way they have the same measure for $\mu$. One of them,
which we call $D_1$, is contained in $\{f>c\}$, and the other one, $D_2$, is contained in $\{f\leq c\}$. Therefore

$$
\int_{D_1}(f-c)\,d\nu+c\,\nu(D_1)=\mu(D_1)=\mu(D_2)\leq c\,\nu(D_2)=c\,\nu(D_1)<\infty .
$$

So the integral of the positive function $f-c$ over $D_1$ is zero, and $\nu(D_1)=0$ by {prf:ref}`prop-markov-inequality`(2). Hence
$\nu(D_2)=0$ as well, and $A=T^{-1}(A)$ almost everywhere for $\nu$. This is the claim if $A=\{f>c\}$, and it gives the claim by taking
complements if $A=\{f\leq c\}$.

If $f(T(x))\neq f(x)$, then there is a rational number $c>0$ such that exactly one of the numbers $f(T(x))$ and $f(x)$ is greater than $c$.
So $x$ lies in one of the countably many null sets $T^{-1}(\{f>c\})\mathbin{\triangle}\{f>c\}$.

(3) For a measurable set $A$ we have, by {prf:ref}`prop-invariant-measures-and-integrals`(1) for the measure $\nu$ and the function $1_Af$,

$$
(f\nu)(T^{-1}(A))=\int(1_A\circ T)\,f\,d\nu=\int(1_A\circ T)\,(f\circ T)\,d\nu=\int1_Af\,d\nu=(f\nu)(A).
$$
:::

:::{prf:theorem} Uniqueness of absolutely continuous invariant measures
:label: thm-invariant-measures-absolutely-continuous-to-ergodic

Let $\mu$ be a finite measure on a measurable space $X$, let $T\colon X\to X$ be ergodic for $\mu$, and let $\nu$ be a measure on $X$ with
$\nu\ll\mu$ that is preserved by $T$. Then $\nu=c\mu$ for some $c\in[0,\infty]$. If moreover $\nu(X)=\mu(X)$, then $\nu=\mu$.
:::

:::{prf:proof}
By the Radon–Nikodym theorem ({prf:ref}`thm-radon-nikodym`) there is a measurable function $f\colon X\to[0,\infty]$ with
$\nu(A)=\int_Af\,d\mu$ for every measurable set $A$. By {prf:ref}`thm-density-of-an-invariant-measure`(2) we have $f\circ T=f$ almost
everywhere for $\mu$. The sets $(r,\infty]$ with rational $r\geq0$ separate the points of $[0,\infty]$, and so this space is countably
separated. By {prf:ref}`thm-ergodicity-and-invariant-functions`(1) there is $c\in[0,\infty]$ with $f=c$ almost everywhere, and so
$\nu=c\mu$. If $\nu(X)=\mu(X)$, then $c=1$ or $\mu(X)=0$, and in both cases $\nu=\mu$.
:::

The measure $\nu$ is not assumed to be finite. For infinite $\mu$ the theorem fails
({prf:ref}`ex-densities-of-infinite-invariant-measures`).

:::{prf:corollary} Finite ergodic measures are mutually singular
:label: cor-ergodic-measures-are-mutually-singular

Let $T\colon X\to X$ be a measurable map, and let $\mu$ and $\nu$ be finite measures on $X$ that are ergodic for $T$. Then $\mu\perp\nu$, or
$\nu=c\mu$ for some $c\in(0,\infty)$. In particular two different ergodic probability measures of $T$ are mutually singular.
:::

:::{prf:proof}
Let $\nu=\nu_a+\nu_s$ be the Lebesgue decomposition with respect to $\mu$. If $\nu_a=0$, then $\nu=\nu_s\perp\mu$. Let $\nu_a\neq0$. The map
$T$ preserves $\nu_a$ by {prf:ref}`prop-lebesgue-decomposition-of-invariant-measures`, and $\nu_a\ll\mu$. Since $\nu_a(A)\leq\nu(A)$ for
every measurable set $A$, we also have $\nu_a\ll\nu$ ({prf:ref}`prop-absolute-continuity`(2)). By
{prf:ref}`thm-invariant-measures-absolutely-continuous-to-ergodic` there are $a,b\in[0,\infty]$ with $\nu_a=a\mu$ and $\nu_a=b\nu$. Since
the three measures are finite and $\nu_a\neq0$, the numbers $a$ and $b$ are positive and finite. Hence $\nu=\frac ab\mu$. If
$\mu(X)=\nu(X)=1$, then $\frac ab=1$.
:::

For $\sigma$-finite measures the corollary fails in general ({prf:ref}`ex-densities-of-infinite-invariant-measures`), but it holds for
bijective maps.

:::{prf:proposition} Ergodic $\sigma$-finite measures of bijective maps
:label: prop-ergodic-measures-of-bijective-maps

Let $T\colon X\to X$ be a bijective measurable map of a measurable space $X$, let $T^{-1}$ be measurable, and let $\mu$ and $\nu$ be
$\sigma$-finite measures on $X$ that are ergodic for $T$. Then $\mu\perp\nu$, or $\nu=c\mu$ for some $c\in(0,\infty)$.
:::

:::{prf:proof}
Suppose that $\mu$ and $\nu$ are not mutually singular. Then both are different from the zero measure. Let $\nu=\nu_a+\nu_s$ be the Lebesgue
decomposition with respect to $\mu$ ({prf:ref}`thm-lebesgue-decomposition`), and let $N$ be a measurable set with $\mu(N)=0$ and
$\nu_s(X\setminus N)=0$. The map $T^{-1}$ preserves $\mu$ by {prf:ref}`prop-rules-for-measure-preserving-maps`(4), and so every power $T^n$
with $n\in\mathbb{Z}$ preserves $\mu$. Hence all the sets $T^n(N)$ are null sets of $\mu$, and so is their union
$N'=\bigcup_{n\in\mathbb{Z}}T^n(N)$. It satisfies $T^{-1}(N')=N'$. Since $\nu$ is ergodic, $\nu(N')=0$ or $\nu(X\setminus N')=0$. In the
second case $\mu$ and $\nu$ would be mutually singular. So $\nu(N')=0$, and $\nu_s(N)\leq\nu(N)\leq\nu(N')=0$. It follows that $\nu_s=0$ and
$\nu\ll\mu$.

By {prf:ref}`thm-radon-nikodym` there is a measurable function $f\colon X\to[0,\infty]$ with $\nu=f\mu$. For a measurable set $A$ we have,
by {prf:ref}`prop-invariant-measures-and-integrals`(1) for the measure $\mu$ and the function $1_A\,(f\circ T^{-1})$,

$$
\nu(A)=\nu(T^{-1}(A))=\int(1_A\circ T)\,f\,d\mu=\int\big(1_A\,(f\circ T^{-1})\big)\circ T\,d\mu=\int_Af\circ T^{-1}\,d\mu .
$$

So $f$ and $f\circ T^{-1}$ are densities of $\nu$ with respect to $\mu$, and they are equal almost everywhere for $\mu$ by the uniqueness in
{prf:ref}`thm-radon-nikodym`. The map $T^{-1}$ is ergodic for $\mu$ by {prf:ref}`prop-rules-for-ergodic-maps`(2), and the sets $(r,\infty]$
with rational $r\geq0$ separate the points of $[0,\infty]$. By {prf:ref}`thm-ergodicity-and-invariant-functions`(1), applied to $T^{-1}$,
there is $c\in[0,\infty]$ with $f=c$ almost everywhere for $\mu$, and so $\nu=c\mu$. We have $c>0$ because $\nu\neq0$. Since $\nu$ is
$\sigma$-finite, $f$ is finite almost everywhere for $\mu$ by {prf:ref}`thm-radon-nikodym`, and so $c<\infty$ because $\mu\neq0$.
:::

In this proof the $\sigma$-finiteness of the measures is used for the Lebesgue decomposition, for the density and its uniqueness, and for
$c<\infty$. The bijectivity is used for the sets $T^n(N)$ with $n\geq1$ and for the function $f\circ T^{-1}$.

(sec-em-examples)=
## Examples

:::{prf:example} Permutations, translations, and rational rotations
:label: ex-ergodic-maps

1. The identity map of a measure space $(X,\mathcal{A},\mu)$ is ergodic if and only if every set in $\mathcal{A}$ is null or conull.
1. Let $X$ be a finite nonempty set with the uniform measure on all its subsets. A permutation of $X$ is ergodic if and only if it consists
   of a single cycle. In particular the exchange $T$ of two points is ergodic, and $T^2$ is not.
1. The map $x\mapsto x+1$ of $\mathbb{Z}$ is ergodic for counting measure, and it is not conservative.
1. Let $\alpha\in\mathbb{T}=\mathbb{R}/\mathbb{Z}$ be an element of finite order, that is, the class of a rational number. The rotation
   $u\mapsto u+\alpha$ is not ergodic for the Haar measure on $\mathbb{T}$.
1. For $t\in\mathbb{R}$ the translation $x\mapsto x+t$ of $\mathbb{R}$ is not ergodic for Lebesgue measure.
:::

:::{prf:proof}
We use {prf:ref}`thm-ergodicity-and-invariant-sets`(1). (1) Every set is invariant under the identity.

(2) A permutation preserves the uniform measure ({prf:ref}`ex-measure-preserving-maps`(4)). Its invariant sets are the unions of its cycles,
and the empty set is the only null set. The identity of a set with two points has two cycles.

(3) By {prf:ref}`ex-conservative-maps`(2) the map preserves counting measure, and it is not conservative. An invariant set that contains $x$
contains $x+1$ and $x-1$. So the invariant sets are $\varnothing$ and $\mathbb{Z}$.

(4) Let $q\geq1$ be an integer with $q\alpha=0$, let $J$ be the image of $[0,\frac12)$ in $\mathbb{T}$, and let
$A=\{u\in\mathbb{T}:qu\in J\}$. This set is invariant, since $q(u+\alpha)=qu$. The map $u\mapsto qu$ preserves the Haar measure $\lambda$
with $\lambda(\mathbb{T})=1$ ({prf:ref}`ex-measure-preserving-maps`(2)), and so $\lambda(A)=\lambda(J)=\frac12$.

(5) If $t=0$, this follows from (1). If $t\neq0$, let $A$ be the union of the intervals $[kt,kt+\frac{|t|}2)$ with $k\in\mathbb{Z}$. It is
invariant, and $A$ and its complement contain intervals of positive length.
:::

:::{prf:example} Infinite invariant measures with different densities
:label: ex-densities-of-infinite-invariant-measures

Let $X$ be the disjoint union of the set $\{1,2,3,\dots\}$ and of the set of all finite sequences of zeros and ones, including the empty
sequence $e$, and let all subsets of $X$ be measurable. Let $T\colon X\to X$ be the map that removes the last term of a nonempty sequence,
with $T(e)=1$ and $T(k)=k+1$ for $k\geq1$. For $0<p<1$ let $\mu_p$ be the measure on $X$ with $\mu_p(\{k\})=1$ for $k\geq1$ and
$\mu_p(\{w\})=p^i(1-p)^j$ for a sequence $w$ that consists of $i$ ones and $j$ zeros.

1. The measures $\mu_p$ are $\sigma$-finite and infinite, and $T$ is ergodic for each of them.
1. If $p\neq q$, then $\mu_p$ and $\mu_q$ are equivalent, but neither is a multiple of the other, and the density $f$ of $\mu_q$ with
   respect to $\mu_p$ does not satisfy $f\circ T=f$ almost everywhere.
:::

:::{prf:proof}
(1) The space is countable, and every point has finite measure. A measure on $X$ is determined by its values at the points
({prf:ref}`prop-measures-on-countable-spaces`(1)). The preimage of a sequence $w$ consists of the two sequences that arise from $w$ by
adding a one or a zero, and the sum of their measures is $\mu_p(\{w\})(p+(1-p))=\mu_p(\{w\})$. The preimage of $1$ is $\{e\}$, and the
preimage of $k+1$ is $\{k\}$. All these points have measure $1$. So $T$ preserves $\mu_p$. Let $A\neq\varnothing$ be a set with
$T^{-1}(A)=A$, let $x\in A$, and let $y\in X$. The orbits of $x$ and $y$ contain all sufficiently large integers, and so $T^m(x)=T^n(y)$ for
some $m,n\in\mathbb{N}$. Then $T^n(y)\in A$, and $y\in T^{-n}(A)=A$. So $A=X$.

(2) The only null set of $\mu_p$ is the empty set. The density $f$ of $\mu_q$ with respect to $\mu_p$ has the value $1$ at $e$ and the value
$\frac qp\neq1$ at the sequence $(1)$, which $T$ maps to $e$.
:::

So the finiteness of one of the two measures cannot be omitted in {prf:ref}`thm-density-of-an-invariant-measure`, and the finiteness of
$\mu$ cannot be omitted in {prf:ref}`thm-invariant-measures-absolutely-continuous-to-ergodic`. The map of the example is not conservative:
every set with one point is wandering, because $T^n(x)\neq x$ for every $x\in X$ and every $n\geq1$.

% history

In a paper of 1928 on transformations of surfaces Birkhoff and Smith call a transformation metrically transitive if no measurable invariant
set has a measure strictly between zero and the measure of the surface (p. 365 of {cite}`BirkhoffSmith1928`), and Halmos's survey refers to
this paper for the name (p. 1018 of {cite}`Halmos1949`). Birkhoff and Smith proved that a transformation with an invariant integral has this
property if and only if no two of its invariant integrals are linearly independent (pp. 366–368 of {cite}`BirkhoffSmith1928`). The proof
shows that the quotient of the densities of two invariant integrals is almost invariant, as in
{prf:ref}`thm-density-of-an-invariant-measure`, and {prf:ref}`thm-invariant-measures-absolutely-continuous-to-ergodic` is the general form
of one implication. Their example of a metrically transitive transformation is a translation of the torus (p. 368 of
{cite}`BirkhoffSmith1928`).

Von Neumann called a flow ergodic if the limit of the mean time that an orbit spends in a set does not depend on the orbit, up to a null
set. As a consequence of the mean ergodic theorem, published in 1932, a flow that preserves a finite measure is ergodic if and only if all
invariant functions in $L^2$ are constant, and if and only if every measurable set that is invariant up to a null set is null or conull (pp.
78–79 of {cite}`vonNeumann1932Ergodic`). This second condition is the present definition. The paper also treats infinite measures. The limit
is then zero for an ergodic flow (p. 78 of {cite}`vonNeumann1932Ergodic`), and only the invariant sets of finite measure enter into the
condition (pp. 74 and 78 of {cite}`vonNeumann1932Ergodic`). Halmos's survey of 1949 uses the word indecomposable, mentions metrically
transitive and ergodic as the usual names (p. 1018 of {cite}`Halmos1949`), and adds that ergodicity means that $1$ is a simple eigenvalue of
the operator $g\mapsto g\circ T$ (p. 1023 of {cite}`Halmos1949`).

The title of von Neumann's paper speaks of the quasi-ergodic hypothesis. An article of Birkhoff and Koopman of the same year credits it to
P. and T. Ehrenfest, as a modification of the ergodic hypothesis of Boltzmann and Maxwell. The quasi-ergodic hypothesis says that the share
of the time which an orbit spends in a region is proportional to the volume of the region, up to exceptional orbits. The article also uses
the word quasi-ergodic for systems in which dense orbits exist (p. 279 of {cite}`BirkhoffKoopman1932`), and it ends with the remark that one
now asks for metric transitivity instead (p. 282 of {cite}`BirkhoffKoopman1932`).

In 1958 Lamperti proved {prf:ref}`cor-ergodic-measures-are-mutually-singular` for maps of a space onto itself, with the pointwise ergodic
theorem (Lemma 1, pp. 127–128 of {cite}`Lamperti1958Stationary`). The lemma is stated there for $\sigma$-finite measures; the proof is
written out for finite measures, and for infinite ones it refers to Hopf's ratio ergodic theorem. For bijective maps this is
{prf:ref}`prop-ergodic-measures-of-bijective-maps`. In 1960 Blum and Hanson, who mention an earlier special case of Harris, gave a proof
without an ergodic theorem for bijective maps and probability measures. Their argument also gives
{prf:ref}`thm-invariant-measures-absolutely-continuous-to-ergodic` in this case (Corollaries 1 and 2, p. 1126 of {cite}`BlumHanson1960`).

The equivalence of the definitions with invariant and with almost invariant sets and functions is in the lecture notes of Hochman, for
probability measures (Lemma 3.1.5 of {cite}`Hochman2013`), which also contain the mutual singularity of ergodic measures (Corollary 3.4.3 of
{cite}`Hochman2013`). {prf:ref}`thm-orbits-of-ergodic-maps` is proved in the text of Kotus and Urbański (Theorem 2.1.10 of
{cite}`KotusUrbanski2020`). It is stated in the survey of Danilenko and Silva for invertible maps (Proposition 2.3 of
{cite}`DanilenkoSilva2022`), and, with one visit in place of infinitely many, in the paper of Blackmore, Balinsky, Kycia, and Prykarpatski
(Remark 1, p. 9 of {cite}`BlackmoreBalinskyKyciaPrykarpatski2021`). The survey uses the word ergodic also for the maps that are called
quasi-ergodic here (Glossary of {cite}`DanilenkoSilva2022`). The notes, the text of Kotus and Urbański, and the survey are cited in the
versions that their authors have posted.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. Ergodic and quasi-ergodic maps are in
`Mathlib/Dynamics/Ergodic/Ergodic.lean` (by Oliver Nash), with a predicate `PreErgodic` for the condition on almost invariant sets alone.
Invariant functions are in `Mathlib/Dynamics/Ergodic/Function.lean`, the densities of invariant measures in
`Mathlib/Dynamics/Ergodic/RadonNikodym.lean`, and the measures that are absolutely continuous with respect to an ergodic measure in
`Mathlib/Dynamics/Ergodic/Extreme.lean` (all by Yury Kudryashov). For the invariance of the density and for the uniqueness Mathlib assumes
that both measures are finite; {prf:ref}`thm-density-of-an-invariant-measure` and
{prf:ref}`thm-invariant-measures-absolutely-continuous-to-ergodic` need this for one of them only. Factors, with the equation
$\varphi\circ T=S\circ\varphi$ up to a null set, are in `TauCeti/Dynamics/Ergodic/Factor.lean` (by the Tau Ceti contributors).
