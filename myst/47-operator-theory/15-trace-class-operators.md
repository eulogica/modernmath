(sec-trace-class-operators)=
# Trace-class operators and the trace

A trace-class operator is an operator between Hilbert spaces whose singular values have a finite sum. For a trace-class operator $T$ on a Hilbert
space with an orthonormal basis $(e_i)$ the trace $\sum_i\langle Te_i,e_i\rangle$ converges, and it does not depend on the basis. So the trace of a matrix
extends to these operators. For example, the diagonal operator on $\ell^2$ with the entries $\frac12,\frac14,\frac18,\dots$ is of trace class, and its trace is $1$.

This page contains the following statements.

* {prf:ref}`def-trace-class-operator`, {prf:ref}`prop-trace-norm`, and {prf:ref}`thm-trace-class-complete`: trace-class
operators, the trace norm, and the completeness of the trace class.
* {prf:ref}`thm-trace-class-series`: trace-class operators as sums of operators of rank one.
* {prf:ref}`thm-operator-trace`, {prf:ref}`def-operator-trace`, and {prf:ref}`prop-operator-trace`: the trace and its
properties.
* {prf:ref}`thm-hilbert-schmidt-product` and {prf:ref}`cor-trace-integral-operators`: products of two Hilbert–Schmidt operators, and
the trace of a product of integral operators.
* {prf:ref}`thm-positive-trace-class`: positive operators and the absolute value.
* {prf:ref}`thm-trace-pairing`: the operator norm and the trace norm in terms of the trace.
* {prf:ref}`ex-trace-class-operators`: diagonal operators and the shift.

Throughout, the scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $H$, $K$, $L$, $H'$, and $K'$ are Hilbert spaces over $\mathbb{F}$, which
need not be separable. The numbers $s_n(T)$ are the singular values ({prf:ref}`def-approximation-numbers`), $\|T\|_{(k)}=s_1(T)+\dots+s_k(T)$ is
the $k$-th Ky Fan norm, $\|T\|_2$ is the Hilbert–Schmidt norm ({prf:ref}`def-hilbert-schmidt-operator`), and $\theta_{x,y}$ is the rank-one operator
$z\mapsto\langle z,y\rangle x$.

:::{prf:definition} Trace-class operators
:label: def-trace-class-operator

For $T\in B(H,K)$ let
$$
\|T\|_1=\sum_{n=1}^\infty s_n(T)\in[0,\infty].
$$
The operator $T$ is of *trace class* if $\|T\|_1<\infty$, and $\|T\|_1$ is then its *trace norm*. The set of trace-class operators from $H$ to
$K$ is written $S_1(H,K)$, and $S_1(H)=S_1(H,H)$.
:::

For complex Hilbert spaces this agrees with {prf:ref}`def-sigma-topologies`, where the norm is defined as the trace of $|T|$. This is shown in
{prf:ref}`thm-positive-trace-class`.

:::{prf:proposition} The trace norm
:label: prop-trace-norm

1. $\|T\|\leq\|T\|_2\leq\|T\|_1$ for $T\in B(H,K)$. So a trace-class operator is a Hilbert–Schmidt operator, and it is compact.
1. $S_1(H,K)$ is a linear subspace of $B(H,K)$, and $\|\cdot\|_1$ is a norm on it. Moreover $\|T^*\|_1=\|T\|_1$ for $T\in B(H,K)$.
1. If $T\in S_1(H,K)$, $R\in B(K,K')$, and $Q\in B(H',H)$, then $RTQ\in S_1(H',K')$ and $\|RTQ\|_1\leq\|R\|\,\|T\|_1\,\|Q\|$. In particular $S_1(H)$ is a
   two-sided ideal of $B(H)$.
1. Every operator of finite rank is of trace class, and $\|\theta_{x,y}\|_1=\|x\|\,\|y\|$ for $x\in K$ and $y\in H$. If $P$ is the orthogonal projection onto
   a closed subspace $M$ of $H$, then $\|P\|_1=\dim M$ if $M$ is finite-dimensional, and $\|P\|_1=\infty$ otherwise.
