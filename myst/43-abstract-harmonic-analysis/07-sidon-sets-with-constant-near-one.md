(sec-sidon-constant-near-one)=
# Sidon sets with constant near one

A Sidon set whose constant is close to one behaves almost like a set of independent frequencies: with one rotation of the circle and one
common phase shift, all frequencies can be brought close to arbitrary prescribed phases. For example, let $A\geq3$ be an integer. The set
$\{1,A,A^2,\dots\}$ of the powers of $A$ has a Sidon constant of at most $\frac{A-1}{A-2}$, which is close to one if $A$ is large
({prf:ref}`ex-powers-sidon-constant`). For arbitrary points $y_0,y_1,\dots$ of the circle $\mathbb{R}/\mathbb{Z}$ there is a point $t$ such
that every $A^jt$ is within the distance $\frac1{2(A-1)}$ of $y_j$. Indeed, one can choose successively points $t_0,t_1,\dots$ with
$A^jt_j=y_j$ such that the distance from $t_j$ to $t_{j+1}$ is at most $\frac12A^{-j-1}$, and take their limit $t$.

Let $\eta=1-1/C(F)$ be the difference between one and the reciprocal of the Sidon constant $C(F)$ of a finite set $F$ of integers. If $\eta$
is small, then all groups of linear relations with coefficient sum zero between the elements of $F$ have large determinants. The bounds for
the character radius of a lattice turn this into statements on simultaneous approximation by rotations. The page also determines what can be
achieved by several rotations, and how far one rotation can move all elements of $F$ away from zero.

This page contains, as its main results, the lower bound for the determinants of the relation lattices in terms of the Sidon constant
({prf:ref}`prop-sidon-relation-determinant`); the theorem that sets with a Sidon constant close to one are interpolation sets
({prf:ref}`cor-sidon-constant-near-one-interpolation`); the division of a set of frequencies into $k$ classes, each of which is governed by
one rotation with an error of the order $\eta^{(1-1/k)/2}$ ({prf:ref}`thm-several-rotations`), and the proof that this exponent is the best
possible one ({prf:ref}`prop-several-rotations-optimal`); and the theorem that one rotation moves all elements of a set of nonzero integers
to a distance of at least $\frac13-O(\sqrt\eta)$ from zero ({prf:ref}`thm-one-rotation-separation`).

It also contains the definition of the two deficits ({prf:ref}`def-sidon-deficits`); a bound for the weighted mean of the squares of the
phase errors ({prf:ref}`lem-average-phase-error`) and a converse estimate ({prf:ref}`lem-deficit-from-approximation`); the volume of a set
that covers a torus ({prf:ref}`lem-volume-of-torus-image`); the finite sets with constant one ({prf:ref}`cor-sets-with-constant-one`); the
Sidon constant of a set with one balanced relation, and of three integers ({prf:ref}`prop-sidon-constant-three-integers`); balanced
subgroups of groups of relations ({prf:ref}`lem-balanced-subgroups-of-relations`); a method to divide a set of coordinates by means of the
minimisers of the normalised determinant ({prf:ref}`lem-partition-by-minimisers`), with a consequence for arbitrary integral lattices
({prf:ref}`prop-two-colour-lattice-estimate`); a change of the metric that enlarges the least normalised determinant of the relation
lattices ({prf:ref}`lem-relation-lattice-metric`); an approximation with small errors at a few marked frequencies
({prf:ref}`lem-marked-frequencies`); and the sets $\{1,2,3N\}$ ({prf:ref}`ex-triples-one-rotation`).

**Conventions.** Let $\mathbb{T}=\mathbb{R}/\mathbb{Z}$. For $t=x+\mathbb{Z}$ in $\mathbb{T}$ let $e(t)=e^{2\pi ix}$, and let
$\|t\|=\min_{k\in\mathbb{Z}}|x-k|\in[0,\frac12]$ be the distance from $t$ to $0$. For a real number $x$ we also write $\|x\|$ for
$\|x+\mathbb{Z}\|$, and $q\colon\mathbb{R}^I\to\mathbb{T}^I$ is the canonical map. The absolute value $|x|$ of a vector $x$ of
$\mathbb{R}^I$, or of another real inner product space, is its norm, and for $x\in\mathbb{R}^I$ let $|x|_\infty=\max_i|x_i|$ and
$|x|_1=\sum_i|x_i|$. The vectors $e_i$ are the standard basis of $\mathbb{R}^I$, and $|A|$ is the number of elements of a finite set $A$.
For $b\in\mathbb{Z}^I$ and $y\in\mathbb{T}^I$ let $b\cdot y=\sum_ib_iy_i\in\mathbb{T}$, and for a subgroup $M$ of $\mathbb{Z}^I$ let
$M^\perp=\{z\in\mathbb{T}^I:b\cdot z=0\text{ for all }b\in M\}$. The determinant $\det G$ of a lattice $G$ of any rank is that of
{prf:ref}`def-determinant-of-a-subgroup`. The least normalised determinant $R(M)$, the active coordinates of a group $G$, whose set is
$\operatorname{supp}G$, and the relation lattices $L(F)$ and $L^+(F)$ are those of {prf:ref}`def-least-normalised-determinant`, with
$R(\{0\})=\infty$ and $\pi/\infty=0$. The character radius $\mu(M)$ is that of {prf:ref}`def-characters-of-a-lattice-radius`. The Sidon
constant $C$ and the real-part constant $c$ are those of {prf:ref}`def-sidon-set-harmonic-analysis`, for sets of integers that are
considered as characters of $\mathbb{T}$. The base of the natural logarithm is $\mathrm{e}$, and

$$
a=\frac1{\sqrt{2\pi\mathrm{e}}}=0.2419\ldots,\qquad a_0=\frac1{4\sqrt{\pi\mathrm{e}}}=\frac a{2\sqrt2}=0.0855\ldots .
$$

Some results on this page rest on a covering theorem that is stated in ModernMath without proof ({prf:ref}`thm-lattice-covering-energy`).
This is said in each of these results. All other results are proved completely.

(sec-sidon-deficits)=
## Deficits and phase errors

:::{prf:definition} Deficits of a set of integers
:label: def-sidon-deficits

Let $E$ be a nonempty set of integers, considered as characters of $\mathbb{T}$, with the Sidon constant $C(E)$ and the real-part constant
$c(E)$. The *ordinary deficit* and the *real-part deficit* of $E$ are the numbers

$$
\eta(E)=1-\frac1{C(E)}\qquad\text{and}\qquad\xi(E)=1-c(E),
$$

where $1/\infty=0$. Since $-1\le c(E)\le1/C(E)\le1$ by {prf:ref}`prop-sidon-constant-elementary`(1) and the definition of $c(E)$, we have
$0\le\eta(E)\le\xi(E)\le2$ and $\eta(E)\le1$, and $\eta(E)<1$ if and only if $E$ is a Sidon set. If $\varnothing\neq E'\subseteq E$, then
$\eta(E')\le\eta(E)$ and $\xi(E')\le\xi(E)$ by {prf:ref}`prop-sidon-constant-elementary`(2).

Let $F$ be a nonempty finite set of integers, and let $L(F)$ and $L^+(F)$ be its relation lattices. The *ordinary pair* of $F$ and the
*real-part pair* of $F$ are the pairs

$$
\big(L^+(F),\sqrt{\eta(F)/8}\,\big)\qquad\text{and}\qquad\big(L(F),\sqrt{\xi(F)/8}\,\big)
$$

of a subgroup $M$ of $\mathbb{Z}^F$ and a number $\delta\in[0,\frac12]$.
:::

The group $M^\perp$ consists of the points $(nt+v)_{n\in F}$ with $t,v\in\mathbb{T}$ for the ordinary pair, and of the points $(nt)_{n\in
F}$ with $t\in\mathbb{T}$ for the real-part pair ({prf:ref}`prop-character-radius-relations`(2)). The deficit controls how well a point of
$\mathbb{T}^F$ can be approximated by $M^\perp$ in the mean, for every choice of the weights.

:::{prf:lemma} Weighted mean of the squared phase errors
:label: lem-average-phase-error

Let $F$ be a nonempty finite set of integers, and let $(M,\delta)$ be the ordinary pair or the real-part pair of $F$. Let
$y\in\mathbb{T}^F$, and let $(w_n)_{n\in F}$ be a family of real numbers $w_n\geq0$ with $\sum_nw_n=1$. Then there is $\zeta\in M^\perp$
with

$$
\sum_{n\in F}w_n\|y_n-\zeta_n\|^2\le\delta^2 .
$$
:::

:::{prf:proof}
Let $p(t)=\sum_{n\in F}w_ne(-y_n)e(nt)$ for $t\in\mathbb{T}$. The absolute values of the coefficients have the sum $1$. For the ordinary
pair there is $t\in\mathbb{T}$ with $|p(t)|\geq1/C(F)=1-\eta(F)$. We choose $v\in\mathbb{T}$ with $e(v)p(t)=|p(t)|$ and put $\zeta_n=nt+v$.
For the real-part pair there is $t$ with $\operatorname{Re}p(t)\geq c(F)=1-\xi(F)$, and we put $\zeta_n=nt$. In both cases $\zeta\in
M^\perp$ by {prf:ref}`prop-character-radius-relations`(2), and

$$
\sum_{n\in F}w_n\big(1-\operatorname{Re}e(\zeta_n-y_n)\big)\le8\delta^2 .
$$

The function $u\mapsto\sin\pi u$ is concave on $[0,\frac12]$, and so $\sin\pi u\geq2u$ there. Hence $1-\cos2\pi u=2\sin^2\pi u\geq8u^2$ for
$0\le u\le\frac12$, and $1-\operatorname{Re}e(s)=1-\cos(2\pi\|s\|)\geq8\|s\|^2$ for all $s\in\mathbb{T}$. The claim follows.
:::

In the other direction, a good uniform approximation gives a small deficit.

:::{prf:lemma} Deficits from uniform approximation
:label: lem-deficit-from-approximation

Let $F$ be a nonempty finite set of integers. Then

$$
\begin{aligned}
\eta(F)&\le1-\cos\big(2\pi\mu(L^+(F))\big)\le2\pi^2\mu(L^+(F))^2,\\
\xi(F)&\le1-\cos\big(2\pi\mu(L(F))\big)\le2\pi^2\mu(L(F))^2 .
\end{aligned}
$$
:::

:::{prf:proof}
Let $(a_n)_{n\in F}$ be complex numbers with $\sum_n|a_n|=1$, and choose $y\in\mathbb{T}^F$ with $a_n=|a_n|e(-y_n)$ for all $n$. Let
$\mu=\mu(L^+(F))$, which is at most $\frac12$. By {prf:ref}`prop-character-radius-relations`(2) there are $t,v\in\mathbb{T}$ with
$\|y_n-nt-v\|\le\mu$ for all $n\in F$. Since the cosine is decreasing on $[0,\pi]$,

$$
\begin{aligned}
\Big|\sum_{n\in F}a_ne(nt)\Big|&\geq\operatorname{Re}\sum_{n\in F}|a_n|e(nt+v-y_n)\\
&=\sum_{n\in F}|a_n|\cos\big(2\pi\|nt+v-y_n\|\big)\geq\cos2\pi\mu .
\end{aligned}
$$

So $1/C(F)\geq\cos2\pi\mu$. For $L(F)$ the same argument with $v=0$ gives $c(F)\geq\cos(2\pi\mu(L(F)))$. The inequality
$1-\cos\theta\le\frac12\theta^2$ completes the proof.
:::

(sec-sidon-relation-determinants)=
## Determinants of the relation lattices

:::{prf:lemma} Volume and images in a torus
:label: lem-volume-of-torus-image

