(sec-arithmetic-functions)=
# Arithmetic functions

An arithmetic function is a function on the positive integers. The Dirichlet convolution of two such functions is defined by a sum over the
divisors of an integer, and it turns the arithmetic functions into a commutative ring. An arithmetic function is multiplicative if its value
at every positive integer $n$ is the product of its values at the prime powers in the factorisation of $n$. Euler's totient function, the
Möbius function, and the sums of powers of divisors are multiplicative, and convolutions explain the relations between them.

This page contains the following statements.

* {prf:ref}`def-arithmetic-function`: arithmetic functions and the Dirichlet convolution.
* {prf:ref}`prop-dirichlet-convolution-ring`: the ring of arithmetic functions and its invertible elements.
* {prf:ref}`def-multiplicative-function`: multiplicative functions.
* {prf:ref}`prop-multiplicative-functions`: values, convolutions, and inverses of multiplicative functions.
* {prf:ref}`def-number-theoretic-moebius`: the Möbius function of number theory.
* {prf:ref}`thm-moebius-convolution`: sums over divisors with the Möbius function.
* {prf:ref}`def-divisor-functions`: divisor functions.
* {prf:ref}`prop-divisor-functions`: divisor functions and the totient function as convolutions.
* {prf:ref}`def-von-mangoldt-function`: the von Mangoldt function.
* {prf:ref}`prop-von-mangoldt-sum`: the logarithm as a sum over divisors.
* {prf:ref}`def-perfect-number`: perfect numbers.
* {prf:ref}`thm-euclid-euler`: Mersenne primes and even perfect numbers.

Throughout, $R$ is a commutative ring with a unit element. Sums over $d\mid n$ run over the positive divisors $d$ of the positive integer
$n$, and products over $p\mid n$ run over the prime divisors $p$ of $n$. The valuation $v_p(n)$ is as in
{prf:ref}`def-p-adic-valuation`.

:::{prf:definition} Arithmetic function
:label: def-arithmetic-function

An *arithmetic function* with values in $R$ is a function $f$ from the set of the positive integers to $R$. The sum of two arithmetic
functions is defined pointwise. The *Dirichlet convolution* of $f$ and $g$ is the arithmetic function $f*g$ with

$$
(f*g)(n)=\sum_{d\mid n}f(d)\,g\Bigl(\frac nd\Bigr)=\sum_{ab=n}f(a)g(b),
$$

where the last sum is over the pairs $(a,b)$ of positive integers with $ab=n$. Let $\varepsilon$ be the arithmetic function with
$\varepsilon(1)=1$ and $\varepsilon(n)=0$ for $n\geq2$. For an integer $k\geq0$ let $\iota_k$ be the arithmetic function with
$\iota_k(n)=n^k$. So $\iota_0$ is the constant function with the value $1$.
:::

:::{prf:proposition} Ring of arithmetic functions
:label: prop-dirichlet-convolution-ring

1. With the pointwise sum and the Dirichlet convolution as multiplication the arithmetic functions with values in $R$ form a commutative
   ring. Its unit element is $\varepsilon$.
1. An arithmetic function $f$ has an inverse with respect to the convolution if and only if $f(1)$ is invertible in $R$.
:::

:::{prf:proof}
(1) The convolution is commutative by the second formula in {prf:ref}`def-arithmetic-function`, and it is distributive over the sum.
Both $(f*g)*h$ and $f*(g*h)$ have the value $\sum_{abc=n}f(a)g(b)h(c)$ at $n$, so it is associative. In
$(\varepsilon*f)(n)=\sum_{d\mid n}\varepsilon(d)f(\frac nd)$ only the term with $d=1$ can be different from $0$, and it is $f(n)$.

(2) If $f*g=\varepsilon$, then $f(1)g(1)=1$. Conversely, let $f(1)$ be invertible. We define $g$ recursively by $g(1)=f(1)^{-1}$ and

$$
g(n)=-f(1)^{-1}\sum_{d\mid n,\ d>1}f(d)\,g\Bigl(\frac nd\Bigr)
$$

for $n\geq2$. Then $(f*g)(1)=1$ and $(f*g)(n)=0$ for $n\geq2$.
:::

:::{prf:definition} Multiplicative function
:label: def-multiplicative-function

An arithmetic function $f$ is *multiplicative* if $f(1)=1$ and $f(mn)=f(m)f(n)$ for all coprime positive integers $m$ and $n$.
:::

For example, $\varepsilon$ and the functions $\iota_k$ are multiplicative, and by {prf:ref}`prop-totient-values`(2) so is Euler's
totient function $\varphi$.

:::{prf:proposition} Properties of multiplicative functions
:label: prop-multiplicative-functions

Let $f$ and $g$ be multiplicative arithmetic functions with values in $R$.

