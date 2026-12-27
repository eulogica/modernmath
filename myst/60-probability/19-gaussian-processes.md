(sec-gaussian-processes)=
# Gaussian processes and independent increments

A Gaussian process is a family of real random variables all of whose finite linear combinations are normally distributed. The joint
distribution of such a family is determined by the expectations and the covariances of its members, and every positive semidefinite
function occurs as a covariance function. Among these processes are those with independent increments, whose changes over disjoint
intervals of time are independent. This page treats the distributions of processes, Gaussian processes, and processes with independent
increments. The paths of a process are not determined by the finite-dimensional distributions, and their continuity is the subject of
[](#sec-kolmogorov-continuity-theorem).

This page contains, as its main results, the existence of Gaussian processes with a given mean function and a given covariance function
({prf:ref}`thm-existence-of-gaussian-processes`); the criterion for the independence of the parts of a Gaussian process
({prf:ref}`thm-independence-in-gaussian-processes`); the characterisation of the Gaussian processes with independent increments
({prf:ref}`thm-gaussian-processes-with-independent-increments`); and the construction of processes with stationary independent
increments from convolution semigroups ({prf:ref}`thm-processes-from-convolution-semigroups`).

It also contains the definitions of finite-dimensional distributions and of modifications
({prf:ref}`def-finite-dimensional-distributions`), which are compared in {prf:ref}`prop-comparison-of-processes` and in an
example ({prf:ref}`ex-modification-with-discontinuous-paths`); the definition of Gaussian processes
({prf:ref}`def-gaussian-process`) with the rules for them ({prf:ref}`prop-rules-for-gaussian-processes`) and examples such as
white noise and the Brownian bridge ({prf:ref}`ex-covariance-functions`); and processes with independent increments
({prf:ref}`def-independent-increments`), the rules for them ({prf:ref}`prop-rules-for-independent-increments`), and the
Poisson process as an example ({prf:ref}`ex-poisson-and-gamma-processes`).

**Conventions.** Let $T$ be a set and $E$ a measurable space. A *process* with the index set $T$ and with values in $E$ is a
family $X=(X_t)_{t\in T}$ of random variables $X_t\colon\Omega\to E$ on a probability space $(\Omega,\mathcal{F},P)$. For
$T=\mathbb{N}=\{0,1,2,\dots\}$ and $T=[0,\infty)$ these are the stochastic processes of {prf:ref}`def-adapted-process`. A process is
*real* if $E=\mathbb{R}$. If a statement mentions two processes, they may live on different probability spaces, unless it says
otherwise. We write $\delta_x$ for the point mass at $x$.

(sec-gp-distributions)=
## Finite-dimensional distributions

:::{prf:definition} Finite-dimensional distributions and modifications
:label: def-finite-dimensional-distributions

Let $X$ and $Y$ be processes with the index set $T$ and with values in $E$.

1. The map $\omega\mapsto(X_t(\omega))_{t\in T}$ from $\Omega$ to $E^T$ is measurable with respect to the product $\sigma$-algebra. Its
   distribution, a probability measure on $E^T$, is the *law* of $X$. The distributions of the random variables $(X_t)_{t\in J}$ with
   values in $E^J$, where $J$ is a finite subset of $T$, are the *finite-dimensional distributions* of $X$.
1. Let $X$ and $Y$ be defined on the same probability space. Then $Y$ is a *modification* of $X$ if $X_t=Y_t$ almost surely for
   every $t\in T$. The processes $X$ and $Y$ are *indistinguishable* if almost every $\omega\in\Omega$ satisfies
   $X_t(\omega)=Y_t(\omega)$ for all $t\in T$ at once.
:::

:::{prf:proposition} Comparison of processes
:label: prop-comparison-of-processes

Let $X$ and $Y$ be processes with the index set $T$ and with values in $E$.

1. $X$ and $Y$ have the same law if and only if they have the same finite-dimensional distributions.
1. Indistinguishable processes are modifications of each other. If $Y$ is a modification of $X$, then $X$ and $Y$ have the same law.
1. Let $Y$ be a modification of $X$. Then $X$ and $Y$ are indistinguishable in each of the following cases: $T$ is countable; or $E$ is
   a Hausdorff space with its Borel sets, $T$ is a separable topological space, and almost all paths of $X$ and $Y$ are continuous; or $E$
   is a Hausdorff space with its Borel sets, $T=[0,\infty)$, and almost all paths of $X$ and $Y$ are continuous from the right.
:::

:::{prf:proof}
(1) The finite-dimensional distributions are images of the law. Conversely, the sets $\{x\in E^T:(x_t)_{t\in J}\in B\}$, where
$J\subseteq T$ is finite and $B\subseteq E^J$ is measurable, form a $\pi$-system that generates the product $\sigma$-algebra. If the
finite-dimensional distributions agree, then the two laws agree on this $\pi$-system, and they are equal by
{prf:ref}`thm-uniqueness-of-measures`.

(2) The first claim is clear. If $Y$ is a modification of $X$ and $J\subseteq T$ is finite, then $(X_t)_{t\in J}=(Y_t)_{t\in J}$ almost
surely. So the finite-dimensional distributions agree, and (1) applies.

(3) Let $D\subseteq T$ be countable. Outside a null set we have $X_t(\omega)=Y_t(\omega)$ for all $t\in D$. This is the claim if $T$ is
countable. In the second case let $D$ be dense. If the paths of $\omega$ are continuous, then the set of all $t$ with
$X_t(\omega)=Y_t(\omega)$ is closed, since $E$ is a Hausdorff space, and it contains $D$. In the third case let $D$ be the set of the
rational numbers in $[0,\infty)$. Every $t\geq0$ is the limit of a sequence of numbers $t_n>t$ in $D$, and so $X_t(\omega)$ and
$Y_t(\omega)$ are limits of the same sequence.
:::

:::{prf:example} A modification with discontinuous paths
:label: ex-modification-with-discontinuous-paths

Let $U$ be a random variable that is uniformly distributed on $[0,1]$. For $t\in[0,1]$ let $X_t=0$, and let $Y_t=1$ if $U=t$ and $Y_t=0$
otherwise. Since $P(U=t)=0$ for every $t$, the process $Y$ is a modification of $X$, and the two processes have the same law. But no
$\omega$ satisfies $X_t(\omega)=Y_t(\omega)$ for all $t\in[0,1]$. All paths of $X$ are continuous, and no path of $Y$ is. So the
finite-dimensional distributions do not determine whether the paths of a process are continuous.
:::

(sec-gp-gaussian)=
## Gaussian processes

:::{prf:definition} Gaussian processes
:label: def-gaussian-process

A real process $X=(X_t)_{t\in T}$ is *Gaussian* if every finite linear combination $\sum_{t\in J}a_tX_t$, with $J\subseteq T$ finite
and $a_t\in\mathbb{R}$, has a normal distribution. In other words, the random vector $(X_t)_{t\in J}$ is Gaussian for every finite set
$J\subseteq T$. The *mean function* and the *covariance function* of $X$ are

$$
t\mapsto\mathbb{E}(X_t)\qquad\text{and}\qquad(s,t)\mapsto\operatorname{Cov}(X_s,X_t).
$$

The process $X$ is *centred* if $\mathbb{E}(X_t)=0$ for every $t\in T$.
:::

The normal distributions with the variance $0$, which are the point masses, are included.

:::{prf:proposition} Rules for Gaussian processes
:label: prop-rules-for-gaussian-processes

Let $X=(X_t)_{t\in T}$ be a Gaussian process with the mean function $m$ and the covariance function $c$.

1. If $X'$ is a Gaussian process with the index set $T$, the mean function $m$, and the covariance function $c$, then $X$ and $X'$ have
   the same law.
1. If a real process $Y$ has the same finite-dimensional distributions as $X$, for example if $Y$ is a modification of $X$, then $Y$ is
   Gaussian with the mean function $m$ and the covariance function $c$.
1. Let $S$ be a set, and for every $s\in S$ let $Y_s=b_s+\sum_{t\in J_s}a_{s,t}X_t$ with a finite set $J_s\subseteq T$ and real numbers
   $b_s$ and $a_{s,t}$. Then $(Y_s)_{s\in S}$ is a Gaussian process. In particular $(X_{f(s)})_{s\in S}$ is Gaussian for every map
   $f\colon S\to T$, and $(b(t)+a(t)X_t)_{t\in T}$ is Gaussian for all functions $a,b\colon T\to\mathbb{R}$.
1. Let $S$ be a set, and let $Y^{(n)}$, for $n\in\mathbb{N}$, be Gaussian processes with the index set $S$ on the same probability
   space. If $Y^{(n)}_s\to Y_s$ in probability for every $s\in S$, then $(Y_s)_{s\in S}$ is a Gaussian process. Its mean function and its
   covariance function are the pointwise limits of the mean functions and the covariance functions of the processes $Y^{(n)}$.
:::

:::{prf:proof}
(1) For a finite set $J\subseteq T$ the random vectors $(X_t)_{t\in J}$ and $(X'_t)_{t\in J}$ are Gaussian with the same expectation and
the same covariance matrix. By {prf:ref}`thm-multivariate-normal-distributions`(1) they have the same distribution. So the claim
follows from {prf:ref}`prop-comparison-of-processes`(1).

(2) The distribution of a linear combination of the $Y_t$ with $t\in J$, the expectations, and the covariances depend only on the
finite-dimensional distributions.

(3) A finite linear combination of the $Y_s$ is the sum of a constant and of a finite linear combination of the $X_t$. So it has a normal
distribution by {prf:ref}`prop-rules-for-normal-distributions`(3).

(4) Every finite linear combination of the $Y^{(n)}_s$ converges in probability to the same linear combination of the $Y_s$. So for the
first claim it suffices to show the following: if $Z_n$ has the distribution $N(m_n,v_n)$ and $Z_n\to Z$ in probability, then the
sequences $(m_n)$ and $(v_n)$ converge, and $Z$ has the distribution $N(\lim m_n,\lim v_n)$. The characteristic functions
$e^{im_nu-v_nu^2/2}$ of $Z_n$ converge to the characteristic function $\varphi$ of $Z$ at every $u\in\mathbb{R}$. Since $\varphi$ is
continuous and $\varphi(0)=1$, there is a $u>0$ with $\varphi(u)\neq0$. So $e^{-v_nu^2/2}$ converges to $|\varphi(u)|>0$, and $v_n$
converges to a number $v\geq0$. The sequence $(m_n)$ is bounded. Indeed, if $m_n\to\infty$ along a subsequence, then
$P(Z\geq m_n-1)\geq P(Z_n\geq m_n)-P(|Z_n-Z|>1)\geq\frac12-P(|Z_n-Z|>1)$, and the right-hand side tends to $\frac12$ while the left-hand
side tends to $0$. The case $m_n\to-\infty$ is analogous. If a subsequence of $(m_n)$ converges to $m$, then $\varphi(u)=e^{imu-vu^2/2}$
for all $u$. So $Z$ has the distribution $N(m,v)$, and $m=\mathbb{E}(Z)$ does not depend on the subsequence. Hence $m_n\to m$. The claim
on the covariances follows from $4\operatorname{Cov}(Y_s,Y_t)=\operatorname{Var}(Y_s+Y_t)-\operatorname{Var}(Y_s-Y_t)$.
:::

:::{prf:theorem} Existence of Gaussian processes
:label: thm-existence-of-gaussian-processes

1. Let $X=(X_t)_{t\in T}$ be a real process with square integrable $X_t$. Then its covariance function, with the values
   $c(s,t)=\operatorname{Cov}(X_s,X_t)$ for $s,t\in T$, is positive semidefinite, that is, $c(s,t)=c(t,s)$ and
   $\sum_{s,t\in J}a_sa_tc(s,t)\geq0$ for every finite set $J\subseteq T$ and all real numbers $a_t$.
1. Let $m\colon T\to\mathbb{R}$ be a function, and let $c\colon T\times T\to\mathbb{R}$ be a positive semidefinite function. Then there
   is a Gaussian process with the index set $T$, the mean function $m$, and the covariance function $c$, and its law is unique.
:::

:::{prf:proof}
(1) The sum is $\operatorname{Var}\big(\sum_{t\in J}a_tX_t\big)$.

(2) For a finite set $J\subseteq T$ let $\mu_J$ be the normal distribution on $\mathbb{R}^J$ with the expectation $(m(t))_{t\in J}$ and
the covariance matrix $(c(s,t))_{s,t\in J}$, which exists by {prf:ref}`thm-multivariate-normal-distributions`(1). Let $J\subseteq K$.
The image of $\mu_K$ under the projection $\mathbb{R}^K\to\mathbb{R}^J$ is $\mu_J$ by item (2) of the same theorem. So the measures
$\mu_J$ form a projective family, and by Kolmogorov's extension theorem ({prf:ref}`thm-kolmogorov-extension`) there is a probability
measure $\mu$ on $\mathbb{R}^T$ whose image in $\mathbb{R}^J$ is $\mu_J$ for every finite set $J\subseteq T$. On the probability space
$(\mathbb{R}^T,\mu)$ let $X_t$ be the coordinate $x\mapsto x_t$. This is a process with the required properties. The law is unique by
{prf:ref}`prop-rules-for-gaussian-processes`(1).
:::

:::{prf:theorem} Independence in Gaussian processes
:label: thm-independence-in-gaussian-processes

Let $X=(X_t)_{t\in T}$ be a Gaussian process, and let $(T_k)_{k\in K}$ be a family of disjoint nonempty subsets of $T$. The families
$(X_t)_{t\in T_k}$, for $k\in K$, are independent if and only if $\operatorname{Cov}(X_s,X_t)=0$ for all $s\in T_j$ and $t\in T_k$ with
$j\neq k$.
:::

:::{prf:proof}
If the families are independent, then $X_s$ and $X_t$ are independent for $s\in T_j$ and $t\in T_k$ with $j\neq k$. So their covariance is
$0$ by {prf:ref}`thm-expectation-of-independent-product`. Conversely, let all these covariances be $0$. The events
$\{(X_t)_{t\in J}\in B\}$, where $J\subseteq T_k$ is finite and $B\subseteq\mathbb{R}^J$ is a Borel set, form a $\pi$-system that
generates the $\sigma$-algebra of the family $(X_t)_{t\in T_k}$. By {prf:ref}`thm-independent-pi-systems` it suffices to show that the
random vectors $(X_t)_{t\in J_1},\dots,(X_t)_{t\in J_n}$ are independent whenever $J_i$ is a finite subset of $T_{k_i}$ with distinct
indices $k_1,\dots,k_n\in K$. These vectors are jointly Gaussian. For $i\neq j$ the covariance of a linear combination of the $X_s$ with
$s\in J_i$ and a linear combination of the $X_t$ with $t\in J_j$ is a linear combination of numbers $\operatorname{Cov}(X_s,X_t)=0$. So
the vectors are independent by {prf:ref}`thm-independence-of-gaussian-variables`(2).
:::

:::{prf:example} Covariance functions
:label: ex-covariance-functions

The following functions are positive semidefinite. So each of them is the covariance function of a centred Gaussian process.

1. Let $T$ be any set, and let $c(s,t)=1$ if $s=t$ and $c(s,t)=0$ otherwise. By {prf:ref}`thm-independence-in-gaussian-processes`
   the variables $X_t$ are independent, and each of them has a standard normal distribution. For $T=\mathbb{N}$ this process is called
   *Gaussian white noise*.
1. Let $T$ be a real Hilbert space, and let $c(g,h)=\langle g,h\rangle$. This function is positive semidefinite, since
   $\sum_{g,h\in J}a_ga_h\langle g,h\rangle$ is the square of the norm of $\sum_{g\in J}a_gg$. The process $(X_h)_{h\in T}$ is the
   *isonormal process* of $T$. For $a,b\in\mathbb{R}$ and $g,h\in T$ the variance of $X_{ag+bh}-aX_g-bX_h$ is $0$, and so
   $X_{ag+bh}=aX_g+bX_h$ almost surely.
1. Let $T=[0,\infty)$ and $c(s,t)=\min(s,t)$. This is the inner product of the indicator functions of $[0,s]$ and $[0,t]$ in
   $L^2([0,\infty))$. So an isonormal process on $L^2([0,\infty))$ gives a process $B$ with this covariance function, where $B_t$ is the
   variable of the indicator function of $[0,t]$. With continuous paths it is a Brownian motion, the subject of
   [](#sec-brownian-motion).
1. Let $T=[0,1]$ and $c(s,t)=\min(s,t)-st$. If $B$ is as in (3), then $(B_t-tB_1)_{t\in[0,1]}$ has this covariance function. A process
   with this covariance function and with continuous paths is a *Brownian bridge*.
1. Let $T=\mathbb{R}$ and $c(s,t)=e^{-|s-t|}$. If $B$ is as in (3), then $(e^{-t}B_{e^{2t}})_{t\in\mathbb{R}}$ has this covariance
   function, since $e^{-s-t}\min(e^{2s},e^{2t})=e^{-|s-t|}$. A process with this covariance function and with continuous paths is a
   *stationary Ornstein–Uhlenbeck process*.
:::

(sec-gp-increments)=
## Independent increments

From here on the index set $T$ is $\mathbb{N}$ or $[0,\infty)$.

:::{prf:definition} Processes with independent increments
:label: def-independent-increments

A real process $X=(X_t)_{t\in T}$ has *independent increments* if the random variables

$$
X_{t_1}-X_{t_0},\ X_{t_2}-X_{t_1},\ \dots,\ X_{t_n}-X_{t_{n-1}}
$$

are independent for all $n\geq1$ and all $t_0\leq t_1\leq\dots\leq t_n$ in $T$. It has *stationary increments* if for all $s,t\in T$
the random variables $X_{s+t}-X_s$ and $X_t-X_0$ have the same distribution.
:::

:::{prf:proposition} Rules for processes with independent increments
:label: prop-rules-for-independent-increments

Let $X=(X_t)_{t\in T}$ be a real process with $X_0=0$ almost surely, and let $(\mathcal{F}_t)_{t\in T}$ be its natural filtration.

1. $X$ has independent increments if and only if $X_t-X_s$ is independent of $\mathcal{F}_s$ for all $s\leq t$ in $T$.
1. Let $X$ have independent increments, and let $Y=(Y_t)_{t\in T}$ be a process with independent increments and with $Y_0=0$ almost
   surely. If $X_t-X_s$ and $Y_t-Y_s$ have the same distribution for all $s\leq t$, then $X$ and $Y$ have the same law.
1. Let $X$ have independent increments, and let every $X_t$ be integrable with $\mathbb{E}(X_t)=0$. Then $X$ is a martingale with
   respect to $(\mathcal{F}_t)_{t\in T}$.
1. Let $X$ have independent increments, let every $X_t$ be square integrable, and let $v(t)=\operatorname{Var}(X_t)$. Then
   $\operatorname{Cov}(X_s,X_t)=v(\min(s,t))$ for all $s,t\in T$, and $v$ is nondecreasing. If moreover $\mathbb{E}(X_t)=0$ for every $t$,
   then $(X_t^2-v(t))_{t\in T}$ is a martingale with respect to $(\mathcal{F}_t)_{t\in T}$.
:::

:::{prf:proof}
(1) Let $X$ have independent increments, and let $s\leq t$. For $0=u_0\leq u_1\leq\dots\leq u_n=s$ the vector $(X_{u_0},\dots,X_{u_n})$ is
almost surely equal to a measurable function of the vector of the increments $X_{u_i}-X_{u_{i-1}}$, and these increments and $X_t-X_s$ are
independent. So the events $\{(X_{u_0},\dots,X_{u_n})\in B\}$ with Borel sets $B$ are independent of $X_t-X_s$
({prf:ref}`prop-independent-blocks`). They form a $\pi$-system that generates $\mathcal{F}_s$, and the claim follows from
{prf:ref}`thm-independent-pi-systems`. Conversely, let the condition hold, let $t_0\leq\dots\leq t_n$, and let $B_1,\dots,B_n$ be Borel
sets. The event $A$ that $X_{t_i}-X_{t_{i-1}}\in B_i$ for all $i<n$ belongs to $\mathcal{F}_{t_{n-1}}$. So
$P(A\cap\{X_{t_n}-X_{t_{n-1}}\in B_n\})=P(A)\,P(X_{t_n}-X_{t_{n-1}}\in B_n)$, and the claim follows by induction on $n$.

(2) For $0=t_0\leq t_1\leq\dots\leq t_n$ the vector $(X_{t_1},\dots,X_{t_n})$ is almost surely the image of the vector of the increments
$X_{t_i}-X_{t_{i-1}}$ under a linear map, and the distribution of the latter vector is the product of the distributions of the increments.
The same holds for $Y$. So $X$ and $Y$ have the same finite-dimensional distributions, and
{prf:ref}`prop-comparison-of-processes`(1) applies.

(3) For $s\leq t$ the variable $X_t-X_s$ is independent of $\mathcal{F}_s$ by (1). So
$\mathbb{E}(X_t-X_s\mid\mathcal{F}_s)=\mathbb{E}(X_t-X_s)=0$ by {prf:ref}`prop-conditional-expectation-independence`.

(4) Let $s\leq t$. By (1) the variables $X_s$ and $X_t-X_s$ are independent. So $v(t)=v(s)+\operatorname{Var}(X_t-X_s)$ by
{prf:ref}`thm-variance-of-sums`, and $\operatorname{Cov}(X_s,X_t)=\operatorname{Var}(X_s)+\operatorname{Cov}(X_s,X_t-X_s)=v(s)$. If the
expectations are $0$, then

$$
\begin{gathered}
\mathbb{E}(X_t^2-X_s^2\mid\mathcal{F}_s)=\mathbb{E}((X_t-X_s)^2\mid\mathcal{F}_s)+2X_s\,\mathbb{E}(X_t-X_s\mid\mathcal{F}_s)\\
=\mathbb{E}((X_t-X_s)^2)=v(t)-v(s),
\end{gathered}
$$

by {prf:ref}`thm-pull-out-property`, by (1), and by (3).
:::

:::{prf:theorem} Gaussian processes with independent increments
:label: thm-gaussian-processes-with-independent-increments

Let $X=(X_t)_{t\in T}$ be a real process with $X_0=0$ almost surely.

1. If $X$ has independent increments and every $X_t$ has a normal distribution, then $X$ is a Gaussian process.
1. Let $X$ be a Gaussian process. It has independent increments if and only if $\operatorname{Cov}(X_s,X_t)=\operatorname{Var}(X_s)$
   for all $s\leq t$ in $T$.
:::

:::{prf:proof}
(1) Let $m(t)=\mathbb{E}(X_t)$ and $v(t)=\operatorname{Var}(X_t)$, and let $s\leq t$. By
{prf:ref}`prop-rules-for-independent-increments` the variables $X_s$ and $X_t-X_s$ are independent, and $v(s)\leq v(t)$. So the
characteristic function $\varphi$ of $X_t-X_s$ satisfies $e^{im(s)u-v(s)u^2/2}\varphi(u)=e^{im(t)u-v(t)u^2/2}$ for $u\in\mathbb{R}$, that
is,

$$
\varphi(u)=e^{i(m(t)-m(s))u-(v(t)-v(s))u^2/2}.
$$

By {prf:ref}`thm-uniqueness-characteristic-functions` the increment $X_t-X_s$ has a normal distribution. For
$0=t_0\leq t_1\leq\dots\leq t_n$ the increments $X_{t_i}-X_{t_{i-1}}$ are independent with normal distributions, and so they are jointly
Gaussian ({prf:ref}`thm-independence-of-gaussian-variables`(1)). Every linear combination of $X_{t_1},\dots,X_{t_n}$ is almost surely a
linear combination of them, and so it has a normal distribution.

(2) If $X$ has independent increments, then the equation holds by {prf:ref}`prop-rules-for-independent-increments`(4). Conversely,
let it hold, and let $s\leq t\leq u\leq v$. Then

$$
\operatorname{Cov}(X_t-X_s,X_v-X_u)=\operatorname{Var}(X_t)-\operatorname{Var}(X_t)-\operatorname{Var}(X_s)+\operatorname{Var}(X_s)=0.
$$

So for $t_0\leq\dots\leq t_n$ the increments $X_{t_i}-X_{t_{i-1}}$ are uncorrelated. They are jointly Gaussian, and so they are
independent by {prf:ref}`thm-independence-of-gaussian-variables`(2).
:::

:::{prf:theorem} Processes from convolution semigroups
:label: thm-processes-from-convolution-semigroups

1. Let $X=(X_t)_{t\geq0}$ be a real process with stationary independent increments and with $X_0=0$ almost surely, and let $\mu_t$ be
   the distribution of $X_t$. Then $\mu_0=\delta_0$, and $\mu_s*\mu_t=\mu_{s+t}$ for all $s,t\geq0$.
1. Let $(\mu_t)_{t\geq0}$ be a family of probability measures on $\mathbb{R}$ with $\mu_0=\delta_0$ and $\mu_s*\mu_t=\mu_{s+t}$ for all
   $s,t\geq0$. Then there is a process as in (1) for which $X_t$ has the distribution $\mu_t$ for every $t\geq0$, and its law is unique.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-independent-increments`(1) the variable $X_{s+t}$ is the sum of the independent variables $X_s$ and
$X_{s+t}-X_s$, and the second one has the distribution $\mu_t$.

(2) Let $J=\{t_1,\dots,t_n\}$ with $0\leq t_1<\dots<t_n$, and let $t_0=0$. Let $\xi_1,\dots,\xi_n$ be independent random variables such
that $\xi_i$ has the distribution $\mu_{t_i-t_{i-1}}$, for example the coordinates on a product space, and let $\mu_J$ be the distribution
on $\mathbb{R}^J$ of the vector with the components $\xi_1+\dots+\xi_i$ for $1\leq i\leq n$. These measures form a projective family. It
suffices to compare $\mu_K$ and $\mu_J$ if $J$ is obtained from $K$ by omitting one element $t_i$. If $t_i$ is the largest element of $K$,
this is clear. Otherwise the two variables $\xi_i$ and $\xi_{i+1}$ for $K$ are replaced by one variable for $J$ with the distribution
$\mu_{t_{i+1}-t_{i-1}}=\mu_{t_i-t_{i-1}}*\mu_{t_{i+1}-t_i}$, which is the distribution of $\xi_i+\xi_{i+1}$.

By {prf:ref}`thm-kolmogorov-extension` there is a probability measure on $\mathbb{R}^{[0,\infty)}$ with the finite-dimensional
distributions $\mu_J$. Let $X_t$ be the coordinates. Then $X_t$ has the distribution $\mu_t$. For $0\leq t_0'<t_1<\dots<t_n$ the
definition of $\mu_J$ with $J=\{t_0',t_1,\dots,t_n\}$ says that the increments of $X$ between these times are independent and that they
have the distributions $\mu_{t_1-t_0'},\mu_{t_2-t_1},\dots$. Increments between equal times are $0$. So $X$ has stationary independent
increments. The law is unique by {prf:ref}`prop-rules-for-independent-increments`(2).
:::

:::{prf:example} Processes with stationary independent increments
:label: ex-poisson-and-gamma-processes

1. The normal distributions $\mu_t=N(0,t)$ satisfy $\mu_s*\mu_t=\mu_{s+t}$. The process that
   {prf:ref}`thm-processes-from-convolution-semigroups` gives for them is the centred Gaussian process with the covariance function
   $\min(s,t)$ of {prf:ref}`ex-covariance-functions`(3).
1. Let $\lambda>0$, let $\mu_0=\delta_0$, and for $t>0$ let $\mu_t$ be the Poisson distribution with the parameter $\lambda t$. By
   {prf:ref}`thm-sums-of-poisson-variables`(3) we have $\mu_s*\mu_t=\mu_{s+t}$. A process $N$ as in
   {prf:ref}`thm-processes-from-convolution-semigroups` is called a *Poisson process* with the rate $\lambda$. The processes
   $N_t-\lambda t$ and $(N_t-\lambda t)^2-\lambda t$ are martingales with respect to the natural filtration of $N$.
1. Let $\lambda>0$, let $\mu_0=\delta_0$, and for $t>0$ let $\mu_t$ be the gamma distribution with the shape $t$ and the rate
   $\lambda$. Again $\mu_s*\mu_t=\mu_{s+t}$. The process is called a *gamma process*.

For $\lambda=1$ the process $(N_t-t)_{t\geq0}$ in (2) has the same mean function and the same covariance function as the process in (1),
but not the same law. So the hypothesis in {prf:ref}`prop-rules-for-gaussian-processes`(1) that both processes are Gaussian cannot
be omitted.
:::

% history

The notes in Kallenberg's book (p. 865 of {cite}`Kallenberg2021`) report that the isonormal processes were introduced by Segal in 1954, and
that Ornstein and Uhlenbeck proposed the process named after them in 1930, as a refined model for the physical Brownian motion. The study
of processes with independent increments began, by the same notes (p. 867 of {cite}`Kallenberg2021`), with work of de Finetti in 1929 on their
connection with the infinitely divisible distributions.

The text follows Kallenberg (pp. 83–84, 94–95, 236–237, and 298–303 of {cite}`Kallenberg2021`). The proofs of
{prf:ref}`thm-existence-of-gaussian-processes` and {prf:ref}`thm-processes-from-convolution-semigroups` apply Kolmogorov's extension
theorem to explicit families of distributions; Kallenberg constructs the processes from sequences of independent variables and from Markov
kernels.

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/Probability`: the files
`Process/FiniteDimensionalLaws.lean`, by Rémy Degenne and Jonas Bayer, `Process/Indistinguishable.lean`, by Etienne
Marion, the files of `Distributions/Gaussian/IsGaussianProcess`, by Etienne Marion, and the files of
`Independence/Process/HasIndepIncrements`, by Etienne Marion and Joris van Winden.
