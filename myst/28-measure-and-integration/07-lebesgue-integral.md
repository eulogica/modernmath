(sec-lebesgue-integral)=
# The Lebesgue integral

A function with finitely many values has an obvious integral with respect to a measure: the sum of its values, each multiplied by the
measure of the set on which it is taken. The integral of an arbitrary nonnegative measurable function is the supremum of the integrals of
the functions of this kind that lie below it. The definition asks nothing of the function except that it is measurable, and nothing at all
of the measure space. The value $\infty$ is allowed for the functions and for their integrals, so that every nonnegative measurable
function has an integral. Functions with real or complex values are treated on [](#sec-integrable-functions), where the results of
this page are applied to their absolute values.

This page contains, as its main results, the approximation of measurable functions by simple functions
({prf:ref}`thm-simple-approximation`); the monotone convergence theorem ({prf:ref}`thm-integral-monotone-convergence`); and Fatou's
lemma, with its consequences for sequences below a function of finite integral ({prf:ref}`thm-fatou`).

It also contains the operations that preserve measurability ({prf:ref}`prop-operations-on-measurable-functions`); simple functions
and their integrals ({prf:ref}`def-simple-function` and {prf:ref}`prop-simple-function-integral`); a principle by which
formulas are extended from sets to functions ({prf:ref}`cor-measurable-function-induction`); the definition of the integral
({prf:ref}`def-lebesgue-integral`); Markov's inequality ({prf:ref}`prop-markov-inequality`); the rules for the integral of
nonnegative functions ({prf:ref}`prop-integral-of-nonnegative-functions`); sequences whose integrals do not converge to the
integral of the limit ({prf:ref}`ex-escaping-mass`); the absolute continuity of the integral
({prf:ref}`prop-integral-absolute-continuity`); and integrals with respect to images, restrictions, and sums of measures
({prf:ref}`prop-integrals-for-derived-measures`).

**Conventions.** Measures and measurable maps are as on [](#sec-measures-and-extension), and the words almost everywhere as
in {prf:ref}`def-almost-everywhere`. A function with values in $[0,\infty]$, $[-\infty,\infty]$, $\mathbb{R}$, or $\mathbb{C}$ is
measurable if it is measurable for the Borel $\sigma$-algebra of that space. In $[0,\infty]$ we put $0\cdot\infty=0$, and the sum of a
family of elements is the supremum of its finite partial sums. The function $1_A$ has the value $1$ on the set $A$ and the value $0$
outside $A$. We write $\{f<c\}$ for the set of the points $x$ with $f(x)<c$, and similarly for other conditions. On
[](#sec-bochner-integral) simple functions are assumed to vanish outside a set of finite measure; on this page they are not.

(sec-li-simple-functions)=
## Measurable functions and simple functions

:::{prf:proposition} Operations on measurable functions
:label: prop-operations-on-measurable-functions

Let $X$ be a measurable space.

1. A function $f\colon X\to[-\infty,\infty]$ is measurable if and only if $\{f<c\}$ is measurable for every rational number $c$. The
   same holds for functions with values in $\mathbb{R}$ or in $[0,\infty]$.
1. If $f$ and $g$ are measurable functions $X\to[-\infty,\infty]$, then the sets $\{f<g\}$, $\{f\leq g\}$, and $\{f=g\}$ are
   measurable.
1. If $f_1,f_2,\dots$ are measurable functions $X\to[-\infty,\infty]$, then $\sup_nf_n$, $\inf_nf_n$, $\limsup_nf_n$, and
   $\liminf_nf_n$ are measurable. The set of the points $x$ for which $\lim_nf_n(x)$ exists in $[-\infty,\infty]$ is measurable, and if the
   limit exists at every point, then $\lim_nf_n$ is measurable.
1. If $f$ and $g$ are measurable functions with values in $\mathbb{R}$, then so are $f+g$, $fg$, and $|f|$. A function
   $f\colon X\to\mathbb{C}$ is measurable if and only if its real part and its imaginary part are, and sums, products, and absolute values
   of measurable functions $X\to\mathbb{C}$ are measurable.
1. If $f$ and $g$ are measurable functions with values in $[0,\infty]$, then so are $f+g$ and $fg$.
:::

:::{prf:proof}
(1) For $a\in\mathbb{R}$ the set $[-\infty,a]$ is the intersection of the sets $[-\infty,q)$ with $q>a$ rational. So a $\sigma$-algebra on
$[-\infty,\infty]$ that contains the sets $[-\infty,q)$ with $q$ rational contains the sets $(a,\infty]$ and
$(a,b)=(a,\infty]\cap[-\infty,b)$ for rational $a<b$. Every open subset of $[-\infty,\infty]$ is a countable union of sets of the forms
$[-\infty,q)$, $(a,\infty]$, and $(a,b)$ with rational $a$, $b$, and $q$. Hence the sets $[-\infty,q)$ generate the Borel
$\sigma$-algebra, and {prf:ref}`prop-measurable-maps`(2) gives the claim. The same argument applies to $\mathbb{R}$ and
$[0,\infty]$.

(2) The set $\{f<g\}$ is the union of the sets $\{f<q\}\cap\{q<g\}$ with $q$ rational. Moreover $\{f\leq g\}$ is the complement of
$\{g<f\}$, and $\{f=g\}=\{f\leq g\}\cap\{g\leq f\}$.

(3) We have $\{\inf_nf_n<c\}=\bigcup_n\{f_n<c\}$, so $\inf_nf_n$ is measurable by (1). The map $x\mapsto-x$ of $[-\infty,\infty]$ is
continuous, hence measurable, and $\sup_nf_n=-\inf_n(-f_n)$. The other two functions are $\inf_n\sup_{m\geq n}f_m$ and
$\sup_n\inf_{m\geq n}f_m$. The limit exists exactly at the points of the set $\{\liminf_nf_n=\limsup_nf_n\}$, which is measurable by (2),
and it is then equal to $\limsup_nf_n$.

(4) Every open subset of $\mathbb{R}^2$ is the union of countably many products $I\times J$ of open intervals. The inverse image of
$I\times J$ under $(f,g)\colon X\to\mathbb{R}^2$ is $f^{-1}(I)\cap g^{-1}(J)$, so that $(f,g)$ is measurable. The functions $f+g$, $fg$,
and $|f|$ are obtained from $(f,g)$ by composition with continuous functions on $\mathbb{R}^2$, and so they are measurable. We identify
$\mathbb{C}$ with $\mathbb{R}^2$. Then a function $f\colon X\to\mathbb{C}$ with measurable real and imaginary parts $u$ and $v$ is
measurable, as we have just seen, and conversely $u$ and $v$ are compositions of $f$ with continuous functions. The real and imaginary
parts of sums and products are sums of products of real and imaginary parts, and $|f|$ is a composition with a continuous function.

(5) For $n\geq1$ let $f_n$ and $g_n$ be the minima of $f$ and $g$ with the constant $n$. They are measurable by (1) and have values in
$\mathbb{R}$. As $n$ increases, $f_n+g_n$ increases to $f+g$ and $f_ng_n$ increases to $fg$; if one of the values $f(x)$ and $g(x)$ is
$0$, then $f_n(x)g_n(x)=0$ for every $n$, in accordance with $0\cdot\infty=0$. So the claim follows from (4) and (3).
:::

:::{prf:definition} Simple functions
:label: def-simple-function

Let $(X,\mathcal{A},\mu)$ be a measure space. A function on $X$ is *simple* if it is measurable and has only finitely many values.
The *integral* of a simple function $s\colon X\to[0,\infty]$ is

$$
I_\mu(s)=\sum_{c\in s(X)}c\,\mu(\{s=c\}).
$$
:::

:::{prf:proposition} Integrals of simple functions
:label: prop-simple-function-integral

Let $(X,\mathcal{A},\mu)$ be a measure space, let $s$ and $t$ be simple functions $X\to[0,\infty]$, and let $c\in[0,\infty]$.

1. If $s=\sum_{i=1}^mc_i1_{A_i}$ with $c_i\in[0,\infty]$ and measurable sets $A_i$, which need not be disjoint, then
   $I_\mu(s)=\sum_{i=1}^mc_i\,\mu(A_i)$.
1. The functions $s+t$ and $cs$ are simple, $I_\mu(s+t)=I_\mu(s)+I_\mu(t)$, and $I_\mu(cs)=c\,I_\mu(s)$. If $s\leq t$, then
   $I_\mu(s)\leq I_\mu(t)$.
1. If $A_1\subseteq A_2\subseteq\cdots$ are measurable sets with union $X$, then $I_\mu(1_{A_n}s)$ increases to $I_\mu(s)$.
:::

:::{prf:proof}
Let $B_1,\dots,B_k$ be a partition of $X$ into nonempty measurable sets on each of which $s$ is constant, with value $b_j$ on $B_j$. For
$c\in s(X)$ the set $\{s=c\}$ is the disjoint union of the sets $B_j$ with $b_j=c$. So the additivity of $\mu$ gives

$$
I_\mu(s)=\sum_{j=1}^kb_j\,\mu(B_j).
$$

We call this the partition formula. Any finite number of measurable sets $A_1,\dots,A_m$ gives a partition of $X$ of this kind: its
members are the nonempty sets among the intersections $C_1\cap\cdots\cap C_m$ with $C_i\in\{A_i,X\setminus A_i\}$, and each $A_i$ is a
union of members.

(1) Take this partition for the sets $A_i$. The value of $s$ on $B_j$ is $b_j=\sum_{i:B_j\subseteq A_i}c_i$. By the partition formula

$$
I_\mu(s)=\sum_{j=1}^k\,\sum_{i:B_j\subseteq A_i}c_i\,\mu(B_j)=\sum_{i=1}^mc_i\sum_{j:B_j\subseteq A_i}\mu(B_j)=\sum_{i=1}^mc_i\,\mu(A_i).
$$

(2) The functions $s+t$ and $cs$ are measurable by {prf:ref}`prop-operations-on-measurable-functions`(5), and they have finitely
many values. The sets $\{s=b\}\cap\{t=b'\}$ that are not empty form a partition as above, on each member of which $s$, $t$, $s+t$, and
$cs$ are constant. So the claims follow from the partition formula for this partition.

(3) By (1) we have $I_\mu(1_{A_n}s)=\sum_{c\in s(X)}c\,\mu(A_n\cap\{s=c\})$. As $n\to\infty$, the measure $\mu(A_n\cap\{s=c\})$ increases
to $\mu(\{s=c\})$ by continuity from below. Multiplication by $c$ and finite sums preserve the limits of increasing sequences in
$[0,\infty]$.
:::

:::{prf:theorem} Approximation by simple functions
:label: thm-simple-approximation

Let $X$ be a measurable space.

1. Let $f\colon X\to[0,\infty]$ be measurable. The functions $s_n=\min(n,2^{-n}\lfloor2^nf\rfloor)$, where
   $\lfloor\infty\rfloor=\infty$, are simple with values in $[0,\infty)$, we have $s_1\leq s_2\leq\cdots$, and $s_n(x)\to f(x)$ for every
   $x\in X$. The convergence is uniform on every set on which $f$ is bounded.
1. A function $f\colon X\to[0,\infty]$ is measurable if and only if there are real numbers $c_n\geq0$ and measurable sets $A_n$ with
   $f=\sum_{n\geq1}c_n1_{A_n}$.
1. If $f\colon X\to\mathbb{C}$ is measurable, there are simple functions $t_n\colon X\to\mathbb{C}$ with $|t_n|\leq|f|$ for every $n$
   and $t_n(x)\to f(x)$ for every $x\in X$. If $f$ has real values, the functions $t_n$ can be chosen with real values.
:::

:::{prf:proof}
(1) The values of $s_n$ are among the numbers $k2^{-n}$ with $0\leq k\leq n2^n$, and for $k\geq1$ in this range
$\{s_n\geq k2^{-n}\}=\{f\geq k2^{-n}\}$. So $s_n$ is simple. The integer $2\lfloor2^nf(x)\rfloor$ is at most $2^{n+1}f(x)$, and so it is
at most $\lfloor2^{n+1}f(x)\rfloor$. This gives $2^{-n}\lfloor2^nf\rfloor\leq2^{-n-1}\lfloor2^{n+1}f\rfloor$, and hence $s_n\leq s_{n+1}$.
If $f(x)<n$, then $s_n(x)=2^{-n}\lfloor2^nf(x)\rfloor$ and $0\leq f(x)-s_n(x)<2^{-n}$. This shows the convergence where $f$ is finite, and
it is uniform where $f$ is bounded. If $f(x)=\infty$, then $s_n(x)=n\to\infty$.

(2) A function of this form is measurable by {prf:ref}`prop-operations-on-measurable-functions`, as the supremum of its partial
sums. Conversely, let $f$ be measurable, take $s_n$ as in (1), and put $s_0=0$. Then $f=\sum_{n\geq1}(s_n-s_{n-1})$, and each
$s_n-s_{n-1}$ is a simple function with values in $[0,\infty)$, that is, a finite sum of functions $c1_A$. We write these finite sums one
after the other.

(3) For real $f$ let $f^+=\max(f,0)$ and $f^-=\max(-f,0)$, and let $p_n$ and $q_n$ be the functions of (1) for $f^+$ and $f^-$. Then
$t_n=p_n-q_n$ converges to $f$. We have $|t_n|\leq|f|$, since at every point one of $p_n$ and $q_n$ is zero. For complex $f$ we apply this
to the real and the imaginary part, and get $t_n=u_n+iv_n$ with $|u_n|\leq|\operatorname{Re}f|$ and $|v_n|\leq|\operatorname{Im}f|$, hence
$|t_n|\leq|f|$.
:::

:::{prf:corollary} Induction for nonnegative measurable functions
:label: cor-measurable-function-induction

Let $X$ be a measurable space, and let $\mathcal{H}$ be a set of functions $X\to[0,\infty]$ with the following properties.

1. $1_A\in\mathcal{H}$ for every measurable set $A\subseteq X$.
1. If $f,g\in\mathcal{H}$ and $c\in[0,\infty)$, then $f+g\in\mathcal{H}$ and $cf\in\mathcal{H}$.
1. If $f_1\leq f_2\leq\cdots$ are in $\mathcal{H}$, then $\sup_nf_n\in\mathcal{H}$.

Then $\mathcal{H}$ contains every measurable function $X\to[0,\infty]$.
:::

:::{prf:proof}
By (1) and (2) the set $\mathcal{H}$ contains the simple functions with values in $[0,\infty)$. By
{prf:ref}`thm-simple-approximation`(1) every measurable function $X\to[0,\infty]$ is the supremum of an increasing sequence of them,
and we apply (3).
:::

(sec-li-integral)=
## The integral and monotone convergence

:::{prf:definition} Integral of a nonnegative measurable function
:label: def-lebesgue-integral

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $f\colon X\to[0,\infty]$ be measurable. The *integral*, or *Lebesgue
integral*, of $f$ with respect to $\mu$ is

$$
\int_Xf\,d\mu=\sup\{I_\mu(s):s\colon X\to[0,\infty)\text{ is simple and }s\leq f\}\in[0,\infty].
$$

For a measurable set $A\subseteq X$ we put $\int_Af\,d\mu=\int_X1_Af\,d\mu$. We also write $\int f\,d\mu$ for $\int_Xf\,d\mu$, and
$\int f(x)\,d\mu(x)$ when the variable is to be named. For Lebesgue measure on $\mathbb{R}$, as in {prf:ref}`thm-lebesgue-measure`, we
write $\int_Af(x)\,dx$, and $\int_a^bf(x)\,dx$ if $A$ is an interval with endpoints $a\leq b$.
:::

:::{prf:theorem} Monotone convergence theorem
:label: thm-integral-monotone-convergence

Let $(X,\mathcal{A},\mu)$ be a measure space.

1. If $f$ and $g$ are measurable functions $X\to[0,\infty]$ with $f\leq g$, then $\int f\,d\mu\leq\int g\,d\mu$. If
   $s\colon X\to[0,\infty]$ is simple, then $\int s\,d\mu=I_\mu(s)$.
1. Let $f_1\leq f_2\leq\cdots$ be measurable functions $X\to[0,\infty]$, and let $f=\sup_nf_n$. Then

   $$
   \int f\,d\mu=\lim_{n\to\infty}\int f_n\,d\mu.
   $$
:::

:::{prf:proof}
(1) The first claim is clear from the definition. Let $s$ be simple. If $s'\leq s$ is simple with values in $[0,\infty)$, then
$I_\mu(s')\leq I_\mu(s)$ by {prf:ref}`prop-simple-function-integral`(2), and so $\int s\,d\mu\leq I_\mu(s)$. For $k\geq1$ the
function $\min(s,k)$ is simple with values in $[0,\infty)$, and $I_\mu(\min(s,k))=\sum_{c\in s(X)}\min(c,k)\mu(\{s=c\})$ by
{prf:ref}`prop-simple-function-integral`(1). This converges to $I_\mu(s)$ as $k\to\infty$. So $\int s\,d\mu\geq I_\mu(s)$.

(2) The function $f$ is measurable by {prf:ref}`prop-operations-on-measurable-functions`(3). By (1) the numbers $\int f_n\,d\mu$
increase, and their limit is at most $\int f\,d\mu$. For the converse let $s\leq f$ be simple with values in $[0,\infty)$, and let
$0<\alpha<1$. The sets $A_n=\{f_n\geq\alpha s\}$ are measurable, and they increase with $n$. Their union is $X$: if $s(x)=0$, then
$x\in A_1$, and if $s(x)>0$, then $\alpha s(x)<s(x)\leq f(x)$, so that $f_n(x)\geq\alpha s(x)$ for large $n$. We have
$f_n\geq\alpha1_{A_n}s$, and therefore $\int f_n\,d\mu\geq\alpha I_\mu(1_{A_n}s)$. By {prf:ref}`prop-simple-function-integral`(3)
the right side tends to $\alpha I_\mu(s)$. So $\lim_n\int f_n\,d\mu\geq\alpha I_\mu(s)$ for every $\alpha<1$ and every such $s$, and the
limit is at least $\int f\,d\mu$.
:::

:::{prf:proposition} Markov's inequality
:label: prop-markov-inequality

Let $f\colon X\to[0,\infty]$ be a measurable function on a measure space $(X,\mathcal{A},\mu)$.

1. For every $c\in(0,\infty)$ we have

   $$
   \mu(\{f\geq c\})\leq\frac1c\int_{\{f\geq c\}}f\,d\mu\leq\frac1c\int f\,d\mu.
   $$

1. We have $\int f\,d\mu=0$ if and only if $f=0$ almost everywhere.
1. If $\int f\,d\mu<\infty$, then $f<\infty$ almost everywhere, and $\{f\neq0\}$ is the union of a sequence of measurable sets of
   finite measure.
:::

:::{prf:proof}
(1) Let $A=\{f\geq c\}$. Then $c1_A\leq1_Af\leq f$, and the three integrals increase by
{prf:ref}`thm-integral-monotone-convergence`(1); the first of them is $c\mu(A)$.

(2) If $\int f\,d\mu=0$, then $\{f\geq1/n\}$ is a null set for every $n\geq1$ by (1), and so is the union $\{f\neq0\}$ of these sets.
Conversely, let $N=\{f\neq0\}$ be a null set. Every simple function $s\leq f$ vanishes outside $N$, so that $I_\mu(s)=0$, and hence
$\int f\,d\mu=0$.

(3) By (1) we have $\mu(\{f=\infty\})\leq\mu(\{f\geq n\})\leq\frac1n\int f\,d\mu$ for every $n\geq1$, so that $\{f=\infty\}$ is a null
set. The set $\{f\neq0\}$ is the union of the sets $\{f\geq1/n\}$, whose measure is at most $n\int f\,d\mu$.
:::

:::{prf:proposition} Rules for the integral of nonnegative functions
:label: prop-integral-of-nonnegative-functions

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $f$, $g$, and $f_1,f_2,\dots$ be measurable functions $X\to[0,\infty]$.

1. $\int(f+g)\,d\mu=\int f\,d\mu+\int g\,d\mu$, and $\int cf\,d\mu=c\int f\,d\mu$ for every $c\in[0,\infty]$.
1. $\int\sum_{n\geq1}f_n\,d\mu=\sum_{n\geq1}\int f_n\,d\mu$.
1. If $f\leq g$ almost everywhere, then $\int f\,d\mu\leq\int g\,d\mu$. If $f=g$ almost everywhere, the integrals are equal.
1. If $f_n\leq f_{n+1}$ almost everywhere for every $n$, and $f_n\to f$ almost everywhere, then $\int f_n\,d\mu\to\int f\,d\mu$.
1. If $A_1,A_2,\dots$ are disjoint measurable sets with union $A$, then $\int_Af\,d\mu=\sum_{n\geq1}\int_{A_n}f\,d\mu$. If $\mu(A)=0$,
   then $\int_Af\,d\mu=0$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-simple-approximation`(1) there are simple functions $s_n$ and $t_n$ that increase to $f$ and $g$. Then $s_n+t_n$
increases to $f+g$ and $cs_n$ to $cf$. So the claims follow from {prf:ref}`prop-simple-function-integral`(2) and the monotone
convergence theorem.

(2) By (1) the formula holds for finite sums. The partial sums increase to $\sum_nf_n$, and we apply the monotone convergence theorem.

(3) Let $N=\{f>g\}$, which is a null set. Then $f\leq g+\infty\cdot1_N$. By (1) the integral of the right side is
$\int g\,d\mu+\infty\cdot\mu(N)=\int g\,d\mu$.

(4) By {prf:ref}`prop-negligible-sets`(1) there is a null set $N$ such that the hypotheses hold at every point outside $N$. The
functions $1_{X\setminus N}f_n$ increase to $1_{X\setminus N}f$, and by (3) they have the same integrals as $f_n$ and $f$.

(5) We have $1_Af=\sum_n1_{A_n}f$, and so the first claim is a case of (2). If $\mu(A)=0$, then $1_Af=0$ almost everywhere, and we use
{prf:ref}`prop-markov-inequality`(2).
:::

(sec-li-limits)=
## Limits of sequences

:::{prf:theorem} Fatou's lemma
:label: thm-fatou

Let $f_1,f_2,\dots$ be measurable functions $X\to[0,\infty]$ on a measure space $(X,\mathcal{A},\mu)$.

1. We have

   $$
   \int\liminf_{n\to\infty}f_n\,d\mu\leq\liminf_{n\to\infty}\int f_n\,d\mu.
   $$

1. Suppose that there is a measurable function $g\colon X\to[0,\infty]$ with $\int g\,d\mu<\infty$ and $f_n\leq g$ almost everywhere
   for every $n$. Then

   $$
   \limsup_{n\to\infty}\int f_n\,d\mu\leq\int\limsup_{n\to\infty}f_n\,d\mu.
   $$

1. If in the situation of (2) the sequence $f_n$ converges almost everywhere to a measurable function $f\colon X\to[0,\infty]$, then
   $\int f_n\,d\mu\to\int f\,d\mu$. In particular this holds if $\int f_1\,d\mu<\infty$ and $f_n\geq f_{n+1}$ almost everywhere for every
   $n$.
:::

:::{prf:proof}
(1) The functions $g_n=\inf_{m\geq n}f_m$ are measurable by {prf:ref}`prop-operations-on-measurable-functions`(3), and they
increase to $\liminf_nf_n$. For $m\geq n$ we have $\int g_n\,d\mu\leq\int f_m\,d\mu$, and so
$\int g_n\,d\mu\leq\inf_{m\geq n}\int f_m\,d\mu$. For $n\to\infty$ the left side tends to $\int\liminf_nf_n\,d\mu$ by the monotone
convergence theorem, and the right side to $\liminf_n\int f_n\,d\mu$.

(2) By {prf:ref}`prop-markov-inequality`(3) the function $g$ is finite almost everywhere. We change all the functions to $0$ on a
null set, which does not change the integrals by {prf:ref}`prop-integral-of-nonnegative-functions`(3), and assume that
$f_n\leq g<\infty$ everywhere. Then $g-f_n$ is a measurable function with values in $[0,\infty)$, and
$\int(g-f_n)\,d\mu=\int g\,d\mu-\int f_n\,d\mu$, since $g=f_n+(g-f_n)$ and $\int f_n\,d\mu<\infty$. Let $h=\limsup_nf_n\leq g$. In the
same way $\int(g-h)\,d\mu=\int g\,d\mu-\int h\,d\mu$. Since $g-h=\liminf_n(g-f_n)$, (1) gives

$$
\int g\,d\mu-\int h\,d\mu\leq\liminf_{n\to\infty}\Big(\int g\,d\mu-\int f_n\,d\mu\Big)=\int g\,d\mu-\limsup_{n\to\infty}\int f_n\,d\mu.
$$

We subtract the finite number $\int g\,d\mu$.

(3) Almost everywhere $\liminf_nf_n=f=\limsup_nf_n$. So (1) and (2) give
$\limsup_n\int f_n\,d\mu\leq\int f\,d\mu\leq\liminf_n\int f_n\,d\mu$. If the sequence decreases almost everywhere, it converges almost
everywhere to the measurable function $\inf_nf_n$, and we can take $g=f_1$.
:::

:::{prf:example} Limits and integrals that do not commute
:label: ex-escaping-mass

Consider Lebesgue measure on $\mathbb{R}$. The functions

$$
1_{(n,n+1]},\qquad n1_{(0,1/n]},\qquad\text{and}\qquad\tfrac1n1_{(0,n]}
$$

are simple with integral $1$ for every $n\geq1$, and at every point they converge to $0$ as $n\to\infty$. The third sequence even
converges uniformly. So the inequality in {prf:ref}`thm-fatou`(1) can be strict, and the hypothesis on $g$ in
{prf:ref}`thm-fatou`(2) cannot be omitted, not even if the integrals $\int f_n\,d\mu$ are bounded. The functions $1_{(n,\infty)}$
decrease to $0$, and each has integral $\infty$. So the hypothesis $\int f_1\,d\mu<\infty$ in {prf:ref}`thm-fatou`(3) cannot be
omitted.
:::

:::{prf:proposition} Absolute continuity of the integral
:label: prop-integral-absolute-continuity

Let $f\colon X\to[0,\infty]$ be a measurable function with $\int f\,d\mu<\infty$ on a measure space $(X,\mathcal{A},\mu)$, and let
$\varepsilon>0$.

1. There is a measurable set $B$ of finite measure such that $f$ is bounded on $B$ and $\int_{X\setminus B}f\,d\mu<\varepsilon$.
1. There is $\delta>0$ such that $\int_Af\,d\mu<\varepsilon$ for every measurable set $A$ with $\mu(A)<\delta$.
:::

:::{prf:proof}
(1) The sets $B_n=\{1/n\leq f\leq n\}$ have finite measure by {prf:ref}`prop-markov-inequality`(1), and they increase to
$\{0<f<\infty\}$. Since $f$ is finite almost everywhere, $1_{B_n}f$ increases to $f$ almost everywhere, and so
$\int_{B_n}f\,d\mu\to\int f\,d\mu<\infty$. We take $B=B_n$ for a number $n$ with $\int_{B_n}f\,d\mu>\int f\,d\mu-\varepsilon$.

(2) Let $B$ be as in (1) for $\varepsilon/2$, and let $f\leq n$ on $B$ with $n\geq1$. Put $\delta=\varepsilon/(2n)$. If $\mu(A)<\delta$,
then $\int_Af\,d\mu=\int_{A\setminus B}f\,d\mu+\int_{A\cap B}f\,d\mu\leq\int_{X\setminus B}f\,d\mu+n\mu(A)<\varepsilon$.
:::

(sec-li-measures)=
## Images, restrictions, and sums of measures

:::{prf:proposition} Integrals with respect to images, restrictions, and sums of measures
:label: prop-integrals-for-derived-measures

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $f\colon X\to[0,\infty]$ be measurable.

1. Let $\varphi\colon X\to Y$ be a measurable map to a measurable space. Then

   $$
   \int_Bg\,d(\varphi_{*}\mu)=\int_{\varphi^{-1}(B)}g\circ\varphi\,d\mu
   $$

   for every measurable function $g\colon Y\to[0,\infty]$ and every measurable set $B\subseteq Y$.
1. $\int f\,d(\mu|_A)=\int_Af\,d\mu$ for every measurable set $A\subseteq X$.
1. If $\mu=\sum_{i\in I}c_i\mu_i$ with numbers $c_i\in[0,\infty]$ and measures $\mu_i$ on $X$, for an arbitrary index set $I$, then
   $\int f\,d\mu=\sum_{i\in I}c_i\int f\,d\mu_i$.
1. If $\mu$ and $\nu$ are measures on $X$ with $\mu(A)\leq\nu(A)$ for every measurable $A$, then $\int f\,d\mu\leq\int f\,d\nu$.
1. $\int f\,d\delta_x=f(x)$ for every $x\in X$. If $\kappa$ is counting measure on a set $X$ all of whose subsets are measurable, then
   $\int f\,d\kappa=\sum_{x\in X}f(x)$. If $X$ is countable and all its subsets are measurable, then
   $\int f\,d\mu=\sum_{x\in X}f(x)\mu(\{x\})$.
:::

:::{prf:proof}
For fixed measures, consider the set $\mathcal{H}$ of the measurable functions for which the formula in question holds. By
{prf:ref}`prop-integral-of-nonnegative-functions`(1) and the monotone convergence theorem, $\mathcal{H}$ has the properties (2) and
(3) of {prf:ref}`cor-measurable-function-induction`. In the case of a sum over $I$ we use that
$\sum_{i\in I}\sup_na_{i,n}=\sup_n\sum_{i\in I}a_{i,n}$ for families in $[0,\infty]$ that increase with $n$. So it is enough to prove the
formulas for the functions $1_C$ with measurable $C$.

(1) For $B=Y$ and $g=1_C$ both sides are $\mu(\varphi^{-1}(C))$. For general $B$ we apply this to $1_Bg$.

(2) For $f=1_C$ both sides are $\mu(A\cap C)$.

(3) For $f=1_C$ this is the definition of the sum of the measures.

(4) We have $I_\mu(s)\leq I_\nu(s)$ for every simple function $s$.

(5) For $f=1_C$ both sides of the first formula are $\delta_x(C)$. The second formula follows from (3), since
$\kappa=\sum_{x\in X}\delta_x$. The third one follows from (3) and {prf:ref}`prop-measures-on-countable-spaces`(1).
:::

% history

Lebesgue introduced his integral in his thesis of 1902 for bounded functions on an interval. He defined it first as the plane measure of
the set of the points between the axis and the graph, and showed then that it is the common limit of the sums that belong to divisions of
the interval of the values, not of the variable (nos. 17–20 of {cite}`Lebesgue1902`). In no. 24 he extended the second definition to
unbounded functions. The thesis has the theorem that $\int f_n\to\int f$ if $f_n\to f$ and the differences $|f-f_n|$ are bounded by a
constant (no. 25, p. 259 of {cite}`Lebesgue1902`), with the remark that Osgood had proved it for continuous functions.

In 1906 Beppo Levi proved the monotone convergence theorem for Lebesgue's integral over a measurable set. If an increasing sequence of
positive integrable functions has a limit $f$, and if the integrals have a finite limit, then $f$ is integrable, and its integral is that
limit (no. 2, p. 776 of {cite}`Levi1906Serie`). He added that the functions need not be positive, and that it is enough if the sequence
converges outside a null set. From this he derived the integration of series term by term, for positive functions as in
{prf:ref}`prop-integral-of-nonnegative-functions`(2), and for integrable functions as in {prf:ref}`cor-integration-of-series`(1) (nos. 3–5
of {cite}`Levi1906Serie`). In the same year Fatou proved his lemma, as a step in a study of Poisson's integral. He took positive functions
$f_n$ on an interval, each of them bounded and summable, that converge to a function $f$ and whose integrals are bounded, and he concluded
that $f$ is integrable with $\int f\leq\liminf\int f_n$ (pp. 375–376 of {cite}`Fatou1906`). So his sequences converge, while those in
{prf:ref}`thm-fatou` are arbitrary. He also remarked, with credit to Lebesgue, that the inequality can be strict. In 1910 Lebesgue stated
the theorem for increasing sequences, and he credits its general form, in which the limit of the integrals decides whether the limit
function is integrable, to Levi (pp. 376 and 380 of {cite}`Lebesgue1910`). Kallenberg names the same papers of Levi and Fatou as the
origins of the two theorems (p. 853 of {cite}`Kallenberg2021`).

Radon defined in 1913 the integral with respect to an additive set function in Euclidean space {cite:p}`Radon1913`. Fréchet observed in 1915
that the space plays no part in the definition, and he defined the integral of a function on an abstract set with respect to a countably
additive function on a family of its subsets. He proved the rules for sums and products, and the passage to the limit for increasing and
for uniformly bounded sequences (pp. 249–250 and 259–261 of {cite}`Frechet1915`).

The text follows the books of Cohn {cite:p}`Cohn2013`, Billingsley {cite:p}`Billingsley1995`, and Kallenberg {cite:p}`Kallenberg2021`. The absolute
continuity of the integral is taken from the treatise of Fremlin {cite:p}`Fremlin2003`.

% formalisation-note

The formalisation links on this page point to Mathlib. Simple functions and their approximation property are in
`Mathlib/MeasureTheory/Function/SimpleFunc.lean`, and the integral of nonnegative functions is in the directory
`Mathlib/MeasureTheory/Integral/Lebesgue`, where it is defined for all functions with values in $[0,\infty]$, measurable or not,
as the supremum in {prf:ref}`def-lebesgue-integral` (by Mario Carneiro and Johannes Hölzl).
