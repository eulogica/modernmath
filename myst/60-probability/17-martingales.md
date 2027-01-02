(sec-martingales)=
# Martingales

A martingale is a random process whose expected value at any later time, given everything that is known at present, is its present value.
It describes the fortune of a player in a fair game. If the expected later value is at least the present value, the process is a
submartingale. The theory of these processes shows how little can be gained by a clever choice of stakes or by a clever choice of the time
at which one stops, and it gives bounds for the largest value of the process in terms of its last value.

This page contains, as its main results, Doob's decomposition of a process into a martingale and a predictable process
({prf:ref}`thm-doob-decomposition`); the theorems on optional stopping ({prf:ref}`thm-optional-stopping`) and on optional sampling
({prf:ref}`thm-optional-sampling`); Doob's maximal inequality ({prf:ref}`thm-doob-maximal-inequality`) and his inequality for the norms in
Lebesgue spaces ({prf:ref}`thm-doob-lp-inequality`); the Azuma–Hoeffding inequality for martingales with bounded differences
({prf:ref}`thm-azuma-hoeffding-inequality`); and the bounded differences inequality for functions of independent random variables
({prf:ref}`thm-bounded-differences-inequality`).

It also contains the definition of martingales ({prf:ref}`def-martingale`) with their elementary rules
({prf:ref}`prop-rules-for-martingales`) and first examples ({prf:ref}`ex-martingales`); martingale transforms
({prf:ref}`prop-martingale-transforms`); the ruin problem for a random walk ({prf:ref}`ex-gamblers-ruin`); a random walk that is stopped at
an unbounded time and changes its expectation ({prf:ref}`ex-stopping-a-random-walk-at-one`); and the number of boxes that remain empty if
balls are thrown into them at random ({prf:ref}`ex-empty-boxes`).

**Conventions.** On this page $(\Omega,\mathcal{F},P)$ is a probability space, and the set $T$ of times is
$\mathbb{N}=\{0,1,2,\dots\}$ or $[0,\infty)$. A filtration $(\mathcal{F}_t)_{t\in T}$ is fixed ({prf:ref}`def-filtration`), and
adapted and predictable processes and stopping times refer to it. The letter $V$ stands for a real or complex Banach space. Functions with
values in $V$ are called measurable if they are strongly measurable, and integrable in the sense of {prf:ref}`def-bochner-integral`.
Equations and inequalities between random variables are understood to hold almost surely.

(sec-ma-definition)=
## Definition and first properties

:::{prf:definition} Martingales and submartingales
:label: def-martingale

1. An adapted process $M=(M_t)_{t\in T}$ with values in $V$ is a *martingale* if all the variables are integrable and if, for all
   $s\leq t$ in $T$, we have $\mathbb{E}(M_t\mid\mathcal{F}_s)=M_s$.
1. An adapted real process $X=(X_t)_{t\in T}$ is a *submartingale* if every $X_t$ is integrable and
   $X_s\leq\mathbb{E}(X_t\mid\mathcal{F}_s)$ for all $s\leq t$ in $T$. It is a *supermartingale* if $-X$ is a submartingale.
:::

:::{prf:proposition} Rules for martingales and submartingales
:label: prop-rules-for-martingales

1. Let $T=\mathbb{N}$. An adapted process $M$ of integrable random variables with values in $V$ is a martingale if and only if, for
   every $n$, we have $\mathbb{E}(M_{n+1}\mid\mathcal{F}_n)=M_n$. An adapted process $X$ of integrable real random variables is a
   submartingale if and only if $X_n\leq\mathbb{E}(X_{n+1}\mid\mathcal{F}_n)$ for every $n$.
1. Let $X$ and $Y$ be submartingales. The processes $aX+bY$ with $a,b\geq0$ and $\max(X,Y)$ are submartingales, and
   $\mathbb{E}(X_s)\leq\mathbb{E}(X_t)$ for $s\leq t$. A real process is a martingale if and only if it is both a submartingale and a
   supermartingale, and then its expectation is constant.
1. Let $M$ be a martingale with values in $V$, and let $\varphi\colon V\to\mathbb{R}$ be a convex and lower semicontinuous function. If
   every $\varphi(M_t)$ is integrable, then $\varphi(M)$ is a submartingale. In particular $\|M\|$ is a submartingale. Let $X$ be a
   submartingale, and let $\psi\colon\mathbb{R}\to\mathbb{R}$ be convex and increasing. If every $\psi(X_t)$ is integrable, then $\psi(X)$
   is a submartingale.
1. Let $(\mathcal{G}_t)_{t\in T}$ be another filtration with $\mathcal{G}_t\subseteq\mathcal{F}_t$ for every $t$. If a submartingale
   $X$ is adapted to $(\mathcal{G}_t)_{t\in T}$, then it is also a submartingale with respect to this filtration.
:::

:::{prf:proof}
(1) Let the condition hold for all $n$. By the tower property
$\mathbb{E}(M_{n+k+1}\mid\mathcal{F}_n)=\mathbb{E}(\mathbb{E}(M_{n+k+1}\mid\mathcal{F}_{n+k})\mid\mathcal{F}_n) =\mathbb{E}(M_{n+k}\mid\mathcal{F}_n)$,
and the claim follows by induction on $k$. For submartingales the second equation becomes an inequality, because conditional expectations
preserve inequalities.

