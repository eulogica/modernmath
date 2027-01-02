(sec-j-invariant-elliptic-curve)=
# The j-invariant of an elliptic curve

The $j$-invariant of an elliptic curve $E$ is the element $j(E)=c_4^3/\Delta$ of the ground field, where $c_4$ and the discriminant $\Delta$ are polynomials in the coefficients of the Weierstrass equation of $E$. It does not change under the admissible changes of variables. Over a separably closed field, for example over the field of the complex
numbers, two elliptic curves are isomorphic if and
only if they have the same $j$-invariant. Every element of a field $K$ is the $j$-invariant of an elliptic curve over $K$. Over a field that is not separably closed, elliptic curves with the same $j$-invariant need not be isomorphic. For example, $y^2=x^3+1$ and $y^2=x^3+2$ both have the
$j$-invariant $0$, and they are not isomorphic over $\mathbb{Q}$.

This page contains

- the definition of the $j$-invariant ({prf:ref}`def-j-invariant`), its invariance ({prf:ref}`prop-j-invariant-invariance`), and its values for the normal forms ({prf:ref}`prop-j-invariant-normal-forms`);
- an elliptic curve with a given $j$-invariant ({prf:ref}`thm-elliptic-curve-given-j`);
- the theorem that over a separably closed field the $j$-invariant determines the curve up to isomorphism ({prf:ref}`thm-j-invariant-classification`), and its consequence for an arbitrary field ({prf:ref}`cor-j-invariant-separable-extension`);
- the automorphisms of an elliptic curve in every characteristic ({prf:ref}`def-elliptic-curve-automorphism` and {prf:ref}`thm-elliptic-curve-automorphisms`);
- the quadratic twists ({prf:ref}`def-quadratic-twist-elliptic-curve`) and the classification of the curves with a given $j$-invariant different from $0$ and $1728$ ({prf:ref}`thm-quadratic-twists`);
- examples ({prf:ref}`ex-j-invariant`).

