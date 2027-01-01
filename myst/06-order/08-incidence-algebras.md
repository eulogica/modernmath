---
description: "The incidence algebra and the Möbius function of a partially ordered set, with Möbius inversion, inclusion and exclusion, and the case of divisibility."
---

(sec-incidence-algebras)=
# Incidence algebras and Möbius inversion

The Möbius function of a partially ordered set makes it possible to recover a function $f$ from its sums $g(a)=\sum_{b\leq a}f(b)$. The
function is an element of an algebra of functions of two variables, the incidence algebra. For the subsets of a finite set the inversion
is the principle of inclusion and exclusion, and for the positive integers with divisibility it is the Möbius inversion of number theory.

This page contains the following statements.

* {prf:ref}`def-locally-finite-order`: locally finite partially ordered sets.
* {prf:ref}`def-incidence-algebra`: the incidence algebra.
* {prf:ref}`prop-incidence-algebra`: it is an associative algebra.
* {prf:ref}`prop-incidence-algebra-units`: its invertible elements.
* {prf:ref}`def-order-zeta-function`: the zeta function.
* {prf:ref}`prop-zeta-function-counting`: elements of intervals and chains.
* {prf:ref}`def-order-moebius-function`: the Möbius function.
* {prf:ref}`thm-order-moebius-function`: the Möbius function is the inverse of the zeta function.
* {prf:ref}`prop-moebius-function-dual`: the opposite order.
* {prf:ref}`thm-order-moebius-inversion`: the Möbius inversion formula.
* {prf:ref}`thm-moebius-function-product`: products of ordered sets.
* {prf:ref}`thm-hall-moebius-chains`: Hall's formula with numbers of chains.
* {prf:ref}`prop-moebius-function-examples`: the Möbius functions of three ordered sets.
* {prf:ref}`ex-moebius-inversion`: the inversion formulas for these sets.

Partial orders are defined in {prf:ref}`def-chain-partial-order`. On this page $R$ is a commutative ring with $1$. An integer $m$ is
also regarded as the element $m\cdot1$ of $R$.

:::{prf:definition} Locally finite partially ordered set
:label: def-locally-finite-order

Let $P$ be a partially ordered set, and let $a,b\in P$. The set $[a,b]=\{c\in P:a\leq c\leq b\}$ is called the *interval* from $a$ to
$b$. It is empty if $a\not\leq b$. The partially ordered set $P$ is *locally finite* if all its intervals are finite.
:::

For example, every finite partially ordered set is locally finite, and so are the integers with the usual order, the finite subsets of a
set with inclusion, and the positive integers with divisibility.

:::{prf:definition} Incidence algebra
:label: def-incidence-algebra

Let $P$ be a locally finite partially ordered set. The *incidence algebra* $I(P,R)$ is the set of all functions
$f\colon P\times P\to R$ with $f(a,b)=0$ for all $a,b\in P$ with $a\not\leq b$. Sums and multiples by elements of $R$ are defined
pointwise, and the product of $f$ and $g$ is defined by

$$
(fg)(a,b)=\sum_{c\in[a,b]}f(a,c)\,g(c,b).
$$

Let $\delta\in I(P,R)$ be the function with $\delta(a,a)=1$ and $\delta(a,b)=0$ for $a\neq b$.
:::

If $P$ is finite, then the elements of $I(P,R)$ can be regarded as matrices with rows and columns indexed by $P$, and the product is the
product of matrices.

:::{prf:proposition} The algebra $I(P,R)$
:label: prop-incidence-algebra

Let $P$ be a locally finite partially ordered set. With the operations of {prf:ref}`def-incidence-algebra` the set $I(P,R)$ is an
associative algebra over $R$ with the identity $\delta$.
:::

:::{prf:proof}
If $a\not\leq b$, then $[a,b]$ is empty and $(fg)(a,b)=0$. So $fg\in I(P,R)$. It is clear that the product is linear in $f$ and in $g$ and
that $\delta f=f=f\delta$. For $a\leq b$ the values $((fg)h)(a,b)$ and $(f(gh))(a,b)$ are both equal to the sum of
$f(a,c)\,g(c,d)\,h(d,b)$ over all pairs $(c,d)$ with $a\leq c\leq d\leq b$. This sum is finite, because $[a,b]$ is finite.
:::

