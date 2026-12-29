(sec-quantum-measurements)=
# Quantum measurements

A *measurement* of a quantum system with a finite-dimensional Hilbert space $H$ is a finite family of operators $M_x$ on $H$ with
$\sum_xM_x^*M_x=I$. If the system is in the state $\rho$, then the outcome $x$ has the probability $\operatorname{tr}(M_x\rho M_x^*)$. For example,
if $e_1,\dots,e_n$ is an orthonormal basis of $H$, then the projections onto the lines $\mathbb{C}e_i$ form a measurement, and a system in the pure
state given by a unit vector $v$ has the outcome $i$ with the probability $|\langle v,e_i\rangle|^2$. The probabilities depend only on the positive
operators $M_x^*M_x$. A self-adjoint operator defines a measurement by its spectral projections, whose outcomes are its eigenvalues.

This page contains the following statements.

* {prf:ref}`def-quantum-measurement` and {prf:ref}`def-finite-povm`: measurements, and positive operator-valued measures with finitely many
  outcomes.
* {prf:ref}`prop-povm-of-measurement`: the positive operator-valued measure of a measurement, and its characterisation by probabilities.
* {prf:ref}`prop-projective-measurements`: projective measurements, and what happens when they are repeated.
* {prf:ref}`def-quantum-observable` and {prf:ref}`prop-mean-and-variance`: observables, their mean values and variances.
* {prf:ref}`thm-distinguishable-states`: when a measurement tells several states apart with certainty.
* {prf:ref}`thm-compatible-observables`: observables that can be measured together.
* {prf:ref}`thm-uncertainty-inequality`: the Robertson–Schrödinger inequality for the variances of two observables.
* {prf:ref}`thm-naimark-finite-povm`: every positive operator-valued measure as a compression of a projective measurement.
* {prf:ref}`thm-measurement-with-ancilla`: every measurement by a unitary operator and a projective measurement of an auxiliary system.
* {prf:ref}`ex-spin-measurement`: the measurement of the spin of a qubit along an axis.
* {prf:ref}`ex-unambiguous-discrimination`: a measurement that tells two vectors apart and never errs.

Throughout, $H$ is a complex Hilbert space of finite dimension $n\geq1$, whose inner product is linear in the first variable, $D(H)$ is the set of the
density operators on $H$ ({prf:ref}`def-density-operator`), $\theta_{x,y}$ is the operator $z\mapsto\langle z,y\rangle x$, and
$\operatorname{tr}$ is the trace. The set $X$ of outcomes is finite. The rules of {prf:ref}`prop-rank-one-operators` for the operators
$\theta_{x,y}$, and the formulas $\operatorname{tr}\theta_{x,y}=\langle x,y\rangle$ and $\operatorname{tr}(ST)=\operatorname{tr}(TS)$, are used without
further mention.

:::{prf:definition} Measurements
:label: def-quantum-measurement

A *measurement* on $H$ with the outcomes $X$ is a family $(M_x)_{x\in X}$ in $B(H)$ with $\sum_{x\in X}M_x^*M_x=I$. In the state $\rho\in
D(H)$ the *probability* of the outcome $x$ is $p_x=\operatorname{tr}(M_x\rho M_x^*)$. If $p_x>0$, the state *after the outcome* $x$ is
$p_x^{-1}M_x\rho M_x^*$. The state after the measurement, if the outcome is not recorded, is $\sum_{x\in X}M_x\rho M_x^*$.
:::

The operators $M_x\rho M_x^*$ are positive, so $p_x\geq0$, and $\sum_xp_x=\operatorname{tr}(\rho\sum_xM_x^*M_x)=1$. So the state after the outcome $x$
is a density operator, and $\sum_xM_x\rho M_x^*$ is the mean of these states with the weights $p_x$. If $\rho=\theta_{v,v}$ for a unit vector $v$, then
$M_x\rho M_x^*=\theta_{M_xv,M_xv}$. So $p_x=\|M_xv\|^2$, and if $p_x>0$, the state after the outcome $x$ is the pure state of the unit vector
$\|M_xv\|^{-1}M_xv$.

:::{prf:definition} Positive operator-valued measures
:label: def-finite-povm

A *positive operator-valued measure* on $H$ with the outcomes $X$, or *POVM*, is a family $(E_x)_{x\in X}$ of positive operators on $H$ with
$\sum_{x\in X}E_x=I$. In the state $\rho$ the outcome $x$ has the probability $\operatorname{tr}(\rho E_x)$. If all $E_x$ are projections, the
family is called a *projective measurement*.
:::

