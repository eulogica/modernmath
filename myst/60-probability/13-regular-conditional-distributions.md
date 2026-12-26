(sec-regular-conditional-distributions)=
# Regular conditional distributions

The conditional probability of an event given a $\sigma$-algebra or a random variable is a random variable that is determined only up to
events of probability zero, and separately for every event. A regular conditional distribution chooses these random variables together,
for all events at once, so that for every outcome one obtains a probability measure. With it conditional expectations become integrals,
and all theorems on integrals can be applied to them. Such a choice is possible for random variables with values in a standard Borel
space.

This page contains, as its main results, the existence and uniqueness of regular conditional distributions
({prf:ref}`thm-existence-of-conditional-distributions`) and the computation of conditional expectations as integrals
({prf:ref}`thm-conditional-expectations-as-integrals`).

It also contains the definition ({prf:ref}`def-regular-conditional-distribution`); the rules of calculation
({prf:ref}`prop-rules-for-conditional-distributions`); the conditional distributions of normally distributed variables
({prf:ref}`ex-conditional-distributions-of-normal-variables`); an example that shows how the condition $\xi=\eta$ of probability zero
leads to different answers ({prf:ref}`ex-conditioning-on-a-null-event`); the conditional probabilities given a countably generated
$\sigma$-algebra ({prf:ref}`prop-conditional-probabilities-on-atoms`); the construction of a random variable with a given
conditional distribution ({prf:ref}`cor-variables-with-given-conditional-distribution`); and the decomposition of the variance into
the mean of the conditional variance and the variance of the conditional expectation ({prf:ref}`thm-law-of-total-variance`).

**Conventions.** On this page $(\Omega,\mathcal{F},P)$ is a probability space, $\mathcal{G}\subseteq\mathcal{F}$ is a
$\sigma$-algebra, and $\xi\colon\Omega\to X$ and $\eta\colon\Omega\to Y$ are random variables with values in measurable spaces $X$ and
$Y$. Their distributions are $P_\xi=\xi_{*}P$ and $P_\eta=\eta_{*}P$. Conditional expectations are defined in
{prf:ref}`def-conditional-expectation-random-variable`, and $P(A\mid\mathcal{G})=\mathbb{E}(1_A\mid\mathcal{G})$. For kernels, their
products, and their composites see {prf:ref}`def-transition-kernel` and {prf:ref}`def-composition-of-kernels`. If $\kappa$ is a kernel
from $X$ to $Y$, then $\kappa(\xi)$ is the map $\omega\mapsto\kappa(\xi(\omega))$.

(sec-rc-existence)=
## Definition and existence

:::{prf:definition} Regular conditional distributions
:label: def-regular-conditional-distribution

1. A *regular conditional distribution* of $\eta$ given $\mathcal{G}$ is a probability kernel $\kappa$ from the measurable space
   $(\Omega,\mathcal{G})$ to $Y$ such that, for every measurable set $B\subseteq Y$, we have
   $\kappa(\omega)(B)=P(\eta\in B\mid\mathcal{G})(\omega)$ for $P$-almost every $\omega$.
1. A *regular conditional distribution* of $\eta$ given $\xi$ is a probability kernel $\kappa$ from $X$ to $Y$ such that, for
   every measurable set $B\subseteq Y$, we have $\kappa(\xi)(B)=P(\eta\in B\mid\xi)$ almost surely. One writes $P(\eta\in B\mid\xi=x)$ for
   $\kappa(x)(B)$.
1. A *regular conditional probability* given $\mathcal{G}$ is a regular conditional distribution of the identity map
   $(\Omega,\mathcal{F})\to(\Omega,\mathcal{F})$ given $\mathcal{G}$.
:::

The first notion is the case of the second in which $\xi$ is the identity map from $(\Omega,\mathcal{F})$ to $(\Omega,\mathcal{G})$. If
$\kappa$ is a regular conditional distribution of $\eta$ given $\xi$, then $\omega\mapsto\kappa(\xi(\omega))$ is one of $\eta$ given the
$\sigma$-algebra $\sigma(\xi)$.

:::{prf:theorem} Existence of regular conditional distributions
:label: thm-existence-of-conditional-distributions

