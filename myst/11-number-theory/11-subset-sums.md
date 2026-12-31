(sec-subset-sums)=
# Subset sums and dissociated sets

A subset sum of a set $A$ in an abelian group is the sum of the elements of a finite subset of $A$. A set of $n$ elements has at most $2^n$
subset sums. If the elements are positive real numbers, there are at least $\binom{n+1}2+1$ of them. The sets for which all
subset sums are different are called dissociated. They are similar to the linearly independent sets of linear algebra, but
only the coefficients $-1$, $0$, and $1$ are allowed.

This page contains the following statements.

- {prf:ref}`def-subset-sum`: subset sums.
- {prf:ref}`prop-subset-sum`: simple properties.
- {prf:ref}`thm-subset-sums-positive`: the number of subset sums of positive elements.
- {prf:ref}`def-dissociated-set`: dissociated sets.
- {prf:ref}`ex-subset-sums`: the first $n$ positive integers and the first $n$ powers of two.
- {prf:ref}`prop-dissociated-set`: properties of dissociated sets.
- {prf:ref}`def-one-span`: the $1$-span of a finite set.
- {prf:ref}`thm-maximal-dissociated-set`: maximal dissociated subsets.
- {prf:ref}`lem-dissociated-randomisation`: averages over dissociated sets of characters.

Abelian groups are written additively. The number of elements of a finite set $A$ is denoted by $|A|$. The sum over the empty set is $0$.

:::{prf:definition} Subset sums
:label: def-subset-sum

Let $A$ be a finite subset of an abelian group. A *subset sum* of $A$ is an element of the form $\sum_{b\in B}b$ with
$B\subseteq A$. The set of
all subset sums of $A$ is denoted by $\Sigma(A)$.
:::

:::{prf:proposition} Subset sums
:label: prop-subset-sum

Let $A$ and $B$ be finite subsets of an abelian group.

1. We have $0\in\Sigma(A)$ and $A\subseteq\Sigma(A)$.
1. If $A\subseteq B$, then $\Sigma(A)\subseteq\Sigma(B)$.
1. We have $\Sigma(A\setminus\{0\})=\Sigma(A)$.
1. If $a\notin A$, then $a+\Sigma(A)\subseteq\Sigma(A\cup\{a\})$.
:::

:::{prf:proof}
(1) These are the sums over the empty set and over the sets with one element.

(2) Every subset of $A$ is a subset of $B$.

(3) A sum does not change if we omit the summand $0$.

(4) If $B'\subseteq A$, then $a+\sum_{b\in B'}b$ is the sum over the set $B'\cup\{a\}$.
:::

:::{prf:theorem} Subset sums of positive elements
:label: thm-subset-sums-positive

Let $A$ be a finite subset of a linearly ordered abelian group, for example of $\mathbb{Z}$ or $\mathbb{R}$.

1. If all elements of $A$ are positive, then $|\Sigma(A)|\geq\binom{|A|+1}2+1$.
1. If no element of $A$ is negative, then $|\Sigma(A)|\geq\binom{|A|}2+1$.
:::

