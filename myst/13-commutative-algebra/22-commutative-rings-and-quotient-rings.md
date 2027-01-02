(sec-commutative-rings-and-quotient-rings)=
# Commutative rings, ideals, and quotient rings

A commutative ring is a set with an addition and a multiplication that obey the rules of calculation of the integers. A nonzero element
need not have an inverse in it, and a product of two nonzero elements can be zero. An ideal is a set of elements that one can treat as
zero. This leads to the quotient ring, in the same way as the multiples of $n$ lead to the ring $\mathbb{Z}/n\mathbb{Z}$ of the integers
modulo $n$.

The ring $\mathbb{Z}/12\mathbb{Z}$ shows most of what can happen. We write its elements as $0,1,\dots,11$. The elements $1$, $5$, $7$, and
$11$ have an inverse. Each of them is its own inverse, since $25$, $49$, and $121$ leave the remainder $1$ on division by $12$. Every other
nonzero element has the product zero with some nonzero element: $2\cdot6=3\cdot4=8\cdot3=9\cdot4=10\cdot6=0$. The elements with a power equal to zero are $0$
and $6$, as $6^2=36$. The elements with $e^2=e$ are $0$, $1$, $4$, and $9$, and $4+9=1$ and $4\cdot9=0$. There are six ideals. They are the sets
of the multiples of $1$, $2$, $3$, $4$, $6$, and $0$, with $12$, $6$, $4$, $3$, $2$, and $1$ elements, one for every positive divisor of $12$. If we
treat the multiples of $3$ as zero, the three classes $\{0,3,6,9\}$, $\{1,4,7,10\}$, and $\{2,5,8,11\}$ remain, and they form the field
$\mathbb{Z}/3\mathbb{Z}$.

This page contains the following statements.

* {prf:ref}`def-units-zero-divisors-and-fields`: units, zero divisors, nilpotent elements, integral domains, and fields.
* {prf:ref}`prop-units-and-zero-divisors`: rules for these elements, and finite integral domains.
* {prf:ref}`prop-elements-of-integers-modulo-n`: the elements of $\mathbb{Z}/n\mathbb{Z}$.
* {prf:ref}`def-ring-homomorphism-and-ideal`: homomorphisms, subrings, and ideals.
* {prf:ref}`prop-operations-on-ideals`: kernels, operations on ideals, and the ideals of $\mathbb{Z}$.
* {prf:ref}`thm-quotient-ring`: the quotient ring and its universal property.
* {prf:ref}`thm-isomorphism-theorems-for-rings`: the isomorphism theorems for rings.
* {prf:ref}`prop-fields-and-ideals`: fields are the rings with exactly two ideals.
* {prf:ref}`thm-field-of-fractions`: the field of fractions of an integral domain.
* {prf:ref}`thm-characteristic-and-prime-field`: the characteristic, the smallest subfield, and the map $x\mapsto x^p$.
* {prf:ref}`thm-quadratic-extension-of-a-ring`: the ring $R[\sqrt d\,]$.
* {prf:ref}`prop-idempotents-and-products`: idempotent elements and products of two rings.
* {prf:ref}`ex-gaussian-integers-modulo-an-element`: quotients of the ring $\mathbb{Z}[i]$.
* {prf:ref}`ex-dual-numbers-and-functions`: dual numbers and rings of functions.

**Conventions.** On this page every ring is commutative with an identity element $1$. The zero ring, in which $1=0$, is allowed. The
symbols $R$ and $S$ denote rings. The residue class of an integer $a$ modulo $n$ is the element $a+n\mathbb{Z}$ of the ring
$\mathbb{Z}/n\mathbb{Z}$ of {prf:ref}`def-integers-modulo-n`. For an integer $n$ and an element $a$ of a ring, $na$ is the sum of $n$ elements equal
to $a$ if $n\geq0$, and $na=-((-n)a)$ if $n<0$.

(sec-units-and-zero-divisors)=
## Units, zero divisors, and nilpotent elements

:::{prf:definition} Units, zero divisors, and fields
:label: def-units-zero-divisors-and-fields

Let $R$ be a commutative ring and $a\in R$.

1. The element $a$ is *invertible*, or a *unit*, if $ab=1$ for some $b\in R$. The set of the units is denoted by $R^\times$.
1. The element $a$ is a *zero divisor* if $a\neq0$ and $ab=0$ for some $b\neq0$ in $R$.
1. The element $a$ is *nilpotent* if $a^n=0$ for some integer $n\geq1$.
1. The ring $R$ is an *integral domain* if $1\neq0$ and $R$ has no zero divisors. It is a *field* if $1\neq0$ and every nonzero
   element of $R$ is a unit.
:::

If $ab=1$ and $ac=1$, then $b=b(ac)=(ba)c=c$. So a unit $a$ has exactly one *inverse*, which is written $a^{-1}$. The nilpotent
elements are those of {prf:ref}`def-radical-of-an-ideal`.

:::{prf:proposition} Rules for units, zero divisors, and nilpotent elements
:label: prop-units-and-zero-divisors

Let $R$ be a commutative ring.

1. The units of $R$ form a group under multiplication, and no unit is a zero divisor.
1. Let $a\in R$ be neither zero nor a zero divisor. If $ab=ac$ with $b,c\in R$, then $b=c$.
1. If $R$ is finite, then every nonzero element of $R$ is either a unit or a zero divisor. In particular, every finite integral domain is
   a field.
1. If $a$ and $b$ are nilpotent and $c\in R$, then $a+b$ and $ca$ are nilpotent. A nilpotent element is zero or a zero divisor.
1. If $u$ is a unit and $a$ is nilpotent, then $u+a$ is a unit.
:::

:::{prf:proof}
(1) We have $1\cdot1=1$. If $ab=1$ and $cd=1$, then $(ac)(bd)=1$, and $b$ is a unit as well. So the units form a group. If $ab=1$ and $ac=0$,
then $c=(ab)c=b(ac)=0$. So $a$ is not a zero divisor.

(2) We have $a(b-c)=0$, so $b-c=0$.

(3) Let $a\in R$ be neither zero nor a zero divisor. By (2) the map $x\mapsto ax$ from $R$ to $R$ is injective. Since $R$ is finite, it is
surjective, and there is an $x$ with $ax=1$. By (1) a unit is not a zero divisor. The last sentence follows, because an integral
domain has no zero divisors and $1\neq0$ in it.