:::{prf:proposition} Invertible elements
:label: prop-incidence-algebra-units

Let $P$ be a locally finite partially ordered set. An element $f$ of $I(P,R)$ is invertible if and only if $f(a,a)$ is invertible in $R$
for every $a\in P$.
:::

:::{prf:proof}
If $fg=\delta$, then $f(a,a)\,g(a,a)=1$ for all $a\in P$. Conversely, let all elements $f(a,a)$ be invertible. We define a function
$g\in I(P,R)$ by $g(a,a)=f(a,a)^{-1}$ and

$$
g(a,b)=-f(a,a)^{-1}\sum_{a<c\leq b}f(a,c)\,g(c,b)
$$

for $a<b$. This is a recursion over the number of elements of $[a,b]$, because $[c,b]$ is a proper subset of $[a,b]$ if $a<c\leq b$. Then
$fg=\delta$. The elements $g(a,a)$ are invertible too, so in the same way there is an $h\in I(P,R)$ with $gh=\delta$. Then
$h=(fg)h=f(gh)=f$ by {prf:ref}`prop-incidence-algebra`. So $gf=\delta$, and $g$ is the inverse of $f$.
:::

:::{prf:definition} Zeta function
:label: def-order-zeta-function

Let $P$ be a locally finite partially ordered set. The *zeta function* of $P$ is the element $\zeta$ of $I(P,R)$ with $\zeta(a,b)=1$
for all $a\leq b$.
:::

:::{prf:proposition} Counting with the zeta function
:label: prop-zeta-function-counting

Let $P$ be a locally finite partially ordered set, and let $a,b\in P$ with $a\leq b$.

1. We have $\zeta^2(a,b)=|[a,b]|$.
1. For every integer $k\geq0$ the value $(\zeta-\delta)^k(a,b)$ is the number of sequences $(c_0,\dots,c_k)$ in $P$ with
   $a=c_0<c_1<\dots<c_k=b$.
:::

:::{prf:proof}
(1) By definition $\zeta^2(a,b)$ is a sum of $|[a,b]|$ summands that are all equal to $1$.

(2) The value $(\zeta-\delta)(c,d)$ is $1$ if $c<d$, and otherwise it is $0$. For $k\geq1$ the value $(\zeta-\delta)^k(a,b)$ is the sum of
the products $\prod_{i=1}^k(\zeta-\delta)(c_{i-1},c_i)$ over all sequences $a=c_0\leq c_1\leq\dots\leq c_k=b$. The product is $1$ if
$c_0<c_1<\dots<c_k$, and otherwise it is $0$. For $k=0$ we have $(\zeta-\delta)^0=\delta$, and there is a sequence $(c_0)$ with $a=c_0=b$
if and only if $a=b$.
:::

:::{prf:definition} Möbius function of an ordered set
:label: def-order-moebius-function

Let $P$ be a locally finite partially ordered set. The *Möbius function* of $P$ is the function $\mu\colon P\times P\to\mathbb Z$
that is defined recursively by

$$
\mu(a,a)=1,\qquad\mu(a,b)=-\sum_{a\leq c<b}\mu(a,c)\quad\text{for }a<b,
$$

and by $\mu(a,b)=0$ for $a\not\leq b$. We write $\mu_P$ if the set $P$ is not clear.
:::

The recursion is over the number of elements of $[a,b]$. So $\mu(a,b)$ depends only on the partially ordered set $[a,b]$. We also regard
$\mu$ as an element of $I(P,R)$.

:::{prf:theorem} The Möbius function as an inverse
:label: thm-order-moebius-function

Let $P$ be a locally finite partially ordered set. Then $\mu\zeta=\zeta\mu=\delta$ in $I(P,R)$. In other words,

$$
\sum_{a\leq c\leq b}\mu(a,c)=\sum_{a\leq c\leq b}\mu(c,b)=\delta(a,b)
$$

for all $a,b\in P$ with $a\leq b$. In particular, $\mu(a,b)=-\sum_{a<c\leq b}\mu(c,b)$ for $a<b$.
:::

