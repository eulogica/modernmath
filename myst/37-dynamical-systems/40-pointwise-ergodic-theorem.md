(sec-pointwise-ergodic-theorem)=
# The pointwise ergodic theorem

The pointwise ergodic theorem, also called Birkhoff's ergodic theorem, says that for a map $T$ that preserves a finite measure and an
integrable function $f$ the averages $\frac1n\big(f(x)+f(T(x))+\dots+f(T^{n-1}(x))\big)$ converge for almost every point $x$. The limit is
the conditional expectation of $f$ given the invariant sets. If $T$ is ergodic, it is the mean value of $f$ over the whole space, so that
the average over the time is equal to the average over the space. For example, let $T(x)=10x-\lfloor10x\rfloor$ for $x\in[0,1)$, and let
$f(x)=1$ if the first decimal digit of $x$ is a seven, and $f(x)=0$ otherwise. The map is ergodic for Lebesgue measure, and the theorem says
that for almost every number $x$ the relative frequency of the sevens among its first $n$ decimal digits converges to $\frac1{10}$ as
$n\to\infty$.

This page contains, as its main results, Birkhoff's theorem for finite measures ({prf:ref}`thm-birkhoff-ergodic-theorem`) and for ergodic
maps ({prf:ref}`thm-birkhoff-theorem-for-ergodic-maps`), for functions with values in a Banach space; the convergence almost everywhere for
arbitrary invariant measures and functions in $L^p$ ({prf:ref}`thm-convergence-of-birkhoff-averages-almost-everywhere`); and Maker's
theorem, in which the function changes with the time ({prf:ref}`thm-maker-ergodic-theorem`). The convergence in $L^p$ is the mean ergodic
theorem ({prf:ref}`thm-mean-ergodic-theorem-in-lebesgue-spaces`).

It also contains the lemma that the functions with convergent averages form a closed subspace
({prf:ref}`lem-closedness-of-convergence-almost-everywhere`); the frequency of the visits of an orbit to a set
({prf:ref}`cor-frequency-of-visits`); ergodic maps with an infinite invariant measure
({prf:ref}`cor-birkhoff-averages-for-infinite-measures`); the averages in both directions for a bijective map
({prf:ref}`prop-averages-in-both-directions`); nonnegative functions whose integral may be infinite
({prf:ref}`prop-averages-of-nonnegative-functions`); Maker's theorem in $L^p$ ({prf:ref}`thm-maker-theorem-in-lebesgue-spaces`) and for
ergodic maps ({prf:ref}`cor-maker-theorem-for-ergodic-maps`); the averages of a convergent sequence of functions along an orbit
({prf:ref}`prop-averages-of-a-sequence-of-functions`); examples with digits and rotations ({prf:ref}`ex-pointwise-ergodic-theorem`); and a
function that is not integrable although its averages converge to $0$ at every point
({prf:ref}`ex-convergent-averages-of-a-nonintegrable-function`).

