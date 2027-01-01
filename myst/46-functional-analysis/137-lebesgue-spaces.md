---
description: "The Lebesgue spaces Lᵖ of a measure space consist of the functions whose p-th power is integrable. They are complete for every exponent p > 0."
---

(sec-lebesgue-spaces)=
# Lebesgue spaces

The size of a function $f$ on a measure space can be measured by the number $\|f\|_p=(\int|f|^p\,d\mu)^{1/p}$, for every exponent $p>0$,
and by its essential supremum $\|f\|_\infty$. The functions for which this number is finite form the Lebesgue space $L^p(\mu)$. Large
exponents give more weight to the large values of $f$, and small exponents to the size of the set where $f$ is not $0$. The spaces
$L^p(\mu)$ are the main examples of Banach spaces that are defined by integrals, and most inequalities of analysis are inequalities
between such numbers. For $p<1$ the number $\|f\|_p$ is not a norm, but the space $L^p(\mu)$ is still a complete metric space.

This page contains, as its main results, Hölder's inequality ({prf:ref}`thm-hoelder-inequality-integrals`); Minkowski's inequality, for
$p\geq1$ and in a weaker form for $p<1$ ({prf:ref}`thm-minkowski-inequality-integrals`); and the completeness of the spaces $L^p(\mu)$
for all exponents ({prf:ref}`thm-completeness-lebesgue-spaces`).

It also contains the definitions of the essential supremum and of the spaces ({prf:ref}`def-essential-supremum`
and {prf:ref}`def-lebesgue-space`); the rules for the essential supremum ({prf:ref}`prop-essential-supremum-rules`); the comparison of
different exponents ({prf:ref}`prop-comparison-of-exponents` and {prf:ref}`ex-inclusions-lebesgue-spaces`); and the behaviour of
the spaces under maps and under changes of the measure ({prf:ref}`prop-lebesgue-spaces-and-maps`).

