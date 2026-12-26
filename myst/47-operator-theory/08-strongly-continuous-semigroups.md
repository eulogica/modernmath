(sec-strongly-continuous-semigroups)=
# Strongly continuous semigroups

A strongly continuous semigroup on a Banach space $X$ is a family of bounded operators $S(t)$, $t\ge0$, such that $S(0)=I$, $S(s+t)=S(s)S(t)$, and $S(t)x\to x$ as $t\to0$ for every $x\in X$. An example is the translation of functions, $(S(t)f)(x)=f(x+t)$ on $L^p(\mathbb{R})$ for $1\le p<\infty$. If $S(t)x$ is the state at time $t$ of a system that starts in the state $x$ and whose law does not change with time, then the semigroup law says that the state at time $s+t$ is obtained from the state at time $t$ by letting the system run for the time $s$.

This page contains the following.

- The definition, with the contraction semigroups and the uniformly continuous semigroups ({prf:ref}`def-strongly-continuous-semigroup`).
- Bounds $\|S(t)\|\le Me^{\omega t}$ ({prf:ref}`def-semigroup-growth-bound`), which every strongly continuous semigroup has ({prf:ref}`prop-semigroup-growth-bound`), the continuity of the orbits $t\mapsto S(t)x$ ({prf:ref}`prop-semigroup-orbits-continuous`), and an equivalent norm for which the constant $M$ can be taken to be $1$ ({prf:ref}`prop-semigroup-renorming`).
- The uniformly continuous semigroups: they are the families $\exp(tA)$ for bounded operators $A$ ({prf:ref}`thm-uniformly-continuous-semigroup`).
- Semigroups of multiplication operators ({prf:ref}`ex-multiplication-semigroup`) and of translations ({prf:ref}`ex-translation-semigroups`), and the heat semigroup ({prf:ref}`prop-heat-semigroup`).

