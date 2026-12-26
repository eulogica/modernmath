(sec-integrals-for-vector-measures)=
# Integration with respect to vector measures

The integral of a function with respect to a measure can be extended to vector measures. The function and the measure may both have values
in Banach spaces if there is a bilinear map that multiplies these values. The work of a force along a path is an integral of this kind, in
which the values of the function and of the measure are vectors and the multiplication is the scalar product. This page defines the
integral for functions that are integrable with respect to the variation of the vector measure, and it proves its rules, the formula for
the variation of a vector measure with a density, and Fubini's theorem for products of vector measures.

This page contains, as its main results, the variation of a vector measure with a density
({prf:ref}`thm-variation-of-bilinear-densities`), the existence of products of vector measures
({prf:ref}`thm-product-of-vector-measures`), Fubini's theorem ({prf:ref}`thm-fubini-vector-measures`), and the bounded convergence
theorem for vector measures of arbitrary variation ({prf:ref}`thm-integral-of-bounded-functions`).

It also contains the definition of the integral ({prf:ref}`def-integral-for-vector-measures`) and its rules
({prf:ref}`prop-rules-for-integrals-for-vector-measures`); integrals with respect to a vector measure that has a density with
respect to a measure ({prf:ref}`prop-integrals-for-vector-measures-with-density`); and integrals with respect to complex measures
({prf:ref}`cor-integrals-for-complex-measures`).

