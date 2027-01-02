(sec-operator-spaces-and-operator-systems)=
# Operator spaces and operator systems

An operator space is a linear space of bounded operators on a Hilbert space, considered together with the operator norms of all matrices
whose entries belong to the space. Its morphisms are the completely bounded linear maps, which respect the norms of the matrices up to a
constant.

For example, the first column and the first row of the matrix algebra $M_n$ are both isometric to the Hilbert space $\mathbb{C}^n$. As
operator spaces they are different when $n\geq2$. The matrices over them have different norms, and every linear bijection $u$ of the column
onto the row satisfies $\|u\|_{\mathrm{cb}}\|u^{-1}\|_{\mathrm{cb}}\geq n$ ({prf:ref}`ex-row-column`).

This page contains, as its main results, Smith's lemma for maps of an operator space into matrices or into matrices over a commutative
C*-algebra ({prf:ref}`thm-smith-operator-spaces`), the operator space structure of the dual space, for which the embedding into the bidual
is completely isometric ({prf:ref}`def-operator-space-dual` and {prf:ref}`prop-operator-space-dual`), the theorem that the completely
positive maps between operator systems that preserve the unit are the complete contractions that preserve the unit
({prf:ref}`prop-unital-complete-contraction`), and Ruan's theorem, which characterises the sequences of norms that come from operators on a
Hilbert space ({prf:ref}`thm-ruan`).

It also contains the definition of the operator spaces ({prf:ref}`def-operator-space`), the rules for the norms of matrices
({prf:ref}`prop-operator-space-matrix-norms`), the completely bounded maps ({prf:ref}`def-cb-operator-spaces` and
{prf:ref}`prop-cb-norm-operator-spaces`), functionals and maps of rank one ({prf:ref}`prop-cb-functional`), finite-dimensional spaces and
the perturbation of a basis ({prf:ref}`prop-finite-dimensional-cb` and {prf:ref}`lem-basis-perturbation`), the maps between columns and rows
({prf:ref}`ex-row-column`), products and sequences modulo null sequences ({prf:ref}`prop-operator-space-sums`), the norm of a matrix through
maps into matrix algebras ({prf:ref}`lem-matrix-compressions`), the dual of a column ({prf:ref}`ex-dual-of-column`), the minimal tensor norm
({prf:ref}`def-minimal-tensor-operator-spaces` and {prf:ref}`prop-minimal-tensor-cb`), operator systems and their order
({prf:ref}`def-operator-system` and {prf:ref}`prop-operator-system-order`), and quotients ({prf:ref}`cor-quotient-operator-space`).

**Conventions.** All linear spaces and algebras are complex. A C*-algebra need not have a unit, and $1$ denotes the unit if there is one.
Inner products are linear in the first variable. For $k,n\geq1$ let $M_{k,n}$ be the space of the complex matrices with $k$ rows and $n$
columns, with the norm of the operators $\mathbb{C}^n\to\mathbb{C}^k$, and let $M_n=M_{n,n}$. The matrix units are denoted by $e_{ij}$. For
a linear space $V$ let $M_n(V)$ be the linear space of the $n\times n$ matrices with entries in $V$. If $x\in M_n(V)$, $\alpha\in M_{k,n}$,
and $\beta\in M_{n,k}$, then $\alpha x\beta\in M_k(V)$ is the product of the matrices. For $x\in M_n(V)$ and $y\in M_m(V)$ let $x\oplus y\in
M_{n+m}(V)$ be the matrix with the blocks $x$ and $y$ on the diagonal and $0$ elsewhere. For $a\in M_k$ and $x\in V$ let $a\otimes x\in
M_k(V)$ be the matrix with the entries $a_{pq}x$. For a linear map $u\colon V\to W$ let $u_n\colon M_n(V)\to M_n(W)$ be the map that applies
$u$ to every entry. The norm of $M_n(A)$ for a C*-algebra $A$ is that of {prf:ref}`thm-matrices-cstar-algebra`. If $A\subseteq B(H)$, then
it is the norm of the operators on the Hilbert space $H^n$ ({prf:ref}`prop-matrix-homomorphisms`).

(sec-operator-spaces-norms-of-matrices)=
## Operator spaces and the norms of matrices

:::{prf:definition} Operator spaces
:label: def-operator-space

An *operator space* is a linear subspace $E$ of a C*-algebra $A$, together with the norms that the spaces $M_n(E)$, $n\geq1$, have as
subspaces of the C*-algebras $M_n(A)$. These norms are the *matrix norms* of $E$. The norm of $E$ is the case $n=1$. More generally, if $V$
is a linear space and $J\colon V\to A$ is an injective linear map into a C*-algebra, then $V$ is an operator space with the norms
$\|x\|=\|J_n(x)\|$ for $x\in M_n(V)$. Two operator spaces with the same underlying linear space are equal if they have the same matrix
norms.

If $\varphi\colon A\to B$ is an injective $*$-homomorphism of C*-algebras, then $\varphi_n$ is isometric for every $n$
({prf:ref}`prop-matrix-homomorphisms`). So $E$ has the same matrix norms as a subspace of $A$ and, through $\varphi$, as a subspace of $B$.
By {prf:ref}`thm-gelfand-naimark` we can always choose $A=B(H)$ for a Hilbert space $H$.
:::

An operator space need not be closed in the C*-algebra. Its closure is again an operator space, and by
{prf:ref}`prop-operator-space-matrix-norms`(1) the space $M_n(E)$ is dense in $M_n(\overline{E})$. In a more restrictive form of the
definition, $E$ has to be closed. Every linear subspace of an operator space is an operator space.

:::{prf:proposition} Rules for the matrix norms
:label: prop-operator-space-matrix-norms

Let $E$ be an operator space, let $n,m,k\geq1$, and let $x=[x_{ij}]\in M_n(E)$ and $y\in M_m(E)$.

1. $\max_{i,j}\|x_{ij}\|\leq\|x\|\leq\sum_{i,j}\|x_{ij}\|$.
1. $\|\alpha x\beta\|\leq\|\alpha\|\,\|x\|\,\|\beta\|$ for all $\alpha\in M_{k,n}$ and $\beta\in M_{n,k}$.
1. $\|x\oplus y\|=\max\{\|x\|,\|y\|\}$.
1. If $E\subseteq A$, then $M_n(E)$ is an operator space as a subspace of the C*-algebra $M_n(A)$. Let $z_{pq,ij}\in E$ for $p,q\leq k$ and
   $i,j\leq n$. The element of $M_k(M_n(E))$ with the entries $[z_{pq,ij}]_{i,j}$ at the places $(p,q)$, the element of $M_n(M_k(E))$ with
   the entries $[z_{pq,ij}]_{p,q}$ at the places $(i,j)$, and the element of $M_{kn}(E)$ with the entry $z_{pq,ij}$ at the place
   $((p,i),(q,j))$ have the same norm.
:::

:::{prf:proof}
(1) is {prf:ref}`thm-matrices-cstar-algebra`(3). For the other claims let $E\subseteq A\subseteq B(H)$. Then $x$ is an operator on $H^n$.

(2) For $\alpha\in M_{k,n}$ let $\Theta(\alpha)\colon H^n\to H^k$ be the operator with $(\Theta(\alpha)\xi)_p=\sum_i\alpha_{pi}\xi_i$. Then
$\Theta(\alpha)^*=\Theta(\alpha^*)$, and $\Theta(\alpha\beta)=\Theta(\alpha)\Theta(\beta)$ if the product $\alpha\beta$ is defined. For
$k=n$ the map $\Theta\colon M_n\to B(H^n)$ is a $*$-homomorphism, and so $\|\Theta(\alpha)\|\leq\|\alpha\|$ by {prf:ref}`thm-homomorphisms`.
In general this case gives $\|\Theta(\alpha)\|^2=\|\Theta(\alpha^*\alpha)\|\leq\|\alpha^*\alpha\|=\|\alpha\|^2$. The operator on $H^k$ that
belongs to $\alpha x\beta$ is $\Theta(\alpha)x\Theta(\beta)$, and the claim follows.

(3) On $H^{n+m}=H^n\oplus H^m$ the matrix $x\oplus y$ acts as $x$ on the first summand and as $y$ on the second one.

(4) To exchange the two pairs of indices is a $*$-isomorphism of $M_k(M_n(A))$ onto $M_n(M_k(A))$, and to remove the inner brackets is a
$*$-isomorphism of $M_k(M_n(A))$ onto $M_{kn}(A)$. Both are isometric by {prf:ref}`cor-unique-norm`.
:::

In particular, the norm of a matrix does not change if we add rows and columns of zeros, or if we permute the rows and the columns. Indeed,
the new matrix is $\alpha x\beta$ with isometries $\alpha$ and $\beta^*$, and $x=\alpha^*(\alpha x\beta)\beta^*$. We use (4) without further
mention.

(sec-cb-maps-between-operator-spaces)=
## Completely bounded maps between operator spaces

:::{prf:definition} Completely bounded maps between operator spaces
:label: def-cb-operator-spaces

Let $E$ and $F$ be operator spaces, and let $u\colon E\to F$ be a bounded linear map. By {prf:ref}`prop-operator-space-matrix-norms`(1),
$\|u_n(x)\|\leq n^2\|u\|\,\|x\|$ for $x\in M_n(E)$, so every $u_n$ is bounded. The map $u$ is *completely bounded* if

$$
\|u\|_{\mathrm{cb}}=\sup_{n\geq1}\|u_n\|<\infty,
$$

and $\|u\|_{\mathrm{cb}}$ is its *completely bounded norm*. The set of the completely bounded maps $E\to F$ is denoted by $CB(E,F)$. The map
$u$ is a *complete contraction* if $\|u\|_{\mathrm{cb}}\leq1$, and a *complete isometry* if all maps $u_n$ are isometric. A *completely
isometric isomorphism* is a complete isometry of $E$ onto $F$. A *complete isomorphism* is a bijection $u\in CB(E,F)$ with $u^{-1}\in
CB(F,E)$. The map $u$ is a *complete quotient map* if every $u_n$ maps the open unit ball of $M_n(E)$ onto the open unit ball of $M_n(F)$.
:::

