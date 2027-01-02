(sec-matrices-over-von-neumann-algebras)=
# Matrices over von Neumann algebras

A matrix with entries in a von Neumann algebra acts on a finite power of the Hilbert space of the algebra, and the orthogonal projection
onto its null space again has entries in the algebra. Because of these projections, systems of linear equations with coefficients in a von
Neumann algebra share many properties with systems over a field.

For example, let $f$ be a bounded measurable function on the interval $[0,1]$, and let $E$ be the set on which $f$ is $0$. The bounded
measurable functions $g$ with $fg=0$ are those that vanish almost everywhere outside $E$. They are the multiples of the characteristic
function of $E$, which is a projection in the von Neumann algebra $L^\infty([0,1])$. The algebra $C([0,1])$ of the continuous functions
contains no projections besides $0$ and $1$. There the functions $g$ with $fg=0$ are not the multiples of a projection if $f$ is, for
instance, the function $f(x)=\max(0,x-\tfrac12)$.

This page contains, as its main results, the theorem that the solutions of a homogeneous system of linear equations over a von Neumann
algebra $S$ are the multiples of a projection with entries in $S$ ({prf:ref}`prop-kernels-of-matrices-over-a-von-neumann-algebra`), the
consequence that finitely generated submodules of projective $S$-modules are projective
({prf:ref}`thm-von-neumann-algebras-are-semihereditary`), and the strong rank condition for von Neumann algebras with a tracial state: a
homogeneous system with more unknowns than equations has a nonzero solution
({prf:ref}`prop-strong-rank-condition-for-von-neumann-algebras`). Each of the usual rank conditions is equivalent to the existence of a
tracial state ({prf:ref}`thm-rank-conditions-for-von-neumann-algebras`).

