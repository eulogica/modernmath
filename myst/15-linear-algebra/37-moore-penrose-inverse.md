(sec-moore-penrose-inverse)=
# Moore–Penrose inverse

The Moore–Penrose inverse $A^+$ of a real or complex matrix $A$ is a substitute for the inverse that exists for every matrix, also for
matrices that are not square and for those that are not invertible. The vector $A^+b$ is the shortest one among all vectors $x$ for which
$\|Ax-b\|$ is as small as possible. For example,

$$
A=\begin{pmatrix}1&2\\2&4\end{pmatrix}\qquad\text{has}\qquad A^+=\frac1{25}\begin{pmatrix}1&2\\2&4\end{pmatrix}.
$$

The system $Ax=\binom10$ has no solution, and $A^+\binom10=\frac1{25}\binom12$ is the shortest vector that comes closest to one. The map
$A\mapsto A^+$ is not continuous: a small change of $A$ that raises the rank makes the entries of $A^+$ very large.

This page contains the following statements.

- {prf:ref}`thm-penrose-equations` and {prf:ref}`def-moore-penrose-inverse`: four equations that determine $A^+$, and its form
  in terms of the singular value decomposition.
- {prf:ref}`prop-geometry-of-the-moore-penrose-inverse`: $AA^+$ and $A^+A$ as orthogonal projections.
- {prf:ref}`prop-rules-for-the-moore-penrose-inverse`: rules for adjoints, unitary factors, and Hermitian matrices.
- {prf:ref}`prop-full-rank-factorisation`: formulas for matrices of full rank and for a product of such matrices.
- {prf:ref}`thm-linear-systems-and-the-moore-penrose-inverse`: solutions and best approximate solutions of a linear system.
- {prf:ref}`prop-matrix-equation-axb`: the matrix equation $AXB=C$.
- {prf:ref}`thm-pseudoinverse-of-a-product`: when $(AB)^+=B^+A^+$ holds.
- {prf:ref}`thm-tikhonov-regularisation`: approximation of $A^+$ by inverses of positive definite matrices.
- {prf:ref}`thm-perturbation-of-the-moore-penrose-inverse`: bounds for the change of $A^+$.
- {prf:ref}`cor-continuity-of-the-moore-penrose-inverse`: continuity where the rank is constant.
- {prf:ref}`thm-iteration-for-the-moore-penrose-inverse`: an iteration that uses only products of matrices.
- {prf:ref}`ex-moore-penrose-inverse`: vectors, matrices of rank $1$, a line through three points, and a discontinuity.

**Conventions.** All matrices are complex, and $m,n,q,l\geq1$. As on the page on the singular value decomposition,
$\langle x,y\rangle=y^*x$ and $\|x\|=(x^*x)^{1/2}$ for vectors, $\|A\|$ is the operator norm of a matrix,
$\|A\|_F=\operatorname{tr}(A^*A)^{1/2}$ is its Frobenius norm, and $s_1(A)\geq s_2(A)\geq\dots$ are its singular values. The matrix
$\operatorname{diag}(a_1,\dots,a_p)\in M_{m,n}(\mathbb{C})$, $p=\min(m,n)$, has the entry $a_i$ at $(i,i)$ and the entries $0$ elsewhere. A
singular value decomposition of $A\in M_{m,n}(\mathbb{C})$ is a factorisation $A=USV^*$ with unitary matrices $U$ and $V$ and
$S=\operatorname{diag}(s_1(A),\dots,s_p(A))$ ({prf:ref}`thm-singular-value-decomposition`). The rank of $A$ is the number of the
positive singular values. For a subspace $M$ of $\mathbb{C}^n$ let $P_M$ be the matrix of the orthogonal projection onto $M$. The image of
$A$ is $\operatorname{im}A=\{Ax:x\in\mathbb{C}^n\}$.

(sec-definition-of-the-moore-penrose-inverse)=
## Definition and rules

:::{prf:theorem} Penrose equations
:label: thm-penrose-equations

For every $A\in M_{m,n}(\mathbb{C})$ there is exactly one matrix $X\in M_{n,m}(\mathbb{C})$ with

$$
AXA=A,\qquad XAX=X,\qquad(AX)^*=AX,\qquad(XA)^*=XA.
$$

