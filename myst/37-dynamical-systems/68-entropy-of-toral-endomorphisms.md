(sec-entropy-of-toral-endomorphisms)=
# Entropy of toral endomorphisms

The topological entropy of a toral endomorphism, which measures how fast the number of its distinguishable orbits grows with time, is the
sum of the logarithms of the absolute values of the eigenvalues of its matrix that lie outside the closed unit disc. Each eigenvalue is
counted with its multiplicity.

For example, the cat map $(x,y)\mapsto(2x+y,x+y)$ of the two-dimensional torus has entropy $\log\frac{3+\sqrt5}2$. Its matrix has the
eigenvalues $\mu=\frac{3+\sqrt5}2>1$ and $\mu^{-1}$. The points whose images stay close to the images of a given point during the first $n$
steps form a narrow strip, whose width decreases like $\mu^{-n}$. So the area of the strip decreases like $\mu^{-n}$, and the number of such
strips that are needed to cover the torus grows like $\mu^n$.

This page contains, as its main results, the upper bound for the topological entropy of a toral endomorphism by the eigenvalues
({prf:ref}`thm-spectral-bound-for-the-entropy`), the theorem that the entropy is equal to this bound
({prf:ref}`thm-entropy-of-toral-endomorphisms`), and the theorem that the entropy of a surjective toral endomorphism for the Haar measure
has the same value ({prf:ref}`thm-haar-entropy-of-toral-endomorphisms`), so that the Haar measure is a measure of maximal entropy
({prf:ref}`cor-haar-measure-has-maximal-entropy`).

It also contains the theory of the Bowen balls of an endomorphism of a group with an invariant metric: they are translates of each other
({prf:ref}`prop-bowen-balls-of-endomorphisms`), their measure bounds the numbers of points in dynamical nets and covers
({prf:ref}`prop-nets-covers-and-bowen-balls`), and the entropy is the exponential rate at which their measure decreases
({prf:ref}`prop-entropy-by-bowen-balls`); a lower bound for the volumes of the Bowen balls of a matrix
({prf:ref}`lem-lower-bound-for-volumes-of-bowen-balls`) and the exact rate at which they decrease
({prf:ref}`lem-volumes-of-bowen-balls-of-matrices`); the comparison of these volumes with the measures of the Bowen balls of the torus
({prf:ref}`prop-bowen-balls-of-the-torus`), and their equality for small radii ({prf:ref}`prop-small-bowen-balls-of-the-torus`); the
positivity of the entropy of ergodic toral endomorphisms, and the relation between the entropy and the number of the periodic points
({prf:ref}`cor-entropy-and-periodic-points-of-toral-endomorphisms`); Goodwyn's inequality for the continuous maps of a torus, which says
that the entropy for an invariant measure is at most the topological entropy ({prf:ref}`thm-goodwyn-inequality-on-the-torus`); and examples
({prf:ref}`ex-entropy-of-toral-endomorphisms` and {prf:ref}`ex-maximal-entropy-of-toral-endomorphisms`).

