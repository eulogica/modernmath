(sec-projectivity-constants-finite-sums)=
# Projectivity constants of finite sums of Banach lattices

A finite sum of projective Banach lattices need not be projective, because the lifts of a map that is defined on the sum may need larger
norms than the lifts of its restrictions to the summands.

For example, let $X=\mathbb{R}\times\ell^1$ with the norm $|a|+\|x\|_1$ of a pair $(a,x)$, and let $\lambda>1$. Then every lattice
homomorphism $T$ of $X$ into a quotient $E/J$ of a Banach lattice $E$ by a closed ideal lifts to a lattice homomorphism $S\colon X\to E$
with $\|S\|\leq\lambda\|T\|$. With the norm $\max\{|a|,\|x\|_1\}$ this is true exactly for the numbers $\lambda>2$. The numbers $\lambda$
for which it is true are the admissible factors of $X$, and their infimum is the projectivity constant of $X$, which is $1$ for the first
norm and $2$ for the second. If $\ell^1$ is replaced by a finite-dimensional Banach lattice, the statement is true for all $\lambda>1$ with
both norms.

This page contains, as its main results, the exact set of the admissible factors of a finite sum of separable $1^+$-projective Banach
lattices for an arbitrary absolute norm ({prf:ref}`thm-finite-sums-constant`); the projectivity of all finite-dimensional Banach lattices
({prf:ref}`cor-finite-dimensional-projective`); a criterion for the semiprojectivity of finite sums
({prf:ref}`thm-finite-sums-semiprojective`); closed formulas for sums with the $\ell^p$-norm ({prf:ref}`cor-finite-lp-sums`); the case in
which at most one summand has an order unit ({prf:ref}`cor-sums-without-order-units`); finite sums of spaces $\ell^1(I)$ for arbitrary sets
$I$ ({prf:ref}`thm-finite-sums-ell-one`); and the corresponding statement for the quotients by the ideals of an increasing sequence
({prf:ref}`prop-stage-obstruction`).

It also contains the ordered constant, on which the main result rests ({prf:ref}`def-ordered-constant`), with its bounds and special values
({prf:ref}`prop-ordered-constant-bounds`); the construction of lifts from a finite sum ({prf:ref}`lem-ordered-lifting`); the construction of
lattice quotient maps onto a finite sum for which all sections have large norms ({prf:ref}`lem-layered-quotients`,
{prf:ref}`lem-ordered-quotient`, and {prf:ref}`lem-moving-layers`); the cases of one distinguished summand and of two summands
({prf:ref}`prop-one-discounted-summand` and {prf:ref}`cor-two-summands`); examples with the maximum norm
({prf:ref}`ex-thresholds-between-one-and-two` and {prf:ref}`ex-maximum-sum-values`); lattice seminorms on Banach lattices without order
units ({prf:ref}`lem-vanishing-seminorms`) and their use for sums of two Banach lattices with the maximum norm
({prf:ref}`prop-maximum-sum-seminorms`, {prf:ref}`cor-maximum-sums-separable`, and {prf:ref}`ex-character-norm-attained`); and the sums of
spaces $\ell^1(I)$ with the $\ell^p$-norm ({prf:ref}`cor-finite-sums-ell-one-p`).

**Conventions.** The conventions of [](#sec-absolute-sums-banach-lattices) are used. In particular vector spaces are real,
$\mathbb{N}=\{1,2,\dots\}$, $t|_A$ is the restriction of $t\in\mathbb{R}^m$ to a set $A$ of indices, continued by $0$, and a linear map is
contractive if its norm is at most $1$. For Banach lattices $A_1,\dots,A_m$, where $m\in\mathbb{N}$, and an absolute norm $\rho$ on
$\mathbb{R}^m$ ({prf:ref}`def-absolute-norm`) the absolute sum $\bigl(\bigoplus_{i=1}^mA_i\bigr)_\rho$ is the product $A_1\times\dots\times
A_m$ with the coordinatewise order and the norm $\|x\|=\rho(\|x_1\|,\dots,\|x_m\|)$ ({prf:ref}`prop-absolute-sum-rules`(1)). By
{prf:ref}`prop-absolute-sum-rules`(6) it is no restriction to assume that $\rho$ is normalised. The norm dual to $\rho$ is $\rho^*$, and
$\gamma(A)$ is the positive dual constant of a Banach lattice $A\neq\{0\}$ ({prf:ref}`def-positive-dual-constant`). Lattice quotient maps,
lifts, and admissible factors are those of {prf:ref}`def-lattice-quotient-map` and {prf:ref}`def-projective-banach-lattice`. A *section* of
a lattice quotient map $q\colon E\to F$ is a linear map $S\colon F\to E$ with $qS=\mathrm{id}_F$; a section that is a lattice homomorphism
is a lift of $\mathrm{id}_F$.

(sec-ordered-constant)=
## The ordered constant

:::{prf:definition} Ordered and simultaneous constants
:label: def-ordered-constant

Let $m\in\mathbb{N}$, let $\rho$ be a normalised absolute norm on $\mathbb{R}^m$, and let $\gamma=(\gamma_1,\dots,\gamma_m)\in[0,1]^m$. For
a permutation $\pi$ of $\{1,\dots,m\}$ let $K_\pi(\rho,\gamma)$ be the set of all $z\in\mathbb{R}^m$ with $z\geq0$ and

$$
 \rho^*\Bigl(z_{\pi(k)}e_{\pi(k)}+\sum_{l=k+1}^m\gamma_{\pi(l)}z_{\pi(l)}e_{\pi(l)}\Bigr)\leq1\qquad(1\leq k\leq m).
$$ (eq-ordered-constraints)

The *ordered constant* and the *simultaneous constant* of $\rho$ and $\gamma$ are the numbers

$$
\begin{aligned}
 D_{\mathrm{ord}}(\rho,\gamma)&=\max_\pi\max\{\rho^*(z):z\in K_\pi(\rho,\gamma)\},\\
 D_{\mathrm{sim}}(\rho,\gamma)&=\max\bigl\{\rho^*(z):z\in[0,1]^m,\ \rho^*(\gamma_1z_1,\dots,\gamma_mz_m)\leq1\bigr\},
\end{aligned}
$$

where $\pi$ runs through the permutations of $\{1,\dots,m\}$.

These maxima exist. By {prf:ref}`prop-absolute-norm-rules`(1) and (4) the $k$-th condition in {eq}`eq-ordered-constraints` implies that
$z_{\pi(k)}=\rho^*(z_{\pi(k)}e_{\pi(k)})\leq1$. So $K_\pi(\rho,\gamma)$ is a subset of $[0,1]^m$. It contains $0$. Since $\rho^*$ is
continuous for the usual topology of $\mathbb{R}^m$ ({prf:ref}`thm-finite-dimensional-norms`), this set and the set in the definition of
$D_{\mathrm{sim}}(\rho,\gamma)$ are closed, and they are compact by {prf:ref}`thm-heine-borel`.

These names are not established terms. They are used on this page and on the pages that cite this definition.
:::

The conditions say that each coordinate, in the order $\pi$, is counted fully together with the later ones, which are reduced by the factors
$\gamma_i$. In the use of the ordered constant below $\gamma_i=\gamma(A_i)$, and $z_i$ is the norm of the composition of a positive
functional with a lift that is defined on the $i$-th summand.

:::{prf:proposition} Bounds and special values
:label: prop-ordered-constant-bounds

Let $m$, $\rho$, and $\gamma$ be as in {prf:ref}`def-ordered-constant`, and let $F=\{i:\gamma_i=1\}$.

1. $1\leq D_{\mathrm{ord}}(\rho,\gamma)\leq D_{\mathrm{sim}}(\rho,\gamma)\leq\rho^*(1,\dots,1)\leq m$.
1. $D_{\mathrm{ord}}(\rho,\theta\gamma)\leq\theta^{-1}D_{\mathrm{ord}}(\rho,\gamma)$ for $0<\theta\leq1$.
1. If $0<\gamma_i<1$ for at most one $i$, then $D_{\mathrm{ord}}(\rho,\gamma)=D_{\mathrm{sim}}(\rho,\gamma)$.
1. If $\gamma_i\in\{0,1\}$ for all $i$, then

   $$
    D_{\mathrm{ord}}(\rho,\gamma)=\max\Bigl\{\rho(t|_F)+\sum_{i\notin F}t_i:t\in[0,\infty)^m,\ \rho(t)\leq1\Bigr\}.
   $$

   If $\gamma_i=0$ for all $i$ with at most one exception, then

   $$
    D_{\mathrm{ord}}(\rho,\gamma)=\rho^*(1,\dots,1)=\max\Bigl\{\sum_{i=1}^mt_i:t\in[0,\infty)^m,\ \rho(t)\leq1\Bigr\}.
   $$
1. $D_{\mathrm{ord}}(\rho,\gamma)=1$ if and only if every $i$ with $\gamma_i<1$ is an $\ell^1$-additive coordinate of $\rho$.
:::

:::{prf:proof}
We write $D_{\mathrm{ord}}$ and $D_{\mathrm{sim}}$ for the two constants. The dual norm $\rho^*$ is a normalised absolute norm
({prf:ref}`prop-absolute-norm-rules`(4)), so it is monotone in the moduli of the coordinates, and $|z_i|\leq\rho^*(z)\leq\sum_l|z_l|$ for
all $i$ and $z$ ({prf:ref}`prop-absolute-norm-rules`(1) and (2)).

(1) The vector $e_1$ belongs to $K_\pi(\rho,\gamma)$ for every $\pi$, because the vectors in {eq}`eq-ordered-constraints` for $z=e_1$ are
$e_1$, $\gamma_1e_1$, or $0$. So $D_{\mathrm{ord}}\geq\rho^*(e_1)=1$. Let $z\in K_\pi(\rho,\gamma)$. Then $z\in[0,1]^m$, and the condition
with $k=1$ gives $\rho^*(\gamma_1z_1,\dots,\gamma_mz_m)\leq1$ by monotonicity. This shows $D_{\mathrm{ord}}\leq D_{\mathrm{sim}}$. Finally
$\rho^*(z)\leq\rho^*(1,\dots,1)\leq m$ for $z\in[0,1]^m$.

(2) Let $z\in K_\pi(\rho,\theta\gamma)$. In the conditions for $\theta z$ and $\gamma$ the vectors are $\theta
z_{\pi(k)}e_{\pi(k)}+\sum_{l>k}\theta\gamma_{\pi(l)}z_{\pi(l)}e_{\pi(l)}$. They are at most equal to the vectors in the conditions for $z$
and $\theta\gamma$, since $\theta\leq1$. So $\theta z\in K_\pi(\rho,\gamma)$, and $\rho^*(z)=\theta^{-1}\rho^*(\theta
z)\leq\theta^{-1}D_{\mathrm{ord}}$.

(3) Let $z\in[0,1]^m$ with $\rho^*(\gamma_1z_1,\dots,\gamma_mz_m)\leq1$. Let $\pi$ be a permutation that lists first the $i$ with
$\gamma_i=1$, then the $i$ with $0<\gamma_i<1$, if there is one, and finally the $i$ with $\gamma_i=0$. If $\gamma_{\pi(k)}=1$, the vector
in the $k$-th condition of {eq}`eq-ordered-constraints` is at most $(\gamma_1z_1,\dots,\gamma_mz_m)$, and the condition holds. If
$\gamma_{\pi(k)}<1$, then $\gamma_{\pi(l)}=0$ for all $l>k$, and the condition says that $z_{\pi(k)}\leq1$. So $z\in K_\pi(\rho,\gamma)$,
and $\rho^*(z)\leq D_{\mathrm{ord}}$. Hence $D_{\mathrm{sim}}\leq D_{\mathrm{ord}}$.

(4) Suppose that $\gamma_i\in\{0,1\}$ for all $i$. By (3) $D_{\mathrm{ord}}$ is the maximum of $\rho^*(z)$ over the set $Z$ of all
$z\in[0,1]^m$ with $\rho^*(z|_F)\leq1$. Let $D$ be the maximum on the right, which exists because the set of the $t\geq0$ with
$\rho(t)\leq1$ is compact. Let $z\in Z$. By {prf:ref}`prop-absolute-norm-rules`(4) there is $t\in\mathbb{R}^m$ with $\rho(t)\leq1$,
$\sum_iz_it_i=\rho^*(z)$, $\operatorname{supp}t\subseteq\operatorname{supp}z$, and $z_it_i\geq0$ for all $i$. So $t\geq0$, and

$$
 \rho^*(z)=\sum_{i\in F}z_it_i+\sum_{i\notin F}z_it_i\leq\rho^*(z|_F)\rho(t|_F)+\sum_{i\notin F}t_i\leq D .
$$

Conversely let $t\geq0$ with $\rho(t)\leq1$. Since $\rho$ is the dual norm of $\rho^*$ ({prf:ref}`prop-absolute-norm-rules`(5)),
{prf:ref}`prop-absolute-norm-rules`(4) gives $a\geq0$ with $\operatorname{supp}a\subseteq F$, $\rho^*(a)\leq1$, and $\sum_{i\in
F}a_it_i=\rho(t|_F)$. Then $z=a+\sum_{i\notin F}e_i$ belongs to $Z$, and $\rho(t|_F)+\sum_{i\notin F}t_i=\sum_iz_it_i\leq\rho^*(z)\leq
D_{\mathrm{ord}}$. So $D_{\mathrm{ord}}=D$.

Suppose now that $\gamma_i=0$ for all $i\neq i_0$. For $z=(1,\dots,1)$ we have $\rho^*(\gamma_1z_1,\dots,\gamma_mz_m)=\gamma_{i_0}\leq1$. So
$D_{\mathrm{sim}}=\rho^*(1,\dots,1)$, and this is $D_{\mathrm{ord}}$ by (3). The last equality of (4) is the definition of
$\rho^*(1,\dots,1)$, since $\rho(|t|)=\rho(t)$.

(5) Let $G=\{i:\gamma_i<1\}$. Suppose that all elements of $G$ are $\ell^1$-additive coordinates. Applying
{prf:ref}`prop-additive-coordinates`(1) to the elements of $G$ one after the other, we get

$$
 \rho^*(z)=\max\bigl\{\rho^*(z|_F),\max_{i\in G}|z_i|\bigr\}\qquad(z\in\mathbb{R}^m).
$$

If $z\in[0,1]^m$ and $\rho^*(\gamma_1z_1,\dots,\gamma_mz_m)\leq1$, then $\rho^*(z|_F)\leq1$ by monotonicity, so $\rho^*(z)\leq1$. Hence
$D_{\mathrm{sim}}\leq1$, and $D_{\mathrm{ord}}=1$ by (1).

Conversely, suppose that some $i$ with $\gamma_i<1$ is not an $\ell^1$-additive coordinate. By {prf:ref}`prop-additive-coordinates`(1) and
monotonicity there is $z\geq0$ in $\mathbb{R}^m$ with $\rho^*(z)>\max\{\rho^*(z-z_ie_i),z_i\}$. Then $z\neq0$, so the maximum on the right
is not $0$, and by scaling we may assume that it is $1$. Put $a=z-z_ie_i$. Then $a\geq0$, $a_i=0$, $\rho^*(a)\leq1$, and
$\rho^*(a+e_i)\geq\rho^*(z)>1$. In particular $a\neq0$. So the set of all $\alpha\geq0$ with $\rho^*(\alpha a+e_i)\leq1$ is bounded. It is
closed and contains $0$. Let $\alpha_0$ be its maximum. By monotonicity $\alpha_0<1$. Put $\alpha=\gamma_i\alpha_0+1-\gamma_i$. Then
$\alpha_0<\alpha\leq1$, because $\gamma_i<1$. Moreover

$$
 \alpha a+\gamma_ie_i=\gamma_i(\alpha_0a+e_i)+(1-\gamma_i)a,
$$

so $\rho^*(\alpha a+\gamma_ie_i)\leq1$. Let $c=\alpha a+e_i$, and let $\pi$ be a permutation with $\pi(m)=i$. The last condition in
{eq}`eq-ordered-constraints` holds for $c$, since $c_i=1$. For $k<m$ the vector in the $k$-th condition is at most $\alpha a+\gamma_ie_i$,
so this condition holds too. Hence $c\in K_\pi(\rho,\gamma)$ and $D_{\mathrm{ord}}\geq\rho^*(c)>1$, by the choice of $\alpha_0$.
:::

(sec-ordered-lifts)=
## Lifts from a finite sum

:::{prf:lemma} Lifts from a finite sum
:label: lem-ordered-lifting

Let $A_1,\dots,A_m$ be separable $1^+$-projective Banach lattices different from $\{0\}$, where $m\in\mathbb{N}$, let $\rho$ be a normalised
absolute norm on $\mathbb{R}^m$, let $\gamma=(\gamma(A_1),\dots,\gamma(A_m))$, and let $X=\bigl(\bigoplus_{i=1}^mA_i\bigr)_\rho$. Let
$q\colon E\to F$ be a lattice quotient map with $E$ separable, and let $T\colon X\to F$ be a lattice homomorphism. For every
$\lambda>D_{\mathrm{ord}}(\rho,\gamma)$ there is a lattice homomorphism $V\colon X\to E$ with $qV=T$ and $\|V\|\leq\lambda\|T\|$.
:::

:::{prf:proof}
If $T=0$, we take $V=0$. Otherwise we may assume that $\|T\|=1$. Write $\gamma_i=\gamma(A_i)$ and $D=D_{\mathrm{ord}}(\rho,\gamma)$. Choose
$\varepsilon>0$ and $0<\theta<1$ with $(1+\varepsilon)^2\theta^{-1}D\leq\lambda$.

*The choice of the maps.* Let $\iota_i\colon A_i\to X$ be the canonical isometric lattice homomorphisms
({prf:ref}`prop-absolute-sum-rules`(3)), and let $T_i=T\iota_i$. Since $\|T_i\|\leq1$ and $A_i$ is $1^+$-projective, $T_i$ has a lift
$S_i\colon A_i\to E$ along $q$ of norm at most $1+\varepsilon$. For $i\neq j$ the elements $\iota_ix$ and $\iota_jy$ are disjoint, and so
are their images $T_ix=qS_ix$ and $T_jy=qS_jy$ under the lattice homomorphism $T$. By {prf:ref}`lem-disjoint-ranges`, applied to
$S_1,\dots,S_m$ and to zero maps on $\{0\}$, there are lattice homomorphisms $U_i\colon A_i\to E$ with $qU_i=T_i$ and
$\|U_i\|\leq1+\varepsilon$ such that $U_ix\perp U_jy$ for $i\neq j$, $x\in A_i$, and $y\in A_j$.

Let $d_1,d_2,\dots$ be the free generators of $\mathrm{FBL}(\mathbb{N})$. For every $i$ let $(a_{i,k})_{k\in\mathbb{N}}$ be a dense sequence
in the open unit ball of $A_i$, and let $q_i\colon\mathrm{FBL}(\mathbb{N})\to A_i$ be the lattice homomorphism with $q_id_k=a_{i,k}$. By
{prf:ref}`prop-free-quotient-section` there is a lattice homomorphism $R_i\colon A_i\to\mathrm{FBL}(\mathbb{N})$ with $q_iR_i=\mathrm{id}$
and $\|R_i\|\leq1+\varepsilon$.

Let $M_n\colon E\to E$, $n\in\mathbb{N}$, be the contractive lattice homomorphisms of {prf:ref}`cor-decreasing-cutoffs` for $q$. So
$qM_n=q$, and for $x\in E_+$ the elements $M_nx\geq0$ decrease and $\|M_nx\|\to\|qx\|$. Put $\beta_i=\theta\gamma_i$. By
{prf:ref}`lem-positive-dual-tests`(1) there is a finite nonempty set $B_i$ of elements $b\in(A_i)_+$ with $\|b\|\leq1$ such that $\max_{b\in
B_i}g(b)\geq\beta_i\|g\|$ for every positive functional $g$ on $A_i$; if $\gamma_i=0$, we take $B_i=\{0\}$.

*The choice of the indices.* We claim that for every $i$ and every $k$ there is $n_0$ such that

$$
 \Bigl\|M_n\Bigl(t_iU_i|a_{i,k}|+\sum_{j\neq i}t_jU_jb_j\Bigr)\Bigr\|\leq1+\varepsilon
$$ (eq-ordered-lifting-net)

for all $n\geq n_0$, all $b_j\in B_j$ with $j\neq i$, and all $t\in[0,\infty)^m$ with $\rho(t)\leq1$. There are only finitely many choices
of the $b_j$, so we fix one of them. For $t\in[0,\infty)^m$ let $x(t)$ be the element in parentheses. Then $qx(t)=Tw$, where $w\in X$ has
the coordinates $t_i|a_{i,k}|$ and $t_jb_j$ for $j\neq i$. If $\rho(t)\leq1$, then $\|w\|\leq\rho(t)\leq1$, and therefore
$\|M_nx(t)\|\to\|qx(t)\|\leq1$. For $t,t'\in[0,\infty)^m$

$$
 \|M_nx(t)-M_nx(t')\|\leq\|x(t)-x(t')\|\leq(1+\varepsilon)\sum_{j=1}^m|t_j-t'_j|\qquad(n\in\mathbb{N}).
$$

The set of all $t\in[0,\infty)^m$ with $\rho(t)\leq1$ is compact. So it has a finite subset $N$ such that for every $t$ in the set there is
$t'\in N$ for which the right-hand side is at most $\varepsilon/2$. For all large $n$ we have $\|M_nx(t')\|\leq1+\varepsilon/2$ for $t'\in
N$, and then {eq}`eq-ordered-lifting-net` holds for all $t$. This proves the claim.

