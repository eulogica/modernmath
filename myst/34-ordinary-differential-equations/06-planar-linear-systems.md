(sec-planar-linear-systems)=
# Planar linear systems

A planar linear system is an equation $x'=Ax$ with a real matrix $A$ of size two, and the eigenvalues of $A$ determine the shape of its
solutions in the plane. For example, if $A$ has the eigenvalues $-1$ and $-2$, then all solutions tend to $0$, and all but two of the
orbits outside $0$ arrive there tangentially to the line of the eigenvectors for $-1$.

If the eigenvalues are $-1\pm\mathrm{i}$, the solutions also tend to $0$, but they turn around $0$ infinitely often. Nevertheless there is
a homeomorphism of the plane that takes the solutions of one system to those of the other. So the classification of the systems depends on
the maps that are allowed. Linear and differentiable changes of coordinates preserve the eigenvalues, and homeomorphisms preserve only the
signs of the real parts, at least if none of them is $0$. This holds in every dimension.

This page contains the following statements.

- {prf:ref}`prop-real-normal-forms-planar`: normal forms of real matrices of size two, and the solutions.
- {prf:ref}`def-types-of-planar-linear-systems` and {prf:ref}`thm-trace-determinant-plane`: saddles, nodes, foci, and centres, and how the
  trace and the determinant determine the type.
- {prf:ref}`prop-orbits-near-a-node`: the shape of the orbits.
- {prf:ref}`def-equivalence-of-flows`: conjugacy and topological equivalence.
- {prf:ref}`thm-differentiable-conjugacy-linear-flows`: linear flows are differentiably conjugate only if the matrices are similar.
- {prf:ref}`def-hyperbolic-matrix` and {prf:ref}`prop-stable-and-unstable-subspaces`: hyperbolic matrices, and the stable and the unstable
  subspace.
- {prf:ref}`lem-decreasing-norm-linear-flow` and {prf:ref}`thm-conjugacy-of-linear-sinks`: a norm that decreases along all solutions, and
  the conjugacy of any two sinks.
- {prf:ref}`thm-classification-of-hyperbolic-linear-flows`: the classification of the hyperbolic linear flows.
- {prf:ref}`prop-conjugacy-of-centres` and {prf:ref}`cor-topological-types-of-planar-linear-systems`: centres, and the eight topological
  types in the plane.
- {prf:ref}`ex-damped-oscillator`: the damped oscillator.

**Conventions.** On this page $n\ge1$, and $|x|$ is the Euclidean norm of $x\in\mathbb{R}^n$ or $x\in\mathbb{C}^n$. Eigenvalues of a real
matrix are its eigenvalues in $\mathbb{C}$. Matrices $A,B\in M_n(\mathbb{R})$ are *similar* if $B=PAP^{-1}$ with an invertible matrix
$P\in M_n(\mathbb{R})$. The flow of $A\in M_n(\mathbb{R})$ is the flow $(t,x)\mapsto e^{tA}x$ of the equation $x'=Ax$ on $\mathbb{R}^n$
({prf:ref}`cor-flow-of-an-autonomous-equation` and {prf:ref}`prop-commuting-coefficients-propagator`(1)). Orbits and rest points are those
of {prf:ref}`def-flow-orbit`.

## Normal forms and types

For real numbers $\lambda,\mu,\alpha,\beta$ let

$$
D(\lambda,\mu)=\begin{pmatrix}\lambda&0\\0&\mu\end{pmatrix},\quad N(\lambda)=\begin{pmatrix}\lambda&1\\0&\lambda\end{pmatrix},\quad R(\alpha,\beta)=\begin{pmatrix}\alpha&-\beta\\\beta&\alpha\end{pmatrix}.
$$

:::{prf:proposition} Real normal forms
:label: prop-real-normal-forms-planar

1. Every matrix $A\in M_2(\mathbb{R})$ is similar to exactly one of the matrices $D(\lambda,\mu)$ with $\lambda\le\mu$, $N(\lambda)$, and
   $R(\alpha,\beta)$ with $\beta>0$. The eigenvalues of these matrices are $\lambda$ and $\mu$, only $\lambda$, and
   $\alpha\pm\mathrm{i}\beta$.
1. For all $t\in\mathbb{R}$ we have $e^{tD(\lambda,\mu)}=D(e^{\lambda t},e^{\mu t})$ and

   $$
   e^{tN(\lambda)}=e^{\lambda t}\begin{pmatrix}1&t\\0&1\end{pmatrix},\qquad e^{tR(\alpha,\beta)}=e^{\alpha t}\begin{pmatrix}\cos\beta t&-\sin\beta t\\\sin\beta t&\cos\beta t\end{pmatrix}.
   $$
:::

:::{prf:proof}
(1) The matrix $A$ is similar to the matrix of the map $x\mapsto Ax$ with respect to any basis of $\mathbb{R}^2$. The characteristic
polynomial $\chi$ of $A$ is real and has degree two.

