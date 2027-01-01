(sec-rademacher-theorem)=
# Rademacher's theorem

Rademacher's theorem says that a Lipschitz map from $\mathbb{R}^n$ to $\mathbb{R}^m$ is differentiable at almost every point. For $n=1$ this
is a special case of Lebesgue's theorem on functions of bounded variation. For $n\geq2$ the partial derivatives exist almost everywhere for the same
reason, but the existence of the derivative needs a further argument, because it is a statement about all directions at the same time.

This page contains, as its main results, Rademacher's theorem ({prf:ref}`thm-rademacher`), the fact that the derivative of a locally
Lipschitz function is also its weak gradient ({prf:ref}`thm-pointwise-and-weak-gradient`), and the differentiability almost everywhere of the
functions of the Sobolev spaces $W^{1,p}$ with $p>n$ ({prf:ref}`thm-differentiability-of-sobolev-functions`).

The proof of the first theorem has three steps: directional derivatives exist almost everywhere
({prf:ref}`lem-directional-derivatives-of-lipschitz-functions`), they depend linearly on the direction
({prf:ref}`lem-linearity-of-directional-derivatives`), and a dense set of directions is sufficient
({prf:ref}`lem-differentiability-from-dense-directions`). The page also contains Lipschitz maps on arbitrary subsets of $\mathbb{R}^n$
({prf:ref}`cor-lipschitz-maps-on-subsets`), the derivative on level sets ({prf:ref}`cor-derivatives-on-level-sets`), the points where the
distance to a closed set is differentiable ({prf:ref}`prop-differentiability-of-distance-functions`), and examples which show that
the theorem cannot be improved in some directions ({prf:ref}`ex-limits-of-rademacher-theorem`).

**Conventions.** On this page $m,n\geq1$ are integers, $\Omega\subseteq\mathbb{R}^n$ is a nonempty open set, $|x|$ is the Euclidean norm, and
$\langle x,y\rangle$ is the scalar product. The open ball with centre $x$ and radius $r$ is $B(x,r)$, and $\omega_n$ is the measure of
$B(0,1)$. Null sets, and the words “almost every”, refer to Lebesgue measure $\lambda_n$. The derivative of a map $f$ into $\mathbb{R}^m$ at a point $x$ is the
linear map $Df(x)\colon\mathbb{R}^n\to\mathbb{R}^m$ of {prf:ref}`def-differentiability-normed-spaces`, and

$$
D_vf(x)=\lim_{t\to0}\frac{f(x+tv)-f(x)}t
$$

is the derivative in the direction $v\in\mathbb{R}^n$, if this limit exists. For a real function $f$ whose partial derivatives exist at $x$ let
$\nabla f(x)=(\partial_1f(x),\dots,\partial_nf(x))$. If $f$ is differentiable at $x$, then $Df(x)v=\langle\nabla f(x),v\rangle$.

(sec-rad-theorem)=
## The theorem

:::{prf:lemma} Directional derivatives of Lipschitz functions
:label: lem-directional-derivatives-of-lipschitz-functions

Let $f\colon\mathbb{R}^n\to\mathbb{R}$ be $L$-Lipschitz, and let $v\in\mathbb{R}^n$. The set of the points $x$ at which $D_vf(x)$ exists is a Borel set
whose complement is a null set. On this set $D_vf$ is a Borel function with $|D_vf|\leq L|v|$.
:::

:::{prf:proof}
For $v=0$ the claim is clear. Let $v\neq0$, and for $t\neq0$ let $q_t(x)=\frac1t(f(x+tv)-f(x))$. Then $|q_t|\leq L|v|$, and $q_t(x)$ is a continuous
function of $x$ and of $t\neq0$. So the functions

$$
\overline{D}(x)=\lim_{k\to\infty}\ \sup_{\substack{t\in\mathbb{Q}\\0<|t|<1/k}}q_t(x)\qquad\text{and}\qquad
\underline{D}(x)=\lim_{k\to\infty}\ \inf_{\substack{t\in\mathbb{Q}\\0<|t|<1/k}}q_t(x)
$$

are Borel functions, and $D_vf(x)$ exists if and only if $\overline{D}(x)=\underline{D}(x)$. Hence the set $N$ of the points where it does not
exist is a Borel set.

