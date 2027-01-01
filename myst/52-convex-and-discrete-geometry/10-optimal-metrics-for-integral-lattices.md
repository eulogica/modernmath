(sec-optimal-metrics-integral-lattices)=
# Optimal metrics for integral lattices

An optimal metric for a lattice of integer vectors is a linear change of the Euclidean metric that makes the least normalised determinant of
the subgroups of the lattice as large as possible, while the coordinate vectors keep a length of at most one. Here the determinant of a
subgroup of rank $k\ge1$ is normalised by its $k$th root. The largest value, the optimised determinant, controls the homomorphisms from the
lattice to the circle group: such a homomorphism is given by the inner product with a real vector taken modulo the integers, and the least
size of this vector in the maximum norm is bounded by the reciprocal of this determinant, up to a logarithmic factor that cannot be removed.

For example, let $b=(1,1,\dots,1)\in\mathbb{Z}^m$ and $L=\mathbb{Z}b$. Every homomorphism $\chi\colon L\to\mathbb{R}/\mathbb{Z}$ is
represented by a vector with all coordinates in $[-\frac1{2m},\frac1{2m}]$, and for $\chi(b)=\frac12+\mathbb{Z}$ by no smaller one
({prf:ref}`ex-character-radius-examples`(2)). The least normalised determinant of $L$ is the length $\sqrt m$ of $b$, and the bound
$\pi/\sqrt m$ that it gives ({prf:ref}`thm-character-radius-determinant`) is too large by a factor of the order $\sqrt m$. The linear map
$T$ of $\mathbb{R}^m$ that sends every $e_i$ to $e_1$ has columns of length one, and $Tb=me_1$; no linear map with columns of length at most
one makes $Tb$ longer, since $|Tb|\le\sum_i|Te_i|$. The optimised determinant of $L$ is therefore $m$, and
{prf:ref}`thm-optimised-metric-radius` gives a bound of the order $\sqrt{\log(2m)}/m$.

This page contains, as its main results, the bound $\mu(L)\le73\sqrt{\log(2D)}/D$ for the character radius of an integral lattice $L$ in
terms of its optimised determinant $D=D_*(L)$ ({prf:ref}`thm-optimised-metric-radius`), which rests on a covering theorem and on the
Gaussian concentration inequality, both stated in ModernMath without proof ({prf:ref}`thm-lattice-covering-energy` and
{prf:ref}`lem-gaussian-concentration`); its consequence that one rotation, or one rotation with a phase shift, approximates arbitrary phases
on a finite set of integers with an error of the order $\sqrt{\xi\log(2/\xi)}$, where the deficit $\xi$ measures how far the real-part
constant, or the Sidon constant, of the set is from $1$ ({prf:ref}`cor-rotations-optimised-metric`); the proof that both orders are optimal
({prf:ref}`ex-dyadic-tree-lattice` and {prf:ref}`prop-optimised-metric-sharp`); and probability measures with mean zero on the representing
vectors of a character, with a bound of the same order for the maximum norm, and with exponential moments on the scale $1/D$ for every
coordinate ({prf:ref}`thm-law-on-representatives`), and in every direction on a scale that depends on the metric
({prf:ref}`thm-centred-law-optimised-metric`).

It also contains the definition of the optimised determinant ({prf:ref}`def-optimised-determinant`); the existence of a metric with bounded
distortion that comes within the factor $\mathrm{e}$ of it ({prf:ref}`lem-truncated-metric`); a smooth density on a polytope with small
directional Fisher information, obtained by averaging nearest-point projections of Gaussian vectors ({prf:ref}`lem-clipped-gaussian`); and
the construction of a single representing vector with bounded weighted exponential moments and on one side of a hyperplane
({prf:ref}`lem-weighted-representatives`).

**Conventions.** We write $\mathbb{T}=\mathbb{R}/\mathbb{Z}$, $\|t\|$ for the distance of $t\in\mathbb{T}$ from $0$, $e(t)=\exp(2\pi it)$
for $t$ in $\mathbb{R}$ or $\mathbb{T}$, and $q$ for the canonical maps $\mathbb{R}^I\to\mathbb{T}^I$. The space $\mathbb{R}^m$ carries the
standard inner product $\langle x,y\rangle$, the Euclidean norm $|x|$, and the norm $|x|_\infty=\max_i|x_i|$; $e_1,\dots,e_m$ is the
standard basis, and matrices are identified with linear maps. For a matrix $X$ let $\|X\|$ be its operator norm for the Euclidean norms and
$\|X\|_{\mathrm{HS}}$ its Hilbert–Schmidt norm, the square root of the sum of the squares of its entries; singular values
$\sigma_1(X)\ge\sigma_2(X)\ge\dots$ are those of {prf:ref}`def-finite-dimensional-singular-values`. For real symmetric matrices, $C\preceq
C'$ means that $\langle x,Cx\rangle\le\langle x,C'x\rangle$ for all $x$, and $I$ is the identity matrix. Lattices, their determinants, the
least normalised determinant $R(M)$ (with $R(\{0\})=\infty$), the support $\operatorname{supp}G$ of a subgroup $G$ of $\mathbb{Z}^m$, and
the relation lattices $L(F)$ and $L^+(F)$ of a finite set $F$ of integers are those of {prf:ref}`def-determinant-of-a-subgroup` and
{prf:ref}`def-least-normalised-determinant`. Characters of a lattice, representing vectors, and the character radius $\mu(M)$ are those of
{prf:ref}`def-characters-of-a-lattice-radius`; the deficits $\eta(F)$ and $\xi(F)$ are those of {prf:ref}`def-sidon-deficits`. A function is
*smooth* if it has continuous partial derivatives of all orders, $\partial_vf=\langle v,\nabla f\rangle$ is the derivative in the direction
$v$, and gradients of Lipschitz functions are taken at the points of differentiability. The standard Gaussian measure on $\mathbb{R}^m$ is
$\gamma_m$ ({prf:ref}`def-standard-gaussian-measure`), and $\varphi(s)=(2\pi)^{-1/2}e^{-s^2/2}$ is its density for $m=1$. The logarithm is
the natural one, with base $\mathrm{e}$.

(sec-optimised-determinant)=
## The optimised determinant

:::{prf:definition} Optimised determinant
:label: def-optimised-determinant

Let $m\ge1$, let $L\neq\{0\}$ be a subgroup of $\mathbb{Z}^m$, and let $\mathcal{T}_m$ be the set of the real $m\times m$ matrices $T$ with
$|Te_i|\le1$ for $1\le i\le m$. For $T\in\mathcal{T}_m$ let $\rho_L(T)=R(TL)$ if $T$ is injective on $\operatorname{span}L$, and
$\rho_L(T)=0$ otherwise. The *optimised determinant* of $L$ is the number

$$
D_*(L)=\max_{T\in\mathcal{T}_m}\rho_L(T).
$$

The maximum exists, and $1\le R(L)\le D_*(L)\le|x|_1$ for every $x\in L\setminus\{0\}$, where $|x|_1=\sum_i|x_i|$. Indeed, $L$ is a lattice
({prf:ref}`prop-subgroups-of-a-lattice`(2)), and if $T$ is injective on $\operatorname{span}L$, then $TL$ is a lattice whose nonzero
subgroups are the groups $TN$ with $N\le L$ and $N\neq\{0\}$ ({prf:ref}`prop-determinant-of-a-subgroup`(3)). For such $N$, with a basis
matrix $X$ of $k=\operatorname{rank}N$ columns, let $\phi_N(T)=\det(X^{\mathsf T}T^{\mathsf T}TX)^{1/(2k)}$, a continuous function of $T$
that does not depend on the basis and is equal to $(\det TN)^{1/k}$ if $T$ is injective on $\operatorname{span}N$. If $T$ is not injective
on $\operatorname{span}L$, then $\phi_L(T)=0$. So $\rho_L$ is the infimum of the continuous functions $\phi_N$, and it is upper
semicontinuous. The set $\mathcal{T}_m$ is closed and bounded, hence compact ({prf:ref}`thm-heine-borel`), and $-\rho_L$ attains its least
value on it ({prf:ref}`thm-semicontinuous-minimum`). The identity belongs to $\mathcal{T}_m$, and $\rho_L(I)=R(L)\ge1$
({prf:ref}`prop-least-normalised-determinant`(1)). Finally $\rho_L(T)\le\phi_{\mathbb{Z}x}(T)=|Tx|\le\sum_i|x_i||Te_i|\le|x|_1$.
:::

If $T\in\mathcal{T}_m$ and $\rho_L(T)=D_*(L)$, then $T$ is injective on $\operatorname{span}L$, since $D_*(L)\ge1>0$. For a lattice of rank
one the last inequality of the definition is attained at a generator: $D_*(\mathbb{Z}b)=|b|_1$ for every nonzero $b\in\mathbb{Z}^m$, since
the map $T$ with $Te_i=e_1$ for $b_i\ge0$ and $Te_i=-e_1$ for $b_i<0$ has $Tb=|b|_1e_1$.

:::{prf:lemma} A metric of bounded distortion
:label: lem-truncated-metric

Let $m\ge1$, let $L\neq\{0\}$ be a subgroup of $\mathbb{Z}^m$, let $D=D_*(L)$, and let $B=(2D)^8$. There is a real symmetric $m\times m$
matrix $A$ with

$$
I\preceq A^2\preceq B^2I,\qquad(A^2)_{ii}\le2\quad(1\le i\le m),\qquad R(AL)\ge\frac D{\mathrm{e}} .
$$

For such a matrix, $|x|\le|Ax|\le B|x|$ for all $x\in\mathbb{R}^m$, $\|A^{-1}\|\le1$, and $|Ae_i|\le\sqrt2$ for all $i$.
:::

:::{prf:proof}
The last sentence holds because $|Ax|^2=\langle x,A^2x\rangle$ and $|Ae_i|^2=(A^2)_{ii}$. We write $b=2D$, so that $b\ge2$ and $B=b^8$. The
singular values of {prf:ref}`def-finite-dimensional-singular-values` are those of the theorems that we use for them
({prf:ref}`cor-singular-values-eigenvalues`(1)).

*Step 1: an optimal metric.* Let $\mathcal{C}$ be the set of the real symmetric $m\times m$ matrices $C$ with $I\preceq C\preceq B^2I$ and
$C_{ii}\le2$ for all $i$. It is convex, closed, and bounded, hence compact ({prf:ref}`thm-heine-borel`), and it contains $I$. For
$C\in\mathcal{C}$ let $A_C=C^{1/2}$ be its square root ({prf:ref}`thm-square-root-of-a-positive-semidefinite-matrix`), so that
$|x|\le|A_Cx|\le B|x|$. For a subgroup $N\neq\{0\}$ of $L$ with a basis matrix $X$ of $k$ columns, $\det A_CN=\det(X^{\mathsf T}CX)^{1/2}$
and $\det A_CN\ge\det N$ ({prf:ref}`prop-determinant-of-a-subgroup`(3)). Fix $x_0\in L\setminus\{0\}$ and let $\rho_0=B|x_0|$. Let
$\mathcal{N}$ be the finite set ({prf:ref}`prop-finitely-many-subgroups`) of the subgroups $N\neq\{0\}$ of $L$ with $\det
N\le\max(1,\rho_0)^{\operatorname{rank}L}$. For every $C\in\mathcal{C}$ we have $R(A_CL)\le|A_Cx_0|\le\rho_0$, and a subgroup $N$ with
$(\det A_CN)^{1/k}\le\rho_0$ lies in $\mathcal{N}$. Hence

