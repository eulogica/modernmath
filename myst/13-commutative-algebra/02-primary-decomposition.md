(sec-primary-decomposition)=
# Primary decomposition

A primary decomposition represents an ideal of a commutative ring as an intersection of finitely many primary ideals,
much as a positive integer is a product of powers of prime numbers. In a commutative Noetherian ring every ideal has
such a decomposition. The ideal determines the prime ideals that belong to the components of a minimal decomposition,
but it need not determine the components themselves. For example, in the ring $\mathbb{Z}$ the decomposition of the ideal $(12)$ is
$(4)\cap(3)$, and in the polynomial ring $k[X,Y]$ over a field $k$ the ideal $(X^2,XY)$ is equal both to
$(X)\cap(X^2,Y)$ and to $(X)\cap(X^2,XY,Y^2)$ ({prf:ref}`ex-primary-decomposition`).

This page contains primary ideals ({prf:ref}`def-primary-ideal` and {prf:ref}`prop-primary-ideals`);
the prime ideals associated to a module ({prf:ref}`def-associated-prime-ideal` and
{prf:ref}`prop-associated-primes`), of which a finitely generated module over a Noetherian ring has only
finitely many ({prf:ref}`thm-prime-filtration`), and which include the minimal prime ideals over its
annihilator ({prf:ref}`prop-minimal-primes-are-associated`); primary decompositions
({prf:ref}`def-primary-decomposition`); their existence in Noetherian rings, the Lasker–Noether theorem
({prf:ref}`lem-irreducible-ideals-are-primary` and {prf:ref}`thm-lasker-noether`); the two uniqueness
theorems ({prf:ref}`thm-primary-decomposition-first-uniqueness`
and {prf:ref}`thm-primary-decomposition-second-uniqueness`); and examples
({prf:ref}`ex-primary-decomposition`).

**Conventions.** On this page every ring is commutative with an identity element $1$, and the zero ring is
allowed. Noetherian rings are those of {prf:ref}`def-chain-conditions`. The radical of an ideal $I$ is written
$\sqrt{I}$ ({prf:ref}`def-radical-of-an-ideal`). For ideals $I_1,\dots,I_n$ we have
$\sqrt{I_1\cap\dots\cap I_n}=\sqrt{I_1}\cap\dots\cap\sqrt{I_n}$, since $a^{m_i}\in I_i$ for all $i$ implies
$a^m\in I_1\cap\dots\cap I_n$, where $m$ is the largest of the $m_i$. For an ideal $I$ and an element $a$ of a ring $R$ the ideal
$\{r\in R:ra\in I\}$ is written $(I:a)$, and for an element $x$ of an $R$-module the ideal $\{r\in R:rx=0\}$, its
annihilator, is written $\mathrm{ann}(x)$. So $(I:a)$ is the annihilator of the element $a+I$ of $R/I$. The annihilator
$\mathrm{ann}(M)$ of a module $M$ is the intersection of the ideals $\mathrm{ann}(x)$ with $x\in M$. The intersection of an
empty family of ideals of $R$ is $R$.

:::{prf:definition} Primary ideals
:label: def-primary-ideal

An ideal $Q$ of a commutative ring $R$ is *primary* if $Q\neq R$ and, for all $a,b\in R$, $ab\in Q$ implies $a\in Q$ or
$b\in\sqrt{Q}$. Equivalently, $R/Q$ is not zero and each of its zero divisors is nilpotent.
:::

Every prime ideal is primary. The primary ideals of $\mathbb{Z}$ are $(0)$ and the ideals $(p^n)$ with a
prime number $p$ and $n\geq1$.

:::{prf:proposition} Properties of primary ideals
:label: prop-primary-ideals

Let $R$ be a commutative ring.

1. If $Q$ is a primary ideal, then $\mathfrak{p}=\sqrt{Q}$ is a prime ideal, and it is contained in every prime ideal that
   contains $Q$. The ideal $Q$ is then called $\mathfrak{p}$-*primary*.