(4) Let $a^m=0$ and $b^n=0$ with $m,n\geq1$. By the binomial formula $(a+b)^{m+n-1}$ is a sum of multiples of the products
$a^ib^{m+n-1-i}$ with $0\leq i\leq m+n-1$. Either $i\geq m$ or $m+n-1-i\geq n$, so all these products are zero. Moreover $(ca)^m=c^ma^m=0$.
Now let $a\neq0$, and let $m$ be the smallest exponent with $a^m=0$. Then $m\geq2$ and $a\cdot a^{m-1}=0$ with $a^{m-1}\neq0$.

(5) Let $c=-u^{-1}a$. By (4) there is an $n\geq1$ with $c^n=0$. So $(1-c)(1+c+\dots+c^{n-1})=1-c^n=1$, and $1-c$ is a unit. Since
$u+a=u(1-c)$, the element $u+a$ is a unit by (1).
:::

In $\mathbb{Z}$ the number $2$ is neither a unit nor a zero divisor, so (3) fails for infinite rings. By (4) the nilpotent elements form an
ideal in the sense of {prf:ref}`def-ring-homomorphism-and-ideal`. It is the intersection of all prime ideals of $R$, by
{prf:ref}`thm-radical-intersection-of-primes`.

:::{prf:proposition} The elements of $\mathbb{Z}/n\mathbb{Z}$
:label: prop-elements-of-integers-modulo-n

Let $n\geq1$ and $a$ be integers, and let $\overline a=a+n\mathbb{Z}$.

1. If $a$ and $n$ are coprime, then $\overline a$ is a unit of $\mathbb{Z}/n\mathbb{Z}$. Otherwise $\overline a$ is zero or a zero divisor.
1. The element $\overline a$ is nilpotent if and only if every prime number that divides $n$ also divides $a$.
1. If $r$ different prime numbers divide $n$, then the equation $x^2=x$ has exactly $2^r$ solutions in $\mathbb{Z}/n\mathbb{Z}$.
1. The following conditions are equivalent: (a) $n$ is a prime number; (b) $\mathbb{Z}/n\mathbb{Z}$ is a field; (c) $\mathbb{Z}/n\mathbb{Z}$
   is an integral domain.
:::

:::{prf:proof}
(1) The first statement is a part of {prf:ref}`prop-units-modulo-n`(1). Let $d=\gcd(a,n)>1$ and $\overline a\neq0$. Write $n=dm$. Then
$1\leq m<n$, so $\overline m\neq0$, and $am=\frac ad\,n$ is a multiple of $n$. So $\overline a\,\overline m=0$.

(2) Let $n$ divide $a^k$, where $k\geq1$, and let $p$ be a prime number that divides $n$. Then $p$ divides $a^k$, and $p$ divides $a$ by
{prf:ref}`thm-euclid-lemma`. Conversely, suppose that every prime divisor of $n$ divides $a$. Let $m$ be the product of the different prime
divisors of $n$. These are coprime in pairs, so $m$ divides $a$ by {prf:ref}`prop-coprime-divisibility`. If $k\geq1$ is at least
as large as every exponent in the factorisation of $n$ into powers of prime numbers, then $n$ divides $m^k$, and $m^k$ divides $a^k$.

(3) Let $n=p_1^{k_1}\cdots p_r^{k_r}$ with different prime numbers $p_i$ and $k_i\geq1$. By {prf:ref}`thm-chinese-remainder-integers` the ring
$\mathbb{Z}/n\mathbb{Z}$ is isomorphic to the product of the rings $\mathbb{Z}/p_i^{k_i}\mathbb{Z}$. So it is enough to show that the equation has exactly the
solutions $0$ and $1$ modulo a power $p^k$ of a prime number with $k\geq1$. These solutions are different. Let $p^k$ divide $x^2-x=x(x-1)$. One of
the numbers $x$ and $x-1$ is not divisible by $p$, so it is coprime to $p^k$. Then $p^k$ divides the other one by
{prf:ref}`prop-coprime-divisibility`(2).

(4) If $n$ is a prime number, then $\mathbb{Z}/n\mathbb{Z}$ is a field by {prf:ref}`prop-units-modulo-n`(2). A field is an integral domain
by {prf:ref}`prop-units-and-zero-divisors`(1). If $\mathbb{Z}/n\mathbb{Z}$ is an integral domain, then $n\neq1$, because $1\neq0$ in it. If
$n$ were a product $de$ with $1<d<n$ and $1<e<n$, then $\overline d$ and $\overline e$ would be nonzero with the product zero. So $n$ is a
prime number.
:::

(sec-ring-homomorphisms-and-ideals)=
## Homomorphisms and ideals

:::{prf:definition} Homomorphisms, subrings, and ideals
:label: def-ring-homomorphism-and-ideal

Let $R$ and $S$ be commutative rings.

1. A *homomorphism* from $R$ to $S$ is a map $f\colon R\to S$ with $f(1)=1$, $f(a+b)=f(a)+f(b)$, and $f(ab)=f(a)f(b)$ for all
   $a,b\in R$. Its *kernel* is $\ker f=\{a\in R:f(a)=0\}$. A bijective homomorphism is an *isomorphism*.
1. A *subring* of $R$ is a subset that contains $1$ and contains $a-b$ and $ab$ for any two of its elements $a$ and $b$.
1. An *ideal* of $R$ is a subset $I$ that contains $0$ and contains $a+b$ and $ca$ for all $a,b\in I$ and all $c\in R$.
1. Let $E$ be a subset of $R$. The ideal *generated* by $E$ is the set $(E)$ of all sums $c_1e_1+\dots+c_ne_n$ with $n\geq0$,
   $c_j\in R$, and $e_j\in E$; the empty sum is $0$. An ideal $(a)=\{ca:c\in R\}$ with one generator $a$ is a *principal ideal*.
:::

The inverse of an isomorphism is a homomorphism. The set $(E)$ is an ideal, it contains $E$, and every ideal that contains $E$ contains
$(E)$. An ideal contains $-a=(-1)a$ with every element $a$. If it contains a unit $u$, then it contains $c=(cu^{-1})u$ for every $c\in R$, so
it is $R$. So $(a)=R$ if and only if $a$ is a unit.

:::{prf:proposition} Kernels and operations on ideals
:label: prop-operations-on-ideals

Let $I$ and $J$ be ideals of a commutative ring $R$.

