(sec-heyting-algebras)=
# Heyting algebras

A Heyting algebra is a lattice with a least and a greatest element in which, for any two
elements, there is a largest element whose meet with the first lies below the second;
Heyting algebras are to intuitionistic propositional logic what Boolean algebras are to
classical logic. That largest element is the implication $a\to b$, and the negation of $a$
is $\neg a=a\to0$. For example, the open subsets of a topological space $X$ form a
Heyting algebra, in which $U\to V$ is the interior of $(X\setminus U)\cup V$ and $\neg U$
is the interior of $X\setminus U$. In the open subsets of the real line, the negation of
the set $U$ of positive numbers is the set of negative numbers, so that the join
$U\vee\neg U=\mathbb{R}\setminus\{0\}$ is not the whole line: the law of excluded middle
fails. Every Boolean algebra is a Heyting algebra, with $a\to b=\neg a\vee b$, and a
Heyting algebra is a Boolean algebra exactly when $\neg\neg a=a$ for every element $a$.

This entry recalls lattices, Boolean algebras, ideals and filters
({prf:ref}`def-lattice`) and defines Heyting algebras
({prf:ref}`def-heyting-algebra`). It gives the rules of computation of the
implication, among them that a Heyting algebra is a distributive lattice
({prf:ref}`prop-heyting-rules`), shows that Heyting algebras are defined by
identities ({prf:ref}`prop-heyting-equational`) and gives the rules of the negation
({prf:ref}`prop-pseudocomplement-rules`). It shows that a complete lattice is a
Heyting algebra exactly when meets distribute over arbitrary joins
({prf:ref}`prop-complete-heyting`), gives examples, among them a bounded
distributive lattice that is not a Heyting algebra ({prf:ref}`ex-heyting-algebras`),
and characterises the Boolean algebras among the Heyting algebras
({prf:ref}`prop-boolean-heyting`). It defines the homomorphisms of Heyting algebras
({prf:ref}`def-heyting-homomorphism`) and proves that the regular elements, those
with $\neg\neg a=a$, form a Boolean algebra onto which $a\mapsto\neg\neg a$ is a
homomorphism ({prf:ref}`thm-regular-elements`). It proves Stone's theorem on prime
ideals of distributive lattices ({prf:ref}`thm-prime-ideal`) and derives that a Boolean
algebra has enough homomorphisms to the two-element Boolean algebra
({prf:ref}`cor-boolean-two-valued`). Finally it defines the intuitionistic
propositional calculus and its valuations in Heyting algebras
({prf:ref}`def-intuitionistic-calculus`), states its completeness theorem
({prf:ref}`thm-intuitionistic-completeness`), shows that the law of excluded middle and
the law of double negation are not derivable in it ({prf:ref}`ex-excluded-middle`), and
proves Glivenko's theorem: a formula is a classical tautology exactly when its double
negation is derivable in the intuitionistic propositional calculus
({prf:ref}`thm-glivenko`). {prf:ref}`rem-heyting-history` gives the origins of the
subject.

Partially ordered sets and chains are as in {prf:ref}`def-chain-partial-order`,
complete lattices as in {prf:ref}`def-transfinite-iteration`, and Zorn's lemma is
{prf:ref}`thm-zorn-lemma`. The least and the greatest element of a lattice, when they
exist, are written $0$ and $1$; they are the $\bot$ and $\top$ of
{prf:ref}`def-transfinite-iteration`. The interior $\operatorname{int}A$ of a subset
$A$ of a topological space is the union of the open sets contained in $A$. Mathlib writes
$\bot$, $\top$, $a\sqcap b$ and $a\sqcup b$ for $0$, $1$, $a\wedge b$ and $a\vee b$; it
calls $a\to b$ the Heyting implication of $a$ and $b$, and $\neg a$ the complement of $a$,
written $a^{c}$.

:::{prf:definition} Lattices, Boolean algebras, ideals and filters
:label: def-lattice

A *lattice* is a partially ordered set $L$ in which any two elements $a,b$ have a
least upper bound $a\vee b$, their *join*, and a greatest lower bound $a\wedge b$,
their *meet*. It is *bounded* if it has a least element $0$ and a greatest
element $1$, and *distributive* if $a\wedge(b\vee c)=(a\wedge b)\vee(a\wedge c)$ for
all $a,b,c\in L$. In a bounded lattice, a *complement* of an element $a$ is an
element $b$ with $a\wedge b=0$ and $a\vee b=1$. A *Boolean algebra* is a bounded
distributive lattice in which every element has a complement
(Section I.7, pp. 49–50 of {cite}`MacLaneMoerdijk1992`). The two-element Boolean algebra
$\mathbf{2}=\{0,1\}$ has $0<1$. A *homomorphism of bounded lattices* is a map
$f\colon L\to M$ between bounded lattices with $f(a\wedge b)=f(a)\wedge f(b)$,
$f(a\vee b)=f(a)\vee f(b)$, $f(0)=0$ and $f(1)=1$ for all $a,b\in L$.

An *ideal* of a lattice $L$ is a nonempty subset $I$ of $L$ such that $a\vee b\in I$
for all $a,b\in I$, and $x\in I$ whenever $x\leq a$ and $a\in I$. It is *proper* if
$I\neq L$, *prime* if it is proper and $a\wedge b\in I$ implies $a\in I$ or $b\in I$,
and *maximal* if it is proper and no proper ideal contains it properly. A
*filter* of $L$ is a nonempty subset $F$ of $L$ such that $a\wedge b\in F$ for all
$a,b\in F$, and $x\in F$ whenever $a\leq x$ and $a\in F$
(Section I.3, pp. 22–24 of {cite}`Gratzer2003`).
:::

:::{prf:definition} Heyting algebra
:label: def-heyting-algebra

A *Heyting algebra* is a bounded lattice $H$ in which, for all $a,b\in H$, the set
of the elements $c$ with $c\wedge a\leq b$ has a greatest element. This element is
written $a\to b$ and called the *implication* of $a$ and $b$, or the
pseudocomplement of $a$ relative to $b$. As $c\wedge a\leq(a\to b)\wedge a\leq b$ when
$c\leq a\to b$, it is characterised by
$$
c\leq a\to b\quad\Longleftrightarrow\quad c\wedge a\leq b\qquad(a,b,c\in H).
$$
The *negation*, or *pseudocomplement*, of $a$ is $\neg a=a\to0$, the greatest
element $c$ with $c\wedge a=0$ (Section I.8, (1), (8) and (9),
pp. 50–53 of {cite}`MacLaneMoerdijk1992`). A *complete Heyting algebra* is a Heyting algebra
that is a complete lattice (Section I.8, pp. 56–57 of {cite}`MacLaneMoerdijk1992`).
:::