Now arrange the pairs $(i,k)$ with $1\leq i\leq m$ and $k\in\mathbb{N}$ in a sequence, and choose for the pairs in this order numbers
$n(i,k)\in\mathbb{N}$ such that each is strictly greater than all preceding ones and such that {eq}`eq-ordered-lifting-net` holds for
$n=n(i,k)$.

*The lift.* By {prf:ref}`prop-free-lattice-set`(4) there is for every $i$ a lattice homomorphism $L_i\colon\mathrm{FBL}(\mathbb{N})\to E$
with

$$
 L_id_k=M_{n(i,k)}U_ia_{i,k}\qquad(k\in\mathbb{N}).
$$

Since $qL_id_k=qU_ia_{i,k}=T_ia_{i,k}=T_iq_id_k$ for all $k$, the uniqueness in the same statement gives $qL_i=T_iq_i$. Moreover
$|L_id_k|=M_{n(i,k)}U_i|a_{i,k}|\leq U_i|a_{i,k}|$. Let $J_i$ be the closed ideal of $E$ generated by $U_i(A_i)$. The set $L_i^{-1}(J_i)$ is
a closed vector sublattice of $\mathrm{FBL}(\mathbb{N})$ that contains all $d_k$, so $L_i$ maps $\mathrm{FBL}(\mathbb{N})$ into $J_i$. For
$i\neq j$ the elements of $J_i$ and $J_j$ are disjoint. Indeed the disjoint complement of a set is a band ({prf:ref}`prop-bands`(1)), and
bands are closed ({prf:ref}`prop-lattice-norm`(4)). So $J_i\subseteq U_j(A_j)^\perp$, hence $U_j(A_j)\subseteq J_i^\perp$ and $J_j\subseteq
J_i^\perp$.

Put $V_i=L_iR_i\colon A_i\to E$. This is a lattice homomorphism with values in $J_i$, and $qV_i=T_iq_iR_i=T_i$. By
{prf:ref}`prop-absolute-sum-duality`(3) and (4) there is a lattice homomorphism $V\colon X\to E$ with $V\iota_i=V_i$ for all $i$, and

$$
 \|V\|=\sup\bigl\{\rho^*(\|g\circ V_1\|,\dots,\|g\circ V_m\|):g\in E^*,\ g\geq0,\ \|g\|\leq1\bigr\}.
$$ (eq-ordered-lifting-norm)

In that proposition the supremum is also taken over the sets of indices, but since $\rho^*$ is monotone, the set of all indices suffices.
The maps $qV$ and $T$ agree on $\iota_i(A_i)$ for every $i$, so $qV=T$.

*The norm of the lift.* Let $g\in E^*$ with $g\geq0$ and $\|g\|\leq1$, and let $z_i=\|g\circ L_i\|$. Then $\|g\circ
V_i\|\leq(1+\varepsilon)z_i$. The functional $g\circ L_i$ on $\mathrm{FBL}(\mathbb{N})$ is positive, so
$z_i=\sup_kg(L_i|d_k|)=\sup_kg(|L_id_k|)$ by {prf:ref}`cor-free-positive-functionals`. Let $\delta>0$. For every $i$ choose $k_i$ such that

$$
 z'_i=g(|L_id_{k_i}|)=g\bigl(M_{n(i,k_i)}U_i|a_{i,k_i}|\bigr)
$$

satisfies $z'_i\geq z_i-\delta$. Let $\pi$ be the permutation of $\{1,\dots,m\}$ for which the numbers $n(\pi(k),k_{\pi(k)})$ increase with
$k$. We show that

$$
 \frac1{1+\varepsilon}(z'_1,\dots,z'_m)\in K_\pi(\rho,\theta\gamma).
