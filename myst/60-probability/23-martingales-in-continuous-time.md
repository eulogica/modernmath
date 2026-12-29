(sec-martingales-in-continuous-time)=
# Martingales in continuous time

A martingale is the model of a fair game: whatever has happened until now, the expected value of a later capital is the present capital.
If such a game is played in continuous time, then uncountably many moments have to be considered at once, for example in the maximum of
the capital up to a given time. This is possible if the paths are continuous from the right. Then the inequalities, the theorems on
convergence, and the theorem on optional sampling follow from the theorems for discrete time, and every martingale has a version with such
paths if the filtration is chosen well.

This page contains, as its main results, the existence of versions with right-continuous paths that have left limits
({prf:ref}`thm-regularisation-of-submartingales`); the inequalities for the supremum ({prf:ref}`thm-maximal-inequalities-continuous-time`
and {prf:ref}`thm-lp-inequality-continuous-time`); the convergence as the time tends to infinity
({prf:ref}`thm-submartingale-convergence-continuous-time` and {prf:ref}`thm-uniformly-integrable-martingales-continuous-time`); and the
optional sampling theorem ({prf:ref}`thm-optional-sampling-continuous-time`).

It also contains the usual hypotheses on a filtration ({prf:ref}`def-usual-hypotheses` and {prf:ref}`prop-usual-augmentation`); the
approximation of stopping times by stopping times with countably many values ({prf:ref}`lem-dyadic-approximation-of-stopping-times`);
submartingales with reversed time ({prf:ref}`lem-reversed-submartingales`); the upcrossing inequality
({prf:ref}`thm-upcrossing-inequality-continuous-time`); a characterisation of martingales by stopping times
({prf:ref}`prop-martingales-and-bounded-stopping-times`); the behaviour of nonnegative supermartingales at zero
({prf:ref}`prop-absorption-of-supermartingales-at-zero`); and the time at which a Brownian motion leaves an interval
({prf:ref}`ex-exit-of-brownian-motion-from-an-interval`).

**Conventions.** The index set of all filtrations and processes is $T=[0,\infty)$, if nothing else is said. We fix a filtration
$(\mathcal{F}_t)_{t\geq0}$ on a probability space $(\Omega,\mathcal{F},P)$, and all processes are real. For $t\geq0$ let
$\mathcal{F}_{t+}=\bigcap_{u>t}\mathcal{F}_u$. A process is *right continuous* if all its paths are continuous from the right.
Martingales, submartingales, and stopping times are those of {prf:ref}`def-martingale` and {prf:ref}`def-stopping-time`, with respect to
$(\mathcal{F}_t)$ if no other filtration is named. A *modification* of $X$ is a process $Y$ with $X_t=Y_t$ almost surely for every $t$
({prf:ref}`def-finite-dimensional-distributions`). We write $x^+=\max(x,0)$ and $x^-=\max(-x,0)$, and $\mathbb{E}(f;A)$ for
$\mathbb{E}(1_Af)$. Equations and inequalities between random variables are understood to hold almost surely. A set is a *null set* if it
is contained in an event of the probability $0$.

(sec-mct-filtration)=
## The filtration

:::{prf:definition} Usual hypotheses
:label: def-usual-hypotheses

The filtration $(\mathcal{F}_t)_{t\geq0}$ satisfies the *usual hypotheses* if it is complete and right continuous
({prf:ref}`def-filtration`).

In general let $\mathcal{N}$ be the set of all null sets, and let $P$ also denote the completion of $P$, which is defined on
$\sigma(\mathcal{F}\cup\mathcal{N})$. The *usual augmentation* of $(\mathcal{F}_t)$ is the family of the $\sigma$-algebras

$$
\overline{\mathcal{F}}_t=\sigma(\mathcal{F}_{t+}\cup\mathcal{N}),\qquad t\geq0.
$$
:::

:::{prf:proposition} Properties of the usual augmentation
:label: prop-usual-augmentation

1. A set $A\subseteq\Omega$ belongs to $\overline{\mathcal{F}}_t$ if and only if there is an event $G\in\mathcal{F}_{t+}$ such that the
   symmetric difference $(A\setminus G)\cup(G\setminus A)$ is a null set.
1. $(\overline{\mathcal{F}}_t)_{t\geq0}$ is a filtration that satisfies the usual hypotheses. Every filtration $(\mathcal{G}_t)$ on
   $(\Omega,\sigma(\mathcal{F}\cup\mathcal{N}),P)$ that satisfies the usual hypotheses, with $\mathcal{F}_t\subseteq\mathcal{G}_t$ for all
   $t$, satisfies $\overline{\mathcal{F}}_t\subseteq\mathcal{G}_t$ for all $t$.
1. A right-continuous submartingale with respect to $(\mathcal{F}_t)$ is a submartingale with respect to $(\mathcal{F}_{t+})$ and with
   respect to $(\overline{\mathcal{F}}_t)$. The same holds for martingales.
:::

:::{prf:proof}
(1) The sets $A$ with this property form a $\sigma$-algebra: the symmetric difference does not change if we pass to complements, and the
symmetric difference of $\bigcup_nA_n$ and $\bigcup_nG_n$ is contained in the union of the symmetric differences. It contains
$\mathcal{F}_{t+}$ and $\mathcal{N}$, and it is contained in every $\sigma$-algebra that contains both.

(2) The family increases with $t$, and $\mathcal{N}\subseteq\overline{\mathcal{F}}_0$. Let $A\in\overline{\mathcal{F}}_{u}$ for all $u>t$.
For $n\geq1$ we choose by (1) an event $G_n\in\mathcal{F}_{(t+1/n)+}$ whose symmetric difference with $A$ is a null set. The event
$G=\bigcap_m\bigcup_{n\geq m}G_n$ belongs to $\mathcal{F}_{(t+1/k)+}$ for every $k$, because the unions decrease with $m$, and so it
belongs to $\mathcal{F}_{t+}$. A point of the symmetric difference of $A$ and $G$ lies in the symmetric difference of $A$ and $G_n$ for
infinitely many $n$. So $A\in\overline{\mathcal{F}}_t$ by (1). Hence the filtration is right continuous. If $(\mathcal{G}_t)$ is as in the
claim, then $\mathcal{N}\subseteq\mathcal{G}_0\subseteq\mathcal{G}_t$ and $\mathcal{F}_{t+}\subseteq\mathcal{G}_{t+}=\mathcal{G}_t$.