:::{prf:proof}
We have $(\mu\zeta)(a,b)=\sum_{a\leq c\leq b}\mu(a,c)$. By the definition of $\mu$ this sum is $1$ for $a=b$ and $0$ for $a<b$. So
$\mu\zeta=\delta$. Since $\zeta(a,a)=1$ for all $a\in P$, the element $\zeta$ is invertible by
{prf:ref}`prop-incidence-algebra-units`. Hence $\mu=\mu\zeta\zeta^{-1}=\zeta^{-1}$, and therefore $\zeta\mu=\delta$. The last
equation follows from $\sum_{a\leq c\leq b}\mu(c,b)=0$ for $a<b$.
:::

:::{prf:proposition} The opposite order
:label: prop-moebius-function-dual

Let $P$ be a locally finite partially ordered set, and let $P^*$ be the same set with the opposite order. Then $\mu_{P^*}(a,b)=\mu_P(b,a)$
for all $a,b\in P$.
:::

:::{prf:proof}
Let $\mu'(a,b)=\mu_P(b,a)$. Then $\mu'(a,a)=1$, and $\mu'(a,b)=0$ if $b\not\leq a$ in $P$. Let $a$ be smaller than $b$ in $P^*$, that is,
let $b<a$ in $P$. By {prf:ref}`thm-order-moebius-function` we have

$$
\mu'(a,b)=\mu_P(b,a)=-\sum_{b<c\leq a}\mu_P(c,a)=-\sum_{b<c\leq a}\mu'(a,c),
$$

where the order is that of $P$. This is the recursion that defines the Möbius function of $P^*$. So $\mu'=\mu_{P^*}$.
:::

:::{prf:theorem} Möbius inversion formula
:label: thm-order-moebius-inversion

Let $P$ be a partially ordered set, and let $f$ and $g$ be functions from $P$ to $R$.

1. Let the set $\{b\in P:b\leq a\}$ be finite for every $a\in P$. Then $g(a)=\sum_{b\leq a}f(b)$ for all $a\in P$ if and only if
   $f(a)=\sum_{b\leq a}\mu(b,a)\,g(b)$ for all $a\in P$.
1. Let the set $\{b\in P:b\geq a\}$ be finite for every $a\in P$. Then $g(a)=\sum_{b\geq a}f(b)$ for all $a\in P$ if and only if
   $f(a)=\sum_{b\geq a}\mu(a,b)\,g(b)$ for all $a\in P$.
:::

:::{prf:proof}
In both cases $P$ is locally finite.

(1) Let $g(a)=\sum_{b\leq a}f(b)$ for all $a\in P$. Then

$$
\sum_{b\leq a}\mu(b,a)\,g(b)=\sum_{b\leq a}\mu(b,a)\sum_{c\leq b}f(c)=\sum_{c\leq a}f(c)\sum_{c\leq b\leq a}\mu(b,a)=f(a),
$$

because the inner sum is $\delta(c,a)$ by {prf:ref}`thm-order-moebius-function`. Conversely, let $f(a)=\sum_{b\leq a}\mu(b,a)\,g(b)$
for all $a\in P$. Then

$$
\sum_{b\leq a}f(b)=\sum_{b\leq a}\sum_{c\leq b}\mu(c,b)\,g(c)=\sum_{c\leq a}g(c)\sum_{c\leq b\leq a}\mu(c,b)=g(a)
$$

by the same theorem.

(2) This is (1) for the opposite order, by {prf:ref}`prop-moebius-function-dual`.
:::

:::{prf:theorem} Möbius function of a product
:label: thm-moebius-function-product

Let $P$ and $Q$ be locally finite partially ordered sets. Let $P\times Q$ have the order with $(a,a')\leq(b,b')$ if and only if $a\leq b$
and $a'\leq b'$. Then $P\times Q$ is locally finite, and

$$
\mu_{P\times Q}\bigl((a,a'),(b,b')\bigr)=\mu_P(a,b)\,\mu_Q(a',b')
$$

for all $a,b\in P$ and $a',b'\in Q$.
:::

:::{prf:proof}
The interval from $(a,a')$ to $(b,b')$ is $[a,b]\times[a',b']$. So $P\times Q$ is locally finite. Let $\nu$ be the function on the
right-hand side of the equation. If $(a,a')\not\leq(b,b')$, then its value is $0$. If $(a,a')\leq(b,b')$, then by
{prf:ref}`thm-order-moebius-function`

