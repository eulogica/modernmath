---
description: "The Schwarz lemma and the Schwarz–Pick lemma with their cases of equality, the automorphisms of the unit disc, and the pseudo-hyperbolic distance."
---

(sec-schwarz-lemma)=
# The Schwarz lemma

A holomorphic map of the unit disc into itself that fixes $0$ does not increase the
absolute value of any point, and if it preserves the absolute value of a single point
other than $0$, it is a rotation. This is the Schwarz lemma
({prf:ref}`thm-schwarz-lemma`). In its invariant form, the Schwarz–Pick lemma
({prf:ref}`thm-schwarz-pick`), no point has to be fixed: every holomorphic map of the
disc into itself shrinks the pseudo-hyperbolic distance
$$
p(z,w)=\left|\frac{z-w}{1-\bar wz}\right|
$$
or preserves it.

For example, $f(z)=z^2$ takes $0.9$ and $0.8$ to $0.81$ and $0.64$. The Euclidean distance
grows from $0.1$ to $0.17$, but the pseudo-hyperbolic distance shrinks from about $0.357$
to about $0.353$.

This page contains:

- {prf:ref}`thm-schwarz-lemma`: the Schwarz lemma, with the case of equality;
- {prf:ref}`cor-schwarz-lemma-discs`: the same for discs of any centre and radius;
- {prf:ref}`cor-schwarz-lemma-not-injective`: a strict inequality for maps that are not injective;
- {prf:ref}`def-disc-automorphism` and {prf:ref}`prop-disc-moebius`: the
  automorphisms $\varphi_a(z)=(z-a)/(1-\bar az)$ of the disc;
- {prf:ref}`thm-disc-automorphisms`: the group of all automorphisms of the disc;
- {prf:ref}`def-pseudo-hyperbolic-distance` and
  {prf:ref}`prop-pseudo-hyperbolic-distance`: the pseudo-hyperbolic distance;
- {prf:ref}`thm-schwarz-pick`: the Schwarz–Pick lemma, for the distance of two
  points and for the derivative;
- {prf:ref}`thm-schwarz-pick-equality`: the case of equality;
- {prf:ref}`cor-disc-fixed-points`: a map with two fixed points is the identity;
- {prf:ref}`cor-bounded-function-growth`: bounds for $|f(z)|$ in terms of $|f(0)|$
  and $|z|$;
- {prf:ref}`ex-schwarz-pick`: the square function, a sharp bound, and Liouville's
  theorem.

