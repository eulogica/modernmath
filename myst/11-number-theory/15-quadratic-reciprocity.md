(sec-quadratic-reciprocity)=
# Quadratic reciprocity

An integer is a quadratic residue modulo a prime number $p$ if it is congruent to a square modulo $p$ and not divisible by $p$. For two
different odd prime numbers $p$ and $q$ the law of quadratic reciprocity says that $p$ is a quadratic residue modulo $q$ if and only if $q$
is a quadratic residue modulo $p$, unless both are congruent to $3$ modulo $4$. In that case exactly one of them is a quadratic residue
modulo the other. Together with two supplementary laws, for $-1$ and for $2$, the law allows one to decide quickly whether a given integer
is a quadratic residue.

This page contains the following statements.

* {prf:ref}`def-legendre-symbol`: quadratic residues and the Legendre symbol.
* {prf:ref}`thm-euler-criterion`: Euler's criterion.
* {prf:ref}`prop-legendre-symbol-properties`: rules for the Legendre symbol, and the quadratic character of $-1$.
* {prf:ref}`lem-gauss-lemma-residues`: Gauss's lemma on quadratic residues.
* {prf:ref}`prop-legendre-symbol-two`: the quadratic characters of $2$ and $-2$.
* {prf:ref}`lem-eisenstein-lemma`: Eisenstein's lemma.
* {prf:ref}`thm-quadratic-reciprocity`: the law of quadratic reciprocity.
* {prf:ref}`ex-reciprocity-three-five`: the quadratic characters of $3$, $-3$, and $5$.
* {prf:ref}`def-jacobi-symbol`: the Jacobi symbol.
* {prf:ref}`thm-jacobi-symbol`: rules and reciprocity for the Jacobi symbol.
* {prf:ref}`ex-jacobi-symbol`: a computation, and a warning.

Throughout, $p$ is an odd prime number. Congruences are as in {prf:ref}`def-integers-modulo-n`.

:::{prf:definition} Legendre symbol
:label: def-legendre-symbol

Let $a$ be an integer that is not divisible by $p$. It is a *quadratic residue modulo $p$* if there is an integer $x$ with
$x^2\equiv a\pmod p$, and otherwise it is a *quadratic nonresidue modulo $p$*. For every integer $a$ the *Legendre symbol* is

$$
\Bigl(\frac ap\Bigr)=
\begin{cases}
1&\text{if $a$ is a quadratic residue modulo $p$,}\\
-1&\text{if $a$ is a quadratic nonresidue modulo $p$,}\\
0&\text{if $p\mid a$.}
\end{cases}
$$
:::

:::{prf:theorem} Euler's criterion
:label: thm-euler-criterion

For every integer $a$,

$$
\Bigl(\frac ap\Bigr)\equiv a^{(p-1)/2}\pmod p.
$$
:::

:::{prf:proof}
If $p\mid a$, both sides are divisible by $p$. Let $p\nmid a$, and let $b=a^{(p-1)/2}$. By {prf:ref}`thm-euler-theorem` we have
$b^2\equiv1$, so $p$ divides $(b-1)(b+1)$, and $b\equiv1$ or $b\equiv-1$ by {prf:ref}`thm-euclid-lemma`. Let $g$ be a primitive root
modulo $p$ ({prf:ref}`thm-primitive-roots-prime`). Its order is $\varphi(p)=p-1$ by {prf:ref}`prop-totient-values`(3). By
{prf:ref}`prop-order-properties`(1) there is an integer $k\geq0$ with $a\equiv g^k$. If $k$ is even, then $a$ is a quadratic residue.
Conversely, let $a\equiv x^2$. Then $x\equiv g^i$ for some $i\geq0$, and $k\equiv2i\pmod{p-1}$ by
{prf:ref}`prop-order-properties`(1), so $k$ is even, because $p-1$ is even. Finally $b\equiv g^{k(p-1)/2}$, and by the same
proposition this is congruent to $1$ if and only if $p-1$ divides $\frac{k(p-1)}2$, that is, if and only if $k$ is even. So $b\equiv1$ if
and only if $a$ is a quadratic residue.
:::

:::{prf:proposition} Rules for the Legendre symbol
:label: prop-legendre-symbol-properties

Let $a$ and $b$ be integers.

1. If $a\equiv b\pmod p$, then $\bigl(\frac ap\bigr)=\bigl(\frac bp\bigr)$. Moreover
   $\bigl(\frac{ab}p\bigr)=\bigl(\frac ap\bigr)\bigl(\frac bp\bigr)$.
