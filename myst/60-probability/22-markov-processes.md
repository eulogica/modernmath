(sec-markov-processes)=
# Markov processes

A Markov process is a random motion without memory: if its present position is known, then its past gives no further information about its
future. Such a motion is described by its transition probabilities, the probabilities to go from a point $x$ at the time $s$ into a set
$B$ at the time $t$. Brownian motion, the Poisson process, and the Markov chains with discrete time are examples. The transition
probabilities are connected by one equation, which says how they are composed at an intermediate time.

This page contains, as its main results, the distributions of a Markov process at finitely many times
({prf:ref}`thm-finite-dimensional-distributions-of-markov-processes`); the existence of a Markov process with given transition
probabilities and a given initial distribution ({prf:ref}`thm-existence-of-markov-processes`); the correspondence between processes with
independent increments and transition probabilities that are invariant under translations
({prf:ref}`thm-independent-increments-and-markov-processes`); and the Markov property for functions of the whole future
({prf:ref}`thm-canonical-markov-processes`).

It also contains the definitions ({prf:ref}`def-transition-function` and {prf:ref}`def-markov-process`); the conditional independence of
the past and the future ({prf:ref}`prop-extended-markov-property`); the equation of Chapman and Kolmogorov for the conditional
distributions of a process ({prf:ref}`prop-chapman-kolmogorov-for-processes`); the strong Markov property at stopping times with countably
many values ({prf:ref}`prop-strong-markov-property-countable-times`); the relation between invariant distributions and stationary
processes ({prf:ref}`prop-invariant-distributions-and-stationary-processes`); the martingales that belong to a Markov process
({prf:ref}`prop-martingales-of-markov-processes`); and examples ({prf:ref}`ex-poisson-and-gaussian-transition-functions` and
{prf:ref}`ex-markov-process-without-strong-markov-property`).

**Conventions.** The index set $T$ is $\mathbb{N}=\{0,1,2,\dots\}$ or $[0,\infty)$, and $S$ is a nonempty measurable space, the space of
the *states*. A process with values in $S$ is a family $(X_t)_{t\in T}$ of random variables with values in $S$ on a probability space
$(\Omega,\mathcal{F},P)$, and filtrations are indexed by $T$ ({prf:ref}`def-filtration` and {prf:ref}`def-adapted-process`). For a
probability kernel $\kappa$ from $S$ to $S$ ({prf:ref}`def-transition-kernel`) and a function $f$ on $S$ that is measurable and either
bounded or nonnegative, let $\kappa f$ be the measurable function $x\mapsto\int f\,d\kappa(x)$. The composite $\lambda\bullet\kappa$ of
{prf:ref}`def-composition-of-kernels` means that $\kappa$ is applied first, and $(\lambda\bullet\kappa)f=\kappa(\lambda f)$ by
{prf:ref}`prop-composition-of-kernels`(4). Equations between conditional expectations hold almost surely. A *cylinder set* in $S^T$ is a
set $\{x\in S^T:x(t_1)\in B_1,\dots,x(t_n)\in B_n\}$ with $t_1,\dots,t_n\in T$ and measurable sets $B_i\subseteq S$. The cylinder sets
form a $\pi$-system that generates the product $\sigma$-algebra.

(sec-mp-definitions)=
## Transition functions and the Markov property

:::{prf:definition} Transition functions
:label: def-transition-function

A *transition function* on $S$ is a family $p=(p_{s,t})$ of probability kernels from $S$ to $S$, indexed by the pairs $s\leq t$ in $T$,
with the following properties.

1. $p_{s,s}(x)=\delta_x$ for all $s\in T$ and $x\in S$.
1. $p_{s,u}=p_{t,u}\bullet p_{s,t}$ for all $s\leq t\leq u$ in $T$, that is,

   $$
   p_{s,u}(x)(B)=\int p_{t,u}(y)(B)\,dp_{s,t}(x)(y)
   $$

   for every $x\in S$ and every measurable set $B\subseteq S$. This is the *Chapman–Kolmogorov equation*.

The transition function is *homogeneous* if $p_{s,t}=p_{0,t-s}$ for all $s\leq t$. Then one writes $p_t$ for $p_{0,t}$, and the two
properties become $p_0(x)=\delta_x$ and $p_{s+t}=p_t\bullet p_s$ for all $s,t\in T$.
:::

In terms of functions the two properties say that $p_{s,s}f=f$ and $p_{s,u}f=p_{s,t}(p_{t,u}f)$. For $T=\mathbb{N}$ the homogeneous
transition functions are the sequences $(\kappa^n)_{n\geq0}$ of the powers of a probability kernel $\kappa$
({prf:ref}`cor-chapman-kolmogorov`).

:::{prf:definition} Markov processes
:label: def-markov-process

Let $p$ be a transition function on $S$, and let $(\mathcal{F}_t)_{t\in T}$ be a filtration. A process $X=(X_t)_{t\in T}$ with values in
$S$ that is adapted to $(\mathcal{F}_t)$ is a *Markov process* with respect to $(\mathcal{F}_t)$ with the transition function $p$ if

$$
\mathbb{E}(f(X_t)\mid\mathcal{F}_s)=(p_{s,t}f)(X_s)\quad\text{almost surely}
$$ (eq-markov-property)

for all $s\leq t$ in $T$ and every bounded measurable function $f\colon S\to\mathbb{R}$. If no filtration is mentioned, then the natural
filtration of $X$ is meant. The distribution of $X_0$ is the *initial distribution* of $X$. The process is *homogeneous* if $p$ is
homogeneous.
:::

It suffices to require {eq}`eq-markov-property` for the functions $1_B$ with $B$ in a $\pi$-system $\mathcal{C}$ that generates the
$\sigma$-algebra of $S$. Indeed, the sets $B$ for which {eq}`eq-markov-property` holds with $f=1_B$ form a Dynkin system, so they are all
measurable sets ({prf:ref}`thm-pi-lambda`). Both sides are linear in $f$, and every bounded measurable function is a uniform limit of
linear combinations of functions $1_B$.