1. If $(T_i)$ is a net in $B(H,K)$ with $T_ix\to Tx$ for every $x\in H$, where $T\in B(H,K)$, then $\|T\|_1\leq\liminf_i\|T_i\|_1$.
:::

:::{prf:proof}
cor:singular-values-comparison, ex:approximation-numbers-diagonal}
(1) By {prf:ref}`thm-hilbert-schmidt-singular-values`, $\|T\|_2^2=\sum_ns_n(T)^2\leq(\sum_ns_n(T))^2$. The rest is contained in {prf:ref}`prop-hilbert-schmidt-norm`(1) and
{prf:ref}`thm-hilbert-schmidt-singular-values`.

(2) and (3) We have $\|T\|_1=\sup_k\|T\|_{(k)}$. So the claims follow from {prf:ref}`cor-ky-fan-norms`(1) and (2).

(4) If $T$ has finite rank, only finitely many $s_n(T)$ are not $0$ ({prf:ref}`prop-approximation-numbers`(4)). For $T=\theta_{x,y}$ only
$s_1(T)=\|T\|=\|x\|\|y\|$ can be non-zero. The last claim follows from {prf:ref}`ex-approximation-numbers-diagonal`(2).

(5) By {prf:ref}`cor-singular-values-comparison`(3), for every $k$,
$$
\|T\|_{(k)}\leq\sum_{n=1}^k\liminf_is_n(T_i)\leq\liminf_i\sum_{n=1}^ks_n(T_i)\leq\liminf_i\|T_i\|_1.
$$
Take the supremum over $k$.
:::

:::{prf:theorem} Sums of operators of rank one
:label: thm-trace-class-series

An operator $T\in B(H,K)$ is of trace class if and only if there are sequences $(x_n)_{n\geq1}$ in $K$ and $(y_n)_{n\geq1}$ in $H$ with
$$
T=\sum_{n=1}^\infty\theta_{x_n,y_n}\quad\text{and}\quad\sum_{n=1}^\infty\|x_n\|\,\|y_n\|<\infty.
$$
In this case $\|T\|_1$ is the minimum of the numbers $\sum_n\|x_n\|\|y_n\|$ over all such representations of $T$.
:::

:::{prf:proof}
Under the second condition the series converges absolutely in the operator norm. By {prf:ref}`prop-trace-norm`(5), (2), and (4),
$$
\|T\|_1\leq\liminf_{m\to\infty}\Bigl\|\sum_{n=1}^m\theta_{x_n,y_n}\Bigr\|_1\leq\sum_{n=1}^\infty\|x_n\|\,\|y_n\|.
$$
Conversely let $T$ be of trace class. Then $T$ is compact, and it has a Schmidt decomposition $T=\sum_{n\leq N}s_n(T)\theta_{f_n,e_n}$
({prf:ref}`thm-schmidt-decomposition`). Put $x_n=s_n(T)f_n$ and $y_n=e_n$ for $n\leq N$, and $x_n=0$ and $y_n=0$ for $n>N$. Then
$\sum_n\|x_n\|\|y_n\|=\sum_ns_n(T)=\|T\|_1$.
:::

:::{prf:theorem} Completeness of the trace class
:label: thm-trace-class-complete

$S_1(H,K)$ is a Banach space with the norm $\|\cdot\|_1$, and the operators of finite rank are dense in it.
:::

:::{prf:proof}
Let $(T_m)$ be a Cauchy sequence for $\|\cdot\|_1$. By {prf:ref}`prop-trace-norm`(1) it is a Cauchy sequence in $B(H,K)$, so it has a limit $T$ there. Let
$\varepsilon>0$, and let $\|T_l-T_m\|_1\leq\varepsilon$ for $l,m\geq m_0$. {prf:ref}`prop-trace-norm`(5) gives
$\|T-T_m\|_1\leq\liminf_l\|T_l-T_m\|_1\leq\varepsilon$ for $m\geq m_0$. So $T\in S_1(H,K)$ and $\|T-T_m\|_1\to0$.

