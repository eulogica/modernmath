(sec-prime-numbers)=
# Prime numbers

A prime number is an integer greater than $1$ whose only positive divisors are $1$ and itself. Every positive integer is a product of prime
numbers in exactly one way, up to the order of the factors. There are infinitely many prime numbers, and by Bertrand's postulate there is
one among the numbers $n+1,\dots,2n$ for every integer $n\geq1$. The exponent of a prime number $p$ in a factorial or in a binomial
coefficient can be read off from digits in base $p$, and this is the main tool in the proof of Bertrand's postulate. It also shows that for
every integer $n\geq2$ there are at least $\frac{n\log2}{\log n}-1$ prime numbers up to $n$. Hence for every positive integer with $k$
binary digits there is a prime number that is at most $(k+1)^2$ and does not divide it.

This page contains the following statements.

- {prf:ref}`def-greatest-common-divisor`: greatest common divisors and coprime integers.
- {prf:ref}`thm-bezout-identity`: Bézout's identity.
- {prf:ref}`prop-coprime-divisibility`: divisibility and coprime integers.
- {prf:ref}`def-prime-number`: prime numbers.
- {prf:ref}`prop-least-prime-divisor`: the least prime divisor.
- {prf:ref}`thm-euclid-lemma`: Euclid's lemma.
- {prf:ref}`thm-infinitely-many-primes`: there are infinitely many prime numbers.
- {prf:ref}`thm-fundamental-theorem-arithmetic`: the fundamental theorem of arithmetic.
- {prf:ref}`def-p-adic-valuation`: the $p$-adic valuation of an integer.
- {prf:ref}`prop-valuation-rules`: divisibility in terms of valuations.
- {prf:ref}`thm-legendre-formula`: Legendre's formula for factorials.
- {prf:ref}`thm-kummer-binomial`: Kummer's theorem on binomial coefficients.
- {prf:ref}`lem-prime-factors-binomial`: bounds for the prime powers in binomial coefficients.
- {prf:ref}`lem-primorial-bound`: a bound for the product of the prime numbers up to $n$.
- {prf:ref}`thm-bertrand-postulate`: Bertrand's postulate.
- {prf:ref}`def-prime-counting-function`: the prime-counting function and the $k$-th prime number.
- {prf:ref}`prop-prime-counting-lower-bound`: a lower bound for the number of prime numbers up to $n$.
- {prf:ref}`cor-kth-prime-bound`: the $k$-th prime number is at most $k^2$ for $k\geq2$.
- {prf:ref}`cor-prime-avoiding-integer`: small prime numbers that avoid a finite set, or that do not divide a given integer.

For integers $a$ and $b$ we write $a\mid b$ if $a$ divides $b$, that is, if $b=ac$ for an integer $c$. So every integer divides $0$. If
$n\geq1$ and $a$ are integers, there are unique integers $q$ and $r$ with $a=qn+r$ and $0\leq r<n$, and we write $r=a\bmod n$. For a real
number $x$ let $\lfloor x\rfloor$ be the largest integer that is at most $x$. The empty product is $1$. Products and sums over $p$ run over
prime numbers.

:::{prf:definition} Greatest common divisor
:label: def-greatest-common-divisor

Let $a$ and $b$ be integers. If they are not both $0$, their *greatest common divisor* $\gcd(a,b)$ is the largest integer that divides
both $a$ and $b$. Moreover $\gcd(0,0)=0$. The integers $a$ and $b$ are *coprime* if $\gcd(a,b)=1$. If $a$ and $b$ are positive, their
*least common multiple* $\operatorname{lcm}(a,b)$ is the smallest positive integer that is divisible by $a$ and by $b$.
:::

:::{prf:theorem} Bézout's identity
:label: thm-bezout-identity

Let $a$ and $b$ be integers. There are integers $x$ and $y$ with $ax+by=\gcd(a,b)$. An integer divides both $a$ and $b$ if and only if it
divides $\gcd(a,b)$.
:::

