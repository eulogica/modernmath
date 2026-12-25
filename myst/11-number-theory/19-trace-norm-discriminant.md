(sec-trace-norm-discriminant-field-extension)=
# Trace, norm, and discriminant of a finite field extension

The trace and the norm of an element $x$ of a finite field extension $L/K$ are the trace and the
determinant of the $K$-linear map from $L$ to $L$ that takes $y$ to $xy$. They lie in the smaller
field $K$, and they turn questions about $L$ into questions about $K$: for example, an element of
the ring of integers of a number field is a unit of this ring if and only if its norm over
$\mathbb{Q}$ is $1$ or $-1$. If $L/K$ is separable, the trace and the norm of $x$ are the sum and
the product of the images of $x$ under the $K$-homomorphisms from $L$ into an algebraically closed
field that contains $K$. So the element $x=a+b\sqrt{2}$ of $\mathbb{Q}(\sqrt2)$, with
$a,b\in\mathbb{Q}$, has the trace $2a$ and the norm $a^2-2b^2$. The trace of the product of two
elements is a symmetric bilinear form on $L$. The determinant of its matrix for a basis of $L$
over $K$ is the discriminant of the basis, and it is not zero if and only if $L/K$ is separable.

This page contains

- the definition of the trace and the norm ({prf:ref}`def-field-trace-norm`), their computation from the minimal polynomial ({prf:ref}`thm-trace-norm-minimal-polynomial`) and from the homomorphisms into an algebraically closed field
  ({prf:ref}`thm-trace-norm-embeddings`), and their behaviour in towers of fields ({prf:ref}`thm-trace-norm-tower`);
- the trace and the norm of integral elements ({prf:ref}`prop-trace-norm-integral`);
- the trace form and the discriminant of a basis ({prf:ref}`def-trace-form-discriminant`), with the formula for the basis of the powers of one element ({prf:ref}`thm-discriminant-embeddings`);
- the theorem that the trace form is nondegenerate if and only if the extension is separable ({prf:ref}`thm-trace-form-separable`);
- the dual basis for the trace form ({prf:ref}`prop-trace-dual-basis`) and a bound for the integral closure of a ring in $L$ ({prf:ref}`prop-discriminant-integral-closure`);
- examples ({prf:ref}`ex-trace-norm-discriminant`).

**Conventions.** On this page $L/K$ is a finite extension of fields and $n=[L:K]$. Rings are commutative with an identity element. A *$K$-homomorphism* is a homomorphism of fields that is the identity on $K$, and
$K^\times$ is the multiplicative group of $K$. Integral elements and integrally closed domains are those of {prf:ref}`def-integral-element`.

:::{prf:definition} Trace and norm
:label: def-field-trace-norm

For $x\in L$ let $\mu_x\colon L\to L$ be the $K$-linear map with $\mu_x(y)=xy$, and let $\chi_{L/K,x}\in K[t]$ be its characteristic polynomial. The *trace* and the *norm* of $x$ are the elements
$$
\operatorname{Tr}_{L/K}(x)=\operatorname{tr}\mu_x\qquad\text{and}\qquad\operatorname{N}_{L/K}(x)=\det\mu_x
$$
of $K$.
:::

:::{prf:proposition} Rules for the trace and the norm
:label: prop-trace-norm-rules

