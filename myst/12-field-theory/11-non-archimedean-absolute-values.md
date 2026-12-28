---
description: "Non-Archimedean absolute values satisfy the strong triangle inequality. The main examples are the p-adic absolute values of the rational numbers."
---

(sec-non-archimedean-absolute-values)=
# Non-Archimedean absolute values

A non-Archimedean absolute value on a field is an absolute value that satisfies the strong
triangle inequality $|x+y|\leq\max\{|x|,|y|\}$. The main examples are the $p$-adic absolute values
of $\mathbb{Q}$, for which an integer is small if it is divisible by a high power of the prime
number $p$. By Ostrowski's theorem the absolute values of $\mathbb{Q}$ that are not trivial are
the powers $|x|^s$ of the usual absolute value with $0<s\leq1$ and the powers of the $p$-adic
absolute values with positive exponents, for all prime numbers $p$. The non-Archimedean absolute
values are the valuations with real values, written multiplicatively. In a field that is complete
for a discrete absolute value every element of the valuation ring is the sum of a power series in
a uniformiser with coefficients in a fixed set of representatives of the residue field, and the
other elements are sums of such series with finitely many negative powers. These series are the
analogue of the decimal expansions of the real numbers.

This page contains

* the correspondence between non-Archimedean absolute values and valuations with real values ({prf:ref}`prop-absolute-values-and-valuations` and {prf:ref}`def-discrete-absolute-value`);
* Ostrowski's theorem ({prf:ref}`thm-ostrowski-rational-numbers`), the absolute values of a field of rational functions $k(X)$ that are trivial on $k$ ({prf:ref}`thm-absolute-values-rational-functions`), and the product formula in both cases ({prf:ref}`prop-product-formula`);
* the fields on which every absolute value is trivial ({prf:ref}`prop-fields-with-only-trivial-valuations`);
* convergence of sequences and series ({prf:ref}`prop-non-archimedean-convergence`);
* the value group and the residue field of the completion ({prf:ref}`prop-completion-value-group-residue-field`);
* expansions as power series in a uniformiser, and the valuation ring as an inverse limit ({prf:ref}`thm-uniformiser-expansions`), with the field of formal Laurent series as an example ({prf:ref}`ex-laurent-series-fields`);
* the characterisation of the locally compact fields among the fields with a non-Archimedean absolute value ({prf:ref}`thm-compact-valuation-ring`).

**Conventions.** Absolute values are those of {prf:ref}`def-absolute-value`, and valuations are those of {prf:ref}`def-valuation`, written additively. A field with an absolute value has the metric $|x-y|$ and its topology, and it is a topological field. The group $|K^\times|=\{|x|:x\in K^\times\}$ is a subgroup of the multiplicative group of the positive real
numbers. We write $\log$ for the natural logarithm. For a real number $s>0$ the map $|\cdot|^s$ takes $x$ to $|x|^s$. If $|\cdot|$ is a non-Archimedean absolute value, then so is $|\cdot|^s$. The usual absolute value of $\mathbb{Q}$ is written $|\cdot|_\infty$. For a prime number $p$ we normalise the $p$-adic absolute value of $\mathbb{Q}$ by

$$
|x|_p=p^{-v_p(x)}\quad\text{for }x\neq0,\qquad|0|_p=0,
$$

