(sec-kolmogorov-continuity-theorem)=
# Kolmogorov's continuity theorem

The finite-dimensional distributions of a stochastic process do not determine whether its paths are continuous. Kolmogorov's continuity
theorem says that a process has a modification with continuous paths if the distance of its values at two points is small in the mean,
compared with the distance of the points. The condition concerns only the distributions of pairs of variables, and it is easy to check for
Gaussian processes. The theorem also bounds the exponent of Hölder continuity of the paths, and this bound is used for Brownian motion.

This page contains, as its main results, Kolmogorov's continuity theorem on a cube, with an estimate for the Hölder constants, and on the
whole space ({prf:ref}`thm-kolmogorov-continuity`); the criterion for Gaussian processes
({prf:ref}`cor-continuity-of-gaussian-processes`); and the theorem that a Gaussian process with continuous paths on a compact space
is a Gaussian random variable with values in the space of continuous functions ({prf:ref}`thm-processes-with-continuous-paths`).

It also contains the definition of the moment condition ({prf:ref}`def-kolmogorov-condition`); a process which shows that the
exponent in the theorem is optimal ({prf:ref}`ex-jump-at-a-uniform-time`); and fractional Brownian motions as an example of the
criterion ({prf:ref}`ex-fractional-brownian-motion`).

**Conventions.** Processes, their laws, and their modifications are as in {prf:ref}`def-finite-dimensional-distributions`.
All processes on this page are defined on a probability space $(\Omega,\mathcal{F},P)$. On $\mathbb{R}^d$ we use the norm
$|t|=\max_{1\leq i\leq d}|t_i|$. A function on a subset of $\mathbb{R}^d$ is *locally $\gamma$-Hölder* if its restriction to every
bounded part of this subset is $\gamma$-Hölder in the sense of {prf:ref}`def-holder-map`.

:::{prf:definition} Kolmogorov's moment condition
:label: def-kolmogorov-condition

Let $(T,d)$ and $(E,\rho)$ be metric spaces, let $E$ be separable, and let $X=(X_t)_{t\in T}$ be a process with values in $E$, with its
Borel sets. Let $p,q>0$ and $M\geq0$ be real numbers. The process $X$ satisfies *Kolmogorov's condition* with the exponents $p$ and
$q$ and the constant $M$ if

$$
\mathbb{E}\big(\rho(X_s,X_t)^p\big)\leq M\,d(s,t)^q\qquad\text{for all }s,t\in T.
$$
:::

Since $E$ is separable, the function $\rho$ is measurable with respect to the product $\sigma$-algebra on $E\times E$, and so
$\rho(X_s,X_t)$ is a random variable. A process that satisfies the condition is continuous in probability: $\rho(X_s,X_t)\to0$ in
probability for $s\to t$. This does not say that the paths are continuous. The exponent $q$ has to be larger than the dimension of $T$.

:::{prf:theorem} Kolmogorov's continuity theorem
:label: thm-kolmogorov-continuity

Let $E$ be a nonempty complete separable metric space with the metric $\rho$, let $d\geq1$ be an integer, and let $p,\beta>0$.

1. Let $X$ be a process with the index set $[0,1]^d$ and with values in $E$ that satisfies Kolmogorov's condition with the exponents
   $p$ and $d+\beta$ and the constant $M$. Then $X$ has a modification $Y$ all of whose paths are $\gamma$-Hölder for every
   $\gamma\in(0,\beta/p)$. Moreover, for every $\gamma\in(0,\beta/p)$ there is a number $C$ that depends only on $d,p,\beta,\gamma$, with

   $$
   \mathbb{E}\bigg(\sup_{s\neq t}\Big(\frac{\rho(Y_s,Y_t)}{|s-t|^\gamma}\Big)^p\bigg)\leq CM.
   $$

1. Let $T=\mathbb{R}^d$ or $T=[0,\infty)^d$, and let $X$ be a process with the index set $T$ and with values in $E$. Suppose that for
   every $N\in\mathbb{N}$ there is a constant $M_N$ such that the restriction of $X$ to $T\cap[-N,N]^d$ satisfies Kolmogorov's condition
   with the exponents $p$ and $d+\beta$ and the constant $M_N$. Then $X$ has a modification all of whose paths are locally $\gamma$-Hölder
   for every $\gamma\in(0,\beta/p)$.
:::

:::{prf:proof}
(1) For $n\in\mathbb{N}$ let $D_n$ be the set of the points of $[0,1]^d$ whose coordinates are integral multiples of $2^{-n}$, and let
$D=\bigcup_nD_n$. Let $\Delta_n$ be the set of the pairs $(s,t)\in D_n\times D_n$ with $|s-t|=2^{-n}$, and let
$\xi_n=\max\{\rho(X_s,X_t):(s,t)\in\Delta_n\}$. The set $\Delta_n$ has at most $(2^n+1)^d3^d\leq6^d2^{nd}$ elements. So

