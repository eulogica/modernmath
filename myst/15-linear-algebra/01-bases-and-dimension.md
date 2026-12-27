(sec-bases-and-dimension)=
# Bases and dimension of vector spaces

A basis of a vector space is a set of vectors such that every vector is a linear combination of
them in exactly one way. Every vector space has a basis, and all its bases have the same number of
elements, finite or infinite; this number is the dimension of the space, and it determines the space up
to isomorphism. In $K^2$, for example, the vectors $(1,0)$ and $(0,1)$ form a basis, and so do $(1,0)$ and
$(1,1)$; the real numbers, as a vector space over the rational numbers, have a basis too, which is
uncountable ({prf:ref}`ex-reals-over-the-rationals`).

This page contains the definition of linear independence, spanning sets, and bases
({prf:ref}`def-vector-space-basis`), with the characterisation of bases as the maximal independent
and the minimal spanning sets ({prf:ref}`lem-adding-a-vector` and
{prf:ref}`prop-basis-characterisations`); the existence of bases
between an independent and a spanning set ({prf:ref}`thm-existence-of-bases`); the construction of
linear maps from their values on a basis ({prf:ref}`prop-linear-maps-on-a-basis`), with
complements of subspaces and one-sided inverses ({prf:ref}`cor-linear-complements`); the exchange
lemma ({prf:ref}`lem-steinitz-exchange`); the invariance of the number of elements of a basis
({prf:ref}`thm-invariance-of-dimension`); the dimension ({prf:ref}`def-dimension`), with
examples ({prf:ref}`ex-vector-space-examples`) and the classification of vector spaces by it
({prf:ref}`thm-classification-by-dimension`); the dimension of subspaces
({prf:ref}`prop-dimension-of-subspaces`); and the rank–nullity theorem
({prf:ref}`thm-rank-nullity`), with its consequences for quotients, for sums and intersections of
subspaces ({prf:ref}`cor-dimension-formulas`), and for linear maps between spaces of the same finite
dimension ({prf:ref}`cor-injective-surjective`).

**Conventions.** On this page $K$ is a field, vector spaces are vector spaces over $K$, and linear
maps are $K$-linear. A subspace of a vector space is a subset that contains $0$ and is closed under sums and
multiples. The cardinality $|X|$ of a set $X$ is that of {prf:ref}`def-cardinality`, and sums of
cardinals are those of {prf:ref}`def-cardinal-operations`. For finite sets they are the number of
elements and the usual sum.

(sec-linear-independence-bases)=
## Linear independence and bases

:::{prf:definition} Linear independence, spanning sets, and bases
:label: def-vector-space-basis

Let $V$ be a vector space over $K$ and let $S$ be a subset of $V$. A *linear combination* of $S$ is a vector
$\sum_{s\in F}c_ss$, where $F$ is a finite subset of $S$ and $c_s\in K$; for $F=\varnothing$ it is $0$. The
*span* of $S$ is the set $\operatorname{span}(S)$ of the linear combinations of $S$. The set $S$
*spans* $V$ if $\operatorname{span}(S)=V$. It is *linearly independent* if, for every finite subset $F$
of $S$, $\sum_{s\in F}c_ss=0$ implies $c_s=0$ for every $s\in F$; otherwise it is *linearly dependent*. A
*basis* of $V$ is a linearly independent set that spans $V$.
:::

The span of $S$ is the smallest subspace of $V$ that contains $S$. The set $S$ is linearly dependent if and only if
some $s\in S$ is in the span of $S\setminus\{s\}$: a relation in which $s$ has a nonzero coefficient can be solved
for $s$. The empty set is linearly independent, and it is a basis of the zero space.

:::{prf:lemma} Adding a vector to an independent set
:label: lem-adding-a-vector

Let $S$ be a linearly independent subset of a vector space $V$, and let $v\in V$ be a vector that is not in
$\operatorname{span}(S)$. Then $S\cup\{v\}$ is linearly independent.
:::

:::{prf:proof}
In a relation $cv+\sum_{s\in F}c_ss=0$ with $F\subseteq S$ finite we have $c=0$, since otherwise
$v\in\operatorname{span}(S)$; and then every $c_s$ is $0$.
:::

:::{prf:proposition} Characterisations of bases
:label: prop-basis-characterisations

For a subset $B$ of a vector space $V$ the following are equivalent:

1. $B$ is a basis of $V$;
1. for every $v\in V$ there is exactly one family $(c_b)_{b\in B}$ in $K$, with $c_b=0$ for all but finitely many
   $b$, such that $v=\sum_{b\in B}c_bb$;
1. $B$ is maximal, for inclusion, among the linearly independent subsets of $V$;
1. $B$ is minimal, for inclusion, among the subsets of $V$ that span $V$.
:::

:::{prf:proof}
The existence of the family in (2) for every $v$ says that $B$ spans $V$. If $B$ is linearly independent, the
difference of two such families for the same $v$ is zero; and uniqueness for $v=0$ says that $B$ is linearly
independent. So (1) and (2) are equivalent.

If $B$ is a basis and $v\in V\setminus B$, then $v\in\operatorname{span}(B)$, so $B\cup\{v\}$ is linearly dependent;
hence (1) implies (3). If (3) holds, then $B$ spans $V$ by {prf:ref}`lem-adding-a-vector`; hence (3) implies (1). If
$B$ is a basis and $b\in B$, then $b\notin\operatorname{span}(B\setminus\{b\})$, so no proper subset of $B$ spans $V$;
hence (1) implies (4). If $B$ spans $V$ and is linearly dependent, then some $b\in B$ is in the span of
$B\setminus\{b\}$, so $B\setminus\{b\}$ spans $V$, and $B$ is not minimal; hence (4) implies (1).
:::

:::{prf:theorem} Existence of bases
:label: thm-existence-of-bases

Let $V$ be a vector space, let $L\subseteq V$ be linearly independent, and let $E\subseteq V$ be a set that spans $V$, with
$L\subseteq E$. Then there is a basis $B$ of $V$ with $L\subseteq B\subseteq E$. In particular every vector space has a
basis, every linearly independent set is contained in a basis, and every set that spans $V$ contains a basis.
:::

:::{prf:proof}
Let $\mathcal{F}$ be the set of the linearly independent sets $S$ with $L\subseteq S\subseteq E$. It contains $L$. The union
of a nonempty chain in $\mathcal{F}$ is in $\mathcal{F}$, because a finite subset of the union is contained in a member of the
chain. By Zorn's lemma ({prf:ref}`thm-zorn-lemma`) $\mathcal{F}$ has a maximal element $B$. Every $e\in E$ is in
$\operatorname{span}(B)$, since otherwise $B\cup\{e\}$ would be in $\mathcal{F}$ by
{prf:ref}`lem-adding-a-vector`. So $\operatorname{span}(B)$ contains $\operatorname{span}(E)=V$, and $B$ is a
basis. The other statements are the cases $L=\varnothing$ and $E=V$.
:::

(sec-linear-maps-complements)=
## Linear maps and complements

:::{prf:proposition} Linear maps and bases
:label: prop-linear-maps-on-a-basis

Let $V$ and $W$ be vector spaces, let $B$ be a basis of $V$, and let $f\colon B\to W$ be a map. There is exactly one linear map
$T\colon V\to W$ with $T(b)=f(b)$ for every $b\in B$. It is injective if and only if $f$ is injective and $f(B)$ is linearly
independent, surjective if and only if $f(B)$ spans $W$, and an isomorphism if and only if $f$ is injective and $f(B)$ is a basis
of $W$.
:::

:::{prf:proof}
If $v=\sum_bc_bb$ as in {prf:ref}`prop-basis-characterisations`(2), then a linear map with the given values takes $v$ to
$\sum_bc_bf(b)$, and by the uniqueness of the $c_b$ this formula defines a map $T$, which is linear. Its image is the span of
$f(B)$. Its kernel is zero if and only if a relation $\sum_{b\in F}c_bf(b)=0$, with $F\subseteq B$ finite, holds only when every
$c_b$ is $0$. This is the case if and only if $f$ is injective and $f(B)$ is linearly independent; for if $f(b)=f(b')$ with
$b\neq b'$, then $f(b)-f(b')=0$ is such a relation. The last statement combines the other two.
:::

:::{prf:corollary} Complements and one-sided inverses
:label: cor-linear-complements

Let $V$ and $W$ be vector spaces.

1. Every subspace $U$ of $V$ has a *complement*: a subspace $U'$ of $V$ with $U+U'=V$ and $U\cap U'=\{0\}$.
1. If $T\colon V\to W$ is linear and injective, there is a linear map $S\colon W\to V$ with $ST=\mathrm{id}_V$. If $T$ is linear and
   surjective, there is a linear map $S\colon W\to V$ with $TS=\mathrm{id}_W$.
