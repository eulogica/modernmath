(sec-integrable-functions)=
# Integrable functions

A measurable function with real or complex values is integrable if its absolute value has a finite integral. The integral of such a
function is obtained from the integrals of the positive and negative parts of its real and imaginary parts, and it is linear. The most
important fact about it is a theorem on limits: if a sequence of functions converges almost everywhere and is dominated by one integrable
function, then the integral of the limit is the limit of the integrals. This page proves the theorem and uses it to integrate series term
by term, and to show that an integral that depends on a parameter is continuous or differentiable in the parameter.

This page contains, as its main results, the dominated convergence theorem ({prf:ref}`thm-dominated-convergence`) and the theorems on
continuity and differentiation under the integral sign ({prf:ref}`thm-integrals-with-parameter`).

It also contains the definition of integrable functions and of their integrals ({prf:ref}`def-integrable-function`); the rules for
the integral, and the fact that an integrable function is determined almost everywhere by its integrals over sets
({prf:ref}`prop-rules-for-integrable-functions`); the integration of series and over unions of sets
({prf:ref}`cor-integration-of-series`); monotone sequences of integrable functions
({prf:ref}`prop-monotone-sequences-of-integrable-functions`); the measures of limits of sets
({prf:ref}`cor-measures-of-limits-of-sets`); images and sums of measures ({prf:ref}`prop-integrable-for-derived-measures`);
mean values ({prf:ref}`def-mean-value` and {prf:ref}`prop-mean-values`); and sequences of sets whose measures are bounded
below ({prf:ref}`prop-intersectivity`).

