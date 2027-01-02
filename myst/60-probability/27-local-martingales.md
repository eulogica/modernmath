(sec-local-martingales)=
# Local martingales

A local martingale is a process that becomes a martingale if it is stopped at suitable random times, and these times can be chosen as
late as one likes. The simplest example is the product $\xi B$ of a Brownian motion $B$ with a random variable $\xi$ that is known at the
time $0$: the game is fair for every value of the stake $\xi$, but if $\xi$ is not integrable, then the expected gain is not defined.
Integrals with respect to a Brownian motion are of this kind in general. Local martingales with continuous paths can always be reduced to
bounded martingales, and this makes them easier to handle than martingales.

This page contains, as its main results, the conditions under which a local martingale is a martingale
({prf:ref}`prop-dominated-local-martingales` and {prf:ref}`prop-nonnegative-local-martingales` and
{prf:ref}`thm-local-martingales-and-uniform-integrability`); the theorem that a continuous local martingale of finite variation is
constant ({prf:ref}`thm-continuous-local-martingales-of-finite-variation`), with the uniqueness of the decomposition of a continuous
semimartingale ({prf:ref}`prop-decomposition-of-continuous-semimartingales`); and the completeness of the space of the continuous
martingales that are bounded in $L^2$ ({prf:ref}`thm-hilbert-space-of-continuous-martingales`).

It also contains the definition ({prf:ref}`def-local-martingale`) with the rules for local martingales
({prf:ref}`prop-rules-for-local-martingales`); the reduction to bounded martingales ({prf:ref}`prop-reduction-to-bounded-martingales`);
processes of class (D) and of class (DL) ({prf:ref}`def-processes-of-class-d`); local martingales that are not martingales
({prf:ref}`ex-local-martingales-that-are-not-martingales`); limits of continuous processes
({prf:ref}`def-uniform-convergence-on-compacts-in-probability` and {prf:ref}`prop-limits-of-continuous-local-martingales`); and
continuous semimartingales ({prf:ref}`def-continuous-semimartingale`).

**Conventions.** The index set of all filtrations and processes is $[0,\infty)$. We fix a filtration $(\mathcal{F}_t)_{t\geq0}$ on a
probability space $(\Omega,\mathcal{F},P)$, and all processes are real. No other assumption on the filtration is made unless it is
stated; it is *complete* if $\mathcal{F}_0$ contains all subsets of events of the probability $0$ ({prf:ref}`def-filtration`). A process
is *continuous*, or *right continuous*, if *all* its paths are. Martingales and stopping times are those of {prf:ref}`def-martingale` and
{prf:ref}`def-stopping-time`, and $X^\tau$ is the process $X$ stopped at $\tau$, with $X^\tau_t=X_{\min(\tau,t)}$
({prf:ref}`def-stopped-process`). Two processes are *indistinguishable* if almost surely their paths coincide. Right-continuous processes
$X$ and $Y$ with $X_t=Y_t$ almost surely for every $t$ are indistinguishable ({prf:ref}`prop-comparison-of-processes`). If $N$ is an
event of the probability $0$, then we can replace $\Omega$ by $\Omega\setminus N$, and $\mathcal{F}$ and the $\sigma$-algebras
$\mathcal{F}_t$ by their traces on this set; this changes no expectation, and adapted processes, stopping times, and martingales keep
these properties. We say then that $N$ is *left out* of $\Omega$.

(sec-lm-localisation)=
## Localisation

:::{prf:definition} Local martingale
:label: def-local-martingale

A *localising sequence* is a sequence $(\tau_n)_{n\geq1}$ of stopping times with $\tau_1\leq\tau_2\leq\cdots$ such that $\tau_n\to\infty$
almost surely. A right-continuous adapted process $X$ is a *local martingale* if there is a localising sequence $(\tau_n)$ such that

$$
X^{\tau_n}-X_0
$$

is a martingale for every $n\geq1$. We say that such a sequence *localises* $X$. A local martingale all of whose paths are continuous is
a *continuous local martingale*.
:::

The initial value $X_0$ of a local martingale can be any random variable that is measurable with respect to $\mathcal{F}_0$. If $X_0$ is
integrable, then the condition says that the processes $X^{\tau_n}$ are martingales.