$$ (eq-ordered-lifting-constraint)

Fix a position $k$, and put $i=\pi(k)$ and $n=n(i,k_i)$. Let $j=\pi(l)$ with $l>k$. Then $n(j,k_j)>n$, so

$$
 z'_j=g\bigl(M_{n(j,k_j)}U_j|a_{j,k_j}|\bigr)\leq g\bigl(M_nU_j|a_{j,k_j}|\bigr)\leq\|g\circ M_nU_j\| ,
$$

because $\|a_{j,k_j}\|\leq1$. The functional $g\circ M_nU_j$ on $A_j$ is positive. So there is $b_j\in B_j$ with
$g(M_nU_jb_j)\geq\beta_jz'_j$. For $j=\pi(l)$ with $l<k$ let $b_j$ be any element of $B_j$. Let $t\in[0,\infty)^m$ with $\rho(t)\leq1$ and
$t_{\pi(l)}=0$ for $l<k$. We apply $g$ to the element in {eq}`eq-ordered-lifting-net` and get

$$
 t_iz'_i+\sum_{l=k+1}^mt_{\pi(l)}\beta_{\pi(l)}z'_{\pi(l)}\leq1+\varepsilon .
$$

By {prf:ref}`prop-absolute-norm-rules`(4) the supremum of the left-hand side over these $t$ is
$\rho^*\bigl(z'_ie_i+\sum_{l>k}\beta_{\pi(l)}z'_{\pi(l)}e_{\pi(l)}\bigr)$. This proves {eq}`eq-ordered-lifting-constraint`.

We use this for $\delta=1/r$ with $r\in\mathbb{N}$. Some permutation $\pi$ occurs for infinitely many $r$. Since $z_i-\delta\leq z'_i\leq
z_i$ and $K_\pi(\rho,\theta\gamma)$ is closed, we get $(1+\varepsilon)^{-1}(z_1,\dots,z_m)\in K_\pi(\rho,\theta\gamma)$. By
{prf:ref}`prop-ordered-constant-bounds`(2)

$$
 \begin{aligned}
 \rho^*(\|g\circ V_1\|,\dots,\|g\circ V_m\|)&\leq(1+\varepsilon)\rho^*(z_1,\dots,z_m)\\
 &\leq(1+\varepsilon)^2D_{\mathrm{ord}}(\rho,\theta\gamma)\leq(1+\varepsilon)^2\theta^{-1}D\leq\lambda .
 \end{aligned}
$$

Hence $\|V\|\leq\lambda$ by {eq}`eq-ordered-lifting-norm`.
:::

(sec-layered-quotients)=
## Lattice quotient maps with large sections

Let $X=\bigl(\bigoplus_{i=1}^mA_i\bigr)_\rho$ and $1\leq l\leq m$. The sum $H$ of $A_1,\dots,A_l$ with the restriction of $\rho$ to
$\mathbb{R}^l$ is identified with the closed vector sublattice of all $x\in X$ with $x_i=0$ for $i>l$
({prf:ref}`prop-absolute-sum-rules`(2)). The next lemma starts with a lattice quotient map onto $H$ and adds the other summands one after
the other.

:::{prf:lemma} Quotient maps constructed in layers
:label: lem-layered-quotients

Let $1\leq l\leq m$, let $\rho$ be a normalised absolute norm on $\mathbb{R}^m$, and let $A_1,\dots,A_m$ be Banach lattices different from
$\{0\}$ such that $A_i$ is separable for $i>l$. Let $X=\bigl(\bigoplus_{i=1}^mA_i\bigr)_\rho$, and let $H$ be the set of all $x\in X$ with
$x_i=0$ for $i>l$. Let $\theta,c_{l+1},\dots,c_m\in[0,1]$ be such that for all $r\in[0,\infty)^m$

$$
\begin{aligned}
\theta\rho(r_1,\dots,r_l,0,\dots,0)+\sum_{i=l+1}^m\gamma(A_i)c_ir_i&\leq\rho(r),
\end{aligned}
$$ (eq-layered-root)

$$
\begin{aligned}
c_jr_j+\sum_{i=j+1}^m\gamma(A_i)c_ir_i&\leq\rho(r)\qquad(l<j\leq m).
\end{aligned}
$$ (eq-layered-steps)

Let $q_H\colon E_H\to H$ be a lattice quotient map. There are a Banach lattice $E$ and a lattice quotient map $q\colon E\to X$ with the
following properties.

1. For every bounded linear map $S\colon X\to E$ with $qS=\mathrm{id}_X$ there is a bounded linear map $S_H\colon H\to E_H$ with
   $q_HS_H=\mathrm{id}_H$ such that

   $$
    \|S\|\,\rho(r)\geq\theta\|S_Hh\|+\sum_{i=l+1}^mc_ir_i
   $$ (eq-layered-section)

   for all $r\in[0,\infty)^m$ and all $h\in H$ with $\|h_i\|=r_i$ for $i\leq l$. If $S$ is positive or a lattice homomorphism, then so is
   $S_H$.
1. For every bounded linear map $S_H\colon H\to E_H$ with $q_HS_H=\mathrm{id}_H$ there is a bounded linear map $S\colon X\to E$ with
   $qS=\mathrm{id}_X$ and

   $$
    \|Sx\|\leq\|S_H(x_1,\dots,x_l,0,\dots,0)\|+\sum_{i=l+1}^m\|x_i\|\qquad(x\in X).
   $$

   If $S_H$ is a lattice homomorphism, then so is $S$.
1. If $E_H$ is separable, then so is $E$.
:::

:::{prf:proof}
Write $\gamma_i=\gamma(A_i)$ for $i>l$. For $l\leq j\leq m$ let $X_j$ be the set of all $x\in X$ with $x_i=0$ for $i>j$. So $X_l=H$ and
$X_m=X$. For $j>l$ we write the elements of $X_j$ as pairs $(x,v)$ with $x\in X_{j-1}$ and $v\in A_j$. By a lattice seminorm on a vector
lattice we mean a seminorm $p$ with $p(x)\leq p(y)$ whenever $|x|\leq|y|$.

*Seminorms on the summands.* Let $i>l$. By {prf:ref}`lem-positive-dual-tests`(4) there are positive functionals $f_{i,k}$, $k\in\mathbb{N}$,
of norm $1$ on $A_i$ that converge weak* to a positive functional $f_i$ of norm $\gamma_i$. Let $p_{i,k}(v)=f_{i,k}(|v|)$ for $v\in A_i$.
Since $|v+w|\leq|v|+|w|$, this is a lattice seminorm. We have $p_{i,k}(v)\leq\|v\|$, and

$$
 \lim_{k\to\infty}p_{i,k}(v)=f_i(|v|)\leq\gamma_i\|v\|\qquad(v\in A_i).
$$ (eq-layered-seminorm-limit)

*The construction.* Let $E_l=E_H$, $q_l=q_H$, let $N_l$ be the norm of $E_H$, and let $P_l=\theta N_l$. For $j=l+1,\dots,m$ let $c(E_{j-1})$
be the vector lattice of the sequences in $E_{j-1}$ that converge in norm, with the coordinatewise order, and let $E_j=c(E_{j-1})\times
A_j$, also with the coordinatewise order. For $u=(u_k)_{k\in\mathbb{N}}\in c(E_{j-1})$ and $v\in A_j$ let

$$
\begin{aligned}
 q_j(u,v)&=\bigl(q_{j-1}(\lim_ku_k),v\bigr)\in X_j,\\
 P_j(u,v)&=\sup_{k\in\mathbb{N}}\bigl(P_{j-1}(u_k)+c_jp_{j,k}(v)\bigr),\\
 N_j(u,v)&=\max\Bigl\{\|q_j(u,v)\|,\ \sup_{k\in\mathbb{N}}N_{j-1}(u_k),\ \|v\|,\ P_j(u,v)\Bigr\}.
\end{aligned}
$$

We prove the following statements by induction on $j\in\{l,\dots,m\}$.

- (a) $N_j$ is a norm with which $E_j$ is a Banach lattice, $P_j$ is a lattice seminorm with $P_j\leq N_j$, and $q_j$ is a contractive
  lattice homomorphism. If $E_H$ is separable, then so is $E_j$.
- (b) Let $W_l(r)=\theta\rho(r_1,\dots,r_l,0,\dots,0)$ and $W_j(r)=\max\{c_jr_j,W_{j-1}(r)+\gamma_jc_jr_j\}$ for $j>l$ and
  $r\in[0,\infty)^m$. For every $x\in X_j$ and every $\eta>0$ there is $e\in E_j$ with

  $$
   q_je=x,\qquad N_j(e)\leq\|x\|+\eta,\qquad P_j(e)\leq W_j(\|x_1\|,\dots,\|x_m\|)+\eta .
  $$

For $j=l$ statement (a) is clear, since $\theta\leq1$. Let $x\in H$ and $\eta>0$. Since $x/(\|x\|+\eta)$ belongs to the open unit ball of
$H$, there is $e\in E_H$ with $q_He=x$ and $N_l(e)\leq\|x\|+\eta$. Then $P_l(e)\leq\theta\|x\|+\eta$, and this is (b).

Let $j>l$, and suppose that (a) and (b) hold for $j-1$. We first prove (a). The space $c(E_{j-1})$ is a closed vector sublattice of
$\ell^\infty(\mathbb{N},E_{j-1})$, so it is a Banach lattice for the norm $\|u\|_\infty=\sup_kN_{j-1}(u_k)$ ({prf:ref}`ex-banach-lattices`),
and $c(E_{j-1})\times A_j$ is a Banach lattice for the norm $\max\{\|u\|_\infty,\|v\|\}$. The map $u\mapsto\lim_ku_k$ is a lattice
homomorphism, and so is $q_j$. We have

$$
 \max\{\|u\|_\infty,\|v\|\}\leq N_j(u,v)\leq\|u\|_\infty+\|v\| .
$$ (eq-layered-equivalent)

The first inequality is clear. The second follows from

$$
 \begin{aligned}
 \|q_j(u,v)\|&\leq\|q_{j-1}(\lim_ku_k)\|+\|v\|\leq\|u\|_\infty+\|v\| ,\\
 P_j(u,v)&\leq\sup_kN_{j-1}(u_k)+c_j\|v\|\leq\|u\|_\infty+\|v\| .
 \end{aligned}
$$

The functions $(u,v)\mapsto\|q_j(u,v)\|$, $N_{j-1}(u_k)$, $\|v\|$, and $P_{j-1}(u_k)+c_jp_{j,k}(v)$ are lattice seminorms on $E_j$, and so
are the suprema $P_j$ and $N_j$ of such functions. By {eq}`eq-layered-equivalent` $E_j$ is a Banach lattice with the norm $N_j$. It is clear
that $P_j\leq N_j$ and that $q_j$ is contractive. If $E_{j-1}$ is separable, then $c(E_{j-1})$ is separable for the norm of
{prf:ref}`prop-factor-one`, which lies between $\|\cdot\|_\infty$ and $2\|\cdot\|_\infty$, and since $A_j$ is separable, so is $E_j$.

To prove (b), let $(x,v)\in X_j$ with $x\in X_{j-1}$ and $v\in A_j$, let $r$ be the vector of the norms of its coordinates, and let
$\eta>0$. So $r_j=\|v\|$ and $r_i=0$ for $i>j$. By the inductive assumption there is $b\in E_{j-1}$ with $q_{j-1}b=x$,
$N_{j-1}(b)\leq\|x\|+\eta/2$, and $P_{j-1}(b)\leq W_{j-1}(r)+\eta/2$; note that $W_{j-1}(r)$ does not depend on $r_j$. For $n\in\mathbb{N}$
let $w^nb\in c(E_{j-1})$ be the sequence whose first $n$ terms are $0$ and whose other terms are $b$, and let $e=(w^nb,v)$. Then
$q_je=(x,v)$, and

$$
 P_j(e)\leq\max\Bigl\{c_jr_j,\ P_{j-1}(b)+c_j\sup_{k>n}p_{j,k}(v)\Bigr\}.
$$

By {eq}`eq-layered-seminorm-limit` we can choose $n$ so large that $c_j\sup_{k>n}p_{j,k}(v)\leq\gamma_jc_jr_j+\eta/2$. Then $P_j(e)\leq
W_j(r)+\eta$. From the definition of $W_j$ we get by induction that $W_j(r)$ is the maximum of the numbers

$$
 \theta\rho(r_1,\dots,r_l,0,\dots,0)+\sum_{i=l+1}^j\gamma_ic_ir_i\quad\text{and}\quad
 c_ir_i+\sum_{i'=i+1}^j\gamma_{i'}c_{i'}r_{i'}\quad(l<i\leq j).
