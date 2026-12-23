(sec-inclusion-exclusion)=
# The inclusion–exclusion principle

The inclusion–exclusion principle computes the number of elements of a union of finitely many finite sets from the numbers of elements of
their intersections. For two sets it is the equation $|A\cup B|=|A|+|B|-|A\cap B|$. The same formula holds for sums of functions, for
integrals, and for measures.

This page contains the following statements.

* {prf:ref}`lem-inclusion-exclusion-indicator`: the principle for functions that are extended by zero.
* {prf:ref}`thm-inclusion-exclusion-union`: sums over a union and the number of its elements.
* {prf:ref}`thm-inclusion-exclusion-complement`: sums over the complement of a union.
* {prf:ref}`thm-inclusion-exclusion-integral`: integrals over a union and its measure.
* {prf:ref}`thm-inclusion-exclusion-inversion`: inversion of sums over the subsets of a finite set.
* {prf:ref}`cor-exactly-given-properties`: the elements that lie in given sets and in no others.
* {prf:ref}`ex-coprime-integers`: the number of integers that are coprime to a given one.

The number of elements of a finite set $A$ is denoted by $|A|$, and abelian groups are written additively. For a family $(A_i)_{i\in I}$
of subsets of a set $X$ and a set $T\subseteq I$ we write

$$
A_T=\bigcap_{i\in T}A_i,\qquad\text{and}\qquad A_\emptyset=X.
$$

For a map $f\colon X\to G$ to an abelian group and a set $B\subseteq X$ let $f_B\colon X\to G$ be the map with $f_B(x)=f(x)$ for $x\in B$
and $f_B(x)=0$ for $x\notin B$.

:::{prf:lemma} Inclusion–exclusion for functions
:label: lem-inclusion-exclusion-indicator

Let $(A_i)_{i\in I}$ be a finite family of subsets of a set $X$, let $A=\bigcup_{i\in I}A_i$, and let $f\colon X\to G$ be a map to an
abelian group. Then

$$
f_A=\sum_{\emptyset\neq T\subseteq I}(-1)^{|T|+1}f_{A_T}.
$$
:::

:::{prf:proof}
Let $x\in X$ and let $J=\{i\in I:x\in A_i\}$. We have $x\in A_T$ if and only if $T\subseteq J$. So the right-hand side has at $x$ the
value

$$
\Bigl(\sum_{\emptyset\neq T\subseteq J}(-1)^{|T|+1}\Bigr)f(x)=\Bigl(1-\sum_{T\subseteq J}(-1)^{|T|}\Bigr)f(x).
$$

The last sum is the expansion of the product $\prod_{i\in J}(1-1)$. It is $1$ if $J=\emptyset$, and it is $0$ otherwise. So the value is
$0$ if $x\notin A$, and it is $f(x)$ if $x\in A$.
:::

:::{prf:theorem} Inclusion–exclusion principle
:label: thm-inclusion-exclusion-union

Let $(A_i)_{i\in I}$ be a finite family of finite subsets of a set $X$.

1. If $f\colon X\to G$ is a map to an abelian group, then

   $$
   \sum_{x\in\bigcup_{i\in I}A_i}f(x)=\sum_{\emptyset\neq T\subseteq I}(-1)^{|T|+1}\sum_{x\in A_T}f(x).
   $$

1. We have

   $$
   \Bigl|\bigcup_{i\in I}A_i\Bigr|=\sum_{\emptyset\neq T\subseteq I}(-1)^{|T|+1}|A_T|.
   $$
:::

:::{prf:proof}
(1) We add the equations of {prf:ref}`lem-inclusion-exclusion-indicator` at all points $x$ of the finite set $\bigcup_{i\in I}A_i$.

(2) This is (1) for the constant map $f$ with the value $1\in\mathbb{Z}$.
:::

:::{prf:theorem} Elements outside of a union
:label: thm-inclusion-exclusion-complement

Let $(A_i)_{i\in I}$ be a finite family of subsets of a finite set $X$.