1. Let $f\colon R\to S$ be a homomorphism of commutative rings. Then $\ker f$ is an ideal of $R$, and $f$ is injective if and only if
   $\ker f=\{0\}$. The image $f(R)$ is a subring of $S$. If $J'$ is an ideal of $S$, then $f^{-1}(J')$ is an ideal of $R$. If $f$ is surjective,
   then $f(I)$ is an ideal of $S$.
1. The sets $I\cap J$, $I+J=\{a+b:a\in I,\ b\in J\}$, and $IJ=\{a_1b_1+\dots+a_nb_n:n\geq0,\ a_j\in I,\ b_j\in J\}$ are ideals of $R$. The ideal
   $I+J$ is the smallest ideal that contains $I$ and $J$. We have $IJ\subseteq I\cap J$, and $IJ=I\cap J$ if $I+J=R$.
1. Every ideal of $\mathbb{Z}$ is equal to $n\mathbb{Z}$ for exactly one integer $n\geq0$. For positive integers $a$ and $b$ we have
   $a\mathbb{Z}+b\mathbb{Z}=\gcd(a,b)\mathbb{Z}$, $a\mathbb{Z}\cap b\mathbb{Z}=\operatorname{lcm}(a,b)\mathbb{Z}$, and
   $(a\mathbb{Z})(b\mathbb{Z})=ab\mathbb{Z}$.
:::

:::{prf:proof}
(1) We have $f(0)=0$, because $f(0)=f(0)+f(0)$. If $f(a)$ and $f(b)$ are in the ideal $J'$ of $S$ and $c\in R$, then $f(a+b)=f(a)+f(b)$ and
$f(ca)=f(c)f(a)$ are in $J'$. So $f^{-1}(J')$ is an ideal. For $J'=\{0\}$ it is the kernel. Since $f(a)=f(b)$ means that $a-b\in\ker f$, the map
$f$ is injective if and only if $\ker f=\{0\}$. The image contains $f(1)=1$, $f(a)-f(b)=f(a-b)$, and $f(a)f(b)=f(ab)$. If $f$ is surjective and
$s\in S$, then $s=f(c)$ for some $c\in R$, and $sf(a)=f(ca)\in f(I)$ for $a\in I$. Sums of elements of $f(I)$ are in $f(I)$.

(2) It is clear from the definition that the three sets are ideals and that an ideal that contains $I$ and $J$ contains $I+J$. Every
product $a_jb_j$ is in $I$ and in $J$, so $IJ\subseteq I\cap J$. Let $I+J=R$. Then $1=a+b$ with $a\in I$ and $b\in J$. For $c\in I\cap J$ we
obtain $c=ac+cb\in IJ$.

(3) Let $I$ be an ideal of $\mathbb{Z}$ with $I\neq\{0\}$. It contains a positive integer, since it contains $-a$ with $a$. Let $n$ be the
smallest positive integer in $I$. For $a\in I$ write $a=qn+r$ with integers $q$ and $r$ and $0\leq r<n$. Then $r=a-qn\in I$, so $r=0$ by the
choice of $n$. So $I=n\mathbb{Z}$. The number $n$ is determined by $I$, as it is $0$ if $I=\{0\}$ and the smallest positive element of $I$
otherwise. By {prf:ref}`thm-bezout-identity` the number $\gcd(a,b)$ is in $a\mathbb{Z}+b\mathbb{Z}$, and it divides every element of this ideal.
This is the first equation. The ideal $a\mathbb{Z}\cap b\mathbb{Z}$ consists of the common multiples of $a$ and $b$. It contains $ab>0$, so it is generated
by its smallest positive element, which is $\operatorname{lcm}(a,b)$. The elements of $(a\mathbb{Z})(b\mathbb{Z})$ are the sums of products $ax\cdot by$
with integers $x$ and $y$, so they are the multiples of $ab$.
:::

In $\mathbb{Z}$ the equation $IJ=I\cap J$ for $I+J=\mathbb{Z}$ says that $\operatorname{lcm}(a,b)=ab$ if $a$ and $b$ are coprime. For $I=J=2\mathbb{Z}$ it
fails, as $4\mathbb{Z}\neq2\mathbb{Z}$.

(sec-quotient-rings)=
## Quotient rings

:::{prf:theorem} Quotient ring
:label: thm-quotient-ring

Let $I$ be an ideal of a commutative ring $R$. For $a\in R$ let $a+I=\{a+x:x\in I\}$, and let $R/I$ be the set of these classes. We have
$a+I=b+I$ if and only if $a-b\in I$.

1. The operations
$$
  (a+I)+(b+I)=(a+b)+I,\qquad(a+I)(b+I)=ab+I
$$
   are well defined, and with them $R/I$ is a commutative ring, the *quotient ring* of $R$ by $I$. The map $\pi\colon R\to R/I$ with
   $\pi(a)=a+I$ is a surjective homomorphism with the kernel $I$.
1. Let $f\colon R\to S$ be a homomorphism of commutative rings with $I\subseteq\ker f$. Then there is exactly one homomorphism
   $\overline f\colon R/I\to S$ with $\overline f\circ\pi=f$. Its image is $f(R)$, and its kernel is $\{a+I:a\in\ker f\}$.
:::

:::{prf:proof}
If $a+I=b+I$, then $a\in b+I$, so $a-b\in I$. If $a-b\in I$, then $a+x=b+(a-b+x)\in b+I$ for all $x\in I$, and in the same way
$b+x\in a+I$. So the classes are equal.

(1) Let $a-a'\in I$ and $b-b'\in I$. Then $(a+b)-(a'+b')\in I$, and $ab-a'b'=a(b-b')+(a-a')b'\in I$. So the operations do not depend on the
choice of $a$ and $b$ in their classes. The rules for a commutative ring hold in $R/I$, because they hold in $R$. The identity element
is $1+I$. It is clear that $\pi$ is a surjective homomorphism. We have $\pi(a)=0+I$ if and only if $a\in I$.

(2) Such a homomorphism must satisfy $\overline f(a+I)=f(a)$, so there is at most one. If $a+I=b+I$, then $a-b\in I\subseteq\ker f$ and
$f(a)=f(b)$. So this equation defines a map. It is a homomorphism, because $f$ is one. The claims on its image and kernel are clear.
:::