1. If $Q$ is an ideal such that $\sqrt{Q}$ is a maximal ideal, then $Q$ is primary. In particular the powers
   $\mathfrak{m}^n$ with $n\geq1$ of a maximal ideal $\mathfrak{m}$ are $\mathfrak{m}$-primary.
1. If $Q_1,\dots,Q_n$, with $n\geq1$, are $\mathfrak{p}$-primary ideals for the same prime ideal $\mathfrak{p}$, then
   $Q_1\cap\dots\cap Q_n$ is $\mathfrak{p}$-primary.
1. Let $Q$ be a $\mathfrak{p}$-primary ideal, and let $a\in R$. If $a\in Q$, then $(Q:a)=R$. If $a\notin Q$, then
   $(Q:a)$ is $\mathfrak{p}$-primary. If $a\notin\mathfrak{p}$, then $(Q:a)=Q$.

:::

:::{prf:proof}
(1) The radical is an ideal, by {prf:ref}`thm-radical-intersection-of-primes`, and $1\notin\sqrt{Q}$. Let
$ab\in\sqrt{Q}$, so that $a^nb^n\in Q$ for some $n\geq1$. Then $a^n\in Q$ and $a\in\sqrt{Q}$, or $b^n\in\sqrt{Q}$ and
$b\in\sqrt{Q}$. A prime ideal that contains $Q$ contains $\sqrt{Q}$.

(2) Let $\mathfrak{m}=\sqrt{Q}$ be maximal. Then $Q\neq R$, as $\sqrt{R}=R$. A prime ideal that contains $Q$ contains
$\mathfrak{m}$, and so is equal to it. By {prf:ref}`prop-prime-ideal-quotients`(4) the ring $R/Q$ has
$\mathfrak{m}/Q$ as its only prime ideal, and hence as its only maximal ideal. An element of $R/Q$ outside $\mathfrak{m}/Q$ is
invertible, by {prf:ref}`cor-maximal-ideals-exist`, and is not a zero divisor. The elements of $\mathfrak{m}/Q$ are
nilpotent. So $Q$ is primary. Finally $\mathfrak{m}\subseteq\sqrt{\mathfrak{m}^n}\subseteq\sqrt{\mathfrak{m}}=\mathfrak{m}$.

(3) Let $Q$ be the intersection. Then $\sqrt{Q}=\mathfrak{p}$ and $Q\neq R$. If $ab\in Q$ and $a\notin Q$, then $a\notin Q_i$ for some $i$.
Since $ab\in Q_i$, we get $b\in\mathfrak{p}=\sqrt{Q}$.

(4) The first statement is clear. Let $a\notin Q$. If $ra\in Q$, then $r\in\mathfrak{p}$. So $Q\subseteq(Q:a)\subseteq\mathfrak{p}$, and the
radical of $(Q:a)$ is $\mathfrak{p}$. Moreover $1\notin(Q:a)$. Let $bc\in(Q:a)$ with $c\notin\mathfrak{p}$. Then $(ba)c\in Q$, so $ba\in Q$, that is,
$b\in(Q:a)$. So $(Q:a)$ is primary. If $a\notin\mathfrak{p}$ and $ra\in Q$, then $r\in Q$; so $(Q:a)=Q$.
:::

:::{prf:definition} Associated prime ideals
:label: def-associated-prime-ideal

Let $M$ be a module over a commutative ring $R$. A prime ideal $\mathfrak{p}$ of $R$ is *associated* to $M$ if
$\mathfrak{p}=\mathrm{ann}(x)$ for some $x\in M$. The set of these prime ideals is written $\mathrm{Ass}(M)$.
:::

An element $x$ with $\mathrm{ann}(x)=\mathfrak{p}$ is not zero, and the submodule $Rx$ is isomorphic to $R/\mathfrak{p}$. So $\mathfrak{p}$ is
associated to $M$ if and only if $M$ has a submodule isomorphic to $R/\mathfrak{p}$.

:::{prf:proposition} Properties of the associated prime ideals
:label: prop-associated-primes