$$
\mathbb{E}(\xi_n^p)\leq\sum_{(s,t)\in\Delta_n}\mathbb{E}(\rho(X_s,X_t)^p)\leq6^d2^{nd}M2^{-n(d+\beta)}=6^dM2^{-n\beta}.
$$

For $t\in D$ and $n\in\mathbb{N}$ let $t_n\in D_n$ be the point with the coordinates $2^{-n}\lfloor2^nt_i\rfloor$. Then $t_n=t$ for all
large $n$, and either $t_{n+1}=t_n$ or $(t_n,t_{n+1})\in\Delta_{n+1}$. If $s,t\in D$ and $|s-t|\leq2^{-m}$, then the integers
$\lfloor2^ms_i\rfloor$ and $\lfloor2^mt_i\rfloor$ differ at most by $1$, and so $s_m=t_m$ or $(s_m,t_m)\in\Delta_m$. By the triangle
inequality

$$
\rho(X_s,X_t)\leq\xi_m+2\sum_{n>m}\xi_n\leq2\sum_{n\geq m}\xi_n.
$$

For $s\neq t$ in $D$ let $m\in\mathbb{N}$ be the number with $2^{-m-1}<|s-t|\leq2^{-m}$. Then for every $\gamma>0$

$$
\frac{\rho(X_s,X_t)}{|s-t|^\gamma}\leq2\cdot2^{(m+1)\gamma}\sum_{n\geq m}\xi_n\leq K_\gamma,\qquad\text{where}\quad
K_\gamma=2^{1+\gamma}\sum_{n\geq0}2^{n\gamma}\xi_n.
$$

Let $\gamma<\beta/p$, let $\|\cdot\|_p$ refer to $L^p(P)$, and let $r=\min(1,p)$. Minkowski's inequality in the form of
{prf:ref}`thm-minkowski-inequality-integrals`(3) gives

$$
\|K_\gamma\|_p^r\leq2^{(1+\gamma)r}\sum_{n\geq0}2^{n\gamma r}\|\xi_n\|_p^r
\leq2^{(1+\gamma)r}(6^dM)^{r/p}\sum_{n\geq0}2^{-nr(\beta/p-\gamma)}.
$$

The last sum is finite. So $\mathbb{E}(K_\gamma^p)\leq CM$ with a number $C$ that depends only on $d,p,\beta,\gamma$. In particular
$K_\gamma<\infty$ almost surely.

Let $\Omega_0$ be the event that $K_\gamma<\infty$ for all rational $\gamma\in(0,\beta/p)$, so that $P(\Omega_0)=1$. For
$\omega\in\Omega_0$ the function $t\mapsto X_t(\omega)$ on $D$ is uniformly continuous. Since $E$ is complete, it has a unique continuous
extension $t\mapsto Y_t(\omega)$ to $[0,1]^d$ ({prf:ref}`thm-uniform-extension`), and
$\rho(Y_s(\omega),Y_t(\omega))\leq K_\gamma(\omega)|s-t|^\gamma$ for all $s,t\in[0,1]^d$ and all $\gamma<\beta/p$, by continuity. For
$\omega\notin\Omega_0$ let $Y_t(\omega)=x_0$ with a fixed point $x_0\in E$. All paths of $Y$ are $\gamma$-Hölder for all $\gamma<\beta/p$,
and the estimate follows from $\mathbb{E}(K_\gamma^p)\leq CM$. For $t\in[0,1]^d$ let $t_n\in D_n$ be defined as above. Then
$|t-t_n|\leq2^{-n}$, and $X_{t_n}\to Y_t$ on $\Omega_0$. So $Y_t$ is a random variable. On the other hand,
$\mathbb{E}(\rho(X_{t_n},X_t)^p)\leq M2^{-n(d+\beta)}$. The sum of these numbers over $n$ is finite, so $\sum_n\rho(X_{t_n},X_t)^p<\infty$
almost surely, and $X_{t_n}\to X_t$ almost surely. Hence $Y_t=X_t$ almost surely, that is, $Y$ is a modification of $X$.

(2) Let $Q_N=T\cap[-N,N]^d$ for $N\geq1$. This cube is the image of $[0,1]^d$ under a map $u\mapsto au+b$ with $a>0$ and
$b\in\mathbb{R}^d$. So (1) gives a modification $Y^N$ of the restriction of $X$ to $Q_N$ whose paths are $\gamma$-Hölder for all
$\gamma<\beta/p$. The restriction of $Y^{N+1}$ to $Q_N$ and $Y^N$ are modifications of each other with continuous paths. By
{prf:ref}`prop-comparison-of-processes`(3) there is a null set outside which they agree on $Q_N$, for all $N$ at once. Outside this
null set let $Y_t=Y^N_t$ for $t\in Q_N$, and on it let $Y_t=x_0$ for all $t$.
:::

