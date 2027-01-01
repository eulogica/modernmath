(sec-absolute-sums-banach-lattices)=
# Absolute sums of Banach lattices

An absolute sum is a direct sum of Banach lattices in which the norm of a family is computed from the norms of its members, by a fixed norm
that does not depend on the signs of the coordinates.

For example, the space $\ell^1\times C([0,1])$ with the norm $\frac12(\|x\|_1+\|f\|_\infty)+\frac12\max\{\|x\|_1,\|f\|_\infty\}$ of a pair
$(x,f)$ is an absolute sum of two Banach lattices. The $\ell^p$-sums with $1\leq p<\infty$ and the $c_0$-sums of arbitrary families are
absolute sums, and every finite-dimensional Banach lattice other than $\{0\}$ is an absolute sum of copies of the real line.

This page contains, as its main results, the description of the dual space of an absolute sum and of the norms of positive maps on it
({prf:ref}`prop-absolute-sum-duality`); the representation of finite-dimensional Banach lattices
({prf:ref}`prop-finite-dimensional-absolute-norm`); the characterisation by finite sets of positive elements of the positive dual constant
$\gamma(A)$ of a Banach lattice $A$, which is the smallest norm of a weak* limit of positive functionals of norm $1$, with the consequence
that $\gamma(A)>0$ if and only if $A$ has an order unit ({prf:ref}`lem-positive-dual-tests`); the values of $\gamma(A)$, in particular for
absolute sums ({prf:ref}`prop-positive-dual-constant-sums`); and the density of the functionals that attain their norm at a positive element
among the positive functionals of norm $1$ ({prf:ref}`cor-positive-bishop-phelps`).

It also contains the definitions of absolute norms and of absolute sums ({prf:ref}`def-absolute-norm` and {prf:ref}`def-absolute-sum`) with
their first properties ({prf:ref}`prop-absolute-norm-rules` and {prf:ref}`prop-absolute-sum-rules`); the $\ell^1$-additive coordinates of an
absolute norm, which split off as an $\ell^1$-sum ({prf:ref}`def-additive-coordinate` and {prf:ref}`prop-additive-coordinates`); the
definition of $\gamma(A)$ ({prf:ref}`def-positive-dual-constant`) and an example in which it is a given number in $(0,1]$
({prf:ref}`ex-clipped-free-lattice`); and the decomposition norms that are defined by an absolute norm and a locally finite cover of its
index set ({prf:ref}`def-cover-decomposition-norm` and {prf:ref}`prop-cover-decomposition-norm`).

**Conventions.** Vector spaces are real, and $\mathbb{N}=\{1,2,\dots\}$. Sums over the empty set and maxima and suprema of empty sets of
nonnegative numbers are $0$. For a set $\Gamma$, which may be empty, $c_{00}(\Gamma)$ is the vector lattice of the functions
$t=(t_i)_{i\in\Gamma}$ from $\Gamma$ to $\mathbb{R}$ whose *support* $\operatorname{supp}t=\{i\in\Gamma:t_i\neq0\}$ is finite, with the
coordinatewise order; so $|t|=(|t_i|)_{i\in\Gamma}$. Its unit vectors are written $e_i$. For $t\in c_{00}(\Gamma)$ and $A\subseteq\Gamma$ we
write $t|_A$ for the element of $c_{00}(\Gamma)$ that agrees with $t$ on $A$ and is $0$ outside $A$, and we regard $c_{00}(A)$ as the
subspace of the $t\in c_{00}(\Gamma)$ with $\operatorname{supp}t\subseteq A$. If $\Gamma=\{1,\dots,m\}$, then $c_{00}(\Gamma)=\mathbb{R}^m$.
The dual $X^*$ of a Banach lattice $X$ is a Banach lattice for the order in which $f\geq0$ means that $f(x)\geq0$ for all $x\in X_+$
({prf:ref}`thm-dual-banach-lattice`). A linear map is *contractive* if its norm is at most $1$. The free Banach lattice
$\mathrm{FBL}(\Gamma)$ and its free generators $d_i$, $i\in\Gamma$, are those of {prf:ref}`prop-free-lattice-set`.

(sec-absolute-norms)=
## Absolute norms

:::{prf:definition} Absolute norm
:label: def-absolute-norm

Let $\Gamma$ be a set. A norm $\rho$ on $c_{00}(\Gamma)$ is *absolute* if $\rho(t)=\rho(|t|)$ for all $t\in c_{00}(\Gamma)$, and it is
*normalised* if $\rho(e_i)=1$ for all $i\in\Gamma$. For $A\subseteq\Gamma$ we write $\rho_A$ for the restriction of $\rho$ to $c_{00}(A)$,
which is an absolute norm on $c_{00}(A)$, normalised if $\rho$ is. If $\rho$ is a normalised absolute norm on $c_{00}(\Gamma)$, its *dual
norm* is the function

$$
 \rho^*(z)=\sup\Bigl\{\sum_{i\in\Gamma}z_it_i:t\in c_{00}(\Gamma),\ \rho(t)\leq1\Bigr\}
 \qquad(z\in c_{00}(\Gamma)).
$$
:::

The norms $\|t\|_p=(\sum_i|t_i|^p)^{1/p}$ for $1\leq p<\infty$ and $\|t\|_\infty=\max_i|t_i|$ are normalised absolute norms, and so is
$a\|\cdot\|_1+(1-a)\|\cdot\|_\infty$ for $0\leq a\leq1$. The norm $\max\{|t_1|,|t_2|,|t_1+t_2|\}$ on $\mathbb{R}^2$ is not absolute, since
its values at $(1,1)$ and $(1,-1)$ are $2$ and $1$.

:::{prf:proposition} Rules for absolute norms
:label: prop-absolute-norm-rules

Let $\Gamma$ be a set and $\rho$ an absolute norm on $c_{00}(\Gamma)$.

1. If $s,t\in c_{00}(\Gamma)$ and $|s|\leq|t|$, then $\rho(s)\leq\rho(t)$. In particular $\rho(t|_A)\leq\rho(t)$ for every
   $A\subseteq\Gamma$.
1. If $\rho$ is normalised, then $\max_i|t_i|\leq\rho(t)\leq\sum_i|t_i|$ for all $t\in c_{00}(\Gamma)$.
1. Let $b_i=\rho(e_i)$ for $i\in\Gamma$. Then $t\mapsto\rho((t_i/b_i)_{i\in\Gamma})$ is a normalised absolute norm on $c_{00}(\Gamma)$.
1. Let $\rho$ be normalised. Then $\rho^*$ is a normalised absolute norm on $c_{00}(\Gamma)$, and $\sum_i|z_it_i|\leq\rho^*(z)\rho(t)$ for
   all $z,t\in c_{00}(\Gamma)$. For every $z\in c_{00}(\Gamma)$ there is $t\in c_{00}(\Gamma)$ with $\rho(t)\leq1$,
   $\sum_iz_it_i=\rho^*(z)$, $\operatorname{supp}t\subseteq\operatorname{supp}z$, and $z_it_i\geq0$ for all $i\in\Gamma$. Moreover
   $(\rho_A)^*=(\rho^*)_A$ for every $A\subseteq\Gamma$.
1. If $\rho$ is normalised, then $(\rho^*)^*=\rho$. If $\sigma$ is another normalised absolute norm on $c_{00}(\Gamma)$ and $C>0$, then
   $\rho\leq C\sigma$ if and only if $\sigma^*\leq C\rho^*$.
:::

:::{prf:proof}
(1) Suppose first that $s$ and $t$ differ in one coordinate $j$ only. Then $t_j\neq0$, and $s_j=\theta t_j$ with $-1\leq\theta\leq1$. Let
$t'$ be the vector with $t'_j=-t_j$ and $t'_i=t_i$ for $i\neq j$. Then $s=\frac{1+\theta}2t+\frac{1-\theta}2t'$, and
$\rho(t')=\rho(|t'|)=\rho(|t|)=\rho(t)$. So $\rho(s)\leq\rho(t)$. In general $\operatorname{supp}s\subseteq\operatorname{supp}t$, and we can
go from $t$ to $s$ in finitely many steps, replacing one coordinate $t_i$ by $s_i$ in each step. In no step does the value of $\rho$
increase.

(2) We have $|t_j|e_j\leq|t|$ for every $j$, so $|t_j|=\rho(|t_j|e_j)\leq\rho(t)$ by (1). The second inequality is the triangle inequality
for $t=\sum_it_ie_i$.

(3) The numbers $b_i$ are positive, so $t\mapsto(t_i/b_i)_i$ is a linear bijection of $c_{00}(\Gamma)$ that maps $|t|$ to the modulus of the
image of $t$. The value of the norm at $e_i$ is $\rho(e_i)/b_i=1$.

(4) If $\rho(t)\leq1$, then $\sum_iz_it_i\leq\sum_i|z_i|$ by (2). So $\rho^*(z)\leq\sum_i|z_i|$ is finite. The set of all $t$ with
$\rho(t)\leq1$ is symmetric, so $\rho^*(z)=\rho^*(-z)$, and $\rho^*$ is a seminorm. Testing with $t=\pm e_j$ gives $|z_j|\leq\rho^*(z)$. So
$\rho^*$ is a norm, and $\rho^*(e_j)=1$ by the two estimates.

Let $z\in c_{00}(\Gamma)$ and $A=\operatorname{supp}z$. For $t\in c_{00}(\Gamma)$ with $\rho(t)\leq1$ let $t'_i=|t_i|$ if $z_i>0$,
$t'_i=-|t_i|$ if $z_i<0$, and $t'_i=0$ if $z_i=0$. Then $|t'|\leq|t|$, so $\rho(t')\leq1$ by (1), and

$$
 \sum_iz_it_i\leq\sum_i|z_it_i|=\sum_iz_it'_i .
$$ (eq-absolute-dual-signs)