:::{prf:proposition} Rules of the implication
:label: prop-heyting-rules

Let $H$ be a Heyting algebra and let $a,b,c\in H$.

1. $H$ is a distributive lattice.
1. $a\wedge(a\to b)=a\wedge b$ and $b\leq a\to b$.
1. $a\to b=1$ if and only if $a\leq b$. In particular $a\to a=1$, $a\to1=1$ and
   $0\to a=1$. Moreover $1\to a=a$.
1. If $b\leq c$, then $a\to b\leq a\to c$ and $c\to a\leq b\to a$.
1. $a\to(b\wedge c)=(a\to b)\wedge(a\to c)$ and $(a\vee b)\to c=(a\to c)\wedge(b\to c)$.
1. $a\to(b\to c)=(a\wedge b)\to c$.
Items (1), (2), (5) and (6), the second part of (4), and the rules $a\to a=1$,
$a\to1=1$ and $1\to a=a$ are in (Section I.8, (1)–(7), (12) and (13),
pp. 50–54 of {cite}`MacLaneMoerdijk1992`).
:::

:::{prf:proof}
(1) In every lattice $(a\wedge b)\vee(a\wedge c)\leq a\wedge(b\vee c)$. Let
$d=(a\wedge b)\vee(a\wedge c)$. As $b\wedge a\leq d$ and $c\wedge a\leq d$, we have
$b\leq a\to d$ and $c\leq a\to d$, so $b\vee c\leq a\to d$, that is,
$(b\vee c)\wedge a\leq d$.

(2) Taking $c=a\to b$ in the characterisation of $a\to b$ gives $(a\to b)\wedge a\leq b$,
so $a\wedge(a\to b)\leq a\wedge b$. Conversely $(a\wedge b)\wedge a\leq b$ gives
$a\wedge b\leq a\to b$, and $a\wedge b\leq a$. As $b\wedge a\leq b$, also $b\leq a\to b$.

(3) We have $1\leq a\to b$ if and only if $1\wedge a=a\leq b$. Hence $a\to a=1$,
$a\to1=1$ and $0\to a=1$. For every $c$, $c\leq1\to a$ if and only if $c\wedge1=c\leq a$;
so $1\to a=a$.

(4) If $b\leq c$, then $(a\to b)\wedge a\leq b\leq c$, so $a\to b\leq a\to c$; and
$(c\to a)\wedge b\leq(c\to a)\wedge c\leq a$ by (2), so $c\to a\leq b\to a$.

(5) For every $d\in H$, $d\leq a\to(b\wedge c)$ if and only if $d\wedge a\leq b\wedge c$,
that is, $d\wedge a\leq b$ and $d\wedge a\leq c$, that is, $d\leq a\to b$ and
$d\leq a\to c$, that is, $d\leq(a\to b)\wedge(a\to c)$. By (1),
$d\leq(a\vee b)\to c$ if and only if $(d\wedge a)\vee(d\wedge b)=d\wedge(a\vee b)\leq c$,
that is, $d\wedge a\leq c$ and $d\wedge b\leq c$, that is,
$d\leq(a\to c)\wedge(b\to c)$. Two elements with the same lower bounds are equal.

(6) For every $d\in H$, $d\leq a\to(b\to c)$ if and only if $d\wedge a\leq b\to c$, that
is, $d\wedge a\wedge b\leq c$, that is, $d\leq(a\wedge b)\to c$.
:::

:::{prf:proposition} Heyting algebras by identities
:label: prop-heyting-equational

Let $L$ be a bounded lattice and let $\to$ be a binary operation on $L$. Then $L$ is a
Heyting algebra with implication $\to$ if and only if, for all $x,y,z\in L$,
$$
x\to x=1,\qquad x\wedge(x\to y)=x\wedge y,\qquad y\wedge(x\to y)=y,
$$
$$
x\to(y\wedge z)=(x\to y)\wedge(x\to z).
$$
This is Section I.8, Proposition 3, p. 54 of {cite}`MacLaneMoerdijk1992`. As bounded
lattices are defined by identities in $\wedge$, $\vee$, $0$ and $1$
(Section I.7, (1), p. 49 of {cite}`MacLaneMoerdijk1992`), the Heyting algebras, with the
operations $\wedge$, $\vee$, $\to$, $0$ and $1$, are defined by identities.
:::

:::{prf:proof}
If $L$ is a Heyting algebra, the identities are
{prf:ref}`prop-heyting-rules`(3), (2) and (5); the third holds because
$y\leq x\to y$. Conversely, suppose that the identities hold and let $x,y,z\in L$. If
$z\leq x\to y$, then $z\wedge x\leq(x\to y)\wedge x=x\wedge y\leq y$. The operation
$x\to(\cdot)$ is monotone: if $a\leq b$, then
$x\to a=x\to(a\wedge b)=(x\to a)\wedge(x\to b)\leq x\to b$. Moreover
$x\to(z\wedge x)=(x\to z)\wedge(x\to x)=x\to z$. So, if $z\wedge x\leq y$, then
$z=z\wedge(x\to z)\leq x\to z=x\to(z\wedge x)\leq x\to y$. Hence $z\leq x\to y$ if and only
if $z\wedge x\leq y$: the element $x\to y$ is the greatest $c$ with $c\wedge x\leq y$.
:::

:::{prf:proposition} Rules of the negation
:label: prop-pseudocomplement-rules

Let $H$ be a Heyting algebra and let $a,b\in H$.

1. $b\leq\neg a$ if and only if $a\wedge b=0$. In particular $a\wedge\neg a=0$,
   $\neg0=1$, $\neg1=0$ and $\neg a\leq a\to b$.
1. $a\leq\neg\neg a$; if $a\leq b$, then $\neg b\leq\neg a$; and
   $\neg\neg\neg a=\neg a$.
1. $\neg(a\vee b)=\neg a\wedge\neg b$ and $\neg a\vee\neg b\leq\neg(a\wedge b)$.
1. $\neg\neg(a\wedge b)=\neg\neg a\wedge\neg\neg b$ and
   $\neg\neg(a\to b)=\neg\neg a\to\neg\neg b$.
The equivalence in (1), item (2), and the first parts of (3) and (4) are
Section I.8, (9), Proposition 1 and the proof of Proposition 4,
pp. 53–55 of {cite}`MacLaneMoerdijk1992`.
:::

:::{prf:proof}
(1) We have $b\leq\neg a=a\to0$ if and only if $b\wedge a\leq0$, that is, $a\wedge b=0$.
Taking $b=\neg a$ gives $a\wedge\neg a=0$. By
{prf:ref}`prop-heyting-rules`(3), $\neg0=0\to0=1$ and $\neg1=1\to0=0$. As
$\neg a\wedge a=0\leq b$, we have $\neg a\leq a\to b$.

