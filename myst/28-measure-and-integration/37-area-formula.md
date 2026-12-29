(sec-area-formula)=
# The area formula

The area formula computes the $k$-dimensional measure of the image of a Lipschitz map from a subset of $\mathbb{R}^k$ to $\mathbb{R}^m$ as the integral
of a Jacobian, which is defined by the derivative of the map. It extends the change of variables for Lebesgue measure, which is the case $m=k$ of an injective map.
Lengths of curves and areas of surfaces are special cases.

This page contains, as its main results, the area formula ({prf:ref}`thm-area-formula`), which also counts how often the map takes each value, and
the change of variables that follows from it ({prf:ref}`thm-change-of-variables-area-formula`).

It also contains the Jacobian ({prf:ref}`def-jacobian-of-a-lipschitz-map`) and its properties
({prf:ref}`prop-properties-of-jacobians`); four steps of the proof, on the images of measurable sets
({prf:ref}`lem-images-of-lipschitz-maps`), the approximation by linear maps ({prf:ref}`lem-linearisation-of-lipschitz-maps`), the points
with an injective derivative ({prf:ref}`lem-area-formula-at-regular-points`), and the other points ({prf:ref}`lem-critical-points-of-lipschitz-maps`); the length of a
curve ({prf:ref}`cor-length-of-lipschitz-curves`) and the area of a graph ({prf:ref}`cor-area-of-graphs`); the equality of surface measures and
Hausdorff measures ({prf:ref}`cor-surface-measure-is-hausdorff-measure`); and surfaces of revolution ({prf:ref}`ex-surfaces-of-revolution`).

**Conventions.** On this page $k,m\geq1$ are integers, and $\Omega\subseteq\mathbb{R}^k$ is a nonempty open set. The case $k\leq m$ is the interesting
one, but this is not assumed. The Euclidean norm is $|x|$. Lebesgue measure on $\mathbb{R}^k$ is $\lambda_k$, a subset of $\mathbb{R}^k$ is
*measurable* if it is measurable for the completion of $\lambda_k$, and $\sigma_k$ is the normalised $k$-dimensional Hausdorff measure of
{prf:ref}`def-normalised-hausdorff-measure`. A subset of $\mathbb{R}^m$ is *$\sigma_k$-measurable* if it is measurable for the completion of
the Borel measure $\sigma_k$ on $\mathbb{R}^m$. By
{prf:ref}`thm-normalised-hausdorff-measure-and-lebesgue-measure` we have $\sigma_k(A)=\lambda_k(A)$ for every measurable set
$A\subseteq\mathbb{R}^k$. For a map $f\colon\Omega\to\mathbb{R}^m$, a set $A\subseteq\Omega$, and $y\in\mathbb{R}^m$ let

$$
N(f,A,y)\in\{0,1,2,\dots\}\cup\{\infty\}
$$

be the number of the points $x\in A$ with $f(x)=y$. This is the *multiplicity* of $y$. A locally Lipschitz map is differentiable at almost every point by
{prf:ref}`thm-rademacher`. We put $0\cdot\infty=0$.

(sec-area-jacobian)=
## The Jacobian

:::{prf:definition} Jacobian of a Lipschitz map
:label: def-jacobian-of-a-lipschitz-map

1. Let $E$ and $F$ be real inner product spaces of finite dimension, and let $\dim E=k$. The *Jacobian* of a linear map $L\colon E\to F$ is

   $$
   J(L)=\sqrt{\det(L^*L)} .
   $$

1. Let $f\colon\Omega\to\mathbb{R}^m$ be differentiable at $x$. The *Jacobian* of $f$ at $x$ is

   $$
   Jf(x)=J(Df(x))=\sqrt{\det\big(\langle\partial_if(x),\partial_jf(x)\rangle\big)_{1\leq i,j\leq k}} .
   $$

1. Let $A\subseteq\mathbb{R}^k$ be measurable, and let $f\colon A\to\mathbb{R}^m$ be Lipschitz. We put $Jf(x)=J(DF(x))$, where $F\colon\mathbb{R}^k\to\mathbb{R}^m$ is a
   Lipschitz map with $F=f$ on $A$. By {prf:ref}`cor-lipschitz-maps-on-subsets` this defines $Jf(x)$ for almost every $x\in A$, and two such maps $F$ give the same value for
   almost every $x\in A$.
:::

By {prf:ref}`cor-hausdorff-measure-of-linear-images` we have $\det(L^*L)\geq0$, and

$$
\sigma_k(L(A))=J(L)\,\lambda_E^*(A)\qquad\text{for every }A\subseteq E .
$$

