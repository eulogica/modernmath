(sec-projective-tensor-norm)=
# The projective tensor norm

The projective norm on the algebraic tensor product of normed spaces is the norm for which bounded multilinear maps correspond to bounded
linear maps on the tensor product, with equal norms. It is also the largest norm for which the norm of $x\otimes y$ is at most
$\|x\|\,\|y\|$. This page treats its definition as an infimum, its description by multilinear forms, the universal property, the dual
space, tensor products of operators, and the completion, whose elements are sums of absolutely convergent series of elementary tensors.
For the norms on tensor products of C*-algebras, which are different, see {prf:ref}`def-tensor-norms`.

This page contains the following statements.

* {prf:ref}`def-projective-tensor-norm`: the projective norm.
* {prf:ref}`thm-projective-norm`: it is a norm; elementary tensors, multilinear forms, and maximality.
* {prf:ref}`thm-projective-universal-property`: the universal property.
* {prf:ref}`cor-projective-tensor-dual`: the dual space.
* {prf:ref}`prop-projective-tensor-operators`: tensor products of operators.
* {prf:ref}`def-projective-tensor-product`: the completed projective tensor product.
* {prf:ref}`cor-projective-tensor-product-universal`: its universal property.
* {prf:ref}`thm-projective-tensor-series`: representation of its elements by series.
* {prf:ref}`thm-projective-tensor-l1`: tensor products with $\ell^1$-sums.

Throughout, $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, $n\geq1$, and all spaces are normed spaces over $\mathbb{F}$. The algebraic
tensor product of vector spaces $E_1,\dots,E_n$ is denoted by $E_1\otimes\dots\otimes E_n$. For $n=1$ it is $E_1$, for $n=2$ it is the
tensor product of {prf:ref}`def-tensor-product-of-modules`, and for larger $n$ it is formed by iterating this construction. It is spanned by the *elementary tensors*
$x_1\otimes\dots\otimes x_n$. For every multilinear map $f\colon E_1\times\dots\times E_n\to F$ there is a unique linear map
$\widetilde f\colon E_1\otimes\dots\otimes E_n\to F$ with $\widetilde f(x_1\otimes\dots\otimes x_n)=f(x_1,\dots,x_n)$
({prf:ref}`prop-tensor-product-isomorphisms`(2)). The space
$L(E_1,\dots,E_n;F)$ of bounded multilinear maps and its norm are those of {prf:ref}`def-bounded-multilinear-map`.

:::{prf:definition} Projective norm
:label: def-projective-tensor-norm

Let $E_1,\dots,E_n$ be normed spaces. The *projective norm* of $u\in E_1\otimes\dots\otimes E_n$ is

$$
\pi(u)=\inf\Bigl\{\sum_{j=1}^m\|x_{1j}\|\cdots\|x_{nj}\|:m\geq0,\ u=\sum_{j=1}^mx_{1j}\otimes\dots\otimes x_{nj}\Bigr\},
$$

where $x_{ij}\in E_i$ for all $i$ and $j$. The space $E_1\otimes\dots\otimes E_n$ with $\pi$ is denoted by
$E_1\otimes_\pi\dots\otimes_\pi E_n$.
:::

That $\pi$ is a norm is part of {prf:ref}`thm-projective-norm`.

:::{prf:theorem} Properties of the projective norm
:label: thm-projective-norm

Let $E_1,\dots,E_n$ be normed spaces.

1. $\pi$ is a norm on $E_1\otimes\dots\otimes E_n$.
1. $\pi(x_1\otimes\dots\otimes x_n)=\|x_1\|\cdots\|x_n\|$ for all $x_i\in E_i$.
1. $\pi(u)=\max\{|\widetilde f(u)|:f\in L(E_1,\dots,E_n;\mathbb{F}),\ \|f\|\leq1\}$ for all $u\in E_1\otimes\dots\otimes E_n$.
1. If $\alpha$ is a seminorm on $E_1\otimes\dots\otimes E_n$ with $\alpha(x_1\otimes\dots\otimes x_n)\leq\|x_1\|\cdots\|x_n\|$ for all
   $x_i\in E_i$, then $\alpha\leq\pi$.