If $X$ is a Markov process with respect to $(\mathcal{F}_t)$ and is adapted to a smaller filtration $(\mathcal{G}_t)$, with
$\mathcal{G}_t\subseteq\mathcal{F}_t$, then $X$ is a Markov process with respect to $(\mathcal{G}_t)$ with the same transition function:
take conditional expectations given $\mathcal{G}_s$ in {eq}`eq-markov-property`. So $X$ is always a Markov process with respect to its
natural filtration. For $T=\mathbb{N}$ the homogeneous Markov processes with respect to their natural filtrations are the Markov chains of
{prf:ref}`def-markov-chain` with the transition kernel $p_1$, because {eq}`eq-markov-property` for $t=s+1$ implies it for $t=s+n$ by
induction on $n$.

:::{prf:proposition} Independence of the past and the future
:label: prop-extended-markov-property

Let $(\mathcal{F}_t)_{t\in T}$ be a filtration, and let $X$ be a process with values in $S$ that is adapted to it.

1. Let $X$ be a Markov process with respect to $(\mathcal{F}_t)$ with the transition function $p$. For $n\geq1$, for
   $s\leq t_1\leq\dots\leq t_n$ in $T$, and for every bounded measurable function $f\colon S^n\to\mathbb{R}$

   $$
   \begin{aligned}
   &\mathbb{E}(f(X_{t_1},\dots,X_{t_n})\mid\mathcal{F}_s)\\
   &\quad=\int\cdots\int f(y_1,\dots,y_n)\,dp_{t_{n-1},t_n}(y_{n-1})(y_n)\cdots dp_{s,t_1}(X_s)(y_1).
   \end{aligned}
   $$

1. The following conditions are equivalent.
   - (a) $\mathbb{E}(f(X_t)\mid\mathcal{F}_s)=\mathbb{E}(f(X_t)\mid X_s)$ for all $s\leq t$ in $T$ and every bounded measurable function
     $f\colon S\to\mathbb{R}$.
   - (b) For every $s\in T$ the $\sigma$-algebras $\mathcal{F}_s$ and $\sigma(X_u:u\in T,\ u\geq s)$ are conditionally independent given
     $X_s$.

   Every Markov process with respect to $(\mathcal{F}_t)$ satisfies them.
:::

:::{prf:proof}
(1) First let $f(y_1,\dots,y_n)=f_1(y_1)\cdots f_n(y_n)$ with bounded measurable functions $f_i$. For $n=1$ the claim is
{eq}`eq-markov-property`. Let $n\geq2$, and suppose that the claim holds for $n-1$. The variables $X_{t_1},\dots,X_{t_{n-1}}$ are
measurable with respect to $\mathcal{F}_{t_{n-1}}$. So, by {prf:ref}`thm-pull-out-property` and {eq}`eq-markov-property`,

$$
\mathbb{E}\Big(\prod_{i\leq n}f_i(X_{t_i})\Bigm|\mathcal{F}_{t_{n-1}}\Big)
=\Big(\prod_{i<n}f_i(X_{t_i})\Big)\,(p_{t_{n-1},t_n}f_n)(X_{t_{n-1}}).
$$

This is a product as before for the times $t_1,\dots,t_{n-1}$, in which $f_{n-1}$ is replaced by $f_{n-1}\cdot p_{t_{n-1},t_n}f_n$. We
take conditional expectations given $\mathcal{F}_s$ and use the hypothesis of the induction.

In particular, the claim holds for the functions $1_D$, where $D$ is a product of $n$ measurable subsets of $S$. These sets $D$ form a
$\pi$-system that generates the $\sigma$-algebra of $S^n$. The measurable sets $D$ for which the claim holds with $f=1_D$ form a Dynkin
system. So the claim holds for all measurable sets $D$ ({prf:ref}`thm-pi-lambda`), and by linearity and uniform limits for all bounded
measurable functions $f$.

(2) Suppose (b). Then (a) follows from {prf:ref}`thm-conditional-independence-criterion`(c), because
$\mathcal{F}_s\vee\sigma(X_s)=\mathcal{F}_s$.

Suppose (a). We show that

$$
\mathbb{E}\Big(\prod_{i\leq n}f_i(X_{t_i})\Bigm|\mathcal{F}_s\Big)=\mathbb{E}\Big(\prod_{i\leq n}f_i(X_{t_i})\Bigm|X_s\Big)
$$ (eq-mp-future-product)

for $n\geq1$, for $s\leq t_1\leq\dots\leq t_n$ in $T$, and for bounded measurable functions $f_1,\dots,f_n$ on $S$. For $n=1$ this is (a).
Let $n\geq2$. By (a) and the Doob–Dynkin lemma ({prf:ref}`thm-doob-dynkin-lemma`) there is a measurable function $g\colon S\to\mathbb{R}$
with $\mathbb{E}(f_n(X_{t_n})\mid\mathcal{F}_{t_{n-1}})=g(X_{t_{n-1}})$ almost surely, and we may choose $g$ with $|g|\leq\sup|f_n|$. So
the conditional expectation of the product given $\mathcal{F}_{t_{n-1}}$ is $g(X_{t_{n-1}})\prod_{i<n}f_i(X_{t_i})$. Since
$\sigma(X_s)\subseteq\mathcal{F}_s\subseteq\mathcal{F}_{t_{n-1}}$, the two sides of {eq}`eq-mp-future-product` are the conditional
expectations of this variable given $\mathcal{F}_s$ and given $X_s$. They are equal by induction.

The events $\{X_{t_1}\in B_1,\dots,X_{t_n}\in B_n\}$ with times $t_i\geq s$ form a $\pi$-system that generates $\sigma(X_u:u\geq s)$. By
{eq}`eq-mp-future-product` each of these events $A$ satisfies $P(A\mid\mathcal{F}_s)=P(A\mid X_s)$. The events $A$ with this property form
a Dynkin system, and so it contains $\sigma(X_u:u\geq s)$. Now (b) follows from {prf:ref}`thm-conditional-independence-criterion`(b).