Now let $T\in S_1(H,K)$, and let $R_m$ be the sum of the terms with $n<m$ of its Schmidt decomposition. By {prf:ref}`thm-schmidt-decomposition`(2) the singular values of
$T-R_m$ are $s_m(T),s_{m+1}(T),\dots$ So $\|T-R_m\|_1=\sum_{n\geq m}s_n(T)\to0$.
:::

:::{prf:theorem} Existence of the trace
:label: thm-operator-trace

Let $T\in S_1(H)$.

1. For every orthonormal basis $(e_i)_{i\in I}$ of $H$ we have $\sum_{i\in I}|\langle Te_i,e_i\rangle|\leq\|T\|_1$. The sum
   $\sum_{i\in I}\langle Te_i,e_i\rangle$ does not depend on the basis.
1. If $T=\sum_{n\geq1}\theta_{x_n,y_n}$ with $\sum_n\|x_n\|\|y_n\|<\infty$, then $\sum_{i\in I}\langle Te_i,e_i\rangle=\sum_{n\geq1}\langle x_n,y_n\rangle$.
:::

:::{prf:proof}
Let $T=\sum_n\theta_{x_n,y_n}$ with $\sum_n\|x_n\|\|y_n\|<\infty$; such a representation exists by {prf:ref}`thm-trace-class-series`. Then
$\langle Te_i,e_i\rangle=\sum_n\langle e_i,y_n\rangle\langle x_n,e_i\rangle$. By the Cauchy–Schwarz inequality and Parseval's identity
({prf:ref}`thm-orthonormal-basis-characterisation`),
$$
\sum_{n\geq1}\sum_{i\in I}|\langle e_i,y_n\rangle\langle x_n,e_i\rangle|\leq\sum_{n\geq1}\|x_n\|\,\|y_n\|<\infty.
$$
So $\sum_i|\langle Te_i,e_i\rangle|\leq\sum_n\|x_n\|\|y_n\|$, and we may exchange the two sums. Since $\sum_i\langle x_n,e_i\rangle\overline{\langle y_n,e_i\rangle}=\langle x_n,y_n\rangle$, we get (2). The
right-hand side of (2) does not contain the basis. This proves the second claim of (1). For the first one, choose a representation with $\sum_n\|x_n\|\|y_n\|=\|T\|_1$.
:::

:::{prf:definition} Trace
:label: def-operator-trace

The *trace* of an operator $T\in S_1(H)$ is the number
$$
\operatorname{Tr}T=\sum_{i\in I}\langle Te_i,e_i\rangle\in\mathbb{F},
$$
where $(e_i)_{i\in I}$ is any orthonormal basis of $H$.
:::

:::{prf:proposition} Properties of the trace
:label: prop-operator-trace

1. $\operatorname{Tr}$ is a linear functional on $S_1(H)$, $|\operatorname{Tr}T|\leq\|T\|_1$, and $\operatorname{Tr}T^*=\overline{\operatorname{Tr}T}$.
1. $\operatorname{Tr}\theta_{x,y}=\langle x,y\rangle$ for $x,y\in H$. If $H$ is finite-dimensional, $\operatorname{Tr}T$ is the trace of the linear map $T$, that is, of its matrix with respect to a basis.
1. Let $T\in S_1(H,K)$ and $A\in B(K,H)$. Then $\operatorname{Tr}(AT)=\operatorname{Tr}(TA)$ and $|\operatorname{Tr}(AT)|\leq\|A\|\,\|T\|_1$.
:::

:::{prf:proof}
(1) follows from {prf:ref}`def-operator-trace` and {prf:ref}`thm-operator-trace`(1), since $\langle T^*e_i,e_i\rangle=\overline{\langle Te_i,e_i\rangle}$.