:::

:::{prf:proof}
(1) Let $A$ be a basis of $U$, extended to a basis $B$ of $V$ ({prf:ref}`thm-existence-of-bases`), and let
$U'=\operatorname{span}(B\setminus A)$. Then $U+U'=V$. A vector of $U\cap U'$ is a linear combination of $A$ and one of
$B\setminus A$, so it is $0$ by the uniqueness in {prf:ref}`prop-basis-characterisations`(2).

(2) Let $B$ be a basis of $V$. If $T$ is injective, then $T(B)$ is linearly independent by
{prf:ref}`prop-linear-maps-on-a-basis`, and it is contained in a basis $C$ of $W$. Let $S$ be the linear map with $S(T(b))=b$ for
$b\in B$ and $S(c)=0$ for $c\in C\setminus T(B)$. If $T$ is surjective, let $C$ be a basis of $W$ and let $S$ be the linear map that
takes each $c\in C$ to a chosen $v\in V$ with $T(v)=c$. In both cases the composition is the identity on a basis.
:::

(sec-dimension-of-a-vector-space)=
## The dimension of a vector space

:::{prf:lemma} Exchange lemma
:label: lem-steinitz-exchange

Let $V$ be a vector space, let $v_1,\dots,v_m$ be distinct vectors that form a linearly independent set, and let
$w_1,\dots,w_n$ be vectors that span $V$, where $m,n\geq0$. Then $m\leq n$, and after a renumbering of $w_1,\dots,w_n$ the vectors
$v_1,\dots,v_m,w_{m+1},\dots,w_n$ span $V$.
:::

:::{prf:proof}
By induction on $m$; for $m=0$ there is nothing to prove. Let $m\geq1$, and suppose that $m-1\leq n$ and, after a renumbering, that
$v_1,\dots,v_{m-1},w_m,\dots,w_n$ span $V$. Then
$$
v_m=\sum_{i=1}^{m-1}a_iv_i+\sum_{j=m}^nc_jw_j
$$
with $a_i,c_j\in K$. As $v_1,\dots,v_m$ are linearly independent, some $c_j$ is not zero. In particular $m\leq n$, and we can number
the vectors so that $c_m\neq0$. Then $w_m$ is a linear combination of $v_1,\dots,v_m,w_{m+1},\dots,w_n$, so these vectors span $V$.
:::

:::{prf:theorem} Invariance of the number of elements of a basis
:label: thm-invariance-of-dimension

Any two bases of a vector space have the same cardinality.
:::

:::{prf:proof}
Let $B$ and $C$ be bases of $V$. Suppose that $B$ is finite, with $n$ elements. By {prf:ref}`lem-steinitz-exchange` every finite
linearly independent set has at most $n$ elements, so $C$ is finite and $|C|\leq|B|$. By symmetry $|C|=|B|$.

Now let both be infinite. For every $c\in C$ choose a finite subset $F_c$ of $B$ with $c\in\operatorname{span}(F_c)$. The span of
$\bigcup_{c\in C}F_c$ contains $C$, so it is $V$, and $\bigcup_{c\in C}F_c=B$ because $B$ is a minimal spanning set
({prf:ref}`prop-basis-characterisations`). So $B$ is the union of a family, indexed by $C$, of finite sets, and
$|B|\leq|C|$ by {prf:ref}`thm-cardinal-absorption`(3). By symmetry $|C|\leq|B|$, and $|B|=|C|$.
:::

:::{prf:definition} Dimension
:label: def-dimension

The *dimension* $\dim V$ of a vector space $V$ is the cardinality of its bases. The space is *finite-dimensional* if
$\dim V$ is finite, and *infinite-dimensional* otherwise. If the field needs to be mentioned, the dimension is written
$\dim_KV$.
:::

:::{prf:example} Coordinate spaces and polynomials
:label: ex-vector-space-examples

Let $X$ be a set, and let $K^{(X)}$ be the space of the functions $f\colon X\to K$ with $f(x)=0$ for all but finitely many $x\in X$. For
$x\in X$ let $e_x$ be the function with value $1$ at $x$ and $0$ elsewhere. The functions $e_x$ form a basis of $K^{(X)}$, so
$\dim K^{(X)}=|X|$. In particular $\dim K^n=n$, and every cardinal is the dimension of a vector space over $K$. The polynomials in one
variable $t$ over $K$ have the basis $1,t,t^2,\dots$, so the space $K[t]$ has countably infinite dimension.
:::

