(sec-sums-of-squares)=
# Sums of two and four squares

A prime number is a sum of two squares of integers if and only if it is $2$ or congruent to $1$ modulo $4$. A positive integer is a sum of
two squares if and only if every prime number that is congruent to $3$ modulo $4$ has an even exponent in its factorisation. Every positive
integer is a sum of four squares, and three squares are not always enough. A product of sums of two squares is again a sum of two squares,
and the same holds for sums of four squares, so the main case is that of prime numbers.

This page contains the following statements.

* {prf:ref}`lem-square-sum-identities`: identities for products of sums of two and of four squares.
* {prf:ref}`lem-thue`: Thue's lemma on small solutions of linear congruences.
* {prf:ref}`prop-primitive-two-squares`: sums of two coprime squares.
* {prf:ref}`thm-fermat-two-squares`: Fermat's theorem on sums of two squares.
* {prf:ref}`thm-sums-two-squares`: the integers that are sums of two squares.
* {prf:ref}`lem-two-squares-modulo-prime`: sums of two squares modulo a prime number.
* {prf:ref}`thm-lagrange-four-squares`: Lagrange's four-square theorem.
* {prf:ref}`prop-not-three-squares`: integers that are not sums of three squares.

A square is the square $x^2$ of an integer $x$, which may be $0$. Congruences are as in {prf:ref}`def-integers-modulo-n`, and $v_p(n)$
is the valuation of {prf:ref}`def-p-adic-valuation`.

:::{prf:lemma} Identities for sums of squares
:label: lem-square-sum-identities

Let $a,b,c,d,w,x,y,z$ be elements of a commutative ring.

1. We have $(a^2+b^2)(x^2+y^2)=(ax-by)^2+(ay+bx)^2$.
1. We have

   $$
   \begin{aligned}
   (a^2+b^2+c^2+d^2)(w^2+x^2+y^2+z^2)
   ={}&(aw+bx+cy+dz)^2\\
   &{}+(ax-bw-cz+dy)^2\\
   &{}+(ay+bz-cw-dx)^2\\
   &{}+(az-by+cx-dw)^2.
   \end{aligned}
   $$
:::

:::{prf:proof}
(1) In the expansion of the right-hand side the terms $-2abxy$ and $2abxy$ cancel.

(2) The squares of the sixteen products $aw,ax,\dots,dz$ occur once on both sides. The mixed terms on the right-hand side are twice the sums

$$
\begin{aligned}
&abwx+acwy+adwz+bcxy+bdxz+cdyz,\\
&{}-abwx-acxz+adxy+bcwz-bdwy-cdyz,\\
&abyz-acwy-adxy-bcwz-bdxz+cdwx,\\
&{}-abyz+acxz-adwz-bcxy+bdwy-cdwx,
\end{aligned}
$$

and the sum of these four expressions is $0$.
:::

:::{prf:lemma} Thue's lemma
:label: lem-thue

Let $n\geq1$ and $b$ be integers. There are integers $x$ and $y$, not both $0$, with $x\equiv by\pmod n$ and $x^2\leq n$ and $y^2\leq n$.
:::

:::{prf:proof}
Let $k$ be the largest integer with $k^2\leq n$. There are $(k+1)^2>n$ pairs $(i,j)$ of integers with $0\leq i,j\leq k$. So there are two
different pairs $(i,j)$ and $(i',j')$ with $i-bj\equiv i'-bj'\pmod n$. We take $x=i-i'$ and $y=j-j'$. Then $x\equiv by\pmod n$, and the
absolute values of $x$ and $y$ are at most $k$.
:::

:::{prf:proposition} Sums of two coprime squares
:label: prop-primitive-two-squares

Let $n\geq1$ be an integer. There are coprime integers $x$ and $y$ with $n=x^2+y^2$ if and only if there is an integer $b$ with
$b^2\equiv-1\pmod n$.
:::

:::{prf:proof}
Let $n=x^2+y^2$ with coprime $x$ and $y$. A prime number that divides $n$ and $y$ divides $x^2$, and so also $x$
({prf:ref}`thm-euclid-lemma`), which is impossible. So $n$ and $y$ are coprime by {prf:ref}`prop-least-prime-divisor`, and there
is an integer $z$ with $yz\equiv1\pmod n$ ({prf:ref}`prop-units-modulo-n`(1)). For $b=xz$ we get
$b^2+1\equiv(x^2+y^2)z^2\equiv0\pmod n$.