$$

Since $r_i=0$ for $i>j$, this is at most $\rho(r)$ by {eq}`eq-layered-root` and {eq}`eq-layered-steps`. The number $\rho(r)$ is the norm of
$(x,v)$, and it is not smaller than $\|x\|$ and $\|v\|$. So each of the four terms in the definition of $N_j(e)$ is at most
$\|(x,v)\|+\eta$. This proves (b).

By (a) and (b) every $q_j$ is a lattice quotient map: it maps the open unit ball into the open unit ball, and if $\|x\|<1$, then (b) with
$\|x\|+\eta<1$ gives an element of the open unit ball that is mapped to $x$. We put $E=E_m$ and $q=q_m$. Statement (3) is contained in (a).

*Sections.* Let $j>l$, and let $S_j\colon X_j\to E_j$ be a bounded linear map with $q_jS_j=\mathrm{id}$. For $x\in X_{j-1}$ we have
$S_j(x,0)=(u,0)$ with $u\in c(E_{j-1})$ and $q_{j-1}(\lim_ku_k)=x$. Let $S_{j-1}x=\lim_ku_k$. This defines a linear map $S_{j-1}\colon
X_{j-1}\to E_{j-1}$ with $q_{j-1}S_{j-1}=\mathrm{id}$. It is bounded by {eq}`eq-layered-equivalent`, and it is positive or a lattice
homomorphism if $S_j$ is. We show that

$$
 \sup\{P_j(S_j(x,v)):v\in A_j,\ \|v\|=s\}\geq P_{j-1}(S_{j-1}x)+c_js
$$ (eq-layered-induction)

for all $x\in X_{j-1}$ and $s\geq0$. Since $f_{j,k}$ is positive and has norm $1$, there are $v_k\in(A_j)_+$ with $\|v_k\|=1$ and
$p_{j,k}(v_k)=f_{j,k}(v_k)\to1$. Let $S_j(x,0)=(u,0)$ as above and $S_j(x,\pm sv_k)=(y^{k,\pm},\pm sv_k)$. By linearity
$u=\frac12(y^{k,+}+y^{k,-})$. So $P_{j-1}(u_k)$ is at most the maximum of the numbers $P_{j-1}(y^{k,\pm}_k)$, and one of the two numbers
$P_j(S_j(x,\pm sv_k))$ is at least

$$
 P_{j-1}(u_k)+c_jp_{j,k}(sv_k)=P_{j-1}(u_k)+c_js\,p_{j,k}(v_k).
$$

Since $P_{j-1}\leq N_{j-1}$ is continuous, this converges to $P_{j-1}(S_{j-1}x)+c_js$ for $k\to\infty$. So {eq}`eq-layered-induction` holds.

Now let $S$ be as in (1). Starting with $S_m=S$ we get $S_{m-1},\dots,S_l$, and we put $S_H=S_l$. Let $r$ and $h$ be as in (1), and let $Q$
be the set of all $x\in X$ with $x_i=h_i$ for $i\leq l$ and $\|x_i\|=r_i$ for $i>l$. Applying {eq}`eq-layered-induction` for
$j=m,m-1,\dots,l+1$ we get

$$
 \sup_{x\in Q}P_m(Sx)\geq P_l(S_Hh)+\sum_{i=l+1}^mc_ir_i .
$$

The elements of $Q$ have norm $\rho(r)$, and $P_m\leq N_m$. So the left-hand side is at most $\|S\|\rho(r)$. Since $P_l=\theta N_l$, this is
{eq}`eq-layered-section`.

(2) Starting with $S_l=S_H$ we define $S_j\colon X_j\to E_j$ for $j=l+1,\dots,m$ by $S_j(x,v)=(u,v)$, where $u$ is the constant sequence
with all terms equal to $S_{j-1}x$. This is a linear map with $q_jS_j=\mathrm{id}$, and a lattice homomorphism if $S_{j-1}$ is. By
{eq}`eq-layered-equivalent` $N_j(S_j(x,v))\leq N_{j-1}(S_{j-1}x)+\|v\|$. So $S=S_m$ has the required properties.
:::

:::{prf:lemma} A quotient map without small sections
:label: lem-ordered-quotient

Let $A_1,\dots,A_m$ be separable Banach lattices different from $\{0\}$, where $m\in\mathbb{N}$, let $\rho$ be a normalised absolute norm on
$\mathbb{R}^m$, let $\gamma=(\gamma(A_1),\dots,\gamma(A_m))$, and let $X=\bigl(\bigoplus_{i=1}^mA_i\bigr)_\rho$. Let $\pi$ be a permutation
of $\{1,\dots,m\}$ and $z\in K_\pi(\rho,\gamma)$. There are a separable Banach lattice $E$ and a lattice quotient map $q\colon E\to X$ such
that $\|S\|>\rho^*(z)$ for every bounded linear map $S\colon X\to E$ with $qS=\mathrm{id}_X$.
:::

:::{prf:proof}
Suppose first that $z=0$. Then we can take $E=X$ and $q=\mathrm{id}_X$, since $X$ is separable ({prf:ref}`prop-absolute-sum-rules`(5)) and
$X\neq\{0\}$.

Let $z\neq0$. By {prf:ref}`prop-absolute-norm-rules`(4) there is $t\in\mathbb{R}^m$ with $\rho(t)\leq1$, $\sum_iz_it_i=\rho^*(z)$,
$\operatorname{supp}t\subseteq\operatorname{supp}z$, and $z_it_i\geq0$ for all $i$. So $t\geq0$, and $\rho(t)=1$, because
$0<\rho^*(z)=\sum_iz_it_i\leq\rho^*(z)\rho(t)$. In particular the set $B=\operatorname{supp}t$ is not empty. We number the summands, and
with them the coordinates of $\mathbb{R}^m$, again: first those with $i\in B$, in the order in which they appear in $\pi$, and then the
others in any order. After this $B=\{1,\dots,b\}$ with $b\geq1$. Let $c_i=z_i$ for $i\leq b$ and $c_i=0$ for $i>b$. Then $0\leq c_i\leq1$
for all $i$, and

$$
 \rho^*\Bigl(c_je_j+\sum_{i=j+1}^m\gamma(A_i)c_ie_i\Bigr)\leq1\qquad(1\leq j\leq m).
$$ (eq-ordered-quotient-list)

For $j>b$ the vector is $0$. For $j\leq b$ it is at most equal to the vector in the condition of {eq}`eq-ordered-constraints` that belongs
to the same summand, since the summands $j+1,\dots,b$ come after the summand $j$ in the order $\pi$. By {eq}`eq-ordered-quotient-list` and
{prf:ref}`prop-absolute-norm-rules`(4) we have $c_jr_j+\sum_{i>j}\gamma(A_i)c_ir_i\leq\rho(r)$ for $r\in[0,\infty)^m$ and $1\leq j\leq m$.
So the hypotheses {eq}`eq-layered-root` and {eq}`eq-layered-steps` of {prf:ref}`lem-layered-quotients` hold for $l=1$ and $\theta=c_1$. We
apply this lemma with the lattice quotient map $q_H\colon c(A_1)\to A_1$, $q_H(u)=\lim_ku_k$, of {prf:ref}`prop-factor-one`. It gives a
separable Banach lattice $E$ and a lattice quotient map $q\colon E\to X$. Let $S$ be a bounded linear map with $qS=\mathrm{id}_X$, and let
$S_H$ be the map in part (1) of the lemma. Choose $h\in A_1$ with $\|h\|=t_1>0$. Since $q_H(S_Hh)=h\neq0$, we have $\|S_Hh\|>\|h\|=t_1$ by
{prf:ref}`prop-factor-one`(1). Moreover $c_1=z_1>0$. So {eq}`eq-layered-section` for $r=t$ gives

$$
 \|S\|\geq c_1\|S_Hh\|+\sum_{i=2}^mc_it_i>\sum_{i=1}^mc_it_i=\rho^*(z).
$$
:::

(sec-finite-sums-factors)=
## The admissible factors of a finite sum

:::{prf:theorem} Finite sums
:label: thm-finite-sums-constant

Let $A_1,\dots,A_m$ be separable Banach lattices different from $\{0\}$, where $m\in\mathbb{N}$, let $\rho$ be a normalised absolute norm on
$\mathbb{R}^m$, and let $X=\bigl(\bigoplus_{i=1}^mA_i\bigr)_\rho$ and $D=D_{\mathrm{ord}}\bigl(\rho,(\gamma(A_1),\dots,\gamma(A_m))\bigr)$.

1. There are a separable Banach lattice $E$ and a lattice quotient map $q\colon E\to X$ such that $\|S\|>D$ for every bounded linear map
   $S\colon X\to E$ with $qS=\mathrm{id}_X$. In particular no number $\lambda\leq D$ is an admissible factor of $X$ for separable Banach
   lattices.
1. If $A_1,\dots,A_m$ are $1^+$-projective, then the admissible factors of $X$ are exactly the numbers $\lambda>D$, and so are its
   admissible factors for separable Banach lattices. In particular $X$ is $1^+$-projective if $\gamma(A_i)=1$ for all $i$.
:::

:::{prf:proof}
(1) Let $\gamma=(\gamma(A_1),\dots,\gamma(A_m))$. We choose $\pi$ and $z\in K_\pi(\rho,\gamma)$ with $\rho^*(z)=D$ and apply
{prf:ref}`lem-ordered-quotient`. For the last statement note that the map $\mathrm{id}_X$ has norm $1$ and no lift along $q$ of norm at most
$D$.

(2) By {prf:ref}`lem-ordered-lifting` every $\lambda>D$ is an admissible factor of $X$ for separable Banach lattices. The Banach lattice $X$
is separable ({prf:ref}`prop-absolute-sum-rules`(5)). So by {prf:ref}`lem-separable-quotient`(3) its admissible factors are the same as its
admissible factors for separable Banach lattices, and by (1) they are exactly the numbers $\lambda>D$. If $\gamma(A_i)=1$ for all $i$, then
$D=1$ by {prf:ref}`prop-ordered-constant-bounds`(5).
:::

The theorem applies in particular to spaces of continuous functions. If $K_1,\dots,K_m$ are non-empty compact metrisable spaces that are
absolute neighbourhood retracts, then every sum $\bigl(\bigoplus_iC(K_i)\bigr)_\rho$ is $1^+$-projective. Indeed the spaces $C(K_i)$ are
separable ({prf:ref}`prop-separability-classical`(3)) and $1^+$-projective ({prf:ref}`thm-projective-continuous-functions`), and
$\gamma(C(K_i))=1$ by {prf:ref}`prop-positive-dual-constant-sums`(2).

:::{prf:corollary} Finite-dimensional Banach lattices
:label: cor-finite-dimensional-projective

Every finite-dimensional Banach lattice is $1^+$-projective.
:::

:::{prf:proof}
The space $\{0\}$ is $1^+$-projective. By {prf:ref}`prop-finite-dimensional-absolute-norm` every other finite-dimensional Banach lattice is
isometrically lattice isomorphic to an absolute sum of finitely many copies of $\mathbb{R}$ for a normalised absolute norm. The Banach
lattice $\mathbb{R}$ is $\ell^1(\Gamma)$ for a set $\Gamma$ with one element. So it is $1^+$-projective by {prf:ref}`cor-ell-one-index-set`,
and $\gamma(\mathbb{R})=1$ by {prf:ref}`prop-positive-dual-constant-sums`(1). {prf:ref}`thm-finite-sums-constant`(2) gives the assertion.
:::

If one summand is distinguished, lower bounds can be found without the ordered constant.

:::{prf:proposition} One distinguished summand
:label: prop-one-discounted-summand

Let $l\in\mathbb{N}$, let $A_1,\dots,A_l$ and $B$ be separable Banach lattices different from $\{0\}$, let $\rho$ be a normalised absolute
norm on $\mathbb{R}^{l+1}$, and let $X$ be the absolute sum of $A_1,\dots,A_l,B$ for $\rho$. Let $c\in[0,\infty)^l$ and $d\in[0,1]$ with
$\rho^*(c_1,\dots,c_l,\gamma(B)d)\leq1$. There are a separable Banach lattice $E$ and a lattice quotient map $q\colon E\to X$ such that
$\|S\|>\rho^*(c_1,\dots,c_l,d)$ for every bounded linear map $S\colon X\to E$ with $qS=\mathrm{id}_X$.
:::

:::{prf:proof}
Let $z=(c_1,\dots,c_l,d)$, let $\pi$ be the identity permutation, and let $\gamma$ be the list of the positive dual constants of
$A_1,\dots,A_l,B$. For $k\leq l$ the vector in the $k$-th condition of {eq}`eq-ordered-constraints` is at most $(c_1,\dots,c_l,\gamma(B)d)$,
and the last condition is $d\leq1$. So $z\in K_\pi(\rho,\gamma)$, and {prf:ref}`lem-ordered-quotient` gives the assertion.
:::

