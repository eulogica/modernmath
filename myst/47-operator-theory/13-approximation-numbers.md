(sec-approximation-numbers)=
# Approximation numbers and singular values

The approximation numbers of an operator measure how well it can be approximated in norm by operators of small rank. The $n$-th
approximation number of $T$ is the distance from $T$ to the operators of rank less than $n$. For operators between Hilbert spaces these
numbers are the singular values. They form a decreasing sequence that starts with $\|T\|$, and the sequence tends to $0$ if and only if
$T$ is compact. For example, the diagonal operator on $\ell^2$ with the entries $1,\frac12,\frac13,\dots$ has the singular values
$1,\frac12,\frac13,\dots$

This page contains the following statements.

* {prf:ref}`thm-compact-self-adjoint-spectral-theorem` and {prf:ref}`cor-compact-self-adjoint-diagonalisation`: the spectral
theorem for compact self-adjoint operators, and their diagonalisation.
* {prf:ref}`def-approximation-numbers` and {prf:ref}`prop-approximation-numbers`: approximation numbers and their rules.
* {prf:ref}`prop-approximation-numbers-compact`: approximation numbers and compactness.
* {prf:ref}`thm-singular-values-min-max`: the min-max formulas for singular values.
* {prf:ref}`cor-singular-values-comparison`: comparison of singular values, adjoints, and strong limits.
* {prf:ref}`thm-schmidt-decomposition` and {prf:ref}`cor-singular-values-eigenvalues`: the Schmidt decomposition of a compact
operator, the eigenvalues of $T^*T$, and best approximations.
* {prf:ref}`ex-approximation-numbers-diagonal`: diagonal operators and projections.
* {prf:ref}`def-ky-fan-norm`, {prf:ref}`thm-ky-fan-maximum-principle`, and {prf:ref}`cor-ky-fan-norms`: Ky Fan norms
and the maximum principle.

Throughout, the scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $H$, $K$, and $L$ are Hilbert spaces over $\mathbb{F}$, which
may be zero, finite-dimensional, or non-separable. The *rank* of an operator $R$ is the dimension of its range, a natural number or
$\infty$. For $x\in K$ and $y\in H$, $\theta_{x,y}\in B(H,K)$ is the rank-one operator $z\mapsto\langle z,y\rangle x$
({prf:ref}`def-rank-one-operator`), and $E_\lambda(T)$ is the eigenspace $\ker(\lambda I-T)$.

:::{prf:theorem} Spectral theorem for compact self-adjoint operators
:label: thm-compact-self-adjoint-spectral-theorem

Let $T\in B(H)$ be compact and self-adjoint.

1. Every eigenvalue of $T$ is real, and eigenspaces for different eigenvalues are orthogonal.
1. For $\lambda\neq0$ the eigenspace $E_\lambda(T)$ is finite-dimensional.
1. If $T$ has no non-zero eigenvalue, then $T=0$.
1. The sum of the eigenspaces of $T$ is dense in $H$.
:::

:::{prf:proof}
prop:orthogonal-complement}
A self-adjoint operator is symmetric ({prf:ref}`prop-self-adjoint-symmetric`). So (1) is
{prf:ref}`prop-self-adjoint-eigenvalues`(1) and (2), and (2) is contained in {prf:ref}`thm-riesz-compact`.

(3) Let $T\neq0$. By {prf:ref}`prop-rayleigh-norm`(3) there is $\lambda\in\{\|T\|,-\|T\|\}$ such that $\lambda I-T$ is not
invertible. Since $\lambda\neq0$, {prf:ref}`thm-fredholm-alternative` shows that $\lambda$ is an eigenvalue of $T$.

(4) Let $W$ be the orthogonal complement of the sum of all eigenspaces. By {prf:ref}`prop-self-adjoint-eigenvalues`(3), $T$ maps
$W$ into itself, and the restriction $T|_W\in B(W)$ has no eigenvalue. This restriction is symmetric, and it is compact by
{prf:ref}`prop-compact-restriction`. So $T|_W=0$ by (3). If $W\neq0$, then $0$ would be an eigenvalue of $T|_W$. Hence $W=0$, and
the sum of the eigenspaces is dense by {prf:ref}`prop-orthogonal-complement`(4).
:::

:::{prf:corollary} Diagonalisation
:label: cor-compact-self-adjoint-diagonalisation

Let $T\in B(H)$ be compact and self-adjoint. There are an orthonormal basis $(e_i)_{i\in I}$ of $H$ and real numbers $\lambda_i$ with
$Te_i=\lambda_ie_i$ for all $i\in I$. For every such basis the following holds.

1. For every $r>0$ the set $\{i\in I:|\lambda_i|\geq r\}$ is finite.
1. $T=\sum_{i\in I}\lambda_i\theta_{e_i,e_i}$, where the sum converges unconditionally in the operator norm.
1. For $\lambda\in\mathbb{F}$ with $\lambda\neq0$, the number of $i\in I$ with $\lambda_i=\lambda$ is $\dim E_\lambda(T)$.
:::

