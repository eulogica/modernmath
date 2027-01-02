(sec-poisson-process)=
# Poisson process

A Poisson process counts events that occur one after the other at random times, such as the calls that arrive at a telephone exchange or
the decays in a piece of radioactive matter. The numbers of the events in disjoint intervals of time are independent, and the number of
the events in an interval has a Poisson distribution whose mean is proportional to the length of the interval. Equivalently, the waiting
times between the events are independent and have the same exponential distribution. The Poisson process is the basic example of a random
process with jumps, as Brownian motion is the basic example of a random process with continuous paths.

This page contains, as its main results, the construction of the process from independent waiting times
({prf:ref}`thm-poisson-process-from-waiting-times`); the distribution of the waiting times and of the times of the events
({prf:ref}`thm-waiting-times-of-poisson-processes` and {prf:ref}`thm-jump-times-of-poisson-processes-given-their-number`); the
characterisations of the Poisson processes by the independence of the increments
({prf:ref}`thm-counting-processes-with-independent-increments` and
{prf:ref}`thm-counting-processes-with-stationary-independent-increments`) and by a martingale
({prf:ref}`thm-poisson-processes-and-compensated-martingales`); and the theorems on the sum of independent Poisson processes and on the
splitting of one Poisson process into independent ones ({prf:ref}`thm-superposition-of-poisson-processes` and
{prf:ref}`thm-thinning-of-poisson-processes`).

It also contains the definition ({prf:ref}`def-poisson-process`); martingales that belong to a Poisson process
({prf:ref}`prop-martingales-of-poisson-processes`); the strong Markov property
({prf:ref}`thm-strong-markov-property-of-poisson-processes`); the behaviour for large times
({prf:ref}`thm-limit-theorems-for-poisson-processes`); and the length of the interval between two events that contains a given time
({prf:ref}`ex-interval-between-jumps-around-a-given-time`).

**Conventions.** Random variables are defined on a probability space $(\Omega,\mathcal{F},P)$, and $\mathbb{N}=\{0,1,2,\dots\}$. The index
set of filtrations and processes is $[0,\infty)$. For a filtration $(\mathcal{F}_t)$ let $\mathcal{F}_{t+}=\bigcap_{u>t}\mathcal{F}_u$.
The Poisson distribution with the parameter $0$ is the point mass at $0$ ({prf:ref}`def-binomial-geometric-poisson`). Exponential and
gamma distributions are those of {prf:ref}`def-gamma-exponential-distributions`, with the density $x\mapsto\lambda e^{-\lambda x}$ on
$(0,\infty)$ for the exponential distribution with the rate $\lambda>0$. A real process has independent increments if the increments over
successive intervals are independent, and stationary increments if the distribution of an increment depends only on the length of the
interval ({prf:ref}`def-independent-increments`). We write $N_{t-}$ for the limit from the left at $t>0$ of a nondecreasing function $N$
on $[0,\infty)$, and $\operatorname{vol}_n$ for Lebesgue measure on $\mathbb{R}^n$. For $n\geq1$ and $t>0$ let

$$
\Delta_n(t)=\{s\in\mathbb{R}^n:0<s_1<s_2<\dots<s_n\leq t\}.
$$

(sec-pp-definition)=
## Definition and construction

:::{prf:definition} Counting processes and Poisson processes
:label: def-poisson-process

1. A *counting process* is a process $N=(N_t)_{t\geq0}$ such that every path $t\mapsto N_t(\omega)$ is a nondecreasing and
   right-continuous function from $[0,\infty)$ to $\mathbb{N}$ with $N_0(\omega)=0$. For $n\geq1$ its $n$th *jump time* is

   $$
   T_n=\inf\{t\geq0:N_t\geq n\}\in(0,\infty],
   $$

   where $\inf\emptyset=\infty$, and $T_0=0$. We say that $N$ has *unit jumps* if almost surely $N_t-N_{t-}\leq1$ for all $t>0$.
1. Let $\lambda\geq0$. A counting process $N$ is a *Poisson process* with the rate $\lambda$ with respect to a filtration
   $(\mathcal{F}_t)$ if it is adapted to $(\mathcal{F}_t)$, and if for all $s\leq t$ the increment $N_t-N_s$ is independent of
   $\mathcal{F}_s$ and has the Poisson distribution with the parameter $\lambda(t-s)$. If no filtration is named, the natural filtration
   of $N$ is meant.
:::

Since the paths are right continuous,

$$
\{T_n\leq t\}=\{N_t\geq n\}\qquad(n\geq1,\ t\geq0),
$$ (eq-pp-jump-times)

and so $N_t$ is the number of the $n\geq1$ with $T_n\leq t$. The numbers $N_t$ are finite, so a path has only finitely many jumps in a
bounded interval, and $T_n\to\infty$. A counting process has unit jumps if and only if almost surely $T_n<T_{n+1}$ for all $n$ with
$T_n<\infty$. If $N$ is adapted to $(\mathcal{F}_t)$, then all $T_n$ are stopping times of $(\mathcal{F}_t)$.

By {prf:ref}`prop-rules-for-independent-increments`(1) a counting process $N$ is a Poisson process with the rate $\lambda$ if and only if
it has independent increments and $N_t-N_s$ has the Poisson distribution with the parameter $\lambda(t-s)$ for all $s\leq t$. So for
$\lambda>0$ it has the same law as the processes that are called Poisson processes in {prf:ref}`ex-poisson-and-gamma-processes`(2). There
nothing is required of the paths. Item (3) of the next theorem shows that this is no real difference. A Poisson process with the rate $0$
is almost surely constant.

:::{prf:theorem} Construction from waiting times
:label: thm-poisson-process-from-waiting-times

Let $\lambda>0$, let $W_1,W_2,\dots$ be independent random variables that have the exponential distribution with the rate $\lambda$, and
let $T_n=W_1+\dots+W_n$. For $t\geq0$ let $N_t$ be the number of the $n\geq1$ with $T_n\leq t$.

1. Outside a null set $N$ has the paths of a counting process with unit jumps, and its jump times are $T_1,T_2,\dots$. For $n\geq1$,
   $t>0$, and every Borel set $B\subseteq\mathbb{R}^n$

   $$
   P\big(N_t=n,(T_1,\dots,T_n)\in B\big)=\lambda^ne^{-\lambda t}\operatorname{vol}_n(B\cap\Delta_n(t)),
   $$

   and $P(N_t=0)=e^{-\lambda t}$.
