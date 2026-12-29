(sec-partial-trace)=
# The partial trace and reduced states

The *partial trace* over a finite-dimensional Hilbert space $K$ is the linear map $\operatorname{tr}_K$ from the operators on $H\otimes K$ to the
operators on $H$ that maps $S\otimes T$ to $\operatorname{tr}(T)S$. If $\rho$ is the state of a system that consists of two parts with the spaces $H$
and $K$, then $\operatorname{tr}_K(\rho)$ is the state of the first part: it gives the right probabilities for all measurements of this part. For
example, for the unit vector $u=\frac1{\sqrt2}(e_1\otimes e_1+e_2\otimes e_2)$ of $\mathbb{C}^2\otimes\mathbb{C}^2$ the partial trace of the pure state of
$u$ is $\frac12I$. So a part of a system in a pure state can be in a mixed state. Conversely, every state of $H$ is the partial trace of a pure state of a
larger system.

This page contains the following statements.

* {prf:ref}`def-partial-trace` and {prf:ref}`thm-partial-trace-characterisation`: the partial trace, two characterisations of it, and
  its rules.
* {prf:ref}`prop-partial-trace-positive` and {prf:ref}`def-reduced-state`: positivity, and the reduced states of a state.
* {prf:ref}`prop-pure-reduced-state`: a state with a pure reduced state is a product.
* {prf:ref}`prop-iterated-partial-trace`: partial traces over several factors.
* {prf:ref}`prop-partial-measurement` and {prf:ref}`thm-no-signalling`: a measurement of one part, and its effect on the other part.
* {prf:ref}`thm-purification` and {prf:ref}`thm-uniqueness-of-purifications`: the pure states with a given reduced state.
* {prf:ref}`cor-steering-of-ensembles`: how a measurement of one part produces an ensemble of the other part.
* {prf:ref}`prop-spectra-of-reduced-states`: the eigenvalues of the two reduced states of a pure state.
* {prf:ref}`ex-reduced-states-bell`: the four Bell states.

Throughout, $H$, $K$, and $L$ are complex Hilbert spaces of finite dimension at least $1$, whose inner products are linear in the first variable, and
$H\otimes K$ is the Hilbert space tensor product ({prf:ref}`def-hilbert-tensor-product`). The operator $\theta_{x,y}$ is $z\mapsto\langle z,y\rangle
x$, the set of the density operators on $H$ is $D(H)$ ({prf:ref}`def-density-operator`), and $\operatorname{tr}$ is the trace. The rules of
{prf:ref}`prop-rank-one-operators` and {prf:ref}`prop-tensor-operator-rules` for the operators $\theta_{x,y}$ and $S\otimes T$ are used without further
mention. If $(e_i)$ and $(f_j)$ are orthonormal bases of $H$ and $K$, then the vectors $e_i\otimes f_j$ form an orthonormal basis of $H\otimes K$
({prf:ref}`prop-tensor-orthonormal-basis`). Since $\theta_{e_i,e_k}\otimes\theta_{f_j,f_l}=\theta_{e_i\otimes f_j,e_k\otimes f_l}$, the operators
$S\otimes T$ with $S\in B(H)$ and $T\in B(K)$ span $B(H\otimes K)$.

:::{prf:definition} Partial trace
:label: def-partial-trace

Let $f_1,\dots,f_m$ be an orthonormal basis of $K$. For $X\in B(H\otimes K)$ the *partial trace* of $X$ over $K$ is the operator
$\operatorname{tr}_K(X)\in B(H)$ with