So $J(L)$ is the factor by which $L$ changes $k$-dimensional measure. Moreover, $J(L)=0$ if and only if $L$ is not injective. In particular $J(L)=0$ if $\dim F<k$.

:::{prf:proposition} Properties of Jacobians
:label: prop-properties-of-jacobians

Let $E$, $F$, and $L\colon E\to F$ be as in {prf:ref}`def-jacobian-of-a-lipschitz-map`(1).

1. Let $T\colon E\to E$ be linear, and let $U\colon F\to G$ be a linear map into a real inner product space of finite dimension with $|U(y)|=|y|$ for all $y\in L(E)$. Then
   $J(U\circ L\circ T)=J(L)\,|\det T|$. If $E=F$, then $J(L)=|\det L|$.
1. Let $L'\colon E\to F'$ be another linear map into a real inner product space of finite dimension, and let $c\geq0$ be a number with $|L(v)|\leq c\,|L'(v)|$ for all $v\in E$. Then
   $J(L)\leq c^k\,J(L')$. In particular $J(L)\leq\|L\|^k$.
1. Let $m=\dim F\geq1$, and let $M$ be the matrix of $L$ for orthonormal bases of $E$ and $F$, with $m$ rows and $k$ columns. For a set $I$ of $k$ rows let $M_I$ be the
   square matrix that consists of these rows. Then

   $$
   J(L)^2=\sum_I\det(M_I)^2 .
   $$

1. The Jacobian is a continuous function of $L$.
1. If $k=1$ and $E=\mathbb{R}$, then $J(L)=|L(1)|$. If $k=2$, $m=3$, and $a,b\in\mathbb{R}^3$ are the columns of $M$, then $J(L)$ is the length of the vector product $a\times b$. If
   $F=E\times\mathbb{R}$ and $L(v)=(v,\langle w,v\rangle)$ with $w\in E$, then $J(L)=\sqrt{1+|w|^2}$.
:::

:::{prf:proof}
(1) For $v,w\in E$ the polarisation identity gives $\langle ULT(v),ULT(w)\rangle=\langle LT(v),LT(w)\rangle$. So $(ULT)^*(ULT)=T^*L^*LT$, and the determinant of
this map is $\det(T)^2\det(L^*L)$, because $\det T^*=\det T$ by {prf:ref}`prop-determinant-transpose`. For $E=F$ we have $\det(L^*L)=\det(L)^2$.

(2) If $L'$ is not injective, then neither is $L$, and $J(L)=0$. If $c=0$, then $L=0$ and $J(L)=0$, because $k\geq1$. Now let $c>0$, and let $L'$ be injective. Let $Q\subseteq E$ be a cube
with $\lambda_E(Q)=1$. The map $C\colon L'(Q)\to F$ with $C(L'(v))=L(v)$ is $c$-Lipschitz. So

$$
J(L)=\sigma_k(L(Q))\leq c^k\,\sigma_k(L'(Q))=c^k\,J(L')
$$

by {prf:ref}`cor-hausdorff-measure-of-linear-images` and {prf:ref}`thm-hausdorff-measure-holder-images`(1). For the identity map $L'$ and $c=\|L\|$ this is the last claim.

(3) Let $M=(m_{li})$, and let $r_l\in\mathbb{R}^k$ be the row of $M$ with the index $l$. The matrix of $L^*L$ is $M^{\mathsf T}M$, and its column with the index $i$ is
$\sum_{l=1}^mm_{li}\,r_l^{\mathsf T}$. Since the determinant is linear in every column,

$$
\det(M^{\mathsf T}M)=\sum_\varphi m_{\varphi(1)1}\cdots m_{\varphi(k)k}\,\det\big(r_{\varphi(1)}^{\mathsf T},\dots,r_{\varphi(k)}^{\mathsf T}\big),
$$

where $\varphi$ ranges over all maps from $\{1,\dots,k\}$ to $\{1,\dots,m\}$. If $\varphi$ is not injective, two columns are equal, and the determinant is $0$. We collect the injective maps $\varphi$ with
the same image $I=\{l_1<\dots<l_k\}$. They are the maps $\varphi(i)=l_{\pi(i)}$ for the permutations $\pi$ of $\{1,\dots,k\}$, and the determinant is
$\operatorname{sgn}(\pi)\det(M_I)$. So these maps contribute

$$
\det(M_I)\sum_\pi\operatorname{sgn}(\pi)\,m_{l_{\pi(1)}1}\cdots m_{l_{\pi(k)}k}=\det(M_I)^2 .
$$