(2) By (1), $a\wedge\neg a=0$ gives $a\leq\neg\neg a$. If $a\leq b$, then
$a\wedge\neg b\leq b\wedge\neg b=0$, so $\neg b\leq\neg a$ by (1). The first claim applied
to $\neg a$ gives $\neg a\leq\neg\neg\neg a$, and the second applied to $a\leq\neg\neg a$
gives $\neg\neg\neg a\leq\neg a$.

(3) By {prf:ref}`prop-heyting-rules`(5),
$\neg(a\vee b)=(a\vee b)\to0=(a\to0)\wedge(b\to0)=\neg a\wedge\neg b$. By (2),
$\neg a\leq\neg(a\wedge b)$ and $\neg b\leq\neg(a\wedge b)$.

(4) By (2), $\neg\neg(a\wedge b)$ is below $\neg\neg a$ and $\neg\neg b$. Conversely, by
(1) and $\neg\neg\neg x=\neg x$, the inequality
$\neg\neg a\wedge\neg\neg b\leq\neg\neg(a\wedge b)$ holds if and only if
$\neg\neg a\wedge\neg\neg b\wedge\neg(a\wedge b)=0$, that is,
$\neg\neg b\wedge\neg(a\wedge b)\leq\neg a$, that is,
$\neg\neg b\wedge\neg(a\wedge b)\wedge a=0$, that is,
$\neg(a\wedge b)\wedge a\leq\neg b$, that is, $\neg(a\wedge b)\wedge a\wedge b=0$; and the
last equation holds by (1).

For the implication, $(a\to b)\wedge a\leq b$ by {prf:ref}`prop-heyting-rules`(2),
so by the first part and (2),
$\neg\neg(a\to b)\wedge\neg\neg a=\neg\neg((a\to b)\wedge a)\leq\neg\neg b$, that is,
$\neg\neg(a\to b)\leq\neg\neg a\to\neg\neg b$. Conversely, let
$c=\neg\neg a\to\neg\neg b$. As $b\leq a\to b$ by {prf:ref}`prop-heyting-rules`(2)
and $\neg a\leq a\to b$ by (1), (2) gives $\neg(a\to b)\leq\neg b$ and
$\neg(a\to b)\leq\neg\neg a$. Since $c\wedge\neg\neg a\leq\neg\neg b$, it follows that
$c\wedge\neg(a\to b)\leq c\wedge\neg\neg a\wedge\neg b\leq\neg\neg b\wedge\neg b=0$, and
$c\leq\neg\neg(a\to b)$ by (1).
:::

:::{prf:proposition} Complete Heyting algebras
:label: prop-complete-heyting

A complete lattice $L$ is a Heyting algebra if and only if
$$
a\wedge\bigvee S=\bigvee\{a\wedge s:s\in S\}\qquad\text{for all }a\in L\text{ and all
}S\subseteq L.
$$
In that case $a\to b=\bigvee\{c\in L:c\wedge a\leq b\}$ for all $a,b\in L$
(Section 3.4, (3.1) and (3.2), p. 77 of {cite}`Avigad2023`). That a complete lattice with this
distributive law is a Heyting algebra is also Section I.8,
p. 51 of {cite}`MacLaneMoerdijk1992`.
:::

:::{prf:proof}
Suppose that $L$ is a Heyting algebra, and let $a\in L$, $S\subseteq L$ and
$d=\bigvee\{a\wedge s:s\in S\}$. Then $d\leq a\wedge\bigvee S$, since
$a\wedge s\leq a\wedge\bigvee S$ for every $s\in S$. For every $s\in S$,
$s\wedge a\leq d$, so $s\leq a\to d$; hence $\bigvee S\leq a\to d$, that is,
$\bigvee S\wedge a\leq d$.

Conversely, suppose that the law holds, let $a,b\in L$ and let
$c_0=\bigvee\{c\in L:c\wedge a\leq b\}$. By the law,
$c_0\wedge a=\bigvee\{c\wedge a:c\wedge a\leq b\}\leq b$, so $c_0$ is the greatest element
$c$ with $c\wedge a\leq b$. As $L$ is a complete lattice, it is a bounded lattice, so it is
a Heyting algebra with $a\to b=c_0$.
:::

:::{prf:example} Heyting algebras
:label: ex-heyting-algebras

1. A chain with a least and a greatest element is a Heyting algebra, with $a\to b=1$
   if $a\leq b$ and $a\to b=b$ if $b<a$. Thus $\neg0=1$, and $\neg a=0$ for $a\neq0$.
1. The open subsets of a topological space $X$, ordered by inclusion, form a complete
   Heyting algebra, in which the join of a set of open sets is their union,
   $U\wedge V=U\cap V$, and
   $$
   U\to V=\operatorname{int}\bigl((X\setminus U)\cup V\bigr),\qquad
   \neg U=\operatorname{int}(X\setminus U)
   $$
   (Section I.8, pp. 51 and 53 of {cite}`MacLaneMoerdijk1992`).
1. Every nonempty finite distributive lattice is a complete Heyting algebra.
1. Let $L$ be the set whose elements are the finite subsets of $\mathbb{N}$ and
   $\mathbb{N}$ itself, ordered by inclusion. Then $L$ is a bounded distributive lattice,
   with $a\wedge b=a\cap b$ and $a\vee b=a\cup b$, but not a Heyting algebra: the element
   $\{0\}$ has no negation.
:::

:::{prf:proof}
(1) A chain is a lattice with $a\wedge b=\min(a,b)$ and $a\vee b=\max(a,b)$. If
$a\leq b$, then $c\wedge a\leq a\leq b$ for every $c$, so the greatest such $c$ is $1$.
If $b<a$, then $\min(c,a)\leq b$ if and only if $c\leq b$, so the greatest such $c$ is $b$.
Hence $\neg0=0\to0=1$, and $\neg a=a\to0=0$ for $a\neq0$, since then $0<a$.

(2) The open subsets of $X$ form a complete lattice: the join of a set $S$ of open sets is
$\bigcup S$, and its meet is the interior of $\bigcap S$, the largest open set contained in
every member of $S$; the meet of two open sets is their intersection. For sets,
$U\cap\bigcup S=\bigcup\{U\cap W:W\in S\}$, so by
{prf:ref}`prop-complete-heyting` the open sets form a Heyting algebra with
$U\to V=\bigcup\{W:W\text{ open},\ W\cap U\subseteq V\}$. An open set $W$ satisfies
$W\cap U\subseteq V$ if and only if $W\subseteq(X\setminus U)\cup V$, so $U\to V$ is the
union of the open subsets of $(X\setminus U)\cup V$, which is its interior. For
$V=\emptyset$ this gives $\neg U=\operatorname{int}(X\setminus U)$.