:::{prf:proposition} Rules for local martingales
:label: prop-rules-for-local-martingales

1. Every right-continuous martingale is a local martingale. If $X$ is a local martingale, and if the random variable $\xi$ is measurable
   with respect to $\mathcal{F}_0$, then $X+\xi$ and $\xi X$ are local martingales.
1. Let $(\tau_n)$ localise $X$. For every stopping time $\sigma$ the process $X^\sigma$ is a local martingale, which is also localised by
   $(\tau_n)$. If $(\sigma_n)$ is another localising sequence, then the sequence of the times $\min(\tau_n,\sigma_n)$ localises $X$, too.
1. If $X$ and $Y$ are local martingales and $\alpha,\beta\in\mathbb{R}$, then $\alpha X+\beta Y$ is a local martingale.
1. Let $X$ be a right-continuous adapted process, and let $(\sigma_n)$ be a localising sequence such that every $X^{\sigma_n}$ is a local
   martingale. Then $X$ is a local martingale.
1. A local martingale is also a local martingale with respect to the filtration $(\mathcal{F}_{t+})$ and with respect to the usual
   augmentation of $(\mathcal{F}_t)$.
:::

:::{prf:proof}
(2) The process $M=X^{\tau_n}-X_0$ is a right-continuous martingale, and so is $M^\sigma=(X^\sigma)^{\tau_n}-X_0$ for every stopping time
$\sigma$ ({prf:ref}`thm-optional-sampling-continuous-time`(3)). The process $X^\sigma$ is right-continuous. It is adapted, because $X$ is
progressive ({prf:ref}`prop-adapted-progressive-predictable`(4)), and hence $X^\sigma$ is, too
({prf:ref}`prop-measurability-of-stopped-processes`). This is the first claim. The second claim is the case $\sigma=\sigma_n$, because
$(X^{\sigma_n})^{\tau_n}=X^{\min(\tau_n,\sigma_n)}$, and $\min(\tau_n,\sigma_n)$ is nondecreasing in $n$ and tends to $\infty$ almost
surely.

(1) For a martingale $X$ we take $\tau_n=\infty$. The claim on $X+\xi$ is clear. Let $(\tau_n)$ localise $X$, and let $\sigma_n=0$ on
$\{|\xi|>n\}$ and $\sigma_n=\infty$ on $\{|\xi|\leq n\}$. These are stopping times, because $\{|\xi|>n\}\in\mathcal{F}_0$, and
$(\sigma_n)$ is a localising sequence. We have

$$
(\xi X)^{\min(\tau_n,\sigma_n)}-\xi X_0=\xi1_{\{|\xi|\leq n\}}(X^{\tau_n}-X_0).
$$

This is the product of a martingale with a bounded random variable that is measurable with respect to $\mathcal{F}_0$, so it is a
martingale.

(3) Let $(\tau_n)$ localise $X$, and let $(\sigma_n)$ localise $Y$. By (2) the times $\min(\tau_n,\sigma_n)$ localise both processes, and
linear combinations of martingales are martingales.

(4) For $n\geq1$ let $(\sigma_{n,k})_k$ localise $X^{\sigma_n}$. We choose $k$ with $P(\sigma_{n,k}<n)\leq2^{-n}$ and let
$\theta_n=\min(\sigma_n,\sigma_{n,k})$. Then $X^{\theta_n}-X_0$ is a martingale. By the Borel–Cantelli lemma ({prf:ref}`thm-borel-cantelli`)
almost surely $\sigma_{n,k}\geq n$ for all large $n$, so $\theta_n\to\infty$ almost surely. The sequence $(\theta_n)$ need not be monotone.
Let $\rho_n=\max(\theta_1,\dots,\theta_n)$. We show by induction that $X^{\rho_n}-X_0$ is a martingale. For two stopping times $\rho$ and
$\theta$

$$
X^{\max(\rho,\theta)}=X^\rho+X^\theta-X^{\min(\rho,\theta)}.
$$

If $X^\rho-X_0$ and $X^\theta-X_0$ are martingales, then $X^{\min(\rho,\theta)}-X_0=(X^\rho-X_0)^\theta$ is one, too, and so is
$X^{\max(\rho,\theta)}-X_0$. Hence $(\rho_n)$ localises $X$.

