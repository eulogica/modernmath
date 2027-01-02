(sec-division-polynomials-elliptic-curve)=
# Division polynomials of a Weierstrass equation

The division polynomials of a Weierstrass equation describe the multiplication by an integer $n\geq1$ in the group of its nonsingular points. They form a sequence $\psi_0=0$, $\psi_1=1$, $\psi_2$, $\psi_3,\dots$ of polynomials in $x$ and $y$ that is computed by a recursion, and their coefficients are integral polynomials in the coefficients of the
equation. An affine point $(x_0,y_0)$ of the group is annihilated by $n$ if and only if $\psi_n(x_0,y_0)=0$, and otherwise the first coordinate of the point $n(x_0,y_0)$ is $x_0-\psi_{n+1}\psi_{n-1}/\psi_n^2$, evaluated at $(x_0,y_0)$. For example, the equation $y^2=x^3+Ax+B$ has $\psi_2=2y$ and $\psi_3=3x^4+6Ax^2+12Bx-A^2$. So an affine point
$(x_0,y_0)$ of the group has the order $3$ if and only if $x_0$ is a root of $\psi_3$.

This page contains

- the first coordinates of $P+Q$, $P-Q$, and $2P$ as functions of the first coordinates of $P$ and $Q$ ({prf:ref}`lem-weierstrass-first-coordinates`);
- the division polynomials $\psi_n$ and the polynomials $\varphi_n$ ({prf:ref}`def-division-polynomials`), with their degree bounds and coefficients at those bounds ({prf:ref}`prop-division-polynomials-degree`);
- the general equation and its generic point ({prf:ref}`def-weierstrass-generic-point`), the transfer of identities from it to all Weierstrass equations ({prf:ref}`lem-weierstrass-generic-transfer`), and the multiples of the generic point ({prf:ref}`lem-generic-point-multiples`);
- the relations between the division polynomials ({prf:ref}`thm-division-polynomials-relations` and {prf:ref}`cor-division-polynomials-doubling`);
- the theorem on the multiples of a point ({prf:ref}`thm-division-polynomials-multiples`), and its consequence that $\varphi_n$ and $\psi_n^2$ are relatively prime ({prf:ref}`cor-division-polynomials-coprime`);
- examples ({prf:ref}`ex-division-polynomials`).

**Conventions.** Rings are commutative with an identity element. On this page $R$ is a ring, $K$ is a field, and $E$ is a Weierstrass equation $y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6$ over $R$ or over $K$. The polynomial $W_E$ and the quantities $b_2$, $b_4$, $b_6$, and $b_8$ are those of
{prf:ref}`def-weierstrass-equation`. The group $E_{\mathrm{ns}}(K)$ of the nonsingular points and its neutral element $O$ are those of {prf:ref}`thm-weierstrass-group-law`. We do not assume that $\Delta\neq0$. We use the polynomials

$$
\begin{aligned}
D&=4x^3+b_2x^2+2b_4x+b_6,\\
G&=x^4-b_4x^2-2b_6x-b_8
\end{aligned}
$$

in $R[x]$. By {prf:ref}`lem-weierstrass-quantities`(2)

$$
(2y+a_1x+a_3)^2=D+4W_E .
$$ (eq-division-polynomials-psi-two)

## First coordinates

The next lemma expresses the sum and the product of the first coordinates of $P+Q$ and $P-Q$ by the first coordinates of $P$ and $Q$. That the polynomial $H$ in its second part is symmetric is the main point in the proof of the relations between the division polynomials below.

:::{prf:lemma} First coordinates of sums
:label: lem-weierstrass-first-coordinates

Let $E$ be a Weierstrass equation over $K$, and let $P=(x_1,y_1)$ and $Q=(x_2,y_2)$ be affine points in $E_{\mathrm{ns}}(K)$.

1. If $x_1\neq x_2$, then the points $P+Q$ and $P-Q$ are affine. Let $x_+$ and $x_-$ be their first coordinates. Then

   $$
   \begin{aligned}
   (x_1-x_2)^2(x_++x_-)&=2x_1x_2(x_1+x_2)+b_2x_1x_2\\
   &\quad+b_4(x_1+x_2)+b_6,\\
   (x_1-x_2)^2x_+x_-&=x_1^2x_2^2-b_4x_1x_2-b_6(x_1+x_2)-b_8 .
   \end{aligned}
   $$

1. Let $H\in\mathbb{Z}[b_2,b_4,b_6,b_8][X_1,X_2,X_3]$ be the polynomial

   $$
   \begin{aligned}
   H={}&X_1^2X_2^2+X_1^2X_3^2+X_2^2X_3^2\\
   &-2X_1X_2X_3(X_1+X_2+X_3)-b_2X_1X_2X_3\\
   &-b_4(X_1X_2+X_1X_3+X_2X_3)\\
   &-b_6(X_1+X_2+X_3)-b_8 ,
   \end{aligned}
   $$

   which is symmetric in $X_1$, $X_2$, and $X_3$. If $x_1\neq x_2$, then for every $c\in K$

   $$
   (x_1-x_2)^2(x_+-c)(x_--c)=H(x_1,x_2,c) .
   $$

1. We have $D(x_1)=W_y(P)^2$, where $W_x$ and $W_y$ are the partial derivatives of $W_E$. If $D(x_1)=0$, then $2P=O$ and $G(x_1)=W_x(P)^2\neq0$. If $D(x_1)\neq0$, then $2P$ is an affine point, and its first coordinate is $G(x_1)/D(x_1)$.
1. For all $c\in K$ we have $H(c,x_1,x_1)=G(x_1)-c\,D(x_1)$.

:::

