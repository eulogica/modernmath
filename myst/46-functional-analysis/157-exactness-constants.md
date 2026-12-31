(sec-exactness-constants-of-operator-spaces)=
# Exactness constants of operator spaces

The exactness constant of an operator space measures how well its finite-dimensional subspaces embed in algebras of matrices. The constant
is one if and only if all these subspaces are arbitrarily close to spaces of matrices. A C*-algebra has the constant one if it is exact, and
an infinite constant otherwise.

For example, take two free generators of the free group on two generators, and their inverses. In the reduced C*-algebra of the group the
four corresponding unitary elements span a space of dimension four with the exactness constant $1$. In the full C*-algebra they span another
space of dimension four, and its exactness constant is at least $2/\sqrt3$ ({prf:ref}`prop-full-free-group-not-exact`). So the full
C*-algebra is not exact.

This page contains, as its main results, the description of the exactness constant as the best constant for the lifting of tensors from a
quotient of a C*-algebra ({prf:ref}`thm-exactness-constant-tensor`), the theorem that a C*-algebra is exact if and only if its exactness
constant is finite, and then the constant is one ({prf:ref}`prop-subspaces-exact-algebras`), and an estimate for the strong distance of the
members of a weakly convergent sequence to its limit, by the exactness constants of the limit and of its dual
({prf:ref}`thm-continuity-points-exactness`). It follows that among the operator spaces of a given finite dimension weak convergence to a
limit implies strong convergence if and only if the limit and its dual are both $1$-exact.

It also contains the definition of the exactness constant ({prf:ref}`def-exactness-constant`), its behaviour under small changes of the
space and under products, matrices, and continuous functions ({prf:ref}`prop-exactness-constant-distance` and
{prf:ref}`prop-exactness-constant-operations`), increasing sequences of compressions to spaces of matrices
({prf:ref}`lem-increasing-compressions`), a formula for distances in the minimal tensor product ({prf:ref}`lem-approximate-unit-distance`),
subalgebras of exact C*-algebras and nuclear C*-algebras ({prf:ref}`cor-exact-algebras-permanence`), a proof that the full C*-algebra of a
free group with at least two generators is not exact ({prf:ref}`prop-full-free-group-not-exact`), unital embeddings of operator systems
({prf:ref}`prop-exactness-constant-systems`), the weak density of the spaces of matrices ({prf:ref}`prop-matricial-objects-dense`), the set
of the $1$-exact spaces ({prf:ref}`cor-one-exact-locus`), and the columns and the rows of the matrix algebras
({prf:ref}`ex-column-row-continuity`).

