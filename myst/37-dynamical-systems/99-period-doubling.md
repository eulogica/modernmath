(sec-period-doubling)=
# Period doubling and the fixed-point index

A period doubling is a change in a family of maps that depends on one real parameter: at a certain value of the parameter an orbit of period
two branches off from a fixed point. The typical cause is that an eigenvalue of the derivative at the fixed point passes through $-1$. For
example, the map $x\mapsto ax(1-x)$ of the real line has for $a>1$ the fixed point $1-\frac1a$, where its derivative is $2-a$. For $1<a<3$
this fixed point is attracting, that is, the derivative has an absolute value less than $1$. If $a$ increases through $3$, the fixed point
becomes repelling, and an attracting orbit of period two appears close to it.

This page contains, as its main results, the theorem that a family $f_\mu(x)$ of functions of one real variable, of class $C^3$ in
$(\mu,x)$, undergoes a period doubling if the derivative at the fixed point passes through $-1$ with nonzero speed and a certain combination
of the second and the third derivative is not zero ({prf:ref}`thm-flip-bifurcation`); and, for a period doubling in a space of finite
dimension, an identity between the signs of certain determinants at the fixed point and along the new orbit, which implies, if none of these
determinants is zero, that the sign of $\det(1+P)$ changes, where $P$ is the derivative at the fixed point
({prf:ref}`thm-signs-at-a-period-doubling`). The identity comes from the fixed-point index, an integer that counts the fixed points of a
continuous map with signs and does not change if the map is deformed and the fixed points stay in a compact set.

It also contains the definition of a period doubling ({prf:ref}`def-period-doubling`); examples on the real line, among them the maps
$x\mapsto ax(1-x)$ ({prf:ref}`ex-period-doubling`); the definition of the fixed-point index in spaces of finite dimension
({prf:ref}`def-fixed-point-index`), its additivity, its homotopy invariance, and its value for nondegenerate fixed points
({prf:ref}`thm-properties-of-the-fixed-point-index`), a formula for functions on an interval ({prf:ref}`prop-index-on-an-interval`), and
examples ({prf:ref}`ex-fixed-point-indices`); the equality of the indices of maps that are uniformly close to each other
({prf:ref}`thm-index-of-nearby-maps`); the number, counted with signs, of the periodic points of a map that is perturbed near one point of
an orbit ({prf:ref}`thm-index-of-local-perturbations`); and the eigenvalues before and after a period doubling
({prf:ref}`cor-eigenvalues-at-a-period-doubling`).

**Conventions.** The letter $E$ denotes a real normed space of finite dimension $n\geq0$, and $1$ is the identity map of $E$. We write
$\mathrm{Fix}(f)$ for the set of the fixed points of a map $f$ and $\mathrm{Per}_2(f)$ for the set of the points $x$ with $f(f(x))=x$.
Nondegenerate fixed points and their signs $\sigma_f(x)=\operatorname{sgn}\det(1-Df(x))$ are those of
{prf:ref}`def-nondegenerate-fixed-point`. They are used also for maps $f\colon U\to E$ that are defined only on an open set $U\subseteq E$,
because the definition and the statements about them that are cited here concern only the values of $f$ near the fixed points. Homology is
singular homology with coefficients in $\mathbb{Z}$, and for a subset $A$ of a space $X$ we write $H_n(X|A)=H_n(X,X\setminus A)$ and
$H_n(X|x)=H_n(X|\{x\})$ ({prf:ref}`def-relative-homology`).

(sec-pd-one-variable)=
## Period doublings and functions of one variable

The following definition describes a period doubling without derivatives. It considers the family only at the beginning and at the end and
demands that no point of period two enters or leaves the set $U$ in the meantime.

:::{prf:definition} Period doubling
:label: def-period-doubling

Let $X$ be a topological space, let $\varphi\colon[0,1]\times X\to X$ be a continuous map, and write $\varphi_t(x)=\varphi(t,x)$. Let
$U\subseteq X$ be an open set, and let $p_0,p_1,q\in X$. The family $(\varphi_t)$ undergoes a *period doubling* on $U$, from the fixed point
$p_0$ of $\varphi_0$ to the fixed point $p_1$ and the orbit $\{q,\varphi_1(q)\}$ of $\varphi_1$, if the following conditions hold.

1. The set of all $(t,x)\in[0,1]\times U$ with $\varphi_t(\varphi_t(x))=x$ is compact.
1. We have $\varphi_0(p_0)=p_0$ and $\mathrm{Per}_2(\varphi_0)\cap U=\{p_0\}$.
1. We have $\varphi_1(p_1)=p_1$, $\varphi_1(q)\neq q$, and $\mathrm{Per}_2(\varphi_1)\cap U=\{p_1,q,\varphi_1(q)\}$.
:::

A period doubling is also called a flip bifurcation. For functions of one variable it occurs, under two further conditions, if the
derivative at a fixed point passes through $-1$. Let $f(\mu,x)$ be a function of class $C^1$ of two real variables, and write
$f_\mu(x)=f(\mu,x)$. If $x_0$ is a fixed point of $f_{\mu_0}$ with $f_{\mu_0}'(x_0)=-1$, then it is nondegenerate, and it can be continued
to fixed points $\xi(\mu)$ of $f_\mu$ ({prf:ref}`thm-continuation-of-fixed-points`). It is degenerate as a point of period two.

:::{prf:theorem} Period doubling in one variable
:label: thm-flip-bifurcation

Let $W\subseteq\mathbb{R}^2$ be an open set, $f\colon W\to\mathbb{R}$ a function of class $C^3$, and $(\mu_0,x_0)\in W$ a point with
$f(\mu_0,x_0)=x_0$ and $\partial_2f(\mu_0,x_0)=-1$. Let $\xi$ be the function of class $C^3$ on a neighbourhood of $\mu_0$ with
$f(\mu,\xi(\mu))=\xi(\mu)$ and $\xi(\mu_0)=x_0$ that {prf:ref}`thm-continuation-of-fixed-points` gives, and let
$\lambda(\mu)=\partial_2f(\mu,\xi(\mu))$. Then

$$
\lambda'(\mu_0)=\partial_1\partial_2f(\mu_0,x_0)+\tfrac12\,\partial_1f(\mu_0,x_0)\,\partial_2^2f(\mu_0,x_0).
$$

Let

$$
s=\tfrac12\bigl(\partial_2^2f(\mu_0,x_0)\bigr)^2+\tfrac13\,\partial_2^3f(\mu_0,x_0),
$$

and suppose that $\lambda'(\mu_0)\neq0$ and $s\neq0$. Then there are open intervals $I$ with $\mu_0\in I$ and $J$ with $x_0\in J$ such that
for all $\mu\in I$ the function $f_\mu\circ f_\mu$ is defined on $J$, the point $\xi(\mu)$ is the only fixed point of $f_\mu$ in $J$, and
the following holds.

1. If $(\mu-\mu_0)\,\lambda'(\mu_0)\,s\geq0$, then $\xi(\mu)$ is the only point $x\in J$ with $f_\mu(f_\mu(x))=x$.
1. If $(\mu-\mu_0)\,\lambda'(\mu_0)\,s<0$, then there are exactly two more such points $q_-(\mu)$ and $q_+(\mu)$ in $J$. We have
   $q_-(\mu)<\xi(\mu)<q_+(\mu)$, the function $f_\mu$ exchanges $q_-(\mu)$ and $q_+(\mu)$, and both converge to $x_0$ as $\mu\to\mu_0$.