$$
R(A_CL)=\min_{N\in\mathcal{N}}\det(X_N^{\mathsf T}CX_N)^{1/(2\operatorname{rank}N)}
$$

is a continuous function of $C\in\mathcal{C}$, and it attains its maximum $u$ at some $C\in\mathcal{C}$. Let $A=A_C$. Then $A$ has the
properties of the lemma if $u\ge D/\mathrm{e}$. Note that $u\ge R(L)\ge1$, since $I\in\mathcal{C}$. We suppose that $u<D/\mathrm{e}$, and we
derive a contradiction in Steps 2 to 6.

*Step 2: tight subgroups.* A subgroup $H$ of $L$ is *tight* if $\det AH=u^{\operatorname{rank}H}$; so $\{0\}$ is tight. Since $R(AL)=u$, the
tight subgroups $H$ are those for which $AH$ is a minimiser of the lattice $AL$ for $u$ in the sense of
{prf:ref}`lem-minimal-normalised-determinant`, and there is a tight $H\neq\{0\}$ (item (1) of that lemma). For a tight $H$ let
$W_H=\operatorname{span}AH=A\operatorname{span}H$ and let $P_H$ be the orthogonal projection onto $W_H$. By
{prf:ref}`cor-minimisers-sums-intersections`(1) and {prf:ref}`prop-determinants-of-sums-and-intersections`(1), sums and intersections of
tight subgroups are tight, $W_{H\cap H'}=W_H\cap W_{H'}$, $W_{H+H'}=W_H+W_{H'}$, and the projections $P_H$ commute. Every tight $H\neq\{0\}$
belongs to $\mathcal{N}$, since $\det H\le\det AH=u^{\operatorname{rank}H}\le\rho_0^{\operatorname{rank}H}$.

We claim that every tight $H$ of rank $r$ satisfies

$$
|\operatorname{supp}H|\le u^2r .
$$ (eq-tight-support)

Let $j\in\operatorname{supp}H$, and let $\ell(y)=\langle A^{-1}e_j,y\rangle$ for $y\in\operatorname{span}AL$. Then $\ell(Ax)=x_j$, so that
$\ell(AL)\subseteq\mathbb{Z}$ and $\ell(AH)\neq\{0\}$. By {prf:ref}`lem-minimal-normalised-determinant`(4), applied to $AL$, the minimiser
$AH$, and $\ell$, we have $|P_HA^{-1}e_j|=\max\{|\ell(y)|:y\in W_H,\ |y|\le1\}\ge1/u$. Since $A^{-2}\preceq I$,

$$
\frac{|\operatorname{supp}H|}{u^2}\le\sum_{j=1}^m|P_HA^{-1}e_j|^2=\operatorname{tr}(P_HA^{-2}P_H)\le\operatorname{tr}P_H=r .
$$

If $x$ lies in $\operatorname{span}H$, then $x_j=0$ for $j\notin\operatorname{supp}H$.