:::{prf:corollary} Two summands
:label: cor-two-summands

Let $A$ and $B$ be separable Banach lattices different from $\{0\}$.

1. Suppose that $A$ and $B$ are $1^+$-projective and that $\gamma(A)=1$. Let $\rho$ be a normalised absolute norm on $\mathbb{R}^2$. The
   admissible factors of $(A\oplus B)_\rho$ are exactly the numbers $\lambda>D$, where

   $$
    D=\max\bigl\{\rho^*(c,d):0\leq c,d\leq1,\ \rho^*(c,\gamma(B)d)\leq1\bigr\},
   $$

   and so are its admissible factors for separable Banach lattices. For the maximum norm $D=2-\gamma(B)$.
1. There are a separable Banach lattice $E$ and a lattice quotient map $q\colon E\to A\oplus_\infty B$ such that
   $\|S\|>2-\min\{\gamma(A),\gamma(B)\}$ for every bounded linear map $S\colon A\oplus_\infty B\to E$ with $qS=\mathrm{id}$.
:::

:::{prf:proof}
(1) The number $D$ is the simultaneous constant of $\rho$ and $(1,\gamma(B))$. It is equal to the ordered constant by
{prf:ref}`prop-ordered-constant-bounds`(3), and {prf:ref}`thm-finite-sums-constant`(2) applies. If $\rho$ is the maximum norm, then
$\rho^*(c,d)=|c|+|d|$. So for $c,d\in[0,1]$ with $c+\gamma(B)d\leq1$ we have

$$
 c+d=c+\gamma(B)d+(1-\gamma(B))d\leq2-\gamma(B),
$$

with equality for $(c,d)=(1-\gamma(B),1)$.

(2) By symmetry we may assume that $\gamma(B)\leq\gamma(A)$. Then {prf:ref}`prop-one-discounted-summand` with $l=1$ and
$(c,d)=(1-\gamma(B),1)$ gives the assertion.
:::

:::{prf:example} Constants between one and two
:label: ex-thresholds-between-one-and-two

Let $C\geq1$, and let $B_C$ be the Banach lattice of {prf:ref}`ex-clipped-free-lattice`. It is separable and $1^+$-projective, it has an
order unit, and $\gamma(B_C)=1/C$. The Banach lattice $\mathbb{R}$ is $1^+$-projective by {prf:ref}`cor-ell-one-index-set`, and
$\gamma(\mathbb{R})=1$ by {prf:ref}`prop-positive-dual-constant-sums`(1). So by {prf:ref}`cor-two-summands`(1) the admissible factors of
$\mathbb{R}\oplus_\infty B_C$ are exactly the numbers

$$
 \lambda>2-\frac1C .
$$

Hence every number in $[1,2)$ is the infimum of the admissible factors of a sum, with the maximum norm, of two separable $1^+$-projective
Banach lattices that have order units. For $C>1$ the sum $\mathbb{R}\oplus_\infty B_C$ is not semiprojective, by
{prf:ref}`cor-separable-semiprojective`.
:::

:::{prf:theorem} Semiprojective finite sums
:label: thm-finite-sums-semiprojective

Let $A_1,\dots,A_m$ be separable Banach lattices different from $\{0\}$, where $m\in\mathbb{N}$, let $\rho$ be a normalised absolute norm on
$\mathbb{R}^m$, and let $X=\bigl(\bigoplus_{i=1}^mA_i\bigr)_\rho$. The following are equivalent.

1. $X$ is semiprojective.
1. $X$ is $1^+$-projective.
1. All $A_i$ are $1^+$-projective, and every $i$ with $\gamma(A_i)<1$ is an $\ell^1$-additive coordinate of $\rho$.

In particular, if $m\geq2$ and $\rho$ is the maximum norm, then $X$ is semiprojective if and only if all $A_i$ are $1^+$-projective and
$\gamma(A_i)=1$ for all $i$.
:::

:::{prf:proof}
The Banach lattice $X$ is separable by {prf:ref}`prop-absolute-sum-rules`(5), so (1) and (2) are equivalent by
{prf:ref}`cor-separable-semiprojective`. If $X$ is $1^+$-projective, then so are all $A_i$ by {prf:ref}`prop-absolute-sum-rules`(4). Suppose
now that all $A_i$ are $1^+$-projective. By {prf:ref}`thm-finite-sums-constant`(2) $X$ is $1^+$-projective if and only if the ordered
constant of $\rho$ and $(\gamma(A_1),\dots,\gamma(A_m))$ is $1$. By {prf:ref}`prop-ordered-constant-bounds`(5) this means that every $i$
with $\gamma(A_i)<1$ is an $\ell^1$-additive coordinate of $\rho$. So (2) and (3) are equivalent. If $m\geq2$, the maximum norm has no
$\ell^1$-additive coordinate, since its value at $e_i+e_j$ is $1$ for $i\neq j$.
:::

So if the sum of at least two separable Banach lattices different from $\{0\}$ with the maximum norm is semiprojective, then every summand
has an order unit ({prf:ref}`lem-positive-dual-tests`(2)), but by {prf:ref}`ex-thresholds-between-one-and-two` order units of
$1^+$-projective summands are not sufficient.

(sec-finite-lp-sums)=
## Sums with the $\ell^p$-norm

:::{prf:corollary} Finite $\ell^p$-sums
:label: cor-finite-lp-sums

Let $A_1,\dots,A_m$ be separable $1^+$-projective Banach lattices different from $\{0\}$, where $m\in\mathbb{N}$, numbered such that the
numbers $\gamma_i=\gamma(A_i)$ satisfy $\gamma_1\geq\dots\geq\gamma_m$. Let $1\leq p\leq\infty$, and let $X$ be the absolute sum of
$A_1,\dots,A_m$ for the norm $\|\cdot\|_p$ on $\mathbb{R}^m$. The admissible factors of $X$ are exactly the numbers $\lambda>D_p$, and so
are its admissible factors for separable Banach lattices, where $D_1=1$ and

$$
 D_p=\Bigl(\sum_{i=1}^m\prod_{j=i+1}^m(1-\gamma_j^{\,q})\Bigr)^{1/q}\quad\Bigl(1<p\leq\infty,\ \frac1p+\frac1q=1\Bigr).
$$ (eq-finite-lp-constant)

Here the empty product is $1$, and $q=1$ for $p=\infty$, so that $D_\infty$ is the sum of the products $\prod_{j=i+1}^m(1-\gamma_j)$ for
$1\leq i\leq m$. For two summands with the maximum norm $D_\infty=2-\min\{\gamma_1,\gamma_2\}$.
:::

:::{prf:proof}
By {prf:ref}`thm-finite-sums-constant`(2) we have to compute $D_{\mathrm{ord}}(\|\cdot\|_p,\gamma)$ for $\gamma=(\gamma_1,\dots,\gamma_m)$.
For $p=1$ all coordinates are $\ell^1$-additive, and the value is $1$ by {prf:ref}`prop-ordered-constant-bounds`(5). Let $1<p\leq\infty$.
Then $1\leq q<\infty$, and the dual norm of $\|\cdot\|_p$ is $\|\cdot\|_q$. For $p<\infty$ this is {prf:ref}`thm-hoelder-sums` with its case
of equality, and for $p=\infty$ it is clear.

*Reduction to a linear problem.* For a finite sequence $\alpha_1,\dots,\alpha_n$ in $[0,1]$, $n\geq0$, let $\Phi(\alpha_1,\dots,\alpha_n)$
be the maximum of $\sum_{k=1}^nw_k$ over all $w\in[0,\infty)^n$ with

$$
 w_k+\sum_{l=k+1}^n\alpha_lw_l\leq1\qquad(1\leq k\leq n),
$$ (eq-lp-linear-constraints)

where $\Phi()=0$ for $n=0$. If $\pi$ is a permutation of $\{1,\dots,m\}$ and $z\geq0$, then $z\in K_\pi(\|\cdot\|_p,\gamma)$ if and only if
the numbers $w_k=z_{\pi(k)}^q$ satisfy {eq}`eq-lp-linear-constraints` for $n=m$ and $\alpha_k=\gamma_{\pi(k)}^{\,q}$. Hence

$$
 D_{\mathrm{ord}}(\|\cdot\|_p,\gamma)^q=\max_\pi\Phi\bigl(\gamma_{\pi(1)}^{\,q},\dots,\gamma_{\pi(m)}^{\,q}\bigr).
$$ (eq-lp-orders)

*A recursion.* For $a\in[0,1]$ and $d\geq0$ let $F_a(d)=\max\{d,1+(1-a)d\}$. We show that

$$
 \Phi(\alpha_1,\dots,\alpha_n)=F_{\alpha_n}\bigl(\Phi(\alpha_1,\dots,\alpha_{n-1})\bigr)\qquad(n\geq1).
$$ (eq-lp-recursion)

Fix $w_n=s\in[0,1]$. The other conditions in {eq}`eq-lp-linear-constraints` are $w_k+\sum_{l=k+1}^{n-1}\alpha_lw_l\leq1-\alpha_ns$ for
$k<n$, and by scaling the maximum of $\sum_{k<n}w_k$ under them is $(1-\alpha_ns)d$ with $d=\Phi(\alpha_1,\dots,\alpha_{n-1})$. So the
left-hand side of {eq}`eq-lp-recursion` is the maximum of the affine function $s+(1-\alpha_ns)d$ over $s\in[0,1]$. It is attained at $s=0$
or $s=1$, and this gives the right-hand side.

*The best order.* Each function $F_a$ is nondecreasing on $[0,\infty)$, $F_a(d)\geq d$, and $F_a(d)=d$ if and only if $ad\geq1$. Moreover
$F_b\leq F_a$ for $a\leq b$. Let $0\leq a\leq b\leq1$ and $d\geq0$. We claim that

$$
 F_b(F_a(d))\leq F_a(F_b(d)).
$$ (eq-lp-interchange)

If $bF_a(d)\geq1$, the left-hand side is $F_a(d)\leq F_a(F_b(d))$. Otherwise $ad\leq bd\leq bF_a(d)<1$ and $aF_b(d)\leq bF_a(d)<1$. So all
values of $F_a$ and $F_b$ in {eq}`eq-lp-interchange` are given by the affine expressions, and

$$
 F_a(F_b(d))-F_b(F_a(d))=(1-a)(1+(1-b)d)-(1-b)(1+(1-a)d)=b-a\geq0 .
$$

This proves {eq}`eq-lp-interchange`. By {eq}`eq-lp-recursion` $\Phi(\alpha_1,\dots,\alpha_n)=F_{\alpha_n}(\cdots F_{\alpha_1}(0)\cdots)$.
Suppose that $\alpha_k<\alpha_{k+1}$ for some $k$. By {eq}`eq-lp-interchange` and monotonicity $\Phi$ does not decrease if these two terms
are interchanged. After finitely many such steps the sequence is nonincreasing. So the maximum in {eq}`eq-lp-orders` is
$\Phi(\alpha_1,\dots,\alpha_m)$ with $\alpha_i=\gamma_i^{\,q}$, since $\gamma_1\geq\dots\geq\gamma_m$.

*The value.* For this nonincreasing sequence let $\Phi_i=\Phi(\alpha_1,\dots,\alpha_i)$. We show by induction that $\alpha_i\Phi_{i-1}\leq1$
and $\Phi_i=1+(1-\alpha_i)\Phi_{i-1}$ for $1\leq i\leq m$. For $i=1$ we have $\Phi_0=0$. The second statement follows from the first by
{eq}`eq-lp-recursion`. If both hold for some $i<m$, then

$$
 \alpha_{i+1}\Phi_i\leq\alpha_i\Phi_i=\alpha_i+(1-\alpha_i)\alpha_i\Phi_{i-1}\leq\alpha_i+(1-\alpha_i)=1 .
$$

So $\Phi_m=\sum_{i=1}^m\prod_{j=i+1}^m(1-\alpha_j)$. Together with {eq}`eq-lp-orders` this is {eq}`eq-finite-lp-constant`. For $m=2$ and
$p=\infty$ the sum is $(1-\gamma_2)+1$.
:::

:::{prf:example} Values for the maximum norm
:label: ex-maximum-sum-values

Let $\gamma_1\geq\dots\geq\gamma_m$ be as in {prf:ref}`cor-finite-lp-sums`, let $p=\infty$, and let $m_0$ be the number of the $i$ with
$\gamma_i=0$.

