(sec-nullstellensatz)=
# Hilbert's Nullstellensatz

Hilbert's Nullstellensatz describes the polynomials that vanish at all common zeros of given polynomials: over an algebraically closed
field, some power of such a polynomial is a combination of the given ones with polynomial coefficients. It gives a correspondence between ideals
of a polynomial ring and sets of zeros. For example, a system $f_1=\dots=f_r=0$ of polynomial equations with complex coefficients
has no solution in complex numbers if and only if there are polynomials $g_i$ with $g_1f_1+\cdots+g_rf_r=1$.

This page contains Noether's normalisation theorem ({prf:ref}`thm-noether-normalisation`) and its consequence that a field that is finitely
generated as an algebra over a field $k$ is a finite extension of $k$ ({prf:ref}`cor-zariski-lemma`); the maximal ideals of finitely generated algebras
({prf:ref}`cor-maximal-ideals-polynomial-rings`); algebraic sets and their ideals ({prf:ref}`def-algebraic-set`); the
Nullstellensatz ({prf:ref}`thm-nullstellensatz`) and the correspondence between radical ideals and algebraic sets
({prf:ref}`cor-nullstellensatz-correspondence`); Jacobson rings ({prf:ref}`def-jacobson-ring`) and the general form of
the Nullstellensatz for finitely generated algebras over them ({prf:ref}`thm-nullstellensatz-jacobson-rings`); and examples
({prf:ref}`ex-nullstellensatz`).

**Conventions.** On this page every ring is commutative with an identity element $1$. An *algebra* over a ring $R$ is a
ring $A$ with a homomorphism $R\to A$, and it is *finitely generated* if it is generated as a ring by the image of $R$ and finitely many
elements. A field $k$ is regarded as a subring of every $k$-algebra that is not zero. Elements $y_1,\dots,y_n$ of a $k$-algebra $A$ are
*algebraically independent* over $k$ if $f(y_1,\dots,y_n)\neq0$ for every nonzero polynomial $f\in k[X_1,\dots,X_n]$; then $k[y_1,\dots,y_n]$ is isomorphic to the
polynomial ring in $n$ variables. For $n=0$ the polynomial ring in $n$ variables is $k$. Integral elements are those of {prf:ref}`def-integral-element`.

:::{prf:theorem} Noether's normalisation theorem
:label: thm-noether-normalisation

Let $k$ be a field and let $A$ be a finitely generated $k$-algebra that is not zero. There are $n\geq0$ and algebraically independent elements
$y_1,\dots,y_n$ of $A$ such that $A$ is a finitely generated module over $k[y_1,\dots,y_n]$.
:::

:::{prf:proof}
We use induction on the number $m$ of elements $x_1,\dots,x_m$ that generate $A$ as a $k$-algebra. If they are algebraically independent, in particular
if $m=0$, there is nothing to prove. Otherwise there is a nonzero polynomial $f\in k[X_1,\dots,X_m]$ with $f(x_1,\dots,x_m)=0$. Let $N$ be an integer that is larger than all exponents of
the variables in $f$. Put $z_i=x_i-x_1^{N^{i-1}}$ for $i=2,\dots,m$, and
$$
g(X_1,Z_2,\dots,Z_m)=f\bigl(X_1,\,Z_2+X_1^{N},\,\dots,\,Z_m+X_1^{N^{m-1}}\bigr).
$$
Then $g(x_1,z_2,\dots,z_m)=0$. A monomial $X_1^{e_1}\cdots X_m^{e_m}$ of $f$ becomes a polynomial in which the highest power of $X_1$ is the one with the exponent
$e_1+e_2N+\cdots+e_mN^{m-1}$, and this power has the coefficient $1$. As $0\leq e_i<N$, these exponents are different for different monomials. So
$g=cX_1^d+g_1X_1^{d-1}+\cdots+g_d$ with a nonzero $c\in k$, the largest exponent $d$, and $g_j\in k[Z_2,\dots,Z_m]$. If $d=0$, then $f$ is the constant $c$, and
$c=0$ in $A$, which is excluded because $A\neq0$. So $d\geq1$, and $c^{-1}g(x_1,z_2,\dots,z_m)=0$ shows that $x_1$ is integral over the subring $A'=k[z_2,\dots,z_m]$. As
$A=A'[x_1]$, the ring $A$ is a finitely generated $A'$-module, by {prf:ref}`cor-integral-closure-is-a-ring`(1). By the induction hypothesis $A'$ is a finitely generated module over a ring
$k[y_1,\dots,y_n]$ with algebraically independent $y_i$, and therefore so is $A$.
:::