Dense subspaces of $L^p(\mu)$ are treated on [](#sec-dense-subspaces-lebesgue-spaces), and the dual spaces on
[](#sec-duality).

**Conventions.** Throughout $(X,\mathcal{A},\mu)$ is a measure space, and $\mathbb{K}$ stands for $\mathbb{R}$ or $\mathbb{C}$. In
$[0,\infty]$ we put $0\cdot\infty=0$, $\frac1\infty=0$, $\infty^s=\infty$ for $s>0$, and $t^0=1$ for every $t$. An exponent is an element
of $(0,\infty]$. Functions that are equal almost everywhere are identified when they are regarded as elements of a space $L^p(\mu)$. All
statements hold also for functions with values in a normed space $E$ that are almost everywhere strongly measurable
({prf:ref}`def-strongly-measurable-map`), if $|f|$ is read as the function $x\mapsto\|f(x)\|$, products are products of a scalar
function and a function with values in $E$, and $E$ is a Banach space in the statements on completeness; the proofs are the same.

(sec-ls-definition)=
## The essential supremum and the definition of the spaces

:::{prf:definition} Essential supremum
:label: def-essential-supremum

The *essential supremum* of a measurable function $f\colon X\to[-\infty,\infty]$ is

$$
\operatorname{ess\,sup}f=\inf\{c\in[-\infty,\infty]:f\leq c\text{ almost everywhere}\},
$$

and its *essential infimum* is $\operatorname{ess\,inf}f=-\operatorname{ess\,sup}(-f)$. If the measure has to be named, we write
$\operatorname{ess\,sup}_\mu f$.
:::

:::{prf:proposition} Rules for the essential supremum
:label: prop-essential-supremum-rules

Let $f,g,f_1,f_2,\dots$ be measurable functions $X\to[-\infty,\infty]$.

1. We have $f\leq\operatorname{ess\,sup}f$ almost everywhere, and $\mu(\{f>c\})>0$ for every $c<\operatorname{ess\,sup}f$.
1. If $f\leq g$ almost everywhere, then $\operatorname{ess\,sup}f\leq\operatorname{ess\,sup}g$. In particular functions that are equal
   almost everywhere have the same essential supremum.
1. If $f,g\geq0$ and $\mu(X)>0$, then $\operatorname{ess\,sup}(f+g)\leq\operatorname{ess\,sup}f+\operatorname{ess\,sup}g$ and
   $\operatorname{ess\,sup}(fg)\leq\operatorname{ess\,sup}f\cdot\operatorname{ess\,sup}g$.
1. We have $\operatorname{ess\,sup}(\liminf_nf_n)\leq\liminf_n\operatorname{ess\,sup}f_n$.
1. If $\nu$ is a measure on $\mathcal{A}$ that is absolutely continuous with respect to $\mu$, then
   $\operatorname{ess\,sup}_\nu f\leq\operatorname{ess\,sup}_\mu f$. If $\varphi\colon X\to Y$ is a measurable map to a measurable space
   and $h\colon Y\to[-\infty,\infty]$ is measurable, then
   $\operatorname{ess\,sup}_{\varphi_*\mu}h=\operatorname{ess\,sup}_\mu(h\circ\varphi)$.
1. Let $X$ be a topological space whose open sets are measurable, and let $\mu(U)>0$ for every nonempty open set $U$. If $f$ is
   continuous, then $\operatorname{ess\,sup}f=\sup f$.
:::

:::{prf:proof}
(1) Let $c_1,c_2,\dots$ be numbers with $f\leq c_n$ almost everywhere and $\inf_nc_n=\operatorname{ess\,sup}f$. The union of the countably
many null sets $\{f>c_n\}$ is a null set, and outside it $f\leq\operatorname{ess\,sup}f$. The second claim is clear from the definition.

(2) If $g\leq c$ almost everywhere, then $f\leq c$ almost everywhere. (3) and (4) follow from (1). For (4) let
$c>\liminf_n\operatorname{ess\,sup}f_n$. There are infinitely many $n$ with $\operatorname{ess\,sup}f_n<c$. Outside a null set $f_n\leq c$
for all these $n$, and so $\liminf_nf_n\leq c$.

(5) If $f\leq c$ almost everywhere for $\mu$, then also for $\nu$. The second claim holds because
$(\varphi_*\mu)(\{h>c\})=\mu(\{h\circ\varphi>c\})$ for every $c$.

(6) We have $\operatorname{ess\,sup}f\leq\sup f$. If $c<\sup f$, then $\{f>c\}$ is a nonempty open set, so it has positive measure, and
$\operatorname{ess\,sup}f\geq c$.
:::

:::{prf:definition} Lebesgue spaces
:label: def-lebesgue-space

Let $f$ be a measurable function on $X$ with values in $\mathbb{K}$ or in $[0,\infty]$. For $0<p<\infty$ let

$$
\|f\|_p=\Bigl(\int|f|^p\,d\mu\Bigr)^{1/p}\in[0,\infty],\quad\text{and let}\quad\|f\|_\infty=\inf\{c\in[0,\infty]:|f|\leq c\text{ almost everywhere}\}.
$$

For $0<p\leq\infty$ the *Lebesgue space* $L^p(\mu)$ is the set of the measurable functions $f\colon X\to\mathbb{K}$ with
$\|f\|_p<\infty$, where functions that are equal almost everywhere are identified. The elements of $L^\infty(\mu)$ are called
*essentially bounded*. We write $\|f\|_{L^p(\mu)}$ if the measure has to be named.
:::

If $\mu(X)>0$, then $\|f\|_\infty=\operatorname{ess\,sup}|f|$. If $\mu(X)=0$, then $\|f\|_p=0$ for every exponent $p$ and every $f$, while
the essential supremum of $|f|$ is $-\infty$. In this case all statements below are clear, and in the proofs we assume that $\mu(X)>0$.

The number $\|f\|_p$ depends only on the class of $f$. We have $\|f\|_p=0$ if and only if $f=0$ almost everywhere, and
$\|cf\|_p=|c|\,\|f\|_p$ for $c\in\mathbb{K}$. If $|f|\leq|g|$ almost everywhere, then $\|f\|_p\leq\|g\|_p$. For $0<s<\infty$ we have

$$
\big\|\,|f|^s\,\big\|_p=\|f\|_{ps}^s.
$$ (eq-power-rule-lebesgue)

If $\mu$ is counting measure on a set $I$, then $L^p(\mu)$ is the space $\ell^p(I)$ of the families $(a_i)_{i\in I}$ with
$\sum_i|a_i|^p<\infty$, or of the bounded families if $p=\infty$.

(sec-ls-inequalities)=
## Hölder's inequality and Minkowski's inequality

:::{prf:theorem} Hölder's inequality
:label: thm-hoelder-inequality-integrals

Let $f$ and $g$ be measurable functions on $X$ with values in $\mathbb{K}$ or in $[0,\infty]$.

1. If $p,q,r$ are exponents with $\frac1p+\frac1q=\frac1r$, then

   $$
   \|fg\|_r\leq\|f\|_p\,\|g\|_q.
   $$

   More generally $\|f_1\cdots f_n\|_r\leq\|f_1\|_{p_1}\cdots\|f_n\|_{p_n}$ for measurable functions $f_1,\dots,f_n$ and exponents with
   $\frac1{p_1}+\dots+\frac1{p_n}=\frac1r$.
1. Let $p,q<\infty$, and let $\|f\|_p$ and $\|g\|_q$ be finite. Equality holds in (1) if and only if there are numbers
   $\alpha,\beta\geq0$, not both $0$, with $\alpha|f|^p=\beta|g|^q$ almost everywhere.
:::

For $r=1$ the numbers $p$ and $q$ are called *conjugate exponents*. For $p=q=2$ this is the Cauchy–Schwarz inequality
$\int|fg|\,d\mu\leq\|f\|_2\,\|g\|_2$.

:::{prf:proof}
(1) If $p=\infty$, then $r=q$, and $|fg|\leq\|f\|_\infty|g|$ almost everywhere, which gives the claim. The case $q=\infty$ is similar. Let
$p,q<\infty$. By {eq}`eq-power-rule-lebesgue` the claim for $f,g$ and the exponents $p,q,r$ is the claim for $|f|^r,|g|^r$ and the
exponents $\frac pr,\frac qr,1$. So we may assume that $r=1$, and then $p,q>1$. Let $A=\|f\|_p$ and $B=\|g\|_q$. If one of these numbers
is $0$, then $fg=0$ almost everywhere. If both are positive and one is $\infty$, there is nothing to prove. Let both be positive and
finite. By {prf:ref}`prop-young-inequality`,

$$
\frac{|f|}A\cdot\frac{|g|}B\leq\frac{|f|^p}{p\,A^p}+\frac{|g|^q}{q\,B^q}
$$ (eq-young-pointwise)

almost everywhere, and the integral of the right-hand side is $\frac1p+\frac1q=1$. The inequality for $n$ functions follows by induction.

(2) Again we may assume that $r=1$. If $A=0$ or $B=0$, then both sides of the inequality are $0$, and one can take $(\alpha,\beta)=(1,0)$
or $(0,1)$. Let $A,B>0$. The integrals of both sides of {eq}`eq-young-pointwise` are finite. So $\|fg\|_1=AB$ if and only if equality
holds in {eq}`eq-young-pointwise` almost everywhere, that is, if and only if $|f|^p/A^p=|g|^q/B^q$ almost everywhere. Then
$\alpha=A^{-p}$ and $\beta=B^{-q}$ have the required property. Conversely let $\alpha|f|^p=\beta|g|^q$ almost everywhere. Integration
gives $\alpha A^p=\beta B^q$, so $\alpha$ and $\beta$ are both positive, and division gives $|f|^p/A^p=|g|^q/B^q$ almost everywhere.
:::

:::{prf:theorem} Minkowski's inequality
:label: thm-minkowski-inequality-integrals

Let $f,g,f_1,f_2,\dots$ be measurable functions on $X$ with values in $\mathbb{K}$ or in $[0,\infty]$.

1. If $1\leq p\leq\infty$, then $\|f+g\|_p\leq\|f\|_p+\|g\|_p$.
1. If $0<p\leq1$, then

   $$
   \|f+g\|_p^p\leq\|f\|_p^p+\|g\|_p^p\qquad\text{and}\qquad\|f+g\|_p\leq2^{\frac1p-1}\bigl(\|f\|_p+\|g\|_p\bigr).
   $$

1. Let $s=\min(1,p)$. If $f_n\geq0$ for all $n$, then $\big\|\sum_{n=1}^\infty f_n\big\|_p^s\leq\sum_{n=1}^\infty\|f_n\|_p^s$.

Hence $L^p(\mu)$ is a vector space for every exponent $p$. For $p\geq1$ it is a normed space with the norm $\|\cdot\|_p$. For $p<1$ the
formula $d(f,g)=\|f-g\|_p^p$ defines a metric on $L^p(\mu)$ that is invariant under translations.
:::

:::{prf:proof}
We may assume that $f,g\geq0$, since $|f+g|\leq|f|+|g|$, and that $\|f\|_p$ and $\|g\|_p$ are finite.

(1) The case $p=1$ is clear, and the case $p=\infty$ is {prf:ref}`prop-essential-supremum-rules`(3). Let $1<p<\infty$, and let $q$
be the conjugate exponent, so that $(p-1)q=p$. Let $h=f+g$. Since $h^p\leq2^p\max(f,g)^p\leq2^p(f^p+g^p)$, the number $\|h\|_p$ is finite.
By {prf:ref}`thm-hoelder-inequality-integrals`

$$
\|h\|_p^p=\int fh^{p-1}\,d\mu+\int gh^{p-1}\,d\mu\leq\bigl(\|f\|_p+\|g\|_p\bigr)\,\|h^{p-1}\|_q,
$$

and $\|h^{p-1}\|_q=\|h\|_p^{p-1}$ by {eq}`eq-power-rule-lebesgue`. If $\|h\|_p>0$, division by $\|h\|_p^{p-1}$ gives the claim.

(2) For numbers $s,t\geq0$ with $s+t>0$ we have $\frac s{s+t}\leq\bigl(\frac s{s+t}\bigr)^p$, since $p\leq1$, and similarly for $t$. The
sum of these inequalities gives $(s+t)^p\leq s^p+t^p$, and integration gives the first inequality. Let $a=\|f\|_p^p$ and $b=\|g\|_p^p$.
The function $y\mapsto y^{1/p}$ is convex on $[0,\infty)$, so

$$
\|f+g\|_p\leq(a+b)^{1/p}=2^{1/p}\Bigl(\frac{a+b}2\Bigr)^{1/p}\leq2^{1/p}\cdot\frac{a^{1/p}+b^{1/p}}2 .
$$

(3) For finite sums this follows from (1) and (2) by induction. Let $h_N=f_1+\dots+f_N$ and $h=\sum_nf_n$. If $p<\infty$, then
$\|h_N\|_p\to\|h\|_p$ by monotone convergence ({prf:ref}`thm-integral-monotone-convergence`). If $p=\infty$, then outside a null set
$h_N\leq\sum_n\|f_n\|_\infty$ for all $N$.

The last claims follow from (1) and (2) and the remarks after {prf:ref}`def-lebesgue-space`.
:::

For $p<1$ the function $\|\cdot\|_p$ is not a norm if there are two disjoint measurable sets $A$ and $B$ of positive finite measure. The
functions $f=\mu(A)^{-1/p}1_A$ and $g=\mu(B)^{-1/p}1_B$ satisfy $\|f\|_p=\|g\|_p=1$ and $\|f+g\|_p=2^{1/p}>2$. So the constant
$2^{\frac1p-1}$ in (2) is the best possible one.

(sec-ls-exponents)=
## Comparison of exponents

:::{prf:proposition} Comparison of exponents
:label: prop-comparison-of-exponents

Let $f$ be a measurable function on $X$ with values in $\mathbb{K}$ or in $[0,\infty]$, and let $0<p<q\leq\infty$.

1. We have $\|f\|_p\leq\mu(X)^{\frac1p-\frac1q}\,\|f\|_q$. So $L^q(\mu)\subseteq L^p(\mu)$ if $\mu$ is finite, and for a probability
   measure $\|f\|_p\leq\|f\|_q$.
1. If $0<\theta<1$ and $\frac1r=\frac{1-\theta}p+\frac\theta q$, then $\|f\|_r\leq\|f\|_p^{1-\theta}\,\|f\|_q^\theta$. For every
   exponent $r$ with $p<r<q$ we have $L^p(\mu)\cap L^q(\mu)\subseteq L^r(\mu)\subseteq L^p(\mu)+L^q(\mu)$.
1. Let $c>0$ be a number such that $\mu(A)\geq c$ for every measurable set $A$ with $\mu(A)>0$. Then
   $\|f\|_q\leq c^{\frac1q-\frac1p}\,\|f\|_p$. So $L^p(\mu)\subseteq L^q(\mu)$, and for counting measure $\|f\|_q\leq\|f\|_p$.
1. If $\|f\|_p<\infty$, then $\|f\|_r\to\|f\|_\infty$ as $r\to\infty$.
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-hoelder-inequality-integrals`(1) for the product $f\cdot1$ and the exponents $q$ and
$s=(\frac1p-\frac1q)^{-1}$, since $\|1\|_s=\mu(X)^{1/s}$.

(2) Apply {prf:ref}`thm-hoelder-inequality-integrals`(1) to $|f|=|f|^{1-\theta}\cdot|f|^\theta$ with the exponents $\frac p{1-\theta}$
and $\frac q\theta$, and use {eq}`eq-power-rule-lebesgue`. For the second inclusion let $f\in L^r(\mu)$ and $A=\{|f|>1\}$. Then
$|f|^p\leq|f|^r$ on $A$, so $1_Af\in L^p(\mu)$. Outside $A$ we have $|f|\leq1$, and $|f|^q\leq|f|^r$ if $q<\infty$. So
$1_{X\setminus A}f\in L^q(\mu)$.

(3) We may assume that $\|f\|_p<\infty$. For $0<t<\|f\|_\infty$ the set $\{|f|>t\}$ has positive measure by
{prf:ref}`prop-essential-supremum-rules`(1), so it has measure at least $c$, and $ct^p\leq\|f\|_p^p$. Hence
$\|f\|_\infty\leq c^{-1/p}\|f\|_p$. If $q<\infty$, then (2) for the exponents $p$ and $\infty$ with $1-\theta=\frac pq$ gives

$$
\|f\|_q\leq\|f\|_p^{1-\theta}\,\|f\|_\infty^\theta\leq c^{-\theta/p}\,\|f\|_p=c^{\frac1q-\frac1p}\,\|f\|_p .
$$

(4) If $\|f\|_p=0$, the claim is clear. Let $\|f\|_p>0$. By (2), $\|f\|_r\leq\|f\|_p^{p/r}\,\|f\|_\infty^{1-p/r}$ for $r>p$, and so
$\limsup_{r\to\infty}\|f\|_r\leq\|f\|_\infty$. Let $0<t<\|f\|_\infty$ and $m=\mu(\{|f|>t\})$. Then $m>0$, and $t^pm\leq\|f\|_p^p<\infty$.
Since $\|f\|_r\geq t\,m^{1/r}$, it follows that $\liminf_{r\to\infty}\|f\|_r\geq t$.
:::

:::{prf:example} No inclusions on the half-line
:label: ex-inclusions-lebesgue-spaces

Consider Lebesgue measure on $(0,\infty)$, let $0<p<q\leq\infty$, and choose a number $a$ with $\frac1q<a<\frac1p$. The function equal to
$x^{-a}$ on $(0,1)$ and to $0$ on $[1,\infty)$ belongs to $L^p$, because $ap<1$, and not to $L^q$, because $aq>1$ or $q=\infty$. The
function equal to $0$ on $(0,1)$ and to $x^{-a}$ on $[1,\infty)$ belongs to $L^q$ and not to $L^p$. So neither of the spaces $L^p$ and
$L^q$ is contained in the other.
:::

(sec-ls-completeness)=
## Completeness

:::{prf:theorem} Completeness of the Lebesgue spaces
:label: thm-completeness-lebesgue-spaces

Let $p$ be an exponent and $s=\min(1,p)$, and let $f_1,f_2,\dots$ be functions in $L^p(\mu)$.

1. (Fatou's lemma for norms) If $f$ is a measurable function and $f_n\to f$ almost everywhere, then $\|f\|_p\leq\liminf_n\|f_n\|_p$.
1. If $\sum_n\|f_n\|_p^s<\infty$, then $\sum_n|f_n(x)|<\infty$ for almost every $x$, the functions $\sum_n|f_n|$ and $f=\sum_nf_n$
   belong to $L^p(\mu)$, and $\big\|f-\sum_{n\leq N}f_n\big\|_p\to0$ as $N\to\infty$.
1. If $\|f_m-f_n\|_p\to0$ as $m,n\to\infty$, then there is $f\in L^p(\mu)$ with $\|f_n-f\|_p\to0$. So $L^p(\mu)$ is a Banach space for
   $p\geq1$ and a complete metric space for $p<1$.
1. If $f$ is a measurable function and $\|f_n-f\|_p\to0$, then $f_n\to f$ in measure, and there are a subsequence $(f_{n_k})$ and a
   function $g\in L^p(\mu)$ such that $f_{n_k}\to f$ almost everywhere and $|f_{n_k}|\leq g$ almost everywhere for every $k$. If
   $p=\infty$, then $f_n\to f$ uniformly outside a null set.
:::

:::{prf:proof}
(1) For $p<\infty$ this is {prf:ref}`thm-fatou` for the functions $|f_n|^p$, and for $p=\infty$ it is
{prf:ref}`prop-essential-supremum-rules`(4).

(2) Let $g=\sum_n|f_n|$. By {prf:ref}`thm-minkowski-inequality-integrals`(3) we have $\|g\|_p^s\leq\sum_n\|f_n\|_p^s<\infty$. So $g$ is
finite almost everywhere, and the series $\sum_nf_n(x)$ converges absolutely for almost every $x$. Its sum $f$ satisfies $|f|\leq g$, and
$|f-\sum_{n\leq N}f_n|\leq\sum_{n>N}|f_n|$. Hence $\big\|f-\sum_{n\leq N}f_n\big\|_p^s\leq\sum_{n>N}\|f_n\|_p^s$, which tends to $0$.

(3) Choose $n_1<n_2<\cdots$ with $\|f_{n_{k+1}}-f_{n_k}\|_p^s\leq2^{-k}$ for every $k$. By (2) for the sequence
$f_{n_1},f_{n_2}-f_{n_1},f_{n_3}-f_{n_2},\dots$ there is $f\in L^p(\mu)$ with $\|f_{n_k}-f\|_p\to0$ as $k\to\infty$. Then
$\|f_n-f\|_p^s\leq\|f_n-f_{n_k}\|_p^s+\|f_{n_k}-f\|_p^s$, and this is small if $n$ and $k$ are large.

(4) For $p=\infty$ we have $|f_n-f|\leq\|f_n-f\|_\infty$ for all $n$ outside a null set, and all claims are clear, with a constant
function $g$. Let $p<\infty$. The convergence in measure is {prf:ref}`prop-limits-of-integrals-in-measure`(1). Choose
$n_1<n_2<\cdots$ with $\|f_{n_k}-f\|_p^s\leq2^{-k}$. By (2) the function $h=\sum_k|f_{n_k}-f|$ belongs to $L^p(\mu)$. It is finite almost
everywhere, so $f_{n_k}\to f$ almost everywhere, and $|f_{n_k}|\leq|f|+h=g$.
:::

The whole sequence in (4) need not converge almost everywhere ({prf:ref}`ex-kinds-of-convergence`). The sequences that converge in
$L^p(\mu)$ for $p<\infty$ are described by convergence in measure and uniform integrability in {prf:ref}`thm-vitali-convergence`.

:::{prf:proposition} Lebesgue spaces and maps
:label: prop-lebesgue-spaces-and-maps

Let $p$ be an exponent.

1. Let $\varphi\colon X\to Y$ be a measurable map to a measurable space, and let $\nu=\varphi_*\mu$. Then
   $\|h\circ\varphi\|_{L^p(\mu)}=\|h\|_{L^p(\nu)}$ for every measurable function $h$ on $Y$ with values in $\mathbb{K}$ or in $[0,\infty]$.
   So $h\mapsto h\circ\varphi$ is a well-defined injective linear map $L^p(\nu)\to L^p(\mu)$ that preserves $\|\cdot\|_p$.
1. If $\nu$ is a measure on $\mathcal{A}$ and $c\in(0,\infty)$ is a number with $\nu(A)\leq c\,\mu(A)$ for every $A\in\mathcal{A}$,
   then $\|f\|_{L^p(\nu)}\leq c^{1/p}\,\|f\|_{L^p(\mu)}$ for every measurable function $f$ on $X$. So there is a continuous linear map
   $L^p(\mu)\to L^p(\nu)$ that maps the class of $f$ to the class of $f$.
:::

:::{prf:proof}
For $p<\infty$ use {prf:ref}`prop-integrals-for-derived-measures`(1) for the function $|h|^p$, and items (3) and (4) of the same
proposition for $|f|^p$. For $p=\infty$ use {prf:ref}`prop-essential-supremum-rules`(5).
:::

% history

Hölder's inequality for finite sums goes back to papers of Rogers and Hölder, and Minkowski's inequality for finite sums to Minkowski's
book on the geometry of numbers; see the paper of Maligranda {cite:p}`Maligranda1998`. In 1910 Riesz introduced the class of the functions on
a set for which $|f|^p$ is integrable, with an exponent $p>1$. He derived both inequalities for integrals from those for sums, with the
case of equality in Hölder's inequality, and compared different exponents (pp. 455–457 of {cite}`Riesz1910`). He also proved that these
classes are complete (p. 468 of {cite}`Riesz1910`). For $p=2$ the completeness had been proved in 1907 by Fischer {cite:p}`Fischer1907` and in an
equivalent form by Riesz {cite:p}`Riesz1907Orthogonal`. A note of Riesz from 1909 on sequences of measurable functions contains the
completeness for all exponents $p>0$, as an application of his criterion for convergence in measure (p. 1305 of {cite}`Riesz1909Suites`).

The formulation of the inequalities and of the completeness for all exponents $p>0$ and arbitrary measures follows Kallenberg
(Theorem 1.31 and Lemma 1.33 of {cite}`Kallenberg2021`). For $p\geq1$ the results are in the books of Cohn (Sections 3.3
and 3.4 of {cite}`Cohn2013`) and Fremlin (Sections 243 and 244 of {cite}`Fremlin2003`). Cohn defines $\|f\|_\infty$ with a larger class of negligible
sets, which gives the same number for $\sigma$-finite measures.

% formalisation-note

The formalisation links on this page point to Mathlib, where the functions have values in a normed group and the number $\|f\|_p$ is
`MeasureTheory.eLpNorm`. The essential supremum is in `Mathlib/MeasureTheory/Function/EssSup.lean` (by Rémy Degenne),
Hölder's and Minkowski's inequalities are in `Mathlib/MeasureTheory/Integral/MeanInequalities.lean` (by Rémy Degenne), and the
spaces and their completeness are in the folder `Mathlib/MeasureTheory/Function/LpSpace` (by Rémy Degenne and Sébastien
Gouëzel).