Let $r\geq1$, let $\lambda_r$ be Lebesgue measure on $\mathbb{R}^r$, let $m$ be the normalised Haar measure of $\mathbb{T}^r$, and let
$q\colon\mathbb{R}^r\to\mathbb{T}^r$ be the canonical map.

1. If $K\subseteq\mathbb{R}^r$ is compact, then $m(q(K))\le\lambda_r(K)$. In particular $\lambda_r(K)\geq1$ if
   $K+\mathbb{Z}^r=\mathbb{R}^r$.
1. If $U$ is a linear subspace of $\mathbb{R}^r$ that is not equal to $\mathbb{R}^r$, then $q(U)$ is a Borel set with $m(q(U))=0$.
:::

:::{prf:proof}
(1) The set $q(K)$ is compact. The points of $[0,1)^r$ whose image belongs to $q(K)$ form the union of the sets $[0,1)^r\cap(K-k)$ with
$k\in\mathbb{Z}^r$. By {prf:ref}`ex-characters-of-tori`(2) and the invariance of Lebesgue measure under translations
({prf:ref}`thm-lebesgue-measure-on-euclidean-space`)

$$
m(q(K))\le\sum_{k\in\mathbb{Z}^r}\lambda_r\big([0,1)^r\cap(K-k)\big)=\sum_{k\in\mathbb{Z}^r}\lambda_r\big(([0,1)^r+k)\cap K\big)=\lambda_r(K) .
$$

If $K+\mathbb{Z}^r=\mathbb{R}^r$, then $q(K)=\mathbb{T}^r$.

(2) The set $U$ is the union of the compact sets $\{x\in U:|x|\le i\}$ with $i\geq1$. These are null sets of $\lambda_r$ by
{prf:ref}`prop-null-sets-in-euclidean-space`(2), and (1) applies to them.
:::

:::{prf:proposition} Sidon constants and determinants of relations
:label: prop-sidon-relation-determinant

Let $a=(2\pi\mathrm{e})^{-1/2}$, let $F$ be a nonempty finite set of integers, and let $(M,\delta)$ be the ordinary pair
$(L^+(F),\sqrt{\eta(F)/8})$ or the real-part pair $(L(F),\sqrt{\xi(F)/8})$ of $F$.

1. If $\delta=0$, then $M=\{0\}$. If $\delta>0$, then every subgroup $G$ of $M$ of rank $r\geq1$ with $s$ active coordinates satisfies

   $$
     \det G\geq\Big(\frac a\delta\Big)^r\Big(\frac rs\Big)^{r/2}.
   $$
1. If $\delta>0$, then $R(M)\geq\sqrt{a/\delta}$.
1. We have $\mu(M)\le\pi\sqrt{\delta/a}$. In terms of the deficits,

   $$
     \mu(L^+(F))\le\pi\Big(\frac{\pi\mathrm{e}}4\,\eta(F)\Big)^{1/4}\qquad\text{and}\qquad
     \mu(L(F))\le\pi\Big(\frac{\pi\mathrm{e}}4\,\xi(F)\Big)^{1/4}.
   $$

Item (3) rests on {prf:ref}`thm-lattice-covering-energy`, which is stated there without proof.
:::

:::{prf:proof}
(1) Let $G$ be a subgroup of $M$ of rank $r\geq1$, let $S=\operatorname{supp}G$ and $s=|S|$, and let $b_1,\dots,b_r$ be a basis of $G$. We
consider the elements of $G$ as vectors of $\mathbb{R}^S$. Let $B\colon\mathbb{R}^S\to\mathbb{R}^r$ be the linear map with $Bx=(\langle
b_i,x\rangle)_{1\le i\le r}$. The rows of its matrix are linearly independent, and so $B$ is surjective
({prf:ref}`prop-rank-and-surjectivity`(2)). Let $D=\{x\in\mathbb{R}^S:|x|\le\sqrt s\,\delta\}$.

We claim that $B(D)+\mathbb{Z}^r=\mathbb{R}^r$. Let $z\in\mathbb{R}^r$, and choose $x'\in\mathbb{R}^S$ with $Bx'=z$. Let $y\in\mathbb{T}^F$
be the point with $y_n=x'_n+\mathbb{Z}$ for $n\in S$ and $y_n=0$ for $n\notin S$. {prf:ref}`lem-average-phase-error` with the weights
$w_n=1/s$ for $n\in S$ and $w_n=0$ for $n\notin S$ gives $\zeta\in M^\perp$ with $\sum_{n\in S}\|y_n-\zeta_n\|^2\le s\delta^2$. For $n\in S$
let $x_n\in[-\frac12,\frac12]$ be a number with $x_n+\mathbb{Z}=y_n-\zeta_n$. Then $|x_n|=\|y_n-\zeta_n\|$, and so $x=(x_n)_{n\in S}$
belongs to $D$. As $b_i\cdot\zeta=0$, we have

$$
\langle b_i,x\rangle+\mathbb{Z}=b_i\cdot y-b_i\cdot\zeta=\langle b_i,x'\rangle+\mathbb{Z}=z_i+\mathbb{Z}\qquad(1\le i\le r),
$$

that is, $z\in Bx+\mathbb{Z}^r$. This proves the claim. So $\lambda_r(B(D))\geq1$ by {prf:ref}`lem-volume-of-torus-image`(1).

If $\delta=0$, then $B(D)=\{0\}$ has the measure $0$, which is impossible. So $M$ has no subgroup of positive rank in this case, and
$M=\{0\}$. Let $\delta>0$. The map $B$ vanishes on the orthogonal complement of $W=\operatorname{span}G$ in $\mathbb{R}^S$, and therefore
$B(D)=B(D\cap W)$. Let $u_1,\dots,u_r$ be an orthonormal basis of $W$. With the coordinates with respect to this basis, $D\cap W$ is the
ball of radius $\sqrt s\,\delta$ in $\mathbb{R}^r$, and $B|_W$ has the matrix $(\langle b_i,u_j\rangle)_{i,j}$, whose determinant has the
absolute value $\det G$ by {eq}`eq-determinant-in-orthonormal-coordinates` in {prf:ref}`def-determinant-of-a-subgroup`. Let $\omega_r$ be
the volume of the unit ball of $\mathbb{R}^r$. By {prf:ref}`thm-linear-images-of-lebesgue-measure`(1), {prf:ref}`cor-volumes-of-balls`(2),
and {prf:ref}`lem-unit-ball-volume-bound`

$$
1\le\lambda_r(B(D))=\det G\cdot(\sqrt s\,\delta)^r\omega_r\le\det G\cdot\Big(\sqrt s\,\delta\sqrt{\frac{2\pi\mathrm{e}}r}\,\Big)^r
=\det G\cdot\Big(\frac\delta a\sqrt{\frac sr}\,\Big)^r .
$$

This is the inequality of (1).

(2) We may suppose that $M\neq\{0\}$. Let $u=R(M)$. By {prf:ref}`lem-minimal-normalised-determinant`(1) there is a minimiser $G\neq\{0\}$
for $u$ with $\det G=u^r$, where $r$ is the rank of $G$. By item (5) of the same lemma the number $s$ of the active coordinates of $G$
satisfies $s\le u^2r$. So (1) gives $u^r\geq(a/\delta)^ru^{-r}$, that is, $u^2\geq a/\delta$.

(3) If $\delta=0$, then $M=\{0\}$ and $\mu(M)=0$. If $\delta>0$, then $\mu(M)\le\pi/R(M)\le\pi\sqrt{\delta/a}$ by
{prf:ref}`thm-character-radius-determinant` and (2). For $\delta=\sqrt{\eta/8}$ we have
$\sqrt{\delta/a}=(\eta/8)^{1/4}(2\pi\mathrm{e})^{1/4}=(\frac{\pi\mathrm{e}}4\eta)^{1/4}$.
:::

:::{prf:corollary} Finite sets with constant one
:label: cor-sets-with-constant-one

Let $F$ be a nonempty finite set of integers, considered as characters of $\mathbb{T}$.

1. We have $C(F)=1$ if and only if $F$ has at most two elements.
1. We have $c(F)=1$ if and only if $F=\{n\}$ with an integer $n\neq0$.
:::

:::{prf:proof}
Let $(M,\delta)$ be the ordinary pair or the real-part pair of $F$. If $\delta=0$, then $M=\{0\}$ by
{prf:ref}`prop-sidon-relation-determinant`(1). If $M=\{0\}$, then $\mu(M)=0$, and $\delta=0$ by {prf:ref}`lem-deficit-from-approximation`.
So $C(F)=1$ if and only if $L^+(F)=\{0\}$, and $c(F)=1$ if and only if $L(F)=\{0\}$. If $F=\{0\}$, then $L^+(F)=\{0\}$ and
$L(F)=\mathbb{Z}$. Otherwise let $k$ be the number of elements of $F$. By {prf:ref}`prop-determinants-of-relation-lattices` the rank of
$L(F)$ is $k-1$, and for $k\geq2$ the rank of $L^+(F)$ is $k-2$. For $k=1$ the group $L^+(F)$ is $\{0\}$ by its definition. The claims
follow.
:::

:::{prf:corollary} Constant near one and interpolation
:label: cor-sidon-constant-near-one-interpolation

Let $E$ be a nonempty set of integers, finite or infinite.

1. Let $C(E)<\infty$, and let $b=\pi\big(\frac{\pi\mathrm{e}}4(1-\frac1{C(E)})\big)^{1/4}$. For every family $(y_n)_{n\in E}$ in
   $\mathbb{T}$ there are $t,v\in\mathbb{T}$ with $\|y_n-nt-v\|\le b$ for all $n\in E$.
1. Let $b'=\pi\big(\frac{\pi\mathrm{e}}4(1-c(E))\big)^{1/4}$. For every family $(y_n)_{n\in E}$ in $\mathbb{T}$ there is $t\in\mathbb{T}$
   with $\|y_n-nt\|\le b'$ for all $n\in E$. In particular there is $t\in\mathbb{T}$ with $\|nt\|\geq\frac12-b'$ for all $n\in E$.
1. Let $C(E)<\infty$ and $2\pi b<1$, with the number $b$ of (1). Then $E$ is an interpolation set. More precisely, for every bounded
   function $\varphi\colon E\to\mathbb{C}$ there is a family $(c_t)_{t\in\mathbb{T}}$ of complex numbers with $\varphi(n)=\sum_tc_te(nt)$
   for all $n\in E$ and

   $$
     \sum_{t\in\mathbb{T}}|c_t|\le\frac1{1-2\pi b}\,\sup_{n\in E}|\varphi(n)| .
   $$

   The condition $2\pi b<1$ holds if and only if $1-\frac1{C(E)}<\frac4{\pi\mathrm{e}(2\pi^2)^4}$, and in particular if
   $C(E)\le1+3\cdot10^{-6}$.

This corollary rests on {prf:ref}`thm-lattice-covering-energy`, which is stated there without proof.
:::

:::{prf:proof}
(1) For a nonempty finite set $F\subseteq E$ let $K_F$ be the set of the pairs $(t,v)\in\mathbb{T}^2$ with $\|y_n-nt-v\|\le b$ for all $n\in
F$. It is closed. Since $\eta(F)\le\eta(E)$, {prf:ref}`prop-sidon-relation-determinant`(3) gives $\mu(L^+(F))\le b$, and so $K_F$ is
nonempty by {prf:ref}`prop-character-radius-relations`(2). As $K_F\cap K_{F'}=K_{F\cup F'}$ and $\mathbb{T}^2$ is compact
({prf:ref}`thm-tychonoff`), the intersection of all sets $K_F$ is nonempty ({prf:ref}`thm-compact-criteria`). A point $(t,v)$ of the
intersection has the required property.

