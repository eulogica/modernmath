(sec-coarea-formula)=
# The coarea formula

The coarea formula computes an integral over a subset of $\mathbb{R}^n$ by integrals over the level sets of a Lipschitz map to $\mathbb{R}^m$, with $m\leq n$.
It extends Fubini's theorem, which is the case of a coordinate projection, to curved level sets. Integration over spheres, over the level sets of a
function, and over the sets of points at a given distance from a closed set are special cases.

This page contains, as its main results, the coarea formula ({prf:ref}`thm-coarea-formula`) and the integration over level sets that follows from it
({prf:ref}`thm-integration-over-level-sets`).

It also contains the coarea factor ({prf:ref}`def-coarea-factor`) and its properties ({prf:ref}`prop-properties-of-coarea-factors`); the case
of linear maps ({prf:ref}`prop-coarea-formula-for-linear-maps`); Eilenberg's inequality
({prf:ref}`lem-eilenberg-inequality`); the measurability of the level sets and of their measures ({prf:ref}`lem-measurability-of-level-sets`); the points at which the derivative is surjective
({prf:ref}`lem-coarea-formula-at-regular-points`); properties of almost every level set ({prf:ref}`cor-almost-every-level-set`); distance functions and polar
coordinates ({prf:ref}`cor-coarea-formula-for-distance-functions`); the layers of a function ({prf:ref}`cor-layers-of-lipschitz-functions`); and
examples ({prf:ref}`ex-coarea-formula`).