Let $r$ be the rank of $A$, and let $A=USV^*$ be a singular value decomposition. Then

$$
X=VS^+U^*\qquad\text{for}\qquad S^+=\operatorname{diag}\big(s_1(A)^{-1},\dots,s_r(A)^{-1},0,\dots,0\big),
$$

where the matrix $S^+$ has $n$ rows and $m$ columns.
:::

:::{prf:proof}
*Existence.* The matrices $SS^+\in M_m(\mathbb{C})$ and $S^+S\in M_n(\mathbb{C})$ are diagonal, with $r$ entries $1$ followed by
entries $0$. So $SS^+S=S$ and $S^+SS^+=S^+$, and $SS^+$ and $S^+S$ are Hermitian. For $X=VS^+U^*$ we have $AX=USS^+U^*$ and $XA=VS^+SV^*$,
and the four equations follow.

*Uniqueness.* Let $X$ and $Y$ satisfy the equations. Then $AX=(AYA)X=(AY)(AX)$. The adjoint of this equation is
$AX=(AX)(AY)=(AXA)Y=AY$. In the same way $XA=X(AYA)=(XA)(YA)$, and the adjoint is $XA=(YA)(XA)=Y(AXA)=YA$. Hence
$X=XAX=(YA)X=Y(AX)=YAY=Y$.
:::

:::{prf:definition} Moore–Penrose inverse
:label: def-moore-penrose-inverse

The matrix $X$ in {prf:ref}`thm-penrose-equations` is the *Moore–Penrose inverse* or *pseudoinverse* $A^+$ of $A$.
:::

If $A$ is invertible, then $A^+=A^{-1}$, since $A^{-1}$ satisfies the four equations. The zero matrix with $m$ rows and $n$ columns has the
zero matrix with $n$ rows and $m$ columns as its Moore–Penrose inverse.

:::{prf:proposition} Projections and singular values
:label: prop-geometry-of-the-moore-penrose-inverse

Let $A\in M_{m,n}(\mathbb{C})$ have the rank $r$.

1. We have $AA^+=P_{\operatorname{im}A}$ and $A^+A=P_{(\ker A)^\perp}=P_{\operatorname{im}A^*}$.
1. We have $\operatorname{im}A^+=\operatorname{im}A^*=(\ker A)^\perp$ and $\ker A^+=\ker A^*=(\operatorname{im}A)^\perp$. The matrix $A$
   maps $(\ker A)^\perp$ bijectively to $\operatorname{im}A$, and $A^+$ is the inverse of this map on $\operatorname{im}A$ and $0$ on
   $(\operatorname{im}A)^\perp$.
1. The rank of $A^+$ is $r$, and $s_i(A^+)=1/s_{r+1-i}(A)$ for $i\leq r$. If $A\neq0$, then $\|A^+\|=1/s_r(A)$.
:::

:::{prf:proof}
Let $A=USV^*$ be a singular value decomposition with the columns $u_i$ of $U$ and $v_i$ of $V$. By {prf:ref}`thm-penrose-equations`

$$
\begin{aligned}
A&=\sum_{i=1}^rs_i(A)u_iv_i^*,&\qquad A^+&=\sum_{i=1}^rs_i(A)^{-1}v_iu_i^*,\\
AA^+&=\sum_{i=1}^ru_iu_i^*,&\qquad A^+A&=\sum_{i=1}^rv_iv_i^*.
\end{aligned}
$$

The vectors $u_1,\dots,u_r$ are an orthonormal basis of $\operatorname{im}A=(\ker A^*)^\perp$, and $v_1,\dots,v_r$ are one of
$\operatorname{im}A^*=(\ker A)^\perp$ ({prf:ref}`prop-singular-vectors-and-norms`(1)). This gives (1) and the first statement of
(2). The matrix $A$ maps $v_i$ to $s_i(A)u_i$ for $i\leq r$, and $A^+$ maps $u_i$ to $s_i(A)^{-1}v_i$ for $i\leq r$ and to $0$ for $i>r$.
So (2) holds. For (3) we reverse the order of the first $r$ columns of $U$ and of $V$ in $A^+=VS^+U^*$. This gives a singular value
decomposition of $A^+$ with the diagonal entries $s_r(A)^{-1}\geq\dots\geq s_1(A)^{-1}$ and zeros.
:::