If $E$ and $F$ are C*-algebras, these are the notions of {prf:ref}`def-completely-bounded`. If $E\subseteq A$ and $F\subseteq B$, then the
matrix norms of $F$ are those of $B$. So the completely bounded maps $E\to F$ are the completely bounded maps $E\to B$ with values in $F$,
with the same norms. In {prf:ref}`def-operator-space` the matrix norms of $V$ are the ones for which $J$ is a complete isometry.

:::{prf:proposition} Rules for the completely bounded norm
:label: prop-cb-norm-operator-spaces

Let $E$, $F$, and $G$ be operator spaces.

1. For every bounded linear map $u\colon E\to F$ we have $\|u\|=\|u_1\|\leq\|u_2\|\leq\|u_3\|\leq\dotsb$.
1. $CB(E,F)$ is a linear space, and $\|\cdot\|_{\mathrm{cb}}$ is a norm on it. If $F$ is a Banach space, then so is $CB(E,F)$.
1. If $u\in CB(E,F)$ and $v\in CB(F,G)$, then $vu\in CB(E,G)$ and $\|vu\|_{\mathrm{cb}}\leq\|v\|_{\mathrm{cb}}\|u\|_{\mathrm{cb}}$. If $v$
   is a complete isometry, then $\|vu\|_{\mathrm{cb}}=\|u\|_{\mathrm{cb}}$.
1. Let $\pi\colon A\to B$ be a $*$-homomorphism of C*-algebras, and let $E\subseteq A$. The restriction of $\pi$ to $E$ is a complete
   contraction, and a complete isometry if $\pi$ is injective.
1. If $F$ is a Banach space, then every $u\in CB(E,F)$ has a unique continuous extension $\overline{u}\colon\overline{E}\to F$ to the
   closure of $E$, and $\|\overline{u}\|_{\mathrm{cb}}=\|u\|_{\mathrm{cb}}$.
:::

:::{prf:proof}
(1) To add a row and a column of zeros is an isometric map $M_n(E)\to M_{n+1}(E)$, and it commutes with the maps $u_n$ and $u_{n+1}$.

(2) We have $(u+\lambda v)_n=u_n+\lambda v_n$, and $\|u\|\leq\|u\|_{\mathrm{cb}}$ by (1). So $CB(E,F)$ is a linear space with the norm
$\|\cdot\|_{\mathrm{cb}}$. Let $F$ be complete, and let $(u^{(k)})_k$ be a Cauchy sequence in $CB(E,F)$. It converges in the operator norm
to a bounded linear map $u$ ({prf:ref}`prop-operator-space-complete`). Let $\varepsilon>0$, and let $k_0$ be such that
$\|u^{(l)}-u^{(k)}\|_{\mathrm{cb}}\leq\varepsilon$ for $k,l\geq k_0$. For $x\in M_n(E)$ the matrices $u^{(l)}_n(x)$ converge to $u_n(x)$,
because their entries converge. So $\|u_n(x)-u^{(k)}_n(x)\|\leq\varepsilon\|x\|$ for all $k\geq k_0$ and all $n$. Hence $u-u^{(k)}$ is
completely bounded with norm at most $\varepsilon$ for $k\geq k_0$. So $u\in CB(E,F)$, and $u$ is the limit of the sequence.

(3) follows from $(vu)_n=v_nu_n$. (4) is {prf:ref}`prop-homomorphisms-completely-contractive`.

(5) The extension $\overline{u}$ exists and is unique because $F$ is complete. Let $x\in M_n(\overline{E})$. By
{prf:ref}`prop-operator-space-matrix-norms`(1) there are $x^{(k)}\in M_n(E)$ that converge to $x$. Then $u_n(x^{(k)})$ converges to
$\overline{u}_n(x)$, and so $\|\overline{u}_n(x)\|=\lim_k\|u_n(x^{(k)})\|\leq\|u\|_{\mathrm{cb}}\|x\|$.
:::

:::{prf:proposition} Functionals, commutative ranges, and rank one
:label: prop-cb-functional

Let $E$ and $F$ be operator spaces.

1. Every bounded linear functional $f$ on $E$ is completely bounded, and $\|f\|_{\mathrm{cb}}=\|f\|$.
1. Every bounded linear map $u$ of $E$ into a commutative C*-algebra is completely bounded, and $\|u\|_{\mathrm{cb}}=\|u\|$.
1. Let $f$ be a bounded linear functional on $E$, and let $b\in F$. The map $x\mapsto f(x)b$ is completely bounded, and its completely
   bounded norm is $\|f\|\,\|b\|$.
:::

:::{prf:proof}
(1) Let $E\subseteq A$. By {prf:ref}`thm-hahn-banach` there is a bounded linear functional $g$ on $A$ that extends $f$, with $\|g\|=\|f\|$.
By {prf:ref}`thm-cb-commutative-range`, $\|g\|_{\mathrm{cb}}=\|g\|$. Since $f_n$ is the restriction of $g_n$ to $M_n(E)$, we have
$\|f\|_{\mathrm{cb}}\leq\|f\|$. The other inequality is {prf:ref}`prop-cb-norm-operator-spaces`(1).

(2) By {prf:ref}`thm-commutative-gelfand-naimark` we may assume that the range is $C_0(X)$ for a locally compact Hausdorff space $X$. The
norm of $M_n(C_0(X))=C_0(X,M_n)$ is the supremum norm ({prf:ref}`ex-matrix-norms`(3)). For $t\in X$ let $f^t(x)=u(x)(t)$. This is a linear
functional on $E$ with $\|f^t\|\leq\|u\|$. For $x\in M_n(E)$ the value of $u_n(x)$ at $t$ is $(f^t)_n(x)$, and its norm is at most
$\|u\|\,\|x\|$ by (1). So $\|u_n\|\leq\|u\|$.

(3) The map is the composition of $f$ with $\mathbb{C}\to F$, $\lambda\mapsto\lambda b$, whose completely bounded norm is $\|b\|$
({prf:ref}`ex-maps-from-scalars`). So its completely bounded norm is at most $\|f\|\,\|b\|$, by (1). The norm of the map is $\|f\|\,\|b\|$.
:::

:::{prf:proposition} Finite-dimensional operator spaces
:label: prop-finite-dimensional-cb

Let $E$ be an operator space of finite dimension with a basis $e_1,\dots,e_d$, and let $e_1^*,\dots,e_d^*$ be the coordinate functionals of
the basis. Then every linear map $u$ of $E$ into an operator space $F$ is completely bounded, and

$$
\|u\|_{\mathrm{cb}}\leq\sum_{i=1}^d\|e_i^*\|\,\|u(e_i)\|.
$$

In particular, every linear bijection between finite-dimensional operator spaces is a complete isomorphism.
:::

:::{prf:proof}
The functionals $e_i^*$ are bounded because $E$ has finite dimension ({prf:ref}`thm-finite-dimensional-norms`). We have
$u(x)=\sum_ie_i^*(x)u(e_i)$. So the claim follows from {prf:ref}`prop-cb-functional`(3) and the triangle inequality for
$\|\cdot\|_{\mathrm{cb}}$.
:::

:::{prf:lemma} Perturbation of a basis
:label: lem-basis-perturbation

Let $E$ be a finite-dimensional linear subspace of a C*-algebra $A$ with a basis $e_1,\dots,e_d$ and the coordinate functionals
$e_1^*,\dots,e_d^*$. Let $f_1,\dots,f_d\in A$ be such that

$$
\theta=\sum_{i=1}^d\|e_i^*\|\,\|e_i-f_i\|<1.
$$

Then $f_1,\dots,f_d$ are linearly independent. Let $F$ be their linear span, and let $T\colon E\to F$ be the linear map with $T(e_i)=f_i$.
Then $\|T\|_{\mathrm{cb}}\leq1+\theta$ and $\|T^{-1}\|_{\mathrm{cb}}\leq(1-\theta)^{-1}$.
:::

:::{prf:proof}
Let $D\colon E\to A$ be the linear map with $D(e_i)=f_i-e_i$. Then $\|D\|_{\mathrm{cb}}\leq\theta$ by {prf:ref}`prop-finite-dimensional-cb`.
For $x\in M_n(E)$ we have $T_n(x)=x+D_n(x)$, and so

$$
(1-\theta)\|x\|\leq\|T_n(x)\|\leq(1+\theta)\|x\|.
$$

For $n=1$ the first inequality shows that $T$ is injective. So $f_1,\dots,f_d$ are linearly independent. The two inequalities are the claims
about the norms.
:::

(sec-columns-rows-and-products)=
## Columns, rows, and products

:::{prf:example} Columns and rows
:label: ex-row-column

Let $n\geq1$, let $C_n\subseteq M_n$ be the linear span of $e_{11},\dots,e_{n1}$, and let $R_n\subseteq M_n$ be the linear span of
$e_{11},\dots,e_{1n}$.

1. Let $k\geq1$ and $a_1,\dots,a_n\in M_k$. Then

   $$
     \Bigl\|\sum_ia_i\otimes e_{i1}\Bigr\|=\Bigl\|\sum_ia_i^*a_i\Bigr\|^{1/2},\qquad
     \Bigl\|\sum_ia_i\otimes e_{1i}\Bigr\|=\Bigl\|\sum_ia_ia_i^*\Bigr\|^{1/2}
   $$

   for the elements $\sum_ia_i\otimes e_{i1}$ of $M_k(C_n)$ and $\sum_ia_i\otimes e_{1i}$ of $M_k(R_n)$. In particular $C_n$ and $R_n$ are
   isometric to the Hilbert space $\mathbb{C}^n$, with $e_{i1}$ and $e_{1i}$ as orthonormal bases.
1. Every linear map $u\colon C_n\to C_n$ and every linear map $u\colon R_n\to R_n$ satisfies $\|u\|_{\mathrm{cb}}=\|u\|$.
1. Let $t\in M_n$. Let $u\colon C_n\to R_n$ and $v\colon R_n\to C_n$ be the linear maps with

   $$
     u(e_{j1})=\sum_it_{ij}e_{1i}\qquad\text{and}\qquad v(e_{1j})=\sum_it_{ij}e_{i1}\qquad\text{for }j\leq n.
   $$

   Then $\|u\|_{\mathrm{cb}}=\|v\|_{\mathrm{cb}}=(\sum_{i,j}|t_{ij}|^2)^{1/2}$.