:::{prf:corollary} Zariski's lemma
:label: cor-zariski-lemma

Let $k$ be a field. If a finitely generated $k$-algebra $L$ is a field, then it is an extension of $k$ of finite degree.
:::

:::{prf:proof}
Let $y_1,\dots,y_n$ be as in {prf:ref}`thm-noether-normalisation` for $A=L$. By {prf:ref}`cor-integral-closure-is-a-ring`(1), $L$ is integral over $k[y_1,\dots,y_n]$, so this ring
is a field, by {prf:ref}`lem-integral-extensions-of-fields`. A polynomial ring in $n\geq1$ variables is not a field, since the variables are not invertible. So $n=0$, and $L$ is a
finitely generated $k$-module.
:::

:::{prf:corollary} Maximal ideals of finitely generated algebras
:label: cor-maximal-ideals-polynomial-rings

Let $k$ be a field.

1. If $A\to B$ is a homomorphism of $k$-algebras and $B$ is finitely generated, then the preimage in $A$ of every maximal ideal of $B$ is maximal.
1. If $k$ is algebraically closed, then the maximal ideals of $k[X_1,\dots,X_n]$ are the ideals
   $\mathfrak{m}_a=(X_1-a_1,\dots,X_n-a_n)$ with $a=(a_1,\dots,a_n)\in k^n$, and $a$ is determined by $\mathfrak{m}_a$. The ideal $\mathfrak{m}_a$ consists of the polynomials $f$ with $f(a)=0$.

:::

:::{prf:proof}
(1) Let $\mathfrak{n}$ be a maximal ideal of $B$ and $\mathfrak{m}$ its preimage. By {prf:ref}`cor-zariski-lemma` the field $B/\mathfrak{n}$ has finite degree over $k$, so it is
integral over $k$ and over its subring $A/\mathfrak{m}$. By {prf:ref}`lem-integral-extensions-of-fields`, $A/\mathfrak{m}$ is a field.

(2) Every polynomial $f$ can be written as a polynomial in $X_1-a_1,\dots,X_n-a_n$, with the constant term $f(a)$. So $\mathfrak{m}_a$ is the kernel of the surjective homomorphism
$k[X_1,\dots,X_n]\to k$ with $f\mapsto f(a)$, and it is maximal. If $\mathfrak{m}_a=\mathfrak{m}_b$, then $X_i-a_i$ vanishes at $b$, so $a=b$. Let $\mathfrak{m}$ be any maximal ideal. By {prf:ref}`cor-zariski-lemma` the
field $k[X_1,\dots,X_n]/\mathfrak{m}$ has finite degree over $k$, so it is $k$. So for every $i$ there is $a_i\in k$ with $X_i-a_i\in\mathfrak{m}$. Then
$\mathfrak{m}_a\subseteq\mathfrak{m}$, and the two ideals are equal, since $\mathfrak{m}_a$ is maximal.
:::

:::{prf:definition} Algebraic sets
:label: def-algebraic-set

Let $k$ be a subfield of an algebraically closed field $K$, and let $n\geq0$. For a set $F\subseteq k[X_1,\dots,X_n]$ and a set $V\subseteq K^n$ let
$$
\begin{aligned}
\mathcal{V}(F)&=\{a\in K^n:f(a)=0\text{ for all }f\in F\},\\
\mathcal{I}(V)&=\{f\in k[X_1,\dots,X_n]:f(a)=0\text{ for all }a\in V\}.
\end{aligned}
$$
The sets $\mathcal{V}(F)$ are the *algebraic sets* in $K^n$ that are defined over $k$, and $\mathcal{I}(V)$ is the *ideal* of $V$. Here $\mathcal{V}(F)=\mathcal{V}(I)$ for the ideal $I$ generated
by $F$. An algebraic set defined over $k$ is *irreducible* over $k$ if it is not empty and is not the union of two algebraic sets defined over $k$ that are different from it.
:::

