(sec-contractive-projections-l1-preduals)=
# Contractive projections on C*-algebras and preduals of $L^1$-spaces

A subspace of a Banach space is 1-complemented if it is the range of a linear projection of norm at most one. This page determines which complex Banach spaces whose dual is an $L^1$-space are isometric to 1-complemented subspaces of C*-algebras. Regarded as spaces of continuous functions, they are the ones that contain $|f|^2f$ together with every function $f$. The complex Gurarij space does not belong to them, although its norm is almost transitive. The same argument excludes the complexifications of the real AM-spaces with almost transitive norm.

This page contains

1. a lemma on contractive projections on C*-algebras, which computes some values of the projection on products $xy^*z$ ({prf:ref}`lem-contractive-projection-product`);
2. a hyperplane of the space of convergent complex sequences that is an $L^1$-predual and is not isometric to a 1-complemented subspace of a C*-algebra ({prf:ref}`prop-hyperplane-convergent-sequences`);
3. the characterisation of the $L^1$-preduals that are isometric to 1-complemented subspaces of C*-algebras ({prf:ref}`thm-one-complemented-l1-preduals`);
4. the existence and uniqueness of the Gurarij space, its 1-complemented subspaces, and the proof that the complex Gurarij space is not isometric to a 1-complemented subspace of a C*-algebra ({prf:ref}`thm-gurarij-near-extension` and {prf:ref}`thm-gurarij-projection` and {prf:ref}`cor-gurarij-space`);
5. the corresponding result for complexifications of real AM-spaces with almost transitive norm ({prf:ref}`thm-am-space-complexification`);
6. the definition of JB*-triples, the consequences of these results for them, and the existence of JB*-triples with transitive norm that are not Hilbert spaces ({prf:ref}`cor-spaces-without-triple-product` and {prf:ref}`thm-transitive-jb-triples`).

The letter $\mathbb{F}$ stands for $\mathbb{R}$ or $\mathbb{C}$, and $\mathbb{T}$ is the group of the complex numbers of modulus one. A linear isometry between normed spaces is a linear map that preserves the norm, and it need not be surjective. Two normed spaces are isometric if there is a surjective linear isometry between them. Every normed space is regarded as a subspace of its bidual by the canonical embedding. For a compact Hausdorff space $K$ we write $C(K,\mathbb{F})$ for the space of the continuous functions with the supremum norm, and $\ell^\infty_n$ is $\mathbb{F}^n$ with the norm $\max_i|x_i|$.

(sec-l1-preduals)=
## Preduals of $L^1$-spaces

:::{prf:definition} 1-complemented subspace
:label: def-one-complemented

A *contractive projection* on a normed space $Y$ is a linear map $P\colon Y\to Y$ with $P^2=P$ and $\|P\|\leq1$. A subspace of $Y$ is *1-complemented* in $Y$ if it is the range of a contractive projection on $Y$.
:::

A normed space $X$ is isometric to a 1-complemented subspace of $Y$ if and only if there are a linear isometry $J\colon X\to Y$ and a linear map $Q\colon Y\to X$ with $\|Q\|\leq1$ and $QJ=1$. Indeed, $JQ$ is then a contractive projection with range $J(X)$, and if $P$ is a contractive projection with range $J(X)$, one can take $Q=J^{-1}P$. It follows that the relation is transitive: if $X$ is isometric to a 1-complemented subspace of $Y$, and $Y$ to a 1-complemented subspace of $Z$, then $X$ is isometric to a 1-complemented subspace of $Z$.

:::{prf:definition} $L^1$-predual
:label: def-l1-predual

A Banach space $X$ over $\mathbb{F}$ is an *$L^1$-predual* if there is a measure space $(\Omega,\mu)$ such that the dual space $X^*$ is isometric to $L^1(\mu,\mathbb{F})$.
:::

For instance $c_0$ and the spaces $C(K,\mathbb{F})$ are $L^1$-preduals. The $L^1$-preduals are also called Lindenstrauss spaces.

:::{prf:lemma} The bidual of an $L^1$-predual
:label: lem-l1-predual-bidual

Let $X\neq\{0\}$ be an $L^1$-predual over $\mathbb{F}$. There is a compact Hausdorff space $K$ such that $X^{**}$ is isometric to $C(K,\mathbb{F})$.
:::

:::{prf:proof}
The space $L^1(\mu,\mathbb{R})$ is an AL-space. By {prf:ref}`prop-am-al-duality` its dual is an AM-space with unit, and by {prf:ref}`thm-kakutani-am` this dual is isometric, as a Banach lattice, to $C(K,\mathbb{R})$ for a compact Hausdorff space $K$. This proves the claim for $\mathbb{F}=\mathbb{R}$. The space $L^1(\mu,\mathbb{C})$ is the complexification of the Banach lattice $L^1(\mu,\mathbb{R})$. By {prf:ref}`prop-complex-banach-lattice`(5) its dual is isometric to the complexification of $C(K,\mathbb{R})$, which is $C(K,\mathbb{C})$.
:::

(sec-contractive-projections-products)=
## Contractive projections and products

:::{prf:lemma} Products and contractive projections
:label: lem-contractive-projection-product

Let $A$ be a C*-algebra, $X$ a complex Banach space, $J\colon X\to A$ a linear isometry, and $Q\colon A\to X$ a linear map with $\|Q\|\leq1$ and $QJ=1$. Let $\varphi\in X^*$ be a functional with $\|\varphi\|=1$ and the following property: for every $y\in X$ with $\|y\|\leq1$ and $\varphi(y)=0$ and every $\delta>0$ there is $u\in X$ with

$$
|\varphi(u)-1|\leq\delta,\qquad\|u+y\|\leq1+\delta,\qquad\|u-y\|\leq1+\delta .
$$

Then

$$
\varphi\bigl(Q(J(x)J(y)^*J(z))\bigr)=\varphi(x)\,\overline{\varphi(y)}\,\varphi(z)\qquad(x,y,z\in X).
$$
:::

:::{prf:proof}
Let $\psi=\varphi\circ Q\in A^*$. Since $\psi\circ J=\varphi$, we have $\|\psi\|=1$.

*Two vectors.* By {prf:ref}`thm-second-dual` the functional $\psi$ extends to a normal functional on the enveloping von Neumann algebra $M$ of $A$ with the same norm. By {prf:ref}`thm-normal-polar-decomposition` there are a positive functional $|\psi|$ on $M$ with $\||\psi|\|=1$ and a partial isometry $v\in M$ with $\psi(a)=|\psi|(va)$ for $a\in M$. Let $\pi$ be the representation of $M$ on a Hilbert space that {prf:ref}`thm-gns` gives for $|\psi|$, with the vector $\xi$, and let $\eta=\pi(v)^*\xi$. Then $\|\xi\|=1$, $\|\eta\|\leq1$, and

$$
\psi(a)=\langle\pi(a)\xi,\eta\rangle\qquad(a\in A).
$$

Since $|\psi(a)|\leq\|a\|\,\|\eta\|$ for $a\in A$ and $\|\psi\|=1$, we have $\|\eta\|=1$. For $x\in X$ let $\pi_x=\pi(J(x))$. This is an operator of norm at most $\|x\|$, and $\varphi(x)=\langle\pi_x\xi,\eta\rangle$.

*The kernel of $\varphi$.* Let $y\in X$ with $\|y\|\leq1$ and $\varphi(y)=0$, let $0<\delta<1$, and let $u$ be as in the assumption. By the parallelogram law

$$
\|\pi_u\xi\|^2+\|\pi_y\xi\|^2=\tfrac12\bigl(\|\pi_{u+y}\xi\|^2+\|\pi_{u-y}\xi\|^2\bigr)\leq(1+\delta)^2,
$$

and $\|\pi_u\xi\|\geq|\langle\pi_u\xi,\eta\rangle|=|\varphi(u)|\geq1-\delta$. So $\|\pi_y\xi\|^2\leq(1+\delta)^2-(1-\delta)^2=4\delta$. In the same way $\|\pi_u^*\eta\|\geq|\langle\eta,\pi_u\xi\rangle|\geq1-\delta$ gives $\|\pi_y^*\eta\|^2\leq4\delta$. As $\delta$ is arbitrary,

$$
\pi_y\xi=0\quad\text{and}\quad\pi_y^*\eta=0\qquad\text{if }\varphi(y)=0 .
$$

*All of $X$.* Let $w\in X$ with $\varphi(w)=1$, and let $\eta'=\pi_w\xi$ and $\xi'=\pi_w^*\eta$. For $x\in X$ the vector $x-\varphi(x)w$ belongs to the kernel of $\varphi$, so $\pi_x\xi=\varphi(x)\eta'$ and $\pi_x^*\eta=\overline{\varphi(x)}\,\xi'$. Let $0<\delta<1$, and let $u$ be as in the assumption for $y=0$. Then $\|u\|\leq1+\delta$ and