1. If $N$ is replaced by $0$ on this null set, then it is a Poisson process with the rate $\lambda$.
1. Every process as in {prf:ref}`ex-poisson-and-gamma-processes`(2) has a modification that is a Poisson process with the rate $\lambda$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-rules-for-gamma-distributions`(1) we have $\mathbb{E}(e^{-W_n})=\lambda/(\lambda+1)$, so
$\mathbb{E}(e^{-T_n})=(\lambda/(\lambda+1))^n\to0$. The variables $e^{-T_n}$ decrease, so their limit has the expectation $0$, and
$T_n\to\infty$ almost surely. Also $W_n>0$ for all $n$ almost surely. Where both hold, the numbers $T_n$ increase strictly to $\infty$,
and $N$ has the paths of a counting process with unit jumps and with the jump times $T_n$.

We have $P(N_t=0)=P(W_1>t)=e^{-\lambda t}$ by {prf:ref}`thm-exponential-distributions-without-memory`(1). Let $n\geq1$. The vector
$(W_1,\dots,W_n)$ has the density $w\mapsto\lambda^ne^{-\lambda(w_1+\dots+w_n)}$ on $(0,\infty)^n$. The linear map
$w\mapsto(w_1,\,w_1+w_2,\,\dots,\,w_1+\dots+w_n)$ has the determinant $1$. So by {prf:ref}`thm-linear-images-of-lebesgue-measure` the
vector $(T_1,\dots,T_n)$ has the density $s\mapsto\lambda^ne^{-\lambda s_n}$ on the set of the $s$ with $0<s_1<\dots<s_n$. The variable
$W_{n+1}$ is independent of this vector, and $N_t=n$ means almost surely that $T_n\leq t$ and $W_{n+1}>t-T_n$. Therefore, with
$D=B\cap\Delta_n(t)$,

$$
P\big(N_t=n,\,(T_1,\dots,T_n)\in B\big)=\int_D\lambda^ne^{-\lambda s_n}\,e^{-\lambda(t-s_n)}\,ds=\lambda^ne^{-\lambda t}\operatorname{vol}_n(D).
$$

(2) Let $0=t_0<t_1<\dots<t_k$, let $n_1,\dots,n_k\in\mathbb{N}$, and let $n=n_1+\dots+n_k$. Let $C$ be the event that
$N_{t_j}-N_{t_{j-1}}=n_j$ for $j=1,\dots,k$. It is the event that $N_{t_k}=n$ and that exactly $n_j$ of the numbers $T_1,\dots,T_n$ lie in
$(t_{j-1},t_j]$ for every $j$. For numbers $s_1<\dots<s_n$ this condition says that the first $n_1$ of them lie in $(t_0,t_1]$, the next
$n_2$ in $(t_1,t_2]$, and so on. So by (1)

$$
P(C)=\lambda^ne^{-\lambda t_k}\prod_{j=1}^kv_j,\quad v_j=\operatorname{vol}_{n_j}(\{r\in\mathbb{R}^{n_j}:t_{j-1}<r_1<\dots<r_{n_j}\leq t_j\}),
$$

with $v_j=1$ if $n_j=0$. Up to a null set the cube $(t_{j-1},t_j]^{n_j}$ is the disjoint union of the $n_j!$ sets that arise from the set
in the definition of $v_j$ by permutations of the coordinates. So $v_j=(t_j-t_{j-1})^{n_j}/n_j!$, and

$$
P(C)=\prod_{j=1}^ke^{-\lambda(t_j-t_{j-1})}\frac{(\lambda(t_j-t_{j-1}))^{n_j}}{n_j!}.
$$

Hence the increments $N_{t_j}-N_{t_{j-1}}$ are independent and have the Poisson distributions with the parameters $\lambda(t_j-t_{j-1})$.
By {prf:ref}`prop-rules-for-independent-increments`(1) this is the claim.

(3) Let $N'$ be such a process. For $q\leq r$ the variable $N'_r-N'_q$ has a Poisson distribution, so it is almost surely in $\mathbb{N}$.
So there is a null set $Z\in\mathcal{F}$ outside which $N'_0=0$, all $N'_q$ with rational $q\geq0$ are in $\mathbb{N}$, and
$N'_q\leq N'_r$ for all rational $q\leq r$. Outside $Z$ let $N_t$ be the minimum of the numbers $N'_q$ with rational $q>t$. The function
$t\mapsto N_t$ is nondecreasing with values in $\mathbb{N}$. It is right continuous, because the rational numbers $q>t$ are the rational
numbers that are larger than some $u>t$. Let $t\geq0$, and let $q_k>t$ be rational numbers that decrease to $t$. Outside $Z$ we have
$N'_{q_k}=N_t$ for all large $k$. So Fatou's lemma, applied to the indicator functions, gives

$$
P(N_t\neq N'_t)\leq\liminf_{k\to\infty}P(N'_{q_k}\neq N'_t)=\lim_{k\to\infty}\big(1-e^{-\lambda(q_k-t)}\big)=0.
$$

In particular $N_0=0$ almost surely. We put $N=0$ on $Z$ and where $N_0\neq0$. Then $N$ is a counting process and a modification of $N'$.
So it has the same finite-dimensional distributions as $N'$, and it is a Poisson process with the rate $\lambda$ by
{prf:ref}`prop-rules-for-independent-increments`(1).
:::

:::{prf:theorem} Waiting times
:label: thm-waiting-times-of-poisson-processes

Let $\lambda>0$, and let $N$ be a counting process with the jump times $T_1,T_2,\dots$. The following are equivalent:

- (a) $N$ is a Poisson process with the rate $\lambda$;
- (b) almost surely all $T_n$ are finite, and the waiting times $W_n=T_n-T_{n-1}$ for $n\geq1$ are independent and have the exponential
  distribution with the rate $\lambda$.

In this case $N$ has unit jumps, and $T_n$ has the gamma distribution with the shape parameter $n$ and the rate $\lambda$.
:::

:::{prf:proof}
Assume (b). By {eq}`eq-pp-jump-times` the number $N_t$ is the number of the $n\geq1$ with $T_n\leq t$. So (a) holds by
{prf:ref}`thm-poisson-process-from-waiting-times`(2).

Assume (a). Let $N'$ be a Poisson process with the rate $\lambda$ that is constructed as in
{prf:ref}`thm-poisson-process-from-waiting-times` from independent variables, which exist by
{prf:ref}`thm-independent-variables-and-products`(3), and let $T'_n$ be its jump times. By
{prf:ref}`prop-rules-for-independent-increments`(2) the processes $N$ and $N'$ have the same law. If $T_n<\infty$, then $N_t\geq n$ for
all $t\geq T_n$. So $T_n$ is the infimum of the rational numbers $q\geq0$ with $N_q\geq n$. Hence the sequence $(T_n)$ is a measurable
function of the family $(N_q)$ with rational $q\geq0$, and $(T'_n)$ is the same function of $(N'_q)$. So the sequences $(T_n)$ and
$(T'_n)$ have the same distribution. Since (b) holds for $N'$, it holds for $N$.

Under these conditions $W_n>0$ for all $n$ almost surely, and so $N$ has unit jumps. The distribution of $T_n$ follows from
{prf:ref}`thm-rules-for-gamma-distributions`(3).
:::

:::{prf:theorem} Jump times for a given number of jumps
:label: thm-jump-times-of-poisson-processes-given-their-number

Let $N$ be a Poisson process with the rate $\lambda>0$ and with the jump times $T_1,T_2,\dots$, let $t>0$, and let $n\geq1$.

1. Let $U_1,\dots,U_n$ be independent and uniformly distributed on $(0,t]$, and let $V_1\leq\dots\leq V_n$ be the same numbers in
   increasing order. Then

   $$
   \begin{aligned}
   P\big((T_1,\dots,T_n)\in B\bigm|N_t=n\big)&=P\big((V_1,\dots,V_n)\in B\big)\\
   &=\frac{n!}{t^n}\operatorname{vol}_n(B\cap\Delta_n(t))
   \end{aligned}
   $$

   for every Borel set $B\subseteq\mathbb{R}^n$.
1. Let $0\leq s\leq t$. For given $N_t=n$ the variable $N_s$ has the binomial distribution with the parameters $n$ and $s/t$, that is,

   $$
   P(N_s=k\mid N_t=n)=\binom nk\Big(\frac st\Big)^k\Big(1-\frac st\Big)^{n-k}\qquad(0\leq k\leq n).
   $$
:::

:::{prf:proof}
(1) By {prf:ref}`thm-waiting-times-of-poisson-processes` the formula in {prf:ref}`thm-poisson-process-from-waiting-times`(1) holds for
$N$. Let $D=B\cap\Delta_n(t)$. The formula gives $P(N_t=n,\,(T_1,\dots,T_n)\in B)=\lambda^ne^{-\lambda t}\operatorname{vol}_n(D)$, and
$P(N_t=n)=\lambda^ne^{-\lambda t}t^n/n!$. The quotient is the last term of the claim. Almost surely the numbers $U_1,\dots,U_n$ are
different. For every permutation $\pi$ of $\{1,\dots,n\}$ the vector $(U_{\pi(1)},\dots,U_{\pi(n)})$ is uniformly distributed on
$(0,t]^n$, so it lies in $D$ with the probability $t^{-n}\operatorname{vol}_n(D)$. The event $(V_1,\dots,V_n)\in B$ is, up to a null set,
the disjoint union of these $n!$ events.

(2) For given $N_t=n$ the number $N_s$ is the number of the $i\leq n$ with $T_i\leq s$. By (1) it is distributed like the number of the
$i\leq n$ with $V_i\leq s$, which is the number of the $i\leq n$ with $U_i\leq s$. This is a sum of $n$ independent variables that have
the Bernoulli distribution with the parameter $s/t$. So the claim follows from {prf:ref}`thm-binomial-distribution`.
:::

So a Poisson process on $(0,t]$ is obtained if one chooses a random number of points that has the Poisson distribution with the parameter
$\lambda t$, and then places this number of points independently and uniformly in $(0,t]$. The page on compound Poisson processes
([](#sec-compound-poisson-processes)) uses this construction for general spaces in the place of $(0,t]$.

(sec-pp-independent-increments)=
## Counting processes with independent increments

:::{prf:theorem} Counting processes with independent increments
:label: thm-counting-processes-with-independent-increments

1. Let $N$ be a counting process with independent increments and with unit jumps, and let $P(N_t\neq N_{t-})=0$ for every $t>0$. Then
   $m(t)=\mathbb{E}(N_t)$ is finite for every $t\geq0$, the function $m$ is nondecreasing and continuous, and $N_t-N_s$ has the Poisson
   distribution with the parameter $m(t)-m(s)$ for all $s\leq t$.
1. Conversely, let $m\colon[0,\infty)\to[0,\infty)$ be a nondecreasing continuous function with $m(0)=0$, and let $N$ be a Poisson process
   with the rate $1$. Then $(N_{m(t)})_{t\geq0}$ is a counting process with the properties in (1), and $\mathbb{E}(N_{m(t)})=m(t)$.
:::

:::{prf:proof}
(1) Let $s<t$. For $n\geq1$ and $0\leq k\leq n$ let $t_{n,k}=s+k(t-s)/n$. For $k\geq1$ let $p_{n,k}$ be the probability that
$N_{t_{n,k}}\neq N_{t_{n,k-1}}$, and let $p_n=\max_kp_{n,k}$.

We show that $p_n\to0$. Otherwise there are $\varepsilon>0$, infinitely many $n$, and for each of them an interval
$I_n=(t_{n,k-1},t_{n,k}]$ such that $N$ has a jump in $I_n$ with a probability of at least $\varepsilon$. By compactness we can choose the
numbers $n$ in such a way that the end points of the intervals $I_n$ converge to a point $r\in[s,t]$. By Fatou's lemma, applied to the
indicator functions of the complements, the probability that $N$ has a jump in $I_n$ for infinitely many of these $n$ is at least
$\varepsilon$. A path has only finitely many jump times in $(s,t]$. So if $I_n$ contains a jump time for infinitely many $n$, then one
jump time lies in infinitely many of the $I_n$, and it is equal to $r$. Hence $r>0$ and $P(N_r\neq N_{r-})\geq\varepsilon$, a
contradiction.

Let $B_n$ be the number of the $k\in\{1,\dots,n\}$ with $N_{t_{n,k}}\neq N_{t_{n,k-1}}$. Almost surely the finitely many jumps of $N$ in
$(s,t]$ have the height $1$. If $n$ is large, they lie in different intervals $(t_{n,k-1},t_{n,k}]$, and so $B_n=N_t-N_s$. By the
independence of the increments and by dominated convergence, for every $z\in\mathbb{C}$ with $|z|\leq1$,

$$
\prod_{k=1}^n\big(1-(1-z)\,p_{n,k}\big)=\mathbb{E}(z^{B_n})\to\mathbb{E}(z^{N_t-N_s})\qquad(n\to\infty).
$$ (eq-pp-bernoulli-products)

We use the inequality $|\log(1-x)+x|\leq|x|^2$ for the principal value of the logarithm and complex $x$ with $|x|\leq\frac12$. Let first
$z=\frac12$. The limit in {eq}`eq-pp-bernoulli-products` is a number $a\in(0,1]$, and for large $n$ the inequality gives

$$
\Big|\sum_{k=1}^n\log\big(1-\tfrac12p_{n,k}\big)+\tfrac12\sum_{k=1}^np_{n,k}\Big|\leq\tfrac14p_n\sum_{k=1}^np_{n,k}.
$$

The first sum converges to $\log a$, and $p_n\to0$. So $\sum_kp_{n,k}$ is bounded and converges to the number $c=-2\log a$. Now let
$|z|=1$. The same inequality gives

$$
\sum_{k=1}^n\log\big(1-(1-z)\,p_{n,k}\big)\to-(1-z)\,c,
$$

because the error is at most $4p_n\sum_kp_{n,k}$. So $\mathbb{E}(z^{N_t-N_s})=e^{c(z-1)}$ for $|z|=1$ by {eq}`eq-pp-bernoulli-products`.
By {prf:ref}`thm-sums-of-poisson-variables`(1) and {prf:ref}`thm-uniqueness-characteristic-functions` the variable $N_t-N_s$ has the
Poisson distribution with the parameter $c$, and $c$ is its expectation. For $s=0$ this shows that $m(t)$ is finite, and in general
$c=m(t)-m(s)$.

The function $m$ is nondecreasing. For $t'\downarrow t$ we have $N_{t'}\to N_t$, and for $t'\uparrow t$ we have $N_{t'}\to N_{t-}=N_t$
almost surely. So $m$ is continuous by dominated convergence.

(2) Since $m$ is nondecreasing and continuous, the paths of $M_t=N_{m(t)}$ are nondecreasing and right continuous, and $M_0=N_0=0$. The
increments of $M$ over successive intervals are increments of $N$ over successive intervals, so they are independent, and
$\mathbb{E}(M_t)=m(t)$ by {prf:ref}`thm-sums-of-poisson-variables`(2). For $0\leq t'<t$ we have $P(M_t\neq M_{t'})=1-e^{-(m(t)-m(t'))}$,
which tends to $0$ for $t'\uparrow t$. So $P(M_t\neq M_{t-})=0$. Finally, $M_t-M_{t-}$ is $0$ if $m(t')=m(t)$ for some $t'<t$, and
otherwise it is equal to $N_{m(t)}-N_{m(t)-}$. By {prf:ref}`thm-waiting-times-of-poisson-processes` the process $N$ has unit jumps, and so
$M$ has unit jumps.
:::

A process as in (1) is called an *inhomogeneous Poisson process* with the *mean function* $m$. By (2) and
{prf:ref}`prop-rules-for-independent-increments`(2) it has the same law as a Poisson process with the rate $1$ in which the time runs
according to the function $m$.

:::{prf:theorem} Stationary independent increments
:label: thm-counting-processes-with-stationary-independent-increments

Let $N$ be a counting process with stationary independent increments.

1. There is exactly one number $\lambda\in[0,\infty)$ with $P(N_t=0)=e^{-\lambda t}$ for all $t\geq0$.
1. The following are equivalent:
   - (a) $N$ is a Poisson process with the rate $\lambda$;
   - (b) $N$ has unit jumps;
   - (c) $\frac1hP(N_h\geq2)\to0$ for $h\downarrow0$.

   In this case $\frac1hP(N_h=1)\to\lambda$ for $h\downarrow0$.
:::

:::{prf:proof}
(1) Let $q(t)=P(N_t=0)$. For $s,t\geq0$ the event $N_{s+t}=0$ means that $N_s=0$ and $N_{s+t}-N_s=0$. So $q(s+t)=q(s)q(t)$. The paths are
right continuous with $N_0=0$, and so $q(h)\to1$ for $h\downarrow0$. Hence $q(1)=q(1/n)^n>0$, since $q(1/n)>0$ for large $n$. Let
$\lambda=-\log q(1)$. Then $q(r)=e^{-\lambda r}$ for all rational $r\geq0$, and this holds for all real $r\geq0$ because $q$ is
nonincreasing.

(2) Assume (a), and let $x=\lambda h$. Then $\frac1hP(N_h=1)=\lambda e^{-x}\to\lambda$, and

$$
P(N_h\geq2)=1-e^{-x}(1+x)=\int_0^xue^{-u}\,du\leq\tfrac12\lambda^2h^2.
$$

So (c) holds.

Assume (c), and let $t>0$. If $N$ has a jump of a height of at least $2$ in $(0,t]$, then for every $n\geq1$ one of the increments
$N_{kt/n}-N_{(k-1)t/n}$ with $1\leq k\leq n$ is at least $2$. The probability of this event is at most $nP(N_{t/n}\geq2)$, which tends to
$0$ for $n\to\infty$. So (b) holds.

Assume (b). For $0<h\leq t$ we have $P(N_t\neq N_{t-})\leq P(N_t\neq N_{t-h})=1-e^{-\lambda h}$. So $P(N_t\neq N_{t-})=0$. By
{prf:ref}`thm-counting-processes-with-independent-increments`(1) the increment $N_t-N_s$ has a Poisson distribution. The probability of
the value $0$ is $e^{-\lambda(t-s)}$, so its parameter is $\lambda(t-s)$. Hence (a) holds by
{prf:ref}`prop-rules-for-independent-increments`(1).
:::

Condition (c) says that two events are very improbable in a short interval. Together with the independence and the stationarity of the
increments this leads to the Poisson process without any assumption about the distribution of $N_t$.

(sec-pp-martingales)=
## Martingales and the strong Markov property

:::{prf:proposition} Martingales of a Poisson process
:label: prop-martingales-of-poisson-processes

Let $N$ be a Poisson process with the rate $\lambda\geq0$ with respect to $(\mathcal{F}_t)$. The following processes are right-continuous
martingales with respect to $(\mathcal{F}_t)$:

1. $N_t-\lambda t$ and $(N_t-\lambda t)^2-\lambda t$;
1. $z^{N_t}e^{-\lambda t(z-1)}$ for every $z\in\mathbb{C}\setminus\{0\}$, in particular $e^{uN_t-\lambda t(e^u-1)}$ for every
   $u\in\mathbb{C}$.
:::

:::{prf:proof}
Let $s\leq t$. The increment $N_t-N_s$ is independent of $\mathcal{F}_s$ and has the Poisson distribution with the parameter
$\lambda(t-s)$. We use {prf:ref}`prop-conditional-expectation-independence` and {prf:ref}`thm-sums-of-poisson-variables` and
{prf:ref}`thm-pull-out-property`. All powers of $N_t$ and all variables $z^{N_t}$ are integrable by
{prf:ref}`thm-sums-of-poisson-variables`(1).

(1) Let $M_t=N_t-\lambda t$. Then $\mathbb{E}(M_t-M_s\mid\mathcal{F}_s)=\mathbb{E}(N_t-N_s)-\lambda(t-s)=0$, and
$\mathbb{E}((M_t-M_s)^2\mid\mathcal{F}_s)=\operatorname{Var}(N_t-N_s)=\lambda(t-s)$. Since $M_t^2=M_s^2+2M_s(M_t-M_s)+(M_t-M_s)^2$, it
follows that $\mathbb{E}(M_t^2\mid\mathcal{F}_s)=M_s^2+\lambda(t-s)$.

(2) We have $\mathbb{E}(z^{N_t}\mid\mathcal{F}_s)=z^{N_s}\,\mathbb{E}(z^{N_t-N_s})=z^{N_s}e^{\lambda(t-s)(z-1)}$.
:::

The first martingale $N_t-\lambda t$ determines the process, among the counting processes with unit jumps.

:::{prf:theorem} Characterisation by the compensated process
:label: thm-poisson-processes-and-compensated-martingales

Let $N$ be a counting process with unit jumps that is adapted to $(\mathcal{F}_t)$, and let $\lambda\geq0$. If $(N_t-\lambda t)_{t\geq0}$
is a martingale with respect to $(\mathcal{F}_t)$, then $N$ is a Poisson process with the rate $\lambda$ with respect to
$(\mathcal{F}_t)$.

In particular, a Poisson process with respect to $(\mathcal{F}_t)$ is also a Poisson process, with the same rate, with respect to
$(\mathcal{F}_{t+})$ and with respect to the usual augmentation of $(\mathcal{F}_t)$.
:::

:::{prf:proof}
Since $N_0=0$, all $N_t$ are integrable with $\mathbb{E}(N_t)=\lambda t$. Let $0\leq s<t$, $A\in\mathcal{F}_s$, and $u\in\mathbb{R}$. For
$r>s$ let $H_r=1_Ae^{iu(N_{r-}-N_s)}$. We show first that

$$
\mathbb{E}\Big(\sum_{s<r\leq t}H_r\,(N_r-N_{r-})\Big)=\lambda\,\mathbb{E}\Big(\int_s^tH_r\,dr\Big),
$$ (eq-pp-compensation-formula)

where the sum has only finitely many terms that are not $0$. For $n\geq1$ let $t_{n,k}=s+k(t-s)/n$, and let
$H^n_r=1_Ae^{iu(N_{t_{n,k-1}}-N_s)}$ for $r\in(t_{n,k-1},t_{n,k}]$ and $1\leq k\leq n$. This random variable is bounded and measurable
with respect to $\mathcal{F}_{t_{n,k-1}}$. So the martingale property gives

$$
\begin{aligned}
\mathbb{E}\Big(\sum_{s<r\leq t}H^n_r\,(N_r-N_{r-})\Big)&=\sum_{k=1}^n\mathbb{E}\big(H^n_{t_{n,k}}(N_{t_{n,k}}-N_{t_{n,k-1}})\big)\\
&=\lambda\sum_{k=1}^n\mathbb{E}(H^n_{t_{n,k}})\,\frac{t-s}n=\lambda\,\mathbb{E}\Big(\int_s^tH^n_r\,dr\Big).
\end{aligned}
$$

For $n\to\infty$ and fixed $r\in(s,t]$ the left end points of the intervals that contain $r$ converge to $r$ from the left, and so
$H^n_r=H_r$ for all large $n$. The sum on the left is bounded by $N_t$ in absolute value, and the integral on the right by $t-s$. So
{eq}`eq-pp-compensation-formula` follows by dominated convergence.

At a jump of the height $1$ at the time $r$ the function $r\mapsto1_Ae^{iu(N_r-N_s)}$ changes by $(e^{iu}-1)H_r$, and it is constant
between the jumps. Hence almost surely

$$
1_Ae^{iu(N_t-N_s)}=1_A+(e^{iu}-1)\sum_{s<r\leq t}H_r\,(N_r-N_{r-}).
$$

Let $f(t)=\mathbb{E}(1_Ae^{iu(N_t-N_s)})$ for $t\geq s$. For every $\omega$ we have $H_r=1_Ae^{iu(N_r-N_s)}$ except at finitely many
$r\in(s,t]$. So {eq}`eq-pp-compensation-formula` and Fubini's theorem give

$$
f(t)=P(A)+\lambda(e^{iu}-1)\int_s^tf(r)\,dr\qquad(t\geq s).
$$

The function $f$ is bounded, so it is continuous by this equation, and then it is continuously differentiable. It follows that

$$
\mathbb{E}\big(1_Ae^{iu(N_t-N_s)}\big)=P(A)\,e^{\lambda(t-s)(e^{iu}-1)}.
$$ (eq-pp-conditional-characteristic-function)

For $A=\Omega$ this shows that $N_t-N_s$ has the Poisson distribution with the parameter $\lambda(t-s)$. So the right-hand side is
$P(A)\,\mathbb{E}(e^{iu(N_t-N_s)})$. Since $e^{iv1_A}=1+(e^{iv}-1)1_A$, it follows for all $u,v\in\mathbb{R}$ that

$$
\mathbb{E}\big(e^{iv1_A+iu(N_t-N_s)}\big)=\mathbb{E}(e^{iv1_A})\,\mathbb{E}\big(e^{iu(N_t-N_s)}\big),
$$

and $N_t-N_s$ is independent of $1_A$ by {prf:ref}`cor-independence-characteristic-functions`(2). So $N_t-N_s$ is independent of
$\mathcal{F}_s$.

For the last claim let $N$ be a Poisson process with respect to $(\mathcal{F}_t)$. It has unit jumps, for $\lambda>0$ by
{prf:ref}`thm-waiting-times-of-poisson-processes`. By {prf:ref}`prop-martingales-of-poisson-processes`(1) and
{prf:ref}`prop-usual-augmentation`(3) the process $N_t-\lambda t$ is a martingale also with respect to the two larger filtrations.
:::

:::{prf:theorem} Strong Markov property of Poisson processes
:label: thm-strong-markov-property-of-poisson-processes

Let $N$ be a Poisson process with the rate $\lambda$ with respect to $(\mathcal{F}_t)$, and let $\tau$ be a stopping time of the
filtration $(\mathcal{F}_{t+})$ that is finite almost surely. Let $N'_t=N_{\tau+t}-N_\tau$ on $\{\tau<\infty\}$ and $N'_t=0$ on
$\{\tau=\infty\}$. Then $N'$ is a Poisson process with the rate $\lambda$, and it is independent of the $\sigma$-algebra
$\mathcal{F}_{\tau+}$ of the past of $\tau$ with respect to $(\mathcal{F}_{t+})$.
:::

:::{prf:proof}
By {prf:ref}`thm-poisson-processes-and-compensated-martingales` the process $N$ is a Poisson process with respect to $(\mathcal{F}_{t+})$.
So we can assume that $(\mathcal{F}_t)$ is right continuous. Then $\mathcal{F}_{\tau+}=\mathcal{F}_\tau$. For $t\geq0$ the map $\tau+t$ is
a stopping time by {prf:ref}`prop-rules-for-stopping-times`(2). Let $\mathcal{G}_t$ be the $\sigma$-algebra of its past. Then
$\mathcal{G}_0=\mathcal{F}_\tau$ and $\mathcal{G}_s\subseteq\mathcal{G}_t$ for $s\leq t$, and $N'_t$ is measurable with respect to
$\mathcal{G}_t$ by {prf:ref}`prop-adapted-progressive-predictable` and {prf:ref}`prop-measurability-of-stopped-processes`. The paths of
$N'$ are those of a counting process.

Let $s\leq t$, $u\in\mathbb{R}$, and $\psi=\lambda(e^{iu}-1)$. By {prf:ref}`prop-martingales-of-poisson-processes`(2) the process
$M_r=e^{iuN_r-r\psi}$ is a right-continuous martingale. Let $j\in\mathbb{N}$, and let $\tau_j=\min(\tau,j)$.
{prf:ref}`thm-optional-sampling-continuous-time`(2), applied to the real and the imaginary part of $M$ and to the bounded stopping times
$\tau_j+s\leq\tau_j+t$, gives

$$
\mathbb{E}(M_{\tau_j+t}\mid\mathcal{F}_{\tau_j+s})=M_{\tau_j+s}.
$$

We multiply by the bounded random variable $e^{(t-s)\psi}/M_{\tau_j+s}$, which is measurable with respect to $\mathcal{F}_{\tau_j+s}$, and
obtain

$$
\mathbb{E}\big(e^{iu(N_{\tau_j+t}-N_{\tau_j+s})}\bigm|\mathcal{F}_{\tau_j+s}\big)=e^{(t-s)\psi}.
$$

Let $A\in\mathcal{G}_s$ and $A_j=A\cap\{\tau\leq j\}$. Since $\{\tau\leq j\}=\{\tau+s\leq j+s\}$ and $\tau_j+s=\min(\tau+s,j+s)$,
{prf:ref}`prop-rules-for-stopping-times`(4) shows that $A_j\in\mathcal{F}_{\tau_j+s}$. On $A_j$ we have
$N_{\tau_j+t}-N_{\tau_j+s}=N'_t-N'_s$. So $\mathbb{E}(1_{A_j}e^{iu(N'_t-N'_s)})=P(A_j)\,e^{(t-s)\psi}$, and for $j\to\infty$

$$
\mathbb{E}\big(1_Ae^{iu(N'_t-N'_s)}\big)=P(A)\,e^{\lambda(t-s)(e^{iu}-1)}.
$$

This is equation {eq}`eq-pp-conditional-characteristic-function` for $N'$ and $(\mathcal{G}_t)$. As in the proof of
{prf:ref}`thm-poisson-processes-and-compensated-martingales` it follows that $N'$ is a Poisson process with the rate $\lambda$ with
respect to $(\mathcal{G}_t)$.

Let $A\in\mathcal{G}_0$ and $0=t_0<t_1<\dots<t_k$. For every $j$ the increment $N'_{t_j}-N'_{t_{j-1}}$ is independent of
$\mathcal{G}_{t_{j-1}}$, which contains $A$ and the earlier increments. So $1_A$ and these $k$ increments are independent. Hence $A$ is
independent of all events that depend on finitely many of the variables $N'_t$. These events form a $\pi$-system, and so $\mathcal{G}_0$
is independent of $N'$ by {prf:ref}`thm-independent-pi-systems`.
:::

For $\tau=T_n$ the theorem says that the process starts anew at every jump. By
{prf:ref}`thm-independent-increments-and-markov-processes`(1) a Poisson process is a homogeneous Markov process with the transition
function $p_t(n)(\{n+k\})=e^{-\lambda t}(\lambda t)^k/k!$ of {prf:ref}`ex-poisson-and-gaussian-transition-functions`(2). It is a Feller
process with values in $\mathbb{N}$, and its generator is the bounded operator $Af(n)=\lambda(f(n+1)-f(n))$
({prf:ref}`ex-generators-of-feller-processes`(2)).

(sec-pp-superposition)=
## Sums and splittings

:::{prf:theorem} Superposition
:label: thm-superposition-of-poisson-processes

Let $N^1,N^2,\dots$ be a finite or infinite sequence of independent Poisson processes with the rates $\lambda_1,\lambda_2,\dots$, and let
$\lambda=\sum_i\lambda_i<\infty$.

1. After a change on a null set, $N_t=\sum_iN^i_t$ is a Poisson process with the rate $\lambda$.
1. Almost surely no two of the processes $N^1,N^2,\dots$ have a common jump time.
1. Let $\lambda>0$, let $T_1$ be the first jump time of $N$, and let $I$ be the index of the process that has a jump at $T_1$. Then $I$
   and $T_1$ are independent, and $P(I=i)=\lambda_i/\lambda$ for every $i$.
:::

:::{prf:proof}
(1) By monotone convergence $\mathbb{E}(N_t)=\lambda t$, so almost surely $N_t<\infty$ for all $t\in\mathbb{N}$, and hence for all
$t\geq0$. Where this holds, for every $k\in\mathbb{N}$ only finitely many of the numbers $N^i_k$ are not $0$. So on $[0,k]$ the path of
$N$ is a finite sum of paths of the $N^i$, and it is the path of a counting process. On the null set that is left we put $N=0$. For
$s\leq t$ the increment $N_t-N_s$ is the sum of the independent variables $N^i_t-N^i_s$. The finite partial sums have Poisson
distributions with the parameters $\sum_{i\leq n}\lambda_i(t-s)$ by {prf:ref}`thm-sums-of-poisson-variables`(3). Their characteristic
functions converge to that of the Poisson distribution with the parameter $\lambda(t-s)$, which is therefore the distribution of
$N_t-N_s$. For $t_0\leq\dots\leq t_k$ the variables $N^i_{t_j}-N^i_{t_{j-1}}$ for all $i$ and $j$ are independent. So the sums over $i$
are independent for $j=1,\dots,k$ by {prf:ref}`prop-independent-blocks`. Now {prf:ref}`prop-rules-for-independent-increments`(1) gives the
claim.

(2) If two of the processes have a common jump time, then $N$ has a jump of a height of at least $2$ at this time. For $\lambda>0$ this
has the probability $0$ by {prf:ref}`thm-waiting-times-of-poisson-processes`, and for $\lambda=0$ there are almost surely no jumps.

(3) By (2) the index $I$ is defined almost surely. Let $R$ be the first jump time of $N^i$, and let $R'$ be the first jump time of
$\sum_{j\neq i}N^j$. By (1) we have $P(R'>r)=e^{-(\lambda-\lambda_i)r}$, and $R$ and $R'$ are independent. If $\lambda_i>0$, then $R$ has
the exponential distribution with the rate $\lambda_i$, and so

$$
P(I=i,\,T_1>t)=P(t<R<R')=\int_t^\infty\lambda_ie^{-\lambda_ir}\,e^{-(\lambda-\lambda_i)r}\,dr=\frac{\lambda_i}\lambda\,e^{-\lambda t}
$$

for every $t\geq0$. If $\lambda_i=0$, both sides are $0$. For $t=0$ we obtain $P(I=i)=\lambda_i/\lambda$, and $P(T_1>t)=e^{-\lambda t}$.
This proves the independence.
:::

:::{prf:theorem} Thinning
:label: thm-thinning-of-poisson-processes

Let $N$ be a Poisson process with the rate $\lambda$. Let $Z_1,Z_2,\dots$ be independent random variables with values in a measurable
space $E$ that all have the distribution $\nu$, and let the sequence $(Z_n)$ be independent of $N$. Let $E_1,E_2,\dots$ be a finite or
infinite sequence of disjoint measurable sets with the union $E$, and let $N^i_t$ be the number of the $n$ with $1\leq n\leq N_t$ and
$Z_n\in E_i$. Then $N^1,N^2,\dots$ are independent Poisson processes with the rates $\lambda\nu(E_1),\lambda\nu(E_2),\dots$.
:::

:::{prf:proof}
It is enough to consider a finite sequence $E_1,\dots,E_l$, since the independence of a sequence of processes is the independence of every
finite part of it, and the remaining sets can be replaced by their union. Let $p_i=\nu(E_i)$. All $N^i$ are counting processes.

Let $0=t_0<t_1<\dots<t_k$, let $h_j=t_j-t_{j-1}$, and let $n_{i,j}\in\mathbb{N}$ for $1\leq i\leq l$ and $1\leq j\leq k$. Let
$n_j=\sum_in_{i,j}$ and $s_j=n_1+\dots+n_j$. The event that $N^i_{t_j}-N^i_{t_{j-1}}=n_{i,j}$ for all $i$ and $j$ is the intersection of
two events. The first is that $N_{t_j}-N_{t_{j-1}}=n_j$ for all $j$. The second is that, for all $i$ and $j$, exactly $n_{i,j}$ of the
$Z_n$ with $s_{j-1}<n\leq s_j$ lie in $E_i$. They are independent. For every $j$ there are $n_j!/\prod_in_{i,j}!$ ways to distribute the
$n_j$ indices, so the probability of the intersection is, with $0^0=1$,

$$
\begin{aligned}
&\prod_{j=1}^k\bigg(e^{-\lambda h_j}\frac{(\lambda h_j)^{n_j}}{n_j!}\cdot\frac{n_j!}{\prod_in_{i,j}!}\prod_{i=1}^lp_i^{n_{i,j}}\bigg)\\
&\qquad=\prod_{j=1}^k\prod_{i=1}^le^{-\lambda p_ih_j}\frac{(\lambda p_ih_j)^{n_{i,j}}}{n_{i,j}!},
\end{aligned}
$$

because $p_1+\dots+p_l=1$. Hence all the increments $N^i_{t_j}-N^i_{t_{j-1}}$ are independent, and they have the Poisson distributions
with the parameters $\lambda p_ih_j$. So each $N^i$ is a Poisson process with the rate $\lambda p_i$ by
{prf:ref}`prop-rules-for-independent-increments`(1). Moreover the random vectors $(N^i_{t_1},\dots,N^i_{t_k})$ for $i=1,\dots,l$ are
independent. Since the events that depend on finitely many times form a $\pi$-system that generates the $\sigma$-algebra of $N^i$, the
processes are independent by {prf:ref}`thm-independent-pi-systems`.
:::

For example, let every event of a Poisson process be kept with the probability $p$ and be removed with the probability $1-p$,
independently of all others. Then the kept events and the removed events form two independent Poisson processes with the rates $\lambda p$
and $\lambda(1-p)$. The independence is remarkable, because the number of the kept events seems to contain information about the number of
the removed ones.

(sec-pp-large-times)=
## Large times and the interval around a given time

:::{prf:theorem} Limit theorems for large times
:label: thm-limit-theorems-for-poisson-processes

Let $N$ be a Poisson process with the rate $\lambda\geq0$.

1. $N_t/t\to\lambda$ almost surely for $t\to\infty$.
1. $\mathbb{E}\big(\sup_{s\leq t}|N_s-\lambda s|^2\big)\leq4\lambda t$ for every $t\geq0$.
1. If $\lambda>0$, then $(N_t-\lambda t)/\sqrt{\lambda t}$ converges in distribution to the normal distribution $N(0,1)$ for $t\to\infty$.
:::

:::{prf:proof}
(1) The variables $N_n-N_{n-1}$ for $n\geq1$ are independent, and they have the same distribution with the expectation $\lambda$. So
$N_n/n\to\lambda$ almost surely for the integers $n\to\infty$ by {prf:ref}`thm-strong-law-of-large-numbers`. For $n\leq t\leq n+1$ and
$n\geq1$ we have

$$
\frac n{n+1}\cdot\frac{N_n}n\leq\frac{N_t}t\leq\frac{n+1}n\cdot\frac{N_{n+1}}{n+1},
$$

and both bounds converge to $\lambda$.

(2) The process $M_t=N_t-\lambda t$ is a right-continuous martingale, and $\mathbb{E}(M_t^2)=\lambda t$, by
{prf:ref}`prop-martingales-of-poisson-processes`(1). So the claim is {prf:ref}`thm-lp-inequality-continuous-time` for $|M|$ and $p=2$.

(3) Let $u\in\mathbb{R}$ and $x=\lambda t$. By {prf:ref}`thm-sums-of-poisson-variables`(1) the characteristic function of
$(N_t-\lambda t)/\sqrt{\lambda t}$ has at $u$ the value

$$
\exp\big(x\,(e^{iu/\sqrt x}-1-iu/\sqrt x)\big).
$$

For $x\to\infty$ the exponent converges to $-u^2/2$, since $e^{iy}-1-iy=-\frac12y^2+O(|y|^3)$ for $y\to0$. So the claim follows from
{prf:ref}`cor-convergence-in-distribution-characteristic-functions`.
:::

:::{prf:example} The interval around a given time
:label: ex-interval-between-jumps-around-a-given-time

Let $N$ be a Poisson process with the rate $\lambda>0$, and let $t>0$. Let $A_t=t-T_{N_t}$ be the time that has passed since the last jump
before or at the time $t$, or since the time $0$ if there is no such jump. Let $R_t=T_{N_t+1}-t$ be the time until the next jump. For
$0\leq a\leq t$ and $r\geq0$ the event $A_t\geq a$, $R_t>r$ means that there is no jump in $(t-a,t+r]$. So

$$
P(A_t\geq a,\,R_t>r)=P(N_{t+r}=N_{t-a})=e^{-\lambda a}e^{-\lambda r}\qquad(0\leq a\leq t,\ r\geq0).
$$

Hence $A_t$ and $R_t$ are independent. The variable $R_t$ has the exponential distribution with the rate $\lambda$, like every waiting
time, although a part of the current waiting time has already passed. The variable $A_t$ is distributed like $\min(W,t)$, where $W$ has
the same exponential distribution. The interval $[T_{N_t},T_{N_t+1})$ between two successive jumps that contains $t$ has the expected
length

$$
\mathbb{E}(A_t+R_t)=\int_0^te^{-\lambda a}\,da+\frac1\lambda=\frac{2-e^{-\lambda t}}\lambda.
$$

For large $t$ this is almost twice the expectation $1/\lambda$ of a waiting time. This is no contradiction: a given time is more likely to
fall into a long interval than into a short one.
:::

% history

Poisson processes on the half-line were found several times. According to Last and Penrose, Ellis derived the gamma distribution for sums
of exponentially distributed times between events, Lundberg studied compound Poisson processes as a model of risk, and Bateman and Erlang
found the Poisson distribution for the numbers of $\alpha$-particles and of telephone calls (p. 273 of {cite}`LastPenrose2018`).
Kallenberg gives the years 1844, 1903, 1910, and 1909 for these works, and adds a paper of Rutherford and Geiger of 1908 on radioactive
decay. In his account Bateman gave the first rigorous proof that stationary independent increments of a counting process have Poisson
distributions, and he also showed that the waiting times are independent and exponentially distributed (pp. 864 and 866 of
{cite}`Kallenberg2021`). Last and Penrose ascribe the proof for stationary increments to Lévy, and the proof for general independent
increments to Copeland and Regan (p. 274 of {cite}`LastPenrose2018`), whose paper is of 1936 (p. 866 of {cite}`Kallenberg2021`).
Billingsley calls {prf:ref}`thm-counting-processes-with-independent-increments`(1) Prékopa's theorem (p. 303 of {cite}`Billingsley1995`).
The uniform distribution of the jump times for a given number of jumps was proved by Feller, and the independent thinning of a Poisson
process was considered by Rényi, whose paper is of 1956 (pp. 274–275 of {cite}`LastPenrose2018`) (p. 867 of {cite}`Kallenberg2021`). We
have not read the works of these authors for this page.

The characterisation by a martingale in {prf:ref}`thm-poisson-processes-and-compensated-martingales` is a special case of a theorem in
Kallenberg's book on processes with jumps at random times whose compensator is not random. He names Watanabe, for a paper of 1964, and
Jacod, for the extension to processes with marks (Theorem 15.17, p. 337, and p. 867 of {cite}`Kallenberg2021`). The direct proof on this
page uses only the definition of a martingale and approximation by step functions.

Hunt proved the strong Markov property for the Brownian motion in 1956, and described the changes that are needed for processes with
stationary independent increments (Theorem 2.5, p. 297, and Section 3.1, p. 300 of {cite}`Hunt1956`). The proof of
{prf:ref}`thm-strong-markov-property-of-poisson-processes` on this page uses optional sampling instead.

The definition by Poisson increments, the construction from exponential waiting times, and the characterisations by stationary independent
increments follow Billingsley (Section 23 of {cite}`Billingsley1995`) and Durrett (Section 3.7 of {cite}`Durrett2019`). The formula in
{prf:ref}`thm-poisson-process-from-waiting-times`(1), from which this page derives both the independence of the increments and the uniform
distribution of the jump times, shortens these proofs. Kallenberg obtains the exponential waiting times from the general theory of Markov
processes with jumps (Theorem 13.6, pp. 281–282 of {cite}`Kallenberg2021`), and Last and Penrose treat Poisson processes on general spaces
from the beginning {cite:p}`LastPenrose2018`. Shreve, in a book on mathematical finance, takes the exponential waiting times as the
definition, and gives an outline of the proof that the increments are independent and have Poisson distributions (Section 11.2, pp. 463–466
of {cite}`Shreve2004`). The martingales in {prf:ref}`prop-martingales-of-poisson-processes`(2) with a real number $z>0$ serve there as
densities for a change of measure, which changes the rate of the process (Section 11.6.1, pp. 493–494 of {cite}`Shreve2004`).

% formalisation-note

The formalisation links on this page point to Tau Ceti, to files by the Tau Ceti contributors. The Poisson processes with respect to a
filtration, their paths, their jump times, and their martingales are in the directory `TauCeti/Probability/Process/Poisson`. The
construction from exponential waiting times, the interval around a given time, and the central limit theorem are in the directory
`TauCeti/Probability/Renewal`, and the strong Markov property is in `TauCeti/Probability/Independence`, for all right-continuous processes
with stationary independent increments. The characterisation by the waiting times, the superposition, and the thinning are treated for
random measures, in the directory `TauCeti/Probability/PointProcess/Poisson`. A Poisson process with respect to a filtration has real
values there, and nothing is required of its paths; the statements on waiting times are written for the random measure whose mass on
$[0,t]$ is $N_t$. The joint distribution of the jump times for a given number of jumps, the characterisation of the processes with a
general mean function, and the characterisation by the compensated process were not found there.
