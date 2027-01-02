(sec-lattice-isomorphism-certificates)=
# Certificates for isomorphisms of lattices over finite groups


An isomorphism between two lattices over a finite group with a prescribed residue modulo an integer can need exponentially many binary
digits, and yet its existence can be checked quickly from short data: local maps at finitely many primes, a reduced norm, and products of
powers of small units.

For example, let the cyclic group $Q$ of order $5$ act on $\mathbb{Z}[\zeta_5]\cong\mathbb{Z}^4$ by multiplication by $\zeta_5$, and let
$\varepsilon=\frac12(1+\sqrt5)$. The isomorphisms of this lattice onto itself are the multiplications by the units
$\pm\zeta_5^k\varepsilon^j$. Every isomorphism whose matrix has the residue modulo $3^m$ of the matrix of $\varepsilon^{(3^{m-1}-1)/2}$ has
an entry of absolute value at least $\varepsilon^{(3^{m-1}-1)/2}/4$, although the residue and the modulus have only $O(m)$ binary digits
({prf:ref}`thm-lattice-isomorphism-height`). {prf:ref}`thm-lattice-isomorphism-np` gives for these instances certificates whose length is
polynomial in $m$: in them, units appear as products of powers of small units, with the exponents written in binary.

This page contains, as its main results, the theorem that the existence of an isomorphism of lattices over a finite group with a prescribed
residue is a problem in $\mathsf{NP}$ ({prf:ref}`thm-lattice-isomorphism-np`), also with a condition of nonvanishing of a polynomial given
by a circuit ({prf:ref}`thm-lattice-isomorphism-polynomial`); the same for surjections ({prf:ref}`prop-lattice-surjection-np`), for
surjections with prescribed values ({prf:ref}`prop-relative-surjection-np`), for maps that send a sublattice onto the target
({prf:ref}`prop-designated-generation-np`), and for these problems with a polynomial condition ({prf:ref}`prop-surjection-polynomial-np`);
maps of small size in a range of surplus multiplicities ({prf:ref}`prop-multiplicity-surplus`); and instances in which every solution has
exponentially many digits ({prf:ref}`thm-lattice-isomorphism-height`). It also contains the arithmetic in the centres of rational group
algebras: the size of the coefficients of central elements ({prf:ref}`lem-central-coefficients`), the cyclotomic fields that contain the
centres ({prf:ref}`lem-cyclotomic-arithmetic` and {prf:ref}`lem-centre-embeddings`), tests for signs and for totally definite quaternion
algebras ({prf:ref}`lem-signature-tests`), the computation of the endomorphism orders, of their reduced traces and norms, and of their
discriminants ({prf:ref}`lem-endomorphism-orders`), and the balancing of elements by small units ({prf:ref}`lem-balancing-units`); the
criterion that glues local maps ({prf:ref}`lem-component-gluing`) and the two ways of certifying a component
({prf:ref}`lem-component-routes`); exponential sums ({prf:ref}`lem-exponential-sums`), elementary matrices
({prf:ref}`lem-elementary-words`), and the reduction of algebraic numbers modulo primes ({prf:ref}`lem-algebraic-sizes`); and the problems
of surjections with their parametrisations by isomorphisms ({prf:ref}`def-surjection-problems` and
{prf:ref}`lem-surjection-parametrisations`).

**Conventions.** On this page $Q$ is a finite group with identity $1$, $m=|Q|$ is its order, and $e$ is its exponent, the least common
multiple of the orders of its elements. We put $\zeta=\zeta_e=\exp(2\pi i/e)$, $E=\mathbb{Q}(\zeta)$, and $\varphi=[E:\mathbb{Q}]$, which is
the number of integers $a$ with $1\leq a\leq e$ and $\gcd(a,e)=1$ ({prf:ref}`prop-cyclotomic-field-galois`(2)); the *coordinates* of $x\in
E$ are the rational numbers $x_0,\dots,x_{\varphi-1}$ with $x=\sum_jx_j\zeta^j$. The group algebra $\mathbb{Q}Q$ has the basis $Q$, its
elements are written $\sum_{g\in Q}a_gg$, and the $a_g$ are their *coefficients*; $Z(\mathbb{Q}Q)$ is its centre. Lattices over $Q$,
$Q$-maps, sublattices, saturated subgroups, the matrices of a lattice in a basis, the groups $\mathbb{Z}_{(p)}L\subseteq L_{\mathbb{Q}}$ for
a prime $p$, and local isomorphism are those of {prf:ref}`def-lattice-over-finite-group`. If $\rho(q)$ are the matrices of a $Q$-lattice $L$
and $z=\sum_ga_gg\in\mathbb{Q}Q$, then $\rho(z)=\sum_ga_g\rho(g)$ is the matrix of the action of $z$ on $L_{\mathbb{Q}}$; a matrix with
rational entries is *$p$-integral* if its entries lie in $\mathbb{Z}_{(p)}=\{a/b:a,b\in\mathbb{Z},\ p\nmid b\}$, and $v_p$ is the $p$-adic
valuation of rational numbers, with $v_p(0)=\infty$. Two homomorphisms $f,f'\colon M\to N$ of abelian groups are *congruent modulo $u$*,
written $f\equiv f'\pmod u$, if $f(x)-f'(x)\in uN$ for all $x\in M$; for free groups of finite rank with bases this means that their
matrices are congruent entry by entry. For a number field $K$, $\mathcal{O}_K$ is its ring of integers and
$\mathbb{Z}_{(p)}\mathcal{O}_K=\{x/k:x\in\mathcal{O}_K,\ k\geq1,\ p\nmid k\}$.