:::{prf:proof}
(1) By {prf:ref}`lem-weierstrass-negation`(2) $Q\neq\pm P$. So $P+Q$ and $P-Q$ are affine points. Let $\eta_i=2y_i+a_1x_i+a_3$ and $e=x_1-x_2$. The point $-Q$ is $(x_2,y_2')$ with $y_2'=-y_2-a_1x_2-a_3$. By {prf:ref}`lem-weierstrass-chord-tangent`

$$
e^2x_+=(y_1-y_2)^2+a_1(y_1-y_2)e-(a_2+x_1+x_2)e^2 ,
$$

and for $x_-$ we replace $y_2$ by $y_2'$. We first prove the identities over a ring of indeterminates in which we can cancel $4$ and $16$. We then specialise the resulting identities, even in characteristic $2$. They are identities between rational functions in the numbers $a_1,a_2,a_3,x_1,x_2,y_1,y_2$. Indeed, $a_4$ and $a_6$ are determined by these numbers, since
$W_E(x_1,y_1)-W_E(x_2,y_2)=0$ is a linear equation for $a_4$ with the coefficient $-(x_1-x_2)$, and then $W_E(x_1,y_1)=0$ gives $a_6$. So it suffices to prove them if these numbers are indeterminates over $\mathbb{Z}$, in the ring $\mathbb{Z}[a_1,a_2,a_3,x_1,x_2,y_1,y_2,e^{-1}]$, because the homomorphisms from this ring to $K$ give all cases. In
this ring $2$ is not a zero divisor.

We have $2(y_1-y_2)+a_1e=\eta_1-\eta_2$ and $2(y_1-y_2')+a_1e=\eta_1+\eta_2$. So we multiply the formulas for $e^2x_+$ and $e^2x_-$ by $4$ and complete the squares. With $g=(b_2+4x_1+4x_2)\,e^2$ this gives

$$
4e^2x_+=(\eta_1-\eta_2)^2-g,\qquad4e^2x_-=(\eta_1+\eta_2)^2-g .
$$

By {eq}`eq-division-polynomials-psi-two` $\eta_i^2=D(x_i)$. The sum of the two equations is

$$
4e^2(x_++x_-)=2D(x_1)+2D(x_2)-2g .
$$

In $D(x_1)+D(x_2)-g$ the terms with the coefficient $4$ give $4(x_1+x_2)(x_1^2-x_1x_2+x_2^2)-4(x_1+x_2)(x_1-x_2)^2=4x_1x_2(x_1+x_2)$, and the terms with $b_2$ give $b_2(x_1^2+x_2^2)-b_2(x_1-x_2)^2=2b_2x_1x_2$. The other terms are $2b_4(x_1+x_2)$ and $2b_6$. We divide by $4$ and obtain the first formula. The product of the two equations is

$$
\begin{aligned}
16e^4x_+x_-&=(\eta_1^2-\eta_2^2)^2-2g(\eta_1^2+\eta_2^2)+g^2\\
&=(D(x_1)-D(x_2))^2-2g\,(D(x_1)+D(x_2))+g^2 .
\end{aligned}
$$

Here $D(x_1)-D(x_2)=e\,h$ with $h=4(x_1^2+x_1x_2+x_2^2)+b_2(x_1+x_2)+2b_4$. We divide by $e^2$ and get

$$
16e^2x_+x_-=h^2-(b_2+4x_1+4x_2)\bigl(2D(x_1)+2D(x_2)-g\bigr) .
$$

If we multiply out the right side and replace $b_2b_6-b_4^2$ by $4b_8$, we obtain $16$ times the right side of the second formula.

(2) The left side is $(x_1-x_2)^2c^2-c\,(x_1-x_2)^2(x_++x_-)+(x_1-x_2)^2x_+x_-$. If we insert the two formulas of (1), we obtain $H(x_1,x_2,c)$. The polynomial $H$ is symmetric by its form.

(3) The first equation is {eq}`eq-division-polynomials-psi-two` at the point $P$, where $W_E$ is
zero. We show next that at the point $P$

$$
G(x_1)=W_x^2-a_1W_xW_y-(a_2+2x_1)W_y^2 .
$$ (eq-division-polynomials-doubling)

Again it suffices to prove this if $a_1,a_2,a_3,a_4,x_1,y_1$ are indeterminates over $\mathbb{Z}$ and $a_6$ is given by $W_E(x_1,y_1)=0$. Four times the right side is $(2W_x-a_1W_y)^2-(b_2+8x_1)W_y^2$. Here $2W_x-a_1W_y=-(6x_1^2+b_2x_1+b_4)$ and $W_y^2=D(x_1)$. So it is

$$
\begin{aligned}
(6x_1^2+b_2x_1+b_4)^2&-(b_2+8x_1)(4x_1^3+b_2x_1^2+2b_4x_1+b_6)\\
&=4x_1^4-4b_4x_1^2-8b_6x_1+b_4^2-b_2b_6=4G(x_1) .
\end{aligned}
$$

If $D(x_1)=0$, then $W_y(P)=0$. So $P=-P$ by {prf:ref}`lem-weierstrass-negation`(3), that is, $2P=O$. Moreover $G(x_1)=W_x(P)^2$, and this is not zero because $P$ is nonsingular. If $D(x_1)\neq0$, then $P\neq-P$, and by {prf:ref}`lem-weierstrass-chord-tangent` with $\lambda=-W_x/W_y$ the first coordinate of $2P$ is $\lambda^2+a_1\lambda-a_2-2x_1$. This is the right side of
{eq}`eq-division-polynomials-doubling` divided by $W_y^2=D(x_1)$.

(4) This follows by inserting $X_1=c$ and $X_2=X_3=x_1$ in $H$.
:::

## Definition and degrees

:::{prf:definition} Division polynomials
:label: def-division-polynomials

Let $E$ be a Weierstrass equation over $R$. We define polynomials $p_n\in R[x]$ for $n\geq0$ by

$$
\begin{aligned}
p_0&=0,\qquad p_1=p_2=1,\\
p_3&=3x^4+b_2x^3+3b_4x^2+3b_6x+b_8,\\
p_4&=2x^6+b_2x^5+5b_4x^4+10b_6x^3+10b_8x^2+(b_2b_8-b_4b_6)x+(b_4b_8-b_6^2)
\end{aligned}
$$

and by the recursion

$$
\begin{aligned}
p_{2m}&=p_m\bigl(p_{m+2}\,p_{m-1}^2-p_{m-2}\,p_{m+1}^2\bigr)&&\text{for }m\geq3,\\
p_{2m+1}&=D^2\,p_{m+2}\,p_m^3-p_{m-1}\,p_{m+1}^3&&\text{for even }m\geq2,\\
p_{2m+1}&=p_{m+2}\,p_m^3-D^2\,p_{m-1}\,p_{m+1}^3&&\text{for odd }m\geq3 .
\end{aligned}
$$

The *$n$-th division polynomial* of $E$ is the polynomial $\psi_n\in R[x,y]$ with

$$
\psi_n=p_n\text{ for odd }n,\qquad\psi_n=(2y+a_1x+a_3)\,p_n\text{ for even }n .
$$

Moreover let $q_n,\varphi_n\in R[x]$ be the polynomials with

$$
\begin{aligned}
q_n&=p_n^2,&\varphi_n&=x\,p_n^2-D\,p_{n+1}p_{n-1}&&\text{for odd }n\geq1,\\
q_n&=D\,p_n^2,&\varphi_n&=x\,D\,p_n^2-p_{n+1}p_{n-1}&&\text{for even }n\geq2 .
\end{aligned}
$$

:::

In particular $\psi_1=1$, $\psi_2=2y+a_1x+a_3$, and $\psi_3=p_3$. By {eq}`eq-division-polynomials-psi-two` the polynomials $\psi_n^2-q_n$ and $x\psi_n^2-\psi_{n+1}\psi_{n-1}-\varphi_n$ are multiples of $W_E$ in $R[x,y]$. So in the ring $R[x,y]/(W_E)$ we have

$$
\psi_n^2=q_n\qquad\text{and}\qquad\varphi_n=x\psi_n^2-\psi_{n+1}\psi_{n-1} .
$$ (eq-division-polynomials-phi)

If $R\to S$ is a homomorphism of rings, then the polynomials that belong to the image of $E$ over $S$ are the images of the polynomials that belong to $E$.

:::{prf:proposition} Degrees and leading coefficients
:label: prop-division-polynomials-degree

Let $E$ be a Weierstrass equation over $R$, and let $n\geq1$.

1. If $n$ is odd, then the degree of $p_n$ is at most $(n^2-1)/2$, and the coefficient of $x^{(n^2-1)/2}$ is $n$. If $n$ is even, then the degree of $p_n$ is at most $(n^2-4)/2$, and the coefficient of $x^{(n^2-4)/2}$ is $n/2$.
1. The degree of $q_n$ is at most $n^2-1$, and the coefficient of $x^{n^2-1}$ is $n^2$.
1. The degree of $\varphi_n$ is at most $n^2$, and the coefficient of $x^{n^2}$ is $1$. In particular, if $1\neq0$ in $R$, then $\varphi_n$ is monic of degree $n^2$.

A degree bound allows the zero polynomial. Here $n$, $n/2$, and $n^2$ denote the images of these integers in $R$.
:::

:::{prf:proof}
(1) Let $d_n$ be the given bound of the degree, and let $l_n$ be the given coefficient. The claim is clear for $n\leq4$. Let $n\geq5$, and suppose that the claim holds for all smaller positive integers. The recursion for $p_n$ contains only polynomials $p_k$ with $1\leq k<n$. So it suffices to show that both terms of the recursion have at most the
degree $d_n$ and that the coefficient of $x^{d_n}$ in their difference is $l_n$. The polynomial $D^2$ has the degree at most $6$, and the coefficient of $x^6$ is $16$.

Let $n=2m+1$ with $m$ even. Then

$$
\begin{aligned}
6+d_{m+2}+3d_m&=6+\tfrac12\bigl((m+2)^2-4+3m^2-12\bigr)=2m^2+2m=d_n,\\
d_{m-1}+3d_{m+1}&=\tfrac12\bigl((m-1)^2-1+3(m+1)^2-3\bigr)=2m^2+2m=d_n .
\end{aligned}
$$

The coefficient of $x^{d_n}$ is $16\cdot\frac{m+2}2\cdot\bigl(\frac m2\bigr)^3-(m-1)(m+1)^3=(m+2)m^3-(m-1)(m+1)^3=2m+1$. If $m$ is odd, then in the same way both terms have the degree at most $2m^2+2m$, and the coefficient is $(m+2)m^3-16\cdot\frac{m-1}2\cdot\bigl(\frac{m+1}2\bigr)^3=2m+1$.

Let $n=2m$. If $m$ is even, then $d_m+d_{m+2}+2d_{m-1}=\frac12(m^2-4+(m+2)^2-4)+(m-1)^2-1=2m^2-2=d_n$, and also $d_m+d_{m-2}+2d_{m+1}=2m^2-2$. The coefficient is

$$
\tfrac m2\Bigl(\tfrac{m+2}2(m-1)^2-\tfrac{m-2}2(m+1)^2\Bigr)=\tfrac m2\cdot 2=m .
$$

The expression in parentheses is $2$ because $(m+2)(m-1)^2-(m-2)(m+1)^2=4$ in $\mathbb{Z}$. If $m$ is odd, then $d_m+d_{m+2}+2d_{m-1}=\frac12(m^2-1+(m+2)^2-1)+(m-1)^2-4=2m^2-2$, and also $d_m+d_{m-2}+2d_{m+1}=2m^2-2$. The coefficient is $m\bigl((m+2)\bigl(\frac{m-1}2\bigr)^2-(m-2)\bigl(\frac{m+1}2\bigr)^2\bigr)=m$ by the same calculation. All these numbers are integers, and the equations between them hold in $\mathbb{Z}$, and hence in $R$.

(2) If $n$ is odd, then $q_n=p_n^2$, and the claim is clear from (1). If $n$ is even, then
$q_n=D\,p_n^2$, and the claim follows from $3+2d_n=n^2-1$ and $4(n/2)^2=n^2$.

(3) For $n=1$ we have $\varphi_1=x$. Let $n\geq2$. By (2) the degree of $xq_n$ is at most $n^2$, and the coefficient of $x^{n^2}$ is $n^2$. From $xq_n$ we subtract a polynomial of at most the same degree, in which this coefficient is $n^2-1$, as we show now. If $n$ is odd and $n\geq3$, then $3+d_{n+1}+d_{n-1}=n^2$, and the coefficient of $x^{n^2}$
in $D\,p_{n+1}p_{n-1}$ is $4\cdot\frac{n+1}2\cdot\frac{n-1}2=n^2-1$. If $n$ is even, then $d_{n+1}+d_{n-1}=n^2$, and the coefficient of $x^{n^2}$ in $p_{n+1}p_{n-1}$ is $(n+1)(n-1)=n^2-1$. Thus the coefficient in $\varphi_n$ is $n^2-(n^2-1)=1$. This gives the exact degree when $1\neq0$ in $R$.
:::

## The generic point

:::{prf:definition} General equation and generic point
:label: def-weierstrass-generic-point

Let $\mathcal A$ be the polynomial ring $\mathbb{Z}[a_1,a_2,a_3,a_4,x,y]$ in six indeterminates, let

$$
a_6=y^2+a_1xy+a_3y-x^3-a_2x^2-a_4x\in\mathcal A,
$$

and let $\mathcal K$ be the field of fractions of $\mathcal A$. The *general Weierstrass equation* $\mathcal E$ is the Weierstrass equation over $\mathcal A$ with the coefficients $a_1,a_2,a_3,a_4,a_6$. The *generic point* is the point $\gamma=(x,y)$ of $\mathcal E(\mathcal K)$. It is nonsingular, because $2y+a_1x+a_3\neq0$ in $\mathcal K$. If $n\geq1$ is an
integer such that the multiple $n\gamma$ in the group $\mathcal E_{\mathrm{ns}}(\mathcal K)$ is different from $O$, then $x_n\in\mathcal K$ denotes the first coordinate of $n\gamma$.
:::

In particular $x_1=x$. By {prf:ref}`lem-generic-point-multiples` below $x_n$ is defined for all $n\geq1$.

:::{prf:lemma} Transfer from the general equation
:label: lem-weierstrass-generic-transfer

1. Let $E$ be a Weierstrass equation over a ring $R$. There is exactly one homomorphism of rings $\mathcal A\to R[x,y]/(W_E)$ that maps the indeterminates $a_1,a_2,a_3,a_4$ to the coefficients of $E$ with the same names, $x$ to $x$, and $y$ to $y$. It maps $a_6$ to the coefficient $a_6$ of $E$.
1. The elements $a_1,a_2,a_3,a_4,a_6,x$ of $\mathcal A$ are algebraically independent over $\mathbb{Z}$. So if an equation between polynomials in $a_1,a_2,a_3,a_4,a_6,x$ with integral coefficients holds in $\mathcal K$, then it holds in $R[x]$ for every Weierstrass equation over every ring $R$.

:::

:::{prf:proof}
(1) There is exactly one homomorphism with the given values, because $\mathcal A$ is the polynomial ring in $a_1,a_2,a_3,a_4,x,y$. In $R[x,y]/(W_E)$ the image $y^2+a_1xy+a_3y-x^3-a_2x^2-a_4x$ of $a_6$ is equal to the coefficient $a_6$ of $E$.

(2) Let $p\neq0$ be a polynomial in six indeterminates with integral coefficients. We have to show that its value at $a_1,a_2,a_3,a_4,a_6,x$ is not $0$. Let $m$ be its degree in the indeterminate for which we insert $a_6$. The coefficient of the $m$-th power of this indeterminate is a polynomial $c\neq0$ in the other five, for which we insert
$a_1,a_2,a_3,a_4,x$. As a polynomial in $y$ with coefficients in
$\mathbb{Z}[a_1,a_2,a_3,a_4,x]$ the element $a_6$ is monic of degree $2$. So the coefficient of $y^{2m}$ in the value of $p$ is $c(a_1,a_2,a_3,a_4,x)\neq0$, and the value of $p$ is not $0$. Hence an equation that holds in $\mathcal K$ is an identity between polynomials with integral coefficients, and it holds for all values of the indeterminates in all commutative rings.
:::

:::{prf:lemma} Multiples of the generic point
:label: lem-generic-point-multiples

We have $n\gamma\neq O$ in $\mathcal E_{\mathrm{ns}}(\mathcal K)$ for all integers $n\geq1$. So the points $n\gamma$ with $n\geq1$ are affine, and their first coordinates $x_n$ are pairwise different.
:::

:::{prf:proof}
We compare the multiples of $\gamma$ with those of a point $T$ of a special equation, for which they are known. Let $C$ be the Weierstrass equation $y^2=x^3$ over $\mathbb{Q}$, and let $T=(1,1)\in C_{\mathrm{ns}}(\mathbb{Q})$. By {prf:ref}`thm-singular-cubic-group`(1) $(x,y)\mapsto x/y$ gives an isomorphism from $C_{\mathrm{ns}}(\mathbb{Q})$ onto
the additive group of $\mathbb{Q}$. It maps $T$ to $1$ and the point $(n^{-2},n^{-3})$ to $n$. So $nT=(n^{-2},n^{-3})$ for all $n\geq1$.

Let $\pi\colon\mathcal A\to\mathbb{Q}$ be the homomorphism that maps $a_1,\dots,a_4$ to $0$ and $x$ and $y$ to $1$. Then $\pi(a_6)=0$. So $\pi$ maps the coefficients of $\mathcal E$ to those of $C$ and the coordinates of $\gamma$ to those of $T$. Let $\mathcal B\subset\mathcal K$ be the ring of the fractions $f/g$ with $f,g\in\mathcal A$ and
$\pi(g)\neq0$, and extend $\pi$ to $\mathcal B$. We show by induction on $n$ that $n\gamma$ is an affine point with coordinates in $\mathcal B$ and that $\pi$ maps its
coordinates to those of $nT$. This is clear for $n=1$. For $n=2$ the denominator $2y+a_1x+a_3$ in {prf:ref}`lem-weierstrass-chord-tangent` has the image $2$ under $\pi$. So it is a unit of $\mathcal B$, and the formulas of {prf:ref}`def-weierstrass-addition`(3) give coordinates in $\mathcal B$. Their images are given by the same formulas for the point $T$. Let the claim hold for some $n\geq2$. Then
$\pi(x_n-x)=n^{-2}-1\neq0$. So $x_n-x$ is a unit of $\mathcal B$, and again the formulas for $n\gamma+\gamma$ give coordinates in $\mathcal B$, which $\pi$ maps to the coordinates of $nT+T$. In particular $n\gamma\neq O$ for all $n\geq1$.

It remains to show that the first coordinates are different. If $x_m=x_n$ with $m>n\geq1$, then $m\gamma=\pm n\gamma$ by {prf:ref}`lem-weierstrass-negation`(2). So $(m-n)\gamma=O$ or $(m+n)\gamma=O$, which is not possible.
:::

:::{prf:theorem} Relations between the division polynomials
:label: thm-division-polynomials-relations

1. Let $\psi_n(\gamma)\in\mathcal A$ be the value at $\gamma$ of the $n$-th division polynomial of $\mathcal E$. For all $n\geq1$ we have $\psi_n(\gamma)\neq0$ and

   $$
   x_n=x-\frac{\psi_{n+1}(\gamma)\,\psi_{n-1}(\gamma)}{\psi_n(\gamma)^2}=\frac{\varphi_n(x)}{q_n(x)} .
   $$

1. For all integers $m\geq n\geq1$ we have

   $$
   \psi_{m+n}(\gamma)\,\psi_{m-n}(\gamma)=(x_n-x_m)\,\psi_m(\gamma)^2\,\psi_n(\gamma)^2 .
   $$

1. Let $E$ be a Weierstrass equation over a ring $R$. For all integers $m\geq n\geq1$ we have in the ring $R[x,y]/(W_E)$

   $$
   \psi_{m+n}\psi_{m-n}=\psi_{m+1}\psi_{m-1}\psi_n^2-\psi_{n+1}\psi_{n-1}\psi_m^2 .
   $$

:::

:::{prf:proof}
We define elements $w_n$ of $\mathcal K$ by $w_0=0$, $w_1=1$, $w_2=2y+a_1x+a_3$, and

$$
w_{n+1}w_{n-1}=(x_1-x_n)\,w_n^2\qquad\text{for }n\geq2 .
$$ (eq-division-polynomials-w)

By {prf:ref}`lem-generic-point-multiples` the elements $w_n$ are well defined and different from $0$ for $n\geq1$. Since $w_0=0$, the equation {eq}`eq-division-polynomials-w` holds also for $n=1$. The proof has two steps. In the first one we prove (2) with $w_n$ in the place of $\psi_n(\gamma)$, and in the second one we show that these two elements
are equal.

*First step. For all $m\geq n\geq1$ we have*

$$
w_{m+n}w_{m-n}=(x_n-x_m)\,w_m^2w_n^2 .
$$ (eq-division-polynomials-general)

For $m=n$ both sides are $0$. For $m>n$ we use induction on $n$. For $n=1$ the claim is {eq}`eq-division-polynomials-w`. Let $n\geq1$, and suppose that the claim holds for $n$ and, if $n\geq2$, also for $n-1$, in both cases with all larger numbers in the place of $m$. We prove it for $n+1$ and a number $m>n+1$. We multiply
{eq}`eq-division-polynomials-general` for the pairs $(m+1,n)$ and $(m-1,n)$ and use {eq}`eq-division-polynomials-w` for $m$. This gives

$$
\begin{aligned}
w_{m+n+1}&w_{m-n+1}\cdot w_{m+n-1}w_{m-n-1}\\
&=(x_n-x_{m+1})(x_n-x_{m-1})\,(w_{m+1}w_{m-1})^2w_n^4\\
&=(x_{m+1}-x_n)(x_{m-1}-x_n)(x_m-x_1)^2\,w_m^4w_n^4 .
\end{aligned}
$$

Since $(m\pm1)\gamma=m\gamma\pm\gamma$, {prf:ref}`lem-weierstrass-first-coordinates`(2) for the points $m\gamma$ and $\gamma$ and for $c=x_n$ shows that the right side is $H(x_m,x_1,x_n)\,w_m^4w_n^4$. On the left side we want to know the product $w_{m+n+1}w_{m-n-1}$. So we compute the other product $w_{m+n-1}w_{m-n+1}$ and divide by it.

Let $n\geq2$. By the claim for $n-1$ we have $w_{m+n-1}w_{m-n+1}=(x_{n-1}-x_m)w_m^2w_{n-1}^2$. By the same lemma for the points $n\gamma$ and $\gamma$ and for $c=x_m$, and by {eq}`eq-division-polynomials-w` for $n$,

$$
\begin{aligned}
H(x_n,x_1,x_m)\,w_n^4&=(x_{n+1}-x_m)(x_{n-1}-x_m)(x_n-x_1)^2\,w_n^4\\
&=(x_{n+1}-x_m)(x_{n-1}-x_m)\,w_{n+1}^2w_{n-1}^2 .
\end{aligned}
$$

Since $H$ is symmetric, $H(x_m,x_1,x_n)=H(x_n,x_1,x_m)$, and we obtain

$$
\begin{aligned}
w_{m+n+1}w_{m-n-1}&\,(x_{n-1}-x_m)w_m^2w_{n-1}^2\\
&=(x_{n+1}-x_m)(x_{n-1}-x_m)\,w_{n+1}^2w_{n-1}^2w_m^4 .
\end{aligned}
$$

We divide by the factor $(x_{n-1}-x_m)w_m^2w_{n-1}^2\neq0$ and get the claim for $n+1$.

Let $n=1$. Then $w_{m+n-1}w_{m-n+1}=w_m^2$. By {prf:ref}`lem-weierstrass-first-coordinates`(4) and (3) for the point $\gamma$ we have $H(x_m,x_1,x_1)=G(x_1)-x_mD(x_1)=(x_2-x_m)D(x_1)=(x_2-x_m)w_2^2$. Hence $w_{m+2}w_{m-2}w_m^2=(x_2-x_m)w_2^2w_m^4$, which is the claim for $n+1=2$.

*Second step. For all $n\geq0$ we have $w_n=\psi_n(\gamma)$.* This is clear for $n\leq2$. We write $D$ and $G$ for $D(x)$ and $G(x)$. Then $x_1=x$, $w_2^2=D$, and $x_2=G/D$. For $n=3$ we get $w_3=(x_1-x_2)w_2^2=xD-G=p_3(x)$. For $n=4$ we use {prf:ref}`lem-weierstrass-first-coordinates`(1) for the points $2\gamma$ and $\gamma$. It gives

$$
(x_2-x)^2(x_3-x)=2x_2x(x_2+x)+b_2x_2x+b_4(x_2+x)+b_6-2x(x_2-x)^2 .
$$

We multiply by $-D^2$ and insert $x_2=G/D$. The left side becomes $(x_1-x_3)w_3^2=w_4w_2$, and we obtain

$$
\begin{aligned}
w_4w_2&=2x(xD-G)^2-2xG(G+xD)-b_2xGD-b_4(G+xD)D-b_6D^2\\
&=D\bigl((2x^3-b_4x-b_6)D-(6x^2+b_2x+b_4)G\bigr)=D\,p_4(x) .
\end{aligned}
$$

The last equation follows by multiplying out and by $4b_8=b_2b_6-b_4^2$. Since $D=w_2^2$, we have $w_4=w_2\,p_4(x)=\psi_4(\gamma)$.

By {eq}`eq-division-polynomials-w` we have $x_k=x-w_{k+1}w_{k-1}/w_k^2$ for $k\geq1$. If we insert this in {eq}`eq-division-polynomials-general`, the first coordinates disappear, and we obtain

$$
w_{m+n}w_{m-n}=w_{m+1}w_{m-1}w_n^2-w_{n+1}w_{n-1}w_m^2\qquad\text{for }m\geq n\geq1 .
$$ (eq-division-polynomials-somos)

We derive from this the recursion for the polynomials $p_n$. Let $n\geq5$, and suppose that $w_k=\psi_k(\gamma)$ for $k<n$. If $n=2m+1$, then {eq}`eq-division-polynomials-somos` for the pair $(m+1,m)$ gives $w_n=w_{m+2}w_m^3-w_{m-1}w_{m+1}^3$. If $m$ is even, then $w_{m+2}$ and $w_m$ contain the factor $w_2$, and the first term is
$w_2^4\,p_{m+2}p_m^3=D^2p_{m+2}p_m^3$. If $m$ is odd, then $w_{m-1}$ and $w_{m+1}$ contain this factor, and the second term is $D^2p_{m-1}p_{m+1}^3$. So $w_n=p_n(x)$ by the recursion, and this is $\psi_n(\gamma)$, because $n$ is odd. If $n=2m$, then {eq}`eq-division-polynomials-somos` for
the pair $(m+1,m-1)$ gives $w_nw_2=w_m\bigl(w_{m+2}w_{m-1}^2-w_{m-2}w_{m+1}^2\bigr)$. For $m$ even $w_m$, $w_{m+2}$, and $w_{m-2}$ contain the factor $w_2$, and for $m$ odd $w_{m-1}$ and $w_{m+1}$ contain it. So in both cases each term of the right side contains the factor $w_2^2=D$, and the right side is $D\,p_n(x)$ by the recursion. We divide by
$w_2$ and get $w_n=w_2\,p_n(x)=\psi_n(\gamma)$.

Now (1) follows from $w_n\neq0$, from {eq}`eq-division-polynomials-w`, and from {eq}`eq-division-polynomials-phi`. Statement (2) is {eq}`eq-division-polynomials-general`, and (3) follows from {eq}`eq-division-polynomials-somos` by the homomorphism $\mathcal A\to R[x,y]/(W_E)$ of {prf:ref}`lem-weierstrass-generic-transfer`(1), which maps $\psi_n(\gamma)$ to the class of $\psi_n$.
:::

:::{prf:corollary} Doubling and consecutive multiples
:label: cor-division-polynomials-doubling

Let $E$ be a Weierstrass equation over a ring $R$. In the ring $R[x]$ we have for all $n\geq1$

$$
\begin{aligned}
q_{2n}&=4\varphi_n^3q_n+b_2\varphi_n^2q_n^2+2b_4\varphi_nq_n^3+b_6q_n^4,\\
\varphi_{2n}&=\varphi_n^4-b_4\varphi_n^2q_n^2-2b_6\varphi_nq_n^3-b_8q_n^4,
\end{aligned}
$$

and, with $\varphi=\varphi_{n+1}$, $q=q_{n+1}$, $\varphi'=\varphi_n$, and $q'=q_n$,

$$
\begin{aligned}
q_{2n+1}&=(\varphi q'-\varphi'q)^2,\\
\varphi_{2n+1}+x\,q_{2n+1}&=2\varphi\varphi'(\varphi q'+\varphi'q)+b_2\varphi\varphi'qq'+b_4(\varphi q'+\varphi'q)qq'+b_6q^2q'^2 .
\end{aligned}
$$

:::

:::{prf:proof}
By {prf:ref}`lem-weierstrass-generic-transfer`(2) it suffices to prove these equations in $\mathcal K$ for the equation $\mathcal E$. We write $\psi_n$ for $\psi_n(\gamma)$. By {prf:ref}`thm-division-polynomials-relations`(1) $x_n=\varphi_n/q_n$ and $q_n=\psi_n^2\neq0$.

The first two equations follow from $q_{2n}=D(x_n)\,q_n^4$, and we show this first. For $n=1$ this is clear. For $n\geq2$ we use {prf:ref}`thm-division-polynomials-relations`(2) for the pairs $(2n,1)$, $(n+1,n)$, $(n,n-1)$, and $(n,1)$. It gives

$$
\begin{aligned}
(x_1-x_{2n})\,\psi_{2n}^2&=\psi_{2n+1}\psi_{2n-1}\\
&=(x_n-x_{n+1})(x_{n-1}-x_n)\,(\psi_{n+1}\psi_{n-1})^2\psi_n^4\\
&=-(x_{n+1}-x_n)(x_{n-1}-x_n)(x_1-x_n)^2\,\psi_n^8\\
&=-H(x_n,x_1,x_n)\,\psi_n^8 .
\end{aligned}
$$

The last step is {prf:ref}`lem-weierstrass-first-coordinates`(2) for the points $n\gamma$ and $\gamma$ and for $c=x_n$. By parts (4) and (3) of the same lemma for the point $n\gamma$ we have $H(x_n,x_1,x_n)=G(x_n)-x_1D(x_n)=(x_{2n}-x_1)D(x_n)$. Since $x_{2n}\neq x_1$, we can divide by $x_1-x_{2n}$, and the claim follows. Now
$D(\varphi_n/q_n)\,q_n^4$ is the right side of the first equation. And $\varphi_{2n}=x_{2n}q_{2n}=\frac{G(x_n)}{D(x_n)}\,D(x_n)\,q_n^4=G(\varphi_n/q_n)\,q_n^4$ is the right side of the second one.

For the pair $(n+1,n)$ {prf:ref}`thm-division-polynomials-relations`(2) gives $\psi_{2n+1}=(x_n-x_{n+1})\,q_{n+1}q_n=\varphi_nq_{n+1}-\varphi_{n+1}q_n$. The square of this equation is the third equation. By {prf:ref}`lem-weierstrass-first-coordinates`(1) for the points $(n+1)\gamma$ and $n\gamma$, whose difference is $\gamma$, the number
$(x_{n+1}-x_n)^2(x_{2n+1}+x)$ is equal to

$$
2x_{n+1}x_n(x_{n+1}+x_n)+b_2x_{n+1}x_n+b_4(x_{n+1}+x_n)+b_6 .
$$

We multiply by $q_{n+1}^2q_n^2$. The left side becomes $q_{2n+1}(x_{2n+1}+x)=\varphi_{2n+1}+x\,q_{2n+1}$, and the right side becomes the right side of the fourth equation.
:::

## Multiples of a point

:::{prf:theorem} Multiples of a point
:label: thm-division-polynomials-multiples

Let $E$ be a Weierstrass equation over $K$, let $P=(x_0,y_0)$ be an affine point in $E_{\mathrm{ns}}(K)$, and let $n\geq1$.

1. The elements $\varphi_n(x_0)$ and $q_n(x_0)$ of $K$ are not both $0$.
1. We have $nP=O$ if and only if $\psi_n(x_0,y_0)=0$, and this holds if and only if $q_n(x_0)=0$.
1. If $nP\neq O$, then the first coordinate of $nP$ is

   $$
   \frac{\varphi_n(x_0)}{q_n(x_0)}=x_0-\frac{\psi_{n+1}(x_0,y_0)\,\psi_{n-1}(x_0,y_0)}{\psi_n(x_0,y_0)^2} .
   $$

:::

:::{prf:proof}
We write $\varphi_n$ and $q_n$ for the values at $x_0$. By {eq}`eq-division-polynomials-phi` $q_n=\psi_n(x_0,y_0)^2$ and $\varphi_n=x_0q_n-\psi_{n+1}(x_0,y_0)\psi_{n-1}(x_0,y_0)$. So we have to prove the following claim for all $n\geq1$: if $nP=O$, then $q_n=0$ and $\varphi_n\neq0$, and if $nP$ is an affine point with the first coordinate $\xi$,
then $q_n\neq0$ and $\xi=\varphi_n/q_n$. For $n=1$ we have $q_1=1$ and $\varphi_1=x_0$. We use induction on $n$: we derive the claim for $2n$ from the claim for $n$, and the claim for $2n+1$ from the claims for $n$ and $n+1$.

*Even indices.* Let the claim hold for $n$. If $nP=O$, then $q_n=0$ and $\varphi_n\neq0$. By {prf:ref}`cor-division-polynomials-doubling` $q_{2n}=0$ and $\varphi_{2n}=\varphi_n^4\neq0$, and $2nP=O$. If $nP$ is affine with the first coordinate $\xi$, then the corollary gives $q_{2n}=D(\xi)\,q_n^4$ and $\varphi_{2n}=G(\xi)\,q_n^4$. So the claim for $2n$ follows from
{prf:ref}`lem-weierstrass-first-coordinates`(3) for the point $nP$.

*Odd indices.* Let $n\geq1$, and let the claim hold for $n$ and for $n+1$. Let $S=(n+1)P$ and $T=nP$. Then $S-T=P$ is an affine point, and $S+T=(2n+1)P$. We use the notation $\varphi,q,\varphi',q'$ of {prf:ref}`cor-division-polynomials-doubling`.

If $S=O$, then $T=-P$ and $(2n+1)P=-P$. By assumption $q=0$, $\varphi\neq0$, $q'\neq0$, and $\varphi'=x_0q'$. So the corollary gives $q_{2n+1}=\varphi^2q'^2\neq0$ and $\varphi_{2n+1}+x_0q_{2n+1}=2\varphi^2\varphi'q'=2x_0q_{2n+1}$. Hence $\varphi_{2n+1}/q_{2n+1}=x_0$, which is the first coordinate of $-P$. If $T=O$, then $S=P$ and $(2n+1)P=P$, and
the same calculation with exchanged roles of $S$ and $T$ gives $\varphi_{2n+1}/q_{2n+1}=x_0$.

Now let $S$ and $T$ be affine points with the first coordinates $\xi=\varphi/q$ and $\xi'=\varphi'/q'$. Then $q_{2n+1}=(\xi-\xi')^2q^2q'^2$ and

$$
\varphi_{2n+1}+x_0q_{2n+1}=\bigl(2\xi\xi'(\xi+\xi')+b_2\xi\xi'+b_4(\xi+\xi')+b_6\bigr)q^2q'^2 .
$$

