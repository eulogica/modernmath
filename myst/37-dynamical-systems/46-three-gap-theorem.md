(sec-three-gap-theorem)=
# The three gap theorem

The three gap theorem says that the first points of an orbit of a rotation of the circle, however many are taken, cut the circle into arcs
of at most three different lengths, and that the greatest length is the sum of the other two if there are three. For example, the first five
points of the orbit of $0$ under the rotation by three tenths of the full turn are $0,\frac3{10},\frac6{10},\frac9{10},\frac2{10}$. In their
order on the circle they are $0,\frac2{10},\frac3{10},\frac6{10},\frac9{10}$, and the gaps after them are
$\frac2{10},\frac1{10},\frac3{10},\frac3{10},\frac1{10}$. The three lengths are $\frac1{10}$, $\frac2{10}$, and their sum $\frac3{10}$.

The lengths come from the two gaps at the first point of the orbit. Let $0,u,2u,\dots,(N-1)u$ be the first $N\geq2$ points of the orbit of
$0$ under the rotation by $u$, and let them be different. Let $\eta^+$ be the length of the gap after $0$, and $\eta^-$ the length of the
gap before $0$. If a gap is moved by the rotation, step by step, it remains a gap of the same length until one of two things happens. Either
one of its ends is the last point $(N-1)u$; the two gaps at this point have the lengths $\eta^+$ and $\eta^-$ as well. Or the next image
contains the point $0$ in its interior; then it is composed of the two gaps at $0$. So every gap is equal to $\eta^+$, to $\eta^-$, or to
$\eta^++\eta^-$. When points are added, the smaller of the two numbers $\eta^+$ and $\eta^-$ is subtracted from the greater, again and
again. This is the Euclidean algorithm in its form with subtractions, and therefore the lengths can be read off from the continued fraction
of the angle.

This page contains, as its main results, the three gap theorem ({prf:ref}`thm-three-gap`); the rule that tells which point follows a given
one on the circle, and with which gap ({prf:ref}`thm-neighbours-in-the-orbit`); the lengths of the gaps and their numbers in terms of the
continued fraction of the angle ({prf:ref}`thm-gaps-and-continued-fractions`); the numbers of points for which an irrational rotation gives
only two lengths ({prf:ref}`thm-two-gap-lengths`); and the gaps of the rotation by the golden ratio
({prf:ref}`thm-gaps-of-the-golden-rotation`).

It also contains the definitions of the gaps of a finite set ({prf:ref}`def-gaps-on-the-circle`), of the first $N$ points of an orbit
({prf:ref}`def-orbit-segment`), and of the neighbours of $0$ ({prf:ref}`def-return-indices`), with their properties
({prf:ref}`prop-gaps-on-the-circle` and {prf:ref}`prop-orbit-segment`); the gaps of a finite orbit ({prf:ref}`prop-gaps-of-finite-orbits`);
the lemma on the shift of a gap by the rotation ({prf:ref}`lem-shifting-gaps`); the number of the gaps of each length
({prf:ref}`prop-number-of-gaps-of-each-length`) and the number of different lengths ({prf:ref}`prop-number-of-gap-lengths`); the gap that a
new point divides ({prf:ref}`prop-adding-a-point`); the continued fraction expansion of a real number
({prf:ref}`def-continued-fraction-expansion`), the properties of its convergents ({prf:ref}`prop-convergents-of-continued-fractions`), and
the statement that it ends if and only if the number is rational ({prf:ref}`prop-finite-continued-fractions`); the gaps during the first
turn around the circle ({prf:ref}`prop-gaps-before-the-first-denominator`); a lemma on the position of the number of points between two
denominators ({prf:ref}`lem-position-between-denominators`); the gaps for a number of points that is the denominator of a convergent
({prf:ref}`cor-gaps-at-denominators`); bounds for the quotient of the longest and the shortest gap of an irrational rotation
({prf:ref}`cor-longest-and-shortest-gaps`); the convergents of the golden ratio ({prf:ref}`prop-golden-ratio-convergents`) and two
consequences for its rotation (Corollaries {prf:ref}`cor-golden-rotation-two-lengths` and {prf:ref}`cor-golden-rotation-ratios`); and
examples, among them musical scales ({prf:ref}`ex-three-gap-theorem`).

The theorem is also called the three distance theorem, the three step theorem, and the Steinhaus theorem. The name three gap theorem is used
as well for a statement on the times at which an orbit visits an arc, which is not treated here.