:::{prf:proposition} Rules
:label: prop-rules-for-the-moore-penrose-inverse

Let $A\in M_{m,n}(\mathbb{C})$.

1. We have $(A^+)^+=A$ and $(A^*)^+=(A^+)^*$. If $A$ is real, then $A^+$ is real. For $\lambda\in\mathbb{C}$ with $\lambda\neq0$ we have
   $(\lambda A)^+=\lambda^{-1}A^+$.
1. If $P\in M_m(\mathbb{C})$ and $Q\in M_n(\mathbb{C})$ are unitary, then $(PAQ)^+=Q^*A^+P^*$.
1. We have $A^+=(A^*A)^+A^*=A^*(AA^*)^+$ and $(A^*A)^+=A^+(A^+)^*$.
1. If $H\in M_n(\mathbb{C})$ is Hermitian, then there is a polynomial $f$ with real coefficients such that $H^+=f(H)$. So $H^+$ is
   Hermitian, and it commutes with every matrix that commutes with $H$. If $H$ is positive semidefinite, then so is $H^+$. If $H$ is an
   orthogonal projection, then $H^+=H$.
:::

:::{prf:proof}
(1) The four equations for $X$ and $A$ are symmetric in $A$ and $X$, so $(A^+)^+=A$. If $A=USV^*$ is a singular value decomposition, then
$A^*=VS^{\mathsf T}U^*$ is one, and $(A^*)^+=U(S^{\mathsf T})^+V^*=(VS^+U^*)^*$. For real $A$ the matrices $U$ and $V$ can be chosen real
({prf:ref}`thm-singular-value-decomposition`(3)). The last statement is clear from the equations.

(2) The matrix $X=Q^*A^+P^*$ satisfies the four equations for $PAQ$. For instance $(PAQ)X=PAA^+P^*$ is Hermitian.

(3) Let $A=USV^*$ as above. Then $A^*A=VS^{\mathsf T}SV^*$, and $(A^*A)^+=V(S^{\mathsf T}S)^+V^*$ by (2). So the three equations follow
from

$$
(S^{\mathsf T}S)^+S^{\mathsf T}=S^+=S^{\mathsf T}(SS^{\mathsf T})^+\qquad\text{and}\qquad(S^{\mathsf T}S)^+=S^+(S^+)^{\mathsf T},
$$

which one checks on the diagonal entries.

(4) Let $H=VDV^*$ with a unitary matrix $V$ and a real diagonal matrix $D$ ({prf:ref}`thm-finite-dimensional-spectral-theorem`). Let
$D^+$ be the diagonal matrix with the entries $1/d$ for the entries $d\neq0$ of $D$ and $0$ for $d=0$. Then $VD^+V^*$ satisfies the four
equations for $H$, so $H^+=VD^+V^*$. There is a real polynomial $f$ with $f(0)=0$ and $f(d)=1/d$ for the finitely many nonzero entries $d$
of $D$, and then $f(H)=Vf(D)V^*=H^+$. The other statements are clear.
:::

:::{prf:proposition} Full rank
:label: prop-full-rank-factorisation

Let $A\in M_{m,n}(\mathbb{C})$ have the rank $r$.

1. If $r=n$, then $A^*A$ is invertible, $A^+=(A^*A)^{-1}A^*$, and $A^+A=1_n$.
1. If $r=m$, then $AA^*$ is invertible, $A^+=A^*(AA^*)^{-1}$, and $AA^+=1_m$.
1. If $r\geq1$, then there are matrices $F\in M_{m,r}(\mathbb{C})$ and $G\in M_{r,n}(\mathbb{C})$ of rank $r$ with $A=FG$. For all such
   matrices

   $$
   A^+=G^+F^+=G^*(GG^*)^{-1}(F^*F)^{-1}F^*.
   $$
:::

:::{prf:proof}
(1) The matrix $A^*A\in M_n(\mathbb{C})$ has the rank $n$ ({prf:ref}`prop-rank-of-gram-matrices`). The formula is
{prf:ref}`prop-rules-for-the-moore-penrose-inverse`(3), and it implies $A^+A=1_n$. Item (2) is (1) for $A^*$.