(3) Let $L$ be a nonempty finite distributive lattice. Every nonempty subset of $L$ is
finite, so it has a join and a meet, obtained by joining or meeting its elements one at a
time. The join of all elements of $L$ is a greatest element $1$, and their meet a least
element $0$, which is the join of the empty set and the meet of $L$. So $L$ is a complete
lattice. For $a\in L$ and $S\subseteq L$, the law
$a\wedge\bigvee S=\bigvee\{a\wedge s:s\in S\}$ holds for $S=\emptyset$, as both sides are
$0$, and follows from the distributive law by induction on the number of elements of $S$
otherwise. By {prf:ref}`prop-complete-heyting`, $L$ is a Heyting algebra.

(4) The union and the intersection of two elements of $L$ are in $L$, so $L$ is a lattice
with $a\wedge b=a\cap b$ and $a\vee b=a\cup b$, distributive since intersection distributes
over union, with $0=\emptyset$ and $1=\mathbb{N}$. An element $c$ of $L$ satisfies
$c\cap\{0\}=\emptyset$ if and only if $c$ is a finite set that does not contain $0$, as
$\mathbb{N}$ contains $0$. Among these there is no greatest: if $c$ is one of them and $m$
is larger than every element of $c$ and than $0$, then $c\cup\{m\}$ is another one,
larger than $c$. So the set of the $c\in L$ with $c\wedge\{0\}\leq0$ has no greatest
element, and $L$ is not a Heyting algebra.
:::

:::{prf:proposition} Boolean algebras among Heyting algebras
:label: prop-boolean-heyting

Complements, Boolean algebras and Heyting algebras are related as follows.

1. In a bounded distributive lattice an element has at most one complement. In a
   Boolean algebra, $\neg a$ denotes the complement of $a$.
1. A Boolean algebra $B$ is a Heyting algebra, with $a\to b=\neg a\vee b$ for all
   $a,b\in B$; its negation $a\to0$ is the complement $\neg a$.
1. In a Heyting algebra, if $b$ is a complement of $a$, then $b=\neg a$.
1. For a Heyting algebra $H$ the following are equivalent: (i) $H$ is a Boolean
   algebra; (ii) $\neg\neg a=a$ for every $a\in H$; (iii) $a\vee\neg a=1$ for every
   $a\in H$.
1. A homomorphism of bounded lattices $f\colon B\to C$ between Boolean algebras
   satisfies $f(\neg a)=\neg f(a)$ and $f(a\to b)=f(a)\to f(b)$ for all $a,b\in B$.
Item (1) is Section I.7, p. 50 of {cite}`MacLaneMoerdijk1992`, item (2) is
Section I.8, p. 51 of {cite}`MacLaneMoerdijk1992`, item (3) is Section I.8,
Proposition 2, p. 54 of {cite}`MacLaneMoerdijk1992`, item (4) is Section I.8, Proposition 4,
p. 55 of {cite}`MacLaneMoerdijk1992`, and the first part of (5) is Section I.6, Exercise 6,
p. 65 of {cite}`Gratzer2003`.
:::

:::{prf:proof}
(1) Let $b$ and $c$ be complements of $a$. Then
$b=b\wedge(a\vee c)=(b\wedge a)\vee(b\wedge c)=(a\wedge c)\vee(b\wedge c)
=(a\vee b)\wedge c=c$.

(2) Let $a,b,c\in B$. If $c\leq\neg a\vee b$, then
$c\wedge a\leq(\neg a\vee b)\wedge a=(\neg a\wedge a)\vee(b\wedge a)\leq b$. If
$c\wedge a\leq b$, then $c=c\wedge(a\vee\neg a)=(c\wedge a)\vee(c\wedge\neg a)\leq
b\vee\neg a$. So $\neg a\vee b$ is the greatest $c$ with $c\wedge a\leq b$, and
$a\to0=\neg a\vee0=\neg a$.

(3) If $a\wedge b=0$ and $a\vee b=1$, then $b\leq\neg a$ by
{prf:ref}`prop-pseudocomplement-rules`(1), and, since $H$ is distributive by
{prf:ref}`prop-heyting-rules`(1),
$\neg a=\neg a\wedge(a\vee b)=(\neg a\wedge a)\vee(\neg a\wedge b)=\neg a\wedge b\leq b$.

(4) (i)$\Rightarrow$(ii): the implication of $H$ is determined by its order, so by (2)
the negation $\neg a$ of $H$ is the complement of $a$. Then $a$ is a complement of
$\neg a$, and $a=\neg\neg a$ by (3). (ii)$\Rightarrow$(iii): by
{prf:ref}`prop-pseudocomplement-rules`(3) and (1),
$\neg(a\vee\neg a)=\neg a\wedge\neg\neg a=0$, so
$a\vee\neg a=\neg\neg(a\vee\neg a)=\neg0=1$. (iii)$\Rightarrow$(i): as $a\wedge\neg a=0$,
$\neg a$ is a complement of $a$; and $H$ is a bounded distributive lattice by
{prf:ref}`prop-heyting-rules`(1).

(5) We have $f(a)\wedge f(\neg a)=f(a\wedge\neg a)=f(0)=0$ and
$f(a)\vee f(\neg a)=f(1)=1$, so $f(\neg a)$ is a complement of $f(a)$, and
$f(\neg a)=\neg f(a)$ by (1). By (2),
$f(a\to b)=f(\neg a\vee b)=\neg f(a)\vee f(b)=f(a)\to f(b)$.
:::

:::{prf:definition} Homomorphisms of Heyting algebras
:label: def-heyting-homomorphism

A *homomorphism* of Heyting algebras is a map $f\colon H\to K$ between Heyting
algebras such that $f(a\wedge b)=f(a)\wedge f(b)$, $f(a\vee b)=f(a)\vee f(b)$, $f(0)=0$ and
$f(a\to b)=f(a)\to f(b)$ for all $a,b\in H$. By
{prf:ref}`prop-heyting-rules`(3), it then satisfies
$f(1)=f(0\to0)=f(0)\to f(0)=1$ and $f(\neg a)=f(a\to0)=f(a)\to0=\neg f(a)$.
:::

:::{prf:theorem} Regular elements
:label: thm-regular-elements

Let $H$ be a Heyting algebra, and let $R(H)=\{a\in H:\neg\neg a=a\}$ be the set of its
*regular* elements.

1. $R(H)=\{\neg a:a\in H\}$. It contains $0$ and $1$ and is closed under $\wedge$,
   $\to$ and $\neg$.