:::{prf:proof}
Every eigenspace is closed, so it has an orthonormal basis ({prf:ref}`thm-orthonormal-basis-existence`). By
{prf:ref}`thm-compact-self-adjoint-spectral-theorem` the union of these bases is orthonormal and its linear span is dense. So it is an
orthonormal basis of $H$ that consists of eigenvectors, and the eigenvalues are real. Now let $(e_i)$ be any such basis.

(1) If $|\lambda_i|\geq r$ and $|\lambda_j|\geq r$ for some $i\neq j$, then $\|Te_i-Te_j\|^2=\lambda_i^2+\lambda_j^2\geq2r^2$. So if the
set were infinite, then $T$ would map a sequence of unit vectors to a sequence without a convergent subsequence, and $T$ would not be
compact.

(2) Let $r>0$, and let $J\subseteq I$ be finite with $|\lambda_i|<r$ for $i\notin J$. For $x\in H$ we have
$x=\sum_i\langle x,e_i\rangle e_i$ by {prf:ref}`thm-orthonormal-basis-characterisation`, and so
$$
\Bigl\|Tx-\sum_{i\in J}\lambda_i\theta_{e_i,e_i}x\Bigr\|^2=\sum_{i\notin J}\lambda_i^2|\langle x,e_i\rangle|^2\leq r^2\|x\|^2.
$$
By (1) every $r>0$ has such a set $J$, and every finite set that contains $J$ has the same property.

(3) If $x\in E_\lambda(T)$, then $\lambda\langle x,e_i\rangle=\langle Tx,e_i\rangle=\langle x,Te_i\rangle=\lambda_i\langle x,e_i\rangle$,
so $\langle x,e_i\rangle=0$ whenever $\lambda_i\neq\lambda$. Hence the $e_i$ with $\lambda_i=\lambda$ form an orthonormal basis of
$E_\lambda(T)$.
:::

:::{prf:definition} Approximation numbers and singular values
:label: def-approximation-numbers

Let $X$ and $Y$ be normed spaces over $\mathbb{F}$ and $T\in B(X,Y)$. For $n\geq1$ the $n$-th *approximation number* of $T$ is
$$
a_n(T)=\inf\{\|T-R\|:R\in B(X,Y)\text{ has rank less than }n\}.
$$
For an operator $T\in B(H,K)$ between Hilbert spaces, $a_n(T)$ is also written $s_n(T)$ and called the $n$-th *singular value* of $T$.
:::

For compact operators the singular values are those of {prf:ref}`def-singular-values`, and in finite dimension those of
{prf:ref}`def-finite-dimensional-singular-values`. This is shown in {prf:ref}`cor-singular-values-eigenvalues`.

:::{prf:proposition} Rules for approximation numbers
:label: prop-approximation-numbers

Let $W$, $X$, $Y$, and $Z$ be normed spaces over $\mathbb{F}$, $S,T\in B(X,Y)$, and $m,n\geq1$.

1. $\|T\|=a_1(T)\geq a_2(T)\geq\dots\geq0$, and $a_n(\lambda T)=|\lambda|a_n(T)$ for $\lambda\in\mathbb{F}$.
1. $a_{m+n-1}(S+T)\leq a_m(S)+a_n(T)$. In particular $|a_n(S)-a_n(T)|\leq\|S-T\|$.
1. $a_{m+n-1}(RT)\leq a_m(R)a_n(T)$ for $R\in B(Y,Z)$. In particular $a_n(RTQ)\leq\|R\|a_n(T)\|Q\|$ for $R\in B(Y,Z)$ and
   $Q\in B(W,X)$.
1. $a_n(T)=0$ if and only if the rank of $T$ is less than $n$.
1. $a_n(I_X)=1$ if $n\leq\dim X$, and $a_n(I_X)=0$ if $n>\dim X$.
:::

:::{prf:proof}
(1) is clear, since $0$ is the only operator of rank $0$.

(2) Let $A$ and $B$ have ranks less than $m$ and $n$. Then $A+B$ has rank at most $(m-1)+(n-1)<m+n-1$, and
$\|S+T-(A+B)\|\leq\|S-A\|+\|T-B\|$. Take the infimum over $A$ and $B$. With $S-T$ and $T$ in place of $S$ and $T$ and with $m=1$ this gives
$a_n(S)\leq\|S-T\|+a_n(T)$. Exchange $S$ and $T$ for the second claim.

(3) Let $A\in B(Y,Z)$ and $B\in B(X,Y)$ have ranks less than $m$ and $n$. Then
$$
(R-A)(T-B)=RT-\bigl(A(T-B)+RB\bigr),
$$
where the operator in the last bracket has rank at most $(m-1)+(n-1)<m+n-1$. So $a_{m+n-1}(RT)\leq\|R-A\|\|T-B\|$. Take the infimum over $A$ and $B$.
The cases in which one of the two numbers $m,n$ is $1$ give the second claim.

