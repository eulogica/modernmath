(sec-feller-processes)=
# Feller processes

A Feller process is a Markov process on a locally compact space whose transition probabilities depend continuously on the starting point
and on the time. The transition probabilities then act as a semigroup of operators on the continuous functions that vanish at infinity,
and the whole process is encoded in one operator, the derivative of this semigroup at the time $0$. For Brownian motion this operator is
one half of the Laplace operator. The paths of a Feller process can be chosen right continuous, and the process forgets its past also at
random times.

This page contains, as its main results, the characterisation of the generators by the positive maximum principle
({prf:ref}`thm-positive-maximum-principle`); the regularity of the paths ({prf:ref}`thm-paths-of-feller-processes`); the strong Markov
property ({prf:ref}`thm-strong-markov-property-of-feller-processes`); Dynkin's formula ({prf:ref}`thm-dynkin-formula`); Dynkin's
description of the generator by the exit from small balls ({prf:ref}`thm-characteristic-operator`); and the theorem that the Feller
processes with continuous paths in $\mathbb{R}^d$ belong to elliptic differential operators ({prf:ref}`thm-continuous-feller-processes`).

It also contains the definitions ({prf:ref}`def-feller-semigroup`); the kernels of a Feller semigroup
({prf:ref}`prop-kernels-of-feller-semigroups`); the continuity in the norm ({prf:ref}`thm-strong-continuity-of-feller-semigroups`); the
generators of the uniform motion, of the Poisson process, and of Brownian motion ({prf:ref}`ex-generators-of-feller-processes`); cores of
generators ({prf:ref}`prop-cores-of-generators`); and Blumenthal's zero-one law ({prf:ref}`cor-blumenthal-zero-one-law`).