Let $M$ be a module over a commutative ring $R$.

1. If $R$ is Noetherian, then the annihilator of every nonzero element of $M$ is contained in a prime ideal that is associated to
   $M$. In particular $\mathrm{Ass}(M)\neq\varnothing$ if $M\neq0$.
1. If $R$ is Noetherian, then the union of the prime ideals in $\mathrm{Ass}(M)$ is the set of the $r\in R$ such that $rx=0$ for
   some nonzero $x\in M$.
1. If $M'$ is a submodule of $M$, then $\mathrm{Ass}(M')\subseteq\mathrm{Ass}(M)\subseteq\mathrm{Ass}(M')\cup\mathrm{Ass}(M/M')$.
1. If $\mathfrak{p}$ is a prime ideal of $R$, then $\mathrm{Ass}(R/\mathfrak{p})=\{\mathfrak{p}\}$.

:::

:::{prf:proof}
(1) Let $x\in M$ be nonzero. As $R$ is Noetherian, there is a maximal element $\mathfrak{p}=\mathrm{ann}(y)$ in the set of the
annihilators of nonzero elements of $M$ that contain $\mathrm{ann}(x)$. It is a proper ideal, since $y\neq0$. Let $ab\in\mathfrak{p}$ and
$b\notin\mathfrak{p}$. Then $by\neq0$ and $\mathrm{ann}(by)\supseteq\mathfrak{p}$, so $\mathrm{ann}(by)=\mathfrak{p}$ by maximality. As
$aby=0$, it follows that $a\in\mathfrak{p}$. So $\mathfrak{p}$ is prime.

(2) If $\mathfrak{p}=\mathrm{ann}(x)$ is in $\mathrm{Ass}(M)$, then $x\neq0$ and every $r\in\mathfrak{p}$ satisfies $rx=0$. Conversely, if
$rx=0$ with $x\neq0$, then $r\in\mathrm{ann}(x)$, which is contained in an associated prime ideal by (1).

(4) The ring $R/\mathfrak{p}$ is an integral domain, by {prf:ref}`prop-prime-ideal-quotients`(1), so every nonzero element of the module
$R/\mathfrak{p}$ has the annihilator $\mathfrak{p}$.

