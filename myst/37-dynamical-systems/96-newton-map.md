(sec-newton-map)=
# Newton's map of a polynomial

Newton's map of a polynomial $P$ sends a point $x$ to $x-P(x)/P'(x)$, and its iterates turn an approximate root of $P$ into better ones. The
roots of $P$ are fixed points of the map, and near a root at which $P'$ does not vanish each step squares the error, up to a bounded factor.
For $P=X^2-a$ with a real number $a>0$ the map is $x\mapsto\frac12(x+\frac ax)$. With $a=2$ and the starting point $1$ one obtains
$\frac32$, $\frac{17}{12}$, and $\frac{577}{408}$, which differs from $\sqrt2$ by less than $3\cdot10^{-6}$. The map makes sense over every
commutative ring, at the points where $P'(x)$ is invertible. For the polynomial $X^2-X$ over $\mathbb{Z}/100\mathbb{Z}$ it sends $5$ to
$25$, and $25$ is a root, since $25^2\equiv25$ modulo $100$.

This page contains, as its main results for commutative rings, the theorem that each step of Newton's map squares the error
({prf:ref}`thm-newton-map-squares-errors`); the theorem that a point $x$ differs from exactly one root of $P$ by a nilpotent element if
$P(x)$ is nilpotent and $P'(x)$ is invertible ({prf:ref}`thm-roots-from-nilpotent-values`), with its consequences for the lifting of simple
roots along ideals of nilpotent elements ({prf:ref}`cor-lifting-of-simple-roots`), for idempotents ({prf:ref}`cor-lifting-of-idempotents`),
and for the splitting of an element of an algebra over a field, if it is a root of a non-zero polynomial with separable irreducible factors,
into a root of a separable polynomial and a nilpotent element ({prf:ref}`cor-separable-and-nilpotent-parts`); and the convergence of the
iterates of $x$ to a root in a ring that is complete for the powers of an ideal, if $P(x)$ belongs to the ideal and $P'(x)$ is invertible
modulo it ({prf:ref}`thm-newton-iteration-in-complete-rings`). Its main results for fields are the convergence near a simple root for an
absolute value ({prf:ref}`thm-newton-convergence-near-a-simple-root`); the convergence to the greatest real root for real polynomials with
positive leading coefficient that are convex beyond this root ({prf:ref}`thm-newton-iteration-for-convex-polynomials`); and the description
of Newton's map for a quadratic polynomial with two different roots ({prf:ref}`thm-newton-map-of-quadratic-polynomials`).

It also contains the expansion of a polynomial at a point up to terms of second order ({prf:ref}`lem-expansion-of-polynomials`); the
definition of Newton's map ({prf:ref}`def-newton-map`), its fixed points ({prf:ref}`prop-fixed-points-of-newton-maps`), and its behaviour
under homomorphisms and changes of the variable ({prf:ref}`prop-transformations-of-newton-maps`); a theorem on the convergence of the
iterates of a continuous map of an interval that moves no point down ({prf:ref}`thm-monotone-iteration`); and examples
({prf:ref}`ex-newton-maps`).

**Conventions.** Rings have an identity element $1$, homomorphisms of rings preserve it, and $A$ is a commutative ring unless otherwise
stated. A *unit* is an invertible element. In a field the units are the elements different from $0$, so that there the condition that
$P'(x)$ is a unit means that $P'(x)\neq0$. The derivative of $P=\sum_ic_iX^i\in A[X]$ is $P'=\sum_{i\geq1}ic_iX^{i-1}$. If
$\varphi\colon A\to B$ is a homomorphism of commutative rings, then $P^\varphi\in B[X]$ is the polynomial with the coefficients
$\varphi(c_i)$. If $B$ is an associative $A$-algebra with an identity element, then polynomials over $A$ are also evaluated at the elements
of $B$. The Jacobson radical of $A$ is $\mathrm{rad}(A)$ ({prf:ref}`def-jacobson-radical`). If $u$ is a unit of $A$ and
$y\in\mathrm{rad}(A)$, then $u+y$ is a unit, by {prf:ref}`lem-jacobson-radical`. The nilpotent elements of $A$ form an ideal
({prf:ref}`thm-radical-intersection-of-primes`), which is contained in $\mathrm{rad}(A)$ by {prf:ref}`cor-jacobson-radical`, because $1+y$
has the inverse $\sum_{i<k}(-y)^i$ if $y^k=0$. The iterates of a map $f$ are denoted by $f^n$, and $\mathbb{N}=\{0,1,2,\dots\}$.

(sec-nwt-definition)=
## Definition and first properties

The estimates for Newton's map rest on the following expansion. It holds over every commutative ring, because no division occurs in it.

:::{prf:lemma} Expansion of a polynomial at a point
:label: lem-expansion-of-polynomials

Let $P\in A[X]$ and $a,h\in A$. Then there is an element $t\in A$ with

$$
P(a+h)=P(a)+P'(a)h+th^2.
$$

In particular $h$ divides $P(a+h)-P(a)$.
:::

:::{prf:proof}
Both sides are additive in $P$, and so it suffices to consider $P=cX^k$ with $c\in A$ and $k\in\mathbb{N}$. For $k=0$ let $t=0$. For
$k\geq1$ the binomial formula gives $(a+h)^k=a^k+ka^{k-1}h+h^2s$ with $s=\sum_{i=2}^k\binom kia^{k-i}h^{i-2}$, and $t=cs$ is as required.
:::

:::{prf:definition} Newton's map
:label: def-newton-map

Let $P\in A[X]$. *Newton's map* of $P$ is the map $N_P\colon A\to A$ with

$$
N_P(x)=\begin{cases}
x-P'(x)^{-1}P(x)&\text{if $P'(x)$ is a unit of $A$,}\\
x&\text{otherwise.}
\end{cases}
$$