1. A probability kernel $\kappa$ from $X$ to $Y$ is a regular conditional distribution of $\eta$ given $\xi$ if and only if the
   distribution of $(\xi,\eta)$ is $P_\xi\otimes\kappa$, that is, if and only if $P(\xi\in A,\,\eta\in B)=\int_A\kappa(x)(B)\,dP_\xi(x)$
   for all measurable sets $A\subseteq X$ and $B\subseteq Y$.
1. If $Y$ is a standard Borel space, then $\eta$ has a regular conditional distribution given $\xi$ and one given $\mathcal{G}$. If
   $\kappa$ and $\kappa'$ are two regular conditional distributions given $\xi$, then $\kappa(x)=\kappa'(x)$ for $P_\xi$-almost every
   $x\in X$. Two regular conditional distributions given $\mathcal{G}$ are equal $P$-almost surely.
:::

:::{prf:proof}
(1) Every event in $\sigma(\xi)$ is $\{\xi\in A\}$ for a measurable set $A\subseteq X$, and $\kappa(\xi)(B)$ is measurable with respect to
$\sigma(\xi)$. So $\kappa$ is a regular conditional distribution if and only if
$\int_{\{\xi\in A\}}\kappa(\xi)(B)\,dP=P(\xi\in A,\,\eta\in B)$ for all $A$ and $B$. The left-hand side is
$\int_A\kappa(x)(B)\,dP_\xi(x)=(P_\xi\otimes\kappa)(A\times B)$. A finite measure on $X\times Y$ is determined by its values at the sets
$A\times B$ ({prf:ref}`thm-uniqueness-of-measures`).

(2) By (1) the regular conditional distributions given $\xi$ are the disintegrations of the distribution of $(\xi,\eta)$ over $X$
({prf:ref}`def-disintegration`). The space $Y$ is not empty, because $\Omega$ is not empty. So the claims on $\xi$ are
{prf:ref}`thm-existence-of-disintegrations`(1), and those on $\mathcal{G}$ are the case in which $\xi$ is the identity map from
$(\Omega,\mathcal{F})$ to $(\Omega,\mathcal{G})$.
:::

The hypothesis on $Y$ cannot be omitted: for the measure $\rho$ of {prf:ref}`ex-measure-without-disintegration` the second coordinate
has no regular conditional distribution given the first.

:::{prf:theorem} Conditional expectations as integrals
:label: thm-conditional-expectations-as-integrals

Let $\kappa$ be a regular conditional distribution of $\eta$ given $\xi$, and let $f$ be a measurable function $X\times Y\to[0,\infty]$,
or a strongly measurable function on $X\times Y$ with values in a Banach space such that $f(\xi,\eta)$ is integrable.

1. $\displaystyle\mathbb{E}(f(\xi,\eta)\mid\xi)=\int f(\xi,y)\,d\kappa(\xi)(y)$ almost surely. In the second case the function
   $f(x,\cdot)$ is integrable with respect to $\kappa(x)$ for $P_\xi$-almost every $x$.
1. If $\kappa'$ is a regular conditional distribution of $\eta$ given $\mathcal{G}$ and $\xi$ is measurable with respect to
   $\mathcal{G}$, then

   $$
   \mathbb{E}(f(\xi,\eta)\mid\mathcal{G})(\omega)=\int f(\xi(\omega),y)\,d\kappa'(\omega)(y)\qquad\text{for almost every }\omega\in\Omega.
   $$

In particular, if $h$ is a function on $Y$ such that $h(\eta)$ is integrable, then $\mathbb{E}(h(\eta)\mid\xi)=\int h\,d\kappa(\xi)$.
:::

:::{prf:proof}
(1) Let $A\subseteq X$ be measurable. The distribution of $(\xi,\eta)$ is $P_\xi\otimes\kappa$. So by
{prf:ref}`thm-products-of-kernels`(2) and (3)

