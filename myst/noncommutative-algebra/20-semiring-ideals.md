(sec-semiring-ideals)=
# Ideals, congruences and semimodules

In a ring, ideals and congruences determine each other. In a semiring they
do not: an ideal $I$ still defines a congruence, the Bourne congruence,
but that congruence only sees the subtractive closure of $I$, and many
congruences come from no ideal. The quotients of semirings are therefore
taken by congruences, and the ideals that occur as kernels are exactly
the subtractive ones. Semimodules, the modules over semirings, include all
commutative monoids.

:::{prf:definition} Ideals of semirings
:label: def-semiring-ideal

Let $R$ be a semiring. A *left ideal* of $R$ is a non-empty subset
$I\neq R$ that is closed under addition and satisfies $RI\subseteq I$;
right ideals are defined symmetrically, and an *ideal* is both. In
Golan's convention ideals are thus proper, and $I\neq R$ is equivalent to
$1\notin I$; every left ideal contains $0$ (p. 65 of {cite}`Golan1999`). A
subset $A$ of $R$ is *subtractive* if $a\in A$ and $a+b\in A$ imply
$b\in A$, and *strong* if $a+b\in A$ implies $a,b\in A$
(p. 66 of {cite}`Golan1999`).
:::

:::{prf:example}
:label: ex-semiring-ideals

1. The subtractive ideals of $\mathbb{N}$ are the sets $k\mathbb{N}$
     with $k\neq1$ (the set $1\mathbb{N}=\mathbb{N}$ is not an ideal in Golan's
     convention), a result that Golan attributes to Noronha Galvão. The
     ideal $2\mathbb{N}$ is subtractive but not strong, since $3+5\in2\mathbb{N}$
     (Example 6.6 of {cite}`Golan1999`).
1. Not every ideal is subtractive: in the semiring $\{0,1,u\}$ in which
     both operations are idempotent and $1+u=u+1=u$, the ideal $\{0,u\}$ is
     not subtractive; Golan cites LaGrassa for this example
     (Example 6.4 of {cite}`Golan1999`).
1. No ideal of a ring is strong (Example 6.5 of {cite}`Golan1999`).
:::

:::{prf:definition} Congruences and the Bourne relation
:label: def-semiring-congruence

A *congruence* on a semiring $R$ is an equivalence relation $\rho$
such that $r\rho r'$ and $s\rho s'$ imply $(r+s)\rho(r'+s')$ and
$(rs)\rho(r's')$; it is *proper* if it is not the relation identifying
all elements, which happens exactly when $1$ is not congruent to $0$
(p. 95 of {cite}`Golan1999`). For a proper congruence the classes $r/\rho$ form
the *factor semiring* $R/\rho$ (p. 96 of {cite}`Golan1999`). An ideal $I$
defines the *Bourne relation*: $r\equiv_Ir'$ if $r+a=r'+a'$ for some
$a,a'\in I$; it is a congruence (pp. 78 and 95 of {cite}`Golan1999`), and when
it is proper, $R/I=R/{\equiv_I}$ is the *Bourne factor semiring*
(p. 97 of {cite}`Golan1999`). Unlike the case of rings, factor objects of
semirings are determined by congruences, not by ideals
(p. 95 of {cite}`Golan1999`).
:::

:::{prf:proposition}
:label: prop-subtractive-kernels

Let $I$ be an ideal of a semiring $R$.

1. The class $0/I$ of $0$ under the Bourne relation is, unless it is
     all of $R$, the smallest subtractive ideal containing $I$; in particular
     $I$ is subtractive if and only if $I=0/I$
     (Proposition 6.50 of {cite}`Golan1999`). The Bourne relations of $I$ and of
     $0/I$ coincide, so Bourne factor semirings may always be taken modulo
     subtractive ideals (p. 97 of {cite}`Golan1999`).
1. The ideal $I$ is the kernel $\{r:\gamma(r)=0\}$ of a morphism of
     semirings $\gamma$ if and only if it is subtractive
     (Proposition 10.11 of {cite}`Golan1999`).
:::

:::{prf:proof}
For (2): if $I=\ker\gamma$, $a\in I$ and $a+b\in I$, then
$0=\gamma(a+b)=\gamma(a)+\gamma(b)=\gamma(b)$, so $b\in I$. Conversely, if
$I$ is subtractive, let $\gamma\colon R\to R/I$ be the quotient map. Then
$I\subseteq\ker\gamma$, and if $\gamma(r)=0$ there are $a,a'\in I$ with
$r+a=0+a'\in I$, so $r\in I$ (Proposition 10.11 of {cite}`Golan1999`).
:::

:::{prf:definition} Semimodule
:label: def-semimodule

Let $R$ be a semiring. A *left $R$-semimodule* is a commutative monoid
$(M,+)$ with identity $0_M$ and a map $R\times M\to M$, $(r,m)\mapsto rm$,
such that $(rr')m=r(r'm)$, $r(m+m')=rm+rm'$, $(r+r')m=rm+r'm$, $1m=m$ and
$r0_M=0_M=0m$ for all $r,r'\in R$ and $m,m'\in M$
(p. 149 of {cite}`Golan1999`). A *subsemimodule* is a subset closed under
addition and scalar multiplication. A semimodule in which every element has
an additive inverse is an $R$-module (p. 150 of {cite}`Golan1999`).
:::

:::{prf:example}
:label: ex-semimodules

The $\mathbb{N}$-semimodules are exactly the commutative monoids, and every
semiring is an $\mathbb{N}$-semimodule (Example 14.3 of {cite}`Golan1999`). For
a semimodule $M$ and a set $A$, the functions $A\to M$ form a semimodule
under pointwise operations, and those of finite support a subsemimodule
(Example 14.4 of {cite}`Golan1999`). Over the semiring
$(\mathbb{R}\cup\{\infty\},\min,+)$, the functions $\mathbb{R}\to\mathbb{R}\cup\{\infty\}$
are a semimodule in which addition models the parallel composition of
signals and scalar multiplication their amplification
(Application 14.5 of {cite}`Golan1999`).
:::
