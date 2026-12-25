(sec-p-series)=
# The $p$-series

The series of reciprocal powers of the positive integers converges precisely when the exponent is strictly greater than one. The harmonic series, the case of exponent one, diverges. The argument is Cauchy's condensation test, which replaces a decreasing nonnegative series by a series of the terms at the powers of two.

This page contains the following statements.

* {prf:ref}`lem-cauchy-condensation`: Cauchy's condensation test.
* {prf:ref}`def-rational-powers`: rational powers of a positive integer.
* {prf:ref}`prop-rational-powers`: rules for rational powers.
* {prf:ref}`def-real-powers`: real powers of a positive integer.
* {prf:ref}`prop-real-powers`: rules for real powers.
* {prf:ref}`thm-p-series`: the $p$-series.
* {prf:ref}`cor-p-series-integer`: an integer exponent.
* {prf:ref}`thm-harmonic-series`: the harmonic series.

The powers $n^p$ used below, for an integer $n\ge1$ and a real exponent, are constructed on this page. The symbol $0^p$ is not defined. Throughout, $\mathbb{N}$ contains $0$, and an integer power of a positive real number is the usual product of repeated factors, with the zeroth power equal to $1$ and with negative powers taken to be reciprocals.

:::{prf:lemma} Cauchy's condensation test
:label: lem-cauchy-condensation

Let $f$ be a family of real numbers indexed by $\mathbb{N}$. Suppose that $f(n)\ge0$ for every $n$, and that $f(n)\le f(m)$ whenever $0<m\le n$. Then $f$ is summable if and only if the condensed family $k\mapsto 2^k f(2^k)$ is summable.
:::

:::{prf:proof}
Both families are nonnegative, so each is summable if and only if its finite sums are bounded ({prf:ref}`lem-nonnegative-families`). The value $f(0)$ never enters the estimates below. For each integer $j\ge0$, the integers $k$ with $2^j\le k\le 2^{j+1}-1$ are $2^j$ consecutive integers, each at least $1$, and $f(k)\le f(2^j)$ for each of them. The integers $k$ with $2^j+1\le k\le 2^{j+1}$ are also $2^j$ consecutive integers, and $f(k)\ge f(2^{j+1})$ for each of them. Therefore, for every integer $m\ge1$,

$$
\sum_{n=1}^{2^m-1}f(n)=\sum_{j=0}^{m-1}\sum_{k=2^j}^{2^{j+1}-1}f(k)\le\sum_{j=0}^{m-1}2^j f(2^j)
$$

and

$$
\sum_{n=2}^{2^m}f(n)=\sum_{j=0}^{m-1}\sum_{k=2^j+1}^{2^{j+1}}f(k)\ge\sum_{j=0}^{m-1}2^j f(2^{j+1})=\frac12\sum_{j=1}^{m}2^j f(2^j).
$$

If the condensed family is summable, the first inequality bounds the partial sums of $f$, so $f$ is summable. If $f$ is summable, the second inequality bounds the partial sums of the condensed family, so that family is summable.
:::

:::{prf:definition} Rational powers of a positive integer
:label: def-rational-powers

Let $n$ be an integer, $n\ge1$. For each integer $k\ge1$, the *$k$-th root* $n^{1/k}$ is the unique positive real number whose $k$-th power is $n$. It exists because $x\mapsto x^k$ is a strictly increasing homeomorphism of $[0,\infty]$ onto itself ({prf:ref}`thm-extended-multiplication`), and $n$ lies in $(0,\infty)$. For an integer $m\ge0$, the power $n^m$ is the product of $m$ factors equal to $n$, and $n^0=1$. For $m<0$, $n^m=1/n^{-m}$.

Let $r$ be rational, and choose integers $a$ and $k$ with $k\ge1$ and $r=a/k$. The *rational power* $n^r$ is the integer power $(n^{1/k})^a$ of the positive real number $n^{1/k}$. {prf:ref}`prop-rational-powers` shows that this number does not depend on the choice of $a$ and $k$.
:::