$$
\begin{gathered}
\int_{\{\xi\in A\}}f(\xi,\eta)\,dP=\int1_A(x)f(x,y)\,d(P_\xi\otimes\kappa)(x,y)\\
=\int_A\int f(x,y)\,d\kappa(x)(y)\,dP_\xi(x)=\int_{\{\xi\in A\}}\int f(\xi,y)\,d\kappa(\xi)(y)\,dP,
\end{gathered}
$$

where in the second case the inner integrals exist for $P_\xi$-almost every $x$. By {prf:ref}`lem-integrals-against-a-kernel` the
function $x\mapsto\int f(x,y)\,d\kappa(x)(y)$ is measurable, or strongly measurable after it is replaced by $0$ where the integral does
not exist. So the right-hand side of (1) is measurable with respect to $\sigma(\xi)$, and it is the conditional expectation.

(2) Apply (1) to the identity map from $(\Omega,\mathcal{F})$ to $(\Omega,\mathcal{G})$ in the place of $\xi$, and to the function
$(\omega,y)\mapsto f(\xi(\omega),y)$ on $\Omega\times Y$.
:::

(sec-rc-rules)=
## Rules and examples

:::{prf:proposition} Rules for conditional distributions
:label: prop-rules-for-conditional-distributions

Let $\kappa$ be a regular conditional distribution of $\eta$ given $\xi$.

1. $P_\eta=\kappa\bullet P_\xi$, that is, $P(\eta\in B)=\int\kappa(x)(B)\,dP_\xi(x)$ for every measurable set $B\subseteq Y$.
1. If $h\colon Y\to Z$ is a measurable map, then $x\mapsto h_{*}\kappa(x)$ is a regular conditional distribution of $h(\eta)$ given
   $\xi$.
1. If $\xi$ and $\eta$ are independent, then the constant kernel $x\mapsto P_\eta$ is a regular conditional distribution of $\eta$
   given $\xi$. If $Y$ is a standard Borel space, then $\xi$ and $\eta$ are independent if and only if $\kappa(x)=P_\eta$ for
   $P_\xi$-almost every $x$.
1. Let $h\colon X\to Y$ be measurable. If $\eta=h(\xi)$ almost surely, then $\delta_h$ is a regular conditional distribution of $\eta$
   given $\xi$. If $Y$ is a standard Borel space, then $\eta=h(\xi)$ almost surely if and only if $\kappa(x)=\delta_{h(x)}$ for
   $P_\xi$-almost every $x$.
1. If $\{x\}$ is measurable and $P(\xi=x)>0$, then $\kappa(x)(B)=P(\eta\in B\mid\xi=x)$ is the conditional probability of the event
   $\{\eta\in B\}$ given the event $\{\xi=x\}$.
:::

:::{prf:proof}
By {prf:ref}`thm-existence-of-conditional-distributions`(1) the distribution of $(\xi,\eta)$ is $P_\xi\otimes\kappa$. (1) The image of
this measure under the projection to $Y$ is $\kappa\bullet P_\xi$ ({prf:ref}`thm-products-of-kernels`(5)). (2) We have
$P(\xi\in A,\,h(\eta)\in C)=\int_A\kappa(x)(h^{-1}(C))\,dP_\xi(x)$ for measurable sets $A$ and $C$.

(3) The random variables are independent if and only if the distribution of $(\xi,\eta)$ is $P_\xi\otimes P_\eta$, that is, if and only if
the constant kernel is a regular conditional distribution. The second claim follows from the uniqueness in
{prf:ref}`thm-existence-of-conditional-distributions`(2).

(4) If $\eta=h(\xi)$ almost surely, then $P(\xi\in A,\,\eta\in B)=P(\xi\in A\cap h^{-1}(B))=\int_A\delta_{h(x)}(B)\,dP_\xi(x)$. Let $Y$ be
a standard Borel space. If $\kappa(x)=\delta_{h(x)}$ for almost every $x$, then the set $D=\{(x,y):y\neq h(x)\}$, which is measurable,
satisfies $P(\eta\neq h(\xi))=\int\kappa(x)(D_x)\,dP_\xi(x)=0$. The converse follows from the uniqueness.

(5) This is {prf:ref}`ex-disintegrations-by-formulas`(1).
:::