We choose a bijective linear map $T\colon\mathbb{R}\times\mathbb{R}^{n-1}\to\mathbb{R}^n$ with $T(1,0)=v$. For $y\in\mathbb{R}^{n-1}$ the function
$\varphi_y(s)=f(T(s,y))=f(sv+T(0,y))$ on $\mathbb{R}$ is Lipschitz with the constant $L|v|$. By
{prf:ref}`cor-derivatives-of-functions-of-bounded-variation` it is differentiable at almost every $s$, and its derivative at $s$ is
$D_vf(T(s,y))$. So for every $y$ the set $\{s:T(s,y)\in N\}$ is a null set. By {prf:ref}`prop-null-sets-in-products`(1) the set
$T^{-1}(N)$ is a null set, and by {prf:ref}`prop-null-sets-and-linear-maps`(1) so is $N$.
:::

:::{prf:lemma} Linearity in the direction
:label: lem-linearity-of-directional-derivatives

Let $f\colon\mathbb{R}^n\to\mathbb{R}$ be Lipschitz, and let $v\in\mathbb{R}^n$. Then

$$
D_vf(x)=\langle\nabla f(x),v\rangle\qquad\text{for almost every }x\in\mathbb{R}^n .
$$

Moreover, $\nabla f$ is the weak gradient of $f$.
:::

:::{prf:proof}
Let $L$ be a Lipschitz constant of $f$. By {prf:ref}`lem-directional-derivatives-of-lipschitz-functions`, applied to $v$ and to the vectors of the
standard basis, $D_vf$ and $\nabla f$ are defined almost everywhere and are bounded and measurable. Let $\zeta\in C_c^\infty(\mathbb{R}^n)$. The invariance
of $\lambda_n$ under translations gives

$$
\int\frac{f(x+tv)-f(x)}t\,\zeta(x)\,dx=-\int f(x)\,\frac{\zeta(x)-\zeta(x-tv)}t\,dx\qquad\text{for }t\neq0 .
$$

We let $t$ tend to $0$ along the numbers $1/k$. The integrand on the left is bounded by $L|v||\zeta|$. The integrand on the right is $0$
outside of a fixed compact set for $|t|\leq1$, and it is bounded by $|f||v|\sup|\nabla\zeta|$. So by dominated convergence

$$
\int D_vf\,\zeta\,dx=-\int f\,D_v\zeta\,dx=-\sum_{i=1}^nv_i\int f\,\partial_i\zeta\,dx .
$$

For the vectors of the standard basis this says that $\int\partial_if\,\zeta\,dx=-\int f\,\partial_i\zeta\,dx$ for all $i$. So $\nabla f$ is the weak
gradient, and for our $v$ we get

$$
\int\big(D_vf-\langle\nabla f,v\rangle\big)\,\zeta\,dx=0\qquad\text{for all }\zeta\in C_c^\infty(\mathbb{R}^n).
$$

By {prf:ref}`lem-fundamental-lemma-calculus-variations` the function $D_vf-\langle\nabla f,v\rangle$ is $0$ almost everywhere.
:::

:::{prf:lemma} A dense set of directions
:label: lem-differentiability-from-dense-directions

Let $f\colon\Omega\to\mathbb{R}^m$ be Lipschitz on a ball $B(x,r)\subseteq\Omega$. Let $S$ be a dense subset of the unit sphere of $\mathbb{R}^n$, and let
$T\colon\mathbb{R}^n\to\mathbb{R}^m$ be a linear map such that

$$
\lim_{t\to0,\,t>0}\frac{f(x+tv)-f(x)}t=T(v)\qquad\text{for every }v\in S .
$$

Then $f$ is differentiable at $x$ with $Df(x)=T$.
:::

:::{prf:proof}
Let $L$ be a Lipschitz constant of $f$ on $B(x,r)$, and let $\varepsilon>0$. The unit sphere is compact, and the open balls with radius $\varepsilon$ and
centres in $S$ cover it. So there are $v_1,\dots,v_N\in S$ such that every unit vector $v$ satisfies $|v-v_j|<\varepsilon$ for some $j$. We choose
$\delta\in(0,r)$ with

$$
|f(x+tv_j)-f(x)-tT(v_j)|\leq\varepsilon t\qquad\text{for }0<t<\delta\text{ and all }j .
$$