The sequence of the points $N_P^n(x)$ with $n\in\mathbb{N}$ is *Newton's iteration* with the starting point $x$.
:::

The second case of the definition makes $N_P$ a map of the whole ring into itself. Over a field it is also usual to regard $N_P$ as a
rational function, with the value $\infty$ at a point where $P'$ vanishes and $P$ does not (compare {prf:ref}`ex-homogeneous-lifts`(3)).

:::{prf:proposition} Fixed points of Newton's map
:label: prop-fixed-points-of-newton-maps

Let $P\in A[X]$ and $x\in A$.

1. If $P(x)=0$, then $x$ is a fixed point of $N_P$.
1. If $P'(x)$ is a unit, then $x$ is a fixed point of $N_P$ if and only if $P(x)=0$.
:::

:::{prf:proof}
In both cases of the definition, $N_P(x)-x$ is a multiple of $P(x)$, which gives (1). If $P'(x)$ is a unit, then $x-N_P(x)=P'(x)^{-1}P(x)$,
and this is $0$ if and only if $P(x)=0$.
:::

At the points where the value of $P'$ is a unit, Newton's map commutes with reduction modulo an ideal. It does not change if the polynomial
is multiplied by a unit, and an affine change of the variable conjugates it to the map of the transformed polynomial. So it is often enough
to consider polynomials of a special form.

:::{prf:proposition} Homomorphisms and changes of the variable
:label: prop-transformations-of-newton-maps

Let $P\in A[X]$.

1. Let $\varphi\colon A\to B$ be a homomorphism of commutative rings. If $x\in A$ and $P'(x)$ is a unit of $A$, then
   $\varphi(N_P(x))=N_{P^\varphi}(\varphi(x))$.
1. If $c$ is a unit of $A$, then $N_{cP}=N_P$.
1. Let $u$ be a unit of $A$, $v\in A$, $\sigma(x)=ux+v$ for $x\in A$, and $Q=P(uX+v)$. Then $\sigma\circ N_Q=N_P\circ\sigma$. So the
   bijection $\sigma$ of $A$ semiconjugates $N_Q$ to $N_P$.
:::

