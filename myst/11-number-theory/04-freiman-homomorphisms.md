(sec-freiman-homomorphisms)=
# Freiman homomorphisms

A Freiman homomorphism of order $s$ is a map between subsets of abelian groups that preserves the equality of sums with $s$ summands. A
group homomorphism preserves all relations between the elements of a group, but a problem about the sums of a few elements of a
finite set concerns only relations with a bounded number of summands. Two sets between which there is a Freiman isomorphism of order
$2$, for example, have the same arithmetic progressions with three terms. So a finite set of integers can be replaced by a set of residue
classes modulo a sufficiently large number.

This page contains the following statements.

* {prf:ref}`def-freiman-homomorphism`: Freiman homomorphisms and Freiman isomorphisms.
* {prf:ref}`prop-freiman-homomorphism`: compositions, inverses, restrictions, sums, and products.
* {prf:ref}`prop-freiman-order`: the dependence on the order.
* {prf:ref}`prop-freiman-no-wraparound`: sets of integers with a small diameter and residue classes.
* {prf:ref}`ex-freiman-hom-not-iso`: a bijective Freiman homomorphism that is not a Freiman isomorphism.

All monoids on this page are commutative and written additively. A monoid is *cancellative* if $a+c=b+c$ implies $a=b$. For
example, abelian groups and the monoid $\mathbb{N}$ of the natural numbers $0,1,2,\dots$ are cancellative.

:::{prf:definition} Freiman homomorphism, Freiman isomorphism
:label: def-freiman-homomorphism

Let $M$ and $N$ be commutative monoids, let $A\subseteq M$ and $B\subseteq N$, and let $s$ be a natural number. A map $f:A\to B$ is a
*Freiman homomorphism of order $s$* if

$$
f(a_1)+\dots+f(a_s)=f(a'_1)+\dots+f(a'_s)
$$

for all elements $a_1,\dots,a_s,a'_1,\dots,a'_s$ of $A$ such that $a_1+\dots+a_s=a'_1+\dots+a'_s$. It is a
*Freiman isomorphism of order $s$* if it is bijective and the two equations are equivalent for all these elements.
:::

So a Freiman isomorphism of order $s$ is a bijective Freiman homomorphism of order $s$ whose inverse is a Freiman homomorphism of order
$s$. A map $f$ is a Freiman homomorphism of order $2$ if and only if $f(a)+f(b)=f(c)+f(d)$ for all $a,b,c,d\in A$ with $a+b=c+d$.
Every map is a Freiman homomorphism of the orders $0$ and $1$, so only the orders $s\geq2$ are of interest.

:::{prf:proposition} Properties of Freiman homomorphisms
:label: prop-freiman-homomorphism

Let $M$, $N$, and $P$ be commutative monoids, let $A\subseteq M$, $B\subseteq N$, and $C\subseteq P$, and let $s$ be a natural number.

1. If $f:A\to B$ and $g:B\to C$ are Freiman homomorphisms of order $s$, then so is $g\circ f$. If $f$ and $g$ are Freiman
   isomorphisms of order $s$, then so are $g\circ f$ and $f^{-1}$.
1. Let $A'\subseteq A$. If $f:A\to B$ is a Freiman homomorphism of order $s$, then so is its restriction $A'\to B$. If $f$ is a Freiman
   isomorphism of order $s$, then so is the map $A'\to f(A')$ given by $f$.
1. Constant maps are Freiman homomorphisms of order $s$. If $f,g:A\to N$ are Freiman homomorphisms of order $s$, then so is $f+g$. If
   $N$ is a group, then $-f$ and $f-g$ are Freiman homomorphisms of order $s$ too.
1. If $\varphi:M\to N$ is a homomorphism of monoids, then its restriction to $A$ is a Freiman homomorphism of order $s$. If $\varphi$ is
   an isomorphism, then the map $A\to\varphi(A)$ given by $\varphi$ is a Freiman isomorphism of order $s$.
1. Let $f:A\to B$ and $f':A'\to B'$ be Freiman homomorphisms of order $s$, where $A'$ and $B'$ are subsets of commutative monoids too.
   Then the map $f\times f':A\times A'\to B\times B'$ is a Freiman homomorphism of order $s$. If $f$ and $f'$ are Freiman isomorphisms of order
   $s$, then so is $f\times f'$.
:::

:::{prf:proof}
(1), (2), and (5) follow from the definition, because sums in a product of monoids are formed in each coordinate.

(3) The sum of $s$ values of a constant map does not depend on the arguments. The other assertions follow if one adds or subtracts the equations
for $f$ and $g$.