1. In the situation of (2) the number $(f_\mu\circ f_\mu)'(q_\pm(\mu))-1$ is not zero and has the sign of $-s$, and $\lambda(\mu)^2-1$ has
   the sign of $s$.
1. Let $W=\mathbb{R}^2$, and let $\mu_1,\mu_2\in I$ with $(\mu_1-\mu_0)\,\lambda'(\mu_0)\,s>0$ and $(\mu_2-\mu_0)\,\lambda'(\mu_0)\,s<0$.
   Then the family of the maps $\varphi_t=f_{(1-t)\mu_1+t\mu_2}$ with $0\leq t\leq1$ undergoes a period doubling on $J$, from the fixed
   point $\xi(\mu_1)$ to the fixed point $\xi(\mu_2)$ and the orbit $\{q_-(\mu_2),q_+(\mu_2)\}$.
:::

:::{prf:proof}
*Preparation.* The function $\xi$ exists by {prf:ref}`thm-continuation-of-fixed-points`, and in a neighbourhood of $(\mu_0,x_0)$ the
equation $f(\mu,x)=x$ holds only for $x=\xi(\mu)$. By the same theorem $\xi'(\mu_0)=\frac12\partial_1f(\mu_0,x_0)$, and the formula for
$\lambda'(\mu_0)$ follows by the chain rule ({prf:ref}`thm-chain-rule-normed`). For $(\mu,y)$ near $(\mu_0,0)$ let

$$
g(\mu,y)=f(\mu,\xi(\mu)+y)-\xi(\mu)\qquad\text{and}\qquad h(\mu,y)=g(\mu,g(\mu,y))-y.
$$

These functions are of class $C^3$, and $g(\mu,0)=0$, $\partial_2g(\mu,0)=\lambda(\mu)$, and $h(\mu,0)=0$. We have $f_\mu(f_\mu(x))=x$ if
and only if $h(\mu,x-\xi(\mu))=0$. Let

$$
H(\mu,y)=\int_0^1\partial_2h(\mu,ty)\,dt,\qquad\text{so that}\qquad h(\mu,y)=y\,H(\mu,y).
$$

By {prf:ref}`thm-integrals-with-parameter` we may differentiate twice under the integral. So the function $H$ has continuous partial
derivatives of the orders one and two, and it is of class $C^2$. The points of period two different from $\xi(\mu)$ correspond to the zeros
$(\mu,y)$ of $H$ with $y\neq0$.

*The derivatives of $H$ at $(\mu_0,0)$.* We have $H(\mu,0)=\partial_2h(\mu,0)=\lambda(\mu)^2-1$. So

$$
H(\mu_0,0)=0\qquad\text{and}\qquad\partial_1H(\mu_0,0)=-2\lambda'(\mu_0).
$$

Let $\beta=\frac12\partial_2^2f(\mu_0,x_0)$ and $\gamma=\frac16\partial_2^3f(\mu_0,x_0)$. By {prf:ref}`thm-taylor-peano` the function
$u(y)=g(\mu_0,y)$ satisfies $u(y)=-y+\beta y^2+\gamma y^3+o(y^3)$ for $y\to0$. Hence

$$
\begin{aligned}
u(u(y))&=-u(y)+\beta u(y)^2+\gamma u(y)^3+o(y^3)\\
&=y-\beta y^2-\gamma y^3+\beta(y^2-2\beta y^3)-\gamma y^3+o(y^3)\\
&=y-2(\beta^2+\gamma)y^3+o(y^3).
\end{aligned}
$$

Since $s=2(\beta^2+\gamma)$, we have $H(\mu_0,y)=-sy^2+o(y^2)$. So $\partial_2H(\mu_0,0)=0$ and $\partial_2^2H(\mu_0,0)=-2s$, because the
Taylor polynomial is unique ({prf:ref}`thm-taylor-peano`).

*The zeros of $H$.* Since $\partial_1H(\mu_0,0)\neq0$, the implicit function theorem ({prf:ref}`thm-implicit-function`(2)), applied to
$(y,\mu)\mapsto H(\mu,y)$, gives $\eta_1,\varepsilon>0$ and a function $M$ of class $C^2$ on $(-\varepsilon,\varepsilon)$ with values in
$(\mu_0-\eta_1,\mu_0+\eta_1)$ such that for $|\mu-\mu_0|<\eta_1$ and $|y|<\varepsilon$ we have $H(\mu,y)=0$ if and only if $\mu=M(y)$. We
have $M(0)=\mu_0$. We differentiate the equation $H(M(y),y)=0$ and obtain

$$
\partial_1H(M(y),y)\,M'(y)+\partial_2H(M(y),y)=0.
$$

We differentiate once more and find that

$$
M'(0)=0\qquad\text{and}\qquad M''(0)=-\frac{\partial_2^2H(\mu_0,0)}{\partial_1H(\mu_0,0)}=-\frac s{\lambda'(\mu_0)}.
$$

