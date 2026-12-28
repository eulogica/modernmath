(sec-projective-planes)=
# Projective planes

A projective plane consists of points and lines such that any two points lie on exactly one line and any two lines meet in exactly one
point. This page treats, more generally, finite configurations of points and lines in which two points lie together on at most one line.
If any two points lie on a line, then there are at least as many lines as points, and in the case of equality any two lines meet. It
follows that a finite projective plane has an order $n$, that all its lines have $n+1$ points, and that it has $n^2+n+1$ points and as
many lines.

This page contains the following statements.

* {prf:ref}`def-configuration`: configurations of points and lines.
* {prf:ref}`prop-configuration-dual`: duality, and the uniqueness of lines and points.
* {prf:ref}`lem-configuration-injection`: an injective map from the lines to the points.
* {prf:ref}`lem-configuration-count`: the number of the points on a line and the number of the lines through a point.
* {prf:ref}`thm-de-bruijn-erdos-lines`: the De Bruijn–Erdős theorem on points and lines.
* {prf:ref}`cor-lines-in-the-plane`: the lines determined by finitely many points of the plane.
* {prf:ref}`def-projective-plane`: projective planes.
* {prf:ref}`prop-projective-plane-conditions`: equivalent conditions for projective planes.
* {prf:ref}`cor-projective-plane-dual`: the dual of a projective plane.
* {prf:ref}`prop-projective-plane-regular`: all lines have the same number of points.
* {prf:ref}`def-projective-plane-order`: the order of a finite projective plane.
* {prf:ref}`thm-projective-plane-order`: the numbers of points and lines.
* {prf:ref}`prop-projective-plane-design`: projective planes as block designs.
* {prf:ref}`thm-projective-plane-field`: the projective plane over a field.
* {prf:ref}`ex-projective-planes`: planes of order $2$, and configurations with equally many points and lines.

The number of elements of a finite set $A$ is denoted by $|A|$.

(sec-configurations)=
## Configurations of points and lines

:::{prf:definition} Configuration of points and lines
:label: def-configuration

A *configuration* $C=(P,L)$ consists of a set $P$, whose elements are called *points*, a set $L$, whose elements are called
*lines*, and a relation between them. If a point $p$ and a line $\ell$ are related, we say that $p$ *lies on* $\ell$, that
$\ell$ *passes through* $p$, and we write $p\in\ell$. In other words, $C$ is an incidence system whose blocks are the sets of the
points on the lines.

The configuration is *nondegenerate* if

1. for every line there is a point that does not lie on it;
1. for every point there is a line that does not pass through it;
1. there are no points $p\neq q$ and lines $\ell\neq m$ such that $p$ and $q$ both lie on $\ell$ and on $m$.

We say that *any two points are joined* if for all points $p\neq q$ there is a line through $p$ and $q$. We say that *any two
lines meet* if for all lines $\ell\neq m$ there is a point on $\ell$ and $m$.

The number of the lines through a point $p$ is denoted by $r_p$, and the number of the points on a line $\ell$ is denoted by $k_\ell$, if
these numbers are finite. The *dual* $C^*=(L,P)$ of $C$ has the set $L$ of points and the set $P$ of lines, and $\ell$ lies on $p$ in
$C^*$ if $p$ lies on $\ell$ in $C$.
:::

The dual is the dual incidence system of {prf:ref}`def-dual-incidence-system`. In a nondegenerate configuration, different lines can
have the same points only if they have at most one point. The word configuration is also used in a narrower sense, in which all lines have
the same number of points and all points lie on the same number of lines.

:::{prf:proposition} Duality and uniqueness
:label: prop-configuration-dual

Let $C$ be a configuration.

1. If $C$ is nondegenerate, then $C^*$ is nondegenerate.
1. Any two points of $C$ are joined if and only if any two lines of $C^*$ meet. Any two lines of $C$ meet if and only if any two points
   of $C^*$ are joined.
1. Let $C$ be nondegenerate. If any two points are joined, there is exactly one line through any two different points. If any two lines
   meet, there is exactly one point on any two different lines.
:::