**Conventions.** The letter $S$ stands for a nonempty locally compact Hausdorff space with a countable base, with its Borel sets. The
Banach space $C_0(S)$ consists of the continuous functions $f\colon S\to\mathbb{R}$ that vanish at infinity, with the norm
$\|f\|=\sup_x|f(x)|$ ({prf:ref}`ex-continuous-function-spaces`). Let $S^+=S\cup\{\infty\}$ be the one-point compactification
({prf:ref}`def-one-point-compactification`); if $S$ is compact, then $\infty$ is an isolated point. A function $f\in C_0(S)$ is extended
to a continuous function on $S^+$ by $f(\infty)=0$, and $C(S^+)$ is the sum of $C_0(S)$ and the constant functions
({prf:ref}`prop-vanishing-one-point`). The space $S^+$ is compact and metrizable: if $(K_n)$ is an exhaustion of $S$ by compact sets
({prf:ref}`thm-locally-compact-sigma-compact`), then a countable base of $S$ and the sets $S^+\setminus K_n$ form a countable base of
$S^+$, and {prf:ref}`thm-compact-metrizable` applies. So $S$, as an open subset of $S^+$, is a Polish space. For a probability kernel
$\kappa$ from $S$ to $S$ and a bounded measurable function $f$ let $\kappa f(x)=\int f\,d\kappa(x)$. Transition functions and Markov
processes are those of [](#sec-markov-processes) for the index set $[0,\infty)$, and $P_x$ and $\mathbb{E}_x$ are the measures of
{prf:ref}`thm-canonical-markov-processes` and the expectations. For a filtration $(\mathcal{F}_t)$ let
$\mathcal{F}_{t+}=\bigcap_{u>t}\mathcal{F}_u$. A process is *right continuous* if all its paths are continuous from the right.

(sec-fp-semigroups)=
## Feller semigroups and their generators

:::{prf:definition} Feller semigroups and Feller processes
:label: def-feller-semigroup

1. A *Feller semigroup* on $C_0(S)$ is a family $(T_t)_{t\geq0}$ of linear maps $T_t\colon C_0(S)\to C_0(S)$ such that $T_0f=f$ and
   $T_{s+t}f=T_sT_tf$ for all $s,t\geq0$ and $f\in C_0(S)$, and
   - (a) if $0\leq f\leq1$, then $0\leq T_tf\leq1$, for all $t\geq0$;
   - (b) $T_tf(x)\to f(x)$ for $t\to0$, for every $f\in C_0(S)$ and every $x\in S$.

1. A homogeneous transition function $p$ on $S$ is a *Feller transition function* if $p_tf\in C_0(S)$ for all $t\geq0$ and $f\in C_0(S)$,
   and $p_tf(x)\to f(x)$ for $t\to0$, for all $f\in C_0(S)$ and $x\in S$. Then the maps $T_tf=p_tf$ form a Feller semigroup. A Feller
   semigroup of this form is called *conservative*.
1. A *Feller process* with values in $S$ is a Markov process whose transition function is a Feller transition function on $S$.
:::

By (a) and linearity $T_tf\leq T_tg$ if $f\leq g$, and $T_tf\leq T_t(f^+)\leq\|f\|$ with $f^+=\max(f,0)$. The same holds for $-f$. So
$\|T_tf\|\leq\|f\|$.

:::{prf:proposition} Kernels of a Feller semigroup
:label: prop-kernels-of-feller-semigroups

Let $T$ be a Feller semigroup on $C_0(S)$.

1. There is exactly one homogeneous transition function $\hat p$ on $S^+$ with $\hat p_t(\infty)=\delta_\infty$ for all $t\geq0$ and

   $$
   T_tf(x)=\int f\,d\hat p_t(x)\qquad\text{for }f\in C_0(S),\ x\in S,\ t\geq0.
   $$

   It is a Feller transition function on the compact space $S^+$.
1. $T$ is conservative if and only if $\hat p_t(x)(\{\infty\})=0$ for all $x\in S$ and $t\geq0$. In this case the restrictions of the
   measures $\hat p_t(x)$ to $S$ are the only Feller transition function $p$ on $S$ with $T_tf=p_tf$.
:::

:::{prf:proof}
(1) For $f\in C(S^+)$ let $\hat T_tf=f(\infty)+T_t(f-f(\infty))$, where the last function has the value $0$ at $\infty$. This is a linear
map of $C(S^+)$ into itself, it is $T_t$ on $C_0(S)$, it maps the constant function $1$ to itself, and $\hat T_{s+t}=\hat T_s\hat T_t$. If
$f\geq0$, then $g=f(\infty)-f$ belongs to $C_0(S)$ and $g\leq f(\infty)$, so that $T_tg\leq T_t(g^+)\leq\|g^+\|\leq f(\infty)$. Hence
$\hat T_tf=f(\infty)-T_tg\geq0$.

So for every $x\in S^+$ and $t\geq0$ the map $f\mapsto\hat T_tf(x)$ is a positive linear functional on $C(S^+)$ with the value $1$ at the
function $1$. By {prf:ref}`thm-riesz-markov-kakutani` there is a probability measure $\hat p_t(x)$ on $S^+$ with
$\hat T_tf(x)=\int f\,d\hat p_t(x)$ for all $f\in C(S^+)$, and it is unique, because finite Borel measures on a metrizable space are
determined by the integrals of the continuous functions ({prf:ref}`thm-measures-determined-by-continuous-functions`(1)). In particular
$\hat p_t(\infty)=\delta_\infty$ and $\hat p_0(x)=\delta_x$. For a closed set $B\subseteq S^+$ with the distance function
$y\mapsto d(y,B)$ of a metric $d$, the continuous functions $y\mapsto\max(1-n\,d(y,B),0)$ decrease to $1_B$. So $x\mapsto\hat p_t(x)(B)$
is measurable. The sets $B$ for which this function is measurable form a Dynkin system, and so all Borel sets belong to it. The measures
$\hat p_{s+t}(x)$ and $(\hat p_t\bullet\hat p_s)(x)$ have the same integrals $\hat T_{s+t}f(x)=\hat T_s\hat T_tf(x)$ of all $f\in C(S^+)$,
and so they are equal. This proves the existence. For $f\in C(S^+)$ we have $\hat p_tf(x)=f(\infty)+T_t(f-f(\infty))(x)\to f(x)$ for
$t\to0$. So $\hat p$ is a Feller transition function. A transition function as in (1) satisfies $\int f\,d\hat p_t(x)=\hat T_tf(x)$ for
all $f\in C(S^+)$ and $x\in S^+$. This gives the uniqueness.

(2) If the condition holds, then the restrictions $p_t(x)$ of the measures $\hat p_t(x)$ to $S$ are probability measures, and they form a
Feller transition function with $T_tf=p_tf$. Conversely, let $T_tf=p_tf$ with a Feller transition function $p$ on $S$. We extend $p_t(x)$
by $p_t(x)(\{\infty\})=0$ and let $p_t(\infty)=\delta_\infty$. This is a transition function as in (1), and so it is $\hat p$.
:::

So a general Feller semigroup describes a motion in $S$ that may end: at the end the moving point is put into the additional state
$\infty$, and it stays there. All results of this page on Feller processes apply to the space $S^+$ and the Feller transition function
$\hat p$, and in this way they cover Feller semigroups that are not conservative.

:::{prf:theorem} Continuity in the norm and the resolvent
:label: thm-strong-continuity-of-feller-semigroups

Let $T$ be a Feller semigroup on $C_0(S)$.

1. $T$ is a strongly continuous contraction semigroup, that is, $\|T_tf-f\|\to0$ for $t\to0$ and every $f\in C_0(S)$.
1. Let $A$ be the generator of $T$. For every $\lambda>0$ the operator $\lambda-A$ is a bijection of $D(A)$ onto $C_0(S)$, and its inverse
   $R_\lambda$ is given by

   $$
   R_\lambda f(x)=\int_0^\infty e^{-\lambda t}\,T_tf(x)\,dt\qquad\text{for }f\in C_0(S)\text{ and }x\in S.
   $$

   If $f\geq0$, then $R_\lambda f\geq0$. Moreover $\|\lambda R_\lambda f\|\leq\|f\|$, and $\|\lambda R_\lambda f-f\|\to0$ for
   $\lambda\to\infty$.
:::

:::{prf:proof}
(1) Let $f\in C_0(S)$. For every $x$ the function $t\mapsto T_tf(x)$ is continuous from the right, because $T_{t+h}f(x)=T_h(T_tf)(x)$. So
$(t,x)\mapsto T_tf(x)$ is the pointwise limit of the functions $(t,x)\mapsto T_{(\lfloor nt\rfloor+1)/n}f(x)$, and it is measurable. Let
$R_\lambda f(x)$ be defined by the integral in (2), also for $x=\infty$ with the value $0$. If $x_n\to x$ in $S^+$, then
$T_tf(x_n)\to T_tf(x)$ for every $t$, and so $R_\lambda f(x_n)\to R_\lambda f(x)$ by dominated convergence. Hence $R_\lambda f\in C_0(S)$.
For $h\geq0$ we may interchange the integration over $t$ with that over the measure $\hat p_h(x)$ of
{prf:ref}`prop-kernels-of-feller-semigroups`, and get

$$
T_hR_\lambda f(x)=\int_0^\infty e^{-\lambda t}\,T_{t+h}f(x)\,dt=e^{\lambda h}\int_h^\infty e^{-\lambda t}\,T_tf(x)\,dt .
$$ (eq-fp-resolvent-shift)

So $\|T_hR_\lambda f-R_\lambda f\|\leq(e^{\lambda h}-1)\|f\|/\lambda+h\,\|f\|$, and this tends to $0$ for $h\to0$.

Let $L$ be the set of all $f\in C_0(S)$ with $\|T_hf-f\|\to0$ for $h\to0$. This is a linear subspace, it is closed because $\|T_h\|\leq1$,
and it contains all functions $R_\lambda f$. We show that $L=C_0(S)$. By {prf:ref}`cor-density-criterion` and
{prf:ref}`thm-riesz-representation` it suffices that a finite signed measure $\mu$ on $S$ is $0$ if $\int R_\lambda f\,d\mu=0$ for all
$f\in C_0(S)$ and $\lambda>0$. We have

$$
\lambda R_\lambda f(x)=\int_0^\infty e^{-u}\,T_{u/\lambda}f(x)\,du\to f(x)\qquad(\lambda\to\infty)
$$

for every $x$, and $|\lambda R_\lambda f|\leq\|f\|$. By dominated convergence $\int f\,d\mu$ is the limit of
$\int\lambda R_\lambda f\,d\mu=0$ for $\lambda\to\infty$, for every $f\in C_0(S)$. So $\mu=0$.

(2) By (1) and {prf:ref}`thm-semigroup-resolvent` the operator $\lambda-A$ is a bijection of $D(A)$ onto $C_0(S)$, and its inverse maps
$f$ to the integral of the $C_0(S)$-valued function $t\mapsto e^{-\lambda t}T_tf$. The evaluation at a point $x$ is a continuous linear
functional, so it can be interchanged with the integral. The positivity and the bound for the norm are clear, and
$\|\lambda R_\lambda f-f\|\leq\int_0^\infty e^{-u}\|T_{u/\lambda}f-f\|\,du\to0$ by dominated convergence.
:::

So the general theory of strongly continuous semigroups applies ([](#sec-semigroup-generators)). The generator $A$ of a Feller semigroup
is closed, its domain $D(A)$ is dense, and $A$ determines the semigroup ({prf:ref}`thm-generator-closed-densely-defined` and
{prf:ref}`thm-semigroup-determined-by-generator`). For $f\in D(A)$ the functions $T_tf$ belong to $D(A)$, and

$$
\frac d{dt}T_tf=AT_tf=T_tAf,\qquad T_tf-f=\int_0^tT_sAf\,ds\qquad\text{for all }t\geq0
$$ (eq-fp-evolution)

({prf:ref}`prop-generator-orbits`). The two forms of the derivative are *Kolmogorov's backward equation* and *forward equation*. The *generator
of a Feller process* is the generator of the semigroup $T_tf=p_tf$ of its transition function $p$.

:::{prf:example} Generators of some Feller processes
:label: ex-generators-of-feller-processes

1. Let $v\in\mathbb{R}^d$. The uniform motion $p_t(x)=\delta_{x+tv}$ is a Feller transition function on $\mathbb{R}^d$. The domain of its
   generator consists of the functions $f\in C_0(\mathbb{R}^d)$ for which the derivative $\partial_vf(x)=\lim_{t\to0}(f(x+tv)-f(x))/t$
   exists for every $x$ and $\partial_vf\in C_0(\mathbb{R}^d)$, and $Af=\partial_vf$.
1. Let $\kappa$ be a probability kernel from $S$ to $S$ with $\kappa f\in C_0(S)$ for all $f\in C_0(S)$, and let $\lambda>0$. Then

   $$
   p_t(x)=\sum_{n=0}^\infty e^{-\lambda t}\frac{(\lambda t)^n}{n!}\,\kappa^n(x)
   $$

   is a Feller transition function on $S$. Its generator is the bounded operator $Af=\lambda(\kappa f-f)$ with $D(A)=C_0(S)$. For
   $S=\mathbb{N}$ with the discrete topology and $\kappa(n)=\delta_{n+1}$ this is the transition function of the Poisson process with the
   rate $\lambda$, and $Af(n)=\lambda(f(n+1)-f(n))$.
1. The transition function $p_t(x)=N(x,tI)$ of the Brownian motion in $\mathbb{R}^d$ is a Feller transition function. Let $E$ be the space
   of the twice continuously differentiable functions $f$ such that $f$ and all its partial derivatives of the orders $1$ and $2$ belong
   to $C_0(\mathbb{R}^d)$. Then $E\subseteq D(A)$, and $Af=\frac12\Delta f$ for $f\in E$, where $\Delta$ is the Laplace operator.
:::

:::{prf:proof}
(1) A function in $C_0(\mathbb{R}^d)$ is uniformly continuous, and so $T_tf(x)=f(x+tv)$ is a Feller semigroup. By
{prf:ref}`prop-generator-orbits`(3) $f\in D(A)$ and $Af=g$ hold if and only if $f(x+tv)-f(x)=\int_0^tg(x+sv)\,ds$ for all
$x\in\mathbb{R}^d$ and $t\geq0$. If this holds, then it also holds for $t<0$, as one sees if $x$ is replaced by $x-tv$, and so
$\partial_vf(x)=g(x)$ for all $x$. Conversely, if $\partial_vf=g\in C_0(\mathbb{R}^d)$, then the equation holds by the fundamental theorem
of calculus.

(2) On the Banach space of the bounded measurable functions, $\kappa$ acts as a linear operator $K$ of norm $1$ with $K^nf=\kappa^nf$, and
$p_tf=e^{-\lambda t}\exp(\lambda tK)f=\exp(t\lambda(K-I))f$. So $p_{s+t}=p_t\bullet p_s$. The operator $K$ maps $C_0(S)$ into itself, and
$\|p_tf-f\|\to0$ for $t\to0$. So $p$ is a Feller transition function, and by {prf:ref}`prop-bounded-generator` its generator is the
restriction of $\lambda(K-I)$ to $C_0(S)$. For $\kappa(n)=\delta_{n+1}$ we have $\kappa^k(n)=\delta_{n+k}$, and the formula for $p_t(n)$
is that of {prf:ref}`ex-poisson-and-gaussian-transition-functions`(2).

(3) Let $\xi$ be a random vector with the distribution $N(0,I)$. Then $T_tf(x)=\mathbb{E}(f(x+\sqrt t\,\xi))$. By dominated convergence
the function $T_tf$ is continuous and vanishes at infinity for $f\in C_0(\mathbb{R}^d)$, and $T_tf(x)\to f(x)$ for $t\to0$. Let $f\in E$.
The second derivatives of $f$ are bounded and uniformly continuous. Let $\omega(r)$ be the supremum of the operator norm of
$f''(y)-f''(z)$ over all $y,z$ with $|y-z|\leq r$, where $f''$ is the matrix of the second derivatives. Taylor's formula on the segment
from $x$ to $x+y$ gives

$$
\Big|f(x+y)-f(x)-\nabla f(x)\cdot y-\tfrac12\,y\cdot f''(x)y\Big|\leq\tfrac12|y|^2\,\omega(|y|).
$$

We put $y=\sqrt t\,\xi$ and take expectations. Since $\mathbb{E}(\xi)=0$ and $\mathbb{E}(\xi_i\xi_j)$ is $1$ for $i=j$ and $0$ for
$i\neq j$,

$$
\Big|\frac{T_tf(x)-f(x)}t-\tfrac12\Delta f(x)\Big|\leq\tfrac12\,\mathbb{E}\big(|\xi|^2\,\omega(\sqrt t\,|\xi|)\big).
$$

The right side does not depend on $x$, and it tends to $0$ for $t\to0$ by dominated convergence, because $\omega$ is bounded and
$\omega(r)\to0$ for $r\to0$.
:::

:::{prf:proposition} Cores of generators
:label: prop-cores-of-generators

Let $A$ be the generator of a strongly continuous contraction semigroup $T$ on a Banach space $X$, for example of a Feller semigroup, and
let $D\subseteq D(A)$ be a linear subspace. By {prf:ref}`def-core` $D$ is a core of the closed operator $A$ if $A$ is the closure of its
restriction to $D$, that is, if for every $x\in D(A)$ there are $x_n\in D$ with $x_n\to x$ and $Ax_n\to Ax$.

1. If $D$ is a core of $A$, then $(\lambda-A)(D)$ is dense in $X$ for every $\lambda>0$. If $(\lambda-A)(D)$ is dense in $X$ for one
   $\lambda>0$, then $D$ is a core of $A$.
1. If $D$ is dense in $X$ and $T_t(D)\subseteq D$ for all $t\geq0$, then $D$ is a core of $A$.

In particular, the space $E$ of {prf:ref}`ex-generators-of-feller-processes`(3) is a core of the generator of the Brownian motion in
$\mathbb{R}^d$. So the generator of the Brownian motion is the closure of the operator $f\mapsto\frac12\Delta f$ on $E$.
:::

:::{prf:proof}
Let $R_\lambda=(\lambda-A)^{-1}$ for $\lambda>0$, which is a bounded operator on $X$ ({prf:ref}`thm-semigroup-resolvent`).

(1) Let $D$ be a core and $y\in X$. There are $x_n\in D$ with $x_n\to R_\lambda y$ and $Ax_n\to AR_\lambda y$, and so
$(\lambda-A)x_n\to(\lambda-A)R_\lambda y=y$. Conversely, let $(\lambda-A)(D)$ be dense, and let $x\in D(A)$. There are $x_n\in D$ with
$(\lambda-A)x_n\to(\lambda-A)x$. We apply $R_\lambda$ and get $x_n\to x$, and then $Ax_n=\lambda x_n-(\lambda-A)x_n\to Ax$.

(2) Let $B$ be the closure of the restriction of $A$ to $D$; it is a restriction of the closed operator $A$. Let $\lambda>0$ and $x\in D$.
The functions $t\mapsto T_tx$ and $t\mapsto AT_tx=T_tAx$ are continuous, and $T_tx\in D$. The Riemann sums of
$\int_0^ne^{-\lambda t}T_tx\,dt$ belong to $D$, and $A$ maps them to the Riemann sums of $\int_0^ne^{-\lambda t}T_tAx\,dt$. Since $B$ is
closed, the first integral belongs to $D(B)$, and $B$ maps it to the second one. For $n\to\infty$ we get $R_\lambda x\in D(B)$ in the same
way. So $x=(\lambda-A)R_\lambda x=(\lambda-B)R_\lambda x$. Hence the range of $\lambda-B$ contains $D$, and it is dense. Every element of
this range is a limit of elements of $(\lambda-A)(D)$. So $(\lambda-A)(D)$ is dense, and $D$ is a core by (1).

The space $E$ contains the test functions, that is, the infinitely differentiable functions with compact support. They are dense in
$C_c(\mathbb{R}^d)$ for the supremum norm by {prf:ref}`thm-regularisation-test-functions`, and $C_c(\mathbb{R}^d)$ is dense in
$C_0(\mathbb{R}^d)$ ({prf:ref}`ex-continuous-function-spaces`). We may differentiate $T_tf(x)=\mathbb{E}(f(x+\sqrt t\,\xi))$ under the
expectation, if $f\in E$, because the derivatives of $f$ are bounded and continuous. So the partial derivatives of $T_tf$ are the
functions $T_t$ applied to the partial derivatives of $f$, and $T_tf\in E$.
:::

:::{prf:definition} Positive maximum principle
:label: def-positive-maximum-principle

A partially defined operator $A$ on $C_0(S)$ satisfies the *positive maximum principle* if $Af(x)\leq0$ for every $f\in D(A)$ and every
$x\in S$ with $f(x)=\sup_Sf\geq0$.
:::

:::{prf:theorem} Generators and the positive maximum principle
:label: thm-positive-maximum-principle

Let $A$ be a partially defined operator on $C_0(S)$.

1. If $A$ satisfies the positive maximum principle, then $A$ is dissipative.
1. $A$ is closable and its closure is the generator of a Feller semigroup if and only if $D(A)$ is dense in $C_0(S)$, the range of
   $\lambda-A$ is dense in $C_0(S)$ for some $\lambda>0$, and $A$ satisfies the positive maximum principle.
1. If $A$ satisfies the positive maximum principle and extends the generator $B$ of a Feller semigroup, then $A=B$.
:::

:::{prf:proof}
(1) Let $f\in D(A)$ and $\lambda>0$. If $f\neq0$, there is a point $x$ with $|f(x)|=\|f\|$. We may replace $f$ by $-f$ and suppose that
$f(x)=\|f\|$. Then $f(x)=\sup_Sf\geq0$, so $Af(x)\leq0$ and $\|\lambda f-Af\|\geq\lambda f(x)-Af(x)\geq\lambda\|f\|$.

(2) Let $\overline A$ be the generator of a Feller semigroup $T$. Then $D(\overline A)$ is dense, and $\lambda-\overline A$ is surjective
for $\lambda>0$ by {prf:ref}`thm-strong-continuity-of-feller-semigroups`(2). For every $f\in D(\overline A)$ there are $f_n\in D(A)$ with
$f_n\to f$ and $Af_n\to\overline Af$, and so $D(A)$ and $(\lambda-A)(D(A))$ are dense. Let $f\in D(A)$ and $f(x)=\sup_Sf\geq0$. Then
$T_tf(x)\leq T_t(f^+)(x)\leq\|f^+\|=f(x)$ for all $t\geq0$, and hence $Af(x)=\lim_{t\to0}(T_tf(x)-f(x))/t\leq0$.

Conversely, suppose the three conditions. By (1) and {prf:ref}`thm-lumer-phillips`(2) $A$ is closable, and $\overline A$ is the generator
of a contraction semigroup $T$. By {prf:ref}`thm-semigroup-resolvent` $R_\lambda=(\lambda-\overline A)^{-1}$ is a bounded operator on
$C_0(S)$ for every $\lambda>0$. We show that $R_\lambda g\geq0$ for $g\in C_0(S)$ with $g\geq0$. Let $f=R_\lambda g$, let $f_n\in D(A)$
with $f_n\to f$ and $Af_n\to\overline Af$, and suppose that $m=\inf_Sf<0$. For large $n$ also $m_n=\inf_Sf_n<0$, and there is a point
$x_n$ with $f_n(x_n)=m_n$. The positive maximum principle for $-f_n$ and $x_n$ gives $Af_n(x_n)\geq0$. So
$(\lambda f_n-Af_n)(x_n)\leq\lambda m_n\to\lambda m<0$. But $\lambda f_n-Af_n$ converges uniformly to $\lambda f-\overline Af=g\geq0$.
This is a contradiction.

So the operators $R_\lambda$ preserve the nonnegative functions. By {prf:ref}`cor-semigroup-exponential-formula` $T_tg$ is, for $t>0$, the
limit of $(I-\frac tn\overline A)^{-n}g=(\frac nt)^n(R_{n/t})^ng$ for $n\to\infty$. Hence $T_tg\geq0$ for $g\geq0$. Since $\|T_t\|\leq1$,
we also have $T_tg\leq1$ for $0\leq g\leq1$. So $T$ is a Feller semigroup.

(3) Let $f\in D(A)$. The operator $I-B$ is surjective, so there is $h\in D(B)$ with $(I-B)h=(I-A)f$. Then $(I-A)(h-f)=0$. By (1)
$\|h-f\|\leq0$, so $f=h\in D(B)$.
:::

(sec-fp-paths)=
## The paths and the strong Markov property

:::{prf:theorem} Paths of Feller processes
:label: thm-paths-of-feller-processes

Let $T$ be a Feller semigroup on $C_0(S)$ with the transition function $\hat p$ on $S^+$, and let $X$ be a Markov process with values in
$S^+$ and the transition function $\hat p$.

1. $X$ has a modification $Y$ with the following properties. All paths of $Y$ are right continuous and have left limits
   $Y_{s-}=\lim_{u\uparrow s}Y_u$ in $S^+$ for all $s>0$. If $Y_s=\infty$, or if $s>0$ and $Y_{s-}=\infty$, then $Y_t=\infty$ for all
   $t\geq s$.
1. If $T$ is conservative and $P(X_0\in S)=1$, then $Y$ can be chosen such that all values $Y_t$ and all left limits $Y_{t-}$ belong to
   $S$.

In particular, every Feller process with values in $S$ has a modification whose paths are right continuous and have left limits in $S$.
:::

:::{prf:proof}
(1) *Supermartingales.* Let $f\in C_0(S)$ with $f\geq0$, and let $g=R_1f$ with $g(\infty)=0$. By {eq}`eq-fp-resolvent-shift`
$T_hg\leq e^hg$ for $h\geq0$. Let $(\mathcal{F}_t)$ be the natural filtration of $X$. The bounded process $Z_t=e^{-t}g(X_t)$ satisfies
$\mathbb{E}(Z_{t+h}\mid\mathcal{F}_t)=e^{-t-h}(\hat p_hg)(X_t)\leq Z_t$. So it is a supermartingale with nonnegative values.

*Limits along the rational numbers.* The space $C(S^+)$ is separable ({prf:ref}`prop-separability-classical`), and so is its subset of the
functions $f\in C_0(S)$ with $f\geq0$. Let $\{f_1,f_2,\dots\}$ be dense in this subset, and let $g_n=R_1f_n$. The linear combinations of
the $f_n$ are dense in $C_0(S)$, because $f=f^+-(-f)^+$. Since $R_1$ is continuous and its range $D(A)$ is dense, the linear combinations
of the $g_n$ are dense in $C_0(S)$. Hence the functions $g_n$ separate the points of $S^+$. If $(x_k)$ is a sequence in $S^+$ such that
$g_n(x_k)$ converges for every $n$, then $x_k$ converges in $S^+$: by compactness there are limit points, and every $g_n$ has the same
value at any two of them. By {prf:ref}`thm-regularisation-of-submartingales`(1), applied to the submartingales $-e^{-t}g_n(X_t)$, there is
an event $\Omega_0$ with $P(\Omega_0)=1$ on which the limits of $g_n(X_q)$ exist for all $n$, if rational numbers $q>t$ decrease to
$t\geq0$, or if rational numbers $q<t$ increase to $t>0$. So on $\Omega_0$ the limits

$$
X_{t+}=\lim_{q\downarrow t,\,q>t}X_q\quad(t\geq0),\qquad X_{t-}=\lim_{q\uparrow t,\,q<t}X_q\quad(t>0)
$$

along the rational numbers exist in $S^+$. Let $d$ be a metric for the topology of $S^+$. If $d(X_q,X_{t+})\leq\varepsilon$ for all
rational $q\in(t,t+\delta)$, then $d(X_{s+},X_{t+})\leq\varepsilon$ for all $s\in(t,t+\delta)$, and similarly on the left side of $t$. So
on $\Omega_0$ the function $t\mapsto X_{t+}$ is right continuous with the left limits $X_{t-}$.

*Modification.* Let $f,g\in C(S^+)$, and let $q>t$ be rational. Then $\mathbb{E}(f(X_t)g(X_q))=\mathbb{E}(f(X_t)\,(\hat p_{q-t}g)(X_t))$.
For $q\to t$ dominated convergence gives $\mathbb{E}(f(X_t)g(X_{t+}))=\mathbb{E}(f(X_t)g(X_t))$. So the pairs $(X_t,X_{t+})$ and
$(X_t,X_t)$ have the same distribution ({prf:ref}`thm-measures-determined-by-continuous-functions`(2)). Hence
$\mathbb{E}(d(X_t,X_{t+}))=0$, and $X_{t+}=X_t$ almost surely.

*The point $\infty$.* Let $Y_t=X_{t+}$ on $\Omega_0$ and $Y_t=\infty$ on $\Omega\setminus\Omega_0$. This is a modification of $X$, and so
it is a Markov process with the transition function $\hat p$ ({prf:ref}`thm-finite-dimensional-distributions-of-markov-processes`). There
is a function $f\in C_0(S)$ with $f(x)>0$ for all $x\in S$: let $(K_n)$ be an exhaustion of $S$ by compact sets, let $f_n\in C_c(S)$ with
$0\leq f_n\leq1$ and $f_n=1$ on $K_n$ ({prf:ref}`thm-urysohn-locally-compact`), and let $f=\sum_n2^{-n}f_n$. Since $T_tf(x)\to f(x)$ for
$t\to0$, the function $g=R_1f$ is also positive on $S$, and $g(\infty)=0$. By the first step $e^{-t}g(Y_t)$ is a right-continuous
supermartingale with nonnegative values. It is $0$ at the time $t$ if and only if $Y_t=\infty$, and it tends to $0$ from the left at the
time $s$ if $Y_{s-}=\infty$. So by {prf:ref}`prop-absorption-of-supermartingales-at-zero` the last claim of (1) holds almost surely. On
the exceptional null set we change $Y$ into the constant path $\infty$.

(2) Let $\mu$ be the distribution of $X_0$. For every $t$ we have $P(Y_t=\infty)=\int\hat p_t(x)(\{\infty\})\,d\mu(x)=0$ by
{prf:ref}`prop-kernels-of-feller-semigroups`(2). So almost surely $Y_n\in S$ for all $n\in\mathbb{N}$. By (1) then $Y_t\in S$ and
$Y_{t-}\in S$ for all $t$. On the exceptional null set we change $Y$ into a constant path in $S$. The last claim follows, because a Feller
process with values in $S$ is a Markov process with values in $S^+$ and with the transition function $\hat p$ of its semigroup.
:::

If $X$ is a Markov process with respect to a complete filtration, then the modification $Y$ is adapted to this filtration, and it is also
a Markov process with respect to it.

:::{prf:theorem} Strong Markov property of Feller processes
:label: thm-strong-markov-property-of-feller-processes

Let $X$ be a right-continuous Feller process with values in $S$ with respect to a filtration $(\mathcal{F}_t)$, let $\tau$ be a stopping
time of the filtration $(\mathcal{F}_{t+})$, and let $\mathcal{F}_{\tau+}$ be the $\sigma$-algebra of its past. For every bounded
measurable function $F\colon S^{[0,\infty)}\to\mathbb{R}$

$$
\mathbb{E}\big(F((X_{\tau+t})_{t\geq0})\bigm|\mathcal{F}_{\tau+}\big)=\mathbb{E}_{X_\tau}(F)\qquad\text{almost surely on }\{\tau<\infty\}.
$$

In particular, $X$ is a Markov process also with respect to $(\mathcal{F}_{t+})$.
:::

:::{prf:proof}
The process $X$ is progressive with respect to $(\mathcal{F}_{t+})$, and so $X_\tau$ on $\{\tau<\infty\}$ is measurable with respect to
$\mathcal{F}_{\tau+}$ ({prf:ref}`prop-adapted-progressive-predictable`(4) and {prf:ref}`prop-measurability-of-stopped-processes`). It
remains to show for all $A\in\mathcal{F}_{\tau+}$ with $A\subseteq\{\tau<\infty\}$ that

$$
\mathbb{E}\big(1_A\,F((X_{\tau+t})_{t\geq0})\big)=\mathbb{E}\big(1_A\,\mathbb{E}_{X_\tau}(F)\big).
$$ (eq-fp-strong-markov)

First let $F(\omega)=f_1(\omega(t_1))\cdots f_k(\omega(t_k))$ with $0\leq t_1<\dots<t_k$ and $f_i\in C_0(S)$. The function
$h(x)=\mathbb{E}_x(F)$ belongs to $C_0(S)$. This is clear for $k=1$, because $h=p_{t_1}f_1$. For $k\geq2$ we have $h=p_{t_1}(f_1h_1)$,
where $h_1$ is the function of the same kind for $f_2,\dots,f_k$ and the times $t_2-t_1,\dots,t_k-t_1$, and the claim follows by
induction. Let $\tau_n$ be the stopping times of {prf:ref}`lem-dyadic-approximation-of-stopping-times`. They have countably many values,
and $A\in\mathcal{F}_{\tau+}\subseteq\mathcal{F}_{\tau_n}$. So {prf:ref}`prop-strong-markov-property-countable-times` gives

$$
\mathbb{E}\Big(1_A\prod_{i=1}^kf_i(X_{\tau_n+t_i})\Big)=\mathbb{E}\big(1_A\,h(X_{\tau_n})\big).
$$

On $A$ the times $\tau_n>\tau$ decrease to $\tau$. Since $X$ is right continuous and the functions $f_i$ and $h$ are continuous and
bounded, we get {eq}`eq-fp-strong-markov` for $n\to\infty$ by dominated convergence.

Let $U_1,\dots,U_k\subseteq S$ be open sets. The function $1_{U_i}$ is the limit of an increasing sequence of nonnegative functions in
$C_0(S)$, for example of $x\mapsto\min(1,n\,d(x,S^+\setminus U_i))$ with a metric $d$ of $S^+$. So {eq}`eq-fp-strong-markov` holds for the
indicator functions of the sets $\{\omega:\omega(t_1)\in U_1,\dots,\omega(t_k)\in U_k\}$. These sets form a $\pi$-system that generates
the product $\sigma$-algebra. The measurable sets $C$ for which {eq}`eq-fp-strong-markov` holds with $F=1_C$ form a Dynkin system. So it
holds for all measurable sets, and by linearity and uniform limits for all bounded measurable functions $F$. For a constant time $\tau=s$
and $F(\omega)=f(\omega(t))$ we get the Markov property with respect to $(\mathcal{F}_{t+})$.
:::

:::{prf:corollary} Blumenthal's zero-one law
:label: cor-blumenthal-zero-one-law

Let $X$ be a right-continuous Feller process with values in $S$ and with $P(X_0=x)=1$ for a point $x\in S$, and let $(\mathcal{F}_t)$ be
its natural filtration. Then $P(A)\in\{0,1\}$ for every $A\in\mathcal{F}_{0+}$. In particular, a stopping time $\tau$ of
$(\mathcal{F}_{t+})$ satisfies $P(\tau=0)\in\{0,1\}$.
:::

:::{prf:proof}
The event $A$ belongs to the $\sigma$-algebra generated by $X$, so $1_A=F(X)$ for a measurable function
$F\colon S^{[0,\infty)}\to\{0,1\}$. {prf:ref}`thm-strong-markov-property-of-feller-processes` with $\tau=0$ gives, almost surely,
$1_A=\mathbb{E}(F(X)\mid\mathcal{F}_{0+})=\mathbb{E}_{X_0}(F)=\mathbb{E}_x(F)$. So $1_A$ is almost surely constant. The last claim holds
because $\{\tau=0\}\in\mathcal{F}_{0+}$.
:::

For example, a Brownian motion in $\mathbb{R}$ that starts at $0$ enters $(0,\infty)$ immediately. The time $\tau=\inf\{t\geq0:B_t>0\}$
satisfies $P(\tau\leq t)\geq P(B_t>0)=\frac12$ for all $t>0$, so $P(\tau=0)\geq\frac12$, and hence $P(\tau=0)=1$.

(sec-fp-dynkin)=
## The generator and the process

:::{prf:theorem} Dynkin's formula
:label: thm-dynkin-formula

Let $X$ be a right-continuous Feller process with values in $S$ with respect to a filtration $(\mathcal{F}_t)$, let $p$ be its transition
function, and let $A$ be its generator.

1. For every $f\in D(A)$ the process

   $$
   M_t=f(X_t)-f(X_0)-\int_0^tAf(X_s)\,ds,\qquad t\geq0,
   $$

   is a right-continuous martingale with respect to $(\mathcal{F}_t)$.
1. For $f\in D(A)$ and every stopping time $\tau$ of $(\mathcal{F}_{t+})$ with $\mathbb{E}(\tau)<\infty$

   $$
   \mathbb{E}(f(X_\tau))=\mathbb{E}(f(X_0))+\mathbb{E}\Big(\int_0^\tau Af(X_s)\,ds\Big).
   $$

1. Let $f,g\in C_0(S)$. Suppose that for every $x\in S$ there is a right-continuous Feller process $Y$ with the transition function $p$
   and $Y_0=x$ such that $f(Y_t)-\int_0^tg(Y_s)\,ds$ is a martingale. Then $f\in D(A)$ and $Af=g$.
:::

:::{prf:proof}
(1) The function $s\mapsto Af(X_s)$ is bounded and right continuous, so the integral is a limit of Riemann sums, it is measurable with
respect to $\mathcal{F}_t$, and it is continuous in $t$. Let $s\leq t$ and $C\in\mathcal{F}_s$. By Fubini's theorem, the Markov property,
and {eq}`eq-fp-evolution` at the point $X_s$,

$$
\begin{aligned}
\mathbb{E}\Big(1_C\int_s^tAf(X_u)\,du\Big)&=\int_s^t\mathbb{E}\big(1_C\,(p_{u-s}Af)(X_s)\big)\,du\\
&=\mathbb{E}\Big(1_C\int_0^{t-s}(p_vAf)(X_s)\,dv\Big)\\
&=\mathbb{E}\big(1_C\,(p_{t-s}f-f)(X_s)\big).
\end{aligned}
$$

This is equal to $\mathbb{E}(1_C(f(X_t)-f(X_s)))$. So $\mathbb{E}(1_C(M_t-M_s))=0$.

(2) By {prf:ref}`prop-usual-augmentation`(3) $M$ is a martingale with respect to $(\mathcal{F}_{t+})$. By
{prf:ref}`thm-optional-sampling-continuous-time` $\mathbb{E}(M_{\min(\tau,t)})=0$ for every $t\geq0$. Since
$|M_{\min(\tau,t)}|\leq2\|f\|+\tau\|Af\|$ and $\tau$ is almost surely finite, dominated convergence gives $\mathbb{E}(M_\tau)=0$.

(3) The expectation of the martingale at the time $t$ is $p_tf(x)-\int_0^tp_sg(x)\,ds$, and at the time $0$ it is $f(x)$. So
$p_tf-f=\int_0^tp_sg\,ds$ for all $t\geq0$, and {prf:ref}`prop-generator-orbits`(3) gives the claim.
:::

The next theorem describes the generator by the behaviour of the process until it leaves a small ball around its starting point.

:::{prf:theorem} Dynkin's characteristic operator
:label: thm-characteristic-operator

Let $p$ be a Feller transition function on $S$ with the generator $A$, and let $\varrho$ be a metric that defines the topology of $S$. For
every $x\in S$ let $X^x$ be a Feller process with the transition function $p$ and $X^x_0=x$ whose paths are right continuous and have left
limits; it exists by {prf:ref}`thm-existence-of-markov-processes` and {prf:ref}`thm-paths-of-feller-processes`. For $h>0$ let

$$
\tau^x_h=\inf\{t\geq0:\varrho(X^x_t,x)>h\}
$$

be the first time at which $X^x$ leaves the closed ball with the centre $x$ and the radius $h$. This is a stopping time of the
right-continuous filtration of $X^x$ ({prf:ref}`thm-hitting-times`(3)). The point $x$ is called *absorbing* if $p_t(x)=\delta_x$ for all
$t\geq0$.

1. Let $x\in S$ be absorbing. Then $Af(x)=0$ for all $f\in D(A)$.
1. Let $x\in S$ be not absorbing. Then $0<\mathbb{E}(\tau^x_h)<\infty$ for all sufficiently small $h>0$, and for all $f\in D(A)$

   $$
   Af(x)=\lim_{h\to0}\frac{\mathbb{E}(f(X^x_{\tau^x_h}))-f(x)}{\mathbb{E}(\tau^x_h)}.
   $$

1. Let $f,g\in C_0(S)$ be such that $g(x)=0$ for every absorbing point $x$, and that $g(x)$ is the limit in (2) for every other point $x$.
   Then $f\in D(A)$ and $Af=g$.
:::

:::{prf:proof}
(1) $T_tf(x)=f(x)$ for all $t\geq0$.

(2) We write $X$ and $\tau_h$ for $X^x$ and $\tau^x_h$. By right continuity $\tau_h>0$. There is $t>0$ with $p_t(x)(\{x\})<1$. The closed
balls $\{y:\varrho(x,y)\leq\varepsilon\}$ decrease to $\{x\}$ for $\varepsilon\to0$. So there are $\varepsilon>0$ and $q<1$ such that this
ball is compact and $p_t(x)(\{y:\varrho(x,y)\leq\varepsilon\})<q$. Let $f(y)=1$ for $\varrho(x,y)\leq\varepsilon/2$ and
$f(y)=\max(0,2-2\varrho(x,y)/\varepsilon)$ for the other points $y$. This function belongs to $C_0(S)$, and $p_tf(x)<q$. Since $p_tf$ is
continuous, there is $h_0\in(0,\varepsilon/2]$ with $p_tf(y)<q$ for all $y$ with $\varrho(x,y)\leq h_0$. Let $0<h\leq h_0$, and let $B$ be
the closed ball with the centre $x$ and the radius $h$. Then $p_t(y)(B)\leq p_tf(y)<q$ for all $y\in B$. If $\tau_h>nt$ with
$n\in\mathbb{N}$, then $X_{kt}\in B$ for $1\leq k\leq n$. By the Markov property $P(\tau_h>nt)\leq q^n$, and so

$$
\mathbb{E}(\tau_h)=\int_0^\infty P(\tau_h>s)\,ds\leq t\sum_{n=0}^\infty q^n=\frac t{1-q}<\infty.
$$

For $f\in D(A)$ {prf:ref}`thm-dynkin-formula`(2) gives

$$
\mathbb{E}(f(X_{\tau_h}))-f(x)-\mathbb{E}(\tau_h)\,Af(x)=\mathbb{E}\Big(\int_0^{\tau_h}\big(Af(X_s)-Af(x)\big)\,ds\Big).
$$

For $s<\tau_h$ we have $\varrho(X_s,x)\leq h$. So the absolute value of the right side is at most $\mathbb{E}(\tau_h)$ times the supremum
of $|Af(y)-Af(x)|$ over all $y$ with $\varrho(x,y)\leq h$, and this supremum tends to $0$ for $h\to0$.

(3) The functions $f$ for which there is a function $g$ with these properties form a linear subspace of $C_0(S)$, and $f$ determines $g$.
So $A'f=g$ defines a partially defined operator, and it extends $A$ by (1) and (2). It satisfies the positive maximum principle: if
$f(x)=\sup_Sf\geq0$, then the quotients in (2) are at most $0$. By {prf:ref}`thm-positive-maximum-principle`(3) $A'=A$.
:::

:::{prf:theorem} Continuous Feller processes and elliptic operators
:label: thm-continuous-feller-processes

Let $p$ be a Feller transition function on $\mathbb{R}^d$ whose generator $A$ is defined on the space $C_c^\infty(\mathbb{R}^d)$ of the
infinitely differentiable functions with compact support. For $x\in\mathbb{R}^d$ let $X^x$ be a Feller process with the transition
function $p$ and $X^x_0=x$ whose paths are right continuous and have left limits. The following conditions are equivalent.

- (a) For every $x\in\mathbb{R}^d$ almost all paths of $X^x$ are continuous.
- (b) The operator $A$ is *local* on $C_c^\infty(\mathbb{R}^d)$: if $f\in C_c^\infty(\mathbb{R}^d)$ is $0$ in a neighbourhood of a point
  $x$, then $Af(x)=0$.

In this case there are continuous functions $a_{ij}=a_{ji}$ and $b_i$ on $\mathbb{R}^d$, for $1\leq i,j\leq d$, such that
$\sum_{i,j}a_{ij}(x)u_iu_j\geq0$ for all $x,u\in\mathbb{R}^d$, and

$$
Af(x)=\frac12\sum_{i,j=1}^da_{ij}(x)\,\frac{\partial^2f}{\partial x_i\partial x_j}(x)+\sum_{i=1}^db_i(x)\,\frac{\partial f}{\partial x_i}(x)
$$

for all $f\in C_c^\infty(\mathbb{R}^d)$ and $x\in\mathbb{R}^d$.
:::

:::{prf:proof}
*(a) implies (b).* We use {prf:ref}`thm-characteristic-operator` with the Euclidean metric and write $\tau_h$ for $\tau^x_h$. Let $f=0$ in
the ball with the centre $x$ and the radius $h_0$. If $x$ is absorbing, then $Af(x)=0$. Otherwise, for small $h\in(0,h_0)$ the time
$\tau_h$ is almost surely finite and $|X^x_{\tau_h}-x|=h$ by continuity, and so $f(X^x_{\tau_h})=0=f(x)$. By
{prf:ref}`thm-characteristic-operator`(2) $Af(x)=0$.

*(b) implies (a).* Let $\varepsilon>0$ and $R>0$. For $z\in\mathbb{R}^d$ there is a function $f\in C_c^\infty(\mathbb{R}^d)$ with
$0\leq f\leq1$ that is $0$ on the open ball $B(z,\varepsilon)$ and $1$ at all points $y$ with $|y|\leq R$ and $|y-z|\geq2\varepsilon$. For
$x\in B(z,\varepsilon)$ we have $f(x)=Af(x)=0$ by (b). So

$$
\frac{p_t(x)(\{y:|y|\leq R,\,|y-z|\geq2\varepsilon\})}t\leq\frac{p_tf(x)-f(x)}t-Af(x)\leq\Big\|\frac{T_tf-f}t-Af\Big\|,
$$

and the norm on the right side tends to $0$ for $t\to0$. For $x\in B(z,\varepsilon)$ a point $y$ with $|y-x|\geq3\varepsilon$ satisfies
$|y-z|\geq2\varepsilon$. We cover the ball of the radius $R$ by finitely many balls $B(z,\varepsilon)$ and get

$$
\alpha_t=\sup_{|x|\leq R}p_t(x)\big(\{y:|y|\leq R,\,|y-x|\geq3\varepsilon\}\big)=o(t)\qquad(t\to0).
$$

Let $X=X^x$ and $N\geq1$, and let $E_n$ be the event that for some $k$ with $1\leq k\leq n$ the points $X_{(k-1)N/n}$ and $X_{kN/n}$ have
at most the norm $R$ and at least the distance $3\varepsilon$. By the Markov property $P(E_n)\leq n\,\alpha_{N/n}\to0$. Consider a path
with $|X_s|\leq R$ for all $s\leq N$ that has a jump $|X_s-X_{s-}|>3\varepsilon$ at a time $s\in(0,N]$. For the numbers $k_n$ with
$(k_n-1)N/n<s\leq k_nN/n$ we have $X_{(k_n-1)N/n}\to X_{s-}$ and $X_{k_nN/n}\to X_s$. So this path belongs to $E_n$ for all large $n$. By
Fatou's lemma the event that $E_n$ holds for all large $n$ has the probability $0$. A path that is right continuous with left limits is
bounded on $[0,N]$. We take the union over $R\in\mathbb{N}$, over $N\in\mathbb{N}$, and over $\varepsilon=1/m$ with $m\geq1$, and see that
almost surely $X$ has no jumps.

*The form of $A$.* Suppose (a) and (b). Let $x\in\mathbb{R}^d$. If $\varphi\in C_c^\infty(\mathbb{R}^d)$ is $1$ in a neighbourhood of $x$,
then $A\varphi(x)=0$. This follows from {prf:ref}`thm-characteristic-operator` as in the first part, because $\varphi(X^x_{\tau_h})=1$ for
small $h$. For two functions in $C_c^\infty(\mathbb{R}^d)$ that agree in a neighbourhood of $x$, the values of $A$ at $x$ agree by (b).

Let $f\in C_c^\infty(\mathbb{R}^d)$ be a function such that $f$ and its partial derivatives of the orders $1$ and $2$ vanish at $x$. We
claim that $Af(x)=0$. Let $\varphi$ be as before, and let $q(y)=|y-x|^2\varphi(y)$. Let $\varepsilon>0$. By Taylor's formula there is a
neighbourhood $U$ of $x$ with $f(y)\leq\varepsilon|y-x|^2=\varepsilon q(y)$ for $y\in U$. Let $\psi\in C_c^\infty(\mathbb{R}^d)$ with
$0\leq\psi\leq1$ have its support in $U$ and be $1$ in a neighbourhood of $x$ ({prf:ref}`prop-smooth-bump-functions`(2)). The function
$(f-\varepsilon q)\psi$ is nowhere positive, and it is $0$ at $x$. By the positive maximum principle and locality
$Af(x)-\varepsilon Aq(x)=A((f-\varepsilon q)\psi)(x)\leq0$. For $\varepsilon\to0$ we get $Af(x)\leq0$. The same holds for $-f$.

Now let $f\in C_c^\infty(\mathbb{R}^d)$ be arbitrary. The difference of $f$ and the function

$$
y\mapsto\Big(f(x)+\sum_if_i(x)\,(y_i-x_i)+\frac12\sum_{i,j}f_{ij}(x)\,(y_i-x_i)(y_j-x_j)\Big)\varphi(y),
$$

where $f_i$ and $f_{ij}$ are the partial derivatives of $f$, vanishes at $x$ together with its partial derivatives of the orders $1$ and
$2$. So $Af(x)$ has the claimed form with

$$
b_i(x)=A\big((y_i-x_i)\varphi\big)(x),\qquad a_{ij}(x)=A\big((y_i-x_i)(y_j-x_j)\varphi\big)(x),
$$

where $y_i$ stands for the $i$-th coordinate function. These numbers do not depend on the choice of $\varphi$. For $u\in\mathbb{R}^d$ the
function $-(u\cdot(y-x))^2\varphi(y)$ with $\varphi\geq0$ is nowhere positive and is $0$ at $x$. So $\sum_{i,j}a_{ij}(x)u_iu_j\geq0$ by
the positive maximum principle. Finally, let $\varphi$ be $1$ in a neighbourhood of a closed ball. For $x$ in this ball $A\varphi(x)=0$,
and so

$$
b_i(x)=A(y_i\varphi)(x),\qquad a_{ij}(x)=A(y_iy_j\varphi)(x)-x_i\,b_j(x)-x_j\,b_i(x).
$$

Hence the functions $b_i$ and $a_{ij}$ are continuous.
:::

For the Brownian motion in $\mathbb{R}^d$ the matrix $(a_{ij}(x))$ is the unit matrix and $b=0$
({prf:ref}`ex-generators-of-feller-processes`(3)). A Feller process on $\mathbb{R}^d$ as in the theorem is called a *diffusion* with the
drift $b$ and the diffusion matrix $(a_{ij})$.

% history

Kallenberg's notes give the following account (pp. 868–869 of {cite}`Kallenberg2021`). Kolmogorov determined the transition probabilities
of a process from local characteristics, by the forward and the backward equation, and he proposed in 1935 to regard the transition
kernels as operators. Feller derived in 1936 criteria for the existence and the uniqueness of the solutions of the two equations. Hille
and Yosida developed the general theory of contraction semigroups independently of each other in 1948, and both saw its importance for
Markov processes. Feller's papers of 1952 and 1954 on diffusions of one dimension made the power of this method clear, and Dynkin began in
1955 a systematic study of the semigroups of Markov processes, in which he introduced his characteristic operator.

By the same notes the positive maximum principle appeared first in a work of Itô of 1957, and {prf:ref}`prop-cores-of-generators`(2) is
due to Watanabe in 1968. Kinney showed in 1953 that every Feller process has a version with right-continuous paths that have left limits.
The strong Markov property of Feller processes was proved independently by Dynkin and Yushkevich in 1956 and by Blumenthal in 1957, after
special cases of Doob, Hunt, and Ray, and Blumenthal's paper also contains his zero-one law. A version of
{prf:ref}`thm-continuous-feller-processes` is in a paper of Dynkin of 1956 (p. 869 of {cite}`Kallenberg2021`). Of these papers we have
read four for this page: that of Hunt, that of Dynkin and Yushkevich, that of Blumenthal, and that of Dynkin of 1956 on infinitesimal
operators.

Hunt proves the strong Markov property for the Brownian motion and for processes with stationary independent increments (Theorem 2.5,
p. 297, and Section 3.1, p. 300 of {cite}`Hunt1956`). Dynkin and Yushkevich define strong Markov processes, and give an example of a
Markov process with continuous paths that is not one of them (pp. 135–136 of {cite}`DynkinYushkevich1956`). They prove that a
right-continuous Markov process with values in a metric space is strongly Markov if its transition operators map the bounded continuous
functions to continuous functions (Theorem 2, p. 136, and pp. 138–139 of {cite}`DynkinYushkevich1956`). Blumenthal proves the same under
the same condition on the transition operators, for every filtration $(\mathcal{F}_t)$ with respect to which the process is a Markov
process and for the stopping times of $(\mathcal{F}_{t+})$ (Theorem 1.1, pp. 55–57 of {cite}`Blumenthal1957`), and deduces the zero-one
law (p. 57 of {cite}`Blumenthal1957`). A Feller transition function $p$ on $S$ satisfies the condition. The measures $p_t(x)$ are
probability measures, and for such measures the convergence of the integrals of all functions in $C_0(S)$ implies the convergence of the
integrals of all bounded continuous functions. So the proofs of Blumenthal contain
{prf:ref}`thm-strong-markov-property-of-feller-processes` and {prf:ref}`cor-blumenthal-zero-one-law`.

In the paper of Dynkin a Feller process is a Markov process in a metric space whose transition operators map the bounded continuous
functions to such functions (p. 40 of {cite}`Dynkin1956Infinitesimal`). The paper proves {prf:ref}`thm-dynkin-formula`(2) for
right-continuous strong Markov processes (Theorem 2, pp. 38–39 of {cite}`Dynkin1956Infinitesimal`). It defines an operator by the limit in
{prf:ref}`thm-characteristic-operator`(2), with all small neighbourhoods of the point in the place of the balls. For a right-continuous
Feller process this operator extends the generator, and the two are equal if the space is compact (Theorems 4 and 5, pp. 41–42 of
{cite}`Dynkin1956Infinitesimal`). If the paths are continuous, then the operator is local, and in coordinates that belong to its domain
together with their products it is an elliptic differential operator of order at most $2$ (pp. 42–44 of
{cite}`Dynkin1956Infinitesimal`). This corresponds to the implication from (a) to (b) in {prf:ref}`thm-continuous-feller-processes` and to
the form of $A$. The implication from (b) to (a) is not in the paper. Some of its results had been published before without detailed proofs
(p. 35 of {cite}`Dynkin1956Infinitesimal`).

The text follows Kallenberg (Chapter 17 of {cite}`Kallenberg2021`). The proofs of {prf:ref}`thm-strong-continuity-of-feller-semigroups`(1)
and of the implication from (b) to (a) in {prf:ref}`thm-continuous-feller-processes` are different. Kallenberg gets the strong continuity
from the Yosida approximation of the generator (Lemma 17.7, pp. 372–373 of {cite}`Kallenberg2021`). Here it is shown directly for the
functions $R_\lambda f$; as in his book, the Riesz representation theorem gives the density of these functions. For the implication from
(b) to (a) he uses Dynkin's formula (p. 385 of {cite}`Kallenberg2021`), and the proof on this page a bound for the probability of a jump
in a short time.

% formalisation-note

The formalisation links on this page point to Tau Ceti, to files by the Tau Ceti contributors. Feller semigroups and Feller processes were
not found there or in Mathlib. The links concern strongly continuous contraction semigroups on Banach spaces, in the directory
`TauCeti/Analysis/Semigroups`, and right-continuous processes with independent increments, with Brownian motion and Poisson processes as
special cases, in the directory `TauCeti/Probability`.