:::{prf:theorem} Hilbert's Nullstellensatz
:label: thm-nullstellensatz

Let $k$ be a subfield of an algebraically closed field $K$, and let $I$ be an ideal of $k[X_1,\dots,X_n]$.

1. If $I$ does not contain $1$, then there is $a\in K^n$ with $f(a)=0$ for all $f\in I$, that is, $\mathcal{V}(I)\neq\varnothing$.
1. If $f\in k[X_1,\dots,X_n]$ vanishes at every point of $\mathcal{V}(I)$, then $f^m\in I$ for some $m\geq1$. So $\mathcal{I}(\mathcal{V}(I))=\sqrt{I}$.

:::

:::{prf:proof}
(1) By {prf:ref}`cor-maximal-ideals-exist` there is a maximal ideal $\mathfrak{m}\supseteq I$. By {prf:ref}`cor-zariski-lemma` the field $L=k[X_1,\dots,X_n]/\mathfrak{m}$ has finite degree over $k$. An
algebraic extension of $k$ has a homomorphism over $k$ into the algebraically closed field $K$. Let $a_i\in K$ be the image of the class of $X_i$ under such a homomorphism $L\to K$. For
$f\in\mathfrak{m}$ the element $f(a_1,\dots,a_n)$ is the image of the class of $f$, which is zero.

(2) We may assume that $f\neq0$. In the polynomial ring $k[X_1,\dots,X_n,Y]$ in $n+1$ variables let $J$ be the ideal generated by $I$ and $1-Yf$. If $(a,b)\in K^n\times K$ were a common zero of $J$, then
$a\in\mathcal{V}(I)$, so $f(a)=0$, and $1-bf(a)=1$ would not be zero. So $J$ has no zeros, and $1\in J$ by (1). Hence
$$
1=\sum_ig_i(X_1,\dots,X_n,Y)\,f_i+h(X_1,\dots,X_n,Y)\,(1-Yf)
$$
with finitely many $f_i\in I$ and polynomials $g_i,h$. We substitute $1/f$ for $Y$, in the field of rational functions $k(X_1,\dots,X_n)$, and multiply by a power $f^m$ with $m\geq1$ that is at least the degree of every $g_i$ in $Y$. This gives
$f^m=\sum_i\bigl(f^mg_i(X_1,\dots,X_n,1/f)\bigr)f_i$, where the coefficients are polynomials. So $f^m\in I$.

This shows that $\mathcal{I}(\mathcal{V}(I))\subseteq\sqrt{I}$. If $f^m\in I$, then $f(a)^m=0$ for $a\in\mathcal{V}(I)$, and hence $f(a)=0$. So the other inclusion holds too.
:::

:::{prf:corollary} Ideals and algebraic sets
:label: cor-nullstellensatz-correspondence

Let $k$ be a subfield of an algebraically closed field $K$. The maps $I\mapsto\mathcal{V}(I)$ and $V\mapsto\mathcal{I}(V)$ are mutually inverse bijections, which reverse inclusions, between the ideals $I$ of
$k[X_1,\dots,X_n]$ with $\sqrt{I}=I$ and the algebraic sets in $K^n$ that are defined over $k$. Under these bijections the prime ideals correspond to the sets that are irreducible over $k$. If $k=K$, then the maximal ideals correspond
to the sets with one point.
:::

:::{prf:proof}
Both maps reverse inclusions. If $V=\mathcal{V}(F)$, then $F\subseteq\mathcal{I}(V)$, and so $V\subseteq\mathcal{V}(\mathcal{I}(V))\subseteq\mathcal{V}(F)=V$. The ideal $\mathcal{I}(V)$ is equal to its radical, since $f(a)^m=0$ implies
$f(a)=0$. If $\sqrt{I}=I$, then $\mathcal{I}(\mathcal{V}(I))=I$ by {prf:ref}`thm-nullstellensatz`(2). This proves the first statement; prime ideals are equal to their radicals.