(3) Let $X$ be a right-continuous submartingale, let $s<t$, and let $u_n\in(s,t)$ decrease to $s$. Then
$X_{u_n}\leq\mathbb{E}(X_t\mid\mathcal{F}_{u_n})$. For $n\to\infty$ the left side converges to $X_s$, and the right side converges to
$\mathbb{E}(X_t\mid\mathcal{F}_{s+})$ almost surely, by {prf:ref}`thm-levy-convergence-theorem`(2). So
$X_s\leq\mathbb{E}(X_t\mid\mathcal{F}_{s+})$. By (1) every event in $\overline{\mathcal{F}}_s$ differs from an event in $\mathcal{F}_{s+}$
by a null set, so $\mathbb{E}(X_t\mid\mathcal{F}_{s+})$ is also a conditional expectation given $\overline{\mathcal{F}}_s$. For a
martingale we apply this to $X$ and $-X$.
:::

For a stopping time $\tau$ of the filtration $(\mathcal{F}_{t+})$ let $\mathcal{F}_{\tau+}$ be the $\sigma$-algebra of its past with
respect to $(\mathcal{F}_{t+})$. A map $\tau\colon\Omega\to[0,\infty]$ is such a stopping time if and only if $\{\tau<t\}\in\mathcal{F}_t$
for every $t>0$. This follows from {prf:ref}`prop-rules-for-stopping-times`(1) for the right-continuous filtration $(\mathcal{F}_{t+})$,
because $\{\tau<t\}$ is the union of the events $\{\tau\leq t-1/m\}$ with $1/m\leq t$, and for a stopping time of $(\mathcal{F}_{t+})$
these belong to $\mathcal{F}_{(t-1/m)+}\subseteq\mathcal{F}_t$. Every stopping time of $(\mathcal{F}_t)$ is one of $(\mathcal{F}_{t+})$,
and then $\mathcal{F}_\tau\subseteq\mathcal{F}_{\tau+}$.

:::{prf:lemma} Dyadic approximation of stopping times
:label: lem-dyadic-approximation-of-stopping-times

Let $\tau$ be a stopping time of the filtration $(\mathcal{F}_{t+})$. For $n\in\mathbb{N}$ let

$$
\tau_n=2^{-n}(\lfloor2^n\tau\rfloor+1)\quad\text{on }\{\tau<\infty\},\qquad\tau_n=\infty\quad\text{on }\{\tau=\infty\}.
$$

Then every $\tau_n$ is a stopping time of $(\mathcal{F}_t)$ with values in $2^{-n}\mathbb{N}\cup\{\infty\}$. On $\{\tau<\infty\}$ we have
$\tau<\tau_{n+1}\leq\tau_n\leq\tau+2^{-n}$ for every $n$, so $\tau_n$ decreases to $\tau$. Moreover
$\mathcal{F}_{\tau+}\subseteq\mathcal{F}_{\tau_{n+1}}\subseteq\mathcal{F}_{\tau_n}$ for every $n$.
:::

:::{prf:proof}
If $\tau<\infty$ and $k=\lfloor2^n\tau\rfloor$, then $\tau$ lies in the interval $[k2^{-n},(k+1)2^{-n})$, and $\tau_n$ is its right end
point. The interval of the length $2^{-n-1}$ that contains $\tau$ is contained in it. This gives the inequalities.

Let $A\in\mathcal{F}_{\tau+}$ and $t\geq0$, and let $k\in\mathbb{N}$ be the largest number with $k2^{-n}\leq t$. Then
$\{\tau_n\leq t\}=\{\tau_n\leq k2^{-n}\}=\{\tau<k2^{-n}\}$, and

$$
A\cap\{\tau<k2^{-n}\}=\bigcup_{m\geq1}\big(A\cap\{\tau\leq k2^{-n}-1/m\}\big).
$$

The $m$-th event is empty if $k2^{-n}-1/m<0$, and otherwise it belongs to $\mathcal{F}_{(k2^{-n}-1/m)+}\subseteq\mathcal{F}_{k2^{-n}}$. So
$A\cap\{\tau_n\leq t\}\in\mathcal{F}_t$. For $A=\Omega$ this says that $\tau_n$ is a stopping time, and then it says that
$A\in\mathcal{F}_{\tau_n}$. The last inclusion is {prf:ref}`prop-rules-for-stopping-times`(4).
:::

(sec-mct-regularisation)=
## Reversed time and the regularisation of paths

:::{prf:lemma} Submartingales with reversed time
:label: lem-reversed-submartingales

Let $\mathcal{G}_0\supseteq\mathcal{G}_1\supseteq\cdots$ be $\sigma$-algebras with $\mathcal{G}_0\subseteq\mathcal{F}$. For
$n\in\mathbb{N}$ let $Y_n$ be an integrable random variable that is measurable with respect to $\mathcal{G}_n$. Suppose that
$Y_{n+1}\leq\mathbb{E}(Y_n\mid\mathcal{G}_{n+1})$ for every $n$, and that $\inf_n\mathbb{E}(Y_n)>-\infty$. Then the family $(Y_n)$ is
uniformly integrable, and $Y_n$ converges almost surely and in $L^1(P)$ to a random variable $Y$.
:::

:::{prf:proof}
For every $N$ the finite sequence $Y_N,Y_{N-1},\dots,Y_0$ is a submartingale with respect to
$\mathcal{G}_N\subseteq\dots\subseteq\mathcal{G}_0$; we continue the sequence and the filtration by $Y_0$ and $\mathcal{G}_0$. So
$\mathbb{E}(Y_n;A)\leq\mathbb{E}(Y_m;A)$ for $m\leq n$ and $A\in\mathcal{G}_n$, and $\mathbb{E}(Y_n^+)\leq\mathbb{E}(Y_0^+)$ by
{prf:ref}`prop-rules-for-martingales`(3). The sequence $\mathbb{E}(Y_n)$ is nonincreasing and has a finite limit $c$, and
$\mathbb{E}(|Y_n|)=2\,\mathbb{E}(Y_n^+)-\mathbb{E}(Y_n)\leq C$ with $C=2\,\mathbb{E}(Y_0^+)-c$.

*Uniform integrability.* Let $\varepsilon>0$, and choose $m$ with $\mathbb{E}(Y_m)\leq c+\varepsilon$. For $n\geq m$ and $r>0$ we get