:::{prf:proof}
If $a=b=0$, then $\gcd(a,b)=0$, and both claims are clear. Otherwise let $I$ be the set of all integers $ax+by$ with integers $x$ and $y$.
It contains $a$, $b$, $-a$, and $-b$, so it has a positive element. Let $e=ax+by$ be the smallest positive element of $I$, and write
$a=qe+r$ with $0\leq r<e$. Then $r=a-qe$ belongs to $I$, so $r=0$ by the choice of $e$, and $e$ divides $a$. In the same way $e$ divides
$b$. Conversely, an integer that divides $a$ and $b$ divides $ax+by=e$. So the common divisors of $a$ and $b$ are the divisors of $e$. The
largest one is $e$, that is, $e=\gcd(a,b)$.
:::

:::{prf:proposition} Divisibility and coprime integers
:label: prop-coprime-divisibility

Let $a$, $b$, $c$, and $n$ be integers.

1. The integers $a$ and $b$ are coprime if and only if there are integers $x$ and $y$ with $ax+by=1$.
1. If $a\mid bc$ and $a$ and $b$ are coprime, then $a\mid c$.
1. If $a\mid c$ and $b\mid c$ and $a$ and $b$ are coprime, then $ab\mid c$.
1. If $a$ and $b$ are both coprime to $n$, then $ab$ is coprime to $n$.
1. If $d=\gcd(a,b)$ is not $0$, then $\frac ad$ and $\frac bd$ are coprime.
:::

:::{prf:proof}
(1) If $a$ and $b$ are coprime, we use {prf:ref}`thm-bezout-identity`. If $ax+by=1$, then $a$ and $b$ are not both $0$, and every common
divisor of $a$ and $b$ divides $1$.

(2) and (3) Let $ax+by=1$. Then $c=acx+bcy$. If $a\mid bc$, then $a$ divides both terms. If $a\mid c$ and $b\mid c$, then $ab$ divides both
terms.

(4) Let $ax+ny=1$ and $bx'+ny'=1$. The product of these equations has the form $ab\,xx'+nz=1$ with an integer $z$, so (1) applies.

(5) We divide an equation $ax+by=d$ by $d$ and apply (1).
:::

:::{prf:definition} Prime number
:label: def-prime-number

A *prime number*, or a *prime*, is an integer $p\geq2$ whose only positive divisors are $1$ and $p$. An integer $n\geq2$ that is
not a prime number is called *composite*.
:::

:::{prf:proposition} Least prime divisor
:label: prop-least-prime-divisor

Let $n\geq2$ be an integer, and let $p$ be the smallest divisor of $n$ that is greater than $1$. Then $p$ is a prime number. If $n$ is
composite, then $p^2\leq n$. So $n$ is a prime number if it is not divisible by a prime number $q$ with $q^2\leq n$.
:::

:::{prf:proof}
A divisor of $p$ is also a divisor of $n$, so $p$ has no divisor $d$ with $1<d<p$. Let $n$ be composite. Then $p\neq n$, so $m=\frac np$ is
a divisor of $n$ that is greater than $1$. Hence $p\leq m$ and $p^2\leq pm=n$. The last claim follows with $q=p$.
:::

:::{prf:theorem} Euclid's lemma
:label: thm-euclid-lemma

1. If a prime number divides a product of finitely many integers, then it divides one of the factors.
1. Let $p\geq2$ be an integer such that for all integers $a$ and $b$ with $p\mid ab$ we have $p\mid a$ or $p\mid b$. Then $p$ is a prime
   number.
:::

:::{prf:proof}
(1) Let $p$ be a prime number with $p\mid ab$, and suppose that $p$ does not divide $a$. Then $\gcd(p,a)$ is a positive divisor of $p$
different from $p$, so it is $1$. By {prf:ref}`prop-coprime-divisibility`(2) we get $p\mid b$. This is the case of two factors. The
general case follows by induction on the number of factors, because $p$ does not divide the empty product $1$.

(2) Let $p=cd$ with positive integers $c$ and $d$. Then $p\mid cd$, so $p$ divides one of the two factors, say $c$. Since $c\leq p$, we have
$c=p$ and $d=1$. So $1$ and $p$ are the only positive divisors of $p$.
:::

:::{prf:theorem} Infinitely many primes
:label: thm-infinitely-many-primes

For every integer $n\geq0$ there is a prime number $p>n$. So there are infinitely many prime numbers.
:::

:::{prf:proof}
By {prf:ref}`prop-least-prime-divisor` there is a prime number $p$ that divides $n!+1\geq2$. If $p\leq n$, then $p$ divides $n!$,
and so it divides $1$, which is impossible.
:::