(2) The first claim follows in the same way from the estimate for $\mu(L(F))$, with $v=0$. For $y_n=\frac12+\mathbb{Z}$ we have
$\|nt\|\geq\frac12-\|\frac12-nt\|\geq\frac12-b'$.

(3) Let $\varphi\colon E\to\mathbb{C}$ be a function with $|\varphi|=1$, let $\varphi(n)=e(y_n)$, and let $t,v$ be as in (1). Since
$|1-e(s)|=2\sin(\pi\|s\|)\le2\pi\|s\|$ for $s\in\mathbb{T}$, we have $|\varphi(n)-e(v)e(nt)|\le2\pi b$ for all $n\in E$. So the hypothesis
of {prf:ref}`prop-approximate-interpolation` holds for $q=2\pi b$ and $B=1$, with families that have a single nonzero member $e(v)$. This
gives the interpolation. The condition $2\pi^2\big(\frac{\pi\mathrm{e}}4\eta\big)^{1/4}<1$ is equivalent to
$\eta<\frac4{\pi\mathrm{e}}(2\pi^2)^{-4}=3.085\ldots\cdot10^{-6}$. If $C(E)\le1+3\cdot10^{-6}$, then
$\eta(E)=(C(E)-1)/C(E)\le3\cdot10^{-6}$.
:::

(sec-one-balanced-relation)=
## Sets with one balanced relation

If the balanced relations of a finite set of integers form a group of rank one, then the Sidon constant can be computed. This is the case
for all sets of three integers.

:::{prf:proposition} The Sidon constant of three integers
:label: prop-sidon-constant-three-integers

1. Let $F$ be a finite set of integers such that $L^+(F)=\mathbb{Z}g$ with $g\neq0$, and let $w=|g|_1=\sum_{n\in F}|g_n|$. Then $w$ is even,
   $w\geq4$, and

   $$
     C(F)=\frac1{\cos(\pi/w)} .
   $$
1. Let $n_0<n_1<n_2$ be integers, let $d$ be the greatest common divisor of $n_1-n_0$ and $n_2-n_0$, and let $D=(n_2-n_0)/d$. Then

   $$
     C(\{n_0,n_1,n_2\})=\frac1{\cos(\pi/(2D))} .
   $$
:::

:::{prf:proof}
(1) Since $\sum_ng_n=0$, the positive coordinates of $g$ have the same sum as the absolute values of the negative ones. So $w$ is even. If
$w=2$, then $g=e_n-e_{n'}$ with distinct $n,n'\in F$, and $\sum_mg_mm=n-n'\neq0$, which is impossible. So $w\geq4$. Let
$\tau=\pi/w\le\frac\pi4$. By {prf:ref}`ex-character-radius-examples`(2) we have $\mu(\mathbb{Z}g)=\frac1{2w}$, and
{prf:ref}`lem-deficit-from-approximation` gives $1/C(F)\geq\cos\tau$.

For the other inequality we first show that

$$
\cos\theta\le\cos\tau-(\theta-\tau)\sin\tau\qquad(0\le\theta\le\pi).
$$ (eq-tangent-minorant)

Let $h(\theta)$ be the right side minus the left side. Then $h'(\theta)=\sin\theta-\sin\tau$ is negative for $0\le\theta<\tau$, positive for
$\tau<\theta<\pi-\tau$, and negative for $\pi-\tau<\theta\le\pi$. So the least value of $h$ on $[0,\pi]$ is $h(\tau)=0$ or
$h(\pi)=1+\cos\tau-(\pi-\tau)\sin\tau$. As a function of $\tau$ the number $h(\pi)$ has the derivative $-(\pi-\tau)\cos\tau<0$, and for
$\tau=\frac\pi4$ it is $1+\frac1{\sqrt2}(1-\frac{3\pi}4)>0.04$. So $h(\pi)>0$, and {eq}`eq-tangent-minorant` is proved.

Let $y_n=\frac{\operatorname{sgn}(g_n)}{2w}+\mathbb{Z}$ for $n\in F$. Then $g\cdot y=\frac12+\mathbb{Z}$. Let $a_n=\frac{|g_n|}we(-y_n)$, so
that $\sum_n|a_n|=1$. Let $t\in\mathbb{T}$, and choose $v\in\mathbb{T}$ such that $e(v)\sum_na_ne(nt)$ is real and nonnegative. With
$\theta_n=2\pi\|nt+v-y_n\|\in[0,\pi]$ we have

$$
\Big|\sum_{n\in F}a_ne(nt)\Big|=\sum_{n\in F}\frac{|g_n|}w\cos\theta_n .
$$

Since $g$ is a balanced relation, $\sum_ng_n(nt+v)=0$ in $\mathbb{T}$. Hence $\frac12=\|g\cdot
y\|=\|\sum_ng_n(y_n-nt-v)\|\le\frac1{2\pi}\sum_n|g_n|\theta_n$, that is, $\sum_n\frac{|g_n|}w\theta_n\geq\tau$. By {eq}`eq-tangent-minorant`
the sum of the $\frac{|g_n|}w\cos\theta_n$ is at most $\cos\tau-\big(\sum_n\frac{|g_n|}w\theta_n-\tau\big)\sin\tau\le\cos\tau$. As $t$ was
arbitrary, $1/C(F)\le\cos\tau$.

(2) Let $F=\{n_0,n_1,n_2\}$. By {prf:ref}`prop-determinants-of-relation-lattices`(2) the group $L^+(F)$ has the rank $1$. The vector $g$
with the coordinates

$$
\frac{n_2-n_1}d,\qquad-\frac{n_2-n_0}d,\qquad\frac{n_1-n_0}d
$$

at $n_0$, $n_1$, and $n_2$ is a balanced relation of $F$. It is a multiple of a generator of $L^+(F)$ by an integer that divides its
coordinates. The greatest common divisor of these is $1$, and so $L^+(F)=\mathbb{Z}g$. Moreover $|g|_1=2(n_2-n_0)/d=2D$. The claim follows
from (1).
:::

For instance $C(\{0,1,2\})=\sqrt2$, and $C(\{1,2,3N\})=1/\cos\frac{\pi}{6N-2}$ for $N\geq1$.

(sec-several-rotations-near-one)=
## Several rotations

With one rotation and one phase shift the error in {prf:ref}`cor-sidon-constant-near-one-interpolation`(1) is of the order $\eta^{1/4}$. If
$k$ rotations are allowed, and each frequency may choose one of them, then the error has the order $\eta^{(1-1/k)/2}$, without a phase
shift. For $k=2$ this is again $\eta^{1/4}$, and for larger $k$ the exponent approaches $\frac12$. The choice can be made once for all
targets. It comes from a division of the set of frequencies into classes that carry only relations with large determinants.

:::{prf:lemma} Balanced subgroups of groups of relations
:label: lem-balanced-subgroups-of-relations

Let $F$ be a nonempty finite set of integers, and let $G$ be a subgroup of $L(F)$ of rank $r\geq1$ with $s$ active coordinates. Then there
is a subgroup $H$ of $G\cap L^+(F)$ of rank $r-1$ that is primitive in $G$ and satisfies $\det H\le\sqrt s\,\det G$.
:::

:::{prf:proof}
Let $H_0=\{x\in G:\sum_nx_n=0\}=G\cap L^+(F)$. If $H_0\neq G$, let $H=H_0$. By {prf:ref}`cor-determinant-kernel-functional`(3) the group $H$
is primitive in $G$, its rank is at least $r-1$, and $\det H\le\sqrt s\,\det G$. If $H_0=G$, let $j$ be an active coordinate of $G$, and let
$H=\{x\in G:x_j=0\}$. This is a proper subgroup of $G$, and by {prf:ref}`cor-determinant-kernel-functional`(2) it is primitive in $G$, its
rank is at least $r-1$, and $\det H\le\det G$. In both cases the rank of $H$ is not $r$, because $G$ is the only primitive subgroup of rank
$r$ of $G$ ({prf:ref}`prop-primitive-subgroups`(2)).
:::

:::{prf:lemma} Partition by minimisers
:label: lem-partition-by-minimisers

Let $I$ be a nonempty finite set, let $L$ be a subgroup of $\mathbb{Z}^I$, and let $T$ be a linear map from $\mathbb{R}^I$ to a real inner
product space of finite dimension that is injective on $\operatorname{span}L$. For a subgroup $G$ of $L$ and $J\subseteq I$ let $G[J]=\{x\in
G:x_i=0\text{ for all }i\in I\setminus J\}$. Let $b>0$ be a real number, and let $k\geq2$ be an integer. Suppose that the following
condition holds.

- (a) For every subgroup $G$ of $L$ of a rank $r\geq1$ with $|\operatorname{supp}G|<2r$ and $\det TG<b^r$ there is a partition
  $I=J_1\cup\dots\cup J_k$ into pairwise disjoint sets, which may be empty, such that $G[J_i]=\{0\}$ for $1\le i\le k$.

Then there is a partition $I=J_1\cup\dots\cup J_k$ into pairwise disjoint sets, which may be empty, such that $R(T(L[J_i]))\geq b$ for $1\le
i\le k$.
:::

:::{prf:proof}
The map $T$ is injective on $L$, and $N\mapsto TN$ is a bijection from the subgroups of $L$ to the subgroups of the lattice $TL$ that
preserves the rank ({prf:ref}`prop-determinant-of-a-subgroup`(3)). We prove by induction on the rank of $M$ that for every subgroup $M$ of
$L$ there is a partition $I=J_1\cup\dots\cup J_k$ with $R(T(M[J_i]))\geq b$ for all $i$. If $M=\{0\}$, or more generally if $R(TM)\geq b$,
then every partition has this property, because $T(M[J_i])$ is a subgroup of $TM$ ({prf:ref}`prop-least-normalised-determinant`(1)). Let
$R(TM)<b$, and suppose that the claim holds for all subgroups of $L$ of smaller rank than $M$. By
{prf:ref}`lem-minimal-normalised-determinant`(1), applied to the lattice $TM$ and the number $b$, there is a subgroup $G\neq\{0\}$ of $M$
such that $TG$ is a minimiser and $\det TG<b^r$, where $r$ is the rank of $G$. For every $J\subseteq I$ we have $T(M[J])\cap TG=T(G[J])$,
since $T$ is injective on $L$. So by {prf:ref}`lem-minimal-normalised-determinant`(3) it is enough to find a partition with
$R(T(G[J_i]))\geq b$ for all $i$.

If $|\operatorname{supp}G|<2r$, then (a) gives a partition with $T(G[J_i])=\{0\}$ for all $i$, and $R(\{0\})=\infty$.

Let $|\operatorname{supp}G|\geq2r$. We choose a basis of $G$, and we let $\beta_i\in\mathbb{R}^r$, for $i\in I$, be the column of the $i$th
coordinates of its members. The elements of $\operatorname{span}G$ are the vectors $x=(\langle c,\beta_i\rangle)_{i\in I}$ with
$c\in\mathbb{R}^r$, and $c$ is determined by $x$. In particular the vectors $\beta_i$ span $\mathbb{R}^r$, and $\beta_i\neq0$ if and only if
$i\in\operatorname{supp}G$. We consider the subspaces $W\neq\{0\}$ of $\mathbb{R}^r$ for which there are at least $2\dim W$ indices
$i\in\operatorname{supp}G$ with $\beta_i\in W$. The space $\mathbb{R}^r$ is one of them. Let $W$ be such a subspace of the least dimension
$d$, and let $I_0\subseteq\operatorname{supp}G$ be a set of $2d$ indices with $\beta_i\in W$ for $i\in I_0$.

Let $S$ be a nonempty subset of $I_0$, and let $W'\neq\{0\}$ be the subspace that is spanned by the $\beta_i$ with $i\in S$. If $W'=W$, then
$|S|\le2d=2\dim W'$. If $W'\neq W$, then $\dim W'<d$, and $|S|<2\dim W'$ by the choice of $W$. So $|S|\le2\dim W'$ in both cases. By the
Rado–Horn theorem ({prf:ref}`cor-rado-horn`) for two classes, $I_0$ is the union of disjoint sets $E_1$ and $E_2$ such that $(\beta_i)_{i\in
E_1}$ and $(\beta_i)_{i\in E_2}$ are linearly independent. Both sets have at most $d$ elements, and together they have $2d$ elements. So
both families are bases of $W$.

Let $G'=G[I\setminus I_0]$. This is the group of the elements $x=(\langle c,\beta_i\rangle)_i$ of $G$ for which $c$ is orthogonal to $W$. So
its rank is at most $r-d$, which is smaller than the rank of $M$. By the induction hypothesis there is a partition $I=J_1'\cup\dots\cup
J_k'$ with $R(T(G'[J_i']))\geq b$ for all $i$. Let

$$
J_1=(J_1'\setminus I_0)\cup E_1,\qquad J_2=(J_2'\setminus I_0)\cup E_2,\qquad J_i=J_i'\setminus I_0\quad(3\le i\le k).
$$

Let $x=(\langle c,\beta_j\rangle)_j$ be an element of $G[J_i]$. If $i=1$, then $x$ vanishes on $E_2$, and if $i\geq2$, then $x$ vanishes on
$E_1$. So $c$ is orthogonal to a basis of $W$, and $x$ vanishes on $I_0$. Hence $x\in G'$, and since $J_i\setminus I_0\subseteq J_i'$, we
have $x\in G'[J_i']$. So $G[J_i]\le G'[J_i']$, and $R(T(G[J_i]))\geq b$ by {prf:ref}`prop-least-normalised-determinant`(1).
:::