(4) If the rank of $T$ is less than $n$, then $a_n(T)\leq\|T-T\|=0$. Now let the rank of $T$ be at least $n$. There are $x_1,\dots,x_n\in X$
such that $Tx_1,\dots,Tx_n$ are linearly independent. Linear functionals on a finite-dimensional normed space are continuous
({prf:ref}`thm-finite-dimensional-norms`), so by {prf:ref}`thm-hahn-banach` there are $f_1,\dots,f_n\in Y^*$ with
$f_i(Tx_j)=\delta_{ij}$. Let $R\in B(X,Y)$ have rank less than $n$. Then $Rx_1,\dots,Rx_n$ are linearly dependent, so there are scalars $c_1,\dots,c_n$ with
$\sum_jc_jRx_j=0$ and $\max_j|c_j|=1$. Choose $i$ with $|c_i|=1$. Then
$$
1=\Bigl|f_i\Bigl(\sum_jc_j(T-R)x_j\Bigr)\Bigr|\leq\|f_i\|\,\|T-R\|\sum_j\|x_j\|.
$$
So $\|T-R\|$ is bounded below by a positive number that does not depend on $R$, and $a_n(T)>0$.

(5) Let $n\leq\dim X$. Then $a_n(I_X)\leq\|I_X\|=1$. If $R\in B(X)$ has rank less than $n$, then $R$ is not injective on a subspace of
dimension $n$, so there is a unit vector $x$ with $Rx=0$, and $\|I_X-R\|\geq\|x\|=1$. The second claim follows from (4).
:::

:::{prf:proposition} Approximation numbers and compactness
:label: prop-approximation-numbers-compact

Let $X$ and $Y$ be Banach spaces over $\mathbb{F}$ and $T\in B(X,Y)$.

1. The sequence $(a_n(T))$ tends to $0$ if and only if $T$ is a limit in norm of operators of finite rank. In this case $T$ is compact.
1. If $Y$ is a Hilbert space, then $T$ is compact if and only if $(a_n(T))$ tends to $0$.
:::

:::{prf:proof}
(1) The sequence $(a_n(T))$ is decreasing. So it tends to $0$ if and only if for every $\varepsilon>0$ there is an operator $R$ of finite
rank with $\|T-R\|<\varepsilon$. A limit in norm of operators of finite rank is compact by {prf:ref}`prop-compact-operators`.

(2) Let $T$ be compact and $\varepsilon>0$. There are $y_1,\dots,y_m\in Y$ such that every element of $T(B_X)$ has distance at most
$\varepsilon$ from one of them. Let $P$ be the orthogonal projection of $Y$ onto the span $N$ of $y_1,\dots,y_m$. For $x\in B_X$ the vector
$PTx$ is the point of $N$ nearest to $Tx$ ({prf:ref}`prop-orthogonal-complement`(1)), so $\|Tx-PTx\|\leq\varepsilon$. The rank of
$PT$ is at most $m$. Hence $a_{m+1}(T)\leq\varepsilon$. The converse is contained in (1).
:::

:::{prf:theorem} Min-max formulas
:label: thm-singular-values-min-max

Let $T\in B(H,K)$ and $n\geq1$. Below, $M$ runs over linear subspaces of $H$, and a supremum over the empty set is $0$.

1. $s_n(T)=\inf\{\|T|_{M^\perp}\|:\dim M<n\}$.
1. $s_n(T)=\sup\bigl\{\min\{\|Tx\|:x\in M,\ \|x\|=1\}:\dim M=n\bigr\}$.
1. For $k\geq1$ and $\varepsilon>0$ there is a finite-dimensional subspace $M$ of $H$ such that
   $s_n(T)-\varepsilon\leq s_n(T|_M)\leq s_n(T)$ for $1\leq n\leq k$.
:::

:::{prf:proof}
(1) Let $\dim M<n$, and let $P$ be the orthogonal projection onto $M$. The rank of $TP$ is less than $n$, and
$\|T-TP\|=\|T(I-P)\|=\|T|_{M^\perp}\|$. So $s_n(T)\leq\|T|_{M^\perp}\|$. Conversely let $R\in B(H,K)$ have rank less than $n$, and let
$M=(\ker R)^\perp$. Since $R$ is injective on $M$, we have $\dim M<n$. Moreover $M^\perp=\ker R$, so
$\|T|_{M^\perp}\|=\|(T-R)|_{\ker R}\|\leq\|T-R\|$.

