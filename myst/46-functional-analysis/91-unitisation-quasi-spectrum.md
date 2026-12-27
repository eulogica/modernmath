(sec-unitisation-quasi-spectrum)=
# Unitisation and the quasi-spectrum

Many algebras of analysis have no unit, for example the continuous functions that vanish at infinity on a locally compact space that is
not compact. Such an algebra can be embedded in one with a unit as an ideal of codimension one. The invertible elements of the larger
algebra can be described inside the smaller one, by means of the operation $x+y+xy$, and this leads to a spectrum that is defined without
a unit, the quasi-spectrum. In a Banach algebra it is compact. The last part of the page treats the norms on the unitisation of a normed
algebra. For C*-algebras the usual choice is the norm of {prf:ref}`prop-regular-unitisation`; compare
{prf:ref}`prop-unitisation`.

This page contains the following statements.

* {prf:ref}`def-algebra-unitisation`: the unitisation of an algebra.
* {prf:ref}`prop-unitisation-universal`: its universal property.
* {prf:ref}`def-quasi-regular`: quasi-regular elements.
* {prf:ref}`prop-quasi-regular-units`: quasi-regular elements and invertible elements.
* {prf:ref}`def-quasi-spectrum`: the quasi-spectrum.
* {prf:ref}`thm-quasi-spectrum-unitisation`: the quasi-spectrum is the spectrum in the unitisation.
* {prf:ref}`prop-quasi-spectrum-rules`: rules for the quasi-spectrum.
* {prf:ref}`def-normed-algebra`: normed algebras and Banach algebras over $\mathbb{R}$ and $\mathbb{C}$.
* {prf:ref}`prop-unital-renorming`: an equivalent norm for which the unit has norm $1$.
* {prf:ref}`prop-l1-unitisation`: the unitisation of a Banach algebra is a Banach algebra.
* {prf:ref}`prop-regular-unitisation`: the norm of the unitisation given by multiplication operators.
* {prf:ref}`thm-quasi-spectrum-compact`: spectra and quasi-spectra in Banach algebras are compact.
* {prf:ref}`ex-quasi-spectra`: functions vanishing at infinity and zero products.

Throughout, $K$ is a field and $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$. Algebras are associative; they need not have a unit, and a
homomorphism need not preserve units unless it is called unital. The spectrum $\sigma_B(b)$ of an element of an algebra $B$ with unit is
that of {prf:ref}`def-algebra-spectrum`.

:::{prf:definition} Unitisation of an algebra
:label: def-algebra-unitisation

Let $A$ be an algebra over $K$. The *unitisation* of $A$ is the vector space $A^+=K\times A$ with the product

$$
(\lambda,a)(\mu,b)=(\lambda\mu,\ \lambda b+\mu a+ab).
$$

It is an algebra over $K$ with the unit $(1,0)$. We identify $a\in A$ with $(0,a)$ and write $\lambda+a$ for $(\lambda,a)$. So $A$ is a
two-sided ideal of $A^+$, and it is the kernel of the unital homomorphism $\lambda+a\mapsto\lambda$ of $A^+$ onto $K$. The definition is
also used when $A$ has a unit, which is then different from the unit of $A^+$.
:::

:::{prf:proposition} Universal property
:label: prop-unitisation-universal

Let $A$ be an algebra over $K$, let $B$ be an algebra with unit over $K$, and let $\varphi\colon A\to B$ be a homomorphism. There is
exactly one unital homomorphism $\varphi^+\colon A^+\to B$ that extends $\varphi$. It is given by
$\varphi^+(\lambda+a)=\lambda1+\varphi(a)$.
:::

:::{prf:proof}
A unital homomorphism that extends $\varphi$ is linear and maps the unit to $1$, so it is given by the formula. The map defined by the
formula is linear and unital, and

$$
(\lambda1+\varphi(a))(\mu1+\varphi(b))
=\lambda\mu1+\varphi(\lambda b+\mu a+ab)
$$

shows that it is multiplicative.
:::

:::{prf:definition} Quasi-regular elements
:label: def-quasi-regular

Let $A$ be an algebra over $K$. For $x,y\in A$ put

$$
x\circ y=x+y+xy.
$$

An element $x\in A$ is *quasi-regular* if there is $y\in A$ with $x\circ y=y\circ x=0$. The element $y$ is then the
*quasi-inverse* of $x$.
:::