(5) Stopping times of $(\mathcal{F}_t)$ are stopping times of the larger filtrations, and right-continuous martingales remain martingales
for them ({prf:ref}`prop-usual-augmentation`(3)).
:::

:::{prf:proposition} Dominated local martingales
:label: prop-dominated-local-martingales

Let $X$ be a local martingale. For every $t\geq0$ let there be an integrable random variable $Y_t$ with $\sup_{s\leq t}|X_s|\leq Y_t$
almost surely. Then $X$ is a martingale. In particular every bounded local martingale is a martingale.
:::

:::{prf:proof}
Let $(\tau_n)$ localise $X$, and let $s\leq t$. Then $X_{\min(\tau_n,s)}-X_0=\mathbb{E}(X_{\min(\tau_n,t)}-X_0\mid\mathcal{F}_s)$ for
every $n$, and $|X_{\min(\tau_n,t)}-X_0|\leq2Y_t$. For $n\to\infty$ the dominated convergence theorem for conditional expectations
({prf:ref}`thm-convergence-of-conditional-expectations`(1)) gives $X_s-X_0=\mathbb{E}(X_t-X_0\mid\mathcal{F}_s)$. Since $X_0$ is
integrable, it follows that $X_s=\mathbb{E}(X_t\mid\mathcal{F}_s)$.
:::

:::{prf:proposition} Reduction to bounded martingales
:label: prop-reduction-to-bounded-martingales

Let $X$ be a continuous adapted process, and let

$$
\tau_n=\inf\{t\geq0:|X_t-X_0|\geq n\}\qquad(n\geq1).
$$

Then $(\tau_n)$ is a localising sequence, and $|X^{\tau_n}_t-X_0|\leq n$ for all $t$ and $n$. If $X$ is a local martingale, then
$X^{\tau_n}-X_0$ is a bounded martingale, and so $(\tau_n)$ localises $X$.
:::

:::{prf:proof}
The process $X-X_0$ is adapted and continuous, and $\tau_n$ is the time at which it enters the closed set $\{x:|x|\geq n\}$. So $\tau_n$
is a stopping time ({prf:ref}`thm-hitting-times`(2)). The sequence is nondecreasing, and it tends to $\infty$ for every path, because a
continuous path is bounded on every interval $[0,t]$. The bound follows from the continuity. If $X$ is a local martingale, then so is
$X^{\tau_n}-X_0$, by {prf:ref}`prop-rules-for-local-martingales`. It is bounded, and hence a martingale by
{prf:ref}`prop-dominated-local-martingales`.
:::

If $X$ and $Y$ are continuous adapted processes, then the times $\inf\{t:\max(|X_t-X_0|,|Y_t-Y_0|)\geq n\}$ serve for both, by
{prf:ref}`prop-rules-for-local-martingales`(2).

(sec-lm-martingales)=
## Local martingales and martingales

:::{prf:proposition} Nonnegative local martingales
:label: prop-nonnegative-local-martingales

Let $X$ be a local martingale with $X_t\geq0$ for all $t$ and with an integrable initial value $X_0$. Then $X$ is a supermartingale. It
is a martingale if and only if $\mathbb{E}(X_t)=\mathbb{E}(X_0)$ for every $t\geq0$.
:::

:::{prf:proof}
Let $(\tau_n)$ localise $X$, and let $s\leq t$. Since $X_0$ is integrable,
$\mathbb{E}(X_{\min(\tau_n,t)}\mid\mathcal{F}_s)=X_{\min(\tau_n,s)}$. Fatou's lemma for conditional expectations
({prf:ref}`thm-conditional-expectation-nonnegative`(3)) gives

$$
\mathbb{E}(X_t\mid\mathcal{F}_s)\leq\liminf_{n\to\infty}X_{\min(\tau_n,s)}=X_s\quad\text{almost surely}.
$$

For $s=0$ it follows that $X_t$ is integrable, and so $X$ is a supermartingale. If $\mathbb{E}(X_t)=\mathbb{E}(X_0)$ for all $t$, then
the nonnegative variable $X_s-\mathbb{E}(X_t\mid\mathcal{F}_s)$ has the expectation $0$, and is $0$ almost surely. The converse is clear.
:::