If it has two different real zeros $\lambda<\mu$, then eigenvectors for $\lambda$ and $\mu$ form a basis, and the matrix is
$D(\lambda,\mu)$. Let $\chi$ have only one real zero $\lambda$, so that $\chi=(X-\lambda)^2$. If $A=\lambda$, then $A=D(\lambda,\lambda)$.
Otherwise there is $v\in\mathbb{R}^2$ with $w=(A-\lambda)v\ne0$. Since $(A-\lambda)^2=0$ by {prf:ref}`thm-cayley-hamilton`, we have
$Aw=\lambda w$ and $Av=w+\lambda v$. The vector $v$ is not an eigenvector, so $(w,v)$ is a basis, and the matrix is $N(\lambda)$.

Let $\chi$ have no real zero. Its zeros are $\alpha\pm\mathrm{i}\beta$ with $\beta>0$. Let $u+\mathrm{i}v$ with $u,v\in\mathbb{R}^2$ be an
eigenvector for $\alpha+\mathrm{i}\beta$. Comparison of the real and the imaginary parts gives $Au=\alpha u-\beta v$ and
$Av=\beta u+\alpha v$. If $u$ and $v$ were linearly dependent, then $u+\mathrm{i}v$ would be a complex multiple of a vector in
$\mathbb{R}^2$, and this vector would be an eigenvector for a real eigenvalue. So $(v,u)$ is a basis, and the matrix is $R(\alpha,\beta)$.

Similar matrices have the same eigenvalues. Hence only $D(\lambda,\lambda)$ and $N(\lambda)$ could be similar among different matrices of
the list. But every matrix similar to $D(\lambda,\lambda)$ is equal to it.

(2) In each case let $Y(t)$ be the right-hand side. One checks that $Y'(t)=AY(t)$ and $Y(0)=1$. So $Y(t)=e^{tA}$ by
{prf:ref}`prop-rules-propagator`(3) and {prf:ref}`prop-commuting-coefficients-propagator`(1).
:::

:::{prf:definition} Saddle, node, focus, centre
:label: def-types-of-planar-linear-systems

Let $A\in M_2(\mathbb{R})$ with $\det A\ne0$. The rest point $0$ of $x'=Ax$ is called

- a *saddle* if $A$ has eigenvalues $\lambda<0<\mu$,
- a *node* if $A$ has two different real eigenvalues with the same sign, or only one eigenvalue,
- a *focus* if $A$ has the eigenvalues $\alpha\pm\mathrm{i}\beta$ with real numbers $\alpha,\beta\ne0$,
- a *centre* if $A$ has the eigenvalues $\pm\mathrm{i}\beta$ with a real number $\beta\ne0$.

A node or a focus is *stable* if the real parts of the eigenvalues are negative, and *unstable* if they are positive. If $\det A=0$, the
system is called *degenerate*.
:::

Since $0$ is not an eigenvalue if $\det A\ne0$, exactly one of the four cases holds. The set of the rest points is $\ker A$. It is $\{0\}$
if $\det A\ne0$, and it contains a line in the degenerate case.

:::{prf:theorem} The trace-determinant plane
:label: thm-trace-determinant-plane

Let $A\in M_2(\mathbb{R})$, and let $T=\operatorname{tr}A$ and $d=\det A$. The eigenvalues of $A$ are
$\frac12\bigl(T\pm\sqrt{T^2-4d}\bigr)$.

1. The rest point $0$ of $x'=Ax$ is a saddle if and only if $d<0$, a node if and only if $0<4d\le T^2$, a focus if and only if $4d>T^2>0$,
   and a centre if and only if $T=0<d$. A node or a focus is stable if and only if $T<0$.
1. All solutions of $x'=Ax$ tend to $0$ as $t\to\infty$ if and only if $T<0<d$.
1. All solutions of $x'=Ax$ are bounded on $[0,\infty)$ if and only if $T\le0\le d$ and, in the case $T=d=0$, moreover $A=0$.
:::

:::{prf:proof}
Let $z_1,z_2$ be the zeros of the characteristic polynomial. By {prf:ref}`cor-trace-determinant-eigenvalues` $z_1+z_2=T$ and $z_1z_2=d$,
so the polynomial is $X^2-TX+d$, and the formula follows.

(1) The eigenvalues are real if and only if $T^2\ge4d$. In this case they have different signs if and only if $d<0$, and they have the
same sign if and only if $d>0$, namely the sign of $T$. If $T^2<4d$, the real part of the eigenvalues is $T/2$, and $d>0$.

(2) By (1) both eigenvalues have a negative real part if and only if $T<0<d$. So the claim is
{prf:ref}`thm-growth-of-the-matrix-exponential`(3).

(3) By {prf:ref}`thm-growth-of-the-matrix-exponential`(4) the solutions are bounded if and only if no eigenvalue has a positive real part
and the eigenvalues with the real part $0$ are semisimple. By the formula for the eigenvalues there is one with a positive real part if
and only if $d<0$ or $T>0$. Let $T\le0\le d$. If there are two different eigenvalues, both are semisimple. If there is only one and it has
the real part $0$, then $T=d=0$. In this case the eigenvalue $0$ is semisimple if and only if $\ker A=\mathbb{R}^2$.
:::