A projection $P$ satisfies $P^*P=P$. So a projective measurement $(P_x)_{x\in X}$ is also a measurement in the sense of
{prf:ref}`def-quantum-measurement`, with $M_x=P_x$. The state after the outcome $x$ is $p_x^{-1}P_x\rho P_x$.

:::{prf:proposition} Measurements and their POVMs
:label: prop-povm-of-measurement

1. If $(M_x)_{x\in X}$ is a measurement, then $(M_x^*M_x)_{x\in X}$ is a POVM with the same probabilities in every state.
1. If $(E_x)_{x\in X}$ is a POVM, then $(E_x^{1/2})_{x\in X}$ is a measurement, and its POVM is $(E_x)_{x\in X}$. The measurements with the POVM
   $(E_x)_{x\in X}$ are the families $(U_xE_x^{1/2})_{x\in X}$ with unitary operators $U_x$ on $H$.
1. For every $\rho\in D(H)$ let $(p_x(\rho))_{x\in X}$ be a probability distribution on $X$, such that
   $p_x(t\rho+(1-t)\sigma)=tp_x(\rho)+(1-t)p_x(\sigma)$ for $x\in X$, $\rho,\sigma\in D(H)$, and $0\leq t\leq1$. Then there is exactly one POVM
   $(E_x)_{x\in X}$ with $p_x(\rho)=\operatorname{tr}(\rho E_x)$ for all $x$ and $\rho$.
:::

:::{prf:proof}
(1) The operators $M_x^*M_x$ are positive, their sum is $I$, and $\operatorname{tr}(M_x\rho M_x^*)=\operatorname{tr}(\rho M_x^*M_x)$.

(2) The operator $E_x^{1/2}$ is the positive square root of $E_x$, so $(E_x^{1/2})^*E_x^{1/2}=E_x$. This gives the first claim, and
$(U_xE_x^{1/2})^*U_xE_x^{1/2}=E_x$ for unitary $U_x$. Let $(M_x)$ be a measurement with $M_x^*M_x=E_x$ for all $x$. For $h\in H$ we have
$\|M_xh\|^2=\langle E_xh,h\rangle=\|E_x^{1/2}h\|^2$. So $E_x^{1/2}h\mapsto M_xh$ is a well-defined linear isometry of the range of $E_x^{1/2}$ into $H$,
and by {prf:ref}`prop-extension-of-isometries`(1) it is the restriction of a unitary operator $U_x$. Thus $M_x=U_xE_x^{1/2}$.

(3) Fix $x$. For a positive operator $T\neq0$ on $H$ let $g(T)=\operatorname{tr}(T)\,p_x(T/\operatorname{tr}T)$, and let $g(0)=0$. Then $g(cT)=c\,g(T)$
for $c\geq0$. If $S$ and $T$ are positive and not $0$, with the traces $s$ and $t$, then

$$
\frac{S+T}{s+t}=\frac s{s+t}\cdot\frac Ss+\frac t{s+t}\cdot\frac Tt ,
$$

and so $g(S+T)=g(S)+g(T)$. By {prf:ref}`thm-finite-dimensional-spectral-theorem` every self-adjoint operator $A$ is a difference $S-T$ of positive
operators. The number $f(A)=g(S)-g(T)$ depends only on $A$, because $S-T=S'-T'$ implies $S+T'=S'+T$. So $f$ is a real linear function on the self-adjoint
operators, and $f(A+iB)=f(A)+if(B)$, for self-adjoint $A$ and $B$, defines a linear functional $f$ on $B(H)$. It is positive, and
{prf:ref}`thm-density-operators-functionals` gives a positive operator $E_x$ with $f(A)=\operatorname{tr}(E_xA)$ for all $A\in B(H)$. In particular
$p_x(\rho)=\operatorname{tr}(\rho E_x)$ for $\rho\in D(H)$. If $R\in B(H)$ and $\operatorname{tr}(\rho R)=0$ for all $\rho\in D(H)$, then $\langle
Rv,v\rangle=0$ for all unit vectors $v$, and $R=0$. For $R=\sum_xE_x-I$ this shows that $(E_x)$ is a POVM, and for the difference of two operators
$E_x$ that it is unique.
:::

:::{prf:proposition} Projective measurements
:label: prop-projective-measurements