(3) Let the columns of $F$ be a basis of $\operatorname{im}A$. Every column of $A$ is a linear combination of the columns of $F$, so $A=FG$
for some $G\in M_{r,n}(\mathbb{C})$, and the rank of $G$ is at least that of $A$. Now let $A=FG$ be any factorisation of this kind. Then
$F^+F=1_r=GG^+$ by (1) and (2). So $X=G^+F^+$ satisfies $AX=FF^+$ and $XA=G^+G$, which are Hermitian, and $AXA=FF^+FG=A$ and
$XAX=G^+GG^+F^+=X$.
:::

(sec-linear-equations-and-the-moore-penrose-inverse)=
## Linear equations

:::{prf:theorem} Linear systems and least squares
:label: thm-linear-systems-and-the-moore-penrose-inverse

Let $A\in M_{m,n}(\mathbb{C})$ and $b\in\mathbb{C}^m$.

1. The system $Ax=b$ has a solution if and only if $AA^+b=b$.
1. The number $\|Ax-b\|$ is minimal exactly for the vectors $x=A^+b+(1_n-A^+A)z$ with $z\in\mathbb{C}^n$, and the minimum is
   $\|(1_m-AA^+)b\|$. In particular, these are all solutions of $Ax=b$ if there is one.
1. Among the vectors $x$ in (2) the vector $A^+b$ is the only one of minimal norm.
1. Let $B\in M_{m,q}(\mathbb{C})$. Among the matrices $X\in M_{n,q}(\mathbb{C})$ for which $\|AX-B\|_F$ is minimal, $A^+B$ is the only
   one for which $\|X\|_F$ is minimal. In particular this holds for $A^+$ itself, with $q=m$ and $B=1_m$.
:::

:::{prf:proof}
(1) We have $AA^+b=b$ if and only if $b\in\operatorname{im}A$, by {prf:ref}`prop-geometry-of-the-moore-penrose-inverse`(1).

(2) The vector $(1_m-AA^+)b$ is orthogonal to $\operatorname{im}A$, and $Ax-AA^+b\in\operatorname{im}A$. So

$$
\|Ax-b\|^2=\|A(x-A^+b)\|^2+\|(1_m-AA^+)b\|^2.
$$

This is minimal if and only if $x-A^+b\in\ker A$. By {prf:ref}`prop-geometry-of-the-moore-penrose-inverse`(1) $1_n-A^+A$ is the
orthogonal projection onto $\ker A$, so $\ker A=\{(1_n-A^+A)z:z\in\mathbb{C}^n\}$.

(3) As $A^+b\in(\ker A)^\perp$, we have $\|x\|^2=\|A^+b\|^2+\|x-A^+b\|^2$ for all $x$ in (2).

(4) The squares of the two norms are the sums of $\|Ax_j-b_j\|^2$ and of $\|x_j\|^2$ over the columns $x_j$ of $X$ and $b_j$ of $B$. So (2)
and (3) apply to each column.
:::

The vectors $x$ in (2) are also the solutions of the *normal equations* $A^*Ax=A^*b$, that is, the vectors with $A^*(b-Ax)=0$ (compare
{prf:ref}`prop-least-squares`).

:::{prf:proposition} The equation $AXB=C$
:label: prop-matrix-equation-axb

Let $A\in M_{m,n}(\mathbb{C})$, $B\in M_{l,q}(\mathbb{C})$, and $C\in M_{m,q}(\mathbb{C})$. There is a matrix $X\in M_{n,l}(\mathbb{C})$
with $AXB=C$ if and only if $AA^+CB^+B=C$. In this case the solutions are the matrices

$$
X=A^+CB^++Z-A^+AZBB^+\qquad(Z\in M_{n,l}(\mathbb{C})).
$$
:::

:::{prf:proof}
If $AXB=C$, then $AA^+CB^+B=AA^+AXBB^+B=AXB=C$. Conversely, if $AA^+CB^+B=C$, then $X=A^+CB^+$ is a solution. The other solutions are the
sums of this one and the solutions of $AZB=0$. For every $Z$ we have $A(Z-A^+AZBB^+)B=AZB-AZB=0$, and if $AZB=0$, then $Z=Z-A^+AZBB^+$.
:::

:::{prf:theorem} Moore–Penrose inverse of a product
:label: thm-pseudoinverse-of-a-product