Let $V$ be an algebraic set defined over $k$. It is empty if and only if $\mathcal{I}(V)$ contains $1$. Let $V$ be irreducible and let $f_1f_2\in\mathcal{I}(V)$. Then $V$ is the union of the algebraic sets $V_i=\mathcal{V}(\mathcal{I}(V)\cup\{f_i\})$ for $i=1,2$. So
$V_i=V$ for some $i$, and $f_i\in\mathcal{I}(V)$. Hence $\mathcal{I}(V)$ is a prime ideal. If $V\neq\varnothing$ is not irreducible, then $V=V_1\cup V_2$ with smaller algebraic sets $V_1,V_2$ defined over $k$. By the first statement there are
$f_i\in\mathcal{I}(V_i)\setminus\mathcal{I}(V)$, and $f_1f_2\in\mathcal{I}(V)$. So $\mathcal{I}(V)$ is not prime.

If $k=K$, then the maximal ideals are the ideals $\mathfrak{m}_a=\mathcal{I}(\{a\})$, by {prf:ref}`cor-maximal-ideals-polynomial-rings`(2), and $\mathcal{V}(\mathfrak{m}_a)=\{a\}$.
:::

:::{prf:definition} Jacobson rings
:label: def-jacobson-ring

A commutative ring $R$ is a *Jacobson ring*, or a *Hilbert ring*, if every prime ideal of $R$ is an intersection of maximal ideals of $R$.
:::

:::{prf:theorem} The Nullstellensatz over Jacobson rings
:label: thm-nullstellensatz-jacobson-rings

Let $R$ be a Jacobson ring and let $A$ be a finitely generated $R$-algebra.

1. If $\mathfrak{n}$ is a maximal ideal of $A$, then its preimage $\mathfrak{m}$ in $R$ is a maximal ideal, and $A/\mathfrak{n}$ is an extension of
   $R/\mathfrak{m}$ of finite degree.
1. $A$ is a Jacobson ring.

Fields and the ring $\mathbb{Z}$ are Jacobson rings. So every finitely generated algebra over a field and every ring $A$ that is generated by finitely many elements are Jacobson rings, and in the latter case
$A/\mathfrak{n}$ is a finite field for every maximal ideal $\mathfrak{n}$ of $A$.
:::

:::{prf:proof}
If $J$ is an ideal of a Jacobson ring $R$, then $R/J$ is a Jacobson ring, by the correspondence of {prf:ref}`prop-prime-ideal-quotients`(4).

(1) Let $L=A/\mathfrak{n}$. The integral domain $\overline{R}=R/\mathfrak{m}$ is a subring of the field $L$, it is a Jacobson ring, and $L$ is generated by $\overline{R}$ and finitely many elements $x_1,\dots,x_r$. Let $F\subseteq L$ be the field of fractions of
$\overline{R}$. By {prf:ref}`cor-zariski-lemma`, $L$ has finite degree over $F$. So every $x_i$ is a root of a polynomial over $F$ with leading coefficient $1$. Let $d\in\overline{R}$ be a nonzero common denominator of the coefficients
of these $r$ polynomials. Then the $x_i$ are integral over the subring $\overline{R}[1/d]$ of $F$, and so is $L$, by {prf:ref}`cor-integral-closure-is-a-ring`. By {prf:ref}`lem-integral-extensions-of-fields` the ring $\overline{R}[1/d]$ is a field.
As $(0)$ is a prime ideal of $\overline{R}$ and an intersection of maximal ideals, there is a maximal ideal $\mathfrak{m}'$ of $\overline{R}$ with $d\notin\mathfrak{m}'$. It contains no power of $d$. The ring
$\overline{R}[1/d]$ is the localisation of $\overline{R}$ at the powers of $d$. By {prf:ref}`thm-primes-of-a-localisation` the ideal $\mathfrak{m}'$ is the intersection of $\overline{R}$ with a prime ideal of this field, that is, with $(0)$. So $\mathfrak{m}'=(0)$, and
$\overline{R}$ is a field. Hence $\mathfrak{m}$ is maximal, and $F=\overline{R}$.