(3) The first inclusion is clear. Let $\mathfrak{p}=\mathrm{ann}(x)$ with $x\in M$. The module $Rx$ is isomorphic to $R/\mathfrak{p}$, so all its
nonzero elements have the annihilator $\mathfrak{p}$, by the proof of (4). If $Rx\cap M'$ contains a nonzero element, then
$\mathfrak{p}\in\mathrm{Ass}(M')$. If $Rx\cap M'=0$, then $Rx$ is mapped injectively into $M/M'$, the element $x+M'$ has the
annihilator $\mathfrak{p}$, and $\mathfrak{p}\in\mathrm{Ass}(M/M')$.
:::

:::{prf:theorem} Prime filtrations
:label: thm-prime-filtration

Let $M$ be a finitely generated module over a commutative Noetherian ring $R$. There is a chain
$0=M_0\subsetneq M_1\subsetneq\dots\subsetneq M_n=M$ of submodules and there are prime ideals $\mathfrak{p}_1,\dots,\mathfrak{p}_n$ of $R$
such that $M_i/M_{i-1}\cong R/\mathfrak{p}_i$ for $i=1,\dots,n$. For every such chain
$\mathrm{Ass}(M)\subseteq\{\mathfrak{p}_1,\dots,\mathfrak{p}_n\}$. In particular $\mathrm{Ass}(M)$ is finite.
:::

:::{prf:proof}
The module $M$ is Noetherian, by {prf:ref}`prop-chain-conditions`(4). So among its submodules that have a chain as in the theorem, to which
the zero submodule belongs, there is a maximal one, $N$. If $N\neq M$, then there is $\mathfrak{p}\in\mathrm{Ass}(M/N)$, by
{prf:ref}`prop-associated-primes`(1), and $M/N$ has a submodule $N'/N$ isomorphic to $R/\mathfrak{p}$. Then the chain of $N$ can be continued
by $N'$, which contradicts the maximality of $N$. So $N=M$. Given a chain, {prf:ref}`prop-associated-primes`(3) and (4) show by induction on $i$
that $\mathrm{Ass}(M_i)\subseteq\{\mathfrak{p}_1,\dots,\mathfrak{p}_i\}$.
:::

:::{prf:proposition} Minimal prime ideals are associated
:label: prop-minimal-primes-are-associated

Let $M$ be a finitely generated module over a commutative Noetherian ring $R$. Every prime ideal that is minimal over
$\mathrm{ann}(M)$ is associated to $M$. In particular, for an ideal $I$ of $R$ the prime ideals that are minimal over $I$ are in
$\mathrm{Ass}(R/I)$.
:::

:::{prf:proof}
Take a chain as in {prf:ref}`thm-prime-filtration`. As $\mathfrak{p}_iM_i\subseteq M_{i-1}$, the product
$\mathfrak{p}_1\cdots\mathfrak{p}_i$ annihilates $M_i$. On the other hand $\mathrm{ann}(M)$ annihilates $M_i/M_{i-1}$, so
$\mathrm{ann}(M)\subseteq\mathfrak{p}_i$ for every $i$. Let $\mathfrak{p}$ be minimal over $\mathrm{ann}(M)$. Then
$\mathfrak{p}_1\cdots\mathfrak{p}_n\subseteq\mathrm{ann}(M)\subseteq\mathfrak{p}$. As $\mathfrak{p}\neq R$, we have $n\geq1$, and by
{prf:ref}`prop-prime-ideal-quotients`(2) one of the $\mathfrak{p}_i$ is contained in $\mathfrak{p}$. By minimality, every
$\mathfrak{p}_i$ that is contained in $\mathfrak{p}$ is equal to $\mathfrak{p}$.

Let $i$ be the least index with $\mathfrak{p}_i=\mathfrak{p}$. For $j<i$ there is an element of $\mathfrak{p}_j$ outside $\mathfrak{p}$, and the
product $s$ of these elements is not in $\mathfrak{p}$ and annihilates $M_{i-1}$. Let $x\in M_i$ be such that $x+M_{i-1}$ corresponds to
$1+\mathfrak{p}$ under the isomorphism $M_i/M_{i-1}\cong R/\mathfrak{p}$. We claim that $\mathrm{ann}(sx)=\mathfrak{p}$. If $r\in\mathfrak{p}$, then
$rx\in M_{i-1}$ and $rsx=0$. If $rsx=0$, then $rs\in\mathfrak{p}$, and so $r\in\mathfrak{p}$. This proves the claim and the first statement. The
second is the case $M=R/I$, whose annihilator is $I$.
:::

:::{prf:definition} Primary decompositions
:label: def-primary-decomposition

Let $I$ be an ideal of a commutative ring $R$. A *primary decomposition* of $I$ is a representation
$$
I=Q_1\cap Q_2\cap\dots\cap Q_n
$$
with $n\geq0$ and primary ideals $Q_1,\dots,Q_n$, its *components*. It is *minimal* if the radicals $\sqrt{Q_1},\dots,\sqrt{Q_n}$ are
distinct and no $Q_i$ contains the intersection of the other components.
:::

An ideal $I$ of $R$ is called *irreducible* if $I\neq R$ and $I$ is not the intersection of two ideals that both contain it properly.

:::{prf:lemma} Irreducible ideals are primary
:label: lem-irreducible-ideals-are-primary

Every irreducible ideal of a commutative Noetherian ring is primary.
:::

:::{prf:proof}
Let $I$ be irreducible, and let $ab\in I$. The chain $(I:b)\subseteq(I:b^2)\subseteq\cdots$ becomes stationary, so there is $n\geq1$ with
$(I:b^n)=(I:b^{n+1})$. We show that
$$
I=(I+(a))\cap(I+(b^n)).
$$
Let $x$ be in the intersection. As $x\in I+(a)$, we have $bx\in I$. Write $x=y+rb^n$ with $y\in I$. Then $rb^{n+1}=bx-by\in I$, so
$r\in(I:b^{n+1})=(I:b^n)$, hence $rb^n\in I$ and $x\in I$. Since $I$ is irreducible, $I=I+(a)$ or $I=I+(b^n)$, that is, $a\in I$ or
$b^n\in I$.
:::

:::{prf:theorem} Lasker–Noether theorem
:label: thm-lasker-noether

In a commutative Noetherian ring every ideal has a minimal primary decomposition.
:::

:::{prf:proof}
We show first that every ideal is the intersection of finitely many irreducible ideals. Otherwise there is an ideal $I$ that is maximal
among those that are not. It is neither $R$, the empty intersection, nor irreducible. So $I=J\cap K$ with ideals $J$ and $K$ that contain $I$
properly. These are intersections of finitely many irreducible ideals, and hence so is $I$, a contradiction.

By {prf:ref}`lem-irreducible-ideals-are-primary` every ideal $I$ has a primary decomposition. If some of the components have the same
radical, we replace them by their intersection, which is a primary ideal with this radical by {prf:ref}`prop-primary-ideals`(3). When the radicals are
distinct, we omit, one after the other, components that contain the intersection of the remaining ones. The result is minimal.
:::

:::{prf:theorem} First uniqueness theorem
:label: thm-primary-decomposition-first-uniqueness

Let $I$ be an ideal of a commutative Noetherian ring $R$, let $I=Q_1\cap\dots\cap Q_n$ be a minimal primary decomposition, and let
$\mathfrak{p}_i=\sqrt{Q_i}$. Then
$$
\{\mathfrak{p}_1,\dots,\mathfrak{p}_n\}=\mathrm{Ass}(R/I).
$$
So the number $n$ and the prime ideals $\mathfrak{p}_i$ depend only on $I$. The prime ideals that are minimal over $I$ are the minimal
elements of this set.
:::

:::{prf:proof}
The prime ideals in $\mathrm{Ass}(R/I)$ are the prime ideals of the form $(I:a)=(Q_1:a)\cap\dots\cap(Q_n:a)$ with $a\in R$.

Let $1\leq i\leq n$. Since the decomposition is minimal, there is an $a$ that is in all $Q_j$ with $j\neq i$ and not in $Q_i$. By
{prf:ref}`prop-primary-ideals`(4), $(I:a)=(Q_i:a)$ is $\mathfrak{p}_i$-primary, and by {prf:ref}`prop-power-of-the-radical` there is $m\geq1$
with $\mathfrak{p}_i^m\subseteq(I:a)$. Let $m$ be the least such number. Then $\mathfrak{p}_i^{m-1}\not\subseteq(I:a)$; for $m=1$ this says that
$a\notin I$. So there is $c\in\mathfrak{p}_i^{m-1}$ with $ca\notin I$, while $\mathfrak{p}_ica\subseteq I$. The element $ca$ is in all $Q_j$ with $j\neq i$ and
hence not in $Q_i$. So $\mathfrak{p}_i\subseteq(I:ca)=(Q_i:ca)\subseteq\mathfrak{p}_i$, where the last inclusion holds by
{prf:ref}`prop-primary-ideals`(4). Hence $\mathfrak{p}_i=(I:ca)$ is in $\mathrm{Ass}(R/I)$.

Conversely let $\mathfrak{p}=(I:a)$ be a prime ideal. It is the intersection of the ideals $(Q_i:a)$ with $a\notin Q_i$, since the others are equal to
$R$, and there is at least one of these. By {prf:ref}`prop-prime-avoidance`(2) there is $i$ with $a\notin Q_i$ and
$(Q_i:a)\subseteq\mathfrak{p}$. The other inclusion holds too, so $\mathfrak{p}=(Q_i:a)$. The radical of this ideal is $\mathfrak{p}_i$, so
$\mathfrak{p}=\sqrt{\mathfrak{p}}=\mathfrak{p}_i$.

The ideals $\mathfrak{p}_i$ contain $I$, and by {prf:ref}`prop-minimal-primes-are-associated` every prime ideal that is minimal over $I$ is one of
them. If $\mathfrak{p}_i$ is minimal among $\mathfrak{p}_1,\dots,\mathfrak{p}_n$, it contains a prime ideal that is minimal over $I$, by
{prf:ref}`prop-minimal-primes`(1), and is therefore equal to it.
:::

:::{prf:theorem} Second uniqueness theorem
:label: thm-primary-decomposition-second-uniqueness

Let $I$ be an ideal of a commutative ring $R$ with a minimal primary decomposition $I=Q_1\cap\dots\cap Q_n$, let
$\mathfrak{p}_i=\sqrt{Q_i}$, and let $\mathfrak{p}_i$ be minimal among $\mathfrak{p}_1,\dots,\mathfrak{p}_n$. Then
$$
Q_i=\{a\in R:sa\in I\text{ for some }s\in R\setminus\mathfrak{p}_i\}.
$$
This is the preimage in $R$ of the ideal of $R_{\mathfrak{p}_i}$ generated by $I$. So $Q_i$ depends only on $I$ and $\mathfrak{p}_i$. In particular, in a
Noetherian ring the components that belong to the prime ideals minimal over $I$ are the same in all minimal primary decompositions of $I$.
:::

:::{prf:proof}
If $sa\in I$ with $s\notin\mathfrak{p}_i$, then $sa\in Q_i$ and $a\in Q_i$, since $Q_i$ is primary. Conversely let $a\in Q_i$. For $j\neq i$ the
ideal $\mathfrak{p}_j$ is not contained in $\mathfrak{p}_i$, as $\mathfrak{p}_i$ is minimal and the $\mathfrak{p}_j$ are distinct. So there is an
$s_j\in\mathfrak{p}_j\setminus\mathfrak{p}_i$, and a power of it is in $Q_j$. The product $s$ of these powers, with $s=1$ if $n=1$, is not in the prime ideal
$\mathfrak{p}_i$, and $sa$ is in $Q_i$ and in every $Q_j$ with $j\neq i$. So $sa\in I$.

Let $S=R\setminus\mathfrak{p}_i$. By {prf:ref}`thm-primes-of-a-localisation`(1) the ideal of $R_{\mathfrak{p}_i}$ generated by $I$ consists of the fractions $b/t$ with
$b\in I$ and $t\in S$. If $a/1=b/t$, then $u(ta-b)=0$ for some $u\in S$, so $(ut)a\in I$ with $ut\in S$. Conversely, if $sa\in I$ with $s\in S$, then
$a/1=(sa)/s$. So the set in the theorem is the preimage of this ideal. The last statement follows from
{prf:ref}`thm-primary-decomposition-first-uniqueness`.
:::

:::{prf:example} Two decompositions of an ideal
:label: ex-primary-decomposition

Let $k$ be a field and $I=(X^2,XY)$ in $R=k[X,Y]$. Then
$$
I=(X)\cap(X^2,Y)=(X)\cap(X^2,XY,Y^2).
$$
To see this, let $f=Xg$. If $f\in(X^2,Y)$, then setting $Y=0$ shows that $g(X,0)$ is divisible by $X$, so $g\in(X,Y)$ and $f\in I$. If
$f$ is in $(X^2,XY,Y^2)$, the ideal of the polynomials without terms of degree less than $2$, then $g$ has no constant term, so again $g\in(X,Y)$ and $f\in I$. The other inclusions are clear.
The ideal $(X)$ is prime. The ideals $(X^2,Y)$ and $(X^2,XY,Y^2)=(X,Y)^2$ have the maximal ideal $(X,Y)$ as radical, so they are primary by
{prf:ref}`prop-primary-ideals`(2). They do not contain $X$, and $(X)$ contains neither of them. So both decompositions are minimal.

By {prf:ref}`thm-primary-decomposition-first-uniqueness`, $\mathrm{Ass}(R/I)$ consists of $(X)$ and $(X,Y)$. Only $(X)$ is minimal over $I$, and the component
$(X)$ is in every minimal decomposition, by {prf:ref}`thm-primary-decomposition-second-uniqueness`. The component with the radical
$(X,Y)$ is not unique. The radical of $I$ is the prime ideal $(X)$, and yet $I$ is not primary, since $XY\in I$, while $X\notin I$ and $Y\notin(X)$.

A power of a prime ideal need not be primary either. Let $x,y,z$ be the classes of the variables in the ring $A=k[X,Y,Z]/(XY-Z^2)$, and let
$\mathfrak{p}=(x,z)$. It is a prime ideal, since $A/\mathfrak{p}\cong k[Y]$. We have $xy=z^2\in\mathfrak{p}^2$ and $y\notin\mathfrak{p}$. But
$x\notin\mathfrak{p}^2$, because the polynomials in $(X^2,XZ,Z^2,XY-Z^2)$ have no terms of degree less than $2$. So $\mathfrak{p}^2$ is not primary.
:::

% history

The decomposition of ideals into primary ideals goes back to Lasker. He proved in 1905 that every
ideal of forms with complex coefficients, a module in his terms, is the intersection of primary
ideals and of an ideal whose forms have no common zero, and that the same holds for forms with
integral coefficients, where common zeros modulo a prime number are considered as well (Satz VII
and Satz XIII of {cite}`Lasker1905`). He used elimination theory, and his definition of a primary
ideal contains a condition on the dimension of the set of its common zeros.

Noether showed in 1921 that the decomposition requires only the condition that every ideal is
finitely generated. Her paper defines primary ideals as in {prf:ref}`def-primary-ideal`, and it
shows that every ideal is an intersection of finitely many irreducible ideals, that these are
primary, and that the ideal determines the prime ideals of the components and the isolated
components (Sections 2, 4, 5, and 7 of {cite}`Noether1921`). The ideal $(X^2,XY)$ is one of its
examples, and Noether writes that she owes it to Hentzelt (footnotes 10 and 17 of
{cite}`Noether1921`). She names Lasker and Macaulay as her
predecessors for polynomial rings (Introduction of {cite}`Noether1921`). In 1927 she gave a
simpler proof, due to Artin, that every ideal is an intersection of primary ideals; it also
corrects an oversight in the first proof (p. 27 and Section 6, pp. 45–48 of {cite}`Noether1927`).

The text on this page follows the books of Atiyah and Macdonald (Chapter 4 of
{cite}`AtiyahMacdonald1969`), Jacobson (Section 7.13 of {cite}`Jacobson1989`), Matsumura (Section
6 of {cite}`Matsumura1986`), and Lang (Chapter X, Section 2 of {cite}`Lang2002`). Jacobson and
Matsumura treat, more generally, submodules of a module in place of ideals.

% formalisation-note

The formalisation links on this page point to Mathlib, except for one, which points to Tau Ceti. In Mathlib primary submodules are in
`Mathlib/RingTheory/IsPrimary.lean` and primary ideals in `Mathlib/RingTheory/Ideal/IsPrimary.lean` (by Kenny Lau and Yakov Pechersky), associated prime ideals are in
the directory `Mathlib/RingTheory/Ideal/AssociatedPrime` (by Andrew Yang, Jinzhao Pan, and Nailin Guan), and primary decompositions are in
`Mathlib/RingTheory/Lasker.lean` (by Thomas Browning and Yakov Pechersky). Mathlib treats submodules of a module, and it calls a prime ideal associated
if it is the radical of an annihilator $\mathrm{ann}(x)$. For Noetherian rings this is the same as {prf:ref}`def-associated-prime-ideal`. With the definition of Mathlib
the first uniqueness theorem holds in every commutative ring. That the two notions agree for finitely generated prime ideals of other commutative rings was not found in Mathlib,
but it is in Tau Ceti, in the file `TauCeti/RingTheory/Ideal/AssociatedPrime/Basic.lean` (by the Tau Ceti contributors).