With {prf:ref}`prop-operations-on-ideals`(1) the theorem shows that the ideals of $R$ are exactly the kernels of the homomorphisms from
$R$ to commutative rings. For $R=\mathbb{Z}$ and $I=n\mathbb{Z}$ with $n\geq1$ the quotient ring is the ring $\mathbb{Z}/n\mathbb{Z}$ of {prf:ref}`def-integers-modulo-n`. The
ring $R/I$ is an integral domain if and only if $I$ is a prime ideal, and a field if and only if $I$ is a maximal ideal. This is a part of
{prf:ref}`prop-prime-ideal-quotients`.

:::{prf:theorem} Isomorphism theorems for rings
:label: thm-isomorphism-theorems-for-rings

Let $R$ be a commutative ring and $I$ an ideal of $R$.

1. If $f\colon R\to S$ is a homomorphism of commutative rings, then $a+\ker f\mapsto f(a)$ is an isomorphism from $R/\ker f$ to the subring
   $f(R)$ of $S$.
1. If $T$ is a subring of $R$, then $T+I=\{t+x:t\in T,\ x\in I\}$ is a subring of $R$, the set $T\cap I$ is an ideal of $T$, and
   $t+(T\cap I)\mapsto t+I$ is an isomorphism from $T/(T\cap I)$ to $(T+I)/I$.
1. If $J$ is an ideal of $R$ with $I\subseteq J$, then $J/I=\{a+I:a\in J\}$ is an ideal of $R/I$, and $(a+I)+J/I\mapsto a+J$ is an
   isomorphism from $(R/I)/(J/I)$ to $R/J$.
:::

:::{prf:proof}
(1) {prf:ref}`thm-quotient-ring`(2) with $I=\ker f$ gives this homomorphism. Its image is $f(R)$ and its kernel is zero, so it is
injective by {prf:ref}`prop-operations-on-ideals`(1).

(2) For $s,t\in T$ and $x,y\in I$ we have $(s+x)-(t+y)=(s-t)+(x-y)$ and $(s+x)(t+y)=st+(sy+xt+xy)$, and $1\in T$. So $T+I$ is a subring. It
contains the ideal $I$. The map $t\mapsto t+I$ is a homomorphism from $T$ to $(T+I)/I$ with the kernel $T\cap I$. It is surjective,
because $(t+x)+I=t+I$ for $x\in I$. So the claims follow from (1).

(3) By {prf:ref}`thm-quotient-ring`(2), applied to the homomorphism $a\mapsto a+J$ from $R$ to $R/J$, there is a surjective homomorphism from
$R/I$ to $R/J$ that takes $a+I$ to $a+J$, and its kernel is $J/I$. So the claims follow from (1).
:::

By {prf:ref}`prop-prime-ideal-quotients`(4) every ideal of $R/I$ is equal to $J/I$ for exactly one ideal $J$ of $R$ that contains $I$. For
example, the ideals of $\mathbb{Z}/12\mathbb{Z}$ are the sets $d\mathbb{Z}/12\mathbb{Z}$ for the positive divisors $d$ of $12$, and the quotient by such an ideal is isomorphic
to $\mathbb{Z}/d\mathbb{Z}$. Theorems of this kind hold for groups, for modules, and for algebras of any type; the general form is in
{prf:ref}`thm-homomorphism-theorem` and {prf:ref}`thm-isomorphism-theorems-for-algebras`.

:::{prf:proposition} Fields and ideals
:label: prop-fields-and-ideals

For a nonzero commutative ring $R$ the following conditions are equivalent.

1. The ring $R$ is a field.
1. The ideals $\{0\}$ and $R$ are the only ideals of $R$.
1. Every homomorphism from $R$ to a nonzero commutative ring is injective.
:::

:::{prf:proof}
Let (1) hold, and let $I\neq\{0\}$ be an ideal. It contains a nonzero element, which is a unit, so $I=R$. Let (2) hold, and let $f\colon R\to S$
be a homomorphism with $S\neq\{0\}$. Then $f(1)=1\neq0$, so the ideal $\ker f$ is not $R$. By (2) it is $\{0\}$, and $f$ is injective by
{prf:ref}`prop-operations-on-ideals`(1). Let (3) hold, and let $a\in R$ not be a unit. Then $1\notin(a)$, so the ring $R/(a)$ is not zero.
By (3) the homomorphism $R\to R/(a)$ is injective. Its kernel contains $a$, so $a=0$. So every nonzero element of $R$ is a unit.
:::

(sec-fractions-and-characteristic)=
## The field of fractions and the characteristic

:::{prf:theorem} Field of fractions
:label: thm-field-of-fractions

Let $R$ be an integral domain.

1. On the set of the pairs $(a,s)$ with $a,s\in R$ and $s\neq0$, the relation $(a,s)\sim(b,t)$ if $at=bs$ is an equivalence relation. Let
   $\frac as$ be the class of $(a,s)$. With the operations
$$
  \frac as+\frac bt=\frac{at+bs}{st},\qquad\frac as\cdot\frac bt=\frac{ab}{st}
$$
   the classes form a field $K$, the *field of fractions* of $R$. The map $a\mapsto\frac a1$ is an injective homomorphism from $R$ to $K$.
   We regard $R$ as a subring of $K$ by this map. Then $\frac as=as^{-1}$.
1. Let $g$ be an injective homomorphism from $R$ to a field $L$. There is exactly one homomorphism $\widehat g\colon K\to L$ with
   $\widehat g(a)=g(a)$ for all $a\in R$. It is injective, and $\widehat g(\frac as)=g(a)g(s)^{-1}$. Its image is the smallest subfield of $L$ that
   contains $g(R)$.
1. Let $R$ be a subring of a field $L$ such that every element of $L$ has the form $as^{-1}$ with $a,s\in R$ and $s\neq0$. Then there is
   exactly one isomorphism from $K$ to $L$ that fixes all elements of $R$.
:::

:::{prf:proof}
(1) The relation is reflexive and symmetric. Let $at=bs$ and $bu=ct$ with nonzero $s$, $t$, and $u$. Then $aut=bsu=cts$, that is, $t(au-cs)=0$.
Since $t\neq0$ and $R$ is an integral domain, $au=cs$. So the relation is transitive.