**Conventions.** The conventions are those of [](#sec-birkhoff-sums) and [](#sec-koopman-operator-mean-ergodic-theorem). In particular
$\mathbb{N}=\{0,1,2,\dots\}$, $S_nf$ and $A_nf$ are the Birkhoff sums and averages of a function $f$ under the map $T$
({prf:ref}`def-birkhoff-sum`), $\mathcal{I}_T$ is the $\sigma$-algebra of the measurable sets $A$ with $T^{-1}(A)=A$
({prf:ref}`def-invariant-sigma-algebra`), and $\mathbb{E}(f\mid\mathcal{I}_T)$ is the conditional expectation given $\mathcal{I}_T$. For a
function $f\in L^p(\mu;V)$ a statement about the values $A_nf(x)$ at almost every point $x$ does not depend on the choice of a function in
the class of $f$ ({prf:ref}`prop-measurability-of-birkhoff-sums`(2)). For a measure space $(X,\mathcal{A},\mu)$, $\mathcal{A}_\mu$ is the
$\sigma$-algebra of {prf:ref}`def-complete-measure`, which consists of the sets that are equal almost everywhere to a set in $\mathcal{A}$,
and $\mu(A)$ is the measure of a set $A\in\mathcal{A}_\mu$ for the completion of $\mu$.

(sec-pe-convergence)=
## Convergence almost everywhere

The proof has two parts. For the functions in a dense set the averages converge for simple reasons, and the maximal inequality extends the
convergence to all functions. The second part is the following lemma.

:::{prf:lemma} Functions with convergent averages
:label: lem-closedness-of-convergence-almost-everywhere

Let $T\colon X\to X$ preserve the measure $\mu$ of a measure space $(X,\mathcal{A},\mu)$, let $V$ be a Banach space, and let
$1\leq p<\infty$. The set of the functions $f\in L^p(\mu;V)$ for which the sequence $(A_nf(x))_{n\geq1}$ converges for almost every $x\in X$
is a closed linear subspace of $L^p(\mu;V)$.
:::

:::{prf:proof}
It is a linear subspace, because $A_n(af+bg)=aA_nf+bA_ng$. For $f\in L^p(\mu;V)$ let

$$
\omega_f(x)=\limsup_{m,n\to\infty}\|A_mf(x)-A_nf(x)\|\in[0,\infty] .
$$

Since $V$ is complete, the averages converge at $x$ if and only if $\omega_f(x)=0$. Let $f$ be in the closure of the subspace, let $a>0$,
and let $g$ be a function in the subspace. For almost every $x$ we have $\omega_g(x)=0$, and hence

$$
\omega_f(x)\leq\omega_{f-g}(x)+\omega_g(x)\leq2\sup_{n\geq1}\|A_n(f-g)(x)\| .
$$

By {prf:ref}`cor-weak-type-inequality-for-birkhoff-averages` the set $\{\omega_f>2a\}$ is contained, up to a null set, in a measurable set
of measure at most $a^{-p}\|f-g\|_p^p$. This number can be made arbitrarily small by the choice of $g$, and so $\{\omega_f>2a\}$ is
negligible. Since this holds for every $a>0$, we have $\omega_f=0$ almost everywhere.
:::

:::{prf:theorem} Convergence of Birkhoff averages almost everywhere
:label: thm-convergence-of-birkhoff-averages-almost-everywhere

Let $T\colon X\to X$ preserve the measure $\mu$ of a measure space $(X,\mathcal{A},\mu)$, let $V$ be a Banach space, let $1\leq p<\infty$,
and let $f\in L^p(\mu;V)$. There is a strongly measurable function $\overline f\colon X\to V$ with $\overline f\circ T=\overline f$ at every
point such that

$$
A_nf(x)\to\overline f(x)\quad\text{as }n\to\infty,\text{ for almost every }x\in X .
$$

It belongs to $L^p(\mu;V)$, and $\|\overline f\|_p\leq\|f\|_p$. If $p>1$, then also $\|A_nf-\overline f\|_p\to0$ as $n\to\infty$.
:::

:::{prf:proof}
Let $D_p(V)$ be the closed subspace of $L^p(\mu;V)$ of {prf:ref}`lem-closedness-of-convergence-almost-everywhere`.

(a) We show that $D_2(\mathbb{K})=L^2(\mu)$. Let $f\in L^2(\mu)$, and let $Pf$ be the limit of the averages $A_nf$ in $L^2(\mu)$
({prf:ref}`thm-mean-ergodic-theorem-for-maps`). We have $(Pf)\circ T=Pf$ almost everywhere, and hence $(Pf)\circ T^k=Pf$ almost everywhere
for every $k$ ({prf:ref}`prop-fixed-space-of-the-koopman-operator`). So $A_n(Pf)=Pf$ almost everywhere for every $n$, and
$Pf\in D_2(\mathbb{K})$. By {prf:ref}`prop-rules-for-birkhoff-sums`(5) we have $f-f\circ T^k=S_kf-(S_kf)\circ T$, and therefore

$$
f-A_nf=\frac1n\sum_{k=0}^{n-1}(f-f\circ T^k)=g_n-g_n\circ T\qquad\text{with}\qquad g_n=\frac1n\sum_{k=0}^{n-1}S_kf\in L^2(\mu) .
$$

So $f-Pf$ is a limit in $L^2(\mu)$ of functions of the form $g-g\circ T$ with $g\in L^2(\mu)$, and it is enough to show that these functions
are in $D_2(\mathbb{K})$. By {prf:ref}`prop-birkhoff-sums-of-coboundaries`(1) we have $A_n(g-g\circ T)=\frac1ng-\frac1ng\circ T^n$. Since
$T^n$ preserves $\mu$,

$$
\int\sum_{n=1}^\infty\Big|\frac1ng\circ T^n\Big|^2\,d\mu=\sum_{n=1}^\infty\frac1{n^2}\int|g|^2\,d\mu<\infty .
$$

So the series converges almost everywhere, and $\frac1ng(T^n(x))\to0$ for almost every $x$. Hence $A_n(g-g\circ T)\to0$ almost everywhere.

(b) We show that $D_p(V)=L^p(\mu;V)$. Let $A\in\mathcal{A}$ with $\mu(A)<\infty$, and let $v\in V$. By (a) the averages
$A_n(1_Av)=(A_n1_A)v$ converge almost everywhere, and so $1_Av\in D_p(V)$. The linear combinations of these functions are dense in
$L^p(\mu;V)$. This is {prf:ref}`thm-bochner-lp`(2) if $\mu$ is $\sigma$-finite. In general a function $f\in L^p(\mu;V)$ vanishes outside a
countable union $Y$ of sets of finite measure ({prf:ref}`prop-markov-inequality`(3)), and one applies the theorem to the restriction of
$\mu$ to $Y$. The claim follows, since $D_p(V)$ is closed.

(c) Let $f\in L^p(\mu;V)$ be strongly measurable, and let $C$ be the set of the points at which the averages $A_nf$ converge. It is
measurable ({prf:ref}`prop-coincidence-and-convergence-sets`(2)), its complement is a null set by (b), and $T^{-1}(C)=C$ by
{prf:ref}`prop-convergence-of-birkhoff-averages`(3). Let $\overline f(x)=\lim_nA_nf(x)$ for $x\in C$, and $\overline f(x)=0$ for
$x\in X\setminus C$. This function is strongly measurable ({prf:ref}`prop-coincidence-and-convergence-sets`(2) and
{prf:ref}`prop-rules-for-strongly-measurable-maps`(4)), and $\overline f\circ T=\overline f$ by
{prf:ref}`prop-convergence-of-birkhoff-averages`(3). By Fatou's lemma for norms ({prf:ref}`thm-completeness-lebesgue-spaces`(1)) and
{prf:ref}`prop-integrals-of-birkhoff-averages`(2) we have $\|\overline f\|_p\leq\liminf_n\|A_nf\|_p\leq\|f\|_p$.

(d) Let $p>1$. By {prf:ref}`thm-dominated-ergodic-theorem` the function $h=\sup_{n\geq1}\|A_nf\|$ belongs to $L^p(\mu)$, and
$\|A_nf-\overline f\|^p\leq(2h)^p$ almost everywhere. So $\int\|A_nf-\overline f\|^p\,d\mu\to0$ by dominated convergence
({prf:ref}`thm-dominated-convergence`).
:::

For $p=1$ and an infinite measure the averages need not converge in $L^1$ ({prf:ref}`ex-limits-of-the-mean-ergodic-theorem`(1)). It follows
from the theorem and from {prf:ref}`prop-convergence-of-birkhoff-averages`(2) that $\frac1nf(T^n(x))\to0$ for almost every $x$, for every
$f\in L^p(\mu;V)$ with $1\leq p<\infty$.

:::{prf:theorem} Birkhoff's ergodic theorem
:label: thm-birkhoff-ergodic-theorem

Let $\mu$ be a finite measure on a measurable space $(X,\mathcal{A})$, let $T\colon X\to X$ preserve $\mu$, let $V$ be a Banach space, and
let $f\in L^1(\mu;V)$. Then

$$
\frac1n\sum_{k=0}^{n-1}f(T^k(x))\to\mathbb{E}(f\mid\mathcal{I}_T)(x)\quad\text{as }n\to\infty,\text{ for almost every }x\in X .
$$
:::

:::{prf:proof}
By {prf:ref}`thm-convergence-of-birkhoff-averages-almost-everywhere` the averages $A_nf$ converge almost everywhere to a function
$\overline f$. By {prf:ref}`thm-mean-ergodic-theorem-in-lebesgue-spaces` they converge to $\mathbb{E}(f\mid\mathcal{I}_T)$ in $L^1(\mu;V)$,
and so a subsequence converges to this function almost everywhere ({prf:ref}`thm-bochner-lp`(1)). Hence
$\overline f=\mathbb{E}(f\mid\mathcal{I}_T)$ almost everywhere.
:::

In particular the limit has the same integral as $f$ over $X$, and over every set in $\mathcal{I}_T$. The theorem also holds, with the same
proof, for an infinite invariant measure that is $\sigma$-finite on $\mathcal{I}_T$, because the averages then converge to
$\mathbb{E}(f\mid\mathcal{I}_T)$ in $L^1(\mu;V)$ as well ({prf:ref}`prop-convergence-in-l1-for-infinite-measures`).

(sec-pe-consequences)=
## Consequences

:::{prf:theorem} Birkhoff's theorem for ergodic maps
:label: thm-birkhoff-theorem-for-ergodic-maps

Let $\mu$ be a finite measure with $\mu(X)>0$ on a measurable space $(X,\mathcal{A})$, let $T\colon X\to X$ be ergodic for $\mu$, let $V$ be
a Banach space, and let $f\in L^1(\mu;V)$. Then

$$
\frac1n\sum_{k=0}^{n-1}f(T^k(x))\to\frac1{\mu(X)}\int f\,d\mu\quad\text{as }n\to\infty,\text{ for almost every }x\in X .
$$
:::

:::{prf:proof}
This is {prf:ref}`thm-birkhoff-ergodic-theorem`, since $\mathbb{E}(f\mid\mathcal{I}_T)$ is equal almost everywhere to the constant on the
right by {prf:ref}`thm-mean-ergodic-theorem-for-ergodic-maps`(1).
:::

Conversely, let $T$ preserve the finite measure $\mu$ with $\mu(X)>0$, and let $A_n1_A\to\frac{\mu(A)}{\mu(X)}$ almost everywhere for every
$A\in\mathcal{A}$. Then $T$ is ergodic. Indeed, if $A\in\mathcal{I}_T$, then $A_n1_A=1_A$ for every $n$. So $1_A$ is constant almost
everywhere, that is, $A$ is null or conull, and $T$ is ergodic by {prf:ref}`thm-ergodicity-and-invariant-sets`(1); compare
{prf:ref}`thm-ergodicity-and-averages`.

:::{prf:corollary} Frequency of visits
:label: cor-frequency-of-visits

Let $\mu$ be a finite measure with $\mu(X)>0$ on a measurable space $(X,\mathcal{A})$, let $T\colon X\to X$ be ergodic for $\mu$, and let
$A\in\mathcal{A}_\mu$. For almost every $x\in X$ we have

$$
\frac1n\,\big|\{k\in\mathbb{N}:k<n,\ T^k(x)\in A\}\big|\to\frac{\mu(A)}{\mu(X)}\qquad\text{as }n\to\infty .
$$

In particular, if $a$ is a real number with $\mu(A)<a\,\mu(X)$, then for almost every $x$ and all sufficiently large $n$ there are at most
$an$ numbers $k<n$ in $\mathbb{N}$ with $T^k(x)\in A$.
:::

:::{prf:proof}
The number on the left is $A_n1_A(x)$. The set $A$ is equal almost everywhere to a set $B\in\mathcal{A}$ with $\mu(B)=\mu(A)$
({prf:ref}`prop-negligible-sets`(5)), and almost every $x$ satisfies $A_n1_A(x)=A_n1_B(x)$ for every $n$
({prf:ref}`prop-measurability-of-birkhoff-sums`(2)). So the claim is {prf:ref}`thm-birkhoff-theorem-for-ergodic-maps` for the function
$1_B$. The last statement follows from the convergence.
:::

:::{prf:corollary} Ergodic maps with an infinite invariant measure
:label: cor-birkhoff-averages-for-infinite-measures

Let $\mu$ be a measure with $\mu(X)=\infty$ on a measurable space $(X,\mathcal{A})$, let $T\colon X\to X$ be ergodic for $\mu$, let $V$ be a
Banach space, let $1\leq p<\infty$, and let $f\in L^p(\mu;V)$. Then $A_nf(x)\to0$ as $n\to\infty$, for almost every $x\in X$. In particular,
if $\mu(A)<\infty$ for a set $A\in\mathcal{A}$, then $\frac1n\big|\{k\in\mathbb{N}:k<n,\ T^k(x)\in A\}\big|\to0$ for almost every $x\in X$.
:::

:::{prf:proof}
The function $\overline f$ of {prf:ref}`thm-convergence-of-birkhoff-averages-almost-everywhere` satisfies $\overline f\circ T=\overline f$.
So it is equal almost everywhere to a constant $v\in V$ by {prf:ref}`thm-ergodicity-and-invariant-functions`(2). Since
$\|v\|^p\mu(X)=\|\overline f\|_p^p<\infty$, we have $v=0$. The last statement is the case $f=1_A$.
:::

:::{prf:proposition} Averages in both directions
:label: prop-averages-in-both-directions

Let $\mu$ be a finite measure on a measurable space $(X,\mathcal{A})$, let $T\colon X\to X$ be a bijective map that preserves $\mu$, and let
$T^{-1}$ be measurable. Let $V$ be a Banach space, and let $f\in L^1(\mu;V)$. For almost every $x\in X$ the averages

$$
\frac1n\sum_{k=0}^{n-1}f(T^k(x))\qquad\text{and}\qquad\frac1n\sum_{k=0}^{n-1}f(T^{-k}(x))
$$

converge to the same limit $\mathbb{E}(f\mid\mathcal{I}_T)(x)$ as $n\to\infty$.
:::

:::{prf:proof}
The map $T^{-1}$ preserves $\mu$ by {prf:ref}`prop-rules-for-measure-preserving-maps`(4). For $A\in\mathcal{A}$ we have $T^{-1}(A)=A$ if and
only if $A=T(A)$, and so $\mathcal{I}_{T^{-1}}=\mathcal{I}_T$. The claim is {prf:ref}`thm-birkhoff-ergodic-theorem` for $T$ and for
$T^{-1}$.
:::

For functions $f\colon X\to[0,\infty]$ the Birkhoff sums have values in the monoid $[0,\infty]$, and the conditional expectation
$\mathbb{E}(f\mid\mathcal{I}_T)\colon X\to[0,\infty]$ is that of {prf:ref}`thm-conditional-expectation-nonnegative`.

:::{prf:proposition} Averages of nonnegative functions
:label: prop-averages-of-nonnegative-functions

Let $\mu$ be a finite measure on a measurable space $(X,\mathcal{A})$, let $T\colon X\to X$ preserve $\mu$, and let $f\colon X\to[0,\infty]$
be measurable.

1. For almost every $x\in X$ we have $\frac1nS_nf(x)\to\mathbb{E}(f\mid\mathcal{I}_T)(x)$ in $[0,\infty]$ as $n\to\infty$.
1. Let $T$ be ergodic, and let $\int f\,d\mu=\infty$. Then $\frac1nS_nf(x)\to\infty$ for almost every $x\in X$. So a nonnegative measurable
   function is integrable if the averages $\frac1nS_nf(x)$ under an ergodic map have a finite upper limit at every point $x$ of a set of
   positive measure.
:::

:::{prf:proof}
(1) Let $h=\mathbb{E}(f\mid\mathcal{I}_T)$. For an integer $m\geq1$ the function $f_m=\min(f,m)$ is integrable. By
{prf:ref}`thm-birkhoff-ergodic-theorem` we have

$$
\liminf_{n\to\infty}\frac1nS_nf\geq\lim_{n\to\infty}\frac1nS_nf_m=\mathbb{E}(f_m\mid\mathcal{I}_T)
$$

almost everywhere, and the right side converges to $h$ almost everywhere as $m\to\infty$
({prf:ref}`thm-conditional-expectation-nonnegative`(3)). So $\liminf_n\frac1nS_nf\geq h$ almost everywhere, and the claim holds for almost
every $x$ with $h(x)=\infty$.

The set $B=\{h\leq m\}$ is in $\mathcal{I}_T$, and $\int_Bf\,d\mu=\int_Bh\,d\mu\leq m\,\mu(X)<\infty$. So $1_Bf$ is finite almost everywhere
({prf:ref}`prop-markov-inequality`(3)), and it is equal almost everywhere to an integrable real function. By
{prf:ref}`prop-measurability-of-birkhoff-sums`(2) and {prf:ref}`thm-birkhoff-ergodic-theorem` we have
$\frac1nS_n(1_Bf)\to\mathbb{E}(1_Bf\mid\mathcal{I}_T)$ almost everywhere, and $\mathbb{E}(1_Bf\mid\mathcal{I}_T)=1_Bh$ by
{prf:ref}`thm-conditional-expectation-nonnegative`(1) and (2). Since $T^{-1}(B)=B$, we have $S_n(1_Bf)=1_BS_nf$. Hence $\frac1nS_nf\to h$
almost everywhere on $\{h\leq m\}$, for every $m$.

(2) We have $h\circ T=h$ by {prf:ref}`prop-functions-measurable-for-invariant-sets`(2). So $h$ is equal almost everywhere to a constant
$c\in[0,\infty]$ by {prf:ref}`thm-ergodicity-and-invariant-functions`(1); the space $[0,\infty]$ is countably separated, because the sets
$(r,\infty]$ with rational $r\geq0$ separate its points. Since $c\,\mu(X)=\int h\,d\mu=\int f\,d\mu=\infty$ and $\mu$ is finite, $c=\infty$.
The first statement follows from (1), and it implies the second one.
:::

For functions that take both signs, the last statement of (2) is not true in general: the averages can converge to $0$ at every point
although the function is not integrable ({prf:ref}`ex-convergent-averages-of-a-nonintegrable-function`). For infinite measures the statement
fails also for nonnegative functions: under the translation $x\mapsto x+1$ of the integers with counting measure, which is ergodic, the
averages of every real function that vanishes on $\{0,1,2,\dots\}$ converge to $0$ at every point, whether or not it is integrable.

(sec-pe-maker)=
## Functions that change with the time

In the following theorems the function that is evaluated at the point $T^k(x)$ depends on $k$. In Maker's theorem it depends on the time
$n-1-k$ that remains.

:::{prf:theorem} Maker's ergodic theorem
:label: thm-maker-ergodic-theorem

Let $\mu$ be a finite measure on a measurable space $(X,\mathcal{A})$, let $T\colon X\to X$ preserve $\mu$, and let $V$ be a Banach space.
Let $f,g_0,g_1,g_2,\dots$ be functions from $X$ to $V$ and $G\colon X\to[0,\infty)$ an integrable function such that the functions $g_j$ are
almost everywhere strongly measurable, $\|g_j\|\leq G$ almost everywhere for every $j\in\mathbb{N}$, and $g_j\to f$ almost everywhere as
$j\to\infty$. So $f$ is integrable, because $\|f\|\leq G$ almost everywhere. Then

$$
\frac1n\sum_{k=0}^{n-1}g_{n-1-k}(T^k(x))\to\mathbb{E}(f\mid\mathcal{I}_T)(x)\quad\text{as }n\to\infty,\text{ for almost every }x\in X .
$$
:::

:::{prf:proof}
The function $f$ is almost everywhere strongly measurable ({prf:ref}`prop-rules-for-strongly-measurable-maps`(6)), and $\|f\|\leq G$ almost
everywhere. So $f\in L^1(\mu;V)$. For $N\in\mathbb{N}$ let $D_N=\sup_{j\geq N}\|g_j-f\|$. Then $0\leq D_N\leq2G$ almost everywhere, and
$D_N$ is equal almost everywhere to a measurable real function. So $D_N$ is integrable. Moreover $D_N\to0$ almost everywhere as
$N\to\infty$.

For almost every $x\in X$ the following holds: at each of the points $T^k(x)$ with $k\in\mathbb{N}$ we have $\|g_j-f\|\leq D_N$ for all
$j\geq N$ and $\|g_j-f\|\leq2G$ for all $j$ ({prf:ref}`prop-nonsingular-maps`(2) and {prf:ref}`prop-negligible-sets`(1)); the averages
$A_nf(x)$, $A_nG(x)$, and $A_nD_N(x)$ converge to the values of the conditional expectations of $f$, $G$, and $D_N$ at $x$, for every $N$
({prf:ref}`thm-birkhoff-ergodic-theorem`); and $\mathbb{E}(D_N\mid\mathcal{I}_T)(x)\to0$ as $N\to\infty$
({prf:ref}`thm-convergence-of-conditional-expectations`(1)). Let $x$ be such a point, let $N\in\mathbb{N}$, and let $n>N$. If $k\leq n-1-N$,
then $n-1-k\geq N$. Therefore

$$
\begin{aligned}
&\Big\|\frac1n\sum_{k=0}^{n-1}g_{n-1-k}(T^k(x))-A_nf(x)\Big\|\\
&\qquad\leq\frac1n\sum_{k=0}^{n-N-1}D_N(T^k(x))+\frac1n\sum_{k=n-N}^{n-1}2G(T^k(x))\\
&\qquad=\frac1nS_{n-N}D_N(x)+\frac2n\big(S_nG(x)-S_{n-N}G(x)\big) .
\end{aligned}
$$

Let $n\to\infty$. By {prf:ref}`prop-convergence-of-birkhoff-averages`(2) the first term converges to $\mathbb{E}(D_N\mid\mathcal{I}_T)(x)$,
and $\frac1nS_nG(x)$ and $\frac1nS_{n-N}G(x)$ converge to the same number, so that the second term converges to $0$. Hence the upper limit
of the left side is at most $\mathbb{E}(D_N\mid\mathcal{I}_T)(x)$ for every $N$, and so it is $0$. Since
$A_nf(x)\to\mathbb{E}(f\mid\mathcal{I}_T)(x)$, the theorem follows.
:::

If all the functions $g_j$ are equal to $f$, this is {prf:ref}`thm-birkhoff-ergodic-theorem`. For the convergence in $L^p$ no common bound
is needed. The theorem is used in the proof of the Shannon–McMillan–Breiman theorem ([](#sec-shannon-mcmillan-breiman-theorem)).

:::{prf:theorem} Maker's theorem in Lebesgue spaces
:label: thm-maker-theorem-in-lebesgue-spaces

Let $\mu$ be a finite measure on a measurable space $(X,\mathcal{A})$, let $T\colon X\to X$ preserve $\mu$, let $V$ be a Banach space, let
$1\leq p<\infty$, and let $f,g_0,g_1,g_2,\dots$ be functions in $L^p(\mu;V)$ with $\|g_j-f\|_p\to0$ as $j\to\infty$. Then

$$
\Big\|\frac1n\sum_{k=0}^{n-1}g_{n-1-k}\circ T^k-\mathbb{E}(f\mid\mathcal{I}_T)\Big\|_p\to0\qquad\text{as }n\to\infty .
$$
:::

:::{prf:proof}
Since $g\mapsto g\circ T^k$ is a linear isometry of $L^p(\mu;V)$ ({prf:ref}`prop-integrals-of-birkhoff-averages`(2)), we have

$$
\Big\|\frac1n\sum_{k=0}^{n-1}g_{n-1-k}\circ T^k-A_nf\Big\|_p\leq\frac1n\sum_{k=0}^{n-1}\|g_{n-1-k}-f\|_p=\frac1n\sum_{j=0}^{n-1}\|g_j-f\|_p .
$$

The right side is the mean of the first $n$ terms of a sequence that converges to $0$, and so it converges to $0$. The claim follows from
{prf:ref}`thm-mean-ergodic-theorem-in-lebesgue-spaces`.
:::

:::{prf:corollary} Maker's theorem for ergodic maps
:label: cor-maker-theorem-for-ergodic-maps

Let $\mu$ be a finite measure with $\mu(X)>0$ on a measurable space $(X,\mathcal{A})$, let $T\colon X\to X$ be ergodic for $\mu$, and let
$V$ be a Banach space. Let $f,g_0,g_1,g_2,\dots$ be functions from $X$ to $V$ and $G\colon X\to[0,\infty)$ an integrable function such that
the functions $g_j$ are almost everywhere strongly measurable, $\|g_j\|\leq G$ almost everywhere for every $j\in\mathbb{N}$, and $g_j\to f$
almost everywhere as $j\to\infty$. So $f$ is integrable, because $\|f\|\leq G$ almost everywhere. Then

$$
\frac1n\sum_{k=0}^{n-1}g_{n-1-k}(T^k(x))\to\frac1{\mu(X)}\int f\,d\mu\quad\text{as }n\to\infty,\text{ for almost every }x\in X .
$$
:::

:::{prf:proof}
This follows from {prf:ref}`thm-maker-ergodic-theorem` and {prf:ref}`thm-mean-ergodic-theorem-for-ergodic-maps`(1).
:::

The same argument applies if the function at the time $k$ is $g_k$.

:::{prf:proposition} Averages of a sequence of functions
:label: prop-averages-of-a-sequence-of-functions

Let $\mu$ be a finite measure on a measurable space $(X,\mathcal{A})$, let $T\colon X\to X$ preserve $\mu$, and let $V$ be a Banach space.
Let $f,g_0,g_1,g_2,\dots$ be functions from $X$ to $V$ and $G\colon X\to[0,\infty)$ an integrable function such that the functions $g_j$ are
almost everywhere strongly measurable, $\|g_j\|\leq G$ almost everywhere for every $j\in\mathbb{N}$, and $g_j\to f$ almost everywhere as
$j\to\infty$. So $f$ is integrable, because $\|f\|\leq G$ almost everywhere. Then

$$
\frac1n\sum_{k=0}^{n-1}g_k(T^k(x))\to\mathbb{E}(f\mid\mathcal{I}_T)(x)\quad\text{as }n\to\infty,\text{ for almost every }x\in X .
$$
:::

:::{prf:proof}
Let $D_N=\sup_{j\geq N}\|g_j-f\|$. As in the proof of {prf:ref}`thm-maker-ergodic-theorem`, for almost every $x$ and all $n>N$ we have

$$
\begin{aligned}
\Big\|\frac1n\sum_{k=0}^{n-1}g_k(T^k(x))-A_nf(x)\Big\|
&\leq\frac1n\sum_{k=0}^{N-1}2G(T^k(x))+\frac1n\sum_{k=N}^{n-1}D_N(T^k(x))\\
&\leq\frac2nS_NG(x)+A_nD_N(x),
\end{aligned}
$$

the right side converges to $\mathbb{E}(D_N\mid\mathcal{I}_T)(x)$ as $n\to\infty$, and this number converges to $0$ as $N\to\infty$.
:::

(sec-pe-examples)=
## Examples

:::{prf:example} Digits and rotations
:label: ex-pointwise-ergodic-theorem

1. Let $b\geq2$ be an integer, and let $T(x)=bx-\lfloor bx\rfloor$ for $x\in[0,1)$. The map $T$ is ergodic for Lebesgue measure on $[0,1)$.
   For every digit $d\in\{0,\dots,b-1\}$ and almost every $x\in[0,1)$, the relative frequency of $d$ among the first $n$ digits of $x$ in
   the base $b$ converges to $\frac1b$ as $n\to\infty$.
1. Let $R(u)=u+\alpha$ be the rotation of $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ by the class $\alpha$ of an irrational number, and let
   $\lambda$ be the Haar measure on $\mathbb{T}$ with $\lambda(\mathbb{T})=1$. If $f\colon\mathbb{T}\to\mathbb{C}$ is continuous, then
   $A_nf(u)\to\int f\,d\lambda$ for every $u\in\mathbb{T}$.
1. For the rotation $R$ and the countable set $A=\{k\alpha:k\in\mathbb{N}\}$ we have $A_n1_A(u)\to\lambda(A)=0$ for almost every
   $u\in\mathbb{T}$, but $A_n1_A(0)=1$ for every $n\geq1$. So the exceptional null set in {prf:ref}`thm-birkhoff-theorem-for-ergodic-maps`
   cannot be omitted.
:::

:::{prf:proof}
(1) The projection $\varphi\colon[0,1)\to\mathbb{T}$ is bijective, it is measurable in both directions ({prf:ref}`thm-circle-topology`(3)),
it takes Lebesgue measure to $\lambda$ ({prf:ref}`prop-integrals-of-periodic-functions`(3)), and $\varphi(T(x))=b\,\varphi(x)$. So $T$ is
ergodic by {prf:ref}`ex-eigenvalues-on-the-circle`(2) and {prf:ref}`prop-factors-of-ergodic-maps`(2). The $n$th digit of $x$ is the integer
part of $b\,T^{n-1}(x)$, and it is equal to $d$ if and only if $T^{n-1}(x)\in[\frac db,\frac{d+1}b)$. The claim is
{prf:ref}`cor-frequency-of-visits` for this interval, whose measure is $\frac1b$.

(2) The rotation $R$ is ergodic by {prf:ref}`ex-eigenvalues-on-the-circle`(1), and so the averages converge to $\int f\,d\lambda$ for almost
every $u$. The function $f$ is uniformly continuous, because $\mathbb{T}$ is compact ({prf:ref}`thm-heine-cantor`(1)), and $R$ preserves the
metric of {prf:ref}`prop-circle-metric`. By {prf:ref}`prop-birkhoff-averages-of-nonexpansive-maps`(2) the set of the points $u$ with
$A_nf(u)\to\int f\,d\lambda$ is closed. Its complement is an open null set, and so it is empty ({prf:ref}`prop-haar-measure-properties`(1)).

(3) A countable set is a null set, because all points have the same measure and $\lambda$ is finite. So the first statement is
{prf:ref}`cor-frequency-of-visits`. All the points $R^k(0)=k\alpha$ belong to $A$.
:::

Item (1) holds for almost every $x$ and all bases at the same time, because the bases are countable in number, and for blocks of digits as
well; compare {prf:ref}`thm-borel-normal-numbers`.

The next example shows that {prf:ref}`prop-averages-of-nonnegative-functions`(2) needs a function of one sign. The space consists of levels
above the interval $[0,1)$, and a point climbs from level to level until it falls back to the interval. A large value of the function is
taken at a high level only, and there it is cancelled by the next value.

:::{prf:example} Convergent averages of a function that is not integrable
:label: ex-convergent-averages-of-a-nonintegrable-function

Let $\lambda$ be Lebesgue measure on $[0,1)$, and let $R\colon[0,1)\to[0,1)$ be ergodic for $\lambda$, such as the map
$u\mapsto2u-\lfloor2u\rfloor$ ({prf:ref}`ex-pointwise-ergodic-theorem`(1) for $b=2$). Let $a_0=1$, and let $a_{2i-1}=a_{2i}=i^{-3/2}$ for
every integer $i\geq1$. Let $X=\{(u,j)\in[0,1)\times\mathbb{N}:u<a_j\}$, and let $T\colon X\to X$ be the map with

$$
T(u,j)=\begin{cases}(u,j+1)&\text{if }u<a_{j+1},\\(R(u),0)&\text{if }u\geq a_{j+1} .\end{cases}
$$

A set $A\subseteq X$ is measurable if the sets $A_j=\{u:(u,j)\in A\}$ are Borel sets for all $j\in\mathbb{N}$, and its measure is
$\mu(A)=\sum_{j\in\mathbb{N}}\lambda(A_j)$. Let $f(u,0)=0$, $f(u,2i-1)=\sqrt i$, and $f(u,2i)=-\sqrt i$ for $i\geq1$. Then $\mu$ is finite,
the map $T$ is ergodic for $\mu$, and $A_nf(x)\to0$ as $n\to\infty$ for every $x\in X$, but $f$ is not integrable.
:::

:::{prf:proof}
We have $\mu(X)=\sum_ja_j=1+2\sum_{i\geq1}i^{-3/2}<\infty$ and $\int|f|\,d\mu=2\sum_{i\geq1}\sqrt i\,i^{-3/2}=2\sum_{i\geq1}\frac1i=\infty$.

The sequence of the numbers $a_j$ is nonincreasing, it converges to $0$, and $a_0=1$. So the interval $(0,1)$ is the disjoint union of the
intervals $[a_{j+1},a_j)$ with $j\in\mathbb{N}$. Let $A\subseteq X$ be measurable. The points $u$ with $(u,j)\in T^{-1}(A)$ form the set
$A_{j+1}\cup\big(R^{-1}(A_0)\cap[a_{j+1},a_j)\big)$. So $T$ is measurable, and

$$
\mu(T^{-1}(A))=\sum_{j\in\mathbb{N}}\lambda(A_{j+1})+\lambda(R^{-1}(A_0))=\sum_{j\in\mathbb{N}}\lambda(A_{j+1})+\lambda(A_0)=\mu(A) .
$$

Let $T^{-1}(A)=A$. Since $(u,j)=T^j(u,0)$ for every $(u,j)\in X$, a point $(u,j)$ of $X$ belongs to $A$ if and only if $u\in A_0$. If
$0<u<1$ and $j$ is the largest index with $u<a_j$, then $T^{j+1}(u,0)=(R(u),0)$, and so $u\in A_0$ if and only if $R(u)\in A_0$. Hence
$R^{-1}(A_0)=A_0$ almost everywhere, and $A_0$ is null or conull for $\lambda$. Then $A$ is null or conull for $\mu$, and $T$ is ergodic by
{prf:ref}`thm-ergodicity-and-invariant-sets`(1).

Let $\psi(u,2i)=\sqrt i$ for $i\geq1$, and let $\psi(u,j)=0$ if $j$ is odd or $0$. Then $f=\psi\circ T-\psi$. Indeed, $T$ takes a point of
the level $2i-1$ to the level $2i$, because $a_{2i}=a_{2i-1}$, and it takes a point of an even level to the next level or to the level $0$.
By {prf:ref}`prop-birkhoff-sums-of-coboundaries`(1) we have $S_nf=\psi\circ T^n-\psi$. The point $T^n(u,j)$ lies at most at the level $j+n$,
and so $0\leq\psi(T^n(u,j))\leq\sqrt{j+n}$. Therefore $|A_nf(u,j)|\leq\frac1n\big(\sqrt{j+n}+\sqrt j\big)\to0$.
:::

% history

Birkhoff proved the ergodic theorem in two notes of 1931, communicated on 27 November and on 1 December, on flows that preserve a volume on
a closed analytic manifold. The first one is about strongly transitive flows, for which every measurable set of complete trajectories has
measure zero or full measure. For almost every trajectory of such a flow the mean time between two crossings of a given surface exists, and
it has the same value for all of them (pp. 650–651 of {cite}`Birkhoff1931Recurrence`). In the second note this hypothesis is dropped. The
mean time exists for almost every trajectory, it is the same in both directions of time, and Birkhoff deduces that for almost every
trajectory the share of the time that it spends in a given measurable set has a limit (pp. 656–660 of {cite}`Birkhoff1931`). For strongly
transitive flows the limit is the ratio of the volume of the set to the volume of the manifold (p. 660 of {cite}`Birkhoff1931`).

The mean ergodic theorem of [](#sec-koopman-operator-mean-ergodic-theorem) was proved before this theorem and published after it. Both notes
refer to von Neumann's results on the convergence in the mean (p. 651 of {cite}`Birkhoff1931Recurrence`), which the second one calls not yet
published (p. 656 of {cite}`Birkhoff1931`). Birkhoff and Koopman wrote in 1932 that von Neumann had told them his theorem on 22 October
1931, together with the question whether the averages converge along almost every trajectory, and that Birkhoff obtained his result shortly
afterwards, by new methods (p. 281 of {cite}`BirkhoffKoopman1932`). Von Neumann gives the same order of the two proofs (footnote 19, p. 591
of {cite}`vonNeumann1932Operatorenmethode`).

In a paper communicated on 4 December 1931 Hopf gave the theorem the form of a statement on the averages of a bounded measurable function
under a one-to-one map that preserves a finite measure (p. 99 of {cite}`Hopf1932TimeAverage`). Khintchine extended it in 1933 to all
integrable functions, for flows that preserve the measure of a set of finite volume and need not be analytic, with a simpler proof. He also
showed that the limit is the mean value of the function if the set is not the union of two invariant parts of positive measure (pp. 485–488
of {cite}`Khintchine1933`). Kolmogorov simplified the proof again in 1937, in the language of stationary sequences of random variables with
finite expectation (pp. 367–368 of {cite}`Kolmogorov1937`).

Infinite measures were treated soon afterwards. Stepanoff proved in 1936, for flows on a manifold that is not the union of two invariant
sets of positive measure, that the share of the time that almost every trajectory spends in a measurable part of a compact set tends to zero
if the invariant measure of the manifold is infinite (p. 241 of {cite}`Stepanoff1936`); this is
{prf:ref}`cor-birkhoff-averages-for-infinite-measures` for flows and indicator functions. In 1939 Yosida and Kakutani proved, with
Kolmogorov's argument, that the averages of an integrable function under a one-to-one map that preserves a finite or infinite measure
converge almost everywhere, and that the limit is integrable (Theorem 1, pp. 165–168 of {cite}`YosidaKakutani1939`). F. Riesz allowed, in
1944, maps that are not one-to-one, to which he was led by Borel's theorem on decimal digits (pp. 223–228 of {cite}`Riesz1944Ergodique`).
Halmos's lectures contain this version, with the remarks that the limit is the mean value for ergodic maps of a space of finite measure and
zero for ergodic maps of a space of infinite measure, and that a nonnegative function is integrable if its averages under an ergodic map of
a space of finite measure converge to finite limits almost everywhere (pp. 18–21 and 31–32 of {cite}`Halmos1956`). They also contain the
convergence in {prf:ref}`cor-frequency-of-visits` (p. 33 of {cite}`Halmos1956`).
{prf:ref}`ex-convergent-averages-of-a-nonintegrable-function` is taken, up to the sign of the function, from these lectures, where the map
$R$ is invertible and the example is credited to Gerstenhaber (pp. 29–30 and 32–33 of {cite}`Halmos1956`).

In 1982 Katznelson and Weiss, adapting an idea of Kamae, gave a short proof for probability measures that does not use a maximal inequality,
and noted that it identifies the limit as a conditional expectation given the invariant sets (pp. 291–293 of {cite}`KatznelsonWeiss1982`).
Wiener derived Birkhoff's theorem in 1939 from the mean ergodic theorem and a maximal inequality, for an invertible map that preserves a
finite measure (Theorems II and IV, pp. 1–3, and pp. 10–16 of {cite}`Wiener1939`). He says that Birkhoff's work of 1931 already contains the
inequality, to which he gives a sharper form (p. 1, and p. 2 with note 1 of {cite}`Wiener1939`). The proof of this page, with a dense set of
functions and a maximal inequality, is outlined for finite measures in the survey of del Junco (pp. 82–84 of {cite}`delJunco2023`). The book
of Eisner, Farkas, Haase, and Nagel carries it out for scalar functions, an arbitrary measure, and positive operators that do not increase
the norms of $L^1(\mu)$ and $L^\infty(\mu)$; the analogue of {prf:ref}`lem-closedness-of-convergence-almost-everywhere` is called Banach's
principle there (Theorem 11.4, p. 212, and Section 11.2, pp. 214–218 of {cite}`EisnerFarkasHaaseNagel2015`). It also deduces Borel's theorem
on decimal digits, which is {prf:ref}`ex-pointwise-ergodic-theorem`(1) for $b=10$ (Theorem 11.15, p. 219 of
{cite}`EisnerFarkasHaaseNagel2015`). The convergence at every point in {prf:ref}`ex-pointwise-ergodic-theorem`(2) belongs to the theorem on
uniform distribution. Riesz reports that several authors proved this theorem about 1910, and that Weyl's proof of it uses trigonometric
polynomials and holds for all Riemann integrable functions (pp. 222–223 of {cite}`Riesz1944Ergodique`).

Eisner and Farkas (p. 171 of {cite}`EisnerFarkas2025`) name a paper of Maker of 1940 {cite:p}`Maker1940` and one of Breiman of 1957
{cite:p}`Breiman1957` as generalisations of Birkhoff's theorem to sequences of functions. Maker considers complex-valued functions $f_{mn}$
on a space of finite measure that have a common integrable bound and converge almost everywhere to a function $f_0$ as $m,n\to\infty$. For a
map $T$ that preserves the measure, the averages $\frac1i\sum_{j=0}^{i-1}f_{m_{ij}n_{ij}}\circ T^j$ converge almost everywhere to the limit
of the averages of $f_0$ if $m_{ij}$ and $n_{ij}$ tend to infinity as $i,j\to\infty$ (Theorem 1, pp. 27–28 of {cite}`Maker1940`). For
$m_{ij}=n_{ij}=j+1$ this contains {prf:ref}`prop-averages-of-a-sequence-of-functions` for complex-valued functions. Breiman's theorem is the
case of an ergodic invertible map $T$ of a probability space: the averages $\frac1n\sum_{k=0}^{n-1}g_k\circ T^k$ converge almost everywhere
to the integral of $g$ if $g_k\to g$ almost everywhere and $\sup_k|g_k|$ is integrable (Theorem 1, p. 810 of {cite}`Breiman1957`).
Kułaga-Przymus and Lemańczyk state {prf:ref}`thm-maker-ergodic-theorem`, with the indices in the reverse order, under Maker's name for
ergodic maps of a probability space and scalar functions with an integrable supremum, and call the ergodicity an extra assumption (Theorem
1.22 and the text before it of {cite}`KulagaPrzymusLemanczyk2023`). For ergodic maps, and under the same hypotheses on the functions,
O'Brien credits {prf:ref}`prop-averages-of-a-sequence-of-functions` to Breiman (Theorem 1.1 of {cite}`OBrien2026`), in a preprint.

% formalisation-note

The formalisation links on this page point to Tau Ceti. The main files are in the directory `TauCeti/Probability/Ergodic` (by the Tau Ceti
contributors). Birkhoff's theorem, for functions with values in a Banach space and finite measures, the case of ergodic maps, and the
frequency of visits are in `PointwiseErgodic.lean`, and Maker's theorem is in `Maker.lean`. The proof of Birkhoff's theorem there follows
the upper and lower limits of the averages of a real function, with the maximal inequality on invariant sets, and passes to functions with
values in a Banach space at the end. Convergence almost everywhere for infinite measures, the averages of nonnegative functions that are not
integrable, and {prf:ref}`prop-averages-of-a-sequence-of-functions` are not among these results. The uniform convergence of the averages of
a continuous real function under a rotation of the circle, as in {prf:ref}`ex-pointwise-ergodic-theorem`(2), follows from
`TauCeti/Dynamics/Ergodic/RotationUniquelyErgodic.lean` and `TauCeti/Dynamics/Ergodic/UniquelyErgodic.lean` (by the Tau Ceti contributors).
