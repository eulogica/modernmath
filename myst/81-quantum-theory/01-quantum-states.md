(sec-density-operators)=
# Density operators and quantum states

A *density operator* on a finite-dimensional complex Hilbert space is a positive operator with trace $1$. In quantum theory the states of a
system with this Hilbert space are described by density operators, and the mean value of an observable $A$ in the state $\rho$ is the trace of
$\rho A$. For example, the orthogonal projection onto the line spanned by a unit vector is a density operator, and so is $n^{-1}I$ on a space
of dimension $n$. The density operators form a compact convex set, whose extreme points are the projections onto lines. In dimension $2$
this set is a ball in a space of dimension $3$, and conjugation by a unitary matrix is a rotation of the ball.

This page contains the following statements.

* {prf:ref}`def-density-operator`: density operators, pure states, and mixed states.
* {prf:ref}`prop-trace-positive-products`: the trace of a product of two positive operators.
* {prf:ref}`thm-density-operators-functionals`: density operators and the states of the C*-algebra $B(H)$.
* {prf:ref}`prop-same-pure-state`: when two unit vectors give the same pure state.
* {prf:ref}`thm-extreme-density-operators`: the extreme points of the set of density operators.
* {prf:ref}`prop-purity-density-operator`: the trace of the square of a density operator.
* {prf:ref}`thm-ensembles-density-operator`: all ways to write a density operator as a mixture of pure states.
* {prf:ref}`def-pauli-matrices` and {prf:ref}`prop-pauli-matrices`: the Pauli matrices and their rules.
* {prf:ref}`thm-bloch-ball`: the density operators on $\mathbb{C}^2$ form a ball.
* {prf:ref}`ex-bloch-vectors`: the points of the ball that belong to some pure states.
* {prf:ref}`thm-rotations-bloch-ball`: unitary matrices and rotations of the ball.
* {prf:ref}`prop-von-neumann-equation`: how a state changes with time.

Throughout, $H$ is a complex Hilbert space of finite dimension $n\geq1$, whose inner product is linear in the first variable, $B(H)$ is the
algebra of the linear maps $H\to H$, and $\operatorname{tr}$ is the trace. For $x,y\in H$ the operator $\theta_{x,y}$ is given by
$\theta_{x,y}z=\langle z,y\rangle x$ ({prf:ref}`def-rank-one-operator`); in the notation of physics it is $|x\rangle\langle y|$. If $v$ is
a unit vector, then $\theta_{v,v}$ is the orthogonal projection onto $\mathbb{C}v$. The rules of {prf:ref}`prop-rank-one-operators` for
these operators, the formulas $\operatorname{tr}\theta_{x,y}=\langle x,y\rangle$ and $\operatorname{tr}(ST)=\operatorname{tr}(TS)$
({prf:ref}`cor-spectral-invariants`, {prf:ref}`prop-trace-of-a-product`), and hence $\operatorname{tr}(T\theta_{x,y})=\langle
Tx,y\rangle$, are used without further mention.

:::{prf:definition} Density operators
:label: def-density-operator

A *density operator* on $H$, or a *state* of $H$, is a positive operator $\rho\in B(H)$ with $\operatorname{tr}\rho=1$. The set of
these operators is denoted by $D(H)$. For $H=\mathbb{C}^n$ the elements of $D(H)$ are also called *density matrices*. For a unit
vector $v\in H$ the operator $\theta_{v,v}$ is the *pure state* given by $v$. A state that is not of this form is a *mixed state*. The
number $\operatorname{tr}(\rho A)$ is the *expectation* of $A\in B(H)$ in the state $\rho$; for $\rho=\theta_{v,v}$ it is $\langle
Av,v\rangle$. The state $n^{-1}I$ is the *maximally mixed state*.
:::

The operator $\theta_{v,v}$ is a density operator, because it is positive and has the trace $\langle v,v\rangle=1$. If $n=1$, then $I$ is the
only density operator, and it is a pure state.

:::{prf:proposition} Trace of a product of positive operators
:label: prop-trace-positive-products

Let $A,B\in B(H)$ be positive.

1. If $x\in H$ and $\langle Ax,x\rangle=0$, then $Ax=0$.
1. The number $\operatorname{tr}(AB)$ is real and at least $0$. It is $0$ if and only if $AB=0$.
:::

