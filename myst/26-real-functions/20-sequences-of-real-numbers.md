(sec-sequences-of-real-numbers)=
# Sequences of real numbers

A sequence of real numbers has the limit $\ell$ if, however small a tolerance is prescribed, all its terms from some index on differ from $\ell$ by less than the tolerance. Continuity, derivatives, integrals, and sums of series are defined or computed with limits of this kind.

For example, let $a_n=\frac{2n^2-1}{n^2+n+1}$. The values $a_{10}=\frac{199}{111}\approx1.793$ and $a_{100}=\frac{19999}{10101}\approx1.980$ suggest that the limit is $2$. Indeed $2-a_n=\frac{2n+3}{n^2+n+1}$, and for $n\geq1$ this number is positive and smaller than $\frac{5n}{n^2}=\frac5n$. So if $\varepsilon>0$ is the tolerance and $N$ is an integer with $N\geq\frac5\varepsilon$, then $|a_n-2|<\varepsilon$ for all $n\geq N$. For $\varepsilon=\frac1{100}$ this gives $N=500$. The smallest possible $N$ is $201$ in this case, because $\frac{2n+3}{n^2+n+1}<\frac1{100}$ means that $n^2-199n-299>0$. The definition only asks that some $N$ exists, and a rough estimate is usually the quickest way to find one.

This page contains

* the definition of limits ({prf:ref}`def-limit-real-sequence`), with the sequences of powers as an example ({prf:ref}`ex-powers-of-a-number`);
* the rules for limits and the order ({prf:ref}`prop-limits-and-order`), for sums, products, and quotients ({prf:ref}`thm-algebra-of-limits`), and for infinite limits ({prf:ref}`prop-rules-infinite-limits`), with examples ({prf:ref}`ex-limits-of-quotients`);
* the theorems that find limits from the completeness of the real line: monotone sequences ({prf:ref}`thm-monotone-sequences`), nested intervals ({prf:ref}`thm-nested-intervals`), the Bolzano–Weierstrass theorem ({prf:ref}`thm-bolzano-weierstrass-sequences`), and Cauchy's criterion ({prf:ref}`thm-cauchy-criterion-sequences`);
* the limit superior and the limit inferior ({prf:ref}`prop-limsup-sequences`);
* the number $e$ ({prf:ref}`thm-number-e`), the exponential function as a limit of powers ({prf:ref}`thm-exponential-limit`), and the comparison of logarithms, powers, exponentials, and factorials ({prf:ref}`prop-growth-of-sequences`);
* the Stolz–Cesàro theorem on quotients of differences and on means ({prf:ref}`thm-stolz-cesaro`);
* Heron's iteration for square roots ({prf:ref}`ex-heron-iteration`).

All results rest on the completeness of the real line: every nonempty set of real numbers that has an upper bound has a least one, its supremum. In the words of {prf:ref}`def-complete-linear-order`, the real line is Dedekind complete ({prf:ref}`ex-complete-linear-orders`). One consequence is used all the time: for every real number $x$ there is a natural number $n>x$. Otherwise $\mathbb{N}$ would have a supremum $s$. Then $s-1$ would not be an upper bound, so there would be $n\in\mathbb{N}$ with $n>s-1$, and $n+1>s$ would be a natural number. In particular, for every $\varepsilon>0$ there is an integer $n\geq1$ with $\frac1n<\varepsilon$.

As usual, a sequence $(a_n)$ of real numbers assigns a real number $a_n$ to every natural number $n$, or to every integer $n$ from some index on. A property of $n$ holds *for all large $n$* if there is $N\in\mathbb{N}$ such that it holds for all $n\geq N$. If two properties hold for all large $n$, then they hold together for all large $n$: take the larger of the two indices $N$. A sequence is increasing if $a_n\leq a_{n+1}$ for all $n$, and strictly increasing if $a_n<a_{n+1}$ for all $n$.

:::{prf:definition} Limit of a sequence of real numbers
:label: def-limit-real-sequence

Let $(a_n)$ be a sequence of real numbers.

1. A real number $\ell$ is a *limit* of $(a_n)$, and the sequence *converges* to $\ell$, if for every $\varepsilon>0$ there is $N\in\mathbb{N}$ such that $|a_n-\ell|<\varepsilon$ for all $n\geq N$. We write $a_n\to\ell$ or $\lim_{n\to\infty}a_n=\ell$.
1. The sequence *tends to $\infty$* if for every $c\in\mathbb{R}$ there is $N\in\mathbb{N}$ such that $a_n>c$ for all $n\geq N$. It *tends to $-\infty$* if for every $c\in\mathbb{R}$ there is $N\in\mathbb{N}$ such that $a_n<c$ for all $n\geq N$. We write $a_n\to\infty$ and $a_n\to-\infty$, and we say that the sequence has the limit $\infty$ or $-\infty$ in $[-\infty,\infty]$.
1. The sequence *converges* if it converges to some real number. Otherwise it *diverges*.
1. The sequence is *bounded above* if there is $c\in\mathbb{R}$ with $a_n\leq c$ for all $n$, *bounded below* if there is $c\in\mathbb{R}$ with $a_n\geq c$ for all $n$, and *bounded* if it is both, that is, if there is $c\in\mathbb{R}$ with $|a_n|\leq c$ for all $n$.
1. A *subsequence* of $(a_n)$ is a sequence $(a_{n_k})_{k\in\mathbb{N}}$ in which $n_0<n_1<n_2<\cdots$ is a strictly increasing sequence of indices.

:::

So a sequence that tends to $\infty$ diverges, although it has a limit in $[-\infty,\infty]$. These are the limits of the map $n\mapsto a_n$ in the topological space $[-\infty,\infty]$ along the filter of the sets that contain all large $n$ ({prf:ref}`def-filter-convergence` and {prf:ref}`thm-extended-real-topology`).

:::{prf:example} Powers of a number
:label: ex-powers-of-a-number

*Bernoulli's inequality* says that $(1+h)^n\geq1+nh$ for every real number $h\geq-1$ and every $n\in\mathbb{N}$. For $n=0$ there is equality, and if the inequality holds for $n$, then
$$
(1+h)^{n+1}\geq(1+nh)(1+h)=1+(n+1)h+nh^2\geq1+(n+1)h.
$$
The last step also shows that the inequality is strict if $h\neq0$ and $n\geq2$.

