(sec-torsion-points-elliptic-curve)=
# Torsion points of an elliptic curve

For an elliptic curve $E$ over $K$, the points $P$ over an algebraic closure of $K$ with $nP=O$ form the subgroup $E[n]$ of the $n$-torsion points. If the ground field is separably closed and its characteristic does not divide $n$, then every point of $E[n]$ is defined over $K$, and $E[n]$ is isomorphic to $(\mathbb{Z}/n\mathbb{Z})^2$. It follows that a finite subgroup of $E(K)$ whose order is not divisible by the characteristic of $K$ is a
product of at most two cyclic groups, for every field $K$. For example, in a characteristic different from $2$ the points of order $2$ on the elliptic curve $y^2=(x-e_1)(x-e_2)(x-e_3)$ are $(e_1,0)$, $(e_2,0)$, and $(e_3,0)$, and together with $O$ they form a group that is isomorphic to $(\mathbb{Z}/2\mathbb{Z})^2$.

This page contains

- the definition of the torsion points ({prf:ref}`def-torsion-points-elliptic-curve`);
- the points of order $2$ ({prf:ref}`prop-elliptic-curve-order-two`) and of order $3$ ({prf:ref}`prop-elliptic-curve-order-three`) in every characteristic;
- the theorem that the multiplication by $n$ is surjective over an algebraically closed field ({prf:ref}`thm-elliptic-curve-divisible`);
- the number of the $n$-torsion points ({prf:ref}`thm-elliptic-curve-torsion-number`) and the structure of the group $E[n]$ ({prf:ref}`thm-elliptic-curve-torsion-structure`);
- the separability of the division polynomials and the case of a separably closed field ({prf:ref}`thm-division-polynomials-separable`);
- the finite subgroups of the group of the points over an arbitrary field ({prf:ref}`cor-elliptic-curve-finite-subgroups`), and examples ({prf:ref}`ex-elliptic-curve-torsion`).

