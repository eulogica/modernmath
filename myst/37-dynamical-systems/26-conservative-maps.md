(sec-conservative-maps-recurrence)=
# Conservative maps and Poincaré recurrence

A conservative map of a measure space is a measurable map under which the preimages of null sets are null sets and every measurable set of
positive measure contains a point that returns to it. Then almost every point of a measurable set returns to the set infinitely often. Every
map that preserves a finite measure is conservative, and for such maps this is the Poincaré recurrence theorem. For example, if a circle is
rotated again and again by the same angle, then almost every point of a given arc comes back to the arc infinitely often. The translation of
the real line by a distance $t>0$ preserves length, but no point of an interval shorter than $t$ comes back to it. So for infinite measures
recurrence is an additional property.

This page contains, as its main results, the equivalent forms of conservativity ({prf:ref}`thm-conservative-criteria`); the conservativity
of the maps that preserve a finite measure, with a bound for the first return ({prf:ref}`thm-finite-invariant-measures-are-conservative`);
the Poincaré recurrence theorem ({prf:ref}`thm-poincare-recurrence`); the theorem that almost every point of a space with a countable base
is recurrent for a conservative map ({prf:ref}`thm-almost-every-point-is-recurrent`); and the theorem that the iterates of a conservative
map are conservative ({prf:ref}`thm-iterates-of-conservative-maps`).

It also contains the definitions of conservative maps and wandering sets ({prf:ref}`def-conservative-map`) and of recurrent points
({prf:ref}`def-recurrent-point`); the first properties of wandering sets ({prf:ref}`lem-wandering-sets`); the behaviour of conservative maps
under changes of the measure, restriction, and inversion ({prf:ref}`prop-operations-on-conservative-maps`); a criterion for infinite
invariant measures ({prf:ref}`prop-conservative-by-visits-to-a-finite-set`); recurrence in open sets for strictly positive measures
({prf:ref}`cor-recurrence-under-strictly-positive-measures`); and examples, among them the rotations, whose recurrence gives Dirichlet's
approximation theorem again ({prf:ref}`ex-conservative-maps`), and Boole's transformation of the real line
({prf:ref}`ex-boole-transformation`).