1. Every linear bijection $u\colon C_n\to R_n$ satisfies $\|u\|_{\mathrm{cb}}\|u^{-1}\|_{\mathrm{cb}}\geq n$. The isometry $\tau\colon
   C_n\to R_n$ with $\tau(e_{i1})=e_{1i}$ satisfies $\|\tau\|_{\mathrm{cb}}=\|\tau^{-1}\|_{\mathrm{cb}}=\sqrt n$. So $C_n$ and $R_n$ are not
   completely isometric for $n\geq2$.
:::

:::{prf:proof}
(1) As an element of $M_n(M_k)$, the matrix $\sum_ia_i\otimes e_{i1}$ has the first column $a_1,\dots,a_n$ and the other entries $0$. So the
first formula is {prf:ref}`ex-matrix-norms`(2), and the second one follows in the same way. The case $k=1$ is the last claim.

(2) Let $u(e_{j1})=\sum_it_{ij}e_{i1}$. By (1) with $k=1$ the norm of $u$ is $\|t\|$. We have $u(x)=tx$ for $x\in C_n$. So $u_k(x)$ is the
product of the diagonal matrix with $k$ entries $t$ and the matrix $x\in M_k(M_n)$, and $\|u_k(x)\|\leq\|t\|\,\|x\|$. For $u\colon R_n\to
R_n$ with $u(e_{1j})=\sum_it_{ij}e_{1i}$ we have $u(x)=xt^{\mathrm{t}}$ with the transpose $t^{\mathrm{t}}$ of $t$. Since
$\|t^{\mathrm{t}}\|=\|t\|=\|u\|$, the claim follows in the same way.

(3) Let $\|t\|_2=(\sum_{i,j}|t_{ij}|^2)^{1/2}$. Let $a_1,\dots,a_n\in M_k$, and let $b_i=\sum_jt_{ij}a_j$. Then

$$
u_k\Bigl(\sum_ja_j\otimes e_{j1}\Bigr)=\sum_ib_i\otimes e_{1i}.
$$

The matrix $b_i$ is the product of the row with the entries $t_{ij}1$, $j\leq n$, and the column with the entries $a_j$. So
$\|b_i\|^2\leq\sum_j|t_{ij}|^2\,\|\sum_ja_j^*a_j\|$, and

$$
\Bigl\|\sum_ib_ib_i^*\Bigr\|\leq\sum_i\|b_i\|^2\leq\|t\|_2^2\,\Bigl\|\sum_ja_j^*a_j\Bigr\|.
$$

By (1) this shows $\|u\|_{\mathrm{cb}}\leq\|t\|_2$. For $k=n$ and $a_j=e_{1j}$ we have $\sum_ja_j^*a_j=\sum_je_{jj}=1$ and
$b_ib_i^*=\sum_j|t_{ij}|^2e_{11}$, so that $\|\sum_ib_ib_i^*\|=\|t\|_2^2$. Hence $\|u\|_{\mathrm{cb}}=\|t\|_2$. For $v$ the argument is the
same with rows and columns exchanged. We have $\|b_i\|^2\leq\sum_j|t_{ij}|^2\,\|\sum_ja_ja_j^*\|$, and the matrices $a_j=e_{j1}$ give
equality.

(4) Let $t$ be the matrix that belongs to $u$ as in (3), and let $s$ be the matrix that belongs to $u^{-1}\colon R_n\to C_n$. Then $st=1$,
and by the Cauchy–Schwarz inequality

$$
n=\operatorname{Tr}(st)=\sum_{i,j}s_{ij}t_{ji}\leq\|s\|_2\|t\|_2=\|u^{-1}\|_{\mathrm{cb}}\|u\|_{\mathrm{cb}}.
$$

For $\tau$ and $\tau^{-1}$ both matrices are the unit matrix, and its norm $\|\cdot\|_2$ is $\sqrt n$. A completely isometric isomorphism
$u$ would satisfy $\|u\|_{\mathrm{cb}}\|u^{-1}\|_{\mathrm{cb}}=1$.
:::

:::{prf:proposition} Products, and sequences modulo null sequences
:label: prop-operator-space-sums

Let $(E_i)_{i\in I}$ be a family of operator spaces with $E_i\subseteq A_i$ for C*-algebras $A_i$. Let $\prod_iE_i$ be the operator space of
the families $x=(x_i)$ in the C*-algebra $\prod_iA_i$ with $x_i\in E_i$ for all $i$, and let $\pi_i\colon\prod_iE_i\to E_i$ be the
projections.

1. For $x\in M_n(\prod_iE_i)$ we have $\|x\|=\sup_i\|(\pi_i)_n(x)\|$. Every family $(x^i)_{i\in I}$ with $x^i\in M_n(E_i)$ and
   $\sup_i\|x^i\|<\infty$ is the family $((\pi_i)_n(x))_{i\in I}$ for a unique $x\in M_n(\prod_iE_i)$.
1. Let $F$ be an operator space, and let $u_i\colon F\to E_i$ be completely bounded maps with $\sup_i\|u_i\|_{\mathrm{cb}}<\infty$. The map
   $u\colon F\to\prod_iE_i$, $u(x)=(u_i(x))_{i\in I}$, satisfies $\|u\|_{\mathrm{cb}}=\sup_i\|u_i\|_{\mathrm{cb}}$. If all $u_i$ are
   complete contractions and one of them is a complete isometry, then $u$ is a complete isometry.
1. Let $q\colon\prod_iA_i\to\prod_iA_i/\bigoplus_iA_i$ be the quotient map. For $x\in M_n(\prod_iE_i)$ we have

   $$
     \|q_n(x)\|=\limsup_{i\in I}\|(\pi_i)_n(x)\|.
   $$
:::

:::{prf:proof}
Let $A=\prod_iA_i$ and $J=\bigoplus_iA_i$. The maps $(\pi_i)_n\colon M_n(A)\to M_n(A_i)$ are $*$-homomorphisms, and so they are
contractions. We get a $*$-homomorphism $\Phi\colon M_n(A)\to\prod_iM_n(A_i)$, $\Phi(x)=((\pi_i)_n(x))_i$. It is injective. It is
surjective, because for $y=(y^i)\in\prod_iM_n(A_i)$ the norms of the entries of $y^i$ are bounded by $\|y\|$
({prf:ref}`prop-operator-space-matrix-norms`(1)). So $\Phi$ is an isometric $*$-isomorphism ({prf:ref}`thm-homomorphisms`). If the
$(\pi_i)_n(x)$ have entries in $E_i$, then $x\in M_n(\prod_iE_i)$. This proves (1).

(2) By (1), $\|u_n(x)\|=\sup_i\|(u_i)_n(x)\|$ for $x\in M_n(F)$. The claims follow by taking suprema.

(3) By {prf:ref}`prop-operator-space-matrix-norms`(1) a family of matrices belongs to $\bigoplus_iM_n(A_i)$ if and only if the families of
its entries belong to $J$. So $\Phi$ maps $M_n(J)$ onto $\bigoplus_iM_n(A_i)$. By {prf:ref}`prop-matrix-homomorphisms`(2), $M_n(A/J)$ is the
quotient of $M_n(A)$ by $M_n(J)$. Hence $\|q_n(x)\|$ is the norm of the class of $\Phi(x)$ in $\prod_iM_n(A_i)/\bigoplus_iM_n(A_i)$, and the
claim is {prf:ref}`thm-product-modulo-sum`(2).
:::

For a finite family we write $E_1\oplus\dots\oplus E_r$ for the product. The norm of a matrix over it is the maximum of the norms of the $r$
components. By (2) the map $E\to E\oplus F$, $x\mapsto(x,u(x))$, is a complete isometry for every complete contraction $u\colon E\to F$.
Also the embeddings of the summands into $E\oplus F$ are complete isometries.

In (3) the kernel of $q$ on $\prod_iE_i$ is the set of the families in $\prod_iE_i$ that belong to $\bigoplus_iA_i$. So (3) describes an
operator space, whose elements are the bounded families in the spaces $E_i$ modulo the null families. For a sequence $(E_i)_{i\geq1}$ and
linear maps $u^{i}\colon F\to E_i$ with $\sup_i\|u^i\|_{\mathrm{cb}}<\infty$ and $\lim_i\|(u^{i})_n(x)\|=\|x\|$ for all $n$ and all $x\in
M_n(F)$, the map $x\mapsto q((u^{i}(x))_i)$ is a complete isometry.

(sec-operator-spaces-maps-into-matrix-algebras)=
## Maps into matrix algebras

:::{prf:lemma} Compressions to finite dimension
:label: lem-matrix-compressions

Let $E$ be an operator space, let $x\in M_n(E)$, and let $\varepsilon>0$. There are $k$ with $1\leq k\leq2n$ and a complete contraction
$v\colon E\to M_k$ with

$$
\|v_n(x)\|\geq\|x\|-\varepsilon.
$$

If $E\subseteq B(H)$ for a Hilbert space $H\neq0$, then we can choose $v(y)=w^*yw$ with an isometry $w\colon\mathbb{C}^k\to H$. Hence
$\|x\|$ is the supremum of the numbers $\|v_n(x)\|$ over all $k\geq1$ and all complete contractions $v\colon E\to M_k$.
:::