(2) The claim on $aX+bY$ follows from the linearity of conditional expectations. For $s\leq t$ we have
$X_s\leq\mathbb{E}(X_t\mid\mathcal{F}_s)\leq\mathbb{E}(\max(X_t,Y_t)\mid\mathcal{F}_s)$, and the same holds for $Y_s$. If we integrate
$X_s\leq\mathbb{E}(X_t\mid\mathcal{F}_s)$, we get $\mathbb{E}(X_s)\leq\mathbb{E}(X_t)$. The last claim is clear from the definitions.

(3) By the conditional Jensen inequality ({prf:ref}`thm-conditional-jensen`)
$\varphi(M_s)=\varphi(\mathbb{E}(M_t\mid\mathcal{F}_s))\leq\mathbb{E}(\varphi(M_t)\mid\mathcal{F}_s)$. A convex function on $\mathbb{R}$
is continuous. So in the second case $\psi(X_s)\leq\psi(\mathbb{E}(X_t\mid\mathcal{F}_s))\leq\mathbb{E}(\psi(X_t)\mid\mathcal{F}_s)$,
where the first inequality holds because $\psi$ is increasing.

(4) For $s\leq t$ the tower property gives
$X_s=\mathbb{E}(X_s\mid\mathcal{G}_s)\leq\mathbb{E}(\mathbb{E}(X_t\mid\mathcal{F}_s)\mid\mathcal{G}_s)=\mathbb{E}(X_t\mid\mathcal{G}_s)$.
:::

:::{prf:example} Sums, products, predictions, and Markov chains
:label: ex-martingales

1. Let $\xi_1,\xi_2,\dots$ be independent integrable random variables with values in $V$ and with the expectation $0$, and let
   $\mathcal{F}_n$ be generated by $\xi_1,\dots,\xi_n$. Then the sums $S_n=\xi_1+\dots+\xi_n$ form a martingale. If the variables are real
   and square integrable, then the variables $S_n^2-\operatorname{Var}(S_n)$ also form a martingale.
1. Let $\xi_1,\xi_2,\dots$ be independent integrable real random variables with the expectation $1$, and let $\mathcal{F}_n$ be
   generated by $\xi_1,\dots,\xi_n$. Then the products $M_n=\xi_1\xi_2\cdots\xi_n$, with $M_0=1$, form a martingale.
1. Let $f$ be an integrable random variable with values in $V$. Then $(\mathbb{E}(f\mid\mathcal{F}_t))_{t\in T}$ is a martingale.
1. Let $\xi_0,\xi_1,\dots$ be a Markov chain with the transition kernel $\kappa$ on a measurable space $E$, and let $\mathcal{F}_n$ be
   generated by $\xi_0,\dots,\xi_n$. Let $h\colon E\to\mathbb{R}$ be a bounded measurable function with $\int h\,d\kappa(x)=h(x)$ for every
   $x\in E$. Then $(h(\xi_n))_{n\in\mathbb{N}}$ is a martingale.
:::

:::{prf:proof}
We use {prf:ref}`prop-rules-for-martingales`(1). (1) By {prf:ref}`prop-conditional-expectation-independence`
$\mathbb{E}(S_{n+1}\mid\mathcal{F}_n)=S_n+\mathbb{E}(\xi_{n+1})=S_n$. In the second case
$\mathbb{E}(S_{n+1}^2\mid\mathcal{F}_n)=S_n^2+2S_n\mathbb{E}(\xi_{n+1})+\mathbb{E}(\xi_{n+1}^2)=S_n^2+\operatorname{Var}(\xi_{n+1})$ by
{prf:ref}`thm-pull-out-property`. (2) The products are integrable by {prf:ref}`thm-expectation-of-independent-product`, and
$\mathbb{E}(M_{n+1}\mid\mathcal{F}_n)=M_n\mathbb{E}(\xi_{n+1})=M_n$. (3) This is the tower property. (4) We have
$\mathbb{E}(h(\xi_{n+1})\mid\mathcal{F}_n)=\int h\,d\kappa(\xi_n)=h(\xi_n)$ by {prf:ref}`thm-conditional-expectations-as-integrals`(2),
because $\kappa(\xi_n)$ is a regular conditional distribution of $\xi_{n+1}$ given $\mathcal{F}_n$.
:::

:::{prf:theorem} Doob decomposition
:label: thm-doob-decomposition

Let $T=\mathbb{N}$, and let $X$ be an adapted process of integrable random variables with values in $V$. There are a martingale $M$ and a
predictable process $A$ of integrable random variables such that $A_0=0$ and $X_n=M_n+A_n$ for every $n$. The processes $M$ and $A$ are
unique up to equality almost surely, and

$$
A_n=\sum_{k=1}^n\mathbb{E}(X_k-X_{k-1}\mid\mathcal{F}_{k-1}).
$$

A real process $X$ is a submartingale if and only if $A_n\leq A_{n+1}$ almost surely for every $n$.
:::

:::{prf:proof}
Define $A_n$ by the formula, and let $M_n=X_n-A_n$. The variable $A_{n+1}$ is measurable with respect to $\mathcal{F}_n$, so $A$ is
predictable ({prf:ref}`prop-adapted-progressive-predictable`(3)). We have