Let $A\in M_{m,n}(\mathbb{C})$ and $B\in M_{n,q}(\mathbb{C})$. The following are equivalent.

- (a) $(AB)^+=B^+A^+$.
- (b) $\operatorname{im}(A^*AB)\subseteq\operatorname{im}B$ and $\operatorname{im}(BB^*A^*)\subseteq\operatorname{im}A^*$.
- (c) $A^*A$ commutes with $BB^+$, and $BB^*$ commutes with $A^+A$.

In particular, $(AB)^+=B^+A^+$ holds if $A$ has the rank $n$ and $B$ has the rank $n$, if $A^*A=1_n$, if $BB^*=1_n$, and if $B=A^*$.
:::

:::{prf:proof}
Let $H=A^*A$, $K=BB^*$, $P=A^+A=P_{\operatorname{im}A^*}$, and $Q=BB^+=P_{\operatorname{im}B}$. By
{prf:ref}`prop-rules-for-the-moore-penrose-inverse`(1) and (3) we have $A^+=H^+A^*$, $(A^+)^*=AH^+$, $B^+=B^*K^+$, and
$(B^+)^*=K^+B$. Moreover $HP=H=PH$ and $P=H^+H$, and similarly $KQ=K=QK$ and $Q=KK^+$.

*(b) and (c) are equivalent.* As $\operatorname{im}(HB)=\operatorname{im}(HQ)$, the first inclusion in (b) says that $QHQ=HQ$. If this
holds, then the adjoint equation is $QHQ=QH$, and $HQ=QH$. Conversely, $HQ=QH$ implies $QHQ=HQ$. The second inclusion says that $PKP=KP$,
and is in the same way equivalent to $KP=PK$.

*(c) implies (a).* Let $X=B^+A^+$. The matrix $Q$ commutes with $H$, so it commutes with $H^+$
({prf:ref}`prop-rules-for-the-moore-penrose-inverse`(4)) and with $P=H^+H$. In the same way $P$ commutes with $K^+$. So

$$
\begin{aligned}
ABX&=AQA^+=AQH^+A^*=AH^+QA^*\\
&=(A^+)^*QA^*=(AQA^+)^*=(ABX)^*,
\end{aligned}
$$

and

$$
XAB=B^+PB=B^*K^+PB=B^*PK^+B=B^*P(B^+)^*=(XAB)^*.
$$

Moreover $ABXAB=AQPB=APQB=AB$ and $XABX=B^+PQA^+=B^+QPA^+=B^+A^+=X$.

*(a) implies (c).* Let $X=B^+A^+$ be the Moore–Penrose inverse of $AB$. Then $AQA^+=ABX$ is Hermitian, so $AQA^+=(A^+)^*QA^*$. We
multiply this by $A^*$ from the left and by $A$ from the right, and get $HQP=PQH$, since $A^*(A^+)^*=(A^+A)^*=P$. Moreover $AB=ABXAB=AQPB$
gives $PQ=PQPQ$ after the multiplication by $A^+$ and $B^+$. So $(PQP)^2=PQPQP=PQP$. For $x\in\mathbb{C}^n$ we get

$$
\|QPx\|^2=\langle PQPx,x\rangle=\langle(PQP)^2x,x\rangle=\|PQPx\|^2,
$$

so $QPx$ and its projection $PQPx$ have the same norm. Hence $QPx=PQPx$ for all $x$, that is, $QP=PQP$, and by taking adjoints $PQ=PQP=QP$.
Therefore $HQ=HPQ=HQP=PQH=QPH=QH$. The second statement in (c) is the first one for the matrices $B^*$ and $A^*$ in place of $A$ and $B$,
which satisfy $(B^*A^*)^+=((AB)^+)^*=(A^*)^+(B^*)^+$.

*Special cases.* If $A$ has the rank $n$, then $\operatorname{im}A^*=\mathbb{C}^n$, and if $B$ has the rank $n$, then
$\operatorname{im}B=\mathbb{C}^n$. If $A^*A=1_n$, then the first inclusion in (b) is clear, and the second one holds since the rank of $A$
is $n$. The case $BB^*=1_n$ is similar. If $B=A^*$, then both images in (b) are $\operatorname{im}(A^*AA^*)\subseteq\operatorname{im}A^*$.
:::