:::{prf:theorem} Fundamental theorem of arithmetic
:label: thm-fundamental-theorem-arithmetic

Every positive integer is a product of prime numbers. The factors are determined up to their order: if
$p_1p_2\cdots p_r=q_1q_2\cdots q_s$ with prime numbers $p_i$ and $q_j$, then $r=s$, and $q_1,\dots,q_s$ is a rearrangement of
$p_1,\dots,p_r$.
:::

:::{prf:proof}
The integer $1$ is the empty product. Let $n\geq2$. By {prf:ref}`prop-least-prime-divisor` there is a prime divisor $p$ of $n$, and
$\frac np<n$ is a product of prime numbers by induction. So $n$ is one too.

For the uniqueness we use induction on $r$. If $r=0$, the product is $1$, so $s=0$. Let $r\geq1$. Then $s\geq1$, and by
{prf:ref}`thm-euclid-lemma`(1) the prime number $p_r$ divides one of the numbers $q_j$. The only divisor of $q_j$ that is greater than
$1$ is $q_j$, so $p_r=q_j$. We cancel this factor on both sides and apply the induction hypothesis.
:::

:::{prf:definition} Valuation
:label: def-p-adic-valuation

Let $p$ be a prime number and let $n\geq1$ be an integer. The *$p$-adic valuation* $v_p(n)$ is the number of times that $p$ occurs in
the factorisation of $n$ into prime numbers ({prf:ref}`thm-fundamental-theorem-arithmetic`).
:::

So $v_p(n)=0$ for all but finitely many $p$, and $n=\prod_pp^{v_p(n)}$. Hence the numbers $v_p(n)$ determine $n$. By the uniqueness of the
factorisation, every family of nonnegative integers, indexed by the prime numbers, that has only finitely many nonzero members occurs as the
family of the valuations of an integer $n\geq1$.

:::{prf:proposition} Divisibility and valuations
:label: prop-valuation-rules

Let $m$ and $n$ be positive integers.

1. We have $v_p(mn)=v_p(m)+v_p(n)$ for all prime numbers $p$.
1. We have $m\mid n$ if and only if $v_p(m)\leq v_p(n)$ for all prime numbers $p$. In particular, $p^k\mid n$ if and only if
   $k\leq v_p(n)$.
1. For all prime numbers $p$ the valuation $v_p(\gcd(m,n))$ is the minimum of $v_p(m)$ and $v_p(n)$, and $v_p(\operatorname{lcm}(m,n))$
   is their maximum. So $\gcd(m,n)\operatorname{lcm}(m,n)=mn$, and $m$ and $n$ are coprime if and only if no prime number divides both of
   them.
1. The integer $n$ is the square of an integer if and only if $v_p(n)$ is even for all prime numbers $p$.
:::

:::{prf:proof}
(1) The product of a factorisation of $m$ and one of $n$ is a factorisation of $mn$. By {prf:ref}`thm-fundamental-theorem-arithmetic` it
is the only one.

(2) If $n=mk$, then $v_p(n)=v_p(m)+v_p(k)\geq v_p(m)$ by (1). Conversely, let $v_p(m)\leq v_p(n)$ for all $p$, and let
$k=\prod_pp^{v_p(n)-v_p(m)}$. Then $mk=n$. The second claim is the case $m=p^k$.

(3) Let $d=\prod_pp^{\min(v_p(m),v_p(n))}$. By (2) the positive common divisors of $m$ and $n$ are the positive divisors of $d$, and the
largest one is $d$. Let $l=\prod_pp^{\max(v_p(m),v_p(n))}$. By (2) the positive common multiples of $m$ and $n$ are the positive multiples
of $l$, and the smallest one is $l$. Since $\min(i,j)+\max(i,j)=i+j$, the formula for the product follows from (1). We have $d=1$ if and
only if $\min(v_p(m),v_p(n))=0$ for all $p$, and by (2) this says that no $p$ divides both $m$ and $n$.

(4) If $n=m^2$ with a positive integer $m$, then $v_p(n)=2v_p(m)$ by (1). If all $v_p(n)$ are even, then $n$ is the square of
$\prod_pp^{v_p(n)/2}$.
:::