:::{prf:definition} Processes of class (D) and of class (DL)
:label: def-processes-of-class-d

Let $X$ be a right-continuous adapted process. It is *of class (D)* if the family of the random variables $X_\tau$, for all stopping
times $\tau$ with values in $[0,\infty)$, is uniformly integrable. It is *of class (DL)* if for every $a\geq0$ the family of the random
variables $X_\tau$, for all stopping times $\tau$ with $\tau\leq a$, is uniformly integrable.
:::

:::{prf:theorem} Local martingales and uniform integrability
:label: thm-local-martingales-and-uniform-integrability

Let $X$ be a local martingale.

1. $X$ is a martingale if and only if it is of class (DL).
1. $X$ is a uniformly integrable martingale if and only if it is of class (D).
:::

:::{prf:proof}
Let $X$ be a martingale. If $\tau$ is a stopping time with $\tau\leq a$, then $X_\tau=\mathbb{E}(X_a\mid\mathcal{F}_\tau)$ by
{prf:ref}`thm-optional-sampling-continuous-time`(2). If $X$ is uniformly integrable and $X_\infty$ is its limit, then
$X_\tau=\mathbb{E}(X_\infty\mid\mathcal{F}_\tau)$ for every finite stopping time $\tau$, by the same theorem. The conditional
expectations of one integrable random variable form a uniformly integrable family
({prf:ref}`prop-uniform-integrability-of-conditional-expectations`). So $X$ is of class (DL), and of class (D) in the second case.

Let $X$ be of class (DL), let $(\tau_n)$ localise $X$, and let $s\leq t$. The variable $X_0$ is integrable, so
$X_{\min(\tau_n,s)}=\mathbb{E}(X_{\min(\tau_n,t)}\mid\mathcal{F}_s)$. The times $\min(\tau_n,s)$ and $\min(\tau_n,t)$ are stopping times of
at most $t$. For $n\to\infty$ the variables $X_{\min(\tau_n,t)}$ converge to $X_t$ almost surely, and they are uniformly integrable, so they
converge in $L^1(P)$ by {prf:ref}`thm-vitali-convergence`. The same holds for $s$. Conditional expectations are linear and monotone
({prf:ref}`prop-rules-for-conditional-expectations`) and hence continuous in $L^1(P)$, so $X_s=\mathbb{E}(X_t\mid\mathcal{F}_s)$, and $X$ is
a martingale. If $X$ is of class (D), then it is of class (DL), and the family of the variables $X_t$ is uniformly integrable, because
constants are stopping times.
:::

:::{prf:example} Local martingales that are not martingales
:label: ex-local-martingales-that-are-not-martingales

1. Let $B$ be a Brownian motion, and let $\xi$ be a random variable that is independent of $B$ and not integrable. Let $\mathcal{F}_t$ be
   generated by $\xi$ and the variables $B_s$ with $s\leq t$. Then $B$ is a martingale with respect to $(\mathcal{F}_t)$, and $\xi B$ is
   a continuous local martingale if the paths of $B$ are continuous ({prf:ref}`prop-rules-for-local-martingales`(1)). But
   $\mathbb{E}|\xi B_t|=\mathbb{E}|\xi|\,\mathbb{E}|B_t|=\infty$ for $t>0$, so $\xi B$ is not a martingale.