The pseudo-hyperbolic distance is a function of the hyperbolic distance of the disc, which
is treated on [](#sec-poincare-disc). There the Schwarz–Pick lemma says that
holomorphic maps do not increase the hyperbolic distance.

Throughout, $\mathbb{D}=\{z\in\mathbb{C}:|z|<1\}$ is the open unit disc. Holomorphic
functions are those of {prf:ref}`def-holomorphic-function`.

:::{prf:theorem} Schwarz lemma
:label: thm-schwarz-lemma

Let $f\colon\mathbb{D}\to\mathbb{C}$ be holomorphic with $f(0)=0$ and $|f(z)|\le1$ for all
$z\in\mathbb{D}$.

1. We have $|f(z)|\le|z|$ for all $z\in\mathbb{D}$, and $|f'(0)|\le1$.
1. If $|f(z)|=|z|$ for some $z\in\mathbb{D}$ with $z\ne0$, or if $|f'(0)|=1$, then there
   is $u\in\mathbb{C}$ with $|u|=1$ and $f(z)=uz$ for all $z\in\mathbb{D}$.
:::

:::{prf:proof}
Let $g(z)=f(z)/z$ for $z\in\mathbb{D}$ with $z\ne0$, and $g(0)=f'(0)$. Since $f(0)=0$, the
function $g$ is holomorphic on $\mathbb{D}$ by
{prf:ref}`cor-difference-quotient-holomorphic`. Let $0<r<1$. By the maximum modulus
principle for bounded sets ({prf:ref}`cor-maximum-modulus-boundary`(1)), the maximum of $|g|$ on the closed
disc of radius $r$ is attained on its boundary, where
$|g(z)|=|f(z)|/r\le1/r$. So $|g(z)|\le1/r$ for $|z|\le r$. For $r\to1$ we obtain
$|g(z)|\le1$ for all $z\in\mathbb{D}$. This is (1). Under the hypothesis of (2) there is a
point of $\mathbb{D}$ at which $|g|$ is $1$, its maximum. Since
$\mathbb{D}$ is connected, $g$ is a constant $u$ with $|u|=1$ by {prf:ref}`thm-maximum-modulus`(3).
:::

:::{prf:corollary} Schwarz lemma for discs of any radius
:label: cor-schwarz-lemma-discs

Let $c\in\mathbb{C}$, let $R_1$ and $R_2$ be positive real numbers, and let $f$ be a
holomorphic function on the disc $B=\{z\in\mathbb{C}:|z-c|<R_1\}$ with $|f(z)-f(c)|\le R_2$ for
all $z\in B$. Then
$$
|f(z)-f(c)|\le\frac{R_2}{R_1}|z-c|\quad\text{for all }z\in B,\qquad
|f'(c)|\le\frac{R_2}{R_1}.
$$
:::

:::{prf:proof}
{prf:ref}`thm-schwarz-lemma` applies to $g(\zeta)=(f(c+R_1\zeta)-f(c))/R_2$ for
$\zeta\in\mathbb{D}$. Its first part gives the two inequalities, since $g'(0)=R_1f'(c)/R_2$.
:::

:::{prf:corollary} Derivative of a map that is not injective
:label: cor-schwarz-lemma-not-injective

Let $c$, $R_1$, $R_2$, $B$, and $f$ be as in {prf:ref}`cor-schwarz-lemma-discs`. If $f$ is not
injective on $B$, then $|f'(c)|<R_2/R_1$.
:::

:::{prf:proof}
By {prf:ref}`cor-schwarz-lemma-discs`, $|f'(c)|\le R_2/R_1$. Suppose that $|f'(c)|=R_2/R_1$. Then the
function $g(\zeta)=(f(c+R_1\zeta)-f(c))/R_2$ on $\mathbb{D}$ has $|g'(0)|=1$. So $g(\zeta)=u\zeta$ with $|u|=1$ by
{prf:ref}`thm-schwarz-lemma`(2), and $f$ is injective.
:::

:::{prf:definition} Automorphisms of the disc
:label: def-disc-automorphism

An *automorphism* of $\mathbb{D}$ is a bijective holomorphic map
$f\colon\mathbb{D}\to\mathbb{D}$ whose inverse is holomorphic. For $a\in\mathbb{D}$ let
$$
\varphi_a(z)=\frac{z-a}{1-\bar az}.
$$
:::

It is a fact of complex analysis that the inverse of a bijective holomorphic map is always
holomorphic. The proofs below do not use it.

:::{prf:proposition} The automorphisms $\varphi_a$
:label: prop-disc-moebius

Let $a\in\mathbb{D}$.

1. If $z\in\mathbb{C}$, then
   $$
   |1-\bar az|^2-|z-a|^2=(1-|a|^2)(1-|z|^2).
   $$
   If $|z|\le1$, then $1-\bar az\ne0$.
1. The map $\varphi_a$ is an automorphism of $\mathbb{D}$ with inverse $\varphi_{-a}$, and
   $\varphi_a(a)=0$ and $\varphi_a(0)=-a$.
1. If $z\in\mathbb{D}$, then
   $$
   \varphi_a'(z)=\frac{1-|a|^2}{(1-\bar az)^2},\qquad
   \frac{|\varphi_a'(z)|}{1-|\varphi_a(z)|^2}=\frac1{1-|z|^2}.
   $$
:::

:::{prf:proof}
(1) We have $|1-\bar az|^2=1-2\operatorname{Re}(\bar az)+|a|^2|z|^2$ and
$|z-a|^2=|z|^2-2\operatorname{Re}(\bar az)+|a|^2$. The difference is
$1-|z|^2-|a|^2+|a|^2|z|^2$, which is the right-hand side. If $|z|\le1$, then
$|1-\bar az|\ge1-|a|>0$.

(2) By (1), $|\varphi_a(z)|<1$ for $z\in\mathbb{D}$, and $\varphi_a$ is holomorphic. Let
$z,y\in\mathbb{D}$. The equation $y=\varphi_a(z)$ says that $y(1-\bar az)=z-a$, that is,
$z(1+\bar ay)=y+a$, and this is the equation $z=\varphi_{-a}(y)$. So $\varphi_a$ is bijective, and
its inverse $\varphi_{-a}$ is holomorphic. The two values are clear.

(3) The quotient rule ({prf:ref}`prop-holomorphic-rules`(2)) gives
$$
\varphi_a'(z)=\frac{(1-\bar az)+\bar a(z-a)}{(1-\bar az)^2}=\frac{1-|a|^2}{(1-\bar az)^2}.
$$
By (1), $1-|\varphi_a(z)|^2=(1-|a|^2)(1-|z|^2)/|1-\bar az|^2$, and the second formula follows.
:::

By (1), $|\varphi_a(z)|=1$ if $|z|=1$. So the formula for $\varphi_a$ also maps the unit circle to
itself.

:::{prf:theorem} Automorphism group of the disc
:label: thm-disc-automorphisms

1. The automorphisms of $\mathbb{D}$ are the maps
   $$
   z\mapsto u\varphi_a(z)=u\,\frac{z-a}{1-\bar az}
   $$
   with $a\in\mathbb{D}$ and $u\in\mathbb{C}$, $|u|=1$. The numbers $a$ and $u$ are determined by the
   automorphism.
1. The automorphisms that fix $0$ are the rotations $z\mapsto uz$ with $|u|=1$.
1. The automorphisms form a group under composition. For all $z,w\in\mathbb{D}$ there is an
   automorphism $f$ with $f(z)=w$.
:::

:::{prf:proof}
(2) Rotations are automorphisms. Conversely let $f$ be an automorphism with $f(0)=0$.
{prf:ref}`thm-schwarz-lemma`(1), for $f$ and for its inverse, gives $|f(z)|\le|z|$ and
$|z|\le|f(z)|$ for all $z\in\mathbb{D}$. So $f$ is a rotation by
{prf:ref}`thm-schwarz-lemma`(2).

(1) The maps $u\varphi_a$ are automorphisms by {prf:ref}`prop-disc-moebius`(2). Let $f$ be an
automorphism, and let $a$ be the point with $f(a)=0$. The automorphism $h=f\circ\varphi_{-a}$ satisfies
$h(0)=f(a)=0$. By (2) there is $u$ with $|u|=1$ and $h(z)=uz$, so $f=h\circ\varphi_a=u\varphi_a$. The
number $a$ is determined by $f(a)=0$, and then $u$ by $u=(1-|a|^2)f'(a)$, according to
{prf:ref}`prop-disc-moebius`(3).

(3) Compositions and inverses of automorphisms are automorphisms. The automorphism
$\varphi_{-w}\circ\varphi_z$ takes $z$ to $0$ and then to $w$.
:::

:::{prf:definition} Pseudo-hyperbolic distance
:label: def-pseudo-hyperbolic-distance

The *pseudo-hyperbolic distance* of $z,w\in\mathbb{D}$ is the real number
$$
p(z,w)=|\varphi_w(z)|=\left|\frac{z-w}{1-\bar wz}\right|.
$$
:::

:::{prf:proposition} Properties of the pseudo-hyperbolic distance
:label: prop-pseudo-hyperbolic-distance

Let $z,w,v\in\mathbb{D}$.

1. We have $0\le p(z,w)<1$ and $p(z,w)=p(w,z)$, and $p(z,w)=0$ if and only if $z=w$. Moreover,
   $$
   1-p(z,w)^2=\frac{(1-|z|^2)(1-|w|^2)}{|1-\bar wz|^2}.
   $$
1. If $f$ is an automorphism of $\mathbb{D}$, then $p(f(z),f(w))=p(z,w)$.
1. We have
   $$
   \frac{|p(z,v)-p(v,w)|}{1-p(z,v)\,p(v,w)}\le p(z,w)\le\frac{p(z,v)+p(v,w)}{1+p(z,v)\,p(v,w)}.
   $$
   In particular $p(z,w)\le p(z,v)+p(v,w)$, and $p$ is a distance on $\mathbb{D}$.
:::

:::{prf:proof}
(1) The formula is {prf:ref}`prop-disc-moebius`(1) for $a=w$, divided by $|1-\bar wz|^2$. It
shows that $p(z,w)<1$. The symmetry follows from $|1-\bar wz|=|1-\bar zw|$.

(2) By {prf:ref}`thm-disc-automorphisms`(1) we may assume that $f=\varphi_a$ with $a\in\mathbb{D}$, since
a factor $u$ with $|u|=1$ does not change $p$. By multiplying out, we find
$$
\varphi_a(z)-\varphi_a(w)=\frac{(1-|a|^2)(z-w)}{(1-\bar az)(1-\bar aw)},\quad
1-\overline{\varphi_a(w)}\,\varphi_a(z)=\frac{(1-|a|^2)(1-\bar wz)}{(1-\bar az)(1-a\bar w)}.
$$
The two denominators have the same absolute value, so the quotient has the absolute value $p(z,w)$.

(3) By (2) and {prf:ref}`thm-disc-automorphisms`(3) we may assume that $v=0$. Let $s=|z|=p(z,v)$ and
$t=|w|=p(v,w)$. Then $1-st\le|1-\bar wz|\le1+st$, and
$$
(1-s^2)(1-t^2)=(1+st)^2-(s+t)^2=(1-st)^2-(s-t)^2.
$$
So the formula in (1) gives
$$
1-\left(\frac{s+t}{1+st}\right)^2\le1-p(z,w)^2\le1-\left(\frac{s-t}{1-st}\right)^2,
$$
and the claim follows.
:::

:::{prf:theorem} Schwarz–Pick lemma
:label: thm-schwarz-pick

Let $f\colon\mathbb{D}\to\mathbb{D}$ be holomorphic.

1. For all $z,w\in\mathbb{D}$ we have $p(f(z),f(w))\le p(z,w)$; that is,
   $$
   \left|\frac{f(z)-f(w)}{1-\overline{f(w)}f(z)}\right|\le\left|\frac{z-w}{1-\bar wz}\right|.
   $$
1. For all $z\in\mathbb{D}$ we have
   $$
   \frac{|f'(z)|}{1-|f(z)|^2}\le\frac1{1-|z|^2}.
   $$
:::

:::{prf:proof}
Let $w\in\mathbb{D}$ and $b=f(w)$. The map $g=\varphi_b\circ f\circ\varphi_{-w}$ of $\mathbb{D}$ to itself is
holomorphic, and $g(0)=\varphi_b(b)=0$. By {prf:ref}`thm-schwarz-lemma`(1),
$$
|\varphi_b(f(z))|=|g(\varphi_w(z))|\le|\varphi_w(z)|
$$
for all $z\in\mathbb{D}$. This is (1). By the chain rule
({prf:ref}`prop-holomorphic-rules`(3)) and {prf:ref}`prop-disc-moebius`(3),
$$
g'(0)=\varphi_b'(b)\,f'(w)\,\varphi_{-w}'(0)=\frac{1-|w|^2}{1-|b|^2}\,f'(w).
$$
Since $|g'(0)|\le1$, the inequality in (2) holds at the point $w$.
:::

:::{prf:theorem} Equality in the Schwarz–Pick lemma
:label: thm-schwarz-pick-equality

For a holomorphic map $f\colon\mathbb{D}\to\mathbb{D}$ the following are equivalent.

1. The map $f$ is an automorphism of $\mathbb{D}$.
1. We have $p(f(z),f(w))=p(z,w)$ for all $z,w\in\mathbb{D}$.
1. We have $p(f(z),f(w))=p(z,w)$ for some $z,w\in\mathbb{D}$ with $z\ne w$.
1. We have $|f'(z)|/(1-|f(z)|^2)=1/(1-|z|^2)$ for all $z\in\mathbb{D}$.
1. We have $|f'(z)|/(1-|f(z)|^2)=1/(1-|z|^2)$ for some $z\in\mathbb{D}$.
:::

:::{prf:proof}
{prf:ref}`prop-pseudo-hyperbolic-distance`(2) shows that (1) implies (2). By
{prf:ref}`thm-disc-automorphisms`(1) and {prf:ref}`prop-disc-moebius`(3), (1) implies (4). Clearly
(2) implies (3), and (4) implies (5).

Assume (3), or assume (5) and call the point $w$. Let $b=f(w)$ and
$g=\varphi_b\circ f\circ\varphi_{-w}$. Then $g$ is a holomorphic map of $\mathbb{D}$ to itself with $g(0)=0$. In
the first case $|g(\zeta)|=|\zeta|$ for the point $\zeta=\varphi_w(z)$, which is not $0$. In the second case
$|g'(0)|=1$, since $g'(0)=f'(w)(1-|w|^2)/(1-|b|^2)$ by the chain rule and
{prf:ref}`prop-disc-moebius`(3). In both cases $g$ is a rotation by
{prf:ref}`thm-schwarz-lemma`(2). So $f=\varphi_{-b}\circ g\circ\varphi_w$ is a composition of
automorphisms.
:::

:::{prf:corollary} Fixed points
:label: cor-disc-fixed-points

A holomorphic map $f\colon\mathbb{D}\to\mathbb{D}$ with two distinct fixed points is the identity map.
:::

:::{prf:proof}
Let $f(z)=z$ and $f(w)=w$ with $z\ne w$. Then $p(f(z),f(w))=p(z,w)$, so $f$ is an automorphism by
{prf:ref}`thm-schwarz-pick-equality`. The automorphism $h=\varphi_z\circ f\circ\varphi_{-z}$ fixes $0$, so it
is a rotation $h(\zeta)=u\zeta$ by {prf:ref}`thm-disc-automorphisms`(2). It also fixes the point
$\varphi_z(w)\ne0$, so $u=1$, and $f$ is the identity map.
:::

:::{prf:corollary} Growth of bounded holomorphic functions
:label: cor-bounded-function-growth

Let $f\colon\mathbb{D}\to\mathbb{D}$ be holomorphic. Then for all $z\in\mathbb{D}$
$$
\frac{|f(0)|-|z|}{1-|f(0)|\,|z|}\le|f(z)|\le\frac{|f(0)|+|z|}{1+|f(0)|\,|z|}.
$$
:::

:::{prf:proof}
Let $t=|f(0)|$ and $s=p(f(z),f(0))$. By {prf:ref}`thm-schwarz-pick`(1), $s\le p(z,0)=|z|$.
{prf:ref}`prop-pseudo-hyperbolic-distance`(3) for the points $f(z)$ and $0$ and the third point $f(0)$ says
that
$$
\frac{t-s}{1-st}\le|f(z)|\le\frac{s+t}{1+st}.
$$
As functions of $s\in[0,1)$ the two sides have the derivatives $-(1-t^2)/(1-st)^2$ and $(1-t^2)/(1+st)^2$
({prf:ref}`prop-derivative-rules`(3)). So the left-hand side is decreasing and the right-hand side is increasing by
{prf:ref}`thm-derivative-monotone`(1), and $s$ may be replaced by $|z|$.
:::

:::{prf:example}
:label: ex-schwarz-pick

1. Let $f(z)=z^2$. Since $z^2-w^2=(z-w)(z+w)$ and
   $1-\bar w^2z^2=(1-\bar wz)(1+\bar wz)$, we have
   $$
   p(z^2,w^2)=p(z,w)\,p(z,-w).
   $$
   This is less than $p(z,w)$ if $z\ne w$. The Euclidean distance satisfies
   $|z^2-w^2|=|z-w|\,|z+w|$, and it grows if $|z+w|>1$.
1. Let $f\colon\mathbb{D}\to\mathbb{D}$ be holomorphic with $f(0)=1/2$. Then $|f(1/2)|\le4/5$ by
   {prf:ref}`cor-bounded-function-growth`. The automorphism $\varphi_{-1/2}(z)=(z+1/2)/(1+z/2)$ takes $0$ to
   $1/2$ and $1/2$ to $4/5$, so the bound is attained.
1. Let $f$ be holomorphic on $\mathbb{C}$ with $|f|\le M$ for some real number $M>0$. For every $c\in\mathbb{C}$
   and every $R>0$, {prf:ref}`cor-schwarz-lemma-discs` with $R_1=R$ and $R_2=2M$ gives $|f'(c)|\le2M/R$. So
   $f'=0$, and $f$ is constant by {prf:ref}`prop-zero-derivative-constant`. This is Liouville's theorem
   (compare {prf:ref}`thm-liouville`, which is proved by Cauchy's estimates).
:::

% history

In a paper of 1869–70 on the Riemann mapping theorem, Schwarz considered the conformal map $f$ of the unit disc onto the
interior of a polygon that takes $0$ to a point $O$ inside it. From the maximum principle for the real part of $\log(f(s)/s)$ he
concluded that $|f(s)/s|$ always lies between the least and the greatest distance of $O$ from the boundary
(pp. 109–111 of {cite}`Schwarz1890`). The paper appeared in the programme of the polytechnic school in Zurich, and his collected
papers contain a partly revised version.

In 1884 Poincaré compared two variables $z$ and $t$ in the unit disc that are holomorphic functions of each other and
vanish together. From the maximum principle for the harmonic function $\log|t/z|$ he concluded that $|t|\le|z|$, by symmetry that $|z|\le|t|$, and so that $t$
is a constant multiple of $z$ (pp. 231–232 of {cite}`Poincare1884`). This is the argument of
{prf:ref}`thm-disc-automorphisms`(2). Carathéodory used the maximum principle for the quotient $f(z)/z$ in two notes on theorems of
Picard and Landau, in 1905 (p. 1214 of {cite}`Caratheodory1905`) and in 1907. In the second note he called the inequality a known theorem of
Schwarz, and wrote that he owed the proof to an oral communication of E. Schmidt (p. 1205 of {cite}`Caratheodory1907`).

Lindelöf proved more in a memoir that he presented in 1908 and that appeared in 1909. He compared the Green functions of two regions,
and obtained, for holomorphic functions on a disc whose absolute value is less than a constant, both inequalities of
{prf:ref}`cor-bounded-function-growth` and the inequality for the derivative in {prf:ref}`thm-schwarz-pick`(2). He noted that these bounds
cannot be improved, and that only the conformal maps onto the disc given by the bound attain them; for the bounds on $|f(z)|$ this holds at the
points $z\ne0$ (pp. 11–12 of {cite}`Lindeloef1909`).

In 1912 Carathéodory stated the result for all bounded holomorphic functions, together with the case of equality. A chapter of
his paper has the title “Das Schwarzsche Lemma”, and he credits the theorem to Schwarz (Satz I, p. 110 of {cite}`Caratheodory1912`). The
proof of {prf:ref}`thm-schwarz-lemma` is the one he gives there, as the simplest known to him. He used the lemma to prove a theorem of Poincaré on the uniqueness of conformal maps
(Section 5, p. 111 of {cite}`Caratheodory1912`), by the argument with a map and its inverse that is used in
{prf:ref}`thm-disc-automorphisms`(2), and he removed the hypothesis $f(0)=0$ by means of a
linear fractional map, which gives the upper bound of {prf:ref}`cor-bounded-function-growth` (Section 6, pp. 111–112 of {cite}`Caratheodory1912`).

The interpretation by non-Euclidean distances is due to Pick, in a paper dated February 1915. He observed that the lemma compares non-Euclidean distances from the
centre of the disc, and that these distances are invariant under linear fractional maps. So for a holomorphic map of a disc or half-plane into another
all non-Euclidean distances, line elements, and lengths of curves are shortened, unless one of them is
preserved; then all are, and the map is linear fractional (pp. 1–2 of {cite}`Pick1915`).

The page follows the survey of Beardon and Minda {cite:p}`BeardonMinda2007` and Krantz's book (Section 2.1 of {cite}`Krantz2006`). The
inequality for the pseudo-hyperbolic distance in {prf:ref}`prop-pseudo-hyperbolic-distance`(3) is part of the proof of
Theorem 2.4 of the survey, where it is derived from the hyperbolic distance. The proof of {prf:ref}`thm-schwarz-lemma` uses the
maximum modulus principle ({prf:ref}`thm-maximum-modulus`) and, through {prf:ref}`cor-difference-quotient-holomorphic`, the theorem on removable
singularities ({prf:ref}`thm-removable-singularity-holomorphic`). Both are also proved in the textbook of Beck, Marchesi, Pixton, and Sabalka
(Theorem 8.2.4 and Proposition 9.1.6(a) of {cite}`BeckMarchesiPixtonSabalka2025`).

% formalisation-note

The Schwarz lemma is formalised in Mathlib, for maps between normed spaces, in the file `Schwarz.lean`
(Yury Kudryashov) of the folder `Mathlib/Analysis/Complex`. The
automorphisms of the disc, the pseudo-hyperbolic distance, and the Schwarz–Pick lemma are formalised in Tau Ceti (the Tau Ceti
contributors), in the folder `TauCeti/Analysis/Complex/Conformal`. Of {prf:ref}`thm-schwarz-pick-equality` it contains the statements on the
pseudo-hyperbolic distance and the implication from (1) to (4).