We make $\varepsilon$ smaller, so that on $(-\varepsilon,\varepsilon)$ the function $M''$ has the sign of $M''(0)$ and $\partial_1H(M(y),y)$
has the sign of $-\lambda'(\mu_0)$. Then $M'(y)$ has the sign of $M''(0)\,y$ for $y\neq0$. So $M$ is strictly monotone on $(-\varepsilon,0]$
and on $[0,\varepsilon)$ ({prf:ref}`thm-derivative-monotone`), and $M(y)-\mu_0$ has the sign of $M''(0)$, that is, of $-\lambda'(\mu_0)s$,
for all $y\neq0$. If $(\mu-\mu_0)\lambda'(\mu_0)s\geq0$, then the equation $M(y)=\mu$ has no solution $y\neq0$. If
$(\mu-\mu_0)\lambda'(\mu_0)s<0$, then it has at most one solution $y_+(\mu)$ in $(0,\varepsilon)$ and at most one solution $y_-(\mu)$ in
$(-\varepsilon,0)$. Let $0<\varepsilon'<\varepsilon$. If $\mu$ is on this side of $\mu_0$ and closer to $\mu_0$ than $M(\varepsilon')$ and
$M(-\varepsilon')$, then both solutions exist and lie in $(-\varepsilon',\varepsilon')$ by the intermediate value theorem
({prf:ref}`thm-intermediate-value-order`). So they converge to $0$ as $\mu\to\mu_0$.

*Conclusion.* We can take $\varepsilon$ so small that the functions $g$ and $h$ are defined for $|\mu-\mu_0|<\varepsilon$ and
$|y|<\varepsilon$, and that $0$ is the only solution $y$ of $g(\mu,y)=y$ there. Let $J=(x_0-\frac\varepsilon2,x_0+\frac\varepsilon2)$. If
the interval $I$ is sufficiently small, then for all $\mu\in I$ we have $|\xi(\mu)-x_0|<\frac\varepsilon2$, and in the case
$(\mu-\mu_0)\lambda'(\mu_0)s<0$ the numbers $y_\pm(\mu)$ exist, and

$$
q_\pm(\mu)=\xi(\mu)+y_\pm(\mu)\in J\qquad\text{and}\qquad|g(\mu,y_\pm(\mu))|<\varepsilon.
$$

For $x\in J$ we have $|x-\xi(\mu)|<\varepsilon$. This proves (1) and the first two claims of (2). Let $y=y_+(\mu)$ and $z=g(\mu,y)$. Then
$g(\mu,z)=y$. So $z\neq0$ and $z\neq y$, because $y\neq0$ and $0$ is the only fixed point, and $h(\mu,z)=g(\mu,y)-z=0$. Hence $z=y_-(\mu)$,
and $f_\mu$ exchanges $q_+(\mu)$ and $q_-(\mu)$.

(3) The derivative of $f_\mu\circ f_\mu$ at $\xi(\mu)+y$ is $1+\partial_2h(\mu,y)=1+H(\mu,y)+y\,\partial_2H(\mu,y)$. For $y=y_\pm(\mu)$ we
have $\mu=M(y)$ and $H(\mu,y)=0$, and the equation for $M'(y)$ above gives

$$
y\,\partial_2H(\mu,y)=-\partial_1H(\mu,y)\cdot y\,M'(y).
$$

The first factor on the right, $-\partial_1H(\mu,y)$, has the sign of $\lambda'(\mu_0)$, and $yM'(y)$ has the sign of $M''(0)$, which is
that of $-\lambda'(\mu_0)s$. So the product has the sign of $-s$. The function $\lambda^2-1$ vanishes at $\mu_0$ and has the derivative
$-2\lambda'(\mu_0)$ there. If $I$ is sufficiently small, then $\lambda(\mu)^2-1$ has the sign of $-(\mu-\mu_0)\lambda'(\mu_0)$ for
$\mu\in I$, $\mu\neq\mu_0$, and in the situation of (2) this is the sign of $s$.

(4) Conditions (2) and (3) of {prf:ref}`def-period-doubling` hold by (1) and (2). The pairs $(\mu,x)$ with $x\in J$, $f_\mu(f_\mu(x))=x$,
and $\mu$ in the closed interval with the end points $\mu_1$ and $\mu_2$ are the pairs $(\mu,\xi(\mu))$ with $\mu$ in this interval and the
pairs $(M(y),\xi(M(y))+y)$ with $y_-(\mu_2)\leq y\leq y_+(\mu_2)$, because $M$ is monotone on both sides of $0$. So they form a compact set.
Hence condition (1) of the definition holds as well.
:::

A fixed point is called *attracting* if the derivative at this point has an absolute value less than $1$, and *repelling* if the absolute
value is greater than $1$; for a point of period two the derivative of the second iterate is considered. By (3) the stability is exchanged.
If $s>0$, then the orbit of period two is attracting, because the derivative of $f_\mu\circ f_\mu$ on it is less than $1$ and close to $1$
for $\mu$ near $\mu_0$, and the fixed point $\xi(\mu)$ is repelling for these parameters. If $s<0$, the orbit is repelling, and the fixed
point is attracting. The number $s$ depends only on the function $f_{\mu_0}$, and $\lambda'(\mu_0)$ is the speed with which the derivative
at the fixed point passes through $-1$. Neither of the conditions $s\neq0$ and $\lambda'(\mu_0)\neq0$ can be omitted, as parts (3) and (4)
of the following example show.

The theorem can be applied to the iterates of the functions $f_\mu$ as well. Suppose that $x_0$ is a point of minimal period $k$ of
$f_{\mu_0}$ and that the family of the iterates $f_\mu^k$, which are defined near $x_0$ for $\mu$ near $\mu_0$, satisfies the hypotheses at
$(\mu_0,x_0)$. Then the points $q_-(\mu)$ and $q_+(\mu)$ of the theorem are exchanged by $f_\mu^k$, and so they belong to one orbit of
$f_\mu$. For $\mu$ near $\mu_0$ the minimal period of these points is $2k$: it divides $2k$, but not $k$, and it is not less than $k$,
because $q_-(\mu)$ and $q_+(\mu)$ converge to $x_0$ and $f_{\mu_0}^j(x_0)\neq x_0$ for $0<j<k$. So an orbit of period $2k$ branches off from
an orbit of period $k$.

:::{prf:example} Period doublings on the real line
:label: ex-period-doubling

1. Let $f_a(x)=ax(1-x)$ on $\mathbb{R}$ with $a>1$. The fixed points are $0$ and $\xi(a)=1-\frac1a$, and $f_a'(\xi(a))=\lambda(a)=2-a$. For
   $a=3$ we have $\lambda(3)=-1$, $\lambda'(3)=-1$, and $s=\frac12\cdot(-6)^2=18$. By {prf:ref}`thm-flip-bifurcation` an attracting orbit of
   period two appears near $\xi(3)=\frac23$ if $a$ increases through $3$. This can be verified directly. For $a\neq3$ the points of period
   two that are not fixed are the solutions of

   $$
   a^2x^2-a(a+1)x+(a+1)=0.
   $$

   The discriminant is $a^2(a+1)(a-3)$. So there are two such points $q$ and $q'$ for $a>3$, and none that is real for $1<a<3$. From
   $q+q'=\frac{a+1}a$ and $qq'=\frac{a+1}{a^2}$ we obtain

   $$
   (f_a\circ f_a)'(q)=a^2(1-2q)(1-2q')=1-(a-3)(a+1).
   $$

   This number decreases from $1$ to $-1$ while $a$ increases from $3$ to $1+\sqrt6$. In between the orbit of period two is attracting. At
   $a=1+\sqrt6$ the derivative of $f_a\circ f_a$ at its fixed point $q$ passes through $-1$ itself.
1. In (1) let $1<a_1<3<a_2$. While $a$ increases from $a_1$ to $a_2$, the family undergoes a period doubling on the interval $(0,1)$: by the
   formulas in (1) the points of period two in this interval are $\xi(a)$ and, for $a\geq3$, the points $q$ and $q'$, which depend
   continuously on $a$ and are both equal to $\xi(3)$ for $a=3$. These points are positive, because $q+q'$ and $qq'$ are positive, and they
   are less than $1$, because $f_a$ exchanges them and $f_a(x)\leq0$ for $x\geq1$.
1. Let $f_\mu(x)=-(1+\mu)x$ on $\mathbb{R}$. At the fixed point $0$ we have $\lambda(\mu)=-(1+\mu)$. So $\lambda(0)=-1$ and
   $\lambda'(0)=-1$, but $s=0$. For $0<|\mu|<1$ the only point of period two is $0$, and for $\mu=0$ all points have period two. No orbit of
   period two branches off, although the derivative passes through $-1$. If $\mu$ runs through an interval that contains $0$, then condition
   (1) of {prf:ref}`def-period-doubling` is not satisfied for any open neighbourhood $U$ of $0$, because for $\mu=0$ all points of $U$ have
   period two, and $U$ is not compact.
1. Let $f_\mu(x)=-(1+\mu^2)x+x^3$ on $\mathbb{R}$. At the fixed point $0$ we have $\lambda(\mu)=-(1+\mu^2)$. So $\lambda(0)=-1$ and $s=2$,
   but $\lambda'(0)=0$, and the derivative does not pass through $-1$. We have $f_\mu(\mu)=-\mu$ and $f_\mu(-\mu)=\mu$. So for every
   $\mu\neq0$ the points $\mu$ and $-\mu$ form an orbit of period two. As $\mu$ approaches $0$ from either side, this orbit shrinks to the
   fixed point $0$, and it is present on both sides.
:::

(sec-pd-index)=
## The fixed-point index

