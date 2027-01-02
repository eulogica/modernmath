(sec-tensor-fields)=
# Tensor fields

A tensor field on a smooth manifold assigns to every point a function of finitely many linear forms and tangent vectors at this point that is
linear in each argument. Functions, vector fields, one-forms, and Riemannian metrics are tensor fields. For example, the Euclidean metric of the plane is the tensor field
$dx\otimes dx+dy\otimes dy$. In polar coordinates $x=r\cos s$ and $y=r\sin s$ we have $dx=\cos s\,dr-r\sin s\,ds$ and $dy=\sin s\,dr+r\cos s\,ds$, and the metric becomes
$dr\otimes dr+r^2\,ds\otimes ds$. The coefficients do not depend on $s$, and this expresses that rotations about the origin preserve the metric.

This page describes tensor fields by components in charts and as maps that are linear over the smooth functions. It treats products, contractions,
pullbacks, the integrals of one-forms along curves, and the derivative of a tensor field along the flow of a vector field.

This page contains the following statements.

* {prf:ref}`def-tensor-on-a-vector-space`: tensors on a vector space, tensor products, and contractions.
* {prf:ref}`prop-components-of-a-tensor`: components of a tensor.
* {prf:ref}`def-tensor-field`: tensor fields and one-forms.
* {prf:ref}`prop-bundle-of-tensors`: change of the chart and the bundle of tensors.
* {prf:ref}`thm-tensor-fields-as-multilinear-maps`: tensor fields are the maps that are linear over the smooth functions.
* {prf:ref}`def-pullback-of-a-tensor-field`: pullbacks.
* {prf:ref}`prop-rules-for-pullbacks-of-tensor-fields`: rules for pullbacks.
* {prf:ref}`def-curve-integral-on-a-manifold`: integral of a one-form along a curve.
* {prf:ref}`thm-curve-integrals-on-manifolds`: curve integrals and exact one-forms.
* {prf:ref}`def-lie-derivative-of-a-tensor-field`: the Lie derivative.
* {prf:ref}`thm-rules-for-lie-derivatives`: rules and formulas for Lie derivatives.
* {prf:ref}`thm-lie-derivative-is-unique`: the rules determine the Lie derivative, and $L_{[X,Y]}=L_XL_Y-L_YL_X$.
* {prf:ref}`cor-tensor-fields-invariant-under-a-flow`: tensor fields that are invariant under a flow.
* {prf:ref}`prop-killing-fields`: Killing fields of a Riemannian metric.
* {prf:ref}`prop-tautological-one-form`: the tautological one-form on the cotangent bundle.
* {prf:ref}`ex-tensor-fields`: computations.

Smooth manifolds are those of {prf:ref}`def-smooth-manifold`, and $\mathfrak{X}(M)$ is the set of the vector fields on $M$. Alternating tensor fields of type
$(0,l)$ are the differential forms.

(sec-tensors-on-a-vector-space)=
## Tensors on a vector space

:::{prf:definition} Tensors, tensor products, and contractions
:label: def-tensor-on-a-vector-space

Let $V$ be a real vector space of finite dimension with the dual space $V^*$, and let $k,l\ge0$ be integers. A *tensor of type $(k,l)$* on $V$ is a multilinear map

$$
A\colon(V^*)^k\times V^l\to\mathbb{R}.
$$

The number $k$ is the *contravariant* degree of $A$, and $l$ is the *covariant* degree. The tensors of type $(k,l)$ form a vector space $T^{k,l}(V)$, with $T^{0,0}(V)=\mathbb{R}$ and $T^{0,1}(V)=V^*$. We identify $v\in V$ with the tensor $\alpha\mapsto\alpha(v)$ of type $(1,0)$. So $T^{1,0}(V)=V$.

The *tensor product* of $A\in T^{k,l}(V)$ and $B\in T^{k',l'}(V)$ is the tensor $A\otimes B\in T^{k+k',l+l'}(V)$ with

$$
(A\otimes B)(\alpha,\alpha',v,v')=A(\alpha,v)\,B(\alpha',v')
$$

for $\alpha\in(V^*)^k$, $\alpha'\in(V^*)^{k'}$, $v\in V^l$, and $v'\in V^{l'}$.

Let $k,l\ge1$, let $1\le r\le k$ and $1\le s\le l$, and let $e_1,\dots,e_n$ be a basis of $V$ with the dual basis $\varepsilon^1,\dots,\varepsilon^n$. The *contraction* of $A\in T^{k,l}(V)$ at the places $r$ and $s$ is the tensor $C^r_sA\in T^{k-1,l-1}(V)$ with

$$
(C^r_sA)(\alpha_1,\dots,v_{l-1})=\sum_{i=1}^nA(\alpha_1,\dots,\varepsilon^i,\dots,\alpha_{k-1},v_1,\dots,e_i,\dots,v_{l-1}),
$$

where $\varepsilon^i$ is the argument with the number $r$ among the linear forms and $e_i$ is the argument with the number $s$ among the vectors. By {prf:ref}`prop-components-of-a-tensor`(3) it does not depend on the basis.
:::

:::{prf:proposition} Components of a tensor
:label: prop-components-of-a-tensor

Let $V$ be a real vector space of dimension $n$, let $e_1,\dots,e_n$ be a basis with the dual basis $\varepsilon^1,\dots,\varepsilon^n$, and let $A\in T^{k,l}(V)$. The *components* of $A$ for this basis are the numbers

$$
A^{i_1\dots i_k}_{j_1\dots j_l}=A(\varepsilon^{i_1},\dots,\varepsilon^{i_k},e_{j_1},\dots,e_{j_l}).
$$

1. The tensors $e_{i_1}\otimes\dots\otimes e_{i_k}\otimes\varepsilon^{j_1}\otimes\dots\otimes\varepsilon^{j_l}$ form a basis of $T^{k,l}(V)$, and the components of $A$ are its coefficients for this basis. So $\dim T^{k,l}(V)=n^{k+l}$.
1. Let $\tilde e_1,\dots,\tilde e_n$ be another basis of $V$, with the dual basis $\tilde\varepsilon^1,\dots,\tilde\varepsilon^n$, and let $\tilde e_b=\sum_jq_{jb}e_j$ and $\tilde\varepsilon^a=\sum_ip_{ai}\varepsilon^i$. Then the matrices $(p_{ai})$ and $(q_{jb})$ are inverse to each other, and the components for the new basis are

   $$
   \tilde A^{a_1\dots a_k}_{b_1\dots b_l}=\sum_{i_1,\dots,i_k}\sum_{j_1,\dots,j_l}p_{a_1i_1}\cdots p_{a_ki_k}\,q_{j_1b_1}\cdots q_{j_lb_l}\,A^{i_1\dots i_k}_{j_1\dots j_l}.
   $$