:::

:::{prf:proof}
Representations of $u$ and $v$ together give a representation of $u+v$, so $\pi(u+v)\leq\pi(u)+\pi(v)$. If $\lambda\neq0$, the
representations of $\lambda u$ arise from those of $u$ by multiplying the vectors $x_{1j}$ by $\lambda$, so
$\pi(\lambda u)=|\lambda|\pi(u)$. So $\pi$ is a seminorm. If $u=\sum_jx_{1j}\otimes\dots\otimes x_{nj}$ and $f\in L(E_1,\dots,E_n;F)$,
then $\|\widetilde f(u)\|\leq\sum_j\|f(x_{1j},\dots,x_{nj})\|\leq\|f\|\sum_j\|x_{1j}\|\cdots\|x_{nj}\|$. Hence

$$
\|\widetilde f(u)\|\leq\|f\|\,\pi(u).
$$ (eq-projective-norm-bound)

(1) Let $u\neq0$. There are subspaces $M_i\subseteq E_i$ of finite dimension such that $u$ is a sum of elementary tensors of vectors in
the spaces $M_i$. Choose a basis of every $M_i$. These bases can be extended to bases of the spaces $E_i$
({prf:ref}`thm-existence-of-bases`). So the elementary tensors of basis vectors are linearly independent, by
{prf:ref}`thm-tensor-product-free-modules`(2) and induction on $n$, and $u$ is a linear
combination of them. Let $c\neq0$ be the coefficient of $e_1\otimes\dots\otimes e_n$ in it, where $e_i$ belongs to the basis of $M_i$. The
coordinate of $e_i$ is a linear functional on $M_i$. It is continuous, because all norms on $M_i$ are equivalent
({prf:ref}`thm-finite-dimensional-norms`). By the Hahn–Banach theorem ({prf:ref}`thm-hahn-banach`) it has an extension
$\varphi_i\in E_i^*$. The form $f(x)=\varphi_1(x_1)\cdots\varphi_n(x_n)$ is bounded by {prf:ref}`prop-multilinear-examples`, and
$\widetilde f(u)=c$. So $\pi(u)>0$ by the inequality {eq}`eq-projective-norm-bound`.

(2) By definition $\pi(x_1\otimes\dots\otimes x_n)\leq\|x_1\|\cdots\|x_n\|$. By {prf:ref}`cor-norming-functionals` there are
$\varphi_i\in E_i^*$ with $\|\varphi_i\|\leq1$ and $\varphi_i(x_i)=\|x_i\|$. For the form $f(y)=\varphi_1(y_1)\cdots\varphi_n(y_n)$ we
have $\|f\|\leq1$, and $\widetilde f(x_1\otimes\dots\otimes x_n)=\|x_1\|\cdots\|x_n\|$. So the converse inequality follows
from {eq}`eq-projective-norm-bound`.

(3) By {eq}`eq-projective-norm-bound` the numbers $|\widetilde f(u)|$ are at most $\pi(u)$. By {prf:ref}`cor-norming-functionals`
for the normed space $E_1\otimes_\pi\dots\otimes_\pi E_n$ there is a linear functional $\ell$ on it with $|\ell|\leq\pi$ and
$\ell(u)=\pi(u)$. Let $f(x_1,\dots,x_n)=\ell(x_1\otimes\dots\otimes x_n)$. Then $\|f\|\leq1$ by (2), and $\widetilde f=\ell$. (4) If
$u=\sum_jx_{1j}\otimes\dots\otimes x_{nj}$, then $\alpha(u)\leq\sum_j\|x_{1j}\|\cdots\|x_{nj}\|$. Take the infimum over all
representations.
:::

A norm $\alpha$ with $\alpha(x_1\otimes\dots\otimes x_n)=\|x_1\|\cdots\|x_n\|$ is called a *cross norm*. So $\pi$ is the largest
cross norm.

:::{prf:theorem} Universal property
:label: thm-projective-universal-property