(4) This follows from the definition, because the determinant is a polynomial in the entries of a matrix.

(5) The first claim is the definition. In the second one, $J(L)^2$ is the sum of the squares of the three subdeterminants of $M$ with two rows, by (3), and up to signs these are the coordinates of $a\times b$. In the
third one we choose an orthonormal basis of $E$ and the corresponding orthonormal basis of $E\times\mathbb{R}$. The rows of $M$ are those of the unit matrix and the row of the coordinates $w_1,\dots,w_k$ of $w$. The
determinants in (3) are $1$ and, up to signs, $w_1,\dots,w_k$. So $J(L)^2=1+|w|^2$.
:::

The formula in (3) is the *Cauchy–Binet formula* for the matrices $M^{\mathsf T}$ and $M$. For $k=1$ it is the theorem of Pythagoras.

(sec-area-linearisation)=
## Lipschitz maps and linear maps

:::{prf:lemma} Images of measurable sets
:label: lem-images-of-lipschitz-maps

Let $f\colon\Omega\to\mathbb{R}^m$ be locally Lipschitz, and let $A\subseteq\Omega$ be measurable.

1. The set $f(A)$ is $\sigma_k$-measurable. If $\lambda_k(A)=0$, then $\sigma_k(f(A))=0$. If $f$ is $K$-Lipschitz on $A$, then $\sigma_k(f(A))\leq K^k\lambda_k(A)$.
1. The function $y\mapsto N(f,A,y)$ is $\sigma_k$-measurable.
:::

:::{prf:proof}
(1) For $K>0$ the last claim holds because $\sigma_k(f(A))\leq K^k\sigma_k(A)$ by {prf:ref}`thm-hausdorff-measure-holder-images`(1), and $\sigma_k(A)=\lambda_k(A)$. If $K=0$,
then $f(A)$ has at most one point, and $\sigma_k(f(A))=0$. The set $\Omega$ is a union of countably many balls on which $f$ is Lipschitz. So the image of a null set is a set of
measure zero for $\sigma_k$. By the regularity of Lebesgue measure $A$ is the union of a null set and of countably many compact sets $K_j$. The sets $f(K_j)$ are compact, and so $f(A)$ is the
union of a Borel set and of a set of measure zero for $\sigma_k$. The latter is contained in a Borel set of measure zero by {prf:ref}`prop-hausdorff-measures`(2). Hence $f(A)$ is $\sigma_k$-measurable.

(2) For $j\geq1$ the cubes $Q=\prod_i[2^{-j}z_i,2^{-j}(z_i+1))$ with $z\in\mathbb{Z}^k$ form a partition of $\mathbb{R}^k$. Let $N_j(y)$ be the number of the cubes of this partition
that contain a point $x\in A$ with $f(x)=y$. Then $N_j$ is the sum of the indicator functions of the sets $f(A\cap Q)$, and it is $\sigma_k$-measurable by (1). Since every cube is a union of
cubes of the next partition, and any finite number of points lie in different cubes for large $j$, the functions $N_j$ increase to $N(f,A,\cdot)$.
:::

:::{prf:lemma} Approximation by linear maps
:label: lem-linearisation-of-lipschitz-maps

Let $f\colon\Omega\to\mathbb{R}^m$ be locally Lipschitz, and let $R$ be the set of the points $x\in\Omega$ at which $f$ is differentiable with an injective derivative. Then
$R$ is a Borel set. For every number $t>1$ there are disjoint Borel sets $R_1,R_2,\dots$ with $R=\bigcup_jR_j$ and injective linear maps $L_j\colon\mathbb{R}^k\to\mathbb{R}^m$
such that for all $j$

$$
\begin{aligned}
t^{-1}|L_j(x-y)|&\leq|f(x)-f(y)|\leq t\,|L_j(x-y)|&&\text{for }x,y\in R_j,\\
t^{-k}J(L_j)&\leq Jf(x)\leq t^kJ(L_j)&&\text{for }x\in R_j .
\end{aligned}
$$

In particular $f$ is injective on each set $R_j$.
:::

:::{prf:proof}
By {prf:ref}`thm-rademacher` and {prf:ref}`prop-properties-of-jacobians`(4) the set $R$, on which $Jf>0$, is a Borel set, and $Df$ is a Borel map on it. We choose $\varepsilon>0$ with
$t^{-1}+\varepsilon<1<t-\varepsilon$, and a countable dense subset $\mathcal{L}$ of the open set of the injective linear maps from $\mathbb{R}^k$ to $\mathbb{R}^m$. If there are no injective linear maps,
then $R=\emptyset$, and there is nothing to show. For $L\in\mathcal{L}$ and an integer $i\geq1$ let $E(L,i)$ be the set of the points $x\in R$ with the following two properties. First,