:::{prf:theorem} Legendre's formula
:label: thm-legendre-formula

Let $p$ be a prime number, let $n\geq0$ be an integer, and let $s_p(n)$ be the sum of the digits of $n$ in base $p$. Then

$$
v_p(n!)=\sum_{i=1}^\infty\Bigl\lfloor\frac n{p^i}\Bigr\rfloor=\frac{n-s_p(n)}{p-1}.
$$

The terms of the sum with $p^i>n$ are $0$.
:::

:::{prf:proof}
By {prf:ref}`prop-valuation-rules`(2), $v_p(m)$ is the number of integers $i\geq1$ with $p^i\mid m$. We sum over $m=1,\dots,n$. By
{prf:ref}`prop-valuation-rules`(1) the result is $v_p(n!)$. On the other hand, for each $i\geq1$ exactly
$\lfloor\frac n{p^i}\rfloor$ of the numbers $1,\dots,n$ are divisible by $p^i$. This gives the first equation.

Let $n=\sum_{j=0}^ka_jp^j$ with digits $0\leq a_j\leq p-1$. Since $\sum_{j<i}a_jp^j<p^i$, we have
$\lfloor\frac n{p^i}\rfloor=\sum_{j=i}^ka_jp^{j-i}$. So the sum over all $i\geq1$ is

$$
\sum_{j=1}^ka_j(1+p+\dots+p^{j-1})=\sum_{j=0}^ka_j\frac{p^j-1}{p-1}=\frac{n-s_p(n)}{p-1}.
$$
:::

:::{prf:theorem} Kummer's theorem
:label: thm-kummer-binomial

Let $p$ be a prime number and let $0\leq k\leq n$ be integers. Then $v_p\bigl(\binom nk\bigr)$ is the number of integers $i\geq1$ with

$$
(k\bmod p^i)+\bigl((n-k)\bmod p^i\bigr)\geq p^i.
$$

This is the number of carries when $k$ and $n-k$ are added in base $p$.
:::

:::{prf:proof}
We have $n!=\binom nkk!(n-k)!$. By {prf:ref}`prop-valuation-rules`(1) and {prf:ref}`thm-legendre-formula`,

$$
v_p\Bigl(\binom nk\Bigr)=\sum_{i=1}^\infty\Bigl(\Bigl\lfloor\frac n{p^i}\Bigr\rfloor-\Bigl\lfloor\frac k{p^i}\Bigr\rfloor
-\Bigl\lfloor\frac{n-k}{p^i}\Bigr\rfloor\Bigr).
$$

Let $r=k\bmod p^i$ and $s=(n-k)\bmod p^i$. Then $n=p^i\bigl(\lfloor\frac k{p^i}\rfloor+\lfloor\frac{n-k}{p^i}\rfloor\bigr)+r+s$ and
$0\leq r+s<2p^i$. So the term with the index $i$ is $1$ if $r+s\geq p^i$, and it is $0$ otherwise. The numbers $r$ and $s$ are formed by the
last $i$ digits of $k$ and $n-k$. So $r+s\geq p^i$ says that there is a carry to the digit at $p^i$.
:::

:::{prf:lemma} Prime powers in binomial coefficients
:label: lem-prime-factors-binomial

Let $p$ be a prime number and let $n\geq1$ be an integer.

1. Let $0\leq k\leq n$ and $e=v_p\bigl(\binom nk\bigr)$. Then $p^e\leq n$. So $e\leq1$ if $p^2>n$.
1. If $n\geq3$ and $\frac{2n}3<p\leq n$, then $p$ does not divide $\binom{2n}n$.
:::

:::{prf:proof}
(1) An integer $i\geq1$ as in {prf:ref}`thm-kummer-binomial` satisfies $p^i\leq k+(n-k)=n$. So if $j\geq0$ is the largest integer with
$p^j\leq n$, there are at most $j$ such integers $i$, and $e\leq j$.

(2) We have $p>2$, because $\frac{2n}3\geq2$. We apply {prf:ref}`thm-kummer-binomial` to $\binom{2n}n$. Since $p\leq n<\frac{3p}2$, we
have $n\bmod p=n-p$, and $2(n-p)<p$. So $i=1$ does not count. For $i\geq2$ we have $p^i\geq p^2\geq3p>2n\geq2(n\bmod p^i)$, so $i$ does not
count either. Hence $v_p\bigl(\binom{2n}n\bigr)=0$.
:::