*Step 3: dual weights.* Let $\mathcal{H}$ be the set of the tight subgroups $H\neq\{0\}$, which is finite, and let $r_H$ be the rank of $H$.
For $C'\in\mathcal{C}$ and $H\in\mathcal{H}$ let $v_H(C')=r_H^{-1}\operatorname{tr}(P_HA^{-1}C'A^{-1})-1$. We claim that there is no
$C'\in\mathcal{C}$ with $v_H(C')>0$ for all $H\in\mathcal{H}$. Suppose that $C'$ is one, and let
$C_\varepsilon=C+\varepsilon(C'-C)\in\mathcal{C}$ for $0\le\varepsilon\le1$. Let $H\in\mathcal{H}$ with a basis matrix $X$, let $Y=AX$,
$G=Y^{\mathsf T}Y=X^{\mathsf T}CX$, and $\Delta=X^{\mathsf T}(C'-C)X$. The eigenvalues $\mu_1,\dots,\mu_{r_H}$ of the symmetric matrix
$G^{-1/2}\Delta G^{-1/2}$ have the sum

$$
\operatorname{tr}(G^{-1}\Delta)=\operatorname{tr}\big(Y(Y^{\mathsf T}Y)^{-1}Y^{\mathsf T}A^{-1}C'A^{-1}\big)-r_H=r_Hv_H(C')>0,
$$

since $Y(Y^{\mathsf T}Y)^{-1}Y^{\mathsf T}=P_H$. Hence $\det(X^{\mathsf T}C_\varepsilon X)=\det G\prod_i(1+\varepsilon\mu_i)>\det
G=u^{2r_H}$ for all small $\varepsilon>0$, because the polynomial $\prod_i(1+\varepsilon\mu_i)$ has the value $1$ and the derivative
$\sum_i\mu_i>0$ at $0$. For $N\in\mathcal{N}$ that is not tight we have $\det(X_N^{\mathsf T}CX_N)^{1/(2\operatorname{rank}N)}>u$, and this
persists for small $\varepsilon$ by continuity. So $R(A_{C_\varepsilon}L)>u$ for small $\varepsilon>0$, against the choice of $C$.

Let $\Delta_{\mathcal{H}}$ be the compact convex set of the families $(\alpha_H)_{H\in\mathcal{H}}$ of numbers $\alpha_H\ge0$ with
$\sum_H\alpha_H=1$, and let $f(C',\alpha)=\sum_H\alpha_Hv_H(C')$, which is linear in each variable up to a constant. For every $C'$ the
minimum of $f(C',\cdot)$ is $\min_Hv_H(C')\le0$. By the minimax theorem ({prf:ref}`thm-minimax`) there is $\alpha\in\Delta_{\mathcal{H}}$
with $\max_{C'\in\mathcal{C}}f(C',\alpha)\le0$, that is, with

$$
M=\sum_{H\in\mathcal{H}}\frac{\alpha_H}{r_H}P_H,\qquad\operatorname{tr}(MA^{-1}C'A^{-1})\le1\quad(C'\in\mathcal{C}).
$$ (eq-dual-weights)

*Step 4: the shape of $M$.* The projections $P_H$, $H\in\mathcal{H}$, commute, so by {prf:ref}`thm-simultaneous-diagonalisation`
$\mathbb{R}^m$ is the orthogonal direct sum of subspaces $E_\sigma$, indexed by subsets $\sigma\subseteq\mathcal{H}$, such that $P_H$ is the
identity on $E_\sigma$ for $H\in\sigma$ and zero on $E_\sigma$ for $H\notin\sigma$. On $E_\sigma$ the matrix $M$ is the multiplication by
$c_\sigma=\sum_{H\in\sigma}\alpha_H/r_H$, and $c_\tau\ge c_\sigma$ if $\tau\supseteq\sigma$. For $\lambda>0$ let $W(\lambda)$ be the sum of
the eigenspaces of $M$ for the eigenvalues at least $\lambda$, that is, the sum of the $E_\sigma$ with $c_\sigma\ge\lambda$; such $\sigma$
are nonempty. For nonempty $\sigma$ we have $\bigcap_{H\in\sigma}W_H=\bigoplus_{\tau\supseteq\sigma}E_\tau$, and hence
$W(\lambda)=\sum_{c_\sigma\ge\lambda}\bigcap_{H\in\sigma}W_H$. By Step 2 this is $W_{H(\lambda)}$ for the tight subgroup
$H(\lambda)=\sum_{c_\sigma\ge\lambda}\bigcap_{H\in\sigma}H$. Let $\lambda_1>\dots>\lambda_p$ be the positive eigenvalues of $M$, let
$\lambda_{p+1}=0$, let $H_j=H(\lambda_j)$, $W_j=W(\lambda_j)=W_{H_j}$, and $n_j=\dim W_j=\operatorname{rank}H_j$. Then $W_1\subsetneq
W_2\subsetneq\dots\subsetneq W_p$ and

$$
M=\sum_{j=1}^p\beta_jP_{W_j},\qquad\beta_j=\lambda_j-\lambda_{j+1}>0,\qquad\sum_{j=1}^p\beta_jn_j=\operatorname{tr}M=\sum_H\alpha_H=1 .
$$

Use volume factor $1$ on a zero-dimensional block and append zeros to each list of singular values as needed.
For a subspace $W$ of dimension $n\ge1$ and a linear map $\Phi$ defined on $W$, let $\delta_W(\Phi)=\det(Y^{\mathsf T}\Phi^{\mathsf T}\Phi
Y)^{1/2}$ for a matrix $Y$ whose columns form an orthonormal basis of $W$; it does not depend on $Y$, it is the product of the singular
values of $\Phi|_W$, and $\delta_W(\Phi'\Phi)=\delta_{\Phi W}(\Phi')\delta_W(\Phi)$ if $\Phi$ is injective on $W$. If $C'\in\mathcal{C}$
satisfies

$$
\delta_{W_j}(\Phi)\ge\Big(\frac D{\mathrm{e}u}\Big)^{n_j}\quad(1\le j\le p),\qquad\text{where }|\Phi x|^2=\langle A^{-1}x,C'A^{-1}x\rangle ,
$$ (eq-volume-target)

then, since $D/(\mathrm{e}u)>1$, the arithmetic and geometric mean inequality ({prf:ref}`thm-weighted-am-gm`) for the eigenvalues of the
compression of $A^{-1}C'A^{-1}$ to $W_j$ gives $\operatorname{tr}(P_{W_j}A^{-1}C'A^{-1})\ge n_j\delta_{W_j}(\Phi)^{2/n_j}>n_j$, and
$\operatorname{tr}(MA^{-1}C'A^{-1})>\sum_j\beta_jn_j=1$, against {eq}`eq-dual-weights`. We construct such a $C'$.

*Step 5: the competitor.* Choose $T\in\mathcal{T}_m$ with $\rho_L(T)=D$. Since $D>0$, the map $T$ is injective on $\operatorname{span}L$ and $R(TL)=D$. For $i\ge0$ let $V_i$ be
$\operatorname{span}H_j$ for the largest $j$ with $n_j<2^{i+1}$, and $V_i=\{0\}$ if there is no such $j$; let $V_i=\{0\}$ for $i<0$. Let
$S_i$ be the set of the coordinates $k$ such that $x_k\neq0$ for some $x\in V_i$, so that $S_i=\operatorname{supp}H_j$ and, by
{eq}`eq-tight-support`, $|S_i|\le u^2\dim V_i<D^22^{i+1}$. The spaces $V_i$ and the sets $S_i$ increase with $i$. Let $E_i$ be the
orthogonal complement of $TV_{i-1}$ in $TV_i$, so that the $E_i$ are mutually orthogonal, let $P_i$ be the orthogonal projection onto $E_i$,
let $\Pi_S$ be the coordinate projection onto $\operatorname{span}\{e_k:k\in S\}$, and let $T_i=P_iT\Pi_{S_i}$. Then $T_ix=P_iTx$ for $x\in
V_i$, $T_ix=0$ for $x\in V_{i-1}$, and $\|T_i\|_{\mathrm{HS}}^2=\sum_{k\in S_i}|P_iTe_k|^2\le|S_i|$.

Let $\kappa=\lceil8\log_2b\rceil$, so that $2^\kappa\ge b^8$. Let $X_i^+$ be the sum of the eigenspaces of $T_i^{\mathsf T}T_i$ for the
eigenvalues larger than $b^8$, and let $U_i\subseteq E_i$ be the sum of $T_i(\operatorname{span}\{e_k:k\in S_{i-\kappa}\})$ and of
$T_iX_i^+$. The dimension of $X_i^+$ is the number of the singular values of $T_i$ larger than $b^4$, which is at most
$\|T_i\|_{\mathrm{HS}}^2/b^8$ by {prf:ref}`def-finite-dimensional-singular-values` and {prf:ref}`thm-hilbert-schmidt-singular-values`, so
that

$$
d_i=\dim U_i\le|S_{i-\kappa}|+\frac{|S_i|}{b^8}<\frac{2D^22^{i+1}}{b^8}.
$$ (eq-defect-dimension)

Let $Q_i$ be the orthogonal projection onto the orthogonal complement of $U_i$ in $E_i$, and let $T'=\sum_{i\ge0}Q_iT_i$, a finite sum,
since $E_i=\{0\}$ for large $i$. The map $Q_iT_i$ vanishes on $e_k$ for $k\notin S_i\setminus S_{i-\kappa}$, and $\|Q_iT_i\|\le b^4$: if
$x=x^++x^-$ with $x^+\in X_i^+$ and $x^-$ orthogonal to $X_i^+$, then $Q_iT_ix=Q_iT_ix^-$ and $|T_ix^-|^2=\langle x^-,T_i^{\mathsf
T}T_ix^-\rangle\le b^8|x^-|^2$. A coordinate $k$ lies in $S_i\setminus S_{i-\kappa}$ for at most $\kappa$ values of $i$, and the summands of
$T'x$ are orthogonal, so

$$
\begin{aligned}
|T'x|^2&=\sum_i|Q_iT_i\Pi_{S_i\setminus S_{i-\kappa}}x|^2\le b^8\sum_i|\Pi_{S_i\setminus S_{i-\kappa}}x|^2\le\kappa b^8|x|^2,\\
|T'e_k|^2&\le\sum_i|P_iTe_k|^2\le|Te_k|^2\le1 .
\end{aligned}
$$

Let $C'=I+T'^{\mathsf T}T'$. Then $I\preceq C'\preceq(1+\kappa b^8)I\preceq b^{16}I=B^2I$, because $1+\kappa b^8\le(8\log_2b+2)b^8\le
b^{16}$ for $b\ge2$, and $C'_{kk}=1+|T'e_k|^2\le2$. So $C'\in\mathcal{C}$, and $|\Phi x|^2=|A^{-1}x|^2+|T'A^{-1}x|^2$ for the map $\Phi
x=(A^{-1}x,T'A^{-1}x)$ from $\mathbb{R}^m$ to $\mathbb{R}^m\times\mathbb{R}^m$.

*Step 6: the volume bound.* Fix $j$, let $W=W_j$, $n=n_j$, $V=A^{-1}W=\operatorname{span}H_j$, and let $k\ge0$ with $2^k\le n<2^{k+1}$. Then
$V_i\subseteq V$ for $i<k$ and $V\subseteq V_k$. Let $F_i$ be the orthogonal complement of $AV_{i-1}$ in $AV_i$ for $0\le i<k$, and $F_k$
that of $AV_{k-1}$ in $W$; let $m_i=\dim F_i$, so that $\sum_{i=0}^km_i=n$ and $F_0\oplus\dots\oplus F_{i-1}=AV_{i-1}$. Let $\Psi_i$ be the
restriction to $F_i$ of $\Phi$ followed by the orthogonal projection onto the orthogonal complement of $\Phi(AV_{i-1})$. In orthonormal
bases adapted to these decompositions the matrix of $\Phi|_W$ is block triangular with the diagonal blocks $\Psi_i$, so that
$\delta_W(\Phi)=\prod_{i=0}^k\delta_{F_i}(\Psi_i)$ ({prf:ref}`prop-determinant-rules`).

For $v\in F_i$ we have $\Psi_iv=\Phi(v-w)$ for some $w\in AV_{i-1}$, which is orthogonal to $v$, and so
$|\Psi_iv|\ge|A^{-1}(v-w)|\ge|v-w|/B\ge|v|/B$. Let $\pi_i(y,y')=P_iy'$. For $w\in AV_{i-1}$ we have $\pi_i\Phi w=Q_iT_iA^{-1}w=0$, and for
$v\in F_i$ we have $A^{-1}v\in V_i$. Hence $\pi_i\Psi_i=Q_iZ_i$ with $Z_i=P_iTA^{-1}|_{F_i}$. If $p+d_i\le m_i$, let $X$ be the span of
orthonormal eigenvectors of $Z_i^{\mathsf T}Z_i$ for its $p+d_i$ largest eigenvalues ({prf:ref}`def-finite-dimensional-singular-values`), so
that $|Z_ix|\ge\sigma_{p+d_i}(Z_i)|x|$ on $X$; the subspace of the $x\in X$ with $Z_ix\perp U_i$ has dimension at least $p$, and
$Q_iZ_ix=Z_ix$ on it, so that $\sigma_p(Q_iZ_i)\ge\sigma_{p+d_i}(Z_i)$ by {prf:ref}`thm-singular-values-min-max`(2). If $p+d_i>m_i$, then
$\sigma_{p+d_i}(Z_i)=0$. So

$$
\sigma_p(\Psi_i)\ge\max\Big(\frac1B,\ \sigma_p(Q_iZ_i)\Big)\ge\max\Big(\frac1B,\ \sigma_{p+d_i}(Z_i)\Big)\qquad(1\le p\le m_i),
$$

by {prf:ref}`thm-singular-values-min-max`(2), since $|\Psi_iv|\ge|\pi_i\Psi_iv|=|Q_iZ_iv|$ for $v\in F_i$. With $a_i=\min(d_i,m_i)$ this
gives $\delta_{F_i}(\Psi_i)\ge B^{-a_i}\prod_{q=a_i+1}^{m_i}\sigma_q(Z_i)$.

The map $TA^{-1}$ sends $AV_i$ onto $TV_i$ and $W$ onto $TV$; the space $E_i$ has dimension $m_i$ for $i<k$, and $P_k$ agrees on $TV$ with
the orthogonal projection onto the orthogonal complement of $TV_{k-1}$ in $TV$. So the matrix of $TA^{-1}|_W$ is block triangular with the
square diagonal blocks $Z_i$, and

$$
\prod_{i=0}^k\prod_{q=1}^{m_i}\sigma_q(Z_i)=\delta_W(TA^{-1})=\frac{\delta_V(T)}{\delta_V(A)}=\frac{\det TH_j}{\det AH_j}\ge\frac{D^n}{u^n},
$$

because $\det TH_j\ge R(TL)^n=D^n$ and $\det AH_j=u^n$. Each $Z_i$ is an isomorphism onto its corresponding image increment.
For $i=k$ this increment is $TV\cap(TV_{k-1})^\perp$, which can be a proper subspace of $E_k$.
The projection $Q_k$ still acts on the entire space $E_k$. By the arithmetic and geometric mean
inequality, $\prod_{q\le a_i}\sigma_q(Z_i)\le(h_i/a_i)^{a_i/2}$ with $h_i=\|Z_i\|_{\mathrm{HS}}^2$ if $a_i\ge1$. Since $A^{-1}F_i\subseteq
V_i$, {prf:ref}`prop-hilbert-schmidt-norm`(3) gives $h_i=\|T_iA^{-1}|_{F_i}\|_{\mathrm{HS}}^2\le|S_i|<D^22^{i+1}$, and $\sum_{i\le
k}h_i<4D^22^k\le b^2n$. By {eq}`eq-defect-dimension`, $a'=\sum_{i\le k}a_i<8D^22^k/b^8\le2n/b^6$. If $a'\ge1$, the concavity of the
logarithm gives

$$
\log\frac{(D/u)^n}{\delta_W(\Phi)}\le a'\log B+\sum_{a_i\ge1}\frac{a_i}2\log\frac{h_i}{a_i}\le a'\log B+\frac{a'}2\log\frac{b^2n}{a'}
=n\,g\Big(\frac{a'}n\Big),
$$

where $g(z)=z(9\log b-\frac12\log z)$. The function $g$ is increasing on $(0,1)$, and so $ng(a'/n)\le ng(2/b^6)\le n\cdot24\log b/b^6<n$,
since $b\ge2$. If $a'=0$, then $\delta_W(\Phi)\ge(D/u)^n$ directly. In both cases {eq}`eq-volume-target` holds, and this contradiction
proves the lemma.
:::

(sec-smooth-density-polytope)=
## A smooth density on a polytope

The covering theorem needs a function of small energy on a convex body. For the body $\{y:|Ay|_\infty\le l\}$ such a function is obtained
from the nearest point in the body to a Gaussian vector, by averaging it repeatedly with an independent smooth point. The proof uses the
Gaussian concentration inequality for Lipschitz functions ({prf:ref}`lem-gaussian-concentration`), which is stated in ModernMath without
proof.

:::{prf:lemma} Densities from projected Gaussian vectors
:label: lem-clipped-gaussian

Let $m\ge1$ and $B\ge1$, let $A$ be a real symmetric $m\times m$ matrix with $I\preceq A^2\preceq B^2I$ and $(A^2)_{ii}\le2$ for $1\le i\le
m$, let $l=\sqrt{4\log(16B^2)}$, and let $K=\{y\in\mathbb{R}^m:|Ay|_\infty\le l\}$. There is a smooth function $p\ge0$ on $\mathbb{R}^m$
with $\int p(y)\,dy=1$ and $p(y)=0$ for $y\notin K$, such that the following hold.

1. $\int_{\{p>0\}}(\partial_vp)^2/p\,dy\le9|v|^2$ for every $v\in\mathbb{R}^m$.
1. $\int\exp(\langle r,y\rangle^2/16)\,p(y)\,dy\le2$ for every $r\in\mathbb{R}^m$ with $|r|\le\sqrt2$.
1. The function $g=\sqrt p$ is Lipschitz, $\int g^2=1$, $\nabla g(y)=0$ at every point $y$ where $g$ is differentiable and $p(y)=0$, and
   $\int\langle v,\nabla g(y)\rangle^2\,dy\le\frac94|v|^2$ for every $v\in\mathbb{R}^m$.
:::

:::{prf:proof}
Write $a_i=Ae_i$, so that $\langle a_i,y\rangle=(Ay)_i$ and $|a_i|^2=(A^2)_{ii}\le2$. The set $K$ is closed, convex, symmetric about $0$,
and bounded, since $|y|\le|Ay|$. Let $Z$ be a random vector with law $\gamma_m$, and let $P$ be the nearest-point map onto $K$
({prf:ref}`thm-closed-convex-projection`); it is $1$-Lipschitz, and $P(-z)=-P(z)$ by uniqueness. For a smooth function $p\ge0$ with compact
support and $\int p=1$ let $I(p)=\sup_{|v|=1}\int_{\{p>0\}}(\partial_vp)^2/p\,dy\in[0,\infty]$, and let $M(p)$ be the supremum of the
integrals in (2).

*Step 1: Gaussian bounds.* Let $f\colon\mathbb{R}^m\to\mathbb{R}$ be odd and $\sqrt2$-Lipschitz. Then $\int f\,d\gamma_m=0$, and
{prf:ref}`lem-gaussian-concentration` for $\pm f/\sqrt2$ gives $\mathbb{P}(|f(Z)|\ge s)\le2e^{-s^2/4}$ for $s\ge0$. By
{prf:ref}`thm-tonelli`, applied to $e^{f^2/16}=1+\int_0^{|f|}\frac s8e^{s^2/16}\,ds$,

$$
\mathbb{E}\,e^{f(Z)^2/16}\le1+\int_0^\infty\frac s8e^{s^2/16}\cdot2e^{-s^2/4}\,ds=1+\frac14\int_0^\infty se^{-3s^2/16}\,ds=\frac53 .
$$ (eq-projected-moment)

This applies to $f(z)=\langle r,Pz\rangle$ for $|r|\le\sqrt2$. For $1\le i\le m$ let $K_i=\{y:|\langle a_{i'},y\rangle|\le l\text{ for
}i'\ne i\}$, a closed convex symmetric set, and $P_i$ its nearest-point map. Then $f_i(z)=\langle a_i,P_iz\rangle$ is odd and
$\sqrt2$-Lipschitz, so that $\mathbb{P}(|f_i(Z)|\ge l)\le2e^{-l^2/4}=1/(8B^2)$. If $|f_i(z)|<l$, then $P_iz\in K\subseteq K_i$, so $Pz=P_iz$
and $|\langle a_i,Pz\rangle|<l$. Hence, with the *active set* $S(z)=\{i:|\langle a_i,Pz\rangle|=l\}$,

$$
\mathbb{P}\big(i\in S(Z)\big)\le\frac1{8B^2}\qquad(1\le i\le m).
$$ (eq-active-probability)

*Step 2: the local form of $P$.* For $S\subseteq\{1,\dots,m\}$ and $\sigma\in\{-1,1\}^S$ let $F_{S,\sigma}=\{y:\langle
a_i,y\rangle=\sigma_il\ (i\in S)\}$, let $A_S$ be the matrix with the rows $a_i^{\mathsf T}$, $i\in S$, and let $J_S$ be the orthogonal
projection onto $\ker A_S$. If $F_{S,\sigma}\neq\emptyset$, its nearest-point map is $\Pi_{S,\sigma}z=y_0+J_S(z-y_0)$ for any $y_0\in
F_{S,\sigma}$. Let $y=Pz$, $S=S(z)$, and $\sigma_i=\langle a_i,y\rangle/l$ for $i\in S$. Points of $F_{S,\sigma}$ near $y$ lie in $K$, since
the other constraints hold strictly at $y$. So $y$ is a local, and by convexity a global, minimum of $|z-\cdot|$ on $F_{S,\sigma}$, that is,
$Pz=\Pi_{S(z),\sigma}z$.

Let $\mathcal{N}$ be the union of the sets $\{z:\Pi z=\Pi'z\}$ over the pairs of different maps $\Pi\neq\Pi'$ among the finitely many maps
$\Pi_{S,\sigma}$. Each is the zero set of a nonzero affine map, hence empty or a proper affine subspace, and $\mathcal{N}$ is a null set
({prf:ref}`prop-null-sets-in-euclidean-space`(2)). Let $z\notin\mathcal{N}$. The closed sets $C_{S,\sigma}=\{z':Pz'=\Pi_{S,\sigma}z'\}$
cover $\mathbb{R}^m$; those that contain $z$ belong to maps that agree at $z$, hence to one map $\Pi$, and a neighbourhood of $z$ meets no
other $C_{S,\sigma}$. So $P=\Pi=\Pi_{S(z),\sigma}$ near $z$, and $P$ is differentiable at $z$ with derivative $J(z)=J_{S(z)}$. The matrix
$A_SA_S^{\mathsf T}$ is a principal submatrix of $A^2\succeq I$, so $A_SA_S^{\mathsf T}\succeq I$, and $I-J_S=A_S^{\mathsf
T}(A_SA_S^{\mathsf T})^{-1}A_S$ gives $|(I-J_S)v|^2\le|A_Sv|^2=\sum_{i\in S}\langle a_i,v\rangle^2$. By {eq}`eq-active-probability` and
$|Av|\le B|v|$,

$$
\mathbb{E}\,|(I-J(Z))v|^2\le\sum_{i=1}^m\mathbb{P}\big(i\in S(Z)\big)\langle a_i,v\rangle^2\le\frac{|Av|^2}{8B^2}\le\frac{|v|^2}8 .
$$ (eq-projection-defect)

*Step 3: integration by parts.* Let $\phi$ be a smooth function with bounded gradient on $\mathbb{R}^m$, and let $v\in\mathbb{R}^m$. We
claim that

$$
\mathbb{E}\big[\phi(PZ)\langle Z,v\rangle\big]=\mathbb{E}\big[\langle\nabla\phi(PZ),J(Z)v\rangle\big].
$$ (eq-projected-ibp)

Both sides are linear in $v$, so we may assume that $|v|=1$. Since $\gamma_m$ is invariant under orthogonal maps
({prf:ref}`thm-linear-images-of-lebesgue-measure`), we may compute with $Z=w+sv$, where $s$ has law $\gamma_1$ and $w$ has the standard
Gaussian law on $v^\perp$, independent of $s$. A proper affine subspace $E$ contains a line $w+\mathbb{R}v$ only if $v$ is parallel to $E$
and $w$ lies in a proper affine subspace of $v^\perp$; otherwise it meets the line in at most one point. So for almost every $w$ the line
meets $\mathcal{N}$ in finitely many points, and between them $h(s)=\phi(P(w+sv))$ is continuously differentiable with
$h'(s)=\langle\nabla\phi(P(w+sv)),J(w+sv)v\rangle$, while $h$ is continuous and bounded. Integration by parts on the intervals between these
points ({prf:ref}`thm-integration-by-parts-on-an-interval`), with $\varphi'(s)=-s\varphi(s)$, and passage to the limit at $\pm\infty$ give
$\int h(s)s\varphi(s)\,ds=\int h'(s)\varphi(s)\,ds$. Integrating over $w$ ({prf:ref}`thm-fubini`) gives {eq}`eq-projected-ibp`.

*Step 4: one smoothing step.* Let $p\ge0$ be smooth with compact support in $K$, $\int p=1$, and $I(p)<\infty$; let $Y$ have the density $p$ and
be independent of $Z$, and let $W=\frac12(PZ+Y)$. Let $\nu$ be the law of $PZ$. By {prf:ref}`thm-tonelli` and the substitution $y=2w-x$, $W$
has the density $q(w)=2^m\int p(2w-x)\,d\nu(x)$, which is smooth by {prf:ref}`thm-integrals-with-parameter`, and $q(w)=0$ for $w\notin K$,
since $2w-x\in K$ and $x\in K$ imply $w\in K$. Let $\phi$ be smooth with compact support and $v\in\mathbb{R}^m$, and write $u=(I-J(Z))v$.
Applying {eq}`eq-projected-ibp` to $x\mapsto\phi(\frac12(x+y))$ for fixed $y$, and integrating by parts in $y$ for fixed $Z$, we obtain

$$
\begin{aligned}
\mathbb{E}\langle\nabla\phi(W),J(Z)v\rangle&=2\,\mathbb{E}[\phi(W)\langle Z,v\rangle],\\
\mathbb{E}\langle\nabla\phi(W),u\rangle&=-2\,\mathbb{E}\big[\phi(W)\langle\nabla\log p(Y),u\rangle\big],
\end{aligned}
$$

where $\nabla\log p=\nabla p/p$ on $\{p>0\}$, which contains $Y$ almost surely.
Set the score to zero elsewhere. Since $p$ is nonnegative, $\nabla p=0$ on its zero set, so $p\nabla\log p=\nabla p$ everywhere with this convention. Hence

$$
\int\phi\,\partial_vq\,dw=-\mathbb{E}[\partial_v\phi(W)]=\mathbb{E}[\phi(W)\rho],\qquad\rho=-2\langle Z,v\rangle+2\langle\nabla\log p(Y),u\rangle .
$$

For fixed $Z$, integration in $Y$ gives $\int\langle\nabla\log p,u\rangle p\,dy=\int\langle\nabla p,u\rangle\,dy=0$ and
$\int\langle\nabla\log p,u\rangle^2p\,dy\le I(p)|u|^2$. By {prf:ref}`thm-fubini` the cross term in $\mathbb{E}\rho^2$ vanishes, and by
{eq}`eq-projection-defect`

$$
\mathbb{E}\rho^2\le4|v|^2+4I(p)\,\mathbb{E}|u|^2\le\Big(4+\frac{I(p)}2\Big)|v|^2 .
$$

For $\varepsilon>0$ let $\phi_\varepsilon=\partial_vq/(q+\varepsilon)$ and $X_\varepsilon=\int(\partial_vq)^2/(q+\varepsilon)\,dw$. By
{prf:ref}`prop-cauchy-schwarz`, $X_\varepsilon=\mathbb{E}[\phi_\varepsilon(W)\rho]\le(\mathbb{E}\phi_\varepsilon(W)^2)^{1/2}
(\mathbb{E}\rho^2)^{1/2}\le X_\varepsilon^{1/2}(\mathbb{E}\rho^2)^{1/2}$, so that $X_\varepsilon\le\mathbb{E}\rho^2$. Since $\nabla q=0$
where $q$ attains its minimum $0$, monotone convergence ({prf:ref}`thm-integral-monotone-convergence`) as $\varepsilon\to0$ gives

$$
I(q)\le4+\frac{I(p)}2 .
$$ (eq-fisher-step)

The function $t\mapsto e^{t^2/16}$ is convex, so for $|r|\le\sqrt2$ the bound {eq}`eq-projected-moment` gives $\mathbb{E}e^{\langle
r,W\rangle^2/16}\le\frac12(\frac53+M(p))$; thus $M(q)\le2$ if $M(p)\le2$.

*Step 5: iteration.* By {prf:ref}`prop-smooth-bump-functions`(2) there is a smooth $\beta\ge0$, not identically zero, vanishing outside the
ball $\{|y|\le1/\sqrt2\}$, which lies in $K$ because $|\langle a_i,y\rangle|\le\sqrt2|y|\le1\le l$. Let $p_0=\beta^2/\int\beta^2$. Then
$(\partial_vp_0)^2/p_0=4(\partial_v\beta)^2/\int\beta^2$ on $\{p_0>0\}$, so $I(p_0)<\infty$, and $M(p_0)\le e^{1/16}\le2$, since $|\langle r,y\rangle|\le1$
on the ball. At each step use a fresh standard Gaussian independent of the current input. Let $p_{k+1}$ be the density $q$ that Step 4 makes from $p_k$. By {eq}`eq-fisher-step` and induction, $I(p_k)\le8+2^{-k}(I(p_0)-8)$
and $M(p_k)\le2$. Choose $k$ with $2^{-k}I(p_0)\le1$, and let $p=p_k$. This gives (1) and (2).

*Step 6: the square root.* Let $c$ be an upper bound for the second derivatives $|\partial_v\partial_vp|$, $|v|=1$. By
{prf:ref}`thm-taylor-bound`(1), $0\le p(y+tv)\le p(y)+t\partial_vp(y)+\frac c2t^2$ for all real $t$, so that $(\partial_vp)^2\le2cp$. The
smooth functions $g_\varepsilon=\sqrt{p+\varepsilon}$ satisfy
$|\partial_vg_\varepsilon|=|\partial_vp|/(2\sqrt{p+\varepsilon})\le\sqrt{c/2}$, so they are $\sqrt{c/2}$-Lipschitz
({prf:ref}`thm-mean-value-inequality`), and they converge uniformly to $g$. So $g$ is Lipschitz. On the open set $\{p>0\}$, $g$ is smooth
with $\langle v,\nabla g\rangle^2=(\partial_vp)^2/(4p)$; at a point of differentiability where $p=0$, $g$ attains its minimum and $\nabla
g=0$. The points where $g$ is not differentiable form a null set ({prf:ref}`thm-rademacher`). Together with (1) this gives (3).
:::

(sec-small-representing-vectors-optimised)=
## Small representing vectors

:::{prf:theorem} The character radius and the optimised determinant
:label: thm-optimised-metric-radius

Let $m\ge1$, let $L\neq\{0\}$ be a subgroup of $\mathbb{Z}^m$, and let $D=D_*(L)$. Every character of $L$ is represented by a vector $x$
with

$$
|x|_\infty\le\frac{3\mathrm{e}}D\sqrt{4\log\big(16(2D)^{16}\big)}\le\frac{73\sqrt{\log(2D)}}D .
$$

In particular $\mu(L)\le73\sqrt{\log(2D)}/D$. This theorem rests on {prf:ref}`thm-lattice-covering-energy`, which is stated in ModernMath
without proof.
:::

:::{prf:proof}
Let $A$ be the matrix of {prf:ref}`lem-truncated-metric`, $B=(2D)^8\ge1$, $u=R(AL)\ge D/\mathrm{e}$, and let $l$, $K$, and $g$ be as in
{prf:ref}`lem-clipped-gaussian` for $A$ and $B$. The set $K$ is compact and convex, and it contains the ball $\{|y|\le l/\sqrt2\}$, since
$|(Ay)_i|\le|Ae_i||y|\le\sqrt2|y|$.

Let $V=\operatorname{span}AL$, and let $U$ be the subgroup generated by an orthonormal basis of $V^\perp$
({prf:ref}`prop-finite-orthonormal-bases`), with $U=\{0\}$ if $V=\mathbb{R}^m$. As in {prf:ref}`rem-character-radius-without-slicing`, the
lattice $\Lambda'=u^{-1}AL+U$ is full, $R(\Lambda')\ge1$ by {prf:ref}`prop-least-normalised-determinant`(1), (2), and (4), and the full
lattice $\Lambda=\Lambda'^\vee$ satisfies $\Lambda^\vee=\Lambda'$ ({prf:ref}`thm-dual-basis-of-a-lattice`(2)). Let $c=\frac32$ and
$g_c(y)=c^{-m/2}g(y/c)$. This function is Lipschitz and nonnegative, it vanishes outside $cK$, $\int g_c^2=\int g^2=1$
({prf:ref}`thm-linear-images-of-lebesgue-measure`), and $\nabla g_c(y)=c^{-m/2-1}\nabla g(y/c)$, so that

$$
\int\langle v,\nabla g_c(y)\rangle^2\,dy=c^{-2}\int\langle v,\nabla g(y)\rangle^2\,dy\le\frac49\cdot\frac94|v|^2=|v|^2
$$

by {prf:ref}`lem-clipped-gaussian`(3). {prf:ref}`thm-lattice-covering-energy` with $k=1$ and $D_1=cK$ gives $\Lambda+3K=\mathbb{R}^m$.

Let $\chi$ be a character of $L$, represented by $y\in\mathbb{R}^m$ ({prf:ref}`def-characters-of-a-lattice-radius`). Write
$uA^{-1}y=\lambda+z$ with $\lambda\in\Lambda$ and $z\in3K$, and let $x=Az/u$. For $b\in L$ we have $u^{-1}Ab\in\Lambda'=\Lambda^\vee$, and,
since $A$ is symmetric,

$$
\langle b,x\rangle=\frac1u\langle Ab,z\rangle=\langle Ab,A^{-1}y\rangle-\langle u^{-1}Ab,\lambda\rangle\in\langle b,y\rangle+\mathbb{Z} .
$$

So $x$ represents $\chi$, and $|x|_\infty=|Az|_\infty/u$ is at most $3l/u\le3\mathrm{e}l/D$. Finally
$4\log(16(2D)^{16})=16\log2+64\log(2D)\le80\log(2D)$, since $D\ge1$, and $3\mathrm{e}\sqrt{80}<73$.
:::

The following consequence for sets of integers combines the theorem with the metric that a small deficit provides. Its two bounds are
optimal up to constant factors ({prf:ref}`prop-optimised-metric-sharp`).

:::{prf:corollary} One rotation from a small deficit
:label: cor-rotations-optimised-metric

Let $F$ be a nonempty finite set of integers.

1. If $0<\xi(F)\le1$, then $\mu(L(F))\le191\sqrt{\xi(F)\log(2/\xi(F))}$: for every $y\in\mathbb{T}^F$ there is $t\in\mathbb{T}$ with
   $\|y_n-nt\|\le191\sqrt{\xi(F)\log(2/\xi(F))}$ for all $n\in F$.
1. If $\eta(F)>0$, then $\mu(L^+(F))\le191\sqrt{\eta(F)\log(2/\eta(F))}$: for every $y\in\mathbb{T}^F$ there are $t,v\in\mathbb{T}$ with
   $\|y_n-nt-v\|\le191\sqrt{\eta(F)\log(2/\eta(F))}$ for all $n\in F$.

This corollary rests on {prf:ref}`thm-lattice-covering-energy`, which is stated in ModernMath without proof.
:::

:::{prf:proof}
Let $(M,\delta)$ be the real-part pair $(L(F),\sqrt{\xi/8})$ with $\xi=\xi(F)$, or the ordinary pair $(L^+(F),\sqrt{\eta/8})$ with
$\xi=\eta(F)$; in both cases $0<\xi\le1$, since $\eta(F)\le1$. The second statements in (1) and (2) are the first ones, by
{prf:ref}`prop-character-radius-relations`(2). Every character of a subgroup of $\mathbb{Z}^F$ is represented by a vector of
$[-\frac12,\frac12]^F$ ({prf:ref}`prop-character-radius-relations`(1)), so that $\mu(M)\le\frac12$; if $M=\{0\}$, then $\mu(M)=0$. Let
$M\neq\{0\}$, and let $a=(2\pi\mathrm{e})^{-1/2}$.

If $\xi>a^2$, then $\xi\log(2/\xi)\ge\min(a^2\log(2/a^2),\log2)>0.2$, because $s\mapsto s\log(2/s)$ is increasing on $(0,2/\mathrm{e}]$ and
decreasing on $[2/\mathrm{e},2)$, so the bound exceeds $\frac12$. Let $\xi\le a^2$. By {prf:ref}`lem-relation-lattice-metric` there is a
linear map $T'$ of $\mathbb{R}^F$, injective on $\operatorname{span}M$, with $|T'e_n|\le1$ for $n\in F$ and $R(T'M)\ge a/\sqrt\xi$, so that
$D=D_*(M)\ge D_0=a/\sqrt\xi\ge1$. The function $h(s)=(16\log2+64\log(2s))/s^2$ has the derivative $(64-32\log2-128\log(2s))/s^3<0$ for
$s\ge1$. So {prf:ref}`thm-optimised-metric-radius` gives

$$
\begin{aligned}
\mu(M)&\le3\mathrm{e}\sqrt{h(D)}\le3\mathrm{e}\sqrt{h(D_0)}=\frac{3\mathrm{e}\sqrt\xi}a\sqrt{16\log2+64\log(2a)+32\log\frac1\xi}\\
&\le\frac{3\mathrm{e}\sqrt{32}}a\sqrt{\xi\log\frac2\xi},
\end{aligned}
$$

since $16\log2+64\log(2a)<0$. Finally $3\mathrm{e}\sqrt{32}\sqrt{2\pi\mathrm{e}}<191$.
:::

(sec-optimised-metric-sharpness)=
## Sharpness

The logarithmic factor in {prf:ref}`thm-optimised-metric-radius` cannot be removed. The lattices that show this are built from the Haar
matrix of a dyadic tree, and the sets of integers that realise them from a lacunary sequence.

:::{prf:example} Lattices of dyadic trees
:label: ex-dyadic-tree-lattice

Let $h\ge1$, $N=2^h$, and $w=h+1$. The *dyadic intervals* of length $s\in\{2,4,\dots,N\}$ are the sets $\{ks+1,\dots,(k+1)s\}$ with $0\le
k<N/s$; there are $N-1$ of them. Let $A_0$ be the $N\times N$ integer matrix with one row $(2,2,\dots,2)$ and, for each dyadic interval $J$
of length $s$, a row with the entries $p_s=2N/s$ on the first half of $J$, $-p_s$ on the second half, and $0$ elsewhere. For a row $i$ let
$s_i$ be the length of its interval, with $s_i=N$ for the constant row, and $a_i=s_i/(4N^2)$. The rows are mutually orthogonal, every row
has the $\ell^1$ norm $2N$ and the squared Euclidean norm $1/a_i$, every entry has absolute value at most $N$, and every row sum is even. So
$A_0^{-1}=A_0^{\mathsf T}\operatorname{diag}(a)$, the matrix $A_0^{\mathsf T}\operatorname{diag}(\sqrt a)$ is orthogonal, and
$\sum_ia_i=w/(4N)$. The entry of $A_0^{-1}$ in the place $(j,i)$ is $(A_0)_{ij}a_i$, which is $\pm\frac1{2N}$ if row $i$ is the constant row
or its interval contains $j$, and $0$ otherwise; so every row of $A_0^{-1}$ has exactly $w$ nonzero entries, all of absolute value
$\frac1{2N}$.

Let $L=\{(A_0^{\mathsf T}c,c):c\in\mathbb{Z}^N\}\le\mathbb{Z}^{2N}$, the row lattice of the matrix $[A_0\mid I]$. Then

$$
\begin{gathered}
\mu(L)=\frac w{2(2N+w)},\qquad\frac{2N}{\sqrt w}\le D_*(L)\le\frac{2N}{\sqrt w}+1,\\
\mu(L)D_*(L)\ge\frac{\sqrt w}3\ge\frac{\sqrt{\log(2D_*(L))}}5 .
\end{gathered}
$$

*The characters.* A character of $L$ is $\chi(A_0^{\mathsf T}c,c)=\sum_ic_i\theta_i$ for some $\theta\in\mathbb{T}^N$, and
$(x,u)\in\mathbb{R}^N\times \mathbb{R}^N$ represents it if and only if $q(A_0x+u)=\theta$, since $\langle(A_0^{\mathsf
T}c,c),(x,u)\rangle=\langle c,A_0x+u\rangle$. Let $v\in[-\frac12,\frac12]^N$ with $q(v)=\theta$, and let $x=\frac{2N}{2N+w}A_0^{-1}v$ and
$u=\frac w{2N+w}v$. Then $A_0x+u=v$, and $|x|_\infty\le \frac{2N}{2N+w}\cdot\frac w{4N}$ and $|u|_\infty\le\frac w{2(2N+w)}$, so that
$\mu(L)\le\frac w{2(2N+w)}$. Conversely, let $\theta_i=\frac12+\mathbb{Z}$ for all $i$, let $(x,u)$ represent $\chi$, and let
$\beta=\max(|x|_\infty,|u|_\infty)$; we may assume $\beta<\frac12$. Then $r=A_0x$ has $r_i\in\frac12-u_i+\mathbb{Z}$, so that
$|r_i|\ge\frac12-\beta>0$. Let $\sigma$ be the sign of the entry of $r$ for the constant row. Starting from the interval $\{1,\dots,N\}$,
choose repeatedly the half $J'$ of the current interval $J$ on which the row of $J$ times its entry of $r$ has the sign $\sigma$, and
continue with $J'$ until a single leaf $j$ is reached. Then all $w$ terms of $x_j=\sum_i(A_0)_{ij}a_ir_i$ have the sign $\sigma$ and
absolute value at least $(\frac12-\beta)/(2N)$, so that $\beta\ge|x_j|\ge w(\frac12-\beta)/(2N)$, that is, $\beta\ge\frac w{2(2N+w)}$. As
the row sums of $A_0$ are even, this $\chi$ is the restriction of the character $b\mapsto\frac12\sum_kb_k+\mathbb{Z}$.

*The optimised determinant.* The matrix $T$ with $T(x,u)=(\frac{2N}{\sqrt w}(A_0^{-1})^{\mathsf T}x,0)$ has the columns of length $1$ and
$0$, and $T(A_0^{\mathsf T}c,c)=\frac{2N}{\sqrt w}(c,0)$. So $TL$ is $\frac{2N}{\sqrt w}\mathbb{Z}^N\times\{0\}$, and $D_*(L)\ge
R(TL)=\frac{2N}{\sqrt w}$ ({prf:ref}`ex-character-radius-examples`(1)). Conversely, let $T=[T_1\mid T_2]$ attain $D=D_*(L)$, and let
$g_i=T_1A_0^{\mathsf T}e_i+T_2e_i$, the image of the $i$th generator. Then $|g_i|=\det\mathbb{Z}g_i\ge D$, and the matrix $G$ with the
columns $g_i$ satisfies, by {prf:ref}`prop-hilbert-schmidt-norm`,

$$
\begin{aligned}
D\sqrt{\frac w{4N}}&\le\|G\operatorname{diag}(\sqrt a)\|_{\mathrm{HS}}\le\|T_1A_0^{\mathsf T}\operatorname{diag}(\sqrt a)\|_{\mathrm{HS}}
+\|T_2\operatorname{diag}(\sqrt a)\|_{\mathrm{HS}}\\
&\le\sqrt N+\sqrt{\frac w{4N}} ,
\end{aligned}
$$

since $A_0^{\mathsf T}\operatorname{diag}(\sqrt a)$ is orthogonal, $\|T_1\|_{\mathrm{HS}}\le\sqrt N$, $|T_2e_i|\le1$, and $\sum_ia_i=\frac
w{4N}$. Hence $D\le\frac{2N}{\sqrt w}+1$. Finally $w\le N$, so that $\mu(L)D_*(L)\ge \frac{N\sqrt w}{2N+w}\ge\frac{\sqrt w}3$, and
$2D_*(L)\le4N+2\le6N$ gives $9\log(2D_*(L))\le9\log6+9h\log2<25w$, that is, $\frac{\sqrt w}3>\frac{\sqrt{\log(2D_*(L))}}5$.
:::

The lattice $L$ is primitive, since the second block of its generators is the identity. As $h$ grows, $D_*(L)$ tends to infinity, so the
example shows that the factor $\sqrt{\log(2D)}$ in {prf:ref}`thm-optimised-metric-radius` cannot be replaced by a function of smaller order,
even for primitive lattices.

:::{prf:proposition} The bounds for one rotation are optimal
:label: prop-optimised-metric-sharp

Let $h\ge4$, $N=2^h$, and $w=h+1$. There are a set $F$ of $2N$ integers and a set $F'$ of $4N$ integers such that

$$
0<\xi(F)\le\frac{5w}{N^2},\qquad\mu(L(F))\ge\frac w{6N}\ge\frac1{16}\sqrt{\xi(F)\log\frac2{\xi(F)}},
$$

$$
0<\eta(F')\le\frac{5w}{N^2},\qquad\mu(L^+(F'))\ge\frac w{12N}\ge\frac1{32}\sqrt{\eta(F')\log\frac2{\eta(F')}} .
$$
:::

:::{prf:proof}
We use the notation of {prf:ref}`ex-dyadic-tree-lattice`. Let $\kappa\in\{1,2\}$, let $A$ be the block diagonal matrix with $\kappa$
diagonal blocks $A_0$, of size $\kappa N$, let $Q=N^5$, and let $\lambda_j=Q^j$ for $1\le j\le\kappa N$. Let $F_\kappa$ consist of the
integers $\lambda_j$ and $-(A\lambda)_i$ for $1\le i,j\le\kappa N$; we take $F=F_1$ and $F'=F_2$. The rows of $A$ have the $\ell^1$ norm
$2N$, the rows of $A^{-1}$ have $w$ nonzero entries of absolute value $\frac1{2N}$, and the entries of $A$ have absolute value at most
$N<Q/2$.

*The labels are distinct.* If $\sum_jc_jQ^j=\sum_jc'_jQ^j$ with integers $|c_j|,|c'_j|\le N$ and $c\neq c'$, let $j_0$ be the least index
with $c_{j_0}\neq c'_{j_0}$; then $Q^{j_0+1}$ divides $(c_{j_0}-c'_{j_0})Q^{j_0}$, which is impossible, since $0<|c_{j_0}-c'_{j_0}|\le2N<Q$.
The coefficient vectors of the labels are the vectors $e_j$ and the negatives of the rows of $A$, which are distinct because $A$ is
invertible, nonzero, and different from every $e_j$, because every row of $A$ has at least two nonzero entries. So $|F_\kappa|=2\kappa N$,
and we index $\mathbb{Z}^{F_\kappa}$ by the pairs $(x,u)$, $x$ for the labels $\lambda_j$ and $u$ for the labels $-(A\lambda)_i$.

*The deficits.* Let $\alpha\in\mathbb{C}^{F_\kappa}$ with $\sum_n|\alpha_n|=1$, and write $\alpha_n=|\alpha_n|e(-\vartheta_n)$ with real
$\vartheta_n$; let $\varphi$ and $\psi$ be the parts of $\vartheta$ for the two kinds of labels, and let $\rho=-\psi-A\varphi$. Let the
$\varepsilon_i$ be independent random variables with $\varepsilon_i=\rho_i-k_i$ for a random integer
$k_i\in\{\lfloor\rho_i\rfloor,\lfloor\rho_i\rfloor+1\}$, chosen so that $\mathbb{E}\varepsilon_i=0$; then $|\varepsilon_i|\le1$ and
$\mathbb{E}\varepsilon_i^2\le\frac14$. Let $e'=A^{-1}\varepsilon$, so that
$\mathbb{E}e_j'^2=\sum_i(A^{-1})_{ji}^2\mathbb{E}\varepsilon_i^2\le\frac w{16N^2}$, and let $v=\varphi+e'$. Then $-Av-\psi=\rho-\varepsilon$
is an integer vector. Choose $t_1,t_2,\dots$ successively with $|t_j-t_{j-1}|\le\frac1{2Q^j}$ ($t_0=0$) such that $\lambda_jt_j\in
v_j+\mathbb{Z}$, and let $t=t_{\kappa N}$. Then $\lambda_jt\in v_j+\delta_j+\mathbb{Z}$ with $|\delta_j|\le\sum_{k>j}\frac{Q^j}{2Q^k}\le
\frac1{2(Q-1)}$, and $-(A\lambda)_it\in-(Av)_i-(A\delta)_i+\mathbb{Z}=\psi_i-(A\delta)_i+\mathbb{Z}$ with $|(A\delta)_i|\le\frac N{Q-1}$. So
$\lambda_jt-\varphi_j\in e_j'+\delta_j+\mathbb{Z}$ and $-(A\lambda)_it-\psi_i\in-(A\delta)_i+\mathbb{Z}$. Using $\cos(2\pi s)\ge1-2\pi^2s^2$
and $|\cos(2\pi s)-\cos(2\pi s')|\le2\pi|s-s'|$, we obtain

$$
\operatorname{Re}\sum_n\alpha_ne(nt)=\sum_n|\alpha_n|\cos\big(2\pi(nt-\vartheta_n)\big)\ge1-2\pi^2\sum_j|\alpha_{\lambda_j}|e_j'^2-\frac{2\pi N}{Q-1},
$$

and the expectation of the middle term is at most $2\pi^2\cdot\frac w{16N^2}=\frac{\pi^2w}{8N^2}$. So for some choice of the $\varepsilon_i$
the maximum of $\operatorname{Re}\sum_n\alpha_ne(n\cdot)$ is at least $1-\frac{\pi^2w}{8N^2}-\frac{2\pi N}{Q-1}$, and

$$
\xi(F_\kappa)\le\frac{\pi^2w}{8N^2}+\frac{2\pi N}{N^5-1}\le\frac{5w}{N^2},
$$

since $N\ge16$ and $w\ge5$. By {prf:ref}`def-sidon-deficits`, $\eta(F_2)\le\xi(F_2)$.

*The character radii.* For $c\in\mathbb{Z}^N$ the vector $(A_0^{\mathsf T}c,c)$ is a relation of the labels of each copy of $A_0$, since
$\sum_j(A_0^{\mathsf T}c)_j\lambda_j-\sum_ic_i(A_0\lambda)_i=0$. So the lattice $L$ of {prf:ref}`ex-dyadic-tree-lattice` lies in $L(F_1)$,
and the lattice $L'$ of the vectors $(\ell,-\ell)$, $\ell\in L$, with the first entry in the coordinates of the first copy and the second in
those of the second, lies in $L^+(F_2)$, because its coefficient sums vanish. If $M_1\le M_2\le\mathbb{Z}^I$, then every character of $M_1$
extends to $M_2$ ({prf:ref}`prop-character-radius-relations`(1)), and so $\mu(M_1)\le\mu(M_2)$. Hence $\mu(L(F))\ge\mu(L)=\frac
w{2(2N+w)}\ge \frac w{6N}$, since $w\le N$. Let $\chi'(\ell,-\ell)=\chi(\ell)$ for the half-turn character $\chi$ of the example; if
$(y,y')$ represents $\chi'$, then $y-y'$ represents $\chi$, so that $2\max(|y|_\infty,|y'|_\infty)\ge\frac w{2(2N+w)}$ and
$\mu(L^+(F'))\ge\frac w{12N}$. In particular $L(F)$ and $L^+(F')$ are nonzero, so that $\xi(F)>0$ and $\eta(F')>0$ by
{prf:ref}`lem-relation-lattice-metric` with $\delta=0$.

*The comparison.* The function $s\mapsto s\log(2/s)$ is increasing on $(0,2/\mathrm{e}]$, and
$\frac{5w}{N^2}\le\frac{25}{256}<\frac2{\mathrm e}$. So for $s=\xi(F)$ or $s=\eta(F')$ we have
$s\log\frac2s\le\frac{5w}{N^2}\log\frac{2N^2}{5w}\le\frac{5w}{N^2}\cdot2h\log2$, and

$$
\frac1{256}\,s\log\frac2s\le\frac{5\cdot1.39\,wh}{256N^2}\le\frac{w^2}{36N^2},\qquad
\frac1{1024}\,s\log\frac2s\le\frac{5\cdot1.39\,wh}{1024N^2}\le\frac{w^2}{144N^2},
$$

because $5\cdot1.39\cdot36<256$, $5\cdot1.39\cdot144<1024$, and $h<w$. Taking square roots proves the inequalities.
:::

Since $\xi(F)$ and $\eta(F')$ tend to $0$ as $h$ grows, the proposition shows that the bounds of {prf:ref}`cor-rotations-optimised-metric`
are optimal up to constant factors as the deficits tend to $0$.

(sec-laws-on-representatives)=
## Probability measures on representing vectors

The covering argument of {prf:ref}`thm-optimised-metric-radius` can be run with a smaller body, cut out by exponential moments, and with a
translated body. This gives representing vectors with bounded weighted moments on one side of a prescribed hyperplane, and a separation
argument turns them into probability measures with mean zero.

:::{prf:lemma} Representing vectors with weighted moments
:label: lem-weighted-representatives

Let $m\ge1$, let $L\neq\{0\}$ be a subgroup of $\mathbb{Z}^m$, let $D=D_*(L)$ and $l=\sqrt{4\log(16(2D)^{16})}$, let $A$ be a matrix with
the properties of {prf:ref}`lem-truncated-metric`, and let $u=R(AL)$. For nonzero $v\in\mathbb{R}^m$ let

$$
\omega_v(x)=\exp\Big(\frac{u^2\langle v,x\rangle^2}{5120\,|Av|^2}\Big)\qquad(x\in\mathbb{R}^m).
$$ (eq-directional-moment)

Let $V$ be a nonempty finite set of nonzero vectors of $\mathbb{R}^m$, let $w_v\ge0$ for $v\in V$ with $\sum_{v\in V}w_v=1$, and let
$\theta$ be a linear form on $\mathbb{R}^m$. Every character of $L$ is represented by a vector $x$ with

$$
|x|_\infty\le\frac{4\sqrt{10}\,l}u,\qquad\theta(x)\le0,\qquad\sum_{v\in V}w_v\omega_v(x)\le8 .
$$

This lemma rests on {prf:ref}`thm-lattice-covering-energy`, which is stated in ModernMath without proof.
:::

:::{prf:proof}
Let $K$, $p$, and $g$ be as in {prf:ref}`lem-clipped-gaussian` for $A$ and $B=(2D)^8$. For $v\in V$ let $r_v=\sqrt2Av/|Av|$, so that
$|r_v|=\sqrt2$, and let

$$
F(y)=\sum_{v\in V}w_v\exp\big(\langle r_v,y\rangle^2/64\big),\qquad K_w=K\cap\{y:F(y)\le8\}.
$$

The function $F$ is smooth, convex, and even, with $F(0)=1$, so $K_w$ is compact, convex, and symmetric about $0$, and it contains a
neighbourhood of $0$.

*Step 1: a function on $K_w$.* Let $\psi\colon[0,\infty)\to[0,1]$ be $1$ on $[0,4]$, $\cos^2(\pi(s-4)/8)$ on $[4,8]$, and $0$ on
$[8,\infty)$; it is continuously differentiable with $|\psi'|\le\pi/8$. On $\{F\le8\}$ each $\langle r_v,y\rangle$ with $w_v>0$ is bounded,
so $\nabla F$ is bounded there, and $\psi\circ F$ is continuously differentiable with a bounded gradient, hence Lipschitz
({prf:ref}`thm-mean-value-inequality`). So $f=g\cdot\psi(F)$ is Lipschitz, it vanishes outside $K_w$, and at the points where $g$ is
differentiable, which form a set with a null complement ({prf:ref}`thm-rademacher`), $\nabla f=\psi(F)\nabla g+g\psi'(F)\nabla F$. Let
$d\in\mathbb{R}^m$ and $s_v=\langle r_v,y\rangle$. Since $\sum_vw_v=1$, the convexity of the square gives

$$
\begin{aligned}
\langle d,\nabla F(y)\rangle^2&=\Big(\sum_vw_ve^{s_v^2/64}\frac{s_v}{32}\langle r_v,d\rangle\Big)^2\le\frac{2|d|^2}{1024}\sum_vw_vs_v^2e^{s_v^2/32}\\
&\le\frac{|d|^2}{512}\cdot\frac{32}{\mathrm{e}}\sum_vw_ve^{s_v^2/16},
\end{aligned}
$$

because $s^2e^{-s^2/32}\le32/\mathrm{e}$. By {prf:ref}`lem-clipped-gaussian`(2), $\int p\,\langle d,\nabla
F\rangle^2\le\frac{|d|^2}{8\mathrm{e}}$, and by {prf:ref}`lem-clipped-gaussian`(3), with $g^2=p$,

$$
\int\langle d,\nabla f\rangle^2\le2\int\langle d,\nabla g\rangle^2+2\Big(\frac\pi8\Big)^2\int p\,\langle d,\nabla F\rangle^2
\le\Big(\frac92+\frac{\pi^2}{256\mathrm{e}}\Big)|d|^2\le4.6\,|d|^2 .
$$

Moreover $\int Fp\le2$ by {prf:ref}`lem-clipped-gaussian`(2), so the Markov inequality ({prf:ref}`prop-markov-inequality`) gives $\int
f^2\ge\int_{\{F\le4\}}p\ge1-\frac24=\frac12$. Let $C_0=\sqrt{10}$, and let $f_0(y)=C_0^{-m/2}f(y/C_0)/\|f\|_2$. Then $f_0$ is Lipschitz and
nonnegative, it vanishes outside $C_0K_w$, $\int f_0^2=1$, and $\int\langle d,\nabla f_0\rangle^2\le C_0^{-2}\cdot2\cdot4.6|d|^2 \le|d|^2$.

*Step 2: the covering.* Let $\Lambda$ be the full lattice that the proof of {prf:ref}`thm-optimised-metric-radius` constructs from $A$ and
$u$, with $\Lambda^\vee=u^{-1}AL+U$ and $R(\Lambda^\vee)\ge1$. {prf:ref}`thm-lattice-covering-energy` with $k=1$, $D_1=C_0K_w$, and
$g_1=f_0$ gives $\Lambda+2C_0K_w=\mathbb{R}^m$. The continuous function $y\mapsto\theta(Ay)$ attains its minimum on $K_w$ at some $y_0$
({prf:ref}`thm-semicontinuous-minimum`), and $\Lambda+2C_0(y_0+K_w)=\mathbb{R}^m$, as a translate of the covering above.

*Step 3: the representing vector.* Let $\chi$ be represented by $y_\chi$. As in the proof of {prf:ref}`thm-optimised-metric-radius`, write
$uA^{-1}y_\chi=\lambda+2C_0(y_0+y)$ with $\lambda\in\Lambda$ and $y\in K_w$; then $x=2C_0A(y_0+y)/u$ represents $\chi$. Since $y_0,y\in K$,
we have $|x|_\infty\le4C_0l/u$. Since $-y\in K_w$, we have $\theta(Ay_0)\le -\theta(Ay)$, and so $\theta(x)\le0$. Finally
$y'=\frac12(y_0+y)\in K_w$, so that $F(y')\le8$, and, since $A$ is symmetric,

$$
\frac{\langle r_v,y'\rangle^2}{64}=\frac{2\langle Av,y_0+y\rangle^2}{256|Av|^2}=\frac{2}{256|Av|^2}\cdot\frac{u^2\langle v,x\rangle^2}{4C_0^2}
=\frac{u^2\langle v,x\rangle^2}{5120|Av|^2}.
$$

So $\sum_vw_v\omega_v(x)=F(y')\le8$.
:::

:::{prf:theorem} Centred probability measures on representing vectors
:label: thm-centred-law-optimised-metric

Let $L\neq\{0\}$ be a subgroup of $\mathbb{Z}^m$, where $m\ge1$, let $D=D_*(L)$, let $l=\sqrt{4\log(16(2D)^{16})}$, let $A$ be a matrix with
the properties of {prf:ref}`lem-truncated-metric`, let $u=R(AL)$, and let $\omega_v$ be the functions {eq}`eq-directional-moment`. Let
$\chi$ be a character of $L$, and let $S_\chi$ be the set of the vectors $x$ that represent $\chi$ with $|x|_\infty\le4\sqrt{10}\,l/u$; note
that $4\sqrt{10}\,l/u\le4\sqrt{10}\,\mathrm{e}l/D\le308\sqrt{\log(2D)}/D$.

1. For every finite set $V$ of nonzero vectors of $\mathbb{R}^m$ there is a probability measure $P$ with finite support in $S_\chi$ such
   that $\int x\,dP(x)=0$ and $\int\omega_v\,dP\le8$ for every $v\in V$.
1. There is a Borel probability measure $P$ on $\mathbb{R}^m$ with $P(S_\chi)=1$ such that $\int x\,dP(x)=0$ and $\int\omega_v\,dP\le8$ for
   every nonzero $v\in\mathbb{R}^m$; in particular

   $$
     \int\exp\Big(\frac{D^2\langle v,x\rangle^2}{5120\,\mathrm{e}^2|Av|^2}\Big)\,dP(x)\le8\qquad(v\neq0).
   $$

This theorem rests on {prf:ref}`thm-lattice-covering-energy`, which is stated in ModernMath without proof.
:::

:::{prf:proof}
The set $S_\chi$ is closed, because the representing vectors of $\chi$ form a translate of a closed set
({prf:ref}`def-characters-of-a-lattice-radius`), and bounded, so it is compact ({prf:ref}`thm-heine-borel`); it is nonempty by
{prf:ref}`lem-weighted-representatives`. The bound for $4\sqrt{10}\,l/u$ follows from $u\ge D/\mathrm{e}$, $l^2\le80\log(2D)$, and
$4\sqrt{10}\,\mathrm{e}\sqrt{80}<308$.

(1) A measure that works for a larger set works for $V$, so we may assume $V\neq\emptyset$; let $k=|V|$. The map
$\Phi(x)=((\omega_v(x))_{v\in V},x)$ from $S_\chi$ to $\mathbb{R}^k\times\mathbb{R}^m$ is continuous, so $\Phi(S_\chi)$ is compact, and its
convex hull $\mathcal{C}$ is compact, as the image of the compact set of the families $(t_j,x_j)_{0\le j\le k+m}$ with $t_j\ge0$,
$\sum_jt_j=1$, $x_j\in S_\chi$, under the continuous map $(t_j,x_j)_j\mapsto\sum_jt_j\Phi(x_j)$ ({prf:ref}`thm-caratheodory`). Let
$\mathcal{O}=\{(a,0):a_v\le8\text{ for all }v\in V\}$, a closed convex set. It suffices to show that
$\mathcal{C}\cap\mathcal{O}\neq\emptyset$: a point $\sum_jt_j\Phi(x_j)$ of the intersection gives the measure $P=\sum_jt_j\delta_{x_j}$.
Suppose that $\mathcal{C}\cap\mathcal{O}=\emptyset$. By {prf:ref}`thm-separation`(2) there are $\alpha\in\mathbb{R}^k$,
$\beta\in\mathbb{R}^m$, and $c\in\mathbb{R}$ with

$$
\sum_v\alpha_va_v\le c\quad((a,0)\in\mathcal{O}),\qquad\sum_v\alpha_v\omega_v(x)+\langle\beta,x\rangle>c\quad(x\in S_\chi).
$$

Letting single coordinates $a_v$ tend to $-\infty$ shows that $\alpha_v\ge0$, and then $8\sum_v\alpha_v\le c$. If $\alpha=0$, then
$\langle\beta,x\rangle>c\ge0$ on $S_\chi$, against {prf:ref}`lem-weighted-representatives` with $\theta=\langle\beta,\cdot\rangle$ and any
weights. If $\alpha\neq0$, {prf:ref}`lem-weighted-representatives` with the weights $w_v=\alpha_v/\sum_{v'}\alpha_{v'}$ and
$\theta=\langle\beta,\cdot\rangle$ gives $x\in S_\chi$ with $\sum_v\alpha_v\omega_v(x)+\langle\beta,x\rangle\le8\sum_v\alpha_v\le c$, again
a contradiction.

(2) The space $\mathcal{P}(S_\chi)$ of the Borel probability measures on $S_\chi$ with the weak topology is compact
({prf:ref}`thm-measures-on-compact-spaces`). For a finite set $V$ of nonzero vectors let $\mathcal{K}_V$ be the set of the
$P\in\mathcal{P}(S_\chi)$ with $\int x_i\,dP=0$ for all $i$ and $\int\omega_v\,dP\le8$ for $v\in V$. The integrands are continuous on
$S_\chi$, so $\mathcal{K}_V$ is closed ({prf:ref}`def-weak-topology-on-measures`); it is nonempty by (1); and
$\mathcal{K}_{V_1}\cap\dots\cap \mathcal{K}_{V_r}\supseteq\mathcal{K}_{V_1\cup\dots\cup V_r}$. By {prf:ref}`thm-compact-criteria` there is
$P$ in all the sets $\mathcal{K}_V$; we extend it to $\mathbb{R}^m$ by $P(E)=P(E\cap S_\chi)$. The last inequality follows from $u\ge
D/\mathrm{e}$.
:::

:::{prf:theorem} A law on representing vectors with small coordinates
:label: thm-law-on-representatives

Let $m\ge1$, let $L\neq\{0\}$ be a subgroup of $\mathbb{Z}^m$, and let $D=D_*(L)$. Every character of $L$ has a probability measure $P$ with
finite support on its representing vectors such that

$$
\begin{gathered}
\int x\,dP(x)=0,\qquad|x|_\infty\le\frac{308\sqrt{\log(2D)}}D\quad\text{for }x\in\operatorname{supp}P,\\
\int\exp\Big(\frac{D^2x_i^2}{10240\,\mathrm{e}^2}\Big)\,dP(x)\le8\quad(1\le i\le m).
\end{gathered}
$$

This theorem rests on {prf:ref}`thm-lattice-covering-energy`, which is stated in ModernMath without proof.
:::

:::{prf:proof}
Let $A$ be a matrix as in {prf:ref}`lem-truncated-metric`, and apply {prf:ref}`thm-centred-law-optimised-metric`(1) with
$V=\{e_1,\dots,e_m\}$. Since $|Ae_i|^2=(A^2)_{ii}\le2$ and $u\ge D/\mathrm{e}$, we have $D^2x_i^2/(10240\mathrm{e}^2)\le
u^2x_i^2/(5120|Ae_i|^2)$, and the bounds follow.
:::

% history

In a preprint of October 2026, which has not been refereed and declares the use of artificial intelligence, Letwin, Reis, and Rothvoss
considered the full lattices $\Lambda$ in $\mathbb{R}^n$ such that all nonzero subgroups of the dual lattice have determinants of at least
$1$. They bounded the covering radius of such a lattice for a convex body that contains $0$ in its interior by a constant times the mean of
the gauge of the body at a standard Gaussian vector (Theorem 1.2 of {cite}`LetwinReisRothvoss2026Lifts`), and they proved that every point
of $\mathbb{R}^n$ is the mean of a random lattice vector whose deviation from the point is subgaussian with an absolute constant (Theorem
1.6 of {cite}`LetwinReisRothvoss2026Lifts`). For the cube the first bound is of the order $\sqrt{\log n}$, and the second result does not
bound the coordinates of the deviation almost surely (Section 5.4 of {cite}`LupiniSidon2026`). On this page the dimension is replaced by the
optimised determinant.

In a preprint of December 2026, which has not been refereed and whose page at Hexagon labels its text as primarily generated by artificial
intelligence, the same authors proved the covering theorem for Minkowski averages of convex bodies that is stated as
{prf:ref}`thm-lattice-covering-energy` (Theorem 4.1, p. 12 of {cite}`LetwinReisRothvoss2026`). To produce the functions of small energy that
the theorem needs, they mix a random point that satisfies an integration by parts identity with an independent point of smooth density, and
they bound the directional Fisher information of the mixture (Lemma 4.3, p. 13 of {cite}`LetwinReisRothvoss2026`); in one application the
random point is the nearest point of a convex body to a Gaussian vector, whose derivative exists almost surely (Section 4.4, p. 14 of
{cite}`LetwinReisRothvoss2026`). {prf:ref}`lem-clipped-gaussian` follows this pattern.

A preprint of Lupini of December 2026, which has not been refereed and declares the use of artificial intelligence in developing and
checking its proofs, introduces the optimised determinant and proves the bound of {prf:ref}`thm-optimised-metric-radius`, before rounding the constant, together with its consequence for one rotation and for one rotation with a phase shift (Section 5.3 and Theorem 5.6 of
{cite}`LupiniSidon2026`). The metric of {prf:ref}`lem-truncated-metric`, the dyadic tree lattices of
{prf:ref}`ex-dyadic-tree-lattice`, and the sets of integers of {prf:ref}`prop-optimised-metric-sharp`
come from the preprint (Sections 5.3.1 and 5.3.3 of {cite}`LupiniSidon2026`).
The density of {prf:ref}`lem-clipped-gaussian` combines the energy estimate with the iteration for exponential moments
and the projection used for directional estimates (Section 5.3.2, proof of Theorem 5.7, and Section 5.4.1 of {cite}`LupiniSidon2026`).
Theorem 5.7 of the preprint gives the coordinate bounds without prescribing the mean.
Section 5.4.1 supplies the centring in {prf:ref}`thm-law-on-representatives` and the directional estimates
of {prf:ref}`thm-centred-law-optimised-metric` (Theorem 5.7 and Section 5.4.1 of {cite}`LupiniSidon2026`).
These results are due to Lupini.

The proofs on this page follow the preprint with these changes. The preprint proves Theorem 5.6 with a coordinatewise truncation of a
Gaussian vector in the metric $A$ and passes to the nearest-point projection for the directional moments of Section 5.4.1; here the
projection is used throughout, and its exponential moments are derived from the Gaussian concentration inequality of
{prf:ref}`lem-gaussian-concentration` instead of the interpolation argument of the preprint. Section 5.3.2 of the preprint takes the infimum of the directional information for the radius bound.
That argument needs only the energy estimate. Section 5.4 starts a fresh iteration to control exponential moments as well.
Here a single projected Gaussian construction gives both estimates.
The constant $\sqrt{10}$ of {prf:ref}`lem-weighted-representatives`, and with it the constants of
{prf:ref}`thm-centred-law-optimised-metric` and {prf:ref}`thm-law-on-representatives`, and the constants of
{prf:ref}`cor-rotations-optimised-metric` and {prf:ref}`prop-optimised-metric-sharp`, are computed here; the preprint states these results
with absolute constants. The preprint also states that the sets of integers of the sharpness construction can be taken positive and
quasi-independent; this is not reproduced.

% formalisation-note

Mathlib proves the existence of the nearest point of a complete convex set and its characterisation by the variational inequality, which are
used for the projection in {prf:ref}`lem-clipped-gaussian`, in `Mathlib/Analysis/InnerProductSpace/Projection/Minimal.lean`, and
Rademacher's theorem, which gives the gradients of the Lipschitz functions on this page almost everywhere, in
`Mathlib/Analysis/Calculus/Rademacher.lean`. Tau Ceti has, in `TauCeti/InformationTheory/FisherInformation/Basic.lean`, the scalar Fisher information
$\int |\nabla p|^2/p$, the trace of the quadratic form in {prf:ref}`lem-clipped-gaussian`(1).
The trace identity alone gives no dimension-free directional estimate.
For a $1$-Lipschitz function of a standard Gaussian vector, `TauCeti/Probability/Distributions/Gaussian/Concentration.lean`
bounds the probability of an absolute deviation of at least $r\ge0$ from the mean by $2\exp(-2r^2/\pi^2)$.
Applying {prf:ref}`lem-gaussian-concentration` to both signs gives the stronger bound $2\exp(-r^2/2)$.
The indices of the two libraries show no declaration for the
least normalised determinant, the optimised determinant, the character radius, or the covering theorem, and the results of this page are not
formalised.