By {prf:ref}`thm-liouville-formula-flow` the map $e^{tA}$ multiplies all areas by $e^{tT}$. The discriminant $T^2-4d$ is $0$ on a parabola
in the plane of the points $(T,d)$, which separates the nodes from the foci.

:::{prf:proposition} Shape of the orbits
:label: prop-orbits-near-a-node

Let $A\in M_2(\mathbb{R})$ with $\det A\ne0$, let $x_0\in\mathbb{R}^2$ with $x_0\ne0$, and let $x(t)=e^{tA}x_0$.

1. Let $A$ have real eigenvalues $\lambda<\mu$ with eigenvectors $v$ and $w$, and let $x_0=av+bw$. Then
   $x(t)=ae^{\lambda t}v+be^{\mu t}w$. If $b\ne0$, then $x(t)/|x(t)|$ tends to $\frac b{|b|}\frac w{|w|}$ as $t\to\infty$. If $a\ne0$, it
   tends to $\frac a{|a|}\frac v{|v|}$ as $t\to-\infty$.
1. Let $A$ have only one eigenvalue $\lambda\in\mathbb{R}$. If $A=\lambda$, the orbit of $x_0$ is the open half-line $\{cx_0:c>0\}$. If
   $A\neq\lambda$, let $u=(A-\lambda)x_0$. Then $x(t)=e^{\lambda t}(x_0+tu)$. If $u\ne0$, then $u$ is an eigenvector, and $x(t)/|x(t)|$
   tends to $\pm u/|u|$ as $t\to\pm\infty$. If $u=0$, the orbit of $x_0$ is an open half-line.
1. Let $A$ have the eigenvalues $\alpha\pm\mathrm{i}\beta$ with $\beta>0$. There is an invertible matrix $P\in M_2(\mathbb{R})$ such that
   $Px(t)$ arises from $Px_0$ by a rotation through the angle $\beta t$ and multiplication by $e^{\alpha t}$. If $\alpha\neq0$, then
   $x(t)/|x(t)|$ has no limit as $t\to\pm\infty$. If $\alpha=0$, the solution $x$ is periodic with the least period $2\pi/\beta$, and its
   orbit is the ellipse $\{y\in\mathbb{R}^2:|Py|=|Px_0|\}$.
:::

:::{prf:proof}
(1) The formula holds because $e^{tA}v=e^{\lambda t}v$ and $e^{tA}w=e^{\mu t}w$. If $b\neq0$, then
$e^{-\mu t}x(t)=bw+ae^{(\lambda-\mu)t}v\to bw$ as $t\to\infty$. If $a\ne0$, then $e^{-\lambda t}x(t)\to av$ as $t\to-\infty$.

(2) The first claim is clear. If $A\ne\lambda$, then $A$ is similar to $N(\lambda)$, and {prf:ref}`prop-real-normal-forms-planar`(2) gives
$e^{tA}=e^{\lambda t}(1+t(A-\lambda))$ and $(A-\lambda)u=0$. If $u\ne0$, then $\frac1te^{-\lambda t}x(t)\to u$ as $t\to\pm\infty$, and
$\frac1t$ has the sign of $t$.

(3) Let $PAP^{-1}=R(\alpha,\beta)$. Then $Px(t)=e^{tR(\alpha,\beta)}Px_0$, and the first claim follows from
{prf:ref}`prop-real-normal-forms-planar`(2). If $x(t)/|x(t)|$ had a limit $e$ as $t\to\infty$, then the unit vectors in the direction of
$Px(t)$ would tend to $Pe/|Pe|$, but they turn with the constant speed $\beta\neq0$. The same holds for $t\to-\infty$. If $\alpha=0$, then
$Px(t)$ runs through the circle of radius $|Px_0|$ about $0$, and it returns to $Px_0$ for the first time after $t=2\pi/\beta$.
:::

Let $0$ be a stable node with the eigenvalues $\lambda<\mu<0$. By (1) every orbit outside the line $\mathbb{R}v$ is tangent at $0$ to the
line $\mathbb{R}w$ of the eigenvalue that is closer to $0$. For a saddle $\lambda<0<\mu$ the solutions on the line $\mathbb{R}v$ tend to
$0$ as $t\to\infty$, those on $\mathbb{R}w$ tend to $0$ as $t\to-\infty$, and all others are unbounded in both directions of time, with
the asymptotic directions $\mathbb{R}w$ and $\mathbb{R}v$.

## Conjugacy and equivalence

:::{prf:definition} Topological equivalence, differentiable conjugacy
:label: def-equivalence-of-flows

Let $\varphi$ and $\psi$ be flows of $\mathbb{R}$ on topological spaces $X$ and $Y$.