If the distribution of $(\xi,\eta)$ has a density $f$ with respect to a product measure $\mu\otimes\nu$, then the conditional distribution
of $\eta$ given $\xi$ has the density $y\mapsto f(x,y)/\int f(x,y')\,d\nu(y')$ with respect to $\nu$, for almost every $x$, by
{prf:ref}`ex-disintegrations-by-formulas`(2).

:::{prf:example} Conditional distributions of normal variables
:label: ex-conditional-distributions-of-normal-variables

Let $\xi$ and $\eta$ be real random variables with a joint normal distribution, let $\operatorname{Var}(\xi)>0$, and let
$b=\operatorname{Cov}(\xi,\eta)/\operatorname{Var}(\xi)$. A regular conditional distribution of $\eta$ given $\xi$ is the kernel

$$
\kappa(x)=N\big(\mathbb{E}(\eta)+b(x-\mathbb{E}(\xi)),\ \operatorname{Var}(\eta)-b\operatorname{Cov}(\xi,\eta)\big),
$$

where $N(m,s)$ is the normal distribution with the mean $m$ and the variance $s$, and $N(m,0)=\delta_m$. In particular
$\mathbb{E}(\eta\mid\xi)=\mathbb{E}(\eta)+b(\xi-\mathbb{E}(\xi))$.
:::

:::{prf:proof}
Let $\zeta=\eta-b\xi$. The pair $(\xi,\zeta)$ has a joint normal distribution ({prf:ref}`prop-rules-for-gaussian-measures`(2)), and
$\operatorname{Cov}(\xi,\zeta)=0$. So $\xi$ and $\zeta$ are independent ({prf:ref}`thm-independence-of-gaussian-variables`). The
variable $\zeta$ has the distribution $N(m',v')$ with $m'=\mathbb{E}(\eta)-b\,\mathbb{E}(\xi)$ and
$v'=\operatorname{Cov}(\eta-b\xi,\eta-b\xi)=\operatorname{Var}(\eta)-b\operatorname{Cov}(\xi,\eta)$. Hence

$$
P(\xi\in A,\,\eta\in B)=\int_AP(bx+\zeta\in B)\,dP_\xi(x)=\int_A\kappa(x)(B)\,dP_\xi(x)
$$

for all Borel sets $A$ and $B$, because $bx+\zeta$ has the distribution $N(bx+m',v')=\kappa(x)$. The function $x\mapsto\kappa(x)(B)$ is
measurable by Tonelli's theorem. The claim follows from {prf:ref}`thm-existence-of-conditional-distributions`(1), and the last
statement from {prf:ref}`thm-conditional-expectations-as-integrals`.
:::

:::{prf:example} Two ways to condition on an event of probability zero
:label: ex-conditioning-on-a-null-event

Let $\xi$ and $\eta$ be independent random variables that are uniformly distributed on $(0,1)$. The event $\{\xi=\eta\}$ has the
probability zero. It can be written as $\{\xi-\eta=0\}$ and as $\{\xi/\eta=1\}$.

1. Given $\xi-\eta=t$ with $-1<t<1$, the variable $\xi$ is uniformly distributed on the interval $(\max(0,t),\min(1,1+t))$. For $t=0$
   this is the uniform distribution on $(0,1)$.
1. Given $\xi/\eta=t$ with $t>0$, the variable $\xi$ has the density $x\mapsto2x/\min(1,t)^2$ on the interval $(0,\min(1,t))$. For
   $t=1$ this is the density $x\mapsto2x$ on $(0,1)$.
:::

:::{prf:proof}
(1) The substitution $y=x-t$ shows that the pair $(\xi-\eta,\xi)$ has the density $(t,x)\mapsto1$ on the set of the pairs with $0<x<1$ and
$0<x-t<1$. (2) The substitution $y=x/t$, with $dy=x\,t^{-2}\,dt$ for fixed $x$, shows that the pair $(\xi/\eta,\xi)$ has the density
$(t,x)\mapsto x/t^2$ on the set of the pairs with $t>0$, $0<x<1$, and $x<t$. The claims follow from
{prf:ref}`ex-disintegrations-by-formulas`(2), because $\int_0^{\min(1,t)}x\,dx=\min(1,t)^2/2$.
:::