Let $q$ be a real number. If $q>1$, then $q^n\geq1+n(q-1)$, and so $q^n\to\infty$. If $0<|q|<1$, let $\frac1{|q|}=1+h$ with $h>0$. Then $|q^n|\leq\frac1{1+nh}<\frac1{nh}$ for $n\geq1$, and $\frac1{nh}\leq\varepsilon$ if $n\geq\frac1{\varepsilon h}$. So $q^n\to0$ if $|q|<1$, and the limit is $1$ if $q=1$.

If $q\leq-1$, the sequence $(q^n)$ has no limit in $[-\infty,\infty]$. It has terms $\geq1$ and terms $\leq-1$ with arbitrarily large indices, so it does not tend to $\infty$ or to $-\infty$. Let $\ell$ be a real number with $|q^n-\ell|<1$ for all large $n$. Then $|q^n-q^{n+1}|<2$ for all large $n$, but $|q^n-q^{n+1}|=|q|^n(1+|q|)\geq2$, a contradiction.
:::

:::{prf:proposition} Limits and the order
:label: prop-limits-and-order

Let $(a_n)$, $(b_n)$, and $(c_n)$ be sequences of real numbers, and let $\ell,m\in[-\infty,\infty]$.

1. We have $a_n\to\ell$ if and only if every real number $c<\ell$ satisfies $a_n>c$ for all large $n$, and every real number $c>\ell$ satisfies $a_n<c$ for all large $n$. In particular, if $a_n\to\ell$ and $\ell>0$, then $a_n>0$ for all large $n$.
1. A sequence has at most one limit in $[-\infty,\infty]$.
1. If $a_n\to\ell$, then every subsequence of $(a_n)$ has the limit $\ell$, and so does every sequence that differs from $(a_n)$ only in finitely many terms.
1. A convergent sequence is bounded.
1. If $a_n\to\ell$ and $b_n\to m$, and $a_n\leq b_n$ for infinitely many $n$, then $\ell\leq m$.
1. (Squeeze theorem) If $a_n\leq b_n\leq c_n$ for all large $n$, and $(a_n)$ and $(c_n)$ have the same limit $\ell$, then $b_n\to\ell$. If $a_n\leq b_n$ for all large $n$ and $a_n\to\infty$, then $b_n\to\infty$.

:::

:::{prf:proof}
(1) Let $\ell$ be real. The inequality $|a_n-\ell|<\varepsilon$ means that $\ell-\varepsilon<a_n<\ell+\varepsilon$, and the numbers $\ell-\varepsilon$ and $\ell+\varepsilon$ with $\varepsilon>0$ are the real numbers $c<\ell$ and the real numbers $c>\ell$. This gives the claim. If $\ell=\infty$, then every real number is smaller than $\ell$ and none is greater, and the claim is the definition of $a_n\to\infty$. The case $\ell=-\infty$ is the same. If $\ell>0$, take $c=0$.

(2) Suppose that $\ell<m$ are limits of $(a_n)$. There is a real number $c$ with $\ell<c<m$, and (1) gives $a_n<c$ and $a_n>c$ for all large $n$. This is impossible.

(3) A strictly increasing sequence of natural numbers satisfies $n_k\geq k$, by induction on $k$. So a property that holds for all $n\geq N$ holds for $n_k$ if $k\geq N$. The second claim is clear, because a limit depends only on the terms with large indices.

(4) Let $a_n\to\ell$ with $\ell\in\mathbb{R}$. There is $N$ with $|a_n|<|\ell|+1$ for $n\geq N$. So $|a_n|$ is at most the largest of $|\ell|+1$ and the finitely many numbers $|a_n|$ with $n<N$.

(5) Suppose that $m<\ell$, and let $c$ be a real number with $m<c<\ell$. By (1) we have $b_n<c<a_n$ for all large $n$, so $a_n\leq b_n$ for at most finitely many $n$.

(6) If $c<\ell$ is real, then $b_n\geq a_n>c$ for all large $n$ by (1). If $c>\ell$ is real, then $b_n\leq c_n<c$ for all large $n$. So $b_n\to\ell$ by (1). In the second claim there is no real number $c>\ell$, and the first half of the argument is enough.
:::

In (5) strict inequalities may become equalities: $0<\frac1n$ for all $n\geq1$, and both sides have the limit $0$. Item (6) is a special case of {prf:ref}`thm-squeeze`.

:::{prf:theorem} Algebra of limits
:label: thm-algebra-of-limits

Let $(a_n)$ and $(b_n)$ be sequences of real numbers with $a_n\to a$ and $b_n\to b$, where $a,b\in\mathbb{R}$.

1. If $a=0$ and $(c_n)$ is a bounded sequence, then $a_nc_n\to0$.
1. We have $a_n+b_n\to a+b$, and $ca_n\to ca$ for every $c\in\mathbb{R}$.
1. We have $a_nb_n\to ab$.
1. If $b\neq0$, then $b_n\neq0$ for all large $n$, and $\frac{a_n}{b_n}\to\frac ab$.
1. We have $|a_n|\to|a|$.

:::

:::{prf:proof}
We use several times that $x_n\to x$ if and only if $x_n-x\to0$. Let $\varepsilon>0$.

(1) Let $C>0$ with $|c_n|\leq C$ for all $n$. For all large $n$ we have $|a_n|<\frac\varepsilon C$, and so $|a_nc_n|<\varepsilon$.

(2) For all large $n$ we have $|a_n-a|<\frac\varepsilon2$ and $|b_n-b|<\frac\varepsilon2$, and then $|(a_n+b_n)-(a+b)|\leq|a_n-a|+|b_n-b|<\varepsilon$. Since $ca_n-ca=(a_n-a)c$, the second claim follows from (1) with $c_n=c$.

(3) We have $a_nb_n-ab=(a_n-a)b_n+a(b_n-b)$. The sequence $(b_n)$ is bounded by {prf:ref}`prop-limits-and-order` (4), so both terms tend to $0$ by (1), and their sum tends to $0$ by (2).

(4) For all large $n$ we have $|b_n-b|<\frac{|b|}2$, and so $|b_n|\geq|b|-|b_n-b|>\frac{|b|}2$. For these $n$
$$
\Bigl|\frac1{b_n}-\frac1b\Bigr|=\frac{|b-b_n|}{|b_n|\,|b|}\leq\frac2{|b|^2}|b_n-b|,
$$
and the right-hand side tends to $0$. So $\frac1{b_n}\to\frac1b$, and the claim follows from (3).