The products $st$ are nonzero. Let $as'=a's$. Then $(at+bs)s't-(a't+bs')st=(as'-a's)t^2=0$ and $(ab)(s't)=(a'b)(st)$. So the sum and the
product do not change if $\frac as$ is written as $\frac{a'}{s'}$, and by symmetry the same holds for the second argument. For $u\neq0$ we have
$\frac{au}{su}=\frac as$. So finitely many fractions can be written with one denominator, and $\frac as+\frac bs=\frac{as+bs}{s^2}=\frac{a+b}s$. Therefore
the rules for the addition and the distributive law hold in $K$, because they hold in $R$. The rules for the multiplication are clear. The zero
element is $\frac01$, and the identity element is $\frac11$. We have $\frac as=\frac01$ if and only if $a=0$. In particular $\frac11\neq\frac01$. If
$a\neq0$, then $\frac as\cdot\frac sa=\frac11$. So $K$ is a field. The map $a\mapsto\frac a1$ is a homomorphism, and $\frac a1=\frac01$ only for $a=0$.
Finally $\frac as=\frac a1\cdot\frac1s$, and $\frac1s$ is the inverse of $\frac s1$.

(2) A homomorphism $\widehat g$ with $\widehat g(a)=g(a)$ for $a\in R$ must satisfy $\widehat g(\frac as)g(s)=g(a)$. Since $g$ is injective, $g(s)\neq0$
for $s\neq0$. So $\widehat g$ is given by the formula, and there is at most one. If $at=bs$, then $g(a)g(t)=g(b)g(s)$, so
$g(a)g(s)^{-1}=g(b)g(t)^{-1}$. So the formula defines a map. It is a homomorphism, because the fractions of the field $L$ obey the rules in (1). It is
injective by {prf:ref}`prop-fields-and-ideals`. Its image is a field that contains $g(R)$, and every subfield of $L$ that contains $g(R)$
contains all elements $g(a)g(s)^{-1}$.

(3) Apply (2) to the inclusion of $R$ in $L$. The homomorphism $\widehat g$ is surjective by assumption.
:::

The field of fractions of $\mathbb{Z}$ is $\mathbb{Q}$. In the language of {prf:ref}`def-localisation` the field $K$ is the localisation of $R$ with
respect to the set of its nonzero elements, and (2) is a special case of {prf:ref}`thm-localisation-universal-property`.

:::{prf:theorem} Characteristic and smallest subfield
:label: thm-characteristic-and-prime-field

Let $R$ be a commutative ring.

1. There is exactly one homomorphism from $\mathbb{Z}$ to $R$, and it takes $n$ to $n1$. Its kernel is equal to $n\mathbb{Z}$ for exactly one
   integer $n\geq0$. This integer is the *characteristic* of $R$. It is the smallest integer $n\geq1$ with $n1=0$ if there is one, and $0$
   otherwise.
1. The characteristic of an integral domain is $0$ or a prime number.
1. Every field $R$ has a smallest subfield. It is isomorphic to $\mathbb{Q}$ if the characteristic is $0$, and to $\mathbb{Z}/p\mathbb{Z}$ if the
   characteristic is the prime number $p$.
1. Let $p$ be a prime number with $p1=0$ in $R$. Then $(a+b)^p=a^p+b^p$ for all $a,b\in R$, and $a\mapsto a^p$ is a homomorphism from $R$ to $R$, the
   *Frobenius homomorphism*. It is injective if and only if $0$ is the only nilpotent element of $R$.
:::

:::{prf:proof}
(1) A homomorphism from $\mathbb{Z}$ to $R$ takes $1$ to $1$, so it takes $n$ to $n1$. Conversely $(m+n)1=m1+n1$ and $(mn)1=(m1)(n1)$, so this map is
a homomorphism. The other claims follow from {prf:ref}`prop-operations-on-ideals`(3).

(2) Let $R$ be an integral domain of characteristic $n\geq1$. By {prf:ref}`thm-isomorphism-theorems-for-rings`(1) the ring $\mathbb{Z}/n\mathbb{Z}$ is isomorphic
to a subring of $R$. So it is an integral domain, and $n$ is a prime number by {prf:ref}`prop-elements-of-integers-modulo-n`(4).

(3) Let $f\colon\mathbb{Z}\to R$ be the homomorphism of (1). Every subfield of $R$ contains $1$, so it contains $f(\mathbb{Z})$. If the characteristic is $0$,
then $f$ is injective. By {prf:ref}`thm-field-of-fractions`(2) it extends to an injective homomorphism from $\mathbb{Q}$ to $R$, whose image is the
smallest subfield that contains $f(\mathbb{Z})$. If the characteristic is a prime number $p$, then $f(\mathbb{Z})$ is isomorphic to
$\mathbb{Z}/p\mathbb{Z}$, so it is itself a field by {prf:ref}`prop-elements-of-integers-modulo-n`(4). By (2) there are no other cases.

(4) Let $0<k<p$. The prime number $p$ divides $p!=\binom pk\,k!\,(p-k)!$. By {prf:ref}`thm-euclid-lemma` it does not divide $k!\,(p-k)!$, so it
divides $\binom pk$. So in the binomial formula for $(a+b)^p$ all terms except $a^p$ and $b^p$ are zero. Since $(ab)^p=a^pb^p$ and $1^p=1$, the map
is a homomorphism. If $a^p=0$, then $a$ is nilpotent. So the map is injective if $0$ is the only nilpotent element. If $a\neq0$ is
nilpotent, let $n\geq2$ be the smallest exponent with $a^n=0$. Then $b=a^{n-1}\neq0$, and $b^p=a^{(n-1)p}=0$, because
$(n-1)p\geq2(n-1)\geq n$.
:::

(sec-quadratic-extensions-and-products)=
## Two constructions

:::{prf:theorem} Quadratic extensions
:label: thm-quadratic-extension-of-a-ring

Let $R$ be a commutative ring and $d\in R$. Let $R[\sqrt d\,]$ be the set of the pairs $(a,b)$ of elements of $R$ with the operations
$$
(a,b)+(a',b')=(a+a',b+b'),\qquad(a,b)(a',b')=(aa'+dbb',\,ab'+a'b).
$$

1. The set $R[\sqrt d\,]$ is a commutative ring with the identity element $(1,0)$, and $a\mapsto(a,0)$ is an injective homomorphism from $R$ to it. We
   write $a$ for $(a,0)$ and $\sqrt d$ for $(0,1)$. Then $(\sqrt d\,)^2=d$, and every element is equal to $a+b\sqrt d$ for exactly one pair $(a,b)$.
1. Let $f\colon R\to S$ be a homomorphism of commutative rings, and let $s\in S$ with $s^2=f(d)$. Then there is exactly one homomorphism
   $g\colon R[\sqrt d\,]\to S$ with $g(a)=f(a)$ for $a\in R$ and $g(\sqrt d\,)=s$.
1. The map $x=a+b\sqrt d\mapsto\overline x=a-b\sqrt d$ is an isomorphism from $R[\sqrt d\,]$ to itself. Let $N(x)=x\overline x=a^2-db^2$, the *norm*
   of $x$. Then $N(x)\in R$ and $N(xy)=N(x)N(y)$ for all $x,y\in R[\sqrt d\,]$. The element $x$ is a unit of $R[\sqrt d\,]$ if and only if $N(x)$ is a unit of
   $R$.
1. The ring $R[\sqrt d\,]$ is an integral domain if and only if $R$ is an integral domain and $d$ is not a square in the field of fractions of
   $R$. It is a field if and only if $R$ is a field and $d$ is not a square in $R$.
:::

:::{prf:proof}
(1) The multiplication is commutative, distributive over the addition, and has the identity element $(1,0)$. The product of
$(a,b)(a',b')$ and $(a'',b'')$ is
$$
\bigl(aa'a''+d(bb'a''+ba'b''+ab'b''),\ ba'a''+ab'a''+aa'b''+dbb'b''\bigr).
$$
It does not change if the three pairs are permuted. So $(xy)z=(yz)x=x(yz)$ for all $x,y,z\in R[\sqrt d\,]$, and the multiplication is associative. The
other claims follow from the definitions, as $(0,1)(0,1)=(d,0)$ and $(a,0)+(b,0)(0,1)=(a,b)$.

