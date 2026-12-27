---
description: "The infinite places of a number field come from its embeddings in the complex numbers, which make its ring of integers a lattice in a real vector space."
---

(sec-infinite-places-number-field)=
# Infinite places and the canonical embedding of a number field

An infinite place of a number field $K$ is an absolute value of the form $x\mapsto|\sigma(x)|$,
where $\sigma$ is a homomorphism from $K$ into the field of complex numbers. Together these
homomorphisms embed $K$ in a real vector space whose dimension is the degree of $K$, and the ring
of integers of $K$ becomes a lattice in this space, so that questions about algebraic integers can
be treated as questions about lattices. Two homomorphisms give the same infinite place if and only
if they are equal or complex conjugates of each other. For example, $\mathbb{Q}(\sqrt2)$ has the
two infinite places $a+b\sqrt2\mapsto|a+b\sqrt2|$ and $a+b\sqrt2\mapsto|a-b\sqrt2|$, and
$\mathbb{Q}(\sqrt{-2})$ has only one. The volume of the fundamental parallelotope of the lattice
is determined by the discriminant of $K$ and the number of the infinite places for which the
values of $\sigma$ are not all real.

This page contains

- the real and the nonreal embeddings and the signature of a number field ({prf:ref}`def-embeddings-number-field`, {prf:ref}`prop-embeddings-number-field`);
- the infinite places ({prf:ref}`prop-equal-infinite-places`, {prf:ref}`def-infinite-places`) and the formula for the norm ({prf:ref}`prop-infinite-places-norm`);
- the finiteness of the set of the algebraic integers in $K$ with bounded conjugates, and the roots of unity in $K$ ({prf:ref}`thm-integers-bounded-conjugates`), and a condition for an algebraic integer to generate the field ({prf:ref}`lem-one-large-place`);
- the canonical embedding ({prf:ref}`def-canonical-embedding`), the covolume of the images of ideals ({prf:ref}`thm-canonical-embedding-covolume`), and the density of the image of $K$ ({prf:ref}`cor-canonical-embedding-density`);
- examples ({prf:ref}`ex-infinite-places`).

**Conventions.** On this page $K$ is a number field of degree $n$ and $\mathcal{O}_K$ is its ring of integers. An *embedding* of $K$ is a homomorphism from $K$ into $\mathbb{C}$. The trace and the norm of $x\in K$ are $\operatorname{Tr}(x)=\operatorname{Tr}_{K/\mathbb{Q}}(x)$ and
$\operatorname{N}(x)=\operatorname{N}_{K/\mathbb{Q}}(x)$.

:::{prf:definition} Real and nonreal embeddings, signature
:label: def-embeddings-number-field

An embedding $\sigma$ of $K$ is *real* if $\sigma(K)\subseteq\mathbb{R}$, and *nonreal* otherwise. The *conjugate* of $\sigma$ is the embedding $\bar\sigma$ with $\bar\sigma(x)=\overline{\sigma(x)}$. So $\sigma$ is real if and only if $\bar\sigma=\sigma$, and the nonreal embeddings form pairs
$\{\sigma,\bar\sigma\}$. Let $r_1$ be the number of the real embeddings and $r_2$ the number of these pairs. The pair $(r_1,r_2)$ is called the *signature* of $K$. The field $K$ is *totally real* if $r_2=0$, and *totally complex* if $r_1=0$.
:::

:::{prf:proposition} Number of embeddings
:label: prop-embeddings-number-field

1. The field $K$ has exactly $n$ embeddings, so $n=r_1+2r_2$. If $n$ is odd, then $r_1\geq1$.
1. Let $K=\mathbb{Q}(\theta)$, and let $f$ be the minimal polynomial of $\theta$ over $\mathbb{Q}$. Then $\sigma\mapsto\sigma(\theta)$ is a bijection from the set of embeddings onto the set of complex roots of $f$. So $r_1$ is the number of the real roots of $f$.
1. If $K/\mathbb{Q}$ is a Galois extension, then $K$ is totally real or totally complex.

:::

:::{prf:proof}
(1) The extension $K/\mathbb{Q}$ is separable by {prf:ref}`thm-perfect-fields`, and hence it has $n$ embeddings by {prf:ref}`thm-separable-degree`(3).

(2) The first statement is {prf:ref}`prop-simple-extension-homomorphisms`. The embedding $\sigma$ is real if and only if $\sigma(\theta)$ is real, because $\sigma(K)=\mathbb{Q}(\sigma(\theta))$.