1. The trace is a $K$-linear map from $L$ to $K$, and $\operatorname{N}_{L/K}(xy)=\operatorname{N}_{L/K}(x)\operatorname{N}_{L/K}(y)$ for all $x,y\in L$.
1. For $a\in K$ and $x\in L$ we have $\operatorname{Tr}_{L/K}(a)=na$, $\operatorname{N}_{L/K}(a)=a^n$, and $\operatorname{N}_{L/K}(ax)=a^n\operatorname{N}_{L/K}(x)$.
1. We have $\operatorname{N}_{L/K}(x)=0$ if and only if $x=0$. So $\operatorname{N}_{L/K}$ gives a homomorphism of groups $L^\times\to K^\times$.
1. If $\varphi\colon L\to L'$ is a $K$-isomorphism of extensions of $K$, then $\operatorname{Tr}_{L'/K}(\varphi(x))=\operatorname{Tr}_{L/K}(x)$ and $\operatorname{N}_{L'/K}(\varphi(x))=\operatorname{N}_{L/K}(x)$ for all $x\in L$.

:::

:::{prf:proof}
(1) We have $\mu_{x+y}=\mu_x+\mu_y$, $\mu_{ax}=a\mu_x$ for $a\in K$, and $\mu_{xy}=\mu_x\mu_y$. The trace of matrices is linear, and determinants are multiplicative by {prf:ref}`prop-determinant-endomorphism`(1).

(2) The map $\mu_a$ is $a$ times the identity map of a space of dimension $n$. This gives the first two formulas, and the third follows from (1).

(3) If $x\neq0$, then $\operatorname{N}_{L/K}(x)\operatorname{N}_{L/K}(x^{-1})=\operatorname{N}_{L/K}(1)=1$. And $\operatorname{N}_{L/K}(0)=0^n=0$, because $n\geq1$.

(4) We have $\mu_{\varphi(x)}=\varphi\mu_x\varphi^{-1}$. So the matrix of $\mu_{\varphi(x)}$ with respect to the image of a basis of $L$ under $\varphi$ is the matrix of $\mu_x$ with respect to this basis.
:::

:::{prf:theorem} Trace and norm from the minimal polynomial
:label: thm-trace-norm-minimal-polynomial

Let $x\in L$ have the minimal polynomial $g=t^m+c_1t^{m-1}+\dots+c_m$ over $K$, and let $d=[L:K(x)]$. Then $n=md$ and
$$
\chi_{L/K,x}=g^d,\qquad\operatorname{Tr}_{L/K}(x)=-d\,c_1,\qquad\operatorname{N}_{L/K}(x)=(-1)^nc_m^{\,d}.
$$
If $g=(t-x_1)\cdots(t-x_m)$ over an extension field of $K$, then $\operatorname{Tr}_{L/K}(x)=d(x_1+\dots+x_m)$ and $\operatorname{N}_{L/K}(x)=(x_1\cdots x_m)^d$.
:::

:::{prf:proof}
The equation $n=md$ is {prf:ref}`thm-tower-law` together with {prf:ref}`thm-simple-algebraic-extension`(1). Let $\chi$ be the characteristic polynomial of the $K$-linear map $y\mapsto xy$ from $K(x)$ to $K(x)$. It is monic of degree $m$. By
{prf:ref}`thm-cayley-hamilton` the map $y\mapsto\chi(x)y$ is zero, and for $y=1$ this gives $\chi(x)=0$. So $g$ divides $\chi$ by {prf:ref}`prop-minimal-polynomial`(1). Both polynomials are monic of degree $m$, and hence $\chi=g$.

Let $b_1,\dots,b_d$ be a basis of $L$ over $K(x)$. Then $L$ is the direct sum of the $K$-subspaces $K(x)b_j$. Each of them is mapped into itself by $\mu_x$, and the isomorphism $y\mapsto yb_j$ from $K(x)$ onto $K(x)b_j$ commutes with the multiplication by $x$. So
$\mu_x$ has a matrix with $d$ equal blocks along the diagonal and with the characteristic polynomial $\chi^d=g^d$, by {prf:ref}`prop-characteristic-polynomial`(3).

By {prf:ref}`prop-characteristic-polynomial`(1) the polynomial $\chi_{L/K,x}$ has the coefficient $-\operatorname{Tr}_{L/K}(x)$ at $t^{n-1}$ and the constant term $(-1)^n\operatorname{N}_{L/K}(x)$. In $g^d$ these coefficients are $dc_1$ and $c_m^{\,d}$. For the last
statement we use $c_1=-(x_1+\dots+x_m)$ and $c_m=(-1)^mx_1\cdots x_m$.
:::

:::{prf:theorem} Transitivity of the trace and the norm
:label: thm-trace-norm-tower

Let $M/L$ be a finite extension. Then
$$
\operatorname{Tr}_{M/K}(x)=\operatorname{Tr}_{L/K}(\operatorname{Tr}_{M/L}(x))\qquad\text{and}\qquad\operatorname{N}_{M/K}(x)=\operatorname{N}_{L/K}(\operatorname{N}_{M/L}(x))
$$
for all $x\in M$.
:::

:::{prf:proof}
Let $v_1,\dots,v_m$ be a basis of $M$ over $L$, let $w_1,\dots,w_n$ be a basis of $L$ over $K$, and let $f\colon M\to M$ be an $L$-linear map with the matrix $A=(a_{ij})\in M_m(L)$ with respect to $v_1,\dots,v_m$. For $a\in L$ let $[a]\in M_n(K)$ be the matrix of the map
$y\mapsto ay$ from $L$ to $L$ with respect to $w_1,\dots,w_n$. By {prf:ref}`thm-tower-law` the products $w_kv_j$, ordered by $j$ first and then by $k$, form a basis of $M$ over $K$. Since $f(w_kv_j)=\sum_i(a_{ij}w_k)v_i$, the matrix $[A]\in M_{mn}(K)$ of $f$ with respect to this basis
consists of the $m^2$ blocks $[a_{ij}]$. We show that
$$
\operatorname{tr}[A]=\operatorname{Tr}_{L/K}(\operatorname{tr}A)\qquad\text{and}\qquad\det[A]=\operatorname{N}_{L/K}(\det A).
$$
For $f(y)=xy$ these are the two formulas of the theorem.

The first formula holds because $\operatorname{tr}[A]=\sum_i\operatorname{tr}[a_{ii}]=\sum_i\operatorname{Tr}_{L/K}(a_{ii})$. For the second one we observe that $[AB]=[A][B]$, since both sides belong to the composition of two maps. If $A$ is upper triangular, then $[A]$ is a block matrix that is zero below its diagonal blocks, and {prf:ref}`prop-determinant-rules` gives
$$
\det[A]=\prod_i\det[a_{ii}]=\prod_i\operatorname{N}_{L/K}(a_{ii})=\operatorname{N}_{L/K}(\det A).
$$
In particular $\det[A]=1=\operatorname{N}_{L/K}(\det A)$ if $A$ is an upper triangular matrix with diagonal entries $1$, and in the same way this holds for lower triangular matrices with diagonal entries $1$.

It remains to write an arbitrary matrix $A$ as a product of matrices of these two kinds. We add multiples of rows of $A$ to other rows. If the first column of $A$ is not zero, we can first make $a_{11}\neq0$ and then make all other entries of the first column zero. We go on with the
matrix that remains when the first row and the first column are deleted, and we arrive at an upper triangular matrix $T$. Each step is a multiplication from the left by a triangular matrix with diagonal entries $1$ and one other entry that is not zero, and the inverse of such a matrix has the same form.
So $A=E_1\cdots E_rT$, where the $E_i$ are triangular with diagonal entries $1$. As both sides of the second formula are multiplicative in $A$, by {prf:ref}`thm-determinant-product` and {prf:ref}`prop-trace-norm-rules`(1), the formula holds for $A$.
:::

:::{prf:theorem} Trace and norm from the homomorphisms into an algebraically closed field
:label: thm-trace-norm-embeddings

Let $\Omega$ be an algebraically closed extension field of $K$, let $\sigma_1,\dots,\sigma_s$ be the different $K$-homomorphisms from $L$ into $\Omega$, and let $q=n/s$.

1. The number $q$ is an integer, and for all $x\in L$
   $$
   \chi_{L/K,x}=\prod_{i=1}^s(t-\sigma_i(x))^q,\quad\operatorname{Tr}_{L/K}(x)=q\sum_{i=1}^s\sigma_i(x),\quad\operatorname{N}_{L/K}(x)=\prod_{i=1}^s\sigma_i(x)^q.
   $$
1. If $L/K$ is separable, then $s=n$ and $q=1$. So the trace of $x$ is the sum and the norm of $x$ is the product of its $n$ images in $\Omega$.
1. If $L/K$ is not separable, then $\operatorname{Tr}_{L/K}(x)=0$ for all $x\in L$.
1. If $L/K$ is a Galois extension with the Galois group $G$, then $\operatorname{Tr}_{L/K}(x)=\sum_{\sigma\in G}\sigma(x)$ and $\operatorname{N}_{L/K}(x)=\prod_{\sigma\in G}\sigma(x)$.

:::

:::{prf:proof}
(1) By definition $s=[L:K]_s$, so $q$ is an integer by {prf:ref}`thm-separable-degree`(3). Let $x\in L$ have the minimal polynomial $g$ of degree $m$ over $K$, let $d=[L:K(x)]$, and let $x_1,\dots,x_r$ be the different roots of $g$ in $\Omega$. All of them have the same multiplicity
$e=m/r$ in $g$, which is $1$ if $g$ is separable and is given by {prf:ref}`prop-separable-polynomials`(3) otherwise. So {prf:ref}`thm-trace-norm-minimal-polynomial` gives $\chi_{L/K,x}=g^d=\prod_j(t-x_j)^{ed}$. By
{prf:ref}`prop-simple-extension-homomorphisms` there are exactly $r$ $K$-homomorphisms from $K(x)$ into $\Omega$, and they take $x$ to $x_1,\dots,x_r$. Each of them extends to exactly $s'=[L:K(x)]_s$ homomorphisms from $L$ into $\Omega$, by {prf:ref}`lem-homomorphism-count`. Hence $s=rs'$ and
$$
\prod_{i=1}^s(t-\sigma_i(x))^q=\prod_{j=1}^r(t-x_j)^{s'q}.
$$
Since $s'q=s'n/s=n/r=md/r=ed$, this is $\chi_{L/K,x}$. The formulas for the trace and the norm follow by {prf:ref}`cor-trace-determinant-eigenvalues`, applied to a matrix of $\mu_x$ as a matrix with entries in $\Omega$. Its characteristic polynomial is still $\chi_{L/K,x}$, by {prf:ref}`prop-characteristic-polynomial`(2).

(2) This is {prf:ref}`thm-separable-degree`(3) and (1).

(3) By {prf:ref}`thm-separable-degree`(3) the field $K$ has a characteristic $p>0$ and $q$ is a power of $p$ with $q>1$. So $q=0$ in $\Omega$, and the claim follows from (1).

(4) The extension $L/K$ is finite, so it is algebraic ({prf:ref}`thm-finite-extensions`(1)). Let $\Omega$ be an algebraic closure of $L$, which exists by {prf:ref}`thm-algebraic-closure-existence`. By {prf:ref}`thm-normal-extensions`(2) every $K$-homomorphism $\sigma\colon L\to\Omega$ satisfies
$\sigma(L)=L$. So the $\sigma_i$ are the elements of $G$, and (4) follows from (2).
:::

:::{prf:proposition} Trace and norm of integral elements
:label: prop-trace-norm-integral

Let $A$ be an integrally closed domain with field of fractions $K$, let $B$ be the integral closure of $A$ in $L$, and let $x\in B$.

1. The polynomial $\chi_{L/K,x}$ has coefficients in $A$. In particular $\operatorname{Tr}_{L/K}(x)\in A$ and $\operatorname{N}_{L/K}(x)\in A$.
1. There is $y\in B$ with $\operatorname{N}_{L/K}(x)=xy$.
1. The element $x$ is a unit of $B$ if and only if $\operatorname{N}_{L/K}(x)$ is a unit of $A$.

:::

:::{prf:proof}
(1) The minimal polynomial $g=t^m+c_1t^{m-1}+\dots+c_m$ of $x$ over $K$ has coefficients in $A$, by {prf:ref}`prop-integral-minimal-polynomial`(1). So this holds for $\chi_{L/K,x}=g^d$ too ({prf:ref}`thm-trace-norm-minimal-polynomial`), and up to the sign the
trace and the norm are coefficients of this polynomial ({prf:ref}`prop-characteristic-polynomial`(1)).

(2) From $g(x)=0$ we get $c_m=-x(x^{m-1}+c_1x^{m-2}+\dots+c_{m-1})$, and the second factor is in $B$, since $B$ is a ring by {prf:ref}`cor-integral-closure-is-a-ring`(2). So $x$ divides $c_m$ in $B$, and it divides $\operatorname{N}_{L/K}(x)=\pm c_m^{\,d}$, where $d\geq1$.

(3) If $xy=1$ with $y\in B$, then $\operatorname{N}_{L/K}(x)\operatorname{N}_{L/K}(y)=1$, and both factors are in $A$ by (1). Conversely, if $\operatorname{N}_{L/K}(x)$ is a unit of $A$, then $x$ is a unit of $B$ by (2).
:::

:::{prf:definition} Trace form and discriminant
:label: def-trace-form-discriminant

The *trace form* of $L/K$ is the symmetric bilinear form $(x,y)\mapsto\operatorname{Tr}_{L/K}(xy)$ on the $K$-vector space $L$. The *discriminant* of a family $x_1,\dots,x_n$ of $n=[L:K]$ elements of $L$ is
$$
\operatorname{disc}_{L/K}(x_1,\dots,x_n)=\det\bigl(\operatorname{Tr}_{L/K}(x_ix_j)\bigr)_{1\leq i,j\leq n}\in K.
$$
:::

:::{prf:proposition} Rules for discriminants
:label: prop-discriminant-rules

Let $x_1,\dots,x_n\in L$, where $n=[L:K]$.

1. If $y_j=\sum_{i=1}^na_{ij}x_i$ with a matrix $P=(a_{ij})\in M_n(K)$, then
   $$
   \operatorname{disc}_{L/K}(y_1,\dots,y_n)=\det(P)^2\operatorname{disc}_{L/K}(x_1,\dots,x_n).
   $$
   In particular the discriminant does not depend on the order of the $x_i$.
1. If $x_1,\dots,x_n$ are linearly dependent over $K$, then $\operatorname{disc}_{L/K}(x_1,\dots,x_n)=0$.
1. If $\varphi\colon L\to L'$ is a $K$-isomorphism, then $\operatorname{disc}_{L'/K}(\varphi(x_1),\dots,\varphi(x_n))=\operatorname{disc}_{L/K}(x_1,\dots,x_n)$.
1. If $K$ is the field of fractions of an integrally closed domain $A$ and the $x_i$ are integral over $A$, then $\operatorname{disc}_{L/K}(x_1,\dots,x_n)\in A$.

:::

:::{prf:proof}
(1) Let $G$ be the matrix with the entries $\operatorname{Tr}_{L/K}(x_ix_j)$. Since the trace form is bilinear, the matrix with the entries $\operatorname{Tr}_{L/K}(y_iy_j)$ is $P^{\mathsf T}GP$, and its determinant is $\det(P)^2\det(G)$. For a permutation $P$ is a permutation matrix, and $\det(P)^2=1$.

(2) If $\sum_ia_ix_i=0$ with $a_i\in K$, not all of them zero, then $\sum_ia_i\operatorname{Tr}_{L/K}(x_ix_j)=0$ for all $j$. So the rows of $G$ are linearly dependent, and $\det G=0$.

(3) This follows from {prf:ref}`prop-trace-norm-rules`(4), because $\varphi(x_i)\varphi(x_j)=\varphi(x_ix_j)$.

(4) The products $x_ix_j$ are integral over $A$, so their traces are in $A$ by {prf:ref}`prop-trace-norm-integral`(1).
:::

:::{prf:theorem} Discriminants in separable extensions
:label: thm-discriminant-embeddings

Let $L/K$ be separable, and let $\sigma_1,\dots,\sigma_n$ be the $K$-homomorphisms from $L$ into an algebraically closed extension field $\Omega$ of $K$.

1. For $x_1,\dots,x_n\in L$ we have $\operatorname{disc}_{L/K}(x_1,\dots,x_n)=\bigl(\det(\sigma_i(x_j))_{1\leq i,j\leq n}\bigr)^2$.
1. Let $L=K(\theta)$, let $f$ be the minimal polynomial of $\theta$ over $K$, and let $\theta_i=\sigma_i(\theta)$. Then $\theta_1,\dots,\theta_n$ are the $n$ different roots of $f$ in $\Omega$, and
   $$
   \operatorname{disc}_{L/K}(1,\theta,\dots,\theta^{n-1})=\prod_{i<j}(\theta_i-\theta_j)^2=(-1)^{n(n-1)/2}\operatorname{N}_{L/K}(f'(\theta))\neq0.
   $$

:::

:::{prf:proof}
(1) Let $S=(\sigma_i(x_j))$. By {prf:ref}`thm-trace-norm-embeddings`(2) the entry of $S^{\mathsf T}S$ in the place $(i,j)$ is
$$
\sum_k\sigma_k(x_i)\sigma_k(x_j)=\sum_k\sigma_k(x_ix_j)=\operatorname{Tr}_{L/K}(x_ix_j).
$$
So the discriminant is $\det(S^{\mathsf T}S)=\det(S)^2$.

(2) By {prf:ref}`prop-simple-extension-homomorphisms` the map $\sigma\mapsto\sigma(\theta)$ is a bijection from the set of the $n$ homomorphisms $\sigma_i$ onto the set of the roots of $f$ in $\Omega$. For $x_j=\theta^{j-1}$ the matrix $S$ has the entries $\theta_i^{j-1}$, and its determinant is
$\prod_{i<j}(\theta_j-\theta_i)$ by {prf:ref}`prop-vandermonde-determinant`. This gives the first equation. From $f=\prod_j(t-\theta_j)$ we get $f'(\theta_i)=\prod_{j\neq i}(\theta_i-\theta_j)$. Hence
$$
\operatorname{N}_{L/K}(f'(\theta))=\prod_i\sigma_i(f'(\theta))=\prod_if'(\theta_i)=\prod_{i\neq j}(\theta_i-\theta_j)=\prod_{i<j}\bigl(-(\theta_i-\theta_j)^2\bigr),
$$
and there are $n(n-1)/2$ pairs $i<j$. The product is not zero, because the $\theta_i$ are different.
:::

:::{prf:theorem} Separability and the trace form
:label: thm-trace-form-separable

The following are equivalent.

1. The extension $L/K$ is separable.
1. There is $z\in L$ with $\operatorname{Tr}_{L/K}(z)\neq0$.
1. The map $\operatorname{Tr}_{L/K}\colon L\to K$ is surjective.
1. The trace form of $L/K$ is nondegenerate.
1. We have $\operatorname{disc}_{L/K}(x_1,\dots,x_n)\neq0$ for every basis $x_1,\dots,x_n$ of $L$ over $K$.
1. We have $\operatorname{disc}_{L/K}(x_1,\dots,x_n)\neq0$ for some elements $x_1,\dots,x_n$ of $L$.

:::

:::{prf:proof}
(1)$\Rightarrow$(6): By {prf:ref}`thm-primitive-element` we have $L=K(\theta)$ for some $\theta$. The discriminant of $1,\theta,\dots,\theta^{n-1}$ is not zero by {prf:ref}`thm-discriminant-embeddings`(2).

(6)$\Rightarrow$(4): The elements $x_1,\dots,x_n$ are linearly independent by {prf:ref}`prop-discriminant-rules`(2), so they form a basis of $L$. The determinant of the matrix of the trace form with respect to this basis is not zero, and {prf:ref}`thm-nondegenerate-bilinear-forms`
applies.

(4)$\Rightarrow$(5): This is {prf:ref}`thm-nondegenerate-bilinear-forms` again, and (5)$\Rightarrow$(6) is clear.

(4)$\Rightarrow$(2): As $1\neq0$, there is $z\in L$ with $\operatorname{Tr}_{L/K}(1\cdot z)\neq0$.

(2)$\Rightarrow$(1): If $L/K$ is not separable, then the trace is zero by {prf:ref}`thm-trace-norm-embeddings`(3).

(2)$\Leftrightarrow$(3): The trace is a $K$-linear map into $K$ ({prf:ref}`prop-trace-norm-rules`(1)), and its image is $0$ or $K$.
:::

:::{prf:proposition} Dual bases for the trace form
:label: prop-trace-dual-basis

Let $L=K(\theta)$ be separable over $K$, let $f$ be the minimal polynomial of $\theta$ over $K$, and let
$$
f=(t-\theta)(b_0+b_1t+\dots+b_{n-1}t^{n-1})
$$
with $b_0,\dots,b_{n-1}\in L$. Then for $0\leq i,j\leq n-1$
$$
\operatorname{Tr}_{L/K}\Bigl(\theta^i\,\frac{b_j}{f'(\theta)}\Bigr)=\begin{cases}1&\text{if }i=j,\\0&\text{if }i\neq j.\end{cases}
$$
So $b_0/f'(\theta),\dots,b_{n-1}/f'(\theta)$ is the dual basis of $1,\theta,\dots,\theta^{n-1}$ for the trace form. In particular $\operatorname{Tr}_{L/K}(\theta^i/f'(\theta))$ is $0$ for $0\leq i\leq n-2$ and $1$ for $i=n-1$.
:::

:::{prf:proof}
Let $\theta_1,\dots,\theta_n$ be the images of $\theta$ under the $K$-homomorphisms $\sigma_1,\dots,\sigma_n$ from $L$ into an algebraically closed extension field $\Omega$ of $K$. They are different, and $f'(\theta_k)\neq0$ for all $k$ ({prf:ref}`thm-discriminant-embeddings`(2)). Let $0\leq i\leq n-1$. The
polynomial
$$
h=\sum_{k=1}^n\frac{f}{t-\theta_k}\cdot\frac{\theta_k^{\,i}}{f'(\theta_k)}-t^i
$$
in $\Omega[t]$ has degree at most $n-1$. The polynomial $f/(t-\theta_k)$ has the value $f'(\theta_k)$ at $\theta_k$ and the value $0$ at the other roots of $f$. So $h$ has the $n$ roots $\theta_1,\dots,\theta_n$, and $h=0$. The coefficient of $f/(t-\theta_k)$ at $t^j$ is $\sigma_k(b_j)$.
So the coefficient of $h$ at $t^j$ is
$$
\sum_{k=1}^n\sigma_k\Bigl(\frac{b_j\theta^i}{f'(\theta)}\Bigr)-\delta_{ij}=\operatorname{Tr}_{L/K}\Bigl(\frac{b_j\theta^i}{f'(\theta)}\Bigr)-\delta_{ij},
$$
where $\delta_{ij}$ is $1$ for $i=j$ and $0$ otherwise, by {prf:ref}`thm-trace-norm-embeddings`(2). This proves the formula. The trace form is nondegenerate by {prf:ref}`thm-trace-form-separable`, so the dual basis is determined by this property ({prf:ref}`thm-nondegenerate-bilinear-forms`). The last statement is the case $j=n-1$, since $b_{n-1}=1$.
:::

:::{prf:proposition} Discriminants and integral closure
:label: prop-discriminant-integral-closure

Let $L/K$ be separable, let $A$ be an integrally closed domain with field of fractions $K$, and let $B$ be the integral closure of $A$ in $L$.

1. Let $x_1,\dots,x_n\in B$ be a basis of $L$ over $K$, and let $D=\operatorname{disc}_{L/K}(x_1,\dots,x_n)$. Then $D$ is a nonzero element of $A$, and
   $$
   DB\subseteq Ax_1+\dots+Ax_n\subseteq B.
   $$
   In particular $x_1,\dots,x_n$ is a basis of the $A$-module $B$ if $D$ is a unit of $A$.
1. If $L=K(\theta)$ with $\theta\in B$, and $f$ is the minimal polynomial of $\theta$ over $K$, then $f'(\theta)B\subseteq A[\theta]$.

:::

:::{prf:proof}
(1) We have $D\in A$ by {prf:ref}`prop-discriminant-rules`(4) and $D\neq0$ by {prf:ref}`thm-trace-form-separable`. Let $b\in B$, and write $b=a_1x_1+\dots+a_nx_n$ with $a_j\in K$. Then
$$
\sum_{j=1}^n\operatorname{Tr}_{L/K}(x_ix_j)a_j=\operatorname{Tr}_{L/K}(x_ib)\qquad(1\leq i\leq n).
$$
This is a system of linear equations for $a_1,\dots,a_n$ with coefficients and right-hand sides in $A$ ({prf:ref}`prop-trace-norm-integral`(1)) and with the determinant $D$. By {prf:ref}`thm-cramers-rule`(1) we have $Da_j\in A$ for all $j$.

(2) By {prf:ref}`prop-integral-minimal-polynomial`(1) the polynomial $f$ has coefficients in $A$. The division of $f$ by $t-\theta$ shows that the $b_j$ in {prf:ref}`prop-trace-dual-basis` are in $A[\theta]$. Let $b\in B$. As $b_0/f'(\theta),\dots,b_{n-1}/f'(\theta)$ is the dual basis of
$1,\theta,\dots,\theta^{n-1}$, we have $b=\sum_j\operatorname{Tr}_{L/K}(b\theta^j)b_j/f'(\theta)$ ({prf:ref}`thm-nondegenerate-bilinear-forms`). Hence $f'(\theta)b=\sum_j\operatorname{Tr}_{L/K}(b\theta^j)b_j$ is in $A[\theta]$, because the traces are in $A$ by
{prf:ref}`prop-trace-norm-integral`(1).
:::

:::{prf:example} Quadratic extensions, trinomials, and an inseparable extension
:label: ex-trace-norm-discriminant

(1) Let $K$ have a characteristic other than $2$, and let $L=K(\sqrt d)$, where $d\in K$ is not a square in $K$. For $a,b\in K$ with $b\neq0$ the element $a+b\sqrt d$ has the minimal polynomial $t^2-2at+a^2-db^2$. So
$$
\operatorname{Tr}_{L/K}(a+b\sqrt d)=2a,\qquad\operatorname{N}_{L/K}(a+b\sqrt d)=a^2-db^2,\qquad\operatorname{disc}_{L/K}(1,\sqrt d)=4d,
$$
and the first two formulas hold for $b=0$ too. For the third we use the matrix of the trace form with the entries $2,0,0,2d$.

(2) Let $n\geq2$, let $f=t^n+at+b\in K[t]$ be irreducible and separable, and let $L=K(\theta)$ with $f(\theta)=0$. Then
$$
\operatorname{disc}_{L/K}(1,\theta,\dots,\theta^{n-1})=(-1)^{n(n-1)/2}\bigl(n^nb^{n-1}+(-1)^{n-1}(n-1)^{n-1}a^n\bigr).
$$
For $n=2$ this is $a^2-4b$, and for $n=3$ it is $-4a^3-27b^2$. To prove the formula, let $\gamma=f'(\theta)=n\theta^{n-1}+a$. Since $\theta^n=-a\theta-b$, we have $\theta\gamma=-(n-1)a\theta-nb$. The constant term of $f$ is $b\neq0$, and $\operatorname{N}_{L/K}(\theta)=(-1)^nb$. For $c\in K$ we have
$\operatorname{N}_{L/K}(c-\theta)=f(c)$, because the characteristic polynomial of $\theta$ is $f$. If $u=(n-1)a$ is not zero in $K$, then $-u\theta-nb=u(c-\theta)$ with $c=-nb/u$, and
$$
\operatorname{N}_{L/K}(\theta\gamma)=u^nf(c)=(-1)^nn^nb^n-nab\,u^{n-1}+b\,u^n=(-1)^nn^nb^n-(n-1)^{n-1}a^nb.
$$
Here we used $b\,u^n=(n-1)ab\,u^{n-1}$. If $u=0$, then $\operatorname{N}_{L/K}(\theta\gamma)=(-nb)^n$, and the last expression has the same value. After the division by $\operatorname{N}_{L/K}(\theta)=(-1)^nb$ the formula follows from {prf:ref}`thm-discriminant-embeddings`(2).

(3) Let $K$ be a field of characteristic $p>0$ with an element $c$ that is not a $p$th power in $K$, and let $L=K(\theta)$ with $\theta^p=c$. Every element $x=\sum_ia_i\theta^i$ of $L$, with $a_i\in K$, satisfies $x^p=\sum_ia_i^pc^i\in K$. So $L/K$ is purely inseparable, and its degree is a power of $p$ ({prf:ref}`thm-purely-inseparable`). The degree
is at most $p$, and it is not $1$, because $c$ is not a $p$th power in $K$. So it is $p$. The trace is zero, all discriminants are $0$, and $\operatorname{N}_{L/K}(x)=x^p$ for all $x\in L$ by
{prf:ref}`thm-trace-norm-embeddings`(1), since the inclusion is the only $K$-homomorphism from $L$ into an algebraically closed extension field of $L$.
:::

% history

The *Geometrie der Zahlen* of Minkowski, which appeared in 1896, treats these notions for the
field that is generated by an algebraic integer $\theta$ of degree $n$. Minkowski calls the square
of the determinant of the conjugates of $n$ elements their discriminant. He shows that it is, up
to its sign, the product of the norm of $f'(\theta)$, where $f$ is the minimal polynomial of
$\theta$, and the square of the determinant of the coefficients of the $n$ elements as linear
combinations of $1,\theta,\dots,\theta^{n-1}$, and that the norm of an element is the determinant
of the matrix by which it multiplies a basis (Section 41, pp. 125–126 of {cite}`Minkowski1896`).
For the elements of the theory he refers to the eleventh supplement of Dedekind to Dirichlet's
lectures on number theory and to a memoir of Kronecker (Section 41, p. 123 of
{cite}`Minkowski1896`).

The definition of the trace and the norm by a linear map is that of the book of Neukirch (Chapter
I, Definition 2.5, p. 8 of {cite}`Neukirch1999`). Marcus defines them for number fields by the
embeddings into the complex numbers (Chapter 2, pp. 15–17 of {cite}`Marcus2018`). Lang defines
them for every finite extension by the homomorphisms into an algebraic closure and the inseparable
degree (Chapter VI, Section 5, p. 284 of {cite}`Lang2002`), and shows that this gives the
determinant and the trace of the multiplication (Chapter VI, Proposition 5.6, p. 288 of
{cite}`Lang2002`). The proof of the formula for the dual basis is that of Lang (Chapter VI,
Proposition 5.5, p. 287 of {cite}`Lang2002`), and the proof of the formula for the discriminant of
the powers of $\theta$ is that of Neukirch (Chapter I, Section 2, p. 11 of {cite}`Neukirch1999`).
In his book on algebraic number theory Lang uses the discriminant of the polynomial $X^5+aX+b$,
which is a special case of {prf:ref}`ex-trace-norm-discriminant`(2), to find the ring of integers
of a field of degree $5$ (Chapter V, Section 4, p. 121 of {cite}`Lang1994`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the trace, the norm, and the trace form are defined in the files `Mathlib/RingTheory/Trace/Defs.lean` and `Mathlib/RingTheory/Norm/Defs.lean` (by Anne Baanen), for every algebra $S$ over a commutative ring $R$. If $S$ has no finite basis over $R$, then the
trace is $0$ and the norm is $1$. The dual basis and the formulas that use the minimal polynomial or the homomorphisms into an algebraically closed field are in `Mathlib/RingTheory/Trace/Basic.lean` and `Mathlib/RingTheory/Norm/Basic.lean` (by Anne Baanen) and in
`Mathlib/RingTheory/Norm/Transitivity.lean` (by Junyan Xu). The last file proves the transitivity of the norm for free algebras over commutative rings, by a theorem on determinants of block matrices with commuting blocks. The discriminant of a family is defined in `Mathlib/RingTheory/Discriminant.lean` (by
Riccardo Brasca). That the characteristic polynomial of the multiplication by $x$ is a power of the minimal polynomial of $x$ is in Tau Ceti (by the Tau Ceti contributors), in the file `TauCeti/LinearAlgebra/End/MulGenerator.lean`.