$$
\begin{aligned}
\mathbb{E}(|Y_n|;|Y_n|\geq r)&=\mathbb{E}(Y_n;Y_n\geq r)+\mathbb{E}(Y_n;Y_n>-r)-\mathbb{E}(Y_n)\\
&\leq\mathbb{E}(Y_m;Y_n\geq r)+\mathbb{E}(Y_m;Y_n>-r)-\mathbb{E}(Y_m)+\varepsilon\\
&=\mathbb{E}(Y_m;Y_n\geq r)-\mathbb{E}(Y_m;Y_n\leq-r)+\varepsilon\\
&\leq\mathbb{E}(|Y_m|;|Y_n|\geq r)+\varepsilon.
\end{aligned}
$$

Since $P(|Y_n|\geq r)\leq C/r$, the last expectation is at most $\varepsilon$ for all $n\geq m$, if $r$ is large. The finitely many
variables $Y_0,\dots,Y_{m-1}$ do not matter. So the family is uniformly integrable ({prf:ref}`thm-criteria-for-uniform-integrability`(d)).

*Convergence.* Let $a<b$ be rational numbers. By {prf:ref}`thm-upcrossing-inequality` the expected number of upcrossings of $[a,b]$ by the
sequence $Y_N,Y_{N-1},\dots,Y_0$ is at most $\mathbb{E}((Y_0-a)^+)/(b-a)$. These numbers increase with $N$. So almost surely they are
bounded in $N$, for all rational $a<b$ at once. If $\liminf_nY_n<a<b<\limsup_nY_n$ at a point of $\Omega$, then $Y_n\leq a$ and
$Y_n\geq b$ hold alternately for infinitely many $n$, and the numbers of upcrossings are not bounded. Hence $Y_n$ converges almost surely
to a limit $Y$ in $[-\infty,\infty]$. By Fatou's lemma $\mathbb{E}(|Y|)\leq C$, so $Y$ is almost surely finite. The convergence in
$L^1(P)$ follows from {prf:ref}`thm-vitali-convergence`.
:::

:::{prf:theorem} Regularisation of submartingales
:label: thm-regularisation-of-submartingales

Let $X=(X_t)_{t\geq0}$ be a submartingale.

1. There is an event $\Omega_0$ with $P(\Omega_0)=1$ such that for every $\omega\in\Omega_0$ the function $q\mapsto X_q(\omega)$ on the
   rational numbers $q\geq0$ is bounded on every bounded interval, and the limits

   $$
   X_{t+}(\omega)=\lim_{q\downarrow t,\,q>t}X_q(\omega)\ \ (t\geq0),\qquad X_{t-}(\omega)=\lim_{q\uparrow t,\,q<t}X_q(\omega)\ \ (t>0)
   $$

   along the rational numbers exist in $\mathbb{R}$.
1. Let $X_{t+}(\omega)=0$ for $\omega\notin\Omega_0$. The process $(X_{t+})_{t\geq0}$ is a submartingale with respect to the usual
   augmentation $(\overline{\mathcal{F}}_t)$. All its paths are right continuous and have left limits in $\mathbb{R}$. For every $t\geq0$
   we have $X_t\leq\mathbb{E}(X_{t+}\mid\mathcal{F}_t)$ and $\mathbb{E}(X_{t+})=\lim_{u\downarrow t}\mathbb{E}(X_u)$.
1. Let the filtration satisfy the usual hypotheses. Then $X$ has a modification with right-continuous paths if and only if the function
   $t\mapsto\mathbb{E}(X_t)$ is right continuous. In this case $(X_{t+})$ is such a modification, its paths have left limits, and any two
   modifications with right-continuous paths are indistinguishable. In particular, every martingale has such a modification.
:::

:::{prf:proof}
(1) Let $N\in\mathbb{N}$ with $N\geq1$, let $D_N$ be the set of the rational numbers in $[0,N]$, and let $F_1\subseteq F_2\subseteq\cdots$
be finite sets with the union $D_N$ and with $0,N\in F_1$. We number the elements $0=q_0<\dots<q_m=N$ of $F_k$. The variables
$X_{q_0},\dots,X_{q_m}$ form a submartingale in discrete time, which we continue by $X_N$. Let $Z_i=\mathbb{E}(X_N\mid\mathcal{F}_{q_i})$
and $V_i=Z_i-X_{q_i}$. Then $(Z_i)$ is a martingale, and $(V_i)$ is a supermartingale with nonnegative values. By
{prf:ref}`thm-doob-maximal-inequality`(2) and (3), for $r>0$

$$
\begin{aligned}
P\big(\max_{q\in F_k}|X_q|\geq2r\big)&\leq P\big(\max_i|Z_i|\geq r\big)+P\big(\max_iV_i\geq r\big)\\
&\leq\frac{\mathbb{E}(|X_N|)+\mathbb{E}(X_N)-\mathbb{E}(X_0)}r.
\end{aligned}
$$

The bound does not depend on $k$. Hence $\sup_{q\in D_N}|X_q|$ is almost surely finite. For rational numbers $a<b$ let $U_k$ be the number
of upcrossings of $[a,b]$ by $X_{q_0},\dots,X_{q_m}$. It increases with $k$, and $(b-a)\,\mathbb{E}(U_k)\leq\mathbb{E}((X_N-a)^+)$ by
{prf:ref}`thm-upcrossing-inequality`. So $\sup_kU_k$ is almost surely finite.

Let $\Omega_0$ be the event that $\sup_{q\in D_N}|X_q|$ and all numbers $\sup_kU_k$ are finite, for all $N\geq1$ and all rational $a<b$.
Then $P(\Omega_0)=1$. Let $\omega\in\Omega_0$ and $t\geq0$. Suppose that the lower limit of $X_q(\omega)$ for $q\downarrow t$, $q>t$, is
smaller than the upper limit. Between them there are rational numbers $a<b$. Then for every $j$ there are rational numbers
$t<s_1'<t_1'<\dots<s_j'<t_j'<t+1$ at which the values are alternately smaller than $a$ and greater than $b$, and so there are at least $j$
upcrossings by the values on $F_k$, if $N\geq t+1$ and $k$ is large. This is a contradiction. So the limit exists, and it is finite
because $X_q(\omega)$ is bounded for rational $q\leq t+1$. The same argument applies to $q\uparrow t$.

