(sec-entanglement)=
# Entangled and separable states

A state of a system that consists of two parts is *separable* if it is a convex combination of products $\rho\otimes\tau$ of states of the parts, and
*entangled* otherwise. For example, let $e_1,e_2$ be the standard basis of $\mathbb{C}^2$. The state $\frac12(\theta_{e_1,e_1}\otimes\theta_{e_1,e_1}+\theta_{e_2,e_2}\otimes\theta_{e_2,e_2})$ of
two qubits is separable. The pure state of the unit vector $\frac1{\sqrt2}(e_1\otimes e_1+e_2\otimes e_2)$ is entangled, although a measurement in the basis $(e_i\otimes
e_k)$ has the same probabilities in the two states. This page treats the Schmidt decomposition of vectors, two criteria for separable states, and two tasks for
which an entangled state is of use: dense coding and teleportation.

This page contains the following statements.

* {prf:ref}`cor-schmidt-decomposition-vector` and {prf:ref}`prop-schmidt-rank-vector`: the Schmidt decomposition of a vector, and what its
  coefficients say about the vector.
* {prf:ref}`def-separable-state` and {prf:ref}`prop-separable-states`: separable states, and the convex set that they form.
* {prf:ref}`def-partial-transpose` and {prf:ref}`thm-peres-criterion`: the partial transpose, and Peres's criterion.
* {prf:ref}`thm-horodecki-criterion` and {prf:ref}`ex-entanglement-witness`: the Horodecki criterion and entanglement witnesses.
* {prf:ref}`def-maximally-entangled` and {prf:ref}`prop-maximally-entangled`: maximally entangled vectors and the Bell basis.
* {prf:ref}`thm-dense-coding` and {prf:ref}`thm-teleportation`: dense coding and teleportation.
* {prf:ref}`ex-werner-states`: the mixtures of a Bell state and the maximally mixed state.

Throughout, $H$ and $K$ are complex Hilbert spaces of finite dimension at least $1$, whose inner products are linear in the first variable. The operator
$\theta_{x,y}$ is $z\mapsto\langle z,y\rangle x$, the set of the density operators on $H$ is $D(H)$ ({prf:ref}`def-density-operator`), and
$\operatorname{tr}_H$ and $\operatorname{tr}_K$ are the partial traces of operators on $H\otimes K$ over $H$ and over $K$ ({prf:ref}`def-partial-trace`). The rules of
{prf:ref}`prop-rank-one-operators` for the operators $\theta_{x,y}$ are used without further mention. A *pure product state* is a state
$\theta_{x\otimes y,\,x\otimes y}=\theta_{x,x}\otimes\theta_{y,y}$ with unit vectors $x\in H$ and $y\in K$.

:::{prf:corollary} Schmidt decomposition of a vector
:label: cor-schmidt-decomposition-vector

Let $u\in H\otimes K$ be a vector different from $0$. There are a number $r\geq1$, orthonormal families $x_1,\dots,x_r$ in $H$ and $y_1,\dots,y_r$ in $K$, and
numbers $s_1\geq\dots\geq s_r>0$ with

$$
u=\sum_{j=1}^rs_j\,x_j\otimes y_j .
$$

In every such representation $s_1^2,\dots,s_r^2$ are the eigenvalues different from $0$, with their multiplicities, of $\operatorname{tr}_K(\theta_{u,u})$
and also of $\operatorname{tr}_H(\theta_{u,u})$. So $r$ and the numbers $s_j$ depend only on $u$. They are called the *Schmidt rank* and the *Schmidt
coefficients* of $u$.
:::

:::{prf:proof}
Let $(e_i)_{i\leq n}$ be an orthonormal basis of $H$, and let $u=\sum_ie_i\otimes k_i$ with $k_i\in K$. Let $T\colon H\to K$ be the linear map with $Te_i=k_i$. By
{prf:ref}`thm-schmidt-decomposition`(1) there are orthonormal families $z_1,\dots,z_r$ in $H$ and $y_1,\dots,y_r$ in $K$ and numbers $s_1\geq\dots\geq s_r>0$ with
$T=\sum_js_j\theta_{y_j,z_j}$. Here $r\geq1$, because $T\neq0$. Then

$$
u=\sum_ie_i\otimes Te_i=\sum_js_j\Bigl(\sum_i\langle e_i,z_j\rangle e_i\Bigr)\otimes y_j .
$$

The coordinates of the vectors $x_j=\sum_i\langle e_i,z_j\rangle e_i$ in the basis $(e_i)$ are the complex conjugates of those of $z_j$, so these vectors are orthonormal too.

