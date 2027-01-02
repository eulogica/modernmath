(sec-convergence-tests-for-series)=
# Convergence tests for series

An infinite series is a sum $a_0+a_1+a_2+\cdots$ of infinitely many real numbers, and its value is the limit of the sums of its first $n$ terms. Convergence tests decide from the size and the signs of the terms whether this limit exists.

For example, let $a_k=\frac1{k(k+1)}$ for $k\geq1$. Since $a_k=\frac1k-\frac1{k+1}$, the sum of the first $n$ terms is
$$
\Bigl(1-\frac12\Bigr)+\Bigl(\frac12-\frac13\Bigr)+\cdots+\Bigl(\frac1n-\frac1{n+1}\Bigr)=1-\frac1{n+1}.
$$
It tends to $1$, so the series converges and its sum is $1$. This also shows that $\sum_{k=1}^\infty\frac1{(k+1)^2}$ converges, although there is no such formula for its partial sums. Its terms are positive and smaller than those of the first series, so its partial sums increase and stay below $1$.

This page contains

* series, their sums and remainders, and absolute and conditional convergence ({prf:ref}`def-convergent-series`), with telescoping and geometric series ({prf:ref}`ex-telescoping-and-geometric-series`);
* rules for convergent series ({prf:ref}`prop-rules-for-convergent-series`) and Cauchy's criterion ({prf:ref}`thm-cauchy-criterion-series`);
* the comparison test ({prf:ref}`thm-comparison-test-series`), the root test and the ratio test ({prf:ref}`thm-root-and-ratio-tests`), Raabe's test ({prf:ref}`thm-raabe-test`), and examples for them ({prf:ref}`ex-convergence-tests-applied`);
* the integral test, with bounds for the remainder ({prf:ref}`thm-integral-test-series` and {prf:ref}`ex-p-series-and-bertrand-series`);
* alternating series, with a bound for the remainder ({prf:ref}`thm-alternating-series-remainder`), and the sum of $1-\frac12+\frac13-\cdots$ in two different orders ({prf:ref}`ex-alternating-harmonic-series`);
* rearrangements of absolutely convergent series ({prf:ref}`thm-rearrangement-absolutely-convergent-series`) and of conditionally convergent series ({prf:ref}`thm-riemann-rearrangement`);
* the Cauchy product of two series ({prf:ref}`thm-cauchy-product-mertens` and {prf:ref}`ex-cauchy-products`).

