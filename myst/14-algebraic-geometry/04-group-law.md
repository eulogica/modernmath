(sec-group-law-elliptic-curve)=
# The group law on a Weierstrass curve

The nonsingular points of a Weierstrass equation over a field $K$ form an abelian group whose neutral element is the point at infinity $O$. Three points have the sum $O$ if and only if they are the points in which a line meets the curve, counted with multiplicities. So the sum of two points $P$ and $Q$ is found by drawing the line through $P$ and
$Q$, or the tangent if $P=Q$. This line meets the curve in a third point. If this is an affine point $(x,y)$, then $P+Q$ is the point $(x,-y-a_1x-a_3)$, and if it is $O$, then $P+Q=O$. For example, on the curve $y^2=x^3+17$ over $\mathbb{Q}$ the line $y=x+5$ through $(-2,3)$ and $(-1,4)$ meets the curve also in $(4,9)$, and so
$(-2,3)+(-1,4)=(4,-9)$. All axioms of a group are easy to
check except the associative law. On this page the associative law is proved by an injective map from the set of the points into the class group of the coordinate ring of the curve. This map takes the sum of two points to the product of their images. The proof works in every characteristic, and it needs no theorem of algebraic geometry.

This page contains

- the negative of a point ({prf:ref}`def-weierstrass-negation` and {prf:ref}`lem-weierstrass-negation`), the lines through two points ({prf:ref}`lem-weierstrass-chord-tangent`), and the sum of two points ({prf:ref}`def-weierstrass-addition`);
- the coordinate ring of the affine curve and its norm ({prf:ref}`def-weierstrass-coordinate-ring` and {prf:ref}`prop-weierstrass-coordinate-ring`), the ideals of the points ({prf:ref}`def-weierstrass-point-ideal` and {prf:ref}`lem-weierstrass-point-ideals`), and the class group of an integral domain ({prf:ref}`def-class-group-integral-domain`);
- the group law with its proof ({prf:ref}`thm-weierstrass-group-law`), its description by lines ({prf:ref}`def-weierstrass-line-intersection` and {prf:ref}`cor-weierstrass-collinear`), and its behaviour under extensions of the field and changes of variables ({prf:ref}`cor-weierstrass-group-functorial`);
- the isomorphism of the group with the class group of the coordinate ring ({prf:ref}`thm-weierstrass-class-group`);
- the groups of the singular curves ({prf:ref}`thm-singular-cubic-group`);
- examples over $\mathbb{Q}$ and over finite fields ({prf:ref}`ex-weierstrass-group-law`).