(3) Let $\sigma$ be an embedding, and let $G$ be the Galois group. The embeddings $\sigma\tau$ with $\tau\in G$ are different, and $G$ has $n$ elements by {prf:ref}`thm-galois-characterisations`(2). So these are all embeddings of $K$. They have the same image $\sigma(K)$. If it is contained in $\mathbb{R}$, then
$K$ is totally real, and otherwise $K$ is totally complex.
:::

:::{prf:proposition} Embeddings with the same absolute value
:label: prop-equal-infinite-places

Let $\sigma$ and $\tau$ be embeddings of $K$, and let $s$ be a positive real number with $|\tau(x)|=|\sigma(x)|^s$ for all $x\in K$. Then $s=1$, and $\tau=\sigma$ or $\tau=\bar\sigma$.
:::

:::{prf:proof}
For $x=2$ we get $2=2^s$. So $s=1$. By {prf:ref}`thm-primitive-element` we have $K=\mathbb{Q}(\theta)$ for some $\theta\in K$. For every rational number $r$
$$
|\sigma(\theta+r)|^2=|\sigma(\theta)|^2+2r\operatorname{Re}\sigma(\theta)+r^2,
$$
and the same formula holds for $\tau$. The left-hand sides for $\sigma$ and $\tau$ are equal. With $r=0$ and $r=1$ we see that $\sigma(\theta)$ and $\tau(\theta)$ have the same absolute value and the same real part. So $\tau(\theta)$ is $\sigma(\theta)$ or its complex conjugate, and since $\theta$
generates $K$, we get $\tau=\sigma$ or $\tau=\bar\sigma$.
:::

:::{prf:definition} Infinite places
:label: def-infinite-places

An *infinite place* of $K$ is a function $v\colon K\to\mathbb{R}$ of the form $v(x)=|\sigma(x)|$ with an embedding $\sigma$ of $K$. We write $|x|_v$ for $v(x)$. By {prf:ref}`prop-equal-infinite-places` the embedding $\sigma$ is determined by $v$ up to complex conjugation. The place $v$ is called *real* if
$\sigma$ is real, and *complex* otherwise. We put $K_v=\mathbb{R}$ and $n_v=1$ if $v$ is real, and $K_v=\mathbb{C}$ and $n_v=2$ if $v$ is complex. For every infinite place $v$ we choose an embedding $\sigma_v$ with $|x|_v=|\sigma_v(x)|$. So $K$ has $r_1$ real and $r_2$ complex places, and $\sum_vn_v=r_1+2r_2=n$.
:::

The field $\mathbb{Q}$ has only one infinite place, the usual absolute value. By Ostrowski's theorem ({prf:ref}`thm-ostrowski-rational-numbers`) every absolute value on $\mathbb{Q}$ that is not trivial is a power of it or a power of a $p$-adic absolute value for a prime number $p$. The non-Archimedean absolute values are treated on [](#sec-non-archimedean-absolute-values).

:::{prf:proposition} Trace and norm by infinite places
:label: prop-infinite-places-norm

Let $x\in K$. The following products and the sum are over all infinite places $v$ of $K$.

1. We have $\operatorname{Tr}(x)=\sum_vn_v\operatorname{Re}\sigma_v(x)$ and $|\operatorname{N}(x)|=\prod_v|x|_v^{n_v}$.
1. If $x\in\mathcal{O}_K$ and $x\neq0$, then $\prod_v|x|_v^{n_v}$ is a positive integer.
1. If $x\neq0$, then the sign of $\operatorname{N}(x)$ is $(-1)^m$, where $m$ is the number of the real places $v$ with $\sigma_v(x)<0$. In particular $\operatorname{N}(x)>0$ if $K$ is totally complex.

:::

:::{prf:proof}
By {prf:ref}`thm-trace-norm-embeddings`(2) the trace and the norm of $x$ are the sum and the product of the numbers $\sigma(x)$ for all embeddings $\sigma$. The two embeddings of a complex place $v$ contribute $\sigma_v(x)+\overline{\sigma_v(x)}=2\operatorname{Re}\sigma_v(x)$ to the sum and
$\sigma_v(x)\overline{\sigma_v(x)}=|x|_v^2$ to the product. This proves (1) and (3). If $x\in\mathcal{O}_K$, then $\operatorname{N}(x)$ is an integer by {prf:ref}`prop-trace-norm-integral`(1), and it is not zero if $x\neq0$ by {prf:ref}`prop-trace-norm-rules`(3). This proves (2).
:::

:::{prf:theorem} Algebraic integers with bounded conjugates
:label: thm-integers-bounded-conjugates