1. If $f\colon X\to G$ is a map to an abelian group, then

   $$
   \sum_{x\in X\setminus\bigcup_{i\in I}A_i}f(x)=\sum_{T\subseteq I}(-1)^{|T|}\sum_{x\in A_T}f(x).
   $$

1. The number of elements of $X$ that lie in none of the sets $A_i$ is

   $$
   \Bigl|X\setminus\bigcup_{i\in I}A_i\Bigr|=\sum_{T\subseteq I}(-1)^{|T|}|A_T|.
   $$
:::

:::{prf:proof}
(1) The left-hand side is the difference of the sum of $f$ over $X=A_\emptyset$ and the sum of $f$ over $\bigcup_{i\in I}A_i$. We insert
{prf:ref}`thm-inclusion-exclusion-union` (1) for the second sum.

(2) This is (1) for the constant map $f$ with the value $1\in\mathbb{Z}$.
:::

:::{prf:theorem} Inclusion–exclusion for integrals and measures
:label: thm-inclusion-exclusion-integral

Let $(X,\mathcal{A},\mu)$ be a measure space and let $(A_i)_{i\in I}$ be a finite family of measurable subsets of $X$.

1. Let $f$ be a function on $X$ with values in a real Banach space such that $f$ is integrable on each of the sets $A_i$. Then

   $$
   \int_{\bigcup_{i\in I}A_i}f\,d\mu=\sum_{\emptyset\neq T\subseteq I}(-1)^{|T|+1}\int_{A_T}f\,d\mu.
   $$

1. If $\mu(A_i)<\infty$ for all $i\in I$, then

   $$
   \mu\Bigl(\bigcup_{i\in I}A_i\Bigr)=\sum_{\emptyset\neq T\subseteq I}(-1)^{|T|+1}\mu(A_T).
   $$
:::

:::{prf:proof}
(1) For $\emptyset\neq T\subseteq I$ the set $A_T$ is measurable and contained in one of the sets $A_i$. So $f$ is integrable on $A_T$,
that is, the function $f_{A_T}$ is integrable on $X$. We integrate the equation of {prf:ref}`lem-inclusion-exclusion-indicator`.

(2) This is (1) for the constant function $f$ with the value $1\in\mathbb{R}$.
:::

:::{prf:theorem} Inversion over the subsets of a finite set
:label: thm-inclusion-exclusion-inversion

Let $S$ be a finite set, let $G$ be an abelian group, and let $f$ and $g$ be maps from the set of all subsets of $S$ to $G$.

1. We have $f(T)=\sum_{T\subseteq Y\subseteq S}g(Y)$ for all $T\subseteq S$ if and only if
   $g(T)=\sum_{T\subseteq Y\subseteq S}(-1)^{|Y\setminus T|}f(Y)$ for all $T\subseteq S$.
1. We have $f(T)=\sum_{Y\subseteq T}g(Y)$ for all $T\subseteq S$ if and only if $g(T)=\sum_{Y\subseteq T}(-1)^{|T\setminus Y|}f(Y)$ for
   all $T\subseteq S$.
:::

:::{prf:proof}
For $T\subseteq Z\subseteq S$ we have

$$
\sum_{T\subseteq Y\subseteq Z}(-1)^{|Y\setminus T|}=\prod_{i\in Z\setminus T}(1-1),
$$

because the sets $Y$ correspond to the subsets of $Z\setminus T$. This is $1$ if $Z=T$, and it is $0$ otherwise. The same is true for the
sum of $(-1)^{|Z\setminus Y|}$ over the same sets $Y$, because the two sums differ by the factor $(-1)^{|Z\setminus T|}$.

(1) If the first equation holds, then

$$
\sum_{T\subseteq Y\subseteq S}(-1)^{|Y\setminus T|}f(Y)=\sum_{T\subseteq Z\subseteq S}\ \sum_{T\subseteq Y\subseteq
Z}(-1)^{|Y\setminus T|}g(Z)=g(T).
$$

If the second equation holds, then

