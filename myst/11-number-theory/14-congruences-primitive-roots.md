(sec-congruences-primitive-roots)=
# Congruences and primitive roots

Two integers are congruent modulo $n$ if their difference is divisible by $n$. The residue classes modulo $n$ form a finite ring, whose
invertible elements are the classes of the integers that are coprime to $n$. The powers of such a class are periodic. An integer that is
coprime to $n$ is a primitive root modulo $n$ if its powers run through all invertible classes. There are primitive roots modulo every prime
number, but few composite moduli have them.

This page contains the following statements.

* {prf:ref}`def-integers-modulo-n`: congruences and residue classes.
* {prf:ref}`prop-units-modulo-n`: invertible residue classes.
* {prf:ref}`thm-chinese-remainder-integers`: the Chinese remainder theorem for integers.
* {prf:ref}`def-euler-totient`: Euler's totient function.
* {prf:ref}`prop-totient-values`: values and sums of the totient function.
* {prf:ref}`thm-euler-theorem`: Euler's theorem and Fermat's little theorem.
* {prf:ref}`thm-wilson`: Wilson's theorem.
* {prf:ref}`prop-polynomial-congruences`: polynomial congruences modulo a prime number.
* {prf:ref}`def-multiplicative-order`: the order of an integer modulo $n$, and primitive roots.
* {prf:ref}`prop-order-properties`: rules for orders.
* {prf:ref}`thm-primitive-roots-prime`: primitive roots modulo a prime number.
* {prf:ref}`lem-orders-prime-powers`: orders modulo powers of a prime number.
* {prf:ref}`thm-units-power-of-two`: the invertible classes modulo a power of $2$.
* {prf:ref}`thm-primitive-roots-moduli`: the moduli that have primitive roots.