$$
(t^{-1}+\varepsilon)|L(v)|\leq|Df(x)v|\leq(t-\varepsilon)|L(v)|\qquad\text{for all }v\in\mathbb{R}^k .
$$

Second,

$$
|f(x+h)-f(x)-Df(x)h|\leq\varepsilon|L(h)|\qquad\text{if }|h|<\tfrac1i\text{ and }x+h\in\Omega .
$$

By continuity these conditions hold for all $v$ and $h$ if they hold for those with rational coordinates. So $E(L,i)$ is a Borel set.

Every point $x\in R$ lies in one of the sets $E(L,i)$. Indeed, $|Df(x)v|$ is positive on the unit sphere, and so it has a positive minimum there. Hence the first property holds for all $L\in\mathcal{L}$ that are sufficiently
close to $Df(x)$. We fix such a map $L$. Let $c>0$ be the minimum of $|L(v)|$ on the unit sphere. Since $f$ is differentiable at $x$, we have
$|f(x+h)-f(x)-Df(x)h|\leq\varepsilon c|h|\leq\varepsilon|L(h)|$ for all sufficiently small $h$.

Let $D\subseteq E(L,i)$ be a set of diameter less than $1/i$, and let $x,y\in D$. With $h=y-x$ we get

$$
\begin{aligned}
|f(y)-f(x)|&\leq|Df(x)h|+\varepsilon|L(h)|\leq t\,|L(h)|,\\
|f(y)-f(x)|&\geq|Df(x)h|-\varepsilon|L(h)|\geq t^{-1}|L(h)| .
\end{aligned}
$$

Moreover, the first property and {prf:ref}`prop-properties-of-jacobians`(2) give $J(Df(x))\leq t^kJ(L)$ and
$J(L)\leq t^kJ(Df(x))$. Each set $E(L,i)$ is a union of countably many Borel sets of diameter less than $1/i$. So $R$ is the union of a sequence of Borel sets $D_1,D_2,\dots$ of this kind, and the
sets $R_j=D_j\setminus(D_1\cup\dots\cup D_{j-1})$ have the required properties. Since $L_j$ is injective, so is $f$ on $R_j$.
:::

:::{prf:lemma} The area formula at regular points
:label: lem-area-formula-at-regular-points

Let $f\colon\Omega\to\mathbb{R}^m$ be locally Lipschitz, and let $A\subseteq\Omega$ be a measurable set such that $f$ is differentiable with an injective derivative at every
point of $A$. Then

$$
\int_AJf\,d\lambda_k=\int_{\mathbb{R}^m}N(f,A,y)\,d\sigma_k(y) .
$$
:::

:::{prf:proof}
Let $t>1$, let $R_j$ and $L_j$ be as in {prf:ref}`lem-linearisation-of-lipschitz-maps`, and let $A_j=A\cap R_j$. The maps $L_j(x)\mapsto f(x)$ from $L_j(A_j)$ to $f(A_j)$ and
$f(x)\mapsto L_j(x)$ from $f(A_j)$ to $L_j(A_j)$ are well defined and $t$-Lipschitz. So {prf:ref}`thm-hausdorff-measure-holder-images`(1) and
{prf:ref}`cor-hausdorff-measure-of-linear-images` give

$$
t^{-k}J(L_j)\lambda_k(A_j)\leq\sigma_k(f(A_j))\leq t^kJ(L_j)\lambda_k(A_j).
$$

Together with the estimates for $Jf$ in {prf:ref}`lem-linearisation-of-lipschitz-maps` it follows that

$$
t^{-2k}\int_{A_j}Jf\,d\lambda_k\leq\sigma_k(f(A_j))\leq t^{2k}\int_{A_j}Jf\,d\lambda_k .
$$

Since $A$ is the disjoint union of the sets $A_j$, and $f$ is injective on each of them, $N(f,A,\cdot)$ is the sum of the indicator functions of the sets $f(A_j)$. So the sum over $j$ gives

$$
t^{-2k}\int_AJf\,d\lambda_k\leq\int_{\mathbb{R}^m}N(f,A,y)\,d\sigma_k(y)\leq t^{2k}\int_AJf\,d\lambda_k .
$$

The integrals do not depend on $t$, and $t>1$ is arbitrary.
:::

:::{prf:lemma} Critical points
:label: lem-critical-points-of-lipschitz-maps