$$
\mathbb{E}(M_{n+1}-M_n\mid\mathcal{F}_n)=\mathbb{E}(X_{n+1}-X_n\mid\mathcal{F}_n)-(A_{n+1}-A_n)=0,
$$

and so $M$ is a martingale. If $X=M'+A'$ is another decomposition, then $N=M-M'=A'-A$ is a martingale with $N_0=0$ for which $N_{n+1}$ is
measurable with respect to $\mathcal{F}_n$. So $N_{n+1}=\mathbb{E}(N_{n+1}\mid\mathcal{F}_n)=N_n$, and $N_n=0$ for every $n$. The last
claim holds because $A_{n+1}-A_n=\mathbb{E}(X_{n+1}\mid\mathcal{F}_n)-X_n$.
:::

(sec-ma-stopping)=
## Transforms and stopping

If $X_k-X_{k-1}$ is the gain per unit stake in the $k$-th game, and $C_k$ is the stake, which must be chosen before the game, then the sum
in the next statement is the total gain after $n$ games.

:::{prf:proposition} Martingale transforms
:label: prop-martingale-transforms

Let $T=\mathbb{N}$, let $C$ be a predictable real process such that every $C_n$ is bounded, and for a process $X$ with values in $V$ let

$$
(C\cdot X)_n=\sum_{k=1}^nC_k(X_k-X_{k-1}).
$$

If $X$ is a martingale, then $C\cdot X$ is a martingale. If $X$ is a submartingale and $C_n\geq0$ for every $n$, then $C\cdot X$ is a
submartingale.
:::

:::{prf:proof}
The variables $(C\cdot X)_n$ are integrable and measurable with respect to $\mathcal{F}_n$. Since $C_{n+1}$ is measurable with respect to
$\mathcal{F}_n$ ({prf:ref}`prop-adapted-progressive-predictable`(3)), {prf:ref}`thm-pull-out-property` gives

$$
\mathbb{E}\big((C\cdot X)_{n+1}-(C\cdot X)_n\bigm|\mathcal{F}_n\big)=C_{n+1}\,\mathbb{E}(X_{n+1}-X_n\mid\mathcal{F}_n).
$$

This is $0$ for a martingale, and it is nonnegative for a submartingale if $C_{n+1}\geq0$.
:::

:::{prf:theorem} Doob's optional stopping theorem
:label: thm-optional-stopping

Let $T=\mathbb{N}$.

1. If $X$ is a submartingale and $\tau$ is a stopping time, then the stopped process $X^\tau$ is a submartingale. If $M$ is a
   martingale with values in $V$, then $M^\tau$ is a martingale.
1. Let $\sigma\leq\tau$ be stopping times, and let $\tau$ be bounded. If $X$ is a submartingale, then $X_\sigma$ and $X_\tau$ are
   integrable, and $\mathbb{E}(X_\sigma)\leq\mathbb{E}(X_\tau)$. If $M$ is a martingale, then $\mathbb{E}(M_\sigma)=\mathbb{E}(M_\tau)$.
1. Let $X$ be an adapted process of integrable real random variables. If $\mathbb{E}(X_\sigma)\leq\mathbb{E}(X_\tau)$ for all bounded
   stopping times $\sigma\leq\tau$, then $X$ is a submartingale.
1. Let $M$ be a martingale with values in $V$, and let $\tau$ be a stopping time that is finite almost surely. Suppose that one of the
   following conditions holds: there is an integrable random variable $Y$ with $\|M_{\min(\tau,n)}\|\leq Y$ for every $n$; or
   $\mathbb{E}(\tau)<\infty$, and there is a number $c$ with $\|M_{n+1}-M_n\|\leq c$ for every $n$. Then $M_\tau$ is integrable, and
   $\mathbb{E}(M_\tau)=\mathbb{E}(M_0)$.
:::

:::{prf:proof}
(1) Let $C_0=0$, and for $k\geq1$ let $C_k$ be the indicator function of $\{k\leq\tau\}=\Omega\setminus\{\tau\leq k-1\}$, which belongs to
$\mathcal{F}_{k-1}$. So $C$ is predictable, and $X^\tau_n=X_0+(C\cdot X)_n$. The claim follows from
{prf:ref}`prop-martingale-transforms`.

(2) Let $\tau\leq N$. We have $|X_\tau|\leq\sum_{k=0}^N|X_k|$, so $X_\tau$ is integrable, and so is $X_\sigma$. For $k\geq1$ let $C_k$ be
the indicator function of $\{\sigma<k\leq\tau\}\in\mathcal{F}_{k-1}$. Then $X_\tau-X_\sigma=(C\cdot X)_N$. The expectation of this
variable is at least $\mathbb{E}((C\cdot X)_0)=0$ for a submartingale, and it is $0$ for a martingale.

(3) Let $m\leq n$ and $A\in\mathcal{F}_m$. Let $\sigma=m$ on $A$ and $\sigma=n$ on $\Omega\setminus A$. This is a stopping time, because
$\{\sigma\leq k\}$ is $\emptyset$ for $k<m$, $A$ for $m\leq k<n$, and $\Omega$ for $k\geq n$. For $\tau=n$ the hypothesis gives
$\mathbb{E}(1_AX_m)+\mathbb{E}(1_{\Omega\setminus A}X_n)\leq\mathbb{E}(X_n)$, and so
$\mathbb{E}(1_AX_m)\leq\mathbb{E}(1_AX_n)=\mathbb{E}(1_A\mathbb{E}(X_n\mid\mathcal{F}_m))$. For the set $A$ on which
$X_m>\mathbb{E}(X_n\mid\mathcal{F}_m)$ this shows $P(A)=0$.