Let $0<|y-x|<\delta$. We write $y=x+tv$ with $t=|y-x|$ and $|v|=1$, and we choose $j$ with $|v-v_j|<\varepsilon$. Then

$$
\begin{aligned}
|f(y)-f(x)-T(y-x)|&\leq|f(x+tv)-f(x+tv_j)|\\
&\quad+|f(x+tv_j)-f(x)-tT(v_j)|+t|T(v_j-v)|\\
&\leq(L+1+\|T\|)\,\varepsilon\,|y-x| .
\end{aligned}
$$

Since $\varepsilon$ is arbitrary, this is the claim.
:::

:::{prf:theorem} Rademacher's theorem
:label: thm-rademacher

Let $f\colon\Omega\to\mathbb{R}^m$ be locally Lipschitz. Then $f$ is differentiable at almost every point of $\Omega$. The set $G$ of the points at which
$f$ is differentiable is a Borel set, and $Df$ is a Borel map on $G$. If $f$ is $L$-Lipschitz on an open set $U\subseteq\Omega$, then
$\|Df(x)\|\leq L$ for all $x\in U\cap G$.
:::

:::{prf:proof}
The set $\Omega$ is the union of countably many open balls on each of which $f$ is Lipschitz, and a map into $\mathbb{R}^m$ is differentiable at a
point if and only if its coordinate functions are. A real Lipschitz function on a ball is the restriction of a Lipschitz function on
$\mathbb{R}^n$ by {prf:ref}`thm-lipschitz-extension`(1). So for the first two claims we may assume that $f$ is a Lipschitz function from
$\mathbb{R}^n$ to $\mathbb{R}$.

Let $S$ be a countable dense subset of the unit sphere. By {prf:ref}`lem-linearity-of-directional-derivatives` almost every $x$ has the
property that $\nabla f(x)$ exists and $D_vf(x)=\langle\nabla f(x),v\rangle$ for all $v\in S$. By {prf:ref}`lem-differentiability-from-dense-directions`
the function $f$ is differentiable at each of these points.

By {prf:ref}`lem-directional-derivatives-of-lipschitz-functions` the set $G_0$ of the points where all partial derivatives exist is a Borel set, and
$\nabla f$ is a Borel map on it. The function $f$ is differentiable at $x$ if and only if $x\in G_0$ and

$$
\lim_{k\to\infty}\ \sup_{\substack{h\in\mathbb{Q}^n\\0<|h|<1/k}}\frac{|f(x+h)-f(x)-\langle\nabla f(x),h\rangle|}{|h|}=0 ,
$$

because the quotient is a continuous function of $h\neq0$. The left side is a limit of suprema of countably many Borel functions on $G_0$. So $G$ is a Borel
set. For the last claim we have $|Df(x)v|=\lim_{t\to0}|f(x+tv)-f(x)|/|t|\leq L|v|$.
:::

The theorem holds in particular for Lipschitz maps from $\mathbb{R}^n$ to $\mathbb{R}^m$. For arbitrary subsets of $\mathbb{R}^n$ it has the following form.

:::{prf:corollary} Lipschitz maps on subsets
:label: cor-lipschitz-maps-on-subsets

Let $A\subseteq\mathbb{R}^n$ be an arbitrary set, and let $f\colon A\to\mathbb{R}^m$ be Lipschitz.

1. There is a Lipschitz map $F\colon\mathbb{R}^n\to\mathbb{R}^m$ with $F=f$ on $A$. For almost every $x\in A$ there is a linear map $T\colon\mathbb{R}^n\to\mathbb{R}^m$ with

   $$
   \lim_{\substack{y\to x\\y\in A,\,y\neq x}}\frac{|f(y)-f(x)-T(y-x)|}{|y-x|}=0 ,
   $$

   and $T=DF(x)$ has this property.
1. For almost every $x\in A$ there is at most one linear map $T$ with this property.
:::

:::{prf:proof}
(1) For empty $A$ there is nothing to show. The map $F$ exists by {prf:ref}`thm-lipschitz-extension`(1), applied to the coordinate functions. At the points $x\in A$
at which $F$ is differentiable, $T=DF(x)$ has the property.