1. A *topological equivalence* from $\varphi$ to $\psi$ is a homeomorphism $h\colon X\to Y$ such that for every $x\in X$ there is an
   increasing bijection $\sigma_x\colon\mathbb{R}\to\mathbb{R}$ with

   $$
   h(\varphi_t(x))=\psi_{\sigma_x(t)}(h(x))\qquad\text{for all }t\in\mathbb{R}.
   $$

   If there is one, then $\varphi$ and $\psi$ are *topologically equivalent*. The conjugacies of {prf:ref}`def-semiconjugacy-of-flows` are
   the topological equivalences for which $\sigma_x(t)=t$ is possible for all $x$.
1. Let $X=Y=\mathbb{R}^n$. The flows $\varphi$ and $\psi$ are *differentiably conjugate* if there is a conjugacy $h$ from $\varphi$ to
   $\psi$ such that $h$ and $h^{-1}$ are of class $C^1$, and *linearly conjugate* if there is a conjugacy that is a linear map.
:::

A topological equivalence $h$ maps the orbits of $\varphi$ onto the orbits of $\psi$ and preserves the direction of time. Inverse maps and
composites of topological equivalences are topological equivalences. If $x$ is a rest point of $\varphi$, then $\psi_s(h(x))=h(x)$ for all
$s$, because $\sigma_x$ is surjective. If $\varphi_p(x)=x$ with $p>0$, then $\psi_{\sigma_x(p)}(h(x))=\psi_{\sigma_x(0)}(h(x))$ and
$\sigma_x(p)>\sigma_x(0)$. So $h$ maps rest points to rest points and periodic points to periodic points, and so does $h^{-1}$. If
$x_\infty=\lim_{t\to\infty}\varphi_t(x)$ exists, then $\psi_t(h(x))\to h(x_\infty)$ as $t\to\infty$.

:::{prf:theorem} Differentiable conjugacy of linear flows
:label: thm-differentiable-conjugacy-linear-flows

For $A,B\in M_n(\mathbb{R})$ the following are equivalent.

1. The matrices $A$ and $B$ are similar.
1. The flows of $A$ and $B$ are linearly conjugate.
1. The flows of $A$ and $B$ are differentiably conjugate.
1. There is a conjugacy $h\colon\mathbb{R}^n\to\mathbb{R}^n$ from the flow of $A$ to the flow of $B$ that is differentiable at $0$ with an
   invertible derivative.
:::

:::{prf:proof}
If $B=PAP^{-1}$, then $e^{tB}=Pe^{tA}P^{-1}$, and $x\mapsto Px$ is a conjugacy. So (1) implies (2). A linear bijection of $\mathbb{R}^n$
and its inverse are of class $C^1$, so (2) implies (3). If $h$ and $h^{-1}$ are of class $C^1$, the chain rule shows that $Dh(0)$ is
invertible. So (3) implies (4).

Let $h$ be as in (4), let $p=h(0)$, and let $P=Dh(0)$. Since $0$ is a rest point, $e^{tB}p=p$ for all $t$. Let $v\in\mathbb{R}^n$ and
$t\in\mathbb{R}$. For $\varepsilon\ne0$ we have

$$
\frac{h(\varepsilon e^{tA}v)-p}\varepsilon=\frac{e^{tB}h(\varepsilon v)-p}\varepsilon=e^{tB}\,\frac{h(\varepsilon v)-p}\varepsilon .
$$

For $\varepsilon\to0$ this gives $Pe^{tA}v=e^{tB}Pv$. So $Pe^{tA}=e^{tB}P$ for all $t$, and the derivative at $t=0$ is $PA=BP$. Since $P$
is invertible, (1) holds.
:::

The derivative in (4) must be invertible. The map $h(x)=x^3$ is a conjugacy from the flow of $x'=x$ to the flow of $x'=3x$ on
$\mathbb{R}$, and it is of class $C^\infty$, but its inverse is not differentiable at $0$.

## Hyperbolic linear flows

:::{prf:definition} Hyperbolic matrix, stable subspace
:label: def-hyperbolic-matrix

Let $A\in M_n(\mathbb{R})$. The *stable subspace* and the *unstable subspace* of $A$ are the linear subspaces

$$
\begin{aligned}
E^s(A)&=\{x\in\mathbb{R}^n:e^{tA}x\to0\text{ as }t\to\infty\},\\
E^u(A)&=\{x\in\mathbb{R}^n:e^{tA}x\to0\text{ as }t\to-\infty\}.
\end{aligned}
$$

The matrix $A$ and its flow are called *hyperbolic* if no eigenvalue of $A$ has the real part $0$. The matrix $A$ is a *sink* if all its
eigenvalues have a negative real part, and a *source* if all of them have a positive real part.
:::

:::{prf:proposition} Stable and unstable subspaces
:label: prop-stable-and-unstable-subspaces

Let $A\in M_n(\mathbb{R})$. We count the eigenvalues of $A$ with their multiplicities as zeros of the characteristic polynomial.