1. For every real number $C$ there are only finitely many $x\in\mathcal{O}_K$ with $|x|_v\leq C$ for all infinite places $v$.
1. If $x\in\mathcal{O}_K$ is not zero and $|x|_v\leq1$ for all infinite places $v$, then $x$ is a root of unity.
1. The roots of unity in $K$ are the elements $x\in\mathcal{O}_K$ with $|x|_v=1$ for all infinite places $v$. They form a finite cyclic group $\mu_K$. If $K$ has a real place, then $\mu_K=\{1,-1\}$.

:::

:::{prf:proof}
(1) Let $x$ be such an element, and let $\chi=t^n+c_1t^{n-1}+\dots+c_n$ be the characteristic polynomial of the multiplication by $x$. By {prf:ref}`thm-trace-norm-minimal-polynomial` it is a power of the minimal polynomial of $x$. So its coefficients are integers ({prf:ref}`prop-ring-of-integers`(3)), and $\chi(x)=0$. By
{prf:ref}`thm-trace-norm-embeddings`(2) we have $\chi=\prod_\sigma(t-\sigma(x))$, where $\sigma$ runs through the $n$ embeddings. So $c_k$ is, up to the sign, the sum of $\binom nk$ products of $k$ numbers whose absolute values are at most $C$, and $|c_k|\leq\binom nkC^k$. There are only finitely many polynomials $\chi$ with these properties, and each of them
has at most $n$ roots in $K$.

(2) All powers $x,x^2,x^3,\dots$ satisfy the same condition. By (1) two of them are equal, say $x^k=x^l$ with $k<l$. So $x^{l-k}=1$.

(3) If $x^m=1$ with $m\geq1$, then $x\in\mathcal{O}_K$, and $|x|_v^m=1$ for all $v$. The other inclusion is (2). By (1) the group $\mu_K$ is finite, and it is cyclic by {prf:ref}`thm-finite-multiplicative-subgroups`. If $v$ is a real place and $x\in\mu_K$, then $\sigma_v(x)$ is a real number with the absolute value $1$, so $\sigma_v(x)=\pm1$ and
$x=\pm1$.
:::

:::{prf:lemma} Algebraic integers that are large at one place
:label: lem-one-large-place

Let $v$ be an infinite place of $K$, and let $x\in\mathcal{O}_K$ be nonzero with $|x|_w<1$ for all infinite places $w\neq v$. If $v$ is real or $\sigma_v(x)$ is not a real number, then $K=\mathbb{Q}(x)$.
:::

:::{prf:proof}
By {prf:ref}`prop-infinite-places-norm`(2) the product of the numbers $|x|_w^{n_w}$ over all $w$ is at least $1$. So $|x|_v\geq1$. Let $F=\mathbb{Q}(x)$. The restriction of $\sigma_v$ to $F$ has exactly $[K:F]$ extensions to embeddings of $K$, by {prf:ref}`lem-homomorphism-count` and
{prf:ref}`thm-separable-degree`(3). Let $\tau$ be one of them. Then $\tau(x)=\sigma_v(x)$, and hence $|\tau(x)|\geq1$. So $\tau$ belongs to the place $v$, that is, $\tau=\sigma_v$ or $\tau=\bar\sigma_v$. If $v$ is real, then $\tau=\sigma_v$. If $\sigma_v(x)$ is not real, then
$\bar\sigma_v(x)\neq\sigma_v(x)$, and again $\tau=\sigma_v$. So $[K:F]=1$.
:::

:::{prf:definition} Canonical embedding, lattices, and covolume
:label: def-canonical-embedding

Let $K_{\mathbb{R}}=\prod_vK_v$, where $v$ runs through the infinite places of $K$. This is a real vector space of dimension $n$, and with the multiplication of coordinates it is a ring. The *canonical embedding* of $K$ is the injective ring homomorphism
$$
j\colon K\to K_{\mathbb{R}},\qquad j(x)=(\sigma_v(x))_v.
$$
We identify $K_{\mathbb{R}}$ with $\mathbb{R}^n$ by the coordinates $z_v$ of the real places $v$ and the coordinates $\operatorname{Re}z_v$ and $\operatorname{Im}z_v$ of the complex places $v$.

A *lattice* in $\mathbb{R}^n$ is a subgroup $\Lambda$ that is generated by a basis $b_1,\dots,b_n$ of the real vector space $\mathbb{R}^n$. Its *covolume* $\operatorname{covol}(\Lambda)$ is the absolute value of the determinant of the matrix with the columns $b_1,\dots,b_n$. It does not depend on the basis,
because two $\mathbb{Z}$-bases of $\Lambda$ differ by a matrix in $M_n(\mathbb{Z})$ with the determinant $\pm1$ ({prf:ref}`prop-bases-of-free-modules`(2)).
:::