1. If $(P_x)_{x\in X}$ is a projective measurement, then $P_xP_y=0$ for $x\neq y$, and $H$ is the orthogonal direct sum of the ranges of the $P_x$.
1. If $(M_x)_{x\in X}$ is a measurement with $M_x^*M_x=M_x$ for all $x$, then it is projective.
1. Let $(P_x)_{x\in X}$ be a projective measurement and $\rho\in D(H)$. The outcome $x$ has the probability $1$ in the state $\rho$ if and only if
   $P_x\rho P_x=\rho$. If the outcome of the measurement is $x$, then a second measurement with the same family has the outcome $x$ with the probability $1$,
   and it does not change the state.
:::

:::{prf:proof}
(1) For $x\neq y$ the operator $I-P_x-P_y$ is a sum of projections, so it is positive, and so is $P_x(I-P_x-P_y)P_x=-P_xP_yP_x$. But $P_xP_yP_x$ is
positive too, so it is $0$, and $(P_yP_x)^*P_yP_x=0$. Hence $P_yP_x=0$. So the ranges are mutually orthogonal, and their sum is $H$, because
$h=\sum_xP_xh$ for $h\in H$.

(2) The operator $M_x=M_x^*M_x$ is self-adjoint, so $M_x^2=M_x$.

(3) If $\operatorname{tr}(\rho P_x)=1$, then $\operatorname{tr}(\rho(I-P_x))=0$, and $\rho(I-P_x)=0$ by
{prf:ref}`prop-trace-positive-products`(2). So $\rho=\rho P_x$, and taking adjoints gives $\rho=P_x\rho$. Hence $\rho=P_x\rho P_x$. Conversely,
if $\rho=P_x\rho P_x$, then $\rho P_x=\rho$ and $\operatorname{tr}(\rho P_x)=1$. The state $p_x^{-1}P_x\rho P_x$ after the outcome $x$ satisfies this
equation, so the second measurement has the outcome $x$ with the probability $1$, and the state after it is $P_x(p_x^{-1}P_x\rho P_x)P_x=p_x^{-1}P_x\rho
P_x$.
:::

:::{prf:definition} Observables
:label: def-quantum-observable

An *observable* of $H$ is a self-adjoint operator $A\in B(H)$. Let $\sigma(A)$ be the set of its eigenvalues, and for $a\in\sigma(A)$ let $P_a$
be the projection onto the eigenspace of $a$. The projective measurement $(P_a)_{a\in\sigma(A)}$ is the *measurement of* $A$. For $\rho\in D(H)$ let
$p_a=\operatorname{tr}(\rho P_a)$. The *mean* and the *variance* of $A$ in the state $\rho$ are the mean and the variance of the outcome,

$$
m_\rho(A)=\sum_{a\in\sigma(A)}a\,p_a,\qquad V_\rho(A)=\sum_{a\in\sigma(A)}(a-m_\rho(A))^2p_a .
$$
:::

By {prf:ref}`thm-finite-dimensional-spectral-theorem` the space $H$ is the orthogonal direct sum of the eigenspaces of $A$, so the $P_a$ form a
projective measurement, and $A=\sum_{a\in\sigma(A)}aP_a$. The square root of $V_\rho(A)$ is the *standard deviation* of $A$. Conversely, if
$(P_x)_{x\in X}$ is a projective measurement in which no $P_x$ is $0$, and if $(a_x)_{x\in X}$ are distinct real numbers, then $\sum_xa_xP_x$ is an
observable, and its measurement is $(P_x)$ with the outcomes $a_x$ in place of $x$.

:::{prf:proposition} Mean value and variance
:label: prop-mean-and-variance

Let $A$ be an observable of $H$, let $\rho\in D(H)$, and let $m=m_\rho(A)$.

1. We have $m=\operatorname{tr}(\rho A)$ and $V_\rho(A)=\operatorname{tr}(\rho(A-mI)^2)=\operatorname{tr}(\rho A^2)-\operatorname{tr}(\rho A)^2$.
1. We have $V_\rho(A)=0$ if and only if $A\rho=m\rho$, that is, if and only if the range of $\rho$ is contained in one eigenspace of $A$. For
   a unit vector $v$ and $\rho=\theta_{v,v}$ this means that $v$ is an eigenvector of $A$.
:::

:::{prf:proof}
(1) Since $A=\sum_aaP_a$ and $P_aP_b=0$ for $a\neq b$, we have $(A-mI)^2=\sum_a(a-m)^2P_a$. The first two formulas follow. The last one follows
from $\operatorname{tr}(\rho(A^2-2mA+m^2I))=\operatorname{tr}(\rho A^2)-2m^2+m^2$.

