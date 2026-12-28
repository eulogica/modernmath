(sec-preperiodic-points)=
# Preperiodic points

A point is preperiodic under a map if some iterate of the map sends it to a periodic point. This means that its forward orbit is finite:
after a number of steps, the preperiod, the orbit runs round a cycle. For example, the map $x\mapsto x^2$ of the residue classes modulo $13$
sends $2$ to $4$, then to $3$ and to $9$, and then to $3$ again, because $81\equiv3$. So the class of $2$ is not periodic, but it is
preperiodic with preperiod $2$, and its orbit ends in a cycle with two points. Under a map of a finite set all points are preperiodic. On an
infinite set there can be points that are not preperiodic: the preperiodic points of the map $z\mapsto z^2$ of the complex numbers are only
$0$ and the roots of unity.

This page contains, as its main results, the theorem that the preperiod and the eventual period describe a finite orbit completely
({prf:ref}`thm-shape-of-a-finite-orbit`); for a map of a finite set, the theorems that the images of its high iterates are the set of the
periodic points ({prf:ref}`thm-images-of-iterates-on-finite-sets`) and that its iterates with the exponents $n!$ are finally constant and
idempotent ({prf:ref}`thm-factorial-iterates-on-finite-sets`); the theorem that the preperiodic points of the map $x\mapsto x^d$ with
$d\geq2$ on a group, or on a monoid with left cancellation, are the elements of finite order
({prf:ref}`thm-preperiodic-points-of-power-maps`); the theorem that the fixed points of the iterates of a map are sorted by the periodic
orbits ({prf:ref}`thm-fixed-points-of-iterates-by-orbits`), which gives a formula for the number of the periodic orbits of length $n$ if
there are only finitely many periodic points of period $n$ ({prf:ref}`cor-number-of-periodic-orbits`); and the product formula for the zeta
function of a map that has only finitely many periodic points of each period $n\geq1$ ({prf:ref}`thm-product-formula-for-zeta-functions`).

It also contains the definition of preperiodic points ({prf:ref}`def-preperiodic-point`); their behaviour under iteration
({prf:ref}`prop-preperiodic-points-under-iteration`) and under semiconjugacies ({prf:ref}`prop-preperiodic-points-under-semiconjugacies`);
the effect of the iterates $f^{n!}$ on a finite orbit ({prf:ref}`cor-factorial-iterates-of-a-preperiodic-point`); the preperiods and
eventual periods for iterates, images, and products ({prf:ref}`prop-rules-for-preperiods`); the preperiods and eventual periods of the
elements of finite order of a group for the maps $x\mapsto x^d$ ({prf:ref}`prop-preperiods-of-power-maps`); the definition of periodic
orbits ({prf:ref}`def-periodic-orbit`) and their properties ({prf:ref}`prop-periodic-orbits`); the description of the periodic points of
period $n$ by cyclic chains of $n$ points ({prf:ref}`prop-cyclic-chains`); and examples ({prf:ref}`ex-preperiodic-points`).