(5) We have $\bigl||a_n|-|a|\bigr|\leq|a_n-a|$.
:::

:::{prf:proposition} Rules for infinite limits and indeterminate forms
:label: prop-rules-infinite-limits

Let $(a_n)$ and $(b_n)$ be sequences of real numbers.

1. If $a_n\to\infty$ and $(b_n)$ is bounded below, then $a_n+b_n\to\infty$.
1. If $a_n\to\infty$ and there is $c>0$ with $b_n\geq c$ for all large $n$, then $a_nb_n\to\infty$. The second condition holds if $b_n\to b$ with $0<b\leq\infty$.
1. If $|a_n|\to\infty$ and $(b_n)$ is bounded, then $a_n\neq0$ for all large $n$, and $\frac{b_n}{a_n}\to0$. If $a_n\to0$ and $a_n>0$ for all large $n$, then $\frac1{a_n}\to\infty$.
1. (Indeterminate forms) For every $\ell\in[-\infty,\infty]$ there are sequences with $a_n\to\infty$, $b_n\to\infty$, and $a_n-b_n\to\ell$. For every $\ell\in[0,\infty]$ there are sequences of positive numbers with $a_n\to0$, $b_n\to\infty$, and $a_nb_n\to\ell$; with $a_n\to\infty$, $b_n\to\infty$, and $\frac{a_n}{b_n}\to\ell$; and with $a_n\to0$, $b_n\to0$, and $\frac{a_n}{b_n}\to\ell$. In each of the four cases there are also sequences for which the difference, the product, or the quotient has no limit in $[-\infty,\infty]$.

:::

:::{prf:proof}
(1) Let $b_n\geq m$ for all $n$, and let $c\in\mathbb{R}$. For all large $n$ we have $a_n>c-m$, and then $a_n+b_n>c$.

(2) Let $d>0$. For all large $n$ we have $a_n>\frac dc$ and $b_n\geq c$, and then $a_nb_n>d$. If $b_n\to b$ with $0<b\leq\infty$, let $c$ be a real number with $0<c<b$ and apply {prf:ref}`prop-limits-and-order` (1).

(3) Let $|b_n|\leq C$ with $C>0$, and let $\varepsilon>0$. For all large $n$ we have $|a_n|>\frac C\varepsilon$, and then $|\frac{b_n}{a_n}|<\varepsilon$. In the second claim let $c>0$. For all large $n$ we have $0<a_n<\frac1c$, and then $\frac1{a_n}>c$.

(4) Let $n\geq1$. For the difference take $b_n=n$ and $a_n=n+\ell$ if $\ell$ is real, $b_n=n$ and $a_n=2n$ if $\ell=\infty$, and $b_n=2n$ and $a_n=n$ if $\ell=-\infty$. With $b_n=n$ and $a_n=n+(-1)^n$ the difference $(-1)^n$ has no limit ({prf:ref}`ex-powers-of-a-number`).

For the product take $a_n=\frac\ell n$ and $b_n=n$ if $0<\ell<\infty$, $a_n=\frac1{n^2}$ and $b_n=n$ if $\ell=0$, and $a_n=\frac1n$ and $b_n=n^2$ if $\ell=\infty$. With $a_n=\frac{2+(-1)^n}n$ and $b_n=n$ the product $2+(-1)^n$ has no limit.

The product $a_nb_n$ of each of these pairs is also the quotient of $b_n$ and $\frac1{a_n}$, which both tend to $\infty$, and the quotient of $a_n$ and $\frac1{b_n}$, which both tend to $0$, by (3).
:::

