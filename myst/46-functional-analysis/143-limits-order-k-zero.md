(sec-limits-order-k-zero)=
# Exactness, inductive limits, and order in $K_0$

The functor $K_0$ on C*-algebras maps the short exact sequence of an ideal and its quotient to a sequence that is exact in the middle, and
it commutes with inductive limits. For an algebra with unit, the classes of the projections define an order on $K_0$ if the algebra is
stably finite, and every trace defines a real-valued homomorphism on $K_0$. These results determine $K_0$ for the finite-dimensional
C*-algebras and for their limits.

This page contains the following statements.

* {prf:ref}`thm-k-zero-half-exact`: exactness in the middle.
* {prf:ref}`def-inductive-limit-cstar`: inductive limits of C*-algebras.
* {prf:ref}`prop-inductive-limit-cstar`: existence and characterisation of the inductive limit.
* {prf:ref}`lem-almost-projections`: elements that are almost projections.
* {prf:ref}`thm-k-zero-continuous`: $K_0$ commutes with inductive limits.
* {prf:ref}`def-k-zero-order`: positive cone, scale, and stably finite algebras.
* {prf:ref}`prop-k-zero-order`: the order of $K_0(A)$.
* {prf:ref}`thm-traces-k-zero`: traces on $K_0(A)$.
* {prf:ref}`thm-k-zero-finite-dimensional`: finite-dimensional algebras.
* {prf:ref}`ex-k-zero-examples`: compact and bounded operators, functions on an interval, and a UHF algebra.

