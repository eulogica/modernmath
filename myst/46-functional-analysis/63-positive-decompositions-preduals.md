(sec-positive-decompositions-preduals)=
# Positive decompositions in preduals

Every self-adjoint normal functional on a von Neumann algebra is a difference of two positive
ones. This entry determines when the two can be chosen as Lipschitz functions of the given
functional, for the norm of the predual: exactly when the algebra is subhomogeneous, that is, a
finite direct sum of matrix algebras over abelian von Neumann algebras. In particular, the
self-adjoint trace-class operators on an infinite-dimensional Hilbert space cannot be written as
differences of positive ones in a Lipschitz way. Everything rests on one estimate for matrices,
which shows that the least Lipschitz constant of a majorant ([](#sec-lipschitz-decompositions))
on the self-adjoint $n\times n$ matrices with the trace norm tends to infinity with $n$. The
infinite-dimensional cases are deduced from the estimate for matrices.

(sec-trace-norm-majorants)=
## Self-adjoint matrices with the trace norm

:::{prf:definition}
:label: def-trace-norm-majorant-constant

For $n\geq1$ let $\mathcal{T}_n$ be the real Banach space of the self-adjoint matrices in
$M_n$ with the trace norm $\|A\|_1=\operatorname{Tr}|A|$, ordered by the cone of the positive
matrices, and let $c_n=\lambda(\mathcal{T}_n)$ be its majorant constant
({prf:ref}`def-lipschitz-decomposition`): the infimum of the Lipschitz constants of the
maps $q\colon\mathcal{T}_n\to\mathcal{T}_n$ with $q(A)\geq A$ and $q(A)\geq-A$ for every $A$.
:::

:::{prf:proposition}
:label: prop-trace-norm-majorant-constants

For every $n\geq1$ we have $1\leq c_n\leq n$ and $c_n\leq c_{n+1}$, and there is a majorant
$q$ on $\mathcal{T}_n$ with $q(0)=0$ and Lipschitz constant $c_n$. Moreover $c_1=1$, and
$c_n>1$ for $n\geq2$.
:::

:::{prf:proof}
The map $A\mapsto\|A\|_1 1$ is a majorant with Lipschitz constant $n$, so $c_n\leq n$. The
extension of matrices by a zero row and column, and the compression to the first $n$
coordinates, are positive contractions $\mathcal{T}_n\to\mathcal{T}_{n+1}$ and
$\mathcal{T}_{n+1}\to\mathcal{T}_n$, and the second is a left inverse of the first; so
$c_n\leq c_{n+1}$ by {prf:ref}`prop-decomposition-retract`.

Let $(q_j)$ be a sequence of majorants on $\mathcal{T}_n$ whose Lipschitz constants converge to
$c_n$. By {prf:ref}`lem-majorant-normalisation` we may assume that $q_j(0)=0$. For every $A$ the
sequence $(q_j(A))_j$ is bounded. Let $q(A)$ be its limit along a free ultrafilter on
$\mathbb{N}$, the same for all $A$. Since the cone is closed, $q$ is a majorant, and $q(0)=0$. Its
Lipschitz constant is at most $c_n$, hence equal to $c_n$. If $q$ is any majorant with $q(0)=0$
and $A\geq0$, then $\|q(A)\|_1=\operatorname{Tr}q(A)\geq\operatorname{Tr}A=\|A\|_1$, so $q$ has
Lipschitz constant at least $1$. So $c_n\geq1$, and $c_1=1$.

By monotonicity it remains to show that $c_2>1$. Suppose that $c_2=1$, and let $q$ be a majorant
on $\mathcal{T}_2$ with $q(0)=0$ and Lipschitz constant $1$. Let $A\in\mathcal{T}_2$, and write
matrices in an orthonormal basis of eigenvectors of $A$. Since $q(A)\geq A$ and $q(A)\geq-A$,
we have $q(A)_{ii}\geq|A_{ii}|$ for $i=1,2$, and since

$$
 \operatorname{Tr}q(A)=\|q(A)\|_1\leq\|A\|_1=|A_{11}|+|A_{22}|,
$$

equality holds. If $A_{ii}\geq0$, then the positive matrix $q(A)-A$ has $i$-th diagonal entry
$0$, so its $i$-th row and column vanish; if $A_{ii}<0$, the same holds for $q(A)+A$. So $q(A)$ is
diagonal in this basis and $q(A)=|A|$. But $A\mapsto|A|$ does not have Lipschitz constant $1$ on
$\mathcal{T}_2$. Indeed, let

$$
 A=\begin{pmatrix}3&0\\0&-1\end{pmatrix},\qquad
 B=\begin{pmatrix}4&1\\1&0\end{pmatrix}.
$$

Then $\|B-A\|_1=2$, and

$$
 |B|-|A|=\frac1{\sqrt5}\begin{pmatrix}9&2\\2&1\end{pmatrix}
 -\begin{pmatrix}3&0\\0&1\end{pmatrix}
$$

has trace $2\sqrt5-4$ and determinant $4-12/\sqrt5<0$. The trace norm of a self-adjoint
$2\times2$ matrix with negative determinant is the difference of its eigenvalues, whose square is
the square of the trace minus four times the determinant. So

$$
 \||B|-|A|\|_1^2=(2\sqrt5-4)^2-16+\frac{48}{\sqrt5}=20-\frac{32}{\sqrt5}>4,
$$

a contradiction.
:::

The following lemma replaces a majorant by one that commutes with the unitary group.

:::{prf:lemma}
:label: lem-equivariant-majorant

Let $N\geq1$, and suppose that $\mathcal{T}_N$ has a majorant with Lipschitz constant at most $T$.
Then it has a majorant $Q$ with Lipschitz constant at most $T$ such that $Q(0)=0$ and
$Q(UAU^*)=UQ(A)U^*$ for every $A\in\mathcal{T}_N$ and every unitary matrix $U\in M_N$. For such a
$Q$, if $A$ is diagonal, then $Q(A)$ is diagonal; and

$$
 \|HQ(A)-Q(A)H\|_1\leq T\|HA-AH\|_1
$$

for all $A,H\in\mathcal{T}_N$.
:::

:::{prf:proof}
By {prf:ref}`lem-majorant-normalisation` there is a majorant $q$ with $q(0)=0$ and Lipschitz
constant at most $T$. Let $\mu$ be the Haar probability measure on the compact group $U(N)$ of the
unitary matrices ({prf:ref}`thm-haar`), and put

$$
 Q(A)=\int_{U(N)}W^*q(WAW^*)W\,d\mu(W).
$$

Since $W^*q(WAW^*)W\geq W^*(\pm WAW^*)W=\pm A$, the map $Q$ is a majorant, and $Q(0)=0$. The trace
norm is unitarily invariant, so $Q$ has Lipschitz constant at most $T$. For $U\in U(N)$, the
substitution of $WU^*$ for $W$ gives

$$
 \begin{aligned}
 Q(UAU^*)&=\int_{U(N)}W^*q(WUAU^*W^*)W\,d\mu(W)\\
 &=\int_{U(N)}UW^*q(WAW^*)WU^*\,d\mu(W)=UQ(A)U^*.
 \end{aligned}
$$

If $A$ is diagonal, it commutes with the diagonal unitary matrices, so $Q(A)$ commutes with them
and is diagonal. For the last inequality we pass to commutators. Let $A,H\in\mathcal{T}_N$ and
$U_t=e^{itH}$ for $t\in\mathbb{R}$. Then

$$
 \|U_tQ(A)U_t^*-Q(A)\|_1=\|Q(U_tAU_t^*)-Q(A)\|_1\leq T\|U_tAU_t^*-A\|_1.
$$

Dividing by $|t|$ and letting $t\to0$ we get the last inequality, since the derivative of
$U_tBU_t^*$ at $t=0$ is $i(HB-BH)$.
:::

:::{prf:theorem} Growth of the majorant constants
:label: thm-majorant-constants-growth

Let $T\geq1$, and put

$$
 r=4T+2,\qquad k=\lceil e^{\pi T+2}\rceil,\qquad
 F(T)=2k+\Bigl\lceil\frac{2r^k}{r-1}\Bigr\rceil.
$$

If $N\geq F(T)$, then no majorant on $\mathcal{T}_N$ has Lipschitz constant at most $T$. Hence
$c_n\to\infty$ as $n\to\infty$.
:::

:::{prf:proof}
Suppose that $N\geq F(T)$ and that there is such a majorant, and let $Q$ be as in
{prf:ref}`lem-equivariant-majorant`. Let $a_i=r^{-i}$ for
$1\leq i\leq k$, and let
$A\in\mathcal{T}_N$ be the diagonal matrix with diagonal entries
$a_1,\dots,a_k,-a_1,\dots,-a_k,0,\dots,0$. Then $Q(A)$ is diagonal; let
$d_1^+,\dots,d_k^+,d_1^-,\dots,d_k^-$ be its first $2k$ diagonal entries.

We first show that $a_i\leq d_i^\pm\leq2Ta_i$. The first inequality holds because $Q(A)\geq A$ and
$Q(A)\geq-A$. For the second, let $B$ be the matrix obtained from $A$ by replacing the entry $a_i$,
or the entry $-a_i$, by $0$. The kernel of $B$ has dimension $N-2k+1$, and $B$ commutes with every
unitary matrix that is the identity on the orthogonal complement of this kernel. So $Q(B)$, which is
diagonal, has the same diagonal entry $\delta$ at all $N-2k+1$ coordinates of the kernel. As $Q(B)$
is positive and $Q(0)=0$,

$$
 (N-2k+1)\delta\leq\operatorname{Tr}Q(B)=\|Q(B)\|_1\leq T\|B\|_1\leq2T\sum_{j=1}^kr^{-j}
 \leq\frac{2T}{r-1}.
$$

Since $N-2k\geq2r^k/(r-1)$, we get $\delta\leq Tr^{-k}\leq Ta_i$. The difference of the entries of
$Q(A)$ and $Q(B)$ at the coordinate that was changed is at most
$\|Q(A)-Q(B)\|_1\leq T\|A-B\|_1=Ta_i$, so $d_i^\pm\leq Ta_i+\delta\leq2Ta_i$.

Next, let $m$ be the real $k\times k$ matrix with entries

$$
 m_{ij}=\frac{d_i^+-d_j^-}{a_i+a_j},
$$

and for $W\in M_k$ let $m\circ W$ be the matrix with entries $m_{ij}W_{ij}$. We claim that
$\|m\circ W\|\leq T\|W\|$ for the operator norm. Let $Z\in M_k$, and let $H\in\mathcal{T}_N$ be the
matrix with blocks $Z$ and $Z^*$ in the positions $(1,2)$ and $(2,1)$ for the decomposition
$\mathbb{C}^N=\mathbb{C}^k\oplus\mathbb{C}^k\oplus\mathbb{C}^{N-2k}$, and $0$ elsewhere. Then $HA-AH$
has the block $-V$ in the position $(1,2)$ and $V^*$ in the position $(2,1)$, where
$V_{ij}=(a_i+a_j)Z_{ij}$, and $0$ elsewhere, so $\|HA-AH\|_1=2\|V\|_1$. Similarly
$\|HQ(A)-Q(A)H\|_1=2\|V'\|_1$ with $V'_{ij}=(d_i^+-d_j^-)Z_{ij}$, that is, $V'=m\circ V$. So
{prf:ref}`lem-equivariant-majorant` gives $\|m\circ V\|_1\leq T\|V\|_1$, and $V$ is an arbitrary
matrix in $M_k$, since $a_i+a_j>0$. The claim follows by duality: since $m$ is real,
$\operatorname{Tr}((m\circ W)^*V)=\operatorname{Tr}(W^*(m\circ V))$ for all $V,W\in M_k$, and
$\|m\circ W\|$ is the supremum of the absolute value of the left side over the $V$ with
$\|V\|_1\leq1$.

We apply the claim to the matrix $W$ with entries $W_{ii}=0$ and $W_{ij}=1/(j-i)$ for $i\neq j$. Its
norm is at most $\pi$: the function $h(\theta)=i(\theta-\pi)$ on $(0,2\pi)$ has Fourier
coefficients $\hat h(0)=0$ and $\hat h(l)=-1/l$ for $l\neq0$, so $W$ is the matrix, with respect to
the orthonormal vectors $e^{i\theta},\dots,e^{ik\theta}$ of
$L^2((0,2\pi),\tfrac{d\theta}{2\pi})$, of the compression to their span of the operator of
multiplication by $h$, and $|h|\leq\pi$. Hence $\|m\circ W\|\leq\pi T$.

On the other hand, if $i<j$, then $a_j\leq a_i/r$, and the bounds for $d_i^+$ and $d_j^-$ give

$$
 m_{ij}\geq\frac{a_i-2Ta_j}{a_i+a_j}\geq\frac{r-2T}{r+1}=\frac{2T+2}{4T+3}>\frac12.
$$

If $i>j$, we get in the same way

$$
 m_{ij}\leq\frac{2Ta_i-a_j}{a_i+a_j}\leq\frac{2T-r}{r+1}<-\frac12.
$$

So every entry of $m\circ W$ off the diagonal is at least $\tfrac1{2|i-j|}$, and the diagonal is
$0$. For the unit vector $v=k^{-1/2}(1,\dots,1)$ we obtain

$$
 \pi T\geq\langle(m\circ W)v,v\rangle\geq\frac1k\sum_{l=1}^{k-1}\frac{k-l}l
 =\sum_{l=1}^{k-1}\frac1l-\frac{k-1}k\geq\log k-1\geq\pi T+1,
$$

a contradiction. So $c_N>T$ for $N\geq F(T)$, because $c_N$ is attained
({prf:ref}`prop-trace-norm-majorant-constants`).
:::

:::{prf:corollary}
:label: cor-majorant-constants-rates

There are constants $c,C>0$ such that $c\log\log n\leq c_n\leq C\log n$ for all sufficiently large
$n$; every $c<1/\pi$ is possible in the first inequality.
:::

:::{prf:proof}
Let $F$ be the function of {prf:ref}`thm-majorant-constants-growth`. As $T\to\infty$,

$$
 \log\log F(T)=\pi T+O(\log\log T).
$$

Let $0<c<1/\pi$ and $T=c\log\log n$. If $n$ is large enough, then $T\geq1$ and
$\log\log F(T)\leq\log\log n$, so $c_n>T$. For the second inequality, $A\mapsto|A|$ is a majorant,
and there is a constant $C$ with
$\||A|-|B|\|_1\leq C\log n\,\|A-B\|_1$ for all self-adjoint $n\times n$ matrices $A$ and $B$ and all
$n\geq2$; this estimate is used here without proof.
:::

For the majorant $A\mapsto|A|$ the order $\log n$ is the right one, but this does not bound
$c_n$ from below. The estimates of {prf:ref}`cor-majorant-constants-rates` leave open the order
of growth of $c_n$, and in particular whether $c_n\geq a\log n$ for some $a>0$ and all
sufficiently large $n$.

(sec-ordered-preduals)=
## The predual as an ordered Banach space

:::{prf:definition}
:label: def-ordered-predual

Let $M$ be a von Neumann algebra. A normal functional $\varphi\in M_*$ is *self-adjoint* if
$\varphi(x^*)=\overline{\varphi(x)}$ for every $x\in M$, and *positive* if $\varphi(x)\geq0$ for
every $x\in M_+$. The self-adjoint normal functionals form a closed real subspace
$M_{*,\mathrm{sa}}$ of $M_*$. It is an ordered Banach space, whose cone consists of the positive
normal functionals; this cone is normal with constant $1$, because $\|\varphi\|=\varphi(1)$ if
$\varphi$ is positive ({prf:ref}`lem-positive-continuous`). The cone is generating: if $M$ acts on $H$,
then $\varphi\in M_{*,\mathrm{sa}}$ is of the form $\varphi(x)=\operatorname{Tr}(Sx)$ for a trace-class
operator $S$ on $H$ ({prf:ref}`thm-normal-functionals`), which can be replaced by its self-adjoint
part $\tfrac12(S+S^*)$, and then $\varphi$ is the difference of the positive functionals given by the
positive and negative parts of $S$. For instance, $B(H)_{*,\mathrm{sa}}$ is the space of the self-adjoint
trace-class operators on $H$, with the trace norm and the cone of the positive operators, and
$(M_n)_{*,\mathrm{sa}}=\mathcal{T}_n$.
:::

:::{prf:lemma}
:label: lem-matrix-units-predual-retract

Let $M$ be a von Neumann algebra with a C*-subalgebra isomorphic to $M_n$, where $n\geq1$. There are
positive linear contractions $\iota\colon\mathcal{T}_n\to M_{*,\mathrm{sa}}$ and
$P\colon M_{*,\mathrm{sa}}\to\mathcal{T}_n$ with $P\iota(A)=A$ for every $A\in\mathcal{T}_n$. Hence
$c_n\leq\lambda(M_{*,\mathrm{sa}})$.
:::

:::{prf:proof}
Let $M$ act on the Hilbert space $H$, let $\theta\colon M_n\to M$ be an injective
$*$-homomorphism, and let $e_{ij}\in M$ be the images of the standard matrix units. Let $\xi$ be a
unit vector in $e_{11}H$. The vectors $\xi_i=e_{i1}\xi$ are orthonormal, and
$\langle\theta(a)\xi_j,\xi_i\rangle=a_{ij}$ for $a\in M_n$. For $A\in\mathcal{T}_n$ let

$$
 \iota(A)(x)=\sum_{i,j}A_{ji}\langle x\xi_j,\xi_i\rangle,\qquad x\in M,
$$

that is, $\iota(A)(x)=\operatorname{Tr}(A\,V^*xV)$ for the isometry
$V\colon\mathbb{C}^n\to H$ with $V\varepsilon_i=\xi_i$, where $(\varepsilon_i)$ is the standard
basis of $\mathbb{C}^n$. This is a normal functional
({prf:ref}`thm-normal-functionals`), with $\|\iota(A)\|\leq\|A\|_1$; it is self-adjoint, and
positive if $A\geq0$. For $\varphi\in M_{*,\mathrm{sa}}$ let $P(\varphi)$ be the matrix with
$\operatorname{Tr}(P(\varphi)a)=\varphi(\theta(a))$ for every $a\in M_n$. It is self-adjoint,
positive if $\varphi$ is positive, and $\|P(\varphi)\|_1\leq\|\varphi\|$ since $\theta$ is
contractive. Finally
$\operatorname{Tr}(P(\iota(A))a)=\operatorname{Tr}(A\,V^*\theta(a)V)=\operatorname{Tr}(Aa)$ for
every $a\in M_n$, so $P\iota(A)=A$. The last statement follows from
{prf:ref}`prop-decomposition-retract`.
:::

:::{prf:lemma} Matrix fields
:label: lem-matrix-field-predual

Let $k\geq1$, and let $Z$ be an abelian von Neumann algebra. There are a localizable measure space
$(\Omega,\nu)$ and an isomorphism of $M_k(Z)$ onto the algebra $L^\infty(\Omega,\nu;M_k)$ of the
essentially bounded measurable matrix fields, modulo equality almost everywhere, with the following
property. The space $M_k(Z)_{*,\mathrm{sa}}$ is identified, isometrically and as an ordered space,
with the space of the integrable fields $A\colon\Omega\to\mathcal{T}_k$, with the norm
$\int_\Omega\|A(\omega)\|_1\,d\nu(\omega)$ and the cone of the fields that are positive almost
everywhere, by

$$
 \varphi_A(B)=\int_\Omega\operatorname{Tr}(A(\omega)B(\omega))\,d\nu(\omega),
 \qquad B\in L^\infty(\Omega,\nu;M_k).
$$
:::

:::{prf:proof}
By {prf:ref}`thm-abelian-vn-structure`, $Z\cong L^\infty(\Omega,\nu)$ for a localizable measure
space, and then $M_k(Z)\cong L^\infty(\Omega,\nu;M_k)$. Since $(\Omega,\nu)$ is localizable,
$L^\infty(\Omega,\nu)$ is the dual of $L^1(\Omega,\nu)$, so by {prf:ref}`thm-predual-unique` the normal
functionals on $L^\infty(\Omega,\nu)$ are the integrals against integrable functions.

Let $\varphi$ be a normal functional on $L^\infty(\Omega,\nu;M_k)$, and let $\varepsilon_{ij}$ be the
matrix units of $M_k$. The functionals $b\mapsto\varphi(b\,\varepsilon_{ij})$ on
$L^\infty(\Omega,\nu)$ are normal, so they are the integrals against functions
$A_{ji}\in L^1(\Omega,\nu)$, and $\varphi=\varphi_A$ for the field $A=(A_{ij})$, which is determined
almost everywhere. Conversely, every field $A$ with integrable entries defines a normal functional
$\varphi_A$, and $|\varphi_A(B)|\leq\int_\Omega\|A(\omega)\|_1\|B(\omega)\|\,d\nu(\omega)$. Let

$$
 W(\omega)=\lim_{n\to\infty}A(\omega)\bigl(|A(\omega)|+\tfrac1n\bigr)^{-1}.
$$

This is the partial isometry in the polar decomposition of $A(\omega)$, so $W$ is a measurable field
with $\|W(\omega)\|\leq1$, and $\operatorname{Tr}(A(\omega)W(\omega)^*)=\|A(\omega)\|_1$. Hence
$\|\varphi_A\|=\int_\Omega\|A(\omega)\|_1\,d\nu(\omega)$.

Since $\overline{\varphi_A(B^*)}=\varphi_{A^*}(B)$, the functional $\varphi_A$ is self-adjoint if and
only if $A=A^*$ almost everywhere. If $A\geq0$ almost everywhere, then $\varphi_A$ is positive.
Conversely, let $\varphi_A$ be positive. For every $v\in\mathbb{C}^k$ and every measurable set $D$,
the value of $\varphi_A$ at the positive field $1_Dvv^*$ is
$\int_D\langle A(\omega)v,v\rangle\,d\nu(\omega)\geq0$, so $\langle A(\omega)v,v\rangle\geq0$ for
almost every $\omega$. This holds almost everywhere for all $v$ in a countable dense subset of
$\mathbb{C}^k$, and then $A(\omega)\geq0$.
:::

(sec-subhomogeneous-preduals)=
## Subhomogeneous algebras

:::{prf:proposition} Subhomogeneous von Neumann algebras
:label: prop-vn-subhomogeneous

Let $M$ be a von Neumann algebra and $n\geq1$. The following are equivalent.

1. $M$ is $n$-subhomogeneous.
2. $M$ is isomorphic to $\bigoplus_{k=1}^nM_k(Z_k)$ for some abelian von Neumann algebras $Z_k$,
   possibly zero.
3. No C*-subalgebra of $M$ is isomorphic to $M_{n+1}$.
:::

:::{prf:proof}
That (1) implies (2) is used here without proof, and (2) implies (1) because $M_k(Z_k)$ is
$k$-subhomogeneous and a direct sum of $n$-subhomogeneous algebras is $n$-subhomogeneous. If $Z$ is abelian and nonzero, then $M_k(Z)$ is of
type I$_k$ ({prf:ref}`def-vn-types`), and every von Neumann algebra of type I$_k$ is of this form
({prf:ref}`thm-type-i-structure`). So (2) and (3) are equivalent by
{prf:ref}`prop-type-i-bounded`.
:::

:::{prf:theorem}
:label: thm-predual-decompositions

Let $M$ be a nonzero von Neumann algebra. The following are equivalent.

1. $M_{*,\mathrm{sa}}$ has the Lipschitz decomposition property.
2. There are uniformly continuous maps $p$ and $n$ from $M_{*,\mathrm{sa}}$ to its cone with
   $\varphi=p(\varphi)-n(\varphi)$ for every $\varphi\in M_{*,\mathrm{sa}}$.
3. There are a majorant $q$ on $M_{*,\mathrm{sa}}$ and constants $a,b\geq0$ with
   $\|q(\varphi)-q(\psi)\|\leq a\|\varphi-\psi\|+b$ for all $\varphi,\psi\in M_{*,\mathrm{sa}}$.
4. $M$ is subhomogeneous.

If they hold and $d$ is the least integer such that $M$ is $d$-subhomogeneous, then the majorant
constant $\lambda(M_{*,\mathrm{sa}})$ is equal to $c_d$, and it is the Lipschitz constant of a majorant
$q$ with $q(0)=0$.
:::

:::{prf:proof}
(1) implies (2), since Lipschitz maps are uniformly continuous.

(2) implies (3): the map $q=p+n$ is a uniformly continuous majorant. Choose $\delta>0$ such that
$\|q(\varphi)-q(\psi)\|<1$ if $\|\varphi-\psi\|<\delta$. The segment between two elements $\varphi$
and $\psi$ can be divided into at most $2\|\varphi-\psi\|/\delta+1$ parts of length less than
$\delta$, so $\|q(\varphi)-q(\psi)\|\leq2\|\varphi-\psi\|/\delta+1$.

(3) implies (4): suppose that $M$ is not subhomogeneous, and let $q$, $a$, and $b$ be as in (3). By
{prf:ref}`prop-vn-subhomogeneous`, $M$ has a C*-subalgebra isomorphic to $M_n$ for every
$n\geq2$. Let $\iota$ and $P$ be as in {prf:ref}`lem-matrix-units-predual-retract`. The map
$q_n=Pq\iota$ is a majorant on $\mathcal{T}_n$, since $P$ is positive and $P\iota(A)=A$, and
$\|q_n(A)-q_n(B)\|_1\leq a\|A-B\|_1+b$ for all $A,B\in\mathcal{T}_n$. So $c_n\leq a$ by
{prf:ref}`lem-majorant-normalisation`. Since this holds for every $n\geq2$, it contradicts
{prf:ref}`thm-majorant-constants-growth`.

(4) implies (1): let $M$ be $d$-subhomogeneous, with $d$ as small as possible. By
{prf:ref}`prop-vn-subhomogeneous` we may assume that $M=\bigoplus_{k=1}^dM_k(Z_k)$ for abelian
algebras $Z_k$. The predual of a finite direct sum is the $\ell^1$-direct sum of the preduals, with
the product order. So by {prf:ref}`lem-matrix-field-predual` the elements of $M_{*,\mathrm{sa}}$ can be regarded as the
families $A=(A_k)_{k\leq d}$ of integrable fields $A_k\colon\Omega_k\to\mathcal{T}_k$, with

$$
 \|A\|=\sum_{k=1}^d\int_{\Omega_k}\|A_k(\omega)\|_1\,d\nu_k(\omega).
$$

For $k\leq d$ let $q_k$ be a majorant on $\mathcal{T}_k$ with $q_k(0)=0$ and Lipschitz constant
$c_k\leq c_d$ ({prf:ref}`prop-trace-norm-majorant-constants`), and define $q(A)$ by

$$
 q(A)_k(\omega)=q_k(A_k(\omega)),\qquad\omega\in\Omega_k.
$$

These fields are measurable, because $q_k$ is continuous, and integrable, because
$\|q_k(A_k(\omega))\|_1\leq c_d\|A_k(\omega)\|_1$. So $q$ is a majorant on $M_{*,\mathrm{sa}}$ with
$q(0)=0$, and integrating the Lipschitz estimates for the $q_k$ we see that its Lipschitz constant is
at most $c_d$. This proves (1) and $\lambda(M_{*,\mathrm{sa}})\leq c_d$.

Conversely, $M$ has a C*-subalgebra isomorphic to $M_d$: this is clear if $d=1$, and for $d\geq2$ it
follows from {prf:ref}`prop-vn-subhomogeneous`, since $M$ is not $(d-1)$-subhomogeneous. So
$c_d\leq\lambda(M_{*,\mathrm{sa}})$ by {prf:ref}`lem-matrix-units-predual-retract`, and the Lipschitz
constant of $q$ is $c_d$.
:::

:::{prf:corollary} Trace-class operators
:label: cor-trace-class-decompositions

Let $H$ be an infinite-dimensional Hilbert space, and let $X$ be the real Banach space of the
self-adjoint trace-class operators on $H$, with the trace norm and the cone $C$ of the positive
operators. The cone $C$ is closed, pointed, generating, and normal, but there are no Lipschitz maps
$p,n\colon X\to C$, and not even uniformly continuous ones, with $A=p(A)-n(A)$ for every $A\in X$.
:::

:::{prf:proof}
This is {prf:ref}`thm-predual-decompositions` for $M=B(H)$, which is not subhomogeneous since its
identity representation is irreducible; see {prf:ref}`def-ordered-predual`. The cone is
generating because $A=A_+-A_-$, where $A_+$ and $A_-$ are of trace class.
:::

So a Banach space ordered by a closed generating cone need not have the Lipschitz decomposition
property, even if the cone is normal. By {prf:ref}`thm-klee-ando` continuous and positively
homogeneous choices of $p$ and $n$ always exist. For $1<s<\infty$ the map $A\mapsto|A|$ is
Lipschitz on the self-adjoint part of the Schatten class of exponent $s$, a fact given here
without proof, so this space has the Lipschitz decomposition property.

:::{prf:corollary}
:label: cor-abelian-majorant-constant

A nonzero von Neumann algebra $M$ is abelian if and only if the majorant constant of
$M_{*,\mathrm{sa}}$ is $1$.
:::

:::{prf:proof}
By {prf:ref}`prop-vn-subhomogeneous` the abelian von Neumann algebras are the
$1$-subhomogeneous ones. So the statement follows from {prf:ref}`thm-predual-decompositions`, as
$c_1=1$ and $c_d>1$ for $d\geq2$ ({prf:ref}`prop-trace-norm-majorant-constants`).
:::

:::{prf:corollary}
:label: cor-local-predual-decompositions

Let $M$ be a von Neumann algebra that is not subhomogeneous, let $C$ be the cone of
$M_{*,\mathrm{sa}}$, and let $U\subseteq M_{*,\mathrm{sa}}$ be a non-empty open set. There are no
Lipschitz maps $p,n\colon U\to C$ with $\varphi=p(\varphi)-n(\varphi)$ for every $\varphi\in U$.
:::

:::{prf:proof}
By {prf:ref}`prop-decomposition-local` such maps would give the Lipschitz decomposition property
of $M_{*,\mathrm{sa}}$, contrary to {prf:ref}`thm-predual-decompositions`.
:::

:::{prf:corollary} Duals of C*-algebras
:label: cor-cstar-dual-decompositions

Let $A$ be a nonzero C*-algebra, and let $A^*_{\mathrm{sa}}$ be the real Banach space of the
self-adjoint bounded functionals on $A$, ordered by the cone of the positive functionals. Then
$A^*_{\mathrm{sa}}$ has the Lipschitz decomposition property if and only if $A$ is subhomogeneous. In
this case its majorant constant is $c_d$, where $d$ is the largest dimension of an irreducible
representation of $A$, and it is attained; it is $1$ if and only if $A$ is commutative.
:::

:::{prf:proof}
By {prf:ref}`thm-second-dual` restriction to $A$ is an isometric isomorphism of the predual of the
von Neumann algebra $A^{**}$ onto $A^*$. A normal functional on $A^{**}$ is self-adjoint, or positive,
if and only if its restriction to $A$ is, since the unit ball of $A_+$ is $\sigma$-weakly dense in
that of $(A^{**})_+$ by Kaplansky's density theorem ({prf:ref}`thm-kaplansky-density`). So
$A^*_{\mathrm{sa}}$ and $(A^{**})_{*,\mathrm{sa}}$ are isomorphic as ordered Banach spaces. For every $n$ the C*-algebra $A$ is $n$-subhomogeneous if and
only if $A^{**}$ is, which is used here without proof, and the $1$-subhomogeneous C*-algebras are the
commutative ones. The statement follows from {prf:ref}`thm-predual-decompositions` and
{prf:ref}`prop-trace-norm-majorant-constants`.
:::

For instance, the self-adjoint part of the predual of $\prod_{n\geq1}M_n$ or of a factor of
type II$_1$ does not have the Lipschitz decomposition property, while the self-adjoint part of the
predual of $L^\infty(\Omega,\nu;M_n)$ has the majorant constant $c_n$ for every localizable measure space
$(\Omega,\nu)$ with $L^\infty(\Omega,\nu)\neq0$. The norm is
essential: in the self-adjoint part of a unital C*-algebra, with its own norm and the cone of the
positive elements, $x\mapsto\|x\|1$ is a majorant with Lipschitz constant $1$.

% history

Davies studied the map $A\mapsto|A|$ on the Schatten classes in 1988, and proved that it is
Lipschitz for the exponents $1<s<\infty$ (Theorem 8 of {cite}`Davies1988`), and that for the
trace norm of $n\times n$ matrices the best Lipschitz constant has the order of $\log n$
(Theorems 13 and 14 of {cite}`Davies1988`), with a lower bound that comes from explicit matrices
(Lemma 10 and Theorem 12 of {cite}`Davies1988`).

Andô proved in 1962 that a closed generating cone gives decompositions of bounded norm
{cite:p}`Ando1962`. In a paper of 2018 on continuous choices of such decompositions,
Messerschmidt conjectured that they cannot always be chosen Lipschitz (Conjecture 1.6 of
{cite}`Messerschmidt2018`), and a second paper, of 2019, states this as the Lipschitz
decomposition problem (Problem 1.1 of {cite}`Messerschmidt2019`). In 2024 Laustsen,
Messerschmidt, and Wortel showed that a Banach space can be the sum of two closed subspaces
without a Lipschitz choice of the summands, and mentioned the problem again (Question 1.8 of
{cite}`LaustsenMesserschmidtWortel2024`).

The trace-class operators answer the problem in the negative. This result and the others of the
section are due to Lupini, in a preprint of 2026 posted on Zenodo, which has not been refereed
{cite:p}`LupiniPreduals2026`. The proofs given here are those of the preprint, and the matrices
in the proof of {prf:ref}`thm-majorant-constants-growth` are of the form used by Davies. The
infinite-dimensional cases are deduced here from the estimate for matrices. The preprint asks
for the order of growth of $c_n$, and whether $c_n\geq a\log n$ for some $a>0$ and all large $n$
(Question 5.7 of {cite}`LupiniPreduals2026`).

The description of the subhomogeneous von Neumann algebras follows a paper of Shulman and Uuye
of 2019 (Proposition 2.1 and Lemma 2.2 of {cite}`ShulmanUuye2019`) and Blackadar's book
(III.1.5.14 of {cite}`Blackadar2006`). The functions on localizable measure spaces are as in
Theorem 2.3 of {cite}`BlecherGoldsteinLabuschagne2022`.
