(sec-ito-integral)=
# The Itô integral

The Itô integral integrates a random function of time with respect to a Brownian motion. If the function is constant on each of finitely
many intervals of time, then the integral is the sum of its values, each multiplied by the increment of the Brownian motion over the
interval. The paths of a Brownian motion are not of bounded variation, so the integral of a general function cannot be defined path by path
as a limit of such sums. But if the function depends only on the past, and if the mean of the integral of its square is finite, then the
integral exists as a limit in the mean square: the function is approximated by functions that are constant on intervals of time, with values
that depend only on what happened before the interval. The integral is then a martingale in its upper limit, and its second moment is the
mean of the integral of the square of the function.

This page contains, as its main results, the integral of square-integrable processes and its isometry
({prf:ref}`thm-ito-integral-of-square-integrable-processes`); its extension to all progressive processes whose paths are
square-integrable on bounded intervals ({prf:ref}`thm-ito-integral-of-locally-square-integrable-processes`); the characterisation of the
integral by its covariations ({prf:ref}`prop-covariations-of-the-ito-integral`); and the integrals of deterministic functions, which are
Gaussian ({prf:ref}`thm-ito-integral-of-deterministic-functions`).

It also contains sums for the integral of a Brownian motion with respect to itself
({prf:ref}`ex-sums-for-the-integral-of-brownian-motion`); the simple processes, their integrals, and their density
({prf:ref}`def-integrands-of-the-ito-integral`, {prf:ref}`prop-integrals-of-simple-processes`, and
{prf:ref}`lem-approximation-by-simple-processes`); the rules for stopping, for locality, and for factors
({prf:ref}`prop-rules-for-the-ito-integral`); limits of integrals and the convergence of the sums
({prf:ref}`prop-limits-of-ito-integrals`); an integral whose value at the time $1$ is the constant $1$
({prf:ref}`ex-ito-integral-with-constant-value`); and integrals in several dimensions and Itô processes
({prf:ref}`def-ito-integral-in-several-dimensions`, {prf:ref}`prop-covariation-of-ito-integrals-in-several-dimensions`,
{prf:ref}`def-ito-process`, and {prf:ref}`prop-coefficients-of-an-ito-process`).