**Conventions.** The notation is that of [](#sec-periodic-points). In particular $\mathbb{N}=\{0,1,2,\dots\}$, $f^0$ is the identity,
$\mathrm{Per}_n(f)$ is the set of the points $x$ with $f^n(x)=x$, $\mathrm{Per}(f)$ is the union of the sets $\mathrm{Per}_n(f)$ with
$n\geq1$, and $p_f(x)$ is the minimal period of $x$, which is $0$ if $x$ is not periodic. A map $\varphi\colon X\to Y$ semiconjugates
$f\colon X\to X$ to $g\colon Y\to Y$ if $\varphi\circ f=g\circ\varphi$. The forward orbit of $x$ is $O^+_f(x)=\{f^n(x):n\in\mathbb{N}\}$.
The number of elements of a finite set $A$ is $|A|$.

(sec-pre-definition)=
## Definition and first properties

:::{prf:definition} Preperiodic points, preperiod, eventual period
:label: def-preperiodic-point

Let $f\colon X\to X$ be a map of a set $X$. A point $x\in X$ is a *preperiodic point* of $f$ if $f^m(x)\in\mathrm{Per}(f)$ for some
$m\in\mathbb{N}$. The least such $m$ is the *preperiod* of $x$, and the minimal period of $f^m(x)$ for this $m$ is the *eventual period* of
$x$. The set of the preperiodic points of $f$ is denoted by $\mathrm{PrePer}(f)$. A preperiodic point is *strictly preperiodic* if it is not
periodic, that is, if its preperiod is not $0$.
:::

By {prf:ref}`prop-finite-forward-orbits`(2) a point $x$ is preperiodic if and only if its forward orbit is finite, and if and only if
$f^m(x)=f^n(x)$ for some $m<n$. A periodic point has the preperiod $0$, and its eventual period is its minimal period. Preperiodic points
are also called eventually periodic. Points with an infinite forward orbit are sometimes called wandering. This is a different notion from
the wandering points of a continuous map on [](#sec-non-wandering-points).

:::{prf:proposition} Preperiodic points and iteration
:label: prop-preperiodic-points-under-iteration

Let $f\colon X\to X$ be a map of a set $X$, and let $x\in X$.

1. Every periodic point of $f$ is preperiodic. If $X$ is finite, then $\mathrm{PrePer}(f)=X$.
1. For $k\in\mathbb{N}$ the point $f^k(x)$ is preperiodic if and only if $x$ is preperiodic. So
   $f^{-1}(\mathrm{PrePer}(f))=\mathrm{PrePer}(f)$ and $f(\mathrm{PrePer}(f))\subseteq\mathrm{PrePer}(f)$.
1. If $k\geq1$, then $\mathrm{PrePer}(f^k)=\mathrm{PrePer}(f)$.
1. If $x$ is not preperiodic and $F\subseteq X$ is a finite set, then $f^n(x)\in F$ for only finitely many $n\in\mathbb{N}$.
:::

:::{prf:proof}
(1) If $x\in\mathrm{Per}(f)$, then $m=0$ satisfies the condition in {prf:ref}`def-preperiodic-point`. If $X$ is finite, then every forward
orbit is finite, and the claim follows from {prf:ref}`prop-finite-forward-orbits`(2).

(2) If $f^m(f^k(x))$ is periodic, then so is $f^{m+k}(x)$, which is the same point. Conversely let $f^m(x)$ be periodic. Then
$f^m(f^k(x))=f^k(f^m(x))$ is periodic by {prf:ref}`prop-periodic-points`(1). The case $k=1$ gives the two claims on sets.

(3) By {prf:ref}`prop-finite-forward-orbits`(2) a point $x$ is preperiodic for $f^k$ if and only if $f^{ki}(x)=f^{kj}(x)$ for some $i<j$.
This implies that $x$ is preperiodic for $f$, because $ki<kj$. Conversely, if $x$ is preperiodic for $f$, then the set $O^+_f(x)$ is finite.
It contains $O^+_{f^k}(x)$, and so $x$ is preperiodic for $f^k$.

(4) By {prf:ref}`prop-finite-forward-orbits`(2) the points $f^n(x)$ with $n\in\mathbb{N}$ are distinct. So each element of $F$ is $f^n(x)$
for at most one $n$.
:::

In (3) the condition $k\geq1$ cannot be omitted, since every point is fixed by $f^0$.

:::{prf:proposition} Preperiodic points and semiconjugacies
:label: prop-preperiodic-points-under-semiconjugacies

Let $\varphi\colon X\to Y$ be a map of sets that semiconjugates $f\colon X\to X$ to $g\colon Y\to Y$.

1. If $x\in X$ is a preperiodic point of $f$, then $\varphi(x)$ is a preperiodic point of $g$.
1. If $\varphi$ is injective, then $\varphi^{-1}(\mathrm{PrePer}(g))=\mathrm{PrePer}(f)$.
1. If $\varphi$ is bijective, then $\varphi(\mathrm{PrePer}(f))=\mathrm{PrePer}(g)$.
:::

:::{prf:proof}
We have $g^n(\varphi(x))=\varphi(f^n(x))$ for all $n\in\mathbb{N}$. Hence $\varphi(O^+_f(x))=O^+_g(\varphi(x))$. If the first orbit is
finite, then so is the second one, and the converse holds if $\varphi$ is injective. By {prf:ref}`prop-finite-forward-orbits`(2) this proves
(1) and (2). If $\varphi$ is bijective, then $\varphi(\varphi^{-1}(B))=B$ for every $B\subseteq Y$, and (3) follows from (2).
:::

In (3) it is not enough that $\varphi$ is surjective. The map $n\mapsto n+1$ of $\mathbb{N}$ has no preperiodic points, and the map from
$\mathbb{N}$ onto a set with one point semiconjugates it to the identity.

(sec-pre-shape)=
## The shape of a finite orbit

The iterates of a preperiodic point form a path that leads into a cycle, like the Greek letter $\rho$. The length of the path is the
preperiod, the length of the cycle is the eventual period, and these two numbers determine which of the iterates are equal.

:::{prf:theorem} Shape of a finite orbit
:label: thm-shape-of-a-finite-orbit

Let $f\colon X\to X$ be a map of a set $X$, and let $x$ be a preperiodic point of $f$ with preperiod $m$ and eventual period $p$. Let
$i,j,k\in\mathbb{N}$.

1. The point $f^k(x)$ is periodic if and only if $k\geq m$. In this case its minimal period is $p$.
1. If $i\leq j$, then $f^i(x)=f^j(x)$ if and only if $i=j$, or $i\geq m$ and $p$ divides $j-i$.
1. The forward orbit of $x$ has exactly $m+p$ points, and these are $x,f(x),\dots,f^{m+p-1}(x)$. The last $p$ of them are periodic, and the
   first $m$ are not.
:::

:::{prf:proof}
(1) Let $y=f^m(x)$. By definition, $y$ is periodic with minimal period $p$, and $f^k(x)$ is not periodic for $k<m$. For $k\geq m$ we have
$f^k(x)=f^{k-m}(y)$. This point is periodic by {prf:ref}`prop-periodic-points`(1), with minimal period $p$ by
{prf:ref}`thm-minimal-period`(3).

(2) Let $i<j$, and let $z=f^i(x)$. Then $f^j(x)=f^{j-i}(z)$. If this point is $z$, then $z$ is periodic, and so $i\geq m$ by (1). If
$i\geq m$, then $z$ has the minimal period $p$ by (1), and $f^{j-i}(z)=z$ if and only if $p$ divides $j-i$ by
{prf:ref}`thm-minimal-period`(1).

(3) If $i<j<m+p$ and $i\geq m$, then $0<j-i<p$. So the points $f^k(x)$ with $k<m+p$ are distinct by (2). For $k\geq m+p$ we have
$f^k(x)=f^{k-p}(x)$ by (2), because $k-p\geq m$. By induction on $k$ every point of the forward orbit is one of the points
$x,\dots,f^{m+p-1}(x)$. The last claim is (1).
:::

By (1), the eventual period of $x$ is the minimal period of each periodic point in the forward orbit of $x$.

:::{prf:corollary} Factorial iterates of a preperiodic point
:label: cor-factorial-iterates-of-a-preperiodic-point

Let $f\colon X\to X$ be a map of a set $X$, let $x\in X$ be a point whose forward orbit is finite, and let $N$ be the number of its points.
If $k\geq N$ and $n\geq N$, then $f^k(x)$ is fixed by $f^{n!}$.
:::

:::{prf:proof}
By {prf:ref}`prop-finite-forward-orbits`(2) the point $x$ is preperiodic. Let $m$ be its preperiod and $p$ its eventual period. By
{prf:ref}`thm-shape-of-a-finite-orbit`(3) we have $N=m+p$, where $p\geq1$. So $k\geq m$, and $p\leq n$ divides $n!$. Then
$f^{k+n!}(x)=f^k(x)$ by {prf:ref}`thm-shape-of-a-finite-orbit`(2).
:::

The proof shows that the condition $k\geq N-1$ is sufficient.

:::{prf:proposition} Rules for preperiods and eventual periods
:label: prop-rules-for-preperiods

Let $f\colon X\to X$ and $g\colon Y\to Y$ be maps of sets, and let $x$ be a preperiodic point of $f$ with preperiod $m$ and eventual period
$p$.

1. The point $f(x)$ has the preperiod $\max(m-1,0)$ and the eventual period $p$.
1. For $k\geq1$ the point $x$ has, as a preperiodic point of $f^k$, the preperiod $\lceil\frac mk\rceil$ and the eventual period
   $\frac p{\gcd(p,k)}$.
1. Let $\varphi\colon X\to Y$ be a map that semiconjugates $f$ to $g$. Then the preperiod of $\varphi(x)$ is at most $m$, and its eventual
   period divides $p$. If $\varphi$ is injective, then $\varphi(x)$ has the preperiod $m$ and the eventual period $p$.
1. A point $(x',y)$ of $X\times Y$ is preperiodic for the map $f\times g\colon(x',y)\mapsto(f(x'),g(y))$ if and only if $x'$ is preperiodic
   for $f$ and $y$ is preperiodic for $g$. If $y$ has the preperiod $n$ and the eventual period $q$, then $(x,y)$ has the preperiod
   $\max(m,n)$ and the eventual period $\operatorname{lcm}(p,q)$.
:::

:::{prf:proof}
Throughout the proof we use that $p_f(f^k(x))$ is $p$ for $k\geq m$ and $0$ for $k<m$, by {prf:ref}`thm-shape-of-a-finite-orbit`(1).

(1) The point $f^k(f(x))=f^{k+1}(x)$ is periodic if and only if $k\geq m-1$, and then it has the minimal period $p$.

(2) For $i\in\mathbb{N}$ let $z=(f^k)^i(x)=f^{ki}(x)$. By {prf:ref}`prop-minimal-period-operations`(1) the minimal period of $z$ for $f^k$
is the quotient of $p_f(z)$ by $\gcd(p_f(z),k)$. So $z$ is periodic for $f^k$ if and only if $ki\geq m$, that is,
$i\geq\lceil\frac mk\rceil$, and then its minimal period for $f^k$ is $\frac p{\gcd(p,k)}$.

(3) Let $z=f^k(x)$, so that $g^k(\varphi(x))=\varphi(z)$. If $k\geq m$, then $z\in\mathrm{Per}_p(f)$, and $\varphi(z)\in\mathrm{Per}_p(g)$
by {prf:ref}`prop-periodic-points`(3). So the preperiod of $\varphi(x)$ is at most $m$, and its eventual period divides $p$ by
{prf:ref}`thm-minimal-period`(1). If $\varphi$ is injective, then $g^n(\varphi(z))=\varphi(f^n(z))$ is equal to $\varphi(z)$ if and only if
$f^n(z)=z$. So $\varphi(z)$ has the same minimal period as $z$, for every $k$.

(4) If $x'$ and $y$ are preperiodic, then $(f\times g)^k(x',y)=(f^k(x'),g^k(y))$ is periodic for large $k$, because its minimal period is
$\operatorname{lcm}\bigl(p_f(f^k(x')),p_g(g^k(y))\bigr)$ by {prf:ref}`prop-minimal-period-operations`(3). Conversely, the projections of
$X\times Y$ to $X$ and $Y$ semiconjugate $f\times g$ to $f$ and to $g$, and {prf:ref}`prop-preperiodic-points-under-semiconjugacies`(1)
applies. For $x'=x$ the least common multiple is not $0$ if and only if $k\geq m$ and $k\geq n$, and then it is $\operatorname{lcm}(p,q)$.
:::

(sec-pre-finite-sets)=
## Maps of finite sets

Every point is preperiodic under a map of a finite set, and the number of the points bounds all preperiods and all eventual periods.

:::{prf:theorem} Images of the iterates of a map of a finite set
:label: thm-images-of-iterates-on-finite-sets

Let $X$ be a finite set with $N$ elements, and let $f\colon X\to X$ be a map. Then $f^n(X)=\mathrm{Per}(f)$ for all $n\geq N$, and

$$
\bigcap_{k\in\mathbb{N}}f^k(X)=\mathrm{Per}(f).
$$
:::

:::{prf:proof}
Let $y\in\mathrm{Per}(f)$, so that $f^p(y)=y$ for some $p\geq1$, and let $k\in\mathbb{N}$. Then $f^{pk}(y)=y$ by
{prf:ref}`prop-periodic-points`(1), and so $y=f^k(f^{pk-k}(y))\in f^k(X)$. Hence $\mathrm{Per}(f)\subseteq f^k(X)$ for every $k$.

Let $n\geq N$ and $x\in X$. By {prf:ref}`prop-preperiodic-points-under-iteration`(1) the point $x$ is preperiodic. Let $m$ be its preperiod.
By {prf:ref}`thm-shape-of-a-finite-orbit`(3) the forward orbit of $x$ has more than $m$ points, and so $m<N\leq n$. Then $f^n(x)$ is
periodic by {prf:ref}`thm-shape-of-a-finite-orbit`(1). Hence $f^n(X)\subseteq\mathrm{Per}(f)$. This proves the first claim, and the second
one follows, because the intersection is contained in $f^N(X)$.
:::

If $N\geq1$, then the proof shows that $f^{N-1}(X)=\mathrm{Per}(f)$. The exponent $N-1$ cannot be replaced by a smaller one, as the map of
$\{0,1,\dots,N-1\}$ with $0\mapsto0$ and $i\mapsto i-1$ for $i\geq1$ shows. For the map $n\mapsto n+1$ of $\mathbb{N}$ the intersection of
the images and the set of the periodic points are both empty, but no iterate has an empty image. For the map $n\mapsto n+1$ of $\mathbb{Z}$
the intersection is $\mathbb{Z}$, and there are no periodic points. If $X$ is finite and $f$ is injective, then all points are periodic
(compare {prf:ref}`prop-periodic-finite`(3)).

:::{prf:theorem} Idempotent iterates of a map of a finite set
:label: thm-factorial-iterates-on-finite-sets

Let $X$ be a finite set with $N$ elements, let $f\colon X\to X$ be a map, and let $m\geq N$ be an integer.

1. $f^{n!}=f^{m!}$ for all $n\geq m$.
1. The map $f^{m!}$ is idempotent, that is, $f^{m!}\circ f^{m!}=f^{m!}$, and its image is $\mathrm{Per}(f)$.
1. The map $f^{m!-1}$ sends $\mathrm{Per}(f)$ into itself, and its restriction to $\mathrm{Per}(f)$ is the inverse of the restriction of
   $f$.
:::

:::{prf:proof}
Let $x\in X$. By {prf:ref}`prop-preperiodic-points-under-iteration`(1) the point $x$ is preperiodic. Let $l$ be its preperiod and $p$ its
eventual period. The forward orbit of $x$ has $l+p$ points by {prf:ref}`thm-shape-of-a-finite-orbit`(3), so that $l+p\leq N\leq m$. Hence
$m!\geq m\geq l$, and $p$ divides $m!$ and $n!$ for $n\geq m$. By {prf:ref}`thm-shape-of-a-finite-orbit`(2) we get $f^{n!}(x)=f^{m!}(x)$ and
$f^{2\cdot m!}(x)=f^{m!}(x)$. This proves (1) and the first claim in (2). The second one is
{prf:ref}`thm-images-of-iterates-on-finite-sets`, because $m!\geq m\geq N$.

(3) By {prf:ref}`prop-periodic-points`(1) the map $f$ and its iterates send $\mathrm{Per}(f)$ into itself. Let $y\in\mathrm{Per}(f)$. By (2)
we have $y=f^{m!}(x)$ for some $x\in X$, and so $f^{m!}(y)=y$. Since $m!\geq1$, this says that $f(f^{m!-1}(y))=y$ and $f^{m!-1}(f(y))=y$.
:::

The map $f^{m!}$ is the only idempotent map among the iterates $f^n$ with $n\geq1$. For if $a,b\geq1$ and $f^a$ and $f^b$ are idempotent,
then $f^a=(f^a)^b=f^{ab}=(f^b)^a=f^b$.

(sec-pre-power-maps)=
## Power maps

An element $g$ of a monoid has *finite order* if $g^n=1$ for some $n\geq1$, and the least such $n$ is its *order*.

:::{prf:theorem} Preperiodic points of power maps
:label: thm-preperiodic-points-of-power-maps

Let $M$ be a monoid with left cancellation: if $a,b,c\in M$ and $ab=ac$, then $b=c$. Let $d\geq2$ be an integer. An element $g\in M$ is a
preperiodic point of the map $x\mapsto x^d$ of $M$ if and only if $g$ has finite order.
:::

:::{prf:proof}
The $k$-th iterate of the map sends $g$ to $g^{d^k}$. If $g$ is preperiodic, then $g^{d^i}=g^{d^j}$ for some $i<j$ by
{prf:ref}`prop-finite-forward-orbits`(2). We cancel $g^{d^i}$ and obtain $g^n=1$ with $n=d^j-d^i$. Here $n\geq1$, because $d\geq2$.
Conversely let $g^n=1$ with $n\geq1$. Then every power of $g$ is one of the elements $1,g,\dots,g^{n-1}$. So the forward orbit of $g$ is
finite, and $g$ is preperiodic by {prf:ref}`prop-finite-forward-orbits`(2).
:::

For $d=1$ every element is a fixed point, and for $d=0$ every element is sent to the fixed point $1$. So the condition $d\geq2$ cannot be
omitted if $M$ has elements of infinite order. Without cancellation an element $e\neq1$ with $e^2=e$ is a fixed point of the map, but it
does not have finite order. For the group $\mathbb{R}/\mathbb{Z}$ and $d=2$ the theorem is
{prf:ref}`prop-finite-orbits-of-the-doubling-map`.

For an element $g$ of an arbitrary semigroup, and $d\geq2$, the same argument shows that $g$ is a preperiodic point of $x\mapsto x^d$ if and
only if $g$ has only finitely many powers: if $g^a=g^b$ with $1\leq a<b$, then $g^k=g^{k-(b-a)}$ for all $k\geq b$, and so every power of
$g$ is one of the elements $g,g^2,\dots,g^{b-1}$.

In a group the preperiod and the eventual period of an element of finite order can be read off from the order: the part of the order that is
composed of prime divisors of $d$ gives the preperiod, and the rest gives the eventual period.

:::{prf:proposition} Preperiods and periods of power maps
:label: prop-preperiods-of-power-maps

Let $G$ be a group, $d\in\mathbb{N}$, and let $g\in G$ be an element of finite order $n$. Let $n'$ be the greatest divisor of $n$ that is
coprime to $d$. Then $g$ is a preperiodic point of the map $x\mapsto x^d$ of $G$. Its preperiod is the least $k\in\mathbb{N}$ such that $n$
divides $d^kn'$, and its eventual period is the order of $d$ modulo $n'$. In particular $g$ is periodic if and only if $n$ and $d$ are
coprime.
:::

:::{prf:proof}
Let $f(x)=x^d$, so that $f^k(g)=g^{d^k}$, where $d^0=1$. The number $n$ is the minimal period of the point $1$ for the map $x\mapsto gx$ of
$G$. So $g^j=1$ for $j\in\mathbb{Z}$ if and only if $n$ divides $j$, by {prf:ref}`prop-action-period`.

Let $n=n'n''$. Every prime divisor $q$ of $n''$ divides $d$, because otherwise $n'q$ would be a greater divisor of $n$ that is coprime to
$d$ ({prf:ref}`prop-coprime-divisibility`(4)). It follows that $n'$ and $n''$ are coprime, that $n''$ is coprime to $d^l-1$ for every
$l\geq1$, and that $n''$ divides $d^k$ for large $k$. Moreover $n'$ is coprime to every power of $d$.

Let $k\in\mathbb{N}$ and $l\geq1$. Then $f^{k+l}(g)=f^k(g)$ if and only if $n'n''$ divides $d^k(d^l-1)$. By
{prf:ref}`prop-coprime-divisibility`(2) and (3) this holds if and only if $n'$ divides $d^l-1$ and $n''$ divides $d^k$. The first condition
holds exactly for the multiples $l$ of the order of $d$ modulo $n'$ ({prf:ref}`prop-order-properties`(1)). So $f^k(g)$ is periodic if and
only if $n''$ divides $d^k$, and then its minimal period is this order. The condition that $n''$ divides $d^k$ means that $n$ divides
$d^kn'$, and it holds for large $k$. For $k=0$ it means that $n=n'$, that is, that $n$ and $d$ are coprime.
:::

(sec-pre-periodic-orbits)=
## Periodic orbits

The periodic points of a map are divided into cycles, and the map moves the points of each cycle round.

:::{prf:definition} Periodic orbit
:label: def-periodic-orbit

Let $f\colon X\to X$ be a map of a set $X$. A *periodic orbit* or *cycle* of $f$ is the forward orbit $O^+_f(x)$ of a periodic point $x$ of
$f$. The number of its points is its *length*.
:::

:::{prf:proposition} Properties of periodic orbits
:label: prop-periodic-orbits

Let $f\colon X\to X$ be a map of a set $X$.

1. Let $x$ be a periodic point with minimal period $p$. Then its periodic orbit has the length $p$. It consists of the points
   $x,f(x),\dots,f^{p-1}(x)$, which all have the minimal period $p$, and $f$ permutes these points cyclically.
1. Two periodic orbits of $f$ are equal or disjoint. So the periodic orbits form a partition of $\mathrm{Per}(f)$.
1. Let $x_i$, $i\in I$, be a family of points that contains exactly one point of each periodic orbit, and let $d_i$ be the minimal period of
   $x_i$. Then for every $y\in\mathrm{Per}(f)$ there are exactly one $i\in I$ and exactly one $j\in\{0,\dots,d_i-1\}$ with $y=f^j(x_i)$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-minimal-period`(3) the points $x,\dots,f^{p-1}(x)$ are distinct, they have the minimal period $p$, and each point
$f^k(x)$ is one of them. The map $f$ sends $f^j(x)$ to $f^{j+1}(x)$, and $f^p(x)=x$.

(2) Let $z=f^i(x)$ be a point of the orbit of $x\in\mathrm{Per}(f)$, and let $p$ be the minimal period of $x$. Then
$O^+_f(z)\subseteq O^+_f(x)$. Since $f^{pi}(x)=x$ by {prf:ref}`prop-periodic-points`(1), we have $x=f^{pi-i}(z)\in O^+_f(z)$, and so
$O^+_f(x)\subseteq O^+_f(z)$. Hence a periodic orbit is the forward orbit of each of its points, and two periodic orbits with a common point
are equal. Every periodic point lies in its own forward orbit, and all points of a periodic orbit are periodic by (1).

(3) By (2) the point $y$ lies in exactly one periodic orbit, and this is the orbit of $x_i$ for exactly one $i$. By (1) it is $f^j(x_i)$ for
exactly one $j<d_i$.
:::

A periodic point of period $n$ is a solution of the equation $f^n(x)=x$. One can also look for all points of its orbit at once, as a
solution of the $n$ equations $f(z_i)=z_{i+1}$, in which no iterate of $f$ occurs. The next proposition says that this is the same, also if
the whole orbit is required to lie in a given set $D$.

:::{prf:proposition} Periodic points and cyclic chains
:label: prop-cyclic-chains

Let $f\colon X\to X$ be a map of a set $X$, let $D\subseteq X$, and let $n\geq1$. Let $C$ be the set of the families
$z=(z_i)_{i\in\mathbb{Z}/n\mathbb{Z}}$ of points of $D$ with $f(z_i)=z_{i+1}$ for all $i\in\mathbb{Z}/n\mathbb{Z}$.

1. The map $z\mapsto z_0$ is a bijection from $C$ onto the set of the points $x\in\mathrm{Per}_n(f)$ with $x,f(x),\dots,f^{n-1}(x)\in D$.
   The inverse map sends $x$ to the family with $z_i=f^k(x)$ if $i$ is the class of $k\in\{0,\dots,n-1\}$.
1. Let $z,z'\in C$. Then $z'_0=f(z_0)$ if and only if $z'_i=z_{i+1}$ for all $i$.
:::

:::{prf:proof}
(1) Let $z\in C$. By induction on $k$, the value of $z$ at the class of $k\in\mathbb{N}$ is $f^k(z_0)$. For $k=n$ this gives $f^n(z_0)=z_0$,
and for $k<n$ it shows that $f^k(z_0)\in D$ and that $z$ is determined by $z_0$. Conversely let $x\in\mathrm{Per}_n(f)$ with $f^k(x)\in D$
for $k<n$. By {prf:ref}`prop-periodic-points`(2) the point $f^k(x)$ depends only on the class of $k$ modulo $n$. So there is a family $z$
whose value at the class of $k$ is $f^k(x)$ for all $k\in\mathbb{N}$. It belongs to $C$, and $z_0=x$.

(2) The family $(z_{i+1})_i$ belongs to $C$, and its value at $0$ is $z_1=f(z_0)$. By (1) an element of $C$ is determined by its value at
$0$.
:::

For $D=X$ the proposition says that the periodic points of period $n$ correspond to the fixed points of the map
$(z_1,\dots,z_n)\mapsto(f(z_n),f(z_1),\dots,f(z_{n-1}))$ of $X^n$.

If a set $\mathrm{Per}_n(f)$ is finite, then its elements can be counted orbit by orbit. The next theorem is the underlying bijection. It
holds without any condition of finiteness.

:::{prf:theorem} Fixed points of the iterates, sorted by orbits
:label: thm-fixed-points-of-iterates-by-orbits

Let $f\colon X\to X$ be a map of a set $X$, let $x_i$, $i\in I$, be a family of points that contains exactly one point of each periodic
orbit of $f$, and let $d_i$ be the minimal period of $x_i$. Then

$$
(i,k,j)\mapsto\bigl(d_ik,\,f^j(x_i)\bigr)
$$

is a bijection from the set of all triples $(i,k,j)$ with $i\in I$, $k\geq1$, and $0\leq j<d_i$ onto the set of all pairs $(n,y)$ with
$n\geq1$ and $y\in\mathrm{Per}_n(f)$.
:::

:::{prf:proof}
Let $n\geq1$ and $y\in\mathrm{Per}_n(f)$. By {prf:ref}`prop-periodic-orbits`(3) we have $y=f^j(x_i)$ for exactly one $i$ and exactly one
$j<d_i$. By {prf:ref}`prop-periodic-orbits`(1) the point $y$ has the minimal period $d_i$, which divides $n$ by
{prf:ref}`thm-minimal-period`(1). So $n=d_ik$ for exactly one $k\geq1$. Conversely, for each triple $(i,k,j)$ the point $f^j(x_i)$ has the
minimal period $d_i$, and so it belongs to $\mathrm{Per}_{d_ik}(f)$.
:::

:::{prf:corollary} Number of periodic orbits
:label: cor-number-of-periodic-orbits

Let $f\colon X\to X$ be a map of a set $X$, and let $n\geq1$ be such that $\mathrm{Per}_n(f)$ is finite. Then $f$ has only finitely many
periodic orbits of length $d$ for each divisor $d$ of $n$. If $c_d$ is their number, then

$$
|\mathrm{Per}_n(f)|=\sum_{d\mid n}d\,c_d
\qquad\text{and}\qquad
c_n=\frac1n\sum_{d\mid n}\mu\Bigl(\frac nd\Bigr)\,|\mathrm{Per}_d(f)|,
$$

where the sums are over the positive divisors of $n$, and $\mu$ is the Möbius function.
:::

:::{prf:proof}
If $d$ divides $n$, then $\mathrm{Per}_d(f)\subseteq\mathrm{Per}_n(f)$ by {prf:ref}`prop-periodic-points`(1), and so $\mathrm{Per}_d(f)$ is
finite. The periodic orbits of length $d$ are contained in $\mathrm{Per}_d(f)$, and they are disjoint and not empty, by
{prf:ref}`prop-periodic-orbits`(1) and (2). So there are only finitely many of them.

Choose the points $x_i$ as in {prf:ref}`thm-fixed-points-of-iterates-by-orbits`. The points of $\mathrm{Per}_n(f)$ correspond to the pairs
$(i,j)$ such that $d_i$ divides $n$ and $0\leq j<d_i$. By {prf:ref}`prop-periodic-orbits`(1) there are $c_d$ indices $i$ with $d_i=d$. This
gives the first formula. It holds for every divisor $d$ of $n$ in the place of $n$ as well, and

$$
\sum_{d\mid n}\mu\Bigl(\frac nd\Bigr)|\mathrm{Per}_d(f)|=\sum_{d\mid n}\mu\Bigl(\frac nd\Bigr)\sum_{e\mid d}e\,c_e
=\sum_{e\mid n}e\,c_e\sum_{t\mid\frac ne}\mu(t),
$$

where $t=\frac nd$ in the last sum. By {prf:ref}`thm-moebius-convolution`(1) the inner sum is $1$ for $e=n$ and $0$ for all other $e$. So
the right-hand side is $n\,c_n$.
:::

In particular $n$ divides $\sum_{d\mid n}\mu(\frac nd)|\mathrm{Per}_d(f)|$, and this sum is not negative. The doubling map of the circle has
$2^d-1$ periodic points of period $d$ ({prf:ref}`thm-periodic-points-of-the-doubling-map`(1)). So it has
$\frac1n\sum_{d\mid n}\mu(\frac nd)(2^d-1)$ periodic orbits of length $n$, for example $2$ of length $3$ and $3$ of length $4$.

The numbers $|\mathrm{Per}_n(f)|$ for all $n\geq1$ are collected in the zeta function of $f$ ({prf:ref}`def-dynamical-zeta-function`). In
terms of the periodic orbits it is a product, like the Euler product of the Riemann zeta function.

:::{prf:theorem} Product formula for the zeta function
:label: thm-product-formula-for-zeta-functions

Let $f\colon X\to X$ be a map of a set $X$ such that $\mathrm{Per}_n(f)$ is finite for every $n\geq1$. Let $c_n$ be the number of the
periodic orbits of $f$ of length $n$, which is finite by {prf:ref}`cor-number-of-periodic-orbits`. Then the zeta function of $f$ is

$$
\zeta_f(z)=\prod_{n\geq1}\frac1{(1-z^n)^{c_n}}=\prod_\gamma\frac1{1-z^{|\gamma|}},
$$

where $\gamma$ runs through the periodic orbits of $f$. In particular the coefficients of $\zeta_f$ are natural numbers.
:::

:::{prf:proof}
The products are infinite in general. They are defined in the ring of formal power series because, for each $r$, only the finitely many
factors with $n\leq r$, or with $|\gamma|\leq r$, can have a non-zero coefficient at one of the powers $z,z^2,\dots,z^r$.

Let $L(t)=\sum_{k\geq1}\frac{t^k}k$ and $E(t)=\exp(L(t))$, as formal power series with rational coefficients. Since
$L'(t)=\sum_{k\geq1}t^{k-1}=\frac1{1-t}$, we have $(1-t)E'(t)=E(t)$. So the derivative of $(1-t)E(t)$ is $0$, and this series is equal to
its constant term $1$. Hence $E(t)=\frac1{1-t}$.

By {prf:ref}`cor-number-of-periodic-orbits` the exponent in the definition of $\zeta_f$ is

$$
\sum_{n\geq1}\frac{z^n}n\sum_{d\mid n}d\,c_d=\sum_{d\geq1}c_d\sum_{k\geq1}\frac{z^{dk}}k=\sum_{d\geq1}c_d\,L(z^d),
$$

where $n=dk$. Let $r\geq1$. Up to terms of degree greater than $r$ this is the finite sum $\sum_{d\leq r}c_dL(z^d)$. For formal power series
$h$ and $h'$ without constant term we have $\exp(h+h')=\exp(h)\exp(h')$ by the binomial formula, and the coefficients of $\exp(h)$ up to
degree $r$ depend only on those of $h$. So up to terms of degree greater than $r$ the series $\zeta_f(z)$ is

$$
\prod_{d\leq r}\exp\bigl(L(z^d)\bigr)^{c_d}=\prod_{d\leq r}\frac1{(1-z^d)^{c_d}}.
$$

This holds for every $r$, and the first formula follows. The second product contains the factor $\frac1{1-z^n}$ exactly $c_n$ times. Finally
$\frac1{1-z^n}=\sum_{k\geq0}z^{nk}$ has coefficients in $\mathbb{N}$.
:::

The coefficient of $z^n$ in $\zeta_f(z)$ is therefore the number of ways to choose a finite collection of periodic orbits, with repetitions
allowed, whose lengths have the sum $n$. For subshifts of finite type the zeta function is given by a determinant
({prf:ref}`thm-zeta-function-of-markov-shifts`).

:::{prf:example} Preperiodic points
:label: ex-preperiodic-points

1. Let $X=\mathbb{Z}/12\mathbb{Z}$ and $f(x)=2x$. The orbits are

   $$
   \begin{gathered}
   1\to2\to4\to8\to4,\qquad5\to10\to8,\qquad7\to2,\qquad11\to10,\\
   3\to6\to0\to0,\qquad9\to6.
   \end{gathered}
   $$

   So $\mathrm{Per}(f)=\{0,4,8\}$, with the fixed point $0$ and a periodic orbit of length $2$. The odd classes have the preperiod $2$, and
   the classes of $2$, $6$, and $10$ have the preperiod $1$. The map $f^2(x)=4x$ is idempotent, because $16\equiv4$ modulo $12$. The class
   of $1$ has the order $12$ in the group $X$. In the notation of {prf:ref}`prop-preperiods-of-power-maps` we have $d=2$, $n=12$, and
   $n'=3$. The order of $2$ modulo $3$ is $2$, and $k=2$ is the least number such that $12$ divides $2^k\cdot3$. The number $2$ is a
   primitive root modulo $13$. So $k\mapsto2^k$ is an isomorphism from $X$ onto the group of the non-zero residue classes modulo $13$, and
   it semiconjugates $f$ to the map $x\mapsto x^2$. The orbit of $1$ becomes $2\to4\to3\to9\to3$.
1. Let $K$ be a field and $d\geq2$. The preperiodic points of the map $x\mapsto x^d$ of $K$ are $0$ and the roots of unity in $K$, by
   {prf:ref}`thm-preperiodic-points-of-power-maps` for the group $K\setminus\{0\}$. The periodic points are $0$ and the roots of unity whose
   order is coprime to $d$, by {prf:ref}`prop-preperiods-of-power-maps`.
1. Let $X$ be the union of two disjoint sets $A$ and $B$, and let $f\colon X\to X$ be a map with $f(A)\subseteq B$ and $f(B)\subseteq A$.
   Then the eventual period of every preperiodic point is even. For the map $\varphi\colon X\to\{0,1\}$ with the value $0$ on $A$ and $1$ on
   $B$ semiconjugates $f$ to the map $t\mapsto1-t$ of $\{0,1\}$, for which both points have the minimal period $2$, and
   {prf:ref}`prop-rules-for-preperiods`(3) applies.
:::

% history

According to Silverman's lecture notes of 2010, the first result on the fields that are generated by preperiodic points is a theorem of
Northcott of 1950: a rational function of degree at least $2$ with coefficients in a number field $K$ has only finitely many preperiodic
points in the projective line over $K$ (Theorem 15, p. 12 of {cite}`Silverman2010`). Northcott's paper was not seen.

Smale's survey of 1967 of differentiable dynamical systems counts periodic points by their minimal periods. For a diffeomorphism whose
iterates have only finitely many fixed points it expresses the numbers of these fixed points by the numbers of the points of each minimal
period, and inverts the formula, on a suggestion of Narasimhan, with the Möbius function (Propositions (4.1) and (4.2), pp. 764–765 of
{cite}`Smale1967`). It writes the zeta function as a product over the periodic orbits if the set of the non-wandering points is finite
(Theorem (4.9), p. 766 of {cite}`Smale1967`). The history of the zeta function is told on [](#sec-subshifts-of-finite-type).

The word prépériodique occurs in the notes that Douady wrote for a course of the first semester of the year 1983–84, on results that Hubbard
and he had obtained in 1981–82 (preface, p. xi of {cite}`DouadyHubbard2007`). Among the polynomials $z^2+c$ for which the critical point $0$
has a finite forward orbit the notes distinguish those for which $0$ is periodic from the strictly preperiodic case, also named after
Misiurewicz, in which some iterate of $0$, but not $0$ itself, is periodic (Exposé IV, § 4, p. 29 of {cite}`DouadyHubbard2007`).

In a paper of 1993 on morphisms of a variety into itself Call and Silverman recall that a point is called pre-periodic if its forward orbit
is finite, and that this means that some iterate is periodic. To a morphism over a number field that multiplies the class of an ample
divisor by a number greater than $1$ they attach a height function that vanishes exactly at these points, and they deduce that only finitely
many of them are defined over the number field (Corollary 1.1.1, p. 168 of {cite}`CallSilverman1993`). For affine and projective spaces they
ascribe this finiteness to Narkiewicz and to Lewis, whose papers were not seen, and in a note added in proof they name Northcott's paper
(pp. 168 and 205 of {cite}`CallSilverman1993`). A conjecture of Morton and Silverman says that the number of the preperiodic points over a
number field $K$ of a morphism of the projective space of dimension $n\geq1$ into itself of degree $d\geq2$, defined over $K$, is bounded by
a constant that depends only on $n$, $d$, and the degree of $K$ (Conjecture 20, p. 16 of {cite}`Silverman2010`). Their paper of 1994, to
which Silverman's notes refer, was not seen. The notes set as exercises that the preperiodic points of $x\mapsto x^d$ with $d\geq2$ on a
group are the elements of finite order, and that the periodic points of a map of a finite set form the image of each sufficiently high
iterate (Exercises A and B, p. 4 of {cite}`Silverman2010`).

The preperiod and the eventual period have a counterpart in the theory of semigroups. If an element $a$ of a semigroup has only finitely
many powers, then the least $m\geq1$ such that $a^m=a^{m+r}$ for some $r\geq1$ is called the index of $a$, and the least such $r$ its period
(pp. 9–12 of {cite}`Howie1995`). For the map $x\mapsto ax$ of the semigroup, the point $a$ has the preperiod $m-1$ and the eventual period
$r$. Some power of $a$ is then idempotent (Proposition 1.2.3, p. 12 of {cite}`Howie1995`). For the semigroup of all maps of a finite set
into itself, {prf:ref}`thm-factorial-iterates-on-finite-sets`(2) names such a power and its image.

% formalisation-note

The formalisation links on this page point to Tau Ceti and to Mathlib. In Tau Ceti the files are `Preperiodic.lean`, `Finite.lean`,
`PeriodicPair.lean`, `Chain.lean`, `FinRotate.lean`, and `Bool.lean` of the directory `TauCeti/Dynamics/PeriodicPts`. They are by the Tau
Ceti contributors; the file `FinRotate.lean` names Codex as its author. Mathlib defines the periodic orbit of a point as a cyclic list, in
`Mathlib/Dynamics/PeriodicPts/Defs.lean` (Yury Kudryashov). It has no definition of preperiodic points, and Tau Ceti has no name for the
preperiod and the eventual period. So {prf:ref}`thm-shape-of-a-finite-orbit`, {prf:ref}`prop-rules-for-preperiods`, and
{prf:ref}`prop-preperiods-of-power-maps` have no complete counterparts there. The formula with the Möbius function in
{prf:ref}`cor-number-of-periodic-orbits` is not stated in these files. It follows from the first formula by the Möbius inversion in
`Mathlib/NumberTheory/ArithmeticFunction/Moebius.lean` (Aaron Anderson). A product formula with signs, in more general rings of series, is
in the directory `TauCeti/RingTheory/NovikovSeries/OrbitZeta` (the Tau Ceti contributors); {prf:ref}`thm-product-formula-for-zeta-functions`
itself is not stated there. For the theorems on finite sets, the proofs on this page use {prf:ref}`thm-shape-of-a-finite-orbit` where Tau
Ceti argues directly.