If $X$ is a Markov process with the transition function $p$, then $(p_{s,t}f)(X_s)$ is measurable with respect to $\sigma(X_s)$. We take
conditional expectations given $X_s$ in {eq}`eq-markov-property`, and get $\mathbb{E}(f(X_t)\mid X_s)=(p_{s,t}f)(X_s)$, hence (a).
:::

:::{prf:theorem} Finite-dimensional distributions
:label: thm-finite-dimensional-distributions-of-markov-processes

Let $p$ be a transition function on $S$, let $\mu$ be a probability measure on $S$, and let $X=(X_t)_{t\in T}$ be a process with values in
$S$. The following conditions are equivalent.

- (a) $X$ is a Markov process, with respect to its natural filtration, with the transition function $p$ and the initial distribution
  $\mu$.
- (b) For all $n\geq0$ and all $0=t_0<t_1<\dots<t_n$ in $T$ the vector $(X_{t_0},\dots,X_{t_n})$ has the distribution
  $\mu\otimes p_{t_0,t_1}\otimes\dots\otimes p_{t_{n-1},t_n}$. That is, for every bounded measurable function
  $f\colon S^{n+1}\to\mathbb{R}$

   $$
   \begin{aligned}
   &\mathbb{E}\big(f(X_{t_0},\dots,X_{t_n})\big)\\
   &\ =\int\cdots\int f(x_0,\dots,x_n)\,dp_{t_{n-1},t_n}(x_{n-1})(x_n)\cdots dp_{t_0,t_1}(x_0)(x_1)\,d\mu(x_0).
   \end{aligned}
   $$

In this case $X_t$ has the distribution $p_{0,t}\bullet\mu$ for every $t\in T$, and the law of $X$ is determined by $p$ and $\mu$.
:::

:::{prf:proof}
Suppose (a). We apply {prf:ref}`prop-extended-markov-property`(1) with $s=0$ to the times $t_0,\dots,t_n$. Since
$p_{0,0}(X_0)=\delta_{X_0}$, the integration over the first variable replaces it by $X_0$. We take expectations, and (b) follows because
$X_0$ has the distribution $\mu$.

Suppose (b). For $n=0$ it says that $X_0$ has the distribution $\mu$. Let $s\leq t$ in $T$, and let $f\colon S\to\mathbb{R}$ be bounded
and measurable. If $s=t$, then $(p_{s,s}f)(X_s)=f(X_s)$. Let $s<t$. The events $A=\{X_{t_0}\in B_0,\dots,X_{t_n}\in B_n\}$ with
$0=t_0<\dots<t_n=s$ and measurable sets $B_i\subseteq S$ form a $\pi$-system that contains $\Omega$ and generates $\sigma(X_u:u\leq s)$;
if $s=0$, then $n=0$. We use (b) for the times $t_0,\dots,t_n,t$, and then for the times $t_0,\dots,t_n$. This gives

$$
\begin{aligned}
\mathbb{E}(1_Af(X_t))&=\int\cdots\int1_{B_0}(x_0)\cdots1_{B_n}(x_n)\,(p_{s,t}f)(x_n)\,dp_{t_{n-1},t_n}(x_{n-1})(x_n)\cdots\\
&\hspace{6em}\cdots dp_{t_0,t_1}(x_0)(x_1)\,d\mu(x_0)\\
&=\mathbb{E}\big(1_A\,(p_{s,t}f)(X_s)\big).
\end{aligned}
$$

By {prf:ref}`thm-existence-of-conditional-expectations`(4) the variable $(p_{s,t}f)(X_s)$ is the conditional expectation of $f(X_t)$ given
$\sigma(X_u:u\leq s)$.

For $n=1$ and $t_1=t$, (b) gives the distribution of $X_t$. By (b) the law of $X$ takes values on the cylinder sets that depend only on
$p$ and $\mu$, and so it is determined by them ({prf:ref}`thm-uniqueness-of-measures`).
:::

:::{prf:proposition} Conditional distributions of processes without memory
:label: prop-chapman-kolmogorov-for-processes

Let $S$ be a standard Borel space, and let $X$ be a process with values in $S$ that is adapted to the filtration
$(\mathcal{F}_t)_{t\in T}$ and satisfies the conditions (a) and (b) of {prf:ref}`prop-extended-markov-property`(2). For $s\leq t$ in $T$
let $p_{s,t}$ be a regular conditional distribution of $X_t$ given $X_s$. Then

$$
p_{s,s}(x)=\delta_x\qquad\text{and}\qquad p_{s,u}(x)=(p_{t,u}\bullet p_{s,t})(x)
$$

for all $s\leq t\leq u$ in $T$ and for almost every $x\in S$ with respect to the distribution of $X_s$.
:::

:::{prf:proof}
The kernels $p_{s,t}$ exist by {prf:ref}`thm-existence-of-conditional-distributions`(2). Let $B\subseteq S$ be measurable, and let
$h(y)=p_{t,u}(y)(B)$. By (a) and {prf:ref}`thm-conditional-expectations-as-integrals`, almost surely,

$$
\begin{aligned}
p_{s,u}(X_s)(B)&=P(X_u\in B\mid\mathcal{F}_s)=\mathbb{E}\big(P(X_u\in B\mid\mathcal{F}_t)\bigm|\mathcal{F}_s\big)
=\mathbb{E}(h(X_t)\mid\mathcal{F}_s)\\
&=\mathbb{E}(h(X_t)\mid X_s)=\int h\,dp_{s,t}(X_s)=(p_{t,u}\bullet p_{s,t})(X_s)(B).
\end{aligned}
$$

Also $p_{s,s}(X_s)(B)=P(X_s\in B\mid X_s)=\delta_{X_s}(B)$ almost surely. So for every $B$ the equations hold at $B$ for almost every $x$.
The $\sigma$-algebra of a standard Borel space is generated by a countable set, for example by a countable base of a Polish topology, and
the finite intersections of the generators form a countable $\pi$-system. Outside one null set of points $x$ the measures agree on this
$\pi$-system, and hence they are equal ({prf:ref}`thm-uniqueness-of-measures`).
:::