(2) Let $S=A-mI$. If $\operatorname{tr}(\rho S^2)=0$, then $S^2\rho=0$ by {prf:ref}`prop-trace-positive-products`(2), after taking adjoints. So
$\|S\rho h\|^2=\langle S^2\rho h,\rho h\rangle=0$ for all $h\in H$, and $S\rho=0$. Conversely $S\rho=0$ gives
$\operatorname{tr}(\rho S^2)=\operatorname{tr}(S^2\rho)=0$. If the range of $\rho$ is contained in the eigenspace of $a$, then $A\rho=a\rho$, and
$a=\operatorname{tr}(\rho A)=m$. The range of $\theta_{v,v}$ is $\mathbb{C}v$.
:::

:::{prf:theorem} Perfectly distinguishable states
:label: thm-distinguishable-states

Let $\rho_1,\dots,\rho_k\in D(H)$. The following are equivalent.

1. There is a POVM $(E_i)_{i\leq k}$ on $H$ with $\operatorname{tr}(\rho_iE_i)=1$ for $i=1,\dots,k$.
1. There is a projective measurement $(P_i)_{i\leq k}$ on $H$ with $\operatorname{tr}(\rho_iP_i)=1$ for $i=1,\dots,k$.
1. We have $\rho_i\rho_j=0$ for $i\neq j$, that is, the ranges of $\rho_1,\dots,\rho_k$ are mutually orthogonal.

In particular $k\leq\dim H$ in this case, and the pure states of unit vectors $v_1,\dots,v_k$ satisfy these conditions if and only if $v_1,\dots,v_k$
are mutually orthogonal.
:::

:::{prf:proof}
(2) implies (1). Suppose (1). For each $i$ the operator $I-E_i=\sum_{l\neq i}E_l$ is positive, and $\operatorname{tr}(\rho_i(I-E_i))=0$. By
{prf:ref}`prop-trace-positive-products`(2) we get $\rho_i(I-E_i)=0$, so $\rho_iE_i=\rho_i$. For $j\neq i$ the numbers
$\operatorname{tr}(\rho_iE_l)$ with $l\neq i$ are at least $0$ and have the sum $0$, so $\operatorname{tr}(\rho_iE_j)=0$ and $\rho_iE_j=0$. Hence
$\rho_i\rho_j=\rho_i(\rho_jE_j)^*=\rho_iE_j\rho_j=0$, which is (3). The range of $\rho_j$ is orthogonal to that of $\rho_i$ if and only if
$\langle\rho_jh,\rho_ih'\rangle=\langle\rho_i\rho_jh,h'\rangle=0$ for all $h,h'\in H$, so the two forms of (3) are equivalent.

Suppose (3). For $i<k$ let $P_i$ be the projection onto the range of $\rho_i$, and let $P_k=I-\sum_{i<k}P_i$. Since the ranges are mutually orthogonal,
$P_k$ is the projection onto the orthogonal complement of the ranges of $\rho_1,\dots,\rho_{k-1}$, which contains the range of $\rho_k$. So
$P_i\rho_i=\rho_i$ for all $i\leq k$, and $\operatorname{tr}(\rho_iP_i)=1$. This gives (2).

The ranges are subspaces of $H$ that are not $0$, so there are at most $\dim H$ of them if they are mutually orthogonal. The range of
$\theta_{v_i,v_i}$ is $\mathbb{C}v_i$.
:::

:::{prf:theorem} Compatible observables
:label: thm-compatible-observables

Let $A$ and $B$ be observables of $H$ with the measurements $(P_a)_{a\in\sigma(A)}$ and $(Q_b)_{b\in\sigma(B)}$. The following are equivalent.

1. We have $AB=BA$.
1. We have $P_aQ_b=Q_bP_a$ for all $a\in\sigma(A)$ and $b\in\sigma(B)$.
1. There is a POVM $(E_{a,b})$ on $H$ with the outcomes $\sigma(A)\times\sigma(B)$ such that $\sum_bE_{a,b}=P_a$ for all $a$ and
   $\sum_aE_{a,b}=Q_b$ for all $b$.
1. In every state the following two probabilities are equal for all $a$ and $b$: that a measurement of $A$ has the outcome $a$ and a measurement of
   $B$ after it the outcome $b$, and that a measurement of $B$ has the outcome $b$ and a measurement of $A$ after it the outcome $a$.
1. A measurement of $A$ whose outcome is not recorded does not change the probabilities of the outcomes of $B$ in any state.

If these conditions hold, then the POVM in (3) is unique, it is projective, and it consists of the operators $P_aQ_b$.
:::

