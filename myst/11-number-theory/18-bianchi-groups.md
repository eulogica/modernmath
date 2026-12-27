---
description: "Bianchi groups: discreteness, principal congruence subgroups and their index and torsion, finite covolume, and a fundamental domain for the Gaussian integers."
---

(sec-bianchi-groups)=
# Bianchi groups

A Bianchi group is the group $\operatorname{PSL}_2(\mathcal{O})$, where $\mathcal{O}$ is the ring of integers of an imaginary quadratic number field. It acts on hyperbolic three-space as the modular group $\operatorname{PSL}_2(\mathbb{Z})$ acts on the hyperbolic plane. It is discrete, and its covolume is finite
({prf:ref}`thm-bianchi-finite-covolume`). The matrices that are congruent to the identity matrix modulo an ideal of norm at least $4$ form a torsion-free group ({prf:ref}`thm-bianchi-congruence-torsion`). So they define hyperbolic manifolds of dimension three with finite volume.

For example, let $\mathcal{O}=\mathbb{Z}[i]$. The orbit of every point of the half-space contains a point $(z,t)$ with $-\frac12\le\operatorname{Re}z\le\frac12$, $0\le\operatorname{Im}z\le\frac12$, and $|z|^2+t^2\ge1$. These points form a fundamental domain. Its volume is one third of the number
$1-\frac19+\frac1{25}-\frac1{49}+\cdots$, that is, $0.3053\ldots$ ({prf:ref}`thm-picard-group-domain`).

This page contains:

- {prf:ref}`def-bianchi-group`: Bianchi groups;
- {prf:ref}`thm-bianchi-discrete`: they are Kleinian groups;
- {prf:ref}`def-bianchi-congruence-subgroup`: principal congruence subgroups;
- {prf:ref}`prop-bianchi-congruence-index`: their index;
- {prf:ref}`thm-bianchi-congruence-torsion`: principal congruence subgroups without torsion;
- {prf:ref}`cor-bianchi-congruence-kleinian`: the hyperbolic manifolds that they define;
- {prf:ref}`thm-bianchi-finite-covolume`: Bianchi groups have finite covolume;
- {prf:ref}`thm-picard-group-domain`: a fundamental domain, generators, and the covolume for the Gaussian integers;
- {prf:ref}`ex-picard-congruence-subgroup`: the principal congruence subgroup of level $2$ for the Gaussian integers.

Throughout, $K\subseteq\mathbb{C}$ is an imaginary quadratic field, that is, the field $\mathbb{Q}(\sqrt d)$ for a negative integer $d$ that is not divisible by the square of a prime number, and $\mathcal{O}$ is its ring of integers. So $\mathcal{O}$ is the set of the elements of $K$ that are integral over $\mathbb{Z}$
({prf:ref}`def-integral-element`). It is the ring $\mathbb{Z}[\frac{1+\sqrt d}2]$ or $\mathbb{Z}[\sqrt d]$ ({prf:ref}`ex-integral-extensions`), and it is a Dedekind domain ({prf:ref}`ex-dedekind-domains`). The set $\mathcal{O}$ is a lattice in $\mathbb{C}$: it consists of the numbers $m+n\omega$ with
$m,n\in\mathbb{Z}$, where $\omega\in\mathcal{O}$ is not real. The area of the parallelogram of the numbers $x+y\omega$ with $0\le x<1$ and $0\le y<1$ is written $\sigma$. A rational number that is integral over $\mathbb{Z}$ is an integer. So the real elements of $\mathcal{O}$ are the integers, and $|a|^2=a\bar a$ is a positive integer
for every $a\ne0$ in $\mathcal{O}$. In particular $|a|\ge1$.

Let $I$ be a nonzero ideal of $\mathcal{O}$. The number $N(I)$ of the elements of $\mathcal{O}/I$ is the *norm* of $I$ ({prf:ref}`def-ideal-norm`). It is finite, since $I$ contains the integer $n=|a|^2$ for every $a\ne0$ in $I$, and $\mathcal{O}/n\mathcal{O}$ has $n^2$ elements. If $J$ is a nonzero fractional ideal ({prf:ref}`def-fractional-ideal`),
then the group $J/IJ$ has $N(I)$ elements. To see this, let $a\ne0$ be an element of $IJ$. By {prf:ref}`prop-dedekind-two-generators`(2) there is $b\in J$ with $J=a\mathcal{O}+b\mathcal{O}$. So the homomorphism from $\mathcal{O}$ to $J/IJ$ that takes $x$ to the class of $xb$ is surjective. If $xb\in IJ$, then
$xJ\subseteq IJ$, and $x\in I$, since $J$ is invertible ({prf:ref}`thm-dedekind-ideals`). So the kernel is $I$. If $J$ is an ideal of $\mathcal{O}$, it follows that $N(IJ)=N(I)N(J)$. The same is true for the nonzero ideals of the ring of integers of every number field ({prf:ref}`thm-ideal-norm-multiplicative`).