Conversely, let $b^2\equiv-1\pmod n$. For $n=1$ we have $1=1^2+0^2$, and for $n=2$ we have $2=1^2+1^2$. Let $n\geq3$, and let $x$ and $y$ be
as in {prf:ref}`lem-thue`. Then $x^2+y^2\equiv(b^2+1)y^2\equiv0\pmod n$ and $0<x^2+y^2\leq2n$. So $x^2+y^2$ is $n$ or $2n$. If it is $2n$,
then $x^2=y^2=n$, so $n=m^2$ with an integer $m\geq2$, and $x=\pm m$ and $y=\pm m$. Hence $m^2$ divides $m(1-b)$ or $m(1+b)$, so
$b\equiv\pm1\pmod m$ and $b^2\equiv1\pmod m$. But $b^2\equiv-1\pmod m$, so $m$ divides $2$, and $n=4$. This is impossible, because $b^2$ is
congruent to $0$ or $1$ modulo $4$. So $x^2+y^2=n$.

It remains to show that $x$ and $y$ are coprime. Let $x=by+ln$ with an integer $l$, and let $b^2+1=en$ with an integer $e$. Then

$$
n=x^2+y^2=(by+ln)x+y^2=(b^2+1)y^2+blny+lnx=n(ey^2+bly+lx).
$$

So $(ey+bl)y+lx=1$, and $x$ and $y$ are coprime by {prf:ref}`prop-coprime-divisibility`(1).
:::

:::{prf:theorem} Fermat's theorem on sums of two squares
:label: thm-fermat-two-squares

A prime number $p$ is a sum of two squares if and only if $p=2$ or $p\equiv1\pmod4$. In this case there is exactly one pair $(x,y)$ of
integers with $0\leq x\leq y$ and $p=x^2+y^2$.
:::

:::{prf:proof}
We have $2=1^2+1^2$. If $p\equiv1\pmod4$, there is an integer $b$ with $b^2\equiv-1\pmod p$ by
{prf:ref}`prop-legendre-symbol-properties`(4), so $p$ is a sum of two squares by {prf:ref}`prop-primitive-two-squares`. A
square is congruent to $0$ or $1$ modulo $4$, so a sum of two squares is not congruent to $3$ modulo $4$.

Now let $p=x^2+y^2=w^2+z^2$ with nonnegative integers. They are all positive, because $p$ is not a square, and so they are smaller than
$\sqrt p$. The integers $x$ and $y$ are coprime, because the square of a common divisor divides $p$, and so are $w$ and $z$. The integer

$$
(xw-yz)(xw+yz)=x^2(w^2+z^2)-(x^2+y^2)z^2=p(x^2-z^2)
$$

is divisible by $p$, so $p$ divides $xw-yz$ or $xw+yz$ ({prf:ref}`thm-euclid-lemma`). In the first case $xw=yz$, because $|xw-yz|<p$. So
$x\mid z$ and $z\mid x$ by {prf:ref}`prop-coprime-divisibility`(2), hence $x=z$ and $y=w$. In the second case $xw+yz=p$, because
$0<xw+yz<2p$. By {prf:ref}`lem-square-sum-identities`(1)

$$
p^2=(w^2+z^2)(x^2+y^2)=(xw+yz)^2+(xz-yw)^2,
$$

where we have replaced $z$ by $-z$. So $xz=yw$, and as before $x=w$ and $y=z$.
:::

:::{prf:theorem} Sums of two squares
:label: thm-sums-two-squares

A positive integer $n$ is a sum of two squares if and only if $v_q(n)$ is even for every prime number $q\equiv3\pmod4$.
:::

:::{prf:proof}
Let all these valuations be even. Then $n=m^2p_1\cdots p_r$ with an integer $m\geq1$ and prime numbers $p_i$ that are $2$ or congruent to
$1$ modulo $4$. By {prf:ref}`thm-fermat-two-squares` and {prf:ref}`lem-square-sum-identities`(1) the product $p_1\cdots p_r$ is a sum
$x^2+y^2$. So $n=(mx)^2+(my)^2$.

For the converse we use induction on $n$. Let $n=x^2+y^2$, and let $q\equiv3\pmod4$ be a prime number. We may assume that $q\mid n$. If
$q\nmid y$, there is an integer $z$ with $yz\equiv1\pmod q$ ({prf:ref}`prop-units-modulo-n`(1)), and
$(xz)^2\equiv-(yz)^2\equiv-1\pmod q$. This contradicts {prf:ref}`prop-legendre-symbol-properties`(4). So $q\mid y$, and then
$q\mid x^2$ and $q\mid x$ ({prf:ref}`thm-euclid-lemma`). Hence $\frac n{q^2}=\bigl(\frac xq\bigr)^2+\bigl(\frac yq\bigr)^2$. By the
induction hypothesis $v_q\bigl(\frac n{q^2}\bigr)$ is even, and $v_q(n)=v_q\bigl(\frac n{q^2}\bigr)+2$ by
{prf:ref}`prop-valuation-rules`(1).
:::