**Conventions.** The circle is the group $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ with the projection $\pi\colon\mathbb{R}\to\mathbb{T}$ (see
[](#sec-circle-group)), $\mathbb{N}=\{0,1,2,\dots\}$, and $\{x\}=x-\lfloor x\rfloor$ is the fractional part of a real number $x$. The
theorems are stated for the forward orbit of $0$ under the rotation of $\mathbb{T}$ by $u=\pi(\alpha)$, that is, for the points $ku$ with
$k\in\mathbb{N}$. The forward orbit of another point is a translate of it, and the isomorphism $\pi(x)\mapsto\pi_p(px)$ of $\mathbb{T}$ onto
the circle $\mathbb{T}_p$ of length $p$ multiplies the lengths of arcs by $p$. So the theorems hold for all orbits of all rotations on
[](#sec-circle-rotations), with all lengths multiplied by $p$.

The following symbols have the same meaning on the whole page.

- $S_N(\alpha)=\{ku:0\leq k<N\}$ is the set of the first $N$ points of the orbit of $0$, and $k$ is an index of the point $ku$
  ({prf:ref}`def-orbit-segment`).
- $\eta^+$ is the gap after $0$ in $S_N(\alpha)$, and $r$ is the index of the point that follows $0$; $\eta^-$ is the gap before $0$, and
  $s$ is the index of the point that $0$ follows ({prf:ref}`def-return-indices`).
- $a_k$ is the $k$th partial quotient of $\alpha$, the fraction $\frac{p_k}{q_k}$ is the $k$th convergent, and $\delta_k=|q_k\alpha-p_k|$ is
  the distance of $q_k\alpha$ from the integer $p_k$ ({prf:ref}`def-continued-fraction-expansion`).
- $\varphi=\frac{1+\sqrt5}2$ is the golden ratio, and $F_0,F_1,F_2,\dots$ are the Fibonacci numbers $0,1,1,2,3,5,\dots$.

(sec-tg-gaps)=
## Gaps

:::{prf:definition} Gaps of a finite set
:label: def-gaps-on-the-circle

Let $S\subseteq\mathbb{T}$ be a finite nonempty set, and let $x\in S$. The *gap after* $x$ in $S$ is the least real number $t$ with
$0<t\leq1$ and $x+\pi(t)\in S$. The point $x+\pi(t)$ with this $t$ *follows* $x$ in $S$, and $t$ is also called the gap *before* this point.
The *gaps of* $S$ are the gaps after the points of $S$. They are counted with multiplicity: a number $\ell$ occurs $m$ times among the gaps
of $S$ if there are exactly $m$ points $x\in S$ after which the gap is $\ell$.
:::

The least number $t$ exists, because $t=1$ has the required property and $S$ is finite. If $S$ has only one point, then this point follows
itself, and the only gap is $1$. The next proposition says that the gaps are the lengths of the arcs into which $S$ divides the circle, and
how a new point changes them.

:::{prf:proposition} Properties of the gaps
:label: prop-gaps-on-the-circle

Let $S\subseteq\mathbb{T}$ be a set with $K\geq1$ elements.

1. Let $0\leq x_1<x_2<\dots<x_K<1$ be the representatives of the points of $S$ in $[0,1)$. Then $\pi(x_{i+1})$ follows $\pi(x_i)$ with the
   gap $x_{i+1}-x_i$ for $1\leq i<K$, and $\pi(x_1)$ follows $\pi(x_K)$ with the gap $1+x_1-x_K$. So every point of $S$ follows exactly one
   point of $S$, and the $K$ gaps are positive numbers with the sum $1$.
1. If $v\in\mathbb{T}$, then the gap after $x+v$ in the set $S+v$ is equal to the gap after $x$ in $S$, for every $x\in S$.
1. Let $z\in\mathbb{T}\setminus S$. There are exactly one point $x\in S$, with the gap $\ell$ after it, and one number $t$ with $0<t<\ell$
   such that $z=x+\pi(t)$. In the set $S\cup\{z\}$ the gap after $x$ is $t$, the gap after $z$ is $\ell-t$, and the gaps after the other
   points are the same as in $S$. We say that $z$ *divides* the gap after $x$ into $t$ and $\ell-t$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-circle-topology`(3) every point of $\mathbb{T}$ has exactly one representative in $[0,1)$. The numbers $t$ with
$0<t\leq1$ and $\pi(x_i+t)\in S$ are the numbers $x_j-x_i$ with $j>i$ and the numbers $1+x_j-x_i$ with $j\leq i$. The least one is
$x_{i+1}-x_i$ if $i<K$, and $1+x_1-x_K$ if $i=K$. The sum of the gaps is $1$.

(2) We have $x+v+\pi(t)\in S+v$ if and only if $x+\pi(t)\in S$.

(3) By (1), applied to $S\cup\{z\}$, there are a point $x$ that $z$ follows, with a gap $t$, and a point $y$ that follows $z$, with a gap
$t'$. These points are in $S$, because $S\cup\{z\}$ has at least two elements. By the description in (1) the point $y$ follows $x$ in $S$
with the gap $t+t'$, and the other gaps are not changed by the removal of $z$. If also $z=x'+\pi(t'')$, where $x'\in S$ and $t''$ is
positive and less than the gap after $x'$ in $S$, then no point of $S$ is of the form $x'+\pi(r)$ with $0<r\leq t''$. So $z$ follows $x'$ in
$S\cup\{z\}$, and hence $x'=x$ and $t''=t$.
:::

The sets $S$ of interest are the first points of an orbit. They are indexed by the number of steps that lead to them from $0$.

:::{prf:definition} First points of an orbit
:label: def-orbit-segment

Let $\alpha\in\mathbb{R}$, let $u=\pi(\alpha)$, and let $N\geq1$ be an integer. We denote by $S_N(\alpha)=\{ku:0\leq k<N\}$ the set of the
first $N$ points of the forward orbit of $0$ under the rotation $R_u$. A number $k$ with $0\leq k<N$ is an *index* of the point $ku$ of
$S_N(\alpha)$.
:::

:::{prf:proposition} Number of points
:label: prop-orbit-segment

Let $\alpha\in\mathbb{R}$, let $u=\pi(\alpha)$, and let $N\geq1$ be an integer.

1. If $\alpha$ is irrational, then the points $ku$ with $k\in\mathbb{N}$ are different, and $S_N(\alpha)$ has $N$ elements.
1. Let $\alpha=\frac mn$ with coprime integers $m$ and $n\geq1$. Then $S_N(\alpha)$ has $\min(N,n)$ elements.
1. Let $K$ be the number of elements of $S_N(\alpha)$. Then $S_N(\alpha)=S_K(\alpha)$, and the points $ku$ with $0\leq k<K$ are different.
:::

:::{prf:proof}
(1) If $ju=ku$ with $j<k$, then $(k-j)u=0$, and $\alpha$ is rational by {prf:ref}`prop-circle-torsion`(1).

(2) The element $u$ has the order $n$ by {prf:ref}`prop-circle-torsion`(1). So $ju=ku$ if and only if $n$ divides $k-j$, and the number of
elements of $S_N(\alpha)$ is $\min(N,n)$.

(3) If $\alpha$ is irrational, then $K=N$. In the situation of (2) we have $K=\min(N,n)$. The points $ku$ with $0\leq k<n$ are different,
and $S_N(\alpha)=S_n(\alpha)$ if $N\geq n$.
:::

If $\alpha$ is rational and $N$ is large enough, then the orbit is finite and $S_N(\alpha)$ is the whole orbit. In this case all gaps are
equal.

:::{prf:proposition} Gaps of a finite orbit
:label: prop-gaps-of-finite-orbits

Let $\alpha=\frac mn$ with coprime integers $m$ and $n\geq1$, and let $N\geq n$ be an integer. Then $S_N(\alpha)$ is the whole forward orbit
of $0$ under the rotation by $\pi(\alpha)$. It consists of the $n$ points $\pi(\frac kn)$ with $0\leq k<n$, and all its gaps are equal to
$\frac1n$.
:::

:::{prf:proof}
By {prf:ref}`thm-orbits-of-rational-rotations`(2) the forward orbit of $0$ consists of the $n$ points $\pi(\frac kn)$ with $0\leq k<n$. Its
subset $S_N(\alpha)$ has $n$ elements by {prf:ref}`prop-orbit-segment`(2), and so it is the whole orbit. The gaps are $\frac1n$ by
{prf:ref}`prop-gaps-on-the-circle`(1), applied to the representatives $\frac kn$ with $0\leq k<n$.
:::

(sec-tg-theorem)=
## The next point and the three lengths

:::{prf:definition} Neighbours of $0$
:label: def-return-indices

Let $\alpha\in\mathbb{R}$, let $u=\pi(\alpha)$, and let $N\geq2$ be an integer such that the points $ku$ with $0\leq k<N$ are different. Let
$\eta^+$ be the gap after $0$ in $S_N(\alpha)$, and let $r$ be the index of the point that follows $0$. Let $\eta^-$ be the gap before $0$,
and let $s$ be the index of the point that $0$ follows. If the dependence on $N$ matters, we write $\eta_N^+$, $\eta_N^-$, $r_N$, and $s_N$.
:::

By definition $ru=\pi(\eta^+)$ and $su=-\pi(\eta^-)$. Since $S_N(\alpha)$ has at least two points, we have $1\leq r<N$ and $1\leq s<N$, and
$\eta^+$ and $\eta^-$ are less than $1$. The numbers $\{k\alpha\}$ with $1\leq k<N$ are the representatives of the points different from
$0$. So $\eta^+$ is the least of these numbers, and $1-\eta^-$ is the greatest.

The rotation carries the gap after a point to the gap after the image of this point, with two exceptions: one of the ends of the gap can be
the last one of the $N$ points, and the image of the gap can contain $0$ in its interior. The next lemma makes this precise.

:::{prf:lemma} Shift of a gap
:label: lem-shifting-gaps

In the situation of {prf:ref}`def-return-indices` let $0\leq j,k<N-1$, and let $ju$ follow $ku$ in $S_N(\alpha)$ with the gap $\ell$. Then
one of the following holds.

- (a) The point $(j+1)u$ follows $(k+1)u$ with the gap $\ell$.
- (b) The point $0$ follows $(k+1)u$, and $(j+1)u$ follows $0$. In this case $k+1=s$, $j+1=r$, and $\ell=\eta^++\eta^-$.
:::

:::{prf:proof}
The points $(k+1)u$ and $(j+1)u=(k+1)u+\pi(\ell)$ belong to $S_N(\alpha)$. Let $0<t<\ell$ and $(k+1)u+\pi(t)=iu$ with $0\leq i<N$. If
$i\geq1$, then $ku+\pi(t)=(i-1)u$ would be in $S_N(\alpha)$, although $\ell$ is the gap after $ku$. So $i=0$. This means that $0$ is the
only point of $S_N(\alpha)$ that can be of the form $(k+1)u+\pi(t)$ with $0<t<\ell$. If $0$ is not of this form, then (a) holds. If it is,
then $0$ follows $(k+1)u$ with the gap $t$, and $(j+1)u$ follows $0$ with the gap $\ell-t$. By the definition of $r$, $s$, $\eta^+$, and
$\eta^-$ this is (b), because the points of $S_N(\alpha)$ have only one index.
:::

The lemma, applied again and again, determines which point follows a given one.

:::{prf:theorem} The next point on the circle
:label: thm-neighbours-in-the-orbit

Let $\alpha\in\mathbb{R}$, let $u=\pi(\alpha)$, let $N\geq2$ be an integer such that the points $ku$ with $0\leq k<N$ are different, and let
$\eta^+$, $\eta^-$, $r$, and $s$ be as in {prf:ref}`def-return-indices`. Then $r+s\geq N$. For $0\leq k<N$ the point that follows $ku$ in
$S_N(\alpha)$, and the gap after $ku$, are

$$
\begin{cases}
(k+r)u&\text{with the gap }\eta^+,\text{ if }0\leq k<N-r;\\
(k+r-s)u&\text{with the gap }\eta^++\eta^-,\text{ if }N-r\leq k<s;\\
(k-s)u&\text{with the gap }\eta^-,\text{ if }s\leq k<N.
\end{cases}
$$

These three cases occur for $N-r$, for $r+s-N$, and for $N-s$ indices $k$.
:::

:::{prf:proof}
The point $ru$ follows $0$ with the gap $\eta^+$. Since $\eta^+<\eta^++\eta^-$, case (b) of {prf:ref}`lem-shifting-gaps` is impossible for a
gap of the length $\eta^+$. So we can apply case (a) repeatedly, until the greater index is $N-1$, and we find that $(k+r)u$ follows $ku$
with the gap $\eta^+$ for $0\leq k\leq N-1-r$. In the same way $0$ follows $su$ with the gap $\eta^-$, and hence $(k-s)u$ follows $ku$ with
the gap $\eta^-$ for $s\leq k\leq N-1$.

If there were an index $k$ with $s\leq k<N-r$, then the point that follows $ku$ would have the two different indices $k+r$ and $k-s$. So
$N-r\leq s$, that is, $r+s\geq N$.

It remains to consider the indices $k$ with $N-r\leq k<s$. We show by descending induction, beginning with $k=s-1$, that $(k+r-s)u$ follows
$ku$ with the gap $\eta^++\eta^-$. Let $ju$ be the point that follows $ku$. The point $(N-1)u$ follows $(N-1-r)u$, as was shown, and it
follows only one point ({prf:ref}`prop-gaps-on-the-circle`(1)). Since $k\geq N-r$, we have $j\neq N-1$. Moreover $k<s\leq N-1$. So
{prf:ref}`lem-shifting-gaps` applies. If $k=s-1$, then case (a) would say that $(j+1)u$ follows $su$, whereas $0$ follows $su$ and
$j+1\neq0$. So case (b) holds, and $j=r-1=k+r-s$, and the gap is $\eta^++\eta^-$. If $k<s-1$, then case (b) is impossible, because
$k+1\neq s$. So $(j+1)u$ follows $(k+1)u$ with the same gap. By the induction hypothesis $j+1=k+1+r-s$, and the gap is $\eta^++\eta^-$.

The intervals $0\leq k<N-r$, $N-r\leq k<s$, and $s\leq k<N$ contain $N-r$, $r+s-N$, and $N-s$ integers.
:::

:::{prf:theorem} Three gap theorem
:label: thm-three-gap

Let $\alpha\in\mathbb{R}$, and let $N\geq1$ be an integer. The gaps of the set $S_N(\alpha)$ of the first $N$ points of the forward orbit of
$0$ under the rotation by $\pi(\alpha)$ have at most three different lengths. If they have three different lengths, then the greatest one is
the sum of the other two. More precisely, let $K$ be the number of elements of $S_N(\alpha)$. If $K\geq2$, then every gap is equal to
$\eta_K^+$, to $\eta_K^-$, or to $\eta_K^++\eta_K^-$. If $K=1$, then the only gap is $1$.
:::

:::{prf:proof}
By {prf:ref}`prop-orbit-segment`(3) we have $S_N(\alpha)=S_K(\alpha)$, and the points $k\pi(\alpha)$ with $0\leq k<K$ are different. If
$K=1$, the only gap is $1$ by {prf:ref}`prop-gaps-on-the-circle`(1). If $K\geq2$, then {prf:ref}`thm-neighbours-in-the-orbit` for $K$ in
place of $N$ shows that every gap is one of the three numbers. If all three occur and are different, then $\eta_K^++\eta_K^-$ is the
greatest one.
:::

How often each of the three lengths occurs follows from {prf:ref}`thm-neighbours-in-the-orbit`. One has to take into account that the
numbers $\eta^+$ and $\eta^-$ can be equal.

:::{prf:proposition} Number of gaps of each length
:label: prop-number-of-gaps-of-each-length

In the situation of {prf:ref}`def-return-indices` the number $\eta^++\eta^-$ occurs exactly $r+s-N$ times among the gaps of $S_N(\alpha)$.
If $\eta^+\neq\eta^-$, then $\eta^+$ occurs exactly $N-r$ times, and $\eta^-$ occurs exactly $N-s$ times. If $\eta^+=\eta^-$, then this
number occurs exactly $2N-r-s$ times.
:::

:::{prf:proof}
The number $\eta^++\eta^-$ is different from $\eta^+$ and from $\eta^-$, because both are positive. So the claims follow from
{prf:ref}`thm-neighbours-in-the-orbit`, in which the gaps $\eta^+$, $\eta^++\eta^-$, and $\eta^-$ belong to $N-r$, $r+s-N$, and $N-s$
points.
:::

Not all of the three lengths need to occur. How many different ones there are depends on the sum $r+s$.

:::{prf:proposition} Number of different lengths
:label: prop-number-of-gap-lengths

In the situation of {prf:ref}`def-return-indices` the following hold.

1. We have $\eta^+=\eta^-$ if and only if $u$ has finite order and $r+s$ is this order. In particular $\eta^+\neq\eta^-$ if $\alpha$ is
   irrational.
1. If $\alpha$ is irrational, then the gaps of $S_N(\alpha)$ have exactly two different lengths if $r+s=N$, and exactly three if $r+s>N$.
1. Let $u$ have the finite order $n$. If $N=n$, then all gaps are equal to $\frac1n$. If $N<n$, then there are exactly two different lengths
   if $r+s=N$ or $r+s=n$, and exactly three otherwise.
:::

:::{prf:proof}
(1) We have $(r+s)u=\pi(\eta^+-\eta^-)$, and $|\eta^+-\eta^-|<1$. So $\eta^+=\eta^-$ if and only if $(r+s)u=0$. If this holds, then $u$ has
finite order $n$, and $n$ divides $r+s$. Since the points $ku$ with $0\leq k<N$ are different, $N\leq n$. Hence $0<r+s\leq2(N-1)<2n$, and so
$r+s=n$. The converse is clear. If $\alpha$ is irrational, then $u$ has infinite order ({prf:ref}`prop-circle-torsion`(1)).

(2) By (1) the numbers $\eta^+$ and $\eta^-$ are different. Since $N-r$ and $N-s$ are positive, both of them occur by
{prf:ref}`prop-number-of-gaps-of-each-length`, and $\eta^++\eta^-$ occurs if and only if $r+s>N$. By {prf:ref}`thm-neighbours-in-the-orbit`
there are no other lengths.

(3) The case $N=n$ is contained in {prf:ref}`prop-gaps-of-finite-orbits`. Let $N<n$. If $r+s=N$, then $\eta^+\neq\eta^-$ by (1), and these
are the only lengths. If $r+s=n$, then $\eta^+=\eta^-$ by (1), and $\eta^++\eta^-=2\eta^+$ occurs $n-N>0$ times. In all other cases
$\eta^+\neq\eta^-$ by (1) and $r+s>N$, and so $\eta^+$, $\eta^-$, and $\eta^++\eta^-$ are different, and all three occur.
:::

The set $S_{N+1}(\alpha)$ arises from $S_N(\alpha)$ by the addition of the point $Nu$. If this point is new, it divides one gap and leaves
the others unchanged ({prf:ref}`prop-gaps-on-the-circle`(3)). The gap that it divides is always a longest one.

:::{prf:proposition} A new point divides a longest gap
:label: prop-adding-a-point

Let $\alpha\in\mathbb{R}$, let $u=\pi(\alpha)$, and let $N\geq2$ be an integer such that the points $ku$ with $0\leq k\leq N$ are different.
Then the point $Nu$ divides a gap of $S_N(\alpha)$ of the greatest length. More precisely, let $\eta^\pm=\eta_N^\pm$, $r=r_N$, and $s=s_N$.

1. If $r+s>N$, then $Nu$ divides the gap after $(N-r)u$, which is $\eta^++\eta^-$, into $\eta^+$ and $\eta^-$. The numbers $\eta^+$,
   $\eta^-$, $r$, and $s$ are the same for $N+1$ as for $N$.
1. If $r+s=N$ and $\eta^+>\eta^-$, then $Nu$ divides the gap after $0$ into $\eta^+-\eta^-$ and $\eta^-$. So $\eta_{N+1}^+=\eta^+-\eta^-$
   and $r_{N+1}=r+s$, whereas $\eta_{N+1}^-=\eta^-$ and $s_{N+1}=s$.
1. If $r+s=N$ and $\eta^+<\eta^-$, then $Nu$ divides the gap before $0$ into $\eta^+$ and $\eta^--\eta^+$. So $\eta_{N+1}^-=\eta^--\eta^+$
   and $s_{N+1}=r+s$, whereas $\eta_{N+1}^+=\eta^+$ and $r_{N+1}=r$.

One of these cases occurs.
:::

:::{prf:proof}
By {prf:ref}`thm-neighbours-in-the-orbit` we have $r+s\geq N$. If $r+s=N$, then $\eta^+\neq\eta^-$ by
{prf:ref}`prop-number-of-gap-lengths`(1), because the order of $u$ is greater than $N$ or infinite. So one of the three cases occurs.

(1) Let $k=N-r$. Then $N-r\leq k<s$, and by {prf:ref}`thm-neighbours-in-the-orbit` the gap after $ku$ is $\eta^++\eta^-$, which is the
greatest length. Since $Nu=ku+ru=ku+\pi(\eta^+)$, the point $Nu$ divides this gap into $\eta^+$ and $\eta^-$. The points $ku$ and $(N-s)u$
at the ends of the gap are different from $0$, because $r,s<N$. So the gaps after $0$ and before $0$ are not changed.

(2) and (3) Now $Nu=ru+su=\pi(\eta^+-\eta^-)$, and only the lengths $\eta^+$ and $\eta^-$ occur. If $\eta^+>\eta^-$, then
$0<\eta^+-\eta^-<\eta^+$, and $Nu$ divides the gap after $0$ into $\eta^+-\eta^-$ and $\eta^-$. So $Nu$ is the point that follows $0$ in
$S_{N+1}(\alpha)$, and the gap before $0$ is not changed. If $\eta^+<\eta^-$, then $Nu=su+\pi(\eta^+)$ with $0<\eta^+<\eta^-$, and $Nu$
divides the gap before $0$, which is the gap after $su$, into $\eta^+$ and $\eta^--\eta^+$. So $0$ follows $Nu$ in $S_{N+1}(\alpha)$, and
the gap after $0$ is not changed.
:::

For $N=2$ and $\alpha\notin\mathbb{Z}$ we have $\eta^+=\{\alpha\}$, $\eta^-=1-\{\alpha\}$, and $r=s=1$. As $N$ grows, the smaller of the two
numbers $\eta^+$ and $\eta^-$ is subtracted from the greater, again and again, and the index that belongs to the greater is replaced by
$r+s$. This is the Euclidean algorithm for the numbers $\{\alpha\}$ and $1-\{\alpha\}$, with subtractions in place of divisions.

(sec-tg-continued-fractions)=
## Continued fractions

The Euclidean algorithm for the numbers $1$ and $\{\alpha\}$ is recorded by the continued fraction expansion of $\alpha$. Its partial
quotients $a_1,a_2,\dots$ count how often the smaller number is subtracted from the greater before the roles change.

:::{prf:definition} Continued fraction expansion
:label: def-continued-fraction-expansion

Let $\alpha\in\mathbb{R}$. We define real numbers $\alpha_k$ and integers $a_k$ for $k=0,1,2,\dots$ by

$$
\alpha_0=\alpha,\qquad a_k=\lfloor\alpha_k\rfloor,\qquad\alpha_{k+1}=\frac1{\alpha_k-a_k}\quad\text{if }\alpha_k\notin\mathbb{Z}.
$$

The sequence $a_0,a_1,a_2,\dots$ is the *continued fraction expansion* of $\alpha$. If there is an index $L$ with $\alpha_L\in\mathbb{Z}$,
then the expansion *ends* at $L$, and $\alpha_k$ and $a_k$ are defined only for $k\leq L$. The numbers $a_k$ are the *partial quotients* of
$\alpha$. Let $p_{-1}=1$, $q_{-1}=0$, $p_0=a_0$, and $q_0=1$, and let

$$
p_k=a_kp_{k-1}+p_{k-2},\qquad q_k=a_kq_{k-1}+q_{k-2}
$$

for every $k\geq1$ for which $a_k$ is defined. The fractions $\frac{p_k}{q_k}$ with $k\geq0$ are the *convergents* of $\alpha$. We put
$\delta_k=|q_k\alpha-p_k|$ for $k\geq-1$; in particular $\delta_{-1}=1$ and $\delta_0=\{\alpha\}$.
:::

For $k\geq1$ we have $\alpha_k>1$, and so $a_k\geq1$. If the expansion ends at $L\geq1$, then $a_L=\alpha_L\geq2$. A rational number also
has a second representation as a finite continued fraction, whose last partial quotient is $1$; for example
$\frac3{10}=\frac1{3+\frac13}=\frac1{3+\frac1{2+\frac11}}$. It is not used here. The partial quotient $a_1$ is defined if and only if
$\alpha$ is not an integer. The passage from $\alpha_k-a_k$ to $\alpha_{k+1}-a_{k+1}$ is one step of the Gauss map; see
{prf:ref}`prop-gauss-map-and-continued-fractions`. By the next proposition an arc of the length $\delta_k$ leads from $0$ to the point
$q_k\pi(\alpha)$ of the orbit, in the positive direction if $k$ is even and in the negative direction if $k$ is odd, and these lengths
decrease.

:::{prf:proposition} Properties of the convergents
:label: prop-convergents-of-continued-fractions

Let $\alpha\in\mathbb{R}$, and let $k\geq0$ be an integer for which $a_k$ is defined.

1. We have $p_{k-1}q_k-p_kq_{k-1}=(-1)^k$. So $p_k$ and $q_k$ are coprime, and for all integers $n$ and $m$ there are integers $a$ and $b$
   with $n=aq_{k-1}+bq_k$ and $m=ap_{k-1}+bp_k$.
1. We have $q_k\alpha-p_k=(-1)^k\delta_k$ and $\delta_k<\delta_{k-1}$. Moreover $\delta_k=0$ if and only if $\alpha_k\in\mathbb{Z}$.
1. If $a_{k+1}$ is defined, then $\delta_{k-1}=\alpha_{k+1}\delta_k=a_{k+1}\delta_k+\delta_{k+1}$ and $q_{k+1}\delta_k+q_k\delta_{k+1}=1$.
1. If $a_{k+1}$ is defined, then $q_k\leq q_{k+1}$, and $q_k<q_{k+1}$ if $k\geq1$.
1. If $\alpha=\frac mn$ with coprime integers $m$ and $n\geq1$, and if the expansion of $\alpha$ ends at $L$, then $p_L=m$ and $q_L=n$.
:::

:::{prf:proof}
(1) For $k=0$ the left side is $1\cdot1-a_0\cdot0=1$. If the formula holds for $k$ and $a_{k+1}$ is defined, then by the recursions

$$
p_kq_{k+1}-p_{k+1}q_k=p_kq_{k-1}-p_{k-1}q_k=-(-1)^k=(-1)^{k+1},
$$

because the terms $a_{k+1}p_kq_k$ cancel. So the integer matrix with the rows $(q_{k-1},q_k)$ and $(p_{k-1},p_k)$ has the determinant
$\pm1$. Hence its inverse has integer entries, and the two equations for $a$ and $b$ have an integer solution.

(2) and (3) Let $e_k=q_k\alpha-p_k$ for $k\geq-1$. We show that $e_k=-(\alpha_k-a_k)e_{k-1}$ if $a_k$ is defined. For $k=0$ this is
$\alpha-a_0=-(\alpha-a_0)\cdot(-1)$. If it holds for $k$ and $a_{k+1}$ is defined, then $\alpha_k-a_k=\frac1{\alpha_{k+1}}$, and so
$e_{k-1}=-\alpha_{k+1}e_k$. By the recursions

$$
e_{k+1}=a_{k+1}e_k+e_{k-1}=-(\alpha_{k+1}-a_{k+1})e_k .
$$

Since $e_{-1}=-1$ and $0\leq\alpha_k-a_k<1$, it follows by induction that $e_k=(-1)^k\delta_k$ and $\delta_k=(\alpha_k-a_k)\delta_{k-1}$. If
$a_k$ is defined, then $\alpha_i\notin\mathbb{Z}$ for $0\leq i<k$, and so $\delta_{k-1}>0$. This proves (2) and the equation
$\delta_{k-1}=\alpha_{k+1}\delta_k$ of (3). The next equation is $e_{k-1}=e_{k+1}-a_{k+1}e_k$ up to the sign. The last one follows from

$$
q_{k+1}\delta_k+q_k\delta_{k+1}=(-1)^k(q_{k+1}e_k-q_ke_{k+1})=(-1)^k(p_{k+1}q_k-p_kq_{k+1})
$$

and (1) for $k+1$.

(4) We have $q_0=1\leq a_1=q_1$. By induction $q_k\geq1$ for $k\geq0$. If $k\geq1$, then $q_{k+1}\geq q_k+q_{k-1}>q_k$.

(5) If the expansion ends at $L$, then $\alpha_L\in\mathbb{Z}$, and so $\alpha=\frac{p_L}{q_L}$ by (2). This fraction is in lowest terms by
(1), and $q_L\geq1$ by (4). So its numerator is $m$, and its denominator is $n$.
:::

:::{prf:proposition} Finite continued fractions
:label: prop-finite-continued-fractions

Let $\alpha\in\mathbb{R}$. The continued fraction expansion of $\alpha$ ends if and only if $\alpha$ is rational.
:::

:::{prf:proof}
If the expansion ends at $L$, then $\alpha_L\in\mathbb{Z}$, and so $\delta_L=0$ by {prf:ref}`prop-convergents-of-continued-fractions`(2).
Since $q_L\geq1$ by {prf:ref}`prop-convergents-of-continued-fractions`(4), it follows that $\alpha=\frac{p_L}{q_L}$ is rational. Conversely
let $\alpha=\frac mn$ with integers $m$ and $n\geq1$. For every $k\geq0$ for which $a_k$ is defined, $n\delta_k=|q_km-np_k|$ is a
nonnegative integer. By {prf:ref}`prop-convergents-of-continued-fractions`(2) these integers decrease strictly. So there are only finitely
many of them, and the expansion ends.
:::

As long as the orbit has not completed the first turn around the circle, its points are in their natural order.

:::{prf:proposition} Gaps during the first turn
:label: prop-gaps-before-the-first-denominator

Let $\alpha\in\mathbb{R}$ be not an integer, and let $N$ be an integer with $1\leq N\leq q_1$. Then the points of $S_N(\alpha)$ have the
representatives $k\{\alpha\}<1$ with $0\leq k<N$. So $N-1$ of the gaps of $S_N(\alpha)$ are equal to $\{\alpha\}$, and the remaining one is
$1-(N-1)\{\alpha\}$.
:::

:::{prf:proof}
By {prf:ref}`prop-convergents-of-continued-fractions`(3) for $k=0$ we have $q_1\{\alpha\}+\delta_1=1$. So $k\{\alpha\}<q_1\{\alpha\}\leq1$
for $0\leq k<N$. These numbers are different, because $\{\alpha\}>0$, and they represent the points $k\pi(\alpha)$. The claim follows from
{prf:ref}`prop-gaps-on-the-circle`(1).
:::

The two numbers in the proposition are equal only if $\{\alpha\}=\frac1N$. Then all $N$ gaps are equal.

After the first turn, let the number $N$ of points lie between two consecutive denominators $q_k$ and $q_{k+1}$. Then one of the two
neighbours of $0$ is the point with the index $q_k$. The other one is reached from the point with the index $q_{k-1}$ by $m$ steps of length
$\delta_k$ towards $0$, where $m$ is as large as the number of points permits. The next lemma determines this number.

:::{prf:lemma} Position between two denominators
:label: lem-position-between-denominators

Let $\alpha\in\mathbb{R}$, let $k\geq1$ be an integer for which $a_{k+1}$ is defined, and let $N$ be an integer with $q_k<N\leq q_{k+1}$.
There is exactly one integer $m$ with

$$
q_{k-1}+mq_k<N\leq q_{k-1}+(m+1)q_k .
$$

It is the number $m=\lfloor\frac{N-1-q_{k-1}}{q_k}\rfloor$, and $0\leq m<a_{k+1}$.
:::

:::{prf:proof}
By {prf:ref}`prop-convergents-of-continued-fractions`(4) we have $1\leq q_{k-1}\leq q_k$. The two inequalities say that
$mq_k\leq N-1-q_{k-1}<(m+1)q_k$, that is, that $m$ is the greatest integer that is at most $\frac{N-1-q_{k-1}}{q_k}$. Since
$q_{k-1}\leq q_k\leq N-1$, we have $m\geq0$. Since $q_{k-1}+mq_k<N\leq q_{k+1}=a_{k+1}q_k+q_{k-1}$, we have $m<a_{k+1}$.
:::

:::{prf:theorem} Gaps and continued fractions
:label: thm-gaps-and-continued-fractions

Let $\alpha\in\mathbb{R}$, let $k\geq1$ be an integer for which $a_{k+1}$ is defined, and let $N$ be an integer with $q_k<N\leq q_{k+1}$.
Let

$$
m=\Bigl\lfloor\frac{N-1-q_{k-1}}{q_k}\Bigr\rfloor .
$$

Then the points $j\pi(\alpha)$ with $0\leq j<N$ are different. The gaps after these $N$ points are

- (a) $\delta_k$, after $N-q_k$ of the points;
- (b) $\delta_{k-1}-m\delta_k$, after $N-q_{k-1}-mq_k$ of the points;
- (c) $\delta_{k-1}-(m-1)\delta_k$, after the other $q_{k-1}+(m+1)q_k-N$ points.

If $k$ is even, then $\eta^+=\delta_k$, $r=q_k$, $\eta^-=\delta_{k-1}-m\delta_k$, and $s=q_{k-1}+mq_k$. If $k$ is odd, then
$\eta^-=\delta_k$, $s=q_k$, $\eta^+=\delta_{k-1}-m\delta_k$, and $r=q_{k-1}+mq_k$.
:::

:::{prf:proof}
By {prf:ref}`lem-position-between-denominators` we have $0\leq m<a_{k+1}$ and

$$
q_{k-1}+mq_k<N\leq q_{k-1}+(m+1)q_k .
$$

If $\alpha$ is irrational, then the points $j\pi(\alpha)$ are different by {prf:ref}`prop-orbit-segment`(1). If $\alpha$ is rational with
the denominator $n$ in lowest terms, then its expansion ends by {prf:ref}`prop-finite-continued-fractions`. So $N\leq q_{k+1}\leq n$ by
{prf:ref}`prop-convergents-of-continued-fractions`(4) and (5), and the points are different by {prf:ref}`prop-orbit-segment`(2).

Because $a_{k+1}$ is defined, $\delta_k>0$. By {prf:ref}`prop-convergents-of-continued-fractions`(3)

$$
\delta_{k-1}-m\delta_k\geq\delta_{k-1}-(a_{k+1}-1)\delta_k=\delta_k+\delta_{k+1}>0,
$$

and $\delta_{k-1}-m\delta_k\leq\delta_{k-1}\leq\delta_0<1$. Let $\sigma=(-1)^k$. We show for all integers $n$ and $l$ with $0\leq n<N$:

- (i) if $n\geq1$ and $\sigma(n\alpha-l)\geq0$, then $\sigma(n\alpha-l)\geq\delta_k$;
- (ii) if $\sigma(n\alpha-l)<0$, then $-\sigma(n\alpha-l)\geq\delta_{k-1}-m\delta_k$.

By {prf:ref}`prop-convergents-of-continued-fractions`(1) there are integers $a$ and $b$ with $n=aq_{k-1}+bq_k$ and $l=ap_{k-1}+bp_k$, and by
{prf:ref}`prop-convergents-of-continued-fractions`(2)

$$
\sigma(n\alpha-l)=-a\delta_{k-1}+b\delta_k .
$$

Let $n\geq1$ and $\sigma(n\alpha-l)\geq0$. If $a\leq0$, then $bq_k=n-aq_{k-1}>0$. So $b\geq1$, and $\sigma(n\alpha-l)\geq\delta_k$. If
$a\geq1$, then $b\delta_k\geq a\delta_{k-1}\geq\delta_{k-1}\geq a_{k+1}\delta_k$, and so $b\geq a_{k+1}$. Then
$n\geq q_{k-1}+a_{k+1}q_k=q_{k+1}\geq N$, which is excluded. This proves (i).

Let $\sigma(n\alpha-l)<0$. If $a\leq0$, then $b\delta_k<a\delta_{k-1}\leq0$. So $b<0$, and $n=aq_{k-1}+bq_k<0$, which is excluded. If $a=1$,
then $q_{k-1}+bq_k=n<N\leq q_{k-1}+(m+1)q_k$, and hence $b\leq m$. So $-\sigma(n\alpha-l)=\delta_{k-1}-b\delta_k\geq\delta_{k-1}-m\delta_k$.
If $a\geq2$, then $2q_{k-1}+bq_k\leq n<q_{k+1}=q_{k-1}+a_{k+1}q_k$. So $bq_k<a_{k+1}q_k$, that is, $b\leq a_{k+1}-1$, and

$$
-\sigma(n\alpha-l)\geq2\delta_{k-1}-(a_{k+1}-1)\delta_k=\delta_{k-1}+\delta_k+\delta_{k+1}>\delta_{k-1}-m\delta_k .
$$

This proves (ii).

Equality holds in (i) for $n=q_k$ and $l=p_k$, and in (ii) for $n=q_{k-1}+mq_k$ and $l=p_{k-1}+mp_k$, since then $(a,b)=(0,1)$ and
$(a,b)=(1,m)$. Both values of $n$ are positive and less than $N$. Let $k$ be even. For $1\leq n<N$ and $l=\lfloor n\alpha\rfloor$, (i) says
that $\{n\alpha\}\geq\delta_k$. Since $\{q_k\alpha\}=\delta_k$, we have $\eta^+=\delta_k$ and $r=q_k$. For $l=\lfloor n\alpha\rfloor+1$,
(ii) says that $1-\{n\alpha\}\geq\delta_{k-1}-m\delta_k$, with equality for $n=q_{k-1}+mq_k$. So $\eta^-$ and $s$ are as claimed. Let $k$ be
odd. For $1\leq n<N$ and $l=\lfloor n\alpha\rfloor+1$, (i) says that $1-\{n\alpha\}\geq\delta_k$, with equality for $n=q_k$. The numbers
$\{n\alpha\}$ with $1\leq n<N$ are positive, because the points are different. So for $l=\lfloor n\alpha\rfloor$, (ii) says that
$\{n\alpha\}\geq\delta_{k-1}-m\delta_k$, with equality for $n=q_{k-1}+mq_k$. This gives $\eta^-$, $s$, $\eta^+$, and $r$.

The numbers of points in (a), (b), and (c) now follow from {prf:ref}`thm-neighbours-in-the-orbit`, because
$\eta^++\eta^-=\delta_{k-1}-(m-1)\delta_k$ and $r+s-N=q_{k-1}+(m+1)q_k-N$.
:::

The lengths in (a) and (b) are equal if and only if $\delta_{k+1}=0$ and $m=a_{k+1}-1$. Then $\alpha$ is rational, and this length is the
gap after $2N-q_{k-1}-(m+1)q_k$ of the points. For $k=0$ and $2\leq N\leq q_1$ the formulas of the theorem give $m=N-1$ and the lengths
$\delta_0=\{\alpha\}$ and $\delta_{-1}-(N-1)\delta_0$ of {prf:ref}`prop-gaps-before-the-first-denominator`. If $\alpha$ is irrational, then
its expansion does not end ({prf:ref}`prop-finite-continued-fractions`), and the integers $q_1<q_2<\dots$ increase without bound. So every
integer $N\geq2$ satisfies either $N\leq q_1$ or $q_k<N\leq q_{k+1}$ for exactly one $k\geq1$. If $\alpha=\frac mn$ in lowest terms and
$n\geq2$, this holds for $2\leq N\leq n$, and for $N\geq n$ all gaps are $\frac1n$ ({prf:ref}`prop-gaps-of-finite-orbits`).

:::{prf:corollary} Gaps at the denominators of convergents
:label: cor-gaps-at-denominators

Let $\alpha\in\mathbb{R}$, and let $k\geq1$ be an integer for which $a_{k+1}$ is defined. The gaps of the set $S_N(\alpha)$ with $N=q_{k+1}$
points are $\delta_k$, after $q_{k+1}-q_k$ of the points, and $\delta_k+\delta_{k+1}$, after the other $q_k$ points.
:::

:::{prf:proof}
Let $N=q_{k+1}=a_{k+1}q_k+q_{k-1}$; it is greater than $q_k$ by {prf:ref}`prop-convergents-of-continued-fractions`(4). In
{prf:ref}`thm-gaps-and-continued-fractions` we have $m=\lfloor a_{k+1}-\frac1{q_k}\rfloor=a_{k+1}-1$. So the length in (b) is
$\delta_{k-1}-a_{k+1}\delta_k+\delta_k=\delta_k+\delta_{k+1}$, and it occurs $N-q_{k-1}-(a_{k+1}-1)q_k=q_k$ times. The length in (c) does
not occur.
:::

For an irrational number the numbers of points that give only two lengths are now easy to list.

:::{prf:theorem} Numbers of points with two lengths
:label: thm-two-gap-lengths

Let $\alpha$ be an irrational number, and let $N\geq2$ be an integer. The gaps of $S_N(\alpha)$ have exactly two different lengths if there
are integers $j\geq0$ and $m$ with $1\leq m\leq a_{j+1}$ and

$$
N=q_{j-1}+mq_j ,
$$

and exactly three different lengths otherwise. In particular there are exactly two lengths if $N$ is the denominator of a convergent.
:::

:::{prf:proof}
Let $N\leq q_1=a_1$. Then $N=q_{-1}+Nq_0$ has the required form. By {prf:ref}`prop-gaps-before-the-first-denominator` both $\{\alpha\}$ and
$1-(N-1)\{\alpha\}$ occur, and no other length. They are different, because $N\{\alpha\}\neq1$. So there are exactly two lengths.

Let $N>q_1$. The expansion of $\alpha$ does not end by {prf:ref}`prop-finite-continued-fractions`, and the integers $q_1<q_2<\dots$ increase
by {prf:ref}`prop-convergents-of-continued-fractions`(4). So there is an index $k\geq1$ with $q_k<N\leq q_{k+1}$. Let $m'$ be the number
that is called $m$ in {prf:ref}`thm-gaps-and-continued-fractions`. By this theorem $r+s=q_{k-1}+(m'+1)q_k$. By
{prf:ref}`prop-number-of-gap-lengths`(2) there are two lengths if $N=q_{k-1}+(m'+1)q_k$, and three otherwise. In the first case $N$ has the
required form with $j=k$ and $m=m'+1\leq a_{k+1}$ ({prf:ref}`lem-position-between-denominators`). Conversely let $N=q_{j-1}+mq_j$ with
$1\leq m\leq a_{j+1}$. If $j=0$, then $N=m\leq a_1=q_1$, which is excluded. So $j\geq1$ and $q_j<N\leq q_{j+1}$, and hence $j=k$. It follows
that $m'=\lfloor m-\frac1{q_k}\rfloor=m-1$, and there are two lengths.

If $N\geq2$ is the denominator of a convergent, then $N=q_i=q_{i-2}+a_iq_{i-1}$ with $i\geq1$, and this is the required form with $j=i-1$
and $m=a_i$.
:::

The fractions $\frac{p_{j-1}+mp_j}{q_{j-1}+mq_j}$ with $j\geq0$ and $1\leq m<a_{j+1}$ are called the intermediate convergents of $\alpha$.
For $m=a_{j+1}$ the fraction is the convergent $\frac{p_{j+1}}{q_{j+1}}$. So for $N\geq2$ there are two lengths if and only if $N$ is the
denominator of a convergent or of an intermediate convergent. This holds for infinitely many $N$.

The next corollary compares the longest gap with the shortest one. A large partial quotient makes the gaps very unequal for some numbers of
points.

:::{prf:corollary} Longest and shortest gaps
:label: cor-longest-and-shortest-gaps

Let $\alpha$ be an irrational number. For $N\geq2$ let $\lambda_N$ be the quotient of the longest and the shortest gap of $S_N(\alpha)$.

1. If $k\geq1$ and $q_k<N\leq q_{k+1}$, then the shortest gap is $\delta_k$, and $\lambda_N<a_{k+1}+2$. If $N=q_k+1$, then
   $\lambda_N>a_{k+1}$.
1. The numbers $\lambda_N$ with $N\geq2$ are bounded if and only if the partial quotients $a_k$ with $k\geq1$ are bounded.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-gaps-and-continued-fractions` the gap $\delta_k$ occurs. The other lengths are at least $\delta_{k-1}-m\delta_k$ with
$m\leq a_{k+1}-1$ ({prf:ref}`lem-position-between-denominators`), and so they are at least $\delta_k+\delta_{k+1}$. All lengths are at most
$\delta_{k-1}+\delta_k$. Since $\delta_{k-1}=\alpha_{k+1}\delta_k$, we obtain $\lambda_N\leq\alpha_{k+1}+1<a_{k+1}+2$. If $N=q_k+1$, then
$m=\lfloor\frac{q_k-q_{k-1}}{q_k}\rfloor=0$, because $q_{k-1}\geq1$. So the length $\delta_{k-1}$ occurs, for $q_k+1-q_{k-1}\geq1$ points,
and $\lambda_N\geq\alpha_{k+1}$. This number is greater than $a_{k+1}$, because the expansion does not end
({prf:ref}`prop-finite-continued-fractions`).

(2) Every $N>q_1$ satisfies $q_k<N\leq q_{k+1}$ for some $k\geq1$. By (1) the numbers $\lambda_N$ with $N>q_1$ are therefore bounded if and
only if the numbers $a_{k+1}$ with $k\geq1$ are bounded. There are only finitely many $N\leq q_1$.
:::

(sec-tg-golden)=
## The golden rotation

The golden ratio is the number $\varphi=\frac{1+\sqrt5}2$. It satisfies $\varphi^2=\varphi+1$ and $\varphi^{-1}=\varphi-1$. The Fibonacci
numbers are $F_0=0$, $F_1=1$, and $F_{n+2}=F_{n+1}+F_n$ for $n\in\mathbb{N}$. Since $\varphi$ and $\varphi^{-1}$ differ by $1$, the
rotations of $\mathbb{T}$ by $\pi(\varphi)$ and by $\pi(\varphi^{-1})$ are the same map, which is called the golden rotation. All partial
quotients of $\varphi$ are equal to $1$, the least value that a partial quotient $a_k$ with $k\geq1$ can have, and the gaps of the golden
rotation are nearly equal in the sense of {prf:ref}`cor-golden-rotation-ratios`.

:::{prf:proposition} Convergents of the golden ratio
:label: prop-golden-ratio-convergents

Let $\varphi=\frac{1+\sqrt5}2$, and let $F_0,F_1,F_2,\dots$ be the Fibonacci numbers $0,1,1,2,3,5,\dots$. For $\alpha=\varphi$ and every
$k\in\mathbb{N}$ we have

$$
a_k=1,\qquad p_k=F_{k+2},\qquad q_k=F_{k+1},\qquad\delta_k=\varphi^{-(k+1)} .
$$

In particular $\varphi$ is irrational.
:::

:::{prf:proof}
Since $1<\varphi<2$ and $\frac1{\varphi-1}=\varphi$, we have $\alpha_k=\varphi$ and $a_k=1$ for every $k$. So the expansion does not end,
and $\varphi$ is irrational by {prf:ref}`prop-finite-continued-fractions`. The sequences $(p_k)$ and $(q_k)$ satisfy the recursion of the
Fibonacci numbers, and $p_{-1}=1=F_1$, $p_0=1=F_2$, $q_{-1}=0=F_0$, and $q_0=1=F_1$. By
{prf:ref}`prop-convergents-of-continued-fractions`(3) $\delta_k=\varphi^{-1}\delta_{k-1}$, and $\delta_{-1}=1$.
:::

:::{prf:theorem} Gaps of the golden rotation
:label: thm-gaps-of-the-golden-rotation

Let $\varphi=\frac{1+\sqrt5}2$, let $F_0,F_1,F_2,\dots$ be the Fibonacci numbers, and let $k\geq2$ and $N$ be integers with
$F_k<N\leq F_{k+1}$. The gaps of $S_N(\varphi)$ are $\varphi^{-k}$, which occurs $N-F_k$ times; $\varphi^{-(k-1)}$, which occurs $N-F_{k-1}$
times; and $\varphi^{-(k-2)}$, which occurs $F_{k+1}-N$ times.
:::

:::{prf:proof}
We apply {prf:ref}`thm-gaps-and-continued-fractions` to $\alpha=\varphi$ and the index $k-1\geq1$. By
{prf:ref}`prop-golden-ratio-convergents` we have $q_{k-2}=F_{k-1}$, $q_{k-1}=F_k$, and $q_k=F_{k+1}$. So $q_{k-1}<N\leq q_k$. Since
$0\leq N-1-F_{k-1}<F_{k+1}-F_{k-1}=F_k$, the number $m$ is $0$. So the lengths are $\delta_{k-1}=\varphi^{-k}$,
$\delta_{k-2}=\varphi^{-(k-1)}$, and $\delta_{k-2}+\delta_{k-1}=\varphi^{-k}(\varphi+1)=\varphi^{-(k-2)}$. They occur $N-F_k$, $N-F_{k-1}$,
and $F_{k-1}+F_k-N=F_{k+1}-N$ times.
:::

Every integer $N\geq2$ satisfies $F_k<N\leq F_{k+1}$ for exactly one $k\geq2$, because $F_2=1$ and the numbers $F_2<F_3<\dots$ increase
without bound.

:::{prf:corollary} Two lengths at the Fibonacci numbers
:label: cor-golden-rotation-two-lengths

Let $\varphi=\frac{1+\sqrt5}2$, and let $N\geq2$ be an integer. The gaps of $S_N(\varphi)$ have exactly two different lengths if $N$ is a
Fibonacci number, and exactly three if it is not.
:::

:::{prf:proof}
Let $k\geq2$ with $F_k<N\leq F_{k+1}$. The three powers of $\varphi$ in {prf:ref}`thm-gaps-of-the-golden-rotation` are different. The first
two occur, because $N>F_k\geq F_{k-1}$. The third one occurs if and only if $N\neq F_{k+1}$, that is, if and only if $N$ is not a Fibonacci
number.
:::

:::{prf:corollary} Quotients of the gaps of the golden rotation
:label: cor-golden-rotation-ratios

Let $\varphi=\frac{1+\sqrt5}2$, and let $N\geq1$ be an integer. Every gap of $S_N(\varphi)$ is at most $\varphi^2$ times every other gap. If
$N$ is not a Fibonacci number, then some gap is equal to $\varphi^2$ times another one.
:::

:::{prf:proof}
For $N=1$ there is only one gap. Let $F_k<N\leq F_{k+1}$ with $k\geq2$. By {prf:ref}`thm-gaps-of-the-golden-rotation` every gap is at least
$\varphi^{-k}$ and at most $\varphi^{-(k-2)}=\varphi^2\varphi^{-k}$. If $N$ is not a Fibonacci number, then $N<F_{k+1}$, and both of these
numbers occur.
:::

:::{prf:example}
:label: ex-three-gap-theorem

1. Let $\alpha=\frac3{10}$ and $N=5$. In their order on the circle the points are $0,\frac2{10},\frac3{10},\frac6{10},\frac9{10}$ modulo
   $1$. The point $\pi(\frac2{10})$ with the index $r=4$ follows $0$, and $0$ follows the point $\pi(\frac9{10})$ with the index $s=3$. So
   $\eta^+=\frac2{10}$ and $\eta^-=\frac1{10}$. Among the gaps the length $\eta^+$ occurs $N-r=1$ time, $\eta^-$ occurs $N-s=2$ times, and
   $\eta^++\eta^-=\frac3{10}$ occurs $r+s-N=2$ times.
1. Let $\alpha=\frac25$ and $N=4$. The points are $0,\frac25,\frac45,\frac15$ modulo $1$, and $r=3$ and $s=2$. Here $\eta^+=\eta^-=\frac15$,
   and $r+s=5$ is the order of $\pi(\alpha)$. The gap $\frac15$ occurs three times, and $\frac25$ occurs once.
1. Let $\theta=\log_2\frac32=0.58496\dots$, as in {prf:ref}`ex-circle-rotations`(2). The expansion of $\theta$ begins with the partial
   quotients $0,1,1,2,2,3$, and so $q_0,\dots,q_5$ are $1,1,2,5,12,41$. The notes that are reached from a first note by fewer than $N$
   perfect fifths are the points of $S_N(\theta)$, and a gap $\ell$ corresponds to the factor $2^\ell$ between the frequencies of
   neighbouring notes. For $k=3$ and $N=7$ we have $m=0$. So there are $N-q_3=2$ gaps $\delta_3=3-5\theta$, with the factor
   $2^3\bigl(\frac23\bigr)^5=\frac{256}{243}$, and $N-q_2=5$ gaps $\delta_2=2\theta-1$, with the factor
   $\frac12\bigl(\frac32\bigr)^2=\frac98$, and no others. These are the two semitones and the five whole tones of the diatonic scale in
   Pythagorean tuning. By {prf:ref}`cor-gaps-at-denominators` the five notes for $N=q_3=5$, the pentatonic scale, and the twelve notes for
   $N=q_4=12$, the chromatic scale, also have gaps of only two lengths.
:::

% history

The facts on continued fractions in {prf:ref}`prop-convergents-of-continued-fractions` and {prf:ref}`prop-finite-continued-fractions` are
given as in the book of Hardy and Wright (Chapter X of {cite}`HardyWright2008`). The representation of a pair of integers by two consecutive
convergents, by which {prf:ref}`thm-gaps-and-continued-fractions` is proved, is the method by which they show that the convergents are the
best approximations of a number (Theorem 182 of {cite}`HardyWright2008`). That the best approximations from one side are given by the
convergents and the intermediate convergents is recalled as known in a paper of Chebyshev of 1866: among the positive differences $y-ax$
with $x$ up to a given bound, and likewise among the negative ones, the least in absolute value comes from such a fraction (p. 643 of
{cite}`Tchebychef1866`). In the language of this page, the indices $r$ and $s$ of the neighbours of $0$ are denominators of convergents or
of intermediate convergents.

The three gap theorem was a conjecture of Steinhaus, for every real number $\alpha$ and every number of points (p. 256 of
{cite}`Sos1957ContinuedFractions`), (p. 127 of {cite}`Sos1958`). Steinhaus made further conjectures on the longest arc $H_N$ and the
shortest arc $h_N$ between the points $0,\alpha,\dots,N\alpha$, for a number $\alpha$ with unbounded partial quotients: the products $NH_N$
and $Nh_N$ have the lower limits $1$ and $0$ and the upper limits $\infty$ and $1$. According to Sós, these were first proved by Hartman
{cite:p}`Hartman1952`, with continued fractions (pp. 127–128 of {cite}`Sos1958`); we have not seen Hartman's paper.
{prf:ref}`cor-longest-and-shortest-gaps` is a statement of the same kind on the quotient $H_N/h_N$.

The theorem appeared in print in 1957, in a Hungarian paper of Vera T. Sós on a geometric approach to continued fractions. For irrational
$\alpha$, Theorem II of this paper gives the index of the point that follows a given one, as in {prf:ref}`thm-neighbours-in-the-orbit`, with
the indices of the neighbours of $0$ expressed by the denominators $q_k$, as in {prf:ref}`thm-gaps-and-continued-fractions` (pp. 254–255 of
{cite}`Sos1957ContinuedFractions`). The paper deduces the conjecture of Steinhaus, with the three lengths in terms of the errors $\delta_k$,
and adds that there are only two lengths if the number of points is the denominator of a convergent or of an intermediate convergent (p. 256
of {cite}`Sos1957ContinuedFractions`). How the neighbours of $0$ change when a point is added is also shown in another paper of Sós of the
same year (Lemma I, p. 463 of {cite}`Sos1957Approximations`).

Three papers with proofs are dated 1958. That of Sós was received on 30 October 1957, and its subject was part of a dissertation that was
defended in June 1957 (p. 127 of {cite}`Sos1958`). It repeats the theorem on the indices for irrational $\alpha$ (Theorem I, pp. 128–129 of
{cite}`Sos1958`), counts the arcs of each length, concludes that there are infinitely many $N$ with only two lengths (Section 4, pp. 131–132
of {cite}`Sos1958`), and proves the statements on $H_N$ and $h_N$ in the same way (Section 6, pp. 132–134 of {cite}`Sos1958`). The paper of
Surányi was received a day earlier. For the points $0,\alpha,\dots,n\alpha$ and a number $\alpha$ that is not a term of the Farey series of
order $n$, it shows that the denominators of the two consecutive terms between which $\alpha$ lies are the indices of the neighbours of $0$
(Satz I, p. 107 of {cite}`Suranyi1958`), and it derives the index of the next point and the three lengths (Satz II and Section 7, p. 111 of
{cite}`Suranyi1958`). The paper of Świerczkowski was received on 3 March 1958. It assumes only that the points are different, so that
$\alpha$ may be rational (Theorem and Corollary 1, p. 187 of {cite}`Swierczkowski1958`), it shows by which rule the indices of the
neighbours of $0$ change when points are added (Lemma, p. 188 of {cite}`Swierczkowski1958`), and it derives the possible lengths for the
golden ratio, which Oderfeld had conjectured (Corollary 2, p. 187 of {cite}`Swierczkowski1958`).

These papers do not agree on the order of the proofs. Already the paper of 1957 says that the conjecture had been proved by several people,
and names Erdős, Hajós, Świerczkowski, Surányi, and Szüsz (p. 256 of {cite}`Sos1957ContinuedFractions`). Surányi writes that Świerczkowski
was the first to prove the statement on the lengths, that Erdős, Szüsz, Hajós, and Sós proved it afterwards, and that Sós sharpened it by
determining the order of the points (p. 107 of {cite}`Suranyi1958`). Świerczkowski uses ideas of Erdős and Sós and says that they had proved
the theorem independently, and that Szüsz had another proof, by continued fractions, all of them unpublished (p. 187 of
{cite}`Swierczkowski1958`). Sós calls the proofs of the other five independent (p. 127 of {cite}`Sos1958`). In the later literature, Chung
and Graham credit the theorem to Świerczkowski and mention independent proofs by Erdős, Sós, and Szüsz (p. 57 of {cite}`ChungGraham1976`),
whereas Alessandri and Berthé name Sós as the first to prove it (Section 3 of {cite}`AlessandriBerthe1998`).

The statement on the times at which an orbit visits an arc appeared in print before the three gap theorem. Let $\xi$ be an irrational
number, and let $I\subseteq[0,1)$ be an interval of length $|I|$ that contains its left end point but not its right one. In a session of the
Polish Mathematical Society in Wrocław on 1 December 1950 Florek stated that the differences of the successive natural numbers $n$ with
$\{n\xi\}\in I$ have at most three values: the least integer $q_1\geq1$ with $\{q_1\xi\}<|I|$, the least integer $q_2\geq1$ with
$\{q_2\xi\}>1-|I|$, and the sum $q_1+q_2$. The note says that its proof makes no use of continued fractions, and that Slater
{cite:p}`Slater1950` had found, for intervals with the left end point $0$, that there are at most three values, and had described them by
the continued fraction of $\xi$ (pp. 323–324 of {cite}`Florek1951`). Kuipers and Niederreiter credit the result to Slater and Florek, and
list further literature (p. 22 of {cite}`KuipersNiederreiter1974`).

Halton {cite:p}`Halton1965` and Slater {cite:p}`Slater1967` gave further proofs of the three gap theorem (p. 368 of
{cite}`vanRavenstein1988`). In 1976 Chung and Graham proved a conjecture of Graham: the points $n\theta+\alpha_i$ with $1\leq i\leq d$ and
$0\leq n<N_i$ divide the circle into arcs of at most $3d$ different lengths (p. 57 of {cite}`ChungGraham1976`). A short proof was found by
Liang {cite:p}`Liang1979`, as van Ravenstein reports (p. 368 of {cite}`vanRavenstein1988`). We have not seen the papers of Halton, Slater,
and Liang. In 1988 van Ravenstein gave a new proof of the three gap theorem, for irrational numbers and for rational numbers with a
denominator greater than the number of points (p. 361 and Theorem 2.2 of {cite}`vanRavenstein1988`), with the indices in terms of the
continued fraction (Theorem 3.3 of {cite}`vanRavenstein1988`), and showed that each new point divides the oldest one of the longest gaps
(Proposition 4.2 of {cite}`vanRavenstein1988`). This proof is the basis of a formal proof in the system Coq by Mayero, who presents the
argument for irrational $\alpha$ (Section 2 of {cite}`Mayero2000`). The survey of Alessandri and Berthé gives the numbers of arcs of each
length in terms of the continued fraction, for irrational $\alpha$ (Section 3 of {cite}`AlessandriBerthe1998`). In 2017 Marklof and
Strömbergsson deduced the theorem, for every real number $\alpha$, from a property of lattices in the plane
{cite:p}`MarklofStrombergsson2017`.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. The points, the gaps, and the three gap theorem are in the directory
`TauCeti/Dynamics/Rotation/ThreeGap` (by the Tau Ceti contributors): `Basic.lean` contains the theorem, with the numbers of the gaps,
`ContFract.lean` the lengths in terms of the continued fraction, and `Golden.lean` the golden rotation. There the points are given by their
fractional parts, the gaps are defined only for the first points of an orbit and form a multiset of real numbers, and the statements need no
assumption that the first $N$ points are different. The directory `TauCeti/NumberTheory/DiophantineApproximation/ContinuedFractions` (by the
same authors) contains the numerators and denominators of the convergents, the errors, and their recursions. They rest on the continued
fractions of Mathlib, in the files of Kevin Kappelmann in `Mathlib/Algebra/ContinuedFractions`, among them the theorem on finite continued
fractions ({prf:ref}`prop-finite-continued-fractions`), and on the convergents of real numbers in
`Mathlib/NumberTheory/DiophantineApproximation/Basic.lean` (by Michael Geißer and Michael Stoll). The irrationality of the golden ratio is
in `Mathlib/NumberTheory/Real/GoldenRatio.lean` (by Anatole Dedecker, Alexey Soloyev, Junyan Xu, and Kamila Szewczyk). That all gaps of a
finite orbit are equal ({prf:ref}`prop-gaps-of-finite-orbits`), the range of the number $m$ ({prf:ref}`lem-position-between-denominators`),
the division of a longest gap by a new point ({prf:ref}`prop-adding-a-point`), and the quotient of the longest and the shortest gap
({prf:ref}`cor-longest-and-shortest-gaps`) are not stated in these libraries. A private lemma of `ContFract.lean` contains the two
inequalities of {prf:ref}`lem-position-between-denominators`. Of {prf:ref}`prop-number-of-gap-lengths` they contain only that
$\eta^+\neq\eta^-$ for irrational $\alpha$. Of the numbers of points with two lengths for a general irrational number
({prf:ref}`thm-two-gap-lengths`) they contain only the denominators $q_k$ with $k\geq2$, by the formal version of
{prf:ref}`cor-gaps-at-denominators`.