Let $f\colon\Omega\to\mathbb{R}^m$ be locally Lipschitz, and let $Z$ be the set of the points $x\in\Omega$ at which $f$ is differentiable with $Jf(x)=0$. Then $\sigma_k(f(Z))=0$.
:::

:::{prf:proof}
It is sufficient to show that $\sigma_k(f(Z\cap B))=0$ for every open ball $B\subseteq\Omega$ on which $f$ is Lipschitz with a constant $K$. Let $0<\varepsilon\leq1$, and let
$g\colon B\to\mathbb{R}^m\times\mathbb{R}^k$ be the map $g(x)=(f(x),\varepsilon x)$. It is Lipschitz and injective. If $f$ is differentiable at $x\in B$, then
$Dg(x)v=(Df(x)v,\varepsilon v)$. So $Dg(x)$ is injective, and

$$
Jg(x)^2=\det\big(Df(x)^*Df(x)+\varepsilon^2I\big)=\prod_{i=1}^k(\mu_i+\varepsilon^2),
$$

where $\mu_1,\dots,\mu_k\geq0$ are the eigenvalues of the symmetric map $Df(x)^*Df(x)$, counted with their multiplicities. They are at most $\|Df(x)\|^2\leq K^2$. For $x\in Z$ one of them is $0$, because
their product is $Jf(x)^2$. Hence $Jg(x)\leq\varepsilon(K^2+1)^{(k-1)/2}$ for $x\in Z\cap B$. The projection $\mathbb{R}^m\times\mathbb{R}^k\to\mathbb{R}^m$ is $1$-Lipschitz, and it maps
$g(Z\cap B)$ onto $f(Z\cap B)$. So {prf:ref}`lem-area-formula-at-regular-points`, applied to $g$, gives

$$
\sigma_k(f(Z\cap B))\leq\sigma_k(g(Z\cap B))=\int_{Z\cap B}Jg\,d\lambda_k\leq\varepsilon\,(K^2+1)^{(k-1)/2}\lambda_k(B).
$$

Since $\varepsilon$ is arbitrary, the claim follows.
:::

(sec-area-main)=
## The area formula

:::{prf:theorem} Area formula
:label: thm-area-formula

Let $f\colon\Omega\to\mathbb{R}^m$ be locally Lipschitz, and let $A\subseteq\Omega$ be measurable. Then

$$
\int_AJf\,d\lambda_k=\int_{\mathbb{R}^m}N(f,A,y)\,d\sigma_k(y) .
$$

In particular, if $f$ is injective on $A$, then

$$
\sigma_k(f(A))=\int_AJf\,d\lambda_k .
$$
:::

:::{prf:proof}
Let $A_1$ be the set of the points of $A$ at which $f$ is differentiable with $Jf>0$, let $A_2$ be the set of those at which it is differentiable with $Jf=0$, and let $A_3$ be the rest of $A$. By
{prf:ref}`thm-rademacher` these sets are measurable, and $\lambda_k(A_3)=0$. We have

$$
\int_AJf\,d\lambda_k=\int_{A_1}Jf\,d\lambda_k=\int_{\mathbb{R}^m}N(f,A_1,y)\,d\sigma_k(y)
$$

by {prf:ref}`lem-area-formula-at-regular-points`. The sets $f(A_2)$ and $f(A_3)$ have measure zero for $\sigma_k$ by {prf:ref}`lem-critical-points-of-lipschitz-maps` and {prf:ref}`lem-images-of-lipschitz-maps`(1). So
$N(f,A,y)=N(f,A_1,y)$ for almost every $y$ with respect to $\sigma_k$. If $f$ is injective on $A$, then $N(f,A,\cdot)$ is the indicator function of $f(A)$.
:::

:::{prf:theorem} Change of variables in the area formula
:label: thm-change-of-variables-area-formula

Let $f\colon\Omega\to\mathbb{R}^m$ be locally Lipschitz, and let $A\subseteq\Omega$ be measurable.

1. Let $u\colon A\to[0,\infty]$ be measurable, or let $u\colon A\to\mathbb{C}$ be a measurable function such that $u\,Jf$ is integrable on $A$. Then

   $$
   \int_Au\,Jf\,d\lambda_k=\int_{\mathbb{R}^m}\Big(\sum_{x\in A,\,f(x)=y}u(x)\Big)d\sigma_k(y) .
   $$

   In the second case the sum converges absolutely for almost every $y$ with respect to $\sigma_k$, and it is an integrable function of $y$.