For $A=\begin{pmatrix}1&0\end{pmatrix}$ and $B=\binom11$ we have $AB=1$ and $(AB)^+=1$, but $B^+A^+=\frac12$.

(sec-perturbation-of-the-moore-penrose-inverse)=
## Approximation and perturbation

:::{prf:theorem} Regularisation
:label: thm-tikhonov-regularisation

Let $A\in M_{m,n}(\mathbb{C})$ and $\varepsilon>0$.

1. We have $(A^*A+\varepsilon1_n)^{-1}A^*=A^*(AA^*+\varepsilon1_m)^{-1}$ and

   $$
   \|A^+-(A^*A+\varepsilon1_n)^{-1}A^*\|\leq\varepsilon\|A^+\|^3.
   $$

   So $A^+$ is the limit of $(A^*A+\varepsilon1_n)^{-1}A^*$ for $\varepsilon\to0$.
1. For $b\in\mathbb{C}^m$ the vector $x_\varepsilon=(A^*A+\varepsilon1_n)^{-1}A^*b$ is the only one for which
   $\|Ax-b\|^2+\varepsilon\|x\|^2$ is minimal.
:::

:::{prf:proof}
(1) The first equation follows from $A^*(AA^*+\varepsilon1_m)=(A^*A+\varepsilon1_n)A^*$, where both matrices in parentheses are positive
definite. Let $A=USV^*$ be a singular value decomposition, let $r$ be the rank of $A$, and let $s_i=s_i(A)$. Then

$$
A^+-(A^*A+\varepsilon1_n)^{-1}A^*=V\operatorname{diag}(c_1,\dots,c_r,0,\dots,0)U^*
$$

with

$$
c_i=\frac1{s_i}-\frac{s_i}{s_i^2+\varepsilon}=\frac\varepsilon{s_i(s_i^2+\varepsilon)}\leq\frac\varepsilon{s_r^3}\qquad(i\leq r).
$$

If $r\geq1$, then $1/s_r=\|A^+\|$, and if $A=0$, then both sides are $0$.

(2) The number is $\|\tilde Ax-\tilde b\|^2$ for the matrix $\tilde A=\binom A{\sqrt\varepsilon1_n}$ of rank $n$ and $\tilde b=\binom b0$.
By {prf:ref}`thm-linear-systems-and-the-moore-penrose-inverse`(2) and {prf:ref}`prop-full-rank-factorisation`(1) the minimum is
attained only at $\tilde A^+\tilde b=(\tilde A^*\tilde A)^{-1}\tilde A^*\tilde b=x_\varepsilon$.
:::

The replacement of $A^+b$ by $x_\varepsilon$ is known as *Tikhonov regularisation*. It is used if $A$ has very small positive singular
values, since then $A^+b$ depends strongly on errors in $b$.

:::{prf:theorem} Perturbation
:label: thm-perturbation-of-the-moore-penrose-inverse

Let $A,B\in M_{m,n}(\mathbb{C})$, and let $E=B-A$.

1. We have

   $$
   \begin{aligned}
   B^+-A^+=-B^+EA^+&+B^+(B^+)^*E^*(1_m-AA^+)\\
   &+(1_n-B^+B)E^*(A^+)^*A^+.
   \end{aligned}
   $$

   In particular $\|B^+-A^+\|\leq3\max(\|A^+\|,\|B^+\|)^2\|E\|$.
1. Let $A\neq0$, $\operatorname{rank}B\leq\operatorname{rank}A$, and $\|A^+\|\,\|E\|<1$. Then
   $\operatorname{rank}B=\operatorname{rank}A$, and

   $$
   \|B^+\|\leq\frac{\|A^+\|}{1-\|A^+\|\,\|E\|}\qquad\text{and}\qquad\|B^+-A^+\|\leq\frac{3\|A^+\|^2\|E\|}{(1-\|A^+\|\,\|E\|)^2}.
   $$

1. If $\operatorname{rank}B>\operatorname{rank}A$, then $\|B^+\|\geq1/\|E\|$.
:::

:::{prf:proof}
(1) By expanding the products we see that

$$
B^+-A^+=-B^+(B-A)A^++B^+(1_m-AA^+)-(1_n-B^+B)A^+.
$$