(2) Let $\dim M=n$, and let $R\in B(H,K)$ have rank less than $n$. Then $M$ contains a unit vector $x$ with $Rx=0$, and
$\|T-R\|\geq\|Tx\|\geq\min\{\|Ty\|:y\in M,\|y\|=1\}$. This proves that $s_n(T)$ is at least the supremum. For the other inequality we may
assume that $s_n(T)>0$. Let $0<\varepsilon<s_n(T)$. We choose unit vectors $x_1,\dots,x_n$ as follows. If $x_1,\dots,x_{i-1}$ have been
chosen, let $H_i=\{x_1,\dots,x_{i-1}\}^\perp$ and $\alpha_i=\|T|_{H_i}\|$. By (1) we have $\alpha_i\geq s_i(T)\geq s_n(T)>0$, and so there is a
unit vector $x_i\in H_i$ with $\|Tx_i\|^2\geq\alpha_i^2-\varepsilon^2$. We claim that
$$
|\langle Tx_i,Ty\rangle|\leq\tfrac12\varepsilon(1+\|T\|^2)\quad\text{for every unit vector }y\in H_i\text{ with }y\perp x_i.
$$
Let $c=|\langle Tx_i,Ty\rangle|$. Multiply $y$ by a scalar of modulus one so that $\langle Tx_i,Ty\rangle=c$. The vector $x_i+\varepsilon y$ lies
in $H_i$ and has norm $(1+\varepsilon^2)^{1/2}$. Hence
$$
\alpha_i^2-\varepsilon^2+2\varepsilon c\leq\|Tx_i\|^2+2\varepsilon c+\varepsilon^2\|Ty\|^2=\|T(x_i+\varepsilon y)\|^2\leq\alpha_i^2(1+\varepsilon^2),
$$
and so $2\varepsilon c\leq\varepsilon^2(1+\alpha_i^2)\leq\varepsilon^2(1+\|T\|^2)$, which proves the claim. The vectors $x_1,\dots,x_n$ are
orthonormal. Let $M_n$ be their span, and let $x=\sum_ic_ix_i$ be a unit vector in $M_n$. For $i<j$ the claim applies to $y=x_j$. Since
$\sum_i|c_i|^2=1$, we get
$$
\|Tx\|^2=\sum_i|c_i|^2\|Tx_i\|^2+\sum_{i\neq j}c_i\overline{c_j}\langle Tx_i,Tx_j\rangle
\geq s_n(T)^2-\varepsilon^2-\tfrac12n^2\varepsilon(1+\|T\|^2).
$$
The right-hand side tends to $s_n(T)^2$ for $\varepsilon\to0$. The minimum over the unit sphere of $M_n$ exists, since this sphere is compact
({prf:ref}`thm-finite-dimensional-norms`).

(3) The second inequality holds for every $M$ by {prf:ref}`prop-approximation-numbers`(3), since $T|_M$ is the composition of the
inclusion of $M$ into $H$ with $T$. For the first one we may assume that $s_k(T)>0$, since we can replace $k$ by the largest $n\leq k$ with
$s_n(T)>0$; if there is none, take $M=0$. For small $\delta>0$, make the construction in the proof of (2) for $n=k$ with $\delta$ in place of
$\varepsilon$, and let $M=M_k$ be the span of $x_1,\dots,x_k$. For $n\leq k$ the vectors $x_1,\dots,x_n$ are those that the construction gives for $n$. So
the estimate above for the span $M_n\subseteq M$ of $x_1,\dots,x_n$ and (2) for $T|_M$ give
$s_n(T|_M)^2\geq s_n(T)^2-\delta^2-\frac12k^2\delta(1+\|T\|^2)$ for all $n\leq k$. The claim follows if $\delta$ is small enough.
:::

:::{prf:corollary} Comparison, adjoints, and strong limits
:label: cor-singular-values-comparison

Let $T\in B(H,K)$ and $n\geq1$.

1. If $S\in B(H,L)$ and $c\geq0$ satisfy $\|Sx\|\leq c\|Tx\|$ for all $x\in H$, then $s_n(S)\leq cs_n(T)$. In particular
   $s_n(VT)=s_n(T)$ for every isometry $V\in B(K,L)$, and $s_n(|T|)=s_n(T)$ if $\mathbb{F}=\mathbb{C}$.
1. $s_n(T^*)=s_n(T)$.
1. Let $(T_i)$ be a net in $B(H,K)$ with $T_ix\to Tx$ for every $x\in H$. Then $s_n(T)\leq\liminf_is_n(T_i)$.
:::

:::{prf:proof}
(1) The first claim follows from {prf:ref}`thm-singular-values-min-max`(1). For the other two, note that $\|VTx\|=\|Tx\|$ and
$\||T|x\|=\|Tx\|$ ({prf:ref}`prop-operator-absolute-value`(2)).

(2) Let $R\in B(H,K)$ have rank less than $n$. Its range $N$ is closed. By {prf:ref}`prop-hilbert-adjoint`(4), $R^*$ vanishes on $N^\perp$. So
the range of $R^*$ is $R^*N$, and the rank of $R^*$ is also less than $n$. Since $\|T^*-R^*\|=\|T-R\|$ by {prf:ref}`prop-hilbert-adjoint`(2),
we get $s_n(T^*)\leq s_n(T)$. The other inequality follows since $T^{**}=T$.

(3) Let $M$ be a subspace of $H$ with $\dim M=n$, and let $m$ be the minimum of $\|Tx\|$ over the unit sphere of $M$. The restrictions
$T_i|_M$ converge to $T|_M$ in norm, since they converge on the vectors of an orthonormal basis of $M$. So for every $\varepsilon>0$ we
have $\|T_ix\|\geq m-\varepsilon$ for all unit vectors $x\in M$ and all large $i$, and then $s_n(T_i)\geq m-\varepsilon$ by
{prf:ref}`thm-singular-values-min-max`(2). Hence $\liminf_is_n(T_i)\geq m$. Take the supremum over $M$.
:::