1. Also an integrable local martingale need not be a martingale. Let $B$ be a Brownian motion with the natural filtration
   $(\mathcal{F}_t)$, and let $\tau$ be the first time at which $B$ has the value $-1$, which is finite almost surely
   ({prf:ref}`cor-oscillation-of-brownian-motion`). We leave out an event of the probability $0$, such that $\tau<\infty$, $B_0=0$, and
   all paths of $B$ are continuous. We let the time run so fast that it reaches $\infty$ at the time $1$: for $0\leq t<1$ let

   $$
   u(t)=\frac t{1-t},\qquad X_t=B_{\min(\tau,u(t))},\qquad\mathcal{G}_t=\mathcal{F}_{u(t)},
   $$

   and for $t\geq1$ let $X_t=-1$ and $\mathcal{G}_t=\sigma(\bigcup_{s\geq0}\mathcal{F}_s)$. The process $X$ is adapted to
   $(\mathcal{G}_t)$ and continuous, because $X_t=-1$ as soon as $u(t)\geq\tau$. It is not a martingale, because $\mathbb{E}(X_0)=0$ and
   $\mathbb{E}(X_1)=-1$.

   But $X$ is a local martingale. Let $\rho_n$ be the first time at which $X$ has the value $n$, and $\kappa_n$ the first time at which $B$
   has this value; like $\tau$ they are stopping times ({prf:ref}`thm-hitting-times`(2)). Every path of $X$ is bounded, so $\rho_n=\infty$
   for large $n$. The process $Y_s=B_{\min(\tau,\kappa_n,s)}$ is a bounded martingale with respect to $(\mathcal{F}_s)$, so
   $Y_s=\mathbb{E}(B_{\min(\tau,\kappa_n)}\mid \mathcal{F}_s)$ for every $s$. We have $X_{\min(\rho_n,t)}=Y_{u(t)}$ for $t<1$ and
   $X_{\min(\rho_n,t)}=B_{\min(\tau,\kappa_n)}$ for $t\geq1$. So $X^{\rho_n}$ is a martingale. The process $1+X$ is a nonnegative local
   martingale and a supermartingale ({prf:ref}`prop-nonnegative-local-martingales`), but not a martingale.
:::

(sec-lm-limits)=
## Limits of continuous processes

:::{prf:definition} Uniform convergence on compact intervals in probability
:label: def-uniform-convergence-on-compacts-in-probability

Let $X$ and $X^1,X^2,\dots$ be right-continuous processes. The sequence $(X^n)$ converges to $X$ *uniformly on compact intervals in
probability* if for every $t\geq0$

$$
\sup_{0\leq s\leq t}|X^n_s-X_s|\to0\quad\text{in probability for }n\to\infty.
$$
:::

The supremum is a random variable, because it can be taken over $t$ and the rational numbers in $[0,t]$.

:::{prf:proposition} Limits of continuous processes and of continuous local martingales
:label: prop-limits-of-continuous-local-martingales

Let the filtration be complete, and let $X^1,X^2,\dots$ be continuous adapted processes such that for every $t\geq0$ the variables
$\sup_{s\leq t}|X^n_s-X^m_s|$ tend to $0$ in probability for $n,m\to\infty$.

1. There is a continuous adapted process $X$ to which $(X^n)$ converges uniformly on compact intervals in probability. It is unique up to
   indistinguishability. There is a subsequence whose paths converge to those of $X$ uniformly on every compact interval, almost surely.
1. If every $X^n$ is a local martingale, then $X$ is a local martingale.
:::

:::{prf:proof}
(1) There are numbers $n_1<n_2<\cdots$ such that $P(\sup_{s\leq k}|X^{n_{k+1}}_s-X^{n_k}_s|>2^{-k})\leq2^{-k}$ for every $k$. By the
Borel–Cantelli lemma ({prf:ref}`thm-borel-cantelli`) there is an event $N$ with $P(N)=0$ outside of which the paths of the processes
$X^{n_k}$ converge uniformly on every interval $[0,t]$. Let $X$ be the limit outside $N$, and let $X=0$ on $N$. All paths of $X$ are
continuous. Since the filtration is complete, $N\in\mathcal{F}_0$, and so $X$ is adapted. For $t\geq0$

$$
\sup_{s\leq t}|X^n_s-X_s|\leq\sup_{s\leq t}|X^n_s-X^{n_k}_s|+\sup_{s\leq t}|X^{n_k}_s-X_s|.
$$

For $n,k\to\infty$ both terms tend to $0$ in probability, and this is the convergence. If $X'$ is another limit, then
$\sup_{s\leq t}|X_s-X'_s|=0$ almost surely for every $t$.