(2) The first claim is a case of {prf:ref}`thm-operator-trace`(2). In finite dimension the numbers $\langle Te_i,e_i\rangle$ are the diagonal
entries of the matrix of $T$ with respect to $(e_i)$, and the trace of the matrix does not depend on the basis ({prf:ref}`prop-trace-of-a-product`).

(3) Let $T=\sum_n\theta_{x_n,y_n}$ with $\sum_n\|x_n\|\|y_n\|<\infty$ ({prf:ref}`thm-trace-class-series`). By {prf:ref}`prop-rank-one-operators`(3),
$AT=\sum_n\theta_{Ax_n,y_n}$ and $TA=\sum_n\theta_{x_n,A^*y_n}$. Hence, by {prf:ref}`thm-operator-trace`(2),
$$
\operatorname{Tr}(AT)=\sum_n\langle Ax_n,y_n\rangle=\sum_n\langle x_n,A^*y_n\rangle=\operatorname{Tr}(TA).
$$
The inequality follows from (1) and {prf:ref}`prop-trace-norm`(3).
:::

:::{prf:theorem} Products of Hilbert–Schmidt operators
:label: thm-hilbert-schmidt-product

1. If $T\in S_2(H,K)$ and $S\in S_2(K,L)$, then $ST\in S_1(H,L)$ and $\|ST\|_1\leq\|S\|_2\|T\|_2$.
1. If $T\in S_2(H,K)$ and $S\in S_2(K,H)$, then $\operatorname{Tr}(ST)=\operatorname{Tr}(TS)$.
1. If $S,T\in S_2(H,K)$, then $\langle S,T\rangle=\operatorname{Tr}(T^*S)$ for the inner product of {prf:ref}`thm-hilbert-schmidt-hilbert-space`. In particular $\|T\|_2^2=\operatorname{Tr}(T^*T)$.
1. Every $T\in S_1(H,K)$ is a product $T=SR$ with $R\in S_2(H)$, $S\in S_2(H,K)$, and $\|S\|_2\|R\|_2=\|T\|_1$.
:::

:::{prf:proof}
lem:hilbert-schmidt-sum, thm:schmidt-decomposition, thm:hilbert-schmidt-singular-values, thm:orthonormal-basis-characterisation}
(1) Let $(x_i)_{i\leq m}$ and $(y_i)_{i\leq m}$ be orthonormal families in $H$ and $L$. They can be extended to orthonormal bases
({prf:ref}`thm-orthonormal-basis-existence`), so by {prf:ref}`prop-hilbert-schmidt-norm`(2)
$$
\Bigl|\sum_i\langle STx_i,y_i\rangle\Bigr|\leq\sum_i\|Tx_i\|\,\|S^*y_i\|\leq\Bigl(\sum_i\|Tx_i\|^2\Bigr)^{1/2}\Bigl(\sum_i\|S^*y_i\|^2\Bigr)^{1/2}\leq\|T\|_2\,\|S\|_2.
$$
By {prf:ref}`thm-ky-fan-maximum-principle`(1), $\|ST\|_{(k)}\leq\|S\|_2\|T\|_2$ for every $k$.

(3) Since $T^*S\in S_1(H)$ by (1), we have $\operatorname{Tr}(T^*S)=\sum_i\langle T^*Se_i,e_i\rangle=\sum_i\langle Se_i,Te_i\rangle=\langle S,T\rangle$ for every orthonormal basis $(e_i)$ of $H$.

(2) Let $(e_i)$ and $(f_j)$ be orthonormal bases of $H$ and $K$. As in (3), and by Parseval's identity,
$$
\operatorname{Tr}(ST)=\sum_i\langle Te_i,S^*e_i\rangle=\sum_i\sum_j\langle Te_i,f_j\rangle\langle Sf_j,e_i\rangle.
$$
This double sum converges absolutely by the Cauchy–Schwarz inequality and {prf:ref}`lem-hilbert-schmidt-sum`. If $S$ and $T$ change their roles, the same calculation gives
$\operatorname{Tr}(TS)=\sum_j\sum_i\langle Sf_j,e_i\rangle\langle Te_i,f_j\rangle$, which is the same number.