**Conventions.** The index set of all filtrations and processes is $[0,\infty)$. We fix a probability space $(\Omega,\mathcal{F},P)$ with
a complete filtration $(\mathcal{F}_t)_{t\geq0}$ ({prf:ref}`def-filtration`) and a real Brownian motion $B$ with respect to
$(\mathcal{F}_t)$ ({prf:ref}`def-brownian-motion-in-several-dimensions` with $d=1$) all of whose paths are continuous. The main example
is a Brownian motion with the usual augmentation of its natural filtration ({prf:ref}`thm-augmented-brownian-filtration`). A process is
*continuous* if all its paths are. Local martingales and localising sequences are those of [](#sec-local-martingales), and $[M,N]$ is the
covariation ({prf:ref}`def-covariation`); we have $[B]_t=t$ ({prf:ref}`prop-martingales-of-brownian-motion-in-several-dimensions`). The
process $X^\tau$ is $X$ stopped at $\tau$. Equalities between processes hold up to indistinguishability.

Statements about *almost all $(s,\omega)$* refer to the product of Lebesgue measure on $[0,\infty)$ and $P$. Progressive processes are
those of {prf:ref}`def-adapted-process`. Sums, products, and pointwise limits of real progressive processes are progressive. If $H$ is
progressive with values in $[0,\infty]$, then $\int_0^tH_s\,ds$ is measurable with respect to $\mathcal{F}_t$ by Tonelli's theorem
({prf:ref}`thm-tonelli`). Let $H$ be a real progressive process such that almost surely $\int_0^t|H_s|\,ds<\infty$ for all $t$. On the
event of the probability $0$ where this fails we let $\int_0^tH_s\,ds=0$ for all $t$. As the filtration is complete, $\int_0^tH_s\,ds$ is
then a continuous adapted process, and its paths are of bounded variation on bounded intervals.

(sec-ito-sums)=
## Sums for the integral of a Brownian motion

:::{prf:example} Brownian motion with respect to itself
:label: ex-sums-for-the-integral-of-brownian-motion

Let $T>0$ and $0\leq\theta\leq1$. For a subdivision $\pi=(t_0,\dots,t_n)$ of $[0,T]$ with $0=t_0<t_1<\dots<t_n=T$ and the mesh
$|\pi|=\max_k(t_k-t_{k-1})$ let $s_k=t_{k-1}+\theta(t_k-t_{k-1})$ and

$$
S_\pi=\sum_{k=1}^nB_{s_k}\bigl(B_{t_k}-B_{t_{k-1}}\bigr).
$$

We show that

$$
S_\pi\to\tfrac12B_T^2+\bigl(\theta-\tfrac12\bigr)T\quad\text{in }L^2(P)\text{ for }|\pi|\to0.
$$

Since $b(a-b)=\frac12(a^2-b^2-(a-b)^2)$ and $B_0=0$ almost surely, the sum for $\theta=0$ is

$$
\sum_{k=1}^nB_{t_{k-1}}\bigl(B_{t_k}-B_{t_{k-1}}\bigr)=\tfrac12\bigl(B_T^2-Q_\pi\bigr),\qquad Q_\pi=\sum_{k=1}^n\bigl(B_{t_k}-B_{t_{k-1}}\bigr)^2,
$$

and $\mathbb{E}((Q_\pi-T)^2)\leq2T|\pi|$ by {prf:ref}`thm-quadratic-variation-of-brownian-motion`. For general $\theta$ the sum $S_\pi$
contains in addition

$$
R_\pi=\sum_{k=1}^n\bigl(X_k^2+X_kY_k\bigr),\qquad X_k=B_{s_k}-B_{t_{k-1}},\quad Y_k=B_{t_k}-B_{s_k}.
$$

The variables $X_1,Y_1,\dots,X_n,Y_n$ are independent and centred, and with $\delta_k=t_k-t_{k-1}$ they have the distributions
$N(0,\theta\delta_k)$ and $N(0,(1-\theta)\delta_k)$. So $X_k^2+X_kY_k$ has the mean $\theta\delta_k$. The variances of $X_k^2$ and
$X_kY_k$ are $2\theta^2\delta_k^2$ and $\theta(1-\theta)\delta_k^2$, and their covariance is $\mathbb{E}(X_k^3)\,\mathbb{E}(Y_k)=0$.
Therefore

$$
\mathbb{E}\bigl((R_\pi-\theta T)^2\bigr)=\sum_{k=1}^n\theta(1+\theta)\,\delta_k^2\leq2T|\pi|,
$$

and the assertion follows.

The limit depends on the place at which the first factor is evaluated. For a continuous function of bounded variation in place of the
path of $B$ this cannot happen ({prf:ref}`thm-existence-of-the-riemann-stieltjes-integral`). The mean of the limit is $\theta T$, so the
limit is a martingale as a function of $T$ only for $\theta=0$, and then it is $\frac12(B_T^2-T)$. This is the choice for the Itô
integral. For $\theta=\frac12$ the limit is $\frac12B_T^2$, as in ordinary calculus.
:::

(sec-ito-square-integrable)=
## Square-integrable integrands

:::{prf:definition} Integrands and simple processes
:label: def-integrands-of-the-ito-integral

1. Let $\mathcal{L}^2$ be the set of the real progressive processes $H$ with $\mathbb{E}\int_0^TH_s^2\,ds<\infty$ for every $T\geq0$.
1. Let $\mathcal{L}^2_{\mathrm{loc}}$ be the set of the real progressive processes $H$ such that almost surely $\int_0^TH_s^2\,ds<\infty$
   for every $T\geq0$.
1. A *simple process* is a process of the form

   $$
   H_s=\sum_{k=1}^n\xi_k\,1_{(t_{k-1},t_k]}(s)
   $$

   with $0\leq t_0<t_1<\dots<t_n$ and random variables $\xi_k$ with $\mathbb{E}(\xi_k^2)<\infty$ that are measurable with respect to
   $\mathcal{F}_{t_{k-1}}$. Its *integral* with respect to $B$ is the process $H\cdot B$ with

   $$
   (H\cdot B)_t=\sum_{k=1}^n\xi_k\bigl(B_{\min(t_k,t)}-B_{\min(t_{k-1},t)}\bigr).
   $$
:::

The paths of a simple process are continuous from the left, and so a simple process is predictable and progressive
({prf:ref}`prop-adapted-progressive-predictable`); it belongs to $\mathcal{L}^2$. Its integral does not depend on the representation.
Indeed, an additional point $u$ with $t_{k-1}<u<t_k$, and the factor $\xi_k$ for both parts of the interval, do not change the sum, and
neither do additional intervals with the factor $0$. So two representations can be given the same points, and then the factors are the
same, because they are the values of $H$. In the same way we see that $H\cdot B$ is linear in $H$. For $s\leq t$ we write

$$
\int_0^tH_r\,dB_r=(H\cdot B)_t,\qquad\int_s^tH_r\,dB_r=(H\cdot B)_t-(H\cdot B)_s .
$$

:::{prf:proposition} Integrals of simple processes
:label: prop-integrals-of-simple-processes

Let $H$ and $K$ be simple processes.

1. $H\cdot B$ is a continuous martingale with $(H\cdot B)_0=0$ and $\mathbb{E}((H\cdot B)_t^2)<\infty$ for every $t$.
1. For $0\leq s\leq t$ almost surely

   $$
   \mathbb{E}\Bigl(\int_s^tH_r\,dB_r\int_s^tK_r\,dB_r\Bigm|\mathcal{F}_s\Bigr)=\mathbb{E}\Bigl(\int_s^tH_rK_r\,dr\Bigm|\mathcal{F}_s\Bigr).
   $$
:::

:::{prf:proof}
Let $0\leq s\leq t$. We represent $H$ and $K$ with the same points $t_0<\dots<t_n$, among which are $s=t_i$ and $t=t_m$, and with the
factors $\xi_k$ and $\zeta_k$. Let $D_k=B_{t_k}-B_{t_{k-1}}$ and $\mathcal{G}_k=\mathcal{F}_{t_k}$. The variable $D_k$ is independent of
$\mathcal{G}_{k-1}$, and it has the mean $0$ and the variance $\delta_k=t_k-t_{k-1}$. Since $\xi_k$ is measurable with respect to
$\mathcal{G}_{k-1}$, we have $\mathbb{E}(\xi_k^2D_k^2)=\mathbb{E}(\xi_k^2)\,\delta_k<\infty$, and the same holds for $\zeta_kD_k$.

(1) The process $H\cdot B$ is continuous and adapted, its value at $0$ is $0$, and its values have finite second moments. By
{prf:ref}`thm-pull-out-property` and {prf:ref}`prop-conditional-expectation-independence`
$\mathbb{E}(\xi_kD_k\mid\mathcal{G}_{k-1})=\xi_k\,\mathbb{E}(D_k)=0$. For $k>i$ we have $\mathcal{F}_s\subseteq\mathcal{G}_{k-1}$, and so
$\mathbb{E}(\xi_kD_k\mid\mathcal{F}_s)=0$ by the tower property. The sum over $i<k\leq m$ gives
$\mathbb{E}(\int_s^tH_r\,dB_r\mid\mathcal{F}_s)=0$.

(2) The product of the two integrals is the sum of the integrable variables $\xi_k\zeta_lD_kD_l$ with $i<k,l\leq m$. For $k<l$

$$
\mathbb{E}(\xi_kD_k\zeta_lD_l\mid\mathcal{G}_{l-1})=\xi_kD_k\,\mathbb{E}(\zeta_lD_l\mid\mathcal{G}_{l-1})=0,
$$

and the same holds for $l<k$ with $\mathcal{G}_{k-1}$. For $k=l$

$$
\mathbb{E}(\xi_k\zeta_kD_k^2\mid\mathcal{G}_{k-1})=\xi_k\zeta_k\,\mathbb{E}(D_k^2)=\xi_k\zeta_k\,\delta_k.
$$

We take conditional expectations with respect to $\mathcal{F}_s$ and add. This gives the assertion, because

$$
\sum_{i<k\leq m}\xi_k\zeta_k\delta_k=\int_s^tH_rK_r\,dr .
$$
:::

:::{prf:lemma} Approximation by simple processes
:label: lem-approximation-by-simple-processes

1. For every $H\in\mathcal{L}^2$ there are simple processes $H^1,H^2,\dots$ such that $\mathbb{E}\int_0^T(H^n_s-H_s)^2\,ds\to0$ for every
   $T\geq0$.
1. For every $H\in\mathcal{L}^2_{\mathrm{loc}}$ there are simple processes $H^1,H^2,\dots$ such that $\int_0^T(H^n_s-H_s)^2\,ds\to0$ in
   probability for every $T\geq0$.
1. For every real progressive process $H$ there is a predictable process $K$ with $K_s(\omega)=H_s(\omega)$ for almost all $(s,\omega)$.
:::

:::{prf:proof}
(1) It is enough to find, for every $N\in\mathbb{N}$ and every $\varepsilon>0$, a simple process $K$ with
$\mathbb{E}\int_0^N(K_s-H_s)^2\,ds\leq\varepsilon$; then we choose $H^n$ for $N=n$ and $\varepsilon=1/n$. We change $H$ in three steps,
each of which makes an arbitrarily small error in $L^2([0,N]\times\Omega)$.

*Bounded processes.* The bounded progressive processes $H1_{\{|H|\leq m\}}$ converge to $H$ for $m\to\infty$ by dominated convergence. So
we may assume that $|H|\leq c$ with a constant $c$.

*Continuous processes.* Let $A_s=\int_0^sH_r\,dr$ and

$$
H^{(m)}_s=m\bigl(A_s-A_{\max(s-1/m,0)}\bigr)\qquad(m\geq1).
$$

These processes are continuous and adapted, and $|H^{(m)}|\leq c$. For every $\omega$ and almost every $s>0$ the function $A(\omega)$ has
the derivative $H_s(\omega)$ at $s$ ({prf:ref}`thm-derivatives-of-indefinite-integrals`), and then $H^{(m)}_s(\omega)\to H_s(\omega)$. By
Tonelli's theorem the convergence holds for almost all $(s,\omega)$, and by dominated convergence $H^{(m)}\to H$ in
$L^2([0,N]\times\Omega)$. So we may assume that $H$ is also continuous.

*Simple processes.* The simple processes

$$
K^{(m)}_s=\sum_{k=1}^{mN}H_{(k-1)/m}\,1_{((k-1)/m,\,k/m]}(s)
$$

are bounded by $c$ and converge to $H_s$ for all $s\in(0,N]$ and all $\omega$, because $H$ is continuous. By dominated convergence they
converge in $L^2([0,N]\times\Omega)$.

(2) Let $A_s=\int_0^sH_r^2\,dr\in[0,\infty]$. For $s\leq t$ we have $A_s=\int_0^t1_{\{r\leq s\}}H_r^2\,dr$, so $A$ is progressive by
Tonelli's theorem. The process $G^m=H1_{\{A\leq m\}}$ is progressive, and $\int_0^\infty(G^m_s)^2\,ds\leq m$, because the paths of $A$
are nondecreasing and continuous from the left. So $G^m\in\mathcal{L}^2$, and by (1) there is a simple process $H^m$ with
$\mathbb{E}\int_0^m(H^m_s-G^m_s)^2\,ds\leq1/m$. On the event $\{A_T\leq m\}$ the processes $H$ and $G^m$ agree on $[0,T]$. Therefore, for
$\varepsilon>0$ and $m\geq T$,

$$
P\Bigl(\int_0^T(H^m_s-H_s)^2\,ds\geq\varepsilon\Bigr)\leq P(A_T>m)+\frac1{m\varepsilon},
$$

and the right-hand side tends to $0$ for $m\to\infty$, since $A_T<\infty$ almost surely.

(3) The process $G=\arctan H$ is progressive and bounded. By (1) there are simple processes $G^n$ with
$\mathbb{E}\int_0^n(G^n_s-G_s)^2\,ds\leq2^{-n}$. Hence $\sum_n(G^n_s-G_s)^2<\infty$ for almost all $(s,\omega)$, and so $G^n\to G$ almost
everywhere. Simple processes are predictable. So $L=\limsup_nG^n$ is predictable, and so is the process $K$ with $K=\tan L$ where
$|L|<\pi/2$ and $K=0$ elsewhere. It is equal to $H$ almost everywhere.
:::

:::{prf:theorem} The integral of square-integrable processes
:label: thm-ito-integral-of-square-integrable-processes

Let $H\in\mathcal{L}^2$. There is a continuous martingale $H\cdot B$ with $(H\cdot B)_0=0$ and $\mathbb{E}((H\cdot B)_t^2)<\infty$ for
all $t$ such that, for all simple processes $H^1,H^2,\dots$ and every $T\geq0$,

$$
\mathbb{E}\int_0^T(H^n_s-H_s)^2\,ds\to0\qquad\text{implies}\qquad\mathbb{E}\Bigl(\sup_{t\leq T}\bigl|(H^n\cdot B)_t-(H\cdot B)_t\bigr|^2\Bigr)\to0.
$$

It is unique up to indistinguishability. We call it the *Itô integral* of $H$ and write $\int_0^tH_s\,dB_s=(H\cdot B)_t$. Let
$H,K\in\mathcal{L}^2$.

1. $(\alpha H+\beta K)\cdot B=\alpha\,(H\cdot B)+\beta\,(K\cdot B)$ for $\alpha,\beta\in\mathbb{R}$.
1. For $0\leq s\leq t$ almost surely

   $$
   \mathbb{E}\Bigl(\int_s^tH_r\,dB_r\int_s^tK_r\,dB_r\Bigm|\mathcal{F}_s\Bigr)=\mathbb{E}\Bigl(\int_s^tH_rK_r\,dr\Bigm|\mathcal{F}_s\Bigr).
   $$

   In particular

   $$
   \mathbb{E}\Bigl(\int_0^tH_s\,dB_s\Bigr)=0,\qquad\mathbb{E}\Bigl(\Bigl(\int_0^tH_s\,dB_s\Bigr)^2\Bigr)=\mathbb{E}\int_0^tH_s^2\,ds .
   $$
1. $[H\cdot B,K\cdot B]_t=\int_0^tH_sK_s\,ds$.
1. Let $T>0$. The map $H\mapsto\int_0^TH_s\,dB_s$ is a linear isometry from the Hilbert space of the progressive processes on $[0,T]$
   with $\mathbb{E}\int_0^TH_s^2\,ds<\infty$, where processes that are equal for almost all $(s,\omega)$ are identified, onto a closed
   subspace of $L^2(P)$.

The equality for the second moments in (2) is called the *Itô isometry*.
:::

:::{prf:proof}
*An inequality.* For simple processes $G$ and $G'$ the process $(G-G')\cdot B$ is a continuous martingale. By the inequality for the
maximum ({prf:ref}`thm-lp-inequality-continuous-time` with $p=2$) and {prf:ref}`prop-integrals-of-simple-processes`(2)