1. Exactly $1+\bigl(\frac ap\bigr)$ of the integers $x=0,1,\dots,p-1$ satisfy $x^2\equiv a\pmod p$.
1. Among the integers $1,\dots,p-1$ there are $\frac{p-1}2$ quadratic residues and $\frac{p-1}2$ quadratic nonresidues. So
   $\sum_{a=0}^{p-1}\bigl(\frac ap\bigr)=0$.
1. We have $\bigl(\frac{-1}p\bigr)=(-1)^{(p-1)/2}$. So $-1$ is a quadratic residue modulo $p$ if and only if $p\equiv1\pmod4$.
:::

:::{prf:proof}
(1) The first claim is clear from the definition. By {prf:ref}`thm-euler-criterion` the two sides of the second equation are congruent
modulo $p$. They belong to $\{-1,0,1\}$, and these numbers are incongruent because $p>2$. So the two sides are equal.

(2) If $p\mid a$, then $x^2\equiv0$ only for $x=0$. If $a$ is a quadratic nonresidue, there is no such $x$. If $a$ is a quadratic residue,
let $x_0^2\equiv a$. Then $x^2\equiv a$ if and only if $p$ divides $(x-x_0)(x+x_0)$, that is, if and only if $x\equiv x_0$ or $x\equiv-x_0$
({prf:ref}`thm-euclid-lemma`). These two classes are different, because $p$ does not divide $2x_0$.

(3) By (2) the squares of $1,\dots,p-1$ take each quadratic residue class exactly twice. So there are $\frac{p-1}2$ quadratic residue
classes.

(4) By {prf:ref}`thm-euler-criterion` the two sides are congruent modulo $p$, and both are $1$ or $-1$. So they are equal.
:::

:::{prf:lemma} Gauss's lemma on quadratic residues
:label: lem-gauss-lemma-residues

Let $a$ be an integer that is not divisible by $p$. For $1\leq j\leq\frac{p-1}2$ let $r_j=ja\bmod p$, and let $s_j=r_j$ if $r_j<\frac p2$
and $s_j=p-r_j$ if $r_j>\frac p2$. Let $\mu$ be the number of these integers $j$ with $r_j>\frac p2$.

1. The numbers $s_1,\dots,s_{(p-1)/2}$ are the numbers $1,\dots,\frac{p-1}2$ in some order.
1. We have $\bigl(\frac ap\bigr)=(-1)^\mu$.
:::

:::{prf:proof}
(1) We have $1\leq r_j\leq p-1$, so $1\leq s_j\leq\frac{p-1}2$, and $s_j\equiv ja$ or $s_j\equiv-ja\pmod p$. If $s_i=s_j$, then $p$ divides
$(i-j)a$ or $(i+j)a$, so it divides $i-j$ or $i+j$ by {prf:ref}`thm-euclid-lemma`. Since $0<i+j<p$ and $|i-j|<p$, this gives $i=j$. So
the $\frac{p-1}2$ numbers $s_j$ are different, and they are the numbers $1,\dots,\frac{p-1}2$ in some order.

(2) By (1) the product of all $s_j$ is

$$
\Bigl(\frac{p-1}2\Bigr)!\equiv(-1)^\mu a^{(p-1)/2}\Bigl(\frac{p-1}2\Bigr)!\pmod p.
$$

The factorial is not divisible by $p$, so we can cancel it ({prf:ref}`prop-units-modulo-n`(1)), and $a^{(p-1)/2}\equiv(-1)^\mu$. Now
we use {prf:ref}`thm-euler-criterion`.
:::

:::{prf:proposition} Quadratic characters of $2$ and $-2$
:label: prop-legendre-symbol-two

We have $\bigl(\frac2p\bigr)=(-1)^{(p^2-1)/8}$. So $2$ is a quadratic residue modulo $p$ if and only if $p$ is congruent to $1$ or $7$
modulo $8$. The integer $-2$ is a quadratic residue modulo $p$ if and only if $p$ is congruent to $1$ or $3$ modulo $8$.
:::