The fixed-point index $i(f)$ is an integer that counts the fixed points of a continuous map $f$ from an open subset of $E$ to $E$, provided
that they form a compact set. It has three properties: it is additive over disjoint open sets, it does not change if $f$ is deformed in such
a way that the fixed points stay in a compact set, and it is the sum of the signs of the fixed points if they are all nondegenerate
({prf:ref}`thm-properties-of-the-fixed-point-index`). Apart from the proof of this theorem, only these properties are used below, and not
the definition.

The fixed points of $f$ are the zeros of the map $x\mapsto x-f(x)$, and the index is the degree with which this map covers a neighbourhood
of $0$. The definition makes this precise by means of homology. Let $n\geq1$, and let $\mu$ be an orientation of the manifold $E$
({prf:ref}`def-orientation-manifold`). It exists because $E$ is homeomorphic to $\mathbb{R}^n$ ({prf:ref}`prop-orientations-coverings`(3)),
and $-\mu$ is the only other one. For every compact set $A\subseteq E$ there is exactly one element $\mu_A$ of $H_n(E|A)$ that is mapped to
$\mu_x\in H_n(E|x)$ for every $x\in A$ ({prf:ref}`lem-homology-compact-subset-manifold`(3)). Let $U\subseteq E$ be an open set with
$A\subseteq U$. Since $E$ is the union of the open sets $U$ and $E\setminus A$, the inclusion induces an isomorphism $H_n(U|A)\to H_n(E|A)$
({prf:ref}`thm-excision`(1)). We write $\mu^U_A$ for the element of $H_n(U|A)$ that is mapped to $\mu_A$.

:::{prf:definition} Fixed-point index
:label: def-fixed-point-index

Let $E$ be a real normed space of finite dimension $n$, let $U\subseteq E$ be an open set, and let $f\colon U\to E$ be a continuous map
whose set of fixed points is compact. The *fixed-point index* of $f$ is the integer $i(f)$ defined as follows.

1. If $n\geq1$, let $\mu$ be an orientation of $E$ and $K=\mathrm{Fix}(f)$. The map $x\mapsto x-f(x)$ is a map of pairs
   $\mathrm{id}-f\colon(U,U\setminus K)\to(E,E\setminus\{0\})$, and $i(f)$ is the integer with

   $$
   (\mathrm{id}-f)_*(\mu^U_K)=i(f)\,\mu_0\qquad\text{in }H_n(E|0).
   $$

   This integer exists and is unique, because $\mu_0$ generates $H_n(E|0)\cong\mathbb{Z}$ ({prf:ref}`prop-local-homology-manifolds`(1)).
1. If $n=0$, then $i(f)=1$ for $U=E$ and $i(f)=0$ for $U=\emptyset$.
:::

The integer $i(f)$ does not depend on the orientation, because both sides of the equation change their signs if $\mu$ is replaced by $-\mu$.
The *index of an isolated fixed point* $x$ is the index of the restriction of $f$ to an open neighbourhood of $x$ that contains no other
fixed point. By part (1) of the next theorem it does not depend on the neighbourhood.

:::{prf:theorem} Properties of the fixed-point index
:label: thm-properties-of-the-fixed-point-index

Let $E$ be a real normed space of finite dimension and $U\subseteq E$ an open set.

1. Let $f\colon U\to E$ be a continuous map with a compact set of fixed points, and let $V_1,\dots,V_r$ with $r\geq0$ be pairwise disjoint
   open subsets of $U$ that together contain all fixed points of $f$. Then the maps $f|_{V_j}$ have compact sets of fixed points, and

   $$
   i(f)=\sum_{j=1}^r i(f|_{V_j}).
   $$

   In particular $i(f)=0$ if $f$ has no fixed point, and $i(f)=i(f|_V)$ for every open set $V\subseteq U$ that contains all fixed points of
   $f$.
1. Let $h\colon[0,1]\times U\to E$ be a continuous map, and write $h_t(x)=h(t,x)$. If the set of all $(t,x)\in[0,1]\times U$ with $h_t(x)=x$
   is compact, then $i(h_0)=i(h_1)$.
1. Let $f\colon U\to E$ be a continuous map whose set of fixed points is compact, and let every fixed point of $f$ be nondegenerate. Then
   $\mathrm{Fix}(f)$ is finite, and

   $$
   i(f)=\sum_{x\in\mathrm{Fix}(f)}\sigma_f(x).
   $$
:::

:::{prf:proof}
For $n=0$ all claims are clear. Let $n\geq1$. We use two properties of the elements $\mu^U_A$, where $A$ is compact and $U$ is open with
$A\subseteq U$. If $A'\subseteq A$ is compact, then $H_n(U|A)\to H_n(U|A')$ maps $\mu^U_A$ to $\mu^U_{A'}$. If $U'\subseteq U$ is open with
$A\subseteq U'$, then $H_n(U'|A)\to H_n(U|A)$ maps $\mu^{U'}_A$ to $\mu^U_A$. Both follow from the uniqueness of $\mu_{A'}$ and $\mu_A$,
because $H_n(U|A)\to H_n(E|A)$ is an isomorphism for every such $A$ and $U$ ({prf:ref}`thm-excision`(1)). The first property shows that the
index can be computed with every compact set $A$ with $\mathrm{Fix}(f)\subseteq A\subseteq U$, that is,

$$
(\mathrm{id}-f)_*(\mu^U_A)=i(f)\,\mu_0.
$$

(1) Let $K=\mathrm{Fix}(f)$ and $K_j=K\cap V_j$. This is the complement in $K$ of the union of the other sets $V_l$, and so it is compact
({prf:ref}`prop-compact-sets`(2)). The inclusion of $V_j$ in $U$ maps $V_j\setminus K_j$ to $U\setminus K$. Let $\nu_j\in H_n(U|K)$ be the
image of $\mu^{V_j}_{K_j}$. For $x\in K_j$ the image of $\nu_j$ in $H_n(E|x)$ is $\mu_x$. For $x\in K_l$ with $l\neq j$ it is $0$, because
it comes from $H_n(V_j,V_j)=0$. So $\nu_1+\dots+\nu_r$ and $\mu^U_K$ have the same image in $H_n(E|x)$ for every $x\in K$. By
{prf:ref}`lem-homology-compact-subset-manifold`(2) their images in $H_n(E|K)$ are equal, and so they are equal. We apply $(\mathrm{id}-f)_*$
and obtain the formula. For $r=0$ it says that $i(f)=0$, since $K=\emptyset$ and $H_n(U,U)=0$.

(2) The projection $A$ of the given set to $U$ is compact. It contains $\mathrm{Fix}(h_t)$ for every $t$, and $\mathrm{Fix}(h_t)$ is closed
in $U$, hence compact. The homotopy $(x,t)\mapsto x-h_t(x)$ maps $(U\setminus A)\times[0,1]$ to $E\setminus\{0\}$. By
{prf:ref}`prop-relative-homology`(2) we have $(\mathrm{id}-h_0)_*(\mu^U_A)=(\mathrm{id}-h_1)_*(\mu^U_A)$, and since $\mathrm{Fix}(h_0)$ and
$\mathrm{Fix}(h_1)$ are contained in $A$, this is the equation $i(h_0)\,\mu_0=i(h_1)\,\mu_0$.