where $v_p$ is the $p$-adic valuation ({prf:ref}`cor-valuations-of-rational-numbers-and-functions`). So $|p|_p=1/p$. The absolute value with $|p|=e^{-1}$ on [](#sec-topological-fields) is a power of it.

:::{prf:proposition} Absolute values and valuations
:label: prop-absolute-values-and-valuations

Let $K$ be a field, and let $c>1$ be a real number.

1. If $|\cdot|$ is a non-Archimedean absolute value on $K$, then $v(x)=-\log|x|/\log c$ for $x\neq0$ and $v(0)=\infty$ define a valuation of $K$ with values in $\mathbb{R}$. This gives a bijection from the set of the non-Archimedean absolute values on $K$ to the set of the valuations of $K$ with values in $\mathbb{R}$. Its inverse takes $v$ to
   the absolute value with $|x|=c^{-v(x)}$ for $x\neq0$.
1. Let $|\cdot|$ and $v$ correspond to each other. Then $\mathcal{O}_v=\{x\in K:|x|\leq1\}$ and $\mathcal{M}_v=\{x\in K:|x|<1\}$. This ring and this ideal do not depend on $c$.
1. A valuation ring $A\neq K$ of $K$ is of the form $\{x\in K:|x|\leq1\}$ for an absolute value on $K$ if and only if it is the ring of a valuation of rank one.
1. For non-Archimedean absolute values $|\cdot|_1$ and $|\cdot|_2$ on $K$ that are not trivial the following are equivalent: they define the same topology; the rings $\{x\in K:|x|_1\leq1\}$ and $\{x\in K:|x|_2\leq1\}$ are equal; there is a real number $s>0$ with $|\cdot|_2=|\cdot|_1^s$.

:::

:::{prf:proof}
(1) and (2) follow from the definitions, because $t\mapsto-\log t/\log c$ is an isomorphism from the multiplicative group of the positive real numbers to $\mathbb{R}$ that reverses the order.

(3) A valuation of rank one is equivalent to a valuation with values in $\mathbb{R}$, by {prf:ref}`prop-rank-one-valuations`, and conversely a valuation with values in $\mathbb{R}$ that is not trivial has rank one. An absolute value on $K$ for which the set $\{x\in K:|x|\leq1\}$ is closed under addition is non-Archimedean, by {prf:ref}`prop-absolute-value-basics`(1). So the
statement follows from (1) and (2).

(4) If the topologies are equal, then $|\cdot|_2=|\cdot|_1^s$ for some $s>0$, by {prf:ref}`prop-absolute-value-basics`(2), and then the rings are equal. If the rings are equal, then $|x|_1<1$ if and only if $|x|_2<1$, by {prf:ref}`thm-equivalent-valuations`, and the topologies are equal by {prf:ref}`prop-absolute-value-basics`(2).
:::

:::{prf:definition} Discrete absolute values
:label: def-discrete-absolute-value

Let $|\cdot|$ be a non-Archimedean absolute value on a field $K$, and let $v$ be one of the corresponding valuations. The ring $\mathcal{O}=\{x\in K:|x|\leq1\}$ is the *valuation ring* of $|\cdot|$, $\mathcal{M}=\{x\in K:|x|<1\}$ is its maximal ideal, and $\mathcal{O}/\mathcal{M}$ is the *residue field*. The absolute value is *discrete* if
$v$ is discrete. A *uniformiser* is then an element $\pi$ of $K$ for which $|\pi|$ is the largest element of $|K^\times|$ that is smaller than $1$, that is, a uniformiser of $v$.
:::

In the discrete case $|K^\times|=\{|\pi|^n:n\in\mathbb{Z}\}$, every $x\in K^\times$ is $u\pi^n$ with $|u|=1$ and $|x|=|\pi|^n$, and the nonzero ideals of $\mathcal{O}$ are the ideals $\pi^n\mathcal{O}=\{x\in K:|x|\leq|\pi|^n\}$ with $n\geq0$, by {prf:ref}`thm-noetherian-valuation-rings`.

:::{prf:theorem} Ostrowski's theorem
:label: thm-ostrowski-rational-numbers

The absolute values on $\mathbb{Q}$ that are not trivial are $|\cdot|_\infty^s$ with $0<s\leq1$ and $|\cdot|_p^s$ with a prime number $p$ and $s>0$. The topologies defined by $|\cdot|_\infty$ and by $|\cdot|_p$ for the different prime numbers $p$ are pairwise different.
:::

:::{prf:proof}
For $0<s\leq1$ and positive real numbers $a,b$ we have $(\frac a{a+b})^s+(\frac b{a+b})^s\geq\frac a{a+b}+\frac b{a+b}=1$, and so $(a+b)^s\leq a^s+b^s$. Hence $|\cdot|_\infty^s$ is an absolute value. It is clear that $|\cdot|_p^s$ is one for all $s>0$. Let $|\cdot|$ be an absolute value on $\mathbb{Q}$ that is not trivial.

If $|\cdot|$ is non-Archimedean, then a corresponding valuation is equivalent to $v_p$ for some $p$, by {prf:ref}`cor-valuations-of-rational-numbers-and-functions`. So $|\cdot|=|\cdot|_p^s$ for some $s>0$, by {prf:ref}`prop-absolute-values-and-valuations`(4).

Now let $|\cdot|$ be Archimedean. Let $m,n\geq2$ and $t\geq1$ be integers. We write $m^t=a_0+a_1n+\cdots+a_rn^r$ with integers $0\leq a_i<n$ and $a_r\neq0$. Then $n^r\leq m^t$, so $r\leq tq$ with $q=\log m/\log n$. By the triangle inequality $|a_i|\leq a_i<n$, and so

$$
|m|^t\leq\sum_{i=0}^r|a_i||n|^i\leq(1+tq)\,n\max\{1,|n|\}^{tq}.
$$

We take $t$-th roots and let $t\to\infty$. This gives $|m|\leq\max\{1,|n|\}^q$. By {prf:ref}`prop-absolute-value-basics`(1) there is an integer $m\geq2$ with $|m|>1$, and it follows that $|n|>1$ for all $n\geq2$. So $|m|^{1/\log m}\leq|n|^{1/\log n}$ for all $m,n\geq2$, and by symmetry equality holds. Let $s=\log|n|/\log n$, which is
positive and does not depend on $n$. Then $|n|=n^s$ for all $n\geq1$, and $|x|=|x|_\infty^s$ for all $x\in\mathbb{Q}$. Since $2^s=|2|\leq|1|+|1|=2$, we have $s\leq1$.

For a prime number $p$ we have $|p|_p<1$, whereas $|p|_\infty>1$ and $|p|_q=1$ for all prime numbers $q\neq p$. So the last statement follows from {prf:ref}`prop-absolute-value-basics`(2).
:::

That every Archimedean absolute value on $\mathbb{Q}$ defines the usual topology is also a part of {prf:ref}`thm-archimedean-complete-fields`, which describes the complete fields with an Archimedean absolute value. The Archimedean absolute values that a number field gets from its embeddings into $\mathbb{C}$ are its infinite places ({prf:ref}`def-infinite-places`).

:::{prf:theorem} Absolute values of $k(X)$
:label: thm-absolute-values-rational-functions

Let $k$ be a field, and let $c>1$ be a real number.

1. For monic irreducible polynomials $P\in k[X]$ and nonzero $f\in k(X)$ let

   $$
   |f|_P=c^{-\deg(P)v_P(f)}\qquad\text{and}\qquad|f|_\infty=c^{-v_\infty(f)},
   $$

   and let $|0|_P=|0|_\infty=0$. So $|f|_\infty=c^{\deg f}$ for nonzero $f\in k[X]$. These are discrete non-Archimedean absolute values on $k(X)$ that are trivial on $k$. Every absolute value on $k(X)$ that is trivial on $k$ and not trivial is a power, with an exponent $s>0$, of exactly one of them.
1. If $k$ is an algebraic extension of a finite field, then every absolute value on $k(X)$ is trivial on $k$.

:::

:::{prf:proof}
(1) By {prf:ref}`cor-valuations-of-rational-numbers-and-functions` and {prf:ref}`prop-absolute-values-and-valuations` the maps are discrete absolute values. An absolute value on $k(X)$ that is trivial on $k$ is non-Archimedean by {prf:ref}`prop-absolute-value-basics`(1), since $|n\cdot1|\leq1$ for all integers $n$. If it is not trivial, then the corresponding
valuations are equivalent to exactly one of the valuations $v_P$ and $v_\infty$, and the statement follows from {prf:ref}`prop-absolute-values-and-valuations`(4).

(2) Every $x\in k^\times$ is in a finite subfield of $k$, by {prf:ref}`thm-finite-extensions`, so $x^n=1$ for some $n\geq1$. Then $|x|^n=1$ and $|x|=1$.
:::

:::{prf:proposition} Product formula
:label: prop-product-formula

1. Let $x\in\mathbb{Q}^\times$. Then $|x|_p=1$ for all but finitely many prime numbers $p$, and $|x|_\infty\prod_p|x|_p=1$.
1. Let $k$ be a field, and let $f\in k(X)^\times$. Then, with the absolute values of {prf:ref}`thm-absolute-values-rational-functions`, $|f|_P=1$ for all but finitely many monic irreducible polynomials $P\in k[X]$, and $|f|_\infty\prod_P|f|_P=1$.

:::

:::{prf:proof}
All terms are multiplicative in $x$ and $f$. So it is enough to consider the elements $-1$ and $q$, for prime numbers $q$, in (1), by {prf:ref}`thm-fundamental-theorem-arithmetic`, and the elements of $k^\times$ and the monic irreducible polynomials $Q$ in (2). For $-1$ and the elements of $k^\times$ all absolute values are $1$. For $q$ the only absolute values that are
not $1$ are $|q|_\infty=q$ and $|q|_q=1/q$, and for $Q$ they are $|Q|_\infty=c^{\deg Q}$ and $|Q|_Q=c^{-\deg Q}$.
:::

:::{prf:proposition} Fields with only trivial valuations
:label: prop-fields-with-only-trivial-valuations

For a field $K$ the following are equivalent:

1. $K$ is an algebraic extension of a finite field;
1. every valuation of $K$ is trivial;
1. every absolute value on $K$ is trivial.

If they do not hold, then there is a non-Archimedean absolute value on $K$ that is not trivial.
:::

:::{prf:proof}
(1)$\Rightarrow$(2),(3): Every $x\in K^\times$ lies in a finite subfield of $K$, by {prf:ref}`thm-finite-extensions`, so $x^n=1$ for some $n\geq1$. So $v(x)=0$ for every valuation $v$, by {prf:ref}`prop-elementary-valuation-rules`(1), and $|x|=1$ for every absolute value.

Now suppose that (1) does not hold. We show that $K$ is an algebraic extension of a field $K_0$ with a discrete valuation. By {prf:ref}`thm-extension-of-valuations`(1) and {prf:ref}`thm-algebraic-extensions-of-valuations`(3) this valuation extends to a valuation of $K$ of rank one, and {prf:ref}`prop-absolute-values-and-valuations` gives a non-Archimedean
absolute value on $K$ that is not trivial. So (2) and (3) do not hold, and the last statement is proved.

If $K$ is algebraic over its prime field, then this field is $\mathbb{Q}$, and we take $K_0=\mathbb{Q}$ with the valuation $v_2$. Otherwise let $t\in K$ be transcendental over the prime field. The union of a chain of subfields of $K$ over which $t$ is transcendental is a field of the same kind. So by {prf:ref}`thm-zorn-lemma`(2) there is a maximal subfield $E$ of $K$ such that $t$ is
transcendental over $E$. Let $K_0=E(t)$, with the valuation $v_t$ of {prf:ref}`cor-valuations-of-rational-numbers-and-functions`(2) for the irreducible polynomial $t$. Let $x\in K\setminus E$. Then $t$ is algebraic over $E(x)$. So there is a nonzero polynomial $g\in E[X,T]$ with $g(x,t)=0$. Since $t$ is transcendental over $E$, the polynomial $g(X,t)$ over $E(t)$ is not $0$. So $x$ is
algebraic over $E(t)$, and $K$ is algebraic over $K_0$.
:::

A field with a non-Archimedean absolute value is an ultrametric space, by {prf:ref}`ex-ultrametric-spaces`. So every point of a ball is a centre of the ball, two balls with a common point are nested, the balls of positive radius are open and closed ({prf:ref}`prop-ultrametric-balls`), and the field is totally disconnected ({prf:ref}`prop-ultrametric-topology`). In particular the
rings $\mathcal{O}$ are open and closed.

:::{prf:proposition} Convergence
:label: prop-non-archimedean-convergence

Let $K$ be a field with a non-Archimedean absolute value, and let $(x_n)_{n\geq0}$ be a sequence in $K$.

1. If $(x_n)$ converges to $x\neq0$, then $|x_n|=|x|$ for all sufficiently large $n$.
1. $(x_n)$ is a Cauchy sequence if and only if $|x_{n+1}-x_n|\to0$.
1. Let $K$ be complete. The series $\sum_{n=0}^\infty x_n$ converges if and only if $x_n\to0$. In this case the sum does not depend on the order of the terms, and $\bigl|\sum_{n=0}^\infty x_n\bigr|\leq\max_n|x_n|$.

:::

:::{prf:proof}
(1) If $|x_n-x|<|x|$, then $|x_n|=|x+(x_n-x)|=|x|$, by {prf:ref}`prop-elementary-valuation-rules`(2).

(2) If $|x_{n+1}-x_n|\leq\varepsilon$ for all $n\geq N$, then $|x_m-x_n|\leq\varepsilon$ for all $m\geq n\geq N$, because $x_m-x_n$ is the sum of the differences $x_{i+1}-x_i$ with $n\leq i<m$. The converse is clear.

(3) By (2) the partial sums $s_n$ form a Cauchy sequence if and only if $x_n\to0$. In this case let $s$ be the limit. We have $|s_n|\leq\max_i|x_i|$ for all $n$, and the inequality for $s$ follows, since the closed balls are closed. Let $\tau$ be a permutation of the indices, let $\varepsilon>0$, and let $N$ be such that $|x_i|\leq\varepsilon$ for all $i\geq N$. If $n\geq N$ is so
large that $\{0,\dots,N-1\}\subseteq\{\tau(0),\dots,\tau(n)\}$, then $\sum_{i\leq n}x_{\tau(i)}-s_n$ is a sum of terms $\pm x_i$ with $i\geq N$, and its absolute value is at most $\varepsilon$. So both series have the same sum.
:::

:::{prf:proposition} Completion
:label: prop-completion-value-group-residue-field

Let $K$ be a field with a non-Archimedean absolute value with valuation ring $\mathcal{O}$, and let $\widehat K$ be its completion.

1. The absolute value of $\widehat K$ is non-Archimedean, and $|\widehat K^\times|=|K^\times|$.
1. The valuation ring $\widehat{\mathcal{O}}$ of $\widehat K$ is the closure of $\mathcal{O}$.
1. For every nonzero $a\in\mathcal{O}$ the inclusion induces an isomorphism $\mathcal{O}/a\mathcal{O}\to\widehat{\mathcal{O}}/a\widehat{\mathcal{O}}$, and it also induces an isomorphism of the residue fields.

:::

:::{prf:proof}
(1) The first statement follows from {prf:ref}`prop-absolute-value-basics`(1). An element $x\neq0$ of $\widehat K$ is the limit of a sequence in $K$, and $|x|\in|K^\times|$ by {prf:ref}`prop-non-archimedean-convergence`(1).

(2) The ring $\widehat{\mathcal{O}}$ is closed and contains $\mathcal{O}$. Let $x\in\widehat{\mathcal{O}}$ and $0<\varepsilon\leq1$. There is $y\in K$ with $|x-y|<\varepsilon$, and $|y|\leq\max\{|x|,|x-y|\}\leq1$. So $y\in\mathcal{O}$.

(3) Let $x\in\widehat{\mathcal{O}}$. By (2) there is $y\in\mathcal{O}$ with $|x-y|\leq|a|$, so $x\in y+a\widehat{\mathcal{O}}$. So the first map is surjective. It is injective because $\mathcal{O}\cap a\widehat{\mathcal{O}}=\{x\in\mathcal{O}:|x|\leq|a|\}=a\mathcal{O}$. For the residue fields we choose $y\in\mathcal{O}$ with $|x-y|<1$ and note that an element of $\mathcal{O}$ is in the maximal ideal of $\widehat{\mathcal{O}}$ if and only if it is in that of
$\mathcal{O}$.
:::

:::{prf:theorem} Expansions in a uniformiser
:label: thm-uniformiser-expansions

Let $K$ be a field that is complete for a discrete non-Archimedean absolute value with valuation ring $\mathcal{O}$ and uniformiser $\pi$. Let $R\subseteq\mathcal{O}$ be a set that contains $0$ and exactly one element of every class of the residue field.

1. Every series $\sum_{i=m}^\infty a_i\pi^i$ with $m\in\mathbb{Z}$ and $a_i\in R$ converges in $K$. If $a_m\neq0$, then its sum has the absolute value $|\pi|^m$. Every $x\in K^\times$ is the sum of exactly one such series with $a_m\neq0$.
1. The canonical map from $\mathcal{O}$ to the inverse limit of the discrete rings $\mathcal{O}/\pi^n\mathcal{O}$ with $n\geq1$ is an isomorphism of rings and a homeomorphism.

:::

:::{prf:proof}
(1) We have $|a_i\pi^i|\leq|\pi|^i\to0$, so the series converges by {prf:ref}`prop-non-archimedean-convergence`(3). An element of $R$ that is not $0$ is not in the maximal ideal, so its absolute value is $1$. If $a_m\neq0$, then the first term has the absolute value $|\pi|^m$ and the sum of the others has a smaller one. So the sum has the absolute value $|\pi|^m$. If two different series, with the
first term at the same index $m$ and possibly $a_m=0$, had the same sum, let $a_i$ and $b_i$ be the first different coefficients. The difference of the sums is $(a_i-b_i)\pi^i$ plus an element of $\pi^{i+1}\mathcal{O}$, and $|a_i-b_i|=1$, because $a_i$ and $b_i$ are in different classes. So the difference has the absolute value $|\pi|^i$, a contradiction. This
proves the uniqueness, because $m$ is determined by $|x|=|\pi|^m$.

Let $x\in K^\times$ and $|x|=|\pi|^m$. We construct $a_m,a_{m+1},\dots$ in $R$ with $|x-\sum_{i=m}^na_i\pi^i|\leq|\pi|^{n+1}$ for all $n\geq m-1$. For $n=m-1$ this holds. If $a_m,\dots,a_n$ are given and $y=\pi^{-(n+1)}(x-\sum_{i=m}^na_i\pi^i)\in\mathcal{O}$, let $a_{n+1}$ be the element of $R$ in the class of $y$. Then
$|y-a_{n+1}|\leq|\pi|$, as required. So $x$ is the sum of the series, and $a_m\neq0$ because $|x|=|\pi|^m$.

(2) The map is a homomorphism of rings. Its kernel is the intersection of the ideals $\pi^n\mathcal{O}$, which is $0$. Let $(x_n+\pi^n\mathcal{O})_{n\geq1}$ be an element of the inverse limit. Then $x_{n+1}-x_n\in\pi^n\mathcal{O}$, so $(x_n)$ converges to an element $x$ of the closed set $\mathcal{O}$, by {prf:ref}`prop-non-archimedean-convergence`(2). Since $x_m-x_n\in\pi^n\mathcal{O}$ for
$m\geq n$, and $\pi^n\mathcal{O}$ is closed, $x-x_n\in\pi^n\mathcal{O}$. So the map is surjective. The ideals $\pi^n\mathcal{O}$ form a basis of neighbourhoods of $0$ in $\mathcal{O}$, and they correspond to the kernels of the projections to $\mathcal{O}/\pi^n\mathcal{O}$, which form a basis of neighbourhoods of $0$ in the inverse limit. So the map is a homeomorphism.
:::

:::{prf:example} Formal Laurent series
:label: ex-laurent-series-fields

Let $k$ be a field, and let $K$ be the completion of $k(X)$ for the absolute value $|\cdot|_X$ of {prf:ref}`thm-absolute-values-rational-functions`. By {prf:ref}`prop-completion-value-group-residue-field` it is a complete field with a discrete absolute value, $X$ is a uniformiser, and the residue field is isomorphic to $k$. We can take $R=k$ in {prf:ref}`thm-uniformiser-expansions`. So the elements of $K$ are the
sums of the series $\sum_{i=m}^\infty a_iX^i$ with $a_i\in k$, and they are added and multiplied like polynomials, since the partial sums converge. So $K$ is the field $k((X))$ of formal Laurent series, and its valuation ring is the ring $k[[X]]$ of formal power series. For a series $f\neq0$ the number $v_X(f)$ is the least index $i$ with $a_i\neq0$.
:::

:::{prf:theorem} Local compactness
:label: thm-compact-valuation-ring

Let $K$ be a field with a non-Archimedean absolute value that is not trivial, with valuation ring $\mathcal{O}$. The following are equivalent:

1. $K$ is locally compact;
1. $\mathcal{O}$ is compact;
1. $K$ is complete, the absolute value is discrete, and the residue field is finite.

:::

:::{prf:proof}
Let $\mathcal{M}$ be the maximal ideal of $\mathcal{O}$.

(1)$\Rightarrow$(2): A compact neighbourhood of $0$ contains the ball $a\mathcal{O}=\{x\in K:|x|\leq|a|\}$ for some $a\in K^\times$, because the absolute value is not trivial. This ball is closed, so it is compact, and so is its image $\mathcal{O}$ under the multiplication by $a^{-1}$.

(2)$\Rightarrow$(3): All closed balls $x+\mathcal{O}$ of radius $1$ are compact, so $K$ is complete by {prf:ref}`prop-compact-balls-complete`. The ring $\mathcal{O}$ is the disjoint union of the cosets of $\mathcal{M}$, which are open. So there are only finitely many, and the residue field is finite. Moreover $\mathcal{M}$ is closed in $\mathcal{O}$, and it is compact. It is the union of the
open sets $\{x\in K:|x|\leq r\}$ with $0<r<1$, so it is one of them, because they form a chain. Hence there is $r<1$ such that no element of $|K^\times|$ is between $r$ and $1$. The group $\Gamma=\{-\log|x|:x\in K^\times\}$ is a nonzero subgroup of $\mathbb{R}$ without elements in the interval between $0$ and $-\log r$. So any two different elements of $\Gamma$ have at least the distance $-\log r$, and there is a least positive element $\gamma$ of $\Gamma$. Then
$\Gamma=\mathbb{Z}\gamma$, because $\delta-n\gamma\in\Gamma$ is in the interval $[0,\gamma)$ for $\delta\in\Gamma$ and a suitable $n\in\mathbb{Z}$. So the absolute value is discrete.

(3)$\Rightarrow$(1): Let $\pi$ be a uniformiser. The ideal $\pi^n\mathcal{O}$ has finite index in $\mathcal{O}$ for all $n\geq0$: multiplication by $\pi^n$ induces an isomorphism of groups from $\mathcal{O}/\mathcal{M}$ to $\pi^n\mathcal{O}/\pi^{n+1}\mathcal{O}$. So $\mathcal{O}$ is a finite union of balls of radius $|\pi|^n$ for every $n$, and it is totally bounded. It is complete, as a closed subset of $K$
({prf:ref}`prop-complete-subspaces`). So $\mathcal{O}$ is compact by {prf:ref}`thm-compact-metric-spaces`. The sets $x+\pi^n\mathcal{O}$ are then compact, and they form a basis of neighbourhoods of $x$. So $K$ is locally compact.
:::

By {prf:ref}`thm-compact-valuation-ring` the field $k((X))$ is locally compact if and only if $k$ is finite. The fields $\mathbb{Q}_p$ of $p$-adic numbers, which are the topic of [](#sec-p-adic-numbers), are locally compact. These examples are also in {prf:ref}`thm-locally-compact-fields`, which describes the connected locally compact fields.

% history

Kürschák introduced the axioms for absolute values in a paper of 1913, with the $p$-adic absolute
values as an example (pp. 211–212 of {cite}`Kuerschak1913`). Ostrowski determined all absolute
values of $\mathbb{Q}$ in a paper that is dated April 1916 (Sections 3 and 4, pp. 273–277 of
{cite}`Ostrowski1916`). He also proved there that a field with an Archimedean absolute value is
isomorphic to a subfield of $\mathbb{C}$ with a power of the usual absolute value (p. 272 and
Section 8, pp. 282–284 of {cite}`Ostrowski1916`). In the same paper he distinguished Archimedean
and non-Archimedean absolute values (pp. 272–273 of {cite}`Ostrowski1916`), and for the latter he
passed to an additive notation by means of the logarithm (p. 274 of {cite}`Ostrowski1916`).
Roquette remarks that the minus sign is missing there (Section 2.2.3 of {cite}`Roquette2002`).

The proof of Ostrowski's theorem in the text, which compares the expansions of powers of one
integer in the base of another, is due to Artin, who simplified the argument of Ostrowski in a
paper of 1932 (pp. 157–158 of {cite}`Artin1932`). It is also in the books of Neukirch (Chapter II,
Proposition 3.7 of {cite}`Neukirch1999`) and Robert (Chapter 2, Section 2.4 of
{cite}`Robert2000`).

The product formula is in the book of Neukirch (Chapter II, Proposition 2.1 of
{cite}`Neukirch1999`). The statements on completions and expansions follow the books of Engler and
Prestel (Section 1.3 of {cite}`EnglerPrestel2005`) and Neukirch (Chapter II, Section 4 of
{cite}`Neukirch1999`), and the theorem on local compactness follows the book of Serre (Chapter II,
Section 1 of {cite}`Serre1979`), who assumes that the absolute value is discrete.

% formalisation-note

The passage between non-Archimedean absolute values and valuations is in Mathlib in
`Mathlib/Topology/Algebra/Valued/NormedValued.lean` by María Inés de Frutos-Fernández and Filippo A.
E. Nuccio. Ostrowski's theorem is in `Mathlib/NumberTheory/Ostrowski.lean` by David Kurniadi Angdinata,
Fabrizio Barroero, Laura Capuano, Nirvana Coppola, María Inés de Frutos-Fernández, Sam van Gool, Silvain
Rideau-Kikuchi, Amos Turchet, and Francesco Veneziano, and the corresponding theorem for rational functions in
`Mathlib/NumberTheory/RatFunc/Ostrowski.lean` by María Inés de Frutos-Fernández and Xavier
Généreux. The product formula is proved for number fields in
`Mathlib/NumberTheory/NumberField/ProductFormula.lean` by Fabrizio Barroero. The completion of a field with
a valuation is treated in `Mathlib/Topology/Algebra/Valued/ValuedField.lean` by Patrick Massot, the compact
valuation rings in `Mathlib/Topology/Algebra/Valued/LocallyCompact.lean` by Yakov Pechersky, and the Laurent
series in `Mathlib/RingTheory/LaurentSeries.lean` by Aaron Anderson, María Inés de Frutos-Fernández,
and Filippo A. E. Nuccio.

The additive valuation of an absolute value is in Tau Ceti, in
`TauCeti/RingTheory/Valuation/NormNormalization.lean` by the Tau Ceti contributors. The following files are
by the same contributors. The product formula for function fields in one variable is in
`TauCeti/FieldTheory/FunctionField/Divisor/ProductFormula.lean`, and the formula for rational functions is a
case of it. The isomorphism of the residue fields of a field and its completion is in
`TauCeti/Topology/Algebra/ValuativeRel/Completion.lean`, and the completeness of the valuation ring for the
powers of a uniformiser is in `TauCeti/Topology/Algebra/Valued/NormedValued.lean`. That a field with only
trivial valuations is an algebraic extension of a finite field follows from
`TauCeti/RingTheory/Valuation/ZariskiRiemann.lean` and
`TauCeti/RingTheory/Valuation/ValuationSubring.lean`. The expansions in
{prf:ref}`thm-uniformiser-expansions`(1), and the statements on absolute values in
{prf:ref}`prop-fields-with-only-trivial-valuations`, were not found in Mathlib or Tau Ceti.