The null set may depend on $s$, $t$, and $u$. For $T=[0,\infty)$ there are uncountably many such triples. This is why the
Chapman–Kolmogorov equation is required for every $x$ in the definition of a transition function.

(sec-mp-existence)=
## Existence

:::{prf:theorem} Existence of Markov processes
:label: thm-existence-of-markov-processes

Let $S$ be a standard Borel space, let $p$ be a transition function on $S$, and let $\mu$ be a probability measure on $S$. Let $S^T$ have
the product $\sigma$-algebra, and let $X_t\colon S^T\to S$, $X_t(\omega)=\omega(t)$, be the coordinates. There is exactly one probability
measure $P_\mu$ on $S^T$ for which $(X_t)_{t\in T}$ is a Markov process, with respect to its natural filtration, with the transition
function $p$ and the initial distribution $\mu$.
:::

:::{prf:proof}
The uniqueness is contained in {prf:ref}`thm-finite-dimensional-distributions-of-markov-processes`. For the existence, let
$K=\{t_0,\dots,t_n\}$ be a finite subset of $T$ with $0=t_0<t_1<\dots<t_n$, and let $\mu_K$ be the measure
$\mu\otimes p_{t_0,t_1}\otimes\dots\otimes p_{t_{n-1},t_n}$ on $S^K$. For a finite set $J\subseteq T$ that does not contain $0$ let
$\mu_J$ be the image of $\mu_{J\cup\{0\}}$ under the projection to $S^J$.

We show that the measures $\mu_J$ form a projective family. Let $K$ be as above, let $1\leq i\leq n$, and let $f$ be a bounded measurable
function on $S^K$ that does not depend on the coordinate $x_i$. If $i=n$, then the innermost integral in

$$
\int f\,d\mu_K=\int\cdots\int f(x_0,\dots,x_n)\,dp_{t_{n-1},t_n}(x_{n-1})(x_n)\cdots d\mu(x_0)
$$

is $f$, because $p_{t_{n-1},t_n}$ is a probability kernel. Let $i<n$. The integrations over $x_n,\dots,x_{i+2}$ give a bounded measurable
function $g(x_0,\dots,x_{i-1},x_{i+1})$, and the Chapman–Kolmogorov equation gives

$$
\begin{aligned}
&\int\!\int g(x_0,\dots,x_{i-1},x_{i+1})\,dp_{t_i,t_{i+1}}(x_i)(x_{i+1})\,dp_{t_{i-1},t_i}(x_{i-1})(x_i)\\
&\quad=\int g(x_0,\dots,x_{i-1},x_{i+1})\,dp_{t_{i-1},t_{i+1}}(x_{i-1})(x_{i+1}).
\end{aligned}
$$

In both cases $\int f\,d\mu_K=\int f\,d\mu_{K\setminus\{t_i\}}$. So $\mu_{K\setminus\{t_i\}}$ is the image of $\mu_K$ under the
projection. By removing one point after another we get this for every set $J$ with $0\in J\subseteq K$, and then for all finite sets
$J\subseteq K\subseteq T$ by the definition of $\mu_J$ for $0\notin J$.

We choose a Polish topology on $S$ whose Borel sets are the measurable sets. By {prf:ref}`thm-kolmogorov-extension`(2) there is a
probability measure $P_\mu$ on $S^T$ whose images under the projections to $S^J$ are the measures $\mu_J$. So the coordinates have the
property (b) of {prf:ref}`thm-finite-dimensional-distributions-of-markov-processes`.
:::

For $T=\mathbb{N}$ the Ionescu Tulcea theorem gives the same result for an arbitrary measurable space $S$
({prf:ref}`cor-existence-of-markov-chains`).

:::{prf:theorem} Processes with independent increments
:label: thm-independent-increments-and-markov-processes

Let $X$ be a process with values in $\mathbb{R}^d$ that is adapted to the filtration $(\mathcal{F}_t)_{t\in T}$.

1. Let $X_t-X_s$ be independent of $\mathcal{F}_s$ for all $s\leq t$ in $T$, and let $\nu_{s,t}$ be the distribution of $X_t-X_s$. For
   $x\in\mathbb{R}^d$ let $p_{s,t}(x)$ be the distribution of $x+X_t-X_s$, so that $p_{s,t}(x)(B)=\nu_{s,t}(B-x)$. Then $p$ is a
   transition function, and $X$ is a Markov process with respect to $(\mathcal{F}_t)$ with the transition function $p$. It is homogeneous
   if and only if $\nu_{s,t}=\nu_{0,t-s}$ for all $s\leq t$.
1. Let $X$ be a Markov process with respect to $(\mathcal{F}_t)$ with a transition function $p$ such that $p_{s,t}(x)(B)=p_{s,t}(0)(B-x)$
   for all $s\leq t$, all $x\in\mathbb{R}^d$, and all Borel sets $B$. Then $X_t-X_s$ is independent of $\mathcal{F}_s$ and has the
   distribution $p_{s,t}(0)$, for all $s\leq t$.
1. If, in (1), all variables $X_t-X_0$ are integrable and have the mean $0$, then $(X_t-X_0)_{t\in T}$ is a martingale with respect to
   $(\mathcal{F}_t)$.
:::

:::{prf:proof}
(1) The map $x\mapsto\nu_{s,t}(B-x)=\int1_B(x+z)\,d\nu_{s,t}(z)$ is measurable by Tonelli's theorem, so $p_{s,t}$ is a probability kernel.
Since $\nu_{s,s}=\delta_0$, we have $p_{s,s}(x)=\delta_x$. Let $s\leq t\leq u$. The variable $X_t-X_s$ is measurable with respect to
$\mathcal{F}_t$, and $X_u-X_t$ is independent of $\mathcal{F}_t$. So these two variables are independent, and their sum is $X_u-X_s$.
Hence

$$
\begin{aligned}
\int p_{t,u}(y)(B)\,dp_{s,t}(x)(y)&=\int\!\int1_B(x+z+w)\,d\nu_{t,u}(w)\,d\nu_{s,t}(z)\\
&=P(x+X_u-X_s\in B)=p_{s,u}(x)(B).
\end{aligned}
$$

