(sec-real-analytic-functions-on-tori)=
# Real-analytic functions on tori

A real-analytic function on a torus is a function that is, near every point, the sum of a convergent power series in the coordinates. Such a
function is the same as a periodic function of $d$ real variables that extends to a holomorphic function on a strip around $\mathbb{R}^d$ in
$\mathbb{C}^d$, and the width of the strip governs the decay of the Fourier coefficients. For example, the function $1/(2-\cos2\pi x)$ on
the circle $\mathbb{R}/\mathbb{Z}$ extends to the strip of the $z\in\mathbb{C}$ with $|\operatorname{Im}z|<\frac1{2\pi}\log(2+\sqrt3)$, and
its Fourier coefficient with the index $n$ is $(2-\sqrt3)^{|n|}/\sqrt3$. In smooth dynamics, diffeomorphisms of a torus with prescribed
properties are found as limits of explicit ones. The limit is again a real-analytic diffeomorphism if the lifts of the diffeomorphisms and
of their inverses converge uniformly on a strip around the real space. On a torus, translations and shears have lifts that extend to the
whole complex space, and they are the material from which such sequences are built.

This page contains, as its main results, the theorem that a continuous function on a torus is real-analytic if and only if it extends to a
strip, and if and only if its Fourier coefficients decay exponentially, with the relation between the width of the strip and the rate of the
decay ({prf:ref}`thm-fourier-coefficients-of-real-analytic-functions`); the description of the set of the real-analytic functions as the
union of a sequence of compact sets of smooth functions ({prf:ref}`prop-compact-sets-of-real-analytic-functions`); the approximation of a
composition of shears by steps, or by any measurable functions, by compositions of shears that have entire lifts, keep the same symmetries,
and preserve the Haar measure ({prf:ref}`prop-approximation-of-step-shears`); the theorem on the limits of sequences of entire lifts
({prf:ref}`prop-limits-of-entire-lifts`); and the theorem that the triangular map of a positive real-analytic density is a real-analytic
diffeomorphism that takes the density to the Haar measure and depends analytically on parameters
({prf:ref}`thm-triangular-map-of-a-density`), with its use for the correction of a family of diffeomorphisms
({prf:ref}`cor-correction-of-a-family-of-diffeomorphisms`) and an explicit case ({prf:ref}`cor-density-that-is-a-sum`).

It also contains the definition of real-analytic maps on open sets ({prf:ref}`def-real-analytic-map`); the uniqueness and the gluing of
holomorphic functions with given values at the real points ({prf:ref}`lem-holomorphic-functions-vanishing-at-real-points`); holomorphic
extensions ({prf:ref}`prop-holomorphic-extensions-of-real-analytic-functions`); the rules for sums, products, compositions, derivatives, and
integrals ({prf:ref}`prop-rules-for-real-analytic-functions`); the real-analytic inverse and implicit function theorems
({prf:ref}`thm-real-analytic-inverse-function`); the definitions of smooth functions ({prf:ref}`def-smooth-functions-on-a-torus`) and of
real-analytic functions and maps ({prf:ref}`def-real-analytic-function-on-a-torus`) on a torus; the lifts of maps of tori
({prf:ref}`prop-lifts-of-maps-of-tori`) and the images of densities ({prf:ref}`lem-densities-under-diffeomorphisms-of-tori`); the Fourier
criterion for maps between tori ({prf:ref}`cor-fourier-coefficients-of-real-analytic-maps-of-tori`); estimates of the derivatives
({prf:ref}`prop-derivative-estimates-on-strips`); convergence in measure of maps that preserve the Haar measure
({prf:ref}`lem-convergence-in-measure-of-maps-of-the-torus`); approximation by trigonometric polynomials
({prf:ref}`lem-approximation-by-trigonometric-polynomials`); the definitions of shears ({prf:ref}`def-shear-of-a-torus`) and of entire
families of lifts ({prf:ref}`def-entire-family-of-lifts`); small modifications of such families
({prf:ref}`cor-small-modifications-of-entire-lifts`); and examples ({prf:ref}`ex-strips-and-fourier-coefficients`,
{prf:ref}`ex-limits-of-entire-lifts`, and {prf:ref}`ex-triangular-map`).