(4) By (1) we have $\mathbb{E}(M_{\min(\tau,n)})=\mathbb{E}(M_0)$ for every $n$, and $M_{\min(\tau,n)}\to M_\tau$ almost surely. In the
second case $\|M_{\min(\tau,n)}\|\leq\|M_0\|+c\tau$, and this is an integrable variable. So in both cases
$\mathbb{E}(\|M_{\min(\tau,n)}-M_\tau\|)\to0$ by the theorem on dominated convergence, and the claim follows.
:::

:::{prf:theorem} Doob's optional sampling theorem
:label: thm-optional-sampling

Let $T=\mathbb{N}$, and let $\sigma$ and $\tau$ be stopping times such that $\tau$ is bounded. If $M$ is a martingale with values in $V$,
then $M_\tau$ is integrable, and

$$
M_{\min(\sigma,\tau)}=\mathbb{E}(M_\tau\mid\mathcal{F}_\sigma).
$$

If $X$ is a submartingale, then $X_\tau$ is integrable, and $X_{\min(\sigma,\tau)}\leq\mathbb{E}(X_\tau\mid\mathcal{F}_\sigma)$.
:::

:::{prf:proof}
Let $\tau\leq N$, and let $\rho=\min(\sigma,\tau)$. By {prf:ref}`prop-conditional-expectations-at-stopping-times`(2) we have
$\mathbb{E}(M_N\mid\mathcal{F}_\tau)=\mathbb{E}(M_N\mid\mathcal{F}_n)=M_n=M_\tau$ on $\{\tau=n\}$, for every $n\leq N$. Hence
$\mathbb{E}(M_N\mid\mathcal{F}_\tau)=M_\tau$, and in the same way $\mathbb{E}(M_N\mid\mathcal{F}_\rho)=M_\rho$. Since
$\mathcal{F}_\rho\subseteq\mathcal{F}_\tau$, the tower property gives $\mathbb{E}(M_\tau\mid\mathcal{F}_\rho)=M_\rho$.

On $\{\sigma\leq\tau\}$ we have $\mathbb{E}(M_\tau\mid\mathcal{F}_\sigma)=\mathbb{E}(M_\tau\mid\mathcal{F}_\rho)=M_\rho$ by
{prf:ref}`prop-conditional-expectations-at-stopping-times`(1). The event $\{\tau\leq\sigma\}$ belongs to $\mathcal{F}_\sigma$, and
the function $1_{\{\tau\leq\sigma\}}M_\tau$ is measurable with respect to $\mathcal{F}_\sigma$: the events $\{\tau=n\leq\sigma\}$ belong
to $\mathcal{F}_\rho$ by {prf:ref}`prop-rules-for-stopping-times`(4), and $\{\tau=n\leq\sigma,\,M_n\in B\}$ does so for every Borel
set $B\subseteq V$. So $\mathbb{E}(M_\tau\mid\mathcal{F}_\sigma)=M_\tau=M_\rho$ on $\{\tau\leq\sigma\}$, by
{prf:ref}`prop-locality-of-conditional-expectations`.

Let $X=M+A$ be the Doob decomposition of a submartingale ({prf:ref}`thm-doob-decomposition`). Then $A_\rho\leq A_\tau$, and $A_\rho$ is
measurable with respect to $\mathcal{F}_\rho\subseteq\mathcal{F}_\sigma$. So
$\mathbb{E}(X_\tau\mid\mathcal{F}_\sigma)=M_\rho+\mathbb{E}(A_\tau\mid\mathcal{F}_\sigma)\geq M_\rho+A_\rho=X_\rho$.
:::

:::{prf:example} Ruin of a player
:label: ex-gamblers-ruin

Let $0<p<1$ and $q=1-p$, let $\xi_1,\xi_2,\dots$ be independent random variables with $P(\xi_n=1)=p$ and $P(\xi_n=-1)=q$, and let $0<a<b$
be integers. A player who has the capital $a$ wins or loses $1$ in every game. After $n$ games the capital is $S_n=a+\xi_1+\dots+\xi_n$.
The player stops at the time $\tau=\inf\{n:S_n\in\{0,b\}\}$. The expectation of $\tau$ is finite.

1. If $p=\frac12$, then $P(S_\tau=0)=1-\frac ab$ and $\mathbb{E}(\tau)=a(b-a)$.
1. If $p\neq\frac12$ and $r=\frac qp$, then

   $$
   P(S_\tau=0)=\frac{r^a-r^b}{1-r^b}\qquad\text{and}\qquad\mathbb{E}(\tau)=\frac{b\,P(S_\tau=b)-a}{p-q}.
   $$
:::

:::{prf:proof}
If $\tau>n$, then the player reaches $b$ or $0$ within the next $b$ games if all of them are won. This has the probability $p^b$, also if
the first $n$ games are known. So $P(\tau>(k+1)b)\leq(1-p^b)P(\tau>kb)$ for every $k$, hence $P(\tau>kb)\leq(1-p^b)^k$, and
$\mathbb{E}(\tau)=\sum_{n\geq0}P(\tau>n)<\infty$. We use {prf:ref}`thm-optional-stopping`(4) for the martingales of
{prf:ref}`ex-martingales`. Before and at the time $\tau$ the values of $S$ lie between $0$ and $b$.