1. With the order of $H$, $R(H)$ is a Boolean algebra. The meet of $a,b\in R(H)$ in
   $R(H)$ is $a\wedge b$, their join in $R(H)$ is $\neg\neg(a\vee b)=\neg(\neg a\wedge\neg
   b)$, the complement of $a$ in $R(H)$ is $\neg a$, and the implication of $R(H)$ is the
   restriction of that of $H$.
1. The map $r\colon H\to R(H)$, $r(a)=\neg\neg a$, is a surjective homomorphism of
   Heyting algebras, and $r(a)$ is the least element of $R(H)$ greater than or equal to
   $a$.
For a meet-semilattice $L$ in which every element $a$ has a pseudocomplement $a^*$,
Grätzer proves that the set $\{a^*:a\in L\}$, ordered as in $L$, is a Boolean lattice
in which the join of $a$ and $b$ is $(a^*\wedge b^*)^*$ (Section I.6, Theorem 4,
pp. 63–65 of {cite}`Gratzer2003`), and that this join is $(a\vee b)^{**}$ when $L$ is a lattice
(Section I.6, Exercise 9, p. 66 of {cite}`Gratzer2003`).
:::

:::{prf:proof}
(1) An element $a$ of $R(H)$ is the negation of $\neg a$, and $\neg\neg(\neg a)=\neg a$
by {prf:ref}`prop-pseudocomplement-rules`(2). By
{prf:ref}`prop-pseudocomplement-rules`(1), $\neg\neg0=\neg1=0$ and
$\neg\neg1=\neg0=1$. For $a,b\in R(H)$, {prf:ref}`prop-pseudocomplement-rules`(4)
gives $\neg\neg(a\wedge b)=\neg\neg a\wedge\neg\neg b=a\wedge b$ and
$\neg\neg(a\to b)=\neg\neg a\to\neg\neg b=a\to b$. The set $R(H)$ is closed under $\neg$
by its first description.

(2) For $a,b\in R(H)$, the element $a\wedge b$ of $R(H)$ is their greatest lower bound in
$R(H)$. Let $j=\neg\neg(a\vee b)$, an element of $R(H)$ by (1). By
{prf:ref}`prop-pseudocomplement-rules`(2), $a,b\leq a\vee b\leq j$, and if
$c\in R(H)$ satisfies $a,b\leq c$, then $a\vee b\leq c$ and $j\leq\neg\neg c=c$. So $j$
is the least upper bound of $a$ and $b$ in $R(H)$, and
$j=\neg(\neg a\wedge\neg b)$ by {prf:ref}`prop-pseudocomplement-rules`(3). As
$0,1\in R(H)$, $R(H)$ is a bounded lattice. For $a,b,c\in R(H)$, $c\leq a\to b$ if and
only if $c\wedge a\leq b$, and $a\to b\in R(H)$ by (1); so $R(H)$ is a Heyting algebra
whose implication is the restriction of that of $H$, and whose negation is
$a\to0=\neg a$. Since $\neg\neg a=a$ for every $a\in R(H)$, $R(H)$ is a Boolean algebra by
{prf:ref}`prop-boolean-heyting`(4), and by {prf:ref}`prop-boolean-heyting`(3)
the complement of $a$ in $R(H)$ is its negation $\neg a$.

(3) For $a\in H$, $r(a)\in R(H)$ by (1) and $a\leq\neg\neg a$; if $c\in R(H)$ and
$a\leq c$, then $\neg\neg a\leq\neg\neg c=c$ by
{prf:ref}`prop-pseudocomplement-rules`(2). The map $r$ is surjective since $r(a)=a$
for $a\in R(H)$. By {prf:ref}`prop-pseudocomplement-rules`(4) and (2),
$r(a\wedge b)=r(a)\wedge r(b)$ and $r(a\to b)=r(a)\to r(b)$, which are the meet and the
implication of $r(a)$ and $r(b)$ in $R(H)$; and $r(0)=0$. By
{prf:ref}`prop-pseudocomplement-rules`(3) and (2),
$\neg(\neg\neg a\vee\neg\neg b)=\neg\neg\neg a\wedge\neg\neg\neg b=\neg a\wedge\neg
b=\neg(a\vee b)$, so the join of $r(a)$ and $r(b)$ in $R(H)$ is
$\neg\neg(\neg\neg a\vee\neg\neg b)=\neg\neg(a\vee b)=r(a\vee b)$.
:::

:::{prf:theorem} Prime ideal theorem for distributive lattices
:label: thm-prime-ideal

Let $L$ be a distributive lattice, and let $I$ be an ideal and $F$ a filter of $L$ with
$I\cap F=\emptyset$. Then there is a prime ideal $P$ of $L$ with $I\subseteq P$ and
$P\cap F=\emptyset$ (Section II.1, Theorem 15, p. 84 of {cite}`Gratzer2003`).
:::

:::{prf:proof}
Let $\mathcal{F}$ be the set of the ideals of $L$ that contain $I$ and are disjoint from
$F$. It contains $I$. The union $M$ of a nonempty chain $\mathcal{C}$ of $\mathcal{F}$ is
in $\mathcal{F}$: it is nonempty, contains $I$ and is disjoint from $F$; if $a,b\in M$,
then $a\in X$ and $b\in Y$ for some $X,Y\in\mathcal{C}$, and if, say, $X\subseteq Y$, then
$a\vee b\in Y\subseteq M$; and if $x\leq a\in M$, then $x\in M$. By
{prf:ref}`thm-zorn-lemma`(2), $I$ is contained in a maximal element $P$ of
$\mathcal{F}$. As $F$ is nonempty and disjoint from $P$, $P$ is proper.

Suppose that $P$ is not prime: there are $a,b\notin P$ with $a\wedge b\in P$. The set
$J_a=\{x\in L:x\leq p\vee a\text{ for some }p\in P\}$ is an ideal: if $x\leq p\vee a$ and
$y\leq q\vee a$ with $p,q\in P$, then $x\vee y\leq(p\vee q)\vee a$. It contains $P$ and
$a$, so it contains $I$ and properly contains $P$; by the maximality of $P$ it meets $F$.
So there are $p\in P$ and $f\in F$ with $f\leq p\vee a$, and then $p\vee a\in F$.
Likewise $q\vee b\in F$ for some $q\in P$. Hence $x=(p\vee a)\wedge(q\vee b)\in F$. By
distributivity $x=(p\wedge q)\vee(p\wedge b)\vee(a\wedge q)\vee(a\wedge b)$, and each of
the four terms is below an element of $P$, namely $p$, $p$, $q$ and $a\wedge b$; so
$x\leq p\vee q\vee(a\wedge b)\in P$ and $x\in P$, contradicting $P\cap F=\emptyset$.
:::

:::{prf:corollary} Prime ideals of Boolean algebras
:label: cor-boolean-two-valued

