(sec-progression-free-sets)=
# Sets without three-term arithmetic progressions

A set of integers is progression-free if it contains no three numbers $a$, $a+d$, $a+2d$ with $d\neq0$. The largest size of a
progression-free subset of $\{0,1,\dots,n-1\}$ is denoted by $r_3(n)$. This page gives the elementary properties of these sets and of
these numbers, for commutative monoids in place of the integers. They are used to pass between integers, residue classes, and lattice points. The
growth of $r_3(n)$ is treated on [](#sec-corners-and-roth-theorem) and [](#sec-behrend-construction).

This page contains the following statements.

* {prf:ref}`def-progression-free`: progression-free sets.
* {prf:ref}`prop-progression-free`: subsets, products, and translates.
* {prf:ref}`prop-progression-free-freiman`: progression-free sets and Freiman homomorphisms.
* {prf:ref}`def-roth-number`: Roth numbers.
* {prf:ref}`prop-roth-number`: their basic properties.
* {prf:ref}`prop-roth-number-integers`: the Roth numbers of intervals of integers.
* {prf:ref}`prop-roth-number-residue-classes`: intervals of residue classes.

All monoids on this page are commutative and written additively. Freiman homomorphisms are defined in
{prf:ref}`def-freiman-homomorphism`. The number of elements of a finite set $A$ is denoted by $|A|$.

:::{prf:definition} Progression-free set
:label: def-progression-free

A subset $A$ of a commutative monoid is *progression-free* if $a=b=c$ for all $a,b,c\in A$ with $a+c=2b$.
:::

In an abelian group, $a+c=2b$ means that $b=a+d$ and $c=a+2d$ for $d=b-a$. So a set of integers is progression-free if and only if it
contains no arithmetic progression $a,a+d,a+2d$ with $d\neq0$. The elements $a$ and $c$ may be equal in the definition. This plays a role only if the
group has elements of order $2$. For example, in the group $(\mathbb{Z}/2\mathbb{Z})^n$ we have $a+a=2b$ for all $a$ and $b$, so a
progression-free set has at most one element.

:::{prf:proposition} Subsets, products, and translates
:label: prop-progression-free

1. Every subset of a progression-free set is progression-free. Sets with at most one element are progression-free.
1. Let $A_i$ be a progression-free subset of a commutative monoid $M_i$ for every element $i$ of a set $I$. Then
   $\prod_{i\in I}A_i$ is a progression-free subset of $\prod_{i\in I}M_i$.
1. Let $c$ be an element of a cancellative commutative monoid $M$. A subset $A$ of $M$ is progression-free if and only if $A+c$ is
   progression-free.
:::

:::{prf:proof}
(1) This holds by definition. (2) An equation $a+c=2b$ in the product holds in every coordinate. (3) The equations
$(a+c)+(a'+c)=2(b+c)$ and $a+a'=2b$ are equivalent, because $M$ is cancellative, and so are the equations $a+c=b+c$ and $a=b$.
:::

:::{prf:proposition} Progression-free sets and Freiman homomorphisms
:label: prop-progression-free-freiman

Let $A$ and $B$ be subsets of commutative monoids.

1. If there is an injective Freiman homomorphism $A\to B$ of order $2$ and $B$ is progression-free, then $A$ is progression-free.
1. If there is a Freiman isomorphism $A\to B$ of order $2$, then $A$ is progression-free if and only if $B$ is progression-free.
:::

:::{prf:proof}
(1) Let $f$ be the homomorphism and let $a,b,c\in A$ with $a+c=b+b$. Then $f(a)+f(c)=f(b)+f(b)$. So
$f(a)=f(b)=f(c)$, because $B$ is progression-free, and $a=b=c$. (2) We apply (1) to the isomorphism and to its inverse, which is a Freiman
isomorphism by {prf:ref}`prop-freiman-homomorphism`(1).
:::

:::{prf:definition} Roth number
:label: def-roth-number

Let $A$ be a finite subset of a commutative monoid. The *Roth number* $r_3(A)$ of $A$ is the largest number of elements of a
progression-free subset of $A$. For a natural number $n$, the Roth number of the set $\{0,1,\dots,n-1\}$ of natural numbers is denoted by
$r_3(n)$.
:::

:::{prf:proposition} Properties of Roth numbers
:label: prop-roth-number

Let $A$ and $B$ be finite subsets of commutative monoids.

1. We have $r_3(A)\leq|A|$, and equality holds if and only if $A$ is progression-free.
1. If $A$ and $B$ are subsets of the same monoid, then $r_3(A\cup B)\leq r_3(A)+r_3(B)$, and $r_3(A)\leq r_3(B)$ if $A\subseteq B$.
1. We have $r_3(A)\,r_3(B)\leq r_3(A\times B)$.
1. If there is a bijective Freiman homomorphism $A\to B$ of order $2$, then $r_3(B)\leq r_3(A)$. If there is a Freiman isomorphism $A\to B$ of
   order $2$, then $r_3(A)=r_3(B)$.
:::

:::{prf:proof}
(1) and the second assertion of (2) hold by definition.

(2) Let $C$ be a progression-free subset of $A\cup B$ with $r_3(A\cup B)$ elements. The sets $C\cap A$ and $C\cap B$ are progression-free by
{prf:ref}`prop-progression-free`(1). So $|C|\leq|C\cap A|+|C\cap B|\leq r_3(A)+r_3(B)$.

(3) If $C\subseteq A$ and $D\subseteq B$ are progression-free, then $C\times D$ is progression-free by
{prf:ref}`prop-progression-free`(2).

(4) Let $f$ be the homomorphism, let $D$ be a progression-free subset of $B$ with $r_3(B)$ elements, and let $C=f^{-1}(D)$. The restriction
$C\to D$ of $f$ is a bijective Freiman homomorphism of order $2$. So $C$ is progression-free by
{prf:ref}`prop-progression-free-freiman`(1), and $r_3(A)\geq|C|=|D|$. If $f$ is an isomorphism, we can apply this to its inverse too.
:::

:::{prf:proposition} Roth numbers of intervals
:label: prop-roth-number-integers

Let $m$ and $n$ be natural numbers.

1. We have $r_3(n)\leq n$, and $r_3(m)\leq r_3(n)$ if $m\leq n$.
1. Every set of $n$ consecutive natural numbers has the Roth number $r_3(n)$.
1. We have $r_3(m+n)\leq r_3(m)+r_3(n)$.
:::

:::{prf:proof}
(1) This follows from {prf:ref}`prop-roth-number`. (2) The set is a translate of $\{0,1,\dots,n-1\}$ in the monoid of the natural numbers. By
{prf:ref}`prop-progression-free`(3) the progression-free subsets of the two sets correspond to each other. (3) The set
$\{0,1,\dots,m+n-1\}$ is the union of $\{0,1,\dots,m-1\}$ and of a set of $n$ consecutive natural numbers. So this follows from (2) and from
{prf:ref}`prop-roth-number`(2).
:::

:::{prf:proposition} Intervals of residue classes
:label: prop-roth-number-residue-classes

Let $k<n$ be natural numbers, and let $\bar A$ be the set of the residue classes of $0,1,\dots,k-1$ modulo $n$. Then
$r_3(\bar A)\leq r_3(k)$. If $2k<n$, then $r_3(\bar A)=r_3(k)$.
:::

:::{prf:proof}
The map that sends an integer to its residue class gives a bijection from $\{0,1,\dots,k-1\}$ to $\bar A$, because $k<n$. It is a Freiman
homomorphism of every order by {prf:ref}`prop-freiman-homomorphism`(4). If $2k<n$, it is a Freiman isomorphism of order $2$ by
{prf:ref}`prop-freiman-no-wraparound`. So both assertions follow from {prf:ref}`prop-roth-number`(4).
:::

% history

Erdős and Turán asked in 1936 how large a set of integers without three terms in arithmetic progression can be. For the largest number $r(n)$ of elements
of such a subset of $\{1,\dots,n\}$ they noted the inequality of {prf:ref}`prop-roth-number-integers`(3) and proved that
$r(2n)\leq n$ for $n\geq8$. They considered it probable that $r(n)=o(n)$, and they report a conjecture of Szekeres, which says that
$r\bigl(\frac{3^k+1}{2}\bigr)=2^k$ {cite:p}`ErdosTuran1936`. The conjecture of Szekeres is false. This follows from a theorem of Salem and Spencer of 1942, by which $r(n)$ grows faster than
$n^\alpha$ for every $\alpha<1$. They called these sets progression-free {cite:p}`SalemSpencer1942`. That $r(n)=o(n)$ is Roth's theorem of 1953, which is treated on [](#sec-corners-and-roth-theorem) and
gave its name to the Roth numbers in Mathlib.

The definition for commutative monoids, with the condition $a+c=2b$, is the one of Mathlib. For sets of integers it is the usual one
(Section 2.4 of {cite}`Zhao2023`).

% formalisation-note

The results of this page are formalised in Mathlib by Yaël Dillies and Bhavik Mehta, in the file
`Mathlib/Combinatorics/Additive/AP/Three/Defs.lean`, for multiplicative and additive notation. The multiplicative sets are called sets without geometric
progressions of length three there.