If $\xi\neq\xi'$, then $q_{2n+1}\neq0$, and by {prf:ref}`lem-weierstrass-first-coordinates`(1) the sum of $x_0$ and of $\varphi_{2n+1}/q_{2n+1}$ is the sum of the first coordinates of $S-T=P$ and $S+T=(2n+1)P$. Since $x_0$ is the first coordinate of $P$, the claim holds.

Finally let $\xi=\xi'$. Then $S=T$ or $S=-T$, by {prf:ref}`lem-weierstrass-negation`(2). Since $S-T\neq O$, we have $S=-T$ and $S\neq-S$. So $(2n+1)P=O$ and $q_{2n+1}=0$. Moreover
$\varphi_{2n+1}=(4\xi^3+b_2\xi^2+2b_4\xi+b_6)\,q^2q'^2=D(\xi)\,q^2q'^2$. By {prf:ref}`lem-weierstrass-first-coordinates`(3) for the point $S$ and by {prf:ref}`lem-weierstrass-negation`(3) we have $D(\xi)=W_y(S)^2\neq0$, because $S\neq-S$. So $\varphi_{2n+1}\neq0$.

Every integer $k\geq2$ has the form $2n$ or $2n+1$ with $n\geq1$, and in the second case $n+1<k$. So the claim holds for all $n$.
:::