(2) *Paths.* Let $\omega\in\Omega_0$. If $|X_q-X_{t+}|\leq\varepsilon$ at $\omega$ for all rational $q\in(t,t+\delta)$, then
$|X_{s+}-X_{t+}|\leq\varepsilon$ for all $s\in(t,t+\delta)$. If $|X_q-X_{t-}|\leq\varepsilon$ for all rational $q\in(t-\delta,t)$, then
$|X_{s+}-X_{t-}|\leq\varepsilon$ for all $s\in(t-\delta,t)$. For $\omega\notin\Omega_0$ the path is $0$.

*Expectations.* Let $t\geq0$, and let $q_n>t$ be rational numbers that decrease to $t$. {prf:ref}`lem-reversed-submartingales` applies to
$Y_n=X_{q_n}$ and $\mathcal{G}_n=\mathcal{F}_{q_n}$, because $\mathbb{E}(X_{q_n})\geq\mathbb{E}(X_t)$. So $X_{q_n}\to X_{t+}$ in $L^1(P)$.
In particular $\mathbb{E}(X_{t+})=\lim_n\mathbb{E}(X_{q_n})$, and this is the limit of $\mathbb{E}(X_u)$ for $u\downarrow t$, because
$\mathbb{E}(X_u)$ is a nondecreasing function of $u$. For $A\in\mathcal{F}_t$ we have
$\mathbb{E}(X_t;A)\leq\mathbb{E}(X_{q_n};A)\to\mathbb{E}(X_{t+};A)$. This is the inequality $X_t\leq\mathbb{E}(X_{t+}\mid\mathcal{F}_t)$.

*Submartingale.* For every $u>t$ the variable $X_{t+}$ is equal, outside the null set $\Omega\setminus\Omega_0$, to the limit of the
variables $X_{q_n}$ with $q_n<u$. So it is measurable with respect to $\sigma(\mathcal{F}_u\cup\mathcal{N})$ for every $u>t$, and hence
with respect to $\bigcap_{u>t}\overline{\mathcal{F}}_u=\overline{\mathcal{F}}_t$. Let $s<t$ and $A\in\mathcal{F}_{s+}$. Let $r_m$ and
$q_n$ be rational numbers with $s<r_m<t<q_n$ that decrease to $s$ and to $t$. Then $A\in\mathcal{F}_{r_m}$, and so
$\mathbb{E}(X_{r_m};A)\leq\mathbb{E}(X_{q_n};A)$. We let $m\to\infty$ and then $n\to\infty$, and get
$\mathbb{E}(X_{s+};A)\leq\mathbb{E}(X_{t+};A)$. By {prf:ref}`prop-usual-augmentation`(1) this holds for all
$A\in\overline{\mathcal{F}}_s$.

(3) Now $\overline{\mathcal{F}}_t=\mathcal{F}_t$. Let $t\mapsto\mathbb{E}(X_t)$ be right continuous. By (2)
$X_t\leq\mathbb{E}(X_{t+}\mid\mathcal{F}_t)=X_{t+}$ and $\mathbb{E}(X_{t+})=\mathbb{E}(X_t)$. So $X_{t+}=X_t$ almost surely, and
$(X_{t+})$ is a modification of $X$. Conversely, let $Y$ be a modification of $X$ with right-continuous paths. It is adapted because the
filtration is complete, and so it is a submartingale. If $q_n$ decreases to $t$, then $Y_{q_n}\to Y_t$ in $L^1(P)$ by
{prf:ref}`lem-reversed-submartingales`, and so $\mathbb{E}(X_{q_n})\to\mathbb{E}(X_t)$. Since $u\mapsto\mathbb{E}(X_u)$ is nondecreasing,
it is right continuous at $t$. The uniqueness is {prf:ref}`prop-comparison-of-processes`(3). The expectation of a martingale is constant.
:::

(sec-mct-inequalities)=
## Inequalities and convergence

:::{prf:theorem} Maximal inequalities in continuous time
:label: thm-maximal-inequalities-continuous-time

Let $t\geq0$ and $r>0$.

1. Let $X$ be a right-continuous submartingale, and let $B$ be the event $\{\sup_{s\leq t}X_s\geq r\}$. Then

   $$
   r\,P(B)\leq\mathbb{E}(X_t;B)\leq\mathbb{E}(X_t^+).
   $$

1. Let $M$ be a right-continuous martingale, and let $p\geq1$. Then

   $$
   r^p\,P\big(\sup_{s\leq t}|M_s|\geq r\big)\leq\mathbb{E}(|M_t|^p).
   $$

1. Let $X$ be a right-continuous supermartingale with nonnegative values. Then

   $$
   r\,P\big(\sup_{s\geq0}X_s\geq r\big)\leq\mathbb{E}(X_0).
   $$
:::

:::{prf:proof}
Let $D$ be the set that consists of $t$ and the rational numbers in $[0,t]$, and let $F_1\subseteq F_2\subseteq\cdots$ be finite sets with
the union $D$ and with $t\in F_1$. For a right-continuous process $\sup_{s\leq t}X_s=\sup_{s\in D}X_s$, so this supremum is a random
variable $S$ with values in $(-\infty,\infty]$.

(1) Let $0<r'<r$, and let $B_k=\{\max_{s\in F_k}X_s\geq r'\}$. {prf:ref}`thm-doob-maximal-inequality`(1), applied to the submartingale of
the variables $X_s$ with $s\in F_k$, gives $r'P(B_k)\leq\mathbb{E}(X_t;B_k)$. The events $B_k$ increase to an event $C_{r'}$ with
$\{S>r'\}\subseteq C_{r'}\subseteq\{S\geq r'\}$. By dominated convergence $r'P(C_{r'})\leq\mathbb{E}(X_t;C_{r'})$. If $r'$ increases to
$r$, the events $C_{r'}$ decrease to $\{S\geq r\}=B$, and we get $r\,P(B)\leq\mathbb{E}(X_t;B)$.

(2) We may suppose that $\mathbb{E}(|M_t|^p)<\infty$. Then all variables $|M_s|^p$ with $s\leq t$ are integrable
({prf:ref}`cor-contraction-in-lebesgue-spaces`), and $(|M_s|^p)_{s\leq t}$ is a right-continuous submartingale, by
{prf:ref}`prop-rules-for-martingales`(3). We apply (1) to it with $r^p$ in the place of $r$.

(3) Let $n\in\mathbb{N}$, and let $D$ be the set of the rational numbers in $[0,n]$ with the finite sets $F_k$ as above and $0\in F_1$. By
{prf:ref}`thm-doob-maximal-inequality`(3) we have $r'P(\max_{s\in F_k}X_s\geq r')\leq\mathbb{E}(X_0)$ for $0<r'<r$. For $k\to\infty$ and
$n\to\infty$ this gives $r'P(\sup_{s\geq0}X_s>r')\leq\mathbb{E}(X_0)$, and then the claim for $r'\to r$.
:::