Let $B$ be a Boolean algebra, with $\neg a$ the complement of $a\in B$.

1. A proper ideal $P$ of $B$ is prime if and only if $a\in P$ or $\neg a\in P$ for
   every $a\in B$. Every prime ideal of $B$ is maximal.
1. If $P$ is a prime ideal of $B$, the map $h\colon B\to\mathbf{2}$ with $h(a)=0$ for
   $a\in P$ and $h(a)=1$ for $a\notin P$ is a homomorphism of bounded lattices, and
   $h(\neg a)=\neg h(a)$ and $h(a\to b)=h(a)\to h(b)$ for all $a,b\in B$.
1. For every $b\in B$ with $b\neq1$ there is a homomorphism of bounded lattices
   $h\colon B\to\mathbf{2}$ with $h(b)=0$.
Grätzer shows that every prime ideal of a Boolean algebra is maximal (Section II.1,
proof of Theorem 22, p. 86 of {cite}`Gratzer2003`), that an ideal $I$ of a lattice $L$ is prime if and
only if $I=\varphi^{-1}(0)$ for a lattice homomorphism $\varphi$ of $L$ onto $\mathbf{2}$
(Section I.3, Lemma 5, p. 24 of {cite}`Gratzer2003`), and that an ideal $I$ of a distributive
lattice is contained in a prime ideal that does not contain a given element $a\notin I$
(Section II.1, Corollary 16, p. 85 of {cite}`Gratzer2003`).
:::

:::{prf:proof}
(1) An ideal $P$ contains $0$, as it is nonempty and closed downwards. If $P$ is prime,
then $a\wedge\neg a=0\in P$ gives $a\in P$ or $\neg a\in P$. Conversely, let $P$ be a
proper ideal with this property, and suppose that $a\wedge b\in P$ but $a,b\notin P$.
Then $\neg a,\neg b\in P$, so $\neg a\vee\neg b\in P$. By
{prf:ref}`prop-pseudocomplement-rules`(3) and
{prf:ref}`prop-boolean-heyting`(4),
$\neg(\neg a\vee\neg b)=\neg\neg a\wedge\neg\neg b=a\wedge b$, so
$\neg a\vee\neg b=\neg\neg(\neg a\vee\neg b)=\neg(a\wedge b)$, and
$1=(a\wedge b)\vee\neg(a\wedge b)\in P$; then $P=B$, a contradiction. Let $P$ be prime
and $J$ an ideal with $P\subsetneq J$, and let $a\in J\setminus P$. Then $\neg a\in P$, so
$1=a\vee\neg a\in J$ and $J=B$. So $P$ is maximal.

(2) As $P$ is proper and closed downwards, $1\notin P$, and $0\in P$; so $h(0)=0$ and
$h(1)=1$. If $a,b\in P$, then $a\vee b\in P$; if $a\notin P$ or $b\notin P$, then
$a\vee b\notin P$, since $a,b\leq a\vee b$. So $h(a\vee b)=h(a)\vee h(b)$. If $a\in P$ or
$b\in P$, then $a\wedge b\in P$; if $a,b\notin P$, then $a\wedge b\notin P$, as $P$ is
prime. So $h(a\wedge b)=h(a)\wedge h(b)$. The rest is
{prf:ref}`prop-boolean-heyting`(5), since $\mathbf{2}$ is a Boolean algebra.

(3) The set $I=\{x\in B:x\leq b\}$ is an ideal and $\{1\}$ is a filter, disjoint from $I$
since $b\neq1$. By {prf:ref}`thm-prime-ideal` there is a prime ideal $P$ with $b\in P$,
and the map $h$ of (2) satisfies $h(b)=0$.
:::

:::{prf:definition} Intuitionistic propositional calculus
:label: def-intuitionistic-calculus

Fix a countably infinite set of *propositional variables*. The *formulas* are
built from the variables with the binary connectives $\to$, $\vee$ and $\wedge$ and the
unary connective $\neg$: every variable is a formula, and if $\alpha$ and $\beta$ are
formulas, so are $(\alpha\to\beta)$, $(\alpha\vee\beta)$, $(\alpha\wedge\beta)$ and
$\neg\alpha$. The *axioms* of the *intuitionistic propositional calculus* are
the formulas of the following forms, for all formulas $\alpha$, $\beta$ and $\gamma$
(outer brackets omitted):
$$
\begin{array}{ll}
\text{(A1)} & \alpha\to(\beta\to\alpha),\\
\text{(A2)} & (\alpha\to(\beta\to\gamma))\to((\alpha\to\beta)\to(\alpha\to\gamma)),\\
\text{(A3)} & \alpha\to(\alpha\vee\beta),\\
\text{(A4)} & \beta\to(\alpha\vee\beta),\\
\text{(A5)} & (\alpha\to\gamma)\to((\beta\to\gamma)\to((\alpha\vee\beta)\to\gamma)),\\
\text{(A6)} & (\alpha\wedge\beta)\to\alpha,\\
\text{(A7)} & (\alpha\wedge\beta)\to\beta,\\
\text{(A8)} & (\alpha\to\beta)\to((\alpha\to\gamma)\to(\alpha\to(\beta\wedge\gamma))),\\
\text{(A9)} & (\alpha\to\neg\beta)\to(\beta\to\neg\alpha),\\
\text{(A10)} & \neg(\alpha\to\alpha)\to\beta.
\end{array}
$$
A formula is *derivable* if it belongs to the least set of formulas that contains the
axioms and contains $\beta$ whenever it contains $\alpha$ and $\alpha\to\beta$, a closure
condition called the rule of modus ponens (Sections X.1 and XI.7, pp. 236 and 263–264 of {cite}`Rasiowa1974`).

A *valuation* in a Heyting algebra $H$ is a map $v$ from the set of variables to
$H$; it extends to all formulas by $v(\alpha\to\beta)=v(\alpha)\to v(\beta)$,
$v(\alpha\vee\beta)=v(\alpha)\vee v(\beta)$, $v(\alpha\wedge\beta)=v(\alpha)\wedge
v(\beta)$ and $v(\neg\alpha)=\neg v(\alpha)$. A formula $\alpha$ is *valid* in $H$
if $v(\alpha)=1$ for every valuation $v$ in $H$, and *intuitionistically valid* if
it is valid in every Heyting algebra (Section XI.8, p. 265 of {cite}`Rasiowa1974`). It is a
*classical tautology* if it is valid in the two-element Boolean algebra $\mathbf{2}$,
which is a Heyting algebra by {prf:ref}`prop-boolean-heyting`(2); Rasiowa calls
such formulas semantically valid (Section XIII.2, pp. 314–315 of {cite}`Rasiowa1974`).
:::