:::{prf:lemma} Product of the primes up to a bound
:label: lem-primorial-bound

For every integer $n\geq0$,

$$
\prod_{p\leq n}p\leq4^n.
$$
:::

:::{prf:proof}
We use induction on $n$. The products for $n=0,1,2$ are $1$, $1$, and $2$. Let $n\geq3$. If $n$ is even, it is not a prime number, so the
product is the same as for $n-1$. Let $n=2m+1$ with $m\geq1$. The integer

$$
\binom{2m+1}m=\frac{(2m+1)\cdot2m\cdots(m+2)}{m!}
$$

is divisible by every prime number $p$ with $m+2\leq p\leq2m+1$. Indeed, $p$ divides the numerator, which is the product of the binomial
coefficient and $m!$, and by {prf:ref}`thm-euclid-lemma` it does not divide $m!$. So it is divisible by the product of these prime
numbers, by {prf:ref}`prop-coprime-divisibility`(3) and (4). The numbers $\binom{2m+1}m$ and $\binom{2m+1}{m+1}$ are equal, and both
are terms of the binomial expansion of $(1+1)^{2m+1}$. Hence $\binom{2m+1}m\leq\frac12\cdot2^{2m+1}=4^m$. With the induction hypothesis for
$m+1<n$ we obtain

$$
\prod_{p\leq2m+1}p\leq4^{m+1}\binom{2m+1}m\leq4^{m+1}4^m=4^{2m+1}.
$$
:::

:::{prf:theorem} Bertrand's postulate
:label: thm-bertrand-postulate

For every integer $n\geq1$ there is a prime number $p$ with $n<p\leq2n$. In particular, if $p$ is a prime number and $q$ is the next one,
then $q<2p$.
:::

:::{prf:proof}
First let $n<512$. In the sequence

$$
2,\ 3,\ 5,\ 7,\ 13,\ 23,\ 43,\ 83,\ 163,\ 317,\ 631
$$

of prime numbers each one is smaller than twice the preceding one. Let $p$ be the first number of the sequence with $p>n$. If $p=2$, then
$n=1$ and $p=2n$. Otherwise the number $p'$ before $p$ satisfies $p'\leq n$, and so $p<2p'\leq2n$.

Now let $n\geq512$, and suppose that there is no prime number $p$ with $n<p\leq2n$. Let $N=\binom{2n}n$. It is the largest of the binomial
coefficients $\binom{2n}k$. The sum of these numbers is $4^n$, and $\binom{2n}0+\binom{2n}{2n}=2\leq N$. So $4^n\leq2nN$. A prime divisor
$p$ of $N$ divides $(2n)!$, so $p\leq2n$ by {prf:ref}`thm-euclid-lemma`. By the assumption $p\leq n$, and by
{prf:ref}`lem-prime-factors-binomial`(2) we have $p\leq\frac{2n}3$. By {prf:ref}`lem-prime-factors-binomial`(1) the exact power of $p$
that divides $N$ is at most $2n$, and it is $p$ if $p>\sqrt{2n}$. There are at most $\sqrt{2n}-1$ prime numbers $p\leq\sqrt{2n}$, because
$1$ is not a prime number. The integer $N$ is the product of the exact powers of its prime divisors
({prf:ref}`thm-fundamental-theorem-arithmetic`). With {prf:ref}`lem-primorial-bound` we get

$$
4^n\leq2nN\leq2n\cdot(2n)^{\sqrt{2n}-1}\cdot\prod_{p\leq2n/3}p\leq(2n)^{\sqrt{2n}}\,4^{2n/3}.
$$

Let $x=\sqrt{2n}\geq32$. Then $4^{n/3}=2^{x^2/3}$ and $(2n)^{\sqrt{2n}}=x^{2x}$. So $2^{x^2/3}\leq x^{2x}$, that is, $2^{x/6}\leq x$. But
the function $\frac{2^{x/6}}x$ is increasing for $x\geq\frac6{\log2}$, in particular for $x\geq32$, and its value at $32$ is $2^{1/3}>1$.
This is a contradiction.

For the last claim take $n=p$. There is a prime number in $p+1,\dots,2p$, and it is not $2p$, because $2p$ is composite.
:::