:::{prf:theorem} Inequality in Lebesgue spaces in continuous time
:label: thm-lp-inequality-continuous-time

Let $1<p<\infty$, and let $X$ be a right-continuous submartingale with nonnegative values, for example $X=|M|$ for a right-continuous
martingale $M$. Then

$$
\Big\|\sup_{s\leq t}X_s\Big\|_p\leq\frac p{p-1}\,\|X_t\|_p\quad\text{for }t\geq0,\qquad
\Big\|\sup_{s\geq0}X_s\Big\|_p\leq\frac p{p-1}\,\sup_{t\geq0}\|X_t\|_p .
$$
:::

:::{prf:proof}
Let $F_1\subseteq F_2\subseteq\cdots$ be the finite sets of the previous proof. By {prf:ref}`thm-doob-lp-inequality` the norm of
$\max_{s\in F_k}X_s$ is at most $\frac p{p-1}\|X_t\|_p$. These maxima increase to $\sup_{s\leq t}X_s$, and monotone convergence gives the
first inequality. The second one follows from the first by monotone convergence for $t\to\infty$.
:::

For $p=2$ and a right-continuous martingale $M$ the first inequality says that $\mathbb{E}(\sup_{s\leq t}M_s^2)\leq4\,\mathbb{E}(M_t^2)$.

:::{prf:theorem} Upcrossing inequality in continuous time
:label: thm-upcrossing-inequality-continuous-time

Let $X$ be a right-continuous submartingale, let $a<b$ be real numbers, and let $t\geq0$. Let $U_t(X;a,b)$ be the supremum of the numbers
$k$ for which there are times $0\leq s_1<t_1<s_2<t_2<\dots<s_k<t_k\leq t$ with $X_{s_i}<a$ and $X_{t_i}>b$ for $1\leq i\leq k$. Then
$U_t(X;a,b)$ is a random variable with values in $\mathbb{N}\cup\{\infty\}$, and

$$
(b-a)\,\mathbb{E}\big(U_t(X;a,b)\big)\leq\mathbb{E}\big((X_t-a)^+\big)-\mathbb{E}\big((X_0-a)^+\big).
$$
:::

:::{prf:proof}
Let $D$ be the set that consists of $t$ and the rational numbers in $[0,t]$, and let $F_1\subseteq F_2\subseteq\cdots$ be finite sets with
the union $D$ and with $0,t\in F_1$. If $X_{s_i}<a$ and $X_{t_i}>b$ at a point of $\Omega$, then by right continuity the same inequalities
hold at points of $D$ slightly to the right of $s_i$ and $t_i$, or at $t_k=t$ itself. So we may take all times in $D$, and $U_t(X;a,b)$ is
the limit of the numbers $U_k$ that are defined in the same way with times in $F_k$. These are random variables, and they increase with
$k$. The number $U_k$ is at most the number of upcrossings of $[a,b]$ in {prf:ref}`def-upcrossings`, where the values $a$ and $b$ are
allowed. So $(b-a)\,\mathbb{E}(U_k)\leq\mathbb{E}((X_t-a)^+)-\mathbb{E}((X_0-a)^+)$ by {prf:ref}`thm-upcrossing-inequality`. The claim
follows by monotone convergence.
:::

:::{prf:theorem} Convergence of submartingales in continuous time
:label: thm-submartingale-convergence-continuous-time

Let $X$ be a right-continuous submartingale with $\sup_{t\geq0}\mathbb{E}(X_t^+)<\infty$. Then $X_t$ converges almost surely, for
$t\to\infty$, to an integrable random variable. In particular, this holds for every right-continuous martingale $M$ with
$\sup_t\mathbb{E}(|M_t|)<\infty$, and for every right-continuous supermartingale with nonnegative values.
:::

:::{prf:proof}
Let $a<b$ be rational numbers, and let $U_\infty=\sup_tU_t(X;a,b)$. Since $(x-a)^+\leq x^++|a|$,
{prf:ref}`thm-upcrossing-inequality-continuous-time` and monotone convergence give
$(b-a)\,\mathbb{E}(U_\infty)\leq\sup_t\mathbb{E}(X_t^+)+|a|<\infty$. So almost surely $U_\infty<\infty$ for all rational $a<b$. If
$\liminf_{t\to\infty}X_t<a<b<\limsup_{t\to\infty}X_t$ at a point of $\Omega$, then $U_\infty=\infty$ there. Hence $X_t$ has almost surely
a limit $X_\infty$ in $[-\infty,\infty]$. We have
$\mathbb{E}(|X_t|)=2\,\mathbb{E}(X_t^+)-\mathbb{E}(X_t)\leq2\sup_u\mathbb{E}(X_u^+)-\mathbb{E}(X_0)$. By Fatou's lemma for the sequence
$(X_n)$ the variable $X_\infty$ is integrable. For a supermartingale $X\geq0$ we apply this to $-X$.
:::

:::{prf:theorem} Uniformly integrable martingales in continuous time
:label: thm-uniformly-integrable-martingales-continuous-time

Let $M$ be a right-continuous martingale. The following conditions are equivalent.

- (a) The family $(M_t)_{t\geq0}$ is uniformly integrable.
- (b) $M_t$ converges in $L^1(P)$ for $t\to\infty$.
- (c) There is an integrable random variable $Z$ with $M_t=\mathbb{E}(Z\mid\mathcal{F}_t)$ for every $t\geq0$.

In this case $M_t$ converges almost surely and in $L^1(P)$ to a random variable $M_\infty$, and
$M_t=\mathbb{E}(M_\infty\mid\mathcal{F}_t)$ for every $t$. If $Z$ is as in (c), then $M_\infty=\mathbb{E}(Z\mid\mathcal{F}_\infty)$ almost
surely.
:::

:::{prf:proof}
Suppose (a). Then $\sup_t\mathbb{E}(|M_t|)<\infty$, and $M_t$ converges almost surely to an integrable variable $M_\infty$ by
{prf:ref}`thm-submartingale-convergence-continuous-time`. By {prf:ref}`thm-vitali-convergence` $M_{t_n}\to M_\infty$ in $L^1(P)$ for every
sequence $t_n\to\infty$. This is (b).

