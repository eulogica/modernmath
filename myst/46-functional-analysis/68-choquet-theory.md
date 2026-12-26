(sec-choquet-theory)=
# Choquet theory

By the Krein–Milman theorem every point of a compact convex set is a limit of convex combinations of extreme
points. Choquet theory replaces the limit by an average: every point is the barycentre of a probability measure
that is carried, in a suitable sense, by the extreme points. If the set is metrizable, the extreme points form a
$G_\delta$ set, and there is a measure that gives it full mass. In general the extreme points need not form a Borel
set. One then uses measures that are maximal for an order, and these vanish on all Baire sets that contain no
extreme point. The sets in which every point has exactly one maximal representing measure are the Choquet
simplices. They are characterised by order properties of the space of continuous affine functions, and they include the
spaces of probability measures on compact spaces.

The first two subsections prove the Choquet–Bishop–de Leeuw theorem. The third one is about
simplices: Edwards's separation theorem, closed faces and retractions onto them, and inverse
limits. The last one transfers the representation theorem to spaces of continuous functions on a
compact space.

(sec-barycentres)=
## Barycentres and envelopes

:::{prf:definition} Affine functions and probability measures
:label: def-affine-functions

In this section a *compact convex set* is a nonempty compact convex subset $X$ of a Hausdorff locally convex
topological vector space, which is regarded as a real vector space. A function $f\colon X\to\mathbb{R}$ is
*convex* if $f(tx+(1-t)y)\leq tf(x)+(1-t)f(y)$ for all $x,y\in X$ and $0\leq t\leq1$, *concave* if $-f$ is
convex, and *affine* if it is both. Let $A(X)$ be the space of the continuous affine functions on $X$, a
closed subspace of the space $C(X)$ of the continuous real functions on $X$ with the supremum norm. An
*affine homeomorphism* between compact convex sets is a homeomorphism that preserves convex combinations.

For a compact Hausdorff space $K$ let $M(K)=C(K)^*$ be the space of the regular signed Borel measures on $K$
({prf:ref}`thm-riesz-representation`), $M^+(K)$ the set of its positive elements, and $P(K)$ the set of the
*probability measures*, that is, of the $\mu\in M^+(K)$ with $\mu(K)=1$. For $\mu\in M(K)$ one writes
$\mu(f)=\int f\,d\mu$, and $\delta_t$ is the point mass at $t\in K$. A Borel set $B$ *carries* $\mu$ if
$|\mu|(K\setminus B)=0$. The set $P(K)$ has the weak* topology. It is convex and compact by
{prf:ref}`thm-banach-alaoglu`, since it consists of the $\mu$ in the unit ball of $M(K)$ with $\mu(1)=1$ and
$\mu(f)\geq0$ for $f\geq0$. If $L$ is a closed subset of $K$, then $P(L)$ is identified with the set of the
$\mu\in P(K)$ that are carried by $L$.
:::

:::{prf:definition} Baire sets
:label: def-baire-sets

The *Baire sets* of a compact Hausdorff space $K$ are the elements of the smallest $\sigma$-algebra on $K$ for which all functions in $C(K)$ are
measurable. The closed $G_\delta$ sets generate this $\sigma$-algebra. So if $K$ is metrizable, the Baire sets are the Borel sets.
:::

:::{prf:lemma}
:label: lem-regular-measures

Let $K$ be a compact Hausdorff space and $\mu\in M^+(K)$.

1. Let $\mathcal{D}$ be a nonempty set of continuous real functions on $K$ that is directed downwards and has a bounded pointwise infimum $u$. Then
   $\mu(u)=\inf\{\mu(g):g\in\mathcal{D}\}$. In particular $\mu(u)=\inf\{\mu(g):g\in C(K),\ g\geq u\}$ for every bounded upper semicontinuous function $u$
   on $K$.
2. For every Baire set $B$ the number $\mu(B)$ is the supremum of the numbers $\mu(F)$, where $F$ is a closed $G_\delta$ set contained in $B$.
:::

:::{prf:proof}
(1) Let $\varepsilon>0$, $g_1\in\mathcal{D}$, and $c=\sup|g_1|+\sup|u|$. By Lusin's theorem ({prf:ref}`thm-lusin`) there is a compact set $C\subseteq K$ with
$\mu(K\setminus C)\leq\varepsilon$ on which $u$ is continuous. As $C$ is compact and $\mathcal{D}$ is directed, there is $g\in\mathcal{D}$ with
$g\leq g_1$ and $g<u+\varepsilon$ on $C$. So $\mu(u)\leq\mu(g)\leq\mu(u)+\varepsilon\mu(K)+\varepsilon c$. The second statement follows, since a bounded upper semicontinuous
function is the pointwise infimum of the continuous functions above it.