1. Let $h\colon\mathbb{R}^m\to[0,\infty]$ be a Borel function. Then

   $$
   \int_Ah(f(x))\,Jf(x)\,d\lambda_k(x)=\int_{\mathbb{R}^m}h(y)\,N(f,A,y)\,d\sigma_k(y) .
   $$

   If $f$ is injective on $A$, the right side is $\int_{f(A)}h\,d\sigma_k$.
:::

:::{prf:proof}
(1) A measurable function $u\colon A\to[0,\infty]$ is a sum $\sum_{j\geq1}c_j1_{A_j}$ with numbers $c_j\geq0$ and measurable sets $A_j\subseteq A$. Then

$$
\sum_{x\in A,\,f(x)=y}u(x)=\sum_{j\geq1}c_j\,N(f,A_j,y)\qquad\text{for all }y\in\mathbb{R}^m .
$$

So the formula follows from {prf:ref}`thm-area-formula`, applied to the sets $A_j$, and from monotone convergence. If $u$ is complex and $u\,Jf$ is integrable, we apply this to $|u|$ and
see that $\sum_{f(x)=y}|u(x)|$ is an integrable function of $y$, and so it is finite for almost every $y$. The formula for $u$ follows from the
formulas for the positive and negative parts of the real and imaginary parts of $u$.

(2) This is (1) for $u=h\circ f$. The sum over the points $x\in A$ with $f(x)=y$ is $h(y)N(f,A,y)$.
:::

Both theorems hold for a Lipschitz map $f\colon A\to\mathbb{R}^m$ on a measurable set $A\subseteq\mathbb{R}^k$, with the Jacobian of {prf:ref}`def-jacobian-of-a-lipschitz-map`(3): we apply them to a
Lipschitz extension of $f$ and $\Omega=\mathbb{R}^k$. For $m=k$ and an injective map we have $Jf=|\det Df|$, and we obtain the change of variables for Lebesgue measure
({prf:ref}`thm-change-of-variables`) for these maps.

(sec-area-curves-surfaces)=
## Curves and surfaces

:::{prf:corollary} Length of a curve
:label: cor-length-of-lipschitz-curves

Let $a<b$ be real numbers, and let $f\colon[a,b]\to\mathbb{R}^m$ be Lipschitz. Then

$$
V(f;[a,b])=\int_a^b|f'(t)|\,dt=\int_{\mathbb{R}^m}N(f,[a,b],y)\,d\mathcal{H}^1(y) .
$$

If $f$ is injective on $[a,b)$, then this is the one-dimensional Hausdorff measure $\mathcal{H}^1(f([a,b]))$ of the curve.
:::

:::{prf:proof}
By {prf:ref}`cor-derivatives-of-functions-of-bounded-variation` the integral of $|f'|$ is at most $V(f;[a,b])$. For $s<t$ in $[a,b]$ we have $|f(t)-f(s)|=|\int_s^tf'|\leq\int_s^t|f'|$ by
{prf:ref}`thm-fundamental-theorem-absolutely-continuous`, and the sum over the intervals of a partition gives the other inequality. The second equation is {prf:ref}`thm-area-formula`, because
$Jf=|f'|$ and $\sigma_1=\mathcal{H}^1$. If $f$ is injective on $[a,b)$, then $N(f,[a,b],y)$ is $1$ for all $y\in f([a,b])$, except perhaps for $y=f(b)$. One point has measure zero for $\mathcal{H}^1$.
:::

:::{prf:corollary} Area of a graph
:label: cor-area-of-graphs

Let $p\geq1$ be an integer, let $g\colon\Omega\to\mathbb{R}^p$ be locally Lipschitz, and let $A\subseteq\Omega$ be measurable. Then

$$
\sigma_k\big(\{(x,g(x)):x\in A\}\big)=\int_A\sqrt{\det\big(I+Dg(x)^*Dg(x)\big)}\,d\lambda_k(x) .
$$

For $p=1$ the integrand is $\sqrt{1+|\nabla g(x)|^2}$.
:::

:::{prf:proof}
The map $f(x)=(x,g(x))$ is locally Lipschitz and injective, and $\langle Df(x)v,Df(x)w\rangle=\langle v,w\rangle+\langle Dg(x)v,Dg(x)w\rangle$. So
$Df(x)^*Df(x)=I+Dg(x)^*Dg(x)$ at the points where $g$ is differentiable, and the claim is {prf:ref}`thm-area-formula`. For $p=1$ see {prf:ref}`prop-properties-of-jacobians`(5).
:::

:::{prf:corollary} Surface measure and Hausdorff measure
:label: cor-surface-measure-is-hausdorff-measure

Let $n\geq2$ be an integer.