:::{prf:proof}
(1) The element $(P^\varphi)'(\varphi(x))=\varphi(P'(x))$ is a unit of $B$ with the inverse $\varphi(P'(x)^{-1})$, and
$P^\varphi(\varphi(x))=\varphi(P(x))$.

(2) We have $(cP)'=cP'$. So $(cP)'(x)$ is a unit if and only if $P'(x)$ is a unit, and then $(cP')(x)^{-1}cP(x)=P'(x)^{-1}P(x)$.

(3) We have $Q(x)=P(\sigma(x))$ and $Q'(x)=uP'(\sigma(x))$. So $Q'(x)$ is a unit if and only if $P'(\sigma(x))$ is a unit. In this case

$$
\sigma(N_Q(x))=\sigma(x)-u\cdot u^{-1}P'(\sigma(x))^{-1}P(\sigma(x))=N_P(\sigma(x)).
$$

In the other case both sides are $\sigma(x)$.
:::

In (1) it is not enough that $\varphi(P'(x))$ is a unit. For the inclusion of $\mathbb{Z}$ in $\mathbb{Q}$ and $P=X^2-2$ the integer $1$ is
fixed by $N_P$ on $\mathbb{Z}$, because $P'(1)=2$ is not a unit of $\mathbb{Z}$, but on $\mathbb{Q}$ it is sent to $\frac32$.

:::{prf:theorem} Newton's map squares the error
:label: thm-newton-map-squares-errors

Let $P\in A[X]$, and let $x\in A$ be such that $P'(x)$ is a unit.

1. $P(x)^2$ divides $P(N_P(x))$. If $r\in A$ is a root of $P$, then $(x-r)^2$ divides $N_P(x)-r$.
1. If $P(x)\in\mathrm{rad}(A)$, then for every $n\in\mathbb{N}$ the element $P'(N_P^n(x))$ is a unit, $P(x)$ divides $x-N_P^n(x)$, and
   $P(x)^{2^n}$ divides $P(N_P^n(x))$.
:::

:::{prf:proof}
(1) Let $h=N_P(x)-x=-P'(x)^{-1}P(x)$. By {prf:ref}`lem-expansion-of-polynomials` there is $t\in A$ with

$$
P(N_P(x))=P(x)+P'(x)h+th^2=th^2,
$$

and $h^2$ is a multiple of $P(x)^2$. Let $P(r)=0$. By the same lemma there is $s\in A$ with $0=P(r)=P(x)+P'(x)(r-x)+s(r-x)^2$. We multiply
by $P'(x)^{-1}$ and obtain $N_P(x)-r=P'(x)^{-1}s(x-r)^2$.

(2) We use induction on $n$. For $n=0$ the claims are clear. Let them hold for $n$, and let $y=N_P^n(x)$. Then $N_P(y)-y=-P'(y)^{-1}P(y)$ is
a multiple of $P(y)$, and hence of $P(x)$. So $P(x)$ divides $x-N_P(y)$. Therefore $N_P(y)-x\in\mathrm{rad}(A)$, and by
{prf:ref}`lem-expansion-of-polynomials`, applied to $P'$, we have $P'(N_P(y))-P'(x)\in\mathrm{rad}(A)$. Hence $P'(N_P(y))$ is a unit. By (1)
the element $P(y)^2$ divides $P(N_P(y))$, and so does $(P(x)^{2^n})^2=P(x)^{2^{n+1}}$.
:::

Over a field the Jacobson radical is $0$, and (2) says nothing new there. For the real and the complex numbers it is (1) that gives the
convergence near a simple root ({prf:ref}`thm-newton-convergence-near-a-simple-root`). The statement (2) applies to nilpotent values and, if
the ring is complete for the powers of an ideal $I$, to values in $I$.

In (2) the condition on $P(x)$ cannot be omitted. For $A=\mathbb{Z}$, $P=X^2+X+2$, and $x=0$ we have $P(0)=2$ and $P'(0)=1$. So $N_P(0)=-2$
and $P(-2)=4$. But $P'(-2)=-3$ is not a unit, $-2$ is a fixed point of $N_P$, and $P(N_P^2(0))=4$ is not divisible by $2^4$.

(sec-nwt-nilpotent-values)=
## Nilpotent values

If $P(x)$ is nilpotent, then Newton's iteration reaches a root after finitely many steps.

:::{prf:theorem} Roots from nilpotent values
:label: thm-roots-from-nilpotent-values

Let $P\in A[X]$, and let $x\in A$ be such that $P(x)$ is nilpotent and $P'(x)$ is a unit. Then there is exactly one $r\in A$ such that
$P(r)=0$ and $x-r$ is nilpotent.
:::

:::{prf:proof}
Nilpotent elements belong to $\mathrm{rad}(A)$. Let $n\in\mathbb{N}$ be such that $P(x)^{2^n}=0$, and let $r=N_P^n(x)$. By
{prf:ref}`thm-newton-map-squares-errors`(2) we have $P(r)=0$, and $x-r$ is a multiple of $P(x)$, hence nilpotent.

Let $r_1$ and $r_2$ be two elements with the required properties. Then $h=r_2-r_1=(x-r_1)-(x-r_2)$ is nilpotent, and by
{prf:ref}`lem-expansion-of-polynomials` there is $t\in A$ with

$$
0=P(r_2)-P(r_1)=h\,(P'(r_1)+th).
$$

By the same lemma $P'(r_1)-P'(x)$ is a multiple of $r_1-x$. So the second factor is the sum of the unit $P'(x)$ and a nilpotent element, and
it is a unit. Hence $h=0$.
:::

The proof shows that $r=N_P^n(x)$ as soon as $P(x)^{2^n}=0$, and that $x-r$ is a multiple of $P(x)$. The condition that $P'(x)$ is a unit
cannot be omitted, neither for the existence nor for the uniqueness ({prf:ref}`ex-newton-maps`(1)).

:::{prf:corollary} Lifting of simple roots
:label: cor-lifting-of-simple-roots

Let $I$ be an ideal of $A$ all of whose elements are nilpotent, let $\pi\colon A\to A/I$ be the quotient map, and let $P\in A[X]$.

1. If $s\in A/I$ is a root of $P^\pi$ and $(P^\pi)'(s)$ is a unit of $A/I$, then there is exactly one root $r$ of $P$ in $A$ with
   $\pi(r)=s$.
1. If there are $U,V\in A[X]$ with $UP+VP'=1$, then $\pi$ maps the set of the roots of $P$ in $A$ bijectively onto the set of the roots of
   $P^\pi$ in $A/I$.
:::

:::{prf:proof}
(1) Let $x\in A$ with $\pi(x)=s$. Then $P(x)\in I$ is nilpotent. There is $w\in A$ with $P'(x)w\in1+I$. The elements of $1+I$ are units, and
so $P'(x)$ is a unit. By {prf:ref}`thm-roots-from-nilpotent-values` and its proof there is a root $r$ of $P$ such that $x-r$ is a multiple
of $P(x)$. Hence $x-r\in I$ and $\pi(r)=s$. If $r'$ is another root with $\pi(r')=s$, then $x-r'\in I$ is nilpotent as well, and $r'=r$ by
the uniqueness in {prf:ref}`thm-roots-from-nilpotent-values`.

(2) If $s$ is a root of $P^\pi$, then $V^\pi(s)\,(P^\pi)'(s)=1$. So the claim follows from (1), because $\pi$ maps roots of $P$ to roots of
$P^\pi$.
:::

By {prf:ref}`prop-separable-polynomials`(1) the condition in (2) holds if $A$ contains a field $K$ and $P$ is a separable polynomial over
$K$.

:::{prf:corollary} Lifting of idempotents
:label: cor-lifting-of-idempotents

Let $I$ be an ideal of $A$ all of whose elements are nilpotent. Then the quotient map $A\to A/I$ maps the set of the elements $e\in A$ with
$e^2=e$ bijectively onto the set of the elements $s\in A/I$ with $s^2=s$.
:::

:::{prf:proof}
For $P=X^2-X$ we have $P'=2X-1$ and $(2X-1)P'-4P=1$. So {prf:ref}`cor-lifting-of-simple-roots`(2) applies.
:::

If $q=x^2-x$ is nilpotent, then $2x-1$ is a unit, because its square is $1+4q$, and the idempotent that belongs to $x$ is found by iteration
of $N_P(x)=x-(2x-1)^{-1}(x^2-x)=x^2(2x-1)^{-1}$. One can avoid the inverse and iterate $x\mapsto x-(2x-1)(x^2-x)=3x^2-2x^3$ instead. For
$y=x-(2x-1)q$ we have $y^2-y=q-(2x-1)^2q+(2x-1)^2q^2=(4q-3)q^2$, so that this map squares the error as well.

Idempotents can be lifted also in rings that are not commutative ({prf:ref}`lem-lifting-of-idempotents`), but there the lift need not be
unique: if $I$ consists of the matrices $\begin{pmatrix}0&b\\0&0\end{pmatrix}$ in the ring of the upper triangular $2\times2$ matrices over
a field, then all matrices $\begin{pmatrix}1&b\\0&0\end{pmatrix}$ are idempotent, and they are congruent modulo $I$.

The next corollary applies the theorem to a commutative subalgebra of an algebra that need not be commutative, for example to the algebra
that is generated by a matrix.

:::{prf:corollary} Separable and nilpotent parts
:label: cor-separable-and-nilpotent-parts

Let $K$ be a field, let $B$ be an associative $K$-algebra with an identity element, and let $u\in B$ be a root of a non-zero polynomial
$F\in K[X]$ whose irreducible factors are all separable. Let $P$ be the product of the different monic irreducible factors of $F$. Then
there is exactly one element $s\in B$ such that

$$
su=us,\qquad P(s)=0,\qquad\text{and $u-s$ is nilpotent.}
$$

This element belongs to the subalgebra $K[u]$ of $B$ that is generated by $u$.
:::

:::{prf:proof}
We show first that $P$ is separable. Different monic irreducible factors $f_1,f_2$ of $F$ are coprime in $K[X]$, so that $1=af_1+bf_2$ with
$a,b\in K[X]$, and they have no common root in any extension of $K$. Each of them has no multiple root in any extension. So $P$ has no
multiple root in any extension. By {prf:ref}`prop-separable-polynomials`(1) there are $U,V\in K[X]$ with $UP+VP'=1$. If $k$ is the greatest
exponent in the factorisation of $F$, then $F$ divides $P^k$, and $P(u)^k=0$.

The ring $K[u]$ is commutative. In this ring $P(u)$ is nilpotent, and $V(u)P'(u)=1-U(u)P(u)$ is a unit, and so $P'(u)$ is a unit. By
{prf:ref}`thm-roots-from-nilpotent-values` there is $s\in K[u]$ such that $P(s)=0$ and $u-s$ is nilpotent, and $su=us$. Let $s'\in B$ be
another element with the three properties. Then $u$ and $s'$ generate a commutative subalgebra of $B$. It contains $s$, $s'$, and
$P'(u)^{-1}$, and the uniqueness in {prf:ref}`thm-roots-from-nilpotent-values`, applied to this ring and to $x=u$, shows that $s'=s$.
:::

If $F$ is constant, then $1=0$ in $B$, and the statement is trivial. Let $B$ be the algebra of the endomorphisms of a finite-dimensional
vector space over a perfect field. Then every element $u$ of $B$ satisfies the condition, $s$ is semisimple, because $P$ has no multiple
irreducible factor, and $u=s+(u-s)$ is the Jordan–Chevalley decomposition (compare {prf:ref}`thm-jordan-chevalley-decomposition`). Newton's
iteration for $P$ with the starting point $u$ computes the semisimple part $s$ without the eigenvalues of $u$.

The condition that $s$ commutes with $u$ cannot be omitted. In the ring of the $2\times2$ matrices over $K$ let
$u=\begin{pmatrix}1&0\\0&0\end{pmatrix}$ and $F=P=X^2-X$, so that $s=u$. The matrix $s'=\begin{pmatrix}1&1\\0&0\end{pmatrix}$ satisfies
$P(s')=0$ as well, and $u-s'$ is nilpotent.

(sec-nwt-complete-rings)=
## Complete rings

If the values of $P$ at the iterates lie in higher and higher powers of an ideal $I$, and the ring is complete for these powers, then the
iterates converge to a root. This root exists by Hensel's lemma ({prf:ref}`thm-adically-complete-hensel`), and the next theorem says how
fast it is approached.

:::{prf:theorem} Newton's iteration in complete rings
:label: thm-newton-iteration-in-complete-rings

Let $I$ be an ideal of $A$ such that $A$ is $I$-adically complete. Let $P\in A[X]$, and let $x\in A$ be such that $P(x)\in I$ and the class
of $P'(x)$ in $A/I$ is a unit. Let $r$ be the unique root of $P$ in $A$ with $x-r\in I$, which exists by
{prf:ref}`thm-adically-complete-hensel`. Then

$$
N_P^n(x)\equiv r\quad\text{modulo }I^{2^n}\qquad\text{for all }n\in\mathbb{N}.
$$
:::

:::{prf:proof}
Let $i\in I$. Since $A$ is $I$-adically complete, there is $s\in A$ with $s\equiv\sum_{k<n}(-i)^k$ modulo $I^n$ for all $n\geq1$. Then
$(1+i)s-1$ belongs to $I^n$ for all $n$, and so $(1+i)s=1$. So all elements of $1+I$ are units, and $I\subseteq\mathrm{rad}(A)$ by
{prf:ref}`cor-jacobson-radical`. There is $w\in A$ with $P'(x)w\in1+I$, and so $P'(x)$ is a unit.

Let $y=N_P^n(x)$. By {prf:ref}`thm-newton-map-squares-errors`(2) we have $P(y)\in I^{2^n}$ and $y-x\in I$. So $h=y-r\in I$. By
{prf:ref}`lem-expansion-of-polynomials` there is $t\in A$ with

$$
P(y)=P(r+h)=h\,(P'(r)+th).
$$

By the same lemma $P'(r)-P'(x)\in I$. So the second factor is a unit, and $h$ is a multiple of $P(y)$. Hence $h\in I^{2^n}$.
:::

For the ring $\mathbb{Z}_p$ of the $p$-adic integers and $I=p\mathbb{Z}_p$ this says that $N_P^n(x)$ agrees with the root in at least the
first $2^n$ $p$-adic digits. For $p=7$, $P=X^2-2$, and $x=3$ the iterates $N_P^n(x)$ with $n=0,1,2$ are congruent to $3$ modulo $7$, to $10$
modulo $7^2$, and to $2166$ modulo $7^4$, and these are the residue classes of the square root of $2$ in $\mathbb{Z}_7$ that is congruent to
$3$. If $P'(x)$ is not invertible modulo $p$, then a better approximation is needed: by {prf:ref}`thm-hensel-lemma` the condition
$|P(x)|<|P'(x)|^2$ for the $p$-adic absolute value is sufficient for a root near $x$.

(sec-nwt-real-complex)=
## Real and complex numbers

For a field with an absolute value, such as $\mathbb{R}$ or $\mathbb{C}$, the iteration converges to a simple root from every starting point
that is near enough. For real polynomials with a condition of convexity it converges also from starting points far away from the root.

:::{prf:theorem} Convergence near a simple root
:label: thm-newton-convergence-near-a-simple-root

Let $K$ be a field with an absolute value $|\cdot|$, let $P\in K[X]$, and let $r\in K$ be a root of $P$ with $P'(r)\neq0$. Then there are
real numbers $C,\delta>0$ such that for all $x\in K$ with $|x-r|<\delta$ and all $n\in\mathbb{N}$

$$
|N_P(x)-r|\leq C\,|x-r|^2\qquad\text{and}\qquad|N_P^n(x)-r|\leq2^{1-2^n}\,|x-r|.
$$

In particular the sequence $(N_P^n(x))_{n\in\mathbb{N}}$ converges to $r$.
:::

:::{prf:proof}
Let $Q=(X-r)P'-P\in K[X]$. Then $Q(r)=0$, and $Q'=(X-r)P''$ vanishes at $r$ as well. We apply {prf:ref}`lem-expansion-of-polynomials` in the
ring $K[X]$ to the polynomial $Q$ and the elements $a=r$ and $h=X-r$. Since the value of $Q$ at $a+h=X$ is $Q$ itself, there is $S\in K[X]$
with $Q=(X-r)^2S$. Hence

$$
N_P(x)-r=\frac{(x-r)P'(x)-P(x)}{P'(x)}=(x-r)^2\,\frac{S(x)}{P'(x)}\qquad\text{if }P'(x)\neq0.
$$

Polynomials define continuous functions on $K$. So there are $C,\delta_0>0$ such that $P'(x)\neq0$ and $|S(x)|\leq C\,|P'(x)|$ for all $x$
with $|x-r|<\delta_0$. Let $\delta$ be the smaller one of $\delta_0$ and $\frac1{2C}$. The first inequality holds for $|x-r|<\delta$.

Let $|x-r|<\delta$, and let $e_n=|N_P^n(x)-r|$. We show by induction that $Ce_n\leq(Ce_0)^{2^n}$. This holds for $n=0$. If it holds for $n$,
then $e_n\leq e_0<\delta$, because $Ce_0<\frac12$. So the first inequality gives $Ce_{n+1}\leq(Ce_n)^2\leq(Ce_0)^{2^{n+1}}$. It follows that
$e_n\leq(Ce_0)^{2^n-1}e_0\leq2^{1-2^n}e_0$ for all $n$.
:::

The condition $P'(r)\neq0$ cannot be omitted. For $P=(X-r)^2$ over a field in which $2\neq0$ we have $N_P(x)-r=\frac12(x-r)$ for all $x$,
and for $K=\mathbb{R}$ the error is only halved in each step.

For real polynomials the order can take the place of an estimate of the error. The reason is a general fact on continuous maps of an
interval: if a map moves no point down, then the iterates of a point increase to a fixed point.

:::{prf:theorem} Iteration of a map that moves no point down
:label: thm-monotone-iteration

Let $Y$ be a Dedekind complete linearly ordered space, let $a\leq b$ be points of $Y$, and let $f\colon[a,b]\to[a,b]$ be a continuous map
with $f(y)\geq y$ for all $y\in[a,b]$. Then for every $x\in[a,b]$ the sequence $(f^n(x))_{n\in\mathbb{N}}$ is increasing, and it converges
to a fixed point of $f$ in $[x,b]$. In particular it converges to $b$ if $f$ has no fixed point $y$ with $x\leq y<b$.
:::

:::{prf:proof}
We have $f^{n+1}(x)=f(f^n(x))\geq f^n(x)$ for all $n$. So the sequence is increasing, and $b$ is an upper bound. By
{prf:ref}`thm-monotone-convergence` it converges to its supremum $c$, and $x\leq c\leq b$. The space $[a,b]$ is a Hausdorff space
({prf:ref}`prop-order-topology-separation`), and $f$ is continuous at $c$. So $f(c)=c$ by {prf:ref}`prop-fixed-points`(5). If there is no
fixed point $y$ with $x\leq y<b$, then $c=b$.
:::

By symmetry a continuous map $f\colon[a,b]\to[a,b]$ with $f(y)\leq y$ for all $y$ has decreasing sequences $(f^n(x))_n$, which converge to
fixed points in $[a,x]$. The continuity cannot be omitted: the map $f$ of $[0,1]$ with $f(y)=\frac{1+2y}4$ for $y<\frac12$ and $f(y)=1$ for
$y\geq\frac12$ has the only fixed point $1$, but the sequence $(f^n(0))_n$ converges to $\frac12$. The condition that $Y$ is Dedekind
complete cannot be omitted either. In the interval of the rational numbers $y$ with $1\leq y\leq2$ let $f(y)=\frac{2y+2}{y+2}$ for $y^2<2$
and $f(y)=y$ for $y^2>2$. This map is continuous, because no rational number has the square $2$, and it moves no point down, but the
sequence $(f^n(1))_n$ increases to $\sqrt2$ and has no limit in the interval.

:::{prf:theorem} Newton's iteration for convex polynomials
:label: thm-newton-iteration-for-convex-polynomials

Let $P\in\mathbb{R}[X]$ be a polynomial of degree $d\geq1$ with positive leading coefficient that has a real root, and let $\xi$ be its
greatest real root.

1. If $P''(y)\geq0$ for all $y\geq\xi$, then for every $x>\xi$ we have $P'(x)>0$, and the sequence $(N_P^n(x))_{n\in\mathbb{N}}$ is
   decreasing and converges to $\xi$.
1. If $P$ is a product of linear polynomials over $\mathbb{R}$, then the condition in (1) holds, and

   $$
   0\leq N_P^n(x)-\xi\leq\Bigl(1-\frac1d\Bigr)^n(x-\xi)\qquad\text{for all $x\geq\xi$ and $n\in\mathbb{N}$.}
   $$
:::

:::{prf:proof}
(1) The polynomial $P$ has no zero in $(\xi,\infty)$, and it is positive at large numbers. So $P(y)>0$ for all $y>\xi$ by the intermediate
value theorem ({prf:ref}`thm-intermediate-value-order`). By {prf:ref}`thm-convex-derivative`(3) and (1), applied to the interval
$[\xi,\infty)$, we have

$$
0=P(\xi)\geq P(y)+P'(y)(\xi-y)\qquad\text{for all }y>\xi.
$$

Hence $P'(y)(y-\xi)\geq P(y)>0$. So $P'(y)>0$, and $N_P(y)=y-\frac{P(y)}{P'(y)}$ satisfies $\xi\leq N_P(y)<y$. Moreover $N_P(\xi)=\xi$ by
{prf:ref}`prop-fixed-points-of-newton-maps`(1).

Let $x>\xi$. Then $N_P$ maps the interval $[\xi,x]$ into itself and moves no point up, and $\xi$ is its only fixed point there. It is
continuous at every $y>\xi$, and also at $\xi$, because $\xi\leq N_P(y)\leq y$ for $y\geq\xi$. So {prf:ref}`thm-monotone-iteration`, applied
to $\mathbb{R}$ with the opposite order, shows that $(N_P^n(x))_n$ is decreasing and converges to $\xi$.

(2) Let $P=c(X-\xi_1)\cdots(X-\xi_d)$. Then $c>0$, and $\xi_i\leq\xi$ for all $i$. The second derivative of $P$ is $c$ times a sum of
products of $d-2$ of the factors $X-\xi_i$, or it is $0$ if $d=1$. These factors are not negative at $y\geq\xi$, and so $P''(y)\geq0$. For
$y>\xi$ we have

$$
\frac{P'(y)}{P(y)}=\sum_{i=1}^d\frac1{y-\xi_i}\leq\frac d{y-\xi},
$$

and so $N_P(y)-\xi=y-\xi-\frac{P(y)}{P'(y)}\leq(1-\frac1d)(y-\xi)$. This holds for $y=\xi$ as well. The claim follows by induction on $n$,
because $N_P(y)\geq\xi$ for all $y\geq\xi$.
:::

By {prf:ref}`prop-transformations-of-newton-maps`(2) and (3), with $u=-1$ and $v=0$, there is a corresponding statement for the least real
root $\eta$ of a polynomial $P$. If the one of the polynomials $P(-X)$ and $-P(-X)$ that has a positive leading coefficient satisfies the
condition in (1), then the sequence $(N_P^n(x))_n$ is increasing and converges to $\eta$ for every $x<\eta$.

For $P=(X-\xi)^d$ we have $N_P(x)-\xi=(1-\frac1d)(x-\xi)$ for all $x$. So the factor in (2) cannot be improved in general. If $\xi$ is a
simple root, then the convergence becomes much faster near $\xi$ ({prf:ref}`thm-newton-convergence-near-a-simple-root`). The condition on
$P''$ in (1) cannot be omitted: for $P=X^3-2X+2$ the greatest real root is negative, and Newton's iteration with the starting point $0$
alternates between $0$ and $1$ ({prf:ref}`ex-newton-maps`(4)).

(sec-nwt-quadratic)=
## Quadratic polynomials

For a quadratic polynomial with two different roots in a field, Newton's map is the squaring map in a suitable coordinate. By
{prf:ref}`prop-transformations-of-newton-maps`(2) one may assume that the leading coefficient is $1$.

:::{prf:theorem} Newton's map of a quadratic polynomial
:label: thm-newton-map-of-quadratic-polynomials

Let $K$ be a field, let $a,b\in K$ be different, let $P=(X-a)(X-b)$, and let $w(x)=\frac{x-a}{x-b}$ for $x\in K$ with $x\neq b$. The map $w$
is a bijection from $K\setminus\{b\}$ onto $K\setminus\{1\}$.

1. Let $x\in K$ with $x\neq b$. If $2x\neq a+b$, then $N_P(x)\neq b$ and $w(N_P(x))=w(x)^2$. If $2x=a+b$, then $N_P(x)=x$ and $w(x)=-1$.
1. A point $x\in K$ with $x\neq a$ and $x\neq b$ is a preperiodic point of $N_P$ if and only if $w(x)$ is a root of unity.
1. Let $|\cdot|$ be an absolute value of $K$, and let $x\in K$. If $|x-a|<|x-b|$, then the sequence $(N_P^n(x))_{n\in\mathbb{N}}$ converges
   to $a$. If $|x-a|>|x-b|$, then it converges to $b$.
:::

:::{prf:proof}
If $w\in K\setminus\{1\}$, then $w=\frac{x-a}{x-b}$ if and only if $x(1-w)=a-bw$. So $w\mapsto\frac{a-bw}{1-w}$ is the inverse map.

(1) We have $P'(x)=2x-a-b=(x-a)+(x-b)$. If this is not $0$, then

$$
N_P(x)-a=(x-a)\Bigl(1-\frac{x-b}{2x-a-b}\Bigr)=\frac{(x-a)^2}{2x-a-b},\qquad N_P(x)-b=\frac{(x-b)^2}{2x-a-b}.
$$

The second number is not $0$, and the quotient of the two is $w(x)^2$. If $P'(x)=0$, then $N_P(x)=x$ by definition, and $x-a=-(x-b)$.

(2) Suppose first that $2N_P^n(x)\neq a+b$ for all $n\in\mathbb{N}$. Then $w(N_P^n(x))=w(x)^{2^n}$ for all $n$ by (1). Since $w$ is
injective, $N_P^i(x)=N_P^j(x)$ if and only if $w(x)^{2^i}=w(x)^{2^j}$. By {prf:ref}`prop-finite-forward-orbits`(2) the point $x$ is
preperiodic for $N_P$ if and only if $w(x)$ is preperiodic for the map $z\mapsto z^2$ of the group $K\setminus\{0\}$. By
{prf:ref}`thm-preperiodic-points-of-power-maps` this means that $w(x)$ has finite order. Now suppose that $2N_P^n(x)=a+b$ for some $n$, and
let $n$ be the least such number. Then $N_P^n(x)$ is a fixed point of $N_P$, and so $x$ is preperiodic. Moreover $w(x)^{2^n}=w(N_P^n(x))=-1$
by (1), and so $w(x)$ is a root of unity.

(3) By symmetry it suffices to consider the case $|x-a|<|x-b|$. Then $x\neq b$ and $|w(x)|<1$. Since $|-1|=1$, the case $2N_P^n(x)=a+b$ does
not occur, and $w(N_P^n(x))=w(x)^{2^n}$ for all $n$ by (1). This sequence converges to $0$. The map $w\mapsto\frac{a-bw}{1-w}$ is continuous
at $0$, with the value $a$. So $N_P^n(x)$ converges to $a$.
:::

For $K=\mathbb{C}$ this says that Newton's iteration converges to the root that is nearer to the starting point. The points with
$|x-a|=|x-b|$ form the perpendicular bisector of the segment between $a$ and $b$, which $N_P$ maps into itself. The coordinate $w$ maps this
line bijectively onto the unit circle without the point $1$. There $N_P$ becomes the squaring map, that is, the doubling map (compare
{prf:ref}`def-doubling-map`), except that the point $-1$, which corresponds to the midpoint of the segment, is fixed. If $a=b$ and $2\neq0$
in $K$, then $N_P(x)=\frac{x+a}2$ for all $x$. For $P=X^2-c$ with $c>0$ in $\mathbb{R}$ the theorem describes the iteration of
$x\mapsto\frac12(x+\frac cx)$: it converges to $\sqrt c$ from every $x>0$ and to $-\sqrt c$ from every $x<0$ (compare
{prf:ref}`ex-contractions`(1)).

:::{prf:example} Newton's maps
:label: ex-newton-maps

1. Let $A=\mathbb{Z}/4\mathbb{Z}$ and $x=0$. For $P=X^2$ the value $P(0)=0$ is nilpotent, but $P'(0)=0$ is not a unit. The roots $0$ and $2$
   of $P$ both differ from $x$ by a nilpotent element. For $P=X^2-2$ the value $P(0)=2$ is nilpotent, and again $P'(0)=0$. This polynomial
   has no root in $A$, because the squares are $0$ and $1$.
1. Let $A=\mathbb{Z}/100\mathbb{Z}$ and $P=X^2-X$. The elements $5$ and $6$ have the values $P(5)=20$ and $P(6)=30$, whose squares are $0$.
   So one step of Newton's iteration leads to idempotents, by {prf:ref}`thm-newton-map-squares-errors`(2). The inverses of $P'(5)=9$ and
   $P'(6)=11$ are $89$ and $91$, and so $N_P(5)=5-89\cdot20=25$ and $N_P(6)=6-91\cdot30=76$.
1. Let $K$ be a field in which $2\neq0$, let $A=K[\varepsilon]/(\varepsilon^4)$, and $P=X^2-(1+\varepsilon)$. For the starting point $1$ we
   have $P(1)=-\varepsilon$ and $P(1)^4=0$. So the second iterate is a square root of $1+\varepsilon$. The iterates are

   $$
   N_P(1)=1+\frac\varepsilon2,\qquad N_P^2(1)=1+\frac\varepsilon2-\frac{\varepsilon^2}8+\frac{\varepsilon^3}{16}.
   $$

1. For $P=X^3-2X+2$ over $\mathbb{R}$ we have $P'=3X^2-2$, $N_P(0)=0-\frac2{-2}=1$, and $N_P(1)=1-\frac11=0$. So $0$ and $1$ form a periodic
   orbit of length $2$, and Newton's iteration does not converge from there.
:::

% history

Newton explained his method in the tract De analysi per aequationes numero terminorum infinitas, which according to the preface of the
edition of 1711 was sent to Collins in July 1669 (preface of {cite}`Newton1711`). To solve $y^3-2y-5=0$ he starts with $2$, puts $y=2+p$,
neglects the higher powers of $p$ in the resulting equation $p^3+6p^2+10p-1=0$, and treats the new unknown in the same way. So he forms a
new equation for each correction (pp. 8–9 of {cite}`Newton1711`). The earliest printed account of the method (p. 29 of {cite}`Cajori1911`)
is in the algebra of Wallis of 1685, with the same example (Chapter 94, pp. 338–339 of {cite}`Wallis1685`).

Raphson, in 1690, returned to the original equation in each step. He puts $g+x$ for the unknown, where $g$ is the known approximation, omits
the higher powers of $x$, and solves for $x$ (pp. 1–2 of {cite}`Raphson1690`). The divisor that he obtains is the value of the derivative,
found by algebra alone. In his preface he names Newton's method, as reported by Wallis, and says that his own has, as he believes, another
origin, and certainly another process (preface of {cite}`Raphson1690`). For the equation $a^3=b$ he shows that, if $g$ is greater than the
root, then the next approximation is smaller than $g$ and still greater than the root (Proposition I, p. 4 of {cite}`Raphson1690`). His
first example is the square root of $2$ with the starting value $1$ (Problem I, p. 5 of {cite}`Raphson1690`).

Simpson published in 1740 the rule with the derivative, in the language of fluxions, for an equation of any kind with one unknown, and also
for two equations with two unknowns. One of his examples contains the powers $x^x$ and $x^y$. He remarks that each step doubles the number
of correct places if the approximation is near the truth, and that the convergence is slow if the divisor tends to $0$ as well (pp. 81–86 of
{cite}`Simpson1740`). According to Cajori this is the first extension of the method to transcendental equations (p. 32 of
{cite}`Cajori1911`).

Fourier examined the direction of the errors in a book that appeared in 1830. Let $f'$ and $f''$ be positive on an interval from $a$ to $b$,
and let $f(a)<0<f(b)$. Then $b-\frac{f(b)}{f'(b)}$ lies between the root and $b$, and $a-\frac{f(a)}{f'(b)}$ lies between $a$ and the root.
So one obtains bounds from both sides, and one step replaces the distance of the two bounds by its square, up to a factor (Book II, Articles
6–9, pp. 165–171 of {cite}`Fourier1830`). Under these conditions, and for a twice continuously differentiable function, the convergence of
both bounds to the root is proved in Atkinson's textbook of 1989 (Theorem 2.2, pp. 62–63 of {cite}`Atkinson1989`). Fourier calls the rule
Newtonian (pp. 169 and 173 of {cite}`Fourier1830`), and Cajori ascribes it to the influence of his writings that the name Newton's method
was generally adopted (p. 32 of {cite}`Cajori1911`).

Schröder studied in 1870 the iteration of functions of a complex variable near a fixed point. He showed that Newton's iteration converges
near a root, quadratically for a simple root, and with an error that is multiplied by about $1-\frac1p$ in each step for a root of
multiplicity $p\geq2$ (pp. 320–324 of {cite}`Schroeder1870Algorithmen`). In a second paper he settled the polynomial $z^2-1$ over the
complex numbers. He computed the iterates of the function $\frac{2z}{1+z^2}$, which are the reciprocals of the iterates of Newton's map.
They converge to $1$ or to $-1$ according to the sign of the real part of the starting point, unless this is $0$. For the starting points
$i\tan(t\pi)$ on the imaginary axis they take only finitely many values if $t$ is rational, and infinitely many if it is not (§ 7, pp.
318–320 of {cite}`Schroeder1871`). He remarks that this settles every quadratic equation (p. 321 of {cite}`Schroeder1871`).
{prf:ref}`thm-newton-map-of-quadratic-polynomials` contains this description. Cayley posed in 1879 the problem to determine the regions of
the plane from which the iteration leads to each of the roots of a polynomial. He called the quadratic case easy, and found considerable
difficulty in the case of a cubic equation (p. 97 of {cite}`Cayley1879`).

In adically complete rings Newton's iteration gives a proof of Hensel's lemma, whose history is told on [](#sec-henselian-rings). Couty,
Esterle, and Zarouf attribute to Chevalley's book of 1951 on algebraic groups the computation of the semisimple part of a matrix by Newton's
method (pp. 2–3 of {cite}`CoutyEsterleZarouf2011`). This book was not seen. They prove the decomposition for an element of an algebra over a
field that is a root of a polynomial with separable irreducible factors, by an argument that they describe as essentially Chevalley's, and
they compute it with a variant of the iteration, in which the value of a fixed polynomial takes the place of the inverse of $P'$ (p. 3 and
Théorème 1, p. 7 of {cite}`CoutyEsterleZarouf2011`).

% formalisation-note

The formalisation links on this page point to Mathlib and Tau Ceti. Newton's map is in `Mathlib/Dynamics/Newton.lean` (Antoine Chambert-Loir
and Oliver Nash), where the value at a point with non-invertible derivative is fixed as in {prf:ref}`def-newton-map`. The polynomial has
coefficients in a ring $R$ there, and the points belong to an $R$-algebra. This is the same generality, because one can apply the
homomorphism from $R$ to the coefficients. The proof of {prf:ref}`thm-roots-from-nilpotent-values` follows this file.
{prf:ref}`lem-expansion-of-polynomials` is in the directory `Mathlib/Algebra/Polynomial`, in the files `Taylor.lean` (Johan Commelin) and
`Identities.lean` (Chris Hughes, Johannes Hölzl, Kim Morrison, and Jens Wagemaker). Mathlib uses {prf:ref}`thm-roots-from-nilpotent-values`
to prove the decomposition into a semisimple and a nilpotent part for endomorphisms of vector spaces, in
`Mathlib/LinearAlgebra/JordanChevalley.lean` (Oliver Nash). The lifting of idempotents is in `Mathlib/RingTheory/Idempotents.lean` (Andrew
Yang), with an explicit formula in the place of the iteration. The other files are by the Tau Ceti contributors. Hensel's lemma for
Henselian rings, which contains {prf:ref}`cor-lifting-of-simple-roots`(1), is in `TauCeti/RingTheory/Henselian/Basic.lean`.
{prf:ref}`thm-monotone-iteration` is in `TauCeti/Dynamics/FixedPoints/Topology.lean`, in the case that $b$ is the only fixed point. The
variant of the iteration in which the value of a fixed polynomial takes the place of the inverse of $P'(x)$ is in
`TauCeti/Algebra/Polynomial/NewtonLift.lean`, with the estimate of {prf:ref}`thm-newton-iteration-in-complete-rings` for its distance to a
given root. For maps between real normed spaces, `TauCeti/Analysis/NonlinearEquations/AffineCovariant.lean` has a theorem on the quadratic
convergence of Newton's iteration near a zero with invertible derivative. This corresponds to
{prf:ref}`thm-newton-convergence-near-a-simple-root`. The behaviour of Newton's map under changes of the variable and the theorems on convex
and on quadratic polynomials are not in these files.