Let $E_1,\dots,E_n$ and $F$ be normed spaces. The map $f\mapsto\widetilde f$ is an isometric isomorphism of $L(E_1,\dots,E_n;F)$ onto
$B(E_1\otimes_\pi\dots\otimes_\pi E_n,F)$. In particular $(x_1,\dots,x_n)\mapsto x_1\otimes\dots\otimes x_n$ is a bounded multilinear map
to $E_1\otimes_\pi\dots\otimes_\pi E_n$, and its norm is $1$ if $E_i\neq0$ for all $i$.
:::

:::{prf:proof}
Let $f\in L(E_1,\dots,E_n;F)$. If $u=\sum_jx_{1j}\otimes\dots\otimes x_{nj}$, then
$\|\widetilde f(u)\|\leq\|f\|\sum_j\|x_{1j}\|\cdots\|x_{nj}\|$, so $\|\widetilde f(u)\|\leq\|f\|\,\pi(u)$. Hence $\widetilde f$ is bounded
and $\|\widetilde f\|\leq\|f\|$. Conversely, let $T\in B(E_1\otimes_\pi\dots\otimes_\pi E_n,F)$, and let
$f(x_1,\dots,x_n)=T(x_1\otimes\dots\otimes x_n)$. Then $f$ is multilinear, $\widetilde f=T$, and
$\|f(x_1,\dots,x_n)\|\leq\|T\|\,\|x_1\|\cdots\|x_n\|$ by {prf:ref}`thm-projective-norm`(2). So $f$ is bounded and
$\|f\|\leq\|\widetilde f\|$. The last claim is {prf:ref}`thm-projective-norm`(2).
:::

:::{prf:corollary} The dual space
:label: cor-projective-tensor-dual

The dual space of $E_1\otimes_\pi\dots\otimes_\pi E_n$ is isometrically isomorphic to $L(E_1,\dots,E_n;\mathbb{F})$, where a form $f$
corresponds to the functional $\widetilde f$. In particular, for normed spaces $E$ and $G$ there are canonical isometric isomorphisms

$$
(E\otimes_\pi G)^*\cong L(E,G;\mathbb{F})\cong B(E,G^*)\cong B(G,E^*).
$$
:::

:::{prf:proof}
The first claim is {prf:ref}`thm-projective-universal-property` for $F=\mathbb{F}$. The other isomorphisms are in
{prf:ref}`cor-bilinear-forms-duals`.
:::

:::{prf:proposition} Tensor products of operators
:label: prop-projective-tensor-operators

Let $D_i$, $E_i$, and $G_i$ be normed spaces, and let $u_i\in B(D_i,E_i)$ and $v_i\in B(E_i,G_i)$ for $1\leq i\leq n$.

1. There is a unique operator $u_1\otimes\dots\otimes u_n$ from $D_1\otimes_\pi\dots\otimes_\pi D_n$ to
   $E_1\otimes_\pi\dots\otimes_\pi E_n$ that maps $x_1\otimes\dots\otimes x_n$ to $u_1x_1\otimes\dots\otimes u_nx_n$ for all $x_i\in D_i$.
   Its norm is $\|u_1\|\cdots\|u_n\|$.
1. $(v_1\otimes\dots\otimes v_n)(u_1\otimes\dots\otimes u_n)=v_1u_1\otimes\dots\otimes v_nu_n$, and the tensor product of the identity
   maps is the identity map.
1. The map $(u_1,\dots,u_n)\mapsto u_1\otimes\dots\otimes u_n$ is a bounded multilinear map from
   $B(D_1,E_1)\times\dots\times B(D_n,E_n)$ to $B(D_1\otimes_\pi\dots\otimes_\pi D_n,E_1\otimes_\pi\dots\otimes_\pi E_n)$ of norm at most
   $1$.
1. If every $u_i$ maps the open unit ball of $D_i$ onto the open unit ball of $E_i$, then $u_1\otimes\dots\otimes u_n$ maps the open
   unit ball of $D_1\otimes_\pi\dots\otimes_\pi D_n$ onto the open unit ball of $E_1\otimes_\pi\dots\otimes_\pi E_n$.
:::