(3) *Reduction to linear maps.* The set $\mathrm{Fix}(f)$ is finite by {prf:ref}`prop-nondegenerate-fixed-points-are-isolated`(2). By (1) it
suffices to show that for every $x\in\mathrm{Fix}(f)$ there is an open neighbourhood $V$ of $x$ in $U$ without further fixed points such
that $i(f|_V)=\sigma_f(x)$. Let $T=Df(x)$, $m=\|(1-T)^{-1}\|$, and let $0<\varepsilon<\frac1m$. There is an open ball $V\subseteq U$ with
the centre $x$ such that $\rho(y)=f(y)-x-T(y-x)$ satisfies $\|\rho(y)\|\leq\varepsilon\|y-x\|$ for $y\in V$. For $t\in[0,1]$ and $y\in V$
let $h_t(y)=x+T(y-x)+t\rho(y)$. Then

$$
\|y-h_t(y)\|=\|(1-T)(y-x)-t\rho(y)\|\geq\bigl(\tfrac1m-\varepsilon\bigr)\|y-x\|.
$$

So $x$ is the only fixed point of $h_t$ for every $t$. By (2) the index of $f|_V=h_1$ is equal to that of $h_0$, and by (1) it is equal to
the index of $y\mapsto x+T(y-x)$ on $E$. The maps $y\mapsto tx+T(y-tx)$ with $0\leq t\leq1$ have the only fixed points $tx$. So by (2) this
index is equal to $i(T)$.

*Linear maps.* For an invertible linear map $S\colon E\to E$ let $j(S)=i(1-S)$. The only fixed point of $1-S$ is $0$, and so

$$
S_*(\mu_0)=j(S)\,\mu_0\qquad\text{for }S_*\colon H_n(E|0)\to H_n(E|0).
$$

Hence $j(1)=1$ and $j(SS')=j(S)\,j(S')$. By (2) we have $j(S_0)=j(S_1)$ if $S_0$ and $S_1$ are joined by a continuous path of invertible
linear maps $S_t$, because $1-S_t$ has the only fixed point $0$. We have to show that $j(S)=\operatorname{sgn}\det S$. We identify $E$ with
$\mathbb{R}^n$ by means of a basis and regard $S$ as a matrix. By {prf:ref}`thm-reduction-by-transvections` there is a diagonal matrix $D$
such that $S$ is the product of $D$ and of transvections. The entries $d_1,\dots,d_n$ of $D$ are different from $0$, and
$\det S=d_1\cdots d_n$. A transvection $1+c\,e_{kl}$ is joined to $1$ by the path $1+tc\,e_{kl}$. So $j(S)=j(D)$. We can also deform each
$d_k$ to $\operatorname{sgn}(d_k)$ without passing through $0$. Therefore $j(S)=\prod_kj(R_k)$, where the product is over the $k$ with
$d_k<0$, and $R_k$ is the diagonal matrix with the entry $-1$ in the place $k$ and the entries $1$ in the other places. Since
$R_k=QR_1Q^{-1}$ for a permutation matrix $Q$, we have $j(R_k)=j(R_1)$. It remains to show that $j(R_1)=-1$.

*The reflection.* For $t\in[-1,1]$ let

$$
f_t\colon\mathbb{R}^n\to\mathbb{R}^n,\qquad f_t(x)=x-(x_1^2+t,\,x_2,\dots,x_n).
$$

The set of the pairs $(t,x)$ with $f_t(x)=x$ is given by $x_1^2=-t$ and $x_2=\dots=x_n=0$. It is closed and bounded, and so it is compact
({prf:ref}`thm-heine-borel`). By (2) and (1) we have $i(f_{-1})=i(f_1)=0$, because $f_1$ has no fixed point. The map $f_{-1}$ has the two
fixed points $e_1$ and $-e_1$, and $1-Df_{-1}(\pm e_1)$ is the diagonal matrix with the entries $\pm2,1,\dots,1$. By (1) and by what has
been shown for linear maps and for the reduction to them, $0=i(f_{-1})=j(1)+j(R_1)=1+j(R_1)$.
:::

If $f\colon E\to E$ is a map and $K$ is a compact set as in {prf:ref}`thm-fixed-points-in-a-compact-set`, then the number of the fixed
points of $f$ in $K$, counted with their signs, is the index of the restriction of $f$ to the interior of $K$. The index is defined also if
there are degenerate fixed points. On the real line it can be read off at the ends of an interval.

:::{prf:proposition} The index on an interval
:label: prop-index-on-an-interval

Let $U\subseteq\mathbb{R}$ be an open set and $f\colon U\to\mathbb{R}$ a continuous function. Let $a\leq b$ be numbers with
$[a,b]\subseteq U$ such that every fixed point of $f$ lies in $(a,b)$. Then

$$
2\,i(f)=\operatorname{sgn}(b-f(b))-\operatorname{sgn}(a-f(a)).
$$
:::

:::{prf:proof}
The fixed points of $f$ form a closed subset of $[a,b]$, and so a compact set ({prf:ref}`thm-heine-borel`). If $a=b$, then $f$ has no fixed
point, and both sides are $0$ by {prf:ref}`thm-properties-of-the-fixed-point-index`(1). Let $a<b$. The numbers $\alpha=a-f(a)$ and
$\beta=b-f(b)$ are not $0$. Let $u$ be the affine function with $u(a)=\alpha$ and $u(b)=\beta$, and for $t\in[0,1]$ and $y\in[a,b]$ let

$$
h_t(y)=y-(1-t)(y-f(y))-t\,u(y).
$$

The number $y-h_t(y)$ is $\alpha$ for $y=a$ and $\beta$ for $y=b$. So the pairs $(t,y)\in[0,1]\times[a,b]$ with $h_t(y)=y$ form a closed set
that is contained in $[0,1]\times(a,b)$, and this set is compact. By parts (1) and (2) of {prf:ref}`thm-properties-of-the-fixed-point-index`
the index of $f$ is that of the restriction of $f=h_0$ to $(a,b)$, and it is equal to that of $h_1$, where $y-h_1(y)=u(y)$. If $\alpha$ and
$\beta$ have the same sign, then $u$ has no zero in $(a,b)$, and $i(f)=0$. If they have different signs, then $u$ has exactly one zero in
$(a,b)$. This is the only fixed point of $h_1$, and the derivative of $y-h_1(y)$ is $\frac{\beta-\alpha}{b-a}$, which has the sign of
$\beta$. So $i(f)=\operatorname{sgn}(\beta)$ by part (3) of the theorem, and
$2\operatorname{sgn}(\beta)=\operatorname{sgn}(\beta)-\operatorname{sgn}(\alpha)$.
:::

:::{prf:example} Indices of fixed points
:label: ex-fixed-point-indices

1. A constant map $f\colon U\to E$ whose value lies in $U$ has the index $1$, because its only fixed point is nondegenerate with the sign
   $\operatorname{sgn}\det(1)=1$.
1. Let $x$ be an isolated fixed point of a continuous function $f\colon U\to\mathbb{R}$ on an open set $U\subseteq\mathbb{R}$. Let
   $V\subseteq U$ be an open interval that contains $x$ and no other fixed point, and let $a,b\in V$ with $a<x<b$. By
   {prf:ref}`prop-index-on-an-interval` for $f|_V$ the index of $x$ is $1$ if $f(a)>a$ and $f(b)<b$, it is $-1$ if $f(a)<a$ and $f(b)>b$,
   and it is $0$ if $f(a)-a$ and $f(b)-b$ have the same sign.