Throughout, $n$ is a positive integer and $p$ is a prime number ({prf:ref}`def-prime-number`). The notation $a\mid b$ and the greatest
common divisor are as on [](#sec-prime-numbers).

:::{prf:definition} Residue classes
:label: def-integers-modulo-n

Integers $a$ and $b$ are *congruent modulo $n$*, written $a\equiv b\pmod n$, if $n\mid a-b$. This is an equivalence relation. If
$a\equiv a'$ and $b\equiv b'\pmod n$, then $a+b\equiv a'+b'$ and $ab\equiv a'b'\pmod n$, because $ab-a'b'=a(b-b')+(a-a')b'$. So the
equivalence classes, which are called *residue classes modulo $n$*, form a commutative ring $\mathbb{Z}/n\mathbb{Z}$. It has $n$
elements, the classes of $0,1,\dots,n-1$. An integer $a$ is *invertible modulo $n$* if its class is invertible in this ring, that is,
if there is an integer $x$ with $ax\equiv1\pmod n$. The group of the invertible classes is denoted by $(\mathbb{Z}/n\mathbb{Z})^\times$.
:::

:::{prf:proposition} Invertible residue classes
:label: prop-units-modulo-n

1. An integer $a$ is invertible modulo $n$ if and only if $a$ and $n$ are coprime. In this case $ab\equiv ac\pmod n$ implies
   $b\equiv c\pmod n$.
1. The ring $\mathbb{Z}/n\mathbb{Z}$ is a field if and only if $n$ is a prime number.
:::

:::{prf:proof}
(1) The congruence $ax\equiv1\pmod n$ says that $ax+ny=1$ for an integer $y$. So the first claim is
{prf:ref}`prop-coprime-divisibility`(1). For the second one we multiply $ab\equiv ac$ by an integer $x$ with $ax\equiv1\pmod n$.

(2) The ring $\mathbb{Z}/1\mathbb{Z}$ has only one element, so it is not a field. If $n$ is a prime number and $n\nmid a$, then
$\gcd(a,n)=1$, because the only other positive divisor of $n$ is $n$. So every nonzero class is invertible by (1). If $n=cd$ with
$1<c,d<n$, then the classes of $c$ and $d$ are not zero, but their product is zero, so $\mathbb{Z}/n\mathbb{Z}$ is not a field.
:::

:::{prf:theorem} Chinese remainder theorem for integers
:label: thm-chinese-remainder-integers

Let $n_1,\dots,n_k$ be positive integers such that $n_i$ and $n_j$ are coprime for $i\neq j$, and let $N=n_1\cdots n_k$. The map

$$
\mathbb{Z}/N\mathbb{Z}\to\mathbb{Z}/n_1\mathbb{Z}\times\dots\times\mathbb{Z}/n_k\mathbb{Z}
$$

that sends the class of an integer $a$ to the classes of $a$ is an isomorphism of rings. So for all integers $a_1,\dots,a_k$ there is an
integer $x$ with $x\equiv a_i\pmod{n_i}$ for $i=1,\dots,k$, and $x$ is unique modulo $N$.
:::

:::{prf:proof}
The map is well defined, because every $n_i$ divides $N$, and it is a homomorphism of rings. Let $a$ and $b$ be integers with
$a\equiv b\pmod{n_i}$ for all $i$. By {prf:ref}`prop-coprime-divisibility`(4) the product $n_1\cdots n_{i-1}$ is coprime to $n_i$ for
$i=2,\dots,k$, and by {prf:ref}`prop-coprime-divisibility`(3) and induction $N$ divides $a-b$. So the map is injective. Both rings
have $N$ elements, so it is bijective.
:::

The first statement is the case of the ideals $n_i\mathbb{Z}$ of $\mathbb{Z}$ in {prf:ref}`thm-chinese-remainder`.

:::{prf:definition} Euler's totient function
:label: def-euler-totient

Let $\varphi(n)$ be the number of integers $a$ with $1\leq a\leq n$ that are coprime to $n$. The function $\varphi$ is called
*Euler's totient function*.
:::

:::{prf:proposition} Values of the totient function
:label: prop-totient-values

1. The group $(\mathbb{Z}/n\mathbb{Z})^\times$ has $\varphi(n)$ elements.
1. If $m$ and $n$ are coprime positive integers, then $\varphi(mn)=\varphi(m)\varphi(n)$.
1. For every integer $k\geq1$ we have $\varphi(p^k)=p^{k-1}(p-1)$.
1. We have $\sum_{d\mid n}\varphi(d)=n$, where $d$ runs through the positive divisors of $n$.
:::

:::{prf:proof}
(1) Every residue class contains exactly one of the integers $1,\dots,n$. So the claim is {prf:ref}`prop-units-modulo-n`(1).

(2) An element of a product of two rings is invertible if and only if its two components are invertible. So by
{prf:ref}`thm-chinese-remainder-integers` the group $(\mathbb{Z}/mn\mathbb{Z})^\times$ has as many elements as
$(\mathbb{Z}/m\mathbb{Z})^\times\times(\mathbb{Z}/n\mathbb{Z})^\times$, and we use (1).

(3) If $p\nmid a$, then $a$ is coprime to $p$, and also to $p^k$ by {prf:ref}`prop-coprime-divisibility`(4). So the integers $a$ with
$1\leq a\leq p^k$ that are not coprime to $p^k$ are the $p^{k-1}$ multiples of $p$.

(4) Let $d$ be a positive divisor of $n$ and let $c=\frac nd$. The integers $a$ with $1\leq a\leq n$ and $\gcd(a,n)=c$ are the integers
$a=cb$ with $1\leq b\leq d$ and $\gcd(b,d)=1$. Indeed, if $\gcd(a,n)=c$, then $b=\frac ac$ and $d=\frac nc$ are coprime by
{prf:ref}`prop-coprime-divisibility`(5). Conversely, let $bx+dy=1$. Then $c$ divides $a=cb$ and $n=cd$, and $ax+ny=c$, so $\gcd(a,n)$
divides $c$, and it is $c$. So there are $\varphi(d)$ such integers $a$. Every integer $a$ with $1\leq a\leq n$ is counted for exactly one
$d$.
:::

By (2) and (3), $\varphi(n)$ is the product of the numbers $p^{k-1}(p-1)=p^k\bigl(1-\frac1p\bigr)$ over the prime powers $p^k$ in the
factorisation of $n$. This is the formula of {prf:ref}`ex-coprime-integers`.

:::{prf:theorem} Euler's theorem and Fermat's little theorem
:label: thm-euler-theorem

1. If the integer $a$ is coprime to $n$, then $a^{\varphi(n)}\equiv1\pmod n$.
1. If the integer $a$ is not divisible by $p$, then $a^{p-1}\equiv1\pmod p$. For all integers $a$ we have $a^p\equiv a\pmod p$.
:::

:::{prf:proof}
(1) Let $u$ be the class of $a$ and let $P$ be the product of all elements of $(\mathbb{Z}/n\mathbb{Z})^\times$. The multiplication with $u$
permutes these $\varphi(n)$ elements ({prf:ref}`prop-units-modulo-n`(1) and {prf:ref}`prop-totient-values`(1)). So
$P=u^{\varphi(n)}P$, and since $P$ is invertible, $u^{\varphi(n)}$ is the class of $1$.

(2) We have $\varphi(p)=p-1$ by {prf:ref}`prop-totient-values`(3), so the first claim is (1). We multiply by $a$. If $p\mid a$, then
both sides of $a^p\equiv a$ are divisible by $p$.
:::

:::{prf:theorem} Wilson's theorem
:label: thm-wilson

Let $n\geq2$. Then $(n-1)!\equiv-1\pmod n$ if and only if $n$ is a prime number.
:::

:::{prf:proof}
Let $n=p$ be a prime number. By {prf:ref}`prop-units-modulo-n` the class of $(p-1)!$ is the product of all elements of the group of
the nonzero elements of the field $\mathbb{Z}/p\mathbb{Z}$. An element $u$ with $u=u^{-1}$ satisfies $(u-1)(u+1)=0$, so $u=1$ or $u=-1$. The
product of each of the other elements with its inverse is $1$. So the product of all elements is $-1$. This also holds for $p=2$, where
$-1=1$ is the only element.

If $n$ is composite, it has a divisor $d$ with $1<d<n$. Then $d$ divides $(n-1)!$, so it does not divide $(n-1)!+1$. Hence $n$ does not
divide $(n-1)!+1$ either.
:::

:::{prf:proposition} Polynomial congruences
:label: prop-polynomial-congruences

Let $f$ be a polynomial of degree $d\geq0$ with integer coefficients whose leading coefficient is not divisible by $p$. Then at most $d$ of
the integers $x=0,1,\dots,p-1$ satisfy $f(x)\equiv0\pmod p$.
:::

:::{prf:proof}
We use induction on $d$. If $d=0$, then $f$ is a constant that is not divisible by $p$. Let $d\geq1$ and let $c$ be one of these integers
with $f(c)\equiv0\pmod p$. Since $x-c$ divides $x^i-c^i$ for all $i\geq0$, we have $f(x)-f(c)=(x-c)g(x)$ with a polynomial $g$ of degree
$d-1$ with integer coefficients and the same leading coefficient. If $f(x)\equiv0\pmod p$, then $p$ divides $(x-c)g(x)$, so by
{prf:ref}`thm-euclid-lemma` we have $x\equiv c$ or $g(x)\equiv0\pmod p$. By the induction hypothesis there are at most $1+(d-1)$ such
integers $x$.
:::

:::{prf:definition} Order modulo $n$ and primitive roots
:label: def-multiplicative-order

Let $a$ be an integer that is coprime to $n$. The *order* of $a$ modulo $n$ is the smallest integer $t\geq1$ with $a^t\equiv1\pmod n$.
It exists, and it is at most $\varphi(n)$, by {prf:ref}`thm-euler-theorem`. The integer $a$ is a *primitive root modulo $n$* if its
order modulo $n$ is $\varphi(n)$.
:::

:::{prf:proposition} Rules for orders
:label: prop-order-properties

Let $a$ and $b$ be integers that are coprime to $n$, and let $t$ be the order of $a$ modulo $n$.

1. For $i,j\geq0$ we have $a^i\equiv a^j\pmod n$ if and only if $i\equiv j\pmod t$. In particular, $a^i\equiv1\pmod n$ if and only if
   $t\mid i$. The order $t$ divides $\varphi(n)$. The integer $a$ is a primitive root modulo $n$ if and only if every integer that is coprime
   to $n$ is congruent to a power of $a$ modulo $n$.
1. For $k\geq0$ the order of $a^k$ modulo $n$ is $\frac t{\gcd(k,t)}$.
1. If the order $u$ of $b$ modulo $n$ is coprime to $t$, then $ab$ has the order $tu$ modulo $n$.
:::

:::{prf:proof}
(1) Let $i\geq j$. By {prf:ref}`prop-units-modulo-n`(1) we can cancel $a^j$, so $a^i\equiv a^j$ if and only if
$a^{i-j}\equiv1\pmod n$. Let $i-j=qt+r$ with $0\leq r<t$. Then $a^{i-j}\equiv a^r$, and this is congruent to $1$ only if $r=0$, by the
choice of $t$. With {prf:ref}`thm-euler-theorem` we get $t\mid\varphi(n)$. The powers of $a$ are coprime to $n$ and form $t$ residue
classes. All $\varphi(n)$ classes of integers that are coprime to $n$ occur if and only if $t=\varphi(n)$.

(2) Let $g=\gcd(k,t)$. By (1) we have $a^{km}\equiv1\pmod n$ if and only if $t\mid km$, that is, $\frac tg\mid\frac kgm$. By
{prf:ref}`prop-coprime-divisibility`(5) and (2) this holds if and only if $\frac tg\mid m$.

(3) Let $m$ be the order of $ab$. Since $(ab)^{tu}\equiv1$, we have $m\mid tu$ by (1). Moreover $1\equiv(ab)^{mt}\equiv b^{mt}\pmod n$, so
$u\mid mt$ by (1), and $u\mid m$ by {prf:ref}`prop-coprime-divisibility`(2). In the same way $t\mid m$. So $tu\mid m$ by
{prf:ref}`prop-coprime-divisibility`(3).
:::

:::{prf:theorem} Primitive roots modulo a prime number
:label: thm-primitive-roots-prime

Let $d$ be a positive divisor of $p-1$. Then exactly $\varphi(d)$ of the integers $1,\dots,p-1$ have the order $d$ modulo $p$. In
particular, there are primitive roots modulo $p$, and exactly $\varphi(p-1)$ of the integers $1,\dots,p-1$ are primitive roots modulo $p$.
:::

:::{prf:proof}
Let $\psi(d)$ be the number of these integers with order $d$, and let $a$ be one of them. By {prf:ref}`prop-order-properties`(1) the
powers $1,a,\dots,a^{d-1}$ are $d$ incongruent solutions of $x^d\equiv1\pmod p$. By {prf:ref}`prop-polynomial-congruences` there are
no others. So every integer of order $d$ is congruent to one of these powers, and by {prf:ref}`prop-order-properties`(2) the power
$a^k$ has the order $d$ if and only if $\gcd(k,d)=1$. Since $\gcd(0,d)=\gcd(d,d)$, the number of these $k$ is $\varphi(d)$. So $\psi(d)=0$
or $\psi(d)=\varphi(d)$.

By {prf:ref}`prop-order-properties`(1) the order of each of the integers $1,\dots,p-1$ divides $\varphi(p)=p-1$. Hence

$$
\sum_{d\mid p-1}\psi(d)=p-1=\sum_{d\mid p-1}\varphi(d)
$$

by {prf:ref}`prop-totient-values`(4), and so $\psi(d)=\varphi(d)$ for all $d$.
:::

The existence of primitive roots modulo $p$ is the case of the field $\mathbb{Z}/p\mathbb{Z}$ in {prf:ref}`thm-finite-multiplicative-subgroups`.

:::{prf:lemma} Orders modulo prime powers
:label: lem-orders-prime-powers

Let $j\geq1$ be an integer, with $j\geq2$ if $p=2$, and let $a=1+p^jc$ with an integer $c$ that is not divisible by $p$. For every integer
$k\geq j$ the order of $a$ modulo $p^k$ is $p^{k-j}$. In particular, $1+p$ has the order $p^{k-1}$ modulo $p^k$ for $p\neq2$ and $k\geq1$,
and $5$ has the order $2^{k-2}$ modulo $2^k$ for $k\geq2$.
:::

:::{prf:proof}
First we show that $a^p=1+p^{j+1}c'$ with an integer $c'$ that is not divisible by $p$. We have

$$
a^p=1+p^{j+1}c+\sum_{m=2}^{p-1}\binom pmp^{jm}c^m+p^{jp}c^p.
$$

For $0<m<p$ the prime number $p$ divides $p!=\binom pmm!(p-m)!$ but not $m!(p-m)!$, so it divides $\binom pm$
({prf:ref}`thm-euclid-lemma`). Hence the terms of the sum are divisible by $p^{2j+1}$, and $2j+1\geq j+2$. Also $jp\geq j+2$, because
$j(p-1)\geq2$. So $a^p=1+p^{j+1}(c+pz)$ with an integer $z$.

By induction $a^{p^i}=1+p^{j+i}c_i$ with $p\nmid c_i$ for all $i\geq0$. For $i=k-j$ this gives $a^{p^{k-j}}\equiv1\pmod{p^k}$, and by
{prf:ref}`prop-order-properties`(1) the order of $a$ divides $p^{k-j}$. If $k>j$, then $a^{p^{k-j-1}}\not\equiv1\pmod{p^k}$, so the
order does not divide $p^{k-j-1}$. So it is $p^{k-j}$. The two examples are the cases $j=c=1$, and $p=j=2$ and $c=1$.
:::

:::{prf:theorem} Invertible classes modulo a power of two
:label: thm-units-power-of-two

Let $k\geq2$ be an integer. Every odd integer is congruent modulo $2^k$ to $(-1)^e5^f$ for exactly one pair of integers $e\in\{0,1\}$ and
$0\leq f<2^{k-2}$. If $k\geq3$, then $a^{2^{k-2}}\equiv1\pmod{2^k}$ for all odd integers $a$, and there are no primitive roots modulo $2^k$.
:::

:::{prf:proof}
By {prf:ref}`lem-orders-prime-powers` and {prf:ref}`prop-order-properties`(1) the $2^{k-2}$ powers $5^f$ are incongruent modulo
$2^k$. They are congruent to $1$ modulo $4$, and the numbers $-5^f$ are congruent to $3$ modulo $4$. So the $2^{k-1}$ numbers $(-1)^e5^f$
are incongruent modulo $2^k$. By {prf:ref}`prop-totient-values`(3) the odd integers form $\varphi(2^k)=2^{k-1}$ classes modulo $2^k$,
so all of them occur. If $k\geq3$, then $2^{k-2}$ is even, and the last claims follow, because $5^{2^{k-2}}\equiv1\pmod{2^k}$ and
$2^{k-2}<\varphi(2^k)$.
:::

:::{prf:theorem} Moduli with primitive roots
:label: thm-primitive-roots-moduli

There is a primitive root modulo $n$ if and only if $n$ is one of the numbers $1$, $2$, $4$, $q^k$, and $2q^k$, where $q$ is an odd prime
number and $k\geq1$ is an integer.
:::

:::{prf:proof}
The integer $1$ is a primitive root modulo $1$ and modulo $2$, and $3$ is one modulo $4$. Let $q$ be an odd prime number and $k\geq1$. Let
$g$ be a primitive root modulo $q$ ({prf:ref}`thm-primitive-roots-prime`), and let $t$ be its order modulo $q^k$. Then
$g^t\equiv1\pmod q$, so $q-1$ divides $t$ by {prf:ref}`prop-order-properties`(1). By {prf:ref}`prop-order-properties`(2),
$h=g^{t/(q-1)}$ has the order $q-1$ modulo $q^k$. By {prf:ref}`lem-orders-prime-powers`, $1+q$ has the order $q^{k-1}$ modulo $q^k$. The
numbers $q-1$ and $q^{k-1}$ are coprime. By {prf:ref}`prop-order-properties`(3) and {prf:ref}`prop-totient-values`(3),
$a=h(1+q)$ has the order $(q-1)q^{k-1}=\varphi(q^k)$, so it is a primitive root modulo $q^k$. We may assume that $a$ is odd, because we can
replace it by $a+q^k$. Then $a^i-1$ is even for all $i\geq0$, so it is divisible by $2q^k$ if and only if it is divisible by $q^k$
({prf:ref}`prop-coprime-divisibility`(3)). So $a$ has the same order modulo $2q^k$ and modulo $q^k$. This order is
$\varphi(q^k)=\varphi(2q^k)$, so $a$ is a primitive root modulo $2q^k$.

Now let $n$ be none of these numbers. If $n$ is a power of $2$, then $n=2^k$ with $k\geq3$, and there is no primitive root by
{prf:ref}`thm-units-power-of-two`. Otherwise $n=rs$ with coprime integers $r>2$ and $s>2$. Indeed, let $r$ be the largest power of an odd
prime divisor of $n$ that divides $n$. Then $s=\frac nr$ is coprime to $r$, and it is not $1$ or $2$. The integer $-1$ has the order $2$
modulo $r$ and modulo $s$. So $\varphi(r)$ and $\varphi(s)$ are even by {prf:ref}`prop-order-properties`(1). Let
$m=\frac12\varphi(r)\varphi(s)$, and let $a$ be coprime to $n$. By {prf:ref}`thm-euler-theorem` we have $a^m\equiv1$ modulo $r$ and
modulo $s$, and so modulo $n$ by {prf:ref}`prop-coprime-divisibility`(3). Since $\varphi(n)=\varphi(r)\varphi(s)=2m$, the integer $a$
is not a primitive root modulo $n$.
:::

% history

Dickson reports a rule for finding a number from its remainders modulo $3$, $5$, and $7$ in the
Chinese work of Sun-Tsu, which he places in about the first century. To Yih-hing, a priest of the
early eighth century, he attributes the extension of the rule to moduli that need not be
relatively prime, and he describes the method that Ch'in Chiu-shao gave in about 1247 for any
number of moduli that are relatively prime in pairs. In Europe, a German manuscript of the
fifteenth century proved a general rule that corresponds to the Chinese one, Beveridge gave the
rule for two and for three relatively prime moduli in 1669, and Euler gave it for any number of
them at the end of a paper for the years 1734 and 1735 (Chapter II, pp. 57–61 of
{cite}`Dickson1920`; pp. 19–20 of {cite}`Euler1849`). Gauss treats first arbitrary moduli, and
then moduli that are relatively prime in pairs, for which he gives the same rule (Arts. 32–36 of
{cite}`Gauss1801`).

Fermat stated in a letter of 1640 that a prime number $p$ divides $a^{p-1}-1$ if it does not
divide $a$. The first published proof is Euler's, in a volume for the year 1736. Later he extended
the theorem to all moduli $n$. For this he studied the number $\varphi(n)$ in a paper for the
years 1760 and 1761, which contains the rule for products and the value at prime powers (Chapter
III, pp. 59–61, and Chapter V, p. 113 of {cite}`Dickson1919`; pp. 21–23, 277, and 279–280 of
{cite}`Euler1849`). The notation $\varphi$ is due to Gauss, who also proved
{prf:ref}`prop-totient-values`(4) (Arts. 38 and 39 of {cite}`Gauss1801`).

Lagrange reports that he found the theorem that a prime number $p$ divides $(p-1)!+1$ in a book of 1770 by
Waring. He gave the first proof, and the converse, in a paper that was read in 1771 (pp. 425 and
432 of {cite}`Lagrange1773Wilson`; Chapter III, p. 62 of {cite}`Dickson1919`). Gauss says that
Waring attributed the theorem to Wilson (Art. 76 of {cite}`Gauss1801`). The proof with pairs of
inverse classes is in Gauss's book (Art. 77 of {cite}`Gauss1801`).

Lambert stated without proof in 1769 that there are primitive roots modulo every prime number.
Euler introduced the name in 1773, with a proof that is not complete, and Legendre deduced in
1785, without giving all the steps, that $\varphi(d)$ classes have the order $d$ (Chapter VII, pp.
181–182 of {cite}`Dickson1919`; p. 518 of {cite}`Euler1849`). Gauss gave two proofs, of which the
first is the one given here for {prf:ref}`thm-primitive-roots-prime` (Arts. 52–55 of
{cite}`Gauss1801`). For the number of solutions of a polynomial congruence
({prf:ref}`prop-polynomial-congruences`) he refers to Lagrange (Art. 44 of {cite}`Gauss1801`).
Gauss also determined which moduli have primitive roots, and he used the powers of $5$ for the
moduli $2^k$ (Arts. 82–92 of {cite}`Gauss1801`; Chapter VII, p. 183 of {cite}`Dickson1919`). The
proof of {prf:ref}`lem-orders-prime-powers` follows Shoup (Section 7.5 of {cite}`Shoup2008`).
Stein's book uses {prf:ref}`prop-order-properties`(3) for another proof that there are primitive
roots modulo every prime number: it obtains them as products of integers whose orders are prime
powers (Theorem 2.5.8 of {cite}`Stein2017`).

% formalisation-note

The results of this page are formalised in Mathlib. The ring of residue classes is the type `ZMod n`. The Chinese remainder theorem
is in `Mathlib/Data/ZMod/Basic.lean` by Chris Hughes, for two moduli, and in `Mathlib/Data/ZMod/QuotientRing.lean` by Anne
Baanen, for finitely many. Euler's totient function is in `Mathlib/Data/Nat/Totient.lean` by Chris Hughes, and the theorems of Fermat
and Euler are in `Mathlib/FieldTheory/Finite/Basic.lean` by Chris Hughes, Joey van Langen, and Casper Putz. Wilson's theorem is in
`Mathlib/NumberTheory/Wilson.lean` by John Nicol, Haobo Ma, and Wenlin Zhang. The orders of elements and the cyclic groups are
treated in `Mathlib/GroupTheory/OrderOfElement.lean` by Johannes Hölzl and Julian Kuelshammer, and in
`Mathlib/GroupTheory/SpecificGroups/Cyclic.lean` by Johannes Hölzl. The moduli with primitive roots are determined in
`Mathlib/RingTheory/ZMod/UnitsCyclic.lean` by Antoine Chambert-Loir and Junyan Xu; there a primitive root is a generator of the group
$(\mathbb{Z}/n\mathbb{Z})^\times$. The congruence for the powers of odd integers in {prf:ref}`thm-units-power-of-two` comes from the
values of the Carmichael function in `Mathlib/NumberTheory/ArithmeticFunction/Carmichael.lean` by Snir Broshi.