**Conventions.** The notation is that of [](#sec-toral-endomorphisms): the torus $\mathbb{T}^d$ with $d\in\mathbb{N}$, the projection
$\pi\colon\mathbb{R}^d\to\mathbb{T}^d$, the function $\|u\|$ on $\mathbb{T}^d$ and the maximum norm $\|x\|$ on $\mathbb{R}^d$, the Haar
measure $\lambda$ with $\lambda(\mathbb{T}^d)=1$, and the toral endomorphism $T_A$ of a matrix $A\in M_d(\mathbb{Z})$. The torus carries the
metric $(u,v)\mapsto\|u-v\|$. For $M\in M_d(\mathbb{R})$ let $\|M\|$ be the maximum of $\|Mx\|$ for $\|x\|\leq1$. The eigenvalues of a real
matrix, and of an endomorphism of a real vector space of finite dimension, are the complex zeros of its characteristic polynomial, and *with
multiplicities* means that each of them is repeated according to its multiplicity as a zero. Empty products are $1$, and empty sums are $0$.
The volume $\operatorname{vol}(B)$ of a Borel set $B\subseteq\mathbb{R}^d$ is its Lebesgue measure. The topological entropy $h(T,X)$ of a
map $T\colon X\to X$, the numbers $\mathrm{cov}_n(T,X,U)$ and $\mathrm{net}_n(T,X,U)$, and the conventions $\log0=-\infty$ and
$\log\infty=\infty$ are those of [](#sec-topological-entropy). The entropy $H_\mu(\xi)$ of a countable partition $\xi$ is that of
[](#sec-entropy-of-partitions). For a map $T$ that preserves the probability measure $\mu$, the iterated partitions $\xi^T_n$, the entropy
$h_\mu(T,\xi)$ with respect to $\xi$, and the entropy $h_\mu(T)$ are those of [](#sec-kolmogorov-sinai-entropy).

(sec-et-bowen-balls)=
## Bowen balls of endomorphisms of groups

The points whose images stay close to the images of a given point during the first $n$ steps form a Bowen ball. For an endomorphism of a
group with an invariant metric all Bowen balls with the same radius and the same $n$ are translates of each other. So they have the same
measure for every invariant measure. If the whole group has measure $1$, the reciprocal of the measure of a Bowen ball is, up to a change of
the radius, the number of Bowen balls that are needed to cover the group.

:::{prf:proposition} Bowen balls of endomorphisms
:label: prop-bowen-balls-of-endomorphisms

Let $G$ be a topological group with the identity element $e$ whose topology is induced by a metric $\varrho$ with
$\varrho(gx,gy)=\varrho(x,y)$ for all $g,x,y\in G$. Let $T\colon G\to G$ be a homomorphism, let $r>0$ and $n\in\mathbb{N}$, and for $x\in G$
let

$$
D_n(x,r)=\{y\in G:\varrho(T^k(x),T^k(y))<r\text{ for }0\leq k<n\}.
$$

Then $D_n(x,r)=x\,D_n(e,r)$ for every $x\in G$. Let $T$ be continuous, and let $\mu$ be a *left invariant* measure on the Borel sets of $G$,
that is, $\mu(xB)=\mu(B)$ for all $x\in G$ and all Borel sets $B\subseteq G$. Then the sets $D_n(x,r)$ with $x\in G$ are open and have the
same measure.
:::

:::{prf:proof}
For $y\in G$ and $k\in\mathbb{N}$

$$
\varrho(T^k(x),T^k(y))=\varrho(e,T^k(x)^{-1}T^k(y))=\varrho(e,T^k(x^{-1}y)) .
$$

So $y\in D_n(x,r)$ if and only if $x^{-1}y\in D_n(e,r)$. If $T$ is continuous, then $D_n(x,r)$ is an intersection of finitely many open
sets, and $\mu(D_n(x,r))=\mu(x\,D_n(e,r))=\mu(D_n(e,r))$.
:::

In the notation of {prf:ref}`def-dynamical-entourage` the set $D_n(x,r)$ is $U^T_n(x)$ for the entourage $U_r=\{(x,y):\varrho(x,y)<r\}$.

:::{prf:proposition} Nets, covers, and Bowen balls
:label: prop-nets-covers-and-bowen-balls

Let $G$, $\varrho$, and $D_n(x,r)$ be as in {prf:ref}`prop-bowen-balls-of-endomorphisms`, let $T\colon G\to G$ be a continuous homomorphism,
and let $\mu$ be a left invariant measure on the Borel sets of $G$ with $\mu(G)=1$. For $r>0$ let
$U_r=\{(x,y)\in G\times G:\varrho(x,y)<r\}$. For all $n\in\mathbb{N}$ and $r>0$

$$
\begin{gathered}
\mathrm{net}_n(T,G,U_r)\leq\frac1{\mu(D_n(e,r))},\\
\mathrm{cov}_n(T,G,U_{2r})\leq\frac1{\mu(D_n(e,r))}\leq\mathrm{cov}_n(T,G,U_r),
\end{gathered}
$$

where $\frac10=\infty$.
:::

:::{prf:proof}
Let $c=\mu(D_n(e,r))$. This is the measure of $D_n(x,r)$ for every $x\in G$. If $s$ is a finite $(U_r,n)$-dynamical net, then the sets
$D_n(x,r)$ with $x\in s$ are pairwise disjoint, and so $|s|\,c\leq1$. This is the first inequality. The relation $U_r$ is reflexive and
symmetric, and by the triangle inequality $U_r\circ U_r\subseteq U_{2r}$. So

$$
\mathrm{cov}_n(T,G,U_{2r})\leq\mathrm{cov}_n(T,G,U_r\circ U_r)\leq\mathrm{net}_n(T,G,U_r)
$$

by {prf:ref}`prop-cover-numbers`(1) and {prf:ref}`prop-covers-nets`(2). If $s$ is a finite $(U_r,n)$-dynamical cover of $G$, then for every
$x\in G$ there is $y\in s$ with $x\in D_n(y,r)$. So $G$ is the union of the sets $D_n(y,r)$ with $y\in s$, and $1\leq|s|\,c$. This is the
last inequality.
:::

:::{prf:proposition} Entropy by Bowen balls
:label: prop-entropy-by-bowen-balls

Under the hypotheses of {prf:ref}`prop-nets-covers-and-bowen-balls`, and for the uniformity of the metric $\varrho$
({prf:ref}`prop-metric-balls`(5)), the topological entropy of $T$ is

$$
h(T,G)=\sup_{r>0}\ \limsup_{n\to\infty}\Bigl(-\frac1n\log\mu(D_n(e,r))\Bigr) .
$$

The upper limit does not increase if $r$ is replaced by a larger number.
:::

:::{prf:proof}
Let $b(r)$ be the upper limit. If $r\leq r'$, then $D_n(e,r)\subseteq D_n(e,r')$, and so $b(r)\geq b(r')$. By
{prf:ref}`prop-nets-covers-and-bowen-balls` we have $h_{\mathrm{net}}(T,G,U_r)\leq b(r)\leq h_{\mathrm{cov}}(T,G,U_r)$. Both bounds converge
to $h(T,G)$ for $r\to0$ ({prf:ref}`thm-entropy-over-small-radii`). So $h(T,G)$ is the limit of $b(r)$ for $r\to0$, and since $b$ is
nonincreasing, this limit is the supremum.
:::

(sec-et-volumes)=
## Volumes of Bowen balls

For a linear map of $\mathbb{R}^d$ the Bowen balls with the centre $0$ become thin in the directions that belong to the eigenvalues outside
the closed unit disc. In the other directions they shrink at most subexponentially.

:::{prf:lemma} Lower bound for the volumes of Bowen balls
:label: lem-lower-bound-for-volumes-of-bowen-balls

Let $M\in M_d(\mathbb{R})$, let $D$ be the product of the absolute values $|\mu|>1$ of the eigenvalues of $M$ outside the closed unit disc,
with multiplicities, and let $r>0$. For $n\in\mathbb{N}$ let

$$
B_n=\{x\in\mathbb{R}^d:\|M^kx\|<r\text{ for }0\leq k<n\}.
$$

Then

$$
\liminf_{n\to\infty}\frac1n\log\operatorname{vol}(B_n)\geq-\log D .
$$
:::

:::{prf:proof}
For $d=0$ all volumes are $1$, and $D=1$. Let $d\geq1$. Let $\mathbb{R}^d=S\oplus U$ be the splitting of
{prf:ref}`lem-splitting-by-the-eigenvalues`, and let $f$ and $g$ be the restrictions of $M$ to $S$ and to $U$. By
{prf:ref}`cor-trace-determinant-eigenvalues`, applied to a matrix of $g$ over $\mathbb{C}$, we have $|\det g|=D$. So $g$ is bijective. Let
$\varrho>1$. All eigenvalues of $f$ have an absolute value less than $\varrho$, and those of $g^{-1}$ have an absolute value less than $1$.
By {prf:ref}`lem-growth-of-powers` there is $C_0>0$ with $\|f^k(y)\|\leq C_0\varrho^k\|y\|$ and $\|g^{-k}(z)\|\leq C_0\|z\|$ for all
$k\in\mathbb{N}$, $y\in S$, and $z\in U$.

Let $L\colon\mathbb{R}^d\to\mathbb{R}^d$ be the linear map with $L(y+z)=\varrho y+g(z)$ for $y\in S$ and $z\in U$. It is bijective, and by
{prf:ref}`prop-determinant-endomorphism`(4) we have $|\det L|=\varrho^{\dim S}D\leq\varrho^dD$. Let $\eta=\frac r{2C_0}$, and let $E$ be the
set of the vectors $y+z$ with $y\in S$, $z\in U$, $\|y\|<\eta$, and $\|z\|<\eta$. The projections of $\mathbb{R}^d$ onto $S$ and $U$ are
linear, and hence continuous ({prf:ref}`thm-finite-dimensional-norms`). So $E$ is open and contains $0$. Hence it contains a box, and
$\operatorname{vol}(E)>0$ ({prf:ref}`thm-lebesgue-measure-on-euclidean-space`(1)).

Let $n\geq1$, and let $x=y+z$ with $y\in S$, $z\in U$, and $L^n(x)\in E$. So $\|\varrho^ny\|<\eta$ and $\|g^n(z)\|<\eta$. For $0\leq k<n$ we
have $\|f^k(y)\|\leq C_0\varrho^{k-n}\|\varrho^ny\|<\frac r2$ and $\|g^k(z)\|=\|g^{-(n-k)}(g^n(z))\|<\frac r2$, and so $\|M^kx\|<r$. Hence
$x\in B_n$. We have shown that $L^{-n}(E)\subseteq B_n$. By {prf:ref}`thm-linear-images-of-lebesgue-measure`(1)

$$
\operatorname{vol}(B_n)\geq|\det L|^{-n}\operatorname{vol}(E)\geq(\varrho^dD)^{-n}\operatorname{vol}(E) .
$$

So the lower limit is at least $-\log D-d\log\varrho$, for every $\varrho>1$.
:::

:::{prf:lemma} Volumes of Bowen balls of a matrix
:label: lem-volumes-of-bowen-balls-of-matrices

Let $M$, $D$, $r$, and $B_n$ be as in {prf:ref}`lem-lower-bound-for-volumes-of-bowen-balls`. There is a constant $C>0$ with
$\operatorname{vol}(B_n)\leq C\,D^{-n}$ for all $n\geq1$, and

$$
\lim_{n\to\infty}\frac1n\log\operatorname{vol}(B_n)=-\log D .
$$
:::

:::{prf:proof}
For $d=0$ all volumes are $1$, and $D=1$. Let $d\geq1$, let $\mathbb{R}^d=S\oplus U$ be the splitting of
{prf:ref}`lem-splitting-by-the-eigenvalues`, and let $g$ be the restriction of $M$ to $U$. By {prf:ref}`cor-trace-determinant-eigenvalues`,
applied to a matrix of $g$ over $\mathbb{C}$, we have $|\det g|=D$, and so $g$ is bijective. The linear map
$L\colon\mathbb{R}^d\to\mathbb{R}^d$ with $L(y+z)=y+g(z)$ for $y\in S$ and $z\in U$ is bijective with $|\det L|=D$
({prf:ref}`prop-determinant-endomorphism`(4)). The projections of $\mathbb{R}^d$ onto $S$ and $U$ are continuous
({prf:ref}`thm-finite-dimensional-norms`). So there is $\kappa\geq1$ with $\|y\|\leq\kappa\|y+z\|$ and $\|z\|\leq\kappa\|y+z\|$ for all
$y\in S$ and $z\in U$. Let $E$ be the set of the vectors $y+z$ with $y\in S$, $z\in U$, $\|y\|<\kappa r$, and $\|z\|<\kappa r$. This set is
open and bounded, and so $\operatorname{vol}(E)$ is finite ({prf:ref}`thm-lebesgue-measure-on-euclidean-space`(1)).

Let $n\geq1$, and let $x=y+z\in B_n$ with $y\in S$ and $z\in U$. Then $\|y\|\leq\kappa\|x\|<\kappa r$. The component of $M^{n-1}x$ in $U$ is
$g^{n-1}(z)$, and so $\|g^{n-1}(z)\|\leq\kappa\|M^{n-1}x\|<\kappa r$. Hence $L^{n-1}(x)=y+g^{n-1}(z)$ is in $E$. So
$B_n\subseteq L^{-(n-1)}(E)$, and by {prf:ref}`thm-linear-images-of-lebesgue-measure`(1)

$$
\operatorname{vol}(B_n)\leq D^{-(n-1)}\operatorname{vol}(E) .
$$

This is the first claim with $C=D\operatorname{vol}(E)$. So the upper limit of the numbers $\frac1n\log\operatorname{vol}(B_n)$ is at most
$-\log D$, and by {prf:ref}`lem-lower-bound-for-volumes-of-bowen-balls` the lower limit is at least $-\log D$.
:::

:::{prf:proposition} Bowen balls of the torus
:label: prop-bowen-balls-of-the-torus

Let $A\in M_d(\mathbb{Z})$, let $r$ be a real number, and for $n\in\mathbb{N}$ let

$$
\begin{aligned}
B_n&=\{x\in\mathbb{R}^d:\|A^kx\|<r\text{ for }0\leq k<n\},\\
D_n&=\{u\in\mathbb{T}^d:\|T_A^k(u)\|<r\text{ for }0\leq k<n\}.
\end{aligned}
$$

If $r\leq\frac12$ and $n\geq1$, then $\operatorname{vol}(B_n)\leq\lambda(D_n)$.
:::

:::{prf:proof}
Let $Q=\prod_j(-\frac12,\frac12]$. By {prf:ref}`prop-properties-of-the-torus`(3) we have
$\lambda(D_n)=\operatorname{vol}(Q\cap\pi^{-1}(D_n))$. Let $x\in B_n$. Then $\|x\|<r\leq\frac12$, because $n\geq1$, and so $x\in Q$.
Moreover $\|T_A^k(\pi(x))\|=\|\pi(A^kx)\|\leq\|A^kx\|<r$ for $0\leq k<n$ ({prf:ref}`prop-rules-for-toral-endomorphisms` and
{prf:ref}`prop-properties-of-the-torus`(2)), and so $\pi(x)\in D_n$. Hence $B_n\subseteq Q\cap\pi^{-1}(D_n)$.
:::

:::{prf:proposition} Small Bowen balls of the torus
:label: prop-small-bowen-balls-of-the-torus

In {prf:ref}`prop-bowen-balls-of-the-torus` let $0<r\leq\frac12$, $\|A\|\,r\leq\frac12$, and $n\geq1$. Then
$\operatorname{vol}(B_n)=\lambda(D_n)$.
:::

:::{prf:proof}
The inequality $\leq$ is {prf:ref}`prop-bowen-balls-of-the-torus`. Let $Q=\prod_j(-\frac12,\frac12]$, and let $x\in Q$ with
$u=\pi(x)\in D_n$. Then $\|x\|\leq\frac12$, and so $\|x\|=\|u\|$ ({prf:ref}`prop-properties-of-the-torus`(2)). By
{prf:ref}`lem-small-orbits-in-the-torus` we have $\|A^kx\|=\|T_A^k(u)\|<r$ for $0\leq k<n$, and so $x\in B_n$. Hence
$Q\cap\pi^{-1}(D_n)\subseteq B_n$, and $\lambda(D_n)=\operatorname{vol}(Q\cap\pi^{-1}(D_n))\leq\operatorname{vol}(B_n)$ by
{prf:ref}`prop-properties-of-the-torus`(3).
:::

(sec-et-entropy)=
## The entropy formula

The volumes of the Bowen balls of the matrix are known up to subexponential factors, and for small radii they are the measures of the Bowen
balls of the torus. Together with {prf:ref}`prop-entropy-by-bowen-balls` this gives the entropy. The upper bound needs only
{prf:ref}`lem-lower-bound-for-volumes-of-bowen-balls` and the inequality of {prf:ref}`prop-bowen-balls-of-the-torus`.

:::{prf:theorem} Spectral bound for the entropy
:label: thm-spectral-bound-for-the-entropy

Let $A\in M_d(\mathbb{Z})$, and let $\mu_1,\dots,\mu_d$ be the eigenvalues of $A$ with multiplicities. The topological entropy of $T_A$
satisfies

$$
h(T_A,\mathbb{T}^d)\leq\sum_{|\mu_i|>1}\log|\mu_i| .
$$
:::

:::{prf:proof}
The metric $\|u-v\|$ of $\mathbb{T}^d$ is invariant under translations and induces the topology
({prf:ref}`prop-properties-of-the-torus`(2)), and $\lambda$ is an invariant Borel measure with $\lambda(\mathbb{T}^d)=1$. So
{prf:ref}`prop-entropy-by-bowen-balls` applies to $T_A$, which is continuous ({prf:ref}`prop-rules-for-toral-endomorphisms`(1)), and it is
enough to consider radii $r$ with $0<r\leq\frac12$. For such $r$ and $n\geq1$ let $B_n$ and $D_n$ be as in
{prf:ref}`prop-bowen-balls-of-the-torus`. Then

$$
-\frac1n\log\lambda(D_n)\leq-\frac1n\log\operatorname{vol}(B_n) ,
$$

and by {prf:ref}`lem-lower-bound-for-volumes-of-bowen-balls` the upper limit of the right-hand side for $n\to\infty$ is at most
$\sum_{|\mu_i|>1}\log|\mu_i|$.
:::

:::{prf:theorem} Entropy of toral endomorphisms
:label: thm-entropy-of-toral-endomorphisms

Let $A\in M_d(\mathbb{Z})$, and let $\mu_1,\dots,\mu_d$ be the eigenvalues of $A$ with multiplicities. The topological entropy of $T_A$ is

$$
h(T_A,\mathbb{T}^d)=\sum_{|\mu_i|>1}\log|\mu_i| .
$$
:::

:::{prf:proof}
By {prf:ref}`thm-spectral-bound-for-the-entropy` the entropy is at most the sum. For the other inequality choose $r>0$ with $r\leq\frac12$
and $\|A\|\,r\leq\frac12$, and let $B_n$ and $D_n$ be as in {prf:ref}`prop-bowen-balls-of-the-torus`. Then
$\lambda(D_n)=\operatorname{vol}(B_n)$ for every $n\geq1$ ({prf:ref}`prop-small-bowen-balls-of-the-torus`). So $-\frac1n\log\lambda(D_n)$
converges to $\sum_{|\mu_i|>1}\log|\mu_i|$ by {prf:ref}`lem-volumes-of-bowen-balls-of-matrices`, and by
{prf:ref}`prop-entropy-by-bowen-balls`, applied to $T_A$, $\lambda$, and the metric $\|u-v\|$, this limit is at most $h(T_A,\mathbb{T}^d)$.
:::

No condition on the determinant is needed. If no eigenvalue lies outside the closed unit disc, the entropy is $0$, although the powers of
$A$ need not be bounded, as for the map $(u,v)\mapsto(u+v,v)$.

:::{prf:corollary} Entropy and periodic points
:label: cor-entropy-and-periodic-points-of-toral-endomorphisms

Let $A\in M_d(\mathbb{Z})$.

1. If $d\geq1$ and $T_A$ is ergodic for the Haar measure, then $h(T_A,\mathbb{T}^d)>0$.
1. Let no eigenvalue of $A$ have absolute value $1$. For every $n\geq1$ the number $p_n$ of the points $u\in\mathbb{T}^d$ with $T_A^n(u)=u$
   is finite, and $\frac1n\log p_n\to h(T_A,\mathbb{T}^d)$ for $n\to\infty$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-eigenvalue-outside-the-unit-disc` the matrix $A$ has an eigenvalue outside the closed unit disc, and
{prf:ref}`thm-entropy-of-toral-endomorphisms` applies.

(2) Let $\mu_1,\dots,\mu_d$ be the eigenvalues of $A$ with multiplicities. The matrix $A$ is similar over $\mathbb{C}$ to an upper
triangular matrix with these diagonal entries ({prf:ref}`thm-triangularisable-endomorphisms`), and so $\det(1-A^n)=\prod_i(1-\mu_i^n)$. No
factor is $0$ for $n\geq1$. By {prf:ref}`thm-number-of-periodic-points-of-toral-endomorphisms` we have
$\frac1n\log p_n=\sum_i\frac1n\log|1-\mu_i^n|$. If $|\mu_i|<1$, then $\log|1-\mu_i^n|\to0$. If $|\mu_i|>1$, then
$\frac1n\log|1-\mu_i^n|=\log|\mu_i|+\frac1n\log|1-\mu_i^{-n}|$, and the last term tends to $0$. So the limit is
$\sum_{|\mu_i|>1}\log|\mu_i|$, which is the entropy by {prf:ref}`thm-entropy-of-toral-endomorphisms`.
:::

If there are eigenvalues of absolute value $1$ that are not roots of unity, the numbers $|1-\mu_i^n|$ are small for some $n$, and this
argument does not apply. For every expansive map of a metric space the upper limit of the numbers $\frac1n\log p_n$ is at most the
topological entropy ({prf:ref}`prop-periodic-points-and-entropy`).

(sec-et-haar-measure)=
## The entropy for the Haar measure

A toral endomorphism $T_A$ is surjective if and only if $\det A\neq0$ ({prf:ref}`prop-surjective-toral-endomorphisms`), and in this case it
preserves the Haar measure ({prf:ref}`thm-toral-endomorphisms-and-haar-measure`). So it has an entropy for this measure. An atom of an
iterated partition is contained in a Bowen ball, if the atoms of the partition are small, and the measures of the Bowen balls are known.
This gives a lower bound for the entropy. The upper bound is a case of Goodwyn's inequality: the entropy of a continuous map for an
invariant probability measure is at most its topological entropy. For the maps of a torus the inequality follows from the fact that a small
ball meets at most $2^d$ cubes of a partition into cubes. This gives the inequality with an error of at most $d\log2$, and the error
disappears if one applies the estimate to the powers of the map.

:::{prf:theorem} Goodwyn's inequality on the torus
:label: thm-goodwyn-inequality-on-the-torus

Let $T\colon\mathbb{T}^d\to\mathbb{T}^d$ be a continuous map, and let $\mu$ be a Borel probability measure on $\mathbb{T}^d$ that is
invariant under $T$. Then $h_\mu(T)\leq h(T,\mathbb{T}^d)$.
:::

:::{prf:proof}
*An estimate with an error.* We show that $h_\mu(T)\leq h(T,\mathbb{T}^d)+d\log2$. For $N\geq1$ and $i\in\mathbb{Z}^d$ let
$W_i=\prod_{j=1}^d(\frac{i_j}N,\frac{i_j+1}N]\subseteq\mathbb{R}^d$. By {prf:ref}`prop-properties-of-the-torus`(3), with $s=0$, the sets
$\pi(W_i)$ with $0\leq i_j<N$ for all $j$ are pairwise disjoint, and their union is $\mathbb{T}^d$. They are Borel sets, because
$\mathbb{R}^d$ and the compact metrizable space $\mathbb{T}^d$ are Polish ({prf:ref}`ex-polish-spaces`) and $\pi$ is continuous and
injective on the Borel set $W_i$ ({prf:ref}`thm-lusin-souslin`). So they are the atoms of a finite partition $\xi_N$ of $\mathbb{T}^d$.
Every set $\pi(W_i)$ with $i\in\mathbb{Z}^d$ is one of them, because $\pi$ is invariant under the translations by elements of
$\mathbb{Z}^d$. The diameter of an atom is at most $\frac1N$ ({prf:ref}`prop-properties-of-the-torus`(2)).

Let $r=\frac1{2N}$, and let $v=\pi(x)$ with $x\in\mathbb{R}^d$. If $u\in\mathbb{T}^d$ and $\|u-v\|<r$, then $u-v=\pi(z)$ with
$\|z\|=\|u-v\|<r$, and so $u=\pi(x+z)$. The $j$th coordinate of $x+z$ is in the open interval $(x_j-r,x_j+r)$. This interval has the length
$\frac1N$. So it contains at most one of the numbers $\frac kN$ with $k\in\mathbb{Z}$, and it meets at most two of the intervals $(\frac
kN,\frac{k+1}N]$. Hence the ball with the centre $v$ and the radius $r$ meets at most $2^d$ atoms of $\xi_N$.

Let $U=\{(u,v):\|u-v\|<r\}$, let $n\geq1$, and let $s$ be a finite $(U,n)$-dynamical cover of $\mathbb{T}^d$. Let $y\in s$. If $(u,y)\in
U^T_n$, then for $0\leq k<n$ the point $T^k(u)$ is in the ball with the centre $T^k(y)$ and the radius $r$, and so $\xi_N(T^k(u))$ is one of
at most $2^d$ indices. Hence the map $(\xi_N)^T_n$ has at most $2^{dn}$ values on the set of these points $u$. Every point of $\mathbb{T}^d$
is in such a set for some $y\in s$. So $(\xi_N)^T_n$ has at most $2^{dn}|s|$ nonempty atoms, and by
{prf:ref}`thm-largest-entropy-of-a-partition`

$$
\frac1nH_\mu((\xi_N)^T_n)\leq d\log2+\frac1n\log\mathrm{cov}_n(T,\mathbb{T}^d,U) .
$$

This is also true if there is no finite cover. The left-hand side converges to $h_\mu(T,\xi_N)$
({prf:ref}`thm-entropy-of-a-partition-as-a-limit`). The relation $U$ is an entourage ({prf:ref}`prop-metric-balls`(5)). So
$h_\mu(T,\xi_N)\leq d\log2+h(T,\mathbb{T}^d)$ for every $N\geq1$. For $N\to\infty$ the diameters of the atoms of $\xi_N$ tend to $0$
uniformly, and the left-hand side converges to $h_\mu(T)$ by {prf:ref}`thm-entropy-by-small-partitions`.

*Removal of the error.* Let $m\geq1$. The map $T^m$ is continuous, and it preserves $\mu$
({prf:ref}`prop-rules-for-measure-preserving-maps`(1)). We have $h_\mu(T^m)=m\,h_\mu(T)$ by {prf:ref}`thm-measure-entropy-of-powers`. The
space $\mathbb{T}^d$ is compact, and so $T$ is uniformly continuous ({prf:ref}`thm-heine-cantor`(1)). Hence
$h(T^m,\mathbb{T}^d)=m\,h(T,\mathbb{T}^d)$ by {prf:ref}`thm-entropy-of-iterates`(2). The estimate for $T^m$ now says that $m\,h_\mu(T)\leq
m\,h(T,\mathbb{T}^d)+d\log2$. Divide by $m$, and let $m\to\infty$.
:::

:::{prf:theorem} Entropy of toral endomorphisms for the Haar measure
:label: thm-haar-entropy-of-toral-endomorphisms

Let $A\in M_d(\mathbb{Z})$ with $\det A\neq0$, and let $\mu_1,\dots,\mu_d$ be the eigenvalues of $A$ with multiplicities. The Haar measure
$\lambda$ is invariant under $T_A$ ({prf:ref}`thm-toral-endomorphisms-and-haar-measure`), and the entropy of $T_A$ for $\lambda$ is

$$
h_\lambda(T_A)=\sum_{|\mu_i|>1}\log|\mu_i|=h(T_A,\mathbb{T}^d) .
$$
:::

:::{prf:proof}
The second equation is {prf:ref}`thm-entropy-of-toral-endomorphisms`. The map $T_A$ is continuous
({prf:ref}`prop-rules-for-toral-endomorphisms`(1)) and preserves $\lambda$ ({prf:ref}`thm-toral-endomorphisms-and-haar-measure`), and so
$h_\lambda(T_A)\leq h(T_A,\mathbb{T}^d)$ by {prf:ref}`thm-goodwyn-inequality-on-the-torus`. It remains to show that $h_\lambda(T_A)\geq\log
D$, where $D$ is the product of the numbers $|\mu_i|$ with $|\mu_i|>1$, repeated according to their multiplicities, so that $\log D$ is the
sum in the theorem.

Choose $r>0$ with $r\leq\frac12$ and $\|A\|\,r\leq\frac12$, and a finite partition $\xi$ of $\mathbb{T}^d$ into Borel sets of a diameter
less than $r$, for example the partition $\xi_N$ in the proof of {prf:ref}`thm-goodwyn-inequality-on-the-torus` with $\frac1N<r$. For
$n\geq1$ let $B_n$ and $D_n$ be as in {prf:ref}`prop-bowen-balls-of-the-torus`. Let $P$ be an atom of $\xi^{T_A}_n$ with $\lambda(P)>0$, and
let $x\in P$. If $y\in P$ and $0\leq k<n$, then $T_A^k(x)$ and $T_A^k(y)$ are in the same atom of $\xi$, and so $\|T_A^k(x)-T_A^k(y)\|<r$.
So $P$ is contained in the set $D_n(x,r)$ of {prf:ref}`prop-bowen-balls-of-endomorphisms` for the metric $\|u-v\|$, which is invariant under
translations ({prf:ref}`prop-properties-of-the-torus`(2)). By that proposition $\lambda(D_n(x,r))=\lambda(D_n(0,r))=\lambda(D_n)$. By
{prf:ref}`prop-small-bowen-balls-of-the-torus` and {prf:ref}`lem-volumes-of-bowen-balls-of-matrices` there is a constant $C>0$ that does not
depend on $n$ and $P$, with

$$
\lambda(P)\leq\lambda(D_n)=\operatorname{vol}(B_n)\leq C\,D^{-n} .
$$

So $-\log\lambda(P)\geq n\log D-\log C$ for every atom $P$ of positive measure. The entropy $H_\lambda(\xi^{T_A}_n)$ is the sum of the
numbers $-\lambda(P)\log\lambda(P)$ over these atoms, and the sum of their measures is $1$. Hence $\frac1nH_\lambda(\xi^{T_A}_n)\geq\log
D-\frac1n\log C$ for every $n\geq1$. The left-hand side converges to $h_\lambda(T_A,\xi)$ for $n\to\infty$
({prf:ref}`thm-entropy-of-a-partition-as-a-limit`). So $h_\lambda(T_A)\geq h_\lambda(T_A,\xi)\geq\log D$.
:::

:::{prf:corollary} The Haar measure has maximal entropy
:label: cor-haar-measure-has-maximal-entropy

Let $A\in M_d(\mathbb{Z})$ with $\det A\neq0$. The Haar measure $\lambda$ is a measure of maximal entropy of $T_A$, and $h_\mu(T_A)\leq
h_\lambda(T_A)$ for every Borel probability measure $\mu$ on $\mathbb{T}^d$ that is invariant under $T_A$.
:::

:::{prf:proof}
The map $T_A$ is continuous ({prf:ref}`prop-rules-for-toral-endomorphisms`(1)), and $\lambda$ is invariant under $T_A$
({prf:ref}`thm-toral-endomorphisms-and-haar-measure`). By {prf:ref}`thm-haar-entropy-of-toral-endomorphisms` we have
$h_\lambda(T_A)=h(T_A,\mathbb{T}^d)$, and by {prf:ref}`thm-goodwyn-inequality-on-the-torus` this is at least $h_\mu(T_A)$.
:::

There can be other measures of maximal entropy, even if the entropy is positive ({prf:ref}`ex-maximal-entropy-of-toral-endomorphisms`(4)).

(sec-et-examples)=
## Examples

:::{prf:example} Entropies of toral endomorphisms
:label: ex-entropy-of-toral-endomorphisms

1. The topological entropy of the cat map is $\log\frac{3+\sqrt5}2$.
1. Let $m\neq0$ be an integer. The topological entropy of the map $u\mapsto mu$ of $\mathbb{T}^d$ is $d\log|m|$.
1. The map $(u,v)\mapsto(2u,0)$ of $\mathbb{T}^2$ into itself is not surjective, and its topological entropy is $\log2$.
1. The toral automorphism $(u,v)\mapsto(u+v,v)$ of $\mathbb{T}^2$ has topological entropy $0$, although none of its powers with an exponent
   $n\geq1$ is the identity.
1. The topological entropy of the ergodic toral automorphism of $\mathbb{T}^4$ in {prf:ref}`ex-ergodic-automorphism-with-unit-eigenvalues`
   is $\log\mu$, where $\mu>1$ is the larger solution of the equation $\mu+\mu^{-1}=\frac{1+\sqrt{13}}2$.
:::

:::{prf:proof}
In each case we apply {prf:ref}`thm-entropy-of-toral-endomorphisms` to the matrix of the map.

(1) By {prf:ref}`ex-cat-map` the eigenvalues are $\frac{3+\sqrt5}2>1$ and $\frac{3-\sqrt5}2<1$.

(2) The matrix is $m1$, and its only eigenvalue is $m$, with multiplicity $d$. For $|m|=1$ the sum in the theorem is empty, and
$d\log|m|=0$.

(3) The eigenvalues of the matrix with the rows $(2,0)$ and $(0,0)$ are $2$ and $0$. The point $(0,\frac12+\mathbb{Z})$ is not in the image.

(4) The only eigenvalue of the matrix is $1$. The $n$th power of the map is $(u,v)\mapsto(u+nv,v)$.

(5) By the proof of {prf:ref}`ex-ergodic-automorphism-with-unit-eigenvalues` the matrix has the eigenvalues $\mu$ and $\mu^{-1}$, which are
the solutions of the equation, and two eigenvalues of absolute value $1$.
:::

For the doubling map of the circle, the case $m=2$ and $d=1$ of (2), {prf:ref}`thm-entropy-of-the-doubling-map` has a proof by binary
expansions.

:::{prf:example} Measures of maximal entropy on the torus
:label: ex-maximal-entropy-of-toral-endomorphisms

1. The entropy of the cat map for the Haar measure is $\log\frac{3+\sqrt5}2$.
1. Let $m\neq0$ be an integer. The entropy of the map $u\mapsto mu$ of $\mathbb{T}^d$ for the Haar measure is $d\log|m|$.
1. For the toral automorphism $(u,v)\mapsto(u+v,v)$ of $\mathbb{T}^2$ every invariant Borel probability measure has the entropy $0$ and is a
   measure of maximal entropy, for example the Haar measure and the point mass at $0$.
1. Let $f$ be the cat map, let $\lambda_2$ be the Haar measure of $\mathbb{T}^2$, and let $v\in\mathbb{T}$. For the toral automorphism
   $f\times\mathrm{id}$ of $\mathbb{T}^2\times\mathbb{T}=\mathbb{T}^3$ the product measure $\lambda_2\otimes\delta_v$ is a measure of
   maximal entropy, and its entropy is $\log\frac{3+\sqrt5}2$.
:::

:::{prf:proof}
The determinants of the matrices of the four maps are $1$, $m^d$, $1$, and $1$. So (1) and (2) follow from
{prf:ref}`thm-haar-entropy-of-toral-endomorphisms` and {prf:ref}`ex-entropy-of-toral-endomorphisms`(1) and (2).

(3) The topological entropy is $0$ by {prf:ref}`ex-entropy-of-toral-endomorphisms`(4). By {prf:ref}`thm-goodwyn-inequality-on-the-torus`
every invariant Borel probability measure has the entropy $0$. The point $0$ is fixed.

(4) The eigenvalues of the matrix of $T=f\times\mathrm{id}$ are $\frac{3+\sqrt5}2$, $\frac{3-\sqrt5}2$, and $1$ ({prf:ref}`ex-cat-map`). So
$h(T,\mathbb{T}^3)=\log\frac{3+\sqrt5}2$ by {prf:ref}`thm-entropy-of-toral-endomorphisms`. The product measure is defined on the Borel sets
of $\mathbb{T}^3$ ({prf:ref}`prop-borel-sets-of-products`(2)). The map $f$ preserves $\lambda_2$, and so $T$ preserves
$\mu=\lambda_2\otimes\delta_v$ ({prf:ref}`prop-rules-for-finite-products`(3)). By part (4) of the same proposition the projection
$\mathbb{T}^3\to\mathbb{T}^2$ onto the first factor is a factor map from $T$ with the measure $\mu$ to $f$ with the measure $\lambda_2$. By
{prf:ref}`thm-measure-entropy-of-factors` and (1) we have $h_\mu(T)\geq h_{\lambda_2}(f)=\log\frac{3+\sqrt5}2$. By
{prf:ref}`thm-goodwyn-inequality-on-the-torus` the entropy $h_\mu(T)$ is not larger than $h(T,\mathbb{T}^3)$.
:::

For $d=1$, {prf:ref}`ex-entropy-of-affine-circle-maps` computes the entropy in (2) in another way, by counting arcs and preimages.

% history

The entropy of measure-preserving maps was computed for toral automorphisms before topological entropy was defined. A note of Sinai of 1959
derives it for the ergodic automorphisms of the two-dimensional torus, with respect to the Haar measure, and gives the formula for the
ergodic automorphisms of a torus of any dimension whose eigenvalues are all real (§ 3, pp. 769–771 of {cite}`Sinai1959`). Rokhlin's paper of
1961 adds the endomorphisms of the two-dimensional torus that are given by a matrix both of whose eigenvalues have an absolute value greater
than $1$: their entropy is $\log|\det A|$ (p. 517 of {cite}`Rokhlin1961`). A note of Genis of 1961 states, without a proof, that the entropy
of every ergodic automorphism of a torus is the sum of $\log|\lambda_i|$ over the eigenvalues $\lambda_i$ with $|\lambda_i|>1$ (Theorem 4,
p. 993 of {cite}`Genis1961`). Arnold and Avez state Sinai's formula for the ergodic automorphisms with determinant $1$, and the general
formula, with the sum over the eigenvalues outside the unit disc, for an ergodic automorphism of a torus of any dimension whose matrix has
distinct eigenvalues. For the latter they refer to Genis and to a correction of the proof by Abramov (Example 12.29, p. 43 of
{cite}`ArnoldAvez1968`).

Adler, Konheim, and McAndrew, who introduced topological entropy in 1965, computed it for the automorphisms of the two-dimensional torus
whose matrix has two linearly independent real eigenvectors. They cover the plane by parallelograms with sides parallel to these
eigenvectors. They remark that the same argument gives the sum of the logarithms of the absolute values of the eigenvalues outside the unit
disc for an automorphism of a torus of any dimension $n$, if all eigenvalues of its matrix are real and there are $n$ linearly independent
eigenvectors (Example 4 and the following remark, p. 316 of {cite}`AdlerKonheimMcAndrew1965`). They compare this with the entropy for the
Haar measure, and conjecture that both are equal for every continuous automorphism of a compact separable group (Conjecture 3, p. 318 of
{cite}`AdlerKonheimMcAndrew1965`).

Bowen introduced in 1971 the topological entropy of a uniformly continuous map of a metric space. The paper proves that it is the rate at
which the measure of the Bowen balls decreases, if there is a measure for which Bowen balls with different centres have comparable measures
(Proposition 7, p. 405 of {cite}`Bowen1971`). For an endomorphism of a Lie group it deduces that the entropy is the sum of the logarithms of
the absolute values of the eigenvalues of the derivative at the identity outside the unit disc (Corollary 16, p. 409 of {cite}`Bowen1971`).
This contains {prf:ref}`thm-entropy-of-toral-endomorphisms`; the paper calls the formula for tori well known (p. 402 of {cite}`Bowen1971`).
For surjective endomorphisms of compact metrizable groups it proves that the topological entropy is the entropy for the Haar measure, and it
credits the case of tori to Berg (Theorem 9 and the following remark, p. 406 of {cite}`Bowen1971`). Berg's thesis, to which it refers, we
have not seen. The proofs on this page follow Bowen's method. Walters's book has the formula for affine maps of the torus with a surjective
linear part, for the topological entropy and for the entropy with respect to the Haar measure (Theorem 8.15, p. 203 of {cite}`Walters1982`).

The inequality between the two kinds of entropy was conjectured by Adler, Konheim, and McAndrew for the homeomorphisms of a compact space,
as Goodwyn reports (p. 679 of {cite}`Goodwyn1969`). Goodwyn proved it in 1969 for the continuous maps of a compact metric space (Theorem 4,
p. 687 of {cite}`Goodwyn1969`). The paper first treats the shift on the sequences of points of an $n$-dimensional cube. Closed covers of the
cube by small boxes, of which at most $n+1$ have a common point, give the inequality with the error $\log(n+1)$, and the error is removed by
an application to the powers of the map (Corollaries 1 and 2, p. 683 of {cite}`Goodwyn1969`). Bowen's paper of 1971 has another proof, for
the compact metric spaces of finite covering dimension. It uses partitions for which every small ball meets a bounded number of members.
This proves the inequality with an error that does not depend on the map, and the error is removed in the same way (Proposition 5, pp.
404–405 of {cite}`Bowen1971`). The proof of {prf:ref}`thm-goodwyn-inequality-on-the-torus` is this proof for the torus. Walters gives a
proof for all compact metric spaces that is due to Misiurewicz and removes an error in the same way (Theorem 8.6, pp. 188–189 of
{cite}`Walters1982`). The lower bound for the entropy with respect to the Haar measure, by the measures of Bowen balls, is that of Bowen
(Proposition 7, pp. 405–406 of {cite}`Bowen1971`), which Walters gives for the affine transformations of compact metrizable groups (Theorem
8.11, p. 197 of {cite}`Walters1982`). If the entropy of such a transformation with respect to the Haar measure is finite, then the Haar
measure is the only measure of maximal entropy if and only if it is ergodic. Walters's book credits this result to Berg {cite:p}`Berg1969`,
to Conze, and to an earlier paper of Walters (p. 194 of {cite}`Walters1982`). Berg's paper we have not seen.

Walters also shows that the entropy of an expansive toral automorphism is the exponential growth rate of the number of its periodic points,
and adds that this holds for every ergodic toral automorphism, with a more delicate proof (Theorem 8.18, p. 205 of {cite}`Walters1982`).
Lind explains the difficulty in the case of an ergodic toral automorphism that has eigenvalues of absolute value $1$. That the growth rate
exists and is the entropy is equivalent to a consequence of results of Gelfond, whose book we have not seen {cite:p}`Gelfond1960`: for every
such eigenvalue $\mu$ and every $\varepsilon>0$ there is a constant $C>0$ with $|\mu^k-1|>Ce^{-\varepsilon k}$ for all $k\geq1$ (pp. 55 and
57 of {cite}`Lind1982`).

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors). In the directory
`TauCeti/Dynamics/TopologicalEntropy` the file `AdditiveBowen.lean` treats the Bowen balls of an endomorphism of a commutative group with a
seminorm, and bounds the numbers of points in nets and covers and the entropy from above by the reciprocals of their measures. The file
`LinearBowenVolume.lean` has the lower bound of {prf:ref}`lem-lower-bound-for-volumes-of-bowen-balls`. The files `ToralEndomorphism.lean`
and `ToralEndomorphism/Spectral.lean` have the inequality between the volumes on $\mathbb{R}^d$ and the measures on the torus, and the upper
bound for the entropy by the eigenvalues. The file `TauCeti/Dynamics/Ergodic/MeasureEntropy/Goodwyn.lean` has Goodwyn's inequality for the
continuous maps of a compact uniform space. The definition of topological entropy by covers and nets is that of Mathlib, in the directory
`Mathlib/Dynamics/TopologicalEntropy` (by Damien Thomine and Pietro Monticone). These files do not contain the estimates in the other
direction, that is, the inequality between the measure of a Bowen ball and the number of points in a cover with the same radius, and the
upper bound for the volumes. So they contain neither the equality of {prf:ref}`thm-entropy-of-toral-endomorphisms` nor the relation with the
periodic points, and for the Haar measure they give only the upper bound of {prf:ref}`thm-haar-entropy-of-toral-endomorphisms`.