$$
\mathbb{E}\Bigl(\sup_{t\leq T}\bigl|(G\cdot B)_t-(G'\cdot B)_t\bigr|^2\Bigr)\leq4\,\mathbb{E}\int_0^T(G_s-G'_s)^2\,ds.\tag{$*$}
$$

*Existence.* Let $(H^n)$ be a sequence as in {prf:ref}`lem-approximation-by-simple-processes`(1). By $(*)$ the variables
$\sup_{t\leq T}|(H^n\cdot B)_t-(H^m\cdot B)_t|$ tend to $0$ in $L^2(P)$ for $n,m\to\infty$, and so in probability. By
{prf:ref}`prop-limits-of-continuous-local-martingales`(1) there is a continuous adapted process $X$ such that, for a subsequence, the
paths of $H^{m_j}\cdot B$ converge almost surely to those of $X$ uniformly on bounded intervals. Since the filtration is complete, we may
set $X=0$ on an event of the probability $0$, and so $X_0=0$. Fatou's lemma for $m=m_j\to\infty$ and $(*)$ give

$$
\mathbb{E}\Bigl(\sup_{t\leq T}\bigl|(H^n\cdot B)_t-X_t\bigr|^2\Bigr)\leq4\,\mathbb{E}\int_0^T(H^n_s-H_s)^2\,ds\to0\qquad(n\to\infty).
$$

In particular $(H^n\cdot B)_t\to X_t$ in $L^2(P)$. So $X_t$ has a finite second moment. Conditional expectations are continuous in
$L^1(P)$, and therefore the limit $X$ of the martingales $H^n\cdot B$ is a martingale. Let $T\geq0$, and let $(G^n)$ be another sequence
of simple processes with $\mathbb{E}\int_0^T(G^n_s-H_s)^2\,ds\to0$. Then $\mathbb{E}\int_0^T(G^n_s-H^n_s)^2\,ds\to0$, and $(*)$ shows
that $\mathbb{E}(\sup_{t\leq T}|(G^n\cdot B)_t-X_t|^2)\to0$. So $H\cdot B=X$ has the required property. Two processes with this property
agree almost surely on $[0,T]$ for every $T$, by means of the sequence $(H^n)$. For a simple process $H$ the constant sequence shows that
the new integral is the old one.

(1) and (2) hold for simple processes. Let $(H^n)$ and $(K^n)$ be the sequences of {prf:ref}`lem-approximation-by-simple-processes`(1)
for $H$ and $K$. Then $\alpha H^n+\beta K^n$ is such a sequence for $\alpha H+\beta K$, and this gives (1). The products of the integrals
of $H^n$ and $K^n$ over $[s,t]$ converge in $L^1(P)$, and $\mathbb{E}\int_s^t|H^n_rK^n_r-H_rK_r|\,dr\to0$, both by the Cauchy–Schwarz
inequality. Since conditional expectations are continuous in $L^1(P)$, (2) follows. The first special case is the martingale property for
the time $0$.

(3) Let $X=H\cdot B$ and $C_t=\int_0^tH_s^2\,ds$. Since $X$ is a martingale, (2) with $K=H$ gives for $s\leq t$

$$
\mathbb{E}(X_t^2-X_s^2\mid\mathcal{F}_s)=\mathbb{E}\bigl((X_t-X_s)^2\mid\mathcal{F}_s\bigr)=\mathbb{E}(C_t-C_s\mid\mathcal{F}_s).
$$

So $X^2-C$ is a martingale. The process $C$ is continuous, adapted, and nondecreasing with $C_0=0$. By the uniqueness in
{prf:ref}`thm-existence-of-the-quadratic-variation` we have $[X]=C$. Let $Y=K\cdot B$. By (1) and by what we have shown,
$[X\pm Y]_t=\int_0^t(H_s\pm K_s)^2\,ds$, and $[X,Y]=\frac14([X+Y]-[X-Y])$ gives (3).

(4) A process $H$ on $[0,T]$ can be continued by $H_s=0$ for $s>T$. By (1) and (2) the map is linear and preserves the norm. The sets
$C\subseteq[0,T]\times\Omega$ whose indicator functions are progressive form a $\sigma$-algebra, and the progressive processes on $[0,T]$
are the functions that are measurable with respect to it. So the processes in question form the space $L^2$ of this $\sigma$-algebra,
which is complete ({prf:ref}`thm-completeness-lebesgue-spaces`). Hence the image is complete, and so it is closed.
:::

For example $\mathbb{E}\int_0^TB_s^2\,ds=\int_0^Ts\,ds<\infty$, so $B\in\mathcal{L}^2$. For a subdivision $\pi$ of $[0,T]$ let
$H^\pi_s=B_{t_{k-1}}$ for $t_{k-1}<s\leq t_k$. Then $\mathbb{E}\int_0^T(H^\pi_s-B_s)^2\,ds\leq T|\pi|$, and the integral of $H^\pi$ over
$[0,T]$ is the sum of {prf:ref}`ex-sums-for-the-integral-of-brownian-motion` for $\theta=0$. Therefore

$$
\int_0^TB_s\,dB_s=\tfrac12\bigl(B_T^2-T\bigr).
$$

The integral does not change if the filtration is replaced by a larger complete filtration with respect to which $B$ is still a Brownian
motion: a simple process for $(\mathcal{F}_t)$ is also simple for the larger filtration.

(sec-ito-locally-square-integrable)=
## Locally square-integrable integrands

For a process $H$ and a stopping time $\tau$ let $H1_{[0,\tau]}$ be the process
$(s,\omega)\mapsto H_s(\omega)\,1_{\{s\leq\tau(\omega)\}}$. The indicator function is adapted, and its paths are continuous from the
left. So $H1_{[0,\tau]}$ is progressive if $H$ is.

:::{prf:theorem} The integral of locally square-integrable processes
:label: thm-ito-integral-of-locally-square-integrable-processes

Let $H\in\mathcal{L}^2_{\mathrm{loc}}$.

1. There are localising sequences $(\tau_n)$ with $H1_{[0,\tau_n]}\in\mathcal{L}^2$ for every $n$. If $\int_0^tH_s^2\,ds<\infty$ for all
   $t$ and all $\omega$, then the times $\tau_n=\inf\{t:\int_0^tH_s^2\,ds\geq n\}$ are such a sequence.
1. There is a continuous local martingale $H\cdot B$ with $(H\cdot B)_0=0$ such that

   $$
   (H\cdot B)^\tau=(H1_{[0,\tau]})\cdot B
   $$

   for every stopping time $\tau$ with $H1_{[0,\tau]}\in\mathcal{L}^2$. Up to indistinguishability it is the only continuous process for
   which this holds for the members of one sequence as in (1). For $H\in\mathcal{L}^2$ it is the integral of
   {prf:ref}`thm-ito-integral-of-square-integrable-processes`.
1. For $H,K\in\mathcal{L}^2_{\mathrm{loc}}$ and $\alpha,\beta\in\mathbb{R}$

   $$
   (\alpha H+\beta K)\cdot B=\alpha\,(H\cdot B)+\beta\,(K\cdot B),\qquad[H\cdot B,K\cdot B]_t=\int_0^tH_sK_s\,ds .
   $$

We call $H\cdot B$ the *Itô integral* of $H$ and write $\int_0^tH_s\,dB_s=(H\cdot B)_t$.
:::

:::{prf:proof}
*Stopping for square-integrable processes.* Let $H\in\mathcal{L}^2$, and let $\tau$ be a stopping time. We show that $X^\tau=Y$ for
$X=H\cdot B$ and $Y=(H1_{[0,\tau]})\cdot B$. By {prf:ref}`thm-ito-integral-of-square-integrable-processes`(3) and
{prf:ref}`prop-rules-for-the-covariation`(3) the values at $t$ of $[X^\tau]=[X]^\tau$, of $[X^\tau,Y]=[X,Y]^\tau$, and of $[Y]$ are all
equal to

$$
\int_0^{\min(t,\tau)}H_s^2\,ds .
$$

So $[X^\tau-Y]=[X^\tau]-2[X^\tau,Y]+[Y]=0$. By {prf:ref}`prop-intervals-of-constancy`(1) the paths of $X^\tau-Y$ are almost surely
constant, and the value at $0$ is $0$.

(1) Let $\Omega_0$ be the event that $\int_0^tH_s^2\,ds<\infty$ for all $t$. We replace $H$ by $0$ outside $\Omega_0$. As the filtration
is complete, $H$ remains progressive. The classes and the integrals in the theorem do not change, because the paths of $H$ change only on
an event of the probability $0$. So let $A_t=\int_0^tH_s^2\,ds<\infty$ everywhere. The process $A$ is continuous, adapted, and
nondecreasing. By {prf:ref}`thm-hitting-times`(2) the times $\tau_n$ are stopping times. They increase to $\infty$, and
$\int_0^\infty H_s^21_{\{s\leq\tau_n\}}\,ds\leq n$.

(2) *Existence.* Let $(\tau_n)$ be a sequence as in (1), and let $I^n=(H1_{[0,\tau_n]})\cdot B$. By the first part of the proof
$(I^m)^{\tau_n}=(H1_{[0,\tau_m]}1_{[0,\tau_n]})\cdot B=I^n$ for $m\geq n$. So outside an event $N$ of the probability $0$ we have
$\tau_n\to\infty$ and $I^m_t=I^n_t$ for all $m\geq n$ and all $t\leq\tau_n$. Let $X_t=I^n_t$ for $t\leq\tau_n$ outside $N$, and let $X=0$
on $N$. This is a continuous process with $X_0=0$. It is adapted, since $X_t=\lim_nI^n_t$ almost surely and the filtration is complete.
We have $X^{\tau_n}=I^n$, which is a martingale, and so $X$ is a continuous local martingale.

Let $\tau$ be a stopping time with $H1_{[0,\tau]}\in\mathcal{L}^2$, and let $Y=(H1_{[0,\tau]})\cdot B$. By the first part, applied to
$I^n$ and to $Y$,

$$
(X^\tau)^{\tau_n}=(I^n)^\tau=(H1_{[0,\tau_n]}1_{[0,\tau]})\cdot B=Y^{\tau_n}.
$$

For $n\to\infty$ we get $X^\tau=Y$. So $H\cdot B=X$ has the property in (2). For $H\in\mathcal{L}^2$ we can take $\tau=\infty$.

*Uniqueness.* If a continuous process $X'$ satisfies $(X')^{\tau_n}=(H1_{[0,\tau_n]})\cdot B=X^{\tau_n}$ for every $n$, then $X'=X$,
because $\tau_n\to\infty$ almost surely.