As usual, $\mathbb{N}$ contains $0$, and a statement holds for all large $n$ if there is $N\in\mathbb{N}$ such that it holds for all $n\geq N$. All terms are real numbers. A series $\sum_{n=m}^\infty a_n$ that starts at an index $m\geq1$ is the series from $0$ with $a_n=0$ for $n<m$. Limits of sequences are defined on [](#sec-sequences-of-real-numbers). The powers of a number and the numbers $n^{-p}$ are treated as summable families on [](#sec-geometric-series) and [](#sec-p-series).

:::{prf:definition} Convergent series
:label: def-convergent-series

Let $(a_n)$ be a sequence of real numbers.

1. The *series* $\sum_{n=0}^\infty a_n$ with the *terms* $a_n$ is the sequence of its *partial sums* $s_n=\sum_{k=0}^{n-1}a_k=a_0+\cdots+a_{n-1}$.
1. The series *converges* if there is $s\in\mathbb{R}$ with $s_n\to s$. The number $s$ is its *sum*, which is also denoted by $\sum_{n=0}^\infty a_n$. Otherwise the series *diverges*. We write $\sum_{n=0}^\infty a_n=\infty$ if $s_n\to\infty$, and $\sum_{n=0}^\infty a_n=-\infty$ if $s_n\to-\infty$.
1. Let the series converge with the sum $s$. The number $r_n=s-s_n$ is the *remainder* after $n$ terms.
1. The series *converges absolutely* if the series $\sum_{n=0}^\infty|a_n|$ converges. It *converges conditionally* if it converges, but not absolutely.

:::

The sum of a series is a limit and depends a priori on the order of the terms. In this it differs from the sum of a summable family ({prf:ref}`def-has-sum`), where the finite partial sums over all finite sets of indices are considered. If the family of the terms is summable, then the series converges to the sum of the family ({prf:ref}`prop-summable-series`). {prf:ref}`thm-rearrangement-absolutely-convergent-series` says when the family is summable.

:::{prf:example} Telescoping series and geometric series
:label: ex-telescoping-and-geometric-series

1. Let $(b_n)$ be a sequence of real numbers, and let $a_n=b_n-b_{n+1}$. Then $s_n=(b_0-b_1)+(b_1-b_2)+\cdots+(b_{n-1}-b_n)=b_0-b_n$. So the series $\sum_{n=0}^\infty a_n$ converges if and only if the sequence $(b_n)$ converges, and its sum is $b_0-\lim_{n\to\infty}b_n$. For $b_n=\frac1{n+1}$ we obtain $\sum_{n=0}^\infty\frac1{(n+1)(n+2)}=1$, and the remainder after $n$ terms is $\frac1{n+1}$.
   
   For $b_n=-\log(n+1)$ we have $a_n=\log\frac{n+2}{n+1}=\log\bigl(1+\frac1{n+1}\bigr)$ and $s_n=\log(n+1)\to\infty$. So this series diverges, although its terms tend to $0$.
1. Let $q$ be a real number. For $q\neq1$ we have
$$
s_n=1+q+\cdots+q^{n-1}=\frac{1-q^n}{1-q},
$$
   because $(1-q)(1+q+\cdots+q^{n-1})=1-q^n$. By {prf:ref}`ex-powers-of-a-number` the sequence $(q^n)$ tends to $0$ if $|q|<1$, tends to $\infty$ if $q>1$, and has no limit in $[-\infty,\infty]$ if $q\leq-1$. So for $|q|<1$ the geometric series converges, its sum is $\frac1{1-q}$, and the remainder after $n$ terms is $\frac{q^n}{1-q}$. For $q\geq1$ we have $\sum_{n=0}^\infty q^n=\infty$, since $s_n=n$ for $q=1$. For $q\leq-1$ the series diverges, and its partial sums have no limit in $[-\infty,\infty]$.
   
   The decimal number $0.999\ldots$ is the sum $\sum_{n=1}^\infty\frac9{10^n}=\frac9{10}\cdot\frac1{1-\frac1{10}}=1$.

:::

:::{prf:proposition} Rules for convergent series
:label: prop-rules-for-convergent-series

Let $(a_n)$ and $(b_n)$ be sequences of real numbers.

1. Let $\sum_{n=0}^\infty a_n=A$ and $\sum_{n=0}^\infty b_n=B$ converge. Then $\sum_{n=0}^\infty(\lambda a_n+\mu b_n)$ converges for all $\lambda,\mu\in\mathbb{R}$, and its sum is $\lambda A+\mu B$.
1. Let $m\in\mathbb{N}$. The series $\sum_{n=0}^\infty a_n$ converges if and only if $\sum_{n=m}^\infty a_n$ does, and then
$$
\sum_{n=0}^\infty a_n=\sum_{n=0}^{m-1}a_n+\sum_{n=m}^\infty a_n .
$$
   So the remainder after $m$ terms is $\sum_{n=m}^\infty a_n$. It tends to $0$ as $m\to\infty$. If $a_n=b_n$ for all large $n$, then both series converge or both diverge.
1. Let both series converge, with the sums $A$ and $B$, and let $a_n\leq b_n$ for all $n$. Then $A\leq B$. If $a_m<b_m$ for some $m$, then $A<B$.
1. (Parentheses) Let $0=n_0<n_1<n_2<\cdots$ be natural numbers, and let $c_k=a_{n_k}+\cdots+a_{n_{k+1}-1}$. If $\sum_{n=0}^\infty a_n$ converges, then $\sum_{k=0}^\infty c_k$ converges and has the same sum. The converse holds if $a_n\geq0$ for all $n$.

:::

:::{prf:proof}
Let $s_n$ and $t_n$ be the partial sums of the two series.

(1) The partial sums of the third series are $\lambda s_n+\mu t_n$. By {prf:ref}`thm-algebra-of-limits` they tend to $\lambda A+\mu B$.

(2) The $n$-th partial sum of $\sum_{n=m}^\infty a_n$ is $s_n-s_m$ for $n\geq m$. So it converges if and only if $(s_n)$ does, and the limits differ by $s_m$. This is the formula. The remainder is $s-s_m$, where $s$ is the sum, and it tends to $0$ because $s_m\to s$. If $a_n=b_n$ for all $n\geq m$, then both series converge or both diverge, because they have the same series from the index $m$ on.

(3) We have $s_n\leq t_n$ for all $n$, and so $A\leq B$ by {prf:ref}`prop-limits-and-order`(5). If $a_m<b_m$, then $t_n-s_n\geq b_m-a_m$ for all $n>m$, and in the limit $B-A\geq b_m-a_m>0$.

(4) The partial sums of the series with the terms $c_k$ are the numbers $s_{n_k}$. They form a subsequence of $(s_n)$, and the first statement follows from {prf:ref}`prop-limits-and-order`(3). Now let $a_n\geq0$ for all $n$, and let $C$ be the sum of the series with the terms $c_k$. The sequences $(s_n)$ and $(s_{n_k})$ are increasing, so $s_{n_k}\leq C$ for all $k$. For each $n$ there is $k$ with $n\leq n_k$, and then $s_n\leq s_{n_k}\leq C$. By {prf:ref}`thm-monotone-sequences` the sequence $(s_n)$ converges.
:::

The converse in (4) fails for terms of both signs. The series $1-1+1-1+\cdots$ diverges, but $(1-1)+(1-1)+\cdots$ has the sum $0$, and $1+(-1+1)+(-1+1)+\cdots$ has the sum $1$.

:::{prf:theorem} Cauchy's criterion for series
:label: thm-cauchy-criterion-series

Let $(a_n)$ be a sequence of real numbers.

1. The series $\sum_{n=0}^\infty a_n$ converges if and only if for every $\varepsilon>0$ there is $N\in\mathbb{N}$ such that
$$
|a_m+a_{m+1}+\cdots+a_{n-1}|<\varepsilon\qquad\text{for all }n>m\geq N .
$$
1. If $\sum_{n=0}^\infty a_n$ converges, then $a_n\to0$.
1. If $\sum_{n=0}^\infty a_n$ converges absolutely, then it converges, and $\bigl|\sum_{n=0}^\infty a_n\bigr|\leq\sum_{n=0}^\infty|a_n|$.

:::

:::{prf:proof}
(1) Let $s_n$ be the partial sums. The sum in the condition is $s_n-s_m$. So the condition is Cauchy's criterion for the sequence $(s_n)$, and the claim is {prf:ref}`thm-cauchy-criterion-sequences`(1).

(2) For $n=m+1$ the condition in (1) says that $|a_m|<\varepsilon$ for all $m\geq N$.

(3) We have $|a_m+\cdots+a_{n-1}|\leq|a_m|+\cdots+|a_{n-1}|$. If $\sum_{n=0}^\infty|a_n|$ converges, then the right-hand side satisfies the condition in (1), and so does the left-hand side. Hence $\sum_{n=0}^\infty a_n$ converges. For $m=0$ the inequality says that $|s_n|$ is at most the $n$-th partial sum of $\sum_{n=0}^\infty|a_n|$. The inequality for the sums follows as $n\to\infty$.
:::

The condition $a_n\to0$ is necessary, but not sufficient. For the harmonic series $\sum_{n=1}^\infty\frac1n$ we have
$$
\frac1n+\frac1{n+1}+\cdots+\frac1{2n-1}\geq n\cdot\frac1{2n}=\frac12
$$
for all $n\geq1$. So the condition in (1) fails for $\varepsilon=\frac12$, and the series diverges. The partial sums of the harmonic series are treated in {prf:ref}`thm-harmonic-series`. The criterion for families in topological groups is {prf:ref}`thm-cauchy-criterion-sum`.

:::{prf:theorem} Comparison test
:label: thm-comparison-test-series

Let $(a_n)$ and $(b_n)$ be sequences of real numbers, and let $b_n\geq0$ for all $n$.

1. The series $\sum_{n=0}^\infty b_n$ converges if and only if its partial sums are bounded above, and its sum is then their supremum. Otherwise $\sum_{n=0}^\infty b_n=\infty$.
1. If $\sum_{n=0}^\infty b_n$ converges and there is $C\geq0$ with $|a_n|\leq Cb_n$ for all large $n$, then $\sum_{n=0}^\infty a_n$ converges absolutely. If $\sum_{n=0}^\infty b_n$ diverges and there is $c>0$ with $a_n\geq cb_n$ for all large $n$, then $\sum_{n=0}^\infty a_n=\infty$.
1. Let $b_n>0$ for all large $n$, and let $\frac{a_n}{b_n}\to\ell\in[0,\infty]$. If $\ell<\infty$ and $\sum_{n=0}^\infty b_n$ converges, then $\sum_{n=0}^\infty a_n$ converges absolutely. If $\ell>0$ and $\sum_{n=0}^\infty b_n$ diverges, then $\sum_{n=0}^\infty a_n$ diverges. So for $0<\ell<\infty$ both series converge or both diverge.

:::

:::{prf:proof}
(1) The partial sums of a series with nonnegative terms form an increasing sequence, and the claim is {prf:ref}`thm-monotone-sequences`.

(2) Let $s_n$ and $t_n$ be the partial sums of $\sum_{n=0}^\infty a_n$ and $\sum_{n=0}^\infty b_n$. For the first statement let $|a_n|\leq Cb_n$ for all $n\geq N$, and let $B$ be the sum of the numbers $b_n$. All partial sums of $\sum_{n=0}^\infty|a_n|$ are at most $|a_0|+\cdots+|a_{N-1}|+CB$, and by (1) this series converges. For the second statement let $a_n\geq cb_n$ for all $n\geq N$. Then $s_n\geq s_N+c(t_n-t_N)$ for $n\geq N$. By (1) we have $t_n\to\infty$, and so $s_n\to\infty$.

(3) If $\ell<\infty$, then $|a_n|\leq(\ell+1)b_n$ for all large $n$, and the first statement in (2) applies. If $\ell>0$, let $c$ be a real number with $0<c<\ell$. By {prf:ref}`prop-limits-and-order`(1) we have $a_n\geq cb_n$ for all large $n$, and the second statement in (2) applies.
:::

:::{prf:theorem} Root test and ratio test
:label: thm-root-and-ratio-tests

Let $(a_n)$ be a sequence of real numbers.

1. (Root test) Let $L=\limsup_{n\to\infty}\sqrt[n]{|a_n|}\in[0,\infty]$. If $L<1$, then $\sum_{n=0}^\infty a_n$ converges absolutely. If $L>1$, then $|a_n|>1$ for infinitely many $n$, and the series diverges.
1. (Ratio test) Let $a_n\neq0$ for all large $n$. If $\limsup_{n\to\infty}\bigl|\frac{a_{n+1}}{a_n}\bigr|<1$, then $\sum_{n=0}^\infty a_n$ converges absolutely. If $\bigl|\frac{a_{n+1}}{a_n}\bigr|\geq1$ for all large $n$, then $(a_n)$ does not tend to $0$, and the series diverges.
1. Let $a_n\neq0$ for all large $n$. Then
$$
\liminf_{n\to\infty}\Bigl|\frac{a_{n+1}}{a_n}\Bigr|\leq\liminf_{n\to\infty}\sqrt[n]{|a_n|}\leq\limsup_{n\to\infty}\sqrt[n]{|a_n|}\leq\limsup_{n\to\infty}\Bigl|\frac{a_{n+1}}{a_n}\Bigr| .
$$
   So if $\bigl|\frac{a_{n+1}}{a_n}\bigr|\to\ell\in[0,\infty]$, then $\sqrt[n]{|a_n|}\to\ell$. In this case the series converges absolutely if $\ell<1$, and diverges if $\ell>1$.

:::

:::{prf:proof}
(1) Let $L<1$, and choose a real number $q$ with $L<q<1$. By {prf:ref}`prop-limsup-sequences`(1) we have $\sqrt[n]{|a_n|}<q$, that is, $|a_n|<q^n$, for all large $n$. The geometric series $\sum_{n=0}^\infty q^n$ converges, and the claim follows from {prf:ref}`thm-comparison-test-series`(2). If $L>1$, then by the same proposition $\sqrt[n]{|a_n|}>1$ for infinitely many $n$. So $(a_n)$ does not tend to $0$, and the series diverges by {prf:ref}`thm-cauchy-criterion-series`(2).

(2) Let the limit superior be smaller than $q<1$. There is $N$ with $a_n\neq0$ and $|a_{n+1}|\leq q|a_n|$ for all $n\geq N$. By induction $|a_n|\leq q^{n-N}|a_N|$ for $n\geq N$, and the series converges absolutely by comparison with the geometric series. If $a_n\neq0$ and $|a_{n+1}|\geq|a_n|$ for all $n\geq N$, then $|a_n|\geq|a_N|>0$ for all $n\geq N$. So $(a_n)$ does not tend to $0$, and the series diverges.

(3) The middle inequality holds because a limit inferior is at most the limit superior. For the last one let $M$ be the limit superior of the quotients. If $M=\infty$, there is nothing to prove. Otherwise let $c>M$ be a real number. As in (2) there is $N$ with $|a_n|\leq c^{n-N}|a_N|=Kc^n$ for all $n\geq N$, where $K=c^{-N}|a_N|>0$. So $\sqrt[n]{|a_n|}\leq\sqrt[n]Kc$ for all large $n$, and the right-hand side tends to $c$ by {prf:ref}`prop-growth-of-sequences`(2). By {prf:ref}`prop-limsup-sequences` we obtain $\limsup_{n\to\infty}\sqrt[n]{|a_n|}\leq c$ for every $c>M$, which proves the inequality.

For the first one let $m$ be the limit inferior of the quotients. If $m=0$, there is nothing to prove. Otherwise let $0<c<m$. All large $n$ satisfy $\bigl|\frac{a_{n+1}}{a_n}\bigr|>c$, by {prf:ref}`prop-limsup-sequences`(1) for the negatives of the quotients. So $|a_n|\geq Kc^n$ for all large $n$ with a number $K>0$, and as before $\liminf_{n\to\infty}\sqrt[n]{|a_n|}\geq c$.

If the quotients have the limit $\ell$, then the outer terms of the chain are $\ell$, and $\sqrt[n]{|a_n|}\to\ell$ by {prf:ref}`prop-limsup-sequences`(3). The last statement follows from (1).
:::

By (3) the root test decides in every case in which the limit superior of the quotients is smaller than $1$ or their limit inferior is larger than $1$. The ratio test is often easier to apply, for example if the terms contain factorials. If $L=1$ in (1), or $\ell=1$ in (3), the series may converge or diverge. The root test for the terms $c_nx^n$ gives the radius of convergence of a power series, see {prf:ref}`thm-cauchy-hadamard`.

:::{prf:theorem} Raabe's test
:label: thm-raabe-test

Let $(a_n)$ be a sequence of real numbers with $a_n>0$ for all large $n$.

1. If there is $c>1$ with $n\bigl(\frac{a_n}{a_{n+1}}-1\bigr)\geq c$ for all large $n$, then $\sum_{n=0}^\infty a_n$ converges.
1. If $n\bigl(\frac{a_n}{a_{n+1}}-1\bigr)\leq1$ for all large $n$, then $\sum_{n=0}^\infty a_n$ diverges.

So if $n\bigl(\frac{a_n}{a_{n+1}}-1\bigr)\to\rho\in[-\infty,\infty]$, then the series converges for $\rho>1$ and diverges for $\rho<1$.
:::

:::{prf:proof}
(1) Let $a_n>0$ and the inequality hold for all $n\geq N$. Then $na_n\geq(n+c)a_{n+1}$, and so
$$
(c-1)a_{n+1}\leq na_n-(n+1)a_{n+1}\qquad\text{for }n\geq N .
$$
We add these inequalities for $n=N,\ldots,m-1$. The sum on the right-hand side telescopes, and
$$
(c-1)\sum_{n=N}^{m-1}a_{n+1}\leq Na_N-ma_m\leq Na_N .
$$
So the partial sums of $\sum_{n=N}^\infty a_n$ are bounded above. This series converges by {prf:ref}`thm-comparison-test-series`(1), and so does $\sum_{n=0}^\infty a_n$ by {prf:ref}`prop-rules-for-convergent-series`(2).

(2) Let $a_n>0$ and the inequality hold for all $n\geq N$, where $N\geq1$. Then $na_n\leq(n+1)a_{n+1}$ for $n\geq N$. So $na_n\geq Na_N$, that is, $a_n\geq\frac{Na_N}n$ for all $n\geq N$. The harmonic series diverges by {prf:ref}`thm-harmonic-series`, and the claim follows from {prf:ref}`thm-comparison-test-series`(2).

If $\rho>1$, we choose a real number $c$ with $1<c<\rho$, and (1) applies. If $\rho<1$, then (2) applies.
:::

:::{prf:example} Using the tests
:label: ex-convergence-tests-applied

1. *Limit comparison.* We have $n\sin\frac1n\to1$ and $n^2\bigl(1-\cos\frac1n\bigr)\to\frac12$ by {prf:ref}`prop-elementary-limits-at-zero`(3). {prf:ref}`thm-comparison-test-series`(3) with $b_n=\frac1n$ and with $b_n=\frac1{n^2}$ shows that $\sum_{n=1}^\infty\sin\frac1n$ diverges and $\sum_{n=1}^\infty\bigl(1-\cos\frac1n\bigr)$ converges.
1. *Ratio test.* Let $x\neq0$ be a real number. For $a_n=\frac{x^n}{n!}$ we have $\bigl|\frac{a_{n+1}}{a_n}\bigr|=\frac{|x|}{n+1}\to0$, and so $\sum_{n=0}^\infty\frac{x^n}{n!}$ converges absolutely for every real $x$. For $a_n=\frac{n!}{n^n}$ with $n\geq1$ we have
$$
\frac{a_{n+1}}{a_n}=\Bigl(\frac n{n+1}\Bigr)^n=\Bigl(1+\frac1n\Bigr)^{-n}\to\frac1e<1,
$$
   and so $\sum_{n=1}^\infty\frac{n!}{n^n}$ converges. By {prf:ref}`thm-root-and-ratio-tests`(3) we also obtain $\frac{\sqrt[n]{n!}}n\to\frac1e$.
1. *Root test.* Let $a_n=2^{-n+(-1)^n}$. Then $\sqrt[n]{a_n}=\frac12\cdot2^{(-1)^n/n}\to\frac12$, and the series converges. The quotient $\frac{a_{n+1}}{a_n}=2^{-1-2(-1)^n}$ is $\frac18$ for even $n$ and $2$ for odd $n$. So the ratio test does not decide.
1. *Raabe's test.* Let $p$ be a real number and $a_n=\frac1{n^p}$ for $n\geq1$. Both $\frac{a_{n+1}}{a_n}$ and $\sqrt[n]{a_n}=(\sqrt[n]n)^{-p}$ tend to $1$, so the ratio test and the root test do not decide. But
$$
n\Bigl(\frac{a_n}{a_{n+1}}-1\Bigr)=\frac{\bigl(1+\frac1n\bigr)^p-1}{\frac1n}\to p
$$
   by {prf:ref}`prop-elementary-limits-at-zero`(3). So the series converges for $p>1$ and diverges for $p<1$, as in {prf:ref}`thm-p-series`.
   
   Let $a_n=\frac1{4^n}\binom{2n}n$ and $b_n=\frac{a_n}{2n+1}$. Then $\frac{a_n}{a_{n+1}}=\frac{2n+2}{2n+1}$ and $\frac{b_n}{b_{n+1}}=\frac{(2n+2)(2n+3)}{(2n+1)^2}$, and so
$$
n\Bigl(\frac{a_n}{a_{n+1}}-1\Bigr)=\frac n{2n+1}\to\frac12,\qquad
n\Bigl(\frac{b_n}{b_{n+1}}-1\Bigr)=\frac{n(6n+5)}{(2n+1)^2}\to\frac32 .
$$
   Hence $\sum_{n=0}^\infty a_n$ diverges and $\sum_{n=0}^\infty b_n$ converges. In both cases the quotients of consecutive terms tend to $1$.

:::

:::{prf:theorem} Integral test
:label: thm-integral-test-series

Let $f\colon[1,\infty)\to[0,\infty)$ be a decreasing function. It is Riemann integrable on $[1,t]$ for every $t>1$.

1. For all integers $n>m\geq1$ we have
$$
\sum_{k=m+1}^nf(k)\leq\int_m^nf(x)\,dx\leq\sum_{k=m}^{n-1}f(k).
$$
1. The series $\sum_{k=1}^\infty f(k)$ converges if and only if $\int_1^tf(x)\,dx$ has a finite limit as $t\to\infty$. In this case let $\int_m^\infty f(x)\,dx$ be the limit of $\int_m^tf(x)\,dx$. Then, for every integer $m\geq1$,
$$
\int_m^\infty f(x)\,dx\leq\sum_{k=m}^\infty f(k)\leq f(m)+\int_m^\infty f(x)\,dx .
$$
1. The numbers $d_n=\sum_{k=1}^nf(k)-\int_1^nf(x)\,dx$ with $n\geq1$ form a decreasing sequence in $[0,f(1)]$. So this sequence converges, also if the series diverges.

:::

:::{prf:proof}
The function $f$ is Riemann integrable on $[1,t]$ by {prf:ref}`thm-classes-of-riemann-integrable-functions`(1).

(1) For $k\leq x\leq k+1$ we have $f(k+1)\leq f(x)\leq f(k)$, and so
$$
f(k+1)\leq\int_k^{k+1}f(x)\,dx\leq f(k).
$$
We add these inequalities for $k=m,\ldots,n-1$ and use {prf:ref}`prop-rules-for-the-riemann-integral`(3).

(2) Let $I(t)=\int_1^tf(x)\,dx$. This is an increasing function of $t$, because $f\geq0$. If it is bounded above, then it has the limit $\sup_tI(t)$ as $t\to\infty$, and otherwise it tends to $\infty$. It is bounded above if and only if the numbers $I(n)$ with $n\in\mathbb{N}$ and $n\geq1$ are. By (1) with $m=1$ these are bounded above if and only if the partial sums of the series are, and by {prf:ref}`thm-comparison-test-series`(1) this means that the series converges. In this case we let $n\to\infty$ in (1). The second inequality gives the first one in (2), and the first inequality gives $\sum_{k=m+1}^\infty f(k)\leq\int_m^\infty f(x)\,dx$, to which we add $f(m)$.

(3) By (1) we have $d_n-d_{n+1}=\int_n^{n+1}f(x)\,dx-f(n+1)\geq0$. So the sequence is decreasing, and $d_n\leq d_1=f(1)$. The second inequality in (1) with $m=1$ gives $d_n\geq f(n)\geq0$ for $n\geq2$. By {prf:ref}`thm-monotone-sequences` the sequence converges.
:::

By {prf:ref}`thm-riemann-and-lebesgue-integral` the number $\int_1^\infty f(x)\,dx$ in (2) is also the value of the improper integral in {prf:ref}`def-improper-integral`.

:::{prf:example} The $p$-series and the series of $\frac1{n(\log n)^q}$
:label: ex-p-series-and-bertrand-series

1. Let $p>0$ and $f(x)=x^{-p}$. We have $\int_1^tf(x)\,dx=\frac{1-t^{1-p}}{p-1}$ for $p\neq1$, and $\int_1^t\frac{dx}x=\log t$. So the integral has a finite limit if and only if $p>1$. This proves {prf:ref}`thm-p-series` again for $p>0$, and for $p\leq0$ the terms of the series do not tend to $0$. For $p>1$ and $m\geq1$ {prf:ref}`thm-integral-test-series`(2) gives
$$
\frac{m^{1-p}}{p-1}\leq\sum_{k=m}^\infty\frac1{k^p}\leq\frac{m^{1-p}}{p-1}+\frac1{m^p}.
$$
   For example, let $p=2$ and $m=10$. The sum of the first nine terms is $1.53976\ldots$, and the remainder is between $0.1$ and $0.11$. So $1.6397<\sum_{k=1}^\infty\frac1{k^2}<1.6498$.
1. For $p=1$ {prf:ref}`thm-integral-test-series`(3) says that the sequence of the numbers $1+\frac12+\cdots+\frac1n-\log n$ is decreasing and has a limit in $[0,1]$. The limit is *Euler's constant* $\gamma=0.5772\ldots$.
1. Let $q$ be a real number. The series $\sum_{n=2}^\infty\frac1{n(\log n)^q}$ converges if and only if $q>1$. For $q<0$ the terms are at least $\frac1n$ for $n\geq3$, and the series diverges. Let $q\geq0$, and let $f(x)=\frac1{(x+1)(\log(x+1))^q}$ for $x\geq1$. This function is positive and decreasing, and $f(n-1)$ is the term with the index $n$. For $q\neq1$ we have
$$
\int_1^tf(x)\,dx=\frac{(\log(t+1))^{1-q}-(\log2)^{1-q}}{1-q},
$$
   and for $q=1$ the integral is $\log\log(t+1)-\log\log2$. Since $\log(t+1)\to\infty$, the integral has a finite limit if and only if $q>1$.
   
   Let $a_n=\frac1{n(\log n)^q}$. The limit in {prf:ref}`thm-raabe-test` is $\rho=1$ for every $q$. So this limit alone does not decide, and the limit of the quotients, which is $1$, does not decide either. To compute $\rho$, let $u_n=\frac{\log(n+1)}{\log n}=1+\frac{\log(1+\frac1n)}{\log n}$. Then $n(u_n-1)\to0$ and $n(u_n^q-1)\to0$ by {prf:ref}`prop-elementary-limits-at-zero`(3), and
$$
n\Bigl(\frac{a_n}{a_{n+1}}-1\Bigr)=n\Bigl(\frac{n+1}nu_n^q-1\Bigr)=n(u_n^q-1)+u_n^q\to1 .
$$

:::

:::{prf:theorem} Alternating series
:label: thm-alternating-series-remainder

Let $(a_n)$ be a decreasing sequence of real numbers with $a_n\to0$. Then the series $\sum_{n=0}^\infty(-1)^na_n$ converges. Let $s$ be its sum and $s_n$ its partial sums. Then
$$
s_{2m}\leq s\leq s_{2m+1}\qquad\text{and}\qquad|s-s_n|\leq a_n\qquad\text{for all }m,n\in\mathbb{N}.
$$
:::

:::{prf:proof}
We have $a_n\geq0$ for all $n$, and
$$
\begin{aligned}
s_{2m+2}-s_{2m}&=a_{2m}-a_{2m+1}\geq0,\\
s_{2m+3}-s_{2m+1}&=-a_{2m+1}+a_{2m+2}\leq0,\\
s_{2m+1}-s_{2m}&=a_{2m}\geq0 .
\end{aligned}
$$
So the sequence $(s_{2m})$ is increasing, $(s_{2m+1})$ is decreasing, and $0=s_0\leq s_{2m}\leq s_{2m+1}\leq s_1$. By {prf:ref}`thm-monotone-sequences` both sequences converge. Their limits are equal because $s_{2m+1}-s_{2m}=a_{2m}\to0$. Let $s$ be this limit. Then $s_n\to s$, and $s_{2m}\leq s\leq s_{2m+1}$ for all $m$.

Since $(s_{2m})$ increases to $s$ and $(s_{2m+1})$ decreases to $s$, the number $s$ lies between $s_n$ and $s_{n+1}$ for every $n$. So $|s-s_n|\leq|s_{n+1}-s_n|=a_n$.
:::

The convergence is also {prf:ref}`thm-alternating-series`. A more general test for series of products is Dirichlet's test ({prf:ref}`prop-dirichlet-test`).

:::{prf:example} The alternating harmonic series
:label: ex-alternating-harmonic-series

1. The series $1-\frac12+\frac13-\frac14+\cdots$ converges by {prf:ref}`thm-alternating-series-remainder`. It does not converge absolutely, because the harmonic series diverges. Let $s_n$ be its partial sums and $H_n=1+\frac12+\cdots+\frac1n$. Then
$$
s_{2n}=H_{2n}-2\Bigl(\frac12+\frac14+\cdots+\frac1{2n}\Bigr)=H_{2n}-H_n=\frac1{n+1}+\cdots+\frac1{2n}.
$$
   By {prf:ref}`ex-limits-of-sums-as-integrals` this tends to $\log2$. So
$$
1-\frac12+\frac13-\frac14+\cdots=\log2 .
$$
   The remainder after $n$ terms is at most $\frac1{n+1}$ in absolute value. By the inequality $s_{2m}\leq s\leq s_{2m+1}$ the numbers $s_{10}=0.6456\ldots$ and $s_{11}=0.7365\ldots$ are bounds for $\log2=0.6931\ldots$.
1. We write the same terms in another order, with two negative terms after each positive one:
$$
1-\frac12-\frac14+\frac13-\frac16-\frac18+\frac15-\frac1{10}-\frac1{12}+\cdots .
$$
   Each term of the series in (1) occurs exactly once. The $k$-th group of three terms, where $k\geq1$, is
$$
\frac1{2k-1}-\frac1{4k-2}-\frac1{4k}=\frac12\Bigl(\frac1{2k-1}-\frac1{2k}\Bigr).
$$
   So the partial sum with $3n$ terms is $\frac12s_{2n}$, and it tends to $\frac12\log2$. The partial sums with $3n+1$ and $3n+2$ terms have the same limit, because the terms tend to $0$. The new series converges, and its sum is $\frac12\log2$.
1. The comparison test needs a series with nonnegative terms. Let $a_n=\frac{(-1)^n}{\sqrt{n+1}}$ and $b_n=a_n+\frac1{n+1}$. Then $\frac{b_n}{a_n}=1+\frac{(-1)^n}{\sqrt{n+1}}\to1$. But $\sum_{n=0}^\infty a_n$ converges by {prf:ref}`thm-alternating-series-remainder`, and $\sum_{n=0}^\infty b_n$ diverges, because otherwise the harmonic series would converge.

:::

:::{prf:theorem} Rearrangement of absolutely convergent series
:label: thm-rearrangement-absolutely-convergent-series

Let $(a_n)$ be a sequence of real numbers. The series $\sum_{n=0}^\infty a_n$ converges absolutely if and only if the family $(a_n)_{n\in\mathbb{N}}$ is summable. In this case, for every bijection $\sigma\colon\mathbb{N}\to\mathbb{N}$, the series $\sum_{n=0}^\infty a_{\sigma(n)}$ converges absolutely, and its sum is $\sum_{n=0}^\infty a_n$. This number is also the sum of the family.
:::

:::{prf:proof}
Let $\sum_{n=0}^\infty a_n$ converge absolutely, and let $s$ be its sum and $s_n$ its partial sums. Let $\varepsilon>0$. By {prf:ref}`prop-rules-for-convergent-series`(2) there is $N$ with $\sum_{n=N}^\infty|a_n|<\varepsilon$, and then $|s-s_N|<\varepsilon$ by {prf:ref}`thm-cauchy-criterion-series`(3). Let $G\subseteq\mathbb{N}$ be a finite set that contains $0,1,\ldots,N-1$. Then
$$
\Bigl|\sum_{n\in G}a_n-s\Bigr|\leq\sum_{n\in G,\,n\geq N}|a_n|+|s_N-s|<2\varepsilon .
$$
So the family is summable and has the sum $s$.

Let $\sigma$ be a bijection. For all large $n$ the set $\{\sigma(0),\ldots,\sigma(n-1)\}$ contains $0,1,\ldots,N-1$, and the inequality for this set $G$ shows that $\bigl|\sum_{k=0}^{n-1}a_{\sigma(k)}-s\bigr|<2\varepsilon$. So the rearranged series converges to $s$. The partial sums of $\sum_{n=0}^\infty|a_{\sigma(n)}|$ are at most $\sum_{n=0}^\infty|a_n|$, and so it converges absolutely by {prf:ref}`thm-comparison-test-series`(1).

Conversely, let the family have a sum $s$. There is a finite set $F\subseteq\mathbb{N}$ with $\bigl|\sum_{n\in G}a_n-s\bigr|<1$ for every finite set $G$ with $F\subseteq G\subseteq\mathbb{N}$. Let $H$ be a finite set that is disjoint from $F$. The sum of the numbers $a_n$ with $n\in H$ is the difference of the sums over $F\cup H$ and over $F$, and its absolute value is smaller than $2$. Let $m\in\mathbb{N}$. We apply this to the set of the $n<m$ with $n\notin F$ and $a_n\geq0$, and to the set of the $n<m$ with $n\notin F$ and $a_n<0$. It follows that
$$
\sum_{n=0}^{m-1}|a_n|\leq\sum_{n\in F}|a_n|+4 .
$$
So the partial sums of $\sum_{n=0}^\infty|a_n|$ are bounded above, and the series converges absolutely.
:::

:::{prf:theorem} Riemann's rearrangement theorem
:label: thm-riemann-rearrangement

Let $\sum_{n=0}^\infty a_n$ be a conditionally convergent series of real numbers, and let $-\infty\leq\alpha\leq\beta\leq\infty$. Then there is a bijection $\sigma\colon\mathbb{N}\to\mathbb{N}$ such that the partial sums $t_n$ of the series $\sum_{n=0}^\infty a_{\sigma(n)}$ satisfy
$$
\liminf_{n\to\infty}t_n=\alpha\qquad\text{and}\qquad\limsup_{n\to\infty}t_n=\beta .
$$
In particular, for every $s\in[-\infty,\infty]$ there is $\sigma$ with $\sum_{n=0}^\infty a_{\sigma(n)}=s$. So a series of real numbers converges absolutely if and only if all its rearrangements converge.
:::

:::{prf:proof}
Let $P_n$ be the sum of the nonnegative numbers among $a_0,\ldots,a_{n-1}$, and let $-Q_n$ be the sum of the negative ones. Then $P_n-Q_n$ is the $n$-th partial sum of $\sum_{n=0}^\infty a_n$ and is bounded, and $P_n+Q_n$ is the $n$-th partial sum of $\sum_{n=0}^\infty|a_n|$ and tends to $\infty$. So $P_n\to\infty$ and $Q_n\to\infty$. Let $p_0,p_1,\ldots$ be the nonnegative terms and $-q_0,-q_1,\ldots$ the negative terms, each in their given order. There are infinitely many of both kinds, and $\sum_{i=0}^\infty p_i=\sum_{i=0}^\infty q_i=\infty$. This remains true if finitely many terms are omitted.

We choose real numbers $\alpha_j<\beta_j$ for $j\in\mathbb{N}$ with $\alpha_j\to\alpha$ and $\beta_j\to\beta$, and arrange the terms in stages $j=0,1,2,\ldots$. In stage $j$ we first take the next nonnegative terms, at least one of them, and stop as soon as the sum of all terms taken so far is larger than $\beta_j$. Let $u_j$ be this sum. Then we take the next negative terms, at least one of them, and stop as soon as the sum of all terms taken so far is smaller than $\alpha_j$. Let $v_j$ be this sum. Both steps end, because $\sum_{i=0}^\infty p_i=\sum_{i=0}^\infty q_i=\infty$. Every stage uses at least one term of each kind, and so every term of the series is used exactly once. This defines $\sigma$.

Let $j\geq1$, and let $p$ be the last nonnegative term taken in stage $j$. Before it was taken, the sum was at most $\beta_j$, or it was $v_{j-1}<\alpha_{j-1}$. So
$$
\beta_j<u_j\leq\max(\beta_j,\alpha_{j-1})+p .
$$
Similarly, let $-q$ be the last negative term taken in stage $j$. Before it was taken, the sum was at least $\alpha_j$, or it was $u_j>\beta_j>\alpha_j$. So $\alpha_j-q\leq v_j<\alpha_j$. The terms tend to $0$ by {prf:ref}`thm-cauchy-criterion-series`(2), so $p$ and $q$ tend to $0$ as $j\to\infty$. Since $\alpha\leq\beta$, we have $\max(\beta_j,\alpha_{j-1})\to\beta$. It follows that $u_j\to\beta$ and $v_j\to\alpha$.

The partial sums increase from $v_{j-1}$ to $u_j$ in the first step of stage $j$, and decrease from $u_j$ to $v_j$ in the second step. So every partial sum $t_n$ that belongs to stage $j$ satisfies $\min(v_{j-1},v_j)\leq t_n\leq u_j$. Since $u_j\to\beta$ and $v_j\to\alpha$ are subsequences of $(t_n)$, the limit superior of $(t_n)$ is $\beta$ and its limit inferior is $\alpha$.

For $\alpha=\beta=s$ we obtain $t_n\to s$ by {prf:ref}`prop-limsup-sequences`(3). For the last statement, all rearrangements of an absolutely convergent series converge by {prf:ref}`thm-rearrangement-absolutely-convergent-series`. If a series does not converge absolutely, then it diverges itself, or it converges conditionally and has a rearrangement with $s=\infty$.
:::

A series in a Banach space all of whose rearrangements converge is called unconditionally convergent ({prf:ref}`def-unconditional-convergence`). By {prf:ref}`thm-riemann-rearrangement` this is the same as absolute convergence for series of real numbers.

:::{prf:theorem} Product of two series
:label: thm-cauchy-product-mertens

Let the series $\sum_{n=0}^\infty a_n$ converge absolutely with the sum $A$, and let the series $\sum_{n=0}^\infty b_n$ converge with the sum $B$. Let
$$
c_n=\sum_{k=0}^na_kb_{n-k}=a_0b_n+a_1b_{n-1}+\cdots+a_nb_0 .
$$
Then the series $\sum_{n=0}^\infty c_n$, the *Cauchy product* of the two series, converges with the sum $AB$. If $\sum_{n=0}^\infty b_n$ also converges absolutely, then so does $\sum_{n=0}^\infty c_n$.
:::

:::{prf:proof}
Let $A_n$ and $B_n$ be the partial sums of the first two series, and let $\delta_n=B_n-B$. Then $\delta_n\to0$. We collect the terms with the same factor $a_k$ and obtain
$$
\sum_{m=0}^{n-1}c_m=\sum_{k=0}^{n-1}a_k\sum_{m=k}^{n-1}b_{m-k}=\sum_{k=0}^{n-1}a_kB_{n-k}=A_nB+\sum_{k=0}^{n-1}a_k\delta_{n-k}.
$$
Since $A_nB\to AB$, we have to show that the last sum tends to $0$.

Let $\varepsilon>0$ and $K=\sum_{n=0}^\infty|a_n|$. The sequence $(\delta_n)$ converges, so there is a number $R$ with $|\delta_n|\leq R$ for all $n$. There is $N\geq1$ with $|\delta_n|\leq\varepsilon$ for all $n\geq N$ and $\sum_{k=N}^\infty|a_k|\leq\varepsilon$. Let $n\geq2N$. For $k<N$ we have $n-k\geq N$, and so
$$
\Bigl|\sum_{k=0}^{n-1}a_k\delta_{n-k}\Bigr|\leq\varepsilon\sum_{k=0}^{N-1}|a_k|+R\sum_{k=N}^{n-1}|a_k|\leq(K+R)\varepsilon .
$$
This proves the first statement. For the second one, $|c_n|\leq\sum_{k=0}^n|a_k||b_{n-k}|$. The numbers on the right-hand side are the terms of the Cauchy product of the series $\sum_{n=0}^\infty|a_n|$ and $\sum_{n=0}^\infty|b_n|$. By the first statement it converges, and the claim follows from {prf:ref}`thm-comparison-test-series`(2).
:::

:::{prf:example} Cauchy products
:label: ex-cauchy-products

1. Let $|q|<1$ and $a_n=b_n=q^n$. Then $c_n=(n+1)q^n$, and so $\sum_{n=0}^\infty(n+1)q^n=\frac1{(1-q)^2}$. We subtract the geometric series and obtain $\sum_{n=0}^\infty nq^n=\frac q{(1-q)^2}$. For $q=\frac12$ this is $\frac12+\frac24+\frac38+\frac4{16}+\cdots=2$.
1. Let $x$ and $y$ be real numbers, and let $E(x)=\sum_{n=0}^\infty\frac{x^n}{n!}$. By the binomial theorem the terms of the Cauchy product of the series for $E(x)$ and $E(y)$ are
$$
c_n=\sum_{k=0}^n\frac{x^k}{k!}\frac{y^{n-k}}{(n-k)!}=\frac1{n!}\sum_{k=0}^n\binom nkx^ky^{n-k}=\frac{(x+y)^n}{n!}.
$$
   So $E(x)E(y)=E(x+y)$. This is the rule for the exponential function.
1. The theorem needs the absolute convergence of one of the series. Let $a_n=b_n=\frac{(-1)^n}{\sqrt{n+1}}$. The series converges by {prf:ref}`thm-alternating-series-remainder`. The terms of its Cauchy product with itself are
$$
c_n=(-1)^n\sum_{k=0}^n\frac1{\sqrt{(k+1)(n-k+1)}}.
$$
   We have $\sqrt{(k+1)(n-k+1)}\leq\frac{(k+1)+(n-k+1)}2=\frac{n+2}2$, and so $|c_n|\geq\frac{2(n+1)}{n+2}\geq1$ for all $n$. So the terms do not tend to $0$, and the Cauchy product diverges.

:::

% history

Cauchy defines the convergence, the sum, and the remainder of a series by limits (Chapter VI, §1,
pp. 123–131 of {cite}`Cauchy1821`). In the same chapter he proves the root test and the ratio
test, the condensation test, and the convergence of alternating series. He also proves that two
absolutely convergent series can be multiplied, and he gives the series of
{prf:ref}`ex-cauchy-products`(3) to show that convergence alone is not enough (Chapter VI, §3, pp.
147–150 of {cite}`Cauchy1821`). His criterion for convergence is stated as necessary and
sufficient. Its sufficiency rests on the completeness of the real numbers, for which he gives no
argument. The criterion is also in Bolzano's paper of 1817, with the remark that it is not enough
that the terms tend to $0$, as the series $\frac12+\frac13+\frac14+\cdots$ shows (§§9–10, pp.
39–40 of {cite}`Bolzano1817`).

The test of {prf:ref}`thm-raabe-test` is proved in {cite:p}`Duhamel1839`, where it is compared
with the integral test. An article by Raabe, dated 1833 and translated into French in 1841, says
that he had proved the same test before, in the tenth volume of the journal of Ettingshausen and
Baumgartner {cite:p}`Raabe1841`. Bertrand calls it Raabe's rule and continues it by an infinite
sequence of finer tests, for which he compares a series with $\sum\frac1{n(\log n)^q}$ and with
series that contain iterated logarithms {cite:p}`Bertrand1842`. He reports that De Morgan's
treatise of 1839 has a corresponding sequence of tests, which he came to know only after he had
found his own. He takes the convergence of these series from the integral test, which he attributes
to Cauchy. Hardy says that the integral test was discovered by Maclaurin and rediscovered by Cauchy
(§174 of {cite}`Hardy1921`).

Following an observation of Dirichlet, Riemann divides the convergent series into those that remain
convergent when all their terms are made positive and the other ones. For the first class he says that the terms can be rearranged
arbitrarily, and for the second class he shows that a suitable order of the terms gives any
prescribed sum (§3 of {cite}`Riemann1868Trigonometric`). The form with a prescribed limit inferior
and limit superior is in Theorem 3.54 of {cite}`Rudin1976` and Theorem 8.33 of
{cite}`Apostol1974`. Mertens extends Cauchy's theorem on products to the case in which only one of
the two convergent series converges absolutely (pp. 182–184 of {cite}`Mertens1875`). This form is
in Theorem 3.50 of {cite}`Rudin1976` and Theorem 8.46 of {cite}`Apostol1974`.

The results of this page are also treated in Chapter VIII of {cite}`Hardy1921`, Chapter 2 of
{cite}`Abbott2015`, and Chapter 4 of {cite}`Beals2004`. The equivalence of absolute convergence
and summability for families of real numbers is in Chapter IV, §7 of {cite}`Bourbaki1989`.

% formalisation-note
In Mathlib a series is a family indexed by the natural numbers, and its sum is taken along a filter on the finite sets of indices. The convergence of the partial sums is the case of the filter `SummationFilter.conditional`, which is defined in the file `SummationFilter.lean` of the folder `Topology/Algebra/InfiniteSum`, by David Loeffler. That this is the convergence of the partial sums is stated in Tau Ceti, in the file `NatInt.lean` of the folder with the same name. Most results on tests are stated for summable families. The comparison with a summable family is in the file `InfiniteSum.lean` of the folder `Analysis/Normed/Group`, by Sébastien Gouëzel, Heather Macbeth, Johannes Hölzl, and Yury Kudryashov. The ratio test and the alternating series are in the file `Normed.lean` of the folder `Analysis/SpecificLimits`, by Anatole Dedecker, Sébastien Gouëzel, Yury Kudryashov, Dylan MacKenzie, and Patrick Massot. The integral test is in the file `SumIntegralComparisons.lean` of the folder `Analysis`, by Kevin H. Wilson and Alastair Irving, and the convergence of the differences in {prf:ref}`thm-integral-test-series`(3) is in the file of Tau Ceti with the same name. The product of two series is in the file `BigOperators.lean` of the folder `Algebra/Order/CauSeq`, by Chris Hughes and Yaël Dillies, and in the file `InfiniteSum.lean` of the folder `Analysis/Normed/Ring`, by Anatole Dedecker. Raabe's test and Riemann's rearrangement theorem were not found in Mathlib or in Tau Ceti at these commits.