:::{prf:definition} Prime-counting function
:label: def-prime-counting-function

For a real number $x$ let $\pi(x)$ be the number of the prime numbers $p$ with $p\leq x$. The function $\pi$ is the *prime-counting
function*. By {prf:ref}`thm-infinitely-many-primes` the prime numbers form an infinite sequence $p_1<p_2<p_3<\cdots$. The number $p_k$ is
the *$k$-th prime number*.
:::

So $p_1=2$, $p_2=3$, $p_3=5$, $p_4=7$, and $\pi(p_k)=k$ for all $k\geq1$.

:::{prf:proposition} Lower bound for the number of primes
:label: prop-prime-counting-lower-bound

Let $n\geq2$ be an integer. Then

$$
2^n\leq n^{\pi(n)+1}.
$$

So $\pi(n)\log n\geq n\log2-\log n$, that is, $\pi(n)\geq\frac{n\log2}{\log n}-1$. Here $\log$ is the natural logarithm.
:::

:::{prf:proof}
Let $M=n^{\pi(n)}$. Since $n\geq2$, the prime number $2$ is counted by $\pi(n)$. So $\pi(n)\geq1$ and $M\geq n\geq2$.

Let $k$ be an integer with $1\leq k\leq n-1$, and let $N=\binom nk$. The integer $N$ divides $n!$, because $n!=N\,k!\,(n-k)!$. So a prime
divisor of $N$ divides one of the factors $1,\dots,n$ of $n!$ by {prf:ref}`thm-euclid-lemma`(1), and hence it is at most $n$. By
{prf:ref}`lem-prime-factors-binomial`(1) we have $p^{v_p(N)}\leq n$ for every prime number $p$. Therefore

$$
N=\prod_{p\leq n}p^{v_p(N)}\leq n^{\pi(n)}=M.
$$

By the binomial theorem, $2^n$ is the sum of the numbers $\binom nk$ with $0\leq k\leq n$. The terms for $k=0$ and $k=n$ are $1$, and the
other $n-1$ terms are at most $M$. Since $2\leq M$, we get

$$
2^n\leq2+(n-1)M\leq nM=n^{\pi(n)+1}.
$$

The logarithm is increasing, so $n\log2\leq(\pi(n)+1)\log n$. This is the second inequality. The third one follows, because $\log n>0$.
:::

For $n=100$ the proposition gives $\pi(100)\geq15$. In fact $\pi(100)=25$.

:::{prf:corollary} Bound for the $k$-th prime number
:label: cor-kth-prime-bound

For every integer $k\geq2$ the $k$-th prime number $p_k$ satisfies $p_k\leq k^2$.
:::

:::{prf:proof}
We have $p_2=3\leq4$, $p_3=5\leq9$, and $p_4=7\leq16$. Let $k\geq5$, and suppose that $p_k>k^2$. Then only the $k-1$ numbers
$p_1,\dots,p_{k-1}$ can be prime numbers up to $k^2$, so $\pi(k^2)\leq k-1$. By {prf:ref}`prop-prime-counting-lower-bound` with $n=k^2$ we
get

$$
(2^k)^k=2^{k^2}\leq(k^2)^{\pi(k^2)+1}\leq(k^2)^k,
$$

and so $2^k\leq k^2$. But $2^k>k^2$ for all $k\geq5$, by induction. Indeed, $2^5=32>25$. If $k\geq5$ and $2^k>k^2$, then
$2^{k+1}>2k^2>(k+1)^2$, because $2k^2-(k+1)^2=(k-1)^2-2>0$. This is a contradiction.
:::

:::{prf:corollary} Small primes that do not divide a given integer
:label: cor-prime-avoiding-integer

Let $k\geq1$ and $L\geq0$ be integers.

1. Let $E$ be a set of at most $k$ prime numbers. Then there is a prime number $p$ that does not belong to $E$, with $L<p\leq(k+L+1)^2$.
1. Let $N\neq0$ be an integer with $|N|<2^k$. Then there is a prime number $p$ that does not divide $N$, with $L<p\leq(k+L+1)^2$.
1. For every integer $N\geq1$ there is a prime number $p\leq\bigl(\frac{\log N}{\log2}+2\bigr)^2$ that does not divide $N$.
:::