Let $f$ be bounded and measurable. The constant kernel $\nu_{s,t}$ is a regular conditional distribution of $X_t-X_s$ given
$\mathcal{F}_s$, by {prf:ref}`prop-conditional-expectation-independence`. So {prf:ref}`thm-conditional-expectations-as-integrals`(2) gives

$$
\mathbb{E}\big(f(X_s+(X_t-X_s))\bigm|\mathcal{F}_s\big)=\int f(X_s+z)\,d\nu_{s,t}(z)=(p_{s,t}f)(X_s).
$$

Finally, $p_{s,t}=p_{0,t-s}$ if and only if $\nu_{s,t}=\nu_{0,t-s}$, because $\nu_{s,t}=p_{s,t}(0)$.

(2) By {eq}`eq-markov-property` the kernel $\omega\mapsto p_{s,t}(X_s(\omega))$ is a regular conditional distribution of $X_t$ given
$\mathcal{F}_s$. By {prf:ref}`thm-conditional-expectations-as-integrals`(2), for every Borel set $B$,

$$
\begin{aligned}
P(X_t-X_s\in B\mid\mathcal{F}_s)&=\int1_B(y-X_s)\,dp_{s,t}(X_s)(y)\\
&=p_{s,t}(X_s)(B+X_s)=p_{s,t}(0)(B).
\end{aligned}
$$

We integrate this over an event $A\in\mathcal{F}_s$ and get $P(A\cap\{X_t-X_s\in B\})=P(A)\,p_{s,t}(0)(B)$. For $A=\Omega$ this gives the
distribution of $X_t-X_s$, and then it gives the independence.

(3) For $s\leq t$ the variable $X_t-X_s=(X_t-X_0)-(X_s-X_0)$ is integrable with the mean $0$. By
{prf:ref}`prop-conditional-expectation-independence` $\mathbb{E}(X_t-X_0\mid\mathcal{F}_s)=X_s-X_0+\mathbb{E}(X_t-X_s)=X_s-X_0$.
:::

For a real process with $X_0=0$ and its natural filtration, the hypothesis of (1) says that $X$ has independent increments in the sense of
{prf:ref}`def-independent-increments` ({prf:ref}`prop-rules-for-independent-increments`(1)).

:::{prf:example} Poisson and Gaussian transition functions
:label: ex-poisson-and-gaussian-transition-functions

Let $T=[0,\infty)$.

1. Let $v\in\mathbb{R}^d$. The kernels $p_t(x)=\delta_{x+tv}$ form a homogeneous transition function on $\mathbb{R}^d$. The Markov
   processes with this transition function are the uniform motions $X_t=X_0+tv$, up to a modification.
1. Let $\lambda>0$. For $n\in\mathbb{N}$ and $t\geq0$ let $p_t(n)$ be the distribution of $n+\xi$, where $\xi$ has the Poisson
   distribution with the parameter $\lambda t$, and $\xi=0$ for $t=0$. So

   $$
   p_t(n)(\{n+k\})=e^{-\lambda t}\frac{(\lambda t)^k}{k!}\qquad\text{for }k\geq0.
   $$

   By {prf:ref}`thm-sums-of-poisson-variables`(3) this is a homogeneous transition function on $\mathbb{N}$. The Markov process with this
   transition function and the initial distribution $\delta_0$ has the same law as the Poisson process with the rate $\lambda$ in
   {prf:ref}`ex-poisson-and-gamma-processes`(2).
1. Let $C$ be a real symmetric $d\times d$ matrix with $u\cdot Cu\geq0$ for all $u\in\mathbb{R}^d$. The kernels $p_t(x)=N(x,tC)$ of
   {prf:ref}`thm-multivariate-normal-distributions` form a homogeneous transition function on $\mathbb{R}^d$. Indeed, $p_t(x)$ is the
   distribution of $x+\xi$, where $\xi$ has the characteristic function $u\mapsto e^{-t(u\cdot Cu)/2}$. The product of these functions for
   $s$ and $t$ is the function for $s+t$, so that $N(0,sC)*N(0,tC)=N(0,(s+t)C)$. Let $C$ be the unit matrix. Then $p_t(x)$ has for $t>0$
   the density $y\mapsto g_t(y-x)$ with $g_t(z)=(2\pi t)^{-d/2}e^{-|z|^2/(2t)}$, and the Chapman–Kolmogorov equation is

   $$
   \int_{\mathbb{R}^d}g_s(y-x)\,g_t(z-y)\,dy=g_{s+t}(z-x)\qquad\text{for all }x,z\in\mathbb{R}^d\text{ and }s,t>0.
   $$

   For $d=1$ and the initial distribution $\delta_0$ the Markov process has the law of a Brownian motion.
:::

:::{prf:proof}
(1) We have $p_t(y)=\delta_{y+tv}$ for $y=x+sv$, and so $p_t\bullet p_s=p_{s+t}$. If $X$ is a Markov process with this transition
function, then $P(X_t\in B\mid X_0)=1_B(X_0+tv)$ for all Borel sets $B$. For $B=\{y:|y-a|<r\}$ this shows that the events $\{|X_t-a|<r\}$
and $\{|X_0+tv-a|<r\}$ differ by a null set, for all $a\in\mathbb{Q}^d$ and all rational $r>0$. So $X_t=X_0+tv$ almost surely.

(2) and (3) The kernels are given by convolution semigroups, and so the Chapman–Kolmogorov equation holds, by the computation in the proof
of {prf:ref}`thm-independent-increments-and-markov-processes`(1). By that theorem the Poisson process and the Brownian motion, whose
increments $X_t-X_s$ are independent of the past, are Markov processes with the given transition functions; in (2) we change every
variable of the Poisson process on a null set, so that its values are in $\mathbb{N}$. So the laws agree by
{prf:ref}`thm-finite-dimensional-distributions-of-markov-processes`. In (3) the Chapman–Kolmogorov equation gives the equation between the
densities for almost every $z$. Both sides are continuous functions of $z$, by dominated convergence, and so the equation holds for every
$z$.
:::