**Conventions.** The conventions are those of [](#sec-lebesgue-integral). The letter $\mathbb{K}$ stands for $\mathbb{R}$ or
$\mathbb{C}$. For a function $f$ with values in $\mathbb{R}$ we write $f^+=\max(f,0)$ and $f^-=\max(-f,0)$, so that $f=f^+-f^-$ and
$|f|=f^++f^-$. Integrals of functions with values in a Banach space are treated on [](#sec-bochner-integral).

(sec-if-integral)=
## The integral of an integrable function

:::{prf:definition} Integrable functions
:label: def-integrable-function

Let $(X,\mathcal{A},\mu)$ be a measure space.

1. A measurable function $f\colon X\to\mathbb{K}$ is *integrable* if $\int|f|\,d\mu<\infty$. The *integral* of an integrable
   function $f$ is

   $$
   \int f\,d\mu=\int f^+\,d\mu-\int f^-\,d\mu
   $$

   if $f$ has real values, and $\int f\,d\mu=\int\operatorname{Re}f\,d\mu+i\int\operatorname{Im}f\,d\mu$ if $f$ has complex values.
1. A function $f$ with values in $\mathbb{K}$ or in $[-\infty,\infty]$ that is defined at almost every point of $X$ is
   *integrable* if it is equal almost everywhere to an integrable function $g\colon X\to\mathbb{K}$, and then
   $\int f\,d\mu=\int g\,d\mu$. By {prf:ref}`prop-integral-of-nonnegative-functions`(3) this number does not depend on the choice of
   $g$.
1. The function $f$ is integrable on a measurable set $A\subseteq X$ if $1_Af$ is integrable, and $\int_Af\,d\mu=\int1_Af\,d\mu$.
:::

The numbers in (1) are finite, because $f^+$, $f^-$, $|\operatorname{Re}f|$, and $|\operatorname{Im}f|$ are at most $|f|$. For a function
with values in $[0,\infty)$ the integral is the one of {prf:ref}`def-lebesgue-integral`. A measurable function
$f\colon X\to[0,\infty]$ is integrable in the sense of (2) if and only if $\int f\,d\mu<\infty$, since it is then finite almost everywhere
by {prf:ref}`prop-markov-inequality`.

:::{prf:proposition} Rules for the integral of integrable functions
:label: prop-rules-for-integrable-functions

Let $f$ and $g$ be integrable functions $X\to\mathbb{K}$ on a measure space $(X,\mathcal{A},\mu)$, and let $a,b\in\mathbb{K}$.

1. $af+bg$ is integrable, and $\int(af+bg)\,d\mu=a\int f\,d\mu+b\int g\,d\mu$.
1. $\big|\int f\,d\mu\big|\leq\int|f|\,d\mu$.
1. If $f$ and $g$ have real values and $f\leq g$ almost everywhere, then $\int f\,d\mu\leq\int g\,d\mu$, with equality if and only if
   $f=g$ almost everywhere.
1. A measurable function $h\colon X\to\mathbb{K}$ is integrable if there is an integrable function $k\colon X\to[0,\infty)$ with
   $|h|\leq k$ almost everywhere. In particular the product of $f$ with a bounded measurable function is integrable, and if
   $\mu(X)<\infty$, then every bounded measurable function is integrable.
1. If $\int_Af\,d\mu=\int_Ag\,d\mu$ for every measurable set $A$ with $\mu(A)<\infty$, then $f=g$ almost everywhere.
:::

:::{prf:proof}
(4) This follows from {prf:ref}`prop-integral-of-nonnegative-functions`(3).

(1) Since $|af+bg|\leq|a||f|+|b||g|$, the function $af+bg$ is integrable by (4). First let all the values and numbers be real. For $h=f+g$
we have $h^++f^-+g^-=h^-+f^++g^+$. We integrate both sides by {prf:ref}`prop-integral-of-nonnegative-functions`(1). All the
integrals are finite, and rearranging gives $\int h\,d\mu=\int f\,d\mu+\int g\,d\mu$. For $a\geq0$ we have $(af)^{\pm}=af^{\pm}$, and
$(-f)^+=f^-$ and $(-f)^-=f^+$. So $\int af\,d\mu=a\int f\,d\mu$ for every real $a$. In the complex case the additivity follows from that
for the real and imaginary parts, and so does the rule for real $a$. The rule for $a=i$ holds since
$\int if\,d\mu=\int(-\operatorname{Im}f+i\operatorname{Re}f)\,d\mu=i\int f\,d\mu$, and the two rules give the one for general $a$.

(3) We have $g-f=|g-f|$ almost everywhere, and so $\int g\,d\mu-\int f\,d\mu=\int|g-f|\,d\mu\geq0$. By
{prf:ref}`prop-markov-inequality`(2) the last integral is $0$ if and only if $f=g$ almost everywhere.

(2) Choose $c\in\mathbb{K}$ with $|c|=1$ and $c\int f\,d\mu=\big|\int f\,d\mu\big|$. Then this number is
$\int cf\,d\mu=\int\operatorname{Re}(cf)\,d\mu$, since it is real, and by (3) it is at most $\int|f|\,d\mu$.

(5) We may assume that $g=0$, and that $f$ is real, since $\int_A\operatorname{Re}f\,d\mu=\operatorname{Re}\int_Af\,d\mu$ and similarly
for the imaginary part. For $n\geq1$ the set $A_n=\{f\geq1/n\}$ has finite measure by {prf:ref}`prop-markov-inequality`(1), applied
to $|f|$. So $0=\int_{A_n}f\,d\mu\geq\frac1n\mu(A_n)$, and $\mu(A_n)=0$. Hence $f\leq0$ almost everywhere, and the same argument for $-f$
gives $f\geq0$ almost everywhere.
:::

:::{prf:proposition} Integrable functions for images, restrictions, and sums of measures
:label: prop-integrable-for-derived-measures

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $f\colon X\to\mathbb{K}$ be measurable.

1. Let $\varphi\colon X\to Y$ and $g\colon Y\to\mathbb{K}$ be measurable. Then $g$ is integrable for $\varphi_{*}\mu$ if and only if
   $g\circ\varphi$ is integrable for $\mu$, and in this case $\int g\,d(\varphi_{*}\mu)=\int g\circ\varphi\,d\mu$.
1. Let $A\subseteq X$ be measurable. Then $f$ is integrable for $\mu|_A$ if and only if it is integrable on $A$ for $\mu$, and in this
   case $\int f\,d(\mu|_A)=\int_Af\,d\mu$.
1. Let $\mu=\sum_{i\in I}\mu_i$ for a family of measures on $X$. Then $f$ is integrable for $\mu$ if and only if
   $\sum_{i\in I}\int|f|\,d\mu_i<\infty$, and in this case $f$ is integrable for every $\mu_i$, and
   $\int f\,d\mu=\sum_{i\in I}\int f\,d\mu_i$ with an absolutely convergent sum. For counting measure on a set $X$ this says that $f$ is
   integrable if and only if the family of its values is absolutely summable, and that the integral is the sum of the family.
:::

:::{prf:proof}
{prf:ref}`prop-integrals-for-derived-measures` for the function $|f|$ or $|g|$ gives the criteria for integrability. For real
functions the formulas follow by subtraction from those for $f^+$ and $f^-$, or for $g^+$ and $g^-$, and for complex functions from those
for the real and imaginary parts. In (3) all but countably many of the integrals $\int|f|\,d\mu_i$ are zero, and the sums converge
absolutely.
:::

(sec-if-dominated-convergence)=
## Dominated convergence

:::{prf:theorem} Dominated convergence theorem
:label: thm-dominated-convergence

Let $f$ and $f_1,f_2,\dots$ be measurable functions $X\to\mathbb{K}$ on a measure space $(X,\mathcal{A},\mu)$ with $f_n\to f$ almost
everywhere. Suppose that there is an integrable function $g\colon X\to[0,\infty)$ with $|f_n|\leq g$ almost everywhere for every $n$. Then
$f$ and all the $f_n$ are integrable, and

$$
\int|f_n-f|\,d\mu\to0\qquad\text{and}\qquad\int f_n\,d\mu\to\int f\,d\mu.
$$
:::

:::{prf:proof}
Almost every point satisfies the hypotheses for all $n$ at once, and so $|f|\leq g$ almost everywhere. By
{prf:ref}`prop-rules-for-integrable-functions`(4) the functions $f_n$ and $f$ are integrable. The functions $|f_n-f|$ are at most
$2g$ almost everywhere, and they converge to $0$ almost everywhere. By {prf:ref}`thm-fatou`(3) their integrals converge to $0$. Finally
$\big|\int f_n\,d\mu-\int f\,d\mu\big|\leq\int|f_n-f|\,d\mu$ by {prf:ref}`prop-rules-for-integrable-functions`.
:::

:::{prf:corollary} Integration of series and over unions
:label: cor-integration-of-series

Let $(X,\mathcal{A},\mu)$ be a measure space.

1. Let $f_1,f_2,\dots$ be integrable functions $X\to\mathbb{K}$ with $\sum_n\int|f_n|\,d\mu<\infty$. Then the series $\sum_nf_n(x)$
   converges absolutely for almost every $x$, its sum is integrable, and

   $$
   \int\sum_{n\geq1}f_n\,d\mu=\sum_{n\geq1}\int f_n\,d\mu.
   $$

1. Let $f\colon X\to\mathbb{K}$ be integrable, and let $A_1,A_2,\dots$ be measurable sets. If they are disjoint with union $A$, then
   $\int_Af\,d\mu=\sum_n\int_{A_n}f\,d\mu$, and the series converges absolutely. If they increase with union $A$, or decrease with
   intersection $A$, then $\int_{A_n}f\,d\mu\to\int_Af\,d\mu$.
:::

:::{prf:proof}
(1) Let $h=\sum_n|f_n|$. By {prf:ref}`prop-integral-of-nonnegative-functions`(2) we have
$\int h\,d\mu=\sum_n\int|f_n|\,d\mu<\infty$. So $h$ is finite outside a null set $N$, by {prf:ref}`prop-markov-inequality`(3), and
the series converges absolutely there. The functions $1_{X\setminus N}\sum_{n\leq m}f_n$ converge as $m\to\infty$, and they are dominated
by the integrable function $1_{X\setminus N}h$. The dominated convergence theorem and the linearity of the integral give the claim.

(2) For disjoint sets we apply (1) to the functions $1_{A_n}f$, with $\sum_n\int|1_{A_n}f|\,d\mu\leq\int|f|\,d\mu$. For monotone sequences
the functions $1_{A_n}f$ converge to $1_Af$ and are dominated by $|f|$.
:::

:::{prf:proposition} Monotone sequences of integrable functions
:label: prop-monotone-sequences-of-integrable-functions

Let $f_1,f_2,\dots$ be integrable functions $X\to\mathbb{R}$ on a measure space $(X,\mathcal{A},\mu)$ with $f_n\leq f_{n+1}$ almost
everywhere for every $n$.

1. If the integrals $\int f_n\,d\mu$ are bounded, then the limit $f=\lim_nf_n$ exists and is finite almost everywhere, it is
   integrable, and $\int f_n\,d\mu\to\int f\,d\mu$.
1. If there is an integrable function $g\colon X\to\mathbb{R}$ with $f_n\leq g$ almost everywhere for every $n$, then the integrals
   $\int f_n\,d\mu$ are bounded. If moreover $\int f_n\,d\mu\to\int g\,d\mu$, then $f_n\to g$ almost everywhere.
:::

:::{prf:proof}
(1) We change the functions to $0$ on a null set, and assume that $f_n\leq f_{n+1}$ everywhere. Let $h=\sup_n(f_n-f_1)$, a measurable
function with values in $[0,\infty]$. By the monotone convergence theorem
$\int h\,d\mu=\lim_n\int(f_n-f_1)\,d\mu=\lim_n\int f_n\,d\mu-\int f_1\,d\mu<\infty$. So $h$ is finite almost everywhere, $f=f_1+h$ is
integrable, and its integral is $\lim_n\int f_n\,d\mu$.

(2) We have $\int f_n\,d\mu\leq\int g\,d\mu$. By (1) the limit $f$ is integrable and has the integral $\lim_n\int f_n\,d\mu=\int g\,d\mu$,
and $f\leq g$ almost everywhere. By {prf:ref}`prop-rules-for-integrable-functions`(3) we have $f=g$ almost everywhere.
:::

:::{prf:corollary} Measures of limits of sets
:label: cor-measures-of-limits-of-sets

Let $A$ and $A_1,A_2,\dots$ be measurable sets in a measure space $(X,\mathcal{A},\mu)$.

1. The set $\bigcup_n\bigcap_{m\geq n}A_m$ of the points that belong to all but finitely many of the sets $A_n$ has measure at most
   $\liminf_n\mu(A_n)$.
1. If the sets $A_n$ are contained in a set of finite measure, then the set $\bigcap_n\bigcup_{m\geq n}A_m$ of the points that belong
   to infinitely many of the sets $A_n$ has measure at least $\limsup_n\mu(A_n)$.
1. If the sets $A_n$ are contained in a set of finite measure, and $1_{A_n}\to1_A$ almost everywhere, then $\mu(A_n)\to\mu(A)$.
:::

:::{prf:proof}
The characteristic functions of the two sets in (1) and (2) are $\liminf_n1_{A_n}$ and $\limsup_n1_{A_n}$. So the claims are
{prf:ref}`thm-fatou` for the functions $f_n=1_{A_n}$, with $g=1_B$ for a set $B$ of finite measure that contains all the $A_n$.
:::

(sec-if-parameters)=
## Integrals that depend on a parameter

:::{prf:theorem} Continuity and differentiation under the integral sign
:label: thm-integrals-with-parameter

Let $(X,\mathcal{A},\mu)$ be a measure space, let $T$ be a metric space, and let $F\colon X\times T\to\mathbb{K}$ be a function such that
$x\mapsto F(x,t)$ is measurable for every $t\in T$. Let $g\colon X\to[0,\infty)$ be integrable, and let $t_0\in T$.

1. Suppose that for every $t\in T$ we have $|F(x,t)|\leq g(x)$ for almost every $x$, and that for almost every $x$ the function
   $t\mapsto F(x,t)$ is continuous at $t_0$. Then the function $t\mapsto\int F(x,t)\,d\mu(x)$ is continuous at $t_0$.
1. Let $T$ be an open interval in $\mathbb{R}$, or an open disc in $\mathbb{C}$, and then let $\mathbb{K}=\mathbb{C}$. Suppose that
   $x\mapsto F(x,t_0)$ is integrable, and that for almost every $x$ the function $t\mapsto F(x,t)$ is differentiable on $T$ with
   $\big|\frac{\partial F}{\partial t}(x,t)\big|\leq g(x)$ for every $t\in T$. Then $x\mapsto F(x,t)$ and
   $x\mapsto\frac{\partial F}{\partial t}(x,t)$ are integrable for every $t\in T$, the function $\Phi(t)=\int F(x,t)\,d\mu(x)$ is
   differentiable on $T$, and

   $$
   \Phi'(t)=\int\frac{\partial F}{\partial t}(x,t)\,d\mu(x).
   $$
:::

:::{prf:proof}
(1) It is enough to show that $\int F(x,t_n)\,d\mu(x)\to\int F(x,t_0)\,d\mu(x)$ for every sequence $t_n\to t_0$ in $T$. The functions
$F(\cdot,t_n)$ are dominated by $g$, and they converge to $F(\cdot,t_0)$ almost everywhere, so that the dominated convergence theorem
applies.

(2) Let $N$ be a null set such that the hypothesis on $F(x,\cdot)$ holds for every $x\in X\setminus N$. Let $x\in X\setminus N$ and
$s,t\in T$. By the mean value inequality ({prf:ref}`thm-mean-value-inequality`(2)) for the function $r\mapsto F(x,s+r(t-s))$ on $[0,1]$
we have $|F(x,t)-F(x,s)|\leq|t-s|g(x)$. With $s=t_0$ we see that $F(\cdot,t)$ is integrable for every $t\in T$. Now let $t\in T$, and let
$t_n\to t$ be a sequence in $T\setminus\{t\}$. The functions

$$
D_n(x)=\frac{F(x,t_n)-F(x,t)}{t_n-t}
$$

are measurable with $|D_n|\leq g$ on $X\setminus N$, and there they converge to $\frac{\partial F}{\partial t}(\cdot,t)$. By the dominated
convergence theorem for the functions $1_{X\setminus N}D_n$ the limit is integrable, and $\frac{\Phi(t_n)-\Phi(t)}{t_n-t}=\int D_n\,d\mu$
converges to its integral.
:::

(sec-if-mean-values)=
## Mean values

:::{prf:definition} Mean value of a function
:label: def-mean-value

Let $(X,\mathcal{A},\mu)$ be a measure space, let $A\subseteq X$ be a measurable set with $0<\mu(A)<\infty$, and let
$f\colon X\to\mathbb{K}$ be integrable on $A$. The *mean value* of $f$ on $A$ is the number $\frac1{\mu(A)}\int_Af\,d\mu$.
:::

:::{prf:proposition} Properties of mean values
:label: prop-mean-values

Let $A$ be a measurable set with $0<\mu(A)<\infty$ in a measure space $(X,\mathcal{A},\mu)$, let $f\colon X\to\mathbb{K}$ be integrable on
$A$, and let $m$ be the mean value of $f$ on $A$.

1. The number $m$ is the only $c\in\mathbb{K}$ with $\int_A(f-c)\,d\mu=0$. If $A$ is the disjoint union of measurable sets $A_1$ and
   $A_2$ of positive measure, with mean values $m_1$ and $m_2$, then $m=\frac{\mu(A_1)}{\mu(A)}m_1+\frac{\mu(A_2)}{\mu(A)}m_2$.
1. Let $f$ have real values. Then the sets $\{x\in A:f(x)\leq m\}$ and $\{x\in A:f(x)\geq m\}$ have positive measure. In particular,
   for every null set $N$ there are points $x,y\in A\setminus N$ with $f(x)\leq m\leq f(y)$. If one of the sets $\{x\in A:f(x)<m\}$ and
   $\{x\in A:f(x)>m\}$ is a null set, then $f=m$ almost everywhere on $A$.
1. Let $X$ be a topological space whose open sets are measurable, let $A$ be connected, and let $f$ have real values and be continuous
   on $A$. Then there is a point $c\in A$ with $f(c)=m$.
:::

:::{prf:proof}
(1) By linearity $\int_A(f-c)\,d\mu=\mu(A)(m-c)$. The second claim is $\int_Af\,d\mu=\int_{A_1}f\,d\mu+\int_{A_2}f\,d\mu$, divided by
$\mu(A)$.

(2) If $\{x\in A:f(x)>m\}$ is a null set, then $1_Af\leq m1_A$ almost everywhere, and the integrals of both sides are $m\mu(A)$. By
{prf:ref}`prop-rules-for-integrable-functions`(3) we have $f=m$ almost everywhere on $A$. The same argument applies to
$\{x\in A:f(x)<m\}$. Now $\{x\in A:f(x)\leq m\}$ contains $\{x\in A:f(x)<m\}$. So if the first of these sets is a null set, then so is the
second, and $f=m$ almost everywhere on $A$. But then the first set has the measure $\mu(A)>0$, a contradiction. The set
$\{x\in A:f(x)\geq m\}$ is treated in the same way. A set of positive measure is not contained in $N$.

(3) By (2) there are points $x,y\in A$ with $f(x)\leq m\leq f(y)$. If $m$ were not a value of $f$ on $A$, then $A$ would be the union of
the disjoint nonempty sets $\{x\in A:f(x)<m\}$ and $\{x\in A:f(x)>m\}$, which are open in $A$, and $A$ would not be connected.
:::

:::{prf:proposition} Sets with intersections of positive measure
:label: prop-intersectivity

Let $(X,\mathcal{A},\mu)$ be a finite measure space, let $r>0$, and let $A_1,A_2,\dots$ be measurable sets with $\mu(A_n)\geq r$ for every
$n$. Then there is a set $P$ of positive integers with

$$
\limsup_{N\to\infty}\frac{|P\cap\{1,\dots,N\}|}N\geq\frac r{\mu(X)}
$$

such that $\mu\bigl(\bigcap_{n\in F}A_n\bigr)>0$ for every nonempty finite set $F\subseteq P$. In particular $P$ is infinite.
:::

:::{prf:proof}
Let $f_N=\frac1N\sum_{n\leq N}1_{A_n}$ and $f=\limsup_{N\to\infty}f_N$. We have $0\leq f_N\leq1$ and $\int f_N\,d\mu\geq r$ for every $N$.
Fatou's lemma ({prf:ref}`thm-fatou`) for the functions $1-f_N$ gives

$$
\int(1-f)\,d\mu\leq\liminf_{N\to\infty}\int(1-f_N)\,d\mu\leq\mu(X)-r .
$$

So the mean value of $f$ on $X$ is at least $\frac r{\mu(X)}$. Let $Z$ be the union of the null sets among the countably many sets
$\bigcap_{n\in F}A_n$, where $F$ is a nonempty finite set of positive integers. It is a null set. By {prf:ref}`prop-mean-values`(2)
there is a point $x\in X\setminus Z$ with $f(x)\geq\frac r{\mu(X)}$. Let $P=\{n:x\in A_n\}$. Since $|P\cap\{1,\dots,N\}|=Nf_N(x)$, the
inequality of the proposition holds. If $F\subseteq P$ is finite and nonempty, then $x$ belongs to $\bigcap_{n\in F}A_n$ and not to $Z$,
so this set is not a null set.
:::

% history

In his thesis Lebesgue called a function summable if the sets $\{a<f<b\}$ are measurable, and in his lectures of 1904 he restricted the
word to the measurable functions for which the sums that define the integral converge absolutely (no. 24 of {cite}`Lebesgue1902`,
p. 115 of {cite}`Lebesgue1904`). The lectures also have the theorem that a uniformly bounded sequence of measurable functions can be
integrated term by term (p. 114 of {cite}`Lebesgue1904`). The dominated convergence theorem appears in a paper of 1908 on integral equations,
as a slight extension of that theorem (p. 12 of {cite}`Lebesgue1908`), and with its proof in the memoir of 1910 (no. 15,
p. 375 of {cite}`Lebesgue1910`). There Lebesgue also introduced the words *presque partout*, almost everywhere (p. 376), and he gave
{prf:ref}`prop-monotone-sequences-of-integrable-functions` as a theorem of Beppo Levi (no. 18).

The text follows the books of Cohn {cite:p}`Cohn2013` and Billingsley {cite:p}`Billingsley1995`, with Kallenberg {cite:p}`Kallenberg2021` for the
substitution of variables; Billingsley has the limits of sets for measures of total mass one. The proposition on mean values is the
elementary part of the first moment method of combinatorics and probability theory, where one finds an object with a small or a large
value by computing a mean. {prf:ref}`prop-intersectivity` goes back to a theorem of Bergelson of 1985
(Theorem 1.1 of {cite}`Bergelson1985`), as Moreira, Richter, and Robertson report; their short proof is the one in the text
(Lemma 2.3 of {cite}`MoreiraRichterRobertson2019`). We have not seen the paper of 1985.

% formalisation-note

The formalisation links on this page point to Mathlib, where the integral of integrable functions is the Bochner integral of functions
with values in a normed space over $\mathbb{R}$. The definition and its rules are in the directory
`Mathlib/MeasureTheory/Integral/Bochner` and in `Mathlib/MeasureTheory/Function/L1Space` (by Zhouhang Zhou, Yury
Kudryashov, Sébastien Gouëzel, and Rémy Degenne), the dominated convergence theorem in
`Mathlib/MeasureTheory/Integral/DominatedConvergence.lean`, the integrals with a parameter in
`Mathlib/Analysis/Calculus/ParametricIntegral.lean`, and the mean values in
`Mathlib/MeasureTheory/Integral/Average.lean`. {prf:ref}`prop-intersectivity` is called Bergelson's intersectivity lemma
there; it is in `Mathlib/MeasureTheory/Function/Intersectivity.lean` (by Yaël Dillies).
