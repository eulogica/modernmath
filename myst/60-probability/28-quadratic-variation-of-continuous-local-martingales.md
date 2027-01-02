(sec-quadratic-variation-of-continuous-local-martingales)=
# Quadratic variation of continuous local martingales

The quadratic variation of a process with continuous paths is the limit of the sums of the squares of its increments over finer and finer
partitions of an interval of time. For a continuously differentiable function this limit is zero, but for a continuous martingale it is a
nondecreasing process, which is not zero unless the martingale is constant. It measures how much the martingale has moved: the square of the
martingale minus its quadratic variation is a local martingale, and it is a martingale if the second moments are finite. For a Brownian
motion the quadratic variation at the time $t$ is $t$.

This page contains, as its main results, the existence and the uniqueness of the quadratic variation
({prf:ref}`thm-existence-of-the-quadratic-variation`); the theorem that the covariation of two continuous semimartingales is the limit of
the sums of the products of their increments ({prf:ref}`thm-covariation-as-limit-of-sums`); the description of the martingales with
finite second moments by means of the quadratic variation ({prf:ref}`thm-square-integrable-martingales-and-quadratic-variation`); and the
Kunita–Watanabe inequality ({prf:ref}`thm-kunita-watanabe-inequality`).

It also contains the sums for bounded martingales ({prf:ref}`def-sums-of-products-of-increments` and
{prf:ref}`lem-sums-of-squares-of-bounded-martingales`); the definition of the covariation and its rules ({prf:ref}`def-covariation` and
{prf:ref}`prop-rules-for-the-covariation`); the comparison of the size of a continuous local martingale with its quadratic variation, and
the intervals on which it is constant ({prf:ref}`prop-size-of-a-local-martingale-and-quadratic-variation` and
{prf:ref}`prop-intervals-of-constancy`); the covariation matrix ({prf:ref}`def-covariation-matrix` and
{prf:ref}`prop-covariation-matrix`); independent local martingales ({prf:ref}`prop-covariation-of-independent-local-martingales`); and
examples with Brownian motions ({prf:ref}`ex-covariation-of-brownian-motions`).