Hence $\rho^*(z)$ is the supremum of $\sum_iz_it_i$ over the set of the $t\in c_{00}(A)$ with $\rho(t)\leq1$ and $z_it_i\geq0$ for all $i$.
This set is closed and bounded in the finite-dimensional space $c_{00}(A)$. So it is compact by {prf:ref}`thm-finite-dimensional-norms` and
{prf:ref}`thm-heine-borel`, and the supremum is attained. By {eq}`eq-absolute-dual-signs`, $\sum_i|z_it_i|\leq\rho^*(z)$ whenever
$\rho(t)\leq1$, and the inequality in (4) follows by homogeneity. It also follows that $\rho^*(z)$ is the supremum of $\sum_i|z_i||t_i|$
over all $t$ with $\rho(t)\leq1$. This number depends only on $|z|$, so $\rho^*$ is absolute. If $z\in c_{00}(B)$ for a set
$B\subseteq\Gamma$, the supremum is attained at some $t\in c_{00}(A)\subseteq c_{00}(B)$, so $(\rho_B)^*(z)=\rho^*(z)$.

(5) By (4), $\sum_iz_it_i\leq\rho^*(z)\rho(t)$, so $(\rho^*)^*(t)\leq\rho(t)$. Let $t\neq0$ and $A=\operatorname{supp}t$. By
{prf:ref}`cor-norming-functionals`, applied to $c_{00}(A)$ with the norm $\rho_A$, there is a linear functional $f$ on $c_{00}(A)$ with
$|f|\leq\rho_A$ and $f(t)=\rho(t)$. Put $z_i=f(e_i)$ for $i\in A$ and $z_i=0$ for the other $i$. Then $f(s)=\sum_iz_is_i$ for $s\in
c_{00}(A)$, so $\rho^*(z)=(\rho_A)^*(z)\leq1$, and $\rho(t)=\sum_iz_it_i\leq(\rho^*)^*(t)$. This proves the first statement.

Let $\rho\leq C\sigma$. If $\sigma(t)\leq1$, then $\rho(t/C)\leq1$, so $\sum_iz_it_i\leq C\rho^*(z)$. Hence $\sigma^*\leq C\rho^*$. If
conversely $\sigma^*\leq C\rho^*$, then the same argument for $\sigma^*$ and $\rho^*$ gives $(\rho^*)^*\leq C(\sigma^*)^*$, which is
$\rho\leq C\sigma$.
:::

By (5) every normalised absolute norm is the dual norm of a normalised absolute norm, and so it can be defined by its dual norm. For
example, the dual norm of $\|\cdot\|_1$ is $\|\cdot\|_\infty$, and the dual norm of $\|\cdot\|_\infty$ is $\|\cdot\|_1$. If a normalised
absolute norm on $c_{00}(\mathbb{N})$ is invariant under permutations of the coordinates, then its restriction to the nonnegative sequences
is a symmetric gauge function; compare {prf:ref}`def-symmetric-gauge-function`.

(sec-absolute-sums)=
## Absolute sums

:::{prf:definition} Absolute sum
:label: def-absolute-sum

Let $\Gamma$ be a set, $\rho$ an absolute norm on $c_{00}(\Gamma)$, and $(X_i)_{i\in\Gamma}$ a family of Banach lattices. For
$x=(x_i)_{i\in\Gamma}\in\prod_{i\in\Gamma}X_i$ and a finite set $B\subseteq\Gamma$ let

$$
 \rho_B(x)=\rho(t),\qquad\text{where }t_i=\|x_i\|\text{ for }i\in B\text{ and }t_i=0\text{ for }i\in\Gamma\setminus B,
$$

which is the value of the norm $\rho_B$ at the vector $(\|x_i\|)_{i\in B}$. The *absolute sum* $\bigl(\bigoplus_{i\in\Gamma}X_i\bigr)_\rho$
is the set of all $x\in\prod_{i\in\Gamma}X_i$ with the following property: for every $\varepsilon>0$ there is a finite set
$A\subseteq\Gamma$ such that $\rho_B(x)\leq\varepsilon$ for every finite set $B\subseteq\Gamma\setminus A$. It has the coordinatewise order
and the norm

$$
 \|x\|=\sup\{\rho_B(x):B\subseteq\Gamma\text{ finite}\}.
$$

This number is finite. Indeed, if $A$ is a finite set with the stated property for $\varepsilon=1$, then $\rho_B(x)\leq\rho_{B\cap
A}(x)+\rho_{B\setminus A}(x)\leq\rho_A(x)+1$ for every finite $B$.
:::

If $\Gamma$ is finite, the absolute sum is the whole product, and $\|x\|=\rho((\|x_i\|)_{i\in\Gamma})$ by
{prf:ref}`prop-absolute-norm-rules`(1). For $\rho=\|\cdot\|_p$ with $1\leq p<\infty$ the absolute sum is the $\ell^p$-sum, and for
$\rho=\|\cdot\|_\infty$ it is the $c_0$-sum of the family ({prf:ref}`def-lp-sum`). In particular the sum $A\oplus_1A'$ of two Banach
lattices and the sum $A\oplus_\infty A'$ of {prf:ref}`def-lattice-direct-sums` are absolute sums.

:::{prf:proposition} Rules for absolute sums
:label: prop-absolute-sum-rules

Let $\Gamma$ be a set, $\rho$ an absolute norm on $c_{00}(\Gamma)$, $(X_i)_{i\in\Gamma}$ a family of Banach lattices,
$X=\bigl(\bigoplus_{i\in\Gamma}X_i\bigr)_\rho$, and $b_i=\rho(e_i)$ for $i\in\Gamma$.

1. $X$ is an ideal of the vector lattice $\prod_{i\in\Gamma}X_i$, and it is a Banach lattice. The families of finite support form a dense
   ideal of $X$, and the norm of such a family $x$ is $\rho((\|x_i\|)_{i\in\Gamma})$. So $X$ is a completion of the normed vector lattice of
   the families of finite support with this norm.
1. For $A\subseteq\Gamma$ let $X_A$ be the set of all $x\in X$ with $x_i=0$ for $i\in\Gamma\setminus A$. Then $X_A$ is a projection band of
   $X$. Its band projection $P_A$ maps $x$ to the family that agrees with $x$ on $A$ and is $0$ outside $A$, and $P_A$ is a contractive
   lattice homomorphism. The restriction of families to $A$ is an isometric lattice isomorphism of $X_A$ onto $\bigl(\bigoplus_{i\in
   A}X_i\bigr)_{\rho_A}$.
1. For $j\in\Gamma$ let $\iota_j\colon X_j\to X$ map $u$ to the family with $j$-th member $u$ and all other members $0$, and let
   $\pi_j\colon X\to X_j$, $\pi_j(x)=x_j$. These are lattice homomorphisms with $\pi_j\iota_j=\mathrm{id}$, $\|\iota_j(u)\|=b_j\|u\|$ for
   $u\in X_j$, and $b_j\|\pi_j(x)\|\leq\|x\|$ for $x\in X$.
1. Let $1\leq\lambda<\infty$. If $X$ is $\lambda$-projective, then so are $X_j$ for every $j\in\Gamma$ and $\bigl(\bigoplus_{i\in
   A}X_i\bigr)_{\rho_A}$ for every $A\subseteq\Gamma$. The same holds with *$\lambda$-projective for separable Banach lattices* in place of
   *$\lambda$-projective*.
1. If $\Gamma$ is countable and all $X_i$ are separable, then $X$ is separable.
1. Let $\sigma$ be the normalised absolute norm $\sigma(t)=\rho((t_i/b_i)_{i\in\Gamma})$ on $c_{00}(\Gamma)$. Then
   $(x_i)_{i\in\Gamma}\mapsto(b_ix_i)_{i\in\Gamma}$ is an isometric lattice isomorphism of $X$ onto
   $\bigl(\bigoplus_{i\in\Gamma}X_i\bigr)_\sigma$.
1. Let $\sigma$ be an absolute norm on $c_{00}(\Gamma)$ and $D\geq0$ with $\sigma\leq D\rho$, let $(Y_i)_{i\in\Gamma}$ be a family of Banach
   lattices, let $C\geq0$, and let $T_i\colon X_i\to Y_i$ be bounded linear maps with $\|T_i\|\leq C$ for all $i\in\Gamma$. Then
   $x\mapsto(T_ix_i)_{i\in\Gamma}$ is a linear map of $X$ into $\bigl(\bigoplus_{i\in\Gamma}Y_i\bigr)_\sigma$ of norm at most $CD$. It is a
   lattice homomorphism if all $T_i$ are lattice homomorphisms.
:::

:::{prf:proof}
Part (1) of {prf:ref}`prop-absolute-norm-rules` is used without mention.

(1) The product is a vector lattice with coordinatewise operations. Let $x,y\in\prod_iX_i$, let $a\in\mathbb{R}$, and let $B\subseteq\Gamma$
be finite. Then $\rho_B(x+y)\leq\rho_B(x)+\rho_B(y)$ and $\rho_B(ax)=|a|\rho_B(x)$, and if $|x|\leq|y|$, then $\rho_B(x)\leq\rho_B(y)$. So
$X$ is a solid linear subspace, and the norm of $X$ satisfies the triangle inequality, is homogeneous, and is monotone in $|x|$. Since

$$
 b_j\|x_j\|=\rho_{\{j\}}(x)\leq\|x\|\qquad(j\in\Gamma),
$$ (eq-absolute-sum-coordinates)

$\|x\|=0$ only for $x=0$. If $x_i=0$ for all $i$ outside a finite set $A$, then $\rho_B(x)=\rho_{B\cap A}(x)\leq\rho_A(x)$ for every finite
$B$. So $x\in X$ and $\|x\|=\rho_A(x)=\rho((\|x_i\|)_{i\in\Gamma})$. The families of finite support form an ideal. To see that it is dense,
let $x\in X$ and $\varepsilon>0$, let $A$ be a finite set with $\rho_B(x)\leq\varepsilon$ for all finite $B\subseteq\Gamma\setminus A$, and
let $y$ agree with $x$ on $A$ and be $0$ outside $A$. Then $\rho_B(x-y)=\rho_{B\setminus A}(x)\leq\varepsilon$ for every finite $B$, so
$\|x-y\|\leq\varepsilon$.