:::{prf:theorem} Covolume and discriminant
:label: thm-canonical-embedding-covolume

1. Let $x_1,\dots,x_n\in K$, and let $T\in M_n(\mathbb{R})$ be the matrix with the columns $j(x_1),\dots,j(x_n)$. Then $\operatorname{disc}_{K/\mathbb{Q}}(x_1,\dots,x_n)=(-4)^{r_2}\det(T)^2$.
1. If $M$ is a full module in $K$, then $j(M)$ is a lattice in $K_{\mathbb{R}}$ with the covolume $2^{-r_2}\sqrt{|d(M)|}$. In particular $\operatorname{covol}(j(\mathcal{O}_K))=2^{-r_2}\sqrt{|d_K|}$.
1. The sign of the discriminant $d_K$ is $(-1)^{r_2}$.

:::

:::{prf:proof}
(1) Let $S$ be the matrix with the entries $\sigma(x_k)$, whose rows belong to the $n$ embeddings $\sigma$ of $K$, ordered in such a way that $\bar\sigma_v$ follows $\sigma_v$ for every complex place $v$. By {prf:ref}`thm-discriminant-embeddings`(1) the discriminant is $\det(S)^2$. We may assume that the rows of $T$ are ordered in the same way, because another
order changes only the sign of $\det T$. The matrix $T$ has the same rows as $S$ for the real places. For a complex place $v$ it has the rows $a$ and $b$ with the entries $\operatorname{Re}\sigma_v(x_k)$ and $\operatorname{Im}\sigma_v(x_k)$, while $S$ has the rows $a+ib$ and $a-ib$. If we subtract the row $a+ib$ from the row $a-ib$, we get $-2ib$, and if we then add half of this to the first row, we get $a$. So every complex place
contributes the factor $-2i$, and $\det S=(-2i)^{r_2}\det T$. As $(-2i)^2=-4$, this proves (1).

(2) Let $x_1,\dots,x_n$ be a $\mathbb{Z}$-basis of $M$ that is a basis of $K$ over $\mathbb{Q}$. Then $d(M)=\operatorname{disc}_{K/\mathbb{Q}}(x_1,\dots,x_n)\neq0$ by {prf:ref}`thm-trace-form-separable`. By (1) we have $|\det T|=2^{-r_2}\sqrt{|d(M)|}\neq0$. So $j(x_1),\dots,j(x_n)$ is a basis of $K_{\mathbb{R}}$ that generates the group $j(M)$.

(3) This follows from (1) for an integral basis, because $\det(T)$ is a real number and $d_K\neq0$.
:::

:::{prf:corollary} Density of the image
:label: cor-canonical-embedding-density