So the question for the distribution of $\xi$ under the condition $\xi=\eta$ has no answer as long as only the event is given. A kernel is
determined only almost everywhere, and its value at a single point has a meaning only through the other values, for example by continuity;
these other values depend on the random variable that is used for the condition.

:::{prf:proposition} Conditional probabilities on the atoms of a sigma-algebra
:label: prop-conditional-probabilities-on-atoms

Let $(\Omega,\mathcal{F})$ be a standard Borel space. There is a regular conditional probability $\kappa$ given $\mathcal{G}$, and
$P(A)=\int\kappa(\omega)(A)\,dP(\omega)$ for every $A\in\mathcal{F}$. If $\mathcal{G}$ is generated by a sequence $G_1,G_2,\dots$ of sets,
and if $[\omega]$ is the set of the points $\omega'$ that belong to the same sets $G_n$ as $\omega$, then $\kappa(\omega)([\omega])=1$ for
$P$-almost every $\omega\in\Omega$.
:::

:::{prf:proof}
The existence is {prf:ref}`thm-existence-of-conditional-distributions`(2), and the formula is
{prf:ref}`prop-rules-for-conditional-distributions`(1). For $G\in\mathcal{G}$ we have
$\kappa(\omega)(G)=P(G\mid\mathcal{G})(\omega)=1_G(\omega)$ for almost every $\omega$. So for almost every $\omega$ this holds for all
sets $G_n$ and their complements at once. The set $[\omega]$ is the intersection of those of these sets that contain $\omega$. So its
measure is $1$.
:::

:::{prf:corollary} Random variables with a given conditional distribution
:label: cor-variables-with-given-conditional-distribution

Let $Y$ be a standard Borel space. Let $\xi'$ be a random variable on a probability space $\Omega'$ with the same distribution as $\xi$,
and let $U$ be a random variable on $\Omega'$ that is independent of $\xi'$ and uniformly distributed on $[0,1]$. There is a measurable
map $f\colon X\times[0,1]\to Y$ such that $(\xi',f(\xi',U))$ has the same distribution as $(\xi,\eta)$.
:::

:::{prf:proof}
Let $\kappa$ be a regular conditional distribution of $\eta$ given $\xi$, and let $f$ be the map of
{prf:ref}`thm-representation-of-kernels` for $\kappa$. By independence and Tonelli's theorem

$$
\begin{gathered}
P(\xi'\in A,\,f(\xi',U)\in B)=\int_A\ell(\{u:f(x,u)\in B\})\,dP_\xi(x)\\
=\int_A\kappa(x)(B)\,dP_\xi(x)=P(\xi\in A,\,\eta\in B)
\end{gathered}
$$

for all measurable sets $A\subseteq X$ and $B\subseteq Y$, where $\ell$ is Lebesgue measure on $[0,1]$.
:::

(sec-rc-variance)=
## Conditional variance

:::{prf:definition} Conditional variance
:label: def-conditional-variance

Let $\zeta$ be a square integrable real random variable. The *conditional variance* of $\zeta$ given $\mathcal{G}$ is the random
variable

$$
\operatorname{Var}(\zeta\mid\mathcal{G})=\mathbb{E}\big((\zeta-\mathbb{E}(\zeta\mid\mathcal{G}))^2\bigm|\mathcal{G}\big).
$$
:::

The random variable $\mathbb{E}(\zeta\mid\mathcal{G})$ is square integrable by {prf:ref}`cor-contraction-in-lebesgue-spaces`. For the
trivial $\sigma$-algebra $\mathcal{G}=\{\emptyset,\Omega\}$ the conditional variance is the constant $\operatorname{Var}(\zeta)$.

:::{prf:theorem} Law of total variance
:label: thm-law-of-total-variance

Let $\zeta$ be a square integrable real random variable.

1. $\operatorname{Var}(\zeta\mid\mathcal{G})=\mathbb{E}(\zeta^2\mid\mathcal{G})-\mathbb{E}(\zeta\mid\mathcal{G})^2$ almost surely. If
   $A$ is an event and $p=P(A\mid\mathcal{G})$, then $\operatorname{Var}(1_A\mid\mathcal{G})=p(1-p)$ almost surely.