(4) Let $T=\sum_{n\leq N}s_n(T)\theta_{f_n,e_n}$ be the Schmidt decomposition, and let $R=\sum_{n\leq N}s_n(T)^{1/2}\theta_{e_n,e_n}$ and
$S=\sum_{n\leq N}s_n(T)^{1/2}\theta_{f_n,e_n}$. By {prf:ref}`thm-schmidt-decomposition`(2) the singular values of $R$ and of $S$ are $s_n(T)^{1/2}$. So
$\|R\|_2^2=\|S\|_2^2=\|T\|_1$ by {prf:ref}`thm-hilbert-schmidt-singular-values`. Finally $SRe_n=s_n(T)f_n=Te_n$, and both $SR$ and $T$ vanish on the orthogonal complement of the
vectors $e_n$. So $SR=T$.
:::

:::{prf:corollary} Trace of a product of integral operators
:label: cor-trace-integral-operators

Let $(X,\mu)$ and $(Y,\nu)$ be $\sigma$-finite measure spaces, let $k\in L^2(\mu\otimes\nu)$ and $l\in L^2(\nu\otimes\mu)$ with scalars in $\mathbb{F}$, and let $T_k\colon L^2(\nu)\to L^2(\mu)$ and
$T_l\colon L^2(\mu)\to L^2(\nu)$ be the integral operators of {prf:ref}`thm-hilbert-schmidt-integral-operators`. Then $T_kT_l\in S_1(L^2(\mu))$ and
$$
\operatorname{Tr}(T_kT_l)=\int_X\int_Yk(x,y)\,l(y,x)\,d\nu(y)\,d\mu(x).
$$
:::

:::{prf:proof}
Let $l^*(x,y)=\overline{l(y,x)}$. This function is in $L^2(\mu\otimes\nu)$. For $f\in L^2(\mu)$ and $g\in L^2(\nu)$, {prf:ref}`thm-fubini` gives
$$
\langle T_lf,g\rangle=\int_X\int_Yl(y,x)f(x)\overline{g(y)}\,d\nu(y)\,d\mu(x)=\langle f,T_{l^*}g\rangle,
$$
since the integrand is integrable by the Cauchy–Schwarz inequality. So $T_l^*=T_{l^*}$. The operators $T_k$ and $T_l$ are Hilbert–Schmidt operators, and so $T_kT_l$ is of trace class by
{prf:ref}`thm-hilbert-schmidt-product`(1). The isometry $k\mapsto T_k$ preserves inner products ({prf:ref}`prop-polarization`). By {prf:ref}`thm-hilbert-schmidt-product`(2) and (3)
$$
\operatorname{Tr}(T_kT_l)=\operatorname{Tr}(T_lT_k)=\operatorname{Tr}((T_{l^*})^*T_k)=\langle T_k,T_{l^*}\rangle=\int_{X\times Y}k\,\overline{l^*}\,d(\mu\otimes\nu),
$$
and the last integral is the iterated integral above by {prf:ref}`thm-fubini`.
:::

:::{prf:theorem} Positive operators
:label: thm-positive-trace-class

1. Let $T\in B(H)$ be positive, and let $(e_i)_{i\in I}$ be an orthonormal basis of $H$. Then $\sum_{i\in I}\langle Te_i,e_i\rangle=\|T\|_1$ in $[0,\infty]$. So $T$ is
   of trace class if and only if this sum is finite, and then $\operatorname{Tr}T=\|T\|_1$.
1. Let $H$ and $K$ be complex, and let $T\in B(H,K)$. Then $T$ is of trace class if and only if $|T|$ is, and then $\|T\|_1=\operatorname{Tr}|T|$.
:::