Throughout, $A$ and $B$ are C*-algebras ({prf:ref}`def-cstar-algebra`). We use the notation of [](#sec-projections-k-zero): $V(A)$
is the monoid of the classes of the projections over $A$, $K_{00}(A)$ is its group completion, $A^+=A\oplus\mathbb{C}$ is the algebra with an
adjoined unit, and $K_0(A)$ is the kernel of $\varepsilon_*\colon K_{00}(A^+)\to K_{00}(\mathbb{C})=\mathbb{Z}$
({prf:ref}`def-k-zero-cstar`). The matrix $s(x)$ is the scalar part of a matrix $x$ over $A^+$. An ideal is a closed two-sided ideal.

:::{prf:theorem} Exactness in the middle
:label: thm-k-zero-half-exact

Let $J$ be an ideal of $A$, with the inclusion $\iota\colon J\to A$ and the quotient map $\pi\colon A\to A/J$. Then the sequence

$$
K_0(J)\xrightarrow{\;\iota_*\;}K_0(A)\xrightarrow{\;\pi_*\;}K_0(A/J)
$$

is exact: the image of $\iota_*$ is the kernel of $\pi_*$.
:::

:::{prf:proof}
Since $\pi\iota=0$, we have $\pi_*\iota_*=0$. Let $x\in K_0(A)$ with $\pi_*(x)=0$, and write $x=[p]-[s(p)]$ with a projection $p\in M_n(A^+)$
({prf:ref}`prop-standard-picture-k-zero`). The map $\pi^+\colon A^+\to(A/J)^+$ is surjective. We have $[\pi^+(p)]-[s(p)]=0$, so
$\pi^+(p)\oplus1_k\sim s(p)\oplus1_k$ over $(A/J)^+$ for some $k$. We replace $p$ by $p\oplus1_k$, which does not change $x$. So we may assume
$\pi^+(p)\sim s(p)$. By {prf:ref}`prop-matrix-projections-sum`(4) there is a unitary matrix $u\in M_{2n}((A/J)^+)$ with
$u(\pi^+(p)\oplus0_n)u^*=s(p)\oplus0_n$.

Let $D=M_{4n}((A/J)^+)$. The matrix $w=u\oplus u^*\in D$ is in $\mathcal{U}_0(D)$. Indeed, for $0\leq t\leq\pi/2$ let $r_t\in D$ be the matrix
with the blocks $\cos(t)1_{2n}$ on the diagonal and $-\sin(t)1_{2n}$ and $\sin(t)1_{2n}$ in the right upper and the left lower corner. Then
$(u\oplus1_{2n})r_t(u^*\oplus1_{2n})r_t^*$ is a path of unitary matrices from $1$ to $w$.

By {prf:ref}`prop-unitary-lifting`, applied to the surjective map $\pi^+\colon M_{4n}(A^+)\to D$, there is a unitary matrix
$v\in M_{4n}(A^+)$ with $\pi^+(v)=w$. Let $q=v(p\oplus0_{3n})v^*$. Then $\pi^+(q)=s(p)\oplus0_{3n}$ is a scalar matrix. An element
$(a,\lambda)$ of $A^+$ whose image under $\pi^+$ is a scalar has $a\in J$. So $q\in M_{4n}(J^+)$, and $s(q)=s(p)\oplus0_{3n}$. Over $A^+$ we
have $q\sim p$ and $s(q)\sim s(p)$. So $x=[q]-[s(q)]=\iota_*([q]-[s(q)])$.
:::

The maps $\iota_*$ and $\pi_*$ need not be injective and surjective; see {prf:ref}`ex-k-zero-examples`.

:::{prf:definition} Inductive limit
:label: def-inductive-limit-cstar

Let $I$ be a non-empty directed set. A *directed system* of C*-algebras over $I$ consists of C*-algebras $A_i$ for $i\in I$ and
$*$-homomorphisms $\varphi_{ji}\colon A_i\to A_j$ for $i\leq j$ with $\varphi_{ii}=\mathrm{id}$ and $\varphi_{kj}\varphi_{ji}=\varphi_{ki}$
for $i\leq j\leq k$. An *inductive limit* of the system is a C*-algebra $L$ with $*$-homomorphisms $\varphi_i\colon A_i\to L$ such that
$\varphi_j\varphi_{ji}=\varphi_i$ for $i\leq j$ and such that the following holds: for every C*-algebra $C$ and all $*$-homomorphisms
$\psi_i\colon A_i\to C$ with $\psi_j\varphi_{ji}=\psi_i$ for $i\leq j$ there is exactly one $*$-homomorphism $\psi\colon L\to C$ with
$\psi\varphi_i=\psi_i$ for all $i$.
:::

By the usual argument the inductive limit is unique up to an isomorphism that is compatible with the maps $\varphi_i$. It is denoted by
$\varinjlim A_i$.

:::{prf:proposition} Existence and characterisation
:label: prop-inductive-limit-cstar

Let $(A_i,\varphi_{ji})$ be a directed system of C*-algebras over $I$.

1. The system has an inductive limit $L$. The union of the subalgebras $\varphi_i(A_i)$ is dense in $L$, and
   $\|\varphi_i(a)\|=\lim_j\|\varphi_{ji}(a)\|$ for $a\in A_i$.
1. Let $L$ be a C*-algebra with $*$-homomorphisms $\varphi_i\colon A_i\to L$ such that $\varphi_j\varphi_{ji}=\varphi_i$ for $i\leq j$. If
   the union of the $\varphi_i(A_i)$ is dense in $L$, and if $\lim_j\|\varphi_{ji}(a)\|=0$ for all $i$ and all $a\in A_i$ with
   $\varphi_i(a)=0$, then $L$ is the inductive limit.

In particular, if a C*-algebra is the closure of the union of a family of C*-subalgebras that is directed by inclusion, it is the inductive limit
of this family.
:::

:::{prf:proof}
(1) Since $*$-homomorphisms do not increase the norm, $\|\varphi_{ji}(a)\|$ decreases with $j$, and the limit exists. Let $P=\prod_iA_i$
({prf:ref}`prop-product-cstar-algebras`), and let $N$ be the set of all $(b_j)\in P$ with $\lim_j\|b_j\|=0$. It is an ideal of $P$. For
$b=(b_j)\in P$ the norm of $b+N$ is at most $\inf_k\sup_{j\geq k}\|b_j\|$, because the family that agrees with $b$ for all $j$ with
$j\not\geq k$ and is $0$ for the others is in $N$. It is at least this number, because
$\inf_k\sup_{j\geq k}\|b_j\|=\inf_k\sup_{j\geq k}\|b_j-c_j\|\leq\|b-c\|$ for all $c\in N$. For $a\in A_i$ let $\varphi_i(a)$ be the class in
$P/N$ of the family with the entries $\varphi_{ji}(a)$ for $j\geq i$ and $0$ for the other $j$. Then $\varphi_i$ is a $*$-homomorphism,
$\varphi_j\varphi_{ji}=\varphi_i$ for $i\leq j$, and $\|\varphi_i(a)\|=\lim_j\|\varphi_{ji}(a)\|$. The union of the subalgebras
$\varphi_i(A_i)$ is a $*$-subalgebra, because $I$ is directed. Let $L$ be its closure.

Let maps $\psi_i\colon A_i\to C$ be given as in {prf:ref}`def-inductive-limit-cstar`. For $a\in A_i$ and $j\geq i$ we have
$\|\psi_i(a)\|=\|\psi_j(\varphi_{ji}(a))\|\leq\|\varphi_{ji}(a)\|$, so $\|\psi_i(a)\|\leq\|\varphi_i(a)\|$. So $\psi(\varphi_i(a))=\psi_i(a)$
is a well-defined contractive $*$-homomorphism on the union of the $\varphi_i(A_i)$, and it extends to $L$. The extension is unique, because
the union is dense.

(2) Let $L'$ be the inductive limit in (1), with the maps $\varphi_i'\colon A_i\to L'$, and let $\psi\colon L'\to L$ be the $*$-homomorphism
with $\psi\varphi_i'=\varphi_i$. Its image is closed ({prf:ref}`thm-homomorphisms`) and dense, so $\psi$ is surjective. If
$\psi(\varphi_i'(a))=0$, then $\varphi_i(a)=0$, and so $\|\varphi_i'(a)\|=\lim_j\|\varphi_{ji}(a)\|=0$. So $\psi$ is injective on the
C*-algebra $\varphi_i'(A_i)$, and hence it is isometric there. So $\psi$ is isometric on a dense subspace, and it is an isomorphism. The last
claim is the case of inclusions $\varphi_{ji}$ and $\varphi_i$.
:::

:::{prf:lemma} Almost projections
:label: lem-almost-projections

1. Let $x\in A$ be self-adjoint with $\|x^2-x\|\leq\delta<\frac14$. Then there is a projection $p\in A$ with $\|x-p\|\leq2\delta$.
1. Let $p,q\in A$ be projections, and let $w\in A$ with $w=qwp$, $\|w^*w-p\|<1$, and $\|ww^*-q\|<1$. Then $p$ and $q$ are equivalent in $A$.

:::

:::{prf:proof}
(1) For $\lambda\in\sigma(x)$ we have $|\lambda|\,|\lambda-1|\leq\delta<\frac14$, so $\lambda\neq\frac12$. Let $f(\lambda)=0$ for
$\lambda<\frac12$ and $f(\lambda)=1$ for $\lambda>\frac12$. Then $f$ is continuous on $\sigma(x)$, and $f(0)=0$. So $p=f(x)$ is a projection
in $A$. If $\lambda\in\sigma(x)$ and $\lambda<\frac12$, then $|\lambda-1|>\frac12$, so $|\lambda-f(\lambda)|=|\lambda|\leq2\delta$. If
$\lambda>\frac12$, then $|\lambda-f(\lambda)|=|\lambda-1|\leq2\delta$. So $\|x-p\|\leq2\delta$.

(2) If $p=0$, then $w=0$, so $\|q\|<1$ and $q=0$. Let $p\neq0$. The element $w^*w$ is in the C*-algebra $pAp$ with unit $p$, and it is
invertible there. Let $r=(w^*w)^{-1/2}\in pAp$ and $v=wr$. Then $v^*v=p$. So $f=vv^*=w(w^*w)^{-1}w^*$ is a projection, with $qf=f$ and $fw=w$.
So $fww^*=ww^*$. Since $\|ww^*-q\|<1$, the element $ww^*$ is invertible in $qAq$, and we get $fq=q$. So $q=(fq)^*=qf=f$.
:::

A directed system $(A_i,\varphi_{ji})$ induces directed systems of the monoids $V(A_i)$ and of the groups $K_{00}(A_i)$ and $K_0(A_i)$. Direct
limits of abelian groups are described in {prf:ref}`def-direct-limit-of-rings`, and the same description is used for monoids: every
element comes from some index, and two elements with the same index have the same image in the limit if and only if their images agree at some
later index.

:::{prf:theorem} Inductive limits
:label: thm-k-zero-continuous

Let $L=\varinjlim A_i$ be an inductive limit of C*-algebras. Then the maps $\varphi_i\colon A_i\to L$ induce isomorphisms

$$
\varinjlim V(A_i)\cong V(L),\qquad\varinjlim K_{00}(A_i)\cong K_{00}(L),\qquad\varinjlim K_0(A_i)\cong K_0(L).
$$

In particular, the direct sum $\bigoplus_{\lambda\in\Lambda}B_\lambda$ of a family of C*-algebras
({prf:ref}`def-product-normed-algebras`) has the group
$K_0\bigl(\bigoplus_\lambda B_\lambda\bigr)\cong\bigoplus_\lambda K_0(B_\lambda)$.
:::

:::{prf:proof}
By the estimates in {prf:ref}`thm-matrices-cstar-algebra`, the conditions of {prf:ref}`prop-inductive-limit-cstar`(2) carry over to
matrices. So $M_n(L)=\varinjlim M_n(A_i)$.

*Every projection $p\in M_n(L)$ is equivalent to $\varphi_j(q)$ for some $j$ and some projection $q\in M_n(A_j)$.* There are $i$ and a
self-adjoint $a\in M_n(A_i)$ such that $b=\varphi_i(a)$ satisfies $\|b-p\|\leq\frac1{20}$. Then
$\|b^2-b\|\leq\|b(b-p)\|+\|(b-p)p\|+\|p-b\|<\frac16$. So there is $j\geq i$ with $\|c^2-c\|\leq\frac16$ for $c=\varphi_{ji}(a)$.
{prf:ref}`lem-almost-projections` gives a projection $q\in M_n(A_j)$ with $\|c-q\|\leq\frac13$. So
$\|\varphi_j(q)-p\|\leq\frac13+\frac1{20}<1$, and $\varphi_j(q)\sim p$ by {prf:ref}`thm-paths-projections`.

*If $p$ and $q$ are projections over $A_i$ with $\varphi_i(p)\sim\varphi_i(q)$, then $\varphi_{ki}(p)\sim\varphi_{ki}(q)$ for some
$k\geq i$.* We may assume that $p,q\in M_n(A_i)$. Let $v\in M_n(L)$ with $v^*v=\varphi_i(p)$ and $vv^*=\varphi_i(q)$. Then
$v=\varphi_i(q)v\varphi_i(p)$. So there are $j\geq i$ and $w\in M_n(A_j)$ such that $\varphi_j(w)$ is so close to $v$ that
$w'=\varphi_{ji}(q)w\varphi_{ji}(p)$ satisfies $\|\varphi_j(w'^*w'-\varphi_{ji}(p))\|<1$ and $\|\varphi_j(w'w'^*-\varphi_{ji}(q))\|<1$. By
{prf:ref}`prop-inductive-limit-cstar`(1) there is $k\geq j$ such that $\varphi_{kj}(w')$ satisfies the assumptions of
{prf:ref}`lem-almost-projections`(2) for the projections $\varphi_{ki}(p)$ and $\varphi_{ki}(q)$.

These two facts give the claim on $V(L)$. Let $x,y\in V(A_i)$ have the same image in $K_{00}(L)$. Then their images in $V(L)$ become equal
when some element is added, and this element and the equality come from some index $k\geq i$. So $x$ and $y$ have the same image in
$K_{00}(A_k)$. This gives the claim on $K_{00}(L)$. The conditions in {prf:ref}`prop-inductive-limit-cstar`(2) hold also for the maps
$\varphi_i^+\colon A_i^+\to L^+$, because $\varphi_i^+(a,\lambda)=0$ only if $\lambda=0$ and $\varphi_i(a)=0$. So
$K_{00}(L^+)=\varinjlim K_{00}(A_i^+)$. This isomorphism is compatible with the maps $\varepsilon_*$ to $\mathbb{Z}$, so it restricts to the
kernels, and this is the claim on $K_0(L)$.

The C*-algebra $\bigoplus_\lambda B_\lambda$ is the closure of the union of the subalgebras $\bigoplus_{\lambda\in F}B_\lambda$ for the finite
sets $F\subseteq\Lambda$. The last claim follows from {prf:ref}`prop-k-zero-functorial`(2).
:::

If $L$ is an AF algebra, it is an inductive limit of finite-dimensional algebras, which have units. For these $K_{00}(A_i)=K_0(A_i)$ by
{prf:ref}`prop-k-zero-unital`, and so $K_{00}(L)\cong K_0(L)$. So the group $K_0(L)$ of this page is the one in the dimension group of
$L$ ({prf:ref}`def-dimension-group`).

Now let $A$ have a unit. Then the elements of $K_0(A)=K_{00}(A)$ are the differences $[p]-[q]$ for projections $p$ and $q$ over $A$
({prf:ref}`prop-k-zero-unital`).

:::{prf:definition} Positive cone, scale, and stably finite algebras
:label: def-k-zero-order

Let $A\neq0$ be a C*-algebra with unit. The *positive cone* of $K_0(A)$ is the set $K_0(A)_+$ of the classes $[p]$ of the projections $p$
over $A$. The *scale* of $K_0(A)$ is the set of the classes $[p]$ of the projections $p\in A$. The algebra $A$ is *finite* if every
isometry of $A$ is unitary, that is, if $v^*v=1$ implies $vv^*=1$. It is *stably finite* if all algebras $M_n(A)$ with $n\geq1$ are
finite.
:::

:::{prf:proposition} The order of $K_0(A)$
:label: prop-k-zero-order

Let $A\neq0$ and $B\neq0$ be C*-algebras with unit.

1. We have $K_0(A)_++K_0(A)_+\subseteq K_0(A)_+$ and $K_0(A)=K_0(A)_+-K_0(A)_+$. For every $x\in K_0(A)$ there is $n\in\mathbb{N}$ such that
   $n[1]-x$ and $n[1]+x$ are in $K_0(A)_+$.
1. If $A$ is stably finite, then $K_0(A)_+\cap(-K_0(A)_+)=0$. So $x\leq y\Leftrightarrow y-x\in K_0(A)_+$ defines a partial order on
   $K_0(A)$, which is compatible with the addition, and $[1]$ is an order unit. Moreover, $[p]=0$ only for $p=0$.
1. If $\varphi\colon A\to B$ is a $*$-homomorphism, then $\varphi_*$ maps $K_0(A)_+$ into $K_0(B)_+$ and the scale of $K_0(A)$ into the
   scale of $K_0(B)$. If $\varphi(1)=1$, then $\varphi_*([1])=[1]$.

:::

:::{prf:proof}
(1) The first two claims are clear. Let $x=[p]-[q]$ with projections $p,q\in M_n(A)$. Then $n[1]-x=[1_n-p]+[q]$ and $n[1]+x=[p]+[1_n-q]$.

(2) Let $x=[p]$ and $-x=[q]$. Then $[p\oplus q]=0$. By {prf:ref}`thm-universal-property-of-the-group-completion` there is a projection
$r\in M_n(A)$ with $p\oplus q\oplus r\sim r$. We add $1_n-r$ and get $p\oplus q\oplus1_n\sim1_n$. After a permutation of the coordinates and
after adding zeros we have in some $M_N(A)$ the projections $e=1_n\oplus0$ and $f=1_n\oplus p\oplus q$, and there is $v\in M_N(A)$ with
$v^*v=f$ and $vv^*=e$. Let $w=v+(1-f)$. Since $ef=e$ and $v=ev=vf$, we have $(1-f)v=(1-f)ev=0$ and $v(1-f)=0$. So

$$
w^*w=f+(1-f)=1,\qquad ww^*=e+(1-f).
$$

Since $M_N(A)$ is finite, $e=f$. So $p=0$ and $q=0$, and $x=0$. The other claims follow with (1).

(3) This follows from $\varphi_*([p])=[\varphi(p)]$ ({prf:ref}`prop-k-zero-functorial`).
:::

:::{prf:theorem} Traces on $K_0$
:label: thm-traces-k-zero

Let $\tau\colon A\to\mathbb{C}$ be a positive linear functional with $\tau(ab)=\tau(ba)$ for all $a,b\in A$, and let
$\tau_n([a_{ij}])=\sum_i\tau(a_{ii})$ for $[a_{ij}]\in M_n(A)$.

1. There is exactly one group homomorphism $\tau_*\colon K_0(A)\to\mathbb{R}$ with $\tau_*([p]-[s(p)])=\tau_n(p-s(p))$ for all $n$ and all
   projections $p\in M_n(A^+)$. If $A$ has a unit, then $\tau_*([p])=\tau_n(p)\geq0$ for all projections $p\in M_n(A)$. So
   $\tau_*([1])=\tau(1)$, and $0\leq\tau_*(x)\leq\tau(1)$ for $x$ in the scale.
1. If $\varphi\colon B\to A$ is a $*$-homomorphism, then $(\tau\varphi)_*=\tau_*\varphi_*$.
1. If $A\neq0$ has a unit and $\tau$ is faithful, that is, if $\tau(a^*a)=0$ only for $a=0$, then $A$ is stably finite.

:::

:::{prf:proof}
(1) Let $\sigma(a,\lambda)=\tau(a)$ for $(a,\lambda)\in A^+$. This is a linear functional on $A^+$ with $\sigma(xy)=\sigma(yx)$ for all $x,y\in
A^+$. Let $p\in M_m(A^+)$ and $q\in M_n(A^+)$ be projections with
$p=v^*v$ and $q=vv^*$. Then

$$
\sigma_m(p)=\sum_{i,j}\sigma(v_{ji}^*v_{ji})=\sum_{i,j}\sigma(v_{ji}v_{ji}^*)=\sigma_n(q),
$$

where $\sigma_m$ is the sum of the values of $\sigma$ on the diagonal. Moreover $\sigma_{m+n}(p\oplus q)=\sigma_m(p)+\sigma_n(q)$. So there is a
homomorphism $K_{00}(A^+)\to\mathbb{C}$ with $[p]\mapsto\sigma_n(p)$. Let
$\tau_*$ be its restriction to $K_0(A)$. Since $\sigma(0,\lambda)=0$, we have $\tau_*([p]-[s(p)])=\sigma_n(p)=\tau_n(p-s(p))$. This is a real
number, because $p-s(p)$ is self-adjoint and $\tau(a^*)=\overline{\tau(a)}$.
The uniqueness follows from {prf:ref}`prop-standard-picture-k-zero`. If $A$ has a unit and $p\in M_n(A)$, then $[p]\in K_{00}(A)$ is
identified with the class of $p\in M_n(A)\subseteq M_n(A^+)$, and $s(p)=0$. So
$\tau_*([p])=\tau_n(p)=\sum_{i,j}\tau(p_{ji}^*p_{ji})\geq0$. For $p\in A$ we have $\tau(p)=\tau(1)-\tau(1-p)\leq\tau(1)$.

(2) For a projection $p\in M_n(B^+)$ both homomorphisms map $[p]-[s(p)]$ to $\tau_n(\varphi(p-s(p)))$.

(3) Let $v\in M_n(A)$ with $v^*v=1$, and let $e=1-vv^*$. This is a projection, and $\tau_n(e)=\tau_n(1)-\tau_n(vv^*)=\tau_n(1)-\tau_n(v^*v)=0$.
Since $\tau_n(e)=\sum_{i,j}\tau(e_{ji}^*e_{ji})$, all entries of $e$ are
$0$. So $vv^*=1$.
:::

:::{prf:theorem} Finite-dimensional C*-algebras
:label: thm-k-zero-finite-dimensional

Let $A=M_{n_1}\oplus\dots\oplus M_{n_r}$ and $B=M_{m_1}\oplus\dots\oplus M_{m_s}$ with $n_k,m_l\geq1$.

1. There is an isomorphism $K_0(A)\to\mathbb{Z}^r$ that maps the class of a projection $p=(p_1,\dots,p_r)$ over $A$ to the ranks of
   $p_1,\dots,p_r$. It maps $K_0(A)_+$ onto $\mathbb{N}^r$, $[1]$ to $(n_1,\dots,n_r)$, and the scale onto the set of all $x\in\mathbb{N}^r$
   with $x_k\leq n_k$ for all $k$.
1. Let $\varphi\colon A\to B$ be a $*$-homomorphism, and let $a_{lk}$ be the rank of the $l$-th component of $\varphi(e_k)$, where $e_k$ is a
   projection of rank $1$ in the summand $M_{n_k}$. Then $\varphi_*\colon\mathbb{Z}^r\to\mathbb{Z}^s$ is
   given by the matrix $[a_{lk}]$. If $\varphi(1)=1$, then $a_{lk}$ is the multiplicity with which $M_{n_k}$ is embedded in $M_{m_l}$, as in
   {prf:ref}`def-bratteli-diagram`.

:::

:::{prf:proof}
(1) We have $M_n(A)=M_{nn_1}\oplus\dots\oplus M_{nn_r}$. Two projections over $A$ are equivalent if and only if their components in every summand
are equivalent, that is, if and only if these have the same rank. Every element of $\mathbb{N}^r$ is the
family of the ranks of a projection over $A$. So the ranks define an isomorphism $V(A)\cong\mathbb{N}^r$, and it induces an isomorphism
$K_0(A)\cong\mathbb{Z}^r$. The other claims follow, because the projections in $A$ are the families of projections $p_k\in M_{n_k}$.

(2) Under the isomorphism in (1) the class of $e_k$ is the $k$-th element of the standard basis of $\mathbb{Z}^r$. So the first claim follows
from $\varphi_*([e_k])=[\varphi(e_k)]$. Let $\varphi(1)=1$, and let $b_{lk}$ be the multiplicities. By
{prf:ref}`thm-finite-dimensional`, the $l$-th component of $\varphi(x_1,\dots,x_r)$ is unitarily equivalent to the block diagonal matrix in
which every $x_k$ occurs $b_{lk}$ times. So its rank for the element $e_k$ is $b_{lk}$.
:::

:::{prf:example} Operators, functions, and a UHF algebra
:label: ex-k-zero-examples

Let $H$ be an infinite-dimensional Hilbert space.

1. The algebra $\mathcal{K}(H)$ of the compact operators is the closure of the directed union of the subalgebras $B(F)$, where $F$ is a
   finite-dimensional subspace of $H$ and the operators in $B(F)$ are extended by $0$ on $F^\perp$. The inclusions
   $B(F)\to B(F')$ preserve the rank. So the rank gives an isomorphism $K_0(\mathcal{K}(H))\cong\mathbb{Z}$.
1. We have $K_0(B(H))=0$. Let $p$ be a projection over $B(H)$, that is, a projection of a Hilbert space $H^n$. The direct sum $K$ of countably
   many copies of $H^n$ is isomorphic to $H$. So there is a projection $q\in B(H)$ that corresponds to the projection
   $p\oplus p\oplus\dotsb$ of $K$. Then $p\oplus q\sim q$, and so $[p]=0$. In particular, $B(H)$ is not stably finite, and the homomorphism
   $K_0(\mathcal{K}(H))\to K_0(B(H))$ in {prf:ref}`thm-k-zero-half-exact` is not injective.
1. The algebra $C([0,1])$ is homotopy equivalent to $\mathbb{C}$, by the evaluation at $0$, the inclusion of the constants, and the maps
   $\varphi_t(f)(s)=f(ts)$. So $K_0(C([0,1]))=\mathbb{Z}[1]$ by {prf:ref}`thm-k-zero-homotopy`. The map
   $\pi(f)=(f(0),f(1))$ is a surjective $*$-homomorphism $C([0,1])\to\mathbb{C}\oplus\mathbb{C}$. The image of $\pi_*$ is the subgroup of
   $\mathbb{Z}^2$ generated by $(1,1)$. So $\pi_*$ is not surjective.
1. Let $A$ be the closure of the union of an increasing sequence of subalgebras $A_n\cong M_{2^n}$ for $n\geq0$ that have the same unit. The
   algebras $A_n$ have exactly one tracial state each, so these define a tracial state $\tau$ on the union, and on $A$ by continuity. By
   {prf:ref}`thm-k-zero-finite-dimensional`, $K_0(A_n)=\mathbb{Z}$, the inclusion of $A_n$ into $A_{n+1}$ induces the multiplication by $2$,
   and $\tau_*$ maps the class of a projection of rank $k$ in $A_n$ to $k2^{-n}$. So
   $\tau_*\colon K_0(A)\to\mathbb{R}$ is injective, its image is the group $\mathbb{Z}[\frac12]$ of the dyadic rational numbers, and $K_0(A)_+$ is
   mapped onto the set of the numbers $\geq0$ in it.

:::

% history

In the comparison theory of Murray and von Neumann for finite factors, which Blackadar regards as
the $K_0$-theory of factors, the equivalence of projections is decided by a dimension function
with real values. In the case of type II$_1$ it gives the group $\mathbb{R}$; for other
C*-algebras the group $K_0(A)$ takes the place of the real numbers (Section 2.2 of
{cite}`Blackadar1998`).

Blackadar's book contains the exactness of the sequence in the middle, the two examples that show
that the outer maps need not be injective or surjective (Theorem 5.6.1 and 5.6.2 of
{cite}`Blackadar1998`), and the order of $K_0(A)$ for stably finite algebras (Proposition 6.3.3 of
{cite}`Blackadar1998`). There the limit theorem is deduced from the stability of idempotents under
small perturbations, for normed algebras that need not be complete (5.2.4 of
{cite}`Blackadar1998`); his later book describes the inductive limit as a subalgebra of a quotient
of a product, as in the proof of {prf:ref}`prop-inductive-limit-cstar` (II.8.2.1 of
{cite}`Blackadar2006`). Strung's book proves the limit theorem for sequences of C*-algebras with
unit (Theorem 12.2.4 of {cite}`Strung2021`). The condition that $A$ has a unit cannot simply be
omitted in the statements on the order: for $A=C_0(\mathbb{R}^2)$ one has $K_0(A)\cong\mathbb{Z}$, but there is no projection over
$A$ except $0$ (5.5.3 and 6.3.1 of {cite}`Blackadar1998`).

The groups $K_0(A)$ of AF algebras with their order and scale classify these algebras
({prf:ref}`thm-elliott-af`); this is due to Elliott {cite:p}`Elliott1976`.

% formalisation-note

The results of this page are in the library Tau Ceti, in files by the Tau Ceti contributors. The files are in the folder
`TauCeti/Analysis/CStarAlgebra`: exactness and direct sums in `Projection/KZero` and `C0DirectSum`, inductive limits in
`InductiveLimit`, almost projections in `Projection/Approximate.lean`, traces in `TracePairing` and
`DedekindFinite.lean`, and finite-dimensional algebras in `FiniteDimensional`. The positive cone and the scale are defined in the
folder `TauCeti/LinearAlgebra/Matrix/ProjectionMonoid`. That the cone of a stably finite algebra defines an order was not found in either
library.