1. Let $U\subseteq\mathbb{R}^n$ be a Lipschitz domain. The surface measure of $\partial U$ in {prf:ref}`def-surface-measure` is the restriction of $\sigma_{n-1}$ to the Borel
   subsets of $\partial U$.
1. Let $S$ be the unit sphere of $\mathbb{R}^n$. The surface measure of $S$ that belongs to $\lambda_n$ in {prf:ref}`def-surface-measure-of-unit-sphere` is the restriction of $\sigma_{n-1}$ to
   the Borel subsets of $S$. In particular a sphere of radius $r>0$ in $\mathbb{R}^n$ has the measure $n\,\omega_nr^{n-1}$ for $\sigma_{n-1}$.
:::

:::{prf:proof}
(1) Let $T$, $\gamma$, $r$, and $h$ form a Lipschitz chart of $U$ with the cylinder $V$, let $B\subseteq V\cap\partial U$ be a Borel set, and let $C$ be the set of the points $x'\in\mathbb{R}^{n-1}$ with
$|x'|<r$ and $\tau(x')=T(x',\gamma(x'))\in B$. Then $B=\tau(C)$. The rigid motion $T$ does not change $\sigma_{n-1}$. So {prf:ref}`cor-area-of-graphs` gives

$$
\sigma_{n-1}(B)=\int_C\sqrt{1+|\nabla\gamma|^2}\,d\lambda_{n-1} .
$$

By {prf:ref}`thm-pointwise-and-weak-gradient` it does not matter here if $\nabla\gamma$ is the gradient or the weak gradient. By {prf:ref}`prop-surface-measure`(1) the right side is the surface measure of $B$. Countably many
cylinders of this kind cover $\partial U$. So the two measures agree on all Borel subsets of $\partial U$.

(2) Let $\sigma$ be the surface measure of $S$ that belongs to $\lambda_n$. The open half-spheres $\{x\in S:x_i>0\}$ and $\{x\in S:x_i<0\}$ for $1\leq i\leq n$ cover $S$, and permutations of the coordinates and
reflections do not change the two measures. So it is sufficient to consider a Borel set $B$ of points $x\in S$ with $x_n>0$. Let $\psi(u)=(u,\sqrt{1-|u|^2})$ for $u\in\mathbb{R}^{n-1}$ with $|u|<1$, and let $C=\psi^{-1}(B)$. The map
$\Phi(s,u)=s\,\psi(u)$ is an injective map of class $C^1$ on $(0,1)\times\{|u|<1\}$. The columns of the matrix of its derivative at $(s,u)$ are $\psi(u)$ and the vectors $s\,\partial_i\psi(u)$. Since $|\psi|=1$, the vector
$\psi(u)$ is orthogonal to all $\partial_i\psi(u)$. So the square of the determinant is the determinant of the matrix of the scalar products of the columns, which is $s^{2(n-1)}J\psi(u)^2$. By the change of variables

$$
\begin{aligned}
\sigma(B)&=n\,\lambda_n\big(\Phi((0,1)\times C)\big)=n\int_0^1s^{n-1}\,ds\int_CJ\psi\,d\lambda_{n-1}\\
&=\int_CJ\psi\,d\lambda_{n-1}=\sigma_{n-1}(B) .
\end{aligned}
$$

The last equation is {prf:ref}`thm-area-formula`. By {prf:ref}`thm-integration-in-polar-coordinates`(1) we have $\sigma(S)=n\,\omega_n$, and {prf:ref}`thm-hausdorff-measure-holder-images`(4) gives the
measure of a sphere of radius $r$.
:::

:::{prf:example} Surfaces of revolution
:label: ex-surfaces-of-revolution

Let $I\subseteq\mathbb{R}$ be an open interval, and let $\varrho\colon I\to(0,\infty)$ and $\zeta\colon I\to\mathbb{R}$ be locally Lipschitz functions such that $t\mapsto(\varrho(t),\zeta(t))$ is
injective. The surface

$$
M=\{(\varrho(t)\cos s,\ \varrho(t)\sin s,\ \zeta(t)):t\in I,\ s\in\mathbb{R}\}\subseteq\mathbb{R}^3
$$

has the area

$$
\sigma_2(M)=2\pi\int_I\varrho(t)\sqrt{\varrho'(t)^2+\zeta'(t)^2}\,dt .
$$