1. The contraction $C^r_sA$ does not depend on the basis. Its components are the sums over $a$ of $A^{i_1\dots a\dots i_{k-1}}_{j_1\dots a\dots j_{l-1}}$, with $a$ at the place $r$ above and at the place $s$ below. The components of $A\otimes B$ for $B\in T^{k',l'}(V)$ are the products of a component of $A$ and a component of $B$.
1. Let $\alpha_1,\dots,\alpha_k\in V^*$ and $v_1,\dots,v_l\in V$. The tensor

   $$
   A\otimes v_1\otimes\dots\otimes v_l\otimes\alpha_1\otimes\dots\otimes\alpha_k
   $$

   has the type $(k+l,l+k)$, and $k+l$ contractions take it to the number $A(\alpha_1,\dots,\alpha_k,v_1,\dots,v_l)$.
:::

:::{prf:proof}
(1) A multilinear map is determined by its values on the elements of bases, and these values can be prescribed. So $A\mapsto(A^{i_1\dots i_k}_{j_1\dots j_l})$ is an isomorphism $T^{k,l}(V)\to\mathbb{R}^{n^{k+l}}$. The tensor $e_{i_1}\otimes\dots\otimes\varepsilon^{j_l}$ has the value $1$ at $(\varepsilon^{i_1},\dots,\varepsilon^{i_k},e_{j_1},\dots,e_{j_l})$ and the value $0$ at all other families of basis elements. So these tensors correspond to the standard basis of $\mathbb{R}^{n^{k+l}}$.

(2) We have $\delta_{ab}=\tilde\varepsilon^a(\tilde e_b)=\sum_{i}p_{ai}q_{ib}$. The formula follows from the multilinearity of $A$.

(3) Fix the other arguments of $A$. Then $A$ becomes a bilinear map $h\colon V^*\times V\to\mathbb{R}$. There is a linear map $T\colon V\to V$ with $h(\alpha,v)=\alpha(Tv)$, namely the map $Tv=\sum_ih(\varepsilon^i,v)e_i$. So $\sum_ih(\varepsilon^i,e_i)=\sum_i\varepsilon^i(Te_i)$ is the trace of $T$, which does not depend on the basis. The formulas for the components are special cases of the definitions.

(4) Contract the $r$-th contravariant place of $A$ with the place of $\alpha_r$, for $1\le r\le k$, and the $s$-th covariant place of $A$ with the place of $v_s$, for $1\le s\le l$. The result is

$$
\sum_{i_1,\dots,i_k}\sum_{j_1,\dots,j_l}A^{i_1\dots i_k}_{j_1\dots j_l}\,\alpha_1(e_{i_1})\cdots\alpha_k(e_{i_k})\,\varepsilon^{j_1}(v_1)\cdots\varepsilon^{j_l}(v_l),
$$

and this is $A(\alpha_1,\dots,\alpha_k,v_1,\dots,v_l)$ because $A$ is multilinear.
:::

(sec-tensor-fields-and-components)=
## Tensor fields

:::{prf:definition} Tensor fields
:label: def-tensor-field

Let $M$ be a smooth manifold of dimension $n$. A *tensor field* of type $(k,l)$ on $M$ is a family $A=(A_p)_{p\in M}$ with $A_p\in T^{k,l}(T_pM)$. For a chart $\varphi=(x_1,\dots,x_n)$ of $M$ on $U$, the *components* of $A$ are the $n^{k+l}$ functions

$$
A^{i_1\dots i_k}_{j_1\dots j_l}\colon U\to\mathbb{R},\qquad p\mapsto A_p\Bigl(dx_{i_1}|_p,\dots,dx_{i_k}|_p,\frac\partial{\partial x_{j_1}}\Big|_p,\dots,\frac\partial{\partial x_{j_l}}\Big|_p\Bigr).
$$

The tensor field $A$ is *smooth* if its components in every chart are smooth. The set of the smooth tensor fields of type $(k,l)$ is denoted by $\mathcal{T}^{k,l}(M)$. The elements of $\Omega^1(M)=\mathcal{T}^{0,1}(M)$ are the *one-forms* on $M$. A tensor field of type $(0,l)$ is *covariant*. Sums, products with functions, tensor products, and contractions of tensor fields are defined at every point.
:::

By definition $\mathcal{T}^{0,0}(M)=C^\infty(M)$, and by {prf:ref}`prop-vector-field-components` $\mathcal{T}^{1,0}(M)=\mathfrak{X}(M)$. A Riemannian metric on $M$ is a smooth tensor field of type $(0,2)$ whose values are inner products. A tensor field $A$ of type $(1,1)$ corresponds to the family of the linear maps $a_p\colon T_pM\to T_pM$ with $A_p(\alpha,v)=\alpha(a_pv)$, and its contraction is the function $p\mapsto\operatorname{tr}a_p$.

:::{prf:proposition} Change of the chart and the bundle of tensors
:label: prop-bundle-of-tensors

Let $M$ be a smooth manifold of dimension $n$, and let $k,l\ge0$.

1. Let $\varphi=(x_1,\dots,x_n)$ and $\psi=(y_1,\dots,y_n)$ be charts of $M$ on the same open set $U$. The components $A^{i_1\dots i_k}_{j_1\dots j_l}$ of a tensor field $A$ in the chart $\varphi$ and its components $\tilde A^{a_1\dots a_k}_{b_1\dots b_l}$ in the chart $\psi$ satisfy

   $$
   \tilde A^{a_1\dots a_k}_{b_1\dots b_l}=\sum_{i_1,\dots,i_k}\sum_{j_1,\dots,j_l}\frac{\partial y_{a_1}}{\partial x_{i_1}}\cdots\frac{\partial y_{a_k}}{\partial x_{i_k}}\,\frac{\partial x_{j_1}}{\partial y_{b_1}}\cdots\frac{\partial x_{j_l}}{\partial y_{b_l}}\,A^{i_1\dots i_k}_{j_1\dots j_l}.
   $$
