---
description: "Angles between vectors and at a point, the laws of cosines and sines, the theorem of Pythagoras, the sum of the angles of a triangle, and congruent and similar triangles."
---

(sec-euclidean-triangles)=
# Angles and triangles in Euclidean geometry

In Euclidean geometry the three angles of a triangle add up to two right angles, that is, to
$\pi$, and the laws of cosines and sines relate the angles to the lengths of the sides. This page
proves these theorems and the criteria for two triangles to be congruent or similar. The theorem
of Pythagoras is the law of cosines for a right angle. The theorems hold in a Euclidean space of
any dimension, but every triangle lies in a plane, so a reader can think of the plane throughout.

A triangle is determined up to congruence by its three sides, by two sides and the angle between
them, or by one side and two angles whose position with respect to this side is known
({prf:ref}`thm-triangle-congruence`). The laws of cosines and sines then give the other sides and
angles. The three angles alone determine a triangle only up to similarity
({prf:ref}`thm-triangle-similarity`).

For example, a triangle with sides of lengths $3$, $4$, and $5$ has a right angle, because $3^2+4^2=5^2$
({prf:ref}`thm-pythagoras`). A triangle with sides of lengths $7$, $8$, and $13$ has an obtuse angle $\gamma$ opposite the longest side, and
$\cos\gamma=\frac{7^2+8^2-13^2}{2\cdot7\cdot8}=-\frac12$ by {prf:ref}`thm-law-of-cosines`.

This page contains:

- {prf:ref}`lem-cosine-addition`: the addition formulas, and the cosine on $[0,\pi]$;
- {prf:ref}`def-euclidean-angle` and {prf:ref}`prop-euclidean-angle-properties`: angles between vectors, and angles at a point;
- {prf:ref}`prop-angle-addition`: the triangle inequality for angles;
- {prf:ref}`prop-angles-at-a-point`: supplementary and vertical angles;
- {prf:ref}`thm-law-of-cosines`: the law of cosines;
- {prf:ref}`thm-pythagoras`: the theorem of Pythagoras and its converse;
- {prf:ref}`def-euclidean-triangle`: triangles;
- {prf:ref}`thm-law-of-sines`: the law of sines;
- {prf:ref}`thm-angle-sum-triangle`: the sum of the angles;
- {prf:ref}`thm-isosceles-triangles`: isosceles triangles, and the larger side opposite the larger angle;
- {prf:ref}`thm-right-triangles`: right-angled triangles and their altitude;
- {prf:ref}`thm-triangle-congruence`: congruent triangles;
- {prf:ref}`thm-triangle-similarity`: similar triangles.

Throughout, $E$ is a Euclidean affine space of any dimension, with the space of vectors $V$ and the distance $d$ ({prf:ref}`def-euclidean-space`).
Vectors of $V$ are denoted by $u$, $v$, $w$, and points of $E$ by capital letters.

## Angles

:::{prf:lemma} Addition formulas, and the inverse of the cosine
:label: lem-cosine-addition

1. For $s,t\in\mathbb{R}$ we have $\cos(s+t)=\cos s\cos t-\sin s\sin t$ and $\sin(s+t)=\sin s\cos t+\cos s\sin t$. Moreover $\cos(-t)=\cos t$, $\sin(-t)=-\sin t$, $\cos(\pi-t)=-\cos t$, and
   $\sin(\pi-t)=\sin t$.
1. For $s,t\in\mathbb{R}$ we have $\sin s-\sin t=2\cos\frac{s+t}2\sin\frac{s-t}2$.
1. The cosine is a strictly decreasing bijection from $[0,\pi]$ onto $[-1,1]$, and $\sin t=\sqrt{1-\cos^2t}$ for $t\in[0,\pi]$.

:::