Suppose (b), and let $Z$ be the limit. For $A\in\mathcal{F}_s$ and $t\geq s$ we have $\mathbb{E}(M_t;A)=\mathbb{E}(M_s;A)$. For
$t\to\infty$ this gives $\mathbb{E}(Z;A)=\mathbb{E}(M_s;A)$, hence (c). By
{prf:ref}`prop-uniform-integrability-of-conditional-expectations` (c) implies (a).

If the conditions hold, then the limit $M_\infty$ of the first part is the limit in $L^1(P)$, and so it can be taken for $Z$ in (c). It is
measurable with respect to $\mathcal{F}_\infty$, if we set $M_\infty=0$ where $M_n$ does not converge for $n\to\infty$. For a general $Z$
as in (c) and $A\in\mathcal{F}_s$ we have $\mathbb{E}(Z;A)=\mathbb{E}(M_s;A)=\mathbb{E}(M_\infty;A)$. The union of the $\sigma$-algebras
$\mathcal{F}_s$ is a $\pi$-system that generates $\mathcal{F}_\infty$. So $M_\infty=\mathbb{E}(Z\mid\mathcal{F}_\infty)$ by
{prf:ref}`thm-existence-of-conditional-expectations`(4).
:::

(sec-mct-optional-sampling)=
## Optional sampling

:::{prf:theorem} Optional sampling in continuous time
:label: thm-optional-sampling-continuous-time

Let $X$ be a right-continuous submartingale, and let $\sigma$ and $\tau$ be stopping times of $(\mathcal{F}_t)$. Suppose that $\tau$ is
bounded, or that the family $(X_t^+)_{t\geq0}$ is uniformly integrable. In the second case let $X_\infty$ be the limit of $X_t$ for
$t\to\infty$, which exists almost surely by {prf:ref}`thm-submartingale-convergence-continuous-time`.

1. The variables $X_\tau$ and $X_{\min(\sigma,\tau)}$ are integrable, and

   $$
   X_{\min(\sigma,\tau)}\leq\mathbb{E}(X_\tau\mid\mathcal{F}_\sigma)\quad\text{almost surely}.
   $$

1. If $X$ is a martingale, and if $\tau$ is bounded or the family $(X_t)$ is uniformly integrable, then
   $X_{\min(\sigma,\tau)}=\mathbb{E}(X_\tau\mid\mathcal{F}_\sigma)$, and in particular $\mathbb{E}(X_\tau)=\mathbb{E}(X_0)$.
1. For every stopping time $\tau$ the stopped process $X^\tau$ with $X^\tau_t=X_{\min(\tau,t)}$ is a right-continuous submartingale. It is
   a martingale if $X$ is a martingale.
:::

:::{prf:proof}
*Bounded $\tau$.* Let $\tau\leq c$, let $\tau_n$ and $\sigma_n$ be the approximations of
{prf:ref}`lem-dyadic-approximation-of-stopping-times`, and let $\varrho=\min(\sigma,\tau)$. Then $\min(\sigma_n,\tau_n)=\varrho_n$. The
variables $X_t$ with $t\in2^{-n}\mathbb{N}$ form a submartingale in discrete time, and $\sigma_n$ and $\tau_n$ are stopping times for it
with $\tau_n\leq c+1$. The set $A\cap\{\sigma_n=t\}$ belongs to $\mathcal{F}_t$ for $A\in\mathcal{F}_{\sigma_n}$ and
$t\in2^{-n}\mathbb{N}$. So {prf:ref}`thm-optional-sampling` says that $X_{\tau_n}$ is integrable and that

$$
\mathbb{E}(X_{\varrho_n};A)\leq\mathbb{E}(X_{\tau_n};A)\qquad\text{for all }A\in\mathcal{F}_{\sigma_n}.
$$ (eq-mct-dyadic-sampling)

The same theorem for the index set $2^{-n-1}\mathbb{N}$ and the stopping times $\tau_{n+1}\leq\tau_n$ gives
$X_{\tau_{n+1}}\leq\mathbb{E}(X_{\tau_n}\mid\mathcal{F}_{\tau_{n+1}})$, and for the stopping times $0\leq\tau_n$ it gives
$\mathbb{E}(X_{\tau_n})\geq\mathbb{E}(X_0)$. So {prf:ref}`lem-reversed-submartingales` applies to the variables $X_{\tau_n}$ and the
$\sigma$-algebras $\mathcal{F}_{\tau_n}$, which decrease with $n$. They converge in $L^1(P)$, and their limit is $X_\tau$ because $X$ is
right continuous and $\tau_n$ decreases to $\tau$. In the same way $X_{\varrho_n}\to X_\varrho$ in $L^1(P)$. Let $A\in\mathcal{F}_\sigma$.
Then $A\in\mathcal{F}_{\sigma_n}$ for every $n$, and {eq}`eq-mct-dyadic-sampling` gives $\mathbb{E}(X_\varrho;A)\leq\mathbb{E}(X_\tau;A)$
for $n\to\infty$. Finally, $X$ is progressive ({prf:ref}`prop-adapted-progressive-predictable`(4)), and so $X_\varrho$ is measurable with
respect to $\mathcal{F}_\varrho\subseteq\mathcal{F}_\sigma$ ({prf:ref}`prop-measurability-of-stopped-processes`). This proves (1) for
bounded $\tau$, and we get (2) by applying (1) to $X$ and $-X$; for $\sigma=0$ the expectations are equal.

(3) Let $s\leq t$. By what has been proved, for the bounded stopping time $\min(\tau,t)$ and the stopping time $s$,
$X_{\min(\tau,s)}=X_{\min(s,\min(\tau,t))}\leq\mathbb{E}(X_{\min(\tau,t)}\mid\mathcal{F}_s)$, with equality for a martingale. The variable
$X_{\min(\tau,s)}$ is measurable with respect to $\mathcal{F}_{\min(\tau,s)}\subseteq\mathcal{F}_s$. The paths are right continuous.

*Uniformly integrable positive parts.* Let $\tau$ be arbitrary, let $(X_t^+)$ be uniformly integrable, and let
$\varrho=\min(\sigma,\tau)$. Let $k\in\mathbb{N}$. The process $X^+$ is a right-continuous submartingale
({prf:ref}`prop-rules-for-martingales`(3)). By the first part