$$
\sum_{T\subseteq Y\subseteq S}g(Y)=\sum_{T\subseteq Z\subseteq S}\ \sum_{T\subseteq Y\subseteq Z}(-1)^{|Z\setminus Y|}f(Z)=f(T).
$$

(2) We apply (1) to the maps $T\mapsto f(S\setminus T)$ and $T\mapsto g(S\setminus T)$.
:::

:::{prf:corollary} Elements with exactly the given properties
:label: cor-exactly-given-properties

Let $(A_i)_{i\in I}$ be a finite family of subsets of a finite set $X$, and let $T\subseteq I$. The number of elements of $X$ that lie in
$A_i$ for all $i\in T$ and in none of the other sets of the family is

$$
\sum_{T\subseteq Y\subseteq I}(-1)^{|Y\setminus T|}|A_Y|.
$$
:::

:::{prf:proof}
Let $g(T)$ be the number of elements $x\in X$ with $\{i\in I:x\in A_i\}=T$. An element $x$ lies in $A_T$ if and only if $T$ is contained
in the set $\{i\in I:x\in A_i\}$. So $|A_T|=\sum_{T\subseteq Y\subseteq I}g(Y)$ for all $T\subseteq I$, and the assertion follows from
{prf:ref}`thm-inclusion-exclusion-inversion` (1).
:::

For $T=\emptyset$ this is again {prf:ref}`thm-inclusion-exclusion-complement` (2).

:::{prf:example} Coprime integers
:label: ex-coprime-integers

Let $n\geq1$ be an integer. The number of integers $x$ with $1\leq x\leq n$ that are coprime to $n$ is

$$
\varphi(n)=n\prod_{p\mid n}\Bigl(1-\frac1p\Bigr),
$$

where the product is over the prime divisors $p$ of $n$.
:::

:::{prf:proof}
Let $X=\{1,\dots,n\}$, let $I$ be the set of the prime divisors of $n$, and let $A_p$ be the set of all multiples of $p$ in $X$. An
integer is coprime to $n$ if and only if it lies in none of the sets $A_p$. For $T\subseteq I$ the set $A_T$ consists of the multiples of
$\prod_{p\in T}p$ in $X$, so $|A_T|=n\prod_{p\in T}\frac1p$. By {prf:ref}`thm-inclusion-exclusion-complement` (2) the number is
$n\sum_{T\subseteq I}\prod_{p\in T}\bigl(-\frac1p\bigr)$, and this is the expansion of the product.
:::

% history

De Moivre used a form of the principle in his Doctrine of Chances of 1718 to derive the formula for the number of permutations without
fixed points (Chapter 44, Section 2 of {cite}`HandbookCombinatorics1995`). This formula had been found before in other ways, as is told on
the page about [derangements](#sec-derangements). In its form for probabilities the principle is traced back to de Moivre and, less clearly, to Jacob
Bernoulli. It is sometimes called Poincaré's theorem. The first statement of the principle in combinatorial terms may be due to da Silva,
and it is sometimes attributed to Sylvester (Chapter 2, notes of {cite}`Stanley2012`). We have not seen the works of these authors.

Stanley's book presents the principle as the computation of the inverse of a matrix, and this is
{prf:ref}`thm-inclusion-exclusion-inversion` (Section 2.1 of {cite}`Stanley2012`). The
[inversion of sums over partially ordered sets](#sec-incidence-algebras) is a common generalisation of this theorem and of the Möbius inversion of number theory (Chapter 21,
Section 13 of {cite}`HandbookCombinatorics1995`). In probability and in analytic combinatorics the principle is stated for additive measures
(Section III.7.4 of {cite}`FlajoletSedgewick2009`).

% formalisation-note

The principle is formalised in Mathlib by Yaël Dillies, in the file `InclusionExclusion.lean` of the folder
`Mathlib/Combinatorics/Enumerative`. The theorem on integrals and measures is in the file `Bochner/Set.lean` of the folder
`Mathlib/MeasureTheory/Integral`.
