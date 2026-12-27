(sec-signed-and-complex-measures)=
# Signed and complex measures

A signed measure is a countably additive function on a $\sigma$-algebra that may take negative values, and a complex measure is one with
complex values. A distribution of positive and negative electric charge is described by a signed measure, just as a distribution of mass
is described by a measure. This page shows that the underlying space splits into a part on which a given signed measure is positive and a
part on which it is negative, and that every signed measure is therefore the difference of two finite measures. It defines the variation
of a complex measure, which plays the role of the absolute value, and it shows that the complex measures on a space form a Banach space.

This page contains, as its main results, the Hahn decomposition of a space ({prf:ref}`thm-hahn-decomposition`), the Jordan
decomposition of a signed measure ({prf:ref}`thm-jordan-decomposition-signed-measure`), and the completeness of the space of complex
measures ({prf:ref}`thm-space-of-complex-measures`).

It also contains the definition of signed and complex measures ({prf:ref}`def-signed-measure`); the comparison of two finite
measures ({prf:ref}`cor-comparison-of-measures`); mutually singular measures ({prf:ref}`def-mutually-singular-measures` and
{prf:ref}`prop-mutually-singular-measures`); the Jordan decomposition of the difference of two finite measures
({prf:ref}`prop-difference-of-measures`); the variation of a complex measure ({prf:ref}`def-variation-of-complex-measure` and
{prf:ref}`prop-variation-of-complex-measures`); and complex measures that are given by a density
({prf:ref}`prop-complex-densities`).