(2) Let $\mathfrak{q}$ be a prime ideal of $A$ and let $b\in A\setminus\mathfrak{q}$. We have to find a maximal ideal of $A$ that contains $\mathfrak{q}$ but not $b$. The ring $\overline{A}=A/\mathfrak{q}$ is an integral domain; let $\overline{b}\neq0$ be the class of $b$. The ring
$C=\overline{A}[1/\overline{b}]$ is a finitely generated $R$-algebra and not zero. Let $\mathfrak{n}'$ be a maximal ideal of $C$, let $\mathfrak{n}$ be its preimage in $A$, and let $\mathfrak{m}$ be its preimage in $R$. Then $\mathfrak{q}\subseteq\mathfrak{n}$, and $b\notin\mathfrak{n}$, because
$\overline{b}$ is invertible in $C$. By (1), $R/\mathfrak{m}$ is a field over which $C/\mathfrak{n}'$ has finite degree. The integral domain $A/\mathfrak{n}$ lies between these two fields. So it is integral over $R/\mathfrak{m}$, and it is a field by
{prf:ref}`lem-integral-extensions-of-fields`. So $\mathfrak{n}$ is maximal.

The only prime ideal of a field is $(0)$, and it is maximal. The nonzero prime ideals of $\mathbb{Z}$ are maximal, and $(0)$ is the intersection of the ideals $(p)$ for all prime numbers $p$, since a nonzero integer has only finitely many prime divisors.
So fields and $\mathbb{Z}$ are Jacobson rings. Let $A$ be generated by finitely many elements. It is a finitely generated $\mathbb{Z}$-algebra, and for a maximal ideal $\mathfrak{n}$ of $A$ the field $A/\mathfrak{n}$ has finite degree over a field
$\mathbb{Z}/(p)$, by (1). So it is finite.
:::

:::{prf:example} Zeros, normalisation, and a discrete valuation ring
:label: ex-nullstellensatz

The polynomial $X^2+1$ has no zeros in $\mathbb{R}$, although it generates a proper ideal $I$ of $\mathbb{R}[X]$. So the zeros in {prf:ref}`thm-nullstellensatz` must be taken in an algebraically closed field. For $k=\mathbb{R}$ and $K=\mathbb{C}$ we have
$\mathcal{V}(I)=\{i,-i\}$. This set is irreducible over $\mathbb{R}$, because $I$ is a prime ideal ({prf:ref}`cor-nullstellensatz-correspondence`), but over $\mathbb{C}$ it is the union of two sets with one point.

Let $k$ be a field and $A=k[X,Y]/(XY-1)$, and let $x$ and $y$ be the classes of $X$ and $Y$. The element $y=x^{-1}$ is not integral over $k[x]$, because $k[x]$ is a unique factorisation domain and hence integrally closed ({prf:ref}`prop-integrally-closed-domains`(1)). The proof of
{prf:ref}`thm-noether-normalisation` replaces $y$ by $z=y-x^2$, where $N=2$. Then $x^3+zx-1=0$, so $x$ is integral over $k[z]$, and $A=k[z][x]$ is a finitely generated module over $k[z]$.

If finitely many polynomials in $\mathbb{Z}[X_1,\dots,X_n]$ generate an ideal $I$ that does not contain $1$, then they have a common zero in a finite field: the field $\mathbb{Z}[X_1,\dots,X_n]/\mathfrak{n}$, for a maximal ideal $\mathfrak{n}\supseteq I$, is finite by
{prf:ref}`thm-nullstellensatz-jacobson-rings`, and the classes of the variables are the coordinates of a common zero.

