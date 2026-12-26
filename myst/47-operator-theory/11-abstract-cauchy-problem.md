(sec-abstract-cauchy-problem)=
# The abstract Cauchy problem

The abstract Cauchy problem for a partially defined operator $A$ on a Banach space $X$ is the initial value problem $u'(t)=Au(t)$, $u(0)=x$, for functions $u\colon[0,\infty)\to X$. If $A$ generates a strongly continuous semigroup $S$, then for $x$ in the domain of $A$ the solution is the orbit $u(t)=S(t)x$; for the other $x\in X$ the orbit solves the equation only after an integration. For the Laplace operator on $L^2(\mathbb{R}^n)$ the problem is the heat equation $\partial_tu=\Delta u$, and the solution is the convolution $u(t)=h_t*x$ with the heat kernel $h_t(y)=(4\pi t)^{-n/2}e^{-|y|^2/(4t)}$ for $t>0$. The heat kernel is introduced on [](#sec-strongly-continuous-semigroups).

This page contains the following.

- Classical and mild solutions, also for the inhomogeneous equation $u'=Au+f$ ({prf:ref}`def-cauchy-problem-solutions` and {prf:ref}`prop-classical-mild-solutions`).
- Existence and uniqueness if $A$ is a generator ({prf:ref}`thm-cauchy-problem-semigroup`), the variation of constants formula ({prf:ref}`thm-inhomogeneous-cauchy-problem`), and conditions under which its solution is classical ({prf:ref}`prop-inhomogeneous-classical-solutions`).
- The generators are the closed operators for which the problem has exactly one mild solution for every initial value ({prf:ref}`thm-well-posed-cauchy-problem`).
- The Trotter–Kato theorem: semigroups converge if and only if the resolvents of their generators converge ({prf:ref}`thm-trotter-kato`).
- Approximation in small time steps: stable, consistent, and convergent schemes ({prf:ref}`def-one-step-scheme`), an estimate of the error ({prf:ref}`prop-scheme-error-bound`), the Lax equivalence theorem ({prf:ref}`thm-lax-equivalence`), and the formula $S(t)x=\lim_n(I-\frac tnA)^{-n}x$ ({prf:ref}`cor-semigroup-exponential-formula`).

On this page the scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $X$ is a Banach space over $\mathbb{F}$. Integrals are Bochner integrals ({prf:ref}`def-bochner-integral`) with respect to Lebesgue measure on intervals. A function $f\colon[0,\infty)\to X$ is called *locally integrable* if its restriction to $[0,t]$ is Bochner integrable for every $t>0$; the continuous functions are locally integrable ({prf:ref}`lem-integrals-continuous-functions`).

(sec-cauchy-problem-solutions)=
## Solutions

:::{prf:definition} Classical and mild solutions
:label: def-cauchy-problem-solutions

Let $A$ be a partially defined operator on $X$, let $x\in X$, and let $f\colon[0,\infty)\to X$ be locally integrable. The *abstract Cauchy problem* for $A$, $f$, and $x$ is
$$
u'(t)=Au(t)+f(t)\quad(t\ge0),\qquad u(0)=x.
$$
It is *homogeneous* if $f=0$.

1. Let $f$ be continuous. A *classical solution* is a continuously differentiable function $u\colon[0,\infty)\to X$ with $u(0)=x$ such that $u(t)\in D(A)$ and $u'(t)=Au(t)+f(t)$ for all $t\ge0$.
1. A *mild solution* is a continuous function $u\colon[0,\infty)\to X$ such that for all $t\ge0$
   $$
   \int_0^tu(s)\,ds\in D(A)\qquad\text{and}\qquad u(t)=x+A\int_0^tu(s)\,ds+\int_0^tf(s)\,ds.
   $$
:::

A classical solution exists only if $x\in D(A)$. A mild solution solves the equation after an integration, and its values need not belong to $D(A)$.

:::{prf:proposition} Classical solutions are smooth mild solutions
:label: prop-classical-mild-solutions

Let $A$ be a closed partially defined operator on $X$, let $x\in X$, and let $f\colon[0,\infty)\to X$ be continuous. For a function $u\colon[0,\infty)\to X$ the following are equivalent:

- (a) $u$ is a classical solution;
- (b) $u$ is a mild solution, and $u$ is continuously differentiable;
- (c) $u$ is a mild solution, $u(t)\in D(A)$ for all $t\ge0$, and $t\mapsto Au(t)$ is continuous.
:::

:::{prf:proof}
(a)$\Rightarrow$(b) and (c). The function $Au=u'-f$ is continuous. As $A$ is closed, $\int_0^tu\,ds\in D(A)$ and $A\int_0^tu\,ds=\int_0^tAu\,ds$ ({prf:ref}`thm-bochner-closed-operators`). By {prf:ref}`lem-integrals-continuous-functions`(2) this is $u(t)-x-\int_0^tf\,ds$. So $u$ is a mild solution.

(b)$\Rightarrow$(a). Let $t\ge0$. For $h>0$ let $w_h=\frac1h\int_t^{t+h}u(s)\,ds$. Then $w_h\in D(A)$, $w_h\to u(t)$ as $h\to0$, and
$$
Aw_h=\frac{u(t+h)-u(t)}h-\frac1h\int_t^{t+h}f(s)\,ds\to u'(t)-f(t).
$$
As $A$ is closed, $u(t)\in D(A)$ and $Au(t)=u'(t)-f(t)$. For $t=0$ the definition of a mild solution gives $u(0)=x$.

(c)$\Rightarrow$(b). By {prf:ref}`thm-bochner-closed-operators` we have $u(t)=x+\int_0^t(Au(s)+f(s))\,ds$. The integrand is continuous, so $u$ is continuously differentiable ({prf:ref}`lem-integrals-continuous-functions`(1)).
:::

:::{prf:theorem} The Cauchy problem for a generator
:label: thm-cauchy-problem-semigroup

Let $A$ be the generator of a strongly continuous semigroup $S$ on $X$.

1. For every $x\in X$ the function $u(t)=S(t)x$ is the only mild solution of $u'=Au$, $u(0)=x$.
1. This problem has a classical solution if and only if $x\in D(A)$, and then the classical solution is $u(t)=S(t)x$.
1. For every $x\in X$ and every locally integrable $f$ the problem $u'=Au+f$, $u(0)=x$ has at most one mild solution.
:::

:::{prf:proof}
(3) The difference $w$ of two mild solutions is a continuous function with $w(t)=Av(t)$ for $t\ge0$, where $v(t)=\int_0^tw(s)\,ds\in D(A)$. So $v$ is continuously differentiable with $v'=w=Av$ and $v(0)=0$. Let $t>0$. As in the proof of {prf:ref}`thm-semigroup-determined-by-generator`, the function $s\mapsto S(t-s)v(s)$ on $[0,t]$ has the derivative $S(t-s)v'(s)-S(t-s)Av(s)=0$. So it is constant ({prf:ref}`thm-mean-value-inequality`(2)), and $v(t)=S(t)v(0)=0$. Hence $v=0$ and $w=v'=0$.

(1) By {prf:ref}`prop-generator-orbits`(2) the orbit of $x$ is a mild solution. By (3) it is the only one.

(2) The value $u(0)=x$ of a classical solution belongs to $D(A)$. For $x\in D(A)$ the orbit is a classical solution by {prf:ref}`prop-generator-orbits`(1). A classical solution is a mild solution by {prf:ref}`prop-classical-mild-solutions`, because $A$ is closed ({prf:ref}`thm-generator-closed-densely-defined`). So it is the orbit of $x$.
:::

:::{prf:theorem} Variation of constants formula
:label: thm-inhomogeneous-cauchy-problem

Let $A$ be the generator of a strongly continuous semigroup $S$ on $X$ with the growth bound $(M,\omega)$, let $x\in X$, and let $f\colon[0,\infty)\to X$ be locally integrable. The problem $u'=Au+f$, $u(0)=x$ has exactly one mild solution, namely
$$
u(t)=S(t)x+\int_0^tS(t-s)f(s)\,ds\qquad(t\ge0).
$$
It satisfies
$$
\|u(t)\|\le Me^{\omega t}\,\|x\|+M\int_0^te^{\omega(t-s)}\,\|f(s)\|\,ds\qquad\text{for all }t\ge0.
$$
:::