In the unitisation, $1+(x\circ y)=(1+x)(1+y)$. Hence the operation $\circ$ is associative, $0$ is a unit for it, and the quasi-regular
elements are the invertible elements of the monoid $(A,\circ)$. In particular the quasi-inverse is unique, and the quasi-regular elements
form a group for $\circ$. The operation $x+y-xy$ is also in use; the map $x\mapsto-x$ carries one operation into the other.

:::{prf:proposition} Quasi-regular elements and units
:label: prop-quasi-regular-units

Let $A$ be an algebra over $K$, and let $x\in A$.

1. The element $x$ is quasi-regular in $A$ if and only if $1+x$ is invertible in $A^+$. The map $x\mapsto1+x$ is an isomorphism of the
   group of the quasi-regular elements of $A$ onto the group of the invertible elements of $A^+$ of the form $1+a$ with $a\in A$.
1. If $A$ has a unit $e$, then $x$ is quasi-regular if and only if $e+x$ is invertible in $A$.
1. If $\varphi\colon A\to B$ is a homomorphism of algebras over $K$ and $x$ is quasi-regular, then $\varphi(x)$ is quasi-regular.
:::

:::{prf:proof}
(1) If $x\circ y=y\circ x=0$, then $1+y$ is an inverse of $1+x$ in $A^+$. Conversely, let $\mu+y$ be an inverse of $1+x$ in $A^+$. The
homomorphism $\lambda+a\mapsto\lambda$ maps $(1+x)(\mu+y)=1$ to $\mu=1$, so $(1+x)(1+y)=1=(1+y)(1+x)$, that is, $x\circ y=y\circ x=0$. The
map is multiplicative because $1+(x\circ y)=(1+x)(1+y)$.

(2) In $A$ we have $(e+x)(e+y)=e+(x\circ y)$. So a quasi-inverse $y$ of $x$ gives the inverse $e+y$ of $e+x$, and an inverse $z$ of $e+x$
gives the quasi-inverse $z-e$ of $x$.

(3) We have $\varphi(x\circ y)=\varphi(x)\circ\varphi(y)$ and $\varphi(0)=0$.
:::

:::{prf:definition} Quasi-spectrum
:label: def-quasi-spectrum

Let $A$ be an algebra over $K$. The *quasi-spectrum* of $a\in A$ is the set

$$
\sigma'(a)=\{0\}\cup\{\lambda\in K\setminus\{0\}:-\lambda^{-1}a\text{ is not quasi-regular in }A\}.
$$

When the algebra has to be named, we write $\sigma'_A(a)$.
:::

:::{prf:theorem} Quasi-spectrum and unitisation
:label: thm-quasi-spectrum-unitisation

Let $A$ be an algebra over $K$, let $a\in A$, and let $\lambda\in K$.

1. $\sigma'_A(a)=\sigma_{A^+}(a)$, and $\sigma_{A^+}(\lambda+a)=\lambda+\sigma'_A(a)$.
1. If $A$ has a unit, then $\sigma'_A(a)=\sigma_A(a)\cup\{0\}$.
:::

:::{prf:proof}
Since $A$ is an ideal of $A^+$ that does not contain the unit, no element of $A$ is invertible in $A^+$, and $0\in\sigma_{A^+}(a)$. For
$\lambda\neq0$ we have $\lambda-a=\lambda(1-\lambda^{-1}a)$, and by {prf:ref}`prop-quasi-regular-units`(1) this is invertible in
$A^+$ if and only if $-\lambda^{-1}a$ is quasi-regular in $A$. This proves the first equality in (1), and the second follows by
{prf:ref}`prop-spectrum-translations`. If $A$ has a unit $e$ and $\lambda\neq0$, then $\lambda e-a=\lambda(e-\lambda^{-1}a)$ is
invertible in $A$ if and only if $-\lambda^{-1}a$ is quasi-regular, by {prf:ref}`prop-quasi-regular-units`(2). This proves (2).
:::

:::{prf:proposition} Rules for the quasi-spectrum
:label: prop-quasi-spectrum-rules

Let $A$ and $B$ be algebras over $K$.

1. If $\varphi\colon A\to B$ is a homomorphism, then $\sigma'_B(\varphi(a))\subseteq\sigma'_A(a)$ for every $a\in A$, with equality if
   $\varphi$ is bijective. If $\varphi\colon A\to K$ is a homomorphism, then $\varphi(a)\in\sigma'_A(a)$.