:::{prf:proof}
(1) and (2) are equivalent: we have $A=\sum_aaP_a$ and $B=\sum_bbQ_b$, and $P_a$ is the polynomial $\prod_c(a-c)^{-1}(A-cI)$ in $A$, where $c$ runs
through $\sigma(A)\setminus\{a\}$. The same holds for $Q_b$ and $B$.

(2) implies (3) with $E_{a,b}=P_aQ_b$, which is a projection, as $P_a$ and $Q_b$ commute. Conversely, let $(E_{a,b})$ be as in (3). From $0\leq
E_{a,b}\leq P_a$ we get $\langle E_{a,b}h,h\rangle=0$ for all $h$ in the kernel of $P_a$, so $E_{a,b}h=0$ by
{prf:ref}`prop-trace-positive-products`(1). This means that $E_{a,b}=E_{a,b}P_a=P_aE_{a,b}$. So

$$
P_aQ_b=\sum_{a'}P_aE_{a',b}=\sum_{a'}P_aP_{a'}E_{a',b}=E_{a,b} .
$$

Hence $P_aQ_b$ is self-adjoint, which is (2), and the POVM is the one of the last claim.

(2) and (4) are equivalent: in the state $\rho$ the first probability is $\operatorname{tr}(Q_bP_a\rho P_aQ_b)=\operatorname{tr}(\rho P_aQ_bP_a)$, and the
second is $\operatorname{tr}(\rho Q_bP_aQ_b)$. This also holds if the first outcome has the probability $0$, since then both sides are $0$. An operator $R$
with $\operatorname{tr}(\rho R)=0$ for all states $\rho$ is $0$ ({prf:ref}`thm-density-operators-functionals`). So (4) means that
$P_aQ_bP_a=Q_bP_aQ_b$ for all $a$ and $b$. This follows from (2). Conversely, if $PQP=QPQ$ for projections $P$ and $Q$, then $QPQP=(PQP)P=PQP$ and
$PQPQ=(QPQ)Q=QPQ$, so

$$
(PQ-QP)^*(PQ-QP)=QPQ-QPQP-PQPQ+PQP=0
$$

and $PQ=QP$.

(2) and (5) are equivalent: the state after the measurement of $A$ is $\sum_aP_a\rho P_a$, so (5) means that $\sum_aP_aQ_bP_a=Q_b$ for all $b$. This
follows from (2). Conversely, this equation gives $P_aQ_b=P_aQ_bP_a$, which is self-adjoint, so $P_aQ_b=Q_bP_a$.
:::

For $S,T\in B(H)$ let $[S,T]=ST-TS$. The next theorem bounds the product of the variances of two observables from below.

:::{prf:theorem} Robertson–Schrödinger inequality
:label: thm-uncertainty-inequality

Let $A$ and $B$ be observables of $H$, let $\rho\in D(H)$, and let $\alpha=m_\rho(A)$ and $\beta=m_\rho(B)$. Then

$$
V_\rho(A)\,V_\rho(B)\geq\Bigl(\tfrac12\operatorname{tr}(\rho(AB+BA))-\alpha\beta\Bigr)^2+\tfrac14\bigl|\operatorname{tr}(\rho[A,B])\bigr|^2 .
$$

In particular $V_\rho(A)^{1/2}\,V_\rho(B)^{1/2}\geq\frac12|\operatorname{tr}(\rho[A,B])|$. Equality holds in the first inequality if and only if the
operators $(A-\alpha I)\rho$ and $(B-\beta I)\rho$ are linearly dependent over $\mathbb{C}$.
:::

:::{prf:proof}
By {prf:ref}`cor-spectral-invariants`(2) we have $\operatorname{tr}(T^*T)=\sum_i\|Te_i\|^2$ for an orthonormal basis $(e_i)$ of $H$, so
$(S,T)\mapsto\operatorname{tr}(T^*S)$ is an inner product on $B(H)$. Let $A_0=A-\alpha I$, $B_0=B-\beta I$, $S=A_0\rho^{1/2}$, and $T=B_0\rho^{1/2}$.
By {prf:ref}`prop-mean-and-variance` we have $\operatorname{tr}(S^*S)=\operatorname{tr}(\rho A_0^2)=V_\rho(A)$ and
$\operatorname{tr}(T^*T)=V_\rho(B)$. So the Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`) gives $V_\rho(A)V_\rho(B)\geq|z|^2$ for
$z=\operatorname{tr}(T^*S)=\operatorname{tr}(\rho B_0A_0)$. Since $\bar z=\operatorname{tr}((B_0A_0)^*\rho)=\operatorname{tr}(\rho A_0B_0)$, we have

$$
\begin{aligned}
2\operatorname{Re}z&=\operatorname{tr}(\rho(A_0B_0+B_0A_0))=\operatorname{tr}(\rho(AB+BA))-2\alpha\beta,\\
2i\operatorname{Im}z&=\operatorname{tr}(\rho[B_0,A_0])=-\operatorname{tr}(\rho[A,B]).
\end{aligned}
$$

As $|z|^2=(\operatorname{Re}z)^2+(\operatorname{Im}z)^2$, this is the first inequality, and the second follows. Equality holds if and only if $S$ and $T$ are
linearly dependent. If $R\in B(H)$, then $R\rho^{1/2}=0$ if and only if $R\rho=0$, because $R\rho=0$ gives $R\rho^{1/2}(R\rho^{1/2})^*=R\rho R^*=0$. For
the linear combinations $R$ of $A_0$ and $B_0$ this is the last claim.
:::

If $\rho$ is the maximally mixed state $n^{-1}I$, then the second inequality says only that a product of variances is at least $0$, since the trace of
$[A,B]$ is $0$. For the same reason no operators $A$ and $B$ on $H$ satisfy $[A,B]=cI$ with $c\neq0$.

Let $\mathbb{C}^X$ be the Hilbert space with the orthonormal basis $(e_x)_{x\in X}$, and let $P_x=\theta_{e_x,e_x}$ be the projection onto
$\mathbb{C}e_x$. The operators $I\otimes P_x$ form a projective measurement on the Hilbert space tensor product $H\otimes\mathbb{C}^X$
({prf:ref}`def-hilbert-tensor-product`). Every vector of this space is $\sum_xh_x\otimes e_x$ for a unique family $(h_x)_{x\in X}$ in $H$,
and its norm is $(\sum_x\|h_x\|^2)^{1/2}$.

:::{prf:theorem} Naimark's theorem in finite dimension
:label: thm-naimark-finite-povm

Let $(E_x)_{x\in X}$ be a POVM on $H$. The map $V\colon H\to H\otimes\mathbb{C}^X$ with $Vh=\sum_{x\in X}E_x^{1/2}h\otimes e_x$ is a linear isometry,
and

$$
E_x=V^*(I\otimes P_x)V\qquad(x\in X).
$$

So every POVM is the compression to a subspace of a projective measurement on a larger space.
:::

:::{prf:proof}
For $h\in H$ we have $\|Vh\|^2=\sum_x\|E_x^{1/2}h\|^2=\sum_x\langle E_xh,h\rangle=\|h\|^2$. Moreover $(I\otimes P_x)Vh=E_x^{1/2}h\otimes e_x$, so
$\langle V^*(I\otimes P_x)Vh,h\rangle=\|E_x^{1/2}h\|^2=\langle E_xh,h\rangle$. An operator $R$ on the complex space $H$ with $\langle Rh,h\rangle=0$ for all
$h\in H$ is $0$. If $H$ is identified with the range of $V$, then $E_x$ becomes the compression of $I\otimes P_x$ to this subspace.
:::

:::{prf:theorem} Measurement of an auxiliary system
:label: thm-measurement-with-ancilla

Let $x_0\in X$.

1. Let $(M_x)_{x\in X}$ be a measurement on $H$. There is a unitary operator $U$ on $H\otimes\mathbb{C}^X$ with
   $U(h\otimes e_{x_0})=\sum_{x\in X}M_xh\otimes e_x$ for all $h\in H$.
1. Let $U$ be a unitary operator on $H\otimes\mathbb{C}^X$. There are unique operators $M_x\in B(H)$ with
   $U(h\otimes e_{x_0})=\sum_{x\in X}M_xh\otimes e_x$ for all $h\in H$, and $(M_x)_{x\in X}$ is a measurement on $H$.
1. Let $U$ and $(M_x)_{x\in X}$ satisfy the equation in (1), let $\rho\in D(H)$, and let $p_x=\operatorname{tr}(M_x\rho M_x^*)$. In the state
   $U(\rho\otimes P_{x_0})U^*$ the projective measurement $(I\otimes P_x)_{x\in X}$ has the outcome $x$ with the probability $p_x$, and if $p_x>0$, the
   state after this outcome is $(p_x^{-1}M_x\rho M_x^*)\otimes P_x$.
:::

:::{prf:proof}
(1) For $h\in H$ we have $\|\sum_xM_xh\otimes e_x\|^2=\sum_x\|M_xh\|^2=\sum_x\langle M_x^*M_xh,h\rangle=\|h\|^2=\|h\otimes e_{x_0}\|^2$. So $h\otimes
e_{x_0}\mapsto\sum_xM_xh\otimes e_x$ is a linear isometry on the subspace $H\otimes\mathbb{C}e_{x_0}$, and
{prf:ref}`prop-extension-of-isometries`(1) gives $U$.

(2) The components of $U(h\otimes e_{x_0})$ are unique and depend linearly on $h$. The same computation shows that
$\langle\sum_xM_x^*M_xh,h\rangle=\|h\|^2$ for all $h\in H$, so $\sum_xM_x^*M_x=I$.

(3) Write $\rho=\sum_i\theta_{u_i,u_i}$ ({prf:ref}`cor-spectral-invariants`(3)). Then $\rho\otimes P_{x_0}$ is the sum of the operators
$\theta_{w_i,w_i}$ with $w_i=u_i\otimes e_{x_0}$, and $(I\otimes P_x)Uw_i=M_xu_i\otimes e_x$. So

$$
(I\otimes P_x)U(\rho\otimes P_{x_0})U^*(I\otimes P_x)=\sum_i\theta_{M_xu_i,M_xu_i}\otimes P_x=(M_x\rho M_x^*)\otimes P_x .
$$

The trace of this operator is $\sum_i\|M_xu_i\otimes e_x\|^2=\sum_i\|M_xu_i\|^2=\operatorname{tr}(M_x\rho M_x^*)=p_x$.
:::

The space $\mathbb{C}^X$ describes an auxiliary system, also called an *ancilla*, which is in the pure state $P_{x_0}$ before it interacts with the
system of $H$. So unitary operators and projective measurements of an ancilla are enough to carry out all measurements.

:::{prf:example} Spin along an axis
:label: ex-spin-measurement

Let $H=\mathbb{C}^2$, let $a\in\mathbb{R}^3$ be a unit vector, and let $\sigma(a)$ be the observable of {prf:ref}`def-pauli-matrices`. Its
eigenvalues are $1$ and $-1$ ({prf:ref}`prop-pauli-matrices`(4)), and the projections onto its eigenspaces are $P_{\pm}=\frac12(I\pm\sigma(a))$,
since these are projections with $\sigma(a)P_\pm=\pm P_\pm$ and $P_++P_-=I$. They are the pure states with the Bloch vectors $a$ and $-a$. In the state
$\rho$ with the Bloch vector $r$ the outcomes $1$ and $-1$ have the probabilities

$$
\tfrac12(1+a\cdot r)\qquad\text{and}\qquad\tfrac12(1-a\cdot r)
$$

by {prf:ref}`thm-bloch-ball`(3), and the states after them are $P_+$ and $P_-$. The mean is $a\cdot r$, and the variance is $1-(a\cdot r)^2$, because
$\sigma(a)^2=I$.

Let $b\in\mathbb{R}^3$ be another unit vector. By {prf:ref}`prop-pauli-matrices`(1) we have $\sigma(a)\sigma(b)+\sigma(b)\sigma(a)=2(a\cdot b)I$ and
$[\sigma(a),\sigma(b)]=2i\sigma(a\times b)$. So the inequality of {prf:ref}`thm-uncertainty-inequality` is

$$
(1-(a\cdot r)^2)(1-(b\cdot r)^2)\geq\bigl(a\cdot b-(a\cdot r)(b\cdot r)\bigr)^2+\bigl((a\times b)\cdot r\bigr)^2 .
$$

The square of $(a\times b)\cdot r$ is the determinant of the matrix of the scalar products of $a$, $b$, and $r$. If it is expanded, the difference of the
two sides of the inequality turns out to be $(1-|r|^2)(1-(a\cdot b)^2)$. So for $b\neq\pm a$ equality holds exactly for the pure states.
:::

:::{prf:example} Unambiguous discrimination of two vectors
:label: ex-unambiguous-discrimination

Let $v,w\in\mathbb{C}^2$ be unit vectors with $c=|\langle v,w\rangle|<1$. A system is prepared in the pure state of $v$ or of $w$, each with the
probability $\frac12$. If $c>0$, no measurement finds out with certainty which one it is ({prf:ref}`thm-distinguishable-states`). But there is a
POVM with the outcomes $1$, $2$, and $0$ that never errs: the outcome $1$ has the probability $0$ for $w$, the outcome $2$ has the probability $0$ for
$v$, and the outcome $0$ means that nothing is found out. We show that the largest probability of the outcomes $1$ and $2$ together is $1-c$.

Let $v'$ be a unit vector orthogonal to $v$, and let $w'$ be a unit vector orthogonal to $w$. Since $\langle E_1w,w\rangle=0$ and $\langle E_2v,v\rangle=0$, we have $E_1w=0$ and $E_2v=0$
({prf:ref}`prop-trace-positive-products`(1)). So $E_1=s\,\theta_{w',w'}$ and $E_2=t\,\theta_{v',v'}$ with $s,t\geq0$. From $1=\|v\|^2=|\langle
v,w\rangle|^2+|\langle v,w'\rangle|^2$ we get $|\langle v,w'\rangle|^2=1-c^2$, and in the same way $|\langle w,v'\rangle|^2=1-c^2$ and $|\langle
v',w'\rangle|=c$. The probability of the outcomes $1$ and $2$ is therefore

$$
\tfrac12\langle E_1v,v\rangle+\tfrac12\langle E_2w,w\rangle=q(1-c^2),\qquad q=\tfrac12(s+t).
$$

The operator $E_1+E_2$ has the trace $2q$, and $\operatorname{tr}((E_1+E_2)^2)=s^2+t^2+2stc^2$, so its determinant is $st(1-c^2)$. The operator
$E_0=I-E_1-E_2$ is positive if and only if its trace $2-2q$ and its determinant $1-2q+st(1-c^2)$ are at least $0$. Then $q\leq1$, and
$st\leq q^2$ gives

$$
0\leq1-2q+q^2(1-c^2)=(1-q-qc)(1-q+qc).
$$

The second factor is at least $0$, and it is $0$ only for $q=1$ and $c=0$, when the first factor is $0$ too. So the first factor is at least $0$, that is,
$q\leq(1+c)^{-1}$, and the probability is at most $1-c$. For $s=t=(1+c)^{-1}$ all conditions hold, and the probability is $1-c$. In this case the rank
of $E_0$ is at most $1$. So the measurement $(E_x^{1/2})$ changes both vectors into multiples of one vector if the outcome is $0$, and nothing more can
be found out after it.
:::

% history

Nielsen and Chuang start with general measurements, and remark that many texts treat only
projective ones. According to them the general theory was developed between the 1940s and the
1970s, and much of its history can be found in a book of Kraus (p. 118 of
{cite}`NielsenChuang2010`). Watrous attributes the definition of measurements by families of
positive operators to Davies and Lewis, in a paper of 1970, and says that Holevo explained its
importance in the following years (Section 2.5, pp. 122–123 of {cite}`Watrous2018`).
{prf:ref}`thm-naimark-finite-povm` is a special case of a theorem that Naimark published in 1943
{cite:p}`Neumark1943`, as Watrous explains (Section 2.5, p. 123 of {cite}`Watrous2018`). For its
relation with completely positive maps see {prf:ref}`thm-stinespring`.

In 1930 Schrödinger proved the first inequality of {prf:ref}`thm-uncertainty-inequality` for pure
states. He says that without the first of the two terms on the right it is the inequality of
Robertson (equation (9) of {cite}`Schrodinger1930`), which appeared in 1929
{cite:p}`Robertson1929`.

The measurement of {prf:ref}`ex-unambiguous-discrimination` was first examined by Ivanovic in 1987
{cite:p}`Ivanovic1987`, and the best probability was found by Ivanovic, Dieks {cite:p}`Dieks1988`,
and Peres {cite:p}`Peres1988`. This is the account of Chefles, who also describes experiments
(Section III.A of {cite}`Chefles2000`). Nielsen and Chuang, who treat the vectors $e_1$ and
$\frac1{\sqrt2}(e_1+e_2)$, attribute the measurement to Peres (p. 119 of
{cite}`NielsenChuang2010`).

The proofs of this page are arranged for it, and follow Watrous {cite:p}`Watrous2018` and Nielsen
and Chuang {cite:p}`NielsenChuang2010` for the last two theorems.

% formalisation-note

The file `Mathlib/Algebra/Order/Star/Orthogonal.lean` of Mathlib, by Jireh Loreaux, contains the first claim of {prf:ref}`prop-projective-measurements`(1): if the
sum of finitely many projections is a projection, then they are mutually orthogonal. Measurements, positive operator-valued measures, the theorem of Naimark, and the
inequality of Robertson and Schrödinger were not found in Mathlib or Tau Ceti.