:::{prf:proof}
*The integral.* Let $t>0$. The function $f$ is on $[0,t]$ almost everywhere the limit of simple functions $f_k$. The functions $s\mapsto S(t-s)f_k(s)$ are strongly measurable, because the orbits are continuous, and they converge almost everywhere to $s\mapsto S(t-s)f(s)$. So this function is strongly measurable, and its norm is at most $Me^{\omega(t-s)}\|f(s)\|$. Hence the integral $v(t)=\int_0^tS(t-s)f(s)\,ds$ exists, and the estimate holds.

*Continuity.* Let $T>0$ and $t_n\to t$ in $[0,T]$. We put $S(r)=0$ for $r<0$. Then $v(t_n)=\int_0^TS(t_n-s)f(s)\,ds$. For $s\ne t$ the integrand converges to $S(t-s)f(s)$, and its norm is at most $Me^{|\omega|T}\,\|f(s)\|$. So $v(t_n)\to v(t)$ by dominated convergence ({prf:ref}`prop-bochner-integral-properties`(2)), and $v$ is continuous.

*The equation.* By {prf:ref}`thm-cauchy-problem-semigroup` the function $t\mapsto S(t)x$ is a mild solution for $f=0$, and there is at most one mild solution for $f$. So it suffices to show that $v$ is a mild solution for the initial value $0$. Let $t>0$. For $0\le s\le t$ let $g(s)=\int_0^{t-s}S(r)f(s)\,dr$. The approximation by the functions $f_k$ shows that $g$ is strongly measurable, and that $\langle x^*,S(q-s)f(s)\rangle$ is a measurable function of the pair $(q,s)$ with $0\le s\le q\le t$ for every $x^*\in X^*$. Moreover, $g$ is integrable on $[0,t]$. We have by Fubini's theorem ({prf:ref}`thm-fubini`), with $r=q-s$,
$$
\begin{aligned}
\Bigl\langle x^*,\int_0^tv(q)\,dq\Bigr\rangle&=\int_0^t\int_0^q\langle x^*,S(q-s)f(s)\rangle\,ds\,dq\\
&=\int_0^t\int_0^{t-s}\langle x^*,S(r)f(s)\rangle\,dr\,ds=\Bigl\langle x^*,\int_0^tg(s)\,ds\Bigr\rangle.
\end{aligned}
$$
So $\int_0^tv\,dq=\int_0^tg\,ds$. By {prf:ref}`prop-generator-orbits`(2) we have $g(s)\in D(A)$ and $Ag(s)=S(t-s)f(s)-f(s)$, and this function of $s$ is integrable. As $A$ is closed, {prf:ref}`thm-bochner-closed-operators` gives $\int_0^tg\,ds\in D(A)$ and
$$
A\int_0^tv(q)\,dq=\int_0^t\bigl(S(t-s)f(s)-f(s)\bigr)\,ds=v(t)-\int_0^tf(s)\,ds.
$$
:::

:::{prf:proposition} Classical solutions of the inhomogeneous equation
:label: prop-inhomogeneous-classical-solutions

Let $A$ be the generator of a strongly continuous semigroup $S$ on $X$, let $x\in D(A)$, and let $f\colon[0,\infty)\to X$ be continuous. The mild solution of $u'=Au+f$, $u(0)=x$ is a classical solution in each of the following cases:

- (a) $f$ is continuously differentiable;
- (b) $f(t)\in D(A)$ for all $t\ge0$, and $t\mapsto Af(t)$ is continuous.
:::

:::{prf:proof}
By {prf:ref}`thm-cauchy-problem-semigroup` and {prf:ref}`thm-inhomogeneous-cauchy-problem` it suffices to treat the function $v(t)=\int_0^tS(t-s)f(s)\,ds=\int_0^tS(s)f(t-s)\,ds$, which is the mild solution for the initial value $0$. We use {prf:ref}`prop-classical-mild-solutions`.

