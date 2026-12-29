(sec-quantum-channels)=
# Quantum channels

A *quantum channel* is a completely positive linear map between the algebras of operators on two finite-dimensional complex Hilbert spaces that
preserves the trace. Channels describe the changes of the state of a system that are possible, also if it interacts with other systems: they map density
operators to density operators, even if they act only on a part of a larger system. For example, the partial trace is a channel, and so is
$\rho\mapsto U\rho U^*$ for a unitary operator $U$, and $\rho\mapsto\sum_xM_x\rho M_x^*$ for a measurement $(M_x)$ whose outcome is not recorded. Every channel
of a system to itself has this last form. The general theory of completely positive maps, with Stinespring's dilation theorem and Choi's theorem, is on
[](#sec-completely-positive) and [](#sec-dilations-completely-positive); this page is about what the condition on the trace adds to them, and about the channels of a qubit.

This page contains the following statements.

* {prf:ref}`def-quantum-channel` and {prf:ref}`prop-channels-and-states`: channels and their duals, and their characterisation by states.
* {prf:ref}`thm-choi-channels`: the Choi operator of a channel.
* {prf:ref}`thm-kraus-channels` and {prf:ref}`thm-kraus-freedom`: the representation of a channel by Kraus operators, and its uniqueness.
* {prf:ref}`ex-first-channels`: isometries, partial traces, measurements, and other channels.
* {prf:ref}`thm-channel-dilation` and {prf:ref}`cor-channel-environment`: channels as isometries into a larger system, and as interactions
  with an environment.
* {prf:ref}`prop-qubit-channels`: the channels of a qubit as affine maps of the Bloch ball.
* {prf:ref}`ex-flip-channels`, {prf:ref}`ex-depolarising-channel`, and {prf:ref}`ex-amplitude-damping`: flips, depolarising channels, and damping.
* {prf:ref}`thm-reversible-channels`: the channels that can be undone.
* {prf:ref}`prop-no-cloning`: there is no channel that copies states.
* {prf:ref}`prop-fixed-state`: every channel of a system to itself has a fixed state.

Throughout, $H$, $K$, $L$, and $E$ are complex Hilbert spaces of finite dimension at least $1$, whose inner products are linear in the first variable.
The operator $\theta_{x,y}$ is $z\mapsto\langle z,y\rangle x$, the set of the density operators on $H$ is $D(H)$
({prf:ref}`def-density-operator`), $\operatorname{tr}$ is the trace, and $\operatorname{tr}_K$ is the partial trace over $K$
({prf:ref}`def-partial-trace`). The rules of {prf:ref}`prop-rank-one-operators` for the operators $\theta_{x,y}$ are used without further
mention. If $\Phi\colon B(H)\to B(K)$ is linear, then $\mathrm{id}_L\otimes\Phi\colon B(L\otimes H)\to B(L\otimes K)$ is the linear map with $R\otimes
X\mapsto R\otimes\Phi(X)$ for $R\in B(L)$ and $X\in B(H)$. After the choice of an orthonormal basis of $L$, with $k$ elements, the algebra $B(L\otimes H)$
becomes $M_k(B(H))$, and $\mathrm{id}_L\otimes\Phi$ is the map $[X_{ab}]\mapsto[\Phi(X_{ab})]$. So $\Phi$ is completely positive
({prf:ref}`def-completely-positive`) if and only if $\mathrm{id}_L\otimes\Phi$ is positive for all $L$.

:::{prf:definition} Quantum channels
:label: def-quantum-channel

A linear map $\Phi\colon B(H)\to B(K)$ is *trace preserving* if $\operatorname{tr}\Phi(X)=\operatorname{tr}X$ for all $X\in B(H)$. A *quantum
channel*, or *channel*, from $H$ to $K$ is a completely positive and trace-preserving linear map $\Phi\colon B(H)\to B(K)$. The *dual* of a
linear map $\Phi\colon B(H)\to B(K)$ is the linear map $\Phi^*\colon B(K)\to B(H)$ with

$$
\operatorname{tr}(\Phi(X)Y)=\operatorname{tr}(X\,\Phi^*(Y))\qquad(X\in B(H),\ Y\in B(K)).
$$
:::

For fixed $Y$ the left-hand side is a linear functional of $X$, so there is exactly one operator $\Phi^*(Y)$ with this property
({prf:ref}`thm-density-operators-functionals`(1)), and it depends linearly on $Y$. If $\Phi$ describes the change of the states of a system, then
$\Phi^*$ describes the change of the observables that leads to the same mean values.

:::{prf:proposition} Channels and states
:label: prop-channels-and-states

Let $\Phi\colon B(H)\to B(K)$ be a linear map.

1. The map $\Phi$ is a channel if and only if $\mathrm{id}_L\otimes\Phi$ maps $D(L\otimes H)$ into $D(L\otimes K)$ for every $L$.
1. The map $\Phi$ is trace preserving if and only if $\Phi^*(I)=I$, and it is completely positive if and only if $\Phi^*$ is. So the
   duals of the channels from $H$ to $K$ are the completely positive maps $B(K)\to B(H)$ that map $I$ to $I$.
1. If $\Phi$ is a channel and $\Psi$ is a channel from $K$ to $L$, then $\Psi\Phi$ is a channel from $H$ to $L$. If $\Phi$ and $\Phi'$
   are channels from $H$ to $K$ and $0\leq t\leq1$, then $t\Phi+(1-t)\Phi'$ is a channel. If $\Phi$ is a channel from $H$ to $K$ and
   $\Phi'$ is a channel from $H'$ to $K'$, then $\Phi\otimes\Phi'\colon X\otimes X'\mapsto\Phi(X)\otimes\Phi'(X')$ is a channel from $H\otimes H'$ to $K\otimes K'$.
:::

:::{prf:proof}
(1) If $\Phi$ is a channel, then $\mathrm{id}_L\otimes\Phi$ is positive. It preserves the trace, because
$\operatorname{tr}(R\otimes\Phi(X))=\operatorname{tr}(R)\operatorname{tr}(X)=\operatorname{tr}(R\otimes X)$. So it maps density operators to density operators.
Conversely, suppose that all maps $\mathrm{id}_L\otimes\Phi$ do this. Every positive operator is a multiple of a density operator by a number that is at
least $0$, so all these maps are positive, and $\Phi$ is completely positive. For $L=\mathbb{C}$ we get $\operatorname{tr}\Phi(\rho)=1=\operatorname{tr}\rho$ for
$\rho\in D(H)$, and $D(H)$ spans $B(H)$. So $\Phi$ is trace preserving.

(2) We have $\operatorname{tr}\Phi(X)=\operatorname{tr}(X\Phi^*(I))$ for all $X$, and this is $\operatorname{tr}X$ for all $X$ if and only if $\Phi^*(I)=I$. An operator
$Z$ is positive if and only if $\operatorname{tr}(ZW)\geq0$ for all $W\geq0$ ({prf:ref}`thm-density-operators-functionals`(2)). So a linear map $F$ between
algebras of operators is positive if and only if $\operatorname{tr}(F(Z)W)\geq0$ for all $Z,W\geq0$, that is, if and only if its dual is positive. The dual of
$\mathrm{id}_L\otimes\Phi$ is $\mathrm{id}_L\otimes\Phi^*$, as one sees on operators $R\otimes X$ and $R'\otimes Y$. This gives the second claim.

(3) The first two claims follow from the definition, since $\mathrm{id}_L\otimes(\Psi\Phi)=(\mathrm{id}_L\otimes\Psi)(\mathrm{id}_L\otimes\Phi)$. The map $\Phi\otimes\Phi'$
is the composition of $\mathrm{id}_H\otimes\Phi'$ and of $\Phi\otimes\mathrm{id}_{K'}$. The first of these is a channel, because
$\mathrm{id}_L\otimes(\mathrm{id}_H\otimes\Phi')=\mathrm{id}_{L\otimes H}\otimes\Phi'$, and the second one is of the same kind after an exchange of the two factors.
:::

:::{prf:theorem} Choi's criterion for channels
:label: thm-choi-channels

Let $(e_i)_{i\leq n}$ be an orthonormal basis of $H$. For a linear map $\Phi\colon B(H)\to B(K)$ let

$$
C_\Phi=\sum_{i,k=1}^n\theta_{e_i,e_k}\otimes\Phi(\theta_{e_i,e_k})\in B(H\otimes K)
$$

be its *Choi operator*.

1. The map $\Phi\mapsto C_\Phi$ is a linear bijection of the space of the linear maps $B(H)\to B(K)$ onto $B(H\otimes K)$.
1. The map $\Phi$ is completely positive if and only if $C_\Phi\geq0$.
1. The map $\Phi$ is trace preserving if and only if $\operatorname{tr}_K(C_\Phi)=I$. So $\Phi$ is a channel if and only if $C_\Phi\geq0$ and
   $\operatorname{tr}_K(C_\Phi)=I$.
:::

:::{prf:proof}
(1) The operators $\theta_{e_i,e_k}$ form a basis of $B(H)$, and every operator on $H\otimes K$ is $\sum_{i,k}\theta_{e_i,e_k}\otimes Y_{ik}$ for unique
$Y_{ik}\in B(K)$. So $\Phi$ is determined by $C_\Phi$, and the $Y_{ik}$ can be prescribed.

(2) After the choice of an orthonormal basis of $K$, with $m$ elements, $\Phi$ is a map from $M_n(\mathbb{C})$ to $M_m(\mathbb{C})$, and $C_\Phi$ is the
matrix with the blocks $\Phi(\theta_{e_i,e_k})$. So this is the equivalence of (1) and (3) in {prf:ref}`thm-choi-matrix`.

(3) By {prf:ref}`thm-partial-trace-characterisation`(2) we have
$\operatorname{tr}_K(C_\Phi)=\sum_{i,k}\operatorname{tr}(\Phi(\theta_{e_i,e_k}))\,\theta_{e_i,e_k}$. This is $I=\sum_i\theta_{e_i,e_i}$ if and only if
$\operatorname{tr}\Phi(\theta_{e_i,e_k})=\operatorname{tr}\theta_{e_i,e_k}$ for all $i$ and $k$.
:::

For the unit vector $u=n^{-1/2}\sum_ie_i\otimes e_i$ of $H\otimes H$ we have $n^{-1}C_\Phi=(\mathrm{id}_H\otimes\Phi)(\theta_{u,u})$. So a channel is
determined by the state that it produces from the state of $u$ if it acts on the second part, and the states that occur in this way are those with the
reduced state $n^{-1}I$ on the first part.

The transposition $X\mapsto X^{\mathsf t}$ of $M_n(\mathbb{C})$ is positive and trace preserving, but it is not a channel for $n\geq2$ ({prf:ref}`ex-transpose`). Its
Choi operator $\sum_{i,k}\theta_{e_i,e_k}\otimes\theta_{e_k,e_i}$ exchanges the factors of $x\otimes y$, so it has the eigenvalue $-1$ at $e_1\otimes
e_2-e_2\otimes e_1$.

:::{prf:theorem} Kraus representation of a channel
:label: thm-kraus-channels

1. A linear map $\Phi\colon B(H)\to B(K)$ is a channel if and only if there are linear maps $V_1,\dots,V_r\colon H\to K$ with

   $$
   \Phi(X)=\sum_{k=1}^rV_kXV_k^*\quad(X\in B(H))\qquad\text{and}\qquad\sum_{k=1}^rV_k^*V_k=I .
   $$

   They are called *Kraus operators* of $\Phi$.
1. The least possible number $r$ of Kraus operators of a channel $\Phi$ is the rank of $C_\Phi$. So it is at most $\dim H\dim K$.
1. If $V_1,\dots,V_r$ are Kraus operators of $\Phi$, then $\Phi^*(Y)=\sum_{k=1}^rV_k^*YV_k$ for $Y\in B(K)$.
:::

:::{prf:proof}
For a linear map $V\colon H\to K$ let $w_V=\sum_ie_i\otimes Ve_i\in H\otimes K$. Every vector of $H\otimes K$ is $\sum_ie_i\otimes k_i$ for unique
$k_i\in K$, so $V\mapsto w_V$ is a linear bijection. For $\Psi(X)=VXV^*$ we have

$$
C_\Psi=\sum_{i,k}\theta_{e_i,e_k}\otimes\theta_{Ve_i,Ve_k}=\sum_{i,k}\theta_{e_i\otimes Ve_i,\,e_k\otimes Ve_k}=\theta_{w_V,w_V} .
$$

(1) If $\Phi(X)=\sum_kV_kXV_k^*$, then $\mathrm{id}_L\otimes\Phi$ is the map $Z\mapsto\sum_k(I\otimes V_k)Z(I\otimes V_k)^*$, which is positive. So $\Phi$ is
completely positive. Since $\operatorname{tr}\Phi(X)=\operatorname{tr}(X\sum_kV_k^*V_k)$, it is trace preserving if and only if $\sum_kV_k^*V_k=I$. Conversely, let
$\Phi$ be a channel, and let $r$ be the rank of $C_\Phi$. By {prf:ref}`thm-finite-dimensional-spectral-theorem` the positive operator $C_\Phi$ is
$\sum_{k=1}^r\theta_{w_k,w_k}$ for multiples $w_k$ of eigenvectors. Let $V_k$ be the map with $w_{V_k}=w_k$. The maps $\Phi$ and
$X\mapsto\sum_kV_kXV_k^*$ have the same Choi operator, so they are equal, and $\sum_kV_k^*V_k=I$ as we have seen.

(2) We have found $r$ Kraus operators, where $r$ is the rank of $C_\Phi$. If there are $s$ Kraus operators, then $C_\Phi$ is a sum of $s$ operators of
rank at most $1$, so $s\geq r$.

(3) This follows from $\operatorname{tr}(V_kXV_k^*Y)=\operatorname{tr}(XV_k^*YV_k)$.
:::

:::{prf:example} First examples of channels
:label: ex-first-channels

The following maps are channels, by {prf:ref}`thm-kraus-channels`(1) and {prf:ref}`prop-channels-and-states`(3).

1. If $V\colon H\to K$ is an isometry, then $X\mapsto VXV^*$ is a channel from $H$ to $K$ with one Kraus operator.
1. The partial trace $\operatorname{tr}_K$ is a channel from $H\otimes K$ to $H$. Its Kraus operators are the maps $J_j^*$ for an orthonormal basis
   $(f_j)$ of $K$, where $J_jh=h\otimes f_j$. We have $\sum_jJ_jJ_j^*=I$.
1. For $\tau\in D(K)$ the maps $X\mapsto X\otimes\tau$ from $B(H)$ to $B(H\otimes K)$ and $X\mapsto\operatorname{tr}(X)\tau$ from $B(H)$ to $B(K)$ are
   channels. For the first write $\tau=\sum_j\theta_{y_j,y_j}$ and take the maps $h\mapsto h\otimes y_j$, and the second is the first followed by
   $\operatorname{tr}_H$.
1. If $(M_x)_{x\in X}$ is a measurement on $H$, then the map $\rho\mapsto\sum_xM_x\rho M_x^*$, which gives the state after a measurement whose outcome is not
   recorded, is a channel, and by {prf:ref}`thm-kraus-channels` every channel from $H$ to $H$ has this form.
1. If $(E_x)_{x\in X}$ is a POVM on $H$ and $(e_x)_{x\in X}$ is the standard basis of $\mathbb{C}^X$, then
   $\rho\mapsto\sum_x\operatorname{tr}(\rho E_x)\theta_{e_x,e_x}$ is a channel from $H$ to $\mathbb{C}^X$. Its Kraus operators are the maps
   $\theta_{e_x,\,E_x^{1/2}h}$, where $h$ runs through an orthonormal basis of $H$ and $x$ through $X$.
:::

:::{prf:theorem} Freedom in the Kraus operators
:label: thm-kraus-freedom

Let $V_1,\dots,V_r$ and $W_1,\dots,W_r$ be linear maps $H\to K$. Then $\sum_kV_kXV_k^*=\sum_lW_lXW_l^*$ for all $X\in B(H)$ if and only if there is a unitary
$r\times r$ matrix $(u_{lk})$ with $W_l=\sum_ku_{lk}V_k$ for $l=1,\dots,r$.
:::

:::{prf:proof}
Let $w_V$ be the vector of $V$ in the proof of {prf:ref}`thm-kraus-channels`. The two maps are equal if and only if their Choi operators
$\sum_k\theta_{w_{V_k},w_{V_k}}$ and $\sum_l\theta_{w_{W_l},w_{W_l}}$ are equal ({prf:ref}`thm-choi-channels`(1)). By
{prf:ref}`thm-ensembles-density-operator`(1) this holds if and only if there is a unitary matrix $(u_{lk})$ with $w_{W_l}=\sum_ku_{lk}w_{V_k}$ for all $l$. Since
$V\mapsto w_V$ is a linear bijection, this means that $W_l=\sum_ku_{lk}V_k$.
:::

Two families of different lengths are compared after maps $0$ have been added to the shorter one.

{prf:ref}`prop-kraus-maps` has the corresponding rules for matrices $V_k$: the formula for the dual map, the condition for the preservation of the trace,
and that a change of the $V_k$ by a unitary matrix, or by a matrix with orthonormal columns, does not change the map.

:::{prf:theorem} Isometric dilation of a channel
:label: thm-channel-dilation

1. A linear map $\Phi\colon B(H)\to B(K)$ is a channel if and only if there are a space $E$ and an isometry $V\colon H\to K\otimes E$ with
   $\Phi(X)=\operatorname{tr}_E(VXV^*)$ for all $X\in B(H)$. The least possible dimension of $E$ is the rank of $C_\Phi$.
1. Let $V\colon H\to K\otimes E$ and $V'\colon H\to K\otimes E'$ be isometries with $\dim E\leq\dim E'<\infty$. Then
   $\operatorname{tr}_E(VXV^*)=\operatorname{tr}_{E'}(V'XV'^*)$ for all $X\in B(H)$ if and only if there is an isometry $W\colon E\to E'$ with $V'=(I\otimes W)V$.
:::

:::{prf:proof}
Let $f_1,\dots,f_r$ be an orthonormal basis of $E$. Every linear map $V\colon H\to K\otimes E$ is $Vh=\sum_kV_kh\otimes f_k$ for unique linear maps $V_k\colon
H\to K$. With $J_kx=x\otimes f_k$ for $x\in K$ we have $V_k=J_k^*V$, so

$$
\operatorname{tr}_E(VXV^*)=\sum_kJ_k^*VXV^*J_k=\sum_kV_kXV_k^*\qquad\text{and}\qquad V^*V=\sum_kV_k^*V_k .
$$

So (1) is {prf:ref}`thm-kraus-channels`(1) and (2).

(2) Let $g_1,\dots,g_s$ be an orthonormal basis of $E'$, let $V'h=\sum_{l\leq s}V'_lh\otimes g_l$, and put $V_k=0$ for $r<k\leq s$. If the two channels are equal,
then {prf:ref}`thm-kraus-freedom` gives a unitary $s\times s$ matrix $(u_{lk})$ with $V'_l=\sum_ku_{lk}V_k$. The linear map $W\colon E\to E'$ with
$Wf_k=\sum_lu_{lk}g_l$ for $k\leq r$ is an isometry, because the columns of the matrix are orthonormal, and
$(I\otimes W)Vh=\sum_{k\leq r}V_kh\otimes Wf_k=\sum_lV'_lh\otimes g_l=V'h$. Conversely, if $V'=(I\otimes W)V$ with an isometry $W$, then we complete the vectors
$Wf_1,\dots,Wf_r$ to an orthonormal basis of $E'$. The maps that belong to $V'$ and this basis are $V_1,\dots,V_r,0,\dots,0$, so the two channels are equal.
:::

:::{prf:corollary} Interaction with an environment
:label: cor-channel-environment

A linear map $\Phi\colon B(H)\to B(H)$ is a channel if and only if there are a space $E$, a unitary operator $U$ on $H\otimes E$, and a state $\tau\in D(E)$ with

$$
\Phi(X)=\operatorname{tr}_E(U(X\otimes\tau)U^*)\qquad(X\in B(H)).
$$

For every channel one can take $\dim E\leq(\dim H)^2$ and a pure state $\tau$.
:::

:::{prf:proof}
A map of this form is a composition of channels of {prf:ref}`ex-first-channels`. Conversely, let $\Phi$ be a channel, and let $V\colon H\to H\otimes E$ be
an isometry as in {prf:ref}`thm-channel-dilation`(1), with $\dim E\leq(\dim H)^2$. Let $f\in E$ be a unit vector. By
{prf:ref}`prop-extension-of-isometries`(1) the isometry $h\otimes f\mapsto Vh$ on the subspace $H\otimes\mathbb{C}f$ of $H\otimes E$ extends to a
unitary operator $U$ on $H\otimes E$. With $Jh=h\otimes f$ we have $UJ=V$ and $X\otimes\theta_{f,f}=JXJ^*$, so $U(X\otimes\theta_{f,f})U^*=VXV^*$.
:::

Here $E$ is the space of an *environment*, which is in the state $\tau$ before it interacts with the system and is ignored afterwards. The next
statements are about a qubit. By {prf:ref}`thm-bloch-ball` its states are the operators $\rho_r=\frac12(I+\sigma(r))$, where $r$ is a point of the
closed unit ball of $\mathbb{R}^3$, the Bloch vector of $\rho_r$.

:::{prf:proposition} Channels of a qubit
:label: prop-qubit-channels

Let $\Phi\colon M_2(\mathbb{C})\to M_2(\mathbb{C})$ be a positive trace-preserving linear map, for instance a channel. There are a unique real $3\times3$
matrix $M$ and a unique $c\in\mathbb{R}^3$ such that $\Phi$ maps the state with the Bloch vector $r$ to the state with the Bloch vector
$Mr+c$, for all $r$ with $|r|\leq1$. They are given by

$$
M_{jk}=\tfrac12\operatorname{tr}(\sigma_j\Phi(\sigma_k)),\qquad c_j=\tfrac12\operatorname{tr}(\sigma_j\Phi(I)).
$$

We have $c=0$ if and only if $\Phi(I)=I$. If $\Phi(X)=UXU^*$ with a unitary matrix $U$, then $c=0$ and $M$ is the rotation $R_U$ of
{prf:ref}`thm-rotations-bloch-ball`.
:::

:::{prf:proof}
The map $\Phi$ maps $D(\mathbb{C}^2)$ into itself. The Bloch vector of a state $\rho$ has the coordinates $\operatorname{tr}(\sigma_j\rho)$
({prf:ref}`thm-bloch-ball`(1)), so the one of $\Phi(\rho_r)$ has the coordinates

$$
\tfrac12\operatorname{tr}(\sigma_j\Phi(I))+\tfrac12\sum_kr_k\operatorname{tr}(\sigma_j\Phi(\sigma_k))=c_j+(Mr)_j .
$$

These are real for all $r$ in the ball, so $c$ and $M$ are real. An affine map of $\mathbb{R}^3$ is determined by its values on the ball. If $c=0$, then $\Phi$ fixes the state
$\frac12I$ with the Bloch vector $0$, and conversely. The last claim is {prf:ref}`thm-rotations-bloch-ball`(1).
:::

:::{prf:example} Bit flip, phase flip, and bit-phase flip
:label: ex-flip-channels

Let $j\in\{1,2,3\}$ and $0\leq p\leq1$. The channel $\Phi(X)=pX+(1-p)\sigma_jX\sigma_j$ of $\mathbb{C}^2$ with the Kraus operators $\sqrt p\,I$ and
$\sqrt{1-p}\,\sigma_j$ is called the *bit flip* for $j=1$, the *bit-phase flip* for $j=2$, and the *phase flip* for $j=3$. The matrix
$\sigma_1$ exchanges the vectors $e_1$ and $e_2$ of the standard basis, and $\sigma_3$ changes the sign of $e_2$. By the rules for the
Pauli matrices $\sigma_j\sigma_k\sigma_j$ is $\sigma_k$ for $k=j$ and $-\sigma_k$ for $k\neq j$. So the channel fixes the $j$th coordinate of the Bloch vector and
multiplies the other two by $2p-1$. For $p<1$ its fixed states are those on the $j$th axis. For $p=\frac12$ it is the orthogonal projection of the ball onto this axis, and
$\Phi(X)=P_+XP_++P_-XP_-$ with $P_\pm=\frac12(I\pm\sigma_j)$: the state after a measurement of $\sigma_j$ whose outcome is not recorded.
:::

:::{prf:example} Depolarising channels
:label: ex-depolarising-channel

Let $n=\dim H\geq2$. For $p\in\mathbb{R}$ let

$$
\Delta_p(X)=(1-p)X+p\operatorname{tr}(X)\,n^{-1}I\qquad(X\in B(H)).
$$

This linear map preserves the trace. For $0\leq p\leq1$ it replaces the state with the probability $p$ by the maximally mixed state. For the unit vector
$u=n^{-1/2}\sum_ie_i\otimes e_i$, where $(e_i)$ is an orthonormal basis of $H$, we have

$$
C_{\Delta_p}=(1-p)\,n\,\theta_{u,u}+\frac pnI .
$$

The eigenvalues are $n(1-p)+p/n$ and $p/n$. So $\Delta_p$ is a channel if and only if $0\leq p\leq n^2/(n^2-1)$. It is positive if and only if it maps pure states to
positive operators. The eigenvalues of $\Delta_p(\theta_{v,v})$ are $1-p+p/n$ and $p/n$, so this means that $0\leq p\leq n/(n-1)$. For
$n^2/(n^2-1)<p\leq n/(n-1)$ the map $\Delta_p$ is positive but not completely positive.

For a qubit, $\Delta_p$ is a channel exactly for $0\leq p\leq\frac43$. It multiplies the Bloch vector by $1-p$. From $X+\sum_{j=1}^3\sigma_jX\sigma_j=2\operatorname{tr}(X)I$, which
is easily checked for $X=I$ and $X=\sigma_k$, we get

$$
\Delta_p(X)=\Bigl(1-\frac{3p}4\Bigr)X+\frac p4\sum_{j=1}^3\sigma_jX\sigma_j .
$$

This gives Kraus operators for $0\leq p\leq\frac43$. For $p=\frac43$ the channel multiplies the Bloch vector by $-\frac13$. The map $r\mapsto-r$ belongs to $p=2$. It is
positive, but it is not a channel: no channel maps every pure state of a qubit to the orthogonal pure state.
:::

:::{prf:example} Amplitude damping and phase damping
:label: ex-amplitude-damping

Let $0\leq\gamma\leq1$. The *amplitude damping* channel $\Phi_\gamma$ of $\mathbb{C}^2$ has the Kraus operators

$$
V_1=\begin{pmatrix}1&0\\0&\sqrt{1-\gamma}\end{pmatrix},\qquad V_2=\begin{pmatrix}0&\sqrt\gamma\\0&0\end{pmatrix},
$$

so that

$$
\Phi_\gamma\begin{pmatrix}a&b\\\bar b&c\end{pmatrix}=\begin{pmatrix}a+\gamma c&\sqrt{1-\gamma}\,b\\\sqrt{1-\gamma}\,\bar b&(1-\gamma)c\end{pmatrix}.
$$

It describes a system that falls from the state of $e_2$ to that of $e_1$ with the probability $\gamma$. On Bloch vectors it is the map

$$
(r_1,r_2,r_3)\mapsto\bigl(\sqrt{1-\gamma}\,r_1,\,\sqrt{1-\gamma}\,r_2,\,\gamma+(1-\gamma)r_3\bigr).
$$

So $\Phi_\gamma(I)\neq I$ for $\gamma>0$, and then the only fixed state is the pure state $\theta_{e_1,e_1}$ with the Bloch vector $(0,0,1)$. We have
$\Phi_\gamma\Phi_\delta=\Phi_\varepsilon$ with $1-\varepsilon=(1-\gamma)(1-\delta)$, so for $\gamma>0$ the states $\Phi_\gamma^k(\rho)$ converge to
$\theta_{e_1,e_1}$ as $k\to\infty$, for every state $\rho$.

The *phase damping* channel with the parameter $\lambda\in[0,1]$ has the Kraus operators

$$
W_1=\begin{pmatrix}1&0\\0&\sqrt{1-\lambda}\end{pmatrix},\qquad W_2=\begin{pmatrix}0&0\\0&\sqrt\lambda\end{pmatrix}.
$$

It multiplies the entries of a matrix outside the diagonal by $\sqrt{1-\lambda}$, and so it maps $(r_1,r_2,r_3)$ to $(\sqrt{1-\lambda}\,r_1,\sqrt{1-\lambda}\,r_2,r_3)$. This is the
phase flip of {prf:ref}`ex-flip-channels` with $2p-1=\sqrt{1-\lambda}$. So by {prf:ref}`thm-kraus-freedom` the operators $W_1$ and $W_2$ are linear combinations
of $\sqrt p\,I$ and $\sqrt{1-p}\,\sigma_3$ with a unitary matrix of coefficients. For $\lambda>0$ the fixed states are the diagonal density matrices.
:::

:::{prf:theorem} Reversible channels
:label: thm-reversible-channels

Let $\Phi$ be a channel from $H$ to $K$ with the Kraus operators $V_1,\dots,V_r$. The following are equivalent.

1. There is a channel $\Psi$ from $K$ to $H$ with $\Psi(\Phi(X))=X$ for all $X\in B(H)$.
1. For all $k$ and $l$ the operator $V_l^*V_k$ is a multiple of $I$.
1. There are a space $L$, a state $\tau\in D(L)$, and an isometry $W\colon H\otimes L\to K$ with $\Phi(X)=W(X\otimes\tau)W^*$ for all $X\in B(H)$.

In particular, a channel $\Phi$ from $H$ to $H$ has a channel as a left inverse if and only if $\Phi(X)=UXU^*$ for a unitary operator $U$ on $H$.
:::

:::{prf:proof}
(1) implies (2): let $W_1,\dots,W_s$ be Kraus operators of $\Psi$. The identity map of $B(H)$ has the Kraus operators $W_jV_k$, and it also has the
single Kraus operator $I$. By {prf:ref}`thm-kraus-freedom` there are numbers $c_{jk}$ with $W_jV_k=c_{jk}I$. So
$V_l^*V_k=\sum_jV_l^*W_j^*W_jV_k=\bigl(\sum_j\overline{c_{jl}}c_{jk}\bigr)I$.

(2) implies (3): let $V_l^*V_k=g_{lk}I$. The matrix $(g_{lk})$ is self-adjoint. So there is a unitary matrix $(u_{jk})$ such that the Kraus operators
$V_j'=\sum_ku_{jk}V_k$ satisfy $V_i'^*V_j'=\sum_{k,l}\overline{u_{il}}u_{jk}g_{lk}I=0$ for $i\neq j$; its rows are the vectors of an orthonormal basis of eigenvectors of $(g_{lk})$. By {prf:ref}`thm-kraus-freedom` these are also Kraus operators of $\Phi$. Let $V_j'^*V_j'=t_jI$. Then $t_j\geq0$ and $\sum_jt_j=1$, and we leave out the
$V_j'$ with $t_j=0$, which are $0$. Let $L$ be a Hilbert space with an orthonormal basis $(f_j)$ indexed by the remaining $j$, let $\tau=\sum_jt_j\theta_{f_j,f_j}$, and let
$W\colon H\otimes L\to K$ be the linear map with $W(h\otimes f_j)=t_j^{-1/2}V_j'h$. The operators $t_j^{-1/2}V_j'$ are isometries with mutually orthogonal ranges, so $W$ is an
isometry. Moreover $W(X\otimes\theta_{f_j,f_j})W^*=t_j^{-1}V_j'XV_j'^*$, and hence $W(X\otimes\tau)W^*=\sum_jV_j'XV_j'^*=\Phi(X)$.

(3) implies (1): choose $\omega\in D(H)$, and let $\Psi(Y)=\operatorname{tr}_L(W^*YW)+\operatorname{tr}((I-WW^*)Y)\,\omega$ for $Y\in B(K)$. Both terms are completely positive
maps of $Y$, the second one because it is $Y\mapsto\operatorname{tr}(QYQ)\,\omega$ with the projection $Q=I-WW^*$. The trace of $\Psi(Y)$ is $\operatorname{tr}(WW^*Y)+\operatorname{tr}((I-WW^*)Y)=\operatorname{tr}Y$. So $\Psi$ is a channel, and
$\Psi(\Phi(X))=\operatorname{tr}_L(X\otimes\tau)+0=X$.

Let $H=K$. If (3) holds, then the isometry $W$ shows that $\dim L=1$. So $\tau=\theta_{f,f}$ for a unit vector $f\in L$, the map $Uh=W(h\otimes f)$ is a
unitary operator on $H$, and $\Phi(X)=UXU^*$. Conversely, the channel $Y\mapsto U^*YU$ undoes this channel.
:::

So a channel that can be undone attaches a system in a fixed state and then applies an isometry, and it can be undone by the inverse of the
isometry and the partial trace.

:::{prf:proposition} No cloning
:label: prop-no-cloning

Let $v,w\in H$ be unit vectors, and suppose that there is a channel $\Phi$ from $H$ to $H\otimes H$ with
$\Phi(\theta_{v,v})=\theta_{v,v}\otimes\theta_{v,v}$ and $\Phi(\theta_{w,w})=\theta_{w,w}\otimes\theta_{w,w}$. Then $\theta_{v,v}=\theta_{w,w}$ or $\langle v,w\rangle=0$. So for
$\dim H\geq2$ there is no channel that maps every pure state $\rho$ of $H$ to $\rho\otimes\rho$.
:::

:::{prf:proof}
Let $V\colon H\to H\otimes H\otimes E$ be an isometry with $\Phi(X)=\operatorname{tr}_E(VXV^*)$. The unit vector $Vv$ has the reduced state $\theta_{v\otimes
v,\,v\otimes v}$ on $H\otimes H$, which is pure. By {prf:ref}`prop-pure-reduced-state`(2) it is a product $x\otimes a$ with unit vectors $x$ and $a$, and
$\theta_{x,x}=\theta_{v\otimes v,\,v\otimes v}$. So $x$ is a multiple of $v\otimes v$ by {prf:ref}`prop-same-pure-state`(1), and we may take $Vv=v\otimes v\otimes a$. In the same way $Vw=w\otimes w\otimes b$ with a unit
vector $b$. Hence $\langle v,w\rangle=\langle Vv,Vw\rangle=\langle v,w\rangle^2\langle a,b\rangle$. So $c=|\langle v,w\rangle|$ satisfies $c\leq c^2$ and $c\leq1$, which gives
$c=0$ or $c=1$. In the second case the pure states are equal by {prf:ref}`prop-same-pure-state`(2).
:::

:::{prf:proposition} Fixed states
:label: prop-fixed-state

Let $\Phi\colon B(H)\to B(H)$ be a positive trace-preserving linear map, for instance a channel. Then there is a state $\rho\in D(H)$ with $\Phi(\rho)=\rho$.
:::

:::{prf:proof}
Let $\rho_0\in D(H)$, and for $N\geq1$ let $\rho_N=N^{-1}\sum_{k<N}\Phi^k(\rho_0)$. These operators are in $D(H)$, since $\Phi$ maps this convex set into itself. In the norm of the
finite-dimensional space $B(H)$ we have $\Phi(\rho_N)-\rho_N=N^{-1}(\Phi^N(\rho_0)-\rho_0)\to0$, because $D(H)$ is bounded. As $D(H)$ is compact
({prf:ref}`thm-extreme-density-operators`(1)), a subsequence of $(\rho_N)$ converges to some $\rho\in D(H)$. The linear map $\Phi$ is continuous, so $\Phi(\rho)=\rho$.
:::

If $\Phi(I)=I$, then the maximally mixed state is a fixed state.

% history

According to Watrous, a notion that is equivalent to that of a channel was proposed by Haag and
Kastler in 1964, and the equivalent descriptions of the completely positive maps are attributed to
Stinespring {cite:p}`Stinespring1955`, Kraus {cite:p}`Kraus1971`, and Choi {cite:p}`Choi1975`,
where the first two also treated spaces of infinite dimension. A representation similar to the
Choi operator was used before Choi by de Pillis in 1967 and by Jamiołkowski in 1972
({cite}`Jamiolkowski1972`; Section 2.5, pp. 122–123 of {cite}`Watrous2018`). Nielsen and Chuang
refer mainly to a book of Kraus, and name papers of Hellwig and Kraus of 1969 and 1970 and that of
Choi as influential early ones (p. 398 of {cite}`NielsenChuang2010`). For the theorems on
completely positive maps see the History of [](#sec-completely-positive).

Condition (2) of {prf:ref}`thm-reversible-channels` is a special case of the condition for the
correction of errors by a quantum code in the book of Nielsen and Chuang (Theorem 10.1 of
{cite}`NielsenChuang2010`). They attribute {prf:ref}`prop-no-cloning` to Dieks {cite:p}`Dieks1982`
and to Wootters and Zurek {cite:p}`WoottersZurek1982`, both in 1982 (p. 604 of
{cite}`NielsenChuang2010`).

The proofs of this page are arranged for it. The names of the channels of a qubit are those of
Nielsen and Chuang {cite:p}`NielsenChuang2010`, and Wilde {cite:p}`Wilde2013` treats the same
examples.

% formalisation-note

Tau Ceti, by the Tau Ceti contributors, treats the maps $X\mapsto\sum_kV_k^*XV_k$ of matrices and their duals in the file
`TauCeti/Analysis/CStarAlgebra/Kraus.lean`, with the condition for the dual to preserve the trace, and Choi matrices in
`TauCeti/LinearAlgebra/Matrix/Choi.lean`. Compositions of completely positive maps are in `TauCeti/Analysis/CStarAlgebra/CompletelyPositiveMap/Order.lean`. The
matrix form of {prf:ref}`thm-ensembles-density-operator`, which gives the freedom in the Kraus operators, is in
`TauCeti/Analysis/Matrix/GramFactorization/Uniqueness.lean`. That every channel has Kraus operators was not found in Tau Ceti or Mathlib.