It also contains the description of the operators with entries in a von Neumann algebra, with their polar decomposition
({prf:ref}`prop-matrices-over-a-von-neumann-algebra`); traces of matrices ({prf:ref}`prop-traces-of-matrices-over-a-von-neumann-algebra`);
semihereditary rings ({prf:ref}`def-semihereditary-ring`) and their description by matrices
({prf:ref}`prop-semihereditary-rings-and-kernels-of-matrices`); an example with functions on the interval
({prf:ref}`ex-matrices-over-algebras-of-functions`); and the von Neumann dimension of a finitely generated projective module
({prf:ref}`def-von-neumann-dimension-of-a-projective-module`) with its rules ({prf:ref}`prop-rules-for-the-von-neumann-dimension`).
[](#sec-flatness-of-group-von-neumann-algebras) applies these results to the von Neumann algebra of a group.

**Conventions.** On this page $S$ is a von Neumann algebra on a Hilbert space $H$ ({prf:ref}`def-von-neumann-algebra`). The algebra $S=0$ on
$H=0$ is allowed. Rings have a unit element, and modules are *right* modules unless it is said otherwise. The letters $k$, $m$, and $n$
stand for integers $\geq0$.

For a ring $R$, the set of the matrices with $m$ rows, $n$ columns, and entries in $R$ is $M_{m,n}(R)$, the ring $M_{n,n}(R)$ is $M_n(R)$,
and $1_n$ is its unit matrix. The elements of the right module $R^n$ are written as columns. A matrix $A\in M_{m,n}(R)$ gives the linear map
$R^n\to R^m$, $x\mapsto Ax$, with the image $AR^n$. Every linear map $R^n\to R^m$ has this form for exactly one $A$, whose columns are the
images of the unit vectors.

The elements of the Hilbert space $H^n$ are written as columns, too. Every bounded operator $H^n\to H^m$ is the multiplication by exactly
one matrix in $M_{m,n}(B(H))$. Under this correspondence the composition of operators is the product of matrices, and the adjoint of
$A=(a_{ij})$ is the matrix $A^*\in M_{n,m}(B(H))$ with the entry $a_{ji}^*$ at the place $(i,j)$. So a matrix $A\in M_{m,n}(S)$ acts on
$S^n$ and on $H^n$. Its *null space* is the closed subspace $\{\xi\in H^n:A\xi=0\}$ of $H^n$. A *projection* in $M_n(S)$ is a matrix $p$
with $p=p^*=p^2$, that is, the orthogonal projection of $H^n$ onto the closed subspace $p(H^n)$.

The map $x\mapsto x^*$ is additive on $S$ and satisfies $1^*=1$ and $(xy)^*=y^*x^*$, so it is an isomorphism of the ring $S$ onto the
opposite ring $S^{\mathrm{op}}$. Left modules over $S$ are right modules over $S^{\mathrm{op}}$. Therefore a property of rings that is
formulated with right modules holds for $S$ if and only if the corresponding property for left modules does.

(sec-operators-given-by-matrices)=
## Operators given by matrices

:::{prf:proposition} Operators with entries in a von Neumann algebra
:label: prop-matrices-over-a-von-neumann-algebra

For $t\in B(H)$ let $t^{(n)}\in M_n(B(H))$ be the matrix with $t$ at every place of the diagonal and $0$ elsewhere.

1. A matrix $A\in M_{m,n}(B(H))$ has all its entries in $S$ if and only if $At^{(n)}=t^{(m)}A$ for every $t$ in the commutant $S'$.
1. $M_n(S)$ is a von Neumann algebra on $H^n$, and its commutant is $\{t^{(n)}:t\in S'\}$.
1. Let $A\in M_{m,n}(S)$. Then the positive square root $|A|$ of $A^*A$ belongs to $M_n(S)$, and there is a matrix $v\in M_{m,n}(S)$ with
   $A=v|A|$ such that $v^*v$ is the projection of $H^n$ onto the orthogonal complement of the null space of $A$, and $vv^*$ is the
   projection of $H^m$ onto the closure of $A(H^n)$.
:::

:::{prf:proof}
(1) Let $A=(a_{ij})$. The matrix $At^{(n)}$ has the entry $a_{ij}t$ at the place $(i,j)$, and $t^{(m)}A$ has the entry $ta_{ij}$. So the
condition says that every $a_{ij}$ belongs to $S''$, and $S''=S$ by the double commutant theorem ({prf:ref}`thm-double-commutant`).

(2) For $n=0$ there is nothing to prove. Let $n\geq1$ and $D=\{t^{(n)}:t\in S'\}$. Since $S'$ is closed under $t\mapsto t^*$, so is $D$. By
(1), $M_n(S)$ is the commutant of $D$, and the commutant of a self-adjoint set is a von Neumann algebra
({prf:ref}`def-von-neumann-algebra`). By (1) again, $D$ is contained in the commutant of $M_n(S)$. Conversely, let $T=(t_{ij})$ commute with
every element of $M_n(S)$. For $1\leq k,l\leq n$ let $e_{kl}\in M_n(S)$ be the matrix with $1$ at the place $(k,l)$ and $0$ elsewhere. The
entry at the place $(i,l)$ is $t_{ik}$ in $Te_{kl}$, and it is $t_{ll}$ if $i=k$ and $0$ if $i\neq k$ in $e_{kl}T$. So $t_{ik}=0$ for $i\neq
k$, and $t_{kk}=t_{ll}$ for all $k$ and $l$. Hence $T=t^{(n)}$ with $t=t_{11}$. As $T$ commutes with $s^{(n)}$ for every $s\in S$, the
operator $t$ belongs to $S'$.

(3) Consider the matrix

$$
B=\begin{pmatrix}0&A\\0&0\end{pmatrix}\in M_{m+n}(S)
$$

as an operator on $H^{m+n}=H^m\oplus H^n$. Then

$$
B^*B=\begin{pmatrix}0&0\\0&A^*A\end{pmatrix},\qquad |B|=\begin{pmatrix}0&0\\0&|A|\end{pmatrix}.
$$

The formula for $|B|$ holds because a positive operator has only one positive square root ({prf:ref}`cor-square-root`). By
{prf:ref}`thm-polar-decomposition`, $|B|$ belongs to the C*-algebra generated by $B$, and $B=U|B|$ with a partial isometry $U$ in the von
Neumann algebra generated by $B$. The initial space of $U$ is the closure of the range of $|B|$, and its final space is the closure of the
range of $B$. By (2), $|B|$ and $U$ belong to $M_{m+n}(S)$. In particular $|A|\in M_n(S)$. The initial space of $U$ is contained in $0\oplus
H^n$, and the final space is contained in $H^m\oplus0$. So

$$
U=\begin{pmatrix}0&v\\0&0\end{pmatrix},\qquad U^*U=\begin{pmatrix}0&0\\0&v^*v\end{pmatrix},\qquad
UU^*=\begin{pmatrix}vv^*&0\\0&0\end{pmatrix}
$$

with $v\in M_{m,n}(S)$, and $B=U|B|$ gives $A=v|A|$. Since $U^*U$ and $UU^*$ are the projections onto the initial and the final space of
$U$, $v^*v$ is the projection onto the closure of $|A|(H^n)$, and $vv^*$ is the projection onto the closure of $A(H^n)$. Finally
$\||A|\xi\|^2=\langle A^*A\xi,\xi\rangle=\|A\xi\|^2$ for $\xi\in H^n$, so $|A|$ and $A$ have the same null space, and the closure of the
range of the self-adjoint operator $|A|$ is the orthogonal complement of its null space.
:::

See also {prf:ref}`prop-amplification-commutant` for the commutant of an amplification of any multiplicity, and
{prf:ref}`def-matrices-over-cstar-algebra` for matrices over C*-algebras.

:::{prf:proposition} Traces of matrices
:label: prop-traces-of-matrices-over-a-von-neumann-algebra

Let $\tau$ be a tracial state on $S$. For $x=(x_{ij})\in M_n(S)$ put

$$
\tau_n(x)=\sum_{i=1}^n\tau(x_{ii}).
$$

1. $\tau_n$ is linear, $\tau_n(1_n)=n$, and $\tau_n(x)\geq0$ for every positive $x\in M_n(S)$. If $\tau$ is faithful, $x\in M_n(S)$ is
   positive, and $\tau_n(x)=0$, then $x=0$.
1. $\tau_m(xy)=\tau_n(yx)$ for all $x\in M_{m,n}(S)$ and $y\in M_{n,m}(S)$.
:::

:::{prf:proof}
(1) The first two assertions hold because $\tau$ is linear with $\tau(1)=\|\tau\|=1$ ({prf:ref}`lem-positive-continuous`). A positive
element $x$ of the von Neumann algebra $M_n(S)$ has a positive square root $b=(b_{ij})$ in $M_n(S)$ ({prf:ref}`cor-square-root`), so
$x=b^*b$ and $x_{ii}=\sum_kb_{ki}^*b_{ki}$. Hence

$$
\tau_n(x)=\sum_{i,k}\tau(b_{ki}^*b_{ki})\geq0.
$$

If the sum is $0$, then each term is $0$. If moreover $\tau$ is faithful, then $b_{ki}^*b_{ki}=0$ for all $i$ and $k$, so $b=0$ and $x=0$.

(2) Let $\zeta$ be the imaginary unit. For $a,b\in S$ one has

$$
4\,b^*a=\sum_{k=0}^3\zeta^k(a+\zeta^kb)^*(a+\zeta^kb),\qquad 4\,ab^*=\sum_{k=0}^3\zeta^k(a+\zeta^kb)(a+\zeta^kb)^*.
$$

Since $\tau$ is linear and $\tau(z^*z)=\tau(zz^*)$ for every $z\in S$, it follows that $\tau(b^*a)=\tau(ab^*)$. Here $b$ can be replaced by
$b^*$, so $\tau(ba)=\tau(ab)$ for all $a,b\in S$. Therefore

$$
\tau_m(xy)=\sum_{i=1}^m\sum_{k=1}^n\tau(x_{ik}y_{ki})=\sum_{k=1}^n\sum_{i=1}^m\tau(y_{ki}x_{ik})=\tau_n(yx).
$$
:::

(sec-linear-equations-over-von-neumann-algebras)=
## Systems of linear equations

A matrix $A\in M_{m,n}(S)$ is the matrix of coefficients of a system of $m$ homogeneous linear equations in $n$ unknowns, written $Ax=0$.
Its solutions in $H^n$ form the null space of $A$, and those in $S^n$ form a submodule of the right module $S^n$. The next proposition
describes both by the same projection.

:::{prf:proposition} Solutions of linear equations over a von Neumann algebra
:label: prop-kernels-of-matrices-over-a-von-neumann-algebra

Let $A\in M_{m,n}(S)$, let $p$ be the projection of $H^n$ onto the null space of $A$, and let $q$ be the projection of $H^m$ onto the
closure of $A(H^n)$.

1. $p\in M_n(S)$ and $q\in M_m(S)$. A matrix $B\in M_{n,k}(S)$ satisfies $AB=0$ if and only if $pB=B$, and a matrix $C\in M_{k,m}(S)$
   satisfies $CA=0$ if and only if $Cq=0$. In particular

   $$
     \{x\in S^n:Ax=0\}=pS^n.
   $$
1. $S^n=pS^n\oplus(1_n-p)S^n$, and $x\mapsto Ax$ restricts to an isomorphism of $(1_n-p)S^n$ onto $AS^n$. The right modules $pS^n$ and
   $AS^n$ are finitely generated and projective.
1. There is a matrix $v\in M_{m,n}(S)$ with $v^*v=1_n-p$ and $vv^*=q$. The right modules $AS^n$ and $qS^m$ are isomorphic.
:::

:::{prf:proof}
Let $v\in M_{m,n}(S)$ be the matrix of {prf:ref}`prop-matrices-over-a-von-neumann-algebra`(3). The projection onto the orthogonal complement
of the null space of $A$ is $1_n-p$, so $v^*v=1_n-p$ and $vv^*=q$.

(1) It follows that $p=1_n-v^*v\in M_n(S)$ and $q=vv^*\in M_m(S)$. The equation $AB=0$ says that the operator $B\colon H^k\to H^n$ has its
values in the null space of $A$, which is $p(H^n)$, and this means $pB=B$. The equation $CA=0$ says that the operator $C$ vanishes on
$A(H^n)$. As $C$ is continuous, this holds if and only if $C$ vanishes on the closure $q(H^m)$, that is, $Cq=0$. The last assertion is the
case $k=1$ of the first one, since $\{x\in S^n:px=x\}=pS^n$.

(2) As $p$ is idempotent, {prf:ref}`prop-projective-modules-and-idempotent-matrices`(1) gives the decomposition of $S^n$ and shows that its
two summands are finitely generated and projective. By (1), the kernel of $x\mapsto Ax$ is $pS^n$. So the map is injective on $(1_n-p)S^n$,
and $A(1_n-p)S^n=AS^n$ since $Ap=0$.

(3) We have $(v-vv^*v)^*(v-vv^*v)=v^*v-2(v^*v)^2+(v^*v)^3=0$ because $v^*v$ is a projection. So $v=vv^*v$, that is, $v=qv=v(1_n-p)$. Hence
$x\mapsto vx$ maps $(1_n-p)S^n$ into $qS^m$, and $y\mapsto v^*y$ maps $qS^m$ into $(1_n-p)S^n$. The two maps are inverse to each other,
since $v^*vx=x$ for $x\in(1_n-p)S^n$ and $vv^*y=y$ for $y\in qS^m$. With (2) this gives $AS^n\cong qS^m$.
:::

By the last statement in (1), the solutions of $Ax=0$ in $S^n$ are the combinations of the $n$ columns of $p$. The module $AS^n$ is
contained in $qS^m$, because $qA=A$, and is isomorphic to it, but it can be smaller ({prf:ref}`ex-matrices-over-algebras-of-functions`(1)).

(sec-semihereditary-rings)=
## Finitely generated submodules of projective modules

:::{prf:definition} Semihereditary ring
:label: def-semihereditary-ring

A ring $R$ is *right semihereditary* if every finitely generated right ideal of $R$ is a projective right $R$-module, and it is *left
semihereditary* if every finitely generated left ideal of $R$ is a projective left $R$-module. It is *semihereditary* if it is both.
:::

:::{prf:proposition} Semihereditary rings and matrices
:label: prop-semihereditary-rings-and-kernels-of-matrices

For a ring $R$ the following conditions are equivalent.

1. $R$ is right semihereditary.
1. Every finitely generated submodule of a projective right $R$-module is projective.
1. For all $m,n$ and every $A\in M_{m,n}(R)$ there is an idempotent matrix $e\in M_n(R)$ with $\{x\in R^n:Ax=0\}=eR^n$.
1. For every $n$ and all $a_1,\dots,a_n\in R$ there is an idempotent matrix $e\in M_n(R)$ such that the solutions of the equation
   $a_1x_1+\dots+a_nx_n=0$ in $R^n$ are the elements of $eR^n$.
:::

:::{prf:proof}
(1) implies (2). Let $N$ be a finitely generated submodule of a projective module $P$. By
{prf:ref}`prop-projective-modules-are-direct-summands`(2) the module $P$ is a submodule of a free module. The finitely many generators of
$N$ have only finitely many coordinates that are not $0$, so $N$ is isomorphic to a submodule of $R^m$ for some $m$. We show by induction on
$m$ that every finitely generated submodule $N$ of $R^m$ is projective. For $m=0$ this is trivial. Let $m\geq1$, let $\pi\colon R^m\to R$ be
the last coordinate, and identify the kernel of $\pi$ with $R^{m-1}$. The right ideal $\pi(N)$ is finitely generated, hence projective by
(1). So the surjective map $\pi\colon N\to\pi(N)$ has a right inverse, and $N\cong(N\cap R^{m-1})\oplus\pi(N)$. As a direct summand of $N$,
the module $N\cap R^{m-1}$ is finitely generated, so it is projective by the induction hypothesis. Hence $N$ is projective
({prf:ref}`prop-projective-modules-are-direct-summands`(1)).

(2) implies (3). The module $AR^n$ is a finitely generated submodule of $R^m$, so it is projective. Hence the surjective map $R^n\to AR^n$,
$x\mapsto Ax$, has a right inverse $s\colon AR^n\to R^n$. The endomorphism $x\mapsto x-s(Ax)$ of $R^n$ has its values in the kernel
$K=\{x\in R^n:Ax=0\}$, because $A\,s(Ax)=Ax$, and it is the identity on $K$. So it is idempotent with image $K$, and its matrix $e$ is
idempotent with $eR^n=K$.

(3) implies (4), since (4) is the case $m=1$ of (3).

(4) implies (1). Let $I$ be a right ideal of $R$ with the generators $a_1,\dots,a_n$. The map $R^n\to I$, $x\mapsto a_1x_1+\dots+a_nx_n$, is
surjective. By (4) its kernel is $eR^n$ with an idempotent matrix $e\in M_n(R)$. Therefore $I\cong R^n/eR^n\cong(1_n-e)R^n$, which is a
projective module ({prf:ref}`prop-projective-modules-and-idempotent-matrices`(1)).
:::

:::{prf:theorem} Von Neumann algebras are semihereditary
:label: thm-von-neumann-algebras-are-semihereditary

Every von Neumann algebra $S$ is left and right semihereditary. Consequently the following hold for right $S$-modules, and likewise for left
$S$-modules.

1. Every finitely generated submodule of a projective module is projective.
1. If $M$ is the quotient of $S^m$ by a finitely generated submodule $P$, then $P$ is projective, so that $0\to P\to S^m\to M\to0$ is a
   resolution of $M$ by finitely generated projective modules.
:::

:::{prf:proof}
By {prf:ref}`prop-kernels-of-matrices-over-a-von-neumann-algebra`(1), $S$ satisfies condition (3) of
{prf:ref}`prop-semihereditary-rings-and-kernels-of-matrices`. So $S$ is right semihereditary, and (1) holds for right modules. As the ring
$S$ is isomorphic to its opposite ring, $S$ is left semihereditary, and (1) holds for left modules. Item (2) is a special case of (1).
:::

A C*-algebra need not be semihereditary, and in a von Neumann algebra a finitely generated ideal need not be a direct summand. Both
statements can be seen from functions on the interval.

:::{prf:example} Functions on the interval
:label: ex-matrices-over-algebras-of-functions

1. Let $S=L^\infty([0,1])$ for the Lebesgue measure, acting on $H=L^2([0,1])$ by multiplication, and let $f\in S$ be the function $f(x)=x$.
   For the matrix $A=(f)$ with one row and one column, the projections in {prf:ref}`prop-kernels-of-matrices-over-a-von-neumann-algebra` are
   $p=0$ and $q=1$. The ideal $AS=fS$ is isomorphic to $S$ but is different from $qS=S$, and the module $S/fS$ is not projective.
1. Let $g$ be the function $g(x)=\max(0,x-\tfrac12)$ in the ring $C([0,1])$ of the continuous functions $[0,1]\to\mathbb{C}$. The ideal of
   $C([0,1])$ generated by $g$ is not projective. So the C*-algebra $C([0,1])$ is not semihereditary.
:::

:::{prf:proof}
(1) The algebra $S$ of multiplication operators is a von Neumann algebra ({prf:ref}`thm-multiplication-masa`). If $\xi\in H$ and $f\xi=0$,
then $\xi=0$ almost everywhere. So $p=0$. The operator $f$ is self-adjoint, so the closure of its range is the orthogonal complement of its
null space, and $q=1$. By {prf:ref}`prop-kernels-of-matrices-over-a-von-neumann-algebra`(2) the map $x\mapsto fx$ is an isomorphism of $S$
onto $fS$. The function $1$ is not in $fS$, because $x\mapsto1/x$ is not essentially bounded. If $S/fS$ were projective, then the map $S\to
S/fS$ would have a right inverse, and $S=fS\oplus J$ for an ideal $J$. For $h\in J$ one has $fh\in fS\cap J=0$, hence $h=0$. So $J=0$ and
$fS=S$, a contradiction.

(2) Write $C=C([0,1])$. Suppose that $gC$ is projective. Then the surjective map $C\to gC$, $h\mapsto gh$, has a right inverse, and as in
the proof of {prf:ref}`prop-semihereditary-rings-and-kernels-of-matrices` its kernel is $eC$ for an idempotent element $e$ of $C$. A
continuous function $e$ with $e^2=e$ has its values in $\{0,1\}$, so it is constant because $[0,1]$ is connected. Hence the kernel is $0$ or
$C$. But it contains the function $x\mapsto\max(0,\tfrac12-x)$, which is not $0$, and it does not contain $1$ since $g\neq0$. This is a
contradiction.
:::

(sec-von-neumann-dimension)=
## The dimension of a projective module

A tracial state assigns a real number to every finitely generated projective module, in the same way as the trace of an idempotent matrix
over a field of characteristic $0$ is the dimension of its image.

:::{prf:definition} Von Neumann dimension
:label: def-von-neumann-dimension-of-a-projective-module

Let $\tau$ be a tracial state on $S$, let $P$ be a finitely generated projective right $S$-module, and choose $n$ and an idempotent matrix
$e\in M_n(S)$ with $P\cong eS^n$ ({prf:ref}`prop-projective-modules-and-idempotent-matrices`(1)). The *von Neumann dimension* of $P$ with
respect to $\tau$ is

$$
\dim_\tau(P)=\tau_n(e).
$$

It does not depend on the choice of $n$ and $e$. For if also $P\cong fS^m$ with an idempotent matrix $f\in M_m(S)$, then $ab=e$ and $ba=f$
for some $a\in M_{n,m}(S)$ and $b\in M_{m,n}(S)$ by {prf:ref}`prop-projective-modules-and-idempotent-matrices`(2), and $\tau_n(e)=\tau_m(f)$
by {prf:ref}`prop-traces-of-matrices-over-a-von-neumann-algebra`(2).
:::

:::{prf:proposition} Rules for the von Neumann dimension
:label: prop-rules-for-the-von-neumann-dimension

Let $\tau$ be a tracial state on $S$, and let $P$ and $Q$ be finitely generated projective right $S$-modules.

1. $\dim_\tau(S^n)=n$ and $\dim_\tau(P\oplus Q)=\dim_\tau(P)+\dim_\tau(Q)$, and isomorphic modules have the same dimension.
1. If $P$ is generated by $n$ elements, then $P\cong pS^n$ for a projection $p\in M_n(S)$, and $0\leq\dim_\tau(P)\leq n$.
1. For $A\in M_{m,n}(S)$ let $q$ be the projection of $H^m$ onto the closure of $A(H^n)$. Then

   $$
     \dim_\tau\{x\in S^n:Ax=0\}+\dim_\tau(AS^n)=n,\qquad\dim_\tau(AS^n)=\tau_m(q).
   $$
1. If there is an injective linear map $P\to Q$, then $\dim_\tau(P)\leq\dim_\tau(Q)$.
1. If $\tau$ is faithful and $\dim_\tau(P)=0$, then $P=0$.
:::

:::{prf:proof}
(1) The module $S^n$ belongs to the idempotent matrix $1_n$, and $\tau_n(1_n)=n$. If $P\cong eS^m$ and $Q\cong fS^n$, then $P\oplus Q$
belongs to the matrix with the diagonal blocks $e$ and $f$ ({prf:ref}`prop-projective-modules-and-idempotent-matrices`(3)), whose trace is
$\tau_m(e)+\tau_n(f)$. The last assertion is part of the definition.

(2) There is a surjective linear map $S^n\to P$, and it has a right inverse $s\colon P\to S^n$ because $P$ is projective
({prf:ref}`prop-projective-modules-are-direct-summands`(2)). The composite $S^n\to P\to S^n$ is an idempotent endomorphism with image
$s(P)\cong P$. Let $e\in M_n(S)$ be its matrix. Then $P\cong eS^n=\{x\in S^n:(1_n-e)x=0\}$, and by
{prf:ref}`prop-kernels-of-matrices-over-a-von-neumann-algebra`(1), applied to the matrix $1_n-e$, this module is $pS^n$ for a projection
$p\in M_n(S)$. So $\dim_\tau(P)=\tau_n(p)$. The projections $p$ and $1_n-p$ are positive, hence $\tau_n(p)\geq0$ and
$n-\tau_n(p)=\tau_n(1_n-p)\geq0$.

(3) With the notation of {prf:ref}`prop-kernels-of-matrices-over-a-von-neumann-algebra`, the first module is $pS^n$, and $AS^n$ is
isomorphic to $(1_n-p)S^n$ and to $qS^m$. So the dimensions are $\tau_n(p)$ and $\tau_n(1_n-p)=\tau_m(q)$, and $\tau_n(p)+\tau_n(1_n-p)=n$.

(4) By (2) there are projections $p\in M_n(S)$ and $f\in M_m(S)$ with $P\cong pS^n$ and $Q\cong fS^m$. Let $A\in M_{m,n}(S)$ be the matrix
of the composite

$$
S^n\to pS^n\cong P\to Q\cong fS^m\subseteq S^m,
$$

where the first map is $x\mapsto px$. The first map is surjective and the others are injective, so $AS^n\cong P$. By (3),
$\dim_\tau(P)=\tau_m(q)$, where $q$ is the projection onto the closure of $A(H^n)$. The columns of $A$ are in $fS^m$, so $fA=A$. Hence
$A(H^n)$ is contained in the closed subspace $f(H^m)$, and so is $q(H^m)$. Therefore $f-q$ is a projection, and
$\dim_\tau(Q)-\dim_\tau(P)=\tau_m(f)-\tau_m(q)=\tau_m(f-q)\geq0$.

(5) Let $p$ be as in (2). Then $p$ is positive and $\tau_n(p)=0$, so $p=0$ by
{prf:ref}`prop-traces-of-matrices-over-a-von-neumann-algebra`(1), and $P=0$.
:::

(sec-rank-conditions-for-von-neumann-algebras)=
## Rank conditions

The three rank conditions in {prf:ref}`def-rank-conditions` compare the sizes of finitely generated free modules. For von Neumann algebras
they turn out to be conditions on traces.

:::{prf:proposition} Strong rank condition for von Neumann algebras
:label: prop-strong-rank-condition-for-von-neumann-algebras

Let $S$ be a von Neumann algebra that has a tracial state. Then $S$ satisfies the left and the right strong rank condition: if there is an
injective linear map $S^n\to S^m$ of right modules, or of left modules, then $n\leq m$. So for $n>m$ and all $a_{ij}\in S$ each of the
systems of equations

$$
\sum_{j=1}^na_{ij}x_j=0\quad(1\leq i\leq m)\qquad\text{and}\qquad\sum_{j=1}^nx_ja_{ij}=0\quad(1\leq i\leq m)
$$

has a solution $(x_1,\dots,x_n)\neq0$ in $S^n$.
:::

:::{prf:proof}
Let $\tau$ be a tracial state on $S$, and let $A\in M_{m,n}(S)$ be the matrix of an injective linear map $S^n\to S^m$ of right modules. With
the notation of {prf:ref}`prop-kernels-of-matrices-over-a-von-neumann-algebra` we have $pS^n=0$. The columns of $p$ are elements of $pS^n$,
so $p=0$. By item (3) of that proposition there is $v\in M_{m,n}(S)$ such that $v^*v=1_n$ and $vv^*=q$ is a projection in $M_m(S)$. Since
$1_m-q$ is a projection, hence positive, {prf:ref}`prop-traces-of-matrices-over-a-von-neumann-algebra` gives

$$
n=\tau_n(1_n)=\tau_n(v^*v)=\tau_m(vv^*)=\tau_m(q)\leq\tau_m(1_m)=m.
$$

This is the right strong rank condition. As $S$ is isomorphic to its opposite ring, the left one holds as well.

For $n>m$ the linear map $S^n\to S^m$ of right modules with the matrix $(a_{ij})$ is therefore not injective, and an element $\neq0$ of its
kernel is a solution of the first system. The second system is treated in the same way with the linear map $S^n\to S^m$,
$(x_j)\mapsto\bigl(\sum_jx_ja_{ij}\bigr)_i$, of left modules.
:::

The existence of a tracial state cannot be left out. The following theorem shows that a von Neumann algebra without a tracial state fails
even the weakest rank condition.

:::{prf:theorem} Rank conditions for von Neumann algebras
:label: thm-rank-conditions-for-von-neumann-algebras

For a von Neumann algebra $S$ the following conditions are equivalent.

1. $S$ has a tracial state.
1. $S\neq0$, and $S$ is not properly infinite.
1. $S$ satisfies the right strong rank condition.
1. $S$ satisfies the left strong rank condition.
1. $S$ satisfies the rank condition.
1. $S$ has invariant basis number.

If they do not hold, then the right modules $S^m$ and $S^n$ are isomorphic for all $m,n\geq1$. A factor on a Hilbert space $H\neq0$
satisfies these conditions if and only if it is finite. In particular the algebra $B(H)$ of all bounded operators on a Hilbert space
$H\neq0$ satisfies them if and only if $H$ has finite dimension.
:::

:::{prf:proof}
(1) implies (3) and (4) by {prf:ref}`prop-strong-rank-condition-for-von-neumann-algebras`. By
{prf:ref}`prop-relations-between-the-rank-conditions`(1), condition (4) implies (5), and (5) implies (6). Conditions (3) and (4) are
equivalent because $S$ is isomorphic to its opposite ring.

(6) implies (2), and the assertion on $S^m$ and $S^n$. Suppose that (2) does not hold. We show that the right module $S^2$ is isomorphic to
$S$. Then $S^{n+1}\cong S^n$ for every $n\geq1$, so $S^m\cong S^n$ for all $m,n\geq1$, and (6) does not hold. This is trivial for $S=0$. Let
$S$ be properly infinite. By {prf:ref}`prop-infinite-projections`(2), $1=p_1+p_2$ with orthogonal projections $p_1$ and $p_2$ that are
equivalent to $1$. So there are $v_1,v_2\in S$ with $v_1^*v_1=v_2^*v_2=1$, $v_1v_1^*=p_1$, and $v_2v_2^*=p_2$
({prf:ref}`def-mvn-equivalence`). Then $v_1^*v_2=v_1^*(v_1v_1^*)(v_2v_2^*)v_2=v_1^*p_1p_2v_2=0$, and likewise $v_2^*v_1=0$. Hence the linear
maps

$$
S^2\to S,\quad(a,b)\mapsto v_1a+v_2b,\qquad\text{and}\qquad S\to S^2,\quad c\mapsto(v_1^*c,v_2^*c),
$$

are inverse to each other, because $v_1v_1^*+v_2v_2^*=1$.

(2) implies (1). By {prf:ref}`thm-type-decomposition` there is a central projection $z$ of $S$ such that $Sz$ is finite and $S(1-z)$ is
properly infinite, where one of the two summands may be $0$. If $z=0$, then $S$ is properly infinite or $0$, against (2). So $Sz$ is a
finite von Neumann algebra that is not $0$. By {prf:ref}`cor-semifinite-traces` it has a separating family of tracial states. The family is
not empty since $Sz\neq0$. Let $\sigma$ be one of its members, and put $\tau(x)=\sigma(xz)$ for $x\in S$. Then $\tau$ is linear and positive
with $\tau(1)=\sigma(z)=1$, so it is a state of $S$ ({prf:ref}`lem-positive-continuous`), and
$\tau(x^*x)=\sigma((xz)^*(xz))=\sigma((xz)(xz)^*)=\tau(xx^*)$ because $z$ is central.

A factor on a Hilbert space $H\neq0$ is not $0$ and has no central projections besides $0$ and $1$. So it is finite or properly infinite by
{prf:ref}`thm-type-decomposition`. If it is properly infinite, then (2) does not hold. If it is finite, then it has a tracial state by
{prf:ref}`cor-semifinite-traces`, so (1) holds. The algebra $B(H)$ with $H\neq0$ is a factor, and it is finite if and only if its unit has
finite rank ({prf:ref}`def-finite-projection`).
:::

So a von Neumann algebra $S$ with invariant basis number satisfies both strong rank conditions, which is false for rings in general
({prf:ref}`ex-rings-with-different-rank-conditions`).

% history

Murray and von Neumann measured the projections of a factor by numbers in 1936 (Theorems VII and VIII of {cite}`MurrayvonNeumann1936`); see
{prf:ref}`thm-dimension-function`. In 1951 Kaplansky continued a study of projections begun by Rickart in 1946 {cite:p}`Rickart1946`, and
proved that in an AW*-algebra the right annihilator of any subset is the right ideal generated by a projection (Theorem 2.3, p. 237 of
{cite}`Kaplansky1951Projections`). For a von Neumann algebra this contains the case of one unknown in
{prf:ref}`prop-kernels-of-matrices-over-a-von-neumann-algebra`(1). Rings with the corresponding properties for idempotents are now called
Rickart rings and Baer rings, and every von Neumann algebra is a Baer $*$-ring (pp. 260 and 265 of {cite}`Lam1999`).

The equivalence of the first two conditions in {prf:ref}`prop-semihereditary-rings-and-kernels-of-matrices` rests on a theorem that Lam
credits to Albrecht ((2.29) and (2.30), p. 43 of {cite}`Lam1999`). Lam presents as results of Small that a ring $R$ is right semihereditary
if and only if every matrix ring $M_n(R)$ is a right Rickart ring, and that the property passes to matrix rings ((7.62) and (7.63), p. 267
of {cite}`Lam1999`). A left semihereditary ring need not be right semihereditary, by an example of Chase (p. 261 of {cite}`Lam1999`). For
von Neumann algebras the involution excludes this.

A Rickart C*-algebra is a C*-algebra with a unit in which the right annihilator of every element is the right ideal generated by a
projection. Ara and Goldstein proved in 1993 that the matrix algebras over a Rickart C*-algebra are Rickart C*-algebras (Theorem 3.4, pp.
267–269 of {cite}`AraGoldstein1993`). With the result of Small and a result of Kaplansky on the C*-algebras whose principal right ideals
are projective they deduced that a C*-algebra is semihereditary if and only if it is a Rickart C*-algebra (Corollary 3.7, p. 270 of
{cite}`AraGoldstein1993`).

Lück proved in 1997 that finite von Neumann algebras are semihereditary {cite:p}`Lueck1997`. Lück's preprint on the dimension of arbitrary
modules reports this and states that Pardo pointed out the result for all von Neumann algebras: these algebras are Baer $*$-rings by the
book of Berberian {cite:p}`Berberian1972`, and the theorem of Ara and Goldstein applies to them (Section 2, proof of Theorem 0.6 of
{cite}`Lueck1997Dimension`). The same proof is in Lück's survey, where an elementary argument for the von Neumann algebra of a group is
added: the kernel of a matrix is the image of a projection, because the projection onto the null space of an equivariant operator is
equivariant (Theorem 1.6 and Remark 1.7 of {cite}`Lueck2009`). The proof on this page extends this argument to all von Neumann algebras by
means of the polar decomposition. A proof for matrices with one row, by the spectral projection of $A^*A$ at $0$, is in a preprint of
Lupini, which has not been refereed (Lemma 3.4 of {cite}`LupiniFlatness2026`).

The dimension of finitely generated projective modules, defined by the trace of an idempotent matrix, is in these texts of Lück (Definition
1.6 of {cite}`Lueck1997Dimension`; Definition 1.9 of {cite}`Lueck2009`). Lück extended it to all modules over a finite von Neumann algebra
with a trace, for the study of $L^2$-Betti numbers (Theorem 0.6 of {cite}`Lueck1997Dimension`). The survey states the theorem for group von
Neumann algebras, and refers for the proof to the published paper {cite:p}`Lueck1998` and to the book {cite:p}`Lueck2002`, see (Theorem 1.11
of {cite}`Lueck2009`).

Kropholler and Lorensen use this dimension to show that an injective linear map $\mathbb{C}[G]^{n+1}\to\mathbb{C}[G]^n$ does not stay
injective over the von Neumann algebra of $G$ (proof of Corollary A, p. 11 of {cite}`KrophollerLorensen2019`), and Lupini's preprint
excludes injective linear maps $S^n\to S^{n-1}$ over this algebra $S$ by the same dimension (Lemma 3.2 of {cite}`LupiniFlatness2026`).
{prf:ref}`prop-strong-rank-condition-for-von-neumann-algebras` contains the property of the von Neumann algebra that these arguments need.
Gipson characterised the C*-algebras with invariant basis number by the order of the class of the unit in $K_0$, and gave $B(H)$, for $H$ of
infinite dimension, and the Cuntz algebra $\mathcal{O}_2$ as examples without it (Theorem 3.2 and Section 4 of {cite}`Gipson2015`); the
isomorphism of $S^2$ and $S$ in the proof of {prf:ref}`thm-rank-conditions-for-von-neumann-algebras` is the one given there for
$\mathcal{O}_2$. The facts on the type decomposition and on traces are taken from Blackadar's book (III.1.3.5, III.1.4.1, and III.2.5.8 of
{cite}`Blackadar2006`).

% formalisation-note

The formalisation links on this page point to Tau Ceti, by the Tau Ceti contributors. Operators with entries in a star subalgebra of $B(H)$
are in `TauCeti/Analysis/VonNeumannAlgebra/MatrixAmplification.lean`, the projection onto the null space of an element of a von Neumann
algebra and its polar decomposition are in `TauCeti/Analysis/VonNeumannAlgebra/Polar.lean`, its absolute value is in
`TauCeti/Analysis/VonNeumannAlgebra/Modulus.lean`, and the trace of a square matrix is in
`TauCeti/Analysis/CStarAlgebra/Trace/Matrix/Basic.lean`. The code covers square matrices and single operators. It contains neither
semihereditary rings nor the modules, the dimension, and the rank conditions for von Neumann algebras that are treated here.