It remains to show that $X$ is complete. Let $(x^n)$ be a Cauchy sequence in $X$. By {eq}`eq-absolute-sum-coordinates` the sequence
$(x^n_i)_n$ converges in $X_i$ to some $x_i$ for every $i\in\Gamma$. Let $x=(x_i)_{i\in\Gamma}$. For a finite set $B$ and
$y,y'\in\prod_iX_i$ we have $|\rho_B(y)-\rho_B(y')|\leq\rho_B(y-y')\leq\sum_{i\in B}b_i\|y_i-y'_i\|$, so $\rho_B(y)$ depends continuously on
the finitely many members $y_i$ with $i\in B$. Let $\varepsilon>0$, and choose $N$ with $\|x^n-x^m\|\leq\varepsilon$ for $n,m\geq N$. Then
$\rho_B(x^n-x^m)\leq\varepsilon$ for every finite $B$, and for $m\to\infty$ we get

$$
 \rho_B(x^n-x)\leq\varepsilon\qquad(n\geq N,\ B\subseteq\Gamma\text{ finite}).
$$

Since $x^N\in X$, there is a finite set $A$ with $\rho_B(x^N)\leq\varepsilon$ for all finite $B\subseteq\Gamma\setminus A$. For these $B$ we
have $\rho_B(x)\leq\rho_B(x-x^N)+\rho_B(x^N)\leq2\varepsilon$. Since $\varepsilon>0$ was arbitrary, $x\in X$, and $\|x^n-x\|\leq\varepsilon$
for $n\geq N$.

(2) For $x\in X$ let $P_Ax$ be the family that agrees with $x$ on $A$ and is $0$ outside $A$. Since $|P_Ax|\leq|x|$, we have $P_Ax\in X$ and
$\|P_Ax\|\leq\|x\|$. The map $P_A$ is linear with $|P_Ax|=P_A|x|$, so it is a lattice homomorphism by {prf:ref}`prop-lattice-homomorphisms`.
If $x\in X$ is disjoint from all elements of $X_A$, then it is disjoint from $P_Ax$, so $|x_i|=|x_i|\wedge|x_i|=0$ for $i\in A$. Conversely,
a family in $X$ that vanishes on $A$ is disjoint from all elements of $X_A$. So $(X_A)^\perp=X_{\Gamma\setminus A}$, and in the same way
$(X_{\Gamma\setminus A})^\perp=X_A$. A disjoint complement is a band ({prf:ref}`prop-bands`), and $x=P_Ax+(x-P_Ax)$ for $x\in X$. So $X_A$
is a projection band with band projection $P_A$. For $x\in X_A$ and finite $B\subseteq\Gamma$ we have $\rho_B(x)=\rho_{B\cap A}(x)$.
Therefore a family $x\in\prod_iX_i$ that vanishes outside $A$ belongs to $X$ if and only if its restriction to $A$ belongs to
$\bigl(\bigoplus_{i\in A}X_i\bigr)_{\rho_A}$, and the two norms are equal.

(3) All operations are coordinatewise, the equation for $\iota_j$ follows from (1), and the inequality for $\pi_j$ is
{eq}`eq-absolute-sum-coordinates`.

(4) {prf:ref}`lem-projective-retract` is applied to $\iota_j$ and $\pi_j$, where $\|\iota_j\|\|\pi_j\|\leq1$ by (3), and to the inclusion of
$X_A$ into $X$ and the map $P_A\colon X\to X_A$, which are contractive with composition $\mathrm{id}$ on $X_A$ by (2).

(5) Let $D_i$ be a countable dense subset of $X_i$ with $0\in D_i$. The set of the families of finite support with members in the sets $D_i$
is countable. If $x\in X$ vanishes outside a finite set $A$, then for every $\varepsilon>0$ there is such a family $y$, also vanishing
outside $A$, with $\|x-y\|\leq\sum_{i\in A}b_i\|x_i-y_i\|\leq\varepsilon$. So the assertion follows from the density in (1).

(6) By {prf:ref}`prop-absolute-norm-rules`(3) $\sigma$ is a normalised absolute norm. For $x\in\prod_iX_i$ let $bx=(b_ix_i)_i$. Then
$\sigma_B(bx)=\rho_B(x)$ for all finite $B$. The map $x\mapsto bx$ is a lattice isomorphism of the product onto itself, because all $b_i$
are positive.

(7) Let $x\in X$ and $Tx=(T_ix_i)_i$. Since $\|T_ix_i\|\leq C\|x_i\|$ for all $i$, we have $\sigma_B(Tx)\leq C\sigma_B(x)\leq CD\rho_B(x)$
for every finite $B$. This shows that $Tx$ belongs to the second sum and that $\|Tx\|\leq CD\|x\|$. The last assertion is clear, because the
operations are coordinatewise.
:::

By (6) it is no restriction to consider normalised absolute norms only. By (3) each summand $X_j$ is then isometrically lattice isomorphic
to a closed vector sublattice of $X$, and $\pi_j$ is contractive.

:::{prf:proposition} Finite-dimensional Banach lattices
:label: prop-finite-dimensional-absolute-norm

For $m\in\mathbb{N}$ and every absolute norm $\rho$ on $\mathbb{R}^m$ the space $\mathbb{R}^m$ with the norm $\rho$ and the coordinatewise
order is a Banach lattice, the absolute sum of $m$ copies of $\mathbb{R}$. Conversely, let $X\neq\{0\}$ be a Banach lattice of finite
dimension $m$. Then $X$ has a basis $a_1,\dots,a_m$ that consists of pairwise disjoint atoms of norm $1$, and for every such basis

$$
 \rho(t)=\Bigl\|\sum_{k=1}^mt_ka_k\Bigr\|\qquad(t\in\mathbb{R}^m)
$$

is a normalised absolute norm on $\mathbb{R}^m$, and $t\mapsto\sum_kt_ka_k$ is an isometric lattice isomorphism of $(\mathbb{R}^m,\rho)$
onto $X$.
:::

:::{prf:proof}
The first statement is contained in {prf:ref}`def-absolute-sum` and {prf:ref}`prop-absolute-sum-rules`(1).

Let $X$ be as in the second statement. If $x_1,\dots,x_n\in X$ are pairwise disjoint, then

$$
 \Bigl|\sum_{k=1}^ns_kx_k\Bigr|=\sum_{k=1}^n|s_k||x_k|\qquad(s_1,\dots,s_n\in\mathbb{R}).
$$ (eq-disjoint-modulus)

This follows by induction from {prf:ref}`prop-vector-lattice-rules`(5), because $\sum_{k<n}|s_k||x_k|$ is disjoint from $|s_n||x_n|$ by part
(4) of that proposition. If moreover all $x_k$ are nonzero, then they are linearly independent by {eq}`eq-disjoint-modulus`. So there is a
largest number $n$ for which $X_+$ has pairwise disjoint nonzero elements $x_1,\dots,x_n$, and $1\leq n\leq m$. We fix such elements.

The vector lattice $X$ is Archimedean by {prf:ref}`prop-lattice-norm`(2). Each $x_k$ is an atom. Otherwise there would be nonzero
$u,v\in[0,x_k]$ with $u\wedge v=0$ by {prf:ref}`prop-atoms-disjoint-elements`, and $x_k$ could be replaced by the two elements $u$ and $v$,
which are disjoint from the other $x_l$. This contradicts the choice of $n$. Moreover $0$ is the only element of $X$ that is disjoint from
all $x_k$, since otherwise the modulus of such an element could be added to $x_1,\dots,x_n$. Let $a_k=\|x_k\|^{-1}x_k$, which is again an
atom, and let $c_k$ be its coefficient functional ({prf:ref}`prop-atom-coefficients`(2)). For $x\in X$ let $y=x-\sum_{l=1}^nc_l(x)a_l$. We
have $c_k(a_k)=1$, and $c_k(a_l)=0$ for $l\neq k$ by part (4) of the same proposition. So $c_k(y)=0$, which means that $y$ is disjoint from
$a_k$, for every $k$. Hence $y=0$. So $a_1,\dots,a_n$ span $X$, they are a basis, and $n=m$.

Now let $a_1,\dots,a_m$ be any basis of pairwise disjoint atoms of norm $1$. Then $t\mapsto\sum_kt_ka_k$ is a linear bijection of
$\mathbb{R}^m$ onto $X$, and it is a lattice homomorphism by {eq}`eq-disjoint-modulus` and {prf:ref}`prop-lattice-homomorphisms`. Hence
$\rho$ is a norm with $\rho(|t|)=\|\,|\sum_kt_ka_k|\,\|=\rho(t)$, and $\rho(e_k)=\|a_k\|=1$.
:::

(sec-absolute-sum-duality)=
## Dual spaces and positive maps

:::{prf:proposition} Functionals and positive maps on absolute sums
:label: prop-absolute-sum-duality

Let $\Gamma$ be a set, $\rho$ a normalised absolute norm on $c_{00}(\Gamma)$, $(X_i)_{i\in\Gamma}$ a family of Banach lattices,
$X=\bigl(\bigoplus_{i\in\Gamma}X_i\bigr)_\rho$, and $\iota_i\colon X_i\to X$ the lattice homomorphisms of
{prf:ref}`prop-absolute-sum-rules`(3), which are isometric. For a family $(r_i)_{i\in\Gamma}$ of real numbers and a finite set
$A\subseteq\Gamma$ we write $\rho^*((r_i)_{i\in A})$ for the value of $\rho^*$ at the vector with coordinates $r_i$ for $i\in A$ and $0$ for
$i\in\Gamma\setminus A$.

1. The map $f\mapsto(f\circ\iota_i)_{i\in\Gamma}$ is a lattice isomorphism of $X^*$ onto the ideal of all $g\in\prod_{i\in\Gamma}X_i^*$ for
   which

   $$
    \sup\bigl\{\rho^*\bigl((\|g_i\|)_{i\in A}\bigr):A\subseteq\Gamma\text{ finite}\bigr\}<\infty,
   $$ (eq-absolute-sum-dual-norm)

   and if $f$ is mapped to $g$, then the supremum is $\|f\|$, and $f(x)=\sum_{i\in\Gamma}g_i(x_i)$ for all $x\in X$, where the sum converges
   absolutely.
1. If $\Gamma$ is finite, then $X^*$ is in this way isometrically lattice isomorphic to $\bigl(\bigoplus_{i\in\Gamma}X_i^*\bigr)_{\rho^*}$,
   and $\|f\|=\rho^*((\|f\circ\iota_i\|)_{i\in\Gamma})$ for $f\in X^*$.
1. Let $E$ be a Banach lattice, let $V_i\colon X_i\to E$ be a positive linear map for every $i\in\Gamma$, and let $C\in[0,\infty]$ be the
   supremum of the numbers $\rho^*\bigl((\|g\circ V_i\|)_{i\in A}\bigr)$ over all finite sets $A\subseteq\Gamma$ and all $g\in E^*$ with
   $g\geq0$ and $\|g\|\leq1$; the maps $V_i$ are bounded by {prf:ref}`prop-positive-operators`. There is a bounded linear map $V\colon X\to
   E$ with $V\iota_i=V_i$ for all $i\in\Gamma$ if and only if $C<\infty$. In this case $V$ is unique and positive, and $\|V\|=C$.
1. If, in (3), $C<\infty$, all $V_i$ are lattice homomorphisms, and $V_iu\perp V_jv$ for all $i\neq j$, $u\in X_i$, and $v\in X_j$, then $V$
   is a lattice homomorphism.
:::

:::{prf:proof}
Let $X_{00}$ be the ideal of the families of finite support in $X$. It is dense by {prf:ref}`prop-absolute-sum-rules`(1).

(1) Let $A\subseteq\Gamma$ be finite, and let $h_i\in X_i^*$ for $i\in A$. For $x\in X$ we get from {prf:ref}`prop-absolute-norm-rules`(4)

$$
 \sum_{i\in A}|h_i(x_i)|\leq\sum_{i\in A}\|h_i\|\|x_i\|\leq\rho^*\bigl((\|h_i\|)_{i\in A}\bigr)\rho_A(x)
 \leq\rho^*\bigl((\|h_i\|)_{i\in A}\bigr)\|x\| .
$$ (eq-absolute-sum-hoelder)

Moreover

$$
 \rho^*\bigl((\|h_i\|)_{i\in A}\bigr)=\sup\Bigl\{\sum_{i\in A}h_i(x_i):x\in X_A,\ \|x\|\leq1\Bigr\},
$$ (eq-absolute-sum-finite-dual)

where $X_A$ is the set of the $x\in X$ with $x_i=0$ for $i\in\Gamma\setminus A$. Here $\geq$ holds by {eq}`eq-absolute-sum-hoelder`. For the
other inequality choose $t\geq0$ in $c_{00}(\Gamma)$ with $\operatorname{supp}t\subseteq A$, $\rho(t)\leq1$, and $\sum_{i\in
A}t_i\|h_i\|=\rho^*((\|h_i\|)_{i\in A})$ by {prf:ref}`prop-absolute-norm-rules`(4). For $0<\theta<1$ and $i\in A$ choose $u_i\in X_i$ with
$\|u_i\|\leq1$ and $h_i(u_i)\geq\theta\|h_i\|$. The family $x$ with $x_i=t_iu_i$ for $i\in A$ and $x_i=0$ for the other $i$ has norm at most
$\rho(t)\leq1$, and $\sum_{i\in A}h_i(x_i)\geq\theta\rho^*((\|h_i\|)_{i\in A})$. Now let $\theta$ tend to $1$.

Let $f\in X^*$ and $g_i=f\circ\iota_i$. For $x\in X_{00}$ we have $f(x)=\sum_ig_i(x_i)$, so {eq}`eq-absolute-sum-finite-dual` shows that
$\rho^*((\|g_i\|)_{i\in A})\leq\|f\|$ for every finite $A$. So $g=(g_i)$ satisfies {eq}`eq-absolute-sum-dual-norm`. Conversely, let
$g\in\prod_iX_i^*$ satisfy {eq}`eq-absolute-sum-dual-norm`, and let $M$ be the supremum. By {eq}`eq-absolute-sum-hoelder`, $\sum_{i\in
A}|g_i(x_i)|\leq M\|x\|$ for every finite $A$ and $x\in X$. So $f(x)=\sum_ig_i(x_i)$ converges absolutely and defines a functional $f\in
X^*$ with $\|f\|\leq M$ and $f\circ\iota_i=g_i$. Together with the first part, $\|f\|=M$. Since $X_{00}$ is dense, $f$ is the only element
of $X^*$ that is mapped to $g$. The set of these $g$ is an ideal of $\prod_iX_i^*$, because $\rho^*$ is a norm that is monotone by
{prf:ref}`prop-absolute-norm-rules`(1). If $f\geq0$, then all $g_i\geq0$, and if all $g_i\geq0$, then $f\geq0$ by the formula for $f(x)$. So
the linear bijection $f\mapsto g$ and its inverse are positive, and it is a lattice isomorphism by {prf:ref}`prop-lattice-homomorphisms`.

(2) This is (1), since the supremum in {eq}`eq-absolute-sum-dual-norm` is attained at $A=\Gamma$.

(3) For $x\in X_{00}$ let $V_{00}x=\sum_iV_ix_i$. This is the only linear map on $X_{00}$ with $V_{00}\iota_i=V_i$ for all $i$, and it is
positive. For $x\in X_{00}$ we have $\pm V_{00}x\leq V_{00}|x|$ and $|V_{00}x|\leq V_{00}|x|$, so $\|V_{00}x\|\leq\|V_{00}|x|\,\|$. Together
with {prf:ref}`thm-dual-banach-lattice`(4) this gives

$$
 \sup_{x\in X_{00},\ \|x\|\leq1}\|V_{00}x\|=\sup_{x\in X_{00},\ x\geq0,\ \|x\|\leq1}\ \sup_{g\in E^*,\ g\geq0,\ \|g\|\leq1}g(V_{00}x) .
$$

We interchange the two suprema and write the supremum over $x$ as a supremum over the finite sets $A\subseteq\Gamma$ and the $x\geq0$ in
$X_A$. For fixed $g$ and $A$,

$$
 \sup_{x\in X_A,\ x\geq0,\ \|x\|\leq1}\ \sum_{i\in A}(g\circ V_i)(x_i)=\rho^*\bigl((\|g\circ V_i\|)_{i\in A}\bigr)
$$

by {eq}`eq-absolute-sum-finite-dual`, because $\sum_{i\in A}(g\circ V_i)(x_i)$ does not decrease if $x$ is replaced by $|x|$. So the
supremum of $\|V_{00}x\|$ over the unit ball of $X_{00}$ is $C$. If $V$ exists, it extends $V_{00}$, and $C\leq\|V\|<\infty$. If $C<\infty$,
then $V_{00}$ has a unique bounded linear extension $V\colon X\to E$, because $X_{00}$ is dense and $E$ is complete, and $\|V\|=C$. For
$x\in X_+$ and $\varepsilon>0$ there is a finite set $A$ with $\|x-P_Ax\|\leq\varepsilon$, as was shown in the proof of
{prf:ref}`prop-absolute-sum-rules`(1). Since $P_Ax\in X_{00}$ is positive and $E_+$ is closed ({prf:ref}`prop-lattice-norm`(2)), $Vx\geq0$.

(4) Let $x\in X_{00}$. The elements $V_ix_i$ are pairwise disjoint, so $|Vx|=\sum_i|V_ix_i|=\sum_iV_i|x_i|=V|x|$ by
{prf:ref}`prop-vector-lattice-rules`(4) and (5) and induction. Since the modulus is continuous ({prf:ref}`prop-lattice-norm`(1)),
$|Vx|=V|x|$ for all $x\in X$, and $V$ is a lattice homomorphism by {prf:ref}`prop-lattice-homomorphisms`.
:::

For $\rho=\|\cdot\|_1$ part (1) says that the dual of the $\ell^1$-sum is the $\ell^\infty$-sum of the dual spaces. For infinite $\Gamma$
the space of the families with {eq}`eq-absolute-sum-dual-norm` can therefore be larger than the absolute sum
$\bigl(\bigoplus_iX_i^*\bigr)_{\rho^*}$, which is here the $c_0$-sum.

(sec-additive-coordinates)=
## Additive coordinates

:::{prf:definition} $\ell^1$-additive coordinate
:label: def-additive-coordinate

Let $\rho$ be a normalised absolute norm on $c_{00}(\Gamma)$, where $\Gamma$ is a set. An element $j\in\Gamma$ is an *$\ell^1$-additive
coordinate* of $\rho$ if $\rho(s+ue_j)=\rho(s)+u$ for all $s\in c_{00}(\Gamma)$ with $s\geq0$ and $s_j=0$ and all real $u\geq0$.
:::

For example, all coordinates of $\|\cdot\|_1$ are $\ell^1$-additive. For the norm $|t_1|+\max\{|t_2|,|t_3|\}$ on $\mathbb{R}^3$ the first
coordinate is $\ell^1$-additive, and the other two are not.

:::{prf:proposition} Splitting off additive coordinates
:label: prop-additive-coordinates

Let $\rho$ be a normalised absolute norm on $c_{00}(\Gamma)$, where $\Gamma$ is a set.

1. An element $j\in\Gamma$ is an $\ell^1$-additive coordinate of $\rho$ if and only if

   $$
    \rho^*(z)=\max\{\rho^*(z|_{\Gamma\setminus\{j\}}),|z_j|\}\qquad(z\in c_{00}(\Gamma)).
   $$
1. Let $D\subseteq\Gamma$ be a set of $\ell^1$-additive coordinates of $\rho$. Then

   $$
    \rho(t)=\rho(t|_{\Gamma\setminus D})+\sum_{i\in D}|t_i|\qquad(t\in c_{00}(\Gamma)).
   $$

   If $(X_i)_{i\in\Gamma}$ is a family of Banach lattices, then $x\mapsto((x_i)_{i\in\Gamma\setminus D},(x_i)_{i\in D})$ is an isometric
   lattice isomorphism

   $$
    \Bigl(\bigoplus_{i\in\Gamma}X_i\Bigr)_\rho\longrightarrow
    \Bigl(\bigoplus_{i\in\Gamma\setminus D}X_i\Bigr)_{\rho_{\Gamma\setminus D}}\oplus_1\Bigl(\bigoplus_{i\in D}X_i\Bigr)_{\ell^1}.
   $$
:::

:::{prf:proof}
(1) Let $j$ be $\ell^1$-additive, $z\in c_{00}(\Gamma)$, and $z'=z|_{\Gamma\setminus\{j\}}$. The inequality
$\rho^*(z)\geq\max\{\rho^*(z'),|z_j|\}$ holds by parts (1), (2), and (4) of {prf:ref}`prop-absolute-norm-rules`. Let $M$ be this maximum,
let $t\in c_{00}(\Gamma)$, and let $s=|t|\big|_{\Gamma\setminus\{j\}}$ be the vector that agrees with $|t|$ outside $j$ and has $s_j=0$.
Then

$$
 \sum_iz_it_i\leq\sum_i|z'_i|s_i+|z_j||t_j|\leq\rho^*(z')\rho(s)+|z_j||t_j|\leq M(\rho(s)+|t_j|),
$$

and $\rho(s)+|t_j|=\rho(|t|)=\rho(t)$. This gives the other inequality.

Conversely, suppose that the formula holds. Let $s\in c_{00}(\Gamma)$ with $s\geq0$ and $s_j=0$, and let $u\geq0$. By parts (4) and (5) of
{prf:ref}`prop-absolute-norm-rules`, applied to $\rho^*$, there is $z\geq0$ in $c_{00}(\Gamma)$ with
$\operatorname{supp}z\subseteq\operatorname{supp}s$, $\rho^*(z)\leq1$, and $\sum_iz_is_i=\rho(s)$. Then $z_j=0$, so
$\rho^*(z+e_j)=\max\{\rho^*(z),1\}=1$, and $\rho(s+ue_j)\geq\sum_i(z+e_j)_i(s+ue_j)_i=\rho(s)+u$. The reverse inequality is the triangle
inequality.

(2) Let $t\in c_{00}(\Gamma)$. We apply the definition to $|t|$ and to the finitely many elements of $D\cap\operatorname{supp}t$, one after
the other, and get the formula. Let $x\in\prod_iX_i$. For every finite set $B\subseteq\Gamma$ the formula gives

$$
 \rho_B(x)=\rho_{B\setminus D}(x)+\sum_{i\in B\cap D}\|x_i\| .
$$

So $x$ belongs to the sum on the left-hand side if and only if its restrictions to $\Gamma\setminus D$ and to $D$ belong to the two sums on
the right-hand side. The suprema of the two terms over all finite $B\subseteq\Gamma$ can be taken separately, since both terms increase with
$B$. Hence the norm of $x$ is the sum of the norms of the two restrictions. The order on both sides is coordinatewise.
:::

(sec-positive-dual-constant)=
## The positive dual constant

If positive functionals of norm $1$ converge weak* to a functional $f$, then $\|f\|\leq1$, and the norm may drop. For example, the
coordinate functionals of $c_0$ converge weak* to $0$. The number in the following definition measures how much of the norm is left in the
worst case.

:::{prf:definition} Positive dual constant
:label: def-positive-dual-constant

Let $A\neq\{0\}$ be a Banach lattice, let $S^+_{A^*}=\{f\in A^*:f\geq0,\ \|f\|=1\}$, and let $K_A$ be the closure of $S^+_{A^*}$ in the
weak* topology of $A^*$. The *positive dual constant* of $A$ is the number

$$
 \gamma(A)=\min\{\|f\|:f\in K_A\}\in[0,1].
$$

This minimum exists. The set $S^+_{A^*}$ is not empty, because $A^*\neq\{0\}$. The set of all $f\in A^*$ with $f\geq0$ and $\|f\|\leq1$ is
defined by the inequalities $f(x)\geq0$ for $x\in A_+$ and $|f(x)|\leq1$ for $\|x\|\leq1$. So it is weak* closed, and it is weak* compact by
{prf:ref}`thm-banach-alaoglu`. Hence it contains $K_A$, and $K_A$ is weak* compact. Let $r_0$ be the infimum of the norm on $K_A$. For
$r>r_0$ the set $\{f\in K_A:\|f\|\leq r\}$ is not empty, and it is weak* closed, because $\|f\|\leq r$ means that $|f(x)|\leq r$ for all
$x\in A$ with $\|x\|\leq1$. These sets are nested. So they have a common element $f$, and $\|f\|=r_0$.
:::

The name *positive dual constant* is not an established term. It is used on this page and on the pages that cite this definition.

:::{prf:lemma} Finite test sets
:label: lem-positive-dual-tests

Let $A\neq\{0\}$ be a Banach lattice.

1. If $0\leq\beta<\gamma(A)$, then there is a finite nonempty set $F$ of elements $a\in A_+$ with $\|a\|\leq1$ such that

   $$
    \max_{a\in F}g(a)\geq\beta\|g\|\qquad(g\in A^*,\ g\geq0).
   $$ (eq-positive-dual-test)

   Conversely, if $\beta\geq0$ and there is such a set $F$, then $\beta\leq\gamma(A)$. For $\beta=0$ the set $F=\{0\}$ satisfies
   {eq}`eq-positive-dual-test`.
1. $\gamma(A)>0$ if and only if $A$ has an order unit. More precisely, if $u\in A_+$ and $C>0$ are such that $|x|\leq C\|x\|u$ for all $x\in
   A$, then $\gamma(A)\geq(C\|u\|)^{-1}$. If $\beta>0$ and $F$ is a set as in (1), then $\beta|x|\leq\|x\|\sum_{a\in F}a$ for all $x\in A$,
   and $\sum_{a\in F}a$ is an order unit.
1. The following are equivalent: $\gamma(A)=1$; the set $S^+_{A^*}$ is weak* closed; the function $f\mapsto\|f\|$ is weak* continuous on
   every norm bounded set of positive elements of $A^*$.
1. If $A$ is separable, then there is a sequence in $S^+_{A^*}$ that converges weak* to a functional $f\geq0$ with $\|f\|=\gamma(A)$. In
   particular, if $A$ is separable and has no order unit, then there is a sequence in $S^+_{A^*}$ that converges weak* to $0$.
:::

:::{prf:proof}
All elements of $K_A$ are positive with norm at most $1$, as was shown in {prf:ref}`def-positive-dual-constant`. For $f\geq0$ in $A^*$ the
norm $\|f\|$ is the supremum of $f(a)$ over all $a\in A_+$ with $\|a\|\leq1$ by {prf:ref}`thm-dual-banach-lattice`(2).

(1) Let $0\leq\beta<\gamma(A)$. For every $f\in K_A$ we have $\|f\|>\beta$, so there is $a_f\in A_+$ with $\|a_f\|\leq1$ and $f(a_f)>\beta$.
The weak* open sets $\{g\in A^*:g(a_f)>\beta\}$, $f\in K_A$, cover the compact set $K_A$. A finite number of them covers $K_A$, and the
corresponding elements $a_f$ form a finite set $F$, which is not empty since $K_A\neq\emptyset$. It satisfies $\max_{a\in F}g(a)>\beta$ for
$g\in S^+_{A^*}$, and {eq}`eq-positive-dual-test` follows by homogeneity. Conversely, let $F$ satisfy {eq}`eq-positive-dual-test`. The
function $g\mapsto\max_{a\in F}g(a)$ is weak* continuous and at least $\beta$ on $S^+_{A^*}$, so it is at least $\beta$ on $K_A$. If $f\in
K_A$ and $\|f\|=\gamma(A)$, then $\gamma(A)=\|f\|\geq\max_{a\in F}f(a)\geq\beta$. The last assertion is trivial.

(2) Let $|x|\leq C\|x\|u$ for all $x\in A$. Then $u\neq0$. For $g\in S^+_{A^*}$ and $a\in A_+$ with $\|a\|\leq1$ we have $g(a)\leq Cg(u)$,
so $1=\|g\|\leq Cg(u)$. The set of all $g\in A^*$ with $g(u)\geq C^{-1}$ is weak* closed, so it contains $K_A$. For $f\in K_A$ this gives
$\|f\|\geq f(u)/\|u\|\geq(C\|u\|)^{-1}$, and so $\gamma(A)\geq(C\|u\|)^{-1}$.

Let $\beta>0$, let $F$ be as in (1), and put $h=\sum_{a\in F}a\geq0$. For $x\in A$ and $g\in A^*$ with $g\geq0$ we have $g(h)\geq\max_{a\in
F}g(a)\geq\beta\|g\|$, hence $g(\|x\|h-\beta|x|)\geq\beta\|x\|\|g\|-\beta\|g\|\|x\|=0$. By {prf:ref}`thm-dual-banach-lattice`(4)
$\beta|x|\leq\|x\|h$. So $h$ is an order unit.

If $\gamma(A)>0$, we can take $\beta$ with $0<\beta<\gamma(A)$ and get an order unit from (1). If $u$ is an order unit of $A$, then the norm
$\|x\|_u=\min\{r\geq0:|x|\leq ru\}$ is equivalent to the norm of $A$ by {prf:ref}`prop-principal-ideals`(2). So there is $C>0$ with
$|x|\leq\|x\|_uu\leq C\|x\|u$ for all $x\in A$, and $\gamma(A)>0$.

(3) Let $\gamma(A)=1$, let $R>0$, and let $M$ be a set of positive elements of $A^*$ of norm at most $R$. For $0<\varepsilon<1$ let $F$ be
as in (1) for $\beta=1-\varepsilon$, and put $p(g)=\max_{a\in F}g(a)$. This function is weak* continuous, and $(1-\varepsilon)\|g\|\leq
p(g)\leq\|g\|$ for $g\geq0$. So $|p(g)-\|g\||\leq\varepsilon R$ for $g\in M$. Hence the norm is on $M$ a uniform limit of weak* continuous
functions, and it is weak* continuous on $M$. Next suppose that the norm is weak* continuous on norm bounded sets of positive elements. Then
it is weak* continuous on $K_A$, and since it is $1$ on $S^+_{A^*}$, it is $1$ on $K_A$. So $K_A=S^+_{A^*}$. Finally, if $S^+_{A^*}$ is
weak* closed, then $K_A=S^+_{A^*}$ and $\gamma(A)=1$.

(4) Let $f\in K_A$ with $\|f\|=\gamma(A)$. The closed unit ball of $A^*$ is weak* metrisable by {prf:ref}`thm-ball-metrizable`(1), so $f$ is
the weak* limit of a sequence in $S^+_{A^*}$. If $A$ has no order unit, then $\gamma(A)=0$ by (2), and $f=0$.
:::

:::{prf:proposition} Values of the positive dual constant
:label: prop-positive-dual-constant-sums

Let $A$ and $B$ be Banach lattices different from $\{0\}$, let $\Gamma$ be a nonempty set, $\rho$ a normalised absolute norm on
$c_{00}(\Gamma)$, $(A_i)_{i\in\Gamma}$ a family of Banach lattices different from $\{0\}$, and
$X=\bigl(\bigoplus_{i\in\Gamma}A_i\bigr)_\rho$.

1. If $A$ is finite-dimensional, then $\gamma(A)=1$.
1. If $A$ is an AM-space with unit, then $\gamma(A)=1$.
1. $\gamma(\mathrm{FBL}(\Gamma))$ is $1$ if $\Gamma$ is finite, and $0$ if $\Gamma$ is infinite.
1. If there are contractive lattice homomorphisms $J\colon A\to B$ and $R\colon B\to A$ with $RJ=\mathrm{id}_A$, then
   $\gamma(A)\geq\gamma(B)$.
1. If $\Gamma$ is finite, then $\gamma(X)=\min_{i\in\Gamma}\gamma(A_i)$. In particular $\gamma(X)=1$ if and only if $\gamma(A_i)=1$ for all
   $i\in\Gamma$.
1. If $\Gamma$ is infinite, then $\gamma(X)=0$, and $X$ has no order unit.
:::

:::{prf:proof}
(1) Let $x_1,\dots,x_m$ be a basis of $A$. Then $f\mapsto\max_k|f(x_k)|$ is a norm on $A^*$. It is weak* continuous, and it is equivalent to
the dual norm by {prf:ref}`thm-finite-dimensional-norms`. So the weak* topology of $A^*$ is the topology of the norm, and the norm is weak*
continuous. Hence $\gamma(A)=1$ by {prf:ref}`lem-positive-dual-tests`(3).

(2) Let $u$ be the unit. The closed unit ball of $A$ is $[-u,u]$, so $\|u\|\leq1$ and $|x|\leq\|x\|u$ for all $x\in A$. By
{prf:ref}`lem-positive-dual-tests`(2) with $C=1$ we get $\gamma(A)\geq\|u\|^{-1}\geq1$.

(3) Let $\Gamma$ be finite. For every positive $g\in\mathrm{FBL}(\Gamma)^*$ we have $\|g\|=\max_{i\in\Gamma}g(|d_i|)$ by
{prf:ref}`cor-free-positive-functionals`, and $\|d_i\|=1$. So the set $F=\{|d_i|:i\in\Gamma\}$ satisfies {eq}`eq-positive-dual-test` for
$\beta=1$, and $\gamma(\mathrm{FBL}(\Gamma))=1$ by {prf:ref}`lem-positive-dual-tests`(1). If $\Gamma$ is infinite, then
$\mathrm{FBL}(\Gamma)$ has no order unit by {prf:ref}`prop-free-infinite-order-unit`(1), and the assertion follows from
{prf:ref}`lem-positive-dual-tests`(2).

(4) For $g\in A^*$ we have $\|g\circ R\|\leq\|g\|=\|g\circ R\circ J\|\leq\|g\circ R\|$. So $g\mapsto g\circ R$ is an isometric linear map
$A^*\to B^*$. It maps positive functionals to positive functionals, and it is continuous for the weak* topologies. Hence it maps $S^+_{A^*}$
into $S^+_{B^*}$ and $K_A$ into $K_B$. If $f\in K_A$ and $\|f\|=\gamma(A)$, then $f\circ R\in K_B$, and $\gamma(B)\leq\|f\circ
R\|=\gamma(A)$.

(5) By {prf:ref}`prop-absolute-sum-rules`(3) the maps $\iota_i$ and $\pi_i$ are contractive, so $\gamma(X)\leq\gamma(A_i)$ for every $i$ by
(4). Let $\gamma_0=\min_i\gamma(A_i)$. If $\gamma_0=0$, then $\gamma(X)=0$. Suppose that $\gamma_0>0$, let $0<\beta<\gamma_0$, and let
$0<\varepsilon<1$. By {prf:ref}`lem-positive-dual-tests`(1) there is for every $i\in\Gamma$ a finite set $F_i$ of positive elements of norm
at most $1$ in $A_i$ that satisfies {eq}`eq-positive-dual-test` for $\beta$. The set $Q$ of all $t\geq0$ in $c_{00}(\Gamma)$ with
$\rho(t)\leq1$ is compact by {prf:ref}`thm-finite-dimensional-norms` and {prf:ref}`thm-heine-borel`. So there is a finite set $T\subseteq Q$
such that for every $t\in Q$ there is $t'\in T$ with $\rho(t-t')\leq\varepsilon$. Let $F$ be the finite set of the families
$(t_ia_i)_{i\in\Gamma}$ with $t\in T$ and $a_i\in F_i$ for all $i\in\Gamma$. These are positive elements of $X$, and their norms are
$\rho((t_i\|a_i\|)_i)\leq\rho(t)\leq1$.

Let $g\in X^*$ with $g\geq0$, and put $g_i=g\circ\iota_i$ and $m_i=\|g_i\|$. By {prf:ref}`prop-absolute-sum-duality`(2) $\|g\|=\rho^*(m)$,
and by {prf:ref}`prop-absolute-norm-rules`(4) there is $t\in Q$ with $\sum_it_im_i=\|g\|$. Choose $t'\in T$ with
$\rho(t-t')\leq\varepsilon$. Then $\sum_it'_im_i\geq\|g\|-\rho^*(m)\rho(t-t')\geq(1-\varepsilon)\|g\|$. For every $i$ there is $a_i\in F_i$
with $g_i(a_i)\geq\beta m_i$. The family $a=(t'_ia_i)_i$ belongs to $F$, and

$$
 g(a)=\sum_it'_ig_i(a_i)\geq\beta\sum_it'_im_i\geq\beta(1-\varepsilon)\|g\| .
$$

By {prf:ref}`lem-positive-dual-tests`(1) $\gamma(X)\geq\beta(1-\varepsilon)$. Letting $\varepsilon\to0$ and $\beta\to\gamma_0$ we get
$\gamma(X)\geq\gamma_0$.

(6) Let $i_1,i_2,\dots$ be distinct elements of $\Gamma$, let $f_k\in S^+_{A^*_{i_k}}$, and put $g_k=f_k\circ\pi_{i_k}\in X^*$. Then
$g_k\geq0$, and $\|g_k\|=\rho^*(e_{i_k})=1$ by {prf:ref}`prop-absolute-sum-duality`(1). Let $x\in X$ and $\varepsilon>0$. By
{prf:ref}`def-absolute-sum` there is a finite set $D\subseteq\Gamma$ with $\|x_i\|=\rho_{\{i\}}(x)\leq\varepsilon$ for $i\in\Gamma\setminus
D$. So $|g_k(x)|\leq\|x_{i_k}\|\leq\varepsilon$ for all but finitely many $k$. Hence $(g_k)$ converges weak* to $0$, and $\gamma(X)=0$. By
{prf:ref}`lem-positive-dual-tests`(2) $X$ has no order unit.
:::

For example, $\gamma(\ell^p)=0$ for $1\leq p<\infty$ and $\gamma(c_0)=0$ by (6), while $\gamma(\ell^\infty)=1$ by (2). A Banach lattice with
an order unit can have a value strictly between $0$ and $1$.

:::{prf:example} Clipped generators
:label: ex-clipped-free-lattice

Let $C\geq1$ be a real number, and let $d_1,d_2,\dots$ be the free generators of $\mathrm{FBL}(\mathbb{N})$. There is a unique lattice
homomorphism $P\colon\mathrm{FBL}(\mathbb{N})\to\mathrm{FBL}(\mathbb{N})$ with

$$
 Pd_1=d_1,\qquad Pd_n=\bigl(d_n\wedge C|d_1|\bigr)\vee\bigl(-C|d_1|\bigr)\quad(n\geq2).
$$

Let $B_C$ be its range.

1. $P$ is contractive and $P^2=P$. So $B_C$ is a closed vector sublattice of $\mathrm{FBL}(\mathbb{N})$ and the image of a contractive
   lattice homomorphism that is the identity on $B_C$. It is separable and $1^+$-projective.
1. $|f|\leq C\|f\||d_1|$ for all $f\in B_C$. So $|d_1|$ is an order unit of $B_C$, and it has norm $1$.
1. $\gamma(B_C)=1/C$.
:::

:::{prf:proof}
The elements of $\mathrm{FBL}(\mathbb{N})$ are functions on $\Delta=[-1,1]^{\mathbb{N}}$ with the pointwise order and the pointwise lattice
operations, and $d_n(t)=t_n$ ({prf:ref}`prop-free-lattice-set`).

(1) For real numbers $a$ and $c\geq0$ we have $|(a\wedge c)\vee(-c)|=|a|\wedge c$. So the prescribed elements $Pd_n$ satisfy
$|Pd_n|\leq|d_n|$ and $\|Pd_n\|\leq1$ for all $n\in\mathbb{N}$. By {prf:ref}`prop-free-lattice-set`(4) $P$ exists, is unique, and is
contractive. For $t\in\Delta$ let $\tau(t)\in\Delta$ be the point with

$$
 \tau(t)_1=t_1,\qquad\tau(t)_n=\bigl(t_n\wedge C|t_1|\bigr)\vee\bigl(-C|t_1|\bigr)\quad(n\geq2).
$$

The maps $f\mapsto(Pf)(t)$ and $f\mapsto f(\tau(t))$ are lattice homomorphisms of $\mathrm{FBL}(\mathbb{N})$ into $\mathbb{R}$ that agree on
the generators, so they are equal by the same statement. Hence $Pf=f\circ\tau$ for all $f\in\mathrm{FBL}(\mathbb{N})$. Since
$|\tau(t)_n|\leq C|t_1|$ for $n\geq2$, we have $\tau\circ\tau=\tau$ and $P^2=P$. So $B_C$ is the kernel of $\mathrm{id}-P$, a closed
subspace, and it is a vector sublattice as the range of a lattice homomorphism ({prf:ref}`prop-lattice-homomorphisms`). The Banach lattice
$\mathrm{FBL}(\mathbb{N})$ is separable by {prf:ref}`prop-free-lattice-truncations`(5), and so is its continuous image $B_C$. By
{prf:ref}`prop-free-projective`(1) $\mathrm{FBL}(\mathbb{N})$ is $1^+$-projective, and so is $B_C$ by {prf:ref}`lem-projective-retract`,
applied to the inclusion of $B_C$ and to $P$.

(2) Let $f\in B_C$ and $t\in\Delta$. Then $f=f\circ\tau$. We have $|\tau(t)_n|\leq C|t_1|$ for $n\geq2$, and this holds for $n=1$ too,
because $C\geq1$. So $|f(t)|=|f(\tau(t))|\leq\|f\|\sup_n|\tau(t)_n|\leq C\|f\||t_1|$ by {prf:ref}`prop-free-lattice-set`(3). Moreover
$d_1=Pd_1\in B_C$ and $\|\,|d_1|\,\|=\|d_1\|=1$.

(3) By part (2) and {prf:ref}`lem-positive-dual-tests`(2) we have $\gamma(B_C)\geq1/C$. For $k\geq2$ let $t^{(k)}\in\Delta$ be the point
with first coordinate $1/C$, $k$-th coordinate $1$, and all other coordinates $0$. The evaluation $\varphi_k\colon B_C\to\mathbb{R}$,
$\varphi_k(f)=f(t^{(k)})$, is a positive linear functional. By {prf:ref}`prop-free-lattice-set`(3) its norm is at most
$\sup_n|t^{(k)}_n|=1$. We have $(Pd_k)(t^{(k)})=(1\wedge1)\vee(-1)=1$ and $\|Pd_k\|\leq1$, so $\|\varphi_k\|=1$. The points $t^{(k)}$
converge in $\Delta$ to $t^{(\infty)}=(1/C,0,0,\dots)$, and the elements of $B_C$ are continuous functions. So $(\varphi_k)$ converges weak*
to the functional $\varphi$ with $\varphi(f)=f(t^{(\infty)})$, and $|\varphi(f)|\leq\|f\|/C$ by the same statement. Hence
$\gamma(B_C)\leq\|\varphi\|\leq1/C$.
:::

So every number in $(0,1]$ is the positive dual constant of a separable $1^+$-projective Banach lattice with an order unit, and $0$ is that
of $\mathrm{FBL}(\mathbb{N})$.

(sec-positive-norm-attaining)=
## Positive functionals that attain their norm

:::{prf:corollary} Bishop–Phelps theorem for positive functionals
:label: cor-positive-bishop-phelps

Let $E\neq\{0\}$ be a Banach lattice and $\varepsilon>0$.

1. For every $f\in E^*$ with $f\geq0$ and $\|f\|=1$ there are $g\in E^*$ and $x\in E$ with

   $$
    g\geq0,\qquad x\geq0,\qquad\|g\|=\|x\|=g(x)=1,\qquad\text{and}\qquad\|f-g\|\leq\varepsilon .
   $$
1. For all $a_1,\dots,a_n\in E_+$ there are $g\in E^*$ and $x\in E$ with $g\geq0$, $x\geq0$, $\|g\|=\|x\|=g(x)=1$, and
   $g(a_l)\leq\gamma(E)\|a_l\|+\varepsilon$ for $l=1,\dots,n$.
:::

:::{prf:proof}
(1) We may assume that $\varepsilon<1$. By {prf:ref}`thm-bishop-phelps` there are $h\in E^*$ and $y\in E$ with $\|y\|=1$, $h(y)=\|h\|$, and
$\|f-h\|\leq\varepsilon/2$. Then $\|h\|\geq1-\varepsilon/2>0$. Since $f=|f|$, {prf:ref}`prop-vector-lattice-rules`(2) gives
$|f-|h||\leq|f-h|$, and so $\|f-|h|\,\|\leq\varepsilon/2$. Put $x=|y|$ and $g=\|h\|^{-1}|h|$. Then $\|x\|=1$ and $\|g\|=1$, because
$\||h|\|=\|h\|$. By the formula for the modulus in {prf:ref}`thm-dual-banach-lattice`, $|h|(|y|)\geq|h(y)|=\|h\|$, so $g(x)\geq1$, and
$g(x)=1$. Finally

$$
 \|f-g\|\leq\|f-|h|\,\|+\bigl|1-\|h\|^{-1}\bigr|\,\|h\|=\|f-|h|\,\|+\bigl|\|h\|-1\bigr|\leq\frac\varepsilon2+\frac\varepsilon2 .
$$

(2) By {prf:ref}`def-positive-dual-constant` there is $f_0$ in the weak* closure of the set of the positive functionals of norm $1$ with
$\|f_0\|=\gamma(E)$. So there is a positive functional $f$ of norm $1$ with $f(a_l)\leq
f_0(a_l)+\varepsilon/2\leq\gamma(E)\|a_l\|+\varepsilon/2$ for $l=1,\dots,n$. Choose $\delta>0$ with $\delta\|a_l\|\leq\varepsilon/2$ for all
$l$. By (1) there are $g$ and $x$ as required with $\|f-g\|\leq\delta$, and $g(a_l)\leq
f(a_l)+\delta\|a_l\|\leq\gamma(E)\|a_l\|+\varepsilon$.
:::

(sec-decomposition-norms)=
## Decomposition norms

:::{prf:definition} Locally finite cover, decomposition norm
:label: def-cover-decomposition-norm

Let $\Gamma$ be a set. A *locally finite cover* of $\Gamma$ is a set $\mathcal{G}$ of nonempty finite subsets of $\Gamma$ with union
$\Gamma$ such that every element of $\Gamma$ belongs to only finitely many members of $\mathcal{G}$. Let $\rho$ be a normalised absolute
norm on $c_{00}(\Gamma)$. The *decomposition norm* of $\rho$ for $\mathcal{G}$ is

$$
 H_{\mathcal{G}}(s)=\inf\sum_{B\in\mathcal{G}}\rho(y_B)\qquad(s\in c_{00}(\Gamma)),
$$

where the infimum is taken over all families $(y_B)_{B\in\mathcal{G}}$ in $c_{00}(\Gamma)$ with $y_B\geq0$ and
$\operatorname{supp}y_B\subseteq B$ for all $B\in\mathcal{G}$ and $\sum_{B\in\mathcal{G}}y_B=|s|$. In such a family we have $0\leq
y_B\leq|s|$, so $y_B=0$ unless $B$ meets the finite set $\operatorname{supp}s$, and this happens for only finitely many $B$. If
$\Gamma=\emptyset$, then $\mathcal{G}=\emptyset$ and $H_{\mathcal{G}}=0$.
:::

:::{prf:proposition} Decomposition norms
:label: prop-cover-decomposition-norm

Let $\Gamma$ be a set, $\rho$ a normalised absolute norm on $c_{00}(\Gamma)$, and $\mathcal{G}$ a locally finite cover of $\Gamma$.

1. The infimum that defines $H_{\mathcal{G}}(s)$ is attained for every $s\in c_{00}(\Gamma)$. The function $H_{\mathcal{G}}$ is a normalised
   absolute norm on $c_{00}(\Gamma)$ with $\rho\leq H_{\mathcal{G}}\leq\|\cdot\|_1$, and $H_{\mathcal{G}}(s)=\rho(s)$ if
   $\operatorname{supp}s\subseteq B$ for some $B\in\mathcal{G}$.
1. For all $z,s\in c_{00}(\Gamma)$

   $$
    (H_{\mathcal{G}})^*(z)=\max_{B\in\mathcal{G}}\rho^*(z|_B)\qquad\text{and}\qquad
    H_{\mathcal{G}}(s)=\max_m\sum_{i\in\Gamma}m_i|s_i| ,
   $$

   where the last maximum is taken over all $m\in c_{00}(\Gamma)$ with $m\geq0$, $\operatorname{supp}m\subseteq\operatorname{supp}s$, and
   $\rho^*(m|_B)\leq1$ for all $B\in\mathcal{G}$.
1. Let $C>0$. Then $H_{\mathcal{G}}\leq C\rho$ if and only if $\rho^*(z)\leq C\max_{B\in\mathcal{G}}\rho^*(z|_B)$ for all $z\in
   c_{00}(\Gamma)$.
1. Let $\mathcal{G}'$ be a locally finite cover of $\Gamma$ such that every member of $\mathcal{G}$ is contained in a member of
   $\mathcal{G}'$. Then $H_{\mathcal{G}'}\leq H_{\mathcal{G}}$.
1. The decomposition norm of $H_{\mathcal{G}}$ for the same cover $\mathcal{G}$ is $H_{\mathcal{G}}$.
:::

:::{prf:proof}
(1) Let $s\in c_{00}(\Gamma)$ and $A=\operatorname{supp}s$, and let $\mathcal{G}_A$ be the finite set of the members of $\mathcal{G}$ that
meet $A$. The families that are admitted in the infimum are given by elements $y_B\geq0$ of $c_{00}(A\cap B)$ for $B\in\mathcal{G}_A$ with
$\sum_By_B=|s|$. There is such a family, since every $i\in A$ belongs to some $B(i)\in\mathcal{G}_A$, and one can take $y_B$ to be the sum
of the vectors $|s_i|e_i$ with $B(i)=B$. These families form a closed bounded set in a finite-dimensional space, which is compact by
{prf:ref}`thm-finite-dimensional-norms` and {prf:ref}`thm-heine-borel`, and $\sum_B\rho(y_B)$ depends continuously on the family. So the
infimum is attained.

For every such family $\rho(s)=\rho(|s|)\leq\sum_B\rho(y_B)\leq\sum_B\sum_i(y_B)_i=\|s\|_1$ by {prf:ref}`prop-absolute-norm-rules`(2), so
$\rho\leq H_{\mathcal{G}}\leq\|\cdot\|_1$. In particular $H_{\mathcal{G}}(s)=0$ only for $s=0$, and $H_{\mathcal{G}}(e_i)=1$ for
$i\in\Gamma$. It is clear that $H_{\mathcal{G}}(as)=|a|H_{\mathcal{G}}(s)$ for $a\in\mathbb{R}$ and that $H_{\mathcal{G}}(s)$ depends only
on $|s|$. For the triangle inequality let $s,s'\in c_{00}(\Gamma)$, and let $(y_B)$ and $(y'_B)$ be families for $s$ and $s'$ for which the
infimum is attained. For $i\in\Gamma$ let $\theta_i=|s_i+s'_i|/(|s_i|+|s'_i|)\in[0,1]$ if the denominator is not $0$, and $\theta_i=0$
otherwise. Let $y''_B$ be the vector with coordinates $\theta_i(y_B+y'_B)_i$. Then $y''_B\geq0$, $\operatorname{supp}y''_B\subseteq B$,
$\sum_By''_B=|s+s'|$, and $\rho(y''_B)\leq\rho(y_B)+\rho(y'_B)$ by {prf:ref}`prop-absolute-norm-rules`(1). So $H_{\mathcal{G}}(s+s')\leq
H_{\mathcal{G}}(s)+H_{\mathcal{G}}(s')$. If $\operatorname{supp}s\subseteq B$, then we can take $y_B=|s|$ and all other vectors $0$, and get
$H_{\mathcal{G}}(s)\leq\rho(s)$.

(2) Let $z\in c_{00}(\Gamma)$. Only finitely many $B\in\mathcal{G}$ meet $\operatorname{supp}z$, so $M=\max_{B\in\mathcal{G}}\rho^*(z|_B)$
exists. Let $s\in c_{00}(\Gamma)$, and let $(y_B)$ be a family for $s$ for which the infimum is attained. By
{prf:ref}`prop-absolute-norm-rules`(4)

$$
 \sum_iz_is_i\leq\sum_i|z_i||s_i|=\sum_{B\in\mathcal{G}}\sum_{i\in B}|z_i|(y_B)_i\leq\sum_{B\in\mathcal{G}}\rho^*(z|_B)\rho(y_B)\leq MH_{\mathcal{G}}(s).
$$

So $(H_{\mathcal{G}})^*(z)\leq M$. Conversely, let $B\in\mathcal{G}$. By {prf:ref}`prop-absolute-norm-rules`(4) there is $t\in
c_{00}(\Gamma)$ with $\operatorname{supp}t\subseteq B$, $\rho(t)\leq1$, and $\sum_iz_it_i=\rho^*(z|_B)$. Since
$H_{\mathcal{G}}(t)=\rho(t)\leq1$ by (1), $\rho^*(z|_B)\leq(H_{\mathcal{G}})^*(z)$. This proves the first formula. Since
$H_{\mathcal{G}}(s)$ is the value of the dual norm of $(H_{\mathcal{G}})^*$ at $|s|$ by {prf:ref}`prop-absolute-norm-rules`(5), the second
formula follows from part (4) of the same proposition, applied to $(H_{\mathcal{G}})^*$ and $|s|$.

(3) By {prf:ref}`prop-absolute-norm-rules`(5) $H_{\mathcal{G}}\leq C\rho$ is equivalent to $\rho^*\leq C(H_{\mathcal{G}})^*$, and the
assertion follows from (2).

(4) For $B\in\mathcal{G}$ let $B'\in\mathcal{G}'$ be a set that contains $B$. For $z\in c_{00}(\Gamma)$ we have
$\rho^*(z|_B)\leq\rho^*(z|_{B'})$ by {prf:ref}`prop-absolute-norm-rules`(1). So $(H_{\mathcal{G}})^*\leq(H_{\mathcal{G}'})^*$ by (2), and
$H_{\mathcal{G}'}\leq H_{\mathcal{G}}$ by {prf:ref}`prop-absolute-norm-rules`(5).

(5) In the definition of the decomposition norm the norm $\rho$ is applied only to vectors with support in a member of $\mathcal{G}$, and
there it agrees with $H_{\mathcal{G}}$ by (1).
:::

If $\mathcal{G}$ consists of the sets $\{i\}$ with $i\in\Gamma$, then $H_{\mathcal{G}}=\|\cdot\|_1$. If $\Gamma$ is finite and not empty and
$\mathcal{G}=\{\Gamma\}$, then $H_{\mathcal{G}}=\rho$. If the members of $\mathcal{G}$ are pairwise disjoint, then
$H_{\mathcal{G}}(s)=\sum_{B\in\mathcal{G}}\rho(s|_B)$. For $\rho=\|\cdot\|_\infty$ on $c_{00}(\mathbb{N})$ and the cover of $\mathbb{N}$ by
the pairs $\{n,n+1\}$ we have $\rho^*=\|\cdot\|_1$, so $H_{\mathcal{G}}(s)$ is the maximum of $\sum_nm_n|s_n|$ over the $m\geq0$ in
$c_{00}(\mathbb{N})$ with $\operatorname{supp}m\subseteq\operatorname{supp}s$ and $m_n+m_{n+1}\leq1$ for all $n$. In this case
$H_{\mathcal{G}}(e_1+e_2)=1$ and $H_{\mathcal{G}}(e_1+e_2+e_3)=2$.

% history

Bauer, Stoer, and Witzgall studied norms on finite-dimensional complex coordinate spaces in a paper of 1961 that was motivated by certain
inclusion and exclusion theorems for matrices. They called a norm absolute if it depends only on the moduli of the coordinates, and
monotonic if it does not increase when the moduli are made smaller. They proved that the dual of an absolute norm is absolute (Theorem 1, p.
257 of {cite}`BauerStoerWitzgall1961`), that the absolute norms are the monotonic ones (Theorem 2, p. 258 of
{cite}`BauerStoerWitzgall1961`), and that they are the norms for which Hölder's inequality holds with the moduli of the coordinates (Theorem
6, p. 260 of {cite}`BauerStoerWitzgall1961`). They point out that some of their notions had been considered before in partially ordered
vector spaces and in vector lattices.

Sums of Banach spaces with respect to an absolute normalised norm on a space of families of real numbers occur in the study of rotundity and
smoothness. A paper of Hardtke of 2014 on such properties collects general facts: the given norm is monotone, it lies between the supremum
norm and the $\ell^1$-norm, and the dual space of the sum is the sum of the dual spaces with respect to the dual norm if the unit vectors
span a dense subspace (Section 3, pp. 25–26 of {cite}`Hardtke2014`). [](#sec-sums-normed-spaces) treats the $\ell^p$-sums.

The book of Schaefer of 1974 on Banach lattices contains a structure theorem for vector lattices of finite dimension. By one of its
corollaries, such a lattice is Archimedean if and only if it is isomorphic to some $\mathbb{R}^n$ with the coordinatewise order (Corollary 1
of Theorem II.3.9, p. 70 of {cite}`Schaefer1974`). {prf:ref}`prop-finite-dimensional-absolute-norm` is this result together with the norm.

The theorem of Bishop and Phelps of 1961 says that the functionals that attain their norm are dense in the dual of a Banach space
{cite:p}`BishopPhelps1961`. Acosta and Soleimani-Mourchehkhorti, in a paper of 2024, derived a quantitative form for positive functionals
and positive elements of a Banach lattice from the corresponding theorem for Banach spaces by passing to moduli (Proposition 2.3, p. 4 of
{cite}`AcostaSoleimaniMourchehkhorti2024`). The proof of {prf:ref}`cor-positive-bishop-phelps` uses the same step.

The other notions of this page come from a preprint of Lupini of 2026 on projectivity constants of absolute sums, which is on Zenodo and has
not been refereed. It contains, for separable $A$, the number $\gamma(A)$ (Definition 7.1 of {cite}`LupiniAbsoluteSums2026`) and
{prf:ref}`lem-positive-dual-tests` (Lemma 7.2 of {cite}`LupiniAbsoluteSums2026`); and it contains the Banach lattices $B_C$ (Example 7.8 of
{cite}`LupiniAbsoluteSums2026`), the $\ell^1$-additive coordinates, the norm formula for maps in {prf:ref}`prop-absolute-sum-duality` for
finite sums (proof of Theorem 7.4 of {cite}`LupiniAbsoluteSums2026`), and the decomposition norms with their dual description (Section 8 of
{cite}`LupiniAbsoluteSums2026`). For finite absolute sums it shows that the value $1$ of all $\gamma(A_i)$ gives $\gamma(X)=1$; the formula
with the minimum in {prf:ref}`prop-positive-dual-constant-sums` is proved here with the finite test sets of
{prf:ref}`lem-positive-dual-tests`, and the value $0$ for infinite sums is proved with coordinate functionals. A second preprint of Lupini
of 2026, also on Zenodo and not refereed, uses the decomposition norms for sums of copies of $\mathbb{R}$ (Section 3 of
{cite}`LupiniProjectiveStructure2026`). The formula for the norm of a positive functional on a free Banach lattice, on which the values for
$\mathrm{FBL}(\Gamma)$ rest, is due to de Pagter and Wickstead (Proposition 4.12 of {cite}`DePagterWickstead2015`), and so is the result
that $\mathrm{FBL}(\Gamma)$ has an order unit only for finite $\Gamma$ (Theorem 8.2 of {cite}`DePagterWickstead2015`).

% formalisation-note

The formalisation links on this page concern the finite case, permutation invariant norms, and single notions. The file
`Mathlib/Analysis/Normed/Order/Lattice.lean` of Mathlib (by Christopher Hoskin) defines norms on lattice ordered groups that are monotone in
the modulus, and `Mathlib/Analysis/Normed/Lp/lpSpace.lean` (by Heather Macbeth and Jireh Loreaux) has the $\ell^p$-sums of families of
normed groups. Tau Ceti (by the Tau Ceti contributors) has the first rules for absolute norms that are invariant under permutations, in the
files `TauCeti/Analysis/Convex/Majorization.lean` and `TauCeti/Analysis/OperatorIdeal/SymmetricGauge/Basic.lean`, and
`TauCeti/Analysis/Normed/Module/Dual/BishopPhelps.lean` contains the theorem of Bishop and Phelps, without an order. Absolute sums of Banach
lattices, the positive dual constant, and decomposition norms are in neither library.