:::{prf:proof}
(1) We use induction on $n=|A|$. If $A$ is empty, then $\Sigma(A)=\{0\}$. Let $n\geq1$, let $a$ be the largest element of $A$, and let
$A'=A\setminus\{a\}$. By {prf:ref}`prop-subset-sum` the sets $\{0\}\cup A'$ and $a+\Sigma(A')$ are contained in $\Sigma(A)$.
The elements of the
first one are smaller than $a$. The elements of the second one are at least $a$, because no element of $\Sigma(A')$ is negative. So
the two sets
are disjoint, and

$$
|\Sigma(A)|\geq n+|\Sigma(A')|\geq n+\binom n2+1=\binom{n+1}2+1.
$$

(2) The set $A\setminus\{0\}$ has at least $|A|-1$ elements, and they are positive. By {prf:ref}`prop-subset-sum` (3) it has the same
subset sums as $A$. So the assertion follows from (1).
:::

:::{prf:definition} Dissociated set
:label: def-dissociated-set

A subset $S$ of an abelian group is called *dissociated* if $\sum_{t\in T}t\neq\sum_{u\in U}u$ for all finite subsets $T\neq U$ of $S$.
:::

Another name of the dissociated sets is *quasi-independent sets*; compare {prf:ref}`prop-height-independent-sets`(1). It is used in harmonic
analysis, where the quasi-independent sets of characters are examples of Sidon sets ({prf:ref}`prop-dissociated-sets-are-sidon` on
[](#sec-sidon-sets-harmonic-analysis)). The word *dissociate* has another meaning there; see {prf:ref}`rem-degrees-of-independence`.

:::{prf:example} Subset sums of integers
:label: ex-subset-sums

Let $n\geq1$ be an integer.

1. The subset sums of $\{1,2,\dots,n\}$ are the integers from $0$ to $\binom{n+1}2$. So the bound of
   {prf:ref}`thm-subset-sums-positive` (1) is attained.
1. The set $\{1,2,4,\dots,2^{n-1}\}$ is dissociated. Its subset sums are the integers from $0$ to $2^n-1$.
:::

:::{prf:proof}
(1) All subset sums lie between $0$ and $1+2+\dots+n=\binom{n+1}2$, and by {prf:ref}`thm-subset-sums-positive` (1) there are at least
$\binom{n+1}2+1$ of them.

(2) Every integer from $0$ to $2^n-1$ is a sum of different powers of two among $1,2,\dots,2^{n-1}$, by its binary expansion. Since the
set has only $2^n$ subsets, different subsets have different sums.
:::

:::{prf:proposition} Dissociated sets
:label: prop-dissociated-set

Let $S$ be a subset of an abelian group $G$.

1. The empty set is dissociated, and subsets of dissociated sets are dissociated. For $a\in G$ the set $\{a\}$ is dissociated if
   and only if
   $a\neq0$.
1. The set $S$ is not dissociated if and only if it has two disjoint finite subsets $T\neq U$ with $\sum_{t\in T}t=\sum_{u\in U}u$.
1. The set $S$ is not dissociated if and only if there are a nonempty finite set $F\subseteq S$ and numbers
   $\varepsilon_s\in\{-1,1\}$ for $s\in F$ with
   $\sum_{s\in F}\varepsilon_ss=0$.
1. If $f\colon G\to G'$ is an isomorphism of abelian groups, then $S$ is dissociated if and only if $f(S)$ is dissociated. In
   particular, $S$ is dissociated if
   and only if $-S$ is dissociated.
:::

:::{prf:proof}
(1) The empty set has only one subset. A subset of $S$ has no other finite subsets than $S$ itself has. The sums for the two subsets
of $\{a\}$ are $0$
and $a$.

(2) Let $T\neq U$ be finite subsets of $S$ with the same sum. We subtract the sum over $T\cap U$. Then $T\setminus U$ and
$U\setminus T$ are disjoint subsets of
$S$ with the same sum. They are different, because otherwise both would be empty and $T=U$. The converse is clear.

(3) Let $T$ and $U$ be as in (2). Then $F=T\cup U$ is not empty, and we take $\varepsilon_s=1$ for $s\in T$ and $\varepsilon_s=-1$
for $s\in U$. Conversely, if $F$ and
the numbers $\varepsilon_s$ are given, we take the set $T$ of the $s\in F$ with $\varepsilon_s=1$ and the set $U$ of the $s\in F$
with $\varepsilon_s=-1$.

(4) The map $f$ sends the sum over a finite set $T$ to the sum over $f(T)$. The second assertion is the case $f(x)=-x$.
:::

:::{prf:definition} 1-span
:label: def-one-span

Let $S$ be a finite subset of an abelian group. The *$1$-span* $\langle S\rangle$ of $S$ is the set of all sums
$\sum_{s\in S}\varepsilon_ss$ with
$\varepsilon_s\in\{-1,0,1\}$ for all $s\in S$.
:::

:::{prf:theorem} Maximal dissociated subsets
:label: thm-maximal-dissociated-set

Let $A$ be a finite subset of an abelian group.

1. If $D$ is a dissociated subset of $A$ that is not properly contained in another dissociated subset of $A$, then
   $A\subseteq\langle D\rangle$.
1. If every dissociated subset of $A$ has at most $d$ elements, then there is a set $D\subseteq A$ with $|D|\leq d$ and
   $A\subseteq\langle D\rangle$.
:::

:::{prf:proof}
(1) Let $a\in A$. If $a\in D$, then $a\in\langle D\rangle$. Let $a\notin D$. Then $D\cup\{a\}$ is not dissociated, so by
{prf:ref}`prop-dissociated-set` (2) it has two disjoint subsets $T\neq U$ with the same sum. One of them contains $a$, because $D$ is
dissociated. We may assume that $a\in T$. Then

$$
a=\sum_{u\in U}u-\sum_{t\in T\setminus\{a\}}t,
$$

and $U$ and $T\setminus\{a\}$ are disjoint subsets of $D$. So $a\in\langle D\rangle$.

(2) The empty set is a dissociated subset of $A$. Since $A$ is finite, there is a dissociated subset $D$ of $A$ with the largest
possible number of elements,
and we apply (1) to it.
:::

:::{prf:lemma} Averages over dissociated sets of characters
:label: lem-dissociated-randomisation

Let $G$ be a finite abelian group and let $\widehat G$ be the group of its characters, that is, of the homomorphisms from $G$ to the
multiplicative group of the
complex numbers of absolute value $1$. Let $c\colon\widehat G\to\mathbb{R}$ and $d\colon\widehat G\to\mathbb{C}$ be functions such
that the set
$\{\chi\in\widehat G:d(\chi)\neq0\}$ is dissociated. Then

$$
\frac1{|G|}\sum_{x\in G}\ \prod_{\chi\in\widehat G}\bigl(c(\chi)+\operatorname{Re}(d(\chi)\chi(x))\bigr)=\prod_{\chi\in\widehat G}c(\chi).
$$
:::

:::{prf:proof}
If $\chi$ is a character that is not constant and $y\in G$ satisfies $\chi(y)\neq1$, then
$\chi(y)\sum_{x\in G}\chi(x)=\sum_{x\in G}\chi(y+x)=\sum_{x\in G}\chi(x)$, and so $\sum_{x\in G}\chi(x)=0$.

We write $\operatorname{Re}(z)=\frac12(z+\overline z)$ and expand the product. We obtain a sum over all pairs of sets
$U\subseteq T\subseteq\widehat G$. The summand
for $(T,U)$ is

$$
\prod_{\chi\in\widehat G\setminus T}c(\chi)\cdot2^{-|T|}\prod_{\chi\in U}d(\chi)\prod_{\chi\in T\setminus
U}\overline{d(\chi)}\cdot\psi(x)\qquad\text{with}\qquad
\psi(x)=\prod_{\chi\in U}\chi(x)\prod_{\chi\in T\setminus U}\overline{\chi(x)}.
$$

Let $T\neq\emptyset$, and suppose that the coefficient of $\psi(x)$ is not $0$. Then $T$ is contained in the dissociated set of the
lemma. The sets $U$ and
$T\setminus U$ are different, because they are disjoint and not both empty. So the product of the characters in $U$ is different from
the product of the characters in $T\setminus U$,
and $\psi$ is a character that is not constant. Hence the average of $\psi$ over $G$ is $0$. Only the summand for $T=\emptyset$
remains, and it is the
right-hand side of the equation.
:::

% history

Carpenter, Defant, and Kravitz call the bound of {prf:ref}`thm-subset-sums-positive` a classical fact and refer to a paper of
Nathanson from 1995 (Section 1.1 of {cite}`CarpenterDefantKravitz2026`). Nathanson proves the bound for integers and counts the sums over
nonempty subsets, so that the bound for positive integers is smaller by one there (Theorem 3, p. 1413 of {cite}`Nathanson1995`). For at least
four positive real numbers equality holds only for the sets $\{a,2a,\dots,na\}$ with $a>0$ (Section 1.1 of {cite}`CarpenterDefantKravitz2026`).
Nathanson states this for at least three positive integers (Theorem 5, p. 1416 of {cite}`Nathanson1995`), but the set $\{1,3,4\}$ also has only
seven subset sums, the smallest number possible for three positive integers. The authors of Mathlib write that their proof of the bound
follows the paper of Nathanson.

Lev and Yuster mention a conjecture of Erdős on dissociated sets of integers. It says that a dissociated set of integers between $1$
and $n$ has at most
$\log_2n+O(1)$ elements. They compare maximal dissociated subsets with bases in linear algebra, and they prove that the sizes of two
maximal dissociated subsets of the same
finite set differ at most by a logarithmic factor. The sizes need not be equal. The standard basis is a maximal dissociated subset of
$\{0,1\}^n$
with $n$ elements, but there are dissociated subsets of the order of $n\log n$ elements {cite:p}`LevYuster2011`. Candela and Helfgott
improved the inequality of
Lev and Yuster and compared several notions of dimension that are defined by dissociated sets and by the $1$-span
(Section 1 of {cite}`CandelaHelfgott2015`). The product
in {prf:ref}`lem-dissociated-randomisation` is known to us only from Mathlib.

% formalisation-note

The results of this page are formalised in Mathlib, in the folder `Mathlib/Combinatorics/Additive`: by Yaël Dillies in the files
`Dissociation.lean` and `Randomisation.lean`, and by Aviv Bar Natan in the file `SubsetSum.lean`.