:::{prf:proof}
(1) If $F\subseteq I$ is finite with $k\geq1$ elements, then $\sum_{i\in F}\langle Te_i,e_i\rangle\leq\|T\|_{(k)}\leq\|T\|_1$ by {prf:ref}`thm-ky-fan-maximum-principle`(2). So the sum over $I$ is at
most $\|T\|_1$. For the other inequality, let $c$ be the sum over $I$, and suppose that $c<\infty$. By the same theorem we have to show that $\sum_{l\leq m}\langle Tx_l,x_l\rangle\leq c$ for every finite orthonormal family
$x_1,\dots,x_m$ in $H$. For a finite set $F\subseteq I$ let $P_F$ be the orthogonal projection onto the span $M_F$ of the $e_i$ with $i\in F$. The operator $x\mapsto P_FTx$ on the
finite-dimensional space $M_F$ is positive, so there are an orthonormal basis $(g_j)$ of $M_F$ and numbers $\lambda_j\geq0$ with
$P_FTx=\sum_j\lambda_j\langle x,g_j\rangle g_j$ for $x\in M_F$. Since $\langle P_Fx_l,g_j\rangle=\langle x_l,g_j\rangle$, Bessel's inequality gives
$$
\sum_{l\leq m}\langle TP_Fx_l,P_Fx_l\rangle=\sum_j\lambda_j\sum_{l\leq m}|\langle x_l,g_j\rangle|^2\leq\sum_j\lambda_j.
$$
The right-hand side is the trace of the operator $x\mapsto P_FTx$ on $M_F$, so it equals $\sum_{i\in F}\langle Te_i,e_i\rangle\leq c$. The vectors $P_Fx_l$ converge to $x_l$ along the finite sets $F$
({prf:ref}`thm-orthonormal-basis-characterisation`). So the left-hand side converges to $\sum_{l\leq m}\langle Tx_l,x_l\rangle$.

(2) By {prf:ref}`cor-singular-values-comparison`(1), $T$ and $|T|$ have the same singular values. So $\|T\|_1=\||T|\|_1$, and (1) applies to $|T|$.
:::

:::{prf:theorem} Norms in terms of the trace
:label: thm-trace-pairing

Let $T\in B(H,K)$. Below, $B$ runs over the operators of finite rank from $K$ to $H$.