(2) The sequence of the processes $X^n-X^n_0$ converges to $X-X_0$. So we can suppose that $X^n_0=0$ for all $n$, by
{prf:ref}`prop-rules-for-local-martingales`(1). We can pass to the subsequence of (1), and multiply all processes by the random variable
$1_{\Omega\setminus N}$, which is measurable with respect to $\mathcal{F}_0$. By the same rule the $X^n$ remain local martingales, and
now all paths converge uniformly on all compact intervals.

Let $S_t=\sup_n\sup_{s\leq t}|X^n_s|$. The functions $t\mapsto\sup_{s\leq t}|X^n_s|$ are continuous, and for $n\to\infty$ they converge
uniformly on compact intervals. So their supremum $S$ is finite and continuous, and it is adapted, with $S_0=0$. Therefore the times
$\rho_k=\inf\{t:S_t\geq k\}$ form a localising sequence ({prf:ref}`thm-hitting-times`(2)). The stopped processes $(X^n)^{\rho_k}$ are local
martingales and bounded by $k$, so they are martingales ({prf:ref}`prop-dominated-local-martingales`). For $n\to\infty$ they converge to
$X^{\rho_k}$, and by dominated convergence ({prf:ref}`thm-convergence-of-conditional-expectations`(1)) $X^{\rho_k}$ is a martingale. So
$(\rho_k)$ localises $X$.
:::

The assumption that the filtration is complete is needed in (1): the limit exists only outside an event of the probability $0$, and the
processes know this event at the time $0$ only if it belongs to $\mathcal{F}_0$.

:::{prf:theorem} Hilbert space of continuous martingales
:label: thm-hilbert-space-of-continuous-martingales

Let $\mathcal{M}^2$ be the set of the continuous martingales $M$ with $\sup_{t\geq0}\mathbb{E}(M_t^2)<\infty$, where indistinguishable
martingales are identified.

1. For $M\in\mathcal{M}^2$ the limit $M_\infty=\lim_{t\to\infty}M_t$ exists almost surely and in $L^2(P)$. We have
   $M_t=\mathbb{E}(M_\infty\mid\mathcal{F}_t)$ for every $t$, and

   $$
   \mathbb{E}(M_\infty^2)=\sup_{t\geq0}\mathbb{E}(M_t^2),\qquad\mathbb{E}\Bigl(\sup_{t\geq0}M_t^2\Bigr)\leq4\,\mathbb{E}(M_\infty^2).
   $$