We have $B^+=B^+(BB^+)^*=B^+(B^+)^*B^*$ and $A^*(1_m-AA^+)=((1_m-AA^+)A)^*=0$, so the second term is $B^+(B^+)^*E^*(1_m-AA^+)$. In the same
way $A^+=(A^+A)^*A^+=A^*(A^+)^*A^+$ and $(1_n-B^+B)B^*=0$, so the third term is $(1_n-B^+B)E^*(A^+)^*A^+$. Orthogonal projections have norm
at most $1$. This gives the bound.

(2) Let $r=\operatorname{rank}A$. By {prf:ref}`thm-perturbation-of-singular-values`(1) and
{prf:ref}`prop-geometry-of-the-moore-penrose-inverse`(3) $s_r(B)\geq s_r(A)-\|E\|=\|A^+\|^{-1}-\|E\|>0$. So the rank of $B$ is $r$,
and $\|B^+\|=1/s_r(B)$ has the given bound, which is at least $\|A^+\|$. The second bound follows from (1).

(3) Let $r=\operatorname{rank}A$ and $t=\operatorname{rank}B$. Then $s_t(B)\leq s_{r+1}(B)\leq s_{r+1}(A)+\|E\|=\|E\|$, and
$\|B^+\|=1/s_t(B)$.
:::

:::{prf:corollary} Continuity
:label: cor-continuity-of-the-moore-penrose-inverse

Let $A_1,A_2,\dots$ be matrices in $M_{m,n}(\mathbb{C})$ that converge to $A$. The following are equivalent.

- (a) The matrices $A_k^+$ converge to $A^+$.
- (b) The sequence of the norms $\|A_k^+\|$ is bounded.
- (c) There is a number $k_0$ with $\operatorname{rank}A_k=\operatorname{rank}A$ for all $k\geq k_0$.
:::

:::{prf:proof}
Clearly (a) implies (b). Assume (b), and let $r=\operatorname{rank}A$. By {prf:ref}`thm-perturbation-of-the-moore-penrose-inverse`(3)
$\operatorname{rank}A_k\leq r$ for all large $k$, since otherwise the norms $\|A_k^+\|\geq1/\|A_k-A\|$ are unbounded. If $r\geq1$, then
$s_r(A_k)\geq s_r(A)-\|A_k-A\|>0$ for all large $k$, so $\operatorname{rank}A_k\geq r$. This proves (c). If (c) holds and $A\neq0$, then
(a) follows from {prf:ref}`thm-perturbation-of-the-moore-penrose-inverse`(2). If (c) holds and $A=0$, then $A_k=0$ for $k\geq k_0$.
:::

:::{prf:theorem} An iteration for the Moore–Penrose inverse
:label: thm-iteration-for-the-moore-penrose-inverse

Let $A\in M_{m,n}(\mathbb{C})$ with $A\neq0$, let $r$ be the rank of $A$, and let $0<w<2/\|A\|^2$. Let $X_0=wA^*$ and

$$
X_{k+1}=X_k(2\cdot1_m-AX_k)\quad(k\geq0),\qquad q=\max_{1\leq i\leq r}|1-ws_i(A)^2|.
$$

Then $0\leq q<1$ and $\|A^+-X_k\|\leq\|A^+\|\,q^{2^k}$ for all $k\geq0$. For $w=2/(s_1(A)^2+s_r(A)^2)$ we have
$q=(\kappa^2-1)/(\kappa^2+1)$ with $\kappa=s_1(A)/s_r(A)=\|A\|\,\|A^+\|$, and this is the smallest value of $q$.
:::

:::{prf:proof}
Let $A=USV^*$ be a singular value decomposition, and let $s_i=s_i(A)$. We show that $X_k=V\operatorname{diag}(x_{k,1},\dots,x_{k,p})U^*$
with $x_{k,i}=0$ for $i>r$ and

$$
1-s_ix_{k,i}=(1-ws_i^2)^{2^k}\qquad(i\leq r).
$$

