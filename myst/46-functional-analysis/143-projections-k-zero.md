(sec-projections-k-zero)=
# Projections and the group $K_0$ of a C*-algebra

The group $K_0(A)$ of a C*-algebra $A$ is built from the projections in the matrix algebras over $A$, with the direct sum as addition. For an
algebra with unit it is the group $K_0$ of the ring $A$, because every idempotent matrix over $A$ is equivalent to a projection. For an
algebra without unit one adjoins a unit and takes a kernel. The group depends functorially on $A$, and it is invariant under homotopies,
because projections at a distance less than $1$ are unitarily equivalent.

This page contains the following statements.

* {prf:ref}`def-matrix-projections`: equivalence of projections in matrix algebras.
* {prf:ref}`prop-matrix-projections-sum`: sums of projections, and equivalence through unitary matrices.
* {prf:ref}`thm-idempotents-projections`: idempotents and projections.
* {prf:ref}`thm-paths-projections`: close projections and paths of projections.
* {prf:ref}`def-k-zero-cstar`: the group $K_0(A)$.
* {prf:ref}`prop-k-zero-unital`: algebras with unit, and the group $K_0$ of a ring.
* {prf:ref}`prop-standard-picture-k-zero`: the elements of $K_0(A)$.
* {prf:ref}`prop-k-zero-functorial`: induced homomorphisms and direct sums.
* {prf:ref}`def-homotopic-homomorphisms`: homotopic homomorphisms, contractible algebras, and cones.
* {prf:ref}`thm-k-zero-homotopy`: homotopies and limits of homomorphisms.

Throughout, $A$ and $B$ are C*-algebras ({prf:ref}`def-cstar-algebra`). For $m,n\geq1$ let $M_{m,n}(A)$ be the space of the matrices
with $m$ rows and $n$ columns and entries in $A$. The adjoint $x^*\in M_{n,m}(A)$ of $x\in M_{m,n}(A)$ has the entries $(x^*)_{ij}=x_{ji}^*$.
The matrices $M_n(A)=M_{n,n}(A)$ form a C*-algebra ({prf:ref}`thm-matrices-cstar-algebra`). We regard $M_{m,n}(A)$ as a subspace of
$M_{m+n}(A)$, in the right upper corner, with the norm of $M_{m+n}(A)$. For $a\in M_m(A)$ and $b\in M_n(A)$ let $a\oplus b\in M_{m+n}(A)$ be
the matrix with the diagonal blocks $a$ and $b$ and zeros elsewhere. The zero matrix in $M_n(A)$ is $0_n$, and if $A$ has a unit, the unit of
$M_n(A)$ is $1_n$. A *projection over $A$* is a projection in one of the algebras $M_n(A)$ with $n\geq1$
({prf:ref}`def-projection-cstar`).

:::{prf:definition} Equivalence of projections over $A$
:label: def-matrix-projections

Two projections $p\in M_m(A)$ and $q\in M_n(A)$ are *equivalent*, $p\sim q$, if there is a matrix $v\in M_{n,m}(A)$ with $v^*v=p$ and
$vv^*=q$.
:::

For $m=n$ this is the equivalence of {prf:ref}`def-mvn-equivalence` in the C*-algebra $M_n(A)$. If $v^*v=p$ and $vv^*=q$, then

$$
v=vp=qv,
$$ (eq-partial-isometry-projections)

because $(v-vp)^*(v-vp)=p-p-p+p=0$, and in the same way $(v-qv)(v-qv)^*=0$.

:::{prf:proposition} Sums and unitary equivalence
:label: prop-matrix-projections-sum

1. The relation $\sim$ is an equivalence relation on the set of the projections over $A$.
1. Let $p,p',q,q'$ be projections over $A$. Then $p\oplus0_k\sim p$ for $k\geq1$, and $p\oplus q\sim q\oplus p$. If $p\sim p'$ and $q\sim q'$,
   then $p\oplus q\sim p'\oplus q'$.
1. If $p,q\in M_n(A)$ are projections with $pq=0$, then $p+q\sim p\oplus q$.
1. Let $A$ have a unit, and let $p,q\in M_n(A)$ be projections. Then $p\sim q$ if and only if there is a unitary matrix $u\in M_{2n}(A)$ with
   $u(p\oplus0_n)u^*=q\oplus0_n$.