:::{prf:theorem} Several rotations
:label: thm-several-rotations

Let $a=(2\pi\mathrm{e})^{-1/2}$, let $F$ be a nonempty finite set of nonzero integers, and let $\eta=1-1/C(F)$ and $\xi=1-c(F)$ be its
deficits. For $J\subseteq F$ let $L(F)[J]$ be the group of the relations $b\in L(F)$ with $b_n=0$ for all $n\in F\setminus J$. Let $k\geq2$
be an integer. In the partitions below some classes may be empty.

1. Let $\delta=\sqrt{\eta/8}$. There is a partition $F=J_1\cup\dots\cup J_k$ into pairwise disjoint sets such that for $1\le i\le k$

   $$
     R\big(L(F)[J_i]\big)\geq\frac a{16}\,\delta^{-1+1/k}\quad\text{if }\delta>0,\qquad L(F)[J_i]=\{0\}\quad\text{if }\delta=0 .
   $$
1. For every partition as in (1) and all $y_{n,i}\in\mathbb{T}$, where $n\in F$ and $1\le i\le k$, there are $t_1,\dots,t_k\in\mathbb{T}$
   with

   $$
     \|nt_i-y_{n,i}\|\le\frac{16\pi}a\Big(\frac\eta8\Big)^{\frac12(1-\frac1k)}\qquad(1\le i\le k,\ n\in J_i).
   $$

   In particular there are $t_1,\dots,t_k\in\mathbb{T}$ such that
   $\max_i\|nt_i\|\geq\frac12-\frac{16\pi}a\big(\frac\eta8\big)^{\frac12(1-\frac1k)}$ for every $n\in F$.
1. There is a partition $F=J_1\cup J_2$ into two disjoint sets with $R(L(F)[J_i])\geq2a/\sqrt\xi$ if $\xi>0$, and with $L(F)[J_i]=\{0\}$ if
   $\xi=0$, for $i=1,2$. For every such partition and all $y_{n,i}\in\mathbb{T}$, where $n\in F$ and $i\in\{1,2\}$, there are
   $t_1,t_2\in\mathbb{T}$ with $\|nt_i-y_{n,i}\|\le\frac\pi{2a}\sqrt\xi$ for $i=1,2$ and all $n\in J_i$.
1. Let $E$ be an infinite set of nonzero integers. If $C(E)<\infty$, then there is a partition $E=J_1\cup\dots\cup J_k$ such that the first
   claim in (2) holds with $E$ in place of $F$ and $\eta=1-1/C(E)$. There is also a partition $E=J_1\cup J_2$ such that the second claim in
   (3) holds with $E$ in place of $F$ and $\xi=1-c(E)$.

The partitions do not depend on the points $y_{n,i}$. Item (2), the second claim in (3), and item (4) rest on
{prf:ref}`thm-lattice-covering-energy`, which is stated there without proof.
:::

:::{prf:proof}
(1) Let $L=L(F)$. We first note the following fact.

($*$) Let $G$ be a subgroup of $L$ of rank $r$ with $1\le r\le k-1$. Then there is a partition $F=J_1\cup\dots\cup J_k$ with $G[J_i]=\{0\}$
for all $i$. Indeed, the matrix whose rows form a basis of $G$ has $r$ linearly independent columns. Let $n_1,\dots,n_r\in F$ be their
indices. An element of $G$ that vanishes at $n_1,\dots,n_r$ is $0$. Let $J_i=\{n_i\}$ for $1\le i\le r$, let $J_i=\varnothing$ for $r<i<k$,
and let $J_k$ be the set of the remaining elements of $F$. The elements of $G[J_k]$ vanish at $n_1,\dots,n_r$, so that $G[J_k]=\{0\}$. If
$i\le r$ and $x\in G[J_i]$, then $x=x_{n_i}e_{n_i}$ and $n_ix_{n_i}=0$, and $n_i\neq0$ gives $x=0$.

Let $\delta=0$. Then $L^+(F)=\{0\}$ by {prf:ref}`prop-sidon-relation-determinant`(1). By {prf:ref}`lem-balanced-subgroups-of-relations` the
rank of $L$ is at most $1$. If $L=\{0\}$, then every partition is suitable. If the rank is $1$, then ($*$) applies to $G=L$, because
$k\geq2$.

Let $\delta>0$ and $b=\frac a{16}\delta^{-1+1/k}$. We apply {prf:ref}`lem-partition-by-minimisers` to $I=F$, the group $L$, the identity $T$
of $\mathbb{R}^F$, and $b$, and we have to verify its condition (a). Let $G$ be a subgroup of $L$ of rank $r\geq1$ with
$s=|\operatorname{supp}G|<2r$ and $\det G<b^r$. By ($*$) it is enough to show that $r\le k-1$. Suppose that $r\geq k$. Then $r\geq2$. Let
$H$ be the subgroup of $G\cap L^+(F)$ of rank $r-1$ from {prf:ref}`lem-balanced-subgroups-of-relations`, and let $s'$ be the number of its
active coordinates. Since $s'\le s<2r$, we have $\frac{r-1}{s'}>\frac{r-1}{2r}\geq\frac14$. {prf:ref}`prop-sidon-relation-determinant`(1)
for the ordinary pair gives

$$
\Big(\frac a{2\delta}\Big)^{r-1}\le\det H\le\sqrt s\,\det G<\sqrt{2r}\,b^r .
$$

We insert the value of $b$ and use that $\delta\le\frac12$ and $\frac rk-1\geq0$. This yields

$$
1<\sqrt{2r}\,\Big(\frac a{16}\Big)^r\Big(\frac2a\Big)^{r-1}\delta^{\frac rk-1}\le\sqrt{2r}\,a\,2^{-3r-1}<1,
$$

because $\sqrt{2r}\le2^r$ and $a<1$. This contradiction shows that $r\le k-1$.

(2) If $J_i$ is nonempty, then $L(F)[J_i]$ is the group $L(J_i)$, extended by zero to the other coordinates. So determinants and least
normalised determinants are the same, and {prf:ref}`cor-rotations-from-relation-determinants`(1) for the set $J_i$ gives $t_i$ with
$\|nt_i-y_{n,i}\|\le\pi/R(L(F)[J_i])$ for all $n\in J_i$. This is at most $\frac{16\pi}a\delta^{1-1/k}$. If $J_i$ is empty, let $t_i=0$. The
last claim follows with $y_{n,i}=\frac12+\mathbb{Z}$, since $\|nt_i\|\geq\frac12-\|nt_i-\frac12\|$.

(3) If $\xi=0$, then $L=\{0\}$ by {prf:ref}`prop-sidon-relation-determinant`(1), and every partition is suitable. Let $\xi>0$, let
$\delta'=\sqrt{\xi/8}$, and let $b=\frac a{\sqrt2\,\delta'}=\frac{2a}{\sqrt\xi}$. If $G$ is a subgroup of $L$ of rank $r\geq1$ with
$s=|\operatorname{supp}G|<2r$, then

$$
\det G\geq\Big(\frac a{\delta'}\Big)^r\Big(\frac rs\Big)^{r/2}>\Big(\frac a{\sqrt2\,\delta'}\Big)^r=b^r
$$

by {prf:ref}`prop-sidon-relation-determinant`(1) for the real-part pair. So no group $G$ has the properties in condition (a) of
{prf:ref}`lem-partition-by-minimisers`, and the lemma with $k=2$ and the identity $T$ gives the partition. The second claim follows as in
(2), since $\pi/b=\frac\pi{2a}\sqrt\xi$.