$$
\mathbb{E}(X_{\min(\tau,k)}^+;C)\leq\mathbb{E}(X_k^+;C)\qquad\text{for }C\in\mathcal{F}_{\min(\tau,k)}.
$$ (eq-mct-positive-parts)

For $C=\{X^+_{\min(\tau,k)}\geq r\}$ with $r>0$ we have $P(C)\leq\sup_t\mathbb{E}(X_t^+)/r$. So {eq}`eq-mct-positive-parts` and the
uniform integrability of $(X_t^+)$ imply that the variables $X^+_{\min(\tau,k)}$ with $k\in\mathbb{N}$ are uniformly integrable. They
converge almost surely to $X_\tau^+$, and hence also in $L^1(P)$. Moreover

$$
\mathbb{E}(|X_{\min(\tau,k)}|)=2\,\mathbb{E}(X^+_{\min(\tau,k)})-\mathbb{E}(X_{\min(\tau,k)})\leq2\sup_t\mathbb{E}(X_t^+)-\mathbb{E}(X_0),
$$

and by Fatou's lemma $X_\tau$ is integrable. The same holds for $X_\varrho$.

Let $A\in\mathcal{F}_\sigma$. The event $A_k=A\cap\{\sigma\leq k\}$ belongs to $\mathcal{F}_\sigma$, and
$\min(\sigma,\min(\tau,k))=\varrho$ on it. So the first part, for $\sigma$ and the bounded stopping time $\min(\tau,k)$, gives

$$
\mathbb{E}(X_\varrho;A_k)\leq\mathbb{E}(X_{\min(\tau,k)}^+;A_k)-\mathbb{E}(X_{\min(\tau,k)}^-;A_k).
$$

For $k\to\infty$ the left side converges to $\mathbb{E}(X_\varrho;A\cap\{\sigma<\infty\})$, and the first term on the right to
$\mathbb{E}(X_\tau^+;A\cap\{\sigma<\infty\})$. The lower limit of the second expectation on the right is at least
$\mathbb{E}(X_\tau^-;A\cap\{\sigma<\infty\})$ by Fatou's lemma. Hence
$\mathbb{E}(X_\varrho;A\cap\{\sigma<\infty\})\leq\mathbb{E}(X_\tau;A\cap\{\sigma<\infty\})$. On $\{\sigma=\infty\}$ we have
$X_\varrho=X_\tau$. So $\mathbb{E}(X_\varrho;A)\leq\mathbb{E}(X_\tau;A)$. If we set $X_\infty=0$ where $X_n$ does not converge for
$n\to\infty$, then $X_\infty$ is measurable with respect to $\mathcal{F}_\infty$, and $X_\varrho$ is measurable with respect to
$\mathcal{F}_\sigma$, as in the first part. This proves (1), and (2) follows by applying (1) to $X$ and $-X$.
:::

By {prf:ref}`prop-usual-augmentation`(3) the process $X$ is also a submartingale with respect to $(\mathcal{F}_{t+})$. So the theorem
holds for stopping times $\sigma$ and $\tau$ of $(\mathcal{F}_{t+})$ as well, with $\mathcal{F}_{\sigma+}$ in the place of
$\mathcal{F}_\sigma$.

:::{prf:proposition} Martingales and bounded stopping times
:label: prop-martingales-and-bounded-stopping-times

Let $M$ be a right-continuous adapted process. The following conditions are equivalent.

- (a) $M$ is a martingale.
- (b) For every bounded stopping time $\tau$ the variable $M_\tau$ is integrable, and $\mathbb{E}(M_\tau)=\mathbb{E}(M_0)$.
:::

:::{prf:proof}
(a) implies (b) by {prf:ref}`thm-optional-sampling-continuous-time`(2). Suppose (b). Constant times show that every $M_t$ is integrable
and that $\mathbb{E}(M_t)=\mathbb{E}(M_0)$. Let $s<t$ and $A\in\mathcal{F}_s$, and let $\tau=s$ on $A$ and $\tau=t$ on
$\Omega\setminus A$. For $u<s$ the event $\{\tau\leq u\}$ is empty, for $s\leq u<t$ it is $A$, and for $u\geq t$ it is $\Omega$. So $\tau$
is a bounded stopping time, and

$$
\begin{aligned}
\mathbb{E}(M_s;A)+\mathbb{E}(M_t;\Omega\setminus A)&=\mathbb{E}(M_\tau)=\mathbb{E}(M_0)=\mathbb{E}(M_t)\\
&=\mathbb{E}(M_t;A)+\mathbb{E}(M_t;\Omega\setminus A).
\end{aligned}
$$

Hence $\mathbb{E}(M_s;A)=\mathbb{E}(M_t;A)$ for every $A\in\mathcal{F}_s$.
:::

:::{prf:proposition} Nonnegative supermartingales stay at zero
:label: prop-absorption-of-supermartingales-at-zero

Let $X$ be a right-continuous supermartingale with nonnegative values. For almost every $\omega\in\Omega$ the following holds: if $s\geq0$
is a time with $X_s(\omega)=0$, or $s>0$ is a time with $\liminf_{u\uparrow s}X_u(\omega)=0$, then $X_t(\omega)=0$ for all $t\geq s$.
:::

:::{prf:proof}
By {prf:ref}`prop-usual-augmentation`(3) $X$ is a supermartingale with respect to the right-continuous filtration $(\mathcal{F}_{t+})$.
For $n\geq1$ let $\tau_n=\inf\{t\geq0:X_t<1/n\}$. This is a stopping time of $(\mathcal{F}_{t+})$ by {prf:ref}`thm-hitting-times`(3), and
$X_{\tau_n}\leq1/n$ on $\{\tau_n<\infty\}$ because $X$ is right continuous. Let $q\geq0$ be rational. By
{prf:ref}`thm-optional-sampling-continuous-time`(1) for the submartingale $-X$, the stopping time $\tau_n$, and the bounded stopping time
$q$ we have $X_{\min(\tau_n,q)}\geq\mathbb{E}(X_q\mid\mathcal{F}_{\tau_n+})$. The event $\{\tau_n\leq q\}$ belongs to
$\mathcal{F}_{\tau_n+}$. So

$$
\mathbb{E}(X_q;\tau_n\leq q)\leq\mathbb{E}(X_{\tau_n};\tau_n\leq q)\leq1/n .
$$