(2) Let $\mathcal{A}$ be the set of the Baire sets $B$ such that for every $\varepsilon>0$ there are closed $G_\delta$ sets $F\subseteq B$ and
$F'\subseteq K\setminus B$ with $\mu(K\setminus(F\cup F'))\leq\varepsilon$. It contains the complements of its elements. Let $B$ be the union of the sets $B_n\in\mathcal{A}$,
and let $F_n$ and $F_n'$ be as above for $B_n$ and $2^{-n}\varepsilon$, $n\geq1$. Then $F'=\bigcap_nF_n'$ is a closed $G_\delta$ set disjoint from $B$, and
$\mu(K\setminus(F'\cup\bigcup_nF_n))\leq\varepsilon$. The union of finitely many $F_n$ is a closed $G_\delta$ set, and its measure is as close as we wish to that of
$\bigcup_nF_n$. So $B\in\mathcal{A}$, and $\mathcal{A}$ is a $\sigma$-algebra. For $f\in C(K)$ the set $\{f\geq0\}$ is a closed $G_\delta$ set, and its
complement is the union of the closed $G_\delta$ sets $\{f\leq-1/n\}$. So $\{f\geq0\}\in\mathcal{A}$, and $\mathcal{A}$ contains all Baire sets.
:::

:::{prf:lemma}
:label: lem-affine-separation

Let $X$ be a compact convex set.

1. The functions in $A(X)$ separate the points of $X$, and the differences of two continuous convex functions are
   uniformly dense in $C(X)$.
2. Let $u$ be a bounded upper semicontinuous concave function and $v$ a bounded lower semicontinuous convex function on
   $X$ with $u(x)<v(x)$ for all $x\in X$. Then there is $a\in A(X)$ with $u(x)<a(x)<v(x)$ for all $x\in X$.
3. Let $v$ be a bounded lower semicontinuous convex function on $X$, $x_0\in X$, and $s<v(x_0)$. Then there is
   $a\in A(X)$ with $a(x_0)>s$ and $a(x)<v(x)$ for all $x\in X$.
:::

:::{prf:proof}
(1) The restrictions of the continuous linear functionals separate the points
({prf:ref}`thm-separation`). The set of the differences of continuous convex functions is a vector space that
contains the constants, and it is closed under maxima, since
$\max(f_1-g_1,f_2-g_2)=\max(f_1+g_2,f_2+g_1)-(g_1+g_2)$. So it is dense by the lattice form of the Stone–Weierstrass theorem.

(2) Let $E$ be the ambient space of $X$ and $R$ a number with $|u|,|v|<R$. The sets

$$
\begin{aligned}
U&=\{(x,r)\in X\times\mathbb{R}:-R\leq r\leq u(x)\},\\
V&=\{(x,r)\in X\times\mathbb{R}:v(x)\leq r\leq R\}
\end{aligned}
$$

are disjoint, nonempty, compact, and convex. By {prf:ref}`thm-separation` there are a continuous linear functional
$\varphi$ on $E$ and $c,\alpha\in\mathbb{R}$ with $\varphi(x)+cr<\alpha$ for $(x,r)\in U$ and $\varphi(x)+cr>\alpha$ for
$(x,r)\in V$. For $x\in X$ this gives $cu(x)<\alpha-\varphi(x)<cv(x)$, so $c>0$, and $a(x)=(\alpha-\varphi(x))/c$ has the required
properties.

(3) Separate the point $(x_0,s)$ from the set $V$ in the same way.
:::

:::{prf:theorem} Barycentres
:label: thm-barycentre

Let $X$ be a compact convex set.

1. For every $\mu\in P(X)$ there is exactly one point $r(\mu)\in X$, the *barycentre* of $\mu$, such that
   $a(r(\mu))=\mu(a)$ for all $a\in A(X)$.
2. The map $r\colon P(X)\to X$ is continuous, it preserves convex combinations, and $r(\delta_x)=x$ for $x\in X$.
3. If $L$ is a nonempty closed subset of $X$, then the closed convex hull of $L$ is the set of the barycentres of the
   $\mu\in P(X)$ that are carried by $L$.

If $r(\mu)=x$, one says that $\mu$ *represents* $x$.
:::

:::{prf:proof}
(1) There is at most one such point, since $A(X)$ separates the points of $X$. For the existence it is enough, by compactness, that for
$a_1,\dots,a_n\in A(X)$ there is $x\in X$ with $a_i(x)=\mu(a_i)$ for all $i$. Otherwise the point
$(\mu(a_1),\dots,\mu(a_n))$ is not in the compact convex set $\{(a_1(x),\dots,a_n(x)):x\in X\}$, and there are real numbers
$c_1,\dots,c_n$ with

$$
\max_{x\in X}\sum_{i=1}^nc_ia_i(x)<\sum_{i=1}^nc_i\mu(a_i)=\mu\Bigl(\sum_{i=1}^nc_ia_i\Bigr).
$$

This is impossible for a probability measure $\mu$.

(2) The last two statements are clear. If $\mu_i\to\mu$ in $P(X)$, then $a(r(\mu_i))=\mu_i(a)\to\mu(a)=a(r(\mu))$ for all
$a\in A(X)$. Since $A(X)$ separates the points of the compact space $X$, its topology is the weakest one for which the
functions in $A(X)$ are continuous. So $r(\mu_i)\to r(\mu)$.

(3) Let $C$ be the closed convex hull of $L$. The set of the barycentres is the image of $P(L)$ under $r$, so it is compact and
convex by (2), and it contains $L$. So it contains $C$. Conversely a measure $\mu\in P(L)$ is in $P(C)$ and has a barycentre in $C$ by (1),
applied to $C$. Since the restrictions to $C$ of the functions in $A(X)$ are in $A(C)$, this point is $r(\mu)$.
:::

:::{prf:lemma}
:label: lem-simple-measures

Let $X$ be a compact convex set, $\mu\in P(X)$, $g\in C(X)$, and $\varepsilon>0$. There are points $x_1,\dots,x_n$ of $X$ and
$t_1,\dots,t_n>0$ with $\sum_jt_j=1$, $\sum_jt_jx_j=r(\mu)$, and $|\sum_jt_jg(x_j)-\mu(g)|\leq\varepsilon$.
:::

:::{prf:proof}
Every point of $X$ has a closed convex neighbourhood in $X$ on which $g$ varies by at most $\varepsilon$. Finitely
many of them cover $X$, so there are disjoint Borel sets $B_1,\dots,B_n$ with union of full measure and with $t_j=\mu(B_j)>0$, such that $B_j$ is
contained in one of these neighbourhoods, $W_j$ say. Let $\mu_j\in P(X)$ be the measure $B\mapsto\mu(B\cap B_j)/t_j$ and
$x_j=r(\mu_j)$. By {prf:ref}`thm-barycentre`(3), $x_j\in W_j$, so $|g(x_j)-\mu_j(g)|\leq\varepsilon$. As
$\mu=\sum_jt_j\mu_j$, the assertion follows from {prf:ref}`thm-barycentre`(2).
:::

:::{prf:theorem} Bauer's characterisation of extreme points
:label: thm-bauer-extreme-points

A point $x$ of a compact convex set $X$ is an extreme point of $X$ if and only if $\delta_x$ is the only probability measure on $X$
with barycentre $x$.
:::

:::{prf:proof}
If $x=ty+(1-t)z$ with $y\neq z$ and $0<t<1$, then $t\delta_y+(1-t)\delta_z$ is another measure with barycentre $x$.
Conversely let $x$ be extreme, $r(\mu)=x$, and $\mu\neq\delta_x$. Then there is a point $z\neq x$ in the support of $\mu$. Let $W$ be a
closed convex neighbourhood of $z$ in $X$ with $x\notin W$, and let $t=\mu(W)>0$. By {prf:ref}`thm-barycentre`(3), $t<1$. So
$\mu=t\mu_1+(1-t)\mu_2$ with $\mu_1,\mu_2\in P(X)$ and $\mu_1$ carried by $W$. Then $x=t\,r(\mu_1)+(1-t)r(\mu_2)$ and
$r(\mu_1)\in W$ is different from $x$, which contradicts the extremality of $x$.
:::

:::{prf:definition} Envelopes
:label: def-envelopes

Let $X$ be a compact convex set and $f\colon X\to\mathbb{R}$ a bounded function. The *upper envelope* $\hat f$ and the
*lower envelope* $\check f$ of $f$ are the functions

$$
\begin{aligned}
\hat f(x)&=\inf\{a(x):a\in A(X),\ a\geq f\},\\
\check f(x)&=\sup\{a(x):a\in A(X),\ a\leq f\}.
\end{aligned}
$$

So $\check f=-\widehat{(-f)}$ and $\check f\leq f\leq\hat f$.
:::

:::{prf:lemma}
:label: lem-envelopes

Let $X$ be a compact convex set and $f$ and $g$ bounded functions on $X$.

1. $\hat f$ is bounded, upper semicontinuous, and concave, and $\hat f\leq u$ for every bounded upper semicontinuous concave function
   $u\geq f$.
2. $\widehat{f+g}\leq\hat f+\hat g$, $\widehat{tf}=t\hat f$ for $t\geq0$, $\widehat{f+a}=\hat f+a$ for $a\in A(X)$, and
   $|\hat f-\hat g|\leq\sup_{x\in X}|f(x)-g(x)|$.
3. If $f$ is continuous, then for every $x\in X$

   $$
     \hat f(x)=\max\{\mu(f):\mu\in P(X),\ r(\mu)=x\}=\sup\Bigl\{\sum_{j=1}^nt_jf(x_j)\Bigr\},
   $$

   where the supremum is over all $n\geq1$, $x_j\in X$, and $t_j\geq0$ with $\sum_jt_j=1$ and $\sum_jt_jx_j=x$.
4. A point $x\in X$ is extreme if and only if $\hat h(x)=h(x)$ for all $h\in C(X)$.
:::

:::{prf:proof}
(1) The first statement is clear. By {prf:ref}`lem-affine-separation`(3), applied to $-u$, the function $u$ is the infimum of the
$a\in A(X)$ with $a>u$, and these satisfy $a\geq f$.

(2) The first three statements follow from the definition. Put $c=\sup|f-g|$. Then $f\leq g+c$, so $\hat f\leq\hat g+c$, and the last
statement follows by symmetry.

(3) If $r(\mu)=x$ and $a\in A(X)$ satisfies $a\geq f$, then $\mu(f)\leq\mu(a)=a(x)$. So $\mu(f)\leq\hat f(x)$. Conversely, by (2), $p(h)=\hat h(x)$
defines a sublinear function on $C(X)$. The linear functional $tf\mapsto t\hat f(x)$ on $\mathbb{R}f$ is dominated by $p$: for
$t<0$ we have $0\leq p(tf)+p(-tf)=p(tf)-t\hat f(x)$. By {prf:ref}`thm-hahn-banach-sublinear` there is a linear functional $\mu$ on
$C(X)$ with $\mu\leq p$ and $\mu(f)=\hat f(x)$. If $h\leq0$, then $\mu(h)\leq\hat h(x)\leq0$, so $\mu$ is positive, and $\mu(\pm a)\leq\pm a(x)$ gives
$\mu(a)=a(x)$ for $a\in A(X)$. So $\mu\in P(X)$ and $r(\mu)=x$. The second equality follows from {prf:ref}`lem-simple-measures`.

(4) If $x$ is extreme, the equality follows from (3) and {prf:ref}`thm-bauer-extreme-points`. Conversely suppose that it holds for all $h$,
and let $r(\mu)=x$. Then $\mu(h)\leq\hat h(x)=h(x)$ for $h$ and for $-h$, so $\mu=\delta_x$, and $x$ is extreme by
{prf:ref}`thm-bauer-extreme-points`.
:::

:::{prf:proposition}
:label: prop-semicontinuous-barycentre

Let $X$ be a compact convex set, $\mu\in P(X)$, and $f$ a bounded convex function on $X$ that is lower semicontinuous or upper
semicontinuous. Then $f(r(\mu))\leq\mu(f)$. If moreover $f$ is affine, then $f(r(\mu))=\mu(f)$.
:::

:::{prf:proof}
If $f$ is lower semicontinuous and $a\in A(X)$ satisfies $a\leq f$, then $a(r(\mu))=\mu(a)\leq\mu(f)$, and
{prf:ref}`lem-affine-separation`(3) gives the inequality. Let $f$ be upper semicontinuous, $g\in C(X)$ with $g\geq f$, and
$\varepsilon>0$. For $x_j$ and $t_j$ as in {prf:ref}`lem-simple-measures`,

$$
f(r(\mu))\leq\sum_jt_jf(x_j)\leq\sum_jt_jg(x_j)\leq\mu(g)+\varepsilon .
$$

The infimum of the numbers $\mu(g)$ is $\mu(f)$ by {prf:ref}`lem-regular-measures`(1). If $f$ is affine, the inequality also holds for $-f$.
:::

Semicontinuity cannot be omitted. The function that assigns to a probability measure on $[0,1]$ the total mass of its atoms is affine
and of the second Baire class. It is $1$ at the point masses and $0$ at Lebesgue measure, which is the barycentre of the image of
Lebesgue measure under $t\mapsto\delta_t$.

:::{prf:lemma}
:label: lem-affine-dual

Let $X$ be a compact convex set.

1. If $\varphi$ is a linear functional on $A(X)$ with $\varphi(1)=1$ and $\varphi(a)\geq0$ for all $a\geq0$, then there is exactly
   one $x\in X$ with $\varphi(a)=a(x)$ for all $a\in A(X)$.
2. For every $\varphi\in A(X)^*$ there are $x,y\in X$ and $s,t\geq0$ with $\varphi(a)=sa(x)-ta(y)$ for all $a\in A(X)$.
3. A linear subspace of $A(X)$ that contains the constants and separates the points of $X$ is dense in $A(X)$.
:::

:::{prf:proof}
By the Hahn–Banach theorem and {prf:ref}`thm-riesz-representation`, every $\varphi\in A(X)^*$ is the restriction of a measure
$\mu\in M(X)$ with $\|\mu\|=\|\varphi\|$. If $\varphi$ is as in (1), then $|\varphi(a)|\leq\|a\|$ for all $a$, so $|\mu|(X)\leq1=\mu(X)$ and
$\mu\in P(X)$; the point is $r(\mu)$. In general let $\mu=\mu^+-\mu^-$ be the Jordan decomposition
({prf:ref}`thm-jordan-decomposition-signed-measure`). If $s=\mu^+(X)>0$, then
$\mu^+(a)=sa(x)$ for the barycentre $x$ of $s^{-1}\mu^+$; similarly for $\mu^-$. This proves (2).

(3) Let $\varphi$ be as in (2) and zero on such a subspace $L$. Then $s=t$, as $1\in L$. If $s>0$, then $a(x)=a(y)$ for all $a\in L$, so $x=y$. In both
cases $\varphi=0$, and $L$ is dense by {prf:ref}`cor-density-criterion`.
:::

:::{prf:proposition}
:label: prop-extreme-points-gdelta

Let $X$ be a metrizable compact convex set. There is a continuous convex function $f$ on $X$ with

$$
\operatorname{ext}X=\{x\in X:\hat f(x)=f(x)\}.
$$

In particular $\operatorname{ext}X$ is a $G_\delta$ subset of $X$.
:::

:::{prf:proof}
Since $C(X)$ is separable, the unit ball of $A(X)$ contains a dense sequence $(a_n)$. The function $f=\sum_n2^{-n}a_n^2$ is continuous and
convex. If $y\neq z$, then $a_n(y)\neq a_n(z)$ for some $n$ by {prf:ref}`lem-affine-separation`(1), so
$f(ty+(1-t)z)<tf(y)+(1-t)f(z)$ for $0<t<1$. If $x=ty+(1-t)z$ is not extreme, then

$$
f(x)<tf(y)+(1-t)f(z)\leq t\hat f(y)+(1-t)\hat f(z)\leq\hat f(x),
$$

since $\hat f$ is concave. If $x$ is extreme, then $\hat f(x)=f(x)$ by {prf:ref}`lem-envelopes`(4). The function
$\hat f-f\geq0$ is upper semicontinuous, so the set of its zeros is the intersection of the open sets $\{\hat f-f<1/n\}$.
:::

(sec-maximal-measures)=
## Maximal measures

:::{prf:definition} Choquet order
:label: def-choquet-order

Let $X$ be a compact convex set. For $\mu,\nu\in M^+(X)$ one writes $\mu\prec\nu$ if $\mu(f)\leq\nu(f)$ for every continuous
convex function $f$ on $X$. This relation is the *Choquet order*. A measure $\mu\in M^+(X)$ is *maximal* if
$\mu\prec\nu$ implies $\nu=\mu$ for all $\nu\in M^+(X)$, and $\mu\in M(X)$ is a *boundary measure* if $|\mu|$ is maximal.
:::

:::{prf:lemma}
:label: lem-choquet-order

Let $X$ be a compact convex set and $\mu,\nu\in M^+(X)$.

1. The relation $\prec$ is a partial order on $M^+(X)$. If $\mu\prec\nu$, then $\mu(a)=\nu(a)$ for all $a\in A(X)$, so
   $\mu(X)=\nu(X)$. For $x\in X$ and $\nu\in P(X)$ the relation $\delta_x\prec\nu$ is equivalent to $r(\nu)=x$.
2. If $\mu\prec\nu$ and $f\in C(X)$, then $\nu(f)\leq\mu(\hat f)$.
3. For every $f\in C(X)$ there is $\nu\in M^+(X)$ with $\mu\prec\nu$ and $\nu(f)=\mu(\hat f)$.
:::

:::{prf:proof}
(1) If $\mu\prec\nu\prec\mu$, then $\mu$ and $\nu$ agree on the continuous convex functions and so on $C(X)$, by
{prf:ref}`lem-affine-separation`(1). For $a\in A(X)$ both $a$ and $-a$ are convex. If $r(\nu)=x$, then $\delta_x\prec\nu$ by
{prf:ref}`prop-semicontinuous-barycentre`; the converse follows from the second statement.

(2) The function $\hat f$ is the infimum of the set $\mathcal{D}$ of the minima of finitely many functions $a\in A(X)$ with $a\geq f$. This set
is directed downwards, and $-g$ is convex for $g\in\mathcal{D}$. By {prf:ref}`lem-regular-measures`(1),

$$
\mu(\hat f)=\inf_{g\in\mathcal{D}}\mu(g)\geq\inf_{g\in\mathcal{D}}\nu(g)\geq\nu(f).
$$

(3) By {prf:ref}`lem-envelopes`(2), $p(h)=\mu(\hat h)$ is a sublinear function on $C(X)$. As in the proof of
{prf:ref}`lem-envelopes`(3) there is a positive linear functional $\nu$ on $C(X)$ with $\nu\leq p$ and $\nu(f)=\mu(\hat f)$. If $g$ is
continuous and convex, then $\widehat{-g}=-g$ by {prf:ref}`lem-envelopes`(1), so $-\nu(g)\leq\mu(\widehat{-g})=-\mu(g)$. Hence $\mu\prec\nu$.
:::

:::{prf:theorem} Mokobodzki's characterisation of maximal measures
:label: thm-mokobodzki

For a compact convex set $X$ and $\mu\in M^+(X)$ the following are equivalent:

1. $\mu$ is maximal;
2. $\mu(\hat f)=\mu(f)$ for every $f\in C(X)$;
3. $\mu(\hat f)=\mu(f)$ for every continuous convex function $f$ on $X$.
:::

:::{prf:proof}
(1) implies (2) by {prf:ref}`lem-choquet-order`(3), and (3) is a special case of (2). Suppose (3), and let $\mu\prec\nu$. If $f$ is
continuous and convex, then $\mu(f)\leq\nu(f)\leq\mu(\hat f)=\mu(f)$ by {prf:ref}`lem-choquet-order`(2). So $\mu$ and $\nu$ agree on these functions,
and $\mu=\nu$ by {prf:ref}`lem-affine-separation`(1).
:::

:::{prf:proposition}
:label: prop-maximal-measures

Let $X$ be a compact convex set.

1. If $\mu$ and $\nu$ are maximal and $s,t\geq0$, then $s\mu+t\nu$ is maximal.
2. If $\mu$ is maximal and $\nu\in M^+(X)$ is absolutely continuous with respect to $\mu$, then $\nu$ is maximal.
3. A measure $\mu\in M^+(X)$ that is carried by a Borel set contained in $\operatorname{ext}X$ is maximal.
4. The boundary measures form a linear subspace of $M(X)$ that contains with $\mu$ the measures $|\mu|$, $\mu^+$, and $\mu^-$.
5. If $\theta\colon X\to Y$ is an affine homeomorphism, then $\mu\in M^+(X)$ is maximal if and only if its image
   $B\mapsto\mu(\theta^{-1}(B))$ is a maximal measure on $Y$.
:::

:::{prf:proof}
Since $\hat f-f\geq0$, {prf:ref}`thm-mokobodzki` says that $\mu$ is maximal if and only if $\mu(\{\hat f>f\})=0$ for every
$f\in C(X)$. This gives (1) and (2), and (3) holds because $\hat f=f$ on $\operatorname{ext}X$ by {prf:ref}`lem-envelopes`(4). Since
$|\mu+\nu|\leq|\mu|+|\nu|$ and $\mu^\pm\leq|\mu|$, (4) follows from (1) and (2). Composition with $\theta$ preserves continuous convex
functions, so (5) is clear.
:::

:::{prf:theorem}
:label: thm-maximal-existence

Let $X$ be a compact convex set. For every $\mu\in M^+(X)$ there is a maximal measure $\nu$ with $\mu\prec\nu$. In particular every
point of $X$ is the barycentre of a maximal probability measure.
:::

:::{prf:proof}
Let $\mathcal{C}$ be a nonempty chain in $\{\nu\in M^+(X):\mu\prec\nu\}$. All its elements have norm $\mu(X)$. For every continuous convex $f$ the numbers
$\nu(f)$, $\nu\in\mathcal{C}$, increase with $\nu$ and are bounded by $\mu(X)\|f\|$, so they converge. By
{prf:ref}`lem-affine-separation`(1) the net $\mathcal{C}$ converges at every function of $C(X)$. The limit is a positive linear functional, that is,
an element of $M^+(X)$, and it is an upper bound of $\mathcal{C}$. So there is a maximal $\nu$ with $\mu\prec\nu$ by Zorn's lemma. The second
statement is the case $\mu=\delta_x$, by {prf:ref}`lem-choquet-order`(1).
:::

:::{prf:theorem} Choquet's theorem
:label: thm-choquet-representation

Let $X$ be a metrizable compact convex set. A measure $\mu\in M^+(X)$ is maximal if and only if
$\mu(X\setminus\operatorname{ext}X)=0$. So for every $x\in X$ there is a probability measure $\mu$ on $X$ with
$\mu(\operatorname{ext}X)=1$ and barycentre $x$.
:::

:::{prf:proof}
If $\mu$ is maximal and $f$ is as in {prf:ref}`prop-extreme-points-gdelta`, then $\mu(\hat f-f)=0$ by {prf:ref}`thm-mokobodzki`, so
$\mu$ is carried by $\{\hat f=f\}=\operatorname{ext}X$. The converse is {prf:ref}`prop-maximal-measures`(3), and the second
statement follows from {prf:ref}`thm-maximal-existence`.
:::

In a compact convex set that is not metrizable the set $\operatorname{ext}X$ need not be a Borel
set. The following lemma reduces statements about sequences of functions to the metrizable case.

:::{prf:lemma}
:label: lem-sequence-maximum

Let $(f_n)$ be a sequence of bounded lower semicontinuous convex functions on a compact convex set $X$ that is uniformly bounded
above, and let $c\in\mathbb{R}$. If $\limsup_nf_n(x)\leq c$ for all $x\in\operatorname{ext}X$, then $\limsup_nf_n(x)\leq c$ for all $x\in X$.
:::

:::{prf:proof}
Let $x\in X$. By {prf:ref}`lem-affine-separation`(3) there are $a_n\in A(X)$ with $a_n\leq f_n$ and $a_n(x)\geq f_n(x)-1/n$. The map
$\Phi(y)=(a_n(y))_n$ from $X$ to $\mathbb{R}^{\mathbb{N}}$ is continuous and preserves convex combinations, so $Y=\Phi(X)$ is a metrizable compact convex
set. The coordinates $p_n\in A(Y)$ satisfy $p_n\circ\Phi=a_n$ and have a common upper bound. Let $z\in\operatorname{ext}Y$. Then
$\Phi^{-1}(z)$ is a closed convex face of $X$. It has an extreme point $y$ by {prf:ref}`thm-krein-milman`, and $y$ is an extreme point of
$X$. So

$$
\limsup_np_n(z)=\limsup_na_n(y)\leq\limsup_nf_n(y)\leq c.
$$

By {prf:ref}`thm-choquet-representation` there is $\mu\in P(Y)$ with $\mu(\operatorname{ext}Y)=1$ and barycentre $\Phi(x)$. Fatou's lemma
gives

$$
\limsup_nf_n(x)=\limsup_na_n(x)=\limsup_n\mu(p_n)\leq\mu\bigl(\limsup_np_n\bigr)\leq c.
$$
:::

:::{prf:theorem} Choquet–Bishop–de Leeuw theorem
:label: thm-choquet-bishop-de-leeuw

Let $\mu$ be a maximal measure on a compact convex set $X$.

1. $\mu(G)=0$ for every $G_\delta$ set $G\subseteq X$ that contains no extreme point of $X$. Equivalently, $\mu$ is carried by every countable
   union of closed sets that contains $\operatorname{ext}X$.
2. $\mu(B)=0$ for every Baire set $B\subseteq X$ that contains no extreme point of $X$.
3. $\mu$ is carried by the closure of $\operatorname{ext}X$.

So every point of $X$ is the barycentre of a probability measure with these properties.
:::

:::{prf:proof}
(1) Let $G=\bigcap_nU_n$ with $U_1\supseteq U_2\supseteq\cdots$ open, and let $C\subseteq G$ be compact. Choose $g_n\in C(X)$ with $0\leq g_n\leq1$ that are
$1$ on $C$ and $0$ outside $U_n$. If $x\notin G$, then $g_n(x)=0$ for all large $n$; this is so for $x\in\operatorname{ext}X$. The lower
envelopes $f_n=\check g_n$ are convex and lower semicontinuous by {prf:ref}`lem-envelopes`(1) and satisfy $0\leq f_n\leq g_n$. By {prf:ref}`lem-sequence-maximum` with $c=0$, $f_n\to0$ pointwise on $X$.
{prf:ref}`thm-mokobodzki`, applied to $-g_n$, and the dominated convergence theorem give

$$
\mu(C)\leq\mu(g_n)=\mu(f_n)\to0.
$$

As $\mu$ is regular, $\mu(G)=0$.

(2) By (1), $\mu(F)=0$ for every closed $G_\delta$ set $F\subseteq B$, so $\mu(B)=0$ by {prf:ref}`lem-regular-measures`(2).

(3) If $C$ is a compact set disjoint from the closure of $\operatorname{ext}X$, there is $g\in C(X)$ that is $1$ on $C$ and $0$ on
$\operatorname{ext}X$. The set $\{g=1\}$ is a closed $G_\delta$ set without extreme points, so $\mu(C)=0$ by (1). The assertion follows since $\mu$ is
regular, and the last statement follows from {prf:ref}`thm-maximal-existence`.
:::

The last statement of the theorem also holds with the maximal measures of another preorder, in
which $\nu$ is above $\mu$ if $\mu(a)=\nu(a)$ and $\mu(a^2)\leq\nu(a^2)$ for all $a\in A(X)$,
and $\mu$ is maximal if $\mu(a^2)=\nu(a^2)$ for every $\nu$ above $\mu$ and all $a\in A(X)$.
Every measure that is maximal for this preorder is maximal in the sense of
{prf:ref}`def-choquet-order`.

Baire sets cannot be replaced by Borel sets in part (2) of the theorem. For some compact convex sets $X$ the set $\operatorname{ext}X$ is a Borel set and there is a
maximal probability measure on $X$ that is not carried by it. It can even happen that a maximal
measure is carried by a compact set without extreme points.

:::{prf:corollary}
:label: cor-boundary-trace

Let $\mu$ be a maximal probability measure on a compact convex set $X$, and let $\mathcal{B}$ be the $\sigma$-algebra of the sets
$B\cap\operatorname{ext}X$, where $B$ is a Baire subset of $X$. There is exactly one probability measure $\tilde\mu$ on $\mathcal{B}$ with
$\tilde\mu(B\cap\operatorname{ext}X)=\mu(B)$ for all Baire sets $B$, and

$$
\int_{\operatorname{ext}X}f\,d\tilde\mu=\int_Xf\,d\mu\qquad(f\in C(X)).
$$
:::

:::{prf:proof}
If $B\cap\operatorname{ext}X=B'\cap\operatorname{ext}X$, then the symmetric difference of $B$ and $B'$ is a Baire set without extreme
points. So $\mu(B)=\mu(B')$ by {prf:ref}`thm-choquet-bishop-de-leeuw`(2), and $\tilde\mu$ is well defined. If the sets $B_n\cap\operatorname{ext}X$ are
disjoint, one may replace $B_n$ by $B_n\setminus\bigcup_{m<n}B_m$; so $\tilde\mu$ is countably additive. The formula holds for the bounded Baire
functions with finitely many values, and so for their uniform limits.
:::

(sec-choquet-simplices)=
## Choquet simplices

:::{prf:definition} Choquet simplex
:label: def-choquet-simplex

A compact convex set $X$ is a *Choquet simplex* if every $x\in X$ is the barycentre of exactly one maximal probability measure on $X$, which is
then denoted by $\mu_x$. A *Bauer simplex* is a Choquet simplex $X$ for which $\operatorname{ext}X$ is closed. For $n\geq0$ the
*standard simplex* of dimension $n$ is

$$
\Delta_n=\{(t_0,\dots,t_n)\in\mathbb{R}^{n+1}:t_0,\dots,t_n\geq0,\ t_0+\cdots+t_n=1\},
$$

and its vertices are the unit vectors $v_0,\dots,v_n$.
:::

Simplices can also be defined by a lattice property, which is equivalent by
{prf:ref}`thm-simplex-order`. If $X$ is a metrizable Choquet simplex, $\mu_x$ is by
{prf:ref}`thm-choquet-representation` the only probability measure with barycentre $x$ that
gives $\operatorname{ext}X$ full mass.

:::{prf:proposition}
:label: prop-finite-simplices

1. The extreme points of a Choquet simplex are affinely independent. That is, if $x_1,\dots,x_n$ are distinct extreme
   points and $c_1,\dots,c_n$ are real numbers with $\sum_jc_jx_j=0$ and $\sum_jc_j=0$, then $c_1=\cdots=c_n=0$.
2. For a Choquet simplex $X$ the following are equivalent: $\operatorname{ext}X$ is finite; $X$ is contained in an affine subspace of
   finite dimension; $X$ is affinely homeomorphic to $\Delta_n$ for some $n$.
3. The standard simplices are Choquet simplices.
:::

:::{prf:proof}
(1) Otherwise $c=\sum_jc_j^+=\sum_jc_j^->0$, and $c^{-1}\sum_jc_j^+\delta_{x_j}$ and $c^{-1}\sum_jc_j^-\delta_{x_j}$ are different
probability measures with the same barycentre. They are maximal by {prf:ref}`prop-maximal-measures`(3), a contradiction.

(2) An affine space of dimension $d$ contains at most $d+1$ affinely independent points, so the second property implies the first. If
$x_0,\dots,x_n$ are the extreme points of $X$, then $X$ is their convex hull by {prf:ref}`thm-krein-milman`. By (1), the map
$(t_j)\mapsto\sum_jt_jx_j$ is a continuous bijection of $\Delta_n$ onto $X$, so it is an affine homeomorphism. The remaining implication is clear.

(3) The vertices are extreme points of $\Delta_n$, and by {prf:ref}`thm-milman` there are no others. A maximal probability measure is of the form $\sum_jt_j\delta_{v_j}$ by
{prf:ref}`thm-choquet-representation`, and its barycentre $(t_0,\dots,t_n)$ determines it.
:::

:::{prf:theorem} Choquet–Meyer theorem
:label: thm-choquet-meyer

For a compact convex set $X$ the following are equivalent:

1. $X$ is a Choquet simplex;
2. $\hat f$ is affine for every continuous convex function $f$ on $X$;
3. $\widehat{f+g}=\hat f+\hat g$ for all continuous convex functions $f$ and $g$ on $X$.

If $X$ is a Choquet simplex, then $\hat f(x)=\mu_x(f)$ for every continuous convex function $f$, and
$\mu_{tx+(1-t)y}=t\mu_x+(1-t)\mu_y$ for $x,y\in X$ and $0\leq t\leq1$.
:::

:::{prf:proof}
Let $X$ be a Choquet simplex, $f$ continuous and convex, and $x\in X$. By {prf:ref}`lem-envelopes`(3) there is $\nu\in P(X)$ with
$r(\nu)=x$ and $\nu(f)=\hat f(x)$. A maximal measure $\nu'$ with $\nu\prec\nu'$ has barycentre $x$, so it is $\mu_x$. By
{prf:ref}`prop-semicontinuous-barycentre`, applied to $-\hat f$,

$$
\hat f(x)=\nu(f)\leq\mu_x(f)\leq\mu_x(\hat f)\leq\hat f(x).
$$

So $\hat f(x)=\mu_x(f)$, which gives (3). By {prf:ref}`prop-maximal-measures`(1), $t\mu_x+(1-t)\mu_y$ is maximal. Its barycentre is
$tx+(1-t)y$, so it is $\mu_{tx+(1-t)y}$, and $\hat f$ is affine. Thus (1) implies (2) and (3).

Suppose (2), and let $\mu$ be a maximal probability measure with barycentre $x$. For a continuous convex function $f$ we have
$\mu(f)=\mu(\hat f)=\hat f(x)$ by {prf:ref}`thm-mokobodzki` and {prf:ref}`prop-semicontinuous-barycentre`. By
{prf:ref}`lem-affine-separation`(1) this determines $\mu$. So (1) holds.

Suppose (3), and let $x\in X$. Then $m(f-g)=\hat f(x)-\hat g(x)$, for $f$ and $g$ continuous and convex, is a well defined linear functional on a dense
subspace of $C(X)$, with $|m(f-g)|\leq\|f-g\|$ by {prf:ref}`lem-envelopes`(2) and $m(1)=1$. It extends to a linear functional of norm $1$ on
$C(X)$, which is a probability measure. If $\mu$ is a maximal probability measure with barycentre $x$, then
$\mu(f)\leq\hat f(x)=m(f)$ for all continuous convex $f$ by {prf:ref}`lem-envelopes`(3), so $\mu\prec m$ and $\mu=m$. So (1) holds.
:::

:::{prf:theorem} Edwards's separation theorem
:label: thm-edwards

Let $X$ be a Choquet simplex, $u$ a bounded upper semicontinuous convex function, and $v$ a bounded lower semicontinuous concave function
on $X$.

1. If $u(x)<v(x)$ for all $x\in X$, then there is $a\in A(X)$ with $u(x)<a(x)<v(x)$ for all $x\in X$.
2. If $u\leq v$, then there is $a\in A(X)$ with $u\leq a\leq v$.
:::

:::{prf:proof}
(1) The lower semicontinuous function $v-u$ has a minimum on $X$; let $\delta>0$ with $u+4\delta<v$. Every $y\in X$ has an open neighbourhood $U_y$
such that $u(x)+\delta<u(y)+2\delta<v(x)-\delta$ for $x\in U_y$. A partition of unity for a finite cover by such sets gives
$g\in C(X)$ with $u+\delta<g<v-\delta$.

We claim that there is a continuous convex function $f$ with $u<f\leq g$. If $\sum_jt_jx_j=x$ is a convex combination, then
$\sum_jt_jg(x_j)\geq\sum_jt_j(u(x_j)+\delta)\geq u(x)+\delta$. So $\check g\geq u+\delta$ by {prf:ref}`lem-envelopes`(3), applied to $-g$.
Hence for every $x\in X$ there is $a\in A(X)$ with $a\leq g$ and $a(x)>u(x)$, and then $a>u$ in a neighbourhood of $x$. The maximum $f$ of finitely many of these functions
has the required properties. By symmetry there is a continuous concave function $h$ with $g\leq h<v$. Let $\eta>0$ with $h+\eta<v$.

By {prf:ref}`thm-choquet-meyer`, $\hat f$ is affine, and $\hat f\leq h$ by {prf:ref}`lem-envelopes`(1). If
$\sum_jt_jx_j=x$ is a convex combination, then $\sum_jt_jh(x_j)\geq\sum_jt_j\hat f(x_j)=\hat f(x)$, so $\check h\geq\hat f$ by
{prf:ref}`lem-envelopes`(3). We apply {prf:ref}`lem-affine-separation`(2) to $\hat f$ and $\check h+\eta$ and get $a\in A(X)$ with

$$
u<f\leq\hat f<a<\check h+\eta\leq h+\eta<v .
$$

(2) By (1) there is $a_0\in A(X)$ with $u-1<a_0<v+1$, and by recursion there are $a_n\in A(X)$, $n\geq1$, with

$$
\max(u,a_{n-1})-2^{-n}<a_n<\min(v,a_{n-1})+2^{-n}.
$$

Here (1) applies, because $u-2^{-(n-1)}<a_{n-1}<v+2^{-(n-1)}$. The sequence $(a_n)$ converges uniformly, and its limit $a$ satisfies $u\leq a\leq v$.
:::

:::{prf:theorem}
:label: thm-simplex-order

For a compact convex set $X$ the following are equivalent:

1. $X$ is a Choquet simplex;
2. for all $a_1,a_2,b_1,b_2\in A(X)$ with $a_i(x)<b_j(x)$ for $x\in X$ and $i,j\in\{1,2\}$ there is $c\in A(X)$ with
   $a_i(x)<c(x)<b_j(x)$ for $x\in X$ and $i,j\in\{1,2\}$;
3. the space $A(X)^*$, ordered by $\varphi\leq\psi$ if $\varphi(a)\leq\psi(a)$ for all $a\geq0$ in $A(X)$, is a vector lattice.
:::

:::{prf:proof}
(1) implies (2) by {prf:ref}`thm-edwards`(1) with $u=\max(a_1,a_2)$ and $v=\min(b_1,b_2)$.

Suppose (2). By induction it holds for any finite number of functions $a_i$: if $a_1,\dots,a_{n-1}<c<b_1,b_2$, choose $c'$ with
$c,a_n<c'<b_1,b_2$. Let $f$ be continuous and convex, and let $\mathcal{D}$ be the set of the $b\in A(X)$ with $b>f$. It is directed downwards: for
$b_1,b_2\in\mathcal{D}$ let $\varepsilon>0$ with $f+\varepsilon<b_1,b_2$. By {prf:ref}`lem-affine-separation`(3) and compactness there are
$a_1,\dots,a_n\in A(X)$ with $f-\varepsilon<\max_ia_i<f$, and there is $c\in A(X)$ with $a_i+\varepsilon<c<b_1,b_2$ for all $i$. Then $c>f$. So
$\hat f$ is the pointwise limit of the decreasing net $\mathcal{D}$ of affine functions, and it is affine. By {prf:ref}`thm-choquet-meyer`, $X$ is
a Choquet simplex.

Suppose (1). The space $Z$ of the boundary measures on $X$ is a vector lattice, since it contains $\mu^+$ with $\mu$
({prf:ref}`prop-maximal-measures`(4)). Let $\rho\colon Z\to A(X)^*$ be the restriction map; we show that it is an isomorphism of ordered vector
spaces. By {prf:ref}`lem-affine-dual`(2), every $\varphi\in A(X)^*$ is of the form $a\mapsto sa(x)-ta(y)=\rho(s\mu_x-t\mu_y)(a)$, so $\rho$ is onto.
If $\rho(\mu)=0$, then $\mu^+(X)=\mu^-(X)=s$, and if $s>0$ then $s^{-1}\mu^+$ and $s^{-1}\mu^-$ are maximal probability measures with the same
barycentre, so they are equal, which is impossible. So $\mu=0$. If $\mu\geq0$, then $\rho(\mu)\geq0$. Conversely let $\varphi\geq0$. As
$|\varphi(a)|\leq\|a\|\varphi(1)$, either $\varphi=0$, or $\varphi(a)=\varphi(1)a(x)$ for some $x\in X$ by
{prf:ref}`lem-affine-dual`(1), and $\varphi=\rho(\varphi(1)\mu_x)$. This proves (3).

Suppose (3). For $x\in X$ let $\varepsilon_x\in A(X)^*$ be the evaluation at $x$. Let $f$ be continuous and convex, and let
$x=ty+(1-t)z$ with $0<t<1$. We show that $\hat f(x)\leq t\hat f(y)+(1-t)\hat f(z)$; since $\hat f$ is concave, it is then affine, and (1) follows from
{prf:ref}`thm-choquet-meyer`. Let $x=\sum_jt_jx_j$ be a convex combination with $t_j>0$. Then $0\leq t\varepsilon_y\leq\sum_jt_j\varepsilon_{x_j}$. By the Riesz
decomposition property ({prf:ref}`lem-riesz`, for the additive group of $A(X)^*$) there are $\varphi_j$ with
$0\leq\varphi_j\leq t_j\varepsilon_{x_j}$ and $\sum_j\varphi_j=t\varepsilon_y$. By {prf:ref}`lem-affine-dual`(1) there are
$y_j,z_j\in X$ with $\varphi_j=s_j\varepsilon_{y_j}$ and $t_j\varepsilon_{x_j}-\varphi_j=(t_j-s_j)\varepsilon_{z_j}$, where $s_j=\varphi_j(1)$. Hence
$t_jx_j=s_jy_j+(t_j-s_j)z_j$, and $\sum_js_jy_j=ty$, $\sum_j(t_j-s_j)z_j=(1-t)z$. As $f$ is convex,

$$
\sum_jt_jf(x_j)\leq\sum_js_jf(y_j)+\sum_j(t_j-s_j)f(z_j)\leq t\hat f(y)+(1-t)\hat f(z)
$$

by {prf:ref}`lem-envelopes`(3), since $\sum_js_j=t$. The supremum of the left side is $\hat f(x)$, by the same lemma.
:::

:::{prf:proposition}
:label: prop-simplex-kernel

Let $X$ be a Choquet simplex and $f\in C(X)$. The function $x\mapsto\mu_x(f)$ on $X$ is affine, and it is a uniform limit of differences of two bounded
upper semicontinuous affine functions; in particular it is a Borel function. For every $\nu\in P(X)$,

$$
\mu_{r(\nu)}(f)=\int_X\mu_x(f)\,d\nu(x).
$$

If $X$ is metrizable, all this except the approximation holds for every bounded Borel function $f$ on $X$.
:::

:::{prf:proof}
If $f$ is convex, then $\mu_x(f)=\hat f(x)$ by {prf:ref}`thm-choquet-meyer`. This function is affine and upper semicontinuous, so the formula is
{prf:ref}`prop-semicontinuous-barycentre`. The general case follows by {prf:ref}`lem-affine-separation`(1), since
$|\mu_x(f)-\mu_x(g)|\leq\|f-g\|$. If $X$ is metrizable, the bounded Borel functions are the smallest set of functions that contains $C(X)$ and the pointwise limits of its
uniformly bounded sequences, and the statements pass to such limits.
:::

:::{prf:proposition}
:label: prop-probability-simplex

Let $K$ be a nonempty compact Hausdorff space. Then $P(K)$ is a Bauer simplex, and $t\mapsto\delta_t$ is a homeomorphism of $K$ onto
$\operatorname{ext}P(K)$.
:::

:::{prf:proof}
The map $t\mapsto\delta_t$ is continuous and injective, so it is a homeomorphism of $K$ onto a compact set $D\subseteq P(K)$. If $\mu\in P(K)$ were not in the
closed convex hull of $D$, then by {prf:ref}`thm-separation` and {prf:ref}`prop-weak-continuous-functionals` there would be $f\in C(K)$ with $\mu(f)>\sup_tf(t)$. So $P(K)$ is this hull, and
$\operatorname{ext}P(K)\subseteq D$ by {prf:ref}`thm-milman`. If $\delta_t=s\mu+(1-s)\nu$ with $0<s<1$ and $\mu,\nu\in P(K)$, then
$\mu(\{t\})=\nu(\{t\})=1$, so $\delta_t$ is extreme. Hence $\operatorname{ext}P(K)=D$ is closed.

Let $\lambda$ be a maximal probability measure on $P(K)$ with barycentre $\mu$. By {prf:ref}`thm-choquet-bishop-de-leeuw`(3) it is carried by
$D$, so it is the image of some $m\in P(K)$ under $t\mapsto\delta_t$. For $f\in C(K)$ the function $\nu\mapsto\nu(f)$ is in $A(P(K))$, so
$\mu(f)=\int\nu(f)\,d\lambda(\nu)=m(f)$. So $m=\mu$, and $\mu$ determines $\lambda$.
:::

:::{prf:theorem}
:label: thm-simplex-compact-extreme

Let $X$ be a Choquet simplex and $L$ a nonempty compact subset of $\operatorname{ext}X$. The barycentre map is an affine homeomorphism of
$P(L)$ onto the closed convex hull of $L$, and this hull is a face of $X$. In particular a Bauer simplex $X$ is affinely homeomorphic to
$P(\operatorname{ext}X)$.
:::

:::{prf:proof}
By {prf:ref}`thm-barycentre` the barycentre map is continuous on $P(L)$, it preserves convex combinations, and its image is the closed convex hull of $L$.
The measures in $P(L)$ are maximal by {prf:ref}`prop-maximal-measures`(3), so $\mu=\mu_{r(\mu)}$ for $\mu\in P(L)$ and the map is
injective. As $P(L)$ is compact, it is a homeomorphism onto its image. If $r(\mu)=ty+(1-t)z$ with $\mu\in P(L)$, $y,z\in X$, and $0<t<1$, then
$\mu=t\mu_y+(1-t)\mu_z$ by {prf:ref}`thm-choquet-meyer`. So $\mu_y$ and $\mu_z$ are carried by $L$, and $y$ and $z$ are in the image. The last
statement follows from {prf:ref}`thm-krein-milman`.
:::

:::{prf:theorem} Closed faces of simplices
:label: thm-simplex-faces

Let $F$ be a nonempty closed convex face of a compact convex set $X$.

1. If $\mu\in P(X)$ and $r(\mu)\in F$, then $\mu$ is carried by $F$.
2. If $X$ is a Choquet simplex, then so is $F$, and $\operatorname{ext}F=F\cap\operatorname{ext}X$. For $x\in F$ the maximal probability
   measure on $F$ with barycentre $x$ is $\mu_x$.
3. Let $X$ be a Choquet simplex, $a\in A(F)$, and $w_1,\dots,w_n\in A(X)$, $n\geq1$, with $w_i\geq0$ on $X$ and $0\leq a\leq w_i$ on $F$ for
   all $i$. Then $a$ has an extension $b\in A(X)$ with $0\leq b\leq w_i$ for all $i$. So every $a\in A(F)$ has an extension
   $b\in A(X)$ with $\min a\leq b\leq\max a$.
:::

:::{prf:proof}
(1) Suppose that $\mu(X\setminus F)>0$. By regularity there is a compact set $C\subseteq X\setminus F$ with $\mu(C)>0$. It is covered by finitely many closed
convex subsets of $X$ that are disjoint from $F$, and one of these, $W$ say, has $s=\mu(W)>0$. If $s=1$, then $r(\mu)\in W$ by
{prf:ref}`thm-barycentre`(3), a contradiction. Otherwise $\mu=s\mu_1+(1-s)\mu_2$ with $\mu_1,\mu_2\in P(X)$ and $\mu_1$ carried by $W$. Since
$r(\mu)=s\,r(\mu_1)+(1-s)r(\mu_2)$ is in the face $F$, $r(\mu_1)\in F\cap W$, a contradiction.

(2) The statement on extreme points holds for every convex face. Let $\nu$ be a maximal probability measure on $F$ with barycentre $x$, and let $\nu'$ be a maximal measure on
$X$ with $\nu\prec\nu'$. Then $r(\nu')=x$, so $\nu'=\mu_x$, and it is carried by $F$ by (1). By {prf:ref}`lem-affine-dual`(3) the
restrictions of the functions in $A(X)$ are dense in $A(F)$. By {prf:ref}`lem-affine-separation`(3) and compactness, every continuous convex function on $F$ is a uniform limit of
maxima of finitely many functions in $A(F)$, and so also of restrictions of continuous convex functions on $X$. So $\nu\prec\nu'$ also holds on $F$, and $\nu=\nu'=\mu_x$.

(3) Let $w=\min_iw_i$. Let $u$ be $a$ on $F$ and $0$ on $X\setminus F$, and let $v$ be $a$ on $F$ and $w$ on $X\setminus F$. Then $u\leq v$. As
$F$ is closed and $0\leq a\leq w$ on $F$, $u$ is upper semicontinuous and $v$ is lower semicontinuous. Let $x=ty+(1-t)z$ with $0<t<1$. If
$x\in F$, then $y,z\in F$, and $u(x)=tu(y)+(1-t)u(z)$, $v(x)=tv(y)+(1-t)v(z)$. If $x\notin F$, then $u(x)=0\leq tu(y)+(1-t)u(z)$ and
$v(x)=w(x)\geq tw(y)+(1-t)w(z)\geq tv(y)+(1-t)v(z)$. So $u$ is convex and $v$ is concave, and {prf:ref}`thm-edwards`(2) gives $b$. The second statement
follows from the first one for $a-\min a$ and the constant function $w_1=\max a-\min a$.
:::

:::{prf:proposition}
:label: prop-simplex-inverse-limit

Let $(X_n)_{n\geq0}$ be Choquet simplices and $\pi_n\colon X_{n+1}\to X_n$ continuous surjective maps that preserve convex
combinations. Then the inverse limit

$$
\varprojlim X_n=\Bigl\{(x_n)\in\prod_{n\geq0}X_n:\pi_n(x_{n+1})=x_n\text{ for all }n\Bigr\}
$$

is a Choquet simplex, and its coordinate maps to the $X_n$ are surjective. If every $X_n$ is metrizable, then so is the inverse limit.
:::

:::{prf:proof}
Let $X$ be the inverse limit. It is a compact convex set, and its coordinate maps $\rho_n\colon X\to X_n$ are surjective, because one can choose preimages one after the other.
The functions $a\circ\rho_n$ with $n\geq0$ and $a\in A(X_n)$ form a linear subspace of $A(X)$, since $a\circ\rho_n=a\circ\pi_n\circ\rho_{n+1}$. It contains the constants and
separates the points, so it is dense by {prf:ref}`lem-affine-dual`(3). Let $a_1,a_2,b_1,b_2\in A(X)$ and $\delta>0$ with $a_i+4\delta\leq b_j$ for all $i$ and $j$. There are $n$ and
$a_i',b_j'\in A(X_n)$ such that $a_i'\circ\rho_n$ and $b_j'\circ\rho_n$ differ from $a_i$ and $b_j$ by less than $\delta$. As $\rho_n$ is onto,
$a_i'+\delta<b_j'-\delta$ on $X_n$. By {prf:ref}`thm-simplex-order` there is $c\in A(X_n)$ with $a_i'+\delta<c<b_j'-\delta$. Then
$a_i<c\circ\rho_n<b_j$, and $X$ is a Choquet simplex by {prf:ref}`thm-simplex-order`.
:::

:::{prf:theorem} Lazar–Lindenstrauss theorem
:label: thm-lazar-lindenstrauss

Every metrizable Choquet simplex $X$ that is not contained in an affine subspace of finite dimension is affinely homeomorphic to the inverse limit of a sequence
$\pi_n\colon\Delta_{n+1}\to\Delta_n$, $n\geq0$, of surjective maps that preserve convex combinations.
:::

:::{prf:theorem} Retractions onto metrizable faces
:label: thm-face-retraction

Let $X$ be a Choquet simplex and $F$ a nonempty closed convex face of $X$ that is metrizable. There is a continuous map $q\colon X\to F$ that preserves
convex combinations and satisfies $q(x)=x$ for all $x\in F$.
:::

:::{prf:proof}
By {prf:ref}`thm-simplex-faces`(2), $F$ is a Choquet simplex. Suppose first that it is not contained in an affine subspace of finite dimension. By
{prf:ref}`thm-lazar-lindenstrauss` we may assume that $F=\varprojlim\Delta_n$ for maps $\pi_n$ as there. The preimage under $\pi_n$ of a vertex of
$\Delta_n$ is a nonempty closed convex face of $\Delta_{n+1}$, so it contains a vertex of $\Delta_{n+1}$ by {prf:ref}`thm-krein-milman`. After successive permutations of the coordinates we
have $\pi_n(v_i)=v_i$ for $i\leq n$ and $\pi_n(v_{n+1})=(c_0,\dots,c_n)\in\Delta_n$, where the $c_i$ depend on $n$. Let $h_0^n,\dots,h_n^n\in A(F)$ be the
coordinates of the map $\rho_n\colon F\to\Delta_n$. Then $h_i^n\geq0$, $\sum_ih_i^n=1$, and

$$
h_i^n=h_i^{n+1}+c_ih_{n+1}^{n+1}\qquad(0\leq i\leq n).
$$

We construct by recursion $w_0^n,\dots,w_n^n\in A(X)$ with $w_i^n\geq0$, $\sum_iw_i^n=1$, $w_i^n=h_i^n$ on $F$, and $w_i^n=w_i^{n+1}+c_iw_{n+1}^{n+1}$ for
$i\leq n$. Let $w_0^0=1$. Given the functions $w_i^n$, we have $0\leq c_ih_{n+1}^{n+1}\leq h_i^n=w_i^n$ on $F$. By
{prf:ref}`thm-simplex-faces`(3) there is an extension $w=w_{n+1}^{n+1}\in A(X)$ of $h_{n+1}^{n+1}$ with $w\geq0$ and $w\leq c_i^{-1}w_i^n$ for the
$i$ with $c_i>0$. The functions $w$ and $w_i^{n+1}=w_i^n-c_iw$, $i\leq n$, have the required properties, since $\sum_ic_i=1$.

Let $q_n(x)=(w_0^n(x),\dots,w_n^n(x))$. The maps $q_n\colon X\to\Delta_n$ are continuous, they preserve convex combinations, and
$\pi_n\circ q_{n+1}=q_n$ and $q_n=\rho_n$ on $F$. So $q(x)=(q_n(x))_n$ has the required properties.

If $F$ is contained in an affine subspace of finite dimension, we may assume that $F=\Delta_m$ by {prf:ref}`prop-finite-simplices`. Then the same argument applies to the finite sequence of the
maps $\pi_n\colon\Delta_{n+1}\to\Delta_n$ with $\pi_n(v_i)=v_i$ for $i\leq n$ and $\pi_n(v_{n+1})=v_n$, $n<m$, and $q=q_m$.
:::

The theorem can fail if $F$ is not metrizable.

(sec-choquet-function-spaces)=
## Function spaces

:::{prf:definition} Function spaces and Choquet boundaries
:label: def-function-space

Let $K$ be a nonempty compact Hausdorff space. A *function space* on $K$ is a linear subspace $H$ of the space $C(K)$ of continuous real
functions that contains the constants and separates the points of $K$. Its *state space* is the set

$$
S(H)=\{\varphi\in H^*:\|\varphi\|=\varphi(1)=1\}
$$

with the weak* topology. A measure $\mu\in P(K)$ *represents* $\varphi\in S(H)$ if $\mu(h)=\varphi(h)$ for all $h\in H$. By the
Hahn–Banach theorem and {prf:ref}`thm-riesz-representation` every $\varphi\in S(H)$ is the restriction to $H$ of some $\mu\in M(K)$ with
$|\mu|(K)=1=\mu(K)$, so it is represented by an element of $P(K)$. Hence $S(H)$ is the image of $P(K)$ under the restriction map, and it is a compact convex set. For $t\in K$ let
$\varepsilon_t\in S(H)$ be the evaluation $h\mapsto h(t)$. The *Choquet boundary* $\operatorname{Ch}_H(K)$ is the set of the
points $t\in K$ such that $\delta_t$ is the only element of $P(K)$ that represents $\varepsilon_t$.
:::

For a compact convex set $X$ the space $A(X)$ is a function space on $X$. By {prf:ref}`lem-affine-dual`(1), $x\mapsto\varepsilon_x$ is an affine homeomorphism of $X$ onto
$S(A(X))$, and the Choquet boundary is $\operatorname{ext}X$ by {prf:ref}`thm-bauer-extreme-points`.

:::{prf:theorem}
:label: thm-choquet-boundary

Let $H$ be a function space on a nonempty compact Hausdorff space $K$.

1. The map $t\mapsto\varepsilon_t$ is a homeomorphism of $K$ onto a closed subset of $S(H)$ whose closed convex hull is $S(H)$, and
   $\operatorname{ext}S(H)=\{\varepsilon_t:t\in\operatorname{Ch}_H(K)\}$.
2. Every $\varphi\in S(H)$ is represented by a measure $\mu\in P(K)$ such that $\mu(G)=0$ for every set $G\subseteq K$ that is a $G_\delta$ set or a Baire set and is disjoint
   from $\operatorname{Ch}_H(K)$. If $K$ is metrizable, then $\operatorname{Ch}_H(K)$ is a $G_\delta$ set and $\mu(\operatorname{Ch}_H(K))=1$.
3. Every $h\in H$ attains its maximum on $K$ at a point of $\operatorname{Ch}_H(K)$.

:::

:::{prf:proof}
(1) The map $\varepsilon\colon t\mapsto\varepsilon_t$ is continuous and injective, so it is a homeomorphism onto a compact set. For $\mu\in P(K)$ let
$\varepsilon_*\mu$ be its image, a probability measure on $S(H)$ that is carried by $\varepsilon(K)$. The functions $\varphi\mapsto\varphi(h)$, $h\in H$, are in $A(S(H))$ and
separate the points of $S(H)$. So $\mu$ represents $\varphi$ if and only if $r(\varepsilon_*\mu)=\varphi$. Every $\varphi\in S(H)$ is represented by some $\mu\in P(K)$. By {prf:ref}`thm-barycentre`(3), $S(H)$ is the closed
convex hull of $\varepsilon(K)$, and $\operatorname{ext}S(H)\subseteq\varepsilon(K)$ by {prf:ref}`thm-milman`.

If $\varepsilon_t$ is extreme and $\mu$ represents it, then $\varepsilon_*\mu$ is the point mass at $\varepsilon_t$ by {prf:ref}`thm-bauer-extreme-points`, so $\mu=\delta_t$.
Conversely let $t\in\operatorname{Ch}_H(K)$ and $\varepsilon_t=s\varphi+(1-s)\psi$ with $0<s<1$ and $\varphi,\psi\in S(H)$. If $\mu$ and $\nu$ represent $\varphi$ and $\psi$, then
$s\mu+(1-s)\nu$ represents $\varepsilon_t$ and is equal to $\delta_t$. So $\mu=\nu=\delta_t$ and $\varphi=\psi$.

(2) Let $\lambda$ be a maximal probability measure on $S(H)$ with barycentre $\varphi$ ({prf:ref}`thm-maximal-existence`). By (1) and {prf:ref}`thm-choquet-bishop-de-leeuw`(3) it is carried by
$\varepsilon(K)$, so $\lambda=\varepsilon_*\mu$ for some $\mu\in P(K)$, and $\mu$ represents $\varphi$. Let $G\subseteq K$ be a $G_\delta$ set
disjoint from $\operatorname{Ch}_H(K)$. Then $\varepsilon(K\setminus G)$ is a countable union of closed sets that contains
$\operatorname{ext}S(H)$, so it carries $\lambda$ by {prf:ref}`thm-choquet-bishop-de-leeuw`(1), and $\mu(G)=0$. For a Baire set $B$ disjoint from
$\operatorname{Ch}_H(K)$ this gives $\mu(F)=0$ for all closed $G_\delta$ sets $F\subseteq B$, so $\mu(B)=0$ by {prf:ref}`lem-regular-measures`(2). If $K$ is metrizable, then $H$ is separable and $S(H)$ is metrizable, so
$\operatorname{ext}S(H)$ is a $G_\delta$ set by {prf:ref}`prop-extreme-points-gdelta` and carries $\lambda$ by {prf:ref}`thm-choquet-representation`.

(3) The set of the $\varphi\in S(H)$ at which $\varphi\mapsto\varphi(h)$ attains its maximum is a closed convex face of $S(H)$. By {prf:ref}`thm-krein-milman` it contains
an extreme point of $S(H)$, which is $\varepsilon_t$ for some $t\in\operatorname{Ch}_H(K)$ by (1). Then $h(t)\geq\varepsilon_s(h)=h(s)$ for all $s\in K$.
:::

% history

Choquet announced the theory in three notes of 1956 on convex cones with a compact base, one on
the uniqueness and two on the existence of integral representations by extreme points
({cite}`Choquet1956Unicite`; {cite}`Choquet1956Existence`). They treated under one point of view
several representations known from analysis, such as those of completely monotone functions, of
continuous positive definite functions, and of positive harmonic functions. Among the motives was
Martin's representation of positive harmonic functions (Section 3.12 of
{cite}`LukesMalyNetukaSpurny2010`). The notes also contain the general notion of a simplex,
defined by intersections of homothetic copies, and the theorem that in a simplex the
representing measure on the extreme points is unique. The proof of
{prf:ref}`thm-choquet-representation` by a strictly convex continuous function, with
{prf:ref}`prop-extreme-points-gdelta`, is Hervé's, of 1961 {cite:p}`Herve1961`. That extreme
points are the points with only one representing measure was announced by Bauer in 1958
{cite:p}`Bauer1958`; the characterisation of the simplices with a closed set of extreme points
is also due to Bauer, in 1961 {cite:p}`Bauer1961`. For these credits see the notes to Sections
I.2, I.4, II.3, and II.4 in the book of Alfsen {cite:p}`Alfsen1971`.

Bishop and de Leeuw removed the hypothesis of metrizability in 1959. They introduced maximal
measures, obtained from Zorn's lemma, for the preorder given by the squares of continuous affine
functions (Theorems 5.3 and 5.6 of {cite}`BishopDeLeeuw1959`), and they defined the Choquet
boundary of a space of continuous functions. Every measure that is maximal for their preorder is
maximal for the order of {prf:ref}`def-choquet-order` (Exercise 3.117 of
{cite}`LukesMalyNetukaSpurny2010`), which was introduced by Choquet in 1960
{cite:p}`Choquet1960`. {prf:ref}`thm-mokobodzki` is due to Mokobodzki {cite:p}`Mokobodzki1962`,
and {prf:ref}`lem-sequence-maximum` to Meyer (Section I.4 of {cite}`Alfsen1971`).

Bishop and de Leeuw also gave examples in which the extreme points do not form a Borel set
(Section VII of {cite}`BishopDeLeeuw1959`; Section 2 of {cite}`FonfLindenstraussPhelps2001`).
From their idea come the maximal measures that are not carried by a Borel set of extreme points
(Propositions I.4.15 and I.4.16 of {cite}`Alfsen1971`) and those that are carried by a compact
set without extreme points (Example 3.82 and Proposition 4.28 of
{cite}`LukesMalyNetukaSpurny2010`). The affine function of the second Baire class for which the
barycentre formula fails is an example of Choquet (Example I.2.10 of {cite}`Alfsen1971`).

The characterisation of simplices by envelopes, {prf:ref}`thm-choquet-meyer`, was published by
Choquet and Meyer in 1963, after seminar notes of both {cite:p}`ChoquetMeyer1963`. Edwards proved
{prf:ref}`thm-edwards` in 1965 {cite:p}`Edwards1965`. The weaker interpolation property in
{prf:ref}`thm-simplex-order` had been shown to characterise simplices by Lindenstrauss in 1964
and, independently, by Semadeni in 1965 ({cite}`Lindenstrauss1964`; {cite}`Semadeni1965`).
Inverse limits of simplices were studied in 1968 by Jellett and by Davies and Vincent-Smith
({cite}`Jellett1968`; {cite}`DaviesVincentSmith1968`). In the same year Lazar obtained the
retractions of {prf:ref}`thm-face-retraction` from a theorem on affine selections
{cite:p}`Lazar1968`; a face that is not metrizable need not have one (Remark after Corollary
3.20 of {cite}`FonfLindenstraussPhelps2001`). Lazar and Lindenstrauss represented the metrizable
simplices as inverse limits in 1971, in a study of the Banach spaces whose duals are $L^1$
spaces {cite:p}`LazarLindenstrauss1971`.

The text follows the book of Alfsen {cite:p}`Alfsen1971` and the more general account for
function spaces by Lukeš, Malý, Netuka, and Spurný {cite:p}`LukesMalyNetukaSpurny2010`; for
simplices see also the survey of Fonf, Lindenstrauss, and Phelps
{cite:p}`FonfLindenstraussPhelps2001`. Alfsen defines a simplex by the lattice property of
{prf:ref}`thm-simplex-order`(3).

% formalisation-note

The formalisation links on this page point to Tau Ceti, to the file
`TauCeti/MeasureTheory/Constructions/Baire/Basic.lean`. Of the theory of this page, only the
$\sigma$-algebra of the Baire sets was found. Barycentres of measures on compact convex
sets, maximal measures, and Choquet simplices were not found in either library; the theorem
of Krein and Milman is there (see {prf:ref}`thm-krein-milman`).