:::{prf:proof}
(1) The first two formulas are the real and the imaginary part of $\exp(i(s+t))=\exp(is)\exp(it)$ ({prf:ref}`thm-exponential-sum`(1)). Since $\exp(-it)\exp(it)=1$ and $|\exp(it)|=1$, the number $\exp(-it)$ is the conjugate
of $\exp(it)$. This gives the next two formulas, and with $\exp(i\pi)=-1$ also $\cos(\pi-t)+i\sin(\pi-t)=-(\cos t-i\sin t)$.

(2) We subtract the formulas for $\sin(x+y)$ and $\sin(x-y)$, where $x=\frac{s+t}2$ and $y=\frac{s-t}2$.

(3) We have $\cos'=-\sin$, and $\sin t>0$ for $0<t<\pi$. So the cosine is strictly decreasing on $[0,\pi]$ by {prf:ref}`thm-derivative-monotone`(2). Since $\cos0=1$ and $\cos\pi=-1$, it takes all values in $[-1,1]$ there by
{prf:ref}`thm-intermediate-value-order`(2). The last formula holds because $\cos^2t+\sin^2t=1$ and $\sin t\ge0$ on $[0,\pi]$.
:::

:::{prf:definition} Angles
:label: def-euclidean-angle

1. Let $u,v\in V$ be nonzero. The number $\frac{\langle u,v\rangle}{\|u\|\,\|v\|}$ lies in $[-1,1]$ by {prf:ref}`prop-cauchy-schwarz`. The *angle* between $u$ and $v$ is the number $\angle(u,v)\in[0,\pi]$ with
   $$
   \cos\angle(u,v)=\frac{\langle u,v\rangle}{\|u\|\,\|v\|},
   $$
   which exists and is unique by {prf:ref}`lem-cosine-addition`(3).
1. Let $O,A,B\in E$ with $A\ne O$ and $B\ne O$. The *angle* at $O$ between $A$ and $B$ is $\angle AOB=\angle(A-O,B-O)$.
1. An angle is *right* if it is $\frac\pi2$, *acute* if it is smaller than $\frac\pi2$, and *obtuse* if it is larger than $\frac\pi2$.

:::

These angles have no sign, and $\angle AOB=\angle BOA$.

:::{prf:proposition} Properties of angles
:label: prop-euclidean-angle-properties

Let $u,v\in V$ be nonzero.

1. We have $\angle(u,v)=\angle(v,u)$ and $\angle(u,-v)=\pi-\angle(u,v)$, and $\angle(su,tv)=\angle(u,v)$ for all real numbers $s,t>0$.
1. We have $\|u\|\,\|v\|\sin\angle(u,v)=\sqrt{\|u\|^2\|v\|^2-\langle u,v\rangle^2}$.
1. The angle $\angle(u,v)$ is $0$ if and only if $v=tu$ with a number $t>0$, it is $\pi$ if and only if $v=tu$ with a number $t<0$, and it is $\frac\pi2$ if and only if $\langle u,v\rangle=0$.
1. Let $f$ be an isometric map from $E$ to a Euclidean affine space. Then $\angle f(A)f(O)f(B)=\angle AOB$ for all points $O$, $A\ne O$, and $B\ne O$ of $E$.

:::

:::{prf:proof}
(1) The quotient in the definition is symmetric, it does not change if $u$ and $v$ are multiplied by positive numbers, and it changes the sign if $v$ is replaced by $-v$. So the claims follow from {prf:ref}`lem-cosine-addition`.

(2) This follows from $\sin t=\sqrt{1-\cos^2t}$ for $t\in[0,\pi]$.

(3) The angle is $0$ or $\pi$ if and only if $|\langle u,v\rangle|=\|u\|\,\|v\|$. By {prf:ref}`prop-cauchy-schwarz` this means that $v=tu$ with $t\in\mathbb{R}$, and then $t\ne0$ and $\cos\angle(u,v)=\frac t{|t|}$. The last claim holds because $\cos\frac\pi2=0$.

