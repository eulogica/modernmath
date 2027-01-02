(sec-canonical-transformations)=
# Canonical transformations

A canonical transformation is a change of positions and momenta that carries Hamilton's equations for every function $H$ to Hamilton's
equations for the same function in the new variables. For example, $(q,p)\mapsto(p,-q)$ is canonical, and so is a rotation of the plane of
the pairs $(q,p)$. The map $(q,p)\mapsto(q,2p)$ is not canonical, because it doubles the area in this plane.

Whether a transformation is canonical can be seen from its derivatives: they have to be symplectic matrices. The maps by which a
Hamiltonian system moves the points of the phase space are of this kind. Conversely, a suitable canonical transformation makes the
equations of a system trivial, and to find it one has to solve one partial differential equation, the Hamilton–Jacobi equation.

This page contains the following statements.

* {prf:ref}`def-hamiltonian-matrix` and {prf:ref}`prop-hamiltonian-matrices`: Hamiltonian matrices, and the eigenvalues of Hamiltonian and
  symplectic matrices.
* {prf:ref}`def-canonical-transformation` and {prf:ref}`thm-criteria-for-canonical-transformations`: canonical transformations, and
  criteria by Poisson brackets and by the Lie condition.
* {prf:ref}`thm-transformation-of-hamiltons-equations` and {prf:ref}`thm-time-dependent-canonical-transformations`: the transformation of
  Hamilton's equations, also for transformations that depend on the time.
* {prf:ref}`thm-hamiltonian-flows-are-canonical`: the flow of a Hamiltonian system consists of canonical transformations, and the converse.
* {prf:ref}`thm-poincare-cartan-integral-invariant`: the Poincaré–Cartan integral invariant.
* {prf:ref}`thm-generating-functions`: generating functions.
* {prf:ref}`thm-hamilton-principal-function` and {prf:ref}`thm-jacobi-complete-solutions`: Hamilton's principal function, and the solution
  of Hamilton's equations by the Hamilton–Jacobi equation.
* {prf:ref}`ex-canonical-transformations` and {prf:ref}`ex-oscillator-by-hamilton-jacobi`: point transformations, polar coordinates,
  rotating coordinates, and the harmonic oscillator.