**Conventions.** All linear spaces are complex, inner products are linear in the first variable, and ideals of C*-algebras are closed and
two-sided. Operator spaces, their matrix norms, completely bounded maps, and operator systems are those of
[](#sec-operator-spaces-and-operator-systems). For a linear map $u\colon E\to F$ let $u_k\colon M_k(E)\to M_k(F)$ be the map that applies
$u$ to every entry. If $u$ is injective, then $u^{-1}$ is the map $u(E)\to E$, and $u(E)$ has the matrix norms of a subspace of $F$. For
$a\in M_k$ and $x\in E$ the matrix $a\otimes x\in M_k(E)$ has the entries $a_{pq}x$. Every linear map between operator spaces of finite
dimension is completely bounded ({prf:ref}`prop-finite-dimensional-cb`). For a basis $e_1,\dots,e_n$ of $E$ the coordinate functionals are
$e_1^*,\dots,e_n^*$. If $x=\sum_ja_j\otimes e_j$ is an element of $M_k(E)$, then $a_j=(e_j^*)_k(x)$, and so

$$
\|a_j\|\leq\|e_j^*\|\,\|x\|\qquad\text{for }j\leq n
$$ (eq-exactness-coefficients)

by {prf:ref}`prop-cb-functional`(1). The sets $OS_n$, $OSy_n$, and $HH_n$ with their strong and weak topologies are those of
[](#sec-completely-bounded-banach-mazur-distance).

Let $E$ be an operator space, and let $B$ be a C*-algebra. The algebraic tensor product $E\odot B$ has the minimal tensor norm
({prf:ref}`def-minimal-tensor-operator-spaces`), which is denoted by $\|\cdot\|_{\min}$ or by $\|\cdot\|$. We identify $E\odot M_k$ with
$M_k(E)$, where $x\otimes a$ corresponds to $a\otimes x$. If $E\subseteq B(H)$, both norms are the norm of the operators on
$H\otimes\mathbb{C}^k=H^k$. In the same way $M_k\odot B=M_k(B)$, and the norm is that of the C*-algebra $M_k(B)$.

(sec-exactness-constant-rules)=
## Definition and first rules

:::{prf:definition} Exactness constant
:label: def-exactness-constant

An operator space is *matricial* if it is completely isometric to a linear subspace of $M_N$ for some $N\geq1$. An operator system is
*matricial* if there is a unital completely isometric isomorphism of it onto an operator system in some $M_N$, $N\geq1$, that contains the
unit of $M_N$.

Let $E\neq\{0\}$ be an operator space of finite dimension $n$. The *exactness constant* of $E$ is

$$
\operatorname{ex}(E)=\inf\bigl\{\|u\|_{\mathrm{cb}}\|u^{-1}\|_{\mathrm{cb}}:N\geq1,\ u\colon E\to M_N\text{ linear and injective}\bigr\},
$$

where $u^{-1}$ is the map $u(E)\to E$. So $\operatorname{ex}(E)$ is the infimum of the distances $d_{\mathrm{cb}}(E,F)$ of $E$ to the
matricial operator spaces $F$ of dimension $n$. Such spaces exist, for example the first column of $M_n$, and so $\operatorname{ex}(E)\leq
n^2$ by {prf:ref}`prop-level-distances`(4). If $E'\neq\{0\}$ is a linear subspace of $E$ and $u\colon E\to M_N$ is injective, then the
restriction $u'$ of $u$ to $E'$ satisfies $\|u'\|_{\mathrm{cb}}\leq\|u\|_{\mathrm{cb}}$ and
$\|u'^{-1}\|_{\mathrm{cb}}\leq\|u^{-1}\|_{\mathrm{cb}}$. Hence $\operatorname{ex}(E')\leq\operatorname{ex}(E)$. We can therefore define

$$
\operatorname{ex}(X)=\sup\bigl\{\operatorname{ex}(E):E\subseteq X\text{ a linear subspace with }0<\dim E<\infty\bigr\}\leq\infty
$$

for every operator space $X\neq\{0\}$, and for spaces of finite dimension the two definitions agree. Let $\operatorname{ex}(\{0\})=1$. The
operator space $X$ is *exact* if $\operatorname{ex}(X)<\infty$, and it is *$1$-exact* if $\operatorname{ex}(X)=1$.
:::

For a C*-algebra the word *exact* already has a meaning, by exact sequences of tensor products ({prf:ref}`def-gex-exact`). An exact
C*-algebra is always one in that sense. By {prf:ref}`prop-subspaces-exact-algebras` the two meanings agree.

:::{prf:proposition} Exactness constant and distance
:label: prop-exactness-constant-distance

Let $n\geq1$.

1. We have $\operatorname{ex}(E)\geq1$ for every operator space $E$. If $E,F\in OS_n$, then

   $$
     \operatorname{ex}(E)\leq d_{\mathrm{cb}}(E,F)\operatorname{ex}(F).
   $$
1. Let $\mathcal{X}$ be one of the sets $OS_n$, $OSy_n$, and $HH_n$. Then $|\log\operatorname{ex}(E)-\log\operatorname{ex}(F)|\leq\log
   d_{\mathrm{cb}}(E,F)$ for all $E,F\in\mathcal{X}$. So the function $E\mapsto\operatorname{ex}(E)$ is continuous on $\mathcal{X}$ for the
   strong topology, and for every $c\geq1$ the set $\{E\in\mathcal{X}:\operatorname{ex}(E)\leq c\}$ is strongly closed. In particular the
   set of the $1$-exact points of $\mathcal{X}$ is strongly closed.
1. A point of $OS_n$ is $1$-exact if and only if it belongs to the closure of the set of the matricial operator spaces of dimension $n$ in
   the strong topology.
:::

:::{prf:proof}
(1) Let $E\neq\{0\}$ have finite dimension, and let $u\colon E\to M_N$ be injective. Then $u^{-1}u$ is the identity of $E$, and so
$1\leq\|u\|_{\mathrm{cb}}\|u^{-1}\|_{\mathrm{cb}}$ by {prf:ref}`prop-cb-norm-operator-spaces`(3). This gives $\operatorname{ex}(E)\geq1$,
and for other spaces the claim follows from the definition. Let $E,F\in OS_n$, let $R\colon E\to F$ be a linear bijection, and let $v\colon
F\to M_N$ be linear and injective. Then $u=vR$ is injective, and $u^{-1}=R^{-1}v^{-1}$. So

$$
\operatorname{ex}(E)\leq\|u\|_{\mathrm{cb}}\|u^{-1}\|_{\mathrm{cb}}\leq\|R\|_{\mathrm{cb}}\|R^{-1}\|_{\mathrm{cb}}\cdot\|v\|_{\mathrm{cb}}\|v^{-1}\|_{\mathrm{cb}}.
$$

The infimum over $R$ and $v$ is the claim.

(2) For $OS_n$ and $HH_n$ the inequality is (1), applied to $(E,F)$ and to $(F,E)$. The distance of two operator systems as points of
$OSy_n$ is at least their distance as points of $OS_n$ ({prf:ref}`def-cb-banach-mazur`), so the inequality holds for $OSy_n$ too. Since
$\log d_{\mathrm{cb}}$ is a metric for the strong topology ({prf:ref}`prop-level-distances`(5), and {prf:ref}`def-homogeneous-hilbertian`
for $HH_n$), the function is continuous, and the sets are closed.

(3) By definition, $\operatorname{ex}(E)$ is the infimum of the numbers $d_{\mathrm{cb}}(E,F)$ over the matricial spaces $F\in OS_n$. It is
$1$ if and only if there are matricial spaces $F$ with $\log d_{\mathrm{cb}}(E,F)$ arbitrarily small.
:::

:::{prf:proposition} Subspaces, products, matrices, and functions
:label: prop-exactness-constant-operations

Let $X$ and $Y$ be operator spaces different from $\{0\}$.

1. If there is a complete isometry $Y\to X$, then $\operatorname{ex}(Y)\leq\operatorname{ex}(X)$.
1. Let $m\geq1$, let $X_1,\dots,X_m$ be operator spaces different from $\{0\}$, and let $\prod_iX_i$ be their product
   ({prf:ref}`prop-operator-space-sums`). Then $\operatorname{ex}(\prod_iX_i)=\max_i\operatorname{ex}(X_i)$.
1. Let $d\geq1$. Then $\operatorname{ex}(M_d(X))=\operatorname{ex}(X)$, where $M_d(X)$ is the operator space of
   {prf:ref}`prop-operator-space-matrix-norms`(4).
1. Let $T\neq\emptyset$ be a locally compact Hausdorff space, and let $C_0(T,X)$ be the space of the continuous functions $f\colon T\to X$
   for which $\{t\in T:\|f(t)\|\geq\varepsilon\}$ is compact for every $\varepsilon>0$, as a linear subspace of the product $\prod_{t\in
   T}X$. Then $\operatorname{ex}(C_0(T,X))=\operatorname{ex}(X)$.

In particular, all non-zero linear subspaces of $M_d$ and of $C_0(T,M_d)$ are $1$-exact.
:::

:::{prf:proof}
(1) A complete isometry $Y\to X$ maps every subspace $E$ of $Y$ of finite dimension onto a subspace of $X$ that is completely isometric to
$E$ and so has the same exactness constant.

(2) For $j\leq m$ the map $X_j\to\prod_iX_i$ that takes $x$ to the family with the coordinate $x$ at the place $j$ and with the coordinates
$0$ elsewhere is a complete isometry by {prf:ref}`prop-operator-space-sums`(1). So (1) gives
$\operatorname{ex}(X_j)\leq\operatorname{ex}(\prod_iX_i)$. For the other inequality let $c=\max_i\operatorname{ex}(X_i)$ be finite, let
$\varepsilon>0$, and let $E\neq\{0\}$ be a subspace of $\prod_iX_i$ of finite dimension. There are subspaces $E_i\neq\{0\}$ of $X_i$ of
finite dimension with $E\subseteq\prod_iE_i$. Let $u_i\colon E_i\to M_{N_i}$ be injective with $\|u_i\|_{\mathrm{cb}}=1$ and
$\|u_i^{-1}\|_{\mathrm{cb}}\leq c+\varepsilon$. Let $N=\sum_iN_i$, and let $\iota\colon\prod_iM_{N_i}\to M_N$ be the $*$-homomorphism that
takes a family to the matrix with these blocks on the diagonal. It is injective, so it is a complete isometry
({prf:ref}`prop-cb-norm-operator-spaces`(4)). Let

$$
u\colon\prod_iE_i\to\prod_iM_{N_i},\qquad u((x_i)_i)=(u_i(x_i))_i.
$$

The coordinates of $u$ are complete contractions, and the coordinates of $u^{-1}\colon\prod_iu_i(E_i)\to\prod_iE_i$ have completely bounded
norms at most $c+\varepsilon$. By {prf:ref}`prop-operator-space-sums`(2) we get $\|u\|_{\mathrm{cb}}\leq1$ and $\|u^{-1}\|_{\mathrm{cb}}\leq
c+\varepsilon$. So the map $\iota u$ shows that $\operatorname{ex}(E)\leq\operatorname{ex}(\prod_iE_i)\leq c+\varepsilon$.

(3) The map $X\to M_d(X)$, $x\mapsto e_{11}\otimes x$, is a complete isometry by {prf:ref}`prop-operator-space-matrix-norms`(3) and (4). So
(1) gives $\operatorname{ex}(X)\leq\operatorname{ex}(M_d(X))$. Conversely, let $E\neq\{0\}$ be a subspace of $M_d(X)$ of finite dimension.
The entries of the elements of $E$ span a subspace $G\neq\{0\}$ of $X$ of finite dimension, and $E\subseteq M_d(G)$. Let $u\colon G\to M_N$
be injective. For $k\geq1$ the map $(u_d)_k$ on $M_k(M_d(G))$ becomes $u_{kd}$ if we identify $M_k(M_d(G))$ with $M_{kd}(G)$ and
$M_k(M_d(M_N))$ with $M_{kd}(M_N)$. These identifications are isometric by {prf:ref}`prop-operator-space-matrix-norms`(4). So the injective
map $u_d\colon M_d(G)\to M_d(M_N)=M_{dN}$ satisfies $\|u_d\|_{\mathrm{cb}}=\sup_k\|u_{kd}\|\leq\|u\|_{\mathrm{cb}}$, and in the same way
$\|(u_d)^{-1}\|_{\mathrm{cb}}\leq\|u^{-1}\|_{\mathrm{cb}}$, because $(u_d)^{-1}=(u^{-1})_d$. Hence
$\operatorname{ex}(E)\leq\operatorname{ex}(M_d(G))\leq\operatorname{ex}(G)\leq\operatorname{ex}(X)$.

(4) The functions in $C_0(T,X)$ are bounded, so $C_0(T,X)$ is contained in the product. By {prf:ref}`prop-operator-space-sums`(1) the norm
of $x\in M_k(C_0(T,X))$ is $\sup_{t\in T}\|x(t)\|$, where $x(t)\in M_k(X)$ has the values of the entries of $x$ at $t$ as its entries. Let
$t_0\in T$. By {prf:ref}`thm-urysohn-locally-compact`(1) there is a continuous function $f\colon T\to[0,1]$ with compact support and
$f(t_0)=1$. The map $X\to C_0(T,X)$, $y\mapsto f(\cdot)y$, is a complete isometry, because $\sup_t\|f(t)y\|=\|y\|$ for $y\in M_k(X)$. So
$\operatorname{ex}(X)\leq\operatorname{ex}(C_0(T,X))$ by (1).

Conversely, let $E\neq\{0\}$ be a subspace of $C_0(T,X)$ of finite dimension with the basis $e_1,\dots,e_n$, and let $0<\varepsilon<1$. Let
$\delta=\varepsilon/(1+\sum_j\|e_j^*\|)$. The set of the $t\in T$ with $\max_j\|e_j(t)\|\geq\delta$ is compact. So there are points
$t_1,\dots,t_m\in T$, $m\geq1$, such that every $t\in T$ satisfies $\max_j\|e_j(t)\|<\delta$ or $\max_j\|e_j(t)-e_j(t_i)\|<\delta$ for some
$i\leq m$. Let $k\geq1$, and let $x=\sum_ja_j\otimes e_j$ be an element of $M_k(E)$. By {eq}`eq-exactness-coefficients` we have
$\sum_j\|a_j\|\delta\leq\varepsilon\|x\|$. So every $t\in T$ satisfies

$$
\|x(t)\|\leq\varepsilon\|x\|\qquad\text{or}\qquad\|x(t)\|\leq\|x(t_i)\|+\varepsilon\|x\|\text{ for some }i\leq m.
$$

Hence $\|x\|\leq\max_i\|x(t_i)\|+\varepsilon\|x\|$. This says that the complete contraction $v\colon E\to\prod_{i\leq m}X$ with
$v(x)=(x(t_i))_{i\leq m}$ satisfies $(1-\varepsilon)\|x\|\leq\|v_k(x)\|$ for all $k$ and all $x\in M_k(E)$. So $v$ is injective, and
$\|v^{-1}\|_{\mathrm{cb}}\leq(1-\varepsilon)^{-1}$. By {prf:ref}`prop-exactness-constant-distance`(1) and by (1) and (2),

$$
\operatorname{ex}(E)\leq(1-\varepsilon)^{-1}\operatorname{ex}(v(E))\leq(1-\varepsilon)^{-1}\operatorname{ex}(X).
$$

For $\varepsilon\to0$ we get $\operatorname{ex}(E)\leq\operatorname{ex}(X)$.

The last claim follows from (1) and (4), because $\operatorname{ex}(M_d)=1$ by the identity $M_d\to M_d$.
:::

(sec-exactness-constant-lifting)=
## Compressions and the lifting of tensors

The next lemma gives embeddings in matrix algebras that depend only on the position of $E$ in $B(H)$. The exactness constant can be computed
from them ({prf:ref}`thm-exactness-constant-tensor`(4)).

:::{prf:lemma} Increasing compressions
:label: lem-increasing-compressions

Let $H\neq\{0\}$ be a Hilbert space, and let $E\neq\{0\}$ be a linear subspace of $B(H)$ of finite dimension. There are integers $m_r\geq1$
and isometries $w_r\colon\mathbb{C}^{m_r}\to H$ for $r\geq1$ such that the range of $w_r$ is contained in the range of $w_{r+1}$ for every
$r$, and such that the maps

$$
v_r\colon E\to M_{m_r},\qquad v_r(x)=w_r^*xw_r,
$$

have the following properties.

1. Every $v_r$ is a complete contraction. For $r\leq s$ there is a complete contraction $\alpha_{rs}\colon M_{m_s}\to M_{m_r}$ with
   $v_r=\alpha_{rs}v_s$.
1. Let $k\geq1$ and $x\in M_k(E)$. The sequence $\|(v_r)_k(x)\|$, $r\geq1$, is non-decreasing, and its limit is $\|x\|$.
1. There is $r_0$ such that $v_r$ is injective for all $r\geq r_0$, and the numbers $\|v_r^{-1}\|_{\mathrm{cb}}$, $r\geq r_0$, are
   non-increasing.
1. Let $E$ be an operator system with $1_H\in E$. Then $v_r(1_H)=1$ and $v_r(x^*)=v_r(x)^*$ for $x\in E$. So $v_r(E)$ is an operator system
   in $M_{m_r}$ that contains the unit of $M_{m_r}$.
:::

:::{prf:proof}
For every $k\geq1$ the space $M_k(E)$ has finite dimension, so it contains a countable dense set. We number the elements of these sets for
all $k$ in one sequence $x_1,x_2,\dots$ with $x_i\in M_{k_i}(E)$. For $i\leq s$ let $w_{i,s}$ be an isometry of some $\mathbb{C}^p$,
$p\geq1$, into $H$ such that the map $y\mapsto w_{i,s}^*yw_{i,s}$, applied to every entry of $x_i$, gives a matrix of norm at least
$\|x_i\|-1/s$ ({prf:ref}`lem-matrix-compressions`). Let $K_r\subseteq H$ be the sum of the ranges of the isometries $w_{i,s}$ with $i\leq
s\leq r$. Then $K_r$ has finite dimension $m_r\geq1$, and $K_r\subseteq K_{r+1}$. Let $w_r$ be an isometry of $\mathbb{C}^{m_r}$ onto $K_r$.

If $w\colon\mathbb{C}^p\to H$ is an isometry with range in $K_r$, then $w=w_rw_r^*w$, because $w_rw_r^*$ is the projection of $H$ onto
$K_r$. With the isometry $c=w_r^*w\colon\mathbb{C}^p\to\mathbb{C}^{m_r}$ we get

$$
w^*yw=c^*v_r(y)c\qquad\text{for }y\in E.
$$ (eq-compression-of-compression)

By {prf:ref}`thm-cb-factorisation`(1) the maps $y\mapsto w^*yw$ on $E$ and $a\mapsto c^*ac$ on $M_{m_r}$ are complete contractions.

(1) The first claim has just been shown. For the second one use {eq}`eq-compression-of-compression` with $s$ in place of $r$ and with
$w=w_r$, and let $\alpha_{rs}(a)=c^*ac$.

(2) By (1) we have $\|(v_r)_k(x)\|\leq\|(v_s)_k(x)\|\leq\|x\|$ for $r\leq s$. Let $x=x_i$, so that $k=k_i$, and let $r\geq i$. The range of
$w_{i,r}$ is contained in $K_r$. By {eq}`eq-compression-of-compression` for $w=w_{i,r}$ we get $\|(v_r)_k(x_i)\|\geq\|x_i\|-1/r$. This
proves the claim for the elements $x_i$. Let $x\in M_k(E)$ be arbitrary, and let $\varepsilon>0$. There is $i$ with $k_i=k$ and
$\|x-x_i\|\leq\varepsilon$, and so

$$
\lim_r\|(v_r)_k(x)\|\geq\lim_r\|(v_r)_k(x_i)\|-\varepsilon=\|x_i\|-\varepsilon\geq\|x\|-2\varepsilon.
$$

(3) By (1) the kernels of the maps $v_r$ decrease, and by (2) for $k=1$ their intersection is $\{0\}$. Since $E$ has finite dimension, there
is $r_0$ such that the kernel of $v_{r_0}$ is $\{0\}$. Let $r_0\leq r\leq s$. For $x\in E$ we have
$v_s^{-1}(v_s(x))=x=v_r^{-1}\alpha_{rs}(v_s(x))$. So $v_s^{-1}$ is the restriction of $\alpha_{rs}$ to $v_s(E)$, followed by $v_r^{-1}$, and
$\|v_s^{-1}\|_{\mathrm{cb}}\leq\|v_r^{-1}\|_{\mathrm{cb}}$.

(4) We have $w_r^*1_Hw_r=1$, because $w_r$ is an isometry, and $(w_r^*xw_r)^*=w_r^*x^*w_r$.
:::

:::{prf:lemma} Distance to the tensors over an ideal
:label: lem-approximate-unit-distance

Let $A$ and $B$ be C*-algebras, let $I$ be an ideal of $B$, and let $(h_\lambda)$ be an approximate unit of $I$. For $z=\sum_ia_i\otimes
b_i$ in $A\odot B$ let $(1\otimes h_\lambda)z=\sum_ia_i\otimes h_\lambda b_i$. Then

$$
\lim_\lambda\|z-(1\otimes h_\lambda)z\|_{\min}=\inf\{\|z-c\|_{\min}:c\in A\odot I\}\qquad\text{for all }z\in A\odot B.
$$

If $E$ is a linear subspace of $A$ and $z\in E\odot B$, then $(1\otimes h_\lambda)z\in E\odot I$ for all $\lambda$, and so the infimum does
not change if $A\odot I$ is replaced by $E\odot I$.
:::

:::{prf:proof}
Let $A\subseteq B(H)$ and $B\subseteq B(K)$, so that $A\odot B$ acts on $H\otimes K$ with the minimal norm. Then $(1\otimes h_\lambda)z$ is
the product of the operator $1\otimes h_\lambda$ with $z$. In particular it does not depend on the representation of $z$ as a sum. Since
$0\leq h_\lambda\leq1$, we have $\|1-h_\lambda\|\leq1$. Let $z\in A\odot B$ and $c\in A\odot I$. Then

$$
\begin{aligned}
\|z-(1\otimes h_\lambda)z\|&\leq\|(1\otimes(1-h_\lambda))(z-c)\|+\|c-(1\otimes h_\lambda)c\|\\
&\leq\|z-c\|+\|c-(1\otimes h_\lambda)c\|.
\end{aligned}
$$

The element $c$ is a finite sum of tensors $a\otimes b$ with $a\in A$ and $b\in I$, and $\|a\otimes(b-h_\lambda b)\|=\|a\|\,\|b-h_\lambda
b\|\to0$. So the upper limit of $\|z-(1\otimes h_\lambda)z\|$ is at most $\|z-c\|$ for every $c$. On the other hand $(1\otimes
h_\lambda)z\in A\odot I$, and so every number $\|z-(1\otimes h_\lambda)z\|$ is at least the infimum. If $z\in E\odot B$, then $(1\otimes
h_\lambda)z\in E\odot I$ by its definition. So the limit is at least the infimum over $E\odot I$, which is at least the infimum over $A\odot
I$, and the two infima are equal.
:::

Let $E$ be an operator space of finite dimension with a basis $e_1,\dots,e_n$, let $B$ be a C*-algebra with an ideal $I$, and let $q\colon
B\to B/I$ be the quotient map. Every element of $E\odot B$ is $\sum_je_j\otimes b_j$ with unique $b_1,\dots,b_n\in B$. So the map
$\mathrm{id}\otimes q\colon E\odot B\to E\odot(B/I)$ is surjective, and its kernel is $E\odot I$. It is contractive by
{prf:ref}`prop-minimal-tensor-cb`(3). In general there are no lifts of the same norm, and the exactness constant tells how large the norms
of the lifts must be.

:::{prf:theorem} Lifting of tensors
:label: thm-exactness-constant-tensor

Let $E\neq\{0\}$ be an operator space of finite dimension. For a C*-algebra $B$ with an ideal $I$ and the quotient map $q\colon B\to B/I$,
say that a number $C\geq0$ has the *lifting property* for $(B,I)$ if for every $w\in E\odot(B/I)$ and every $\varepsilon>0$ there is $z\in
E\odot B$ with

$$
(\mathrm{id}\otimes q)(z)=w\qquad\text{and}\qquad\|z\|_{\min}\leq C\|w\|_{\min}+\varepsilon.
$$

1. The number $\operatorname{ex}(E)$ has the lifting property for $(B,I)$, for every C*-algebra $B$ and every ideal $I$ of $B$.
1. Let $C$ have the lifting property for $(\prod_rM_{k_r},\bigoplus_rM_{k_r})$ for every sequence $(k_r)_{r\geq1}$ of positive integers.
   Then $\operatorname{ex}(E)\leq C$.
1. Let $C$ have the lifting property for $(B(\ell^2),\mathcal{K}(\ell^2))$, where $\mathcal{K}(\ell^2)$ is the ideal of the compact
   operators. Then $\operatorname{ex}(E)\leq C$.
1. Let $E\subseteq B(H)$ for a Hilbert space $H$, and let $v_r\colon E\to M_{m_r}$, $r\geq1$, be maps as in
   {prf:ref}`lem-increasing-compressions`. Then

   $$
     \operatorname{ex}(E)=\lim_{r\to\infty}\|v_r^{-1}\|_{\mathrm{cb}},
   $$

   where the maps $v_r^{-1}\colon v_r(E)\to E$ exist for all large $r$ by {prf:ref}`lem-increasing-compressions`(3).

So $\operatorname{ex}(E)$ is the smallest number that has the lifting property for all pairs $(B,I)$, and it is already determined by the
pair $(B(\ell^2),\mathcal{K}(\ell^2))$.
:::

:::{prf:proof}
Let $e_1,\dots,e_n$ be a basis of $E$.

(1) Let $w\in E\odot(B/I)$ and $\varepsilon>0$. There are $N\geq1$ and an injective linear map $u\colon E\to M_N$ with
$\|u\|_{\mathrm{cb}}=1$ and $\|u^{-1}\|_{\mathrm{cb}}\|w\|\leq\operatorname{ex}(E)\|w\|+\varepsilon/2$. Let $z_0\in E\odot B$ be a lift of
$w$, and let $(h_\lambda)$ be an approximate unit of $I$ ({prf:ref}`thm-approximate-unit`). Let

$$
y=(u\otimes\mathrm{id})(z_0)\in M_N\odot B=M_N(B)\qquad\text{and}\qquad z_\lambda=z_0-(1\otimes h_\lambda)z_0\in E\odot B.
$$

The element $z_\lambda$ is a lift of $w$, because $(1\otimes h_\lambda)z_0\in E\odot I$, and $(u\otimes\mathrm{id})(z_\lambda)=y-(1\otimes
h_\lambda)y$. By {prf:ref}`lem-approximate-unit-distance` for the C*-algebra $M_N$ the norms $\|y-(1\otimes h_\lambda)y\|$ converge to the
distance from $y$ to $M_N\odot I=M_N(I)$. The $*$-homomorphism $\mathrm{id}\otimes q\colon M_N(B)\to M_N(B/I)$ is surjective with the kernel
$M_N(I)$ ({prf:ref}`prop-matrix-homomorphisms`). So this distance is the norm of $(\mathrm{id}\otimes q)(y)=(u\otimes\mathrm{id})(w)$
({prf:ref}`thm-homomorphisms`), and this norm is at most $\|w\|$ by {prf:ref}`prop-minimal-tensor-cb`(3). By the same proposition for
$u^{-1}\colon u(E)\to E$,

$$
\limsup_\lambda\|z_\lambda\|\leq\|u^{-1}\|_{\mathrm{cb}}\lim_\lambda\|y-(1\otimes h_\lambda)y\|\leq\|u^{-1}\|_{\mathrm{cb}}\|w\|\leq\operatorname{ex}(E)\|w\|+\frac{\varepsilon}{2}.
$$

So we can take $z=z_\lambda$ for a suitable $\lambda$.

(2) and (4). By {prf:ref}`def-operator-space` we can assume that $E\subseteq B(H)$ for a Hilbert space $H$. Let $v_r$ be maps as in
{prf:ref}`lem-increasing-compressions`. We leave out finitely many of them, number the others again, and assume that all $v_r$ are
injective. The numbers $c_r=\|v_r^{-1}\|_{\mathrm{cb}}$ are non-increasing, and $\operatorname{ex}(E)\leq\|v_r\|_{\mathrm{cb}}c_r\leq c_r$.
Let $c=\lim_rc_r$. Let $C$ be a number as in (2). We show that

$$
c\leq C.
$$ (eq-lifting-constant-bound)

For every $r$ there are $k_r\geq1$ and $x_r\in M_{k_r}(E)$ with $\|(v_r)_{k_r}(x_r)\|\leq1$ and $\|x_r\|\geq c_r-1/r$. We also have
$\|x_r\|\leq c_r\leq c_1$. Let $x_r=\sum_ja_j^r\otimes e_j$. Then $\|a_j^r\|\leq\|e_j^*\|c_1$ by {eq}`eq-exactness-coefficients`. Let

$$
B=\prod_{r\geq1}M_{k_r},\quad I=\bigoplus_{r\geq1}M_{k_r},\quad b_j=(a_j^r)_{r\geq1}\in B,\quad z=\sum_je_j\otimes b_j\in E\odot B,
$$

let $\pi_r\colon B\to M_{k_r}$ be the coordinate maps, and let $w=(\mathrm{id}\otimes q)(z)$. Then $(\mathrm{id}\otimes\pi_r)(z)=x_r$ in
$E\odot M_{k_r}=M_{k_r}(E)$.

We claim that $\|w\|\leq1$. By {prf:ref}`prop-minimal-tensor-cb`(1) the norm of $w$ is the supremum of the numbers
$\|(\mathrm{id}\otimes\varphi)(w)\|$ over all $k\geq1$ and all complete contractions $\varphi\colon B/I\to M_k$. For such a map
{prf:ref}`lem-increasing-compressions`(2) and {prf:ref}`prop-minimal-tensor-cb`(3) give

$$
\|(\mathrm{id}\otimes\varphi)(w)\|=\sup_s\|(v_s\otimes\varphi)(w)\|\leq\sup_s\|(v_s\otimes\mathrm{id})(w)\|.
$$

Let $s\geq1$ and $t=(v_s\otimes\mathrm{id})(z)\in M_{m_s}(B)$. Then $(v_s\otimes\mathrm{id})(w)=q_{m_s}(t)$, and by
{prf:ref}`prop-operator-space-sums`(3) the norm of this element is $\limsup_r\|(\pi_r)_{m_s}(t)\|$. Now
$(\pi_r)_{m_s}(t)=(v_s\otimes\pi_r)(z)$, and as an element of $M_{m_s}\odot M_{k_r}$ this is $(v_s)_{k_r}(x_r)$. For $r\geq s$ we have
$v_s=\alpha_{sr}v_r$ with a complete contraction $\alpha_{sr}$, and so $\|(v_s)_{k_r}(x_r)\|\leq\|(v_r)_{k_r}(x_r)\|\leq1$. Hence
$\|(v_s\otimes\mathrm{id})(w)\|\leq1$ for all $s$, and the claim is proved.

Let $\varepsilon>0$. By the lifting property there is $z'\in E\odot B$ with $(\mathrm{id}\otimes q)(z')=w$ and $\|z'\|\leq C+\varepsilon$.
The difference $z-z'$ belongs to $E\odot I$, so $z-z'=\sum_je_j\otimes d_j$ with $d_j=(d_j^r)_r\in I$. Since $\mathrm{id}\otimes\pi_r$ is
contractive,