(4) By {prf:ref}`prop-euclidean-distance`(2) the inner product $\langle A-O,B-O\rangle$ is determined by distances.
:::

:::{prf:proposition} Triangle inequality for angles
:label: prop-angle-addition

Let $u,v,w\in V$ be nonzero. Then
$$
\angle(u,w)\le\angle(u,v)+\angle(v,w).
$$
Equality holds if and only if $\angle(u,w)=\pi$ or $v=su+tw$ with real numbers $s,t\ge0$.
:::

:::{prf:proof}
By {prf:ref}`prop-euclidean-angle-properties`(1) we may assume that the vectors have the norm $1$. Let $\alpha=\angle(u,v)$ and $\beta=\angle(v,w)$. Then $u=\cos\alpha\,v+a$ and $w=\cos\beta\,v+b$ with vectors
$a$ and $b$ that are orthogonal to $v$ and have the norms $\|a\|=\sin\alpha$ and $\|b\|=\sin\beta$. Hence
$$
\cos\angle(u,w)=\cos\alpha\cos\beta+\langle a,b\rangle\ge\cos\alpha\cos\beta-\sin\alpha\sin\beta=\cos(\alpha+\beta)
$$
by {prf:ref}`prop-cauchy-schwarz`. If $\alpha+\beta\le\pi$, this gives $\angle(u,w)\le\alpha+\beta$, because the cosine is strictly decreasing on $[0,\pi]$. If $\alpha+\beta>\pi$, the inequality is clear.

*Equality implies the condition.* Suppose that $\angle(u,w)=\alpha+\beta<\pi$. Then $\langle a,b\rangle=-\|a\|\,\|b\|$, so
$$
\bigl\|\,\|b\|\,a+\|a\|\,b\,\bigr\|^2=2\|a\|^2\|b\|^2+2\|a\|\,\|b\|\langle a,b\rangle=0,
$$
and therefore $\sin\beta\,u+\sin\alpha\,w=(\sin\beta\cos\alpha+\sin\alpha\cos\beta)v=\sin(\alpha+\beta)\,v$. If $\alpha+\beta>0$, then $\sin(\alpha+\beta)>0$, and $v$ has the required form. If $\alpha+\beta=0$, then $v=u$.

*The condition implies equality.* If $\angle(u,w)=\pi$, then $w=-u$, and $\beta=\pi-\alpha$ by {prf:ref}`prop-euclidean-angle-properties`(1). Now let $v=su+tw$ with $s,t\ge0$. If $s=0$ or $t=0$, then $v=w$ or $v=u$, and the equality is clear. Let $s,t>0$. The part of
$su+tw$ that is orthogonal to $v$ vanishes, so $sa+tb=0$, and $s\cos\alpha+t\cos\beta=1$. In particular $s\sin\alpha=t\sin\beta$ and $\langle a,b\rangle=-\|a\|\,\|b\|$, so $\cos\angle(u,w)=\cos(\alpha+\beta)$. Moreover
$$
t\sin(\alpha+\beta)=t\sin\alpha\cos\beta+s\sin\alpha\cos\alpha=\sin\alpha\ge0,
$$
so $\alpha+\beta\le\pi$ or $\alpha=\beta=\pi$. The second case is impossible, since $s\cos\alpha+t\cos\beta=1$. So $\angle(u,w)=\alpha+\beta$.
:::

:::{prf:proposition} Angles at a point
:label: prop-angles-at-a-point

Let $O\in E$, and let $A,B,C,D\in E$ be different from $O$.