(3) Let $(\tau_n)$ and $(\sigma_n)$ be sequences as in (1) for $H$ and $K$, and let $\rho_n=\min(\tau_n,\sigma_n)$. These times form a
localising sequence, and $H1_{[0,\rho_n]}$ and $K1_{[0,\rho_n]}$ belong to $\mathcal{L}^2$. By
{prf:ref}`thm-ito-integral-of-square-integrable-processes` the two equalities hold for these processes, and by (2) their integrals are
$(H\cdot B)^{\rho_n}$ and $(K\cdot B)^{\rho_n}$. So the first equality holds for the processes stopped at $\rho_n$. By
{prf:ref}`prop-rules-for-the-covariation`(3)

$$
[H\cdot B,K\cdot B]_{\min(t,\rho_n)}=[(H\cdot B)^{\rho_n},(K\cdot B)^{\rho_n}]_t=\int_0^{\min(t,\rho_n)}H_sK_s\,ds .
$$

For $n\to\infty$ we get both equalities.
:::

Every adapted process with continuous paths belongs to $\mathcal{L}^2_{\mathrm{loc}}$, since its paths are bounded on bounded intervals.
For example $e^{B_s^2}$ is such a process, but it is not in $\mathcal{L}^2$, because $\mathbb{E}(e^{2B_s^2})=\infty$ for $s\geq1/4$.

:::{prf:proposition} Stopping, locality, and factors
:label: prop-rules-for-the-ito-integral

Let $H\in\mathcal{L}^2_{\mathrm{loc}}$.