Now let any representation of this kind be given. Then $\theta_{u,u}=\sum_{j,l}s_js_l\theta_{x_j,x_l}\otimes\theta_{y_j,y_l}$. Since
$\operatorname{tr}\theta_{y_j,y_l}=\langle y_j,y_l\rangle$, {prf:ref}`thm-partial-trace-characterisation`(2) gives
$\operatorname{tr}_K(\theta_{u,u})=\sum_js_j^2\theta_{x_j,x_j}$, and in the same way $\operatorname{tr}_H(\theta_{u,u})=\sum_js_j^2\theta_{y_j,y_j}$. The eigenvalues of these operators are as claimed.
:::

:::{prf:proposition} Schmidt rank and Schmidt coefficients
:label: prop-schmidt-rank-vector

Let $u\in H\otimes K$ be a unit vector with the Schmidt coefficients $s_1\geq\dots\geq s_r>0$. Then $\sum_js_j^2=1$, and the following hold.

1. The Schmidt rank $r$ is the rank of both reduced states of $\theta_{u,u}$, and it is the least number $m$ such that $u$ is a sum of $m$ vectors $x\otimes y$ with
   $x\in H$ and $y\in K$.
1. The following are equivalent: $u=x\otimes y$ for some $x\in H$ and $y\in K$; $r=1$; $s_1=1$; a reduced state of $\theta_{u,u}$ is pure.
1. A unit vector $u'\in H\otimes K$ has the same Schmidt coefficients as $u$ if and only if $u'=(U\otimes V)u$ for a unitary operator $U$ on $H$ and a unitary operator $V$
   on $K$.
1. The maximum of $|\langle u,x\otimes y\rangle|$ over all unit vectors $x\in H$ and $y\in K$ is $s_1$.
:::

:::{prf:proof}
Let $u=\sum_js_jx_j\otimes y_j$ as in {prf:ref}`cor-schmidt-decomposition-vector`. The vectors $x_j\otimes y_j$ are orthonormal, so $\sum_js_j^2=1$.

(1) The first claim is contained in {prf:ref}`cor-schmidt-decomposition-vector`. If $u=\sum_{i\leq m}a_i\otimes b_i$, then
$\operatorname{tr}_K(\theta_{u,u})=\sum_{i,k}\langle b_i,b_k\rangle\theta_{a_i,a_k}$, and the range of this operator lies in the span of $a_1,\dots,a_m$. So $r\leq m$.

(2) By (1) the first statement is equivalent to $r=1$, and this is equivalent to $s_1=1$, because $\sum_js_j^2=1$. A density operator is pure if and only if its rank is $1$.

(3) The operator $U\otimes V$ maps a Schmidt decomposition of $u$ to one of $(U\otimes V)u$ with the same coefficients. Conversely, let $u'=\sum_js_jx_j'\otimes y_j'$. By
{prf:ref}`prop-extension-of-isometries`(2) there are unitary operators $U$ and $V$ with $Ux_j=x_j'$ and $Vy_j=y_j'$ for $j\leq r$.

(4) By the Cauchy–Schwarz inequality and since the families $(x_j)$ and $(y_j)$ are orthonormal,

$$
\begin{aligned}
|\langle u,x\otimes y\rangle|&\leq\sum_js_j|\langle x_j,x\rangle||\langle y_j,y\rangle|\\
&\leq s_1\Bigl(\sum_j|\langle x_j,x\rangle|^2\Bigr)^{1/2}\Bigl(\sum_j|\langle y_j,y\rangle|^2\Bigr)^{1/2}\leq s_1 .
\end{aligned}
$$

For $x=x_1$ and $y=y_1$ there is equality.
:::

:::{prf:definition} Separable and entangled states
:label: def-separable-state

A state $\rho\in D(H\otimes K)$ is *separable* if there are finitely many states $\rho_x\in D(H)$ and $\tau_x\in D(K)$ and numbers $p_x\geq0$ with $\sum_xp_x=1$ and

$$
\rho=\sum_xp_x\,\rho_x\otimes\tau_x .
$$

A state that is not separable is *entangled*. The set of the separable states is $\operatorname{Sep}(H,K)$. It depends on the decomposition of the space into the factors $H$ and $K$.
:::

A separable state can be prepared by two parties that are far from each other and share only the value of a random variable: the value $x$ occurs with the probability
$p_x$, and then the parties prepare $\rho_x$ and $\tau_x$.

:::{prf:proposition} The set of separable states
:label: prop-separable-states