$$
\langle\operatorname{tr}_K(X)h,h'\rangle=\sum_{j=1}^m\langle X(h\otimes f_j),h'\otimes f_j\rangle\qquad(h,h'\in H).
$$

The partial trace $\operatorname{tr}_H(X)\in B(K)$ over $H$ is defined in the same way with an orthonormal basis of $H$.
:::

If $J_j\colon H\to H\otimes K$ is the isometry $h\mapsto h\otimes f_j$, then $\operatorname{tr}_K(X)=\sum_jJ_j^*XJ_j$. The next theorem shows that
$\operatorname{tr}_K(X)$ does not depend on the basis. Everything on this page also holds with $H$ and $K$ exchanged.

:::{prf:theorem} Characterisations of the partial trace
:label: thm-partial-trace-characterisation

1. The map $\operatorname{tr}_K$ is the only map $F\colon B(H\otimes K)\to B(H)$ with

   $$
   \operatorname{tr}(F(X)S)=\operatorname{tr}(X(S\otimes I))\qquad(X\in B(H\otimes K),\ S\in B(H)).
   $$

1. It is linear, and it is the only linear map with $\operatorname{tr}_K(S\otimes T)=\operatorname{tr}(T)S$ for all $S\in B(H)$ and $T\in B(K)$.
1. For $X\in B(H\otimes K)$, $S,S'\in B(H)$, and $T\in B(K)$ we have

   $$
   \begin{aligned}
   \operatorname{tr}(\operatorname{tr}_K(X))&=\operatorname{tr}(X),\\
   \operatorname{tr}_K(X^*)&=\operatorname{tr}_K(X)^*,\\
   \operatorname{tr}_K((S\otimes I)X(S'\otimes I))&=S\operatorname{tr}_K(X)S',\\
   \operatorname{tr}_K((I\otimes T)X)&=\operatorname{tr}_K(X(I\otimes T)).
   \end{aligned}
   $$
:::

:::{prf:proof}
(1) For an orthonormal basis $(e_i)$ of $H$ we have

$$
\begin{aligned}
\operatorname{tr}(\operatorname{tr}_K(X)S)&=\sum_i\langle\operatorname{tr}_K(X)Se_i,e_i\rangle\\
&=\sum_{i,j}\langle X(Se_i\otimes f_j),e_i\otimes f_j\rangle=\operatorname{tr}(X(S\otimes I)).
\end{aligned}
$$

An operator $R$ on $H$ is determined by the numbers $\operatorname{tr}(RS)$ with $S\in B(H)$ ({prf:ref}`thm-density-operators-functionals`(1)), so no
other map has this property.

(2) The map is linear by its definition, and $\langle\operatorname{tr}_K(S\otimes T)h,h'\rangle=\sum_j\langle Sh,h'\rangle\langle
Tf_j,f_j\rangle=\operatorname{tr}(T)\langle Sh,h'\rangle$. The operators $S\otimes T$ span $B(H\otimes K)$.

(3) Both sides of each equation are linear or conjugate linear in $X$, so it is enough to take $X=R\otimes Q$. Then the equations follow from (2), because
$\operatorname{tr}(R\otimes Q)=\operatorname{tr}(R)\operatorname{tr}(Q)$, $\operatorname{tr}(Q^*)=\overline{\operatorname{tr}(Q)}$, and
$\operatorname{tr}(TQ)=\operatorname{tr}(QT)$. The first of these three equations is (1) with $S=I$, together with (2).
:::

For $H=\mathbb{C}^n$ and $K=\mathbb{C}^m$ an operator on $H\otimes K$ is an $n\times n$ matrix of blocks $X_{ik}\in M_m(\mathbb{C})$, with $X=\sum_{i,k}
\theta_{e_i,e_k}\otimes X_{ik}$. Then $\operatorname{tr}_K(X)$ is the matrix $(\operatorname{tr}X_{ik})_{i,k}$, and $\operatorname{tr}_H(X)$ is the sum
$\sum_iX_{ii}$.

:::{prf:proposition} Positivity
:label: prop-partial-trace-positive

If $X\in B(H\otimes K)$ is positive, then $\operatorname{tr}_K(X)$ is positive, and it is $0$ only if $X=0$. The partial trace maps
$D(H\otimes K)$ onto $D(H)$.
:::

:::{prf:proof}
In $\operatorname{tr}_K(X)=\sum_jJ_j^*XJ_j$ every term is positive. The trace of a positive operator is the sum of its eigenvalues, so it is $0$ only for
the operator $0$. Since $\operatorname{tr}(\operatorname{tr}_K(X))=\operatorname{tr}(X)$, the second claim follows, and density operators are mapped to
density operators. If $\rho\in D(H)$ and $\tau\in D(K)$, then $\rho\otimes\tau$ is a density operator with $\operatorname{tr}_K(\rho\otimes\tau)=\rho$.
:::

:::{prf:definition} Reduced states
:label: def-reduced-state

Let $\rho\in D(H\otimes K)$. The *reduced states* of $\rho$ are the density operators $\rho_H=\operatorname{tr}_K(\rho)$ on $H$ and
$\rho_K=\operatorname{tr}_H(\rho)$ on $K$. A state of the form $\sigma\otimes\tau$ with $\sigma\in D(H)$ and $\tau\in D(K)$ is a
*product state*.
:::

By {prf:ref}`thm-partial-trace-characterisation`(1) the expectation of $A\otimes I$ in the state $\rho$ is $\operatorname{tr}(\rho_HA)$ for every
$A\in B(H)$, and $\rho_H$ is the only density operator on $H$ with this property. The reduced states of $\sigma\otimes\tau$ are $\sigma$ and $\tau$.

:::{prf:proposition} States with a pure reduced state
:label: prop-pure-reduced-state

Let $\rho\in D(H\otimes K)$.

1. If $\rho_H$ is a pure state, then $\rho=\rho_H\otimes\rho_K$.
1. If $\rho=\theta_{u,u}$ for a unit vector $u\in H\otimes K$, then $\rho_H$ is pure if and only if $u=v\otimes w$ for some $v\in H$ and
   $w\in K$.
:::

:::{prf:proof}
(1) Let $\rho_H=P=\theta_{v,v}$ for a unit vector $v$. Then $\operatorname{tr}(\rho((I-P)\otimes I))=\operatorname{tr}(P(I-P))=0$, and both factors are
positive. So $\rho((I-P)\otimes I)=0$ by {prf:ref}`prop-trace-positive-products`(2), and $\rho=\rho(P\otimes I)=(P\otimes I)\rho(P\otimes I)$. Let
$W\colon K\to H\otimes K$ be the isometry $k\mapsto v\otimes k$. Then $W^*(h\otimes k)=\langle h,v\rangle k$, so $WTW^*=P\otimes T$ for all $T\in B(K)$. In
particular $WW^*=P\otimes I$, and with $\tau=W^*\rho W$ we get $\rho=WW^*\rho WW^*=W\tau W^*=P\otimes\tau$. Taking the partial trace over $H$ gives
$\rho_K=\tau$.

(2) If $u=v\otimes w$, we may assume that $v$ and $w$ are unit vectors, and then $\rho=\theta_{v,v}\otimes\theta_{w,w}$ and $\rho_H=\theta_{v,v}$.
Conversely, let $\rho_H=\theta_{v,v}$. By (1) we have $\theta_{u,u}=(\theta_{v,v}\otimes I)\theta_{u,u}$, so $u=(\theta_{v,v}\otimes I)u=v\otimes W^*u$ with $W$ as
in the proof of (1).
:::

:::{prf:proposition} Iterated partial traces
:label: prop-iterated-partial-trace

Let $X\in B(H\otimes K\otimes L)$, where $(H\otimes K)\otimes L$ and $H\otimes(K\otimes L)$ are identified by
{prf:ref}`prop-tensor-canonical-unitaries`(3). Then

$$
\begin{aligned}
\operatorname{tr}_K(\operatorname{tr}_L(X))&=\operatorname{tr}_{K\otimes L}(X)\in B(H),\\
\operatorname{tr}_L(\operatorname{tr}_H(X))&=\operatorname{tr}_H(\operatorname{tr}_L(X))\in B(K).
\end{aligned}
$$
:::

:::{prf:proof}
All these maps are linear in $X$. For $X=S\otimes T\otimes R$ the first two operators are $\operatorname{tr}(T)\operatorname{tr}(R)S$, and the other two are
$\operatorname{tr}(S)\operatorname{tr}(R)T$. The operators $S\otimes T\otimes R$ span $B(H\otimes K\otimes L)$.
:::

:::{prf:proposition} Measurement of one part
:label: prop-partial-measurement

Let $\rho\in D(H\otimes K)$, let $(M_x)_{x\in X}$ be a measurement on $H$, and let $E_x=M_x^*M_x$. Then $(M_x\otimes I)_{x\in X}$ is a measurement on
$H\otimes K$. In the state $\rho$ its outcome $x$ has the probability $p_x=\operatorname{tr}(M_x\rho_HM_x^*)=\operatorname{tr}(\rho_HE_x)$. If $p_x>0$, then
the state after the outcome $x$ has the reduced states

$$
p_x^{-1}M_x\rho_HM_x^*\in D(H)\qquad\text{and}\qquad p_x^{-1}\operatorname{tr}_H(\rho(E_x\otimes I))\in D(K).
$$
:::

:::{prf:proof}
We have $\sum_x(M_x\otimes I)^*(M_x\otimes I)=\sum_xE_x\otimes I=I$. By {prf:ref}`thm-partial-trace-characterisation`(3) the partial trace over $K$ of
$(M_x\otimes I)\rho(M_x^*\otimes I)$ is $M_x\rho_HM_x^*$, and by the last rule there, with $H$ and $K$ exchanged, its partial trace over $H$ is
$\operatorname{tr}_H(\rho(E_x\otimes I))$. The probability is the trace of the first of these operators.
:::

So the state of the second part after the measurement depends only on the POVM $(E_x)$ and on the outcome. If the outcome is not known, nothing has
changed for the second part. This is the content of the following theorem, in which the system of $H$ may even be transformed into another one.

:::{prf:theorem} No signalling
:label: thm-no-signalling

1. Let $\rho\in D(H\otimes K)$, and let $M_x\colon H\to H'$ be finitely many linear maps into a finite-dimensional Hilbert space $H'$ with
   $\sum_xM_x^*M_x=I$. Then $\rho'=\sum_x(M_x\otimes I)\rho(M_x\otimes I)^*$ is a density operator on $H'\otimes K$, and
   $\operatorname{tr}_{H'}(\rho')=\operatorname{tr}_H(\rho)$.
1. Let $(E_x)_{x\in X}$ and $(F_y)_{y\in Y}$ be POVMs on $H$ and $K$. Then $(E_x\otimes F_y)_{(x,y)\in X\times Y}$ is a POVM on $H\otimes K$. In the
   state $\rho$ the outcomes $y$ have the probabilities $\sum_x\operatorname{tr}(\rho(E_x\otimes F_y))=\operatorname{tr}(\rho_KF_y)$, whatever the POVM
   $(E_x)$ is.
:::

:::{prf:proof}
(1) The operator $\rho'$ is positive. For $M\colon H\to H'$ we have

$$
\operatorname{tr}_{H'}((M\otimes I)X(M\otimes I)^*)=\operatorname{tr}_H(X(M^*M\otimes I))\qquad(X\in B(H\otimes K)),
$$

since both sides are linear in $X$ and equal to $\operatorname{tr}(SM^*M)T$ for $X=S\otimes T$. The sum over all $M_x$ gives
$\operatorname{tr}_{H'}(\rho')=\operatorname{tr}_H(\rho)$, and so $\operatorname{tr}\rho'=\operatorname{tr}\rho=1$.

(2) The operators $E_x\otimes F_y$ are positive, and their sum is $I\otimes I$. The sum of $\rho(E_x\otimes F_y)$ over $x$ is $\rho(I\otimes F_y)$, and its trace
is $\operatorname{tr}(\rho_KF_y)$ by {prf:ref}`thm-partial-trace-characterisation`(1).
:::

The rest of the page is about pure states of $H\otimes K$. A *purification* of $\rho\in D(H)$ is a unit vector $u$ of $H\otimes K$, for some $K$, with
$\operatorname{tr}_K(\theta_{u,u})=\rho$.

:::{prf:theorem} Purification
:label: thm-purification

Let $\rho\in D(H)$, and let $f_1,\dots,f_m$ be an orthonormal basis of $K$.

1. Every $u\in H\otimes K$ is $\sum_{j=1}^mx_j\otimes f_j$ for unique vectors $x_j\in H$, and
   $\operatorname{tr}_K(\theta_{u,u})=\sum_{j=1}^m\theta_{x_j,x_j}$.
1. There is a purification of $\rho$ in $H\otimes K$ if and only if $\dim K$ is at least the rank of $\rho$. In particular there is one in $H\otimes H$.
1. If $e_1,\dots,e_n$ is an orthonormal basis of $H$, then $\sum_{i=1}^n\rho^{1/2}e_i\otimes e_i\in H\otimes H$ is a purification of $\rho$.
:::

:::{prf:proof}
(1) If $(e_i)$ is an orthonormal basis of $H$ and $u=\sum_{i,j}c_{ij}e_i\otimes f_j$, then $x_j=\sum_ic_{ij}e_i$, and these vectors are unique. With the
isometries $J_j$ from above, $\langle J_j^*u,h\rangle=\langle u,h\otimes f_j\rangle=\langle x_j,h\rangle$ for $h\in H$, so $J_j^*u=x_j$ and
$\operatorname{tr}_K(\theta_{u,u})=\sum_jJ_j^*\theta_{u,u}J_j=\sum_j\theta_{x_j,x_j}$.

(2) The range of $\sum_{j\leq m}\theta_{x_j,x_j}$ is spanned by at most $m$ vectors, so its rank is at most $m$. Conversely, let $r\leq m$ be the rank of $\rho$.
By {prf:ref}`thm-extreme-density-operators`(2) we have $\rho=\sum_{i\leq r}p_i\theta_{e_i,e_i}$ with $p_i>0$ and an orthonormal family $(e_i)$. By (1)
the vector $u=\sum_{i\leq r}\sqrt{p_i}\,e_i\otimes f_i$ satisfies $\operatorname{tr}_K(\theta_{u,u})=\rho$, and $\|u\|^2=\sum_ip_i=1$.

(3) By (1) the reduced state is $\sum_i\theta_{\rho^{1/2}e_i,\rho^{1/2}e_i}=\rho^{1/2}\bigl(\sum_i\theta_{e_i,e_i}\bigr)\rho^{1/2}=\rho$, and the square of the
norm of the vector is the trace of this operator.
:::

:::{prf:theorem} Uniqueness of purifications
:label: thm-uniqueness-of-purifications

Let $u\in H\otimes K$ and $u'\in H\otimes K'$ be unit vectors, where $K'$ is a complex Hilbert space with $\dim K\leq\dim K'<\infty$. Then
$\operatorname{tr}_K(\theta_{u,u})=\operatorname{tr}_{K'}(\theta_{u',u'})$ if and only if there is an isometry $W\colon K\to K'$ with $u'=(I\otimes W)u$. If
$K=K'$, then $W$ is unitary.
:::

:::{prf:proof}
Let $f_1,\dots,f_m$ and $g_1,\dots,g_l$ be orthonormal bases of $K$ and $K'$, with $m\leq l$, and write $u=\sum_{i\leq m}x_i\otimes f_i$ and
$u'=\sum_{j\leq l}y_j\otimes g_j$. Put $x_i=0$ for $m<i\leq l$. By {prf:ref}`thm-purification`(1) the two reduced states are equal if and only if
$\sum_{i\leq l}\theta_{x_i,x_i}=\sum_{j\leq l}\theta_{y_j,y_j}$. In this case {prf:ref}`thm-ensembles-density-operator`(1) gives a unitary $l\times l$ matrix
$(u_{ji})$ with $y_j=\sum_iu_{ji}x_i$. Let $W\colon K\to K'$ be the linear map with $Wf_i=\sum_ju_{ji}g_j$ for $i\leq m$. Since the columns of a unitary matrix
are orthonormal, $W$ is an isometry, and

$$
(I\otimes W)u=\sum_{i\leq m}x_i\otimes\sum_{j\leq l}u_{ji}g_j=\sum_{j\leq l}\Bigl(\sum_{i\leq l}u_{ji}x_i\Bigr)\otimes g_j=\sum_{j\leq l}y_j\otimes g_j=u'.
$$

Conversely, let $u'=(I\otimes W)u=\sum_{i\leq m}x_i\otimes Wf_i$ with an isometry $W$. The vectors $Wf_i$ are orthonormal. If they are completed to an
orthonormal basis of $K'$, then {prf:ref}`thm-purification`(1) with this basis gives $\operatorname{tr}_{K'}(\theta_{u',u'})=\sum_{i\leq
m}\theta_{x_i,x_i}=\operatorname{tr}_K(\theta_{u,u})$. An isometry of $K$ into itself is unitary, as $K$ has finite dimension.
:::

Suppose that two parties share a system in the pure state of a purification $u\in H\otimes K$ of $\rho$. By the following corollary, a measurement of the
second part can turn the first part into a member of any given ensemble with the density operator $\rho$, at random with the right weights.

:::{prf:corollary} Steering of ensembles
:label: cor-steering-of-ensembles

Let $u\in H\otimes K$ be a purification of $\rho\in D(H)$, and let $\rho=\sum_{i=1}^kp_i\rho_i$ with $\rho_i\in D(H)$, $p_i>0$, and $\sum_ip_i=1$. There is
a POVM $(F_i)_{i\leq k}$ on $K$ with

$$
\operatorname{tr}_K(\theta_{u,u}(I\otimes F_i))=p_i\rho_i\qquad(i=1,\dots,k).
$$

So if the second part is measured with this POVM, then the outcome $i$ has the probability $p_i$, and the reduced state on $H$ after it is $\rho_i$.
:::

:::{prf:proof}
Write $p_i\rho_i=\sum_{l\leq N}\theta_{y_{il},y_{il}}$ with vectors $y_{il}\in H$ ({prf:ref}`cor-spectral-invariants`(3)). By adding vectors $0$ we may
take the same number $N$ for all $i$, with $kN\geq\dim K$. Let $K'$ be a Hilbert space with an orthonormal basis $(g_{il})_{i\leq k,\,l\leq N}$, and let
$u'=\sum_{i,l}y_{il}\otimes g_{il}\in H\otimes K'$. By {prf:ref}`thm-purification`(1) this is a purification of $\rho$. So there is an isometry
$W\colon K\to K'$ with $u'=(I\otimes W)u$. Let $Q_i$ be the projection of $K'$ onto the span of $g_{i1},\dots,g_{iN}$, and let $F_i=W^*Q_iW$. These operators
are positive, and $\sum_iF_i=W^*W=I$. For all $S\in B(H)$ we have

$$
\begin{aligned}
\operatorname{tr}\bigl(\operatorname{tr}_K(\theta_{u,u}(I\otimes F_i))S\bigr)&=\operatorname{tr}(\theta_{u,u}(S\otimes F_i))
=\langle(S\otimes W^*Q_iW)u,u\rangle\\
&=\langle(S\otimes Q_i)u',u'\rangle=\sum_l\langle Sy_{il},y_{il}\rangle=\operatorname{tr}(p_i\rho_iS),
\end{aligned}
$$

which proves the equation. The last claim is {prf:ref}`prop-partial-measurement` with $H$ and $K$ exchanged, for a
measurement with this POVM.
:::

:::{prf:proposition} Eigenvalues of the two reduced states
:label: prop-spectra-of-reduced-states

Let $u\in H\otimes K$ be a unit vector and $\rho=\theta_{u,u}$. The reduced states $\rho_H$ and $\rho_K$ have the same eigenvalues different from $0$, with
the same multiplicities. So they have the same rank, and $\operatorname{tr}(\rho_H^2)=\operatorname{tr}(\rho_K^2)$.
:::

:::{prf:proof}
Write $u=\sum_jx_j\otimes f_j$ with an orthonormal basis $(f_j)$ of $K$, and let $T\colon K\to H$ be the linear map with $Tf_j=x_j$. Then
$\rho_H=\sum_j\theta_{x_j,x_j}=TT^*$ by {prf:ref}`thm-purification`(1). For an orthonormal basis $(e_i)$ of $H$ we have

$$
\begin{aligned}
\langle\rho_Kf_l,f_j\rangle&=\sum_i\langle e_i\otimes f_l,u\rangle\langle u,e_i\otimes f_j\rangle\\
&=\sum_i\langle x_j,e_i\rangle\langle e_i,x_l\rangle=\langle x_j,x_l\rangle=\langle T^*Tf_j,f_l\rangle .
\end{aligned}
$$

So the matrix of $\rho_K$ in the basis $(f_j)$ is the transpose of the matrix of $T^*T$. A matrix and its transpose have the same characteristic polynomial, so
$\rho_K$ and $T^*T$, which are self-adjoint, have the same eigenvalues with the same multiplicities. If $\lambda\neq0$, then $T$ maps
the eigenspace of $T^*T$ for $\lambda$ into that of $TT^*$, and $\lambda^{-1}T^*$ maps the second into the first and is the inverse map. So these spaces have the
same dimension.
:::

:::{prf:example} Reduced states of the Bell states
:label: ex-reduced-states-bell

Let $e_1,e_2$ be the standard basis of $\mathbb{C}^2$. The vectors

$$
\begin{aligned}
&\tfrac1{\sqrt2}(e_1\otimes e_1+e_2\otimes e_2),&&\tfrac1{\sqrt2}(e_1\otimes e_1-e_2\otimes e_2),\\
&\tfrac1{\sqrt2}(e_1\otimes e_2+e_2\otimes e_1),&&\tfrac1{\sqrt2}(e_1\otimes e_2-e_2\otimes e_1)
\end{aligned}
$$

form an orthonormal basis of $\mathbb{C}^2\otimes\mathbb{C}^2$, and their pure states are the four *Bell states*. In each case $u=\frac1{\sqrt2}(x_1\otimes
e_1+x_2\otimes e_2)$ with an orthonormal basis $x_1,x_2$ of $\mathbb{C}^2$, so the reduced state on the first factor is
$\frac12(\theta_{x_1,x_1}+\theta_{x_2,x_2})=\frac12I$, and in the same way the one on the second factor is $\frac12I$. The state $\frac14I$ on
$\mathbb{C}^2\otimes\mathbb{C}^2$ has these reduced states too, so a state is not determined by its reduced states. The four vectors are purifications of the
same state, and each is obtained from the first by an operator $I\otimes W$ with a unitary matrix $W$, up to a factor of absolute value $1$: these are $I$,
$\sigma_3$, $\sigma_1$, and $\sigma_2$.

For $S,T\in M_2(\mathbb{C})$ and the first vector $u$ we have $\langle(S\otimes T)u,u\rangle=\frac12\sum_{i,k}\langle Se_k,e_i\rangle\langle
Te_k,e_i\rangle=\frac12\operatorname{tr}(ST^{\mathsf t})$. For unit vectors $a,b\in\mathbb{R}^3$ the transpose of $\sigma(b)$ is $\sigma(b')$ with
$b'=(b_1,-b_2,b_3)$, so the expectation of $\sigma(a)\otimes\sigma(b)$ is $a\cdot b'$. If $b'=a$, this is $1$: the two measurements of the spin always
have the same outcome, although each outcome alone has the probability $\frac12$.
:::

% history

Nielsen and Chuang explain why the partial trace, and no other operation, describes a part of a
system: only it gives the right mean values for all observables of the part (Box 2.6, p. 107 of
{cite}`NielsenChuang2010`). For the introduction of density operators see the History of
[](#sec-density-operators).

Nielsen and Chuang attribute {prf:ref}`thm-uniqueness-of-purifications` and
{prf:ref}`cor-steering-of-ensembles`, for ensembles of pure states, to Hughston, Jozsa, and
Wootters ({cite}`HughstonJozsaWootters1993`; p. 119 of {cite}`NielsenChuang2010`).

The proofs of this page are arranged for it. Nielsen and Chuang {cite:p}`NielsenChuang2010`,
Watrous {cite:p}`Watrous2018`, and Wilde {cite:p}`Wilde2013` treat the same subjects.

% formalisation-note

Tau Ceti, by the Tau Ceti contributors, defines the two partial traces of matrices and proves their rules in the file
`TauCeti/LinearAlgebra/Matrix/Trace/Partial.lean`. The results on purifications correspond to results on the factorisations $A^*A$ of a positive semidefinite
matrix, in `TauCeti/Analysis/Matrix/GramFactorization.lean` and `TauCeti/Analysis/Matrix/GramFactorization/Uniqueness.lean`. That $AB$ and $BA$ have the same
eigenvalues different from $0$ is in Mathlib, in `Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean`, by Kim Morrison. The file
`TauCeti/Analysis/Matrix/Entropy.lean` of Tau Ceti proves that the von Neumann entropy of a density matrix is at most the sum of the entropies of its
two partial traces, the reduced states. The theorem that there is no signalling was not found in either library.