1. If $\gamma_i=0$ for all $i$, then $D_\infty=m$. Otherwise put $n=m-m_0$. The terms with $i>n$ in the formula for $D_\infty$ are $1$, so
   $D_\infty=m_0+\sum_{i=1}^n\prod_{j=i+1}^n(1-\gamma_j)$. If $\gamma_i=1$ for all $i\leq n$, or if $n=1$, this is $m_0+1$. If $n\geq2$ and
   $0<\gamma_n<1=\gamma_{n-1}$, it is $m_0+2-\gamma_n$.
1. Let $\gamma_1=\dots=\gamma_m=\gamma$ with $0<\gamma<1$ and $m\geq2$. Then

   $$
    D_\infty=\sum_{i=1}^m(1-\gamma)^{m-i}=\frac{1-(1-\gamma)^m}{\gamma} .
   $$

   The simultaneous constant is larger than $D_\infty$. For the maximum norm $\rho$ on $\mathbb{R}^m$ the dual norm is the sum of the
   moduli, so

   $$
    D_{\mathrm{sim}}=\max\Bigl\{\sum_iz_i:z\in[0,1]^m,\ \gamma\sum_iz_i\leq1\Bigr\}
    =\min\Bigl\{m,\frac1\gamma\Bigr\},
   $$

   and $D_\infty<m$ and $D_\infty<\frac1\gamma$ by the two expressions for $D_\infty$. For example, let $C>1$. By
   {prf:ref}`ex-clipped-free-lattice` $\gamma(B_C)=1/C$, so the infimum of the admissible factors of $B_C\oplus_\infty B_C$ is $2-1/C$,
   while the simultaneous constant is $\min\{2,C\}$. So the bound $D_{\mathrm{ord}}\leq D_{\mathrm{sim}}$ of
   {prf:ref}`prop-ordered-constant-bounds`(1) can be strict.
:::

(sec-sums-without-order-units)=
## Summands without order units

If at most one summand has an order unit, the ordered constant is the largest sum of the coordinates on the unit ball of $\rho$. For the
summands without order units all weights $c_i$ in {prf:ref}`lem-layered-quotients` can be equal to $1$.

:::{prf:lemma} Seminorms that converge to zero
:label: lem-vanishing-seminorms