1. By (2) the fixed point $0$ of the function $x\mapsto x+x^2$ has the index $0$. For $s>0$ the function $x\mapsto x+x^2-s$ has the two
   fixed points $-\sqrt s$ and $\sqrt s$, whose signs are $1$ and $-1$, and for $s<0$ it has no fixed point. The fixed point $0$ of
   $x\mapsto x+x^3$ has the index $-1$, and that of $x\mapsto x-x^3$ has the index $1$.
1. In the plane $\mathbb{C}$ let $m\geq1$. The maps $z\mapsto z-z^m+t$ and $z\mapsto z-\overline z^m+t$ with $0\leq t\leq1$ have for $t=1$
   exactly $m$ fixed points, the solutions of $z^m=1$. The real linear maps $v\mapsto mz^{m-1}v$ and
   $v\mapsto m\overline z^{m-1}\overline v$ have the determinants $m^2$ and $-m^2$ if $|z|=1$. The fixed points of the maps with
   $0\leq t\leq1$ satisfy $|z|\leq1$, and $0$ is the only one for $t=0$. So the isolated fixed point $0$ has the index $m$ for
   $z\mapsto z-z^m$ and the index $-m$ for $z\mapsto z-\overline z^m$.
:::

The next theorem says that the index does not change if the values of the map are changed by a small amount. So a map whose index is not $0$
keeps at least one fixed point after such a change.

:::{prf:theorem} The index of nearby maps
:label: thm-index-of-nearby-maps

Let $E$ be a real normed space of finite dimension, let $U\subseteq E$ be an open set, and let $f\colon U\to E$ be a continuous map with a
compact set of fixed points. Then there are an open set $V$ with compact closure $\overline V\subseteq U$ that contains all fixed points of
$f$, and $\delta>0$, such that every continuous map $g\colon V\to E$ with

$$
\|g(x)-f(x)\|<\delta\qquad\text{for all }x\in V
$$

has a compact set of fixed points and the index $i(g)=i(f)$.
:::

:::{prf:proof}
Let $K=\mathrm{Fix}(f)$. If $K=\emptyset$, let $V=\emptyset$ and $\delta=1$. Let $K\neq\emptyset$. Since $K$ is compact and $U$ is open,
there is $r>0$ such that all points whose distance from $K$ is at most $r$ belong to $U$. Let $V$ be the set of the points whose distance
from $K$ is less than $r$, and $L$ the set of those whose distance from $K$ is at most $\frac r2$. The closure of $V$ is bounded, so it is
compact, and it is contained in $U$. The set $\overline V\setminus V'$, where $V'$ is the interior of $L$, is compact and contains no fixed
point of $f$, because $K\subseteq V'$. So there is $\delta>0$ with $\|x-f(x)\|\geq\delta$ for all $x$ in this set
({prf:ref}`thm-extreme-values`); if the set is empty, let $\delta=1$. Let $g$ be a map as in the theorem, and let $h_t=(1-t)f|_V+tg$ for
$t\in[0,1]$. For $x\in V\setminus L$ we have

$$
\|x-h_t(x)\|\geq\|x-f(x)\|-\|g(x)-f(x)\|>0.
$$

So the set of the pairs $(t,x)$ with $h_t(x)=x$ is contained in the compact set $[0,1]\times L$. It is closed there, and so it is compact.
By {prf:ref}`thm-properties-of-the-fixed-point-index`(2) and (1) we have $i(g)=i(f|_V)=i(f)$.
:::

So if $g\colon V\to E$ is a map as in the theorem that has only nondegenerate fixed points, then $i(f)$ is the sum of their signs, and $g$
has at least $|i(f)|$ fixed points. For example, every continuous map that is sufficiently close to $z\mapsto z-z^m$ near $0$, and whose
fixed points near $0$ are nondegenerate, has at least $m$ fixed points near $0$ ({prf:ref}`ex-fixed-point-indices`(4)).

We apply the theorem to a periodic orbit. Let $p$ be a point of minimal period $k$ of a map $\varphi$, and let $\varphi$ be replaced by
$\varphi\circ\psi$, where $\psi$ is close to the identity near $p$ and equal to it elsewhere. In the following theorem $W$ is a set to which
no point of $W$ returns before the time $k$. If $\varphi$ is continuous, a sufficiently small closed ball about $p$ is such a set by
{prf:ref}`lem-perturbation-near-one-point-of-an-orbit`(4), applied with $c=2$.

:::{prf:theorem} Periodic points of local perturbations
:label: thm-index-of-local-perturbations

Let $E$ be a real normed space of finite dimension, $\varphi\colon E\to E$ a map, and $k\geq1$. Let $W\subseteq E$ be a set such that
$\varphi^j(y)\notin W$ for all $y\in W$ and $0<j<k$, and let $U\subseteq W$ be an open set such that $\varphi^k|_U$ is continuous and has a
compact set of fixed points. Then there are an open set $V$ with compact closure $\overline V\subseteq U$ that contains all fixed points of
$\varphi^k|_U$, and $\delta>0$, with the following property. Let $\psi\colon E\to E$ be a map such that

1. $\psi$ is continuous on $V$, and $\|\psi(y)-y\|<\delta$ for all $y\in V$;
1. $\psi(y)=y$ for all $y\in E\setminus W$;
1. every fixed point of $(\varphi\circ\psi)^k$ in $V$ is nondegenerate.

Then the number of these fixed points is finite, and

$$
\sum_{x\in V,\ (\varphi\circ\psi)^k(x)=x}\sigma_{(\varphi\circ\psi)^k}(x)=i(\varphi^k|_U).
$$
:::

:::{prf:proof}
Let $f=\varphi^k|_U$, and let $V$ and $\delta'$ be the set and the number that {prf:ref}`thm-index-of-nearby-maps` gives for $f$. If
$V=\emptyset$, then $i(f)=0$ and nothing is to be shown. Otherwise there is $s>0$ such that the compact set $C$ of the points whose distance
from $\overline V$ is at most $s$ is contained in $U$. Since $f$ is uniformly continuous on $C$ ({prf:ref}`thm-heine-cantor`), there is
$\delta$ with $0<\delta\leq s$ such that $\|f(z)-f(y)\|<\delta'$ for all $y,z\in C$ with $\|z-y\|<\delta$.

Let $\psi$ be as in the theorem, and let $y\in V$. Then $\psi(y)\in C\subseteq U\subseteq W$. So $\varphi^j(\psi(y))\notin W$ for $0<j<k$,
and $\psi$ fixes these points. By {prf:ref}`lem-perturbation-near-one-point-of-an-orbit`(1) we have
$(\varphi\circ\psi)^k(y)=\varphi^k(\psi(y))=f(\psi(y))$. Hence $g=(\varphi\circ\psi)^k|_V$ is continuous, and $\|g(y)-f(y)\|<\delta'$ for
all $y\in V$. By {prf:ref}`thm-index-of-nearby-maps` the map $g$ has a compact set of fixed points and the index $i(f)$, and
{prf:ref}`thm-properties-of-the-fixed-point-index`(3) gives the claim.
:::

(sec-pd-signs)=
## Signs at a period doubling

We return to the period doublings of {prf:ref}`def-period-doubling`. In a space of finite dimension the derivatives at the fixed points
$p_0$ and $p_1$ and along the new orbit are not independent of each other, because the index of $\varphi_t\circ\varphi_t$ on $U$ does not
depend on $t$.

:::{prf:theorem} Signs at a period doubling
:label: thm-signs-at-a-period-doubling