(1) The processes $S_n$ and $(S_n-a)^2-n$ are martingales. On the times $n\leq\tau$ they are bounded by $b$ and by $b^2+\tau$. So
$bP(S_\tau=b)=\mathbb{E}(S_\tau)=a$, and

$$
\mathbb{E}(\tau)=\mathbb{E}((S_\tau-a)^2)=\Big(1-\frac ab\Big)a^2+\frac ab(b-a)^2=a(b-a).
$$

(2) We have $\mathbb{E}(r^{\xi_n})=p\frac qp+q\frac pq=1$. So $r^{S_n}=r^ar^{\xi_1}\cdots r^{\xi_n}$ is a martingale, and it is bounded
for $n\leq\tau$. Hence $r^a=P(S_\tau=0)+r^b(1-P(S_\tau=0))$, and this gives the first formula. The process $S_n-a-n(p-q)$ is a martingale,
which is bounded by $b+\tau$ for $n\leq\tau$. So $\mathbb{E}(S_\tau)=a+(p-q)\mathbb{E}(\tau)$.
:::

:::{prf:example} A random walk stopped at its first visit to one
:label: ex-stopping-a-random-walk-at-one

Let $\xi_1,\xi_2,\dots$ be independent random variables with $P(\xi_n=1)=P(\xi_n=-1)=\frac12$, let $S_n=\xi_1+\dots+\xi_n$, and let
$\tau=\inf\{n:S_n=1\}$. Then $\tau<\infty$ almost surely, but $\mathbb{E}(S_\tau)=1\neq0=\mathbb{E}(S_0)$, and $\mathbb{E}(\tau)=\infty$.
So the boundedness of $\tau$ in {prf:ref}`thm-optional-stopping`(2), and the conditions in {prf:ref}`thm-optional-stopping`(4),
cannot be omitted.
:::

:::{prf:proof}
Let $m\geq1$. The walk $m+S_n$ starts at $m$, and it reaches $m+1$ before $0$ with the probability $\frac m{m+1}$ by
{prf:ref}`ex-gamblers-ruin`(1). So $P(\tau<\infty)\geq\frac m{m+1}$ for every $m$. If $\mathbb{E}(\tau)$ were finite, then
{prf:ref}`thm-optional-stopping`(4) would give $\mathbb{E}(S_\tau)=0$.
:::

(sec-ma-inequalities)=
## Inequalities

:::{prf:theorem} Doob's maximal inequality
:label: thm-doob-maximal-inequality

Let $T=\mathbb{N}$, let $N\in\mathbb{N}$, and let $r>0$.

1. Let $X$ be a submartingale, and let $B$ be the event $\{\max_{n\leq N}X_n\geq r\}$. Then

   $$
   r\,P(B)\leq\mathbb{E}(1_BX_N)\leq\mathbb{E}(\max(X_N,0)).
   $$
1. Let $M$ be a martingale with values in $V$, and let $p\geq1$. Then

   $$
   r^pP\big(\max_{n\leq N}\|M_n\|\geq r\big)\leq\mathbb{E}(\|M_N\|^p).
   $$
1. If $X$ is a supermartingale with $X_n\geq0$ for every $n$, then $r\,P(\sup_nX_n\geq r)\leq\mathbb{E}(X_0)$.
:::

:::{prf:proof}
(1) Let $\tau$ be the minimum of $N$ and of $\inf\{n:X_n\geq r\}$. This is a bounded stopping time ({prf:ref}`thm-hitting-times`(1)),
and $B=\{X_\tau\geq r\}$ belongs to $\mathcal{F}_\tau$. By {prf:ref}`thm-optional-sampling` we have
$X_\tau\leq\mathbb{E}(X_N\mid\mathcal{F}_\tau)$. Hence $r\,P(B)\leq\mathbb{E}(1_BX_\tau)\leq\mathbb{E}(1_BX_N)$. The second inequality is
clear.

(2) We may assume that $\mathbb{E}(\|M_N\|^p)<\infty$. Then $\|M_n\|^p$ is integrable for $n\leq N$
({prf:ref}`cor-contraction-in-lebesgue-spaces`), and by {prf:ref}`prop-rules-for-martingales`(3) the process that is
$\|M_n\|^p$ for $n\leq N$ and $\|M_N\|^p$ for $n>N$ is a submartingale. The claim is (1) for this process and the number $r^p$.

(3) Let $r'<r$ be positive, and let $\tau=\inf\{n:X_n\geq r'\}$. By {prf:ref}`thm-optional-stopping`(1) for the submartingale $-X$ we
have $\mathbb{E}(X_{\min(\tau,N)})\leq\mathbb{E}(X_0)$. Since $X_{\min(\tau,N)}\geq r'$ on $\{\tau\leq N\}$ and $X\geq0$, we get
$r'P(\tau\leq N)\leq\mathbb{E}(X_0)$. For $N\to\infty$ this gives $r'P(\sup_nX_n\geq r)\leq r'P(\tau<\infty)\leq\mathbb{E}(X_0)$, and we
let $r'\to r$.
:::