Let $B\neq\{0\}$ be a Banach lattice. Consider the following condition: there are seminorms $p_1,p_2,\dots$ on $B$ with $p_k(b)\leq p_k(b')$
for $|b|\leq|b'|$ such that

$$
 p_k(b)\leq\|b\|,\qquad\sup_{\|b'\|\leq1}p_k(b')=1,\qquad\lim_{k\to\infty}p_k(b)=0\qquad(k\in\mathbb{N},\ b\in B).
$$ (eq-vanishing-seminorms)

1. If $B$ satisfies the condition, then $B$ has no order unit.
1. If $B$ is separable and has no order unit, then $B$ satisfies the condition.
1. Suppose that there are a contractive lattice homomorphism $\Psi\colon B\to c_0$ and elements $z_1,z_2,\dots\in B_+$ with $\|z_k\|\leq1$
   such that the $k$-th coordinate of $\Psi z_k$ is $1$ for every $k$. Then $B$ satisfies the condition with $p_k(b)=|(\Psi b)_k|$, where
   $(\Psi b)_k$ is the $k$-th coordinate of $\Psi b$.
:::

:::{prf:proof}
(1) Suppose that $B$ has an order unit and satisfies the condition. By {prf:ref}`lem-positive-dual-tests`(2) and (1) $\gamma(B)>0$, and
there are $\beta>0$ and $u\in B_+$ with $\beta|b|\leq\|b\|u$ for all $b\in B$. So $p_k(b)\leq\beta^{-1}p_k(u)$ for $\|b\|\leq1$, and
$1\leq\beta^{-1}p_k(u)$ for all $k$. This contradicts $p_k(u)\to0$.

(2) By {prf:ref}`lem-positive-dual-tests`(4) there are positive functionals $f_k$ of norm $1$ on $B$ that converge weak* to $0$. Let
$p_k(b)=f_k(|b|)$. This is a seminorm, because $|b+b'|\leq|b|+|b'|$, and {eq}`eq-vanishing-seminorms` holds, because $|f_k(b)|\leq
f_k(|b|)\leq\|b\|$.

(3) Since $\Psi$ is a lattice homomorphism, $|(\Psi b)_k|=(\Psi|b|)_k$. So $p_k$ is a seminorm that is monotone in the modulus, and
$p_k(b)\leq\|\Psi b\|\leq\|b\|$. We have $p_k(z_k)=1$, and $p_k(b)\to0$ because $\Psi b\in c_0$.
:::

:::{prf:lemma} Adding summands without order units
:label: lem-moving-layers

Let $1\leq l\leq m$, let $\rho$ be a normalised absolute norm on $\mathbb{R}^m$, and let $A_1,\dots,A_m$ be Banach lattices different from
$\{0\}$ such that $A_i$ is separable and has no order unit for every $i>l$. Let $X=\bigl(\bigoplus_{i=1}^mA_i\bigr)_\rho$, let $H$ be the
set of all $x\in X$ with $x_i=0$ for $i>l$, and let $q_H\colon E_H\to H$ be a lattice quotient map. There are a Banach lattice $E$, which is
separable if $E_H$ is separable, and a lattice quotient map $q\colon E\to X$ with the following properties.

1. For every bounded linear map $S\colon X\to E$ with $qS=\mathrm{id}_X$ there is a bounded linear map $S_H\colon H\to E_H$ with
   $q_HS_H=\mathrm{id}_H$ such that

   $$
    \|S\|\,\rho(r)\geq\|S_Hh\|+\sum_{i=l+1}^mr_i
   $$ (eq-moving-root)

   for all $r\in[0,\infty)^m$ and all $h\in H$ with $\|h_i\|=r_i$ for $i\leq l$. If $S$ is positive or a lattice homomorphism, then so is
   $S_H$.
1. For every bounded linear map $S_H\colon H\to E_H$ with $q_HS_H=\mathrm{id}_H$ there is a bounded linear map $S\colon X\to E$ with
   $qS=\mathrm{id}_X$ and $\|Sx\|\leq\|S_H(x_1,\dots,x_l,0,\dots,0)\|+\sum_{i=l+1}^m\|x_i\|$ for $x\in X$. If $S_H$ is a lattice
   homomorphism, then so is $S$.
:::

:::{prf:proof}
By {prf:ref}`lem-positive-dual-tests`(2) $\gamma(A_i)=0$ for $i>l$. So for $\theta=1$ and $c_{l+1}=\dots=c_m=1$ the conditions
{eq}`eq-layered-root` and {eq}`eq-layered-steps` say that $\rho(r_1,\dots,r_l,0,\dots,0)\leq\rho(r)$ and $r_j\leq\rho(r)$. This is true by
{prf:ref}`prop-absolute-norm-rules`(1) and (2). The assertions are those of {prf:ref}`lem-layered-quotients` for these numbers.
:::

:::{prf:corollary} Sums with at most one order unit
:label: cor-sums-without-order-units

Let $d\geq0$ be an integer, and let $A_0,A_1,\dots,A_d$ be separable Banach lattices different from $\{0\}$. Suppose that $A_1,\dots,A_d$
have no order unit. Let $\rho$ be a normalised absolute norm on $\mathbb{R}^{d+1}$, whose coordinates are numbered from $0$ to $d$, and let
$X=\bigl(\bigoplus_{i=0}^dA_i\bigr)_\rho$ and

$$
 D=\rho^*(1,\dots,1)=\max\Bigl\{\sum_{i=0}^dt_i:t\in[0,\infty)^{d+1},\ \rho(t)\leq1\Bigr\}.
$$

1. There are a separable Banach lattice $E$ and a lattice quotient map $q\colon E\to X$ such that every bounded linear map $S\colon X\to E$
   with $qS=\mathrm{id}_X$ has norm $\|S\|>D$, while for every $\varepsilon>0$ there is a lattice homomorphism $S\colon X\to E$ with
   $qS=\mathrm{id}_X$ and $\|S\|\leq D+\varepsilon$.
1. If all $A_i$ are $1^+$-projective, then the admissible factors of $X$ are exactly the numbers $\lambda>D$, and so are its admissible
   factors for separable Banach lattices.

For the maximum norm $D=d+1$.
:::

:::{prf:proof}
(1) Choose $t\in[0,\infty)^{d+1}$ with $\rho(t)=1$ and $\sum_it_i=D$. If $t_0>0$, let $H$ be the summand $A_0$. If $t_0=0$, then $t_i>0$ for
some $i\geq1$. We number $A_1,\dots,A_d$ such that $t_1>0$, and we let $H$ be the sum of $A_0$ and $A_1$ with the restriction of $\rho$. In
both cases let $L\subseteq\{0,1\}$ be the set of the indices of the summands of $H$. Then $\rho(t|_L)=\sum_{i\in L}t_i>0$, because exactly
one of the numbers $t_i$ with $i\in L$ is not $0$. The summands with $i\notin L$ have no order unit. The Banach lattice $H$ is separable
({prf:ref}`prop-absolute-sum-rules`(5)). Let $q_H\colon c(H)\to H$ be the lattice quotient map $u\mapsto\lim_ku_k$ of
{prf:ref}`prop-factor-one`. The space $c(H)$ is separable, and we apply {prf:ref}`lem-moving-layers` to $q_H$ and get $q\colon E\to X$ with
$E$ separable.

Let $S$ be a bounded linear map with $qS=\mathrm{id}_X$, and let $S_H$ be the map in {prf:ref}`lem-moving-layers`(1). Choose $h\in H$ with
$\|h_i\|=t_i$ for $i\in L$. Then $\|h\|=\rho(t|_L)>0$, so $\|S_Hh\|>\|h\|$ by {prf:ref}`prop-factor-one`(1). With $r=t$ in
{eq}`eq-moving-root` we get

$$
 \|S\|\geq\|S_Hh\|+\sum_{i\notin L}t_i>\sum_{i=0}^dt_i=D .
$$

For $n\in\mathbb{N}$ let $S_H\colon H\to c(H)$ map $h$ to the sequence whose first $n$ terms are $0$ and whose other terms are $h$. This is
a lattice homomorphism with $q_HS_H=\mathrm{id}_H$ and $\|S_Hh\|=(1+2^{-n})\|h\|$. By {prf:ref}`lem-moving-layers`(2) there is a lattice
homomorphism $S\colon X\to E$ with $qS=\mathrm{id}_X$ such that for all $x\in X$, with $r_i=\|x_i\|$,

$$
 \|Sx\|\leq(1+2^{-n})\rho(r|_L)+\sum_{i\notin L}r_i\leq2^{-n}\rho(r)+\sum_{i=0}^dr_i\leq(2^{-n}+D)\|x\| ,
$$

because $\rho(r|_L)\leq\sum_{i\in L}r_i$. This proves (1).

(2) By {prf:ref}`lem-positive-dual-tests`(2) $\gamma(A_i)=0$ for $i\geq1$. So the ordered constant of $\rho$ and the list of the numbers
$\gamma(A_i)$ is $D$ by {prf:ref}`prop-ordered-constant-bounds`(4), and {prf:ref}`thm-finite-sums-constant`(2) gives the assertion.

The largest sum of the coordinates of $t\in[0,\infty)^{d+1}$ with $\max_it_i\leq1$ is $d+1$.
:::

For two summands and the maximum norm there is a simpler lattice quotient map, and it can be used for Banach lattices that are not
separable.

:::{prf:proposition} A quotient map onto a sum with the maximum norm
:label: prop-maximum-sum-seminorms

Let $A$ and $B$ be Banach lattices different from $\{0\}$, let $p_1,p_2,\dots$ be seminorms on $B$ as in {prf:ref}`lem-vanishing-seminorms`,
and let $c(A)$ be the vector lattice of the sequences in $A$ that converge in norm. Let $E=c(A)\times B$ with the coordinatewise order and
the norm

$$
 \|(u,b)\|=\max\Bigl\{\|b\|,\ \sup_{k\in\mathbb{N}}\bigl(\|u_k\|+p_k(b)\bigr)\Bigr\}+\sum_{k=1}^\infty2^{-k}\|u_k\| .
$$

1. $E$ is a Banach lattice, which is separable if $A$ and $B$ are separable, and $q(u,b)=(\lim_ku_k,b)$ defines a lattice quotient map
   $q\colon E\to A\oplus_\infty B$.
1. For $n\in\{0,1,2,\dots\}$ let $S_n(a,b)=(w^na,b)$, where $w^na$ is the sequence whose first $n$ terms are $0$ and whose other terms are
   $a$. Then $S_n\colon A\oplus_\infty B\to E$ is a lattice homomorphism with $qS_n=\mathrm{id}$ and $\|S_n\|=2+2^{-n}$.
1. $\|S\|>2$ for every bounded linear map $S\colon A\oplus_\infty B\to E$ with $qS=\mathrm{id}$.

In particular $A\oplus_\infty B$ is not $2$-projective. If $A$ and $B$ are separable, it is not $2$-projective for separable Banach
lattices.
:::

:::{prf:proof}
(1) Let $M(u,b)=\max\{\sup_k\|u_k\|,\|b\|\}$. With this norm $E$ is a Banach lattice ({prf:ref}`ex-banach-lattices`). The given function is
a sum and supremum of seminorms that are monotone in the modulus, and $M(u,b)\leq\|(u,b)\|\leq3M(u,b)$, since $p_k(b)\leq\|b\|$. So $E$ is a
Banach lattice with the given norm. If $A$ is separable, then so is $c(A)$ by {prf:ref}`prop-factor-one`, so $E$ is separable if $A$ and $B$
are.

The map $q$ is a contractive lattice homomorphism. Let $a\in A$ and $b\in B$ with $\max\{\|a\|,\|b\|\}<1$. Then $q(w^na,b)=(a,b)$, and

$$
 \|(w^na,b)\|\leq\max\Bigl\{\|b\|,\ \|a\|+\sup_{k>n}p_k(b)\Bigr\}+2^{-n}\|a\| .
$$ (eq-maximum-sum-sections)

For $n\to\infty$ the right-hand side converges to $\max\{\|b\|,\|a\|\}<1$. So $q$ maps the open unit ball of $E$ onto that of
$A\oplus_\infty B$.

(2) It is clear that $S_n$ is a lattice homomorphism with $qS_n=\mathrm{id}$, and $\|S_n\|\leq2+2^{-n}$ by {eq}`eq-maximum-sum-sections`.
Let $a\in A$ with $\|a\|=1$. For $b\in B$ with $\|b\|\leq1$ we have $\|S_n(a,b)\|\geq\|a\|+p_{n+1}(b)+2^{-n}\|a\|$, and the supremum of the
right-hand side over these $b$ is $2+2^{-n}$.

(3) Let $a\in A$ with $\|a\|=1$. Then $S(a,0)=(u,0)$ with $u\in c(A)$ and $\lim_ku_k=a$. In particular $u\neq0$. Let $k\in\mathbb{N}$, and
let $b\in B$ with $\|b\|\leq1$. Then $S(a,\pm b)=(y^\pm,\pm b)$ with $y^\pm\in c(A)$, and $u=\frac12(y^++y^-)$ by linearity. Since $\|(a,\pm
b)\|=1$, we get

$$
 \begin{aligned}
 \|S\|&\geq\frac12\bigl(\|S(a,b)\|+\|S(a,-b)\|\bigr)
 \geq\frac12\sum_{\pm}\Bigl(\|y^\pm_k\|+p_k(b)+\sum_{i=1}^\infty2^{-i}\|y^\pm_i\|\Bigr)\\
 &\geq\|u_k\|+p_k(b)+\sum_{i=1}^\infty2^{-i}\|u_i\| .
 \end{aligned}
$$

The supremum over $b$ and the limit for $k\to\infty$ give $\|S\|\geq2+\sum_i2^{-i}\|u_i\|>2$.

The identity map of $A\oplus_\infty B$ has norm $1$, and by (3) it has no lift along $q$ of norm at most $2$. Together with (1) this proves
the last statements.
:::

:::{prf:corollary} Admissible factors for the maximum norm
:label: cor-maximum-sums-separable

1. Let $A$ and $B$ be Banach lattices different from $\{0\}$. Suppose that $B$ is separable and has no order unit, or that there are $\Psi$
   and $z_k$ as in {prf:ref}`lem-vanishing-seminorms`(3). Then $A\oplus_\infty B$ is not $2$-projective. If $A$ and $B$ are separable, it is
   not $2$-projective for separable Banach lattices.
1. Let $A$ and $B$ be separable $1^+$-projective Banach lattices different from $\{0\}$. The admissible factors of $A\oplus_\infty B$ are
   exactly the numbers $\lambda>2-\min\{\gamma(A),\gamma(B)\}$. So they are exactly the numbers $\lambda>2$ if and only if $A$ or $B$ has no
   order unit.
1. Let $A_1,\dots,A_m$ be separable $1^+$-projective Banach lattices different from $\{0\}$, where $m\in\mathbb{N}$, of which at most one
   has an order unit. The admissible factors of their sum with the maximum norm are exactly the numbers $\lambda>m$.

In (2) and (3) the admissible factors for separable Banach lattices are the same numbers.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-vanishing-seminorms`(2) and (3) there are seminorms on $B$ as in {prf:ref}`prop-maximum-sum-seminorms`, and this
proposition gives the assertions.

(2) The first statement is the case $m=2$, $p=\infty$ of {prf:ref}`cor-finite-lp-sums`. By {prf:ref}`lem-positive-dual-tests`(2) the minimum
is $0$ if and only if $A$ or $B$ has no order unit.

(3) This is {prf:ref}`cor-sums-without-order-units`(2) for the maximum norm.
:::

In (3) the summands with order units can sometimes be put together. If $K_1$ and $K_2$ are non-empty compact metrisable absolute
neighbourhood retracts, then $C(K_1)\oplus_\infty C(K_2)$ is $1^+$-projective, as explained after {prf:ref}`thm-finite-sums-constant`. So by
(2) the admissible factors of $\ell^1\oplus_\infty C(K_1)\oplus_\infty C(K_2)$ are exactly the numbers $\lambda>2$, although there are three
summands.

The proof that $A\oplus_\infty A'$ is not semiprojective in {prf:ref}`thm-maximum-sums` uses a lattice homomorphism $\varphi\colon
A\to\mathbb{R}$ and a lattice quotient map onto $\mathbb{R}\oplus_\infty c_0$, for which there are lifts of norm at most $2$. If the norm of
its domain is enlarged by a weighted sum, as in {prf:ref}`prop-maximum-sum-seminorms`, this method excludes the factor $2$ too, provided
that $\varphi$ has norm $1$ and attains it. The next example shows this, and also that the last condition cannot be omitted.

:::{prf:example} Characters that attain their norm
:label: ex-character-norm-attained

Let $A$ and $B$ be Banach lattices, let $\chi\colon A\to\mathbb{R}$ be a lattice homomorphism of norm $1$, let $\Psi\colon B\to c_0$ be a
contractive lattice homomorphism, and let $z_1,z_2,\dots\in B_+$ with $\|z_k\|\leq1$ such that the $k$-th coordinate of $\Psi z_k$ is $1$.
By {prf:ref}`lem-vanishing-seminorms`(3), applied to $c_0$ with the identity map and the unit vectors, {prf:ref}`prop-maximum-sum-seminorms`
can be used for $\mathbb{R}\oplus_\infty c_0$ with the seminorms $v\mapsto|v_k|$. It gives the Banach lattice $G=c\times c_0$ with the norm

$$
 \|(u,v)\|_G=\sup_{k\in\mathbb{N}}(|u_k|+|v_k|)+\sum_{k=1}^\infty2^{-k}|u_k|
$$

and the lattice quotient map $q\colon G\to\mathbb{R}\oplus_\infty c_0$, $q(u,v)=(\lim_ku_k,v)$; the term $\|v\|_\infty$ in the maximum can
be omitted. Let $T\colon A\oplus_\infty B\to\mathbb{R}\oplus_\infty c_0$ be the contractive lattice homomorphism $T(a,b)=(\chi(a),\Psi b)$.

(1) *Suppose that $\chi(a)=1$ for some $a\in A_+$ with $\|a\|=1$. Then $\|S\|>2$ for every bounded linear map $S\colon A\oplus_\infty B\to
G$ with $qS=T$.* Let $S(a,0)=(u,0)$. Then $\lim_ku_k=1$. We have $S(a,\pm z_k)=(y^\pm,\pm\Psi z_k)$ with $u=\frac12(y^++y^-)$, and $\|(a,\pm
z_k)\|=1$. As in the proof of {prf:ref}`prop-maximum-sum-seminorms`(3) we get $\|S\|\geq|u_k|+1+\sum_i2^{-i}|u_i|$, and for $k\to\infty$
this gives $\|S\|\geq2+\sum_i2^{-i}|u_i|>2$.

(2) *This can fail if $\chi$ does not attain its norm.* Let $A$ be the space $c$ of convergent sequences with the norm
$\|a\|_A=\|a\|_\infty+\sum_k2^{-k}|a_k|$, let $\chi(a)=\lim_ka_k$, let $B=\ell^1$, let $\Psi$ be the inclusion of $\ell^1$ in $c_0$, and let
$z_k=e_k$. Then $\chi(a)\leq\|a\|_\infty<\|a\|_A$ for $a\in A_+$ with $a\neq0$. For the sequence $w^n$ whose first $n$ terms are $0$ and
whose other terms are $1$ we have $\chi(w^n)=1$ and $\|w^n\|_A=1+2^{-n}$, so $\|\chi\|=1$. The lattice homomorphism $S(a,x)=(a,x)$ satisfies
$qS=T$ and

$$
 \|S(a,x)\|_G\leq\|a\|_\infty+\|x\|_\infty+\sum_{k=1}^\infty2^{-k}|a_k|\leq\|a\|_A+\|x\|_1\leq2\max\{\|a\|_A,\|x\|_1\},
$$

with equality throughout if $a$ is the constant sequence $\frac12$ and $x=e_1$. So $\|S\|=2$. Nevertheless $A\oplus_\infty\ell^1$ is not
$2$-projective for separable Banach lattices, by {prf:ref}`prop-maximum-sum-seminorms` with the seminorms $x\mapsto|x_k|$ on $\ell^1$; the
space $A$ is separable, since its norm is equivalent to $\|\cdot\|_\infty$.
:::

(sec-finite-sums-ell-one)=
## Finite sums of $\ell^1$-spaces

:::{prf:theorem} Finite sums of $\ell^1$-spaces
:label: thm-finite-sums-ell-one

Let $m\in\mathbb{N}$, let $I_1,\dots,I_m$ be non-empty sets, let $\rho$ be a normalised absolute norm on $\mathbb{R}^m$, and let
$X=\bigl(\bigoplus_{i=1}^m\ell^1(I_i)\bigr)_\rho$. Let $F$ be the set of the $i$ for which $I_i$ is finite, and let

$$
 D=\max\Bigl\{\rho(t|_F)+\sum_{i\notin F}t_i:t\in[0,\infty)^m,\ \rho(t)\leq1\Bigr\}.
$$ (eq-finite-sums-ell-one-constant)

1. The admissible factors of $X$ for separable Banach lattices are exactly the numbers $\lambda>D$.
1. If all $I_i$ are countable, then the admissible factors of $X$ are exactly the numbers $\lambda>D$. If some $I_i$ is uncountable, then
   $X$ has no admissible factor.
1. There are Banach lattices $E$ and $X_0$, where $E$ is separable, a lattice quotient map $q\colon E\to X_0$, and a lattice homomorphism
   $T\colon X\to X_0$ of norm $1$ such that $\|S\|>D$ for every bounded linear map $S\colon X\to E$ with $qS=T$.
1. The following are equivalent: $X$ is semiprojective; $X$ is $\ell$-open; $X$ is $\ell$-closed; $D=1$; $\rho(t)=\rho(t|_F)+\sum_{i\notin
   F}t_i$ for all $t\in[0,\infty)^m$.
:::

:::{prf:proof}
For $t=e_1$ we see that $D\geq1$.

*All $\lambda>D$ are admissible for separable Banach lattices.* Let $H$ be the sum of the spaces $\ell^1(I_i)$ with $i\in F$ for the
restriction of $\rho$, and let $Y=H\oplus_1\bigl(\bigoplus_{i\notin F}\ell^1(I_i)\bigr)_{\ell^1}$, where a summand with an empty set of
indices is omitted. The space $H$ is finite-dimensional, so it is semiprojective by {prf:ref}`cor-finite-dimensional-projective` and
{prf:ref}`thm-semiprojective-characterisation`. The spaces $\ell^1(I_i)$ are semiprojective by {prf:ref}`cor-ell-one-index-set`. So $Y$ is
semiprojective by {prf:ref}`thm-ell-one-sums`(2), and it is $1^+$-projective for separable Banach lattices by
{prf:ref}`thm-semiprojective-characterisation`. Let $U\colon X\to Y$ be the lattice isomorphism that only groups the coordinates. For $x\in
X$ and $t_i=\|x_i\|$ we have

$$
 \|x\|=\rho(t)\leq\rho(t|_F)+\sum_{i\notin F}t_i=\|Ux\|\leq D\rho(t)=D\|x\| .
$$

Let $\lambda>D$. Then $\lambda/D$ is an admissible factor of $Y$ for separable Banach lattices, and by {prf:ref}`lem-projective-retract`,
applied to $U$ and $U^{-1}$, $\lambda$ is one of $X$.

*The lifting problem in (3).* Let $J_i=I_i$ for $i\in F$, and let $J_i$ be a countably infinite subset of $I_i$ for $i\notin F$. Let
$X_0=\bigl(\bigoplus_{i=1}^m\ell^1(J_i)\bigr)_\rho$, let $T\colon X\to X_0$ be the restriction of the families to the sets $J_i$, and let
$J\colon X_0\to X$ be the extension by $0$. These are contractive lattice homomorphisms with $TJ=\mathrm{id}$, and $\|T\|=1$. The Banach
lattices $\ell^1(J_i)$ are separable. By {prf:ref}`prop-positive-dual-constant-sums` $\gamma(\ell^1(J_i))$ is $1$ for $i\in F$, by part (1),
and $0$ for $i\notin F$, by part (6), because $\ell^1(J_i)$ is the absolute sum of copies of $\mathbb{R}$ for the $\ell^1$-norm. So by
{prf:ref}`prop-ordered-constant-bounds`(4) the ordered constant of $\rho$ and these numbers is $D$. By
{prf:ref}`thm-finite-sums-constant`(1) there are a separable Banach lattice $E$ and a lattice quotient map $q\colon E\to X_0$ such that all
bounded linear maps $S_0\colon X_0\to E$ with $qS_0=\mathrm{id}$ satisfy $\|S_0\|>D$. If $S\colon X\to E$ is a bounded linear map with
$qS=T$, then $qSJ=\mathrm{id}$, so $\|S\|\geq\|SJ\|>D$. This proves (3). Together with the preceding paragraph it proves (1).

(2) An admissible factor of $X$ is one for separable Banach lattices, so it is greater than $D$ by (1). If all $I_i$ are countable, then $X$
is separable, and by {prf:ref}`lem-separable-quotient`(3) all $\lambda>D$ are admissible. If $I_i$ is uncountable, the unit vectors of
$\ell^1(I_i)$ give an uncountable family of pairwise disjoint nonzero elements of $X$. So $X$ is not $\infty$-projective by
{prf:ref}`prop-projective-disjoint-families`.

(4) For $t\in[0,\infty)^m$ we have $\rho(t)\leq\rho(t|_F)+\sum_{i\notin F}t_i\leq D\rho(t)$. So $D=1$ if and only if
$\rho(t)=\rho(t|_F)+\sum_{i\notin F}t_i$ for all these $t$. By (1) $D=1$ if and only if $X$ is $1^+$-projective for separable Banach
lattices. By {prf:ref}`thm-semiprojective-characterisation` this is equivalent to the semiprojectivity of $X$ and to the property that $X$
is $\ell$-open, and it implies that $X$ is $\ell$-closed.

It remains to show that $X$ is not $\ell$-closed if $D>1$. Let $T$, $q\colon E\to X_0$, and $J_i$ be as above. For $i\in F$ and
$n\in\mathbb{N}$ let $J_i^n=J_i$, and for $i\notin F$ let $J_i^1\subseteq J_i^2\subseteq\cdots$ be finite sets with union $J_i$. Let
$Q_n\colon X_0\to X_0$ be the map that restricts the families to the sets $J_i^n$ and extends them by $0$. This is a contractive lattice
homomorphism, and $\|x-Q_nx\|\leq\sum_i\|x_i-(Q_nx)_i\|\to0$ for every $x\in X_0$. So the contractive lattice homomorphisms $Q_nT$ converge
pointwise in norm to $T$. The range $Z_n$ of $Q_n$ is a vector sublattice of $X_0$ of finite dimension
({prf:ref}`prop-lattice-homomorphisms`). By {prf:ref}`cor-finite-dimensional-projective` the inclusion $Z_n\to X_0$ has, for every
$\varepsilon>0$, a lift $S_{n,\varepsilon}\colon Z_n\to E$ along $q$ of norm at most $1+\varepsilon$, and $S_{n,\varepsilon}Q_nT$ is a lift
of $Q_nT$ of norm at most $1+\varepsilon$. So $Q_nT$ is $1^+$-liftable along $q$. But $T$ is not $1^+$-liftable, because all its lifts have
norm greater than $D>1$. Hence $X$ is not $\ell$-closed.
:::

:::{prf:corollary} Sums of $\ell^1$-spaces with the $\ell^p$-norm
:label: cor-finite-sums-ell-one-p

Let $1\leq p\leq\infty$, and let $X$ be the sum of $\ell^1(I_1),\dots,\ell^1(I_m)$ with the norm $\|\cdot\|_p$ on $\mathbb{R}^m$, where
$m\in\mathbb{N}$ and the sets $I_i$ are not empty. Let $r$ be the number of the infinite sets among them, increased by $1$ if at least one
of them is finite. The admissible factors of $X$ for separable Banach lattices are exactly the numbers

$$
 \lambda>r^{1-1/p},
$$

where $1/\infty=0$. In particular, for non-empty sets $I$ and $J$ the admissible factors of $\ell^1(I)\oplus_\infty\ell^1(J)$ for separable
Banach lattices are the numbers $\lambda>2$ if $I$ or $J$ is infinite, and the numbers $\lambda>1$ if $I$ and $J$ are finite.
:::

:::{prf:proof}
Let $F$ be as in {prf:ref}`thm-finite-sums-ell-one` and $t\in[0,\infty)^m$. If $s\in[0,\infty)^r$ has as its coordinates the $t_i$ with
$i\notin F$ and, if $F\neq\emptyset$, the number $\|t|_F\|_p$, then $\|s\|_p=\|t\|_p$, and the number to be maximised in
{eq}`eq-finite-sums-ell-one-constant` is $\sum_ks_k$. All $s\in[0,\infty)^r$ occur. By {prf:ref}`thm-hoelder-sums`, and trivially for
$p\in\{1,\infty\}$, $\sum_ks_k\leq r^{1-1/p}\|s\|_p$, with equality if all $s_k$ are equal. So $D=r^{1-1/p}$.
:::

(sec-finite-sums-stages)=
## Increasing sequences of ideals

Semiprojectivity is defined with the quotients of a Banach lattice by the ideals of an increasing sequence. For a finite sum there is one
such sequence for which the ordered constant is a strict lower bound for the norms of the lifts to all of these quotients.

:::{prf:proposition} Lifts to the quotients by an increasing sequence of ideals
:label: prop-stage-obstruction

Let $A_1,\dots,A_m$ be separable Banach lattices different from $\{0\}$, where $m\in\mathbb{N}$, let $\rho$ be a normalised absolute norm on
$\mathbb{R}^m$, and let $X=\bigl(\bigoplus_{i=1}^mA_i\bigr)_\rho$ and $D=D_{\mathrm{ord}}\bigl(\rho,(\gamma(A_1),\dots,\gamma(A_m))\bigr)$.
There are a separable Banach lattice $B$, closed ideals $I_1\subseteq I_2\subseteq\cdots$ of $B$, and an isometric lattice isomorphism $V$
of $X$ onto $B/I$, where $I$ is the closure of $\bigcup_nI_n$, with the following property. Let $\pi_n\colon B/I_n\to B/I$ be the canonical
map. For every $n\in\mathbb{N}$ every bounded linear map $S\colon X\to B/I_n$ with $\pi_nS=V$ has norm $\|S\|>D$. If all $A_i$ are
$1^+$-projective, then for every $n$ the infimum of the norms of the lattice homomorphisms $S\colon X\to B/I_n$ with $\pi_nS=V$ is $D$.
:::

:::{prf:proof}
Let $q\colon E\to X$ be the lattice quotient map of {prf:ref}`thm-finite-sums-constant`(1). By {prf:ref}`prop-quotient-tower` there are $B$,
$I_n$, $I$, $\pi_n$, and $V$ as described and contractive lattice homomorphisms $p_n\colon B/I_n\to E$ with $Vqp_n=\pi_n$. If $S\colon X\to
B/I_n$ is a bounded linear map with $\pi_nS=V$, then $Vqp_nS=V$, and $qp_nS=\mathrm{id}_X$ because $V$ is injective. So
$\|S\|\geq\|p_nS\|>D$.

The canonical maps of $B$ onto $B/I_n$ and onto $B/I$ map the open unit ball onto the open unit ball, and they are lattice homomorphisms
({prf:ref}`prop-lattice-quotients`). So $\pi_n$ is a lattice quotient map. If all $A_i$ are $1^+$-projective, then every $\lambda>D$ is an
admissible factor of $X$ by {prf:ref}`thm-finite-sums-constant`(2), and $V$ has a lift along $\pi_n$ of norm at most $\lambda\|V\|=\lambda$.
:::

So for $D>1$ the map $V$ and this sequence of ideals show directly that $X$ does not satisfy the condition in
{prf:ref}`def-semiprojective-banach-lattice`(1).

% history

De Pagter and Wickstead proved in 2015, in the paper in which they introduced projective Banach lattices, that every finite-dimensional
Banach lattice is $1^+$-projective (Theorem 11.1 of {cite}`DePagterWickstead2015`), and that countable $\ell^1$-sums of $1^+$-projective
Banach lattices with quasi-interior points are $1^+$-projective (Theorem 11.11 of {cite}`DePagterWickstead2015`). Among their open problems
is a question of Buskes, whether the sum, with the maximum norm, of finitely many $1^+$-projective Banach lattices with quasi-interior
points is $1^+$-projective (Question 12.13 of {cite}`DePagterWickstead2015`). Two preprints of 2026 show that
$\ell^1\oplus_\infty\mathbb{R}$ is not semiprojective, which gives a negative answer (Corollary 6.11 of {cite}`KaniaNiwinski2026`), (Theorem
5.2 of {cite}`LupiniSemiprojectivity2026`); see {prf:ref}`cor-ell-one-maximum-sum`.

Kania and Niwiński proved more generally that $A\oplus_\infty B$ is not semiprojective if there is a nonzero lattice homomorphism
$A\to\mathbb{R}$ and if $B$ has a map $\Psi$ and elements as in {prf:ref}`lem-vanishing-seminorms`(3) (Theorem 6.9 of
{cite}`KaniaNiwinski2026`). They deduce that, for separable Banach lattices $A$ and $B$ different from $\{0\}$ such that the norm of $B$ is
order continuous, $A\oplus_\infty B$ can only be semiprojective if $B$ has finite dimension (Corollary 6.10 of {cite}`KaniaNiwinski2026`).
Their preprint also contains the argument with maps of finite rank by which {prf:ref}`thm-finite-sums-ell-one`(4) treats $\ell$-closed sums
(Proposition 7.5 of {cite}`KaniaNiwinski2026`).

The constants on this page come from a preprint of Lupini of 2026 on absolute sums, which is on Zenodo {cite:p}`LupiniAbsoluteSums2026`. It
determines first the admissible factors of finite sums of spaces $\ell^1(I)$ (Theorem 4.1 and Corollary 4.2 of
{cite}`LupiniAbsoluteSums2026`) and of sums in which at most one summand has an order unit (Proposition 6.1 and Corollary 6.3 of
{cite}`LupiniAbsoluteSums2026`). It then introduces the positive dual constant and proves {prf:ref}`thm-finite-sums-constant` (Theorem 7.4
of {cite}`LupiniAbsoluteSums2026`) and its consequences for two summands, for semiprojective sums, and for $\ell^p$-sums (Theorems 7.6 and
7.7, Example 7.8, and Corollary 7.10 of {cite}`LupiniAbsoluteSums2026`). The quotient map in {prf:ref}`prop-maximum-sum-seminorms` and the
remarks on characters in {prf:ref}`ex-character-norm-attained` are also from this preprint (Proposition 6.2 and Remark 6.4 of
{cite}`LupiniAbsoluteSums2026`). None of the preprints named here has been refereed.

The order of the arguments on this page is different from that of the preprint. The general theorem comes first, and the results on
$\ell^1$-spaces and on summands without order units are deduced from it. {prf:ref}`lem-layered-quotients` combines two constructions of the
preprint (Theorem 7.4 and Lemma 7.9 of {cite}`LupiniAbsoluteSums2026`), and the characterisation of the value $1$ of the ordered constant in
{prf:ref}`prop-ordered-constant-bounds`(5) is separated from the theorem on semiprojective sums. The preprint has the statement of
{prf:ref}`prop-stage-obstruction` for sums of spaces $\ell^1(I)$, with an explicit sequence of ideals (Section 4.1 of
{cite}`LupiniAbsoluteSums2026`); for the other finite sums it is derived here from {prf:ref}`prop-quotient-tower`.