A discrete valuation ring $R$ is not a Jacobson ring, since its prime ideal $(0)$ is not an intersection of maximal ideals: there is only one maximal ideal $\mathfrak{m}$, and $\mathfrak{m}\neq(0)$. For such a ring {prf:ref}`thm-nullstellensatz-jacobson-rings`(1) fails. If $\mathfrak{m}=(t)$, then
the finitely generated $R$-algebra $R[1/t]$ is the field of fractions of $R$, by {prf:ref}`thm-discrete-valuation-rings`(3), and the preimage in $R$ of its maximal ideal $(0)$ is $(0)$, which is not maximal.
:::

% history

Hilbert proved the Nullstellensatz for homogeneous polynomials in 1893, in his second long paper
on invariants: if the forms $F,F',F'',\dots$ of a finite or infinite system vanish at all common
zeros of the forms $f_1,\dots,f_m$, then there is a number $r$ such that every product of $r$
forms of the system is a combination of $f_1,\dots,f_m$ with forms as coefficients (Section 3, pp.
320–321 of {cite}`Hilbert1893Invariantensysteme`). The same paper begins with a lemma: given
finitely many forms, there are algebraically independent forms that are polynomials in them and
over which they are integral (Section 1, p. 316 of {cite}`Hilbert1893Invariantensysteme`).

In her proof of 1926 that the invariants of a finite linear group over a field of characteristic
$p$ are finitely generated, Noether used this lemma, with a reference to Hilbert, for integral
domains that are finitely generated over a field. For infinite coefficient fields she takes linear
combinations of the generators (pp. 31–32 of {cite}`Noether1926`). The substitution with powers of
one variable in the proof of {prf:ref}`thm-noether-normalisation`, which works over every field,
is that of the book of Lang (Chapter VIII, Theorem 2.1 of {cite}`Lang2002`) and of the Stacks
Project (Tag 00OW of {cite}`StacksProject`).

The deduction of part (2) of {prf:ref}`thm-nullstellensatz` from part (1) by means of an
additional variable is the content of a one-page paper that Rabinowitsch published in 1930
{cite:p}`Rabinowitsch1930`. Jacobson rings were studied by Goldman and by Krull, according to the
book of Matsumura (p. 34 of {cite}`Matsumura1986`). The statements on finitely generated
algebras over them in {prf:ref}`thm-nullstellensatz-jacobson-rings` are in the third part of the
fourth chapter of the *Éléments de géométrie algébrique*, of 1966, which refers to the volume of
Bourbaki on commutative algebra for a part of the proof (10.4.3, 10.4.5, and 10.4.6 of
{cite}`EGAIV3`).

The text on this page follows the books of Matsumura (Section 5 of {cite}`Matsumura1986`), Lang
(Chapter IX, Sections 1 and 2 of {cite}`Lang2002`), and Jacobson (Section 7.12 of
{cite}`Jacobson1989`) and, for Jacobson rings, the Stacks Project (Tag 00FZ of
{cite}`StacksProject`).
The Nullstellensatz is also proved in the second of the two books of Knapp on algebra (Theorem 7.1
of {cite}`Knapp2016b`). The first contains the extension of homomorphisms into an algebraically
closed field (Theorem 9.23 of {cite}`Knapp2016a`), which the proof uses. Both books are freely
available.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib Noether's normalisation theorem is in `Mathlib/RingTheory/NoetherNormalization.lean` (by Riccardo Brasca, Sihan Su, Wan Lin, and Xiaoyang Su). The Nullstellensatz is in
`Mathlib/RingTheory/Nullstellensatz.lean`, and Jacobson rings are in `Mathlib/RingTheory/Jacobson/Ring.lean` (both by Devon Tuma).

{prf:ref}`cor-maximal-ideals-polynomial-rings`(1), the generators of the ideals $\mathfrak{m}_a$, and the statement that $a$ is determined by $\mathfrak{m}_a$ were not found in Mathlib, but they are in Tau Ceti, in the files
`Jacobson/FiniteType.lean`, `MvPolynomial/Ideal.lean`, `MvPolynomial/Ideal/Point.lean`, and `Nullstellensatz.lean` of the directory `TauCeti/RingTheory`. These files are by the Tau Ceti contributors.