:::{prf:corollary} The polynomials $\varphi_n$ and $\psi_n^2$ are relatively prime
:label: cor-division-polynomials-coprime

Let $E$ be an elliptic curve over $K$, and let $n\geq1$. Then the polynomials $\varphi_n$ and $q_n$ in $K[x]$ are relatively prime, and $q_n\neq0$.
:::

:::{prf:proof}
Let $\overline K$ be an algebraic closure of $K$, and let $x_0\in\overline K$. The monic polynomial $W_E(x_0,Y)$ of degree $2$ has a root $y_0\in\overline K$. So $(x_0,y_0)$ is a point of $E(\overline K)$, and it is nonsingular because $\Delta\neq0$. By {prf:ref}`thm-division-polynomials-multiples`(1) $x_0$ is not a common root of $\varphi_n$ and $q_n$. So these polynomials have no common divisor of positive degree. If $q_n=0$, then $\varphi_n$ would be a
constant, but its degree is $n^2\geq1$.
:::

:::{prf:example} Division polynomials
:label: ex-division-polynomials

(1) For the equation $y^2=x^3+Ax+B$ we have $b_2=0$, $b_4=2A$, $b_6=4B$, and $b_8=-A^2$. So

$$
\begin{aligned}
\psi_2&=2y,\\
\psi_3&=3x^4+6Ax^2+12Bx-A^2,\\
\psi_4&=4y\,(x^6+5Ax^4+20Bx^3-5A^2x^2-4ABx-8B^2-A^3).
\end{aligned}
$$