2. $\operatorname{Var}(\zeta)=\mathbb{E}(\operatorname{Var}(\zeta\mid\mathcal{G}))+\operatorname{Var}(\mathbb{E}(\zeta\mid\mathcal{G}))$.
3. Let $\kappa$ be a regular conditional distribution of $\zeta$ given $\mathcal{G}$. For almost every $\omega\in\Omega$ the
   probability measure $\kappa(\omega)$ on $\mathbb{R}$ has a finite second moment, its mean is $\mathbb{E}(\zeta\mid\mathcal{G})(\omega)$,
   and its variance is $\operatorname{Var}(\zeta\mid\mathcal{G})(\omega)$.
:::

:::{prf:proof}
Let $\gamma=\mathbb{E}(\zeta\mid\mathcal{G})$. It is square integrable ({prf:ref}`cor-contraction-in-lebesgue-spaces`), and so
$\gamma\zeta$ is integrable. (1) We have $(\zeta-\gamma)^2=\zeta^2-2\gamma\zeta+\gamma^2$, and
$\mathbb{E}(\gamma\zeta\mid\mathcal{G})=\gamma^2$ by {prf:ref}`thm-pull-out-property`. This gives the first formula. The second one is
the case $\zeta=1_A$, because $1_A^2=1_A$.

(2) By (1) and {prf:ref}`prop-rules-for-conditional-expectations`(1) the mean of $\operatorname{Var}(\zeta\mid\mathcal{G})$ is
$\mathbb{E}(\zeta^2)-\mathbb{E}(\gamma^2)$. Since $\mathbb{E}(\gamma)=\mathbb{E}(\zeta)$, the variance of $\gamma$ is
$\mathbb{E}(\gamma^2)-\mathbb{E}(\zeta)^2$. The sum is $\operatorname{Var}(\zeta)$ ({prf:ref}`prop-rules-for-variance`(1)).

(3) By {prf:ref}`thm-conditional-expectations-as-integrals`(2), for almost every $\omega$, the functions $y\mapsto y$ and
$y\mapsto y^2$ are integrable with respect to $\kappa(\omega)$, and their integrals are the values at $\omega$ of
$\mathbb{E}(\zeta\mid\mathcal{G})$ and $\mathbb{E}(\zeta^2\mid\mathcal{G})$. So the claim follows from (1).
:::

The first summand in (2) is the mean square error if $\zeta$ is replaced by $\mathbb{E}(\zeta\mid\mathcal{G})$, which is the best
approximation of $\zeta$ in the mean square by random variables that are measurable with respect to $\mathcal{G}$
({prf:ref}`thm-conditional-expectation-projection`). For the variables of
{prf:ref}`ex-conditional-distributions-of-normal-variables` the conditional variance
$\operatorname{Var}(\eta\mid\sigma(\xi))=\operatorname{Var}(\eta)-b\operatorname{Cov}(\xi,\eta)$ is constant.

% history

Kallenberg reports that conditional densities have been computed since Laplace's work of 1774, that Kolmogorov gave in 1933 the general
definition of conditional probabilities by the theorem of Radon and Nikodym, and that regular conditional distributions were studied by
several authors, beginning with Doob in 1938 (p. 859 of {cite}`Kallenberg2021`). That a regular conditional probability need not exist was
shown by Dieudonné in 1948 (p. 42 of {cite}`Dieudonne1948LebesgueNikodym`). {prf:ref}`cor-variables-with-given-conditional-distribution`
is called the transfer theorem by Kallenberg, who writes that it was noted by many authors and may have been stated explicitly for the
first time by Aldous in 1981 (p. 859 of {cite}`Kallenberg2021`).

The text follows Kallenberg (Chapter 8 of {cite}`Kallenberg2021`), Billingsley (Section 33 of {cite}`Billingsley1995`), and, for the
conditional variance, Mathlib.

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/Probability`: the files
`Kernel/CondDistrib.lean` and `Kernel/Condexp.lean` (by Rémy Degenne), and `CondVar.lean` and
`Distributions/TwoValued.lean` (by Yaël Dillies).