:::{prf:proof}
(1) The multilinear map $(x_1,\dots,x_n)\mapsto u_1x_1\otimes\dots\otimes u_nx_n$ has norm at most $\|u_1\|\cdots\|u_n\|$, by
{prf:ref}`thm-projective-norm`(2). By {prf:ref}`thm-projective-universal-property` it gives an operator of the same norm. If
$\|x_i\|\leq1$ for all $i$, the norm of this operator is at least $\pi(u_1x_1\otimes\dots\otimes u_nx_n)=\|u_1x_1\|\cdots\|u_nx_n\|$, and
the supremum of these numbers is $\|u_1\|\cdots\|u_n\|$. (2) Both sides agree on elementary tensors. (3) The map is linear in each $u_i$,
because this holds on elementary tensors, and the norm is given by (1).

(4) By (1) the image of the open unit ball is contained in the open unit ball. Let $u\in E_1\otimes\dots\otimes E_n$ with $\pi(u)<1$.
There are a representation $u=\sum_{j=1}^mx_{1j}\otimes\dots\otimes x_{nj}$ with $s=\sum_j\|x_{1j}\|\cdots\|x_{nj}\|<1$ and a number $t>1$
with $t^ns<1$. We may assume that all $x_{ij}$ are different from $0$. The vector $x_{ij}/(t\|x_{ij}\|)$ belongs to the open unit ball of
$E_i$. So there is $y_{ij}\in D_i$ with $u_iy_{ij}=x_{ij}$ and $\|y_{ij}\|\leq t\|x_{ij}\|$. The tensor
$v=\sum_jy_{1j}\otimes\dots\otimes y_{nj}$ is mapped to $u$, and $\pi(v)\leq t^ns<1$.
:::

For example, if $M_i$ is a closed subspace of $E_i$ for every $i$, the quotient maps $E_i\to E_i/M_i$ satisfy the assumption in (4). On
the other hand, for subspaces $M_i\subseteq E_i$ the projective norm of $M_1\otimes\dots\otimes M_n$ is in general larger than the norm
induced by the projective norm of $E_1\otimes\dots\otimes E_n$, because a tensor may have shorter representations by vectors in the spaces
$E_i$.

:::{prf:definition} Projective tensor product
:label: def-projective-tensor-product

A *completion* of a normed space $X$ is a Banach space that contains $X$ as a dense subspace with the given norm, such as the closure
of the image of $X$ under the canonical embedding in $X^{**}$. The *projective tensor product*
$E_1\mathbin{\widehat\otimes_\pi}\dots\mathbin{\widehat\otimes_\pi}E_n$ of the normed spaces $E_1,\dots,E_n$ is the completion of
$E_1\otimes_\pi\dots\otimes_\pi E_n$. Its norm is also denoted by $\pi$.
:::

:::{prf:corollary} Universal property of the projective tensor product
:label: cor-projective-tensor-product-universal

Let $E_1,\dots,E_n$ be normed spaces.

1. Let $F$ be a Banach space. For every $f\in L(E_1,\dots,E_n;F)$ there is a unique operator $\widehat f$ from
   $E_1\mathbin{\widehat\otimes_\pi}\dots\mathbin{\widehat\otimes_\pi}E_n$ to $F$ with
   $\widehat f(x_1\otimes\dots\otimes x_n)=f(x_1,\dots,x_n)$ for all $x_i\in E_i$. The map $f\mapsto\widehat f$ is an isometric isomorphism
   of $L(E_1,\dots,E_n;F)$ onto $B(E_1\mathbin{\widehat\otimes_\pi}\dots\mathbin{\widehat\otimes_\pi}E_n,F)$.
1. The dual space of $E_1\mathbin{\widehat\otimes_\pi}\dots\mathbin{\widehat\otimes_\pi}E_n$ is isometrically isomorphic to
   $L(E_1,\dots,E_n;\mathbb{F})$.
1. Let $u_i\in B(D_i,E_i)$ for normed spaces $D_1,\dots,D_n$. The operator $u_1\otimes\dots\otimes u_n$ extends to an operator from
   $D_1\mathbin{\widehat\otimes_\pi}\dots\mathbin{\widehat\otimes_\pi}D_n$ to
   $E_1\mathbin{\widehat\otimes_\pi}\dots\mathbin{\widehat\otimes_\pi}E_n$ of norm $\|u_1\|\cdots\|u_n\|$.