(2) By {prf:ref}`cor-differentiation-along-balls`(1) almost every $x\in A$ has the property that
$\lambda_n^*(A\cap\overline{B}(w_j,\delta_j))/\lambda_n(\overline{B}(w_j,\delta_j))\to1$ for all sequences of points $w_j$ and of numbers $\delta_j>0$ with $\delta_j\to0$ for
which $|x-w_j|/\delta_j$ is bounded. Let $x$ be such a point, and suppose that two different linear maps $T$ and $T'$ have the property in (1). Then
there are a unit vector $v$ and numbers $c>0$ and $\varrho\in(0,1)$ such that $|(T-T')(u)|\geq c$ for all $u$ with $|u-v|\leq\varrho$. We take
$w_j=x+v/j$ and $\delta_j=\varrho/j$. For large $j$ there is a point $y_j\in A\cap\overline{B}(w_j,\delta_j)$. For $u_j=j(y_j-x)$ we have $|u_j-v|\leq\varrho$, and so
$0<|y_j-x|\leq2/j$ and

$$
|(T-T')(y_j-x)|=\frac1j|(T-T')(u_j)|\geq\frac cj\geq\frac c2|y_j-x| .
$$

But the sum of the two limits in (1), for $T$ and for $T'$, shows that $|(T-T')(y-x)|/|y-x|$ tends to $0$ for $y\to x$ in $A$. This is a contradiction.
:::

So a Lipschitz map $f$ on a subset $A$ has at almost every point of $A$ a well-defined derivative relative to $A$, and it is equal to the
derivative of every Lipschitz extension of $f$.

(sec-rad-weak-derivatives)=
## Weak derivatives