**Conventions.** On this page $K$ is a field and $K^\times$ is its multiplicative group. Weierstrass equations $E$, their coefficients $a_i$, the quantities $b_i$, $c_i$, and $\Delta$, the admissible changes of variables $\tau=(u,r,s,t)$, the transformed equation $E^\tau$, and isomorphism over $K$ are those of
[](#sec-weierstrass-equations). An elliptic curve is a Weierstrass equation over $K$ with $\Delta\neq0$. Separable polynomials are those of {prf:ref}`def-separable-polynomial`. A field $K$ is *separably closed* if every separable polynomial of positive degree in $K[X]$ has a root in $K$. Then every
such polynomial is a product of factors of degree $1$ in $K[X]$, because a divisor of a separable polynomial is separable, and its roots are different. Algebraically closed fields are separably closed. A polynomial $f\in K[X]$ of positive degree is separable if $f'$ is a nonzero constant, by {prf:ref}`prop-separable-polynomials`(1), and $X^n-a$ with $a\in K^\times$ is separable if the
characteristic of $K$ does not divide $n$.

:::{prf:definition} The $j$-invariant
:label: def-j-invariant

The *$j$-invariant* of an elliptic curve $E$ over $K$ is the element

$$
j(E)=\frac{c_4^3}{\Delta}\in K .
$$

:::

:::{prf:proposition} Invariance
:label: prop-j-invariant-invariance

Let $E$ be an elliptic curve over $K$.

1. If $E'$ is a Weierstrass equation over $K$ that is isomorphic to $E$ over some extension field of $K$, then $E'$ is an elliptic curve and $j(E')=j(E)$.
1. We have $j(E)=0$ if and only if $c_4=0$, and $j(E)=1728$ if and only if $c_6=0$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-weierstrass-transformation` the change $\tau=(u,r,s,t)$ multiplies $\Delta$ by $u^{-12}$ and $c_4$ by $u^{-4}$. So $\Delta'\neq0$ and $c_4'^3/\Delta'=c_4^3/\Delta$.

(2) The first statement is clear. The second one follows from $(j(E)-1728)\Delta=c_4^3-1728\Delta=c_6^2$, by {prf:ref}`lem-weierstrass-quantities`(1).
:::

In characteristic $2$ and in characteristic $3$ we have $1728=0$ in $K$. So the values $0$ and $1728$ coincide there.

:::{prf:proposition} The $j$-invariant of the normal forms
:label: prop-j-invariant-normal-forms

Let the following equations over $K$ be elliptic curves.

1. If the characteristic is not $2$ or $3$, then $y^2=x^3+Ax+B$ has the $j$-invariant $1728\cdot\dfrac{4A^3}{4A^3+27B^2}$. It is $0$ if and only if $A=0$, and it is $1728$ if and only if $B=0$.
1. If the characteristic is $3$, then $y^2=x^3+a_2x^2+a_6$ has the $j$-invariant $-a_2^3/a_6$, and $y^2=x^3+a_4x+a_6$ has the $j$-invariant $0$.
1. If the characteristic is $2$, then $y^2+xy=x^3+a_2x^2+a_6$ has the $j$-invariant $1/a_6$, and $y^2+a_3y=x^3+a_4x+a_6$ has the $j$-invariant $0$.

:::

:::{prf:proof}
All statements follow from the values of $c_4$ and $\Delta$ in {prf:ref}`thm-weierstrass-normal-forms`. In (1) we have $c_4^3=-48^3A^3$ and $\Delta=-16(4A^3+27B^2)$, and $48^3/16=1728\cdot4$. Since $c_4=-48A$ and $c_6=-864B$, the last claim is {prf:ref}`prop-j-invariant-invariance`(2).
:::

:::{prf:theorem} Elliptic curves with a given $j$-invariant
:label: thm-elliptic-curve-given-j

Let $j\in K$.

1. If $j\neq0$ and $j\neq1728$, then

   $$
   y^2+xy=x^3-\frac{36}{j-1728}\,x-\frac1{j-1728}
   $$

   is an elliptic curve over $K$ with the $j$-invariant $j$ and the discriminant $j^2/(j-1728)^3$.
1. If the characteristic of $K$ is not $3$, then $y^2+y=x^3$ is an elliptic curve over $K$ with the $j$-invariant $0$ and the discriminant $-27$.
1. If the characteristic of $K$ is not $2$, then $y^2=x^3+x$ is an elliptic curve over $K$ with the $j$-invariant $1728$ and the discriminant $-64$.

So every element of $K$ is the $j$-invariant of an elliptic curve over $K$.
:::

:::{prf:proof}
(1) Let $k=1/(j-1728)$. The equation has $a_1=1$, $a_2=a_3=0$, $a_4=-36k$, and $a_6=-k$. Hence $b_2=1$, $b_4=-72k$, $b_6=-4k$, $b_8=-k-1296k^2$, and

$$
c_4=1+1728k,\qquad\Delta=k+3456k^2+1728^2k^3=k(1+1728k)^2 .
$$

Here $1+1728k=j/(j-1728)$. So $\Delta=j^2/(j-1728)^3\neq0$ and $c_4^3/\Delta=j$.

(2) Here $a_3=1$ and all other coefficients are $0$. So $b_6=1$ and $b_2=b_4=b_8=0$, which gives $c_4=0$ and $\Delta=-27$.

(3) Here $a_4=1$ and all other coefficients are $0$. So $b_4=2$, $b_8=-1$, and $b_2=b_6=0$, which gives $c_4=-48$, $c_6=0$, and $\Delta=-64$. Then $j=48^3/64=1728$.

If $j=0$ and the characteristic is not $3$, we take (2). If $j=0$ and the characteristic is $3$, then $j=1728$, and we take (3). If $j=1728$ and the characteristic is not $2$, we take (3). In characteristic $2$ we have $1728=0$.
:::

:::{prf:theorem} The $j$-invariant over a separably closed field
:label: thm-j-invariant-classification

Let $K$ be a separably closed field. Two elliptic curves $E$ and $E'$ over $K$ are isomorphic over $K$ if and only if $j(E)=j(E')$.
:::

:::{prf:proof}
Isomorphic curves have the same $j$-invariant by {prf:ref}`prop-j-invariant-invariance`(1). Let $j(E)=j(E')=j$. By {prf:ref}`thm-weierstrass-normal-forms` we may assume that both equations have a normal form. By {prf:ref}`prop-j-invariant-invariance`(2) and the last statement of that
theorem, in characteristics $2$ and $3$ the value of $j$ determines which of the two types of normal form occurs. The coefficients of the two equations may still differ. In each case we give a change of variables that takes $E$ to $E'$. We denote the coefficients of $E'$ by a prime.

*Characteristic different from $2$ and $3$.* Let $E$ be $y^2=x^3+Ax+B$ and let $E'$ be $y^2=x^3+A'x+B'$. The change $(u,0,0,0)$ takes $E$ to $E'$ if $u^4A'=A$ and $u^6B'=B$. If $j=0$, then $A=A'=0$ and $B,B'\neq0$, and we take a root $u$ of $X^6-B/B'$. If $j=1728$, then $B=B'=0$ and $A,A'\neq0$, and we take a root $u$ of
$X^4-A/A'$. In the other cases $A,A',B,B'$ are not zero. The equation $j(E)=j(E')$ gives $A^3(4A'^3+27B'^2)=A'^3(4A^3+27B^2)$, and hence $A^3B'^2=A'^3B^2$. Let $w=\dfrac{A'B}{AB'}$. Then

$$
w^2=\frac{A'^2B^2}{A^2B'^2}=\frac{A}{A'}\qquad\text{and}\qquad w^3=w\cdot\frac A{A'}=\frac B{B'} .
$$

We take a root $u$ of $X^2-w$. All the binomials used in this case are separable, since their constant terms are nonzero and their exponents are nonzero in $K$.

*Characteristic $3$.* If $j\neq0$, then $E$ is $y^2=x^3+a_2x^2+a_6$ with $a_2\neq0$, and $a_6=-a_2^3/j$. The same holds for $E'$. We take a root $u$ of $X^2-a_2/a_2'$. The change $(u,0,0,0)$ takes $E$ to $y^2=x^3+a_2'x^2+u^{-6}a_6$, and $u^{-6}a_6=-(u^{-2}a_2)^3/j=a_6'$. If $j=0$, then $E$ is
$y^2=x^3+a_4x+a_6$ with $\Delta=-a_4^3\neq0$. We take a root $u$ of $X^4-a_4/a_4'$ and a root $r$ of $X^3+a_4X+a_6-u^6a_6'$. This polynomial is separable, because its derivative is the constant $a_4\neq0$. The change $(u,r,0,0)$ gives $a_1'=a_3'=0$, $a_2'=u^{-2}\cdot3r=0$, the coefficient $u^{-4}(a_4+3r^2)=a_4'$ of
$x$, and the constant coefficient $u^{-6}(a_6+ra_4+r^3)=a_6'$. So it takes $E$ to $E'$.

*Characteristic $2$.* If $j\neq0$, then $E$ is $y^2+xy=x^3+a_2x^2+1/j$, and $E'$ is $y^2+xy=x^3+a_2'x^2+1/j$. We take a root $s$ of $X^2+X+a_2+a_2'$, whose derivative is $1$. The change $(1,0,s,0)$ does not change the coefficients $a_1=1$, $a_3=0$, $a_4=0$, and $a_6$, and it takes $a_2$ to $a_2-s-s^2=a_2'$. If $j=0$, then
$E$ is $y^2+a_3y=x^3+a_4x+a_6$ with $\Delta=a_3^4\neq0$. We take successively a root $u$ of $X^3-a_3/a_3'$, a root $s$ of

$$
X^4+a_3X+a_4+u^4a_4',
$$

and, with $r=s^2$, a root $t$ of

$$
X^2+a_3X+a_6+ra_4+r^3+u^6a_6' .
$$

The derivatives of the last two polynomials are the constant $a_3\neq0$. So they are separable. The change $(u,r,s,t)$ gives the new coefficients $a_1'=0$, $u^{-2}(3r-s^2)=0$, $u^{-3}a_3=a_3'$, $u^{-4}(a_4-sa_3+3r^2)=u^{-4}(a_4+a_3s+s^4)=a_4'$, and $u^{-6}(a_6+ra_4+r^3-ta_3-t^2)=a_6'$. So it takes $E$ to $E'$.
:::

:::{prf:corollary} Curves with the same $j$-invariant over an arbitrary field
:label: cor-j-invariant-separable-extension

Let $E$ and $E'$ be elliptic curves over $K$. Then $j(E)=j(E')$ if and only if there is a finite separable extension of $K$ over which $E$ and $E'$ are isomorphic.
:::

:::{prf:proof}
If they are isomorphic over an extension field, then $j(E)=j(E')$ by {prf:ref}`prop-j-invariant-invariance`(1). Conversely let $j(E)=j(E')$. Let $\overline K$ be an algebraic closure of $K$, and let $M$ be the set of the elements of $\overline K$ that are separable over $K$. By {prf:ref}`thm-separable-closure`(1) $M$ is a
field, the extension $M/K$ is separable, and $\overline K/M$ is purely inseparable. Let $f\in M[X]$ be separable of positive degree. It has a root $a\in\overline K$. The minimal polynomial of $a$ over $M$ divides $f$ by {prf:ref}`prop-minimal-polynomial`(1). So $a$ is separable over $M$, and by {prf:ref}`thm-separable-generation` it is separable over $K$. Hence $a\in M$. So $M$ is separably closed, and by
{prf:ref}`thm-j-invariant-classification` there is an admissible change of variables $(u,r,s,t)$ over $M$ that takes $E$ to $E'$. The field $K(u,r,s,t)$ is a finite separable extension of $K$.
:::

:::{prf:definition} Automorphisms of an elliptic curve
:label: def-elliptic-curve-automorphism

Let $E$ be an elliptic curve over $K$. An *automorphism* of $E$ over $K$ is an admissible change of variables $\tau$ over $K$ with $E^\tau=E$. By {prf:ref}`prop-weierstrass-change-group` the automorphisms of $E$ over $K$ form a group, which we denote by $\operatorname{Aut}_K(E)$. The change of variables

$$
\iota=(-1,\,0,\,-a_1,\,-a_3),\qquad\iota(x,y)=(x,\,-y-a_1x-a_3)
$$

belongs to it.
:::

The formulas for the coefficients of $E^\iota$ give $a_1'=-(a_1-2a_1)=a_1$, $a_2'=a_2+a_1^2-a_1^2=a_2$, $a_3'=-(a_3-2a_3)=a_3$, $a_4'=a_4+a_1a_3+a_1a_3-2a_1a_3=a_4$, and $a_6'=a_6+a_3^2-a_3^2=a_6$. So $\iota$ is an automorphism. Its square is the identity.
It is not the identity itself: if the characteristic is not $2$, then $-1\neq1$, and in characteristic $2$ the coefficients $a_1$ and $a_3$ are not both zero, since $\Delta=a_1^4b_8+a_3^4+a_1^3a_3^3\neq0$. If $E'=E^\sigma$, then $\operatorname{Aut}_K(E')=\sigma^{-1}\operatorname{Aut}_K(E)\,\sigma$. So it suffices to know the automorphisms of
the normal forms.

:::{prf:theorem} Automorphism groups
:label: thm-elliptic-curve-automorphisms

Let $E$ be an elliptic curve over $K$.

1. If $j(E)\neq0$ and $j(E)\neq1728$, then $\operatorname{Aut}_K(E)=\{1,\iota\}$.
1. Let the characteristic of $K$ be different from $2$ and $3$, and let $E$ be $y^2=x^3+Ax+B$. Then every automorphism has the form $(u,0,0,0)$. If $B=0$, it is an automorphism if and only if $u^4=1$, and if $A=0$, it is one if and only if $u^6=1$.
1. Let the characteristic of $K$ be $3$, and let $E$ be $y^2=x^3+a_4x+a_6$. Then the automorphisms are the changes of variables $(u,r,0,0)$ with $u^4=1$ and

   $$
   r^3+a_4r+(1-u^2)a_6=0 .
   $$

1. Let the characteristic of $K$ be $2$, and let $E$ be $y^2+a_3y=x^3+a_4x+a_6$. Then the automorphisms are the changes of variables $(u,s^2,s,t)$ with $u^3=1$ and

   $$
   s^4+a_3s+(1+u)a_4=0,\qquad t^2+a_3t+s^6+a_4s^2=0 .
   $$

If $K$ is separably closed, then the order of $\operatorname{Aut}_K(E)$ is $2$ for $j(E)\neq0,1728$, and

- $4$ for $j(E)=1728$ and $6$ for $j(E)=0$, if the characteristic is not $2$ or $3$;
- $12$ for $j(E)=0$ in characteristic $3$, and $24$ for $j(E)=0$ in characteristic $2$.

:::

:::{prf:proof}
Let $\tau=(u,r,s,t)$. We compare the coefficients of $E^\tau$ in {prf:ref}`def-weierstrass-change` with those of $E$.

(2) Let the characteristic be neither $2$ nor $3$, and let $E$ be $y^2=x^3+Ax+B$. The coefficients $a_1'$, $a_2'$, and $a_3'$ of $E^\tau$ are $0$ if and only if $2s=0$, $3r-s^2=0$, and $2t=0$, that is, if and only if $r=s=t=0$. Then $E^\tau=E$ means that $u^4A=A$ and $u^6B=B$. This proves (2), because $\Delta\neq0$ shows that $A$ and $B$ are not both zero.
If $j(E)\neq0,1728$, then $A,B\neq0$ by {prf:ref}`prop-j-invariant-normal-forms`(1). So $u^4=u^6=1$, and hence $u^2=1$. This is (1) in this case, by the remark before the theorem.

(3) Let the characteristic be $3$. If $a_1=a_3=0$, then $a_1'=a_3'=0$ gives $s=t=0$. For $E$ of the form in (3) we have $a_2'=u^{-2}\cdot3r=0$ and $a_4'=u^{-4}a_4$, where $a_4\neq0$. So $E^\tau=E$ if and only if $u^4=1$ and $a_6+ra_4+r^3=u^6a_6=u^2a_6$. Now let $j(E)\neq0$. Then we may assume that $E$ is $y^2=x^3+a_2x^2+a_6$ with $a_2\neq0$. Here
$a_2'=u^{-2}a_2$ and $a_4'=u^{-4}\cdot2ra_2$. So $E^\tau=E$ implies $u^2=1$ and $r=0$, and there are exactly two automorphisms.

(4) Let the characteristic be $2$. For $E$ of the form in (4) we have $a_1'=0$, and the conditions for $E^\tau=E$ are

$$
\begin{aligned}
3r-s^2&=0,&a_3&=u^3a_3,\\
a_4-sa_3+3r^2&=u^4a_4,&a_6+ra_4+r^3-ta_3-t^2&=u^6a_6 .
\end{aligned}
$$

Since $a_3\neq0$, they mean that $r=s^2$, $u^3=1$, $s^4+a_3s+(1+u)a_4=0$, and $t^2+a_3t+s^6+a_4s^2=0$. Now let $j(E)\neq0$. Then we may assume that $E$ is $y^2+xy=x^3+a_2x^2+a_6$. The condition $a_1'=1$ gives $u=1$, $a_3'=0$ gives $r=0$, $a_4'=0$ gives $t=0$, and $a_2'=a_2$ gives $s+s^2=0$. So $s\in\{0,1\}$, and there are exactly
two automorphisms.

Let $K$ be separably closed. If the characteristic does not divide $n$, then $X^n-1$ has exactly $n$ roots in $K$. This gives the orders $4$ and $6$. In (3) there are four elements $u$, and for each of them the polynomial $X^3+a_4X+(1-u^2)a_6$ has the constant derivative $a_4\neq0$, and so it has three roots. In (4) there are three elements $u$, for each $u$ the
polynomial for $s$ has the constant derivative $a_3\neq0$ and four roots, and for each $s$ the polynomial for $t$ has the constant derivative $a_3$ and two roots.
:::

:::{prf:definition} Quadratic twist
:label: def-quadratic-twist-elliptic-curve

Let the characteristic of $K$ be different from $2$, let $E$ be an elliptic curve over $K$ of the form $y^2=x^3+a_2x^2+a_4x+a_6$, and let $d\in K^\times$. The *quadratic twist* of $E$ by $d$ is the Weierstrass equation

$$
E_d\colon\quad y^2=x^3+da_2x^2+d^2a_4x+d^3a_6 .
$$

:::

:::{prf:theorem} Quadratic twists
:label: thm-quadratic-twists

Let the characteristic of $K$ be different from $2$, and let $E$ be an elliptic curve over $K$ of the form $y^2=x^3+a_2x^2+a_4x+a_6$ with the discriminant $\Delta$.

1. The twist $E_d$ is an elliptic curve with the discriminant $d^6\Delta$ and with $j(E_d)=j(E)$. If an extension field $L$ of $K$ contains a square root of $d/d'$, where $d,d'\in K^\times$, then $E_d$ and $E_{d'}$ are isomorphic over $L$.
1. Let $j(E)\neq0,1728$. Then $E_d$ and $E_{d'}$ are isomorphic over $K$ if and only if $d/d'$ is a square in $K$.
1. Let $j(E)\neq0,1728$. Then every elliptic curve $E'$ over $K$ with $j(E')=j(E)$ is isomorphic over $K$ to $E_d$ for some $d\in K^\times$.

So for $j\in K$ with $j\neq0,1728$ the isomorphism classes over $K$ of the elliptic curves with the $j$-invariant $j$ correspond bijectively to the elements of $K^\times/(K^\times)^2$.
:::

:::{prf:proof}
(1) Let $w$ be a square root of $d$ in an extension field of $K$. The coefficients of $E_d$ are $w^ia_i$. So the change of variables $(w^{-1},0,0,0)$ takes $E$ to $E_d$, and {prf:ref}`prop-j-invariant-invariance`(1) gives the first statement. The discriminant is $w^{12}\Delta=d^6\Delta$. If $u\in L$ and $u^2=d/d'$, then $(u,0,0,0)$ takes $E_d$ to
$E_{d'}$, because $u^{-2}d=d'$.

For (2) and (3) we first simplify $E$. If $E_1=E^{(1,r,0,0)}$, then $E_1$ has the same form as $E$, and $(E_1)_d$ is the equation $E_d^{(1,dr,0,0)}$. Indeed, the coefficients of $E_d^{(1,dr,0,0)}$ are $da_2+3dr$, $d^2a_4+2d^2ra_2+3d^2r^2$, and $d^3a_6+d^3ra_4+d^3r^2a_2+d^3r^3$. So we may replace $E$ by $E_1$. By the proof of {prf:ref}`thm-weierstrass-normal-forms` we may
therefore assume that $E$ is $y^2=x^3+Ax+B$ with $A,B\neq0$ if the characteristic is not $3$, and that $E$ is $y^2=x^3+a_2x^2+a_6$ with $a_2,a_6\neq0$ if the characteristic is $3$.

(2) If $d/d'$ is a square in $K$, we use (1) with $L=K$. Conversely let $(u,r,s,t)$ take $E_d$ to $E_{d'}$. Since $a_1$ and $a_3$ are zero for both curves, we have $s=t=0$. If the characteristic is not $3$, then the coefficients of $x^2$ give $r=0$. So $d'^2A=u^{-4}d^2A$ and $d'^3B=u^{-6}d^3B$. Hence $(d/d')^2=u^4$ and $(d/d')^3=u^6$, and $d/d'=u^2$. If the characteristic is
$3$, then the coefficients of $x$ give $2rda_2=0$, and so $r=0$. The coefficients of $x^2$ give $d'a_2=u^{-2}da_2$. So $d/d'=u^2$.

(3) We may put $E'$ in the same type of normal form as $E$. If the characteristic is not $3$, let $E'$ be $y^2=x^3+A'x+B'$. As in the proof of {prf:ref}`thm-j-invariant-classification` we have $A^3B'^2=A'^3B^2$. For $d=\dfrac{AB'}{A'B}$ this gives $d^2=A'/A$ and $d^3=B'/B$, that is, $E'=E_d$. If the characteristic is $3$, let $E'$ be $y^2=x^3+a_2'x^2+a_6'$. By
{prf:ref}`prop-j-invariant-normal-forms`(2) we have $a_2^3/a_6=a_2'^3/a_6'$. For $d=a_2'/a_2$ this gives $d^3=a_6'/a_6$, that is, $E'=E_d$.

By {prf:ref}`thm-elliptic-curve-given-j` and {prf:ref}`thm-weierstrass-normal-forms`(1) there is an elliptic curve $E$ of the given form with $j(E)=j$. So the last claim follows from (2) and (3).
:::

:::{prf:example} Curves with the same $j$-invariant
:label: ex-j-invariant

(1) The elliptic curve $y^2+y=x^3-x$ over $\mathbb{Q}$ has $c_4=48$ and $\Delta=37$ by {prf:ref}`ex-weierstrass-equations`(1). So its $j$-invariant is $48^3/37=110592/37$.

(2) Let $B,B'\in\mathbb{Q}^\times$. The curves $y^2=x^3+B$ and $y^2=x^3+B'$ have the $j$-invariant $0$. As in the proof of {prf:ref}`thm-elliptic-curve-automorphisms`(2), a change of variables between them has the form $(u,0,0,0)$. So they are isomorphic over $\mathbb{Q}$ if and only if $B/B'$ is a sixth power in $\mathbb{Q}$. In particular $y^2=x^3+1$ and
$y^2=x^3+2$ are not isomorphic over $\mathbb{Q}$, but they are isomorphic over $\mathbb{Q}(\sqrt[6]2)$.

(3) {prf:ref}`thm-quadratic-twists`(2) does not hold for $j(E)=1728$. The twist of $y^2=x^3-x$ by $-1$ is the same equation, although $-1$ is not a square in $\mathbb{Q}$. And $y^2=x^3-x$ and $y^2=x^3+x$ are not isomorphic over $\mathbb{R}$, because $-1$ is not a fourth power in $\mathbb{R}$. For every $d\in\mathbb{R}^\times$ the twist of $y^2=x^3-x$ by $d$ is
$y^2=x^3-d^2x$. So statement (3) of the theorem does not hold either.

(4) Let $E$ be the curve $y^2+y=x^3$ in characteristic $2$. By {prf:ref}`thm-elliptic-curve-automorphisms`(4) its automorphisms are the changes $(u,s^2,s,t)$ with $u^3=1$, $s^4=s$, and $t^2+t=s^6$. In the field $\mathbb{F}_4$ there are three elements $u$ and four elements $s$. For $s\neq0$ we have $s^3=1$, and both roots of $X^2+X+1$ belong to $\mathbb{F}_4$. So
$\operatorname{Aut}_K(E)$ has $24$ elements for $K=\mathbb{F}_4$. For $K=\mathbb{F}_2$ we have $u=1$, and $s=1$ is not possible, since $X^2+X+1$ has no root in $\mathbb{F}_2$. So $\operatorname{Aut}_{\mathbb{F}_2}(E)$ has only the two elements $1$ and $\iota$.

(5) The curve $y^2=x^3-x$ in characteristic $3$ has the automorphisms $(u,r,0,0)$ with $u^4=1$ and $r^3=r$, that is, $r\in\mathbb{F}_3$. There are $6$ of them over $\mathbb{F}_3$ and $12$ over $\mathbb{F}_9$.
:::

% history

The formulas for $c_4$, $\Delta$, and $j$ for the general Weierstrass equation are in the survey
of Tate (Section 2, p. 180 of {cite}`Tate1974`). He states there that $j$ does not change under
the changes of variables, and that curves over an algebraically closed field with the same $j$ are
isomorphic; of the second statement he says that it is not hard to check (Section 2, p. 181 of
{cite}`Tate1974`). Tate also gives the automorphism groups of orders $12$ and $24$. He describes
the group of order $12$ by generators $s$ and $t$ with the relations $s^4=t^3=1$ and
$sts^{-1}=t^{-1}$, and he states that the group of order $24$ is isomorphic to
$\mathrm{SL}_2(\mathbb{F}_3)$, by its action on the points of order $3$ (Section 2, p. 182 of
{cite}`Tate1974`).

Milne proves the theorem on the $j$-invariant and determines the automorphisms for fields of
characteristic different from $2$ and $3$ (Chapter II, Theorem 2.1, pp. 50–51, and Chapter IV,
Proposition 7.13, p. 139 of {cite}`Milne2006`). The proof on this page is similar to his in these
characteristics. He states the result for all fields (Chapter II, Theorem 2.4, p. 53 of
{cite}`Milne2006`). The equation in {prf:ref}`thm-elliptic-curve-given-j`(1) is in the book of
Diamond and Shurman, who point out that it can be used in every characteristic (Section 8.1, p.
311 of {cite}`DiamondShurman2005`). If the characteristic is not $2$ or $3$, Milne gives a curve
for every $j$-invariant, and for $j=1728$ it is the curve of part (3) (Chapter II, Remark 2.3, p.
52 of {cite}`Milne2006`). He also gives the quadratic twist as an example of two curves that have
the same $j$-invariant and are not isomorphic over the ground field (Chapter II, Remark 2.2, p. 52
of {cite}`Milne2006`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. The files of Mathlib are those of its folder `AlgebraicGeometry/EllipticCurve`. The $j$-invariant is defined in `Weierstrass.lean` (by Kevin Buzzard and David Kurniadi Angdinata) for a Weierstrass equation over a commutative ring whose discriminant is a unit. The curves with a given $j$-invariant are in `ModelsWithJ.lean` (by the same authors), and the
theorem for separably closed fields is in `IsomOfJ.lean` (by Jz Pan). The proof there uses the normal forms, as the proof on this page does.

Automorphisms and quadratic twists were not found in Mathlib at this commit, but they are in Tau Ceti (by the Tau Ceti contributors), in the file `Aut.lean` and in the subfolder `QuadraticTwist` of its folder with the same name. There the quadratic twist is defined for all Weierstrass equations and in every characteristic, by the coefficients of a quadratic polynomial.