Let $E$ be a real normed space of finite dimension, and let $\varphi\colon[0,1]\times E\to E$ be a continuous family of maps that undergoes
a period doubling on an open set $U\subseteq E$, from the fixed point $p_0$ of $\varphi_0$ to the fixed point $p_1$ and the orbit
$\{q,\varphi_1(q)\}$ of $\varphi_1$.

1. The points $p_1$, $q$, and $\varphi_1(q)$ are different from each other, $p_0$ is the only fixed point of $\varphi_0$ in $U$, and $p_1$
   is the only fixed point of $\varphi_1$ in $U$.
1. Let $\varphi_0$ be differentiable at $p_0$ with the derivative $P_0$, and $\varphi_1$ at $p_1$ with the derivative $P_1$. If
   $\det(1-P_0)$ and $\det(1-P_1)$ are not zero, then

   $$
   \operatorname{sgn}\det(1-P_1)=\operatorname{sgn}\det(1-P_0).
   $$

1. In addition, let $\varphi_1$ be differentiable at $q$ with the derivative $A$ and at $\varphi_1(q)$ with the derivative $B$, and suppose
   that $\det(1-P_0^2)$, $\det(1-P_1^2)$, and $\det(1-BA)$ are not zero. Then

   $$
   \operatorname{sgn}\det(1-P_0^2)=\operatorname{sgn}\det(1-P_1^2)+2\operatorname{sgn}\det(1-BA).
   $$

   Consequently

   $$
   \begin{aligned}
   \operatorname{sgn}\det(1+P_1)&=-\operatorname{sgn}\det(1+P_0),\\
   \operatorname{sgn}\det(1-BA)&=\operatorname{sgn}\det(1-P_0^2).
   \end{aligned}
   $$
:::

:::{prf:proof}
(1) Fixed points have period two. So $p_0$ is the only fixed point of $\varphi_0$ in $U$, and the fixed points of $\varphi_1$ in $U$ are
among $p_1$, $q$, and $\varphi_1(q)$. The point $q$ is not fixed, and $\varphi_1(q)$ is not fixed either, because
$\varphi_1(\varphi_1(q))=q\neq\varphi_1(q)$. Since $p_1$ is fixed, it is different from both.

(2) Let $C$ be the compact set in {prf:ref}`def-period-doubling`(1). The set of the pairs $(t,x)\in[0,1]\times U$ with $\varphi_t(x)=x$ is a
closed subset of $C$, and so it is compact. By {prf:ref}`thm-properties-of-the-fixed-point-index`(2) the maps $\varphi_0|_U$ and
$\varphi_1|_U$ have the same index. By (1) and by part (3) of that theorem these indices are the two signs in the claim.

(3) Since $C$ is compact, $\varphi_0^2|_U$ and $\varphi_1^2|_U$ have the same index. By the chain rule the derivatives of $\varphi_0^2$ at
$p_0$ and of $\varphi_1^2$ at $p_1$, $q$, and $\varphi_1(q)$ are $P_0^2$, $P_1^2$, $BA$, and $AB$. By
{prf:ref}`prop-nondegenerate-periodic-orbits`(2) we have $\det(1-AB)=\det(1-BA)$. So the four fixed points are nondegenerate, and
{prf:ref}`thm-properties-of-the-fixed-point-index`(3) gives the first formula.

From $\det(1-P^2)=\det(1-P)\det(1+P)$ we see that the determinants of $1-P_0$ and $1-P_1$ are not zero. Let $a$ be the common sign of these
two determinants, according to (2), let $b_0$ and $b_1$ be the signs of $\det(1+P_0)$ and $\det(1+P_1)$, and let $c$ be that of
$\det(1-BA)$. These numbers are $1$ or $-1$, and the first formula says that $ab_0=ab_1+2c$. If $b_0=b_1$, then $c=0$, a contradiction. So
$b_1=-b_0$, and then $2ab_0=2c$.
:::

The first formula says that for the second iterates the point $p_1$ and the two points of the new orbit have together the index of $p_0$. By
the last two formulas $p_1$ has the opposite sign, and the points of the new orbit have the sign of $p_0$. For example, let $1<a_1<3<a_2$,
and consider the period doubling of the maps $x\mapsto ax(1-x)$ in {prf:ref}`ex-period-doubling`(2). Then $P_0=2-a_1\in(-1,1)$ and
$P_1=2-a_2<-1$. So $1-P_0^2>0$, $1-P_1^2<0$, and $1-BA=(a_2-3)(a_2+1)>0$, and the first formula says that $1=-1+2$. In terms of eigenvalues
the theorem has the following consequence.

:::{prf:corollary} Eigenvalues at a period doubling
:label: cor-eigenvalues-at-a-period-doubling

Let all hypotheses of {prf:ref}`thm-signs-at-a-period-doubling`(3) hold.

1. The numbers of the real eigenvalues of $P_0$ and of $P_1$ in the interval $(1,\infty)$, counted with multiplicities, are both even or
   both odd. Of the numbers of the real eigenvalues of $P_0$ and of $P_1$ in $(-\infty,-1)$ one is even, and the other one is odd.