1. The image $j(K)$ is dense in $K_{\mathbb{R}}$.
1. For every choice of a sign $\varepsilon_v\in\{1,-1\}$ for each real place $v$ of $K$ there is an $x\in\mathcal{O}_K$ with $\varepsilon_v\sigma_v(x)>0$ for all real places $v$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-canonical-embedding-covolume`(2) there is a basis $x_1,\dots,x_n$ of $K$ over $\mathbb{Q}$ such that $j(x_1),\dots,j(x_n)$ is a basis of $K_{\mathbb{R}}$ over $\mathbb{R}$. The linear combinations of these vectors with rational coefficients are in $j(K)$, and they are dense in $K_{\mathbb{R}}$, since $\mathbb{Q}^n$ is dense in $\mathbb{R}^n$.

(2) The points $z\in K_{\mathbb{R}}$ with $\varepsilon_vz_v>0$ for all real places $v$ form a nonempty open set. By (1) it contains $j(y)$ for some $y\in K$. There is an integer $m\geq1$ with $my\in\mathcal{O}_K$ ({prf:ref}`prop-ring-of-integers`(2)), and $x=my$ has the required signs.
:::

:::{prf:example} Signatures of some fields
:label: ex-infinite-places

(1) Let $m\neq1$ be a squarefree integer and $K=\mathbb{Q}(\sqrt m)$. If $m>0$, then $K$ has the signature $(2,0)$, and $j(a+b\sqrt m)=(a+b\sqrt m,\,a-b\sqrt m)$ for $a,b\in\mathbb{Q}$. The number $x=1+\sqrt2$ shows that {prf:ref}`thm-integers-bounded-conjugates`(2) needs all infinite places: the absolute value of $1-\sqrt2$ is less than $1$, but $x$ is not
a root of unity. If $m<0$, then $K$ has the signature $(0,1)$, the ring $K_{\mathbb{R}}$ is $\mathbb{C}$, and $\mathcal{O}_K$ is a lattice in $\mathbb{C}$ with the covolume $\tfrac12\sqrt{|d_K|}$. For $\mathbb{Z}[i]$ this is $1$, and for $\mathbb{Z}[\tfrac12(1+\sqrt{-3})]$ it is $\tfrac12\sqrt3$.

(2) The polynomial $t^3-2$ has one real root. So $\mathbb{Q}(\sqrt[3]2)$ has the signature $(1,1)$, and by {prf:ref}`prop-embeddings-number-field`(3) it is not a Galois extension of $\mathbb{Q}$. The two infinite places $v$ of this field give the same value $|\sqrt[3]2|_v=\sqrt[3]2$, although they are different.

(3) A cubic field has the signature $(3,0)$ or $(1,1)$. By {prf:ref}`thm-canonical-embedding-covolume`(3) the first case occurs for a positive discriminant and the second one for a negative discriminant. So the two cubic fields in {prf:ref}`ex-rings-of-integers`, with the discriminants $-23$ and $-503$, have the signature $(1,1)$.

(4) Let $K=\mathbb{Q}(\theta)$ with $\theta^5-\theta+1=0$, as in {prf:ref}`ex-rings-of-integers`(2). The function $f(t)=t^5-t+1$ on $\mathbb{R}$ has the derivative $5t^4-1$. So it increases for $t\leq-c$, decreases for $-c\leq t\leq c$, and increases for $t\geq c$, where $c=5^{-1/4}<1$. Since
$f(c)=1-\tfrac45c>0$, it has exactly one real zero. So $K$ has the signature $(1,2)$. This agrees with $d_K=2869>0$.
:::

% history

The method of this page is that of Minkowski, who interprets the numbers of a number field as
points of a space of $n$ dimensions. Neukirch describes this idea at the beginning of his section
on the Minkowski theory (Chapter I, Section 5, p. 28 of {cite}`Neukirch1999`). In the *Geometrie
der Zahlen* Minkowski states that the sign of the discriminant is $(-1)^{r_2}$ (Section 41, p. 129
of {cite}`Minkowski1896`).

Kronecker proved in 1857 that the roots of a monic polynomial with integral coefficients are roots
of unity if none of them is real and all of them have the absolute value $1$. (The only real
numbers with this absolute value are $1$ and $-1$.) As in the proof on this page, he uses that
there are only finitely many such polynomials of a given degree, so that the powers of the roots
with two different exponents belong to the same polynomial (Theorem I, pp. 173–174 of
{cite}`Kronecker1857`). Minkowski also proves the theorem. His proof uses congruences modulo $2$,
and it gives a bound for the number of the roots of unity in the field (Section 43, pp. 135–136 of
{cite}`Minkowski1896`).

The definition of the canonical embedding by the two real coordinates $\operatorname{Re}z$ and
$\operatorname{Im}z$ of a nonreal embedding, and the volumes that belong to it, are as in the book
of Marcus (Chapter 5, pp. 93–95 of {cite}`Marcus2018`). Neukirch uses a different scalar product,
for which the volume of a set is larger by the factor $2^{r_2}$, so that the powers of $2$
disappear from the formula for the covolume (Chapter I, Section 5, p. 31 of {cite}`Neukirch1999`).
In the book of Lang the argument in {prf:ref}`lem-one-large-place` is a step in the proof that the
set of number fields with a given discriminant is finite (Chapter V, Section 4, p. 122 of
{cite}`Lang1994`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. The folder `Mathlib/NumberTheory/NumberField/InfinitePlace` contains the embeddings and the theorem on algebraic integers with bounded conjugates in the file `Embeddings.lean` (by Alex J. Best and Xavier Roblot),
the infinite places in `Basic.lean` (by Xavier Roblot), and the totally real and the totally complex fields in `TotallyRealComplex.lean` (by Kevin Buzzard and Xavier Roblot). In Mathlib the canonical embedding has its values in the product of one copy
of $\mathbb{C}$ for every embedding. The embedding of this page is called the mixed embedding there. Both are in `Mathlib/NumberTheory/NumberField/CanonicalEmbedding/Basic.lean`, and the covolumes and the sign of the discriminant are in `Mathlib/NumberTheory/NumberField/Discriminant/Basic.lean` (both by Xavier Roblot). The
following are in Tau Ceti (by the Tau Ceti contributors), in the folder `TauCeti/NumberTheory/NumberField`: the trace as a sum over the infinite places, the roots of unity of a field with a real place, the elements of $K$ with given signs at the real places, and the signatures of the quadratic fields and of the two cubic fields in {prf:ref}`ex-infinite-places`.