(4) Let $C(E)<\infty$, and let $\varepsilon=\frac{16\pi}a\big(\frac{\eta(E)}8\big)^{\frac12(1-\frac1k)}$. For every nonempty finite set
$F\subseteq E$ we choose a partition as in (1), and we let $f_F\colon F\to\{1,\dots,k\}$ be the function whose value on the $i$th class is
$i$. Let $f_\varnothing$ be the empty function. By Rado's selection principle ({prf:ref}`thm-rado-selection`) there is a function $f\colon
E\to\{1,\dots,k\}$ such that for every finite set $F'\subseteq E$ there is a finite set $F$ with $F'\subseteq F\subseteq E$ and $f=f_F$ on
$F'$. Let $J_i=f^{-1}(i)$. Let $y_{n,i}\in\mathbb{T}$ be given for $n\in E$ and $1\le i\le k$, and let $F'$ be a finite subset of $J_i$.
With $F$ as above, $F'$ is contained in the $i$th class of $F$. By (2) and $\eta(F)\le\eta(E)$ the closed set
$\{t\in\mathbb{T}:\|nt-y_{n,i}\|\le\varepsilon\text{ for all }n\in F'\}$ is nonempty. Finite intersections of such sets are sets of the same
kind. So all these sets, for a given $i$, have a common point $t_i$, because $\mathbb{T}$ is compact ({prf:ref}`thm-compact-criteria`). The
proof for the real-part constant is the same, with (3) in place of (1) and (2).
:::

In terms of the separation radius of {prf:ref}`def-bohr-separation-radius`, the last claim in {prf:ref}`thm-several-rotations`(2) says that
$\rho_k(F)\geq\frac12-\frac{16\pi}a\big(\frac\eta8\big)^{\frac12(1-\frac1k)}$.

The same argument with minimisers applies to arbitrary integral lattices, if a large least normalised determinant can be reached by a linear
map that does not lengthen the standard basis vectors.

:::{prf:proposition} Two classes for an arbitrary integral lattice
:label: prop-two-colour-lattice-estimate

Let $I$ be a nonempty finite set, and let $L$ be a subgroup of $\mathbb{Z}^I$. Let $T$ be a linear map from $\mathbb{R}^I$ to a real inner
product space of finite dimension with $|Te_i|\le1$ for all $i\in I$ that is injective on $\operatorname{span}L$, and let $D>0$ be a number
with $R(TL)\geq D$.

1. Every subgroup $G$ of $L$ of rank $r\geq1$ with $s$ active coordinates satisfies

   $$
     D^r\le\det TG\le\Big(\frac sr\Big)^{r/2}\det G .
   $$
1. There is a partition $I=J_1\cup J_2$ into two disjoint sets, one of which may be empty, such that $R(L[J_i])\geq D/\sqrt2$ for $i=1,2$,
   where $L[J]=\{x\in L:x_j=0\text{ for all }j\in I\setminus J\}$.
:::

:::{prf:proof}
(1) The first inequality holds by the definition of $R(TL)$, because $TG$ is a subgroup of $TL$ of rank $r$
({prf:ref}`prop-determinant-of-a-subgroup`(3)). Let $S=\operatorname{supp}G$, let $u_1,\dots,u_r$ be an orthonormal basis of
$\operatorname{span}G\subseteq\mathbb{R}^S$, and extend it to an orthonormal basis $u_1,\dots,u_s$ of $\mathbb{R}^S$
({prf:ref}`prop-finite-orthonormal-bases`(3)). Let $b_j=\sum_{i=1}^r p_{ij}u_i$ ($1\le j\le r$) be a basis of $G$, let $P=(p_{ij})$, and let $Q=(\langle
Tu_i,Tu_j\rangle)_{1\le i,j\le r}$. Then $\det G=|\det P|$, and the matrix $(\langle Tb_i,Tb_j\rangle)$ is $P^{\mathsf T}QP$
({prf:ref}`prop-gram-matrix`(2)), so that $\det TG=\sqrt{\det Q}\,\det G$. The matrix $Q$ is positive semidefinite
({prf:ref}`thm-characterisations-of-positive-semidefinite-matrices`), and its determinant is positive. By
{prf:ref}`thm-hadamard-determinant-inequality`(1) and by the inequality between the geometric and the arithmetic mean, which is
{prf:ref}`thm-jensen` for the logarithm,

$$
\det Q\le\prod_{j=1}^r|Tu_j|^2\le\Big(\frac1r\sum_{j=1}^r|Tu_j|^2\Big)^r\le\Big(\frac1r\sum_{j=1}^s|Tu_j|^2\Big)^r .
$$

Let $f_1,\dots,f_m$ be an orthonormal basis of the target of $T$. For each $l$ the number $\sum_{j=1}^s\langle Tu_j,f_l\rangle^2$ is the
square of the norm of the linear form $x\mapsto\langle Tx,f_l\rangle$ on $\mathbb{R}^S$, and it does not depend on the orthonormal basis.
Therefore $\sum_{j=1}^s|Tu_j|^2=\sum_{i\in S}|Te_i|^2\le s$. This proves $\det Q\le(s/r)^r$ and the claim.

(2) Let $G$ be a subgroup of $L$ of rank $r\geq1$ with $s=|\operatorname{supp}G|<2r$. By (1), $\det G\geq D^r(r/s)^{r/2}>(D/\sqrt2)^r$. So
condition (a) of {prf:ref}`lem-partition-by-minimisers` holds for the group $L$, the identity of $\mathbb{R}^I$ in place of $T$,
$b=D/\sqrt2$, and $k=2$, because no group $G$ has the properties in it. The lemma gives the partition.
:::

The exponent in {prf:ref}`thm-several-rotations`(2) cannot be improved, for any number $k\geq2$ of rotations, not even for the points
$y_{n,i}=\frac12$. The following sets with $k+1$ elements show this. The proof does not use the covering theorem.

:::{prf:proposition} The exponent for several rotations is optimal
:label: prop-several-rotations-optimal

Let $k\geq2$ be an integer. There are numbers $c_k>0$ and $K_k>0$ with the following property. For every odd integer $N\geq2k$ there is a
set $F_N$ of $k+1$ positive integers with $0<\eta(F_N)\le K_kN^{-2k}$ and

$$
\frac12-\max_{t_1,\dots,t_k\in\mathbb{T}}\,\min_{n\in F_N}\,\max_{1\le i\le k}\|nt_i\|\geq c_k\,\eta(F_N)^{\frac12(1-\frac1k)} .
$$

In particular $\eta(F_N)\to0$ for $N\to\infty$, and there are no numbers $K$ and $\theta>\frac12(1-\frac1k)$, depending only on $k$, such
that every finite nonempty set $F$ of nonzero integers satisfies

$$
\max_{t_1,\dots,t_k\in\mathbb{T}}\,\min_{n\in F}\,\max_{1\le i\le k}\|nt_i\|\geq\frac12-K\,\eta(F)^\theta .
$$
:::

:::{prf:proof}
*The sets.* For $0\le i\le k$ let $p_i=2^i(N+2i)^{k-1}$, let $P=p_0p_1\cdots p_k$, let $n_i=P/p_i$, and let $F_N=\{n_0,\dots,n_k\}$. Since
$N+2i$ is odd, the exponent of $2$ in $p_i$ is $i$. So $p_0,\dots,p_k$ are distinct, and $n_0,\dots,n_k$ are distinct positive integers. As
$k+1\geq3$, we have $\eta(F_N)>0$ by {prf:ref}`cor-sets-with-constant-one`(1).

*The rotations.* Let $0\le i<j\le k$ and $g=\gcd(p_i,p_j)$, and let $\alpha=p_i/g$ and $\beta=p_j/g$. The exponent of $2$ in $g$ is $i$. So
$\alpha$ is odd, $\beta$ is even, and $\alpha n_i=\beta n_j$. For $t\in\mathbb{T}$ we obtain in $\mathbb{T}$

$$
\alpha\big(\tfrac12-n_it\big)-\beta\big(\tfrac12-n_jt\big)=\frac{\alpha-\beta}2=\frac12,
$$

and therefore $\frac12\le(\alpha+\beta)\max\big(\|\frac12-n_it\|,\|\frac12-n_jt\|\big)$. As $N\geq2k$, every $p_l$ is at most
$2^k(2N)^{k-1}=2^{2k-1}N^{k-1}$, so that $\alpha+\beta\le2^{2k}N^{k-1}$. Since $\|\frac12-s\|=\frac12-\|s\|$ for $s\in\mathbb{T}$, we
conclude that

$$
\min\big(\|n_it\|,\|n_jt\|\big)\le\tfrac12-2^{-2k-1}N^{1-k}\qquad(t\in\mathbb{T},\ i\neq j).
$$ (eq-one-rotation-fails-on-pairs)

Let $t_1,\dots,t_k\in\mathbb{T}$. For every $n\in F_N$ choose an index $l(n)$ for which $\|nt_{l(n)}\|$ is largest. Since $F_N$ has $k+1$
elements, two of them have the same index, and {eq}`eq-one-rotation-fails-on-pairs` shows that $\min_{n\in
F_N}\max_i\|nt_i\|\le\frac12-2^{-2k-1}N^{1-k}$.

*The balanced relations.* Let $b\in L^+(F_N)$ be nonzero, and write $b_i$ for the coordinate at $n_i$. The equations $\sum_ib_in_i=0$ and
$\sum_ib_i=0$ hold, and division of the first one by $P$ gives $\sum_ib_i/p_i=0$. For $j\neq i$ the number $n_j$ is divisible by $p_i$, and
so $p_i$ divides $b_in_i$. Hence $p_i/\gcd(p_i,n_i)$ divides $b_i$ ({prf:ref}`prop-coprime-divisibility`). The number $\gcd(p_i,n_i)$
divides the product of the $k$ numbers $\gcd(p_i,p_j)$ with $j\neq i$. The odd part of $\gcd(p_i,p_j)$ is $\gcd(N+2i,N+2j)^{k-1}$, and
$\gcd(N+2i,N+2j)$ is odd and divides $2(i-j)$, so that it is at most $k$. The exponent of $2$ in $\gcd(p_i,p_j)$ is at most $k$. So
$\gcd(p_i,n_i)\le B_k$, where $B_k=(2^kk^{k-1})^k$. Let $C_k$ be the least common multiple of $1,2,\dots,B_k$. The numbers $c_i=C_kb_i/p_i$
are integers, and

$$
\sum_{i=0}^kc_i=0,\qquad\sum_{i=0}^k2^i(N+2i)^{k-1}c_i=0 .
$$ (eq-two-equations-for-optimal-sets)

Let $m=\max_i|c_i|$ and $A_k=2^{2k-1}(k+1)(2k)^{k-1}$. We claim that $m\geq N/A_k$. Consider the polynomial

$$
Q(X)=\sum_{i=0}^k2^ic_i(X+2i)^{k-1}=\sum_{l=0}^{k-1}q_lX^l,\qquad q_l=\binom{k-1}l\sum_{i=0}^k2^ic_i(2i)^{k-1-l},
$$

where $0^0=1$. Its coefficients are integers with $|q_l|\le2^{k-1}(k+1)2^k(2k)^{k-1}m=A_km$. Suppose that $m<N/A_k$. Then $|q_l|<N$ for all
$l$. The second equation in {eq}`eq-two-equations-for-optimal-sets` says that $Q(N)=0$. So $N$ divides $q_0$, and $q_0=0$. Then $N$ divides
$q_1$, and so on, and all coefficients of $Q$ vanish. With $d_i=2^ic_i$ this says that $\sum_id_ii^l=0$ for $0\le l\le k-1$. The $k$ vectors
$(i^l)_{0\le i\le k}$ with $0\le l\le k-1$ are linearly independent, because a polynomial of degree less than $k$ with $k+1$ zeros is $0$.
So the vectors $d\in\mathbb{R}^{k+1}$ that are orthogonal to all of them form a line. For a function $f$ on $\mathbb{Z}$ let $(\Delta
f)(x)=f(x+1)-f(x)$. Then $(\Delta^kf)(0)=\sum_{i=0}^k(-1)^{k-i}\binom kif(i)$. If $f$ is a polynomial of degree less than $k$, then
$\Delta^kf=0$. So the line is spanned by the vector $\big((-1)^{k-i}\binom ki\big)_i$, and $d_i=\gamma(-1)^{k-i}\binom ki$ with a real
number $\gamma$. For $f(x)=2^{-x}$ we have $\Delta f=-\frac12f$, and therefore the first equation in {eq}`eq-two-equations-for-optimal-sets`
becomes

$$
0=\sum_{i=0}^k2^{-i}d_i=\gamma\,(\Delta^kf)(0)=\gamma\big(-\tfrac12\big)^k .
$$

So $\gamma=0$, and $c_i=0$ and $b_i=0$ for all $i$, a contradiction. This proves the claim.

Let $i$ be an index with $|c_i|=m$. Then $|b|\geq|b_i|=p_im/C_k\geq N^{k-1}\cdot N/(A_kC_k)$. So every nonzero element of $L^+(F_N)$ has a
norm of at least $\kappa_kN^k$, where $\kappa_k=1/(A_kC_k)$. The rank of $L^+(F_N)$ is $k-1\geq1$
({prf:ref}`prop-determinants-of-relation-lattices`(2)). {prf:ref}`thm-character-radius-shortest-vector` gives $\mu(L^+(F_N))\le36\sqrt
k\,\kappa_k^{-1}N^{-k}$, and by {prf:ref}`lem-deficit-from-approximation`

$$
\eta(F_N)\le2\pi^2\mu(L^+(F_N))^2\le K_kN^{-2k},\qquad K_k=2\cdot36^2\pi^2k\,\kappa_k^{-2}.
$$

So $N^{1-k}=(N^{-2k})^{\frac12(1-\frac1k)}\geq(\eta(F_N)/K_k)^{\frac12(1-\frac1k)}$, and the displayed inequality for $F_N$ holds with
$c_k=2^{-2k-1}K_k^{-\frac12(1-\frac1k)}$.

*The exponent.* If there were such numbers $K$ and $\theta$, then $c_k\eta(F_N)^{\frac12(1-\frac1k)}\le K\eta(F_N)^\theta$ would hold for
all odd $N\geq2k$. This is false for large $N$, because $\eta(F_N)>0$ tends to $0$.
:::

(sec-one-rotation-near-one)=
## One rotation

For a single rotation without a phase shift the ordinary deficit does not give an approximation of arbitrary phases. The set $\{1,2\}$ has
the Sidon constant $1$, but $t$ and $2t$ cannot both be close to $\frac12$. The theorem of this subsection says that this is the worst case:
up to an error of the order $\sqrt\eta$ there is always a rotation that keeps all elements of the set at a distance of $\frac13$ from zero.
To obtain the error $\sqrt\eta$ in place of $\eta^{1/4}$, one replaces the Euclidean metric by a metric that is adapted to the set.

:::{prf:lemma} A metric for the relation lattices
:label: lem-relation-lattice-metric

Let $a_0=\frac1{4\sqrt{\pi\mathrm{e}}}$, let $F$ be a nonempty finite set of integers, and let $(M,\delta)$ be the ordinary pair
$(L^+(F),\sqrt{\eta(F)/8})$ or the real-part pair $(L(F),\sqrt{\xi(F)/8})$ of $F$. There is a symmetric positive semidefinite linear map
$T\colon\mathbb{R}^F\to\mathbb{R}^F$ that is injective on $\operatorname{span}M$ and satisfies

$$
|Te_n|\le\delta\quad(n\in F)\qquad\text{and}\qquad R(TM)\geq a_0 .
$$

If $\delta>0$, then $T'=\delta^{-1}T$ satisfies $|T'e_n|\le1$ for $n\in F$ and $R(T'M)\geq a_0/\delta$, which is $a/\sqrt{\eta(F)}$ for the
ordinary pair and $a/\sqrt{\xi(F)}$ for the real-part pair, with $a=(2\pi\mathrm{e})^{-1/2}$.
:::

:::{prf:proof}
If $M=\{0\}$, then $T=0$ has the properties. Let $M\neq\{0\}$. Then $\delta>0$ by {prf:ref}`prop-sidon-relation-determinant`(1). Let $m$ be
the normalised Haar measure of $\mathbb{T}^F$.

*Step 1: correction functions.* A *correction function* is a Borel function $f\colon\mathbb{T}^F\to[-\frac12,\frac12]^F$ with $y-q(f(y))\in
M^\perp$ for every $y\in\mathbb{T}^F$. For such a function let $S(f)=\int f(y)f(y)^{\mathsf T}\,dm(y)$, a symmetric matrix with entries in
$[-\frac14,\frac14]$. We claim that for all real numbers $w_n\geq0$ with $\sum_nw_n=1$ and every integer $N\geq1$ there is a correction
function $f$ with

$$
\sum_{n\in F}w_nS(f)_{nn}\le\delta^2+\frac2N .
$$ (eq-correction-with-small-weighted-error)

For $g\in\{0,1,\dots,N-1\}^F$ let $y^g=q(\frac1Ng)$. By {prf:ref}`lem-average-phase-error` there is $\zeta^g\in M^\perp$ with
$\sum_nw_n\|y^g_n-\zeta^g_n\|^2\le\delta^2$. The sets $q(\frac1Ng+[0,\frac1N)^F)$ form a partition of $\mathbb{T}^F$ into Borel sets. For
$y$ in the set with the index $g$ let $f(y)_n$ be the number in $[-\frac12,\frac12)$ with $f(y)_n+\mathbb{Z}=y_n-\zeta^g_n$. Then $f$ is a
correction function. Moreover $|f(y)_n|=\|y_n-\zeta_n^g\|\le\|y^g_n-\zeta^g_n\|+\frac1N$, and hence

$$
\sum_nw_nf(y)_n^2\le\sum_nw_n\Big(\|y^g_n-\zeta^g_n\|^2+\frac2N\cdot\frac12+\frac1{N^2}\Big)\le\delta^2+\frac2N .
$$

Integration over $y$ gives {eq}`eq-correction-with-small-weighted-error`.

*Step 2: determinants.* Let $\mathcal{S}$ be the convex hull of the matrices $S(f)$, where $f$ runs through the correction functions. Let
$B$ be a matrix whose rows $b_1,\dots,b_j$ form a basis of a subgroup $G\neq\{0\}$ of $M$. We claim that

$$
\det(BSB^{\mathsf T})\geq a_0^{2j}\qquad(S\in\mathcal{S}).
$$ (eq-determinant-of-second-moments)

Let $S=\sum_l\theta_lS(f_l)$ be a finite sum with $\theta_l>0$, $\sum_l\theta_l=1$, and correction functions $f_l$
({prf:ref}`thm-convex-hull-combinations`). Let $W_l(y)=Bf_l(y)\in\mathbb{R}^j$, and let $\psi\colon\mathbb{T}^F\to\mathbb{T}^j$ be the
homomorphism $\psi(y)=(b_i\cdot y)_{1\le i\le j}$. It is continuous, and it is surjective, because $B$ maps $\mathbb{R}^F$ onto
$\mathbb{R}^j$. So the image of $m$ under $\psi$ is the normalised Haar measure $m_j$ of $\mathbb{T}^j$
({prf:ref}`prop-haar-measure-compact-abelian`(3)). Since $y-q(f_l(y))\in M^\perp$, we have $\psi(y)=q_j(W_l(y))$, where
$q_j\colon\mathbb{R}^j\to\mathbb{T}^j$ is the canonical map. Let

$$
U=BSB^{\mathsf T}=\sum_l\theta_l\int W_l(y)W_l(y)^{\mathsf T}\,dm(y).
$$

This matrix is positive semidefinite. Suppose that $z^{\mathsf T}Uz=0$ for some $z\neq0$ in $\mathbb{R}^j$. Then $\int\langle
z,W_l\rangle^2\,dm=0$ for each $l$, so that $W_l(y)\in z^\perp$ for almost all $y$, and the Borel set $q_j(z^\perp)$ has the measure $1$,
against {prf:ref}`lem-volume-of-torus-image`(2). So $U$ is positive definite. Let $U^{-1/2}$ be the inverse of its square root
({prf:ref}`thm-square-root-of-a-positive-semidefinite-matrix`). Then

$$
\sum_l\theta_l\int|U^{-1/2}W_l(y)|^2\,dm(y)=\operatorname{tr}\big(U^{-1/2}UU^{-1/2}\big)=j .
$$

So there is an index $l$ with $\int|U^{-1/2}W_l|^2\,dm\le j$. By Markov's inequality ({prf:ref}`prop-markov-inequality`) the set of the
points $y$ with $|U^{-1/2}W_l(y)|^2\geq2j$ has a measure of at most $\frac12$. Let $K$ be the compact set of the $x\in\mathbb{R}^j$ with
$|U^{-1/2}x|\le\sqrt{2j}$. Then $W_l(y)\in K$, and so $\psi(y)\in q_j(K)$, on a set of measure at least $\frac12$. Hence
$m_j(q_j(K))\geq\frac12$. The set $K$ is the image of the ball of radius $\sqrt{2j}$ under $U^{1/2}$. By
{prf:ref}`lem-volume-of-torus-image`(1), {prf:ref}`thm-linear-images-of-lebesgue-measure`, {prf:ref}`cor-volumes-of-balls`(2), and
{prf:ref}`lem-unit-ball-volume-bound`

$$
\frac12\le\lambda_j(K)=\sqrt{\det U}\,(2j)^{j/2}\omega_j\le\sqrt{\det U}\,(2j)^{j/2}\Big(\frac{2\pi\mathrm{e}}j\Big)^{j/2}=\sqrt{\det U}\,(4\pi\mathrm{e})^{j/2}.
$$

As $\frac12\geq2^{-j}$, we obtain $\sqrt{\det U}\geq\big(\frac1{2\sqrt{4\pi\mathrm{e}}}\big)^j=a_0^j$, which is
{eq}`eq-determinant-of-second-moments`.

*Step 3: the choice of $T$.* Let $\mathcal{K}$ be the closure of $\mathcal{S}$ in the space of symmetric matrices. It is convex, closed, and
bounded, and so it is compact ({prf:ref}`thm-heine-borel`). Its elements are positive semidefinite, and they satisfy
{eq}`eq-determinant-of-second-moments` for all $B$ as above, because both properties are preserved by limits. Let $X$ be the compact convex
set of the families $w=(w_n)_{n\in F}$ with $w_n\geq0$ and $\sum_nw_n=1$. By {eq}`eq-correction-with-small-weighted-error` the minimum of
$\sum_nw_nS_{nn}$ over $S\in\mathcal{K}$ is at most $\delta^2$ for every $w\in X$. The minimax theorem ({prf:ref}`thm-minimax`) for the
bilinear function $(w,S)\mapsto\sum_nw_nS_{nn}$ on $X\times\mathcal{K}$ gives

$$
\min_{S\in\mathcal{K}}\max_{w\in X}\sum_{n\in F}w_nS_{nn}=\max_{w\in X}\min_{S\in\mathcal{K}}\sum_{n\in F}w_nS_{nn}\le\delta^2 .
$$

So there is $S\in\mathcal{K}$ with $S_{nn}\le\delta^2$ for all $n\in F$. Let $T$ be its square root. Then $|Te_n|^2=\langle
T^2e_n,e_n\rangle=S_{nn}\le\delta^2$. Let $G\neq\{0\}$ be a subgroup of $M$ with a basis $b_1,\dots,b_j$, and let $B$ be the matrix with
these rows. The matrix with the entries $\langle Tb_i,Tb_l\rangle$ is $BSB^{\mathsf T}$. For $G=M$ it is invertible by
{eq}`eq-determinant-of-second-moments`. So $Tb_1,\dots,Tb_j$ are linearly independent, and $T$ is injective on $\operatorname{span}M$. For
every $G$ we obtain $\det TG=\sqrt{\det(BSB^{\mathsf T})}\geq a_0^j$. Hence $R(TM)\geq a_0$.

The last claim follows from {prf:ref}`prop-least-normalised-determinant`(1), since $a_0/\sqrt{\eta/8}=\frac
a{2\sqrt2}\cdot\frac{2\sqrt2}{\sqrt\eta}=a/\sqrt\eta$ for $\eta>0$.
:::

:::{prf:lemma} Small errors at marked frequencies
:label: lem-marked-frequencies

Let $a=(2\pi\mathrm{e})^{-1/2}$ and $a_0=\frac1{4\sqrt{\pi\mathrm{e}}}$. Let $s\geq1$ be an integer, let $0<\varepsilon\le1$, and let

$$
\eta_0(s,\varepsilon)=8\,a^{4s+2}\Big(\frac\varepsilon{2\pi}\Big)^{4s+4},\qquad K_s=\frac\pi{\sqrt8}\Big(1+\frac{\sqrt{2s}}{a_0}\Big).
$$

Let $F$ be a nonempty finite set of integers with $\eta=1-1/C(F)<\eta_0(s,\varepsilon)$. For every $y\in\mathbb{T}^F$ and every set
$S\subseteq F$ with at most $s$ elements there are $t,v\in\mathbb{T}$ with

$$
\|y_n-nt-v\|\le K_s\sqrt\eta\quad(n\in S)\qquad\text{and}\qquad\|y_n-nt-v\|\le\varepsilon\quad(n\in F\setminus S).
$$

This lemma rests on {prf:ref}`thm-lattice-covering-energy`, which is stated there without proof.
:::

:::{prf:proof}
Let $M=L^+(F)$, $\delta=\sqrt{\eta/8}$, and $\nu=\frac\varepsilon{2\pi}<1$. The hypothesis says that

$$
\delta<\nu^{2s+2}a^{2s+1}.
$$ (eq-delta-small-for-marks)

In particular $\delta<\nu^2a<\nu$, because $\nu<1$ and $a<1$. If $\eta=0$, then $M=\{0\}$ by {prf:ref}`prop-sidon-relation-determinant`(1),
so that $M^\perp=\mathbb{T}^F$, and by {prf:ref}`prop-character-radius-relations`(2) there are $t,v$ with $y_n=nt+v$ for all $n$. Let
$\eta>0$. Let $\chi$ be the character $b\mapsto b\cdot y$ of $M$.

*Step 1: a subgroup of small rank.* Let $U$ be the linear map of $\mathbb{R}^F$ with $Ue_n=\delta e_n$ for $n\in S$ and $Ue_n=\nu e_n$ for
$n\in F\setminus S$. Let $N$ be a subgroup of $M$ of rank $j\geq1$. By {prf:ref}`prop-sidon-relation-determinant`(2) we have $\det
N\geq(a/\delta)^{j/2}$. Since $\delta<\nu$, the product of $j$ distinct diagonal entries of $U$ is at least $\nu^j(\delta/\nu)^s$. So
{prf:ref}`prop-determinant-of-a-subgroup`(5) gives

$$
\det UN\geq\Big(\nu\sqrt{\frac a\delta}\,\Big)^j\Big(\frac\delta\nu\Big)^s .
$$

Since $\delta<\nu^2a$, we have $\nu\sqrt{a/\delta}>1$. For $j\geq2s+1$ the right side is therefore at least
$\nu^{2s+1}(a/\delta)^{s+\frac12}(\delta/\nu)^s=\nu^{s+1}a^{s+\frac12}\delta^{-\frac12}$, which is greater than $1$ by
{eq}`eq-delta-small-for-marks`. By {prf:ref}`lem-minimal-normalised-determinant`(1) there is a minimiser of $UM$ for the number $1$. It has
the form $UH$ with a subgroup $H$ of $M$, and $\det UH\le\det\{0\}=1$. So the rank $j$ of $H$ is at most $2s$.

*Step 2: the character on $H$.* We show that there is $x_1\in\mathbb{R}^F$ with

$$
\langle b,x_1\rangle+\mathbb{Z}=\chi(b)\quad(b\in H)\qquad\text{and}\qquad|x_1|_\infty\le\frac{\pi\sqrt{2s}}{a_0}\,\delta .
$$

If $H=\{0\}$, let $x_1=0$. Otherwise let $T$ be the map of {prf:ref}`lem-relation-lattice-metric` for the ordinary pair $(M,\delta)$. The
lattice $TH$ has the rank $j$, and $R(TH)\geq R(TM)\geq a_0$. We identify $\operatorname{span}TH$ with $\mathbb{R}^j$ by an orthonormal
basis. Since $T$ is injective on $\operatorname{span}M$, there is a character of $TH$ with $Tb\mapsto\chi(b)$ for $b\in H$. By
{prf:ref}`thm-character-radius-determinant` it is represented by a vector $x'\in\operatorname{span}TH$ whose coordinates with respect to the
orthonormal basis have an absolute value of at most $\pi/a_0$. So $|x'|\le\pi\sqrt j/a_0\le\pi\sqrt{2s}/a_0$. Let $x_1=Tx'$. As $T$ is
symmetric, $\langle b,x_1\rangle=\langle Tb,x'\rangle$ for all $b$, and therefore $\langle b,x_1\rangle+\mathbb{Z}=\chi(b)$ for $b\in H$.
Moreover $|(x_1)_n|=|\langle Te_n,x'\rangle|\le\delta|x'|$ for $n\in F$.

*Step 3: the rest of the character.* The character $\chi'\colon b\mapsto\chi(b)-(\langle b,x_1\rangle+\mathbb{Z})$ of $M$ vanishes on $H$.
Let $P$ be the orthogonal projection of $\mathbb{R}^F$ onto $(\operatorname{span}UH)^\perp$. By
{prf:ref}`lem-minimal-normalised-determinant`(2) the group $UH$ is primitive in $UM$, and $PUM$ is a lattice with $R(PUM)\geq1$. If $b\in M$
and $PUb=0$, then $Ub\in UM\cap\operatorname{span}UH=UH$ ({prf:ref}`prop-primitive-subgroups`(1)), and so $b\in H$, because $U$ is
injective. Therefore $PUb\mapsto\chi'(b)$ is a well-defined character of $PUM$. By {prf:ref}`thm-character-radius-determinant` it is
represented by a vector $z\in\operatorname{span}PUM$ with $|z|_\infty\le\pi$. Let $x_2=Uz$. Since $Pz=z$, we have $\langle
b,x_2\rangle=\langle Ub,z\rangle=\langle PUb,z\rangle$, and so $\langle b,x_2\rangle+\mathbb{Z}=\chi'(b)$ for all $b\in M$. Moreover
$|(x_2)_n|\le\pi\delta$ for $n\in S$, and $|(x_2)_n|\le\pi\nu=\frac\varepsilon2$ for $n\in F\setminus S$.

*Step 4: conclusion.* The vector $x=x_1+x_2$ represents $\chi$. By {prf:ref}`prop-character-radius-relations`(1) the point $y-q(x)$ belongs
to $M^\perp$, and by item (2) of that proposition there are $t,v\in\mathbb{T}$ with $y_n-x_n=nt+v$ in $\mathbb{T}$ for all $n\in F$. Hence
$\|y_n-nt-v\|\le|x_n|$. For $n\in S$ this is at most $\pi\delta(1+\sqrt{2s}/a_0)=K_s\sqrt\eta$. For $n\in F\setminus S$ it is at most
$\pi\delta\sqrt{2s}/a_0+\frac\varepsilon2$. Since $a_0/\sqrt{2s}=\frac a{4\sqrt s}$, the first summand is at most $\frac\varepsilon2=\pi\nu$
if and only if $\delta\le\frac{\nu a}{4\sqrt s}$. This holds by {eq}`eq-delta-small-for-marks`, because $\nu<\frac16$ and $a<\frac14$, so
that $\nu^{2s+1}a^{2s}<4^{-2s}\le\frac1{4\sqrt s}$.
:::

:::{prf:theorem} One rotation and the Sidon constant
:label: thm-one-rotation-separation

There is an absolute constant $K$ with the following property. Let $E$ be a nonempty set of nonzero integers, finite or infinite, with
$C(E)<\infty$, and let $\eta=1-1/C(E)$. Then there is $t\in\mathbb{T}$ with

$$
\|nt\|\geq\frac13-K\sqrt\eta\qquad\text{for all }n\in E .
$$

This theorem rests on {prf:ref}`thm-lattice-covering-energy`, which is stated there without proof.
:::

:::{prf:proof}
Let $\eta_1=\min\big(\eta_0(3,\frac1{36}),\,2a^2\cdot10^{-24}\big)$ and $K=\max\big(6K_3,\frac1{3\sqrt{\eta_1}}\big)$, with the numbers
$\eta_0$ and $K_3$ of {prf:ref}`lem-marked-frequencies`.

*Reductions.* Let the theorem hold for finite sets with this constant $K$, and let $E$ be infinite. For every nonempty finite set
$F\subseteq E$ we have $\eta(F)\le\eta(E)$. So the closed set of the $t\in\mathbb{T}$ with $\|nt\|\geq\frac13-K\sqrt{\eta(E)}$ for all $n\in
F$ is nonempty. As $\mathbb{T}$ is compact, these sets have a common point ({prf:ref}`thm-compact-criteria`). So let $F=E$ be finite. If
$\eta\geq\eta_1$, then $\frac13-K\sqrt\eta\le0$, and there is nothing to prove. Let $\eta<\eta_1$.

*A minimiser of rank at most one.* Let $L=L(F)$. By {prf:ref}`lem-minimal-normalised-determinant`(1) there is a minimiser $G$ of $L$ for the
number $100$. Let $r$ be its rank and $S=\operatorname{supp}G$. Then $\det G\le100^r$, because $\{0\}$ is a competitor, and $|S|\le10^4r$ by
item (5) of the same lemma. We show that $r\le1$. Suppose that $r\geq2$. {prf:ref}`lem-balanced-subgroups-of-relations` gives a subgroup $H$
of $L^+(F)$ of rank $r-1\geq1$ with $\det H\le\sqrt{|S|}\det G\le\sqrt r\cdot100^{r+1}$. By {prf:ref}`prop-sidon-relation-determinant` the
number $\delta=\sqrt{\eta/8}$ is positive, and $\det H\geq R(L^+(F))^{r-1}\geq(a/\delta)^{(r-1)/2}$. Since $r\le2^{r-1}$ and $r+1\le3(r-1)$,
this yields

$$
\sqrt{\frac a\delta}\le\big(\sqrt r\cdot100^{r+1}\big)^{\frac1{r-1}}\le\sqrt2\cdot100^3 .
$$

But $\eta<2a^2\cdot10^{-24}$ says that $\delta<\frac a2\cdot10^{-12}$, that is, $\sqrt{a/\delta}>\sqrt2\cdot10^6$. This contradiction proves
that $r\le1$.

*Characters that vanish on $G$.* Let $\chi$ be a character of $L$ with $\chi(G)=\{0\}$. We claim that $\chi$ is represented by a vector
$z\in\mathbb{R}^F$ with $|z|_\infty\le\frac\pi{100}$. Let $P$ be the orthogonal projection onto $(\operatorname{span}G)^\perp$. By
{prf:ref}`lem-minimal-normalised-determinant`(2) the group $G$ is primitive in $L$, and $PL$ is a lattice with $R(PL)\geq100$. If $Pb=0$ for
some $b\in L$, then $b\in L\cap\operatorname{span}G=G$ ({prf:ref}`prop-primitive-subgroups`(1)). So $Pb\mapsto\chi(b)$ is a well-defined
character of $PL$, and by {prf:ref}`thm-character-radius-determinant` it is represented by a vector $z\in\operatorname{span}PL$ with
$|z|_\infty\le\frac\pi{100}$. Since $\langle b,z\rangle=\langle Pb,z\rangle$ for $b\in L$, the vector $z$ represents $\chi$.

*The general case.* Let $h=(\frac12+\mathbb{Z})_{n\in F}$, and let $\chi$ be the character $b\mapsto b\cdot h$ of $L$. If a vector
$x\in\mathbb{R}^F$ represents $\chi$, then $h-q(x)\in L^\perp$ by {prf:ref}`prop-character-radius-relations`(1), and so there is
$t\in\mathbb{T}$ with $\frac12-x_n=nt$ in $\mathbb{T}$ for all $n\in F$. Hence $\|nt\|\geq\frac12-|x|_\infty$. If $r=0$, then $\chi$
vanishes on $G$, and we obtain $t$ with $\|nt\|\geq\frac12-\frac\pi{100}>\frac13$ for all $n$.

Let $r=1$, let $G=\mathbb{Z}g$, and let $w=|g|_1$. If $w=1$, then $g=\pm e_n$ with $n\in F$, and $n=0$, against the hypothesis. So $w\geq2$.
Since $\sum_ng_n$ and $w$ have the same parity, $\chi(g)=\frac12\sum_ng_n+\mathbb{Z}=\frac w2+\mathbb{Z}$. If $w$ is even, then $\chi$
vanishes on $G$, and we obtain $\|nt\|\geq\frac12-\frac\pi{100}>\frac13$ as before. Let $w\geq5$ be odd. The vector $x_1$ with the
coordinates $\frac{\operatorname{sgn}(g_n)}{2w}$ satisfies $\langle g,x_1\rangle=\frac12$, so that the character $b\mapsto\chi(b)-(\langle
b,x_1\rangle+\mathbb{Z})$ vanishes on $G$. If $z$ represents it with $|z|_\infty\le\frac\pi{100}$, then $x_1+z$ represents $\chi$, and
$|x_1+z|_\infty\le\frac1{10}+\frac\pi{100}<\frac16$. So there is $t$ with $\|nt\|>\frac12-\frac16=\frac13$ for all $n\in F$.

*A relation of weight three.* There remains the case $w=3$. Then $S$ has at most three elements, and $\sigma=\sum_ng_n$ is odd with
$|\sigma|\le3$. We replace $g$ by $-g$ if necessary and suppose that $\sigma\in\{1,3\}$. Let $z\in\mathbb{R}^F$ be the vector with the
coordinates $z_n=\frac12-\frac16\operatorname{sgn}(g_n)$, where $\operatorname{sgn}(0)=0$. Then

$$
m=\langle g,z\rangle=\frac\sigma2-\frac w6=\frac{\sigma-1}2
$$

is an integer. The group $L$ is primitive in $\mathbb{Z}^F$ by {prf:ref}`prop-determinants-of-relation-lattices`(1), because $F$ has a
nonzero element. As $G$ is primitive in $L$, it is primitive in $\mathbb{Z}^F$, and by {prf:ref}`prop-primitive-subgroups`(1) the element
$g$ belongs to a basis of $\mathbb{Z}^F$. The homomorphism $\mathbb{Z}^F\to\mathbb{Z}$ that maps $g$ to $1$ and the other members of the
basis to $0$ has the form $x\mapsto\langle x,h'\rangle$ with $h'\in\mathbb{Z}^F$. Let $y=q\big(\frac1\sigma(z-mh')\big)\in\mathbb{T}^F$.
Then

$$
\sigma y=q(z),\qquad g\cdot y=\frac{\langle g,z\rangle-m}\sigma+\mathbb{Z}=0 .
$$

We apply {prf:ref}`lem-marked-frequencies` to $y$, the set $S$, $s=3$, and $\varepsilon=\frac1{36}$. As $\eta<\eta_0(3,\frac1{36})$, there
are $t',v\in\mathbb{T}$ with $\|y_n-nt'-v\|\le K_3\sqrt\eta$ for $n\in S$, and $\|y_n-nt'-v\|\le\frac1{36}$ for $n\in F\setminus S$. Since
$g\cdot y=0$ and $\sum_ng_nn=0$, we have $\sigma v=-\sum_ng_n(y_n-nt'-v)$ in $\mathbb{T}$, and hence $\|\sigma v\|\le3K_3\sqrt\eta$. Let
$t=\sigma t'$. In $\mathbb{T}$ we have

$$
z_n-nt=\sigma(y_n-nt'-v)+\sigma v\qquad(n\in F).
$$

For $n\in S$ this gives $\|z_n-nt\|\le6K_3\sqrt\eta$, and $z_n\in\{\frac13,\frac23\}$, so that $\|nt\|\geq\frac13-6K_3\sqrt\eta$. For $n\in
F\setminus S$ we have $z_n=\frac12$ and $\|z_n-nt\|\le\frac3{36}+3K_3\sqrt\eta$, so that
$\|nt\|\geq\frac5{12}-3K_3\sqrt\eta\geq\frac13-6K_3\sqrt\eta$. As $K\geq6K_3$, the theorem is proved.
:::

In terms of the separation radius of {prf:ref}`def-bohr-separation-radius`, {prf:ref}`thm-one-rotation-separation` says that
$\rho_1(E)\geq\frac13-K\sqrt\eta$. The value $\frac13$ and the order $\sqrt\eta$ of the error are optimal. This is shown by the sets
$\{1,2\}$ and $\{1,2,3N\}$.

:::{prf:example} The sets $\{1,2,3N\}$
:label: ex-triples-one-rotation

1. The set $\{1,2\}$ has the deficit $\eta=0$, and $\max_{t\in\mathbb{T}}\min(\|t\|,\|2t\|)=\frac13$.
1. Let $N\geq1$ be an integer and $F=\{1,2,3N\}$. Then

   $$
     \eta(F)=1-\cos\frac\pi{6N-2}\qquad\text{and}\qquad\max_{t\in\mathbb{T}}\,\min_{n\in F}\|nt\|=\frac13-\frac1{9N+3} .
   $$

   In particular

   $$
     \frac13-\max_{t\in\mathbb{T}}\,\min_{n\in F}\|nt\|\geq\frac{\sqrt2}{3\pi}\sqrt{\eta(F)} .
   $$

So there are no numbers $\rho>\frac13$ and $K$, and no numbers $\theta>\frac12$ and $K$, such that for every finite nonempty set $F$ of
nonzero integers the maximum of $\min_{n\in F}\|nt\|$ over $t\in\mathbb{T}$ is at least $\rho-K\sqrt{\eta(F)}$, or at least
$\frac13-K\eta(F)^\theta$, respectively.
:::

:::{prf:proof}
(1) The deficit is $0$ by {prf:ref}`cor-sets-with-constant-one`(1), and the maximum was computed in
{prf:ref}`ex-character-radius-examples`(3).

(2) The greatest common divisor of the differences $1$ and $3N-1$ is $1$. So $C(F)=1/\cos\frac\pi{2(3N-1)}$ by
{prf:ref}`prop-sidon-constant-three-integers`(2). This gives $\eta(F)$. Let $t\in\mathbb{T}$, and let $\beta\in\mathbb{R}$ be the number
with $\min_{n\in F}\|nt\|=\frac13-\beta$. Since $\|{-s}\|=\|s\|$, we may suppose that $t=x+\mathbb{Z}$ with $0\le x\le\frac12$. Then
$\|t\|=x$ and $\|2t\|\le1-2x$. So $\frac13-\beta\le x\le\frac13+\frac\beta2$. This shows that $\beta\geq0$ and $|x-\frac13|\le\beta$. Hence
$\frac13-\beta\le\|3Nt\|\le|3Nx-N|\le3N\beta$, that is, $\beta\geq\frac1{9N+3}$. For $\beta=\frac1{9N+3}\le\frac1{12}$ and $x=\frac13-\beta$
we have $\|t\|=\frac13-\beta$, $\|2t\|=1-2x=\frac13+2\beta$, and $\|3Nt\|=3N\beta=\frac13-\beta$. So the maximum is $\frac13-\frac1{9N+3}$.

By $1-\cos\theta\le\frac12\theta^2$ we have $\sqrt{\eta(F)}\le\frac\pi{\sqrt2(6N-2)}$. The quotient $\frac{6N-2}{9N+3}$ increases with $N$,
and its value for $N=1$ is $\frac13$. Therefore

$$
\frac1{9N+3}\geq\frac1{3(6N-2)}\geq\frac{\sqrt2}{3\pi}\sqrt{\eta(F)} .
$$

The set $\{1,2\}$ excludes the first bound for every $\rho>\frac13$. The second bound with $\theta>\frac12$ would give
$\frac{\sqrt2}{3\pi}\sqrt{\eta(F)}\le K\eta(F)^\theta$ for $F=\{1,2,3N\}$ and all $N$. This is false for large $N$, because $\eta(F)>0$
tends to $0$ for $N\to\infty$.
:::

The bound $\frac13$ concerns the ordinary deficit. If the real-part deficit is small, then one rotation moves all elements of the set close
to $\frac12$, by {prf:ref}`cor-sidon-constant-near-one-interpolation`(2). There is no contradiction with the set $\{1,2\}$, whose real-part
constant is smaller than one by {prf:ref}`cor-sets-with-constant-one`(2).

% history

According to Neuwirth, the Sidon constant of a set of integers was known exactly in three instances before his work, and these results are
due to Newman: the constant is $1$ for sets with one or two elements, $\sqrt2$ for $\{-1,0,1\}$, and $2$ for $\{0,1,2,3,4\}$ (Section 11,
pp. 21–22 of the arXiv version of {cite}`Neuwirth2008`). Neuwirth refers for this to Shapiro's master's thesis of 1951
{cite:p}`Shapiro1951`, and he reports that the fact that a set of three integers never has the constant $1$ had been noted there and in two
other works, with different proofs. For all sets with more than two elements this follows from his theorem of 1998 on unconditional basic
sequences of characters (Proposition 3.2.1(i), p. 18 of the arXiv version of {cite}`Neuwirth1998`), and it is contained in
{prf:ref}`cor-sets-with-constant-one`(1).

Neuwirth proved in 1998 that a sequence of integers in which the absolute values of consecutive terms have quotients of at least
$q>\sqrt{\pi^2/2+1}$ has a Sidon constant of at most $1+\pi^2/(2q^2-2-\pi^2)$ (Corollary 10.4.1, p. 46 of the arXiv version of
{cite}`Neuwirth1998`). So the constant tends to one if the quotients grow. In 2008 he determined the constant of every set of three integers
(Corollary 1.11, p. 376 of {cite}`Neuwirth2008`), which is {prf:ref}`prop-sidon-constant-three-integers`(2), and found it from the maximum
modulus of trigonometric trinomials. An earlier version of this result is in a preprint of 2001 (Theorem 4.3, p. 5 of {cite}`Neuwirth2001`).
The formula shows that the bound for lacunary sequences has the right order in $q$ for geometric progressions (Proposition 11.2, p. 22 of
the arXiv version of {cite}`Neuwirth2008`).

The approximation of arbitrary phases on a set of characters by the values of all characters at one point, without a common phase shift, is
measured by the Kronecker constant of the set. Hare and Ramsey proved in 2016 that a set whose Kronecker constant is smaller than $2$, the
largest possible value, is a Sidon set (Definition 2.1 and Theorem 2.2, p. 522 of {cite}`HareRamsey2016`).
{prf:ref}`cor-sidon-constant-near-one-interpolation` goes in the other direction: a Sidon constant close to one gives the approximation of
all phases, up to a common shift. Hare and Yang proved in 2019 that constants close to one occur in every Sidon set of a torsion-free group
that does not contain the neutral element: its finite subsets have subsets of proportional size with constants as close to one as one likes
(Theorem 3.5, p. 806 of {cite}`HareYang2019`).

The other results of this page come from a preprint of Lupini of December 2026, which has not been refereed {cite:p}`LupiniSidon2026`: the
bound for the determinants of the relations and its consequence for interpolation (Section 3.1 of {cite}`LupiniSidon2026`), the estimates
for several rotations and their optimality (Section 5.1 of {cite}`LupiniSidon2026`), and the theorem on one rotation with the two lemmas
before it (Section 5.2 of {cite}`LupiniSidon2026`). The bounds for the character radius that enter here rest on a covering theorem for
Minkowski averages of convex bodies, which is stated in {prf:ref}`thm-lattice-covering-energy`. It is a theorem of Letwin, Reis, and
Rothvoss, also in a preprint of December 2026 that has not been refereed (Theorem 4.1, p. 12 of {cite}`LetwinReisRothvoss2026`), and
Lupini's preprint gives another proof (Theorem 2.1 of {cite}`LupiniSidon2026`).

Some details differ from the preprint. There the bound for the real-part deficit in {prf:ref}`thm-several-rotations`(3) has the constant
$a/(2\sqrt{\xi/8})$, which is smaller by the factor $\sqrt2$, and the consequence for arbitrary lattices in
{prf:ref}`prop-two-colour-lattice-estimate` is formulated for the lattices $T(L[J_i])$ and the number $D/2$ (Theorem 5.1 and the remark
after its proof of {cite}`LupiniSidon2026`). For every partition, $T(L[J_i])$ is a subgroup of $TL$, so its least normalised determinant is already at least $D$.
The stronger conclusion here concerns $L[J_i]$ in the original metric. The trace estimate excludes $s<2r$ at the threshold $D/\sqrt2$.
The proof of {prf:ref}`prop-several-rotations-optimal` uses there the covering theorem in place
of {prf:ref}`thm-character-radius-shortest-vector`, and {prf:ref}`lem-relation-lattice-metric` is derived there from the compactness of a
set of probability laws.