The rules with other signs follow by passing to $(-a_n)$ or to $(-b_n)$. So the expressions $\infty-\infty$, $0\cdot\infty$, $\frac\infty\infty$, and $\frac00$ have no value that the rules for limits could use, and each such limit has to be computed by itself. The sums and products of extended real numbers are treated on [](#sec-extended-real-numbers).

:::{prf:example} Limits of quotients
:label: ex-limits-of-quotients

1. Let $P$ and $Q$ be polynomials of degrees $p$ and $q$ with leading coefficients $a$ and $b$. We divide the numerator by $n^p$ and the denominator by $n^q$. Since $\frac1{n^k}\to0$ for every integer $k\geq1$, {prf:ref}`thm-algebra-of-limits` gives $\frac{P(n)}{n^p}\to a$ and $\frac{Q(n)}{n^q}\to b$, and
$$
\frac{P(n)}{Q(n)}=n^{p-q}\,c_n\qquad\text{with }c_n\to\frac ab\neq0.
$$
   So the quotient has the limit $\frac ab$ if $p=q$, the limit $0$ if $p<q$, and, by {prf:ref}`prop-rules-infinite-limits` (2), the limit $\infty$ or $-\infty$ if $p>q$, with the sign of $\frac ab$.
1. The difference $\sqrt{n^2+n}-n$ is of the form $\infty-\infty$. For $n\geq1$ we multiply and divide it by the sum and get
$$
\sqrt{n^2+n}-n=\frac{n}{\sqrt{n^2+n}+n}=\frac1{\sqrt{1+\frac1n}+1}.
$$
   Since $1\leq\sqrt{1+\frac1n}\leq1+\frac1n$, the root tends to $1$ by {prf:ref}`prop-limits-and-order` (6), and the difference tends to $\frac12$.

:::

:::{prf:theorem} Monotone sequences
:label: thm-monotone-sequences

Let $(a_n)$ be an increasing sequence of real numbers.

1. If $(a_n)$ is bounded above, then it converges to $\sup\{a_n:n\in\mathbb{N}\}$.
1. If $(a_n)$ is not bounded above, then $a_n\to\infty$.

In the same way a decreasing sequence converges to the infimum of its terms if it is bounded below, and tends to $-\infty$ otherwise. So every monotone sequence has a limit in $[-\infty,\infty]$.
:::

:::{prf:proof}
(1) The supremum $s$ exists by the completeness of $\mathbb{R}$ ({prf:ref}`ex-complete-linear-orders`). Let $\varepsilon>0$. Then $s-\varepsilon$ is not an upper bound, so there is $N$ with $a_N>s-\varepsilon$. For $n\geq N$ we have $s-\varepsilon<a_N\leq a_n\leq s$, and so $|a_n-s|<\varepsilon$.

(2) Let $c\in\mathbb{R}$. There is $N$ with $a_N>c$, and $a_n\geq a_N>c$ for all $n\geq N$.

If $(a_n)$ is decreasing, then $(-a_n)$ is increasing, and the supremum of the numbers $-a_n$ is $-\inf\{a_n:n\in\mathbb{N}\}$.
:::

The general form for monotone nets in ordered spaces is {prf:ref}`thm-monotone-convergence`.

:::{prf:theorem} Nested intervals
:label: thm-nested-intervals

Let $I_n=[a_n,b_n]$ with $a_n\leq b_n$ be closed bounded intervals with $I_{n+1}\subseteq I_n$ for all $n\in\mathbb{N}$.

1. The intersection of the intervals $I_n$ is the interval $[\sup_na_n,\inf_nb_n]$, which is not empty.
1. If $b_n-a_n\to0$, then the intersection consists of a single point $x$, and every sequence $(x_n)$ with $x_n\in I_n$ for all $n$ converges to $x$.

:::

:::{prf:proof}
(1) For $m,n\in\mathbb{N}$ and $k=m+n$ we have $a_m\leq a_k\leq b_k\leq b_n$. So every $b_n$ is an upper bound of the set of the numbers $a_m$. Its supremum $s$ exists, and $s\leq b_n$ for every $n$. So $s$ is a lower bound of the set of the numbers $b_n$, and its infimum $t$ satisfies $s\leq t$. A real number $x$ lies in all $I_n$ if and only if $a_n\leq x\leq b_n$ for all $n$, that is, if and only if $s\leq x\leq t$.

(2) We have $0\leq t-s\leq b_n-a_n$ for all $n$, and so $t-s\leq0$ by {prf:ref}`prop-limits-and-order` (5). So $s=t$. Let $x=s$ and $x_n\in I_n$. Then $|x_n-x|\leq b_n-a_n$, and $x_n\to x$.
:::

The intervals have to be closed and bounded. The intervals $(0,\frac1n)$ with $n\geq1$ are nested, and so are the intervals $[n,\infty)$, but in both cases the intersection is empty.

:::{prf:theorem} Bolzano–Weierstrass theorem
:label: thm-bolzano-weierstrass-sequences

Let $(a_n)$ be a sequence of real numbers.

1. It has a monotone subsequence.
1. If it is bounded, it has a convergent subsequence.
1. It has a subsequence with a limit in $[-\infty,\infty]$.
1. Let $\ell\in[-\infty,\infty]$. If every subsequence of $(a_n)$ that has a limit in $[-\infty,\infty]$ has the limit $\ell$, then $a_n\to\ell$.

:::

:::{prf:proof}
(1) Call an index $n$ a peak if $a_m\leq a_n$ for all $m>n$. If there are infinitely many peaks $n_0<n_1<\cdots$, then $a_{n_0}\geq a_{n_1}\geq\cdots$, and $(a_{n_k})$ is decreasing. Otherwise there is $n_0$ such that no $n\geq n_0$ is a peak. If $n_k\geq n_0$ is chosen, it is not a peak, so there is $n_{k+1}>n_k$ with $a_{n_{k+1}}>a_{n_k}$. This gives an increasing subsequence.

(2) and (3) follow from (1) and {prf:ref}`thm-monotone-sequences`, because a subsequence of a bounded sequence is bounded.

(4) Suppose that $(a_n)$ does not have the limit $\ell$. By {prf:ref}`prop-limits-and-order` (1) there is a real number $c$ such that $c<\ell$ and $a_n\leq c$ for infinitely many $n$, or $c>\ell$ and $a_n\geq c$ for infinitely many $n$. In the first case these terms form a subsequence, which has by (3) a subsequence with a limit $m\in[-\infty,\infty]$. Then $m\leq c<\ell$ by {prf:ref}`prop-limits-and-order` (5). This is also a subsequence of $(a_n)$, in contradiction to the hypothesis. The second case is the same.
:::

For example, $a_n=\sin n$ is a bounded sequence, so it has convergent subsequences, although the theorem does not say how to find one. {prf:ref}`prop-bounded-sequences` is the corresponding statement for metric spaces in which closed balls are compact.

:::{prf:theorem} Cauchy's criterion
:label: thm-cauchy-criterion-sequences

Let $(a_n)$ be a sequence of real numbers.

1. The sequence converges if and only if for every $\varepsilon>0$ there is $N\in\mathbb{N}$ such that $|a_m-a_n|<\varepsilon$ for all $m,n\geq N$.
1. Let $C\geq0$ and $0\leq q<1$ be real numbers with $|a_{n+1}-a_n|\leq Cq^n$ for all $n\in\mathbb{N}$. Then $(a_n)$ converges, and its limit $\ell$ satisfies $|a_n-\ell|\leq\frac{Cq^n}{1-q}$ for all $n\in\mathbb{N}$.

:::

:::{prf:proof}
(1) Let $a_n\to\ell$ and $\varepsilon>0$. There is $N$ with $|a_n-\ell|<\frac\varepsilon2$ for $n\geq N$, and so $|a_m-a_n|\leq|a_m-\ell|+|\ell-a_n|<\varepsilon$ for $m,n\geq N$.

Conversely, let the condition hold. With $\varepsilon=1$ it gives $N$ such that $|a_n|<|a_N|+1$ for all $n\geq N$. So the sequence is bounded, and by {prf:ref}`thm-bolzano-weierstrass-sequences` (2) a subsequence $(a_{n_k})$ converges to some $\ell\in\mathbb{R}$. Let $\varepsilon>0$, and let $N$ be such that $|a_m-a_n|<\frac\varepsilon2$ for all $m,n\geq N$. There is $k\geq N$ with $|a_{n_k}-\ell|<\frac\varepsilon2$, and $n_k\geq k\geq N$. So $|a_n-\ell|\leq|a_n-a_{n_k}|+|a_{n_k}-\ell|<\varepsilon$ for all $n\geq N$.

(2) For $m>n$ we have
$$
|a_m-a_n|\leq\sum_{k=n}^{m-1}|a_{k+1}-a_k|\leq C\sum_{k=n}^{m-1}q^k=C\,\frac{q^n-q^m}{1-q}\leq\frac{Cq^n}{1-q}.
$$
The right-hand side tends to $0$ as $n\to\infty$ by {prf:ref}`ex-powers-of-a-number`, so the condition of (1) holds, and the sequence has a limit $\ell$. For fixed $n$ and $m\to\infty$ we get $|\ell-a_n|\leq\frac{Cq^n}{1-q}$ by {prf:ref}`thm-algebra-of-limits` and {prf:ref}`prop-limits-and-order` (5).
:::

It is not enough that the distance of neighbouring terms tends to $0$. For $a_n=\sqrt n$ we have $a_{n+1}-a_n=\frac1{\sqrt{n+1}+\sqrt n}\to0$, but $a_n\to\infty$. Sequences with the property in (1) are called Cauchy sequences, in every metric space, and the spaces in which they all converge are the complete ones ([](#sec-complete-metric-spaces)).

The *limit superior* and the *limit inferior* of a sequence $(a_n)$ of real numbers are the elements
$$
\limsup_{n\to\infty}a_n=\inf_{n}\,\sup_{m\geq n}a_m,\qquad\liminf_{n\to\infty}a_n=\sup_{n}\,\inf_{m\geq n}a_m
$$
of $[-\infty,\infty]$ ({prf:ref}`def-limit-superior`). Since $\sup_m(-a_m)=-\inf_ma_m$, we have $\liminf_na_n=-\limsup_n(-a_n)$.

:::{prf:proposition} Limit superior and limit inferior of a sequence
:label: prop-limsup-sequences

Let $(a_n)$ be a sequence of real numbers, $u$ its limit superior, and $l$ its limit inferior.

1. Every real number $c>u$ satisfies $a_n<c$ for all large $n$, and every real number $c<u$ satisfies $a_n>c$ for infinitely many $n$. No other element of $[-\infty,\infty]$ has these two properties.
1. There are subsequences of $(a_n)$ with the limits $u$ and $l$. If a subsequence has the limit $x\in[-\infty,\infty]$, then $l\leq x\leq u$.
1. The sequence has the limit $\ell\in[-\infty,\infty]$ if and only if $l=\ell=u$.
1. If $a_n\leq b_n$ for all large $n$, then $\limsup_na_n\leq\limsup_nb_n$ and $\liminf_na_n\leq\liminf_nb_n$.

:::

:::{prf:proof}
(1) Let $s_n=\sup_{m\geq n}a_m$, so that $u=\inf_ns_n$. If $c>u$, there is $n$ with $s_n<c$, and then $a_m<c$ for all $m\geq n$. If $c<u$, then $c<s_n$ for every $n$, so for every $n$ there is $m\geq n$ with $a_m>c$. Suppose that $u<u'$ both have the two properties, and let $c$ be a real number with $u<c<u'$. Then $a_n<c$ for all large $n$, and $a_n>c$ for infinitely many $n$, a contradiction.

(2) If $u=-\infty$, then $a_n\to-\infty$ by (1). Let $u>-\infty$. Let $c_k=u-\frac1{k+1}$ if $u$ is real, and $c_k=k$ if $u=\infty$. By (1) we can choose $n_0<n_1<\cdots$ with $a_{n_k}>c_k$ for all $k$. Every real number $c<u$ satisfies $c_k>c$ for all large $k$, and every real number $c>u$ satisfies $a_{n_k}<c$ for all large $k$ by (1). So $a_{n_k}\to u$ by {prf:ref}`prop-limits-and-order` (1). If a subsequence has a limit $x$ and $c>u$ is real, then $x\leq c$ by (1) and {prf:ref}`prop-limits-and-order` (5). So $x\leq u$. The claims on $l$ follow by passing to $(-a_n)$.

(3) If $a_n\to\ell$, then every subsequence has the limit $\ell$, and $l=\ell=u$ by (2). Conversely, let $l=\ell=u$. By (1), applied to $(a_n)$ and to $(-a_n)$, we have $a_n<c$ for all large $n$ if $c>\ell$, and $a_n>c$ for all large $n$ if $c<\ell$. So $a_n\to\ell$.

(4) Suppose that $\limsup_nb_n<\limsup_na_n$, and let $c$ be a real number between them. By (1) we have $a_n\leq b_n<c$ for all large $n$ and $a_n>c$ for infinitely many $n$, a contradiction. The second claim follows with the sequences $(-b_n)$ and $(-a_n)$.
:::

For example, the sequence $a_n=(-1)^n\bigl(1+\frac1n\bigr)$ with $n\geq1$ has the limit superior $1$ and the limit inferior $-1$, and neither is the supremum $\frac32$ or the infimum $-2$ of its terms. {prf:ref}`thm-limsup-cluster-points` contains (1)–(3) for filters in complete linear orders, and {prf:ref}`thm-limsup-sums-products` treats sums and products.

:::{prf:theorem} The number $e$
:label: thm-number-e

For $n\geq1$ let $x_n=\bigl(1+\frac1n\bigr)^n$ and $y_n=\bigl(1+\frac1n\bigr)^{n+1}$, and let $s_n=\sum_{k=0}^n\frac1{k!}$.

1. The sequence $(x_n)$ is strictly increasing, the sequence $(y_n)$ is strictly decreasing, and both converge to the same number. It is denoted by $e$, and $x_n<e<y_n$ for all $n\geq1$.
1. We have $s_n\to e$, and $0<e-s_n<\frac1{n!\,n}$ for all $n\geq1$.
1. The number $e$ is irrational.
1. We have $e=\exp(1)$, where $\exp$ is the exponential function ({prf:ref}`def-banach-exponential`).

:::

:::{prf:proof}
(1) Let $n\geq2$. We use Bernoulli's inequality in its strict form ({prf:ref}`ex-powers-of-a-number`). Since $y_{n-1}=\bigl(\frac n{n-1}\bigr)^n=\frac n{n-1}\,x_{n-1}$,
$$
\begin{aligned}
\frac{x_n}{x_{n-1}}&=\frac n{n-1}\Bigl(\frac{n+1}n\cdot\frac{n-1}n\Bigr)^n=\frac n{n-1}\Bigl(1-\frac1{n^2}\Bigr)^n>\frac n{n-1}\Bigl(1-\frac1n\Bigr)=1,\\
\frac{y_{n-1}}{y_n}&=\frac n{n+1}\Bigl(\frac n{n-1}\cdot\frac n{n+1}\Bigr)^n=\frac n{n+1}\Bigl(1+\frac1{n^2-1}\Bigr)^n\\
&>\frac n{n+1}\Bigl(1+\frac n{n^2-1}\Bigr)>\frac n{n+1}\Bigl(1+\frac1n\Bigr)=1.
\end{aligned}
$$
So $(x_n)$ is strictly increasing and $(y_n)$ is strictly decreasing. Since $x_n<y_n\leq y_1=4$, the sequence $(x_n)$ converges by {prf:ref}`thm-monotone-sequences`. Let $e$ be its limit. Then $y_n=x_n\bigl(1+\frac1n\bigr)\to e$ by {prf:ref}`thm-algebra-of-limits`. Since $e$ is the supremum of the numbers $x_n$ and the infimum of the numbers $y_n$, we have $x_n<x_{n+1}\leq e\leq y_{n+1}<y_n$.

(2) By the binomial theorem
$$
x_n=\sum_{k=0}^n\binom nk\frac1{n^k}=\sum_{k=0}^n\frac1{k!}\Bigl(1-\frac1n\Bigr)\Bigl(1-\frac2n\Bigr)\cdots\Bigl(1-\frac{k-1}n\Bigr)\leq s_n.
$$
Let $m\in\mathbb{N}$. For $n\geq m$ we omit the terms with $k>m$, which are not negative, and let $n\to\infty$. Each of the remaining $m+1$ terms tends to $\frac1{k!}$, so $e\geq s_m$. Hence the increasing sequence $(s_n)$ is bounded above by $e$ and has a limit $s\leq e$. Since $x_n\leq s_n$, also $e\leq s$. So $s_n\to e$.

For $k>n\geq1$ we have $k!\geq(n+1)!\,(n+1)^{k-n-1}$, with strict inequality for $k=n+2$. So for $m\geq n+2$
$$
s_m-s_n=\sum_{k=n+1}^m\frac1{k!}\leq\frac1{(n+1)!}\sum_{j=0}^{m-n-1}\frac1{(n+1)^j}-\delta<\frac1{(n+1)!}\cdot\frac{n+1}n-\delta=\frac1{n!\,n}-\delta
$$
with $\delta=\frac1{(n+1)!\,(n+1)}-\frac1{(n+2)!}>0$. For $m\to\infty$ we get $e-s_n\leq\frac1{n!\,n}-\delta<\frac1{n!\,n}$. Moreover $e-s_n\geq s_{n+1}-s_n>0$.

(3) Suppose that $e=\frac pq$ with integers $p,q\geq1$. Then $q!\,e$ and $q!\,s_q$ are integers, so $q!(e-s_q)$ is an integer. By (2) it lies strictly between $0$ and $\frac1q\leq1$, a contradiction.

(4) By definition $\exp(1)$ is the sum of the series $\sum_{k=0}^\infty\frac1{k!}$, that is, the limit of $(s_n)$.
:::

The series gives $e$ quickly and the powers do so slowly. Already $s_8=2.7182787\ldots$, and by (2) the error is less than $\frac1{8!\cdot8}<0.0000032$, so $2.718278<e<2.718282$. But $x_{100}=2.7048\ldots$ has only one correct digit after the decimal point.

:::{prf:theorem} The exponential function as a limit of powers
:label: thm-exponential-limit

Let $(z_n)$ be a sequence of complex numbers that converges to $z\in\mathbb{C}$, that is, $|z_n-z|\to0$. Then
$$
\Bigl(1+\frac{z_n}n\Bigr)^n\to\exp(z).
$$
In particular $\bigl(1+\frac xn\bigr)^n\to\exp(x)$ for every $x\in\mathbb{R}$.
:::

:::{prf:proof}
For $t\in\mathbb{C}$ the exponential series gives
$$
|\exp(t)-1|\leq\sum_{k=1}^\infty\frac{|t|^k}{k!}\leq|t|\exp(|t|),\qquad|\exp(t)-1-t|\leq\sum_{k=2}^\infty\frac{|t|^k}{k!}\leq|t|^2\exp(|t|),
$$
because $\frac1{k!}\leq\frac1{(k-1)!}$ and $\frac1{k!}\leq\frac1{(k-2)!}$. It also gives $|\exp(t)|\leq\exp(|t|)$ and $1+|t|\leq\exp(|t|)$.

Let $n\geq1$, $a=1+\frac{z_n}n$, $b=\exp\bigl(\frac{z_n}n\bigr)$, and $M=\exp\bigl(\frac{|z_n|}n\bigr)$. Then $|a|\leq M$ and $|b|\leq M$, and $b^n=\exp(z_n)$ by {prf:ref}`thm-exponential-sum` (2). Since $a^n-b^n=(a-b)\sum_{j=0}^{n-1}a^jb^{n-1-j}$,
$$
|a^n-\exp(z_n)|\leq n\,|a-b|\,M^{n-1}\leq n\,\frac{|z_n|^2}{n^2}\,M\cdot M^{n-1}=\frac{|z_n|^2\exp(|z_n|)}n.
$$
The sequence $(|z_n|)$ is bounded, so the right-hand side tends to $0$. Finally
$$
|\exp(z_n)-\exp(z)|=|\exp(z)|\,|\exp(z_n-z)-1|\leq|\exp(z)|\,|z_n-z|\exp(|z_n-z|)\to0.
$$
The claim follows from these two estimates.
:::

For example, $\bigl(1+\frac1{n^2}\bigr)^n\to1$, with $z_n=\frac1n$, while $\bigl(1+\frac1n\bigr)^{n^2}\geq2^n\to\infty$. So a power whose base tends to $1$ and whose exponent tends to $\infty$ is an indeterminate form too. In the next proposition the logarithm and the powers with real exponents are those of {prf:ref}`prop-exponential-logarithm-powers`.

:::{prf:proposition} Orders of growth
:label: prop-growth-of-sequences

1. If $\alpha>0$, then $\frac1{n^\alpha}\to0$ and $\frac{\log n}{n^\alpha}\to0$.
1. We have $\sqrt[n]n\to1$, and $\sqrt[n]c\to1$ for every $c>0$.
1. If $q>1$ and $\alpha\in\mathbb{R}$, then $\frac{n^\alpha}{q^n}\to0$.
1. If $q\in\mathbb{R}$, then $\frac{q^n}{n!}\to0$.
1. We have $\frac{n!}{n^n}\to0$.

:::

:::{prf:proof}
(1) We have $n^{-\alpha}<\varepsilon$ for $n>\varepsilon^{-1/\alpha}$. For $s\geq0$ the exponential series gives $\exp(s)\geq1+s>s$. With $s=\log t$ we get $0\leq\log t<t$ for every $t\geq1$. For $n\geq1$ and $t=n^{\alpha/2}$ this says that
$$
0\leq\log n=\frac2\alpha\log\bigl(n^{\alpha/2}\bigr)<\frac2\alpha\,n^{\alpha/2},\qquad\text{so}\qquad0\leq\frac{\log n}{n^\alpha}<\frac2\alpha\cdot\frac1{n^{\alpha/2}}\to0.
$$

(2) We have $\sqrt[n]n=\exp\bigl(\frac{\log n}n\bigr)$ and $\sqrt[n]c=\exp\bigl(\frac{\log c}n\bigr)$. The exponents tend to $0$, by (1) for the first sequence. Let $\varepsilon>0$. Since $\exp$ is continuous and $\exp(0)=1$, there is $\delta>0$ with $|\exp(t)-1|<\varepsilon$ if $|t|<\delta$. So both sequences tend to $1$.

(3) We have
$$
\frac{n^\alpha}{q^n}=\exp(-t_n)\qquad\text{with }t_n=n\Bigl(\log q-\alpha\,\frac{\log n}n\Bigr).
$$
The factor in parentheses tends to $\log q>0$ by (1), so $t_n\to\infty$ by {prf:ref}`prop-rules-infinite-limits` (2). For $t_n>0$ we have $0<\exp(-t_n)=\frac1{\exp(t_n)}<\frac1{t_n}$, and the claim follows.

(4) Let $m\geq1$ be an integer with $m\geq2|q|$. For $n>m$
$$
\Bigl|\frac{q^n}{n!}\Bigr|=\frac{|q|^m}{m!}\prod_{k=m+1}^n\frac{|q|}k\leq\frac{|q|^m}{m!}\cdot\frac1{2^{n-m}},
$$
and this tends to $0$.

(5) For $n\geq1$ we have $0<\frac{n!}{n^n}=\frac1n\cdot\frac2n\cdots\frac nn\leq\frac1n$.
:::

The proposition says nothing about small indices. For example, $\frac{n^{10}}{2^n}\to0$, but the quotient is greater than $9\cdot10^6$ for $n=10$, and for $n\geq2$ it is smaller than $1$ only from $n=59$ on.

:::{prf:theorem} Stolz–Cesàro theorem
:label: thm-stolz-cesaro

Let $(a_n)_{n\geq1}$ and $(b_n)_{n\geq1}$ be sequences of real numbers, and let $\ell\in[-\infty,\infty]$.

1. If $(b_n)$ is strictly increasing and tends to $\infty$, and $\frac{a_{n+1}-a_n}{b_{n+1}-b_n}\to\ell$, then $\frac{a_n}{b_n}\to\ell$.
1. If $a_n\to\ell$, then $\frac1n(a_1+a_2+\cdots+a_n)\to\ell$.
1. If $a_n>0$ for all $n$ and $a_n\to\ell$, then $\sqrt[n]{a_1a_2\cdots a_n}\to\ell$.
1. If $a_n>0$ for all $n$ and $\frac{a_{n+1}}{a_n}\to\ell$, then $\sqrt[n]{a_n}\to\ell$.

:::

:::{prf:proof}
(1) Let $c<\ell$ be a real number, and choose a real number $c'$ with $c<c'<\ell$. By {prf:ref}`prop-limits-and-order` (1) there is $N$ with $b_N>0$ and $a_{k+1}-a_k>c'(b_{k+1}-b_k)$ for all $k\geq N$. For $n>N$ we add these inequalities for $k=N,\ldots,n-1$ and get $a_n-a_N>c'(b_n-b_N)$, that is,
$$
\frac{a_n}{b_n}>c'+\frac{a_N-c'b_N}{b_n}.
$$
The right-hand side tends to $c'>c$, so $\frac{a_n}{b_n}>c$ for all large $n$. For a real number $c>\ell$ we apply this to $(-a_n)$, $-c$, and $-\ell$ and get $\frac{a_n}{b_n}<c$ for all large $n$. The claim follows from {prf:ref}`prop-limits-and-order` (1).

(2) This is (1) for the sequences $(a_1+\cdots+a_n)_{n\geq1}$ and $(n)_{n\geq1}$.

(3) Here $\ell\in[0,\infty]$, by {prf:ref}`prop-limits-and-order` (5). The logarithm of the geometric mean is the arithmetic mean of the numbers $\log a_1,\ldots,\log a_n$. Let $\log\infty=\infty$ and $\log0=-\infty$. Since $\log$ is a strictly increasing bijection from $(0,\infty)$ to $\mathbb{R}$, {prf:ref}`prop-limits-and-order` (1) shows that a sequence of positive numbers $x_n$ has the limit $\ell$ if and only if $\log x_n\to\log\ell$. So the claim follows from (2).

(4) Let $c_1=a_1$ and $c_n=\frac{a_n}{a_{n-1}}$ for $n\geq2$. Then $c_n\to\ell$ and $c_1c_2\cdots c_n=a_n$, and the claim follows from (3).
:::

For example, let $a_n=\frac{n^n}{n!}$. Then $\frac{a_{n+1}}{a_n}=\bigl(1+\frac1n\bigr)^n\to e$, and (4) gives $\frac n{\sqrt[n]{n!}}\to e$. The converses are false. The arithmetic means of the numbers $(-1)^n$ tend to $0$, although $(-1)^n$ has no limit. For $a_n=2+(-1)^n$ we have $\sqrt[n]{a_n}\to1$, but the quotients $\frac{a_{n+1}}{a_n}$ are alternately $3$ and $\frac13$. Arithmetic means of divergent sequences are studied further on [](#sec-summability-fourier-series).

:::{prf:example} Heron's iteration for square roots
:label: ex-heron-iteration

Let $a>0$ and $x_0>0$ be real numbers, and let
$$
x_{n+1}=\frac12\Bigl(x_n+\frac a{x_n}\Bigr)\qquad(n\in\mathbb{N}).
$$
All $x_n$ are positive, and
$$
x_{n+1}^2-a=\frac14\Bigl(x_n-\frac a{x_n}\Bigr)^2\geq0,\qquad x_{n+1}-x_n=\frac{a-x_n^2}{2x_n}.
$$
So $x_n^2\geq a$ for $n\geq1$, and the sequence is decreasing from $n=1$ on. By {prf:ref}`thm-monotone-sequences` it has a limit $x\geq0$, and $x^2\geq a>0$ by {prf:ref}`thm-algebra-of-limits` and {prf:ref}`prop-limits-and-order` (5), so $x>0$. By the rules for limits $x=\frac12\bigl(x+\frac ax\bigr)$, that is, $x^2=a$. This proves again that $a$ has a positive square root, and $x_n\to\sqrt a$. Moreover
$$
x_{n+1}-\sqrt a=\frac{(x_n-\sqrt a)^2}{2x_n},
$$
so near $\sqrt a$ the number of correct digits is roughly doubled in every step. For $a=2$ and $x_0=1$ we get $x_1=\frac32$, $x_2=\frac{17}{12}$, and $x_3=\frac{577}{408}=1.4142156\ldots$, while $\sqrt2=1.4142135\ldots$.
:::

% history

The definition of the limit in Cauchy's textbook of 1821 is in words: the successive values of a
variable approach a fixed value and end by differing from it as little as one wishes. In the same
place he says when a variable has the limit $\infty$ or $-\infty$ (Preliminaries, pp. 4–5 of
{cite}`Cauchy1821`). A later chapter of the book lists the limits of the elementary functions,
such as sums with and products by a constant, powers, and logarithms, when the variable tends to
$0$, to $\infty$, or to $-\infty$, and then turns to quotients of the form $\frac\infty\infty$
(Chapter II, §3, pp. 45–60 of {cite}`Cauchy1821`). Two of its theorems say that $\frac{f(x)}x$ has
the same limit as $f(x+1)-f(x)$, and that $f(x)^{1/x}$ has the same limit as
$\frac{f(x+1)}{f(x)}$, and Cauchy states both again for sequences. They give the limits of
$\frac{\log x}x$, $\frac{A^x}x$, and $x^{1/x}$ for $x\to\infty$.

The criterion that now has Cauchy's name is in Bolzano's paper of 1817 on the intermediate value
theorem. If the difference between the $n$-th term and every later term becomes smaller than any
given quantity for large $n$, then there is exactly one fixed value that the terms approach.
Bolzano's argument shows that this value can be determined as exactly as one wishes, but it does
not prove that the value exists (§7, pp. 35–38 of {cite}`Bolzano1817`). Bourbaki calls it
circular, since the real numbers had no arithmetic definition at that time (Historical Note to
Chapter IV, p. 414 of {cite}`Bourbaki1989`). Cauchy states the criterion for series, and he says
without proof that it is sufficient (Chapter VI, §1, pp. 125–126 of {cite}`Cauchy1821`). Dedekind's essay of 1872, which constructs the real numbers from the
rational numbers by cuts, ends with proofs of two theorems on limits. A variable that grows all
the time but not beyond all bounds approaches a limit, and so does a variable whose variation
finally becomes smaller than every given positive number. He shows that the first theorem is
equivalent to the continuity of the line, which is now called its completeness, and he proves the
second one with the numbers that are now called the limit superior and the limit inferior (§7 of
{cite}`Dedekind1872`). In the same year Heine published a construction of the real numbers by
sequences of rational numbers that satisfy Cauchy's criterion, with an acknowledgement to Cantor
{cite:p}`Heine1872`.

Euler's *Introductio* of 1748 derives the exponential series from the power $\bigl(1+\frac
zi\bigr)^i$ with an infinitely large number $i$, introduces the letter $e$ for the base of the
natural logarithms, and gives its value to many digits (Chapter VII, §§114–125 of
{cite}`Euler1748`). Cauchy proves that the series of the reciprocals of the factorials converges,
and estimates the error of its partial sums (Chapter VI, §1, pp. 128–129 of {cite}`Cauchy1821`).
The proofs on this page that $\bigl(1+\frac1n\bigr)^n$ tends to the sum of the series and that $e$
is irrational are those of Rudin (Theorems 3.31 and 3.32 of {cite}`Rudin1976`); the second one is
also in the book of Hardy and Wright (Theorem 47 of {cite}`HardyWright2008`). Beals proves the
limit formula for $\exp(z)$ with complex $z$ by comparing the coefficients of the powers of $z$
(Proposition 9.8 of {cite}`Beals2004`).

Stolz generalised Cauchy's theorem on the differences $f(x+1)-f(x)$ in 1878. For continuous
monotone functions $f$ and $\varphi$, where $\varphi$ is unbounded, he shows that
$\frac{f(x)}{\varphi(x)}$ has the same limit for $x\to\infty$ as
$\frac{f(x+h)-f(x)}{\varphi(x+h)-\varphi(x)}$, also if this limit is infinite, and he applies this
to quotients of derivatives (§§1–2, pp. 232–238 of {cite}`Stolz1878`). Cesàro's note of 1888
proves that the means of a convergent sequence, also with positive weights whose sum is infinite,
tend to its limit. It deduces the rule for quotients of differences, the statement on geometric
means, and the passage from quotients to roots that Cauchy had proved directly (pp. 51–54 of
{cite}`Cesaro1888`). The textbooks of Rudin (Chapter 3 of {cite}`Rudin1976`), Abbott (Chapter 2 of
{cite}`Abbott2015`), and Knapp (Chapter I, §1 of {cite}`Knapp2016c`) treat the other theorems of
this page. Abbott derives the Bolzano–Weierstrass theorem from nested intervals (Theorem 2.5.5 of
{cite}`Abbott2015`).

% formalisation-note

Most statements of this page are formalised in Mathlib, in the generality of filters. Monotone sequences are in the file `MonotoneConvergence.lean` (Heather Macbeth and Yury Kudryashov) of the folder `Topology/Order`, the limit superior is in `LiminfLimsup.lean` (Johannes Hölzl, Mario Carneiro, Yury Kudryashov, and Yaël Dillies) of the same folder, and the limits of powers and factorials are in `Basic.lean` (Sébastien Gouëzel, Johannes Hölzl, Yury Kudryashov, and Patrick Massot) of `Analysis/SpecificLimits`. The limit formula for the exponential function is in `LogBounds.lean` (Michael Stoll) of `Analysis/SpecialFunctions/Complex`. Mathlib has the convergence of arithmetic means, and Tau Ceti has a theorem on quotients of differences for sequences in normed groups, in `Telescoping.lean` of `Analysis/Asymptotics/Sum`. That the sequence $\bigl(1+\frac1n\bigr)^n$ is increasing is in Tau Ceti, in `OneAddInvPow.lean` of `Algebra/Order/Field`, and so is the transcendence of $e$, in `Corollaries.lean` of `NumberTheory/Transcendental/Lindemann`.