:::{prf:theorem} Schmidt decomposition
:label: thm-schmidt-decomposition

1. Let $T\in B(H,K)$ be compact, and let $N\in\{0,1,2,\dots,\infty\}$ be the rank of $T$. There are orthonormal families
   $(e_n)_{1\leq n\leq N}$ in $H$ and $(f_n)_{1\leq n\leq N}$ in $K$, indexed by natural numbers $n$, with
$$
T=\sum_{1\leq n\leq N}s_n(T)\,\theta_{f_n,e_n},
$$
   where the series converges in the operator norm. Here $s_n(T)>0$ for all these $n$.
1. Conversely let $N\in\{0,1,2,\dots,\infty\}$, let $(e_n)_{1\leq n\leq N}$ and $(f_n)_{1\leq n\leq N}$ be orthonormal families in $H$ and
   $K$, and let $\sigma_1\geq\sigma_2\geq\dots$ be positive numbers with the same indices such that $\sigma_n\to0$ if $N=\infty$. Then the series
   $\sum_{1\leq n\leq N}\sigma_n\theta_{f_n,e_n}$ converges in the operator norm to a compact operator $T$ of rank $N$, and
   $s_n(T)=\sigma_n$ for $1\leq n\leq N$.
:::

:::{prf:proof}
prop:compact-operators, prop:compact-operator-ideal, prop:self-adjoint-symmetric}
(2) Let $T_m$ be the partial sum over the indices $n<m$. By {prf:ref}`thm-orthonormal-sets`, for $m\leq l$ and $x\in H$,
$$
\|(T_l-T_m)x\|^2=\sum_{m\leq n<l}\sigma_n^2|\langle x,e_n\rangle|^2\leq\sigma_m^2\|x\|^2.
$$
So the series converges in norm, its sum $T$ is compact by {prf:ref}`prop-compact-operators`, and $\|T-T_m\|\leq\sigma_m$. The rank of
$T_m$ is less than $m$. Hence $s_m(T)\leq\sigma_m$ for $1\leq m\leq N$. On the span $M$ of $e_1,\dots,e_m$ we have
$\|Tx\|^2=\sum_{n\leq m}\sigma_n^2|\langle x,e_n\rangle|^2\geq\sigma_m^2\|x\|^2$, and so $s_m(T)\geq\sigma_m$ by
{prf:ref}`thm-singular-values-min-max`(2). The range of $T$ contains all $f_n$. If $N$ is finite, the range is their span. So the rank of $T$ is $N$.

(1) The operator $T^*T$ is compact ({prf:ref}`prop-compact-operator-ideal`) and self-adjoint. By
{prf:ref}`cor-compact-self-adjoint-diagonalisation` there is an orthonormal basis $(e_i)_{i\in I}$ of $H$ with $T^*Te_i=\mu_ie_i$. Here
$\mu_i=\langle T^*Te_i,e_i\rangle=\|Te_i\|^2\geq0$, and for every $r>0$ only finitely many $\mu_i$ are at least $r$. So the indices $i$ with
$\mu_i>0$ can be arranged as a finite or infinite sequence along which $\mu_i$ decreases, and $\mu_i$ tends to $0$ if the sequence is infinite. Write $e_1,e_2,\dots$ for the
corresponding vectors, $\mu_1\geq\mu_2\geq\dots$ for the eigenvalues, and let $\sigma_n=\mu_n^{1/2}$ and $f_n=\sigma_n^{-1}Te_n$. Then
$$
\langle f_m,f_n\rangle=\sigma_m^{-1}\sigma_n^{-1}\langle T^*Te_m,e_n\rangle=\delta_{mn}.
$$
The other basis vectors $e_i$ satisfy $Te_i=0$. So $Tx=\sum_{i\in I}\langle x,e_i\rangle Te_i=\sum_n\sigma_n\langle x,e_n\rangle f_n$ for
$x\in H$, and $T$ is the operator that (2) assigns to $(e_n)$, $(f_n)$, and $(\sigma_n)$. By (2) the number of terms is the rank of $T$, and $\sigma_n=s_n(T)$.
:::

:::{prf:corollary} Eigenvalues and best approximation
:label: cor-singular-values-eigenvalues

Let $T\in B(H,K)$ be compact.

1. For $\lambda>0$ the number of $n\geq1$ with $s_n(T)^2=\lambda$ is $\dim E_\lambda(T^*T)$. If $H$ and $K$ are complex, then the number of
   $n\geq1$ with $s_n(T)=\lambda$ is $\dim E_\lambda(|T|)$. So the singular values of $T$ are those of {prf:ref}`def-singular-values` if
   $H=K$, and those of {prf:ref}`def-finite-dimensional-singular-values` if $H$ and $K$ are finite-dimensional.