$$
\|\varphi(u)\eta'-\eta\|^2=\|\pi_u\xi\|^2-2\operatorname{Re}\langle\pi_u\xi,\eta\rangle+\|\eta\|^2\leq(1+\delta)^2-2(1-\delta)+1=4\delta+\delta^2 .
$$

For $\delta\to0$ this gives $\eta'=\eta$. In the same way

$$
\|\overline{\varphi(u)}\,\xi'-\xi\|^2=\|\pi_u^*\eta\|^2-2\operatorname{Re}\langle\pi_u^*\eta,\xi\rangle+\|\xi\|^2\leq4\delta+\delta^2,
$$

and so $\xi'=\xi$. Hence $\pi_x\xi=\varphi(x)\eta$ and $\pi_x^*\eta=\overline{\varphi(x)}\,\xi$ for all $x\in X$, and

$$
\psi(J(x)J(y)^*J(z))=\langle\pi_y^*\pi_z\xi,\pi_x^*\eta\rangle=\varphi(x)\varphi(z)\langle\pi_y^*\eta,\xi\rangle=\varphi(x)\,\overline{\varphi(y)}\,\varphi(z).
$$
:::

The assumption on $\varphi$ holds for the evaluations on a space $C(K,\mathbb{C})$. It can be checked directly in the following example.

:::{prf:proposition} A hyperplane of the space of convergent sequences
:label: prop-hyperplane-convergent-sequences

Let $c$ be the space of the convergent sequences $x=(x_n)_{n\geq1}$ of complex numbers with the supremum norm, and let

$$
E=\{x\in c:\lim_nx_n=\tfrac12x_1\}.
$$

1. The map that sends $a=(a_n)\in\ell^1$ to the functional $x\mapsto\sum_na_nx_n$ is an isometry of $\ell^1$ onto $E^*$. So $E$ is a separable $L^1$-predual.
2. The space $E$ is not isometric to a 1-complemented subspace of a C*-algebra.
3. Every bounded projection of $c$ onto $E$ has norm at least $\frac85$, and there is one with norm $\frac85$.
:::

:::{prf:proof}
Let $w=(1,\frac12,\frac12,\dots)\in E$, and for $n\geq2$ let $e_n\in E$ be the sequence with the term $1$ at the place $n$ and $0$ elsewhere. The space $E$ is a closed subspace of the separable space $c$.

(1) Let $a\in\ell^1$ and $\varphi_a(x)=\sum_na_nx_n$ for $x\in E$. Clearly $\|\varphi_a\|\leq\|a\|_1$. For $N\geq1$ choose $x\in E$ with $|x_n|=1$ and $a_nx_n=|a_n|$ for $n\leq N$ and $x_n=\frac12x_1$ for $n>N$. Then $\|x\|=1$ and $|\varphi_a(x)|\geq\sum_{n\leq N}|a_n|-\sum_{n>N}|a_n|$. For $N\to\infty$ this gives $\|\varphi_a\|=\|a\|_1$. Let $\varphi\in E^*$. For $N\geq2$ choose numbers $\lambda_n$ of modulus one with $\lambda_n\varphi(e_n)=|\varphi(e_n)|$. Then $\sum_{2\leq n\leq N}|\varphi(e_n)|=\varphi(\sum_{2\leq n\leq N}\lambda_ne_n)\leq\|\varphi\|$. So $\sum_{n\geq2}|\varphi(e_n)|<\infty$. For $x\in E$ we have $x=x_1w+\sum_{n\geq2}(x_n-\frac12x_1)e_n$, and the series converges in norm because $x_n\to\frac12x_1$. Hence $\varphi=\varphi_a$ with $a_n=\varphi(e_n)$ for $n\geq2$ and $a_1=\varphi(w)-\frac12\sum_{n\geq2}\varphi(e_n)$.

(2) Suppose that there are a C*-algebra $A$, a linear isometry $J\colon E\to A$, and a linear map $Q\colon A\to E$ with $\|Q\|\leq1$ and $QJ=1$. We show that every functional $\varphi_n(x)=x_n$ on $E$ satisfies the assumption of {prf:ref}`lem-contractive-projection-product`. By (1) its norm is $1$. Let $y\in E$ with $\|y\|\leq1$ and $y_n=0$. If $n\geq2$, let $u=e_n$. Then $\varphi_n(u)=1$ and $\|u\pm y\|\leq1$. If $n=1$, then $y_k\to0$, and we choose $N\geq1$ with $|y_k|\leq\frac12$ for $k>N$. Let $u_1=1$, $u_k=0$ for $2\leq k\leq N$, and $u_k=\frac12$ for $k>N$. Then $u\in E$, $\varphi_1(u)=1$, and $\|u\pm y\|\leq1$.

Let $z=Q(J(w)J(w)^*J(w))\in E$. The lemma gives $z_n=\varphi_n(z)=|w_n|^2w_n$ for all $n$, that is, $z=(1,\frac18,\frac18,\dots)$. But this sequence does not belong to $E$.

(3) The space $E$ is the kernel of the functional $\lambda(x)=\lim_nx_n-\frac12x_1$ on $c$. Let $R$ be a bounded projection of $c$ onto $E$. Then $1-R$ vanishes on $E$, so there is $v\in c$ with $Rx=x-\lambda(x)v$ for all $x\in c$, and $\lambda(v)=1$ because $\lambda\circ R=0$. Conversely, every $v\in c$ with $\lambda(v)=1$ gives a projection onto $E$. Let $t=\lim_nv_n$. Then $v_1=2(t-1)$. For $x\in c$ with the limit $s$ we have

$$
(Rx)_1=(1+\tfrac12v_1)x_1-v_1s=tx_1-2(t-1)s,\qquad
(Rx)_n=x_n+\tfrac12v_nx_1-v_ns\quad(n\geq2).
$$

The numbers $x_1$, $x_n$, and $s$ can be any complex numbers of modulus at most $1$. So

$$
\|R\|=\max\Bigl\{|t|+2|t-1|,\ 1+\tfrac32\sup_{n\geq2}|v_n|\Bigr\}\geq\max\bigl\{2-|t|,\ 1+\tfrac32|t|\bigr\}\geq\tfrac85 .
$$

Here we used $|t|+2|t-1|\geq|t|+2(1-|t|)$ and $\sup_{n\geq2}|v_n|\geq|t|$, and for the last inequality we distinguished the cases $|t|\leq\frac25$ and $|t|\geq\frac25$. For $v=(-\frac65,\frac25,\frac25,\dots)$ we have $t=\frac25$ and $\|R\|=\frac85$.
:::

(sec-one-complemented-l1-preduals)=
## The characterisation

We first show that the CAR algebra, the C*-algebra of the canonical anticommutation relations, contains all the spaces $C(Y,\mathbb{C})$ with $Y$ compact and metrizable as 1-complemented subspaces.

:::{prf:lemma} Continuous functions and the CAR algebra
:label: lem-continuous-functions-car-algebra

Let $Y$ be a nonempty compact metrizable space. The space $C(Y,\mathbb{C})$ is isometric to a 1-complemented subspace of the CAR algebra.
:::

:::{prf:proof}
*Step 1: products of finite sets.* Fix a metric on $Y$. For every $n\geq1$ let $(U^n_i)_{i\in F_n}$ be a finite cover of $Y$ by open sets of diameter less than $1/n$, and let $(f^n_i)_{i\in F_n}$ be a partition of unity with $\operatorname{supp}(f^n_i)\subseteq U^n_i$ for all $i$ ({prf:ref}`thm-partition-of-unity-normal`). Let $W=\prod_nF_n$, where the finite sets $F_n$ are discrete, and let

$$
Z=\{(y,w)\in Y\times W:y\in\operatorname{supp}(f^n_{w_n})\text{ for all }n\}.
$$