:::{prf:lemma} Sums of two squares modulo a prime number
:label: lem-two-squares-modulo-prime

Let $p$ be a prime number and let $a$ be an integer. There are integers $x$ and $y$ with $0\leq x,y\leq\frac p2$ and
$x^2+y^2\equiv a\pmod p$.
:::

:::{prf:proof}
For $p=2$ we take $y=0$ and $x\in\{0,1\}$ with $x\equiv a\pmod2$. Let $p$ be odd. If $x$ and $x'$ are integers with
$0\leq x,x'\leq\frac{p-1}2$ and $x^2\equiv x'^2\pmod p$, then $p$ divides $x-x'$ or $x+x'$ ({prf:ref}`thm-euclid-lemma`), and since
$0\leq x+x'<p$ and $|x-x'|<p$, we get $x=x'$. So the integers $x^2$ with $0\leq x\leq\frac{p-1}2$ belong to $\frac{p+1}2$ different residue
classes modulo $p$, and so do the integers $a-y^2$ with $0\leq y\leq\frac{p-1}2$. There are only $p$ classes, so there are $x$ and $y$ with
$x^2\equiv a-y^2\pmod p$.
:::

:::{prf:theorem} Lagrange's four-square theorem
:label: thm-lagrange-four-squares

Every nonnegative integer is a sum of four squares.
:::

:::{prf:proof}
The integers $0$, $1$, and $2=1^2+1^2+0^2+0^2$ are sums of four squares. By {prf:ref}`lem-square-sum-identities`(2) and
{prf:ref}`thm-fundamental-theorem-arithmetic` it suffices to prove the claim for an odd prime number $p$. By
{prf:ref}`lem-two-squares-modulo-prime` with $a=-1$ there are integers $u$ and $v$ such that $u^2+v^2+1$ is divisible by $p$ and
$0\leq u,v<\frac p2$. So $0<u^2+v^2+1^2+0^2<\frac{p^2}2+1<p^2$. Hence there is an integer $m$ with $1\leq m<p$ such that $mp$ is a sum of
four squares. Let $m$ be the smallest one, and let $mp=a^2+b^2+c^2+d^2$. We show that $m=1$.

Suppose that $m$ is even. Then an even number of the integers $a$, $b$, $c$, and $d$ are odd. So after a permutation $a+b$ and $c+d$ are
even, and

$$
\frac m2\,p=\Bigl(\frac{a+b}2\Bigr)^2+\Bigl(\frac{a-b}2\Bigr)^2+\Bigl(\frac{c+d}2\Bigr)^2+\Bigl(\frac{c-d}2\Bigr)^2,
$$

which contradicts the choice of $m$.

Suppose that $m$ is odd and $m\geq3$. There are integers $w$, $x$, $y$, and $z$ that are congruent modulo $m$ to $a$, $b$, $c$, and $d$ and
have absolute values smaller than $\frac m2$. Then $w^2+x^2+y^2+z^2$ is divisible by $m$ and smaller than $m^2$, so it is $mr$ with
$0\leq r<m$. If $r=0$, then $w=x=y=z=0$, so $m^2$ divides $a^2+b^2+c^2+d^2=mp$. Then $m$ divides $p$, which is impossible because $1<m<p$.
So $r\geq1$. We multiply the two sums by {prf:ref}`lem-square-sum-identities`(2). The four terms in brackets are divisible by $m$, because
modulo $m$

$$
\begin{aligned}
aw+bx+cy+dz&\equiv a^2+b^2+c^2+d^2\equiv0,\\
ax-bw-cz+dy&\equiv ab-ba-cd+dc=0,\\
ay+bz-cw-dx&\equiv ac+bd-ca-db=0,\\
az-by+cx-dw&\equiv ad-bc+cb-da=0.
\end{aligned}
$$

So $mp\cdot mr$ is $m^2$ times a sum of four squares, and $rp$ is a sum of four squares. This contradicts the choice of $m$.
:::

:::{prf:proposition} Integers that are not sums of three squares
:label: prop-not-three-squares

Let $k$ and $j$ be nonnegative integers. Then $4^k(8j+7)$ is not a sum of three squares. So the number four in
{prf:ref}`thm-lagrange-four-squares` cannot be replaced by three.
:::