(2) For the equation $y^2=x^3$ all $b_i$ are $0$, and $D=4x^3$. The recursion gives $\psi_n=n\,x^{(n^2-1)/2}$ for odd $n$ and $\psi_n=n\,y\,x^{(n^2-4)/2}$ for even $n$. This agrees with the isomorphism $(x,y)\mapsto x/y$ from the group of the nonsingular points onto the additive group of $K$.

(3) Let $E$ be the elliptic curve $y^2+y=x^3-x$ over $\mathbb{Q}$, and let $P=(0,0)$. Here $b_2=0$, $b_4=-2$, $b_6=1$, and $b_8=-1$. So $\psi_1(P)=\psi_2(P)=1$, $\psi_3(P)=-1$, and $\psi_4(P)=b_4b_8-b_6^2=1$. The values of $\psi_1,\dots,\psi_{13}$ at $P$ are

$$
1,\ 1,\ -1,\ 1,\ 2,\ -1,\ -3,\ -5,\ 7,\ -4,\ -23,\ 29,\ 59 .
$$

By {prf:ref}`thm-division-polynomials-relations`(3) for the pairs $(n,2)$ they satisfy $\psi_{n+2}(P)\psi_{n-2}(P)=\psi_{n+1}(P)\psi_{n-1}(P)+\psi_n(P)^2$. For example, the first coordinate of $5P$ is $-\psi_6(P)\psi_4(P)/\psi_5(P)^2=\frac14$, and the first coordinate of $8P$ is $-7\cdot(-3)/25=\frac{21}{25}$. This agrees with {prf:ref}`ex-weierstrass-group-law`(1).