**Conventions.** Measures are as on [](#sec-measures-and-extension): their values lie in $[0,\infty]$. The values of signed
and complex measures are finite numbers. For measures $\mu$ and $\nu$ on the same space, $\mu\leq\nu$ means that $\mu(A)\leq\nu(A)$ for
every measurable set $A$. Partitions of a measurable set are partitions into measurable sets. Integrals with respect to a measure are as
on [](#sec-lebesgue-integral) and [](#sec-integrable-functions).

(sec-scm-hahn)=
## Signed measures and the Hahn decomposition

:::{prf:definition} Signed and complex measures
:label: def-signed-measure

Let $X$ be a measurable space. A *complex measure* on $X$ is a function $\mu$ from the set of the measurable subsets of $X$ to
$\mathbb{C}$ such that

$$
\mu\Big(\bigcup_{n=1}^{\infty}A_n\Big)=\sum_{n=1}^{\infty}\mu(A_n)
$$

for every sequence $(A_n)$ of disjoint measurable sets. A *signed measure* is a complex measure whose values are real.
:::

If all the sets $A_n$ are empty, then the series converges, and so $\mu(\varnothing)=0$. Hence a complex measure is finitely additive. The
series in the definition converges absolutely, since its sum does not depend on the order of the sets. The finite measures on $X$ are the
signed measures whose values are nonnegative. A function $\mu$ is a complex measure if and only if its real part and its imaginary part
are signed measures. Sums and scalar multiples of complex measures are complex measures.

:::{prf:definition} Positive and negative sets
:label: def-positive-and-negative-sets

Let $\mu$ be a signed measure on a measurable space $X$. A measurable set $A\subseteq X$ is *positive* for $\mu$ if $\mu(B)\geq0$ for
every measurable set $B\subseteq A$, and it is *negative* for $\mu$ if $\mu(B)\leq0$ for every measurable set $B\subseteq A$. A
*Hahn decomposition* of $X$ for $\mu$ is a pair $(P,N)$ of disjoint measurable sets with $X=P\cup N$, where $P$ is positive and $N$
is negative for $\mu$.
:::

:::{prf:lemma} Negative subsets
:label: lem-negative-subsets

Let $\mu$ be a signed measure on a measurable space $X$, and let $A\subseteq X$ be a measurable set with $\mu(A)<0$. Then there is a set
$B\subseteq A$ that is negative for $\mu$ and satisfies $\mu(B)\leq\mu(A)$.
:::

:::{prf:proof}
We choose disjoint measurable sets $A_1,A_2,\dots\subseteq A$ one after the other. If $A_1,\dots,A_{n-1}$ are chosen, let
$\delta_n\in[0,\infty]$ be the supremum of $\mu(E)$ over the measurable sets $E\subseteq A\setminus(A_1\cup\dots\cup A_{n-1})$, and choose
for $A_n$ such a set $E$ with $\mu(E)\geq\min(\frac12\delta_n,1)$. Let $B=A\setminus\bigcup_nA_n$. The series $\sum_n\mu(A_n)$ converges,
and its terms are nonnegative. Hence $\mu(B)=\mu(A)-\sum_n\mu(A_n)\leq\mu(A)$. Moreover $\mu(A_n)\to0$, and so $\delta_n\to0$. Every
measurable set $E\subseteq B$ satisfies $\mu(E)\leq\delta_n$ for every $n$, and therefore $\mu(E)\leq0$.
:::

:::{prf:theorem} Hahn decomposition theorem
:label: thm-hahn-decomposition

Let $\mu$ be a signed measure on a measurable space $X$.

1. There is a Hahn decomposition $(P,N)$ of $X$ for $\mu$.
1. If $(P,N)$ and $(P',N')$ are Hahn decompositions of $X$ for $\mu$, then $\mu(A)=0$ for every measurable set $A$ that is contained in
   the symmetric difference of $P$ and $P'$. In particular $\mu(A\cap P)=\mu(A\cap P')$ and $\mu(A\cap N)=\mu(A\cap N')$ for every
   measurable set $A$.
:::

:::{prf:proof}
(1) The union $N$ of a sequence $(N_n)$ of negative sets is negative, since every measurable set $E\subseteq N$ is the disjoint union of
the sets $E\cap N_n\setminus(N_1\cup\dots\cup N_{n-1})$, whose values are at most $0$. Let $L\in[-\infty,0]$ be the infimum of the values
of $\mu$ at the negative sets, and let $(N_n)$ be a sequence of negative sets with $\mu(N_n)\to L$. For their union $N$ we have
$\mu(N)=\mu(N_n)+\mu(N\setminus N_n)\leq\mu(N_n)$ for every $n$. Hence $\mu(N)=L$, and in particular $L$ is finite. Let $P=X\setminus N$.
If $P$ is not positive, then there is a measurable set $A\subseteq P$ with $\mu(A)<0$. By {prf:ref}`lem-negative-subsets` there is a
negative set $B\subseteq A$ with $\mu(B)<0$. Then $N\cup B$ is negative and $\mu(N\cup B)=L+\mu(B)<L$. This contradicts the choice of $L$.

(2) The symmetric difference is the union of the disjoint sets $P\cap N'$ and $P'\cap N$. Both of them are positive and negative, and so
$\mu$ is $0$ at each of their measurable subsets. It follows that $\mu(A\cap P)=\mu(A\cap P\cap P')=\mu(A\cap P')$. The last claim follows
since $\mu(A\cap N)=\mu(A)-\mu(A\cap P)$.
:::

:::{prf:corollary} Comparison of two measures
:label: cor-comparison-of-measures

Let $X$ be a measurable space.

1. If $\mu$ and $\nu$ are finite measures on $X$, then there is a measurable set $H\subseteq X$ such that $\nu(A)\leq\mu(A)$ for every
   measurable set $A\subseteq H$ and $\mu(A)\leq\nu(A)$ for every measurable set $A\subseteq X\setminus H$.
1. If $\mu$ is a measure on $X$ and $f\colon X\to[0,\infty]$ is measurable, then $(f\mu)(A)\leq\mu(A)$ for every measurable set
   $A\subseteq\{f\leq1\}$ and $\mu(A)\leq(f\mu)(A)$ for every measurable set $A\subseteq\{f>1\}$.
:::

:::{prf:proof}
(1) Let $(H,X\setminus H)$ be a Hahn decomposition for the signed measure $\mu-\nu$. (2) If $f\leq1$ on $A$, then
$\int_Af\,d\mu\leq\int_A1\,d\mu=\mu(A)$, and if $f>1$ on $A$, then the opposite inequality holds.
:::

(sec-scm-jordan)=
## Singular measures and the Jordan decomposition

:::{prf:definition} Mutually singular measures
:label: def-mutually-singular-measures

Let $\mu$ and $\nu$ be measures on a measurable space $X$. They are *mutually singular*, written $\mu\perp\nu$, if there is a
measurable set $N\subseteq X$ with $\mu(N)=0$ and $\nu(X\setminus N)=0$.
:::

:::{prf:proposition} Properties of mutually singular measures
:label: prop-mutually-singular-measures

Let $\mu$, $\nu$, $\mu'$, and $\nu'$ be measures on a measurable space $X$.

1. If $\mu\perp\nu$, then $\nu\perp\mu$. If also $\mu'\ll\mu$ and $\nu'\ll\nu$, then $\mu'\perp\nu'$.
1. If $(\mu_i)_{i\in I}$ is a countable family of measures on $X$, then $\sum_i\mu_i\perp\nu$ if and only if $\mu_i\perp\nu$ for every
   $i\in I$.
1. If $\mu\ll\nu$ and $\mu\perp\nu$, then $\mu=0$. If $\mu\ll\nu+\nu'$ and $\mu\perp\nu'$, then $\mu\ll\nu$.
1. $\mu\perp\nu$ if and only if the greatest lower bound $\mu\wedge\nu$ in the lattice of measures is $0$.
:::

:::{prf:proof}
(1) If $N$ is as in the definition for $\mu$ and $\nu$, then $X\setminus N$ is such a set for $\nu$ and $\mu$, and $N$ is such a set for
$\mu'$ and $\nu'$.

(2) Suppose that $\mu_i(N_i)=0$ and $\nu(X\setminus N_i)=0$ for every $i$. The set $N=\bigcap_iN_i$ satisfies $\mu_i(N)=0$ for every $i$,
and $\nu(X\setminus N)=0$ since $I$ is countable. The converse follows from (1).

(3) Let $\mu(N)=0$ and $\nu'(X\setminus N)=0$, and let $A$ be a null set of $\nu$. Then $A\setminus N$ is a null set of $\nu+\nu'$, and so
$\mu(A)\leq\mu(A\setminus N)+\mu(N)=0$. This is the second claim. The first claim is the second one with $0$ and $\nu$ in place of $\nu$
and $\nu'$, since $\mu\ll0$ means that $\mu=0$.

(4) By {prf:ref}`thm-lattice-of-measures`(2) the number $(\mu\wedge\nu)(X)$ is the infimum of $\mu(B)+\nu(X\setminus B)$ over the
measurable sets $B$. If $\mu\perp\nu$, then it is $0$. Conversely suppose that it is $0$. For every $n\geq1$ let $B_n$ be a measurable set
with $\mu(B_n)+\nu(X\setminus B_n)\leq2^{-n}$, and let $N=\bigcap_n\bigcup_{k\geq n}B_k$. Then $\mu(N)\leq\sum_{k\geq n}2^{-k}=2^{-n+1}$
for every $n$, and so $\mu(N)=0$. The set $X\setminus N$ is the union of the sets $\bigcap_{k\geq n}(X\setminus B_k)$, which are null sets
of $\nu$. Hence $\nu(X\setminus N)=0$.
:::

:::{prf:theorem} Jordan decomposition theorem
:label: thm-jordan-decomposition-signed-measure

Let $\mu$ be a signed measure on a measurable space $X$. There is exactly one pair $(\mu^+,\mu^-)$ of finite measures on $X$ with

$$
\mu=\mu^+-\mu^-\qquad\text{and}\qquad\mu^+\perp\mu^-.
$$

If $(P,N)$ is a Hahn decomposition of $X$ for $\mu$, then $\mu^+(A)=\mu(A\cap P)$ and $\mu^-(A)=-\mu(A\cap N)$ for every measurable set
$A$.
:::

:::{prf:proof}
Let $(P,N)$ be a Hahn decomposition for $\mu$. The formulas in the statement define finite measures $\mu^+$ and $\mu^-$ with
$\mu=\mu^+-\mu^-$, and $\mu^+(N)=0=\mu^-(P)$. For uniqueness let $\mu=\lambda-\rho$ for finite measures $\lambda$ and $\rho$ with
$\lambda(N')=0$ and $\rho(X\setminus N')=0$ for a measurable set $N'$. Put $P'=X\setminus N'$. Then $\mu(A)=\lambda(A)\geq0$ for
$A\subseteq P'$ and $\mu(A)=-\rho(A)\leq0$ for $A\subseteq N'$. So $(P',N')$ is a Hahn decomposition. By
{prf:ref}`thm-hahn-decomposition`(2) we have $\lambda(A)=\lambda(A\cap P')=\mu(A\cap P')=\mu(A\cap P)=\mu^+(A)$ for every measurable
set $A$, and so $\rho=\lambda-\mu=\mu^-$.
:::

The measures $\mu^+$ and $\mu^-$ are the *positive part* and the *negative part* of $\mu$, and $\mu=\mu^+-\mu^-$ is the
*Jordan decomposition* of $\mu$.

:::{prf:proposition} Properties of the positive and the negative part
:label: prop-positive-and-negative-part

Let $\mu$ be a signed measure on a measurable space $X$, and let $A\subseteq X$ be measurable.

1. $\mu^+(A)=\sup\{\mu(B):B\subseteq A\text{ measurable}\}$ and $\mu^-(A)=\sup\{-\mu(B):B\subseteq A\text{ measurable}\}$.
1. If $\mu=\lambda-\rho$ for finite measures $\lambda$ and $\rho$, then $\mu^+\leq\lambda$ and $\mu^-\leq\rho$.
1. $(-\mu)^+=\mu^-$ and $(-\mu)^-=\mu^+$, and $(c\mu)^+=c\mu^+$ and $(c\mu)^-=c\mu^-$ for every number $c\geq0$.
:::

:::{prf:proof}
Claim (3) follows from the uniqueness of the Jordan decomposition. (1) For $B\subseteq A$ we have $\mu(B)\leq\mu^+(B)\leq\mu^+(A)$, and
there is equality for $B=A\cap P$ if $(P,N)$ is a Hahn decomposition for $\mu$. The formula for $\mu^-$ is the formula for $(-\mu)^+$. (2)
For $B\subseteq A$ we have $\mu(B)\leq\lambda(B)\leq\lambda(A)$, and so $\mu^+(A)\leq\lambda(A)$ by (1). Then
$\mu^-=\mu^+-\mu\leq\lambda-\mu=\rho$.
:::

:::{prf:proposition} Jordan decomposition of a difference
:label: prop-difference-of-measures

Let $\mu$ and $\nu$ be finite measures on a measurable space $X$, and let $\mu\wedge\nu$ and $\mu\vee\nu$ be their greatest lower bound
and their least upper bound in the lattice of measures.

1. $(\mu-\nu)^+$ is the least measure $\lambda$ on $X$ with $\mu\leq\lambda+\nu$, and $(\mu-\nu)^-$ is the least measure $\lambda$ on
   $X$ with $\nu\leq\lambda+\mu$. In particular, if $\nu\leq\mu$, then $(\mu-\nu)^+=\mu-\nu$ and $(\mu-\nu)^-=0$.
1. $(\mu-\nu)^+=\mu-\mu\wedge\nu=\mu\vee\nu-\nu$ and $(\mu-\nu)^-=\nu-\mu\wedge\nu=\mu\vee\nu-\mu$. In particular
   $\mu\wedge\nu+\mu\vee\nu=\mu+\nu$.
:::

:::{prf:proof}
(1) Since $\mu=(\mu-\nu)^++\nu-(\mu-\nu)^-$, we have $\mu\leq(\mu-\nu)^++\nu$. If $\mu\leq\lambda+\nu$ for a measure $\lambda$, then
$\mu(B)-\nu(B)\leq\lambda(B)\leq\lambda(A)$ for $B\subseteq A$, and so $(\mu-\nu)^+\leq\lambda$ by
{prf:ref}`prop-positive-and-negative-part`(1). The second claim follows from the first, since $(\mu-\nu)^-=(\nu-\mu)^+$. If
$\nu\leq\mu$, then $0$ is a measure $\lambda$ with $\nu\leq\lambda+\mu$, and so $(\mu-\nu)^-=0$.

(2) Let $(P,N)$ be a Hahn decomposition for $\mu-\nu$. The set function $\sigma=\mu-(\mu-\nu)^+=\nu-(\mu-\nu)^-$ satisfies
$\sigma(A)=\mu(A\cap N)+\nu(A\cap P)$. So $\sigma$ is a measure with $\sigma\leq\mu$ and $\sigma\leq\nu$, and
$(\mu\wedge\nu)(A)\leq\sigma(A)$ by the formula in {prf:ref}`thm-lattice-of-measures`(2). Hence $\sigma=\mu\wedge\nu$. In the same way
the measure $\tau=\nu+(\mu-\nu)^+=\mu+(\mu-\nu)^-$ satisfies $\tau(A)=\mu(A\cap P)+\nu(A\cap N)\leq(\mu\vee\nu)(A)$, $\mu\leq\tau$, and
$\nu\leq\tau$. Hence $\tau=\mu\vee\nu$. The last claim follows by addition.
:::

(sec-scm-variation)=
## The variation of a complex measure

:::{prf:definition} Variation of a complex measure
:label: def-variation-of-complex-measure

Let $\mu$ be a complex measure on a measurable space $X$. The *variation* of $\mu$ is the function $|\mu|$ with

$$
|\mu|(A)=\sup\big\{|\mu(A_1)|+\cdots+|\mu(A_n)|\big\}
$$

for measurable sets $A\subseteq X$, where the supremum is taken over all $n$ and all partitions of $A$ into measurable sets
$A_1,\dots,A_n$. The number $\|\mu\|=|\mu|(X)$ is the *total variation* of $\mu$.
:::

:::{prf:proposition} Properties of the variation
:label: prop-variation-of-complex-measures

Let $\mu$ and $\nu$ be complex measures on a measurable space $X$.

1. The variation $|\mu|$ is a finite measure, and it is the least measure $\rho$ on $X$ with $|\mu(A)|\leq\rho(A)$ for every measurable
   set $A$.
1. If $\mu$ is a signed measure, then $|\mu|=\mu^++\mu^-$.
1. $|c\mu|=|c||\mu|$ for every $c\in\mathbb{C}$, and $|\mu+\nu|\leq|\mu|+|\nu|$. If $\mu_1$ and $\mu_2$ are the real and the imaginary
   part of $\mu$, then $|\mu_1|\leq|\mu|$, $|\mu_2|\leq|\mu|$, and $|\mu|\leq|\mu_1|+|\mu_2|$.
1. A measurable set $A$ is a null set of $|\mu|$ if and only if $\mu(B)=0$ for every measurable set $B\subseteq A$.
1. If $|\mu|\perp|\nu|$, then $|\mu+\nu|=|\mu|+|\nu|$.
:::

:::{prf:proof}
(1) We have $|\mu(A)|\leq|\mu|(A)$ by definition. If $\rho$ is a measure with $|\mu(B)|\leq\rho(B)$ for every $B$, then
$\sum_j|\mu(A_j)|\leq\sum_j\rho(A_j)=\rho(A)$ for every finite partition of $A$, and so $|\mu|\leq\rho$. There is a finite measure $\rho$
with this property, namely the sum of the positive and the negative parts of the real and the imaginary part of $\mu$. It remains to see
that $|\mu|$ is a measure. Let $A$ and $A'$ be disjoint. A finite partition of $A$ and one of $A'$ form together a finite partition of
$A\cup A'$, and so $|\mu|(A)+|\mu|(A')\leq|\mu|(A\cup A')$. If $B_1,\dots,B_n$ is a partition of $A\cup A'$, then

$$
\sum_j|\mu(B_j)|\leq\sum_j|\mu(B_j\cap A)|+\sum_j|\mu(B_j\cap A')|\leq|\mu|(A)+|\mu|(A').
$$

Hence $|\mu|$ is finitely additive. If $A$ is the union of a disjoint sequence $(A_n)$, then
$|\mu|(A)-\sum_{k\leq n}|\mu|(A_k)=|\mu|\big(\bigcup_{k>n}A_k\big)\leq\rho\big(\bigcup_{k>n}A_k\big)$, which tends to $0$ as $n\to\infty$,
since $\rho$ is a finite measure.

(2) Since $|\mu(A)|\leq\mu^+(A)+\mu^-(A)$, we have $|\mu|\leq\mu^++\mu^-$ by (1). For a Hahn decomposition $(P,N)$ we have
$\mu^+(A)+\mu^-(A)=|\mu(A\cap P)|+|\mu(A\cap N)|\leq|\mu|(A)$.

(3) The first claim is clear. The others follow from (1), since $|\mu+\nu|$, $|\mu_1|$, $|\mu_2|$, and $|\mu|$ are the least measures that
bound the respective absolute values.

(4) This is clear from the definition of $|\mu|(A)$.

(5) Let $N$ be a measurable set with $|\mu|(N)=0$ and $|\nu|(X\setminus N)=0$. By (4) the measures $\mu+\nu$ and $\nu$ agree at the
measurable subsets of $N$, and $\mu+\nu$ and $\mu$ agree at the measurable subsets of $X\setminus N$. Hence
$|\mu+\nu|(A)=|\nu|(A\cap N)+|\mu|(A\setminus N)=|\nu|(A)+|\mu|(A)$.
:::

:::{prf:theorem} The Banach space of complex measures
:label: thm-space-of-complex-measures

Let $X$ be a measurable space. The complex measures on $X$ form a complex Banach space with the norm $\|\mu\|=|\mu|(X)$, and the signed
measures on $X$ form a real Banach space with this norm. Every complex measure $\mu$ satisfies

$$
\sup_A|\mu(A)|\leq\|\mu\|\leq4\sup_A|\mu(A)|,
$$

where $A$ ranges over the measurable subsets of $X$, and the constant $4$ may be replaced by $2$ if $\mu$ is a signed measure. In
particular, a sequence $(\mu_n)$ converges to $\mu$ in norm if and only if $\mu_n(A)\to\mu(A)$ uniformly in $A$.
:::

:::{prf:proof}
The axioms of a norm follow from {prf:ref}`prop-variation-of-complex-measures`. The first inequality is clear. If $\mu$ is a signed
measure with a Hahn decomposition $(P,N)$, then $\|\mu\|=\mu(P)-\mu(N)\leq2\sup_A|\mu(A)|$. If $\mu$ is a complex measure with real part
$\mu_1$ and imaginary part $\mu_2$, then $\|\mu\|\leq\|\mu_1\|+\|\mu_2\|\leq4\sup_A|\mu(A)|$.

Let $(\mu_n)$ be a Cauchy sequence for the norm. Then $(\mu_n(A))$ is a Cauchy sequence, uniformly in $A$. So it has a limit $\mu(A)$, and
$s_n=\sup_A|\mu(A)-\mu_n(A)|$ tends to $0$. The function $\mu$ is finitely additive. Let $A$ be the union of a disjoint sequence $(A_k)$.
Then

$$
\Big|\mu(A)-\sum_{k\leq m}\mu(A_k)\Big|=\Big|\mu\Big(\bigcup_{k>m}A_k\Big)\Big|\leq s_n+\Big|\mu_n\Big(\bigcup_{k>m}A_k\Big)\Big|
$$

for all $m$ and $n$. For a fixed $n$ the last term tends to $0$ as $m\to\infty$, since $\mu_n$ is countably additive. Hence $\mu$ is a
complex measure, and $\|\mu-\mu_n\|\leq4s_n\to0$. If every $\mu_n$ is real, then so is $\mu$.
:::

:::{prf:definition} Complex measure with a density
:label: def-complex-measure-with-density

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $f\colon X\to\mathbb{C}$ be integrable. The complex measure $f\mu$ on $X$ is defined
by

$$
(f\mu)(A)=\int_Af\,d\mu\qquad(A\in\mathcal{A}).
$$
:::

It is countably additive by {prf:ref}`cor-integration-of-series`. If the values of $f$ are nonnegative, then it is the measure of
{prf:ref}`def-measure-with-density`.

:::{prf:proposition} Complex measures with a density
:label: prop-complex-densities

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $f,g\colon X\to\mathbb{C}$ be integrable.

1. If $f$ is real, then $(\{f\geq0\},\{f<0\})$ is a Hahn decomposition for $f\mu$, and $(f\mu)^+=f^+\mu$ and $(f\mu)^-=f^-\mu$.
1. $|f\mu|=|f|\mu$, and so $\|f\mu\|=\int|f|\,d\mu$.
1. $f\mu=g\mu$ if and only if $f=g$ almost everywhere.
:::

:::{prf:proof}
(1) If $A\subseteq\{f\geq0\}$, then $\int_Af\,d\mu\geq0$, and if $A\subseteq\{f<0\}$, then $\int_Af\,d\mu\leq0$. The formulas follow from
{prf:ref}`thm-jordan-decomposition-signed-measure`.

(2) Since $|\int_Af\,d\mu|\leq\int_A|f|\,d\mu$, we have $|f\mu|\leq|f|\mu$ by {prf:ref}`prop-variation-of-complex-measures`(1).
Conversely, for real $\theta$ let $f_{\theta}$ be the real part of $e^{-i\theta}f$. By (1) and
{prf:ref}`prop-variation-of-complex-measures` the measure $|f_{\theta}|\mu=|f_{\theta}\mu|$ is at most $|e^{-i\theta}f\mu|=|f\mu|$.
Let $(\theta_k)$ be an enumeration of the rational numbers, and let $h_n=\max_{k\leq n}|f_{\theta_k}|$. Every measurable set $A$ has a
partition into measurable sets $A_1,\dots,A_n$ with $h_n=|f_{\theta_k}|$ on $A_k$, and so
$\int_Ah_n\,d\mu=\sum_k\int_{A_k}|f_{\theta_k}|\,d\mu\leq\sum_k|f\mu|(A_k)=|f\mu|(A)$. The functions $h_n$ increase to $|f|$. By the
monotone convergence theorem $\int_A|f|\,d\mu\leq|f\mu|(A)$.

(3) If $f\mu=g\mu$, then $\int|f-g|\,d\mu=\|(f-g)\mu\|=0$, and so $f=g$ almost everywhere. The converse is clear.
:::

:::{prf:example} Total variation and the greatest value
:label: ex-total-variation

1. Let $x$ and $y$ be two points of $X$ that are separated by a measurable set. The signed measure $\mu=\delta_x-\delta_y$ satisfies
   $\|\mu\|=2$ and $\sup_A|\mu(A)|=1$. So the constant $2$ for signed measures in {prf:ref}`thm-space-of-complex-measures` is the best
   one.
1. Let $\lambda$ be Lebesgue measure on $X=[0,2\pi]$, and let $\mu=f\lambda$ for $f(t)=e^{it}$. Then $\|\mu\|=2\pi$. For every
   measurable set $A$ there is a number $\theta$ with $|\mu(A)|=e^{-i\theta}\mu(A)=\int_A\cos(t-\theta)\,dt$. This is at most the integral
   of the positive part of $\cos(t-\theta)$ over $X$, which is $2$, and there is equality for $A=\{t\in X:\cos t\geq0\}$. Hence
   $\|\mu\|=\pi\sup_A|\mu(A)|$, and a constant that is valid for all complex measures is at least $\pi$.
:::

% history

Jordan proved in 1881 that every function of bounded variation on an interval is the difference of two nondecreasing functions
(p. 229 of {cite}`Jordan1881`); this is {prf:ref}`thm-jordan-decomposition-of-functions`. Lebesgue defined in 1910 the positive, the
negative, and the total variation of the indefinite integral of an integrable function $f$, by means of the partitions of a set into
countably many measurable sets, and he proved that they are the indefinite integrals of $f^+$, $f^-$, and $|f|$ (no. 19,
pp. 381–383 of {cite}`Lebesgue1910`). This is {prf:ref}`prop-complex-densities` for real functions and Lebesgue measure. The Hahn
decomposition is due to Hahn (Historical Notes, p. 854 of {cite}`Kallenberg2021`). His book of 1921 treats countably additive functions on an
arbitrary $\sigma$-algebra, which may also take one of the values $\infty$ and $-\infty$. He proves that such a function has a greatest
and a least value on the measurable subsets of a given set, and he divides the set into a positive and a negative part
(pp. 402–405 of {cite}`Hahn1921a`). The functions $\mu^+$, $\mu^-$, and $|\mu|$ are defined there by suprema over partitions, and they are
shown to be countably additive with $|\mu|=\mu^++\mu^-$ (pp. 403–406 of {cite}`Hahn1921a`).

The text follows Cohn (Sections 4.1–4.3 of {cite}`Cohn2013`), whose signed measures may also take one of the values $\infty$ and $-\infty$,
with Billingsley (Section 32 of {cite}`Billingsley1995`), Fremlin (Section 231 of {cite}`Fremlin2003`), and Kallenberg
(Chapter 2 of {cite}`Kallenberg2021`). The complex measures of a regular kind on a compact space are the bounded functionals on its continuous
functions, by {prf:ref}`thm-riesz-representation`.

% formalisation-note

The formalisation links on this page point to Mathlib, where signed and complex measures are vector measures with values in $\mathbb{R}$
and in $\mathbb{C}$. The Hahn decomposition is in `Mathlib/MeasureTheory/VectorMeasure/Decomposition/Hahn.lean` and the Jordan
decomposition in `Mathlib/MeasureTheory/VectorMeasure/Decomposition/Jordan.lean` (both by Kexing Ying). Mutually singular
measures are in `Mathlib/MeasureTheory/Measure/MutuallySingular.lean` (by Kexing Ying and Yury Kudryashov), and the variation is
in the files `Defs.lean`, `Basic.lean`, and `SignedMeasure.lean` of the folder
`Mathlib/MeasureTheory/VectorMeasure/Variation` (all by Oliver Butterley and Yoh Tanimoto).
