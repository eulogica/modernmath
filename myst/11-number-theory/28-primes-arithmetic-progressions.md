---
description: "Dirichlet's theorem: every arithmetic progression with coprime first term and difference contains infinitely many prime numbers. With a proof that L-functions do not vanish at 1, and with the Dirichlet density."
---

(sec-primes-arithmetic-progressions)=
# Primes in arithmetic progressions

Dirichlet's theorem says that an arithmetic progression $a,a+N,a+2N,\dots$ contains infinitely
many prime numbers if its first term $a$ and its difference $N$ are coprime positive integers,
that is, if they have no common divisor greater than $1$. For example, infinitely many prime
numbers have the last decimal digit $7$, because these are the prime numbers in the progression
$7,17,27,37,\dots$, whose first term $7$ and difference $10$ are coprime. If $a$ and $N$ have a
common divisor greater than $1$, then at most one prime number is in the progression, as in
$5,15,25,35,\dots$, where $5$ is the only one.

The proof uses the Dirichlet characters modulo $N$ to single out the progression, and its main
step is that the $L$-function of a character that is not principal is not $0$ at the point $1$.
The proof also shows that the prime numbers are equally distributed among the residue classes that
are coprime to $N$, in the sense of the Dirichlet density. For $N=10$ there are four such classes,
so the prime numbers with the last digit $7$ have the density $\frac14$ in the set of all prime
numbers.

This page contains the following statements.

- {prf:ref}`lem-real-character-divisor-sums`: sums of a real character over the divisors of a number.
- {prf:ref}`lem-three-four-one`: an inequality for the values of $L$-functions near the line $\operatorname{Re}s=1$.
- {prf:ref}`thm-l-function-at-one`: the $L$-function of a character that is not principal is not $0$ at $1$.
- {prf:ref}`thm-l-function-line-one`: $L$-functions have no zeros on the line $\operatorname{Re}s=1$.
- {prf:ref}`cor-critical-strip`: the critical strip.
- {prf:ref}`prop-von-mangoldt-progression`: the von Mangoldt function on a residue class.
- {prf:ref}`thm-dirichlet-primes`: Dirichlet's theorem on primes in arithmetic progressions.
- {prf:ref}`def-dirichlet-density`: the Dirichlet density.
- {prf:ref}`thm-density-primes-progression`: the density of the prime numbers in a residue class.
- {prf:ref}`cor-density-quadratic-residue`: prime numbers modulo which an integer is a square.

Throughout, $N$ is a positive integer, and $\chi$ is a Dirichlet character modulo $N$ ({prf:ref}`def-dirichlet-character`). The
principal character modulo $N$ is denoted by $\chi_0$. The letter $p$ denotes prime numbers, and $\log$ is the natural logarithm. The
function $L(s,\chi)$ is considered on the half-plane $\operatorname{Re}s>0$, without the point $1$ if $\chi=\chi_0$; there it is holomorphic by
{prf:ref}`thm-dirichlet-l-function-continuation`.

:::{prf:lemma} Divisor sums of a real character
:label: lem-real-character-divisor-sums

Let $\chi$ be real, and let $r(n)=\sum_{d\mid n}\chi(d)$ for all integers $n\geq1$. Then $r(n)\geq0$ for all $n$, and $r(m^2)\geq1$ for all
integers $m\geq1$.
:::

:::{prf:proof}
The function $r$ is the Dirichlet convolution of $\chi$ and the constant function $1$. So it is multiplicative by {prf:ref}`prop-multiplicative-functions`(2). So it suffices to consider powers of prime
numbers. We have $r(p^k)=1+\chi(p)+\chi(p)^2+\dots+\chi(p)^k$. This is $k+1$ if $\chi(p)=1$, it is $1$ if $\chi(p)=0$, and it is $1$ or $0$ if
$\chi(p)=-1$ and $k$ is even or odd. In all cases it is nonnegative, and it is at least $1$ if $k$ is even. The exponents in the
factorisation of $m^2$ are even.
:::