1. A tensor field is smooth if every point of $M$ has an open neighbourhood that is the domain of a chart in which its components are smooth.
1. The set $T^{k,l}TM$ of the pairs $(p,A)$ with $p\in M$ and $A\in T^{k,l}(T_pM)$ is, in exactly one way, a smooth vector bundle over $M$ of rank $n^{k+l}$ such that for every chart on $U$ the map that takes $(p,A)$ to $p$ and the components of $A$ is a smooth local trivialisation over $U$. Its smooth sections are the smooth tensor fields of type $(k,l)$.
1. Sums, products with smooth functions, tensor products, and contractions of smooth tensor fields are smooth.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-tangent-cotangent-bundle`(3) we have

$$
dy_a=\sum_i\frac{\partial y_a}{\partial x_i}\,dx_i,\qquad dx_j=\sum_b\frac{\partial x_j}{\partial y_b}\,dy_b .
$$

The second equation says that $dx_j\bigl(\frac\partial{\partial y_b}\bigr)=\frac{\partial x_j}{\partial y_b}$, so $\frac\partial{\partial y_b}=\sum_j\frac{\partial x_j}{\partial y_b}\frac\partial{\partial x_j}$. Now use {prf:ref}`prop-components-of-a-tensor`(2).

(2) Let $\psi$ be a chart on $U$ and $p\in U$. Near $p$ there is a chart in which the components of the tensor field are smooth. By (1), applied to the restrictions of the two charts to a common domain, its components in $\psi$ are smooth near $p$.

(3) The maps in the statement are linear bijections $T^{k,l}(T_pM)\to\mathbb{R}^{n^{k+l}}$ for every $p\in U$ ({prf:ref}`prop-components-of-a-tensor`(1)). By (1) the change from one of them to another is a linear map whose matrix has smooth entries. So {prf:ref}`thm-smooth-vector-bundle-from-trivialisations`(1) applies. By {prf:ref}`prop-smooth-sections-frames`(1) and (2) a section is smooth if and only if its components in every chart are smooth.

(4) By {prf:ref}`prop-components-of-a-tensor`(3) the components of the results are sums of products of components of the given tensor fields.
:::

:::{prf:theorem} Tensor fields as multilinear maps
:label: thm-tensor-fields-as-multilinear-maps

Let $M$ be a smooth manifold, and let $k,l\ge0$.

1. Let $k+l\ge1$. For $A\in\mathcal{T}^{k,l}(M)$, one-forms $\alpha_1,\dots,\alpha_k$, and vector fields $X_1,\dots,X_l$ on $M$ the function

   $$
   A(\alpha_1,\dots,\alpha_k,X_1,\dots,X_l)\colon p\mapsto A_p(\alpha_1|_p,\dots,\alpha_k|_p,X_1|_p,\dots,X_l|_p)
   $$

   is smooth. In this way the smooth tensor fields of type $(k,l)$ correspond to the maps
   $\Omega^1(M)^k\times\mathfrak{X}(M)^l\to C^\infty(M)$ that are linear over $C^\infty(M)$ in each argument.
1. Let $l\ge1$. The smooth tensor fields $A$ of type $(1,l)$ correspond to the maps $\Phi\colon\mathfrak{X}(M)^l\to\mathfrak{X}(M)$ that are linear over $C^\infty(M)$ in each argument, by the equation $A(\alpha,X_1,\dots,X_l)=\alpha(\Phi(X_1,\dots,X_l))$.
1. If $M$ is not empty and $\dim M\ge1$, then the Lie bracket $\mathfrak{X}(M)^2\to\mathfrak{X}(M)$ does not come from a tensor field in this way.
:::

:::{prf:proof}
(1) In a chart the function is $\sum A^{i_1\dots i_k}_{j_1\dots j_l}\,(\alpha_1)_{i_1}\cdots(\alpha_k)_{i_k}X_1^{j_1}\cdots X_l^{j_l}$, where $(\alpha_r)_i$ and $X_s^j$ are the components of $\alpha_r$ and $X_s$. So it is smooth, and the map is linear over $C^\infty(M)$ in each argument. Conversely, let $\Phi$ be such a map. {prf:ref}`thm-tensoriality`(1) applies to $k$ copies of the bundle $T^*M$, $l$ copies of $TM$, and the
bundle $M\times\mathbb{R}$. So there is exactly one tensor field $A$ with $\Phi(\alpha_1,\dots,X_l)(p)=A_p(\alpha_1|_p,\dots,X_l|_p)$ for all $p$. Let $\varphi=(x_1,\dots,x_n)$ be a chart at $p$, and let $h$ be a smooth function on $M$ with support in the domain of $\varphi$ that is $1$ near $p$ ({prf:ref}`prop-smooth-bump-functions`). Then $h\,dx_i$ and $h\frac\partial{\partial x_j}$, extended by $0$, are smooth on $M$, and near $p$ the components of $A$ are
the values of $\Phi$ at these one-forms and vector fields. So $A$ is smooth.

(2) For $\Phi$ as in the statement the map $(\alpha,X_1,\dots,X_l)\mapsto\alpha(\Phi(X_1,\dots,X_l))$ comes from exactly one $A\in\mathcal{T}^{1,l}(M)$ by (1). Conversely, let $A\in\mathcal{T}^{1,l}(M)$. For vector fields $X_1,\dots,X_l$ and $p\in M$ let $\Phi(X_1,\dots,X_l)(p)\in T_pM$ be the vector $v$ with $A_p(\alpha,X_1|_p,\dots,X_l|_p)=\alpha(v)$ for all $\alpha\in T_p^*M$. Its components in a chart are the functions $A(dx_i,X_1,\dots,X_l)$, which are smooth. So $\Phi(X_1,\dots,X_l)$ is a vector field, and $\Phi$ is linear over $C^\infty(M)$ in each argument.

(3) Let $p\in M$. There are a vector field $X$ with $X_p\ne0$ ({prf:ref}`prop-existence-smooth-sections`) and a function $f\in C^\infty(M)$ with $f(p)=0$ and $X_pf=1$, namely the product of a bump function at $p$ and a linear combination of the functions $x_i-x_i(p)$ for a chart at $p$. By {prf:ref}`prop-lie-bracket-vector-fields`(3) $[fX,X]=-(Xf)X$. If the bracket came from a tensor field, then $[fX,X]_p$ would depend only on the values $(fX)_p=0$ and $X_p$, so it would be $0$. But it is $-X_p$.
:::

:::{prf:definition} Pullback of tensor fields
:label: def-pullback-of-a-tensor-field

Let $f\colon M\to N$ be a smooth map between smooth manifolds. The *pullback* of a covariant tensor field $B$ of type $(0,l)$ on $N$ is the tensor field $f^*B$ of type $(0,l)$ on $M$ with

$$
(f^*B)_p(v_1,\dots,v_l)=B_{f(p)}(df_pv_1,\dots,df_pv_l)\qquad(p\in M,\ v_1,\dots,v_l\in T_pM).
$$

For $l=0$ this is $f^*B=B\circ f$. If $df_p$ is an isomorphism for every $p\in M$, then the *pullback* of a tensor field $B$ of any type $(k,l)$ on $N$ is the tensor field $f^*B$ of type $(k,l)$ on $M$ with

$$
(f^*B)_p(\alpha_1,\dots,\alpha_k,v_1,\dots,v_l)=B_{f(p)}\bigl(\alpha_1\circ(df_p)^{-1},\dots,\alpha_k\circ(df_p)^{-1},df_pv_1,\dots\bigr).
$$
:::

For a vector field $Y$ on $N$ the second formula gives $(f^*Y)_p=(df_p)^{-1}Y_{f(p)}$. If $f$ is a diffeomorphism, this is $(f^{-1})_*Y$.

:::{prf:proposition} Rules for pullbacks
:label: prop-rules-for-pullbacks-of-tensor-fields

Let $f\colon M\to N$ and $g\colon N\to P$ be smooth maps. Let all tensor fields be smooth, and let them be covariant unless $df_p$ and $dg_q$ are isomorphisms for all $p\in M$ and $q\in N$.

1. The tensor field $f^*B$ is smooth. If $x_1,\dots,x_m$ are the coordinates of a chart of $M$ on $U$, $y_1,\dots,y_n$ are the coordinates of a chart of $N$ on $W$, and $f_b=y_b\circ f$, then a covariant tensor field $B$ satisfies

   $$
   (f^*B)_{j_1\dots j_l}=\sum_{b_1,\dots,b_l}(B_{b_1\dots b_l}\circ f)\,\frac{\partial f_{b_1}}{\partial x_{j_1}}\cdots\frac{\partial f_{b_l}}{\partial x_{j_l}}\qquad\text{on }U\cap f^{-1}(W).
   $$
1. We have $f^*(B+B')=f^*B+f^*B'$, $f^*(B\otimes B')=f^*B\otimes f^*B'$, $f^*(hB)=(h\circ f)f^*B$, and $f^*(dh)=d(h\circ f)$ for $h\in C^\infty(N)$.
1. We have $(g\circ f)^*=f^*\circ g^*$, and the pullback under the identity is the identity.
1. If all $df_p$ are isomorphisms, then $f^*(C^r_sB)=C^r_s(f^*B)$ for all types and

   $$
   f^*\bigl(B(\beta_1,\dots,\beta_k,Y_1,\dots,Y_l)\bigr)=(f^*B)(f^*\beta_1,\dots,f^*\beta_k,f^*Y_1,\dots,f^*Y_l).
   $$
:::

:::{prf:proof}
(1) The formula holds because $df_p\frac\partial{\partial x_j}\big|_p=\sum_b\frac{\partial f_b}{\partial x_j}(p)\frac\partial{\partial y_b}\big|_{f(p)}$. So the pullback of a smooth covariant tensor field is smooth. Let all $df_p$ be isomorphisms. By {prf:ref}`thm-inverse-function-manifolds` every point of $M$ has an open neighbourhood $U$ that $f$ maps diffeomorphically onto an open set $f(U)$, and we may choose $U$ so small that $f(U)$ is the domain of a chart $(y_1,\dots,y_n)$. The functions $y_i\circ f$ are a chart of $M$ on $U$. For these two charts $df_p$ takes
$\frac\partial{\partial(y_i\circ f)}$ to $\frac\partial{\partial y_i}$, and $d(y_i\circ f)_p\circ(df_p)^{-1}=dy_i|_{f(p)}$. So the components of $f^*B$ are the components of $B$, composed with $f$, and they are smooth.

(2) and (3). The first three equations of (2) follow from the definition, and $d(h\circ f)_p=dh_{f(p)}\circ df_p$ by the chain rule. The chain rule $d(g\circ f)_p=dg_{f(p)}\circ df_p$ gives (3).

(4) If $e_1,\dots,e_n$ is a basis of $T_pM$ with the dual basis $\varepsilon^1,\dots,\varepsilon^n$, then $df_pe_1,\dots,df_pe_n$ is a basis of $T_{f(p)}N$ with the dual basis $\varepsilon^i\circ(df_p)^{-1}$. We compute $C^r_sB$ at $f(p)$ with this basis and obtain the first equation. The second equation follows from the first and (2) by {prf:ref}`prop-components-of-a-tensor`(4), or from the definition.
:::

(sec-curve-integrals-on-manifolds)=
## Integrals of one-forms along curves

:::{prf:definition} Integral of a one-form along a curve
:label: def-curve-integral-on-a-manifold

Let $\omega$ be a one-form on a smooth manifold $M$, and let $\gamma\colon[a,b]\to M$ be a piecewise continuously differentiable curve. The *integral* of $\omega$ along $\gamma$ is

$$
\int_\gamma\omega=\int_a^b\omega_{\gamma(t)}(\gamma'(t))\,dt .
$$

The function under the integral is defined and continuous outside a finite set, and it is bounded. The one-form $\omega$ is *exact* if there is a function $h\in C^\infty(M)$ with $dh=\omega$. The curve $\gamma$ is *closed* if $\gamma(a)=\gamma(b)$.
:::

:::{prf:theorem} Curve integrals and exact one-forms
:label: thm-curve-integrals-on-manifolds

Let $\omega$ be a one-form on a smooth manifold $M$, and let $\gamma\colon[a,b]\to M$ be a piecewise continuously differentiable curve.

1. If $\omega=f^*\eta$ for a smooth map $f\colon M\to N$ and a one-form $\eta$ on $N$, then $\int_\gamma f^*\eta=\int_{f\circ\gamma}\eta$.
1. Let $s\colon[c,d]\to[a,b]$ be continuously differentiable, monotone, and surjective. Then $\int_{\gamma\circ s}\omega=\int_\gamma\omega$ if $s$ is increasing, and $\int_{\gamma\circ s}\omega=-\int_\gamma\omega$ if $s$ is decreasing.
1. If $h\in C^\infty(M)$, then $\int_\gamma dh=h(\gamma(b))-h(\gamma(a))$.
1. The following are equivalent.

   1. The one-form $\omega$ is exact.
   1. The integral of $\omega$ along a piecewise continuously differentiable curve depends only on the initial point and the end point of the curve.
   1. The integral of $\omega$ along every closed piecewise continuously differentiable curve in $M$ is $0$.
:::

:::{prf:proof}
(1) The velocity of $f\circ\gamma$ at $t$ is $df_{\gamma(t)}(\gamma'(t))$.

(2) Let $[a,b]$ be divided into intervals $[t_{i-1},t_i]$ on which $\gamma$ is continuously differentiable. Since $s$ is monotone, the set $s^{-1}([t_{i-1},t_i])$ is an interval. So $\gamma\circ s$ is piecewise continuously differentiable, with the velocity $s'(u)\gamma'(s(u))$ on the interior of this interval. The equation is the substitution rule on each of the intervals.

(3) The function $h\circ\gamma$ is continuous, and it has the derivative $dh_{\gamma(t)}(\gamma'(t))$ outside a finite set.

(4) (a) implies (b) by (3). Assume (b). If $\gamma$ is closed, then it has the same initial point and end point as the constant curve at $\gamma(a)$, along which the integral is $0$. So (c) holds. Assume (c). Let $\gamma$ and $\eta$ be curves with the same initial point and the same end point. The curve that runs through $\gamma$ and then through $\eta$ in the opposite direction is closed. By (2) the integral along it is $\int_\gamma\omega-\int_\eta\omega$. So (b) holds.

Assume (b). We say that two points of $M$ are equivalent if a piecewise continuously differentiable curve joins them. This is an equivalence relation. Its classes are open, because in a chart whose image is an open ball every point is joined to the centre by a segment. Choose a point in every class. For $p\in M$ let $h(p)$ be the integral of $\omega$ along a curve from the chosen point of its class to $p$. By (b) the number $h(p)$ is well defined. Let $\varphi=(x_1,\dots,x_n)$ be a chart on $U$ whose image is an open ball, and let $\omega=\sum_i\omega_i\,dx_i$ on $U$. For $x\in\varphi(U)$ and small $t$ we continue a
curve that ends at $\varphi^{-1}(x)$ by the segment from $x$ to $x+te_i$ and obtain

$$
h(\varphi^{-1}(x+te_i))-h(\varphi^{-1}(x))=\int_0^t\omega_i(\varphi^{-1}(x+ue_i))\,du .
$$

So the partial derivatives of $h\circ\varphi^{-1}$ are the smooth functions $\omega_i\circ\varphi^{-1}$. Hence $h\circ\varphi^{-1}$ is smooth, and $dh=\omega$ on $U$.
:::

For open subsets of $\mathbb{R}^n$ this is {prf:ref}`thm-path-independence`, which also covers continuous one-forms.

(sec-lie-derivatives-of-tensor-fields)=
## Lie derivatives

Let $X$ be a vector field on a smooth manifold $M$ with the flow $\theta\colon D\to M$ of {prf:ref}`def-flow-of-a-vector-field`. For $t\in\mathbb{R}$ the map $\theta_t$ is a diffeomorphism from the open set $M_t$ onto the open set $M_{-t}$ ({prf:ref}`thm-flow-of-a-vector-field`(3)). So for a tensor field $A$ on $M$ of any type the tensor field $\theta_t^*A$ is defined on $M_t$. For $p\in M$ the tensors $(\theta_t^*A)_p$ with $t\in J_p$ belong to the vector space $T^{k,l}(T_pM)$.

:::{prf:definition} Lie derivative of a tensor field
:label: def-lie-derivative-of-a-tensor-field

Let $X$ be a vector field on $M$ with the flow $\theta$, and let $A\in\mathcal{T}^{k,l}(M)$. The *Lie derivative* of $A$ along $X$ is the tensor field $L_XA$ of type $(k,l)$ with

$$
(L_XA)_p=\frac d{dt}\Big|_{t=0}(\theta_t^*A)_p\in T^{k,l}(T_pM)\qquad(p\in M).
$$

The derivative exists by {prf:ref}`thm-rules-for-lie-derivatives`. For vector fields $A$ this is {prf:ref}`def-lie-derivative-of-a-vector-field`.
:::

:::{prf:theorem} Rules for Lie derivatives
:label: thm-rules-for-lie-derivatives

Let $X$ be a vector field on $M$ with the flow $\theta$, let $A\in\mathcal{T}^{k,l}(M)$ and $B\in\mathcal{T}^{k',l'}(M)$, and let $f\in C^\infty(M)$.

1. The derivative in {prf:ref}`def-lie-derivative-of-a-tensor-field` exists, $L_XA$ is a smooth tensor field, and

   $$
   \frac d{dt}(\theta_t^*A)_p=(\theta_t^*L_XA)_p\qquad\text{for all }(t,p)\in D.
   $$
1. We have $L_Xf=Xf$, $L_XY=[X,Y]$ for $Y\in\mathfrak{X}(M)$, and $L_X(df)=d(Xf)$.
1. The map $L_X$ is linear over $\mathbb{R}$, and it satisfies

   $$
   \begin{gathered}
   L_X(A\otimes B)=(L_XA)\otimes B+A\otimes L_XB,\\
   L_X(fA)=(Xf)A+f\,L_XA,\qquad L_X(C^r_sA)=C^r_s(L_XA).
   \end{gathered}
   $$
1. For one-forms $\alpha_1,\dots,\alpha_k$ and vector fields $X_1,\dots,X_l$ on $M$ we have

   $$
   \begin{aligned}
   (L_XA)(\alpha_1,\dots,X_l)={}&X\bigl(A(\alpha_1,\dots,X_l)\bigr)-\sum_{r=1}^kA(\alpha_1,\dots,L_X\alpha_r,\dots,X_l)\\
   &-\sum_{s=1}^lA(\alpha_1,\dots,[X,X_s],\dots,X_l).
   \end{aligned}
   $$
1. Let $X=\sum_aX^a\frac\partial{\partial x_a}$ in a chart with the coordinates $x_1,\dots,x_n$. The components of $L_XA$ are

   $$
   \sum_aX^a\frac{\partial A^{i_1\dots i_k}_{j_1\dots j_l}}{\partial x_a}-\sum_{r=1}^k\sum_a\frac{\partial X^{i_r}}{\partial x_a}A^{i_1\dots a\dots i_k}_{j_1\dots j_l}+\sum_{s=1}^l\sum_a\frac{\partial X^a}{\partial x_{j_s}}A^{i_1\dots i_k}_{j_1\dots a\dots j_l},
   $$

   where $a$ replaces $i_r$ in the second sum and $j_s$ in the third sum.
1. Let $g\colon N\to M$ be a smooth map and $Z$ a vector field on $N$ that is $g$-related to $X$. If $A$ is covariant, or if all $dg_q$ with $q\in N$ are isomorphisms, then $L_Z(g^*A)=g^*(L_XA)$.
:::

:::{prf:proof}
(1) Let $p_0\in M$, and let $(x_1,\dots,x_n)$ be a chart on an open neighbourhood $U$ of $p_0$. By {prf:ref}`thm-flow-of-a-vector-field`(1) there are $\varepsilon>0$ and an open neighbourhood $V\subseteq U$ of $p_0$ with $(-\varepsilon,\varepsilon)\times V\subseteq D$ and $\theta((-\varepsilon,\varepsilon)\times V)\subseteq U$. For $|t|<\varepsilon$ and $p\in V$ let $Q(t,p)=(q_{bj}(t,p))$ be the matrix of $d(\theta_t)_p$ for the coordinate vector fields, $q_{bj}=\frac{\partial(x_b\circ\theta_t)}{\partial x_j}$, and let $P=(p_{ia})$ be its inverse. The
entries of $Q$ are smooth on $(-\varepsilon,\varepsilon)\times V$, and so are those of $P$. We have $d(\theta_t)_p\frac\partial{\partial x_j}=\sum_bq_{bj}\frac\partial{\partial x_b}$ and $dx_i|_p\circ(d(\theta_t)_p)^{-1}=\sum_ap_{ia}\,dx_a|_{\theta_t(p)}$. So the components of $\theta_t^*A$ at $p$ are

$$
\sum_{a_1,\dots,a_k}\sum_{b_1,\dots,b_l}p_{i_1a_1}\cdots p_{i_ka_k}\,q_{b_1j_1}\cdots q_{b_lj_l}\,A^{a_1\dots a_k}_{b_1\dots b_l}(\theta_t(p)).
$$

These are smooth functions of $(t,p)$. So the derivative at $t=0$ exists and is a smooth function of $p\in V$.

Let $(t,p)\in D$ and $q=\theta_t(p)$. The linear map $F\colon T^{k,l}(T_qM)\to T^{k,l}(T_pM)$ that is given by composition with $d(\theta_t)_p$ and its inverse satisfies $(\theta_t^*C)_p=F(C_q)$ for all tensor fields $C$ of type $(k,l)$. For small $s$ we have $\theta_{t+s}=\theta_s\circ\theta_t$ near $p$. Hence $(\theta_{t+s}^*A)_p=(\theta_t^*(\theta_s^*A))_p=F((\theta_s^*A)_q)$. The derivative at $s=0$ is $F((L_XA)_q)=(\theta_t^*L_XA)_p$.

(2) We have $(\theta_t^*f)(p)=f(\theta_t(p))$, and the derivative at $t=0$ is $X_pf$. The second equation is {prf:ref}`thm-lie-derivative-is-the-bracket`. By {prf:ref}`prop-rules-for-pullbacks-of-tensor-fields`(2) the components of $\theta_t^*(df)$ in a chart are $\frac{\partial(f\circ\theta_t)}{\partial x_i}$. The function $(t,p)\mapsto f(\theta_t(p))$ is smooth, so we can exchange the derivatives with respect to $t$ and $x_i$. At $t=0$ we obtain $\frac{\partial(Xf)}{\partial x_i}$.

(3) By {prf:ref}`prop-rules-for-pullbacks-of-tensor-fields` the pullback $\theta_t^*$ is linear and commutes with tensor products and contractions. At every point the tensor product is bilinear and the contraction is linear. So the equations follow from the rules for the derivative of a bilinear and of a linear function. For a function $f$ we have $fA=f\otimes A$.

(4) By {prf:ref}`prop-components-of-a-tensor`(4) the function $A(\alpha_1,\dots,\alpha_k,X_1,\dots,X_l)$ arises by contractions from the tensor field $A\otimes X_1\otimes\dots\otimes X_l\otimes\alpha_1\otimes\dots\otimes\alpha_k$. We apply $L_X$ and use (2) and (3). By the product rule the result is the sum of $(L_XA)(\alpha_1,\dots,X_l)$, of the terms $A(\dots,L_X\alpha_r,\dots)$, and of the terms $A(\dots,[X,X_s],\dots)$.

(5) For small $|t|$ the tensor $(\theta_t^*A)_p$ depends only on the restrictions of $A$ and $X$ to a neighbourhood of $p$. So we may replace $M$ by the domain of the chart and use (4) with $\alpha_r=dx_{i_r}$ and $X_s=\frac\partial{\partial x_{j_s}}$. By (2) we have $L_X(dx_i)=d(X^i)=\sum_a\frac{\partial X^i}{\partial x_a}dx_a$, and by {prf:ref}`prop-lie-bracket-vector-fields`(2) $\bigl[X,\frac\partial{\partial x_j}\bigr]=-\sum_a\frac{\partial X^a}{\partial x_j}\frac\partial{\partial x_a}$.

(6) Let $\eta$ be the flow of $Z$, and let $q\in N$. By {prf:ref}`prop-flows-of-related-fields`(1) we have $g\circ\eta_t=\theta_t\circ g$ near $q$ for small $|t|$. Hence $(\eta_t^*g^*A)_q=(g^*\theta_t^*A)_q$, and the right-hand side is the image of $(\theta_t^*A)_{g(q)}$ under a linear map that does not depend on $t$. The derivative at $t=0$ is the equation.
:::

:::{prf:theorem} The rules determine the Lie derivative
:label: thm-lie-derivative-is-unique

Let $M$ be a smooth manifold.

1. Let $X\in\mathfrak{X}(M)$, and for all $k,l\ge0$ let $\mathcal{D}\colon\mathcal{T}^{k,l}(M)\to\mathcal{T}^{k,l}(M)$ be a map that is linear over $\mathbb{R}$. If

   $$
   \begin{gathered}
   \mathcal{D}f=Xf,\qquad\mathcal{D}Y=[X,Y],\qquad\mathcal{D}(C^r_sA)=C^r_s(\mathcal{D}A),\\
   \mathcal{D}(A\otimes B)=(\mathcal{D}A)\otimes B+A\otimes\mathcal{D}B
   \end{gathered}
   $$

   for all $f\in C^\infty(M)$, $Y\in\mathfrak{X}(M)$, and smooth tensor fields $A$ and $B$, then $\mathcal{D}=L_X$.
1. For $X,Y\in\mathfrak{X}(M)$ and $c\in\mathbb{R}$ we have, on tensor fields of every type,

   $$
   L_{X+Y}=L_X+L_Y,\qquad L_{cX}=c\,L_X,\qquad L_{[X,Y]}=L_XL_Y-L_YL_X .
   $$
:::

:::{prf:proof}
(1) Let $\alpha$ be a one-form and $Y$ a vector field. Then $\alpha(Y)=C^1_1(Y\otimes\alpha)$, and the assumptions give

$$
X(\alpha(Y))=C^1_1\bigl([X,Y]\otimes\alpha+Y\otimes\mathcal{D}\alpha\bigr)=\alpha([X,Y])+(\mathcal{D}\alpha)(Y).
$$

By {prf:ref}`thm-rules-for-lie-derivatives` the map $L_X$ has the same properties, so $(L_X\alpha)(Y)$ has the same value. Hence $\mathcal{D}\alpha=L_X\alpha$ by {prf:ref}`thm-tensor-fields-as-multilinear-maps`(1). Now let $A$ be of type $(k,l)$ with $k+l\ge1$. The proof of {prf:ref}`thm-rules-for-lie-derivatives`(4) uses only the product rule, the rule for contractions, and the values on functions and vector fields. So the formula there holds for $\mathcal{D}$ in the place of $L_X$. Its right-hand side is the same
for $\mathcal{D}$ and $L_X$. So $\mathcal{D}A=L_XA$.

(2) The maps $L_X+L_Y$, $cL_X$, and $\mathcal{D}=L_XL_Y-L_YL_X$ are linear over $\mathbb{R}$ and commute with contractions. They satisfy the product rule. For $\mathcal{D}$ this holds because the terms $(L_XA)\otimes L_YB$ and $(L_YA)\otimes L_XB$ occur in $L_XL_Y(A\otimes B)$ and in $L_YL_X(A\otimes B)$. Their values on a function $f$ are $(X+Y)f$, $cXf$, and $X(Yf)-Y(Xf)=[X,Y]f$. Their values on a vector field $Z$ are $[X+Y,Z]$, $[cX,Z]$, and $[X,[Y,Z]]-[Y,[X,Z]]=[[X,Y],Z]$ by the Jacobi identity. So (1) applies, to the vector fields $X+Y$, $cX$, and $[X,Y]$.
:::

:::{prf:corollary} Tensor fields that are invariant under a flow
:label: cor-tensor-fields-invariant-under-a-flow

Let $X$ be a vector field on a smooth manifold $M$ with the flow $\theta$, and let $A\in\mathcal{T}^{k,l}(M)$. Then $L_XA=0$ if and only if $\theta_t^*A=A$ on $M_t$ for all $t\in\mathbb{R}$.
:::

:::{prf:proof}
Let $L_XA=0$ and $p\in M$. By {prf:ref}`thm-rules-for-lie-derivatives`(1) the function $t\mapsto(\theta_t^*A)_p$ on the interval $J_p$ has the derivative $0$, so it is constant. Its value at $0$ is $A_p$. The other implication follows from the definition of $L_XA$.
:::

:::{prf:proposition} Killing fields
:label: prop-killing-fields

Let $g$ be a Riemannian metric on a smooth manifold $M$ of dimension $n$. A vector field $X$ on $M$ is a *Killing field* of $g$ if $L_Xg=0$.

1. Let $\theta\colon D\to M$ be the flow of $X$. The vector field $X$ is a Killing field if and only if

   $$
   g(d(\theta_t)_pv,d(\theta_t)_pw)=g(v,w)\qquad\text{for all }(t,p)\in D\text{ and }v,w\in T_pM .
   $$

   This holds if and only if in the charts of a family whose domains cover $M$

   $$
   \sum_{a=1}^n\Bigl(X^a\frac{\partial g_{ij}}{\partial x_a}+g_{aj}\frac{\partial X^a}{\partial x_i}+g_{ia}\frac{\partial X^a}{\partial x_j}\Bigr)=0\qquad(1\le i,j\le n).
   $$
1. The Killing fields form a linear subspace of $\mathfrak{X}(M)$ that contains the bracket of any two of its elements.
1. Let $U\subseteq\mathbb{R}^n$ be open, connected, and not empty, and let $g$ be the Euclidean metric. The Killing fields on $U$ are the vector fields $X(x)=Bx+b$ with a skew-symmetric matrix $B\in\mathbb{R}^{n\times n}$ and a vector $b\in\mathbb{R}^n$. They form a vector space of dimension $\frac{n(n+1)}2$.
:::

:::{prf:proof}
(1) The first equation says that $\theta_t^*g=g$ on $M_t$ for all $t$. So the first equivalence is {prf:ref}`cor-tensor-fields-invariant-under-a-flow`. By {prf:ref}`thm-rules-for-lie-derivatives`(5) the sums in the second equation are the components of $L_Xg$.

(2) If $L_Xg=L_Yg=0$, then $L_{cX+Y}g=0$ for $c\in\mathbb{R}$ and $L_{[X,Y]}g=L_XL_Yg-L_YL_Xg=0$ by {prf:ref}`thm-lie-derivative-is-unique`(2).

(3) By (1) the vector field $X=(X_1,\dots,X_n)$ is a Killing field if and only if $\partial_iX_j+\partial_jX_i=0$ for all $i$ and $j$. This holds for $X(x)=Bx+b$ with $B$ skew-symmetric. Conversely, let it hold. The functions $c_{ijk}=\partial_i\partial_jX_k$ are symmetric in $i$ and $j$ and skew-symmetric in $j$ and $k$. So

$$
c_{ijk}=c_{jik}=-c_{jki}=-c_{kji}=c_{kij}=c_{ikj}=-c_{ijk},
$$

and all second derivatives of $X$ are zero. Since $U$ is connected, the derivative $DX$ is a constant matrix $B$, and $X(x)-Bx$ is a constant vector $b$. The equations say that $B$ is skew-symmetric. The matrix $B=DX$ and the vector $b$ are determined by $X$, and the skew-symmetric matrices form a space of dimension $\frac{n(n-1)}2$.
:::

(sec-tautological-one-form)=
## The tautological one-form

:::{prf:proposition} Tautological one-form on the cotangent bundle
:label: prop-tautological-one-form

Let $M$ be a smooth manifold of dimension $n$ with the cotangent bundle $\pi\colon T^*M\to M$. For $p\in M$, $\xi\in T_p^*M$, and $w\in T_\xi(T^*M)$ let

$$
\lambda_\xi(w)=\xi(d\pi_\xi w).
$$

1. The family $\lambda$ is a one-form on the smooth manifold $T^*M$ of dimension $2n$. It is the *tautological one-form*. For a chart $(x_1,\dots,x_n)$ of $M$ on $U$ the functions $x_i\circ\pi$ and $y_i(\xi)=\xi\bigl(\frac\partial{\partial x_i}\bigr)$ are a chart of $T^*M$ on $\pi^{-1}(U)$, and there

   $$
   \lambda=\sum_{i=1}^ny_i\,d(x_i\circ\pi).
   $$
1. A one-form $\alpha$ on $M$ is a smooth map $\alpha\colon M\to T^*M$ with $\pi\circ\alpha=\operatorname{id}_M$, and $\alpha^*\lambda=\alpha$. The form $\lambda$ is the only one-form on $T^*M$ with this property for all $\alpha\in\Omega^1(M)$.
1. Let $f\colon M\to N$ be a diffeomorphism. The map $F\colon T^*M\to T^*N$ with $F(\xi)=\xi\circ(df_p)^{-1}$ for $\xi\in T_p^*M$ is a diffeomorphism, and $F^*\lambda_N=\lambda_M$ for the tautological one-forms $\lambda_M$ and $\lambda_N$.
:::

:::{prf:proof}
(1) The map $\pi^{-1}(U)\to U\times\mathbb{R}^n$, $\xi\mapsto(\pi(\xi),y_1(\xi),\dots,y_n(\xi))$, is the smooth local trivialisation for the frame $dx_1,\dots,dx_n$. So the functions $x_i\circ\pi$ and $y_i$ are a chart. For $\xi\in T_p^*M$ with $p\in U$ we have $\xi=\sum_iy_i(\xi)\,dx_i|_p$ and $dx_i|_p\circ d\pi_\xi=d(x_i\circ\pi)_\xi$. This is the formula for $\lambda$, and it shows that $\lambda$ is smooth.

(2) The smooth sections of $T^*M$ are the one-forms. At $p\in M$ and for $v\in T_pM$ we have

$$
(\alpha^*\lambda)_p(v)=\lambda_{\alpha(p)}(d\alpha_pv)=\alpha_p\bigl(d\pi_{\alpha(p)}d\alpha_pv\bigr)=\alpha_p(v).
$$

Let $\mu$ be another one-form with this property, and let $\nu=\mu-\lambda$. Then $\alpha^*\nu=0$ for all $\alpha$. If $n=0$, then all one-forms on $T^*M$ are $0$. Let $n\ge1$, let $\xi\in T_p^*M$, and take a chart at $p$. For a matrix $(a_{ij})\in\mathbb{R}^{n\times n}$ there is a one-form $\alpha$ on $M$ that is $\sum_i\bigl(y_i(\xi)+\sum_ja_{ij}(x_j-x_j(p))\bigr)dx_i$ near $p$, by multiplication with a bump function. In the coordinates $(x\circ\pi,y)$ the vector $d\alpha_pv$ is $(v,av)$. If $v\ne0$, then every $w\in\mathbb{R}^n$ has the form $av$ for a
matrix $a$. So $\nu_\xi$ is $0$ at all vectors $(v,w)$ with $v\ne0$. These vectors generate $\mathbb{R}^{2n}$, because $(0,w)=(v,w)-(v,0)$. Hence $\nu_\xi=0$.

(3) Let $(z_1,\dots,z_n)$ be a chart of $N$ on $W$. The functions $z_i\circ f$ are a chart of $M$ on $f^{-1}(W)$, and $df$ takes $\frac\partial{\partial(z_i\circ f)}$ to $\frac\partial{\partial z_i}$. So in the charts of $T^*M$ and $T^*N$ that belong to these charts by (1) the map $F$ is the identity. Hence $F$ is a diffeomorphism. Since $\pi_N\circ F=f\circ\pi_M$, we have

$$
(F^*\lambda_N)_\xi(w)=\xi\bigl((df_p)^{-1}d(\pi_N\circ F)_\xi w\bigr)=\xi\bigl((df_p)^{-1}df_p\,d(\pi_M)_\xi w\bigr)=(\lambda_M)_\xi(w).
$$
:::

(sec-examples-of-tensor-fields)=
## Examples

:::{prf:example} Computations with tensor fields
:label: ex-tensor-fields

1. *Polar coordinates.* The map $f(r,s)=(r\cos s,r\sin s)$ from $(0,\infty)\times\mathbb{R}$ to $\mathbb{R}^2$ has invertible derivatives. For the Euclidean metric $g=dx\otimes dx+dy\otimes dy$ the formulas for $f^*dx$ and $f^*dy$ in the introduction give $f^*g=dr\otimes dr+r^2\,ds\otimes ds$. Let $X=-y\frac\partial{\partial x}+x\frac\partial{\partial y}$ and $E=x\frac\partial{\partial x}+y\frac\partial{\partial y}$. Then $f^*X=\frac\partial{\partial s}$ and $f^*E=r\frac\partial{\partial r}$. The components of $f^*g$ and of $\frac\partial{\partial s}$ do not depend on $s$, so
   $L_Xg=0$ on $\mathbb{R}^2\setminus\{0\}$ by {prf:ref}`thm-rules-for-lie-derivatives`(5) and (6), and by continuity on $\mathbb{R}^2$. The flow of $X$ consists of the rotations about $0$. The same formula gives $L_Eg=2g$, and the flow $\theta_t(x)=e^tx$ of $E$ satisfies $\theta_t^*g=e^{2t}g$.
1. *The Lie derivative depends on the derivative of the vector field.* On $\mathbb{R}$ let $X=\frac d{dx}$. Then $L_X(dx)=d(1)=0$ and $L_{xX}(dx)=d(x)=dx$. At $0$ the vector field $xX$ has the value $0$, but $L_{xX}(dx)$ has not.
1. *Second partial derivatives are not the components of a tensor field.* On $\mathbb{R}$ consider the function $h=x$ and the charts $x$ and $y=e^x$. The second derivative of $h$ is $0$ in the first chart. In the second chart $h=\log y$, with the second derivative $-y^{-2}$. By {prf:ref}`prop-bundle-of-tensors`(1) a tensor field whose components are $0$ in one chart has the components $0$ in every chart on the same set.
1. *A one-form that is not exact.* Let $\omega$ be the pullback of $-y\,dx+x\,dy$ to the circle $S^1\subseteq\mathbb{R}^2$. The integral of $\omega$ along the closed curve $\gamma(t)=(\cos t,\sin t)$ with $0\le t\le2\pi$ is $\int_0^{2\pi}(\sin^2t+\cos^2t)\,dt=2\pi$. So $\omega$ is not exact. Near every point of $S^1$ it is $dh$ for an angle function $h$.
1. *Fields of linear maps.* Let $A\in\mathcal{T}^{1,1}(M)$ correspond to the family of linear maps $a$, and let $L_XA$ correspond to $a'$. {prf:ref}`thm-rules-for-lie-derivatives`(4) gives $a'(Y)=[X,a(Y)]-a([X,Y])$ for $Y\in\mathfrak{X}(M)$. For the identity maps this is $0$.
:::

% history

Ricci and Levi-Civita call a family of functions a covariant or a contravariant system if it
changes by one of two rules when the independent variables are changed. They add and multiply such
systems, and by composition they pass from two systems to a third, which is a contraction of their
product (pp. 130–133 of {cite}`RicciLeviCivita1900`). They note that the second derivatives of a
function do not form such a system, and they see in this the source of the difficulties of the
ordinary calculus with changes of variables (p. 132 of {cite}`RicciLeviCivita1900`). Spivak
compares this classical definition with the definition by multilinear maps on the tangent spaces
(Chapter 4, p. 123 of {cite}`Spivak1999`). Lee treats tensors of all types as multilinear
functions, as on this page (Appendix B of {cite}`Lee2018`).

Trautman describes the history of the Lie derivative. Hilbert used the expression for the Lie
derivative of a metric in his derivation of the field equations of gravitation, and Élie Cartan
defined the operator for differential forms about 1920. In 1931 Ślebodziński gave the formula for
tensor fields of all types, the product rule, and the rule for contractions. Van Dantzig
introduced the name soon afterwards, and he explained the operator by dragging along a vector
field (pp. 297–298 of {cite}`Trautman2009`). The papers of Ślebodziński and van Dantzig were not
available for this page. Kolář, Michor, and Slovák define the Lie derivative for sections of all
vector bundles that are functors on manifolds and local diffeomorphisms, and they prove the rules
of this page in this generality (6.14–6.20, pp. 57–60 of {cite}`KolarMichorSlovak1993`). For
covariant tensor fields Lee leaves to the reader the proofs of a criterion for smoothness and of
the rules for products and pullbacks (Propositions 12.19, 12.22, and 12.25, pp. 317–320 of
{cite}`Lee2013`). That the Lie derivative is determined by its rules is for such fields an
exercise in his book (Problem 12-12 of {cite}`Lee2013`).

Ricci and Levi-Civita ascribe to Killing, in a paper of 1892, the equations that an infinitesimal
motion without deformation satisfies, and they write them with covariant derivatives (p. 173 of
{cite}`RicciLeviCivita1900`). The computation of the Killing fields of Euclidean space on this
page is that of Petersen (p. 52 of {cite}`Petersen2016`).

Lee proves that the integral of a one-form along curves depends only on the ends of the curve if
and only if the one-form is exact (Theorem 11.42 of {cite}`Lee2013`). Kriegl and Michor state the
equation $\alpha^*\lambda=\alpha$ for the tautological one-form as its universal property (43.17,
p. 468 of {cite}`KrieglMichor1997`). The proof on this page that no other one-form has this
property was written for the page.

% formalisation-note

Mathlib proves that a map of sections that is linear over the functions is determined at every point by a linear map, and the same for two arguments, in the file `Tensoriality.lean` of the folder `Mathlib/Geometry/Manifold/VectorBundle`, by Patrick Massot, Michael Rothgang, and Heather Macbeth. In Tau Ceti, by the Tau Ceti contributors, covariant tensor fields are the sections of the bundle in
`TauCeti/Geometry/Manifold/VectorBundle/ContinuousMultilinearMap.lean`. For Killing fields there is the folder `TauCeti/Geometry/Manifold/Riemannian/Killing`. Curve integrals of one-forms are in `Path.lean` and `Monodromy.lean` in the folder `TauCeti/Geometry/Manifold/DifferentialForm/Integration`. The tautological one-form is in the file `Liouville.lean` of the folder `TauCeti/Geometry/Symplectic/Cotangent/Bundle`. The Lie derivative along a flow was found there only for differential forms and vector fields. A general notion of tensor fields of mixed type with their contractions, and the uniqueness of the Lie derivative, were not found in the two libraries. For fields of endomorphisms of a normed space the Lie derivative is in `TauCeti/Analysis/Calculus/EndomorphismLieDeriv.lean`.