:::{prf:proof}
Let $E\subseteq B(H)$ with $H\neq0$. There are unit vectors $\xi,\zeta\in H^n$ with $|\langle x\xi,\zeta\rangle|\geq\|x\|-\varepsilon$
({prf:ref}`lem-operator-norm-inner`). The $2n$ coordinates of $\xi$ and $\zeta$ span a subspace $G$ of $H$ with a dimension $k$ between $1$
and $2n$. Let $w\colon\mathbb{C}^k\to H$ be an isometry with the range $G$, and let $v(y)=w^*yw\in B(\mathbb{C}^k)=M_k$ for $y\in E$. For
$m\geq1$ let $w^{(m)}\colon(\mathbb{C}^k)^m\to H^m$ be the isometry that applies $w$ to every coordinate. Then $v_m(y)=(w^{(m)})^*yw^{(m)}$
for $y\in M_m(E)$. So $v$ is a complete contraction. There are unit vectors $\xi',\zeta'\in(\mathbb{C}^k)^n$ with $\xi=w^{(n)}\xi'$ and
$\zeta=w^{(n)}\zeta'$. So $|\langle v_n(x)\xi',\zeta'\rangle|=|\langle x\xi,\zeta\rangle|\geq\|x\|-\varepsilon$.
:::

By this lemma and {prf:ref}`prop-operator-space-sums`(2), the complete contractions of $E$ into matrix algebras give together a complete
isometry of $E$ into a product of matrix algebras.

:::{prf:theorem} Smith's lemma for operator spaces
:label: thm-smith-operator-spaces

Let $E$ be an operator space, let $m\geq1$, let $X$ be a locally compact Hausdorff space, and let $C_0(X,M_m)$ be the C*-algebra of the
continuous functions $X\to M_m$ that vanish at infinity ({prf:ref}`ex-matrix-norms`(3)). Every bounded linear map $u\colon E\to M_m$ and
every bounded linear map $u\colon E\to C_0(X,M_m)$ is completely bounded, with

$$
\|u_k\|\leq\|u_m\|\text{ for all }k\geq1\qquad\text{and}\qquad\|u\|_{\mathrm{cb}}=\|u_m\|.
$$
:::

:::{prf:proof}
If $k\leq m$, then $\|u_k\|\leq\|u_m\|$ by {prf:ref}`prop-cb-norm-operator-spaces`(1). So let $k>m$, and let $x\in M_k(E)$.

First let $u\colon E\to M_m$. The matrix $u_k(x)$ acts on $(\mathbb{C}^m)^k$. Let $\xi=(\xi_1,\dots,\xi_k)$ and
$\zeta=(\zeta_1,\dots,\zeta_k)$ be unit vectors in this space. For $r\leq m$ let $\xi^r\in\mathbb{C}^k$ be the vector of the $r$-th
coordinates of $\xi_1,\dots,\xi_k$. By {prf:ref}`lem-vectors-few-coordinates`, applied to $\xi^1,\dots,\xi^m$, there are a matrix $w\in
M_{k,m}$ with $w^*w=1$ and a vector $\eta=(\eta_1,\dots,\eta_m)\in(\mathbb{C}^m)^m$ of norm $1$ with $\xi_j=\sum_{p\leq m}w_{jp}\eta_p$ for
all $j\leq k$. In the same way there are $v\in M_{k,m}$ with $v^*v=1$ and a unit vector $\theta\in(\mathbb{C}^m)^m$ with
$\zeta_i=\sum_{q\leq m}v_{iq}\theta_q$ for all $i\leq k$. Then

$$
\begin{aligned}
\langle u_k(x)\xi,\zeta\rangle&=\sum_{i,j\leq k}\langle u(x_{ij})\xi_j,\zeta_i\rangle\\
&=\sum_{p,q\leq m}\Bigl\langle u\Bigl(\sum_{i,j\leq k}\overline{v_{iq}}\,x_{ij}\,w_{jp}\Bigr)\eta_p,\theta_q\Bigr\rangle\\
&=\langle u_m(v^*xw)\eta,\theta\rangle.
\end{aligned}
$$

By {prf:ref}`prop-operator-space-matrix-norms`(2), $\|v^*xw\|\leq\|x\|$. So $|\langle u_k(x)\xi,\zeta\rangle|\leq\|u_m\|\,\|x\|$ for all
unit vectors $\xi$ and $\zeta$, and $\|u_k(x)\|\leq\|u_m\|\,\|x\|$ ({prf:ref}`lem-operator-norm-inner`).

Now let $u\colon E\to C_0(X,M_m)$. For $t\in X$ let $\delta_t\colon C_0(X,M_m)\to M_m$ be the evaluation at $t$. The $*$-homomorphisms
$(\delta_t)_k$ of $M_k(C_0(X,M_m))$ separate the points, and so $\|y\|=\sup_t\|(\delta_t)_k(y)\|$ for $y\in M_k(C_0(X,M_m))$ by
{prf:ref}`prop-product-cstar-universal`. The first part, applied to the maps $\delta_tu$, gives

$$
\|u_k(x)\|=\sup_{t\in X}\|(\delta_tu)_k(x)\|\leq\sup_{t\in X}\|(\delta_tu)_m\|\,\|x\|\leq\|u_m\|\,\|x\|.
$$
:::

For a C*-algebra $E$ and a map into $M_m$ this is {prf:ref}`thm-smith-completely-bounded`. If $X$ is compact, the C*-algebra $C_0(X,M_m)$ is
the algebra $C(X,M_m)$ of all continuous functions. No number smaller than $m$ is enough for all maps into $M_m$: for the transposition
$\tau$ of $M_m$ and $k<m$ we have $\|\tau_k\|\leq k<m=\|\tau_m\|$, as is shown after {prf:ref}`thm-smith-completely-bounded`.

(sec-operator-space-duals)=
## Dual spaces and the minimal tensor norm

:::{prf:definition} Dual of an operator space
:label: def-operator-space-dual

Let $E$ be an operator space, and let $E^*$ be its dual Banach space. Let $\Lambda$ be the set of the pairs $(k,x)$ with $k\geq1$ and $x\in
M_k(E)$ with $\|x\|\leq1$. For $f\in E^*$ and $(k,x)\in\Lambda$ we have $f_k(x)=[f(x_{pq})]\in M_k$ and $\|f_k(x)\|\leq\|f\|$, by
{prf:ref}`prop-cb-functional`(1). So

$$
\iota\colon E^*\to\prod_{(k,x)\in\Lambda}M_k,\qquad\iota(f)=\bigl(f_k(x)\bigr)_{(k,x)\in\Lambda},
$$

is a well-defined linear map into a C*-algebra. The pairs with $k=1$ show that $\iota$ is isometric. The *dual operator space* of $E$ is
$E^*$ with the matrix norms for which $\iota$ is a complete isometry ({prf:ref}`def-operator-space`).
:::

A matrix $f=[f_{ij}]\in M_n(E^*)$ is the same as a bounded linear map $E\to M_n$. We write $u_f\colon E\to M_n$ for the map
$u_f(x)=[f_{ij}(x)]$. The next proposition says that the norm of $f$ is the completely bounded norm of $u_f$.

:::{prf:proposition} Rules for the dual
:label: prop-operator-space-dual

Let $E$ and $F$ be operator spaces.

1. For every $n\geq1$ the map $f\mapsto u_f$ is a linear isometry of $M_n(E^*)$ onto $CB(E,M_n)$.
1. Let $u\in CB(E,F)$. The adjoint $u^*\colon F^*\to E^*$, $u^*(g)=g\circ u$, is completely bounded, and
   $\|u^*\|_{\mathrm{cb}}=\|u\|_{\mathrm{cb}}$.
1. The canonical embedding $J\colon E\to E^{**}$, $J(x)(f)=f(x)$, is a complete isometry. If $E$ has finite dimension, it is a completely
   isometric isomorphism.
:::

:::{prf:proof}
(1) Every bounded linear map $E\to M_n$ is completely bounded by {prf:ref}`thm-smith-operator-spaces`, and it is $u_f$ for the matrix $f$ of
its entries. Let $f\in M_n(E^*)$. By {prf:ref}`def-operator-space-dual` and {prf:ref}`prop-operator-space-sums`(1),

$$
\begin{aligned}
\|f\|&=\sup_{(k,x)\in\Lambda}\bigl\|\bigl[[f_{ij}(x_{pq})]_{p,q}\bigr]_{i,j}\bigr\|_{M_n(M_k)}\\
&=\sup_{(k,x)\in\Lambda}\bigl\|\bigl[[f_{ij}(x_{pq})]_{i,j}\bigr]_{p,q}\bigr\|_{M_k(M_n)}\\
&=\sup_{(k,x)\in\Lambda}\|(u_f)_k(x)\|=\|u_f\|_{\mathrm{cb}}.
\end{aligned}
$$

(2) For $g\in M_n(F^*)$ the matrix $(u^*)_n(g)$ has the entries $g_{ij}\circ u$, and so $u_{(u^*)_n(g)}=u_g\circ u$. By (1),

$$
\|(u^*)_n(g)\|=\|u_gu\|_{\mathrm{cb}}\leq\|u_g\|_{\mathrm{cb}}\|u\|_{\mathrm{cb}}=\|g\|\,\|u\|_{\mathrm{cb}}.
$$

Hence $\|u^*\|_{\mathrm{cb}}\leq\|u\|_{\mathrm{cb}}$. Conversely let $x\in M_k(E)$, and let $v\colon F\to M_n$ be a complete contraction. By
(1) there is $g\in M_n(F^*)$ with $\|g\|\leq1$ and $v=u_g$. Then $\|vu\|_{\mathrm{cb}}=\|(u^*)_n(g)\|\leq\|u^*\|_{\mathrm{cb}}$, and so
$\|v_k(u_k(x))\|\leq\|u^*\|_{\mathrm{cb}}\|x\|$. The supremum over all $n$ and $v$ is $\|u_k(x)\|$, by {prf:ref}`lem-matrix-compressions`.
So $\|u\|_{\mathrm{cb}}\leq\|u^*\|_{\mathrm{cb}}$.

(3) Let $x\in M_k(E)$. By (1) for the operator space $E^*$, the norm of $J_k(x)\in M_k(E^{**})$ is the completely bounded norm of the map
$E^*\to M_k$, $f\mapsto[f(x_{pq})]$. This is the supremum of the norms of

$$
\bigl[[f_{ij}(x_{pq})]_{p,q}\bigr]_{i,j}\in M_n(M_k)
$$