1. If the filtration is complete, then $\mathcal{M}^2$ with the scalar product $\langle M,N\rangle=\mathbb{E}(M_\infty N_\infty)$ is a
   Hilbert space, and the martingales $M\in\mathcal{M}^2$ with $M_0=0$ form a closed subspace.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-lp-inequality-continuous-time` with $p=2$ the variable $S=\sup_t|M_t|$ satisfies
$\mathbb{E}(S^2)\leq4\sup_t\mathbb{E}(M_t^2)<\infty$. So the variables $M_t$ are dominated by the integrable variable $S$, and they are
uniformly integrable. By {prf:ref}`thm-uniformly-integrable-martingales-continuous-time` the limit $M_\infty$ exists almost surely, and
$M_t=\mathbb{E}(M_\infty\mid\mathcal{F}_t)$. Since $(M_t-M_\infty)^2\leq4S^2$, the convergence holds in $L^2(P)$. So
$\mathbb{E}(M_\infty^2)=\lim_t\mathbb{E}(M_t^2)$, and this is the supremum, because $\mathbb{E}(M_t^2)$ is nondecreasing in $t$.

(2) The form is bilinear and symmetric, and $\langle M,M\rangle=0$ implies $\sup_t|M_t|=0$ almost surely by (1). Let $(M^n)$ be a Cauchy
sequence. By (1), applied to $M^n-M^m$,

$$
\mathbb{E}\Bigl(\sup_{t\geq0}|M^n_t-M^m_t|^2\Bigr)\leq4\,\|M^n-M^m\|^2\to0\qquad(n,m\to\infty).
$$

By {prf:ref}`prop-limits-of-continuous-local-martingales`(1) the sequence converges to a continuous adapted process $M$ uniformly on compact
intervals in probability. For every $t$ the sequence $(M^n_t)$ is a Cauchy sequence in $L^2(P)$, so $M_t$ is its limit in $L^2(P)$. Since
conditional expectations are continuous in $L^1(P)$ ({prf:ref}`prop-rules-for-conditional-expectations`), $M$ is a martingale. For a given
$\varepsilon>0$ let $n$ be so large that $\|M^n-M^m\|\leq\varepsilon$ for all $m\geq n$. Then
$\mathbb{E}((M^n_t-M_t)^2)=\lim_m\mathbb{E}((M^n_t-M^m_t)^2)\leq\varepsilon^2$ for every $t$. So $M\in\mathcal{M}^2$ and
$\|M^n-M\|\leq\varepsilon$. The last claim follows, because $M\mapsto M_0$ is a continuous linear map from $\mathcal{M}^2$ to $L^2(P)$.
:::

(sec-lm-semimartingales)=
## Finite variation and semimartingales

:::{prf:definition} Continuous semimartingale
:label: def-continuous-semimartingale

1. A continuous adapted process $A$ is *of finite variation* if each of its paths is of bounded variation on every interval $[0,t]$.
1. A *continuous semimartingale* is a process $X$ of the form $X=M+A$ with a continuous local martingale $M$ and a continuous adapted
   process $A$ of finite variation with $A_0=0$.
:::

If $A$ is as in (1), then the variation $V_t=V(A;[0,t])$ of its paths is a continuous nondecreasing function of $t$
({prf:ref}`thm-limits-of-functions-of-bounded-variation`(2)). Since $A$ is continuous,

$$
V_t=\sup_{n}\sum_{k=0}^{\infty}\bigl|A_{\min(t,(k+1)2^{-n})}-A_{\min(t,k2^{-n})}\bigr|,
$$

so the process $(V_t)$ is adapted.

:::{prf:theorem} Continuous local martingales of finite variation
:label: thm-continuous-local-martingales-of-finite-variation

Let $X$ be a continuous local martingale. Suppose that almost every path of $X$ is of bounded variation on every interval $[0,t]$. Then
almost surely $X_t=X_0$ for all $t\geq0$.
:::

:::{prf:proof}
We can suppose that $X_0=0$. Leaving out an event of the probability $0$, we can also suppose that every path is of bounded variation on
every interval $[0,t]$; the exceptional set is an event, because the variation on $[0,t]$ is the supremum of a sequence of random
variables. Let $V_t$ be the variation on $[0,t]$. As we saw after {prf:ref}`def-continuous-semimartingale`, $V$ is a continuous adapted
process with $V_0=0$. So the times $\sigma_n=\inf\{t:V_t\geq n\}$ form a localising sequence. We fix $n$ and $t$, and let
$M=X^{\sigma_n}$. This is a local martingale with $|M_s|\leq V_{\min(\sigma_n,s)}\leq n$, so it is a martingale
({prf:ref}`prop-dominated-local-martingales`), and its variation on $[0,t]$ is at most $n$.

Let $0=t_0<\dots<t_k=t$ be the partition of $[0,t]$ into $k$ intervals of the same length. Since $M$ is a martingale with $M_0=0$, the
increments over these intervals are orthogonal in $L^2(P)$, and

$$
\mathbb{E}(M_t^2)=\mathbb{E}\sum_{i=1}^k(M_{t_i}-M_{t_{i-1}})^2\leq n\,\mathbb{E}\max_{1\leq i\leq k}|M_{t_i}-M_{t_{i-1}}|.
$$

The maximum is at most $2n$, and for $k\to\infty$ it tends to $0$ for every path, because the paths are uniformly continuous on $[0,t]$.
So $\mathbb{E}(M_t^2)=0$ by dominated convergence, and $X_{\min(\sigma_n,t)}=0$ almost surely. For $n\to\infty$ it follows that $X_t=0$
almost surely for every $t$, and since $X$ is continuous, almost surely $X_t=0$ for all $t$.
:::

:::{prf:proposition} Decomposition of a continuous semimartingale
:label: prop-decomposition-of-continuous-semimartingales

1. Let $M$ and $M'$ be continuous local martingales, and let $A$ and $A'$ be continuous adapted processes of finite variation with
   $A_0=A'_0=0$. If $M+A$ and $M'+A'$ are indistinguishable, then $M$ and $M'$ are indistinguishable, and so are $A$ and $A'$.
1. Linear combinations of continuous semimartingales are continuous semimartingales. If $X=M+A$ is a continuous semimartingale and $\tau$
   is a stopping time, then $X^\tau=M^\tau+A^\tau$ is one, too.
:::

:::{prf:proof}
(1) The process $M-M'$ is a continuous local martingale, and it is indistinguishable from $A'-A$, which is of finite variation. Its
initial value is $0$ almost surely. By {prf:ref}`thm-continuous-local-martingales-of-finite-variation` almost surely $M_t=M'_t$ for all
$t$.

(2) This follows from {prf:ref}`prop-rules-for-local-martingales`. The stopped process $A^\tau$ is adapted by
{prf:ref}`prop-measurability-of-stopped-processes`, and its paths are of finite variation.
:::

% history

Itô and Watanabe introduced local martingales in 1965, for the multiplicative functionals of a Markov process: a process is a local
martingale if it becomes a martingale when it is stopped at times $T_n$ that increase to $\infty$ and are finite almost surely (p. 16 of
{cite}`ItoWatanabe1965`). Kallenberg names their paper as the source of the localisation in the theory of stochastic integrals (p. 870 of
{cite}`Kallenberg2021`). Meyer's second lecture of 1967 on stochastic integrals requires that the stopped martingales are uniformly
integrable. In this setting it proves items (2), (3), and (4) of {prf:ref}`prop-rules-for-local-martingales`, and it defines
semimartingales, for which it names Fisk, who called them quasimartingales; the part of finite variation is there of locally integrable
variation. It also remarks, without a proof, that for a local martingale $X$ and a stopping time $\tau$ the process $X^\tau$ is a uniformly
integrable martingale if and only if it is of class (D) (pp. 95–97 and 107 of {cite}`Meyer1967II`). Doléans-Dade and Meyer developed the
theory in 1970. They, too, require uniformly integrable martingales, observe that the study of continuous local martingales is reduced to
that of bounded martingales by the times at which $|M_t|\geq n$, and define semimartingales without any condition of integrability (pp.
92–93 of {cite}`DoleansDadeMeyer1970`). In these definitions the initial value is integrable. Karatzas and Shreve let it be $0$ (Definition
1.5.15, p. 36 of {cite}`KaratzasShreve1991`), and Pham requires martingales $X^{\tau_n}$ (Definition 1.1.8, p. 7 of {cite}`Pham2009`). The
definition above, which allows every initial value, is that of Kallenberg and Pascucci.

The text follows Pascucci's course (Sections 8.4 and 9.3 of {cite}`Pascucci2024`) and Kallenberg (pp. 396–398 of {cite}`Kallenberg2021`).
Meyer, Kallenberg, and Pascucci assume in this theory that the filtration is right-continuous and complete, and so do Karatzas and Shreve;
the proofs above say where completeness is used. In {prf:ref}`prop-rules-for-local-martingales`(4) maxima of stopping times, which Meyer
uses, too, take the place of Kallenberg's infima, which in general are stopping times only for right-continuous filtrations. Karatzas and
Shreve define processes of class D and of class DL (Definition 1.4.8, p. 24 of {cite}`KaratzasShreve1991`), and leave it as an exercise that
a local martingale of class DL is a martingale, and that a nonnegative local martingale is a supermartingale (Problem 1.5.19, p. 36 of
{cite}`KaratzasShreve1991`). They prove the completeness of the space of the continuous square-integrable martingales in the topology of
convergence on bounded intervals (Proposition 1.5.23, pp. 37–38 of {cite}`KaratzasShreve1991`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. Mathlib defines localising sequences and local properties of
processes in the file `Mathlib/Probability/Process/LocalProperty.lean`, and a local martingale is a process that has the property of
being a martingale locally. There the stopped processes are multiplied by the indicator function of the event that the stopping time is
positive, so that no condition is made on the initial value. The results on local martingales, class (D), and finite variation are in the
directory `TauCeti/Probability/Martingale`, in files by the Tau Ceti contributors. The theorem on continuous local martingales of finite
variation is there for martingales with bounded increments. Continuous semimartingales were not found in these libraries.