1. The subspaces $E^s(A)$ and $E^u(A)$ are invariant under $A$. We have $E^s(A)\cap E^u(A)=\{0\}$. The dimension of $E^s(A)$ is the number
   of the eigenvalues with a negative real part, and the dimension of $E^u(A)$ is the number of those with a positive real part.
1. We have $\mathbb{R}^n=E^s(A)\oplus E^u(A)$ if and only if $A$ is hyperbolic.
1. The restriction of $x\mapsto Ax$ to $E^s(A)$ has only eigenvalues with a negative real part, and the restriction to $E^u(A)$ has only
   eigenvalues with a positive real part.
:::

:::{prf:proof}
(1) If $e^{tA}x\to0$, then $e^{tA}Ax=Ae^{tA}x\to0$. So the subspaces are invariant. Let $V$ be the sum of the generalised eigenspaces
$G_\lambda(A)\subseteq\mathbb{C}^n$ with $\operatorname{Re}\lambda<0$. By {prf:ref}`thm-growth-of-the-matrix-exponential`(2) it is the set
of all $z\in\mathbb{C}^n$ with $e^{tA}z\to0$ as $t\to\infty$. Since $A$ is real, a vector $x+\mathrm{i}y$ with $x,y\in\mathbb{R}^n$ lies
in $V$ if and only if $x,y\in E^s(A)$. Hence a basis of the real vector space $E^s(A)$ is a basis of the complex vector space $V$. By
{prf:ref}`prop-generalised-eigenspaces` the dimension of $V$ is the number of the eigenvalues with a negative real part. The claim for
$E^u(A)=E^s(-A)$ follows. A vector in $E^s(A)\cap E^u(A)$ lies in the sum of the spaces $G_\lambda(A)$ with $\operatorname{Re}\lambda<0$
and in the sum of those with $\operatorname{Re}\lambda>0$. So it is $0$, because $\mathbb{C}^n$ is the direct sum of all generalised
eigenspaces ({prf:ref}`thm-form-of-the-matrix-exponential`).

(2) By (1) the dimension of $E^s(A)\oplus E^u(A)$ is the number of the eigenvalues with a real part different from $0$. It is $n$ if and
only if $A$ is hyperbolic.

(3) An eigenvalue of the restriction to $E^s(A)$ has an eigenvector $z\ne0$ in $V$, for the eigenvalue $\lambda$. Then
$e^{\lambda t}z=e^{tA}z\to0$ as $t\to\infty$, so $\operatorname{Re}\lambda<0$. The second claim is the first one for $-A$.
:::

:::{prf:lemma} A norm that decreases along the solutions
:label: lem-decreasing-norm-linear-flow

Let $A\in M_n(\mathbb{R})$ be a sink. Then

$$
|x|_A=\Bigl(\int_0^\infty|e^{sA}x|^2\,ds\Bigr)^{1/2}\qquad(x\in\mathbb{R}^n)
$$

is a norm on $\mathbb{R}^n$ that comes from an inner product.

1. There is $m>0$ with $|e^{tA}x|_A\le e^{-mt}|x|_A$ for all $x\in\mathbb{R}^n$ and $t\ge0$.
1. For $x\ne0$ there is exactly one $\tau_A(x)\in\mathbb{R}$ with $|e^{\tau_A(x)A}x|_A=1$. We have $\tau_A(e^{tA}x)=\tau_A(x)-t$ for all
   $t\in\mathbb{R}$.
1. The function $\tau_A\colon\mathbb{R}^n\setminus\{0\}\to\mathbb{R}$ is continuous, and $\tau_A(x)\to-\infty$ as $x\to0$.
:::

:::{prf:proof}
By {prf:ref}`thm-growth-of-the-matrix-exponential`(3) there are $C\ge1$ and $c>0$ with $|e^{sA}x|\le Ce^{-cs}|x|$ for $s\ge0$. So the
integral exists, and $|x|_A^2\le M|x|^2$ with $M=C^2/(2c)$. The formula
$\langle x,y\rangle_A=\int_0^\infty\langle e^{sA}x,e^{sA}y\rangle\,ds$ defines an inner product, because the integrand for $x=y\ne0$ is
positive. Its norm is $|x|_A$.

(1) Let $x\ne0$ and $u(t)=|e^{tA}x|_A^2=\int_t^\infty|e^{sA}x|^2\,ds$ for $t\in\mathbb{R}$. Then

$$
u'(t)=-|e^{tA}x|^2\le-2m\,u(t)\qquad\text{with }m=\tfrac1{2M},
$$

so $t\mapsto e^{2mt}u(t)$ is decreasing. This gives $u(t)\le e^{-2mt}u(0)$ for $t\ge0$ and $u(t)\ge e^{2m|t|}u(0)$ for $t\le0$.

(2) The function $u$ is strictly decreasing, because $u'<0$. By the two inequalities it tends to $0$ as $t\to\infty$ and to $\infty$ as
$t\to-\infty$. So it takes the value $1$ exactly once, at $\tau_A(x)$. The formula for $\tau_A(e^{tA}x)$ follows from
$e^{(\tau-t)A}e^{tA}x=e^{\tau A}x$.

