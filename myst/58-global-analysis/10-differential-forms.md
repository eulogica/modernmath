(sec-differential-forms)=
# Differential forms

A differential form of degree $k$ on an open subset of $\mathbb{R}^n$ assigns to every point an alternating form of $k$ variables. Such forms can be multiplied, differentiated, and pulled back along
differentiable maps, and the three operations are compatible with each other. In dimension three the exterior derivative contains the gradient, the curl, and the divergence of vector calculus, and the
equation $d(d\omega)=0$ contains the equations $\operatorname{curl}\operatorname{grad}f=0$ and $\operatorname{div}\operatorname{curl}X=0$. The converse question, whether a form $\omega$ of positive degree with $d\omega=0$ is an
exterior derivative, depends on the shape of the open set. The answer is yes on star-shaped sets, by the Poincaré lemma, and in general no.

This page contains the following statements.

* {prf:ref}`def-differential-forms`: differential forms, products, and the forms $dx_I$.
* {prf:ref}`prop-forms-coordinates`: coefficients, and the rules for products.
* {prf:ref}`def-exterior-derivative`: the exterior derivative.
* {prf:ref}`thm-exterior-derivative-rules`: the formula in coordinates, the product rule, $d(d\omega)=0$, and a characterisation of $d$.
* {prf:ref}`def-pullback-of-forms`: the pullback of a form.
* {prf:ref}`thm-pullback-of-forms`: compatibility of the pullback with products and with $d$, and the Jacobian determinant.
* {prf:ref}`prop-grad-curl-div`: gradient, curl, and divergence.
* {prf:ref}`def-closed-exact-forms`: closed forms and exact forms.
* {prf:ref}`ex-solid-angle-form`: a closed form on $\mathbb{R}^n\setminus\{0\}$ that is not exact.
* {prf:ref}`thm-poincare-lemma-for-forms`: the Poincaré lemma with a homotopy operator.
* {prf:ref}`cor-potentials-star-shaped`: potentials and vector potentials.
* {prf:ref}`thm-exterior-derivative-vector-fields`: the exterior derivative and vector fields.
* {prf:ref}`ex-computations-with-forms`: polar coordinates, and forms on $\mathbb{R}^3$ and $\mathbb{R}^4$.