:::{prf:proof}
(1) At most $L$ prime numbers are at most $L$, because they are among the numbers $1,\dots,L$. So the set of the prime numbers that belong
to $E$ or are at most $L$ has at most $k+L$ elements. Hence one of the first $k+L+1$ prime numbers does not belong to it. We call it $p$.
Then $p\notin E$ and $p>L$. Since $k+L+1\geq2$, {prf:ref}`cor-kth-prime-bound` gives $p\leq p_{k+L+1}\leq(k+L+1)^2$.

(2) Let $q_1,\dots,q_r$ be the different prime numbers that divide $N$. By {prf:ref}`prop-valuation-rules`(1) and (2) the product $q_1\cdots
q_r$ divides $|N|$. So $2^r\leq q_1\cdots q_r\leq|N|<2^k$, and therefore $r<k$. Now (1) with $E=\{q_1,\dots,q_r\}$ gives the claim.

(3) Let $k$ be the integer with $k-1\leq\frac{\log N}{\log2}<k$. Then $k\geq1$ and $N<2^k$. By (2) with $L=0$ there is a prime number $p$
that does not divide $N$, with $p\leq(k+1)^2\leq\bigl(\frac{\log N}{\log2}+2\bigr)^2$.
:::

A prime number that divides none of finitely many given nonzero integers is one that does not divide their product, so (2) applies to it. An
integer with $k$ binary digits has an absolute value less than $2^k$. For $L=0$ the prime number $p\leq(k+1)^2$ in (2) has at most
$\frac{2\log(k+1)}{\log2}+1$ binary digits. So for every nonzero integer $N$ with $k$ binary digits there is a prime number $p$ with at most
this number of digits such that $N\bmod p\neq0$. Conversely, if $N\bmod p\neq0$ for a prime number $p$, then $N\neq0$.

% history

Prime numbers, greatest common divisors, and coprime numbers are treated in the Elements of
Euclid. Book VII contains the construction of the greatest common divisor by repeated subtraction
(Book VII, Proposition 2, p. 298 of {cite}`EuclidHeath1908`), and the statement that a prime
number which divides a product divides one of the factors (Book VII, Proposition 30, p. 331 of
{cite}`EuclidHeath1908`). Book IX contains the statement that the least number which is divisible
by given prime numbers is divisible by no other prime number (Book IX, Proposition 14, p. 402 of
{cite}`EuclidHeath1908`). It also contains the proof that there are more prime numbers than any
given multitude of them: if the least common multiple of given prime numbers is increased by $1$,
a prime divisor of the result is a new one (Book IX, Proposition 20, p. 412 of
{cite}`EuclidHeath1908`). Gauss stated and proved in 1801 that a composite number can be
decomposed into prime factors in only one way (Art. 16 of {cite}`Gauss1801`), after a proof of
Euclid's lemma (Arts. 13–15 of {cite}`Gauss1801`). Textbooks such as Shoup's prove these results
with Bézout's identity (Sections 1.1–1.3 of {cite}`Shoup2008`).

According to Dickson, the formula for the exponent of a prime number in a factorial, with the sum
of the digits, is in the 1808 edition of Legendre's book on the theory of numbers (Chapter IX, p.
263 of {cite}`Dickson1919`), and in 1852 Kummer determined the exponent of a prime number in a
binomial coefficient by means of the carries (Chapter IX, pp. 270–271 of {cite}`Dickson1919`).

Bertrand verified for the numbers $n$ with $6<n<6\,000\,000$ that there is a prime number between $\frac n2$ and $n-2$ (Chapter XVIII, p.
435 of {cite}`Dickson1919`), and Chebyshev deduced from his bounds for the products of prime numbers that there is one between $x$ and
$2x-2$ for all $x>3$ (pp. 366 and 381–382 of {cite}`Chebyshev1852`). The proof with the binomial coefficient $\binom{2n}n$ that is given
here was found in 1932 by Erdős, who sharpened an idea of Landau (pp. 194–198 of {cite}`Erdos1932`). Erdős bounds the product of the prime
numbers up to $n$ by an iteration instead of {prf:ref}`lem-primorial-bound`, and he reaches a contradiction for $n>4000$. Shoup's book
contains the lemma, with the proof that is given here, and a version of the proof of Bertrand's postulate (Theorems 5.6 and 5.8, pp. 107–110
of {cite}`Shoup2008`).