:::{prf:proof}
We apply {prf:ref}`lem-gauss-lemma-residues` to $a=2$. The numbers $2j$ with $1\leq j\leq\frac{p-1}2$ are smaller than $p$, and
$2j>\frac p2$ says that $j>\frac p4$. So $\mu=\frac{p-1}2-\lfloor\frac p4\rfloor$. For $p=8m+1$, $8m+3$, $8m+5$, and $8m+7$ this number is
$2m$, $2m+1$, $2m+1$, and $2m+2$. So $\bigl(\frac2p\bigr)=1$ if and only if $p=8m\pm1$ for an integer $m$. In this case
$\frac{p^2-1}8=8m^2\pm2m$ is even, and for $p=8m\pm3$ the number $\frac{p^2-1}8=8m^2\pm6m+1$ is odd. The claim for $-2$ follows from
{prf:ref}`prop-legendre-symbol-properties`(1) and (4): the symbol $\bigl(\frac{-1}p\bigr)$ is $1$, $-1$, $1$, and $-1$ in the four
cases.
:::

:::{prf:lemma} Eisenstein's lemma
:label: lem-eisenstein-lemma

Let $a$ be an odd positive integer that is not divisible by $p$. Then

$$
\Bigl(\frac ap\Bigr)=(-1)^s\qquad\text{with}\qquad s=\sum_{j=1}^{(p-1)/2}\Bigl\lfloor\frac{ja}p\Bigr\rfloor.
$$
:::

:::{prf:proof}
Let $r_j$, $s_j$, and $\mu$ be as in {prf:ref}`lem-gauss-lemma-residues`. Then $ja=p\lfloor\frac{ja}p\rfloor+r_j$. Since $a$ and $p$
are odd, $j\equiv\lfloor\frac{ja}p\rfloor+r_j\pmod2$. Moreover $r_j=s_j$ if $r_j<\frac p2$, and $r_j=p-s_j\equiv1+s_j\pmod2$ if
$r_j>\frac p2$. We sum over all $j$. By {prf:ref}`lem-gauss-lemma-residues`(1) the numbers $s_j$ are the numbers $j$ in some
order, so their sums cancel, and $0\equiv s+\mu\pmod2$. Hence $(-1)^s=(-1)^\mu$, and the claim is {prf:ref}`lem-gauss-lemma-residues`(2).
:::

:::{prf:theorem} Law of quadratic reciprocity
:label: thm-quadratic-reciprocity

Let $p$ and $q$ be different odd prime numbers. Then

$$
\Bigl(\frac pq\Bigr)\Bigl(\frac qp\Bigr)=(-1)^{\frac{p-1}2\cdot\frac{q-1}2}.
$$

So $\bigl(\frac pq\bigr)=\bigl(\frac qp\bigr)$ if $p$ or $q$ is congruent to $1$ modulo $4$, and
$\bigl(\frac pq\bigr)=-\bigl(\frac qp\bigr)$ if both are congruent to $3$ modulo $4$.
:::

:::{prf:proof}
Let $S$ be the set of the pairs $(x,y)$ of integers with $1\leq x\leq\frac{p-1}2$ and $1\leq y\leq\frac{q-1}2$. There is no pair in $S$ with
$qx=py$, because otherwise $p$ divides $qx$, and so it divides $q$ or $x$ ({prf:ref}`thm-euclid-lemma`). For a given $x$ the pairs in $S$
with $py<qx$ are those with $1\leq y\leq\lfloor\frac{qx}p\rfloor$, because $\frac{qx}p<\frac q2$. So there are
$s=\sum_{x=1}^{(p-1)/2}\lfloor\frac{qx}p\rfloor$ pairs with $py<qx$. In the same way there are
$t=\sum_{y=1}^{(q-1)/2}\lfloor\frac{py}q\rfloor$ pairs with $qx<py$. So $s+t=\frac{p-1}2\cdot\frac{q-1}2$. By
{prf:ref}`lem-eisenstein-lemma` we have $\bigl(\frac qp\bigr)=(-1)^s$ and $\bigl(\frac pq\bigr)=(-1)^t$.
:::

:::{prf:example} Quadratic characters of $3$, $-3$, and $5$
:label: ex-reciprocity-three-five

1. Let $p>3$. By {prf:ref}`thm-quadratic-reciprocity`, $\bigl(\frac3p\bigr)=(-1)^{(p-1)/2}\bigl(\frac p3\bigr)$, and
   $\bigl(\frac p3\bigr)$ is $1$ if $p\equiv1\pmod3$ and $-1$ if $p\equiv2\pmod3$. So $3$ is a quadratic residue modulo $p$ if and only if
   $p$ is congruent to $1$ or $11$ modulo $12$. With {prf:ref}`prop-legendre-symbol-properties` we get
   $\bigl(\frac{-3}p\bigr)=\bigl(\frac p3\bigr)$. So $-3$ is a quadratic residue modulo $p$ if and only if $p\equiv1\pmod3$.