:::{prf:proof}
(1) The form $(x,y)\mapsto\langle Ax,y\rangle$ is a semi-inner product, so $|\langle Ax,y\rangle|^2\leq\langle Ax,x\rangle\langle Ay,y\rangle$ for
all $x,y\in H$ by the Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`). If $\langle Ax,x\rangle=0$, then $Ax$ is orthogonal to
every $y$.

(2) By {prf:ref}`thm-finite-dimensional-spectral-theorem` there are an orthonormal basis $e_1,\dots,e_n$ of $H$ and real numbers $a_i$ with
$A=\sum_ia_i\theta_{e_i,e_i}$, and $a_i=\langle Ae_i,e_i\rangle\geq0$. So $\operatorname{tr}(AB)=\operatorname{tr}(BA)=\sum_ia_i\langle
Be_i,e_i\rangle\geq0$. If this sum is $0$, then for each $i$ either $a_i=0$, or $\langle Be_i,e_i\rangle=0$ and $Be_i=0$ by (1). Hence
$BA=\sum_ia_i\theta_{Be_i,e_i}=0$, and $AB=(BA)^*=0$. The converse is clear.
:::

:::{prf:theorem} Density operators as states of $B(H)$
:label: thm-density-operators-functionals

For $R\in B(H)$ let $f_R\colon B(H)\to\mathbb{C}$ be the linear functional $f_R(A)=\operatorname{tr}(RA)$.

1. The map $R\mapsto f_R$ is a linear bijection of $B(H)$ onto the space of all linear functionals on $B(H)$.
1. The functional $f_R$ is positive if and only if $R\geq0$. It is a state of the C*-algebra $B(H)$ if and only if $R$ is a density operator.
:::

:::{prf:proof}
(1) The map is linear, and both spaces have dimension $n^2$. It is injective, because $f_R(\theta_{x,y})=\langle Rx,y\rangle$ for all $x,y\in H$, so
that $f_R=0$ only for $R=0$.

(2) If $R\geq0$, then $f_R(A)\geq0$ for all $A\geq0$ by {prf:ref}`prop-trace-positive-products`. If $f_R$ is positive, then $\langle
Rx,x\rangle=f_R(\theta_{x,x})\geq0$ for all $x\in H$, so $R\geq0$ by {prf:ref}`prop-hilbert-positive-operators`(1). Let now $f_R$ be
positive. We show that $\|f_R\|=\operatorname{tr}R$. Write $R=\sum_i\theta_{u_i,u_i}$ ({prf:ref}`cor-spectral-invariants`(3)). For
$A\in B(H)$ we get

$$
|f_R(A)|=\Bigl|\sum_i\langle Au_i,u_i\rangle\Bigr|\leq\|A\|\sum_i\|u_i\|^2=\|A\|\operatorname{tr}R ,
$$

and equality holds for $A=I$. So $f_R$ is a state if and only if $R\geq0$ and $\operatorname{tr}R=1$.
:::

So a state $\rho$ is determined by the expectations of all operators, and even by those of the self-adjoint ones, since these span $B(H)$. The
functional that belongs to a unit vector $v$ is the vector state $A\mapsto\langle Av,v\rangle$.

:::{prf:proposition} Equal and orthogonal pure states
:label: prop-same-pure-state

Let $v,w\in H$ be unit vectors.

1. We have $\theta_{v,v}=\theta_{w,w}$ if and only if $w=cv$ for some $c\in\mathbb{C}$ with $|c|=1$.
1. We have $0\leq\operatorname{tr}(\theta_{v,v}\theta_{w,w})=|\langle v,w\rangle|^2\leq1$. The value $1$ is taken if and only if
   $\theta_{v,v}=\theta_{w,w}$, and the value $0$ if and only if $\theta_{v,v}\theta_{w,w}=0$.
:::

:::{prf:proof}
(1) If $w=cv$ with $|c|=1$, then $\theta_{w,w}=|c|^2\theta_{v,v}=\theta_{v,v}$. Conversely, if the two operators are equal, then
$w=\theta_{w,w}w=\theta_{v,v}w=\langle w,v\rangle v$, and $|\langle w,v\rangle|=\|w\|=1$.

(2) We have $\operatorname{tr}(\theta_{v,v}\theta_{w,w})=\langle\theta_{v,v}w,w\rangle=|\langle v,w\rangle|^2$. By the Cauchy–Schwarz inequality this
is at most $1$. If it is $1$, then $\|w-\langle w,v\rangle v\|^2=1-|\langle w,v\rangle|^2=0$, and (1) applies. The converse holds because
$\theta_{v,v}^2=\theta_{v,v}$ has trace $1$. The last claim is {prf:ref}`prop-trace-positive-products`(2).
:::

:::{prf:theorem} Extreme points of the set of states
:label: thm-extreme-density-operators

1. The set $D(H)$ is convex and compact in the finite-dimensional space $B(H)$.
1. For every $\rho\in D(H)$ there are an orthonormal basis $e_1,\dots,e_n$ of $H$ and numbers $p_1,\dots,p_n\geq0$ with $\sum_ip_i=1$ and
   $\rho=\sum_ip_i\theta_{e_i,e_i}$. The $p_i$ are the eigenvalues of $\rho$, with their multiplicities. So every state is a convex combination of
   at most $\dim H$ pure states.
1. The extreme points of $D(H)$ are the pure states.
1. The state $A\mapsto\operatorname{tr}(\rho A)$ of the C*-algebra $B(H)$ is pure if and only if $\rho$ is a pure state.
:::

:::{prf:proof}
(2) This is {prf:ref}`thm-finite-dimensional-spectral-theorem` for $\rho$: the eigenvalues of a positive operator are at least $0$, and their sum
is $\operatorname{tr}\rho=1$.

(1) A convex combination of positive operators is positive, and the trace is linear. So $D(H)$ is convex. It is closed, because it is given by the
conditions $\rho^*=\rho$, $\operatorname{tr}\rho=1$, and $\langle\rho x,x\rangle\geq0$ for all $x\in H$. For $\rho$ as in (2) and $x\in H$ we have
$\|\rho x\|^2=\sum_ip_i^2|\langle x,e_i\rangle|^2\leq\|x\|^2$, so $\|\rho\|\leq1$, and $D(H)$ is bounded. Hence it is compact
({prf:ref}`prop-heine-borel-normed`).

(3) Let $v$ be a unit vector and $\theta_{v,v}=t\sigma+(1-t)\tau$ with $\sigma,\tau\in D(H)$ and $0<t<1$. If $x\in H$ is orthogonal to $v$, then
$0=\langle\theta_{v,v}x,x\rangle=t\langle\sigma x,x\rangle+(1-t)\langle\tau x,x\rangle$, and both terms are at least $0$. So
$\langle\sigma x,x\rangle=0$, and $\sigma x=0$ by {prf:ref}`prop-trace-positive-products`(1). The range of the self-adjoint operator $\sigma$
is orthogonal to its kernel, so it is contained in $\mathbb{C}v$. Hence $\sigma=c\,\theta_{v,v}$ for some number $c$, and
$c=\operatorname{tr}\sigma=1$. In the same way $\tau=\theta_{v,v}$. So $\theta_{v,v}$ is an extreme point. Conversely, let $\rho\in D(H)$ be
an extreme point, and write it as in (2). Some $p_j$ is not $0$. If $p_j<1$, then

$$
\rho=p_j\theta_{e_j,e_j}+(1-p_j)\sigma,\qquad\sigma=\sum_{i\neq j}\frac{p_i}{1-p_j}\,\theta_{e_i,e_i}\in D(H),
$$

and $\sigma\neq\theta_{e_j,e_j}$, because $\sigma e_j=0$. This contradicts the choice of $\rho$. So $p_j=1$, and $\rho=\theta_{e_j,e_j}$.

(4) By {prf:ref}`thm-density-operators-functionals` the map $\rho\mapsto f_\rho$ is an affine bijection of $D(H)$ onto the set of the states of
$B(H)$, so it maps the extreme points of the first set onto those of the second. Now apply (3).
:::

:::{prf:proposition} Trace of the square of a state
:label: prop-purity-density-operator

For $\rho\in D(H)$ we have $n^{-1}\leq\operatorname{tr}(\rho^2)\leq1$. The upper bound is attained if and only if $\rho$ is a pure state, and the
lower bound if and only if $\rho=n^{-1}I$.
:::

:::{prf:proof}
Write $\rho=\sum_ip_i\theta_{e_i,e_i}$ as in {prf:ref}`thm-extreme-density-operators`(2), so that $\operatorname{tr}(\rho^2)=\sum_ip_i^2$. Since
$0\leq p_i\leq1$, we have $\sum_ip_i^2\leq\sum_ip_i=1$, and equality holds only if all $p_i$ are $0$ or $1$. Then exactly one of them is $1$, and
$\rho$ is pure. Conversely $\operatorname{tr}(\theta_{v,v}^2)=\operatorname{tr}\theta_{v,v}=1$ for every unit vector $v$. Moreover
$\sum_i(p_i-n^{-1})^2=\sum_ip_i^2-n^{-1}$, which gives the lower bound and the case of equality.
:::

A mixed state is a mixture of pure states in many ways. The following theorem describes all of them. An *ensemble* is a finite family of
unit vectors $v_1,\dots,v_k$ of $H$ with weights $p_1,\dots,p_k\geq0$ such that $\sum_ip_i=1$; its density operator is $\sum_ip_i\theta_{v_i,v_i}$.

:::{prf:theorem} Ensembles with the same density operator
:label: thm-ensembles-density-operator

1. Let $x_1,\dots,x_k$ and $y_1,\dots,y_k$ be vectors of $H$. Then $\sum_i\theta_{x_i,x_i}=\sum_j\theta_{y_j,y_j}$ if and only if there is a
   unitary $k\times k$ matrix $(u_{ji})$ with $y_j=\sum_iu_{ji}x_i$ for $j=1,\dots,k$.
1. Let $(p_i,v_i)_{i\leq k}$ and $(q_j,w_j)_{j\leq l}$ be ensembles in $H$, let $m=\max\{k,l\}$, and put $\sqrt{p_i}\,v_i=0$ for $k<i\leq m$ and
   $\sqrt{q_j}\,w_j=0$ for $l<j\leq m$. The two ensembles have the same density operator if and only if there is a unitary $m\times m$ matrix
   $(u_{ji})$ with $\sqrt{q_j}\,w_j=\sum_iu_{ji}\sqrt{p_i}\,v_i$ for $j=1,\dots,m$.
:::

:::{prf:proof}
(2) follows from (1). To prove (1), let $e_1,\dots,e_k$ be the standard basis of $\mathbb{C}^k$, and let $S,T\colon\mathbb{C}^k\to H$ be the linear
maps with $Te_i=x_i$ and $Se_j=y_j$. Then $T=\sum_i\theta_{x_i,e_i}$, so $TT^*=\sum_i\theta_{x_i,x_i}$, and in the same way
$SS^*=\sum_j\theta_{y_j,y_j}$.

Suppose that $TT^*=SS^*$. For $h\in H$ we have $\|T^*h\|^2=\langle TT^*h,h\rangle=\langle SS^*h,h\rangle=\|S^*h\|^2$. So $T^*h\mapsto S^*h$ is a
well-defined linear isometry of the range of $T^*$ into $\mathbb{C}^k$. By {prf:ref}`prop-extension-of-isometries` there is a unitary
operator $V$ on $\mathbb{C}^k$ with $VT^*=S^*$, and hence $S=TV^*$. Let $u_{ji}=\langle V^*e_j,e_i\rangle$. The matrix $(u_{ji})$ is the
transpose of the matrix of the unitary operator $V^*$, so it is unitary. Finally $y_j=TV^*e_j=\sum_iu_{ji}Te_i=\sum_iu_{ji}x_i$.

Conversely, if $y_j=\sum_iu_{ji}x_i$ with a unitary matrix $(u_{ji})$, then

$$
\sum_j\theta_{y_j,y_j}=\sum_{i,l}\Bigl(\sum_ju_{ji}\overline{u_{jl}}\Bigr)\theta_{x_i,x_l}=\sum_i\theta_{x_i,x_i}.
$$
:::

The rest of the page is about dimension $2$, the case of a *qubit*. For $r=(r_1,r_2,r_3)$ and $s=(s_1,s_2,s_3)$ in $\mathbb{R}^3$ let $r\cdot
s=r_1s_1+r_2s_2+r_3s_3$ be the scalar product, $|r|=\sqrt{r\cdot r}$ the length, and

$$
r\times s=(r_2s_3-r_3s_2,\;r_3s_1-r_1s_3,\;r_1s_2-r_2s_1)
$$

the vector product. It is orthogonal to $r$ and $s$, and $(r\times s)\times r=(r\cdot r)s-(r\cdot s)r$.

:::{prf:definition} Pauli matrices
:label: def-pauli-matrices

The *Pauli matrices* are

$$
\sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
\sigma_2=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\qquad
\sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

For $r\in\mathbb{R}^3$ let

$$
\sigma(r)=r_1\sigma_1+r_2\sigma_2+r_3\sigma_3=\begin{pmatrix}r_3&r_1-ir_2\\r_1+ir_2&-r_3\end{pmatrix}.
$$
:::

:::{prf:proposition} Rules for the Pauli matrices
:label: prop-pauli-matrices

Let $r,s\in\mathbb{R}^3$.

1. We have $\sigma(r)\sigma(s)=(r\cdot s)I+i\,\sigma(r\times s)$. In particular $\sigma(r)^2=|r|^2I$, $\sigma(r)\sigma(s)-\sigma(s)\sigma(r)=
   2i\,\sigma(r\times s)$, and $\sigma_1\sigma_2=i\sigma_3$, $\sigma_2\sigma_3=i\sigma_1$, $\sigma_3\sigma_1=i\sigma_2$. The Pauli matrices are
   self-adjoint and unitary.
1. The map $r\mapsto\sigma(r)$ is a linear bijection of $\mathbb{R}^3$ onto the real vector space of the self-adjoint $2\times2$ matrices with
   trace $0$, and $\operatorname{tr}(\sigma(r)\sigma(s))=2\,r\cdot s$.
1. Let $\sigma_0=I$. Then $\sigma_0,\sigma_1,\sigma_2,\sigma_3$ is a basis of $M_2(\mathbb{C})$, and
   $A=\frac12\sum_{j=0}^3\operatorname{tr}(A\sigma_j)\sigma_j$ for all $A\in M_2(\mathbb{C})$. The coefficients are real if and only if $A$ is
   self-adjoint.
1. For $t\in\mathbb{R}$ the matrix $tI+\sigma(r)$ has the determinant $t^2-|r|^2$ and the eigenvalues $t+|r|$ and $t-|r|$.
:::

:::{prf:proof}
(1) Both sides of the first equation are bilinear in $r$ and $s$, so it is enough to check it for the vectors of the standard basis. This means that
$\sigma_j^2=I$ for all $j$, that $\sigma_1\sigma_2=i\sigma_3$, $\sigma_2\sigma_3=i\sigma_1$, and $\sigma_3\sigma_1=i\sigma_2$, and that the
products in the other order are the negatives of these. The first four equations are computed directly, and the others follow by taking adjoints.
The rest follows, because $r\times r=0$ and $r\times s=-s\times r$.

(2) A self-adjoint matrix with trace $0$ has the form $\begin{pmatrix}a&\bar b\\b&-a\end{pmatrix}$ with $a\in\mathbb{R}$ and $b\in\mathbb{C}$. It is
$\sigma(r)$ for $r=(\operatorname{Re}b,\operatorname{Im}b,a)$ and for no other $r$. The trace is computed from (1), since
$\operatorname{tr}\sigma(r\times s)=0$.

(3) By (1) and (2), $\operatorname{tr}(\sigma_j\sigma_k)$ is $2$ for $j=k$ and $0$ for $j\neq k$. So the four matrices are linearly
independent, and they form a basis of the space $M_2(\mathbb{C})$ of dimension $4$. If $A=\sum_ka_k\sigma_k$, then
$\operatorname{tr}(A\sigma_j)=2a_j$. The adjoint of $A$ is $\sum_k\overline{a_k}\sigma_k$, so $A$ is self-adjoint if and only if the $a_k$ are real.

(4) The determinant is $(t+r_3)(t-r_3)-(r_1-ir_2)(r_1+ir_2)=t^2-|r|^2$. The two eigenvalues have the product $t^2-|r|^2$ and the sum $2t$, so they are
$t+|r|$ and $t-|r|$.
:::

:::{prf:theorem} The ball of the states of a qubit
:label: thm-bloch-ball

For $r\in\mathbb{R}^3$ let $\rho_r=\frac12(I+\sigma(r))$.

1. The map $r\mapsto\rho_r$ is an affine homeomorphism of the closed unit ball $\{r\in\mathbb{R}^3:|r|\leq1\}$ onto $D(\mathbb{C}^2)$. Its inverse maps
   $\rho$ to the vector with the coordinates $\operatorname{tr}(\rho\sigma_1)$, $\operatorname{tr}(\rho\sigma_2)$, $\operatorname{tr}(\rho\sigma_3)$,
   the *Bloch vector* of $\rho$.
1. If $|r|\leq1$, then the eigenvalues of $\rho_r$ are $\frac12(1+|r|)$ and $\frac12(1-|r|)$. So $\rho_r$ is pure if and only if $|r|=1$, and it
   is maximally mixed if and only if $r=0$.
1. If $|r|\leq1$ and $|s|\leq1$, then $\operatorname{tr}(\rho_r\rho_s)=\frac12(1+r\cdot s)$. So if $v$ and $w$ are unit vectors whose pure states have
   the Bloch vectors $r$ and $s$, then $|\langle v,w\rangle|^2=\frac12(1+r\cdot s)$, and $v$ and $w$ are orthogonal if and only if $s=-r$.
:::

:::{prf:proof}
By {prf:ref}`prop-pauli-matrices`(3) the self-adjoint $2\times2$ matrices with trace $1$ are exactly the matrices $\rho_r$ with
$r\in\mathbb{R}^3$, and the coordinates of $r$ are the numbers $\operatorname{tr}(\rho_r\sigma_j)$. By part (4) of the same proposition, $\rho_r$ has the
eigenvalues $\frac12(1\pm|r|)$. A self-adjoint matrix is positive if and only if its eigenvalues are at least $0$. So $\rho_r\geq0$ if and only if
$|r|\leq1$. This gives (1), since the map and its inverse are continuous. A state is pure if and only if its eigenvalues are $1$ and $0$
({prf:ref}`thm-extreme-density-operators`), and it is $\frac12I$ if and only if they are equal. This gives (2). For (3) expand the product with
{prf:ref}`prop-pauli-matrices`(2), and use {prf:ref}`prop-same-pure-state`(2). If $r\cdot s=-1$ for unit vectors $r$ and $s$, then
$|r+s|^2=0$.
:::

The sphere $|r|=1$, whose points are the pure states, is called the *Bloch sphere*, and the ball the *Bloch ball*.

:::{prf:example} Bloch vectors of some pure states
:label: ex-bloch-vectors

Let $v=(a,b)\in\mathbb{C}^2$ be a unit vector. Then $\theta_{v,v}$ has the matrix $\begin{pmatrix}|a|^2&a\bar b\\\bar ab&|b|^2\end{pmatrix}$, so its
Bloch vector $r$ is given by

$$
r_1+ir_2=2\bar ab,\qquad r_3=|a|^2-|b|^2 .
$$

For $a=\cos\frac\vartheta2$ and $b=e^{i\varphi}\sin\frac\vartheta2$ with $\vartheta,\varphi\in\mathbb{R}$ this is the point

$$
r=(\sin\vartheta\cos\varphi,\,\sin\vartheta\sin\varphi,\,\cos\vartheta)
$$

with the spherical coordinates $\vartheta$ and $\varphi$. The vectors
$e_1=(1,0)$ and $e_2=(0,1)$ give the poles $(0,0,1)$ and $(0,0,-1)$, the vectors $\frac1{\sqrt2}(e_1\pm e_2)$ give $(\pm1,0,0)$, and
$\frac1{\sqrt2}(e_1\pm ie_2)$ give $(0,\pm1,0)$. Each of these three pairs, with the weights $\frac12$ and $\frac12$, is an ensemble with the density
operator $\frac12I$, since the sum of the two Bloch vectors is $0$. The unitary matrix of {prf:ref}`thm-ensembles-density-operator` that leads from
the first pair to the second has the entries $u_{11}=u_{12}=u_{21}=\frac1{\sqrt2}$ and $u_{22}=-\frac1{\sqrt2}$.
:::

The next theorem says that a change of the state $\rho$ to $U\rho U^*$, where $U$ is unitary, is a rotation of the Bloch ball. For a unit vector
$a\in\mathbb{R}^3$ and $t\in\mathbb{R}$ let

$$
R_{a,t}\,r=\cos t\;r+(1-\cos t)(a\cdot r)\,a+\sin t\;a\times r\qquad(r\in\mathbb{R}^3).
$$

It is the rotation about the axis $a$ through the angle $t$: it fixes $a$, and if $b$ is a unit vector orthogonal to $a$, then $b$ and $a\times b$
form an orthonormal basis of the plane orthogonal to $a$, and $R_{a,t}b=\cos t\,b+\sin t\,a\times b$.

:::{prf:theorem} Unitary matrices as rotations
:label: thm-rotations-bloch-ball

1. For every unitary $2\times2$ matrix $U$ there is exactly one real $3\times3$ matrix $R_U$ with
   $U\sigma(r)U^*=\sigma(R_Ur)$ for all $r\in\mathbb{R}^3$. It is orthogonal with determinant $1$, and $U\rho_rU^*=\rho_{R_Ur}$ for $|r|\leq1$.
1. If $a\in\mathbb{R}^3$ is a unit vector and $t\in\mathbb{R}$, then the matrix

   $$
   U_{a,t}=\exp\Bigl(-\frac{it}2\,\sigma(a)\Bigr)=\cos\frac t2\;I-i\sin\frac t2\;\sigma(a)
   $$

   is unitary with determinant $1$, and $R_{U_{a,t}}=R_{a,t}$ is the rotation about $a$ through the angle $t$.
1. The map $U\mapsto R_U$ is a homomorphism of the group of the unitary $2\times2$ matrices onto $\operatorname{SO}_3(\mathbb{R})$, and its kernel
   consists of the matrices $cI$ with $|c|=1$. Its restriction to $\operatorname{SU}_2(\mathbb{C})$ is a homomorphism onto
   $\operatorname{SO}_3(\mathbb{R})$ with the kernel $\{I,-I\}$.
:::

:::{prf:proof}
(1) The matrix $U\sigma(r)U^*$ is self-adjoint, and it has trace $0$. So by {prf:ref}`prop-pauli-matrices`(2) it is $\sigma(R_Ur)$ for exactly
one vector $R_Ur$, which depends linearly on $r$. Conjugation by $U$ is multiplicative. Applied to the equation
$\sigma(r)\sigma(s)=(r\cdot s)I+i\,\sigma(r\times s)$ it gives

$$
(R_Ur\cdot R_Us)I+i\,\sigma(R_Ur\times R_Us)=(r\cdot s)I+i\,\sigma(R_U(r\times s)).
$$

Taking traces shows that $R_Ur\cdot R_Us=r\cdot s$, so $R_U$ is orthogonal, and then $R_Ur\times R_Us=R_U(r\times s)$. The determinant of $R_U$ is the
scalar product of $R_Ue_1\times R_Ue_2=R_U(e_1\times e_2)=R_Ue_3$ with $R_Ue_3$, which is $1$. The last claim is clear.

(2) Let $N=\sigma(a)$. Since $N^2=I$, the even powers of $N$ are $I$ and the odd ones $N$, and the series of the exponential function gives the second
expression for $U=U_{a,t}$. The matrix $U$ is unitary by {prf:ref}`prop-exponential-involution`(2), and by
{prf:ref}`prop-pauli-matrices`(4), applied to $N$, it has the eigenvalues $e^{-it/2}$ and $e^{it/2}$, whose product is $1$. Let
$c=\cos\frac t2$, $s=\sin\frac t2$, and $A=\sigma(r)$. Then

$$
UAU^*=(cI-isN)A(cI+isN)=c^2A+ics\,(AN-NA)+s^2NAN .
$$

Here $AN-NA=2i\,\sigma(r\times a)=-2i\,\sigma(a\times r)$, so the second term is $2cs\,\sigma(a\times r)$. Moreover $NA=(a\cdot r)I+i\,\sigma(a\times r)$, and
$a\times r$ is orthogonal to $a$, so

$$
NAN=(a\cdot r)N-\sigma((a\times r)\times a)=(a\cdot r)N-\sigma(r-(a\cdot r)a)=2(a\cdot r)N-A .
$$

Since $c^2-s^2=\cos t$, $2s^2=1-\cos t$, and $2cs=\sin t$, we get $UAU^*=\sigma(R_{a,t}r)$.

(3) From $(UV)A(UV)^*=U(VAV^*)U^*$ we get $R_{UV}=R_UR_V$. If $R_U=I$, then $U$ commutes with the Pauli matrices, and so with all of
$M_2(\mathbb{C})$ by {prf:ref}`prop-pauli-matrices`(3). Hence $U=cI$ for a number $c$, and $|c|=1$. Conversely these matrices are in the kernel.
The determinant of $cI$ is $c^2$, so $cI$ is in $\operatorname{SU}_2(\mathbb{C})$ only for $c=1$ and $c=-1$. By (2) it remains to show that every
$R\in\operatorname{SO}_3(\mathbb{R})$ is one of the matrices $R_{a,t}$. We have

$$
\det(R-I)=\det(R-RR^{\mathsf t})=\det(R)\det(I-R^{\mathsf t})=\det(I-R)=-\det(R-I),
$$

so $\det(R-I)=0$, and there is a unit vector $a$ with $Ra=a$. The orthogonal matrix $R$ maps the plane orthogonal to $a$ onto itself. Let $b$ be a unit
vector in this plane. Then $b$, $a\times b$, $a$ is an orthonormal basis of $\mathbb{R}^3$, and the restriction of $R$ to the plane is orthogonal and has
determinant $1$. So there is $t\in\mathbb{R}$ with $Rb=\cos t\,b+\sin t\,a\times b$ and $R(a\times b)=-\sin t\,b+\cos t\,a\times b$. Since
$a\times(a\times b)=-b$, the map $R_{a,t}$ has the same values at $b$, $a\times b$, and $a$, and $R=R_{a,t}$.
:::

The homomorphism from $\operatorname{SU}_2(\mathbb{C})$ onto $\operatorname{SO}_3(\mathbb{R})$ is also described with quaternions in
{prf:ref}`ex-spin-groups-in-small-dimensions`(3).

The time evolution of a system that does not interact with others is given by a self-adjoint operator $h\in B(H)$, its *Hamiltonian*. The units
are chosen so that the reduced Planck constant is $1$. For $S,T\in B(H)$ let $[S,T]=ST-TS$.

:::{prf:proposition} Time evolution of a state
:label: prop-von-neumann-equation

Let $h\in B(H)$ be self-adjoint, let $\rho\in D(H)$, and let $U(t)=\exp(-ith)$ and $\rho(t)=U(t)\rho U(t)^*$ for $t\in\mathbb{R}$.

1. The operators $U(t)$ are unitary, and $U(s+t)=U(s)U(t)$ for $s,t\in\mathbb{R}$. Each $\rho(t)$ is a density operator with the same eigenvalues as
   $\rho$. If $\rho=\theta_{v,v}$ for a unit vector $v$, then $\rho(t)=\theta_{v(t),v(t)}$ with $v(t)=U(t)v$, and $v(t)$ satisfies the
   *Schrödinger equation* $i\,v'(t)=h\,v(t)$.
1. The function $t\mapsto\rho(t)$ satisfies the *von Neumann equation* $i\,\rho'(t)=[h,\rho(t)]$, and it is the only differentiable
   function from $\mathbb{R}$ to $B(H)$ with this property and with the value $\rho$ at $0$.
1. The function $t\mapsto\rho(t)$ is constant if and only if $h\rho=\rho h$.
1. Let $H=\mathbb{C}^2$ and $h=\frac\omega2\sigma(a)$ with $\omega\in\mathbb{R}$ and a unit vector $a\in\mathbb{R}^3$. If $\rho$ has the Bloch vector $r$, then
   $\rho(t)$ has the Bloch vector $R_{a,\omega t}r$.
:::

:::{prf:proof}
(1) The first two claims are {prf:ref}`prop-exponential-involution`(2) and {prf:ref}`thm-exponential-sum`(1). So $\rho(t)$ is positive, and it is
similar to $\rho$, so it has the same eigenvalues and the same trace. We have $U(t)\theta_{v,v}U(t)^*=\theta_{U(t)v,U(t)v}$. By
{prf:ref}`thm-exponential-derivative`(1) the derivative of $U$ is $U'(t)=-ihU(t)=-iU(t)h$, which gives the equation for $v(t)$.

(2) Since $U(t)^*=\exp(ith)$, the product rule gives $\rho'(t)=-ih\rho(t)+i\rho(t)h$. Let $\tau\colon\mathbb{R}\to B(H)$ be differentiable
with $\tau(0)=\rho$ and $i\tau'=[h,\tau]$. The derivative of $\exp(ith)\tau(t)\exp(-ith)$ is

$$
\exp(ith)\bigl(ih\tau(t)+\tau'(t)-i\tau(t)h\bigr)\exp(-ith)=0 .
$$

So this function has the constant value $\rho$, and $\tau(t)=U(t)\rho U(t)^*=\rho(t)$.

(3) If the function is constant, then its derivative $-i[h,\rho]$ at $0$ is $0$. If $h\rho=\rho h$, then $\rho$ commutes with $U(t)$, and
$\rho(t)=\rho$.

(4) Here $U(t)=U_{a,\omega t}$ in the notation of {prf:ref}`thm-rotations-bloch-ball`.
:::

% history

In a paper of 1927 von Neumann derives from assumptions on expectations that a statistical
ensemble of systems is described by a positive operator $U$: the expectation of an observable $S$
is, up to a constant factor, the trace of $SU$. He also shows that the ensembles that cannot be
obtained by mixing two different ones are those for which $U$ is a multiple of the projection onto
a line (Sections 3 and 4 of {cite}`vonNeumann1927Probability`; Sections 3.3 and 3.4, pp. 89–95 of
{cite}`Duncan2025`). According to Nielsen and Chuang, and to Watrous, Landau introduced density
operators independently in the same year ({cite}`Landau1927`; p. 119 of {cite}`NielsenChuang2010`;
Section 2.5, p. 122 of {cite}`Watrous2018`).

The description of all ensembles with a given density operator was first pointed out by
Schrödinger in 1936 {cite:p}`Schrodinger1936`, and it was found again and extended by Jaynes and
by Hughston, Jozsa, and Wootters in 1993 {cite:p}`HughstonJozsaWootters1993`, as Nielsen and
Chuang report (p. 119 of {cite}`NielsenChuang2010`).

The proofs of this page are arranged for it. Nielsen and Chuang {cite:p}`NielsenChuang2010` and
Watrous {cite:p}`Watrous2018` treat the same subjects in the language of quantum information.

% formalisation-note

Tau Ceti, by the Tau Ceti contributors, treats the matrices $\sigma(r)$ in `TauCeti/LinearAlgebra/Matrix/Pauli.lean`, and in
`TauCeti/RepresentationTheory/SU2/Adjoint.lean` the homomorphism from the unitary $2\times2$ matrices onto $\operatorname{SO}_3(\mathbb{R})$ with its
kernel. The points of the Bloch sphere that belong to the lines of $\mathbb{C}^2$ are in `TauCeti/Geometry/Manifold/Instances/OnePoint/RoundSphere.lean`; the
states inside the ball were not found in Tau Ceti or Mathlib. {prf:ref}`thm-ensembles-density-operator` is a result on matrices in
`TauCeti/Analysis/Matrix/GramFactorization/Uniqueness.lean`: the equation $A^*A=B^*B$ holds if and only if $B=UA$ for a unitary matrix $U$. The file
`TauCeti/Analysis/CStarAlgebra/HamiltonianPropagator.lean` contains the solution of the Schrödinger equation, also for a
Hamiltonian that depends on the time, and `TauCeti/Analysis/CStarAlgebra/Action/Inner.lean` contains the derivative of $t\mapsto\exp(itK)\,a\exp(-itK)$ in a C*-algebra,
which gives the von Neumann equation. That the vector states of the algebra of matrices are pure is proved in
`TauCeti/Analysis/CStarAlgebra/Matrix/VectorState.lean`. The spectral theorem for matrices is in Mathlib, in `Mathlib/Analysis/Matrix/Spectrum.lean`, by
Alexander Bentkamp.
