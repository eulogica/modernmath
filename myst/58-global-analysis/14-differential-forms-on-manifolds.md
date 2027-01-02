(sec-differential-forms-on-manifolds)=
# Differential forms on manifolds

A differential form of degree $n$ on a manifold assigns to every point an alternating function of $n$ tangent vectors. Such forms can be integrated over oriented manifolds of dimension $n$, without any measure, and the theorem of Stokes says that the integral of the exterior derivative of a form over a domain is the integral of the form over the boundary.
For example, the one-form $\omega=\frac12(x\,dy-y\,dx)$ on the plane has the derivative $d\omega=dx\wedge dy$. Its integral over the boundary of the unit disc, which runs counterclockwise around the disc, is $\frac12\int_0^{2\pi}(\cos^2t+\sin^2t)\,dt=\pi$, and this is the area of the disc.

Forms on open subsets of $\mathbb{R}^n$ are treated on [](#sec-differential-forms). This page transfers them to manifolds by charts, proves Cartan's formula for the Lie derivative, and defines orientations, integrals, and the boundary of a domain. The theorem of Stokes contains, for smooth data, the divergence theorem and Green's theorem on [](#sec-surface-integrals-divergence-theorem).

This page contains the following statements.

* {prf:ref}`def-differential-forms-on-a-manifold`: differential forms, products, and contractions.
* {prf:ref}`prop-forms-on-manifolds-in-charts`: coefficients in a chart and rules.
* {prf:ref}`thm-exterior-derivative-on-manifolds`: the exterior derivative.
* {prf:ref}`thm-cartan-formula`: Cartan's formula $L_X\omega=d(\iota_X\omega)+\iota_X(d\omega)$.
* {prf:ref}`def-orientation-of-a-smooth-manifold`: orientations of a smooth manifold.
* {prf:ref}`prop-orientations-of-smooth-manifolds`: orientations, forms without zeros, and atlases.
* {prf:ref}`def-integral-of-a-form`: the integral of an $n$-form.
* {prf:ref}`thm-integral-of-a-form`: the integral is well defined, and its rules.
* {prf:ref}`def-domain-with-smooth-boundary`: domains with smooth boundary.
* {prf:ref}`prop-boundary-of-a-domain`: the boundary, outward vectors, and the boundary orientation.
* {prf:ref}`thm-stokes-theorem-on-manifolds`: Stokes' theorem.
* {prf:ref}`cor-consequences-of-stokes-theorem`: exact and closed forms, integration by parts.
* {prf:ref}`thm-no-smooth-retraction-onto-the-boundary`: no retraction onto the boundary.
* {prf:ref}`prop-divergence-for-a-volume-form`: divergence and the divergence theorem.
* {prf:ref}`ex-forms-on-spheres-and-projective-spaces`: spheres and projective spaces.
* {prf:ref}`prop-symplectic-form-on-the-cotangent-bundle`: the symplectic form of the cotangent bundle.

Smooth manifolds are those of {prf:ref}`def-smooth-manifold`. They have no boundary, and $M$ denotes a smooth manifold of dimension $n$. The set of the vector fields on $M$ is $\mathfrak{X}(M)$.

(sec-forms-and-cartans-formula)=
## Forms, the exterior derivative, and Cartan's formula

:::{prf:definition} Differential forms on a manifold
:label: def-differential-forms-on-a-manifold

Let $k\ge0$. A *differential form of degree $k$* on $M$, or *$k$-form*, is a smooth tensor field $\omega$ of type $(0,k)$ on $M$ such that $\omega_p$ is an alternating form on $T_pM$ for every $p\in M$. The set of the $k$-forms on $M$ is denoted by $\Omega^k(M)$. So $\Omega^0(M)=C^\infty(M)$, and $\Omega^1(M)$ is the set of the one-forms.

Let $\omega\in\Omega^k(M)$, $\eta\in\Omega^l(M)$, and $X\in\mathfrak{X}(M)$. The *product* $\omega\wedge\eta$ and the *contraction* $\iota_X\omega$ are defined at every point, by

$$
(\omega\wedge\eta)_p=\omega_p\wedge\eta_p,\qquad(\iota_X\omega)_p=\iota_{X_p}\omega_p ,
$$

so that $(\iota_X\omega)_p(v_2,\dots,v_k)=\omega_p(X_p,v_2,\dots,v_k)$ for $k\ge1$, and $\iota_X\omega=0$ for $k=0$. For a function $f$ we write $f\omega=f\wedge\omega$. The pullback $f^*\omega$ under a smooth map $f$ is that of {prf:ref}`def-pullback-of-a-tensor-field`. The *support* of $\omega$ is the closure of the set of the points $p$ with $\omega_p\ne0$.

On an open set $W\subseteq\mathbb{R}^n$, with $T_xW=\mathbb{R}^n$, these are the smooth forms of {prf:ref}`def-differential-forms`. Let $\varphi=(x_1,\dots,x_n)$ be a chart of $M$ on $U$. The form $\omega^\varphi=(\varphi^{-1})^*(\omega|_U)$ on the open set $\varphi(U)\subseteq\mathbb{R}^n$ is the *local expression* of $\omega$ in the chart. For $I=\{i_1<\dots<i_k\}\subseteq\{1,\dots,n\}$ let $dx_I=dx_{i_1}\wedge\dots\wedge dx_{i_k}$, a $k$-form on $U$, and let $dx_\emptyset=1$.
:::

:::{prf:proposition} Coefficients and rules
:label: prop-forms-on-manifolds-in-charts

1. Let $\varphi=(x_1,\dots,x_n)$ be a chart of $M$ on $U$, and let $\omega\in\Omega^k(M)$. There is exactly one family of functions $a_I$ on $U$, for the subsets $I$ of $\{1,\dots,n\}$ with $k$ elements, such that $\omega=\sum_Ia_I\,dx_I$ on $U$. They are smooth. For $I=\{i_1<\dots<i_k\}$ we have

   $$
   a_I=\omega\Bigl(\frac\partial{\partial x_{i_1}},\dots,\frac\partial{\partial x_{i_k}}\Bigr),\qquad\text{and}\qquad\omega^\varphi=\sum_I(a_I\circ\varphi^{-1})\,dx_I .
   $$

   In particular $\Omega^k(M)=\{0\}$ for $k>n$.
1. Products, contractions, and pullbacks of differential forms are differential forms. The product is associative and bilinear over $C^\infty(M)$. Let $\omega\in\Omega^k(M)$, $\eta\in\Omega^l(M)$, $X,Y\in\mathfrak{X}(M)$, and $g\in C^\infty(M)$. Then

   $$
   \begin{gathered}
   \eta\wedge\omega=(-1)^{kl}\,\omega\wedge\eta,\qquad\iota_X(\omega\wedge\eta)=(\iota_X\omega)\wedge\eta+(-1)^k\omega\wedge(\iota_X\eta),\\
   \iota_{gX}\omega=g\,\iota_X\omega,\qquad\iota_X\iota_Y\omega=-\iota_Y\iota_X\omega .
   \end{gathered}
   $$

   If $f\colon N\to M$ is a smooth map, then $f^*(\omega\wedge\eta)=f^*\omega\wedge f^*\eta$. If $Z\in\mathfrak{X}(N)$ is $f$-related to $X$, then $\iota_Z(f^*\omega)=f^*(\iota_X\omega)$.
1. Let $k\ge1$. The map that takes $\omega$ to $(X_1,\dots,X_k)\mapsto\omega(X_1,\dots,X_k)$ is a bijection from $\Omega^k(M)$ to the set of the alternating maps $\mathfrak{X}(M)^k\to C^\infty(M)$ that are linear over $C^\infty(M)$ in each argument.
1. Let $(U_i)_{i\in J}$ be an open cover of $M$, and let $\omega_i\in\Omega^k(U_i)$ be forms that agree on the intersections $U_i\cap U_j$. There is exactly one $\omega\in\Omega^k(M)$ with $\omega|_{U_i}=\omega_i$ for all $i\in J$.
:::

:::{prf:proof}
(1) At $p\in U$ the linear bijection $d\varphi_p\colon T_pM\to\mathbb{R}^n$ takes the vectors $\frac\partial{\partial x_i}\big|_p$ to the standard basis, and $dx_i|_p$ is the composition of $d\varphi_p$ with the $i$-th coordinate. So {prf:ref}`prop-forms-coordinates`(1), for the alternating form on $\mathbb{R}^n$ that corresponds to $\omega_p$, gives the unique coefficients and the formula for $a_I(p)$. The functions $a_I$ are components of the tensor field $\omega$, and therefore they are smooth. The same bijection takes $\omega^\varphi$ at $\varphi(p)$ to $\omega_p$, and this is the formula for $\omega^\varphi$. For $k>n$ there are no sets $I$.

(2) All equations hold at every point, because they hold for alternating forms on a vector space: for the product by {prf:ref}`prop-forms-coordinates`(2), for the contraction by {prf:ref}`prop-contraction-of-alternating-maps`, and for the product and a linear map by {prf:ref}`thm-product-of-alternating-maps`(3). For the last equation, $Z$ being $f$-related to $X$ means that $df_qZ_q=X_{f(q)}$ for $q\in N$. So both sides at $q$ are the alternating form $(v_2,\dots,v_k)\mapsto\omega_{f(q)}(X_{f(q)},df_qv_2,\dots,df_qv_k)$.
It remains to show that the results are smooth. For pullbacks this is {prf:ref}`prop-rules-for-pullbacks-of-tensor-fields`(1). By {prf:ref}`prop-forms-coordinates`(3) the product $dx_I\wedge dx_J$ is $0$ or $\pm dx_{I\cup J}$. So the coefficients of $\omega\wedge\eta$ in a chart are sums of products of the coefficients of $\omega$ and $\eta$, with signs. The components of $\iota_X\omega$ are the functions $\sum_aX^a\,\omega\bigl(\frac\partial{\partial x_a},\frac\partial{\partial x_{j_2}},\dots,\frac\partial{\partial x_{j_k}}\bigr)$, where $X=\sum_aX^a\frac\partial{\partial x_a}$.

(3) By {prf:ref}`thm-tensor-fields-as-multilinear-maps`(1) the smooth tensor fields of type $(0,k)$ correspond to the maps that are linear over $C^\infty(M)$ in each argument. If all $\omega_p$ are alternating, then so is the map. Conversely, every tangent vector at $p$ is the value of a vector field on $M$ ({prf:ref}`prop-existence-smooth-sections`), so $\omega_p$ is alternating if the map is.

(4) The value $\omega_p=(\omega_i)_p$ for $p\in U_i$ does not depend on $i$, and smoothness is a property near every point.
:::

:::{prf:theorem} Exterior derivative
:label: thm-exterior-derivative-on-manifolds

1. For every $k\ge0$ and $\omega\in\Omega^k(M)$ there is exactly one form $d\omega\in\Omega^{k+1}(M)$ such that $(d\omega)^\varphi=d(\omega^\varphi)$ for every chart $\varphi$ of $M$, where the right side is the exterior derivative of {prf:ref}`def-exterior-derivative`. It is called the *exterior derivative* of $\omega$. If $\omega=\sum_Ia_I\,dx_I$ in a chart, then

   $$
   d\omega=\sum_Ida_I\wedge dx_I=\sum_I\sum_{j=1}^n\frac{\partial a_I}{\partial x_j}\,dx_j\wedge dx_I .
   $$

   For a function $f\in\Omega^0(M)$ the form $df$ is the derivative of $f$.
1. The map $d$ is linear over $\mathbb{R}$. For $\omega\in\Omega^k(M)$ and $\eta\in\Omega^l(M)$ we have

   $$
   d(\omega\wedge\eta)=d\omega\wedge\eta+(-1)^k\omega\wedge d\eta,\qquad d(d\omega)=0 .
   $$
1. For a smooth map $f\colon N\to M$ and $\omega\in\Omega^k(M)$ we have $d(f^*\omega)=f^*(d\omega)$.
1. For $\omega\in\Omega^k(M)$ and $X_0,\dots,X_k\in\mathfrak{X}(M)$ we have

   $$
   \begin{aligned}
   &d\omega(X_0,\dots,X_k)=\sum_{i=0}^k(-1)^iX_i\bigl(\omega(X_0,\dots,\widehat{X_i},\dots,X_k)\bigr)\\
   &\quad+\sum_{i<j}(-1)^{i+j}\,\omega\bigl([X_i,X_j],X_0,\dots,\widehat{X_i},\dots,\widehat{X_j},\dots,X_k\bigr).
   \end{aligned}
   $$
1. For all $q\ge0$ let $\delta\colon\Omega^q(M)\to\Omega^{q+1}(M)$ be maps that are linear over $\mathbb{R}$. If $\delta f=df$ and $\delta(\delta f)=0$ for all $f\in C^\infty(M)$, and if $\delta(\alpha\wedge\beta)=\delta\alpha\wedge\beta+(-1)^q\alpha\wedge\delta\beta$ for all $\alpha\in\Omega^q(M)$ and all forms $\beta$, then $\delta=d$.

A form $\omega$ is *closed* if $d\omega=0$. It is *exact* if $k\ge1$ and $\omega=d\eta$ for some $\eta\in\Omega^{k-1}(M)$. By (2) exact forms are closed.
:::

:::{prf:proof}
(1) Let $\varphi$ and $\psi$ be charts on the same open set $U$, and let $\tau=\psi\circ\varphi^{-1}$. By the rule for the pullback under a composition, $\omega^\varphi=\tau^*\omega^\psi$. By {prf:ref}`thm-pullback-of-forms`(3)

$$
\varphi^*d(\omega^\varphi)=\varphi^*d(\tau^*\omega^\psi)=\varphi^*\tau^*d(\omega^\psi)=\psi^*d(\omega^\psi).
$$

The exterior derivative on open subsets of $\mathbb{R}^n$ is defined at every point by the derivative there, so it is compatible with restrictions to smaller open sets. Therefore the forms $\varphi^*d(\omega^\varphi)$ on the domains of all charts agree on the intersections, and by {prf:ref}`prop-forms-on-manifolds-in-charts`(4) they define a form $d\omega$ on $M$. It is the only form with the required property. The formula in a chart follows from {prf:ref}`thm-exterior-derivative-rules`(1) and {prf:ref}`prop-forms-on-manifolds-in-charts`(1). For $k=0$ it is the formula for the derivative of a function.

(2) In a chart these are items (2) and (3) of {prf:ref}`thm-exterior-derivative-rules`.

(3) Let $q\in N$. There are charts $\varphi$ of $M$ at $f(q)$ on $U$ and $\psi$ of $N$ at $q$ on $W$ with $f(W)\subseteq U$. Let $F=\varphi\circ f\circ\psi^{-1}$. Then $(f^*\omega)^\psi=F^*\omega^\varphi$, and the same is true for $d\omega$. By {prf:ref}`thm-pullback-of-forms`(3)

$$
\bigl(d(f^*\omega)\bigr)^\psi=d(F^*\omega^\varphi)=F^*d(\omega^\varphi)=F^*(d\omega)^\varphi=\bigl(f^*(d\omega)\bigr)^\psi .
$$

(4) In a chart this is {prf:ref}`thm-exterior-derivative-vector-fields`, since the bracket of vector fields has the same local formula there and in {prf:ref}`prop-lie-bracket-vector-fields`(2).

(5) First let $\alpha\in\Omega^q(M)$ be $0$ on an open set $V$, and let $p\in V$. By {prf:ref}`prop-smooth-bump-functions`(2) there is $h\in C^\infty(M)$ with support in $V$ and $h(p)=1$. Then $h\alpha=0$ and $0=\delta(h\alpha)=dh\wedge\alpha+h\,\delta\alpha$. At $p$ this gives $(\delta\alpha)_p=0$. So $(\delta\omega)_p$ depends only on the values of $\omega$ near $p$, and the same is true for $d$.

Let $\omega\in\Omega^q(M)$ and $p\in M$, and let $\omega=\sum_Ia_I\,dx_I$ in a chart at $p$ on $U$. Let $h\in C^\infty(M)$ have its support in $U$ and be $1$ near $p$. The functions $b_I=ha_I$ and $y_i=hx_i$, extended by $0$, are smooth on $M$. Let $\omega'=\sum_Ib_I\,dy_{i_1}\wedge\dots\wedge dy_{i_q}$ with $I=\{i_1<\dots<i_q\}$. Near $p$ we have $\omega'=\omega$. The product rule and $\delta(dy_i)=\delta(\delta y_i)=0$ give $\delta(dy_{i_1}\wedge\dots\wedge dy_{i_q})=0$ by induction, and

$$
\delta\omega'=\sum_Idb_I\wedge dy_{i_1}\wedge\dots\wedge dy_{i_q}.
$$

The map $d$ has the same properties by (2), so $d\omega'$ is equal to the same form. Therefore $(\delta\omega)_p=(\delta\omega')_p=(d\omega')_p=(d\omega)_p$.
:::

:::{prf:theorem} Cartan's formula
:label: thm-cartan-formula

Let $X,Y\in\mathfrak{X}(M)$, $\omega\in\Omega^k(M)$, $\eta\in\Omega^l(M)$, and $f\in C^\infty(M)$.

1. The Lie derivative $L_X\omega$ is a $k$-form, and $L_X(\omega\wedge\eta)=(L_X\omega)\wedge\eta+\omega\wedge L_X\eta$.
1. We have

   $$
   L_X\omega=d(\iota_X\omega)+\iota_X(d\omega).
   $$
1. We have $L_X(d\omega)=d(L_X\omega)$.
1. We have $L_X(\iota_Y\omega)-\iota_Y(L_X\omega)=\iota_{[X,Y]}\omega$.
1. We have $L_{fX}\omega=f\,L_X\omega+df\wedge\iota_X\omega$.
1. Let $\theta$ be the flow of $X$, and let $\omega$ be closed with $k\ge1$. For every $t\in\mathbb{R}$ the form $\theta_t^*\omega-\omega$ on the open set $M_t$ is exact.
:::

:::{prf:proof}
(1) At $p\in M$ the tensor $(L_X\omega)_p$ is the derivative of the curve $t\mapsto(\theta_t^*\omega)_p$ in the space of the alternating forms on $T_pM$, so it is alternating. It is smooth by {prf:ref}`thm-rules-for-lie-derivatives`(1). We have $\theta_t^*(\omega\wedge\eta)=\theta_t^*\omega\wedge\theta_t^*\eta$, and the derivative of a bilinear expression gives the product rule.

(2) Let $\mathcal{D}\omega=d(\iota_X\omega)+\iota_X(d\omega)$. The map $\mathcal{D}$ is linear over $\mathbb{R}$. The product rules for $d$ and $\iota_X$ give

$$
\begin{aligned}
d\,\iota_X(\omega\wedge\eta)={}&d\iota_X\omega\wedge\eta+(-1)^{k-1}\iota_X\omega\wedge d\eta\\
&+(-1)^kd\omega\wedge\iota_X\eta+\omega\wedge d\iota_X\eta,\\
\iota_X\,d(\omega\wedge\eta)={}&\iota_Xd\omega\wedge\eta+(-1)^{k+1}d\omega\wedge\iota_X\eta\\
&+(-1)^k\iota_X\omega\wedge d\eta+\omega\wedge\iota_Xd\eta .
\end{aligned}
$$

In the sum the four terms with the signs cancel. So $\mathcal{D}(\omega\wedge\eta)=\mathcal{D}\omega\wedge\eta+\omega\wedge\mathcal{D}\eta$. For a function $g$ we have $\mathcal{D}g=\iota_X(dg)=Xg=L_Xg$ and $\mathcal{D}(dg)=d(\iota_Xdg)=d(Xg)=L_X(dg)$ by {prf:ref}`thm-rules-for-lie-derivatives`(2).

The values of $L_X\omega$ and $\mathcal{D}\omega$ at a point depend only on $X$ and $\omega$ near this point. So we can replace $M$ by the domain $U$ of a chart. There $\omega$ is a sum of products $a\,dx_{i_1}\wedge\dots\wedge dx_{i_k}$. The maps $L_X$ and $\mathcal{D}$ agree for functions on $U$ and for the one-forms $dx_i$, and both satisfy the product rule. Therefore they agree for $\omega$.

(3) By (2) and $d\circ d=0$ both sides are equal to $d(\iota_X(d\omega))$.

(4) For $k=0$ both sides are $0$. Let $k\ge1$ and $X_2,\dots,X_k\in\mathfrak{X}(M)$. By {prf:ref}`thm-rules-for-lie-derivatives`(4)

$$
\begin{aligned}
(L_X\omega)(Y,X_2,\dots,X_k)={}&X\bigl(\omega(Y,X_2,\dots,X_k)\bigr)-\omega([X,Y],X_2,\dots,X_k)\\
&-\sum_{s=2}^k\omega(Y,X_2,\dots,[X,X_s],\dots,X_k),\\
(L_X(\iota_Y\omega))(X_2,\dots,X_k)={}&X\bigl(\omega(Y,X_2,\dots,X_k)\bigr)\\
&-\sum_{s=2}^k\omega(Y,X_2,\dots,[X,X_s],\dots,X_k).
\end{aligned}
$$

The second equation minus the first one is $(\iota_{[X,Y]}\omega)(X_2,\dots,X_k)$. A form is determined by its values at vector fields ({prf:ref}`prop-forms-on-manifolds-in-charts`(3)).

(5) By (2) the left side is $d(f\,\iota_X\omega)+f\,\iota_X(d\omega)=df\wedge\iota_X\omega+f\,d(\iota_X\omega)+f\,\iota_X(d\omega)$.

(6) For $p\in M_t$ and $s$ between $0$ and $t$ we have $(s,p)\in D$, where $D$ is the domain of the flow. Let

$$
\beta_p=\int_0^t(\theta_s^*(\iota_X\omega))_p\,ds\qquad(p\in M_t).
$$

In a chart the coefficients of $\theta_s^*(\iota_X\omega)$ are smooth functions of $(s,p)$. So we can differentiate under the integral sign any number of times ({prf:ref}`thm-integrals-with-parameter`). Therefore $\beta$ is a smooth $(k-1)$-form on $M_t$, and $d\beta$ is the integral of the forms $d(\theta_s^*(\iota_X\omega))=\theta_s^*(d(\iota_X\omega))$. Since $d\omega=0$, this is $\theta_s^*(L_X\omega)$ by (2), and {prf:ref}`thm-rules-for-lie-derivatives`(1) gives

$$
(d\beta)_p=\int_0^t(\theta_s^*(L_X\omega))_p\,ds=\int_0^t\frac d{ds}(\theta_s^*\omega)_p\,ds=(\theta_t^*\omega)_p-\omega_p .
$$
:::

(sec-orientations-of-smooth-manifolds)=
## Orientations

An orientation of a real vector space $V$ of dimension $n$ is a class of nonzero alternating forms of degree $n$ on $V$, where two forms are in the same class if they differ by a positive factor ({prf:ref}`def-orientation-of-a-module`). There are two classes. A basis $v_1,\dots,v_n$ is positive if $\omega(v_1,\dots,v_n)>0$ for the forms $\omega$ of the class. For $n=0$ the forms are the nonzero numbers, and an orientation is a sign.
Orientations of topological manifolds are defined by homology groups in {prf:ref}`def-orientation-manifold`.

:::{prf:definition} Orientation of a smooth manifold
:label: def-orientation-of-a-smooth-manifold

An *orientation* of $M$ is a family $o=(o_p)_{p\in M}$ of orientations $o_p$ of the vector spaces $T_pM$ with the following property. Every point of $M$ has an open neighbourhood $U$ with a form $\omega\in\Omega^n(U)$ such that $\omega_q\in o_q$ for all $q\in U$. The manifold $M$ is *orientable* if it has an orientation, and an *oriented manifold* is a smooth manifold with a chosen orientation. The family $-o=(-o_p)_{p\in M}$ is the *opposite* orientation.

Let $M$ be oriented by $o$. A chart $(x_1,\dots,x_n)$ of $M$ on $U$ is *positive* if $(dx_1\wedge\dots\wedge dx_n)_q\in o_q$ for all $q\in U$. An *orientation form* of $M$ is a form $\omega\in\Omega^n(M)$ with $\omega_p\in o_p$ for all $p\in M$. 

Let $f\colon N\to M$ be a local diffeomorphism of oriented manifolds. For $q\in N$ and $\omega\in o_{f(q)}$ consider the form

$$
(v_1,\dots,v_n)\mapsto\omega(df_qv_1,\dots,df_qv_n)\qquad(v_1,\dots,v_n\in T_qN).
$$

The map $f$ *preserves* the orientations if these forms belong to the orientation of $T_qN$ for all $q\in N$, and it *reverses* them if these forms belong to the opposite orientation for all $q\in N$.
:::

:::{prf:proposition} Orientations, forms without zeros, and atlases
:label: prop-orientations-of-smooth-manifolds

Let $M$ be a smooth manifold of dimension $n$.

1. A form $\omega\in\Omega^n(M)$ without zeros defines the orientation $p\mapsto[\omega_p]$ of $M$. Every orientation of $M$ has this form. Two forms $\omega$ and $\omega'$ without zeros define the same orientation if and only if $\omega'=g\omega$ with a smooth function $g>0$. In particular $M$ is orientable if and only if there is an $n$-form without zeros on $M$.
1. Let $n\ge1$. If $M$ is oriented, then every point of $M$ has a positive chart, and the transition maps $\tau$ between positive charts satisfy $\det D\tau>0$. Conversely, if $M$ has an atlas whose transition maps all satisfy $\det D\tau>0$, then there is exactly one orientation of $M$ for which the charts of the atlas are positive.
1. Let $M$ be connected and not empty. If $o$ is an orientation of $M$, then $o$ and $-o$ are different, and $M$ has no other orientation.
1. Let $f\colon N\to M$ be a local diffeomorphism, and let $\omega$ be an orientation form of $M$. Then $f^*\omega$ has no zeros, so $N$ is orientable. If $N$ is oriented, connected, and not empty, then $f$ preserves the orientations or reverses them.
:::

:::{prf:proof}
(1) For the property in {prf:ref}`def-orientation-of-a-smooth-manifold` we can take $U=M$. Conversely, let $o$ be an orientation. There are an open cover $(U_i)_{i\in J}$ and forms $\omega_i\in\Omega^n(U_i)$ with $(\omega_i)_q\in o_q$ for $q\in U_i$. Let $(f_i)_{i\in J}$ be a smooth partition of unity on $M$ that is subordinate to this cover ({prf:ref}`thm-smooth-partition-of-unity`). The forms $f_i\omega_i$, extended by $0$, are smooth, and so is $\omega=\sum_if_i\omega_i$, because the sum is locally finite. At $p$ it is a sum of finitely many elements of $o_p$ with coefficients that are not negative and not all $0$. So $\omega_p\in o_p$.

If $[\omega_p]=[\omega'_p]$ for all $p$, then $\omega'_p=g(p)\omega_p$ with $g(p)>0$. In a chart $g$ is the quotient of the coefficients of $\omega'$ and $\omega$ at $dx_1\wedge\dots\wedge dx_n$, so it is smooth. The converse is clear.

(2) Let $\omega$ be an orientation form, and let $(x_1,\dots,x_n)$ be a chart at $p$ on a connected open set $U$. Then $\omega=a\,dx_1\wedge\dots\wedge dx_n$ with a function $a$ without zeros, which has a constant sign on $U$. If $a>0$, the chart is positive. If $a<0$, then $(-x_1,x_2,\dots,x_n)$ is positive.

For charts $\varphi=(x_1,\dots,x_n)$ and $\psi=(y_1,\dots,y_n)$ on $U$ and $\tau=\psi\circ\varphi^{-1}$ {prf:ref}`thm-pullback-of-forms`(4) gives

$$
dy_1\wedge\dots\wedge dy_n=\bigl((\det D\tau)\circ\varphi\bigr)\,dx_1\wedge\dots\wedge dx_n .
$$

So if both charts are positive, then $\det D\tau>0$. Conversely, let an atlas with $\det D\tau>0$ for all transition maps be given. By the same equation the class $o_p$ of $(dx_1\wedge\dots\wedge dx_n)_p$ is the same for all charts of the atlas at $p$. The family $o$ is an orientation, and it is the only one for which these charts are positive.

(3) Let $\omega$ and $\omega'$ be orientation forms for $o$ and for another orientation $o'$. Then $\omega'=g\omega$ with a smooth function $g$ without zeros, and $g$ has a constant sign, because $M$ is connected. So $o'=o$ or $o'=-o$. Since $M$ is not empty, $o\ne-o$.

(4) All $df_q$ are bijective, so $f^*\omega$ has no zeros. By (3) it defines the given orientation of $N$ or the opposite one.
:::

(sec-integral-of-a-form)=
## The integral of a form

:::{prf:definition} Integral of an $n$-form
:label: def-integral-of-a-form

Let $M$ be oriented, let $B\subseteq M$ be a Borel set, and let $\omega\in\Omega^n(M)$ be a form such that the intersection $K$ of the support of $\omega$ with the closure $\overline B$ is compact. This holds if $\omega$ has compact support or if $\overline B$ is compact.

1. Let $n\ge1$. Choose finitely many positive charts $\varphi_i=(x_1^i,\dots,x_n^i)$ on $U_i$ with $K\subseteq\bigcup_iU_i$ and a smooth partition of unity $(f_i)$ on $K$ in $M$ that is subordinate to $(U_i)$. Let $\omega=a_i\,dx_1^i\wedge\dots\wedge dx_n^i$ on $U_i$. The *integral* of $\omega$ over $B$ is the number

   $$
   \int_B\omega=\sum_i\int_{\varphi_i(U_i\cap B)}(f_ia_i)\circ\varphi_i^{-1}\,dx,
   $$

   where $dx$ stands for integration with respect to Lebesgue measure on $\mathbb{R}^n$. By {prf:ref}`thm-integral-of-a-form` it does not depend on the choices.
1. Let $n=0$. For $p\in M$ let $\varepsilon_p=1$ if the constant $1$ belongs to $o_p$, and $\varepsilon_p=-1$ otherwise. The *integral* of the function $\omega$ over $B$ is the finite sum $\int_B\omega=\sum_{p\in B}\varepsilon_p\,\omega(p)$.

If $S$ is an oriented embedded submanifold of dimension $k$ of a smooth manifold $N$ with the inclusion $j\colon S\to N$, and $\eta\in\Omega^k(N)$, then $\int_S\eta$ stands for $\int_Sj^*\eta$.
:::

:::{prf:theorem} Properties of the integral
:label: thm-integral-of-a-form

Let $M$ be an oriented manifold of dimension $n$, and let $B$ and $\omega$ be as in {prf:ref}`def-integral-of-a-form`.

1. The integrals in {prf:ref}`def-integral-of-a-form` exist, and $\int_B\omega$ does not depend on the charts and the partition of unity. If $n\ge1$ and $K$ is contained in the domain $U$ of one positive chart $\varphi=(x_1,\dots,x_n)$, and $\omega=a\,dx_1\wedge\dots\wedge dx_n$ on $U$, then

   $$
   \int_B\omega=\int_{\varphi(U\cap B)}a\circ\varphi^{-1}\,dx .
   $$
1. The integral is linear in $\omega$. If $B$ is the union of two disjoint Borel sets $B_1$ and $B_2$, then $\int_B\omega=\int_{B_1}\omega+\int_{B_2}\omega$. If the orientation of $M$ is replaced by the opposite one, then $\int_B\omega$ is replaced by $-\int_B\omega$.
1. Let $f\colon N\to M$ be a diffeomorphism of oriented manifolds. If $f$ preserves the orientations, then $\int_{f^{-1}(B)}f^*\omega=\int_B\omega$. If $f$ reverses them, then $\int_{f^{-1}(B)}f^*\omega=-\int_B\omega$.
1. Let $\omega$ be an orientation form of $M$, and let $g\in C^\infty(M)$ be a function with compact support and with $g\ge0$. Then $\int_Mg\omega\ge0$, and $\int_Mg\omega>0$ if $g\ne0$. In particular $\int_M\omega>0$ if $M$ is compact and not empty.
:::

:::{prf:proof}
For $n=0$ the set $K\cap B$ is finite, since a compact discrete set is finite, and all assertions are clear. Let $n\ge1$.

(1) On $B$ the form $f_i\omega$ is $0$ outside the set $K\cap\operatorname{supp}(f_i)$, which is a compact subset of $U_i$. So the function $(f_ia_i)\circ\varphi_i^{-1}$ on $\varphi_i(U_i\cap B)$ is bounded, and it is $0$ outside a compact set. It is a Borel function, and therefore it is integrable.

Let $\psi_j=(y_1^j,\dots,y_n^j)$ on $V_j$, a partition of unity $(g_j)$, and $\omega=b_j\,dy_1^j\wedge\dots\wedge dy_n^j$ be a second choice. At the points of $B$ with $\omega_p\ne0$ we have $p\in K$ and $\sum_jg_j(p)=1$. So $f_ia_i=\sum_jg_jf_ia_i$ on $U_i\cap B$, and the sum in {prf:ref}`def-integral-of-a-form` is

$$
\sum_{i,j}\int_{\varphi_i(U_i\cap V_j\cap B)}(g_jf_ia_i)\circ\varphi_i^{-1}\,dx,
$$

because $g_j$ is $0$ outside $V_j$. Let $\tau=\psi_j\circ\varphi_i^{-1}\colon\varphi_i(U_i\cap V_j)\to\psi_j(U_i\cap V_j)$. By {prf:ref}`thm-pullback-of-forms`(4) we have $a_i\circ\varphi_i^{-1}=(b_j\circ\psi_j^{-1}\circ\tau)\det D\tau$, and $\det D\tau>0$ by {prf:ref}`prop-orientations-of-smooth-manifolds`(2). {prf:ref}`thm-change-of-variables` for the injective map $\tau$ on the Borel set $\varphi_i(U_i\cap V_j\cap B)$ gives

$$
\int_{\varphi_i(U_i\cap V_j\cap B)}(g_jf_ia_i)\circ\varphi_i^{-1}\,dx=\int_{\psi_j(U_i\cap V_j\cap B)}(g_jf_ib_j)\circ\psi_j^{-1}\,dy .
$$

The sum of the right sides over all $i$ and $j$ is the sum for the second choice, by the same argument with the roles exchanged. The last assertion is the case of one chart. Here $f_1a=a$ on $U\cap B$, because $f_1=1$ on $K$ and $\omega_p=0$ for the points $p$ of $B$ outside $K$.

(2) For two forms $\omega$ and $\omega'$ with compact sets $K$ and $K'$ we choose the charts and the partition of unity for $K\cup K'$. The proof of (1) shows that they can be used for both forms and for their sum, and also for $B_1$ and $B_2$ instead of $B$. If $(x_1,\dots,x_n)$ is positive for $o$, then $(-x_1,x_2,\dots,x_n)$ is positive for $-o$. In this chart the coefficient of $\omega$ has the opposite sign, and the reflection preserves Lebesgue measure.

(3) The second assertion follows from the first one and (2). Let $f$ preserve the orientations. If $\varphi_i$ is a positive chart of $M$ on $U_i$, then $\varphi_i\circ f$ is a positive chart of $N$ on $f^{-1}(U_i)$. The form $f^*\omega$ has the coefficient $a_i\circ f$ in it, and the functions $f_i\circ f$ are a partition of unity on $f^{-1}(K)$. The sums for $\int_{f^{-1}(B)}f^*\omega$ and $\int_B\omega$ with these choices are the same.

(4) In a positive chart $\omega$ has a positive coefficient $a_i$. So all integrals in the sum for $g\omega$ are at least $0$. If $g(p)>0$, then $f_i(p)>0$ for some $i$, and the continuous function $(f_iga_i)\circ\varphi_i^{-1}$ is positive on a nonempty open set. So its integral is positive. For compact $M$ we take $g=1$.
:::

(sec-domains-with-smooth-boundary)=
## Domains with smooth boundary

:::{prf:definition} Domain with smooth boundary
:label: def-domain-with-smooth-boundary

Let $n\ge1$. A *domain with smooth boundary* in $M$ is a closed set $D\subseteq M$ such that every point $p\in D$ has an open neighbourhood $U$ in $M$ with one of the following properties.

1. [(a)] We have $U\subseteq D$.
1. [(b)] There is a chart $\varphi=(x_1,\dots,x_n)$ of $M$ on $U$ with $x_1(p)=0$ and $D\cap U=\{q\in U:x_1(q)\le0\}$.

A chart as in (b) is a *boundary chart* of $D$ at $p$. The set of the points $p\in D$ that have a boundary chart is the *boundary* $\partial D$ of $D$. A vector $v\in T_pM$ at a point $p\in\partial D$ *points out of* $D$ if $dx_1(v)>0$ for a boundary chart at $p$.
:::

In particular $D=M$ is a domain with smooth boundary, and its boundary is empty.

:::{prf:proposition} Boundary of a domain and its orientation
:label: prop-boundary-of-a-domain

Let $D$ be a domain with smooth boundary in $M$.

1. The set $\partial D$ is the topological boundary of $D$ in $M$. It is a closed embedded submanifold of $M$ of dimension $n-1$. If $(x_1,\dots,x_n)$ is a boundary chart on $U$, then $\partial D\cap U=\{q\in U:x_1(q)=0\}$, and the restrictions of $x_2,\dots,x_n$ are a chart of $\partial D$ on $\partial D\cap U$.
1. Let $p\in\partial D$. A vector $v\in T_pM$ points out of $D$ if and only if it does not belong to $T_p(\partial D)$ and there is a smooth curve $c\colon(-\varepsilon,\varepsilon)\to M$ with $c(0)=p$ and $c'(0)=v$ such that $c(t)\in D$ for $t\le0$ and $c(t)\notin D$ for $t>0$. In particular this does not depend on the boundary chart. There is a vector field $V$ on $M$ such that $V_p$ points out of $D$ for all $p\in\partial D$.
1. Let $f\in C^\infty(M)$ be a function with $df_p\ne0$ for all $p$ with $f(p)=0$. Then $D_f=\{q\in M:f(q)\le0\}$ is a domain with smooth boundary, $\partial D_f=\{q\in M:f(q)=0\}$, and $v\in T_pM$ with $p\in\partial D_f$ points out of $D_f$ if and only if $df_p(v)>0$.
1. Let $M$ be oriented by $o$. There is exactly one orientation $\partial o$ of $\partial D$ with the following property. For $p\in\partial D$, $\omega\in o_p$, and a vector $v\in T_pM$ that points out of $D$ the form

   $$
   (v_2,\dots,v_n)\mapsto\omega(v,v_2,\dots,v_n)\qquad(v_2,\dots,v_n\in T_p(\partial D))
   $$

   belongs to $(\partial o)_p$. It is called the *boundary orientation*. A boundary chart $(x_1,\dots,x_n)$ is positive if and only if $dx_2\wedge\dots\wedge dx_n$, restricted to $\partial D$, belongs to $\partial o$ on $\partial D\cap U$, provided that $U$ is connected.
:::

:::{prf:proof}
(1) Let $p\in\partial D$, and let $(x_1,\dots,x_n)$ be a boundary chart at $p$ on $U$. If $q\in U$ and $x_1(q)=0$, then the same chart is a boundary chart at $q$, and every neighbourhood of $q$ contains points with $x_1>0$, which do not belong to $D$. So $q\in\partial D$, and $q$ is not an interior point of $D$. If $x_1(q)<0$, then $q$ is an interior point of $D$. Points with the property (a) are interior points too. So $\partial D$ consists of the points of $D$ that are not interior points, and this is the topological boundary of the closed set $D$. In particular $\partial D$ is closed and $\partial D\cap U=\{x_1=0\}$. The chart $(x_2,\dots,x_n,x_1)$ is adapted to $\partial D$ in dimension $n-1$. So the other assertions follow from {prf:ref}`thm-adapted-charts`.

(2) Let $(x_1,\dots,x_n)=\varphi$ be a boundary chart at $p$. By (1) and {prf:ref}`prop-tangent-space-submanifold` the space $T_p(\partial D)$ is the kernel of $dx_1$ at $p$. If $dx_1(v)>0$, then $v\notin T_p(\partial D)$, and the curve $c(t)=\varphi^{-1}(\varphi(p)+t\,d\varphi_p(v))$ for small $|t|$ has the property, because $x_1(c(t))=t\,dx_1(v)$. Conversely, let $c$ be a curve with the property. Then $x_1(c(t))\le0$ for $t\le0$ and $x_1(c(t))>0$ for small $t>0$. So the derivative $dx_1(v)$ of $x_1\circ c$ at $0$ is at least $0$. It is not $0$, since $v\notin T_p(\partial D)$. The condition on $c$ does not mention the chart.

For the vector field we choose boundary charts $(x_1^i,\dots,x_n^i)$ for $i\in J$ whose domains $U_i$ cover $\partial D$. Let $(f_i)_{i\in J}$ be a smooth partition of unity on $\partial D$ in $M$ that is subordinate to $(U_i)$. Let $V=\sum_if_i\frac\partial{\partial x_1^i}$. At $p\in\partial D$ let $(y_1,\dots,y_n)$ be a boundary chart. Then $dy_1(V_p)=\sum_if_i(p)\,dy_1\bigl(\frac\partial{\partial x_1^i}\big|_p\bigr)$. The numbers $dy_1\bigl(\frac\partial{\partial x_1^i}\big|_p\bigr)$ with $p\in U_i$ are positive by the first part, and the coefficients $f_i(p)\ge0$ have the sum $1$. So $dy_1(V_p)>0$.

(3) The set $D_f$ is closed. If $f(p)<0$, then $p$ has the property (a). Let $f(p)=0$. Then $p$ is a regular point of $f\colon M\to\mathbb{R}$, and by {prf:ref}`cor-local-form-submersion` there is a chart $(x_1,\dots,x_n)$ at $p$ on an open set $U$ with $x_1=f|_U$. This is a boundary chart. So $D_f$ is a domain with smooth boundary. The points with $f(p)<0$ are interior points, so they do not belong to $\partial D_f$ by (1). The last assertion holds because $dx_1=df$ on $U$.

(4) Let $p\in\partial D$, let $v\in T_pM$ point out of $D$, and let $v_2,\dots,v_n$ be a basis of $T_p(\partial D)$. Since $v\notin T_p(\partial D)$, the vectors $v,v_2,\dots,v_n$ are a basis of $T_pM$, and $\omega(v,v_2,\dots,v_n)\ne0$ for $\omega\in o_p$. Let $v'$ be another vector that points out of $D$, and let $\omega'\in o_p$. Then $\omega'=c\,\omega$ with $c>0$, and $v'=\lambda v+w$ with $w\in T_p(\partial D)$. In a boundary chart $dx_1(v')=\lambda\,dx_1(v)$, so $\lambda>0$. Since $w,v_2,\dots,v_n$ are linearly dependent, $\omega'(v',v_2,\dots,v_n)=c\lambda\,\omega(v,v_2,\dots,v_n)$. So all forms in (4) at $p$ are in one class $(\partial o)_p$. Let $V$ be as in (2), let $\omega$ be an orientation form of $M$, and let $j\colon\partial D\to M$ be the inclusion. The form $j^*(\iota_V\omega)$ is smooth and belongs to $(\partial o)_p$ for every $p\in\partial D$. So $\partial o$ is an orientation.

In a boundary chart on a connected set $U$ we have $dx_1\wedge\dots\wedge dx_n\in\varepsilon o$ on $U$ with a constant sign $\varepsilon$. The contraction with the vector $\frac\partial{\partial x_1}$, which points out of $D$, is $dx_2\wedge\dots\wedge dx_n$. So this form belongs to $\varepsilon\,\partial o$ on $\partial D\cap U$.
:::

For $n\ge2$ the property in (4) says that a basis $v_2,\dots,v_n$ of $T_p(\partial D)$ is positive if and only if the basis $v,v_2,\dots,v_n$ of $T_pM$ is positive. For $n=1$ it says that the sign $\varepsilon_p$ of a boundary point is $1$ if the vectors that point out of $D$ are positive, and $-1$ otherwise. For $D=[a,b]$ in $\mathbb{R}$ with $a<b$, the point $b$ has the sign $1$, and $a$ has the sign $-1$.

(sec-stokes-theorem-on-manifolds)=
## Stokes' theorem

:::{prf:theorem} Stokes' theorem
:label: thm-stokes-theorem-on-manifolds

Let $M$ be an oriented manifold of dimension $n\ge1$, and let $D$ be a domain with smooth boundary in $M$, whose boundary has the boundary orientation. Let $\omega\in\Omega^{n-1}(M)$ be a form such that the intersection of its support with $D$ is compact. Then

$$
\int_Dd\omega=\int_{\partial D}\omega .
$$
:::

:::{prf:proof}
The support of $d\omega$ is contained in that of $\omega$, and $\partial D$ is closed, so both integrals are defined. Let $K$ be the intersection of the support of $\omega$ with $D$. Let $h\in C^\infty(M)$ be a function with compact support that is $1$ on a neighbourhood of $K$. We have $h\omega=\omega$ and $d(h\omega)=dh\wedge\omega+h\,d\omega=d\omega$ at all points of $D$, because near a point of $K$ the function $h$ is $1$, and near the other points of $D$ the form $\omega$ is $0$. So we can replace $\omega$ by $h\omega$, and we assume that $\omega$ has compact support.

Every point of $M$ has a chart $\varphi=(x_1,\dots,x_n)$ on a connected open set $U$ such that $U\cap D=\emptyset$, or $U\subseteq D$, or $\varphi$ is a boundary chart of $D$. Finitely many of these sets $U$ cover the support of $\omega$. With a partition of unity $(f_i)$ on the support we write $\omega=\sum_if_i\omega$. Both sides of the equation are linear in $\omega$. So we can assume that the support of $\omega$ is a compact subset of one of these sets $U$. If $U\cap D=\emptyset$, both sides are $0$. In the other cases $dx_1\wedge\dots\wedge dx_n$ belongs to $o$ or to $-o$ on all of $U$. If we replace $o$ by $-o$, then $\partial o$ is replaced by $-\partial o$, and both sides change their sign. So we can assume that the chart is positive. Let

$$
\omega=\sum_{i=1}^n(-1)^{i-1}a_i\,dx_1\wedge\dots\wedge\widehat{dx_i}\wedge\dots\wedge dx_n
$$

on $U$. Then $d\omega=\sum_i\frac{\partial a_i}{\partial x_i}\,dx_1\wedge\dots\wedge dx_n$.
Let $b_i\colon\mathbb{R}^n\to\mathbb{R}$ be the function that is $a_i\circ\varphi^{-1}$ on $\varphi(U)$ and $0$ elsewhere. It is smooth and has compact support.

Choose $R>0$ such that all $b_i$ are $0$ outside $(-R,R)^n$.

Let $U\subseteq D$. Then $U$ consists of interior points of $D$, and the right side is $0$. By {prf:ref}`thm-integral-of-a-form`(1) the left side is the integral of $\sum_i\partial_ib_i$ over the box $[-R,R]^n$. By the divergence theorem on boxes ({prf:ref}`thm-divergence-theorem-on-boxes`) it is equal to the flux of $(b_1,\dots,b_n)$ through the boundary of the box. This is $0$, because all $b_i$ vanish there.

Let $\varphi$ be a boundary chart. Now the left side is the integral of $\sum_i\partial_ib_i$ over the box $[-R,0]\times[-R,R]^{n-1}$. The functions $b_i$ vanish on all faces of this box except the face with $x_1=0$, where the outward normal is the first vector of the standard basis. So the divergence theorem on boxes gives

$$
\int_Dd\omega=\int_{[-R,R]^{n-1}}b_1(0,x_2,\dots,x_n)\,dx_2\cdots dx_n,
$$

which means $b_1(0)$ for $n=1$. On $\partial D\cap U$ we have $x_1=0$, so the pullback of $dx_1$ to $\partial D$ is $0$, and $\omega$ restricts to $a_1\,dx_2\wedge\dots\wedge dx_n$. By {prf:ref}`prop-boundary-of-a-domain` the functions $x_2,\dots,x_n$ are a positive chart of $\partial D$ on $\partial D\cap U$ for $n\ge2$, and for $n=1$ the only point of $\partial D\cap U$ has the sign $1$. So $\int_{\partial D}\omega$ is the same number.
:::

:::{prf:corollary} Exact forms, closed forms, and integration by parts
:label: cor-consequences-of-stokes-theorem

Let $M$ be an oriented manifold of dimension $n\ge1$, and let $D$ be a compact domain with smooth boundary in $M$.

1. If $\eta\in\Omega^{n-1}(M)$ has compact support, then $\int_Md\eta=0$. If $M$ is compact and not empty, then an orientation form of $M$ is closed, but not exact.
1. If $\omega\in\Omega^{n-1}(M)$ is closed, then $\int_{\partial D}\omega=0$.
1. Let $0\le k\le n-1$. For $\alpha\in\Omega^k(M)$ and $\beta\in\Omega^{n-1-k}(M)$ we have

   $$
   \int_Dd\alpha\wedge\beta=\int_{\partial D}\alpha\wedge\beta-(-1)^k\int_D\alpha\wedge d\beta .
   $$
:::

:::{prf:proof}
(1) The first assertion is {prf:ref}`thm-stokes-theorem-on-manifolds` for the domain $M$. An orientation form $\mu$ is closed because $\Omega^{n+1}(M)=\{0\}$. Its integral over a compact nonempty $M$ is positive ({prf:ref}`thm-integral-of-a-form`(4)). So $\mu\ne d\eta$ for all $\eta$.

(2) This is {prf:ref}`thm-stokes-theorem-on-manifolds` with $d\omega=0$.

(3) Apply {prf:ref}`thm-stokes-theorem-on-manifolds` to $\omega=\alpha\wedge\beta$ and use the product rule.
:::

:::{prf:theorem} No smooth retraction onto the boundary
:label: thm-no-smooth-retraction-onto-the-boundary

Let $D$ be a compact domain with smooth boundary $\partial D\ne\emptyset$ in an orientable manifold $M$ of dimension $n\ge1$. There is no smooth map $r\colon W\to\partial D$ on an open set $W\supseteq D$ of $M$ with $r(p)=p$ for all $p\in\partial D$.
:::

:::{prf:proof}
Suppose that $r$ is such a map. We orient $M$. The compact manifold $\partial D$ has dimension $n-1$. Let $\mu\in\Omega^{n-1}(\partial D)$ be an orientation form for the boundary orientation. Then $\int_{\partial D}\mu>0$ by {prf:ref}`thm-integral-of-a-form`(4). The form $r^*\mu$ on $W$ is closed, because $d(r^*\mu)=r^*(d\mu)$ and $\Omega^n(\partial D)=\{0\}$. Let $j\colon\partial D\to W$ be the inclusion. Since $r\circ j$ is the identity, $j^*(r^*\mu)=\mu$. {prf:ref}`thm-stokes-theorem-on-manifolds` for the domain $D$ in the manifold $W$ gives

$$
\int_{\partial D}\mu=\int_{\partial D}r^*\mu=\int_Dd(r^*\mu)=0 .
$$

This is a contradiction.
:::

For a ball {prf:ref}`thm-no-retraction-ball` excludes also continuous retractions, and it leads to Brouwer's fixed point theorem ({prf:ref}`thm-brouwer-fixed-point`).

:::{prf:proposition} Divergence for a volume form
:label: prop-divergence-for-a-volume-form

Let $\mu\in\Omega^n(M)$ be a form without zeros, and let $M$ have the orientation of $\mu$. For every $X\in\mathfrak{X}(M)$ there is exactly one smooth function $\operatorname{div}_\mu X$ with

$$
L_X\mu=d(\iota_X\mu)=(\operatorname{div}_\mu X)\,\mu .
$$

1. If $\mu=h\,dx_1\wedge\dots\wedge dx_n$ and $X=\sum_iX^i\frac\partial{\partial x_i}$ in a chart, then $\operatorname{div}_\mu X=h^{-1}\sum_i\partial(hX^i)/\partial x_i$.
1. Let $n\ge1$, and let $D$ be a compact domain with smooth boundary in $M$. Then $\int_D(\operatorname{div}_\mu X)\,\mu=\int_{\partial D}\iota_X\mu$.
1. Let $\theta$ be the flow of $X$. We have $\theta_t^*\mu=\mu$ on $M_t$ for all $t\in\mathbb{R}$ if and only if $\operatorname{div}_\mu X=0$.
1. Let $n\ge2$, $M=\mathbb{R}^n$, and $\mu=dx_1\wedge\dots\wedge dx_n$, let $D$ be a compact domain with smooth boundary, and let $\nu(p)$ for $p\in\partial D$ be the unit vector that is orthogonal to $T_p(\partial D)$ and points out of $D$. For a smooth vector field $F$ on $\mathbb{R}^n$ we have

   $$
   \int_{\partial D}\iota_F\mu=\int_{\partial D}\langle F,\nu\rangle\,d\sigma_{n-1},
   $$

   where $\sigma_{n-1}$ is the normalised Hausdorff measure of dimension $n-1$ on $\mathbb{R}^n$ ({prf:ref}`def-normalised-hausdorff-measure`).
:::

:::{prf:proof}
We have $d\mu=0$, so $L_X\mu=d(\iota_X\mu)$ by {prf:ref}`thm-cartan-formula`(2). Every $n$-form is $g\mu$ with exactly one smooth function $g$.

(1) By {prf:ref}`prop-contraction-of-alternating-maps`(3) $\iota_X\mu=\sum_i(-1)^{i-1}hX^i\,dx_1\wedge\dots\wedge\widehat{dx_i}\wedge\dots\wedge dx_n$. The exterior derivative is $\sum_i\frac{\partial(hX^i)}{\partial x_i}\,dx_1\wedge\dots\wedge dx_n$.

(2) This is {prf:ref}`thm-stokes-theorem-on-manifolds` for $\omega=\iota_X\mu$.

(3) By {prf:ref}`cor-tensor-fields-invariant-under-a-flow` the first condition is equivalent to $L_X\mu=0$.

(4) Let $p\in\partial D$ and $v_2,\dots,v_n\in T_p(\partial D)$. The difference of $F(p)$ and $\langle F(p),\nu(p)\rangle\,\nu(p)$ belongs to $T_p(\partial D)$, which has dimension $n-1$. So

$$
(\iota_F\mu)(v_2,\dots,v_n)=\det(F(p),v_2,\dots,v_n)=\langle F(p),\nu(p)\rangle\det(\nu(p),v_2,\dots,v_n).
$$

The square of $\det(\nu(p),v_2,\dots,v_n)$ is the determinant of the matrix of the scalar products of the columns, which is $\det(\langle v_i,v_j\rangle)_{2\le i,j\le n}$. If $v_2,\dots,v_n$ is a positive basis for the boundary orientation, then $\det(\nu(p),v_2,\dots,v_n)>0$. Now let $\psi$ be the inverse of a positive chart $(y_2,\dots,y_n)$ of $\partial D$, as a map to $\mathbb{R}^n$. With $v_i=\partial_i\psi$ we obtain

$$
\iota_F\mu=\bigl(\langle F,\nu\rangle\circ\psi\bigr)\,J\psi\;dy_2\wedge\dots\wedge dy_n,\qquad J\psi=\sqrt{\det(\langle\partial_i\psi,\partial_j\psi\rangle)},
$$

on the image of the chart. By {prf:ref}`prop-surface-integrals-in-charts`(1) the integral of $f\,\iota_F\mu$ over $\partial D$ is that of $f\langle F,\nu\rangle$ with respect to $\sigma_{n-1}$, for every function $f$ whose support is a compact subset of the domain of the chart. A partition of unity on $\partial D$ gives the assertion.
:::

On $\mathbb{R}^n$ with $\mu=dx_1\wedge\dots\wedge dx_n$ the function $\operatorname{div}_\mu X$ is the usual divergence. By (2) and (4) Stokes' theorem contains the divergence theorem ({prf:ref}`thm-divergence-theorem`) for compact domains with smooth boundary and smooth vector fields. For $n=2$ and $\omega=P\,dx+Q\,dy$ it is Green's theorem $\int_D\bigl(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\bigr)dx\,dy=\int_{\partial D}(P\,dx+Q\,dy)$.

:::{prf:example} Spheres and projective spaces
:label: ex-forms-on-spheres-and-projective-spaces

1. Let $n\ge2$, $\mu=dx_1\wedge\dots\wedge dx_n$ on $\mathbb{R}^n$, and $E=\sum_ix_i\frac\partial{\partial x_i}$. The ball $B=\{x\in\mathbb{R}^n:|x|^2-1\le0\}$ is a compact domain with smooth boundary $S^{n-1}$, because the derivative of $|x|^2-1$ is not $0$ on $S^{n-1}$. The form

   $$
   \iota_E\mu=\sum_{i=1}^n(-1)^{i-1}x_i\,dx_1\wedge\dots\wedge\widehat{dx_i}\wedge\dots\wedge dx_n
   $$

   has the derivative $n\mu$. So $\int_{S^{n-1}}\iota_E\mu=n\omega_n$, where $\omega_n$ is the volume of the unit ball. This is $2\pi$ for $n=2$ and $4\pi$ for $n=3$. At $x\in S^{n-1}$ the vector $E_x=x$ points out of $B$, so the restriction of $\iota_E\mu$ to $S^{n-1}$ is an orientation form for the boundary orientation.
1. The form $\sigma=|x|^{-n}\iota_E\mu$ on $\mathbb{R}^n\setminus\{0\}$ is closed by {prf:ref}`ex-solid-angle-form`. On $S^{n-1}$ it is equal to $\iota_E\mu$, so its integral over $S^{n-1}$ is $n\omega_n\ne0$. By {prf:ref}`cor-consequences-of-stokes-theorem`(1) for the manifold $S^{n-1}$ this is a second proof that $\sigma$ is not exact. Let $D$ be a compact domain with smooth boundary in $\mathbb{R}^n$ and $0\notin\partial D$. If $0\notin D$, then $\int_{\partial D}\sigma=0$. If $0\in D$, choose $r>0$ such that the ball of radius $r$ around $0$ is contained in the interior of $D$. Stokes' theorem for the domain $\{x\in D:|x|\ge r\}$ gives $\int_{\partial D}\sigma=\int_{|x|=r}\sigma=n\omega_n$, where the sphere of radius $r$ is oriented as the boundary of the ball, and the last equation holds because $x\mapsto rx$ preserves $\sigma$.
1. Let $n\ge1$. Let $\rho$ be the restriction of $\iota_E(dx_0\wedge\dots\wedge dx_n)$ to the sphere $S^n\subseteq\mathbb{R}^{n+1}$, where $E=\sum_ix_i\frac\partial{\partial x_i}$ again, and let $a(x)=-x$. Since $\rho_x(v_1,\dots,v_n)=\det(x,v_1,\dots,v_n)$, we have $a^*\rho=(-1)^{n+1}\rho$. Let $\pi\colon S^n\to\mathbb{P}(\mathbb{R}^{n+1})$ be the map $x\mapsto\mathbb{R}x$. For $p\in S^n$ it restricts to a diffeomorphism from the open half-sphere $\{x\in S^n:\langle p,x\rangle>0\}$ to an open subset of the projective space. In the chart with $\lambda(x)=\langle p,x\rangle$ of {prf:ref}`prop-projective-space-smooth-structure` it is $x\mapsto x/\langle p,x\rangle$, with the inverse $y\mapsto y/|y|$.

   The projective space $\mathbb{P}(\mathbb{R}^{n+1})$ is orientable if and only if $n$ is odd. Indeed, let $\omega$ be an $n$-form without zeros on it. Then $\pi^*\omega=g\rho$ with a smooth function $g$ without zeros on $S^n$, which has a constant sign, because $S^n$ is connected. Since $\pi\circ a=\pi$, we have $g\rho=a^*(g\rho)=(-1)^{n+1}(g\circ a)\rho$. So $(-1)^{n+1}=1$. Conversely, let $n$ be odd. Then $a^*\rho=\rho$. For local inverses $s$ of $\pi$ as above the form $s^*\rho$ does not depend on the choice of $s$, because the other choice at the same point is $a\circ s$. So these forms define an $n$-form without zeros on $\mathbb{P}(\mathbb{R}^{n+1})$.
:::

:::{prf:proposition} Symplectic form of the cotangent bundle
:label: prop-symplectic-form-on-the-cotangent-bundle

Let $\lambda$ be the tautological one-form on the cotangent bundle $T^*M$ with the projection $\pi$, and let $\Theta=-d\lambda$.

1. The two-form $\Theta$ is closed. In the chart $(q_1,\dots,q_n,y_1,\dots,y_n)$ of {prf:ref}`prop-tautological-one-form`(1), with $q_i=x_i\circ\pi$, we have $\Theta=\sum_{i=1}^ndq_i\wedge dy_i$. For every $\xi\in T^*M$ the map $w\mapsto\Theta_\xi(w,\cdot)$ is a bijection from $T_\xi(T^*M)$ to its dual space.
1. The product $\Theta^n$ of $n$ factors $\Theta$ has no zeros. So $T^*M$ is orientable, even if $M$ is not.
1. For every $H\in C^\infty(T^*M)$ there is exactly one vector field $X_H$ on $T^*M$ with $\iota_{X_H}\Theta=dH$. In the chart of (1)

   $$
   X_H=\sum_{i=1}^n\Bigl(\frac{\partial H}{\partial y_i}\frac\partial{\partial q_i}-\frac{\partial H}{\partial q_i}\frac\partial{\partial y_i}\Bigr).
   $$

   The function $H$ is constant on the integral curves of $X_H$, and the flow $\theta$ of $X_H$ satisfies $\theta_t^*\Theta=\Theta$ on the domain of $\theta_t$, for all $t\in\mathbb{R}$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-tautological-one-form`(1) $\lambda=\sum_iy_i\,dq_i$, so $\Theta=-\sum_idy_i\wedge dq_i=\sum_idq_i\wedge dy_i$. For $w=\sum_i\bigl(a_i\frac\partial{\partial q_i}+b_i\frac\partial{\partial y_i}\bigr)$ we have $\Theta(w,\cdot)=\sum_i(a_i\,dy_i-b_i\,dq_i)$. This linear map is injective, and both spaces have the dimension $2n$.

(2) Two-forms commute, and $(dq_i\wedge dy_i)\wedge(dq_i\wedge dy_i)=0$. So $\Theta^n=n!\,dq_1\wedge dy_1\wedge\dots\wedge dq_n\wedge dy_n$, and this is $\pm n!$ times the product of the differentials of all coordinates. For $n=0$ it is the constant $1$. The second assertion follows from {prf:ref}`prop-orientations-of-smooth-manifolds`(1).

(3) By (1) the vector $X_H$ exists at every point and is unique. The comparison of $\sum_i(a_i\,dy_i-b_i\,dq_i)$ with $dH$ gives $a_i=\partial H/\partial y_i$ and $b_i=-\partial H/\partial q_i$. So $X_H$ is smooth. We have $X_HH=dH(X_H)=\Theta(X_H,X_H)=0$, and this is the derivative of $H$ along the integral curves. By Cartan's formula $L_{X_H}\Theta=d(\iota_{X_H}\Theta)+\iota_{X_H}(d\Theta)=d(dH)=0$, and {prf:ref}`cor-tensor-fields-invariant-under-a-flow` gives the last assertion.
:::

% history

Katz and Samelson describe the early history of differential forms. Katz reports that Volterra
stated in 1889 a theorem of Stokes for spaces of any dimension, in which direction cosines take
the place of products of differentials (pp. 181–182 of {cite}`Katz1981`). Samelson adds that
Volterra gave the coefficients of what amounts to the exterior derivative, without the notion of a
form, and wrote that the formula of Stokes can be established as in the usual case (p. 527 of
{cite}`Samelson2001`). In the third volume of his book on celestial mechanics, of 1899, Poincaré
says that by a theorem analogous to that of Stokes an integral of order $p$ over a closed variety
can be transformed into an integral of order $p+1$. He writes down the new integral with its
signs, and refers to two of his memoirs for the details (no. 238, pp. 9–10 of
{cite}`Poincare1899`). Further references are on [](#sec-differential-forms).

Chevalley defines the exterior derivative of an analytic form on a manifold by its coefficients in
a chart, and he proves that it does not depend on the chart and that it is compatible with
analytic maps (Chapter V, § III, pp. 148–151 of {cite}`Chevalley1946`). His orientations are
classes of alternating forms, as on this page. He integrates forms of the highest degree by means
of charts and sums of functions with small supports, in order to obtain invariant integrals on
groups, and he says that he does not prove the general formula of Stokes (Chapter V, p. 139 and §§
VI–VII of {cite}`Chevalley1946`). Spivak gives three ways to define the exterior derivative: by
the coefficients, by its rules, and by the formula with vector fields (Chapter 7, pp. 210–215 of
{cite}`Spivak1999`). Lang, and Kolář, Michor, and Slovák begin with the formula with vector fields
(Chapter V, Proposition 3.2 of {cite}`Lang1999`; 7.8 of {cite}`KolarMichorSlovak1993`).

In his book of 1922 on integral invariants Élie Cartan applies an infinitesimal transformation $A$
to differential forms by means of the increments of the variables and of their differentials, and
he says that this operation has to be regarded as interchangeable with differentiation (no. 86, p.
82 of {cite}`Cartan1922`). He also inserts $A$ into a form, which lowers the degree by one, and he
calls the relation between the two operations and the exterior derivative, which is the formula
$L_X=d\iota_X+\iota_Xd$, a fundamental formula (nos. 88 and 89, pp. 83–84 of {cite}`Cartan1922`).
Trautman describes the later history of the operator $L_X$ {cite:p}`Trautman2009`. Kolář, Michor,
and Slovák use the formula to derive the rules for $d$ from those for $L_X$ and $\iota_X$ (7.9,
pp. 65–66 of {cite}`KolarMichorSlovak1993`). Here it is derived from the rules for $d$, as in the
book of Lee (Theorem 14.35 of {cite}`Lee2013`).

The cited books prove the theorem of Stokes for manifolds with boundary (Theorem 16.11 of
{cite}`Lee2013`; Chapter 8, Theorem 6 of {cite}`Spivak1999`; Chapter XVII, Theorem 2.1 of
{cite}`Lang1999`). This page treats domains in a manifold without boundary, which Lee calls
regular domains. The argument with an orientation form in the proof of
{prf:ref}`thm-no-smooth-retraction-onto-the-boundary` is the hint in an exercise of Lee (Problem
16-4, p. 435 of {cite}`Lee2013`). Lee computes the integral of
{prf:ref}`ex-forms-on-spheres-and-projective-spaces` with the volume form of the sphere (Problem
16-9 of {cite}`Lee2013`), and he obtains the orientability of the projective spaces from covering
maps (Example 15.37 of {cite}`Lee2013`) and an exercise on the map $x\mapsto-x$ of the sphere
(Problem 15-3 of {cite}`Lee2013`). The sign of the symplectic form of the cotangent bundle is that
of Lee (Proposition 22.11 of {cite}`Lee2013`).

% formalisation-note

Mathlib contains differential forms on normed spaces. For manifolds it has the smooth bundle of alternating maps, whose sections are the differential forms, in the file `ContinuousAlternatingMap.lean` of the folder `Mathlib/Geometry/Manifold/VectorBundle`, but no exterior derivative of such sections was found in it. In Tau Ceti, by the Tau Ceti contributors, forms on manifolds with boundary or corners are in the folder
`TauCeti/Geometry/Manifold/DifferentialForm`. The exterior derivative is in `ExtDeriv.lean`. Its rules are in the files `Squared.lean`, `Naturality.lean`, and `VectorField.lean` and, for products, in `Wedge/Leibniz.lean`. Cartan's formula is in `LieDeriv.lean`. Orientations are in the folder `Orientation` of `TauCeti/Geometry/Manifold`, and the orientation of the boundary is in `Boundary/InducedOrientation.lean` there. The integral of a form and the theorem of Stokes for manifolds with boundary are in the subfolder `Integration`, in the files `TopForm.lean` and `Stokes.lean`. The symplectic form of the cotangent bundle is in the file `Liouville.lean` of the folder `TauCeti/Geometry/Symplectic/Cotangent/Bundle`.

The product rule for $L_X$, item (4) of {prf:ref}`thm-cartan-formula`, and the equation $L_{fX}\omega=f\,\iota_X(d\omega)+d(f\,\iota_X\omega)$, which gives item (5), are proved there for Lie algebroids, in the file `ChevalleyEilenberg.lean` of the folder `TauCeti/Geometry/Manifold/LieAlgebroid`. The tangent bundle is an example, and the file `LieAlgebroid.lean` of the folder `TauCeti/Geometry/Manifold/DeRham` shows that its exterior derivative is the one of this page.

The characterisation of the exterior derivative by its rules, and integrals over Borel sets as a
separate notion, were not found in the two libraries. Item (6) of {prf:ref}`thm-cartan-formula` is
there as a consequence of the homotopy invariance of de Rham cohomology. Of
{prf:ref}`thm-no-smooth-retraction-onto-the-boundary` only the case of a ball was found, for
continuous maps. In Tau Ceti domains appear as manifolds with boundary, and only the sets on which
a function is at most equal to a regular value are treated as subsets of a manifold.