1. $(H\cdot B)^\tau=(H1_{[0,\tau]})\cdot B$ for every stopping time $\tau$. In particular, if $H_s(\omega)=0$ for almost all $(s,\omega)$
   with $s\leq\tau(\omega)$, then almost surely $(H\cdot B)_t=0$ for all $t\leq\tau$.
1. Let $K\in\mathcal{L}^2_{\mathrm{loc}}$ and $T\geq0$. For almost all $\omega$ the following holds: if $H_s(\omega)=K_s(\omega)$ for
   almost all $s\in[0,T]$, then the paths of $H\cdot B$ and $K\cdot B$ at $\omega$ agree on $[0,T]$.
1. Let $s\geq0$, and let $\xi$ be a real random variable that is measurable with respect to $\mathcal{F}_s$. The process
   $\xi1_{(s,\infty)}H$ belongs to $\mathcal{L}^2_{\mathrm{loc}}$, and almost surely for all $t\geq s$

   $$
   \int_0^t\xi\,1_{(s,\infty)}(r)\,H_r\,dB_r=\xi\int_s^tH_r\,dB_r .
   $$
1. $H\cdot B$ is a martingale with finite second moments if and only if $H\in\mathcal{L}^2$.
:::

:::{prf:proof}
Let $(\tau_n)$ be a localising sequence with $H1_{[0,\tau_n]}\in\mathcal{L}^2$ for all $n$.

(1) The sequence $(\tau_n)$ serves also for $H1_{[0,\tau]}$. By {prf:ref}`thm-ito-integral-of-locally-square-integrable-processes`(2) for
the stopping times $\min(\tau,\tau_n)$ and $\tau_n$

$$
\bigl((H\cdot B)^\tau\bigr)^{\tau_n}=(H1_{[0,\tau]}1_{[0,\tau_n]})\cdot B=\bigl((H1_{[0,\tau]})\cdot B\bigr)^{\tau_n},
$$

and $\tau_n\to\infty$ almost surely. The second sentence follows, because the integral of a process that is $0$ almost everywhere is $0$:
its quadratic variation is $0$ by {prf:ref}`thm-ito-integral-of-locally-square-integrable-processes`(3), and we can apply
{prf:ref}`prop-intervals-of-constancy`(1).

(2) Let $L=H-K$. By {prf:ref}`thm-ito-integral-of-locally-square-integrable-processes`(3) $L\cdot B=H\cdot B-K\cdot B$ and
$[L\cdot B]_T=\int_0^TL_s^2\,ds$. If $H_s(\omega)=K_s(\omega)$ for almost all $s\in[0,T]$, then this is $0$ at $\omega$. By
{prf:ref}`prop-intervals-of-constancy`(1), for almost all such $\omega$, the path of $L\cdot B$ is constant on $[0,T]$, and it begins at
$0$.

(3) The process $\xi1_{(s,\infty)}$ is adapted, and its paths are continuous from the left. So $\xi1_{(s,\infty)}H$ is progressive, and
its paths are square-integrable on bounded intervals if those of $H$ are. First let $|\xi|\leq c$ with a constant $c$. If $H$ is simple,
we may assume that $s$ is one of the points of its representation, or that $s$ is larger than all of them. Then $\xi1_{(s,\infty)}H$ is
the simple process with the factors $\xi\xi_k$ for the intervals in $[s,\infty)$, and the equality is clear. Let $H\in\mathcal{L}^2$, and
let $H^n$ be simple processes as in {prf:ref}`lem-approximation-by-simple-processes`(1). For every $T$

$$
\mathbb{E}\int_0^T\bigl(\xi1_{(s,\infty)}(r)(H^n_r-H_r)\bigr)^2\,dr\leq c^2\,\mathbb{E}\int_0^T(H^n_r-H_r)^2\,dr\to0 .
$$

So for every $t\geq s$ both sides of the equality for $H^n$ converge in $L^2(P)$ to those for $H$. Hence the equality holds almost surely
for every $t\geq s$, and since both sides are continuous in $t$, it holds almost surely for all $t\geq s$.

In the general case the equality holds for $\xi1_{\{|\xi|\leq n\}}$ and $H1_{[0,\tau_n]}$ in place of $\xi$ and $H$. Let $T\geq s$. On
the event $\{|\xi|\leq n,\ \tau_n\geq T\}$ these are $\xi$ and $H$ on the interval $[0,T]$, and by (2) the integrals over the intervals
in $[0,T]$ are almost surely those for $\xi$ and $H$. The union of these events over $n$ has the probability $1$, and $T$ is arbitrary.

(4) This is {prf:ref}`thm-square-integrable-martingales-and-quadratic-variation`(1), since $[H\cdot B]_t=\int_0^tH_s^2\,ds$.
:::

:::{prf:proposition} Covariations of the integral
:label: prop-covariations-of-the-ito-integral

Let $H\in\mathcal{L}^2_{\mathrm{loc}}$, and let $N$ be a continuous local martingale. Almost surely, for all $t\geq0$,

$$
\int_0^t|H_s|\,|d[B,N]|_s<\infty\qquad\text{and}\qquad[H\cdot B,N]_t=\int_0^tH_s\,d[B,N]_s .
$$

Let $X$ be a continuous local martingale with $X_0=0$ such that $[X,N]_t=\int_0^tH_s\,d[B,N]_s$ for every continuous local martingale
$N$. Then $X=H\cdot B$.
:::

:::{prf:proof}
For all $G\in\mathcal{L}^2_{\mathrm{loc}}$ the Kunita–Watanabe inequality ({prf:ref}`thm-kunita-watanabe-inequality`) with $[B]_s=s$
gives almost surely for all $t$

$$
\Bigl(\int_0^t|G_s|\,|d[B,N]|_s\Bigr)^2\leq[N]_t\int_0^tG_s^2\,ds<\infty .\tag{$*$}
$$

*Simple processes.* Both sides of the equality are linear in $H$. So let $H=\xi1_{(a,b]}$ with $0\leq a<b$, where $\xi$ is measurable
with respect to $\mathcal{F}_a$. Let $\pi$ be a partition of $[0,\infty)$ that contains $a$ and $b$. Over an interval of $\pi$ in $[a,b]$
the increments of $H\cdot B$ are those of $B$ multiplied by $\xi$, and over the other intervals they are $0$. So

$$
Q^\pi_t(H\cdot B,N)=\xi\bigl(Q^\pi_{\min(b,t)}(B,N)-Q^\pi_{\min(a,t)}(B,N)\bigr).
$$

By {prf:ref}`thm-covariation-as-limit-of-sums` the limit for $|\pi|\to0$ is
$[H\cdot B,N]_t=\xi([B,N]_{\min(b,t)}-[B,N]_{\min(a,t)})=\int_0^tH_s\,d[B,N]_s$.

*General processes.* Let $H^n$ be simple processes as in {prf:ref}`lem-approximation-by-simple-processes`(2), and let $t\geq0$. By
{prf:ref}`prop-rules-for-the-covariation`(4) and {prf:ref}`thm-ito-integral-of-locally-square-integrable-processes`(3)

$$
\bigl([H^n\cdot B,N]_t-[H\cdot B,N]_t\bigr)^2\leq[N]_t\int_0^t(H^n_s-H_s)^2\,ds ,
$$

and by $(*)$ the same bound holds for the square of $\int_0^t(H^n_s-H_s)\,d[B,N]_s$. The bound tends to $0$ in probability. So the
equality holds almost surely for every $t$. Both sides are continuous in $t$, and so it holds almost surely for all $t$.

*Uniqueness.* Let $Z=X-H\cdot B$. Then $[Z,N]=0$ for every continuous local martingale $N$, and in particular $[Z]=[Z,Z]=0$. By
{prf:ref}`prop-intervals-of-constancy`(1) almost all paths of $Z$ are constant, and $Z_0=0$.
:::

:::{prf:proposition} Limits of integrals and of sums
:label: prop-limits-of-ito-integrals