1. Every separable state is a convex combination of at most $(\dim H\dim K)^2$ pure product states.
1. The set $\operatorname{Sep}(H,K)$ is convex and compact, and its extreme points are the pure product states.
1. For a unit vector $u\in H\otimes K$ the pure state $\theta_{u,u}$ is separable if and only if $u=x\otimes y$ for some $x\in H$ and $y\in K$.
1. If $\Phi$ is a channel from $H$ to $H'$ and $\Psi$ is a channel from $K$ to $K'$, then the channel $\Phi\otimes\Psi$ of {prf:ref}`prop-channels-and-states`(3) maps $\operatorname{Sep}(H,K)$ into $\operatorname{Sep}(H',K')$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-extreme-density-operators`(2) every state on $H$ and every state on $K$ is a convex combination of pure states, so a separable state is in the convex hull of
the set $P$ of the pure product states. The set $P$ is a subset of the real vector space $E$ of the self-adjoint operators on $H\otimes K$. This space has the dimension
$N=(\dim H\dim K)^2$. By {prf:ref}`thm-caratheodory` every point of the convex hull is a convex combination of the points of an affinely independent finite subset of $P$. All points of $P$ have the trace $1$, so a
linear relation $\sum_ia_iq_i=0$ between points $q_i\in P$ implies that $\sum_ia_i=0$. So affinely independent points of $P$ are linearly independent, and there are at most $N$ of them.

(2) By the definition and {prf:ref}`thm-convex-hull-combinations`, $\operatorname{Sep}(H,K)$ is the convex hull of the set of the products $\rho\otimes\tau$, so it is convex. By (1)
it is the image of a compact space under a continuous map: a convex combination with $N$ terms is given by an element of the simplex $\{p\in[0,1]^N:\sum_ip_i=1\}$, by $N$
points of the unit sphere of $H$, and by $N$ points of the unit sphere of $K$. By (1) an extreme point is a pure product state. Conversely, a pure state is an extreme point of
$D(H\otimes K)$ ({prf:ref}`thm-extreme-density-operators`(3)), and hence of every convex subset of $D(H\otimes K)$ that contains it.

(3) If $\theta_{u,u}$ is separable, then it is an extreme point of $\operatorname{Sep}(H,K)$ by the last argument, so $\theta_{u,u}=\theta_{x\otimes y,\,x\otimes y}$ for some unit vectors
$x$ and $y$. By {prf:ref}`prop-same-pure-state`(1) the vector $u$ is a multiple of $x\otimes y$. The converse is clear.

(4) This follows from $(\Phi\otimes\Psi)(\rho\otimes\tau)=\Phi(\rho)\otimes\Psi(\tau)$.
:::

By (4) no pair of channels that act on the two parts separately produces an entangled state from a separable one.

:::{prf:definition} Partial transpose
:label: def-partial-transpose

Let $(e_i)$ be an orthonormal basis of $H$. For $X\in B(H)$ let $X^{\mathsf t}$ be the operator whose matrix in this basis is the transpose of the matrix of $X$. The *partial transpose*
$Z^\Gamma$ of $Z\in B(H\otimes K)$ is the image of $Z$ under the linear map $B(H\otimes K)\to B(H\otimes K)$ with

$$
(X\otimes Y)^\Gamma=X^{\mathsf t}\otimes Y\qquad(X\in B(H),\ Y\in B(K)).
$$
:::

The partial transpose depends on the basis, but its eigenvalues do not. Let $J$ be the map $\sum_ic_ie_i\mapsto\sum_i\overline{c_i}e_i$, which is additive with $J(cx)=\bar cJx$, $J^2=I$, and
$\langle Jx,Jy\rangle=\langle y,x\rangle$. Then $X^{\mathsf t}=JX^*J$. If $J'$ belongs to another basis, then $U=J'J$ is a unitary operator with the inverse $JJ'$, and $J'X^*J'=U(JX^*J)U^*$.
So the two partial transposes of $Z$ differ by the conjugation with $U\otimes I$. We also see that $X^{\mathsf t}\geq0$ if $X\geq0$, and that $\theta_{x,y}^{\mathsf t}=\theta_{Jy,Jx}$.

:::{prf:theorem} Peres's criterion
:label: thm-peres-criterion

1. If $\rho\in D(H\otimes K)$ is separable, then $\rho^\Gamma\geq0$.
1. Let $u\in H\otimes K$ be a unit vector with the Schmidt coefficients $s_1,\dots,s_r$. The eigenvalues different from $0$ of $\theta_{u,u}^\Gamma$, with their multiplicities, are the numbers
   $s_i^2$ for $i\leq r$ and the numbers $s_is_j$ and $-s_is_j$ for $i<j\leq r$. So $\theta_{u,u}^\Gamma\geq0$ if and only if $\theta_{u,u}$ is separable.
:::

:::{prf:proof}
(1) If $\rho=\sum_xp_x\rho_x\otimes\tau_x$, then $\rho^\Gamma=\sum_xp_x\rho_x^{\mathsf t}\otimes\tau_x$. All these terms are positive.

(2) Let $u=\sum_js_jx_j\otimes y_j$ be a Schmidt decomposition. The eigenvalues do not depend on the basis for the transposition, so we may take a basis of $H$ that contains
$x_1,\dots,x_r$. Then

$$
\theta_{u,u}^\Gamma=\Bigl(\sum_{i,j}s_is_j\theta_{x_i,x_j}\otimes\theta_{y_i,y_j}\Bigr)^\Gamma=\sum_{i,j}s_is_j\theta_{x_j,x_i}\otimes\theta_{y_i,y_j} .
$$

This operator maps $x_i\otimes y_j$ to $s_is_jx_j\otimes y_i$ for $i,j\leq r$, and it is $0$ on the orthogonal complement of these vectors. So $x_i\otimes y_i$ is an eigenvector with the
eigenvalue $s_i^2$, and $x_i\otimes y_j\pm x_j\otimes y_i$ is one with the eigenvalue $\pm s_is_j$ for $i<j$. If there is no negative eigenvalue, then $r=1$, and $\theta_{u,u}$ is separable by
{prf:ref}`prop-schmidt-rank-vector`(2) and {prf:ref}`prop-separable-states`(3). The converse is (1).
:::

The transposition is a positive map that is not completely positive if $\dim H\geq2$. The next theorem shows that a state is separable if all positive maps give a positive operator in the same way.

:::{prf:theorem} Horodecki criterion
:label: thm-horodecki-criterion

For $\rho\in D(H\otimes K)$ the following are equivalent.

1. The state $\rho$ is separable.
1. For every positive linear map $\Phi\colon B(H)\to B(K)$ we have $(\Phi\otimes\mathrm{id}_K)(\rho)\geq0$.
1. For every self-adjoint operator $W$ on $H\otimes K$ with $\langle W(x\otimes y),x\otimes y\rangle\geq0$ for all $x\in H$ and $y\in K$ we have $\operatorname{tr}(W\rho)\geq0$.
:::

:::{prf:proof}
(1) implies (2): if $\rho=\sum_xp_x\rho_x\otimes\tau_x$, then $(\Phi\otimes\mathrm{id}_K)(\rho)=\sum_xp_x\Phi(\rho_x)\otimes\tau_x\geq0$.

(2) implies (3): let $W$ be as in (3), let $(f_j)$ be an orthonormal basis of $K$, and let ${}^{\mathsf t}$ be the transposition of $B(K)$ in this basis. For $X\in B(H)$ let
$\Phi(X)=\operatorname{tr}_H(W(X\otimes I))^{\mathsf t}$. By {prf:ref}`thm-partial-trace-characterisation` we have

$$
\begin{aligned}
\langle\operatorname{tr}_H(W(\theta_{x,x}\otimes I))y,y\rangle&=\operatorname{tr}\bigl(\operatorname{tr}_H(W(\theta_{x,x}\otimes I))\,\theta_{y,y}\bigr)\\
&=\operatorname{tr}(W(\theta_{x,x}\otimes\theta_{y,y}))=\langle W(x\otimes y),x\otimes y\rangle\geq0
\end{aligned}
$$

for all $x\in H$ and $y\in K$. Every positive operator is a sum of operators $\theta_{x,x}$, and transposition preserves positivity, so $\Phi$ is a positive map. Let $w=\sum_jf_j\otimes f_j\in K\otimes K$. For $A,Y\in B(K)$ we have

$$
\langle(A\otimes Y)w,w\rangle=\sum_{j,l}\langle Af_j,f_l\rangle\langle Yf_j,f_l\rangle=\operatorname{tr}(AY^{\mathsf t}) .
$$

So $\langle(\Phi(X)\otimes Y)w,w\rangle=\operatorname{tr}(\Phi(X)Y^{\mathsf t})=\operatorname{tr}(\operatorname{tr}_H(W(X\otimes I))Y)=\operatorname{tr}(W(X\otimes Y))$, because $\operatorname{tr}(B^{\mathsf t}Y^{\mathsf
t})=\operatorname{tr}((YB)^{\mathsf t})=\operatorname{tr}(BY)$. By linearity $\langle(\Phi\otimes\mathrm{id}_K)(\rho)w,w\rangle=\operatorname{tr}(W\rho)$, and the left-hand side is at least $0$ by (2).

(3) implies (1): suppose that $\rho$ is not separable. The set $\operatorname{Sep}(H,K)$ is a compact convex subset of the real vector space of the self-adjoint operators on
$H\otimes K$ ({prf:ref}`prop-separable-states`(2)). By {prf:ref}`thm-separation`(2) there are a real linear functional $f$ on this space and a number $\alpha$ with $f(\rho)<\alpha<f(\sigma)$ for all
$\sigma\in\operatorname{Sep}(H,K)$. The complex linear extension of $f$ to $B(H\otimes K)$ is $X\mapsto\operatorname{tr}(BX)$ for some operator $B$
({prf:ref}`thm-density-operators-functionals`(1)), and $B$ is self-adjoint, since $\operatorname{tr}(B^*X)=\overline{\operatorname{tr}(BX)}=\operatorname{tr}(BX)$ for self-adjoint $X$. Let $W=B-\alpha I$. For unit vectors $x$ and $y$ the number $\langle
W(x\otimes y),x\otimes y\rangle=f(\theta_{x\otimes y,\,x\otimes y})-\alpha$ is positive, but $\operatorname{tr}(W\rho)=f(\rho)-\alpha<0$. So (3) does not hold.
:::

The proof that (1) implies (2) also works for the positive linear maps $\Phi\colon B(H)\to B(L)$ with any space $L$. Conversely, if $\dim L\geq\dim K$, then the condition for these maps implies
(2): let $V\colon K\to L$ be an isometry, apply the condition to the map $X\mapsto V\Phi(X)V^*$ for a positive linear map $\Phi\colon B(H)\to B(K)$, and multiply by $V^*\otimes I$ from the left and by $V\otimes I$
from the right. For a space $L$ of smaller dimension the condition can be weaker. If $L=\mathbb{C}$, then every state satisfies it: $\Phi(X)=\operatorname{tr}(RX)$ for some $R\geq0$
({prf:ref}`thm-density-operators-functionals`), and $(\Phi\otimes\mathrm{id}_K)(\rho)$ is the partial trace over $H$ of the positive operator $(R^{1/2}\otimes I)\rho(R^{1/2}\otimes I)$.

An operator $W$ as in (3) with $\operatorname{tr}(W\rho)<0$ is called an
*entanglement witness* for $\rho$. It is an observable whose mean value shows that $\rho$ is entangled.

:::{prf:example} An entanglement witness
:label: ex-entanglement-witness

Let $u\in H\otimes K$ be a unit vector with the largest Schmidt coefficient $s_1$, and let $W=s_1^2I-\theta_{u,u}$. For unit vectors $x$ and $y$ we have
$\langle W(x\otimes y),x\otimes y\rangle=s_1^2-|\langle u,x\otimes y\rangle|^2\geq0$ by {prf:ref}`prop-schmidt-rank-vector`(4). So a separable state $\rho$ satisfies

$$
\langle\rho u,u\rangle=\operatorname{tr}(\theta_{u,u}\rho)\leq s_1^2 .
$$

If $\theta_{u,u}$ is entangled, then $s_1<1$ and $\operatorname{tr}(W\theta_{u,u})=s_1^2-1<0$. So $W$ is an entanglement witness for $\theta_{u,u}$, and for all states $\rho$ near it. For
example, a state $\rho$ of two qubits with $\langle\rho u,u\rangle>\frac12$ for $u=\frac1{\sqrt2}(e_1\otimes e_1+e_2\otimes e_2)$ is entangled.
:::

:::{prf:definition} Maximally entangled vectors
:label: def-maximally-entangled

Let $\dim H=\dim K=n$. A unit vector $u\in H\otimes K$ and its pure state $\theta_{u,u}$ are *maximally entangled* if both reduced states of $\theta_{u,u}$ are the maximally mixed states $n^{-1}I$.
:::

By {prf:ref}`cor-schmidt-decomposition-vector` it is enough that this holds for one of the reduced states, and it means that all $n$ Schmidt coefficients are $n^{-1/2}$.

:::{prf:proposition} Maximally entangled vectors and unitary operators
:label: prop-maximally-entangled

Let $(e_i)_{i\leq n}$ be an orthonormal basis of $H$, let $u=n^{-1/2}\sum_ie_i\otimes e_i\in H\otimes H$, and for $S\in B(H)$ let $u_S=(S\otimes I)u$.

1. The map $S\mapsto u_S$ is a linear bijection of $B(H)$ onto $H\otimes H$, and $\langle u_S,u_T\rangle=n^{-1}\operatorname{tr}(T^*S)$.
1. We have $(I\otimes R)u=(R^{\mathsf t}\otimes I)u$, and more generally $(T\otimes R)u_S=u_{TSR^{\mathsf t}}$ for $R,S,T\in B(H)$, where the transposition refers to the basis $(e_i)$.
1. The vector $u_S$ is maximally entangled if and only if $S$ is unitary.
1. If $U_1,\dots,U_{n^2}$ are unitary operators on $H$ with $\operatorname{tr}(U_j^*U_k)=0$ for $j\neq k$, then the vectors $u_{U_1},\dots,u_{U_{n^2}}$ form an orthonormal basis of $H\otimes H$ that consists
   of maximally entangled vectors. Such operators are the products $X^aZ^b$ for $a,b\in\{0,\dots,n-1\}$, where $Xe_i=e_{i+1}$ for $i<n$, $Xe_n=e_1$, and $Ze_k=\exp(2\pi ik/n)e_k$. For $n=2$ the
   operators $I,\sigma_1,\sigma_2,\sigma_3$ have this property.
:::

:::{prf:proof}
(1) We have $u_S=n^{-1/2}\sum_iSe_i\otimes e_i$, and every vector of $H\otimes H$ is $\sum_ih_i\otimes e_i$ for unique $h_i\in H$. Moreover $\langle u_S,u_T\rangle=n^{-1}\sum_i\langle
Se_i,Te_i\rangle=n^{-1}\operatorname{tr}(T^*S)$.

(2) We have $\sum_ie_i\otimes Re_i=\sum_{i,k}\langle Re_i,e_k\rangle e_i\otimes e_k=\sum_kR^{\mathsf t}e_k\otimes e_k$, since $\langle R^{\mathsf t}e_k,e_i\rangle=\langle Re_i,e_k\rangle$. So
$(T\otimes R)(S\otimes I)u=(TS\otimes I)(I\otimes R)u=(TSR^{\mathsf t}\otimes I)u$.

(3) The partial trace over the second factor of the operator of $u_S$ is $n^{-1}\sum_i\theta_{Se_i,Se_i}=n^{-1}SS^*$. This is $n^{-1}I$ if and only if $S$ is unitary, and one reduced state is enough.

(4) The first claim follows from (1) and (3), since $\dim(H\otimes H)=n^2$. The operator $(X^aZ^b)^*X^cZ^d$ is $Z^{-b}X^{c-a}Z^d$. For $a\neq c$ all entries of its matrix on the diagonal are $0$, and for
$a=c$ its trace is $\sum_{k=1}^n\exp(2\pi ik(d-b)/n)$, which is $0$ for $b\neq d$. The claim about the Pauli matrices follows from $\operatorname{tr}\sigma_j=0$ and $\operatorname{tr}(\sigma_j\sigma_k)=0$ for
$j\neq k$.
:::

For $n=2$ the vectors $u$, $(\sigma_1\otimes I)u$, $(\sigma_2\otimes I)u$, and $(\sigma_3\otimes I)u$ form the *Bell basis*. Up to factors of absolute value $1$ they are the
vectors of {prf:ref}`ex-reduced-states-bell`, and their pure states are the four Bell states.

:::{prf:theorem} Dense coding
:label: thm-dense-coding

Let $\dim H=n$. Two parties share a system with the space $H\otimes K$ in a state $\rho$. The first party holds the part $H$, applies one of
the channels $\Phi_1,\dots,\Phi_k$ from $H$ to $H$ to it, and sends this part to the second party. Then the state of the whole system is $(\Phi_j\otimes\mathrm{id}_K)(\rho)$ if the $j$th channel was applied.

1. If $K=H$, if $\rho=\theta_{u,u}$ for the vector $u$ of {prf:ref}`prop-maximally-entangled`, and if $\Phi_j(X)=U_jXU_j^*$ for $n^2$ unitary operators as in part (4) of that proposition, then a
   projective measurement on $H\otimes H$ finds $j$ with the probability $1$.
1. If for some $K$ and $\rho$ there is a POVM on $H\otimes K$ that finds $j$ with the probability $1$ for $j=1,\dots,k$, then $k\leq n^2$.
:::

:::{prf:proof}
(1) The state after the operation is the pure state of $u_{U_j}=(U_j\otimes I)u$. These vectors form an orthonormal basis, and the projections onto their lines are a projective measurement with the claimed property.

(2) Let $(E_j)_{j\leq k}$ be the POVM. The state $\rho$ is a convex combination of pure states ({prf:ref}`thm-extreme-density-operators`(2)), and $\operatorname{tr}((\Phi_j\otimes\mathrm{id}_K)(\rho)E_j)=1$ is the convex combination of the corresponding numbers with
the same coefficients, which are at most $1$. So there is a unit vector $u\in H\otimes K$ with $\operatorname{tr}((\Phi_j\otimes\mathrm{id}_K)(\theta_{u,u})E_j)=1$ for all $j$. Let
$u=\sum_{i\leq r}s_ix_i\otimes y_i$ be a Schmidt decomposition. Then $r\leq n$, and the range of

$$
(\Phi_j\otimes\mathrm{id}_K)(\theta_{u,u})=\sum_{i,l}s_is_l\Phi_j(\theta_{x_i,x_l})\otimes\theta_{y_i,y_l}
$$

lies in the tensor product of $H$ and the span of $y_1,\dots,y_r$, a space of dimension $nr\leq n^2$. By {prf:ref}`thm-distinguishable-states` the ranges of these $k$ states are mutually
orthogonal, so $k\leq n^2$.
:::

Without the shared system, that is, for $K=\mathbb{C}$, at most $n$ messages can be distinguished in this way ({prf:ref}`thm-distinguishable-states`). So a qubit can carry one of
two messages, but one of four messages if the parties share a Bell state. The first party does not need to know anything about the other half of this state.

:::{prf:theorem} Teleportation
:label: thm-teleportation

Let $(e_i)_{i\leq n}$ be an orthonormal basis of $H$, let $u=n^{-1/2}\sum_ie_i\otimes e_i$, let $U_1,\dots,U_{n^2}$ be unitary operators as in {prf:ref}`prop-maximally-entangled`(4), and let
$w_j=(U_j\otimes I)u$.

1. For every $v\in H$ we have $v\otimes u=n^{-1}\sum_{j=1}^{n^2}w_j\otimes U_j^*v$ in $H\otimes H\otimes H$. In particular, for $n=2$,

   $$
   v\otimes u=\tfrac12\Bigl(u\otimes v+\sum_{j=1}^3(\sigma_j\otimes I)u\otimes\sigma_jv\Bigr).
   $$

1. For $X\in B(H)$ and $j\leq n^2$ we have

   $$
   (\theta_{w_j,w_j}\otimes U_j)(X\otimes\theta_{u,u})(\theta_{w_j,w_j}\otimes U_j)^*=n^{-2}\,\theta_{w_j,w_j}\otimes X .
   $$

   So let three systems with the space $H$ be in the state $\rho\otimes\theta_{u,u}$ with $\rho\in D(H)$. If the first two are measured with the projective measurement $(\theta_{w_j,w_j})_{j\leq n^2}$, then every
   outcome has the probability $n^{-2}$, and if $U_j$ is applied to the third system after the outcome $j$, then this system is in the state $\rho$.
:::

:::{prf:proof}
(1) The vectors $w_j$ form an orthonormal basis of $H\otimes H$, so $v\otimes u=\sum_jw_j\otimes v_j$ for unique $v_j\in H$. Since $v\otimes u=n^{-1/2}\sum_iv\otimes e_i\otimes e_i$, we have

$$
\begin{aligned}
v_j&=n^{-1/2}\sum_i\langle v\otimes e_i,w_j\rangle e_i=n^{-1}\sum_{i,k}\langle v,U_je_k\rangle\langle e_i,e_k\rangle e_i\\
&=n^{-1}\sum_i\langle U_j^*v,e_i\rangle e_i=n^{-1}U_j^*v .
\end{aligned}
$$

(2) By (1) we have $(\theta_{w_j,w_j}\otimes U_j)(v\otimes u)=n^{-1}w_j\otimes v$. This gives the formula for $X=\theta_{v,v'}$ with $v,v'\in H$, and these operators span $B(H)$. For $X=\rho$ the trace of the
right-hand side is $n^{-2}$. This is the probability of the outcome $j$, because the unitary operator $I\otimes U_j$ does not change the trace, and the state after both steps is $\theta_{w_j,w_j}\otimes\rho$.
:::

So the state of the first system is transferred to the third one by a measurement, by the message $j$, for which there are $n^2$ possibilities, and by the unitary operator $U_j$. The party with the first two systems does
not learn anything about $\rho$, since the probabilities of the outcomes do not depend on it. After the outcome $j$ the first two systems are in the pure state of $w_j$, so the first system is in the state $n^{-1}I$ ({prf:ref}`prop-maximally-entangled`(3)),
whatever $\rho$ was. So no second copy of $\rho$ remains, in accordance with {prf:ref}`prop-no-cloning`. Before the message arrives, the state of the third system is $n^{-1}I$ by {prf:ref}`thm-no-signalling`. The formula in (2) holds for all $X$, so if the first
system is entangled with a further one, then this entanglement is transferred to the third system.

:::{prf:example} Werner states of two qubits
:label: ex-werner-states

Let $u=\frac1{\sqrt2}(e_1\otimes e_1+e_2\otimes e_2)\in\mathbb{C}^2\otimes\mathbb{C}^2$, and for $p\in\mathbb{R}$ let

$$
\omega_p=p\,\theta_{u,u}+(1-p)\tfrac14I .
$$

The eigenvalues are $\frac14(1+3p)$ and, with the multiplicity $3$, $\frac14(1-p)$. So $\omega_p$ is a state if and only if $-\frac13\leq p\leq1$. *It is entangled if and only if $p>\frac13$.*

The operator $\theta_{u,u}^\Gamma=\frac12\sum_{i,k}\theta_{e_k,e_i}\otimes\theta_{e_i,e_k}$ is half of the operator that exchanges the factors of $x\otimes y$. Its eigenvalues are $\frac12$, with the multiplicity $3$, and
$-\frac12$. So $\omega_p^\Gamma$ has the eigenvalues $\frac14(1+p)$, with the multiplicity $3$, and $\frac14(1-3p)$. For $p>\frac13$ the last number is negative, and $\omega_p$ is entangled by
{prf:ref}`thm-peres-criterion`(1).

For the converse we use

$$
\omega_p=\tfrac14\Bigl(I\otimes I+p\sum_{j=1}^3\sigma_j\otimes\sigma_j^{\mathsf t}\Bigr).
$$

For $p=1$ this holds because the Pauli matrices and $I$ are an orthogonal basis of $M_2(\mathbb{C})$ for the inner product $(S,T)\mapsto\operatorname{tr}(T^*S)$ with $\operatorname{tr}(\sigma_j^2)=2$ ({prf:ref}`prop-pauli-matrices`), and
$\langle(S\otimes T)u,u\rangle=\frac12\operatorname{tr}(ST^{\mathsf t})$ by {prf:ref}`ex-reduced-states-bell`. The general case follows. Let $\rho_r=\frac12(I+\sigma(r))$ be the state with the Bloch vector $r$. For $\varepsilon\in\{1,-1\}$ the mean of the six
product states $\rho_r\otimes\rho_{\varepsilon r}^{\mathsf t}$, where $r$ runs through the points $\pm(1,0,0)$, $\pm(0,1,0)$, and $\pm(0,0,1)$, is

$$
\frac16\sum_r\tfrac14(I+\sigma(r))\otimes(I+\varepsilon\sigma(r)^{\mathsf t})=\tfrac14\Bigl(I\otimes I+\frac\varepsilon3\sum_{j=1}^3\sigma_j\otimes\sigma_j^{\mathsf t}\Bigr),
$$

because the terms with one factor $\sigma(r)$ cancel. This is $\omega_{1/3}$ for $\varepsilon=1$ and $\omega_{-1/3}$ for $\varepsilon=-1$. So these two states are separable, and since the separable states form a convex set ({prf:ref}`prop-separable-states`(2)), $\omega_p$ is separable for
$-\frac13\leq p\leq\frac13$.
:::

The name *Werner state* is mostly used for the states $(I\otimes\sigma_2)\omega_p(I\otimes\sigma_2)$, in which the vector $\frac1{\sqrt2}(e_1\otimes e_2-e_2\otimes e_1)$ takes the place of $u$, and
the states $\omega_p$ are also called *isotropic states*. By {prf:ref}`prop-separable-states`(4) the two states are entangled for the same $p$.

% history

Nielsen and Chuang trace the Schmidt decomposition to a paper of Schmidt on integral equations (p.
119 of {cite}`NielsenChuang2010`); see also the History of [](#sec-approximation-numbers).
According to Watrous, entanglement has its name from Schrödinger, who studied it in papers of 1935
and 1936, one of which is {cite:p}`Schrodinger1936`, after a paper of Einstein, Podolsky, and
Rosen of 1935. Werner identified entanglement with the lack of separability in 1989
({cite}`Werner1989`; Section 6.5, pp. 386–387 of {cite}`Watrous2018`).

{prf:ref}`thm-peres-criterion`(1) is from a paper of Peres {cite:p}`Peres1996`.
{prf:ref}`thm-horodecki-criterion` is due to M. Horodecki, P. Horodecki, and R. Horodecki
{cite:p}`HorodeckiHorodeckiHorodecki1996`. They also prove that the condition $\rho^\Gamma\geq0$
is sufficient for separability if $H$ and $K$ have the dimensions $2$ and $2$ or $2$ and $3$
(Theorem 3 of {cite}`HorodeckiHorodeckiHorodecki1996`), with results of Størmer and Woronowicz on
positive maps. In higher dimensions it is not sufficient, as Peres notes {cite:p}`Peres1996`.

Dense coding was invented by Bennett and Wiesner ({cite}`BennettWiesner1992`; p. 119 of
{cite}`NielsenChuang2010`), and teleportation was described by Bennett, Brassard, Crépeau, Jozsa,
Peres, and Wootters ({cite}`BennettEtAl1993`; Section 6.5, p. 387 of {cite}`Watrous2018`).

The proofs of this page are arranged for it. Wilde {cite:p}`Wilde2013` treats dense coding and
teleportation for systems of any finite dimension.

% formalisation-note

For the matrix of the coefficients of a vector, the Schmidt decomposition is the singular value decomposition. Tau Ceti, by the Tau Ceti contributors, treats it in
`TauCeti/Analysis/Matrix/SingularValues.lean` and in `TauCeti/Analysis/Matrix/SingularValues/Decomposition.lean`. The map that puts the columns of a matrix into
one vector, which gives the vectors of {prf:ref}`prop-maximally-entangled`, is in `Mathlib/LinearAlgebra/Matrix/Vec.lean` of Mathlib, by Eric Wieser. Separable states,
the criteria of Peres and Horodecki, dense coding, and teleportation were not found in either library.