over all $n\geq1$ and all $f\in M_n(E^*)$ with $\|f\|\leq1$. The norm of this matrix is $\|(u_f)_k(x)\|$. By (1) the maps $u_f$ are all the
complete contractions $E\to M_n$. So $\|J_k(x)\|=\|x\|$ by {prf:ref}`lem-matrix-compressions`. If $E$ has finite dimension, then all linear
functionals on $E$ and on $E^*$ are bounded ({prf:ref}`thm-finite-dimensional-norms`). So $E$ and $E^{**}$ have the same dimension, and $J$
is surjective.
:::

:::{prf:example} The dual of a column and of a row
:label: ex-dual-of-column

Let $\gamma_1,\dots,\gamma_n$ be the basis of $(C_n)^*$ that is dual to $e_{11},\dots,e_{n1}$, and let $\rho_1,\dots,\rho_n$ be the basis of
$(R_n)^*$ that is dual to $e_{11},\dots,e_{1n}$. The linear maps

$$
(C_n)^*\to R_n,\quad\gamma_i\mapsto e_{1i},\qquad\text{and}\qquad(R_n)^*\to C_n,\quad\rho_i\mapsto e_{i1},
$$

are completely isometric isomorphisms.
:::

:::{prf:proof}
Let $a_1,\dots,a_n\in M_k$, and let $f=\sum_ia_i\otimes\gamma_i\in M_k((C_n)^*)$. Then $u_f(e_{i1})=a_i$. By
{prf:ref}`prop-operator-space-dual`(1) and {prf:ref}`ex-row-column`(1) we have to show that
$\|u_f\|_{\mathrm{cb}}=\|\sum_ia_ia_i^*\|^{1/2}$. Let $b_1,\dots,b_n\in M_m$, and let $y=\sum_ib_i\otimes e_{i1}\in M_m(C_n)$. Then

$$
(u_f)_m(y)=\sum_ib_i\otimes a_i=\sum_i(1\otimes a_i)(b_i\otimes1)\in M_m(M_k).
$$

This is the product of a row and a column. So

$$
\|(u_f)_m(y)\|\leq\Bigl\|\sum_ia_ia_i^*\Bigr\|^{1/2}\Bigl\|\sum_ib_i^*b_i\Bigr\|^{1/2}=\Bigl\|\sum_ia_ia_i^*\Bigr\|^{1/2}\|y\|.
$$

For $m=n$ and $b_i=e_{1i}$ we have $\|y\|=1$, and $\sum_ie_{1i}\otimes a_i$ is the matrix with the first row $a_1,\dots,a_n$ and the other
entries $0$. Its norm is $\|\sum_ia_ia_i^*\|^{1/2}$. This proves the first claim.

For $f=\sum_ia_i\otimes\rho_i$ and $y=\sum_ib_i\otimes e_{1i}\in M_m(R_n)$ we write $(u_f)_m(y)=\sum_i(b_i\otimes1)(1\otimes a_i)$ and get
$\|(u_f)_m(y)\|\leq\|\sum_ib_ib_i^*\|^{1/2}\|\sum_ia_i^*a_i\|^{1/2}$. The matrices $b_i=e_{i1}\in M_n$ give equality.
:::

:::{prf:definition} Minimal tensor norm
:label: def-minimal-tensor-operator-spaces

Let $E\subseteq A$ and $F\subseteq B$ be operator spaces in C*-algebras. The *minimal tensor norm* $\|\cdot\|_{\min}$ on the algebraic
tensor product $E\odot F$ is the norm that $E\odot F$ has as a subspace of the minimal tensor product $A\otimes_{\min}B$. With this norm and
with the matrix norms of $A\otimes_{\min}B$, the space $E\odot F$ is an operator space. Its closure in $A\otimes_{\min}B$ is a completion of
it, and it is denoted by $E\otimes_{\min}F$. If $A\subseteq B(H)$ and $B\subseteq B(K)$, then $\|z\|_{\min}$ is the norm of $z$ as an
operator on $H\otimes K$.
:::

For instance, $a\otimes x\mapsto a\otimes x$ identifies $M_k\odot E$ with $M_k(E)$, with the same norm, since $\mathbb{C}^k\otimes H=H^k$.
The exchange of the factors is a complete isometry of $E\odot F$ onto $F\odot E$. The matrices over $A\otimes_{\min}B$ act on $(H\otimes
K)^n=H^n\otimes K$, and so

$$
M_n(E\odot F)=M_n(E)\odot F
$$ (eq-matrices-over-tensor-product)

with the same norm. By (1) of the next proposition, the minimal tensor norm depends only on the matrix norms of $E$ and $F$, and not on the
C*-algebras $A$ and $B$. By {eq}`eq-matrices-over-tensor-product` the same is true for the matrix norms of $E\odot F$.

:::{prf:proposition} Minimal tensor norm and completely bounded maps
:label: prop-minimal-tensor-cb

Let $E$ and $F$ be operator spaces.

1. Let $z=\sum_jx_j\otimes y_j\in E\odot F$. Then $\|z\|_{\min}$ is the supremum of the norms of the matrices $\sum_jv(y_j)\otimes x_j\in
   M_k(E)$ over all $k\geq1$ and all complete contractions $v\colon F\to M_k$.
1. Let $z=\sum_jf_j\otimes y_j\in E^*\odot F$, and let $T_z\colon E\to F$ be the map $T_z(x)=\sum_jf_j(x)y_j$. Then
   $\|z\|_{\min}=\|T_z\|_{\mathrm{cb}}$.
1. Let $u\colon E\to E'$ and $v\colon F\to F'$ be completely bounded maps into operator spaces. Then the map $u\otimes v\colon E\odot F\to
   E'\odot F'$ is completely bounded for the minimal tensor norms, and $\|u\otimes
   v\|_{\mathrm{cb}}\leq\|u\|_{\mathrm{cb}}\|v\|_{\mathrm{cb}}$. If $u$ and $v$ are complete isometries, then so is $u\otimes v$.
:::

:::{prf:proof}
Let $E\subseteq B(H)$ and $F\subseteq B(K)$. We may assume that $H$ and $K$ are not $0$.

(1) For a linear map $v\colon F\to M_k$ let $z_v=\sum_jv(y_j)\otimes x_j\in M_k(E)$. This does not depend on the way in which $z$ is written
as a sum. Let $v$ be a complete contraction. Let $s\colon\mathbb{C}^m\to H$ be an isometry, and let $\sigma(x)=s^*xs$ for $x\in E$. The
operator $(s\otimes1)^*z(s\otimes1)$ on $\mathbb{C}^m\otimes K=K^m$ is the matrix $y'=\sum_j\sigma(x_j)\otimes y_j\in M_m(F)$, and so
$\|y'\|\leq\|z\|_{\min}$. The matrix $v_m(y')=\sum_j\sigma(x_j)\otimes v(y_j)\in M_m(M_k)$ has the same norm as
$\sigma_k(z_v)=\sum_jv(y_j)\otimes\sigma(x_j)\in M_k(M_m)$. Hence $\|\sigma_k(z_v)\|\leq\|z\|_{\min}$. By
{prf:ref}`lem-matrix-compressions`, applied to $z_v\in M_k(E)$, the supremum of $\|\sigma_k(z_v)\|$ over all $m$ and $s$ is $\|z_v\|$. So
$\|z_v\|\leq\|z\|_{\min}$.

Conversely let $\varepsilon>0$. The finite sums of elementary tensors are dense in $H\otimes K$. So by {prf:ref}`lem-operator-norm-inner`
there are unit vectors $\xi,\zeta$ in the algebraic tensor product $H\odot K$ with $|\langle
z\xi,\zeta\rangle|\geq\|z\|_{\min}-\varepsilon$. There is a subspace $L\neq0$ of $K$ of finite dimension $k$ with $\xi,\zeta\in H\otimes L$.
Let $t\colon\mathbb{C}^k\to K$ be an isometry with the range $L$, and let $v(y)=t^*yt$ for $y\in F$. This is a complete contraction, and
$(1\otimes t)^*z(1\otimes t)$ is the operator on $H\otimes\mathbb{C}^k=H^k$ that belongs to $z_v$. So $\|z_v\|\geq|\langle
z\xi,\zeta\rangle|\geq\|z\|_{\min}-\varepsilon$.

(2) Let $v\colon F\to M_k$ be a complete contraction. The matrix $\sum_jv(y_j)\otimes f_j\in M_k(E^*)$ belongs to the map
$x\mapsto\sum_jf_j(x)v(y_j)$ of $E$ into $M_k$, and this is the map $vT_z$. So its norm is $\|vT_z\|_{\mathrm{cb}}$ by
{prf:ref}`prop-operator-space-dual`(1). By (1),

$$
\|z\|_{\min}=\sup_v\|vT_z\|_{\mathrm{cb}}=\sup_{n,x}\,\sup_v\|v_n((T_z)_n(x))\|=\sup_{n,x}\|(T_z)_n(x)\|=\|T_z\|_{\mathrm{cb}},
$$

where $n\geq1$, $x\in M_n(E)$ with $\|x\|\leq1$, and $v$ runs through the complete contractions of $F$ into matrix algebras. The third
equation is {prf:ref}`lem-matrix-compressions`.

(3) We show first that

$$
\|(u\otimes v)(z)\|_{\min}\leq\|u\|_{\mathrm{cb}}\|v\|_{\mathrm{cb}}\|z\|_{\min}\qquad\text{for all }z\in E\odot F.
$$ (eq-tensor-product-of-maps)

The map $u\otimes v$ is the composition of $\mathrm{id}\otimes v$ and $u\otimes\mathrm{id}$. By the exchange of the factors it is enough to
consider $\mathrm{id}\otimes v$. Let $c=\|v\|_{\mathrm{cb}}$. If $c=0$, then $v=0$. Let $c>0$. If $w\colon F'\to M_k$ is a complete
contraction, then so is $c^{-1}wv\colon F\to M_k$. So (1) for $(\mathrm{id}\otimes v)(z)$ and for $z$ gives $\|(\mathrm{id}\otimes
v)(z)\|_{\min}\leq c\,\|z\|_{\min}$. This proves {eq}`eq-tensor-product-of-maps`.

