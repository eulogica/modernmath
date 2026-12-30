(sec-rademacher-theorem)=
# Rademacher's theorem

A Lipschitz map between real normed spaces of finite dimension is differentiable at almost every point. For example, the function $|x|$ on
the real line has a derivative at every point except $0$, and the distance to a closed set in $\mathbb{R}^n$ is differentiable outside a
null set, however irregular the closed set is. For functions of one variable this is a consequence of Lebesgue's theorem on the derivatives
of monotone functions. For functions of several variables the theorem says more than that the partial derivatives exist: near almost every
point one linear map approximates the increments of the function in all directions at the same time. Therefore the difference quotients of a
Lipschitz function converge almost everywhere, and two Lipschitz functions can be integrated by parts if their product vanishes outside a
compact set.

This page contains, as its main results, Rademacher's theorem on the derivatives of locally Lipschitz maps ({prf:ref}`thm-rademacher`); the
convergence in $L^p$ of the difference quotients of a Lipschitz function that vanishes outside a compact set
({prf:ref}`cor-lipschitz-difference-quotients`); and Stepanov's theorem, which gives the derivative of an arbitrary map at almost all those
points near which its difference quotients are bounded ({prf:ref}`thm-stepanov`).

It also contains the lemma on directional derivatives from which Rademacher's theorem is deduced
({prf:ref}`lem-directional-derivatives-lipschitz-functions`); the gradient of a locally Lipschitz function as a weak gradient, with the
product rule and the integration by parts ({prf:ref}`prop-gradient-of-lipschitz-functions`); the derivatives of Lipschitz maps that are
defined on an arbitrary subset ({prf:ref}`cor-lipschitz-maps-on-subsets`); the gradient of the distance to a closed set
({prf:ref}`ex-gradient-of-the-distance`); and the converse of the theorem in dimension one, which says that for every null set of the real
line there is a Lipschitz function that is differentiable at none of its points ({prf:ref}`prop-nondifferentiability-on-null-sets`).

**Conventions.** On this page $n\geq1$ is an integer, $\lambda_n$ is Lebesgue measure on the Borel sets of $\mathbb{R}^n$, and $\int
f(x)\,dx$ is the integral with respect to it. We write $x\cdot y$ for the inner product and $|x|$ for the Euclidean norm on $\mathbb{R}^n$,
and $e_1,\dots,e_n$ for the standard basis. Statements about almost every point of $\mathbb{R}^n$ refer to $\lambda_n$. The distance of a
point $x$ of a metric space to a nonempty subset $A$ is $\operatorname{dist}(x,A)$. Differentiable maps and their derivatives $Df(x)$ are
those of {prf:ref}`def-differentiability-normed-spaces`. If $f$ is a real function on an open subset of $\mathbb{R}^n$ that is
differentiable at $x$, then its *gradient* $\nabla f(x)$ is the vector in $\mathbb{R}^n$ with $Df(x)h=h\cdot\nabla f(x)$ for all
$h\in\mathbb{R}^n$, and $\partial_if(x)=e_i\cdot\nabla f(x)$. A function that is defined almost everywhere is called measurable, or
integrable, if it is equal almost everywhere to a function with this property. A *test function* on an open set $U\subseteq\mathbb{R}^n$ is
an infinitely differentiable function $U\to\mathbb{R}$ with compact support contained in $U$. A real normed space $X$ of finite dimension is
a locally compact group with respect to addition, and a Haar measure on $X$ is a Haar measure on this group.

(sec-rademacher-directional)=
## Directional derivatives

A Lipschitz function can have all directional derivatives at a point without being differentiable there. For example, let $f(0)=0$ and
$f(x_1,x_2)=x_1^2x_2/(x_1^2+x_2^2)$ for $(x_1,x_2)\neq(0,0)$. This function is Lipschitz, since it is continuous and its partial derivatives
are bounded outside the origin. It satisfies $f(tv)=tf(v)$ for real $t$, so it has the directional derivative $f(v)$ at the origin in the
direction $v$. But $f$ is not linear, since $f(1,0)=f(0,1)=0$ and $f(1,1)=\frac12$. The third item of the following lemma says that for
every fixed direction $v$ the derivative in this direction is $\sum_iv_if'(x;e_i)$ at almost every point $x$. It is proved by integration
against test functions, since the derivatives of a test function depend linearly on the direction.

:::{prf:lemma} Directional derivatives of locally Lipschitz functions
:label: lem-directional-derivatives-lipschitz-functions

Let $n\geq1$, let $U\subseteq\mathbb{R}^n$ be open and not empty, let $f\colon U\to\mathbb{R}$ be locally Lipschitz, and let
$v\in\mathbb{R}^n$. Let $U_v$ be the set of the points $x\in U$ at which $f$ has a directional derivative

$$
f'(x;v)=\lim_{t\to0}\frac{f(x+tv)-f(x)}t\in\mathbb{R}.
$$

1. The set $U_v$ is a Borel set with $\lambda_n(U\setminus U_v)=0$, and $x\mapsto f'(x;v)$ is a Borel function on $U_v$. For every compact
   set $C\subseteq U$ there is a number $L$, which does not depend on $v$, with $|f'(x;v)|\leq L|v|$ for all $x\in C\cap U_v$.
1. Every test function $\varphi$ on $U$, that is, every infinitely differentiable function $\varphi\colon U\to\mathbb{R}$ with compact
   support contained in $U$, satisfies

   $$
     \int_Uf'(x;v)\,\varphi(x)\,dx=-\int_Uf(x)\,\varphi'(x;v)\,dx .
   $$
1. Almost every $x\in U$ belongs to $U_v\cap U_{e_1}\cap\dots\cap U_{e_n}$ and satisfies $f'(x;v)=\sum_{i=1}^nv_if'(x;e_i)$, where
   $v=(v_1,\dots,v_n)$.
:::

:::{prf:proof}
We use two consequences of compactness. Let $C\subseteq U$ be compact and not empty. There is $r>0$ such that the compact set
$C_r=\{x\in\mathbb{R}^n:\operatorname{dist}(x,C)\leq r\}$ is contained in $U$, and there is $L$ such that $f$ is $L$-Lipschitz on $C_r$
({prf:ref}`prop-locally-lipschitz`(3)).