1. For $\varrho(t)=r\cos t$ and $\zeta(t)=r\sin t$ this shows that the part of a sphere of radius $r$ between two parallel planes that meet the sphere and have the distance $h$ has the area $2\pi rh$. The whole sphere has the area $4\pi r^2$.
1. The lateral surface $\{(x,y,z):z=c\sqrt{x^2+y^2},\ 0<x^2+y^2<r^2\}$ of a cone has the area $\pi r^2\sqrt{1+c^2}$.
1. Let $0<r<R$. The torus that is described by a circle of radius $r$ whose centre moves on a circle of radius $R$ has the area $4\pi^2Rr$.
:::

:::{prf:proof}
Let $f(s,t)$ be the point of $M$ in the formula. The map $f$ is locally Lipschitz on $\mathbb{R}\times I$, and it is injective on $(0,2\pi)\times I$. The points of $M$ that are not in $f((0,2\pi)\times I)$ lie in
$f(\{0\}\times I)$, and this set has measure zero for $\sigma_2$ by {prf:ref}`lem-images-of-lipschitz-maps`(1). At almost every point we have

$$
\partial_sf=(-\varrho\sin s,\ \varrho\cos s,\ 0),\qquad\partial_tf=(\varrho'\cos s,\ \varrho'\sin s,\ \zeta') .
$$

These vectors are orthogonal, and so $Jf=|\partial_sf||\partial_tf|=\varrho\sqrt{\varrho'^2+\zeta'^2}$. {prf:ref}`thm-area-formula` gives the formula.

(1) The integrand is $r^2\cos t$, and the integral over $t_1<t<t_2$ is $r(\zeta(t_2)-\zeta(t_1))$. Circles and points have measure zero for $\sigma_2$. (2) We take $\varrho(t)=t$ and
$\zeta(t)=ct$ for $0<t<r$. (3) We take $\varrho(t)=R+r\cos t$ and $\zeta(t)=r\sin t$ for $0<t<2\pi$. The points with $t=0$ form a circle, which has measure zero. The integral
of $(R+r\cos t)\,r$ is $2\pi Rr$.
:::

The map $f(t)=(\cos t,\sin t)$ on $[0,4\pi]$ is a simple example with multiplicities. The integral of $Jf=1$ is $4\pi$, almost every point of the unit circle has two preimages, and the circle has the length $2\pi$.

% history

For two variables, Rademacher showed in 1919 that a map satisfying the hypothesis of his theorem
on differentiability changes areas near almost every point by the absolute value of its Jacobian,
and he deduced a formula for the transformation of double integrals (§6, Satz III, and §9, Satz VI
of {cite}`Rademacher1919`).

The area formula for Lipschitz maps with multiplicities is a theorem in Federer's book of 1969,
with the lemma on the approximation by linear maps (3.2.2–3.2.5 of {cite}`Federer1969`). He writes
that his way to deal with the critical points, by the map $x\mapsto(f(x),\varepsilon x)$, is new
(p. 207 of {cite}`Federer1969`). Evans and Gariepy follow lectures of Hardt, whose proof goes back
to Federer (p. 142 of {cite}`EvansGariepy2015`). The proof on this page is close to theirs
(Section 3.3 of {cite}`EvansGariepy2015`). Maggi treats the critical points in another way: the
image of a small ball about such a point lies near a disc of smaller dimension, and has small
measure (Theorem 8.7 of {cite}`Maggi2012`).

Fremlin proves the formula for injective maps on measurable sets that have a derivative relative
to the set at every point, and he computes with it the normalised Hausdorff measure of a sphere
(265E–265G of {cite}`Fremlin2003`). Federer also has a formula for maps on rectifiable sets
(3.2.20 of {cite}`Federer1969`). Such sets are not treated on this page.

% formalisation-note

The formalisation links on this page point to Mathlib, to the files `Mathlib/Analysis/InnerProductSpace/NormDet.lean` (by Weiyi Wang),
`Mathlib/MeasureTheory/Function/Jacobian.lean` (by Sébastien Gouëzel), and `Mathlib/LinearAlgebra/CrossProduct.lean` (by Martin Dvorak, Kyle Miller, and Eric Wieser), and to Tau Ceti, to the
files in `TauCeti/MeasureTheory/Function/AreaFormula` and to other files that are named in the links (by the Tau Ceti contributors). The area formula for locally Lipschitz maps on open sets is in
`TauCeti/Geometry/Manifold/Riemannian/VolumeDensity/AreaFormula.lean`, for maps to a Riemannian manifold. In both libraries the Jacobian of a linear map is called
`LinearMap.normDet`, and the measure is the multiple `euclideanHausdorffMeasure` of the Hausdorff measure, which is normalised so that it agrees with Lebesgue measure on
Euclidean spaces.