:::{prf:proof}
(1) The first two conditions of {prf:ref}`def-configuration` are exchanged when points and lines are exchanged, and the third
condition does not change. (2) is clear. (3) follows from the third condition.
:::

By this proposition, every statement about nondegenerate configurations has a dual statement, in which points and lines are exchanged.

(sec-de-bruijn-erdos-lines)=
## The De Bruijn–Erdős theorem

:::{prf:lemma} An injective map from the lines to the points
:label: lem-configuration-injection

Let $(P,L)$ be a nondegenerate configuration with finite sets $P$ and $L$ and with $|L|\leq|P|$. Then there is an injective map
$f\colon L\to P$ such that $f(\ell)$ does not lie on $\ell$, for every line $\ell$.
:::

:::{prf:proof}
For $\ell\in L$ let $S_\ell$ be the set of the points that do not lie on $\ell$. The map $f$ is a system of distinct representatives of
the family $(S_\ell)_{\ell\in L}$. By {prf:ref}`lem-hall-finite` it exists if $|U_F|\geq|F|$ for all $F\subseteq L$, where
$U_F=\bigcup_{\ell\in F}S_\ell$. The complement $P\setminus U_F$ consists of the points that lie on all lines of $F$.

This is clear for $F=\emptyset$. If $F$ has one element $\ell$, then $U_F=S_\ell$ is not empty, because $\ell$ does not contain all
points. If $F=L$, then $U_F=P$, because no point lies on all lines, and $|P|\geq|L|$. In the remaining case $F$ contains two different
lines, and so at most one point lies on all lines of $F$. Then $|U_F|\geq|P|-1\geq|L|-1\geq|F|$.
:::

:::{prf:lemma} Lines through a point and points on a line
:label: lem-configuration-count

Let $(P,L)$ be a nondegenerate configuration, and let $p$ be a point that does not lie on the line $\ell$.

1. If any two points are joined and only finitely many lines pass through $p$, then $\ell$ has only finitely many points, and
   $k_\ell\leq r_p$.
1. If any two lines meet and $\ell$ has only finitely many points, then only finitely many lines pass through $p$, and
   $r_p\leq k_\ell$.
:::