(3) Let $x_0\ne0$, $\tau_0=\tau_A(x_0)$, and $\eta>0$. Then $|e^{(\tau_0-\eta)A}x_0|_A>1>|e^{(\tau_0+\eta)A}x_0|_A$. Since all norms on
$\mathbb{R}^n$ are equivalent, these inequalities also hold for all $x$ in a neighbourhood of $x_0$, and then $|\tau_A(x)-\tau_0|<\eta$.
Let $r\in\mathbb{R}$. For all $x\neq0$ in a neighbourhood of $0$ we have $|e^{rA}x|_A<1$, and so $\tau_A(x)<r$.
:::

:::{prf:theorem} Conjugacy of sinks
:label: thm-conjugacy-of-linear-sinks

Let $A,B\in M_n(\mathbb{R})$ be sinks. The flows of $A$ and $B$ are conjugate. With the notation of
{prf:ref}`lem-decreasing-norm-linear-flow`, a conjugacy $h\colon\mathbb{R}^n\to\mathbb{R}^n$ is given by $h(0)=0$ and

$$
h(x)=e^{-\tau_A(x)B}k\bigl(e^{\tau_A(x)A}x\bigr)\quad\text{for }x\ne0,\qquad\text{where }k(y)=\frac y{|y|_B}\text{ for }y\neq0.
$$
:::

:::{prf:proof}
Let $S_A$ and $S_B$ be the unit spheres of the norms $|\cdot|_A$ and $|\cdot|_B$. The map $k\colon S_A\to S_B$ is a homeomorphism with the
inverse map $y\mapsto y/|y|_A$. For $x\neq0$ the point $e^{\tau_A(x)A}x$ lies in $S_A$, so $h(x)$ is defined, and $h$ is continuous on
$\mathbb{R}^n\setminus\{0\}$.

Let $x\ne0$ and $t\in\mathbb{R}$. Since $\tau_A(e^{tA}x)=\tau_A(x)-t$,

$$
h(e^{tA}x)=e^{(t-\tau_A(x))B}k\bigl(e^{(\tau_A(x)-t)A}e^{tA}x\bigr)=e^{tB}h(x).
$$

This also holds for $x=0$. Moreover $e^{\tau_A(x)B}h(x)\in S_B$, that is, $\tau_B(h(x))=\tau_A(x)$. So the map $g$ with $g(0)=0$ and
$g(y)=e^{-\tau_B(y)A}k^{-1}(e^{\tau_B(y)B}y)$ satisfies $g(h(x))=x$. In the same way $h(g(y))=y$. So $h$ is bijective, and $h^{-1}=g$ is
given by a formula of the same kind.

It remains to show that $h$ is continuous at $0$; the same argument applies to $g$. Let $x\to0$. Then $\tau=\tau_A(x)\to-\infty$. If
$\tau<0$, then $h(x)=e^{-\tau B}y$ with $y\in S_B$ and $-\tau>0$. By {prf:ref}`lem-decreasing-norm-linear-flow`(1) for $B$ we have
$|h(x)|_B\le e^{-m|\tau|}$, and this tends to $0$.
:::

:::{prf:theorem} Classification of hyperbolic linear flows
:label: thm-classification-of-hyperbolic-linear-flows

Let $A,B\in M_n(\mathbb{R})$ be hyperbolic. The following are equivalent.

1. The flows of $A$ and $B$ are conjugate.
1. The flows of $A$ and $B$ are topologically equivalent.
1. The dimensions of $E^s(A)$ and $E^s(B)$ are equal, that is, $A$ and $B$ have the same number of eigenvalues with a negative real part,
   counted with multiplicity.
:::

:::{prf:proof}
Clearly (1) implies (2). Let $h$ be a topological equivalence from the flow of $A$ to the flow of $B$. Since $0$ is the only rest point of
either flow, $h(0)=0$. As was shown after {prf:ref}`def-equivalence-of-flows`, $h$ maps $E^s(A)$ into $E^s(B)$, and $h^{-1}$ maps $E^s(B)$
into $E^s(A)$. Let $k$ and $l$ be the dimensions of these spaces. We have obtained a homeomorphism from $\mathbb{R}^k$ onto $\mathbb{R}^l$
with the value $0$ at $0$. If one of the numbers $k$ and $l$ is $0$, then so is the other. Let $k,l\ge1$. Then
$\mathbb{R}^k\setminus\{0\}$ and $\mathbb{R}^l\setminus\{0\}$ are homeomorphic. The map $x\mapsto x/|x|$ is a homotopy equivalence from
$\mathbb{R}^k\setminus\{0\}$ to the unit sphere $S^{k-1}$, so $S^{k-1}$ and $S^{l-1}$ are homotopy equivalent. By
{prf:ref}`prop-homology-spheres`(2) $k=l$. So (2) implies (3).