:::

:::{prf:proof}
Let $X$ be a dense subspace of a normed space $Y$. Every operator from $X$ to a Banach space has a unique continuous extension to $Y$,
which is linear and has the same norm (compare {prf:ref}`prop-completion-extension`). So (1) follows from
{prf:ref}`thm-projective-universal-property`, and (2) is the case $F=\mathbb{F}$. (3) follows from
{prf:ref}`prop-projective-tensor-operators`(1).
:::

:::{prf:theorem} Representation by series
:label: thm-projective-tensor-series

Let $E_1,\dots,E_n$ be normed spaces, and let $u\in E_1\mathbin{\widehat\otimes_\pi}\dots\mathbin{\widehat\otimes_\pi}E_n$. There are
$x_{ij}\in E_i$ for $1\leq i\leq n$ and $j\geq1$ such that

$$
u=\sum_{j=1}^\infty x_{1j}\otimes\dots\otimes x_{nj}\qquad\text{and}\qquad\sum_{j=1}^\infty\|x_{1j}\|\cdots\|x_{nj}\|<\infty,
$$

and $\pi(u)$ is the infimum of the second sum over all such representations of $u$.
:::

:::{prf:proof}
If $u$ is represented in this way, then $\pi(u)\leq\sum_j\pi(x_{1j}\otimes\dots\otimes x_{nj})=\sum_j\|x_{1j}\|\cdots\|x_{nj}\|$. Let
$\varepsilon>0$. There are $v_k\in E_1\otimes\dots\otimes E_n$ with $\pi(u-v_k)\leq2^{-k-2}\varepsilon$ for $k\geq1$. Let $u_1=v_1$, and
let $u_k=v_k-v_{k-1}$ for $k\geq2$. Then $u=\sum_ku_k$. We have $\pi(u_1)\leq\pi(u)+\frac18\varepsilon$, and for $k\geq2$ we have
$\pi(u_k)\leq2^{-k-2}\varepsilon+2^{-k-1}\varepsilon<2^{-k}\varepsilon$. So $\sum_k\pi(u_k)<\pi(u)+\frac58\varepsilon$. Every $u_k$ is a
finite sum of elementary tensors for which the sum of the products of the norms is at most $\pi(u_k)+2^{-k-2}\varepsilon$. All these
elementary tensors, one group after the other, form a series. The sum of the products of the norms is at most $\pi(u)+\varepsilon$. So the
series converges absolutely, and its sum is $\sum_ku_k=u$.
:::

:::{prf:theorem} Tensor products with $\ell^1$-sums
:label: thm-projective-tensor-l1

Let $(E_i)_{i\in I}$ be a family of Banach spaces with the $\ell^1$-sum $X$, let $G$ be a Banach space, and let $Z$ be the $\ell^1$-sum of
the spaces $E_i\mathbin{\widehat\otimes_\pi}G$. There is a unique isometric isomorphism of $X\mathbin{\widehat\otimes_\pi}G$ onto $Z$ that
maps $x\otimes y$ to $(x_i\otimes y)_{i\in I}$ for all $x\in X$ and $y\in G$. In particular, $\ell^1(I)\mathbin{\widehat\otimes_\pi}G$ is
isometrically isomorphic to the $\ell^1$-sum $\ell^1(I;G)$ of copies of $G$, where $\lambda\otimes y$ corresponds to
$(\lambda_iy)_{i\in I}$.
:::

