(sec-symmetric-operator-ideals)=
# Symmetric operator ideals

A Banach space $E$ of sequences in which the unit vectors form a $1$-symmetric basis determines
an ideal $S_E(H)$ of compact operators on a Hilbert space $H$: the operators whose sequence of
singular values lies in $E$, with the norm of that sequence as norm. The Schatten classes are the
ideals obtained from the spaces $\ell^p$. This page sets up these ideals and shows that the
unit ball of $S_E(H)$ maps into a Hilbert space by a Lipschitz map whose inverse is Hölder
continuous with exponent $2/p$, with constants independent of $H$, when $E$ has modulus of
smoothness of power type $2$ and modulus of convexity of power type $p$
({prf:ref}`thm-symmetric-ideal-embedding`).

The map is built in three steps. First, a renorming of $E$ makes it $2$-convex and $q$-concave,
with a lower $p$-estimate, all with constant one ({prf:ref}`lem-symmetric-renorming`). On positive
operators, the map replaces each eigenvalue $a_i$ by the square root of $a_iJ_i(a)$, where $J$
is the gradient of half the square of the new norm ({prf:ref}`prop-positive-spectral-map`).
A positive block matrix reduces general operators to positive ones
({prf:ref}`lem-positive-dilation`). This needs a Lipschitz bound for the absolute value on
$S_E(H)$ with a constant that depends only on the convexity data of $E$
({prf:ref}`prop-ideal-absolute-value`).

This page contains:

- [](#sec-singular-values): symmetric sequence spaces, singular values, symmetric
  operator ideals and their norms, the moduli of convexity and smoothness, and convexity,
  concavity, and lower estimates;
- [](#sec-symmetric-renorming): lattice constants from the moduli, uniform
  concavity, and a renorming with all constants equal to one;
- [](#sec-ideal-convexity): the concavification of a $2$-convex norm, a Clarkson
  inequality for symmetric operator ideals, and a quantitative monotonicity of duality maps under
  a modulus of convexity of power type;
- [](#sec-positive-spectral-map): the positive spectral map and its two-sided
  estimates;
- [](#sec-ideal-absolute-value): a multiplier estimate for the Schatten norms, a Lipschitz bound for
  the absolute value with a controlled constant, and a positive dilation;
- [](#sec-ideal-embeddings): the embedding of the unit ball into Hilbert space.

Scalars are real or complex, and Hilbert spaces may be real: unlike the pages on C*-algebras,
which take complex scalars, this page allows real Hilbert spaces and reduces them to complex ones
by complexification ({prf:ref}`def-singular-values`). We write $\mathcal{K}(H)$ for the
space of compact operators on a Hilbert space $H$, $c_{00}$ for the space of finitely supported
sequences, $e_1,e_2,\dots$ for the unit vectors, and $P_nx=(x_1,\dots,x_n,0,0,\dots)$. A finite sequence $(x_1,\dots,x_n)$ is identified
with $(x_1,\dots,x_n,0,0,\dots)$. For a sequence $x$, $|x|=(|x_n|)_n$, and $x\leq y$ means
$x_n\leq y_n$ for all $n$. The unit ball of a normed space $X$ is $B_X$.

(sec-singular-values)=
## Singular values and symmetric norms

:::{prf:definition} Symmetric sequence spaces
:label: def-symmetric-sequence-space

Let $E$ be a Banach space of real or complex sequences. It is a *symmetric sequence space*
if the unit vectors form a Schauder basis of $E$ that is *$1$-symmetric*, that is,

$$
 \Bigl\|\sum_n\theta_nx_{\pi(n)}e_n\Bigr\|=\Bigl\|\sum_nx_ne_n\Bigr\|
$$

for every $x\in E$, every permutation $\pi$ of $\mathbb{N}$, and all scalars $\theta_n$ of modulus
one, the left-hand series converging. The normalisation $\|e_1\|=1$, often made part of the
definition, is not required here. A *symmetric norm* on $E$ is an equivalent norm under which $E$
is again a symmetric sequence space. For a symmetric norm $L$ on $E$ we also write $L(x)$ for the
norm of $x$.
:::

:::{prf:lemma} Weak majorisation
:label: lem-weak-majorisation

Let $E$ be a symmetric sequence space.

1. Let $\Lambda$ be a norm on $c_{00}$ with
   $\Lambda(\sum_n\theta_nx_{\pi(n)}e_n)=\Lambda(x)$ for every $x\in c_{00}$, every permutation
   $\pi$ of $\mathbb{N}$, and all scalars $\theta_n$ of modulus one; for instance, the restriction of
   the norm of $E$. Let $x,y\in c_{00}$, and let $x^*$ and $y^*$ be the decreasing rearrangements
   of $|x|$ and $|y|$. If $\sum_{i\leq k}x^*_i\leq\sum_{i\leq k}y^*_i$ for every $k$, then
   $\Lambda(x)\leq\Lambda(y)$.
2. If $y\in E$ and $x$ is a sequence with $|x|\leq|y|$, then $x\in E$ and
   $\|x\|\leq\|y\|=\||y|\|$. Hence the real sequences in $E$ form a Banach lattice under the
   coordinatewise order.
3. If $x\in E$, then $\|x\|=\lim_n\|P_nx\|=\sup_n\|P_nx\|$.
4. If $x\in E$ and $\sigma\colon\mathbb{N}\to\mathbb{N}$ is injective, the sequence $y$ with
   $y_{\sigma(n)}=x_n$ for all $n$ and $y_m=0$ for $m\notin\sigma(\mathbb{N})$ lies in $E$, and
   $\|y\|=\|x\|$.
:::

:::{prf:proof}
(1) Let $x$ and $y$ vanish outside $\{1,\dots,N\}$, and let $a_n=x^*_n$ and $b_n=y^*_n$ for $n\leq N$. These numbers
are nonnegative and decreasing in $n$, and by the invariance of $\Lambda$ we have $\Lambda(x)=\Lambda(\sum_na_ne_n)$ and
$\Lambda(y)=\Lambda(\sum_nb_ne_n)$. Let $K\subseteq\mathbb{R}^N$ be the convex hull of the finitely many vectors
$(\theta_nb_{\pi(n)})_{n\leq N}$, where $\theta_n=\pm1$ and $\pi$ is a permutation of $\{1,\dots,N\}$. We show that
$a=(a_n)_{n\leq N}$ lies in $K$. Otherwise, as $K$ is compact and convex, there is $c\in\mathbb{R}^N$ with
$\sum_nc_na_n>\sum_nc_nv_n$ for all $v\in K$ ({prf:ref}`thm-separation`). Let $c^*_1\geq\dots\geq c^*_N$ be the
decreasing rearrangement of the numbers $|c_n|$, and let $c^*_{N+1}=0$ and $a_{N+1}=0$. For suitable $\theta$ and $\pi$ the
vector $v=(\theta_nb_{\pi(n)})_n$ satisfies $\sum_nc_nv_n=\sum_nc^*_nb_n$. On the other hand
$\sum_{n\leq k}|c_n|\leq\sum_{n\leq k}c^*_n$ for every $k$, so summation by parts gives
$$
\begin{aligned}
\sum_nc_na_n&\leq\sum_n|c_n|a_n=\sum_k(a_k-a_{k+1})\sum_{n\leq k}|c_n|\leq\sum_nc^*_na_n\\
&=\sum_k(c^*_k-c^*_{k+1})\sum_{n\leq k}a_n\leq\sum_k(c^*_k-c^*_{k+1})\sum_{n\leq k}b_n=\sum_nc^*_nb_n,
\end{aligned}
$$
a contradiction. So $a$ is a convex combination of vectors $v$ of this form, and
$\Lambda(\sum_nv_ne_n)=\Lambda(y)$ for each of them. Hence $\Lambda(x)\leq\Lambda(y)$.

(2) If $|x|\leq|y|$, then $\sum_{i\leq k}(|x|1_F)^*_i\leq\sum_{i\leq k}(|y|1_F)^*_i$ for every
finite set $F\subseteq\mathbb{N}$, so by (1) and $1$-symmetry
$\|\sum_{n\in F}x_ne_n\|\leq\|\sum_{n\in F}y_ne_n\|$. Hence the partial sums of $\sum_nx_ne_n$ form
a Cauchy sequence, because those of $\sum_ny_ne_n$ do, so $x\in E$, and
$\|x\|=\lim_n\|P_nx\|\leq\lim_n\|P_ny\|=\|y\|$. Applying this to $|y|$ and $y$ in both orders gives
$\||y|\|=\|y\|$. Thus the norm is a lattice norm ({prf:ref}`def-banach-lattice`).

(3) $P_nx\to x$ because $(e_n)$ is a basis, and $\|P_nx\|\leq\|x\|$ by (2).

(4) For $m<n$ the vectors $\sum_{m<j\leq n}x_je_j$ and $\sum_{m<j\leq n}x_je_{\sigma(j)}$ differ by
a permutation of finitely many coordinates, so they have the same norm. Hence the partial sums of
$\sum_jx_je_{\sigma(j)}$ form a Cauchy sequence, and its sum $y$ has norm
$\lim_n\|\sum_{j\leq n}x_je_{\sigma(j)}\|=\lim_n\|P_nx\|=\|x\|$.
:::

:::{prf:definition} Singular values
:label: def-singular-values

Let $X$ be a compact operator on a complex Hilbert space $H$, and $|X|=(X^*X)^{1/2}$. The non-zero
eigenvalues of $|X|$, counted with multiplicity and arranged in decreasing order, followed by
zeros if there are only finitely many of them, form the sequence
$s(X)=(s_1(X),s_2(X),\dots)$ of *singular values* of $X$. It tends to zero,
$s_1(X)=\|X\|$, and $s(X^*)=s(X)$. The sequence is also called
the characteristic list of $X$, and is then often numbered from $0$. Clearly $s(|X|)=s(X)$, and
$s(X^*X)=(s_i(X)^2)_i$.

If $H$ is a real Hilbert space, let $H_{\mathbb{C}}=H\oplus H$, whose elements are written
$\xi+i\eta$, with the inner product

$$
 \langle\xi+i\eta,\xi'+i\eta'\rangle=\langle\xi,\xi'\rangle+\langle\eta,\eta'\rangle
 +i\bigl(\langle\eta,\xi'\rangle-\langle\xi,\eta'\rangle\bigr),
$$

and for $X\in B(H)$ let $X_{\mathbb{C}}(\xi+i\eta)=X\xi+iX\eta$. Then
$(X_{\mathbb{C}})^*=(X^*)_{\mathbb{C}}$ and $\|X_{\mathbb{C}}\|=\|X\|$, and $X_{\mathbb{C}}$ is
compact if $X$ is. The conjugation $C(\xi+i\eta)=\xi-i\eta$ commutes with $X_{\mathbb{C}}$, and
$C|X_{\mathbb{C}}|C$ is a positive square root of $(X^*X)_{\mathbb{C}}$, so
$C|X_{\mathbb{C}}|C=|X_{\mathbb{C}}|$ by uniqueness of positive square roots
({prf:ref}`cor-square-root`). Hence $|X_{\mathbb{C}}|$ maps $H$, the set of fixed points of
$C$, into itself, and its restriction $|X|$ to $H$ is positive, with $|X|^2=X^*X$ and
$|X|_{\mathbb{C}}=|X_{\mathbb{C}}|$. Every eigenspace of $|X_{\mathbb{C}}|$ for a real eigenvalue is
the complexification of the corresponding eigenspace of $|X|$. So for compact $X$ the non-zero
eigenvalues of $|X|$, counted with multiplicity and arranged in decreasing order, followed by zeros,
form the sequence $s(X)=s(X_{\mathbb{C}})$ of singular values of $X$. If
$X_{\mathbb{C}}=U|X_{\mathbb{C}}|$ is the polar decomposition
({prf:ref}`thm-polar-decomposition`), then $CUC$ is a partial isometry with the same initial
and final spaces as $U$, since $C$ commutes with $|X_{\mathbb{C}}|$ and $X_{\mathbb{C}}$, and
$CUC|X_{\mathbb{C}}|=X_{\mathbb{C}}$, so $CUC=U$ by uniqueness; the restriction
$V$ of $U$ to $H$ is a partial isometry on $H$ with $X=V|X|$, initial space
$\overline{\operatorname{Ran}|X|}$, and final space $\overline{\operatorname{Ran}X}$. In this way
the results below for real Hilbert spaces follow from the complex case.
:::

:::{prf:lemma} Singular-value inequalities
:label: lem-singular-value-inequalities

Let $X$ and $Y$ be compact operators on a Hilbert space $H$, let $R,S\in B(H)$, and let
$m,n,k\geq1$.

1. $s_n(RXS)\leq\|R\|\|S\|s_n(X)$.
2. $s_{m+n-1}(X+Y)\leq s_m(X)+s_n(Y)$; in particular $|s_n(X)-s_n(Y)|\leq\|X-Y\|$.
3. $\sum_{i\leq k}s_i(X+Y)\leq\sum_{i\leq k}s_i(X)+\sum_{i\leq k}s_i(Y)$.
4. If $X$ has finite rank, then $|\operatorname{Tr}X|\leq\sum_is_i(X)$.
5. If $\xi_1,\dots,\xi_k$ are orthonormal, then
   $\sum_{i\leq k}|\langle X\xi_i,\xi_i\rangle|\leq\sum_{i\leq k}s_i(X)$.
:::

:::{prf:proof}
By {prf:ref}`def-singular-values` we may assume that $H$ is complex: for real $H$, each
assertion follows from the one for the complexifications of $X$, $Y$, $R$, and $S$, since
$\operatorname{Tr}X_{\mathbb{C}}=\operatorname{Tr}X$ and
$\langle X_{\mathbb{C}}\xi,\xi\rangle=\langle X\xi,\xi\rangle$ for $\xi\in H$. Generalised singular
numbers are defined
in every von Neumann algebra with a faithful normal semifinite trace $\tau$; take $B(H)$ with its usual
trace. For $t>0$ and a bounded operator $T$ the $t$th singular number is
$\mu_t(T)=\inf\{s\geq0:\tau(E_{(s,\infty)}(|T|))\leq t\}$. If $T$ is compact,
$\tau(E_{(s,\infty)}(|T|))$ is the number of indices $i$ with $s_i(T)>s$, so
$\mu_t(T)=s_n(T)$ for $n-1\leq t<n$. The inequalities $\mu_t(RTS)\leq\|R\|\|S\|\mu_t(T)$,
$\mu_{t+s}(T+T')\leq\mu_t(T)+\mu_s(T')$, and
$\int_0^k\mu_t(T+T')\,dt\leq\int_0^k\mu_t(T)\,dt+\int_0^k\mu_t(T')\,dt$ are given here without
proof. The first is (1). By
the second with $t=m-1+\varepsilon$ and $s=n-1+\varepsilon$, where
$0<\varepsilon<1/2$, $s_{m+n-1}(X+Y)\leq s_m(X)+s_n(Y)$; with $m=1$ and $X-Y$ in place of $X$ this
gives $s_n(X)\leq\|X-Y\|+s_n(Y)$, and by symmetry the second assertion of (2). Since
$\int_0^k\mu_t(T)\,dt=\sum_{i\leq k}s_i(T)$, the third is (3).

(4) Let $X=V|X|$ be the polar decomposition ({prf:ref}`thm-polar-decomposition`) and let
$u_1,\dots,u_r$ be orthonormal eigenvectors of $|X|$ with $|X|u_i=s_i(X)u_i$, where
$s_1(X),\dots,s_r(X)$ are the non-zero singular values. Computing the trace in an orthonormal basis
of $H$ that extends $(u_i)$, whose other vectors lie in $\ker|X|=\ker X$, gives
$\operatorname{Tr}X=\sum_is_i(X)\langle Vu_i,u_i\rangle$, and $|\langle Vu_i,u_i\rangle|\leq1$.

(5) Choose scalars $\theta_i$ of modulus one with
$\theta_i\langle X\xi_i,\xi_i\rangle=|\langle X\xi_i,\xi_i\rangle|$, let $P$ be the projection
onto the span of the $\xi_i$ and $W=\sum_i\theta_i\langle\cdot,\xi_i\rangle\xi_i$, so that
$\|W\|\leq1$ and $\operatorname{Tr}(PWXP)=\sum_i\theta_i\langle X\xi_i,\xi_i\rangle$. The
operator $PWXP$ has rank at most $k$, so by (4) and (1)
$\sum_i|\langle X\xi_i,\xi_i\rangle|\leq\sum_{i\leq k}s_i(PWXP)\leq\sum_{i\leq k}s_i(X)$.
:::

:::{prf:definition} Symmetric operator ideals
:label: def-symmetric-operator-ideal

Let $E$ be a symmetric sequence space with norm $L$, and $H$ a Hilbert space. The
*symmetric operator ideal* $S_E(H)$ is the set of compact operators $X$ on $H$ with
$s(X)\in E$, normed by $\|X\|_{S_E}=L(X)=L(s(X))$. For every symmetric norm $N$ on $E$ we likewise write
$N(X)=N(s(X))$. When $H$ is separable, $S_E(H)$ is also the closure of the finite-rank operators in the space of the compact operators $X$ with $\sup_nL(P_ns(X))<\infty$, normed by this supremum. For $E=\ell^p$, $1\leq p<\infty$, it is the Schatten
class $S_p(H)$ with norm $\|X\|_p=(\sum_is_i(X)^p)^{1/p}$. The class $S_2(H)$ of Hilbert–Schmidt operators is a Hilbert
space with inner product $\langle X,Y\rangle=\operatorname{Tr}(Y^*X)$, and its norm
$\|X\|_{\mathrm{HS}}=\|X\|_2$ satisfies
$\|X\|_{\mathrm{HS}}^2=\sum_{i,j}|\langle X\xi_j,\xi_i\rangle|^2$ for every orthonormal basis
$(\xi_i)$ of $H$.
:::

:::{prf:proposition}
:label: prop-symmetric-ideal-norm

Let $E$ be a symmetric sequence space with norm $L$, and $H$ a Hilbert space.

1. $S_E(H)$ is a linear subspace of $\mathcal{K}(H)$ containing the finite-rank operators, $L$
   is a norm on $S_E(H)$, and $L(RXS)\leq\|R\|\|S\|L(X)$ and $L(X^*)=L(X)$ for $X\in S_E(H)$ and
   $R,S\in B(H)$.
2. Let $X\in S_E(H)$, let $u_1,u_2,\dots$ be orthonormal eigenvectors of $|X|$ with
   $|X|u_i=s_i(X)u_i$ for every $i$ with $s_i(X)>0$, and let $Q_k$ be the projection onto the
   span of $u_1,\dots,u_k$ (of $u_i$ for $i\leq k$ with $s_i(X)>0$). Then $|XQ_k|=|X|Q_k$,
   $s(X-XQ_k)=(s_{k+1}(X),s_{k+2}(X),\dots)$, and $L(X-XQ_k)\to0$. In particular the finite-rank
   operators are dense in $S_E(H)$.
3. Let $X$ have finite rank, and let $H_0$ be a finite-dimensional subspace of $H$ containing
   the ranges of $X$ and $X^*$. Then $X$ maps $H_0$ into itself and vanishes on $H_0^\perp$, and
   $s(X)=s(X|_{H_0})$. Hence, with $H_0$ containing the ranges of finitely many finite-rank
   operators and of their adjoints, inequalities between the singular values of square matrices,
   and between their norms $L$, hold for these operators.
:::

:::{prf:proof}
(1) A finite-rank operator has a finitely supported sequence of singular values. Let
$X,Y\in S_E(H)$. By {prf:ref}`lem-singular-value-inequalities`(2),
$s_{2j-1}(X+Y)$ and $s_{2j}(X+Y)$ are at most $s_j(X)+s_j(Y)$. The sequence whose terms
$2j-1$ and $2j$ equal $s_j(X)+s_j(Y)$ is the sum of two sequences obtained from
$s(X)+s(Y)\in E$ as in {prf:ref}`lem-weak-majorisation`(4), so it lies in $E$, and so does
$s(X+Y)$ by {prf:ref}`lem-weak-majorisation`(2). For every $n$, the partial sums of the
decreasing rearrangement of $P_ns(X+Y)$ are bounded by those of $P_n(s(X)+s(Y))$, by
{prf:ref}`lem-singular-value-inequalities`(3), so
$L(P_ns(X+Y))\leq L(P_n(s(X)+s(Y)))\leq L(X)+L(Y)$ by {prf:ref}`lem-weak-majorisation`(1)
and (2), and $L(X+Y)\leq L(X)+L(Y)$ by {prf:ref}`lem-weak-majorisation`(3). Homogeneity is
clear, and $L(X)=0$ only if $s(X)=0$, that is, $X=0$. The inequality $L(RXS)\leq\|R\|\|S\|L(X)$,
including $RXS\in S_E(H)$, follows from {prf:ref}`lem-singular-value-inequalities`(1) and
{prf:ref}`lem-weak-majorisation`(2), and $L(X^*)=L(X)$ from $s(X^*)=s(X)$.

(2) $Q_k$ commutes with $|X|$, so $|XQ_k|^2=Q_k|X|^2Q_k=(|X|Q_k)^2$, and $|X|Q_k$ is positive;
hence $|XQ_k|=|X|Q_k$ by {prf:ref}`cor-square-root`. Similarly
$|X-XQ_k|=|X|(1-Q_k)$, whose non-zero eigenvalues are the $s_i(X)>0$ with $i>k$. The sequence
$(s_{k+1}(X),s_{k+2}(X),\dots)$ has the norm of $s(X)-P_ks(X)$, by
{prf:ref}`lem-weak-majorisation`(4), and $L(s(X)-P_ks(X))\to0$ because $(e_n)$ is a basis.

(3) Since $\operatorname{Ran}X\subseteq H_0$, $X$ maps $H_0$ into itself, and since
$\operatorname{Ran}X^*\subseteq H_0$, $\ker X=(\operatorname{Ran}X^*)^\perp\supseteq H_0^\perp$.
So $X=X_0\oplus0$ with respect to $H=H_0\oplus H_0^\perp$, where $X_0=X|_{H_0}$, and
$|X|=|X_0|\oplus0$ by {prf:ref}`cor-square-root`, which gives $s(X)=s(X_0)$.
:::

:::{prf:definition} Moduli of convexity and smoothness
:label: def-moduli-convexity-smoothness

The *modulus of smoothness* and the *modulus of convexity* of a normed space $X$, with
closed unit ball $B_X$, are

$$
 \rho_X(t)=\sup\Bigl\{\frac{\|x+ty\|+\|x-ty\|}{2}-1:\|x\|=\|y\|=1\Bigr\}\quad(t>0),
$$

$$
 \delta_X(\varepsilon)=\inf\Bigl\{1-\Bigl\|\frac{x+y}{2}\Bigr\|:x,y\in B_X,\
 \|x-y\|\geq\varepsilon\Bigr\}\quad(0\leq\varepsilon\leq2)
$$

If $X$ has dimension at least $2$ over $\mathbb{R}$, taking $x$ and $y$ of norm
one with $\|x-y\|=\varepsilon$ in the definition of the modulus of convexity gives the same function. The modulus of smoothness is *of power
type $2$* if $\rho_X(t)\leq St^2$ for some constant $S$ and all $t$, and the modulus of
convexity is *of power type $p$* if $\delta_X(\varepsilon)\geq K\varepsilon^p$ for some
$K>0$ and all $\varepsilon$.
:::

:::{prf:definition} Convexity, concavity, and lower estimates
:label: def-lower-estimate

Let $1\leq p<\infty$. A Banach lattice $X$ has a *lower $p$-estimate with constant $Q$* if

$$
 \Bigl(\sum_j\|x_j\|^p\Bigr)^{1/p}\leq Q\Bigl\|\sum_jx_j\Bigr\|
$$

for all pairwise disjoint $x_1,\dots,x_m\in X$.
The real sequences in a symmetric sequence space $E$ form a Banach lattice, by part (2) of
{prf:ref}`lem-weak-majorisation`. The space $E$ is *$p$-convex*, or *$q$-concave*, with constant $M$ if this
lattice is ({prf:ref}`def-p-convex-lattice`), and $E$ has a lower $p$-estimate with constant
$Q$ if this lattice does. Since $\|x\|=\||x|\|$, the defining inequalities then hold for all
sequences $x_1,\dots,x_m$ in $E$, real or complex, with pairwise disjoint supports in the case of
lower estimates.
:::

(sec-symmetric-renorming)=
## A renorming

:::{prf:lemma} Lattice constants from the moduli
:label: lem-lattice-constants-from-moduli

Let $2\leq p<\infty$, $0\leq S<\infty$, and $K>0$, and let $E$ be a symmetric sequence space with
$\rho_E(t)\leq St^2$ for $t>0$ and $\delta_E(\varepsilon)\geq K\varepsilon^p$ for
$0\leq\varepsilon\leq2$. Put

$$
 C_0=\max\{4,2S+S^2+1\},\qquad A_0=(3C_0)^{1/2},\qquad Q_0=(2^pK)^{-1/p}.
$$

Then $E$ is $2$-convex with constant $A_0$ and has a lower $p$-estimate with constant $Q_0$.
:::

:::{prf:proof}
First, for all $x,y\in E$,

$$
 \frac{\|x+y\|^2+\|x-y\|^2}{2}\leq\|x\|^2+C_0\|y\|^2.
$$ (eq-smoothness-quadratic)

This is clear if $x=0$ or $y=0$. Otherwise let $a=\|x\|$ and $t=\|y\|/a$. If $t\leq1$, put
$m=(\|x+y\|+\|x-y\|)/(2a)$ and $d=(\|x+y\|-\|x-y\|)/(2a)$. Then $m\leq1+\rho_E(t)\leq1+St^2$ and
$|d|\leq t$, so the left-hand side of {eq}`eq-smoothness-quadratic` is
$a^2(m^2+d^2)\leq a^2(1+(2S+1)t^2+S^2t^4)\leq a^2+(2S+S^2+1)\|y\|^2$. If $t\geq1$, it is at most
$(\|x\|+\|y\|)^2\leq4\|y\|^2$.

Let $\varepsilon_1,\dots,\varepsilon_n$ be independent random signs. By
{eq}`eq-smoothness-quadratic` for $y=x_n$ and $x=\sum_{j<n}\varepsilon_jx_j$, averaged over
$\varepsilon_n$, and by induction,

$$
 \mathbb{E}\Bigl\|\sum_j\varepsilon_jx_j\Bigr\|^2\leq C_0\sum_j\|x_j\|^2.
$$

For scalars $a_j$ and $Z=\sum_j\varepsilon_ja_j$,

$$
 \mathbb{E}|Z|^2=\sum_j|a_j|^2,\qquad\mathbb{E}|Z|^4\leq3(\mathbb{E}|Z|^2)^2,\qquad
 (\mathbb{E}|Z|^2)^3\leq(\mathbb{E}|Z|)^2\,\mathbb{E}|Z|^4,
$$

the first two by expanding and the third by Hölder's inequality. Hence
$(\sum_j|a_j|^2)^{1/2}\leq3^{1/2}\mathbb{E}|Z|$. This bound, applied coordinatewise, together
with {prf:ref}`lem-weak-majorisation`(2), the triangle inequality, and the Cauchy–Schwarz
inequality, gives

$$
 \Bigl\|\Bigl(\sum_j|x_j|^2\Bigr)^{1/2}\Bigr\|
 \leq3^{1/2}\,\mathbb{E}\Bigl\|\sum_j\varepsilon_jx_j\Bigr\|
 \leq(3C_0)^{1/2}\Bigl(\sum_j\|x_j\|^2\Bigr)^{1/2}.
$$

Let $x_1,\dots,x_m$ have pairwise disjoint supports, $w_j=\sum_{i\leq j}x_i$, and $r_j=\|w_j\|$.
If $r_j>0$, the vectors $(w_{j-1}\pm x_j)/r_j$ have norm one by $1$-symmetry, their difference has
norm $2\|x_j\|/r_j\leq2$ by {prf:ref}`lem-weak-majorisation`(2), and their midpoint is
$w_{j-1}/r_j$. Hence $r_{j-1}\leq r_j(1-K(2\|x_j\|/r_j)^p)$, so
$r_j^p-r_{j-1}^p\geq r_j^{p-1}(r_j-r_{j-1})\geq2^pK\|x_j\|^p$. If $r_j=0$, then $x_j=0$ and this
inequality also holds. Summing over $j$ gives $2^pK\sum_j\|x_j\|^p\leq\|\sum_jx_j\|^p$.
:::

:::{prf:lemma} Uniform concavity
:label: lem-uniform-concavity

Let $1<p<q<\infty$. There is a constant $C_{p,q}$ such that for every $n$ and every norm $M$ on
$\mathbb{R}^n$ that is a lattice norm for the coordinatewise order and has a lower $p$-estimate
with constant one, $(\mathbb{R}^n,M)$ is $q$-concave with constant $C_{p,q}$.
:::

:::{prf:proof}
Let $r=p/(p-1)$ and $s=q/(q-1)$ be the conjugate exponents, so that $1<s<r<\infty$. We show that

$$
 C_{p,q}=\frac e{e-1}\Bigl(q+\Bigl(\frac{q(p-1)}{q-p}\Bigr)^{(p-1)/p}\Bigr)
$$

is such a constant. Let $M$ be a norm on $\mathbb{R}^n$ as in the statement. Powers, maxima, and absolute values of vectors are
taken coordinatewise, $x1_A$ has the coordinates of $x$ in $A$ and is $0$ elsewhere, $\langle x,y\rangle=\sum_ix_iy_i$, and
$M^*(y)=\max\{\langle x,y\rangle:M(x)\leq1\}$ is the dual norm.

*The dual norm.* Since $M(|x|)=M(x)$, we have $M^*(y)=\max\{\langle|x|,|y|\rangle:M(x)\leq1\}$, so $M^*$ is a lattice norm
as well. For every $x$ there is $y\geq0$ with $M^*(y)=1$ and $\langle|x|,y\rangle=M(x)$. This is clear for $x=0$. If $x\neq0$, then by
{prf:ref}`cor-norming-functionals` some $y'$ has $M^*(y')=1$ and $\langle x,y'\rangle=M(x)$, and for $y=|y'|$ we get
$M(x)\leq\langle|x|,y\rangle\leq M(x)M^*(y)=M(x)$. Moreover, if $g_1,\dots,g_m\geq0$, then

$$
 M^*\bigl(\max_jg_j\bigr)^r\leq\sum_jM^*(g_j)^r.
$$

To see this, divide $\{1,\dots,n\}$ into disjoint sets $A_1,\dots,A_m$ with $\max_jg_j=\sum_jg_j1_{A_j}$, and let $x\geq0$ with
$M(x)\leq1$. By Hölder's inequality ({prf:ref}`thm-hoelder-sums`) and the lower $p$-estimate,

$$
\begin{aligned}
 \Bigl\langle x,\max_jg_j\Bigr\rangle&=\sum_j\langle x1_{A_j},g_j\rangle\leq\sum_jM(x1_{A_j})M^*(g_j)\\
 &\leq\Bigl(\sum_jM(x1_{A_j})^p\Bigr)^{1/p}\Bigl(\sum_jM^*(g_j)^r\Bigr)^{1/r}\leq\Bigl(\sum_jM^*(g_j)^r\Bigr)^{1/r}.
\end{aligned}
$$

*Convexity of the dual norm.* We claim that

$$
 M^*\Bigl(\Bigl(\sum_jf_j^s\Bigr)^{1/s}\Bigr)\leq C_{p,q}\Bigl(\sum_jM^*(f_j)^s\Bigr)^{1/s}
$$

for all $f_1,\dots,f_m\geq0$ in $\mathbb{R}^n$. Let $\mathbb{E}$ be the integral over the cube $(0,1)^m$ with Lebesgue measure, and
$\varphi_j(\omega)=\omega_j^{-1/s}$ for $\omega\in(0,1)^m$. These functions are independent, they are integrable because $s>1$, and
$\varphi_j>t$ on a set of measure $t^{-s}$, for every $t\geq1$. If $a_1,\dots,a_m\geq0$ and $\sum_ja_j^s=1$, then the set where $\max_ja_j\varphi_j>1$ has measure
$1-\prod_j(1-a_j^s)\geq1-e^{-1}$, because $1-t\leq e^{-t}$. Hence
$(\sum_ja_j^s)^{1/s}\leq\frac e{e-1}\mathbb{E}\max_ja_j\varphi_j$, and this holds for all $a_j\geq0$ by homogeneity. We apply it in
every coordinate. With $h=\max_j\varphi_jf_j$ we get $(\sum_jf_j^s)^{1/s}\leq\frac e{e-1}\mathbb{E}h$. Since
$\langle x,\mathbb{E}h\rangle=\mathbb{E}\langle x,h\rangle\leq\mathbb{E}M^*(h)$ when $M(x)\leq1$, the left-hand side of the claim is at most
$\frac e{e-1}\mathbb{E}M^*(h)$.

The claim is clear if all $f_j$ are $0$. Otherwise we may assume, by homogeneity, that the numbers $b_j=M^*(f_j)$ satisfy $\sum_jb_j^s=1$;
so $b_j\leq1$. Let $\varphi_j'=\varphi_j$ where
$\varphi_jb_j\leq1$ and $\varphi_j'=0$ elsewhere, and $\varphi_j''=\varphi_j-\varphi_j'$. Then
$h\leq\max_j\varphi_j'f_j+\sum_j\varphi_j''f_j$. If $b_j>0$, then

$$
\begin{aligned}
 b_j^r\,\mathbb{E}(\varphi_j')^r&=b_j^r\int_1^{1/b_j}st^{r-s-1}\,dt\leq\frac s{r-s}b_j^s,\\
 b_j\,\mathbb{E}\varphi_j''&=b_j\int_{1/b_j}^\infty st^{-s}\,dt=\frac s{s-1}b_j^s,
\end{aligned}
$$

and if $b_j=0$, then $f_j=0$. So the inequality for maxima and the triangle inequality give

$$
\begin{aligned}
 \mathbb{E}M^*(h)&\leq\Bigl(\mathbb{E}M^*\bigl(\max_j\varphi_j'f_j\bigr)^r\Bigr)^{1/r}+\sum_jb_j\,\mathbb{E}\varphi_j''\\
 &\leq\Bigl(\sum_jb_j^r\,\mathbb{E}(\varphi_j')^r\Bigr)^{1/r}+\frac s{s-1}\leq\Bigl(\frac s{r-s}\Bigr)^{1/r}+\frac s{s-1}.
\end{aligned}
$$

Here $s/(s-1)=q$, $s/(r-s)=q(p-1)/(q-p)$, and $1/r=(p-1)/p$, which proves the claim.

*Duality.* Let $x_1,\dots,x_m\in\mathbb{R}^n$, not all $0$. Choose $c_j\geq0$ with $\sum_jc_j^s=1$ and
$\sum_jc_jM(x_j)=(\sum_jM(x_j)^q)^{1/q}$, and $y_j\geq0$ with $M^*(y_j)=1$ and $\langle|x_j|,y_j\rangle=M(x_j)$. Hölder's inequality in
every coordinate and the claim for $f_j=c_jy_j$ give

$$
\begin{aligned}
 \Bigl(\sum_jM(x_j)^q\Bigr)^{1/q}&=\sum_j\langle|x_j|,c_jy_j\rangle\\
 &\leq\Bigl\langle\Bigl(\sum_j|x_j|^q\Bigr)^{1/q},\Bigl(\sum_j(c_jy_j)^s\Bigr)^{1/s}\Bigr\rangle\\
 &\leq M\Bigl(\Bigl(\sum_j|x_j|^q\Bigr)^{1/q}\Bigr)\,C_{p,q}\Bigl(\sum_jc_j^s\Bigr)^{1/s}\\
 &=C_{p,q}M\Bigl(\Bigl(\sum_j|x_j|^q\Bigr)^{1/q}\Bigr).
\end{aligned}
$$
:::

:::{prf:lemma} Renorming with constants one
:label: lem-symmetric-renorming

Let $2\leq p<q<\infty$, and let $E$ be a symmetric sequence space that is $2$-convex with
constant $A$ and has a lower $p$-estimate with constant $Q$. There is a symmetric norm $N$ on $E$
such that

1. $e^{-1}A^{-1}\|x\|\leq N(x)\leq eC_{p,q}Q\|x\|$ for $x\in E$, where $C_{p,q}$ is as in
   {prf:ref}`lem-uniform-concavity`;
2. $(E,N)$ is $2$-convex, $q$-concave, and has a lower $p$-estimate, all with constant one;
3. for every $r$, the function $N^2$ is infinitely differentiable on $(0,\infty)^r$, the set of
   sequences supported in $\{1,\dots,r\}$ with positive coordinates there.
:::

:::{prf:proof}
All functions below are defined on $c_{00}$; for nonnegative $z\in c_{00}$, $\sqrt z$ and $z^{1/q}$
are taken coordinatewise. A *symmetric lattice norm* on $c_{00}$ is a norm $\Lambda$ with
$\Lambda(x)\leq\Lambda(y)$ whenever $|x|\leq|y|$ and invariant under permutations and changes of
phase of the coordinates.

*Step 1.* For nonnegative $z\in c_{00}$ put $g(z)=\|\sqrt z\|^2$, and for $z\in c_{00}$ put

$$
 G_0(z)=\inf\Bigl\{\sum_jg(z_j):z_j\geq0,\ |z|\leq\sum_jz_j\Bigr\},
$$

over finite families. If $|z|\leq\sum_jz_j$, then by $2$-convexity

$$
 g(|z|)\leq\Bigl\|\Bigl(\sum_j|\sqrt{z_j}|^2\Bigr)^{1/2}\Bigr\|^2\leq A^2\sum_jg(z_j),
$$

so $A^{-2}g(|z|)\leq G_0(z)\leq g(|z|)$. Since $g$ is positively homogeneous and symmetric, $G_0$ is
a symmetric lattice norm: subadditivity holds because families for $z$ and $z'$ together form a
family for $z+z'$. Put $N_0(x)=G_0(|x|^2)^{1/2}$. From
$(|x|+|y|)^2\leq(1+s)|x|^2+(1+s^{-1})|y|^2$ for $s>0$ one gets $N_0(x+y)\leq N_0(x)+N_0(y)$, so
$N_0$ is a symmetric lattice norm, and $A^{-1}\|x\|\leq N_0(x)\leq\|x\|$. It is $2$-convex with
constant one, since $G_0(\sum_j|x_j|^2)\leq\sum_jG_0(|x_j|^2)$. It has a lower $p$-estimate with
constant $L_0=QA$.

*Step 2.* Put $r=p/2\geq1$ and

$$
 G_1(z)=\sup_{\mathcal P}\Bigl(\sum_{B\in\mathcal P}G_0(z1_B)^r\Bigr)^{1/r},
$$

over finite partitions $\mathcal P$ of $\mathbb{N}$. By Minkowski's inequality in $\ell^r$, $G_1$ is
a symmetric lattice norm. For disjointly supported $z,z'$, a partition for $z$ and one for $z'$
combine to a partition for $z+z'$, so $G_1(z+z')^r\geq G_1(z)^r+G_1(z')^r$. As
$G_0(z1_B)^r=N_0(\sqrt{|z|}1_B)^p$, one has $G_0\leq G_1\leq L_0^2G_0$. Put
$M(x)=G_1(|x|^2)^{1/2}$. As in Step 1, $M$ is a symmetric lattice norm that is $2$-convex with
constant one, and it has a lower $p$-estimate with constant one. Moreover

$$
 A^{-1}\|x\|\leq M(x)\leq Q\|x\|,
$$ (eq-renorming-M)

since $M\geq N_0$ and

$$
 M(x)=\sup_{\mathcal P}\Bigl(\sum_{B\in\mathcal P}N_0(x1_B)^p\Bigr)^{1/p}
 \leq\sup_{\mathcal P}\Bigl(\sum_{B\in\mathcal P}\|x1_B\|^p\Bigr)^{1/p}\leq Q\|x\|.
$$

*Step 3.* By {prf:ref}`lem-uniform-concavity`, applied to the restrictions of $M$ to the
sequences supported in $\{1,\dots,n\}$, $M$ is $q$-concave with constant $C_{p,q}$ on $c_{00}$. Put

$$
 N_1(x)=\sup\Bigl\{\Bigl(\sum_jM(x_j)^q\Bigr)^{1/q}:\sum_j|x_j|^q=|x|^q\Bigr\},
$$

over finite families in $c_{00}$. Writing $|x_j|=\alpha_j|x|$ with nonnegative sequences
$\alpha_j$ such that $\sum_j\alpha_j^q=1$ (off the support of $x$, put $\alpha_1=1$ and
$\alpha_j=0$ for $j>1$), the supremum is over $(\sum_jM(\alpha_jx)^q)^{1/q}$, which for fixed
$\alpha_j$ is a seminorm in $x$; hence $N_1$ is a
symmetric lattice norm, and $M\leq N_1\leq C_{p,q}M$. Joining families shows that $N_1$ is
$q$-concave with constant one: if $\sum_i|x_{j,i}|^q=|x_j|^q$ for each $j$, then
$\sum_{j,i}|x_{j,i}|^q=\sum_j|x_j|^q$. It is $2$-convex with constant one: for $z=(\sum_k|x_k|^2)^{1/2}$
and fixed $\alpha_j$, by $2$-convexity of $M$ and the inequality
$\ell^q(\ell^2)\leq\ell^2(\ell^q)$ for $q\geq2$,

$$
\begin{aligned}
 \Bigl(\sum_jM(\alpha_jz)^q\Bigr)^{1/q}
 &\leq\Bigl(\sum_j\Bigl(\sum_kM(\alpha_jx_k)^2\Bigr)^{q/2}\Bigr)^{1/q}\\
 &\leq\Bigl(\sum_k\Bigl(\sum_jM(\alpha_jx_k)^q\Bigr)^{2/q}\Bigr)^{1/2}
 \leq\Bigl(\sum_kN_1(x_k)^2\Bigr)^{1/2}.
\end{aligned}
$$

It has a lower $p$-estimate with constant one. Let $x,y$ be disjointly supported, and let
$(x_i)$ and $(y_j)$ be families with $\sum_i|x_i|^q=|x|^q$ and $\sum_j|y_j|^q=|y|^q$. Put
$a_i=M(x_i)$, $b_j=M(y_j)$, $a=(\sum_ia_i^q)^{1/q}$, and $b=(\sum_jb_j^q)^{1/q}$, and assume
$a,b>0$, the other cases being trivial. The sequences
$z_{ij}=(b_j/b)x_i+(a_i/a)y_j$ satisfy $\sum_{i,j}|z_{ij}|^q=|x|^q+|y|^q=|x+y|^q$, and by the
lower $p$-estimate of $M$,
$M(z_{ij})\geq((b_ja_i/b)^p+(a_ib_j/a)^p)^{1/p}=a_ib_j(a^{-p}+b^{-p})^{1/p}$. Hence

$$
 N_1(x+y)\geq\Bigl(\sum_{i,j}M(z_{ij})^q\Bigr)^{1/q}\geq ab(a^{-p}+b^{-p})^{1/p}=(a^p+b^p)^{1/p},
$$

and taking suprema gives $N_1(x+y)^p\geq N_1(x)^p+N_1(y)^p$; induction gives the lower
$p$-estimate for finitely many disjoint vectors.

*Step 4.* Fix an infinitely differentiable probability density on $\mathbb{R}$ supported in
$[-1,1]$, let $t_1,t_2,\dots$ be independent random variables with this density, put
$\Delta_tx=(e^{t_i}x_i)_i$ and

$$
 N(x)=\bigl(\mathbb{E}N_1(\Delta_tx)^2\bigr)^{1/2}.
$$

This is a symmetric lattice norm with $e^{-1}N_1\leq N\leq eN_1$; with {eq}`eq-renorming-M` this
gives (1) on $c_{00}$. For $x\in(0,\infty)^r$ and $u_i=\log x_i$, $N(x)^2$ is the convolution of
the continuous function $u\mapsto N_1((e^{u_i})_{i\leq r})^2$ on $\mathbb{R}^r$ with an
infinitely differentiable density with compact support, which gives (3). Since $\Delta_t$ commutes
with the lattice operations, $2$-convexity with constant one follows by averaging the squares of
the inequalities for $N_1$. For $q$-concavity, by the inequality
$\ell^q(L^2)\leq L^2(\ell^q)$ for $q\geq2$,

$$
 \Bigl(\sum_kN(x_k)^q\Bigr)^{1/q}\leq\Bigl(\mathbb{E}\Bigl(\sum_kN_1(\Delta_tx_k)^q\Bigr)^{2/q}\Bigr)^{1/2}
 \leq N\Bigl(\Bigl(\sum_k|x_k|^q\Bigr)^{1/q}\Bigr).
$$

For disjointly supported $x,y$, by the lower $p$-estimate of $N_1$ and the inequality
$\ell^p(L^2)\leq L^2(\ell^p)$ for $p\geq2$,
$N(x+y)\geq(\mathbb{E}(N_1(\Delta_tx)^p+N_1(\Delta_ty)^p)^{2/p})^{1/2}\geq(N(x)^p+N(y)^p)^{1/p}$, and
induction gives the lower $p$-estimate for finitely many disjoint vectors.

Finally, $N$ is equivalent to the norm of $E$ on $c_{00}$, so it extends to an equivalent norm on
$E$. The $1$-symmetry of $(e_n)$ under $N$, and the inequalities of (2), pass from $c_{00}$ to $E$
by continuity, since $\|x-x1_F\|\leq\|x-P_mx\|$ whenever $F\supseteq\{1,\dots,m\}$, by
{prf:ref}`lem-weak-majorisation`(2).
:::

(sec-ideal-convexity)=
## Convexity of the operator ideal

:::{prf:lemma} Concavification
:label: lem-concavification

Let $E$ be a symmetric sequence space, with norm $N$, that is $2$-convex with constant one. For
$z\in c_{00}$ put $G(z)=N(\sqrt{|z|})^2$, where $\sqrt{|z|}=(|z_n|^{1/2})_n$.

1. $G$ is a norm on $c_{00}$, $G(\sum_n\theta_nz_{\pi(n)}e_n)=G(z)$ for every permutation $\pi$
   of $\mathbb{N}$ and all scalars $\theta_n$ of modulus one, and $G(z)\leq G(w)$ whenever
   $|z|\leq|w|$.
2. For every $n$, $X\mapsto G(s(X))$ is a norm on $n\times n$ matrices, and
   $N(X)^2=G(s(X^*X))$.
3. If $2\leq p<\infty$ and $E$ has a lower $p$-estimate with constant one, then
   $G(z+z')^{p/2}\geq G(z)^{p/2}+G(z')^{p/2}$ for all $z,z'\in c_{00}$ with disjoint supports.

:::

:::{prf:proof}
(1) For nonnegative $z,z'\in c_{00}$, $2$-convexity with constant one, applied to $\sqrt z$ and
$\sqrt{z'}$, gives $N(\sqrt{z+z'})^2\leq N(\sqrt z)^2+N(\sqrt{z'})^2$. The invariance follows from
$1$-symmetry and the monotonicity from {prf:ref}`lem-weak-majorisation`(2). For arbitrary
$z,z'\in c_{00}$, $|z+z'|\leq|z|+|z'|$, so $G(z+z')\leq G(|z|+|z'|)\leq G(z)+G(z')$. Clearly
$G(tz)=|t|G(z)$, and $G(z)=0$ only if $z=0$.

(2) By (1), $G$ satisfies the hypothesis on $\Lambda$ in {prf:ref}`lem-weak-majorisation`(1). For
$n\times n$ matrices $X$ and $Y$, the partial sums of $s(X+Y)$ are bounded by those of
$s(X)+s(Y)$ by {prf:ref}`lem-singular-value-inequalities`(3), so
$G(s(X+Y))\leq G(s(X)+s(Y))\leq G(s(X))+G(s(Y))$. Homogeneity is clear, and $G(s(X))=0$ only if
$X=0$. Finally $s(X^*X)=(s_i(X)^2)_i$, so $G(s(X^*X))=N(s(X))^2$.

(3) The sequences $\sqrt{|z|}$ and $\sqrt{|z'|}$ have disjoint supports and sum to
$\sqrt{|z+z'|}$, so the lower $p$-estimate gives

$$
 N(\sqrt{|z+z'|})^p\geq N(\sqrt{|z|})^p+N(\sqrt{|z'|})^p.
$$
:::

:::{prf:lemma} A Clarkson inequality
:label: lem-ideal-clarkson

Let $2\leq p<\infty$, let $E$ be a symmetric sequence space, with norm $N$, that is $2$-convex and
has a lower $p$-estimate, both with constant one, and let $H$ be a Hilbert space. For all
$A,B\in S_E(H)$,

$$
 N(A+B)^p+N(A-B)^p\geq2N(A)^p+2N(B)^p.
$$

Consequently, with $k_p=1/(p2^p)$,

$$
 \delta_{S_E(H)}(\varepsilon)\geq1-\bigl(1-(\varepsilon/2)^p\bigr)^{1/p}\geq k_p\varepsilon^p
 \qquad(0\leq\varepsilon\leq2)
$$
:::

:::{prf:proof}
By {prf:ref}`prop-symmetric-ideal-norm`(2) and (3) and continuity it suffices to treat
$n\times n$ matrices $A$ and $B$. Let $G$ be as in {prf:ref}`lem-concavification`, write
$G(X)=G(s(X))$ for matrices $X$, and put $r=p/2$.

For positive matrices $X$ and $Y$, the partial sums of the decreasing rearrangement of the
concatenation of $s(X)$ and $s(Y)$ are bounded by those of $s(X+Y)$. Indeed, $k$ largest terms of
the concatenation are $\operatorname{Tr}(P_XX)+\operatorname{Tr}(P_YY)$ for spectral projections
$P_X$ of $X$ and $P_Y$ of $Y$ whose ranks add up to $k$. If $P$ is the projection onto the sum of
their ranges, then $P$ has rank at most $k$, $\operatorname{Tr}(PX)\geq\operatorname{Tr}(P_XX)$,
and $\operatorname{Tr}(PY)\geq\operatorname{Tr}(P_YY)$ since $X,Y\geq0$, and
$\operatorname{Tr}(P(X+Y))\leq\sum_{i\leq k}s_i(X+Y)$ by
{prf:ref}`lem-singular-value-inequalities`(5); for $k>n$ use
$\operatorname{Tr}X+\operatorname{Tr}Y=\operatorname{Tr}(X+Y)$. By
{prf:ref}`lem-weak-majorisation`(1), applied to $\Lambda=G$, and
{prf:ref}`lem-concavification`(3), applied to copies of $s(X)$ and $s(Y)$ with disjoint supports,

$$
 G(X+Y)^r\geq G(X)^r+G(Y)^r.
$$ (eq-positive-superadditive)

By {prf:ref}`lem-concavification`(2), $N(X)^2=G(X^*X)$. By the triangle inequality for $G$, the identity
$(A+B)^*(A+B)+(A-B)^*(A-B)=2(A^*A+B^*B)$, and {eq}`eq-positive-superadditive`,

$$
 N(A+B)^2+N(A-B)^2\geq2G(A^*A+B^*B)\geq2\bigl(N(A)^p+N(B)^p\bigr)^{2/p}.
$$

Since $r\geq1$, the power mean inequality gives

$$
 \Bigl(\frac{N(A+B)^p+N(A-B)^p}2\Bigr)^{2/p}\geq\frac{N(A+B)^2+N(A-B)^2}2,
$$

which proves the first assertion. If
$U,V\in B_{S_E(H)}$ and $N(U-V)\geq\varepsilon$, the first assertion for $A=(U+V)/2$ and
$B=(U-V)/2$ gives $2\geq2N((U+V)/2)^p+2(\varepsilon/2)^p$, and
$(1-u)^{1/p}\leq1-u/p$ for $0\leq u\leq1$.
:::

:::{prf:lemma} Monotonicity of duality maps
:label: lem-duality-gap

Let $2\leq p<\infty$ and $k>0$, and let $X$ be a real or complex normed space with
$\delta_X(\varepsilon)\geq k\varepsilon^p$ for $0\leq\varepsilon\leq2$. For every $x\in X$ let
$J_x$ be a real-linear functional on $X$ with $J_x(x)=\|x\|^2$ and $|J_x(y)|\leq\|x\|\|y\|$ for
all $y$. Then for every $R>0$ and all $x,y\in X$ with $\|x\|,\|y\|\leq R$,

$$
 (J_x-J_y)(x-y)\geq2^{2-p}kR^{2-p}\|x-y\|^p
$$
:::

:::{prf:proof}
We may assume $X\neq\{0\}$. Put $d=\|x-y\|$. Since $k2^p\leq\delta_X(2)\leq1$ and $p\geq2$, one has $2^{2-p}k\leq1$ and
$k\leq1/4$. If $y=0$, then $(J_x-J_y)(x-y)=d^2=d^pd^{2-p}\geq R^{2-p}d^p$, and similarly if $x=0$.
Otherwise we may assume $\|x\|=r\geq s=\|y\|>0$; write $x=ru$, $y=sv$ with unit vectors $u,v$, and
$j_u=J_x/r$, $j_v=J_y/s$, so that $j_u(u)=1$ and $|j_u(w)|\leq\|w\|$ for all $w$. From $\|(u+v)/2\|\leq1-\delta_X(\|u-v\|)$ one gets
$1+j_u(v)=j_u(u+v)\leq\|u+v\|\leq2-2\delta_X(\|u-v\|)$, so $j_u(v)\leq1-2k\|u-v\|^p$, and likewise for
$j_v(u)$. Hence

$$
 (J_x-J_y)(x-y)=r^2+s^2-rs\bigl(j_u(v)+j_v(u)\bigr)\geq(r-s)^2+4rsk\|u-v\|^p.
$$

Now $d\leq(r-s)+s\|u-v\|$ and $d\leq2R$. If $r-s\geq d/2$, the first term is at least
$d^2/4\geq2^{-p}R^{2-p}d^p\geq2^{2-p}kR^{2-p}d^p$. Otherwise $s\|u-v\|\geq d/2$, and the second
term is at least $4ks^{2-p}(d/2)^p\geq2^{2-p}kR^{2-p}d^p$.
:::

(sec-positive-spectral-map)=
## The positive spectral map

:::{prf:lemma} Second derivatives of a symmetric norm
:label: lem-symmetric-hessians

Let $2<q<\infty$, let $E$ be a symmetric sequence space, with norm $N$, that is $2$-convex and
$q$-concave, both with constant one, and let $r\geq1$ be such that $\varphi=N^2/2$ is twice
differentiable on $(0,\infty)^r$. For $x\in(0,\infty)^r$ put $J=\nabla\varphi(x)$ and
$D=\operatorname{diag}(D_1,\dots,D_r)$ with $D_i=J_i/x_i$. Then $D_i>0$ for all $i$,
$D\leq\nabla^2\varphi(x)\leq(q-1)D$ as quadratic forms on $\mathbb{R}^r$,

$$
 \sum_iD_i|v_i|^2\leq N(v)^2\qquad(v\in\mathbb{R}^r),
$$

and if $x_i\geq x_j$, then

$$
 1\leq\frac{D_i}{D_j}\leq\Bigl(\frac{x_i}{x_j}\Bigr)^{q-2}
$$
:::

:::{prf:proof}
On nonnegative $z\in\mathbb{R}^r$ the function $g(z)=N(\sqrt z)^2$ is the restriction of the norm
$G$ of {prf:ref}`lem-concavification`, so it is convex and positively homogeneous of degree one.
Its gradient at $z=x^2$ is $(D_i)_i$, and with $B=\operatorname{diag}(x_i)$ the chain rule gives
$\nabla^2g(x^2)=\frac12B^{-1}(\nabla^2\varphi(x)-D)B^{-1}$, so $\nabla^2\varphi(x)\geq D$. By convexity and Euler's identity
$g(w)\geq\sum_iD_iw_i$ for $w\geq0$; with $w_i=|v_i|^2$ this gives $\sum_iD_i|v_i|^2\leq N(v)^2$.

The function $h(w)=N(w^{1/q})^q$ on nonnegative $w\in\mathbb{R}^r$ is positively homogeneous of
degree one and, by $q$-concavity with constant one, superadditive; hence it is concave. With
$W=\operatorname{diag}(x_i^{1-q})$ the chain rule gives

$$
 \nabla^2h(x^q)=\frac{N(x)^{q-2}}{q}W\Bigl(\nabla^2\varphi(x)-(q-1)D+(q-2)\frac{JJ^{\mathsf T}}{N(x)^2}\Bigr)W,
$$

which is negative semidefinite, so $\nabla^2\varphi(x)\leq(q-1)D$. For $t>0$, superadditivity and concavity give
$tN(e_i)^q\leq h(x^q+te_i)\leq h(x^q)+t\,\partial_ih(x^q)$, so
$\partial_ih(x^q)\geq N(e_i)^q>0$ as $t\to\infty$; since
$\partial_ih(x^q)=N(x)^{q-2}D_ix_i^{2-q}$, this gives $D_i>0$.

Let $x_i\geq x_j$ and let $z'$ be obtained from $z=x^2$ by exchanging the coordinates $i$ and $j$.
Then $g(z')=g(z)$ by symmetry, and convexity gives $0\geq(D_j-D_i)(z_i-z_j)$, so $D_i\geq D_j$
if $x_i>x_j$; if $x_i=x_j$, then $D_i=D_j$ by symmetry. The same argument for the concave
symmetric function $h$ gives $D_ix_i^{2-q}\leq D_jx_j^{2-q}$.
:::

:::{prf:proposition} The positive spectral map
:label: prop-positive-spectral-map

Let $2\leq p<q<\infty$, and let $E$ be a symmetric sequence space, with norm $N$, that is
$2$-convex, $q$-concave, and has a lower $p$-estimate, all with constant one, such that $N^2$ is
infinitely differentiable on $(0,\infty)^r$ for every $r$. For $a\in(0,\infty)^r$ let $J(a)$ be
the gradient of $N^2/2$ on $(0,\infty)^r$ at $a$ and $f_i(a)=(a_iJ_i(a))^{1/2}$. Let $H$ be a
Hilbert space. For a positive finite-rank operator $A$ on $H$, with non-zero eigenvalues
$a_1,\dots,a_r$ counted with multiplicity and orthonormal eigenvectors $u_1,\dots,u_r$, put

$$
 \mathcal{F}(A)=\sum_{i\leq r}f_i(a)\langle\cdot,u_i\rangle u_i.
$$

Then $\mathcal{F}(A)$ does not depend on the choice of the $u_i$, and $\mathcal{F}$ extends
uniquely to a continuous map from the positive operators in $S_E(H)$ to $S_2(H)$ such that, for
all positive $A,B\in S_E(H)$ and every $R>0$ with $R\geq\max\{N(A),N(B)\}$,

$$
\begin{aligned}
 \|\mathcal{F}(A)-\mathcal{F}(B)\|_{\mathrm{HS}}&\leq\frac q{\sqrt2}N(A-B),\\
 \|\mathcal{F}(A)-\mathcal{F}(B)\|_{\mathrm{HS}}^2&\geq2^{2-p}k_pR^{2-p}N(A-B)^p,
\end{aligned}
$$

where $k_p=1/(p2^p)$.
:::

:::{prf:proof}
*Matrices.* Fix $n$. By symmetry of $N$, $f(a\circ\pi)=f(a)\circ\pi$ for every permutation
$\pi$, so $f_i(a)=f_j(a)$ if $a_i=a_j$; hence $\mathcal{F}_n(A)=U\operatorname{diag}(f(a))U^*$, for
a positive definite $n\times n$ matrix $A=U\operatorname{diag}(a)U^*$ with $U$ unitary, does not
depend on the choice of $U$ and of the order of the eigenvalues. Similarly
$\mathcal{J}_n(A)=U\operatorname{diag}(J(a))U^*$ is well defined. Both maps are continuous: if
$A_k\to A$, every subsequence of $(A_k)$ has a further subsequence along which the unitaries $U_k$
and the decreasingly ordered eigenvalue vectors $a^{(k)}$ converge, to $U$ and $a$ with
$A=U\operatorname{diag}(a)U^*$. By Euler's identity
$\|\mathcal{F}_n(A)\|_{\mathrm{HS}}^2=\sum_ia_iJ_i(a)=N(A)^2$. By
{prf:ref}`lem-symmetric-hessians`, $J_i(a)=a_iD_i(a)$ with $D_i(a)>0$ and $f_i(a)=a_iD_i(a)^{1/2}$.

*The differential.* Let $A$ have simple spectrum, let $T$ be self-adjoint, and
$A(t)=A+tT$. For $t$ near $0$ the eigenvalues $a_i(t)$ of $A(t)$ are simple roots of its
characteristic polynomial, so they depend smoothly on $t$, and so do the eigenprojections
$P_i(t)=\prod_{j\neq i}(A(t)-a_j(t))/(a_i(t)-a_j(t))$. Differentiating $P_i^2=P_i$ and
$\sum_iP_i=1$ shows that $P_kP_i'P_l=0$ unless $i\in\{k,l\}$, that $P_kP_k'P_k=0$, and that
$P_kP_k'P_l=-P_kP_l'P_l$ for $k\neq l$. Differentiating $A(t)=\sum_ia_iP_i$ and
$\mathcal{F}_n(A(t))=\sum_if_i(a)P_i$ at $t=0$ therefore gives, for $k\neq l$,

$$
 P_kTP_l=(a_k-a_l)P_kP_k'P_l,\qquad
 P_k\,d\mathcal{F}_n(T)\,P_l=\frac{f_k(a)-f_l(a)}{a_k-a_l}P_kTP_l,
$$

and $P_k\,d\mathcal{F}_n(T)\,P_k=(df_a(\tau))_kP_k$, where $\tau_i=a_i'(0)$ and
$P_kTP_k=\tau_kP_k$. In an orthonormal eigenbasis of $A$, write $T_{kl}$ for the entries of $T$.
By the chain rule, $df_a=\frac12D^{-1/2}(D+\nabla^2\varphi(a))$, with $D$ and $\varphi$ as in
{prf:ref}`lem-symmetric-hessians` at $x=a$; as $D^{-1/2}\nabla^2\varphi(a)D^{-1/2}$ has eigenvalues in
$[1,q-1]$, $\|df_a(\tau)\|^2\leq\frac{q^2}4\sum_kD_k|\tau_k|^2$. Let $D$ also denote the
matrix $\operatorname{diag}(D_1,\dots,D_n)$ in the eigenbasis. If $a_k>a_l$ and $t=a_l/a_k$, then
$D_l\leq D_k$ and $D_l\geq D_kt^{q-2}$ by {prf:ref}`lem-symmetric-hessians`, so

$$
 0\leq\frac{f_k-f_l}{a_k-a_l}\leq D_k^{1/2}\frac{1-t^{q/2}}{1-t}\leq\frac q2\max\{D_k,D_l\}^{1/2}.
$$

Hence, using $\|X\|_{\mathrm{HS}}^2=\sum_{k,l}|X_{kl}|^2$,

$$
 \|d\mathcal{F}_n(T)\|_{\mathrm{HS}}^2\leq\frac{q^2}4\sum_kD_k|T_{kk}|^2
 +\frac{q^2}2\sum_{k<l}\max\{D_k,D_l\}|T_{kl}|^2\leq\frac{q^2}2\operatorname{Tr}(DT^2),
$$

since $\operatorname{Tr}(DT^2)=\sum_kD_k|T_{kk}|^2+\sum_{k<l}(D_k+D_l)|T_{kl}|^2$. Finally, let $G$
be as in {prf:ref}`lem-concavification` and $d=((T^2)_{kk})_k$. The inequality of
{prf:ref}`lem-symmetric-hessians` with $v=\sqrt d$ gives
$\operatorname{Tr}(DT^2)=\sum_kD_kd_k\leq G(d)$. The diagonal $d$ of the positive matrix $T^2$ is
weakly majorised by $s(T^2)$ ({prf:ref}`lem-singular-value-inequalities`(5)), so by
{prf:ref}`lem-weak-majorisation`(1), applied to $\Lambda=G$,
$\operatorname{Tr}(DT^2)\leq G(s(T^2))=N(T)^2$. Thus
$\|d\mathcal{F}_n(T)\|_{\mathrm{HS}}\leq(q/\sqrt2)N(T)$.

*Upper estimate for matrices.* Let $A,B$ be positive definite and suppose $A$ has simple
spectrum. On the segment $A(t)=(1-t)A+tB$ the discriminant of the characteristic polynomial is a
polynomial in $t$ that does not vanish at $0$, so it has finitely many zeros. Integrating the
bound on the differential over the complementary intervals and using continuity gives
$\|\mathcal{F}_n(A)-\mathcal{F}_n(B)\|_{\mathrm{HS}}\leq(q/\sqrt2)N(A-B)$, and by continuity this
holds for all positive definite $A,B$. So $\mathcal{F}_n$ extends uniquely to a continuous map on
positive semidefinite matrices with the same bound.

*Compatibility.* Let $a\in(0,\infty)^r$ and $r<n$, and let $\eta\downarrow0$. The gradients of
the convex function $N^2/2$ on $\mathbb{R}^n$ at $(a,\eta,\dots,\eta)$ are bounded, and every
cluster point is a subgradient at $(a,0,\dots,0)$, whose first $r$ coordinates form a subgradient
of the differentiable restriction to $(0,\infty)^r$ at $a$, hence equal $J(a)$. The other
coordinates of $f$ at $(a,\eta,\dots,\eta)$ are $(\eta J_i)^{1/2}\to0$. Hence the value of the
extended $\mathcal{F}_n$ at a positive semidefinite matrix is $\mathcal{F}(A)$ computed from its
non-zero eigenvalues as in the statement. In particular $\mathcal{F}(A)$ is well defined for positive
finite-rank operators on $H$, and $\mathcal{F}_n$ agrees with $\mathcal{F}$ on every
finite-dimensional subspace.

*Lower estimate for matrices.* Let $A=\sum_ia_iu_iu_i^*$ and $B=\sum_jb_jv_jv_j^*$ be positive
definite, with $\alpha_i=J_i(a)$, $\beta_j=J_j(b)$, and $w_{ij}=|\langle u_i,v_j\rangle|^2$, so that
$\sum_iw_{ij}=\sum_jw_{ij}=1$. Expanding both traces,

$$
\begin{aligned}
 &\|\mathcal{F}_n(A)-\mathcal{F}_n(B)\|_{\mathrm{HS}}^2
 -\operatorname{Tr}\bigl((A-B)(\mathcal{J}_n(A)-\mathcal{J}_n(B))\bigr)\\
 &\qquad=\sum_{i,j}w_{ij}\bigl(a_i\beta_j+b_j\alpha_i-2(a_ib_j\alpha_i\beta_j)^{1/2}\bigr)\geq0
\end{aligned}
$$

by the inequality between arithmetic and geometric means. Put
$J_A(X)=\operatorname{Re}\operatorname{Tr}(X\mathcal{J}_n(A))$. Then $J_A(A)=\sum_ia_iJ_i(a)=N(A)^2$ by
Euler's identity. In an eigenbasis of $A$,
$|J_A(X)|\leq\sum_iJ_i(a)|X_{ii}|$; the vector $d=(|X_{ii}|)_i$ satisfies $N(d)\leq N(X)$ by
{prf:ref}`lem-singular-value-inequalities`(5) and {prf:ref}`lem-weak-majorisation`(1), and
$\sum_iJ_i(a)d_i=N(a)\lim_{t\downarrow0}(N(a+td)-N(a))/t\leq N(a)N(d)$. So
$|J_A(X)|\leq N(A)N(X)$. By {prf:ref}`lem-ideal-clarkson` the modulus of convexity of the
matrices with the norm $N$ is at least $k_p\varepsilon^p$, and {prf:ref}`lem-duality-gap`, with
the functional $J_X$ above at each positive definite matrix $X$, and
$Y\mapsto N(X)\operatorname{Re}\psi_X(Y)$ at every other matrix $X$, where $\psi_X$ is a functional
as in {prf:ref}`cor-norming-functionals` for the norm $N$ with $\psi_X(X)=N(X)$, gives the
lower estimate
for positive definite $A,B$, and by continuity for positive semidefinite ones.

*Operators.* Let $A,B$ be positive finite-rank operators on $H$. Both estimates hold for them,
computed in a finite-dimensional subspace containing their ranges, by compatibility and
{prf:ref}`prop-symmetric-ideal-norm`(3). Let $A\geq0$
in $S_E(H)$. The operators $A_k=AQ_k$ of {prf:ref}`prop-symmetric-ideal-norm`(2) are
positive, of finite rank, and $N(A-A_k)\to0$. By the upper estimate $(\mathcal{F}(A_k))$ is a
Cauchy sequence in $S_2(H)$; let $\mathcal{F}(A)$ be its limit. By the upper estimate this does
not depend on the approximating sequence, it agrees with the definition when $A$ has finite rank,
and both estimates pass to the limit, since $N(A_k-B_k)\to N(A-B)$. Uniqueness follows from the
density of the positive finite-rank operators among the positive operators in $S_E(H)$.
:::

The norm of $\ell^p$, for $2\leq p<q$, satisfies the hypotheses of
{prf:ref}`prop-positive-spectral-map`. Its gradient is
$J(a)=\|a\|_p^{2-p}(a_i^{p-1})_i$, so $\mathcal{F}(A)=\|A\|_p^{1-p/2}A^{p/2}$ for positive
$A\neq0$, a homogeneous form of the noncommutative Mazur map.

(sec-ideal-absolute-value)=
## Absolute values and a positive dilation

:::{prf:lemma} A multiplier estimate
:label: lem-davies-multiplier

For every $1<s<\infty$ there is a constant $\gamma_s$ with the following property. For all $n$,
all $\lambda_1,\dots,\lambda_n>0$ and $\mu_1,\dots,\mu_n>0$, and every complex $n\times n$ matrix
$C$, the matrix $C'$ with entries
$C'_{ij}=\frac{\lambda_i-\mu_j}{\lambda_i+\mu_j}C_{ij}$ satisfies
$\|C'\|_s\leq\gamma_s\|C\|_s$.
:::

:::{prf:proof}
All matrices are complex and square, $N$ is their size, and $s'=s/(s-1)$. The constants below do not depend on $N$. By
{prf:ref}`prop-symmetric-ideal-norm`(1), $\|\cdot\|_s$ is a norm for $1\leq s<\infty$.

*Products.* For all $N\times N$ matrices $A$ and $B$ and every $m$,

$$
 |\operatorname{Tr}(AB)|\leq\sum_is_i(A)s_i(B),\qquad\sum_{i\leq m}s_i(AB)\leq\sum_{i\leq m}s_i(A)s_i(B).
$$

Let $A=V|A|$ be the polar decomposition ({prf:ref}`thm-polar-decomposition`), let $P_k$ be the projection onto the span of the first
$k$ vectors of an orthonormal basis of eigenvectors of $|A|$ for the eigenvalues $s_1(A)\geq\dots\geq s_N(A)$, and let $s_{N+1}(A)=0$.
Then $A=\sum_k(s_k(A)-s_{k+1}(A))A_k$, where $A_k=VP_k$ has norm at most $1$ and rank at most $k$. Write
$B=\sum_l(s_l(B)-s_{l+1}(B))B_l$ in the same way. Then $A_kB_l$ has norm at most $1$ and rank at most $\min\{k,l\}$, so
$|\operatorname{Tr}(A_kB_l)|\leq\min\{k,l\}$ by {prf:ref}`lem-singular-value-inequalities`(4). As $\min\{k,l\}$ is the number of $i$
with $i\leq k$ and $i\leq l$, summation over $k$ and $l$ gives the first inequality. For the second one, let $AB=W|AB|$ be the polar
decomposition, and $P$ the projection onto the span of $m$ orthonormal eigenvectors of $|AB|$ for its $m$ largest eigenvalues. Then
$\sum_{i\leq m}s_i(AB)=\operatorname{Tr}(PW^*AB)$, the matrix $PW^*A$ has rank at most $m$, and $s_i(PW^*A)\leq s_i(A)$ by
{prf:ref}`lem-singular-value-inequalities`(1). So the second inequality follows from the first.

By {prf:ref}`lem-weak-majorisation`(1), for the norm of $\ell^s$, and the Cauchy–Schwarz inequality, the second inequality gives
$\|AB\|_s\leq\|A\|_{2s}\|B\|_{2s}$ for $1\leq s<\infty$. If $1<s<\infty$, then

$$
 \|A\|_s=\max\{|\operatorname{Tr}(AB)|:\|B\|_{s'}\leq1\}.
$$

Indeed the right-hand side is at most $\|A\|_s$ by the first inequality and Hölder's inequality ({prf:ref}`thm-hoelder-sums`). For
$A\neq0$ let $B=|A|^{s-1}V^*$. Then $\operatorname{Tr}(AB)=\operatorname{Tr}(V|A|^sV^*)=\|A\|_s^s$, and
$s_i(B)=s_i(B^*)=s_i(A)^{s-1}$, so $\|B\|_{s'}=\|A\|_s^{s-1}$.

*Triangular truncation.* For $k,l\in\{1,\dots,N\}$ let $\sigma_{kl}$ be $1$ if $k<l$, $-1$ if $k>l$, and $0$ if $k=l$. For
$X=(x_{kl})$ let $S(X)$ be the matrix with the entries $\sigma_{kl}x_{kl}$, and $\delta(X)$ the diagonal matrix with the diagonal of $X$.
We show that for every $1<s<\infty$ there is a constant $\beta_s$ with $\|S(X)\|_s\leq\beta_s\|X\|_s$ for all $N$ and $X$. The sum
of the squares of the moduli of the entries of a matrix is the square of its Hilbert–Schmidt norm
({prf:ref}`def-symmetric-operator-ideal`), so $\beta_2=1$ is such a constant.

If $k$, $l$, and $r$ are not all equal, then $\sigma_{kl}(\sigma_{kr}+\sigma_{rl})-\sigma_{kr}\sigma_{rl}=1$. To check this, let first
$k\neq l$. If $r$ lies strictly between $k$ and $l$, then $\sigma_{kr}=\sigma_{rl}=\sigma_{kl}$; if $r=k$ or $r=l$, then one of
$\sigma_{kr}$ and $\sigma_{rl}$ is $0$ and the other is $\sigma_{kl}$; in the other cases $\sigma_{kr}=-\sigma_{rl}\neq0$. If $k=l\neq r$,
then $\sigma_{kl}=0$ and $\sigma_{kr}\sigma_{rl}=-1$. For $k=l=r$ the left-hand side is $0$. Therefore

$$
 S(X)S(Y)=S\bigl(S(X)Y+XS(Y)\bigr)-XY+\delta(X)\delta(Y)
$$

for all $X$ and $Y$. For $Y=X^*$ we have $S(X^*)=-S(X)^*$, and so

$$
 S(X)S(X)^*=XX^*-\delta(X)\delta(X)^*-S\bigl(S(X)X^*-XS(X)^*\bigr).
$$

Let $\beta_s$ be a constant as above for an exponent $s$, and put $t=\|S(X)\|_{2s}$ and $u=\|X\|_{2s}$. For every matrix $Z$ we have
$\|ZZ^*\|_s=\|Z\|_{2s}^2$, since $s_i(ZZ^*)=s_i(Z^*)^2=s_i(Z)^2$. By {prf:ref}`lem-singular-value-inequalities`(5) and
{prf:ref}`lem-weak-majorisation`(1), $\|\delta(X)\|_{2s}\leq u$. So the identity and the inequality for products give
$t^2\leq2u^2+2\beta_stu$, that is, $t\leq(\beta_s+(\beta_s^2+2)^{1/2})u$. Starting from $s=2$ we obtain such constants for all
exponents $2^j$ with $j\geq1$.

Since $\operatorname{Tr}(S(X)Y)=-\operatorname{Tr}(XS(Y))$, the formula for $\|A\|_s$ shows that a constant for $s'$ is also one for $s$.
Now let $2\leq s<\infty$. Choose a power $b\geq4$ of $2$ with $b>s$, and let $a=b'$, so that $1<a<2$. The space $\ell^s$ is
$2$-convex with constant one, by the triangle inequality in $\ell^{s/2}$, and it has a lower $s$-estimate with constant one. So
{prf:ref}`lem-ideal-interpolation` below, whose proof does not use the present lemma, applies to $E=\ell^s$, $p=s$, and $T=S$, and gives
a constant $\beta_s$. By duality we obtain one for the exponents between $1$ and $2$ as well.

*The multiplier.* Let $N=2n$, and let $d_1\geq\dots\geq d_N$ be the numbers $\lambda_1,\dots,\lambda_n,\mu_1,\dots,\mu_n$ in
decreasing order, with $\lambda_i=d_{\rho(i)}$ and $\mu_j=d_{\tau(j)}$, where the $\rho(i)$ and $\tau(j)$ are $2n$ different indices. Let
$X=(x_{kl})$ be the $N\times N$ matrix with $x_{\rho(i)\tau(j)}=C_{ij}$ and all other entries $0$. Its non-zero singular values are those of
$C$, and the non-zero singular values of the matrix $X'$ with the entries $\frac{d_k-d_l}{d_k+d_l}x_{kl}$ are those of $C'$. Put

$$
 g_{kl}=\frac{2\min\{d_k,d_l\}}{d_k+d_l}=2\int_0^\infty\!\!\int_0^\infty1_{\{x<d_k\}}1_{\{x<d_l\}}e^{-d_kt}e^{-d_lt}\,dx\,dt,
$$

and let $G(X)$ be the matrix with the entries $g_{kl}x_{kl}$. Since $\frac{d_k-d_l}{d_k+d_l}=\sigma_{kl}(1-g_{kl})$ for all $k$ and $l$, we have
$X'=S(X-G(X))$. We show that $\|G(X)\|_s\leq\|X\|_s$ for every $N\times N$ matrix $X$; then $\|C'\|_s=\|X'\|_s\leq2\beta_s\|X\|_s=2\beta_s\|C\|_s$,
and $\gamma_s=2\beta_s$ has the required property.

The integral shows that $(g_{kl})$ is a positive semidefinite real matrix, and $g_{kk}=1$. Let $(h_{kl})$ be its positive square root
({prf:ref}`cor-square-root`), which is real and symmetric, and $E_r$ the diagonal matrix with the diagonal $(h_{rk})_k$. Then
$G(X)=\sum_rE_rXE_r$ and $\sum_rE_r^2=1$. For vectors $\xi$ and $\eta$, the Cauchy–Schwarz inequality gives

$$
 |\langle G(X)\xi,\eta\rangle|\leq\|X\|\sum_r\|E_r\xi\|\|E_r\eta\|\leq\|X\|\|\xi\|\|\eta\|,
$$

so $\|G(X)\|\leq\|X\|$. Let $X=\sum_is_i(X)\langle\cdot,v_i\rangle u_i$ be a singular value decomposition, with orthonormal families
$(u_i)$ and $(v_i)$. The matrix $\langle\cdot,v_i\rangle u_i$ is mapped by $G$ to $\sum_r\langle\cdot,E_rv_i\rangle E_ru_i$, whose norm
$\|\cdot\|_1$ is at most $\sum_r\|E_rv_i\|\|E_ru_i\|\leq1$. So $\|G(X)\|_1\leq\|X\|_1$. Now let $m\leq N$. Let $X_0$ be the sum of the matrices
$(s_i(X)-s_m(X))\langle\cdot,v_i\rangle u_i$ with $i\leq m$, and $X_1=X-X_0$, so that $\|X_1\|=s_m(X)$. By
{prf:ref}`lem-singular-value-inequalities`(3),

$$
\begin{aligned}
 \sum_{i\leq m}s_i(G(X))&\leq\|G(X_0)\|_1+m\|G(X_1)\|\\
 &\leq\sum_{i\leq m}(s_i(X)-s_m(X))+ms_m(X)=\sum_{i\leq m}s_i(X).
\end{aligned}
$$

By {prf:ref}`lem-weak-majorisation`(1), $\|G(X)\|_s\leq\|X\|_s$.
:::

:::{prf:lemma} Interpolation
:label: lem-ideal-interpolation

Let $2\leq p<\infty$, $1<a<2$, and $p<b<\infty$, and let $E$ be a symmetric sequence space, with
norm $L$, that is $2$-convex and has a lower $p$-estimate, both with constant one. Let $n\geq1$
and let $T$ be a linear map on $n\times n$ matrices with $\|TX\|_a\leq M_a\|X\|_a$ and
$\|TX\|_b\leq M_b\|X\|_b$ for all $X$. Then for every $n\times n$ matrix $X$,

$$
 L(TX)\leq\Bigl(\frac{2M_a}{1-2^{1/2-1/a}}+\frac{\sqrt2M_b}{1-2^{1/b-1/p}}\Bigr)L(X)
$$
:::

:::{prf:proof}
For $x\in E$ and $m\geq1$, let $D_mx$ repeat every term of $x$ $m$ times, so that
$(D_mx)_k=x_{\lceil k/m\rceil}$. It is the sum of $m$ disjointly supported sequences, each with the
norm of $x$ by {prf:ref}`lem-weak-majorisation`(4), and $|D_mx|$ is the square root of the sum
of their squares, so $L(D_mx)\leq m^{1/2}L(x)$ by $2$-convexity. If $x$ is decreasing and
nonnegative, the sequence $(x_{jm})_j$ is dominated by each of
the $m$ sequences $(x_{(j-1)m+r})_j$, $1\leq r\leq m$, which have the norms of the restrictions of
$x$ to the residue classes modulo $m$; by the lower $p$-estimate and
{prf:ref}`lem-weak-majorisation`(2), $mL((x_{jm})_j)^p\leq L(x)^p$.

Let $x=s(X)$, padded by zeros, and for $k\geq1$ put

$$
 H_a(x)_k=\Bigl(\frac1k\sum_{i\leq k}x_i^a\Bigr)^{1/a},\qquad
 R_b(x)_k=\Bigl(\frac1k\sum_{i>k}x_i^b\Bigr)^{1/b}.
$$

The integers in $(k/2^{j+1},k/2^j]$, $j\geq0$, are at most $k2^{-j}$ in number and at least
$\lceil k/2^{j+1}\rceil$, so by the triangle inequality in $\ell^a$,
$H_a(x)_k\leq\sum_{j\geq0}2^{-j/a}x_{\lceil k/2^{j+1}\rceil}$. The sequence
$(x_{\lceil k/2^{j+1}\rceil})_k$ is $D_{2^{j+1}}x$, so the right-hand side is a series converging
in $E$ with norm at most $\sum_j2^{-j/a}2^{(j+1)/2}L(x)$, and by
{prf:ref}`lem-weak-majorisation`(2)

$$
 L(H_a(x))\leq\frac{\sqrt2}{1-2^{1/2-1/a}}L(x).
$$

Similarly the intervals $(2^jk,2^{j+1}k]$ give $R_b(x)_k\leq\sum_{j\geq0}2^{j/b}x_{2^jk}$, and the
bound for $(x_{jm})_j$ with $m=2^j$ gives

$$
 L(R_b(x))\leq\frac1{1-2^{1/b-1/p}}L(x).
$$

Let $X_0$ be the part of a singular value decomposition of $X$ with the $k$ largest singular values
($X_0=X$ if $k$ is at least the rank of $X$), and $X_1=X-X_0$. Then $s_{2k}(TX)\leq s_{2k-1}(TX)$ and, by
{prf:ref}`lem-singular-value-inequalities`(2),

$$
\begin{aligned}
 s_{2k-1}(TX)&\leq s_k(TX_0)+s_k(TX_1)\leq k^{-1/a}\|TX_0\|_a+k^{-1/b}\|TX_1\|_b\\
 &\leq M_aH_a(x)_k+M_bR_b(x)_k.
\end{aligned}
$$

Hence $s(TX)\leq D_2(M_aH_a(x)+M_bR_b(x))$, and the bounds above with
{prf:ref}`lem-weak-majorisation`(2) give the assertion.
:::

:::{prf:proposition} Lipschitz bound for the absolute value
:label: prop-ideal-absolute-value

Let $2\leq p<\infty$, let $E$ be a symmetric sequence space, with norm $L$, that is $2$-convex and
has a lower $p$-estimate, both with constant one, and let $H$ be a real or complex Hilbert space.
Let $\gamma_{3/2}$ and $\gamma_{2p}$ be constants as in {prf:ref}`lem-davies-multiplier`, and put

$$
 I_p=\frac{2\gamma_{3/2}}{1-2^{-1/6}}+\frac{\sqrt2\,\gamma_{2p}}{1-2^{-1/(2p)}},\qquad
 K_p=2\sqrt2(1+I_p).
$$

Then

$$
 L(|A|-|B|)\leq K_pL(A-B)\qquad(A,B\in S_E(H))
$$
:::

:::{prf:proof}
*Self-adjoint matrices.* Let $A$ and $B$ be self-adjoint $n\times n$ matrices, with
orthonormal eigenvectors $u_i$ and $v_j$ and eigenvalues $\lambda_i$ and $\mu_j$. A real matrix is
a complex matrix with the same singular values ({prf:ref}`def-singular-values`), so we may
assume the scalars are complex. In the
orthonormal bases $(v_j)$ and $(u_i)$, the matrix of $A-B$ has entries
$C_{ij}=(\lambda_i-\mu_j)\langle v_j,u_i\rangle$ and that of $|A|-|B|$ has entries
$(|\lambda_i|-|\mu_j|)\langle v_j,u_i\rangle$; where $\lambda_i=\mu_j$ both vanish. Split the rows
by the sign of $\lambda_i$ ($\geq0$ or $<0$) and the columns by the sign of $\mu_j$. On the two
corners where the signs agree, the matrix of $|A|-|B|$ is $C$ or $-C$. On the corner with
$\lambda_i\geq0>\mu_j$, its entries are $\frac{\lambda_i-|\mu_j|}{\lambda_i+|\mu_j|}C_{ij}$, and on the
corner with $\lambda_i<0\leq\mu_j$ they are the negatives of
$\frac{|\lambda_i|-\mu_j}{|\lambda_i|+\mu_j}C_{ij}$. Padding a corner with zero rows and columns to a
square matrix, {prf:ref}`lem-davies-multiplier`, applied with $\varepsilon>0$ in place of the
parameters that vanish and letting $\varepsilon\to0$, gives Schatten norm bounds $\gamma_{3/2}$
and $\gamma_{2p}$ for these multipliers, so by {prf:ref}`lem-ideal-interpolation` with $a=3/2$
and $b=2p$ their norm for $L$ is at most $I_p$. Compressions to corners do not increase $L$ by
{prf:ref}`prop-symmetric-ideal-norm`(1), so the triangle inequality gives
$L(|A|-|B|)\leq2(1+I_p)L(A-B)$.

*Matrices.* For an $n\times n$ matrix $A$ put
$\widetilde A=\begin{pmatrix}0&A\\A^*&0\end{pmatrix}$. Then $|\widetilde A|$ is the block diagonal
matrix with diagonal blocks $|A^*|$ and $|A|$, and the singular values of $\widetilde A-\widetilde B$
are those of $A-B$, each repeated twice, so $L(\widetilde A-\widetilde B)\leq\sqrt2L(A-B)$ by
$2$-convexity as in the proof of {prf:ref}`lem-ideal-interpolation`. Compressing to a diagonal
corner and using the self-adjoint case,
$L(|A|-|B|)\leq L(|\widetilde A|-|\widetilde B|)\leq2\sqrt2(1+I_p)L(A-B)$. By
{prf:ref}`prop-symmetric-ideal-norm`(3) this holds for finite-rank operators on $H$.

*Operators.* Let $A,B\in S_E(H)$, and let $A_k=AQ_k$ and $B_k=BQ_k'$ be as in
{prf:ref}`prop-symmetric-ideal-norm`(2). Then $|A_k|=|A|Q_k$, so
$\||A_k|-|A|\|=s_{k+1}(A)\to0$, likewise for $B$, and $L(A_k-B_k)\to L(A-B)$. The operator
$|A|-|B|$ lies in $S_E(H)$ since $s(|A|)=s(A)$. By {prf:ref}`lem-singular-value-inequalities`(2),
$s_i(|A_k|-|B_k|)\to s_i(|A|-|B|)$ for every $i$, so for every $m$,
$L(P_ms(|A|-|B|))=\lim_kL(P_ms(|A_k|-|B_k|))\leq K_pL(A-B)$, and
{prf:ref}`lem-weak-majorisation`(3) gives the assertion.
:::

For separable $H$, an estimate $L(|A|-|B|)\leq CL(A-B)$ holds on $S_E(H)$,
for some constant $C$, if and only if the Boyd indices of the norm of $E$, which are defined
through dilation operators on sequences, are non-trivial. The point of
{prf:ref}`prop-ideal-absolute-value` is the control of the constant.

:::{prf:lemma} A positive dilation
:label: lem-positive-dilation

Let $2\leq p<\infty$, let $E$ be a symmetric sequence space, with norm $L$, that is $2$-convex and
has a lower $p$-estimate, both with constant one, let $H$ be a Hilbert space, and let $K_p$ be as
in {prf:ref}`prop-ideal-absolute-value`. For
$A\in S_E(H)$ put

$$
 \mathcal{P}(A)=\begin{pmatrix}|A^*|&A\\A^*&|A|\end{pmatrix}\quad\text{on }H\oplus H.
$$

Then $\mathcal{P}(A)$ is positive, $s(\mathcal{P}(A))=2s(A)$, so $L(\mathcal{P}(A))=2L(A)$, and
for $A,B\in S_E(H)$,

$$
 L(A-B)\leq L(\mathcal{P}(A)-\mathcal{P}(B))\leq2(K_p+1)L(A-B)
$$
:::

:::{prf:proof}
Let $A=V|A|$ be the polar decomposition ({prf:ref}`thm-polar-decomposition`). Then $V|A|V^*$ is
positive and $(V|A|V^*)^2=V|A|^2V^*=AA^*$, so $|A^*|=V|A|V^*$ by
{prf:ref}`cor-square-root`. Let $Z\colon H\oplus H\to H$ be $Z(\xi,\eta)=|A|^{1/2}V^*\xi+|A|^{1/2}\eta$.
Then $Z^*Z=\mathcal{P}(A)$, so that $\mathcal{P}(A)$ is positive, and
$ZZ^*=|A|^{1/2}V^*V|A|^{1/2}+|A|=2|A|$.
Regarding $Z$ as the operator $\widetilde Z(\xi,\eta)=(Z(\xi,\eta),0)$ on $H\oplus H$, one has
$\widetilde Z^*\widetilde Z=Z^*Z$ and $\widetilde Z\widetilde Z^*=ZZ^*\oplus0$, so
$s(\mathcal{P}(A))=(s_i(\widetilde Z)^2)_i=(s_i(\widetilde Z^*)^2)_i=s(ZZ^*)=2s(A)$. The operator $A-B$ is
a corner of $\mathcal{P}(A)-\mathcal{P}(B)$, which gives the first inequality by
{prf:ref}`prop-symmetric-ideal-norm`(1). The four corners of
$\mathcal{P}(A)-\mathcal{P}(B)$ are $|A^*|-|B^*|$, $A-B$, $A^*-B^*$, and $|A|-|B|$; an operator
matrix with a single non-zero entry $X$ has the singular values of $X$, so the triangle inequality,
{prf:ref}`prop-ideal-absolute-value`, and $L(A^*-B^*)=L(A-B)$ give the second inequality.
:::

(sec-ideal-embeddings)=
## Lipschitz embeddings into Hilbert space

:::{prf:theorem} Lipschitz embedding of the unit ball
:label: thm-symmetric-ideal-embedding

Let $2\leq p<\infty$, $0\leq S<\infty$, and $K>0$, and let $E$ be a real or complex symmetric
sequence space with

$$
 \rho_E(t)\leq St^2\quad(t>0),\qquad\delta_E(\varepsilon)\geq K\varepsilon^p\quad(0\leq\varepsilon\leq2).
$$

There are constants $c,C>0$, depending only on $p$, $S$, and $K$, such that for every real or
complex Hilbert space $H$ there is a map $F\colon B_{S_E(H)}\to S_2(H\oplus H)$ with

$$
 c\|A-B\|_{S_E}^{p/2}\leq\|F(A)-F(B)\|_{\mathrm{HS}}\leq C\|A-B\|_{S_E}
 \qquad(A,B\in B_{S_E(H)})
$$
:::

:::{prf:proof}
Fix, for each $1<s<\infty$, a constant $\gamma_s$ as in {prf:ref}`lem-davies-multiplier`, and let
$K_p$ be as in {prf:ref}`prop-ideal-absolute-value`.
By {prf:ref}`lem-lattice-constants-from-moduli`, $E$ is $2$-convex with constant $A_0$ and has a
lower $p$-estimate with constant $Q_0$, where $A_0$ and $Q_0$ depend only on $p$, $S$, and $K$. Let
$q=2p$, and let $N$ be the symmetric norm of {prf:ref}`lem-symmetric-renorming`, so that
$\alpha\|x\|\leq N(x)\leq\beta\|x\|$ with $\alpha=e^{-1}A_0^{-1}$ and $\beta=eC_{p,2p}Q_0$. Let
$\mathcal{F}$ be the map of {prf:ref}`prop-positive-spectral-map` for $N$ on $H\oplus H$,
and $F(A)=\mathcal{F}(\mathcal{P}(A))$, with $\mathcal{P}$ as in
{prf:ref}`lem-positive-dilation` for $L=N$. For $A\in B_{S_E(H)}$,
$N(\mathcal{P}(A))=2N(A)\leq2\beta$. By {prf:ref}`prop-positive-spectral-map` and
{prf:ref}`lem-positive-dilation`,

$$
 \|F(A)-F(B)\|_{\mathrm{HS}}\leq\frac{2p}{\sqrt2}\cdot2(K_p+1)N(A-B)\leq2\sqrt2\,p\beta(K_p+1)\|A-B\|_{S_E},
$$

$$
 \|F(A)-F(B)\|_{\mathrm{HS}}^2\geq2^{2-p}k_p(2\beta)^{2-p}N(A-B)^p
 \geq2^{2-p}k_p(2\beta)^{2-p}\alpha^p\|A-B\|_{S_E}^p.
$$

So $C=2\sqrt2\,p\beta(K_p+1)$ and $c=(2^{2-p}k_p(2\beta)^{2-p}\alpha^p)^{1/2}$ satisfy the assertion, and they
depend only on $p$, $S$, and $K$.
:::

For $p=2$ there is a simpler argument. Applying
{prf:ref}`lem-lattice-constants-from-moduli` to the vectors $x_ie_i$ gives
$Q_0^{-1}\|e_1\|\|x\|_{\ell^2}\leq\|x\|\leq A_0\|e_1\|\|x\|_{\ell^2}$, so
$\|A\|_{S_E}$ and $\|e_1\|\|A\|_{\mathrm{HS}}$ are equivalent with constants depending on $S$ and
$K$, and a multiple of the identity is a bi-Lipschitz map into $S_2(H)$.

% history

Calkin began the study of the ideals of operators on a Hilbert space in 1941 and matched them
with ideals of sequences {cite:p}`Calkin1941`. Norms of the kind used here had been considered
for matrices by von Neumann in 1937: a symmetric norm on $n$-tuples, applied to the singular
values, gives a norm on the $n\times n$ matrices {cite:p}`vonNeumann1937Matrix`. Schatten and
von Neumann carried this over to compact operators in their papers on cross-spaces
{cite:p}`SchattenvonNeumann1946, SchattenvonNeumann1948`, from which the Schatten classes have
their name. This early history is told by Diestel, Jarchow, and Pietsch
{cite:p}`DiestelJarchowPietsch2001`. The books of Schatten {cite:p}`Schatten1960` and of Gohberg
and Krein {cite:p}`GohbergKrein1969` give a full account of the ideals defined by symmetric
norms. Fack and Kosaki extended the singular numbers and their inequalities to von Neumann
algebras with a trace {cite:p}`FackKosaki1986`; the proof of
{prf:ref}`lem-singular-value-inequalities` uses their form. The other basic facts follow
Blackadar's book {cite:p}`Blackadar2006` and a paper of Kosaki (Section 1 of
{cite}`Kosaki1992`).

Lower estimates in Banach lattices go back to Shimogaki {cite:p}`Shimogaki1965` and to Figiel
and Johnson {cite:p}`FigielJohnson1974`. That a lower $p$-estimate implies $q$-concavity for
$q>p$ is due to Maurey {cite:p}`Maurey1974` and to Maurey and Pisier {cite:p}`MaureyPisier1976`.
These credits are from the book of Lindenstrauss and Tzafriri
{cite:p}`LindenstraussTzafriri1979`, which the page follows for lattices and for the moduli.
The proof of {prf:ref}`lem-uniform-concavity` uses the random variables of the proof in that book
(Lemma 1.f.8 and proof of Theorem 1.f.7, pp. 86–88 of {cite}`LindenstraussTzafriri1979`), and gives a
value of the constant.
The first two steps in the proof of {prf:ref}`lem-symmetric-renorming` have a counterpart there
for $p>2$ (Lemma 1.f.11 of {cite}`LindenstraussTzafriri1979`), and the third is a renorming
found in a survey of García-Sánchez (Theorems 6.1 and 6.4 of {cite}`GarciaSanchez2026`).

Davies proved in 1988 that the absolute value is a Lipschitz map for the Schatten norm with
$1<p<\infty$, and that it is not for $p=1$ and $p=\infty$ {cite:p}`Davies1988`. The multiplier
estimate of {prf:ref}`lem-davies-multiplier` is the main tool of that paper. It is deduced there from
a bound for triangular truncation, which is taken from the book of Gohberg and Krein on Volterra
operators (Proposition 4 and Corollary 5, pp. 150–151 of {cite}`Davies1988`). The proof on this page
also uses triangular truncation. Kosaki
characterised in 1992 the symmetric norms for which the absolute value is Lipschitz
{cite:p}`Kosaki1992`, without a bound for the constant in terms of convexity.

Naor and Ren conjectured {prf:ref}`thm-symmetric-ideal-embedding` (Section 1.4, pp. 16–17 of
{cite}`NaorRen2026`). For the Schatten classes, and more generally for the noncommutative
$L^p$-spaces, they deduce it (Section 1.4, p. 16 of {cite}`NaorRen2026`) from the Hölder
estimates that Ricard proved for the noncommutative Mazur maps (Section 1 of
{cite}`Ricard2015`). The theorem was proved by Lupini in a preprint of 2026 that has not been
refereed {cite:p}`LupiniSymmetricIdeals2026`. The renorming, the inequalities for the ideals, and
the constants of [](#sec-symmetric-renorming) to [](#sec-ideal-embeddings) are taken from it, as
is the simpler argument for $p=2$ (Section 6 of {cite}`LupiniSymmetricIdeals2026`). The proofs of
{prf:ref}`lem-uniform-concavity` and {prf:ref}`lem-davies-multiplier`, with their constants, are not
from the preprint. It cites the two results, and deduces from the first that one constant serves for
all lattices.