:::{prf:lemma} Inequality near the line $\operatorname{Re}s=1$
:label: lem-three-four-one

Let $\sigma>1$ and $t$ be real numbers. Then
$$
\bigl|L(\sigma,\chi_0)^3\,L(\sigma+it,\chi)^4\,L(\sigma+2it,\chi^2)\bigr|\geq1.
$$
:::

:::{prf:proof}
Let $0<q<1$, and let $z=e^{i\alpha}$ with a real number $\alpha$. For a complex number $w$ with $|w|<1$ we have
$-\log|1-w|=\operatorname{Re}\sum_{k=1}^\infty\frac{w^k}k$. So
$$
-\log\bigl|(1-q)^3(1-qz)^4(1-qz^2)\bigr|=\sum_{k=1}^\infty\frac{q^k}k\bigl(3+4\cos(k\alpha)+\cos(2k\alpha)\bigr)\geq0,
$$
because $3+4\cos\beta+\cos2\beta=2(1+\cos\beta)^2$. For a prime number $p\nmid N$ we apply this to $q=p^{-\sigma}$ and
$z=\chi(p)p^{-it}$. It follows that the absolute value of the factor for $p$ in the Euler product of
$L(\sigma,\chi_0)^3L(\sigma+it,\chi)^4L(\sigma+2it,\chi^2)$ is at least $1$. For $p\mid N$ the factor is $1$.
:::

:::{prf:theorem} Values at $1$
:label: thm-l-function-at-one

If $\chi\neq\chi_0$, then $L(1,\chi)\neq0$.
:::

:::{prf:proof}
We assume that $L(1,\chi)=0$.

First let $\chi$ be real, and let $r$ be as in {prf:ref}`lem-real-character-divisor-sums`. Let $G(s)=\zeta(s)L(s,\chi)$. The simple pole of $\zeta$ at $1$ is
cancelled by the zero of $L(s,\chi)$. So $G$ is a holomorphic function on the half-plane $\operatorname{Re}s>0$. By
{prf:ref}`thm-dirichlet-series-convolution`(2) we have $G(s)=\sum_{n=1}^\infty r(n)n^{-s}$ for $\operatorname{Re}s>1$. The coefficients $r(n)$ are nonnegative. So by {prf:ref}`thm-landau-dirichlet-series`(2) this
Dirichlet series converges absolutely for all $s$ with $\operatorname{Re}s>0$. But for $s=\frac12$ we have
$$
\sum_{n=1}^\infty r(n)\,n^{-1/2}\geq\sum_{m=1}^\infty r(m^2)\,m^{-1}\geq\sum_{m=1}^\infty\frac1m=\infty,
$$
a contradiction.

Now let $\chi$ not be real. Then $\chi^2\neq\chi_0$ by {prf:ref}`prop-dirichlet-characters`(3). Let $\sigma>1$ tend to $1$. By
{prf:ref}`thm-dirichlet-l-function-continuation` the products $(\sigma-1)L(\sigma,\chi_0)$ and the values $L(\sigma,\chi^2)$ stay
bounded. Since $L(s,\chi)$ is holomorphic at $1$ with $L(1,\chi)=0$, the quotients $\frac{L(\sigma,\chi)}{\sigma-1}$ stay bounded. So
$$
\bigl|L(\sigma,\chi_0)^3\,L(\sigma,\chi)^4\,L(\sigma,\chi^2)\bigr|\leq C(\sigma-1)^{4-3}
$$
with a constant $C$, and the left-hand side tends to $0$. This contradicts {prf:ref}`lem-three-four-one` for $t=0$.
:::

:::{prf:theorem} No zeros on the line $\operatorname{Re}s=1$
:label: thm-l-function-line-one