**Conventions.** On this page $K$ is a field, $\overline K$ is an algebraic closure of $K$, and $E$ is an elliptic curve over $K$, that is, a Weierstrass equation $y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6$ over $K$ with $\Delta\neq0$. The quantities $b_i$, the $j$-invariant $j(E)$, and the group $E(L)$ of the points over an extension field $L$ of $K$ are
those of [](#sec-weierstrass-equations), [](#sec-j-invariant-elliptic-curve), and [](#sec-group-law-elliptic-curve). The polynomials $D=4x^3+b_2x^2+2b_4x+b_6$, $p_n$, $q_n$, and $\varphi_n$ in $K[x]$ are those of [](#sec-division-polynomials-elliptic-curve). Separably closed fields are defined on [](#sec-j-invariant-elliptic-curve). We use the
following
facts.
For every $x_0\in\overline K$ there is a point of $E(\overline K)$ with the first coordinate $x_0$, because $W_E(x_0,Y)$ is a monic polynomial of degree $2$. By {prf:ref}`lem-weierstrass-negation`(2) the affine points with the first coordinate $x_0$ are $P$ and $-P$, if $P$ is one of them. In particular $E(\overline K)$ is infinite, because an algebraically closed field is infinite.

:::{prf:definition} Torsion points
:label: def-torsion-points-elliptic-curve

Let $n\geq1$ be an integer, and let $L$ be an extension field of $K$. We put

$$
E[n](L)=\{P\in E(L):nP=O\}.
$$

It is a subgroup of $E(L)$, and its elements are the *$n$-torsion points* of $E$ over $L$. We write $E[n]$ for $E[n](\overline K)$. A *torsion point* is a point that belongs to $E[n](L)$ for some $n\geq1$.
:::

:::{prf:proposition} Points of order $2$
:label: prop-elliptic-curve-order-two

An affine point $P=(x_0,y_0)$ of $E(K)$ has the order $2$ if and only if $2y_0+a_1x_0+a_3=0$, and this holds if and only if $D(x_0)=0$.

1. If the characteristic of $K$ is not $2$, then $D$ has three different roots in $\overline K$, and the first coordinate gives a bijection from the set of the points of order $2$ of $E(K)$ onto the set of the roots of $D$ in $K$. The group $E[2](K)$ is trivial, cyclic of order $2$, or isomorphic to $(\mathbb{Z}/2\mathbb{Z})^2$ if $D$ has $0$, $1$, or $3$ roots in $K$.
1. If the characteristic of $K$ is $2$ and $j(E)\neq0$, then $E[2](K)$ has at most two elements, and $E[2]$ is cyclic of order $2$.
1. If the characteristic of $K$ is $2$ and $j(E)=0$, then $E[2]=\{O\}$.

:::

:::{prf:proof}
The equation $2P=O$ means that $P=-P$. By {prf:ref}`lem-weierstrass-negation`(3) this holds if and only if $2y_0+a_1x_0+a_3=0$, and by {prf:ref}`lem-weierstrass-quantities`(2) the square of this element is $D(x_0)$.

(1) By {prf:ref}`lem-weierstrass-quantities`(3) and $\Delta\neq0$ the roots of $D$ in $\overline K$ are different. If $x_0\in K$ is a root of $D$, let $y_0=-(a_1x_0+a_3)/2$. By {prf:ref}`lem-weierstrass-quantities`(2) $4W_E(x_0,y_0)=-D(x_0)=0$. So $(x_0,y_0)$ is a point of $E(K)$, and it is the only one of order $2$ with the first coordinate $x_0$. If $D$ has two roots in $K$, then the third
root belongs to $K$. So $E[2](K)$ has $1$, $2$, or $4$ elements. Every element is annihilated by $2$, and this determines the group.

(2) and (3) In characteristic $2$ we have $b_2=a_1^2$, $2b_4=0$, $b_6=a_3^2$, and $c_4=a_1^4$. So $D=a_1^2x^2+a_3^2=(a_1x+a_3)^2$. If $j(E)\neq0$, then $c_4\neq0$, by {prf:ref}`prop-j-invariant-invariance`(2), and $a_1\neq0$. So $D$ has the only root $x_0=a_3/a_1$, and this is the first coordinate of every point of order $2$. If $P$ is such a
point, then $P=-P$, and so $P$ is the only affine point with this first coordinate. Hence there is at most one point of order $2$, and there is one over $\overline K$. If $j(E)=0$, then
$a_1=0$, and $\Delta=-27b_6^2=a_3^4\neq0$. So $D=a_3^2$ has no root, and there is no point of order $2$.
:::

:::{prf:proposition} Points of order $3$
:label: prop-elliptic-curve-order-three

Let $P=(x_0,y_0)$ be an affine point of $E(K)$.

1. The following conditions are equivalent: the point $P$ has the order $3$; we have $3x_0^4+b_2x_0^3+3b_4x_0^2+3b_6x_0+b_8=0$; there is a line of the projective plane over $K$ that meets $E$ three times in $P$, counted with multiplicities.
1. If the characteristic of $K$ is $3$, then $E[3]$ is cyclic of order $3$ for $j(E)\neq0$, and $E[3]=\{O\}$ for $j(E)=0$.

:::

:::{prf:proof}
(1) The polynomial is $p_3=\psi_3$. So the first two conditions are equivalent by {prf:ref}`thm-division-polynomials-multiples`(2). The first and the third are equivalent by {prf:ref}`cor-weierstrass-collinear` with $P=Q=R$.

(2) In characteristic $3$ we have $p_3=b_2x^3+b_8$ and $c_4=b_2^2$. Let $j(E)\neq0$. Then $b_2\neq0$, and $p_3$ has exactly one root $x_0$ in $\overline K$, because every element of $\overline K$ has exactly one cube root. By (1) the points of order $3$ are the points with this first coordinate. Let $P$ be one of them. Then $P\neq-P$, and
$E[3]=\{O,P,-P\}$. If $j(E)=0$, then $b_2=0$ and $\Delta=-8b_4^3=b_4^3\neq0$. By
{prf:ref}`lem-weierstrass-quantities`(1) $b_8=4b_8=-b_4^2\neq0$. So $p_3$ has no root, and by (1) there is no point of order $3$.
:::

:::{prf:theorem} Divisibility over an algebraically closed field
:label: thm-elliptic-curve-divisible

Let $K$ be algebraically closed. Then for every integer $n\geq1$ and every $Q\in E(K)$ there is a $P\in E(K)$ with $nP=Q$.
:::

:::{prf:proof}
For $Q=O$ we take $P=O$. Let $Q$ be an affine point with the first coordinate $c$. By {prf:ref}`prop-division-polynomials-degree` the polynomial $\varphi_n-c\,q_n$ is monic of degree $n^2$. So it has a root $x_0\in K$. Let $P$ be a point of $E(K)$ with the first coordinate $x_0$. If $q_n(x_0)$ were $0$, then $\varphi_n(x_0)$ would also be $0$, which contradicts
{prf:ref}`thm-division-polynomials-multiples`(1). So $nP$ is an affine point with the first coordinate $\varphi_n(x_0)/q_n(x_0)=c$. Hence $nP=Q$ or $nP=-Q$, and in the second case $n(-P)=Q$.
:::

:::{prf:theorem} The number of the $n$-torsion points
:label: thm-elliptic-curve-torsion-number

Let $n\geq1$. The group $E[n]$ is finite, and it has at most $n^2$ elements. If the characteristic of $K$ does not divide $n$, then it has exactly $n^2$ elements.
:::

:::{prf:proof}
We may assume that $K=\overline K$. By {prf:ref}`cor-division-polynomials-coprime` $q_n\neq0$. The first coordinate of an affine point of $E[n]$ is a root of $q_n$. So $E[n]$ is finite. To count its elements, we count the first coordinates of the points $P$ with $nP=Q$ or $nP=-Q$ for a suitable point $Q$.

Let $Q=(c,e)$ be an affine point of $E(K)$ with $2Q\neq O$. By {prf:ref}`prop-elliptic-curve-order-two` this excludes only finitely many points. Let $M$ be the set of the points $P\in E(K)$ with $nP=Q$ or $nP=-Q$. By {prf:ref}`thm-elliptic-curve-divisible` each of these two equations has a solution, and its solutions form a coset of $E[n]$. Since $Q\neq-Q$, the set $M$ has $2\,|E[n]|$ elements.
With a point $P$ the set $M$ contains also $-P$, and $P\neq-P$, since $nP\neq-nP$. So the number of the first coordinates of the points of $M$ is $|E[n]|$. By {prf:ref}`thm-division-polynomials-multiples` each such first coordinate is a root of $f_c=\varphi_n-c\,q_n$. Conversely, at any root $x_0$ of $f_c$, coprimality gives $q_n(x_0)\neq0$. Choose a point $P$ above $x_0$. Then $nP$ is affine with first coordinate $c$, so $nP=Q$ or $nP=-Q$. Thus $|E[n]|$ counts the distinct roots of $f_c$. This polynomial is monic of degree $n^2$. So $|E[n]|\leq n^2$, and equality holds if and only if $f_c$ has no multiple root.

Now let the characteristic of $K$ not divide $n$. We show that $f_c$ has no multiple root for a suitable choice of $Q$. The coefficient of $x^{2n^2-2}$ in the polynomial $h=\varphi_n'q_n-\varphi_nq_n'$ is $n^2\cdot n^2-n^2(n^2-1)=n^2\neq0$, by {prf:ref}`prop-division-polynomials-degree`. So $h\neq0$. Let $x_0$ be a multiple root of $f_c$. Then
$\varphi_n(x_0)=c\,q_n(x_0)$ and $\varphi_n'(x_0)=c\,q_n'(x_0)$. Hence $h(x_0)=0$, and $x_0$ is one of the finitely many roots of $h$. Moreover $q_n(x_0)\neq0$ by
{prf:ref}`cor-division-polynomials-coprime`, and $c=\varphi_n(x_0)/q_n(x_0)$ is determined by $x_0$. So there are only finitely many $c\in K$ for which $f_c$ has a multiple root. Since every element of $K$ is the first coordinate of a point and $K$ is infinite, we can choose $Q$ such that $2Q\neq O$ and $f_c$ has no multiple root. So $|E[n]|=n^2$.
:::

:::{prf:theorem} The structure of the group of the torsion points
:label: thm-elliptic-curve-torsion-structure

Let $n\geq1$ be an integer that is not divisible by the characteristic of $K$. Then $E[n]\cong(\mathbb{Z}/n\mathbb{Z})^2$.
:::

:::{prf:proof}
By {prf:ref}`thm-elliptic-curve-torsion-number` $|E[d]|=d^2$ for every divisor $d$ of $n$. We show that these numbers determine the group. The group $E[n]$ is a finite abelian group. By {prf:ref}`ex-fg-abelian` it is a direct sum of cyclic groups whose orders are powers of prime numbers. These prime numbers divide $n$, because $n$ annihilates
$E[n]$. Let $\ell$ be a prime divisor of $n$, let $\ell^e$ be the largest power of $\ell$ that divides $n$, and let $\mathbb{Z}/\ell^{r_1}\mathbb{Z},\dots,\mathbb{Z}/\ell^{r_k}\mathbb{Z}$
be the summands whose order is a power of $\ell$, with $r_i\geq1$. The elements that are annihilated by $\ell$ form the subgroup $E[\ell]$, and its order is $\ell^k$. On the other hand its order is $\ell^2$. So $k=2$. Since $n$ annihilates $E[n]$, we have $r_1,r_2\leq e$. So the elements that are annihilated by $\ell^e$ are those of these two
summands. They form the subgroup $E[\ell^e]$, whose order is therefore $\ell^{r_1+r_2}$. So $r_1+r_2=2e$, and $r_1=r_2=e$. Hence $E[n]$ is the direct sum
of the groups $(\mathbb{Z}/\ell^e\mathbb{Z})^2$ for the prime divisors $\ell$ of $n$. By the Chinese remainder theorem this is isomorphic to $(\mathbb{Z}/n\mathbb{Z})^2$.
:::

:::{prf:theorem} Separability of the division polynomials
:label: thm-division-polynomials-separable

Let $n\geq1$ be an integer that is not divisible by the characteristic of $K$.

1. If $n\geq3$, then the polynomial $p_n\in K[x]$ is separable.
1. If $K$ is separably closed, then every point of $E[n]$ belongs to $E(K)$. So $E[n](K)\cong(\mathbb{Z}/n\mathbb{Z})^2$.

:::

:::{prf:proof}
(1) We compare the number of the roots of $p_n$ in $\overline K$ with its degree. First let $n$ be odd. The group $E[n]$ has the odd order $n^2$. So $P\neq-P$ for the affine points $P$ of $E[n]$, and these points have $(n^2-1)/2$ different first coordinates. By {prf:ref}`thm-division-polynomials-multiples`(2) they are roots of $q_n=p_n^2$, and
hence of $p_n$. By {prf:ref}`prop-division-polynomials-degree`(1) the degree of $p_n$ is $(n^2-1)/2$, since $n\neq0$ in $K$. So $p_n$ has
only simple roots in $\overline K$, and it is separable by {prf:ref}`prop-separable-polynomials`(1).

Now let $n$ be even. Then the characteristic of $K$ is not $2$. The group $E[n]$ contains the group $E[2]$ with $4$ elements. The other $n^2-4$ points $P$ of $E[n]$ satisfy $P\neq-P$. So they have $(n^2-4)/2$ different first coordinates. These are roots of $q_n=D\,p_n^2$, but not of $D$, by {prf:ref}`prop-elliptic-curve-order-two`. So they are roots of $p_n$. The degree of $p_n$ is $(n^2-4)/2$, since
$n/2\neq0$ in $K$. So $p_n$ is separable.

(2) Let $P=(x_0,y_0)$ be an affine point of $E[n]$. We show that $x_0\in K$ and then that $y_0\in K$. By {prf:ref}`thm-division-polynomials-multiples`(2) $q_n(x_0)=0$. So $x_0$ is a root of $p_n$ with $n\geq3$, or $n$ is even and $x_0$ is a root of $D$. In the second case the characteristic is not $2$, and $D$ is separable by
{prf:ref}`prop-elliptic-curve-order-two`(1). So in both cases $x_0$ is a root of a separable polynomial over $K$, and $x_0\in K$ because $K$ is separably closed. The element
$y_0$ is a root of $W_E(x_0,Y)\in K[Y]$, whose derivative at $y_0$ is $2y_0+a_1x_0+a_3$. If it is not $0$, then $y_0$ and the other root $-y_0-a_1x_0-a_3$ are different. So $W_E(x_0,Y)$ is separable, and $y_0\in K$. If the derivative is $0$, then $2P=O$. If the characteristic is not $2$, then $y_0=-(a_1x_0+a_3)/2\in K$. In characteristic $2$ the number $n$ is odd, and so $2P=O$ is not possible for the affine point $P$. The last
statement follows from {prf:ref}`thm-elliptic-curve-torsion-structure`.
:::

:::{prf:corollary} Finite subgroups
:label: cor-elliptic-curve-finite-subgroups

Let $\Gamma$ be a finite subgroup of $E(K)$ whose order is not divisible by the characteristic of $K$. Then $\Gamma\cong\mathbb{Z}/a\mathbb{Z}\times\mathbb{Z}/b\mathbb{Z}$ with positive integers $a$ and $b$ such that $a$ divides $b$.
:::

:::{prf:proof}
By {prf:ref}`ex-fg-abelian` $\Gamma$ is a direct sum of cyclic groups whose orders are powers of prime numbers $\ell$ that divide the order of $\Gamma$. For each such $\ell$ the elements of $\Gamma$ that are annihilated by $\ell$ belong to $E[\ell]$, which has $\ell^2$ elements. So there are at most two summands whose orders are powers of $\ell$. Let these orders be $\ell^{r}$ and $\ell^{s}$ with $0\leq r\leq s$, and let $a$ and $b$ be the
products of the numbers $\ell^r$ and of the numbers $\ell^s$ for all $\ell$. By the Chinese remainder theorem $\Gamma\cong\mathbb{Z}/a\mathbb{Z}\times\mathbb{Z}/b\mathbb{Z}$, and $a$ divides $b$.
:::

:::{prf:example} Torsion points
:label: ex-elliptic-curve-torsion

(1) On the elliptic curve $y^2=x^3+1$ over $\mathbb{Q}$ the point $P=(2,3)$ has the order $6$. Its multiples are $P=(2,3)$, $2P=(0,1)$, $3P=(-1,0)$, $4P=(0,-1)$, $5P=(2,-3)$, and $6P=O$. The point $(-1,0)$ is the only one of order $2$ over $\mathbb{Q}$, because $x^3+1=(x+1)(x^2-x+1)$ has only one root in $\mathbb{Q}$. Here $p_3=3x^4+12x$, and its roots are $0$ and the three numbers $w$ with $w^3=-4$. So $E[3]$ consists of $O$, $(0,\pm1)$, and
the six points $(w,\pm\sqrt{-3})$, and the points of order $3$ over $\mathbb{Q}$ are $(0,1)$ and $(0,-1)$.

(2) On the elliptic curve $y^2+y=x^3-x^2$ over $\mathbb{Q}$, whose discriminant is $-11$, the point $P=(0,0)$ has the order $5$. Its multiples are $(0,0)$, $(1,-1)$, $(1,0)$, $(0,-1)$, and $O$.

(3) On the elliptic curve $y^2=x^3-x$ over $\mathbb{F}_5$ the points are $O$, the three points $(0,0)$, $(1,0)$, and $(4,0)$ of order $2$, and the four points $(2,\pm1)$ and $(3,\pm2)$ of order $4$. So the group $E(\mathbb{F}_5)$ is isomorphic to $\mathbb{Z}/2\mathbb{Z}\times\mathbb{Z}/4\mathbb{Z}$.

(4) The elliptic curve $y^2=x^3+2$ over $\mathbb{F}_7$ has $9$ points. We have $p_3=3x^4+24x=3x(x^3+1)$, and its roots in $\mathbb{F}_7$ are $0,3,5,6$. The corresponding points are $(0,\pm3)$, $(3,\pm1)$, $(5,\pm1)$, and $(6,\pm1)$. So all points are annihilated by $3$, and $E(\mathbb{F}_7)=E[3]\cong(\mathbb{Z}/3\mathbb{Z})^2$.

(5) The condition on the characteristic in {prf:ref}`thm-elliptic-curve-torsion-structure` cannot be omitted, by {prf:ref}`prop-elliptic-curve-order-two` and {prf:ref}`prop-elliptic-curve-order-three`(2). And in {prf:ref}`thm-division-polynomials-separable`(2) the condition that $K$ is separably closed cannot be omitted: by (1) the curve $y^2=x^3+1$ has only three points in $E[3](\mathbb{Q})$.
:::

% history

Tate states that, for a separably closed field $K$ and a number $m$ that is not divisible by the
characteristic, the group $E(K)$ is divisible by $m$ and the group of its points of order dividing
$m$ is isomorphic to $(\mathbb{Z}/m\mathbb{Z})^2$. In characteristic $p>0$, over an algebraically closed field, he also states divisibility by $p$ and describes the points of order dividing a power of $p$ (Theorem 1, p. 185 of {cite}`Tate1974`). Diamond and Shurman quote
the corresponding theorem without proof (Theorem 7.1.3, p. 255, and Theorem 8.1.2, p. 313 of
{cite}`DiamondShurman2005`), and Schoof uses it for finite fields of characteristic different from
$2$ and $3$ (Section 2, p. 485 of {cite}`Schoof1985`). Over the complex numbers the theorem
follows from the description of the group as a quotient of $\mathbb{C}$ by a lattice (Section 7.1,
p. 255 of {cite}`DiamondShurman2005`).

The proofs on this page use the division polynomials and the number of the solutions of the
equation $nP=Q$. They were written for this page.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the polynomial $D$ is called `twoTorsionPolynomial`, and the criterion for the points of order $2$ is in the file `Affine/Point.lean` of the folder `AlgebraicGeometry/EllipticCurve` (by David Kurniadi Angdinata).

The theorems on the number and the structure of the torsion points were not found in Mathlib at this commit, but they are in Tau Ceti (by the Tau Ceti contributors), in the subfolder `Isogeny/MulByInt` of its folder with the same name. The proofs there use isogenies and the degree of the multiplication by $n$, and not only the division polynomials.