(sec-mp-homogeneous)=
## Homogeneous Markov processes

:::{prf:theorem} Canonical process and shifts
:label: thm-canonical-markov-processes

Let $p$ be a homogeneous transition function on a standard Borel space $S$, and let $P_\mu$ be the measures on $S^T$ of
{prf:ref}`thm-existence-of-markov-processes`. Let $P_x=P_{\delta_x}$ for $x\in S$, and let $\mathbb{E}_x$ and $\mathbb{E}_\mu$ be the
expectations with respect to $P_x$ and $P_\mu$. For $s\in T$ let $\theta_s\colon S^T\to S^T$ be the *shift*
$(\theta_s\omega)(t)=\omega(s+t)$.

1. $x\mapsto P_x$ is a probability kernel from $S$ to $S^T$, and $P_\mu(A)=\int P_x(A)\,d\mu(x)$ for every probability measure $\mu$ on
   $S$ and every measurable set $A\subseteq S^T$.
1. Let $Y$ be a Markov process with respect to a filtration $(\mathcal{G}_t)_{t\in T}$ with the transition function $p$, on any
   probability space. For every bounded measurable function $F\colon S^T\to\mathbb{R}$ and every $s\in T$

   $$
   \mathbb{E}\big(F((Y_{s+t})_{t\in T})\bigm|\mathcal{G}_s\big)=\mathbb{E}_{Y_s}(F)\quad\text{almost surely}.
   $$

   In particular, for the coordinates $X_t$ on $S^T$ and their natural filtration $(\mathcal{F}_t)_{t\in T}$ we have
   $\mathbb{E}_\mu(F\circ\theta_s\mid\mathcal{F}_s)=\mathbb{E}_{X_s}(F)$ almost surely with respect to $P_\mu$.
:::

Here $\mathbb{E}_{Y_s}(F)$ is the composite of $Y_s$ with the function $x\mapsto\mathbb{E}_x(F)$, which is measurable by (1).

:::{prf:proof}
(1) Let $A=\{\omega:\omega(t_0)\in B_0,\dots,\omega(t_n)\in B_n\}$ with $0=t_0<\dots<t_n$. By
{prf:ref}`thm-finite-dimensional-distributions-of-markov-processes`

$$
\begin{aligned}
&P_x(A)\\
&\quad=1_{B_0}(x)\int\cdots\int1_{B_1}(x_1)\cdots1_{B_n}(x_n)\,dp_{t_n-t_{n-1}}(x_{n-1})(x_n)\cdots dp_{t_1}(x)(x_1).
\end{aligned}
$$

This is a measurable function of $x$ by {prf:ref}`lem-integrals-against-a-kernel`, and its integral with respect to $\mu$ is $P_\mu(A)$.
The measurable sets $A$ for which $x\mapsto P_x(A)$ is measurable form a Dynkin system. It contains the cylinder sets, and so it contains
all measurable sets. The probability measures $P_\mu$ and $A\mapsto\int P_x(A)\,d\mu(x)$ agree on the cylinder sets, and so they are
equal.

(2) Let $F=1_A$ with $A$ as in (1). {prf:ref}`prop-extended-markov-property`(1) for the times $s+t_0,\dots,s+t_n$ says that the left side
is

$$
\int\cdots\int1_{B_0}(y_0)\cdots1_{B_n}(y_n)\,dp_{t_n-t_{n-1}}(y_{n-1})(y_n)\cdots dp_0(Y_s)(y_0),
$$

because $p$ is homogeneous. Since $p_0(Y_s)=\delta_{Y_s}$, this is $P_{Y_s}(A)$. The measurable sets $A$ for which the claim holds with
$F=1_A$ form a Dynkin system, and so the claim holds for all of them. By linearity and uniform limits it holds for all bounded measurable
functions $F$. For $Y_t=X_t$ we have $(X_{s+t}(\omega))_{t\in T}=\theta_s\omega$.
:::

:::{prf:proposition} Strong Markov property at times with countably many values
:label: prop-strong-markov-property-countable-times

Let $p$, $S$, $Y$, and $(\mathcal{G}_t)_{t\in T}$ be as in {prf:ref}`thm-canonical-markov-processes`(2), and let $\tau$ be a stopping time
of $(\mathcal{G}_t)$ whose set of values is countable. For every bounded measurable function $F\colon S^T\to\mathbb{R}$

$$
\mathbb{E}\big(F((Y_{\tau+t})_{t\in T})\bigm|\mathcal{G}_\tau\big)=\mathbb{E}_{Y_\tau}(F)\quad\text{almost surely on }\{\tau<\infty\}.
$$
:::

This means that $\mathbb{E}(1_{\{\tau<\infty\}}F((Y_{\tau+t})_{t\in T})\mid\mathcal{G}_\tau)=1_{\{\tau<\infty\}}\mathbb{E}_{Y_\tau}(F)$,
where the functions on both sides are $0$ on $\{\tau=\infty\}$. For $T=\mathbb{N}$ the proposition holds for every stopping time.

:::{prf:proof}
Let $h$ be the function on the right side. For every finite value $s$ of $\tau$ and every Borel set $C$ of real numbers, the event
$\{h\in C\}\cap\{\tau=s\}=\{\mathbb{E}_{Y_s}(F)\in C\}\cap\{\tau=s\}$ belongs to $\mathcal{G}_s$. The set $\{h\in C\}\cap\{\tau\leq t\}$
is the union of these events for the countably many values $s\leq t$, and so it belongs to $\mathcal{G}_t$. Moreover $h=0$ on
$\{\tau=\infty\}$. So $h$ is measurable with respect to $\mathcal{G}_\tau$.

Let $A\in\mathcal{G}_\tau$. For every finite value $s$ of $\tau$ the event $A\cap\{\tau=s\}$ belongs to $\mathcal{G}_s$. Hence, by
{prf:ref}`thm-canonical-markov-processes`(2),