(a) We have $f(t-s)=f(0)+\int_s^tf'(q-s)\,dq$ for $0\le s\le t$ ({prf:ref}`lem-integrals-continuous-functions`(2)). If we insert this and exchange the integrals, which is allowed after the application of functionals as in the proof of {prf:ref}`thm-inhomogeneous-cauchy-problem`, we get
$$
\begin{aligned}
v(t)&=\int_0^tS(s)f(0)\,ds+\int_0^t\int_0^qS(s)f'(q-s)\,ds\,dq\\
&=\int_0^t\Bigl(S(q)f(0)+\int_0^qS(q-s)f'(s)\,ds\Bigr)dq.
\end{aligned}
$$
The function in the parentheses is a continuous function of $q$, by {prf:ref}`thm-inhomogeneous-cauchy-problem` for $f'$. So $v$ is continuously differentiable.

(b) For $0\le s\le t$ we have $S(t-s)f(s)\in D(A)$ and $AS(t-s)f(s)=S(t-s)Af(s)$, which is continuous in $s$. So $v(t)\in D(A)$ and $Av(t)=\int_0^tS(t-s)Af(s)\,ds$ by {prf:ref}`thm-bochner-closed-operators`. By {prf:ref}`thm-inhomogeneous-cauchy-problem` for $Af$ this is a continuous function of $t$.
:::

For $x=0$ and $f(t)=S(t)y$ the mild solution is $u(t)=tS(t)y$. If the orbit of $y$ is not differentiable at a point $t>0$, then $u$ is not differentiable there. For the translation semigroup on $L^p(\mathbb{R})$ this happens at every $t>0$ if $y$ does not belong to $W^{1,p}(\mathbb{R})$ ({prf:ref}`prop-multiplication-translation-generators`). So the continuity of $f$ alone is not sufficient for a classical solution.

:::{prf:theorem} Well-posed Cauchy problems
:label: thm-well-posed-cauchy-problem

Let $A$ be a closed partially defined operator on $X$. The following are equivalent:

- (a) $A$ is the generator of a strongly continuous semigroup on $X$;
- (b) for every $x\in X$ there is exactly one mild solution of $u'=Au$, $u(0)=x$.
:::

:::{prf:proof}
(a)$\Rightarrow$(b) is {prf:ref}`thm-cauchy-problem-semigroup`(1).

(b)$\Rightarrow$(a). For $x\in X$ let $u_x$ be the mild solution with the initial value $x$. By uniqueness $u_x$ depends linearly on $x$. We define $S(t)x=u_x(t)$ for $t\ge0$.

*Boundedness.* Let $T>0$. We claim that $x\mapsto u_x|_{[0,T]}$ is a bounded operator from $X$ to the Banach space $C([0,T];X)$ of continuous functions with the maximum norm. By the closed graph theorem ({prf:ref}`thm-closed-graph`) we have to show that $u=u_x$ on $[0,T]$ whenever $x_n\to x$ and $u_{x_n}\to u$ uniformly on $[0,T]$. For $0\le t\le T$ we have $\int_0^tu_{x_n}ds\to\int_0^tu\,ds$ and $A\int_0^tu_{x_n}ds=u_{x_n}(t)-x_n\to u(t)-x$. As $A$ is closed, $u(t)=x+A\int_0^tu\,ds$. We extend $u$ by $u(t)=u_y(t-T)$ for $t>T$, where $y=u(T)$. The extended function is continuous, and for $t>T$
$$
\begin{aligned}
A\int_0^tu(s)\,ds&=A\int_0^Tu(s)\,ds+A\int_0^{t-T}u_y(s)\,ds\\
&=(y-x)+(u_y(t-T)-y)=u(t)-x.
\end{aligned}
$$
So it is a mild solution with the initial value $x$, that is, it is $u_x$.

*The semigroup.* By the claim $S(t)\in B(X)$ for all $t\ge0$. The orbits are continuous, and $S(0)=I$. For $s\ge0$ the function $t\mapsto u_x(s+t)$ is a mild solution with the initial value $u_x(s)$, because $A\int_s^{s+t}u_x\,dr=u_x(s+t)-u_x(s)$. So $S(s+t)x=S(t)S(s)x$, and $S$ is a strongly continuous semigroup. Let $B$ be its generator.

*The generator.* Let $x\in D(B)$. For $t>0$ the vector $w_t=\frac1t\int_0^tu_x\,ds$ belongs to $D(A)$, and $Aw_t=\frac1t(S(t)x-x)$. For $t\to0$ we have $w_t\to x$ and $Aw_t\to Bx$. As $A$ is closed, $x\in D(A)$ and $Ax=Bx$.

Conversely, let $x\in D(A)$ and $y=Ax$, and let $w(t)=x+\int_0^tu_y(s)\,ds$. For $r\ge0$ the vector $w(r)$ belongs to $D(A)$, and $Aw(r)=y+(u_y(r)-y)=u_y(r)$. This is continuous in $r$, so $\int_0^tw\,dr\in D(A)$ and
$$
A\int_0^tw(r)\,dr=\int_0^tu_y(r)\,dr=w(t)-x
$$
by {prf:ref}`thm-bochner-closed-operators`. Hence $w$ is a mild solution with the initial value $x$, and $S(t)x=w(t)=x+\int_0^tu_y\,ds$. So $\frac1t(S(t)x-x)\to u_y(0)=y$ as $t\to0$, that is, $x\in D(B)$. This proves $A=B$.
:::

(sec-trotter-kato)=
## Convergence of semigroups

:::{prf:theorem} Trotter–Kato theorem
:label: thm-trotter-kato

Let $S$ and $S_1,S_2,\dots$ be strongly continuous semigroups on $X$ that satisfy the same growth bound $(M,\omega)$, and let $A$ and $A_1,A_2,\dots$ be their generators. The following are equivalent:

- (a) there is a $\lambda\in\mathbb{F}$ with $\operatorname{Re}\lambda>\omega$ such that $R(\lambda,A_n)x\to R(\lambda,A)x$ for all $x\in X$;
- (b) $R(\lambda,A_n)x\to R(\lambda,A)x$ for all $x\in X$ and all $\lambda\in\mathbb{F}$ with $\operatorname{Re}\lambda>\omega$;
- (c) $S_n(t)x\to S(t)x$ for all $x\in X$ and $t\ge0$;
- (d) for all $x\in X$ and $T>0$ we have $S_n(t)x\to S(t)x$ uniformly for $0\le t\le T$;
- (e) there is a core $D$ of $A$ such that for every $x\in D$ there are $x_n\in D(A_n)$ with $x_n\to x$ and $A_nx_n\to Ax$.
:::

:::{prf:proof}
We write $R=R(\lambda,A)$ and $R_n=R(\lambda,A_n)$. By {prf:ref}`thm-semigroup-resolvent` the norms of $R$ and of all $R_n$ are at most $M/(\operatorname{Re}\lambda-\omega)$.

(a)$\Rightarrow$(d). Let $T>0$ and $K=Me^{|\omega|T}$. Then $\|S(t)\|\le K$ and $\|S_n(t)\|\le K$ for $0\le t\le T$. Let $x\in X$ and $0<t\le T$. We consider the function $s\mapsto S_n(t-s)R_nS(s)Rx$ on $[0,t]$. As in the proof of {prf:ref}`thm-semigroup-determined-by-generator`, it is differentiable, with the derivative
$$
S_n(t-s)\bigl(R_nS(s)ARx-A_nR_nS(s)Rx\bigr)=S_n(t-s)(R-R_n)S(s)x.
$$
Here we have used $AR=\lambda R-I$ and $A_nR_n=\lambda R_n-I$ and that $R$ commutes with $S(s)$. We integrate over $[0,t]$ and get
$$
\|R_nS(t)Rx-S_n(t)R_nRx\|\le TK\sup_{0\le s\le T}\|(R-R_n)S(s)x\|.
$$
The set $\{S(s)x:0\le s\le T\}$ is compact, and the operators $R-R_n$ have bounded norms and converge to $0$ at every point. So they converge to $0$ uniformly on this set, and the right-hand side converges to $0$. From
$$
\begin{aligned}
S_n(t)R^2x-S(t)R^2x&=S_n(t)(R-R_n)Rx+\bigl(S_n(t)R_nRx-R_nS(t)Rx\bigr)\\
&\quad+(R_n-R)S(t)Rx
\end{aligned}
$$
we see that $S_n(t)y\to S(t)y$ uniformly for $0\le t\le T$ if $y=R^2x$. In the last term we have used the compactness of $\{S(t)Rx:0\le t\le T\}$. The range of $R^2$ is $D(A^2)$, and it is dense ({prf:ref}`prop-smooth-orbits`(2)). As the norms of $S_n(t)$ and $S(t)$ are bounded by $K$, the uniform convergence holds for all $y\in X$.

(d)$\Rightarrow$(c) and (b)$\Rightarrow$(a) are clear.

(c)$\Rightarrow$(b). By {prf:ref}`thm-semigroup-resolvent` we have $R_nx=\int_0^\infty e^{-\lambda t}S_n(t)x\,dt$. The norm of the integrand is at most $Me^{-(\operatorname{Re}\lambda-\omega)t}\,\|x\|$, so $R_nx\to Rx$ by dominated convergence ({prf:ref}`prop-bochner-integral-properties`(2)).

(a)$\Rightarrow$(e). Let $D=D(A)$, let $x\in D(A)$, and $y=(\lambda-A)x$. The vectors $x_n=R_ny\in D(A_n)$ converge to $Ry=x$, and $A_nx_n=\lambda x_n-y\to\lambda x-y=Ax$.

(e)$\Rightarrow$(a). Let $\operatorname{Re}\lambda>\omega$. The space $(\lambda-A)D$ is dense in $X$: for $y\in X$ there are $z_k\in D$ with $z_k\to Ry$ and $Az_k\to ARy$, because $D$ is a core, and then $(\lambda-A)z_k\to(\lambda-A)Ry=y$. So it suffices to show that $R_ny\to Ry$ for $y=(\lambda-A)x$ with $x\in D$. Let $x_n$ be as in (e), and let $y_n=(\lambda-A_n)x_n$. Then $y_n\to y$, and
$$
R_ny-Ry=R_n(y-y_n)+x_n-x\to0.
$$
:::

(sec-approximation-time-steps)=
## Approximation in small time steps

A numerical method for the problem $u'=Au$, $u(0)=x$ replaces $S(\tau)$ for a small time step $\tau$ by an operator $C(\tau)$ that is easier to compute, and it takes $C(\tau)^nx$ as an approximation of $S(n\tau)x$.

:::{prf:definition} Stable, consistent, and convergent schemes
:label: def-one-step-scheme

Let $S$ be a strongly continuous semigroup on $X$, let $T>0$ and $\tau_0>0$, and let $C(\tau)\in B(X)$ for $0<\tau\le\tau_0$. This family is called a *one-step scheme*.

1. The scheme is *stable* on $[0,T]$ if there are $\tau_1\in(0,\tau_0]$ and $K$ such that $\|C(\tau)^n\|\le K$ for all $0<\tau\le\tau_1$ and all integers $n\ge0$ with $n\tau\le T$.
1. It is *consistent* with $S$ on $[0,T]$ if there is a dense subspace $D$ of $X$ such that
   $$
   \sup_{0\le t\le T}\frac1\tau\,\bigl\|\bigl(C(\tau)-S(\tau)\bigr)S(t)x\bigr\|\to0\qquad(\tau\to0)\qquad\text{for all }x\in D.
   $$
1. It is *convergent* to $S$ on $[0,T]$ if $C(\tau_j)^{n_j}x\to S(t)x$ for all $x\in X$, all $t\in[0,T]$, and all sequences of numbers $\tau_j\in(0,\tau_0]$ and integers $n_j\ge0$ with $\tau_j\to0$, $n_j\tau_j\le T$, and $n_j\tau_j\to t$.
:::

:::{prf:proposition} Error of a stable scheme
:label: prop-scheme-error-bound

Let $S$ be a strongly continuous semigroup on $X$, let $T>0$, let $0<\tau\le T$, and let $C\in B(X)$. Suppose that $\|C^n\|\le K$ for all integers $n\ge0$ with $n\tau\le T$. Let $x\in X$ and $\varepsilon\ge0$ with $\|(C-S(\tau))S(t)x\|\le\varepsilon\tau$ for all $t\in[0,T]$. Then
$$
\|C^nx-S(n\tau)x\|\le KT\varepsilon\qquad\text{for all integers }n\ge0\text{ with }n\tau\le T.
$$
In particular, if a one-step scheme satisfies these assumptions with $\varepsilon=c\,\tau^p$ for small $\tau$, where $K$, $c$, and $p>0$ do not depend on $\tau$, then its error is at most $KcT\,\tau^p$.
:::

:::{prf:proof}
We have
$$
C^n-S(n\tau)=\sum_{k=0}^{n-1}C^{n-1-k}\bigl(C-S(\tau)\bigr)S(k\tau),
$$
because the sum telescopes. So the norm of $C^nx-S(n\tau)x$ is at most $nK\varepsilon\tau\le KT\varepsilon$.
:::

:::{prf:theorem} Lax equivalence theorem
:label: thm-lax-equivalence

Let $S$ be a strongly continuous semigroup on $X$, let $T>0$, and let $(C(\tau))_{0<\tau\le\tau_0}$ be a one-step scheme that is consistent with $S$ on $[0,T]$. The scheme converges to $S$ on $[0,T]$ if and only if it is stable on $[0,T]$.
:::

:::{prf:proof}
Let the scheme be stable with the constants $\tau_1$ and $K$, and let $\tau_j$, $n_j$, and $t$ be as in {prf:ref}`def-one-step-scheme`(3). We may assume that $\tau_j\le\min(\tau_1,T)$. For $x$ in the dense subspace $D$ of the consistency condition, {prf:ref}`prop-scheme-error-bound` gives $\|C(\tau_j)^{n_j}x-S(n_j\tau_j)x\|\to0$, and $S(n_j\tau_j)x\to S(t)x$ because the orbits are continuous. So $C(\tau_j)^{n_j}x\to S(t)x$ for $x\in D$. The norms $\|C(\tau_j)^{n_j}\|$ are bounded by $K$, so this holds for all $x\in X$.

Suppose now that the scheme is not stable. Then for every $j\ge1$ there are $\tau_j\in(0,\tau_0]$ with $\tau_j\le1/j$ and an integer $n_j\ge0$ with $n_j\tau_j\le T$ and $\|C(\tau_j)^{n_j}\|\ge j$. After passing to a subsequence we may assume that $n_j\tau_j$ converges to some $t\in[0,T]$. By the uniform boundedness theorem ({prf:ref}`thm-uniform-boundedness`) there is an $x\in X$ for which the sequence $(C(\tau_j)^{n_j}x)$ is unbounded. So it does not converge to $S(t)x$, and the scheme is not convergent.
:::

The second part of the proof does not use consistency, so every convergent scheme is stable.

:::{prf:corollary} Exponential formula
:label: cor-semigroup-exponential-formula

Let $A$ be the generator of a strongly continuous semigroup $S$ on $X$, and let $T>0$. For all sufficiently large $n$ the maps $I-\frac tnA$ of $D(A)$ into $X$ with $0<t\le T$ are bijective and have inverses in $B(X)$, and for all $x\in X$
$$
\Bigl(I-\frac tnA\Bigr)^{-n}x\to S(t)x\qquad(n\to\infty)\qquad\text{uniformly for }0<t\le T.
$$
:::

:::{prf:proof}
Let $S$ satisfy the growth bound $(M,\omega)$ with $\omega\ge0$ ({prf:ref}`prop-semigroup-growth-bound`), let $\tau_0=1/(2\omega+1)$, and for $0<\tau\le\tau_0$ let
$$
C(\tau)=(I-\tau A)^{-1}=\frac1\tau\,R\Bigl(\frac1\tau,A\Bigr).
$$
By {prf:ref}`thm-semigroup-resolvent` this operator exists, and $\|C(\tau)^n\|\le M(1-\omega\tau)^{-n}\le Me^{2\omega n\tau}$, because $\omega\tau\le\frac12$ and $(1-s)^{-1}\le e^{2s}$ for $0\le s\le\frac12$. So the scheme $C$ is stable on $[0,T]$. For $n\ge T/\tau_0$ and $0<t\le T$ the number $\tau=t/n$ is at most $\tau_0$, which gives the first claim.

Let $x\in D(A)$. The operators $C(\tau)$ commute with $S(t)$ and
$$
\begin{aligned}
\frac{C(\tau)x-S(\tau)x}\tau&=\frac{C(\tau)x-x}\tau-\frac{S(\tau)x-x}\tau\\
&=C(\tau)Ax-\frac{S(\tau)x-x}\tau\to Ax-Ax=0\qquad(\tau\to0),
\end{aligned}
$$
because $C(\tau)y=\lambda R(\lambda,A)y\to y$ for $\lambda=1/\tau\to\infty$ and all $y\in X$ ({prf:ref}`lem-yosida-approximation`). As the norms $\|S(t)\|$ are bounded for $0\le t\le T$, the scheme is consistent with $S$ on $[0,T]$. By {prf:ref}`thm-lax-equivalence` it converges to $S$ on $[0,T]$.

If the convergence in the corollary were not uniform for $0<t\le T$, there would be $\varepsilon>0$, integers $n_j\to\infty$, and $t_j\in(0,T]$ with $\|C(t_j/n_j)^{n_j}x-S(t_j)x\|\ge\varepsilon$ for all $j$, and we could assume that $t_j$ converges to some $t$. But $\tau_j=t_j/n_j\to0$ and $n_j\tau_j=t_j\to t$, so $C(\tau_j)^{n_j}x\to S(t)x$, and $S(t_j)x\to S(t)x$. This is a contradiction.
:::

In numerical analysis the scheme of this proof is called the implicit Euler scheme. The vector $u_n=C(\tau)u_{n-1}$ is the solution of $\frac1\tau(u_n-u_{n-1})=Au_n$. The explicit Euler scheme $C(\tau)=I+\tau A$ consists of bounded operators only if $A$ is bounded.

% history

The lecture notes edited by Nagel show that unique solvability for initial values in the domain,
together with a dense domain and continuous dependence on the initial value, characterises the
generators among the closed operators (Theorem A-II.1.1 and Corollary A-II.1.2 of
{cite}`ArendtEtAl1986`). {prf:ref}`thm-well-posed-cauchy-problem` is a variant with mild
solutions, for which no further condition is needed. The lecture notes also treat the
inhomogeneous equation (Section A-IV.2 of {cite}`ArendtEtAl1986`). There a mild solution is by
definition the function given by the variation of constants formula, and it is shown that every
classical solution has this form. On this page the definition is the integrated equation, and
{prf:ref}`thm-inhomogeneous-cauchy-problem` shows that the two definitions agree if $A$ is a
generator. Brezis states the corresponding results for contraction semigroups (Theorems 7.8 to
7.10 of {cite}`Brezis2011`).

Trotter's paper of 1958 on the approximation of semigroups was motivated by difference equations
that approximate a differential equation. Its introduction explains the notions of
{prf:ref}`def-one-step-scheme` and reports the theorem of Lax and Richtmyer on stability and
convergence (pp. 887–890 of {cite}`Trotter1958`), which is {prf:ref}`thm-lax-equivalence`. The
paper proves that the convergence of the resolvents implies the convergence of the semigroups
(Theorems 5.1 and 5.2 of {cite}`Trotter1958`), with a version for discrete time steps (Theorem 5.3
of {cite}`Trotter1958`). Kato remarked in 1959 that his result on pseudo-resolvents justifies a
step of the proof, in which Trotter tacitly assumes that a limit of resolvents is injective
(footnote 4, p. 468 of {cite}`Kato1959`). Reed and Simon name the theorem for unitary groups after
Trotter, and a version in which the limit operator is not given, after Trotter and Kato (Theorems
VIII.21 and VIII.22 of {cite}`ReedSimon1980`).

The exponential formula of {prf:ref}`cor-semigroup-exponential-formula` is the basis of Hille's
proof of the Hille–Yosida theorem, as Schmüdgen reports (Section 6.3, Remark after Theorem 6.11
of {cite}`Schmudgen2012`). Trotter proves a version of it (Theorem 4.1 of {cite}`Trotter1958`),
and it is Proposition A-II.1.10 in the lecture notes {cite:p}`ArendtEtAl1986`.

% formalisation-note

Classical and mild solutions, the variation of constants formula, the Trotter–Kato theorem, and stable, consistent, and convergent schemes with the estimate of the error are formalised in Tau Ceti, in the directory `CauchyProblem` and the files `TrotterKato.lean`, `SchemeBounds.lean`, and `LaxEquivalence.lean` of `TauCeti/Analysis/Semigroups` (by the Tau Ceti contributors), for real Banach spaces. The equivalence of stability and convergence itself, the characterisation of generators by mild solutions, the regularity in {prf:ref}`prop-inhomogeneous-classical-solutions`, and the exponential formula were not found there or in Mathlib.