Let $k=\dim E^s(A)=\dim E^s(B)$. Then $\dim E^u(A)=\dim E^u(B)=n-k$ by {prf:ref}`prop-stable-and-unstable-subspaces`. With bases of these
spaces the restrictions of $A$ and $B$ to the stable subspaces are given by matrices $A_s,B_s\in M_k(\mathbb{R})$ that are sinks, and the
restrictions to the unstable subspaces by matrices $A_u,B_u\in M_{n-k}(\mathbb{R})$ that are sources. By
{prf:ref}`thm-conjugacy-of-linear-sinks` there are a conjugacy $h_s\colon\mathbb{R}^k\to\mathbb{R}^k$ from the flow of $A_s$ to that of
$B_s$ and a conjugacy $h_u$ from the flow of $-A_u$ to that of $-B_u$. The map $h_u$ is also a conjugacy from the flow of $A_u$ to that of
$B_u$, because $e^{tA_u}=e^{-t(-A_u)}$. If one of the dimensions is $0$, the corresponding map is omitted. The flow of $A$ on
$\mathbb{R}^n=E^s(A)\oplus E^u(A)$ is the product of the flows of $A_s$ and $A_u$, and the same holds for $B$. So
$(y,z)\mapsto(h_s(y),h_u(z))$ gives a conjugacy from the flow of $A$ to the flow of $B$, and (3) implies (1).
:::

So there are exactly $n+1$ classes of hyperbolic linear flows on $\mathbb{R}^n$ up to conjugacy, and three in the plane: the sinks, which
are the stable nodes and the stable foci, the saddles, and the sources.

## Centres and degenerate systems

:::{prf:proposition} Conjugacy of centres
:label: prop-conjugacy-of-centres

Let $A,B\in M_2(\mathbb{R})$ have the eigenvalues $\pm\mathrm{i}\beta$ and $\pm\mathrm{i}\gamma$ with $\beta,\gamma>0$.

1. The flows of $A$ and $B$ are topologically equivalent by a linear map.
1. They are conjugate if and only if $\beta=\gamma$, and then they are linearly conjugate.
:::

:::{prf:proof}
By {prf:ref}`prop-real-normal-forms-planar` the matrices are similar to $\beta J$ and $\gamma J$ with $J=R(0,1)$. By
{prf:ref}`thm-differentiable-conjugacy-linear-flows` we can suppose that $A=\beta J$ and $B=\gamma J$. Then
$e^{tA}x=e^{(\beta t/\gamma)B}x$, so the identity map is a topological equivalence with $\sigma_x(t)=\beta t/\gamma$. This shows (1), and
the flows are equal if $\beta=\gamma$. By {prf:ref}`prop-orbits-near-a-node`(3) every solution of $x'=Ax$ except $0$ has the least period
$2\pi/\beta$. A conjugacy preserves the least periods, so $\beta=\gamma$ if the flows are conjugate.
:::

:::{prf:corollary} Topological types of planar linear systems
:label: cor-topological-types-of-planar-linear-systems

The flows of two matrices in $M_2(\mathbb{R})$ are topologically equivalent if and only if both matrices lie in the same one of the
following eight classes, where $T$ is the trace and $d$ is the determinant.

1. The sinks, with $T<0<d$; the sources, with $T,d>0$; the saddles, with $d<0$; and the centres, with $T=0<d$.
1. The matrices with $d=0>T$; the matrices with $d=0<T$; and the matrices $A\ne0$ with $d=T=0$.
1. The matrix $0$.
:::

:::{prf:proof}
*Matrices in one class.* For the four classes in (1) this is {prf:ref}`thm-classification-of-hyperbolic-linear-flows` and
{prf:ref}`prop-conjugacy-of-centres`. A matrix with $d=0>T$ is similar to $D(T,0)$. {prf:ref}`thm-conjugacy-of-linear-sinks` for $n=1$
gives a conjugacy $h_1$ from the flow of $x'=Tx$ to the flow of $x'=-x$ on $\mathbb{R}$. So $(x_1,x_2)\mapsto(h_1(x_1),x_2)$ is a
conjugacy from the flow of $D(T,0)$ to the flow of $D(-1,0)$. For $d=0<T$ the same holds with the time reversed. A matrix $A\ne0$ with
$d=T=0$ has only the eigenvalue $0$, and it is similar to $N(0)$.

*Matrices in different classes.* A topological equivalence maps the set of the rest points of one flow homeomorphically onto that of the
other. This set is a point in (1), a line in (2), and the plane in (3). These are not homeomorphic: a line without a point is not
connected, but a plane without a point is.

In (1) only the centres have periodic solutions that are not constant. The other three classes are different by
{prf:ref}`thm-classification-of-hyperbolic-linear-flows`. In (2) the solutions of $x'=D(T,0)x$ are $(e^{Tt}a,b)$. If $T<0$, all solutions
have a limit as $t\to\infty$. If $T>0$, all solutions have a limit as $t\to-\infty$, and the solutions with $a\ne0$ have none as
$t\to\infty$. The solutions $(a+tb,b)$ of $x'=N(0)x$ with $b\ne0$ have no limit in either direction. Topological equivalences preserve
these properties.
:::