**Conventions.** The conventions are those of [](#sec-vector-measures). In addition $G$ and $H$ are Banach spaces over
$\mathbb{K}$, and $B\colon E\times F\to G$ is a bilinear map that is bounded: there is a number $C$ with $\|B(x,y)\|\leq C\|x\|\|y\|$ for
all $x\in E$ and $y\in F$. The least such number is $\|B\|$. A vector measure $m$ has *$\sigma$-finite variation* if the measure
$|m|$ is $\sigma$-finite. In this case $L^1(|m|;E)$ is the space of the Bochner integrable functions $X\to E$ with respect to $|m|$, with
the norm $\|f\|_1=\int\|f\|\,d|m|$, as in {prf:ref}`def-bochner-lp`.

(sec-ivm-integral)=
## The integral

:::{prf:definition} Integral with respect to a vector measure
:label: def-integral-for-vector-measures

Let $m$ be a vector measure on $X$ with values in $F$ and with $\sigma$-finite variation. For a measurable set $A$ with $|m|(A)<\infty$
let $T(A)\colon E\to G$ be the operator $T(A)x=B(x,m(A))$. The set function $T$ is additive, and it is dominated by $|m|$, since
$\|T(A)\|\leq\|B\||m|(A)$. For $f\in L^1(|m|;E)$ the *integral* of $f$ with respect to $m$ and $B$ is the element

$$
\int B(f,dm)=I_T(f)
$$

of $G$, where $I_T\colon L^1(|m|;E)\to G$ is the operator of {prf:ref}`thm-operators-from-set-functions`. For a measurable set $A$ let
$\int_AB(f,dm)=\int B(1_Af,dm)$.
:::

So $f\mapsto\int B(f,dm)$ is the only bounded operator from $L^1(|m|;E)$ to $G$ with

$$
\int B(1_Ax,dm)=B(x,m(A))
$$

for every $x\in E$ and every measurable set $A$ with $|m|(A)<\infty$. If the vector measure belongs to the first factor of the bilinear
map, then we write $\int B(dm,f)$. If one of the spaces $E$ and $F$ is $\mathbb{K}$ and $B$ is the multiplication by scalars, then we
write $\int f\,dm$. So the integral of a scalar function with respect to a vector measure is an element of the space of the values of the
vector measure, and the integral of a function with values in $E$ with respect to a complex measure is an element of $E$. If $m$ is a
finite measure and $\mathbb{K}=\mathbb{R}$, then $\int f\,dm$ is the Bochner integral.

:::{prf:proposition} Rules for the integral
:label: prop-rules-for-integrals-for-vector-measures

Let $m$ and $m'$ be vector measures on $X$ with values in $F$ and with $\sigma$-finite variation, and let $f\in L^1(|m|;E)$.

1. The integral $\int B(f,dm)$ is linear in $f$ and in $B$, and $\big\|\int B(f,dm)\big\|\leq\|B\|\int\|f\|\,d|m|$. If also
   $f\in L^1(|m'|;E)$, then $\int B(f,d(m+m'))=\int B(f,dm)+\int B(f,dm')$.
1. (Dominated convergence) Let $f_1,f_2,\dots$ be strongly measurable functions $X\to E$ with $f_k\to f$ almost everywhere for $|m|$,
   and let $g$ be a function that is integrable for $|m|$ with $\|f_k\|\leq g$ almost everywhere for $|m|$ and every $k$. Then
   $\int B(f_k,dm)\to\int B(f,dm)$.
1. If $A$ is the union of a disjoint sequence $(A_n)$ of measurable sets, then $\int_AB(f,dm)=\sum_n\int_{A_n}B(f,dm)$, and the series
   converges absolutely.
1. If $V\colon G\to H$ is a bounded operator, then $V\big(\int B(f,dm)\big)=\int(V\circ B)(f,dm)$. If $U\colon H\to E$ is a bounded
   operator and $g\in L^1(|m|;H)$, then $\int B(U\circ g,dm)=\int B_U(g,dm)$ for the bilinear map $B_U(z,y)=B(Uz,y)$.
1. Let $\varphi\colon X\to Y$ be a measurable map to a measurable space $Y$ such that $\varphi_*|m|$ is $\sigma$-finite, and let
   $g\in L^1(\varphi_*|m|;E)$. Then $\int B(g,d(\varphi_*m))=\int B(g\circ\varphi,dm)$.
:::

:::{prf:proof}
The functions $1_Ax$ with $x\in E$ and $|m|(A)<\infty$ span a dense subspace of $L^1(|m|;E)$, since the simple functions are dense by the
definition of the Bochner integral. So two bounded operators on this space are equal if they agree at these functions.

(1) The first claims are contained in {prf:ref}`thm-operators-from-set-functions`, since the operator $I_T$ is linear in $T$. For the
last one let $\mu=|m|+|m'|$. This measure is $\sigma$-finite, and $|m+m'|\leq\mu$. The three integrals are bounded operators on
$L^1(\mu;E)$, and the equation holds for $f=1_Ax$.

(2) and (3) are cases of {prf:ref}`prop-rules-for-operators-from-set-functions`(2) and (3).

(4) In both cases the two sides are bounded operators, on $L^1(|m|;E)$ and on $L^1(|m|;H)$. They agree at the functions $1_Ax$ and $1_Az$.

(5) By {prf:ref}`thm-variation-of-vector-measures`(5) we have $|\varphi_*m|\leq\varphi_*|m|$, and so both sides are defined, by
{prf:ref}`prop-integrals-for-derived-measures`(1). They are bounded operators on $L^1(\varphi_*|m|;E)$. For $g=1_Ax$ both are equal
to $B(x,m(\varphi^{-1}(A)))$.
:::

:::{prf:proposition} Integrals with respect to a vector measure with a density
:label: prop-integrals-for-vector-measures-with-density

Let $\mu$ be a $\sigma$-finite measure on $X$, let $g\colon X\to F$ be Bochner integrable for $\mu$, and let $f\colon X\to E$ be a
strongly measurable function with $\int\|f\|\|g\|\,d\mu<\infty$. Then $f$ is Bochner integrable for the variation of the vector measure
$g\mu$, the function $x\mapsto B(f(x),g(x))$ is Bochner integrable for $\mu$, and

$$
\int B(f,d(g\mu))=\int B(f,g)\,d\mu.
$$
:::

:::{prf:proof}
By {prf:ref}`thm-vector-measures-with-density`(1) we have $|g\mu|=\|g\|\mu$, and so $\int\|f\|\,d|g\mu|=\int\|f\|\|g\|\,d\mu$ by
{prf:ref}`thm-integration-with-density`. The function $B(f,g)$ is strongly measurable, and $\|B(f,g)\|\leq\|B\|\|f\|\|g\|$. If two
functions $f$ are equal almost everywhere for $\|g\|\mu$, then the functions $B(f,g)$ are equal almost everywhere for $\mu$. Hence both
sides of the formula are bounded operators on $L^1(|g\mu|;E)$. For $f=1_Ax$ the right-hand side is
$\int_AB(x,g)\,d\mu=B\big(x,\int_Ag\,d\mu\big)=B(x,(g\mu)(A))$ by {prf:ref}`prop-bochner-integral-properties`(1), and this is the
left-hand side.
:::

:::{prf:corollary} Integrals with respect to complex measures
:label: cor-integrals-for-complex-measures

Let $\mu$ be a complex measure on $X$, let $\mathbb{K}=\mathbb{C}$, and let $f\in L^1(|\mu|;E)$.

1. If $h\colon X\to\mathbb{C}$ is a measurable function with $\mu=h|\mu|$, then $\int f\,d\mu=\int fh\,d|\mu|$.
1. If $\mu$ is a signed measure, then $\int f\,d\mu=\int f\,d\mu^+-\int f\,d\mu^-$. If $\mu_1$ and $\mu_2$ are the real and the
   imaginary part of $\mu$, then $\int f\,d\mu=\int f\,d\mu_1+i\int f\,d\mu_2$.
1. For every measurable set $A$ the number $|\mu|(A)$ is the greatest value of $\big|\int_Af\,d\mu\big|$ for measurable functions
   $f\colon X\to\mathbb{C}$ with $|f|\leq1$.
:::

:::{prf:proof}
(1) This is {prf:ref}`prop-integrals-for-vector-measures-with-density` for the measure $|\mu|$ and the function $g=h$. (2) This
follows from {prf:ref}`prop-rules-for-integrals-for-vector-measures`(1), since $\mu^+$, $\mu^-$, $|\mu_1|$, and $|\mu_2|$ are at
most $|\mu|$. (3) If $|f|\leq1$, then $|\int_Af\,d\mu|\leq|\mu|(A)$. By {prf:ref}`thm-decomposition-of-complex-measures`(3) there is a
function $h$ as in (1) with $|h|=1$. For $f=\overline{h}$ we have $\int_Af\,d\mu=\int_A\overline{h}h\,d|\mu|=|\mu|(A)$.
:::

(sec-ivm-densities)=
## Densities with respect to a vector measure

:::{prf:definition} Vector measure with a bilinear density
:label: def-bilinear-density

Let $m$ be a vector measure on $X$ with values in $F$ and with $\sigma$-finite variation, and let $f\in L^1(|m|;E)$. The function
$B(f,m)\colon\mathcal{A}\to G$ is defined by

$$
B(f,m)(A)=\int_AB(f,dm)\qquad(A\in\mathcal{A}).
$$

If $B$ is the multiplication by scalars, then we write $fm$.
:::

By {prf:ref}`prop-rules-for-integrals-for-vector-measures`(3) the function $B(f,m)$ is a vector measure.

:::{prf:theorem} Variation of a vector measure with a density
:label: thm-variation-of-bilinear-densities

Let $m$ be a vector measure on $X$ with values in $F$ and with $\sigma$-finite variation, and let $f\in L^1(|m|;E)$.

1. $|B(f,m)|\leq\|B\|\,\|f\|\,|m|$, where $\|f\||m|$ is the measure with the density $x\mapsto\|f(x)\|$ with respect to $|m|$.
1. If $\|B(x,y)\|=\|x\|\|y\|$ for all $x\in E$ and $y\in F$, then $|B(f,m)|=\|f\||m|$. In particular $|fm|=|f||m|$ for every scalar
   function $f\in L^1(|m|)$.
1. Let $f\in L^1(|m|)$ be a scalar function, and let $g\colon X\to E$ be a strongly measurable function with
   $\int\|g\||f|\,d|m|<\infty$. Then $\int B(g,d(fm))=\int B(fg,dm)$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-integrals-for-vector-measures`(1) the norm of $B(f,m)(A)$ is at most $\|B\|\int_A\|f\|\,d|m|$. The
claim follows from {prf:ref}`thm-variation-of-vector-measures`(1).

(2) We have $\|B\|\leq1$, and so one inequality is (1). First let $h=\sum_{i=1}^n1_{A_i}x_i$ be a simple function with disjoint sets $A_i$
of finite measure for $|m|$. For every measurable set $C\subseteq A_i$ we have $\|B(h,m)(C)\|=\|B(x_i,m(C))\|=\|x_i\|\|m(C)\|$. Hence
$|B(h,m)|(A\cap A_i)=\|x_i\||m|(A\cap A_i)$, and the sum over $i$ gives $|B(h,m)|(A)\geq\int_A\|h\|\,d|m|$ for every measurable set $A$.
In general, for every $\varepsilon>0$ there is a simple function $h$ with $\int\|f-h\|\,d|m|<\varepsilon$. By (1)

$$
|B(f,m)|(A)\geq|B(h,m)|(A)-|B(h-f,m)|(A)\geq\int_A\|h\|\,d|m|-\varepsilon\geq\int_A\|f\|\,d|m|-2\varepsilon.
$$

(3) By (2) we have $|fm|=|f||m|$. So both sides are defined, and they are bounded operators on $L^1(|f||m|;E)$. For $g=1_Ax$ the left-hand
side is $B\big(x,\int_Af\,dm\big)$. By {prf:ref}`prop-rules-for-integrals-for-vector-measures`(4), applied to the operator
$y\mapsto B(x,y)$ on $F$ and to the operator $c\mapsto cx$ from $\mathbb{K}$ to $E$, this is $\int B(1_Afx,dm)$.
:::

(sec-ivm-products)=
## Products of vector measures

:::{prf:theorem} Products of vector measures
:label: thm-product-of-vector-measures

Let $(X,\mathcal{A})$ and $(Y,\mathcal{B})$ be measurable spaces, let $m$ be a vector measure on $X$ with values in $E$ and with finite
variation, and let $n$ be a vector measure on $Y$ with values in $F$. For a set $D\subseteq X\times Y$ and $x\in X$ let
$D_x=\{y\in Y:(x,y)\in D\}$.

1. For every measurable set $D\subseteq X\times Y$ the function $x\mapsto n(D_x)$ is bounded and strongly measurable.
1. There is exactly one vector measure $m\otimes_Bn$ on $X\times Y$ with values in $G$ such that
   $(m\otimes_Bn)(A\times C)=B(m(A),n(C))$ for all $A\in\mathcal{A}$ and $C\in\mathcal{B}$. It satisfies

   $$
   (m\otimes_Bn)(D)=\int B(dm(x),n(D_x))
   $$

   for every measurable set $D\subseteq X\times Y$.
1. If $n$ has $\sigma$-finite variation, then $|m\otimes_Bn|\leq\|B\|\,|m|\otimes|n|$.
:::

:::{prf:proof}
(1) The function is bounded by {prf:ref}`thm-boundedness-of-vector-measures`(3). Let $\mathcal{D}$ be the family of the measurable sets
$D$ for which it is strongly measurable. It contains the sets $A\times C$, since $n((A\times C)_x)=1_A(x)n(C)$. If $D\in\mathcal{D}$, then
the complement of $D$ belongs to $\mathcal{D}$, since its value at $x$ is $n(Y)-n(D_x)$. If $D$ is the union of a disjoint sequence
$(D_k)$ in $\mathcal{D}$, then $n(D_x)=\sum_kn((D_k)_x)$, and so $D\in\mathcal{D}$, since limits of sequences of strongly measurable
functions are strongly measurable. By the $\pi$-$\lambda$ theorem $\mathcal{D}$ contains all measurable sets.

(2) By (1) the integral in the statement is defined, since $|m|$ is finite. Let $\rho(D)$ be its value. Then
$\rho(A\times C)=\int B(dm,1_An(C))=B(m(A),n(C))$. Let $D$ be the union of a disjoint sequence $(D_k)$ of measurable sets. The functions
$x\mapsto n\big(\bigcup_{k\leq N}(D_k)_x\big)$ converge to $x\mapsto n(D_x)$ at every point as $N\to\infty$, and their norms are at most a
constant. By dominated convergence $\sum_{k\leq N}\rho(D_k)\to\rho(D)$. So $\rho$ is a vector measure. It is unique by
{prf:ref}`prop-rules-for-vector-measures`(4), since the sets $A\times C$ generate the $\sigma$-algebra of $X\times Y$ and form a
family that is closed under finite intersections and contains $X\times Y$.

(3) For every measurable set $D$ we have
$\|(m\otimes_Bn)(D)\|\leq\|B\|\int\|n(D_x)\|\,d|m|(x)\leq\|B\|\int|n|(D_x)\,d|m|(x)=\|B\|(|m|\otimes|n|)(D)$. The claim follows from
{prf:ref}`thm-variation-of-vector-measures`(1).
:::

:::{prf:theorem} Fubini's theorem for vector measures
:label: thm-fubini-vector-measures

Let $m$ and $n$ be vector measures of finite variation on measurable spaces $X$ and $Y$ with values in $E$ and $F$, and let
$f\colon X\times Y\to\mathbb{K}$ be integrable for $|m|\otimes|n|$. Then $f$ is integrable for $|m\otimes_Bn|$. The integral
$\int f(x,y)\,dn(y)\in F$ exists for almost every $x\in X$ for $|m|$, the integral $\int f(x,y)\,dm(x)\in E$ exists for almost every
$y\in Y$ for $|n|$, these functions are Bochner integrable for $|m|$ and for $|n|$, and

$$
\int f\,d(m\otimes_Bn)=\int B\Big(dm(x),\int f(x,y)\,dn(y)\Big)=\int B\Big(\int f(x,y)\,dm(x),dn(y)\Big).
$$
:::

:::{prf:proof}
The function $f$ is integrable for $|m\otimes_Bn|$ by {prf:ref}`thm-product-of-vector-measures`(3). We prove the claims about the first
iterated integral. The claims about the second one follow in the same way: the product may be built in the other order, and it is the same
vector measure by the uniqueness in {prf:ref}`thm-product-of-vector-measures`(2).

If $f=1_D$ for a measurable set $D$, then the claims are {prf:ref}`thm-product-of-vector-measures`(1) and (2). So they hold for simple
functions. In general let $(f_k)$ be a sequence of simple functions that converges to $f$ in $L^1(|m|\otimes|n|)$. By Tonelli's theorem
$f(x,\cdot)$ is integrable for $|n|$ for almost every $x$. For these $x$ let $\Phi(x)=\int f(x,y)\,dn(y)$, and let
$\Phi_k(x)=\int f_k(x,y)\,dn(y)$. Then $\|\Phi_k(x)-\Phi(x)\|\leq\int|f_k(x,y)-f(x,y)|\,d|n|(y)$, and so

$$
\int\|\Phi_k-\Phi\|\,d|m|\leq\int|f_k-f|\,d(|m|\otimes|n|)\to0.
$$

A subsequence of $(\Phi_k)$ converges to $\Phi$ almost everywhere, and so $\Phi$ is equal almost everywhere to a strongly measurable
function. Hence $\Phi$ is Bochner integrable, and $\int B(dm,\Phi_k)\to\int B(dm,\Phi)$. On the other side
$\int f_k\,d(m\otimes_Bn)\to\int f\,d(m\otimes_Bn)$, since $|m\otimes_Bn|\leq\|B\||m|\otimes|n|$.
:::

(sec-ivm-bounded)=
## Bounded functions

The integral of a bounded scalar function exists for every vector measure, also if its variation is infinite.

:::{prf:theorem} Integrals of bounded functions
:label: thm-integral-of-bounded-functions

Let $m$ be a vector measure on $X$ with values in $F$, and let $\mathcal{M}_b(X)$ be the Banach space of the bounded measurable functions
$X\to\mathbb{K}$ with the supremum norm.

1. There is exactly one bounded operator $I_m\colon\mathcal{M}_b(X)\to F$ with $I_m(1_A)=m(A)$ for every measurable set $A$. Its norm
   is $\|m\|(X)$, and $\|I_m(1_Af)\|\leq\sup_{x\in A}|f(x)|\cdot\|m\|(A)$ for every $f\in\mathcal{M}_b(X)$ and every measurable set $A$.
1. (Bounded convergence) Let $(f_k)$ be a sequence in $\mathcal{M}_b(X)$ that converges at every point to a function $f$, and suppose
   that $\sup_k\sup_x|f_k(x)|<\infty$. Then $I_m(f_k)\to I_m(f)$.
1. If $m$ has $\sigma$-finite variation and $f\in\mathcal{M}_b(X)$ is integrable for $|m|$, then $I_m(f)=\int f\,dm$.
:::

:::{prf:proof}
(1) For a function $h=\sum_{i=1}^nc_i1_{A_i}$ with a partition $A_1,\dots,A_n$ of $X$ let $I_m(h)=\sum_ic_im(A_i)$. This does not depend
on the partition, and it is linear in $h$, as we see by passing to common refinements of partitions. For $x^*\in F^*$ with $\|x^*\|\leq1$
we have

$$
|\langle x^*,I_m(h)\rangle|\leq\sum_i|c_i||\langle x^*,m(A_i)\rangle|\leq\sup_x|h(x)|\cdot|x^*\circ m|(X).
$$

By the Hahn–Banach theorem $\|I_m(h)\|\leq\sup|h|\cdot\|m\|(X)$, and $\|m\|(X)$ is finite by
{prf:ref}`thm-boundedness-of-vector-measures`(3). The functions $h$ are dense in $\mathcal{M}_b(X)$, and so $I_m$ extends uniquely to
$\mathcal{M}_b(X)$, with norm at most $\|m\|(X)$. The last inequality in (1) follows if we apply this to the restriction $m|_A$, because
$I_m(1_Af)=I_{m|_A}(f)=I_{m|_A}(1_Af)$. For the norm let $\|x^*\|\leq1$, let $A_1,\dots,A_n$ be a partition of $X$, and choose numbers
$c_i$ of absolute value $1$ with $c_i\langle x^*,m(A_i)\rangle=|\langle x^*,m(A_i)\rangle|$. Then
$\sum_i|\langle x^*,m(A_i)\rangle|=\langle x^*,I_m(\sum_ic_i1_{A_i})\rangle\leq\|I_m\|$, and so $\|m\|(X)\leq\|I_m\|$.

(2) Let $K$ be a bound for the numbers $|f_k(x)|$, let $\varepsilon>0$, and let $A_k$ be the set of the points $x$ such that
$|f_j(x)-f(x)|>\varepsilon$ for some $j\geq k$. The sets $A_k$ decrease, and their intersection is empty. By (1) and
{prf:ref}`thm-boundedness-of-vector-measures`(4)

$$
\|I_m(f_k)-I_m(f)\|\leq2K\|m\|(A_k)+\varepsilon\|m\|(X)\to\varepsilon\|m\|(X)\qquad(k\to\infty).
$$

This holds for every $\varepsilon>0$.

(3) There is an increasing sequence $(X_j)$ of measurable sets with union $X$ and $|m|(X_j)<\infty$. The operators $I_m$ and
$f\mapsto\int f\,dm$ agree at the functions $1_A$ with $A\subseteq X_j$. By uniform approximation with simple functions they agree at
$1_{X_j}f$. For $j\to\infty$ the claim follows from (2) and from dominated convergence for $|m|$.
:::

% history

Bartle introduced in 1956 a general integral of a function with values in a Banach space with respect to a finitely additive set function
with values in another one, by means of a bilinear map {cite:p}`Bartle1956`; the example of the work of a force is his (p. 337,
footnote of {cite}`Bartle1956`). His integral is defined with the help of a semivariation instead of the variation, and so it exists for more
functions than the integral of this page. He remarks that Vitali's convergence theorem and the bounded convergence theorem remain valid
for it, while the dominated convergence theorem does not in its natural form (p. 337 of {cite}`Bartle1956`). The integral with respect to
vector measures of finite variation is a main subject of a book by Dinculeanu of 1967 (p. 32 of {cite}`DiestelUhl1977`), which we have not
seen.

The text follows the formalisation in Mathlib for the integral, for densities, and for products, Cohn (Section 4.1 of {cite}`Cohn2013`) for
complex measures, and Diestel and Uhl (Sections I.1 and II.4 of {cite}`DiestelUhl1977`) for bounded functions, with a direct proof of the
bounded convergence theorem.

% formalisation-note

The formalisation links on this page point to Mathlib. The integral is in `Mathlib/MeasureTheory/VectorMeasure/Integral.lean`
(by Yoh Tanimoto, Yongxi Lin, and Sébastien Gouëzel), and densities and products are in
`Mathlib/MeasureTheory/VectorMeasure/WithDensityVec.lean` and `Mathlib/MeasureTheory/VectorMeasure/Prod.lean` (both by
Sébastien Gouëzel).