:::{prf:proof}
We use induction on $k$. A square is congruent to $0$, $1$, or $4$ modulo $8$. The sums of three of these numbers are $0,1,2,3,4,5,6,8,9$,
and $12$, and none of them is congruent to $7$ modulo $8$. This is the case $k=0$. Let $k\geq1$, and suppose that $4^k(8j+7)=x^2+y^2+z^2$.
The squares modulo $4$ are $0$ and $1$, so $x$, $y$, and $z$ are even. We divide by $4$ and obtain a contradiction to the induction
hypothesis.
:::

% history

Diophantus uses an instance of {prf:ref}`lem-square-sum-identities`(1). Leonardo Pisano proved the
identity in 1225, and Bachet stated and proved it (Chapter VI, pp. 225–227 of
{cite}`Dickson1920`). Before Fermat, Girard determined which integers are sums of two squares, in
terms of the prime numbers of the form $4n+1$. Fermat said that he could prove by descent that
these prime numbers are sums of two squares. He also said that he had proved that an integer is
not a sum of two squares if its quotient by its largest square divisor has a prime divisor of the
form $4n-1$. The first published proof for the prime numbers is due to Euler (Chapter VI, pp.
227–231 of {cite}`Dickson1920`; pp. 210–212 of {cite}`Euler1849`). Gauss derived
{prf:ref}`thm-fermat-two-squares`, with the uniqueness, and the criterion of
{prf:ref}`prop-primitive-two-squares` from the theory of quadratic forms (Art. 182 of
{cite}`Gauss1801`). The proof of {prf:ref}`prop-primitive-two-squares` given here extends the
proof with Thue's lemma that Shoup gives for prime numbers (Theorem 2.34 of {cite}`Shoup2008`).
Stein's book uses continued fractions in place of Thue's lemma (Section 5.7 of {cite}`Stein2017`).

Lagrange says that Bachet verified the four-square theorem for the numbers up to $325$ and had no
proof of it. According to Lagrange, Euler showed that a product of sums of four squares is a sum
of four squares, so that it suffices to consider prime numbers, and that every prime number
divides a sum of two or three squares that are not all divisible by it, but he did not succeed in
completing the proof. Lagrange's memoir, which appeared in 1772, contains the first published proof (pp. 189–201 of
{cite}`Lagrange1772Quatre`; Preface, p. x of {cite}`Dickson1920`). Euler published a simpler proof
in the next year, and the proof of {prf:ref}`thm-lagrange-four-squares` given here is in the main
his: he reduces the four numbers modulo the cofactor of the divisor, treats separately the case
that all four are odd, and descends with the identity of {prf:ref}`lem-square-sum-identities`(2)
(pp. 543–544 of {cite}`Euler1849`; Chapter VIII, p. 281 of {cite}`Dickson1920`).

Lagrange proves {prf:ref}`lem-two-squares-modulo-prime`, for $a$ not divisible by $p$, in another
way (pp. 198–200 of {cite}`Lagrange1772Quatre`). Euler proves it for $a=-1$. He also gives an
argument for all $a$ that are not divisible by $p$, in which he does not consider the case that
one of the two squares is divisible by $p$ (Theorems 5 and 6, pp. 544–548 of {cite}`Euler1849`).
The counting of residue classes, by which the lemma is proved here, is reported by Dickson for
Cauchy, in 1813, and for Minding, in 1832 (Chapter VIII, pp. 285–286 of {cite}`Dickson1920`).

Girard remarked that some numbers, such as $7$, $15$, $23$, and $28$, are not sums of three
squares (Chapter VIII, p. 276 of {cite}`Dickson1920`). According to Dickson, Diophantus stated in
effect that no number of the form $8j+7$ is a sum of three squares, and Fermat gave in effect the
criterion that a number is a sum of three squares if and only if it is not of the form $4^k(8j+7)$
(Preface, p. ix of {cite}`Dickson1920`).

% formalisation-note

The results on sums of two squares are formalised in `Mathlib/NumberTheory/SumTwoSquares.lean` by Chris Hughes and Michael Stoll. The
theorem on prime numbers is derived there from the factorisation in the ring of the Gaussian integers. Another proof of it, by involutions
of a finite set, is in the file `Archive/ZagierTwoSquares.lean` of the repository of Mathlib, by Jeremy Tan and Thomas Browning. The
four-square theorem is formalised in `Mathlib/NumberTheory/SumFourSquares.lean` by Chris Hughes, with the proof that is given here.
{prf:ref}`lem-thue` was not found in Mathlib, but it is formalised in Tau Ceti by the Tau Ceti contributors, in
`TauCeti/Data/ZMod/Thue.lean`. Three results were not found in either library: that the two integers in
{prf:ref}`prop-primitive-two-squares` can be chosen coprime, the uniqueness in {prf:ref}`thm-fermat-two-squares`, and
{prf:ref}`prop-not-three-squares`.