:::{prf:theorem} Completeness of the intuitionistic propositional calculus
:label: thm-intuitionistic-completeness

For every formula $\alpha$ the following are equivalent:

1. $\alpha$ is derivable in the intuitionistic propositional calculus;
1. $\alpha$ is intuitionistically valid;
1. $\alpha$ is valid in the Heyting algebra of the open subsets of every topological
   space;
1. $\alpha$ is valid in every Heyting algebra with at most $2^{2^r}$ elements, where
   $r$ is the number of subformulas of $\alpha$.
This is Chapter XI, 8.2, pp. 265–266 of {cite}`Rasiowa1974`; see also
Theorem 3.4.4 of {cite}`Avigad2023` for a calculus of natural deduction.
:::

:::{prf:proof}
(1)$\Rightarrow$(2). Let $v$ be a valuation in a Heyting algebra $H$. By
{prf:ref}`prop-heyting-rules`(3), $v(\alpha\to\beta)=1$ if and only if
$v(\alpha)\leq v(\beta)$; and $x\leq y\to z$ if and only if $x\wedge y\leq z$. Write
$a=v(\alpha)$, $b=v(\beta)$ and $c=v(\gamma)$. Every axiom has the value $1$:
(A1) $a\leq b\to a$ by {prf:ref}`prop-heyting-rules`(2). (A2) It suffices that
$(a\to(b\to c))\wedge(a\to b)\wedge a\leq c$; by
{prf:ref}`prop-heyting-rules`(2), $(a\to(b\to c))\wedge a\leq b\to c$ and
$(a\to b)\wedge a\leq b$, so the left side is below $(b\to c)\wedge b\leq c$. (A3), (A4),
(A6) and (A7) hold since $a,b\leq a\vee b$ and $a\wedge b\leq a,b$. (A5) and (A8) reduce to
$(a\to c)\wedge(b\to c)\leq(a\vee b)\to c$ and $(a\to b)\wedge(a\to c)\leq a\to(b\wedge
c)$, which hold with equality by {prf:ref}`prop-heyting-rules`(5). (A9) It suffices
that $(a\to\neg b)\wedge b\leq\neg a$, that is, by
{prf:ref}`prop-pseudocomplement-rules`(1), $(a\to\neg b)\wedge b\wedge a=0$; and
$(a\to\neg b)\wedge a\wedge b\leq\neg b\wedge b=0$. (A10) $\neg(a\to a)=\neg1=0\leq b$, by
{prf:ref}`prop-heyting-rules`(3) and {prf:ref}`prop-pseudocomplement-rules`(1).
If $v(\alpha)=1$ and $v(\alpha\to\beta)=1$, then $1=v(\alpha)\leq v(\beta)$. So the
formulas with the value $1$ under every valuation in every Heyting algebra include the
axioms and are closed under modus ponens, hence include every derivable formula.

(2)$\Rightarrow$(3) and (2)$\Rightarrow$(4): the open subsets of a topological space form
a Heyting algebra by {prf:ref}`ex-heyting-algebras`(2).

That (3) implies (1) and that (4) implies (1) is Chapter XI, 8.2 of {cite}`Rasiowa1974`.
Rasiowa derives (1) from (3) through her representation theorem for Heyting algebras and
the canonical valuation in the algebra of the calculus, under which the value of a formula
is $1$ only when the formula is derivable; she leaves to the reader the proof that (4)
implies (1).
:::

:::{prf:example} Excluded middle and double negation
:label: ex-excluded-middle

Let $p$ be a propositional variable and let $H$ be the Heyting algebra of the open subsets
of $\mathbb{R}$.

1. The formulas $p\vee\neg p$ and $\neg\neg p\to p$ are classical tautologies, but they
   are not derivable in the intuitionistic propositional calculus: the valuation in $H$
   with $v(p)=(0,\infty)$ gives $v(p\vee\neg p)=\mathbb{R}\setminus\{0\}$, and the
   valuation in $H$ with $v(p)=\mathbb{R}\setminus\{0\}$ gives
   $v(\neg\neg p\to p)=\mathbb{R}\setminus\{0\}$.
1. The open sets $(0,\infty)$ and $(-\infty,0)$ are regular elements of $H$. Their join
   in $H$ is $\mathbb{R}\setminus\{0\}$, which is not regular, and their join in $R(H)$ is
   $\mathbb{R}$. So $R(H)$ is not a sublattice of $H$, and $H$ is not a Boolean algebra.
That $p\vee\neg p$ is not derivable, with the first valuation, is Section XI.7,
pp. 264–265 of {cite}`Rasiowa1974`; both formulas are in the list of non-derivable formulas of
Chapter XI, Exercise 1, p. 274 of {cite}`Rasiowa1974`.
:::

:::{prf:proof}
(1) In $\mathbf{2}$, $\neg0=1$ and $\neg1=0$, so $x\vee\neg x=1$ and $\neg\neg x\to x=x\to
x=1$ for $x\in\{0,1\}$: both formulas are classical tautologies. In $H$, by
{prf:ref}`ex-heyting-algebras`(2), $\neg(0,\infty)=\operatorname{int}(-\infty,0]
=(-\infty,0)$, so $v(p\vee\neg p)=(0,\infty)\cup(-\infty,0)=\mathbb{R}\setminus\{0\}$.
Next $\neg(\mathbb{R}\setminus\{0\})=\operatorname{int}\{0\}=\emptyset$, so
$\neg\neg(\mathbb{R}\setminus\{0\})=\mathbb{R}$, and
$v(\neg\neg p\to p)=\mathbb{R}\to(\mathbb{R}\setminus\{0\})
=\operatorname{int}(\mathbb{R}\setminus\{0\})=\mathbb{R}\setminus\{0\}$. Neither value is
$1=\mathbb{R}$, so neither formula is derivable, by
{prf:ref}`thm-intuitionistic-completeness`.

(2) We have $\neg(0,\infty)=(-\infty,0)$ and $\neg(-\infty,0)=\operatorname{int}[0,\infty)
=(0,\infty)$, so both sets are regular. Their join in $H$ is their union
$\mathbb{R}\setminus\{0\}$, and $\neg\neg(\mathbb{R}\setminus\{0\})=\mathbb{R}$ by (1); so
it is not regular, and their join in $R(H)$ is $\mathbb{R}$ by
{prf:ref}`thm-regular-elements`(2). As
$\neg\neg(\mathbb{R}\setminus\{0\})\neq\mathbb{R}\setminus\{0\}$, $H$ is not a Boolean
algebra by {prf:ref}`prop-boolean-heyting`(4).
:::

:::{prf:theorem} Glivenko's theorem
:label: thm-glivenko