1. If $T\in B(H)$ is also positive, then for $\lambda>0$ the number of $n\geq1$ with $s_n(T)=\lambda$ is $\dim E_\lambda(T)$.
1. Let $T=\sum_ks_k(T)\theta_{f_k,e_k}$ be as in {prf:ref}`thm-schmidt-decomposition`(1), let $n\geq1$, and let $R_n$ be the sum of the terms with $k<n$. Then $R_n$ has rank less than
   $n$, and $\|T-R_n\|=s_n(T)$. So the infimum in {prf:ref}`def-approximation-numbers` is attained at $R_n$.
:::

:::{prf:proof}
Write $T=\sum_ks_k(T)\theta_{f_k,e_k}$ as in {prf:ref}`thm-schmidt-decomposition`(1). By {prf:ref}`prop-rank-one-operators`,
$T^*=\sum_ks_k(T)\theta_{e_k,f_k}$ and $T^*T=\sum_ks_k(T)^2\theta_{e_k,e_k}$.

(1) Let $\lambda>0$ and $T^*Tx=\lambda x$. Then $x$ is in the closed span of the $e_k$, and $s_k(T)^2\langle x,e_k\rangle=\lambda\langle x,e_k\rangle$ for
all $k$. So $E_\lambda(T^*T)$ is spanned by the $e_k$ with $s_k(T)^2=\lambda$. For the second claim let $S=\sum_ks_k(T)\theta_{e_k,e_k}$, which converges
by {prf:ref}`thm-schmidt-decomposition`(2). Then $S$ is self-adjoint, $\langle Sx,x\rangle=\sum_ks_k(T)|\langle x,e_k\rangle|^2\geq0$, and
$S^2=T^*T$. So $S=|T|$, and as before $E_\lambda(|T|)$ is spanned by the $e_k$ with $s_k(T)=\lambda$. If $H$ is a real Hilbert space, the operator
$|T|$ of {prf:ref}`def-singular-values` is also positive with $|T|^2=T^*T$. By
{prf:ref}`cor-compact-self-adjoint-diagonalisation`, a compact positive operator $A$ satisfies
$E_\lambda(A)=E_{\lambda^2}(A^2)$ for $\lambda>0$, since it has an orthonormal basis of eigenvectors with eigenvalues $\geq0$. So the claim about {prf:ref}`def-singular-values` also holds for real scalars; here $|T|$ is compact since $\||T|x\|=\|Tx\|$ for all $x$.

(2) As we have just seen, $E_\lambda(T)=E_{\lambda^2}(T^2)=E_{\lambda^2}(T^*T)$. So the claim follows from (1).

(3) The operator $T-R_n$ is the sum of the terms with $k\geq n$. By {prf:ref}`thm-schmidt-decomposition`(2) its norm is $s_n(T)$, or $0$ if there are no
such terms. In the second case the rank of $T$ is less than $n$ and $s_n(T)=0$ by {prf:ref}`prop-approximation-numbers`(4).
:::

:::{prf:example} Diagonal operators and projections
:label: ex-approximation-numbers-diagonal

1. Let $1\leq p\leq\infty$, and let $d=(d_n)_{n\geq1}$ be a sequence in $\mathbb{F}$ with $|d_1|\geq|d_2|\geq\dots$ The diagonal operator
   $D_d\in B(\ell^p)$, $D_dx=(d_nx_n)$, has the approximation numbers $a_n(D_d)=|d_n|$.
1. Let $P\in B(H)$ be the orthogonal projection onto a closed subspace $M$. Then $s_n(P)=1$ for $n\leq\dim M$ and $s_n(P)=0$ for
   $n>\dim M$.
:::