:::

:::{prf:proof}
(1) Take $v=p$ and $v^*$ for the first two properties. If $v^*v=p$, $vv^*=q=w^*w$, and $ww^*=r$, then $(wv)^*(wv)=v^*qv=v^*v=p$ and
$(wv)(wv)^*=wqw^*=ww^*=r$ by {eq}`eq-partial-isometry-projections`.

(2) and (3). In the notation of block matrices the matrices

$$
\begin{pmatrix}p\\0\end{pmatrix},\quad\begin{pmatrix}0&q\\p&0\end{pmatrix},\quad v\oplus w,\quad\begin{pmatrix}p\\q\end{pmatrix}
$$

prove the four claims, where $v$ and $w$ belong to $p\sim p'$ and $q\sim q'$, and where $pq=0$ in the last case.

(4) Let $v\in M_n(A)$ with $v^*v=p$ and $vv^*=q$, and let

$$
u=\begin{pmatrix}v&1-q\\1-p&v^*\end{pmatrix}.
$$

By {eq}`eq-partial-isometry-projections` we have $v(1-p)=0$ and $(1-q)v=0$. So $uu^*=1$ and $u^*u=1$, and
$u(p\oplus0_n)=v\oplus0_n$, so $u(p\oplus0_n)u^*=vv^*\oplus0_n=q\oplus0_n$. Conversely, if there is such a matrix $u$, then the matrix
$u(p\oplus0_n)$ shows that $p\oplus0_n\sim q\oplus0_n$, and so $p\sim q$ by (2).
:::

:::{prf:theorem} Idempotents and projections
:label: thm-idempotents-projections

1. For every $e\in A$ with $e^2=e$ there is exactly one projection $p\in A$ with $ep=p$ and $pe=e$.
1. Let $p\in M_m(A)$ and $q\in M_n(A)$ be projections, and let $a\in M_{m,n}(A)$ and $b\in M_{n,m}(A)$ with $ab=p$ and $ba=q$. Then $p\sim q$.

:::

:::{prf:proof}
(1) We compute in $A$ if $A$ has a unit, and in $\widetilde{A}$ otherwise. Let

$$
h=1+(e-e^*)^*(e-e^*)=1-e-e^*+ee^*+e^*e.
$$

Then $h\geq1$, so $h$ is invertible. We have $eh=ee^*e=he$. So $h$ and $h^{-1}$ commute with $e$ and with $e^*$. Let $p=ee^*h^{-1}\in A$. Then
$p^*=p$, and

$$
\begin{aligned}
p^2&=ee^*e\,e^*h^{-2}=eh\,e^*h^{-2}=ee^*h^{-1}=p,\\
ep&=p,\qquad pe=ee^*e\,h^{-1}=eh\,h^{-1}=e.
\end{aligned}
$$