$$
\sum_{(c,c')\in[a,b]\times[a',b']}\mu_P(a,c)\,\mu_Q(a',c')=\Bigl(\sum_{a\leq c\leq b}\mu_P(a,c)\Bigr)\Bigl(\sum_{a'\leq c'\leq b'}\mu_Q(a',c')\Bigr)
$$

is $1$ for $(a,a')=(b,b')$, and otherwise it is $0$. So $\nu$ satisfies the recursion that defines $\mu_{P\times Q}$.
:::

:::{prf:theorem} Hall's formula
:label: thm-hall-moebius-chains

Let $P$ be a locally finite partially ordered set, and let $a,b\in P$ with $a\leq b$. For every $k\geq0$ let $n_k$ be the number of
sequences $(c_0,\dots,c_k)$ in $P$ with $a=c_0<c_1<\dots<c_k=b$. Then

$$
\mu(a,b)=n_0-n_1+n_2-n_3+\cdots.
$$
:::

:::{prf:proof}
Let $m$ be the number of elements of $[a,b]$. A sequence $c_0<\dots<c_k$ in $[a,b]$ has $k+1\leq m$ elements, so $n_k=0$ for $k\geq m$. We
may replace $P$ by the finite set $[a,b]$, because this changes neither side of the equation. Let $\eta=\zeta-\delta$ in
$I([a,b],\mathbb Z)$. By {prf:ref}`prop-zeta-function-counting` (2) we have $\eta^m=0$ and $\eta^k(a,b)=n_k$. Hence

$$
\zeta\sum_{k=0}^{m-1}(-1)^k\eta^k=(\delta+\eta)\sum_{k=0}^{m-1}(-1)^k\eta^k=\delta-(-1)^m\eta^m=\delta.
$$

If we multiply by $\mu$ from the left, we get $\mu=\sum_{k=0}^{m-1}(-1)^k\eta^k$ from {prf:ref}`thm-order-moebius-function`. The value
of the right-hand side at $(a,b)$ is $n_0-n_1+n_2-\cdots$.
:::

So $\mu(a,b)$ is an alternating sum like the Euler characteristic of a simplicial complex. If $P$ is finite with a least element $0$ and a
greatest element $1$, then the number $\mu(0,1)$ is sometimes called the Euler characteristic of $P$.

:::{prf:proposition} Möbius functions of three ordered sets
:label: prop-moebius-function-examples

1. For the nonnegative integers with the usual order, $\mu(i,i)=1$, $\mu(i,i+1)=-1$, and $\mu(i,j)=0$ for $j\geq i+2$.
1. For the finite subsets of a set $X$ with inclusion, $\mu(S,T)=(-1)^{|T\setminus S|}$ for $S\subseteq T$.
1. For the positive integers with divisibility, let $d$ be a divisor of $n$. Then $\mu(d,n)=(-1)^r$ if $\frac nd$ is a product of $r$
   different primes, and $\mu(d,n)=0$ if $\frac nd$ is divisible by the square of a prime.
:::

:::{prf:proof}
(1) We have $\mu(i,i+1)=-\mu(i,i)=-1$. For $j\geq i+2$ we get $\mu(i,j)=-(\mu(i,i)+\mu(i,i+1)+0+\dots+0)=0$ by induction on $j$.

For (2) and (3) we use that the value of the Möbius function depends only on the interval, up to isomorphism, and that
{prf:ref}`thm-moebius-function-product` holds for products of finitely many sets, by induction.

(2) The interval from $S$ to $T$ is isomorphic to the product of $|T\setminus S|$ copies of $\{0,1\}$, because a set $Y$ with
$S\subseteq Y\subseteq T$ is determined by the elements of $T\setminus S$ that it contains. By (1) the value for the interval from $0$ to
$1$ is $-1$.

(3) Let $\frac nd=p_1^{e_1}\cdots p_s^{e_s}$ with different primes $p_i$ and $e_i\geq1$. The elements of the interval from $d$ to $n$ are
the integers $d\,p_1^{f_1}\cdots p_s^{f_s}$ with $0\leq f_i\leq e_i$. So this interval is isomorphic to the product of the intervals
$\{0,1,\dots,e_i\}$ of the nonnegative integers. By (1) the value is $(-1)^s$ if all $e_i$ are $1$, and otherwise it is $0$.
:::

:::{prf:example} Three inversion formulas
:label: ex-moebius-inversion