:::{prf:example} The exponent in the continuity theorem
:label: ex-jump-at-a-uniform-time

Let $U$ be uniformly distributed on $[0,1]$, and let $X_t=1$ if $U\leq t$ and $X_t=0$ if $U>t$, for $t\in[0,1]$. Then
$\mathbb{E}(|X_s-X_t|^p)=|s-t|$ for every $p>0$. So $X$ satisfies Kolmogorov's condition with the exponent $q=1$, which is the dimension
of $[0,1]$. But $X$ has no modification with continuous paths. For such a modification $Y$ we would have almost surely $Y_0=0$, $Y_1=1$,
and $Y_t\in\{0,1\}$ for all rational $t\in[0,1]$, hence for all $t$ by continuity. This contradicts the intermediate value theorem. So the
condition $\beta>0$ in {prf:ref}`thm-kolmogorov-continuity` cannot be omitted, however large $p$ is.
:::

:::{prf:corollary} Continuity of Gaussian processes
:label: cor-continuity-of-gaussian-processes

Let $T=\mathbb{R}^d$ or $T=[0,\infty)^d$, let $\alpha>0$, and let $X$ be a centred Gaussian process with the index set $T$. Suppose that
for every $N\in\mathbb{N}$ there is a constant $C_N$ with

$$
\mathbb{E}\big((X_s-X_t)^2\big)\leq C_N|s-t|^\alpha\qquad\text{for all }s,t\in T\cap[-N,N]^d.
$$

Then $X$ has a modification all of whose paths are locally $\gamma$-Hölder for every $\gamma\in(0,\alpha/2)$. The same holds for the index
set $T=[0,1]^d$, with one constant $C$.
:::

:::{prf:proof}
Let $p>2d/\alpha$ be an integer, and let $k_p=\mathbb{E}(|Z|^p)$ for a random variable $Z$ with the distribution $N(0,1)$. The variable
$X_s-X_t$ has the distribution $N(0,v)$ with $v=\mathbb{E}((X_s-X_t)^2)$. So

$$
\mathbb{E}(|X_s-X_t|^p)=k_pv^{p/2}\leq k_pC_N^{p/2}|s-t|^{\alpha p/2}\qquad\text{for }s,t\in T\cap[-N,N]^d.
$$

By {prf:ref}`thm-kolmogorov-continuity` with $\beta=\alpha p/2-d$ there is a modification $Y^p$ of $X$ whose paths are locally
$\gamma$-Hölder for all $\gamma<\alpha/2-d/p$. Any two of these countably many modifications are indistinguishable by
{prf:ref}`prop-comparison-of-processes`(3). So outside a null set all $Y^p$ agree, and their common path is locally $\gamma$-Hölder
for every $\gamma<\alpha/2$. On the null set we replace the path by the function $0$. For the index set $[0,1]^d$ the proof is the same.
:::

:::{prf:example} Fractional Brownian motions
:label: ex-fractional-brownian-motion

Let $0<H<1$. The function

$$
c(s,t)=\frac12\big(|s|^{2H}+|t|^{2H}-|s-t|^{2H}\big)
$$

on $\mathbb{R}\times\mathbb{R}$ is positive semidefinite. Indeed, the integral $\int_{\mathbb{R}}(1-\cos tx)\,|x|^{-1-2H}\,dx$ is finite,
and by the substitution $y=tx$ it is $k|t|^{2H}$ with a number $k>0$. Since
$\operatorname{Re}\big((e^{isx}-1)\overline{(e^{itx}-1)}\big)=(1-\cos sx)+(1-\cos tx)-(1-\cos(s-t)x)$, we get

$$
\sum_{s,t\in J}a_sa_tc(s,t)=\frac1{2k}\int_{\mathbb{R}}\Big|\sum_{t\in J}a_t(e^{itx}-1)\Big|^2\frac{dx}{|x|^{1+2H}}\geq0
$$

for every finite set $J\subseteq\mathbb{R}$ and all real numbers $a_t$. So there is a centred Gaussian process $X$ with the covariance
function $c$, and $\mathbb{E}((X_s-X_t)^2)=|s-t|^{2H}$. By {prf:ref}`cor-continuity-of-gaussian-processes` we may take it such that
all its paths are locally $\gamma$-Hölder for every $\gamma<H$. It is called a *fractional Brownian motion* with the *Hurst
index* $H$. For $H=\frac12$ and $s,t\geq0$ the covariance is $\min(s,t)$.
:::