:::{prf:proof}
(1) Let $d'$ be the sequence with $d'_k=d_k$ for $k<n$ and $d'_k=0$ for $k\geq n$. Then $D_{d'}$ has rank less than $n$, and
$\|D_d-D_{d'}\|=\sup_{k\geq n}|d_k|=|d_n|$. So $a_n(D_d)\leq|d_n|$. Now let $d_n\neq0$. Let $\ell^p_n$ be $\mathbb{F}^n$ with the norm of
$\ell^p$, let $J\colon\ell^p_n\to\ell^p$ be the inclusion of the first $n$ coordinates, and let $Q\colon\ell^p\to\ell^p_n$,
$Qx=(x_k/d_k)_{k\leq n}$. Then $\|J\|=1$, $\|Q\|\leq|d_n|^{-1}$, and $QD_dJ$ is the identity of $\ell^p_n$. By
{prf:ref}`prop-approximation-numbers`(3) and (5), $1=a_n(QD_dJ)\leq|d_n|^{-1}a_n(D_d)$.

(2) If $n>\dim M$, use {prf:ref}`prop-approximation-numbers`(4). Let $n\leq\dim M$. Then $s_n(P)\leq\|P\|\leq1$. Let $J\colon M\to H$ be
the inclusion, and let $P_0\in B(H,M)$ be $P$ with values in $M$. Then $P_0PJ=I_M$, and so $1=s_n(I_M)\leq s_n(P)$ by
{prf:ref}`prop-approximation-numbers`(3) and (5).
:::

:::{prf:definition} Ky Fan norms
:label: def-ky-fan-norm

Let $T\in B(H,K)$ and $k\geq1$. The $k$-th *Ky Fan norm* of $T$ is
$$
\|T\|_{(k)}=s_1(T)+s_2(T)+\dots+s_k(T).
$$
So $\|T\|_{(1)}=\|T\|$.
:::

{prf:ref}`cor-ky-fan-norms` shows that $\|\cdot\|_{(k)}$ is a norm.

:::{prf:theorem} Ky Fan's maximum principle
:label: thm-ky-fan-maximum-principle

Let $k\geq1$.

1. For $T\in B(H,K)$,
$$
\|T\|_{(k)}=\sup\Bigl|\sum_{i=1}^m\langle Tx_i,y_i\rangle\Bigr|,
$$
   where the supremum is taken over all $0\leq m\leq k$ and all orthonormal families $(x_1,\dots,x_m)$ in $H$ and $(y_1,\dots,y_m)$ in $K$.
1. For positive $T\in B(H)$,
$$
\|T\|_{(k)}=\sup\sum_{i=1}^m\langle Tx_i,x_i\rangle,
$$
   where the supremum is taken over all $0\leq m\leq k$ and all orthonormal families $(x_1,\dots,x_m)$ in $H$.
:::

:::{prf:proof}
cor:singular-values-comparison, cor:singular-values-eigenvalues, cor:compact-self-adjoint-diagonalisation, prop:hilbert-positive-operators}
(1) Let $(x_i)_{i\leq m}$ and $(y_i)_{i\leq m}$ be orthonormal with $m\leq k$, and let $M$ be the span of the $x_i$. The operator
$S=T|_M\in B(M,K)$ has rank at most $m$. Let $S=\sum_{n\leq N}s_n(S)\theta_{f_n,e_n}$ be its Schmidt decomposition
({prf:ref}`thm-schmidt-decomposition`), where $N\leq m$. Then
$$
\sum_i\langle Tx_i,y_i\rangle=\sum_{n\leq N}s_n(S)\sum_i\langle x_i,e_n\rangle\langle f_n,y_i\rangle.
$$
By the Cauchy–Schwarz inequality and Bessel's inequality ({prf:ref}`thm-orthonormal-sets`(1)), the inner sums have modulus at most
$\|e_n\|\|f_n\|=1$. So the left-hand side has modulus at most $\sum_{n\leq N}s_n(S)\leq\|T\|_{(k)}$, since $s_n(S)\leq s_n(T)$ by
{prf:ref}`prop-approximation-numbers`(3).

For the other inequality let $\varepsilon>0$, and let $M$ be as in {prf:ref}`thm-singular-values-min-max`(3). Let
$S=T|_M=\sum_{n\leq N}s_n(S)\theta_{f_n,e_n}$ be the Schmidt decomposition, and let $m=\min(k,N)$. Then $\langle Te_n,f_n\rangle=s_n(S)$, and
$$
\sum_{n\leq m}\langle Te_n,f_n\rangle=\sum_{n\leq k}s_n(S)\geq\|T\|_{(k)}-k\varepsilon.
$$