The generator of a semigroup, its derivative at time $0$, is the subject of [](#sec-semigroup-generators). [](#sec-generation-of-semigroups) determines which partially defined operators are generators, [](#sec-abstract-cauchy-problem) treats the differential equation $u'=Au$ that the semigroup solves, and [](#sec-one-parameter-operator-groups) treats families that are defined for all real times.

On this page the scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $X$ is a Banach space over $\mathbb{F}$, possibly $\{0\}$. The norm of $B(X)$ is the operator norm, and $I$ is the identity of $X$. The spaces $L^p$ consist of functions with values in $\mathbb{F}$.

(sec-semigroups-growth)=
## Semigroups and their growth

:::{prf:definition} Strongly continuous semigroup
:label: def-strongly-continuous-semigroup

A *strongly continuous semigroup* on $X$ is a family $S=(S(t))_{t\ge0}$ in $B(X)$ with the following properties.

1. $S(0)=I$.
1. $S(s+t)=S(s)S(t)$ for all $s,t\ge0$ (the *semigroup law*).
1. $S(t)x\to x$ as $t\to0$, $t>0$, for every $x\in X$.

For $x\in X$ the function $t\mapsto S(t)x$ from $[0,\infty)$ to $X$ is the *orbit* of $x$. The semigroup $S$ is a *contraction semigroup* if $\|S(t)\|\le1$ for all $t\ge0$, and it is *uniformly continuous* if $\|S(t)-I\|\to0$ as $t\to0$.
:::

By the semigroup law the operators $S(s)$ and $S(t)$ commute. A strongly continuous semigroup is also called a $C_0$-semigroup, as in {prf:ref}`def-c0-semigroup`. There the continuity of all orbits is part of the definition, and {prf:ref}`prop-semigroup-orbits-continuous` shows that this is the same notion. The word “uniformly” refers to the operator norm and not to the time $t$. Families that satisfy (1) and (2) but not (3) occur too ({prf:ref}`ex-multiplication-semigroup` and {prf:ref}`ex-translation-semigroups`).

:::{prf:definition} Growth bound
:label: def-semigroup-growth-bound

Let $M\ge1$ and $\omega\in\mathbb{R}$. A strongly continuous semigroup $S$ on $X$ *satisfies the growth bound $(M,\omega)$* if
$$
\|S(t)\|\le Me^{\omega t}\qquad\text{for all }t\ge0.
$$
:::

So the contraction semigroups are the semigroups with the growth bound $(1,0)$. For $X\ne\{0\}$ the case $t=0$ gives $1=\|I\|\le M$, so the condition $M\ge1$ is a restriction only for $X=\{0\}$.

:::{prf:proposition} Existence of growth bounds
:label: prop-semigroup-growth-bound

Let $S$ be a strongly continuous semigroup on $X$. There are $M\ge1$ and $\omega\ge0$ such that $S$ satisfies the growth bound $(M,\omega)$.
:::

:::{prf:proof}
There is a $\delta>0$ such that $\|S(t)\|$ is bounded for $0\le t\le\delta$. Otherwise there are $t_n\in[0,1/n]$ with $\|S(t_n)\|\ge n$ for $n=1,2,\dots$. For every $x\in X$ we have $S(t_n)x\to x$, so the sequence $(S(t_n)x)$ is bounded. By the uniform boundedness theorem ({prf:ref}`thm-uniform-boundedness`) the norms $\|S(t_n)\|$ are bounded, a contradiction.

Let $M\ge1$ be an upper bound of $\|S(t)\|$ for $0\le t\le\delta$, and let $\omega=\frac1\delta\log M\ge0$. We write $t\ge0$ as $t=n\delta+r$ with an integer $n\ge0$ and $0\le r<\delta$. Then $S(t)=S(\delta)^nS(r)$ and $n\le t/\delta$, so
$$
\|S(t)\|\le M^n\,M\le M\,M^{t/\delta}=Me^{\omega t}.
$$
:::

:::{prf:proposition} Continuity of the orbits
:label: prop-semigroup-orbits-continuous

Let $S$ be a strongly continuous semigroup on $X$.

1. For every $x\in X$ the orbit $t\mapsto S(t)x$ is continuous on $[0,\infty)$.
1. The map $(t,x)\mapsto S(t)x$ from $[0,\infty)\times X$ to $X$ is continuous.
1. If $S$ is uniformly continuous, then $t\mapsto S(t)$ is a continuous map from $[0,\infty)$ to $B(X)$ with the operator norm.
:::

:::{prf:proof}
By {prf:ref}`prop-semigroup-growth-bound` there are $M\ge1$ and $\omega\ge0$ with $\|S(t)\|\le Me^{\omega t}$ for all $t\ge0$. Let $0\le r\le t$ and $h=t-r$. Since $S(t)-S(r)=S(r)(S(h)-I)$, we have
$$
\|S(t)x-S(r)x\|\le Me^{\omega r}\,\|S(h)x-x\|,\qquad\|S(t)-S(r)\|\le Me^{\omega r}\,\|S(h)-I\|.
$$
On an interval $[0,T]$ the factor $Me^{\omega r}$ is at most $Me^{\omega T}$, and $h=|t-r|$. So the first estimate gives (1), and the second one gives (3).

(2) Let $(t_n,x_n)\to(t,x)$ in $[0,\infty)\times X$, and let $T\ge t_n$ for all $n$. Then
$$
\begin{aligned}
\|S(t_n)x_n-S(t)x\|&\le\|S(t_n)(x_n-x)\|+\|S(t_n)x-S(t)x\|\\
&\le Me^{\omega T}\,\|x_n-x\|+\|S(t_n)x-S(t)x\|,
\end{aligned}
$$
and the right-hand side converges to $0$ by (1).
:::

:::{prf:proposition} An equivalent norm
:label: prop-semigroup-renorming

Let $S$ be a strongly continuous semigroup on $X$ with the growth bound $(M,\omega)$. For $x\in X$ let
$$
|x|_S=\sup_{t\ge0}e^{-\omega t}\,\|S(t)x\|.
$$
Then $|\cdot|_S$ is a norm on $X$ with $\|x\|\le|x|_S\le M\|x\|$ for all $x\in X$, and $|S(t)x|_S\le e^{\omega t}\,|x|_S$ for all $x\in X$ and $t\ge0$.
:::

:::{prf:proof}
The supremum is at most $M\|x\|$, and for $t=0$ we see that it is at least $\|x\|$. A supremum of seminorms is a seminorm where it is finite, and $|x|_S\ge\|x\|$ shows that it is a norm. For $t\ge0$ we have
$$
|S(t)x|_S=\sup_{s\ge0}e^{-\omega s}\,\|S(s+t)x\|=e^{\omega t}\sup_{s\ge0}e^{-\omega(s+t)}\,\|S(s+t)x\|\le e^{\omega t}\,|x|_S.
$$
:::

So $S$ is a strongly continuous semigroup with the growth bound $(1,\omega)$ on the Banach space $(X,|\cdot|_S)$, which has the same topology as $X$. For $\omega=0$ it is a contraction semigroup there.

(sec-uniformly-continuous-semigroups)=
## Uniformly continuous semigroups

The exponential of a bounded operator $A\in B(X)$ is formed in the Banach algebra $B(X)$ ({prf:ref}`def-banach-exponential`).

:::{prf:theorem} Uniformly continuous semigroups
:label: thm-uniformly-continuous-semigroup

1. For $A\in B(X)$ the operators $S(t)=\exp(tA)$, $t\ge0$, form a uniformly continuous semigroup with the growth bound $(1,\|A\|)$, and
   $$
   \Bigl\|\frac{S(t)-I}t-A\Bigr\|\to0\qquad\text{as }t\to0.
   $$
1. Every uniformly continuous semigroup $S$ on $X$ is of this form: there is exactly one $A\in B(X)$ with $S(t)=\exp(tA)$ for all $t\ge0$.
:::

:::{prf:proof}
For $X=\{0\}$ the claims are trivial, so let $X\ne\{0\}$.

(1) The semigroup law is {prf:ref}`thm-exponential-sum`(1), and $\|S(t)-I\|\le e^{t\|A\|}-1\to0$ as $t\to0$ by {prf:ref}`prop-exponential-continuous`. The definition of the exponential series gives $\|\exp(tA)\|\le e^{t\|A\|}$, because $\|I\|\le1$. The limit is the derivative of $t\mapsto\exp(tA)$ at $0$ ({prf:ref}`thm-exponential-derivative`).

(2) Let $S$ be uniformly continuous. There is a $\delta>0$ with $\|S(t)-I\|<1$ for $0\le t\le\delta$, and for these $t$ the operator $S(t)$ is invertible in $B(X)$ ({prf:ref}`prop-neumann-series`). For every $t\ge0$ there is an integer $n\ge1$ with $t/n\le\delta$, so $S(t)=S(t/n)^n$ is invertible too. Let $G(t)=S(t)$ for $t\ge0$ and $G(t)=S(-t)^{-1}$ for $t<0$.

We claim that $G(s+t)=G(s)G(t)$ for all $s,t\in\mathbb{R}$. The operators $S(r)$ and their inverses commute with each other. Let $r\ge0$ be so large that $s+r$ and $t+r$ are not negative. For $a\in\mathbb{R}$ and $b\ge0$ with $a+b\ge0$ we have $G(a+b)=G(a)S(b)$: for $a\ge0$ this is the semigroup law, and for $a<0$ we have $S(b)=S(a+b)S(-a)$. Hence
$$
\begin{aligned}
G(s+t)\,S(2r)&=S(s+r+t+r)=S(s+r)\,S(t+r)\\
&=G(s)S(r)\,G(t)S(r)=G(s)G(t)\,S(2r),
\end{aligned}
$$
and we can cancel $S(2r)$.

The map $G$ is continuous on $[0,\infty)$ by {prf:ref}`prop-semigroup-orbits-continuous`(3), and on $(-\infty,0]$ because inversion is continuous ({prf:ref}`prop-invertible-operators-open`). By {prf:ref}`thm-one-parameter-groups-banach` there is an $A\in B(X)$ with $G(t)=\exp(tA)$ for all $t\in\mathbb{R}$. By (1) the operator $A$ is the limit of $\frac1t(S(t)-I)$, so $S$ determines $A$.
:::

On a finite-dimensional space $X$ every strongly continuous semigroup is uniformly continuous, because the convergence $S(t)x\to x$ on the vectors of a basis implies that $\|S(t)-I\|\to0$. So the strongly continuous semigroups on $\mathbb{F}^n$ are the families $\exp(tA)$ for matrices $A$.

(sec-semigroup-examples)=
## Examples

:::{prf:example} Multiplication semigroups
:label: ex-multiplication-semigroup

Let $(\Omega,\mu)$ be a measure space, $1\le p<\infty$, and let $m\colon\Omega\to\mathbb{F}$ be a measurable function with $\operatorname{Re}m\le\omega$ for some $\omega\in\mathbb{R}$. For $t\ge0$ and $f\in L^p(\mu)$ let
$$
S(t)f=e^{tm}f.
$$
Since $|e^{tm}|\le e^{\omega t}$, these operators satisfy $\|S(t)\|\le e^{\omega t}$. They have the properties (1) and (2) of {prf:ref}`def-strongly-continuous-semigroup`. For $0\le t\le1$ we have $|e^{tm}f-f|^p\le(e^{|\omega|}+1)^p\,|f|^p$, and $e^{tm}f\to f$ pointwise as $t\to0$, so $S(t)f\to f$ in $L^p(\mu)$ by dominated convergence. So $S$ is a strongly continuous semigroup with the growth bound $(1,\omega)$.

It need not be uniformly continuous. For the counting measure on $\mathbb{N}$ and $m(n)=-n$ we get the contraction semigroup $S(t)(x_n)_n=(e^{-nt}x_n)_n$ on $\ell^p$, and $\|S(t)-I\|=\sup_n(1-e^{-nt})=1$ for every $t>0$. On $\ell^\infty$ the same formula defines operators with the properties (1) and (2) of {prf:ref}`def-strongly-continuous-semigroup` but not with (3), because $\|S(t)x-x\|_\infty=1$ for the sequence $x=(1,1,1,\dots)$ and $t>0$.
:::

:::{prf:example} Translations
:label: ex-translation-semigroups

Let $1\le p<\infty$.

1. On $L^p(\mathbb{R})$ the operators $(S(t)f)(x)=f(x+t)$ are isometries, and they form a contraction semigroup, the *translation semigroup*: the property (3) is the continuity of translations ({prf:ref}`cor-continuity-of-translations`). If $f\ne0$ vanishes outside an interval of length less than $t$, then $f$ and $S(t)f$ have disjoint supports, hence $\|S(t)f-f\|_p=2^{1/p}\,\|f\|_p$. So $\|S(t)-I\|\ge2^{1/p}$ for every $t>0$, and $S$ is not uniformly continuous.
1. On $L^\infty(\mathbb{R})$ the translations do not have the property (3): for the indicator function $f$ of $[0,1]$ we have $\|S(t)f-f\|_\infty=1$ for every $t>0$.
1. On $L^p(0,1)$ let $(S(t)f)(x)=f(x+t)$ if $x+t<1$, and $(S(t)f)(x)=0$ otherwise. We get $S(t)f$ if we extend $f$ by $0$ to $\mathbb{R}$, apply the operator of (1), and restrict the result to $(0,1)$. So $\|S(t)\|\le1$, and $S(t)f\to f$ as $t\to0$. The semigroup law can be read off from the definition. So $S$ is a contraction semigroup. It is *nilpotent*: $S(t)=0$ for $t\ge1$. Hence it satisfies the growth bound $(e^{|\omega|},\omega)$ for every $\omega\in\mathbb{R}$. For $\omega<0$ it does not satisfy the growth bound $(1,\omega)$, because $\|S(t)\|=1$ for $0\le t<1$. So the smallest possible constant $M$ depends on $\omega$, and it can be greater than $1$.
:::

For $t>0$ the *heat kernel* is the function
$$
h_t(x)=(4\pi t)^{-n/2}\,e^{-|x|^2/(4t)}\qquad(x\in\mathbb{R}^n).
$$
It is positive, and by {prf:ref}`lem-fourier-gaussian`, with $\frac1{4t}$ in the place of $t$, its Fourier transform is $\widehat{h_t}(\xi)=(2\pi)^{-n/2}\,e^{-t|\xi|^2}$. The value at $\xi=0$ gives $\int h_t\,dx=1$.

:::{prf:proposition} Heat semigroup
:label: prop-heat-semigroup

Let $1\le p<\infty$. The operators $S(0)=I$ and
$$
S(t)f=h_t*f\qquad(t>0,\ f\in L^p(\mathbb{R}^n))
$$
form a contraction semigroup on $L^p(\mathbb{R}^n)$, the *heat semigroup*.
:::

:::{prf:proof}
By {prf:ref}`prop-young-convolution` we have $\|h_t*f\|_p\le\|h_t\|_1\,\|f\|_p=\|f\|_p$. For $s,t>0$ the integrable functions $h_s*h_t$ and $h_{s+t}$ have the same Fourier transform $(2\pi)^{-n/2}\,e^{-(s+t)|\xi|^2}$ ({prf:ref}`prop-fourier-rules`(3)), so they are equal almost everywhere ({prf:ref}`thm-fourier-inversion`(2)). Since $h_s*(h_t*|f|)$ is finite almost everywhere, Fubini's theorem ({prf:ref}`thm-fubini`) gives $h_s*(h_t*f)=(h_s*h_t)*f=h_{s+t}*f$. This is the semigroup law.

For the strong continuity we substitute $y\mapsto\sqrt t\,y$ in the convolution. As $t^{n/2}\,h_t(\sqrt t\,y)=h_1(y)$ and $\int h_1\,dy=1$, we get
$$
(h_t*f-f)(x)=\int_{\mathbb{R}^n}h_1(y)\,\bigl(f(x-\sqrt t\,y)-f(x)\bigr)\,dy
$$
for almost every $x$. By Hölder's inequality ({prf:ref}`thm-hoelder-inequality-integrals`) for the measure $h_1\,dy$ of total mass $1$, the $p$-th power of the absolute value of the right-hand side is at most $\int h_1(y)\,|f(x-\sqrt t\,y)-f(x)|^p\,dy$. We integrate over $x$ and exchange the integrals ({prf:ref}`thm-tonelli`):
$$
\|h_t*f-f\|_p^p\le\int_{\mathbb{R}^n}h_1(y)\,\bigl\|f(\cdot-\sqrt t\,y)-f\bigr\|_p^p\,dy.
$$
For $t\to0$ the integrand converges to $0$ for every $y$ ({prf:ref}`cor-continuity-of-translations`), and it is at most $2^p\,\|f\|_p^p\,h_1(y)$. So the integral converges to $0$ by dominated convergence ({prf:ref}`thm-dominated-convergence`).
:::

The function $u(t,x)=(h_t*f)(x)$ solves the heat equation $\partial_tu=\Delta u$ with the initial value $f$. {prf:ref}`prop-heat-semigroup-generator` makes this precise: the generator of the heat semigroup is the Laplace operator.

% history

Uniformly continuous one-parameter groups are older than the general theory: in 1936 Nagumo
treated the continuous one-parameter groups in a Banach algebra and showed that they are given by
the exponential series (Section 5 of {cite}`Nagumo1936`). Groups of unitary operators that are
continuous only in the strong sense were studied in connection with Stone's theorem
({prf:ref}`thm-stone`), whose history is told on [](#sec-one-parameter-operator-groups).

One-parameter semigroups of bounded operators on a Banach space are the subject of Yosida's paper
of 1948 {cite:p}`Yosida1948`. It treats strongly continuous semigroups of contractions on a
complex Banach space, and it refers to the earlier work of Hille. In 1952 Miyadera treated
semigroups whose operators need not be contractions {cite:p}`Miyadera1952`. The history of the
theorems on the generation of semigroups is told on [](#sec-generation-of-semigroups).

The page follows the book of Rudin (Definition 13.34 to Theorem 13.36 of {cite}`Rudin1991`) and
the lecture notes edited by Nagel (Chapter A-I of {cite}`ArendtEtAl1986`), which are also the
source of the examples; see also Schmüdgen (Section 6.3 of {cite}`Schmudgen2012`). In the
lecture notes the *growth bound* of a semigroup is one number, the infimum of all $\omega$ for
which there is an $M$ with $\|S(t)\|\le Me^{\omega t}$ (Definition A-I.1.3 of
{cite}`ArendtEtAl1986`). On this page it is a pair $(M,\omega)$ for which this estimate holds.

% formalisation-note

The strongly continuous semigroups, their growth bounds and orbits, the uniformly continuous semigroups, and the multiplication semigroups on $L^p$ are formalised in Tau Ceti, in the directory `TauCeti/Analysis/Semigroups`, and the heat semigroup in `TauCeti/Analysis/PDE/HeatKernel/Semigroup.lean` (by the Tau Ceti contributors). According to the headers of the files, parts of the theory of semigroups are ported and adapted from the library `hille-yosida` of `mrdouglasny`. The scalars are real there, the space need not be complete in the definition, and complex-linear semigroups are semigroups on the underlying real space whose operators are complex linear. The groups of operators on $L^p$ that come from measure-preserving flows, such as translations, are in `TauCeti/Dynamics/Flow/LpKoopman.lean`. The equivalent norm of {prf:ref}`prop-semigroup-renorming` occurs in Tau Ceti only inside the proof of the theorem on bounded perturbations, and it was not found in Mathlib.