By {prf:ref}`prop-operator-space-matrix-norms`(4) the map $(u_n)_k$ is $u_{nk}$, up to the order of the indices. So
$\|u_n\|_{\mathrm{cb}}\leq\|u\|_{\mathrm{cb}}$. By {eq}`eq-matrices-over-tensor-product` we have $(u\otimes v)_n=u_n\otimes v$, and
{eq}`eq-tensor-product-of-maps` for $u_n$ and $v$ gives $\|(u\otimes v)_n\|\leq\|u\|_{\mathrm{cb}}\|v\|_{\mathrm{cb}}$. If $u$ and $v$ are
complete isometries, we apply this also to their inverses, which are complete contractions of $u(E)$ onto $E$ and of $v(F)$ onto $F$. The
matrix norms of $u(E)\odot v(F)$ are those that it has as a subspace of $E'\odot F'$.
:::

(sec-operator-systems)=
## Operator systems

:::{prf:definition} Operator systems and completely positive maps
:label: def-operator-system

An *operator system* is a linear subspace $S$ of a C*-algebra $A$ with unit $1\neq0$ such that $1\in S$ and $x^*\in S$ for all $x\in S$. It
is an operator space. For $n\geq1$ the space $M_n(S)$ is an operator system in $M_n(A)$. An element of $M_n(S)$ is *positive* if it is a
positive element of $M_n(A)$.

Let $S$ and $T$ be operator systems, and let $u\colon S\to T$ be a linear map. The map $u$ is *positive* if it maps positive elements to
positive elements, *completely positive* if $u_n$ is positive for every $n\geq1$, and *unital* if $u(1)=1$. A *unital complete order
isomorphism* is a unital bijective linear map $u\colon S\to T$ such that $u$ and $u^{-1}$ are completely positive.
:::

If $S$ and $T$ are C*-algebras with units, the completely positive maps are those of {prf:ref}`def-completely-positive`. If $\varphi\colon
A\to B$ is an injective $*$-homomorphism, then $x\in M_n(A)$ is positive if and only if $\varphi_n(x)$ is positive
({prf:ref}`prop-matrix-homomorphisms` and {prf:ref}`prop-homomorphism-order`). So the positive elements of $M_n(S)$ do not change if we
embed $A$ into a larger C*-algebra. In particular, we may assume that $A=B(H)$ and $1=1_H$. Indeed, let $\pi\colon A\to B(H)$ be an
injective $*$-homomorphism ({prf:ref}`thm-gelfand-naimark`). Then $\pi(1)$ is a projection with $\pi(x)=\pi(1)\pi(x)\pi(1)$ for all $x\in
A$, and we replace $H$ by the range of $\pi(1)$, which is not $0$. If $A=B(H)$, then $x\in M_n(S)$ is positive if and only if $\langle
x\xi,\xi\rangle\geq0$ for all $\xi\in H^n$.

If $S_i\subseteq A_i$ are operator systems for $i$ in a non-empty set $I$, then $\prod_iS_i$ is an operator system in $\prod_iA_i$. A matrix
$x\in M_n(\prod_iS_i)$ is positive if and only if $(\pi_i)_n(x)$ is positive for every $i\in I$. Indeed, $M_n(\prod_iA_i)$ is $*$-isomorphic
to $\prod_iM_n(A_i)$ by the maps $(\pi_i)_n$ (see also the proof of {prf:ref}`prop-operator-space-sums`), and an element of a product of
C*-algebras is positive if and only if all its components are positive ({prf:ref}`prop-product-functional-calculus`).

:::{prf:proposition} Order and norm of an operator system
:label: prop-operator-system-order

Let $S$ be an operator system in $A$.

1. Every element of $S$ is a linear combination of four positive elements of $S$. Hence every positive linear map $u\colon S\to T$ into an
   operator system satisfies $u(x^*)=u(x)^*$ for all $x\in S$.
1. Let $x\in M_n(S)$. Then $\|x\|\leq1$ if and only if the matrix

   $$
     \begin{pmatrix}1&x\\x^*&1\end{pmatrix}
   $$

   is a positive element of $M_2(M_n(S))=M_{2n}(S)$.
1. Let $x\in M_n(S)$. Then $x$ is positive if and only if $v_n(x)$ is positive for all $k\leq n$ and all unital completely positive maps
   $v\colon S\to M_k$.
:::

:::{prf:proof}
(1) Every $x\in S$ is $x_1+ix_2$ with the self-adjoint elements $x_1=\frac12(x+x^*)$ and $x_2=\frac1{2i}(x-x^*)$ of $S$. If $x\in S$ is
self-adjoint, then $x=(\|x\|1+x)-\|x\|1$ is a difference of two positive elements of $S$ ({prf:ref}`cor-spectral-bounds`). A positive map
$u$ has self-adjoint values at positive elements, and so at self-adjoint elements. Hence $u(x_1+ix_2)^*=u(x_1)-iu(x_2)=u((x_1+ix_2)^*)$.

(2) This is the last statement of {prf:ref}`prop-two-by-two-positive` for the C*-algebra $M_n(A)$.

(3) If $x$ is positive, then so is $v_n(x)$. Conversely let $A\subseteq B(H)$ with $1=1_H$, let $v_n(x)$ be positive for all $k$ and $v$ as
in the statement, and let $\xi\in H^n$ be a unit vector. The coordinates of $\xi$ span a subspace of $H$ with a dimension $k$ between $1$
and $n$. Let $w\colon\mathbb{C}^k\to H$ be an isometry onto this subspace, and let $v(y)=w^*yw$ for $y\in S$. The map $v$ is unital, and it
is completely positive by {prf:ref}`ex-completely-positive`. As in the proof of {prf:ref}`lem-matrix-compressions` there is
$\xi'\in(\mathbb{C}^k)^n$ with $\langle x\xi,\xi\rangle=\langle v_n(x)\xi',\xi'\rangle\geq0$. So $x$ is a positive operator
({prf:ref}`prop-hilbert-positive-operators`(1) and {prf:ref}`prop-positive-spectrum`(2)).
:::

By (2) the positive elements of all the spaces $M_n(S)$ determine the norms of these spaces. Conversely, by the next proposition the norms
and the unit determine the positive elements.

:::{prf:proposition} Unital complete contractions on operator systems
:label: prop-unital-complete-contraction

Let $S$ and $T$ be operator systems, and let $u\colon S\to T$ be a linear map.

1. If $u$ is completely positive, then $\|u_n\|=\|u(1)\|$ for all $n\geq1$. In particular $\|u\|_{\mathrm{cb}}=\|u\|=\|u(1)\|$.
1. Let $u(1)=1$. Then $u$ is completely positive if and only if $u$ is a complete contraction.
1. Let $u(1)=1$. Then $u$ is a complete isometry if and only if $u$ is a unital complete order isomorphism of $S$ onto the operator system
   $u(S)$.
:::

:::{prf:proof}
Let $S\subseteq A$ and $T\subseteq B$, where $A$ and $B$ are C*-algebras with unit.

(1) Let $x\in M_n(S)$ with $\|x\|\leq1$, let $y=u_n(x)$, and let $b\in M_n(B)$ be the diagonal matrix with the entries $u(1)$. By
{prf:ref}`prop-operator-system-order` the matrix $\begin{pmatrix}1&x\\x^*&1\end{pmatrix}$ is positive and $u_n(x^*)=y^*$. Since $u_{2n}$ is
positive, $\begin{pmatrix}b&y\\y^*&b\end{pmatrix}\geq0$. Let $c>\|u(1)\|=\|b\|$. Then $c1-b\geq0$ ({prf:ref}`cor-spectral-bounds`). Since
sums of positive elements are positive ({prf:ref}`cor-positive-cone`), we get

$$
\begin{pmatrix}c1&y\\y^*&c1\end{pmatrix}=\begin{pmatrix}b&y\\y^*&b\end{pmatrix}+\begin{pmatrix}c1-b&0\\0&c1-b\end{pmatrix}\geq0.
$$

We divide by $c$, and {prf:ref}`prop-two-by-two-positive` gives $\|y\|\leq c$. Hence $\|u_n\|\leq\|u(1)\|$. The matrix with $1$ at the place
$(1,1)$ and $0$ elsewhere shows that $\|u_n\|\geq\|u(1)\|$.

(2) If $u$ is completely positive, then $\|u\|_{\mathrm{cb}}=\|1\|=1$ by (1). Conversely let $\|u\|_{\mathrm{cb}}\leq1$. For every $n$ the
map $u_n\colon M_n(S)\to M_n(T)$ between operator systems is unital with $\|u_n\|\leq1$. So it is enough to prove that a unital linear map
$u$ with $\|u\|\leq1$ is positive.

Let $B\subseteq B(K)$ with $1=1_K$, let $a\in S$ be positive, and let $\eta\in K$ be a unit vector. The linear functional $f(x)=\langle
u(x)\eta,\eta\rangle$ on $S$ satisfies $\|f\|\leq1$ and $f(1)=1$. By {prf:ref}`thm-hahn-banach` it has an extension to a linear functional
$g$ on $A$ with $\|g\|=1=g(1)$. By {prf:ref}`cor-positive-functional-norm`(1), $g$ is positive. So $\langle u(a)\eta,\eta\rangle=g(a)\geq0$
for all unit vectors $\eta$, and $u(a)$ is positive ({prf:ref}`prop-hilbert-positive-operators`(1) and
{prf:ref}`prop-positive-spectrum`(2)).

(3) Let $u$ be a complete isometry. By (2) it is completely positive. By {prf:ref}`prop-operator-system-order`(1) the subspace $u(S)$ is
closed under the adjoint, and so it is an operator system. The inverse $u(S)\to S$ is a unital complete contraction, and it is completely
positive by (2). Conversely let $u\colon S\to u(S)$ be a unital complete order isomorphism. By (1) both $u$ and its inverse are complete
contractions. So $u$ is a complete isometry.
:::