(4) The point $P$ in (3) has infinite order. To see this, let $v$ be the $2$-adic valuation on $\mathbb{Q}$, and let $Q=(\xi,\eta)$ be a point of $E(\mathbb{Q})$ with $v(\xi)=-2k$ and $k\geq1$. Then $G(\xi)=\xi^4+2\xi^2-2\xi+1$ and $D(\xi)=4\xi^3-4\xi+1$ have the valuations $-8k$ and $2-6k$, since the first term has in both cases a smaller valuation than the other terms. By
{prf:ref}`lem-weierstrass-first-coordinates`(3) the first coordinate of $2Q$ has the valuation $-2k-2$. The first coordinate of $5P$ is $\frac14$. So the points $5P,10P,20P,40P,\dots$ are pairwise different.
:::

% history

Schoof uses the division polynomials of the equation $y^2=x^3+Ax+B$ to compute the number of
points of an elliptic curve over a finite field whose characteristic is not $2$ or $3$
{cite:p}`Schoof1985`. He lists $\psi_1,\dots,\psi_4$ and the recursion. His $f_n$ equals $p_n$ for odd $n$ and $2p_n$ for even $n$. He gives the degrees if the
characteristic does not divide $n$, and states the formulas for the point $nP$, for whose proof he
refers to a book of Lang (Section 2, pp. 485–486 of {cite}`Schoof1985`). Diamond and Shurman state
the formula for $nP$ over fields of characteristic $0$ and for equations $y^2=4x^3-g_2x-g_3$
(Section 7.1, p. 254 of {cite}`DiamondShurman2005`). They also give the leading term of
$\psi_n^2$, in characteristic $0$ and for equations $y^2=x^3-g_2x-g_3$ (Section 8.4, p. 334 of
{cite}`DiamondShurman2005`).