**Conventions.** Here $\mathbb{N}=\{0,1,2,\dots\}$, and $\varepsilon_1,\dots,\varepsilon_d$ is the standard basis of $\mathbb{R}^d$. For
$z\in\mathbb{C}^d$ let $|z|=\max_j|z_j|$, let $\operatorname{Re}z$ and $\operatorname{Im}z$ be formed in every coordinate, and for
$n\in\mathbb{Z}^d$ let $\langle n,z\rangle=\sum_jn_jz_j$ and $|n|_1=\sum_j|n_j|$. For a multi-index $\alpha\in\mathbb{N}^d$ let
$|\alpha|=\sum_j\alpha_j$, $\alpha!=\prod_j\alpha_j!$, $z^\alpha=\prod_jz_j^{\alpha_j}$, and
$\partial^\alpha=\partial_1^{\alpha_1}\cdots\partial_d^{\alpha_d}$. For $a\in\mathbb{C}^d$ and a number $r>0$, the polydisc $P(a,r)$ is the
set of the $z\in\mathbb{C}^d$ with $|z-a|<r$. Holomorphic functions of several variables are those of
[](#sec-holomorphic-functions-several-variables). The torus $\mathbb{T}^d=(\mathbb{R}/\mathbb{Z})^d$, the projection
$\pi\colon\mathbb{R}^d\to\mathbb{T}^d$, the Haar probability measure $\lambda$, the metric $\|u-v\|$, the characters $e_n$, and the Fourier
coefficients $\widehat f(n)$ are those of [](#sec-toral-endomorphisms); the Fourier coefficients of a function with values in $\mathbb{C}^M$
are formed in every component. A function on $\mathbb{R}^d$ is $\mathbb{Z}^d$-periodic if it is invariant under the translations by the
elements of $\mathbb{Z}^d$. The *translation* by $w\in\mathbb{T}^d$ is $R_w(u)=u+w$.

(sec-real-analytic-functions-of-several-variables)=
## Real-analytic functions of several real variables

:::{prf:definition} Real-analytic map
:label: def-real-analytic-map

Let $U\subseteq\mathbb{R}^N$ be open. A function $f\colon U\to\mathbb{C}$ is *real-analytic* if for every $a\in U$ there are a number $r>0$
and numbers $c_\alpha\in\mathbb{C}$, for $\alpha\in\mathbb{N}^N$, such that every $x\in\mathbb{R}^N$ with $|x-a|<r$ belongs to $U$ and

$$
f(x)=\sum_{\alpha\in\mathbb{N}^N}c_\alpha(x-a)^\alpha
$$

with an absolutely convergent series. A map $f=(f_1,\dots,f_M)\colon U\to\mathbb{C}^M$ is real-analytic if $f_1,\dots,f_M$ are. This applies
in particular to maps with values in $\mathbb{R}^M\subseteq\mathbb{C}^M$.
:::

The restriction of a real-analytic map to an open subset is real-analytic, and a map is real-analytic if every point has an open
neighbourhood on which it is. We regard $\mathbb{R}^N$ as a subset of $\mathbb{C}^N$, and the elements of $\Omega\cap\mathbb{R}^N$ are the
*real points* of a set $\Omega\subseteq\mathbb{C}^N$.

:::{prf:lemma} Holomorphic functions and their values at the real points
:label: lem-holomorphic-functions-vanishing-at-real-points

1. Let $\Omega\subseteq\mathbb{C}^N$ be open and connected with a real point, and let $g\colon\Omega\to\mathbb{C}^M$ be a holomorphic map
   that vanishes at all real points of $\Omega$. Then $g=0$.
1. Let $A\subseteq\mathbb{R}^N$ be a set, and for $a\in A$ let $r_a>0$ be a number and $F_a\colon P(a,r_a)\to\mathbb{C}^M$ a holomorphic
   map. Suppose that $F_a(x)=F_b(x)$ for all $a,b\in A$ and all real points $x$ of $P(a,r_a)\cap P(b,r_b)$. Then there is exactly one
   holomorphic map $F$ on $\bigcup_{a\in A}P(a,r_a)$ with $F=F_a$ on $P(a,r_a)$ for every $a\in A$.
:::

:::{prf:proof}
(1) We may suppose $M=1$. If a holomorphic function $h$ on $\Omega$ vanishes at all real points, then so does $\partial_jh$ for every $j$:
for a real point $x$ the points $x+t\varepsilon_j$ with real $t$ near $0$ are real points of $\Omega$, and
$\partial_jh(x)=\lim_{t\to0}(h(x+t\varepsilon_j)-h(x))/t=0$ with real $t\neq0$. The partial derivatives of holomorphic functions are
holomorphic ({prf:ref}`thm-cauchy-inequalities-polydisc`(1)). So by induction $\partial^\alpha g$ vanishes at all real points for every
$\alpha$, and {prf:ref}`thm-identity-theorem-several-variables` gives $g=0$.

(2) Let $z\in P(a,r_a)\cap P(b,r_b)$. Since $a$ is real, $|\operatorname{Re}z_j-a_j|=|\operatorname{Re}(z_j-a_j)|\leq|z_j-a_j|$ for every
$j$, and the same holds for $b$. So $\operatorname{Re}z$ is a real point of the intersection. The intersection is convex, and hence
connected. By (1) we have $F_a=F_b$ on it. So the maps $F_a$ define a map $F$ on the union, and $F$ is holomorphic because being holomorphic
is a local property. The map $F$ is unique, because the polydiscs cover the union.
:::

:::{prf:proposition} Holomorphic extension
:label: prop-holomorphic-extensions-of-real-analytic-functions

Let $U\subseteq\mathbb{R}^N$ be open, and let $f\colon U\to\mathbb{C}^M$ be a map.

1. The map $f$ is real-analytic if and only if there are an open set $\Omega\subseteq\mathbb{C}^N$ with $\Omega\cap\mathbb{R}^N=U$ and a
   holomorphic map $F\colon\Omega\to\mathbb{C}^M$ with $F(x)=f(x)$ for all $x\in U$.
1. If $F\colon\Omega\to\mathbb{C}^M$ and $F'\colon\Omega'\to\mathbb{C}^M$ are two maps as in (1), then $F=F'$ on every connected component
   of $\Omega\cap\Omega'$ that has a real point.
:::

:::{prf:proof}
We may suppose $M=1$. (1) Let $f$ be real-analytic. For $a\in U$ let $r_a$ and $c_\alpha$ be as in {prf:ref}`def-real-analytic-map`. For
$0<t<r_a$ the series converges absolutely at the point $x=a+(t,\dots,t)$, and so the numbers $|c_\alpha|t^{|\alpha|}$ are bounded. By
{prf:ref}`lem-power-series-several-variables` the series $F_a(z)=\sum_\alpha c_\alpha(z-a)^\alpha$ converges on $P(a,r_a)$, and $F_a$ is
holomorphic there. We have $F_a=f$ at the real points of $P(a,r_a)$, all of which belong to $U$. Hence
{prf:ref}`lem-holomorphic-functions-vanishing-at-real-points`(2), for $A=U$, gives a holomorphic function $F$ on $\Omega=\bigcup_{a\in
U}P(a,r_a)$ with $F=f$ on $U=\Omega\cap\mathbb{R}^N$.

Conversely, let $F$ be a holomorphic function on $\Omega$ that extends $f$. By {prf:ref}`thm-osgood-lemma` every $a\in U$ is the centre of a
polydisc in $\Omega$ on which $F$ is the sum of a convergent power series in $z-a$, and these series converge absolutely, because the sum is
taken over all multi-indices without an order. The real points of the polydisc belong to $U$. So $f$ is real-analytic.

(2) The components of the open set $\Omega\cap\Omega'$ are open, so {prf:ref}`lem-holomorphic-functions-vanishing-at-real-points`(1) applies
to $F-F'$ on such a component.
:::

A map $F$ as in (1) is a *holomorphic extension* of $f$.

:::{prf:proposition} Rules for real-analytic functions
:label: prop-rules-for-real-analytic-functions

Let $U\subseteq\mathbb{R}^N$ be open.

1. Sums and products of real-analytic functions $U\to\mathbb{C}$ are real-analytic, and so are the restrictions of polynomials with complex
   coefficients. If $f\colon U\to\mathbb{C}$ is real-analytic without zeros, then $1/f$ is real-analytic.
1. Let $f\colon U\to\mathbb{C}^M$ be real-analytic, and let $g\colon V\to\mathbb{C}^L$ be a map with $f(U)\subseteq V$. Suppose either that
   $V\subseteq\mathbb{C}^M$ is open and $g$ is holomorphic, or that $V\subseteq\mathbb{R}^M$ is open and $g$ is real-analytic. Then $g\circ
   f$ is real-analytic.
1. A real-analytic map $f\colon U\to\mathbb{C}^M$ is of class $C^\infty$, and its partial derivatives $\partial^\alpha f$ are real-analytic.
   If $F$ is a holomorphic extension of $f$, then $\partial^\alpha F$ is one of $\partial^\alpha f$.
1. Let $I\subseteq\mathbb{R}$ be an open interval, $c\in I$, and let $f\colon U\times I\to\mathbb{C}$ be real-analytic. Then the function
   $(y,s)\mapsto\int_c^sf(y,\sigma)\,d\sigma$ is real-analytic on $U\times I$. So for $c'\in I$ the function
   $y\mapsto\int_c^{c'}f(y,\sigma)\,d\sigma$ is real-analytic on $U$.
:::

:::{prf:proof}
We use the criterion of {prf:ref}`prop-holomorphic-extensions-of-real-analytic-functions`(1) throughout.

(1) If $F\colon\Omega\to\mathbb{C}$ and $G\colon\Omega'\to\mathbb{C}$ are holomorphic extensions of $f$ and $g$, then $F+G$ and $FG$ are
holomorphic on $\Omega\cap\Omega'$, whose real points form the set $U$. Polynomials are holomorphic on $\mathbb{C}^N$. If $f$ has no zeros,
then $1/F$ is holomorphic on the open set $\{z\in\Omega:F(z)\neq0\}$, whose real points form the set $U$
({prf:ref}`prop-holomorphic-several-variables-rules`(4)).

(2) In the second case $g$ has a holomorphic extension $G\colon\Omega'\to\mathbb{C}^L$, and $g\circ f=G\circ f$. So it is enough to treat
the first case. Let $F\colon\Omega\to\mathbb{C}^M$ be a holomorphic extension of $f$. The set $F^{-1}(V)$ is open, its real points form the
set $U$, and $g\circ F$ is holomorphic on it ({prf:ref}`prop-holomorphic-several-variables-rules`(3)).

(3) Let $F$ be a holomorphic extension of $f$. For $x\in U$ the partial derivative $\partial_jF(x)$ is the limit of the difference quotients
with real increments, so $\partial_jf(x)$ exists and equals $\partial_jF(x)$. The map $\partial_jF$ is holomorphic
({prf:ref}`thm-cauchy-inequalities-polydisc`(1)). So $\partial_jf$ is real-analytic with the extension $\partial_jF$, and it is continuous.
By induction all partial derivatives of $f$ exist and are continuous, and $\partial^\alpha F$ extends $\partial^\alpha f$. Hence $f$ is of
class $C^\infty$ ({prf:ref}`thm-partial-derivatives`(3), applied repeatedly).

(4) The function in question is

$$
(y,s)\mapsto(s-c)\int_0^1f(y,c+\tau(s-c))\,d\tau .
$$

Let $F\colon\Omega\to\mathbb{C}$ be a holomorphic extension of $f$, and let $(y_0,s_0)\in U\times I$. The set $K$ of the points
$(y_0,c+\tau(s_0-c))$ with $0\leq\tau\leq1$ is a compact subset of $U\times I\subseteq\Omega$. So there is $r>0$ such that the compact set
$K_r$ of the points with distance at most $r$ from $K$ is contained in $\Omega$. For $(z,\zeta)\in P((y_0,s_0),r)$ and $0\leq\tau\leq1$ the
point $(z,c+\tau(\zeta-c))$ has distance less than $r$ from $(y_0,c+\tau(s_0-c))$, and so it belongs to $K_r$. Therefore

$$
H(z,\zeta)=(\zeta-c)\int_0^1F(z,c+\tau(\zeta-c))\,d\tau
$$

is defined on $P((y_0,s_0),r)$. The holomorphic function $F$ and its first partial derivatives are bounded on $K_r$. By
{prf:ref}`thm-integrals-with-parameter` the function $H$ is continuous, and it is holomorphic in each variable. So it is holomorphic
({prf:ref}`thm-osgood-lemma`). At the real points of the polydisc it is the given function, because these points belong to $U\times I$.
Hence that function is real-analytic near $(y_0,s_0)$. The last claim follows from (2), applied to the map $y\mapsto(y,c')$.
:::

:::{prf:theorem} Real-analytic inverse and implicit functions
:label: thm-real-analytic-inverse-function

1. Let $U\subseteq\mathbb{R}^N$ be open, and let $f\colon U\to\mathbb{R}^N$ be an injective real-analytic map with $\det Df(x)\neq0$ for all
   $x\in U$. Then $f(U)$ is open, and the inverse map $f(U)\to U$ is real-analytic.
1. Let $U\subseteq\mathbb{R}^M\times\mathbb{R}^N$ be open, and let $f\colon U\to\mathbb{R}^N$ be real-analytic. Let $V\subseteq\mathbb{R}^M$
   be open, and let $g\colon V\to\mathbb{R}^N$ be a continuous map such that for every $x\in V$ the point $(x,g(x))$ belongs to $U$,
   $f(x,g(x))=0$, and the partial derivative $D_2f(x,g(x))\colon\mathbb{R}^N\to\mathbb{R}^N$ is invertible. Then $g$ is real-analytic.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-real-analytic-functions`(3) and {prf:ref}`cor-diffeomorphisms`(2) the set $f(U)$ is open, and the inverse
$g\colon f(U)\to U$ is of class $C^\infty$. Let $a\in U$ and $b=f(a)$, and let $F\colon\Omega\to\mathbb{C}^N$ be a holomorphic extension of
$f$. As a map between open subsets of the real vector space $\mathbb{C}^N$, the map $F$ is of class $C^1$: its partial derivatives with
respect to the real and the imaginary part of $z_j$ are $\partial_jF$ and $i\,\partial_jF$, which are continuous
({prf:ref}`thm-cauchy-inequalities-polydisc`(1) and {prf:ref}`thm-partial-derivatives`(3)). The derivative $DF(a)$ is the complex linear map
with the matrix $Df(a)$. Its determinant is not $0$, so it is invertible. By {prf:ref}`thm-inverse-function` there are an open neighbourhood
$\Omega_0\subseteq\Omega$ of $a$ and an open neighbourhood $\Omega_1\subseteq\mathbb{C}^N$ of $b$ such that $F$ restricts to a bijection of
$\Omega_0$ onto $\Omega_1$, whose inverse $G$ is of class $C^1$ with $DG(w)=DF(G(w))^{-1}$. These derivatives are complex linear, so $G$ is
holomorphic. The map $g$ is continuous. So $g(y)\in\Omega_0$ and $y\in\Omega_1$ for all $y\in f(U)$ in a neighbourhood of $b$, and then
$F(g(y))=f(g(y))=y=F(G(y))$ gives $g(y)=G(y)$, because $F$ is injective on $\Omega_0$. Hence $g$ is real-analytic near $b$ by
{prf:ref}`prop-holomorphic-extensions-of-real-analytic-functions`(1).

(2) Let $x_0\in V$ and $y_0=g(x_0)$. The map $\Phi\colon U\to\mathbb{R}^M\times\mathbb{R}^N$ with $\Phi(x,y)=(x,f(x,y))$ is real-analytic,
and $\det D\Phi(x,y)=\det D_2f(x,y)$, since the matrix of $D\Phi(x,y)$ is block triangular with the diagonal blocks $1$ and $D_2f(x,y)$. By
{prf:ref}`thm-inverse-function` the point $(x_0,y_0)$ has an open neighbourhood $W\subseteq U$ on which $\Phi$ is injective and $\det
D\Phi\neq0$. By (1) the inverse $\Phi(W)\to W$ is real-analytic. For $x$ near $x_0$ we have $(x,g(x))\in W$, because $g$ is continuous, and
$\Phi(x,g(x))=(x,0)$. So $(x,g(x))$ is the image of $(x,0)$ under the inverse, and $g$ is real-analytic near $x_0$ by
{prf:ref}`prop-rules-for-real-analytic-functions`(2).
:::

(sec-real-analytic-maps-of-tori)=
## Real-analytic functions and maps on the torus

:::{prf:definition} Smooth functions on a torus
:label: def-smooth-functions-on-a-torus

Let $0\leq k\leq\infty$ and $M\geq1$. A function $f\colon\mathbb{T}^d\to\mathbb{C}^M$ is of *class $C^k$* if
$f\circ\pi\colon\mathbb{R}^d\to\mathbb{C}^M$ is. Then for every $\alpha$ with $|\alpha|\leq k$ the function $\partial^\alpha(f\circ\pi)$ is
$\mathbb{Z}^d$-periodic, and $\partial^\alpha f$ is the continuous function on $\mathbb{T}^d$ with $(\partial^\alpha
f)\circ\pi=\partial^\alpha(f\circ\pi)$. For finite $k$ let

$$
\|f\|_{C^k}=\max_{|\alpha|\leq k}\ \max_{u\in\mathbb{T}^d}|\partial^\alpha f(u)| .
$$

The complex vector space $C^\infty(\mathbb{T}^d;\mathbb{C}^M)$ of the functions of class $C^\infty$ carries the topology of the metric
$\sum_{k\geq0}2^{-k}\min(1,\|f-g\|_{C^k})$. So $f_i\to f$ in this topology if and only if $\|f_i-f\|_{C^k}\to0$ for every $k\in\mathbb{N}$.
:::

:::{prf:definition} Real-analytic functions and maps on a torus
:label: def-real-analytic-function-on-a-torus

For $\rho>0$ let $S_\rho$ be the *strip* of the $z\in\mathbb{C}^d$ with $|\operatorname{Im}z_j|<\rho$ for all $j$, and for $\rho\geq0$ let
$\overline S_\rho$ be the closed strip, where $|\operatorname{Im}z_j|\leq\rho$ for all $j$. Let $W\subseteq\mathbb{R}^l$ be open; for $l=0$
it is a point, and it is left out.

1. A function $f\colon W\times\mathbb{T}^d\to\mathbb{C}^M$ is *real-analytic* if the function $(t,x)\mapsto f(t,\pi(x))$ is real-analytic on
   $W\times\mathbb{R}^d$. A *holomorphic extension* of $f\colon\mathbb{T}^d\to\mathbb{C}^M$ to $S_\rho$ is a holomorphic map $F\colon
   S_\rho\to\mathbb{C}^M$ with $F(x)=f(\pi(x))$ for $x\in\mathbb{R}^d$.
1. A *lift* of a continuous map $f\colon\mathbb{T}^d\to\mathbb{T}^{d'}$ is a continuous map $F\colon\mathbb{R}^d\to\mathbb{R}^{d'}$ with
   $\pi\circ F=f\circ\pi$, that is, a lift of $f\circ\pi$ through $\pi\colon\mathbb{R}^{d'}\to\mathbb{T}^{d'}$. The map $f$ is
   *real-analytic* if it has a real-analytic lift.
1. A *real-analytic diffeomorphism* of $\mathbb{T}^d$ is a bijective real-analytic map $\mathbb{T}^d\to\mathbb{T}^d$ whose inverse is
   real-analytic.
:::

:::{prf:proposition} Lifts of maps of tori
:label: prop-lifts-of-maps-of-tori

Let $f\colon\mathbb{T}^d\to\mathbb{T}^{d'}$ be continuous.

1. The map $f$ has a lift $F$, and its lifts are the maps $F+k$ with $k\in\mathbb{Z}^{d'}$. There is exactly one integer matrix $A$ with
   $d'$ rows and $d$ columns such that

   $$
     F(x+m)=F(x)+Am\qquad\text{for all }x\in\mathbb{R}^d\text{ and }m\in\mathbb{Z}^d ,
   $$

   and it does not depend on the choice of $F$. Conversely, every continuous map $F$ with this property, for an integer matrix $A$, is a
   lift of exactly one map $\mathbb{T}^d\to\mathbb{T}^{d'}$.
1. Let $d'=d$, and let $f$ be a homeomorphism. Then $A$ is invertible over $\mathbb{Z}$, and $F$ is a homeomorphism of $\mathbb{R}^d$ whose
   inverse is a lift of $f^{-1}$, with the matrix $A^{-1}$.
1. The map $f$ is real-analytic if and only if the functions $e_{\varepsilon_j}\circ f\colon\mathbb{T}^d\to\mathbb{C}$ with $j=1,\dots,d'$
   are real-analytic. In this case every lift of $f$ is real-analytic.
1. Let $d'=d$, and let $f$ be bijective and real-analytic with a lift $F$ such that $\det DF(x)\neq0$ for all $x\in\mathbb{R}^d$. Then $f$
   is a real-analytic diffeomorphism.
:::

:::{prf:proof}
(1) The space $\mathbb{R}^d$ is contractible, by the homotopy $(x,s)\mapsto sx$. So it is simply connected
({prf:ref}`prop-simply-connected-permanence`(2)), and it is path-connected and locally path-connected. Let $h_j=e_{\varepsilon_j}\circ
f\circ\pi$, which is a continuous map from $\mathbb{R}^d$ to the unit circle. The map $s\mapsto e^{2\pi is}$ is a covering map of
$\mathbb{R}$ onto the circle ({prf:ref}`ex-covering-maps`(1)). By {prf:ref}`thm-lifting-criterion`(2) there is a continuous function
$F_j\colon\mathbb{R}^d\to\mathbb{R}$ with $e^{2\pi iF_j}=h_j$. The map $s+\mathbb{Z}\mapsto e^{2\pi is}$ is injective
({prf:ref}`thm-circle-isomorphism`(1)). So $F_j(x)+\mathbb{Z}$ is the $j$-th coordinate of $f(\pi(x))$, and $F=(F_1,\dots,F_{d'})$ is a
lift.

A continuous map from $\mathbb{R}^d$ to $\mathbb{R}^{d'}$ with values in $\mathbb{Z}^{d'}$ is constant, because $\mathbb{R}^d$ is connected.
The difference of two lifts has values in the kernel $\mathbb{Z}^{d'}$ of $\pi$, so it is constant. For $m\in\mathbb{Z}^d$ the map $x\mapsto
F(x+m)-F(x)$ has values in $\mathbb{Z}^{d'}$ for the same reason, and so it is a constant $c(m)$. From $F(x+m+m')-F(x)=c(m')+c(m)$ we see
that $c$ is a homomorphism $\mathbb{Z}^d\to\mathbb{Z}^{d'}$, which is given by an integer matrix $A$. It is the same for $F+k$. Conversely,
if $F$ is continuous with $F(x+m)=F(x)+Am$, then $\pi(F(x))$ depends only on $\pi(x)$, and this defines $f$. It is continuous because $\pi$
is open and surjective.

(2) Let $G$ be a lift of $f^{-1}$, with the matrix $B$. Then $G\circ F$ is a lift of the identity, so $G\circ F=\mathrm{id}+k$ for some
$k\in\mathbb{Z}^d$ by (1). We replace $G$ by $G-k$ and obtain $G\circ F=\mathrm{id}$. Similarly $F\circ G=\mathrm{id}+k'$, and $F=F\circ
G\circ F=F+k'$ gives $k'=0$. So $F$ is a homeomorphism with the inverse $G$. From $x+m=G(F(x+m))=G(F(x)+Am)=x+BAm$ we obtain $BA=1$, and
$AB=1$ in the same way.

(3) If $f$ has a real-analytic lift $F$, then $e_{\varepsilon_j}(f(\pi(x)))=e^{2\pi iF_j(x)}$ is real-analytic by
{prf:ref}`prop-rules-for-real-analytic-functions`(2). Conversely, let the functions $h_j$ above be real-analytic, and let $F$ be any lift of
$f$. Let $a\in\mathbb{R}^d$, and let $\operatorname{Log}$ be the principal branch of the logarithm, which is holomorphic on the disc of the
$w\in\mathbb{C}$ with $|w-1|<1$. For $x$ near $a$ the number $h_j(x)/h_j(a)=e^{2\pi i(F_j(x)-F_j(a))}$ belongs to this disc, and
$|F_j(x)-F_j(a)|<\frac12$, so that

$$
F_j(x)=F_j(a)+\frac1{2\pi i}\operatorname{Log}\frac{h_j(x)}{h_j(a)} .
$$

So $F_j$ is real-analytic near $a$ by {prf:ref}`prop-rules-for-real-analytic-functions`(1) and (2).

(4) By {prf:ref}`prop-properties-of-the-torus`(1) and {prf:ref}`thm-compact-to-hausdorff`(2) the map $f$ is a homeomorphism, and by (2) and
(3) its lift $F$ is a real-analytic homeomorphism of $\mathbb{R}^d$ whose inverse is a lift of $f^{-1}$. By
{prf:ref}`thm-real-analytic-inverse-function`(1) this inverse is real-analytic.
:::

The *matrix* of $f$ is the matrix $A$ in {prf:ref}`prop-lifts-of-maps-of-tori`(1). The function $x\mapsto F(x)-Ax$ is
$\mathbb{Z}^d$-periodic. So a real-analytic map $\mathbb{T}^d\to\mathbb{T}^{d'}$ is given by an integer matrix and a real-analytic function
$\mathbb{T}^d\to\mathbb{R}^{d'}$, which is determined up to a constant in $\mathbb{Z}^{d'}$.

:::{prf:lemma} Images of densities
:label: lem-densities-under-diffeomorphisms-of-tori

Let $f\colon\mathbb{T}^d\to\mathbb{T}^d$ be a homeomorphism with a lift $F$ of class $C^1$ such that $\det DF(x)\neq0$ for all
$x\in\mathbb{R}^d$, and let $p\colon\mathbb{T}^d\to[0,\infty)$ be a Borel function.

1. The image of the measure $p\lambda$ under $f$ is $p'\lambda$, where $p'\colon\mathbb{T}^d\to[0,\infty)$ is the Borel function with

   $$
     p'(f(\pi(x)))=\frac{p(\pi(x))}{|\det DF(x)|}\qquad(x\in\mathbb{R}^d).
   $$
1. We have $f_*(p\lambda)=\lambda$ if and only if $p(\pi(x))=|\det DF(x)|$ for almost every $x\in\mathbb{R}^d$. In particular $f$ preserves
   $\lambda$ if and only if $|\det DF(x)|=1$ for all $x\in\mathbb{R}^d$.
:::

:::{prf:proof}
(1) Let $A$ be the matrix of $f$. From $F(x+m)=F(x)+Am$ it follows that $\det DF$ is $\mathbb{Z}^d$-periodic. Since $f$ is bijective, $p'$
is well defined, and it is a Borel function because $f$ is a homeomorphism. By {prf:ref}`prop-lifts-of-maps-of-tori`(2) the map $F$ is a
homeomorphism of $\mathbb{R}^d$ and $A\mathbb{Z}^d=\mathbb{Z}^d$. Let $Q=(0,1]^d$. The sets $Q+m$ with $m\in\mathbb{Z}^d$ partition
$\mathbb{R}^d$, so the sets $F(Q+m)=F(Q)+Am$ do so as well, and these are the sets $F(Q)+m$ with $m\in\mathbb{Z}^d$. Hence for every Borel
function $h\colon\mathbb{R}^d\to[0,\infty]$ that is $\mathbb{Z}^d$-periodic

$$
\int_{F(Q)}h\,dy=\sum_{m\in\mathbb{Z}^d}\int_{F(Q)\cap(Q+m)}h\,dy=\sum_{m\in\mathbb{Z}^d}\int_{(F(Q)-m)\cap Q}h\,dy=\int_Qh\,dy .
$$

Let $B\subseteq\mathbb{T}^d$ be a Borel set with the indicator function $1_B$. By {prf:ref}`prop-properties-of-the-torus`(3), by the
definition of $p'$, by the change of variables $y=F(x)$ ({prf:ref}`cor-change-of-variables-for-diffeomorphisms`), and by the preceding
formula for $h=(1_Bp')\circ\pi$,

$$
\begin{aligned}
f_*(p\lambda)(B)&=\int_Q1_B(\pi(F(x)))\,p(\pi(x))\,dx\\
&=\int_Q1_B(\pi(F(x)))\,p'(\pi(F(x)))\,|\det DF(x)|\,dx\\
&=\int_{F(Q)}1_B(\pi(y))\,p'(\pi(y))\,dy=\int_Q1_B(\pi(y))\,p'(\pi(y))\,dy=\int_Bp'\,d\lambda .
\end{aligned}
$$

(2) By (1) the equality $f_*(p\lambda)=\lambda$ holds if and only if $p'=1$ almost everywhere for $\lambda$, that is, if the periodic set of
the $y\in\mathbb{R}^d$ with $p'(\pi(y))\neq1$ is a null set. By {prf:ref}`cor-change-of-variables-for-diffeomorphisms` a Borel set
$E\subseteq\mathbb{R}^d$ is a null set if and only if $F(E)$ is one, because $|\det DF|>0$. So the condition means that $p(\pi(x))=|\det
DF(x)|$ for almost every $x$. For $p=1$ this holds almost everywhere if and only if it holds everywhere, because $\det DF$ is continuous.
:::

:::{prf:theorem} Fourier coefficients of real-analytic functions
:label: thm-fourier-coefficients-of-real-analytic-functions

Let $f\colon\mathbb{T}^d\to\mathbb{C}$ be a continuous function.

1. Let $\rho>0$, and let $F$ be a holomorphic extension of $f$ to $S_\rho$ with $|F|\leq M$ on $S_\rho$. Then $|\widehat f(n)|\leq
   M\,e^{-2\pi\rho|n|_1}$ for all $n\in\mathbb{Z}^d$.
1. Let $\rho>0$ and $C\geq0$ be numbers with $|\widehat f(n)|\leq C\,e^{-2\pi\rho|n|_1}$ for all $n\in\mathbb{Z}^d$. Then the series

   $$
     F(z)=\sum_{n\in\mathbb{Z}^d}\widehat f(n)\,e^{2\pi i\langle n,z\rangle}
   $$

   converges absolutely for $z\in S_\rho$, and uniformly on $\overline S_\sigma$ for $0\leq\sigma<\rho$. Its sum is a holomorphic extension
   of $f$ to $S_\rho$, and

   $$
     |F(z)|\leq C\Bigl(\frac{1+q}{1-q}\Bigr)^d\qquad\text{for }z\in\overline S_\sigma,\quad\text{where }q=e^{-2\pi(\rho-\sigma)} .
   $$
1. The following conditions are equivalent: (a) $f$ is real-analytic; (b) $f$ has a holomorphic extension to $S_\rho$ for some $\rho>0$; (c)
   there are numbers $C\geq0$ and $c>0$ with $|\widehat f(n)|\leq C\,e^{-c|n|_1}$ for all $n\in\mathbb{Z}^d$.

A function has at most one holomorphic extension to $S_\rho$, and this extension is $\mathbb{Z}^d$-periodic.
:::

:::{prf:proof}
The strip $S_\rho$ is convex, and so it is connected. By {prf:ref}`lem-holomorphic-functions-vanishing-at-real-points`(1) two holomorphic
extensions of $f$ to $S_\rho$ are equal. If $F$ is one and $m\in\mathbb{Z}^d$, then $z\mapsto F(z+m)$ is another one, so $F$ is
$\mathbb{Z}^d$-periodic.

(1) The function $h(z)=F(z)e^{-2\pi i\langle n,z\rangle}$ is holomorphic and $\mathbb{Z}^d$-periodic on $S_\rho$. For $y\in(-\rho,\rho)^d$
let

$$
\Phi(y)=\int_{[0,1]^d}h(x+iy)\,dx .
$$

The derivative of $y_j\mapsto h(x+iy)$ is $i\,\partial_jh(x+iy)$, which is bounded for $x\in[0,1]^d$ and $y$ in a compact subset of
$(-\rho,\rho)^d$. By {prf:ref}`thm-integrals-with-parameter`(2) and Fubini's theorem ({prf:ref}`thm-fubini`)

$$
\frac{\partial\Phi}{\partial y_j}(y)=i\int_{[0,1]^{d-1}}\Bigl(\int_0^1\partial_jh(x+iy)\,dx_j\Bigr)\,\prod_{k\neq j}dx_k=0 ,
$$

since the inner integral is the difference of the values of $h$ at two points that differ by $\varepsilon_j$
({prf:ref}`thm-second-fundamental-theorem-of-calculus`(1)). So $\Phi$ is constant on the cube $(-\rho,\rho)^d$. By
{prf:ref}`prop-properties-of-the-torus`(3) we have $\Phi(0)=\widehat f(n)$. Let $0<\sigma<\rho$, and let $y_j=-\sigma$ if $n_j>0$,
$y_j=\sigma$ if $n_j<0$, and $y_j=0$ if $n_j=0$. Then $|e^{-2\pi i\langle n,x+iy\rangle}|=e^{2\pi\langle n,y\rangle}=e^{-2\pi\sigma|n|_1}$,
and so $|\widehat f(n)|=|\Phi(y)|\leq M\,e^{-2\pi\sigma|n|_1}$. Now let $\sigma$ tend to $\rho$.

(2) Let $0\leq\sigma<\rho$ and $z\in\overline S_\sigma$. Then $|e^{2\pi i\langle n,z\rangle}|=e^{-2\pi\langle
n,\operatorname{Im}z\rangle}\leq e^{2\pi\sigma|n|_1}$. So the term with the index $n$ is at most $C\,q^{|n|_1}$, and

$$
\sum_{n\in\mathbb{Z}^d}q^{|n|_1}=\Bigl(\sum_{k\in\mathbb{Z}}q^{|k|}\Bigr)^d=\Bigl(\frac{1+q}{1-q}\Bigr)^d .
$$

This proves the convergence and the bound. The sum $F$ is holomorphic on $S_\rho$ by {prf:ref}`thm-limits-holomorphic-several-variables`,
because every compact subset of $S_\rho$ is contained in some $\overline S_\sigma$ with $\sigma<\rho$. On $\mathbb{R}^d$ the function $F$ is
continuous and $\mathbb{Z}^d$-periodic, so $F=g\circ\pi$ on $\mathbb{R}^d$ with the continuous function $g=\sum_n\widehat f(n)e_n$. The
series converges uniformly on $\mathbb{T}^d$. So we can integrate term by term, and $\widehat g(n)=\widehat f(n)$ for all $n$ by
{prf:ref}`prop-rules-for-the-characters-of-the-torus`. By {prf:ref}`thm-fourier-series-on-the-torus` the function $f-g$ is $0$ almost
everywhere. The set $\{f\neq g\}$ is open, and nonempty open sets have positive measure ({prf:ref}`prop-haar-measure-properties`(1)). So
$f=g$.

(3) (a)$\Rightarrow$(b): By {prf:ref}`prop-holomorphic-extensions-of-real-analytic-functions`(1) there are an open set
$\Omega\subseteq\mathbb{C}^d$ that contains $\mathbb{R}^d$ and a holomorphic function $G$ on $\Omega$ with $G=f\circ\pi$ on $\mathbb{R}^d$.
The cube $[0,1]^d$ is compact, so there is $r>0$ with $P(a,r)\subseteq\Omega$ for all $a\in[0,1]^d$. For $b\in\mathbb{R}^d$ choose
$m\in\mathbb{Z}^d$ with $b-m\in[0,1]^d$, and let $F_b(z)=G(z-m)$ for $z\in P(b,r)$. At the real points $x$ of $P(b,r)$ we have
$F_b(x)=f(\pi(x-m))=f(\pi(x))$. So {prf:ref}`lem-holomorphic-functions-vanishing-at-real-points`(2), for the set $\mathbb{R}^d$, gives a
holomorphic extension of $f$ to the union of the polydiscs $P(b,r)$ with $b\in\mathbb{R}^d$. This union is $S_r$, since $z\in
P(\operatorname{Re}z,r)$ for $z\in S_r$.

(b)$\Rightarrow$(c): Let $F$ be a holomorphic extension of $f$ to $S_\rho$, and let $0<\sigma<\rho$. The function $F$ is bounded on the
compact set of the $z\in\overline S_\sigma$ with $0\leq\operatorname{Re}z_j\leq1$ for all $j$, and it is $\mathbb{Z}^d$-periodic. So it is
bounded on $S_\sigma$, and (1) for $\sigma$ gives (c) with $c=2\pi\sigma$.

(c)$\Rightarrow$(a): By (2) with $\rho=c/2\pi$ the function $f\circ\pi$ is the restriction of a holomorphic function on $S_\rho$, and
$\mathbb{R}^d$ is the set of the real points of $S_\rho$. So {prf:ref}`prop-holomorphic-extensions-of-real-analytic-functions`(1) gives (a).
:::

:::{prf:corollary} Fourier criterion for maps between tori
:label: cor-fourier-coefficients-of-real-analytic-maps-of-tori

A continuous map $f\colon\mathbb{T}^d\to\mathbb{T}^{d'}$ is real-analytic if and only if there is an integer $m\geq1$ such that

$$
|\widehat{e_{\varepsilon_j}\circ f}(n)|\leq m\,e^{-|n|_1/m}\qquad\text{for all }n\in\mathbb{Z}^d\text{ and }j=1,\dots,d' .
$$
:::

:::{prf:proof}
By {prf:ref}`prop-lifts-of-maps-of-tori`(3) the map $f$ is real-analytic if and only if the functions $e_{\varepsilon_j}\circ f$ are. By
{prf:ref}`thm-fourier-coefficients-of-real-analytic-functions`(3) this holds if and only if there are $C\geq0$ and $c>0$ with
$|\widehat{e_{\varepsilon_j}\circ f}(n)|\leq Ce^{-c|n|_1}$ for all $n$ and $j$, and then the asserted inequality holds for every integer
$m\geq\max(1,C,1/c)$.
:::

:::{prf:proposition} Estimates of the derivatives
:label: prop-derivative-estimates-on-strips

Let $0\leq\sigma<\rho$.

1. Let $F\colon S_\rho\to\mathbb{C}$ be holomorphic with $|F|\leq M$. Then for all $\alpha\in\mathbb{N}^d$ and $z\in\overline S_\sigma$

   $$
     |\partial^\alpha F(z)|\leq\frac{\alpha!\,M}{(\rho-\sigma)^{|\alpha|}} .
   $$

   In particular $|\partial^\alpha F(x)|\leq\alpha!\,M/\rho^{|\alpha|}$ for $x\in\mathbb{R}^d$.
1. Let $F,F_1,F_2,\dots$ be holomorphic functions on $S_\rho$ such that $F_k\to F$ uniformly on $S_\rho$. Then $\partial^\alpha
   F_k\to\partial^\alpha F$ uniformly on $\overline S_\sigma$ for every $\alpha$. So if $F_k$ and $F$ are holomorphic extensions of
   functions $f_k$ and $f$ on $\mathbb{T}^d$, then $f_k\to f$ in $C^\infty(\mathbb{T}^d;\mathbb{C})$.
1. A function $f\in C^\infty(\mathbb{T}^d;\mathbb{C})$ is real-analytic if and only if there are $C\geq0$ and $r>0$ with
   $\max_{u\in\mathbb{T}^d}|\partial^\alpha f(u)|\leq C\,\alpha!/r^{|\alpha|}$ for all $\alpha\in\mathbb{N}^d$.
:::

:::{prf:proof}
(1) For $z\in\overline S_\sigma$ we have $P(z,\rho-\sigma)\subseteq S_\rho$, and the claim is Cauchy's inequality
({prf:ref}`thm-cauchy-inequalities-polydisc`(3)).

(2) This follows from (1) for the functions $F_k-F$; for the last claim take $\sigma=0$.

(3) Let $f$ be real-analytic. By {prf:ref}`thm-fourier-coefficients-of-real-analytic-functions` it has a holomorphic extension to a strip,
and this extension is bounded on a smaller strip $S_r$, because it is continuous and $\mathbb{Z}^d$-periodic. So (1) gives the estimates.

Conversely, suppose that the estimates hold. If $h$ is a $\mathbb{Z}^d$-periodic function of class $C^1$ on $\mathbb{R}^d$, then integration
by parts in the variable $x_j$ ({prf:ref}`thm-integration-by-parts-on-an-interval`) gives

$$
\int_{[0,1]^d}\partial_jh(x)\,e^{-2\pi i\langle n,x\rangle}\,dx=2\pi in_j\int_{[0,1]^d}h(x)\,e^{-2\pi i\langle n,x\rangle}\,dx ,
$$

because the boundary terms cancel. By induction $\widehat{\partial^\alpha f}(n)=\prod_j(2\pi in_j)^{\alpha_j}\,\widehat f(n)$, where a
factor with $\alpha_j=0$ is $1$. The coefficients of $\partial^\alpha f$ are bounded by its maximum, and $\alpha_j!\leq\alpha_j^{\alpha_j}$
with $0^0=1$. So for every $\alpha$ such that $\alpha_j=0$ if $n_j=0$

$$
|\widehat f(n)|\leq C\prod_{j:\,\alpha_j\neq0}\Bigl(\frac{\alpha_j}{2\pi r|n_j|}\Bigr)^{\alpha_j} .
$$

Let $\alpha_j$ be the largest integer with $\alpha_j\leq2\pi r|n_j|/e$. Then the factor with the index $j$ is at most $e^{-\alpha_j}\leq
e\cdot e^{-2\pi r|n_j|/e}$, and the last bound is at least $1$ if $\alpha_j=0$. Hence $|\widehat f(n)|\leq C\,e^d\,e^{-(2\pi r/e)|n|_1}$,
and $f$ is real-analytic by {prf:ref}`thm-fourier-coefficients-of-real-analytic-functions`(3).
:::

:::{prf:proposition} Compact sets of real-analytic functions
:label: prop-compact-sets-of-real-analytic-functions

Let $M\geq1$. For an integer $m\geq1$ let $K_m$ be the set of the continuous functions $V\colon\mathbb{T}^d\to\mathbb{C}^M$ with

$$
|\widehat V(n)|\leq m\,e^{-|n|_1/m}\qquad\text{for all }n\in\mathbb{Z}^d .
$$

1. We have $K_m\subseteq K_{m+1}$ for all $m$, and $\bigcup_{m\geq1}K_m$ is the set of the real-analytic functions
   $\mathbb{T}^d\to\mathbb{C}^M$.
1. Every $V\in K_m$ has a holomorphic extension to the strip $S_{1/(2\pi m)}$, and $\sup_{V\in K_m}\|V\|_{C^k}<\infty$ for every
   $k\in\mathbb{N}$.
1. The set $K_m$ is a compact subset of $C^\infty(\mathbb{T}^d;\mathbb{C}^M)$. For $V,V_1,V_2,\dots\in K_m$ the following are equivalent:
   $V_i\to V$ in $C^\infty(\mathbb{T}^d;\mathbb{C}^M)$; $V_i\to V$ uniformly; $\widehat V_i(n)\to\widehat V(n)$ for every
   $n\in\mathbb{Z}^d$.
1. Let $E$ be a closed subset of $C^\infty(\mathbb{T}^d;\mathbb{C}^M)$. Then the set of the real-analytic elements of $E$ is the union of
   the compact sets $K_m\cap E$ with $m\geq1$. In particular it is a Borel set.
:::

:::{prf:proof}
(1) The numbers $m$ and $e^{-|n|_1/m}$ do not decrease if $m$ increases. For the union we apply
{prf:ref}`thm-fourier-coefficients-of-real-analytic-functions`(3) to the components of $V$. If their coefficients satisfy the estimate (c)
with the constants $C$ and $c$, then $V\in K_m$ for every integer $m\geq\max(1,C,1/c)$.

(2) Let $V\in K_m$. {prf:ref}`thm-fourier-coefficients-of-real-analytic-functions`(2) for $\rho=1/(2\pi m)$ gives the extension
$F(z)=\sum_n\widehat V(n)e^{2\pi i\langle n,z\rangle}$ to $S_\rho$, and the series converges uniformly on every compact subset of $S_\rho$.
By {prf:ref}`thm-limits-holomorphic-several-variables` it can be differentiated term by term. So for $|\alpha|\leq k$

$$
\partial^\alpha V=\sum_{n\in\mathbb{Z}^d}\Bigl(\prod_j(2\pi in_j)^{\alpha_j}\Bigr)\widehat V(n)\,e_n,\qquad
\|V\|_{C^k}\leq\sum_{n\in\mathbb{Z}^d}(1+2\pi|n|_1)^k\,|\widehat V(n)| .
$$ (eq-derivatives-of-fourier-series)

The second sum is at most $\sum_n(1+2\pi|n|_1)^km\,e^{-|n|_1/m}<\infty$.

(3) Let $V_1,V_2,\dots\in K_m$. For every $n$ the vectors $\widehat V_i(n)$ belong to a compact subset of $\mathbb{C}^M$, and $\mathbb{Z}^d$
is countable. By the diagonal procedure there is a subsequence along which $\widehat V_i(n)$ converges for every $n$ to a vector $c_n$ with
$|c_n|\leq me^{-|n|_1/m}$. The series $V=\sum_nc_ne_n$ converges uniformly, and termwise integration gives $\widehat V(n)=c_n$. So $V\in
K_m$ and $V_i-V\in K_{2m}$. By {eq}`eq-derivatives-of-fourier-series` for $V_i-V$

$$
\|V_i-V\|_{C^k}\leq\sum_{n\in\mathbb{Z}^d}(1+2\pi|n|_1)^k\,|\widehat V_i(n)-c_n| .
$$

Along the subsequence every term converges to $0$, and the terms are at most $2m(1+2\pi|n|_1)^ke^{-|n|_1/m}$, which has a finite sum over
$n$. So the right side converges to $0$ ({prf:ref}`thm-dominated-convergence`, for the counting measure). This proves that every sequence in
$K_m$ has a subsequence that converges in $C^\infty(\mathbb{T}^d;\mathbb{C}^M)$ to an element of $K_m$. The space is metrizable, and so
$K_m$ is compact. The same argument shows that the third condition implies the first. The first implies the second, and the second implies
the third, because $|\widehat V_i(n)-\widehat V(n)|\leq\max_u|V_i(u)-V(u)|$.

(4) By (1) the set of the real-analytic elements of $E$ is the union of the sets $K_m\cap E$. These are compact by (3), and so they are
closed.
:::

In (4) one can take for $E$ the set of the functions with values in $\mathbb{R}^M$. If $M=d$ and $J\subseteq\{1,\dots,d\}$, one can also
take the set of the $V=(V_1,\dots,V_d)$ with $\sum_{j\in J}\partial_jV_j=0$, which is closed because $V\mapsto\partial_jV_j$ is continuous
for the norms $\|\cdot\|_{C^1}$ and $\|\cdot\|_{C^0}$. These are the vector fields on the torus whose divergence in the coordinates with an
index in $J$ vanishes.

:::{prf:example} Strips and rates of decay
:label: ex-strips-and-fourier-coefficients

1. A trigonometric polynomial, that is, a finite linear combination $\sum_nc_ne_n$ of characters, has the holomorphic extension
   $z\mapsto\sum_nc_ne^{2\pi i\langle n,z\rangle}$ to the whole space $\mathbb{C}^d$.
1. Let $d=1$ and $a>1$, and let $f(\pi(x))=1/(a-\cos2\pi x)$. Let $\rho_0=\frac1{2\pi}\log(a+\sqrt{a^2-1})$, so that $\cosh2\pi\rho_0=a$.
   For $|\operatorname{Im}z|<\rho_0$ we have $|\cos2\pi z|\leq\cosh(2\pi\operatorname{Im}z)<a$, and so $1/(a-\cos2\pi z)$ is a holomorphic
   extension of $f$ to $S_{\rho_0}$. There is none to a larger strip. For it would be continuous at $i\rho_0$, and by uniqueness it would
   agree with the given one on $S_{\rho_0}$, which is not bounded near $i\rho_0$, because $\cos(2\pi i\rho_0)=a$. Let
   $q=e^{-2\pi\rho_0}=a-\sqrt{a^2-1}$. Two geometric series give

   $$
     \sum_{n\in\mathbb{Z}}q^{|n|}e^{2\pi inx}=\frac{1-q^2}{1-2q\cos2\pi x+q^2}=\frac{\sqrt{a^2-1}}{a-\cos2\pi x},
   $$

   since $q^{-1}+q=2a$ and $q^{-1}-q=2\sqrt{a^2-1}$. So $\widehat f(n)=e^{-2\pi\rho_0|n|}/\sqrt{a^2-1}$ for all $n\in\mathbb{Z}$, and the
   rate of the decay is the one that belongs to the width $\rho_0$ in {prf:ref}`thm-fourier-coefficients-of-real-analytic-functions`.
1. The function $f=\sum_{n\in\mathbb{Z}}e^{-\sqrt{|n|}}e_n$ on $\mathbb{T}$ is of class $C^\infty$. For the sum $\sum_n|n|^ke^{-\sqrt{|n|}}$
   is finite for every $k$, so that all the differentiated series converge uniformly. Its coefficients $e^{-\sqrt{|n|}}$ are not bounded by
   $Ce^{-c|n|}$ for any $C$ and $c>0$. So $f$ is not real-analytic.
:::

(sec-shears-and-limits-of-entire-lifts)=
## Shears and limits of entire lifts

:::{prf:lemma} Convergence in measure of maps that preserve the Haar measure
:label: lem-convergence-in-measure-of-maps-of-the-torus

Let $T,T_1,T_2,\dots$ be Borel maps $\mathbb{T}^d\to\mathbb{T}^d$ that preserve $\lambda$.

1. The following conditions are equivalent: (a) $\lambda(\{u:\|T_k(u)-T(u)\|\geq\varepsilon\})\to0$ for every $\varepsilon>0$; (b)
   $\lambda(T_k^{-1}(B)\mathbin{\triangle}T^{-1}(B))\to0$ for every Borel set $B\subseteq\mathbb{T}^d$.
1. If moreover $T',T'_1,T'_2,\dots$ are Borel maps that preserve $\lambda$, and (b) holds for $(T_k)$ and $T$ and for $(T'_k)$ and $T'$,
   then (b) holds for $(T_k\circ T'_k)$ and $T\circ T'$.
1. If the maps $T$ and $T_k$ are bijective with Borel inverses, so that they are automorphisms of $(\mathbb{T}^d,\lambda)$, then (a) and (b)
   are equivalent to $\lambda(T_k(B)\mathbin{\triangle}T(B))\to0$ for every Borel set $B$, which is the convergence of $T_k$ to $T$ in the
   weak topology of the group of automorphisms.
:::

:::{prf:proof}
(1) (a)$\Rightarrow$(b): Let $B$ be a Borel set and $\varepsilon>0$. By {prf:ref}`thm-density-continuous-functions`, items (1) and (3),
there is a continuous function $\varphi\colon\mathbb{T}^d\to\mathbb{R}$ with $\int|1_B-\varphi|\,d\lambda\leq\varepsilon$. It is uniformly
continuous ({prf:ref}`thm-heine-cantor`), so there is $\delta>0$ with $|\varphi(u)-\varphi(v)|\leq\varepsilon$ for $\|u-v\|<\delta$. Since
$T_k$ and $T$ preserve $\lambda$,

$$
\begin{aligned}
\lambda(T_k^{-1}(B)\mathbin{\triangle}T^{-1}(B))&=\int|1_B\circ T_k-1_B\circ T|\,d\lambda\leq2\varepsilon+\int|\varphi\circ T_k-\varphi\circ T|\,d\lambda\\
&\leq3\varepsilon+2\max|\varphi|\;\lambda(\{\|T_k-T\|\geq\delta\}),
\end{aligned}
$$

and the last term converges to $0$ by (a).

(b)$\Rightarrow$(a): Let $\varepsilon>0$. The space $\mathbb{T}^d$ has a partition into finitely many Borel sets $B_1,\dots,B_r$ of diameter
less than $\varepsilon$. If $\|T_k(u)-T(u)\|\geq\varepsilon$ and $T(u)\in B_i$, then $T_k(u)\notin B_i$, and so $u\in T^{-1}(B_i)\setminus
T_k^{-1}(B_i)$. So the measure in (a) is at most $\sum_i\lambda(T_k^{-1}(B_i)\mathbin{\triangle}T^{-1}(B_i))$, which converges to $0$.

(2) Since $T'_k$ preserves $\lambda$, the measure of $T_k'^{-1}(T_k^{-1}(B))\mathbin{\triangle}T'^{-1}(T^{-1}(B))$ is at most

$$
\lambda(T_k^{-1}(B)\mathbin{\triangle}T^{-1}(B))+\lambda(T_k'^{-1}(T^{-1}(B))\mathbin{\triangle}T'^{-1}(T^{-1}(B))),
$$

and both terms converge to $0$.

(3) Let $B$ be a Borel set and $C=T(B)$. Since $T_k$ preserves $\lambda$ and is bijective,
$\lambda(T_k(B)\mathbin{\triangle}T(B))=\lambda(B\mathbin{\triangle}T_k^{-1}(T(B)))=\lambda(T^{-1}(C)\mathbin{\triangle}T_k^{-1}(C))$. As
$B$ runs through the Borel sets, so does $C$. The last remark follows from the definition of the weak topology
({prf:ref}`def-automorphism-group-of-a-probability-space`).
:::

:::{prf:lemma} Approximation by trigonometric polynomials
:label: lem-approximation-by-trigonometric-polynomials

Let $g\colon\mathbb{T}^d\to\mathbb{R}$ be a Borel function. There are trigonometric polynomials $p_1,p_2,\dots$, that is, finite linear
combinations of characters, with real values that converge to $g$ in measure for $\lambda$, such that for every $w\in\mathbb{T}^d$ with
$g(u+w)=g(u)$ for almost every $u$ we have $p_k(u+w)=p_k(u)$ for all $k$ and all $u$.
:::

:::{prf:proof}
For $k\geq1$ let $g_k(u)=g(u)$ if $|g(u)|\leq k$, and $g_k(u)=0$ otherwise. The function $g_k$ is bounded, and $\lambda(\{g_k\neq g\})\to0$,
because $g$ has finite values. By {prf:ref}`thm-fourier-series-on-the-torus` there is an integer $l_k$ such that

$$
p_k=\sum_{|n|_1\leq l_k}\widehat{g_k}(n)\,e_n\qquad\text{satisfies}\qquad\int|p_k-g_k|^2\,d\lambda\leq\frac1{k^2} .
$$

Since $g_k$ is real, $\widehat{g_k}(-n)=\overline{\widehat{g_k}(n)}$, and so $p_k$ has real values. By Markov's inequality
({prf:ref}`prop-markov-inequality`) $\lambda(\{|p_k-g_k|\geq\varepsilon\})\leq1/(k\varepsilon)^2$ for $\varepsilon>0$. Hence $p_k\to g$ in
measure.

Let $w$ be an element with $g(u+w)=g(u)$ for almost every $u$. Then $g_k(u+w)=g_k(u)$ for almost every $u$, and the invariance of $\lambda$
under translations gives

$$
\widehat{g_k}(n)=\int g_k(u+w)\,\overline{e_n(u+w)}\,d\lambda(u)=\overline{e_n(w)}\,\widehat{g_k}(n) .
$$

So $e_n(w)=1$ for every $n$ with $\widehat{g_k}(n)\neq0$, and then $e_n(u+w)=e_n(u)$ for all $u$.
:::

:::{prf:definition} Shear of a torus
:label: def-shear-of-a-torus

Let $1\leq j\leq d$, and let $g\colon\mathbb{T}^d\to\mathbb{R}$ be a Borel function that does not depend on the $j$-th coordinate, that is,
$g(u+\pi(s\varepsilon_j))=g(u)$ for all $u\in\mathbb{T}^d$ and $s\in\mathbb{R}$. The *shear* in the direction $j$ by $g$ is the map

$$
S_{j,g}\colon\mathbb{T}^d\to\mathbb{T}^d,\qquad S_{j,g}(u)=u+\pi(g(u)\varepsilon_j) .
$$

It is a *step shear* if $g$ is a finite linear combination of indicator functions of sets $\pi(\prod_i[a_i,b_i))$ with $a,b\in\mathbb{R}^d$.
:::

For $d=2$ and a step function $s$ on the circle, the step shear $(x,y)\mapsto(x,y+s(x))$ cuts the torus into finitely many vertical strips
and moves every strip along itself. If $s$ has the period $1/q$, then this map commutes with the translation by $(1/q,0)$, and the shears
$(x,y)\mapsto(x+s(y),y)$ always do.

:::{prf:proposition} Approximation of step shears
:label: prop-approximation-of-step-shears

1. Shears are automorphisms of $(\mathbb{T}^d,\lambda)$. If $g$ and $h$ do not depend on the $j$-th coordinate, then $S_{j,g}\circ
   S_{j,h}=S_{j,g+h}$, so that $S_{j,-g}$ is the inverse of $S_{j,g}$. If $w\in\mathbb{T}^d$ and $g(u+w)=g(u)$ for all $u$, then $S_{j,g}$
   commutes with $R_w$.
1. If $g_k\to g$ in measure, where $g$ and all $g_k$ do not depend on the $j$-th coordinate, then $S_{j,g_k}\to S_{j,g}$ in the weak
   topology.
1. Let $p$ be a trigonometric polynomial with real values that does not depend on the $j$-th coordinate, and let $P$ be its holomorphic
   extension to $\mathbb{C}^d$. Then the map

   $$
     \mathbb{C}\times\mathbb{C}^d\to\mathbb{C}^d,\qquad(s,z)\mapsto\Sigma_s(z)=z+sP(z)\varepsilon_j,
   $$

   is holomorphic, and $\Sigma_s\circ\Sigma_{s'}=\Sigma_{s+s'}$ for $s,s'\in\mathbb{C}$. So $\Sigma_s$ is biholomorphic with the inverse
   $\Sigma_{-s}$. If $\omega\in\mathbb{R}^d$ and $p(u+\pi(\omega))=p(u)$ for all $u$, then $\Sigma_s(z+\omega)=\Sigma_s(z)+\omega$. For
   $s\in\mathbb{R}$ the map $\Sigma_s$ takes $\mathbb{R}^d$ to $\mathbb{R}^d$, and there it is a lift of $S_{j,sp}$, which is a
   real-analytic diffeomorphism.
1. Let $T=S_{j_1,g_1}\circ\dots\circ S_{j_r,g_r}$ be a composition of shears, for example of step shears, and let $\Lambda$ be the set of
   the $\omega\in\mathbb{R}^d$ such that $g_i(u+\pi(\omega))=g_i(u)$ for all $u$ and $i$. Then there are holomorphic maps
   $F_k,G_k\colon\mathbb{C}\times\mathbb{C}^d\to\mathbb{C}^d$, for $k\geq1$, with the following properties. For $s\in\mathbb{C}$ the maps
   $F_k(s,\cdot)$ and $G_k(s,\cdot)$ are inverse to each other, and they commute with the translations by the elements of $\Lambda$, in
   particular by those of $\mathbb{Z}^d$. We have $F_k(0,z)=z$. For $s\in\mathbb{R}$ the map $F_k(s,\cdot)$ is on $\mathbb{R}^d$ the lift of
   a real-analytic diffeomorphism $T_{k,s}$ that preserves $\lambda$ and commutes with $R_{\pi(\omega)}$ for $\omega\in\Lambda$. The maps
   $T_{k,1}$ converge to $T$ in the weak topology.
:::

:::{prf:proof}
(1) Since $g$ does not depend on the $j$-th coordinate, $g(S_{j,h}(u))=g(u)$, and hence
$S_{j,g}(S_{j,h}(u))=u+\pi(h(u)\varepsilon_j)+\pi(g(u)\varepsilon_j)$. This is the formula for the composition. The map $S_{j,g}$ is a Borel
map, and so is its inverse $S_{j,-g}$. To prove that it preserves $\lambda$, write $u=(s,v)$ with the $j$-th coordinate $s\in\mathbb{T}$ and
the other coordinates $v\in\mathbb{T}^{d-1}$, and let $h\colon\mathbb{T}^d\to[0,\infty]$ be a Borel function. The measure $\lambda$ is a
product measure ({prf:ref}`prop-properties-of-the-torus`(3)). By Tonelli's theorem ({prf:ref}`thm-tonelli`) and the invariance of the Haar
measure of $\mathbb{T}$,

$$
\int h\circ S_{j,g}\,d\lambda=\int\int h(s+(g(v)+\mathbb{Z}),v)\,ds\,dv=\int\int h(s,v)\,ds\,dv=\int h\,d\lambda ,
$$

where $g(v)$ is the value of $g$ at all points $(s,v)$. If $g(u+w)=g(u)$ for all $u$, then
$S_{j,g}(u+w)=u+w+\pi(g(u)\varepsilon_j)=S_{j,g}(u)+w$.

(2) By {prf:ref}`prop-properties-of-the-torus`(2) we have
$\|S_{j,g_k}(u)-S_{j,g}(u)\|=\|\pi((g_k(u)-g(u))\varepsilon_j)\|\leq|g_k(u)-g(u)|$. So the maps satisfy the condition (a) of
{prf:ref}`lem-convergence-in-measure-of-maps-of-the-torus`(1), and item (3) of that lemma gives the claim.

(3) The function $(s,z)\mapsto P(z+s\varepsilon_j)-P(z)$ is holomorphic on $\mathbb{C}\times\mathbb{C}^d$ and vanishes at the real points.
So it is $0$ by {prf:ref}`lem-holomorphic-functions-vanishing-at-real-points`(1), that is, $P$ does not depend on $z_j$. Hence
$P(\Sigma_{s'}(z))=P(z)$ and $\Sigma_s(\Sigma_{s'}(z))=z+s'P(z)\varepsilon_j+sP(z)\varepsilon_j=\Sigma_{s+s'}(z)$. In the same way, if $p$
is invariant under the translation by $\pi(\omega)$, then $P(z+\omega)=P(z)$ for all $z\in\mathbb{C}^d$, and so
$\Sigma_s(z+\omega)=\Sigma_s(z)+\omega$. This holds for all $\omega\in\mathbb{Z}^d$. For real $s$ and $x$ the number $P(x)=p(\pi(x))$ is
real, and $\pi(\Sigma_s(x))=\pi(x)+\pi(sp(\pi(x))\varepsilon_j)=S_{j,sp}(\pi(x))$. So $\Sigma_s$ is a real-analytic lift of $S_{j,sp}$
({prf:ref}`prop-holomorphic-extensions-of-real-analytic-functions`(1)), and $\Sigma_{-s}$ is one of the inverse.

(4) By {prf:ref}`lem-approximation-by-trigonometric-polynomials` there are trigonometric polynomials $p_{i,k}$ with real values such that
$p_{i,k}\to g_i$ in measure as $k\to\infty$, and $p_{i,k}$ is invariant under all translations under which $g_i$ is invariant. In particular
$p_{i,k}$ does not depend on the $j_i$-th coordinate, and it is invariant under the translations by $\pi(\omega)$ with $\omega\in\Lambda$.
Let $\Sigma^{i,k}_s$ be the maps of (3) for $p_{i,k}$ and the direction $j_i$, and let

$$
F_k(s,\cdot)=\Sigma^{1,k}_s\circ\dots\circ\Sigma^{r,k}_s,\qquad G_k(s,\cdot)=\Sigma^{r,k}_{-s}\circ\dots\circ\Sigma^{1,k}_{-s} .
$$

By (3) and (1) these maps have all the stated properties except the last one, with $T_{k,s}=S_{j_1,sp_{1,k}}\circ\dots\circ
S_{j_r,sp_{r,k}}$. By (2) and {prf:ref}`lem-convergence-in-measure-of-maps-of-the-torus`(2) and (3) the maps $T_{k,1}$ converge to $T$ in
the weak topology.
:::

By {prf:ref}`lem-convergence-in-measure-of-maps-of-the-torus` the convergence in (4) means that for every $\varepsilon>0$ the distance of
$T_{k,1}(u)$ and $T(u)$ is less than $\varepsilon$ for all $u$ outside a set whose measure converges to $0$. If $T$ is not continuous, then
the convergence is not uniform, because the maps $T_{k,1}$ are continuous.

:::{prf:definition} Entire family of lifts
:label: def-entire-family-of-lifts

Let $l\geq0$ and $d\geq1$ be integers, and let $A$ be an integer matrix with $d$ rows and columns that is invertible over $\mathbb{Z}$. An
*entire family of lifts* with $l$ parameters and the matrix $A$ is a pair $(F,G)$ of holomorphic maps
$\mathbb{C}^l\times\mathbb{C}^d\to\mathbb{C}^d$ such that

- (a) $F(t,G(t,z))=z=G(t,F(t,z))$ for all $t\in\mathbb{C}^l$ and $z\in\mathbb{C}^d$;
- (b) $F(t,z+m)=F(t,z)+Am$ for all $t\in\mathbb{C}^l$, $z\in\mathbb{C}^d$, and $m\in\mathbb{Z}^d$;
- (c) $F(t,x)$ and $G(t,x)$ belong to $\mathbb{R}^d$ for all $t\in\mathbb{R}^l$ and $x\in\mathbb{R}^d$.

For $t\in\mathbb{R}^l$ let $f_t\colon\mathbb{T}^d\to\mathbb{T}^d$ be the map with the lift $F(t,\cdot)$, so that $f_t(\pi(x))=\pi(F(t,x))$.
The family *preserves $\lambda$* if $f_t$ preserves $\lambda$ for every $t\in\mathbb{R}^l$.
:::

From (a) and (b) we obtain $F(t,G(t,z)+A^{-1}m)=z+m$, and hence

$$
G(t,z+m)=G(t,z)+A^{-1}m\qquad(t\in\mathbb{C}^l,\ z\in\mathbb{C}^d,\ m\in\mathbb{Z}^d).
$$ (eq-period-of-the-inverse)

So $(G,F)$ is an entire family of lifts with the matrix $A^{-1}$. For $t\in\mathbb{R}^l$ the maps $F(t,\cdot)$ and $G(t,\cdot)$ restrict to
real-analytic bijections of $\mathbb{R}^d$ that are inverse to each other. So $f_t$ is a real-analytic diffeomorphism, and $G(t,\cdot)$ is a
lift of $f_t^{-1}$. The pairs $(F_k,G_k)$ in {prf:ref}`prop-approximation-of-step-shears`(4) are entire families of lifts with one parameter
and the matrix $1$, and they preserve $\lambda$.

:::{prf:proposition} Limits of entire lifts
:label: prop-limits-of-entire-lifts

Let $(F_n,G_n)$, for $n\geq1$, be entire families of lifts with $l$ parameters and the same matrix $A$. For $R>0$ let

$$
K_R=\{(t,z)\in\mathbb{C}^l\times\mathbb{C}^d:|t|\leq R,\ |\operatorname{Im}z_j|\leq R\text{ and }0\leq\operatorname{Re}z_j\leq1\text{ for all }j\} ,
$$

and suppose that

$$
\sum_{n\geq1}\ \sup_{K_R}\bigl(|F_{n+1}-F_n|+|G_{n+1}-G_n|\bigr)<\infty\qquad\text{for every }R>0 .
$$

This holds in particular if the sum with $K_n$ in place of $K_R$ is finite.

1. The maps $F_n$ and $G_n$ converge to maps $F$ and $G$, uniformly on $\widehat K_R=\{(t,z):|t|\leq R,\ z\in\overline S_R\}$ for every
   $R>0$. The pair $(F,G)$ is an entire family of lifts with the matrix $A$.
1. For every $\alpha\in\mathbb{N}^{l+d}$ and every $R>0$ the maps $\partial^\alpha(F_n-F)$ and $\partial^\alpha(G_n-G)$ converge to $0$
   uniformly on $\widehat K_R$. In particular the lifts $F_n(t,\cdot)$ and their inverses converge on $\mathbb{R}^d$ with all derivatives in
   $t$ and $x$, uniformly for $t$ in bounded subsets of $\mathbb{R}^l$.
1. If all the families $(F_n,G_n)$ preserve $\lambda$, then so does $(F,G)$.
:::

:::{prf:proof}
Since $K_R\subseteq K_n$ for $n\geq R$, the sum over the $K_n$ dominates all but finitely many terms of the sum for $K_R$, and every term is
finite because $K_R$ is compact.

(1) By (b) and {eq}`eq-period-of-the-inverse` the differences $F_{n+1}-F_n$ and $G_{n+1}-G_n$ are $\mathbb{Z}^d$-periodic in $z$, because
the matrix is the same for all $n$. So their suprema over $K_R$ and over $\widehat K_R$ are equal. Hence the sequences converge uniformly on
$\widehat K_R$ for every $R$. Every compact subset of $\mathbb{C}^l\times\mathbb{C}^d$ is contained in some $\widehat K_R$, so $F$ and $G$
are holomorphic ({prf:ref}`thm-limits-holomorphic-several-variables`). The properties (b) and (c) pass to the limit, because $\mathbb{R}^d$
is closed in $\mathbb{C}^d$. For (a), let $t\in\mathbb{C}^l$ and $z\in\mathbb{C}^d$. The points $G_n(t,z)$ converge to $G(t,z)$, and so they
stay in a compact set, on which the maps $F_n(t,\cdot)$ converge uniformly to the continuous map $F(t,\cdot)$. So $z=F_n(t,G_n(t,z))$
converges to $F(t,G(t,z))$. The other equation follows in the same way.

(2) By (1) the number $\eta_n=\sup_{\widehat K_{R+1}}|F_n-F|$ converges to $0$. If $(t,z)\in\widehat K_R$, then $P((t,z),1)\subseteq\widehat
K_{R+1}$. So $|\partial^\alpha(F_n-F)(t,z)|\leq\alpha!\,\eta_n$ by Cauchy's inequality ({prf:ref}`thm-cauchy-inequalities-polydisc`(3)). The
proof for $G_n$ is the same.

(3) Let $t\in\mathbb{R}^l$. The derivatives of the maps $F_n(t,\cdot)$ and $F(t,\cdot)$ at the points of $\mathbb{R}^d$ are invertible,
because these maps have differentiable inverses. By {prf:ref}`lem-densities-under-diffeomorphisms-of-tori`(2) we have $|\det D_xF_n(t,x)|=1$
for all $x\in\mathbb{R}^d$. By (2) the derivatives converge, so $|\det D_xF(t,x)|=1$ for all $x\in\mathbb{R}^d$, and the lemma shows that
$f_t$ preserves $\lambda$.
:::

:::{prf:corollary} Small modifications of entire families of lifts
:label: cor-small-modifications-of-entire-lifts

Let $(F,G)$ be an entire family of lifts with $l$ parameters and the matrix $A$, and let $(E,\widetilde E)$ be an entire family of lifts
with $l$ parameters, the matrix $1$, and $E(0,z)=z$ for all $z\in\mathbb{C}^d$. For $\delta\in\mathbb{R}$ let

$$
F^\delta(t,z)=F(t,E(\delta t,z)),\qquad G^\delta(t,z)=\widetilde E(\delta t,G(t,z)) .
$$

Then $(F^\delta,G^\delta)$ is an entire family of lifts with the matrix $A$, and it preserves $\lambda$ if $(F,G)$ and $(E,\widetilde E)$
do. For every compact set $K\subseteq\mathbb{C}^l\times\mathbb{C}^d$

$$
\sup_{(t,z)\in K}\bigl(|F^\delta(t,z)-F(t,z)|+|G^\delta(t,z)-G(t,z)|\bigr)\to0\qquad\text{as }\delta\to0 .
$$
:::

:::{prf:proof}
The maps are holomorphic. We have

$$
\begin{aligned}
F^\delta(t,G^\delta(t,z))&=F(t,E(\delta t,\widetilde E(\delta t,G(t,z))))=F(t,G(t,z))=z,\\
G^\delta(t,F^\delta(t,z))&=\widetilde E(\delta t,G(t,F(t,E(\delta t,z))))=\widetilde E(\delta t,E(\delta t,z))=z .
\end{aligned}
$$

This is (a) of {prf:ref}`def-entire-family-of-lifts`. For $m\in\mathbb{Z}^d$ we have $F(t,E(\delta t,z+m))=F(t,E(\delta
t,z)+m)=F^\delta(t,z)+Am$, which is (b), and (c) holds because $\delta t$ is real for real $t$. For $t\in\mathbb{R}^l$ the map of
$\mathbb{T}^d$ with the lift $F^\delta(t,\cdot)$ is the composition of those with the lifts $E(\delta t,\cdot)$ and $F(t,\cdot)$. So it
preserves $\lambda$ if these do.

The map $(\delta,t,z)\mapsto(F^\delta(t,z),G^\delta(t,z))$ is continuous on $\mathbb{R}\times\mathbb{C}^l\times\mathbb{C}^d$, and so it is
uniformly continuous on $[-1,1]\times K$ ({prf:ref}`thm-heine-cantor`). For $\delta=0$ it is $(F,G)$, since $E(0,z)=z$ and hence $\widetilde
E(0,z)=z$. This gives the last claim.
:::

So one obtains sequences as in {prf:ref}`prop-limits-of-entire-lifts` as follows. Let $(F_1,G_1)$ be an entire family of lifts, and for
$n\geq1$ let $(E_n,\widetilde E_n)$ be one as in the corollary, with the same number of parameters. One chooses successively numbers
$\delta_n\neq0$, so small that $(F_{n+1},G_{n+1})=(F_n^{\delta_n},G_n^{\delta_n})$, formed with $(E_n,\widetilde E_n)$, satisfies
$|F_{n+1}-F_n|+|G_{n+1}-G_n|\leq2^{-n}$ on $K_n$. The numbers $\delta_n$ can be subject to further conditions, provided that these admit
arbitrarily small numbers, and the family $(E_n,\widetilde E_n)$ can depend on the choices that precede $\delta_n$.

:::{prf:example} Infinite sums of shears
:label: ex-limits-of-entire-lifts

Let $d=2$, $l=0$, and $p_n(x)=\sum_{k=1}^ne^{-k^2}\cos2\pi kx$, and let $F_n(z)=(z_1,z_2+p_n(z_1))$ and $G_n(z)=(z_1,z_2-p_n(z_1))$. For
$|\operatorname{Im}z_1|\leq R$ we have $|\cos2\pi kz_1|\leq e^{2\pi kR}$. So the hypothesis of {prf:ref}`prop-limits-of-entire-lifts` holds,
because $\sum_ke^{-k^2+2\pi kR}<\infty$ for every $R$. The limit is the shear by the function $\sum_{k\geq1}e^{-k^2}\cos2\pi kx$, which is
not a trigonometric polynomial, and its lift is entire. If $e^{-k^2}$ is replaced by $e^{-k}$, then the maps $F_n$ still converge uniformly
on $\overline S_\sigma$ for $\sigma<1/2\pi$, and the limit is the lift of a real-analytic diffeomorphism. But this lift has no holomorphic
extension to $S_\rho$ for $\rho>1/2\pi$. For the difference of such an extension and the identity would be $\mathbb{Z}^2$-periodic, and
hence bounded on $S_\sigma$ for $1/2\pi<\sigma<\rho$. Then {prf:ref}`thm-fourier-coefficients-of-real-analytic-functions`(1) would give a
constant $M$ with $\frac12e^{-k}\leq Me^{-2\pi\sigma k}$ for all $k\geq1$, which is false.
:::

(sec-triangular-map-of-a-density)=
## The triangular map of a density

Let $\rho$ be a positive continuous function on $\mathbb{T}^d$ with $\int\rho\,d\lambda=1$. There are many homeomorphisms that take the
measure $\rho\lambda$ to $\lambda$. One of them is given by a formula with integrals. Its $j$-th coordinate is the distribution function of
the $j$-th coordinate of a random point with the density $\rho$, under the condition that the first $j-1$ coordinates are given. It is known
as the *Knothe–Rosenblatt rearrangement*. Since the formula contains only integrals and quotients, it depends on parameters as regularly as
the density.

:::{prf:theorem} Triangular map of a density
:label: thm-triangular-map-of-a-density

Let $W\subseteq\mathbb{R}^l$ be open, where $l\geq0$, and let $\rho\colon W\times\mathbb{T}^d\to(0,\infty)$ be a real-analytic function with
$\int_{\mathbb{T}^d}\rho(t,u)\,d\lambda(u)=1$ for all $t\in W$. We write $\rho(t,x)$ for $\rho(t,\pi(x))$ if $x\in\mathbb{R}^d$. For $0\leq
j\leq d$ let

$$
\rho_j(t,x_1,\dots,x_j)=\int_0^1\!\cdots\!\int_0^1\rho(t,x_1,\dots,x_d)\,dx_{j+1}\cdots dx_d ,
$$

so that $\rho_d=\rho$ and $\rho_0=1$, and let $\Theta=(\Theta_1,\dots,\Theta_d)\colon W\times\mathbb{R}^d\to\mathbb{R}^d$ be the map with

$$
\Theta_j(t,x)=\frac1{\rho_{j-1}(t,x_1,\dots,x_{j-1})}\int_0^{x_j}\rho_j(t,x_1,\dots,x_{j-1},s)\,ds\qquad(1\leq j\leq d).
$$

1. For $t\in W$ the map $\Theta(t,\cdot)$ is bijective, and $\Theta(t,x+m)=\Theta(t,x)+m$ for $m\in\mathbb{Z}^d$. So it is the lift of a
   bijection $\theta_t\colon\mathbb{T}^d\to\mathbb{T}^d$.
1. The maps $(t,x)\mapsto\Theta(t,x)$ and $(t,y)\mapsto\Theta(t,\cdot)^{-1}(y)$ are real-analytic on $W\times\mathbb{R}^d$. In particular
   every $\theta_t$ is a real-analytic diffeomorphism.
1. The matrix of $D_x\Theta(t,x)$ is lower triangular with the positive diagonal entries $\rho_j/\rho_{j-1}$, and $\det
   D_x\Theta(t,x)=\rho(t,x)$.
1. The map $\theta_t$ takes the measure $\rho(t,\cdot)\lambda$ to $\lambda$.
1. If $\rho(t,\cdot)=1$, then $\theta_t=\mathrm{id}$, and $\Theta(t,\cdot)=\mathrm{id}$. If $\rho(t,\cdot)=\rho(t',\cdot)$, then
   $\Theta(t,\cdot)=\Theta(t',\cdot)$.

All this remains true if “real-analytic” is replaced by “of class $C^\infty$” in the hypothesis and in (2).
:::

:::{prf:proof}
We have $\rho_0=1$ by {prf:ref}`prop-properties-of-the-torus`(3), and by Fubini's theorem ({prf:ref}`thm-fubini`)

$$
\rho_{j-1}(t,x_1,\dots,x_{j-1})=\int_0^1\rho_j(t,x_1,\dots,x_{j-1},s)\,ds\qquad(1\leq j\leq d).
$$ (eq-successive-marginals)

The functions $\rho_j$ are positive, and they have the period $1$ in each of the variables $x_1,\dots,x_j$. By {eq}`eq-successive-marginals`
and {prf:ref}`prop-rules-for-real-analytic-functions`(4), used for $j=d,d-1,\dots,1$, they are real-analytic on $W\times\mathbb{R}^j$. So
$\Theta$ is real-analytic by items (1) and (4) of that proposition.

We first show that $\Theta(t,\cdot)$ is bijective and commutes with the translations by the elements of $\mathbb{Z}^d$. The component
$\Theta_j$ depends only on $t$ and $x_1,\dots,x_j$, and it has the period $1$ in $x_1,\dots,x_{j-1}$. By {eq}`eq-successive-marginals` and
the periodicity of $\rho_j$ in the last variable, the integral of $\rho_j(t,x_1,\dots,x_{j-1},s)$ over $s$ from $0$ to $x_j+1$ exceeds the
integral from $0$ to $x_j$ by $\rho_{j-1}(t,x_1,\dots,x_{j-1})$. So $\Theta_j(t,x+\varepsilon_j)=\Theta_j(t,x)+1$. This proves
$\Theta(t,x+m)=\Theta(t,x)+m$ for $m=\varepsilon_1,\dots,\varepsilon_d$, and then for all $m\in\mathbb{Z}^d$. For fixed $t$ and
$x_1,\dots,x_{j-1}$ the function $x_j\mapsto\Theta_j(t,x)$ is continuous and strictly increasing, and it takes every real value, because it
grows by $1$ if $x_j$ grows by $1$. So for given $y\in\mathbb{R}^d$ the equations $\Theta_j(t,x)=y_j$ determine successively $x_1$, $x_2$,
and so on up to $x_d$. Hence $\Theta(t,\cdot)$ is bijective.

(3) Since $\Theta_j$ does not depend on $x_{j+1},\dots,x_d$, the matrix is lower triangular. By
{prf:ref}`thm-first-fundamental-theorem-of-calculus` its diagonal entries are

$$
\frac{\partial\Theta_j}{\partial x_j}(t,x)=\frac{\rho_j(t,x_1,\dots,x_j)}{\rho_{j-1}(t,x_1,\dots,x_{j-1})}>0\qquad(1\leq j\leq d),
$$

and their product is $\rho_d(t,x)/\rho_0=\rho(t,x)$.

(1) and (2) The map $\widehat\Theta(t,x)=(t,\Theta(t,x))$ of $W\times\mathbb{R}^d$ to itself is real-analytic, and it is bijective because
every $\Theta(t,\cdot)$ is. Its derivative has the determinant $\det D_x\Theta(t,x)=\rho(t,x)>0$ by (3). By
{prf:ref}`thm-real-analytic-inverse-function`(1) its inverse $(t,y)\mapsto(t,\Theta(t,\cdot)^{-1}(y))$ is real-analytic. In particular
$\Theta(t,\cdot)^{-1}$ is continuous. It commutes with the translations by the elements of $\mathbb{Z}^d$, because $\Theta(t,\cdot)$ does.
So by {prf:ref}`prop-lifts-of-maps-of-tori`(1) the maps $\Theta(t,\cdot)$ and $\Theta(t,\cdot)^{-1}$ are lifts of continuous maps of
$\mathbb{T}^d$, and these are inverse to each other. Hence $\theta_t$ is bijective, and it is a real-analytic diffeomorphism.

(4) By (1) and (2) the map $\theta_t$ is a homeomorphism with the lift $\Theta(t,\cdot)$. So the claim follows from (3) and
{prf:ref}`lem-densities-under-diffeomorphisms-of-tori`(2).

(5) The function $\Theta(t,\cdot)$ is determined by $\rho(t,\cdot)$. If $\rho(t,\cdot)=1$, then all $\rho_j(t,\cdot)$ are $1$, and
$\Theta_j(t,x)=x_j$.

If $\rho$ is of class $C^\infty$, the proof is the same with two changes. First, if $h(y,s)$ is of class $C^\infty$ on $V\times\mathbb{R}$
for an open set $V$, then $\int_0^sh(y,\sigma)\,d\sigma=s\int_0^1h(y,\tau s)\,d\tau$ is of class $C^\infty$ in $(y,s)$, because one can
differentiate under the integral sign ({prf:ref}`thm-integrals-with-parameter`) and the resulting partial derivatives are continuous
({prf:ref}`thm-partial-derivatives`(3)). Secondly, the inverse of $\widehat\Theta$ is of class $C^\infty$ by
{prf:ref}`cor-diffeomorphisms`(2).
:::

If $\rho$ is defined on $\mathbb{T}^l\times\mathbb{T}^d$, one applies the theorem to $W=\mathbb{R}^l$ and the function
$(t,u)\mapsto\rho(\pi(t),u)$. By (5) the map $\Theta(t,\cdot)$ is then $\mathbb{Z}^l$-periodic in $t$. So
$(\pi(t),u)\mapsto(\pi(t),\theta_t(u))$ is a real-analytic diffeomorphism of $\mathbb{T}^{l+d}$. For example, for $l=1$ and $d=2$ the map of
the two coordinates $x,y$ over the point $r$ is

$$
(x,y)\mapsto\Bigl(\int_0^xm(r,s)\,ds,\ \frac1{m(r,x)}\int_0^y\rho(r,x,v)\,dv\Bigr),\qquad m(r,x)=\int_0^1\rho(r,x,v)\,dv ,
$$

if $\int_0^1\int_0^1\rho(r,x,y)\,dx\,dy=1$ for every $r$.

:::{prf:example} Dependence on the order of the coordinates
:label: ex-triangular-map

Let $d=2$ and $-1<a<1$, and let $\rho(\pi(x))=1+a\cos(2\pi x_1)\cos(2\pi x_2)$, without parameters. Then $\rho_1=1$, and

$$
\Theta(x)=\Bigl(x_1,\ x_2+\frac a{2\pi}\cos(2\pi x_1)\sin(2\pi x_2)\Bigr).
$$

If the two coordinates are exchanged, the construction gives the map $x\mapsto(x_1+\frac a{2\pi}\cos(2\pi x_2)\sin(2\pi x_1),\ x_2)$. For
$a\neq0$ the two maps are different, but both take $\rho\lambda$ to $\lambda$ by {prf:ref}`thm-triangular-map-of-a-density`(4).
:::

:::{prf:corollary} Correction of a family of diffeomorphisms
:label: cor-correction-of-a-family-of-diffeomorphisms

Let $W\subseteq\mathbb{R}^l$ be open, and let $F\colon W\times\mathbb{R}^d\to\mathbb{R}^d$ be a real-analytic map such that for every $t\in
W$ the map $F(t,\cdot)$ is a lift of a homeomorphism $f_t$ of $\mathbb{T}^d$ and $\det D_xF(t,x)\neq0$ for all $x\in\mathbb{R}^d$.

1. There is a real-analytic function $\rho\colon W\times\mathbb{T}^d\to(0,\infty)$ with $(f_t)_*\lambda=\rho(t,\cdot)\lambda$ for all $t\in
   W$. It is given by $\rho(t,f_t(\pi(x)))=1/|\det D_xF(t,x)|$.
1. Let $\Theta$ and $\theta_t$ be the maps of {prf:ref}`thm-triangular-map-of-a-density` for $\rho$, and let $h_t=\theta_t\circ f_t$. The
   map $H(t,x)=\Theta(t,F(t,x))$ is real-analytic on $W\times\mathbb{R}^d$, and so is $(t,y)\mapsto H(t,\cdot)^{-1}(y)$. The map
   $H(t,\cdot)$ is a lift of $h_t$, and $h_t$ is a real-analytic diffeomorphism that preserves $\lambda$.
1. If $f_t$ preserves $\lambda$, then $h_t=f_t$ and $H(t,\cdot)=F(t,\cdot)$.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-densities-under-diffeomorphisms-of-tori`(1) for the constant function $1$ we have $(f_t)_*\lambda=\rho(t,\cdot)\lambda$
with the given function $\rho$. By {prf:ref}`prop-lifts-of-maps-of-tori`(2) the map $F(t,\cdot)$ is a bijection of $\mathbb{R}^d$. So
$\widehat F(t,x)=(t,F(t,x))$ is a real-analytic bijection of $W\times\mathbb{R}^d$ onto itself, and $\det D\widehat F(t,x)=\det
D_xF(t,x)\neq0$. By {prf:ref}`thm-real-analytic-inverse-function`(1) its inverse is real-analytic. The function $|\det D_xF|$ is
real-analytic, because the sign of $\det D_xF$ is locally constant. The function $(t,y)\mapsto\rho(t,\pi(y))$ is the composition of the
inverse of $\widehat F$ and $1/|\det D_xF|$. So it is real-analytic ({prf:ref}`prop-rules-for-real-analytic-functions`).

(2) The function $\rho(t,\cdot)$ has the integral $1$, so the theorem applies. The map $H$ is real-analytic as a composition, and the
inverse of $H(t,\cdot)$ is the composition of the inverses of $\Theta(t,\cdot)$ and $F(t,\cdot)$, which are jointly real-analytic by the
theorem and by the proof of (1). The map $\theta_t$ takes $(f_t)_*\lambda=\rho(t,\cdot)\lambda$ to $\lambda$, that is, $h_t$ preserves
$\lambda$.

(3) In this case $\rho(t,\cdot)=1$ by {prf:ref}`lem-densities-under-diffeomorphisms-of-tori`(2), so $\Theta(t,\cdot)=\mathrm{id}$ by
{prf:ref}`thm-triangular-map-of-a-density`(5).
:::

For example, let $l=1$, let $W$ be an open interval that contains $[0,1]$, and suppose that $f_0$ and $f_1$ preserve $\lambda$. Then $(h_t)$
is a path with the same end points as $(f_t)$, its lifts depend analytically on $t$, and every $h_t$ preserves $\lambda$.

:::{prf:corollary} A density that is a sum
:label: cor-density-that-is-a-sum

Let $l\geq0$, and let $u,v\colon\mathbb{T}\times\mathbb{T}^l\to\mathbb{R}$ be real-analytic functions with
$\int_{\mathbb{T}}u(s,r)\,d\lambda(s)=0=\int_{\mathbb{T}}v(s,r)\,d\lambda(s)$ for every $r\in\mathbb{T}^l$. We regard them as periodic
functions on $\mathbb{R}\times\mathbb{R}^l$. Suppose that

$$
p(x_1,x_2,r)=1+u(x_1,r)+v(x_2,r)>0\qquad\text{for all }x_1,x_2\in\mathbb{R}\text{ and }r\in\mathbb{R}^l .
$$

Let $\widehat u$ and $\widehat v$ be the primitives of $u$ and $v$ in the first variable whose integrals over $[0,1]$ in this variable are
$0$. Then $1+v>0$, the functions $\widehat u$ and $\widehat v$ are real-analytic and periodic, and

$$
C(x_1,x_2,r)=\Bigl(x_1+\frac{\widehat u(x_1,r)}{1+v(x_2,r)},\ x_2+\widehat v(x_2,r),\ r\Bigr)
$$

is the lift of a real-analytic diffeomorphism of $\mathbb{T}^{2+l}$ that takes the measure $p\lambda$ to $\lambda$. Moreover $\det DC=p$.
:::

:::{prf:proof}
We have $1+v(x_2,r)=\int_0^1p(x_1,x_2,r)\,dx_1>0$. The primitive is

$$
\widehat u(x,r)=\int_0^xu(s,r)\,ds-\int_0^1\int_0^yu(s,r)\,ds\,dy .
$$

It is real-analytic by {prf:ref}`prop-rules-for-real-analytic-functions`(4), and it has the period $1$ in the coordinates of $r$. It has the
period $1$ in $x$ because the integral of $u(\cdot,r)$ over a period is $0$. The same holds for $\widehat v$. So $C$ is real-analytic and
commutes with the translations by the elements of $\mathbb{Z}^{2+l}$, and by {prf:ref}`prop-lifts-of-maps-of-tori`(1) it is the lift of a
map $c$ of $\mathbb{T}^{2+l}$. With respect to the coordinates in the order $x_1,x_2,r$ the matrix of $DC$ is upper block triangular with
the diagonal entries

$$
1+\frac{u(x_1,r)}{1+v(x_2,r)}=\frac{p(x_1,x_2,r)}{1+v(x_2,r)},\qquad1+v(x_2,r),
$$

and the identity matrix with $l$ rows. So $\det DC=p>0$. For fixed $r$ the second component of $C$ is a strictly increasing function of
$x_2$ that grows by $1$ if $x_2$ grows by $1$, and for fixed $x_2$ and $r$ the first component is such a function of $x_1$. So for given
$(y_1,y_2,r)$ there are exactly one $x_2$ and then exactly one $x_1$ with $C(x_1,x_2,r)=(y_1,y_2,r)$. Hence $C$ is bijective. Its inverse
commutes with the translations by the elements of $\mathbb{Z}^{2+l}$, too, and so $c$ is bijective. By
{prf:ref}`prop-lifts-of-maps-of-tori`(4) it is a real-analytic diffeomorphism, and by
{prf:ref}`lem-densities-under-diffeomorphisms-of-tori`(2) it takes $p\lambda$ to $\lambda$.
:::

Up to the constants of integration, $C$ is the triangular map of {prf:ref}`thm-triangular-map-of-a-density` for the parameter $r$ and the
coordinates in the order $x_2,x_1$: there $\rho_1=1+v$, and the integral of $p$ from $0$ to $x_1$ is
$x_1(1+v(x_2,r))+\int_0^{x_1}u(s,r)\,ds$.

% history

The map that is given by the successive conditional distribution functions was introduced by Rosenblatt {cite:p}`Rosenblatt1952` for
purposes of statistics and, independently, by Knothe {cite:p}`Knothe1957` for an extension of the Brunn–Minkowski inequality, as Carlier,
Galichon, and Santambrogio report (pp. 1–2 of the arXiv version of {cite}`CarlierGalichonSantambrogio2010`). Knothe maps a convex body to
another one, where both carry weights with the same total mass: planes perpendicular to the last coordinate axis that cut off the same mass
correspond to each other, and the same is then done in the sections, for one coordinate after the other. So the matrix of the derivative is
triangular (Section 1, pp. 40–41 of {cite}`Knothe1957`). Carlier, Galichon, and Santambrogio describe the map between two probability
measures on $\mathbb{R}^d$, name it after both authors, and show that it is a limit of optimal transport maps for degenerating quadratic
costs. The question whether every positive density with the right total mass is the Jacobian determinant of a diffeomorphism was answered by
Moser {cite:p}`Moser1965` for smooth densities on compact manifolds without boundary, as Dacorogna and Moser (p. 2 of
{cite}`DacorognaMoser1990`) report. They treated domains with a boundary, with an improved regularity of the solution. They also gave an
elementary construction, which solves an ordinary differential equation in one coordinate after the other (Section IV of
{cite}`DacorognaMoser1990`), and they compare it with the separation of variables.

The theory of real-analytic functions of several variables is the subject of the monograph of Krantz and Parks {cite:p}`KrantzParks2002`.
Kriegl and Michor (Theorem 10.1 of {cite}`KrieglMichor1997`) proved, for functions on open subsets of Fréchet spaces, that the existence of
a holomorphic extension is equivalent to the local representation by convergent power series, and also to smoothness together with
analyticity along all affine lines. For functions of one variable they gave the characterisation by bounds for the derivatives (Theorem 9.3
of {cite}`KrieglMichor1997`). The exponential decay of the Fourier coefficients is a basic tool in the perturbation theory of quasi-periodic
motions, where it balances small divisors. Pöschel (Appendix A, Lemma A.1 of the arXiv version of {cite}`Poschel2001`) proves it, in his
lecture on the theorem of Kolmogorov, Arnold, and Moser, by the shift of the path of integration that is also used here.

Banerjee (Section 4 of the arXiv version of {cite}`Banerjee2017`) replaced the step functions in a composition of step shears of the
two-dimensional torus by entire periodic functions that are close to them outside small sets, and so obtained real-analytic diffeomorphisms
that preserve the area and whose lifts extend to the complex space. The aim was a real-analytic version of a construction of smooth dynamics
by successive conjugations. Banerjee and Kunde (Section 2.3 and Proposition 2.20 of the arXiv version of {cite}`BanerjeeKunde2019`) called
the compositions of step shears block-slide type maps, and proved for tori of every dimension from two on that these maps have such
approximations, uniform outside a set of small measure. If the map commutes with the translation of the first coordinate by $1/q$, then so
does the approximation. They used the method for a real-analytic realisation of symbolic systems on the two-dimensional torus (Proposition
4.14 and Theorem 4.16 of {cite}`BanerjeeKunde2022`).

Lupini {cite:p}`LupiniFiveTorus2026` used several statements of this page in the study of the isomorphism problem for real-analytic
diffeomorphisms of tori: the approximation of step shears in measure (Section 5.2), the successive choice of small modifications of entire
paths (Section 5.3), the compact sets of analytic vector fields and the triangular map with a parameter (Section 5.5), the coordinates for a
density that is a sum (Section 7.3), and the correction of a path of diffeomorphisms (Section 8). That work is a preprint and has not been
refereed.

% formalisation-note

The formalisation links on this page point to Mathlib (by the Mathlib community) and to Tau Ceti (by the Tau Ceti contributors). In Mathlib,
analytic maps between normed spaces are defined in `Mathlib/Analysis/Analytic/Basic.lean`. The rules for sums, products, quotients,
compositions, and derivatives are in `Constructions.lean` and `Composition.lean` in the same directory and in
`Mathlib/Analysis/Calculus/FDeriv/Analytic.lean`, and Fourier series on tori are in `Mathlib/Analysis/Fourier/AddCircleMulti.lean`. Tau Ceti
contains the holomorphic extension of a real-analytic map on an open set (`TauCeti/Analysis/Analytic/Complexification/Neighborhood.lean`),
the local forms of the analytic inverse and implicit function theorems (`TauCeti/Analysis/Analytic/Inverse.lean`), the smooth functions on a
torus (`TauCeti/Analysis/Fourier/Torus/Smooth.lean`), and the decay of the Fourier coefficients of a holomorphic function on a strip in one
variable (`TauCeti/Analysis/Fourier/Decay.lean`). The code does not cover the strips in several variables and the converse of the decay
theorem, the compact sets of real-analytic functions, the approximation of shears, the limits of entire lifts, or the triangular map of a
density.