This is a closed subset of $Y\times W$, so it is compact. If $(y,w)$ and $(y',w)$ belong to $Z$, the distance of $y$ and $y'$ is less than $1/n$ for all $n$, and so $y=y'$. Hence $(y,w)\mapsto w$ is an injective continuous map from $Z$ to $W$, and by {prf:ref}`thm-compact-to-hausdorff` it is a homeomorphism onto a closed set $W_0\subseteq W$.

For $y\in Y$ let $\nu_y$ be the product of the probability measures on the sets $F_n$ that give to each $i\in F_n$ the mass $f^n_i(y)$ ({prf:ref}`thm-infinite-product-measures`). If $y\notin\operatorname{supp}(f^n_i)$, then $\nu_y(\{w:w_n=i\})=f^n_i(y)=0$. So the closed set $Z_y=\{w\in W:(y,w)\in Z\}$ has measure $\nu_y(Z_y)=1$, and in particular it is not empty. For $h\in C(Z,\mathbb{C})$ let

$$
(Mh)(y)=\int_{Z_y}h(y,w)\,d\nu_y(w)\qquad(y\in Y).
$$

We show that $Mh$ is continuous. By {prf:ref}`thm-tietze-extension` the function $h$ extends to a continuous function $k$ on $Y\times W$, and $(Mh)(y)=\int_Wk(y,w)\,d\nu_y(w)$. The finite sums of functions of the form

$$
k(y,w)=g(y)\ \text{ if }w_1=i_1,\dots,w_N=i_N,\qquad k(y,w)=0\ \text{ otherwise},
$$

with $g\in C(Y,\mathbb{C})$, $N\geq1$, and $i_n\in F_n$, form a self-adjoint algebra that contains the constants and separates the points of $Y\times W$, so they are dense in $C(Y\times W,\mathbb{C})$ ({prf:ref}`thm-stone-weierstrass-complex`). For such a function $k$ the integral is $g(y)f^1_{i_1}(y)\cdots f^N_{i_N}(y)$, which is continuous in $y$. The general case follows by uniform approximation. So $M\colon C(Z,\mathbb{C})\to C(Y,\mathbb{C})$ is a linear map with $\|M\|\leq1$. For $g\in C(Y,\mathbb{C})$ let $(\rho g)(y,w)=g(y)$. Then $\rho\colon C(Y,\mathbb{C})\to C(Z,\mathbb{C})$ is an isometry, because all sets $Z_y$ are nonempty, and $M\rho=1$. So $C(Y,\mathbb{C})$ is isometric to a 1-complemented subspace of $C(W_0,\mathbb{C})$.

*Step 2: the Cantor space.* Let $V$ be a product of a sequence of nonempty finite discrete sets, and $V_0\subseteq V$ a nonempty closed subset. By {prf:ref}`thm-retraction` there is a continuous map $r\colon V\to V_0$ with $r(v)=v$ for $v\in V_0$. Then $h\mapsto h\circ r$ is an isometry of $C(V_0,\mathbb{C})$ into $C(V,\mathbb{C})$, and the restriction to $V_0$ is a left inverse of norm one. So $C(V_0,\mathbb{C})$ is isometric to a 1-complemented subspace of $C(V,\mathbb{C})$. We apply this to $W_0\subseteq W$. We also apply it to a closed subset of $\{0,1\}^{\mathbb{N}}$ that is homeomorphic to $W$. There is such a set, since each $F_n$ embeds into the finite power $\{0,1\}^{F_n}$. So $C(Y,\mathbb{C})$ is isometric to a 1-complemented subspace of $C(\{0,1\}^{\mathbb{N}},\mathbb{C})$.

*Step 3: the diagonal of the CAR algebra.* The CAR algebra $A$ is the closure of the union of an increasing sequence of subalgebras $A_k\cong M_{2^k}$, where $a\in A_k$ corresponds to the block matrix in $M_{2^{k+1}}$ with the two diagonal blocks $a$ and the other blocks $0$ ({prf:ref}`ex-af-examples`). Index the rows and columns of the matrices in $M_{2^k}$ by $\{0,1\}^k$, in such a way that the last coordinate of an element of $\{0,1\}^{k+1}$ indicates the block. Let $D_k\subseteq A_k$ be the algebra of the diagonal matrices, and let $\Delta_k\colon A_k\to D_k$ be the map that replaces the entries outside the diagonal by $0$. It is a contractive projection, and $\Delta_{k+1}$ extends $\Delta_k$. So these maps extend to a contractive projection of $A$ onto the closure $D$ of $\bigcup_kD_k$. A diagonal matrix in $D_k$ is a function on $\{0,1\}^k$, and we assign to it the function $w\mapsto g(w_1,\dots,w_k)$ on $\{0,1\}^{\mathbb{N}}$. By the choice of the indices this is compatible with the inclusions $D_k\subseteq D_{k+1}$. So we obtain an isometry of $\bigcup_kD_k$ onto the algebra of the functions on $\{0,1\}^{\mathbb{N}}$ that depend on finitely many coordinates. This algebra is dense in $C(\{0,1\}^{\mathbb{N}},\mathbb{C})$ by {prf:ref}`thm-stone-weierstrass-complex`, so $D$ is isometric to $C(\{0,1\}^{\mathbb{N}},\mathbb{C})$.
:::

:::{prf:theorem} $L^1$-preduals in C*-algebras
:label: thm-one-complemented-l1-preduals

Let $X\neq\{0\}$ be a complex Banach space such that $X^{**}$ is isometric to $C(K,\mathbb{C})$ for a compact Hausdorff space $K$, for instance a complex $L^1$-predual. Regard $X$, by the canonical embedding into the bidual, as a closed subspace of $C(K,\mathbb{C})$. The following statements are equivalent.

1. The space $X$ is isometric to a 1-complemented subspace of a C*-algebra.
2. For every $f\in X$ the function $|f|^2f$ belongs to $X$.
3. There are a locally compact Hausdorff space $S$ and a continuous action $(\lambda,s)\mapsto\lambda s$ of $\mathbb{T}$ on $S$ such that $X$ is isometric to

   $$
   C_{\mathbb{T}}(S)=\{f\in C_0(S,\mathbb{C}):f(\lambda s)=\lambda f(s)\text{ for all }\lambda\in\mathbb{T}\text{ and }s\in S\}.
   $$

If $X$ is separable, they are also equivalent to the condition that $X$ is isometric to a 1-complemented subspace of the CAR algebra.
:::

:::{prf:proof}
(1) implies (2). Let $A$ be a C*-algebra, $J\colon X\to A$ a linear isometry, and $Q\colon A\to X$ a linear map with $\|Q\|\leq1$ and $QJ=1$. By {prf:ref}`thm-second-dual` the bidual $A^{**}$ is a C*-algebra whose product extends the product of $A$. The second adjoints $J^{**}\colon X^{**}\to A^{**}$ and $Q^{**}\colon A^{**}\to X^{**}$ have norm at most one, they extend $J$ and $Q$, and $Q^{**}J^{**}=1$. So $J^{**}$ is an isometry. We identify $X^{**}$ with $C(K,\mathbb{C})$.

Let $k\in K$, and let $\varphi$ be the evaluation at $k$ on $C(K,\mathbb{C})$. It satisfies the assumption of {prf:ref}`lem-contractive-projection-product`. Indeed, let $y\in C(K,\mathbb{C})$ with $\|y\|\leq1$ and $y(k)=0$, and let $\delta>0$. By Urysohn's lemma there is a continuous function $u\colon K\to[0,1]$ with $u(k)=1$ that is $0$ on the closed set $\{|y|\geq\delta\}$. Then $\|u\pm y\|\leq1+\delta$. So the lemma, applied to $A^{**}$, $J^{**}$, and $Q^{**}$, gives for $f\in X$

$$
Q^{**}\bigl(J(f)J(f)^*J(f)\bigr)(k)=|f(k)|^2f(k)\qquad(k\in K).
$$

Since $J(f)J(f)^*J(f)\in A$, the left-hand side is the value at $k$ of the element $Q(J(f)J(f)^*J(f))$ of $X$. So $|f|^2f\in X$.

(2) implies (3). *Products.* For $f,g\in C(K,\mathbb{C})$ and $\lambda\in\mathbb{T}$ we have

$$
\lambda|f+\lambda g|^2(f+\lambda g)=f^2\overline{g}+\lambda\bigl(|f|^2f+2f|g|^2\bigr)+\lambda^2\bigl(2|f|^2g+|g|^2g\bigr)+\lambda^3g^2\overline{f}.
$$

The mean of the right-hand side over $\lambda\in\{1,i,-1,-i\}$ is $f^2\overline{g}$. So $f^2\overline{g}\in X$ for $f,g\in X$. Since $4f\overline{g}h=(f+h)^2\overline{g}-(f-h)^2\overline{g}$, also $f\overline{g}h\in X$ for all $f,g,h\in X$.

*The space $S$.* For $k\in K$ let $\delta_k\in X^*$ be the evaluation $f\mapsto f(k)$. The set $S_0=\{\lambda\delta_k:\lambda\in\mathbb{T},k\in K\}\cup\{0\}$ is compact for the weak* topology of $X^*$, since $(\lambda,k)\mapsto\lambda\delta_k$ is continuous on $\mathbb{T}\times K$. So $S=S_0\setminus\{0\}$ is a locally compact Hausdorff space, and $\mathbb{T}$ acts on $S_0$ and on $S$ continuously by multiplication. For $f\in X$ let $\hat{f}(s)=s(f)$ for $s\in S_0$. This is a continuous function on $S_0$ with $\hat{f}(0)=0$, so its restriction to $S$ belongs to $C_0(S,\mathbb{C})$. We have $\hat{f}(\lambda s)=\lambda\hat{f}(s)$ and $\|\hat{f}\|=\sup_k|f(k)|=\|f\|$. So $f\mapsto\hat{f}$ is an isometry of $X$ into $C_{\mathbb{T}}(S)$. Its range $\hat{X}$ is complete, and therefore closed. For $f,g,h\in X$ the function that belongs to $f\overline{g}h$ is $\hat{f}\,\overline{\hat{g}}\,\hat{h}$, because at the point $s=\lambda\delta_k$ both have the value $\lambda f(k)\overline{g(k)}h(k)$.

*Averages.* For $g\in C(S_0,\mathbb{C})$ and $s\in S_0$ let

$$
(Qg)(s)=\int_0^1e^{-2\pi i\theta}g(e^{2\pi i\theta}s)\,d\theta .
$$

The function $(\theta,s)\mapsto g(e^{2\pi i\theta}s)$ is continuous on a compact space, so $Qg$ is continuous. Clearly $\|Qg\|\leq\|g\|$ and $(Qg)(\lambda s)=\lambda(Qg)(s)$ for $\lambda\in\mathbb{T}$, and hence $(Qg)(0)=0$. So $Q$ is a contractive projection of $C(S_0,\mathbb{C})$ onto the space $C_{\mathbb{T}}(S)$, whose elements we extend by the value $0$ at $0$.

We show that $C_{\mathbb{T}}(S)=\hat{X}$. The functions in $\hat{X}$ separate the points of $S$ and do not vanish simultaneously at any point of $S$. By {prf:ref}`cor-stone-weierstrass-vanishing` the linear span of the products

$$
m=\hat{f}_1\cdots\hat{f}_p\,\overline{\hat{g}_1}\cdots\overline{\hat{g}_q}\qquad(p,q\geq0,\ p+q\geq1,\ f_i,g_j\in X)
$$

is dense in $C_0(S,\mathbb{C})$. We have $m(\lambda s)=\lambda^{p-q}m(s)$. So $Qm=m$ if $p=q+1$, and $Qm=0$ otherwise. If $p=q+1$, then

$$
m=\hat{f}_1\,\overline{\hat{g}_1}\,\hat{f}_2\,\overline{\hat{g}_2}\cdots\hat{f}_{q+1},
$$

and this function belongs to $\hat{X}$ by repeated use of the formula for $f\overline{g}h$. So $Q$ maps a dense subspace of $C_0(S,\mathbb{C})$ into the closed space $\hat{X}$, and therefore it maps $C_0(S,\mathbb{C})$ into $\hat{X}$. Since $Qg=g$ for $g\in C_{\mathbb{T}}(S)$, this proves the claim.

(3) implies (1). Let $g\in C_0(S,\mathbb{C})$, and let $(Qg)(s)$ be defined for $s\in S$ by the same formula. As $[0,1]$ is compact, $g(e^{2\pi i\theta}t)$ converges to $g(e^{2\pi i\theta}s)$ uniformly in $\theta$ for $t\to s$, so $Qg$ is continuous. For $\varepsilon>0$ the set $\{|g|\geq\varepsilon\}$ is compact, and so is its image $C$ under the action of $\mathbb{T}$. Outside $C$ we have $|Qg|\leq\varepsilon$. So $Qg\in C_0(S,\mathbb{C})$, and $Q$ is a contractive projection of the C*-algebra $C_0(S,\mathbb{C})$ onto $C_{\mathbb{T}}(S)$.

*The CAR algebra.* The last condition implies (1). Conversely let $X$ be separable and suppose that (2) holds. We use the notation of the proof that (2) implies (3). By {prf:ref}`thm-ball-metrizable` the closed unit ball of $X^*$ is metrizable for the weak* topology, so $S_0$ is compact and metrizable. We have seen that $X$ is isometric to $C_{\mathbb{T}}(S)$, and that this space is the range of a contractive projection on $C(S_0,\mathbb{C})$. By {prf:ref}`lem-continuous-functions-car-algebra` the space $C(S_0,\mathbb{C})$ is isometric to a 1-complemented subspace of the CAR algebra, and so is $X$.
:::

The spaces $C_{\mathbb{T}}(S)$ are also called complex $C_\sigma$-spaces. By {prf:ref}`prop-hyperplane-convergent-sequences` there are separable complex $L^1$-preduals that do not satisfy the conditions of the theorem.

(sec-gurarij-space)=
## The Gurarij space

:::{prf:definition} Gurarij space
:label: def-gurarij-space

Let $0\leq\delta<1$. A linear map $f\colon X\to Y$ between normed spaces is a *$\delta$-isometry* if

$$
(1-\delta)\|x\|\leq\|f(x)\|\leq(1+\delta)\|x\|\qquad(x\in X).
$$

A separable Banach space $G$ over $\mathbb{F}$ is a *Gurarij space* if for every finite-dimensional normed space $Y$ over $\mathbb{F}$, every subspace $X\subseteq Y$, every linear isometry $u\colon X\to G$, and every $\varepsilon\in(0,1)$ there is an $\varepsilon$-isometry $v\colon Y\to G$ that extends $u$.
:::

:::{prf:lemma} Amalgamation along an approximate isometry
:label: lem-approximate-amalgamation

Let $X$, $Y$, and $Z$ be normed spaces over $\mathbb{F}$, $0\leq\delta<1$, $i\colon X\to Y$ a linear isometry, and $f\colon X\to Z$ a $\delta$-isometry.

1. There are a normed space $W$ and linear isometries $j\colon Y\to W$ and $k\colon Z\to W$ with $W=j(Y)+k(Z)$ and

   $$
   \|j(i(x))-k(f(x))\|\leq\delta\|x\|\qquad(x\in X).
   $$
2. The space $W$ and the maps $j$ and $k$ in (1) can be chosen with the following property. If $V$ is a normed space and $S\colon Y\to V$ and $T\colon Z\to V$ are linear maps of norm at most one with $S\circ i=T\circ f$, there is a linear map $R\colon W\to V$ of norm at most one with $R\circ j=S$ and $R\circ k=T$.
:::

:::{prf:proof}
For $y\in Y$ and $z\in Z$ let

$$
N(y,z)=\inf_{x\in X}\bigl(\|y-i(x)\|+\|z+f(x)\|+\delta\|x\|\bigr).
$$

This is a seminorm on $Y\oplus Z$. For every $x\in X$ we have

$$
\|y-i(x)\|+\|f(x)\|+\delta\|x\|\geq\|y\|-\|x\|+(1-\delta)\|x\|+\delta\|x\|=\|y\|,
$$

$$
\|i(x)\|+\|z+f(x)\|+\delta\|x\|\geq\|x\|+\|z\|-(1+\delta)\|x\|+\delta\|x\|=\|z\| .
$$

The choice $x=0$ shows that $N(y,0)=\|y\|$ and $N(0,z)=\|z\|$. Moreover $N(i(x),-f(x))\leq\delta\|x\|$. Let $W$ be the quotient of $Y\oplus Z$ by the kernel of $N$, with the norm induced by $N$, and let $j(y)$ and $k(z)$ be the classes of $(y,0)$ and $(0,z)$. This proves (1). In the situation of (2)

$$
\|S(y)+T(z)\|=\|S(y-i(x))+T(z+f(x))\|\leq\|y-i(x)\|+\|z+f(x)\|
$$

for all $x\in X$. So $\|S(y)+T(z)\|\leq N(y,z)$, and $(y,z)\mapsto S(y)+T(z)$ induces the map $R$.
:::

For $\delta=0$ we have $j\circ i=k\circ f$. Then $W$ contains $Y$ and $Z$, and the two copies of $X$ coincide.

:::{prf:lemma} Approximate inverses
:label: lem-gurarij-approximate-inverse

Let $G$ be a Gurarij space over $\mathbb{F}$, $X\subseteq G$ a finite-dimensional subspace, $Y$ a finite-dimensional normed space, $0<\delta<1$ and $0<\eta<1$, and $f\colon X\to Y$ a $\delta$-isometry. There is an $\eta$-isometry $g\colon Y\to G$ with $\|g(f(x))-x\|\leq2\delta\|x\|$ for all $x\in X$.
:::

:::{prf:proof}
{prf:ref}`lem-approximate-amalgamation`, applied to the identity of $X$ and $f$, gives a finite-dimensional normed space $W$ and linear isometries $j\colon X\to W$ and $k\colon Y\to W$ with $\|j(x)-k(f(x))\|\leq\delta\|x\|$ for $x\in X$. The map $j(x)\mapsto x$ is a linear isometry of $j(X)$ into $G$. So there is an $\eta$-isometry $v\colon W\to G$ with $v(j(x))=x$ for $x\in X$. Let $g=v\circ k$. Then $\|g(f(x))-x\|=\|v(k(f(x))-j(x))\|\leq(1+\eta)\delta\|x\|\leq2\delta\|x\|$.
:::

:::{prf:theorem} Isometries of Gurarij spaces
:label: thm-gurarij-near-extension

Let $G$ and $H$ be Gurarij spaces over $\mathbb{F}$, $X\subseteq G$ a finite-dimensional subspace, $f\colon X\to H$ a linear isometry, and $0<\varepsilon<1$. There is a surjective linear isometry $T\colon G\to H$ with $\|T(x)-f(x)\|\leq\varepsilon\|x\|$ for all $x\in X$.
:::

:::{prf:proof}
Let $(g_n)_{n\geq1}$ and $(h_n)_{n\geq1}$ be dense sequences in $G$ and $H$, and let $\delta_n=2^{-n-4}\varepsilon$ for $n\geq0$. We construct finite-dimensional subspaces $X_0\subseteq X_1\subseteq\cdots$ of $G$ and $Y_0\subseteq Y_1\subseteq\cdots$ of $H$ and $\delta_n$-isometries $f_n\colon X_n\to Y_n$ and $e_n\colon Y_n\to X_{n+1}$ such that $g_n\in X_n$ and $h_n\in Y_n$ for $n\geq1$ and

$$
\|e_n(f_n(x))-x\|\leq2\delta_n\|x\|\quad(x\in X_n),\qquad\|f_{n+1}(e_n(y))-y\|\leq2\delta_n\|y\|\quad(y\in Y_n).
$$

Let $X_0=X$, $Y_0=f(X)$, and $f_0=f$. If $f_n\colon X_n\to Y_n$ is given, {prf:ref}`lem-gurarij-approximate-inverse` for $G$ gives a $\delta_n$-isometry $e_n\colon Y_n\to G$ that satisfies the first inequality. Let $X_{n+1}$ be the span of $X_n$, $e_n(Y_n)$, and $g_{n+1}$. The same lemma for $H$ and $e_n\colon Y_n\to X_{n+1}$ gives a $\delta_{n+1}$-isometry $f_{n+1}\colon X_{n+1}\to H$ that satisfies the second inequality. Let $Y_{n+1}$ be the span of $Y_n$, $f_{n+1}(X_{n+1})$, and $h_{n+1}$.

For $x\in X_n$ we have

$$
f_{n+1}(x)-f_n(x)=f_{n+1}\bigl(x-e_n(f_n(x))\bigr)+\bigl(f_{n+1}(e_n(f_n(x)))-f_n(x)\bigr),
$$

so $\|f_{n+1}(x)-f_n(x)\|\leq(1+\delta_{n+1})2\delta_n\|x\|+2\delta_n(1+\delta_n)\|x\|\leq8\delta_n\|x\|$. Since $\sum_{n\geq0}8\delta_n=\varepsilon$, the limit $T(x)=\lim_mf_m(x)$ exists for all $x\in\bigcup_nX_n$, and $\|T(x)-f_n(x)\|\leq\sum_{m\geq n}8\delta_m\|x\|$ for $x\in X_n$. The map $T$ is linear, and it is isometric because $\delta_m\to0$. As $\bigcup_nX_n$ is dense in $G$, it extends to a linear isometry $T\colon G\to H$. For $x\in X=X_0$ we obtain $\|T(x)-f(x)\|\leq\varepsilon\|x\|$.

Let $y\in Y_n$. For $m\geq n$

$$
\begin{aligned}
\|T(e_m(y))-y\|&\leq\|T(e_m(y))-f_{m+1}(e_m(y))\|+\|f_{m+1}(e_m(y))-y\|\\
&\leq\sum_{l>m}8\delta_l\,\|e_m(y)\|+2\delta_m\|y\| .
\end{aligned}
$$

The right-hand side tends to $0$ for $m\to\infty$. So $y$ belongs to the range of $T$, which is closed. As $\bigcup_nY_n$ is dense in $H$, the map $T$ is surjective.
:::

:::{prf:theorem} 1-complemented subspaces of the Gurarij space
:label: thm-gurarij-projection

Let $X$ be a Banach space over $\mathbb{F}$ that is the closure of the union of subspaces $X_1\subseteq X_2\subseteq\cdots$ such that every $X_n$ is isometric to $\ell^\infty_{m}$ for some $m\geq1$. There is a Gurarij space $G$ over $\mathbb{F}$ such that $X$ is isometric to a 1-complemented subspace of $G$. In particular there is a Gurarij space over $\mathbb{F}$.
:::

:::{prf:proof}
*Extensions of a finite-dimensional space.* Let $F$ be a finite-dimensional normed space. We show that there is a sequence of finite-dimensional normed spaces $H_m$ and linear isometries $\iota_m\colon F\to H_m$ with the following property: for every linear isometry $i$ of $F$ into a finite-dimensional normed space $Y$ and every $\eta\in(0,1)$ there are $m$ and a surjective $\eta$-isometry $S\colon Y\to H_m$ with $S\circ i=\iota_m$. Choosing a complement of $i(F)$, we may assume that $Y$ is the space $F\oplus\mathbb{F}^r$ with some norm and $i(x)=(x,0)$. For every $r\geq0$ let $\Sigma_r$ be the unit sphere of a fixed norm on $F\oplus\mathbb{F}^r$. The set $\mathcal{N}_r$ of the norms on $F\oplus\mathbb{F}^r$ that extend the norm of $F$, restricted to the compact set $\Sigma_r$, is a subset of the separable metric space $C(\Sigma_r,\mathbb{R})$, so it has a countable dense subset $\mathcal{D}_r$. The spaces $F\oplus\mathbb{F}^r$ with the norms in $\mathcal{D}_r$, for all $r\geq0$, and the maps $x\mapsto(x,0)$ have the required property. Indeed, for $p\in\mathcal{N}_r$ the number $a=\min_{\Sigma_r}p$ is positive. If $q\in\mathcal{D}_r$ and $|p-q|\leq\eta a$ on $\Sigma_r$, then $|p-q|\leq\eta p$ on the whole space. So the identity is an $\eta$-isometry from the space with the norm $p$ to the space with the norm $q$.

*Construction.* We construct finite-dimensional normed spaces $G_1\subseteq G_2\subseteq\cdots$, each a subspace of the next one with the same norm, such that $X_n\subseteq G_n$ for all $n$, compatibly with the inclusions $X_n\subseteq X_{n+1}$, and linear maps $R_n\colon G_n\to X_n$ of norm at most one that are the identity on $X_n$ and such that $R_{n+1}$ extends $R_n$. When $G_n$ is constructed, we fix for it a sequence of spaces $H_{n,m}$ and isometries $\iota_{n,m}\colon G_n\to H_{n,m}$ with the property above, for $m\geq1$.

Let $G_1=X_1$, and let $R_1$ be the identity. Suppose that $G_1,\dots,G_n$ and $R_n$ are constructed. By {prf:ref}`lem-approximate-amalgamation` with $\delta=0$ there is a finite-dimensional normed space $G'$ that contains $G_n$ and $X_{n+1}$ in such a way that the two copies of $X_n$ coincide. Since $R_n$ and the identity of $X_{n+1}$ agree on $X_n$, part (2) of the lemma gives a linear map $R'\colon G'\to X_{n+1}$ of norm at most one that extends both. Now we treat one after the other the finitely many pairs $(l,m)$ with $l\leq n$ and $l+m=n+1$. Each time we replace the space $G'$ that we have reached by the space that {prf:ref}`lem-approximate-amalgamation` with $\delta=0$ gives for the inclusion $G_l\subseteq G'$ and the isometry $\iota_{l,m}\colon G_l\to H_{l,m}$. This space contains $G'$, and it contains a copy of $H_{l,m}$ in which $\iota_{l,m}$ becomes the inclusion of $G_l$. The map $R'$ extends to the larger space with values in $X_{n+1}$ and with norm at most one. Indeed, $X_{n+1}$ is isometric to a space $\ell^\infty_d$, so a linear map into $X_{n+1}$ has norm at most one if and only if its $d$ coordinates are functionals of norm at most one, and these extend by {prf:ref}`thm-hahn-banach`. After the last step let $G_{n+1}=G'$ and $R_{n+1}=R'$.

Let $G$ be the completion of $\bigcup_nG_n$. It is a separable Banach space, and it contains the closure of $\bigcup_nX_n$, which is $X$. The maps $R_n$ define together a linear map $R\colon G\to X$ of norm at most one that is the identity on $X$. So $X$ is 1-complemented in $G$.

*The space $G$ is a Gurarij space.* Let $B$ be a subspace of a finite-dimensional normed space $Y$, $u\colon B\to G$ a linear isometry, and $0<\varepsilon<1$. Choose a linear projection $L$ of $Y$ onto $B$, and let $0<\delta<1$ be such that $\delta(1+3\|L\|)\leq\varepsilon$. Approximating the images of the elements of a basis of $B$ by elements of $\bigcup_nG_n$, we find $l$ and a linear map $w\colon B\to G_l$ with $\|w(b)-u(b)\|\leq\delta\|b\|$ for $b\in B$. Then $w$ is a $\delta$-isometry. {prf:ref}`lem-approximate-amalgamation`, applied to the inclusion $B\subseteq Y$ and $w$, gives a finite-dimensional normed space $W$ and linear isometries $j\colon Y\to W$ and $k\colon G_l\to W$ with $\|j(b)-k(w(b))\|\leq\delta\|b\|$ for $b\in B$. By the choice of the sequence $(H_{l,m})_m$ there are $m$ and a $\delta$-isometry $S\colon W\to H_{l,m}$ with $S\circ k=\iota_{l,m}$. By the construction there is a linear isometry $\tau\colon H_{l,m}\to G_{l+m}$ such that $\tau\circ\iota_{l,m}$ is the inclusion of $G_l$. Let $v_0=\tau\circ S\circ j\colon Y\to G$. This is a $\delta$-isometry, and for $b\in B$

$$
\|v_0(b)-u(b)\|\leq\|\tau(S(j(b)-k(w(b))))\|+\|w(b)-u(b)\|\leq(1+\delta)\delta\|b\|+\delta\|b\|\leq3\delta\|b\| .
$$

Let $v(y)=v_0(y)+(u-v_0)(L(y))$ for $y\in Y$. Then $v$ extends $u$, and

$$
\bigl|\|v(y)\|-\|y\|\bigr|\leq\delta\|y\|+3\delta\|L\|\,\|y\|\leq\varepsilon\|y\| .
$$

So $v$ is an $\varepsilon$-isometry.

The last claim of the theorem is the case $X=X_n=\mathbb{F}$.
:::

:::{prf:corollary} The Gurarij space
:label: cor-gurarij-space

1. There is a Gurarij space over $\mathbb{F}$, and it is unique up to surjective linear isometries.
2. The norm of the Gurarij space is almost transitive, and the Gurarij space is not isometric to a Hilbert space.
3. The space of the convergent sequences $x=(x_n)_{n\geq1}$ of complex numbers with $\lim_nx_n=\frac12x_1$, with the supremum norm, is isometric to a 1-complemented subspace of the complex Gurarij space. The complex Gurarij space is not isometric to a 1-complemented subspace of a C*-algebra. In particular it is not isometric to a C*-algebra.
:::

:::{prf:proof}
(1) The existence is {prf:ref}`thm-gurarij-projection`, and the uniqueness is {prf:ref}`thm-gurarij-near-extension` with $X=\{0\}$.

(2) Let $x$ and $y$ be unit vectors of a Gurarij space $G$. {prf:ref}`thm-gurarij-near-extension`, applied to the span of $x$ and the isometry $\lambda x\mapsto\lambda y$, gives for every $\varepsilon\in(0,1)$ a surjective linear isometry $T$ of $G$ with $\|T(x)-y\|\leq\varepsilon$. The definition, applied to the subspace $\{0\}$ of $\ell^\infty_2$, gives for every $\varepsilon\in(0,1)$ an $\varepsilon$-isometry of $\ell^\infty_2$ into $G$. The images $u$ and $v$ of $(1,0)$ and $(0,1)$ satisfy $\|u+v\|^2+\|u-v\|^2\leq2(1+\varepsilon)^2$ and $2\|u\|^2+2\|v\|^2\geq4(1-\varepsilon)^2$. For small $\varepsilon$ this contradicts the parallelogram law ({prf:ref}`prop-parallelogram-law`).

(3) Let $E$ be the space of {prf:ref}`prop-hyperplane-convergent-sequences`. For $n\geq1$ let $E_n$ be the space of the sequences $x\in E$ with $x_k=\frac12x_1$ for all $k>n$. The first $n$ coordinates identify $E_n$ isometrically with $\ell^\infty_n$, and $E_n\subseteq E_{n+1}$. If $x\in E$, the sequence $(x_1,\dots,x_n,\frac12x_1,\frac12x_1,\dots)$ belongs to $E_n$, and for $n\to\infty$ it converges to $x$. So $E$ is the closure of the union of the spaces $E_n$. By {prf:ref}`thm-gurarij-projection` and (1) the space $E$ is isometric to a 1-complemented subspace of the complex Gurarij space $G$. If $G$ were isometric to a 1-complemented subspace of a C*-algebra, so would be $E$, which contradicts {prf:ref}`prop-hyperplane-convergent-sequences`(2).
:::

(sec-am-space-complexifications)=
## Complexifications of AM-spaces

There are infinite-dimensional real AM-spaces with almost transitive norm. The complexification of such a space is never isometric to a 1-complemented subspace of a C*-algebra.

:::{prf:theorem} Complexifications of AM-spaces with almost transitive norm
:label: thm-am-space-complexification

Let $V$ be a real AM-space of dimension greater than one with almost transitive norm. The complexification $V_{\mathbb{C}}$ is not isometric to a 1-complemented subspace of a C*-algebra.
:::

:::{prf:proof}
*Representation.* By {prf:ref}`prop-am-al-duality` the dual $V^*$ is an AL-space and $V^{**}$ is an AM-space with unit. By {prf:ref}`thm-kakutani-am` we may identify $V^{**}$, as a Banach lattice, with $C(K,\mathbb{R})$ for a compact Hausdorff space $K$. By {prf:ref}`thm-dual-banach-lattice`(5) the canonical embedding $V\to C(K,\mathbb{R})$ is an isometric lattice homomorphism. So we may regard $V$ as a closed vector sublattice of $C(K,\mathbb{R})$. Its complex-linear extension preserves the modulus ({prf:ref}`prop-complex-banach-lattice`(2)). So $V_{\mathbb{C}}$ is the space of the functions $x+iy\in C(K,\mathbb{C})$ with $x,y\in V$, with the supremum norm, and $|z|\in V$ for every $z\in V_{\mathbb{C}}$.

For $k\in K$ let $\varphi_k$ be the functional $z\mapsto z(k)$ on $V_{\mathbb{C}}$, and let $K'=\{k\in K:\|\varphi_k\|=1\}$. For $z\in V_{\mathbb{C}}$, $z\neq0$, there is $k\in K$ with $|z(k)|=\|z\|$. Then $\|\varphi_k\|=1$. So

$$
\|z\|=\max_{k\in K'}|z(k)|\qquad(z\in V_{\mathbb{C}},\ z\neq0).
$$ (eq-am-space-norming)

*The functionals $\varphi_k$.* Let $k\in K'$. We show that $\varphi_k$ satisfies the assumption of {prf:ref}`lem-contractive-projection-product`. Let $y\in V_{\mathbb{C}}$ with $\|y\|\leq1$ and $y(k)=0$, and let $0<\delta<1$. There is $z\in V_{\mathbb{C}}$ with $\|z\|\leq1$ and $|z(k)|\geq1-\delta$. Let $v=|z|$ and $u=(v-|y|)^+$. These functions belong to $V$, and $1-\delta\leq u(k)=v(k)\leq1$. At every point of $K$ either $u=0$ or $u+|y|=v$. So $|u\pm y|\leq\max\{v,|y|\}\leq1$.

*Products.* Suppose that there are a C*-algebra $A$, a linear isometry $J\colon V_{\mathbb{C}}\to A$, and a linear map $Q\colon A\to V_{\mathbb{C}}$ with $\|Q\|\leq1$ and $QJ=1$. Let $V'$ be the space of the restrictions to $K'$ of the functions in $V$. By {eq}`eq-am-space-norming` the restriction is an isometry, so $V'$ is a closed vector sublattice of the space $\ell^\infty(K',\mathbb{R})$ of the bounded functions on $K'$. Let $v\in V$. By the lemma the element $Q(J(v)J(v)^*J(v))$ of $V_{\mathbb{C}}$ has the value $v(k)^3$ at every $k\in K'$. So the real part of this element is a function in $V$ whose restriction to $K'$ is the cube of the restriction of $v$. Hence $V'$ contains the cubes of its elements. By polarization ({prf:ref}`prop-multilinear-polarization`) it contains $fgh$ for all $f,g,h\in V'$. So for $f\in V'$ it contains $f^{2m+1}$ for all $m\geq0$, and $fp(f^2)$ for every polynomial $p$ with real coefficients.

Let $f\in V'$ with $f\geq0$. By {prf:ref}`thm-weierstrass-approximation` there are polynomials $p_n$ that converge to $t\mapsto\sqrt{t}$ uniformly on $[0,\|f\|^2]$. Then $fp_n(f^2)$ converges uniformly to $f^2$, so $f^2\in V'$. For any $f\in V'$ we have $f^2=(f^+)^2+(f^-)^2\in V'$. Since $2fg=(f+g)^2-f^2-g^2$, the space $V'$ is closed under products.

*Conclusion.* So $V'+iV'$ is a closed subalgebra of the C*-algebra of the bounded complex functions on $K'$ that contains the adjoints of its elements. It is a commutative C*-algebra with self-adjoint part $V'$. By {prf:ref}`thm-commutative-gelfand-naimark` it is isomorphic to $C_0(S,\mathbb{C})$ for a locally compact Hausdorff space $S$, and then $V'$ is isometric to $C_0(S,\mathbb{R})$. So $V$ is isometric to $C_0(S,\mathbb{R})$. Since $\dim V>1$, the space $S$ has at least two points. By {prf:ref}`thm-real-c0-not-almost-transitive` the norm of $V$ is not almost transitive, a contradiction.
:::

(sec-jb-triples-transitive-norm)=
## JB*-triples

C*-algebras, their 1-complemented subspaces, and Hilbert spaces belong to a larger class of Banach spaces, which is defined by a product of three variables.

:::{prf:definition} JB*-triple
:label: def-jb-triple

A *JB*-triple* is a complex Banach space $U$ with a continuous map $(x,y,z)\mapsto\{x,y,z\}$ from $U\times U\times U$ to $U$ that is linear in $x$ and $z$, conjugate linear in $y$, and has the following properties, where $D(x,y)$ is the operator $z\mapsto\{x,y,z\}$ on $U$.

1. $\{x,y,z\}=\{z,y,x\}$ for all $x,y,z\in U$.
2. For all $a,b,c,x,y\in U$

   $$
   \{x,y,\{a,b,c\}\}=\{\{x,y,a\},b,c\}-\{a,\{y,x,b\},c\}+\{a,b,\{x,y,c\}\}.
   $$
3. For every $x\in U$ the spectrum of $D(x,x)$ is contained in $[0,\infty)$, and $\exp(itD(x,x))$ is an isometry for every $t\in\mathbb{R}$.
4. $\|\{x,x,x\}\|=\|x\|^3$ for all $x\in U$.

We also say that a complex Banach space is a JB*-triple if there is such a map for its norm.
:::

:::{prf:proposition} C*-algebras are JB*-triples
:label: prop-cstar-jb-triple

Every C*-algebra is a JB*-triple with the product $\{x,y,z\}=\frac12(xy^*z+zy^*x)$. For a commutative C*-algebra $C_0(S,\mathbb{C})$ this is $\{f,g,h\}=f\overline{g}h$.
:::

:::{prf:proof}
Let $A\neq\{0\}$ be a C*-algebra. The product is continuous, and (1) is clear.

(2) Let $D=D(x,y)$ and $D'=D(y,x)$. Then $Da=\frac12(xy^*a+ay^*x)$ and $(D'b)^*=\frac12(b^*xy^*+y^*xb^*)$, and therefore