1. We have $\angle AOB=\pi$ if and only if $O$ lies strictly between $A$ and $B$, and $\angle AOB=0$ if and only if $B$ lies on the ray from $O$ through $A$.
1. If $O$ lies strictly between $A$ and $B$, then $\angle AOC+\angle COB=\pi$.
1. If $O$ lies strictly between $A$ and $B$ and strictly between $C$ and $D$, then $\angle AOC=\angle BOD$.
1. If $P\ne O$ lies between $A$ and $B$, then $\angle AOB=\angle AOP+\angle POB$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-euclidean-angle-properties`(3), $\angle AOB=\pi$ means that $B-O=-s(A-O)$ with $s>0$, and this is equivalent to $O=A+\frac1{1+s}(B-A)$. Here $\frac1{1+s}$ takes all values strictly between $0$ and $1$. The second claim follows from the same proposition.

(2) We have $B-O=-s(A-O)$ with $s>0$, so $\angle COB=\pi-\angle COA$ by {prf:ref}`prop-euclidean-angle-properties`(1).

(3) By (2), both angles are $\pi-\angle COB$.

(4) If $P=(1-t)A+tB$ with $0\le t\le1$, then $P-O=(1-t)(A-O)+t(B-O)$, and {prf:ref}`prop-angle-addition` applies.
:::

## The laws of cosines and sines

:::{prf:theorem} Law of cosines
:label: thm-law-of-cosines

Let $A,B,C\in E$ with $A\ne C$ and $B\ne C$. Then
$$
d(A,B)^2=d(A,C)^2+d(B,C)^2-2\,d(A,C)\,d(B,C)\cos\angle ACB.
$$
:::

:::{prf:proof}
By {prf:ref}`prop-euclidean-distance`(2) and the definition of the angle, both $d(A,C)^2+d(B,C)^2-d(A,B)^2$ and $2\,d(A,C)\,d(B,C)\cos\angle ACB$ are equal to $2\langle A-C,B-C\rangle$.
:::

So for given distances $d(A,C)$ and $d(B,C)$ the distance of $A$ and $B$ increases strictly with the angle at $C$, from $|d(A,C)-d(B,C)|$ for the angle $0$ to $d(A,C)+d(B,C)$ for the angle $\pi$.

:::{prf:theorem} Theorem of Pythagoras
:label: thm-pythagoras

Let $A,B,C\in E$ with $A\ne C$ and $B\ne C$.

1. The angle $\angle ACB$ is right if and only if $d(A,B)^2=d(A,C)^2+d(B,C)^2$.
1. It is acute if and only if $d(A,B)^2<d(A,C)^2+d(B,C)^2$, and it is obtuse if and only if $d(A,B)^2>d(A,C)^2+d(B,C)^2$.

:::

:::{prf:proof}
On $[0,\pi]$ the cosine is strictly decreasing with $\cos\frac\pi2=0$. So the claims follow from {prf:ref}`thm-law-of-cosines`.
:::

:::{prf:definition} Triangle
:label: def-euclidean-triangle

A *triangle* $ABC$ in $E$ consists of three points $A,B,C\in E$ that are not collinear, its *vertices*. Its *sides* have the lengths $a=d(B,C)$, $b=d(C,A)$, and $c=d(A,B)$, and its *angles* are
$\alpha=\angle CAB$, $\beta=\angle ABC$, and $\gamma=\angle BCA$. So the side of length $a$ is opposite the angle $\alpha$. The triangle is *isosceles* if two of its sides have the same length, and *equilateral* if all three have the same length. It is *right-angled* at $C$ if
$\gamma=\frac\pi2$, and then the side of length $c$ is its *hypotenuse*.
:::

Three distinct points are collinear if and only if the angle between two of them at the third one is $0$ or $\pi$ ({prf:ref}`prop-euclidean-angle-properties`(3)). So the angles of a triangle lie strictly between $0$ and $\pi$.

:::{prf:theorem} Law of sines
:label: thm-law-of-sines

Let $ABC$ be a triangle with the sides $a,b,c$ and the angles $\alpha,\beta,\gamma$. Then
$$
\frac{\sin\alpha}a=\frac{\sin\beta}b=\frac{\sin\gamma}c.
$$
:::

:::{prf:proof}
For $u,v\in V$ let $G(u,v)=\|u\|^2\|v\|^2-\langle u,v\rangle^2$. We have $G(u,v)=G(v,u)=G(-u,v)$, and
$$
G(u,v-u)=\|u\|^2\bigl(\|v\|^2-2\langle u,v\rangle+\|u\|^2\bigr)-\bigl(\langle u,v\rangle-\|u\|^2\bigr)^2=G(u,v).
$$
Hence $G(B-A,C-A)=G(B-A,C-B)=G(A-B,C-B)$, and in the same way this number is equal to $G(A-C,B-C)$. By {prf:ref}`prop-euclidean-angle-properties`(2) the square root of this number is $bc\sin\alpha=ca\sin\beta=ab\sin\gamma$. We divide by $abc$.
:::

The common value is $\frac1{2r}$, where $r$ is the radius of the circle through the vertices ({prf:ref}`cor-circumradius`).

## Sides and angles of a triangle

:::{prf:theorem} Sum of the angles of a triangle
:label: thm-angle-sum-triangle

Let $A,B,C$ be three distinct points of $E$, for instance the vertices of a triangle.

1. We have $\angle CAB+\angle ABC+\angle BCA=\pi$.
1. If $C$ lies strictly between $B$ and $D\in E$, then the exterior angle $\angle ACD$ is equal to $\angle CAB+\angle ABC$.

:::

:::{prf:proof}
(1) Since $A-B=(C-B)+(A-C)$, {prf:ref}`prop-angle-addition` gives
$$
\angle(C-B,A-B)+\angle(A-B,A-C)=\angle(C-B,A-C).
$$
The first angle is $\angle ABC$. By {prf:ref}`prop-euclidean-angle-properties`(1) the second one is $\angle(B-A,C-A)=\angle CAB$, and the one on the right is $\pi-\angle(B-C,A-C)=\pi-\angle BCA$.

(2) By {prf:ref}`prop-angles-at-a-point`(2) we have $\angle BCA+\angle ACD=\pi$.
:::

:::{prf:theorem} Isosceles triangles, and larger sides opposite larger angles
:label: thm-isosceles-triangles

Let $ABC$ be a triangle with the sides $a,b,c$ and the angles $\alpha,\beta,\gamma$.

1. We have $b=c$ if and only if $\beta=\gamma$.
1. We have $b<c$ if and only if $\beta<\gamma$.
1. The triangle is equilateral if and only if $\alpha=\beta=\gamma$, and then the three angles are $\frac\pi3$.

:::

:::{prf:proof}
By {prf:ref}`thm-law-of-sines` there is a number $k>0$ with $b=k\sin\beta$ and $c=k\sin\gamma$. So {prf:ref}`lem-cosine-addition`(2) gives
$$
c-b=2k\cos\frac{\beta+\gamma}2\,\sin\frac{\gamma-\beta}2.
$$
By {prf:ref}`thm-angle-sum-triangle` we have $0<\beta+\gamma<\pi$, so the cosine in this formula is positive, and $\frac{\gamma-\beta}2$ lies strictly between $-\frac\pi2$ and $\frac\pi2$. Hence $c-b$ is positive, zero, or negative according as $\gamma-\beta$ is. This proves (1) and (2), and (3) follows from (1) and {prf:ref}`thm-angle-sum-triangle`.
:::

For an equilateral triangle {prf:ref}`thm-law-of-cosines` gives $2a^2\cos\frac\pi3=a^2$, so $\cos\frac\pi3=\frac12$.

:::{prf:theorem} Right-angled triangles
:label: thm-right-triangles

Let $ABC$ be a triangle with a right angle at $C$, with the sides $a,b,c$ and the angles $\alpha$ and $\beta$ at $A$ and $B$.

1. We have $\alpha+\beta=\frac\pi2$, $\cos\alpha=\sin\beta=\frac bc$, and $\sin\alpha=\cos\beta=\frac ac$.
1. The foot $D$ of the perpendicular from $C$ to the line through $A$ and $B$ lies strictly between $A$ and $B$, and
   $$
   b^2=c\,d(A,D),\qquad a^2=c\,d(D,B),\qquad d(C,D)^2=d(A,D)\,d(D,B).
   $$

:::

:::{prf:proof}
(1) The first claim is {prf:ref}`thm-angle-sum-triangle`(1). By {prf:ref}`thm-pythagoras` we have $c^2=a^2+b^2$, so {prf:ref}`thm-law-of-cosines` for the angle at $A$ gives $2bc\cos\alpha=b^2+c^2-a^2=2b^2$. Hence $\cos\alpha=\frac bc$ and
$\sin\alpha=\sqrt{1-\frac{b^2}{c^2}}=\frac ac$. The formulas for $\beta$ follow by exchanging $A$ and $B$.

(2) We have $D=A+t(B-A)$ with a number $t$ such that $C-D$ is orthogonal to $B-A$. So $tc^2=\langle C-A,B-A\rangle=bc\cos\alpha=b^2$, and $t=\frac{b^2}{c^2}$ lies strictly between $0$ and $1$. Hence $d(A,D)=\frac{b^2}c$ and $d(D,B)=c-\frac{b^2}c=\frac{a^2}c$. Finally
$d(C,D)^2=b^2-d(A,D)^2=\frac{b^2(c^2-b^2)}{c^2}=\frac{a^2b^2}{c^2}$ by {prf:ref}`prop-foot-of-perpendicular`(2).
:::

:::{prf:theorem} Congruent triangles
:label: thm-triangle-congruence

Let $ABC$ and $A'B'C'$ be triangles in Euclidean affine spaces, with the sides $a,b,c$ and $a',b',c'$ and the angles $\alpha,\beta,\gamma$ and $\alpha',\beta',\gamma'$. The following are equivalent:

1. the triangles are congruent, that is, $a=a'$, $b=b'$, and $c=c'$;
1. $b=b'$, $c=c'$, and $\alpha=\alpha'$;
1. $c=c'$, $\alpha=\alpha'$, and $\beta=\beta'$;
1. $a=a'$, $\alpha=\alpha'$, and $\beta=\beta'$.

If these conditions hold, then also $\gamma=\gamma'$.
:::

:::{prf:proof}
If (1) holds, then the cosines of the corresponding angles are equal by {prf:ref}`thm-law-of-cosines`, and so are the angles. Hence (1) implies (2), (3), (4), and the last claim. If (2) holds, then $a=a'$ by the same theorem. If (3) or (4) holds, then $\gamma=\gamma'$ by
{prf:ref}`thm-angle-sum-triangle`, and one side agrees with the corresponding side. By {prf:ref}`thm-law-of-sines` the other sides are determined by this side and the angles.
:::

If the two triangles lie in one Euclidean affine space of finite dimension, they are congruent if and only if there is an isometry of this space that maps $A$ to $A'$, $B$ to $B'$, and $C$ to $C'$ ({prf:ref}`thm-congruent-families`).

:::{prf:theorem} Similar triangles
:label: thm-triangle-similarity

Let $ABC$ and $A'B'C'$ be triangles in Euclidean affine spaces, with the sides $a,b,c$ and $a',b',c'$ and the angles $\alpha,\beta,\gamma$ and $\alpha',\beta',\gamma'$. The following are equivalent:

1. the triangles are similar, that is, $\frac a{a'}=\frac b{b'}=\frac c{c'}$;
1. $\alpha=\alpha'$ and $\beta=\beta'$;
1. $\frac b{b'}=\frac c{c'}$ and $\alpha=\alpha'$.

If these conditions hold, then also $\gamma=\gamma'$.
:::

:::{prf:proof}
Let (1) hold. By {prf:ref}`thm-law-of-cosines` the cosines of the angles depend only on the ratios of the sides, so the corresponding angles are equal. This gives (2), (3), and the last claim. If (2) holds, then $\gamma=\gamma'$ by {prf:ref}`thm-angle-sum-triangle`, and {prf:ref}`thm-law-of-sines`
gives $a:b:c=\sin\alpha:\sin\beta:\sin\gamma=a':b':c'$. If (3) holds with $b=rb'$ and $c=rc'$, then $a^2=r^2a'^2$ by {prf:ref}`thm-law-of-cosines`, so (1) holds.
:::

% history

Most of the theorems of this page are in Euclid's *Elements*, where they are proved in the plane,
by congruent and similar triangles and by the comparison of areas. Book I contains the three
criteria of congruence (Book I, Propositions 4, 8, and 26 of {cite}`EuclidFitzpatrick2008`), the
supplementary and the vertical angles (Book I, Propositions 13 and 15 of
{cite}`EuclidFitzpatrick2008`), the theorem on isosceles triangles and its converse (Book I,
Propositions 5 and 6 of {cite}`EuclidFitzpatrick2008`), the comparison of the sides with the
opposite angles (Book I, Propositions 18 and 19 of {cite}`EuclidFitzpatrick2008`), and the sum of
the angles, which is derived from the theory of parallels (Book I, Proposition 32, p. 34 of
{cite}`EuclidFitzpatrick2008`). The Book ends with the theorem of Pythagoras, as an equation
between the areas of squares, and with its converse (Book I, Propositions 47 and 48, pp. 46–48 of
{cite}`EuclidFitzpatrick2008`).

The law of cosines is in Book II in the form of two theorems, for an obtuse and for an acute
angle. They express the difference between the square on one side and the squares on the other two
sides as twice the area of a rectangle (Book II, Propositions 12 and 13, pp. 64–65 of
{cite}`EuclidFitzpatrick2008`). The similarity of triangles is treated in Book VI, with the
division of a right-angled triangle by its altitude into two triangles that are similar to it
(Book VI, Propositions 4 to 6 and 8 of {cite}`EuclidFitzpatrick2008`).

In Petrunin's book the theorem of Pythagoras is proved by means of this division, and the author
notes that the idea of the proof appears in Book X of the *Elements*. The angles in Petrunin's
book have a sign, and the sum of the angles of a triangle is computed modulo $2\pi$ (Theorems 6.6
and 7.13 of {cite}`Petrunin2025`). Bridson and Haefliger define angles in arbitrary metric spaces
by comparison with Euclidean triangles, for which they use the law of cosines (Chapter I.1, nos.
1.10 to 1.12 of {cite}`BridsonHaefliger1999`).

On this page the law of sines is proved by a computation with inner products. Its history is not
treated here.

% formalisation-note

The theorems of this page are formalised in Mathlib. The version of {prf:ref}`thm-right-triangles`(2) there has the additional hypothesis that the foot $D$ lies strictly between $A$ and $B$. The angle between two vectors and the angle at a point are in the files `Basic.lean` and `Affine.lean` (both by Joseph Myers and Manuel Candales), and right-angled triangles are in the file `RightAngle.lean` (Joseph Myers and Daniel Liao),
all in the folder `Mathlib/Geometry/Euclidean/Angle/Unoriented`. The file `TriangleInequality.lean` of the same folder (Ilmārs Cīrulis, Alex Meiburg, and Jovan Gerbscheid) contains the triangle inequality for angles. The laws of cosines and sines, the sum of the angles, and isosceles triangles are in the file
`Triangle.lean` (Joseph Myers and Manuel Candales), and the criteria of congruence and similarity are in `Congruence.lean` (Jovan Gerbscheid and Chu Zheng) and `Similarity.lean` (Chu Zheng), all in the folder `Mathlib/Geometry/Euclidean`. In Mathlib the angle between a
vector and the zero vector is defined as $\frac\pi2$.