**Conventions.** On this page $K$ is a field, and $E$ is a Weierstrass equation $y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6$ over $K$. We do not assume that $\Delta\neq0$. The polynomial $W_E$, the homogeneous polynomial $F_E$, the set $E(K)$, the point $O=(0:1:0)$, affine points, and singular points are those of
[](#sec-weierstrass-equations). We write $W_x$ and $W_y$ for the partial derivatives of $W_E$. So

$$
W_x=a_1y-3x^2-2a_2x-a_4,\qquad W_y=2y+a_1x+a_3 ,
$$

and an affine point of $E(K)$ is singular if and only if $W_x$ and $W_y$ are zero at this point. Let $E_{\mathrm{ns}}(K)$ be the set of the nonsingular points of $E(K)$. It contains $O$. If $E$ is an elliptic curve, then $E_{\mathrm{ns}}(K)=E(K)$ by {prf:ref}`thm-weierstrass-singular-point`(1).

:::{prf:definition} The negative of a point
:label: def-weierstrass-negation

The *negative* of an affine point $P=(x_0,y_0)$ of $E(K)$ is

$$
-P=(x_0,\ -y_0-a_1x_0-a_3) ,
$$

and $-O=O$.
:::

:::{prf:lemma} Points with the same first coordinate
:label: lem-weierstrass-negation

Let $P=(x_0,y_0)$ be an affine point of $E(K)$.

1. The point $-P$ belongs to $E(K)$, and it is singular if and only if $P$ is singular. We have $-(-P)=P$.
1. The points of $E(K)$ with the first coordinate $x_0$ are $P$ and $-P$.
1. We have $P=-P$ if and only if $W_y(x_0,y_0)=0$.

:::

:::{prf:proof}
(1) The change of variables $\iota=(-1,0,-a_1,-a_3)$ gives the map $(x,y)\mapsto(x,-y-a_1x-a_3)$, and $W_E(x,-y-a_1x-a_3)=W_E(x,y)$. So $E^\iota=E$ by {prf:ref}`prop-weierstrass-transformation`, and the claim follows from {prf:ref}`prop-weierstrass-change-group`(3).

(2) The polynomial $W_E(x_0,Y)\in K[Y]$ is monic of degree $2$, and the coefficient of $Y$ is $a_1x_0+a_3$. It has the root $y_0$, and so its other root is $-y_0-a_1x_0-a_3$.

(3) The equation $y_0=-y_0-a_1x_0-a_3$ means that $W_y(x_0,y_0)=0$.
:::

:::{prf:lemma} The line through two points
:label: lem-weierstrass-chord-tangent

Let $P_1=(x_1,y_1)$ and $P_2=(x_2,y_2)$ be affine points in $E_{\mathrm{ns}}(K)$ with $P_2\neq-P_1$. Let

$$
\lambda=\frac{y_2-y_1}{x_2-x_1}\text{ if }x_1\neq x_2,\qquad\lambda=\frac{3x_1^2+2a_2x_1+a_4-a_1y_1}{2y_1+a_1x_1+a_3}\text{ if }x_1=x_2,
$$

and let

$$
\ell=\lambda(x-x_1)+y_1\in K[x],\qquad x_3=\lambda^2+a_1\lambda-a_2-x_1-x_2 .
$$

1. The denominators are not zero. If $x_1=x_2$, then $P_1=P_2$. In both cases $\ell(x_1)=y_1$ and $\ell(x_2)=y_2$.
1. We have $W_E(x,\ell(x))=-(x-x_1)(x-x_2)(x-x_3)$ in $K[x]$.
1. The point $(x_3,\ell(x_3))$ belongs to $E_{\mathrm{ns}}(K)$.

:::

:::{prf:proof}
(1) Let $x_1=x_2$. By {prf:ref}`lem-weierstrass-negation`(2) and $P_2\neq-P_1$ we have $P_2=P_1$. Then $P_1\neq-P_1$, and so $W_y(x_1,y_1)\neq0$ by {prf:ref}`lem-weierstrass-negation`(3). The remaining claims are clear.

(2) The polynomial $g=W_E(x,\ell(x))$ has degree $3$. Its coefficient of $x^3$ is $-1$ and its coefficient of $x^2$ is $\lambda^2+a_1\lambda-a_2$. By (1) it has the roots $x_1$ and $x_2$. If $x_1=x_2$, then the derivative of $g$ at $x_1$ is $W_x(x_1,y_1)+\lambda W_y(x_1,y_1)=0$, by the definition of $\lambda$. So in both cases $g$ is divisible by
$(x-x_1)(x-x_2)$, and $g=-(x-x_1)(x-x_2)(x-e)$ with $e\in K$. The coefficient of $x^2$ is $x_1+x_2+e$, and hence $e=x_3$.

(3) By (2) the point $Q=(x_3,\ell(x_3))$ belongs to $E(K)$. Suppose that it is singular. Then the derivative of $g$ at $x_3$ is $W_x(Q)+\lambda W_y(Q)=0$. So $x_3$ is a multiple root of $g$, and $x_3=x_i$ for some $i\in\{1,2\}$. Then $Q=(x_i,\ell(x_i))=P_i$ is nonsingular, which is a contradiction.
:::

:::{prf:definition} Sum of two points
:label: def-weierstrass-addition

For $P,Q\in E_{\mathrm{ns}}(K)$ the *sum* $P+Q\in E_{\mathrm{ns}}(K)$ is defined as follows.

1. If $P=O$, then $P+Q=Q$. If $Q=O$, then $P+Q=P$.
1. If $P$ and $Q$ are affine points and $Q=-P$, then $P+Q=O$.
1. If $P=(x_1,y_1)$ and $Q=(x_2,y_2)$ are affine points and $Q\neq-P$, then, with $\ell$ and $x_3$ as in {prf:ref}`lem-weierstrass-chord-tangent`,

   $$
   P+Q=-(x_3,\ell(x_3))=(x_3,\ -\ell(x_3)-a_1x_3-a_3) .
   $$

:::

So $P+Q=O$ only if $Q=-P$, and in the third case $P+Q$ is an affine point. The definition is symmetric in $P$ and $Q$, because the line through $P$ and $Q$ and the number $x_3$ do not depend on the order of the two points. Hence $P+Q=Q+P$.

## The coordinate ring

The associative law will be proved by means of ideals of the coordinate ring of $E$. Every affine point has an ideal in this ring, and products of such ideals describe the negative of a point and the third point on a line.

:::{prf:definition} Coordinate ring and norm
:label: def-weierstrass-coordinate-ring

The *coordinate ring* of $E$ is the ring $K[E]=K[x,y]/(W_E)$. We denote the images of $x$ and $y$ in $K[E]$ also by $x$ and $y$. Let $f=x^3+a_2x^2+a_4x+a_6$. The *norm* of the element $h=p+qy$ of $K[E]$, with $p,q\in K[x]$, is the polynomial

$$
N(h)=p^2-(a_1x+a_3)\,pq-f\,q^2\in K[x] .
$$

:::

The norm is well defined by the first part of the next proposition.

:::{prf:proposition} Properties of the coordinate ring
:label: prop-weierstrass-coordinate-ring

1. Every element of $K[E]$ can be written in exactly one way as $p+qy$ with $p,q\in K[x]$. In particular $K[x]$ is a subring of $K[E]$.
1. There is an automorphism $h\mapsto\overline h$ of the ring $K[E]$ that is the identity on $K[x]$ and maps $y$ to $\overline y=-y-a_1x-a_3$. We have $\overline{\overline h}=h$ and $N(h)=h\overline h$. So $N(gh)=N(g)N(h)$ for $g,h\in K[E]$.
1. Let $h=p+qy\neq0$. Then $N(h)\neq0$, and the degree of $N(h)$ is the larger one of the numbers $2\deg p$ and $2\deg q+3$, where the number that belongs to a zero polynomial is omitted. In particular the degree of $N(h)$ is not $1$, and it is $0$ if and only if $h\in K^\times$.
1. The ring $K[E]$ is an integral domain, and its invertible elements are those of $K^\times$.

:::

:::{prf:proof}
(1) As a polynomial in $y$ with coefficients in $K[x]$ the polynomial $W_E$ is monic of degree $2$. So the claim follows from the division with remainder by $W_E$.

(2) We have $W_E(x,-y-a_1x-a_3)=W_E(x,y)$. So the endomorphism of the ring $K[x,y]$ that is the identity on $K[x]$ and maps $y$ to $-y-a_1x-a_3$ maps $W_E$ to itself, and it induces an endomorphism of $K[E]$. Its square is the identity. In $K[E]$ we have $y+\overline y=-(a_1x+a_3)$ and $y\overline y=-(y^2+a_1xy+a_3y)=-f$. Hence

$$
(p+qy)(p+q\overline y)=p^2+pq(y+\overline y)+q^2y\overline y=N(p+qy) .
$$

(3) Let $m=\deg p$ and $n=\deg q$. If $q=0$ or $p=0$, then $N(h)$ is $p^2$ or $-fq^2$, and the claim is clear. Let $p,q\neq0$. The degrees of $p^2$ and $fq^2$ are $2m$ and $2n+3$, and the degree of $(a_1x+a_3)pq$ is at most $m+n+1$. If $m\leq n+1$, then $2m\leq2n+2$ and $m+n+1\leq2n+2$. If $m\geq n+2$, then
$2n+3\leq2m-1$ and $m+n+1\leq2m-1$. So the degree of $N(h)$ is the larger one of $2m$ and $2n+3$. This number is even or at least $3$, and it is $0$ if and only if $q=0$ and $m=0$.

(4) If $gh=0$, then $N(g)N(h)=0$ in $K[x]$. So $N(g)=0$ or $N(h)=0$, and $g=0$ or $h=0$ by (3). If $gh=1$, then $N(g)N(h)=1$. So $N(g)$ has degree $0$, and $g\in K^\times$ by (3).
:::

:::{prf:definition} The ideal of a point
:label: def-weierstrass-point-ideal

Let $P=(x_0,y_0)$ be an affine point of $E(K)$. The *ideal of $P$* is the ideal

$$
I_P=(x-x_0,\ y-y_0)
$$

of the coordinate ring $K[E]$ that is generated by $x-x_0$ and $y-y_0$.
:::

:::{prf:lemma} The ideals of the points
:label: lem-weierstrass-point-ideals

Let $P=(x_0,y_0)$ be an affine point of $E(K)$.

1. The ideal $I_P$ is the kernel of the homomorphism $K[E]\to K$ of $K$-algebras that maps $x$ to $x_0$ and $y$ to $y_0$. So it is a maximal ideal. The automorphism $h\mapsto\overline h$ maps $I_P$ onto $I_{-P}$.
1. If $P$ is nonsingular, then $I_PI_{-P}=(x-x_0)$.
1. Let $P_1$, $P_2$, $\ell$, and $x_3$ be as in {prf:ref}`lem-weierstrass-chord-tangent`, and let $P_3=(x_3,\ell(x_3))$. Then $I_{P_1}I_{P_2}I_{P_3}=(y-\ell)$.
1. The ideal $I_P$ is not a principal ideal.

:::

:::{prf:proof}
(1) The homomorphism exists because $W_E(x_0,y_0)=0$. The ideal of $K[x,y]$ that is generated by $x-x_0$ and $y-y_0$ is the kernel of the evaluation at $(x_0,y_0)$, and it contains $W_E$. So $I_P$ is the kernel of $K[E]\to K$. Let $y_0'=-y_0-a_1x_0-a_3$, so that $-P=(x_0,y_0')$. The image of $I_P$ under $h\mapsto\overline h$ is generated by $x-x_0$ and