If $p'$ is another projection with $ep'=p'$ and $p'e=e$, then $p'p=p'ep=ep=p$, and in the same way $pp'=p'$. So $p=p^*=(p'p)^*=pp'=p'$.

(2) Put $a_1=paq$ and $b_1=qbp$. Then $a_1b_1=pa(ba)bp=p(ab)^2p=p$, and in the same way $b_1a_1=q$. So we may assume that $a=paq$ and $b=qbp$. Let
$p\neq0$; for $p=0$ we have $a=0$ and $q=ba=0$. By {prf:ref}`cor-order-conjugation`,

$$
p=p^*p=b^*a^*ab\leq\|a\|^2\,b^*b.
$$

So $b^*b$ is an invertible positive element of the C*-algebra $pM_m(A)p$, whose unit is $p$. Let $r=(b^*b)^{-1/2}$ in $pM_m(A)p$, and let
$v=br$. Then $v^*v=rb^*br=p$. So $f=vv^*$ is a projection ({prf:ref}`lem-partial-isometry`), and $qf=f$, because $qb=b$. Moreover
$fb=br^2b^*b=bp=b$, and so $fq=fba=ba=q$. Taking adjoints, $q=qf=f$. So $p\sim q$.
:::

In (1) the idempotent $e$ and the projection $p$ satisfy $pe=e$ and $ep=p$, so they are also related as in (2), with $a=p$ and $b=e$. The
projection $p$ is the projection with $pA=eA$.

By {prf:ref}`prop-close-projections-unitary`, projections $p$ and $q$ with $\|p-q\|<1$ are unitarily equivalent. The next theorem says
that the unitary element can be chosen close to $1$. For a C*-algebra $D$ with unit, $\mathcal{U}(D)$ is its unitary group, and
$\mathcal{U}_0(D)$ is the connected component of $1$ in $\mathcal{U}(D)$ ({prf:ref}`thm-unitary-group-component`).

:::{prf:theorem} Paths of projections
:label: thm-paths-projections

Let $p,q\in A$ be projections. Let $D=A$ if $A$ has a unit, and $D=\widetilde{A}$ otherwise.

1. If $\|p-q\|<1$, then there is $u\in\mathcal{U}_0(D)$ with $upu^*=q$ and $\|u-1\|\leq\sqrt2\,\|p-q\|$.
1. If there is a continuous path of projections in $A$ from $p$ to $q$, then there is $u\in\mathcal{U}_0(D)$ with $upu^*=q$.
1. If $p\sim q$, then there is a continuous path of projections in $M_2(A)$ from $p\oplus0$ to $q\oplus0$.

:::

:::{prf:proof}
(1) Let $d=p-q$ and $w=qp+(1-q)(1-p)\in D$. Then $wp=qp=qw$. We have

$$
w^*w=pqp+(1-p)(1-q)(1-p)=1-p-q+pq+qp=1-d^2,
$$

and $ww^*=1-d^2$, because the exchange of $p$ and $q$ replaces $w$ by $w^*$. Since $\|d\|<1$, the element $1-d^2$ is positive and invertible.
So $w$ is invertible and normal. Let $c=(1-d^2)^{1/2}$ and $u=wc^{-1}$. Since $w^*w=ww^*=c^2$, the element $w$ commutes with $c$, and $u$ is
unitary. From $wp=qw$ and $pw^*=w^*q$ we get $c^2p=w^*qw=pc^2$. So $c^{-1}$ commutes with $p$, and $up=wpc^{-1}=qwc^{-1}=qu$, that is,
$upu^*=q$.

We have $w=1-p-q+2qp$, so $w+w^*=2(1-p-q+pq+qp)=2c^2$. So $u+u^*=(w+w^*)c^{-1}=2c$, and

$$
\|u-1\|^2=\|(u-1)^*(u-1)\|=\|2-u-u^*\|=2\,\|1-c\|\leq2\,\|d\|^2,
$$

because $0\leq1-(1-s)^{1/2}\leq s$ for $0\leq s\leq1$. In particular $\|u-1\|<2$, so there is a path in $\mathcal{U}(D)$ from $1$ to $u$ by
{prf:ref}`thm-unitary-paths`.

(2) Let $t\mapsto p_t$, for $0\leq t\leq1$, be the path. It is uniformly continuous, so there are $0=t_0<t_1<\dots<t_n=1$ with
$\|p_{t_i}-p_{t_{i-1}}\|<1$ for all $i$. By (1) there are $u_i\in\mathcal{U}_0(D)$ with $u_ip_{t_{i-1}}u_i^*=p_{t_i}$. Let $u=u_n\cdots u_1$.

(3) Let $v^*v=p$ and $vv^*=q$. For $0\leq t\leq\pi/2$ let

$$
x_t=\begin{pmatrix}\cos(t)\,p\\\sin(t)\,v\end{pmatrix}\in M_{2,1}(A),\qquad y_t=\begin{pmatrix}\sin(t)\,q\\\cos(t)\,q\end{pmatrix}\in M_{2,1}(A).
$$

Then $x_t^*x_t=\cos^2(t)\,p+\sin^2(t)\,p=p$, and $y_t^*y_t=q$. So $x_tx_t^*$ and $y_ty_t^*$ are projections, because
$(x_tx_t^*)^2=x_tpx_t^*=x_tx_t^*$. They depend continuously on $t$. The path $x_tx_t^*$ leads from $p\oplus0$ to $0\oplus q$, and the path
$y_ty_t^*$ leads from $0\oplus q$ to $q\oplus0$.
:::

In particular, projections that are joined by a path of projections are equivalent (see also {prf:ref}`lem-close-projections`).

For the definition of $K_0(A)$ we adjoin a unit to $A$, also if $A$ has a unit already.

:::{prf:definition} The group $K_0$ of a C*-algebra
:label: def-k-zero-cstar

Let $V(A)$ be the set of the equivalence classes of the projections over $A$. By {prf:ref}`prop-matrix-projections-sum` it is a
commutative monoid with the sum that is induced by $p\oplus q$, and the class of $0$ is the neutral element. Let $K_{00}(A)$ be its group
completion ({prf:ref}`def-group-completion`). The class of a projection $p$ in $K_{00}(A)$ is $[p]$.

Every $*$-homomorphism $\varphi\colon A\to B$ induces homomorphisms $V(A)\to V(B)$ and $\varphi_*\colon K_{00}(A)\to K_{00}(B)$ with
$\varphi_*([p])=[\varphi(p)]$, where $\varphi$ is applied to the entries of $p$.

Let $A^+=A\oplus\mathbb{C}$ as a vector space, with $(a,\lambda)(b,\mu)=(ab+\lambda b+\mu a,\lambda\mu)$ and
$(a,\lambda)^*=(a^*,\bar\lambda)$. If $A$ has no unit, this is the C*-algebra $\widetilde{A}$ of {prf:ref}`prop-unitisation`. If $A$
has a unit $e$, then $(a,\lambda)\mapsto(a+\lambda e,\lambda)$ is a $*$-isomorphism of $A^+$ onto the C*-algebra $A\times\mathbb{C}$. So $A^+$
is a C*-algebra in both cases. Its unit is $(0,1)$. We regard $A$ and $\mathbb{C}$ as subalgebras of $A^+$, and let
$\varepsilon\colon A^+\to\mathbb{C}$ be the $*$-homomorphism $\varepsilon(a,\lambda)=\lambda$. For a matrix $x\in M_{m,n}(A^+)$ let
$s(x)\in M_{m,n}(\mathbb{C})\subseteq M_{m,n}(A^+)$ be the matrix with the entries $\varepsilon(x_{ij})$, the *scalar part* of $x$. So
$x-s(x)\in M_{m,n}(A)$, and $s$ is compatible with sums, products, and adjoints.

The group $K_0(A)$ is the kernel of $\varepsilon_*\colon K_{00}(A^+)\to K_{00}(\mathbb{C})$.
:::

:::{prf:proposition} Algebras with unit
:label: prop-k-zero-unital

1. The rank induces isomorphisms $V(\mathbb{C})\cong\mathbb{N}$ and $K_{00}(\mathbb{C})\cong\mathbb{Z}$.
1. We have $K_{00}(A^+)=K_0(A)\oplus\mathbb{Z}[1]$, and the second summand is infinite cyclic.
1. If $A$ has a unit, then the inclusion $A\to A^+$ induces an isomorphism $K_{00}(A)\to K_0(A)$.
1. If $A$ has a unit, then $[p]\mapsto[pA^n]$, for projections $p\in M_n(A)$, defines an isomorphism of $K_{00}(A)$ onto the group $K_0$ of
   the ring $A$ ({prf:ref}`def-k0-of-a-ring`).

:::

:::{prf:proof}
(1) Two projections over $\mathbb{C}$ are equivalent if and only if their ranges have the same dimension: a unitary map between the ranges,
extended by $0$, is the matrix $v$, and conversely $v$ maps the range of $v^*v$ isometrically onto the range of $vv^*$. Every number in
$\mathbb{N}$ is the rank of a projection over $\mathbb{C}$, and the rank is additive.

(2) Let $\iota\colon\mathbb{C}\to A^+$ be the inclusion. Then $\varepsilon\iota=\mathrm{id}$, so $\varepsilon_*\iota_*=\mathrm{id}$. So
$K_{00}(A^+)$ is the direct sum of the kernel of $\varepsilon_*$ and of the image of $\iota_*$, and $\iota_*$ is injective.

(3) We identify $A^+$ with $A\times\mathbb{C}$ as above. Then $\varepsilon$ is the second projection, and the inclusion of $A$ is
$a\mapsto(a,0)$. A projection over $A\times\mathbb{C}$ is a pair of projections of the same size, and since zeros can be added,
$V(A\times\mathbb{C})=V(A)\times V(\mathbb{C})$. By {prf:ref}`thm-universal-property-of-the-group-completion`,
$K_{00}(A\times\mathbb{C})=K_{00}(A)\times K_{00}(\mathbb{C})$. So the kernel of $\varepsilon_*$ is $K_{00}(A)\times0$.

(4) Let $p$ and $q$ be projections over $A$. By {prf:ref}`prop-projective-modules-and-idempotent-matrices` the modules $pA^m$ and
$qA^n$ are isomorphic if and only if there are matrices $a$ and $b$ with $ab=p$ and $ba=q$. By {prf:ref}`thm-idempotents-projections`(2)
this means that $p\sim q$. Every finitely generated projective right $A$-module is isomorphic to $eA^n$ for an idempotent matrix
$e\in M_n(A)$. By {prf:ref}`thm-idempotents-projections`(1), for the C*-algebra $M_n(A)$, there is a projection $p\in M_n(A)$ with $pe=e$
and $ep=p$, so $eA^n=pA^n$. So $[p]\mapsto[pA^n]$ is a bijection of $V(A)$ onto the monoid of the isomorphism classes of these modules, and it
is additive.
:::

If $A$ has a unit, we identify $K_0(A)$ with $K_{00}(A)$ by (3). So the elements of $K_0(A)$ are the differences $[p]-[q]$ of classes of
projections over $A$. If $A$ has no unit, $K_{00}(A)\to K_0(A)$ is not an isomorphism in general. The groups are equal for AF algebras; see
{prf:ref}`thm-k-zero-continuous`.

:::{prf:proposition} The elements of $K_0(A)$
:label: prop-standard-picture-k-zero

1. The elements of $K_0(A)$ are the classes $[p]-[s(p)]$, for the projections $p$ over $A^+$. The matrix $p$ can be chosen with
   $s(p)=1_n\oplus0_n$ for some $n$.
1. Let $p$ and $q$ be projections over $A^+$. Then $[p]-[s(p)]=[q]-[s(q)]$ if and only if $p\oplus1_k\sim q\oplus1_l$ over $A^+$ for some
   $k,l\geq1$.
1. If $A$ is separable, then $V(A)$ and $K_0(A)$ are countable.

:::

:::{prf:proof}
(1) Since $\varepsilon(s(p))=\varepsilon(p)$, the element $[p]-[s(p)]$ is in $K_0(A)$. Let $x\in K_0(A)$. Then $x=[e]-[f]$ with projections
$e,f\in M_n(A^+)$ for some $n$, because zeros can be added. Let $p=e\oplus(1_n-f)$. Since $[f]+[1_n-f]=[1_n]$, we have $x=[p]-[1_n]$. Since
$\varepsilon_*(x)=0$, the projection $s(p)$ has rank $n$. So $[s(p)]=[1_n]$ and $x=[p]-[s(p)]$. There is a unitary matrix
$u\in M_{2n}(\mathbb{C})$ with $us(p)u^*=1_n\oplus0_n$. The projection $upu^*$ is equivalent to $p$, and its scalar part is $us(p)u^*$.

(2) If $p\oplus1_k\sim q\oplus1_l$ by a matrix $v$, then $s(v)$ shows that $s(p)\oplus1_k\sim s(q)\oplus1_l$. So $[p]+k[1]=[q]+l[1]$ and
$[s(p)]+k[1]=[s(q)]+l[1]$, and the difference is the claim. Conversely let $[p]+[s(q)]=[q]+[s(p)]$. By
{prf:ref}`thm-universal-property-of-the-group-completion` there is a projection $r\in M_j(A^+)$ with
$p\oplus s(q)\oplus r\sim q\oplus s(p)\oplus r$. We add $1_j-r$ on both sides. Since $r\oplus(1_j-r)\sim1_j$, we get
$p\oplus s(q)\oplus1_j\sim q\oplus s(p)\oplus1_j$. If $a$ and $b$ are the ranks of $s(p)$ and $s(q)$, then
$p\oplus1_{b+j}\sim q\oplus1_{a+j}$.

(3) Let $A$ be separable. Then $M_n(A)$ is a separable metric space, and so is its subset of the projections. Let $D_n$ be a countable dense
subset of this set. By {prf:ref}`thm-paths-projections`, every projection in $M_n(A)$ is equivalent to an element of $D_n$. So $V(A)$ is
countable. The same holds for the separable algebra $A^+$, and by (1) the group $K_0(A)$ is countable.
:::

In particular, $[p]-[s(p)]=0$ if and only if $p\oplus1_k\sim s(p)\oplus1_k$ over $A^+$ for some $k$. Here we use (2) for $q=s(p)$; the numbers
$k$ and $l$ are then equal, because the scalar parts have the same rank.

:::{prf:proposition} Induced homomorphisms and direct sums
:label: prop-k-zero-functorial

1. Every $*$-homomorphism $\varphi\colon A\to B$ induces exactly one group homomorphism $\varphi_*\colon K_0(A)\to K_0(B)$ with
   $\varphi_*([p]-[s(p)])=[\varphi^+(p)]-[s(p)]$ for the projections $p$ over $A^+$, where $\varphi^+(a,\lambda)=(\varphi(a),\lambda)$. We have
   $\mathrm{id}_*=\mathrm{id}$, $0_*=0$, and $(\psi\varphi)_*=\psi_*\varphi_*$ for $*$-homomorphisms $\psi\colon B\to C$. If $A$ and $B$ have
   units, then $\varphi_*([p])=[\varphi(p)]$ for the projections $p$ over $A$, also when $\varphi(1)\neq1$.
1. The coordinate projections of $A\oplus B$ induce an isomorphism $K_0(A\oplus B)\to K_0(A)\oplus K_0(B)$.
1. Let $\varphi,\psi\colon A\to B$ be $*$-homomorphisms with $\varphi(a)\psi(b)=0$ for all $a,b\in A$. Then $\varphi+\psi$ is a
   $*$-homomorphism, and $(\varphi+\psi)_*=\varphi_*+\psi_*$.

:::

:::{prf:proof}
(1) The map $\varphi^+\colon A^+\to B^+$ is a $*$-homomorphism with $\varepsilon\varphi^+=\varepsilon$ that fixes the scalars. So it induces a
homomorphism $K_{00}(A^+)\to K_{00}(B^+)$ that maps $K_0(A)$ to $K_0(B)$. The formula determines $\varphi_*$ by
{prf:ref}`prop-standard-picture-k-zero`(1). The rules for the identity and for compositions are clear. If $\varphi=0$, then
$\varphi^+(p)=s(p)$, so $0_*=0$. The last claim follows from the isomorphism in {prf:ref}`prop-k-zero-unital`(3), because
$\varphi^+(a,0)=(\varphi(a),0)$.

(2) Let $\pi_A$ and $\pi_B$ be the projections of $A\oplus B$, and let $\iota_A$ and $\iota_B$ be the inclusions of $A$ and $B$. Since
$\pi_A\iota_A=\mathrm{id}$, $\pi_B\iota_B=\mathrm{id}$, $\pi_A\iota_B=0$, and $\pi_B\iota_A=0$, the map in (2) is surjective by (1). Let
$x=[p]-[s(p)]$ be in its kernel. We regard $(A\oplus B)^+$ as the algebra of the pairs $(a,b)\in A^+\times B^+$ with
$\varepsilon(a)=\varepsilon(b)$. So $p$ is a pair $(p_A,p_B)$ with $s(p_A)=s(p_B)=s(p)$. By {prf:ref}`prop-standard-picture-k-zero`
there is $k$ with $p_A\oplus1_k\sim s(p)\oplus1_k$ over $A^+$ and $p_B\oplus1_k\sim s(p)\oplus1_k$ over $B^+$, since the number $k$ can be
enlarged. Let $v$ and $w$ be matrices for these equivalences, and let $f=s(p)\oplus1_k$. The scalar parts satisfy $s(v)^*s(v)=s(v)s(v)^*=f$,
and the same holds for $s(w)$. Let $w'=s(v)s(w)^*w$. Then $s(w')=s(v)f=s(v)$, and