**Conventions.** The index set of all filtrations and processes is $[0,\infty)$, and all processes are real if nothing else is said. We
fix a probability space $(\Omega,\mathcal{F},P)$ with a filtration $(\mathcal{F}_t)_{t\geq0}$ that is *complete*
({prf:ref}`def-filtration`): all subsets of events of the probability $0$ belong to $\mathcal{F}_0$. It need not be right continuous. A
process is *continuous* if all its paths are. Continuous local martingales, localising sequences, processes of finite variation, and
continuous semimartingales are those of [](#sec-local-martingales), uniform convergence on compact intervals in probability is that of
{prf:ref}`def-uniform-convergence-on-compacts-in-probability`, and $X^\tau$ is the process $X$ stopped at $\tau$. For a real function $x$
on $[0,\infty)$ and $t,\delta\geq0$ let

$$
w_t(x;\delta)=\sup\{|x(r)-x(s)|:r,s\in[0,t],\ |r-s|\leq\delta\}.
$$

If $x$ is continuous, then $w_t(x;\delta)\to0$ for $\delta\to0$ ({prf:ref}`thm-heine-cantor`).

(sec-qv-sums)=
## Sums of squares of increments

:::{prf:definition} Sums of products of increments
:label: def-sums-of-products-of-increments

A *partition* of $[0,\infty)$ is a sequence $\pi=(t_i)_{i\geq0}$ with $0=t_0<t_1<t_2<\cdots$ and $t_i\to\infty$. Its *mesh* is
$|\pi|=\sup_i(t_i-t_{i-1})$. For continuous processes $X$ and $Y$ and $t\geq0$ let

$$
Q^\pi_t(X,Y)=\sum_{i=1}^\infty\bigl(X_{\min(t_i,t)}-X_{\min(t_{i-1},t)}\bigr)\bigl(Y_{\min(t_i,t)}-Y_{\min(t_{i-1},t)}\bigr),
$$

and let $Q^\pi_t(X)=Q^\pi_t(X,X)$.
:::

For every $t$ only finitely many terms are different from $0$. The process $Q^\pi(X,Y)$ is continuous, and it is adapted if $X$ and $Y$
are adapted. It is symmetric and bilinear in $X$ and $Y$. For a stopping time $\tau$ we have $Q^\pi(X^\tau)=Q^\pi(X)^\tau$, because
$X^\tau_{\min(t_i,t)}=X_{\min(t_i,\min(\tau,t))}$. If $t_{i-1}\leq s\leq t_i$ and $s\leq t$, then $Q^\pi_s(X)$ is the sum of the squares
of the increments of $X$ over $[t_0,t_1],\dots,[t_{i-2},t_{i-1}]$ and of $(X_s-X_{t_{i-1}})^2$. Therefore

$$
Q^\pi_s(X)\leq Q^\pi_t(X)+w_t(X;|\pi|)^2\qquad\text{for }0\leq s\leq t,
$$

where $w_t(X;\delta)$ belongs to the path of $X$.

:::{prf:lemma} Sums of squares of bounded martingales
:label: lem-sums-of-squares-of-bounded-martingales

Let $M$ be a continuous martingale with $M_0=0$ and $|M_t|\leq K$ for all $t$, where $K$ is a constant. Let $\pi=(t_i)$ and $\sigma$ be
partitions of $[0,\infty)$, and let $t\geq0$.

1. The process $M^2-Q^\pi(M)$ is a continuous martingale, and

   $$
   M_t^2-Q^\pi_t(M)=2\sum_{i=1}^\infty M_{t_{i-1}}\bigl(M_{\min(t_i,t)}-M_{\min(t_{i-1},t)}\bigr).
   $$
1. $\mathbb{E}(Q^\pi_t(M))\leq K^2$ and $\mathbb{E}(Q^\pi_t(M)^2)\leq6K^4$.
1. Let $\delta=\max(|\pi|,|\sigma|)$. Then

   $$
   \mathbb{E}\bigl((Q^\pi_t(M)-Q^\sigma_t(M))^2\bigr)\leq10K^2\,\bigl(\mathbb{E}(w_t(M;\delta)^4)\bigr)^{1/2}.
   $$
:::

:::{prf:proof}
Let $D_i=M_{\min(t_i,t)}-M_{\min(t_{i-1},t)}$.

(1) We have

$$
M_{\min(t_i,t)}^2-M_{\min(t_{i-1},t)}^2=D_i^2+2M_{\min(t_{i-1},t)}D_i=D_i^2+2M_{t_{i-1}}D_i,
$$

because $D_i=0$ for $t\leq t_{i-1}$. The sum over $i$ is the formula. For every $i$ the process
$t\mapsto M_{t_{i-1}}(M_{\min(t_i,t)}-M_{\min(t_{i-1},t)})$ is $0$ for $t\leq t_{i-1}$, and for $t\geq t_{i-1}$ it is the product of a martingale with
a bounded variable that is measurable with respect to $\mathcal{F}_{t_{i-1}}$. So it is a martingale ({prf:ref}`thm-pull-out-property`). On
every bounded interval of time the sum is finite.

(2) By (1) we have $\mathbb{E}(Q^\pi_t(M))=\mathbb{E}(M_t^2)\leq K^2$. Let $s_i=\min(t_i,t)$. Then

$$
Q^\pi_t(M)^2=\sum_iD_i^4+2\sum_iD_i^2\bigl(Q^\pi_t(M)-Q^\pi_{s_i}(M)\bigr).
$$

Since $M^2-Q^\pi(M)$ is a martingale,
$\mathbb{E}(Q^\pi_t(M)-Q^\pi_{s_i}(M)\mid\mathcal{F}_{s_i})=\mathbb{E}(M_t^2-M_{s_i}^2\mid\mathcal{F}_{s_i})\leq K^2$. Moreover
$D_i^4\leq4K^2D_i^2$. Since $D_i^2$ is measurable with respect to $\mathcal{F}_{s_i}$, {prf:ref}`thm-pull-out-property` and
{prf:ref}`prop-rules-for-conditional-expectations`(1) give $\mathbb{E}(Q^\pi_t(M)^2)\leq(4K^2+2K^2)\,\mathbb{E}\sum_iD_i^2\leq6K^4$.

(3) Let $(s_j)_{j\geq0}$ be the partition that consists of the points of $\pi$ and of $\sigma$. For $j\geq1$ let $a_j$ be the greatest
point of $\pi$ with $a_j\leq s_{j-1}$, and let $b_j$ be the greatest point of $\sigma$ with $b_j\leq s_{j-1}$. The interval
$[s_{j-1},s_j]$ lies in the interval of $\pi$ that begins at $a_j$, and in the interval of $\sigma$ that begins at $b_j$. So the formula
in (1) can be written with the increments $D'_j=M_{\min(s_j,t)}-M_{\min(s_{j-1},t)}$, and

$$
Q^\sigma_t(M)-Q^\pi_t(M)=2\sum_{j\geq1}(M_{a_j}-M_{b_j})D'_j.
$$

The factor $M_{a_j}-M_{b_j}$ is bounded and measurable with respect to $\mathcal{F}_{s_{j-1}}$. So the terms are orthogonal in $L^2(P)$.
If $D'_j$ is not $0$, then $s_{j-1}<t$, and $|M_{a_j}-M_{b_j}|\leq w_t(M;\delta)$, because both points are at most $s_{j-1}$ and at a
distance of at most $\delta$ from it. With the partition $\pi'=(s_j)$, the Cauchy–Schwarz inequality, and (2)

$$
\begin{aligned}
\mathbb{E}\bigl((Q^\sigma_t(M)-Q^\pi_t(M))^2\bigr)&=4\,\mathbb{E}\sum_j(M_{a_j}-M_{b_j})^2(D'_j)^2\\
&\leq4\,\mathbb{E}\bigl(w_t(M;\delta)^2Q^{\pi'}_t(M)\bigr)\\
&\leq4\,\bigl(\mathbb{E}(w_t(M;\delta)^4)\bigr)^{1/2}(6K^4)^{1/2},
\end{aligned}
$$

and $4\sqrt6<10$.
:::

(sec-qv-covariation)=
## Quadratic variation and covariation

:::{prf:theorem} Existence and uniqueness of the quadratic variation
:label: thm-existence-of-the-quadratic-variation

Let $M$ be a continuous local martingale.

1. There is a continuous adapted process $[M]$ with $[M]_0=0$ and with nondecreasing paths such that

   $$
   M^2-[M]
   $$

   is a local martingale. If $A$ is a continuous adapted process of finite variation with $A_0=0$ such that $M^2-A$ is a local
   martingale, then $A$ and $[M]$ are indistinguishable.
1. Let $\pi_1,\pi_2,\dots$ be partitions of $[0,\infty)$ with $|\pi_n|\to0$. Then $Q^{\pi_n}(M)$ converges to $[M]$ uniformly on compact
   intervals in probability.
1. $[M-M_0]=[M]$, and $[M^\tau]=[M]^\tau$ for every stopping time $\tau$, up to indistinguishability.
:::

:::{prf:proof}
*Uniqueness.* Let $A$ and $A'$ be processes as in the second sentence of (1). Then $A-A'=(M^2-A')-(M^2-A)$ is a continuous local
martingale of finite variation with the initial value $0$. By {prf:ref}`thm-continuous-local-martingales-of-finite-variation` it is $0$
up to indistinguishability.

*Existence for $M_0=0$.* Let $(\pi_n)$ be a sequence of partitions with $|\pi_n|\to0$, and let $R^n=M^2-Q^{\pi_n}(M)$. Let
$\tau_k=\inf\{t:|M_t|\geq k\}$. By {prf:ref}`prop-reduction-to-bounded-martingales` this is a localising sequence, and $M^{\tau_k}$ is a
martingale with $|M^{\tau_k}|\leq k$. By {prf:ref}`lem-sums-of-squares-of-bounded-martingales`(1) the process
$(R^n)^{\tau_k}=(M^{\tau_k})^2-Q^{\pi_n}(M^{\tau_k})$ is a continuous martingale. So $R^n$ is a continuous local martingale. By
{prf:ref}`thm-lp-inequality-continuous-time` and {prf:ref}`lem-sums-of-squares-of-bounded-martingales`(3)

$$
\mathbb{E}\Bigl(\sup_{s\leq\min(\tau_k,t)}|R^n_s-R^m_s|^2\Bigr)\leq40\,k^2\,
\bigl(\mathbb{E}\bigl(w_t(M^{\tau_k};\max(|\pi_n|,|\pi_m|))^4\bigr)\bigr)^{1/2}.
$$

For $n,m\to\infty$ the right side tends to $0$ by dominated convergence, because the paths are continuous and
$w_t(M^{\tau_k};\delta)\leq2k$. For $\varepsilon>0$

$$
P\Bigl(\sup_{s\leq t}|R^n_s-R^m_s|>\varepsilon\Bigr)\leq P(\tau_k<t)+P\Bigl(\sup_{s\leq\min(\tau_k,t)}|R^n_s-R^m_s|>\varepsilon\Bigr),
$$

and $P(\tau_k<t)\to0$ for $k\to\infty$. So the left side tends to $0$ for $n,m\to\infty$. By
{prf:ref}`prop-limits-of-continuous-local-martingales` there is a continuous local martingale $R$ to which $(R^n)$ converges uniformly on
compact intervals in probability, and for a subsequence almost all paths converge uniformly on compact intervals. Let $A=M^2-R$. This is
a continuous adapted process, and $Q^{\pi_n}(M)=M^2-R^n$ converges to $A$ in the same sense. Since
$Q^{\pi_n}_s(M)\leq Q^{\pi_n}_t(M)+w_t(M;|\pi_n|)^2$ for $s\leq t$, it follows that almost surely $A_0=0$ and $A_s\leq A_t$ for all
$s\leq t$. Let $[M]=A$ outside the exceptional event, and $[M]=0$ on it. The filtration is complete, so $[M]$ is adapted. The process
$M^2-[M]$ is continuous, adapted, and indistinguishable from $R$, so it is a local martingale. This proves (1). By the uniqueness the
limit does not depend on the sequence $(\pi_n)$, up to indistinguishability, and (2) follows.

*The general case.* Let $[M]=[M-M_0]$. We have $Q^\pi(M)=Q^\pi(M-M_0)$, and this gives (2). The process

$$
M^2-[M]=\bigl((M-M_0)^2-[M-M_0]\bigr)+2M_0(M-M_0)+M_0^2
$$

is a local martingale by {prf:ref}`prop-rules-for-local-martingales`(1) and (3). Finally $(M^\tau)^2-[M]^\tau=(M^2-[M])^\tau$ is a local
martingale ({prf:ref}`prop-rules-for-local-martingales`(2)), so $[M^\tau]=[M]^\tau$ by the uniqueness.
:::

:::{prf:definition} Quadratic variation and covariation
:label: def-covariation

1. Let $M$ be a continuous local martingale. The process $[M]$ of {prf:ref}`thm-existence-of-the-quadratic-variation` is the *quadratic
   variation* of $M$.
1. Let $M$ and $N$ be continuous local martingales. Their *covariation* is the process

   $$
   [M,N]=\tfrac14\bigl([M+N]-[M-N]\bigr).
   $$

   The local martingales $M$ and $N$ are *orthogonal* if $[M,N]=0$ up to indistinguishability.
1. Let $X=M+A$ and $Y=N+B$ be continuous semimartingales, where $M$ and $N$ are continuous local martingales and $A$ and $B$ are
   continuous adapted processes of finite variation with $A_0=B_0=0$. The *covariation* of $X$ and $Y$ is $[X,Y]=[M,N]$, and the
   *quadratic variation* of $X$ is $[X]=[M]$.

These processes are determined up to indistinguishability. The notations $\langle M\rangle$ and $\langle M,N\rangle$ are also used.
:::

:::{prf:proposition} Rules for the covariation
:label: prop-rules-for-the-covariation

Let $M$, $N$, and $L$ be continuous local martingales. The following equalities hold up to indistinguishability.

1. $[M,N]$ is a continuous adapted process of finite variation with $[M,N]_0=0$, and $MN-[M,N]$ is a local martingale. If $C$ is another
   process with these properties, then $C=[M,N]$.
1. $[M,M]=[M]$, $[M,N]=[N,M]$, and $[\alpha M+\beta L,N]=\alpha[M,N]+\beta[L,N]$ for $\alpha,\beta\in\mathbb{R}$. If $\xi$ is a random
   variable that is measurable with respect to $\mathcal{F}_0$, then $[M+\xi,N]=[M,N]$ and $[\xi M,N]=\xi[M,N]$.
1. $[M^\tau,N]=[M^\tau,N^\tau]=[M,N]^\tau$ for every stopping time $\tau$.
1. Almost surely, for all $0\leq s\leq t$

   $$
   \bigl([M,N]_t-[M,N]_s\bigr)^2\leq\bigl([M]_t-[M]_s\bigr)\bigl([N]_t-[N]_s\bigr).
   $$

The rules (2), (3), and (4) hold also for continuous semimartingales.
:::

:::{prf:proof}
(1) We have

$$
4MN-4[M,N]=\bigl((M+N)^2-[M+N]\bigr)-\bigl((M-N)^2-[M-N]\bigr),
$$

which is a local martingale. The uniqueness is proved as in {prf:ref}`thm-existence-of-the-quadratic-variation`.

(2) The first three equalities follow from the uniqueness in (1), because linear combinations of local martingales are local martingales.
The processes $(M+\xi)N-[M,N]=(MN-[M,N])+\xi N$ and $\xi MN-\xi[M,N]$ are local martingales by
{prf:ref}`prop-rules-for-local-martingales`, and this gives the last two.

(3) The process $M^\tau N^\tau-[M,N]^\tau=(MN-[M,N])^\tau$ is a local martingale, and so $[M^\tau,N^\tau]=[M,N]^\tau$. We show that
$Z=M^\tau(N-N^\tau)$ is a local martingale; then $[M^\tau,N-N^\tau]=0$ by (1), and the other equality follows from (2). By (2) we can
suppose that $M_0=N_0=0$. The times $\rho_k=\inf\{t:\max(|M_t|,|N_t|)\geq k\}$ form a localising sequence, and $Z^{\rho_k}$ is the
process $Z$ for $M^{\rho_k}$ and $N^{\rho_k}$. So we can suppose that $M$ and $N$ are bounded martingales
({prf:ref}`prop-rules-for-local-martingales`(4) and {prf:ref}`prop-reduction-to-bounded-martingales`). For a bounded stopping time
$\sigma$ let $\kappa=\min(\sigma,\tau)$. Then $Z_\sigma=M_\kappa(N_\sigma-N_\kappa)$. The variable $M_\kappa$ is measurable with respect
to $\mathcal{F}_\kappa$ ({prf:ref}`prop-adapted-progressive-predictable` and {prf:ref}`prop-measurability-of-stopped-processes`), and
$\mathbb{E}(N_\sigma\mid\mathcal{F}_\kappa)=N_\kappa$ ({prf:ref}`thm-optional-sampling-continuous-time`). So
$\mathbb{E}(Z_\sigma)=0=\mathbb{E}(Z_0)$, and $Z$ is a martingale by {prf:ref}`prop-martingales-and-bounded-stopping-times`.

(4) For $\lambda\in\mathbb{R}$ we have $[M+\lambda N]=[M]+2\lambda[M,N]+\lambda^2[N]$ by (2), and this process is nondecreasing. Hence
almost surely for all rational $\lambda$ and all $s\leq t$

$$
\bigl([M]_t-[M]_s\bigr)+2\lambda\bigl([M,N]_t-[M,N]_s\bigr)+\lambda^2\bigl([N]_t-[N]_s\bigr)\geq0.
$$

By continuity this holds for all real $\lambda$, and it implies the inequality.

The covariation of continuous semimartingales is that of their parts that are local martingales. By
{prf:ref}`prop-decomposition-of-continuous-semimartingales` the semimartingales $\alpha X+\beta Y$ and $X^\tau$ have the parts
$\alpha M+\beta N$ and $M^\tau$ if $X$ and $Y$ have the parts $M$ and $N$. For $\xi$ as in (2) the process $\xi A$ is of finite variation
if $A$ is.
:::

:::{prf:theorem} Covariation as a limit of sums
:label: thm-covariation-as-limit-of-sums

Let $X$ and $Y$ be continuous semimartingales, and let $\pi_1,\pi_2,\dots$ be partitions of $[0,\infty)$ with $|\pi_n|\to0$. Then
$Q^{\pi_n}(X,Y)$ converges to $[X,Y]$ uniformly on compact intervals in probability.

In particular, if $X$ and $Y$ are also continuous semimartingales with respect to another complete filtration, then their covariation is
the same for both filtrations, up to indistinguishability.
:::

:::{prf:proof}
Let $X=M+A$ and $Y=N+B$ as in {prf:ref}`def-covariation`(3). We have $Q^\pi(M,N)=\frac14(Q^\pi(M+N)-Q^\pi(M-N))$, so $Q^{\pi_n}(M,N)$
converges to $[M,N]$ by {prf:ref}`thm-existence-of-the-quadratic-variation`(2). Let $Z$ be a continuous process, and let $V_t$ be the
variation of the path of $A$ on $[0,t]$. By {prf:ref}`prop-sums-of-products-of-increments`, applied to the intervals $[0,s]$ with
$s\leq t$,

$$
\sup_{s\leq t}|Q^\pi_s(A,Z)|\leq w_t(Z;|\pi|)\,V_t,
$$

and for $|\pi|\to0$ this tends to $0$ for every path. The same holds with $B$ in the place of $A$. Since
$Q^\pi(X,Y)=Q^\pi(M,N)+Q^\pi(A,N)+Q^\pi(M,B)+Q^\pi(A,B)$, the theorem follows. The sums do not depend on the filtration, and this gives
the last claim.
:::

(sec-qv-square-integrable)=
## Square-integrable martingales

For a continuous local martingale $M$ let $[M]_\infty=\lim_{t\to\infty}[M]_t\in[0,\infty]$.

:::{prf:theorem} Square-integrable martingales and the quadratic variation
:label: thm-square-integrable-martingales-and-quadratic-variation

Let $M$ be a continuous local martingale with $\mathbb{E}(M_0^2)<\infty$.

1. $M$ is a martingale with $\mathbb{E}(M_t^2)<\infty$ for all $t$ if and only if $\mathbb{E}([M]_t)<\infty$ for all $t$. In this case
   $M^2-[M]$ is a martingale, and for $0\leq s\leq t$ almost surely

   $$
   \mathbb{E}\bigl((M_t-M_s)^2\mid\mathcal{F}_s\bigr)=\mathbb{E}\bigl(M_t^2-M_s^2\mid\mathcal{F}_s\bigr)
   =\mathbb{E}\bigl([M]_t-[M]_s\mid\mathcal{F}_s\bigr).
   $$
1. $M$ is a martingale with $\sup_t\mathbb{E}(M_t^2)<\infty$ if and only if $\mathbb{E}([M]_\infty)<\infty$. In this case $M^2-[M]$ is a
   uniformly integrable martingale, and $\mathbb{E}(M_\infty^2)=\mathbb{E}(M_0^2)+\mathbb{E}([M]_\infty)$ for the limit $M_\infty$ of
   $M_t$.
:::

:::{prf:proof}
Let $L=M-M_0$, so that $[L]=[M]$. There is a localising sequence $(\tau_k)$ such that $L^{\tau_k}$ is a bounded martingale and
$(L^2-[M])^{\tau_k}$ is a martingale ({prf:ref}`prop-reduction-to-bounded-martingales` and
{prf:ref}`prop-rules-for-local-martingales`(2)). Hence

$$
\mathbb{E}\bigl(L_{\min(\tau_k,t)}^2\bigr)=\mathbb{E}\bigl([M]_{\min(\tau_k,t)}\bigr)\qquad\text{for all }t\text{ and }k.
$$

Let $S_t=\sup_{s\leq t}|L_s|$.

(1) If $\mathbb{E}([M]_t)<\infty$ for all $t$, then {prf:ref}`thm-lp-inequality-continuous-time` gives
$\mathbb{E}(S_{\min(\tau_k,t)}^2)\leq4\,\mathbb{E}([M]_t)$, and for $k\to\infty$ we get $\mathbb{E}(S_t^2)\leq4\,\mathbb{E}([M]_t)$ by
monotone convergence. By {prf:ref}`prop-dominated-local-martingales` the local martingale $L$ is a martingale, and so is $M$, with
$\mathbb{E}(M_t^2)<\infty$. The local martingale

$$
M^2-[M]=(L^2-[M])+2M_0L+M_0^2
$$

is bounded on $[0,t]$ by the integrable random variable $S_t^2+[M]_t+2|M_0|S_t+M_0^2$, so it is a martingale by the same proposition.
This gives the second equality of the formula, and the first one holds for every martingale with finite second moments. Conversely, let
$M$ be a martingale with $\mathbb{E}(M_t^2)<\infty$ for all $t$. Then $L$ is a martingale of the same kind, and
$\mathbb{E}([M]_{\min(\tau_k,t)})\leq\mathbb{E}(S_t^2)\leq4\,\mathbb{E}(L_t^2)$. For $k\to\infty$ we obtain $\mathbb{E}([M]_t)<\infty$.

(2) If $M$ is a martingale with finite second moments, then $\mathbb{E}(M_t^2)=\mathbb{E}(M_0^2)+\mathbb{E}([M]_t)$ by (1), and
$\mathbb{E}([M]_t)\to\mathbb{E}([M]_\infty)$ for $t\to\infty$. This gives the equivalence. In this case $\mathbb{E}(\sup_tM_t^2)<\infty$,
and $\mathbb{E}(M_\infty^2)=\lim_t\mathbb{E}(M_t^2)$ ({prf:ref}`thm-hilbert-space-of-continuous-martingales`(1)). The martingale
$M^2-[M]$ is dominated by the integrable random variable $\sup_tM_t^2+[M]_\infty$, and so it is uniformly integrable.
:::

:::{prf:proposition} Size of a local martingale and its quadratic variation
:label: prop-size-of-a-local-martingale-and-quadratic-variation

Let $t\geq0$.

1. Let $M$ be a continuous local martingale with $M_0=0$. For all $\delta>0$ and $\varepsilon>0$

   $$
   \begin{aligned}
   P\Bigl(\sup_{s\leq t}|M_s|\geq\delta,\ [M]_t<\varepsilon\Bigr)&\leq\frac\varepsilon{\delta^2},\\
   P\Bigl([M]_t\geq\varepsilon,\ \sup_{s\leq t}|M_s|<\delta\Bigr)&\leq\frac{\delta^2}\varepsilon.
   \end{aligned}
   $$
1. Let $M^1,M^2,\dots$ be continuous local martingales with $M^n_0=0$. Then $\sup_{s\leq t}|M^n_s|\to0$ in probability if and only if
   $[M^n]_t\to0$ in probability.
:::

:::{prf:proof}
(1) Let $\sigma=\inf\{s:[M]_s\geq\varepsilon\}$. This is a stopping time ({prf:ref}`thm-hitting-times`(2)), and
$[M^\sigma]=[M]^\sigma\leq\varepsilon$. By {prf:ref}`thm-square-integrable-martingales-and-quadratic-variation`(1) the process $M^\sigma$
is a martingale with $\mathbb{E}((M^\sigma_t)^2)=\mathbb{E}([M]_{\min(\sigma,t)})\leq\varepsilon$. On the event $\{[M]_t<\varepsilon\}$
we have $\sigma>t$, so $M=M^\sigma$ on $[0,t]$. The first inequality follows from
$P(\sup_{s\leq t}|M^\sigma_s|\geq\delta)\leq\varepsilon/\delta^2$ ({prf:ref}`thm-maximal-inequalities-continuous-time`(2)).

Let $\rho=\inf\{s:|M_s|\geq\delta\}$. Then $M^\rho$ is a local martingale that is bounded by $\delta$, hence a martingale, and
$\mathbb{E}([M]_{\min(\rho,t)})=\mathbb{E}((M^\rho_t)^2)\leq\delta^2$. On the event $\{\sup_{s\leq t}|M_s|<\delta\}$ we have $\rho>t$. So
the probability of the second event is at most $P([M]_{\min(\rho,t)}\geq\varepsilon)\leq\delta^2/\varepsilon$.

(2) By (1) we have $P(\sup_{s\leq t}|M^n_s|\geq\delta)\leq\varepsilon/\delta^2+P([M^n]_t\geq\varepsilon)$ and
$P([M^n]_t\geq\varepsilon)\leq\delta^2/\varepsilon+P(\sup_{s\leq t}|M^n_s|\geq\delta)$. In the first inequality we choose $\varepsilon$
small for a given $\delta$ and then $n$ large, and in the second one $\delta$ small for a given $\varepsilon$ and then $n$ large.
:::

:::{prf:proposition} Intervals of constancy
:label: prop-intervals-of-constancy

1. Let $M$ be a continuous local martingale. Almost surely the following holds for all $0\leq a<b$: the path of $M$ is constant on
   $[a,b]$ if and only if $[M]_a=[M]_b$.
1. Let $X$ be a continuous semimartingale. Almost all paths of $X$ are of bounded variation on every bounded interval if and only if
   $[X]=0$ up to indistinguishability.
:::

:::{prf:proof}
(1) Let a path of $M$ be constant on $[a,b]$. Then $Q^\pi_a(M)=Q^\pi_b(M)$ for every partition $\pi$: if $t_{i-1}\leq a<t_i$, then the
increment of the path over $[t_{i-1},\min(t_i,b)]$ is $M_a-M_{t_{i-1}}$, and the later increments up to the time $b$ are $0$. By
{prf:ref}`thm-existence-of-the-quadratic-variation`(2) and {prf:ref}`prop-limits-of-continuous-local-martingales`(1) there is a sequence
of partitions for which almost all paths of the sums converge to those of $[M]$. So $[M]_a=[M]_b$.

Conversely, let $0\leq q<r$ be rational numbers, and let $N=M-M^q$, where $M^q$ is the process stopped at the time $q$. Then $N_0=0$, and
$[N]=[M]-2[M,M^q]+[M^q]=[M]-[M]^q$ by {prf:ref}`prop-rules-for-the-covariation`. On the event $\{[M]_q=[M]_r\}$ we have $[N]_r=0$. So by
{prf:ref}`prop-size-of-a-local-martingale-and-quadratic-variation`(1)

$$
P\Bigl([M]_q=[M]_r,\ \sup_{q\leq s\leq r}|M_s-M_q|\geq\delta\Bigr)\leq\frac\varepsilon{\delta^2}\qquad\text{for all }\delta,\varepsilon>0,
$$

and this probability is $0$. Hence almost surely, for all rational $q<r$ with $[M]_q=[M]_r$, the path of $M$ is constant on $[q,r]$. If
$[M]_a=[M]_b$ for real $a<b$, then $[M]$ is constant on $[a,b]$, the path of $M$ is constant on all intervals $[q,r]\subseteq[a,b]$ with
rational end points, and by continuity on $[a,b]$.

(2) Let $X=M+A$ as in {prf:ref}`def-covariation`. If $[X]=[M]=0$, then $M=M_0$ by (1), and $X=M_0+A$. Conversely, if the paths of $X$ are
of bounded variation, then so are those of $M=X-A$. So $M$ is constant almost surely by
{prf:ref}`thm-continuous-local-martingales-of-finite-variation`, and $[M]=0$.
:::

(sec-qv-kunita-watanabe)=
## The Kunita–Watanabe inequality

For continuous semimartingales $X$ and $Y$ almost every path of $[X]$ is continuous and nondecreasing, and it defines a measure $d[X]$ on
$[0,\infty)$. The path of $[X,Y]$ is of bounded variation on bounded intervals, and it defines a signed measure on each of them
({prf:ref}`thm-measure-of-a-function-of-bounded-variation`); let $|d[X,Y]|$ be its variation.

:::{prf:theorem} Kunita–Watanabe inequality
:label: thm-kunita-watanabe-inequality

Let $X$ and $Y$ be continuous semimartingales. Almost surely, for all Borel functions $h,k\colon[0,\infty)\to\mathbb{R}$ and all $t\geq0$

$$
\int_0^t|h(s)k(s)|\,|d[X,Y]|_s\leq\Bigl(\int_0^th(s)^2\,d[X]_s\Bigr)^{1/2}\Bigl(\int_0^tk(s)^2\,d[Y]_s\Bigr)^{1/2}.
$$

In particular, if $H$ and $K$ are processes for which the maps $(s,\omega)\mapsto H_s(\omega)$ and $(s,\omega)\mapsto K_s(\omega)$ are
measurable, then

$$
\mathbb{E}\int_0^t|H_sK_s|\,|d[X,Y]|_s\leq\Bigl(\mathbb{E}\int_0^tH_s^2\,d[X]_s\Bigr)^{1/2}
\Bigl(\mathbb{E}\int_0^tK_s^2\,d[Y]_s\Bigr)^{1/2}.
$$
:::

:::{prf:proof}
We consider a path for which the inequality of {prf:ref}`prop-rules-for-the-covariation`(4) holds for all $s\leq r$, and we fix $t$. On
$(0,t]$ let $\mu=d[X]$, $\nu=d[Y]$, and $\rho=\mu+\nu$, and let $\kappa$ be the signed measure of $[X,Y]$. The point $0$ does not
contribute to the integrals, because all three functions are continuous. For every interval $I=(s,r]$

$$
|\kappa(I)|\leq(\mu(I)\nu(I))^{1/2}\leq\rho(I).
$$

So the variation of the function $[X,Y]$ on $[s,r]$ is at most $\rho(I)$, and $|\kappa|\leq\rho$ on all Borel sets. By the Radon–Nikodym
theorem ({prf:ref}`thm-radon-nikodym`), applied to $\mu$, $\nu$, and the positive and the negative part of $\kappa$, there are bounded
Borel functions $a,b\geq0$ and $c$ with $\mu=a\rho$, $\nu=b\rho$, and $\kappa=c\rho$, and then $|\kappa|=|c|\rho$. For every rational
number $\lambda$ the signed measure $\mu+2\lambda\kappa+\lambda^2\nu$ is nonnegative on all intervals $(s,r]$, by the inequality. Hence
it is a measure, and $a+2\lambda c+\lambda^2b\geq0$ almost everywhere with respect to $\rho$. This holds almost everywhere for all
rational $\lambda$ at the same time, so $c^2\leq ab$ almost everywhere. The Cauchy–Schwarz inequality gives

$$
\int|hk|\,|c|\,d\rho\leq\int|h|\sqrt a\,|k|\sqrt b\,d\rho\leq\Bigl(\int h^2a\,d\rho\Bigr)^{1/2}\Bigl(\int k^2b\,d\rho\Bigr)^{1/2}.
$$

For the second inequality we apply the first one to the paths of $H$ and $K$, take the expectation, and use the Cauchy–Schwarz inequality
in $L^2(P)$. The integrals are random variables, for the following reason. Let $G$ be one of the processes $[X]$, $[Y]$, and the
variation of $[X,Y]$ on the intervals $[0,s]$, which is the supremum of the sums over dyadic partitions. We replace $G$ by $0$ on an
event of the probability $0$. Then $G_s$ is a random variable for every $s$, and so the measure $dG$ on $[0,t]$ depends measurably on
$\omega$ on all intervals, and hence on all Borel sets. So it is a kernel, which is s-finite because it is finite on the events
$\{G_t\leq n\}$, and the integrals are measurable by {prf:ref}`lem-integrals-against-a-kernel`(1).
:::

(sec-qv-several-processes)=
## Several processes

:::{prf:definition} Covariation matrix
:label: def-covariation-matrix

Let $X=(X^1,\dots,X^d)$ be a process with values in $\mathbb{R}^d$ whose components are continuous semimartingales; such a process is a
*continuous semimartingale* in $\mathbb{R}^d$. Its *covariation matrix* is the process $[X]=([X^i,X^j])_{i,j=1}^d$ with values in the
symmetric $d\times d$-matrices.
:::

:::{prf:proposition} Properties of the covariation matrix
:label: prop-covariation-matrix

Let $X$ be a continuous semimartingale in $\mathbb{R}^d$.

1. Almost surely $[X]_t-[X]_s$ is positive semidefinite for all $0\leq s\leq t$.
1. For every real $m\times d$-matrix $\alpha$ and every $\beta\in\mathbb{R}^m$ the process $Y=\alpha X+\beta$ is a continuous
   semimartingale in $\mathbb{R}^m$, and $[Y]=\alpha[X]\alpha^T$ up to indistinguishability.
:::

:::{prf:proof}
(2) This is the bilinearity: $[Y^i,Y^j]=\sum_{k,l}\alpha_{ik}\alpha_{jl}[X^k,X^l]$.

(1) For $\lambda\in\mathbb{R}^d$ we have $\lambda^T[X]\lambda=[\lambda\cdot X]$ by (2), and this process is nondecreasing. So almost
surely $\lambda^T([X]_t-[X]_s)\lambda\geq0$ for all $s\leq t$ and all $\lambda\in\mathbb{Q}^d$, and by continuity for all
$\lambda\in\mathbb{R}^d$.
:::

:::{prf:proposition} Covariation of independent local martingales
:label: prop-covariation-of-independent-local-martingales

Let $M$ and $N$ be continuous local martingales with respect to $(\mathcal{F}_t)$. If the processes $M$ and $N$ are independent, then
$[M,N]=0$ up to indistinguishability, and $MN$ is a local martingale.
:::

:::{prf:proof}
Let $k\geq1$, let $\sigma=\inf\{t:|M_t-M_0|\geq k\}$ and $\tau=\inf\{t:|N_t-N_0|\geq k\}$, and let $M'=M^\sigma-M_0$ and $N'=N^\tau-N_0$.
These are bounded martingales. The first is a function of the path of $M$, and the second is a function of the path of $N$, so they are
independent. Let $\pi=(t_i)$ be a partition, fix $t$, and let $D_i$ and $E_i$ be the increments of $M'$ and $N'$ over
$[\min(t_{i-1},t),\min(t_i,t)]$. Then

$$
\begin{aligned}
\mathbb{E}\bigl(Q^\pi_t(M',N')^2\bigr)&=\sum_{i,j}\mathbb{E}(D_iD_j)\,\mathbb{E}(E_iE_j)=\sum_i\mathbb{E}(D_i^2)\,\mathbb{E}(E_i^2)\\
&\leq\max_i\mathbb{E}(D_i^2)\cdot\mathbb{E}\bigl((N'_t)^2\bigr),
\end{aligned}
$$

because the increments of a martingale are orthogonal. The function $f(s)=\mathbb{E}((M'_s)^2)$ is continuous by dominated convergence,
and $\mathbb{E}(D_i^2)=f(\min(t_i,t))-f(\min(t_{i-1},t))$. So the right side tends to $0$ for $|\pi|\to0$. By
{prf:ref}`thm-covariation-as-limit-of-sums` $[M',N']_t=0$ almost surely. By {prf:ref}`prop-rules-for-the-covariation`(2) and (3)

$$
[M',N']=[M^\sigma,N^\tau]=\bigl([M,N^\tau]\bigr)^\sigma=[M,N]^{\min(\sigma,\tau)}.
$$

For $k\to\infty$ it follows that $[M,N]=0$. Hence $MN=MN-[M,N]$ is a local martingale.
:::

:::{prf:example} Brownian motions
:label: ex-covariation-of-brownian-motions

1. Let $B$ be a Brownian motion all of whose paths are continuous, with the usual augmentation of its natural filtration. The processes
   $B$ and $B_t^2-t$ are martingales ({prf:ref}`prop-martingales-of-brownian-motion` and {prf:ref}`prop-usual-augmentation`(3)). By the
   uniqueness in {prf:ref}`thm-existence-of-the-quadratic-variation` we have $[B]_t=t$.
1. Let $B^1$ and $B^2$ be independent Brownian motions with continuous paths, with the usual augmentation of the filtration that is
   generated by both processes, and let $-1\leq\rho\leq1$. Each $B^i$ is a martingale for this filtration, because its increments after
   the time $s$ are independent of the variables $B^1_u$ and $B^2_u$ with $u\leq s$. So $[B^1]_t=[B^2]_t=t$ as in (1), and $[B^1,B^2]=0$
   ({prf:ref}`prop-covariation-of-independent-local-martingales`). The process

   $$
   W=\rho B^1+\sqrt{1-\rho^2}\,B^2
   $$

   is a Gaussian process with the mean $0$ and the covariance $\mathbb{E}(W_sW_t)=\min(s,t)$, and so it is a Brownian motion
   ({prf:ref}`prop-brownian-motion-as-gaussian-process`). The covariation is $[B^1,W]_t=\rho t$. The matrices $[(B^1,W)]_t-[(B^1,W)]_s$
   are $(t-s)\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix}$.
1. Orthogonal martingales need not be independent. Let $B$ be as in (1), and let

   $$
   M_t=B_{\min(t,1)},\qquad N_t=B_1\,(B_{\max(t,1)}-B_1).
   $$

   The process $N$ is $0$ for $t\leq1$, and $\mathbb{E}(N_t\mid\mathcal{F}_s)=N_s$ for $1\leq s\leq t$, so $N$ is a continuous
   martingale. Since $M$ is the process $B$ stopped at the time $1$, and $N$ stopped at the time $1$ is $0$, we have $[M,N]=0$ by
   {prf:ref}`prop-rules-for-the-covariation`(3). But $M$ and $N$ are not independent: $B_1$ and $B_2-B_1$ are independent with the
   distribution $N(0,1)$, and so $\mathbb{E}(M_1^2N_2^2)=\mathbb{E}(B_1^4)=3$, while $\mathbb{E}(M_1^2)\,\mathbb{E}(N_2^2)=1$.
:::

% history

The quadratic variation was first obtained in another way. For a square-integrable martingale $M$ the square $M^2$ is a submartingale, and
the decomposition of Doob and Meyer writes it as the sum of a martingale and of an increasing process. In this form Meyer's lectures of 1967
introduce the process $\langle M,M\rangle$, and, following Motoo and Watanabe, the process $\langle M,N\rangle$, and prove the inequality of
{prf:ref}`thm-kunita-watanabe-inequality` in the mean (pp. 77–78 of {cite}`Meyer1967`). Their appendix shows, for a square-integrable
martingale that may have jumps, that the sums of the squares of the increments over the partitions of $[0,t]$ converge in the mean along the
refinements of partitions; for a continuous martingale $M$ the limit is $\langle M,M\rangle_t$ (Appendix, Théorème 2, pp. 92–94 of
{cite}`Meyer1967`). In these lectures the filtration is right-continuous and complete and has no times of discontinuity (p. 72 of
{cite}`Meyer1967`). Doléans-Dade and Meyer remark that the process $\langle M,M\rangle$ of a continuous local martingale is obtained by
gluing (p. 97 of {cite}`DoleansDadeMeyer1970`). Kallenberg reports that Fisk noted in 1966 how the quadratic variation can be obtained
directly from the process, and that Kunita and Watanabe introduced the covariation of two martingales in 1967 and established inequalities
of the kind of {prf:ref}`thm-kunita-watanabe-inequality` (p. 870 of {cite}`Kallenberg2021`). Karatzas and Shreve, too, attribute the limit
of the sums of squares to Fisk (p. 46 of {cite}`KaratzasShreve1991`). Föllmer showed in 1981 that the quadratic variation along a sequence
of partitions makes it possible to compute with single paths, without probability (pp. 143–147 of {cite}`Follmer1981`).

The construction above does not use the decomposition of Doob and Meyer. Kallenberg's proof works with partitions by the times at which the
martingale has moved by $2^{-n}$ (Theorem 18.5, pp. 398–400 of {cite}`Kallenberg2021`), and Pascucci's proof with dyadic partitions and
convex combinations (pp. 168–172 of {cite}`Pascucci2024`). Here the sums for two arbitrary partitions are compared directly, by means of the
bound for the second moments of the sums, which is a lemma of Karatzas and Shreve (Lemma 1.5.9, p. 33 of {cite}`KaratzasShreve1991`), and
this gives the limit for all sequences of partitions at once, uniformly on bounded intervals. For a fixed time Kallenberg proves the limit
of the sums of products (Proposition 18.17, p. 407 of {cite}`Kallenberg2021`), and Pascucci that of the sums of the squares of the
increments of a continuous local martingale over dyadic partitions, with Itô's formula (Proposition 11.2.4, pp. 220–221 of
{cite}`Pascucci2024`). The books assume that the filtration is also right continuous, which the proofs above do not need. The proof of the
Kunita–Watanabe inequality by densities is a variant of that of Kallenberg, who names the inequality after Courrège and argues with open
sets (Proposition 18.9, pp. 401–402 of {cite}`Kallenberg2021`); Karatzas and Shreve prove it for martingales with finite second moments
(Proposition 3.2.14, pp. 142–143 of {cite}`KaratzasShreve1991`). That the covariation of independent continuous local martingales is $0$ is
an exercise in the book of Karatzas and Shreve, for the filtration that the filtrations of the two processes generate together (Problem
1.5.26, p. 38 of {cite}`KaratzasShreve1991`).

% formalisation-note

The formalisation links on this page point to Tau Ceti. There the sums of squares and of products of increments are defined in the file
`TauCeti/Probability/Process/QuadraticVariation.lean`, with the convergence of the sums of products and the theorem that a continuous
process of finite variation does not change the limit, and the estimates for the sums of a martingale are in the file
`TauCeti/Probability/Martingale/QuadraticSums.lean`, both by the Tau Ceti contributors. The convergence of the sums is proved there for
Brownian motions. The quadratic variation of a general continuous local martingale and the Kunita–Watanabe inequality were not found in
Mathlib or in Tau Ceti at these commits.