(1) If $x\in C$, then $x+tv\in C_r$ for all sufficiently small $t$. Hence $|f'(x;v)|\leq L|v|$ if the derivative exists. This is the last
claim. For $v=0$ the other claims are trivial, so let $v\neq0$. For $k\geq1$ let $U_k$ be the open set of the points $x\in U$ that have a
distance greater than $|v|/k$ to $\mathbb{R}^n\setminus U$, with $U_k=\mathbb{R}^n$ if $U=\mathbb{R}^n$. For $0<|t|<1/k$ the function
$q_t(x)=\frac1t(f(x+tv)-f(x))$ is defined and continuous on $U_k$. For fixed $x\in U_k$ the value $q_t(x)$ depends continuously on $t$. So
the functions

$$
\overline q(x)=\inf_{j\geq k}\ \sup_{t\in\mathbb{Q},\,0<|t|<1/j}q_t(x),\qquad
\underline q(x)=\sup_{j\geq k}\ \inf_{t\in\mathbb{Q},\,0<|t|<1/j}q_t(x)
$$

are the upper and the lower limit of $q_t(x)$ as the real number $t$ tends to $0$. They are finite, because $f$ is Lipschitz near $x$, and
they are Borel functions on $U_k$ ({prf:ref}`prop-operations-on-measurable-functions`(3)). So $U_v\cap U_k=\{x\in U_k:\overline
q(x)=\underline q(x)\}$ is a Borel set by item (2) of the same proposition, and $f'(\cdot;v)$ is equal to $\overline q$ on it. Since $U$ is
the union of the sets $U_k$, the set $U_v$ and the function $f'(\cdot;v)$ on it are Borel.

It remains to show that the Borel set $N=U\setminus U_v$ is a null set. Choose a bijective linear map $A\colon\mathbb{R}^n\to\mathbb{R}^n$
with $Ae_1=v$. The function $g=f\circ A$ is locally Lipschitz on the open set $A^{-1}(U)$ ({prf:ref}`prop-locally-lipschitz`(2)), and since
$\frac1t(g(y+te_1)-g(y))=\frac1t(f(Ay+tv)-f(Ay))$, the set $E=A^{-1}(N)$ consists of the points $y\in A^{-1}(U)$ at which $g$ has no
directional derivative in the direction $e_1$. Write $\mathbb{R}^n=\mathbb{R}\times\mathbb{R}^{n-1}$, let $z\in\mathbb{R}^{n-1}$, and let
$J_z$ be the open set of the numbers $s$ with $(s,z)\in A^{-1}(U)$. Every point of $J_z$ lies in an open interval with rational end points
that is contained in $J_z$ and on which $s\mapsto g(s,z)$ is Lipschitz. There are countably many intervals of this kind, and on each of them
the function is differentiable almost everywhere ({prf:ref}`cor-derivatives-of-functions-of-bounded-variation`). So the section
$\{s:(s,z)\in E\}$ is a null set for every $z$. Hence $\lambda_n(E)=0$ by {prf:ref}`prop-borel-sets-of-products`(2) and
{prf:ref}`prop-null-sets-in-products`(1); for $n=1$ the set $E$ itself is such a section. By
{prf:ref}`thm-linear-images-of-lebesgue-measure`(1), $\lambda_n(N)=|\det A|\,\lambda_n(E)=0$.

(2) Let $C\subseteq U$ be a compact set outside of which $\varphi$ vanishes. We may assume that $C$ is not empty and that $v\neq0$. Let
$C_r$ and $L$ be as above, let $M$ be the maximum of $|f|$ on $C_r$, and let $\delta=r/|v|$. Extend $f$ and $\varphi$ by $0$ to Borel
functions on $\mathbb{R}^n$; then $\varphi$ is infinitely differentiable on $\mathbb{R}^n$. For $0<|t|\leq\delta$ the functions $x\mapsto
f(x+tv)\varphi(x)$ and $x\mapsto f(x)\varphi(x-tv)$ are bounded and vanish outside the bounded set $C_r$. So they are integrable, and they
have the same integral, because $\lambda_n$ is invariant under translations ({prf:ref}`thm-lebesgue-measure-on-euclidean-space`(2)).
Therefore

$$
\int\frac{f(x+tv)-f(x)}t\,\varphi(x)\,dx=\int f(x)\,\frac{\varphi(x-tv)-\varphi(x)}t\,dx .
$$

Let $t$ run through a sequence that tends to $0$. By (1) the integrand on the left tends to $f'(x;v)\varphi(x)$ for almost every $x\in U$,
it vanishes outside $C$, and its absolute value is at most $L|v||\varphi(x)|$. On the right, $\varphi$ is $L'$-Lipschitz for some $L'$,
because its derivative is continuous and vanishes outside $C$ ({prf:ref}`thm-mean-value-inequality-normed`(3)). So the integrand tends to
$-f(x)\varphi'(x;v)$ for every $x$, it vanishes outside $C_r$, and its absolute value is at most $ML'|v|$. The dominated convergence theorem
({prf:ref}`thm-dominated-convergence`), applied to both sides, gives (2).

(3) By (1), the function $w(x)=f'(x;v)-\sum_iv_if'(x;e_i)$ is defined almost everywhere in $U$, and it is measurable and bounded on every
compact subset of $U$. So it is locally integrable on $U$. For a test function $\varphi$ on $U$ we have
$\varphi'(x;v)=D\varphi(x)v=\sum_iv_i\varphi'(x;e_i)$ ({prf:ref}`prop-frechet-derivative-basic`(1)). So (2) shows that

$$
\int_Uw(x)\varphi(x)\,dx=-\int_Uf(x)\Big(\varphi'(x;v)-\sum_{i=1}^nv_i\varphi'(x;e_i)\Big)\,dx=0 .
$$

By {prf:ref}`lem-fundamental-lemma-calculus-variations`, $w=0$ almost everywhere.
:::

(sec-rademacher-statement)=
## The theorem

At almost every point the lemma applies to countably many directions at the same time. The Lipschitz condition carries the result from a
dense set of directions to all of them, uniformly.

:::{prf:theorem} Rademacher's theorem
:label: thm-rademacher

Let $X$ and $Y$ be real normed spaces of finite dimension with $\dim X\geq1$, let $\mu$ be a Haar measure on $X$, let $W\subseteq X$ be an
open set, and let $f\colon W\to Y$ be a locally Lipschitz map.

1. The map $f$ is differentiable at $\mu$-almost every point of $W$.
1. The set $D_f$ of the points of $W$ at which $f$ is differentiable is a Borel set, and $Df\colon D_f\to B(X,Y)$ is a Borel map.
1. If $f$ is $K$-Lipschitz on an open set $V\subseteq W$, where $K\geq0$, then $\|Df(x)\|\leq K$ for every $x\in V\cap D_f$.
:::