Let $H,H^1,H^2,\dots\in\mathcal{L}^2_{\mathrm{loc}}$ and $t\geq0$.

1. For all $\delta,\varepsilon>0$

   $$
   P\Bigl(\sup_{s\leq t}\Bigl|\int_0^sH_r\,dB_r\Bigr|\geq\delta\Bigr)\leq\frac\varepsilon{\delta^2}+P\Bigl(\int_0^tH_r^2\,dr\geq\varepsilon\Bigr).
   $$
1. $\sup_{s\leq t}|(H^n\cdot B)_s-(H\cdot B)_s|\to0$ in probability if and only if $\int_0^t(H^n_s-H_s)^2\,ds\to0$ in probability.
1. Let $G$ be an adapted process whose paths are continuous from the left and bounded on bounded intervals, for example a continuous
   adapted process. Then $G\in\mathcal{L}^2_{\mathrm{loc}}$. For partitions $\pi=(t_i)_{i\geq0}$ of $[0,\infty)$ with $|\pi|\to0$, that
   is, along every sequence of partitions whose mesh tends to $0$,

   $$
   \sum_{i=1}^\infty G_{t_{i-1}}\bigl(B_{\min(t_i,t)}-B_{\min(t_{i-1},t)}\bigr)\to\int_0^tG_s\,dB_s
   $$

   uniformly on compact intervals in probability.
1. If $G$ is a continuous semimartingale, then, in the same sense,

   $$
   \sum_{i=1}^\infty G_{\min(t_i,t)}\bigl(B_{\min(t_i,t)}-B_{\min(t_{i-1},t)}\bigr)\to\int_0^tG_s\,dB_s+[G,B]_t .
   $$
:::

:::{prf:proof}
(1) and (2) follow from {prf:ref}`prop-size-of-a-local-martingale-and-quadratic-variation` for the continuous local martingales
$H\cdot B$ and $H^n\cdot B-H\cdot B$, whose quadratic variations at the time $t$ are $\int_0^tH_s^2\,ds$ and $\int_0^t(H^n_s-H_s)^2\,ds$.

(3) The process $G$ is progressive by {prf:ref}`prop-adapted-progressive-predictable`, and so it belongs to
$\mathcal{L}^2_{\mathrm{loc}}$. For a partition $\pi$ let

$$
G^\pi=\sum_{i=1}^\infty G_{t_{i-1}}1_{(t_{i-1},t_i]} .
$$

This process is also adapted, with paths that are continuous from the left and bounded on bounded intervals. On $[0,T]$ it is equal to a
finite sum. So by the linearity and by {prf:ref}`prop-rules-for-the-ito-integral`(2) and (3), with the constant process $1$ in place of
$H$, its integral is the sum in (3). Let $0<s\leq t$, and let $t_{i-1}<s\leq t_i$. Then $0<s-t_{i-1}\leq|\pi|$, and so
$G^\pi_s=G_{t_{i-1}}\to G_s$ for $|\pi|\to0$, because the paths are continuous from the left. By dominated convergence
$\int_0^t(G^\pi_s-G_s)^2\,ds\to0$ for every $\omega$. Now (2) gives the assertion.

(4) In every term that is not $0$ we have $\min(t_{i-1},t)=t_{i-1}$. So the sum in (4) minus the sum in (3) is $Q^\pi_t(G,B)$, which
converges to $[G,B]$ by {prf:ref}`thm-covariation-as-limit-of-sums`.
:::

For $G=B$ the two limits are $\frac12(B_t^2-t)$ and $\frac12(B_t^2+t)$, as in {prf:ref}`ex-sums-for-the-integral-of-brownian-motion` for
$\theta=0$ and $\theta=1$.

(sec-ito-deterministic)=
## Deterministic integrands

:::{prf:theorem} Integrals of deterministic functions
:label: thm-ito-integral-of-deterministic-functions

Let $h\colon[0,\infty)\to\mathbb{R}$ be a Borel function with $\int_0^Th(s)^2\,ds<\infty$ for every $T\geq0$, and let
$X_t=\int_0^th(s)\,dB_s$.

1. $X$ is a centred Gaussian process with $\operatorname{Cov}(X_s,X_t)=\int_0^{\min(s,t)}h(r)^2\,dr$. For $s\leq t$ the increment
   $X_t-X_s$ is independent of $\mathcal{F}_s$ and has the distribution $N(0,\int_s^th(r)^2\,dr)$. In particular $X$ has independent
   increments.
1. For $T>0$ the map $h\mapsto\int_0^Th(s)\,dB_s$ is a linear isometry from $L^2([0,T])$ onto the closed linear span of the variables
   $B_t$ with $0\leq t\leq T$ in $L^2(P)$.
1. If $h$ is of bounded variation on $[0,T]$, then for almost all $\omega$ the variable $\int_0^Th(s)\,dB_s$ is the Riemann–Stieltjes
   integral of $h$ with respect to the path of $B$, and

   $$
   \int_0^Th(s)\,dB_s=h(T)B_T-\int_0^TB_s\,dh(s).
   $$
:::

:::{prf:proof}
The process $(s,\omega)\mapsto h(s)$ is progressive, and it belongs to $\mathcal{L}^2$. A *step function* is a linear combination of
functions $1_{(a,b]}$ with $0\leq a<b$; it is a simple process with constant factors. The step functions are dense in $L^2([0,T])$: the
continuous functions with compact support in $(0,T)$ are dense ({prf:ref}`thm-density-continuous-functions`), and they are uniform limits
of step functions, because they are uniformly continuous.

(1) Let $N\in\mathbb{N}$, and let $h_n$ be step functions that converge to $h$ in $L^2([0,N])$. For $t\leq N$ the variables
$X^n_t=\int_0^th_n(s)\,dB_s$ converge to $X_t$ in $L^2(P)$ by the isometry. Each $X^n_t$ is a linear combination of values of the centred
Gaussian process $B$. So $(X_t)_{t\leq N}$ is a centred Gaussian process by {prf:ref}`prop-rules-for-gaussian-processes`(3) and (4). This
holds for every $N$, and so $X$ is a centred Gaussian process. Since $X$ is a martingale, the isometry gives for $s\leq t$

$$
\mathbb{E}(X_sX_t)=\mathbb{E}(X_s^2)=\int_0^sh(r)^2\,dr .
$$

Hence $X_t-X_s$ has the distribution $N(0,\int_s^th(r)^2\,dr)$, and $X$ has independent increments by
{prf:ref}`thm-gaussian-processes-with-independent-increments`(2). Let $\mathcal{H}$ be the $\sigma$-algebra that is generated by the
variables $B_{s+u}-B_s$ with $u\geq0$. It is independent of $\mathcal{F}_s$
({prf:ref}`thm-markov-property-of-brownian-motion-in-several-dimensions`(1)). The variables $X^n_t-X^n_s$ are measurable with respect to
$\mathcal{H}$, and so their limit $X_t-X_s$ is equal almost surely to a variable that is measurable with respect to $\mathcal{H}$. So it
is independent of $\mathcal{F}_s$.

(2) The map is a linear isometry by {prf:ref}`thm-ito-integral-of-square-integrable-processes`, and since $L^2([0,T])$ is complete, its
image is closed. The image contains $\int_0^T1_{(0,t]}(s)\,dB_s=B_t$ almost surely for $t\leq T$. The integrals of the step functions are
linear combinations of these variables, and by the density their closure contains the image.

(3) The Riemann–Stieltjes integral of a continuous function with respect to $h$ exists
({prf:ref}`thm-existence-of-the-riemann-stieltjes-integral`). By {prf:ref}`thm-integration-by-parts-for-riemann-stieltjes-integrals`, for
every $\omega$, the function $h$ is Riemann–Stieltjes integrable with respect to the path of $B$ on $[0,T]$, and the integral is
$h(T)B_T-h(0)B_0-\int_0^TB_s\,dh(s)$, where $B_0=0$ almost surely. For $n\geq1$ let $t_k=kT/n$ and