1. $\sigma'(\mu a)=\mu\,\sigma'(a)$ for all $a\in A$ and $\mu\in K$.
1. $\sigma'(ab)=\sigma'(ba)$ for all $a,b\in A$.
1. If $a=(a_i)_{i\in I}$ is an element of the product of a non-empty family $(A_i)_{i\in I}$ of algebras over $K$, then
   $\sigma'(a)=\bigcup_{i\in I}\sigma'(a_i)$.
1. If $a\in A$ and $a^2=a$, then $\sigma'(a)\subseteq\{0,1\}$.
:::

:::{prf:proof}
(1) If $\lambda\neq0$ and $-\lambda^{-1}a$ is quasi-regular, then so is $\varphi(-\lambda^{-1}a)=-\lambda^{-1}\varphi(a)$, by
{prf:ref}`prop-quasi-regular-units`(3). This gives the inclusion; for bijective $\varphi$ apply it to $\varphi^{-1}$ as well. Now
let $\varphi\colon A\to K$ be a homomorphism and suppose that $\lambda=\varphi(a)\neq0$. Then $\varphi(-\lambda^{-1}a)=-1$, and $-1$ is
not quasi-regular in $K$, because $1+(-1)=0$ is not invertible. So $-\lambda^{-1}a$ is not quasi-regular, and $\lambda\in\sigma'(a)$.

(2) For $\mu=0$ both sides are $\{0\}$, because $0$ is quasi-regular. For $\mu\neq0$ and $\lambda\neq0$ we have
$-(\mu\lambda)^{-1}(\mu a)=-\lambda^{-1}a$.

(3) By {prf:ref}`thm-quasi-spectrum-unitisation` the two sides are the spectra of $ab$ and $ba$ in $A^+$, and both contain $0$. Their
other elements agree by {prf:ref}`prop-spectrum-product-commutation`.

(4) An element of the product is quasi-regular if and only if all its coordinates are. Apply this to $-\lambda^{-1}a$ for $\lambda\neq0$.

(5) Apply {prf:ref}`cor-algebraic-spectrum` to $a$ in $A^+$, and {prf:ref}`thm-quasi-spectrum-unitisation`.
:::

:::{prf:definition} Normed algebra
:label: def-normed-algebra

A *normed algebra* over $\mathbb{F}$ is an algebra $A$ over $\mathbb{F}$ with a norm such that $\|ab\|\leq\|a\|\,\|b\|$ for all
$a,b\in A$. If the norm is complete, $A$ is a *Banach algebra* over $\mathbb{F}$. For $\mathbb{F}=\mathbb{C}$ this is
{prf:ref}`def-banach-algebra`. If $A$ has a unit $1\neq0$, then $\|1\|\leq\|1\|^2$ gives $\|1\|\geq1$; it is not assumed that
$\|1\|=1$.
:::

:::{prf:proposition} A norm with $\|1\|=1$
:label: prop-unital-renorming

Let $A$ be a normed algebra over $\mathbb{F}$ with a unit $1\neq0$. For $a\in A$ let $L_a$ be the operator $L_ab=ab$ on $A$. Then
$a\mapsto\|L_a\|$ is a norm on $A$ that is equivalent to the given one, it makes $A$ a normed algebra, and it takes the value $1$ at the
unit. More precisely,

$$
\|1\|^{-1}\|a\|\leq\|L_a\|\leq\|a\|\qquad(a\in A).
$$
:::

:::{prf:proof}
From $\|ab\|\leq\|a\|\,\|b\|$ we get $\|L_a\|\leq\|a\|$, and $a=L_a1$ gives $\|a\|\leq\|L_a\|\,\|1\|$. The map $a\mapsto L_a$ is linear,
injective, and multiplicative, and $L_1$ is the identity operator. So the claims follow from the properties of the operator norm.
:::

:::{prf:proposition} The unitisation of a Banach algebra
:label: prop-l1-unitisation

Let $A$ be a normed algebra over $\mathbb{F}$. Then

$$
\|\lambda+a\|_1=|\lambda|+\|a\|\qquad(\lambda\in\mathbb{F},\ a\in A)
$$

makes $A^+$ a normed algebra over $\mathbb{F}$ with $\|1\|_1=1$, and the inclusion of $A$ in $A^+$ is isometric. If $A$ is a Banach
algebra, then so is $A^+$.
:::

:::{prf:proof}
The space $(A^+,\|\cdot\|_1)$ is the direct sum of $\mathbb{F}$ and $A$ with the norm $\|\cdot\|_1$, which is complete if $A$ is
({prf:ref}`prop-direct-sums-banach`). For the product we have