:::{prf:theorem} Processes with continuous paths as random functions
:label: thm-processes-with-continuous-paths

Let $K$ be a nonempty compact metrizable space, and let $C(K)$ be the Banach space of the continuous functions $K\to\mathbb{R}$ with the
supremum norm.

1. The $\sigma$-algebra of the Borel sets of $C(K)$ is generated by the maps $f\mapsto f(t)$ with $t\in K$.
1. Let $X$ be a real process with the index set $K$ whose paths are continuous. Then the map $\widehat X\colon\Omega\to C(K)$ that
   sends $\omega$ to the path $t\mapsto X_t(\omega)$ is a random variable. If $Y$ is another such process with the same finite-dimensional
   distributions, then $\widehat X$ and $\widehat Y$ have the same distribution on $C(K)$.
1. If moreover $X$ is a Gaussian process, then $\widehat X$ is a Gaussian random variable with values in $C(K)$. In particular there is
   a number $c>0$ with $\mathbb{E}\big(\exp(c\sup_{t\in K}X_t^2)\big)<\infty$.
:::

:::{prf:proof}
(1) Let $\mathcal{E}$ be the $\sigma$-algebra that is generated by these maps. They are continuous, and so all sets in $\mathcal{E}$ are
Borel sets. Let $D\subseteq K$ be a countable dense set. For $g\in C(K)$ and $r\geq0$ the set $\{f:\|f-g\|\leq r\}$ is the intersection of
the sets $\{f:|f(t)-g(t)|\leq r\}$ with $t\in D$, and so it belongs to $\mathcal{E}$. The space $C(K)$ is separable
({prf:ref}`prop-separability-classical`(3)). So every open subset of $C(K)$ is a countable union of such balls, and it belongs to
$\mathcal{E}$.

(2) The compositions of $\widehat X$ with the maps of (1) are the random variables $X_t$. So $\widehat X$ is measurable by (1). The sets
$\{f\in C(K):(f(t))_{t\in J}\in B\}$, where $J\subseteq K$ is finite and $B\subseteq\mathbb{R}^J$ is a Borel set, form a $\pi$-system that
generates the Borel sets by (1). If $X$ and $Y$ have the same finite-dimensional distributions, then the distributions of $\widehat X$ and
$\widehat Y$ agree on this $\pi$-system, and they are equal by {prf:ref}`thm-uniqueness-of-measures`.

(3) Let $\rho$ be a metric that defines the topology of $K$. For $n\geq1$ let $t_1,\dots,t_k\in K$ be points such that the balls with
these centres and the radius $1/n$ cover $K$. The functions $\psi_i(t)=\max(0,\frac1n-\rho(t,t_i))$ are continuous, and their sum is
positive everywhere. Let $\varphi_i=\psi_i/\sum_j\psi_j$, and let $R_nf=\sum_if(t_i)\varphi_i$ for $f\in C(K)$. Then

$$
|f(t)-(R_nf)(t)|\leq\sum_i\varphi_i(t)|f(t)-f(t_i)|\leq\sup\{|f(t)-f(s)|:\rho(s,t)\leq1/n\}.
$$

So $R_nf\to f$ uniformly, because $f$ is uniformly continuous. Let $\ell$ be a continuous linear functional on $C(K)$. Then
$\ell(\widehat X)$ is the limit of the random variables $\ell(R_n\widehat X)=\sum_i\ell(\varphi_i)X_{t_i}$, which have normal
distributions. By {prf:ref}`prop-rules-for-gaussian-processes`(4), applied to an index set with one element, $\ell(\widehat X)$ has
a normal distribution. So $\widehat X$ is Gaussian. The last claim is Fernique's theorem ({prf:ref}`thm-fernique`).
:::

% history

By the notes in Kallenberg's book (p. 856 of {cite}`Kallenberg2021`), the continuity theorem is essentially due to Kolmogorov, it was first
published by Slutsky in 1937, and Loève and Chentsov made minor extensions of it in 1955 and 1956. The same notes say that Wiener was the
first to construct the distribution of a process as a measure on a space of functions, in 1923.

The text follows Kallenberg (pp. 95–96 of {cite}`Kallenberg2021`). The proof of {prf:ref}`thm-kolmogorov-continuity` uses the same
subdivision of the cube; we add the estimate for the expectation of the Hölder constant.

% formalisation-note

The formalisation links on this page point to Mathlib, to the file `Mathlib/Probability/Process/Kolmogorov.lean`, by Rémy
Degenne. It contains the moment condition and its first consequences. The continuity theorem itself is not in the version of Mathlib to
which this page is linked.