:::{prf:proof}
The map $(x,y)\mapsto(x_i\otimes y)_{i\in I}$ from $X\times G$ to $Z$ is bilinear, and
$\sum_i\pi(x_i\otimes y)=\sum_i\|x_i\|\,\|y\|=\|x\|\,\|y\|$. The space $Z$ is complete ({prf:ref}`thm-lp-sum-complete`). By
{prf:ref}`cor-projective-tensor-product-universal`(1) the map gives an operator $\Phi\colon X\mathbin{\widehat\otimes_\pi}G\to Z$
with $\|\Phi\|\leq1$. Let $\iota_i\colon E_i\to X$ be the canonical isometry, and let $\operatorname{id}$ be the identity of $G$. The
operators $\iota_i\otimes\operatorname{id}\colon E_i\mathbin{\widehat\otimes_\pi}G\to X\mathbin{\widehat\otimes_\pi}G$ have norm at most
$1$, by {prf:ref}`cor-projective-tensor-product-universal`(3). By {prf:ref}`thm-universal-property-sums`(1) there is an operator
$\Psi\colon Z\to X\mathbin{\widehat\otimes_\pi}G$ with $\|\Psi\|\leq1$ whose restriction to every summand
$E_i\mathbin{\widehat\otimes_\pi}G$ is $\iota_i\otimes\operatorname{id}$. For $x\in E_i$ and $y\in G$ the operator $\Phi$ maps
$\iota_i(x)\otimes y$ to the element $x\otimes y$ of the summand with the index $i$, and $\Psi$ maps this element back. The elements
$\iota_i(x)\otimes y$ span a dense subspace of $X\mathbin{\widehat\otimes_\pi}G$, because families with finite support are dense in $X$
({prf:ref}`prop-lp-sum-finite-support`). The corresponding elements of $Z$ span a dense subspace for the same reason. So $\Phi$ and
$\Psi$ are inverse to each other. Since both have norm at most $1$, they are isometric. The uniqueness is clear, because the elements
$x\otimes y$ span a dense subspace.

For the last claim let $E_i=\mathbb{F}$ for all $i$. We have $\sum_j\lambda_j\otimes y_j=1\otimes\sum_j\lambda_jy_j$ in
$\mathbb{F}\otimes G$, and $\pi(1\otimes y)=\|y\|$. So $y\mapsto1\otimes y$ is an isometric isomorphism of $G$ onto
$\mathbb{F}\mathbin{\widehat\otimes_\pi}G$.
:::

% history

Norms on tensor products of Banach spaces were studied by Schatten and von Neumann before the work of Grothendieck. According to the
survey of Pisier, the characteristic property of the largest cross norm, that the dual space of $E\otimes_\pi G$ is the space of bounded
bilinear forms on $E\times G$, is already in Schatten's book of 1950 (Theorem 3.2, p. 47 of {cite}`Schatten1950`); see Section 3
of {cite}`Pisier2012`. Schatten defines this norm as an infimum, and proves that it is the greatest cross norm (Definition 2.5, p.
36, and Theorem 2.3, p. 38 of {cite}`Schatten1950`). In his Résumé
of 1953 Grothendieck called a norm on the tensor product of two Banach spaces *raisonnable* if it and its dual norm satisfy the
inequality for elementary tensors. He showed that there is a largest reasonable norm, which is the projective norm, and he gave the
descriptions by bilinear forms and as an infimum (§1, no. 1, Théorème 1 of {cite}`Grothendieck1953Resume`). The universal property is his
Théorème 2, and the dual space is its corollary. In the book of Trèves the projective topology is treated for locally convex spaces
(Chapter 43 of {cite}`Treves1967`), with a remark on subspaces on p. 442. The basic properties for two Banach spaces are collected in
Section A.1 of {cite}`Pisier2020`, and tensor products of several spaces are in the paper of Floret (Sections 1 and 2 of {cite}`Floret1997`).

% formalisation-note

In Mathlib, the projective norm on the tensor product of a finite family of spaces is in
`Mathlib/Analysis/Normed/Module/PiTensorProduct/ProjectiveSeminorm.lean` by Sophie Morel, David Gross, and Davood Haji Taghi
Tehrani. It is treated there as a seminorm, over every nontrivially normed field. The
formula for elementary tensors, the completed tensor product, and, for two factors, the
representation by series and the proof that the seminorm is a norm for real and complex
spaces are linked to Tau Ceti, to the files `Crossnorm.lean`, `Seminorm.lean`,
`Completion.lean`, and `Normed.lean` of the directory
`TauCeti/Analysis/Normed/Module/PiTensorProduct/Projective`, and `InjectiveSeminorm.lean`,
`ProjectiveSeminorm.lean`, `Associator.lean`, `Quotient.lean`, `Completion.lean`, and
`Series.lean` of the directory `TauCeti/Analysis/Normed/Module/TensorProduct`.