Weak derivatives are defined on [](#sec-sobolev-spaces).

:::{prf:theorem} Pointwise and weak gradient
:label: thm-pointwise-and-weak-gradient

Let $f\colon\Omega\to\mathbb{R}$ be locally Lipschitz. Then $f$ is weakly differentiable on $\Omega$, and its weak gradient is equal almost everywhere to the map
$x\mapsto\nabla f(x)$, which is defined at the points where $f$ is differentiable.
:::

:::{prf:proof}
The map $\nabla f$ is measurable and locally bounded by {prf:ref}`thm-rademacher`. Let $\zeta\in C_c^\infty(\Omega)$. The support of $\zeta$ is covered by finitely
many open balls $B_1,\dots,B_k\subseteq\Omega$ on which $f$ is Lipschitz. By {prf:ref}`thm-lipschitz-extension`(1) there are Lipschitz functions $F_j$ on $\mathbb{R}^n$
with $F_j=f$ on $B_j$. Then $\nabla F_j=\nabla f$ almost everywhere on $B_j$. By {prf:ref}`lem-smooth-partition-of-unity` there are functions
$\zeta_j\in C_c^\infty(B_j)$ with $\sum_j\zeta_j=1$ on the support of $\zeta$. By {prf:ref}`lem-linearity-of-directional-derivatives`, applied to the functions $F_j$,

$$
\int_\Omega f\,\partial_i\zeta\,dx=\sum_{j=1}^k\int F_j\,\partial_i(\zeta\zeta_j)\,dx=-\sum_{j=1}^k\int\partial_iF_j\,\zeta\zeta_j\,dx
=-\int_\Omega\partial_if\,\zeta\,dx .
$$
:::

Conversely, a weakly differentiable function whose weak gradient is bounded on every compact subset of $\Omega$ is equal almost everywhere to a locally
Lipschitz function, by {prf:ref}`thm-sobolev-lipschitz`(1), applied to balls.

:::{prf:theorem} Differentiability of Sobolev functions
:label: thm-differentiability-of-sobolev-functions

Let $n<p\leq\infty$, and let $u$ be a weakly differentiable function on $\Omega$ such that $u$ and $|\nabla u|$ belong to $L^p(K)$ for every
compact set $K\subseteq\Omega$. Then $u$ is equal almost everywhere to a unique continuous function on $\Omega$, and this function is
differentiable at almost every $x\in\Omega$, with the weak gradient $\nabla u(x)$ as its gradient.
:::

:::{prf:proof}
Every compact set has finite measure. So for $p=\infty$ the hypothesis holds also for $p=n+1$, and we may assume that $p<\infty$. For every open ball $B$ whose closure is
contained in $\Omega$ we have $u\in W^{1,p}(B)$. By {prf:ref}`thm-morrey-inequality` the function $u$ has a continuous representative on $B$. Two
continuous functions that are equal almost everywhere on an open set are equal there. So the representatives for different balls agree
on the intersections, and together they form the unique continuous representative on $\Omega$. We denote it by $u$ too.

For every $q\in\mathbb{Q}^n$ the function $|\nabla u-q|^p$ is locally integrable. By {prf:ref}`cor-differentiation-along-balls`, applied to the
restrictions of these functions to balls, almost every $x\in\Omega$ satisfies

$$
\lim_{r\to0}\frac1{\omega_nr^n}\int_{B(x,r)}|\nabla u(z)-q|^p\,dz=|\nabla u(x)-q|^p\qquad\text{for all }q\in\mathbb{Q}^n .
$$

Since $|\nabla u(z)-\nabla u(x)|^p\leq2^{p-1}(|\nabla u(z)-q|^p+|q-\nabla u(x)|^p)$ and $|\nabla u(x)-q|$ can be made arbitrarily small, these
points satisfy

$$
\varepsilon(r):=\frac1{\omega_nr^n}\int_{B(x,r)}|\nabla u(z)-\nabla u(x)|^p\,dz\to0\qquad\text{for }r\to0 .
$$

Let $x$ be such a point, let $y\neq x$, and let $r=|y-x|$ be so small that the closure of $B(x,3r)$ is contained in $\Omega$. The function

$$
g(z)=u(z)-u(x)-\langle\nabla u(x),z-x\rangle
$$

belongs to $W^{1,p}(B(x,3r))$, it is continuous, and its weak gradient is $\nabla u-\nabla u(x)$. The closed ball of radius $2r$ about $x$ is contained in $B(x,3r)$, and
$g(x)=0$. So {prf:ref}`thm-morrey-inequality`(1), for the open set $B(x,3r)$, gives a constant $C$, which depends only on $n$ and $p$, with

$$
|g(y)|\leq C\Big(\int_{B(x,3r)}|\nabla u(z)-\nabla u(x)|^p\,dz\Big)^{1/p}r^{1-n/p}=C\,(3^n\omega_n)^{1/p}\,\varepsilon(3r)^{1/p}\,r .
$$

The factor of $r$ on the right tends to $0$ for $y\to x$. This means that $u$ is differentiable at $x$ with the gradient $\nabla u(x)$.
:::

For $p=\infty$ this gives Rademacher's theorem again, because a real function that is Lipschitz on a ball is weakly differentiable there with a bounded weak
gradient by {prf:ref}`thm-sobolev-lipschitz`(2).

(sec-rad-level-sets)=
## Level sets and distance functions

:::{prf:corollary} Derivatives on level sets
:label: cor-derivatives-on-level-sets

Let $f,g\colon\Omega\to\mathbb{R}^m$ be locally Lipschitz.

1. We have $Df(x)=Dg(x)$ for almost every $x$ in the set $\{f=g\}$. In particular $Df(x)=0$ for almost every $x$ in $\{f=c\}$, for every $c\in\mathbb{R}^m$.
1. Let $m=n$, let $\Omega'\subseteq\mathbb{R}^n$ be open, let $k\colon\Omega'\to\mathbb{R}^n$ be locally Lipschitz, and let $Y$ be the set of the
   points $x\in\Omega$ with $f(x)\in\Omega'$ and $k(f(x))=x$. For almost every $x\in Y$ the map $f$ is differentiable at $x$, the map $k$ is
   differentiable at $f(x)$, and $Dk(f(x))$ and $Df(x)$ are inverse to each other.
:::

:::{prf:proof}
(1) Let $A$ be the intersection of $\{f=g\}$ with a ball on which $f$ and $g$ are Lipschitz. At the points of $A$ where $f$ and $g$ are differentiable, the
linear maps $Df(x)$ and $Dg(x)$ both have the property in {prf:ref}`cor-lipschitz-maps-on-subsets`(1) for the same map on $A$. By item (2) of
that corollary they are equal for almost every $x\in A$. Countably many such balls cover $\Omega$. The second claim is the case of a constant map $g$.

(2) Let $N'$ be the set of the points of $\Omega'$ at which $k$ is not differentiable. It is a null set. By
{prf:ref}`thm-normalised-hausdorff-measure-and-lebesgue-measure` the null sets of $\mathbb{R}^n$ are the sets of $n$-dimensional Hausdorff measure $0$, and
by {prf:ref}`thm-hausdorff-measure-holder-images`(1) a Lipschitz map carries such sets to such sets. Since $k$ is Lipschitz on each of countably many balls that cover
$\Omega'$, the set $k(N')$ is a null set too. If $x\in Y$ and $f(x)\in N'$, then $x=k(f(x))\in k(N')$. So for almost every
$x\in Y$ the map $f$ is differentiable at $x$ and $k$ is differentiable at $f(x)$. By the chain rule, the locally Lipschitz map $k\circ f$ on the open set
$f^{-1}(\Omega')$ has the derivative $Dk(f(x))\circ Df(x)$ at these points. It is equal to the identity map on $Y$, and so by (1) the derivative is the identity map for almost every
$x\in Y$.
:::

:::{prf:proposition} Differentiability of distance functions
:label: prop-differentiability-of-distance-functions

Let $A\subseteq\mathbb{R}^n$ be a nonempty closed set, and let $d(x)=\min\{|x-a|:a\in A\}$ for $x\in\mathbb{R}^n$.

1. Let $x\notin A$. The function $d$ is differentiable at $x$ if and only if there is only one point $p\in A$ with $|x-p|=d(x)$. In this case

   $$
   \nabla d(x)=\frac{x-p}{|x-p|} .
   $$

1. The function $d$ is $1$-Lipschitz, and it is differentiable at almost every point. We have $|\nabla d|=1$ almost everywhere on $\mathbb{R}^n\setminus A$, and
   $\nabla d(x)=0$ at every point $x\in A$ at which $d$ is differentiable. In particular almost every point of $\mathbb{R}^n$ has only one nearest point in $A$.
:::

:::{prf:proof}
The minimum exists, because the points of $A$ in a closed ball about $x$ form a compact set. For $x,y\in\mathbb{R}^n$ and $a\in A$ we have
$d(x)\leq|x-a|\leq|x-y|+|y-a|$, and so $d(x)-d(y)\leq|x-y|$. Hence $d$ is $1$-Lipschitz.

(1) Let $d$ be differentiable at $x$, and let $p\in A$ with $|x-p|=d(x)$. For $0\leq t\leq1$ the point $x+t(p-x)$ has the distance $(1-t)|x-p|$ from
$p$, and so $d(x+t(p-x))\leq(1-t)d(x)$. It follows that

$$
\langle\nabla d(x),p-x\rangle\leq-d(x)=-|p-x| .
$$

Since $|\nabla d(x)|\leq1$, the case of equality in the Cauchy–Schwarz inequality gives $\nabla d(x)=(x-p)/|x-p|$. So $p=x-d(x)\nabla d(x)$ is determined by $x$.

Now let $p$ be the only point of $A$ with $|x-p|=d(x)$, and let $u=(x-p)/|x-p|$. For $h\in\mathbb{R}^n$ let $p_h\in A$ be a point with
$|x+h-p_h|=d(x+h)$. Then $p_h\to p$ for $h\to0$. Otherwise there would be a sequence $h_j\to0$ for which $p_{h_j}$ converges to a point $p'\neq p$, because these points are
bounded; then $p'\in A$ and $|x-p'|=\lim_jd(x+h_j)=d(x)$, which is a contradiction. The norm is differentiable at $x-p\neq0$ with the gradient $u$, and so

$$
d(x+h)\leq|x+h-p|=d(x)+\langle u,h\rangle+o(|h|)\qquad\text{for }h\to0 .
$$

Let $u_h=(x-p_h)/|x-p_h|$. Then $u_h\to u$. Since $|a|\geq\langle u_h,a\rangle$ for all $a\in\mathbb{R}^n$, we get

$$
\begin{aligned}
d(x+h)=|x-p_h+h|&\geq\langle u_h,x-p_h\rangle+\langle u_h,h\rangle\\
&=|x-p_h|+\langle u_h,h\rangle\geq d(x)+\langle u,h\rangle-|u_h-u||h| .
\end{aligned}
$$

Both estimates together show that $d$ is differentiable at $x$ with the gradient $u$.

(2) By {prf:ref}`thm-rademacher` the function $d$ is differentiable almost everywhere. So (1) gives the claims on $\mathbb{R}^n\setminus A$. At a point of
$A$ the function $d$ has its least value $0$, and so its derivative at this point is $0$ if it exists. A point of $A$ is its own nearest point.
:::

:::{prf:example} Limits of Rademacher's theorem
:label: ex-limits-of-rademacher-theorem

1. For every null set $N\subseteq\mathbb{R}$ there is a $1$-Lipschitz function $f\colon\mathbb{R}\to\mathbb{R}$ that is not differentiable at any point
   of $N$. So for $n=1$ the null sets in the theorem cannot be replaced by a smaller class of sets.
1. The map $f\colon[0,1]\to L^1([0,1])$ with $f(t)=1_{[0,t]}$ satisfies $\|f(s)-f(t)\|_1=|s-t|$, and it is not differentiable at any point. So
   the theorem does not hold for maps with values in arbitrary Banach spaces.
:::

:::{prf:proof}
(1) We construct open sets $G_1\supseteq G_2\supseteq\cdots\supseteq N$. Let $G_1$ be an open set with $N\subseteq G_1$ and $\lambda_1(G_1)\leq1$. If $G_k$ is
defined, we choose for every connected component $I$ of $G_k$, which is a bounded open interval, an open set $U_I$ with $N\cap I\subseteq U_I\subseteq I$ and
$\lambda_1(U_I)\leq2^{-k}\lambda_1(I)$. Let $G_{k+1}$ be the union of the sets $U_I$. Then $\lambda_1(G_{k+1})\leq2^{-k}$. Let $g$ be the function that is $1$ on the sets
$G_k\setminus G_{k+1}$ with odd $k$ and $0$ at all other points, and let $f(x)=\int_0^xg\,d\lambda_1$. This is a $1$-Lipschitz function.

Let $x\in N$, and let $I_k=(a_k,b_k)$ be the component of $G_k$ that contains $x$. Its length is at most $2^{1-k}$. On $I_k\setminus G_{k+1}$ the function $g$ is constant
with the value $1$ for odd $k$ and $0$ for even $k$, and $\lambda_1(I_k\cap G_{k+1})\leq2^{-k}\lambda_1(I_k)$. So the quotient

$$
\frac{f(b_k)-f(a_k)}{b_k-a_k}
$$

is at least $1-2^{-k}$ for odd $k$ and at most $2^{-k}$ for even $k$. If $f$ were differentiable at $x$, these quotients would converge to
$f'(x)$, because

$$
\frac{f(b_k)-f(a_k)}{b_k-a_k}=\frac{b_k-x}{b_k-a_k}\cdot\frac{f(b_k)-f(x)}{b_k-x}+\frac{x-a_k}{b_k-a_k}\cdot\frac{f(x)-f(a_k)}{x-a_k}
$$

is a mean value of two difference quotients of $f$ at $x$. Hence $f$ is not differentiable at $x$.

(2) The equality is clear. Suppose that the quotients $q_h=\frac1h(f(t+h)-f(t))$ converge in $L^1([0,1])$ to a function $q$ for $h\to0$, $t+h\in[0,1]$. For every $\delta>0$ and
$|h|<\delta$ the function $q_h$ vanishes at all points $s$ with $|s-t|>\delta$. So $q$ vanishes almost everywhere on this set, and since $\delta$ is
arbitrary, $q=0$ almost everywhere. But $\|q_h\|_1=1$ for all $h\neq0$, which is a contradiction.
:::

The sets of the points at which a Lipschitz function on $\mathbb{R}$ is not differentiable are described in {prf:ref}`rem-nondifferentiability-sets`.
The map in (2) appears also after {prf:ref}`cor-derivatives-of-functions-of-bounded-variation`, on functions of one variable.
For $n\geq2$ the functions in $W^{1,n}(\mathbb{R}^n)$ need not have a continuous representative ({prf:ref}`ex-log-log-sobolev`). So the hypothesis $p>n$ in
{prf:ref}`thm-differentiability-of-sobolev-functions` cannot be replaced by $p\geq n$.

The product rule and the integration by parts for locally Lipschitz functions, the convergence of the difference quotients in $L^p$, and the
theorem of Stepanov, which weakens the hypothesis of Rademacher's theorem, are on [](#sec-gradients-of-lipschitz-functions).

% history

The theorem is in a paper of Rademacher of 1919, for functions of two variables (§3, Satz I of
{cite}`Rademacher1919`). The hypothesis there is weaker than a Lipschitz condition: the upper
limit of $|f(y)-f(x)|/|y-x|$ for $y\to x$ is finite and integrable as a function of $x$ on a
bounded domain. Rademacher used the theorem for the transformation of double integrals (§9, Satz
VI of {cite}`Rademacher1919`). The case of one variable is contained in Lebesgue's theorem that a
function of bounded variation has a derivative almost everywhere (no. 41 of {cite}`Lebesgue1910`).

The proof on this page, with test functions for the linearity in the direction, is the one in the
book of Evans and Gariepy (Theorem 3.2 of {cite}`EvansGariepy2015`). They ascribe it to Morrey and
took it from the lectures of Simon (p. 142 of {cite}`EvansGariepy2015`). Fremlin proves the
theorem by induction on the number of variables, for maps on arbitrary subsets of $\mathbb{R}^n$
(262Q of {cite}`Fremlin2003`). Maggi first obtains the weak gradient of a Lipschitz function, and
shows that the function is differentiable at the Lebesgue points of its weak gradient (Proposition
7.7 and Theorem 7.8 of {cite}`Maggi2012`).

{prf:ref}`ex-limits-of-rademacher-theorem`(1) is a simple case of a theorem of Zahorski of 1946,
which describes the sets of the points where a Lipschitz function of one variable has no
derivative (Theorem 3 of {cite}`Zahorski1946`).

In higher dimensions the corresponding question depends on the dimension of the target. From a theorem of Preiss of 1990 on Lipschitz
functions on Banach spaces {cite:p}`Preiss1990` it follows that for $n\geq2$ there is a null set in $\mathbb{R}^n$ that contains a point of
differentiability of every real Lipschitz function on $\mathbb{R}^n$, as Preiss and Speight report (Section 1 of {cite}`PreissSpeight2015`).
They proved in 2015 that for $n\geq2$ there is even a null set in $\mathbb{R}^n$ that contains a point of differentiability of every
Lipschitz map $\mathbb{R}^n\to\mathbb{R}^{n-1}$ (Theorem 1.1 of {cite}`PreissSpeight2015`). Together with results that had been announced by
Alberti, Csörnyei, and Preiss and by Csörnyei and Jones, this gives the complete answer: every null set of $\mathbb{R}^n$ is contained in
the exceptional set of a Lipschitz map $\mathbb{R}^n\to\mathbb{R}^m$ if and only if $m\geq n$ (Section 1 of {cite}`PreissSpeight2015`).

% formalisation-note

The formalisation links on this page point to Mathlib, to the file `Mathlib/Analysis/Calculus/Rademacher.lean` (by Sébastien
Gouëzel) and, for the measurability of the derivatives, to `LineDeriv/Measurable.lean` (by the same author) and `FDeriv/Measurable.lean` (by Sébastien Gouëzel and Yury Kudryashov) in the same directory. The bounds for the norms of the derivatives are in `LineDeriv/Basic.lean` (by Sébastien Gouëzel) and
`FDeriv/Basic.lean` (by Jeremy Avigad, Sébastien Gouëzel, and Yury Kudryashov) there, and the extension of Lipschitz maps is in
`Mathlib/Analysis/Normed/Module/FiniteDimension.lean` (by Sébastien Gouëzel). Other links point to
Tau Ceti (by the Tau Ceti contributors). There the files `Calculus/Rademacher.lean` and `Calculus/FDeriv/InfDist.lean`, and the files on Sobolev functions
`Sobolev/WeakDeriv/Lipschitz.lean` and `Sobolev/W1p/LevelSet.lean`, are in the directory `TauCeti/Analysis`. The gradient of the distance to a set is also treated in
`TauCeti/Geometry/Manifold/Riemannian/Gradient/DistanceToSet.lean`. The proof in Mathlib is the one of this page.