This is clear for $k=0$, where $x_{0,i}=ws_i$. If it holds for $k$, then $X_{k+1}$ has the same form with
$x_{k+1,i}=x_{k,i}(2-s_ix_{k,i})$, and $1-s_ix_{k+1,i}=(1-s_ix_{k,i})^2$. So the matrix $A^+-X_k$ is
$V\operatorname{diag}(c_1,\dots,c_r,0,\dots,0)U^*$ with $|c_i|=s_i^{-1}|1-s_ix_{k,i}|\leq\|A^+\|q^{2^k}$. Since $0<ws_i^2<2$, we have
$q<1$. The function $s\mapsto1-ws^2$ is monotone, so $q$ is the maximum of $|1-ws_1^2|$ and $|1-ws_r^2|$. For $w=2/(s_1^2+s_r^2)$ both
numbers are $(s_1^2-s_r^2)/(s_1^2+s_r^2)$. For a smaller $w$ the second number is greater, and for a greater $w$ the first one.
:::

:::{prf:example} Vectors, a line, and a discontinuity
:label: ex-moore-penrose-inverse

1. For $v\in\mathbb{C}^n$ with $v\neq0$ we have $v^+=v^*/\|v\|^2$ by {prf:ref}`prop-full-rank-factorisation`(1). For
   $u\in\mathbb{C}^m$ and $v\in\mathbb{C}^n$ with $u,v\neq0$ the matrix $uv^*$ of rank $1$ has

   $$
   (uv^*)^+=(v^*)^+u^+=\frac1{\|u\|^2\|v\|^2}vu^*
   $$

   by {prf:ref}`prop-full-rank-factorisation`(3). For $u=v=\binom12$ this is the matrix at the beginning of this page.
1. We look for the line $y=c+dx$ that comes closest to the points $(0,1)$, $(1,2)$, and $(2,4)$, in the sense that the sum of the
   squares of the errors $c+dx_i-y_i$ is minimal. So we minimise $\|A\binom cd-b\|$ for

   $$
   A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix},\qquad b=\begin{pmatrix}1\\2\\4\end{pmatrix},\qquad
   A^+=\frac16\begin{pmatrix}5&2&-1\\-3&0&3\end{pmatrix},
   $$

   where $A^+=(A^*A)^{-1}A^*$. The only solution is $A^+b=\binom{5/6}{3/2}$, that is, $y=\frac56+\frac32x$. The errors are $-\frac16$,
   $\frac13$, and $-\frac16$.
1. Let $A_t=\begin{pmatrix}1&0\\0&t\end{pmatrix}$ for $t\in\mathbb{R}$. Then $A_t^+=\begin{pmatrix}1&0\\0&1/t\end{pmatrix}$ for
   $t\neq0$, but $A_0^+=A_0$. So $A_t^+$ does not converge for $t\to0$. For the same reason a computed value of $A^+$ is reliable only if it
   is known which of the small singular values of $A$ are $0$.
:::

% history

The name refers to papers of Moore of 1920 and of Penrose of 1955 (Section 7 of
{cite}`Stewart1993`). Textbooks of numerical analysis use $A^+$ for problems of least squares:
Atkinson defines it by the singular value decomposition, and gives the four equations, the limit
in {prf:ref}`thm-tikhonov-regularisation`(1), and the lack of continuity as problems (Section 9.7,
pp. 635–636, and Problems 27 to 29, pp. 655–656 of {cite}`Atkinson1989`). Higham defines it by the
four equations (Problem 19.3, p. 412 of {cite}`Higham1996`), and Axler by the restriction of the
linear map to the orthogonal complement of its kernel (6.68, p. 221 of {cite}`Axler2024`). A
bibliography on pseudoinverses by Nashed and Rall contains 1776 works that were published up to
1976 (Section 19.9, p. 409 of {cite}`Higham1996`).

% formalisation-note

The links point to files of Tau Ceti (by the Tau Ceti contributors). The directory
`TauCeti/Analysis/InnerProductSpace` contains the four equations as a relation between two linear maps of inner product spaces,
the uniqueness, the definition by the singular values, and the rules for adjoints. The directory `TauCeti/Analysis/Matrix`
contains the case of positive semidefinite real matrices. The least squares solutions, with the one of least norm, are in the directory
`LeastSquares` of `TauCeti/Analysis/InnerProductSpace`, and the regularisation is in `TauCeti/Analysis/InverseProblems/Tikhonov.lean`, both
without the Moore–Penrose inverse. No declaration was found for {prf:ref}`thm-pseudoinverse-of-a-product`, for the perturbation bounds, or
for the iteration.