$$
c_r-\frac1r\leq\|x_r\|\leq\|(\mathrm{id}\otimes\pi_r)(z')\|+\sum_j\|e_j\|\,\|d_j^r\|\leq C+\varepsilon+\sum_j\|e_j\|\,\|d_j^r\|.
$$

For $r\to\infty$ the last sum tends to $0$, and we get $c\leq C+\varepsilon$. This proves {eq}`eq-lifting-constant-bound`.

By (1) the number $\operatorname{ex}(E)$ satisfies the condition of (2). So {eq}`eq-lifting-constant-bound` gives
$c\leq\operatorname{ex}(E)$. Since $\operatorname{ex}(E)\leq c_r$ for all $r$, we have $\operatorname{ex}(E)=c$, which is (4). With
{eq}`eq-lifting-constant-bound` for an arbitrary $C$ as in (2) we get $\operatorname{ex}(E)=c\leq C$, which is (2).

(3) Let $C$ have the lifting property for $(B(\ell^2),\mathcal{K}(\ell^2))$, let $(k_r)$ be a sequence of positive integers, and let
$B=\prod_rM_{k_r}$ and $I=\bigoplus_rM_{k_r}$. By (2) it is enough to show that $C$ has the lifting property for $(B,I)$. We write $\ell^2$
as the Hilbert sum of the spaces $\mathbb{C}^{k_r}$, $r\geq1$, with the projections $p_r$ onto the summands. Let $\iota\colon B\to
B(\ell^2)$ be the injective $*$-homomorphism for which $\iota(b)$ acts as $b_r$ on $\mathbb{C}^{k_r}$, and let $P\colon B(\ell^2)\to B$ be
the map $P(x)=(p_rxp_r)_{r\geq1}$, where $p_rxp_r$ is regarded as an operator on $\mathbb{C}^{k_r}$. The coordinates of $P$ are complete
contractions by {prf:ref}`thm-cb-factorisation`(1), so $P$ is a complete contraction by {prf:ref}`prop-operator-space-sums`(2), and $P\iota$
is the identity of $B$.

If $b\in I$, then $\iota(b)$ is the norm limit of the operators $\sum_{r\leq s}p_r\iota(b)$ of finite rank, and so it is compact
({prf:ref}`prop-compact-operators`). Hence $\iota(I)\subseteq\mathcal{K}(\ell^2)$. If $x$ is compact and $\varepsilon>0$, then there are
finitely many vectors $\xi_1,\dots,\xi_l$ such that every value of $x$ on the unit ball has a distance at most $\varepsilon$ to one of them.
So $\|p_rx\|\leq\varepsilon+\max_i\|p_r\xi_i\|\leq2\varepsilon$ for all large $r$. Hence $P(\mathcal{K}(\ell^2))\subseteq I$.

Let $w\in E\odot(B/I)$ and $\varepsilon>0$, and let $z_0\in E\odot B$ be a lift of $w$. The map $\iota$ induces a $*$-homomorphism
$\overline\iota\colon B/I\to B(\ell^2)/\mathcal{K}(\ell^2)$, which is a complete contraction by {prf:ref}`prop-cb-norm-operator-spaces`(4).
The element $w'=(\mathrm{id}\otimes\overline\iota)(w)$ satisfies $\|w'\|\leq\|w\|$ by {prf:ref}`prop-minimal-tensor-cb`(3), and
$(\mathrm{id}\otimes\iota)(z_0)$ is a lift of it. By assumption there is a lift $z'\in E\odot B(\ell^2)$ of $w'$ with $\|z'\|\leq
C\|w'\|+\varepsilon\leq C\|w\|+\varepsilon$. Let $z=(\mathrm{id}\otimes P)(z')$. Then $\|z\|\leq\|z'\|$. The element
$z'-(\mathrm{id}\otimes\iota)(z_0)$ belongs to $E\odot\mathcal{K}(\ell^2)$, and $\mathrm{id}\otimes P$ takes it to $z-z_0$. So $z-z_0\in
E\odot I$, and $z$ is a lift of $w$.
:::