:::{prf:proof}
(1) For every point $q$ on $\ell$ we have $q\neq p$, and there is a line $m_q$ through $p$ and $q$. If $m_q=m_{q'}$ for two different
points $q$ and $q'$ on $\ell$, then $q$ and $q'$ lie on $\ell$ and on $m_q$, and so $m_q=\ell$. This is impossible, because $p$ lies on
$m_q$ and not on $\ell$. So $q\mapsto m_q$ is an injective map from the set of the points on $\ell$ to the set of the lines through $p$.

(2) This is (1) for the dual configuration, by {prf:ref}`prop-configuration-dual`.
:::

:::{prf:theorem} De Bruijn–Erdős theorem on points and lines
:label: thm-de-bruijn-erdos-lines

Let $(P,L)$ be a nondegenerate configuration with finite sets $P$ and $L$.

1. If any two points are joined, then $|P|\leq|L|$.
1. If any two lines meet, then $|L|\leq|P|$.
1. If any two points are joined and $|P|=|L|$, then there is a bijection $f\colon L\to P$ with $k_\ell=r_{f(\ell)}$ for all
   $\ell\in L$. Moreover, $r_p=k_\ell$ for every point $p$ and every line $\ell$ with $p\notin\ell$, and any two lines meet.
1. If any two lines meet and $|P|=|L|$, then $r_p=k_\ell$ for every point $p$ and every line $\ell$ with $p\notin\ell$, and any two
   points are joined.
:::

:::{prf:proof}
(1) Suppose that $|L|<|P|$. Let $f\colon L\to P$ be a map as in {prf:ref}`lem-configuration-injection`. Then $k_\ell\leq r_{f(\ell)}$ for
every line $\ell$ by {prf:ref}`lem-configuration-count`. With {prf:ref}`prop-incidence-count` we get

$$
\sum_{p\in P}r_p=\sum_{\ell\in L}k_\ell\leq\sum_{\ell\in L}r_{f(\ell)}=\sum_{p\in f(L)}r_p.
$$

So $r_p=0$ for every point $p$ outside $f(L)$, and there is such a point $p$ because $|L|<|P|$. There is a line that does not pass through
$p$, so $|L|\geq1$ and $|P|\geq2$. Then $p$ is joined to another point, and $r_p\geq1$. This is a contradiction.

(2) This is (1) for the dual configuration, by {prf:ref}`prop-configuration-dual`.

(3) The map $f$ of {prf:ref}`lem-configuration-injection` is a bijection now, and so $\sum_\ell k_\ell=\sum_pr_p=\sum_\ell r_{f(\ell)}$.
Since $k_\ell\leq r_{f(\ell)}$ for all $\ell$, we get $k_\ell=r_{f(\ell)}$ for all $\ell$.

Let $N=|P|=|L|$. We compare the sums of $k_\ell$ and of $r_p$ over pairs $(p,\ell)$ of a point and a line. The sums over all pairs are
$N\sum_\ell k_\ell$ and $N\sum_pr_p$, and they are equal. The sums over the pairs with $p\in\ell$ are $\sum_\ell k_\ell^2$ and
$\sum_pr_p^2$, and they are equal because $\sum_pr_p^2=\sum_\ell r_{f(\ell)}^2=\sum_\ell k_\ell^2$. So the sums over the pairs with
$p\notin\ell$ are equal too. For these pairs we have $k_\ell\leq r_p$ by {prf:ref}`lem-configuration-count`, and hence $k_\ell=r_p$.

Let $\ell$ and $m$ be two different lines. Then $|P|=|L|\geq2$, so every point is joined to another point, and $r_p\geq1$ for all points
$p$. There is a point $p\notin\ell$, and $k_\ell=r_p\geq1$. So there is a point $q$ on $\ell$. If $q\in m$, the two lines meet. If
$q\notin m$, the proof of {prf:ref}`lem-configuration-count` gives an injective map from the set of the points on $m$ to the set of the
lines through $q$, which sends a point $s$ to the line through $q$ and $s$. Both sets have the same number of elements, because $k_m=r_q$.
So the map is surjective, and $\ell$ is the line through $q$ and some point $s$ on $m$. Hence $\ell$ and $m$ meet in $s$.

(4) This is (3) for the dual configuration.
:::

So for a finite nondegenerate configuration, any two of the following three conditions imply the third: any two points are joined, any two
lines meet, and $|P|=|L|$.

:::{prf:corollary} Lines determined by points of the plane
:label: cor-lines-in-the-plane

Let $S$ be a finite set of points of the plane $\mathbb{R}^2$ that is not contained in a line. Then there are at least $|S|$ lines that
contain at least two points of $S$.
:::

:::{prf:proof}
Let $L$ be the set of these lines. Then $(S,L)$ is a finite configuration in which any two points are joined. It is nondegenerate: a line
does not contain all points of $S$ by assumption, and there is only one line through two different points. For the second condition, let
$p\in S$. Then $S$ contains a point $q\neq p$ and a point $s$ outside the line through $p$ and $q$. The line through $q$ and $s$ does not
pass through $p$. So $|S|\leq|L|$ by {prf:ref}`thm-de-bruijn-erdos-lines`.
:::

(sec-projective-plane-order)=
## Axioms, duality, and order

:::{prf:definition} Projective plane
:label: def-projective-plane

A *projective plane* is a configuration of points and lines with the following properties.

1. For any two different points there is exactly one line through them.
1. For any two different lines there is exactly one point on them.
1. There are four points such that no line passes through three of them.
:::

The line through two different points $p$ and $q$ is denoted by $pq$. The third property excludes degenerate cases, for example a single
line that contains all points. Other forms of this property are given in the next proposition.

:::{prf:proposition} Equivalent conditions
:label: prop-projective-plane-conditions

Let $C=(P,L)$ be a configuration with the properties (1) and (2) of {prf:ref}`def-projective-plane`. Then the following conditions
are equivalent.

1. $C$ is a projective plane.
1. $C$ is nondegenerate, and there are points $p_1,p_2,p_3$ and lines $\ell_1,\ell_2,\ell_3$ with

   $$
   \begin{array}{llll}
   p_1\notin\ell_2,&p_1\notin\ell_3,&p_2\notin\ell_1,&p_3\notin\ell_1,\\
   p_2\in\ell_2,&p_2\in\ell_3,&p_3\in\ell_2,&p_3\notin\ell_3.
   \end{array}
   $$

1. There are at least two lines, and every line has at least three points.
1. There are at least two points, and for every line there are at least two points that do not lie on it.
:::

:::{prf:proof}
Let us say that four points are in general position if no line passes through three of them.

From (1) to (4). Let $a,b,c,d$ be in general position. A line contains at most two of them, and so at least two of them do not lie on it.

From (1) to (3). Let $a,b,c,d$ be in general position. The lines $ab$ and $ac$ are different. Let $\ell$ be a line. One of the four points
does not lie on $\ell$, say $a\notin\ell$. The lines $ab$, $ac$, and $ad$ are different, and each of them meets $\ell$. The three points
of intersection are different, because two different lines through $a$ have only the point $a$ in common. So $\ell$ has at least three
points.

From (3) to (1). Let $\ell$ and $m$ be different lines, and let $x$ be their common point. Let $a\neq b$ be points on $\ell$ that are
different from $x$, and let $c\neq d$ be points on $m$ that are different from $x$. A line through $a$ and $b$ is equal to $\ell$, and it
contains neither $c$ nor $d$. A line through $c$ and $d$ is equal to $m$, and it contains neither $a$ nor $b$. So the four points are in
general position.

From (4) to (1). Let $x\neq y$ be points, and let $\ell=xy$. There are points $c\neq d$ outside $\ell$. Let $m=cd$. If neither $x$ nor $y$
lies on $m$, then $x,y,c,d$ are in general position. Otherwise exactly one of them lies on $m$, since $m\neq\ell$, and we can assume that
it is $x$. Then $m$ contains the three points $x,c,d$. By assumption there are points $u\neq w$ outside $m$. The line $uw$ has only one
point in common with $m$. So two of the points $x,c,d$ do not lie on $uw$, and these two points form together with $u$ and $w$ four points
in general position.

From (1) to (2). Let $a,b,c,d$ be in general position. A line does not pass through all four points. The lines $ab$, $ac$, and $bc$ have
no common point, because $a$ is the only common point of $ab$ and $ac$ and does not lie on $bc$. So for every point one of these three
lines does not pass through it. The third condition of {prf:ref}`def-configuration` follows from the property (1) of
{prf:ref}`def-projective-plane`. So $C$ is nondegenerate. The points $p_1=d$, $p_2=a$, and $p_3=b$ and the lines $\ell_1=cd$,
$\ell_2=ab$, and $\ell_3=ac$ have the required properties.

From (2) to (1). The lines $\ell_1$, $\ell_2$, and $\ell_3$ are different: $p_2$ lies on $\ell_2$ and $\ell_3$ but not on $\ell_1$, and
$p_3$ lies on $\ell_2$ but not on $\ell_3$. Let $x$ be the common point of $\ell_1$ and $\ell_2$, and let $y$ be the common point of
$\ell_1$ and $\ell_3$. Then $p_2$, $p_3$, and $x$ are different points on $\ell_2$, and $p_2$ and $y$ are different points on $\ell_3$. We
have $x\neq y$, because $p_2$ is the only common point of $\ell_2$ and $\ell_3$. The points $p_1$ and $y$ do not lie on $\ell_2$, and
$p_1\neq y$ because $p_1\notin\ell_3$. The line $m=p_1y$ has only one point in common with $\ell_2$. This point is not $p_2$, because
$p_2,y\in m$ would give $m=\ell_3$, but $p_1\notin\ell_3$. So $m$ does not contain both of $p_3$ and $x$, and it does not contain $p_2$.
If $p_3\notin m$, then $p_1,y,p_2,p_3$ are in general position, because $\ell_2=p_2p_3$ contains neither $p_1$ nor $y$. If $x\notin m$,
then $p_1,y,p_2,x$ are in general position for the same reason.
:::

:::{prf:corollary} Dual of a projective plane
:label: cor-projective-plane-dual

The dual of a projective plane is a projective plane.
:::

:::{prf:proof}
The first two properties of {prf:ref}`def-projective-plane` are exchanged when points and lines are exchanged. Let
$p_1,p_2,p_3,\ell_1,\ell_2,\ell_3$ be as in the second condition of {prf:ref}`prop-projective-plane-conditions`. In the dual,
$\ell_1$, $\ell_2$, and $\ell_3$ are points and $p_1$, $p_2$, and $p_3$ are lines, and we have

$$
\begin{array}{llll}
\ell_1\notin p_2,&\ell_1\notin p_3,&\ell_2\notin p_1,&\ell_3\notin p_1,\\
\ell_2\in p_2,&\ell_2\in p_3,&\ell_3\in p_2,&\ell_3\notin p_3.
\end{array}
$$

These are the same conditions with points and lines exchanged. The dual is nondegenerate by {prf:ref}`prop-configuration-dual`. So
it is a projective plane by {prf:ref}`prop-projective-plane-conditions`.
:::

:::{prf:proposition} Numbers of points and lines
:label: prop-projective-plane-regular

Let $(P,L)$ be a projective plane with finite sets $P$ and $L$. Then $|P|=|L|$. There is a number $N$ such that $r_p=N$ for all points $p$
and $k_\ell=N$ for all lines $\ell$.
:::

:::{prf:proof}
By {prf:ref}`prop-projective-plane-conditions` the configuration is nondegenerate. So $|P|=|L|$ by (1) and (2) of
{prf:ref}`thm-de-bruijn-erdos-lines`, and $r_p=k_\ell$ for $p\notin\ell$ by (3) of the same theorem.

Let $\ell$ and $m$ be different lines. We show that there is a point $x$ outside both lines. Let $a,b,c,d$ be four points such that no
line passes through three of them. If one of them lies neither on $\ell$ nor on $m$, we are done. Otherwise each of the two lines contains
exactly two of them, and we can assume that $a,b\in\ell$ and $c,d\in m$. Let $x$ be the common point of the lines $ac$ and $bd$. If
$x\in\ell$, then $x$ is the common point $a$ of $\ell$ and $ac$ and also the common point $b$ of $\ell$ and $bd$, which is impossible. In
the same way, $x\in m$ gives $x=c$ and $x=d$. So $x$ lies neither on $\ell$ nor on $m$.

Now $k_\ell=r_x=k_m$. So all lines have the same number $N$ of points. For every point $p$ there is a line $\ell$ that does not pass
through $p$, and hence $r_p=k_\ell=N$.
:::

:::{prf:definition} Order of a projective plane
:label: def-projective-plane-order

Let $(P,L)$ be a projective plane with finite sets $P$ and $L$. Its *order* is the number $n$ such that every line has exactly $n+1$
points and exactly $n+1$ lines pass through every point.
:::

:::{prf:theorem} Order and number of points
:label: thm-projective-plane-order

Let $(P,L)$ be a projective plane of order $n$ with finite sets $P$ and $L$. Then $n\geq2$ and

$$
|P|=|L|=n^2+n+1.
$$

The dual of $(P,L)$ has the order $n$ as well.
:::

:::{prf:proof}
Every line has at least three points by {prf:ref}`prop-projective-plane-conditions`, and so $n\geq2$. Let $p$ be a point. Every
other point lies on exactly one of the $n+1$ lines through $p$, and each of these lines contains exactly $n$ points different from $p$. So
$|P|=1+(n+1)n$, and $|L|=|P|$ by {prf:ref}`prop-projective-plane-regular`. The dual is a projective plane by
{prf:ref}`cor-projective-plane-dual`, and each of its lines has $r_p=n+1$ points.
:::

:::{prf:proposition} Projective planes as designs
:label: prop-projective-plane-design

Let $n\geq2$. A configuration with finitely many points and lines is a projective plane of order $n$ if and only if it is, as an incidence
system, a $2$-$(n^2+n+1,n+1,1)$ design.
:::

:::{prf:proof}
A projective plane of order $n$ has $n^2+n+1$ points by {prf:ref}`thm-projective-plane-order`, its lines have $n+1$ points, and any two
different points lie on exactly one line. So it is such a design.

Conversely, let $(P,L)$ be a configuration that is a $2$-$(v,n+1,1)$ design with $v=n^2+n+1$. Let $r$ be the number of the lines through a
point and $b=|L|$. By {prf:ref}`cor-design-parameters` we have $rn=v-1=n(n+1)$ and $b(n+1)=vr$. So $r=n+1$ and $b=v$. A line has
$n+1<v$ points, only $n+1<b$ lines pass through a point, and there is exactly one line through two different points. So the configuration
is nondegenerate, any two points are joined, and $|P|=|L|$. By {prf:ref}`thm-de-bruijn-erdos-lines` any two lines meet, and two
different lines have only one common point because the configuration is nondegenerate. There are at least two lines, and every line has
$n+1\geq3$ points. So $(P,L)$ is a projective plane by {prf:ref}`prop-projective-plane-conditions`, and its order is $n$.
:::

(sec-projective-planes-fields)=
## Planes over fields

:::{prf:theorem} Projective plane over a field
:label: thm-projective-plane-field

Let $K$ be a field, and let $P$ be the set of the one-dimensional linear subspaces of $K^3$. For a nonzero vector $x\in K^3$ let
$[x]\in P$ be the subspace spanned by $x$. Let $L=P$, and let the point $[x]$ lie on the line $[y]$ if

$$
x_1y_1+x_2y_2+x_3y_3=0.
$$

Then $(P,L)$ is a projective plane. If $K$ is finite and has $q$ elements, the order of this plane is $q$.
:::

:::{prf:proof}
Let $x\cdot y=x_1y_1+x_2y_2+x_3y_3$. The condition $x\cdot y=0$ depends only on $[x]$ and $[y]$.

Let $[x]\neq[x']$ be two points. Then $x$ and $x'$ are linearly independent, and so the solutions $y\in K^3$ of the two equations
$x\cdot y=0$ and $x'\cdot y=0$ form a one-dimensional subspace. This is the only line through the two points. Since the relation is
symmetric, there is also exactly one point on two different lines.

Let $e_1,e_2,e_3$ be the standard basis of $K^3$. Any three of the vectors $e_1$, $e_2$, $e_3$, and $e_1+e_2+e_3$ are linearly
independent. If the points $[x]$, $[x']$, and $[x'']$ lie on a line $[y]$, then $x$, $x'$, and $x''$ belong to the two-dimensional
subspace of the vectors $z$ with $z\cdot y=0$, and so they are linearly dependent. Hence no line passes through three of the points
$[e_1]$, $[e_2]$, $[e_3]$, and $[e_1+e_2+e_3]$.

If $K$ has $q$ elements, then the points on $[y]$ are the one-dimensional subspaces of a two-dimensional vector space. Such a space has
$q^2-1$ nonzero vectors, and each one-dimensional subspace contains $q-1$ of them. So $[y]$ has $(q^2-1)/(q-1)=q+1$ points.
:::

The line $[y]$ can be identified with the two-dimensional subspace $\{x\in K^3:x\cdot y=0\}$. In this way the lines of the plane are the
two-dimensional subspaces of $K^3$, and a point lies on a line if it is contained in it. These are the lines of the projective space
$\mathbb{P}(K^3)$ in the sense of {prf:ref}`def-projective-subspace`, by {prf:ref}`prop-orthogonality-and-vector-product`(3).
So for every power $q$ of a prime number there is a projective plane of order $q$.

:::{prf:example} Small planes and equality cases
:label: ex-projective-planes

1. The projective plane over the field with two elements has seven points and seven lines, and every line has three points. The Steiner
   triple system with the blocks $\{i,i+1,i+3\}$ for $i\in\mathbb{Z}/7\mathbb{Z}$ in {prf:ref}`ex-block-designs` is a $2$-$(7,3,1)$
   design, and so it is a projective plane of order $2$ as well, by {prf:ref}`prop-projective-plane-design`. A projective plane of
   order $2$ is called a *Fano plane*.
1. Let $n\geq3$. The points $p_0,p_1,\dots,p_{n-1}$ and the lines $\{p_1,\dots,p_{n-1}\}$ and $\{p_0,p_i\}$ for $1\leq i\leq n-1$ form
   a nondegenerate configuration with $n$ points and $n$ lines in which any two points are joined and any two lines meet. It is not a
   projective plane, because the line $\{p_1,\dots,p_{n-1}\}$ contains all points except one. So equality in (1) of
   {prf:ref}`thm-de-bruijn-erdos-lines` does not imply that the configuration is a projective plane.
:::

% history

The configuration of the seven points and seven lines of a projective plane of order $2$ is named after Fano, because an axiom of Fano
from 1892 excludes it (Chapter 13, Section 6 of {cite}`HandbookCombinatorics1995`). Veblen and Wedderburn constructed projective planes in
which the theorem of Desargues fails {cite:p}`VeblenWedderburn1907`. These planes are not isomorphic to the plane over a field
(Chapter 13, Theorem 2.7 of {cite}`HandbookCombinatorics1995`).

{prf:ref}`def-projective-plane` is the one of the notes of Cameron (Section 2.1 of {cite}`Cameron1991`). Hall used the same three
axioms in 1943, in a paper on the planes in which the theorem of Desargues may fail (Section 2, p. 231 of {cite}`Hall1943`).
The notes of Moorhouse contain a
list of all configurations with the properties (1) and (2), from which {prf:ref}`prop-projective-plane-conditions` can be read off
(Proposition 9.1 of {cite}`Moorhouse2007`). The last condition of this proposition is the form that Bright, Cheung, Stevens, Kotsireas, and
Ganesh use (Section 2 of {cite}`BrightCheungStevensKotsireasGanesh2021`).

De Bruijn and Erdős proved {prf:ref}`thm-de-bruijn-erdos-lines` in 1948. They wrote that Szekeres had proved it too, with a more
complicated proof {cite:p}`DeBruijnErdos1948`. Their theorem also says that in the case of equality the configuration is the one of
{prf:ref}`ex-projective-planes` (2), or that all lines have the same number $k$ of points, all points lie on $k$ lines, and the number
of the points is $k(k-1)+1$. In 1951 Hanani stated that he had found the result in 1938. Conway found a short proof that compares the sums
of $k_\ell$ and $r_p$ over the pairs with $p\notin\ell$ (Chapter 14, Section 2 of {cite}`HandbookCombinatorics1995`). The corollary on the
lines in $\mathbb{R}^2$ also follows from a theorem of Gallai, which had been conjectured by Sylvester: if finitely many points of the
plane do not lie on one line, there is a line through exactly two of them {cite:p}`DeBruijnErdos1948`.

All known finite projective planes have orders that are powers of prime numbers. Bruck and Ryser proved in 1949 that the order $n$ of a
finite projective plane is a sum of two squares if $n$ is congruent to $1$ or $2$ modulo $4$ (Chapter 13,
Theorem 6.6 of {cite}`HandbookCombinatorics1995`). So there is no projective plane of order $6$. This condition does not exclude the order
$10=1^2+3^2$. Lam, Thiel, and Swiercz showed in 1989, with an extensive search by computers, that there is no projective plane of order
$10$. Bright, Cheung, Stevens, Kotsireas, and Ganesh repeated the search in 2021 and produced certificates that can be checked by other
programs. It is a conjecture that the order of a finite projective plane is always a power of a prime number
{cite:p}`BrightCheungStevensKotsireasGanesh2021`.

% formalisation-note

The results on configurations, the theorem of De Bruijn and Erdős, and the numbers of points and lines of a projective plane are
formalised in Mathlib by Thomas Browning in the file `Mathlib/Combinatorics/Configuration.lean`. The proof of
{prf:ref}`thm-de-bruijn-erdos-lines` on this page follows this file. A projective plane is defined there by the second condition of
{prf:ref}`prop-projective-plane-conditions`.