1. Let $[0,1]\to B(E)$, $t\mapsto Q_t$, be a continuous map with $Q_0=P_0$ and $Q_1=P_1$. Then there is $t$ with $0<t<1$ such that $-1$ is
   an eigenvalue of $Q_t$.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-signs-of-determinants` for the exponent $1$, applied to the matrices of $P$ and $-P$, the signs of $\det(1-P)$ and
$\det(1+P)$ are $(-1)^a$ and $(-1)^b$, where $a$ and $b$ are the two numbers for $P$; for the real eigenvalues of $-P$ are those of $P$ with
the opposite sign. So the claim follows from {prf:ref}`thm-signs-at-a-period-doubling`(2) and (3).

(2) The function $t\mapsto\det(1+Q_t)$ is continuous, and its values at $0$ and $1$ have different signs. By
{prf:ref}`thm-intermediate-value-order` it has a zero $t$ with $0<t<1$. Then $1+Q_t$ is not injective
({prf:ref}`prop-determinant-endomorphism`(3)).
:::

If the maps $\varphi_t$ are of class $C^1$ and the fixed point can be followed continuously from $p_0$ to $p_1$, one can take for $Q_t$ the
derivative of $\varphi_t$ at the fixed point, provided that it depends continuously on $t$. So $-1$ is an eigenvalue at some moment in
between.

% history

The branching of periodic solutions is treated in Poincaré's work on celestial mechanics. The first volume, of 1892, considers a system of
differential equations whose coefficients have the period $2\pi$ in the time and depend on a parameter $\mu$, with a solution of period
$2\pi$ for $\mu=0$. If the functional determinant that decides about the continuation of this solution is not zero for the period $2\pi$,
but the corresponding determinant for the period $2k\pi$ is zero, then there are, up to certain exceptions, solutions of period $2k\pi$ that
are different from the solution of period $2\pi$ and coincide with it for $\mu=0$ (no. 37, pp. 85–86 of {cite}`Poincare1892`). The third
volume, of 1899, gives a name to the periodic solutions near a solution of period $T$ whose period is a multiple of $T$: solutions of the
second kind (*du deuxième genre*). It shows that solutions of period $kT$ can branch off only if a characteristic exponent is a multiple of
$2i\pi/(kT)$ (no. 314, pp. 201–203 of {cite}`Poincare1899`). In the case that the functional determinant has a simple zero at the critical
value of the parameter and not all its minors of the first order vanish, all unknowns but one can be eliminated. If the equation that
remains does not hold identically at the critical value, then the new solutions are given by a series in fractional powers of the difference
of the parameter from this value, and they exist if the series is real (no. 315, pp. 203–204 of {cite}`Poincare1899`). The exponent $i\pi/T$
belongs to the eigenvalue $-1$ of the derivative of the map that sends an initial value to the value after the time $T$, and this is the
case of period doubling.

According to Hopf, the index of a fixed point was in essence defined by Poincaré, following Kronecker, and its topological definition is
contained in Brouwer's paper of 1911 (p. 493, footnote 2 of {cite}`Hopf1929`). In that paper Brouwer assigned a degree to every continuous
map from a closed orientable manifold to a manifold of the same dimension, an integer that does not change under deformations (Satz 1, p.
106 of {cite}`Brouwer1911`). He applied it to the directions of a vector field on the boundary of a simplex (§ 2, pp. 108–109 of
{cite}`Brouwer1911`). Hopf defines the index of an isolated fixed point in this way, as the degree of the direction of the vector from $x$
to $f(x)$ (§ 7, p. 514 of {cite}`Hopf1929`), which differs from the index on this page by the factor $(-1)^n$. He shows that, if maps with
finitely many fixed points converge uniformly to $f$ near an isolated fixed point of $f$, then the sum of the indices of their fixed points
is eventually equal to the index of this point (§ 7, Hilfssatz, p. 515 of {cite}`Hopf1929`); compare {prf:ref}`thm-index-of-nearby-maps`.

In 1958 Neimark applied the index to the loss of stability at the eigenvalue $-1$. He considers a map $T$ of $n$ variables that depends on a
parameter $\mu$, and a stable fixed point of $T$ that loses its stability at $\mu=0$ because one characteristic root becomes $-1$, while the
others remain inside the unit circle. The index of the fixed point for the map $T^2$ then changes by two, but the index on a small sphere
around it does not change. So other fixed points of $T^2$ merge with the fixed point at $\mu=0$ (p. 105 of {cite}`Neimark1958`). For a
single cycle of two points this gives the equation ((4.9), p. 106 of {cite}`Neimark1958`) between the indices before and after, which is the
first formula in {prf:ref}`thm-signs-at-a-period-doubling`(3) under these hypotheses. A calculation with the terms up to the third order
shows that two cases are possible if a certain number $g_0$ is not zero: for $g_0<0$ a stable cycle branches off, and for $g_0>0$ an
unstable cycle merges with the fixed point (pp. 106–107 of {cite}`Neimark1958`). For $n=1$ this number is the number $-s$ of
{prf:ref}`thm-flip-bifurcation`. A note of 1959 states the result as a theorem and derives from it the birth of a periodic solution of twice
the period for systems of differential equations (Theorems 1 and 2, pp. 736–737 of {cite}`Neimark1959`).

Brunovský studied in 1970 the periodic points in families of diffeomorphisms that depend on one real parameter. He was stimulated by the
work of Meyer on symplectic diffeomorphisms of surfaces (p. 560 of {cite}`Brunovsky1970`). We have not seen Meyer's paper
{cite:p}`Meyer1970`. For a residual set of the families of class $C^r$ of diffeomorphisms of a two-dimensional manifold, with $r\geq3$,
Brunovský describes the points of minimal period $2k$ near a point of minimal period $k$ at which the derivative of the $k$th iterate has
the eigenvalue $-1$. They lie on one side of the critical parameter, together with the given point they form a curve of class $C^1$, and the
stability is exchanged (Theorem 3, p. 576 of {cite}`Brunovsky1970`). The proof brings the map into the form
$x\mapsto-x+\alpha\mu x+\beta x^2+\gamma x^3$ in one of the variables, up to terms of higher order, with the condition
$\beta^2+\gamma\neq0$, which is the condition $s\neq0$ of {prf:ref}`thm-flip-bifurcation` (p. 577 of {cite}`Brunovsky1970`). In 1971 he
extended the results to manifolds of arbitrary finite dimension (p. 765 of {cite}`Brunovsky1971`). An article of Feigenbaum of 1980
describes the successive period doublings in families such as that of {prf:ref}`ex-period-doubling`(1), at parameters that converge at a
geometric rate (pp. 5 and 8 of {cite}`Feigenbaum1980`).

The index of $f\circ f$ is related to that of $f$ also without a family of maps. In 1972 Steinlein considered a map $g$ from a subset of a
Banach space to this space and a nonempty bounded open set $M$. Let $s$ be a power of a prime number $p$. If the Leray–Schauder degrees of
$1-g$ and $1-g^s$ on $M$ at $0$ exist and $g$ maps the fixed points of $g^s$ in $M$ to points of $M$, then these degrees are congruent
modulo $p$ (Satz 1 and footnote 2, p. 176 of {cite}`Steinlein1972`). For $s=p=2$ they have the same parity. According to Dold, a note of
Zabreiko and Krasnosel'skii of 1971 has, for maps $f$ for which these indices are defined, the congruence modulo $p$ of the indices of $f^s$
and $f^{s/p}$ for every power $s>1$ of $p$ (p. 419 of {cite}`Dold1983Iterated`). We have not seen this note
{cite:p}`ZabreikoKrasnoselskii1971`. Dold considered in 1983 maps $f$ from an open subset of a Euclidean neighbourhood retract to this
space. For every $n>1$ for which the set of the fixed points of $f^n$ is compact, he proved that $n$ divides a certain sum, with signs, of
indices of iterates of $f$. If $n$ is a prime number, this sum is the index of $f^n$ minus that of $f$ (Theorem 1.1, p. 419 of
{cite}`Dold1983Iterated`).

The local degree that is defined by homology, its additivity, and its value at a zero with an invertible derivative are in the textbook of
tom Dieck ((10.5.6)–(10.5.8), pp. 258–260 of {cite}`tomDieck2008`). The form of {prf:ref}`def-period-doubling` and of
{prf:ref}`thm-signs-at-a-period-doubling` and {prf:ref}`thm-index-of-local-perturbations` follows the library Tau Ceti.

% formalisation-note

The formalisation links on this page point to Tau Ceti, whose files are by the Tau Ceti contributors. The fixed-point index is in the
directory `TauCeti/AlgebraicTopology/Singular/LocalHomology/FixedPointIndex`. In `Basic.lean` it is defined for all continuous maps on an
open set, with the value $0$ if the set of fixed points is not compact, and the space $E$ belongs to the lowest universe. This file has the
additivity for two open sets, the homotopy invariance, the sum of the signs, and the indices on the real line. The additivity for finitely
many open sets is in `Retract.lean`, for the index on Euclidean neighbourhood retracts, and the stability of the index is in
`Perturbation.lean`. The degrees of the powers of $z$ and of their conjugates in {prf:ref}`ex-fixed-point-indices`(4) are in `Winding.lean`
in the directory `TauCeti/AlgebraicTopology/Singular/LocalHomology`. The periodic points of local perturbations are counted in
`TauCeti/Dynamics/PeriodicPts/FixedPointIndex.lean`, and `TauCeti/Dynamics/PeriodicPts/PeriodDoubling.lean` contains the definition of a
period doubling and the formulas for the signs. {prf:ref}`thm-flip-bifurcation` and {prf:ref}`cor-eigenvalues-at-a-period-doubling` are not
in these files.