1. We have $f(n)=\prod_{p\mid n}f\bigl(p^{v_p(n)}\bigr)$ for all $n\geq1$. So if $f(p^k)=g(p^k)$ for all prime numbers $p$ and all
   $k\geq1$, then $f=g$.
1. The convolution $f*g$ is multiplicative.
1. The function $f$ has an inverse with respect to the convolution, and the inverse is multiplicative.
:::

:::{prf:proof}
(1) Powers of different prime numbers are coprime, and by {prf:ref}`prop-coprime-divisibility`(4) each of them is coprime to the
product of the others. So the claim follows by induction on the number of prime divisors of $n$.

(2) We have $(f*g)(1)=1$. Let $m$ and $n$ be coprime. The map $(a,b)\mapsto ab$ from the pairs of a positive divisor $a$ of $m$ and a
positive divisor $b$ of $n$ to the positive divisors of $mn$ is bijective. Indeed, for every prime number $p$ one of the numbers $v_p(m)$
and $v_p(n)$ is $0$. So by {prf:ref}`prop-valuation-rules` every positive divisor $d$ of $mn$ is $\gcd(d,m)\gcd(d,n)$, and if $d=ab$
as above, then $a=\gcd(d,m)$ and $b=\gcd(d,n)$. Divisors of $m$ are coprime to divisors of $n$. Hence

$$
(f*g)(mn)=\sum_{a\mid m}\sum_{b\mid n}f(a)f(b)\,g\Bigl(\frac ma\Bigr)g\Bigl(\frac nb\Bigr)=(f*g)(m)\,(f*g)(n).
$$