Computations are those of the page on nondeterministic polynomial time ([](#sec-nondeterministic-polynomial-time)): data are encoded as in
{prf:ref}`def-data-encoding`, and $\mathsf{P}$ and $\mathsf{NP}$ are the classes of {prf:ref}`def-np-problem`. A finite group is given by
its *multiplication table*: the group is $\{1,\dots,m\}$ and the table is the matrix of the products. A $Q$-lattice is given by the matrices
of the elements of $Q$ in a basis, and an element of $E$ by its coordinates. The *size* of an input is the size of its datum, and
“polynomial” means bounded by a polynomial in the size of the input. Since the multiplication table has $m^2$ entries, $m$, $e$, and
$\varphi$ are at most the size of an input that contains it, and so is the rank of every lattice in the input.

(sec-centres-of-rational-group-algebras)=
## Centres of rational group algebras

:::{prf:lemma} Coefficients of central elements
:label: lem-central-coefficients

Let $Q$ be a finite group of order $m$, let $z=\sum_ga_gg\in\mathbb{Q}Q$ be central, and let $\kappa(z)$ be the largest absolute value of a
complex eigenvalue of the $\mathbb{Q}$-linear map $\lambda_z\colon\mathbb{Q}Q\to\mathbb{Q}Q$, $x\mapsto zx$.

1. We have $|a_g|\leq\kappa(z)$ for every $g\in Q$.
1. Let $R=\mathbb{Z}$, or $R=\mathbb{Z}_{(p)}$ for a prime $p$. If $z$ is integral over $R$, then $ma_g\in R$ for every $g$. In particular,
   for every central idempotent $c$ of $\mathbb{Q}Q$ we have $mc\in\mathbb{Z}Q$, and the coefficients of $c$ have absolute value at most
   $1$.
1. Let $c$ be a central idempotent of $\mathbb{Q}Q$ such that $K=cZ(\mathbb{Q}Q)$ is a field, with the unit element $c$. For $z\in K$ the
   complex eigenvalues of $\lambda_z$ are the numbers $\sigma(z)$ for the embeddings $\sigma$ of $K$ and, if $c\neq1$, the number $0$; so
   $\kappa(z)=\max_\sigma|\sigma(z)|$. An element of $K$ is integral over $R$ as an element of the ring $K$ if and only if it is integral
   over $R$ as an element of $\mathbb{Q}Q$.
:::

:::{prf:proof}
For $h\in Q$ the map $\lambda_h$ permutes the basis $Q$, without fixed points if $h\neq1$; so $\operatorname{tr}\lambda_h=m$ if $h=1$ and
$\operatorname{tr}\lambda_h=0$ otherwise. Hence $\operatorname{tr}\lambda_{zg^{-1}}=\sum_ha_h\operatorname{tr}\lambda_{hg^{-1}}=ma_g$.

(1) and (2). Let $g\in Q$ have the order $k$. Over $\mathbb{C}$ the map $\lambda_{g^{-1}}$ satisfies $\lambda_{g^{-1}}^k=1$, and $t^k-1$ has
$k$ distinct zeros, so $\mathbb{C}Q$ is the direct sum of the eigenspaces $W_\nu$ of $\lambda_{g^{-1}}$, for $k$-th roots of unity $\nu$
({prf:ref}`thm-diagonalisable-endomorphisms`). Since $z$ is central, $\lambda_z$ commutes with $\lambda_{g^{-1}}$ and maps every $W_\nu$
into itself, and $\lambda_{zg^{-1}}=\lambda_z\lambda_{g^{-1}}$ acts on $W_\nu$ as $\nu\lambda_z$. So

$$
ma_g=\operatorname{tr}\lambda_{zg^{-1}}=\sum_\nu\nu\operatorname{tr}(\lambda_z|_{W_\nu}).
$$

The trace of $\lambda_z|_{W_\nu}$ is the sum of its eigenvalues with multiplicities ({prf:ref}`cor-trace-determinant-eigenvalues`), which
are eigenvalues of $\lambda_z$; so $|\operatorname{tr}(\lambda_z|_{W_\nu})|\leq\dim W_\nu\,\kappa(z)$, and $m|a_g|\leq m\kappa(z)$. If
$f(z)=0$ for a monic $f\in R[t]$, then $f(\lambda_z)=\lambda_{f(z)}=0$, so every eigenvalue of $\lambda_z$ is a zero of $f$ and integral
over $R$. Roots of unity are integral over $\mathbb{Z}$, so $ma_g$ is integral over $R$ ({prf:ref}`cor-integral-closure-is-a-ring`); it is
rational, and $R$ is integrally closed ({prf:ref}`prop-integrally-closed-domains`), so $ma_g\in R$. A central idempotent $c$ is a zero of
$t^2-t$, and the eigenvalues of $\lambda_c$ are $0$ or $1$.

(3) The subspaces $c\mathbb{Q}Q$ and $(1-c)\mathbb{Q}Q$ are invariant under $\lambda_z$, their sum is $\mathbb{Q}Q$ and is direct, and
$\lambda_z$ vanishes on the second one, since $z(1-c)=zc(1-c)=0$. The first one is a vector space over the field $K$, with $c$ acting as the
identity, of some dimension $t\geq1$, and $\lambda_z$ acts on it as the scalar $z$. In a basis over $K$ it is therefore the direct sum of
$t$ copies of the multiplication by $z$ on $K$, whose characteristic polynomial is $\prod_\sigma(t-\sigma(z))$
({prf:ref}`thm-trace-norm-embeddings`(2)). If $f(z)=0$ in $K$ for a monic $f\in R[t]$, where the constant term is multiplied by the unit
element $c$, then $tf(t)$ vanishes at $z$ in $\mathbb{Q}Q$; if $f(z)=0$ in $\mathbb{Q}Q$, then $cf(z)=0$ is the same equation in $K$.
:::

:::{prf:lemma} Arithmetic in a cyclotomic field
:label: lem-cyclotomic-arithmetic

Let $e\geq1$, $\zeta=\zeta_e$, $E=\mathbb{Q}(\zeta)$, $\varphi=[E:\mathbb{Q}]$, and let $\Phi_e$ be the minimal polynomial of $\zeta$.

1. $\Phi_e$ is a monic polynomial of degree $\varphi$ with integral coefficients of absolute value at most $2^\varphi$, and
   $t^e-1=\prod_{k\mid e}\Phi_k$. There is an algorithm that computes $\Phi_e$ from $e$ in time polynomial in $e$.
1. Let $a\in\mathbb{Q}[t]$ have degree at most $k$ and coefficients of absolute value at most $R$. The remainder $r$ of $a$ on division by
   $\Phi_e$ has degree less than $\varphi$, $a(\zeta)=r(\zeta)$, and the coefficients of $r$ have absolute value at most
   $R(1+2^\varphi)^{k+1}$. In particular, for every integer $j$ the coordinates of $\zeta^j$ are integers of absolute value at most
   $(1+2^\varphi)^e$.
1. An element of $E$ lies in $\mathcal{O}_E=\mathbb{Z}[\zeta]$ if and only if its coordinates are integers, and, for a prime number $p$, in
   $\mathbb{Z}_{(p)}\mathcal{O}_E$ if and only if its coordinates lie in $\mathbb{Z}_{(p)}$. For every subfield $K$ of $E$ we have
   $K\cap\mathcal{O}_E=\mathcal{O}_K$ and $K\cap\mathbb{Z}_{(p)}\mathcal{O}_E=\mathbb{Z}_{(p)}\mathcal{O}_K$, and
   $\mathbb{Z}_{(p)}\mathcal{O}_K$ is the set of the elements of $K$ that are integral over $\mathbb{Z}_{(p)}$.
1. There are algorithms, running in time polynomial in $e$ and in the sizes of the other data, that compute: from the coordinates of $x,y\in
   E$ the coordinates of $x+y$, of $xy$, and of $x^{-1}$ if $x\neq0$; and from a prime power $p^A$ with $A\geq1$, the coordinates of
   $x\in\mathcal{O}_E$, and an integer $a\geq0$, the coordinates in $\{0,\dots,p^A-1\}$ of an element $y\in\mathcal{O}_E$ with $y-x^a\in
   p^A\mathcal{O}_E$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-cyclotomic-field-galois`(1) and (2), $\Phi_e=\prod_a(t-\zeta^a)$ over the $\varphi$ integers $1\leq a\leq e$ with
$\gcd(a,e)=1$, and it has integral coefficients. The coefficient of $t^{\varphi-j}$ is, up to sign, a sum of $\binom\varphi j\leq2^\varphi$
products of numbers of absolute value $1$. The zeros of $t^e-1$ are the $e$ numbers $\zeta^a$, $0\leq a<e$, and $\zeta^a$ is a primitive
$k$-th root of unity for exactly one divisor $k$ of $e$, so $t^e-1=\prod_{k\mid e}\Phi_k$. The algorithm computes $\Phi_k$ for the divisors
$k$ of $e$ in increasing order as the quotient of $t^k-1$ by the product $g_k$ of the $\Phi_{k'}$ with $k'\mid k$ and $k'<k$, by long
division by the monic polynomial $g_k$. The polynomial $g_k$ is the product of the factors $t-\zeta^a$ for the $k-\varphi(k)$ nonprimitive
$k$-th roots of unity, so its coefficients have absolute value at most $2^k$, and so have those of $\Phi_k$; every intermediate remainder in
the division is $t^k-1$ minus the product of $g_k$ with a part of $\Phi_k$, so its coefficients have absolute value at most $1+k4^k$. So
there are $O(e^3)$ operations on integers of $O(e)$ binary digits ({prf:ref}`prop-integer-arithmetic-polynomial-time`).

(2) Long division by the monic $\Phi_e$ subtracts in each of at most $k+1$ steps a multiple $ct^i\Phi_e$, where $c$ is the leading
coefficient of the current remainder; if the coefficients of the remainder have absolute value at most $R'$, those of the new remainder have
absolute value at most $R'(1+2^\varphi)$. We have $a=q\Phi_e+r$ with $\deg r<\varphi$, and $\Phi_e(\zeta)=0$. For an integer $j$ we have
$\zeta^j=\zeta^{j'}$ with $0\leq j'<e$, and $t^{j'}$ has degree less than $e$.

(3) By {prf:ref}`thm-cyclotomic-integers`, $\mathcal{O}_E=\mathbb{Z}[\zeta]$, and $1,\zeta,\dots,\zeta^{\varphi-1}$ is a basis of this group
({prf:ref}`prop-cyclotomic-field-galois`(2)), which gives the first claim; the second follows on clearing denominators prime to $p$. Both
$K\cap\mathcal{O}_E$ and $\mathcal{O}_K$ are the set of the elements of $K$ that are integral over $\mathbb{Z}$, so they are equal. If $x\in
K\cap\mathbb{Z}_{(p)}\mathcal{O}_E$, then $kx\in\mathcal{O}_E$ for an integer $k\geq1$ with $p\nmid k$, so $kx\in\mathcal{O}_K$; the
converse inclusion is clear. Elements of $\mathbb{Z}_{(p)}\mathcal{O}_K$ are integral over $\mathbb{Z}_{(p)}$
({prf:ref}`cor-integral-closure-is-a-ring`). If $x\in K$ satisfies $x^j+a_1x^{j-1}+\dots+a_j=0$ with $a_l\in\mathbb{Z}_{(p)}$, and $k\geq1$
is a common denominator of the $a_l$ with $p\nmid k$, then $(kx)^j+ka_1(kx)^{j-1}+\dots+k^ja_j=0$ has integral coefficients, so
$kx\in\mathcal{O}_K$.

(4) Sums are computed coordinatewise. For products the algorithm multiplies the polynomials $\sum_jx_jt^j$ and $\sum_jy_jt^j$ and reduces
the product modulo $\Phi_e$ by (2); the coordinates of the result have absolute value at most $\varphi R^2(1+2^\varphi)^{2\varphi}$ if those
of $x$ and $y$ are at most $R$, and the common denominators multiply. The inverse is the solution $y$ of the linear system $xy=1$, whose
matrix is the matrix of the multiplication by $x$ ({prf:ref}`prop-modular-polynomial-time`(7)). Since
$\mathbb{Z}[\zeta]\cong\mathbb{Z}[t]/(\Phi_e)$ ({prf:ref}`prop-cyclotomic-field-galois`(2)), the residue of a product modulo
$p^A\mathcal{O}_E$ is obtained by multiplying, reducing modulo $\Phi_e$, and reducing the coordinates modulo $p^A$; the power $x^a$ is
computed by repeated squaring with $O(\ell(a))$ such products, as in {prf:ref}`prop-modular-polynomial-time`(3). All integers stay below
$\varphi p^{2A}(1+2^\varphi)^{2\varphi}$ in absolute value ({prf:ref}`lem-polynomial-time-closure`).
:::

:::{prf:lemma} Centres embedded in a cyclotomic field
:label: lem-centre-embeddings

Let $Q$ be a finite group of order $m$ and exponent $e$, with the conjugacy classes $C_1,\dots,C_h$ and the class sums $\hat C_j=\sum_{g\in
C_j}g$, and let $E=\mathbb{Q}(\zeta_e)$ and $\varphi=[E:\mathbb{Q}]$.

1. An element $\sum_ga_gg$ of $\mathbb{Q}Q$ is central if and only if $a_g=a_{g'}$ whenever $g$ and $g'$ are conjugate. The class sums form
   a basis of $Z(\mathbb{Q}Q)$, and $\hat C_i\hat C_j=\sum_k\gamma_{ijk}\hat C_k$, where $\gamma_{ijk}$ is the number of pairs $(x,y)\in
   C_i\times C_j$ with $xy=g_k$ for a fixed $g_k\in C_k$.
1. Let $c$ be a central idempotent of $\mathbb{Q}Q$, let $K=cZ(\mathbb{Q}Q)$, and let $\psi\colon Z(\mathbb{Q}Q)\to F$ be a homomorphism of
   rings into a field $F$ with $\psi(c)=1$ whose restriction to $K$ is injective. Then $K$ is a field with the unit element $c$, and
   $c\mathbb{Q}Q$ is a simple algebra with the centre $K$.
1. Let $c$ be a central idempotent such that $K=cZ(\mathbb{Q}Q)$ is a field. There is a homomorphism of rings $\psi\colon Z(\mathbb{Q}Q)\to
   E$ with $\psi(c)=1$ whose restriction to $K$ is injective, such that the coordinates of each $\psi(\hat C_j)$ are rational numbers $a/b$
   with integers $a$ and $1\leq b\leq m$ and $|a/b|\leq m(1+2^\varphi)^e$.
1. In the situation of (2) with $F=E$, every embedding of the field $K$ is $\sigma_a\circ\psi|_K$ for some automorphism $\sigma_a$ of $E$.
:::

:::{prf:proof}
(1) An element $z$ is central if and only if $hzh^{-1}=z$ for every $h\in Q$, and $hzh^{-1}=\sum_ga_gh gh^{-1}$. The class sums are central
and linearly independent, since the classes are disjoint, and they span the central elements. The coefficient of $g_k$ in $\hat C_i\hat
C_j=\sum_{x\in C_i,y\in C_j}xy$ is $\gamma_{ijk}$.

(2) The set $K$ is a commutative ring with the unit element $c$. Since $\psi|_K$ is injective, $K$ has no zero divisors, and since it has
finite dimension over $\mathbb{Q}$, multiplication by a nonzero element is bijective, so $K$ is a field. By {prf:ref}`thm-maschke` and
{prf:ref}`thm-group-algebra-structure`, $\mathbb{Q}Q$ is a product $A_1\times\dots\times A_r$ of simple algebras
({prf:ref}`prop-matrix-division-ring`(1)), and $Z(\mathbb{Q}Q)$ is the product of the centres of the $A_j$, which are fields. A central
idempotent of a product of fields has the components $0$ and $1$, so $c$ is the sum of the unit elements of the $A_j$ for $j$ in a set $J$,
and $K\cong\prod_{j\in J}Z(A_j)$. Since $K$ is a field, $|J|=1$, and $c\mathbb{Q}Q$ is the simple algebra $A_j$ with the centre $K$.

(3) Let $\sigma_0$ be an embedding of $K$. The map $\omega\colon Z(\mathbb{C}Q)\to\mathbb{C}$ with $\omega(\sum_jt_j\hat
C_j)=\sum_jt_j\sigma_0(c\hat C_j)$ is $\mathbb{C}$-linear and multiplicative, since $z\mapsto\sigma_0(cz)$ is a homomorphism of rings on
$Z(\mathbb{Q}Q)$ and the structure constants $\gamma_{ijk}$ are rational, and $\omega(1)=\sigma_0(c)=1$. By {prf:ref}`thm-maschke` and
{prf:ref}`thm-group-algebra-structure`, $\mathbb{C}Q\cong M_{n_1}(D_1)\times\dots\times M_{n_r}(D_r)$, where $D_k=\operatorname{End}(V_k)$
for the simple modules $V_k$, and $D_k=\mathbb{C}$ by {prf:ref}`lem-irreducible-representation-endomorphism-dimension`. So $Z(\mathbb{C}Q)$
is the product of $r$ copies of $\mathbb{C}$, its element $(t_1,\dots,t_r)$ acts on $V_k$ as the scalar $t_k$, and the unit elements
$\epsilon_k$ of the factors satisfy $\sum_k\omega(\epsilon_k)=1$ and $\omega(\epsilon_k)\omega(\epsilon_l)=0$ for $k\neq l$. So
$\omega(\epsilon_k)=1$ for exactly one $k$, and $\omega(z)$ is the scalar by which $z$ acts on $V=V_k$. Taking traces on $V$ and using that
the character $\chi$ of $V$ is constant on conjugacy classes ({prf:ref}`prop-representation-character-basic-properties`), we get

$$
\sigma_0(c\hat C_j)=\omega(\hat C_j)=\frac{|C_j|\,\chi(g_j)}{\chi(1)}\qquad(g_j\in C_j).
$$

For $g\in Q$ the eigenvalues $\mu$ of the action of $g$ on $V$ satisfy $\mu^e=1$, so they are powers of $\zeta_e$
({prf:ref}`prop-cyclotomic-field-galois`(1)), and $\chi(g)$ is the sum of $\chi(1)\leq m$ of them
({prf:ref}`cor-trace-determinant-eigenvalues`). So $\sigma_0(c\hat C_j)\in E$, and by {prf:ref}`lem-cyclotomic-arithmetic`(2) its
coordinates are $a/\chi(1)$ with $|a/\chi(1)|\leq|C_j|(1+2^\varphi)^e$. The map $\psi(z)=\sigma_0(cz)$ has the required properties, since
the $c\hat C_j$ span $K$.

(4) The field $\psi(K)$ is a subfield of $E$, and every embedding of it is the restriction of some $\sigma_a$
({prf:ref}`prop-cyclotomic-field-galois`(4)).
:::

:::{prf:lemma} Tests for signs and for totally definite quaternion algebras
:label: lem-signature-tests

Let $K$ be a number field of degree $s$ with $r_1$ real embeddings, let $B$ be a central simple algebra of degree $d$ over $K$, and let
$V\neq0$ be a $B$-module of finite dimension over $\mathbb{Q}$. For $x\in K$ let $P_x$ and $Q_x$ be the quadratic forms over $\mathbb{Q}$ on
$K$ and on $B$ given by $P_x(y)=\operatorname{tr}_{\mathbb{Q}}(xy^2)_V$ and $Q_x(y)=\operatorname{tr}_{\mathbb{Q}}(xy^2)_V$, where $w_V$ is
the map $v\mapsto wv$ on $V$; their bilinear forms $(y,y')\mapsto\operatorname{tr}_{\mathbb{Q}}(xyy')_V$ are symmetric. For a quadratic form
$F$ over $\mathbb{Q}$ let $\operatorname{sgn}F=p(F)-q(F)$, with the numbers $p$ and $q$ of {prf:ref}`thm-sylvester-law-of-inertia`.

1. For $x\in K^\times$ we have $\operatorname{sgn}P_x=\sum_\sigma\operatorname{sign}\sigma(x)$, the sum over the real embeddings $\sigma$ of
   $K$, and $\operatorname{sgn}Q_x=d\sum_{\sigma}\pm\operatorname{sign}\sigma(x)$, with the sign $+$ if the real place of $\sigma$ is not
   ramified in $B$ and $-$ if it is ramified.
1. Let $\Delta(x)=d\operatorname{sgn}P_x-\operatorname{sgn}Q_x$. Then $\Delta(x)=2d\sum_\sigma\operatorname{sign}\sigma(x)$, the sum over
   the real embeddings whose places are ramified in $B$. So $x\in K^\times$ is positive at all real places that are ramified in $B$ if and
   only if $\Delta(x)=\Delta(1)$, and $B$ is a totally definite quaternion algebra if and only if $d=2$, $\operatorname{sgn}P_1=s$, and
   $\Delta(1)=4s$.
1. There is an algorithm that computes $\operatorname{sgn}F$ in polynomial time from the symmetric matrix $G\in M_k(\mathbb{Q})$ of the
   bilinear form of $F$ in a basis.
:::

:::{prf:proof}
(1) The centre $K$ acts on $V$, which is a vector space over $K$ of some dimension $n_K\geq1$; so
$\operatorname{tr}_{\mathbb{Q}}(w_V)=n_K\operatorname{Tr}_{K/\mathbb{Q}}(w)$ for $w\in K$, and
$\operatorname{tr}_{\mathbb{Q}}(w_V)=(n_K/d)\operatorname{Tr}_{K/\mathbb{Q}}(\operatorname{Trd}(w))$ for $w\in B$
({prf:ref}`prop-reduced-norm-isogeny`(2)). Since $\operatorname{Trd}$ is $K$-linear ({prf:ref}`prop-reduced-norm-properties`),

$$
P_x(y)=n_K\operatorname{Tr}_{K/\mathbb{Q}}(xy^2),\qquad Q_x(y)=\frac{n_K}d\operatorname{Tr}_{K/\mathbb{Q}}\bigl(x\operatorname{Trd}(y^2)\bigr),
$$

and positive factors do not change the signature. An orthogonal basis of a form over $\mathbb{Q}$ is an orthogonal basis of its extension to
$\mathbb{R}$, so the signature does not change under extension to $\mathbb{R}$ ({prf:ref}`thm-sylvester-law-of-inertia`). Let $v$ run
through the infinite places of $K$, with $K_v$ and $B_v=K_v\otimes_{\sigma_v}B$ as in {prf:ref}`def-ramified-real-place`. The homomorphism
$\mathbb{R}\otimes_{\mathbb{Q}}K\to\prod_vK_v$, $t\otimes y\mapsto(t\sigma_v(y))_v$, is surjective, since the image of $\mathcal{O}_K$ under
the canonical embedding spans $\prod_vK_v$ ({prf:ref}`thm-canonical-embedding-covolume`), and both sides have dimension $s$; so it is an
isomorphism, and $\mathbb{R}\otimes_{\mathbb{Q}}B=(\mathbb{R}\otimes_{\mathbb{Q}}K)\otimes_KB\cong\prod_vB_v$. The trace of $z\in K$ is the
sum of its images under all embeddings ({prf:ref}`thm-trace-norm-embeddings`(2)), and the reduced trace commutes with extension of scalars
({prf:ref}`prop-reduced-norm-functoriality`). So the extension of $(y,y')\mapsto\operatorname{Tr}_{K/\mathbb{Q}}(x\operatorname{Trd}(yy'))$
to $\prod_vB_v$ is the orthogonal sum over $v$ of the forms

$$
(y,y')\mapsto\sigma_v(x)\operatorname{Trd}(yy')\quad(v\text{ real}),\qquad
(y,y')\mapsto2\operatorname{Re}\bigl(\sigma_v(x)\operatorname{Trd}(yy')\bigr)\quad(v\text{ complex}),
$$

as both sides agree on the elements $1\otimes b$ with $b\in B$, which span. For real $v$ the form $y\mapsto\operatorname{Trd}(y^2)$ on $B_v$
has the signature $d$ or $-d$ according as $v$ is not ramified or ramified ({prf:ref}`prop-real-reduced-trace-signature`(2) and
{prf:ref}`lem-algebra-at-infinite-places`(1)). For complex $v$ the $\mathbb{R}$-linear bijection $y\mapsto iy$ of $B_v$ changes the sign of
$2\operatorname{Re}(\sigma_v(x)\operatorname{Trd}(y^2))$, so it maps a maximal positive definite subspace onto a negative definite one, and
conversely; the signature is $0$. Summing gives the formula for $Q_x$, and the case $B=K$, $d=1$, gives the one for $P_x$.

(2) By (1), $d\operatorname{sgn}P_x-\operatorname{sgn}Q_x=2d$ times the sum of the signs at the ramified real places, which is the number
$t$ of these places if and only if $x$ is positive at all of them; and $\Delta(1)=2dt$. The algebra $B$ is totally definite quaternion if
and only if $d=2$, $r_1=s$, and $t=r_1$ ({prf:ref}`def-ramified-real-place`(2)), that is, $d=2$, $\operatorname{sgn}P_1=r_1=s$, and
$\Delta(1)=4s$.

(3) The algorithm computes $\det(j\cdot1-G)$ for $j=0,1,\dots,k$ ({prf:ref}`prop-modular-polynomial-time`(6)) and the characteristic
polynomial $\chi_G$ from these $k+1$ values by solving the linear system with the Vandermonde matrix
({prf:ref}`prop-modular-polynomial-time`(7)). Let $k_0$ be the largest integer with $t^{k_0}\mid\chi_G$, and $f=\chi_G/t^{k_0}$. Over
$\mathbb{R}$ the sum of the dimensions of the eigenspaces of $G$ for positive eigenvalues is $p(F)$, for negative eigenvalues it is $q(F)$
({prf:ref}`thm-classification-of-quadratic-forms`(3)), and the eigenspace for $0$ is the kernel of $G$, of dimension $k-p(F)-q(F)$
({prf:ref}`thm-sylvester-law-of-inertia`). The multiplicity of a zero of $\chi_G$ is at least the dimension of its eigenspace
({prf:ref}`prop-generalised-eigenspaces`), and $\deg\chi_G=k$; so $\chi_G$ is a product of linear factors over $\mathbb{R}$, and the
multiplicities are these dimensions. By {prf:ref}`lem-real-rooted-sign-changes`, $p(F)=V(f)$ and $q(F)=V(f(-t))$, numbers of sign changes
that the algorithm counts. The values $\det(j-G)$ and the coefficients of $\chi_G$ have polynomial size, since they are computed in
polynomial time ({prf:ref}`lem-polynomial-time-closure`).
:::

:::{prf:lemma} Endomorphism orders of the components
:label: lem-endomorphism-orders

Let $Q$ be a finite group of order $m$, let $c$ be a central idempotent of $\mathbb{Q}Q$ such that $K=cZ(\mathbb{Q}Q)$ is a field of degree
$s$, and let $L\neq0$ be a $Q$-lattice of rank $n_L$ with a basis, whose matrices $\rho(q)$ satisfy $\rho(c)=1$. Let $B=\{X\in
M_{n_L}(\mathbb{Q}):X\rho(q)=\rho(q)X\text{ for all }q\in Q\}$ and $\Lambda=B\cap M_{n_L}(\mathbb{Z})$.

1. The map $z\mapsto\rho(z)$ is an isomorphism of fields from $K$ onto the centre of $B$. Through it, $B$ is a central simple algebra over
   $K$ of a degree $d$ with $d^2s=\dim_{\mathbb{Q}}B$ and $d\leq n_L$, and $\mathbb{Q}^{n_L}$ is a $B$-module. The ring $\Lambda$ is an
   order in $B$, and $m\rho(z)\in\Lambda$ for every $z\in\mathcal{O}_K$.
1. Let $X\in B$, let $R\geq1$ bound the absolute values of the entries of $X$, and let $D\geq1$ be an integer with $DX\in
   M_{n_L}(\mathbb{Z})$. For every embedding $\sigma$ of $K$ the complex zeros of $\sigma(\operatorname{Prd}_X)$ are eigenvalues of $X$. The
   coefficients of $\operatorname{Prd}_X$, among them $\operatorname{Nrd}(X)$ up to sign, and the elements $\operatorname{Trd}(X^i)$ for
   $1\leq i\leq d$, are elements of $K$ whose coefficients $a_g$ in $\mathbb{Q}Q$ satisfy $mD^da_g\in\mathbb{Z}$ and $|a_g|\leq(2n_LR)^d$.
1. There are algorithms that compute in polynomial time from $Q$, $c$, and the matrices $\rho(q)$ a basis of the group $\Lambda$, which is a
   basis of $B$ over $\mathbb{Q}$, the degree $d$, and the regular discriminant $\operatorname{disc}^{\mathrm{reg}}(\Lambda)$, which is a
   nonzero integer; and, from these data and $X\in B$, the elements $\operatorname{Trd}(X)$ and $\operatorname{Nrd}(X)$ of $K$, written in
   $\mathbb{Q}Q$.
:::

:::{prf:proof}
(1) The space $V=\mathbb{Q}^{n_L}=L_{\mathbb{Q}}$ is a module over $c\mathbb{Q}Q$, which is simple with the centre $K$
({prf:ref}`lem-centre-embeddings`(2)). By {prf:ref}`thm-maschke` and {prf:ref}`thm-group-algebra-structure` it is a direct sum of simple
modules, and a simple algebra has only one simple module up to isomorphism ({prf:ref}`prop-matrix-division-ring`), so $V\cong S^k$ for a
simple module $S$. By {prf:ref}`cor-reduced-norm-endomorphism-ring`, $B=\operatorname{End}_{c\mathbb{Q}Q}(V)$ is a simple algebra whose
centre is isomorphic to $K$. For $z\in K$ the matrix $\rho(z)$ commutes with every $\rho(q)$, since $z$ is central, and with every $X\in B$,
since $X$ commutes with the $\rho(q)$. So $z\mapsto\rho(z)$ is an injective homomorphism of fields from $K$ into the centre, and it is
surjective since the dimensions agree. Then $d^2s=\dim_{\mathbb{Q}}B$, and $d$ divides $\dim_KV\leq n_L$
({prf:ref}`prop-reduced-norm-isogeny`(1)). The ring $\Lambda=\operatorname{End}_{\mathbb{Z}Q}(L)$ is an order in $B$
({prf:ref}`ex-orders-from-lattices`). For $z\in\mathcal{O}_K$, $z$ is integral over $\mathbb{Z}$ in $\mathbb{Q}Q$ and $mz\in\mathbb{Z}Q$
({prf:ref}`lem-central-coefficients`(2) and (3)), so $\rho(mz)$ is an integral matrix in $B$.

(2) Let $\theta$ generate $K$ over $\mathbb{Q}$. The matrix $\rho(\theta)$ is annihilated by the minimal polynomial of $\theta$, which has
distinct zeros $\sigma(\theta)$, so $\mathbb{C}^{n_L}$ is the direct sum of the eigenspaces $V_\sigma$ of $\rho(\theta)$
({prf:ref}`thm-diagonalisable-endomorphisms`); on $V_\sigma$ every $\rho(z)$, $z\in K$, acts as $\sigma(z)$. Since $V$ is free over $K$,
every $V_\sigma$ is nonzero. The matrix $X$ commutes with $\rho(\theta)$ and maps $V_\sigma$ into itself, and $V_\sigma$ is a module over
the central simple algebra $\mathbb{C}\otimes_\sigma B$ of degree $d$ over $\mathbb{C}$, on which $1\otimes X$ acts as $X$. By
{prf:ref}`prop-reduced-norm-isogeny`(1) and {prf:ref}`prop-reduced-norm-functoriality`, the characteristic polynomial of $X$ on $V_\sigma$
is a power of $\sigma(\operatorname{Prd}_X)$, so the zeros of $\sigma(\operatorname{Prd}_X)$ are eigenvalues of $X$. An eigenvalue $\mu$ of
$X$ satisfies $|\mu|\leq n_LR$, as one sees at the largest coordinate of an eigenvector. The coefficient of $t^{d-k}$ in
$\operatorname{Prd}_X$ is, up to sign, the $k$-th elementary symmetric function of the zeros, and $\operatorname{Trd}(X^i)$ is the sum of
their $i$-th powers ({prf:ref}`thm-reduced-characteristic-polynomial`); so their images under $\sigma$ have absolute value at most
$2^d(n_LR)^d$ and $d(n_LR)^i$. Since $DX\in\Lambda$, the reduced characteristic polynomial of $DX$ has coefficients in $\mathcal{O}_K$
({prf:ref}`prop-order-elements-integral`(2)), so $D^k$ times the coefficient of $t^{d-k}$ of $\operatorname{Prd}_X$, and
$D^i\operatorname{Trd}(X^i)$, lie in $\mathcal{O}_K$. {prf:ref}`lem-central-coefficients` gives the claims on the coefficients in
$\mathbb{Q}Q$.

(3) The group $\Lambda$ is the set of integral solutions of the homogeneous linear equations $X\rho(q)-\rho(q)X=0$, and
{prf:ref}`prop-modular-polynomial-time`(8) computes a basis $\lambda_1,\dots,\lambda_t$ of it; it is a basis of $B$, since $kX\in\Lambda$
for every $X\in B$ and a suitable integer $k\geq1$. The degree $s$ is the rank of the elements $c\hat C_j$, and $d=(t/s)^{1/2}$. For $Y\in
B$ the coordinates of the products $Y\lambda_l$ in the basis are found by solving linear systems
({prf:ref}`prop-modular-polynomial-time`(7)), which gives the matrix of left multiplication, its trace
$\operatorname{tr}_{B/\mathbb{Q}}(Y)$, and the matrix $(\operatorname{tr}_{B/\mathbb{Q}}(\lambda_k\lambda_l))_{k,l}$, whose determinant is
$\operatorname{disc}^{\mathrm{reg}}(\Lambda)$. It is an integer by {prf:ref}`prop-order-elements-integral`(1), and it is not $0$, since the
regular trace form of the separable algebra $B$ is nondegenerate ({prf:ref}`lem-trace-forms-separable-algebra`).

Let $y_1,\dots,y_s$ be a basis of $K$ chosen among the $c\hat C_j$, and $n_K=\dim_KV$. For $w\in B$ and $z\in K$, by
{prf:ref}`prop-reduced-norm-isogeny`(2),

$$
\operatorname{tr}\bigl(\rho(z)w\bigr)=\frac{n_K}d\operatorname{Tr}_{K/\mathbb{Q}}\bigl(z\operatorname{Trd}(w)\bigr),\qquad
\operatorname{tr}\bigl(\rho(zt)\bigr)=n_K\operatorname{Tr}_{K/\mathbb{Q}}(zt)\quad(t\in K).
$$

So $t=\operatorname{Trd}(w)$ is the solution of the linear system $\operatorname{tr}(\rho(y_ky))=d\operatorname{tr}(\rho(y_k)w)$,
$k=1,\dots,s$, in the unknown $y=\sum_l\alpha_ly_l$, which has only this solution because the trace form of $K$ is nondegenerate
({prf:ref}`thm-trace-form-separable`). The algorithm computes $\operatorname{Trd}(X^i)$ for $i=1,\dots,d$ in this way, and then the
coefficients $s_k$ of $\operatorname{Prd}_X=\sum_k(-1)^ks_kt^{d-k}$ by $s_0=1$ and

$$
ks_k=\sum_{i=1}^k(-1)^{i-1}s_{k-i}\operatorname{Trd}(X^i),
$$

which holds since it holds for the image of $X$ in a splitting ({prf:ref}`lem-newton-identities` and
{prf:ref}`thm-reduced-characteristic-polynomial`); $\operatorname{Nrd}(X)=s_d$. Products in $K$ are products in $\mathbb{Q}Q$. By (2), with
$R$ and $D$ read off from $X$, every element of $K$ that occurs, among them the products $s_{k-i}\operatorname{Trd}(X^i)$, has coefficients
with denominators dividing $mD^d$ and absolute values at most $d(2n_LR)^{2d}$; so all numbers have polynomial size, and the number of
operations is polynomial ({prf:ref}`lem-polynomial-time-closure`).
:::

:::{prf:lemma} Balancing by small units
:label: lem-balancing-units

Let $e\geq1$, $E=\mathbb{Q}(\zeta_e)$, let $K$ be a number field of degree $s$, let $\psi\colon K\to E$ be an injective homomorphism of
fields, $K'=\psi(K)$, and $d_0=[E:K']$. Let $U_e$ be the set of units of {prf:ref}`cor-small-units-subfields` for $n=e$, and for $u\in U_e$
let $\varepsilon_u=\psi^{-1}(\operatorname{N}_{E/K'}(u))$.

1. The set $U_e$ has at most $e-1$ elements. Every $\varepsilon_u$ is a unit of $\mathcal{O}_K$ with
   $\bigl|\log|\sigma(\varepsilon_u)|\bigr|\leq d_0e\log e\leq e^2\log e$ for every embedding $\sigma$ of $K$, and the vectors
   $\ell(\varepsilon_u)$ span the hyperplane $H$ of the logarithmic embedding $\ell$ of $K$.
1. For every $x\in K^\times$ and every integer $w\geq1$ there are integers $b_u$, $u\in U_e$, such that $y=x\prod_u\varepsilon_u^{wb_u}$
   satisfies, for every embedding $\sigma$ of $K$,

   $$
     \Bigl|\log|\sigma(y)|-\frac1s\log\bigl|\operatorname{N}_{K/\mathbb{Q}}(x)\bigr|\Bigr|\leq we^2\log e .
   $$
:::

:::{prf:proof}
(1) The map $\psi$ is an isomorphism of $K$ onto $K'$; it maps $\mathcal{O}_K$ onto $\mathcal{O}_{K'}$, the embeddings of $K$ are the maps
$\tau\circ\psi$ for the embeddings $\tau$ of $K'$, and so $\ell(x)$ and $\ell(\psi(x))$ agree after the corresponding identification of the
places. {prf:ref}`cor-small-units-subfields`(1) and (3) give the claims, with $d_0\leq\varphi\leq e$.

(2) Let $r=\dim H$, and choose $u_1,\dots,u_r\in U_e$ such that the $\ell(\varepsilon_{u_k})$ are a basis of $H$; if $r=0$ the list is
empty. Let $\nu=\frac1s\log|\operatorname{N}_{K/\mathbb{Q}}(x)|$, and let $h\in\mathbb{R}^S$ have the components $h_v=n_v\log|x|_v-n_v\nu$.
By {prf:ref}`prop-infinite-places-norm`(1) and $\sum_vn_v=s$ we have $\sum_vh_v=0$, so $h=\sum_kt_k\ell(\varepsilon_{u_k})$ with real $t_k$.
Let $b_{u_k}$ be an integer with $|t_k+wb_{u_k}|\leq w/2$, and $b_u=0$ for the other $u$. Then

$$
n_v\log|y|_v-n_v\nu=h_v+\sum_kwb_{u_k}\ell(\varepsilon_{u_k})_v=\sum_k(t_k+wb_{u_k})\ell(\varepsilon_{u_k})_v ,
$$

whose absolute value is at most $r\cdot\frac w2\cdot n_vd_0e\log e$ by (1). Since $r\leq s-1$ and $d_0=\varphi/s$, we have $rd_0<\varphi\leq
e$, so $|\log|y|_v-\nu|\leq we^2\log e$. Every embedding $\sigma$ satisfies $|\sigma(y)|=|y|_v$ for its place $v$.
:::

(sec-certificates-for-isomorphisms)=
## Certificates for isomorphisms

The following lemma glues maps that are given locally on the components of the lattices.

:::{prf:lemma} Gluing local data on the components
:label: lem-component-gluing

Let $Q$ be a finite group of order $m$, let $M$ and $N$ be $Q$-lattices, and let $c_1,\dots,c_h$ be central idempotents of $\mathbb{Q}Q$
with $c_ic_j=0$ for $i\neq j$, $c_1+\dots+c_h=1$, and $mc_i\in\mathbb{Z}Q$. Let $L_i=\{x\in M:c_ix=x\}$ and $P_i=\{y\in N:c_iy=y\}$, and let
$c_iM_{\mathbb{Q}}$ and $c_iN_{\mathbb{Q}}$ be the images of the actions of $c_i$ on $M_{\mathbb{Q}}$ and $N_{\mathbb{Q}}$.

1. The group $L_i$ is a saturated sublattice of $M$ with $\mathbb{Q}L_i=c_iM_{\mathbb{Q}}$, and $L_1\oplus\dots\oplus L_h\subseteq
   M\subseteq\frac1m(L_1\oplus\dots\oplus L_h)$; so $\mathbb{Z}_{(p)}M=\bigoplus_i\mathbb{Z}_{(p)}L_i$ for every prime $p$ with $p\nmid m$.
   The same holds for $N$ and the $P_i$. A $Q$-equivariant linear map $F\colon M_{\mathbb{Q}}\to N_{\mathbb{Q}}$ maps $c_iM_{\mathbb{Q}}$
   into $c_iN_{\mathbb{Q}}$; if $F(M)\subseteq N$, then $F(L_i)\subseteq P_i$, and if $F$ is injective and $F(M)=N$, then $F(L_i)=P_i$.
1. Suppose that $M$ and $N$ have the same rank. Let $u\geq1$, let $T\colon M\to N$ be a homomorphism of groups, and let $S$ be a finite set
   of prime numbers that contains the prime divisors of $mu$. For $p\in S$ let $f_p\colon M\to N$ be a $Q$-map with $f_p\equiv
   T\pmod{p^{v_p(u)}}$ such that the matrix of $f_p$ in bases of $M$ and $N$ has a determinant prime to $p$, and let
   $k_p=v_p(m)+\max(v_p(u),1)$. Let $F\colon M_{\mathbb{Q}}\to N_{\mathbb{Q}}$ be a $Q$-equivariant linear map with

   - (A) $F(\mathbb{Z}_{(p)}L_i)=\mathbb{Z}_{(p)}P_i$ for every prime $p\notin S$ and every $i$, and
   - (B) $(F-f_p)(L_i)\subseteq p^{k_p}\mathbb{Z}_{(p)}P_i$ for every $p\in S$ and every $i$.

   Then $F(M)=N$, and the restriction of $F$ to $M$ is an isomorphism of $Q$-lattices $f\colon M\to N$ with $f\equiv T\pmod u$.
:::

:::{prf:proof}
(1) Since $c_i$ is central, $L_i$ is a $Q$-stable subgroup. If $kx\in L_i$ with $x\in M$ and an integer $k\neq0$, then $kc_ix=kx$, so $x\in
L_i$; so $L_i$ is saturated. Clearly $L_i\subseteq c_iM_{\mathbb{Q}}$, and for $y\in c_iM_{\mathbb{Q}}$ there is $k\geq1$ with $ky\in M$,
and then $ky\in L_i$. For $x\in M$ the element $mc_ix$ lies in $M$, since $mc_i\in\mathbb{Z}Q$, and it is fixed by $c_i$; so
$mx=\sum_imc_ix\in L_1+\dots+L_h$. The sum is direct, since $c_ic_j=0$ for $i\neq j$. If $p\nmid m$, then $\frac1m\in\mathbb{Z}_{(p)}$,
which gives the equality. An equivariant linear map commutes with the action of every element of $\mathbb{Q}Q$, so $F(c_iy)=c_iF(y)$. If
$F(M)\subseteq N$, then $F(L_i)\subseteq N\cap c_iN_{\mathbb{Q}}=P_i$. If moreover $F$ is injective and $F(M)=N$, and $y\in P_i$, then
$y=F(x)$ with $x\in M$, and $F(c_ix)=c_iy=y=F(x)$ gives $c_ix=x$, so $x\in L_i$.

(2) Let $p$ be a prime. If $p\notin S$, then $p\nmid m$, and (A) and (1) give $F(\mathbb{Z}_{(p)}M)=\mathbb{Z}_{(p)}N$. Let $p\in S$ and
$x\in M$. By (1) and (B), $(F-f_p)(mx)=\sum_i(F-f_p)(mc_ix)\in p^{k_p}\mathbb{Z}_{(p)}N$, and $m=p^{v_p(m)}m'$ with $p\nmid m'$; so
$(F-f_p)(x)\in p^{w}\mathbb{Z}_{(p)}N$ with $w=\max(v_p(u),1)$. In bases of $M$ and $N$ the matrix of $F$ is therefore $A+p^wX$, where $A$
is the matrix of $f_p$ and $X$ has entries in $\mathbb{Z}_{(p)}$. Since $\det A$ is prime to $p$, the matrix
$A^{-1}=\operatorname{adj}(A)/\det A$ has entries in $\mathbb{Z}_{(p)}$, and $A+p^wX=A(1+p^wA^{-1}X)$; the determinant of $1+p^wA^{-1}X$ is
congruent to $1$ modulo $p\mathbb{Z}_{(p)}$ by the expansion of the determinant. So $A+p^wX$ and its inverse have entries in
$\mathbb{Z}_{(p)}$, and again $F(\mathbb{Z}_{(p)}M)=\mathbb{Z}_{(p)}N$. In particular $F(M_{\mathbb{Q}})=N_{\mathbb{Q}}$, and $F$ is
bijective, since $M$ and $N$ have the same rank.

A rational number that lies in $\mathbb{Z}_{(p)}$ for every prime $p$ is an integer, since a prime factor of its denominator in lowest terms
would be excluded. Applied to coordinates, $\bigcap_p\mathbb{Z}_{(p)}N=N$ and $\bigcap_p\mathbb{Z}_{(p)}M=M$. So $F(M)\subseteq N$ and
$F^{-1}(N)\subseteq M$, that is, $F(M)=N$, and $f=F|_M$ is a bijective $Q$-map. Finally let $x\in M$. For $p\in S$ we have
$f(x)-T(x)=(F-f_p)(x)+(f_p-T)(x)\in p^{v_p(u)}\mathbb{Z}_{(p)}N$ by the first part of the argument and the hypothesis on $f_p$. The
coordinates of $f(x)-T(x)\in N$ are integers that are divisible by $p^{v_p(u)}$ for every $p\mid u$, hence by $u$; so $f\equiv T\pmod u$.
:::

:::{prf:lemma} Two ways to certify a component
:label: lem-component-routes

Let $Q$, $m$, $M$, $N$, the $c_i$, the $L_i$, and the $P_i$ be as in {prf:ref}`lem-component-gluing`, and suppose that $K=c_iZ(\mathbb{Q}Q)$
is a field and $L=L_i\neq0$ for some $i$. Let $P=P_i$, let $\rho(z)$ be the action of $z\in\mathbb{Q}Q$ on $L_{\mathbb{Q}}$, let
$B=\operatorname{End}_{\mathbb{Q}Q}(L_{\mathbb{Q}})$ and $\Lambda=\operatorname{End}_{\mathbb{Z}Q}(L)$, and let $d$ be the degree of $B$
over $K$, as in {prf:ref}`lem-endomorphism-orders`. For a prime $p$, an endomorphism of $L_{\mathbb{Q}}$ or a homomorphism
$L_{\mathbb{Q}}\to P_{\mathbb{Q}}$ is *$p$-integral* if it maps $\mathbb{Z}_{(p)}L$ into $\mathbb{Z}_{(p)}L$, respectively into
$\mathbb{Z}_{(p)}P$; in bases this means that its matrix is $p$-integral. Let $F^0\colon L_{\mathbb{Q}}\to P_{\mathbb{Q}}$ be a bijective
$Q$-equivariant linear map with $F^0(L)\subseteq P$, let $D=[P:F^0(L)]$, and let $S$ be a finite set of prime numbers that contains the
prime divisors of $mD$. For $p\in S$ let $f_p\colon L\to P$ be a $Q$-map, let $k_p\geq1$ be an integer, and let $g_p=(F^0)^{-1}f_p\in B$.
Call a $Q$-equivariant linear map $G\colon L_{\mathbb{Q}}\to P_{\mathbb{Q}}$ *admissible* if $G(\mathbb{Z}_{(p)}L)=\mathbb{Z}_{(p)}P$ for
every prime $p\notin S$ and $(G-f_p)(L)\subseteq p^{k_p}\mathbb{Z}_{(p)}P$ for every $p\in S$.

1. Suppose that $B$ is not a totally definite quaternion algebra over $K$, and let $n\in K^\times$ satisfy:

   - (a) $\sigma(n)>0$ for every real embedding $\sigma$ of $K$ whose place is ramified in $B$;
   - (b) for every prime $p\notin S$, $p\nmid\operatorname{disc}^{\mathrm{reg}}(\Lambda)$ and $n,n^{-1}\in\mathbb{Z}_{(p)}\mathcal{O}_K$;
   - (c) for every $p\in S$, $\operatorname{Nrd}(g_p)\in n\bigl(1+p^{M_p}\mathbb{Z}_{(p)}\mathcal{O}_K\bigr)$, where
     $M_p=k_p+v_p(m)+2v_p(d)+1$.

   Then there is $g\in B$ with $\operatorname{Nrd}(g)=n$ such that $F^0g$ is admissible.
1. Let $g_0\in B^\times$ be such that $g_0$ and $g_0^{-1}$ are $p$-integral for every prime $p\notin S$. For $p\in S$ let $\delta_p\geq0$ be
   an integer such that $p^{\delta_p}g_0$ is $p$-integral, and let $j_p=k_p+v_p(m)+\delta_p$. Let $\eta\in\mathcal{O}_K^\times$, and for
   $p\in S$ let $z_p\in K$ satisfy $z_p-\eta\in p^{j_p}\mathbb{Z}_{(p)}\mathcal{O}_K$ and $(F^0\rho(z_p)g_0-f_p)(L)\subseteq
   p^{k_p}\mathbb{Z}_{(p)}P$. Then $F^0\rho(\eta)g_0$ is admissible.
:::

:::{prf:proof}
We use three facts. First, for $w\in\mathbb{Z}_{(p)}\mathcal{O}_K$ the map $m\rho(w)$ is $p$-integral: if $w=w'/k$ with $w'\in\mathcal{O}_K$
and $p\nmid k$, then $mw'\in\mathbb{Z}Q$ by {prf:ref}`lem-central-coefficients`(2) and (3). Second, $DP\subseteq F^0(L)\subseteq P$, so
$D(F^0)^{-1}$ maps $P$ into $L$, and $F^0(\mathbb{Z}_{(p)}L)=\mathbb{Z}_{(p)}P$ if $p\nmid D$. Third, an element $y\in B$ is $p$-integral if
and only if $y\in\mathbb{Z}_{(p)}\Lambda$, since then $ky$ has integral matrix for some $k\geq1$ with $p\nmid k$.

(1) We use {prf:ref}`cor-prescribed-norm-and-residues` with the notation $B_p$, $\Lambda_p$, $A_p=(\mathcal{O}_K)_p$ of
{prf:ref}`def-ramified-real-place`, with $T=S$, and with $L_p=\mathbb{Z}_p\otimes L$ and $P_p=\mathbb{Z}_p\otimes P$. For $p\in S$ let
$y_p=g_p$ and $X_p=\{y\in B_p:F^0y(L_p)\subseteq p^{k_p}P_p\}$. This is a $\mathbb{Z}_p$-submodule of $B_p$ with $p^{k_p}\Lambda_p\subseteq
X_p$. The group $\Lambda$ is saturated in $\operatorname{End}_{\mathbb{Z}}(L)$, so $\operatorname{End}_{\mathbb{Z}}(L)=\Lambda\oplus Y$ for
a subgroup $Y$ with $\mathbb{Q}Y\cap B=0$, and hence $B_p\cap\operatorname{End}_{\mathbb{Z}_p}(L_p)=\Lambda_p$; for $y\in X_p$ the map
$Dy=D(F^0)^{-1}F^0y$ maps $L_p$ into $L_p$, so $X_p\subseteq D^{-1}\Lambda_p$. Hence $X_p$ is a $\mathbb{Z}_p$-lattice in $B_p$. The
hypotheses of {prf:ref}`cor-prescribed-norm-and-residues`(2) hold: $M_p\geq2v_p(d)+1$; $\operatorname{Nrd}(y_p)\in n(1+p^{M_p}A_p)$ by (c);
and for $z\in A_p$ the map $mz$ maps $L_p$ into $L_p$ by the first fact, so $p^{M_p-v_p(d)}F^0y_pz(L_p)=p^{M_p-v_p(d)}f_pz(L_p)\subseteq
p^{M_p-v_p(d)-v_p(m)}P_p\subseteq p^{k_p}P_p$, that is, $p^{M_p-v_p(d)}y_pA_p\subseteq X_p$. Condition (a) of the corollary is (a). For
$p\notin S$ the order $\Lambda_p$ is maximal by {prf:ref}`prop-maximal-order-local`(2), and $n$ is a unit of $A_p$, so
{prf:ref}`cor-prescribed-norm-and-residues`(3) gives condition (b) of the corollary. Let $g\in B$ be the element that it provides. For
$p\notin S$, $g$ and $g^{-1}$ lie in $\Lambda_p\cap B$, which is $\mathbb{Z}_{(p)}\Lambda$ by {prf:ref}`lem-lattices-local-global`(1); so
$g(\mathbb{Z}_{(p)}L)=\mathbb{Z}_{(p)}L$, and $F^0g(\mathbb{Z}_{(p)}L)=\mathbb{Z}_{(p)}P$ by the second fact. For $p\in S$,
$(F^0g-f_p)(L)=F^0(g-g_p)(L)\subseteq p^{k_p}P_p\cap P_{\mathbb{Q}}=p^{k_p}\mathbb{Z}_{(p)}P$, again by
{prf:ref}`lem-lattices-local-global`(1).

(2) Let $G=F^0\rho(\eta)g_0$; it is equivariant, since $\eta$ is central and $g_0\in B$. For $p\notin S$ the maps $\rho(\eta)$ and
$\rho(\eta^{-1})$ are $p$-integral by the first fact, since $p\nmid m$, and so are $g_0^{\pm1}$; with the second fact,
$G(\mathbb{Z}_{(p)}L)=\mathbb{Z}_{(p)}P$. For $p\in S$ write $\eta-z_p=p^{j_p}w$ with $w\in\mathbb{Z}_{(p)}\mathcal{O}_K$. Then

$$
G-f_p=\bigl(F^0\rho(z_p)g_0-f_p\bigr)+p^{j_p}F^0\rho(w)g_0 ,
$$

and $p^{j_p}F^0\rho(w)g_0$ maps $L$ into $p^{j_p-v_p(m)-\delta_p}\mathbb{Z}_{(p)}P=p^{k_p}\mathbb{Z}_{(p)}P$ by the first fact.
:::

:::{prf:theorem} Isomorphisms of lattices with a prescribed residue
:label: thm-lattice-isomorphism-np

An instance of the *congruence-restricted isomorphism problem* is a tuple $(Q,n,\rho_M,\rho_N,u,T)$ of the multiplication table of a finite
group $Q$, an integer $n\geq0$, two families $\rho_M=(\rho_M(q))_{q\in Q}$ and $\rho_N=(\rho_N(q))_{q\in Q}$ of matrices in
$\operatorname{GL}_n(\mathbb{Z})$ with $\rho_M(qq')=\rho_M(q)\rho_M(q')$ and $\rho_N(qq')=\rho_N(q)\rho_N(q')$, an integer $u\geq1$, and a
matrix $T\in M_n(\mathbb{Z})$. Let $M$ and $N$ be the $Q$-lattices $\mathbb{Z}^n$ with these matrices. The instance is *positive* if there
is an isomorphism of $Q$-lattices $f\colon M\to N$ whose matrix $A_f$ satisfies $A_f\equiv T\pmod u$ entry by entry. This decision problem
belongs to $\mathsf{NP}$.
:::

:::{prf:proof}
Let $b$ be the size of the instance; a number or a datum is *small* if its size is bounded by a fixed polynomial in $b$. If $n=0$, the
instance is positive and the verifier accepts the empty certificate; let $n\geq1$. From the multiplication table the verifier computes in
polynomial time the conjugacy classes $C_1,\dots,C_k$, the class sums $\hat C_l$, the numbers $\gamma_{abl}$ of
{prf:ref}`lem-centre-embeddings`(1), the exponent $e$, $\varphi$, and $\Phi_e$ ({prf:ref}`lem-cyclotomic-arithmetic`(1)).

*The certificate.* It consists of the following data.

- (C1) Elements $c_1,\dots,c_h$ of $\mathbb{Q}Q$ with $h\leq m$, and for each $i$ the coordinates of elements $\psi_i(\hat C_l)\in E$,
  $l=1,\dots,k$.
- (C2) For each $i$ with $L_i\neq0$ a matrix $F^0_i$ with integral entries, where $L_i$ and $P_i$ are as in {prf:ref}`lem-component-gluing`.
- (C3) Prime numbers $p_1,\dots,p_t$ with Pratt certificates; $S=\{p_1,\dots,p_t\}$.
- (C4) For each $p\in S$ a matrix $A_p\in M_n(\mathbb{Z})$.
- (C5) For each $i$ with $L_i\neq0$: pairs $(\varepsilon_{ij},\varepsilon'_{ij})$, $j=1,\dots,r_i$, of elements of $\mathbb{Q}Q$, integers
  $a_{ij}\geq0$, and a label N or C; with the label N an element $n_{0,i}$ of $\mathbb{Q}Q$, and with the label C a matrix $g_{0,i}$ with
  rational entries.

*The verifier.* It accepts if and only if the following checks succeed.

- (V1) The $c_i$ are central, $c_i^2=c_i\neq0$, $c_ic_j=0$ for $i\neq j$, $\sum_ic_i=1$, and $mc_i\in\mathbb{Z}Q$. Let $\psi_i$ be the
  $\mathbb{Q}$-linear map $Z(\mathbb{Q}Q)\to E$ with the given values on the class sums. Then $\psi_i(1)=1$, $\psi_i(c_i)=1$, $\psi_i(\hat
  C_a)\psi_i(\hat C_b)=\sum_l\gamma_{abl}\psi_i(\hat C_l)$ for all $a,b$, and the rank of the vectors $\psi_i(\hat C_l)$ equals the rank of
  the elements $c_i\hat C_l$. The verifier computes bases of $L_i$ and $P_i$ as the integral kernels of $\rho_M(mc_i)-m$ and
  $\rho_N(mc_i)-m$ ({prf:ref}`prop-modular-polynomial-time`(8)), the matrices $\rho_{L_i}(q)$ and $\rho_{P_i}(q)$ of the actions, and checks
  $\operatorname{rank}L_i=\operatorname{rank}P_i$.
- (V2) For $L_i\neq0$, $F^0_i\rho_{L_i}(q)=\rho_{P_i}(q)F^0_i$ for all $q$ and $D_i=|\det F^0_i|\neq0$. The verifier computes the data of
  {prf:ref}`lem-endomorphism-orders`(3) for $L_i$: a basis of $\Lambda_i=\operatorname{End}_{\mathbb{Z}Q}(L_i)$, $d_i$,
  $s_i=[K_i:\mathbb{Q}]$, and, for the label N, $\operatorname{disc}^{\mathrm{reg}}(\Lambda_i)$.
- (V3) The Pratt certificates certify $p_1,\dots,p_t$ ({prf:ref}`prop-primality-certificates`(3)). With the label N, $n_{0,i}\in
  c_iZ(\mathbb{Q}Q)$ and $\psi_i(n_{0,i})\neq0$; with the label C, $g_{0,i}$ commutes with every $\rho_{L_i}(q)$ and $\det g_{0,i}\neq0$.
  Let $N_S$ be the product of $m$, $u$, the $D_i$, the $|\operatorname{disc}^{\mathrm{reg}}(\Lambda_i)|$ for the label N, the denominators
  of the coordinates of $\psi_i(n_{0,i})$ and $\psi_i(n_{0,i})^{-1}$, and the denominators of the entries of $g_{0,i}$ and $g_{0,i}^{-1}$.
  Dividing $N_S$ by the elements of $S$ as long as possible gives $1$.
- (V4) For $p\in S$: $A_p\rho_M(q)=\rho_N(q)A_p$ for all $q$, $p\nmid\det A_p$, and $A_p\equiv T\pmod{p^{v_p(u)}}$. Let
  $k_p=v_p(m)+\max(v_p(u),1)$, let $f_p$ be the map with the matrix $A_p$, let $(f_p)_i\colon L_i\to P_i$ be its restriction, and
  $g_{p,i}=(F^0_i)^{-1}(f_p)_i$.
- (V5) $\varepsilon_{ij},\varepsilon'_{ij}\in c_iZ(\mathbb{Q}Q)$, $\varepsilon_{ij}\varepsilon'_{ij}=c_i$, and the coordinates of
  $\psi_i(\varepsilon_{ij})$ and $\psi_i(\varepsilon'_{ij})$ are integers.
- (V6) With the label N: the test of {prf:ref}`lem-signature-tests`(2) for $B_i=\operatorname{End}_{\mathbb{Q}Q}(L_{i,\mathbb{Q}})$ and
  $V=L_{i,\mathbb{Q}}$ shows that $B_i$ is not a totally definite quaternion algebra; $\Delta(n_{0,i})=\Delta(1)$; and for every $p\in S$,
  with $M_{p,i}=k_p+v_p(m)+2v_p(d_i)+1$ and $\nu_{p,i}=\operatorname{Nrd}(g_{p,i})$, the coordinates of
  $\psi_i(\nu_{p,i})\psi_i(n_{0,i})^{-1}$ lie in $\mathbb{Z}_{(p)}$, and its residue modulo $p^{M_{p,i}}$ times
  $\prod_j\psi_i(\varepsilon'_{ij})^{2a_{ij}}$ is congruent to $1$ modulo $p^{M_{p,i}}\mathcal{O}_E$.
- (V7) With the label C, for every $p\in S$: let $\delta_{p,i}\geq0$ be least with $p^{\delta_{p,i}}g_{0,i}$ $p$-integral,
  $j_{p,i}=k_p+v_p(m)+\delta_{p,i}$, and let $r\in\mathcal{O}_E$ be the residue of $\prod_j\psi_i(\varepsilon_{ij})^{a_{ij}}$ modulo
  $p^{j_{p,i}}$. Let $C_i$ be an integral matrix whose kernel in $\mathbb{Q}^\varphi$ is spanned by the vectors $\psi_i(\hat C_l)$. The
  integral system $p^{j_{p,i}}C_iW=-C_ir$ has a solution $W$, the element $z_{p,i}\in K_i=c_iZ(\mathbb{Q}Q)$ with
  $\psi_i(z_{p,i})=r+p^{j_{p,i}}W$ is computed, and the matrix of $F^0_i\rho_{L_i}(z_{p,i})g_{0,i}-(f_p)_i$ has entries in
  $p^{k_p}\mathbb{Z}_{(p)}$.

The checks use the algorithms of {prf:ref}`prop-modular-polynomial-time`, {prf:ref}`prop-primality-certificates`(3), and
{prf:ref}`lem-cyclotomic-arithmetic`(4), {prf:ref}`lem-signature-tests`(3), and {prf:ref}`lem-endomorphism-orders`(3), a number of times
that is polynomial in the length of the instance and the certificate; the powers in (V6) and (V7) are computed modulo a power of $p$ by
repeated squaring, and the divisions in (V3) are at most $\log_2N_S$ for each prime. The matrix $C_i$ is computed from an integral basis of
the orthogonal complement of the span of the $\psi_i(\hat C_l)$ ({prf:ref}`prop-modular-polynomial-time`(8)). So the verifier runs in
polynomial time ({prf:ref}`lem-polynomial-time-closure`).

*Soundness.* Suppose that the verifier accepts. The map $\psi_i$ is multiplicative on a basis, so it is a homomorphism of rings, and
$\psi_i(c_iz)=\psi_i(z)$; so the rank condition says that $\psi_i$ is injective on $K_i=c_iZ(\mathbb{Q}Q)$, which is spanned by the $c_i\hat
C_l$. By {prf:ref}`lem-centre-embeddings`(2), $K_i$ is a field and $c_i\mathbb{Q}Q$ is simple with the centre $K_i$, so
{prf:ref}`lem-endomorphism-orders` applies to $L_i$, and $\psi_i$ maps $K_i$ isomorphically onto a subfield of $E$. By
{prf:ref}`lem-cyclotomic-arithmetic`(3), an element $z\in K_i$ lies in $\mathcal{O}_{K_i}$, respectively in
$\mathbb{Z}_{(p)}\mathcal{O}_{K_i}$, if and only if the coordinates of $\psi_i(z)$ are integers, respectively lie in $\mathbb{Z}_{(p)}$. So
(V5) says that the $\varepsilon_{ij}$ are units of $\mathcal{O}_{K_i}$ with the inverses $\varepsilon'_{ij}$. By (V3), $S$ contains the
prime divisors of $mu$ and of every $D_i$, and $D_i=[P_i:F^0_i(L_i)]$. Fix $i$ with $L_i\neq0$; we show that there is an admissible map
$G_i$ in the sense of {prf:ref}`lem-component-routes`, for $F^0=F^0_i$, the restrictions $(f_p)_i$, and the $k_p$.

With the label N let $n=n_{0,i}\prod_j\varepsilon_{ij}^{2a_{ij}}$. For a real embedding $\sigma$ the sign of $\sigma(n)$ is that of
$\sigma(n_{0,i})$, so (a) of {prf:ref}`lem-component-routes`(1) holds by (V6) and {prf:ref}`lem-signature-tests`(2). For $p\notin S$, (V3)
gives $p\nmid\operatorname{disc}^{\mathrm{reg}}(\Lambda_i)$, and the coordinates of $\psi_i(n_{0,i}^{\pm1})$ lie in $\mathbb{Z}_{(p)}$, so
$n_{0,i}^{\pm1}\in\mathbb{Z}_{(p)}\mathcal{O}_{K_i}$; hence (b). For $p\in S$,
$\nu_{p,i}n^{-1}=\nu_{p,i}n_{0,i}^{-1}\prod_j\varepsilon'^{\,2a_{ij}}_{ij}$, and (V6) says that its image under $\psi_i$ lies in
$1+p^{M_{p,i}}\mathbb{Z}_{(p)}\mathcal{O}_E$; by {prf:ref}`lem-cyclotomic-arithmetic`(3) applied to $p^{-M_{p,i}}(\nu_{p,i}n^{-1}-1)$, this
is (c). With the label C let $\eta=\prod_j\varepsilon_{ij}^{a_{ij}}\in\mathcal{O}_{K_i}^\times$. By (V3), $g_{0,i}\in B_i^\times$, and
$g_{0,i}^{\pm1}$ are $p$-integral for $p\notin S$. In (V7) the system is solvable, $\psi_i(z_{p,i})=r+p^{j_{p,i}}W$ has integral coordinates
and lies in $\psi_i(K_i)$, and $\psi_i(z_{p,i})-\psi_i(\eta)\in p^{j_{p,i}}\mathcal{O}_E$, since $r\equiv\psi_i(\eta)$; so $z_{p,i}-\eta\in
p^{j_{p,i}}\mathcal{O}_{K_i}$. {prf:ref}`lem-component-routes`(1), respectively (2), gives $G_i$.

Let $F=\bigoplus_iG_i$ on $M_{\mathbb{Q}}=\bigoplus_iL_{i,\mathbb{Q}}$, with $G_i=0$ if $L_i=0$, in which case $P_i=0$ by (V1). Then $F$ is
equivariant, and (A) and (B) of {prf:ref}`lem-component-gluing`(2) are the admissibility of the $G_i$; with (V4), that lemma shows that the
instance is positive.

*Completeness.* Let $f$ be an isomorphism with $A_f\equiv T\pmod u$, with the restrictions $f_i\colon L_i\to P_i$, which are bijective by
{prf:ref}`lem-component-gluing`(1). We describe a certificate that the verifier accepts and show that its length is polynomially bounded in $b$.

(C1) By {prf:ref}`thm-maschke` and {prf:ref}`thm-group-algebra-structure`, $Z(\mathbb{Q}Q)$ is a product of fields; let $c_1,\dots,c_h$ be
the unit elements of the factors. They satisfy (V1) with the maps $\psi_i$ of {prf:ref}`lem-centre-embeddings`(3), $h\leq k\leq m$, and
their coefficients $a_g$ satisfy $|a_g|\leq1$ and $ma_g\in\mathbb{Z}$ ({prf:ref}`lem-central-coefficients`(2)); the coordinates of the
$\psi_i(\hat C_l)$ are small by {prf:ref}`lem-centre-embeddings`(3). The bases of $L_i$, $P_i$, and $\Lambda_i$, the matrices of the
actions, and the integers $\operatorname{disc}^{\mathrm{reg}}(\Lambda_i)$ are computed in polynomial time from the instance and (C1), so
their sizes are small ({prf:ref}`lem-polynomial-time-closure`(1)).

(C2) Put $n_{L_i}=\operatorname{rank}L_i$. The integral matrices $X$ with $X\rho_{L_i}(q)=\rho_{P_i}(q)X$ form a group with a basis $X_1,\dots,X_w$, $w\leq n_{L_i}^2$, computed in
polynomial time, so with small entries. The polynomial $\det(\sum_ly_lX_l)\in\mathbb{Z}[y_1,\dots,y_w]$ has degree at most $n_{L_i}$ in each
variable, and it is not zero, since $f_i$ is an integral combination of the $X_l$ with determinant $\pm1$. By
{prf:ref}`lem-polynomial-vanishing-grid` it does not vanish at some $y\in\{0,\dots,n_{L_i}\}^w$; let $F^0_i=\sum_ly_lX_l$. Its entries and
$D_i\leq n_{L_i}!\bigl(\max_{a,b}|(F^0_i)_{ab}|\bigr)^{n_{L_i}}$ are small. Let $g_i=(F^0_i)^{-1}f_i\in B_i^\times$. Then
$D_ig_i=\pm\operatorname{adj}(F^0_i)f_i\in\Lambda_i$ and $g_i^{-1}=f_i^{-1}F^0_i\in\Lambda_i$, so $g_i$ is a unit of
$\mathbb{Z}_{(p)}\Lambda_i$ for $p\nmid D_i$. The determinant of $g_i$ as a $\mathbb{Q}$-linear map is $\pm D_i^{-1}$, and it equals
$\operatorname{N}_{K_i/\mathbb{Q}}(\operatorname{Nrd}g_i)^{c}$ with the integer $c=n_{L_i}/(d_is_i)\geq1$
({prf:ref}`prop-reduced-norm-isogeny`(2)); so $D_i^{-1}\leq|\operatorname{N}_{K_i/\mathbb{Q}}(\operatorname{Nrd}g_i)|\leq1$.

(C5, units and balancing) Let the pairs be $(\varepsilon_{iu},\varepsilon_{iu}^{-1})$, $u\in U_e$, with $\varepsilon_{iu}$ as in
{prf:ref}`lem-balancing-units` for $\psi=\psi_i|_{K_i}$. By {prf:ref}`lem-balancing-units`(1) and {prf:ref}`lem-central-coefficients`, their
coefficients $a_g$ satisfy $|a_g|\leq e^{e^2}$ and $ma_g\in\mathbb{Z}$, and (V5) holds. {prf:ref}`lem-balancing-units`(2) with
$x=\operatorname{Nrd}(g_i)$ and $w=2$ gives integers $b_{iu}$ such that $y_i=\operatorname{Nrd}(g_i)\prod_u\varepsilon_{iu}^{2b_{iu}}$
satisfies $-(\log D_i)/s_i-2e^2\log e\leq\log|\sigma(y_i)|\leq2e^2\log e$ for every embedding $\sigma$. Since
$D_i^{d_i}\operatorname{Nrd}(g_i)=\operatorname{Nrd}(D_ig_i)\in\mathcal{O}_{K_i}$ ({prf:ref}`prop-order-elements-integral`(2)), also
$D_i^{d_i}y_i\in\mathcal{O}_{K_i}$. The label is N if $B_i$ is not a totally definite quaternion algebra, and then $n_{0,i}=y_i$; by
{prf:ref}`lem-central-coefficients` its coefficients satisfy $|a_g|\leq e^{2e^2}$ and $mD_i^{d_i}a_g\in\mathbb{Z}$, so they are small. The
values $\sigma(\operatorname{Nrd}g_i)$ are positive at the ramified real places ({prf:ref}`lem-algebra-at-infinite-places`(2)), and so
$\Delta(n_{0,i})=\Delta(1)$.

Otherwise $B_i$ is a totally definite quaternion algebra, $d_i=2$, the label is C, and $g_{0,i}=g_i\rho(\prod_u\varepsilon_{iu}^{b_{iu}})$;
then $\operatorname{Nrd}(g_{0,i})=y_i$. The element $mD_ig_{0,i}$ lies in $\Lambda_i$, since $m\rho(\varepsilon)\in\Lambda_i$ for units
$\varepsilon$ ({prf:ref}`lem-endomorphism-orders`(1)), and $mg_{0,i}^{-1}\in\Lambda_i$. For $d=2$ the Newton identities give
$\operatorname{Nrd}(y)=\frac12(\operatorname{Trd}(y)^2-\operatorname{Trd}(y^2))$, so
$q(y)=\operatorname{Tr}_{K_i/\mathbb{Q}}(\operatorname{Nrd}y)$ is a quadratic form on $B_i$ with the bilinear form
$\beta(y,y')=\frac12\operatorname{Tr}_{K_i/\mathbb{Q}}(\operatorname{Trd}(y)\operatorname{Trd}(y')-\operatorname{Trd}(yy'))$. The algebra
$B_i$ embeds into $\mathbb{R}\otimes_\sigma B_i\cong\mathbb{H}$ for a real embedding $\sigma$, so it is a division algebra, and $q(y)>0$ for
$y\neq0$ by {prf:ref}`lem-algebra-at-infinite-places`(2). Let $G$ be the matrix of $\beta$ in the basis $\lambda_1,\dots,\lambda_t$ of
$\Lambda_i$. Its entries lie in $\frac12\mathbb{Z}$ ({prf:ref}`prop-order-elements-integral`(2) and {prf:ref}`prop-trace-norm-integral`). It
is positive semidefinite over $\mathbb{R}$ by continuity, and invertible, since a rational vector in its kernel would be a nonzero $y$ with
$q(y)=0$; so it is positive definite and $\det G\geq2^{-t}$. {prf:ref}`lem-endomorphism-orders`(2) bounds $\operatorname{tr}G$ by a small
number $\Theta$. The coordinates $x\in\mathbb{Z}^t$ of $mD_ig_{0,i}$ satisfy, by {prf:ref}`lem-smallest-eigenvalue-bound`,

$$
2^{-t}\Theta^{-(t-1)}\sum_kx_k^2\leq q(mD_ig_{0,i})=(mD_i)^2\sum_\sigma\sigma(y_i)\leq(mD_i)^2s_ie^{2e^2},
$$

so the entries of $g_{0,i}$ are small.

(C3) Let $S$ be the set of prime divisors of $m\,u\prod_iD_i\prod_{\mathsf N}|\operatorname{disc}^{\mathrm{reg}}(\Lambda_i)|$, an integer of
small length; so $S$ and the Pratt certificates ({prf:ref}`prop-primality-certificates`(2)) are small. For $p\notin S$,
$\operatorname{Nrd}(g_i)$ is a unit of $\mathbb{Z}_{(p)}\mathcal{O}_{K_i}$ ({prf:ref}`prop-order-elements-integral`(3) for the
$\mathbb{Z}_{(p)}$-order $\mathbb{Z}_{(p)}\Lambda_i$, with {prf:ref}`lem-cyclotomic-arithmetic`(3)), and so is $n_{0,i}$ with the label N;
with the label C the entries of $g_{0,i}$ and $g_{0,i}^{-1}$ have denominators that divide $mD_i$. So the denominators in (V3) are products
of primes of $S$, and (V3) holds.

(C4) For $p\in S$ let $J_p=k_p+2v_p(m)+\sum_iv_p(D_i)+2n+1$. Let $Y_1,\dots,Y_w$ be the basis of the group of integral $X$ with
$X\rho_M(q)=\rho_N(q)X$ computed by {prf:ref}`prop-modular-polynomial-time`(8), and $A_f=\sum_lx_lY_l$. Let $A_p=\sum_l(x_l\bmod
p^{J_p})Y_l$. It is small, equivariant, congruent to $A_f$ modulo $p^{J_p}$, so $\det A_p\equiv\pm1\pmod p$ and $A_p\equiv
T\pmod{p^{v_p(u)}}$; (V4) holds. Moreover $(f_p-f)(L_i)\subseteq p^{J_p}N\cap c_iN_{\mathbb{Q}}=p^{J_p}P_i$ (if $y=p^{J_p}y'$ with $y'\in N$
and $c_iy=y$, then $c_iy'=y'$), so $h_{p,i}=f_i^{-1}(f_p)_i\in\Lambda_i$ satisfies $h_{p,i}-1\in p^{J_p}\Lambda_i$, and
$g_{p,i}=g_ih_{p,i}$.

(C5, exponents) Let $\Pi=\prod_{p\in S}p^{J_p}$ and $H_i=|(\mathcal{O}_{K_i}/\Pi\mathcal{O}_{K_i})^\times|\leq\Pi^{s_i}$. Let
$a_{iu}\in\{0,\dots,H_i-1\}$ with $a_{iu}\equiv-b_{iu}\pmod{H_i}$; these are small. For a unit $\varepsilon$ of $\mathcal{O}_{K_i}$ the
class of $\varepsilon^{H_i}$ in the finite group $(\mathcal{O}_{K_i}/\Pi\mathcal{O}_{K_i})^\times$ is $1$, and the units in
$1+\Pi\mathcal{O}_{K_i}$ form a group. So $\omega_i=\prod_u\varepsilon_{iu}^{a_{iu}+b_{iu}}\in1+\Pi\mathcal{O}_{K_i}$.

With the label N, $n=n_{0,i}\prod_u\varepsilon_{iu}^{2a_{iu}}=\operatorname{Nrd}(g_i)\omega_i^2$. By
{prf:ref}`prop-order-elements-integral`(4) for the $\mathbb{Z}_{(p)}$-order $\mathbb{Z}_{(p)}\Lambda_i$ with $x=1$ and $y=h_{p,i}$,
$\operatorname{Nrd}(h_{p,i})\in1+p^{J_p}\mathbb{Z}_{(p)}\mathcal{O}_{K_i}$. So $\nu_{p,i}n^{-1}=\operatorname{Nrd}(h_{p,i})\omega_i^{-2}\in
1+p^{J_p}\mathbb{Z}_{(p)}\mathcal{O}_{K_i}$, with $J_p\geq M_{p,i}$, and
$\nu_{p,i}n_{0,i}^{-1}=\nu_{p,i}n^{-1}\prod_u\varepsilon_{iu}^{2a_{iu}}\in \mathbb{Z}_{(p)}\mathcal{O}_{K_i}$; this is (V6).

With the label C let $\eta=\prod_u\varepsilon_{iu}^{-b_{iu}}$ and $\eta'=\prod_u\varepsilon_{iu}^{a_{iu}}$, so that $g_i=g_{0,i}\rho(\eta)$
and $\eta'-\eta=\eta(\omega_i-1)\in\Pi\mathcal{O}_{K_i}$. We have $\delta_{p,i}\leq v_p(mD_i)$, so $j_{p,i}\leq J_p$. The system in (V7) has
the solution $W=p^{-j_{p,i}}(\psi_i(\eta')-r)$, and for every solution $z_{p,i}-\eta\in p^{j_{p,i}}\mathcal{O}_{K_i}$. Then

$$
F^0_i\rho(z_{p,i})g_{0,i}-(f_p)_i=F^0_i\rho(z_{p,i}-\eta)g_{0,i}+\bigl(f_i-(f_p)_i\bigr)
$$

maps $L_i$ into $p^{k_p}\mathbb{Z}_{(p)}P_i$, by the computation in the proof of {prf:ref}`lem-component-routes`(2) and since $J_p\geq k_p$.
So the verifier accepts this certificate, and its length is polynomially bounded in $b$. Indeed,
$\Pi\leq u m^3 (\prod_i D_i)(\prod_{p\in S}p)^{2n+2}$ by the formula for $J_p$.
Thus $\log_2\Pi$ and every $\log_2 H_i$ are polynomially bounded, including when $S$ is empty and $H_i=1$.
There are at most $m$ components, at most $e-1$ unit pairs per component and polynomially many primes, so the individual
bit bounds give a polynomial total.
:::

(sec-lattice-isomorphism-detecting-prime)=
## A polynomial condition and a detecting prime

:::{prf:lemma} Exponential sums
:label: lem-exponential-sums

For $\mu=(\mu_1,\dots,\mu_r)\in(\mathbb{C}^\times)^r$ and $t\in\mathbb{Z}^r$ let $\mu^t=\mu_1^{t_1}\cdots\mu_r^{t_r}$. Let $r\geq0$ and
$K\geq1$, let $\mu_1,\dots,\mu_K\in(\mathbb{C}^\times)^r$ be distinct, and let $c_1,\dots,c_K\in\mathbb{C}$. If $\sum_jc_j\mu_j^t=0$ for
every $t\in\{0,1,\dots,K-1\}^r$, then $c_1=\dots=c_K=0$.
:::

:::{prf:proof}
Induction on $r$. If $r=0$, then $K=1$ and the hypothesis is $c_1=0$. Let $r\geq1$, let $\nu_1,\dots,\nu_l$ be the distinct values of the
last coordinates of the $\mu_j$, so $l\leq K$, and let $J_k$ be the set of the $j$ with last coordinate $\nu_k$. For
$t'\in\{0,\dots,K-1\}^{r-1}$ let $\gamma_k(t')=\sum_{j\in J_k}c_j\mu_j'^{\,t'}$, where $\mu'_j$ omits the last coordinate. Then
$\sum_k\gamma_k(t')\nu_k^{t_r}=0$ for $t_r=0,\dots,l-1$, and the matrix $(\nu_k^{t_r})$ is a Vandermonde matrix with distinct $\nu_k$, which
is invertible ({prf:ref}`prop-vandermonde-determinant`). So $\gamma_k(t')=0$ for all $k$ and $t'$. The vectors $\mu'_j$, $j\in J_k$, are
distinct, and there are at most $K$ of them, so the induction hypothesis gives $c_j=0$ for $j\in J_k$.
:::

:::{prf:lemma} Products of elementary matrices
:label: lem-elementary-words

Let $d\geq1$ and $L_d=2d(d-1)$. For $1\leq a,b\leq d$ with $a\neq b$ and an element $t$ of a commutative ring let $E_{ab}(t)$ be the matrix
that differs from the identity matrix only by the entry $t$ at the place $(a,b)$. There are pairs $(a_1,b_1),\dots,(a_{L_d},b_{L_d})$ of
distinct elements of $\{1,\dots,d\}$ such that for every commutative ring $R$ that is a finite product of fields, every $X\in M_d(R)$ with
$\det X=1$ is a product $E_{a_1b_1}(t_1)\cdots E_{a_{L_d}b_{L_d}}(t_{L_d})$ with $t_1,\dots,t_{L_d}\in R$.
:::

:::{prf:proof}
Left multiplication by $E_{ab}(t)$ adds $t$ times row $b$ to row $a$, and $E_{ab}(t)^{-1}=E_{ab}(-t)$. We show by induction on $d$ that for
a field $R$ every $X$ with $\det X=1$ is reduced to $1$ by left multiplications by $E_{a_lb_l}(t_l)$ along a fixed sequence of $L_d$
positions; if the successive operations are $U_1,\dots,U_{L_d}$, then $U_{L_d}\cdots U_1X=1$ and
$X=U_1^{-1}\cdots U_{L_d}^{-1}$. For $d=1$ there is nothing to do. Let $d\geq2$. The first column
of $X$ is not zero. Step 1, positions $(j,1)$ for $j=2,\dots,d$: if $X_{j1}=0$ for all $j\geq2$, add row $1$ to row $2$; otherwise use
$t=0$. Now some $X_{j_01}\neq0$ with $j_0\geq2$. Step 2, positions $(1,j)$ for $j=2,\dots,d$: add $(1-X_{11})/X_{j_01}$ times row $j_0$ to
row $1$, and $0$ times the others; now $X_{11}=1$. Step 3, positions $(j,1)$ for $j=2,\dots,d$: subtract $X_{j1}$ times row $1$ from row
$j$. Now $X=\begin{pmatrix}1&r\\0&X'\end{pmatrix}$ with $\det X'=1$. Step 4: reduce $X'$ by the sequence for $d-1$ in the rows $2,\dots,d$;
this keeps the first column. Step 5, positions $(1,j)$ for $j=2,\dots,d$: subtract $r_j$ times row $j$ from row $1$. The number of positions
is $4(d-1)+L_{d-1}=L_d$. For a product $R=R_1\times\dots\times R_k$ of fields, $M_d(R)=\prod_kM_d(R_k)$, the determinant and the $E_{ab}(t)$
are taken componentwise, and the fixed sequence of positions works in every component.
:::

:::{prf:lemma} Sizes of algebraic numbers, and reduction
:label: lem-algebraic-sizes

An algebraic number $\beta$ has *size* $(A,R)$, for an integer $A\geq1$ and a real $R\geq1$, if $A\beta$ is an algebraic integer and every
complex zero of the minimal polynomial of $\beta$ over $\mathbb{Q}$ has absolute value at most $R$. For a number field $F'$ that contains
$\beta$ the numbers $\tau(\beta)$, for the embeddings $\tau$ of $F'$, are such zeros ({prf:ref}`prop-embeddings-number-field`). Let $\beta$
and $\beta'$ have the sizes $(A,R)$ and $(A',R')$, and let $F'$ be a number field of degree $g$ that contains them.

1. An integer $a$ has the size $(1,\max(1,|a|))$. The numbers $\beta+\beta'$ and $\beta\beta'$ have the sizes $(AA',R+R')$ and $(AA',RR')$.
   A complex number $\kappa$ with $\kappa^j=\beta$ for an integer $j\geq1$ has the size $(A,R)$.
1. If $\beta\neq0$, then $\operatorname{N}_{F'/\mathbb{Q}}(A\beta)$ is a nonzero integer of absolute value at most $(AR)^g$, and
   $\beta^{-1}$ has the size $(|\operatorname{N}_{F'/\mathbb{Q}}(A\beta)|,A(AR)^{g-1})$.
1. Let $p$ be a prime number and $\mathfrak{P}$ a maximal ideal of $\mathcal{O}_{F'}$ with $p\in\mathfrak{P}$; such an ideal exists, and
   $k_{\mathfrak{P}}=\mathcal{O}_{F'}/\mathfrak{P}$ is a finite field of characteristic $p$. If $\gamma\in\mathcal{O}_{F'}\cap\mathfrak{P}$,
   then $p\mid\operatorname{N}_{F'/\mathbb{Q}}(\gamma)$. So if $\beta\neq0$ and $p$ divides neither $A$ nor
   $\operatorname{N}_{F'/\mathbb{Q}}(A\beta)$, then $\beta$ and $\beta^{-1}$ lie in the ring
   $\mathcal{O}_{F',(\mathfrak{P})}=\{a/c:a,c\in\mathcal{O}_{F'},\ c\notin\mathfrak{P}\}$, whose elements have residues in
   $k_{\mathfrak{P}}$ under the homomorphism of rings $a/c\mapsto\bar a\bar c^{-1}$.
:::

:::{prf:proof}
(1) Sums and products of algebraic integers are algebraic integers ({prf:ref}`cor-integral-closure-is-a-ring`), and $A\beta+A\beta'$ is
replaced by $AA'(\beta+\beta')=A'(A\beta)+A(A'\beta')$. The zeros of the minimal polynomials are the images under the embeddings of a number
field that contains both numbers, and embeddings respect sums and products. If $\kappa^j=\beta$, then $(A\kappa)^j=A^{j-1}(A\beta)$ is an
algebraic integer, so $A\kappa$ is one; and every zero of the minimal polynomial of $\kappa$ is $\tau(\kappa)$ for an embedding $\tau$ of
$\mathbb{Q}(\kappa)$, where $\tau(\kappa)^j=\tau(\beta)$ is a zero of the minimal polynomial of $\beta$, so $|\tau(\kappa)|\leq R^{1/j}\leq
R$.

(2) By {prf:ref}`thm-trace-norm-embeddings`(2), $\operatorname{N}_{F'/\mathbb{Q}}(A\beta)=\prod_\tau\tau(A\beta)$, which is a nonzero
rational algebraic integer, hence an integer, of absolute value at most $(AR)^g$. Let $\tau_0$ be the inclusion of $F'$ into $\mathbb{C}$.
The number $\gamma=\operatorname{N}_{F'/\mathbb{Q}}(A\beta)/(A\beta)=\prod_{\tau\neq\tau_0}\tau(A\beta)$ lies in $F'$ and is an algebraic
integer, with conjugates of absolute value at most $(AR)^{g-1}$; and $\beta^{-1}=A\gamma/\operatorname{N}_{F'/\mathbb{Q}}(A\beta)$.

(3) By {prf:ref}`prop-discriminant-integral-closure`(1) for $A=\mathbb{Z}$ and a basis of $F'$ in $\mathcal{O}_{F'}$
({prf:ref}`prop-ring-of-integers`(2)), $\mathcal{O}_{F'}$ lies between two free groups of rank $g$, so it is free of rank $g$
({prf:ref}`lem-subgroups-free-abelian-group`); and $1/p\notin\mathcal{O}_{F'}$, so $p\mathcal{O}_{F'}$ is a proper ideal and lies in a
maximal ideal $\mathfrak{P}$; the field $\mathcal{O}_{F'}/\mathfrak{P}$ is a quotient of $\mathcal{O}_{F'}/p\mathcal{O}_{F'}$, which has
$p^g$ elements. If $\gamma\in\mathfrak{P}$, then $\operatorname{N}_{F'/\mathbb{Q}}(\gamma)=\gamma\prod_{\tau\neq\tau_0}\tau(\gamma)$ lies in
$\gamma\mathcal{O}_{F'}\subseteq\mathfrak{P}$ by the argument of (2), and $\mathfrak{P}\cap\mathbb{Z}=p\mathbb{Z}$. If $p\nmid A$ and
$p\nmid\operatorname{N}(A\beta)$, then $A\notin\mathfrak{P}$ and $A\beta\notin\mathfrak{P}$, so $\beta=(A\beta)/A$ and
$\beta^{-1}=A/(A\beta)$ lie in $\mathcal{O}_{F',(\mathfrak{P})}$. Since $\mathfrak{P}$ is a prime ideal, $\mathcal{O}_{F',(\mathfrak{P})}$
is a ring and the residue map is a well defined homomorphism.
:::

:::{prf:theorem} Isomorphisms with a polynomial condition, and a detecting prime
:label: thm-lattice-isomorphism-polynomial

An instance of the *congruence-restricted isomorphism problem with a polynomial condition* is a pair $(x,C)$ of an instance
$x=(Q,n,\rho_M,\rho_N,u,T)$ of the problem of {prf:ref}`thm-lattice-isomorphism-np` and an arithmetic circuit $C$ of length $s$ in $n^2+k$
variables, for some $k\geq0$, the first $n^2$ of which are indexed by the pairs $(a,b)$ with $1\leq a,b\leq n$ and the others of which are called $y_1,\dots,y_k$. It is positive if there are
an isomorphism of $Q$-lattices $f\colon M\to N$ with $A_f\equiv T\pmod u$ and $y\in\mathbb{Z}^k$ with $P_C(A_f,y)\neq0$.

1. This decision problem belongs to $\mathsf{NP}$.
1. There is a polynomial $q$ with the following property. Let $(x,C)$ be a positive instance of size $b$, let $N_0\neq0$ be an integer, and
   let $b'=b+\log_2(|N_0|+1)$. Then there are an isomorphism $f'\colon M\to N$ with $A_{f'}\equiv T\pmod u$, a vector
   $y'\in\{0,1,\dots,2^{s-1}\}^k$ with $y'_j=0$ for every $j$ such that $y_j$ is not a gate of $C$, and a prime number $p\leq2^{q(b')}$ that
   divides neither $N_0$ nor the denominators of the constants of
   $C$, such that the value of $C$ modulo $p$ at $(A_{f'},y')$ is not $0$; in particular $P_C(A_{f'},y')\neq0$.
:::

:::{prf:proof}
*(2) implies (1).* The certificate for $(x,C)$ consists of a prime $p$ with a Pratt certificate, a matrix $V\in M_n(\mathbb{Z})$ with
entries in $\{0,\dots,up-1\}$, a sequence of at most $s$ pairs $(j,c)$ of integers with $1\leq j\leq k$ and $0\leq c<p$, and a certificate for the instance $x'=(Q,n,\rho_M,\rho_N,up,V)$ of
{prf:ref}`thm-lattice-isomorphism-np`. The pairs describe the vector $y''\in\{0,\dots,p-1\}^k$ with $y''_j=c$ for the first pair $(j,c)$
with the first entry $j$, and with $y''_j=0$ if there is no such pair; the vector itself is not written out, because $k$ is given in binary
and can be exponentially large. The verifier checks the Pratt certificate, that $p$ divides no denominator of a constant of $C$, that
$V\equiv T\pmod u$, that the value of $C$ modulo $p$ at $(V,y'')$ is not $0$ (computed as in the proof of {prf:ref}`prop-circuit-nonvanishing`(4)), and runs the
verifier of {prf:ref}`thm-lattice-isomorphism-np` on $x'$. If it accepts, there is an isomorphism $f$ with $A_f\equiv V\pmod{up}$, so
$A_f\equiv T\pmod u$, and the value of $C$ modulo $p$ at $(A_f,y'')$ depends only on the classes modulo $p$, so it is not $0$, and
$P_C(A_f,y'')\neq0$ by {prf:ref}`lem-circuit-degree-height`(4). Conversely, (2) with $N_0=1$ gives $f'$, $y'$, and $p$; then $V=A_{f'}\bmod
up$ and $y''=y'\bmod p$, described by the pairs for the at most $s$ indices $j$ such that $y_j$ is a gate of $C$, are accepted, together
with a certificate for $x'$, whose size is polynomial in $b$ and $\log p$.

*Proof of (2): the auxiliary vector.* Let $f$ and $y$ be as in the definition, and $D=2^{s-1}$. The polynomial $P_C(A_f,\cdot)$ in $k$
variables is not zero and has degree at most $D$ ({prf:ref}`lem-circuit-degree-height`(1)), so {prf:ref}`prop-circuit-nonvanishing`(1) gives
$y'\in\{0,\dots,D\}^k$ with $P_C(A_f,y')\neq0$ and with $y'_j=0$ for every $j$ such that $y_j$ does not occur in $P_C(A_f,\cdot)$, in
particular if $y_j$ is not a gate of $C$. Let $P'(X)=P_C(X,y')$, let $\delta_C$ be the product of the denominators of the constants of
$C$, and let $H$ be as in {prf:ref}`lem-circuit-degree-height` with $H\geq s$; one may take $H=s(\lceil b\rceil+1)$. In this proof a positive number is
*small* if its logarithm is bounded by a fixed polynomial in $b'$, and an algebraic number is of *exponential size* if it has a size $(A,R)$
with $\log A$ and $\log R$ bounded by $2^{q_1(b')}$ for a fixed polynomial $q_1$. If $n=0$, then {prf:ref}`prop-circuit-nonvanishing`(2)
with $z=y'$ and $L=0$ gives the prime. Let $n\geq1$.

*The data.* We use for $f$ the data of the completeness part of the proof of {prf:ref}`thm-lattice-isomorphism-np`: the $c_i$, $\psi_i$,
$F^0_i$, $D_i$, $g_i$, $\Lambda_i$, the units $\varepsilon_{iu}$, the set $S$, the integers $J_p$, the maps $f_p$, and $\Pi$. Call the index
$i$ *compact* if $d_i=1$ or $B_i$ is a totally definite quaternion algebra, and *noncompact* otherwise. By {prf:ref}`lem-balancing-units`(2)
with $x=\operatorname{Nrd}(g_i)$ and $w=d_i$ there are integers $b_{iu}$ such that $g_{0,i}=g_i\rho(\prod_u\varepsilon_{iu}^{b_{iu}})$ has
the reduced norm $y_i=\operatorname{Nrd}(g_i)\prod_u\varepsilon_{iu}^{d_ib_{iu}}$ with $-(\log D_i)/s_i-d_ie^2\log
e\leq\log|\sigma(y_i)|\leq d_ie^2\log e$. For a compact $i$ the entries of $g_{0,i}$ are small: if $d_i=1$, then $B_i=\rho(K_i)$,
$g_{0,i}=\rho(y_i)$, and $D_iy_i\in\mathcal{O}_{K_i}$, so {prf:ref}`lem-central-coefficients` applies; if $B_i$ is a totally definite
quaternion algebra, the argument of the completeness part of the proof of {prf:ref}`thm-lattice-isomorphism-np` applies. In both cases
$mD_ig_{0,i}\in\Lambda_i$.

*A family of isomorphisms.* Let $h=\prod_iH_i$ with $H_i=|(\mathcal{O}_{K_i}/\Pi\mathcal{O}_{K_i})^\times|$, so $\log_2 h\leq(\sum_i s_i)\log_2\Pi\leq m\log_2\Pi$ is polynomially bounded in $b'$, and let
$a_{iu}\in\{0,\dots,h-1\}$ with $a_{iu}\equiv-b_{iu}\pmod h$. Let $R$ be the number of pairs $(i,u)$. For $t\in\mathbb{Z}^R$ let
$g_i(t)=g_{0,i}\rho(\prod_u\varepsilon_{iu}^{a_{iu}+ht_{iu}})$ and $f(t)=\bigoplus_iF^0_ig_i(t)$ on
$M_{\mathbb{Q}}=\bigoplus_iL_{i,\mathbb{Q}}$. For the vector $t^\natural$ with $ht^\natural_{iu}=-a_{iu}-b_{iu}$ we have $f(t^\natural)=f$.
For every $t$, $f(t)$ restricts on $L_i$ to $f_i\rho(\theta_i)$ with
$\theta_i=\prod_u\varepsilon_{iu}^{h(t_{iu}-t^\natural_{iu})}\in1+\Pi\mathcal{O}_{K_i}$, as in the proof of
{prf:ref}`thm-lattice-isomorphism-np`. For $p\notin S$ the maps $\rho(\theta_i)^{\pm1}$ are $p$-integral, and for $p\in S$

$$
f_i\rho(\theta_i)-(f_p)_i=f_i\rho(\theta_i-1)+\bigl(f_i-(f_p)_i\bigr)
$$

maps $L_i$ into $p^{J_p-v_p(m)}\mathbb{Z}_{(p)}P_i\subseteq p^{k_p}\mathbb{Z}_{(p)}P_i$. By {prf:ref}`lem-component-gluing`, every $f(t)$ is
an isomorphism of $Q$-lattices with $A_{f(t)}\equiv T\pmod u$, and $(f(t)-f_p)(L_i)\subseteq p^{k_p}\mathbb{Z}_{(p)}P_i$ for $p\in S$.

*Small exponents.* Let $W_M$ and $W_N$ be the matrices whose columns are the computed bases of the $L_i$ and of the $P_i$; so
$A_{f(t)}=W_N\operatorname{diag}_i(F^0_ig_i(t))W_M^{-1}$, and $mW_M^{-1}$ is integral by {prf:ref}`lem-component-gluing`(1). As in the proof
of {prf:ref}`lem-endomorphism-orders`(2), $\mathbb{C}^{\operatorname{rank}L_i}$ is the direct sum of subspaces $V_{i\sigma}$, one for each embedding $\sigma$
of $K_i$, with projections $\Pi_{i\sigma}$, on which $\rho(z)$ acts as $\sigma(z)$. So
$\rho(\prod_u\varepsilon_{iu}^{a_{iu}+ht_{iu}})=\sum_\sigma \alpha_{i\sigma}\chi_{i\sigma}(t)\Pi_{i\sigma}$ with
$\alpha_{i\sigma}=\prod_u\sigma(\varepsilon_{iu})^{a_{iu}}$ and $\chi_{i\sigma}(t)=\lambda_{i\sigma}^t$, where
$\lambda_{i\sigma}\in(\mathbb{C}^\times)^R$ has the coordinate $\sigma(\varepsilon_{iu})^h$ at $(i,u)$ and $1$ elsewhere. There are at most
$\sum_is_i\leq m$ pairs $(i,\sigma)$. Every entry of $A_{f(t)}$ is a complex linear combination of the functions $\chi_{i\sigma}$, and $P'$
has degree at most $D$, so $\Phi(t)=P'(A_{f(t)})$ is a linear combination of the functions $\prod_{(i,\sigma)}\chi_{i\sigma}^{e_{i\sigma}}$
with $\sum e_{i\sigma}\leq D$, that is, of the functions $t\mapsto\mu^t$ for at most $K=(D+1)^m$ vectors $\mu\in(\mathbb{C}^\times)^R$.
Collect equal vectors $\mu$. Since $\Phi(t^\natural)=P'(A_f)\neq0$, not all coefficients vanish, and {prf:ref}`lem-exponential-sums` gives
$t^*\in\{0,\dots,K-1\}^R$ with $\Phi(t^*)\neq0$. Let $f^*=f(t^*)$ and $g^*_i=g_i(t^*)$. The exponents $a_{iu}+ht^*_{iu}$ are less than $hK$,
and $\log_2(hK)\leq m(\log_2\Pi+s)$ since $\log_2(D+1)\leq s$. By {prf:ref}`lem-balancing-units`(1) and {prf:ref}`lem-central-coefficients`, the unit
$\prod_u\varepsilon_{iu}^{a_{iu}+ht^*_{iu}}$ has conjugates of absolute value at most $\exp(RhKe^2\log e)$ and coefficients with the
denominator $m$. Hence, for a compact $i$, the entries of $g^*_i$ are rational numbers of exponential size; and for a noncompact $i$ the
element $n_i=\operatorname{Nrd}(g^*_i)=y_i\prod_u\varepsilon_{iu}^{d_i(a_{iu}+ht^*_{iu})}$ satisfies $(mD_i)^{d_i}n_i\in\mathcal{O}_{K_i}$,
since $mD_ig^*_i\in\Lambda_i$, and its conjugates have exponential size.

If every $i$ is compact, then $A_{f^*}$ is an integral matrix with entries of exponential size, $P'(A_{f^*})\neq0$, and
{prf:ref}`prop-circuit-nonvanishing`(2) with $z=(A_{f^*},y')$, $L=0$, $N_0$, and $H$ enlarged to an exponential bound with $|z_j|\leq2^H$
gives a prime $p$ with $\log_2 p$ polynomially bounded in $b'$; let $f'=f^*$.

*The noncompact components over a number field.* Let $I$ be the set of the noncompact $i$, assumed nonempty. For $x=(x_i)_{i\in I}$ with
$x_i\in B_i$ let $f[x]$ be the map that is $F^0_ig^*_i$ on $L_{i,\mathbb{Q}}$ for $i\notin I$ and $F^0_ix_i$ for $i\in I$, and
$\Psi(x)=P'(A_{f[x]})$. With the coordinates $\xi_{il}$ of $x_i=\sum_l\xi_{il}\lambda_{il}$ in the basis of $\Lambda_i$, $\Psi$ is a
polynomial of degree at most $D$, and $\Psi(g^*)\neq0$ for $g^*=(g^*_i)_{i\in I}$. For $i\in I$ and an embedding $\sigma\colon K_i\to E$
(all embeddings of $K_i$ have values in $E$, by {prf:ref}`lem-centre-embeddings`(4)) let $e_{i\sigma}\in K_i\otimes_{\mathbb{Q}}E$ be the
idempotent that corresponds to the factor $\sigma$ under the isomorphism $K_i\otimes_{\mathbb{Q}}E\cong E^{s_i}$, $z\otimes
w\mapsto(\sigma(z)w)_\sigma$. With a basis $y_1,\dots,y_{s_i}$ of $K_i$ among the $c_i\hat C_l$ and $Y=(\sigma(y_l))_{\sigma,l}$, which is
invertible ({prf:ref}`thm-discriminant-embeddings`) and has algebraic integers of absolute value at most $m$ as entries (by
{prf:ref}`lem-central-coefficients`(3), a nonzero $\sigma(c_i\hat C_l)$ is an eigenvalue of $\lambda_{c_i\hat C_l}=\lambda_{\hat
C_l}\lambda_{c_i}$, hence of $\lambda_{\hat C_l}$, whose matrix in the basis $Q$ is a sum of $|C_l|$ permutation matrices),
$e_{i\sigma}=\sum_ly_l\otimes w_{l\sigma}$ with $(w_{l\sigma})=Y^{-1}$. Then $B_i\otimes_{\mathbb{Q}}\mathbb{C}=\prod_\sigma
B_i\otimes_{K_i,\sigma}\mathbb{C}$, the components are central simple of degree $d_i$, and the reduced norm of the $\sigma$-component of
$x_i\otimes 1$ is $\sigma(\operatorname{Nrd}x_i)$ ({prf:ref}`prop-reduced-norm-functoriality`). For $\kappa=(\kappa_{i\sigma})$ let $\kappa\star
x=(\sum_\sigma e_{i\sigma}\kappa_{i\sigma}x_i)_{i\in I}$, whose $\sigma$-components are those of $x$ multiplied by $\kappa_{i\sigma}$, and
let $\Theta(\kappa,\xi)=\Psi(\kappa\star x(\xi))$; it is a polynomial of degree at most $D$ in $\kappa$ and at most $D$ in $\xi$. Let
$\nu_{i\sigma}(\xi)=\sigma(\operatorname{Nrd}x_i(\xi))$, a polynomial of degree $d_i$ ({prf:ref}`lem-newton-identities`), and
$\nu=\prod_{i,\sigma}\nu_{i\sigma}$, of degree $\sum_is_id_i\leq n$.

Replacing repeatedly $\kappa_{i\sigma}^{d_i}$ by $\sigma(n_i)/\nu_{i\sigma}(\xi)$ writes $\Theta=\sum_\beta\hat G_\beta(\xi)\kappa^\beta$ on
the set $Y'$ of the pairs $(\kappa,\xi)$ with $\nu(\xi)\neq0$ and $\kappa_{i\sigma}^{d_i}\nu_{i\sigma}(\xi)=\sigma(n_i)$, where
$0\leq\beta_{i\sigma}<d_i$ and $G_\beta=\nu^D\hat G_\beta$ is a polynomial of degree at most $D(1+n)$. The point $(1,\xi(g^*))$ lies in $Y'$
and $\Theta(1,\xi(g^*))=\Psi(g^*)\neq0$, so some $G_\beta\neq0$. {prf:ref}`lem-polynomial-vanishing-grid` gives $\xi^\circ$ with integral
coordinates in $\{0,\dots,D(1+n)+n\}$ and $G_\beta(\xi^\circ)\nu(\xi^\circ)\neq0$. The polynomial $\sum_\beta\hat
G_\beta(\xi^\circ)\kappa^\beta$ is not zero and has degree less than $d_i$ in $\kappa_{i\sigma}$, and the equation
$\kappa^{d_i}=\sigma(n_i)/\nu_{i\sigma}(\xi^\circ)$ has $d_i$ distinct solutions; by {prf:ref}`lem-polynomial-vanishing-grid` there is a
solution $\kappa^\circ$ of all these equations with $\Theta(\kappa^\circ,\xi^\circ)\neq0$. Let $x^\circ=\kappa^\circ\star x(\xi^\circ)$ and
$F'=E(\kappa^\circ)$, of degree at most $e\,n^m$. Then $\Psi(x^\circ)\neq0$, and $\operatorname{Nrd}(x^\circ_i)=n_i\otimes1$ in
$K_i\otimes_{\mathbb{Q}}F'$.

*Sizes.* By {prf:ref}`lem-algebraic-sizes`(1) and (2): the $w_{l\sigma}$ have small sizes, since $\det Y$ is an algebraic integer with
conjugates at most $s_i!\,m^{s_i}$; the $\nu_{i\sigma}(\xi^\circ)$ are nonzero algebraic integers of small size; the $\sigma(n_i)$ and hence
the $\kappa^\circ_{i\sigma}$ have exponential size. So the coordinates of the $x^\circ_i$ in the bases $\lambda_{il}$, and the entries of
$A_{f[x^\circ]}$, have exponential size; let $(A_0,R_0)$ be a common size.
Indeed, the integral matrices $x_i(\xi^\circ)$ have entries of polynomial bit length by the grid bound. Each reduced norm at an
embedding is a product of $d_i$ eigenvalues of such a matrix, by the decomposition over $\mathbb{C}$, so all its conjugates have
polynomially bounded logarithmic height. Inverting these nonzero norms and $\det Y$ takes place in $E$, of degree at most $e$.
For the subsequent roots one can retain the denominator of the radicand. The remaining matrix expressions have polynomially
many terms of polynomially many factors, so multiplying their denominators gives the asserted common bound. By {prf:ref}`lem-circuit-degree-height`(2), with
$N_s=\delta_C^{2^{s-1}}P_C$, $\alpha=A_0^{2^{s-1}}N_s(A_{f[x^\circ]},y')$ is a nonzero algebraic integer with conjugates of absolute value
at most $2^{H2^s}(A_0\max(R_0,D))^{2^{s-1}}$, since $N_s$ has integral coefficients, degree at most $2^{s-1}$, and $\|N_s\|\leq2^{H2^s}$,
and $\operatorname{N}_{F'/\mathbb{Q}}(\alpha)$ is a nonzero integer of exponential size.

*The prime.* Let $N_1$ be the product of $N_0$, $\delta_C$, $A_0$, $\operatorname{N}_{F'/\mathbb{Q}}(\alpha)$, and the elements of $S$. Then
$\log_2|N_1|$ is less than $2^{q_2(b')}$ for a fixed polynomial $q_2$. By {prf:ref}`cor-prime-avoiding-integer`(2) with $L=2n^2D+n$ there is
a prime $p\nmid N_1$ with $L<p\leq(2^{q_2(b')}+L+1)^2$; so $\log_2 p$ is polynomially bounded in $b'$. Let $\mathfrak{P}$, $k_{\mathfrak{P}}$, and
$\mathcal{O}_{F',(\mathfrak{P})}$ be as in {prf:ref}`lem-algebraic-sizes`(3). Then the coordinates of the $x^\circ_i$ lie in
$\mathcal{O}_{F',(\mathfrak{P})}$, and $\Psi(x^\circ)$ is a unit of this ring.

*Reduction modulo $p$.* Let $i\in I$. Since $p\notin S$, $p\nmid\operatorname{disc}^{\mathrm{reg}}(\Lambda_i)$, hence
$p\nmid\operatorname{disc}(\Lambda_i)$ ({prf:ref}`prop-regular-discriminant`), and by {prf:ref}`cor-unit-norms-global-orders`(3) and
{prf:ref}`thm-unramified-local-orders`, $\Lambda_{i,p}\cong\prod_jM_{d_i}(\mathcal{O}_{W_j})$ with unramified extensions $W_j$ of
$\mathbb{Q}_p$; under this isomorphism the reduced norm is the family of determinants ({prf:ref}`def-reduced-norm-products`). So
$\bar\Lambda_i=\Lambda_i/p\Lambda_i\cong\prod_jM_{d_i}(k_j)$ with finite fields $k_j$, and for $y\in\Lambda_i$ the residue of
$\operatorname{Nrd}(y)$ in $\prod_jk_j$ is the family of the determinants of the components of $\bar y$. By
{prf:ref}`lem-newton-identities`, $\operatorname{Nrd}(\sum_la_l\lambda_{il})=\mathcal{N}_i(a)$ for a polynomial $\mathcal{N}_i$ of degree
$d_i$ with coefficients in $\mathbb{Z}_{(p)}\mathcal{O}_{K_i}$, since $p>d_i$ and $\operatorname{Trd}$ maps $\Lambda_i$ into
$\mathcal{O}_{K_i}$; this identity holds for $a$ in every field containing $\mathbb{Q}$. The reduction $\bar{\mathcal{N}}_i$ and the family
of determinants are two polynomial maps of degree less than $p$ on $\bar\Lambda_i$ that agree on $\bar\Lambda_i$, so they agree after every
extension of scalars ({prf:ref}`lem-polynomial-vanishing-grid`). The polynomial $\Psi$ has coefficients in $\mathbb{Z}_{(p)}$, since
$p\notin S$ and $p\nmid\delta_C$; let $\bar\Psi$ be its reduction. The residue $\bar x^\circ$ lies in $\prod_i\bar\Lambda_i\otimes
k_{\mathfrak{P}}$, its components have the determinants $\bar n_{ij}\otimes1$, where $\bar n_{ij}$ is the residue of $n_i$ in $k_j$, and
$\bar\Psi(\bar x^\circ)\neq0$.

*A point over $\mathbb{F}_p$.* Let $\bar x^0\in\prod_i\bar\Lambda_i$ have the components $\operatorname{diag}(\bar n_{ij},1,\dots,1)$, and
for $t$ in $\mathcal{T}=\prod_{i,j}k_j^{L_{d_i}}$, an $\mathbb{F}_p$-vector space, let $w(t)$ have the components
$\prod_lE_{a_lb_l}(t_{ij,l})$ as in {prf:ref}`lem-elementary-words`. Then $G(t)=\bar\Psi(\bar x^0w(t))$ is a polynomial over $\mathbb{F}_p$
in the coordinates of $t$ of degree at most $2n^2D<p$. Each $k_j\otimes_{\mathbb{F}_p}k_{\mathfrak{P}}$ is a finite product of fields, since
$k_j=\mathbb{F}_p[t]/(f)$ with $f$ irreducible with distinct zeros, so {prf:ref}`lem-elementary-words` writes $(\bar x^0)^{-1}\bar
x^\circ=w(t^1)$ with $t^1\in\mathcal{T}\otimes k_{\mathfrak{P}}$; so $G(t^1)\neq0$ and $G\neq0$. By {prf:ref}`lem-polynomial-vanishing-grid`
with the set $\mathbb{F}_p$ in each variable there is $t^0\in\mathcal{T}$ with $G(t^0)\neq0$. Let $\bar y=\bar x^0w(t^0)$ and let $\tilde
y_i\in\Lambda_i$ lift $\bar y_i$. Then $\operatorname{Nrd}(\tilde y_i)\in n_i(1+p\mathbb{Z}_{(p)}\mathcal{O}_{K_i})$, since $n_i$ is a unit
of $\mathbb{Z}_{(p)}\mathcal{O}_{K_i}$, and $\bar\Psi(\bar y)\neq0$.

*Lifting.* For $i\in I$ apply {prf:ref}`cor-prescribed-norm-and-residues`(2) to $B_i$, $\Lambda_i$, $n=n_i$, and the set $S\cup\{p\}$: for
$q\in S$ with $y_q=g^*_i$, $M_q$ and $X_q$ as in the proof of {prf:ref}`lem-component-routes`(1) (with $F^0_ig^*_i=f^*_i$ in place of
$f_q$), and for $p$ with $y_p=\tilde y_i$, $M_p=1$, and $X_p=p\Lambda_{i,p}$; here $M_p\geq2v_p(d_i)+1$ since $p>n$, and $\tilde
y_iA_p\subseteq\Lambda_{i,p}$ since $p\nmid m$. Condition (a) holds by {prf:ref}`lem-algebra-at-infinite-places`(2), and (b) as in
{prf:ref}`thm-lattice-isomorphism-np`, since $g^*_i$ is a unit of $\mathbb{Z}_{(q)}\Lambda_i$ for $q\notin S$. We get $g'_i\in B_i$ with
$\operatorname{Nrd}(g'_i)=n_i$, $F^0_i(g'_i-g^*_i)(L_i)\subseteq q^{k_q}\mathbb{Z}_{(q)}P_i$ for $q\in S$, $g'_i-\tilde y_i\in
p\Lambda_{i,p}\cap B_i=p\mathbb{Z}_{(p)}\Lambda_i$ ({prf:ref}`lem-lattices-local-global`(1)), and $g'_i$ a unit of
$\mathbb{Z}_{(q)}\Lambda_i$ for every prime $q\notin S$, at $q=p$ by {prf:ref}`prop-order-elements-integral`(3). Let $f'=f[g']$ with
$g'=(g'_i)_{i\in I}$. By {prf:ref}`lem-component-gluing`(2), with the maps $f_q$ for $q\in S$, $f'$ is an isomorphism of $Q$-lattices with
$A_{f'}\equiv T\pmod u$. The map $f'-f[\tilde y]$ maps $L_i$ into $p\mathbb{Z}_{(p)}P_i$ and so $M$ into $p\mathbb{Z}_{(p)}N$, as $p\nmid
m$; so $A_{f'}\equiv A_{f[\tilde y]}$ modulo $p\mathbb{Z}_{(p)}$, both with entries in $\mathbb{Z}_{(p)}$. Hence
$P_C(A_{f'},y')\equiv\Psi(\tilde y)\pmod{p\mathbb{Z}_{(p)}}$, whose residue is $\bar\Psi(\bar y)\neq0$, and the value of $C$ modulo $p$ at
$(A_{f'},y')$ is not $0$ by {prf:ref}`lem-circuit-degree-height`(4).
:::

(sec-certificates-for-surjections)=
## Surjections

:::{prf:definition} Problems of surjections and their parametrisations
:label: def-surjection-problems

Let $\mathcal{W}$ be a decision problem in $\mathsf{P}$ whose instances are pairs $(w,R)$ of a datum $w$ and a matrix $R$ with integral
entries; for example, $w$ is a finite list of matrices and $(w,R)\in\mathcal{W}$ means that $R$ is in the list, or $w$ is a Boolean circuit
that is evaluated at the binary digits of the entries of $R$. Let $\mathcal{W}_=$ be the problem of the pairs $(w,R)$ with $w=R$. For a
homomorphism $f$ between free abelian groups with bases and an integer $u\geq1$ let $R_u(f)$ be the matrix of the residues in
$\{0,\dots,u-1\}$ of the entries of the matrix of $f$; for a datum $w$, $f$ satisfies the *residue condition* $(w,u)$ if
$(w,R_u(f))\in\mathcal{W}$. In the problems below, $Q$ is a finite group given by its multiplication table, and $M$, $A$, and $L$ are
$Q$-lattices $\mathbb{Z}^n$, $\mathbb{Z}^r$, and $\mathbb{Z}^{n_L}$, given by the matrices of the elements of $Q$, as in
{prf:ref}`thm-lattice-isomorphism-np`.

- (S) Instances: tuples $(Q,M,A,u,w)$ with an integer $u\geq1$ and a datum $w$. Solutions: surjective $Q$-maps $f\colon M\to A$ that satisfy
  the residue condition $(w,u)$.
- (R) Instances: tuples $(Q,M,A,s_1,\dots,s_k,a_1,\dots,a_k,u,w)$ with $s_j\in M$, $a_j\in A$, $u$, and $w$ as in (S). Solutions: surjective
  $Q$-maps $f\colon M\to A$ with $f(s_j)=a_j$ for all $j$ that satisfy the residue condition $(w,u)$.
- (G) Instances: tuples $(Q,L,A,x_1,\dots,x_l,s_1,\dots,s_k,a_1,\dots,a_k,u,w)$ with $x_i,s_j\in L$, $a_j\in A$, $u$, and $w$ as in (S).
  Solutions: $Q$-maps $\varphi\colon L\to A$ with $\varphi(s_j)=a_j$ for all $j$ and $\varphi(M)=A$, where $M$ is the sublattice generated
  by the vectors $qx_i$ with $q\in Q$ and $1\leq i\leq l$, that satisfy the residue condition $(w,u)$.

An instance is *positive* if it has a solution. An *isomorphism* of an instance $(Q,n',\rho_{M'},\rho_{N'},u',T')$ of the problem of
{prf:ref}`thm-lattice-isomorphism-np` is an isomorphism of $Q$-lattices $U\colon M'\to N'$ with $A_U\equiv T'\pmod{u'}$. A *parametrisation*
of one of the problems (S), (R), and (G) consists of a set $\mathcal{D}$ of pairs $(x,D)$ of an instance and a datum that belongs to
$\mathsf{P}$, of a polynomial $q_0$, and of maps, computable in polynomial time, that assign to every $(x,D)\in\mathcal{D}$ an instance
$x'(D)$ of the problem of {prf:ref}`thm-lattice-isomorphism-np`, of some rank $n'$, an integer $J\geq0$, and an affine map
$\Gamma_D(X,z)=\Gamma_0+\Gamma_1(X)+\Gamma_2(z)$, given by matrices with rational entries, from $M_{n'}(\mathbb{Q})\times\mathbb{Q}^J$ to
the matrices of the size of the solutions of $x$, such that:

- (i) for $(x,D)\in\mathcal{D}$, every isomorphism $U'$ of $x'(D)$, and every $z\in\mathbb{Z}^J$, $\Gamma_D(A_{U'},z)$ is the matrix of a
  solution of $x$;
- (ii) for every solution $f$ of an instance $x$ there are a datum $D$ with $(x,D)\in\mathcal{D}$ and $|D|\leq q_0(|x|)$, an isomorphism $U$
  of $x'(D)$, and $z\in\mathbb{Z}^J$ with $A_f=\Gamma_D(A_U,z)$.
:::

:::{prf:lemma} Parametrisations of surjections
:label: lem-surjection-parametrisations

Let $\mathcal{W}$ be a decision problem in $\mathsf{P}$ as in {prf:ref}`def-surjection-problems`.

1. Each of the problems (S), (R), and (G) of {prf:ref}`def-surjection-problems` for $\mathcal{W}$ has a parametrisation.
1. Each of these problems that has a parametrisation belongs to $\mathsf{NP}$.
:::

:::{prf:proof}
All bases, matrices, and integers below are computed in polynomial time by {prf:ref}`thm-kannan-bachem` and
{prf:ref}`prop-integral-linear-systems` and {prf:ref}`prop-modular-polynomial-time`, so they have polynomial size
({prf:ref}`lem-polynomial-time-closure`). We prove (1) for the three problems in turn. Let $m=|Q|$, and let $M$ and $A$ have the ranks $n$
and $r$.

(S) A datum $D$ consists of the integer $s'=n-r\geq0$, matrices $\rho_C(q)$ of size $s'$ with entries of absolute value at most
$s'^{\,s'^2+2}$, a matrix $T$ of size $s'\times r$ with entries in $\{0,\dots,m-1\}$, and $R'\in M_n(\mathbb{Z})$ with entries in
$\{0,\dots,u-1\}$. It is accepted if the $\rho_C(q)$ form a homomorphism $Q\to\operatorname{GL}_{s'}(\mathbb{Z})$, the matrices of $D_c$ in
{prf:ref}`prop-small-lattice-models`(1) are integral and form a homomorphism, and $(w,R_u(\Pi_0R'))\in\mathcal{W}$ with $\Pi_0=(0\;1_r)$.
Let $x'(D)=(Q,n,\rho_M,\rho_{D_c},u,R')$, $J=0$, and $\Gamma_D(X)=\Pi_0X$. The map $p\colon D_c\to A$, $(x,y)\mapsto y$, is a surjective
$Q$-map with the matrix $\Pi_0$; so for an isomorphism $U'$ of $x'(D)$, $p\circ U'$ is a surjective $Q$-map with the matrix
$\Pi_0A_{U'}\equiv\Pi_0R'\pmod u$, which gives (i). Conversely, for a solution $f$ the kernel $C=\ker f$ is a saturated sublattice of rank
$n-r$, and $0\to C\to M\xrightarrow{f}A\to0$ is an extension. If $n>r$, choose a basis of $C$ as in {prf:ref}`prop-small-lattice-models`(2);
by {prf:ref}`prop-small-lattice-models`(1) there are $T$ and an equivalence $U\colon M\to D_c$ of extensions, so $p\circ U=f$, and with
$R'=R_u(A_U)$ the datum is accepted, since $R_u(\Pi_0R')=R_u(f)$, and has polynomial size; this gives (ii).

(R) Compute an integral solution $X_0$ of $X\rho_M(q)=\rho_A(q)X$, $Xs_j=a_j$, or find that there is none, in which case no datum is
accepted, and a basis $Y_1,\dots,Y_\nu$ of the integral solutions of the homogeneous system. Let $S$ be the sublattice generated by the
vectors $qs_j$ with $q\in Q$, which is $Q$-stable, and $h=X_0|_S$. Compute bases of $T=S^{\mathrm{sat}}$ and $B=h_T(T)^{\mathrm{sat}}$, the
index $e=[B:h_T(T)]$, bases and matrices of $\bar M=M/T$ and $\bar A=A/B$, the matrices $\Pi$ of $\pi$ and $\Sigma$ of a homomorphism
$\sigma\colon\bar A\to A$ with $\delta\circ\sigma=\mathrm{id}$, a basis $Z_1,\dots,Z_J$ of the $Q$-maps $\bar M\to A$ with values in $B$,
and $c=ue$, $\ell=cm$. For a $Q$-map $v$ with the matrix $V$, the map $w_v$ of {prf:ref}`lem-relative-surjections`(2) has the matrix
$\mathcal{E}(V)=\sum_q\rho_A(q)\Sigma V\rho_{\bar M}(q^{-1})$. A datum is a pair of $z^\circ\in\{0,\dots,\ell-1\}^\nu$ and a datum $\bar D$
for the instance $\bar x=(Q,\bar M,\bar A,\ell,R_\ell(G_0))$ of (S) with the test $\mathcal{W}_=$, where $f_0$ has the matrix
$F_0=X_0+\sum_lz^\circ_lY_l$ and $G_0$ is the matrix of $\bar f_0$. It is accepted if $(w,R_u(F_0))\in\mathcal{W}$, if the columns of $F_0$
and $e$ times the unit vectors generate $\mathbb{Z}^r$ (a Hermite normal form test), and if $\bar D$ is accepted for $\bar x$. Let
$x'(D)=x'(\bar D)$ and

$$
\Gamma_D(X,z)=F_0+c\Bigl(\mathcal{E}\bigl(\ell^{-1}(\Gamma_{\bar D}(X)-G_0)\bigr)+\sum_jz_jZ_j\Bigr)\Pi .
$$

For (i): if $U'$ is an isomorphism of $x'(D)$, then by (i) for (S) the matrix $\Gamma_{\bar D}(A_{U'})$ is the matrix of a surjective
$Q$-map $g\colon\bar M\to\bar A$ with $g\equiv\bar f_0\pmod\ell$, so $\ell^{-1}(\Gamma_{\bar D}(A_{U'})-G_0)$ is the matrix of the $Q$-map
$v$ of {prf:ref}`lem-relative-surjections`(3), and this lemma, with the $Q$-map $\sum_jz_jZ_j$, shows that $\Gamma_D(A_{U'},z)$ is the
matrix of a surjective $Q$-map $f$ that extends $h$, hence maps $s_j$ to $a_j$, and satisfies $f\equiv f_0\pmod c$, hence the residue
condition. For (ii): a solution $f$ is $X_0+\sum_lx_lY_l$ with $x\in\mathbb{Z}^\nu$; let $z^\circ_l=x_l\bmod\ell$. Then $(f-f_0)/\ell$ is a
$Q$-map that vanishes on $S$, hence on $T$, since the $Y_l$ do; so $f\equiv f_0\pmod\ell$ and $\bar f\equiv\bar f_0\pmod\ell$. Since $u$
divides $\ell$, $f_0$ satisfies the residue condition, $f_0(M)+eA=f(M)+eA=A$ since $e$ divides $\ell$, and $\bar f$, which is surjective by
{prf:ref}`lem-relative-surjections`(1), is a solution of $\bar x$, which gives $\bar D$ and $U$ by (S); the converse part of
{prf:ref}`lem-relative-surjections`(3) gives $z$.

(G) Compute $X_0$, a basis $Y_1,\dots,Y_\nu$, and $S$ as in (R) for $L$, or find that there is no datum, and let $h=X_0|_S$. Compute a basis
of $M$ and its matrices, generators of $M\cap S$, the lattice $U=M+S$, its saturation $\bar U$ in $L$, the index $d=[\bar U:U]$, so that
$d\bar U\subseteq U$, and $K=udm$. For every vector $b$ of the computed basis of $\bar U$ compute $x_b\in M$ and $y_b\in S$ with
$db=x_b+y_b$, a homomorphism $\mathrm{pr}\colon L\to\bar U$ that is the identity on $\bar U$ (from a basis of $L$ that extends one of $\bar
U$), and a basis $Z'_1,\dots,Z'_{J'}$ of the $Q$-maps $L\to A$ that vanish on $U$. For a homomorphism $g\colon M\to A$ let $v_g\colon\bar
U\to A$ be the homomorphism with $v_g(b)=g(x_b)$, and $E(g)=\sum_qq\circ v_g\circ\mathrm{pr}\circ q^{-1}$; its matrix is a linear function
of the matrix of $g$. If $g$ is a $Q$-map that vanishes on $M\cap S$, then $g'\colon U\to A$, $x+y\mapsto g(x)$ for $x\in M$ and $y\in S$,
is a well defined $Q$-map, $v_g(x)=g'(dx)$ for $x\in\bar U$, so $v_g$ is a $Q$-map, and since $\bar U$ is $Q$-stable, $E(g)$ is a $Q$-map
with $E(g)|_{\bar U}=mv_g$, so $E(g)|_M=dm\,g$ and $E(g)|_S=0$. A datum is a pair of $\varphi^\circ\in\{0,\dots,K-1\}^\nu$ and a datum $D_1$
for the instance $x_1=(Q,M,A,\text{the generators of }M\cap S,\text{their images under }X_0,K,R_K(\Phi_0|_M))$ of (R) with the test
$\mathcal{W}_=$, where $\varphi_0$ has the matrix $\Phi_0=X_0+\sum_l\varphi^\circ_lY_l$. It is accepted if $(w,R_u(\Phi_0))\in\mathcal{W}$
and $D_1$ is accepted for $x_1$. Let $x'(D)=x'(D_1)$ and

$$
\Gamma_D(X,z,z')=\Phi_0+u\,E\bigl(K^{-1}(\Gamma_{D_1}(X,z)-\Phi_0|_M)\bigr)+u\sum_jz'_jZ'_j .
$$

For (i): $f=\Gamma_{D_1}(A_{U'},z)$ is a surjective $Q$-map $M\to A$ that agrees with $h$ on $M\cap S$ and is congruent to $\varphi_0|_M$
modulo $K$, so $g=(f-\varphi_0|_M)/K$ is a $Q$-map that vanishes on $M\cap S$, and $\varphi=\Phi_0+uE(g)+u\sum_jz'_jZ'_j$ satisfies
$\varphi|_M=\varphi_0|_M+Kg=f$, $\varphi|_S=h$, and $\varphi\equiv\varphi_0\pmod u$; so $\varphi(M)=f(M)=A$, $\varphi(s_j)=a_j$, and
$R_u(\varphi)=R_u(\Phi_0)$, and $\varphi$ is a solution. For (ii): a solution $\varphi$ is $X_0+\sum_lx_lY_l$ with $x\in\mathbb{Z}^\nu$; let
$\varphi^\circ_l=x_l\bmod K$, so that $\varphi\equiv\varphi_0\pmod K$ and $R_u(\Phi_0)=R_u(\varphi)$. Then $f=\varphi|_M$ is surjective,
agrees with $h=\varphi_0$ on $M\cap S$, and is congruent to $\varphi_0|_M$ modulo $K$, so it is a solution of $x_1$, which gives $D_1$, an
isomorphism $U_1$ of $x'(D_1)$, and $z$ by (R), and $\varphi'=\varphi_0+uE((f-\varphi_0|_M)/K)$ agrees with $\varphi$ on $M$ and on $S$.
Since $\varphi\equiv\varphi_0\pmod u$ and $\varphi'\equiv\varphi_0\pmod u$, the map $(\varphi-\varphi')/u$ is a $Q$-map $L\to A$ that
vanishes on $U$, which gives $z'$.

(2) A certificate for an instance $x$ is a pair of a datum $D$ and a certificate for the instance $x'(D)$ for the verifier of
{prf:ref}`thm-lattice-isomorphism-np`. The verifier checks $(x,D)\in\mathcal{D}$, computes $x'(D)$, and runs that verifier. If it accepts,
then $x'(D)$ has an isomorphism $U'$, and $\Gamma_D(A_{U'},0)$ is the matrix of a solution of $x$ by (i). Conversely, if $x$ is positive,
(ii) gives a datum $D$ with $|D|\leq q_0(|x|)$ such that $x'(D)$ has an isomorphism; the size of $x'(D)$ is polynomial in $|x|$, since
$x'(D)$ is computed in polynomial time ({prf:ref}`lem-polynomial-time-closure`), so $x'(D)$ has a certificate whose length is polynomial in
$|x|$.
:::

:::{prf:proposition} Surjections with a residue condition
:label: prop-lattice-surjection-np

Let $\mathcal{W}$ be a decision problem in $\mathsf{P}$ whose instances are pairs of a datum and a matrix with integral entries. The problem
whose instances are the tuples $(Q,M,A,u,w)$ of a finite group $Q$, two $Q$-lattices $M$ and $A$ given by matrices, an integer $u\geq1$, and
a datum $w$, and which asks whether there is a surjective $Q$-map $f\colon M\to A$ with $(w,R_u(f))\in\mathcal{W}$, belongs to
$\mathsf{NP}$; this is the problem (S) of {prf:ref}`def-surjection-problems`. In particular, for $\mathcal{W}=\mathcal{W}_=$, the problem
whether there is a surjective $Q$-map $f$ whose matrix is congruent modulo $u$ to a given matrix belongs to $\mathsf{NP}$.
:::

:::{prf:proof}
By {prf:ref}`lem-surjection-parametrisations`(1), the problem (S) has a parametrisation, and by
{prf:ref}`lem-surjection-parametrisations`(2) it belongs to $\mathsf{NP}$.
:::

:::{prf:proposition} Surjections with prescribed values
:label: prop-relative-surjection-np

Let $\mathcal{W}$ be a decision problem in $\mathsf{P}$ whose instances are pairs of a datum and a matrix with integral entries. The problem
whose instances are the tuples $(Q,M,A,s_1,\dots,s_k,a_1,\dots,a_k,u,w)$ of a finite group $Q$, two $Q$-lattices $M$ and $A$ given by
matrices, vectors $s_j\in M$ and $a_j\in A$, an integer $u\geq1$, and a datum $w$, and which asks whether there is a surjective $Q$-map
$f\colon M\to A$ with $f(s_j)=a_j$ for all $j$ and $(w,R_u(f))\in\mathcal{W}$, belongs to $\mathsf{NP}$; this is the problem (R) of
{prf:ref}`def-surjection-problems`.
:::

:::{prf:proof}
By {prf:ref}`lem-surjection-parametrisations`(1), the problem (R) has a parametrisation, and by
{prf:ref}`lem-surjection-parametrisations`(2) it belongs to $\mathsf{NP}$.
:::

:::{prf:proposition} Maps that send a designated sublattice onto the target
:label: prop-designated-generation-np

Let $\mathcal{W}$ be a decision problem in $\mathsf{P}$ whose instances are pairs of a datum and a matrix with integral entries. The problem
whose instances are the tuples $(Q,L,A,x_1,\dots,x_l,s_1,\dots,s_k,a_1,\dots,a_k,u,w)$ of a finite group $Q$, two $Q$-lattices $L$ and $A$
given by matrices, vectors $x_i,s_j\in L$ and $a_j\in A$, an integer $u\geq1$, and a datum $w$, and which asks whether there is a $Q$-map
$\varphi\colon L\to A$ with $\varphi(s_j)=a_j$ for all $j$, $(w,R_u(\varphi))\in\mathcal{W}$, and $\varphi(M)=A$ for the sublattice $M$
generated by the vectors $qx_i$ with $q\in Q$, belongs to $\mathsf{NP}$; this is the problem (G) of {prf:ref}`def-surjection-problems`.
:::

:::{prf:proof}
By {prf:ref}`lem-surjection-parametrisations`(1), the problem (G) has a parametrisation, and by
{prf:ref}`lem-surjection-parametrisations`(2) it belongs to $\mathsf{NP}$.
:::

:::{prf:proposition} Surjections with a polynomial condition
:label: prop-surjection-polynomial-np

Let $\mathcal{W}$ be a decision problem in $\mathsf{P}$ whose instances are pairs of a datum and a matrix with integral entries, and let
$\mathcal{P}$ be one of the problems (S), (R), and (G) of {prf:ref}`def-surjection-problems` for $\mathcal{W}$. Consider the problem
$\mathcal{P}_C$ whose instances are the pairs $(x,C)$ of an instance $x$ of $\mathcal{P}$, whose solutions are matrices of size $r\times
n_x$, and an arithmetic circuit $C$ of length $s$ in $rn_x+k$ variables, for some $k\geq0$, and which asks whether there are a solution $f$
of $x$ and $y\in\mathbb{Z}^k$ with $P_C(A_f,y)\neq0$.

1. The problem $\mathcal{P}_C$ belongs to $\mathsf{NP}$.
1. There is a polynomial $q$ with the following property. Let $(x,C)$ be a positive instance of $\mathcal{P}_C$ of size $b$, and let
   $N_0\neq0$ be an integer. Then there are a solution $f'$ of $x$, a vector $y'\in\mathbb{Z}^k$, and a prime number
   $p\leq2^{q(b+\log_2(|N_0|+1))}$ that divides neither $N_0$ nor the denominators of the constants of $C$, such that the value of $C$
   modulo $p$ at $(A_{f'},y')$ is not $0$.
:::

:::{prf:proof}
Take a parametrisation of $\mathcal{P}$, which exists by {prf:ref}`lem-surjection-parametrisations`(1). For $(x,D)\in\mathcal{D}$ let $C_D$
be the circuit in $n'^2+J+k$ variables that first computes the entries of $\Gamma_D(X,z)$ by gates with the coefficients of $\Gamma_D$ as
constants, and then applies $C$ to them and to $y$; it is computed in polynomial time, its size is polynomial in that of $(x,C)$
({prf:ref}`lem-polynomial-time-closure`), and $P_{C_D}(X,z,y)=P_C(\Gamma_D(X,z),y)$. By (i) and (ii) of the parametrisation, $(x,C)$ is
positive if and only if, for some $D$ with $(x,D)\in\mathcal{D}$, the pair $(x'(D),C_D)$, with the variables $(z,y)$ as the $J+k$ auxiliary
variables, is a positive instance of the problem of {prf:ref}`thm-lattice-isomorphism-polynomial`, and then this holds for some $D$ with
$|D|\leq q_0(|x|)$.

(1) A certificate is a pair of such a $D$ and a certificate for $(x'(D),C_D)$ for the verifier of
{prf:ref}`thm-lattice-isomorphism-polynomial`(1); the verifier checks $(x,D)\in\mathcal{D}$, computes $(x'(D),C_D)$, and runs that verifier.

(2) Choose $D$ as above with $|D|\leq q_0(|x|)$. {prf:ref}`thm-lattice-isomorphism-polynomial`(2) for $(x'(D),C_D)$ and $N_0$ gives an
isomorphism $U'$ of $x'(D)$, a vector $(z',y')\in\mathbb{Z}^{J+k}$, and a prime $p$, bounded by $2$ to a power that is polynomial in
$b+\log_2(|N_0|+1)$, that divides neither $N_0$ nor the denominators of the constants of $C_D$, among them those of $C$ and of $\Gamma_D$,
such that the value of $C_D$ modulo $p$ at $(A_{U'},z',y')$ is not $0$. The matrix $\Gamma_D(A_{U'},z')$ is integral; it is the matrix of a
solution $f'$ by (i), and since $p$ divides no denominator of a coefficient of $\Gamma_D$, the gates that compute $\Gamma_D$ yield modulo
$p$ the residues of the entries of $A_{f'}$. So the value of $C$ modulo $p$ at $(A_{f'},y')$ is the value of $C_D$ modulo $p$ at
$(A_{U'},z',y')$, which is not $0$.
:::

(sec-multiplicity-surplus)=
## Small maps of least index under a surplus of multiplicities

:::{prf:proposition} Surplus multiplicities
:label: prop-multiplicity-surplus

Let $Q$ be a finite group, let $L$ and $A$ be $Q$-lattices, $A$ of rank $r$, let $S$ and $M$ be sublattices of $L$, $M$ of rank $n$, let
$h\colon S\to A$ be a $Q$-map, and let $\varphi_0\colon L\to A$ be a $Q$-map that extends $h$. Let $\varphi_1,\dots,\varphi_k$ be a basis of
the group of the $Q$-maps $L\to A$ that vanish on $S$, let $u\geq1$ and $\epsilon\in\{1,u\}$, and let
$\varphi(z)=\varphi_0+\epsilon\sum_jz_j\varphi_j$ for $z\in\mathbb{Z}^k$; for $\epsilon=1$ these are all $Q$-maps that extend $h$, and for
$\epsilon=u$ those among them that are congruent to $\varphi_0$ modulo $u$. Let $F(z)=F_0+z_1F_1+\dots+z_kF_k\in M_{r,n}(\mathbb{Z})$ be the
matrix of $\varphi(z)|_M$ in bases of $M$ and $A$. Let $T=M\cap\mathbb{Q}(M\cap S)$, let $h_T$ be the restriction of $\varphi_0$ to $T$, let
$B=A\cap\mathbb{Q}h_T(T)$, $N=M/T$, and $D=A/B$. Suppose that every simple $\mathbb{C}Q$-module that occurs in $\mathbb{C}\otimes D$ with a
multiplicity $a\geq1$ occurs in $\mathbb{C}\otimes N$ with multiplicity at least $a+1$; this holds if $D=0$.

1. The $r$-minors of $F(z)$ are not all $0$ and have no common nonconstant factor in $\mathbb{C}[z_1,\dots,z_k]$. Equivalently, the set of
   the $z\in\mathbb{C}^k$ at which $F(z)$ has rank less than $r$ is not $\mathbb{C}^k$ and contains the zero set of no nonconstant
   polynomial; in this sense it has codimension at least $2$.
1. Let $\mu\geq1$ bound the absolute values of the entries of $F_0,\dots,F_k$, and let $P\in\mathbb{Q}[z_1,\dots,z_k,y_1,\dots,y_l]$ be a
   nonzero polynomial of degree at most $D_P$. Then the least finite index $d$ of the subgroups $\varphi(z)(M)$ of $A$, for
   $z\in\mathbb{Z}^k$, exists, it is also the least finite index of those with $P(z,y)\neq0$ for some $y\in\mathbb{Z}^l$, and it is attained
   by $z$ and $y$ with $P(z,y)\neq0$ whose coordinates have absolute value at most $2^{2rn}\beta^{30(r+1)^3}$, where
   $\beta=(r+1)\mu(k+1)(r+D_P+1)$.
:::

:::{prf:proof}
All $\varphi(z)$ agree on $M\cap S$, hence on $T$, since $T/(M\cap S)$ is finite; and $\mathbb{Q}T=M_{\mathbb{Q}}\cap S_{\mathbb{Q}}$. The
groups $T$ and $B$ are saturated $Q$-stable sublattices, so $N$ and $D$ are $Q$-lattices.

*Changes of bases.* If $P_1\in\operatorname{GL}_r(\mathbb{C})$ and $P_2\in\operatorname{GL}_n(\mathbb{C})$ are constant, then the $r$-minors
of $P_1F(z)P_2$ are linear combinations of those of $F(z)$ with constant coefficients, and conversely, by
{prf:ref}`prop-minors-exterior-power`; so the conditions in (1) do not depend on the bases. The same holds for an invertible affine change
of the variables $z$. If the variables are $z=(z',z'')$ and the minors depend only on $z'$, the conditions for $z$ and for $z'$ agree, since
a divisor in $\mathbb{C}[z',z'']$ of a nonzero polynomial in $z'$ lies in $\mathbb{C}[z']$ (compare the degrees in the variables $z''$).

*Reduction to the quotients.* Choose a basis of $M$ that begins with a basis of $T$ and a basis of $A$ that begins with a basis of $B$, of
rank $c$; their remaining vectors map to bases of $N$ and $D$. In these bases $F(z)=\begin{pmatrix}H_T&X(z)\\0&G(z)\end{pmatrix}$, where
$H_T$ is the constant matrix of $h_T\colon T\to B$, of rank $c$, and $G(z)$ is the matrix of the map $N\to D$ induced by $\varphi(z)$. Let
$H_1$ be an invertible $c\times c$ submatrix of $H_T$. For a set $J$ of $r-c$ columns of $G$, the $r$-minor of $F(z)$ with the columns of
$H_1$ and $J$ is $\det H_1$ times the minor of $G(z)$ with the columns $J$. So it suffices to show that the $(r-c)$-minors of $G(z)$ are not
all $0$ and have no common nonconstant factor. If $D=0$, then $r=c$ and the minor $\det H_1$ is a nonzero constant; let $D\neq0$.

*The directions span the equivariant maps.* Let $\mathcal{H}=\operatorname{Hom}_{\mathbb{Q}Q}(N_{\mathbb{Q}},D_{\mathbb{Q}})$. Every
$\theta\in\mathcal{H}$ is induced by a rational combination of the $\varphi_j$: by {prf:ref}`thm-maschke` lift $\theta$ to an equivariant
map $N_{\mathbb{Q}}\to A_{\mathbb{Q}}$ through an equivariant complement of $B_{\mathbb{Q}}$, compose it with $M_{\mathbb{Q}}\to
N_{\mathbb{Q}}$, extend the result by $0$ on $S_{\mathbb{Q}}$, which is possible since it vanishes on $M_{\mathbb{Q}}\cap
S_{\mathbb{Q}}=\mathbb{Q}T$, and extend it from $M_{\mathbb{Q}}+S_{\mathbb{Q}}$ by $0$ on an equivariant complement in $L_{\mathbb{Q}}$; an
integral multiple of the result is an integral combination of the $\varphi_j$. So the matrices $G_j$ of the maps induced by the $\varphi_j$
span the space of matrices of $\mathcal{H}$, and over $\mathbb{C}$ the space of matrices of
$\mathcal{H}_{\mathbb{C}}=\operatorname{Hom}_{\mathbb{C}Q}(\mathbb{C}\otimes N,\mathbb{C}\otimes D)$, which is defined by linear equations
with rational coefficients. Since $G_0$ lies in this space too, after an invertible affine change of the variables and the omission of
variables on which $G$ does not depend, $G$ is the universal family $G(w)=\sum_lw_lG'_l$ for a basis $G'_l$ of $\mathcal{H}_{\mathbb{C}}$.

*The universal family.* By {prf:ref}`thm-maschke`, $\mathbb{C}\otimes N\cong\bigoplus_WW^{b_W}$ and $\mathbb{C}\otimes
D\cong\bigoplus_WW^{a_W}$ over the simple modules $W$, and $\operatorname{End}_{\mathbb{C}Q}(W)=\mathbb{C}$ while
$\operatorname{Hom}_{\mathbb{C}Q}(W,W')=0$ for $W\not\cong W'$ ({prf:ref}`thm-schur` and
{prf:ref}`lem-irreducible-representation-endomorphism-dimension`). In complex bases adapted to these decompositions, and after a permutation
of rows and columns, the matrices of $\mathcal{H}_{\mathbb{C}}$ are the block diagonal matrices with $\dim W$ blocks $X_W$ for each $W$ with
$a_W\geq1$, where the $X_W\in M_{a_W,b_W}(\mathbb{C})$ are arbitrary, and zero columns for the $W$ with $a_W=0$; the entries of the $X_W$
are linear coordinates on $\mathcal{H}_{\mathbb{C}}$. A zero column occurs in no nonzero maximal minor. A maximal minor of a block diagonal
matrix is zero unless it takes from each block as many columns as the block has rows, since otherwise the rows of some block meet fewer
selected columns than there are of them; and then it is the product of the corresponding maximal minors of the blocks. So the nonzero
maximal minors are, up to sign, the products $\prod_W\prod_{\kappa=1}^{\dim W}\Delta_{W,S_{W,\kappa}}$, where $\Delta_{W,S}$ is the minor of
$X_W$ with the column set $S\subseteq\{1,\dots,b_W\}$, $|S|=a_W$, and all choices of the $S_{W,\kappa}$ occur. Since $b_W\geq a_W$, taking
$S=\{1,\dots,a_W\}$ gives a nonzero polynomial. Suppose that an irreducible polynomial $g$ divides all of them; $\mathbb{C}[X]$ is a unique
factorisation domain, so $g$ is prime. A divisor of a polynomial involves only variables that occur in it. With
$S_{W,\kappa}=\{1,\dots,a_W\}$ for all $W,\kappa$ we get $g\mid\Delta_{W_1,S}$ for some $W_1$, so $g$ involves only entries of $X_{W_1}$.
Now change $S_{W_1,\kappa}$ to an arbitrary $S$ for all $\kappa$: $g$ divides no $\Delta_{W,S'}$ with $W\neq W_1$, since these involve
disjoint variables, so $g\mid\Delta_{W_1,S}$, and $g$ involves only entries of $X_{W_1}$ in the columns $S$. Since $b_{W_1}\geq a_{W_1}+1$,
every column is avoided by some $S$ with $a_{W_1}$ elements, so $g$ is constant, a contradiction. This proves (1), and the equivalence is
{prf:ref}`lem-affine-family-minors`.

(2) This is {prf:ref}`thm-gcd-minors-attained`(1) and (2), whose hypothesis is (1).
:::

(sec-lattice-isomorphism-height)=
## Instances whose solutions are long

:::{prf:theorem} Isomorphisms of exponential height
:label: thm-lattice-isomorphism-height

Let $Q=\langle q\rangle$ be cyclic of order $5$, $\zeta=\zeta_5$, $\mathcal{O}=\mathbb{Z}[\zeta]$, and $\varepsilon=\frac12(1+\sqrt5)$. Let
$Q$ act on $\mathcal{O}\cong\mathbb{Z}^4$, with the basis $1,\zeta,\zeta^2,\zeta^3$, by $q\cdot x=\zeta x$. For $m\geq1$ let
$j_m=(3^{m-1}-1)/2$, and let $T_m$ be the matrix of the multiplication by $\varepsilon^{j_m}$ with its entries reduced into
$\{0,\dots,3^m-1\}$. Then the instance $x_m=(Q,4,\rho,\rho,3^m,T_m)$ of the problem of {prf:ref}`thm-lattice-isomorphism-np` is positive and
has size $O(m)$, and the matrix of every isomorphism $f\colon\mathcal{O}\to\mathcal{O}$ of $Q$-lattices with $A_f\equiv T_m\pmod{3^m}$ has
an entry of absolute value at least $\varepsilon^{j_m}/4$, hence an entry with at least $j_m\log_2\varepsilon-2$ binary digits.
:::

:::{prf:proof}
A $Q$-map $f\colon\mathcal{O}\to\mathcal{O}$ commutes with the multiplication by $\zeta$, so $f(\zeta^i)=\zeta^if(1)$ and $f$ is the
multiplication by $w=f(1)\in\mathcal{O}$; it is an isomorphism if and only if $w$ is a unit, that is, $w=\pm\zeta^a\varepsilon^k$ by
{prf:ref}`ex-fifth-cyclotomic-units`(2). The matrix of $f$ is congruent to $T_m$ modulo $3^m$ if and only if
$(w-\varepsilon^{j_m})x\in3^m\mathcal{O}$ for all $x\in\mathcal{O}$, that is, $w\equiv\varepsilon^{j_m}\pmod{3^m\mathcal{O}}$. So
$w=\varepsilon^{j_m}$ shows that $x_m$ is positive. The group, the action, and the dimension are fixed, and $u=3^m$ and the entries of $T_m$
have $O(m)$ digits.

The ring $\mathcal{O}/3\mathcal{O}\cong\mathbb{F}_3[t]/(\Phi_5)$ ({prf:ref}`prop-cyclotomic-field-galois`(2)) is a field: otherwise $\Phi_5$
would have an irreducible factor of degree $j\leq3$ over $\mathbb{F}_3$, whose zeros in $\mathbb{F}_{3^j}$ have order $5$, and $5$ does not
divide $3^j-1\in\{2,8,26\}$. For $0\neq x\in\mathcal{O}$ let $v(x)$ be the largest $j$ with $x\in3^j\mathcal{O}$; since
$\mathcal{O}/3\mathcal{O}$ is a field, $v(xy)=v(x)+v(y)$. From $\varepsilon^2=\varepsilon+1$ we get $\varepsilon^4=3\varepsilon+2\equiv-1$
and $\varepsilon^8=21\varepsilon+13=1+3x_0$ with $x_0=7\varepsilon+4\equiv\varepsilon^2\pmod{3\mathcal{O}}$, so $v(x_0)=0$; and
$\varepsilon^4-1=3\varepsilon+1\notin3\mathcal{O}$. So $\varepsilon$ has the order $8$ in $(\mathcal{O}/3\mathcal{O})^\times$. If $y=1+3^jx\in\mathcal{O}^\times$
with $j\geq1$ and $v(x)=0$, then $y^3-1=3^{j+1}(x+3^jx^2+3^{2j-1}x^3)$ has $v=j+1$, and for $l\geq1$ with $3\nmid l$, $y^l-1=(y-1)(1+y+\dots+y^{l-1})$
with the second factor congruent to $l\not\equiv0$ modulo $3\mathcal{O}$, so $v(y^l-1)=j$ for $l\geq1$, and also for $l\leq-1$, since
$y^l-1=-y^l(y^{-l}-1)$ and $y$ is a unit. By induction on $v_3(l)$, starting from $y=\varepsilon^8$ and $j=1$, we get
$v(\varepsilon^{8l}-1)=1+v_3(l)$ for every integer $l\neq0$.

Let $w=\pm\zeta^a\varepsilon^k$ satisfy $w\equiv\varepsilon^{j_m}\pmod{3^m\mathcal{O}}$. Then $w'=w\varepsilon^{-j_m}\equiv1$, hence
$w'^{10}=\varepsilon^{10(k-j_m)}\equiv1\pmod{3^m\mathcal{O}}$. Modulo $3$ this gives $8\mid10(k-j_m)$, so $k-j_m=4l'$ and $10(k-j_m)=8l$
with $l=5l'$. If $k\neq j_m$, then $1+v_3(l)\geq m$, so $3^{m-1}$ divides $l'$ and $k-j_m$. In every case $k\equiv j_m\pmod{3^{m-1}}$, and
so $|k|\geq j_m$, since the other residues closest to $0$ are $j_m-3^{m-1}=-(3^{m-1}+1)/2$ and $j_m$ itself.

The embeddings of $E=\mathbb{Q}(\zeta)$ map $\varepsilon$ to $\varepsilon$ or to $\frac12(1-\sqrt5)=-\varepsilon^{-1}$, both occur
({prf:ref}`prop-cyclotomic-field-galois`(3) and {prf:ref}`ex-fifth-cyclotomic-units`(1)), and they preserve $|\zeta^a|=1$. So some embedding
$\sigma$ satisfies $|\sigma(w)|=\varepsilon^{|k|}\geq\varepsilon^{j_m}$. The first column of $A_f$ is the coordinate vector of
$w=\sum_{i=0}^3w_i\zeta^i$, and $|\sigma(w)|\leq\sum_i|w_i|\leq4\max_i|w_i|$. So $\max_i|w_i|\geq\varepsilon^{j_m}/4$, and the integer $w_i$
has at least $\log_2|w_i|\geq j_m\log_2\varepsilon-2$ binary digits.
:::

% history

The objects and tools of this page are treated, with their history, on other pages: lattices over finite groups, their extensions, and their
rational components on the page on lattices over finite groups ([](#sec-lattices-over-finite-groups)); the reduction of surjections to
isomorphisms and the decidability of these problems on the page on equivariant surjections ([](#sec-surjections-between-lattices)); and the
cyclotomic fields, circular units, orders, reduced norms, and the prescription of reduced norms and residues on the pages cited in the
proofs.

The results of this page are taken from a preprint of Lupini on epimorphisms onto finitely generated virtually abelian groups
{cite:p}`LupiniEpimorphism2026`, which has not been refereed. There the certificate for the isomorphism of two lattices with a prescribed
residue (Theorem 11.4, p. 42 of {cite}`LupiniEpimorphism2026`), its version with a polynomial condition and a small detecting prime (Theorem
11.6, p. 49 of {cite}`LupiniEpimorphism2026`), the certificates for surjections (Propositions 11.7 to 11.10, pp. 54–55 of
{cite}`LupiniEpimorphism2026`), the criterion by a surplus of multiplicities (Proposition 11.13, p. 60 of {cite}`LupiniEpimorphism2026`),
and the example of isomorphisms of exponential height (Theorem 11.20, p. 68 of {cite}`LupiniEpimorphism2026`) serve to bound the complexity
of the problem whether a finitely presented group maps onto a virtually abelian group; that application is treated on the page on the
complexity of epimorphisms ([](#sec-complexity-of-epimorphisms)).

The preprint only sketches the polynomial bounds for the arithmetic in the centres of the rational group algebra, for their embeddings into
a cyclotomic field, and for the bases of the endomorphism rings of the components; they are written out here as
{prf:ref}`lem-central-coefficients`, {prf:ref}`lem-cyclotomic-arithmetic`, {prf:ref}`lem-centre-embeddings`, {prf:ref}`lem-signature-tests`,
{prf:ref}`lem-endomorphism-orders`, and {prf:ref}`lem-balancing-units`. The proofs given here also differ from those of the preprint in some
steps: the positivity of reduced norms at the ramified real places is tested by signatures of quadratic forms, the certificate lists the
primes that divide the exceptional integers, which the verifier checks by repeated division, instead of their factorisations, and the
polynomial condition is reduced to a statement on products of fields that is proved with words in elementary matrices.

% formalisation-note

Mathlib proves that the ring generated by a primitive root of unity of order $e$ is the ring of integers of a cyclotomic field of level $e$
(`Mathlib/NumberTheory/NumberField/Cyclotomic/Basic.lean`), which is the first claim of {prf:ref}`lem-cyclotomic-arithmetic`(3), and
Dedekind's linear independence of characters (`Mathlib/LinearAlgebra/LinearIndependent/Basic.lean`), which gives
{prf:ref}`lem-exponential-sums` when the sums vanish at all exponents rather than on a finite grid; the invertibility of Vandermonde
matrices, which its proof uses, is in `Mathlib/LinearAlgebra/Vandermonde.lean`. The bounds, the algorithms, the certificates, and lattices
over finite groups are not formalised there.