1. Let $p\neq5$. Then $\bigl(\frac5p\bigr)=\bigl(\frac p5\bigr)$. The quadratic residues modulo $5$ are the integers congruent to $1$ or
   $4$. So $5$ is a quadratic residue modulo $p$ if and only if $p$ is congruent to $1$ or $4$ modulo $5$.
:::

:::{prf:definition} Jacobi symbol
:label: def-jacobi-symbol

Let $a$ be an integer, let $n$ be an odd positive integer, and let $n=p_1\cdots p_r$ be its factorisation into prime numbers. The
*Jacobi symbol* is the product

$$
\Bigl(\frac an\Bigr)=\Bigl(\frac a{p_1}\Bigr)\cdots\Bigl(\frac a{p_r}\Bigr)
$$

of Legendre symbols. So $\bigl(\frac a1\bigr)=1$, and for a prime number $n$ it is the Legendre symbol.
:::

:::{prf:theorem} Rules for the Jacobi symbol
:label: thm-jacobi-symbol

Let $m$ and $n$ be odd positive integers, and let $a$ and $b$ be integers.

1. The symbol $\bigl(\frac an\bigr)$ is $0$ if $a$ and $n$ are not coprime, and otherwise it is $1$ or $-1$. If $a\equiv b\pmod n$, then
   $\bigl(\frac an\bigr)=\bigl(\frac bn\bigr)$.
1. We have $\bigl(\frac{ab}n\bigr)=\bigl(\frac an\bigr)\bigl(\frac bn\bigr)$ and
   $\bigl(\frac a{mn}\bigr)=\bigl(\frac am\bigr)\bigl(\frac an\bigr)$.
1. We have $\bigl(\frac{-1}n\bigr)=(-1)^{(n-1)/2}$ and $\bigl(\frac2n\bigr)=(-1)^{(n^2-1)/8}$.
1. We have $\bigl(\frac mn\bigr)=(-1)^{\frac{m-1}2\cdot\frac{n-1}2}\bigl(\frac nm\bigr)$.
1. If $a$ is coprime to $n$ and congruent to a square modulo $n$, then $\bigl(\frac an\bigr)=1$.
:::

:::{prf:proof}
(1) If $\gcd(a,n)\neq1$, it has a prime divisor $p$ ({prf:ref}`prop-least-prime-divisor`), and the factor $\bigl(\frac ap\bigr)$ of
$\bigl(\frac an\bigr)$ is $0$. If $a$ and $n$ are coprime, no prime divisor of $n$ divides $a$, so all factors are $1$ or $-1$. The second
claim follows from {prf:ref}`prop-legendre-symbol-properties`(1).

(2) The first equation follows from {prf:ref}`prop-legendre-symbol-properties`(1), and the second one from the definition.

(3) The integer $(mn-1)-(m-1)-(n-1)=(m-1)(n-1)$ is divisible by $4$, so $\frac{mn-1}2\equiv\frac{m-1}2+\frac{n-1}2\pmod2$. The square of an
odd integer is congruent to $1$ modulo $8$, so $(m^2n^2-1)-(m^2-1)-(n^2-1)=(m^2-1)(n^2-1)$ is divisible by $64$, and
$\frac{m^2n^2-1}8\equiv\frac{m^2-1}8+\frac{n^2-1}8\pmod2$. So both sides of the two equations are multiplicative in $n$, and it suffices to
consider prime numbers $n$. This is {prf:ref}`prop-legendre-symbol-properties`(4) and {prf:ref}`prop-legendre-symbol-two`.

(4) If $m$ and $n$ are not coprime, both sides are $0$ by (1). Otherwise let $m=p_1\cdots p_r$ and $n=q_1\cdots q_s$ with prime numbers.
Then $p_i\neq q_j$ for all $i$ and $j$, and by (2) and {prf:ref}`thm-quadratic-reciprocity`

$$
\Bigl(\frac mn\Bigr)\Bigl(\frac nm\Bigr)=\prod_{i=1}^r\prod_{j=1}^s\Bigl(\frac{p_i}{q_j}\Bigr)\Bigl(\frac{q_j}{p_i}\Bigr)=(-1)^e,\qquad
e=\sum_{i=1}^r\frac{p_i-1}2\cdot\sum_{j=1}^s\frac{q_j-1}2.
$$

By the first congruence in the proof of (3), $e\equiv\frac{m-1}2\cdot\frac{n-1}2\pmod2$.

(5) Let $a\equiv x^2\pmod n$. Then $x$ is coprime to $n$, and $\bigl(\frac an\bigr)=\bigl(\frac xn\bigr)^2=1$ by (1) and (2).
:::