A formula $\alpha$ is a classical tautology if and only if $\neg\neg\alpha$ is derivable
in the intuitionistic propositional calculus (Chapter XI, Exercise 5,
p. 274 of {cite}`Rasiowa1974`); see also Corollary 2.7.10 of {cite}`Avigad2023` for a calculus of
natural deduction.
:::

:::{prf:proof}
If $f\colon H\to K$ is a homomorphism of Heyting algebras and $v$ is a valuation in $H$,
then the valuation $f\circ v$ in $K$, defined on the variables, satisfies
$(f\circ v)(\beta)=f(v(\beta))$ for every formula $\beta$, by induction on $\beta$, since
$f$ preserves $\to$, $\vee$, $\wedge$ and $\neg$ ({prf:ref}`def-heyting-homomorphism`).

Suppose that $\neg\neg\alpha$ is derivable, and let $v$ be a valuation in $\mathbf{2}$. By
{prf:ref}`thm-intuitionistic-completeness`, $v(\neg\neg\alpha)=1$; as
$\neg\neg x=x$ in the Boolean algebra $\mathbf{2}$, by
{prf:ref}`prop-boolean-heyting`(4), $v(\alpha)=1$. So $\alpha$ is a classical
tautology.

Conversely, suppose that $\alpha$ is a classical tautology. Let $v$ be a valuation in a
Heyting algebra $H$, let $r\colon H\to R(H)$ be the homomorphism of
{prf:ref}`thm-regular-elements`(3), and let $w=r\circ v$, a valuation in the Heyting
algebra $R(H)$; then $w(\beta)=r(v(\beta))$ for every formula $\beta$. Suppose that
$w(\alpha)\neq1$. By {prf:ref}`thm-regular-elements`(2), $R(H)$ is a Boolean algebra,
so by {prf:ref}`cor-boolean-two-valued`(3) there is a homomorphism of bounded lattices
$h\colon R(H)\to\mathbf{2}$ with $h(w(\alpha))=0$. By
{prf:ref}`prop-boolean-heyting`(5) it preserves $\to$ and $\neg$, so it is a
homomorphism of Heyting algebras, and the valuation $u=h\circ w$ in $\mathbf{2}$ satisfies
$u(\alpha)=h(w(\alpha))=0$, which contradicts the assumption on $\alpha$. Hence
$w(\alpha)=1$, that is, $v(\neg\neg\alpha)=\neg\neg v(\alpha)=r(v(\alpha))=1$. As $H$ and
$v$ are arbitrary, $\neg\neg\alpha$ is intuitionistically valid, and it is derivable by
{prf:ref}`thm-intuitionistic-completeness`.
:::

:::{prf:remark} Origins
:label: rem-heyting-history

Mac Lane and Moerdijk write that, as observed first by Stone and Tarski, the algebra of
the open sets of a space is not Boolean but follows the rules of the intuitionistic
propositional calculus, and that such an algebra is called a Heyting algebra because these
rules were first formulated explicitly by Heyting (Prologue,
p. 5 of {cite}`MacLaneMoerdijk1992`); they also call Heyting algebras Brouwerian lattices
(Section I.8, p. 50 of {cite}`MacLaneMoerdijk1992`). Grätzer writes that relatively
pseudocomplemented distributive lattices, often called Heyting algebras, arise from
nonclassical logic and were first investigated by Skolem about 1920 (Chapter II,
Further Topics and References, p. 165 of {cite}`Gratzer2003`). He also writes that the theorem that
the pseudocomplements of a pseudocomplemented meet-semilattice form a Boolean lattice, of
which {prf:ref}`thm-regular-elements`(2) is a case, was proved for complete distributive
lattices by Glivenko in 1929 and first published in full generality by Frink in 1962
(Section I.6, p. 64 of {cite}`Gratzer2003`). Rasiowa calls Heyting algebras pseudo-Boolean
algebras, and writes that they are also called Heyting algebras or pseudocomplemented
lattices and are dual to the Brouwerian algebras studied by McKinsey and Tarski
(Chapter IV, p. 52 of {cite}`Rasiowa1974`). She credits Mostowski with the observation that the
axioms (A1) to (A9) together with (A10) axiomatise the intuitionistic propositional
calculus (Section XI.7, p. 264, footnote 15 of {cite}`Rasiowa1974`), and refers for
{prf:ref}`thm-intuitionistic-completeness` to Tarski and to McKinsey and Tarski
(p. 265, footnote 17 of {cite}`Rasiowa1974`), and for {prf:ref}`thm-glivenko` to Glivenko
and Tarski (p. 274, footnote 26 of {cite}`Rasiowa1974`).
:::

% formalisation-note

The statements of this entry about lattices and Heyting algebras are formalised in
Mathlib, in the files `Mathlib/Order/Heyting/Basic.lean`,
`Mathlib/Order/Heyting/Regular.lean`, `Mathlib/Order/Heyting/Hom.lean` and
`Mathlib/Order/Hom/BoundedLattice.lean` (by Yaël Dillies),
`Mathlib/Order/Defs/Lattice.lean`, `Mathlib/Order/BoundedOrder/Basic.lean`
and `Mathlib/Order/Disjoint.lean` (by Johannes Hölzl),
`Mathlib/Order/BooleanAlgebra/Defs.lean` and
`Mathlib/Order/BooleanAlgebra/Basic.lean` (by Johannes Hölzl and Bryan Gin-ge
Chen), `Mathlib/Order/CompleteBooleanAlgebra.lean` (by Johannes Hölzl and Yaël
Dillies), `Mathlib/Data/Fintype/Order.lean` (by Peter Nelson and Yaël Dillies),
`Mathlib/Topology/Sets/Opens.lean` (by Johannes Hölzl, Mario Carneiro and Floris
van Doorn), `Mathlib/Order/Ideal.lean` (by David Wärn),
`Mathlib/Order/PFilter.lean` (by Mathieu Guay-Paquet),
`Mathlib/Order/PrimeIdeal.lean` (by Noam Atar) and
`Mathlib/Order/PrimeSeparator.lean` (by Sam van Gool). Mathlib's Heyting algebras
carry their negation as part of the structure, equal to $a\to0$, and Mathlib makes the
regular elements a Boolean algebra without bundling $a\mapsto\neg\neg a$ as a
homomorphism of Heyting algebras. Mathlib has no intuitionistic propositional calculus
with valuations in Heyting algebras: its tactic `itauto`, in
`Mathlib/Tactic/ITauto.lean` (by Mario Carneiro), proves the intuitionistic
propositional tautologies of Lean's own logic. {prf:ref}`def-intuitionistic-calculus`,
{prf:ref}`thm-intuitionistic-completeness`, {prf:ref}`ex-excluded-middle` and
{prf:ref}`thm-glivenko` are therefore not formalised.