Couveignes, Ezome, and Lercier give the recursion and the coordinates of multiples on the universal curve with $\Delta$ inverted (Section 2.2.1, pp. 10–11 of {cite}`CouveignesEzomeLercier2009`). In their formula for $\psi_4$ on p. 10 the last term inside the parentheses is printed as $-B_6^6$. The calculation of $w_4$ above gives $-b_6^2$ in our notation (noted by ModernMath).
Their equation (30) gives the relation in {prf:ref}`thm-division-polynomials-relations`(2) for $m>n>1$. Jin states the relation in part (3) for all integer indices and gives the formula for multiples on a generic smooth curve in characteristic zero (Section 1.2, Remark 15 and Proposition 18, pp. 6–7 of {cite}`Jin2015`). Both papers refer to a book of Enge.

The proofs on this page were written for it. They use only the group law and the formulas of the
addition, which are in the survey of Tate (Section 2, p. 181 of {cite}`Tate1974`): the relations
are proved for a generic point by means of the symmetric polynomial $H$, and the curve with a cusp
shows that the generic point has infinite order.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the division polynomials are defined in the file `DivisionPolynomial/Basic.lean` of the folder `AlgebraicGeometry/EllipticCurve`, and their degrees are in `DivisionPolynomial/Degree.lean` (both by David Kurniadi Angdinata). The polynomials $p_n$, $q_n$, and $\varphi_n$ of this page are called `pre`$\Psi$,
$\Psi$`Sq`, and $\Phi$, and the index $n$ is there an arbitrary integer. The formulas for the first coordinates of $P+Q$ and $P-Q$ are in `Affine/AddSubMap.lean` (by Michael Stoll).

{prf:ref}`thm-division-polynomials-relations`(3) is in Mathlib a theorem on arbitrary sequences that satisfy the same recursion, in `NumberTheory/EllipticDivisibilitySequence.lean` (by David Kurniadi Angdinata and Junyan Xu). The theorem on the multiples of a point was not found in Mathlib at this commit, but it is in Tau Ceti, in the file `DivisionPolynomial/ZSMul.lean` of its folder `AlgebraicGeometry/EllipticCurve` (by the Tau Ceti contributors). According to this file its proofs come from a formalisation by J. Xu and D. K. Angdinata. They also use the generic point of the general equation, which is defined in the file `Universal.lean` of the same folder.