:::{prf:proof}
(1) Let first $X=\mathbb{R}^n$ with the Euclidean norm, $\mu=\lambda_n$, and $Y=\mathbb{R}$. We may assume that $W$ is not empty. Let $S$ be
the unit sphere of $\mathbb{R}^n$, and let $D$ be a countable dense subset of $S$. By
{prf:ref}`lem-directional-derivatives-lipschitz-functions`(3) and {prf:ref}`prop-negligible-sets`(1), almost every $x\in W$ has the property
that the derivatives $f'(x;e_i)$ and $f'(x;v)$ exist and that $f'(x;v)=v\cdot g(x)$ for all $v\in D$, where
$g(x)=(f'(x;e_1),\dots,f'(x;e_n))$. Let $x$ be such a point. We show that $f$ is differentiable at $x$ with $Df(x)h=h\cdot g(x)$.

Let $r>0$ be such that $f$ is $K$-Lipschitz on the ball $B(x,r)\subseteq W$, for some $K\geq0$, and let $\varepsilon>0$. Since $S$ is
compact and $D$ is dense, there is a finite set $F\subseteq D$ such that for every $u\in S$ there is $v\in F$ with $|u-v|\leq\varepsilon$.
Since $F$ is finite, there is $\delta\in(0,r]$ with $|f(x+tv)-f(x)-t\,v\cdot g(x)|\leq\varepsilon t$ for all $v\in F$ and $0<t<\delta$. Let
$0<|h|<\delta$. Write $h=tu$ with $t=|h|$ and $u\in S$, and choose $v\in F$ with $|u-v|\leq\varepsilon$. The points $x+tu$ and $x+tv$ lie in
$B(x,r)$. So

$$
\begin{aligned}
|f(x+h)-f(x)-h\cdot g(x)|&\leq|f(x+tu)-f(x+tv)|\\
&\quad+|f(x+tv)-f(x)-t\,v\cdot g(x)|+t\,|(v-u)\cdot g(x)|\\
&\leq\varepsilon\,(K+1+|g(x)|)\,|h| .
\end{aligned}
$$

Since $K$ and $g(x)$ do not depend on $\varepsilon$, this proves the claim.

In the general case let $n=\dim X$ and $m=\dim Y$. If $m=0$, there is nothing to prove. Otherwise let $P\colon\mathbb{R}^n\to X$ and
$Q\colon Y\to\mathbb{R}^m$ be linear bijections. By {prf:ref}`thm-finite-dimensional-norms` the maps $P$, $Q$, $P^{-1}$, and $Q^{-1}$ are
bounded, and so they are Lipschitz. Therefore the coordinates $f_1,\dots,f_m$ of the map $Q\circ f\circ P$ on the open set $P^{-1}(W)$ are
locally Lipschitz ({prf:ref}`prop-locally-lipschitz`(2)). By the first part there is a Borel null set $B$ of $\lambda_n$ such that all these
functions are differentiable at every point of $P^{-1}(W)\setminus B$. By {prf:ref}`prop-derivative-linear-bilinear`(1) and (3) and the
chain rule ({prf:ref}`thm-chain-rule-normed`) the map $f=Q^{-1}\circ(f_1,\dots,f_m)\circ P^{-1}$ is differentiable at every point of
$W\setminus P(B)$. By {prf:ref}`prop-haar-measures-on-vector-spaces`(1), $\mu$ is a multiple of the image of $\lambda_n$ under $P$, so
$\mu(P(B))=0$.

(2) For $k\geq1$ let $W_k$ be the set of the points $x\in W$ with $\operatorname{dist}(x,X\setminus W)>1/k$, and $W_k=X$ if $W=X$. The sets
$W_k$ are open, and their union is $W$. Let $\mathcal{T}$ be a countable dense subset of $B(X,Y)$, which is a normed space of finite
dimension. For $T\in\mathcal{T}$ and $j,k\geq1$ let $A(T,j,k)$ be the set of the points $x\in W_k$ with

$$
\|f(x+h)-f(x)-Th\|\leq\tfrac1j\|h\|\qquad\text{for all }h\in X\text{ with }\|h\|\leq\tfrac1k .
$$

Since $f$ is continuous, the points $x\in W_k$ that satisfy the inequality for one fixed $h$ form a relatively closed subset of $W_k$. So
$A(T,j,k)$ is relatively closed in the open set $W_k$, and it is a Borel set. We claim that

$$
D_f=\bigcap_{j\geq1}\ \bigcup_{T\in\mathcal{T}}\ \bigcup_{k\geq1}A(T,j,k) .
$$ (eq-rademacher-borel)

If $f$ is differentiable at $x$ and $j\geq1$, choose $T\in\mathcal{T}$ with $\|T-Df(x)\|\leq1/(2j)$, and then $k$ with $x\in W_k$ such that
$\|f(x+h)-f(x)-Df(x)h\|\leq\frac1{2j}\|h\|$ for $\|h\|\leq1/k$. Then $x\in A(T,j,k)$. Conversely, let $x$ be a point of the set on the
right, and for every $j$ choose $T_j$ and $k_j$ with $x\in A(T_j,j,k_j)$. For $i,j\geq1$ and all $h$ of sufficiently small norm we have
$\|T_ih-T_jh\|\leq(\frac1i+\frac1j)\|h\|$. So $\|T_i-T_j\|\leq\frac1i+\frac1j$, the sequence $(T_j)$ has a limit $T$ in the complete space
$B(X,Y)$ ({prf:ref}`thm-finite-dimensional-norms`), and $\|T_j-T\|\leq\frac1j$. Hence $\|f(x+h)-f(x)-Th\|\leq\frac2j\|h\|$ for
$\|h\|\leq1/k_j$, for every $j$, and $f$ is differentiable at $x$. This proves {eq}`eq-rademacher-borel`. So $D_f$ is a Borel set.

Let $b_1,\dots,b_n$ be a basis of $X$. For $x\in D_f\cap W_k$ the vector $Df(x)b_i$ is the limit of $j\big(f(x+\frac1jb_i)-f(x)\big)$ as
$j\to\infty$ ({prf:ref}`prop-frechet-derivative-basic`(1)). For $j\geq k\|b_i\|$ these are continuous functions of $x\in W_k$. In
coordinates of $Y$ we see that $x\mapsto Df(x)b_i$ is a Borel map $D_f\to Y$ ({prf:ref}`prop-operations-on-measurable-functions`(3) and
{prf:ref}`prop-maps-into-products`(1)). The map $T\mapsto(Tb_1,\dots,Tb_n)$ is a linear bijection $B(X,Y)\to Y^n$ between normed spaces of
finite dimension. It is a homeomorphism by {prf:ref}`thm-finite-dimensional-norms`. Hence $Df$ is a Borel map
({prf:ref}`prop-maps-into-products`(1) and {prf:ref}`prop-borel-sets-of-products`(2)).