:::{prf:theorem} Classification of vector spaces by the dimension
:label: thm-classification-by-dimension

Two vector spaces over $K$ are isomorphic if and only if they have the same dimension. In particular every vector space $V$ is
isomorphic to $K^{(B)}$ for each of its bases $B$, and to $K^n$ if $\dim V=n$ is finite.
:::

:::{prf:proof}
An isomorphism takes a basis to a basis by {prf:ref}`prop-linear-maps-on-a-basis`. Conversely, let $B$ and $C$ be bases of $V$ and
$W$ with $|B|=|C|$, and let $f\colon B\to C$ be a bijection. By the same proposition $f$ extends to an isomorphism from $V$ to $W$. The
last statement follows from {prf:ref}`ex-vector-space-examples`.
:::

(sec-subspaces-rank-nullity)=
## Subspaces and the rank–nullity theorem

:::{prf:proposition} Dimension and subspaces
:label: prop-dimension-of-subspaces

Let $V$ be a vector space.

1. If $L\subseteq V$ is linearly independent and $E\subseteq V$ spans $V$, then $|L|\leq\dim V\leq|E|$.
1. If $\dim V=n$ is finite, then every linearly independent set with $n$ elements and every spanning set with $n$ elements is a
   basis of $V$.
1. If $U$ is a subspace of $V$, then $\dim U\leq\dim V$. If moreover $\dim U=\dim V$ is finite, then $U=V$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-existence-of-bases` $L$ is contained in a basis, and $E$ contains one. (2) A basis that contains the first set, or
is contained in the second, has $n$ elements, and is therefore equal to it. (3) A basis of $U$ is linearly independent in $V$, so
$\dim U\leq\dim V$ by (1). If $\dim U=\dim V$ is finite, it is a basis of $V$ by (2), and $U=V$.
:::

:::{prf:theorem} Rank–nullity theorem
:label: thm-rank-nullity

Let $T\colon V\to W$ be a linear map between vector spaces, with kernel $\ker T$ and image $T(V)$. Then
$$
\dim V=\dim\ker T+\dim T(V).
$$
:::

:::{prf:proof}
Let $A$ be a basis of $\ker T$, and extend it to a basis $B$ of $V$. The restriction of $T$ to $U'=\operatorname{span}(B\setminus A)$ is
injective: a vector of $U'$ in $\ker T=\operatorname{span}(A)$ is $0$, because $B$ is linearly independent. Its image is $T(V)$, since
$T(V)$ is spanned by $T(B)$ and $T(A)\subseteq\{0\}$. So $T$ gives an isomorphism from $U'$ to $T(V)$, and
$\dim T(V)=\dim U'=|B\setminus A|$ by {prf:ref}`thm-classification-by-dimension`. As $B$ is the disjoint union of $A$ and
$B\setminus A$, we get $|B|=|A|+|B\setminus A|$ ({prf:ref}`prop-cardinality-set-operations`(1)).
:::

:::{prf:corollary} Dimensions of quotients, sums, and intersections
:label: cor-dimension-formulas

Let $U$ and $W$ be subspaces of a vector space $V$. Then
$$
\begin{aligned}
\dim V&=\dim U+\dim(V/U),\\
\dim(U+W)+\dim(U\cap W)&=\dim U+\dim W .
\end{aligned}
$$
:::

:::{prf:proof}
The first formula is {prf:ref}`thm-rank-nullity` for the quotient map $V\to V/U$, which is surjective with kernel $U$. For the second,
the quotient map $U+W\to(U+W)/W$ has kernel $W$, and its restriction to $U$ is surjective with kernel $U\cap W$. So, with
$d=\dim((U+W)/W)$,
$$
\dim(U+W)=\dim W+d\qquad\text{and}\qquad\dim U=\dim(U\cap W)+d,
$$
and both sides of the second formula are equal to $\dim W+d+\dim(U\cap W)$.
:::

:::{prf:corollary} Injective and surjective linear maps
:label: cor-injective-surjective

Let $T\colon V\to W$ be a linear map between vector spaces of the same finite dimension. Then $T$ is injective if and only if it is
surjective.
:::

:::{prf:proof}
Let $n=\dim V=\dim W$. By {prf:ref}`thm-rank-nullity` $T$ is injective if and only if $\dim T(V)=n$, and by
{prf:ref}`prop-dimension-of-subspaces`(3) this holds if and only if $T(V)=W$.
:::

This fails for infinite-dimensional spaces. On the space $K[t]$ of polynomials the multiplication by $t$ is injective and not surjective,
and the map $f\mapsto(f-f(0))/t$ is surjective and not injective.

:::{prf:example} The real numbers over the rational numbers
:label: ex-reals-over-the-rationals

Consider $\mathbb{R}$ as a vector space over $\mathbb{Q}$. Its bases are called *Hamel bases* of $\mathbb{R}$. Let $B$ be one of
them. The span of a finite set over $\mathbb{Q}$ is countable ({prf:ref}`prop-countable-sets`), and $\mathbb{R}$ is uncountable
({prf:ref}`thm-continuum-cardinality`(2)), so $B$ is infinite. By {prf:ref}`thm-finite-sequences-cardinality`(2) the set $B$ has
$|B|$ finite subsets, and $\mathbb{R}$ is the union of their spans. So $|\mathbb{R}|\leq|B|$ by
{prf:ref}`thm-cardinal-absorption`(3), and, as $B\subseteq\mathbb{R}$, we get $\dim_{\mathbb{Q}}\mathbb{R}=|\mathbb{R}|$.

A function $f\colon\mathbb{R}\to\mathbb{R}$ with $f(x+y)=f(x)+f(y)$ for all $x,y\in\mathbb{R}$ is $\mathbb{Q}$-linear. If it is
continuous, then $f(x)=f(1)x$ for every $x$, since this holds for rational $x$. By {prf:ref}`prop-linear-maps-on-a-basis` the
values of such a function on $B$ can be chosen at will. If $f(b)=1$ for one element $b$ of $B$ and $f(b')=0$ for another element $b'$, then
$f$ is not of the form $x\mapsto cx$, because $b'\neq0$. So there are solutions of the equation $f(x+y)=f(x)+f(y)$ that are not
continuous.
:::

% history

Dorier's account of the origins of the theory finds the exchange lemma in Grassmann's *Ausdehnungslehre* of 1844, its consequences for
the dimension stated explicitly in the version of 1862, and in both the formula for the dimensions of the sum and the intersection of two
subspaces (p. 245 of {cite}`Dorier1995`). The first axiomatic definition of a vector space is in Peano's book of 1888 on Grassmann's calculus
(pp. 246–248 of {cite}`Dorier1995`).

The exchange lemma bears the name of Steinitz. His paper of 1910 on the theory of fields has an exchange theorem for algebraic dependence, while
it treats linear dependence by linear equations {cite:p}`Steinitz1910` (pp. 250–251 of {cite}`Dorier1995`). The exchange argument for vectors is in
the first section of his paper of 1913 on conditionally convergent series (pp. 128–133 of {cite}`Steinitz1913`).

Hamel constructed in 1905 a basis of the real numbers over the rational numbers, from Zermelo's theorem that every set can be well-ordered, and
used it to find the discontinuous solutions of the equation $f(x+y)=f(x)+f(y)$ {cite:p}`Hamel1905`. Löwig proved in 1934 that two bases of a vector
space have the same cardinality when they are infinite. He took the finite case and the existence of a basis as known
(Satz 1, p. 19 of {cite}`Loewig1934Dimension`).

The text follows Sections 4 and 5 of Chapter III of the book of Lang {cite:p}`Lang2002`, where the infinite case of
{prf:ref}`thm-invariance-of-dimension` is left to the reader, and Chapters 2 and 3 of the book of Axler {cite:p}`Axler2015`, which treats
finite-dimensional spaces.
The existence of bases in spaces of any dimension is also in the book of Knapp (Theorem 2.42 of
{cite}`Knapp2016a`), which is freely available.

% formalisation-note

The formalisation links on this page point to the directory `Mathlib/LinearAlgebra` of Mathlib. Linear
independence and bases are in `LinearIndependent` and `Basis` (by Johannes Hölzl, Mario Carneiro,
Alexander Bentkamp, and Anne Baanen), and the dimension is in `Dimension` and
`FiniteDimensional` (by Mario Carneiro, Johannes Hölzl, Sander Dahmen, Kim Morrison, Chris Hughes, Anne
Baanen, Riccardo Brasca, Andrew Yang, and Junyan Xu, among others). Mathlib treats modules over rings, with
hypotheses on the ring that division rings satisfy, and families of vectors instead of sets. The dimension is
the cardinal `Module.rank`, defined as the supremum of the cardinalities of the linearly independent sets.