:::{prf:example} The damped oscillator
:label: ex-damped-oscillator

Let $\omega>0$ and $\delta\ge0$. The equation $q''+2\delta q'+\omega^2q=0$ describes a spring with a friction force that is proportional
to the velocity. For $x=(q,q')$ it is the system $x'=Ax$ with

$$
A=\begin{pmatrix}0&1\\-\omega^2&-2\delta\end{pmatrix},\qquad\operatorname{tr}A=-2\delta,\qquad\det A=\omega^2 .
$$

1. The rest point $0$ is a centre for $\delta=0$, a stable focus for $0<\delta<\omega$ (*underdamped* case), and a stable node for
   $\delta\ge\omega$. For $\delta=\omega$ (*critically damped* case) $A$ is similar to $N(-\omega)$. For $\delta>\omega$ (*overdamped*
   case) the eigenvalues are $-\delta\pm\sqrt{\delta^2-\omega^2}$.
1. For fixed $\omega$ the largest real part of an eigenvalue is $-\delta$ for $\delta\le\omega$ and $-\delta+\sqrt{\delta^2-\omega^2}$ for
   $\delta\ge\omega$. It is least for $\delta=\omega$.
1. The flows for all pairs $(\omega,\delta)$ with $\delta>0$ are conjugate. The flows for two different pairs are never differentiably
   conjugate.
:::

:::{prf:proof}
(1) The discriminant is $T^2-4d=4(\delta^2-\omega^2)$, so the claims follow from {prf:ref}`thm-trace-determinant-plane`. For
$\delta=\omega$ the matrix $A$ is not a multiple of $1$, so it is similar to $N(-\omega)$.

(2) The formulas follow from (1). For $\delta>\omega$ we have
$-\delta+\sqrt{\delta^2-\omega^2}=-\omega^2/(\delta+\sqrt{\delta^2-\omega^2})>-\omega$, and for $\delta<\omega$ we have $-\delta>-\omega$.

(3) For $\delta>0$ all matrices are sinks. The trace and the determinant determine $\delta$ and $\omega$, and they are equal for similar
matrices.
:::

For fixed $\omega$ and $\delta$ from $0$ to $\infty$ the point $(\operatorname{tr}A,\det A)$ runs through a horizontal half-line in the
plane of {prf:ref}`thm-trace-determinant-plane`. It starts at a centre, passes through the foci, meets the parabola $T^2=4d$ for
$\delta=\omega$, and stays in the region of the nodes.

% history

The normal forms, the phase portraits, and the plane of the trace and the determinant are presented here as in the textbook of Hirsch,
Smale, and Devaney (Chapters 3 and 4 of {cite}`HirschSmaleDevaney2004`). They speak of spiral sinks and spiral sources, where Khalil, and
also Ahmad and Ambrosetti, say stable and unstable focus (Section 2.1 of {cite}`Khalil2002`; Section 12.3 of {cite}`AhmadAmbrosetti2015`).
Teschl discusses the three cases of damping for an electric circuit with a resistor, an inductor, and a capacitor (Section 3.3 of
{cite}`Teschl2012`). His book is cited in the preliminary version that he has posted.

Hirsch, Smale, and Devaney also prove that hyperbolic systems in the plane are conjugate if and only if they have the same number of
eigenvalues with a negative real part, and they note that a differentiable conjugacy would be too strict for such a classification. They
leave the systems that are not hyperbolic as exercises (Section 4.2 and Chapter 4, Exercises 6 to 9 of {cite}`HirschSmaleDevaney2004`).
Fisher and Hasselblatt construct the conjugacy of two sinks in every dimension, with the time at which an orbit crosses the unit sphere of
a suitable norm, and they obtain the conjugacy of hyperbolic linear flows with stable subspaces of the same dimension (Proposition 1.4.5
and Theorem 1.4.7 of {cite}`FisherHasselblatt2019`). The proofs on this page follow this method, with a norm that comes from an inner
product.

% formalisation-note

For matrices of size two Mathlib has the characteristic polynomial and the discriminant $T^2-4d$, in the files
`LinearAlgebra/Matrix/Charpoly/Coeff.lean` and `LinearAlgebra/Matrix/Charpoly/Disc.lean`. In the file
`LinearAlgebra/Matrix/GeneralLinearGroup/FinTwo.lean` by David Loeffler the words hyperbolic, parabolic, and elliptic refer to the sign of
the discriminant, and not to the real parts of the eigenvalues. The stable and the unstable subspace, their dimensions, and the
decomposition of the space for a hyperbolic matrix are formalised in Tau Ceti by the Tau Ceti contributors. The files are
`Analysis/ODE/Linear.lean` and `Analysis/ODE/ExponentialDichotomy/StableSubspace.lean`. That two matrices are similar if and only if their
flows are linearly conjugate follows from a theorem in `Analysis/Normed/Algebra/MatrixExponential.lean`. The classification of linear flows
up to conjugacy by homeomorphisms was not found there.