The products of alternating maps are on [](#sec-products-of-alternating-maps). One-forms, their integrals along curves, and the Poincaré lemma for them are on [](#sec-curve-integrals). The page treats forms with real values on open
subsets of $\mathbb{R}^n$. Forms on manifolds and their integrals are treated on [](#sec-differential-forms-on-manifolds).

**Conventions.** The numbers $m,n,p$ are positive integers, $U\subseteq\mathbb{R}^n$ is an open set, and $e_1,\dots,e_n$ is the standard basis of $\mathbb{R}^n$. For $k\geq0$ let
$\operatorname{Alt}^k(\mathbb{R}^n)=\operatorname{Alt}^k(\mathbb{R}^n;\mathbb{R})$ be the space of the alternating $k$-linear forms on $\mathbb{R}^n$, so that $\operatorname{Alt}^0(\mathbb{R}^n)=\mathbb{R}$ ({prf:ref}`def-alternating-map`). It has finite
dimension, and all its norms are equivalent. All linear and multilinear maps between finite-dimensional spaces are bounded. Differentiability and the class $C^r$, for $0\leq r\leq\infty$, are those of {prf:ref}`def-differentiability-normed-spaces`
and {prf:ref}`def-higher-frechet-derivatives`, with $\infty\pm1=\infty$. We write $\partial_jf(x)=Df(x)e_j$. A map that is differentiable in a neighbourhood of $x$ and whose derivative is differentiable at $x$ is called twice differentiable at $x$. A hat over a variable or a factor means that it is left out.

(sec-forms-and-products)=
## Forms and their products

:::{prf:definition} Differential forms
:label: def-differential-forms

Let $k\geq0$. A *differential form of degree $k$* on $U$, or *$k$-form*, is a map $\omega\colon U\to\operatorname{Alt}^k(\mathbb{R}^n)$. It is of class $C^r$ if it is of class $C^r$ as a map into the normed space $\operatorname{Alt}^k(\mathbb{R}^n)$, and *smooth*
if it is of class $C^\infty$. The $0$-forms are the real functions on $U$.

Forms of the same degree are added pointwise. The *product* of a $k$-form $\omega$ and an $l$-form $\lambda$ on $U$ is the $(k+l)$-form $\omega\wedge\lambda$ with
$(\omega\wedge\lambda)(x)=\omega(x)\wedge\lambda(x)$ for $x\in U$. For a function $f$ and a form $\omega$ on $U$ we write $f\omega$ for $f\wedge\omega$, which is the form $x\mapsto f(x)\omega(x)$.

For a differentiable function $f\colon U\to\mathbb{R}$ let $df$ be the one-form $x\mapsto Df(x)$. The function $x\mapsto x_i$ is also denoted by $x_i$. So $dx_i$ is the constant one-form with $dx_i(x)(v)=v_i$. For a set $I=\{i_1<\dots<i_k\}\subseteq\{1,\dots,n\}$ let
$dx_I=dx_{i_1}\wedge\dots\wedge dx_{i_k}$, and let $dx_\emptyset=1$.
:::

The one-forms are the one-forms of {prf:ref}`def-curve-integral` with values in $\mathbb{R}$. For $n\geq2$ we have $(dx_1\wedge dx_2)(x)(v,w)=v_1w_2-v_2w_1$. On a smooth manifold $M$ a smooth form of degree $k$ is a smooth section of the bundle with the fibres
$\operatorname{Alt}^k(T_pM;\mathbb{R})$, which {prf:ref}`thm-operations-smooth-vector-bundles` provides for $k\geq1$. For $k=0$ it is a smooth function. For $M=U$ and $T_xU=\mathbb{R}^n$ these are the smooth $k$-forms of the definition.

:::{prf:proposition} Coefficients and products
:label: prop-forms-coordinates

Let $k,l\geq0$, and let $\omega$ be a $k$-form and $\lambda$ an $l$-form on $U$.

1. There is exactly one family of functions $a_I\colon U\to\mathbb{R}$, where $I$ runs through the subsets of $\{1,\dots,n\}$ with $k$ elements, such that

   $$
     \omega=\sum_Ia_I\,dx_I.
   $$

   For $I=\{i_1<\dots<i_k\}$ we have $a_I(x)=\omega(x)(e_{i_1},\dots,e_{i_k})$. The form $\omega$ is of class $C^r$, or differentiable at a point, if and only if all functions $a_I$ are. If $k>n$, then $\omega=0$. If $f\colon U\to\mathbb{R}$ is differentiable, then $df=\sum_{i=1}^n\partial_if\,dx_i$.
1. If $\omega$ and $\lambda$ are of class $C^r$, or differentiable at a point, then so is $\omega\wedge\lambda$. The product is associative and bilinear, $(f\omega)\wedge\lambda=f(\omega\wedge\lambda)=\omega\wedge(f\lambda)$ for every function $f$ on $U$, and $\lambda\wedge\omega=(-1)^{kl}\omega\wedge\lambda$. If $k$ is odd, then $\omega\wedge\omega=0$.
1. Let $I$ and $J$ be subsets of $\{1,\dots,n\}$. If $I\cap J\neq\emptyset$, then $dx_I\wedge dx_J=0$. If $I\cap J=\emptyset$, then $dx_I\wedge dx_J=(-1)^sdx_{I\cup J}$, where $s$ is the number of the pairs $(i,j)\in I\times J$ with $i>j$.

:::

:::{prf:proof}
(1) At every point $x$ the first two claims are the expansion of the alternating form $\omega(x)$ with respect to the basis $e_1,\dots,e_n$ in {prf:ref}`prop-products-of-linear-maps-and-determinants`(3), because the linear forms $v\mapsto v_i$ are the coordinate forms of this basis. For $k>n$ there are no sets $I$, and $\omega=0$. The maps

$$
\begin{aligned}
\operatorname{Alt}^k(\mathbb{R}^n)&\to\mathbb{R}^{\binom nk},&\alpha&\mapsto\bigl(\alpha(e_{i_1},\dots,e_{i_k})\bigr)_I,\\
\mathbb{R}^{\binom nk}&\to\operatorname{Alt}^k(\mathbb{R}^n),&(y_I)_I&\mapsto\sum_Iy_I\,dx_I,
\end{aligned}
$$

are linear and inverse to each other. Compositions with linear maps preserve the class $C^r$ and differentiability at a point, and a map into $\mathbb{R}^N$ has one of these properties if and only if its components have it ({prf:ref}`prop-ck-maps`(3), {prf:ref}`prop-derivative-linear-bilinear`, and {prf:ref}`thm-chain-rule-normed`). The last claim holds because
$df(x)(e_i)=\partial_if(x)$.

(2) The map $(\alpha,\beta)\mapsto\alpha\wedge\beta$ from $\operatorname{Alt}^k(\mathbb{R}^n)\times\operatorname{Alt}^l(\mathbb{R}^n)$ to $\operatorname{Alt}^{k+l}(\mathbb{R}^n)$ is bilinear by {prf:ref}`thm-product-of-alternating-maps`(1), and it is bounded. So the first claim follows from {prf:ref}`prop-ck-maps` and {prf:ref}`cor-product-rule`.
The other claims hold at every point by {prf:ref}`thm-product-of-alternating-maps` and {prf:ref}`prop-exchange-and-associativity-of-products-of-alternating-maps`.

(3) By (2) we have $dx_i\wedge dx_j=-dx_j\wedge dx_i$ and $dx_i\wedge dx_i=0$. The form $dx_I\wedge dx_J$ is a product of forms $dx_i$, in which the indices of $I$ come first and then those of $J$, both in increasing order. If $i>j$ are two neighbouring indices in the wrong order, we exchange the two factors. Then the sign changes, and the number of the pairs of
places whose indices are in the wrong order decreases by one. This number is $s$ at the beginning. After $s$ steps the indices do not decrease. If $I\cap J=\emptyset$, the product is now $dx_{I\cup J}$. If $I$ and $J$ have a common element, two neighbouring factors are equal, and the product is $0$.
:::

(sec-exterior-derivative-of-forms)=
## The exterior derivative

:::{prf:definition} Exterior derivative
:label: def-exterior-derivative

Let $k\geq0$, and let $\omega$ be a $k$-form on $U$ that is differentiable at $x\in U$. The *exterior derivative* of $\omega$ at $x$ is the alternating form $d\omega(x)\in\operatorname{Alt}^{k+1}(\mathbb{R}^n)$ such that for all $v_0,\dots,v_k\in\mathbb{R}^n$

$$
d\omega(x)(v_0,\dots,v_k)=\sum_{i=0}^k(-1)^i\bigl(D\omega(x)v_i\bigr)(v_0,\dots,\widehat{v_i},\dots,v_k).
$$

If $\omega$ is differentiable at every point of $U$, then the $(k+1)$-form $d\omega$ on $U$ is the *exterior derivative* of $\omega$.
:::

In the notation of {prf:ref}`prop-alternating-uncurrying` we have $d\omega(x)=(D\omega(x))^\wedge$. By this proposition $d\omega(x)$ is alternating, and $T\mapsto T^\wedge$ is a bounded linear map. So $d\omega$ is of class $C^r$ if $\omega$ is of class $C^{r+1}$ ({prf:ref}`prop-ck-maps`(3)). For a function $f$ the exterior
derivative is the one-form $df$ of {prf:ref}`def-differential-forms`. For a one-form it is $d\omega(x)(u,v)=(D\omega(x)u)v-(D\omega(x)v)u$. Hence a differentiable one-form is closed in the sense of {prf:ref}`def-closed-one-form` if and only if $d\omega=0$.

:::{prf:theorem} Rules for the exterior derivative
:label: thm-exterior-derivative-rules

Let $k,l\geq0$, let $\omega$ be a $k$-form and $\lambda$ an $l$-form on $U$, and let $x\in U$.

1. If $\omega=\sum_Ia_I\,dx_I$ is differentiable at $x$, then

   $$
     d\omega(x)=\sum_{j=1}^ndx_j\wedge\partial_j\omega(x)=\sum_Ida_I(x)\wedge dx_I=\sum_I\sum_{j=1}^n\partial_ja_I(x)\,dx_j\wedge dx_I.
   $$

1. The exterior derivative at $x$ is linear on the space of the $k$-forms that are differentiable at $x$. If $\omega$ and $\lambda$ are differentiable at $x$, then

   $$
     d(\omega\wedge\lambda)(x)=d\omega(x)\wedge\lambda(x)+(-1)^k\omega(x)\wedge d\lambda(x).
   $$

1. If $\omega$ is twice differentiable at $x$, then $d(d\omega)(x)=0$. In particular $d(d\omega)=0$ on $U$ if $\omega$ is of class $C^2$.
1. For every $q\geq0$ let $\delta$ be a linear map from the space of the smooth $q$-forms on $U$ to the space of the smooth $(q+1)$-forms on $U$. Suppose that $\delta f=df$ for smooth functions $f$, that $\delta(\delta f)=0$ for smooth functions $f$, and that $\delta(\alpha\wedge\beta)=\delta\alpha\wedge\beta+(-1)^q\alpha\wedge\delta\beta$ for all
   smooth forms $\alpha$ of degree $q$ and $\beta$ of any degree. Then $\delta=d$.

:::

:::{prf:proof}
(1) Let $\varphi$ be a linear form on $\mathbb{R}^n$ and $\alpha\in\operatorname{Alt}^k(\mathbb{R}^n)$. In the sum over shuffles in {prf:ref}`def-product-of-alternating-maps`, a $(1,k)$-shuffle is determined by its first value. If the variables are numbered from $0$ to $k$ and the first value is $i$, its sign is $(-1)^i$. So

$$
(\varphi\wedge\alpha)(v_0,\dots,v_k)=\sum_{i=0}^k(-1)^i\varphi(v_i)\,\alpha(v_0,\dots,\widehat{v_i},\dots,v_k).
$$

Since $D\omega(x)v=\sum_{j=1}^nv_j\,\partial_j\omega(x)=\sum_{j=1}^ndx_j(v)\,\partial_j\omega(x)$, this gives the first equation. The forms $dx_I$ are constant, so $\partial_j\omega(x)=\sum_I\partial_ja_I(x)\,dx_I$, and the other equations follow from $da_I(x)=\sum_j\partial_ja_I(x)\,dx_j$.

(2) The derivative $D\omega(x)$ depends linearly on $\omega$, and so does $d\omega(x)$. By {prf:ref}`cor-product-rule` we have $\partial_j(\omega\wedge\lambda)(x)=\partial_j\omega(x)\wedge\lambda(x)+\omega(x)\wedge\partial_j\lambda(x)$. By {prf:ref}`prop-forms-coordinates`(2) we have
$dx_j\wedge\omega(x)=(-1)^k\omega(x)\wedge dx_j$. So the first equation in (1), applied to $\omega\wedge\lambda$, $\omega$, and $\lambda$, gives

$$
\begin{aligned}
d(\omega\wedge\lambda)(x)&=\sum_{j=1}^ndx_j\wedge\partial_j\omega(x)\wedge\lambda(x)+(-1)^k\sum_{j=1}^n\omega(x)\wedge dx_j\wedge\partial_j\lambda(x)\\
&=d\omega(x)\wedge\lambda(x)+(-1)^k\omega(x)\wedge d\lambda(x).
\end{aligned}
$$

(3) In a neighbourhood of $x$ we have $d\omega=\sum_jdx_j\wedge\partial_j\omega$ by (1), and the maps $\partial_j\omega$ are differentiable at $x$. By (1) for the form $d\omega$,

$$
d(d\omega)(x)=\sum_{i=1}^n\sum_{j=1}^ndx_i\wedge dx_j\wedge\partial_i\partial_j\omega(x).
$$

By {prf:ref}`thm-symmetric-second-derivative`(2) we have $\partial_i\partial_j\omega(x)=D^2\omega(x)(e_i,e_j)=\partial_j\partial_i\omega(x)$, and $dx_i\wedge dx_j=-dx_j\wedge dx_i$. So the summands for $(i,j)$ and $(j,i)$ cancel each other, and those with $i=j$ are $0$.

(4) We have $\delta(dx_i)=\delta(\delta x_i)=0$. By the product rule and induction on the number of the factors $\delta(dx_I)=0$ for every non-empty set $I$, and $\delta(dx_\emptyset)=\delta1=d1=0$. Hence $\delta(a\,dx_I)=\delta(a\wedge dx_I)=da\wedge dx_I$ for smooth functions $a$. By linearity and (1) we have $\delta\omega=d\omega$ for all smooth forms $\omega$.
:::

:::{prf:definition} Pullback of forms
:label: def-pullback-of-forms

Let $V\subseteq\mathbb{R}^m$ be open, let $f\colon U\to V$ be a differentiable map, and let $\omega$ be a $k$-form on $V$. The *pullback* of $\omega$ along $f$ is the $k$-form $f^*\omega$ on $U$ such that for $x\in U$ and $v_1,\dots,v_k\in\mathbb{R}^n$

$$
(f^*\omega)(x)(v_1,\dots,v_k)=\omega(f(x))\bigl(Df(x)v_1,\dots,Df(x)v_k\bigr).
$$

For $k=0$ this means $f^*\omega=\omega\circ f$.
:::

:::{prf:theorem} Rules for the pullback
:label: thm-pullback-of-forms

Let $V\subseteq\mathbb{R}^m$ be open, let $f\colon U\to V$ be a differentiable map with the components $f_1,\dots,f_m$, and let $y_1,\dots,y_m$ be the coordinates in $\mathbb{R}^m$. Let $\omega$ be a $k$-form and $\lambda$ an $l$-form on $V$.

1. The map $\omega\mapsto f^*\omega$ is linear, and $f^*(\omega\wedge\lambda)=f^*\omega\wedge f^*\lambda$. If $W\subseteq\mathbb{R}^p$ is open, $g\colon V\to W$ is differentiable, and $\mu$ is a form on $W$, then $(g\circ f)^*\mu=f^*(g^*\mu)$.
1. If $\omega=\sum_Ib_I\,dy_I$, then

   $$
     f^*\omega=\sum_{I=\{i_1<\dots<i_k\}}(b_I\circ f)\,df_{i_1}\wedge\dots\wedge df_{i_k}.
   $$

   If $\omega$ is of class $C^r$ and $f$ is of class $C^{r+1}$, then $f^*\omega$ is of class $C^r$.
1. Let $x\in U$ and $A=Df(x)$. If $f$ is twice differentiable at $x$ and $\omega$ is differentiable at $f(x)$, then $f^*\omega$ is differentiable at $x$, and for all $v_0,\dots,v_k\in\mathbb{R}^n$ we have

   $$
     d(f^*\omega)(x)(v_0,\dots,v_k)=d\omega(f(x))(Av_0,\dots,Av_k).
   $$

   So if $f$ is of class $C^2$ and $\omega$ is of class $C^1$, then

   $$
     d(f^*\omega)=f^*(d\omega).
   $$

1. If $m=n$ and $b\colon V\to\mathbb{R}$ is a function, then

   $$
     f^*(b\,dy_1\wedge\dots\wedge dy_n)=(b\circ f)\,\det(Df)\,dx_1\wedge\dots\wedge dx_n.
   $$


:::

:::{prf:proof}
(1) The linearity is clear. The product is compatible with the linear map $Df(x)$ by {prf:ref}`thm-product-of-alternating-maps`(3). The last claim follows from $D(g\circ f)(x)=Dg(f(x))Df(x)$.

(2) We have $f^*(dy_i)(x)(v)=dy_i(Df(x)v)=Df_i(x)v$, that is, $f^*(dy_i)=df_i$. With (1) this gives the formula. If $\omega$ is of class $C^r$ and $f$ is of class $C^{r+1}$, then the functions $b_I\circ f$ and the forms $df_i=Df_i$ are of class $C^r$, and so are their products ({prf:ref}`prop-ck-maps` and {prf:ref}`prop-forms-coordinates`).

(3) For $\alpha\in\operatorname{Alt}^q(\mathbb{R}^m)$ let $A^*\alpha\in\operatorname{Alt}^q(\mathbb{R}^n)$ be the form $(v_1,\dots,v_q)\mapsto\alpha(Av_1,\dots,Av_q)$. The functions $b_I$ are differentiable at $f(x)$, and $b_I\circ f$ is differentiable at $x$ with $d(b_I\circ f)(x)=A^*(db_I(f(x)))$ by the chain rule. The one-forms $df_i$ are differentiable at $x$, and $d(df_i)(x)=0$ by {prf:ref}`thm-exterior-derivative-rules`(3). By the product rule and induction on $k$, the form $df_{i_1}\wedge\dots\wedge df_{i_k}$ is differentiable
at $x$, and its exterior derivative at $x$ is $0$. By (2) and the product rule,

$$
\begin{aligned}
d(f^*\omega)(x)&=\sum_Id(b_I\circ f)(x)\wedge df_{i_1}(x)\wedge\dots\wedge df_{i_k}(x)\\
&=A^*\Bigl(\sum_Idb_I(f(x))\wedge dy_I\Bigr)=A^*\bigl(d\omega(f(x))\bigr).
\end{aligned}
$$

(4) By (2) the left side is $(b\circ f)\,df_1\wedge\dots\wedge df_n$. The coefficient of $dx_1\wedge\dots\wedge dx_n$ in $(df_1\wedge\dots\wedge df_n)(x)$ is the value at $(e_1,\dots,e_n)$ ({prf:ref}`prop-forms-coordinates`(1)), and this is $\det(\partial_jf_i(x))$ by {prf:ref}`prop-products-of-linear-maps-and-determinants`(2).
:::

Item (4) contains the factor that occurs in the change of variables in integrals, with its sign. If $f$ is a diffeomorphism of class $C^2$, item (3) says that the exterior derivative does not depend on the coordinates.

(sec-vector-calculus-forms)=
## Vector calculus in dimension three

On $\mathbb{R}^3$ let $x\cdot y$ be the standard inner product and $x\times y$ the vector product of {prf:ref}`ex-cross-product`.

:::{prf:proposition} Gradient, curl, and divergence
:label: prop-grad-curl-div

Let $U\subseteq\mathbb{R}^3$ be open, let $X=(X_1,X_2,X_3)$ and $Y$ be maps $U\to\mathbb{R}^3$, and let $f\colon U\to\mathbb{R}$ be a function. Let $\nu=dx_1\wedge dx_2\wedge dx_3$, and let

$$
\begin{aligned}
\lambda_X&=X_1\,dx_1+X_2\,dx_2+X_3\,dx_3,\\
\omega_X&=X_1\,dx_2\wedge dx_3+X_2\,dx_3\wedge dx_1+X_3\,dx_1\wedge dx_2.
\end{aligned}
$$

If $f$ and $X$ are differentiable, let $\operatorname{grad}f=(\partial_1f,\partial_2f,\partial_3f)$, let $\operatorname{div}X=\partial_1X_1+\partial_2X_2+\partial_3X_3$, and let

$$
\operatorname{curl}X=(\partial_2X_3-\partial_3X_2,\ \partial_3X_1-\partial_1X_3,\ \partial_1X_2-\partial_2X_1).
$$

1. We have $\lambda_X(x)(v)=X(x)\cdot v$ and $\omega_X(x)(v,w)=\det(X(x),v,w)=(X(x)\times v)\cdot w$ for $x\in U$ and $v,w\in\mathbb{R}^3$. Every one-form on $U$ is $\lambda_X$ for exactly one $X$, every $2$-form is $\omega_X$ for exactly one $X$, and every $3$-form is $f\nu$ for exactly one $f$.
1. We have $\lambda_X\wedge\lambda_Y=\omega_{X\times Y}$ and $\lambda_X\wedge\omega_Y=(X\cdot Y)\,\nu$.
1. If $f$ and $X$ are differentiable, then

   $$
     df=\lambda_{\operatorname{grad}f},\qquad d\lambda_X=\omega_{\operatorname{curl}X},\qquad d\omega_X=(\operatorname{div}X)\,\nu.
   $$

1. If $f$ and $X$ are of class $C^2$, then $\operatorname{curl}(\operatorname{grad}f)=0$ and $\operatorname{div}(\operatorname{curl}X)=0$. If $f$, $X$, and $Y$ are differentiable, then

   $$
   \begin{aligned}
     \operatorname{curl}(fX)&=\operatorname{grad}f\times X+f\operatorname{curl}X,\\
     \operatorname{div}(fX)&=\operatorname{grad}f\cdot X+f\operatorname{div}X,\\
     \operatorname{div}(X\times Y)&=\operatorname{curl}X\cdot Y-X\cdot\operatorname{curl}Y.
   \end{aligned}
   $$


:::

:::{prf:proof}
(1) The formula for $\lambda_X$ is clear. By {prf:ref}`prop-products-of-linear-maps-and-determinants`(2) the form $\nu(x)$ is the determinant of three column vectors. By {prf:ref}`prop-contraction-of-alternating-maps`(3) its contraction with a vector $u$ is

$$
\iota_u\nu(x)=u_1\,dx_2\wedge dx_3-u_2\,dx_1\wedge dx_3+u_3\,dx_1\wedge dx_2 .
$$

With $u=X(x)$ this is $\omega_X(x)$, so $\omega_X(x)(v,w)=\det(X(x),v,w)$. Expanding the determinant with respect to its last column, we get $(X(x)\times v)\cdot w$. The forms $dx_2\wedge dx_3$, $dx_3\wedge dx_1=-dx_1\wedge dx_3$, and $dx_1\wedge dx_2$ are, up to sign, the forms $dx_I$ with $|I|=2$. So the other claims follow from
{prf:ref}`prop-forms-coordinates`(1).

(2) The coefficient of $dx_2\wedge dx_3$ in $\lambda_X\wedge\lambda_Y$ is $X_2Y_3-X_3Y_2$, and the other two are obtained by cyclic permutations of the indices. These are the components of $X\times Y$. We have $dx_1\wedge dx_2\wedge dx_3=dx_2\wedge dx_3\wedge dx_1=dx_3\wedge dx_1\wedge dx_2=\nu$, and products with a repeated factor are $0$. This gives the second formula.

(3) The first equation is in {prf:ref}`prop-forms-coordinates`(1). By {prf:ref}`thm-exterior-derivative-rules`(1) we have $d\lambda_X=\sum_{i,j}\partial_jX_i\,dx_j\wedge dx_i$. The coefficient of $dx_2\wedge dx_3$ is $\partial_2X_3-\partial_3X_2$, and the other two are obtained by cyclic permutations. In the same way $d\omega_X=\partial_1X_1\,\nu+\partial_2X_2\,\nu+\partial_3X_3\,\nu$.

(4) By (3) the first two equations are $d(df)=0$ and $d(d\lambda_X)=0$ ({prf:ref}`thm-exterior-derivative-rules`(3)). The other three are the product rule. Indeed

$$
\begin{aligned}
d(f\lambda_X)&=df\wedge\lambda_X+f\,d\lambda_X=\omega_{\operatorname{grad}f\times X}+\omega_{f\operatorname{curl}X},\\
d(f\omega_X)&=df\wedge\omega_X+f\,d\omega_X=(\operatorname{grad}f\cdot X+f\operatorname{div}X)\,\nu,\\
d(\lambda_X\wedge\lambda_Y)&=d\lambda_X\wedge\lambda_Y-\lambda_X\wedge d\lambda_Y=(\operatorname{curl}X\cdot Y-X\cdot\operatorname{curl}Y)\,\nu,
\end{aligned}
$$

where $\omega_{\operatorname{curl}X}\wedge\lambda_Y=\lambda_Y\wedge\omega_{\operatorname{curl}X}$ by {prf:ref}`prop-forms-coordinates`(2).
:::

(sec-closed-and-exact-forms)=
## Closed and exact forms

:::{prf:definition} Closed and exact forms
:label: def-closed-exact-forms

Let $k\geq0$. A differentiable $k$-form $\omega$ on $U$ is *closed* if $d\omega=0$. If $k\geq1$, a $k$-form $\omega$ on $U$ is *exact* if there is a $(k-1)$-form $\eta$ of class $C^1$ on $U$ with $d\eta=\omega$.
:::

For a continuous one-form “exact” has the same meaning as in {prf:ref}`def-closed-one-form`, because a differentiable function with a continuous derivative is of class $C^1$.

If $\eta$ is of class $C^2$, then $d\eta$ is closed ({prf:ref}`thm-exterior-derivative-rules`(3)). Every $n$-form that is differentiable is closed, because $\operatorname{Alt}^{n+1}(\mathbb{R}^n)=0$. A differentiable function $f$ is closed if and only if $Df=0$, that is, if and only if it is constant on every connected component of $U$ ({prf:ref}`cor-zero-derivative`). By the
product rule the product of two closed forms is closed. If $\omega=d\eta$ is exact and $\lambda$ is closed and of class $C^1$, then $\omega\wedge\lambda=d(\eta\wedge\lambda)$ is exact. By {prf:ref}`thm-pullback-of-forms`(3) pullbacks along maps of class $C^2$ take closed forms to closed forms and exact forms to exact forms.

:::{prf:example} The solid angle form
:label: ex-solid-angle-form

Let $n\geq2$, let $\nu=dx_1\wedge\dots\wedge dx_n$, and let $|x|$ be the Euclidean norm. On $\mathbb{R}^n\setminus\{0\}$ consider the smooth $(n-1)$-form

$$
\sigma(x)=|x|^{-n}\sum_{i=1}^n(-1)^{i-1}x_i\,dx_1\wedge\dots\wedge\widehat{dx_i}\wedge\dots\wedge dx_n,
$$

which is $|x|^{-n}\iota_x\nu$ by {prf:ref}`prop-contraction-of-alternating-maps`(3). It is closed, and it is not exact.

1. For a form $\gamma=\sum_{i=1}^n(-1)^{i-1}Z_i\,dx_1\wedge\dots\wedge\widehat{dx_i}\wedge\dots\wedge dx_n$ with differentiable functions $Z_i$ we have $d\gamma=\sum_i\partial_iZ_i\,\nu$. Indeed in $dx_j\wedge dx_1\wedge\dots\wedge\widehat{dx_i}\wedge\dots\wedge dx_n$ a factor is repeated if $j\neq i$, and for $j=i$ this product is $(-1)^{i-1}\nu$.
   For $\sigma$ we have $Z_i=|x|^{-n}x_i$ and $\partial_iZ_i=|x|^{-n}-n|x|^{-n-2}x_i^2$. The sum over $i$ is $n|x|^{-n}-n|x|^{-n}=0$. So $d\sigma=0$.
1. Let $h_0$ be the function of {prf:ref}`lem-smooth-step-function`(1) for $r=1$ and $s=2$, and let $g=h_0(1-h_0)$. This is a smooth function $g\colon\mathbb{R}\to[0,\infty)$ with $g(t)>0$ for $1<t<2$ and $g(t)=0$ for all other $t$. Let $G(t)=\int_0^tg(s)\,ds$ and $h(x)=G(|x|)$. The function $h$ is smooth on $\mathbb{R}^n\setminus\{0\}$, and $dh=g(|x|)\,|x|^{-1}\sum_jx_j\,dx_j$. As in (1) we obtain

   $$
     dh\wedge\sigma=g(|x|)\,|x|^{-1-n}\sum_{i=1}^nx_i^2\;\nu=g(|x|)\,|x|^{1-n}\,\nu .
   $$

   Suppose that $\sigma=d\eta$ for an $(n-2)$-form $\eta$ of class $C^1$ on $\mathbb{R}^n\setminus\{0\}$. The form $\gamma=dh\wedge\eta$ is of class $C^1$ and vanishes outside the set where $1\leq|x|\leq2$. We extend it by $0$ to a form of class $C^1$ on $\mathbb{R}^n$. By the product rule $d\gamma=-dh\wedge d\eta=-dh\wedge\sigma$. Let $\gamma$ have the coefficients
   $Z_i$ as in (1), and let $Q=[-3,3]^n$. The functions $Z_i$ vanish on the boundary of $Q$, and {prf:ref}`thm-divergence-theorem-on-boxes` gives

   $$
     0=\int_Q\sum_{i=1}^n\partial_iZ_i(x)\,dx=-\int_Qg(|x|)\,|x|^{1-n}\,dx .
   $$

   This is a contradiction, because the last integrand is continuous, nowhere negative, and positive for $1<|x|<2$. So $\sigma$ is not exact.
1. For $n=2$ we have $\sigma=|x|^{-2}(x_1\,dx_2-x_2\,dx_1)$, which is the one-form of {prf:ref}`ex-angular-form`. For $n=3$ we have $\sigma=\omega_X$ with the vector field $X(x)=|x|^{-3}x$, in the notation of {prf:ref}`prop-grad-curl-div`. For the map

   $$
     \Phi(\theta,\varphi)=(\sin\theta\cos\varphi,\ \sin\theta\sin\varphi,\ \cos\theta)
   $$

   from $\mathbb{R}^2$ to the unit sphere we have the following. Since $|\Phi|=1$ and
   $\partial_\theta\Phi\times\partial_\varphi\Phi=\sin\theta\,\Phi$, we get

   $$
     \Phi^*\sigma=\det(\Phi,\partial_\theta\Phi,\partial_\varphi\Phi)\,d\theta\wedge d\varphi=\sin\theta\,d\theta\wedge d\varphi .
   $$

   The integral of $\sin\theta$ over $[0,\pi]\times[0,2\pi]$ is $4\pi$, the area of the unit sphere.

:::

:::{prf:theorem} Poincaré lemma
:label: thm-poincare-lemma-for-forms

Let $U$ be star-shaped with respect to a point $c\in U$, that is, $c+t(x-c)\in U$ for all $x\in U$ and $t\in[0,1]$. For $k\geq1$ and a continuous $k$-form $\omega$ on $U$ let $K\omega$ be the $(k-1)$-form on $U$ with

$$
(K\omega)(x)(v_2,\dots,v_k)=\int_0^1t^{k-1}\,\omega\bigl(c+t(x-c)\bigr)(x-c,v_2,\dots,v_k)\,dt .
$$

1. If $\omega$ is of class $C^r$, then $K\omega$ is of class $C^r$.
1. If $\omega$ is of class $C^1$, then $d(K\omega)+K(d\omega)=\omega$. If $f\colon U\to\mathbb{R}$ is of class $C^1$, then $K(df)=f-f(c)$.
1. Let $k\geq1$ and $r\geq1$. Every closed $k$-form $\omega$ of class $C^r$ on $U$ is exact. More precisely, $\omega=d(K\omega)$, and $K\omega$ is of class $C^r$.
1. Let $V\subseteq\mathbb{R}^n$ be open, and let $\Psi\colon V\to U$ be a bijective map of class $C^2$ whose inverse is of class $C^2$. Then every closed $k$-form of class $C^1$ on $V$, with $k\geq1$, is exact.

:::

:::{prf:proof}
(1) The set $\Omega$ of the pairs $(t,x)\in\mathbb{R}\times U$ with $c+t(x-c)\in U$ is open and contains $[0,1]\times U$. Let $F\colon\Omega\to\operatorname{Alt}^{k-1}(\mathbb{R}^n)$ be the map $F(t,x)=t^{k-1}\,\iota_{x-c}\,\omega(c+t(x-c))$, where $\iota$ is the contraction. It is of class $C^r$ if $\omega$ is, because $(v,\alpha)\mapsto\iota_v\alpha$ is bilinear.
We have $(K\omega)(x)=\int_0^1F(t,x)\,dt$, where the integral is taken for each coefficient.

It remains to show the following. If $F\colon\Omega\to\mathbb{R}$ is of class $C^r$, then the function $H(x)=\int_0^1F(t,x)\,dt$ on $U$ is of class $C^r$, and $\partial_jH(x)=\int_0^1\partial_{x_j}F(t,x)\,dt$ if $r\geq1$. Let $x_0\in U$, and let $B\subseteq U$ be a compact ball with the centre $x_0$. On the compact set $[0,1]\times B$ the function $F$ is bounded, and for $r\geq1$ the functions
$\partial_{x_j}F$ are bounded too. By {prf:ref}`thm-integrals-with-parameter`(1), $H$ is continuous at $x_0$. For $r\geq1$, part (2) of that theorem, applied to the variable $x_j$, gives the formula for $\partial_jH(x_0)$. The functions $\partial_jH$ are continuous by the case $r=0$, so $H$ is of class $C^1$ ({prf:ref}`thm-partial-derivatives`). As $\partial_{x_j}F$ is of class
$C^{r-1}$, the claim follows for all finite $r$ by induction, and then for $r=\infty$.

(2) Let $\omega$ be of class $C^1$, $x\in U$, $y=x-c$, and $z(t)=c+ty$. By the product rule and the chain rule the derivative of $x\mapsto F(t,x)$ in the direction $v\in\mathbb{R}^n$ is $t^{k-1}\iota_v\omega(z(t))+t^k\iota_y(D\omega(z(t))v)$. By (1),

$$
D(K\omega)(x)v=\int_0^1\Bigl(t^{k-1}\,\iota_v\,\omega(z(t))+t^k\,\iota_y\bigl(D\omega(z(t))v\bigr)\Bigr)dt .
$$

Let $v_1,\dots,v_k\in\mathbb{R}^n$, and let $u_i=(v_1,\dots,\widehat{v_i},\dots,v_k)$ be the list without $v_i$. By the definition of the exterior derivative, $d(K\omega)(x)(v_1,\dots,v_k)$ is the integral from $0$ to $1$ of

$$
\sum_{i=1}^k(-1)^{i-1}\Bigl(t^{k-1}\,\omega(z(t))(v_i,u_i)+t^k\bigl(D\omega(z(t))v_i\bigr)(y,u_i)\Bigr).
$$

If we move $v_i$ over $v_1,\dots,v_{i-1}$ to its place, the sign $(-1)^{i-1}$ appears. So the first terms have the sum $k\,t^{k-1}\,\omega(z(t))(v_1,\dots,v_k)$. The definition of $d\omega$, with the vectors $y,v_1,\dots,v_k$, says that $d\omega(z(t))(y,v_1,\dots,v_k)$ is equal to

$$
\bigl(D\omega(z(t))y\bigr)(v_1,\dots,v_k)-\sum_{i=1}^k(-1)^{i-1}\bigl(D\omega(z(t))v_i\bigr)(y,u_i).
$$

The derivative of $t\mapsto\omega(z(t))$ is $D\omega(z(t))y$. Hence the sum above is

$$
\frac{d}{dt}\Bigl(t^k\,\omega(z(t))(v_1,\dots,v_k)\Bigr)-t^k\,d\omega(z(t))(y,v_1,\dots,v_k).
$$

The integral of the first term from $0$ to $1$ is $\omega(x)(v_1,\dots,v_k)$, because $k\geq1$, and the integral of $t^k\,d\omega(z(t))(y,v_1,\dots,v_k)$ is $K(d\omega)(x)(v_1,\dots,v_k)$, since $d\omega$ has the degree $k+1$. This is the first formula. For a function $f$ of class $C^1$ we have $K(df)(x)=\int_0^1Df(z(t))y\,dt=f(x)-f(c)$.

(3) This follows from (1) and (2) with $d\omega=0$.

(4) Let $\omega$ be a closed $k$-form of class $C^1$ on $V$. By {prf:ref}`thm-pullback-of-forms` the form $(\Psi^{-1})^*\omega$ on $U$ is of class $C^1$ and closed. By (3) it is $d\eta$ with a form $\eta$ of class $C^1$. So $\omega=\Psi^*(d\eta)=d(\Psi^*\eta)$, and $\Psi^*\eta$ is of class $C^1$.
:::

For $k=1$ the operator $K$ gives the primitive in {prf:ref}`thm-poincare-lemma-for-one-forms`. A ball is star-shaped with respect to its centre. So every closed form of class $C^1$ and of positive degree, on any open set $U$, is exact in a neighbourhood of every point. {prf:ref}`ex-solid-angle-form` shows that it need not be exact on $U$. In particular $\mathbb{R}^n\setminus\{0\}$, for
$n\geq2$, is not the image of a star-shaped open subset of $\mathbb{R}^n$ under a bijective map $\Psi$ of class $C^2$ with an inverse of class $C^2$.

:::{prf:corollary} Potentials and vector potentials
:label: cor-potentials-star-shaped

Let $U\subseteq\mathbb{R}^3$ be open and star-shaped with respect to $c\in U$, let $r\geq1$, let $X\colon U\to\mathbb{R}^3$ and $q\colon U\to\mathbb{R}$ be of class $C^r$, and let $z_t(x)=c+t(x-c)$.

1. If $\operatorname{curl}X=0$, then $X=\operatorname{grad}f$ for the function $f(x)=\int_0^1X(z_t(x))\cdot(x-c)\,dt$ of class $C^{r+1}$.
1. If $\operatorname{div}X=0$, then $X=\operatorname{curl}Y$ for the vector field

   $$
     Y(x)=\int_0^1t\,X(z_t(x))\times(x-c)\,dt
   $$

   of class $C^r$. A vector field $Y'$ of class $C^1$ satisfies $X=\operatorname{curl}Y'$ if and only if $Y'=Y+\operatorname{grad}f$ for a function $f$ of class $C^2$.
1. We have $q=\operatorname{div}Z$ for the vector field $Z(x)=\bigl(\int_0^1t^2q(z_t(x))\,dt\bigr)(x-c)$ of class $C^r$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-grad-curl-div`(3) the one-form $\lambda_X$ is closed, and $K\lambda_X=f$ by part (1) of the same proposition. So $df=\lambda_X$ by {prf:ref}`thm-poincare-lemma-for-forms`(3), that is, $\operatorname{grad}f=X$. As $Df$ is of class $C^r$, the function $f$ is of class $C^{r+1}$.

(2) The $2$-form $\omega_X$ is closed. By {prf:ref}`prop-grad-curl-div`(1) we have $\omega_X(z)(x-c,v)=(X(z)\times(x-c))\cdot v$, so $K\omega_X=\lambda_Y$. Hence $\omega_{\operatorname{curl}Y}=d\lambda_Y=\omega_X$, and $\operatorname{curl}Y=X$. By {prf:ref}`thm-poincare-lemma-for-forms`(1) the field $Y$ is of class $C^r$. The last claim follows from (1), applied to $Y'-Y$,
and from $\operatorname{curl}(\operatorname{grad}f)=0$.

(3) The $3$-form $q\nu$ is closed, and $\iota_{x-c}(q\nu)(z)=q(z)\,\iota_{x-c}\nu$. So $K(q\nu)=\omega_Z$ by the formula $\omega_X(x)=\iota_{X(x)}\nu(x)$ in the proof of {prf:ref}`prop-grad-curl-div`. Therefore $q\nu=d\omega_Z=(\operatorname{div}Z)\,\nu$.
:::

On $\mathbb{R}^3\setminus\{0\}$ the vector field $X(x)=|x|^{-3}x$ satisfies $\operatorname{div}X=0$, and it is not the curl of a vector field of class $C^1$, by {prf:ref}`ex-solid-angle-form` for $n=3$.

(sec-forms-vector-fields)=
## Vector fields and computations

Let the maps $X,Y\colon U\to\mathbb{R}^n$ be differentiable at $x$. We put $[X,Y](x)=DY(x)X(x)-DX(x)Y(x)$. By {prf:ref}`prop-lie-bracket-vector-fields`(2) this is the Lie bracket if $X$ and $Y$ are smooth. If a function $f$ is differentiable at $x$, let $(Xf)(x)=Df(x)X(x)$.

:::{prf:theorem} Exterior derivative and vector fields
:label: thm-exterior-derivative-vector-fields

Let $k\geq0$, let $\omega$ be a $k$-form on $U$, and let $X_0,\dots,X_k\colon U\to\mathbb{R}^n$ be maps. Suppose that $\omega$ and all $X_i$ are differentiable at $x\in U$. Then at the point $x$

$$
\begin{aligned}
d\omega(X_0,\dots,X_k)={}&\sum_{i=0}^k(-1)^iX_i\bigl(\omega(X_0,\dots,\widehat{X_i},\dots,X_k)\bigr)\\
&+\sum_{0\leq i<j\leq k}(-1)^{i+j}\,\omega\bigl([X_i,X_j],X_0,\dots,\widehat{X_i},\dots,\widehat{X_j},\dots,X_k\bigr).
\end{aligned}
$$

For $k=1$ this is $d\omega(X,Y)=X(\omega(Y))-Y(\omega(X))-\omega([X,Y])$.
:::

:::{prf:proof}
Let $0\leq i\leq k$. The function $f_i=\omega(X_0,\dots,\widehat{X_i},\dots,X_k)$ is composed of $\omega$, of the other $X_j$, and of the map $(\alpha,v_1,\dots,v_k)\mapsto\alpha(v_1,\dots,v_k)$, which is linear in each variable. By the product rule, applied repeatedly, we have at $x$

$$
X_if_i=(D\omega\,X_i)(X_0,\dots,\widehat{X_i},\dots,X_k)+\sum_{j\neq i}\omega(X_0,\dots,DX_j\,X_i,\dots,X_k),
$$

where $DX_j\,X_i$ stands in the place of $X_j$, and $X_i$ is left out. If the first terms are multiplied by $(-1)^i$ and added, the result is $d\omega(X_0,\dots,X_k)$ by definition. So it remains to add the other terms. In the list $X_0,\dots,\widehat{X_i},\dots,X_k$ there are $j$ vectors before $X_j$ if $j<i$, and $j-1$ if $j>i$. Moving $DX_j\,X_i$ to the first place
gives the sign $(-1)^j$ or $(-1)^{j-1}$. For $i<j$ let $X_{ij}$ be the list $X_0,\dots,\widehat{X_i},\dots,\widehat{X_j},\dots,X_k$. The two terms that belong to the pairs $(i,j)$ and $(j,i)$ have the sum

$$
(-1)^{i+j}\bigl(-\omega(DX_j\,X_i,X_{ij})+\omega(DX_i\,X_j,X_{ij})\bigr)=-(-1)^{i+j}\,\omega([X_i,X_j],X_{ij}).
$$

Hence

$$
\sum_{i=0}^k(-1)^iX_if_i=d\omega(X_0,\dots,X_k)-\sum_{0\leq i<j\leq k}(-1)^{i+j}\,\omega([X_i,X_j],X_{ij}),
$$

which is the claim.
:::

:::{prf:example} Computations with forms
:label: ex-computations-with-forms

1. (Polar coordinates) Let $P(\varrho,\theta)=(\varrho\cos\theta,\varrho\sin\theta)$ on $\mathbb{R}^2$. Then $P^*(dx_1)=\cos\theta\,d\varrho-\varrho\sin\theta\,d\theta$ and $P^*(dx_2)=\sin\theta\,d\varrho+\varrho\cos\theta\,d\theta$. Hence

   $$
     P^*(dx_1\wedge dx_2)=\varrho\,d\varrho\wedge d\theta\qquad\text{and}\qquad P^*(x_1\,dx_2-x_2\,dx_1)=\varrho^2\,d\theta .
   $$

   The exterior derivatives $d(x_1\,dx_2-x_2\,dx_1)=2\,dx_1\wedge dx_2$ and $d(\varrho^2\,d\theta)=2\varrho\,d\varrho\wedge d\theta$ correspond to each other, as in {prf:ref}`thm-pullback-of-forms`(3).
1. (A square that is not zero) On $\mathbb{R}^4$ let $\omega=dx_1\wedge dx_2+dx_3\wedge dx_4$. This form is closed, and $\omega\wedge\omega=2\,dx_1\wedge dx_2\wedge dx_3\wedge dx_4\neq0$. So the assumption that $k$ is odd is needed for $\omega\wedge\omega=0$ in {prf:ref}`prop-forms-coordinates`(2). With $c=0$ the operator $K$ of {prf:ref}`thm-poincare-lemma-for-forms` gives

   $$
     K\omega=\tfrac12\bigl(x_1\,dx_2-x_2\,dx_1+x_3\,dx_4-x_4\,dx_3\bigr),
   $$

   because $\int_0^1t\,dt=\frac12$ and $\iota_x(dx_i\wedge dx_j)=x_i\,dx_j-x_j\,dx_i$. Another form with the exterior derivative $\omega$ is $x_1\,dx_2+x_3\,dx_4$.
1. (No integrating factor) On $\mathbb{R}^3$ let $\alpha=dx_3-x_2\,dx_1$. Then $d\alpha=dx_1\wedge dx_2$ and $\alpha\wedge d\alpha=dx_1\wedge dx_2\wedge dx_3$. On no non-empty open set $W\subseteq\mathbb{R}^3$ is there a function $f$ of class $C^1$ and a function $g$ of class $C^2$ with $\alpha=f\,dg$. Otherwise $d\alpha=df\wedge dg$ on $W$, and
   $\alpha\wedge d\alpha=f\,dg\wedge df\wedge dg=0$.

:::

% history

In his paper of 1895 on analysis situs, Poincaré defines the integral of a form of degree $m$ over
a manifold, by means of functional determinants, with coefficients that change sign if two indices
are exchanged. He states “conditions of integrability”, which are equations between the partial
derivatives of the coefficients, one for each set of $m+1$ indices. In the language of this page
they say that the form is closed. If they hold in a neighbourhood of a manifold, he calls certain
integrals over closed manifolds of dimension $m$ the periods of the integral, and he relates their
number to the Betti numbers (§7 of {cite}`Poincare1895`; used here in the English translation by
J. Stillwell, §7 of {cite}`Poincare2010`). Élie Cartan computed in 1899 with products of
differentials in which the order of the factors matters (no. 1, p. 244 of {cite}`Cartan1899`). For
the rules of his product see [](#sec-products-of-alternating-maps). Who first defined the exterior
derivative of a form of any degree was not traced.

Rudin treats forms on open subsets of $\mathbb{R}^n$ as rules for integrals over surfaces with a
parameter domain (10.11 of {cite}`Rudin1976`). He defines the exterior derivative by the formula
in coordinates and proves its rules (10.18 and Theorem 10.20 of {cite}`Rudin1976`), proves the
Poincaré lemma for convex open sets by induction on the number of the variables whose
differentials occur (Theorem 10.39 of {cite}`Rudin1976`), and transfers it to the images of convex
sets (Theorem 10.40 of {cite}`Rudin1976`). The form $\sigma$ for $n=3$ is his example of a closed
form that is not exact, with a proof by an integral over the sphere (Example 10.37 of
{cite}`Rudin1976`). In the book of Lee the form $\sigma$ for general $n$ is an exercise (Problem
16-9 of {cite}`Lee2013`), whose first part says that the restriction of $\sigma$ to the unit
sphere is the Riemannian volume form. The proof in {prf:ref}`ex-solid-angle-form` uses only the
divergence theorem on a box.

Lang defines the exterior derivative on manifolds modelled on Banach spaces by the formula in
{prf:ref}`thm-exterior-derivative-vector-fields`, and he proves the local formula of
{prf:ref}`def-exterior-derivative` (Chapter V, Proposition 3.2 of {cite}`Lang1999`). His proof of
the Poincaré lemma on a ball uses the operator $K$, and he remarks that it is enough that the set
is star-shaped (Chapter V, Theorem 4.1 of {cite}`Lang1999`). Lee derives the lemma from the
homotopy invariance of the de Rham cohomology (Theorem 17.14 of {cite}`Lee2013`). The book of Bott
and Tu begins with smooth forms on $\mathbb{R}^n$, and with the gradient, the curl, and the
divergence (§1, Example 1.2 of {cite}`BottTu1982`).

% formalisation-note

Differential forms on open sets and the exterior derivative are formalised in Mathlib, for forms on normed spaces with values in a normed space. In the folder `Analysis/Calculus/DifferentialForm`, the file `Basic.lean` by Yury Kudryashov and Sam Lindauer contains the exterior derivative, the equation $d(d\omega)=0$, and the compatibility with pullbacks. The file `VectorField.lean` by Yury Kudryashov contains {prf:ref}`thm-exterior-derivative-vector-fields`. The definitions of the exterior derivative there and on this page are the same, without factorials.

The folder of the same name in the Tau Ceti library contains the formula $d\omega=\sum_jdx_j\wedge\partial_j\omega$ for Euclidean spaces and, for normed spaces of any dimension, the product rule for products of forms, the regularity of $d\omega$, and the Poincaré lemma on star-shaped open sets, with the operator $K$ of {prf:ref}`thm-poincare-lemma-for-forms`. It also contains the vanishing of the integral of $d\gamma$ for forms $\gamma$ with compact support, which is a step in {prf:ref}`ex-solid-angle-form`. Differential forms on manifolds are in the folder `Geometry/Manifold/DifferentialForm` of Tau Ceti.