Chebyshev's bounds are in a memoir that he presented to the Academy of Saint Petersburg in 1850. He enclosed the sum of the logarithms of
the prime numbers up to $x$ between two explicit functions of $x$ (Section V, p. 379 of {cite}`Chebyshev1852`), and he deduced bounds for
the number of the prime numbers between two given limits (Section VI, pp. 379–380 of {cite}`Chebyshev1852`). Dickson reports that by this
investigation $\pi(x)$ lies between $0.921$ and $1.106$ times $\frac x{\log x}$ for all sufficiently large $x$, and that Chebyshev proved
the following: if the quotient of $\pi(x)$ and $\frac x{\log x}$ has a limit, then the limit is $1$ (Chapter XVIII, p. 439 of
{cite}`Dickson1919`). That the limit exists is the prime number theorem, which Hadamard and de la Vallée Poussin proved independently
(Chapter XVIII, p. 439 of {cite}`Dickson1919`) in 1896 (Section 5.6, p. 124 of {cite}`Shoup2008`).

Shoup proves that $\pi(n)\geq\frac{n\log2}{2\log n}$ for all integers $n\geq2$, by means of the prime powers in $\binom{2n}n$ (Theorem 5.4,
p. 106 of {cite}`Shoup2008`). The proof of {prf:ref}`prop-prime-counting-lower-bound` applies this method to all binomial coefficients
$\binom nk$. By an exercise in his book the $k$-th prime number has the order of magnitude $k\log k$ (Exercise 5.1, p. 108 of
{cite}`Shoup2008`). He also uses the size of the product of the prime numbers up to $x$ in order to bound the least prime number that does
not divide an integer $n$ and modulo which the multiplicative order of $n$ is greater than a given number (Theorem 21.2, pp. 550–551 of
{cite}`Shoup2008`). A preprint of Lupini, which has not been refereed, uses prime numbers with few digits that do not divide a given integer
in order to certify that the value of a polynomial is not $0$ (Theorem 11.6, p. 49 of {cite}`LupiniEpimorphism2026`).

% formalisation-note

The results of this page are formalised in Mathlib, except for {prf:ref}`cor-kth-prime-bound` and {prf:ref}`cor-prime-avoiding-integer`, for
which no declaration was found in Mathlib or in Tau Ceti. The files on prime numbers, such as `Mathlib/Data/Nat/Prime/Basic.lean`,
`Mathlib/Data/Nat/Prime/Infinite.lean`, and `Mathlib/Data/Nat/Factors.lean`, are by Leonardo de Moura, Jeremy Avigad, and Mario Carneiro.
Bézout's identity is in `Mathlib/Data/Int/GCD.lean` by Sangwoo Jo, Guy Leroy, Johannes Hölzl, and Mario Carneiro. The valuations are the
values of the function `Nat.factorization` in `Mathlib/Data/Nat/Factorization/Defs.lean` and `Mathlib/Data/Nat/Factorization/Basic.lean` by
Stuart Presnell. The theorems on factorials and binomial coefficients are in `Mathlib/Data/Nat/Choose/Factorization.lean` by Bolton Bailey,
Patrick Stevens, and Thomas Browning. Bertrand's postulate is proved in `Mathlib/NumberTheory/Bertrand.lean` by Patrick Stevens and Bolton
Bailey, with the bound of {prf:ref}`lem-primorial-bound` from `Mathlib/NumberTheory/Primorial.lean` by Patrick Stevens, Yury Kudryashov, and
Bhavik Mehta. The prime-counting function is defined in `Mathlib/NumberTheory/PrimeCounting.lean` by Bolton Bailey and Ralf Stephan, and
lower bounds for it are in `Mathlib/NumberTheory/Chebyshev.lean` by Alastair Irving, Terry Tao, and Ruben Van de Velde. Two results that are
related to the corollaries are in Tau Ceti (by the Tau Ceti contributors), in the folder `TauCeti/NumberTheory`: the $k$-th prime number is
asymptotically equal to $k\log k$ (`NthPrime.lean`), and an integer $n\geq1$ has at most $\frac{\log n}{\log2}$ different prime divisors
(`PrimeFactors/Bounds.lean`).