A unital contraction is positive by this proof, but it need not be completely positive. An example is the transposition of $M_n$ for
$n\geq2$, whose completely bounded norm is $n$ ({prf:ref}`ex-transpose-cb-norm`). The extension of completely positive maps from an operator
system to the C*-algebra is {prf:ref}`thm-arveson-extension`. The extension of completely bounded maps from operator spaces is on
[](#sec-factorisation-of-completely-bounded-maps).

(sec-ruans-theorem)=
## Ruan's theorem and quotients

:::{prf:theorem} Ruan's theorem
:label: thm-ruan

Let $V$ be a linear space, and let $\|\cdot\|_n$ be a norm on $M_n(V)$ for every $n\geq1$. The following conditions are equivalent.

1. There are a Hilbert space $H$ and a linear map $J\colon V\to B(H)$ with $\|J_n(x)\|=\|x\|_n$ for all $n\geq1$ and $x\in M_n(V)$. In other
   words, $V$ is an operator space with the matrix norms $\|\cdot\|_n$.
1. For all $n,m,k\geq1$, $x\in M_n(V)$, $y\in M_m(V)$, $\alpha\in M_{k,n}$, and $\beta\in M_{n,k}$ we have

   $$
   \begin{aligned}
   \|x\oplus y\|_{n+m}&\leq\max\{\|x\|_n,\|y\|_m\},
   \end{aligned}
   $$ (eq-ruan-sums)

   $$
   \begin{aligned}
   \|\alpha x\beta\|_k&\leq\|\alpha\|\,\|x\|_n\|\beta\|.
   \end{aligned}
   $$ (eq-ruan-products)
:::

:::{prf:proof}
(1) implies (2) by {prf:ref}`prop-operator-space-matrix-norms`(2) and (3). Let (2) hold. The main step is the following claim.

*Claim.* Let $n\geq1$, and let $F$ be a linear functional on $M_n(V)$ with $|F(x)|\leq\|x\|_n$ for all $x$. There is a linear map
$\varphi\colon V\to M_n$ with $\|\varphi_k(x)\|\leq\|x\|_k$ for all $k\geq1$ and $x\in M_k(V)$, and with $|F(x)|\leq\|\varphi_n(x)\|$ for
all $x\in M_n(V)$.

*Step 1.* Let $D$ be the set of the positive matrices $P\in M_n$ with $\operatorname{Tr}P=1$. It is a compact convex set. For $k\geq1$,
$\alpha\in M_{n,k}$, $\beta\in M_{k,n}$, and $x\in M_k(V)$ with $\|x\|_k\leq1$ let $h_{\alpha,x,\beta}\colon D\times D\to\mathbb{R}$ be the
function

$$
h_{\alpha,x,\beta}(P,Q)=\operatorname{Tr}(P\alpha\alpha^*)+\operatorname{Tr}(Q\beta^*\beta)-2\operatorname{Re}F(\alpha x\beta).
$$

It is continuous, and it is the restriction of a real affine function. Let $\mathcal{H}$ be the set of all these functions. The set
$\mathcal{H}$ is closed under sums. Indeed, let $\alpha'$, $x'$, and $\beta'$ belong to another function, with $k'$ in place of $k$, and let

$$
\alpha''=\begin{pmatrix}\alpha&\alpha'\end{pmatrix},\qquad x''=x\oplus x',\qquad\beta''=\begin{pmatrix}\beta\\\beta'\end{pmatrix}.
$$

Then $\|x''\|_{k+k'}\leq1$ by {eq}`eq-ruan-sums`, and $\alpha''x''\beta''=\alpha x\beta+\alpha'x'\beta'$,
$\alpha''\alpha''^*=\alpha\alpha^*+\alpha'\alpha'^*$, and $\beta''^*\beta''=\beta^*\beta+\beta'^*\beta'$. So
$h_{\alpha'',x'',\beta''}=h_{\alpha,x,\beta}+h_{\alpha',x',\beta'}$. For $r\geq0$ we have $rh_{\alpha,x,\beta}=h_{\sqrt r\alpha,x,\sqrt
r\beta}$.

Every $h=h_{\alpha,x,\beta}\in\mathcal{H}$ has a value $h(P,Q)\geq0$. Indeed, let $P$ be the orthogonal projection onto the line of an
eigenvector of $\alpha\alpha^*$ for the largest eigenvalue $\|\alpha\|^2$, and let $Q$ be such a projection for $\beta^*\beta$
({prf:ref}`thm-finite-dimensional-spectral-theorem`). By {eq}`eq-ruan-products`, $|F(\alpha x\beta)|\leq\|\alpha
x\beta\|_n\leq\|\alpha\|\,\|\beta\|$. So

$$
h(P,Q)\geq\|\alpha\|^2+\|\beta\|^2-2\|\alpha\|\,\|\beta\|\geq0.
$$

*Step 2.* There is a point $(P,Q)\in D\times D$ with $h(P,Q)\geq0$ for all $h\in\mathcal{H}$. The sets $\{h\geq0\}$ are closed in the
compact space $D\times D$. So it is enough to find such a point for finitely many functions $h_1,\dots,h_r\in\mathcal{H}$. Suppose that
there is none. The set $C=\{(h_1(P,Q),\dots,h_r(P,Q)):(P,Q)\in D\times D\}$ is a compact convex subset of $\mathbb{R}^r$, and it is disjoint
from the closed convex set $[0,\infty)^r$. By {prf:ref}`thm-separation`(2) there are $c\in\mathbb{R}^r$ and $\gamma\in\mathbb{R}$ with

$$
\sum_ic_iy_i<\gamma<\sum_ic_iz_i\qquad\text{for all }y\in C\text{ and }z\in[0,\infty)^r.
$$

The case $z=0$ gives $\gamma<0$. If some $c_i$ were negative, large multiples of the $i$-th unit vector would contradict the second
inequality. So $c_i\geq0$ for all $i$, and $h=\sum_ic_ih_i$ belongs to $\mathcal{H}$. But $h<\gamma<0$ on $D\times D$, and this contradicts
Step 1.

*Step 3.* Let $(P,Q)$ be as in Step 2. We show that

$$
|F(\alpha x\beta)|\leq\|x\|_k\operatorname{Tr}(P\alpha\alpha^*)^{1/2}\operatorname{Tr}(Q\beta^*\beta)^{1/2}
$$ (eq-ruan-factorisation)

for all $k\geq1$, $\alpha\in M_{n,k}$, $\beta\in M_{k,n}$, and $x\in M_k(V)$. We may assume $\|x\|_k\leq1$. After multiplying $\alpha$ by a
complex number of modulus $1$ we may assume that $F(\alpha x\beta)\geq0$. For $s>0$ the inequality $h(P,Q)\geq0$ for the matrices $s\alpha$
and $s^{-1}\beta$ gives

$$
2F(\alpha x\beta)\leq s^2\operatorname{Tr}(P\alpha\alpha^*)+s^{-2}\operatorname{Tr}(Q\beta^*\beta).
$$

The infimum of the right-hand side over $s>0$ is $2\operatorname{Tr}(P\alpha\alpha^*)^{1/2}\operatorname{Tr}(Q\beta^*\beta)^{1/2}$.

*Step 4.* The complex conjugate matrices $\overline{P}$ and $\overline{Q}$ are positive with trace $1$. Let $p=\overline{P}^{1/2}$ and
$q=\overline{Q}^{1/2}$. We regard the elements of $\mathbb{C}^n$ as columns. For $v\in V$ and $\xi,\eta\in\mathbb{C}^n$ let
$\overline{\eta}\,v\,\xi^{\mathrm{t}}\in M_n(V)$ be the matrix with the entries $\overline{\eta_i}\xi_jv$. By {eq}`eq-ruan-factorisation`
for $k=1$, with $\alpha=\overline{\eta}$ and $\beta=\xi^{\mathrm{t}}$, we have

$$
|F(\overline{\eta}\,v\,\xi^{\mathrm{t}})|\leq\|v\|_1\|p\eta\|\,\|q\xi\|,
$$ (eq-ruan-form)

because $\operatorname{Tr}(P\overline{\eta}\,\overline{\eta}^{\,*})=\sum_{i,j}P_{ij}\overline{\eta_j}\eta_i$ is equal to its complex
conjugate $\langle\overline{P}\eta,\eta\rangle=\|p\eta\|^2$, and in the same way
$\operatorname{Tr}(Q\overline{\xi}\xi^{\mathrm{t}})=\|q\xi\|^2$. The expression $F(\overline{\eta}\,v\,\xi^{\mathrm{t}})$ is linear in $\xi$
and conjugate linear in $\eta$. By {eq}`eq-ruan-form` it depends only on $q\xi$ and $p\eta$. So there is a unique $\varphi(v)\in M_n$ with

$$
\langle\varphi(v)q\xi,p\eta\rangle=F(\overline{\eta}\,v\,\xi^{\mathrm{t}})\qquad\text{for all }\xi,\eta\in\mathbb{C}^n
$$ (eq-ruan-definition)

that vanishes on the orthogonal complement of $q\mathbb{C}^n$ and has its range in $p\mathbb{C}^n$ (see also
{prf:ref}`prop-bounded-sesquilinear-forms`). Since $\varphi(v)$ is unique, $\varphi\colon V\to M_n$ is linear.

Let $x\in M_k(V)$, and let $\zeta,\theta\in(\mathbb{C}^n)^k$. To estimate $\langle\varphi_k(x)\zeta,\theta\rangle$ we may assume that the
coordinates of $\zeta$ belong to $q\mathbb{C}^n$ and those of $\theta$ to $p\mathbb{C}^n$, because the other components do not contribute.
Let $\zeta_j=q\xi_j$ and $\theta_i=p\eta_i$. Let $\alpha\in M_{n,k}$ be the matrix with the columns
$\overline{\eta_1},\dots,\overline{\eta_k}$, and let $\beta\in M_{k,n}$ be the matrix with the rows
$\xi_1^{\mathrm{t}},\dots,\xi_k^{\mathrm{t}}$. Then

$$
\langle\varphi_k(x)\zeta,\theta\rangle=\sum_{i,j}\langle\varphi(x_{ij})q\xi_j,p\eta_i\rangle
=\sum_{i,j}F(\overline{\eta_i}\,x_{ij}\,\xi_j^{\mathrm{t}})=F(\alpha x\beta),
$$

and $\operatorname{Tr}(P\alpha\alpha^*)=\sum_i\|p\eta_i\|^2=\|\theta\|^2$ and
$\operatorname{Tr}(Q\beta^*\beta)=\sum_j\|q\xi_j\|^2=\|\zeta\|^2$. So {eq}`eq-ruan-factorisation` gives
$|\langle\varphi_k(x)\zeta,\theta\rangle|\leq\|x\|_k\|\zeta\|\,\|\theta\|$, and $\|\varphi_k(x)\|\leq\|x\|_k$
({prf:ref}`lem-operator-norm-inner`).

Finally let $k=n$, and let $\xi_1,\dots,\xi_n$ and $\eta_1,\dots,\eta_n$ both be the standard basis of $\mathbb{C}^n$. Then $\alpha$ and
$\beta$ are the unit matrix, $\|\theta\|^2=\operatorname{Tr}P=1$, and $\|\zeta\|^2=\operatorname{Tr}Q=1$. So
$|F(x)|=|\langle\varphi_n(x)\zeta,\theta\rangle|\leq\|\varphi_n(x)\|$ for $x\in M_n(V)$. This proves the claim.

*Step 5.* Let $\Omega$ be the set of the pairs $(n,x)$ with $n\geq1$ and $x\in M_n(V)$. By {prf:ref}`cor-norming-functionals` there is for
$\omega=(n,x)\in\Omega$ a linear functional $F$ on $M_n(V)$ with $F(x)=\|x\|_n$ and $|F(y)|\leq\|y\|_n$ for all $y$. Let
$\varphi^\omega\colon V\to M_n$ be the map of the claim for $F$. Then $\|(\varphi^\omega)_n(x)\|=\|x\|_n$. Let
$B=\prod_{(n,x)\in\Omega}M_n$, and let $J\colon V\to B$ be the linear map $J(v)=(\varphi^\omega(v))_{\omega\in\Omega}$. It is well defined
because $\|\varphi^\omega(v)\|\leq\|v\|_1$. By {prf:ref}`prop-operator-space-sums`(1), $\|J_n(x)\|$ is the supremum of the numbers
$\|(\varphi^\omega)_n(x)\|$ with $\omega\in\Omega$. They are at most $\|x\|_n$, and $\omega=(n,x)$ gives $\|x\|_n$. So all $J_n$ are
isometric, and by {prf:ref}`thm-gelfand-naimark` we may regard $B$ as a C*-subalgebra of $B(H)$ for a Hilbert space $H$.
:::

:::{prf:corollary} Quotients of operator spaces
:label: cor-quotient-operator-space

Let $E$ be an operator space, let $N$ be a closed linear subspace of $E$, and let $q\colon E\to E/N$ be the quotient map. For $x\in M_n(E)$
let

$$
\|q_n(x)\|=\inf\{\|x+y\|:y\in M_n(N)\}.
$$

1. With these norms on the spaces $M_n(E/N)$ the space $E/N$ is an operator space, and $q$ is a complete quotient map and a complete
   contraction.
1. A linear map $u$ of $E/N$ into an operator space is completely bounded if and only if $uq$ is completely bounded, and then
   $\|u\|_{\mathrm{cb}}=\|uq\|_{\mathrm{cb}}$.
1. The adjoint $q^*\colon(E/N)^*\to E^*$ is a complete isometry onto the space of the functionals $f\in E^*$ with $f|_N=0$.
1. If $E$ is a C*-algebra and $N$ is an ideal of $E$, then the matrix norms of $E/N$ are those of the C*-algebra $E/N$.
:::

:::{prf:proof}
(1) The kernel of $q_n$ is $M_n(N)$, so the number $\|q_n(x)\|$ depends only on $q_n(x)$. It is a seminorm. Let $\|q_n(x)\|=0$. Then $x$ is
a limit of matrices in $M_n(N)$. The entries converge, and $N$ is closed, so $x\in M_n(N)$. Hence we have a norm on $M_n(E/N)$.

We verify the conditions of {prf:ref}`thm-ruan`(2). Let $x\in M_n(E)$ and $y\in M_m(E)$. For $a\in M_n(N)$ and $b\in M_m(N)$ the matrix
$a\oplus b$ has entries in $N$, and so $\|q_{n+m}(x\oplus y)\|\leq\|(x+a)\oplus(y+b)\|=\max\{\|x+a\|,\|y+b\|\}$. The infimum over $a$ and
$b$ gives {eq}`eq-ruan-sums`. For $\alpha\in M_{k,n}$ and $\beta\in M_{n,k}$ the matrix $\alpha a\beta$ has entries in $N$, and so
$\|q_k(\alpha x\beta)\|\leq\|\alpha(x+a)\beta\|\leq\|\alpha\|\,\|x+a\|\,\|\beta\|$. This gives {eq}`eq-ruan-products`. So $E/N$ is an
operator space by {prf:ref}`thm-ruan`. The other claims of (1) are clear from the definition of the norm.

(2) By (1) the set of the numbers $\|u_n(z)\|$ with $z\in M_n(E/N)$ and $\|z\|<1$ is the set of the numbers $\|(uq)_n(x)\|$ with $x\in
M_n(E)$ and $\|x\|<1$. So $\|u_n\|=\|(uq)_n\|$ for all $n$.

(3) Every $f\in E^*$ with $f|_N=0$ has the form $f=gq$ with a linear functional $g$ on $E/N$, and $g$ is bounded with $\|g\|=\|f\|$, by (2)
for $n=1$. So the range of $q^*$ is as claimed. Let $g\in M_n((E/N)^*)$. The map $E\to M_n$ that belongs to $(q^*)_n(g)$ is $u_gq$. By
{prf:ref}`prop-operator-space-dual`(1) and (2), $\|(q^*)_n(g)\|=\|u_gq\|_{\mathrm{cb}}=\|u_g\|_{\mathrm{cb}}=\|g\|$.

(4) By {prf:ref}`prop-matrix-homomorphisms`(2) the C*-algebra $M_n(E/N)$ is isomorphic to $M_n(E)/M_n(N)$, and its norm is the quotient norm
({prf:ref}`thm-quotients-cs` and {prf:ref}`thm-homomorphisms`).
:::

% history

Arveson studied linear subspaces of C*-algebras together with the matrices over them in 1969. He defined completely positive, completely
contractive, and completely isometric maps for self-adjoint subspaces that contain the unit (Definition 1.2.1, p. 148 of
{cite}`Arveson1969`), and he proved that a complete contraction that preserves the unit has a completely positive extension (Proposition
1.2.8 and Theorem 1.2.9, pp. 152–153 of {cite}`Arveson1969`). The proof of {prf:ref}`prop-unital-complete-contraction`(2) is his. He started
from the theorem of Stinespring on completely positive maps of C*-algebras {cite:p}`Stinespring1955`, which he states and proves in his
paper. Choi and Effros used the name operator system in 1977 for the self-adjoint subspaces of $B(H)$ that contain the unit. They remarked
that the order of the matrices determines the norm (pp. 157 and 162 of {cite}`ChoiEffros1977`), and they characterised the operator systems
among the matrix ordered spaces (Theorem 4.4, p. 177 of {cite}`ChoiEffros1977`).

Smith proved {prf:ref}`thm-smith-operator-spaces` in 1983 for maps of a C*-algebra with unit into a matrix algebra (Theorem 2.10 of
{cite}`Smith1983`). Pisier states it for operator spaces (Proposition 1.12, p. 26 of {cite}`Pisier2003`). The case of $C_0(X,M_m)$ follows
from this by evaluation at the points of $X$.

According to Pisier, the theory of operator spaces was developed by Effros and Ruan and by Blecher and Paulsen after the thesis of Ruan
(Chapter 0, p. 1 of {cite}`Pisier2003`). {prf:ref}`thm-ruan` is the main result of a paper of Ruan of 1988, which is a part of this thesis
(Theorem 3.1, p. 221, and p. 229 of {cite}`Ruan1988`). The proof there builds an operator system from the space, and uses the theorem of
Choi and Effros on matrix ordered spaces (pp. 221–225 of {cite}`Ruan1988`). Pisier reports that the simpler proof in his book is from a
paper of Effros and Ruan {cite:p}`EffrosRuan1993` (Section 2.2, pp. 35–36 of {cite}`Pisier2003`). The proof on
this page is in substance the one in his book. It finds a common point for a convex cone of functions with the Hahn–Banach theorem, but it
works with positive matrices of trace one where he uses states of the C*-algebra of the compact operators. In condition (2) of
{prf:ref}`thm-ruan` the matrices $\alpha$ and $\beta$ may be rectangular, as is convenient for sums.

The operator space structure of the dual was introduced independently by Blecher and Paulsen {cite:p}`BlecherPaulsen1991` and by Effros and
Ruan {cite:p}`EffrosRuan1991`, as Pisier reports. He obtains it from Ruan's theorem, as well as the structure of a quotient, which he
credits to Ruan (Sections 2.3 and 2.4, pp. 40–42 of {cite}`Pisier2003`) and which is in Ruan's paper of 1988 (Theorem 4.2, p. 227 of
{cite}`Ruan1988`). {prf:ref}`def-operator-space-dual` gives an explicit embedding of
the dual into a product of matrix algebras instead, so that the results on duals do not depend on Ruan's theorem. The minimal tensor norm,
the examples of columns and rows, the lemma on the perturbation of a basis, and the sums follow the same book (Chapters 1 and 2 of
{cite}`Pisier2003`). In this book operator spaces are closed. Here they need not be closed, which makes no difference for the norms by
{prf:ref}`prop-cb-norm-operator-spaces`(5).

% formalisation-note

No declarations for abstract operator spaces or operator systems were found in Mathlib or in the library Tau Ceti. Tau Ceti has completely
bounded maps whose domain and range are C*-algebras, in files by the Tau Ceti contributors in the folder
`TauCeti/Analysis/CStarAlgebra/CompletelyBounded`. The file `Isometry.lean` defines complete contractions and complete isometries, and
`Smith.lean` proves Smith's lemma for maps of a C*-algebra into a matrix algebra. The code does not cover subspaces of C*-algebras,
functions with values in the matrices, duals, quotients, operator systems, and Ruan's theorem.