The second item contains Kolmogorov's maximal inequality ({prf:ref}`thm-kolmogorov-maximal-inequality`): it is the case $p=2$ for the
sums of independent square integrable variables with the expectation $0$.

:::{prf:theorem} Doob's inequality in Lebesgue spaces
:label: thm-doob-lp-inequality

Let $T=\mathbb{N}$ and $1<p<\infty$, and let $X$ be a submartingale with $X_n\geq0$ for every $n$, for example $X=\|M\|$ for a martingale
$M$ with values in $V$. Then

$$
\begin{gathered}
\big\|\max_{n\leq N}X_n\big\|_p\leq\frac p{p-1}\|X_N\|_p\quad\text{for every }N\in\mathbb{N},\\
\big\|\sup_nX_n\big\|_p\leq\frac p{p-1}\sup_n\|X_n\|_p .
\end{gathered}
$$
:::

:::{prf:proof}
Let $Y=\max_{n\leq N}X_n$. We may assume that $\|X_N\|_p<\infty$. Since $0\leq X_n\leq\mathbb{E}(X_N\mid\mathcal{F}_n)$, we have
$\|X_n\|_p\leq\|X_N\|_p$ for $n\leq N$ ({prf:ref}`cor-contraction-in-lebesgue-spaces`), and so $\|Y\|_p<\infty$. By
{prf:ref}`thm-layer-cake`(3), {prf:ref}`thm-doob-maximal-inequality`(1), and Tonelli's theorem

$$
\begin{gathered}
\mathbb{E}(Y^p)=\int_0^\infty pr^{p-1}P(Y\geq r)\,dr\leq\int_0^\infty pr^{p-2}\,\mathbb{E}(1_{\{Y\geq r\}}X_N)\,dr\\
=\frac p{p-1}\mathbb{E}(X_NY^{p-1}).
\end{gathered}
$$

By Hölder's inequality with the exponents $p$ and $\frac p{p-1}$ the last expectation is at most $\|X_N\|_p\|Y\|_p^{p-1}$. We divide by
$\|Y\|_p^{p-1}$, if it is not $0$, and get the first claim. The second one follows for $N\to\infty$ by monotone convergence.
:::

:::{prf:theorem} Azuma–Hoeffding inequality
:label: thm-azuma-hoeffding-inequality

Let $T=\mathbb{N}$, let $M$ be a real martingale, and let $a_k\leq b_k$ be real numbers with $a_k\leq M_k-M_{k-1}\leq b_k$ almost surely
for $1\leq k\leq n$. Let $D=\sum_{k=1}^n(b_k-a_k)^2$ be positive. Then the variable $M_n-M_0$ is sub-Gaussian with the parameter $D/4$,
and for all $x\geq0$

$$
\begin{gathered}
P\Big(\max_{k\leq n}(M_k-M_0)\geq x\Big)\leq e^{-2x^2/D},\\
P\Big(\max_{k\leq n}|M_k-M_0|\geq x\Big)\leq2e^{-2x^2/D}.
\end{gathered}
$$
:::

:::{prf:proof}
Let $t$ be a real number, let $\xi_k=M_k-M_{k-1}$, and let $G\in\mathcal{F}_{k-1}$ be an event with $P(G)>0$. With respect to the
probability measure $P(\,\cdot\mid G)$ the variable $\xi_k$ has the expectation $0$ and values between $a_k$ and $b_k$. So
{prf:ref}`lem-hoeffding-lemma` gives $\mathbb{E}(1_Ge^{t\xi_k})\leq P(G)\,e^{t^2(b_k-a_k)^2/8}$. Since this holds for all these events,
$\mathbb{E}(e^{t\xi_k}\mid\mathcal{F}_{k-1})\leq e^{t^2(b_k-a_k)^2/8}$ almost surely. Therefore

$$
\begin{gathered}
\mathbb{E}(e^{t(M_k-M_0)})=\mathbb{E}\big(e^{t(M_{k-1}-M_0)}\,\mathbb{E}(e^{t\xi_k}\mid\mathcal{F}_{k-1})\big)\\
\leq e^{t^2(b_k-a_k)^2/8}\,\mathbb{E}(e^{t(M_{k-1}-M_0)}),
\end{gathered}
$$

and by induction $\mathbb{E}(e^{t(M_n-M_0)})\leq e^{t^2D/8}$. This is the first claim.

Let $t>0$. The variables $e^{t(M_k-M_0)}$ with $k\leq n$ are bounded, and by {prf:ref}`prop-rules-for-martingales`(3) they form a
submartingale. By {prf:ref}`thm-doob-maximal-inequality`(1)

$$
P\Big(\max_{k\leq n}(M_k-M_0)\geq x\Big)\leq e^{-tx}\,\mathbb{E}(e^{t(M_n-M_0)})\leq e^{-tx+t^2D/8}.
$$

For $t=4x/D$ the right side is $e^{-2x^2/D}$. For $x=0$ the claim is trivial. The second inequality follows if we use the first one also
for $-M$.
:::

The next inequality, which is also called McDiarmid's inequality, concerns a function of independent random variables that need not be a
sum. It is useful if a change of one of the variables has only a small influence on the value of the function.

:::{prf:theorem} Bounded differences inequality
:label: thm-bounded-differences-inequality