$$
h_n=\sum_{k=1}^nh(t_{k-1})\,1_{(t_{k-1},t_k]} .
$$

For every $\omega$ the sums $\int_0^Th_n(s)\,dB_s=\sum_{k=1}^nh(t_{k-1})(B_{t_k}-B_{t_{k-1}})$ converge to the Riemann–Stieltjes
integral. The function $h$ is the difference of two nondecreasing functions, so it is bounded, and it is differentiable almost everywhere
({prf:ref}`thm-jordan-decomposition-of-functions` and {prf:ref}`thm-derivatives-of-monotone-functions`). Hence $h_n\to h$ almost
everywhere on $[0,T]$, and by dominated convergence $h_n\to h$ in $L^2([0,T])$. So the sums converge to $\int_0^Th(s)\,dB_s$ in $L^2(P)$,
and the two limits are equal almost surely.
:::

:::{prf:example} An integral with a constant value
:label: ex-ito-integral-with-constant-value

There is a process $H\in\mathcal{L}^2_{\mathrm{loc}}$ with

$$
\int_0^1H_s\,dB_s=1\quad\text{almost surely.}
$$

For $m\geq2$ let $h_m(s)=1/(1-s)$ for $0\leq s\leq1-1/m$ and $h_m(s)=0$ for $s>1-1/m$. By {prf:ref}`prop-rules-for-the-ito-integral`(2)
the integrals of $h_m$ and $h_{m+1}$ almost surely agree on $[0,1-1/m]$. So there is a continuous adapted process $(Y_t)_{0\leq t<1}$
such that almost surely $Y_t=\int_0^th_m(s)\,dB_s$ for all $m$ and all $t\leq1-1/m$. By
{prf:ref}`thm-ito-integral-of-deterministic-functions` it is a centred Gaussian process, and for $s\leq t<1$

$$
\operatorname{Cov}(Y_s,Y_t)=\int_0^s\frac{dr}{(1-r)^2}=\frac s{1-s}.
$$

For $t=u/(1+u)$ we have $t/(1-t)=u$. So $W_u=Y_{u/(1+u)}$, for $u\geq0$, is a continuous centred Gaussian process with the covariance
function $\min(u,v)$, that is, a Brownian motion. Almost surely $W$ takes the value $1$ ({prf:ref}`thm-reflection-principle`(3)). Hence
the time

$$
\tau=\inf\{t\in[0,1):Y_t=1\}
$$

is almost surely smaller than $1$; where the set is empty, we let $\tau=1$. It is a stopping time, because for $t<1$ the events
$\{\tau\leq t\}$ and $\{\max_{s\leq t}Y_s\geq1\}$ differ only by a null set, and the filtration is complete. Let $H_s=1/(1-s)$ for
$s\leq\tau$ and $s<1$, and $H_s=0$ for all other $s$. Then

$$
\int_0^\infty H_s^2\,ds=\int_0^\tau\frac{ds}{(1-s)^2}=\frac\tau{1-\tau}<\infty\quad\text{almost surely},
$$

so $H\in\mathcal{L}^2_{\mathrm{loc}}$. On $[0,1-1/m]$ the process $H$ is equal to $h_m1_{[0,\tau]}$. By
{prf:ref}`prop-rules-for-the-ito-integral`(1) and (2) almost surely $\int_0^tH_s\,dB_s=Y_{\min(t,\tau)}$ for all $t<1$. For $t\to1$ we
get $\int_0^1H_s\,dB_s=Y_\tau=1$ almost surely.

The process $H\cdot B$ is a continuous local martingale that begins at $0$, but it is not a martingale, because the mean of its value at
the time $1$ is $1$. So $H\notin\mathcal{L}^2$, and $\mathbb{E}(\tau/(1-\tau))=\infty$.
:::

(sec-ito-several-dimensions)=
## Several dimensions and Itô processes

In this subsection let $B=(B^1,\dots,B^d)$ be a Brownian motion in $\mathbb{R}^d$ with respect to $(\mathcal{F}_t)$ all of whose paths
are continuous. Each coordinate is a real Brownian motion with respect to $(\mathcal{F}_t)$. For a real matrix $A$ let
$|A|=(\sum_{i,j}A_{ij}^2)^{1/2}$, so that $|A|^2$ is the trace of $AA^{\mathsf T}$.

:::{prf:definition} The integral in several dimensions
:label: def-ito-integral-in-several-dimensions

Let $H$ be a progressive process with values in the real $m\times d$-matrices such that almost surely $\int_0^T|H_s|^2\,ds<\infty$ for
every $T\geq0$; that is, all entries $H^{ij}$ belong to $\mathcal{L}^2_{\mathrm{loc}}$. The *Itô integral* $\int_0^tH_s\,dB_s$ is the
process with values in $\mathbb{R}^m$ with the components

$$
\Bigl(\int_0^tH_s\,dB_s\Bigr)^i=\sum_{j=1}^d\int_0^tH^{ij}_s\,dB^j_s\qquad(1\leq i\leq m).
$$
:::

:::{prf:proposition} Covariation and isometry in several dimensions
:label: prop-covariation-of-ito-integrals-in-several-dimensions

Let $H$ and $K$ be processes as in {prf:ref}`def-ito-integral-in-several-dimensions`, and let $X_t=\int_0^tH_s\,dB_s$ and
$Y_t=\int_0^tK_s\,dB_s$.

1. The components of $X$ and $Y$ are continuous local martingales, and for $1\leq i,k\leq m$

   $$
   [X^i,Y^k]_t=\int_0^t\bigl(H_sK_s^{\mathsf T}\bigr)_{ik}\,ds .
   $$

   In particular the covariation matrix of $X$ is $[X]_t=\int_0^tH_sH_s^{\mathsf T}\,ds$. The integrals with respect to two different
   coordinates of $B$ are orthogonal.
1. Let all entries of $H$ and $K$ belong to $\mathcal{L}^2$. Then the components of $X$ and $Y$ are martingales with finite second
   moments, and for $t\geq0$

   $$
   \begin{aligned}
   \mathbb{E}(X_t)&=0,\\
   \mathbb{E}\bigl(X_tY_t^{\mathsf T}\bigr)&=\mathbb{E}\int_0^tH_sK_s^{\mathsf T}\,ds,\\
   \mathbb{E}\bigl(|X_t|^2\bigr)&=\mathbb{E}\int_0^t|H_s|^2\,ds .
   \end{aligned}
   $$
:::

:::{prf:proof}
(1) Sums of continuous local martingales are continuous local martingales. Let $U,V\in\mathcal{L}^2_{\mathrm{loc}}$. For $j=l$ we have
$[U\cdot B^j,V\cdot B^l]_t=\int_0^tU_sV_s\,ds$ by {prf:ref}`thm-ito-integral-of-locally-square-integrable-processes`. For $j\neq l$ we
have $[B^j,B^l]=0$ ({prf:ref}`prop-martingales-of-brownian-motion-in-several-dimensions`(2)).
{prf:ref}`prop-covariations-of-the-ito-integral` for $B^l$ and the local martingale $B^j$ gives
$[V\cdot B^l,B^j]_t=\int_0^tV_s\,d[B^l,B^j]_s=0$, and the same proposition for $B^j$ and the local martingale $V\cdot B^l$ gives

$$
[U\cdot B^j,V\cdot B^l]_t=\int_0^tU_s\,d[B^j,V\cdot B^l]_s=0 .
$$

Since the covariation is bilinear, $[X^i,Y^k]_t=\sum_{j=1}^d\int_0^tH^{ij}_sK^{kj}_s\,ds$.

