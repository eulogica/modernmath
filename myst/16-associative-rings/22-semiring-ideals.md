(sec-semiring-ideals)=
# Ideals, congruences, and semimodules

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
right ideals are defined symmetrically, and an *ideal* is both.
Ideals are thus proper here, unlike the ideals of rings in the usual convention, and $I\neq R$ is equivalent to
$1\notin I$; every left ideal contains $0$. A
subset $A$ of $R$ is *subtractive* if $a\in A$ and $a+b\in A$ imply
$b\in A$, and *strong* if $a+b\in A$ implies $a,b\in A$.
:::

:::{prf:example}
:label: ex-semiring-ideals

1. The subtractive ideals of $\mathbb{N}$ are the sets $k\mathbb{N}$
     with $k\neq1$ (the set $1\mathbb{N}=\mathbb{N}$ is not proper). The
     ideal $2\mathbb{N}$ is subtractive but not strong, since $3+5\in2\mathbb{N}$.
1. Not every ideal is subtractive: in the semiring $\{0,1,u\}$ in which
     both operations are idempotent and $1+u=u+1=u$, the ideal $\{0,u\}$ is
     not subtractive.
1. No ideal of a ring is strong.
:::

:::{prf:definition} Congruences and the Bourne relation
:label: def-semiring-congruence

A *congruence* on a semiring $R$ is an equivalence relation $\rho$
such that $r\rho r'$ and $s\rho s'$ imply $(r+s)\rho(r'+s')$ and
$(rs)\rho(r's')$; it is *proper* if it is not the relation identifying
all elements, which happens exactly when $1$ is not congruent to $0$. For a proper congruence the classes $r/\rho$ form
the *factor semiring* $R/\rho$. An ideal $I$
defines the *Bourne relation*: $r\equiv_Ir'$ if $r+a=r'+a'$ for some
$a,a'\in I$; it is a congruence, and when
it is proper, $R/I=R/{\equiv_I}$ is the *Bourne factor semiring*. Unlike the case of rings, factor objects of
semirings are determined by congruences, not by ideals.
:::

:::{prf:proposition}
:label: prop-subtractive-kernels

Let $I$ be an ideal of a semiring $R$.

1. The class $0/I$ of $0$ under the Bourne relation is, unless it is
     all of $R$, the smallest subtractive ideal containing $I$; in particular
     $I$ is subtractive if and only if $I=0/I$. The Bourne relations of $I$ and of
     $0/I$ coincide, so Bourne factor semirings may always be taken modulo
     subtractive ideals.
1. The ideal $I$ is the kernel $\{r:\gamma(r)=0\}$ of a morphism of
     semirings $\gamma$ if and only if it is subtractive.
:::

:::{prf:proof}
For (2): if $I=\ker\gamma$, $a\in I$, and $a+b\in I$, then
$0=\gamma(a+b)=\gamma(a)+\gamma(b)=\gamma(b)$, so $b\in I$. Conversely, if
$I$ is subtractive, let $\gamma\colon R\to R/I$ be the quotient map. Then
$I\subseteq\ker\gamma$, and if $\gamma(r)=0$ there are $a,a'\in I$ with
$r+a=0+a'\in I$, so $r\in I$.
:::

:::{prf:definition} Semimodule
:label: def-semimodule

Let $R$ be a semiring. A *left $R$-semimodule* is a commutative monoid
$(M,+)$ with identity $0_M$ and a map $R\times M\to M$, $(r,m)\mapsto rm$,
such that $(rr')m=r(r'm)$, $r(m+m')=rm+rm'$, $(r+r')m=rm+r'm$, $1m=m$, and
$r0_M=0_M=0m$ for all $r,r'\in R$ and $m,m'\in M$. A *subsemimodule* is a subset closed under
addition and scalar multiplication. A semimodule in which every element has
an additive inverse is an $R$-module.
:::

:::{prf:example}
:label: ex-semimodules

The $\mathbb{N}$-semimodules are exactly the commutative monoids, and every
semiring is an $\mathbb{N}$-semimodule. For
a semimodule $M$ and a set $A$, the functions $A\to M$ form a semimodule
under pointwise operations, and those of finite support a subsemimodule. Over the semiring
$(\mathbb{R}\cup\{\infty\},\min,+)$, the functions $\mathbb{R}\to\mathbb{R}\cup\{\infty\}$
are a semimodule in which addition models the parallel composition of
signals and scalar multiplication their amplification.
:::

% history

Vandiver, who introduced semirings in 1934 ([](#sec-semirings)), studied systems that arise from
the natural numbers by identifying two of them. Golan takes from Vandiver's paper of 1939
{cite:p}`Vandiver1939` a family of congruences on $\mathbb{N}$ of this kind (Example 8.10 of
{cite}`Golan1999`); they come from no ideal. The congruence defined by an ideal bears the name
of Bourne, whose papers of 1951 and 1952 treat the Jacobson radical of a semiring
{cite:p}`Bourne1951` and the homomorphism theorem for semirings {cite:p}`Bourne1952`. There is
also a coarser congruence defined by an ideal, named after Iizuka, in which $r+a+s=r'+a'+s$ is
required for some elements $a,a'$ of the ideal and some element $s$ of the semiring (p. 78 of
{cite}`Golan1999`).

The subtractive ideals of $\mathbb{N}$ were determined by Noronha Galvão, in a paper of 1978 on
the congruences of $\mathbb{N}$ {cite:p}`NoronhaGalvao1978Congruence`; another paper of the same
year is devoted to the ideals {cite:p}`NoronhaGalvao1978`. The semiring with three elements in
{prf:ref}`ex-semiring-ideals` is from the thesis of LaGrassa of 1995 (Example 6.4 of
{cite}`Golan1999`).

The text follows Golan's book {cite:p}`Golan1999`, where ideals are proper by definition and
semirings have $1\neq0$. The example of signals at the end is one of the applications given
there. For its analysis Golan refers to the book of Baccelli, Cohen, Olsder, and Quadrat of 1992
(Application 14.5 of {cite}`Golan1999`).
