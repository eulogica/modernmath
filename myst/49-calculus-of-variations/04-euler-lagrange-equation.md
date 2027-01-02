(sec-euler-lagrange-equation)=
# The Euler–Lagrange equation

The Euler–Lagrange equation is a differential equation for the functions at which an integral, such as an energy or a length, is smallest. For the integral of $f(t,u(t),u'(t))$ it reads
$$
\frac{d}{dt}\,\frac{\partial f}{\partial p}\bigl(t,u(t),u'(t)\bigr)=\frac{\partial f}{\partial x}\bigl(t,u(t),u'(t)\bigr),
$$
where $x$ and $p$ are the variables of $f$ for which $u$ and $u'$ are inserted. It corresponds to the equation $f'(x)=0$ for the minimum of a function of one variable.

For example, let us minimise
$$
F(u)=\int_0^1\bigl(u'(t)^2+u(t)^2\bigr)\,dt
$$
among the continuously differentiable functions $u$ with $u(0)=0$ and $u(1)=1$. Let $u$ be a minimiser that is twice continuously differentiable. Let $\varphi$ be continuously differentiable with $\varphi(0)=\varphi(1)=0$. For every $\varepsilon\in\mathbb{R}$
$$
F(u+\varepsilon\varphi)=F(u)+2\varepsilon\int_0^1(u'\varphi'+u\varphi)\,dt+\varepsilon^2F(\varphi).
$$
This polynomial in $\varepsilon$ has its minimum at $\varepsilon=0$. So the coefficient of $\varepsilon$ is $0$, and integration by parts gives
$$
\int_0^1(-u''+u)\,\varphi\,dt=0.
$$
This holds for all $\varphi$, so $u''=u$ ({prf:ref}`lem-du-bois-reymond`), and with the values at $0$ and $1$ we get $u(t)=\frac{\sinh t}{\sinh1}$. Conversely, for this function $u$ the coefficient of $\varepsilon$ is $0$, and $F(u+\varphi)=F(u)+F(\varphi)$. This is greater than $F(u)$ for
$\varphi\ne0$. So $u$ is the only minimiser. The least value is $F(u)=\int_0^1(uu')'\,dt=u(1)u'(1)=\frac{\cosh1}{\sinh1}$.

This page contains the following statements.

* {prf:ref}`def-variational-integral` and {prf:ref}`prop-first-variation-of-a-variational-integral`: variational integrals, their first variation, and extremals.
* {prf:ref}`lem-du-bois-reymond`: the fundamental lemma and the lemma of du Bois-Reymond.
* {prf:ref}`thm-euler-lagrange-equation` and {prf:ref}`ex-minimiser-not-twice-differentiable`: the Euler–Lagrange equation, and a minimiser that is not twice differentiable.
* {prf:ref}`thm-regularity-of-extremals`: extremals with an invertible matrix $f_{pp}$ are twice differentiable.
* {prf:ref}`thm-first-integrals-of-euler-lagrange`: first integrals.
* {prf:ref}`ex-shortest-graphs-and-surfaces-of-revolution`: the shortest graph, and surfaces of revolution of least area.
* {prf:ref}`thm-natural-boundary-conditions`: free ends and ends that move on a curve.
* {prf:ref}`thm-integral-constraints-multipliers` and {prf:ref}`ex-greatest-area-under-a-graph`: integral constraints, and the greatest area under a graph of given length.
* {prf:ref}`thm-pointwise-constraints-multipliers` and {prf:ref}`ex-extremals-on-the-sphere`: constraints at every point, and great circles on the sphere.
* {prf:ref}`prop-euler-lagrange-change-of-coordinates`: change of coordinates.
* {prf:ref}`thm-legendre-necessary-condition`: the condition of Legendre on the second derivatives.
* {prf:ref}`thm-euler-lagrange-several-variables`: functions of several variables.

**Conventions.** Let $a<b$ be real numbers and $n\ge1$. For $k\geq1$ the space $C^1([a,b],\mathbb{R}^k)$ consists of the continuously differentiable functions $v\colon[a,b]\to\mathbb{R}^k$, with one-sided derivatives at $a$ and $b$, and it has the norm
$\|v\|_1=\max|v|+\max|v'|$. It is a Banach space by {prf:ref}`thm-derivative-of-a-limit`. A *test function* on $(a,b)$ is a function of class $C^\infty$ that is $0$ outside a compact subset of $(a,b)$. The scalar product of $\mathbb{R}^n$ is written as $x\cdot y$. Local minimisers are
those of [](#sec-variational-inequalities). In subsets of $C^1([a,b],\mathbb{R}^n)$ the neighbourhoods are those of the norm $\|\cdot\|_1$. Such local minimisers are also called *weak* local minimisers. The existence of minimisers is the subject of [](#sec-direct-method).

## The equation

:::{prf:definition} Variational integral, first variation, extremal
:label: def-variational-integral

Let $U\subseteq\mathbb{R}\times\mathbb{R}^n\times\mathbb{R}^n$ be open. We write its points as $(t,x,p)$. Let $f\colon U\to\mathbb{R}$ be of class $C^1$, let $f_t$ be its partial derivative with respect to $t$, and let $f_x,f_p\colon U\to\mathbb{R}^n$ be its gradients with respect to $x$ and $p$.

1. Let $C^1_U$ be the set of the functions $u\in C^1([a,b],\mathbb{R}^n)$ with $(t,u(t),u'(t))\in U$ for all $t\in[a,b]$. For such a function $u$ and a function $h$ on $U$ we write $h[u](t)=h(t,u(t),u'(t))$. The function

   $$
   F\colon C^1_U\to\mathbb{R},\qquad F(u)=\int_a^bf\bigl(t,u(t),u'(t)\bigr)\,dt,
   $$

   is the *variational integral* with the *Lagrangian* $f$.
1. The *first variation* of $F$ at $u\in C^1_U$ is the linear functional

   $$
   \delta F(u)\colon C^1([a,b],\mathbb{R}^n)\to\mathbb{R},\qquad\delta F(u)\varphi=\int_a^b\bigl(f_x[u]\cdot\varphi+f_p[u]\cdot\varphi'\bigr)\,dt.
   $$

1. An *extremal* of $F$, or of $f$, is a function $u\in C^1_U$ with $\delta F(u)\varphi=0$ for all $\varphi\colon[a,b]\to\mathbb{R}^n$ whose components are test functions on $(a,b)$.
:::

:::{prf:proposition} The first variation is the derivative
:label: prop-first-variation-of-a-variational-integral

Let $U$, $f$, and $F$ be as in {prf:ref}`def-variational-integral`.

1. The set $C^1_U$ is open in $C^1([a,b],\mathbb{R}^n)$, and $F$ is continuously differentiable on it, with the derivative $DF(u)=\delta F(u)$.
1. Let $V\subseteq\mathbb{R}\times\mathbb{R}^n$ be open and $h\colon V\to\mathbb{R}^k$ of class $C^2$. The set $O$ of the functions $v\in C^1([a,b],\mathbb{R}^n)$ with $(t,v(t))\in V$ for all $t$ is open. The map $H\colon O\to C^1([a,b],\mathbb{R}^k)$ with
   $H(v)(t)=h(t,v(t))$ is continuously differentiable, and $(DH(v)\varphi)(t)=h_x(t,v(t))\varphi(t)$, where $h_x$ is the matrix of the partial derivatives of $h$ with respect to $x$.
1. Let $u\in C^1_U$ be a local minimiser of $F$ on the set of all $v\in C^1_U$ with $v(a)=u(a)$ and $v(b)=u(b)$. Then $\delta F(u)\varphi=0$ for all $\varphi\in C^1([a,b],\mathbb{R}^n)$ with $\varphi(a)=\varphi(b)=0$. In particular $u$ is an extremal.
:::

:::{prf:proof}
(1) We prove a more general fact. Let $\Omega\subseteq\mathbb{R}\times\mathbb{R}^m$ be open and let $g\colon\Omega\to\mathbb{R}^k$ be continuous, with partial derivatives with respect to the last $m$ variables that are continuous on $\Omega$. Let $g_y$ be the matrix of these derivatives. Let $C([a,b],\mathbb{R}^m)$ have
the norm $\|w\|=\max|w|$. Then the set $O'$ of the functions $w\in C([a,b],\mathbb{R}^m)$ with $(t,w(t))\in\Omega$ for all $t$ is open, and the map $w\mapsto g(\cdot,w(\cdot))$ from $O'$ to $C([a,b],\mathbb{R}^k)$ is continuously differentiable with the derivative
$\omega\mapsto g_y(\cdot,w(\cdot))\,\omega$.

Let $w\in O'$. The set $K=\{(t,w(t)):t\in[a,b]\}$ is compact. So there is $r>0$ such that the compact set $K_r$ of the points $(t,y)$ with $t\in[a,b]$ and $|y-w(t)|\le r$ is contained in $\Omega$. So $O'$ contains all functions $w+\omega$ with $\|\omega\|\le r$. Let $\varepsilon>0$. By {prf:ref}`thm-heine-cantor` there is $s\in(0,r]$ with
$\|g_y(t,y)-g_y(t,z)\|\le\varepsilon$ for all $(t,y),(t,z)\in K_r$ with $|y-z|\le s$. For $\|\omega\|\le s$ the mean value inequality ({prf:ref}`thm-mean-value-inequality-normed`(3)) gives
$$
\bigl|g(t,w(t)+\omega(t))-g(t,w(t))-g_y(t,w(t))\,\omega(t)\bigr|\le\varepsilon\,|\omega(t)|\qquad(t\in[a,b]).
$$
So the map is differentiable at $w$ with the derivative above. For $\|\omega\|\le s$ the derivatives at $w+\omega$ and at $w$ differ by an operator of norm at most $\varepsilon$. So the derivative is continuous.

For $g=f$ and $\Omega=U$, with $m=2n$ and $y=(x,p)$, we compose this map with the bounded linear maps $v\mapsto(v,v')$ from $C^1([a,b],\mathbb{R}^n)$ to $C([a,b],\mathbb{R}^{2n})$ and $w\mapsto\int_a^bw\,dt$ from $C([a,b],\mathbb{R})$ to $\mathbb{R}$. The chain rule gives (1).

(2) The set $O$ is open and $v\mapsto h(\cdot,v)$ is continuously differentiable as a map to $C([a,b],\mathbb{R}^k)$ by the fact in (1). Moreover
$$
H(v)'=h_t(\cdot,v)+h_x(\cdot,v)\,v'.
$$
The functions $h_t$ and $h_x$ are of class $C^1$. By the same fact and the product rule ({prf:ref}`cor-product-rule`) $v\mapsto H(v)'$ is continuously differentiable as a map to $C([a,b],\mathbb{R}^k)$. Its derivative takes $\varphi$ to a function that is the limit of
$\frac1s\bigl(H(v+s\varphi)'-H(v)'\bigr)$ for $s\to0$, uniformly on $[a,b]$. Since $\frac1s\bigl(H(v+s\varphi)-H(v)\bigr)$ tends uniformly to $h_x(\cdot,v)\varphi$, this function is the derivative of $h_x(\cdot,v)\varphi$ by {prf:ref}`thm-derivative-of-a-limit`. As
$\|w\|_1=\|w\|+\|w'\|$, the two results together are the claim.

(3) Apply {prf:ref}`thm-first-variation`(3) in the Banach space $C^1([a,b],\mathbb{R}^n)$, with the open set $C^1_U$ and the linear subspace of the functions that are $0$ at $a$ and $b$.
:::

:::{prf:lemma} Fundamental lemma, and lemma of du Bois-Reymond
:label: lem-du-bois-reymond

Let $g\colon[a,b]\to\mathbb{R}$ be continuous.

1. If $\int_a^bg\,\eta\,dt=0$ for all test functions $\eta$ on $(a,b)$, then $g=0$.
1. If $\int_a^bg\,\eta'\,dt=0$ for all test functions $\eta$ on $(a,b)$, then $g$ is constant.
1. Let $g$ be only locally integrable on $(a,b)$. Then the hypothesis in (1) implies that $g=0$ almost everywhere, and the hypothesis in (2) implies that $g$ is almost everywhere equal to a constant.
:::

:::{prf:proof}
(1) The function $\varrho$ with $\varrho(y)=e^{-1/(1-y^2)}$ for $|y|<1$ and $\varrho(y)=0$ for $|y|\ge1$ is of class $C^\infty$, because $\varrho(y)=h(1-y^2)$ with the function $h$ of class $C^\infty$ in {prf:ref}`ex-taylor`(3). Suppose that $g(s)\neq0$ for some $s\in(a,b)$. We may assume that $g(s)>0$. Then there is $r>0$ such that
$[s-r,s+r]\subseteq(a,b)$ and $g>0$ on $[s-r,s+r]$. For the test function $\eta(t)=\varrho(\frac{t-s}r)$ the integral of $g\eta$ is positive, a contradiction. So $g=0$ on $(a,b)$, and by continuity on $[a,b]$.

(2) As in (1) there is a test function $\eta_0$ on $(a,b)$ with $\int_a^b\eta_0\,dt=1$. Let $c=\int_a^bg\eta_0\,dt$. Let $\psi$ be a test function and $m=\int_a^b\psi\,dt$. The function $\eta(t)=\int_a^t(\psi-m\eta_0)\,ds$ is of class $C^\infty$. It is $0$ near $a$, and it is $0$ near $b$ because the integral of $\psi-m\eta_0$ is $0$. So
$\eta$ is a test function, and
$$
0=\int_a^bg\,\eta'\,dt=\int_a^bg\,\psi\,dt-m\,c=\int_a^b(g-c)\,\psi\,dt.
$$
By (1) $g=c$.

(3) The first statement is {prf:ref}`lem-fundamental-lemma-calculus-variations`, and the second follows from it by the proof of (2).
:::

:::{prf:theorem} Euler–Lagrange equation
:label: thm-euler-lagrange-equation

Let $F$ be the variational integral with the Lagrangian $f\colon U\to\mathbb{R}$ of class $C^1$, and let $u\in C^1_U$.

1. The following are equivalent:
   - (a) $u$ is an extremal;
   - (b) there is $c\in\mathbb{R}^n$ with $f_p\bigl(t,u(t),u'(t)\bigr)=c+\int_a^tf_x\bigl(s,u(s),u'(s)\bigr)\,ds$ for all $t\in[a,b]$;
   - (c) the function $t\mapsto f_p(t,u(t),u'(t))$ is continuously differentiable on $[a,b]$, and

   $$
   \frac{d}{dt}\,f_p\bigl(t,u(t),u'(t)\bigr)=f_x\bigl(t,u(t),u'(t)\bigr)\qquad(t\in[a,b]).
   $$

1. If $u$ is an extremal, then $\delta F(u)\varphi=f_p[u](b)\cdot\varphi(b)-f_p[u](a)\cdot\varphi(a)$ for all $\varphi\in C^1([a,b],\mathbb{R}^n)$.
1. If $u$ is a local minimiser of $F$ on the set of all $v\in C^1_U$ with $v(a)=u(a)$ and $v(b)=u(b)$, then $u$ satisfies the equation in (c).
1. For every $t\in[a,b]$ let the set $U_t=\{(x,p):(t,x,p)\in U\}$ be convex and the function $f(t,\cdot,\cdot)$ convex on it. If $u$ is an extremal, then $F(u)\le F(v)$ for all $v\in C^1_U$ with $v(a)=u(a)$ and $v(b)=u(b)$.
:::

:::{prf:proof}
(1) Let $P(t)=\int_a^tf_x[u]\,ds$. Then $P'=f_x[u]$. For $\varphi$ with components that are test functions, integration by parts gives
$$
\delta F(u)\varphi=\int_a^b\bigl(P'\cdot\varphi+f_p[u]\cdot\varphi'\bigr)\,dt=\int_a^b\bigl(f_p[u]-P\bigr)\cdot\varphi'\,dt.
$$
If (a) holds, we insert functions $\varphi$ with only one component different from $0$. By {prf:ref}`lem-du-bois-reymond`(2) every component of $f_p[u]-P$ is constant, and this is (b). From (b) we get (c), because $f_x[u]$ is continuous. If (c) holds, then for every $\varphi\in C^1([a,b],\mathbb{R}^n)$
$$
\delta F(u)\varphi=\int_a^b\Bigl(\bigl(f_p[u]\bigr)'\cdot\varphi+f_p[u]\cdot\varphi'\Bigr)\,dt=\int_a^b\bigl(f_p[u]\cdot\varphi\bigr)'\,dt=f_p[u](b)\cdot\varphi(b)-f_p[u](a)\cdot\varphi(a).
$$
This is $0$ if $\varphi(a)=\varphi(b)=0$, so (a) holds.

(2) was proved in the last step, and (3) follows from (1) and {prf:ref}`prop-first-variation-of-a-variational-integral`(3).

(4) By {prf:ref}`prop-convex-variational-inequality`, applied to $f(t,\cdot,\cdot)$ on the open convex set $U_t$,
$$
f[v](t)\ge f[u](t)+f_x[u](t)\cdot\bigl(v(t)-u(t)\bigr)+f_p[u](t)\cdot\bigl(v'(t)-u'(t)\bigr).
$$
We integrate and obtain $F(v)\ge F(u)+\delta F(u)(v-u)$. By (2) the last term is $0$.
:::

If $f_p$ is of class $C^1$ and $u$ is twice differentiable, the equation in (c) is the system of differential equations of the second order
$$
f_{pp}[u]\,u''+f_{px}[u]\,u'+f_{pt}[u]=f_x[u],
$$
where $f_{pp}$ and $f_{px}$ are the matrices with the entries $\frac{\partial^2f}{\partial p_i\partial p_j}$ and $\frac{\partial^2f}{\partial p_i\partial x_j}$, and $f_{pt}$ is the derivative of $f_p$ with respect to $t$. But an extremal need not be twice differentiable.

:::{prf:example} A minimiser that is not twice differentiable
:label: ex-minimiser-not-twice-differentiable

Let $F(u)=\int_{-1}^1u(t)^2\bigl(2t-u'(t)\bigr)^2\,dt$ for $u\in C^1([-1,1],\mathbb{R})$ with $u(-1)=0$ and $u(1)=1$. The function $u$ with $u(t)=0$ for $t\le0$ and $u(t)=t^2$ for $t\ge0$ is continuously differentiable, and it is not twice differentiable at $0$. It is the only minimiser.

Indeed $F\ge0$ and $F(u)=0$. Let $v$ be a function with $F(v)=0$ and the same end values. Then $v'(t)=2t$ at every point with $v(t)\neq0$. So on every interval on which $v$ has no zero, $v(t)=t^2+c$ with a constant $c$. Since $v(1)=1$, we get $v(t)=t^2$ on $(0,1]$, and $v(0)=0$. Suppose
that $v$ is not $0$ at some point of $(-1,0)$. Let $(\alpha,\beta)$ be the largest open interval with this point on which $v$ has no zero. Then $-1\le\alpha<\beta\le0$, $v(\alpha)=v(\beta)=0$, and $v(t)=t^2+c$ on $[\alpha,\beta]$. But $t^2+c$ is strictly decreasing for $t\le0$, a contradiction.
:::

In this example $f_{pp}(t,x,p)=2x^2$ is $0$ for $x=0$. This is the reason, as the next theorem shows.

:::{prf:theorem} Regularity of extremals
:label: thm-regularity-of-extremals

Let $F$ be the variational integral with the Lagrangian $f\colon U\to\mathbb{R}$ of class $C^1$, and let $u\in C^1_U$ be an extremal.

1. Let $f_p$ be of class $C^1$, and let the matrix $f_{pp}(t,u(t),u'(t))$ be invertible for all $t\in[a,b]$. Then $u$ is twice continuously differentiable, and

   $$
   u''=f_{pp}[u]^{-1}\bigl(f_x[u]-f_{pt}[u]-f_{px}[u]\,u'\bigr).
   $$

1. If moreover $f$ is of class $C^k$ with $2\le k\le\infty$, then $u$ is of class $C^k$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-euler-lagrange-equation` the function $\pi=f_p[u]$ is continuously differentiable. We extend $u$ and $\pi$ to continuously differentiable functions on $\mathbb{R}$ that are affine outside $[a,b]$. Let $t_0\in[a,b]$. Near the point $(t_0,u'(t_0))$ the function
$$
\Phi(t,p)=f_p(t,u(t),p)-\pi(t)
$$
is defined and of class $C^1$. We have $\Phi(t,u'(t))=0$ for $t\in[a,b]$ near $t_0$, and the derivative of $\Phi$ with respect to $p$ at $(t_0,u'(t_0))$ is the invertible matrix $f_{pp}[u](t_0)$. By {prf:ref}`thm-implicit-function` there is a function $q$ of class $C^1$ near $t_0$ such that for $(t,p)$ near $(t_0,u'(t_0))$ the equation
$\Phi(t,p)=0$ is equivalent to $p=q(t)$. As $u'$ is continuous, $u'(t)=q(t)$ for $t\in[a,b]$ near $t_0$. So $u'$ is continuously differentiable. Now we differentiate $f_p[u]$ by the chain rule in {prf:ref}`thm-euler-lagrange-equation`(1)(c) and solve for $u''$.

(2) The function $h=f_{pp}^{-1}(f_x-f_{pt}-f_{px}p)$ is of class $C^{k-2}$ on the open set of the points of $U$ where $f_{pp}$ is invertible, and $u''=h[u]$. If $u$ is of class $C^j$ with $2\le j<k$, then $u'$ is of class $C^{j-1}$ and $j-1\le k-2$, so $h[u]$ is of class $C^{j-1}$, and $u$ is of class $C^{j+1}$. By
induction $u$ is of class $C^k$.
:::

:::{prf:theorem} First integrals
:label: thm-first-integrals-of-euler-lagrange

Let $F$ be the variational integral with the Lagrangian $f\colon U\to\mathbb{R}$ of class $C^1$, let $u\in C^1_U$, and let
$$
E(t)=f\bigl(t,u(t),u'(t)\bigr)-u'(t)\cdot f_p\bigl(t,u(t),u'(t)\bigr)\qquad(t\in[a,b]).
$$

1. If $u$ is an extremal and $f$ does not depend on the coordinate $x_i$, that is, $\frac{\partial f}{\partial x_i}=0$ on $U$, then $\frac{\partial f}{\partial p_i}(t,u(t),u'(t))$ is constant.
1. If $u$ is an extremal of class $C^2$, then $E'(t)=f_t(t,u(t),u'(t))$ for all $t$. In particular $E$ is constant if $f$ does not depend on $t$.
1. If $u$ is a local minimiser of $F$ on the set of all $v\in C^1_U$ with $v(a)=u(a)$ and $v(b)=u(b)$, then $E$ is continuously differentiable and $E'(t)=f_t(t,u(t),u'(t))$ for all $t$.
1. Let $n=1$, let $f$ and $u$ be of class $C^2$, and let $E'(t)=f_t(t,u(t),u'(t))$ for all $t$. If $u'$ is not identically $0$ on any interval of positive length, then $u$ is an extremal.
:::

:::{prf:proof}
(1) is the $i$-th component of the equation in {prf:ref}`thm-euler-lagrange-equation`(1)(c).

(2) The chain rule and the Euler–Lagrange equation give
$$
E'=f_t[u]+f_x[u]\cdot u'+f_p[u]\cdot u''-u''\cdot f_p[u]-u'\cdot\bigl(f_p[u]\bigr)'=f_t[u].
$$

(3) Let $\eta$ be a test function on $(a,b)$. For small $|\varepsilon|$ the function $\tau_\varepsilon(s)=s+\varepsilon\eta(s)$ has a positive derivative and maps $[a,b]$ onto itself. Let $v_\varepsilon=u\circ\tau_\varepsilon^{-1}$. Then
$$
v_\varepsilon(\tau_\varepsilon(s))=u(s),\qquad v_\varepsilon'(\tau_\varepsilon(s))=\frac{u'(s)}{1+\varepsilon\eta'(s)}.
$$
Since $u$ and $u'$ are uniformly continuous and $|\tau_\varepsilon(s)-s|\le|\varepsilon|\max|\eta|$, these formulas show that $v_\varepsilon\to u$ in $C^1([a,b],\mathbb{R}^n)$ as $\varepsilon\to0$. Moreover $v_\varepsilon(a)=u(a)$ and $v_\varepsilon(b)=u(b)$. So $F(v_\varepsilon)\ge F(u)$ for small $|\varepsilon|$. We substitute $t=\tau_\varepsilon(s)$:
$$
F(v_\varepsilon)=\int_a^bf\Bigl(s+\varepsilon\eta(s),\,u(s),\,\frac{u'(s)}{1+\varepsilon\eta'(s)}\Bigr)\bigl(1+\varepsilon\eta'(s)\bigr)\,ds.
$$
The derivative of the integrand with respect to $\varepsilon$ is continuous in $(s,\varepsilon)$. So we may differentiate under the integral sign ({prf:ref}`thm-integrals-with-parameter`), and the derivative at $\varepsilon=0$ is $0$:
$$
0=\int_a^b\bigl(f_t[u]\,\eta-(f_p[u]\cdot u')\,\eta'+f[u]\,\eta'\bigr)\,ds=\int_a^b\bigl(f_t[u]\,\eta+E\,\eta'\bigr)\,ds.
$$
Let $T(t)=\int_a^tf_t[u]\,ds$. Integration by parts gives $\int_a^b(E-T)\,\eta'\,ds=0$ for all test functions $\eta$. By {prf:ref}`lem-du-bois-reymond`(2) the function $E-T$ is constant.

(4) The function $f_p[u]$ is continuously differentiable, and the computation in (2) gives $0=E'-f_t[u]=u'\bigl(f_x[u]-(f_p[u])'\bigr)$. So the continuous function $f_x[u]-(f_p[u])'$ is $0$ at all points with $u'\ne0$. These points are dense in $[a,b]$, so it is $0$ everywhere.
:::

In (4) the hypothesis on $u'$ is needed. If $f$ does not depend on $t$, then $E$ is constant for every constant function $u=x_0$, but $u$ is an extremal only if $f_x(x_0,0)=0$.

For $f(t,x,p)=\frac m2|p|^2-V(x)$ the Euler–Lagrange equation is Newton's equation $mu''=-\nabla V(u)$ for a point of mass $m$ in the field of the potential $V$, and $-E=\frac m2|u'|^2+V(u)$ is the energy. By (2) it is constant along every motion.

:::{prf:example} Shortest graphs, and surfaces of revolution of least area
:label: ex-shortest-graphs-and-surfaces-of-revolution

1. Let $x_0,x_1\in\mathbb{R}^n$. The length of the graph of $u\in C^1([a,b],\mathbb{R}^n)$ is $F(u)=\int_a^b\sqrt{1+|u'|^2}\,dt$. The Lagrangian $f(t,x,p)=\sqrt{1+|p|^2}$ is convex and does not depend on $x$. So for an extremal
   the vector $f_p[u]=\frac{u'}{\sqrt{1+|u'|^2}}$ is constant. The map $p\mapsto\frac p{\sqrt{1+|p|^2}}$ is injective. So $u'$ is constant, and the extremals are the affine functions. By {prf:ref}`thm-euler-lagrange-equation`(3) and (4) the affine function with $u(a)=x_0$ and $u(b)=x_1$ is the only
   minimiser of the length among the functions with these values at $a$ and $b$.
1. Let $n=1$. The graph of a positive function $u\in C^1([a,b],\mathbb{R})$ that is rotated about the $t$-axis gives a surface of the area $2\pi F(u)$ with $F(u)=\int_a^bu\sqrt{1+u'^2}\,dt$. The Lagrangian $f(t,x,p)=x\sqrt{1+p^2}$ is of class $C^\infty$ on the set $x>0$. We have
   $f_{pp}=x(1+p^2)^{-3/2}>0$. So by {prf:ref}`thm-regularity-of-extremals` every positive extremal is of class $C^\infty$, and by {prf:ref}`thm-first-integrals-of-euler-lagrange`(2) there is a constant $c$ with

   $$
   u\sqrt{1+u'^2}-u'\,\frac{uu'}{\sqrt{1+u'^2}}=\frac u{\sqrt{1+u'^2}}=c.
   $$

   Clearly $c>0$. We insert this into the Euler–Lagrange equation $\bigl(\frac{uu'}{\sqrt{1+u'^2}}\bigr)'=\sqrt{1+u'^2}$ and get $cu''=\frac uc$. So $u(t)=\alpha e^{t/c}+\beta e^{-t/c}$, and $c^2=u^2-c^2u'^2=4\alpha\beta$. As $u>0$, the numbers $\alpha$ and $\beta$ are positive. With $e^{-t_0/c}=\frac{2\alpha}c$ we get

   $$
   u(t)=c\cosh\frac{t-t_0}c.
   $$

   Conversely, these functions satisfy the Euler–Lagrange equation. Their graphs are called *catenaries*.
1. We continue (2) with the interval $[-\ell,\ell]$ and the end values $u(-\ell)=u(\ell)=r>0$. Then $t_0=0$, and the condition for $c$ is $\frac{\cosh s}s=\frac r\ell$ with $s=\frac\ell c$. The derivative of $\frac{\cosh s}s$ on $(0,\infty)$ has the sign of $s\sinh s-\cosh s$. This function is strictly increasing, because its derivative is $s\cosh s$, and
   it has one zero $s_0=1.1996\ldots$. So $\frac{\cosh s}s$ has the least value $\kappa=\frac{\cosh s_0}{s_0}=1.5088\ldots$, and it tends to $\infty$ for $s\to0$ and for $s\to\infty$. For $r>\kappa\ell$ there are exactly two positive extremals with these end values. For $r<\kappa\ell$ there is none. In this case, by {prf:ref}`thm-euler-lagrange-equation`(3), the area has no
   minimum on the set of the positive functions in $C^1([-\ell,\ell],\mathbb{R})$ with these end values.
:::

## Free ends and constraints

:::{prf:theorem} Free ends and moving ends
:label: thm-natural-boundary-conditions

Let $F$ be the variational integral with the Lagrangian $f\colon U\to\mathbb{R}$ of class $C^1$, and let $u\in C^1_U$.

1. Let $M\subseteq\mathbb{R}^n$ with $u(b)\in M$, and let $u$ be a local minimiser of $F$ on the set of all $v\in C^1_U$ with $v(a)=u(a)$ and $v(b)\in M$. Then $u$ is an extremal, and $f_p\bigl(b,u(b),u'(b)\bigr)\cdot\gamma'(0)=0$ for every map $\gamma\colon(-1,1)\to M$ with $\gamma(0)=u(b)$ that is differentiable at $0$ as a map to $\mathbb{R}^n$.
1. (Natural boundary condition) In particular, if $M=\mathbb{R}^n$, then $f_p\bigl(b,u(b),u'(b)\bigr)=0$.
1. (Transversality) Let $\psi$ be a function of class $C^1$ from an open interval that contains $b$ to $\mathbb{R}^n$, with $\psi(b)=u(b)$. Put $u(t)=u(b)+(t-b)u'(b)$ for $t>b$. Suppose that there is $\delta>0$ such that

   $$
   F(u)\le\int_a^\beta f\bigl(t,v(t),v'(t)\bigr)\,dt
   $$

   for all $\beta$ with $|\beta-b|<\delta$ in the domain of $\psi$ and all $v\in C^1([a,\beta],\mathbb{R}^n)$ with $v(a)=u(a)$, $v(\beta)=\psi(\beta)$, and $|v-u|+|v'-u'|<\delta$ on $[a,\beta]$ for which the graph condition $(t,v(t),v'(t))\in U$ holds on $[a,\beta]$. Then $u$ is an extremal, and

   $$
   f\bigl(b,u(b),u'(b)\bigr)+\bigl(\psi'(b)-u'(b)\bigr)\cdot f_p\bigl(b,u(b),u'(b)\bigr)=0.
   $$

Corresponding statements hold for the end $a$.
:::

:::{prf:proof}
In each case $u$ is a local minimiser among the functions with the same values at $a$ and $b$. So it is an extremal by {prf:ref}`thm-euler-lagrange-equation`(3). Let $\theta(t)=\frac{t-a}{b-a}$.

(1) For $s$ near $0$ let $v_s=u+\theta\,(\gamma(s)-u(b))$. Then $v_s(a)=u(a)$ and $v_s(b)=\gamma(s)\in M$. The map $s\mapsto v_s$ to $C^1([a,b],\mathbb{R}^n)$ is differentiable at $0$ with the derivative $\theta\gamma'(0)$. So by {prf:ref}`prop-first-variation-of-a-variational-integral`(1) the function $s\mapsto F(v_s)$ is differentiable at $0$. It has a
local minimum there, so by {prf:ref}`thm-euler-lagrange-equation`(2)
$$
0=\delta F(u)(\theta\gamma'(0))=f_p[u](b)\cdot\gamma'(0).
$$

(2) Every vector $w\in\mathbb{R}^n$ is $\gamma'(0)$ for $\gamma(s)=u(b)+sw$.

(3) For $\beta$ near $b$ let $c(\beta)=\frac{\psi(\beta)-u(\beta)}{\beta-a}$ and $v_\beta(t)=u(t)+(t-a)c(\beta)$ for $t\in[a,\beta]$. Then $v_\beta(a)=u(a)$ and $v_\beta(\beta)=\psi(\beta)$. The function $c$ is continuously differentiable with $c(b)=0$ and $c'(b)=\frac{\psi'(b)-u'(b)}{b-a}$. So $v_\beta$ satisfies the conditions for $v$ if $\beta$ is near $b$, and the function
$$
G(\beta)=\int_a^\beta f\bigl(t,\,u(t)+(t-a)c(\beta),\,u'(t)+c(\beta)\bigr)\,dt
$$
has a local minimum at $b$. Here $\beta$ is the upper limit of the integral, and it is also in the integrand. So $G(\beta)=H(\beta,\beta)$, where the first variable of $H$ is the upper limit and the second one is the variable in the integrand. The integrand and its derivative
with respect to $\beta$ are continuous in $(t,\beta)$. So $H$ has continuous partial derivatives, and the chain rule gives
$$
0=G'(b)=f[u](b)+\int_a^b\bigl(f_x[u]\cdot(t-a)c'(b)+f_p[u]\cdot c'(b)\bigr)\,dt.
$$
The integral is $\delta F(u)\varphi$ with $\varphi(t)=(t-a)c'(b)$. By {prf:ref}`thm-euler-lagrange-equation`(2) it is $f_p[u](b)\cdot(\psi'(b)-u'(b))$.
:::

For the length, $f(t,x,p)=\sqrt{1+p^2}$ with $n=1$, the condition in (3) is $1+\psi'(b)u'(b)=0$. So the shortest segment from a point to a curve is orthogonal to the curve. The integral $\int_0^1(u'^2+u^2)\,dt$ of the introduction, with the condition $u(0)=1$ and a free end at $1$, has the
natural boundary condition $u'(1)=0$. The solution of $u''=u$ with $u(0)=1$ and $u'(1)=0$ is $u(t)=\frac{\cosh(1-t)}{\cosh1}$, and it is the only minimiser, because $F(u+\varphi)=F(u)+F(\varphi)$ if $\varphi(0)=0$.

:::{prf:theorem} Integral constraints
:label: thm-integral-constraints-multipliers

Let $F,G_1,\dots,G_m$ be the variational integrals with the Lagrangians $f,g_1,\dots,g_m\colon U\to\mathbb{R}$ of class $C^1$. Let $u\in C^1_U$ be a local minimiser of $F$ on the set of all $v\in C^1_U$ with $v(a)=u(a)$, $v(b)=u(b)$, and $G_j(v)=G_j(u)$ for $1\le j\le m$. Then there are real numbers
$\lambda_0,\dots,\lambda_m$, not all $0$, such that $u$ is an extremal of $\lambda_0f+\lambda_1g_1+\dots+\lambda_mg_m$. If $u$ is not an extremal of any linear combination of $g_1,\dots,g_m$ with coefficients that are not all $0$, then one can take $\lambda_0=1$.
:::

:::{prf:proof}
Let $X$ be the Banach space of all $\varphi\in C^1([a,b],\mathbb{R}^n)$ with $\varphi(a)=\varphi(b)=0$, and let $O$ be the open set of all $\varphi\in X$ with $u+\varphi\in C^1_U$. By {prf:ref}`prop-first-variation-of-a-variational-integral`(1) the functions $\varphi\mapsto F(u+\varphi)$ and $\varphi\mapsto G_j(u+\varphi)$ are continuously differentiable on $O$,
and so they are strictly differentiable at $0$ ({prf:ref}`thm-continuous-derivatives`). The first one has a local minimum at $0$ on the set where the others have the same values as at $0$. By {prf:ref}`thm-lagrange-multipliers`(2) there are $\lambda_0,\dots,\lambda_m$, not all $0$, with
$$
\lambda_0\,\delta F(u)\varphi+\lambda_1\,\delta G_1(u)\varphi+\dots+\lambda_m\,\delta G_m(u)\varphi=0\qquad(\varphi\in X).
$$
So $u$ is an extremal of the linear combination. If $\lambda_0=0$, then $u$ is an extremal of a linear combination of $g_1,\dots,g_m$ with coefficients that are not all $0$. If this is excluded, we divide by $\lambda_0$.
:::

:::{prf:example} Greatest area under a graph of given length
:label: ex-greatest-area-under-a-graph

Let $n=1$ and $L>b-a$. We look for the greatest value of $\int_a^bu\,dt$ among the functions $u\in C^1([a,b],\mathbb{R})$ with $u(a)=u(b)=0$ whose graph has the length $\int_a^b\sqrt{1+u'^2}\,dt=L$. Let $\ell=\frac{b-a}2$ and $m=\frac{a+b}2$.

1. Let $u$ be a function with the greatest value. By {prf:ref}`thm-integral-constraints-multipliers` it is an extremal of $-\lambda_0x+\lambda_1\sqrt{1+p^2}$, where $\lambda_0$ and $\lambda_1$ are not both $0$. If $\lambda_0=0$, then $u$ would be affine by {prf:ref}`ex-shortest-graphs-and-surfaces-of-revolution`(1), so $u=0$ and $L=b-a$, which is excluded. So let
   $\lambda_0=1$ and $\lambda=\lambda_1$. The Euler–Lagrange equation is $\bigl(\frac{\lambda u'}{\sqrt{1+u'^2}}\bigr)'=-1$. So $\lambda\ne0$, and there is $t_0$ with

   $$
   \frac{u'}{\sqrt{1+u'^2}}=-\frac{t-t_0}\lambda,\qquad|t-t_0|<|\lambda|,\qquad u'=-\frac{|\lambda|}\lambda\cdot\frac{t-t_0}{\sqrt{\lambda^2-(t-t_0)^2}}.
   $$

   So $u=x_0\pm\sqrt{\lambda^2-(t-t_0)^2}$, and the graph is an arc of a circle of radius $|\lambda|$. From $u(a)=u(b)$ we get $t_0=m$, so $\ell<|\lambda|$, and the length of the arc is $L=2|\lambda|\arcsin\frac\ell{|\lambda|}$.
1. On $[0,1]$ the function $\arcsin$ is strictly convex with $\arcsin0=0$. So $\frac{\arcsin s}s$ is strictly increasing on $(0,1]$, with values from $1$ to $\frac\pi2$. Hence an arc as in (1) exists if and only if $b-a<L<\frac\pi2(b-a)$, and then $|\lambda|$ is determined by $L$. For $L\ge\frac\pi2(b-a)$ no function $u$ gives the greatest
   value.
1. Let $b-a<L<\frac\pi2(b-a)$, let $\lambda>0$ be the radius in (2), and let $u(t)=\sqrt{\lambda^2-(t-m)^2}-\sqrt{\lambda^2-\ell^2}$. This is an extremal of the Lagrangian $-x+\lambda\sqrt{1+p^2}$, which is convex in $(x,p)$. By {prf:ref}`thm-euler-lagrange-equation`(4) every $v$ with the same end values satisfies

   $$
   -\int_a^bv\,dt+\lambda\int_a^b\sqrt{1+v'^2}\,dt\ge-\int_a^bu\,dt+\lambda L.
   $$

   If the graph of $v$ has the length $L$, then $\int_a^bv\,dt\le\int_a^bu\,dt$. So the upper arc of the circle gives the greatest area. By (1) it is the only function with this property, because the lower arc gives a negative integral.
:::

:::{prf:theorem} Constraints at every point
:label: thm-pointwise-constraints-multipliers

Let $f\colon U\to\mathbb{R}$ be of class $C^2$ and $F$ its variational integral. Let $V\subseteq\mathbb{R}\times\mathbb{R}^n$ be open and $g\colon V\to\mathbb{R}^m$ of class $C^2$, such that the $m\times n$ matrix $g_x(t,x)$ of the partial derivatives with respect to $x$ has the rank $m$ at all $(t,x)\in V$ with $g(t,x)=0$.
Let $u\in C^1_U$ be of class $C^2$ with $(t,u(t))\in V$ and $g(t,u(t))=0$ for all $t\in[a,b]$, and a local minimiser of $F$ on the set of all $v\in C^1_U$ with $v(a)=u(a)$, $v(b)=u(b)$, and $(t,v(t))\in V$ and $g(t,v(t))=0$ for all $t\in[a,b]$. Then there is exactly one function $\lambda\colon[a,b]\to\mathbb{R}^m$ with
$$
\frac d{dt}\,f_p\bigl(t,u(t),u'(t)\bigr)=f_x\bigl(t,u(t),u'(t)\bigr)+g_x\bigl(t,u(t)\bigr)^{\mathsf T}\lambda(t)\qquad(t\in[a,b]),
$$
and $\lambda$ is continuous.
:::

:::{prf:proof}
Let $B(t)=g_x(t,u(t))$. The entries of $B$ are continuously differentiable, and $B(t)$ has the rank $m$. So the matrix $BB^{\mathsf T}$ is invertible at every $t$.

Let $X$ and $Y$ be the Banach spaces of the functions in $C^1([a,b],\mathbb{R}^n)$ and in $C^1([a,b],\mathbb{R}^m)$ that are $0$ at $a$ and $b$. By {prf:ref}`prop-first-variation-of-a-variational-integral` the maps $\varphi\mapsto F(u+\varphi)$ and $H\colon\varphi\mapsto g(\cdot,u+\varphi)$ are continuously differentiable near $0$ in $X$, with values in
$\mathbb{R}$ and $Y$ and with the derivatives $\delta F(u)$ and $\varphi\mapsto B\varphi$ at $0$. The operator $DH(0)$ maps $X$ onto $Y$, because $B\varphi=y$ for $\varphi=B^{\mathsf T}(BB^{\mathsf T})^{-1}y$. The function $F(u+\varphi)$ has a local minimum at $0$ on the set of the $\varphi$ with $H(\varphi)=0$. By {prf:ref}`thm-lagrange-multipliers`(1) there is a functional $\Lambda$ on $Y$
with $\delta F(u)\varphi=\Lambda(B\varphi)$ for all $\varphi\in X$. In particular $\delta F(u)\varphi=0$ if $B\varphi=0$.

Let $Q=1-B^{\mathsf T}(BB^{\mathsf T})^{-1}B$. This is a symmetric matrix with $BQ=0$ whose entries are continuously differentiable. Let $w=(f_p[u])'-f_x[u]$, which is a continuous function, since $f$ and $u$ are of class $C^2$. Let the components of $\psi\colon[a,b]\to\mathbb{R}^n$ be test functions. For $\varphi=Q\psi$ we have $B\varphi=0$, and integration by parts gives
$$
0=\delta F(u)\varphi=-\int_a^bw\cdot Q\psi\,dt=-\int_a^bQw\cdot\psi\,dt.
$$
By {prf:ref}`lem-du-bois-reymond`(1) $Qw=0$, that is, $w=B^{\mathsf T}\lambda$ with $\lambda=(BB^{\mathsf T})^{-1}Bw$. This function is continuous. Since $B^{\mathsf T}$ is injective, $\lambda$ is unique.
:::

:::{prf:example} Extremals on the sphere
:label: ex-extremals-on-the-sphere

Let $n\ge2$, and let $u\in C^1([a,b],\mathbb{R}^n)$ be of class $C^2$ with $|u(t)|=1$ for all $t$, and a local minimiser of $\frac12\int_a^b|u'|^2\,dt$ among the functions with these values at $a$ and $b$ and values in the sphere. We take $g(t,x)=\frac12(|x|^2-1)$. So $g_x(t,x)=x$, which is not $0$ on the sphere. By {prf:ref}`thm-pointwise-constraints-multipliers` there is a continuous function $\lambda$ with $u''=\lambda u$. From
$|u|^2=1$ we get $u\cdot u'=0$ and $u\cdot u''=-|u'|^2$. So $\lambda=-|u'|^2$. Moreover $(|u'|^2)'=2\lambda\,u\cdot u'=0$, so $\omega=|u'|$ is constant and
$$
u''=-\omega^2u.
$$
If $\omega>0$, then $u(t)=\cos(\omega(t-a))\,u(a)+\sin(\omega(t-a))\,\frac{u'(a)}\omega$. The vectors $u(a)$ and $\frac{u'(a)}\omega$ are orthonormal. So $u$ runs with constant speed on a great circle, the intersection of the sphere with a plane through $0$.
:::

## Coordinates, second derivatives, and several variables

:::{prf:proposition} Change of coordinates
:label: prop-euler-lagrange-change-of-coordinates

Let $F$ be the variational integral with the Lagrangian $f\colon U\to\mathbb{R}$ of class $C^1$.

1. Let $S$ be a real function of class $C^2$ on an open set $V\subseteq\mathbb{R}\times\mathbb{R}^n$ with $(t,x)\in V$ for all $(t,x,p)\in U$, and let $\tilde f(t,x,p)=f(t,x,p)+S_t(t,x)+S_x(t,x)\cdot p$. The variational integral $\tilde F$ with the Lagrangian $\tilde f$ satisfies

   $$
   \tilde F(u)=F(u)+S(b,u(b))-S(a,u(a))\qquad(u\in C^1_U),
   $$

   and it has the same extremals as $F$.
1. Let $V\subseteq\mathbb{R}\times\mathbb{R}^n$ be open, and let $h\colon V\to\mathbb{R}^n$ be of class $C^2$, such that the matrix $h_y(t,y)$ of the partial derivatives with respect to $y$ is invertible for all $(t,y)\in V$. Let

   $$
   \hat f(t,y,q)=f\bigl(t,\,h(t,y),\,h_t(t,y)+h_y(t,y)\,q\bigr)
   $$

   on the open set $\hat U$ of the points $(t,y,q)$ for which $(t,y)\in V$ and the right-hand side is defined. Let $v\in C^1_{\hat U}$ and $u(t)=h(t,v(t))$. Then $u\in C^1_U$, and the variational integral $\hat F$ with the Lagrangian $\hat f$ satisfies $\hat F(v)=F(u)$. The function $v$ is an extremal of $\hat F$ if and only if $u$ is an extremal of $F$.
:::

:::{prf:proof}
(1) The function $S_t[u]+S_x[u]\cdot u'$ is the derivative of $t\mapsto S(t,u(t))$. This gives the formula. Let the components of $\varphi$ be test functions. Then $\varepsilon\varphi(a)=\varepsilon\varphi(b)=0$, so $\tilde F(u+\varepsilon\varphi)-F(u+\varepsilon\varphi)$ does not depend on $\varepsilon$, and $\delta\tilde F(u)\varphi=\delta F(u)\varphi$.

(2) By the chain rule $u'=h_t(t,v)+h_y(t,v)v'$. So $u\in C^1_U$ and $\hat F(v)=F(u)$. This holds for all $v\in C^1_{\hat U}$, so $\hat F=F\circ H$, where $H(v)=h(\cdot,v(\cdot))$. By the chain rule and {prf:ref}`prop-first-variation-of-a-variational-integral`(1) and (2)
$$
\delta\hat F(v)\psi=\delta F(u)(B\psi)\qquad\text{with }B(t)=h_y(t,v(t)).
$$
The entries of $B$ and $B^{-1}$ are continuously differentiable. So $\psi\mapsto B\psi$ is a bijection of the set of the functions in $C^1([a,b],\mathbb{R}^n)$ that are $0$ at $a$ and $b$ onto itself. By {prf:ref}`thm-euler-lagrange-equation`(2) a function is an extremal if and only if its first variation is $0$ on this set.
:::

For example, for a point of mass $1$ in the plane in the field of the potential $W(|x|)$ the Lagrangian $\frac12|p|^2-W(|x|)$ becomes $\frac12(\varrho'^2+\varrho^2\vartheta'^2)-W(\varrho)$ in polar coordinates $x=(\varrho\cos\vartheta,\varrho\sin\vartheta)$ with $\varrho>0$. So the equations of motion are
$$
\varrho''=\varrho\,\vartheta'^2-W'(\varrho)\qquad\text{and}\qquad(\varrho^2\vartheta')'=0.
$$
The second one says that the line from $0$ to the point covers equal areas in equal times.

:::{prf:theorem} Necessary condition of Legendre
:label: thm-legendre-necessary-condition

Let $F$ be the variational integral with a Lagrangian $f\colon U\to\mathbb{R}$ of class $C^2$, and let $u\in C^1_U$ be a local minimiser of $F$ on the set of all $v\in C^1_U$ with $v(a)=u(a)$ and $v(b)=u(b)$. Then the symmetric matrix $f_{pp}\bigl(t,u(t),u'(t)\bigr)$ is positive semidefinite for all $t\in[a,b]$.
:::

:::{prf:proof}
Let $\varphi\in C^1([a,b],\mathbb{R}^n)$ with $\varphi(a)=\varphi(b)=0$. The function $\varepsilon\mapsto F(u+\varepsilon\varphi)$ has a local minimum at $0$. We differentiate twice under the integral sign, and the second derivative at $0$ is not negative:
$$
\int_a^b\bigl(\varphi\cdot f_{xx}[u]\varphi+2\,\varphi'\cdot f_{px}[u]\varphi+\varphi'\cdot f_{pp}[u]\varphi'\bigr)\,dt\ge0.
$$
Let $s\in(a,b)$ and $\xi\in\mathbb{R}^n$, and let $\eta\ne0$ be a real function of class $C^\infty$ on $\mathbb{R}$ that is $0$ outside $(-1,1)$. For small $r>0$ we take $\varphi(t)=r\,\eta\bigl(\frac{t-s}r\bigr)\xi$. Then $\varphi'(t)=\eta'\bigl(\frac{t-s}r\bigr)\xi$, and $\varphi$ and $\varphi'$ are $0$ outside $[s-r,s+r]$. The first two terms of the
integrand are bounded by a constant times $r$, so their integral is at most a constant times $r^2$. We divide by $r$ and substitute $t=s+ry$:
$$
\int_{-1}^1\eta'(y)^2\;\xi\cdot f_{pp}[u](s+ry)\,\xi\,dy\ge-C\,r
$$
with a constant $C$. For $r\to0$ we get $\xi\cdot f_{pp}[u](s)\,\xi\int_{-1}^1\eta'^2\,dy\ge0$, and the integral is positive. So the claim holds for $t\in(a,b)$, and by continuity for $t\in[a,b]$.
:::

The condition is not sufficient for a minimum, even if $f_{pp}$ is positive definite. Let $F(u)=\int_0^b(u'^2-u^2)\,dt$ with $b>\pi$. The function $u=0$ is an extremal and $f_{pp}=2$. But for $\varphi(t)=\varepsilon\sin\frac{\pi t}b$ we have $F(\varphi)=\varepsilon^2\bigl(\frac{\pi^2}{b^2}-1\bigr)\frac b2<0$ for all $\varepsilon\neq0$. So $u=0$ is not
a local minimiser among the functions that are $0$ at $0$ and $b$.

For functions of several variables the same method gives a partial differential equation.

:::{prf:theorem} Several independent variables
:label: thm-euler-lagrange-several-variables

Let $\Omega\subseteq\mathbb{R}^N$ be open, let $f\colon\Omega\times\mathbb{R}\times\mathbb{R}^N\to\mathbb{R}$, $(x,z,p)\mapsto f(x,z,p)$, be of class $C^2$, and let $u\colon\Omega\to\mathbb{R}$ be of class $C^2$. For $\varphi\in C_c^\infty(\Omega)$ let
$$
\Delta(\varphi)=\int_\Omega\Bigl(f\bigl(x,u+\varphi,\nabla u+\nabla\varphi\bigr)-f\bigl(x,u,\nabla u\bigr)\Bigr)\,dx,
$$
where the integrand is $0$ outside the support of $\varphi$.

1. Suppose that for every $\varphi\in C_c^\infty(\Omega)$ we have $\Delta(\varepsilon\varphi)\ge0$ for all sufficiently small $|\varepsilon|$. Then

   $$
   \sum_{i=1}^N\frac\partial{\partial x_i}\Bigl(\frac{\partial f}{\partial p_i}\bigl(x,u(x),\nabla u(x)\bigr)\Bigr)=\frac{\partial f}{\partial z}\bigl(x,u(x),\nabla u(x)\bigr)\qquad(x\in\Omega).
   $$

1. Let $f(x,\cdot,\cdot)$ be convex for every $x\in\Omega$, and let $u$ satisfy this equation. Then $\Delta(\varphi)\ge0$ for all $\varphi\in C_c^\infty(\Omega)$.
:::

:::{prf:proof}
Let $f_z$ and $f_p$ be the derivative and the gradient of $f$ with respect to $z$ and $p$, taken at $(x,u(x),\nabla u(x))$. They are functions of class $C^1$ on $\Omega$. For $\varphi\in C_c^\infty(\Omega)$ the vector field $\varphi f_p$, extended by $0$, is of class $C^1$ on $\mathbb{R}^N$ with compact support. So the integral of each partial derivative of its components
is $0$, by Fubini's theorem and integration in this variable. This gives
$$
\int_\Omega\bigl(f_z\,\varphi+f_p\cdot\nabla\varphi\bigr)\,dx=\int_\Omega\Bigl(f_z-\sum_{i=1}^N\frac{\partial f_{p_i}}{\partial x_i}\Bigr)\varphi\,dx.
$$

(1) The left side is the derivative of $\varepsilon\mapsto\Delta(\varepsilon\varphi)$ at $0$. We can differentiate under the integral sign, because the derivative of the integrand is continuous and the support of $\varphi$ is compact. The function has a local minimum at $0$, so the integrals are $0$. By
{prf:ref}`lem-fundamental-lemma-calculus-variations` the continuous function in the bracket on the right is $0$.

(2) By {prf:ref}`prop-convex-variational-inequality` the integrand of $\Delta(\varphi)$ is at least $f_z\varphi+f_p\cdot\nabla\varphi$. By the formula above the integral of this function is $0$.
:::

For $f(x,z,p)=\frac12|p|^2+g(x)z$ with a function $g$ of class $C^2$ the equation is Poisson's equation $\sum_i\frac{\partial^2u}{\partial x_i^2}=g$, and for $g=0$ Laplace's equation. For $f(x,z,p)=\sqrt{1+|p|^2}$ the integral is the area of the graph of $u$, and the equation is the *minimal surface equation*
$$
\sum_{i=1}^N\frac\partial{\partial x_i}\,\frac{\frac{\partial u}{\partial x_i}}{\sqrt{1+|\nabla u|^2}}=0.
$$
For $N=2$ and the variables $(x,y)$ it is, after multiplication by $(1+|\nabla u|^2)^{3/2}$,
$$
(1+u_y^2)\,u_{xx}-2u_xu_y\,u_{xy}+(1+u_x^2)\,u_{yy}=0.
$$
The affine functions are solutions. Another solution is $u(x,y)=\log\frac{\cos y}{\cos x}$ for $|x|,|y|<\frac\pi2$: here $u_x=\tan x$, $u_y=-\tan y$, and $u_{xy}=0$, and the left side is $\frac1{\cos^2y}\cdot\frac1{\cos^2x}-\frac1{\cos^2x}\cdot\frac1{\cos^2y}=0$. Both Lagrangians are convex in $(z,p)$, so the solutions are minimisers in the sense of (2).

% history

The book of Hadamard describes how Euler derived the equation by replacing the curve by a polygon,
and how Lagrange replaced this by the method of variations (nos. 34–36, pp. 38–41 of
{cite}`Hadamard1910`). In an appendix to his essay on this method Lagrange also treated surfaces.
He derived the equation for the surface of least area with a given boundary, by integration by
parts in each of the two variables (Appendice I, pp. 353–356 of {cite}`Lagrange1762`).

In 1879 du Bois-Reymond proved the fundamental lemma with functions that have continuous
derivatives of all orders and are $0$ outside an interval (Arts. 8 and 10–12, pp. 297–304 of
{cite}`duBoisReymond1879`). For the shortest line he supposed only that the first derivative is
continuous. He read the condition that the variation is $0$ at both ends as a condition on the
integral of its derivative, and concluded that $\frac{u'}{\sqrt{1+u'^2}}$ is constant (Art. 18,
pp. 312–313 of {cite}`duBoisReymond1879`). Textbooks at the beginning of the twentieth century
paid attention to the assumptions on the derivatives. In the lectures of Bolza the equation is
first derived for minimisers of class $C^2$ and then for those of class $C^1$, by two proofs of
the lemma on $\int g\eta'\,dt$, of which he attributes one to du Bois-Reymond and the other to
Hilbert (§§5–6, pp. 20–26 of {cite}`Bolza1904`). He also proves that the second derivative exists
where $f_{pp}\neq0$, and says that Hilbert pointed out this question in lectures of 1899 (§6, pp.
24–26 of {cite}`Bolza1904`). His book contains the first integral for $f_t=0$ with the catenaries
(§7, pp. 27–28 of {cite}`Bolza1904`), the condition of Legendre (§11, pp. 46–48 of
{cite}`Bolza1904`), the condition at an end that moves on a curve (§8, p. 36 of
{cite}`Bolza1904`), and the multiplier for integral constraints with the example of the circle
(§39, pp. 206–211 of {cite}`Bolza1904`).

Hadamard treats functions with several components and constraints at every point, where the
multiplier is a function (no. 121 bis, pp. 132–134 of {cite}`Hadamard1910`), and several integral
constraints (nos. 174–187 of {cite}`Hadamard1910`).

A short modern account for functions of one variable, with examples of extremals that are not
twice differentiable, is the first chapter of the book of Buttazzo, Giaquinta, and Hildebrandt
{cite:p}`ButtazzoGiaquintaHildebrandt1998`. For functions of several variables the equation is in
the books of Evans (Section 8.1 of {cite}`Evans2010`) and Giusti (Introduction of
{cite}`Giusti2003`).

% formalisation-note

Mathlib has the fundamental lemma for locally integrable functions on open sets, in `Mathlib/Analysis/Distribution/AEEqOfIntegralContDiff.lean` (by Sébastien Gouëzel). Tau Ceti has the lemma of du Bois-Reymond in `TauCeti/Analysis/Distribution/DuBoisReymond.lean`, the first variation of the action of a Lagrangian and the
equivalence of stationary curves with solutions of the Euler–Lagrange equation in `TauCeti/Geometry/Symplectic/Hamiltonian/LagrangianAction.lean`, and the change of coordinates in `TauCeti/Geometry/Symplectic/Hamiltonian/EulerLagrange/Covariance.lean` (all by the Tau Ceti contributors). The statements on the action are for curves of class $C^2$. The first integrals are in `TauCeti/Geometry/Symplectic/Hamiltonian/EulerLagrange.lean` and, as a case of the theorem of Noether, in `TauCeti/Geometry/Symplectic/Hamiltonian/Noether.lean`.
For quadratic Lagrangians Tau Ceti also has the regularity of minimisers, in `TauCeti/Analysis/Calculus/Variational/QuadraticAction/Minimizer.lean`. The equation for minimisers of class $C^1$ as one statement, the regularity
of extremals for general Lagrangians, natural boundary conditions, and the multiplier theorems of this page were not found in Mathlib or Tau Ceti at these commits.