$$
\overline y-y_0=-(y-y_0')-a_1(x-x_0) .
$$

So it is $I_{-P}$.

(2) As in the proof of {prf:ref}`prop-weierstrass-coordinate-ring`(2) we have $y_0+y_0'=-(a_1x_0+a_3)$ and $y_0y_0'=-f(x_0)$. So in $K[E]$

$$
\begin{aligned}
(y-y_0)(y-y_0')&=y^2+(a_1x_0+a_3)y-f(x_0)\\
&=f(x)-f(x_0)-a_1(x-x_0)y=(x-x_0)\,g
\end{aligned}
$$

with $g=x^2+x_0x+x_0^2+a_2(x+x_0)+a_4-a_1y$. The product $I_PI_{-P}$ is generated by $(x-x_0)^2$, $(x-x_0)(y-y_0)$, $(x-x_0)(y-y_0')$, and $(x-x_0)g$. So it is $(x-x_0)J$ with the ideal

$$
J=(x-x_0,\ y-y_0,\ y-y_0',\ g) .
$$

It contains the maximal ideal $I_P$. If $J\neq K[E]$, then $J=I_P$, and the values of $y-y_0'$ and of $g$ at $P$ are $0$. These values are $y_0-y_0'=W_y(x_0,y_0)$ and $3x_0^2+2a_2x_0+a_4-a_1y_0=-W_x(x_0,y_0)$. So $P$ is singular, which contradicts the assumption. Hence $J=K[E]$.

(3) Let $y_i=\ell(x_i)$, so that $P_i=(x_i,y_i)$ for $i=1,2,3$. Since $\ell-y_i$ is a multiple of $x-x_i$, we have $I_{P_i}=(x-x_i,\,y-\ell)$. Moreover

$$
\begin{aligned}
(y-\ell)(\overline y-\ell)&=y\overline y-(y+\overline y)\ell+\ell^2=\ell^2+(a_1x+a_3)\ell-f\\
&=W_E(x,\ell(x))=-(x-x_1)(x-x_2)(x-x_3) .
\end{aligned}
$$

The product $I_{P_1}I_{P_2}I_{P_3}$ is generated by $(x-x_1)(x-x_2)(x-x_3)$, by the products $(x-x_i)(x-x_j)(y-\ell)$ for $i<j$, by the products $(x-x_i)(y-\ell)^2$, and by $(y-\ell)^3$. So it is $(y-\ell)J$, where the ideal $J$ is generated by $\overline y-\ell$, by the products $(x-x_i)(x-x_j)$ for $i<j$, by the products $(x-x_i)(y-\ell)$, and by $(y-\ell)^2$. Suppose that
$J\neq K[E]$. By {prf:ref}`cor-maximal-ideals-exist` there is a maximal ideal $M$ that contains $J$. Then $y-\ell\in M$ because $(y-\ell)^2\in M$. For each pair $i<j$ one of $x-x_i$ and $x-x_j$ belongs to $M$. So there are two indices $i<j$ with $x-x_i\in M$ and $x-x_j\in M$. Then $x_i-x_j\in M\cap K=0$. Let $a=x_i=x_j$ and $Q=P_i=P_j$. We have
$I_Q=(x-a,y-\ell)\subseteq M$, and hence $M=I_Q$. Since $y-\overline y=(y-\ell)-(\overline y-\ell)\in M$, the value of $y-\overline y=W_y$ at $Q$ is $0$. And $a$ is a multiple root of $W_E(x,\ell(x))$. So the derivative $W_x(Q)+\lambda W_y(Q)$ of this polynomial at $a$ is $0$, and $W_x(Q)=0$. Hence $Q$ is singular. But $P_1$, $P_2$, and $P_3$ are nonsingular, the last one by
{prf:ref}`lem-weierstrass-chord-tangent`(3). This contradiction shows that $J=K[E]$.

(4) First let $P$ be nonsingular, and suppose that $I_P=(h)$. By (1) $I_{-P}=(\overline h)$, and by (2) $(x-x_0)=(h\overline h)=(N(h))$. So $N(h)=c(x-x_0)$ with $c\in K^\times$, by {prf:ref}`prop-weierstrass-coordinate-ring`(4). This contradicts {prf:ref}`prop-weierstrass-coordinate-ring`(3), because the degree of a norm is not $1$. Now let $P$ be singular, and suppose that
$I_P=(h)$. Then the vector space $I_P/I_P^2$ over $K[E]/I_P=K$ is generated by the class of $h$. Let $\mathfrak m=(x-x_0,y-y_0)$ in $K[x,y]$. Since $W_E$ and its derivatives are zero at $P$, we have $W_E\in\mathfrak m^2$. So $I_P/I_P^2$ is isomorphic to $\mathfrak m/\mathfrak m^2$, which has the dimension $2$. This is a contradiction.
:::

## The group law

:::{prf:definition} Class group of an integral domain
:label: def-class-group-integral-domain

Let $A$ be an integral domain. By {prf:ref}`prop-invertible-ideals` the invertible fractional ideals of $A$ form an abelian group under multiplication, and the principal fractional ideals different from $0$ form a subgroup. The *class group* $\operatorname{Cl}(A)$ of $A$ is the quotient of the group of the invertible fractional ideals by this subgroup. We write
$[I]$ for the class of an invertible fractional ideal $I$.
:::

If $A$ is a Dedekind domain, then every nonzero fractional ideal is invertible, and $\operatorname{Cl}(A)$ is the ideal class group of {prf:ref}`def-ideal-class-group`. By {prf:ref}`lem-weierstrass-point-ideals`(2) the ideal $I_P$ is invertible for every affine point $P\in E_{\mathrm{ns}}(K)$, with the inverse $(x-x_0)^{-1}I_{-P}$.

:::{prf:theorem} Group law
:label: thm-weierstrass-group-law

The set $E_{\mathrm{ns}}(K)$ with the addition of {prf:ref}`def-weierstrass-addition` is an abelian group. Its neutral element is $O$, and the inverse of $P$ is $-P$. The map

$$
\kappa\colon E_{\mathrm{ns}}(K)\to\operatorname{Cl}(K[E]),\qquad\kappa(O)=1,\quad\kappa(P)=[I_P]\text{ for affine points }P,
$$

is an injective homomorphism of groups. In particular the set $E(K)$ of the points of an elliptic curve over $K$ is an abelian group.
:::

:::{prf:proof}
We show first that $\kappa(P+Q)=\kappa(P)\kappa(Q)$ for all $P,Q\in E_{\mathrm{ns}}(K)$. This is clear if $P=O$ or $Q=O$. For an affine point $P$ we have $\kappa(P)\kappa(-P)=[(x-x_0)]=1$ by {prf:ref}`lem-weierstrass-point-ideals`(2). So the claim holds for $Q=-P$, and $\kappa(-P)=\kappa(P)^{-1}$. Now let $P$ and $Q$ be affine points with $Q\neq-P$, and let
$P_3=(x_3,\ell(x_3))$ as in {prf:ref}`def-weierstrass-addition`(3). By {prf:ref}`lem-weierstrass-point-ideals`(3) $\kappa(P)\kappa(Q)\kappa(P_3)=1$. Hence $\kappa(P)\kappa(Q)=\kappa(P_3)^{-1}=\kappa(-P_3)=\kappa(P+Q)$.

Next we show that $\kappa$ is injective. Let $\kappa(P)=\kappa(Q)$. Then $\kappa(P+(-Q))=\kappa(P)\kappa(Q)^{-1}=1$. An affine point $R$ of $E_{\mathrm{ns}}(K)$ has $\kappa(R)\neq1$: otherwise $I_R=hK[E]$ with an element $h$ of the field of fractions of $K[E]$. Then $h\in I_R\subseteq K[E]$, and $I_R$ is a principal ideal, which contradicts {prf:ref}`lem-weierstrass-point-ideals`(4). So
$P+(-Q)=O$. By {prf:ref}`def-weierstrass-addition` this gives $-Q=-P$, and hence $P=Q$.

For $P,Q,R\in E_{\mathrm{ns}}(K)$ both $(P+Q)+R$ and $P+(Q+R)$ have the image $\kappa(P)\kappa(Q)\kappa(R)$ under $\kappa$. Since $\kappa$ is injective, they are equal. So the addition is associative. The other axioms follow from {prf:ref}`def-weierstrass-addition`. If $E$ is an elliptic curve, then $E_{\mathrm{ns}}(K)=E(K)$ by {prf:ref}`thm-weierstrass-singular-point`(1).
:::

The group law can be described by the lines of the projective plane.

:::{prf:definition} Intersection with a line
:label: def-weierstrass-line-intersection

Let $\Lambda$ be a line of the projective plane over $K$, and let $P$, $Q$, and $R$ be points of $\Lambda$, which need not be different. In two homogeneous coordinates of $\Lambda$ the restriction of the polynomial $F_E$ to $\Lambda$ is $0$ or a homogeneous polynomial of degree $3$. We say that $\Lambda$ *meets $E$ in $P$, $Q$, and $R$, counted
with multiplicities*, if this polynomial is the product of a constant different from $0$ and three linear forms whose zeros are $P$, $Q$, and $R$. This condition does not depend on the choice of the coordinates.
:::

If $\Lambda$ meets $E$ in $P$, $Q$, and $R$, counted with multiplicities, then these are points of $E(K)$, and $\Lambda$ contains no other point of $E(K)$.

:::{prf:corollary} The group law and lines
:label: cor-weierstrass-collinear

Let $P,Q,R\in E_{\mathrm{ns}}(K)$. Then $P+Q+R=O$ if and only if there is a line of the projective plane over $K$ that meets $E$ in $P$, $Q$, and $R$, counted with multiplicities.
:::

:::{prf:proof}
There are three kinds of lines. The line $Z=0$ meets $E$ three times in $O$, since $F_E(X,Y,0)=-X^3$. On the line $X=x_0Z$ we use the coordinates $Y$ and $Z$. Here $F_E(x_0Z,Y,Z)$ is the product of $Z$ and the homogeneous form of $W_E(x_0,Y)$. So if the line contains an affine point $P$ of $E(K)$, then it meets $E$ in $O$, $P$, and $-P$ by
{prf:ref}`lem-weierstrass-negation`(2). A line $Y=\lambda X+\nu Z$ does not contain $O$. With $\ell=\lambda x+\nu$ the restriction of $F_E$ to it is the homogeneous form of $W_E(x,\ell(x))$, whose coefficient of $X^3$ is $-1$. So if this line meets $E$ in $P$, $Q$, and $R$, then these are affine points $(x_i,\ell(x_i))$ with $W_E(x,\ell(x))=-(x-x_1)(x-x_2)(x-x_3)$.

If $P+Q+R=O$, then there is such a line. If one of the points is $O$, then the other two are $S$ and $-S$ for some $S$, and we take the line $X=x_0Z$ for $S=(x_0,y_0)$ and the line $Z=0$ for $S=O$. Otherwise $P+Q=-R$ is an affine point, so $Q\neq-P$, and {prf:ref}`def-weierstrass-addition` shows that $R=(x_3,\ell(x_3))$ for the line of
{prf:ref}`lem-weierstrass-chord-tangent`.

Conversely let a line meet $E$ in $P$, $Q$, and $R$. For the first two kinds of lines the sum is $O$. Let the line be of the third kind, and let $P=(x_1,\ell(x_1))$, $Q=(x_2,\ell(x_2))$, and $R=(x_3,\ell(x_3))$ with $W_E(x,\ell(x))=-(x-x_1)(x-x_2)(x-x_3)$. If $x_1\neq x_2$, then $Q\neq-P$, and $\lambda$ is the number of {prf:ref}`lem-weierstrass-chord-tangent`. If $x_1=x_2$, then
$P=Q$, and $x_1$ is a multiple root. So $W_x(P)+\lambda W_y(P)=0$. Since $P$ is nonsingular, $W_y(P)\neq0$. So $P\neq-P$, and $\lambda=-W_x(P)/W_y(P)$ is again the number of the lemma. In both cases $x_3$ is the number of the lemma, by its second part. Hence $P+Q=-R$.
:::

:::{prf:corollary} Extensions of the field and changes of variables
:label: cor-weierstrass-group-functorial

1. If $L$ is an extension field of $K$, then $E_{\mathrm{ns}}(K)$ is a subgroup of $E_{\mathrm{ns}}(L)$.
1. If $\tau$ is an admissible change of variables over $K$, then the bijection $\tau\colon E^\tau(K)\to E(K)$ of {prf:ref}`prop-weierstrass-change-group`(3) gives an isomorphism of groups $E^\tau_{\mathrm{ns}}(K)\to E_{\mathrm{ns}}(K)$.
1. If $E$ is an elliptic curve, then the group $\operatorname{Aut}_K(E)$ of {prf:ref}`def-elliptic-curve-automorphism` acts on $E(K)$ by automorphisms of groups, and $\iota$ acts by $P\mapsto-P$.

:::

:::{prf:proof}
(1) The sum of two points of $E_{\mathrm{ns}}(K)$ is defined by the same formulas over $K$ and over $L$.

(2) The map $\tau$ comes from a bijective linear map $T$ of $K^3$ with $F_E\circ T=u^6F_{E^\tau}$, and it maps $O$ to $O$ and nonsingular points to nonsingular points. So $T$ maps lines to lines, and a line $\Lambda$ meets $E^\tau$ in $P$, $Q$, and $R$ if and only if $T(\Lambda)$ meets $E$ in $\tau(P)$, $\tau(Q)$, and $\tau(R)$, counted with multiplicities. By
{prf:ref}`cor-weierstrass-collinear` $P+Q+R=O$ if and only if $\tau(P)+\tau(Q)+\tau(R)=O$. For $R=O$ this gives $\tau(-P)=-\tau(P)$, and then for $R=-(P+Q)$ it gives $\tau(P+Q)=\tau(P)+\tau(Q)$.

(3) This is (2) for $E^\tau=E$. The composition of the maps is the product in $\operatorname{Aut}_K(E)$ by {prf:ref}`prop-weierstrass-change-group`(1).
:::

:::{prf:theorem} The points and the class group
:label: thm-weierstrass-class-group

The map $\kappa$ of {prf:ref}`thm-weierstrass-group-law` is an isomorphism from the group $E_{\mathrm{ns}}(K)$ onto the class group $\operatorname{Cl}(K[E])$.
:::

:::{prf:proof}
Let $A=K[E]$. By {prf:ref}`thm-weierstrass-group-law` it remains to show that $\kappa$ is
surjective. For a given class we shall find an ideal $J$ in the inverse class such that $A/J$ has
at most the dimension $1$ over $K$. Such an ideal is $A$ itself or the ideal of a point. The steps
(a) and (b) prepare the calculation of this dimension, and the step (c) carries it out. All
dimensions are dimensions of vector spaces over $K$.

(a) *Let $h\in A$, $h\neq0$, and let $e$ be the degree of $N(h)$. Then $\dim A/hA=e$.* The elements $x^i$ and $x^iy$ with $i\geq0$ form a basis of $A$. The degrees of their norms are $2i$ and $2i+3$. These are the numbers $0,2,3,4,\dots$, and each of them occurs once. For $m\geq1$ let $V_m$ be the set of the $g\in A$ such that $g=0$ or the degree
of $N(g)$ is at most $m$. By
{prf:ref}`prop-weierstrass-coordinate-ring`(3) it is the subspace that is spanned by the basis elements with a norm of degree at most $m$. So $\dim V_m=m$. The norm is multiplicative, and so $hV_m=V_{m+e}\cap hA$. This space has the dimension $m$, because the multiplication by $h$ is injective. Hence the image of $V_{m+e}$ in $A/hA$ has the
dimension $(m+e)-m=e$, for every $m$. These images form an increasing sequence with the union $A/hA$. So $\dim A/hA=e$.

(b) *Let $I$ and $J$ be ideals of $A$, let $I$ be invertible, and let $\dim A/J$ be finite. Then $\dim I/IJ=\dim A/J$.* Since $\dim A/J$ is finite, there is a sequence of ideals $A=J_0\supset J_1\supset\dots\supset J_k=J$ such that $J_{i-1}\neq J_i$ and there is no ideal strictly between $J_{i-1}$ and $J_i$, for $i=1,\dots,k$. So $J_{i-1}/J_i$ is a
simple $A$-module, and it is isomorphic to
$A/M_i$ for a maximal ideal $M_i$ with $M_iJ_{i-1}\subseteq J_i$. The multiplication by $I$ is a bijection of the set of the fractional ideals of $A$ onto itself, and it respects inclusions in both directions, since its inverse is the multiplication by $I^{-1}$. In particular, an ideal strictly between $IJ_i$ and $IJ_{i-1}$ would give, on multiplication by $I^{-1}$, an ideal strictly between $J_i$ and $J_{i-1}$. Thus $IJ_{i-1}/IJ_i$ is also a simple $A$-module. It is annihilated by $M_i$, and hence
it is isomorphic to $A/M_i$. So $J_{i-1}/J_i$ and $IJ_{i-1}/IJ_i$ have the same dimension. We add these dimensions for $i=1,\dots,k$. The sum is $\dim A/J$ for the first modules and $\dim I/IJ$ for the second ones.

(c) Every class in $\operatorname{Cl}(A)$ contains an invertible ideal $I$ of $A$, because we can multiply a fractional ideal by a common denominator. The ideal $I$ contains a principal ideal different from $0$, and so the dimension $n$ of $A/I$ is finite by (a). Since $\dim V_{n+1}=n+1$ is larger than $n$, there is an element $h\neq0$ in
$I\cap V_{n+1}$. By (a) $\dim A/hA\leq n+1$. By
{prf:ref}`prop-invertible-ideals`(3) and (4) $hA=IJ$ with an invertible ideal $J$ of $A$. Since $hA\subseteq J$, the dimension of $A/J$ is finite, and (b) gives

$$
\dim A/J=\dim I/hA=\dim A/hA-\dim A/I\leq1 .
$$

If $J=A$, then $I=hA$ and $[I]=1=\kappa(O)$. Otherwise $A/J$ has dimension $1$ over $K$, so the map $K\to A/J$ sending $1$ to $1+J$ is an isomorphism of $K$-algebras. Let $x_0$ and $y_0$ be the images of $x$ and $y$ in $K$. Then $Q=(x_0,y_0)$ is an affine point of $E(K)$ and $J=I_Q$, by {prf:ref}`lem-weierstrass-point-ideals`(1). By (b), with $J$ in the place of $I$, we have $\dim J/J^2=1$. If $Q$ were singular, we would have $\dim J/J^2=2$, by the
proof of {prf:ref}`lem-weierstrass-point-ideals`(4). So $Q$ is nonsingular, and $[I]=[J]^{-1}=\kappa(Q)^{-1}=\kappa(-Q)$. In both cases the class of $I$ is a value of $\kappa$.
:::

## Singular curves

Let $E$ be a Weierstrass equation over $K$ with $\Delta=0$ whose singular point $S=(x_0,y_0)$ belongs to $E(K)$. By {prf:ref}`def-weierstrass-node-cusp` the equation $E$ can be written as

$$
\bigl(y-y_0-\alpha(x-x_0)\bigr)\bigl(y-y_0-\beta(x-x_0)\bigr)=(x-x_0)^3
$$

with $\alpha,\beta\in\overline K$, where $\overline K$ is an algebraic closure of $K$. The elements $\alpha$ and $\beta$ are the slopes of the tangents at $S$. They are the roots of the polynomial $T^2+a_1T-(a_2+3x_0)\in K[T]$. For a cusp $\alpha=\beta$, and then $\alpha\in K$ if the characteristic of $K$ is not $2$ or if $K$ is perfect. In general this does not hold: over the field $\mathbb{F}_2(t)$ of rational functions the equation $y^2=x^3+tx^2$ has the cusp $(0,0)$, and $\alpha$ is the square root of $t$. The next theorem does not treat a cusp with $\alpha\notin K$.

:::{prf:theorem} The groups of the singular curves
:label: thm-singular-cubic-group

Let $E$ be a Weierstrass equation over $K$ with $\Delta=0$ whose singular point $S=(x_0,y_0)$ belongs to $E(K)$. Let $\overline K$ be an algebraic closure of $K$, let $\alpha,\beta\in\overline K$ be the slopes of the tangents of $E$ at $S$, as in {prf:ref}`def-weierstrass-node-cusp`, and let $\xi=y-y_0-\alpha(x-x_0)$ and $\eta=y-y_0-\beta(x-x_0)$.

1. If $S$ is a cusp and $\alpha\in K$, then an isomorphism from $E_{\mathrm{ns}}(K)$ onto the additive group of $K$ is given by

   $$
   O\mapsto0,\qquad(x,y)\mapsto\frac{x-x_0}{\xi} .
   $$

1. If $S$ is a node and $\alpha,\beta\in K$, then an isomorphism from $E_{\mathrm{ns}}(K)$ onto the multiplicative group $K^\times$ is given by

   $$
   O\mapsto1,\qquad(x,y)\mapsto\frac\eta\xi .
   $$

1. If $S$ is a node and $\alpha\notin K$, then $L=K(\alpha)$ is a separable extension of $K$ of degree $2$, and the map in (2) gives an isomorphism from $E_{\mathrm{ns}}(K)$ onto the group of the $v\in L^\times$ with $v\,\sigma(v)=1$, where $\sigma$ is the automorphism of $L/K$ that is not the identity.
1. If $K$ is a finite field with $q$ elements, then $E_{\mathrm{ns}}(K)$ has $q$ elements in the case (1), $q-1$ elements in the case (2), and $q+1$ elements in the case (3).

:::

:::{prf:proof}
First let $\alpha\in K$. Then also $\beta\in K$, because $\alpha+\beta=-a_1$. Let $c=\alpha-\beta$. The change of variables $(1,x_0,\alpha,y_0)$ takes $E$ to the equation

$$
y(y+cx)=x^3 ,
$$

and in the new variables $\xi=y$ and $\eta=y+cx$. By {prf:ref}`cor-weierstrass-group-functorial`(2) we may assume that this is the equation $E$. Its singular point is $S=(0,0)$. If $(x,y)\neq S$ is an affine point of $E(K)$, then $y\neq0$ and $y+cx\neq0$, since otherwise $x=0$ and then $y=0$. For $w=x/y$ we have $1+cw=(y+cx)/y\neq0$, and the equation gives $1+cw=w^3y$. So

$$
w\neq0,\qquad y=\frac{1+cw}{w^3},\qquad x=\frac{1+cw}{w^2} .
$$

Conversely these formulas give an affine point different from $S$ for every $w\neq0$ in $K$ with $1+cw\neq0$. We put $w(O)=0$. So $w$ is a bijection from $E_{\mathrm{ns}}(K)$ onto the set of the $w\in K$ with $1+cw\neq0$. In (1) we have $c=0$, and the map of the theorem is $w$. In (2) we have $c\neq0$, and the map is $v=1+cw$. So both maps are bijective, and they map $O$ to the
neutral element.

Let a line $\Lambda$ meet $E$ in the points $P_1$, $P_2$, and $P_3$ of $E_{\mathrm{ns}}(K)$, counted with multiplicities. Then $S\notin\Lambda$, and $\Lambda$ has an equation $mX+nY+kZ=0$ with $k\neq0$. We use $X$ and $Y$ as coordinates of $\Lambda$. The restriction of $F_E=Y(Y+cX)Z-X^3$ to $\Lambda$ is $-k^{-1}G$ with

$$
G(X,Y)=kX^3+(mX+nY)\,Y\,(Y+cX) .
$$

Since $G(1,0)=k\neq0$, the coordinate $Y$ of the points $P_i$ is not zero, and $w(P_i)$ is the quotient of the coordinates $X$ and $Y$ of $P_i$. So

$$
kw^3+(mw+n)(1+cw)=k\,(w-w(P_1))(w-w(P_2))(w-w(P_3)) .
$$

If $c=0$, then the coefficient of $w^2$ is $0$, and $w(P_1)+w(P_2)+w(P_3)=0$. If $c\neq0$, we insert $w=(v-1)/c$ and multiply by $c^3/k$. The result has the form $(v-1)^3+vg(v)$ with a polynomial $g$ of degree at most $1$, and it is equal to $(v-v(P_1))(v-v(P_2))(v-v(P_3))$. For $v=0$ we get $v(P_1)v(P_2)v(P_3)=1$. By
{prf:ref}`cor-weierstrass-collinear` this shows for both maps $\varphi$ that $\varphi(P_1)$, $\varphi(P_2)$, and $\varphi(P_3)$ have the neutral element as sum or product if $P_1+P_2+P_3=O$. As in the proof of {prf:ref}`cor-weierstrass-group-functorial`(2) it follows that $\varphi$ is a homomorphism. This proves (1) and (2).

(3) Since $\alpha\neq\beta$, the polynomial $T^2+a_1T-(a_2+3x_0)$ is irreducible and separable over $K$. So $L/K$ is separable of degree $2$, and $\sigma$ exchanges $\alpha$ and $\beta$. By (2) we have an isomorphism $\varphi\colon E_{\mathrm{ns}}(L)\to L^\times$. Let $\sigma$ act on the coordinates of the points. For an affine point $P=(x,y)$ in $E_{\mathrm{ns}}(L)$ we obtain

$$
\sigma(\varphi(P))=\frac{\sigma(y)-y_0-\alpha(\sigma(x)-x_0)}{\sigma(y)-y_0-\beta(\sigma(x)-x_0)}=\varphi(\sigma(P))^{-1} .
$$

The point $P$ belongs to $E_{\mathrm{ns}}(K)$ if and only if $\sigma(P)=P$, and this holds if and only if $\varphi(P)\,\sigma(\varphi(P))=1$. So $\varphi$ maps the subgroup $E_{\mathrm{ns}}(K)$ onto the given group.

(4) The first two statements are clear. In the case (3) $L$ has $q^2$ elements. The map $x\mapsto x^q$ is an automorphism of $L/K$ by {prf:ref}`thm-finite-field-order`(3), and it is not the identity, since $X^q-X$ has at most $q$ roots. So $\sigma(v)=v^q$. By {prf:ref}`thm-finite-field-order`(2) the polynomial $X^{q^2-1}-1$ has $q^2-1$ different roots in $L$. The polynomial $X^{q+1}-1$ divides
it. So there are exactly $q+1$ elements $v\in L$ with $v\,\sigma(v)=v^{q+1}=1$.
:::

:::{prf:example} Sums of points
:label: ex-weierstrass-group-law

(1) Let $E$ be the elliptic curve $y^2+y=x^3-x$ over $\mathbb{Q}$ and $P=(0,0)$. Here $-(x,y)=(x,-y-1)$. The tangent at $P$ is $y=-x$, and $W_E(x,-x)=x^2-x^3$. So $x_3=1$ and $2P=-(1,-1)=(1,0)$. The line through $P$ and $2P$ is $y=0$. It meets the curve also in $(-1,0)$, and hence $3P=(-1,-1)$. In this way we get

$$
\begin{gathered}
4P=(2,-3),\qquad5P=(\tfrac14,-\tfrac58),\qquad6P=(6,14),\\
7P=(-\tfrac59,\tfrac8{27}),\qquad8P=(\tfrac{21}{25},-\tfrac{69}{125}) .
\end{gathered}
$$

(2) On the elliptic curve $y^2=x^3+17$ over $\mathbb{Q}$ let $P=(-2,3)$ and $Q=(-1,4)$. The line through $P$ and $Q$ has the slope $\lambda=1$, and $x_3=1+2+1=4$. So $P+Q=(4,-9)$. The slope of the tangent at $P$ is $12/6=2$, and the first coordinate of $2P$ is $4+4=8$. So $2P=(8,-23)$. The line through $P$ and $-Q=(-1,-4)$ has the slope $-7$, and $P-Q=(52,375)$.

(3) Let $E$ be $y^2=x^3+x+1$ over $\mathbb{F}_5$. Here $\Delta=-16\cdot31\neq0$. For $x=0,1,2,3,4$ the right side is $1,3,1,1,4$, and the squares in $\mathbb{F}_5$ are $0,1,4$. So $E(\mathbb{F}_5)$ consists of $O$ and the eight points $(0,\pm1)$, $(2,\pm1)$, $(3,\pm1)$, and $(4,\pm2)$. For $P=(0,1)$ the multiples $P,2P,\dots,8P$ are

$$
(0,1),\ (4,2),\ (2,1),\ (3,4),\ (3,1),\ (2,4),\ (4,3),\ (0,4) .
$$

So $9P=O$, and $E(\mathbb{F}_5)$ is a cyclic group of order $9$.

(4) Let $E$ be $y^2+y=x^3+x$ over $\mathbb{F}_2$. Here $\Delta=-91\neq0$ in $\mathbb{F}_2$. The points are $O$ and the four elements of $\mathbb{F}_2^2$, and for $P=(0,0)$ the multiples are $P=(0,0)$, $2P=(1,0)$, $3P=(1,1)$, $4P=(0,1)$, and $5P=O$. So $E(\mathbb{F}_2)$ is a cyclic group of order $5$.

(5) The curve $y^2=x^3$ has a cusp with $\alpha=\beta=0$. So $(x,y)\mapsto x/y$ is an isomorphism from $E_{\mathrm{ns}}(K)$ onto the additive group of $K$, for every field $K$. The curve $y^2+xy=x^3$ has a node with $\alpha=0$ and $\beta=-1$, and $(x,y)\mapsto(y+x)/y$ is an isomorphism from $E_{\mathrm{ns}}(K)$ onto $K^\times$, for every field $K$.

(6) Over $\mathbb{F}_{37}$ the equation $y^2+y=x^3-x$ has the node $(5,18)$, by {prf:ref}`ex-weierstrass-equations`(1). The slopes of the tangents are the roots of $T^2-15$. Since $15$ is not a square in $\mathbb{F}_{37}$, there are $38$ nonsingular points over $\mathbb{F}_{37}$, by {prf:ref}`thm-singular-cubic-group`(4).
:::

% history

The construction by chords and tangents, the formulas for the sum in the general Weierstrass
equation, and the maps for the singular curves are in the survey of Tate (Section 2, pp. 181–182
of {cite}`Tate1974`). Diamond and Shurman also give the formulas in this generality (Section 8.1,
pp. 312–313 of {cite}`DiamondShurman2005`). Tate derives the group law from the linear equivalence
of divisors (Section 2, (8), p. 181 of {cite}`Tate1974`). The books of Milne and of Bombieri and
Gubler prove it in the same way with the Riemann–Roch theorem (Chapter I, Section 3, p. 27 of
{cite}`Milne2006`; Section 8.3.2, pp. 240–241 of {cite}`BombieriGubler2006`), and Milne also
sketches a proof with nine points of intersection of cubic curves (Chapter I, Section 3, pp. 27–29
of {cite}`Milne2006`). He reports, after Schappacher, that Weil was perhaps the first to make
systematic use of the group structure, in his papers of the 1920s, while earlier authors worked
with the third point of intersection (Chapter I, Section 3, p. 29 of {cite}`Milne2006`).

The proof of the associative law on this page is that of Angdinata and Xu, who also formalised it
in Lean {cite:p}`AngdinataXu2023`. They write that its main idea was inspired by an online post of
Buzzard and by an answer of Chapman on MathOverflow, and that the use of the norm for the
injectivity goes back to an exercise in the book of Hartshorne (Section 3, p. 6:9, and Remark 15,
p. 6:13 of {cite}`AngdinataXu2023`). The proof of {prf:ref}`lem-weierstrass-point-ideals`(3) on
this page argues with maximal ideals instead of explicit identities, and the proof of part (4) for a nonsingular point
follows their Remark 18. They mention that the class group of the coordinate ring is its Picard
group (Remark 9, p. 6:10 of {cite}`AngdinataXu2023`). The proof of
{prf:ref}`thm-weierstrass-class-group` was written for this page. The statement of its step (a) is
a lemma of Angdinata and Xu, who prove it in another way, with the Smith normal form of a matrix
(Lemma 16, p. 6:14 of {cite}`AngdinataXu2023`).

Tate states the isomorphisms (1), (2), and (3) of {prf:ref}`thm-singular-cubic-group` (Section 2,
p. 182 of {cite}`Tate1974`). For a cusp he assumes only that the singular point belongs to $E(K)$.
The theorem requires also that $\alpha\in K$, because otherwise the map does not take its values
in $K$: in the example before the theorem the image of the point $(t,0)$ is $1/\alpha$. Milne
treats the equations $y^2=x^3$ and $y^2=x^3+cx^2$ over a perfect field of characteristic different
from $2$ (Chapter II, Section 3, pp. 56–58 of {cite}`Milne2006`). Diamond and Shurman state (1)
and (2) for the points over an algebraic closure, and they refer to a book of Silverman for the
proof (Section 8.1, p. 314 of {cite}`DiamondShurman2005`). The parametrisation of the curve with a
cusp in the proof of {prf:ref}`thm-singular-cubic-group` is the one that Milne uses (Chapter II,
Section 3, p. 57 of {cite}`Milne2006`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the formulas for the sum are in the file `Affine/Formula.lean` of the folder `AlgebraicGeometry/EllipticCurve`, and the group law is in `Affine/Point.lean` (both by David Kurniadi Angdinata), with the proof that is described in the paper of Angdinata and Xu. There the type of the points contains
only the nonsingular points, and the equation is an arbitrary Weierstrass equation over a field. The slope of a line is defined for all pairs of points, and it is $0$ if the line is vertical.

The theorems on the class group and on the singular curves were not found in Mathlib at this commit. They are in Tau Ceti, in the subfolder `Affine/Point` of its folder with the same name: the first one is in `ToClass.lean` (by Chris Birkbeck and the Tau Ceti contributors), and the isomorphisms (1) and (2) of {prf:ref}`thm-singular-cubic-group` are in `Singular.lean` (by the
Tau Ceti contributors).