(3) Let $x\in V\cap D_f$ and $u\in X$. For all sufficiently small $t\neq0$ we have $x+tu\in V$ and $\big\|\frac1t(f(x+tu)-f(x))\big\|\leq
K\|u\|$. So $\|Df(x)u\|\leq K\|u\|$, by {prf:ref}`prop-frechet-derivative-basic`(1).
:::

The proof of item (2) uses only that $f$ is continuous. The condition that $Y$ has finite dimension cannot be omitted in item (1): on
[](#sec-derivatives-almost-everywhere) there is a Lipschitz map from an interval to a Banach space that is differentiable at no point.

(sec-rademacher-difference-quotients)=
## Gradients and difference quotients

Lipschitz functions are weakly differentiable by {prf:ref}`thm-sobolev-lipschitz`(2), which is proved without pointwise derivatives.
Rademacher's theorem adds that the weak gradient is the gradient in the usual sense at almost every point. As a consequence, two locally
Lipschitz functions can be integrated by parts, if their product vanishes outside a compact set.

:::{prf:proposition} Gradients of locally Lipschitz functions
:label: prop-gradient-of-lipschitz-functions

Let $n\geq1$, let $U\subseteq\mathbb{R}^n$ be open and not empty, and let $f,g\colon U\to\mathbb{R}$ be locally Lipschitz. Let $D_f$ and
$D_g$ be the sets of the points at which $f$, and $g$, is differentiable.

1. The gradient $\nabla f\colon D_f\to\mathbb{R}^n$ is a Borel map, it is bounded on $C\cap D_f$ for every compact set $C\subseteq U$, and
   it is the weak gradient of $f$ on $U$.
1. The function $fg$ is locally Lipschitz and it is differentiable at every point of $D_f\cap D_g$, with $\nabla(fg)=f\,\nabla g+g\,\nabla
   f$ there. So this equation holds almost everywhere in $U$.
1. Suppose that there is a compact set $C\subseteq U$ such that $f(x)g(x)=0$ for all $x\in U\setminus C$. Then for $1\leq i\leq n$ the
   functions $f\,\partial_ig$ and $g\,\partial_if$ vanish almost everywhere in $U\setminus C$, they are integrable on $U$, and

   $$
     \int_Uf\,\partial_ig\,dx=-\int_Ug\,\partial_if\,dx .
   $$
:::

:::{prf:proof}
(1) The map that assigns to a linear form $h\mapsto h\cdot w$ the vector $w$ is linear, and the norm of this form is $|w|$. So $\nabla f$ is
a Borel map by {prf:ref}`thm-rademacher`(2). Every compact set $C\subseteq U$ is covered by finitely many open subsets of $U$ on which $f$
is Lipschitz, so $\nabla f$ is bounded on $C\cap D_f$ by {prf:ref}`thm-rademacher`(3). In particular the functions $\partial_if$, which are
defined almost everywhere in $U$ by {prf:ref}`thm-rademacher`(1), are locally integrable on $U$. Moreover $\partial_if(x)=f'(x;e_i)$ for
$x\in D_f$ ({prf:ref}`prop-frechet-derivative-basic`(1)), and $\varphi'(x;e_i)=\partial_i\varphi(x)$ for a test function $\varphi$. So
{prf:ref}`lem-directional-derivatives-lipschitz-functions`(2) for $v=e_i$ says that $\partial_if$ is the $i$-th weak partial derivative of
$f$.

(2) Every point of $U$ has a neighbourhood on which $f$ and $g$ are $L$-Lipschitz and bounded by $M$, for some $L$ and $M$. There
$|f(x)g(x)-f(y)g(y)|\leq|f(x)||g(x)-g(y)|+|g(y)||f(x)-f(y)|\leq2ML|x-y|$. The other claims are {prf:ref}`cor-product-rule` and
{prf:ref}`thm-rademacher`(1).

(3) We may assume that $C$ is not empty. Let $x\in D_f\cap D_g$ be a point of $U\setminus C$. If $f(x)\neq0$, then $f$ has no zero near $x$,
so $g=0$ near $x$, and $\nabla g(x)=0$. So $f(x)\nabla g(x)=0$ in all cases, and in the same way $g(x)\nabla f(x)=0$. Hence $f\,\partial_ig$
and $g\,\partial_if$ vanish almost everywhere in $U\setminus C$. By (1) they are measurable and bounded on $C$, so they are integrable on
$U$.

Let $F$ be the function on $\mathbb{R}^n$ that is equal to $fg$ on $U$ and to $0$ elsewhere. It vanishes on the open set
$\mathbb{R}^n\setminus C$, and it is locally Lipschitz on $U$ by (2). So it is locally Lipschitz on $\mathbb{R}^n$. Let $C_1$ be the compact
set of all $x\in\mathbb{R}^n$ with $\operatorname{dist}(x,C)\leq1$, and let $F$ be $L$-Lipschitz on $C_1$
({prf:ref}`prop-locally-lipschitz`(3)). For $0<|t|\leq1$ let $q_t(x)=\frac1t(F(x+te_i)-F(x))$. If $x$ or $x+te_i$ lies in $C$, then both
points lie in $C_1$, and $|q_t(x)|\leq L$. Otherwise $q_t(x)=0$. So $|q_t|\leq L\,1_{C_1}$. Since $F$ is continuous and vanishes outside
$C$, it is integrable, and $\int q_t\,dx=0$ by the invariance of $\lambda_n$ under translations
({prf:ref}`thm-lebesgue-measure-on-euclidean-space`(2)). For $t=\frac1j$ and $j\to\infty$ the functions $q_t$ converge almost everywhere to
$\partial_iF$, by {prf:ref}`thm-rademacher`(1). The dominated convergence theorem ({prf:ref}`thm-dominated-convergence`) gives
$\int\partial_iF\,dx=0$. Now $\partial_iF=0$ on $\mathbb{R}^n\setminus C$, and $\partial_iF=f\,\partial_ig+g\,\partial_if$ almost everywhere
in $U$ by (2). So $\int_U(f\,\partial_ig+g\,\partial_if)\,dx=0$.
:::

For a function that vanishes outside a compact set the convergence of the difference quotients at almost every point implies their
convergence in $L^p$ for every $p<\infty$. For $p=2$ the limits of the integrals of the squared increments are the values of a quadratic
form. In the following corollary the elements of $\mathbb{R}^n$ are columns, and $h^{\mathsf T}$ is the transpose of $h$.

:::{prf:corollary} Difference quotients of Lipschitz functions
:label: cor-lipschitz-difference-quotients

Let $n\geq1$ and $1\leq p<\infty$, let $K\geq0$, and let $f\colon\mathbb{R}^n\to\mathbb{R}$ be a $K$-Lipschitz function that vanishes
outside a compact set $C$. The norm of $L^p(\lambda_n)$ is $\|\cdot\|_p$. By {prf:ref}`thm-rademacher` the gradient $\nabla f$ is defined
almost everywhere. It satisfies $|\nabla f|\leq K$, it vanishes outside $C$, and the following hold.

1. We have $\dfrac1{|h|}\,\big\|f(\cdot+h)-f-h\cdot\nabla f\big\|_p\to0$ as $h\to0$ in $\mathbb{R}^n\setminus\{0\}$.
1. Let $v\in\mathbb{R}^n$. For real numbers $\tau\neq0$ the functions $\frac1\tau(f(x+\tau v)-f(x))$ of $x$ are bounded in absolute value by
   $K|v|$. As $\tau\to0$, they converge to $v\cdot\nabla f(x)$ for almost every $x$, and they converge to $v\cdot\nabla f$ in
   $L^p(\lambda_n)$.
1. For every $h\in\mathbb{R}^n$ we have $\|f(\cdot+h)-f\|_p\leq\|h\cdot\nabla f\|_p$.
1. The matrix $G=\int\nabla f(x)\,\nabla f(x)^{\mathsf T}\,dx$ with the entries $\int\partial_if\,\partial_jf\,dx$ is symmetric and positive
   semidefinite. For every $h\in\mathbb{R}^n$

   $$
     \begin{gathered}
     \int|f(x+h)-f(x)|^2\,dx\leq h^{\mathsf T}Gh,\\
     \lim_{\tau\to0}\frac1{\tau^2}\int|f(x+\tau h)-f(x)|^2\,dx=h^{\mathsf T}Gh .
     \end{gathered}
   $$
:::

:::{prf:proof}
The bound $|\nabla f|\leq K$ is {prf:ref}`thm-rademacher`(3), and $\nabla f=0$ on the open set $\mathbb{R}^n\setminus C$, on which $f=0$. By
{prf:ref}`thm-rademacher`(2) the function $\nabla f$ is measurable. So $f$, the coordinates of $\nabla f$, and their products are bounded
measurable functions that vanish almost everywhere outside $C$, and all the integrals and norms in the corollary are finite. If $C$ is
empty, then $f=0$ and all claims are trivial. So let $C$ be not empty.

(1) For $h\neq0$ let $q_h(x)=\frac1{|h|}|f(x+h)-f(x)-h\cdot\nabla f(x)|$. This is defined for almost every $x$, and $q_h\leq2K$. Let $C_1$
be the compact set of all $x$ with $\operatorname{dist}(x,C)\leq1$. If $|h|\leq1$ and $x\notin C_1$, then neither $x$ nor $x+h$ lies in $C$,
so $q_h(x)=0$. Hence $q_h^p\leq(2K)^p1_{C_1}$ almost everywhere for $0<|h|\leq1$. If $f$ is differentiable at $x$, then $q_h(x)\to0$ as
$h\to0$, by the definition of the derivative. So for every sequence $(h_j)$ in $\mathbb{R}^n\setminus\{0\}$ with limit $0$ the dominated
convergence theorem ({prf:ref}`thm-dominated-convergence`) gives $\int q_{h_j}^p\,dx\to0$. This proves (1).

(2) For $v=0$ this is trivial. Let $v\neq0$. The bound is the Lipschitz condition. The difference of $\frac1\tau(f(x+\tau v)-f(x))$ and
$v\cdot\nabla f(x)$ has the absolute value $|v|\,q_{\tau v}(x)$. This tends to $0$ at every point $x$ at which $f$ is differentiable, and
its norm in $L^p(\lambda_n)$ tends to $0$ by (1).

(3) Let $m\geq1$. The function $f(\cdot+h)-f$ is the sum of the functions $f(\cdot+\frac{j+1}mh)-f(\cdot+\frac jmh)$ with $0\leq j<m$. All
of them have the same norm in $L^p(\lambda_n)$, because they are translates of the one with $j=0$ and $\lambda_n$ is invariant under
translations ({prf:ref}`thm-lebesgue-measure-on-euclidean-space`(2)). So by Minkowski's inequality ({prf:ref}`thm-lp-spaces`(2))
$\|f(\cdot+h)-f\|_p\leq m\,\|f(\cdot+\frac1mh)-f\|_p$. By (2) with $v=h$ and $\tau=\frac1m$ the right side tends to $\|h\cdot\nabla f\|_p$
as $m\to\infty$.

(4) The matrix $G$ is symmetric, and $h^{\mathsf T}Gh=\int(h\cdot\nabla f(x))^2\,dx=\|h\cdot\nabla f\|_2^2\geq0$ for $h\in\mathbb{R}^n$. So
the inequality is (3) for $p=2$. The limit follows from (2) for $p=2$ and $v=h$, since the norm of $L^2(\lambda_n)$ is continuous.
:::

The convergence in items (1) and (2) fails for the norm of $L^\infty(\lambda_n)$. Let $n=1$ and $f(x)=\max(0,1-|x|)$. For $0<h<1$ and
$-h<x<0$ we have $f'(x)=1$ and $\frac1h(f(x+h)-f(x))=-1-\frac{2x}h$. The difference of these two numbers is $-2-\frac{2x}h$, which is close
to $-2$ for $x$ near $0$. Compare {prf:ref}`thm-difference-quotient-bound`, where the convergence in $L^p$ is proved for functions that have
a weak derivative in $L^p$, by means of approximation with smooth functions.

(sec-stepanov-theorem)=
## Maps on arbitrary subsets, and Stepanov's theorem

The next two results weaken the hypotheses of Rademacher's theorem. In the first one the map is defined only on a subset $A$, which need not
be measurable, and the derivative is taken relative to $A$.

:::{prf:corollary} Lipschitz maps on subsets
:label: cor-lipschitz-maps-on-subsets

Let $X$ and $Y$ be real normed spaces of finite dimension with $\dim X\geq1$, let $\mu$ be a Haar measure on $X$, let $A\subseteq X$ be an
arbitrary subset, and let $f\colon A\to Y$ be Lipschitz. For $\mu$-almost every $x\in A$ there is exactly one linear map $T\colon X\to Y$
with the following property. For every $\varepsilon>0$ there is $\delta>0$ with

$$
\|f(y)-f(x)-T(y-x)\|\leq\varepsilon\|y-x\|\qquad\text{for all }y\in A\text{ with }\|y-x\|<\delta .
$$

If $f$ is the restriction of a Lipschitz map $g\colon X\to Y$, then $T=Dg(x)$ for $\mu$-almost every $x\in A$.
:::

:::{prf:proof}
We may assume that $A$ is not empty and that $Y\neq\{0\}$. Let $Q\colon Y\to\mathbb{R}^m$ be a linear bijection. By
{prf:ref}`thm-finite-dimensional-norms`, $Q$ and $Q^{-1}$ are Lipschitz if $\mathbb{R}^m$ has the maximum norm. The Lipschitz map $Q\circ f$
extends to a Lipschitz map $X\to\mathbb{R}^m$ ({prf:ref}`thm-lipschitz-extension`(2)), whose composition with $Q^{-1}$ is a Lipschitz map
$g\colon X\to Y$ that extends $f$. By {prf:ref}`thm-rademacher`(1) every Lipschitz map $g\colon X\to Y$ that extends $f$ is differentiable
at almost every $x\in A$, and then $T=Dg(x)$ has the property in the statement.

We show that $T$ is unique for almost every $x\in A$. The measure $\mu$ is doubling ({prf:ref}`prop-doubling-measures`(2)). So almost every
$x\in A$ has the property in {prf:ref}`cor-differentiation-along-balls`(1) for the set $A$ and for every integer $K\geq1$. Let $x$ be such a
point, let $T$ and $T'$ have the property in the statement, and let $R=T-T'$. Let $u\in X$ with $\|u\|=1$, and let $m\geq1$ be an integer.
The balls $a_j=\overline B(x+\frac1ju,\frac1{jm})$ satisfy $\|x-(x+\frac1ju)\|=\frac1j=m\cdot\frac1{jm}$, so $\mu^{*}(A\cap
a_j)/\mu(a_j)\to1$ as $j\to\infty$, by the corollary for $K=m$. In particular $A\cap a_j$ is not empty for all sufficiently large $j$. A
point of it has the form $y_j=x+\frac1j(u+w_j)$ with $\|w_j\|\leq\frac1m$. Let $\varepsilon>0$. Since $\|y_j-x\|\leq\frac2j$ tends to $0$,
we have $\|R(y_j-x)\|\leq2\varepsilon\|y_j-x\|$ for all sufficiently large $j$. We multiply by $j$ and obtain
$\|R(u+w_j)\|\leq2\varepsilon\|u+w_j\|\leq4\varepsilon$, and hence

$$
\|Ru\|\leq4\varepsilon+\|R\|\,\|w_j\|\leq4\varepsilon+\tfrac1m\|R\| .
$$

Since $\varepsilon$ and $m$ are arbitrary, $Ru=0$. So $R=0$ and $T=T'$. The last claim follows, because $Dg(x)$ has the property for almost
every $x\in A$, as we have seen.
:::

Rademacher's theorem requires a Lipschitz condition for all pairs of points in some neighbourhood of a point. In Stepanov's theorem one of
the two points is fixed: it is the point at which the derivative is taken, and the constant may depend on it. Nothing else is assumed about
the map.

:::{prf:theorem} Stepanov's theorem
:label: thm-stepanov

Let $X$ and $Y$ be real normed spaces of finite dimension with $\dim X\geq1$, let $\mu$ be a Haar measure on $X$, let $W\subseteq X$ be an
open set, and let $f\colon W\to Y$ be an arbitrary map. Let $S(f)$ be the set of the points $x\in W$ for which there are $M\geq0$ and $r>0$
with

$$
\|f(y)-f(x)\|\leq M\,\|y-x\|\qquad\text{for all }y\in W\text{ with }\|y-x\|<r .
$$

Then $f$ is differentiable at $\mu$-almost every point of $S(f)$. So $f$ is differentiable at $\mu$-almost every point of $W$ if and only if
$\mu$-almost every point of $W$ belongs to $S(f)$.
:::

:::{prf:proof}
If $f$ is differentiable at $x$, then $x\in S(f)$ ({prf:ref}`prop-frechet-derivative-basic`(2)). So the last claim follows from the first.
If $Y=\{0\}$, there is nothing to prove. Otherwise it is enough to consider the case $X=\mathbb{R}^n$ with the Euclidean norm,
$\mu=\lambda_n$, and $Y=\mathbb{R}$, as in the proof of {prf:ref}`thm-rademacher`(1): with the linear bijections $P$ and $Q$ and the
coordinates $f_1,\dots,f_m$ of $Q\circ f\circ P$ used there we have $P^{-1}(S(f))\subseteq S(f_i)$ for every $i$, and $f$ is differentiable
at $Px$ if all the $f_i$ are differentiable at $x$.

Let $\mathcal{B}$ be the set of the open balls $B\subseteq W$ whose radius and whose centre's coordinates are rational and on which $f$ is
bounded. If $\mathcal{B}$ is empty, then $S(f)$ is empty, because $f$ is bounded near every point of $S(f)$. Otherwise $\mathcal{B}$ is
countable and infinite, since it contains with a ball all the concentric balls of smaller rational radius. Let $B_1,B_2,\dots$ be its
elements, each of them listed once. For $i\geq1$ and $y\in B_i$ let

$$
u_i(y)=\inf_{z\in B_i}\big(f(z)+i\,|y-z|\big),\qquad v_i(y)=\sup_{z\in B_i}\big(f(z)-i\,|y-z|\big).
$$

These are real numbers, since $f$ is bounded on $B_i$, and $u_i(y)\leq f(y)\leq v_i(y)$, as one sees with $z=y$. For $y,y'\in B_i$ and every
$z\in B_i$ we have $f(z)+i|y-z|\leq f(z)+i|y'-z|+i|y-y'|$. We take the infimum over $z$ and obtain $u_i(y)\leq u_i(y')+i|y-y'|$. So $u_i$ is
$i$-Lipschitz ({prf:ref}`prop-lipschitz-functions`(1)). The same holds for $v_i$, because $-v_i$ is formed from $-f$ as $u_i$ is formed from
$f$. By {prf:ref}`thm-rademacher`(1) and {prf:ref}`prop-negligible-sets`(1) there is a null set $N$ such that for every $i$ both $u_i$ and
$v_i$ are differentiable at every point of $B_i\setminus N$.

Let $x\in S(f)\setminus N$. We show that $f$ is differentiable at $x$. Let $M\geq0$ and $r>0$ be as in the definition of $S(f)$, where we
choose $r$ so small that $B(x,r)\subseteq W$. Then $f$ is bounded on $B(x,r)$. So $\mathcal{B}$ contains infinitely many balls $B$ with
$x\in B\subseteq B(x,r)$, and one of them is $B_i$ with an index $i\geq M$. For $z\in B_i$ we have $f(z)+i|x-z|\geq f(x)-M|x-z|+i|x-z|\geq
f(x)$, so $u_i(x)\geq f(x)$, and hence $u_i(x)=f(x)$. In the same way $v_i(x)=f(x)$. The function $v_i-u_i$ on $B_i$ is nonnegative, and it
is $0$ at $x$. So it has a local minimum at $x$, and its derivative there is $0$ ({prf:ref}`prop-frechet-derivative-basic`(4)). Hence $u_i$
and $v_i$ have the same derivative $T$ at $x$. For $x+h\in B_i$

$$
u_i(x+h)-u_i(x)-Th\leq f(x+h)-f(x)-Th\leq v_i(x+h)-v_i(x)-Th .
$$

For every $\varepsilon>0$ the first and the last term have an absolute value of at most $\varepsilon|h|$ if $|h|$ is sufficiently small. So
$f$ is differentiable at $x$ with the derivative $T$.
:::

(sec-rademacher-exceptional-sets)=
## Examples and exceptional sets

:::{prf:example} The gradient of the distance to a closed set
:label: ex-gradient-of-the-distance

Let $A\subseteq\mathbb{R}^n$ be closed and not empty, and let $d(x)=\operatorname{dist}(x,A)$. By {prf:ref}`prop-distance-to-set`(1) the
function $d$ is $1$-Lipschitz. So by {prf:ref}`thm-rademacher`(1) and (3) it is differentiable at almost every point, and $|\nabla d|\leq1$
where it is differentiable.

1. If $d$ is differentiable at a point $x\in A$, then $\nabla d(x)=0$, because $d$ has a minimum at $x$
   ({prf:ref}`prop-frechet-derivative-basic`(4)).
1. Let $d$ be differentiable at a point $x\notin A$. Since $A$ is closed, there is a point $p\in A$ with $|x-p|=d(x)>0$. For $0\leq t\leq1$
   we have $d(x+t(p-x))\leq|x+t(p-x)-p|=(1-t)\,d(x)$, and also $d(x+t(p-x))\geq d(x)-t|p-x|=(1-t)\,d(x)$. So the directional derivative at
   $x$ in the direction $p-x$ is $(p-x)\cdot\nabla d(x)=-d(x)=-|p-x|$. Since $|\nabla d(x)|\leq1$, this is the case of equality in the
   Cauchy–Schwarz inequality, and

   $$
     \nabla d(x)=\frac{x-p}{|x-p|},\qquad p=x-d(x)\,\nabla d(x).
   $$

   In particular $|\nabla d(x)|=1$, and $p$ is the only point of $A$ at the distance $d(x)$ from $x$.

Consequently almost every point of $\mathbb{R}^n$ has exactly one nearest point in $A$: this is trivial for the points of $A$, and for
almost every other point it is item (2). There can be points with more than one nearest point in $A$. If $A$ consists of two different
points, they form the hyperplane of the points that have the same distance to both points of $A$.
:::

By Rademacher's theorem the points at which a given Lipschitz function on $\mathbb{R}$ is not differentiable form a subset of a null set.
The next result says that no null set is excluded.

:::{prf:proposition} Nondifferentiability on null sets of the line
:label: prop-nondifferentiability-on-null-sets

Let $N\subseteq\mathbb{R}$ be contained in a null set of Lebesgue measure. There is a $1$-Lipschitz function
$f\colon\mathbb{R}\to\mathbb{R}$ that is differentiable at no point of $N$. Consequently a subset of $\mathbb{R}$ is contained in a null set
if and only if there is a Lipschitz function $\mathbb{R}\to\mathbb{R}$ that is differentiable at none of its points.
:::

:::{prf:proof}
The second claim follows from the first and from {prf:ref}`thm-rademacher`(1). Let $\lambda$ be Lebesgue measure on $\mathbb{R}$. Every open
subset of $\mathbb{R}$ is the union of countably many disjoint open intervals, namely of its connected components. For the components are
open ({prf:ref}`prop-locally-connected-permanence`(1) and {prf:ref}`prop-locally-connected-components`(1)), they are intervals
({prf:ref}`thm-connected-subsets-line`), and each of them contains a rational number ({prf:ref}`prop-rationals-irrationals-dense`(1)).

We construct open sets $\mathbb{R}=G_0\supseteq G_1\supseteq G_2\supseteq\dots$ that contain $N$. By {prf:ref}`thm-regularity-metrizable`(1)
every null set is contained in open sets of arbitrarily small measure. So there is an open set $G_1\supseteq N$ with $\lambda(G_1)\leq1$.
Let $G_k$ be constructed for some $k\geq1$. For each component $I$ of $G_k$ there is an open set $O_I$ with $N\cap I\subseteq O_I\subseteq
I$ and $\lambda(O_I)\leq\frac14\lambda(I)$. Let $G_{k+1}$ be the union of the sets $O_I$. Then $N\subseteq G_{k+1}\subseteq G_k$, and
$G_{k+1}\cap I=O_I$ for every component $I$ of $G_k$. By induction $\lambda(G_k)\leq4^{1-k}$ for $k\geq1$.

Let $g(x)=(-1)^k$ for $x\in G_k\setminus G_{k+1}$ and $k\geq0$, and let $g(x)=1$ for $x\in\bigcap_kG_k$. This is a Borel function with
$|g|=1$. Let $f(x)=\int_{[0,x]}g\,d\lambda$ for $x\geq0$ and $f(x)=-\int_{[x,0]}g\,d\lambda$ for $x<0$. Then
$f(b)-f(a)=\int_{[a,b]}g\,d\lambda$ for $a\leq b$, so $f$ is $1$-Lipschitz.

Let $x\in N$ and $k\geq1$, and let $I=(a_k,b_k)$ be the component of $G_k$ that contains $x$. Its length is at most
$\lambda(G_k)\leq4^{1-k}$. On $I\setminus G_{k+1}$ the function $g$ is equal to $(-1)^k$, and $\lambda(I\cap G_{k+1})\leq\frac14\lambda(I)$.
Hence

$$
(-1)^k\,\frac{f(b_k)-f(a_k)}{b_k-a_k}=\frac{(-1)^k}{\lambda(I)}\int_Ig\,d\lambda\geq\frac34-\frac14=\frac12 .
$$ (eq-rademacher-oscillation)

Suppose that $f$ is differentiable at $x$. Since $a_k<x<b_k$, the quotient in {eq}`eq-rademacher-oscillation` is the convex combination

$$
\frac{f(b_k)-f(a_k)}{b_k-a_k}=\frac{b_k-x}{b_k-a_k}\cdot\frac{f(b_k)-f(x)}{b_k-x}+\frac{x-a_k}{b_k-a_k}\cdot\frac{f(a_k)-f(x)}{a_k-x}
$$

of two difference quotients of $f$ at $x$. Since $a_k\to x$ and $b_k\to x$, it converges to $f'(x)$ as $k\to\infty$. But by
{eq}`eq-rademacher-oscillation` it is at least $\frac12$ for all even $k$, and at most $-\frac12$ for all odd $k$. This is a contradiction.
:::

For real functions of $n\geq2$ variables the converse is false: there is a null set in $\mathbb{R}^n$ that contains, for every Lipschitz
function $\mathbb{R}^n\to\mathbb{R}$, a point at which the function is differentiable. This is stated here without proof. The History says
more about it.

% history

For functions of one variable the theorem is contained in Lebesgue's theorem of 1910 that additive interval functions of bounded variation
have a finite derivative almost everywhere (no. 41, p. 419 of {cite}`Lebesgue1910`). More is said on [](#sec-derivatives-almost-everywhere).

Rademacher proved the theorem for functions of two variables in 1919, in a paper whose aim is the transformation of double integrals. He
considers a function on a bounded plane domain for which the upper limit of the difference quotients $|f(y)-f(x)|/|y-x|$ as $y\to x$ is
finite at every point $x$, and is a summable function of $x$, and he proves that the function is totally differentiable almost everywhere
(Satz I, p. 347 of {cite}`Rademacher1919`). This contains the case of Lipschitz functions. He remarks that the proofs can be carried over to
functions of more variables (p. 341 of {cite}`Rademacher1919`). In 1923 Stepanoff showed that the summability is not needed: a continuous
function on a measurable subset $E$ of the plane is totally differentiable at almost every point of $E$ if and only if this upper limit is
finite almost everywhere in $E$. He also remarks that the proof applies to any number of variables (p. 318 of {cite}`Stepanoff1923`).

The proof of Rademacher's theorem on this page, in which the linearity of the directional derivatives comes from an integration by parts, is
the one in Heinonen's lectures (pp. 21–23 of {cite}`Heinonen2005`). According to the notes there (p. 25 of {cite}`Heinonen2005`), it follows
in essence the book of Evans and Gariepy, which has appeared in a revised edition {cite:p}`EvansGariepy2015`. The proof of Stepanov's
theorem, which encloses the function between two Lipschitz functions, is due to Malý {cite:p}`Maly1999`, and it is taken from the same
lectures (pp. 23–24 of {cite}`Heinonen2005`). Fremlin proves Rademacher's theorem by induction on the number of variables, for Lipschitz
maps that are defined on an arbitrary subset of $\mathbb{R}^n$ (262Q of {cite}`Fremlin2003`).

The converse question is whether for every null set there is a Lipschitz map that is differentiable at none of its points. In one dimension
the answer is positive. Zahorski determined in 1946 the sets of the points at which a continuous function of one real variable is not
differentiable (p. 147 of {cite}`Zahorski1946`). A part of his proof is the theorem that every null set of the line that is a countable
union of countable intersections of open sets is the set of the points at which some Lipschitz function is not differentiable (Theorem 3, p.
175 of {cite}`Zahorski1946`). Since every null set is contained in a null set that is a countable intersection of open sets, this implies
{prf:ref}`prop-nondifferentiability-on-null-sets`. Fowler and Preiss gave a shorter proof of Zahorski's theorem on Lipschitz functions in
2009 (Theorems 1 and 2, pp. 127–128 of {cite}`FowlerPreiss2009`). Preiss and Speight report that they could not find the first reference for
the statement in {prf:ref}`prop-nondifferentiability-on-null-sets` (Section 1 of {cite}`PreissSpeight2015`).

In higher dimensions the answer depends on the dimension of the target. From a theorem of Preiss of 1990 on Lipschitz functions on Banach
spaces {cite:p}`Preiss1990` it follows that for $n\geq2$ there is a null set in $\mathbb{R}^n$ that contains a point of differentiability of
every real Lipschitz function on $\mathbb{R}^n$, as Preiss and Speight report (Section 1 of {cite}`PreissSpeight2015`). They proved in 2015
that for $n\geq2$ there is even a null set in $\mathbb{R}^n$ that contains a point of differentiability of every Lipschitz map
$\mathbb{R}^n\to\mathbb{R}^{n-1}$ (Theorem 1.1 of {cite}`PreissSpeight2015`). Together with results that had been announced by Alberti,
Csörnyei, and Preiss and by Csörnyei and Jones, this gives the complete answer: every null set of $\mathbb{R}^n$ is contained in the
exceptional set of a Lipschitz map $\mathbb{R}^n\to\mathbb{R}^m$ if and only if $m\geq n$ (Section 1 of {cite}`PreissSpeight2015`).

% formalisation-note

Mathlib proves Rademacher's theorem in `Mathlib/Analysis/Calculus/Rademacher.lean` (by Sébastien Gouëzel), for maps between real normed
spaces of finite dimension that are Lipschitz on the whole space or on an arbitrary subset, with the same steps as the proof on this page.
The derivative of a map with values in a complete space is measurable by `Mathlib/Analysis/Calculus/FDeriv/Measurable.lean`. Tau Ceti adds
in `TauCeti/Analysis/Calculus/Rademacher.lean` the version for locally Lipschitz maps, in
`TauCeti/Analysis/Sobolev/WeakDeriv/Lipschitz.lean` the theorem that the derivative of a locally Lipschitz map is its weak derivative, and
in `TauCeti/Analysis/Calculus/FDeriv/InfDist.lean` the norm of the derivative of the distance to a set. The convergence of the difference
quotients in $L^p$, the uniqueness of the derivative of a map on a subset at almost every point, Stepanov's theorem, and the functions that
are not differentiable on a given null set are not in this code.