(2) By {prf:ref}`thm-ito-integral-of-square-integrable-processes` the components are sums of martingales with finite second moments and
with the value $0$ at $0$. So $Z=X^i\pm Y^k$ is such a martingale, and $\mathbb{E}(Z_t^2)=\mathbb{E}([Z]_t)$ by
{prf:ref}`thm-square-integrable-martingales-and-quadratic-variation`(1). We subtract the two equalities for the two signs and divide by
$4$: $\mathbb{E}(X^i_tY^k_t)=\mathbb{E}([X^i,Y^k]_t)$. With (1) this is the second equality, and the third is the sum of its diagonal
entries for $K=H$.
:::

:::{prf:definition} Itô process
:label: def-ito-process

An *Itô process* in $\mathbb{R}^m$ with respect to $B$ is a process of the form

$$
X_t=X_0+\int_0^tb_s\,ds+\int_0^t\sigma_s\,dB_s\qquad(t\geq0)
$$

with the following data: a random variable $X_0$ with values in $\mathbb{R}^m$ that is measurable with respect to $\mathcal{F}_0$; a
progressive process $b$ with values in $\mathbb{R}^m$, the *drift coefficient*, such that almost surely $\int_0^T|b_s|\,ds<\infty$ for
every $T$; and a progressive process $\sigma$ with values in the real $m\times d$-matrices, the *diffusion coefficient*, such that almost
surely $\int_0^T|\sigma_s|^2\,ds<\infty$ for every $T$. The abbreviation $dX_t=b_t\,dt+\sigma_t\,dB_t$ is used for this equality.
:::

For example $d(B_t^2)=dt+2B_t\,dB_t$ for a real Brownian motion, by the formula for $\int_0^tB_s\,dB_s$ above.

:::{prf:proposition} Coefficients of an Itô process
:label: prop-coefficients-of-an-ito-process

Let $X$ be an Itô process in $\mathbb{R}^m$ with the coefficients $b$ and $\sigma$.

1. $X$ is a continuous semimartingale in $\mathbb{R}^m$ with the covariation matrix $[X]_t=\int_0^t\sigma_s\sigma_s^{\mathsf T}\,ds$.
1. Let $X$ also be an Itô process with the coefficients $b'$ and $\sigma'$ and the initial value $X'_0$, with respect to the same
   Brownian motion $B$. Then $X_0=X'_0$ almost surely, and $b_s(\omega)=b'_s(\omega)$ and $\sigma_s(\omega)=\sigma'_s(\omega)$ for almost
   all $(s,\omega)$.
1. The components of $X$ are local martingales if and only if $b_s(\omega)=0$ for almost all $(s,\omega)$.
:::

:::{prf:proof}
(1) The components of $X_0+\int_0^t\sigma_s\,dB_s$ are continuous local martingales, and those of $\int_0^tb_s\,ds$ are continuous
adapted processes of finite variation with the value $0$ at $0$. The covariation matrix is that of the local martingale part, and
{prf:ref}`prop-covariation-of-ito-integrals-in-several-dimensions`(1) gives it.

(2) At the time $0$ we get $X_0=X'_0$ almost surely. Let $M_t=\int_0^t(\sigma_s-\sigma'_s)\,dB_s$. Then

$$
M_t=\int_0^t(b'_s-b_s)\,ds ,
$$

and so the components of $M$ are continuous local martingales whose paths are almost surely of bounded variation on bounded intervals. By
{prf:ref}`thm-continuous-local-martingales-of-finite-variation` $M=0$. Therefore almost surely, for every $t$,

$$
0=\sum_{i=1}^m[M^i]_t=\int_0^t|\sigma_s-\sigma'_s|^2\,ds ,
$$

and so $\sigma=\sigma'$ for almost all $(s,\omega)$ by Tonelli's theorem. Moreover, almost surely $\int_0^t(b'_s-b_s)\,ds=0$ for every
$t$. By {prf:ref}`thm-derivatives-of-indefinite-integrals` $b_s=b'_s$ for almost all $s$, for almost all $\omega$, and again Tonelli's
theorem gives the assertion.

(3) If $b=0$ almost everywhere, then $X_t=X_0+\int_0^t\sigma_s\,dB_s$ up to indistinguishability. Conversely, let the components of $X$
be local martingales. Then those of $X_t-X_0-\int_0^t\sigma_s\,dB_s=\int_0^tb_s\,ds$ are continuous local martingales of finite
variation, and so they are $0$. As in (2) we get $b=0$ almost everywhere.
:::

% history

The integral of a fixed function with respect to the path of a Brownian motion is older than that of a random function. In the notes to
his book Doob says that such integrals were first discussed by Wiener in 1923, in an indirect form (p. 635 of {cite}`Doob1953`). In that
paper Wiener considers the numbers $\int_0^1K_i(x)f(x)\,dx$ for the paths $f$ and square-integrable functions $K_1,\dots,K_n$. By
integration by parts they are the integrals of the functions $\int_x^1K_i(u)\,du$ with respect to $f$, and he shows that they are
distributed like independent normal variables with the same variance if these functions are orthonormal (§11, pp. 168–170 of
{cite}`Wiener1923Differential`). Paley, Wiener, and Zygmund defined the integral in 1933: for functions of bounded variation by
integration by parts, and for square-integrable functions by means of series of orthogonal functions, and they showed that the integrals
have normal distributions (pp. 651–654 of {cite}`PaleyWienerZygmund1933`).

Itô's note of 1944 introduces the integral of random functions (pp. 519–524 of {cite}`Ito1944Integral`). It says that the case of fixed
functions was treated before by Paley and Wiener. There is no filtration in it; instead the values of the integrand and of the Brownian
motion up to a time are required to be independent of the later increments. The note contains the integrals of step functions, the
isometry, an inequality for the maximum, the extension by continuity, and the extension to functions that agree with square-integrable
ones outside events of small probability, and it proves that bounded functions, and functions whose paths have no discontinuities other
than jumps, can be integrated. At the end a formula for $\int_0^tF'(B_s)\,dB_s$ is stated, as a property that distinguishes this integral
from the ordinary one.

Doob connected the integral with martingales in 1953. He replaced the Brownian motion by a martingale whose increments have conditional
variances that do not depend on chance, he proved that the integral is a martingale in its upper limit, and he computed the integral of a
Brownian motion with respect to itself (pp. 436–451 of {cite}`Doob1953`). Courrège gave a theory for square-integrable martingales in
1963 (pp. 7-02–7-15 of {cite}`Courrege1963`). Meyer's lectures of 1967 characterise the integral by its covariations with all other
martingales, a form that he attributes to Motoo and Watanabe (Theorem 4, p. 79 of {cite}`Meyer1967`); Doléans-Dade and Meyer extended
this to local martingales in 1970 (pp. 88 and 99 of {cite}`DoleansDadeMeyer1970`), and Kallenberg takes the property as the definition
(Theorem 18.11, pp. 403–404 of {cite}`Kallenberg2021`).

The construction above for progressive integrands, with averages over short intervals of the past, is that of Karatzas and Shreve (Lemma
3.2.4, pp. 132–134 of {cite}`KaratzasShreve1991`), and Pascucci uses the same averages (pp. 181–183 of {cite}`Pascucci2024`). In the sums
for the integral of a Brownian motion with respect to itself Karatzas and Shreve take weighted means of the values at the two ends of
each interval. They point out how the limit depends on the weights, and that equal weights lead to the integral of Fisk and Stratonovich
(p. 148 of {cite}`KaratzasShreve1991`). The books assume that the filtration is also right continuous, which the proofs above do not
need.

% formalisation-note

The formalisation links on this page point to Tau Ceti. There the Itô integral with respect to a real Brownian motion is built, by the
Tau Ceti contributors, in the folder `TauCeti/Probability/BrownianMotion/Integral`, from the integrals of simple processes to the
integral of predictable and progressive processes whose paths are square-integrable on bounded intervals, with its isometry, its
behaviour under stopping, the convergence of the sums, and the integral of deterministic functions. The covariation with other local
martingales, integrals of matrix-valued processes, and Itô processes were not found in Mathlib or in Tau Ceti at these commits, and
Mathlib contains no stochastic integral.