(2) Such a homomorphism must satisfy $g(a+b\sqrt d\,)=f(a)+f(b)s$, so there is at most one. This formula defines a map that takes sums to
sums and $1$ to $1$. It is a homomorphism, because
$$
\bigl(f(a)+f(b)s\bigr)\bigl(f(a')+f(b')s\bigr)=f(aa'+dbb')+f(ab'+a'b)s.
$$

(3) We have $(-\sqrt d\,)^2=d$. So (2), applied to the inclusion of $R$ in $R[\sqrt d\,]$ and to $s=-\sqrt d$, shows that $x\mapsto\overline x$ is a
homomorphism. Since $\overline{\overline x}=x$, it is bijective. The formula for $x\overline x$ follows from $(\sqrt d\,)^2=d$, and
$N(xy)=xy\,\overline x\,\overline y=N(x)N(y)$. If $xy=1$, then $N(x)N(y)=N(1)=1$. If $N(x)u=1$ with $u\in R$, then $x(\overline xu)=1$.

(4) Let $R$ be an integral domain such that $d$ is not a square in its field of fractions $K$. We show that $N(z)\neq0$ for every nonzero
element $z=a+b\sqrt d$. If $b=0$, then $N(z)=a^2\neq0$. If $b\neq0$ and $N(z)=0$, then $a^2=db^2$ and $d=(\frac ab)^2$ in $K$, which is not the case. Now let
$xy=0$ in $R[\sqrt d\,]$. Then $N(x)N(y)=0$, so $N(x)=0$ or $N(y)=0$, and $x=0$ or $y=0$. So $R[\sqrt d\,]$ is an integral domain. Conversely, let
$R[\sqrt d\,]$ be an integral domain. Then its subring $R$ is an integral domain. If $d=(\frac ab)^2$ in $K$ with $a,b\in R$ and $b\neq0$, then
$(a+b\sqrt d\,)(a-b\sqrt d\,)=a^2-db^2=0$, although both factors are nonzero. So $d$ is not a square in $K$.

Let $R$ be a field such that $d$ is not a square in $R$. Then $R$ is its own field of fractions, and by the last paragraph every nonzero $z$ has a
nonzero norm. So $z$ is a unit by (3). Conversely, let $R[\sqrt d\,]$ be a field. By the first statement $R$ is an integral domain and $d$ is not a
square in $R$. Every nonzero $a\in R$ is a unit of $R[\sqrt d\,]$, so $N(a)=a^2$ is a unit of $R$ by (3), and $a$ is a unit of $R$.
:::

The ring $R[\sqrt d\,]$ is defined for every $d$, also if $d$ is a square in $R$. Then it is not a part of a field, and $\sqrt d$ is a new element
and not one of the square roots of $d$ in $R$. Let $R$ be a subring of a ring $S$, and let $s\in S$ with $s^2\in R$. By (2) there is a
homomorphism from $R[\sqrt{s^2}\,]$ to $S$ with the image $\{a+bs:a,b\in R\}$. It is injective if $a+bs=0$ with $a,b\in R$ implies $a=b=0$. In this way the
field $\mathbb{C}$ of the complex numbers is $\mathbb{R}[\sqrt{-1}\,]$, and $\mathbb{Z}[\sqrt{-1}\,]$, $\mathbb{Z}[\sqrt2\,]$, and $\mathbb{Q}[\sqrt2\,]$ are
subrings of $\mathbb{C}$.

:::{prf:proposition} Idempotents and products
:label: prop-idempotents-and-products

Let $R$ be a commutative ring. An element $e\in R$ is *idempotent* if $e^2=e$.

1. Let $e\in R$ be idempotent. Then $1-e$ is idempotent and $e(1-e)=0$. The ideal $eR$ is a commutative ring with the identity element $e$, and
   $a\mapsto(ea,(1-e)a)$ is an isomorphism from $R$ to $eR\times(1-e)R$.
1. The ring $R$ is isomorphic to a product of two nonzero rings if and only if it has an idempotent element $e$ with $e\neq0$ and $e\neq1$. An
   integral domain has no such element.
:::

:::{prf:proof}
(1) We have $(1-e)^2=1-2e+e^2=1-e$ and $e(1-e)=e-e^2=0$. Sums and products of elements of $eR$ are in $eR$, and $e(ea)=ea$. So $eR$ is a ring with the
identity element $e$, and the same holds for $1-e$. The map takes sums to sums and $1$ to $(e,1-e)$. It takes products to products, because
$(ea)(eb)=eab$. If $ea=0$ and $(1-e)a=0$, then $a=ea+(1-e)a=0$. For $b,c\in R$ the element $a=eb+(1-e)c$ satisfies $ea=eb$ and $(1-e)a=(1-e)c$. So the
map is bijective.