(sec-exactness-constant-algebras)=
## Exact C*-algebras

:::{prf:proposition} Subspaces of exact C*-algebras
:label: prop-subspaces-exact-algebras

Let $A\neq\{0\}$ be a C*-algebra. The following conditions are equivalent.

1. The C*-algebra $A$ is exact in the sense of {prf:ref}`def-gex-exact`.
1. Every linear subspace $E\neq\{0\}$ of $A$ of finite dimension is $1$-exact, so that $\operatorname{ex}(A)=1$.
1. $\operatorname{ex}(A)<\infty$.

In particular, every linear subspace of an exact C*-algebra is a $1$-exact operator space.
:::

:::{prf:proof}
(1)$\Rightarrow$(2). Let $E\neq\{0\}$ be a subspace of $A$ of finite dimension. We show that the number $1$ has the lifting property of
{prf:ref}`thm-exactness-constant-tensor` for every C*-algebra $B$ with an ideal $I$. Then $\operatorname{ex}(E)\leq1$ by part (2) of that
theorem, and $\operatorname{ex}(E)=1$ by {prf:ref}`prop-exactness-constant-distance`(1). Let $w\in E\odot(B/I)$, let $z_0\in E\odot B$ be a
lift of $w$, and let $(h_\lambda)$ be an approximate unit of $I$. The $*$-homomorphism $\mathrm{id}\otimes q\colon A\otimes_{\min}B\to
A\otimes_{\min}(B/I)$ is surjective, and by (1) its kernel is the closure of $A\odot I$ in $A\otimes_{\min}B$. By
{prf:ref}`thm-homomorphisms` the norm of $w=(\mathrm{id}\otimes q)(z_0)$ is the distance from $z_0$ to this kernel. So
{prf:ref}`lem-approximate-unit-distance` gives

$$
\|w\|=\inf\{\|z_0-c\|:c\in A\odot I\}=\lim_\lambda\|z_0-(1\otimes h_\lambda)z_0\|.
$$

The elements $z_0-(1\otimes h_\lambda)z_0$ belong to $E\odot B$ and are lifts of $w$. If $\varepsilon>0$, then for a suitable $\lambda$ the
norm is at most $\|w\|+\varepsilon$.

(2)$\Rightarrow$(3) is clear.