For the points $p=(z,t)$ of hyperbolic three-space $\mathbb{H}^3$ and the action of $\operatorname{SL}_2(\mathbb{C})$ the notation is that of [](#sec-hyperbolic-three-space). The number $t$ is the height of $p$. The matrix with the rows $(1,x)$ and $(0,1)$ is $U_x$, so that $U_x(z,t)=(z+x,t)$. Kleinian groups, fundamental domains,
and the covolume are those of [](#sec-kleinian-groups) and [](#sec-covolume-kleinian-groups), and $\operatorname{vol}$ is the hyperbolic volume ({prf:ref}`prop-hyperbolic-volume`).

## Discreteness

:::{prf:definition} Bianchi group
:label: def-bianchi-group

The *Bianchi group* of $K$ is the image $\operatorname{PSL}_2(\mathcal{O})$ of $\operatorname{SL}_2(\mathcal{O})$ in $\operatorname{PSL}_2(\mathbb{C})$.
:::

The matrices $1$ and $-1$ belong to $\operatorname{SL}_2(\mathcal{O})$. So $\operatorname{PSL}_2(\mathcal{O})$ is the quotient of $\operatorname{SL}_2(\mathcal{O})$ by $\{1,-1\}$, and $\operatorname{SL}_2(\mathcal{O})$ is its inverse image in $\operatorname{SL}_2(\mathbb{C})$.

:::{prf:theorem} Bianchi groups are discrete
:label: thm-bianchi-discrete

The group $\operatorname{PSL}_2(\mathcal{O})$ is a Kleinian group. So it acts properly discontinuously on $\mathbb{H}^3$.
:::

:::{prf:proof}
If two matrices $A$ and $B$ in $\operatorname{SL}_2(\mathcal{O})$ are different, then for one of the four entries the difference is a nonzero element of $\mathcal{O}$, whose absolute value is at least $1$. So $\operatorname{SL}_2(\mathcal{O})$ is a discrete subgroup of $\operatorname{SL}_2(\mathbb{C})$, and it acts properly
discontinuously on $\mathbb{H}^3$ by {prf:ref}`thm-sl2c-proper-action`(2). Hence $\operatorname{PSL}_2(\mathcal{O})$ acts properly discontinuously too, and it is a Kleinian group by {prf:ref}`thm-kleinian-action`(1).
:::

## Principal congruence subgroups

:::{prf:definition} Principal congruence subgroup
:label: def-bianchi-congruence-subgroup

Let $I$ be an ideal of $\mathcal{O}$. The *principal congruence subgroup* $\Gamma(I)$ of level $I$ is the image in $\operatorname{PSL}_2(\mathcal{O})$ of the group of the matrices $A\in\operatorname{SL}_2(\mathcal{O})$ with $A\equiv1$ modulo $I$. This means that the entries of $A-1$ belong to $I$.
:::

The class of a matrix $A\in\operatorname{SL}_2(\mathcal{O})$ belongs to $\Gamma(I)$ if and only if $A\equiv1$ or $A\equiv-1$ modulo $I$. The matrices with $A\equiv1$ form the kernel of the homomorphism from $\operatorname{SL}_2(\mathcal{O})$ to $\operatorname{SL}_2(\mathcal{O}/I)$. So $\Gamma(I)$ is a normal subgroup of
$\operatorname{PSL}_2(\mathcal{O})$. We have $\Gamma(0)=1$ and $\Gamma(\mathcal{O})=\operatorname{PSL}_2(\mathcal{O})$, and $I\subseteq J$ implies that $\Gamma(I)\subseteq\Gamma(J)$.

:::{prf:proposition} The index of a principal congruence subgroup
:label: prop-bianchi-congruence-index

Let $I$ be a nonzero ideal of $\mathcal{O}$. The homomorphism from $\operatorname{SL}_2(\mathcal{O})$ to $\operatorname{SL}_2(\mathcal{O}/I)$ is surjective, and the order of $\operatorname{SL}_2(\mathcal{O}/I)$ is
$$
s(I)=N(I)^3\prod_{\mathfrak{p}}\Bigl(1-\frac1{N(\mathfrak{p})^2}\Bigr),
$$
where $\mathfrak{p}$ runs through the prime ideals that contain $I$. The index of $\Gamma(I)$ in $\operatorname{PSL}_2(\mathcal{O})$ is $s(I)$ if $2\in I$, and $s(I)/2$ if $2\notin I$.
:::

:::{prf:proof}
We write $I=\mathfrak{p}_1^{e_1}\cdots\mathfrak{p}_r^{e_r}$ with distinct prime ideals $\mathfrak{p}_k$ and $e_k\ge1$ ({prf:ref}`thm-dedekind-ideals`). These prime ideals are maximal, so the sum of $\mathfrak{p}_j^{e_j}$ and $\mathfrak{p}_k^{e_k}$ is $\mathcal{O}$ for $j\ne k$. By {prf:ref}`thm-chinese-remainder` the ring $\mathcal{O}/I$ is the product of the rings $R_k=\mathcal{O}/\mathfrak{p}_k^{e_k}$. The only maximal ideal of $R_k$ is
$\mathfrak{p}_k/\mathfrak{p}_k^{e_k}$. So every element of $R_k$ outside this ideal is a unit.

Let $R$ be one of the rings $R_k$, with the maximal ideal $\mathfrak{m}$. We show that $\operatorname{SL}_2(R)$ is generated by the elementary matrices, that is, the matrices with the rows $(1,x)$, $(0,1)$ or $(1,0)$, $(x,1)$. Let $A\in\operatorname{SL}_2(R)$ have the first column $(a,c)$. One of $a$ and $c$ is a unit, since
otherwise $\det A\in\mathfrak{m}$. Multiplication by elementary matrices from the left adds a multiple of one row to the other. If $c\in\mathfrak{m}$, we add the first row to the second one. So we may assume that $c$ is a unit. Now we add a multiple of the second row to the first one, so that $a$ becomes $1$, and then a multiple of the first
row to the second one, so that $c$ becomes $0$. The result has the determinant $1$ and is an elementary matrix. Hence $A$ is a product of elementary matrices.

An elementary matrix over one factor $R_k$, together with the identity matrix over the other factors, is an elementary matrix over $\mathcal{O}/I$. So $\operatorname{SL}_2(\mathcal{O}/I)$ is generated by elementary matrices. Each of them is the image of an elementary matrix over $\mathcal{O}$. So the homomorphism is surjective.

Let $R=\mathcal{O}/\mathfrak{p}^e$ and $q=N(\mathfrak{p})$. Since the norm is multiplicative ({prf:ref}`thm-ideal-norm-multiplicative`), $R$ has $q^e$ elements, and its maximal ideal has $q^{e-1}$ elements. The second row $(c,d)$ of a matrix in $\operatorname{SL}_2(R)$ is one of the $q^{2e}-q^{2e-2}$ pairs that do not have both entries in the maximal ideal. For each such pair there
are $q^e$ first rows $(a,b)$ with $ad-bc=1$: if $d$ is a unit, then $b$ is arbitrary and determines $a$, and if $c$ is a unit, then $a$ is arbitrary and determines $b$. So $\operatorname{SL}_2(R)$ has $q^{3e}(1-q^{-2})$ elements. The product of these numbers over the factors $R_k$ is $s(I)$.

The inverse image of $\Gamma(I)$ in $\operatorname{SL}_2(\mathcal{O})$ consists of the matrices with $A\equiv1$ or $A\equiv-1$ modulo $I$. If $2\in I$, the two conditions are equivalent, and the index is $s(I)$. Otherwise it is $s(I)/2$.
:::

:::{prf:theorem} Principal congruence subgroups without torsion
:label: thm-bianchi-congruence-torsion

Let $I$ be a nonzero ideal of $\mathcal{O}$ with $N(I)\ge4$. Then $\Gamma(I)$ is torsion-free. In particular, $\Gamma(I)$ is torsion-free if $I$ contains neither $2$ nor $3$.
:::

:::{prf:proof}
Suppose that $\Gamma(I)$ contains an element $g\ne1$ of finite order. It is the class of a matrix $A\in\operatorname{SL}_2(\mathcal{O})$ with $A\equiv1$ modulo $I$. By {prf:ref}`thm-sl2c-fixed-points` the matrix $A$ has a fixed point in $\mathbb{H}^3$, and its trace is a real number between $-2$ and $2$, with both bounds excluded. The
trace belongs to $\mathcal{O}$, so it is an integer, and it is $-1$, $0$, or $1$. Hence the number
$$
n=\det(A-1)=2-\operatorname{tr}A
$$
is $1$, $2$, or $3$. The entries of $A-1$ belong to $I$, so $n\in I^2$ and $n\mathcal{O}\subseteq I^2$. Since the norm is multiplicative ({prf:ref}`thm-ideal-norm-multiplicative`), it follows that $N(I)^2=N(I^2)\le N(n\mathcal{O})=n^2\le9$, a contradiction to $N(I)\ge4$.

The number $N(I)$ is the order of the additive group $\mathcal{O}/I$, so $N(I)\in I$. If $I$ contains neither $2$ nor $3$, it does not contain $1$ either, and $N(I)\ge4$.
:::

The proof shows that $\Gamma(I)$ is torsion-free whenever none of the numbers $1$, $2$, and $3$ belongs to $I^2$. An example with $N(I)=2$ is the ideal of the ring $\mathbb{Z}[\frac{1+\sqrt{-7}}2]$ that is generated by $\alpha=\frac{1+\sqrt{-7}}2$. Here $2=\alpha\bar\alpha$ is not divisible by $\alpha^2$, and $3$ is not either, since the norm
$9$ of $3\mathcal{O}$ is odd. But the condition on the norm cannot be left out. The class of the diagonal matrix with the entries $i$ and $-i$ has the order $2$. It belongs to $\Gamma(I)$ for the ideal $I$ of $\mathbb{Z}[i]$ that is generated by $1+i$, which has the norm $2$. For $\zeta=\frac{-1+\sqrt{-3}}2$ the class of the diagonal matrix
with the entries $\zeta$ and $\zeta^{-1}$ has the order $3$. It belongs to $\Gamma(I)$ for the ideal $I$ of $\mathbb{Z}[\zeta]$ that is generated by $\sqrt{-3}$, which has the norm $3$.

:::{prf:corollary} Congruence subgroups as Kleinian groups
:label: cor-bianchi-congruence-kleinian

Let $I$ be an ideal of $\mathcal{O}$ that contains neither $2$ nor $3$. Then $\Gamma(I)$ is a torsion-free Kleinian group. So it acts freely and properly discontinuously on $\mathbb{H}^3$.
:::

:::{prf:proof}
The group $\Gamma(I)$ is a subgroup of the Kleinian group $\operatorname{PSL}_2(\mathcal{O})$ ({prf:ref}`thm-bianchi-discrete`). It is trivial if $I=0$, and torsion-free by {prf:ref}`thm-bianchi-congruence-torsion` otherwise. The action is properly discontinuous by {prf:ref}`thm-kleinian-action`(1) and free by
{prf:ref}`prop-kleinian-torsion`(2).
:::

By {prf:ref}`thm-kleinian-quotient` the quotient $\Gamma(I)\backslash\mathbb{H}^3$ is a hyperbolic manifold of dimension three. If $I\ne0$, its volume is finite by the next theorem.

## The covolume

:::{prf:theorem} Bianchi groups have finite covolume
:label: thm-bianchi-finite-covolume

The Kleinian group $\operatorname{PSL}_2(\mathcal{O})$ has finite covolume. So all its subgroups of finite index have finite covolume.
:::

:::{prf:proof}
We find finitely many sets of finite volume whose images under $\operatorname{PSL}_2(\mathcal{O})$ cover $\mathbb{H}^3$.

*Step 1: minimal vectors.* Let $p=(z,t)\in\mathbb{H}^3$. For $c,d\in\mathbb{C}$ let $N_p(c,d)=|cz+d|^2+|c|^2t^2$. By {prf:ref}`def-sl2c-action` a matrix with the second row $(c,d)$ takes $p$ to a point of the height $t/N_p(c,d)$. Let $m$ be the least value of $N_p$ on the nonzero elements of $\mathcal{O}^2$. We show that
$$
m\le Ct\qquad\text{with}\qquad C=\frac{4\sqrt2\,\sigma}\pi .
$$
The map $(c,d)\mapsto(cz+d,ct)$ is a linear automorphism of the real vector space $\mathbb{C}^2$, and the absolute value of its determinant is $t^2$. So the image $L$ of $\mathcal{O}^2$ is a lattice whose fundamental parallelepipeds have the volume $t^2\sigma^2$. Two different points of $L$ have at least the distance $\sqrt m$. So the open balls of the
radius $\sqrt m/2$ about the points of $L$ are pairwise disjoint, and the volume of such a ball is at most $t^2\sigma^2$. In dimension four the volume of a ball of the radius $r$ is $\pi^2r^4/2$. Hence $\pi^2m^2/32\le t^2\sigma^2$, which is the claim.

*Step 2: the ideals that occur.* Let $(c,d)\in\mathcal{O}^2$ be nonzero with $N_p(c,d)=m$, and let $\mathfrak{a}=c\mathcal{O}+d\mathcal{O}$. If $\lambda\ne0$ belongs to $\mathfrak{a}^{-1}$, then $(\lambda c,\lambda d)$ is a nonzero element of $\mathcal{O}^2$, and $N_p(\lambda c,\lambda d)=|\lambda|^2m$. So $|\lambda|\ge1$. Hence the open
discs of the radius $1/2$ about the points of $\mathfrak{a}^{-1}$ are pairwise disjoint. The group $\mathfrak{a}^{-1}$ contains $\mathcal{O}$, and $\mathfrak{a}^{-1}/\mathcal{O}=\mathfrak{a}^{-1}/\mathfrak{a}\mathfrak{a}^{-1}$ has $N(\mathfrak{a})$ elements. So $\mathfrak{a}^{-1}$ is a lattice in $\mathbb{C}$ whose fundamental parallelograms have the
area $\sigma/N(\mathfrak{a})$. It follows that $\pi/4\le\sigma/N(\mathfrak{a})$, that is, $N(\mathfrak{a})\le4\sigma/\pi$. An ideal of the norm $n$ contains $n\mathcal{O}$, and $\mathcal{O}/n\mathcal{O}$ is finite. So the set $\mathcal{S}$ of the nonzero ideals of a norm at most $4\sigma/\pi$ is finite.

*Step 3: finitely many sets.* Let $\mathfrak{a}$ be a nonzero ideal that is generated by $c$ and $d$. Since $\mathfrak{a}\mathfrak{a}^{-1}=\mathcal{O}$, there are $a,b\in\mathfrak{a}^{-1}$ with $ad-bc=1$. So there is a matrix in $\operatorname{SL}_2(K)$ with the second row $(c,d)$ whose first row has its entries in $\mathfrak{a}^{-1}$. For
every $\mathfrak{a}\in\mathcal{S}$ we choose two generators $c'$ and $d'$ and a matrix $M_{\mathfrak{a}}$ of this kind with the rows $(a',b')$ and $(c',d')$. Let $V$ be the set of the points $(z,t)$ with $t\ge1/C$ for which $z$ belongs to the parallelogram of the numbers $x+y\omega$ with $0\le x<1$ and $0\le y<1$.

Let $p\in\mathbb{H}^3$, and let $(c,d)$ and $\mathfrak{a}\in\mathcal{S}$ be as in Step 2. Let $M$ be a matrix as above with the rows $(a,b)$ and $(c,d)$. The entries of $M_{\mathfrak{a}}^{-1}M$ are
$$
d'a-b'c,\qquad d'b-b'd,\qquad a'c-c'a,\qquad a'd-c'b .
$$
They belong to $\mathfrak{a}\mathfrak{a}^{-1}=\mathcal{O}$. So $M=M_{\mathfrak{a}}A$ with $A\in\operatorname{SL}_2(\mathcal{O})$. The point $Mp$ has the height $t/m\ge1/C$ by Step 1. So there is $x\in\mathcal{O}$ with $U_xMp\in V$. The matrix $M_{\mathfrak{a}}^{-1}U_xM_{\mathfrak{a}}$ has the entries $1+xc'd'$, $xd'^2$, $-xc'^2$, and
$1-xc'd'$, which belong to $\mathcal{O}$. Therefore $B=M_{\mathfrak{a}}^{-1}U_xM_{\mathfrak{a}}A$ belongs to $\operatorname{SL}_2(\mathcal{O})$, and $M_{\mathfrak{a}}Bp=U_xMp\in V$. So $Bp\in M_{\mathfrak{a}}^{-1}V$.

This shows that the images of the set $E=\bigcup_{\mathfrak{a}\in\mathcal{S}}M_{\mathfrak{a}}^{-1}V$ under $\operatorname{PSL}_2(\mathcal{O})$ cover $\mathbb{H}^3$. By {prf:ref}`prop-hyperbolic-volume` the volume of $V$ is $\sigma C^2/2$, and $E$ has finite volume. Let $F$ be a fundamental domain of
$\Gamma=\operatorname{PSL}_2(\mathcal{O})$ whose images are pairwise disjoint ({prf:ref}`thm-kleinian-fundamental-domain-existence`). Then
$$
\operatorname{vol}(F)\le\sum_{g\in\Gamma}\operatorname{vol}(F\cap gE)=\sum_{g\in\Gamma}\operatorname{vol}(g^{-1}F\cap E)\le\operatorname{vol}(E)<\infty .
$$
The statement on subgroups is {prf:ref}`thm-kleinian-covolume-index`(2).
:::

The quotient $\operatorname{PSL}_2(\mathcal{O})\backslash\mathbb{H}^3$ is not compact. To see this, let $I$ be a nonzero ideal that contains neither $2$ nor $3$. The torsion-free group $\Gamma(I)$ contains the class of $U_x$ for every $x\in I$, and the distance from $(z,t)$ to $(z+x,t)$ tends to $0$ as $t\to\infty$
({prf:ref}`ex-kleinian-translations`). So the quotient $\Gamma(I)\backslash\mathbb{H}^3$ is not compact, as is shown after {prf:ref}`thm-kleinian-thick-part`. If the quotient by $\operatorname{PSL}_2(\mathcal{O})$ were compact, a Dirichlet domain $D(p)$ of $\operatorname{PSL}_2(\mathcal{O})$ would be compact
({prf:ref}`thm-kleinian-cocompact`). Since the index of $\Gamma(I)$ is finite, $\Gamma(I)\backslash\mathbb{H}^3$ would be the image of a finite union of sets $gD(p)$, and it would be compact too.

## The Gaussian integers

:::{prf:theorem} The Picard group
:label: thm-picard-group-domain

Let $\Gamma=\operatorname{PSL}_2(\mathbb{Z}[i])$, and let $F$ be the set of the points $(z,t)\in\mathbb{H}^3$ with
$$
-\tfrac12\le\operatorname{Re}z\le\tfrac12,\qquad0\le\operatorname{Im}z\le\tfrac12,\qquad|z|^2+t^2\ge1 .
$$

1. The set $F$ is a fundamental domain of $\Gamma$. The sets $gF$ with $g\in\Gamma$ cover $\mathbb{H}^3$, and the interiors of $F$ and $gF$ are disjoint for $g\ne1$.
1. The group $\Gamma$ is generated by the classes of the matrices
   $$
   A_1=\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad A_2=\begin{pmatrix}1&i\\0&1\end{pmatrix},\quad A_3=\begin{pmatrix}i&0\\0&-i\end{pmatrix},\quad A_4=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
   $$
1. The covolume of $\Gamma$ is
   $$
   \frac13\sum_{k=0}^\infty\frac{(-1)^k}{(2k+1)^2}=0.3053\ldots
   $$
:::

:::{prf:proof}
For $p=(z,t)$ let $N_p(c,d)=|cz+d|^2+|c|^2t^2$. A matrix with the second row $(c,d)$ takes $p$ to a point of the height $t/N_p(c,d)$. The matrices $A_1$, $A_2$, $A_3$, and $A_4$ in (2) take $(z,t)$ to
$$
(z+1,t),\qquad(z+i,t),\qquad(-z,t),\qquad\Bigl(\frac{-\bar z}{|z|^2+t^2},\frac t{|z|^2+t^2}\Bigr).
$$

(1), covering. Let $\Delta$ be the subgroup generated by the four classes. We show that the images of $F$ under $\Delta$ cover $\mathbb{H}^3$. Let $p\in\mathbb{H}^3$. For every bound there are only finitely many $(c,d)\in\mathbb{Z}[i]^2$ for which $N_p(c,d)$ is below it. So the orbit $\Delta p$ contains a point $q=(w,s)$ of the greatest height. The first
three transformations do not change the height. With them we can achieve that $|\operatorname{Re}w|\le\frac12$ and $0\le\operatorname{Im}w\le\frac12$. Since the height $s/(|w|^2+s^2)$ is not greater than $s$, we have $|w|^2+s^2\ge1$. So $q\in F$.

(1), disjoint interiors. Suppose that $p=(z,t)$ and $gp=(z',t')$ are interior points of $F$, where $g\in\Gamma$ is the class of a matrix with the rows $(a,b)$ and $(c,d)$. We may assume that $t'\ge t$; otherwise we exchange $p$ and $gp$. So $N_p(c,d)\le1$. We have $|z|^2<\frac12$ and $|z|^2+t^2>1$, so $t^2>\frac12$. Therefore $|c|^2<2$, and
$|c|$ is $0$ or $1$.

Let $|c|=1$, and let $e=d/c\in\mathbb{Z}[i]$. Then $N_p(c,d)=|z+e|^2+t^2$. We have $|z+e|\ge|z|$, because the real and the imaginary part of $z$ have absolute values at most $\frac12$. So $N_p(c,d)\ge|z|^2+t^2>1$, a contradiction. Hence $c=0$. Then $a$ is a unit with $d=a^{-1}$, and $z'=a^2z+ab$ with $a^2=1$ or $a^2=-1$. If $a^2=1$, then
$z'-z\in\mathbb{Z}[i]$. The real and the imaginary part of $z'-z$ have absolute values less than $1$, so $z'=z$, $b=0$, and $g=1$. If $a^2=-1$, then $z'+z\in\mathbb{Z}[i]$. But the imaginary part of $z'+z$ lies between $0$ and $1$, with both bounds excluded, so this is impossible. Hence $g=1$.

The boundary of $F$ is contained in a sphere and four planes, so its volume is $0$. It follows that $F$ is a fundamental domain.

(2) Let $p$ be an interior point of $F$, and let $g\in\Gamma$. By the first part there is $h\in\Delta$ with $hgp\in F$. Every neighbourhood of $hgp$ contains interior points of $F$. So there is a point $q$ near $p$ such that $q$ and $hgq$ are interior points of $F$. Hence $hg=1$, and $g=h^{-1}\in\Delta$.

(3) Let $G=\sum_{k\ge0}(-1)^k(2k+1)^{-2}$, and let $Q$ be the rectangle $|\operatorname{Re}z|\le\frac12$, $0\le\operatorname{Im}z\le\frac12$. Integration over $t\ge\sqrt{1-|z|^2}$ in {prf:ref}`prop-hyperbolic-volume`(1) gives
$$
\operatorname{vol}(F)=\int_Q\frac{dx\,dy}{2(1-x^2-y^2)}\qquad(z=x+iy).
$$
The rectangle consists of four triangles that are congruent to the triangle $0\le y\le x\le\frac12$ and on which the integral has the same value. In polar coordinates ({prf:ref}`ex-polar-coordinates`) the triangle is given by $0\le\varphi\le\frac\pi4$ and $0\le r\le\frac1{2\cos\varphi}$. So
$$
\operatorname{vol}(F)=\int_0^{\pi/4}\int_0^{1/(2\cos\varphi)}\frac{2r\,dr}{1-r^2}\,d\varphi=-\int_0^{\pi/4}\log\Bigl(1-\frac1{4\cos^2\varphi}\Bigr)d\varphi .
$$
Since $\sin3\varphi=\sin\varphi\,(4\cos^2\varphi-1)$ and $2\sin2\varphi=(2\cos\varphi)(2\sin\varphi)$,
$$
1-\frac1{4\cos^2\varphi}=\frac{\sin3\varphi}{4\cos^2\varphi\sin\varphi}=\frac{(2\sin3\varphi)(2\sin\varphi)}{(2\sin2\varphi)^2}.
$$
Let $\Lambda(x)=-\int_0^x\log(2\sin u)\,du$ for $0\le x<\pi$. The Fourier series of this function is $\Lambda(x)=\frac12\sum_{n\ge1}\sin(2nx)/n^2$. So $\Lambda(\frac\pi2)=0$, $\Lambda(\frac\pi4)=\frac G2$, and $\Lambda(\frac{3\pi}4)=-\frac G2$. The substitutions $u=2\varphi$ and $u=3\varphi$ give
$$
\operatorname{vol}(F)=-2\cdot\tfrac12\Lambda(\tfrac\pi2)+\Lambda(\tfrac\pi4)+\tfrac13\Lambda(\tfrac{3\pi}4)=\frac G2-\frac G6=\frac G3 .
$$
The value is $G=0.91596\ldots$
:::

:::{prf:example} Level two for the Gaussian integers
:label: ex-picard-congruence-subgroup

Let $I=2\mathbb{Z}[i]$. The norm of $I$ is $4$, so $\Gamma(I)$ is torsion-free by {prf:ref}`thm-bianchi-congruence-torsion`, although $I$ contains $2$. The only prime ideal that contains $I$ is generated by $1+i$, and it has the norm $2$. By {prf:ref}`prop-bianchi-congruence-index` the index of $\Gamma(I)$ in the Picard group is
$4^3(1-\frac14)=48$. So $\Gamma(I)\backslash\mathbb{H}^3$ is a hyperbolic manifold of dimension three, and its volume is $48\cdot0.3053\ldots=14.65\ldots$ It is not compact, since $\Gamma(I)$ contains the class of $U_2$.
:::

% history

Picard considered in 1884 the group of the substitutions with Gaussian integers as coefficients, and proved that it is discontinuous at the points of the half-space {cite:p}`Picard1884`. He represents a point of the half-space by a positive definite Hermitian form in two variables, and uses the theorem on the reduction of these forms. He
finds the region that is given by $|\operatorname{Re}z|\le\frac12$, $|\operatorname{Im}z|\le\frac12$, and $|z|^2+t^2\ge1$ (p. 47 of {cite}`Picard1884`). It is the union of the set $F$ of {prf:ref}`thm-picard-group-domain` and its image under $(z,t)\mapsto(-z,t)$. He says that in general exactly one point of an orbit lies in the region (pp. 46–47 of {cite}`Picard1884`). In fact almost every orbit has two points there, since the class of $A_3$ takes $(z,t)$ to $(-z,t)$. He remarks that Poincaré had already used the action of the complex
substitutions on the half-space in his memoir on Kleinian groups.

Bianchi gave a fundamental domain in 1891. It is the half of Picard's region with $0\le\operatorname{Re}z\le\frac12$, and the map $(z,t)\mapsto(iz,t)$ takes it onto $F$. He also proved that the classes of $A_1$, $A_2$, and $A_4$ generate the group (pp. 314 and 318–321 of {cite}`Bianchi1891`). The same memoir treats the ring $\mathbb{Z}[\frac{1+\sqrt{-3}}2]$.

Bianchi treated all imaginary quadratic fields in a memoir of 1892, and the groups are named after him (Remark 36.4.4 of {cite}`Voight2021`). He notes that such a field has only finitely many integers of bounded absolute value, and concludes with Poincaré's theorem that the group is properly discontinuous at the points of the half-space. He
also gives a direct proof (Section 1 of {cite}`Bianchi1892`). The memoir determines fundamental polyhedra for eleven fields, those of $\sqrt{-D}$ with $D=1,2,3,5,6,7,10,11,13,15,19$. In these cases, after the extension of the group by reflections, the number of the vertices at infinity is the number of the ideal classes of the field
(p. 333 of {cite}`Bianchi1892`). The memoir also admits substitutions whose determinant is another unit (p. 347 of {cite}`Bianchi1892`). So its polyhedron for the Gaussian integers, before the reflections are added, is half of the one of 1891 (p. 362 of {cite}`Bianchi1892`).

There is a formula for the covolume. Voight's book proves it for the unit groups of orders in quaternion algebras, and Bianchi groups are a special case. If $d_K$ is the discriminant of $K$ and $\zeta_K$ is the zeta function of $K$, the covolume of $\operatorname{PSL}_2(\mathcal{O})$ is $|d_K|^{3/2}\zeta_K(2)/(4\pi^2)$
(Theorem 39.1.13 of {cite}`Voight2021`). The proof of {prf:ref}`thm-bianchi-finite-covolume` that is given here shows only that the covolume is finite. The proof of {prf:ref}`thm-picard-group-domain` follows Voight's book for the fundamental domain (Proposition 36.6.2 of {cite}`Voight2021`).

Principal congruence subgroups are a source of hyperbolic manifolds that are complements of links in the three-dimensional sphere. Baker and Reid gave a list of examples, which contains the manifold of {prf:ref}`ex-picard-congruence-subgroup` (Theorem 1.1 of {cite}`BakerReid2014`). Thurston asked in 2009 for the complete list of these
manifolds. Baker, Goerner, and Reid determined the list, which has $48$ pairs of a field and an ideal (Theorem 1.1 of {cite}`BakerGoernerReid2019`).

% formalisation-note

Bianchi groups are formalised in Tau Ceti (the Tau Ceti contributors), in the folder `TauCeti/NumberTheory/Bianchi`. The definitions are in `Basic.lean`, for the image of $\operatorname{SL}_2$ over the ring of integers of any number field with an embedding into $\mathbb{C}$. The discreteness is in `Discrete.lean`, the
torsion-free congruence subgroups are in `Torsion.lean`, and {prf:ref}`cor-bianchi-congruence-kleinian` is in `Kleinian.lean`. The index of the congruence subgroups, the finite covolume, and the fundamental domain of the Picard group are not among the declarations linked here.