We have $L(s,\chi)\neq0$ for all $s$ with $\operatorname{Re}s\geq1$, where $s\neq1$ if $\chi=\chi_0$. In particular $\zeta(1+it)\neq0$ for all
real numbers $t\neq0$.
:::

:::{prf:proof}
For $\operatorname{Re}s>1$ this is {prf:ref}`prop-dirichlet-l-function-half-plane`(2), and for $s=1$ it is
{prf:ref}`thm-l-function-at-one`. Let $s=1+it$ with $t\neq0$, and assume that $L(1+it,\chi)=0$. Let $\sigma>1$ tend to $1$. The
products $(\sigma-1)L(\sigma,\chi_0)$ stay bounded, and so do the quotients $\frac{L(\sigma+it,\chi)}{\sigma-1}$, because $L(s,\chi)$ is holomorphic at $1+it$. The values
$L(\sigma+2it,\chi^2)$ stay bounded, because $1+2it\neq1$, so that $L(s,\chi^2)$ is holomorphic at $1+2it$. So
$|L(\sigma,\chi_0)^3L(\sigma+it,\chi)^4L(\sigma+2it,\chi^2)|$ tends to $0$. This contradicts {prf:ref}`lem-three-four-one`.
:::

:::{prf:corollary} The critical strip
:label: cor-critical-strip

The *critical strip* is the set of all $s\in\mathbb{C}$ with $0<\operatorname{Re}s<1$.

1. All zeros $s$ of $\zeta$ that are different from $-2,-4,-6,\dots$ satisfy $0<\operatorname{Re}s<1$.
1. Let $\chi$ be primitive with $N\geq2$. All zeros $s$ of $L(s,\chi)$ with $s\notin\{0,-1,-2,\dots\}$ satisfy
   $0<\operatorname{Re}s<1$.

:::

:::{prf:proof}
By {prf:ref}`cor-trivial-zeros` and {prf:ref}`thm-l-function-line-one` it remains to consider zeros $s$ with $\operatorname{Re}s=0$ and
$s\neq0$; for $\zeta$ we also use $\zeta(0)=-\frac12$. Then $\operatorname{Re}(1-s)=1$ and $1-s\neq1$, so $L(1-s,\overline\chi)\neq0$. In the notation of
{prf:ref}`thm-l-function-functional-equation`, $\Lambda(1-s,\overline\chi)\neq0$, because the gamma function has no zeros, and so
$\Lambda(s,\chi)\neq0$. Since $\frac{s+\kappa}2$ is not one of the integers $0,-1,-2,\dots$, it follows that $L(s,\chi)\neq0$.
:::

We now single out a residue class with the orthogonality relations. The von Mangoldt function $\Lambda$ is the one of
{prf:ref}`def-von-mangoldt-function`: $\Lambda(n)=\log p$ if $n$ is a power $p^k$ with $k\geq1$, and otherwise $\Lambda(n)=0$.

:::{prf:proposition} The von Mangoldt function on a residue class
:label: prop-von-mangoldt-progression

Let $a$ be an integer that is coprime to $N$.