$$
\begin{aligned}
w'^*w'&=w^*s(w)f s(w)^*w=w^*fw=w^*w,\\
w'w'^*&=s(v)s(w)^*f\,s(w)s(v)^*=f.
\end{aligned}
$$

So $(v,w')$ is a matrix over $(A\oplus B)^+$, and it shows that $p\oplus1_k\sim s(p)\oplus1_k$. So $x=0$.

(3) We have $\psi(b)\varphi(a)=(\varphi(a^*)\psi(b^*))^*=0$. So $\omega(a,b)=\varphi(a)+\psi(b)$ defines a $*$-homomorphism
$\omega\colon A\oplus A\to B$, and $\varphi+\psi=\omega\delta$ for $\delta(a)=(a,a)$. Let $\iota_1$ and $\iota_2$ be the two inclusions of $A$
into $A\oplus A$. For $x\in K_0(A)$ the elements $\delta_*(x)$ and $(\iota_1)_*(x)+(\iota_2)_*(x)$ have the same images under both projections
of $A\oplus A$, so they are equal by (2). We apply $\omega_*$ and get
$(\varphi+\psi)_*(x)=(\omega\iota_1)_*(x)+(\omega\iota_2)_*(x)=\varphi_*(x)+\psi_*(x)$.
:::

:::{prf:definition} Homotopic homomorphisms
:label: def-homotopic-homomorphisms

Let $\varphi$ and $\psi$ be $*$-homomorphisms $A\to B$. They are *homotopic* if there is a family $(\varphi_t)$ of $*$-homomorphisms
$A\to B$ for $0\leq t\leq1$ with $\varphi_0=\varphi$ and $\varphi_1=\psi$ such that $t\mapsto\varphi_t(a)$ is continuous for every $a\in A$. The
algebra $A$ is *contractible* if the identity of $A$ is homotopic to $0$. The *cone* over $A$ is the C*-algebra
$CA=\{f\colon[0,1]\to A\text{ continuous}:f(0)=0\}$ with the pointwise operations and the norm $\|f\|=\sup_t\|f(t)\|$.
:::

:::{prf:theorem} Homotopies and limits of homomorphisms
:label: thm-k-zero-homotopy

Let $\varphi,\psi\colon A\to B$ be $*$-homomorphisms.

1. If $\varphi$ and $\psi$ are homotopic, then $\varphi_*=\psi_*$ on $K_0(A)$. If $\alpha\colon A\to B$ and $\beta\colon B\to A$ are
   $*$-homomorphisms such that $\beta\alpha$ and $\alpha\beta$ are homotopic to the identities, then $\alpha_*\colon K_0(A)\to K_0(B)$ is an
   isomorphism.
1. If $A$ is contractible, then $K_0(A)=0$. In particular, the cone over $A$ has the group $K_0(CA)=0$.
1. Let $(\varphi_i)$ be a net of $*$-homomorphisms $A\to B$ with $\varphi_i(a)\to\varphi(a)$ for every $a\in A$. Then for every
   $x\in K_0(A)$ there is $i_0$ with $(\varphi_i)_*(x)=\varphi_*(x)$ for all $i\geq i_0$. In particular, if $(u_i)$ is a net of unitary
   elements of $B^+$ with $u_i\varphi(a)u_i^*\to\psi(a)$ for every $a\in A$, then $\varphi_*=\psi_*$.

:::

:::{prf:proof}
By {prf:ref}`prop-standard-picture-k-zero` we consider the elements $x=[p]-[s(p)]$ for a projection $p\in M_n(A^+)$.

(1) Let $\varphi_t$ be a homotopy. The entries of $\varphi_t^+(p)$ are continuous functions of $t$. So $t\mapsto\varphi_t^+(p)$ is a
continuous path of projections in $M_n(B^+)$ from $\varphi^+(p)$ to $\psi^+(p)$. By {prf:ref}`thm-paths-projections` these projections are
equivalent, so $\varphi_*(x)=\psi_*(x)$. In the second claim $\beta_*\alpha_*$ and $\alpha_*\beta_*$ are the identities.

(2) The identity of $K_0(A)$ is $\mathrm{id}_*=0_*=0$. For $f\in CA$ and $0\leq t\leq1$ let $\varphi_t(f)(s)=f(ts)$. Since $f$ is uniformly
continuous, $t\mapsto\varphi_t(f)$ is continuous. We have $\varphi_1=\mathrm{id}$, and $\varphi_0=0$, because $f(0)=0$.

(3) The entries of $\varphi_i^+(p)$ converge to the entries of $\varphi^+(p)$. So $\|\varphi_i^+(p)-\varphi^+(p)\|<1$ for all $i\geq i_0$, for
some $i_0$, and {prf:ref}`thm-paths-projections` gives the first claim. For the second claim let $\varphi_i(a)=u_i\varphi(a)u_i^*$. Let
$U_i\in M_n(B^+)$ be the diagonal matrix with the entries $u_i$. The matrix $U_i$ commutes with the scalar matrices. So the matrix
$\varphi_i^+(p)=U_i\varphi^+(p)U_i^*$ is equivalent to $\varphi^+(p)$, and $(\varphi_i)_*=\varphi_*$. Since $\varphi_i(a)\to\psi(a)$ for all
$a\in A$, the first claim gives $\psi_*=\varphi_*$.
:::

% history

Blackadar traces the first notions of K-theory to the work of Grothendieck on the Riemann–Roch
theorem, and the K-theory of topological spaces to Atiyah and Hirzebruch, who began it with vector
bundles (Section 1 of {cite}`Blackadar1998`). For a compact space $X$ the vector bundles
correspond to the finitely generated projective modules over $C(X)$; this formulation applies to
other algebras too (Section 1.7 of {cite}`Blackadar1998`). For projections in an algebra of
operators Blackadar names the comparison theory of Murray and von Neumann for finite factors as
the prototype of the group $K_0$ (Section 2.2 of {cite}`Blackadar1998`).

The definition of the page is the one in the books of Blackadar and of Strung (Sections 5.1–5.5 of
{cite}`Blackadar1998`) (Sections 12.1 and 12.3 of {cite}`Strung2021`). Blackadar defines $V(A)$
with idempotents, for a larger class of normed algebras, and shows then that projections are
enough in a C*-algebra (Proposition 4.6.2 of {cite}`Blackadar1998`). For close projections he
gives an explicit path between them (Proposition 4.6.6 of {cite}`Blackadar1998`). Homotopic
homomorphisms, contractible algebras, and cones are defined as in his later book (II.5.5.6 to
II.5.5.10 of {cite}`Blackadar2006`).

That the groups $K_{00}(A)$ and $K_0(A)$ can be different for an algebra without unit is shown by
the algebra $A=C_0(\mathbb{R}^2)$ of the continuous functions on the plane that vanish at
infinity. There $K_{00}(A)=0$, because a projection over $A$ is a continuous function whose values
are projections and whose rank is constant and is zero near infinity. But $K_0(A)\cong\mathbb{Z}$
(Example 5.5.3 of {cite}`Blackadar1998`). The groups agree if the matrix algebras over $A$ have
approximate units of idempotents (Proposition 5.5.5 of {cite}`Blackadar1998`).

% formalisation-note

The results of this page are in the library Tau Ceti, in files by the Tau Ceti contributors. Equivalence of projections, the monoid $V(A)$,
and the groups $K_{00}(A)$ and $K_0(A)$ are defined for rings with an involution in the folder `TauCeti/LinearAlgebra/Matrix`, in the
file `MurrayVonNeumann.lean` and in the subfolder `ProjectionMonoid`. The results on C*-algebras are in the folder
`TauCeti/Analysis/CStarAlgebra`: close projections in the subfolder `Projection`, their classes in `Projection/KZero`,
and homotopies in `Homotopy`.