(2) If $e$ is idempotent with $e\neq0$ and $e\neq1$, then the rings $eR$ and $(1-e)R$ are nonzero, and (1) applies. Conversely, in a product
$R_1\times R_2$ of nonzero rings the element $(1,0)$ is idempotent and different from $0$ and $1$, and an isomorphism takes idempotent elements to
idempotent elements. If $e(1-e)=0$ in an integral domain, then $e=0$ or $e=1$.
:::

For $R=\mathbb{Z}/12\mathbb{Z}$ and the class $e$ of $4$ the ring $eR$ consists of the classes of $0$, $4$, and $8$ and is isomorphic to
$\mathbb{Z}/3\mathbb{Z}$, and $(1-e)R$ consists of the classes of $0$, $3$, $6$, and $9$ and is isomorphic to $\mathbb{Z}/4\mathbb{Z}$. This is the
decomposition of {prf:ref}`thm-chinese-remainder-integers`. If $e\neq1$, the ring $eR$ is not a subring of $R$, because it does not contain $1$.

(sec-examples-of-quotient-rings)=
## Examples

:::{prf:example} Quotients of the Gaussian integers
:label: ex-gaussian-integers-modulo-an-element

Let $i=\sqrt{-1}\in\mathbb{C}$. The elements of the ring $\mathbb{Z}[i]=\{x+yi:x,y\in\mathbb{Z}\}$ are the *Gaussian integers*.

1. Let $a$ and $b$ be coprime integers and $n=a^2+b^2$. Then the ring $\mathbb{Z}[i]/(a+bi)$ is isomorphic to $\mathbb{Z}/n\mathbb{Z}$. For example,
   $\mathbb{Z}[i]/(2+i)$ is a field with five elements, and $i$ and $-2$ have the same class in it.
1. Let $p$ be a prime number. The ring $\mathbb{Z}[i]/(p)$ has $p^2$ elements. It is a field if and only if $-1$ is not a square in
   $\mathbb{Z}/p\mathbb{Z}$.

For (1) note that $n\geq1$. No prime number $p$ divides $b$ and $n$, since it would divide $a^2$ and then $a$. So there is an integer $c$ with
$bc\equiv1\pmod n$. Let $s=-ac$. Then $a+bs\equiv a-a=0$ and $s^2=a^2c^2\equiv-b^2c^2\equiv-1\pmod n$. By
{prf:ref}`thm-quadratic-extension-of-a-ring`(2) there is a homomorphism $g\colon\mathbb{Z}[i]\to\mathbb{Z}/n\mathbb{Z}$ that takes $x+yi$ to the class of
$x+ys$. It is surjective, and $a+bi$ is in its kernel. Let $x+yi$ be in the kernel. Then $x\equiv acy$, so $bx\equiv ay\pmod n$, and
$b(ax+by)\equiv(a^2+b^2)y\equiv0\pmod n$, so $ax+by\equiv0\pmod n$ because $b$ is invertible modulo $n$. So both parts of
$$
(x+yi)(a-bi)=(ax+by)+(ay-bx)i
$$
are divisible by $n=(a+bi)(a-bi)$, and $x+yi$ is a multiple of $a+bi$ in $\mathbb{Z}[i]$. So the kernel is the ideal $(a+bi)$, and
{prf:ref}`thm-isomorphism-theorems-for-rings`(1) gives the isomorphism.

For (2) let $F=\mathbb{Z}/p\mathbb{Z}$. By {prf:ref}`thm-quadratic-extension-of-a-ring`(2) there is a homomorphism from $\mathbb{Z}[i]$ to
$F[\sqrt{-1}\,]$ that takes $x+yi$ to $\overline x+\overline y\sqrt{-1}$. It is surjective, and its kernel consists of the elements $x+yi$ for which $p$
divides $x$ and $y$, that is, it is the ideal $(p)$. So $\mathbb{Z}[i]/(p)$ is isomorphic to $F[\sqrt{-1}\,]$, which has $p^2$ elements, and the claim
follows from {prf:ref}`thm-quadratic-extension-of-a-ring`(4). For $p=3$ we obtain a field with nine elements. For $p=5$ the classes of $2+i$ and
$2-i$ are zero divisors, because $(2+i)(2-i)=5$. For $p=2$ the class of $1+i$ is nilpotent, because $(1+i)^2=2i$.
:::

:::{prf:example} Dual numbers and rings of functions
:label: ex-dual-numbers-and-functions

1. Let $K$ be a field, and let $\varepsilon=\sqrt0$ in the ring $K[\sqrt0\,]$. The elements $a+b\varepsilon$ are called *dual numbers*, and
   $\varepsilon^2=0$. By {prf:ref}`thm-quadratic-extension-of-a-ring`(3) the element $a+b\varepsilon$ is a unit if and only if $a\neq0$, and
   then its inverse is $a^{-1}-a^{-2}b\varepsilon$. The other elements $b\varepsilon$ are nilpotent. The ideals are $\{0\}$, $(\varepsilon)$, and
   $K[\varepsilon]$, because an ideal that contains $b\varepsilon$ with $b\neq0$ contains $\varepsilon$.
1. Let $X$ be a nonempty set and $K$ a field. The functions $f\colon X\to K$ form a ring $K^X$ with the sums and products of their values. A
   function without zeros is a unit. Every other function $f\neq0$ is a zero divisor: $fg=0$ for the function $g$ that is $1$ at the zeros of $f$ and $0$
   elsewhere. Only $0$ is nilpotent. The idempotent elements are the functions with values in $\{0,1\}$. For $x\in X$ the map $f\mapsto f(x)$ is a
   surjective homomorphism from $K^X$ to $K$. So the quotient of $K^X$ by the ideal of the functions with $f(x)=0$ is isomorphic to $K$
   ({prf:ref}`thm-isomorphism-theorems-for-rings`(1)).
1. The ring of the continuous functions $f\colon[0,1]\to\mathbb{R}$ has zero divisors. The functions $f(t)=\max(t-\frac12,0)$ and
   $g(t)=\max(\frac12-t,0)$ are nonzero, and $fg=0$. The function $h(t)=t$ is neither a unit nor a zero divisor: it is zero at $0$, and if $hf=0$, then
   $f(t)=0$ for $t>0$ and so $f(0)=0$ because $f$ is continuous. An idempotent element takes only the values $0$ and $1$. Since $[0,1]$ is connected, it is constant by
   the intermediate value theorem ({prf:ref}`thm-intermediate-value-order`), and by {prf:ref}`prop-idempotents-and-products` the ring is not a product of two nonzero rings.