**Conventions.** The conventions are those of [](#sec-measure-preserving-maps). In particular $(X,\mathcal{A},\mu)$ is a measure space,
$\mathcal{A}_\mu$ is the domain of the completion of $\mu$, $\mathbb{N}=\{0,1,2,\dots\}$, and $T^{-n}(A)$ is the preimage of $A$ under the
$n$th iterate $T^n$ of a map $T\colon X\to X$.

(sec-cons-definition)=
## Conservative maps

:::{prf:definition} Conservative maps and wandering sets
:label: def-conservative-map

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $T\colon X\to X$ be a measurable map.

1. The map $T$ is *conservative* for $\mu$ if it is nonsingular for $\mu$ and for every $A\in\mathcal{A}$ with $\mu(A)>0$ there are a point
   $x\in A$ and an integer $n\geq1$ with $T^n(x)\in A$.
1. A set $W\in\mathcal{A}$ is *wandering* for $T$ if the sets $W,T^{-1}(W),T^{-2}(W),\dots$ are pairwise disjoint.
1. The *orbit* of a point $x\in X$ is the set $\{T^n(x):n\in\mathbb{N}\}$. A point $x$ of a set $A\subseteq X$ *returns* to $A$ if
   $T^n(x)\in A$ for some $n\geq1$, and it *returns infinitely often* to $A$ if $T^n(x)\in A$ for infinitely many $n\in\mathbb{N}$.
:::

A conservative map is often defined as a nonsingular map for which every wandering set is a null set. The two definitions agree by
{prf:ref}`thm-conservative-criteria`.

:::{prf:lemma} Wandering sets
:label: lem-wandering-sets

Let $(X,\mathcal{A})$ be a measurable space, and let $T\colon X\to X$ be a measurable map.

1. A set $W\in\mathcal{A}$ is wandering if and only if no point of $W$ returns to $W$.
1. If $A\in\mathcal{A}$, then the set of the points of $A$ that do not return to $A$ is wandering.
1. If $C\in\mathcal{A}$ and $T^{-1}(C)\subseteq C$, then $C\setminus T^{-1}(C)$ is wandering.
:::

:::{prf:proof}
(1) If $x\in W$ and $T^n(x)\in W$ with $n\geq1$, then $x\in W\cap T^{-n}(W)$, and $W$ is not wandering. Conversely, let
$x\in T^{-i}(W)\cap T^{-j}(W)$ with $0\leq i<j$. Then $y=T^i(x)$ is in $W$, and $T^{j-i}(y)=T^j(x)$ is in $W$. So $y$ returns to $W$.

(2) The set in question is $A\setminus\bigcup_{n\geq1}T^{-n}(A)$, which is measurable. A point of it that returned to it would return to
$A$. So it is wandering by (1).

(3) Let $x\in C\setminus T^{-1}(C)$, and let $n\geq1$. If $T^n(x)\in C$, then $T(x)\in T^{-(n-1)}(C)\subseteq C$, which contradicts
$x\notin T^{-1}(C)$. So $x$ does not return to $C$, and we apply (1).
:::

:::{prf:theorem} Equivalent forms of conservativity
:label: thm-conservative-criteria

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $T\colon X\to X$ be nonsingular for $\mu$. The following are equivalent:

- (a) $T$ is conservative;
- (b) every wandering set is a null set;
- (c) for every $A\in\mathcal{A}$, almost every point of $A$ returns to $A$;
- (d) if $C\in\mathcal{A}_\mu$ and $T^{-1}(C)\subseteq C$ almost everywhere, then $T^{-1}(C)=C$ almost everywhere;
- (e) if $C\in\mathcal{A}_\mu$ and $C\subseteq T^{-1}(C)$ almost everywhere, then $T^{-1}(C)=C$ almost everywhere.
:::

:::{prf:proof}
If (a) holds, then a wandering set of positive measure would contain a point that returns to it, in contradiction to
{prf:ref}`lem-wandering-sets`(1). So (b) holds. By {prf:ref}`lem-wandering-sets`(2) the condition (b) implies (c), and (c) clearly implies
(a).

Suppose that (b) holds, and let $C$ be as in (d). Let $C'\in\mathcal{A}$ be equal to $C$ almost everywhere. By
{prf:ref}`prop-nonsingular-maps`(2) we have $T^{-1}(C')\subseteq C'$ almost everywhere, and by induction $T^{-n}(C')\subseteq C'$ almost
everywhere for every $n\in\mathbb{N}$. So $C''=\bigcup_{n\geq0}T^{-n}(C')$ is equal to $C'$ almost everywhere. Moreover
$T^{-1}(C'')\subseteq C''$. By {prf:ref}`lem-wandering-sets`(3) the set $C''\setminus T^{-1}(C'')$ is wandering, and so it is a null set.
Hence $T^{-1}(C)=T^{-1}(C'')=C''=C$ almost everywhere, and (d) holds.

Conversely, suppose that (d) holds, and let $W$ be a wandering set. For $C=\bigcup_{n\geq0}T^{-n}(W)$ we have
$T^{-1}(C)=\bigcup_{n\geq1}T^{-n}(W)\subseteq C$, and $W$ is contained in $C\setminus T^{-1}(C)$. So $W$ is a null set. The conditions (d)
and (e) are equivalent, because $T^{-1}(X\setminus C)=X\setminus T^{-1}(C)$.
:::

A map with the property (d) is also called *incompressible*.

:::{prf:theorem} Maps that preserve a finite measure
:label: thm-finite-invariant-measures-are-conservative

Let $T\colon X\to X$ preserve the measure $\mu$ of the measure space $(X,\mathcal{A},\mu)$.

1. If $A\in\mathcal{A}_\mu$ and $n$ is a positive integer with $\mu(X)<n\,\mu(A)$, then there is an integer $m$ with $1\leq m<n$ and
   $\mu(A\cap T^{-m}(A))>0$. In particular there is a point $x\in A$ with $T^m(x)\in A$.
1. If $\mu$ is finite, then $T$ is conservative for $\mu$.
:::

:::{prf:proof}
(1) The $n$ sets $A,T^{-1}(A),\dots,T^{-(n-1)}(A)$ have the measure $\mu(A)$, by {prf:ref}`prop-measures-of-preimages`(1). If the
intersection of any two of them had measure zero, then their union would have the measure $n\,\mu(A)>\mu(X)$ by
{prf:ref}`prop-almost-disjoint-sets`, applied to the completion of $\mu$. So there are integers $0\leq i<j<n$ with
$\mu(T^{-i}(A)\cap T^{-j}(A))>0$. This intersection is $T^{-i}(A\cap T^{-m}(A))$ with $m=j-i$, and its measure is $\mu(A\cap T^{-m}(A))$,
since $T^i$ preserves $\mu$.

(2) The map $T$ is nonsingular. If $A\in\mathcal{A}$ and $\mu(A)>0$, then there is an integer $n$ with $\mu(X)<n\,\mu(A)$, and we apply (1).
:::

:::{prf:proposition} Operations on conservative maps
:label: prop-operations-on-conservative-maps

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $T\colon X\to X$ be a measurable map.

1. Let $T$ be conservative for $\mu$. If $\nu$ is a measure on $\mathcal{A}$ with $\nu\ll\mu$, and if $T$ is nonsingular for $\nu$, then $T$
   is conservative for $\nu$. In particular $T$ is conservative for every measure that is equivalent to $\mu$.
1. If $T$ is conservative for $\mu$, and if $A\in\mathcal{A}$ satisfies $T(A)\subseteq A$, then $T$ is conservative for $\mu|_A$.
1. Let $X$ be the union of a sequence of sets $A_1,A_2,\dots\in\mathcal{A}$. If $T$ is conservative for $\mu|_{A_k}$ for every $k$, then $T$
   is conservative for $\mu$.
1. If $T$ is conservative for $\mu$, then a set $N\in\mathcal{A}$ is a null set if and only if $T^{-1}(N)$ is a null set.
1. Let $T$ be bijective, and let $T^{-1}$ be measurable. Then $T$ is conservative for $\mu$ if and only if $T^{-1}$ is.
:::

:::{prf:proof}
(1) A set $A\in\mathcal{A}$ with $\nu(A)>0$ has $\mu(A)>0$, and so it contains a point that returns to it. The second statement follows with
{prf:ref}`prop-nonsingular-maps`(4).

(2) We have $\mu|_A\ll\mu$, and $T$ is nonsingular for $\mu|_A$ by {prf:ref}`prop-nonsingular-maps`(5). So (1) applies.

(3) Let $N$ be a null set of $\mu$. For every $k$ it is a null set of $\mu|_{A_k}$, and so $\mu(A_k\cap T^{-1}(N))=0$. Hence
$\mu(T^{-1}(N))=0$, and $T$ is nonsingular for $\mu$. If $\mu(A)>0$, then $\mu(A_k\cap A)>0$ for some $k$, and so $A$ contains a point that
returns to it.

(4) If $N$ is a null set, then so is $T^{-1}(N)$, because $T$ is nonsingular. Conversely let $T^{-1}(N)$ be a null set. If $x\in N$ and
$T^n(x)\in N$ with $n\geq1$, then $T^{n-1}(x)\in T^{-1}(N)$. So the points of $N$ that return to $N$ are contained in
$\bigcup_{m\geq0}T^{-m}(T^{-1}(N))$, which is a null set by {prf:ref}`prop-nonsingular-maps`(1). By {prf:ref}`thm-conservative-criteria`(c)
almost every point of $N$ returns to $N$. Hence $N$ is a null set.

(5) Let $T$ be conservative for $\mu$. If $N\in\mathcal{A}$ is a null set, then $T(N)$ is in $\mathcal{A}$, since $T^{-1}$ is measurable,
and its preimage under $T$ is $N$. So $T(N)$ is a null set by (4). This set is the preimage of $N$ under $T^{-1}$, and so $T^{-1}$ is
nonsingular for $\mu$. Let $A\in\mathcal{A}$ with $\mu(A)>0$. There are $x\in A$ and $n\geq1$ such that $y=T^n(x)$ is in $A$. Then
$(T^{-1})^n(y)=x$, and so $y$ is a point of $A$ that returns to $A$ under $T^{-1}$. Hence $T^{-1}$ is conservative for $\mu$. The converse
follows by exchanging $T$ and $T^{-1}$.
:::

If an invariant measure is infinite, the following criterion often shows that the map is conservative.

:::{prf:proposition} Conservativity from visits to a set of finite measure
:label: prop-conservative-by-visits-to-a-finite-set

Let $T\colon X\to X$ preserve the measure $\mu$ of the measure space $(X,\mathcal{A},\mu)$. Suppose that there is a set $A\in\mathcal{A}$
with $\mu(A)<\infty$ such that for almost every $x\in X$ there is $n\in\mathbb{N}$ with $T^n(x)\in A$. Then $T$ is conservative for $\mu$.
:::

:::{prf:proof}
The set $V=\bigcup_{n\geq0}T^{-n}(A)$ is equal to $X$ almost everywhere. By {prf:ref}`prop-nonsingular-maps`(2) the same holds for
$T^{-m}(V)$ for every $m\in\mathbb{N}$. So almost every $x\in X$ lies in all these sets, and then $T^n(x)\in A$ for infinitely many $n$.

Let $W$ be a wandering set, and let $N\geq1$. For $1\leq k\leq N$ the map $T^{N-k}$ preserves $\mu$, and so

$$
\mu\big(W\cap T^{-k}(A)\big)=\mu\big(T^{-(N-k)}(W)\cap T^{-N}(A)\big).
$$

The sets $T^{-(N-k)}(W)$ with $1\leq k\leq N$ are disjoint, and hence

$$
\int_W\sum_{k=1}^N1_A(T^k(x))\,d\mu(x)=\sum_{k=1}^N\mu\big(W\cap T^{-k}(A)\big)\leq\mu(T^{-N}(A))=\mu(A).
$$

For $N\to\infty$ we obtain $\int_W\sum_{k\geq1}1_A(T^k(x))\,d\mu(x)\leq\mu(A)<\infty$. But the integrand is $\infty$ at almost every point
of $W$. By {prf:ref}`prop-markov-inequality`(3) this is possible only if $\mu(W)=0$. So $T$ is conservative by
{prf:ref}`thm-conservative-criteria`.
:::

(sec-cons-recurrence)=
## Recurrence

:::{prf:theorem} Poincaré recurrence theorem
:label: thm-poincare-recurrence

Let $T\colon X\to X$ be conservative for the measure $\mu$ of the measure space $(X,\mathcal{A},\mu)$; this holds if $T$ preserves $\mu$ and
$\mu(X)<\infty$. Let $A\in\mathcal{A}_\mu$.

1. For almost every $x\in A$ we have $T^n(x)\in A$ for infinitely many $n$.
1. For almost every $x\in X$ the following holds: if $T^k(x)\in A$ for some $k\in\mathbb{N}$, then $T^n(x)\in A$ for infinitely many $n$.
1. If $\mu(A)>0$, then $\mu(A\cap T^{-n}(A))>0$ for infinitely many $n$.
:::

:::{prf:proof}
A map that preserves a finite measure is conservative by {prf:ref}`thm-finite-invariant-measures-are-conservative`(2).

(1) First let $A\in\mathcal{A}$. By {prf:ref}`thm-conservative-criteria` the set $W$ of the points of $A$ that do not return to $A$ is a
null set. Let $x\in A$ be a point with $T^n(x)\in A$ for only finitely many $n$, and let $n\geq0$ be the greatest number with $T^n(x)\in A$.
Then $T^n(x)\in W$. So the points of this kind are contained in $\bigcup_{n\geq0}T^{-n}(W)$, which is a null set by
{prf:ref}`prop-nonsingular-maps`(1). A set $A\in\mathcal{A}_\mu$ contains a set $A'\in\mathcal{A}$ such that $A\setminus A'$ is negligible.
Almost every point of $A$ lies in $A'$ and returns to $A'$ infinitely often, and so it returns to $A$ infinitely often.

(2) By (1) the set $N$ of the points of $A$ that do not return to $A$ infinitely often is negligible. If $T^k(x)\in A$ for some $k$ and
$T^n(x)\in A$ for only finitely many $n$, then $T^k(x)\in N$. So the points for which the statement fails are contained in
$\bigcup_{k\geq0}T^{-k}(N)$, which is negligible by {prf:ref}`prop-nonsingular-maps`(2).

(3) Suppose that $\mu(A\cap T^{-n}(A))=0$ for all $n$ greater than some $m$. Then for almost every $x\in A$ we have $T^n(x)\notin A$ for all
$n>m$, and so $\mu(A)=0$ by (1).
:::

The set of exceptional points in (1) depends on $A$, and it need not be empty even for a continuous map of a compact interval that preserves
Lebesgue measure. For the map $T(x)=1-|2x-1|$ of $[0,1]$ and $A=(\frac12,1]$ the point $1$ satisfies $T^n(1)=0$ for every $n\geq1$.

:::{prf:definition} Recurrent points
:label: def-recurrent-point

Let $X$ be a topological space, and let $T\colon X\to X$ be a map. A point $x\in X$ is *recurrent* for $T$ if for every neighbourhood $U$ of
$x$ we have $T^n(x)\in U$ for infinitely many $n\in\mathbb{N}$.
:::

Every periodic point is recurrent. If $X$ is a metric space, then $x$ is recurrent if and only if there are integers $n_1<n_2<\cdots$ with
$T^{n_k}(x)\to x$. This notion concerns points; for recurrent sets of integers see {prf:ref}`def-recurrent-set`.

:::{prf:theorem} Recurrence of almost every point
:label: thm-almost-every-point-is-recurrent

Let $X$ be a second countable topological space, let $\mu$ be a measure on a $\sigma$-algebra that contains the open subsets of $X$, and let
$T\colon X\to X$ be conservative for $\mu$. Then almost every point of $X$ is recurrent for $T$.
:::

:::{prf:proof}
Let $U_1,U_2,\dots$ be a base of the topology. By {prf:ref}`thm-poincare-recurrence`(1) the set $N_k$ of the points of $U_k$ that do not
return to $U_k$ infinitely often is negligible. So $N=\bigcup_kN_k$ is negligible. Let $x\in X\setminus N$, and let $U$ be a neighbourhood
of $x$. There is $k$ with $x\in U_k\subseteq U$, and $x$ returns to $U_k$ infinitely often. So $x$ is recurrent.
:::

:::{prf:corollary} Recurrence for strictly positive measures
:label: cor-recurrence-under-strictly-positive-measures

Let $X$ be a topological space, let $\mu$ be a strictly positive measure on a $\sigma$-algebra that contains the open subsets of $X$, and
let $T\colon X\to X$ be conservative for $\mu$.

1. Every nonempty open set $U\subseteq X$ contains a point that returns to $U$ infinitely often.
1. If $X$ is second countable, then the recurrent points of $T$ are dense in $X$.
:::

:::{prf:proof}
(1) We have $\mu(U)>0$, and almost every point of $U$ returns to $U$ infinitely often by {prf:ref}`thm-poincare-recurrence`(1).

(2) By {prf:ref}`thm-almost-every-point-is-recurrent` the points that are not recurrent form a negligible set. A nonempty open set has
positive measure, and so it contains a recurrent point.
:::

:::{prf:theorem} Iterates of conservative maps
:label: thm-iterates-of-conservative-maps

Let $(X,\mathcal{A},\mu)$ be a measure space, let $T\colon X\to X$ be nonsingular for $\mu$, and let $k\geq1$ be an integer. Then $T$ is
conservative for $\mu$ if and only if $T^k$ is.
:::

:::{prf:proof}
A point that returns to a set under $T^k$ returns to it under $T$. So $T$ is conservative if $T^k$ is. Conversely let $T$ be conservative.
The map $T^k$ is nonsingular by {prf:ref}`prop-nonsingular-maps`(1). Let $A\in\mathcal{A}$ with $\mu(A)>0$. By
{prf:ref}`thm-poincare-recurrence`(1) there is a point $x\in A$ such that the set of the integers $n\geq0$ with $T^n(x)\in A$ is infinite.
Two different elements $m<n$ of this set are congruent modulo $k$. Then $y=T^m(x)$ is in $A$, and $(T^k)^j(y)=T^n(x)\in A$ for
$j=\frac{n-m}k\geq1$.
:::

(sec-cons-examples)=
## Examples

:::{prf:example} Translations, rotations, and approximation by fractions
:label: ex-conservative-maps

1. Let $T$ be a measurable map with $T^k=\mathrm{id}$ for some $k\geq1$, for instance the identity. It is conservative for every measure for
   which it is nonsingular.
1. The map $x\mapsto x+1$ of $\mathbb{Z}$ preserves counting measure, and for $t\neq0$ the translation $x\mapsto x+t$ of $\mathbb{R}$
   preserves Lebesgue measure. Neither of them is conservative.
1. Let $\alpha\in\mathbb{T}=\mathbb{R}/\mathbb{Z}$. The map $T(k,u)=(k,u+k\alpha)$ of $\mathbb{Z}\times\mathbb{T}$ preserves the product of
   counting measure and the Haar measure $\lambda$ with $\lambda(\mathbb{T})=1$. This measure is infinite, and $T$ is conservative for it.
1. Let $\theta$ be a real number and $N\geq1$ an integer. There are integers $m$ and $q$ with $1\leq m\leq N$ and
   $|m\theta-q|\leq\frac1{N+1}$.
:::

:::{prf:proof}
(1) Every point of a set returns to it.

(2) A bijection of a set onto itself preserves counting measure, and the translations of $\mathbb{R}$ preserve Lebesgue measure by
{prf:ref}`ex-measure-preserving-maps`(3). No point of $\{0\}\subseteq\mathbb{Z}$ returns to this set, and no point of $[0,|t|)$ returns to
this interval. Both sets have positive measure.

(3) The map preserves the measure by {prf:ref}`prop-skew-products`, since every rotation of $\mathbb{T}$ preserves $\lambda$. Each of the
sets $\{k\}\times\mathbb{T}$ is its own preimage, and so the map preserves the restriction of the measure to this set
({prf:ref}`prop-restriction-and-gluing-of-measure-preserving-maps`(1)), which is finite. Hence it is conservative by
{prf:ref}`thm-finite-invariant-measures-are-conservative`(2) and {prf:ref}`prop-operations-on-conservative-maps`(3).

(4) Let $\frac1{N+1}<\varepsilon<1$, and let $A$ be the image of $[0,\varepsilon)$ in $\mathbb{T}$. The rotation by the class of $\theta$
preserves $\lambda$, and $\lambda(\mathbb{T})=1<(N+1)\varepsilon=(N+1)\lambda(A)$. By
{prf:ref}`thm-finite-invariant-measures-are-conservative`(1) there are $m$ with $1\leq m\leq N$ and two points of $A$ whose difference is
the class of $m\theta$. So $|m\theta-q|<\varepsilon$ for some integer $q$. We do this for a sequence of numbers $\varepsilon$ that tends to
$\frac1{N+1}$. One number $m$ occurs infinitely often, and the distance from $m\theta$ to the nearest integer is at most $\frac1{N+1}$.
:::

Item (4) is Dirichlet's approximation theorem, which the bound for the first return in
{prf:ref}`thm-finite-invariant-measures-are-conservative`(1) proves again. The form with $1\leq m\leq N+1$ and $|m\theta-q|<\frac1{N+1}$ is
the case of one number in {prf:ref}`cor-simultaneous-approximation`, which follows from Minkowski's theorem on linear forms.

:::{prf:example} Boole's transformation
:label: ex-boole-transformation

Let $T\colon\mathbb{R}\to\mathbb{R}$ be the map with $T(x)=x-\frac1x$ for $x\neq0$ and $T(0)=0$. It preserves Lebesgue measure $\lambda$,
and it is conservative for $\lambda$.
:::

:::{prf:proof}
The map is measurable by {prf:ref}`prop-measurable-in-pieces`(1). For $y\in\mathbb{R}$ the equation $x-\frac1x=y$ is equivalent to
$x^2-yx-1=0$. It has a negative solution $x_1(y)$ and a positive solution $x_2(y)$, and $x_1(y)+x_2(y)=y$. The function $x\mapsto x-\frac1x$
is continuous and strictly increasing on $(-\infty,0)$ and on $(0,\infty)$, and it maps both intervals onto $\mathbb{R}$. So for $a<b$ the
preimage of $(a,b]$ is, up to the point $0$, the union of the disjoint intervals $(x_1(a),x_1(b)]$ and $(x_2(a),x_2(b)]$, and

$$
\lambda(T^{-1}((a,b]))=x_1(b)-x_1(a)+x_2(b)-x_2(a)=b-a .
$$

By the uniqueness in {prf:ref}`thm-lebesgue-measure` we have $T_{*}\lambda=\lambda$.

We show that every orbit visits the set $[-1,1]$, which has finite measure. Let $x>1$, and suppose that $T^n(x)>1$ for every
$n\in\mathbb{N}$. The numbers $x_n=T^n(x)$ satisfy $x_{n+1}=x_n-\frac1{x_n}<x_n$, and so they converge to a number $l\geq1$ with
$l=l-\frac1l$, which is impossible. Hence there is a least $n$ with $T^n(x)\leq1$. Since $T(y)>0$ for $y>1$, we have $T^n(x)\in(0,1]$. If
$x<-1$, the claim follows from $T(-x)=-T(x)$. So $T$ is conservative by {prf:ref}`prop-conservative-by-visits-to-a-finite-set`.
:::

% history

The recurrence theorem is in Poincaré's memoir of 1890 on the three-body problem. It concerns a system of differential equations whose
solutions remain in a bounded region and preserve the volume, and it says that every region, however small, is crossed infinitely often by
some solutions. The proof compares the volumes of the images of the region at equidistant times, as in
{prf:ref}`thm-finite-invariant-measures-are-conservative` (§ 8, Théorème I, pp. 69–70 of {cite}`Poincare1890TroisCorps`). A corollary makes
precise in which sense the solutions that cross the region only finitely often are exceptional: with probabilities that are proportional to
volumes, the probability that a solution which starts in the region crosses it at most $k$ times is zero for every $k$ (§ 8, pp. 71–72 of
{cite}`Poincare1890TroisCorps`). The memoir then extends the theorem to positive integral invariants in any number of variables, and to
solutions that need not be bounded if the invariant of the whole space is finite (§ 8, pp. 72–73 of {cite}`Poincare1890TroisCorps`).

In 1935 Khintchine stated the theorem for a flow on a set $V$ that preserves a measure $\mu$, in the form of
{prf:ref}`thm-poincare-recurrence`(3), and sharpened it: for a set $E$ of positive measure and $\varepsilon>0$, the times at which $E$ and
its image have an intersection of measure greater than $\mu(E)^2/\mu(V)-\varepsilon$ are relatively dense (p. 177 of
{cite}`Khintchine1935`). An article of Birkhoff and Koopman of 1932 credits the form of the theorem with an exceptional set of measure zero
(p. 280, and note 7, p. 282 of {cite}`BirkhoffKoopman1932`) to a paper of Carathéodory of 1919 {cite:p}`Caratheodory1919`. Halmos's survey
of 1949 states the theorem for measurable sets and for almost every point and refers for it to the same paper (p. 1015 of
{cite}`Halmos1949`). We have not seen that paper.

The word wandering is used in the paper of Birkhoff and Smith of 1928, for regions no two of whose images under the iterates of a map meet
(pp. 368–369 of {cite}`BirkhoffSmith1928`). In 1932 Hopf characterised the transformations that have a finite invariant measure by a
property of incompressibility that involves divisions of the sets into countably many pieces (pp. 374 and 387 of {cite}`Hopf1932Measure`).
Halmos's survey of 1949 uses the word incompressible for bijective maps that respect null sets, in an ergodic theorem for maps that need not
preserve a measure (Section 3, p. 1017 of {cite}`Halmos1949`). Maharam's paper of 1964 states the equivalence of the conditions (b) and (d)
of {prf:ref}`thm-conservative-criteria`, in terms of wandering sets and incompressible maps, for bijective maps of $\sigma$-finite measure
spaces that respect null sets in both directions, and adds that such a map is incompressible if and only if its inverse is (2.3, pp. 36–37
of {cite}`Maharam1964`); this is {prf:ref}`prop-operations-on-conservative-maps`(5) for these maps. The paper credits the statement on
iterates in {prf:ref}`thm-iterates-of-conservative-maps` to Halmos (footnote 2, p. 37 of {cite}`Maharam1964`) and names p. 738 of a paper of
1947 {cite:p}`Halmos1947`, which we have not seen.

The survey of Danilenko and Silva collects the equivalent forms of conservativity for invertible maps (Proposition 2.1 of
{cite}`DanilenkoSilva2022`). For maps that need not be bijective Kotus and Urbański prove the recurrence theorem, under the name of Halmos's
recurrence theorem (Theorem 2.1.7 and Corollary 2.1.8 of {cite}`KotusUrbanski2020`). Frantzikinakis and McCutcheon give the forms of the
theorem for sets, for points, and for metric spaces, with the remark that they hold for conservative systems (Theorems 2.1–2.3 of
{cite}`FrantzikinakisMcCutcheon2007`). For probability measures on metric spaces with a countable base,
{prf:ref}`thm-almost-every-point-is-recurrent` is stated in a paper of Hussain, Li, Simmons, and Wang (Section 1 of
{cite}`HussainLiSimmonsWang2022`) and proved in the lecture notes of Hochman (Proposition 2.2.5 of {cite}`Hochman2013`). The surveys and
notes of this paragraph are cited in the versions that their authors have posted.

In a memoir of 1857 Boole proved that the integrals of $f\big(x-\frac{a_1}{x-\lambda_1}-\dots-\frac{a_n}{x-\lambda_n}\big)$ and of $f(x)$
over the real line are equal, for positive numbers $a_1,\dots,a_n$, real numbers $\lambda_1,\dots,\lambda_n$, and an arbitrary function $f$,
which may be discontinuous (Articles 31–33, pp. 778–780 of {cite}`Boole1857`). This is a statement about integrals; the case of
$f(x-\frac1x)$ expresses that the map of {prf:ref}`ex-boole-transformation` preserves Lebesgue measure. According to the memoir the equation
had been published before, without a proof (Article 1, p. 745, and Article 33, p. 780 of {cite}`Boole1857`). Blackmore, Balinsky, Kycia, and
Prykarpatski attribute the map to this memoir and check that it preserves Lebesgue measure. They report that Adler and Weiss proved in 1973
that it is ergodic, by means of the interval $[-1,1]$, which almost every orbit visits (Section 3, pp. 8–9 of
{cite}`BlackmoreBalinskyKyciaPrykarpatski2021`). We have not seen the paper of Adler and Weiss. The proof of conservativity in
{prf:ref}`ex-boole-transformation` uses the same interval.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. Conservative maps are in
`Mathlib/Dynamics/Ergodic/Conservative.lean`, and the bound for the first return is in `Mathlib/Dynamics/Ergodic/MeasurePreserving.lean`
(both by Yury Kudryashov). The recurrence in open sets is in `TauCeti/Dynamics/Ergodic/Conservative.lean` (by the Tau Ceti contributors).
The definition of conservative maps by a single returning point is the one of Mathlib, and wandering sets do not occur in these files.