Let $n\geq1$, and let $X_1,\dots,X_n$ be independent random variables on a probability space, where $X_k$ has values in a measurable space
$S_k$. Let $f\colon S_1\times\dots\times S_n\to\mathbb{R}$ be measurable for the product $\sigma$-algebra, and let $c_1,\dots,c_n\geq0$ be
real numbers with the following property: for every $k$, if the points $x$ and $y$ of $S_1\times\dots\times S_n$ satisfy $x_i=y_i$ for all
$i\neq k$, then $|f(x)-f(y)|\leq c_k$. Let $D=\sum_{k=1}^nc_k^2$ be positive. Then the random variable $Y=f(X_1,\dots,X_n)$ is bounded, the
variable $Y-\mathbb{E}(Y)$ is sub-Gaussian with the parameter $D/4$, and for all $r\geq0$

$$
\begin{gathered}
P\big(Y-\mathbb{E}(Y)\geq r\big)\leq e^{-2r^2/D},\qquad P\big(Y-\mathbb{E}(Y)\leq-r\big)\leq e^{-2r^2/D},\\
P\big(|Y-\mathbb{E}(Y)|\geq r\big)\leq2e^{-2r^2/D}.
\end{gathered}
$$
:::

:::{prf:proof}
We can pass from a point $y$ of $S_1\times\dots\times S_n$ to a point $x$ by changing one coordinate at a time. So $|f(x)-f(y)|\leq
c_1+\dots+c_n$ for all $x$ and $y$. Hence $f$ is bounded, and so is $Y$. Let $\mu_k$ be the distribution of $X_k$. By
{prf:ref}`thm-independent-variables-and-products`(1) the distribution of $(X_1,\dots,X_n)$ is the product of $\mu_1,\dots,\mu_n$.

Let $f_n=f$, and for $k=n,n-1,\dots,1$ define a function $f_{k-1}$ on $S_1\times\dots\times S_{k-1}$ by

$$
f_{k-1}(x_1,\dots,x_{k-1})=\int f_k(x_1,\dots,x_{k-1},s)\,d\mu_k(s).
$$

These functions are bounded and measurable ({prf:ref}`lem-measures-of-sections`, applied to $f_k$ plus a constant). The function $f_0$ is a
constant, which is $\int f\,d(\mu_1\otimes\dots\otimes\mu_n)=\mathbb{E}(Y)$ by {prf:ref}`thm-partial-integration`(3) and
{prf:ref}`prop-integrable-for-derived-measures`(1). If two points of $S_1\times\dots\times S_k$ differ only in the coordinate with the index
$j\leq k$, then the values of $f_k$ at them differ by at most $c_j$. This holds for $k=n$, and it passes from $f_k$ to $f_{k-1}$, because
the values of $f_{k-1}$ are integrals of values of $f_k$ for a probability measure.

Let $t$ be a real number, let $1\leq k\leq n$, and fix $x_1,\dots,x_{k-1}$. The function $g(s)=f_k(x_1,\dots,x_{k-1},s)$ is a random
variable on the probability space $(S_k,\mu_k)$. Any two of its values differ by at most $c_k$, so all of them lie in one closed interval of
the length $c_k$. Its expectation is $f_{k-1}(x_1,\dots,x_{k-1})$. So {prf:ref}`lem-hoeffding-lemma` gives

$$
\int e^{t(f_k(x_1,\dots,x_{k-1},s)-f_{k-1}(x_1,\dots,x_{k-1}))}\,d\mu_k(s)\leq e^{t^2c_k^2/8}.
$$

Let $m_k$ be the integral of $e^{t(f_k-f_0)}$ for the product of the measures $\mu_1,\dots,\mu_k$, and let $m_0=1$. We multiply the last
inequality by $e^{t(f_{k-1}(x_1,\dots,x_{k-1})-f_0)}$ and integrate over $x_1,\dots,x_{k-1}$. By {prf:ref}`thm-partial-integration`(3) this
gives $m_k\leq e^{t^2c_k^2/8}m_{k-1}$. By induction

$$
\mathbb{E}\big(e^{t(Y-\mathbb{E}(Y))}\big)=m_n\leq e^{t^2D/8}.
$$

So $Y-\mathbb{E}(Y)$ is sub-Gaussian with the parameter $D/4$. The first and the third inequality are
{prf:ref}`prop-rules-for-sub-gaussian-variables`(5) for the parameter $c=D/4$, since $\frac{r^2}{2c}=\frac{2r^2}D$. The second one is the
first one for the function $-f$, which satisfies the hypothesis with the same numbers $c_k$.
:::

If $D=0$, then $f$ is constant. For intervals $S_k=[a_k,b_k]$ and $f(x)=x_1+\dots+x_n$ one can take $c_k=b_k-a_k$, and the theorem gives the
same bounds as Hoeffding's inequality ({prf:ref}`thm-hoeffding-inequality`). For $0\leq k\leq n$ let $M_k=f_k(X_1,\dots,X_k)$ with the
functions $f_k$ of the proof, and let $M_k=Y$ for $k>n$. These random variables form a martingale for the filtration of the
$\sigma$-algebras generated by the $X_i$ with $i\leq k$, and $M_0=\mathbb{E}(Y)$. For given values of $X_1,\dots,X_{k-1}$ the difference
$M_k-M_{k-1}$ lies in an interval of the length $c_k$, but this interval depends on the given values. If one uses only that $-c_k\leq
M_k-M_{k-1}\leq c_k$, then {prf:ref}`thm-azuma-hoeffding-inequality` gives the weaker bound $e^{-r^2/(2D)}$ in place of $e^{-2r^2/D}$.

