(sec-matrices-over-cstar-algebras)=
# Matrices over a C*-algebra

The square matrices of a fixed size with entries in a C*-algebra $A$ form a C*-algebra. The norm of a matrix is its norm as an operator on
the Hilbert module of the columns with entries in $A$. In general there is no formula for it in terms of the entries, but it lies between
the largest norm and the sum of the norms of the entries. The positive matrices can be described by their entries. This is used in the
theory of the completely positive maps ([](#sec-completely-positive)).

This page contains the following statements.

* {prf:ref}`def-matrices-over-cstar-algebra`: matrices and their action on columns.
* {prf:ref}`thm-matrices-cstar-algebra`: the matrices form a C*-algebra.
* {prf:ref}`prop-matrix-homomorphisms`: homomorphisms applied to the entries.
* {prf:ref}`ex-matrix-norms`: diagonal matrices, columns, rows, and matrices of functions.
* {prf:ref}`thm-positive-matrices`: positive matrices.
* {prf:ref}`cor-gram-matrices`: matrices of inner products.
* {prf:ref}`prop-two-by-two-positive`: positive matrices of size two, the norm, and the order.

Throughout, $A$ is a C*-algebra ({prf:ref}`def-cstar-algebra`), which need not have a unit, and $n\geq1$ is an integer. Hilbert
modules are those of {prf:ref}`def-hilbert-module`, with inner products that are linear in the second variable.

:::{prf:definition} Matrices over a C*-algebra
:label: def-matrices-over-cstar-algebra

Let $M_n(A)$ be the algebra of the matrices $a=[a_{ij}]$ with $n$ rows and $n$ columns and with entries $a_{ij}\in A$, with the usual sum
and product. The adjoint of $a$ is the matrix $a^*$ whose entry at $(i,j)$ is $a_{ji}^*$. Let $A^n$ be the Hilbert $A$-module of the
columns $\xi=(\xi_1,\dots,\xi_n)$ with entries in $A$, with $\langle\xi,\eta\rangle=\sum_i\xi_i^*\eta_i$. For $a\in M_n(A)$ let
$L_a\colon A^n\to A^n$ be the map with $(L_a\xi)_i=\sum_ja_{ij}\xi_j$.
:::

:::{prf:theorem} The C*-algebra of the matrices
:label: thm-matrices-cstar-algebra

1. The map $a\mapsto L_a$ is an injective $*$-homomorphism $M_n(A)\to\mathcal{L}(A^n)$, and its image is $\mathcal{K}(A^n)$.
1. With the norm $\|a\|=\|L_a\|$ the algebra $M_n(A)$ is a C*-algebra. No other norm makes this $*$-algebra a C*-algebra.
1. For $a\in M_n(A)$ we have

   $$
   \max_{i,j}\|a_{ij}\|\leq\|a\|\leq\sum_{i,j}\|a_{ij}\|.
   $$

   So a sequence of matrices converges if and only if all sequences of entries converge.
:::

:::{prf:proof}
It is clear that $L_{ab}=L_aL_b$ and that $a\mapsto L_a$ is linear. For $\xi,\eta\in A^n$,

$$
\langle L_a\xi,\eta\rangle=\sum_{i,j}\xi_j^*a_{ij}^*\eta_i=\langle\xi,L_{a^*}\eta\rangle.
$$

So $L_a$ is adjointable and $L_a^*=L_{a^*}$. We use the norm $\|a\|=\|L_a\|$, for now as a seminorm, and prove (3). Let $c\in A$ with
$\|c\|\leq1$, and let $\xi$ be the column with $\xi_j=c$ and $\xi_k=0$ for $k\neq j$. Then $\|\xi\|=\|c\|\leq1$ and $(L_a\xi)_i=a_{ij}c$,
so $\|a_{ij}c\|\leq\|a\|$ by {prf:ref}`prop-hilbert-module-sums`(1). If $a_{ij}\neq0$, the element $c=\|a_{ij}\|^{-1}a_{ij}^*$
gives $\|a_{ij}\|\leq\|a\|$. For the second inequality it suffices to consider a matrix $a$ with only one non-zero entry $x$, at the place
$(i,j)$. Then $\|L_a\xi\|=\|x\xi_j\|\leq\|x\|\,\|\xi\|$. This proves (3). In particular $a\mapsto L_a$ is injective.

By {prf:ref}`thm-adjointable-operators`, $\|a^*a\|=\|a\|^2$. By (3), a Cauchy sequence in $M_n(A)$ has convergent entries, so it
converges. So $M_n(A)$ is a C*-algebra. The uniqueness in (2) is {prf:ref}`cor-unique-norm`.

The image of $a\mapsto L_a$ is closed by {prf:ref}`thm-homomorphisms`. For $\xi,\eta\in A^n$ the operator $\theta_{\xi,\eta}$ of
{prf:ref}`prop-module-compact-operators` is $L_a$ with $a_{ij}=\xi_i\eta_j^*$. So the image contains $\mathcal{K}(A^n)$.
Conversely, the matrix with the entry $xy^*$ at the place $(i,j)$ and $0$ elsewhere is mapped to some $\theta_{\xi,\eta}$. The products
$xy^*$ span a dense subspace of $A$ by {prf:ref}`thm-approximate-unit`. By (3), the image is contained in $\mathcal{K}(A^n)$.
:::

For $A=\mathbb{C}$ this is the usual norm of the matrix algebra $M_n$. If $A$ has a unit, then $\mathcal{K}(A^n)=\mathcal{L}(A^n)$,
because the identity of $A^n$ is the image of the unit of $M_n(A)$.

:::{prf:proposition} Homomorphisms and matrices
:label: prop-matrix-homomorphisms

1. Let $\varphi\colon A\to B$ be a $*$-homomorphism of C*-algebras. Then $\varphi_n([a_{ij}])=[\varphi(a_{ij})]$ defines a
   $*$-homomorphism $\varphi_n\colon M_n(A)\to M_n(B)$. If $\varphi$ is injective, then $\varphi_n$ is injective and isometric.
1. If $J$ is an ideal of $A$, then $M_n(J)$ is an ideal of $M_n(A)$, and $M_n(A)/M_n(J)$ is isomorphic to $M_n(A/J)$.
1. Let $H$ be a Hilbert space and $A\subseteq B(H)$. Then $M_n(A)$ acts on the Hilbert space $H^n$ by the usual product of matrices and
   columns, and the norm of $a\in M_n(A)$ is the norm of this operator.
:::

:::{prf:proof}
(1) The first claim is clear, and injective $*$-homomorphisms are isometric by {prf:ref}`thm-homomorphisms`.

(2) By {prf:ref}`thm-matrices-cstar-algebra`(3), $M_n(J)$ is closed. It is the kernel of $\varphi_n$ for the quotient map
$\varphi\colon A\to A/J$, and $\varphi_n$ is onto. So the claim follows from {prf:ref}`thm-homomorphisms`.

(3) The action is an injective $*$-homomorphism $M_n(A)\to B(H^n)$, so it is isometric by {prf:ref}`thm-homomorphisms`.
:::

:::{prf:example} Norms of special matrices
:label: ex-matrix-norms

1. By {prf:ref}`thm-matrices-cstar-algebra`(3) the norm of a matrix with only one non-zero entry $x$ is $\|x\|$. Let $a$ be the
   diagonal matrix with the entries $a_1,\dots,a_n\in A$. By {prf:ref}`prop-orthogonal-elements-norm`, $\|a\|=\max_i\|a_i\|$.
1. Let $a\in M_n(A)$ have the first column $a_1,\dots,a_n$ and all other entries $0$. Then $a^*a$ has the entry $\sum_ia_i^*a_i$ at the
   place $(1,1)$ and $0$ elsewhere, so $\|a\|=\|\sum_ia_i^*a_i\|^{1/2}$. If $a$ has the first row $a_1,\dots,a_n$ and all other entries
   $0$, we get $\|a\|=\|\sum_ia_ia_i^*\|^{1/2}$ by taking adjoints.
1. Let $X$ be a locally compact Hausdorff space, and let $C_0(X,M_n)$ be the C*-algebra of the continuous functions $X\to M_n$ that
   vanish at infinity, with the supremum norm. The entries of a matrix over $C_0(X)$ define a function $X\to M_n$. This gives a bijection
   of $M_n(C_0(X))$ onto $C_0(X,M_n)$, because a function $X\to M_n$ is continuous, or vanishes at infinity, if and only if all its entries
   do. The bijection is a $*$-isomorphism, and it is isometric by {prf:ref}`cor-unique-norm`.
:::

:::{prf:theorem} Positive matrices
:label: thm-positive-matrices

For $a=[a_{ij}]\in M_n(A)$ the following conditions are equivalent.

1. $a$ is a positive element of $M_n(A)$.
1. $\sum_{i,j}c_i^*a_{ij}c_j\geq0$ for all $c_1,\dots,c_n\in A$.
1. $a$ is a sum of $n$ matrices of the form $[b_i^*b_j]$ with $b_1,\dots,b_n\in A$.
:::

:::{prf:proof}
By {prf:ref}`thm-matrices-cstar-algebra`(1), $a\mapsto L_a$ is a $*$-isomorphism of $M_n(A)$ onto a C*-subalgebra of
$\mathcal{L}(A^n)$. Let $C$ be the algebra of the operators $L_a+\lambda1$. By {prf:ref}`cor-spectral-permanence`, an element of $C$
is positive in $C$ if and only if it is positive in $\mathcal{L}(A^n)$. So (1) says that $L_a$ is positive. The sum in (2) is
$\langle c,L_ac\rangle$ for the column $c=(c_1,\dots,c_n)$. So (1) and (2) are equivalent by
{prf:ref}`prop-adjointable-positive`(1).

If (1) holds, then $a=b^*b$ for some $b=[b_{ij}]\in M_n(A)$ by {prf:ref}`cor-square-root`. So $a_{ij}=\sum_kb_{ki}^*b_{kj}$, and (3)
holds. The matrix $[b_i^*b_j]$ is $b^*b$ for the matrix $b$ with the first row $b_1,\dots,b_n$ and all other entries $0$. So it is
positive by {prf:ref}`thm-astar-a-positive`, and (3) implies (1).
:::

:::{prf:corollary} Matrices of inner products
:label: cor-gram-matrices

Let $E$ be a Hilbert $A$-module and $\xi_1,\dots,\xi_n\in E$. Then the matrix $[\langle\xi_i,\xi_j\rangle]$ is positive in $M_n(A)$. If
$t\in\mathcal{L}(E)$, then

$$
[\langle t\xi_i,t\xi_j\rangle]\leq\|t\|^2[\langle\xi_i,\xi_j\rangle].
$$
:::

:::{prf:proof}
For $c_1,\dots,c_n\in A$ let $\xi=\sum_i\xi_ic_i$. Then $\sum_{i,j}c_i^*\langle\xi_i,\xi_j\rangle c_j=\langle\xi,\xi\rangle\geq0$. In the
same way the sum for the matrix $[\langle t\xi_i,t\xi_j\rangle]$ is $\langle t\xi,t\xi\rangle$, and this is at most
$\|t\|^2\langle\xi,\xi\rangle$ by {prf:ref}`prop-adjointable-positive`(2). So both claims follow from
{prf:ref}`thm-positive-matrices`.
:::

:::{prf:proposition} Matrices of size two
:label: prop-two-by-two-positive

Let $A$ have a unit, let $x\in A$, and let $y\in A$ be self-adjoint. Then

$$
\begin{pmatrix}1&x\\x^*&y\end{pmatrix}\geq0\text{ in }M_2(A)\quad\text{if and only if}\quad x^*x\leq y.
$$

In particular this matrix is positive for $y=1$ if and only if $\|x\|\leq1$.
:::

:::{prf:proof}
Let $s=\begin{pmatrix}1&x\\0&1\end{pmatrix}$. This matrix is invertible, with the inverse $\begin{pmatrix}1&-x\\0&1\end{pmatrix}$, and

$$
\begin{pmatrix}1&x\\x^*&y\end{pmatrix}=s^*ds,\qquad d=\begin{pmatrix}1&0\\0&y-x^*x\end{pmatrix}.
$$

By {prf:ref}`cor-order-conjugation`, applied to $s$ and to $s^{-1}$, this matrix is positive if and only if $d$ is positive. By
{prf:ref}`thm-positive-matrices` this means that $c_1^*c_1+c_2^*(y-x^*x)c_2\geq0$ for all $c_1,c_2\in A$. By taking $c_1=0$ and $c_2=1$
we see that this is equivalent to $y-x^*x\geq0$. The last claim follows, because $x^*x\leq1$ if and only if $\|x\|^2=\|x^*x\|\leq1$.
:::

% history

That the matrices over a C*-algebra form a C*-algebra is usually proved with an injective representation of the algebra by operators on a
Hilbert space (Section 1.3 of {cite}`RordamLarsenLaustsen2000`, II.6.6.2 of {cite}`Blackadar2006`). The proof given here uses the Hilbert module
of the columns, which is also the point of view of the book of Lance (Chapter 4 of {cite}`Lance1995`). Stinespring used these algebras in 1955
to define the completely positive maps (Section 2 of {cite}`Stinespring1955`). The description of the positive matrices is in the book of
Takesaki (Lemmas IV.3.1 and IV.3.2 of {cite}`Takesaki1979`). Lance remarks that such facts have been known for a long time
(Chapter 4 of {cite}`Lance1995`).

% formalisation-note

In Mathlib the C*-algebra of the matrices over a C*-algebra is constructed in `Mathlib/Analysis/CStarAlgebra/CStarMatrix.lean` by
Frédéric Dupuis, also by the action on a Hilbert module. This file contains the first inequality of
{prf:ref}`thm-matrices-cstar-algebra`(3). The second inequality there and the equivalence of (1) and (2) in
{prf:ref}`thm-positive-matrices` are in Tau Ceti by the Tau Ceti contributors, in the folder
`TauCeti/Analysis/CStarAlgebra/Matrix`, and the matrices of inner products are in
`TauCeti/Analysis/CStarAlgebra/Module/Gram.lean`. That injective homomorphisms are isometric on matrices is in
`TauCeti/Analysis/CStarAlgebra/CompletelyBounded/Isometry.lean`. {prf:ref}`prop-two-by-two-positive` was not found in Mathlib or
in Tau Ceti.