1. For $\operatorname{Re}s>1$,
   $$
   \sum_{n\equiv a\,(N)}\Lambda(n)\,n^{-s}=-\frac1{\varphi(N)}\sum_\chi\overline{\chi(a)}\,\frac{L'(s,\chi)}{L(s,\chi)},
   $$
   where the first sum is over the integers $n\geq1$ with $n\equiv a\pmod N$, and the second sum is over all Dirichlet characters modulo $N$.
1. There are an open set $U\subseteq\mathbb{C}$ that contains all $s$ with $\operatorname{Re}s\geq1$ and a holomorphic function $h$ on $U$ such
   that for $\operatorname{Re}s>1$
   $$
   \sum_{n\equiv a\,(N)}\Lambda(n)\,n^{-s}=\frac1{\varphi(N)}\cdot\frac1{s-1}+h(s).
   $$

:::

:::{prf:proof}
(1) By {prf:ref}`prop-dirichlet-l-function-half-plane`(2) the right-hand side is
$$
\frac1{\varphi(N)}\sum_{n=1}^\infty\Lambda(n)\,n^{-s}\sum_\chi\chi(n)\,\overline{\chi(a)}.
$$
By {prf:ref}`thm-dirichlet-character-orthogonality`(2) the inner sum is $\varphi(N)$ if $n\equiv a\pmod N$, and it is $0$ otherwise.

(2) Let $H$ be the half-plane $\operatorname{Re}s>0$. The function $g_0(s)=(s-1)L(s,\chi_0)$ has a holomorphic extension to $H$ with $g_0(1)\neq0$. For
$\chi\neq\chi_0$ let $g_\chi(s)=L(s,\chi)$. By {prf:ref}`thm-l-function-at-one` and {prf:ref}`thm-l-function-line-one` these finitely many functions have no zeros with
$\operatorname{Re}s\geq1$. So the set $U$ of the points $s\in H$ at which none of them is $0$ is open and contains all $s$ with
$\operatorname{Re}s\geq1$. For $\operatorname{Re}s>1$ we have
$-\frac{L'(s,\chi_0)}{L(s,\chi_0)}=\frac1{s-1}-\frac{g_0'(s)}{g_0(s)}$. So by (1) we can take
$h=-\frac1{\varphi(N)}\bigl(\frac{g_0'}{g_0}+\sum_{\chi\neq\chi_0}\overline{\chi(a)}\frac{g_\chi'}{g_\chi}\bigr)$.
:::

:::{prf:theorem} Dirichlet's theorem on primes in arithmetic progressions
:label: thm-dirichlet-primes

Let $N$ be a positive integer, and let $a$ be an integer that is coprime to $N$.

1. There are infinitely many prime numbers $p$ with $p\equiv a\pmod N$.
1. The sum of the numbers $\frac1p$ over the prime numbers $p\equiv a\pmod N$ is infinite.
1. There is a real number $C$ such that for all real numbers $s$ with $1<s\leq2$
   $$
   \Bigl|\sum_{p\equiv a\,(N)}\frac{\log p}{p^s}-\frac1{\varphi(N)}\cdot\frac1{s-1}\Bigr|\leq C,
   \qquad
   \Bigl|\sum_{p\equiv a\,(N)}\frac1{p^s}-\frac1{\varphi(N)}\log\frac1{s-1}\Bigr|\leq C,
   $$
   where the sums are over the prime numbers $p\equiv a\pmod N$.

:::

:::{prf:proof}
(3) For real $s\geq1$ the contribution of the powers $p^k$ with $k\geq2$ to the sum in {prf:ref}`prop-von-mangoldt-progression` is
nonnegative and at most
$$
\sum_p\sum_{k=2}^\infty\frac{\log p}{p^k}=\sum_p\frac{\log p}{p(p-1)}\leq\sum_{n=2}^\infty\frac{\log n}{n(n-1)}<\infty.
$$
The function $h$ of {prf:ref}`prop-von-mangoldt-progression`(2) is bounded on the compact interval $[1,2]$. So the first estimate holds with a
constant $C_1$ for all $s$ with $1<s\leq2$. We integrate it over the interval from $s$ to $2$. Since the terms are nonnegative, we can integrate the
series term by term, and we use
$$
\int_s^2\frac{\log p}{p^u}\,du=\frac1{p^s}-\frac1{p^2}\qquad\text{and}\qquad\int_s^2\frac{du}{u-1}=\log\frac1{s-1}.
$$
So the second estimate holds with the constant $C_1+\sum_{n\geq1}\frac1{n^2}$, and we can take this number for $C$.

(2) By (3), $\sum_{p\equiv a\,(N)}p^{-s}$ tends to $\infty$ if $s>1$ tends to $1$. For all these $s$ it is at most the sum of the numbers
$\frac1p$ over the same prime numbers. So this sum is infinite.

(1) This follows from (2).
:::

The condition on $a$ is necessary. If $g=\gcd(a,N)>1$, then $g$ divides every integer $n\equiv a\pmod N$, so at most one prime number is in
this residue class, namely $g$ if it is a prime number.

:::{prf:definition} Dirichlet density
:label: def-dirichlet-density

Let $A$ be a set of prime numbers. If the limit
$$
d(A)=\lim_{s\to1,\ s>1}\frac{\sum_{p\in A}p^{-s}}{\log\frac1{s-1}}
$$
exists, it is called the *Dirichlet density* of $A$.
:::

The set of all prime numbers has the Dirichlet density $1$ by {prf:ref}`thm-dirichlet-primes`(3) for $N=1$. So
$0\leq d(A)\leq1$ for every set $A$ that has a density. A set $A$ with $\sum_{p\in A}\frac1p<\infty$ has the density $0$, and so a set with a positive density is
infinite. If two disjoint sets $A$ and $B$ have densities, then $A\cup B$ has the density $d(A)+d(B)$.

:::{prf:theorem} Density of the primes in a residue class
:label: thm-density-primes-progression

Let $a$ be an integer that is coprime to $N$. The set of the prime numbers $p$ with $p\equiv a\pmod N$ has the Dirichlet density
$\frac1{\varphi(N)}$.
:::

:::{prf:proof}
This follows from the second estimate in {prf:ref}`thm-dirichlet-primes`(3), because $\log\frac1{s-1}$ tends to $\infty$ if $s>1$ tends to $1$.
:::

So all $\varphi(N)$ residue classes that are coprime to $N$ have the same density. For $N=10$
these are the classes of $1$, $3$, $7$, and $9$. For each of these last digits, the prime numbers
that end with it have the density $\frac14$.

:::{prf:corollary} Primes for which an integer is a quadratic residue
:label: cor-density-quadratic-residue

Let $D$ be an integer.

1. Let $D$ not be the square of an integer. The set of the odd prime numbers $p\nmid D$ with $\bigl(\frac Dp\bigr)=1$ and the set of
   the odd prime numbers $p\nmid D$ with $\bigl(\frac Dp\bigr)=-1$ both have the Dirichlet density $\frac12$.
1. If $D$ is congruent to the square of an integer modulo $p$ for all but finitely many prime numbers $p$, then $D$ is the square of an integer.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-jacobi-dirichlet-character`(3) there is a real Dirichlet character $\chi_D$ modulo $M=4|D|$ with
$\chi_D(p)=\bigl(\frac Dp\bigr)$ for all odd prime numbers $p\nmid D$, and $\chi_D$ is not principal. By
{prf:ref}`thm-dirichlet-character-orthogonality`(1) it has the value $1$ on $\frac{\varphi(M)}2$ of the residue classes modulo $M$ that are coprime to $M$, and
the value $-1$ on the other $\frac{\varphi(M)}2$ of them. By {prf:ref}`thm-density-primes-progression` each of these classes contains a set of prime numbers with the
density $\frac1{\varphi(M)}$.

(2) If $D$ is not the square of an integer, then by (1) there are infinitely many odd prime numbers $p\nmid D$ with $\bigl(\frac Dp\bigr)=-1$.
:::

% history

Dirichlet presented his theorem to the Berlin Academy on 27 July 1837. He writes that no
satisfactory proof existed before. Legendre had used the theorem as a lemma and had tried to prove
it, but his argument rests on a claim that he found only by induction and that Dirichlet could not
prove (introduction of {cite}`Dirichlet1837`). Dirichlet's proof takes logarithms of the series
$L(s,\chi)$ for real $s>1$ and lets $s$ tend to $1$. For an odd prime modulus he evaluates
$L(1,\chi)$ for the real character that is not principal and shows that it is not $0$. For the
characters that are not real he uses that the logarithm of the product of all these series is
positive for $s>1$, while two series with complex conjugate characters that vanish at $1$ would
make it tend to $-\infty$. For a composite modulus he refers for the real characters to an
investigation on the number of quadratic forms with a given determinant. This number is the
product of a simple factor and the value of the series, so the value cannot be $0$ (Sections 4–6
and 10–11 of {cite}`Dirichlet1837`). Dirichlet proved this class number formula in a paper of 1839
and 1840, so that strictly speaking the proof of 1837 was complete only for a prime modulus
(Chapter 1, p. 1 of {cite}`Davenport1980`).

Mertens showed in 1874, for $a$ coprime to $N$, that the sum of the numbers $\frac1p$ over the
prime numbers $p\leq x$ with $p\equiv a\pmod N$ is equal to $\frac{\log\log x}{\varphi(N)}$ plus a
constant and a term that tends to $0$ for $x\to\infty$. He uses the theorem of Dirichlet that the
values $L(1,\chi)$ are not $0$ (pp. 61–62 of {cite}`Mertens1874`).

De la Vallée Poussin gave in 1896 a proof of $L(1,\chi)\neq0$ for real characters with the theory
of functions of a complex variable. A somewhat different proof on similar lines is due to Landau,
in 1905, and there is an elementary proof by Mertens (Chapter 4, pp. 32–34 of
{cite}`Davenport1980`). Like the proof given here, the one of de la Vallée Poussin uses a
Dirichlet series with nonnegative coefficients. In the book of Iwaniec and Kowalski the numbers
$r(n)$ of {prf:ref}`lem-real-character-divisor-sums` are used in a proof of $L(1,\chi)\neq0$ for
real characters that compares two estimates of a finite sum and needs no functions of a complex
variable (Section 2.3, p. 37 of {cite}`IwaniecKowalski2004`). Serre's book applies Landau's
theorem to the product of all $L$-functions modulo $N$, and it deduces the density of the prime
numbers in a residue class (Chapter VI, Sections 3.4 and 4 of {cite}`Serre1973`).

Hadamard and de la Vallée Poussin proved independently in 1896 that $\zeta$ has no zeros on the
line $\operatorname{Re}s=1$. Hadamard's paper also proves this for the series of Dirichlet modulo
$N$ (pp. 200–209 and 220 of {cite}`Hadamard1896`). The result on $\zeta$ was a vital step in their
proofs of the prime number theorem. The form of the proof with the inequality
$3+4\cos\beta+\cos2\beta\geq0$ is due to Mertens, in 1898 (Chapter 13, p. 84 of
{cite}`Davenport1980`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the non-vanishing of the $L$-functions for
$\operatorname{Re}s\geq1$ is in `Mathlib/NumberTheory/LSeries/Nonvanishing.lean` (by Michael Stoll, David Loeffler, and Terence
Tao). As on this page, the product in {prf:ref}`lem-three-four-one` is used for the values at $1$ of the characters that are not real and
for the other points of the line $\operatorname{Re}s=1$, and a function with nonnegative coefficients is used for the values at $1$ of the
real characters. Dirichlet's theorem is in `Mathlib/NumberTheory/LSeries/PrimesInAP.lean` (by Michael Stoll), with a proof by the
von Mangoldt function on a residue class. The Dirichlet density is defined in
`Mathlib/NumberTheory/NumberField/DirichletDensity.lean` (by Chris Birkbeck, Riccardo Brasca, and Xavier Roblot), for sets of
prime ideals of a number field. The density of the prime numbers in a residue class is in Tau Ceti, in
`TauCeti/NumberTheory/Chebotarev/Density/PrimesCongruent.lean`, and that of the prime numbers for which an integer is a quadratic
residue is in `TauCeti/NumberTheory/Multiquadratic/Legendre/Density.lean`, where it is derived from Chebotarev's density theorem
(both by the Tau Ceti contributors).