:::{prf:example} Empty boxes
:label: ex-empty-boxes

Let $n,m\geq1$ be integers. Let $n$ balls be thrown independently into $m$ boxes, such that each ball falls into each box with the
probability $\frac1m$, and let $Y$ be the number of the boxes that remain empty. Then $\mathbb{E}(Y)=m\big(1-\frac1m\big)^n$, and for all
$r\geq0$

$$
P\big(|Y-\mathbb{E}(Y)|\geq r\big)\leq2e^{-2r^2/n} .
$$
:::

:::{prf:proof}
Let $X_k\in\{1,\dots,m\}$ be the box of the ball with the number $k$. The box $j$ remains empty if $X_k\neq j$ for all $k$, and this has the
probability $\big(1-\frac1m\big)^n$. The sum over $j$ is the expectation. We have $Y=f(X_1,\dots,X_n)$ for the function
$f(x)=m-|\{x_1,\dots,x_n\}|$. Let $x$ and $y$ differ only in the coordinate $k$, and let $d$ be the number of elements of the set
$\{x_i:i\neq k\}=\{y_i:i\neq k\}$. Then $f(x)$ and $f(y)$ belong to $\{m-d,m-d-1\}$, and so they differ by at most $1$. Therefore
{prf:ref}`thm-bounded-differences-inequality` applies with $c_k=1$ for all $k$, so that $D=n$.
:::

The indicator functions of the events that the single boxes remain empty are not independent for $m\geq2$, because the boxes cannot all
remain empty. So the example is not a case of Hoeffding's inequality for these $m$ variables.

% history

Kallenberg reports that martingales were introduced by Bernstein in 1927 and 1937, in order to replace the independence in the limit
theorems by a weaker assumption, and that Bernstein and Lévy extended Kolmogorov's maximal inequality to them
(p. 860 of {cite}`Kallenberg2021`). Ville used the word for a system of gambling and defined in 1939 a martingale, or fair game, as a sequence
of nonnegative functions of the first $n$ random variables such that the conditional mean value of every member, given the earlier
variables, is the preceding one (Définition 1, p. 83 of {cite}`Ville1939`), and proved, under the title of the ruin of the players, that such a
sequence, if it starts at $1$, exceeds $\lambda$ at some time with a probability of at most $\frac1\lambda$ (Théorème 1,
p. 84 of {cite}`Ville1939`). According to Kallenberg, submartingales were studied by Snell in 1952 and by Doob in the book of 1953, which is the
original source of the theorem on optional sampling and of the inequality in Lebesgue spaces (p. 860 of {cite}`Kallenberg2021`).

Hoeffding remarked in 1963 that the inequality for sums of bounded independent variables, also for the maximum of the partial sums,
remains true for martingales (p. 18 of {cite}`Hoeffding1963`). Azuma proved the bound for the moment generating function in 1967, for
martingales whose differences are bounded, and derived from it theorems on the growth of weighted sums (p. 358 of {cite}`Azuma1967`).

The idea to write a function of independent random variables as a sum of martingale differences, and to use exponential inequalities for
martingales, was applied before 1989 by Yurinskii, by Maurey, by Milman and Schechtman, and by Shamir and Spencer, according to Boucheron,
Lugosi, and Massart. They report that the bounded differences inequality was first stated explicitly, with many applications, in a survey
by McDiarmid (Lemma 1.2, p. 149 of {cite}`McDiarmid1989`), and that it is often called McDiarmid's inequality (pp. 207–208 of
{cite}`BoucheronLugosiMassart2013`). McDiarmid's survey begins the story of the method with an isoperimetric inequality that Maurey proved
in 1979 (p. 148 of {cite}`McDiarmid1989`). It derives the bounded differences inequality from an inequality for martingales in which the
bounds for a difference may depend on the past, and a bound for the moment generating function is a step of that proof (Theorem 6.7 and
Corollary 6.10, pp. 166–168 of {cite}`McDiarmid1989`). Boucheron, Lugosi, and Massart describe the proof by martingales in their
introduction (pp. 3–4 of {cite}`BoucheronLugosiMassart2013`), and they give another one, which uses the subadditivity of the entropy
(Theorem 6.2, pp. 171–172 of {cite}`BoucheronLugosiMassart2013`). The proof on this page is the first of the two, written with integrals
over the single variables.

The text follows Kallenberg (Chapter 9 of {cite}`Kallenberg2021`) and Williams (Chapters 10, 12, and 14 of {cite}`Williams1991`).

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/Probability`: the files `Martingale/Basic.lean` and
`Martingale/OptionalStopping.lean` (by Kexing Ying, the first one with Rémy Degenne), `Martingale/Centering.lean` and
`Martingale/OptionalSampling.lean` (by Rémy Degenne), and `Moments/SubGaussian.lean` (by Rémy Degenne). The links of the bounded differences
inequality point to Tau Ceti, to the file `TauCeti/Probability/McDiarmid/Independent.lean`, which rests on the file `Basic.lean` of the same
directory (both by Codex, the second one after a file by Cameron Freer). The proof there also integrates over one variable at a time, first
for variables with the same distribution. The general case follows from this one by means of independent copies of the whole product.
