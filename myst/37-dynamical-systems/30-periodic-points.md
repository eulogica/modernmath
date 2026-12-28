(sec-periodic-points)=
# Fixed points and periodic points

A point is periodic under a map when some iterate of the map returns it to
itself, and fixed when the map itself does. This page collects the elementary
theory of fixed and periodic points of maps of sets: the
minimal period of a point and the periods it determines
({prf:ref}`thm-minimal-period`), the minimal periods of iterates, composites,
and products ({prf:ref}`prop-minimal-period-operations`), periodic points
of maps of finite sets ({prf:ref}`prop-periodic-finite`) and of the maps
$x\mapsto mx$ of a monoid action ({prf:ref}`prop-action-period`), the
fixed points of continuous maps, and the fixed support of a map of a topological
space ({prf:ref}`prop-fixed-points` and {prf:ref}`prop-fixed-support`).

On this page $\mathbb{N}=\{0,1,2,\dots\}$, $f^0$ is the identity, and
$f^{k+1}=f\circ f^k$; maps $f$ and $g$ of a set into itself *commute* if
$f\circ g=g\circ f$. A map $\varphi\colon X\to Y$ *semiconjugates*
$f\colon X\to X$ to $g\colon Y\to Y$ if $\varphi\circ f=g\circ\varphi$; then
$\varphi\circ f^k=g^k\circ\varphi$ for all $k$, by induction. Every natural
number divides $0$, and $0$ divides only $0$. A subset $K$ of a topological space
is *compact* if every cover of $K$ by open sets has a finite subcover: unlike
the other pages of this area ([](#sec-about-dynamical-systems)), this
page assumes no separation axiom for compact sets.

:::{prf:definition} Fixed points, periodic points, and minimal period
:label: def-periodic-point

Let $X$ be a set, $f\colon X\to X$ a map, $x\in X$, and $n\in\mathbb{N}$. The point
$x$ is a *fixed point* of $f$ if $f(x)=x$, and a *periodic point of
period $n$* of $f$ if $f^n(x)=x$; every point is a periodic point of period $0$, and
the fixed points are the periodic points of period $1$. We write
$\mathrm{Fix}(f)$ for the set of fixed points, $\mathrm{Per}_n(f)$ for the set of
periodic points of period $n$, and $\mathrm{Per}(f)$ for the set of
*periodic points*, the points that are periodic points of some period
$n\geq1$. The *minimal period* $p_f(x)$ of $x$ is the least $n\geq1$ with
$f^n(x)=x$ if $x\in\mathrm{Per}(f)$, and $0$ otherwise.
:::

For flows of the real line see {prf:ref}`def-periods-of-a-flow`; there the minimal period of a rest point is $0$.

:::{prf:proposition}
:label: prop-fixed-points

Let $X$ and $Y$ be sets and $f,g\colon X\to X$ maps.

1. $\mathrm{Fix}(f)\cap\mathrm{Fix}(g)\subseteq\mathrm{Fix}(f\circ g)$;
   $\mathrm{Fix}(f)\subseteq\mathrm{Fix}(f^n)$ for all $n$; and if
   $x\in\mathrm{Fix}(f\circ g)\cap\mathrm{Fix}(g)$, then $x\in\mathrm{Fix}(f)$.
2. $\mathrm{Fix}(f)\subseteq f(X)$, and if $f$ is a bijection,
   $\mathrm{Fix}(f^{-1})=\mathrm{Fix}(f)$.
3. If $\varphi\colon X\to Y$ semiconjugates $f$ to $h\colon Y\to Y$, then
   $\varphi(\mathrm{Fix}(f))\subseteq\mathrm{Fix}(h)$.
4. For maps $u\colon X\to Y$ and $v\colon Y\to X$, $v$ maps
   $\mathrm{Fix}(u\circ v)$ bijectively onto $\mathrm{Fix}(v\circ u)$, with inverse
   the restriction of $u$.
5. If $X$ is a Hausdorff topological space and $f$ is continuous, then
   $\mathrm{Fix}(f)$ is closed. If $X$ is Hausdorff, $x,y\in X$, the sequence
   $(f^n(x))_n$ converges to $y$, and $f$ is continuous at $y$, then $f(y)=y$.
:::

:::{prf:proof}
(1) If $f(x)=g(x)=x$, then $f(g(x))=x$, and $f^n(x)=x$ by induction on $n$. If
$f(g(x))=x$ and $g(x)=x$, then $f(x)=f(g(x))=x$.
(2) A fixed point $x$ is $f(x)$. If $f$ is a bijection, $f(x)=x$ if and only if
$x=f^{-1}(x)$.
(3) If $f(x)=x$, then $h(\varphi(x))=\varphi(f(x))=\varphi(x)$.
(4) If $u(v(y))=y$, then $v(u(v(y)))=v(y)$, so $v$ maps $\mathrm{Fix}(u\circ v)$
into $\mathrm{Fix}(v\circ u)$; in the same way $u$ maps $\mathrm{Fix}(v\circ u)$
into $\mathrm{Fix}(u\circ v)$; and $u(v(y))=y$ on $\mathrm{Fix}(u\circ v)$ and
$v(u(x))=x$ on $\mathrm{Fix}(v\circ u)$, so the two restrictions are inverse to
each other.
(5) $\mathrm{Fix}(f)$ is the inverse image of the diagonal of $X\times X$, which
is closed as $X$ is Hausdorff, under the continuous map $x\mapsto(f(x),x)$. For
the second statement, $f^{n+1}(x)=f(f^n(x))$ converges to $f(y)$, as $f$ is
continuous at $y$, and to $y$, as a tail of a sequence converging to $y$;
limits are unique in Hausdorff spaces, so $f(y)=y$.
:::

:::{prf:definition} Fixed support
:label: def-fixed-support

Let $X$ be a topological space and $f\colon X\to X$ a map. The *fixed
support* of $f$ is the closure of $X\setminus\mathrm{Fix}(f)$, the set of points
that $f$ moves, and $f$ has *compact fixed support* if its fixed support is
compact.
:::

:::{prf:proposition}
:label: prop-fixed-support

Let $X$ be a topological space and $f,g\colon X\to X$ maps.

1. $f$ has compact fixed support if and only if $X\setminus\mathrm{Fix}(f)$ is
   contained in a closed compact set.
2. The identity has compact fixed support; if $f$ and $g$ have compact fixed
   support, so does $f\circ g$; and if $f$ is a bijection with compact fixed
   support, then $f^{-1}$ has compact fixed support.
:::

:::{prf:proof}
(1) The fixed support is closed and contains $X\setminus\mathrm{Fix}(f)$.
Conversely, if $X\setminus\mathrm{Fix}(f)\subseteq K$ with $K$ closed and compact,
then the fixed support is a closed subset of $K$, hence compact.
(2) The identity moves no point, and the closure of $\emptyset$ is
$\emptyset$. If $X\setminus\mathrm{Fix}(f)\subseteq K$ and
$X\setminus\mathrm{Fix}(g)\subseteq L$ with $K$ and $L$ closed and compact, then
$X\setminus\mathrm{Fix}(f\circ g)\subseteq K\cup L$ by
{prf:ref}`prop-fixed-points` (1), and $K\cup L$ is closed and compact; apply
(1). If $f$ is a bijection, $\mathrm{Fix}(f^{-1})=\mathrm{Fix}(f)$ by
{prf:ref}`prop-fixed-points` (2), so $f$ and $f^{-1}$ have the same fixed
support.
:::

:::{prf:proposition}
:label: prop-periodic-points

Let $X$ and $Y$ be sets, $f,g\colon X\to X$ maps, $x\in X$, and $m,n\in\mathbb{N}$.

1. If $x\in\mathrm{Per}_m(f)\cap\mathrm{Per}_n(f)$, then $x$ lies in
   $\mathrm{Per}_{m+n}(f)$, in $\mathrm{Per}_{km}(f)$ for every $k\in\mathbb{N}$, in
   $\mathrm{Per}_{m-n}(f)$ if $n\leq m$, and in $\mathrm{Per}_{\gcd(m,n)}(f)$. If
   $x\in\mathrm{Per}_m(f)$, then $f^k(x)\in\mathrm{Per}_m(f)$ for every $k$.
2. If $x\in\mathrm{Per}_n(f)$ and $n\geq1$, then $f^k(x)=f^r(x)$ for every $k$,
   where $r$ is the remainder of $k$ modulo $n$.
3. If $\varphi\colon X\to Y$ semiconjugates $f$ to $h\colon Y\to Y$, then
   $\varphi(\mathrm{Per}_n(f))\subseteq\mathrm{Per}_n(h)$ and
   $\varphi(\mathrm{Per}(f))\subseteq\mathrm{Per}(h)$.
4. If $x\in\mathrm{Per}_m(f)$, $y\in\mathrm{Per}_n(f)$, $m,n\geq1$, and
   $f(x)=f(y)$, then $x=y$. For $n\geq1$, $f$ maps $\mathrm{Per}_n(f)$ bijectively
   onto itself, and it maps $\mathrm{Per}(f)$ bijectively onto itself.
5. If $f$ and $g$ commute, $x\in\mathrm{Per}_m(f)$, and $x\in\mathrm{Per}_n(g)$,
   then $x\in\mathrm{Per}_{\mathrm{lcm}(m,n)}(f\circ g)$.
:::

:::{prf:proof}
(1) $f^{m+n}(x)=f^m(f^n(x))=f^m(x)=x$, and $x\in\mathrm{Per}_{km}(f)$ follows by
induction on $k$. If $n\leq m$, then $f^{m-n}(x)=f^{m-n}(f^n(x))=f^m(x)=x$. So the
set of $k$ with $x\in\mathrm{Per}_k(f)$ contains $m$ and $n$ and is closed under
taking differences of a larger and a smaller element; as the Euclidean algorithm
reaches $\gcd(m,n)$ from $m$ and $n$ by such differences, it contains
$\gcd(m,n)$. Finally $f^m(f^k(x))=f^k(f^m(x))=f^k(x)$.
(2) Write $k=qn+r$. By (1), $x\in\mathrm{Per}_{qn}(f)$, so
$f^k(x)=f^r(f^{qn}(x))=f^r(x)$.
(3) $h^n(\varphi(x))=\varphi(f^n(x))=\varphi(x)$ if $f^n(x)=x$.
(4) By (1), $x$ and $y$ lie in $\mathrm{Per}_{mn}(f)$, and $mn\geq1$, so
$x=f^{mn-1}(f(x))=f^{mn-1}(f(y))=y$. By (1), $f$ maps $\mathrm{Per}_n(f)$ into
itself; it is injective there by the first statement, and every
$y\in\mathrm{Per}_n(f)$ is $f(f^{n-1}(y))$ with $f^{n-1}(y)\in\mathrm{Per}_n(f)$.
As $\mathrm{Per}(f)$ is the union of the sets $\mathrm{Per}_n(f)$ for $n\geq1$, the
same holds for it.
(5) Let $l=\mathrm{lcm}(m,n)$. By (1), $f^l(x)=x$ and $g^l(x)=x$. As $f$ and $g$
commute, $(f\circ g)^l=f^l\circ g^l$, so $(f\circ g)^l(x)=x$.
:::

:::{prf:theorem} Minimal period
:label: thm-minimal-period

Let $X$ be a set, $f\colon X\to X$ a map, and $x\in X$, and let $p=p_f(x)$.

1. For $n\in\mathbb{N}$, $x\in\mathrm{Per}_n(f)$ if and only if $p$ divides $n$.
2. $p\geq1$ if and only if $x\in\mathrm{Per}(f)$, and $p=1$ if and only if
   $f(x)=x$. If $q$ is a prime number, then $p=q$ if and only if $f^q(x)=x$ and
   $f(x)\neq x$.
3. If $x\in\mathrm{Per}(f)$, then the points $x,f(x),\dots,f^{p-1}(x)$ are
   distinct, $f^k(x)=f^r(x)$ for every $k$, where $r$ is the remainder of $k$
   modulo $p$, and $p_f(f^k(x))=p$ for every $k$.
:::

:::{prf:proof}
(1) If $x\notin\mathrm{Per}(f)$, then $p=0$, and $x\in\mathrm{Per}_n(f)$ exactly
when $n=0$, that is, when $0$ divides $n$. Suppose $x\in\mathrm{Per}(f)$, so that
$p\geq1$ and $x\in\mathrm{Per}_p(f)$. If $p$ divides $n$, then
$x\in\mathrm{Per}_n(f)$ by {prf:ref}`prop-periodic-points` (1). Conversely,
if $x\in\mathrm{Per}_n(f)$, then $x\in\mathrm{Per}_d(f)$ for $d=\gcd(n,p)$, by the
same proposition, and $1\leq d\leq p$; by the minimality of $p$, $d=p$, so $p$
divides $n$.
(2) The first statement holds by definition. If $f(x)=x$, then $x\in\mathrm{Per}_1(f)$
and $p=1$; conversely $p=1$ means that $f(x)=x$. By (1), $f^q(x)=x$ if and only if
$p$ divides $q$, that is, $p\in\{1,q\}$; so $p=q$ if and only if $f^q(x)=x$ and
$p\neq1$, that is, $f(x)\neq x$.
(3) Suppose $f^i(x)=f^j(x)$ with $0\leq i<j<p$. Then
$f^{p-j+i}(x)=f^{p-j}(f^j(x))=f^p(x)=x$ with $1\leq p-j+i<p$, against the minimality
of $p$. The second statement is {prf:ref}`prop-periodic-points` (2) with
$n=p$. For the third, let $y=f^k(x)$. By {prf:ref}`prop-periodic-points` (1),
$y\in\mathrm{Per}_p(f)$, so $y\in\mathrm{Per}(f)$ and $p_f(y)$ divides $p$ by (1).
Conversely, $x=f^{pk}(x)=f^{pk-k}(y)$ (if $k=0$ then $y=x$), and $y\in\mathrm{Per}_{p_f(y)}(f)$,
so $x\in\mathrm{Per}_{p_f(y)}(f)$ by {prf:ref}`prop-periodic-points` (1), and $p$
divides $p_f(y)$ by (1). Hence $p_f(y)=p$.
:::

:::{prf:proposition}
:label: prop-minimal-period-operations

Let $X$ and $Y$ be sets, $f,g\colon X\to X$ and $h\colon Y\to Y$ maps, $x\in X$, and
$y\in Y$.

1. If $n\geq1$, then $p_{f^n}(x)=p_f(x)/\gcd(p_f(x),n)$.
2. If $f$ and $g$ commute, then $p_{f\circ g}(x)$ divides
   $\mathrm{lcm}(p_f(x),p_g(x))$, and $p_{f\circ g}(x)=p_f(x)\,p_g(x)$ if
   $p_f(x)$ and $p_g(x)$ are coprime.
3. $p_{f\times h}(x,y)=\mathrm{lcm}(p_f(x),p_h(y))$, where
   $(f\times h)(x',y')=(f(x'),h(y'))$. More generally, for maps $f_i\colon X_i\to X_i$
   indexed by a finite set $I$ and a point $z=(z_i)_i$ of $\prod_iX_i$, the
   minimal period of $z$ for the map $(z_i)_i\mapsto(f_i(z_i))_i$ is the least common
   multiple of the numbers $p_{f_i}(z_i)$.
:::

:::{prf:proof}
If natural numbers $a$ and $b$ divide the same natural numbers, then $a=b$, as each
divides the other. By {prf:ref}`thm-minimal-period` (1), it is therefore enough
to show in each case that $x$ (or $(x,y)$, or $z$) is a periodic point of period $k$
exactly when the claimed number divides $k$, except in the first half of (2).

(1) Let $p=p_f(x)$ and $d=\gcd(p,n)$, so that $d\geq1$ and $p/d$ and $n/d$ are
coprime. For $k\in\mathbb{N}$, $(f^n)^k(x)=f^{nk}(x)$, so $x\in\mathrm{Per}_k(f^n)$ if
and only if $p$ divides $nk$, that is, $p/d$ divides $(n/d)k$, that is, $p/d$
divides $k$.
(2) Let $a=p_f(x)$, $b=p_g(x)$, and $c=p_{f\circ g}(x)$. By
{prf:ref}`thm-minimal-period` (1), $x\in\mathrm{Per}_a(f)\cap\mathrm{Per}_b(g)$, so
$x\in\mathrm{Per}_{\mathrm{lcm}(a,b)}(f\circ g)$ by
{prf:ref}`prop-periodic-points` (5), and $c$ divides $\mathrm{lcm}(a,b)$.
Suppose $a$ and $b$ coprime, so that $\mathrm{lcm}(a,b)=ab$. As $f$ and $g$ commute,
$x=(f\circ g)^{cb}(x)=f^{cb}(g^{cb}(x))=f^{cb}(x)$, since $b$ divides $cb$; so $a$
divides $cb$, hence $c$, as $a$ and $b$ are coprime. In the same way $b$ divides
$c$, so $ab$ divides $c$, and $c=ab$.
(3) $(f\times h)^k(x,y)=(f^k(x),h^k(y))$, so $(x,y)\in\mathrm{Per}_k(f\times h)$ if and
only if $p_f(x)$ and $p_h(y)$ both divide $k$, that is, if and only if
$\mathrm{lcm}(p_f(x),p_h(y))$ divides $k$. The same argument applies to a finite
product.
:::

:::{prf:proposition}
:label: prop-periodic-finite

Let $X$ be a finite set with $N$ elements and $f\colon X\to X$ a map.

1. $p_f(x)\leq N$ for every $x\in X$.
2. $x\in\mathrm{Per}(f)$ if and only if $f^{N!}(x)=x$.
3. The following are equivalent: $f$ is injective; $\mathrm{Per}(f)=X$;
   $f^{N!}$ is the identity.
:::

:::{prf:proof}
(1) If $x\in\mathrm{Per}(f)$, the $p_f(x)$ points $f^k(x)$, $k<p_f(x)$, are distinct
by {prf:ref}`thm-minimal-period` (3); otherwise $p_f(x)=0$.
(2) If $x\in\mathrm{Per}(f)$, then $1\leq p_f(x)\leq N$ by (1), so $p_f(x)$ divides
$N!$ and $f^{N!}(x)=x$ by {prf:ref}`thm-minimal-period` (1). Conversely $N!\geq1$.
(3) If $f$ is injective and $x\in X$, the $N+1$ points $f^k(x)$, $k\leq N$, are not
distinct, so $f^i(x)=f^j(x)$ for some $i<j\leq N$; as $f^i$ is injective,
$x=f^{j-i}(x)$ with $j-i\geq1$, and $x\in\mathrm{Per}(f)$. If $\mathrm{Per}(f)=X$, then
$f^{N!}$ is the identity by (2). If $f^{N!}=f^{N!-1}\circ f$ is the identity, then $f$
is injective.
:::

For the question which periodic points of a differentiable map persist if the map is changed slightly, see
{prf:ref}`thm-persistence-of-periodic-points`.

For the points that are not periodic, and for the images of the iterates of $f$, see {prf:ref}`thm-images-of-iterates-on-finite-sets` and
{prf:ref}`thm-factorial-iterates-on-finite-sets`.

:::{prf:proposition}
:label: prop-action-period

Let a monoid $M$ act on a set $X$, let $m\in M$ and $x\in X$, and let $p$ be the
minimal period of $x$ for the map $y\mapsto my$, the *period* of $m$ at $x$.
Then $p$ divides $n\in\mathbb{N}$ if and only if $m^nx=x$. If $M$ is a group, then
$p$ divides $j\in\mathbb{Z}$ if and only if $m^jx=x$.
:::

:::{prf:proof}
By the axioms of an action, $m^nx$ is the image of $x$ under the $n$-th iterate of
$y\mapsto my$, so the first statement is {prf:ref}`thm-minimal-period` (1). If
$M$ is a group and $j<0$, then $m^jx=x$ if and only if $x=m^{-j}x$, and $p$ divides
$j$ if and only if it divides $-j$.
:::

:::{prf:proposition}
:label: prop-invariant-under-power-preimage

Let $G$ be a commutative group, $n\in\mathbb{Z}$, and $S\subseteq G$ a set such that
$\{x\in G:x^n\in S\}=S$. If $g\in G$ and $g^{n^j}=1$ for some $j\in\mathbb{N}$, then
$gS=S$.
:::

:::{prf:proof}
Let $\psi(x)=x^n$. Then $\psi^j(x)=x^{n^j}$, by induction on $j$, and $S$ is a fixed
point of the map $T\mapsto\psi^{-1}(T)$ of subsets of $G$, hence of its $j$-th iterate
$T\mapsto(\psi^j)^{-1}(T)$ ({prf:ref}`prop-fixed-points` (1)): $x\in S$ if and
only if $x^{n^j}\in S$. Let
$h\in G$ with $h^{n^j}=1$ and $y\in S$. As $G$ is commutative,
$(hy)^{n^j}=h^{n^j}y^{n^j}=y^{n^j}\in S$, so $hy\in S$; thus $hS\subseteq S$. This
applies to $h=g$ and to $h=g^{-1}$, as $(g^{-1})^{n^j}=1$; from $g^{-1}S\subseteq S$
we get $S\subseteq gS$, so $gS=S$.
:::

% history

Periodic motions were studied in celestial mechanics before periodic points of maps. The first
volume of Poincaré's treatise on the three-body problem, of 1892, treats periodic solutions
{cite:p}`Poincare1892`. In 1912 Poincaré published, without a general proof, the statement that
a map of an annulus onto itself which preserves area and moves the two boundary circles in
opposite directions has fixed points {cite:p}`Poincare1912`. Birkhoff proved it in the following
year {cite:p}`Birkhoff1913`, and derived from it in 1927 that a ball on a convex billiard table
has infinitely many periodic paths {cite:p}`Birkhoff1927Periodic`. Twist maps of an annulus are the subject of [](#sec-twist-maps).

The periods that occur together were studied by Sharkovskii for continuous maps of the line. A
paper of 1964 determines for which numbers $m$ and $n$ the existence of an orbit with $m$ points
implies the existence of one with $n$ points; the answer is a total order on the positive
integers {cite:p}`Sharkovskii1964`.

The statements on this page hold for arbitrary maps of sets and are elementary. The
definitions, among them the convention that the minimal period of a point that is not periodic
is $0$, and the choice of the results follow Mathlib, the library of the proof assistant Lean.