:::

% history

Ideals were first used for the integers of algebraic number fields. Dedekind added his theory of
them to the second edition of Dirichlet's lectures on number theory, and described it in a notice
of 1871 (pp. 402–406 of the reprint of {cite}`Dedekind1871`).

In 1910 Steinitz based the theory of fields on a list of conditions for an addition and a
multiplication. For the systems that satisfy them he quotes the words of Kronecker,
*Rationalitätsbereich*, and of Dedekind, *Körper* (§ 1, pp. 172–173 of {cite}`Steinitz1910`). His
*Integritätsbereiche* are the integral domains of this page. He describes their fields of
fractions and remarks that a finite integral domain is a field (§ 3, pp. 177–179 of
{cite}`Steinitz1910`). He also shows that every field contains exactly one field without smaller
subfields, and that this field has the type of the rational numbers or that of the residue classes
modulo a prime number; this leads him to the characteristic (§ 4, pp. 179–181 of
{cite}`Steinitz1910`). The formula $(a+b)^p=a^p+b^p$ for fields of characteristic $p$ is in his
section on multiple zeros (§ 10, p. 214 of {cite}`Steinitz1910`).

Noether's paper of 1921 begins with the definition of a commutative ring, which she takes from
Fraenkel's *Habilitationsschrift* with weaker conditions. She does not ask for an identity
element. An ideal is for her a set of elements that contains with $f$ all multiples of $f$ and
with $f$ and $g$ the difference $f-g$, and the sum of two ideals is called their greatest common
divisor, as for the integers (Section 1, nos. 1 and 2 of {cite}`Noether1921`).

The quadratic algebras in the treatise of Bourbaki have a basis $1$, $u$ with
$u^2=\alpha+\beta u$. {prf:ref}`thm-quadratic-extension-of-a-ring` is the case $\beta=0$ of this
theory, with its conjugation and norm (Chapter III, § 2, no. 3, pp. 12–15 of
{cite}`Bourbaki1970Algebre`). The other definitions and theorems are in most introductions to
algebra. The text was compared with Chapter III of the book of Hungerford (Sections III.1, III.2,
and III.4, pp. 115–131 and 142–149 of {cite}`Hungerford1980`), Chapter 11 of that of Artin (pp.
323–346 of {cite}`Artin2011`), Chapter IV of that of Knapp (Section IV.4, pp. 141–148 of
{cite}`Knapp2016a`), the first pages of that of Atiyah and Macdonald (Chapter 1, pp. 1–3 of
{cite}`AtiyahMacdonald1969`), and §§ 8 and 9 of the first chapter of that of Bourbaki (Chapter I,
pp. 92–111 of {cite}`Bourbaki1970Algebre`).

% formalisation-note

The formalisation links to Mathlib on this page point to files on units, zero divisors, and nilpotent elements, `Mathlib/Algebra/Group/Units/Defs.lean` (by
Kenny Lau, Mario Carneiro, Johannes Hölzl, Chris Hughes, Jens Wagemaker, and Jon Eugster), `Mathlib/Algebra/GroupWithZero/NonZeroDivisors.lean` (by Kenny Lau,
Devon Tuma, and Oliver Nash), `Mathlib/Algebra/Ring/NonZeroDivisors.lean` (by Yakov Pechersky), `Mathlib/RingTheory/IntegralDomain.lean` (by Johan Commelin and
Chris Hughes), and `Mathlib/RingTheory/Nilpotent/Basic.lean` (by Oliver Nash); on residue classes, `Mathlib/Data/ZMod/Units.lean` (by Moritz Firsching, Ashvni
Narayanan, and Michael Stoll) and `Mathlib/Algebra/Field/ZMod.lean` (by Chris Hughes); on ideals and quotient rings, in the directory `Mathlib/RingTheory/Ideal`
(by Kenny Lau, Chris Hughes, Mario Carneiro, Anne Baanen, and Patrick Massot), and `Mathlib/LinearAlgebra/Span/Defs.lean` (by Johannes Hölzl, Mario Carneiro,
Kevin Buzzard, Yury Kudryashov, Frédéric Dupuis, and Heather Macbeth), `Mathlib/RingTheory/PrincipalIdealDomain.lean` (by Chris Hughes and Morenikeji Neri),
`Mathlib/RingTheory/Congruence/Hom.lean` (by Antoine Chambert-Loir), and `Basic.lean` and `Field.lean` in the directory `Mathlib/RingTheory/SimpleRing` (by
Jujian Zhang); on fields of fractions, `Mathlib/RingTheory/Localization/FractionRing.lean` (by Kenny Lau, Mario Carneiro, Johan Commelin, Amelia Livingston, and
Anne Baanen); on the characteristic, in the directory `Mathlib/Algebra/CharP` (by Kenny Lau, Joey van Langen, and Casper Putz), and
`Mathlib/Data/Int/Cast/Lemmas.lean` (by Mario Carneiro), `Mathlib/FieldTheory/PrimeField.lean` (by Xavier Roblot and Kenny Lau), and
`Mathlib/FieldTheory/IsPerfectClosure.lean` (by Jz Pan); and on the two constructions, `Mathlib/Algebra/QuadraticAlgebra/Defs.lean` (by Yunzhou Xie, Kenny Lau,
and Jiayang Hong), `Mathlib/Algebra/QuadraticAlgebra/Basic.lean` (by Antoine Chambert-Loir), `Mathlib/Algebra/QuadraticAlgebra/Int.lean` (by Xavier Roblot),
`Mathlib/RingTheory/Idempotents.lean` (by Andrew Yang), `Mathlib/Algebra/GroupWithZero/Idempotent.lean` (by Christopher Hoskin), and
`Mathlib/RingTheory/DualNumber.lean` (by Yakov Pechersky). In Mathlib the field of fractions is a localisation, and the ring $R[\sqrt d\,]$ is the quadratic
algebra with $\omega^2=d+0\cdot\omega$. The link to Tau Ceti (by the Tau Ceti contributors) points to `TauCeti/Algebra/QuadraticAlgebra/Trichotomy.lean`, which
decides when such an algebra over a field is a field.