$$
\|(\lambda+a)(\mu+b)\|_1\leq|\lambda\mu|+|\lambda|\,\|b\|+|\mu|\,\|a\|+\|a\|\,\|b\|,
$$

and the right side is $\|\lambda+a\|_1\|\mu+b\|_1$. The remaining claims are clear.
:::

A normed algebra $A$ is called *regular* here if $\|a\|=\sup\{\|ab\|:b\in A,\ \|b\|\leq1\}$ for every $a\in A$. If $A$ has a unit of
norm $1$, it is regular.

:::{prf:proposition} Unitisation by multiplication operators
:label: prop-regular-unitisation

Let $A$ be a normed algebra over $\mathbb{F}$ with

$$
\|a\|=\sup\{\|ab\|:b\in A,\ \|b\|\leq1\}\qquad(a\in A).
$$

For $x\in A^+$ let $L_x$ be the operator $L_xb=xb$ on $A$. Then

$$
\|\lambda+a\|_r=\max\{|\lambda|,\,\|L_{\lambda+a}\|\}
$$

makes $A^+$ a normed algebra over $\mathbb{F}$ with $\|1\|_r=1$, and the inclusion of $A$ in $A^+$ is isometric. The norm satisfies

$$
\tfrac12\max\{|\lambda|,\|a\|\}\leq\|\lambda+a\|_r\leq2\max\{|\lambda|,\|a\|\}.
$$

So it is equivalent to the norm of {prf:ref}`prop-l1-unitisation`, and it is complete if $A$ is a Banach algebra.
:::

:::{prf:proof}
The map $a\mapsto(0,L_a)$ is a homomorphism of $A$ into the algebra $\mathbb{F}\times B(A)$, whose unit is $(1,I)$. By
{prf:ref}`prop-unitisation-universal` and because $L_{\lambda+a}=\lambda I+L_a$, it extends to the unital homomorphism
$S(\lambda+a)=(\lambda,L_{\lambda+a})$ of $A^+$ into $\mathbb{F}\times B(A)$. By hypothesis $\|L_a\|=\|a\|$ for $a\in A$. So $S$ is
injective: if $S(\lambda+a)=0$, then $\lambda=0$ and $\|a\|=\|L_a\|=0$. The maximum of the norms of the two coordinates is an algebra norm
on $\mathbb{F}\times B(A)$, and $\|x\|_r$ is its value at $S(x)$. Hence $\|\cdot\|_r$ is an algebra norm on $A^+$, with
$\|1\|_r=\max\{1,\|I\|\}=1$ and $\|a\|_r=\|L_a\|=\|a\|$ for $a\in A$.

The upper estimate follows from $\|\lambda+a\|_r\leq\|\lambda\|_r+\|a\|_r=|\lambda|+\|a\|$. For the lower one,
$|\lambda|\leq\|\lambda+a\|_r$, and $\|a\|=\|(\lambda+a)-\lambda\|_r\leq\|\lambda+a\|_r+|\lambda|\leq2\|\lambda+a\|_r$. Since
$\max\{|\lambda|,\|a\|\}\leq|\lambda|+\|a\|\leq2\max\{|\lambda|,\|a\|\}$, the norms $\|\cdot\|_r$ and $\|\cdot\|_1$ are equivalent, and
the last claim follows from {prf:ref}`prop-l1-unitisation`.
:::

:::{prf:theorem} Spectra are compact
:label: thm-quasi-spectrum-compact

Let $A$ be a Banach algebra over $\mathbb{F}$, and let $a\in A$.

1. The quasi-spectrum $\sigma'(a)$ is a compact subset of $\{\lambda\in\mathbb{F}:|\lambda|\leq\|a\|\}$.
1. If $A$ has a unit, then $\sigma(a)$ is a compact subset of $\{\lambda\in\mathbb{F}:|\lambda|\leq\|a\|\}$.
:::