We apply {prf:ref}`thm-order-moebius-inversion` (1) to the sets of {prf:ref}`prop-moebius-function-examples`.

* For the nonnegative integers, $g(n)=f(0)+f(1)+\dots+f(n)$ for all $n\geq0$ if and only if $f(0)=g(0)$ and $f(n)=g(n)-g(n-1)$ for all
  $n\geq1$.
* For the subsets of a finite set the formula is {prf:ref}`thm-inclusion-exclusion-inversion` (2), which belongs to the principle
  of inclusion and exclusion.
* For the positive integers with divisibility let $\mu(m)=\mu(1,m)$. Then $\mu(d,n)=\mu\bigl(\frac nd\bigr)$ for every divisor $d$ of
  $n$. So $g(n)=\sum_{d\mid n}f(d)$ for all $n\geq1$ if and only if $f(n)=\sum_{d\mid n}\mu\bigl(\frac nd\bigr)g(d)$ for all $n\geq1$. The
  function $\mu(m)$ is the Möbius function of number theory.
:::

% history

The inversion formula for the positive integers with divisibility goes back to a paper of Möbius of 1832 (Section 3, Example 1 of {cite}`Rota1964`). The paper is about
series: if $f(x)=a_1F(x)+a_2F(x^2)+a_3F(x^3)+\cdots$, then $F(x)=b_1f(x)+b_2f(x^2)+b_3f(x^3)+\cdots$, where $a_1b_1=1$ and, for every
$m>1$, the sum of the products $a_db_{m/d}$ over the divisors $d$ of $m$ is zero. If all $a_m$ are equal to $1$, then $b_m$ is the value
$\mu(m)$ of the Möbius function (pp. 105–111 of {cite}`Moebius1832`). The idea of
the incidence algebra can be traced back to Dedekind and E. T. Bell (Notes to Chapter 3 of {cite}`Stanley2012`).

The inversion formula for partially ordered sets is essentially due to Weisner (Notes to Chapter 3 of {cite}`Stanley2012`). A paper of 1935
defines the Möbius function by an alternating sum, for lattices in which all intervals are finite, proves
{prf:ref}`thm-order-moebius-function` for them, and derives one direction of the inversion formula from it, for functions on an
interval. It remarks that this formula holds in every locally finite partially ordered set, where the values of the Möbius function can be
calculated by induction (pp. 480–482 of {cite}`Weisner1935`). Philip Hall found the function and the formula again, for finite families of subsets of a set, and
applied them to the subgroups of a finite group. This paper contains {prf:ref}`thm-hall-moebius-chains`, and a note that was added in
January 1936 acknowledges Weisner's priority (Section 2, pp. 137–139 of {cite}`HallP1936`).

Ward introduced the product of {prf:ref}`def-incidence-algebra` in 1939, for functions on the intervals of a locally finite
partially ordered set with values in a division algebra of characteristic zero. The paper shows that these functions form a ring,
determines its invertible elements as in {prf:ref}`prop-incidence-algebra-units`, and defines the function $\zeta$, with this
notation, and the Möbius function as its inverse (Sections 5 to 7, pp. 359–361 of {cite}`WardM1939`).

The systematic use of partially ordered sets in combinatorics began with a paper of Rota in 1964 (Notes to Chapter 3 of {cite}`Stanley2012`).
Most statements of this page are in its third section, for real functions. Rota called the number $1+\mu(0,1)$ the Euler characteristic of
a finite partially ordered set with a least element $0$ and a greatest element $1$ (Section 3 of {cite}`Rota1964`). In Mathlib the number
$\mu(0,1)$ has this name. Stanley relates it to the reduced Euler characteristic of a simplicial complex (Section 3.8 of {cite}`Stanley2012`).

The connection of the Möbius function with homology is on [](#sec-homology-of-order-complexes), and the global
dimension of incidence algebras is on [](#sec-global-dimension-of-incidence-algebras).

% formalisation-note

Incidence algebras are formalised in Mathlib by Alex J. Best and Yaël Dillies in the file `IncidenceAlgebra.lean` of the folder
`Mathlib/Combinatorics/Enumerative`. The coefficients there are in a ring that need not be commutative. Mathlib has one direction
of the inversion formula, for sets with a least or a greatest element, and it does not contain
{prf:ref}`prop-incidence-algebra-units` and {prf:ref}`thm-hall-moebius-chains`.