:::{prf:proposition} Rules for rational powers
:label: prop-rational-powers

Let $n\ge1$ be an integer, and let $r$ and $s$ be rational.

1. If $a/k=a'/k'$ with integers $k,k'\ge1$, then $(n^{1/k})^a=(n^{1/k'})^{a'}$.
1. The power $n^r$ is positive. If $n=1$, then $n^r=1$. If $r$ is an integer, the rational power agrees with the integer power.
1. One has $n^{r+s}=n^r n^s$ and $n^{-r}=1/n^r$.
1. If $r\le s$, then $n^r\le n^s$. If $n\ge2$ and $r<s$, then $n^r<n^s$.
1. For every integer $k\ge1$, $(n^k)^r=n^{kr}$. Here $n^k$ on the left is the integer power of $n$, and the outer operation is the rational power of that integer.

:::

:::{prf:proof}
For a positive real number $c$ and integers $u,v\ge0$, $(c^u)^v=c^{uv}$, by grouping the factors. The identity persists for negative exponents, because $c^{-m}=1/c^m$ for $m>0$ and both sides of the identity are replaced by their reciprocals when an exponent changes sign.

(1) Let $b=n^{1/(kk')}$. Then $(b^{k'})^k=b^{kk'}=n$, so uniqueness of positive roots gives $b^{k'}=n^{1/k}$. Likewise $b^k=n^{1/k'}$. Since $ak'=a'k$,

$$
(n^{1/k})^a=(b^{k'})^a=b^{ak'}=b^{a'k}=(b^k)^{a'}=(n^{1/k'})^{a'}.
$$

(2) An integer power of a positive real number is positive. If $n=1$, then $1^{1/k}=1$ and $1^a=1$. If $r=m/1$, then $n^{1/1}=n$, so the rational power is the integer power $n^m$.

(3) Write $r=a/k$ and $s=b/k$ with a common positive denominator. Then $n^r n^s=(n^{1/k})^{a+b}=n^{(a+b)/k}=n^{r+s}$. Taking $s=-r$ and using $n^0=1$ gives $n^{-r}=1/n^r$.

(4) If $c>1$ and $a\ge1$ is an integer, then $c^a>1$ by induction on $a$, and if $0<c<1$ then $c^a<1$. Let $r=a/k>0$. The root $n^{1/k}$ is at least $1$, because its $k$-th power is $n\ge1$ and $x\mapsto x^k$ is strictly increasing. So $n^r\ge1$. If $n\ge2$, the root is greater than $1$, for otherwise its $k$-th power would be at most $1$. So $n^r>1$. For $r\le s$, the identity $n^s=n^r n^{s-r}$ and the sign of $s-r$ give both claims.

(5) Let $r=a/b$ with $b\ge1$. The positive number $(n^{1/b})^k$ has $b$-th power $n^k$, so it equals $(n^k)^{1/b}$. Raising to the $a$-th power gives $(n^k)^r=(n^{1/b})^{ka}=n^{kr}$.
:::

:::{prf:definition} Real powers of a positive integer
:label: def-real-powers

Let $n\ge1$ be an integer and let $p$ be a real number. The set of rational powers $n^r$ with $r\le p$ is nonempty: if $p\ge0$ it contains $n^0=1$, and if $p<0$ the Archimedean property of $\mathbb{R}$ ({prf:ref}`def-archimedean`) supplies a positive integer $m$ with $-p<m$, so that the rational number $-m$ is at most $p$. The set is bounded above: the same property supplies an integer $m>p$, and then $n^r\le n^m$ whenever $r\le p$, by {prf:ref}`prop-rational-powers`. The real line is a linear continuum, so this nonempty set has a supremum in $\mathbb{R}$ ({prf:ref}`ex-complete-linear-orders` and {prf:ref}`def-complete-linear-order`). The *real power* $n^p$ is that supremum. If $p$ is rational, this supremum is the rational power $n^p$, which is the largest element of the set.
:::

:::{prf:proposition} Rules for real powers
:label: prop-real-powers

Let $n\ge1$ be an integer, and let $p$ and $q$ be real numbers.

1. The power $n^p$ is positive, $1^p=1$, and $n^0=1$. If $p$ is an integer, the real power agrees with the integer power.
1. If $p\le q$, then $n^p\le n^q$. If $n\ge2$ and $p<q$, then $n^p<n^q$.
1. One has $n^{p+q}=n^p n^q$ and $n^{-p}=1/n^p$. For every integer $k\ge0$, $n^{kp}=(n^p)^k$ and $(n^k)^p=n^{kp}$.
1. If $p\ge0$ and $1\le m\le n$, then $m^p\le n^p$. The map sending each positive integer to its power $-p$ is therefore decreasing.
1. One has $2^t<1$ if and only if $t<0$, $2^t=1$ if and only if $t=0$, and $2^t>1$ if and only if $t>0$.

:::

:::{prf:proof}
(1) Every rational power is positive, and at least one rational exponent is at most $p$, so the supremum is positive. If $n=1$, every rational power is $1$. The rational power $n^0=1$ is the largest rational power with exponent at most $0$, so the real power $n^0$ equals $1$. An integer is rational, and {prf:ref}`def-real-powers` already identifies the two powers in that case. {prf:ref}`prop-rational-powers` identifies the rational power with the integer power.

(2) If $p\le q$, every rational at most $p$ is at most $q$, so the first supremum is at most the second. Suppose that $n\ge2$ and $p<q$. The rationals are dense ({prf:ref}`prop-rationals-irrationals-dense`), so there are rationals $w,u,v$ with $p<w<u<v<q$. For every rational $r\le p$ one has $r<w$, hence $n^r\le n^w$, and $n^w<n^u$ by {prf:ref}`prop-rational-powers`. Thus $n^p\le n^w<n^u<n^v\le n^q$.

(3) Let $r$ be rational. The rational numbers $t\le p+r$ are exactly the numbers $u+r$ with $u$ rational and $u\le p$, and $n^{u+r}=n^u n^r$. The supremum of a set of positive reals multiplied by the positive constant $n^r$ is $n^r$ times the supremum, so $n^{p+r}=n^p n^r$.

The roots of $n$ tend to $1$. If $n=1$ they are equal to $1$. If $n\ge2$, then $n^{1/k}>1$. Let $\varepsilon>0$. The inequality $(1+\varepsilon)^k\ge1+k\varepsilon$ was established in the proof of {prf:ref}`thm-geometric-series`. Since $\mathbb{R}$ is Archimedean, $1+k\varepsilon>n$ for large $k$, and therefore $n^{1/k}<1+\varepsilon$.

The reciprocal rule follows. The rational exponents at most $-p$ are the numbers $-s$ with $s$ rational and $s\ge p$, so $n^{-p}$ is the supremum of the numbers $1/n^s$ for such $s$. Part (2) gives $n^s\ge n^p$, hence $1/n^s\le1/n^p$. In the other direction, the rational shift already proved yields $n^{p+1/k}=n^p\,n^{1/k}$, so $1/n^{p+1/k}=1/(n^p\,n^{1/k})$. Continuity of multiplication on the reals gives $n^p\,n^{1/k}\to n^p$ ({prf:ref}`thm-extended-multiplication`), and the limit is positive. The map $x\mapsto 1/x$ is continuous at every positive real ({prf:ref}`prop-extended-inversion`), so these reciprocals tend to $1/n^p$. Each of them is one of the numbers $1/n^s$, hence is at most $n^{-p}$. If $n^{-p}$ were strictly less than $1/n^p$, the reciprocals could not eventually lie within half that difference of $1/n^p$. Thus $n^{-p}\ge 1/n^p$, and the two bounds give equality.

For the sum of exponents, first let $r\le q$ be rational. Then $p+r\le p+q$, so $n^{p+r}=n^p n^r\le n^{p+q}$ by the weak comparison in (2). The power $n^q$ is the supremum of the rational powers $n^r$ with $r\le q$. For every real $\delta>0$ there is therefore a rational $r\le q$ with $n^q-\delta<n^r$. Multiplying by the positive constant $n^p$ gives $n^p n^q-n^p\delta<n^p n^r=n^{p+r}\le n^{p+q}$. Since $\delta$ is arbitrary, $n^p n^q\le n^{p+q}$.

For the reverse inequality, take a rational $t\le p+q$. Suppose first that $t<p+q$. Density of the rationals supplies a rational $r$ with $t-p<r<q$ ({prf:ref}`prop-rationals-irrationals-dense`). Then $t-r<p$, so $t-r\le p$, and $r\le q$. The rational rule and (2) give $n^t=n^{t-r}n^r\le n^p n^q$. Suppose now that $t=p+q$, so that this sum is itself rational. If $n=1$, then $n^t=1=n^p n^q$. If $n\ge2$, the rational rule gives $n^t=n^{t-1/k}n^{1/k}$ for every integer $k\ge1$. The exponent $t-1/k$ is rational and strictly less than $p+q$, so the case already treated yields $n^{t-1/k}\le n^p n^q$, and therefore $n^t\le n^p n^q\,n^{1/k}$. The roots $n^{1/k}$ tend to $1$. If $n^t>n^p n^q$, the ratio $n^t/(n^p n^q)$ would be a real number strictly greater than $1$, and it would exceed $n^{1/k}$ for every large $k$, which is impossible. Thus $n^t\le n^p n^q$. Every rational power with exponent at most $p+q$ is therefore at most $n^p n^q$, and $n^{p+q}\le n^p n^q$.

The rule $n^{kp}=(n^p)^k$ for an integer $k\ge0$ follows by induction from the addition formula. For the remaining identity, if $k=0$ then $n^k=1$ and $kp=0$, so both sides equal $1$ by (1). Now let $k\ge1$. The rational case is {prf:ref}`prop-rational-powers`. For a real exponent,

$$
(n^k)^p=\sup\bigl\{(n^k)^r:r\le p,\; r\text{ rational}\bigr\}=\sup\bigl\{n^{kr}:r\le p,\; r\text{ rational}\bigr\},
$$

The two sets are equal by {prf:ref}`prop-rational-powers`.
If $r\le p$, then $kr\le kp$, so the supremum is at most $n^{kp}$. If $s\le kp$ is rational, then $s/k\le p$ and $n^s=(n^k)^{s/k}\le(n^k)^p$. So $n^{kp}\le(n^k)^p$.

(4) Let $p\ge0$ and $1\le m\le n$. For an integer $l\ge0$, $m^l\le n^l$ by induction. For a rational $r=a/b\ge0$, the inequality $m^{1/b}\le n^{1/b}$ holds because $x\mapsto x^b$ is strictly increasing, and raising to the $a$-th power preserves it. If $r\le0$, then $m^r\le m^0=1=n^0\le n^p$. If $0<r\le p$, then $m^r\le n^r\le n^p$. Every rational power of $m$ with exponent at most $p$ is at most $n^p$, so $m^p\le n^p$. The reciprocal powers $n^{-p}=1/n^p$ are therefore decreasing in the positive integer $n$.

(5) If $t<0$, then $2^t=1/2^{-t}$ and $-t>0$, so $2^{-t}>2^0=1$ by (2). Thus $2^t<1$. The case $t=0$ is (1), and if $t>0$ then $2^t>1$ by (2).
:::

:::{prf:theorem} The $p$-series
:label: thm-p-series

Let $p$ be a real number. The family $n\mapsto n^{-p}$, indexed by the positive integers, is summable if and only if $p>1$.
:::

:::{prf:proof}
The terms are positive by {prf:ref}`prop-real-powers`.

Suppose that $p<0$. For every integer $n\ge1$, the exponent $-p$ is positive, so {prf:ref}`prop-real-powers` gives $n^{-p}\ge1^{-p}=1$. The terms do not tend to $0$. The codomain is a commutative topological group, so the family is not summable ({prf:ref}`prop-summable-tendsto-zero`). Also $p>1$ is false.

Suppose that $p\ge0$. Let $f$ be the family indexed by $\mathbb{N}$ with $f(0)=0$ and $f(n)=n^{-p}$ for $n\ge1$. Every finite sum of $f$ equals the sum of $n\mapsto n^{-p}$ over the positive indices in that finite set, and every finite sum of the family on the positive integers arises in this way. The two nonnegative families therefore have the same finite sums, so one is summable if and only if the other is ({prf:ref}`lem-nonnegative-families`). On the positive integers the map $n\mapsto n^{-p}$ is decreasing ({prf:ref}`prop-real-powers`), and $f$ is nonnegative, so $f(n)\le f(m)$ whenever $0<m\le n$. Cauchy's condensation test applies to $f$ ({prf:ref}`lem-cauchy-condensation`). The condensed term of index $k$ is

$$
2^k\cdot f(2^k)=2^k\cdot(2^k)^{-p}=2^k/(2^k)^p=2^k/2^{kp}=2^{k(1-p)}=(2^{1-p})^k,
$$

where $2^k\ge1$ and the identities are the rules of {prf:ref}`prop-real-powers`. By the same proposition, $0<2^{1-p}<1$ if and only if $p>1$, while $2^{1-p}\ge1$ if $0\le p\le1$. If $p>1$, the condensed family is a convergent geometric series ({prf:ref}`thm-geometric-series`), so $f$ is summable, and therefore so is the family on the positive integers. If $0\le p\le1$, the condensed terms are at least $1$ and do not tend to $0$, so neither the condensed family nor $f$ is summable, and neither is the family on the positive integers.
:::

:::{prf:corollary} An integer exponent
:label: cor-p-series-integer

Let $p$ be a natural number. The series $\sum_{n=1}^{\infty}1/n^p$, in which $n^p$ is the ordinary integer power and the summand is $1$ when $p=0$, converges if and only if $p>1$.
:::

:::{prf:proof}
For each integer $n\ge1$, the integer power $n^p$ equals the real power ({prf:ref}`prop-real-powers`), so $1/n^p=n^{-p}$. {prf:ref}`thm-p-series` gives the criterion. In particular the series converges if and only if $p\ge2$.
:::

:::{prf:theorem} The harmonic series
:label: thm-harmonic-series

The ordered partial sums $\sum_{k=1}^{n}1/k$ are unbounded above. For every real number $y$ there is an integer $N$ such that the partial sum is greater than $y$ whenever $n\ge N$. The family $k\mapsto 1/k$, indexed by the positive integers, is not summable.
:::

:::{prf:proof}
Let $H_n=\sum_{k=1}^{n}1/k$. This sequence increases. For each integer $m\ge0$ and each $k$ with $2^m+1\le k\le 2^{m+1}$, one has $1/k\ge1/2^{m+1}$, and the block contains $2^m$ such integers, so its sum is at least $1/2$. Starting from $H_1=1$ and adding the $m$ blocks that end at $2,4,\ldots,2^m$ gives $H_{2^m}\ge1+m/2$. The order of $\mathbb{R}$ is Archimedean ({prf:ref}`def-archimedean`), so these lower bounds are not bounded above. For every real $y$ there is therefore an index beyond which $H_n>y$ ({prf:ref}`thm-monotone-convergence`).

The sums $H_n$ are finite sums of the nonnegative family $k\mapsto 1/k$. They are not bounded above, so the finite sums of this family are not bounded above. The family is therefore not summable ({prf:ref}`lem-nonnegative-families`).
:::

% history

This page does not attribute the rational powers of a positive integer, the rules for those powers, the
real powers of a positive integer, the rules for those powers, the $p$-series, the case of an integer
exponent, or the harmonic series.

The name Cauchy's condensation test is the name of {prf:ref}`lem-cauchy-condensation`. This scan of the
38th lesson cited on [the geometric series](#sec-geometric-series) was not the source of that lemma. The page does not
attribute the lemma or the $p$-series to that lesson: those statements were not on the page that was read.

% formalisation-note

The formalisation note is written in a later pass.