**Conventions.** The notation is that of [](#sec-hamiltonian-systems). So $n\ge1$, the points of $\mathbb{R}^{2n}$ are written $z=(q,p)$,
the matrix $J=J_n$ satisfies $J^{\mathsf T}=-J=J^{-1}$, and $\Omega(u,v)=u^{\mathsf T}Jv$ is the standard symplectic form. The Hamiltonian
vector field is $X_H=J\nabla H$, and $\{F,G\}=\langle\nabla F,J\nabla G\rangle$ is the Poisson bracket. These two formulas are also used
for functions that are only differentiable. The symplectic group $\operatorname{Sp}_{2n}(\mathbb{R})$ consists of the matrices $M$ with
$M^{\mathsf T}JM=J$ ({prf:ref}`def-classical-groups`). The derivative of a map $\Psi$ between open subsets of $\mathbb{R}^{2n}$ is written
as a matrix $D\Psi(z)$. One-forms, paths, and integrals along paths are those of {prf:ref}`def-curve-integral`. In particular
$p\cdot dq=\sum_{i=1}^np_i\,dq_i$ is the one-form on $\mathbb{R}^{2n}$ whose value at $(q,p)$ maps $(a,b)$ to $\langle p,a\rangle$.

(sec-hamiltonian-and-symplectic-matrices)=
## Hamiltonian and symplectic matrices

:::{prf:definition} Hamiltonian matrix
:label: def-hamiltonian-matrix

A matrix $A\in M_{2n}(\mathbb{R})$ is *Hamiltonian* if the matrix $JA$ is symmetric, that is, if $A^{\mathsf T}J+JA=0$.
:::

The two conditions agree, because $(JA)^{\mathsf T}=A^{\mathsf T}J^{\mathsf T}=-A^{\mathsf T}J$. If $H$ is a Hamiltonian, then the
derivative $D_zX_H=J\nabla^2H$ is a Hamiltonian matrix at every point, since $J\cdot J\nabla^2H=-\nabla^2H$ is symmetric. In particular the
linear system $z'=Az$ with a Hamiltonian matrix $A$ is the Hamiltonian system of the quadratic form $H(z)=-\frac12\langle z,JAz\rangle$.

:::{prf:proposition} Hamiltonian matrices
:label: prop-hamiltonian-matrices

1. A matrix $A\in M_{2n}(\mathbb{R})$ is Hamiltonian if and only if $A=JS$ for a symmetric matrix $S$, and if and only if

   $$
   A=\begin{pmatrix}a&b\\c&-a^{\mathsf T}\end{pmatrix}\qquad\text{with }a,b,c\in M_n(\mathbb{R}),\ b=b^{\mathsf T},\ c=c^{\mathsf T}.
   $$

   The Hamiltonian matrices form a real vector space of dimension $n(2n+1)$, and if $A$ and $B$ are Hamiltonian, then so is $AB-BA$.
1. Let $I$ be an interval, let $A,M\colon I\to M_{2n}(\mathbb{R})$ be continuous with $M'=AM$, and let $M(s)$ be symplectic for some
   $s\in I$. Then $M(t)$ is symplectic for all $t\in I$ if and only if $A(t)$ is Hamiltonian for all $t\in I$. In particular
   $A\in M_{2n}(\mathbb{R})$ is Hamiltonian if and only if $e^{tA}$ is symplectic for all $t\in\mathbb{R}$.
1. Let $\chi$ be the characteristic polynomial of a Hamiltonian matrix. Then $\chi(-\lambda)=\chi(\lambda)$. So if $\lambda$ is a complex
   eigenvalue, then $-\lambda$, $\bar\lambda$, and $-\bar\lambda$ are eigenvalues with the same algebraic multiplicity. The characteristic
   polynomial of a symplectic matrix satisfies $\chi(\lambda)=\lambda^{2n}\chi(1/\lambda)$ for $\lambda\ne0$. So if $\lambda$ is a complex
   eigenvalue, then $1/\lambda$, $\bar\lambda$, and $1/\bar\lambda$ are eigenvalues with the same algebraic multiplicity.
1. Let $A$ be Hamiltonian. The equilibrium $0$ of $z'=Az$ is stable if and only if all eigenvalues of $A$ have the real part $0$ and $A$ is
   diagonalisable over $\mathbb{C}$.
:::

:::{prf:proof}
(1) We have $A=JS$ for the matrix $S=-JA$, which is symmetric if and only if $A$ is Hamiltonian. A symmetric matrix with the blocks
$s_{11}$, $s_{12}$, $s_{12}^{\mathsf T}$, and $s_{22}$ gives

$$
JS=\begin{pmatrix}s_{12}^{\mathsf T}&s_{22}\\-s_{11}&-s_{12}\end{pmatrix},
$$

and this is the general form of the matrices in the claim. The symmetric matrices in $M_{2n}(\mathbb{R})$ form a space of dimension
$\frac{2n(2n+1)}2$. If $A^{\mathsf T}J=-JA$ and $B^{\mathsf T}J=-JB$, then

$$
(AB-BA)^{\mathsf T}J=B^{\mathsf T}A^{\mathsf T}J-A^{\mathsf T}B^{\mathsf T}J=-B^{\mathsf T}JA+A^{\mathsf T}JB,
$$

and this is $JBA-JAB=-J(AB-BA)$.

(2) The derivative of $M^{\mathsf T}JM$ is $M^{\mathsf T}(A^{\mathsf T}J+JA)M$, and $M^{\mathsf T}JM=J$ at $s$. If all $A(t)$ are
Hamiltonian, then $M^{\mathsf T}JM$ is constant. Conversely let all $M(t)$ be symplectic. Then the derivative is $0$, and since the
matrices $M(t)$ are invertible, $A^{\mathsf T}J+JA=0$ on $I$. For the last claim let $A$ be constant and $M(t)=e^{tA}$.

(3) For a Hamiltonian matrix $J^{-1}A^{\mathsf T}J=-A$. Since $A$ and $A^{\mathsf T}$ have the same characteristic polynomial, so have $A$
and $-A$, and

$$
\chi(\lambda)=\det(\lambda+A)=(-1)^{2n}\det(-\lambda-A)=\chi(-\lambda) .
$$

The coefficients of $\chi$ are real, which gives the claim about $\bar\lambda$. For a symplectic matrix $M$ we have
$M^{-1}=J^{-1}M^{\mathsf T}J$. So $M$ and $M^{-1}$ have the same characteristic polynomial. Since $\det M=1$ by
{prf:ref}`thm-determinant-of-symplectic-matrices`, for $\lambda\ne0$

$$
\chi(\lambda)=\det(\lambda-M^{-1})=\det(\lambda M-1)=\lambda^{2n}\det(M-\lambda^{-1})=\lambda^{2n}\chi(1/\lambda) .
$$

The number $0$ is not an eigenvalue of $M$. So the multiplicities of $\lambda$ and $1/\lambda$ as zeros of $\chi$ agree.

(4) By {prf:ref}`prop-stability-of-linear-systems`(1) the equilibrium is stable if and only if no eigenvalue has a positive real part and
the geometric and the algebraic multiplicity agree for every eigenvalue with the real part $0$. By (3) the first condition says that all
eigenvalues have the real part $0$, and then the second one says that $A$ is diagonalisable over $\mathbb{C}$.
:::

For $n=1$ a real matrix is Hamiltonian if and only if its trace is $0$, and it is symplectic if and only if its determinant is $1$. So the
equilibria of a linear Hamiltonian system in the plane with an invertible matrix are saddles and centres.

(sec-canonical-transformations-and-criteria)=
## Canonical transformations

:::{prf:definition} Canonical transformation
:label: def-canonical-transformation

Let $U\subseteq\mathbb{R}^{2n}$ be open. A map $\Psi\colon U\to\mathbb{R}^{2n}$ of class $C^1$ is *symplectic* if
$D\Psi(z)\in\operatorname{Sp}_{2n}(\mathbb{R})$ for all $z\in U$. A *canonical transformation* is an injective symplectic map.
:::

Symplectic matrices have the determinant $1$ ({prf:ref}`thm-determinant-of-symplectic-matrices`). So a canonical transformation $\Psi$ is a
bijection from $U$ onto an open set $\Psi(U)$, its inverse map is of class $C^1$ ({prf:ref}`cor-diffeomorphisms`), and it preserves the
Lebesgue measure. Since the symplectic matrices form a group, inverse maps and compositions of canonical transformations are canonical. For
$n=1$ the canonical transformations are the injective maps of class $C^1$ that preserve area and orientation.

:::{prf:theorem} Criteria for canonical transformations
:label: thm-criteria-for-canonical-transformations

Let $U\subseteq\mathbb{R}^{2n}$ be open, and let $\Psi=(Q,P)\colon U\to\mathbb{R}^{2n}$ be a map of class $C^1$ with the components
$Q_1,\dots,Q_n,P_1,\dots,P_n$. The following are equivalent.

- (a) The map $\Psi$ is symplectic, that is, $\Omega(D\Psi(z)u,D\Psi(z)v)=\Omega(u,v)$ for all $z\in U$ and $u,v\in\mathbb{R}^{2n}$, where
  $\Omega(u,v)=u^{\mathsf T}Jv$.
- (b) We have $\{F\circ\Psi,G\circ\Psi\}=\{F,G\}\circ\Psi$ on $U$ for all differentiable functions $F,G\colon\mathbb{R}^{2n}\to\mathbb{R}$.
- (c) We have $\{Q_i,Q_j\}=\{P_i,P_j\}=0$ and $\{Q_i,P_j\}=\delta_{ij}$ on $U$ for all $i$ and $j$.

If $\Psi$ is of class $C^2$, then they are also equivalent to each of the following conditions.

- (d) (Lie condition) The one-form

   $$
   p\cdot dq-P\cdot dQ=\sum_{i=1}^np_i\,dq_i-\sum_{i=1}^nP_i\,dQ_i
   $$

   is closed, that is, every point of $U$ has a neighbourhood on which it is the derivative of a function of class $C^2$.
- (e) We have $\int_\gamma p\cdot dq=\int_{\Psi\circ\gamma}p\cdot dq$ for every closed path $\gamma$ in a ball contained in $U$.
:::

:::{prf:proof}
Let $z\in U$ and $M=D\Psi(z)$. The equation in (a) is $u^{\mathsf T}M^{\mathsf T}JMv=u^{\mathsf T}Jv$, and it holds for all $u$ and $v$ if
and only if $M$ is symplectic.

For functions $F$ and $G$ with the gradients $f$ and $g$ at $\Psi(z)$ the gradients of $F\circ\Psi$ and $G\circ\Psi$ at $z$ are
$M^{\mathsf T}f$ and $M^{\mathsf T}g$. So

$$
\{F\circ\Psi,G\circ\Psi\}(z)=\langle M^{\mathsf T}f,JM^{\mathsf T}g\rangle=\langle f,MJM^{\mathsf T}g\rangle .
$$

All vectors $f$ and $g$ are gradients of linear functions. So (b) holds if and only if $MJM^{\mathsf T}=J$ for all $z$, that is, if the
matrices $M^{\mathsf T}$ are symplectic. By {prf:ref}`prop-rules-for-classical-groups`(2) this is (a). If $F$ and $G$ run through the
coordinates, the numbers $\{F\circ\Psi,G\circ\Psi\}(z)$ are the entries of $MJM^{\mathsf T}$. So (c) says that $MJM^{\mathsf T}=J$ for all
$z$ as well.

Let $\Psi$ be of class $C^2$, let $\vartheta=p\cdot dq$, and let $\vartheta_\Psi=P\cdot dQ$, which is the one-form
$\vartheta_\Psi(z)v=\vartheta(\Psi(z))(D\Psi(z)v)=\langle P(z),DQ(z)v\rangle$ of class $C^1$. For $u=(a,b)$ and $v=(a',b')$ we have
$(D\vartheta(z)u)v=\langle b,a'\rangle$, and therefore

$$
(D\vartheta(z)u)v-(D\vartheta(z)v)u=\langle b,a'\rangle-\langle b',a\rangle=-\Omega(u,v) .
$$

By the product rule $(D\vartheta_\Psi(z)u)v=\langle DP(z)u,DQ(z)v\rangle+\langle P(z),D^2Q(z)(u,v)\rangle$. The last term is symmetric in
$u$ and $v$, and so

$$
(D\vartheta_\Psi(z)u)v-(D\vartheta_\Psi(z)v)u=-\Omega(D\Psi(z)u,D\Psi(z)v) .
$$

Hence $\vartheta-\vartheta_\Psi$ is closed if and only if (a) holds. By {prf:ref}`thm-poincare-lemma-for-one-forms` a closed one-form is on
every ball in $U$ the derivative of a function, which is of class $C^2$ because the form is of class $C^1$. Conversely, the derivative of a
function of class $C^2$ is closed ({prf:ref}`prop-criteria-for-closed-one-forms`(1)). Finally
$\int_{\Psi\circ\gamma}\vartheta=\int_\gamma\vartheta_\Psi$ by the chain rule. So (e) says that the integral of $\vartheta-\vartheta_\Psi$
along every closed path in a ball $B\subseteq U$ is $0$. By {prf:ref}`thm-path-independence` this holds if and only if this form is exact
on $B$, and (d) and (e) are equivalent.
:::

:::{prf:theorem} Transformation of Hamilton's equations
:label: thm-transformation-of-hamiltons-equations

Let $U,V\subseteq\mathbb{R}^{2n}$ be open, and let $\Psi\colon U\to V$ be a bijection of class $C^2$ whose derivatives are invertible.

1. Suppose that $\Psi$ is canonical. For every differentiable function $K\colon V\to\mathbb{R}$

   $$
   D\Psi(z)X_{K\circ\Psi}(z)=X_K(\Psi(z))\qquad\text{for all }z\in U .
   $$

   If $K$ is of class $C^2$, then a curve $z$ in $U$ is a solution of Hamilton's equations for $K\circ\Psi$ if and only if $\Psi\circ z$ is
   a solution of Hamilton's equations for $K$.
1. Conversely, let $U$ be connected, and suppose that for every function $K\colon V\to\mathbb{R}$ of class $C^2$ there is a function
   $H\colon U\to\mathbb{R}$ of class $C^2$ such that $D\Psi(z)X_H(z)=X_K(\Psi(z))$ for all $z\in U$. Then there is a real number $c\ne0$
   with $D\Psi(z)^{\mathsf T}JD\Psi(z)=cJ$ for all $z\in U$, and $cH-K\circ\Psi$ is constant for all these functions.
:::

:::{prf:proof}
(1) Let $M=D\Psi(z)$. Then $\nabla(K\circ\Psi)(z)=M^{\mathsf T}\nabla K(\Psi(z))$. Since $M^{\mathsf T}$ is symplectic,
$MJM^{\mathsf T}=J$, and

$$
D\Psi(z)X_{K\circ\Psi}(z)=MJM^{\mathsf T}\nabla K(\Psi(z))=X_K(\Psi(z)) .
$$

If $z'=X_{K\circ\Psi}(z)$, then $(\Psi\circ z)'=D\Psi(z)z'=X_K(\Psi\circ z)$. Conversely, if the second equation holds, then
$D\Psi(z)(z'-X_{K\circ\Psi}(z))=0$, and $D\Psi(z)$ is invertible.

(2) Let $N(z)=D\Psi(z)^{\mathsf T}JD\Psi(z)$. This is an invertible matrix whose entries are functions of class $C^1$. We multiply
$D\Psi\,J\nabla H=J(\nabla K\circ\Psi)$ from the left by $D\Psi^{\mathsf T}J$ and obtain
$NJ\nabla H=-D\Psi^{\mathsf T}(\nabla K\circ\Psi)=-\nabla(K\circ\Psi)$. So

$$
\nabla H=B\,\nabla(K\circ\Psi)\qquad\text{with }B=(-NJ)^{-1}=JN^{-1} .
$$

The inverse map of $\Psi$ is of class $C^2$. So every function $G\colon U\to\mathbb{R}$ of class $C^2$ is of the form $K\circ\Psi$, and the
hypothesis says that the field $B\nabla G$ is the gradient of a function of class $C^2$ for all these $G$. Hence the matrix
$D(B\nabla G)(z)$ is symmetric for all $z\in U$ and all $G$.

Let $z\in U$, and let $S$ be a symmetric matrix. For a function $G$ with $\nabla G(z)=0$ and $\nabla^2G(z)=S$ we have
$D(B\nabla G)(z)=B(z)S$. So $B(z)S$ is symmetric for all $S$. For $S=1$ this shows that $B(z)$ is symmetric, and then
$B(z)S=(B(z)S)^{\mathsf T}=SB(z)$ for all $S$. A matrix that commutes with a diagonal matrix with distinct entries is diagonal, and if it
also commutes with the matrices that exchange two coordinates, it is a multiple of $1$. So $B(z)=\beta(z)1$ for a function $\beta$ of class
$C^1$ without zeros.

For the linear function $G(z)=z_i$ the field $B\nabla G=\beta e_i$ has a symmetric derivative. So $\partial_j\beta=0$ for all $j\ne i$. As
$2n\ge2$ and $i$ is arbitrary, $D\beta=0$, and $\beta$ is constant on the connected set $U$. From $JN^{-1}=\beta1$ we obtain
$N=\beta^{-1}J$. With $c=\beta^{-1}$ we have $c\nabla H=\nabla(K\circ\Psi)$.
:::

For example, the map $(q,p)\mapsto(q,cp)$ with $c\ne0$ carries the system of $H$ to the system of $cH$ in the new variables, and
$D\Psi^{\mathsf T}JD\Psi=cJ$. So a transformation that preserves the form of Hamilton's equations for all Hamiltonians is a canonical
transformation up to such a change of the scale.

:::{prf:theorem} Hamiltonian flows are canonical
:label: thm-hamiltonian-flows-are-canonical

1. Let $H\colon W\to\mathbb{R}$ be a Hamiltonian on an open set $W\subseteq\mathbb{R}\times\mathbb{R}^{2n}$, and let $\Phi$ be the general
   solution of Hamilton's equations. For all $s,t\in\mathbb{R}$ the map $z\mapsto\Phi(t,s,z)$ is a canonical transformation on the open set
   of the $z$ for which it is defined.
1. For $\Phi(r,s,z)=(q(r),p(r))$ let

   $$
   A(t,s,z)=\int_s^t\bigl(\langle p(r),\partial_pH(r,q(r),p(r))\rangle-H(r,q(r),p(r))\bigr)\,dr .
   $$

   This function is of class $C^1$ in $z$, and the map $(Q,P)=\Phi(t,s,\cdot)$ satisfies $P\cdot dQ-p\cdot dq=D_zA(t,s,\cdot)$.
1. Let $I$ be an open interval, let $U\subseteq\mathbb{R}^{2n}$ be open and star-shaped with respect to a point $c$, and let
   $f\colon I\times U\to\mathbb{R}^{2n}$ be continuous with a continuous derivative $D_zf$. If for all $s$ and $t$ the map
   $z\mapsto\Phi(t,s,z)$ that belongs to the equation $z'=f(t,z)$ is symplectic, then $f=X_H$ for the Hamiltonian

   $$
   H(t,z)=-\int_0^1\bigl\langle Jf(t,c+r(z-c)),z-c\bigr\rangle\,dr .
   $$
:::

:::{prf:proof}
(1) The map is injective by {prf:ref}`thm-liouville-formula-flow`(2). By {prf:ref}`thm-differentiability-of-the-general-solution` the
matrices $M(t)=D_z\Phi(t,s,z)$ satisfy $M'(t)=D_zX_H(t,\Phi(t,s,z))M(t)$ and $M(s)=1$, and the matrices $D_zX_H=J\nabla^2H$ are
Hamiltonian. So $M(t)$ is symplectic by {prf:ref}`prop-hamiltonian-matrices`(2).

(2) Write $\Phi(r,s,z)=(\hat q(r,z),\hat p(r,z))$. For $u=(a,b)\in\mathbb{R}^{2n}$ let $x(r)=D_z\hat q(r,z)u$ and $y(r)=D_z\hat p(r,z)u$.
By the variational equation these curves are differentiable, and $x'(r)$ is the derivative of $\partial_pH(r,\Phi(r,s,z))$ with respect to
$z$ in the direction $u$. So the derivative of $A$ in the direction $u$ is the integral from $s$ to $t$ of

$$
\langle y,\partial_pH\rangle+\langle\hat p,x'\rangle-\langle\partial_qH,x\rangle-\langle\partial_pH,y\rangle=\langle\hat p,x'\rangle+\langle\hat p',x\rangle=\frac d{dr}\langle\hat p,x\rangle ,
$$

where the derivatives of $H$ are taken at $(r,\Phi(r,s,z))$. So the integral is equal to
$\langle\hat p(t,z),x(t)\rangle-\langle p,a\rangle$. This is the value of the one-form $P\cdot dQ-p\cdot dq$ on $u$. It is continuous in
$z$.

(3) Let $(s,z)\in I\times U$. By {prf:ref}`prop-hamiltonian-matrices`(2), applied to $M(t)=D_z\Phi(t,s,z)$ and $A(t)=D_zf(t,\Phi(t,s,z))$,
the matrix $A(s)=D_zf(s,z)$ is Hamiltonian. So $-JD_zf(s,z)$ is symmetric for all $(s,z)$, and the one-form
$v\mapsto\langle-Jf(s,z),v\rangle$ on $U$ is closed for every $s$. By {prf:ref}`thm-poincare-lemma-for-one-forms` the function $H(s,\cdot)$
is a primitive of it. So $\nabla H=-Jf$, and $J\nabla H=f$. The functions $H$, $\nabla H$, and $\nabla^2H=-JD_zf$ are continuous on
$I\times U$.
:::

:::{prf:theorem} Time-dependent canonical transformations
:label: thm-time-dependent-canonical-transformations

Let $W,W'\subseteq\mathbb{R}\times\mathbb{R}^{2n}$ be open, and let $\Psi\colon W\to\mathbb{R}^{2n}$ be a map of class $C^2$ such that
$(t,z)\mapsto(t,\Psi(t,z))$ is a bijection from $W$ onto $W'$ and $z\mapsto\Psi(t,z)$ is symplectic for every $t$.

1. Every point of $W'$ has a neighbourhood on which there is a Hamiltonian $K_0$ with

   $$
   \frac{\partial\Psi}{\partial t}(t,z)=X_{K_0}(t,\Psi(t,z)) .
   $$

   If $W'=I\times V$ with an open interval $I$ and a star-shaped open set $V$, then there is such a Hamiltonian on $W'$.
1. Let $K_0$ be as in (1) on all of $W'$, and let $H$ be a Hamiltonian on $W$. Then a curve $z$ is a solution of Hamilton's equations for
   $H$ if and only if $t\mapsto\Psi(t,z(t))$ is a solution of Hamilton's equations for the Hamiltonian $K$ on $W'$ with

   $$
   K(t,\Psi(t,z))=H(t,z)+K_0(t,\Psi(t,z)) .
   $$
:::

:::{prf:proof}
(1) The derivative of $(t,z)\mapsto(t,\Psi(t,z))$ is block triangular with the diagonal blocks $1$ and $D_z\Psi$. So it is invertible, and
the inverse map $(t,w)\mapsto(t,\Theta(t,w))$ is of class $C^2$. The field $f(t,w)=\frac{\partial\Psi}{\partial t}(t,\Theta(t,w))$ on $W'$
is of class $C^1$. Fix $z$, and let $t$ vary in an interval with $(t,z)\in W$. The matrices $M(t)=D_z\Psi(t,z)$ are symplectic, and since
the second derivatives are symmetric,

$$
M'(t)=D_z\frac{\partial\Psi}{\partial t}(t,z)=D_wf(t,\Psi(t,z))M(t) .
$$

So $D_wf$ is Hamiltonian at every point of $W'$ by {prf:ref}`prop-hamiltonian-matrices`(2). As in the proof of
{prf:ref}`thm-hamiltonian-flows-are-canonical`(3) this gives a Hamiltonian $K_0$ with $f=X_{K_0}$ on every set $I\times V\subseteq W'$ with
an open interval $I$ and a star-shaped open set $V$.

(2) Let $w(t)=\Psi(t,z(t))$ for a differentiable curve $z$ in $W$, and let $\Theta_t=\Theta(t,\cdot)$ and $H_t=H(t,\cdot)$. Then

$$
w'(t)=X_{K_0}(t,w(t))+D_z\Psi(t,z(t))z'(t) .
$$

By the formula in {prf:ref}`thm-transformation-of-hamiltons-equations`(1) for the map $\Psi(t,\cdot)$ near $z(t)$ and the function
$H_t\circ\Theta_t$ we have $D_z\Psi(t,z)X_H(t,z)=X_{H_t\circ\Theta_t}(w)$ for $w=\Psi(t,z)$. So
$w'(t)-X_K(t,w(t))=D_z\Psi(t,z(t))\bigl(z'(t)-X_H(t,z(t))\bigr)$. The matrix $D_z\Psi$ is invertible, and the claim follows.
:::

(sec-the-integral-invariant)=
## The integral invariant

:::{prf:theorem} Poincaré–Cartan integral invariant
:label: thm-poincare-cartan-integral-invariant

Let $W\subseteq\mathbb{R}\times\mathbb{R}^{2n}$ be open, and let $H\colon W\to\mathbb{R}$ be of class $C^2$. Let
$\vartheta_H=p\cdot dq-H\,dt$, which is a one-form on $W$, and for $x\in W$ and $w,w'\in\mathbb{R}\times\mathbb{R}^{2n}$ let

$$
d\vartheta_H(x)(w,w')=(D\vartheta_H(x)w)w'-(D\vartheta_H(x)w')w .
$$

1. The vectors $w$ with $d\vartheta_H(t,z)(w,w')=0$ for all $w'$ are the multiples of $(1,X_H(t,z))$.
1. Let $\Phi$ be the general solution of Hamilton's equations. Let $\gamma\colon[0,1]\to W$, $\gamma(\sigma)=(t_0(\sigma),z_0(\sigma))$, be
   a closed path, and let $T\colon[0,1]\to\mathbb{R}$ be continuous and piecewise of class $C^1$ with $T(0)=T(1)$ such that
   $\gamma_T(\sigma)=\bigl(T(\sigma),\Phi(T(\sigma),t_0(\sigma),z_0(\sigma))\bigr)$ is defined for all $\sigma$. Then

   $$
   \int_{\gamma_T}\vartheta_H=\int_\gamma\vartheta_H .
   $$

   In particular, if $t_0$ and $T$ are constant, then the integral of $p\cdot dq$ along a closed path in the phase space does not change
   when the path moves with the flow.
1. Conversely, let $f\colon W\to\mathbb{R}^{2n}$ be a field of class $C^1$ such that (2) holds for the general solution of $z'=f(t,z)$
   instead of $\Phi$. Then $f=X_H$.
:::

:::{prf:proof}
(1) Let $w=(\tau,x,y)$ and $w'=(s,a,b)$ with $\tau,s\in\mathbb{R}$ and $x,y,a,b\in\mathbb{R}^n$. Since
$\vartheta_H(t,q,p)w'=\langle p,a\rangle-Hs$, we have

$$
(D\vartheta_H\,w)w'=\langle y,a\rangle-\Bigl(\frac{\partial H}{\partial t}\tau+\langle\partial_qH,x\rangle+\langle\partial_pH,y\rangle\Bigr)s .
$$

We exchange $w$ and $w'$ and subtract. This gives

$$
d\vartheta_H(w,w')=\langle y+\tau\,\partial_qH,a\rangle+\langle\tau\,\partial_pH-x,b\rangle-\bigl(\langle\partial_qH,x\rangle+\langle\partial_pH,y\rangle\bigr)s .
$$

It vanishes for all $w'$ if and only if $x=\tau\,\partial_pH$ and $y=-\tau\,\partial_qH$, since then the last bracket is $0$ too.

(2) Let $f$ be a field of class $C^1$ on $W$, and let $\Phi$ be its general solution. For $f=X_H$ this is the situation of (2). For
$0\le r\le1$ let $T_r=(1-r)t_0+rT$ and

$$
\Gamma(\sigma,r)=\bigl(T_r(\sigma),\Phi(T_r(\sigma),t_0(\sigma),z_0(\sigma))\bigr),\qquad g(r)=\int_0^1\vartheta_H(\Gamma)\,\partial_\sigma\Gamma\,d\sigma .
$$

So $g(0)$ and $g(1)$ are the integrals along $\gamma$ and $\gamma_T$. On every interval of $\sigma$ on which $\gamma$ and $T$ are of class
$C^1$, the map $\Gamma$ is of class $C^1$, and

$$
\partial_r\Gamma=\tau\cdot(1,f(\Gamma))\qquad\text{with }\tau(\sigma)=T(\sigma)-t_0(\sigma)
$$ (eq-velocity-of-the-moving-path)

is of class $C^1$ too. From $\Gamma(\sigma,r)=\gamma(\sigma)+\int_0^r\partial_r\Gamma(\sigma,r')\,dr'$ and differentiation under the
integral sign it follows that $\partial_r\partial_\sigma\Gamma$ exists and equals $\partial_\sigma\partial_r\Gamma$. By the product rule

$$
\begin{aligned}
\partial_r\bigl(\vartheta_H(\Gamma)\partial_\sigma\Gamma\bigr)&=(D\vartheta_H(\Gamma)\partial_r\Gamma)\partial_\sigma\Gamma+\vartheta_H(\Gamma)\partial_\sigma\partial_r\Gamma\\
&=d\vartheta_H(\Gamma)(\partial_r\Gamma,\partial_\sigma\Gamma)+\partial_\sigma\bigl(\vartheta_H(\Gamma)\partial_r\Gamma\bigr) .
\end{aligned}
$$

The function $\sigma\mapsto\vartheta_H(\Gamma)\partial_r\Gamma$ is continuous on $[0,1]$ and has the same value at $0$ and $1$, because
$\gamma$ is closed and $T(0)=T(1)$. So

$$
g'(r)=\int_0^1\tau(\sigma)\,d\vartheta_H(\Gamma)\bigl((1,f(\Gamma)),\partial_\sigma\Gamma\bigr)\,d\sigma .
$$ (eq-derivative-of-the-integral-invariant)

For $f=X_H$ this is $0$ by (1). So $g(1)=g(0)$. If $t_0$ and $T$ are constant, then $dt$ vanishes on the derivatives of $\gamma$ and
$\gamma_T$.

(3) Suppose that for some point $x\in W$ and some vector $w'$ the number $d\vartheta_H(x)\bigl((1,f(x)),w'\bigr)$ is positive. By
continuity it is positive at all points of a neighbourhood of $x$. Let $\varepsilon>0$ be so small that the neighbourhood contains the
points $x+\sigma w'$ with $0\le\sigma\le\varepsilon$, and let $\gamma$ be the closed path that runs on the segment from $x$ to
$x+\varepsilon w'$ and back. We take the interval $[0,2\varepsilon]$ as its domain. Let $\tau\ge0$ be a function of class $C^1$ on the
interval $[0,2\varepsilon]$ that is positive on $(0,\varepsilon)$ and $0$ elsewhere. For small $\delta>0$ let $T=t_0+\delta\tau$. By item
(2) for the field $f$, the integral along $\gamma_{t_0+r\delta\tau}$ does not depend on $r\in[0,1]$. But by
{eq}`eq-derivative-of-the-integral-invariant` its derivative at $r=0$ is

$$
\delta\int_0^\varepsilon\tau(\sigma)\,d\vartheta_H(x+\sigma w')\bigl((1,f(x+\sigma w')),w'\bigr)\,d\sigma>0 .
$$

This is a contradiction. So $d\vartheta_H(x)((1,f(x)),w')=0$ for all $x$ and $w'$, and by (1) the vector $(1,f(x))$ is a multiple of
$(1,X_H(x))$. Hence $f=X_H$.
:::

By (1) the solutions of Hamilton's equations are the curves whose tangents are in the kernel of the alternating form $d\vartheta_H$. In the
space $\mathbb{R}^3$ of the triples $(t,q,p)$, for $n=1$, this kernel is the direction of the curl of the vector field that belongs to
$\vartheta_H$, and the solutions are its vortex lines.

(sec-generating-functions-and-hamilton-jacobi)=
## Generating functions and the Hamilton–Jacobi equation

:::{prf:theorem} Generating functions
:label: thm-generating-functions

Let $D\subseteq\mathbb{R}^n\times\mathbb{R}^n$ be open, let $S\colon D\to\mathbb{R}$, $(q,P)\mapsto S(q,P)$, be of class $C^2$, and let
$(q_*,P_*)\in D$ be a point at which the matrix $\bigl(\frac{\partial^2S}{\partial q_i\partial P_j}\bigr)$ is invertible. Let
$p_*=\partial_qS(q_*,P_*)$.

1. There are open neighbourhoods $D_0\subseteq D$ of $(q_*,P_*)$ and $U$ of $(q_*,p_*)$ such that for every $(q,p)\in U$ there is exactly
   one $P$ with $(q,P)\in D_0$ and $p=\partial_qS(q,P)$. The map $\Psi\colon(q,p)\mapsto(Q,P)$ that is given by

   $$
   p=\partial_qS(q,P),\qquad Q=\partial_PS(q,P)
   $$

   is a canonical transformation on $U$.
1. Let $\Psi=(Q,P)$ be a canonical transformation on a neighbourhood of a point $(q_*,p_*)$ at which the matrix
   $\bigl(\frac{\partial P_i}{\partial p_j}\bigr)$ is invertible, and let $P_*=P(q_*,p_*)$. Then there is a function $S$ of class $C^2$ on
   a ball about $(q_*,P_*)$ that gives $\Psi$ near $(q_*,p_*)$ as in (1), and near this point it is unique up to a constant.
1. Let $S$ be a function of class $C^3$ of $(t,q,P)$ on an open subset of $\mathbb{R}\times\mathbb{R}^n\times\mathbb{R}^n$, and let
   $\bigl(\frac{\partial^2S}{\partial q_i\partial P_j}\bigr)$ be invertible at a point $(t_*,q_*,P_*)$. Then the maps in (1) for the
   functions $S(t,\cdot,\cdot)$ form near this point a transformation as in {prf:ref}`thm-time-dependent-canonical-transformations`, with
   $K_0(t,Q,P)=\frac{\partial S}{\partial t}(t,q,P)$. So it carries Hamilton's equations for $H$ to those for

   $$
   K(t,Q,P)=H(t,q,p)+\frac{\partial S}{\partial t}(t,q,P) .
   $$

1. The claims (1) and (3) hold in the same way for a function $S(q,Q)$ or $S(t,q,Q)$ with an invertible matrix
   $\bigl(\frac{\partial^2S}{\partial q_i\partial Q_j}\bigr)$ and the equations

   $$
   p=\partial_qS,\qquad P=-\partial_QS,\qquad K=H+\frac{\partial S}{\partial t} .
   $$
:::

:::{prf:proof}
We write $S_{qq}$, $S_{qP}$, $S_{Pq}=S_{qP}^{\mathsf T}$, and $S_{PP}$ for the matrices of the second derivatives, where the first index is
that of the row.

Let $\alpha(q,P)=(q,p(q,P))$ and $\beta(q,P)=(Q(q,P),P)$ be two maps of class $C^1$ on an open subset of $\mathbb{R}^n\times\mathbb{R}^n$.
We claim that the equation

$$
\Omega(D\beta\,u,D\beta\,v)=\Omega(D\alpha\,u,D\alpha\,v)\qquad\text{for all }u,v\in\mathbb{R}^{2n}
$$ (eq-two-parametrisations-of-the-graph)

holds if and only if $D_qp$ and $D_PQ$ are symmetric and $D_Pp=(D_qQ)^{\mathsf T}$. For $u=(a,c)$ and $v=(a',c')$ the two sides are

$$
\begin{aligned}
\Omega(D\alpha\,u,D\alpha\,v)&=\langle a,(D_qp)a'+(D_Pp)c'\rangle-\langle(D_qp)a+(D_Pp)c,a'\rangle,\\
\Omega(D\beta\,u,D\beta\,v)&=\langle(D_qQ)a+(D_PQ)c,c'\rangle-\langle c,(D_qQ)a'+(D_PQ)c'\rangle .
\end{aligned}
$$

If the three conditions hold, both are $\langle a,(D_Pp)c'\rangle-\langle(D_Pp)c,a'\rangle$. Conversely let them be equal for all $u$ and
$v$. For $c=c'=0$ we see that $D_qp$ is symmetric, for $a=a'=0$ that $D_PQ$ is symmetric, and for $c=0$ and $a'=0$ that
$D_Pp=(D_qQ)^{\mathsf T}$.

(1) Let $p(q,P)=\partial_qS(q,P)$ and $Q(q,P)=\partial_PS(q,P)$ in the definition of $\alpha$ and $\beta$. The derivatives $D\alpha$ and
$D\beta$ are block triangular, with the diagonal blocks $1$ and $S_{qP}$, and $S_{Pq}$ and $1$. So they are invertible near $(q_*,P_*)$. By
{prf:ref}`thm-inverse-function` there is an open neighbourhood $D_0$ on which $\alpha$ and $\beta$ are injective and have inverse maps of
class $C^1$ on the open images. Let $U=\alpha(D_0)$. Then $\Psi=\beta\circ\alpha^{-1}$ is injective. The matrices $D_qp=S_{qq}$ and
$D_PQ=S_{PP}$ are symmetric, and $D_Pp=S_{qP}=(D_qQ)^{\mathsf T}$. So {eq}`eq-two-parametrisations-of-the-graph` holds, and since
$D\Psi\,D\alpha=D\beta$, the map $\Psi$ is symplectic.

(2) The map $(q,p)\mapsto(q,P(q,p))$ has at $(q_*,p_*)$ an invertible derivative. So near this point it has an inverse map
$\alpha(q,P)=(q,p(q,P))$ of class $C^1$, which we consider on a ball about $(q_*,P_*)$. Let $\beta=\Psi\circ\alpha$. This map has the form
$\beta(q,P)=(Q,P)$, and {eq}`eq-two-parametrisations-of-the-graph` holds because $\Psi$ is symplectic. So the one-form

$$
\sum_{i=1}^np_i(q,P)\,dq_i+\sum_{i=1}^nQ_i(q,P)\,dP_i
$$

is closed ({prf:ref}`prop-criteria-for-closed-one-forms`(2)). By {prf:ref}`thm-poincare-lemma-for-one-forms` it is the derivative of a
function $S$ on the ball, and $S$ is of class $C^2$. The equations in (1) hold, they determine the derivatives of $S$, and $S_{qP}=D_Pp$ is
invertible, because it is the inverse matrix of $D_pP$.

(3) As in (1), the map $(t,q,P)\mapsto(t,q,\partial_qS)$ and the map $(t,q,P)\mapsto(t,\partial_PS,P)$ have near $(t_*,q_*,P_*)$ inverse
maps of class $C^2$. So $\Psi(t,q,p)=(Q,P)$ is a transformation as in {prf:ref}`thm-time-dependent-canonical-transformations`. Let
$q=g(t,Q,P)$ be the solution of $Q=\partial_PS(t,q,P)$, and let $K_0(t,Q,P)=\frac{\partial S}{\partial t}(t,g(t,Q,P),P)$. We differentiate
$Q=\partial_PS(t,g,P)$ with respect to $Q$ and to $P$ and obtain

$$
D_Qg=S_{Pq}^{-1},\qquad D_Pg=-S_{Pq}^{-1}S_{PP} .
$$

Let $S_{qt}$ and $S_{Pt}$ be the columns of the derivatives of $\frac{\partial S}{\partial t}$ with respect to $q$ and $P$. Then

$$
\partial_QK_0=(S_{qP})^{-1}S_{qt},\qquad\partial_PK_0=S_{Pt}-S_{PP}(S_{qP})^{-1}S_{qt} .
$$

On the other hand fix $(q,p)$. The derivative of $p=\partial_qS(t,q,P)$ with respect to $t$ gives
$0=S_{qt}+S_{qP}\frac{\partial P}{\partial t}$. So $\frac{\partial P}{\partial t}=-\partial_QK_0$, and
$\frac{\partial Q}{\partial t}=S_{Pt}+S_{PP}\frac{\partial P}{\partial t}=\partial_PK_0$. Hence
$\frac{\partial\Psi}{\partial t}=X_{K_0}(t,\Psi)$, and the claim is {prf:ref}`thm-time-dependent-canonical-transformations`(2).

(4) The linear map $R(Q,P)=(-P,Q)$ has the matrix $-J$, which is symplectic. We apply (1) and (3) to $S$ as a function of $q$ and of
$\hat P=Q$. They give a canonical transformation from $(q,p)$ to $(\hat Q,\hat P)=(\partial_QS,Q)$ with $p=\partial_qS$. With
$P=-\partial_QS$ we have $(\hat Q,\hat P)=R(Q,P)$. So $(q,p)\mapsto(Q,P)$ is the composition with $R^{-1}$, and the formula for $K$ follows
from {prf:ref}`thm-transformation-of-hamiltons-equations`(1).
:::

The function $S(q,P)=\langle q,P\rangle$ gives the identity, and the functions $\langle q,P\rangle+\varepsilon G(q,P)$ give transformations
near it. The function $S(q,Q)=\langle q,Q\rangle$ gives $(Q,P)=(p,-q)$. Along the graph of $\Psi$ the two kinds of generating functions are
related to the Lie condition: the form $p\cdot dq-P\cdot dQ$ is the derivative of $S(q,P)-\langle P,Q\rangle$ in the situation of (1), and
it is the derivative of $S(q,Q)$ in the situation of (4).

:::{prf:theorem} Hamilton's principal function
:label: thm-hamilton-principal-function

Let $H\colon W\to\mathbb{R}$ be a function of class $C^2$ on an open set $W\subseteq\mathbb{R}\times\mathbb{R}^{2n}$, let $s\in\mathbb{R}$,
and write $\Phi(t,s,(q_0,p_0))=(\hat q(t,q_0,p_0),\hat p(t,q_0,p_0))$ for the general solution of Hamilton's equations. Let
$(t_*,q_{0*},p_{0*})$ be a point at which the matrix $D_{p_0}\hat q$ is invertible, and let $q_*=\hat q(t_*,q_{0*},p_{0*})$. Near
$(t_*,q_*,q_{0*})$ let $p_0=\pi(t,q,q_0)$ be the solution of $\hat q(t,q_0,p_0)=q$ near $p_{0*}$, and let

$$
S(t,q,q_0)=\int_s^t\bigl(\langle p,\partial_pH\rangle-H\bigr)\,dr ,
$$

where the integral is taken along the solution that has the value $(q_0,\pi(t,q,q_0))$ at the time $s$ and the position $q$ at the time
$t$. Then $S$ is of class $C^2$, and with $p=\hat p(t,q_0,\pi(t,q,q_0))$

$$
\partial_qS=p,\qquad\partial_{q_0}S=-p_0,\qquad\frac{\partial S}{\partial t}+H(t,q,\partial_qS)=0 .
$$

The matrix $\bigl(\frac{\partial^2S}{\partial q_i\partial q_{0j}}\bigr)$ is invertible. So $S(t,\cdot,\cdot)$ generates as in
{prf:ref}`thm-generating-functions`(4) the map that takes $(q,p)$ at the time $t$ to the initial values $(q_0,p_0)$.
:::

:::{prf:proof}
{prf:ref}`thm-implicit-function` shows that near $(t_*,q_*,q_{0*})$ the function $\pi$ is defined and of class $C^1$. Let $A(t,q_0,p_0)$ be
the integral in {prf:ref}`thm-hamiltonian-flows-are-canonical`(2). It is of class $C^1$, and by this theorem

$$
DA\,(\tau,a,b)=\bigl(\langle\hat p,\partial_t\hat q\rangle-H\bigr)\tau+\langle\hat p,(D_{q_0}\hat q)a+(D_{p_0}\hat q)b\rangle-\langle p_0,a\rangle ,
$$

since $\partial_t\hat q=\partial_pH$. So $DA$ is the one-form $\langle\hat p,d\hat q\rangle-\langle p_0,dq_0\rangle-H\,dt$. Now
$S(t,q,q_0)=A(t,q_0,\pi(t,q,q_0))$, and $\hat q(t,q_0,\pi(t,q,q_0))=q$. By the chain rule the derivative of $S$ is
$\langle p,dq\rangle-\langle p_0,dq_0\rangle-H(t,q,p)\,dt$ with $p_0=\pi(t,q,q_0)$. These are the three equations. The functions $p$,
$\pi$, and $H(t,q,p)$ are of class $C^1$ in $(t,q,q_0)$. So $S$ is of class $C^2$. The derivative of $\hat q(t,q_0,\pi)=q$ with respect to
$q$ is $(D_{p_0}\hat q)(D_q\pi)=1$. So $D_q\pi$ is invertible, and $D_q\partial_{q_0}S=-D_q\pi$ is invertible.
:::

If the matrix $\bigl(\frac{\partial^2H}{\partial p_i\partial p_j}\bigr)$ is invertible at $(s,q_0,p_0)$, then $D_{p_0}\hat q$ is invertible
for all $t\ne s$ near $s$. It is $0$ for $t=s$, and its derivative with respect to $t$ at $s$ is that matrix.

The partial differential equation

$$
\frac{\partial S}{\partial t}+H(t,q,\partial_qS)=0
$$ (eq-hamilton-jacobi-equation)

is the *Hamilton–Jacobi equation*.

:::{prf:theorem} Jacobi's theorem on complete solutions
:label: thm-jacobi-complete-solutions

Let $H$ be a Hamiltonian on an open set $W\subseteq\mathbb{R}\times\mathbb{R}^{2n}$, let
$D\subseteq\mathbb{R}\times\mathbb{R}^n\times\mathbb{R}^n$ be open, and let $S\colon D\to\mathbb{R}$, $(t,q,\alpha)\mapsto S(t,q,\alpha)$,
be of class $C^2$ such that $(t,q,\partial_qS(t,q,\alpha))\in W$ and

$$
\frac{\partial S}{\partial t}(t,q,\alpha)+H\bigl(t,q,\partial_qS(t,q,\alpha)\bigr)=0
$$

on $D$, and such that the matrix $\bigl(\frac{\partial^2S}{\partial q_i\partial\alpha_j}\bigr)$ is invertible at every point of $D$. Such a
function is a *complete solution* of the Hamilton–Jacobi equation.

1. Let $\alpha,\beta\in\mathbb{R}^n$, and let $q\colon I\to\mathbb{R}^n$ be a continuous curve on an interval with $(t,q(t),\alpha)\in D$
   and

   $$
   \partial_\alpha S(t,q(t),\alpha)=\beta\qquad\text{for all }t\in I .
   $$

   Then $q$ and $p(t)=\partial_qS(t,q(t),\alpha)$ form a solution of Hamilton's equations for $H$.
1. Let $(t_0,q_0,\alpha)\in D$ and $p_0=\partial_qS(t_0,q_0,\alpha)$. The solution of Hamilton's equations with the value $(q_0,p_0)$ at
   $t_0$ is given near $t_0$ by (1) with $\beta=\partial_\alpha S(t_0,q_0,\alpha)$.
:::

:::{prf:proof}
We write $S_{\alpha q}$ for the matrix $D_q\partial_\alpha S$, and $S_{qq}$, $S_{\alpha t}$, and $S_{qt}$ similarly. The second derivatives
are symmetric, so that $S_{q\alpha}=S_{\alpha q}^{\mathsf T}$, and the derivatives of $\frac{\partial S}{\partial t}$ with respect to
$\alpha$ and $q$ are $S_{\alpha t}$ and $S_{qt}$.

(1) Let $t_0\in I$. By {prf:ref}`thm-implicit-function` the equation $\partial_\alpha S(t,x,\alpha)=\beta$ has for $t$ near $t_0$ exactly
one solution $x$ near $q(t_0)$, and it is a function of class $C^1$ of $t$. Since $q$ is continuous, this solution is $q(t)$. So $q$ is of
class $C^1$, and the derivative of the equation is

$$
S_{\alpha t}+S_{\alpha q}\,q'=0 .
$$

The derivative of the Hamilton–Jacobi equation with respect to $\alpha$ is $S_{\alpha t}+S_{\alpha q}\,\partial_pH=0$. Hence
$S_{\alpha q}(q'-\partial_pH)=0$, and $q'=\partial_pH(t,q,p)$. The derivative of the Hamilton–Jacobi equation with respect to $q$ is
$S_{qt}+\partial_qH+S_{qq}\,\partial_pH=0$. So

$$
p'=S_{qt}+S_{qq}\,q'=S_{qt}+S_{qq}\,\partial_pH=-\partial_qH(t,q,p) .
$$

(2) By {prf:ref}`thm-implicit-function` there is a continuous curve $q$ on an interval about $t_0$ with $q(t_0)=q_0$ and
$\partial_\alpha S(t,q(t),\alpha)=\beta$. By (1) it gives a solution of Hamilton's equations, whose value at $t_0$ is $(q_0,p_0)$. There is
only one solution with this value.
:::

In the language of {prf:ref}`thm-generating-functions`, a complete solution with $P=\alpha$ generates a transformation to variables
$(\beta,\alpha)$ in which the Hamiltonian is $K=0$. So $\alpha$ and $\beta$ are constant along the solutions. If $H$ does not depend on the
time, one looks for complete solutions of the form $S(t,q,\alpha)=w(q,\alpha)-tE(\alpha)$. Then the equation is

$$
H(q,\partial_qw(q,\alpha))=E(\alpha) ,
$$

and $w$ is called *Hamilton's characteristic function*. It generates a transformation in which the Hamiltonian $E(\alpha)$ depends only on
the new momenta. So $\alpha$ is constant, and the new positions are linear functions of the time.

(sec-examples-of-canonical-transformations)=
## Examples

:::{prf:example} Canonical transformations
:label: ex-canonical-transformations

1. (Point transformations) Let $g\colon G\to G'$ be a bijection of class $C^2$ between open subsets of $\mathbb{R}^n$ with invertible
   derivatives. Then

   $$
   \Psi(q,p)=\bigl(g(q),(Dg(q)^{\mathsf T})^{-1}p\bigr)
   $$

   is a bijection of $G\times\mathbb{R}^n$ onto $G'\times\mathbb{R}^n$, and
   $\langle P,dQ\rangle=\langle P,Dg(q)dq\rangle=\langle p,dq\rangle$. If $g$ is of class $C^3$, then $\Psi$ is of class $C^2$, and it is
   canonical by the Lie condition. If $g$ is only of class $C^2$, then it is canonical by {prf:ref}`thm-generating-functions`(1), because
   $S(q,P)=\langle g(q),P\rangle$ generates it.
1. (Polar coordinates) For $n=2$ let $q=(r\cos\theta,r\sin\theta)$ with $r>0$ and $\theta$ in an open interval of length $2\pi$. By (1),
   with the inverse map of $g$, the momenta that belong to $(r,\theta)$ are

   $$
   p_r=p_1\cos\theta+p_2\sin\theta,\qquad p_\theta=-p_1r\sin\theta+p_2r\cos\theta=q_1p_2-q_2p_1 .
   $$

   Since $|p|^2=p_r^2+p_\theta^2/r^2$, the Hamiltonian $H=\frac{|p|^2}{2m}+V(|q|)$ of a central force has in these variables the form

   $$
   H=\frac1{2m}\Bigl(p_r^2+\frac{p_\theta^2}{r^2}\Bigr)+V(r) .
   $$

   It does not depend on $\theta$. So $p_\theta$, which is the angular momentum, is constant, and $r$ and $p_r$ solve a Hamiltonian system
   with one degree of freedom.
1. (Rotating coordinates) For $n=2$ and $c\in\mathbb{R}$ let $R(t)$ be the rotation of the plane by the angle $-ct$, and let
   $S(t,q,P)=\langle R(t)q,P\rangle$. It generates $Q=R(t)q$ and $P=R(t)p$. These are the coordinates of an observer who turns with the
   angular velocity $c$. Since $R'(t)R(t)^{-1}(Q_1,Q_2)=c\,(Q_2,-Q_1)$, the new Hamiltonian is

   $$
   K=H+\langle R'(t)q,P\rangle=H-c\,(Q_1P_2-Q_2P_1) .
   $$

   For $H=\frac{|p|^2}{2m}$ the equations for $K$ contain the centrifugal force and the Coriolis force.
1. Let $m,\omega>0$. For $n=1$ the map

   $$
   (\varphi,I)\mapsto(q,p)=\Bigl(\sqrt{\tfrac{2I}{m\omega}}\sin\varphi,\ \sqrt{2m\omega I}\cos\varphi\Bigr)\qquad(I>0)
   $$

   is injective if $\varphi$ is restricted to an open interval of length $2\pi$, and its derivative has the determinant
   $\cos^2\varphi+\sin^2\varphi=1$. So it is canonical, with the position $\varphi$ and the momentum $I$. The Hamiltonian
   $\frac{p^2}{2m}+\frac{m\omega^2q^2}2$ of the harmonic oscillator is $\omega I$ in these variables, and the equations are
   $\varphi'=\omega$ and $I'=0$. The number $2\pi I$ is the area that the orbit encloses. The variables $\varphi$ and $I$ are called
   *angle* and *action* variables.
:::

:::{prf:example} The oscillator by the Hamilton–Jacobi equation
:label: ex-oscillator-by-hamilton-jacobi

For $H=\frac{p^2}{2m}+\frac{m\omega^2q^2}2$ with $m,\omega>0$ we look for a complete solution $S(t,q,E)=w(q,E)-Et$ with the parameter
$\alpha=E>0$. The equation is

$$
\frac1{2m}\Bigl(\frac{\partial w}{\partial q}\Bigr)^2+\frac{m\omega^2q^2}2=E .
$$

On the set of the $(q,E)$ with $m\omega^2q^2<2E$ one solution is

$$
w(q,E)=\int_0^q\sqrt{2mE-m^2\omega^2x^2}\,dx ,\qquad\frac{\partial^2w}{\partial q\,\partial E}=\frac m{\sqrt{2mE-m^2\omega^2q^2}}\ne0 .
$$

The equation $\partial_ES=\beta$ is

$$
t+\beta=\int_0^q\frac{m\,dx}{\sqrt{2mE-m^2\omega^2x^2}}=\frac1\omega\arcsin\Bigl(q\sqrt{\tfrac{m\omega^2}{2E}}\Bigr) .
$$

So $q(t)=\sqrt{\frac{2E}{m\omega^2}}\sin(\omega(t+\beta))$ and $p(t)=\frac{\partial w}{\partial q}=\sqrt{2mE}\cos(\omega(t+\beta))$, as
long as the cosine is positive. These are the solutions of {prf:ref}`ex-oscillator-in-phase-space`(1) with the energy $E$.
:::

% history

The transformations of this page come from Hamilton's and Jacobi's method to integrate the equations of dynamics. In his essay of 1835
Hamilton considers the integral of $\sum\varpi\frac{\delta H}{\delta\varpi}-H$ along the motion, as a function of the time and of the
initial and final positions. He shows that its derivatives give the initial and final momenta, and that it satisfies two partial
differential equations, one for the final and one for the initial positions (arts. 4 and 6 of {cite}`Hamilton1835`). Jacobi shows in his
lectures that the second equation arises from the first one by the exchange of the initial and the final values, and that every solution of
the first one with $n$ arbitrary constants, apart from an additive one, gives solutions of the canonical equations by differentiation
(Lectures 19 and 20, pp. 143–160 of {cite}`Jacobi1866`). Before them Poisson had proved, in a memoir printed in 1818, that certain
expressions in the derivatives of the positions and the momenta with respect to two constants of integration do not depend on the time
(§ I, nos. 1–3 of {cite}`Poisson1816`). They are now called Lagrange brackets, and this is {prf:ref}`thm-hamiltonian-flows-are-canonical`(1)
for the equations of mechanics.

Cartan based the theory in 1922 on the form $\sum p_i\,\delta q_i-H\,\delta t$. He reports that Poincaré had considered closed curves of
simultaneous states, and he admits states at different times. He proves that the canonical equations are the only ones for which the
integral of this form along closed curves is invariant, and he derives from it the change of the variables, a generating function, and
Jacobi's theorem (Chapter I, §§ 4–15 of {cite}`CartanE1922`). The argument in the text with a variable time $T(\sigma)$ proves both
directions in this way.

Arnold and Avez define canonical maps by the invariance of $\oint p\,dq$ and derive from it the invariance of the form $dp\wedge dq$ and
the existence of a generating function (Appendix 32 of {cite}`ArnoldAvez1968`). With the theorem on the integral invariant, which they use
without a proof, they show that the map by which the orbits return to a surface of section is canonical (Appendix 31, pp. 230–232 of
{cite}`ArnoldAvez1968`). Lee, and Katok and Hasselblatt, treat symplectic maps and Hamiltonian flows on manifolds (Chapter 22 of
{cite}`Lee2013`; Section 5.5 of {cite}`KatokHasselblatt1995`). In the book of Teta a transformation is canonical if it carries every
Hamiltonian system to a Hamiltonian system. It is completely canonical if moreover it does not depend on the time and the Hamiltonian is
only expressed in the new variables (Definition 1.3 of {cite}`Teta2018`). {prf:ref}`thm-transformation-of-hamiltons-equations`(2) shows how
far the two notions differ. Teschl obtains the generating functions from the variational principle (Section 8.4 of {cite}`Teschl2012`). His
book is cited in the preliminary version that its author has posted. Hamiltonian matrices, whose definition does not mention mechanics,
have an extensive theory of their own, which Mehl surveys together with that of other matrices with a structure. He derives the symmetry of
the eigenvalues from a canonical form ({cite}`Mehl2015`).

% formalisation-note

The linked results are formalised in Mathlib and in Tau Ceti. The symplectic group and the Lie algebra of the Hamiltonian matrices are in
the files `LinearAlgebra/SymplecticGroup.lean` and `Algebra/Lie/Classical.lean` of Mathlib, where $-J$ is used instead of $J$. Tau Ceti, by
the Tau Ceti contributors, has the characteristic polynomial of symplectic matrices in `LinearAlgebra/Matrix/Charpoly/Symplectic.lean`.
Canonical transformations are in its folder `Geometry/Symplectic/Hamiltonian`, in the file `CanonicalTransformation.lean`, and so is the
flow of a Hamiltonian that depends on the time, in `TimeDependent.lean`. Generating functions are in the folder
`Geometry/Symplectic/Cotangent/GeneratingFunction`.
In these files the momenta are elements of the dual space, and the functions of the form $S(q,Q)$ are used first. Families of maps that
depend on the time, with their Hamiltonians, are in the folder `Geometry/Symplectic/Flux`. The integral invariant along curves of states at
different times, and complete solutions of the Hamilton–Jacobi equation, were not found.