:::{prf:example} A computation, and a warning
:label: ex-jacobi-symbol

1. The number $1009$ is a prime number that is congruent to $1$ modulo $4$. By {prf:ref}`thm-jacobi-symbol`

   $$
   \begin{aligned}
   \Bigl(\frac{713}{1009}\Bigr)&=\Bigl(\frac{1009}{713}\Bigr)=\Bigl(\frac{296}{713}\Bigr)=\Bigl(\frac2{713}\Bigr)^3\Bigl(\frac{37}{713}\Bigr)
   =\Bigl(\frac{713}{37}\Bigr)\\
   &=\Bigl(\frac{10}{37}\Bigr)=\Bigl(\frac2{37}\Bigr)\Bigl(\frac5{37}\Bigr)=-\Bigl(\frac{37}5\Bigr)=-\Bigl(\frac25\Bigr)=1,
   \end{aligned}
   $$

   because $296=2^3\cdot37$, $713\equiv1$ and $37\equiv5\pmod8$. So $713$ is a quadratic residue modulo $1009$. The factorisation
   $713=23\cdot31$ is not needed.
1. The converse of {prf:ref}`thm-jacobi-symbol`(5) is false. We have
   $\bigl(\frac2{15}\bigr)=\bigl(\frac23\bigr)\bigl(\frac25\bigr)=(-1)(-1)=1$, but $2$ is not congruent to a square modulo $15$, because it
   is not congruent to a square modulo $3$.
:::

% history

Gauss says that Euler was the first to prove for which prime numbers $-1$ is a quadratic residue.
The rules for $2$ and $-2$ were known to Fermat, and Lagrange gave the first proof of them, in a
memoir of 1775 (Arts. 110 and 116 of {cite}`Gauss1801`).

The history of the law of quadratic reciprocity is told in Smith's report on the theory of
numbers. A theorem in Euler's *Opuscula analytica*, which he left without proof, is equivalent to
the law. Legendre stated the law in a memoir for the year 1785, with a proof that is not complete,
and he introduced his symbol in his book of 1798 (Arts. 16 and 17, pp. 55–59 of
{cite}`Smith1894`). The first complete proof, by induction on the prime numbers, was published by
Gauss in 1801 (Arts. 135–144 and 151 of {cite}`Gauss1801`). He gave several other proofs.
{prf:ref}`lem-gauss-lemma-residues` belongs to his third proof, which he presented in 1808.
Eisenstein simplified this proof by counting the points with integer coordinates in a rectangle,
as in the proof of {prf:ref}`thm-quadratic-reciprocity` (Arts. 17–19, pp. 59–62 of
{cite}`Smith1894`). The proof is arranged here as in Shoup's book (Section 12.1 of
{cite}`Shoup2008`).

Gauss extended the law to composite odd numbers (Art. 133 of {cite}`Gauss1801`). Jacobi introduced
his symbol for this extension in a note of 1837 (Art. 17, pp. 58–59 of {cite}`Smith1894`).

% formalisation-note

Most results of this page are formalised in Mathlib, in the folder `Mathlib/NumberTheory/LegendreSymbol`. The rules for the Legendre
symbol and the law of quadratic reciprocity are in the files `Basic.lean` and `QuadraticReciprocity.lean` by Chris Hughes and
Michael Stoll, and the lemmas of Gauss and Eisenstein are in `GaussEisensteinLemmas.lean` by Chris Hughes. The proof of the law in
Mathlib uses Gauss sums instead of these lemmas. The Jacobi symbol is in `JacobiSymbol.lean` by Michael Stoll, Thomas Zhu, and Mario
Carneiro. The number of quadratic residues in {prf:ref}`prop-legendre-symbol-properties`(3) was not found as a statement of its own
in Mathlib, where it is a case of a theorem on the powers in a finite cyclic group. It is formalised in Tau Ceti by the Tau Ceti
contributors, for all finite fields of odd characteristic, in `TauCeti/FieldTheory/Finite/EulerCriterion.lean`. Two claims of
{prf:ref}`ex-reciprocity-three-five` are also in Tau Ceti, in the folder `TauCeti/NumberTheory`: the quadratic character of $5$ in
`LegendreSymbol/Five.lean`, and the equation $\bigl(\frac{-3}p\bigr)=\bigl(\frac p3\bigr)$, as a case of a general one, in
`Multiquadratic/Legendre/PrimeDiscriminant/Basic.lean`.