$$
(Da)b^*c-a(D'b)^*c+ab^*(Dc)=\tfrac12(xy^*ab^*c+ab^*cy^*x)=D(ab^*c),
$$

because the terms $\frac12ay^*xb^*c$ and $\frac12ab^*xy^*c$ cancel. Exchanging $a$ and $c$ and adding, we obtain (2).

(3) If $A$ has no unit, we work in the unitisation of $A$ ({prf:ref}`prop-unitisation`), in which $A$ is an ideal. Let $h=xx^*$ and $k=x^*x$. For $b$ in the unitisation let $L_b$ and $R_b$ be the operators $a\mapsto ba$ and $a\mapsto ab$ on $A$. Then $D(x,x)=\frac12(L_h+R_k)$, and $L_h$ and $R_k$ commute. For $s\in\mathbb{C}$ we obtain from {prf:ref}`thm-exponential-sum` and the exponential series

$$
\exp(sD(x,x))a=\exp(\tfrac s2h)\,a\,\exp(\tfrac s2k)\qquad(a\in A).
$$

For $s=it$ with $t\in\mathbb{R}$ the two factors are unitary ({prf:ref}`prop-exponential-involution`), so $\exp(itD(x,x))$ is an isometry. For $s=-t$ with $t\geq0$ the factors have norm at most one, since $h$ and $k$ are positive. So $\|\exp(-tD(x,x))\|\leq1$. Let $\lambda$ be a point of the spectrum of $D(x,x)$. By {prf:ref}`thm-exponential-spectrum` the number $e^{s\lambda}$ belongs to the spectrum of $\exp(sD(x,x))$, so $|e^{s\lambda}|\leq\|\exp(sD(x,x))\|$. For $s=it$ and all $t\in\mathbb{R}$ this shows that $\lambda$ is real, and for $s=-1$ that $\lambda\geq0$.

(4) We have $\{x,x,x\}=xx^*x$, and $\|xx^*x\|^2=\|x^*xx^*xx^*x\|=\|(x^*x)^3\|=\|x^*x\|^3=\|x\|^6$.
:::

The following facts are given here without proof.

:::{prf:theorem} Isometries, projections, biduals, and unit balls
:label: thm-jb-triple-facts

Let $U$ be a JB*-triple.

1. If $T$ is a surjective linear isometry of $U$ onto a JB*-triple, then $T\{x,y,z\}=\{Tx,Ty,Tz\}$ for all $x,y,z\in U$.
2. If $P$ is a contractive projection on $U$, its range $P(U)$ is a JB*-triple with the norm of $U$ and the product $(x,y,z)\mapsto P\{x,y,z\}$.
3. The bidual $U^{**}$ is a JB*-triple with a product that extends the product of $U$.
4. If $X$ is a complex Banach space with open unit ball $B$, and for all $x,y\in B$ there is a bijective map $B\to B$ that is holomorphic together with its inverse and maps $x$ to $y$, then $X$ is a JB*-triple.
:::

:::{prf:corollary} Spaces without triple product
:label: cor-spaces-without-triple-product

1. Let $X\neq\{0\}$ be a complex Banach space such that $X^{**}$ is isometric to $C(K,\mathbb{C})$ for a compact Hausdorff space $K$. Then $X$ is a JB*-triple if and only if it is isometric to a 1-complemented subspace of a C*-algebra.
2. The following complex Banach spaces are not JB*-triples: the space of the convergent sequences $x=(x_n)_{n\geq1}$ of complex numbers with $\lim_nx_n=\frac12x_1$; the complex Gurarij space; the complexification of a real AM-space of dimension greater than one with almost transitive norm.
3. If $B$ is the open unit ball of one of the spaces in (2), there are $x,y\in B$ such that no bijective map $B\to B$ that is holomorphic together with its inverse maps $x$ to $y$.
:::

:::{prf:proof}
(1) C*-algebras are JB*-triples by {prf:ref}`prop-cstar-jb-triple`, so their 1-complemented subspaces are JB*-triples by {prf:ref}`thm-jb-triple-facts`(2). Conversely let $X$ be a JB*-triple. By {prf:ref}`thm-jb-triple-facts`(3) its bidual is a JB*-triple with a product that extends the product of $X$. By {prf:ref}`thm-jb-triple-facts`(1) the surjective isometry $X^{**}\to C(K,\mathbb{C})$ carries this product to the product $f\overline{g}h$. So for $f\in X$, regarded as a function on $K$, the function $|f|^2f=\{f,f,f\}$ belongs to $X$. By {prf:ref}`thm-one-complemented-l1-preduals` the space $X$ is isometric to a 1-complemented subspace of a C*-algebra.

(2) The first space, which we call $E$, is an $L^1$-predual that is not isometric to a 1-complemented subspace of a C*-algebra ({prf:ref}`prop-hyperplane-convergent-sequences`). By {prf:ref}`lem-l1-predual-bidual` and (1) it is not a JB*-triple. The space $E$ is isometric to a 1-complemented subspace of the complex Gurarij space, by {prf:ref}`cor-gurarij-space`(3). So the complex Gurarij space is not a JB*-triple, by {prf:ref}`thm-jb-triple-facts`(2). Let $V$ be a real AM-space as in the statement. As in the proof of {prf:ref}`thm-am-space-complexification` the bidual $V^{**}$ is isometric, as a Banach lattice, to $C(K,\mathbb{R})$ for a compact Hausdorff space $K$. By {prf:ref}`prop-complex-banach-lattice`(5), applied to $V$ and to $V^*$, the bidual of $V_{\mathbb{C}}$ is isometric to the complexification of $V^{**}$, which is $C(K,\mathbb{C})$. By (1) and {prf:ref}`thm-am-space-complexification` the space $V_{\mathbb{C}}$ is not a JB*-triple.

(3) This follows from (2) and {prf:ref}`thm-jb-triple-facts`(4).
:::

The norm of a Hilbert space $H$ is transitive ({prf:ref}`ex-hilbert-space-transitive`). Every complex Hilbert space $H\neq\{0\}$ is a JB*-triple, because it is isometric to a 1-complemented subspace of the C*-algebra of the bounded operators on $H$. Indeed, for a unit vector $e$ the map that sends $x\in H$ to the operator $z\mapsto\langle z,e\rangle x$ is an isometry, and $T\mapsto Te$ is a left inverse of norm one. Other JB*-triples with transitive norm exist already among the commutative C*-algebras.

:::{prf:theorem} JB*-triples with transitive norm
:label: thm-transitive-jb-triples

1. There is a separable JB*-triple with almost transitive norm that is not isometric to a Hilbert space.
2. There is a JB*-triple with transitive norm that is not isometric to a Hilbert space.

Both can be chosen among the commutative C*-algebras.
:::

:::{prf:proof}
Commutative C*-algebras are JB*-triples by {prf:ref}`prop-cstar-jb-triple`, and {prf:ref}`cor-transitive-commutative-cstar` gives the examples: the algebra $C_0(P\setminus\{p\},\mathbb{C})$ for the pseudo-arc $P$ and $p\in P$ in (1), and an algebra $C_0(L,\mathbb{C})$ with transitive norm in (2).
:::

% history

Every separable $L^1$-predual is the closure of the union of an increasing sequence of subspaces that are isometric to spaces $\ell^\infty_n$. Lazar and Lindenstrauss proved this for real scalars in 1966 (Theorem 2, p. 206 of {cite}`LazarLindenstrauss1966`); see also Theorem 3.2, p. 178 of {cite}`LazarLindenstrauss1971`. They deduced it from results of Michael and Pełczyński and from the theorem that a Banach space is an $L^1$-predual if and only if every finite subset can be approximated by points of a subspace that is nearly isometric to a space $\ell^\infty_n$. They remarked that this theorem and its proof are also valid for complex scalars (Theorem 1 and the text before it, p. 205 of {cite}`LazarLindenstrauss1966`). Lusky quotes the result on increasing sequences for complex scalars (p. 105 of {cite}`Lusky2004`). The space that is now named after Gurarij was constructed in an article of Gurarij of 1966 (Theorem 2, p. 803 of {cite}`Gurarij1966`). The article also shows that for any two points $x$ and $y$ of the unit sphere and every $\varepsilon>0$ the space has a linear automorphism $U$ with $Ux=y$, $\|U\|\leq1+\varepsilon$, and $\|U^{-1}\|\leq1+\varepsilon$. So a separable Banach space with this property need not be isomorphic to a Hilbert space. This answered in the negative a question close to Mazur's problem, which asks whether a separable Banach space with a transitive norm is isometric to a Hilbert space (Problem 2 and Theorem 8, p. 806 of {cite}`Gurarij1966`). Gurarij also proved that for every $\varepsilon>0$ there is an isomorphism $\Phi$ between any two Gurarij spaces with $\|\Phi\|\leq1+\varepsilon$ and $\|\Phi^{-1}\|\leq1+\varepsilon$ (Theorems 3 and 4, pp. 803–804 of {cite}`Gurarij1966`). The uniqueness of the space up to isometry was proved by Lusky in 1976 (Theorem 3 of {cite}`Lusky1976`). Lusky also proved that the isometries act transitively on the smooth points of the unit sphere (Addendum of {cite}`Lusky1976`). Kubiś and Solecki found an elementary proof of the uniqueness, and the proof on this page follows theirs (Section 2 of {cite}`KubisSolecki2013`). Wojtaszczyk showed that every separable $L^1$-predual is isometric to a 1-complemented subspace of a Gurarij space (p. 207 of {cite}`Wojtaszczyk1972`). Conversely every 1-complemented subspace of the Gurarij space is an $L^1$-predual, so the Gurarij space itself is one (Theorem 3.21 of {cite}`Kubis2015`). For real scalars, the hyperplanes of the space of convergent sequences were studied by Casini, Miglierina, and Piasecki, who determined which of them are 1-complemented and computed the least norm of a projection (Propositions 2.2 and 2.3 of {cite}`CasiniMiglierinaPiasecki2015`).

JB*-triples were introduced by Kaup, who proved that they correspond to the bounded symmetric domains in complex Banach spaces (Theorem 5.4 of {cite}`Kaup1983`). That C*-algebras are JB*-triples with the product of {prf:ref}`prop-cstar-jb-triple` is stated by him without proof (pp. 522–523 of {cite}`Kaup1983`; p. 96 of {cite}`Kaup1984`). That the range of a contractive projection on a C*-algebra, and more generally on a JB*-triple, carries a triple product was proved by Friedman and Russo, by Kaup, and by Stachó (pp. 139–143 of {cite}`FriedmanRusso1986`; {cite}`Kaup1984`; Corollary 2.4, p. 105 of {cite}`Stacho1982`). Stachó's result is that the range has a symmetric open unit ball if the whole space, a complex Banach space, has one. By the theorem of Kaup on symmetric domains (Theorem 5.4 and the text before it, p. 523 of {cite}`Kaup1983`) a complex Banach space is a JB*-triple if and only if its open unit ball is symmetric. So Stachó's result also says that the range of a contractive projection on a JB*-triple is a JB*-triple, but it does not give the formula for the product. That the bidual of a JB*-triple is a JB*-triple was proved by Dineen (Theorem 1, p. 68 of {cite}`Dineen1986`). Rosenthal conjectured that every separable complex $L^1$-predual is complemented in a C*-algebra. In 2004 Lusky published a proof, with a projection of norm one and the CAR algebra (pp. 103–104 of {cite}`Lusky2004`). The gap in the proof and the counterexample of {prf:ref}`prop-hyperplane-convergent-sequences` are in a preprint of Lupini posted on Zenodo {cite:p}`LupiniCrooked2026`, which has not been refereed. The counterexample concerns only projections of norm one. It does not refute the conjecture itself, since the hyperplane is the range of a projection of norm $\frac85$ on a commutative C*-algebra.

In 2000 Becerra Guerrero and Rodríguez Palacios asked whether every JB*-triple with transitive norm is a Hilbert space. They showed that one may ask the same for almost transitive norms and separable spaces, and recalled a theorem of Tarasov by which the separable JB*-triples with transitive norm are Hilbert spaces (pp. 113–116 of {cite}`BecerraRodriguez2000`). Cabello Sánchez constructed real AM-spaces of infinite dimension with almost transitive norm (pp. 517–519 of {cite}`CabelloSanchez1998`). Rambla derived a negative answer to the question from Lusky's theorem, with the complex Gurarij space and a complex AM-space as examples (p. 660 of {cite}`Rambla2006`). The preprint shows that the complex Gurarij space and the complexifications of the real spaces of Cabello Sánchez are not JB*-triples. The answer is negative all the same. Becerra Guerrero and Rodríguez Palacios had noted that an affirmative answer would imply Wood's conjecture on the norm of $C_0(L)$ (p. 120 of {cite}`BecerraRodriguez2000`), and this conjecture was refuted by Kawamura {cite:p}`Kawamura2005` and Rambla with the pseudo-arc. The ultrapowers of Greim and Rajagopalan {cite:p}`GreimRajagopalan1997` then give an example with transitive norm.

The spaces $C_{\mathbb{T}}(S)$ of {prf:ref}`thm-one-complemented-l1-preduals`(3) were studied by Olsen in 1974 under the name of complex $C_\sigma$-spaces. He proved that they are the complex $L^1$-preduals for which the extreme points of the unit ball of the dual space, together with $0$, form a weak* closed set (Theorem 12, p. 246 of {cite}`Olsen1974`). Friedman and Russo proved in 1982 that every 1-complemented subspace of a commutative C*-algebra is isometric to such a space, and they also computed products under a contractive projection in this case (Theorem 5, p. 72, and Corollary 2.3, p. 68 of {cite}`FriedmanRusso1982`). Kaup represented the abelian JB*-triples in the same way (Corollary 1.11, p. 507 of {cite}`Kaup1983`).

On this page {prf:ref}`lem-contractive-projection-product` replaces the theorems on JB*-triples that the preprint uses, so that only {prf:ref}`cor-spaces-without-triple-product` rests on them.