Let $A_q$ be the event that $\tau_n\leq q$ for every $n\geq1$. Then $\mathbb{E}(X_q;A_q)=0$, and so the event $N_q=A_q\cap\{X_q>0\}$ has
the probability $0$. Let $\omega$ lie in none of the countably many events $N_q$, and let $s$ be a time as in the claim. Then
$\tau_n(\omega)\leq s$ for every $n$. So for every rational $q\geq s$ we have $\omega\in A_q$, and hence $X_q(\omega)=0$. By right
continuity $X_t(\omega)=0$ for all $t\geq s$.
:::

:::{prf:example} Exit of Brownian motion from an interval
:label: ex-exit-of-brownian-motion-from-an-interval

Let $B$ be a Brownian motion whose paths are all continuous, let $a<0<b$, and let $\tau=\inf\{t\geq0:B_t\notin(a,b)\}$ be the first time
at which $B$ leaves the interval $(a,b)$. Then $\tau$ is almost surely finite, and

$$
P(B_\tau=b)=\frac{-a}{b-a},\qquad P(B_\tau=a)=\frac b{b-a},\qquad\mathbb{E}(\tau)=-ab .
$$

Moreover, for every $\lambda>0$ and with $\theta=\sqrt{2\lambda}$,

$$
\mathbb{E}(e^{-\lambda\tau})=\frac{\cosh\big(\theta(a+b)/2\big)}{\cosh\big(\theta(b-a)/2\big)} .
$$

The first time $\tau_b=\inf\{t\geq0:B_t=b\}$ at which $B$ reaches the one point $b$ is also almost surely finite, but
$\mathbb{E}(\tau_b)=\infty$ ({prf:ref}`thm-reflection-principle`(3)). Here $\mathbb{E}(B_{\tau_b})=b\neq0=\mathbb{E}(B_0)$. So the
hypothesis in {prf:ref}`thm-optional-sampling-continuous-time`(2) that $\tau$ is bounded or that the martingale is uniformly integrable
cannot be omitted.
:::

:::{prf:proof}
Almost surely $B$ is not bounded ({prf:ref}`cor-oscillation-of-brownian-motion`(2)), and so $\tau<\infty$. It is a stopping time by
{prf:ref}`thm-hitting-times`(2). By {prf:ref}`prop-martingales-of-brownian-motion` the processes $B_t$ and $B_t^2-t$ are martingales. The
stopping time $\min(\tau,t)$ is bounded, so {prf:ref}`thm-optional-sampling-continuous-time`(2) gives

$$
\mathbb{E}(B_{\min(\tau,t)})=0,\qquad\mathbb{E}(B_{\min(\tau,t)}^2)=\mathbb{E}(\min(\tau,t)).
$$

Since $|B_{\min(\tau,t)}|\leq\max(-a,b)$, we may let $t\to\infty$, by dominated and by monotone convergence: $\mathbb{E}(B_\tau)=0$ and
$\mathbb{E}(\tau)=\mathbb{E}(B_\tau^2)$. The variable $B_\tau$ has only the values $a$ and $b$. With $\pi=P(B_\tau=b)$ the first equation
is $a(1-\pi)+b\pi=0$, which gives $\pi=-a/(b-a)$. Then $\mathbb{E}(\tau)=a^2\frac b{b-a}+b^2\frac{-a}{b-a}=-ab$.

Let $m=(a+b)/2$. The process $e^{-\lambda t}\cosh(\theta(B_t-m))$ is a linear combination of the martingales
$e^{\pm\theta B_t-\theta^2t/2}$ of {prf:ref}`prop-martingales-of-brownian-motion`, because $\theta^2/2=\lambda$. Until the time $\tau$ it
is bounded by $\cosh(\theta(b-a)/2)$. As before, $\cosh(\theta m)=\mathbb{E}(e^{-\lambda\tau}\cosh(\theta(B_\tau-m)))$, and $B_\tau-m$ is
$(b-a)/2$ or $-(b-a)/2$. This is the formula.
:::

% history

Doob studied in 1940 families of random variables $x_t$, indexed by the elements $t$ of an ordered set, for which the conditional
expectation of a later variable given earlier ones is the last of the earlier ones; he calls this the property $\mathcal{E}$ (p. 455 of
{cite}`Doob1940`). The last section of the paper is on families that are indexed by the real numbers. It contains an inequality for the
supremum over an interval, and the theorem that the functions $t\mapsto x_t$ can be chosen with limits from the right at every $t$ and
with at most countably many discontinuities, and continuous from the right outside a countable set of exceptional times $t$ (Theorems 3.1
and 3.6, pp. 477–478 and 483 of {cite}`Doob1940`).

According to Kallenberg's notes, the word martingale was introduced into probability by Ville in 1939, the basic theorems on the
regularity of martingales in continuous time first appeared in a paper of Doob of 1951, and Snell and Doob extended the theory to
submartingales. The notes give Doob's book of 1953 as the original source of the optional sampling theorem and of the inequality in
Lebesgue spaces, and as the first general exposition of the theory (p. 860 of {cite}`Kallenberg2021`). We have not read the works of 1939,
1951, and 1953 for this page.

The text follows Kallenberg (Chapter 9 of {cite}`Kallenberg2021`). The direct proof of the uniform integrability in
{prf:ref}`lem-reversed-submartingales` takes the place of a decomposition of the submartingale in Kallenberg's proof. Pham's book on
stochastic control lists the theorems for right-continuous martingales with left limits without proofs (Section 1.1.4 of
{cite}`Pham2009`). Durrett computes the probabilities and the expectation in {prf:ref}`ex-exit-of-brownian-motion-from-an-interval` in the
same way, and leaves the formula for $\mathbb{E}(e^{-\lambda\tau})$ as an exercise that uses the strong Markov property (Theorems 7.5.3
and 7.5.5, pp. 376–377, and Exercise 7.5.3, p. 379 of {cite}`Durrett2019`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. Mathlib defines complete filtrations and right-continuous
filtrations in the file `Mathlib/Probability/Process/Filtration.lean` (by Kexing Ying and Rémy Degenne). All other links are to Tau Ceti,
to files by the Tau Ceti contributors. The usual augmentation and the approximation of stopping times are in the directory
`TauCeti/Probability/Process`. Reversed time, the inequalities for the supremum, optional sampling, and the behaviour at zero are in the
directory `TauCeti/Probability/Martingale`. The exit of a Brownian motion from an interval and its first visit of a point are in the
directory `TauCeti/Probability/BrownianMotion`. The regularisation of submartingales, the upcrossing inequality, and the theorems on
convergence for $t\to\infty$ were not found in these libraries for continuous time.