(2) By (1) the supremum is at most $\|T\|_{(k)}$. Let $\varepsilon>0$, and let $M$ be as in {prf:ref}`thm-singular-values-min-max`(3). Let
$M'=M+TM$, let $P$ be the orthogonal projection of $H$ onto $M'$, and let $A\in B(M')$, $Ax=PTx$. Then $A$ is positive, since
$\langle Ax,x\rangle=\langle Tx,x\rangle$ for $x\in M'$ and $A$ is symmetric. For $x\in M$ we have $Tx\in M'$ and so $Ax=Tx$. Hence, by
{prf:ref}`cor-singular-values-comparison`(1) and {prf:ref}`prop-approximation-numbers`(3), $s_n(T|_M)=s_n(A|_M)\leq s_n(A)$. Let
$d=\dim M'$. By {prf:ref}`cor-compact-self-adjoint-diagonalisation` and {prf:ref}`cor-singular-values-eigenvalues`(2) there is an orthonormal basis $x_1,\dots,x_d$ of $M'$ with $Ax_n=s_n(A)x_n$. With
$m=\min(k,d)$ we get
$$
\sum_{n\leq m}\langle Tx_n,x_n\rangle=\sum_{n\leq m}\langle Ax_n,x_n\rangle=\sum_{n\leq k}s_n(A)\geq\sum_{n\leq k}s_n(T|_M)\geq\|T\|_{(k)}-k\varepsilon.
$$
:::

:::{prf:corollary} Properties of the Ky Fan norms
:label: cor-ky-fan-norms

Let $k,l\geq1$.

1. $\|\cdot\|_{(k)}$ is a norm on $B(H,K)$, and $\|T\|\leq\|T\|_{(k)}\leq k\|T\|$ and $\|T^*\|_{(k)}=\|T\|_{(k)}$ for $T\in B(H,K)$.
1. $\|RTQ\|_{(k)}\leq\|R\|\,\|T\|_{(k)}\,\|Q\|$ for $T\in B(H,K)$ and operators $R$ and $Q$ between Hilbert spaces for which $RTQ$ is defined.
1. If $S,T\in B(H)$ are positive, then $\|S\|_{(k)}\leq\|S+T\|_{(k)}$ and $\|S\|_{(k)}+\|T\|_{(l)}\leq\|S+T\|_{(k+l)}$.
:::

:::{prf:proof}
(1) For fixed $(x_i)$ and $(y_i)$ the expression $|\sum_i\langle Tx_i,y_i\rangle|$ is a seminorm in $T$. So $\|\cdot\|_{(k)}$ is a seminorm by
{prf:ref}`thm-ky-fan-maximum-principle`(1). The inequalities follow from $\|T\|=s_1(T)\geq s_n(T)\geq0$, and they show that
$\|\cdot\|_{(k)}$ is a norm. The last claim is {prf:ref}`cor-singular-values-comparison`(2).

(2) This follows from {prf:ref}`prop-approximation-numbers`(3).

(3) The first claim follows from {prf:ref}`thm-ky-fan-maximum-principle`(2), since
$\langle Sx,x\rangle\leq\langle(S+T)x,x\rangle$. For the second one let $(x_i)_{i\leq m}$ and $(y_j)_{j\leq m'}$ be orthonormal families in $H$
with $m\leq k$ and $m'\leq l$. Let $M$ be the span of all $x_i$ and $y_j$, let $z_1,\dots,z_d$ be an orthonormal basis of $M$, and let $P$ be
the orthogonal projection onto $M$. Then $d\leq k+l$. The number $\sum_{j\leq d}\langle Sz_j,z_j\rangle$ is the trace of the linear map
$x\mapsto PSx$ on $M$, so it does not depend on the choice of the orthonormal basis ({prf:ref}`prop-trace-of-a-product`). If we extend $(x_i)$ to an orthonormal basis of $M$, we see that
$\sum_i\langle Sx_i,x_i\rangle\leq\sum_{j\leq d}\langle Sz_j,z_j\rangle$, since $S$ is positive. The same holds for $T$ and $(y_j)$. So
$$
\sum_i\langle Sx_i,x_i\rangle+\sum_j\langle Ty_j,y_j\rangle\leq\sum_{j\leq d}\langle(S+T)z_j,z_j\rangle\leq\|S+T\|_{(k+l)}.
$$
Take the suprema over $(x_i)$ and $(y_j)$ and use {prf:ref}`thm-ky-fan-maximum-principle`(2).
:::

% history

The singular value decomposition of real matrices was found by Beltrami in 1873 and by Jordan in
1874 (Sections 2 and 3 of {cite}`Stewart1993`). In 1907 Erhard Schmidt extended it to integral
operators with a continuous kernel that need not be symmetric. He also proved that the partial
sums of the expansion are the best approximations of the kernel by kernels of finite rank with
respect to the mean square (Section 5 of {cite}`Stewart1993`). In 1912 Weyl proved the inequality
for the singular values of a sum in {prf:ref}`prop-approximation-numbers`(2), for symmetric
kernels, and deduced Schmidt's approximation theorem from it (Section 6 of {cite}`Stewart1993`).
According to Stewart, the term singular value comes from the literature on integral equations and
was used in its present sense by Smithies (Section 7 of {cite}`Stewart1993`). The books of
Weidmann (Section 7.1 of {cite}`Weidmann1980`) and of Reed and Simon (Section VI.5 of
{cite}`ReedSimon1980`) present the theory for compact operators on Hilbert spaces.

Pietsch defined the approximation numbers of an operator between Banach spaces. He was led to them
by the best approximation of periodic functions by trigonometric polynomials. Allakhverdiev
observed that for compact operators on a Hilbert space they are the singular values (3.1 and 3.2
of {cite}`DiestelJarchowPietsch2001`). By a theorem of Enflo there are compact operators between
Banach spaces that are not limits of operators of finite rank (p. 446 of
{cite}`DiestelJarchowPietsch2001`). So the second part of
{prf:ref}`prop-approximation-numbers-compact` fails for general Banach spaces $Y$.

Ky Fan proved in 1950 that the sum of the $k$ largest eigenvalues of a Hermitian matrix is the
maximum of the traces of its compressions to subspaces of dimension $k$. In 1951 he proved the
triangle inequality for the sums of the $k$ largest singular values (Section 3 of
{cite}`Moslehian2012`).

% formalisation-note

The spectral theorem for compact self-adjoint operators is proved in Mathlib, in the file
`Mathlib/Analysis/InnerProductSpace/Spectrum.lean` by Heather Macbeth. The other links on this page point to Tau Ceti, by the Tau Ceti
contributors: the basis of eigenvectors is in the file `TauCeti/Analysis/InnerProductSpace/Spectrum.lean`, and everything else in the directory
`TauCeti/Analysis/OperatorIdeal/ApproximationNumber`. There the approximation numbers are
numbered from $0$, so that the $n$-th one is the number $a_{n+1}(T)$ of this page. They are defined for operators between seminormed spaces over a
non-trivially normed field. The Schmidt decomposition is proved there as a sum over a countable index set, and the singular values are the
decreasing rearrangement of its coefficients.