(4) We have $\varphi(a_1)+\dots+\varphi(a_s)=\varphi(a_1+\dots+a_s)$. If $\varphi$ is an isomorphism, the same argument applies to
$\varphi^{-1}$.
:::

For example, let $c$ be an element of an abelian group $M$. The translation $a\mapsto a+c$ is the sum of the identity and a constant map, and
its inverse is a translation too. So for every subset $A$ of $M$ it gives a Freiman isomorphism $A\to A+c$ of every order.

:::{prf:proposition} Dependence on the order
:label: prop-freiman-order

Let $M$ and $N$ be commutative monoids, let $A\subseteq M$ and $B\subseteq N$, and let $r\leq s$ be natural numbers.

1. If $N$ is cancellative, then every Freiman homomorphism $A\to B$ of order $s$ is a Freiman homomorphism of order $r$.
1. If $M$ and $N$ are cancellative, then every Freiman isomorphism $A\to B$ of order $s$ is a Freiman isomorphism of order $r$.
:::

:::{prf:proof}
(1) Let $a_1,\dots,a_r,a'_1,\dots,a'_r$ be elements of $A$ with $a_1+\dots+a_r=a'_1+\dots+a'_r$. The case $r=0$ is trivial, so let
$r\geq1$. We add $s-r$ copies of $a_1$ to both sides and obtain an equation between sums of $s$ elements of $A$. So

$$
f(a_1)+\dots+f(a_r)+(s-r)f(a_1)=f(a'_1)+\dots+f(a'_r)+(s-r)f(a_1),
$$

and we can cancel $(s-r)f(a_1)$.

(2) We apply (1) to the map and to its inverse.
:::

:::{prf:proposition} Integers and residue classes
:label: prop-freiman-no-wraparound

Let $s$ and $n$ be positive integers, and let $A$ be a set of integers such that $s|a-a'|<n$ for all $a,a'\in A$. Let $\bar A$ be the set of the
residue classes modulo $n$ of the elements of $A$. Then the map $A\to\bar A$ that sends every integer to its residue class is a Freiman isomorphism of
order $s$. In particular, this holds for $A=\{0,1,\dots,k\}$ if $k$ is a natural number with $sk<n$.
:::

:::{prf:proof}
The map is a Freiman homomorphism of order $s$ by {prf:ref}`prop-freiman-homomorphism`(4), and it is surjective. Let
$a_1,\dots,a_s,a'_1,\dots,a'_s$ be elements of $A$ such that the difference

$$
(a_1+\dots+a_s)-(a'_1+\dots+a'_s)=(a_1-a'_1)+\dots+(a_s-a'_s)
$$

is divisible by $n$. Each of the $s$ summands on the right has an absolute value less than $\frac ns$. So the difference has an absolute value less
than $n$, and it is $0$. If the classes of $a$ and $a'$ are equal, we can take $a_i=a$ and $a'_i=a'$ for all $i$. Then
$s(a-a')=0$ and $a=a'$, so the map is injective.
:::

:::{prf:example} A bijective Freiman homomorphism
:label: ex-freiman-hom-not-iso

Let $n$ be a positive integer. The map $\{0,1\}^n\to(\mathbb{Z}/2\mathbb{Z})^n$ that sends every coordinate to its residue class is bijective. It is the
restriction of a homomorphism $\mathbb{Z}^n\to(\mathbb{Z}/2\mathbb{Z})^n$, so it is a Freiman homomorphism of every order by
{prf:ref}`prop-freiman-homomorphism`. But it is not a Freiman isomorphism of order $2$, because $1+1=0+0$ holds in $\mathbb{Z}/2\mathbb{Z}$ and not
in $\mathbb{Z}$.
:::

% history

The notion is named after Freiman, who proved a theorem on the structure of the sets of integers with small sumsets
(Section 7.1 of {cite}`Zhao2023`). Zhao presents it as a notion of
isomorphism that is adapted to additive problems: two sets are regarded as the same if there is a bijection between them that preserves the solutions of the
equation $x_1+\dots+x_s=y_1+\dots+y_s$ (Section 7.6 of {cite}`Zhao2023`). We have not looked for the first use of the notion.

This page follows Zhao, who considers subsets of abelian groups and orders $s\geq2$. The form for commutative monoids, which includes sets of natural
numbers without a detour, is the one of Mathlib.

% formalisation-note

Freiman homomorphisms are formalised in Mathlib by Yaël Dillies and Bhavik Mehta, in the file
`Mathlib/Combinatorics/Additive/FreimanHom.lean`. {prf:ref}`prop-freiman-no-wraparound` is stated there for the sets
$\{0,1,\dots,k\}$.