1. $\|T\|=\sup\{|\operatorname{Tr}(BT)|:\|B\|_1\leq1\}$.
1. $\|T\|_1=\sup\{|\operatorname{Tr}(BT)|:\|B\|\leq1\}$ in $[0,\infty]$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-operator-trace`(3), $|\operatorname{Tr}(BT)|=|\operatorname{Tr}(TB)|\leq\|T\|\|B\|_1$. For unit vectors $x\in H$ and $y\in K$ let $B=\theta_{x,y}$. Then $\|B\|_1=1$ and
$\operatorname{Tr}(BT)=\operatorname{Tr}\theta_{x,T^*y}=\langle x,T^*y\rangle=\langle Tx,y\rangle$. The supremum of $|\langle Tx,y\rangle|$ over $x$ and $y$ is $\|T\|$. If $H=0$ or $K=0$, both sides are $0$.

(2) By {prf:ref}`prop-operator-trace`(3), $|\operatorname{Tr}(BT)|\leq\|B\|\|T\|_1$; this is trivial if $\|T\|_1=\infty$ and $B\neq0$. Now let $(x_i)_{i\leq m}$ and $(y_i)_{i\leq m}$ be orthonormal families in $H$ and
$K$, and let $B=\sum_{i\leq m}\theta_{x_i,y_i}$. Then $\|By\|^2=\sum_i|\langle y,y_i\rangle|^2\leq\|y\|^2$ for $y\in K$, so $\|B\|\leq1$. Moreover
$\operatorname{Tr}(BT)=\sum_i\langle x_i,T^*y_i\rangle=\sum_i\langle Tx_i,y_i\rangle$. By {prf:ref}`thm-ky-fan-maximum-principle`(1) the supremum is at least $\|T\|_{(k)}$ for every $k$.
:::

So $S_1(K,H)$ embeds isometrically into the dual space of the compact operators from $H$ to $K$, and $B(H,K)$ into the dual space of $S_1(K,H)$. For complex Hilbert spaces and
$H=K$, {prf:ref}`thm-trace-class-duality` says that these embeddings are surjective.

:::{prf:example} Diagonal operators and the shift
:label: ex-trace-class-operators

1. Let $d=(d_n)_{n\geq1}$ be a bounded sequence in $\mathbb{F}$ and $D_d\in B(\ell^2)$, $D_dx=(d_nx_n)$. Then $\|D_d\|_1=\sum_n|d_n|$. So $D_d$ is of trace class if and only if
   $d\in\ell^1$, and then $\operatorname{Tr}D_d=\sum_nd_n$.
1. The diagonal operator on $\ell^2$ with the entries $1/n$ is a Hilbert–Schmidt operator, but it is not of trace class.
1. Let $S\in B(\ell^2)$ be the shift, $S(x_1,x_2,\dots)=(0,x_1,x_2,\dots)$. Then $\langle Se_n,e_n\rangle=0$ for the unit vectors $e_n$, but $S$ is not of trace class. So
   the convergence of $\sum_n\langle Te_n,e_n\rangle$ for one orthonormal basis does not imply that $T$ is of trace class.
:::

:::{prf:proof}
(1) For $n\geq1$ let $u_n\in\mathbb{F}$ with $|u_n|=1$ and $\overline{u_n}d_n=|d_n|$. By {prf:ref}`thm-ky-fan-maximum-principle`(1) for the families $(e_n)_{n\leq m}$ and $(u_ne_n)_{n\leq m}$,
$\|D_d\|_{(m)}\geq\sum_{n\leq m}|d_n|$. So $\|D_d\|_1\geq\sum_n|d_n|$. If the sum is finite, then $D_d=\sum_nd_n\theta_{e_n,e_n}$, and
{prf:ref}`thm-trace-class-series` and {prf:ref}`thm-operator-trace`(2) give the rest.

(2) This follows from (1) and {prf:ref}`ex-hilbert-schmidt-operators`(1).

(3) The operator $S$ is not compact, since $\|Se_n-Se_m\|=\sqrt2$ for $n\neq m$. So it is not of trace class by {prf:ref}`prop-trace-norm`(1).
:::

% history

In his book on quantum mechanics of 1932 von Neumann looked for the traces of operators on
infinite-dimensional spaces. His argument was at first heuristic, and he laid the foundations
later together with Schatten. The trace class was originally defined as the set of products of two
Hilbert–Schmidt operators (1.21, p. 447 of {cite}`DiestelJarchowPietsch2001`). Nuclear operators
extend the notion to Banach spaces ([](#sec-operator-ideals-banach-spaces)). They were introduced
in the early 1950s, when Grothendieck and Ruston extended Fredholm's theory of determinants to
Banach spaces and needed operators with a trace (2.3, pp. 449–450 of
{cite}`DiestelJarchowPietsch2001`).

Reed and Simon define the trace class by the condition $\operatorname{Tr}|T|<\infty$, for a
separable complex Hilbert space, and derive the properties of the trace from the polar
decomposition (Section VI.6 of {cite}`ReedSimon1980`). Weidmann starts with the singular values,
for operators between two Hilbert spaces over either field, and proves
{prf:ref}`thm-trace-class-series` (Section 7.1 of {cite}`Weidmann1980`). This page also starts
with the singular values. It uses the maximum principle for the Ky Fan norms instead of the polar
decomposition, so that both scalar fields are treated together.

% formalisation-note

The links on this page point to Tau Ceti, by the Tau Ceti contributors, mainly to the files whose names contain `TraceClass` in the directory `TauCeti/Analysis/OperatorIdeal`. The trace norm is called `nuclearENorm` there
and has values in $[0,\infty]$. The trace is defined for every operator on a Hilbert space, with the value $0$ if the operator is not of trace class. The trace of a product of integral operators is computed in the directory
`TauCeti/MeasureTheory/Function/Lp/Operator/Integral`.