$$
\begin{aligned}
\int_{A\cap\{\tau=s\}}F((Y_{\tau+t})_{t\in T})\,dP&=\int_{A\cap\{\tau=s\}}F((Y_{s+t})_{t\in T})\,dP\\
&=\int_{A\cap\{\tau=s\}}\mathbb{E}_{Y_s}(F)\,dP=\int_{A\cap\{\tau=s\}}h\,dP.
\end{aligned}
$$

We add these equations over the countably many finite values $s$, and get the claim by dominated convergence.
:::

For stopping times with uncountably many values the statement holds for processes with right-continuous paths whose transition functions
depend continuously on the starting point; see the page on Feller processes ([](#sec-feller-processes)). In general it fails.

:::{prf:example} A Markov process without the strong Markov property
:label: ex-markov-process-without-strong-markov-property

Let $\xi$ be a random variable with values in $(0,\infty)$ that has the exponential distribution with the rate $1$. The process
$Y_t=\max(t-\xi,0)$ waits at the point $0$ until the time $\xi$, and then it moves to the right with the speed $1$. For $t\geq0$ let
$p_t(0)$ be the distribution of $\max(t-\xi,0)$, and let $p_t(x)=\delta_{x+t}$ for $x>0$. Then $p$ is a homogeneous transition function on
$[0,\infty)$, and $Y$ is a Markov process with the transition function $p$ with respect to the right-continuous filtration
$(\mathcal{F}_{t+})$ of its natural filtration $(\mathcal{F}_t)$. The random time $\xi$ is a stopping time of $(\mathcal{F}_{t+})$, and
$Y_\xi=0$. But after the time $\xi$ the process does not behave like a process that starts at $0$: we have $Y_{\xi+1}=1$, whereas
$P_0(X_1=1)=P(\max(1-\xi,0)=1)=0$.
:::

:::{prf:proof}
Let $f$ be a bounded measurable function on $[0,\infty)$. By {prf:ref}`thm-exponential-distributions-without-memory`(1) the distribution
of $\xi-s$ under the condition $\xi>s$ is the distribution of $\xi$. Since $Y_{s+t}=\max(t-(\xi-s),0)$, this gives

$$
\mathbb{E}(f(Y_{s+t})1_{\{\xi>s\}})=P(\xi>s)\,(p_tf)(0).
$$ (eq-mp-waiting)

On $\{\xi<s\}$ we have $Y_s=s-\xi>0$ and $Y_{s+t}=Y_s+t$, hence $f(Y_{s+t})=(p_tf)(Y_s)$. On $\{\xi>s\}$ we have $Y_s=0$, and
$P(\xi=s)=0$. So the expectation of $f(Y_{s+t})$ is
$(p_{s+t}f)(0)=P(\xi>s)\,(p_tf)(0)+\mathbb{E}(1_{\{\xi<s\}}(p_tf)(Y_s))=\int p_tf\,dp_s(0)$. This is the Chapman–Kolmogorov equation at
the point $0$. At the points $x>0$ it is clear.

For $r\leq u$ we have $Y_r=\max(r-\min(\xi,u),0)$, and $\min(\xi,u)=u-Y_u$. So $\mathcal{F}_u=\sigma(\min(\xi,u))$. Let
$A\in\mathcal{F}_{s+}$. For every $u>s$ the event $A$ is the preimage of a Borel set under $\min(\xi,u)$, and so it either contains
$\{\xi\geq u\}$ or is disjoint from it. The set $\{\xi\geq u\}$ is not empty, because its probability is $e^{-u}$. So, if $A$ contains
$\{\xi\geq u\}$ for one $u>s$, then it contains it for all $u>s$. The union of these sets is $\{\xi>s\}$. So $A$ either contains
$\{\xi>s\}$ or is disjoint from it. In both cases {eq}`eq-mp-waiting` gives
$\mathbb{E}(1_{A\cap\{\xi>s\}}f(Y_{s+t}))=\mathbb{E}(1_{A\cap\{\xi>s\}}(p_tf)(Y_s))$. On $\{\xi<s\}$ the two functions $f(Y_{s+t})$ and
$(p_tf)(Y_s)$ are equal. So the Markov property holds. Finally $\{\xi<t\}=\{Y_t>0\}\in\mathcal{F}_t$, and hence $\xi$ is a stopping time
of the right-continuous filtration ({prf:ref}`prop-rules-for-stopping-times`(1)).
:::

:::{prf:proposition} Invariant distributions and stationary processes
:label: prop-invariant-distributions-and-stationary-processes

Let $X$ be a Markov process with a homogeneous transition function $p$ on $S$ and with the initial distribution $\mu$. The following
conditions are equivalent.

- (a) $\mu$ is invariant for all kernels $p_t$, that is, $p_t\bullet\mu=\mu$ for every $t\in T$.
- (b) All random variables $X_t$ have the same distribution.
- (c) The process $X$ is *stationary*: for every $s\in T$ the process $(X_{s+t})_{t\in T}$ has the same law as $X$.
:::

:::{prf:proof}
By {prf:ref}`thm-finite-dimensional-distributions-of-markov-processes` the distribution of $X_t$ is $p_t\bullet\mu$, so (a) and (b) are
equivalent. Clearly (c) implies (b). Suppose (b), and let $s\in T$. Let $(\mathcal{F}_t)$ be the natural filtration of $X$. The process
$(X_{s+t})_{t\in T}$ is adapted to the filtration $(\mathcal{F}_{s+t})_{t\in T}$, and
$\mathbb{E}(f(X_{s+u})\mid\mathcal{F}_{s+t})=(p_{u-t}f)(X_{s+t})$ for $t\leq u$ and bounded measurable functions $f$. So it is a Markov
process with the transition function $p$, and its initial distribution is the distribution $\mu$ of $X_s$. By
{prf:ref}`thm-finite-dimensional-distributions-of-markov-processes` it has the same law as $X$.
:::

An invariant distribution need not exist. Let $p_t(x)=N(x,tC)$ as in {prf:ref}`ex-poisson-and-gaussian-transition-functions`(3) with
$C\neq0$, and suppose that a probability measure $\mu$ on $\mathbb{R}^d$ with the characteristic function $\varphi$ is invariant. Then
$\varphi(u)=e^{-t(u\cdot Cu)/2}\varphi(u)$ for all $u$ and $t$, and so $\varphi(u)=0$ if $u\cdot Cu>0$. There is a vector $u$ with
$u\cdot Cu>0$, and $\varphi(ru)=0$ for all $r>0$ contradicts the continuity of $\varphi$ at $0$, where $\varphi(0)=1$. Lebesgue measure is
invariant for these kernels, but it is not finite.

:::{prf:proposition} Martingales of a Markov process
:label: prop-martingales-of-markov-processes

Let $X$ be a Markov process with respect to the filtration $(\mathcal{F}_t)_{t\in T}$ with the transition function $p$.

1. Let $u\in T$, and let $f\colon S\to\mathbb{R}$ be bounded and measurable. Let $M_t=(p_{t,u}f)(X_t)$ for $t\leq u$, and let $M_t=f(X_u)$
   for $t>u$. Then $M_t=\mathbb{E}(f(X_u)\mid\mathcal{F}_t)$ for all $t\in T$, and $(M_t)_{t\in T}$ is a martingale.
1. Let $h\colon S\to\mathbb{R}$ be a bounded measurable function with $p_{s,t}h=h$ for all $s\leq t$ in $T$. Then $(h(X_t))_{t\in T}$ is a
   martingale.
1. Let $T=\mathbb{N}$, let $p$ be homogeneous, and let $f\colon S\to\mathbb{R}$ be bounded and measurable. Then

   $$
   f(X_n)-f(X_0)-\sum_{k=0}^{n-1}(p_1f-f)(X_k),\qquad n\geq0,
   $$

   is a martingale.
:::

:::{prf:proof}
(1) For $t\leq u$ the equation is {eq}`eq-markov-property`, and for $t>u$ the variable $f(X_u)$ is measurable with respect to
$\mathcal{F}_t$. The conditional expectations of one integrable variable form a martingale, by the tower property
({prf:ref}`prop-rules-for-conditional-expectations`(4)).

(2) $\mathbb{E}(h(X_t)\mid\mathcal{F}_s)=(p_{s,t}h)(X_s)=h(X_s)$ for $s\leq t$.

(3) The variable with the index $n$ is bounded and measurable with respect to $\mathcal{F}_n$. The increment from $n$ to $n+1$ is
$f(X_{n+1})-(p_1f)(X_n)$, and its conditional expectation given $\mathcal{F}_n$ is $0$ by {eq}`eq-markov-property`.
:::

A version of (3) for continuous time, in which the sum is replaced by an integral and $p_1f-f$ by the generator of the process, is
Dynkin's formula ({prf:ref}`thm-dynkin-formula`).

% history

Kolmogorov gave in 1931 a definition of the processes in continuous time for which the state at one time determines the probabilities of
the states at the later times, and he called them stochastically definite (p. 415 of {cite}`Kolmogorov1931`). He describes them by a
function of two times, a state, and a set, which satisfies the equation of {prf:ref}`def-transition-function`(2) for three times, and he
singles out the homogeneous case (pp. 419–424 of {cite}`Kolmogorov1931`). According to his introduction, Bachelier was the first who
systematically studied schemes in which these probabilities change continuously with the time, and Bachelier's considerations lack all
mathematical rigour (p. 417 of {cite}`Kolmogorov1931`).

Kallenberg's notes add that Kolmogorov's treatment is purely analytic and makes no reference to the paths, that the equation had been
noted before, in special cases, by Chapman and Smoluchowski, and that Markov introduced the chains with finitely many states in 1906 (p.
862 of {cite}`Kallenberg2021`). By the same notes the modern setting, with one process on the space of paths, a family of shifts, and one
measure $P_x$ for every state $x$, was developed systematically by Dynkin; the strong Markov property had been used informally since
Bachelier, and Doob proved it in 1945 in a special case (p. 862 of {cite}`Kallenberg2021`). Hunt wrote in 1956 that he had nowhere found
it discussed with rigour, and he proved it for the Brownian motion (p. 294 and Theorem 2.5, p. 297 of {cite}`Hunt1956`).

The text follows Kallenberg (Chapter 11 of {cite}`Kallenberg2021`). The martingales in {prf:ref}`prop-martingales-of-markov-processes` are
well known for chains. Meyn and Tweedie define the harmonic functions $h$ of a chain by $p_1h=h$ and note that this is the martingale
property of $h(X_n)$, and they use the martingale in (3) for the central limit theorem (pp. 414 and 434 of {cite}`MeynTweedie1993`).

% formalisation-note

Most formalisation links on this page concern the case $T=\mathbb{N}$ with a homogeneous transition function, that is, with the powers of
one kernel. There are three exceptions: the transition function of a family of time-dependent rates on a finite set, the independence of
the increments after a given time in {prf:ref}`thm-independent-increments-and-markov-processes`(1), and the convolutions in
{prf:ref}`ex-poisson-and-gaussian-transition-functions`. Tau Ceti treats the case $T=\mathbb{N}$ for any measurable space of states, in
files by the Tau Ceti contributors. Most of them are in the directory `TauCeti/Probability/MarkovChain`; its subdirectory `Filtered`
contains the Markov property for a general filtration and the strong Markov property, and its file `Propagator.lean` the time-dependent
rates. The independence of the increments is in the directory `TauCeti/Probability/Independence`. The links to Mathlib concern the
Chapman–Kolmogorov equation for the powers of a kernel, in the file `Comp.lean` of the directory `Mathlib/Probability/Kernel/Composition`
(by Rémy Degenne and Etienne Marion), and the convolutions of two normal distributions and of two Poisson distributions, in the files
`Gaussian/Real.lean` (by Lorenzo Luccioli, Rémy Degenne, and Alexander Bentkamp) and `Poisson/Basic.lean` (by Josha Dekker, Etienne
Marion, and Hanzhang Cheng) of the directory `Mathlib/Probability/Distributions`. A definition of Markov processes in continuous time was
not found in these libraries.