**Conventions.** On this page $n\geq m\geq1$ are integers, and $\Omega\subseteq\mathbb{R}^n$ is a nonempty open set. The notation $\lambda_n$ and
$\sigma_s$ for Lebesgue measure and for normalised Hausdorff measures, and the meaning of *measurable* and *$\sigma_s$-measurable*, are those of
[](#sec-area-formula). In particular $\omega_n$ is the volume of the unit ball of $\mathbb{R}^n$, and $\sigma_n(A)=\lambda_n(A)$ for every measurable set $A\subseteq\mathbb{R}^n$. The measure
$\sigma_0$ is the counting measure, $\mathbb{R}^0$ is a point, and $\lambda_0$ is the counting measure on it. For a map
$f\colon A\to\mathbb{R}^m$ the set $f^{-1}(y)=\{x\in A:f(x)=y\}$ is the *level set* of $y$. We put $0\cdot\infty=0$.

(sec-coarea-factor)=
## The coarea factor

:::{prf:definition} Coarea factor
:label: def-coarea-factor

Let $E$ and $F$ be real inner product spaces with $\dim E=n$ and $\dim F=m$. The *coarea factor* of a linear map $L\colon E\to F$ is

$$
C(L)=\sqrt{\det(LL^*)} .
$$

Let $f=(f_1,\dots,f_m)\colon\Omega\to\mathbb{R}^m$ be differentiable at $x$. The *coarea factor* of $f$ at $x$ is

$$
Cf(x)=C(Df(x))=\sqrt{\det\big(\langle\nabla f_i(x),\nabla f_j(x)\rangle\big)_{1\leq i,j\leq m}} .
$$
:::

For $m=1$ we have $Cf(x)=|\nabla f(x)|$. If $f$ is locally Lipschitz, then $Cf(x)$ is defined for almost every $x\in\Omega$ by {prf:ref}`thm-rademacher`. The
number $\det(LL^*)$ is not negative, by the first equation in the next proposition.

:::{prf:proposition} Properties of the coarea factor
:label: prop-properties-of-coarea-factors

Let $L\colon E\to F$ be as in {prf:ref}`def-coarea-factor`.

1. We have $C(L)=J(L^*)$, where $J$ is the Jacobian. So $C(L)=0$ if and only if $L$ is not surjective. Moreover, $C(L)\leq\|L\|^m$, and $C(L)$ is a continuous function of $L$.
1. Let $T\colon F\to F$ be linear, and let $V\colon E'\to E$ be a linear isometry of another inner product space onto $E$. Then
   $C(T\circ L\circ V)=|\det T|\,C(L)$. If $n=m$, then $C(L)=J(L)$.
1. If $L$ is surjective and $P$ is the orthogonal complement of $\ker L$ in $E$, then $C(L)=J(L|_P)$.
1. Let $M$ be the matrix of $L$ for orthonormal bases. Then $C(L)^2$ is the sum of the squares of the determinants of the square matrices that consist of
   $m$ columns of $M$.
:::

:::{prf:proof}
(1) We have $J(L^*)^2=\det(L^{**}L^*)=\det(LL^*)$. So $C(L)=0$ if and only if $L^*$ is not injective, that is, if and only if $L$ is not surjective. The
other claims follow from {prf:ref}`prop-properties-of-jacobians`(2) and (4), because $\|L^*\|=\|L\|$.

(2) Since $VV^*$ is the identity map, $(TLV)(TLV)^*=T(LL^*)T^*$, and the determinant of this map is $\det(T)^2C(L)^2$, because $\det T^*=\det T$ by {prf:ref}`prop-determinant-transpose`. Let $n=m$, and let $U\colon F\to E$ be a linear isometry
onto $E$. Then $J(L)=|\det(UL)|$ by {prf:ref}`prop-properties-of-jacobians`(1). The determinant of $LL^*$ is that of $U(LL^*)U^*=(UL)(UL)^*$, which is $\det(UL)^2$.

(3) The image of $L^*$ is contained in $P$. So $LL^*=(L|_P)(L|_P)^*$, and $\dim P=m$. By (2) we get $C(L)=C(L|_P)=J(L|_P)$.

(4) This is {prf:ref}`prop-properties-of-jacobians`(3) for $L^*$, whose matrix is the transposed matrix of $M$.
:::

:::{prf:proposition} Level sets of linear maps
:label: prop-coarea-formula-for-linear-maps

Let $L\colon\mathbb{R}^n\to\mathbb{R}^m$ be linear, and let $A\subseteq\mathbb{R}^n$ be measurable. For almost every $y\in\mathbb{R}^m$ the set $A\cap L^{-1}(y)$ is
$\sigma_{n-m}$-measurable, the function $y\mapsto\sigma_{n-m}(A\cap L^{-1}(y))$ is measurable, and

$$
\int_{\mathbb{R}^m}\sigma_{n-m}(A\cap L^{-1}(y))\,d\lambda_m(y)=C(L)\,\lambda_n(A) .
$$
:::

:::{prf:proof}
If $L$ is not surjective, then $C(L)=0$, and $L^{-1}(y)$ is empty for all $y$ outside a proper subspace of $\mathbb{R}^m$, which is a null set. Now let $L$ be surjective. There is a linear isometry
$V$ of $\mathbb{R}^m\times\mathbb{R}^{n-m}$ onto $\mathbb{R}^n$ that maps $\{0\}\times\mathbb{R}^{n-m}$ onto $\ker L$. Then
$L(V(u,z))=T(u)$ with an invertible linear map $T\colon\mathbb{R}^m\to\mathbb{R}^m$, and {prf:ref}`prop-properties-of-coarea-factors`(2) and (3) give $C(L)=|\det T|$. For $u\in\mathbb{R}^m$ let
$A_u=\{z\in\mathbb{R}^{n-m}:V(u,z)\in A\}$. The map $z\mapsto V(T^{-1}(y),z)$ is an isometric map from $A_{T^{-1}(y)}$ onto $A\cap L^{-1}(y)$. So

$$
\sigma_{n-m}(A\cap L^{-1}(y))=\lambda_{n-m}(A_{T^{-1}(y)})
$$

for every $y$ for which the section is measurable. By Tonelli's theorem, and {prf:ref}`prop-null-sets-in-products` for the null sets, this is the case for almost every $y$, the function is measurable, and the integral of
$\lambda_{n-m}(A_u)$ over $u\in\mathbb{R}^m$ is $\lambda_n(V^{-1}(A))=\lambda_n(A)$. The substitution $u=T^{-1}(y)$ gives the factor $|\det T|$.
:::

(sec-eilenberg-inequality)=
## Eilenberg's inequality

:::{prf:lemma} Eilenberg's inequality
:label: lem-eilenberg-inequality

Let $A$ be a metric space, let $s\geq0$ and $K\geq0$ be real numbers, and let $f\colon A\to\mathbb{R}^m$ be $K$-Lipschitz.

1. There is a Borel function $g\colon\mathbb{R}^m\to[0,\infty]$ with $\sigma_s(f^{-1}(y))\leq g(y)$ for all $y\in\mathbb{R}^m$ and

   $$
   \int_{\mathbb{R}^m}g\,d\lambda_m\leq\frac{\omega_s\,\omega_m}{\omega_{s+m}}\,K^m\,\sigma_{s+m}(A) .
   $$

1. If $A$ is compact, then $y\mapsto\sigma_s(f^{-1}(y))$ is a Borel function.
:::

:::{prf:proof}
(1) If $K=0$, then $f$ has at most one value $y_0$, and we take $g=\infty\cdot1_{\{y_0\}}$, or $g=0$ if $A$ is empty. If $K>0$ and $\sigma_{s+m}(A)=\infty$, we take $g=\infty$. Now let $K>0$ and $\sigma_{s+m}(A)<\infty$. For every integer
$j\geq1$ there are countably many nonempty sets $S_{j,i}$ of diameter at most $1/j$ that cover $A$ and satisfy

$$
2^{-(s+m)}\omega_{s+m}\sum_i(\operatorname{diam}S_{j,i})^{s+m}\leq\sigma_{s+m}(A)+\frac1j .
$$

Let $F_{j,i}\subseteq\mathbb{R}^m$ be the closure of $f(S_{j,i})$. Then

$$
g_j=2^{-s}\omega_s\sum_i(\operatorname{diam}S_{j,i})^s\,1_{F_{j,i}}
$$

is a Borel function. The sets $S_{j,i}$ with $y\in F_{j,i}$ cover $f^{-1}(y)$, and
so $2^{-s}\omega_s\mathcal{H}^s_{1/j}(f^{-1}(y))\leq g_j(y)$. Hence $g=\liminf_jg_j$ satisfies $\sigma_s(f^{-1}(y))\leq g(y)$ for all $y$. By the isodiametric inequality

$$
\lambda_m(F_{j,i})\leq2^{-m}\omega_m\,(K\operatorname{diam}S_{j,i})^m .
$$

So the integral of $g_j$ is at most

$$
2^{-(s+m)}\omega_s\,\omega_m\,K^m\sum_i(\operatorname{diam}S_{j,i})^{s+m}\leq\frac{\omega_s\,\omega_m}{\omega_{s+m}}\,K^m\Big(\sigma_{s+m}(A)+\frac1j\Big),
$$

and Fatou's lemma gives the claim.

(2) Let $t\geq0$. For $i\geq1$ let $G_i$ be the set of the points $y\in\mathbb{R}^m$ for which $f^{-1}(y)$ is covered by finitely many nonempty open sets $S_1,\dots,S_l$ in $A$ of diameters less than $1/i$ with
$\sum_j(\operatorname{diam}S_j)^s<t+1/i$; here $l=0$ is allowed. The set $G_i$ is open. Indeed, if $S$ is the union of the sets $S_j$ that belong to $y$, then $f(A\setminus S)$ is compact and does not contain $y$. So $f^{-1}(z)\subseteq S$ for all $z$ in a neighbourhood of $y$. We claim that

$$
\{y\in\mathbb{R}^m:\mathcal{H}^s(f^{-1}(y))\leq t\}=\bigcap_{i\geq1}G_i .
$$

If $y\in G_i$ for all $i$, then $\mathcal{H}^s_{1/i}(f^{-1}(y))\leq t+1/i$ for all $i$, and so $\mathcal{H}^s(f^{-1}(y))\leq t$. Conversely, suppose that $\mathcal{H}^s(f^{-1}(y))\leq t$, and let $i\geq1$. There are nonempty sets $B_1,B_2,\dots$ of diameter at most $1/(2i)$ that cover
$f^{-1}(y)$, such that the sum of the numbers $(\operatorname{diam}B_j)^s$ is less than $t+1/(2i)$. Each $B_j$ is contained in an open set $S_j$ of diameter less than $1/i$ with $(\operatorname{diam}S_j)^s\leq(\operatorname{diam}B_j)^s+2^{-j-1}/i$. Since $f^{-1}(y)$ is
compact, finitely many sets $S_j$ cover it. So $y\in G_i$.
:::

For $s=0$ the sum in (2) is the number of the sets. The proof uses the convention $0^0=1$ of [](#sec-hausdorff-measures).

:::{prf:lemma} Measurability of level sets
:label: lem-measurability-of-level-sets

Let $f\colon\Omega\to\mathbb{R}^m$ be locally Lipschitz, and let $A\subseteq\Omega$ be measurable. For almost every $y\in\mathbb{R}^m$ the set $A\cap f^{-1}(y)$ is $\sigma_{n-m}$-measurable, and the function
$y\mapsto\sigma_{n-m}(A\cap f^{-1}(y))$ is measurable. If $\lambda_n(A)=0$, then $\sigma_{n-m}(A\cap f^{-1}(y))=0$ for almost every $y$.
:::

:::{prf:proof}
The set $\Omega$ is the union of a sequence of balls $B_i$ such that $f$ is Lipschitz on $B_i$. If $A$ is a null set, then $\sigma_n(A\cap B_i)=0$, and {prf:ref}`lem-eilenberg-inequality`(1), for $s=n-m$ and the restriction of $f$
to $A\cap B_i$, shows that $\sigma_{n-m}(A\cap B_i\cap f^{-1}(y))=0$ for almost every $y$. So the last claim holds. In general, $A$ is the union of a null set $N$ and of compact sets $K_1\subseteq K_2\subseteq\cdots$, by the regularity of Lebesgue measure. For almost every $y$ the set
$A\cap f^{-1}(y)$ is the union of a set of measure zero and of the compact sets $K_j\cap f^{-1}(y)$. The former is contained in a Borel set of measure zero by {prf:ref}`prop-hausdorff-measures`(2). So $A\cap f^{-1}(y)$ is $\sigma_{n-m}$-measurable, and its measure is the limit of the numbers $\sigma_{n-m}(K_j\cap f^{-1}(y))$. These are Borel functions of $y$ by
{prf:ref}`lem-eilenberg-inequality`(2), because $f$ is Lipschitz on $K_j$ by {prf:ref}`prop-locally-lipschitz`(3).
:::

(sec-coarea-main)=
## The coarea formula

:::{prf:lemma} The coarea formula at regular points
:label: lem-coarea-formula-at-regular-points

Let $f\colon\Omega\to\mathbb{R}^m$ be locally Lipschitz, and let $A\subseteq\Omega$ be a measurable set such that $f$ is differentiable with a surjective derivative at every point of $A$. Then

$$
\int_ACf\,d\lambda_n=\int_{\mathbb{R}^m}\sigma_{n-m}(A\cap f^{-1}(y))\,d\lambda_m(y) .
$$
:::

:::{prf:proof}
We may assume that $A$ is not empty. Let $0<\varepsilon<1$. For a surjective linear map $L\colon\mathbb{R}^n\to\mathbb{R}^m$ let $\pi$ be the orthogonal projection of $\mathbb{R}^n$ onto $\ker L$. The linear map

$$
S_L\colon\mathbb{R}^n\to\mathbb{R}^m\times\ker L,\qquad S_L(v)=(L(v),\pi(v)),
$$

is bijective. Since $C(L)>0$ and the coarea factor is continuous, there is $r(L)>0$ with $r(L)\,\|S_L^{-1}\|\leq\varepsilon$ and

$$
|C(L')-C(L)|\leq\varepsilon\,C(L)\qquad\text{for all linear maps }L'\text{ with }\|L'-L\|\leq r(L).
$$

We regard $\mathbb{R}^m$ as a subspace of $\mathbb{R}^n$ and apply {prf:ref}`lem-decomposition-by-linear-maps` to $f$ on $A$, with these numbers $r(L)$, and $r=1$ for the other linear maps. So there are disjoint Borel sets
$T_1,T_2,\dots$ that cover $A$ and surjective linear maps $L_j\colon\mathbb{R}^n\to\mathbb{R}^m$ such that, for $A_j=A\cap T_j$,

$$
|f(x)-f(x')-L_j(x-x')|\leq r(L_j)\,|x-x'|\qquad\text{for all }x,x'\in A_j .
$$

We fix $j$, write $L=L_j$ and $S=S_{L_j}$, and consider the map $g\colon A_j\to\mathbb{R}^n$ with $g(x)=S^{-1}(f(x),\pi(x))$. Since $S(g(x)-g(x')-(x-x'))=(f(x)-f(x')-L(x-x'),0)$, we have
$|g(x)-g(x')-(x-x')|\leq\varepsilon|x-x'|$ and so

$$
(1-\varepsilon)|x-x'|\leq|g(x)-g(x')|\leq(1+\varepsilon)|x-x'|\qquad\text{for all }x,x'\in A_j .
$$

The first component of $S(g(x))=(f(x),\pi(x))$ is $L(g(x))$. Hence $L\circ g=f$ on $A_j$, and

$$
g\big(A_j\cap f^{-1}(y)\big)=g(A_j)\cap L^{-1}(y)\qquad\text{for all }y\in\mathbb{R}^m .
$$

Let $\varphi(y)=\sigma_{n-m}(A_j\cap f^{-1}(y))$ and $\psi(y)=\sigma_{n-m}(g(A_j)\cap L^{-1}(y))$. {prf:ref}`thm-hausdorff-measure-holder-images`(1), for $g$ and for its inverse map, gives

$$
(1+\varepsilon)^{-(n-m)}\,\psi\leq\varphi\leq(1-\varepsilon)^{-(n-m)}\,\psi .
$$

The map $g$ has a Lipschitz extension to $\mathbb{R}^n$. So $g(A_j)$ is measurable by {prf:ref}`lem-images-of-lipschitz-maps`(1), and the integral of $\psi$ is $C(L)\,\lambda_n(g(A_j))$ by
{prf:ref}`prop-coarea-formula-for-linear-maps`. Moreover,

$$
(1-\varepsilon)^n\lambda_n(A_j)\leq\lambda_n(g(A_j))\leq(1+\varepsilon)^n\lambda_n(A_j) .
$$

By {prf:ref}`lem-derivative-at-density-points` we have $\|Df(x)-L\|\leq r(L)$, and so $(1-\varepsilon)C(L)\leq Cf(x)\leq(1+\varepsilon)C(L)$, for almost every $x\in A_j$. Altogether

$$
\frac{(1-\varepsilon)^n}{(1+\varepsilon)^{n-m+1}}\int_{A_j}Cf\,d\lambda_n\leq\int_{\mathbb{R}^m}\varphi\,d\lambda_m\leq\frac{(1+\varepsilon)^n}{(1-\varepsilon)^{n-m+1}}\int_{A_j}Cf\,d\lambda_n .
$$

The sum over $j$ gives the same inequalities for $A$ in place of $A_j$, by {prf:ref}`lem-measurability-of-level-sets`. Since $\varepsilon$ is arbitrary, the claim follows.
:::

:::{prf:theorem} Coarea formula
:label: thm-coarea-formula

Let $f\colon\Omega\to\mathbb{R}^m$ be locally Lipschitz, and let $A\subseteq\Omega$ be measurable. Then

$$
\int_ACf\,d\lambda_n=\int_{\mathbb{R}^m}\sigma_{n-m}(A\cap f^{-1}(y))\,d\lambda_m(y) .
$$

In particular, for a locally Lipschitz function $f\colon\Omega\to\mathbb{R}$ we have

$$
\int_A|\nabla f|\,d\lambda_n=\int_{-\infty}^\infty\sigma_{n-1}(\{x\in A:f(x)=t\})\,dt .
$$
:::

:::{prf:proof}
By {prf:ref}`thm-rademacher` the set $A$ is the union of a null set, of a measurable set on which $f$ is differentiable with a surjective derivative, and of a measurable set on which $f$ is differentiable with
$Cf=0$. For the first set both sides are $0$, by {prf:ref}`lem-measurability-of-level-sets`. For the second one the formula is {prf:ref}`lem-coarea-formula-at-regular-points`. For the third one the left side is $0$, and it remains
to show that the right side is $0$, too. The third set is the union of a null set and of countably many compact sets, each of which is contained in a ball on which $f$ is Lipschitz. So let $B\subseteq\Omega$ be an open ball on which $f$ is
$K$-Lipschitz, and let $Z\subseteq B$ be a compact set such that $f$ is differentiable with $Cf=0$ at every point of $Z$. We show that the function

$$
h(y)=\sigma_{n-m}(Z\cap f^{-1}(y)),
$$

which is a Borel function by {prf:ref}`lem-eilenberg-inequality`(2), has the integral $0$.

Let $0<\varepsilon\leq1$, and let $g\colon B\times\mathbb{R}^m\to\mathbb{R}^m$ be the map $g(x,w)=f(x)+\varepsilon w$. It is Lipschitz. If $f$ is differentiable at $x$, then $Dg(x,w)(v,u)=Df(x)v+\varepsilon u$. So
$Dg(x,w)$ is surjective, and

$$
Cg(x,w)^2=\det\big(Df(x)Df(x)^*+\varepsilon^2I\big)=\prod_{i=1}^m(\mu_i+\varepsilon^2),
$$

where $\mu_1,\dots,\mu_m\geq0$ are the eigenvalues of the symmetric map $Df(x)Df(x)^*$. They are at most $K^2$, and for $x\in Z$ one of them is $0$, because their product is $Cf(x)^2$. Hence
$Cg(x,w)\leq\varepsilon M$ for $x\in Z$, with $M=(K^2+1)^{(m-1)/2}$. Let $W$ be the closed unit ball of $\mathbb{R}^m$. {prf:ref}`lem-coarea-formula-at-regular-points`, for $g$ and the compact set $Z\times W\subseteq\mathbb{R}^{n+m}$,
gives

$$
\int_{\mathbb{R}^m}\sigma_n\big((Z\times W)\cap g^{-1}(y)\big)\,d\lambda_m(y)\leq\varepsilon\,M\,\omega_m\,\lambda_n(Z) .
$$

We fix $y\in\mathbb{R}^m$, and apply Eilenberg's inequality to the compact set $(Z\times W)\cap g^{-1}(y)$ and the $1$-Lipschitz map $(x,w)\mapsto w$. The points of this set that are mapped to $w\in W$ are the points
$(x,w)$ with $x\in Z$ and $f(x)=y-\varepsilon w$. So

$$
\int_Wh(y-\varepsilon w)\,d\lambda_m(w)\leq c\,\sigma_n\big((Z\times W)\cap g^{-1}(y)\big)\qquad\text{with }c=\frac{\omega_{n-m}\,\omega_m}{\omega_n} .
$$

We integrate over $y\in\mathbb{R}^m$. By Tonelli's theorem and the translation invariance of $\lambda_m$ the integral of the left side is $\omega_m\int h\,d\lambda_m$. Therefore

$$
\int_{\mathbb{R}^m}h\,d\lambda_m\leq c\,\varepsilon\,M\,\lambda_n(Z) .
$$

Since $\varepsilon$ is arbitrary, the integral of $h$ is $0$.
:::

For $n=m$ the level sets are measured by the counting measure, and the coarea formula is the area formula ({prf:ref}`thm-area-formula`) for maps between spaces of the same dimension.

:::{prf:theorem} Integration over level sets
:label: thm-integration-over-level-sets

Let $f\colon\Omega\to\mathbb{R}^m$ be locally Lipschitz, and let $A\subseteq\Omega$ be measurable. Let $g\colon A\to[0,\infty]$ be measurable, or let $g\colon A\to\mathbb{C}$ be a measurable function such that
$g\,Cf$ is integrable on $A$. Then

$$
\int_Ag\,Cf\,d\lambda_n=\int_{\mathbb{R}^m}\Big(\int_{A\cap f^{-1}(y)}g\,d\sigma_{n-m}\Big)d\lambda_m(y) .
$$

For almost every $y$ the function $g$ is $\sigma_{n-m}$-measurable on $A\cap f^{-1}(y)$, and in the second case it is integrable on this set for $\sigma_{n-m}$. The inner integral is a measurable function of $y$, and in the second
case an integrable one.
:::

:::{prf:proof}
A measurable function $g\colon A\to[0,\infty]$ is a sum $\sum_{j\geq1}c_j1_{A_j}$ with numbers $c_j\geq0$ and measurable sets $A_j\subseteq A$. By {prf:ref}`lem-measurability-of-level-sets` the sets
$A_j\cap f^{-1}(y)$ are $\sigma_{n-m}$-measurable for almost every $y$. For these $y$ the inner integral is $\sum_jc_j\,\sigma_{n-m}(A_j\cap f^{-1}(y))$. So the formula is the sum of the equations of {prf:ref}`thm-coarea-formula` for the sets
$A_j$. In the second case we apply this to $|g|$, and see that the integral of $|g|$ over $A\cap f^{-1}(y)$ is an integrable function of $y$, and so it is finite for almost every $y$. The formula for $g$ follows from the formulas for the positive and negative parts of the
real and imaginary parts of $g$.
:::

(sec-coarea-consequences)=
## Consequences

:::{prf:corollary} Almost every level set
:label: cor-almost-every-level-set

Let $f\colon\Omega\to\mathbb{R}^m$ be locally Lipschitz.

1. For almost every $y\in\mathbb{R}^m$ the map $f$ is differentiable with a surjective derivative at almost every point of $f^{-1}(y)$ with respect to $\sigma_{n-m}$.
1. For almost every $y\in\mathbb{R}^m$ we have $\sigma_{n-m}(K\cap f^{-1}(y))<\infty$ for all compact sets $K\subseteq\Omega$.
1. Suppose that $Cf>0$ almost everywhere. A measurable set $A\subseteq\Omega$ is a null set if and only if $\sigma_{n-m}(A\cap f^{-1}(y))=0$ for almost every $y\in\mathbb{R}^m$.
:::

:::{prf:proof}
(1) Let $A$ be the set of the points of $\Omega$ at which $f$ is not differentiable, or is differentiable with $Cf=0$. The integral of $Cf$ over $A$ is $0$. So $\sigma_{n-m}(A\cap f^{-1}(y))=0$ for almost every $y$.

(2) There are compact sets $K_1\subseteq K_2\subseteq\cdots$ whose interiors cover $\Omega$, and every compact subset of $\Omega$ is contained in one of them. If $f$ is $K$-Lipschitz on a neighbourhood of $x$, then $Cf(x)\leq K^m$. So
$Cf$ is bounded on $K_j$, its integral over $K_j$ is finite, and $\sigma_{n-m}(K_j\cap f^{-1}(y))$ is finite for almost every $y$.

(3) The measure $\sigma_{n-m}(A\cap f^{-1}(y))$ is $0$ for almost every $y$ if and only if the integral of $Cf$ over $A$ is $0$.
:::

For $n=m$ the first item says that almost every level set contains only points at which $f$ is differentiable with an invertible derivative, because the counting measure is $0$ only on the empty set. Compare {prf:ref}`thm-images-of-critical-points`.

:::{prf:corollary} Distance functions and polar coordinates
:label: cor-coarea-formula-for-distance-functions

Let $A\subseteq\mathbb{R}^n$ be a nonempty closed set, let $d(x)$ be the distance of $x$ from $A$, and let $S_r=\{x\in\mathbb{R}^n:d(x)=r\}$ for $r>0$.

1. For every measurable function $g\colon\mathbb{R}^n\setminus A\to[0,\infty]$ we have

   $$
   \int_{\mathbb{R}^n\setminus A}g\,d\lambda_n=\int_0^\infty\int_{S_r}g\,d\sigma_{n-1}\,dr .
   $$

   If $A$ is a point, then the sets $S_r$ are the spheres about this point.
1. If $A$ is bounded, then the function $v(r)=\lambda_n(\{x\in\mathbb{R}^n:d(x)\leq r\})$ is absolutely continuous on every compact interval in $[0,\infty)$, and $v'(r)=\sigma_{n-1}(S_r)$ for almost every $r>0$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-differentiability-of-distance-functions`(2) the function $d$ is $1$-Lipschitz, and $|\nabla d|=1$ almost everywhere on $\mathbb{R}^n\setminus A$. So the claim is {prf:ref}`thm-integration-over-level-sets` for $m=1$ and the restriction of $d$ to
$\mathbb{R}^n\setminus A$, on which $d>0$.

(2) By (1) we have $v(r)=\lambda_n(A)+\int_0^r\sigma_{n-1}(S_t)\,dt$, and this number is finite. By {prf:ref}`thm-derivatives-of-indefinite-integrals` the derivative of $v$ is the integrand almost everywhere. So $v$ is absolutely continuous on every compact interval in $[0,\infty)$ by {prf:ref}`thm-fundamental-theorem-absolutely-continuous`.
:::

:::{prf:corollary} Layers of a function
:label: cor-layers-of-lipschitz-functions

Let $u\colon\Omega\to\mathbb{R}$ be locally Lipschitz with $\nabla u\neq0$ almost everywhere, and let $g\colon\Omega\to[0,\infty]$ be measurable. Then

$$
\int_{\{u>t\}}g\,d\lambda_n=\int_t^\infty\int_{\{u=s\}}\frac g{|\nabla u|}\,d\sigma_{n-1}\,ds\qquad\text{for all }t\in\mathbb{R}.
$$

This also holds for an integrable function $g\colon\Omega\to\mathbb{C}$. In this case, and for an integrable function $g\geq0$, the left side is a continuous function of $t$, and for almost every $t$ it has the
derivative

$$
-\int_{\{u=t\}}\frac g{|\nabla u|}\,d\sigma_{n-1} .
$$
:::

:::{prf:proof}
By {prf:ref}`cor-almost-every-level-set`(1) the function $|\nabla u|^{-1}$ is defined at almost every point of almost every level set. We apply {prf:ref}`thm-integration-over-level-sets` to the function that is $g/|\nabla u|$ at the points with $u>t$ at which
$\nabla u$ exists and is not $0$, and that is $0$ at all other points. Its product with $Cu=|\nabla u|$ is equal to $g$ almost everywhere on $\{u>t\}$. If $g$ is integrable, then the inner integral is an integrable function of $s$. Its integral over $(t,\infty)$ is a continuous function of $t$ by {prf:ref}`thm-dominated-convergence`, and the derivative follows from {prf:ref}`thm-derivatives-of-indefinite-integrals`.
:::

:::{prf:example} Examples of level sets
:label: ex-coarea-formula

1. Let $e\in\mathbb{R}^n$ be a unit vector. For every measurable set $A\subseteq\mathbb{R}^n$ the measure $\lambda_n(A)$ is the integral over $t\in\mathbb{R}$ of the measures $\sigma_{n-1}$ of the sections of $A$ by the hyperplanes $\langle x,e\rangle=t$.
1. The words “almost every” in {prf:ref}`cor-almost-every-level-set` cannot be left out. There is a compact set $A\subseteq\mathbb{R}^n$ without inner points and with $\lambda_n(A)>0$. We get such a set if we remove from the cube $[0,1]^n$ open balls about all its points with rational
   coordinates, such that the sum of the volumes of the balls is less than $1$. Let $d(x)$ be the distance of $x$ from $A$. The level set of $0$ is $A$. We have $\sigma_{n-1}(A)=\infty$, and $\nabla d(x)=0$ at every point $x\in A$ at which $d$ is differentiable.
1. Let $f\colon\mathbb{C}^2\to\mathbb{C}\times\mathbb{R}$ be the map $f(z,w)=(2z\overline w,\,|z|^2-|w|^2)$, where $\mathbb{C}^2=\mathbb{R}^4$ and $\mathbb{C}\times\mathbb{R}=\mathbb{R}^3$. Then

   $$
   |f(x)|=|x|^2\quad\text{and}\quad Cf(x)=8\,|x|^3\qquad\text{for }x\in\mathbb{R}^4 .
   $$

   For $x\neq0$ the level set that contains $x$ is a circle of radius $|x|$. So the coarea formula says that for every measurable set $A\subseteq\mathbb{R}^3$

   $$
   \int_{f^{-1}(A)}8\,|x|^3\,d\lambda_4(x)=2\pi\int_A\sqrt{|y|}\,d\lambda_3(y) .
   $$
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-coarea-formula` for $f(x)=\langle x,e\rangle$, because $|\nabla f|=1$.

(2) If $\sigma_{n-1}(A)$ were finite, then $\sigma_n(A)$ would be $0$ by {prf:ref}`prop-hausdorff-measure-zero-or-infinite`. The claim on $\nabla d$ is
{prf:ref}`prop-differentiability-of-distance-functions`(2).

(3) Let $z=x_1+ix_2$ and $w=x_3+ix_4$. The three components of $f$ are $2(x_1x_3+x_2x_4)$, $2(x_2x_3-x_1x_4)$, and $x_1^2+x_2^2-x_3^2-x_4^2$. Their gradients are twice the vectors

$$
(x_3,x_4,x_1,x_2),\qquad(-x_4,x_3,x_2,-x_1),\qquad(x_1,x_2,-x_3,-x_4).
$$

These vectors are orthogonal to each other, and each has the length $|x|$. So $Cf(x)^2=(4|x|^2)^3$. Moreover, $|f(z,w)|^2=4|z|^2|w|^2+(|z|^2-|w|^2)^2=(|z|^2+|w|^2)^2$. Suppose that $f(z',w')=f(z,w)$. Then $|x'|=|x|$, and so $|z'|=|z|$ and $|w'|=|w|$, and
$z'\overline{w'}=z\overline w$. It follows that $(z',w')=(\zeta z,\zeta w)$ for a complex number $\zeta$ with $|\zeta|=1$. Conversely, $f(\zeta z,\zeta w)=f(z,w)$ for these numbers $\zeta$. So the level set of $f(x)$ is the circle of radius $|x|$ about $0$ in the plane $\{\zeta x:\zeta\in\mathbb{C}\}$, and it has the length
$2\pi|x|=2\pi\sqrt{|f(x)|}$. The formula is {prf:ref}`thm-coarea-formula` for the set $f^{-1}(A)$, if $A$ is a Borel set. If $A$ is a null set, it is contained in a Borel null set, and the formula for this set shows that both sides are $0$.
:::

The restriction of the map $f$ in (3) to the unit sphere of $\mathbb{R}^4$ is the *Hopf fibration* of the three-dimensional sphere over the two-dimensional one.

% history

Federer writes in his book of 1969 that he found the coarea formula in his paper on curvature
measures of 1959, and he calls it dual to the area formula (p. 208 of {cite}`Federer1969`). The
formula for Lipschitz maps, the formula with an integrable function, and the applications to
spheres and to distance functions are in the book (3.2.11–3.2.13 and 3.2.34 of
{cite}`Federer1969`).

According to Esmayli and Hajłasz, Eilenberg proved in 1938 the inequality for the function that
gives the distance to a point of a metric space, and the case of all real-valued Lipschitz
functions came later (p. 966 of {cite}`EsmayliHajlasz2021`). They report that a related argument
was used by Szpilrajn in the proof that a metric space with $\mathcal{H}^{n+1}(X)=0$ has a
topological dimension of at most $n$. Federer proved the inequality for maps to spaces whose
bounded closed sets are compact (2.10.25 of {cite}`Federer1969`). For arbitrary metric spaces
there is a complete proof in Theorem 1.1 of {cite}`EsmayliHajlasz2021`.

The books of Federer and of Evans and Gariepy derive the formula at regular points from the area
formula, with an auxiliary map $x\mapsto(f(x),p(x))$, where $p$ is a projection to a coordinate
subspace, and with a Lipschitz extension of its inverse (3.2.9–3.2.11 of {cite}`Federer1969`;
Section 3.4.2 of {cite}`EvansGariepy2015`). The proof on this page compares $f$ with a linear map
on small sets, without the inverse. The proof at the critical points, with the map $(x,w)\mapsto
f(x)+\varepsilon w$, is the one of both books. For a map of class $C^k$ with $k=1+n-m$ the theorem
of Morse and Sard gives more than {prf:ref}`cor-almost-every-level-set`(1): almost every level set
contains no point at which the derivative is not surjective (p. 134 of {cite}`EvansGariepy2015`).

Maggi first proves a coarea formula in which the perimeters of the sets $\{u>t\}$ take the place
of the Hausdorff measures of the level sets, and deduces the formula for real-valued Lipschitz
functions later (Theorems 13.1 and 18.1 of {cite}`Maggi2012`).

% formalisation-note

The formalisation links on this page point to Tau Ceti, to the files in `TauCeti/MeasureTheory/Function/Coarea` and to
`TauCeti/Analysis/InnerProductSpace/NormDet.lean`, `TauCeti/LinearAlgebra/ExteriorPower/Plucker.lean`, and `TauCeti/MeasureTheory/Measure/Hausdorff.lean` (by the Tau Ceti contributors). Integration over spheres and over the points at a given distance from a set is in the files `Polar.lean` and `SurfaceArea.lean` of the directory `TauCeti/Geometry/Euclidean/Volume`. Some properties of the coarea factor follow from `Mathlib/Analysis/InnerProductSpace/NormDet.lean` (by Weiyi Wang). The coarea factor of a linear map is written in both libraries as the Jacobian
of the adjoint map. The coarea formula was not found in Mathlib at this commit.