(3) Since $f(1)=1$, there is an inverse $h$ by {prf:ref}`prop-dirichlet-convolution-ring`(2), and $h(1)=1$. Let
$h'(n)=\prod_{p\mid n}h\bigl(p^{v_p(n)}\bigr)$. The function $h'$ is multiplicative, because coprime integers have no common prime divisor,
and it agrees with $h$ at the powers of prime numbers. So $(f*h')(p^k)=(f*h)(p^k)=\varepsilon(p^k)$ for all $p$ and $k$. By (2) and (1) we
get $f*h'=\varepsilon$, so $h=h'$.
:::

:::{prf:definition} Möbius function
:label: def-number-theoretic-moebius

The *Möbius function* $\mu$ is the arithmetic function with $\mu(n)=(-1)^r$ if $n$ is a product of $r$ different prime numbers, and
$\mu(n)=0$ if $n$ is divisible by the square of a prime number. By {prf:ref}`thm-fundamental-theorem-arithmetic` exactly one of the two
cases occurs, and $n$ determines $r$. In particular $\mu(1)=1$.
:::

By {prf:ref}`prop-moebius-function-examples`(3), the Möbius function of the set of the positive integers, ordered by divisibility,
has the value $\mu(\frac nd)$ at $(d,n)$ if $d$ divides $n$. We also regard $\mu$ as an arithmetic function with values in $R$.

:::{prf:theorem} Sums with the Möbius function
:label: thm-moebius-convolution

1. The function $\mu$ is multiplicative, and it is the inverse of $\iota_0$ with respect to the convolution. So

   $$
   \sum_{d\mid n}\mu(d)=
   \begin{cases}
   1&\text{if $n=1$,}\\
   0&\text{if $n\geq2$.}
   \end{cases}
   $$

1. If $f$ is a multiplicative arithmetic function, then $\sum_{d\mid n}\mu(d)f(d)=\prod_{p\mid n}(1-f(p))$ for all $n\geq1$.
:::

:::{prf:proof}
(1) Let $m$ and $n$ be coprime positive integers. If one of them is divisible by the square of a prime number, so is $mn$. If they are
products of $r$ and $s$ different prime numbers, then $mn$ is a product of $r+s$ different prime numbers. If $mn$ is divisible by $p^2$,
then $p^2$ divides $m$ or $n$, because $v_p(m)+v_p(n)\geq2$ and one of the two valuations is $0$ ({prf:ref}`prop-valuation-rules`).
So $\mu$ is multiplicative. The other claims are the case $f=\iota_0$ of (2): the product $\prod_{p\mid n}(1-1)$ is $1$ for $n=1$,
and it is $0$ for $n\geq2$, because then $n$ has a prime divisor ({prf:ref}`prop-least-prime-divisor`).

(2) The pointwise product $\mu f$ is multiplicative, because $\mu$ and $f$ are, and so is $\mu f*\iota_0$ by
{prf:ref}`prop-multiplicative-functions`(2). Its value at $p^k$ with $k\geq1$ is $\sum_{i=0}^k\mu(p^i)f(p^i)=1-f(p)$. So
{prf:ref}`prop-multiplicative-functions`(1) gives the claim.
:::

So for arithmetic functions $f$ and $g$ we have $g(n)=\sum_{d\mid n}f(d)$ for all $n\geq1$, that is, $g=f*\iota_0$, if and only if
$f=g*\mu$. This is the Möbius inversion formula of number theory, which is a case of the inversion formula for partially ordered sets
({prf:ref}`ex-moebius-inversion`).

:::{prf:definition} Divisor functions
:label: def-divisor-functions

For an integer $k\geq0$ let $\sigma_k(n)=\sum_{d\mid n}d^k$ for all $n\geq1$. In particular, $\sigma(n)=\sigma_1(n)$ is the sum of the
positive divisors of $n$, and $\tau(n)=\sigma_0(n)$ is their number.
:::

:::{prf:proposition} Divisor functions and totient function
:label: prop-divisor-functions

Let $n\geq1$ and $k\geq0$ be integers.

1. We have $\sigma_k=\iota_k*\iota_0$. The function $\sigma_k$ is multiplicative, and
   $\sigma_k(p^j)=1+p^k+p^{2k}+\dots+p^{jk}$ for every prime number $p$ and all $j\geq0$.
1. We have

   $$
   \tau(n)=\prod_{p\mid n}\bigl(v_p(n)+1\bigr)\qquad\text{and}\qquad\sigma(n)=\prod_{p\mid n}\frac{p^{v_p(n)+1}-1}{p-1}.
   $$

1. We have $\varphi*\iota_0=\iota_1$ and $\varphi=\mu*\iota_1$, that is, $\varphi(n)=\sum_{d\mid n}\mu(d)\frac nd$. Moreover
   $\varphi*\tau=\sigma$.
:::

:::{prf:proof}
(1) The first equation is the definition of $\sigma_k$. So $\sigma_k$ is multiplicative by
{prf:ref}`prop-multiplicative-functions`(2). The positive divisors of $p^j$ are $1,p,\dots,p^j$.

(2) This follows from (1) and {prf:ref}`prop-multiplicative-functions`(1).

(3) The equation $\varphi*\iota_0=\iota_1$ is {prf:ref}`prop-totient-values`(4). By {prf:ref}`thm-moebius-convolution`(1) the
convolution with $\mu$ gives $\varphi=\iota_1*\mu$. Finally $\varphi*\tau=\varphi*\iota_0*\iota_0=\iota_1*\iota_0=\sigma$.
:::

:::{prf:definition} Von Mangoldt function
:label: def-von-mangoldt-function

The *von Mangoldt function* $\Lambda$ is the arithmetic function with real values such that $\Lambda(n)=\log p$ if $n=p^k$ for a prime
number $p$ and an integer $k\geq1$, and $\Lambda(n)=0$ if $n$ is not of this form. By {prf:ref}`thm-fundamental-theorem-arithmetic`
the number $p$ is determined by $n$.
:::

:::{prf:proposition} Logarithm as a sum over divisors
:label: prop-von-mangoldt-sum

For every integer $n\geq1$,

$$
\sum_{d\mid n}\Lambda(d)=\log n\qquad\text{and}\qquad\Lambda(n)=\sum_{d\mid n}\mu(d)\log\frac nd=-\sum_{d\mid n}\mu(d)\log d.
$$
:::

:::{prf:proof}
The divisors $d$ of $n$ with $\Lambda(d)\neq0$ are the powers $p^k$ with $p\mid n$ and $1\leq k\leq v_p(n)$
({prf:ref}`prop-valuation-rules`(2)). So the first sum is $\sum_{p\mid n}v_p(n)\log p=\log n$. In other words,
$\Lambda*\iota_0=\log$. By {prf:ref}`thm-moebius-convolution`(1) the convolution with $\mu$ gives $\Lambda=\mu*\log$, which is the second
equation. Since $\log\frac nd=\log n-\log d$, the last equation follows from $\log n\sum_{d\mid n}\mu(d)=0$. This holds for $n=1$ because
$\log1=0$, and for $n\geq2$ by {prf:ref}`thm-moebius-convolution`(1).
:::

:::{prf:definition} Perfect number
:label: def-perfect-number

A positive integer $n$ is *perfect* if it is the sum of its positive divisors that are smaller than $n$, that is, if $\sigma(n)=2n$.
:::

:::{prf:theorem} Mersenne primes and even perfect numbers
:label: thm-euclid-euler

1. Let $a\geq2$ and $k\geq2$ be integers such that $a^k-1$ is a prime number. Then $a=2$, and $k$ is a prime number.
1. An even positive integer $n$ is perfect if and only if $n=2^{k-1}(2^k-1)$ for an integer $k\geq2$ such that $2^k-1$ is a prime number.
:::

:::{prf:proof}
(1) The integer $a-1$ divides $a^k-1$ and is smaller, so $a-1=1$. If $k=ij$ with $1<i<k$, then $2^i-1$ divides $(2^i)^j-1=2^k-1$, and
$1<2^i-1<2^k-1$. So $k$ has no such divisor $i$.

(2) Let $q=2^k-1$ be a prime number and $n=2^{k-1}q$. Since $q$ is odd, {prf:ref}`prop-divisor-functions`(1) gives

$$
\sigma(n)=\sigma(2^{k-1})\,\sigma(q)=(2^k-1)(q+1)=2^k(2^k-1)=2n.
$$

Conversely, let $n$ be even and perfect. We write $n=2^{k-1}m$ with $k\geq2$ and an odd integer $m$. Then

$$
2^km=2n=\sigma(n)=(2^k-1)\,\sigma(m).
$$

Since $2^k-1$ is coprime to $2^k$, it divides $m$ ({prf:ref}`prop-coprime-divisibility`(2)). Let $m=(2^k-1)c$. Then
$\sigma(m)=2^kc=m+c$. The integers $m$ and $c$ are different positive divisors of $m$, because $2^k-1>1$. So they are the only ones. Since
$1$ is one of them and $m>1$, we have $c=1$. So $m=2^k-1$, and its only positive divisors are $1$ and $m$, that is, $m$ is a prime number.
:::

A prime number of the form $2^k-1$ is called a *Mersenne prime*. The first ones are $3$, $7$, $31$, and $127$, for $k=2,3,5,7$. They
give the perfect numbers $6$, $28$, $496$, and $8128$.

% history

Euclid proved that $2^{k-1}(2^k-1)$ is perfect if $2^k-1$, which he writes as the sum
$1+2+\dots+2^{k-1}$, is a prime number (Book IX, Proposition 36, p. 421 of
{cite}`EuclidHeath1908`). Descartes wrote in 1638 that he could prove that every even perfect
number has this form. Euler's proof of this was published after his death, and the short proof
given here is due to Dickson. Fermat stated in a letter of 1640 to Mersenne that $2^n-1$ is
composite if $n$ is composite (Chapter I, pp. 12, 19, and 30 of {cite}`Dickson1919`).

The rule for the totient function of a product goes back to Euler (Chapter V, p. 113 of
{cite}`Dickson1919`). In 1832 Möbius introduced the coefficients $\mu(n)$. He looked for the
coefficients $b_m$ in the expansion of $x$ as a sum of the terms $b_mf(x^m)$, where
$f(x)=x+x^2+x^3+\cdots$, and he found their values $b_m=\mu(m)$ from the equation
$\sum_{d\mid n}\mu(d)=0$ for $n\geq2$ (pp. 105–111 of {cite}`Moebius1832`). The inversion formula
for sums over divisors was proved by Dedekind in 1857 and stated at the same time by Liouville
(Chapter XIX, p. 441 of {cite}`Dickson1919`).

Bugaev considered in 1888 the function that is called the von Mangoldt function here, with the
value $\log p$ at the powers $p^k$, $k\geq1$, of a prime number $p$ and the value $0$ elsewhere. He noted that the
first formula of {prf:ref}`prop-von-mangoldt-sum` implies $\Lambda(n)=-\sum_{d\mid n}\mu(d)\log d$
(Chapter XIX, p. 443 of {cite}`Dickson1919`). For the Dirichlet convolution and the multiplicative
functions this page follows Shoup's book, which derives the inversion formula from the ring
structure of {prf:ref}`prop-dirichlet-convolution-ring` (Section 2.9 of {cite}`Shoup2008`).

% formalisation-note

Most results of this page are formalised in Mathlib, in the folder `Mathlib/NumberTheory/ArithmeticFunction`. The files
`Defs.lean`, `Misc.lean`, `Moebius.lean`, and `Zeta.lean` are by Aaron Anderson, and `VonMangoldt.lean`
is by Bhavik Mehta. An arithmetic function in Mathlib is a function on the natural numbers with $f(0)=0$. Perfect numbers are defined in
`Mathlib/NumberTheory/Divisors.lean` by Aaron Anderson. {prf:ref}`thm-euclid-euler`(1) is in
`Mathlib/NumberTheory/Fermat.lean` by Moritz Firsching and Ralf Stephan. The characterisation of the even perfect numbers was not
found in the library itself, but it is proved in the file `Archive/Wiedijk100Theorems/PerfectNumbers.lean` of its repository, by
Aaron Anderson. The statement that the inverse of a multiplicative function is multiplicative was not found in Mathlib, but it is formalised
in Tau Ceti by the Tau Ceti contributors, in `Inverse.lean` in the folder `TauCeti/NumberTheory/ArithmeticFunction`. The equation
$\varphi=\mu*\iota_1$ in {prf:ref}`prop-divisor-functions`(3) is in `JordanTotient.lean` in the same folder. The equation
$\varphi*\tau=\sigma$ was not found in either library.