(3)$\Rightarrow$(1). Let $C=\operatorname{ex}(A)$, let $I$ be an ideal of a C*-algebra $B$, and let $q\colon B\to B/I$ be the quotient map.
By {prf:ref}`lem-tensor-product-maps`(1) the map $A\otimes_{\min}I\to A\otimes_{\min}B$ is isometric, and $\mathrm{id}\otimes q\colon
A\otimes_{\min}B\to A\otimes_{\min}(B/I)$ is surjective. The composition of the two maps is $0$. So it is enough to show that every $z\in
A\otimes_{\min}B$ with $(\mathrm{id}\otimes q)(z)=0$ belongs to the closure of $A\odot I$. Let $\varepsilon>0$. There is $z'\in A\odot B$
with $\|z-z'\|\leq\varepsilon$, and there is a subspace $E\neq\{0\}$ of $A$ of finite dimension with $z'\in E\odot B$. The element
$w'=(\mathrm{id}\otimes q)(z')$ of $E\odot(B/I)$ has the norm $\|(\mathrm{id}\otimes q)(z'-z)\|\leq\varepsilon$. By
{prf:ref}`thm-exactness-constant-tensor`(1) and since $\operatorname{ex}(E)\leq C$, there is $z''\in E\odot B$ with $(\mathrm{id}\otimes
q)(z'')=w'$ and $\|z''\|\leq C\varepsilon+\varepsilon$. Then $z'-z''\in E\odot I\subseteq A\odot I$, and

$$
\|z-(z'-z'')\|\leq\|z-z'\|+\|z''\|\leq(C+2)\varepsilon.
$$

Since $\varepsilon$ is arbitrary, the claim follows.

The last claim holds for the zero subspace by definition, and for the other subspaces $X$ by (2), because $\operatorname{ex}(X)$ is a
supremum of numbers $\operatorname{ex}(E)$ with $E\subseteq X\subseteq A$.
:::

:::{prf:corollary} Examples of exact C*-algebras
:label: cor-exact-algebras-permanence

Exactness of C*-algebras is meant in the sense of {prf:ref}`def-gex-exact`.

1. Every C*-subalgebra of an exact C*-algebra is exact.
1. Every nuclear C*-algebra is exact. So every linear subspace of a nuclear C*-algebra is $1$-exact, for example every linear subspace of a
   commutative C*-algebra or of the algebra of the compact operators on a Hilbert space.
1. Let $A$ be an exact C*-algebra, let $d\geq1$, and let $T$ be a locally compact Hausdorff space. Then the C*-algebra $C_0(T,M_d(A))$ is
   exact. So every linear subspace of $C_0(T,M_d(A))$ is $1$-exact.
:::

:::{prf:proof}
The C*-algebra $\{0\}$ is exact, because all its tensor products are $\{0\}$. In all parts we may therefore assume that the C*-algebras are
not $\{0\}$.

(1) If $D\subseteq A$ is a C*-subalgebra and $A$ is exact, then $\operatorname{ex}(D)\leq\operatorname{ex}(A)=1$ by
{prf:ref}`prop-exactness-constant-operations`(1) and {prf:ref}`prop-subspaces-exact-algebras`. So $D$ is exact by
{prf:ref}`prop-subspaces-exact-algebras`.

(2) Let $A$ be nuclear, and let $I$ be an ideal of a C*-algebra $B$. The minimal and the maximal norms agree on $A\odot I$, on $A\odot B$,
and on $A\odot(B/I)$. So the sequence of {prf:ref}`def-gex-exact` is the sequence of the maximal tensor products, which is exact by
{prf:ref}`thm-max-projective`(2), where the factors stand in the opposite order. The second claim follows from
{prf:ref}`prop-subspaces-exact-algebras`. Commutative C*-algebras and the algebras of the compact operators are nuclear
({prf:ref}`ex-nuclear`(1)).

(3) The space $C_0(T,M_d(A))$ is a C*-subalgebra of $\prod_{t\in T}M_d(A)$, because uniform limits of functions in it belong to it. Its
matrix norms are those of {prf:ref}`prop-exactness-constant-operations`(4). So its exactness constant is
$\operatorname{ex}(M_d(A))=\operatorname{ex}(A)=1$ by (3) and (4) of that proposition. The claims follow from
{prf:ref}`prop-subspaces-exact-algebras`.
:::

The free groups show how much the exactness constant depends on the matrix norms. In the next proposition $C^*(\mathbb{F}_r)$ is the group
C*-algebra of the discrete group $\mathbb{F}_r$ ({prf:ref}`def-group-cstar-algebra`), generated by the canonical unitary elements $U_g$,
$g\in\mathbb{F}_r$. For every unitary representation $\sigma$ of $\mathbb{F}_r$ on a Hilbert space $H$ there is a unique $*$-homomorphism
$C^*(\mathbb{F}_r)\to B(H)$ with $U_g\mapsto\sigma(g)$ for all $g$.

:::{prf:proposition} Free generators in the full and in the reduced C*-algebra
:label: prop-full-free-group-not-exact

Let $r\geq2$, let $\mathbb{F}_r$ be the free group with the basis $x_1,\dots,x_r$, and let $S=\{x_1,x_1^{-1},\dots,x_r,x_r^{-1}\}$. Let
$E_r$ be the linear span of the elements $U_s$, $s\in S$, in $C^*(\mathbb{F}_r)$, and let $F_r$ be the linear span of the elements
$\lambda_s$, $s\in S$, in the reduced C*-algebra $C^*_r(\mathbb{F}_r)$, where $\lambda$ is the left regular representation. Then $E_r$ and
$F_r$ have the dimension $2r$, and

$$
\operatorname{ex}(F_r)=1,\qquad\operatorname{ex}(E_r)\geq\frac{r}{\sqrt{2r-1}}>1,\qquad d_{\mathrm{cb}}(E_r,F_r)\geq\frac{r}{\sqrt{2r-1}}.
$$

In particular, the C*-algebra $C^*(\mathbb{F}_r)$ is not exact, and $\operatorname{ex}(C^*(\mathbb{F}_r))=\infty$.
:::

:::{prf:proof}
The elements $\lambda_s$, $s\in S$, are linearly independent by {prf:ref}`prop-canonical-trace`(2). There is a $*$-homomorphism
$C^*(\mathbb{F}_r)\to C^*_r(\mathbb{F}_r)$ with $U_g\mapsto\lambda_g$, so the elements $U_s$, $s\in S$, are linearly independent too. Since
$C^*_r(\mathbb{F}_r)$ is exact ({prf:ref}`thm-free-group-exact`), $\operatorname{ex}(F_r)=1$ by {prf:ref}`prop-subspaces-exact-algebras`. We
have $r>\sqrt{2r-1}$, because $r^2-(2r-1)=(r-1)^2>0$. If the bound for $\operatorname{ex}(E_r)$ is proved, then the bound for the distance
follows from {prf:ref}`prop-exactness-constant-distance`(1), and the last claim from {prf:ref}`prop-subspaces-exact-algebras`.

*Matrices for the group.* Let $m\geq1$. The set of the $g\in\mathbb{F}_r$ whose reduced words have length at most $m$ is finite. By
{prf:ref}`prop-free-groups-residually-finite` and {prf:ref}`prop-residually-finite-characterisations` there is a homomorphism $f_m$ of
$\mathbb{F}_r$ into a finite group $G_m$ that is injective on this set. Let $k_m$ be the order of $G_m$. With the standard basis of
$\ell^2(G_m)$ the left regular representation of $G_m$ consists of permutation matrices in $M_{k_m}$. Let $\pi_m(g)\in M_{k_m}$ be the
matrix that belongs to $f_m(g)$, and let $\operatorname{tr}_m$ be the trace on $M_{k_m}$ with $\operatorname{tr}_m(1)=1$. Then
$\operatorname{tr}_m(\pi_m(g))$ is $1$ if $f_m(g)$ is the neutral element, and $0$ otherwise. Hence

$$
\operatorname{tr}_m(\pi_m(g))=0\qquad\text{if }g\neq e\text{ and }m\text{ is at least the length of }g.
$$ (eq-finite-quotient-traces)

*A quotient algebra.* Let $B=\prod_mM_{k_m}$, and let $I$ be the set of the $b=(b_m)\in B$ with $\operatorname{tr}_m(b_m^*b_m)\to0$. Since
$\operatorname{tr}_m(x^*x)^{1/2}$ is a norm on $M_{k_m}$ that is at most the operator norm, $I$ is a closed linear subspace of $B$. For
$a\in B$ and $b\in I$ we have

$$
\begin{aligned}
\operatorname{tr}_m((a_mb_m)^*a_mb_m)&\leq\|a\|^2\operatorname{tr}_m(b_m^*b_m),\\
\operatorname{tr}_m((b_ma_m)^*b_ma_m)&=\operatorname{tr}_m(b_ma_ma_m^*b_m^*)\leq\|a\|^2\operatorname{tr}_m(b_mb_m^*)=\|a\|^2\operatorname{tr}_m(b_m^*b_m).
\end{aligned}
$$

So $I$ is an ideal. Let $q\colon B\to B/I$ be the quotient map, let $V_g=q((\pi_m(g))_m)$ for $g\in\mathbb{F}_r$, and let $D$ be the closed
linear span of the elements $V_g$ in $B/I$. The map $g\mapsto V_g$ is a homomorphism of $\mathbb{F}_r$ into the unitary group of $B/I$, and
so $D$ is a C*-algebra with the unit $V_e$.

For $b\in I$ we have $|\operatorname{tr}_m(b_m)|\leq\operatorname{tr}_m(b_m^*b_m)^{1/2}\to0$. So for $x=q(b)\in B/I$ the existence and the
value of $\lim_m\operatorname{tr}_m(b_m)$ do not depend on the choice of $b$. Let $D_0$ be the set of the $x$ for which this limit exists,
and let $\varphi(x)$ be its value. Then $D_0$ is a linear subspace. It is closed: if $x^i\in D_0$ converge to $x$, then there are $b$ and
$b^i$ in $B$ with $q(b)=x$, $q(b^i)=x^i$, and $\|b-b^i\|\to0$, and the sequence $(\operatorname{tr}_m(b_m))_m$ is the uniform limit of the
convergent sequences $(\operatorname{tr}_m(b_m^i))_m$. By {eq}`eq-finite-quotient-traces` the elements $V_g$ belong to $D_0$, with
$\varphi(V_e)=1$ and $\varphi(V_g)=0$ for $g\neq e$. So $D\subseteq D_0$. Let $x\in D$ and $x=q(b)$. Then $x^*x\in D$ and
$\varphi(x^*x)=\lim_m\operatorname{tr}_m(b_m^*b_m)\geq0$, and if this number is $0$, then $b\in I$ and $x=0$. So $\varphi$ is a state of $D$
for which $\varphi(x^*x)=0$ only if $x=0$.

Let $\sigma$ be the representation of $D$ on a Hilbert space $K$ with the cyclic unit vector $\xi$ that belongs to $\varphi$ by
{prf:ref}`thm-gns`, so that $\varphi(x)=\langle\sigma(x)\xi,\xi\rangle$. It is injective, because $\|\sigma(x)\xi\|^2=\varphi(x^*x)$. The
vectors $\sigma(V_g)\xi$ are orthonormal, because $\langle\sigma(V_g)\xi,\sigma(V_h)\xi\rangle=\varphi(V_{h^{-1}g})$, and their linear span
is dense in $K$. So there is a unitary operator $W\colon\ell^2(\mathbb{F}_r)\to K$ with $W\delta_g=\sigma(V_g)\xi$ for all $g$, and
$W^*\sigma(V_g)W=\lambda_g$. Hence $\theta(x)=W^*\sigma(x)W$ defines an injective $*$-homomorphism $\theta\colon D\to C^*_r(\mathbb{F}_r)$
with $\theta(V_g)=\lambda_g$ for all $g$.

*A tensor and its lifts.* Let $w=\sum_{s\in S}U_s\otimes V_s\in E_r\odot(B/I)$. This element belongs to $C^*(\mathbb{F}_r)\odot D$. The
minimal norm does not change if we pass from $D$ to $B/I$ or, by $\mathrm{id}\otimes\theta$, from $D$ to $C^*_r(\mathbb{F}_r)$
({prf:ref}`lem-tensor-product-maps`(1)). So

$$
\|w\|=\Bigl\|\sum_{s\in S}U_s\otimes\lambda_s\Bigr\|=2\,\Bigl\|\sum_{j=1}^r\operatorname{Re}(U_{x_j}\otimes\lambda_{x_j})\Bigr\|=2\sqrt{2r-1},
$$

where $\operatorname{Re}y=(y+y^*)/2$, because $U_{x_j^{-1}}\otimes\lambda_{x_j^{-1}}$ is the adjoint of $U_{x_j}\otimes\lambda_{x_j}$. The
last equality is {prf:ref}`cor-free-group-tensor-unitaries` for the unitary elements $U_{x_j}$ of $C^*(\mathbb{F}_r)$, with the two factors
exchanged.

Let $z=\sum_{s\in S}U_s\otimes b_s\in E_r\odot B$ be a lift of $w$, with $b_s=(b_s^m)_m$. Since the elements $U_s$ are linearly independent,
$V_s=q(b_s)$, and so $c_s^m=b_s^m-\pi_m(s)$ satisfies $\operatorname{tr}_m((c_s^m)^*c_s^m)\to0$ for every $s\in S$. Let $m\geq1$, and let
$\sigma_m\colon C^*(\mathbb{F}_r)\to M_{k_m}$ be the $*$-homomorphism with $\sigma_m(U_g)=\pi_m(g)$. It gives

$$
\Bigl\|\sum_{s\in S}\pi_m(s)\otimes b_s^m\Bigr\|\leq\|z\|
$$

in $M_{k_m}\odot M_{k_m}$, which acts on $\mathbb{C}^{k_m}\otimes\mathbb{C}^{k_m}$. Let $\delta_1,\dots,\delta_{k_m}$ be the standard basis
of $\mathbb{C}^{k_m}$, and let $\omega=k_m^{-1/2}\sum_i\delta_i\otimes\delta_i$, which is a unit vector. For $a,b\in M_{k_m}$, where $a$ has
real entries,

$$
\langle(a\otimes b)\omega,\omega\rangle=\frac1{k_m}\sum_{i,l}a_{li}b_{li}=\operatorname{tr}_m(a^*b).
$$

The matrices $\pi_m(s)$ are unitary and have real entries. Hence, with the Cauchy–Schwarz inequality for $\operatorname{tr}_m$,

$$
\begin{aligned}
\|z\|\geq\Bigl|\sum_{s\in S}\operatorname{tr}_m(\pi_m(s)^*b_s^m)\Bigr|&=\Bigl|2r+\sum_{s\in S}\operatorname{tr}_m(\pi_m(s)^*c_s^m)\Bigr|\\
&\geq2r-\sum_{s\in S}\operatorname{tr}_m((c_s^m)^*c_s^m)^{1/2}.
\end{aligned}
$$

For $m\to\infty$ we get $\|z\|\geq2r$ for every lift $z$ of $w$. By {prf:ref}`thm-exactness-constant-tensor`(1) there is for every
$\varepsilon>0$ a lift $z$ with $\|z\|\leq\operatorname{ex}(E_r)\|w\|+\varepsilon$. So $2r\leq2\sqrt{2r-1}\,\operatorname{ex}(E_r)$.
:::

(sec-matricial-operator-spaces)=
## Spaces of matrices in the strong and in the weak topology

For an operator system there are two ways to compare it with matrices: by arbitrary linear maps, as in {prf:ref}`def-exactness-constant`,
and by unital ones. They give the same constant.

:::{prf:proposition} Unital embeddings of operator systems
:label: prop-exactness-constant-systems

Let $n\geq1$, and let $E$ be an operator system of dimension $n$. Then

$$
\operatorname{ex}(E)=\inf\bigl\{d_{\mathrm{cb}}(E,F):F\in OSy_n\text{ matricial}\bigr\},
$$

where $d_{\mathrm{cb}}$ is the distance of $OSy_n$, which is defined with unital maps. In particular, a point of $OSy_n$ is $1$-exact if and
only if it belongs to the closure of the set of the matricial operator systems of dimension $n$ in the strong topology of $OSy_n$.
:::

:::{prf:proof}
Let $F\in OSy_n$ be matricial. Then $\operatorname{ex}(F)=1$, and $\operatorname{ex}(E)\leq d_{\mathrm{cb}}(E,F)$ by
{prf:ref}`prop-exactness-constant-distance`(2). So $\operatorname{ex}(E)$ is at most the infimum.

Conversely, let $E\subseteq A$ for a C*-algebra $A$ with unit $1\in E$, and let $u\colon E\to M_N=B(\mathbb{C}^N)$ be linear and injective
with $\|u\|_{\mathrm{cb}}=1$. By {prf:ref}`thm-cb-factorisation`(2) there are a Hilbert space $K$, a unital $*$-homomorphism $\pi\colon A\to
B(K)$, and isometries $V,W\colon\mathbb{C}^N\to K$ with $u(x)=V^*\pi(x)W$ for all $x\in E$. Let $K_0\subseteq K$ be the sum of the ranges of
$V$ and $W$, let $m$ be its dimension, and let $J\colon K_0\to K$ be the inclusion. Then $1\leq m\leq2N$, and

$$
v\colon E\to B(K_0),\qquad v(x)=J^*\pi(x)J,
$$

is a unital linear map with $v(x^*)=v(x)^*$ for $x\in E$, and a complete contraction by {prf:ref}`thm-cb-factorisation`(1). We have $V=JV_0$
and $W=JW_0$ with isometries $V_0,W_0\colon\mathbb{C}^N\to K_0$, and so $u(x)=V_0^*v(x)W_0$. Hence $\|u_k(x)\|\leq\|v_k(x)\|$ for all
$k\geq1$ and $x\in M_k(E)$, and

$$
\|x\|\leq\|u^{-1}\|_{\mathrm{cb}}\|u_k(x)\|\leq\|u^{-1}\|_{\mathrm{cb}}\|v_k(x)\|.
$$

So $v$ is injective, and $\|v^{-1}\|_{\mathrm{cb}}\leq\|u^{-1}\|_{\mathrm{cb}}$. The space $F=v(E)$ is an operator system in $B(K_0)$, which
is $*$-isomorphic to $M_m$, and it contains the unit. So $F$ is a matricial point of $OSy_n$, and
$d_{\mathrm{cb}}(E,F)\leq\|v\|_{\mathrm{cb}}\|v^{-1}\|_{\mathrm{cb}}\leq\|u^{-1}\|_{\mathrm{cb}}$. The infimum over all $u$ with
$\|u\|_{\mathrm{cb}}=1$ is $\operatorname{ex}(E)$.

The last claim follows, because $\log d_{\mathrm{cb}}$ is a metric for the strong topology of $OSy_n$ ({prf:ref}`prop-level-distances`(5)).
:::

A *point of continuity* of the identity map from the weak to the strong topology of a set $\mathcal{X}$ as in the next proposition is a
point $E\in\mathcal{X}$ such that every strong neighbourhood of $E$ contains a weak neighbourhood of $E$. Both topologies are metrizable
({prf:ref}`prop-level-distances`(5)), so this means that every sequence in $\mathcal{X}$ that converges weakly to $E$ converges strongly to
$E$.

:::{prf:proposition} Weak density of the spaces of matrices
:label: prop-matricial-objects-dense

Let $n\geq1$, let $U(n)$ be the group of the unitary $n\times n$ matrices, and let $\mathcal{X}$ be one of the sets $OS_n$, $OSy_n$, and
$HH_n$. Let $\mathcal{M}\subseteq\mathcal{X}$ be

- the set of the matricial operator spaces if $\mathcal{X}=OS_n$;
- the set of the matricial operator systems if $\mathcal{X}=OSy_n$;
- the set of the points of $HH_n$ that are completely isometric to a linear subspace of $C(U(n),M_m)$ for some $m\geq1$ if
  $\mathcal{X}=HH_n$.

Then the following hold.

1. All points of $\mathcal{M}$ are $1$-exact.
1. The set $\mathcal{M}$ is dense in $\mathcal{X}$ for the weak topology.
1. If $E\in\mathcal{X}$ is a point of continuity of the identity map from the weak to the strong topology of $\mathcal{X}$, then $E$ is
   $1$-exact.
:::

:::{prf:proof}
(1) This is the last claim of {prf:ref}`prop-exactness-constant-operations`, because $U(n)$ is compact, and so $C(U(n),M_m)=C_0(U(n),M_m)$.

(2) Let $E\in\mathcal{X}$. We construct points $F_r\in\mathcal{M}$ with admissible bases ({prf:ref}`def-marked-bases`) that converge at
every level to an admissible basis of $E$. Then $F_r\to E$ weakly by {prf:ref}`prop-marked-bases`(1). We can assume that $E\subseteq B(H)$
for a Hilbert space $H\neq\{0\}$. If $E$ is an operator system in a C*-algebra $A$ with unit, we can also assume that $1_H\in E$: we take an
injective $*$-homomorphism $\pi\colon A\to B(H')$ and let $H=\pi(1)H'$. Let $v_r\colon E\to M_{m_r}$ be maps as in
{prf:ref}`lem-increasing-compressions`. We leave out finitely many of them and assume that all $v_r$ are injective.

Let $\mathcal{X}$ be $OS_n$ or $OSy_n$, and let $e_1,\dots,e_n$ be an admissible basis of $E$. For $OSy_n$ this means that $e_1=1$ and that
all $e_j$ are self-adjoint, and such a basis exists by {prf:ref}`lem-auerbach-operator-system`. Then $F_r=v_r(E)$ belongs to $\mathcal{M}$,
by {prf:ref}`lem-increasing-compressions`(4) in the case of $OSy_n$, and $v_r(e_1),\dots,v_r(e_n)$ is an admissible basis of $F_r$. For
$k\geq1$ and $a_1,\dots,a_n\in M_k$ {prf:ref}`lem-increasing-compressions`(2) gives

$$
\Bigl\|\sum_ja_j\otimes v_r(e_j)\Bigr\|=\Bigl\|(v_r)_k\Bigl(\sum_ja_j\otimes e_j\Bigr)\Bigr\|\longrightarrow\Bigl\|\sum_ja_j\otimes e_j\Bigr\|\qquad\text{for }r\to\infty.
$$

So these bases converge at every level to $e_1,\dots,e_n$.

Let $\mathcal{X}=HH_n$, and let $e_1,\dots,e_n$ be an orthonormal basis of $E$. For $g=[g_{ij}]\in U(n)$ let $\hat g\colon E\to E$ be the
linear map with $\hat g(e_j)=\sum_ig_{ij}e_i$. Then $g\mapsto\hat g$ is an isomorphism of $U(n)$ onto the group of the unitary maps $E\to
E$, and all these maps are complete isometries by {prf:ref}`lem-homogeneous-unitaries`(2). Let

$$
w_r\colon E\to C(U(n),M_{m_r}),\qquad w_r(x)(g)=v_r(\hat g(x)).
$$

For $k\geq1$ and $x\in M_k(E)$ the norm of $(w_r)_k(x)$ is the supremum of the numbers $\|(v_r)_k(\hat g_k(x))\|$ over all $g\in U(n)$
({prf:ref}`ex-matrix-norms`(3)). The neutral element of $U(n)$ and the equality $\|\hat g_k(x)\|=\|x\|$ show that

$$
\|(v_r)_k(x)\|\leq\|(w_r)_k(x)\|\leq\|x\|.
$$

So $\|(w_r)_k(x)\|\to\|x\|$ by {prf:ref}`lem-increasing-compressions`(2), and $w_r$ is injective. For $h\in U(n)$ let $T_h$ be the
$*$-automorphism of $C(U(n),M_{m_r})$ with $(T_hf)(g)=f(gh)$. Since $\widehat{gh}=\hat g\hat h$, we have

$$
T_hw_r(x)=w_r(\hat h(x))\qquad\text{for }h\in U(n)\text{ and }x\in E.
$$ (eq-translation-homogeneous)

In particular $\|w_r(\hat h(x))\|=\|w_r(x)\|$. The unitary maps act transitively on the unit vectors of $E$, so there is $c_r>0$ with
$\|w_r(x)\|=c_r\|x\|$ for all $x\in E$, and $c_r=\|w_r(e_1)\|\to1$. Let $F_r=w_r(E)$. The map $c_r^{-1}w_r\colon E\to F_r$ is a linear
isometry onto $F_r$. So $F_r$ is Hilbertian, the elements $c_r^{-1}w_r(e_j)$ with $j\leq n$ are an orthonormal basis of $F_r$, and the
unitary maps $F_r\to F_r$ are the maps $w_r\hat hw_r^{-1}$ with $h\in U(n)$. By {eq}`eq-translation-homogeneous` such a map is the
restriction of the $*$-automorphism $T_h$, and so it is a complete isometry ({prf:ref}`prop-cb-norm-operator-spaces`(4)). By
{prf:ref}`lem-homogeneous-unitaries`(2) the space $F_r$ is homogeneous. So $F_r\in\mathcal{M}$. For $k\geq1$ and $a_1,\dots,a_n\in M_k$ we
have

$$
\Bigl\|\sum_ja_j\otimes c_r^{-1}w_r(e_j)\Bigr\|=c_r^{-1}\Bigl\|(w_r)_k\Bigl(\sum_ja_j\otimes e_j\Bigr)\Bigr\|\longrightarrow\Bigl\|\sum_ja_j\otimes e_j\Bigr\|.
$$

So the orthonormal bases $c_r^{-1}w_r(e_1),\dots,c_r^{-1}w_r(e_n)$ converge at every level to $e_1,\dots,e_n$.

(3) By (2), and since the weak topology is metrizable ({prf:ref}`prop-level-distances`(5)), there is a sequence of points
$F_r\in\mathcal{M}$ that converges to $E$ weakly. By assumption it converges strongly. The set of the $1$-exact points is strongly closed
({prf:ref}`prop-exactness-constant-distance`(2)) and contains all $F_r$ by (1). So it contains $E$.
:::

:::{prf:corollary} The set of the $1$-exact points
:label: cor-one-exact-locus

Let $n\geq1$, let $\mathcal{X}$ be one of the sets $OS_n$, $OSy_n$, and $HH_n$, and let $\mathcal{X}_1$ be the set of the $1$-exact points
of $\mathcal{X}$.

1. The set $\mathcal{X}_1$ is closed and separable for the strong topology, and it is dense in $\mathcal{X}$ for the weak topology.
1. If $\mathcal{X}$ is $OS_n$ or $OSy_n$, then $\mathcal{X}_1$ is the closure of the set of the matricial points in the strong topology.
1. Each of the sets $OS_1$, $HH_1$, $OSy_1$, and $OSy_2$ consists of one point, and this point is $1$-exact.
:::

For the Borel class of $\mathcal{X}_1$ in the weak topology see also {prf:ref}`thm-one-exact-complexity`.

:::{prf:proof}
Part (2) is {prf:ref}`prop-exactness-constant-distance`(3) for $OS_n$ and the last claim of {prf:ref}`prop-exactness-constant-systems` for
$OSy_n$. In (1) the set $\mathcal{X}_1$ is strongly closed by {prf:ref}`prop-exactness-constant-distance`(2), and it is weakly dense by
{prf:ref}`prop-matricial-objects-dense`(1) and (2). For $OS_n$ and $OSy_n$ the set of the matricial points is separable for the strong
topology by {prf:ref}`prop-strongly-separable-subspaces`(3), and so is its closure $\mathcal{X}_1$. The strong topology of $HH_n$ is the
subspace topology of $OS_n$, and the $1$-exact points of $HH_n$ form a subset of the separable metric space of the $1$-exact points of
$OS_n$. So they are a separable set too. In (3) the sets have one point by {prf:ref}`prop-small-operator-spaces`, and the $1$-exact points
are dense by (1).
:::

(sec-exactness-continuity-points)=
## Points of continuity

If operator spaces converge weakly, the maps that match suitable bases converge at every level, but their completely bounded norms need not
converge. The exactness constants of the limit and of its dual bound these norms.

:::{prf:theorem} Weak convergence and exactness constants
:label: thm-continuity-points-exactness

Let $n\geq1$, let $\mathcal{X}$ be one of the sets $OS_n$, $OSy_n$, and $HH_n$, and let $E\in\mathcal{X}$. Let $E^*$ be the dual operator
space of $E$.

1. Let $E_r\in\mathcal{X}$, $r\geq1$, have admissible bases that converge at every level to an admissible basis of $E$, and let $T_r\colon
   E\to E_r$ be the marked maps ({prf:ref}`def-marked-bases`). Then

   $$
     \limsup_{r\to\infty}\|T_r^{-1}\|_{\mathrm{cb}}\leq\operatorname{ex}(E),\qquad\limsup_{r\to\infty}\|T_r\|_{\mathrm{cb}}\leq\operatorname{ex}(E^*),
   $$

   and so $\limsup_rd_{\mathrm{cb}}(E,E_r)\leq\operatorname{ex}(E)\operatorname{ex}(E^*)$. The last inequality holds for every sequence
   $(E_r)$ in $\mathcal{X}$ that converges to $E$ weakly.
1. Let $\mathcal{X}$ be $OS_n$ or $HH_n$. Then $E$ is a point of continuity of the identity map from the weak to the strong topology of
   $\mathcal{X}$ if and only if $\operatorname{ex}(E)=\operatorname{ex}(E^*)=1$.
1. Let $\mathcal{X}=OSy_n$. If $\operatorname{ex}(E)=\operatorname{ex}(E^*)=1$, then $E$ is a point of continuity of the identity map from
   the weak to the strong topology of $OSy_n$. If $E$ is such a point, then $\operatorname{ex}(E)=1$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-marked-bases`(1) we have $\|(T_r)_k\|\to1$ and $\|(T_r^{-1})_k\|\to1$ for every $k\geq1$. Let $u\colon E\to M_N$ be
linear and injective. The map $uT_r^{-1}\colon E_r\to M_N$ has its completely bounded norm at the level $N$
({prf:ref}`thm-smith-operator-spaces`). So

$$
\|T_r^{-1}\|_{\mathrm{cb}}=\|u^{-1}uT_r^{-1}\|_{\mathrm{cb}}\leq\|u^{-1}\|_{\mathrm{cb}}\|(uT_r^{-1})_N\|\leq\|u^{-1}\|_{\mathrm{cb}}\|u\|_{\mathrm{cb}}\|(T_r^{-1})_N\|.
$$

The right side converges to $\|u\|_{\mathrm{cb}}\|u^{-1}\|_{\mathrm{cb}}$ for $r\to\infty$. The infimum over $u$ gives the first inequality.

For the second one let $u\colon E^*\to M_N$ be linear and injective. The adjoint $T_r^*\colon E_r^*\to E^*$ satisfies
$\|T_r^*\|_{\mathrm{cb}}=\|T_r\|_{\mathrm{cb}}$ ({prf:ref}`prop-operator-space-dual`(2)) and $\|(T_r^*)_N\|=\|(T_r)_N\|$
({prf:ref}`prop-duality-isometry`(1)). As before,

$$
\|T_r\|_{\mathrm{cb}}=\|u^{-1}uT_r^*\|_{\mathrm{cb}}\leq\|u^{-1}\|_{\mathrm{cb}}\|(uT_r^*)_N\|\leq\|u^{-1}\|_{\mathrm{cb}}\|u\|_{\mathrm{cb}}\|(T_r)_N\|,
$$

and the second inequality follows. The maps $T_r$ are admissible bijections, so
$d_{\mathrm{cb}}(E,E_r)\leq\|T_r\|_{\mathrm{cb}}\|T_r^{-1}\|_{\mathrm{cb}}$. Let $E_r\to E$ weakly. The space $E$ has an admissible basis,
by {prf:ref}`lem-auerbach-operator-system` if $\mathcal{X}=OSy_n$. By {prf:ref}`prop-marked-bases`(2) the spaces $E_r$ have admissible bases
that converge to it at every level, and so the inequality holds.

(2) and (3). Let $\operatorname{ex}(E)=\operatorname{ex}(E^*)=1$, and let $E_r\to E$ weakly. Then $d_{\mathrm{cb}}(E,E_r)\to1$ by (1), and
so $E_r\to E$ strongly. Since both topologies are metrizable, $E$ is a point of continuity. Conversely, let $E$ be a point of continuity.
Then $\operatorname{ex}(E)=1$ by {prf:ref}`prop-matricial-objects-dense`(3). Let $\mathcal{X}$ be $OS_n$ or $HH_n$. By
{prf:ref}`prop-duality-isometry`(2) and (3) the map $F\mapsto F^*$ is a bijection of $\mathcal{X}$ onto itself that preserves the metrics
$\log d_{\mathrm{cb}}$ and $\delta_w$. So $E^*$ is a point of continuity too, and $\operatorname{ex}(E^*)=1$.
:::

For $r\geq2$ the space $E_r$ of {prf:ref}`prop-full-free-group-not-exact` is a point of $OS_{2r}$ with $\operatorname{ex}(E_r)>1$. So it is
not a point of continuity, and the weak and the strong topology of $OS_{2r}$ are different. The columns and the rows of the matrix algebras
behave in the opposite way.

:::{prf:example} Columns and rows
:label: ex-column-row-continuity

Let $n\geq1$, and let $C_n$ and $R_n$ be the first column and the first row of $M_n$ ({prf:ref}`ex-row-column`). Let $f_1,\dots,f_n\in
C_n^*$ be the coordinate functionals of the basis $e_{11},\dots,e_{n1}$ of $C_n$. We show that the linear map $C_n^*\to R_n$ with
$f_j\mapsto e_{1j}$ is a completely isometric isomorphism.

Let $a_1,\dots,a_n\in M_k$. By {prf:ref}`prop-operator-space-dual`(1) the norm of $\sum_ja_j\otimes f_j$ in $M_k(C_n^*)$ is the completely
bounded norm of the map $t\colon C_n\to M_k$ with $t(e_{j1})=a_j$. Let $c=\|\sum_ja_ja_j^*\|^{1/2}$, which is the norm of $\sum_ja_j\otimes
e_{1j}$ in $M_k(R_n)$. For $l\geq1$ and $b_1,\dots,b_n\in M_l$ the element $\sum_jb_j\otimes a_j$ of $M_l(M_k)$ is the product of the row
with the entries $1\otimes a_j$ and the column with the entries $b_j\otimes1$. So

$$
\Bigl\|t_l\Bigl(\sum_jb_j\otimes e_{j1}\Bigr)\Bigr\|=\Bigl\|\sum_jb_j\otimes a_j\Bigr\|\leq c\,\Bigl\|\sum_jb_j^*b_j\Bigr\|^{1/2}=c\,\Bigl\|\sum_jb_j\otimes e_{j1}\Bigr\|,
$$

and $\|t\|_{\mathrm{cb}}\leq c$. For $l=n$ and $b_j=e_{1j}$ the sum $\sum_jb_j^*b_j$ is $1$, and $\sum_je_{1j}\otimes a_j$ is the matrix
with the first row $a_1,\dots,a_n$ and with zeros elsewhere, which has the norm $c$. So $\|t\|_{\mathrm{cb}}=c$, and the claim is proved.
With {prf:ref}`prop-operator-space-dual`(2) and (3) it follows that $R_n^*$ is completely isometric to $C_n$.

The spaces $C_n$ and $R_n$ are matricial, so $\operatorname{ex}(C_n)=\operatorname{ex}(C_n^*)=1$ and
$\operatorname{ex}(R_n)=\operatorname{ex}(R_n^*)=1$. They are homogeneous and Hilbertian by {prf:ref}`ex-row-column`(1) and (2). By
{prf:ref}`thm-continuity-points-exactness`(2) both are points of continuity of the identity map from the weak to the strong topology of
$OS_n$, and also of $HH_n$.
:::

% history

The exact C*-algebras were introduced by Kirchberg. Pisier dates the notion to 1977 and writes that Kirchberg's main contributions to it
circulated only from the late 1980s (p. 285 of {cite}`Pisier2003`). He also reports that Kirchberg attached to every operator space $E$ a
number $\mathrm{locfin}(E)$, which is defined with unital completely positive maps, and refers for it to a paper of Kirchberg that appeared
in 1995 {cite:p}`Kirchberg1995` (p. 162 of {cite}`Pisier1995Exact`).

Pisier carried the idea over to operator spaces and completely bounded maps in a paper in the proceedings of a conference held in 1992.
There $\operatorname{ex}(X)$ is defined with the minimal tensor products of $X$ with $B(\ell^2)$, with the compact operators, and with their
quotient, and the main theorem of the first section says that it is the supremum of the distances of the subspaces of finite dimension to
spaces of compact operators. Pisier writes that the proof adapts the ideas of Kirchberg ((1)–(6), pp. 162–163 of {cite}`Pisier1995Exact`).
In his book the definition takes all C*-algebras and all ideals ((17.3), p. 285 of {cite}`Pisier2003`). The present page starts from the
distances, and the equality of the two numbers is {prf:ref}`thm-exactness-constant-tensor`. That a C*-algebra with a finite constant has the
constant $1$ is ascribed to Kirchberg in both works (Remark (ii), p. 164 of {cite}`Pisier1995Exact`) (Remark 17.4, p. 288 of
{cite}`Pisier2003`). The bound $n^2$ of {prf:ref}`def-exactness-constant` is far from the best one: every operator space of dimension $n$
has an exactness constant of at most $\sqrt n$ (Theorem 21.4, p. 336 of {cite}`Pisier2003`).

According to Pisier it was Wassermann who proved that the full C*-algebras of the free groups with at least two generators are not exact. In
his paper on exact operator spaces Pisier refers for this to Wassermann's article on tensor products of group C*-algebras
{cite:p}`Wassermann1976` (Remark (i), pp. 163–164 of {cite}`Pisier1995Exact`), and in his book to another article of Wassermann from the
same year (Remark 17.17(ii), p. 295 of {cite}`Pisier2003`). Pisier found a second proof through constants: for $n\geq2$ the linear span of
$n$ free unitary generators has an exactness constant of at least $n/(2\sqrt{n-1})$ (Theorem 7, p. 171 of {cite}`Pisier1995Exact`). This
number is $1$ for $n=2$. The proof of {prf:ref}`prop-full-free-group-not-exact` uses an ideal of sequences of matrices like the one in
Pisier's argument, where the limits are taken along an ultrafilter. He calls his argument similar to one of Wassermann. The inverses of the
generators are added, so that the bound is larger than $1$ for two generators as well.

In the same paper Pisier studied the two topologies on the set of the operator spaces of dimension $n$ and proved that the points of
continuity are the spaces $E$ for which $E$ and $E^*$ have the constant $1$ (Corollaries 15 and 17, pp. 179–181 of {cite}`Pisier1995Exact`).
Junge and Pisier used this in 1995 to show that $OS_n$ is not separable for the strong topology if $n\geq3$, and they noted that the spaces
of matrices are weakly dense in $OS_n$, and that the $1$-exact points of $HH_n$ are weakly dense in $HH_n$ (Proposition 2.2, Theorem 2.3,
and Remark 2.5, pp. 344–347 of {cite}`JungePisier1995`). Goldbring and Sinclair described the set of the $1$-exact spaces as the strong
closure of the spaces of matrices, noted that it is weakly dense, and remarked that their discussion carries over to operator systems
(Section 2 and Remark 2.7 of {cite}`GoldbringSinclair2017`).

A preprint of Lupini from 2026, which has not been refereed, contains the weak density and the $1$-exactness of the spaces of matrices for
all three sets $OS_n$, $OSy_n$, and $HH_n$, and the passage from arbitrary to unital embeddings of operator systems (Section 5.1 and Lemma
6.5 of {cite}`LupiniOperatorPlanes2026`). {prf:ref}`prop-exactness-constant-systems` and {prf:ref}`prop-matricial-objects-dense` follow it.
For $OS_n$ and for the density in $HH_n$ the preprint refers to the papers of Pisier and of Junge and Pisier.

% formalisation-note

The library Tau Ceti contains the exact C*-algebras, in files by the Tau Ceti contributors. The file
`TauCeti/Analysis/CStarAlgebra/MinTensor/Exact.lean` has the definition by tensor products, the files `Subalgebra.lean`, `Nuclear.lean`, and
`Converse.lean` in the folder `TauCeti/Analysis/CStarAlgebra/MinTensor/Exact` have the exactness of subalgebras, of nuclear C*-algebras, and
of matrix algebras over exact C*-algebras. The file `QuotientNorm.lean` in the same folder expresses exactness by the norms of quotients. No
declarations for the exactness constants of operator spaces, for the lifting of tensors over linear subspaces of C*-algebras, and for the
two topologies on the sets of the operator spaces were found in Mathlib or in Tau Ceti.