:::{prf:proof}
First let $B$ be a Banach algebra over $\mathbb{F}$ with a unit. If $x\in B$ and $\|x\|<1$, then the series $\sum_{n\geq1}x^n$ converges
absolutely, and $1+\sum_{n\geq1}x^n$ is an inverse of $1-x$. If $u\in B$ is invertible and $\|v-u\|<\|u^{-1}\|^{-1}$, then
$v=u(1-u^{-1}(u-v))$ is invertible. So the set of the invertible elements of $B$ is open. For $b\in B$, the map $\lambda\mapsto\lambda1-b$
is continuous, so $\sigma_B(b)$ is closed. If $|\lambda|>\|b\|$, then $\lambda1-b=\lambda(1-\lambda^{-1}b)$ is invertible. So
$\sigma_B(b)$ is a closed and bounded subset of $\mathbb{F}$, contained in $\{|\lambda|\leq\|b\|\}$. This proves (2), and, with $B=A^+$
and the norm of {prf:ref}`prop-l1-unitisation`, also (1), because $\sigma'_A(a)=\sigma_{A^+}(a)$ by
{prf:ref}`thm-quasi-spectrum-unitisation`.
:::

By definition $\sigma'(a)$ always contains $0$. The spectrum of an element of a Banach algebra with unit over $\mathbb{R}$ can be empty;
see {prf:ref}`ex-gelfand-radius`(1).

:::{prf:example} Two algebras without unit
:label: ex-quasi-spectra

1. Let $X$ be a locally compact Hausdorff space that is not empty, and let $C_0(X,\mathbb{F})$ be the Banach algebra of the continuous
   functions $f\colon X\to\mathbb{F}$ that vanish at infinity, with the pointwise operations and the norm $\|f\|=\sup_x|f(x)|$. Then
   $\sigma'(f)=f(X)\cup\{0\}$ for every $f$. Indeed, evaluation at $x\in X$ is a homomorphism to $\mathbb{F}$, so $f(x)\in\sigma'(f)$ by
   {prf:ref}`prop-quasi-spectrum-rules`(1). Let $\lambda\notin f(X)\cup\{0\}$ and $g=-\lambda^{-1}f$. Then $1+g$ has no zero, and
   $|1+g|\geq\tfrac12$ outside a compact set, so $|1+g|\geq\delta$ on $X$ for some $\delta>0$. Hence $-g/(1+g)$ is a continuous function
   that vanishes at infinity, and it is a quasi-inverse of $g$. So $\lambda\notin\sigma'(f)$.
1. Let $E$ be a Banach space over $\mathbb{F}$, with the product $xy=0$ for all $x,y\in E$. This is a Banach algebra in which $-x$ is a
   quasi-inverse of $x$. So all its elements are quasi-regular, and $\sigma'(x)=\{0\}$ for every $x\in E$.
:::

% history

Gelfand's paper on normed rings of 1941 assumes a complete norm and a unit. Its first theorem says that the unit may be given the norm
$1$, with the proof of {prf:ref}`prop-unital-renorming` (Satz 1 of {cite}`Gelfand1941`). In 1949 Kaplansky developed the theory for real
and complex normed algebras without assuming a unit. Kaplansky took the terms quasi-inverse and quasi-regular, and the operation
$x\circ y$, from the work of Jacobson on the radical, and defined the non-zero part of the spectrum of an element $x$ by the condition
that $-\lambda^{-1}x$ has no quasi-inverse (Sections 2 and 3 of {cite}`Kaplansky1949Normed`). Jacobson's paper on the radical of an arbitrary
ring had appeared in 1945 {cite:p}`Jacobson1945Radical`. Kaplansky counted $0$ in the spectrum unless there is a unit and the element is
invertible; in the quasi-spectrum, as it is defined here, $0$ is always present.

The unitisation with the norm $|\lambda|+\|a\|$ is described by Rudin and by Dales (Section 10.1 of {cite}`Rudin1991`,
Section 2.1 of {cite}`Dales2000`).

% formalisation-note

The algebraic part of this page is formalised in Mathlib, in the files `Mathlib/Algebra/Algebra/Unitization.lean` and
`Mathlib/Algebra/Algebra/Spectrum/Quasispectrum.lean` by Jireh Loreaux and `Mathlib/Algebra/Algebra/Spectrum/Pi.lean` by
Frédéric Dupuis. The norms on the unitisation and the compactness of the spectra are in the files
`Mathlib/Analysis/Normed/Algebra/UnitizationL1.lean`, `Mathlib/Analysis/Normed/Algebra/Unitization.lean`, and
`Mathlib/Analysis/Normed/Algebra/Spectrum.lean`, also by Jireh Loreaux. The two inequalities
of {prf:ref}`prop-unital-renorming` are linked to Tau Ceti, to the file
`TauCeti/Analysis/Normed/Algebra/LeftRegularNorm.lean`.
