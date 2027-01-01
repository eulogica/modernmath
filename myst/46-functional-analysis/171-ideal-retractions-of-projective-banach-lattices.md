(sec-ideal-retractions)=
# Retractions of ideals of projective Banach lattices

In a projective Banach lattice, a closed ideal that is an intersection of kernels of real lattice homomorphisms is either a projection band,
or it contains a copy of the space of null sequences onto which it can be projected by a map that preserves the lattice operations.

For example, the Banach lattice $C([0,1])$ is projective, and the functions $f$ with $f(0)=0$ form a closed ideal that is not a projection
band, since only the function $0$ is disjoint from all of them. The map $f\mapsto(f(2^{-j}))_{j\geq1}$ sends this ideal onto $c_0$. In the
other direction a null sequence $(y_j)$ is mapped to the function $\sum_jy_jb_j$, where $b_1,b_2,\dots$ are continuous functions with values
in $[0,1]$ and disjoint supports, and $b_j(2^{-j})=1$. Both maps preserve the lattice operations and have norm $1$, and the second one
followed by the first one is the identity map of $c_0$. If the norms of lifts from a Banach lattice can only be bounded by a factor
$\lambda>1$, it may be necessary to admit maps of larger norm, and one can ask how large the product of the two norms has to be.

This page contains, as its main results, the theorem that a closed ideal $K$ of an $\infty$-projective Banach lattice has such a retraction
onto $c_0$ if and only if the intersection $H_K$ of the kernels of the real lattice homomorphisms that vanish on $K$ is not a projection
band ({prf:ref}`thm-ideal-retraction-criterion`); the bound $1/(2-\lambda)$ for the infimum of the products of the norms in this case, if
$\lambda<2$ is an admissible factor of the lattice ({prf:ref}`thm-ideal-retraction-bound`); a smaller strict bound if a path of real lattice
homomorphisms that do not vanish on $K$ ends in an isolated ray of homomorphisms that vanish on $K$ ({prf:ref}`thm-open-ray-bound`); and a
description of the kernels of lattice retractions onto $\ell^1$ ({prf:ref}`prop-kernel-ell-one-retraction`).

It also contains the definition and the rules of the character hull $H_K$ ({prf:ref}`def-character-hull` and
{prf:ref}`prop-character-hull-rules`) and of the retraction constants $b_A(K)$ ({prf:ref}`def-ideal-retraction-constant`); the retraction of
$C_0((0,1])$ onto $c_0$ ({prf:ref}`ex-half-open-interval-c0`) and the constants of $\ell^1$-sums ({prf:ref}`lem-retraction-constant-sums`);
paths of characters that leave the annihilator of an ideal ({prf:ref}`def-character-path-constant`), the characters defined by a section of
a free quotient map ({prf:ref}`lem-free-section-characters`), and the construction of a retraction from a path
({prf:ref}`lem-character-path-bound`); a criterion for the projectivity of ideals that are equal to their character hull
({prf:ref}`cor-hull-closed-ideals`), and an ideal for which the criterion fails ({prf:ref}`ex-nonseparated-kernel`); the comparison of the
retraction constants with the projective distortion ({prf:ref}`cor-ideal-retraction-distortion`); the strict bound for discrete and for
scattered families of characters ({prf:ref}`cor-discrete-ray-bound`); and the kernels of the lattice retractions of $\ell^1(C([0,1]))$ onto
$\ell^1$ ({prf:ref}`ex-interval-sum-kernel`).

**Conventions.** Vector spaces are real, and $\mathbb{N}=\{1,2,\dots\}$. The notions of [](#sec-banach-lattices) are used: ideals, disjoint
complements $A^\perp$, and projection bands ({prf:ref}`def-vector-lattice-ideal`), and lattice homomorphisms
({prf:ref}`def-regular-operator`). Lattice homomorphisms between Banach lattices are bounded ({prf:ref}`prop-positive-operators`). For
$n\in\mathbb{N}$ the unit vector $e_n$ is the sequence whose $n$-th term is $1$ and whose other terms are $0$. A *character* of a Banach
lattice $X$ is a nonzero lattice homomorphism $X\to\mathbb{R}$ ({prf:ref}`def-character-ball`); it is a positive functional in $X^*$, and
positive multiples of characters are characters. The norm of a positive functional $\varphi$ is the supremum of the numbers $\varphi(x)$
with $x\in X_+$ and $\|x\|\leq1$ ({prf:ref}`prop-positive-operators`). Lattice quotient maps, $\lambda$-projective, $1^+$-projective, and
$\infty$-projective Banach lattices, and admissible factors are defined in {prf:ref}`def-lattice-quotient-map` and
{prf:ref}`def-projective-banach-lattice`. The free Banach lattice $\mathrm{FBL}(\Gamma)$ over a set $\Gamma$, with the free generators
$d_\gamma$, consists of continuous functions on $\Delta_\Gamma=[-1,1]^\Gamma$ ({prf:ref}`prop-free-lattice-set`). We write $C_0((0,1])$ for
the closed ideal $\{f\in C([0,1]):f(0)=0\}$ of $C([0,1])$, with the maximum norm. Topological notions for subsets of a dual space $X^*$
refer to the weak* topology.

(sec-character-hulls)=
## The character hull of an ideal

:::{prf:definition} Character hull
:label: def-character-hull

Let $K$ be a closed ideal of a Banach lattice $X$. The *character hull* of $K$ in $X$ is

$$
 H_K=\bigcap\{\ker\chi:\chi\text{ is a character of }X\text{ that vanishes on }K\},
$$

with $H_K=X$ if there is no such character.
:::

:::{prf:proposition} Rules for the character hull
:label: prop-character-hull-rules

Let $K$ be a closed ideal of a Banach lattice $X$.

1. $H_K$ is a closed ideal of $X$ with $K\subseteq H_K$. A character of $X$ vanishes on $K$ if and only if it vanishes on $H_K$. The ideal
   $H_K$ is the same for all equivalent lattice norms on $X$.
1. $H_K=K$ if and only if the characters of $X/K$ separate the points of $X/K$.
1. If $X$ is $\infty$-projective and $K$ is a projection band, then $H_K=K$.
1. If $X=C(T)$ for a compact Hausdorff space $T$, then $H_K=K$ for every closed ideal $K$.
:::

:::{prf:proof}
(1) The kernel of a character is an ideal ({prf:ref}`prop-lattice-homomorphisms`), and it is closed, because characters are bounded. The
second statement follows from the definition. The characters are defined by the vector lattice $X$ alone, and equivalent norms have the same
closed sets.

(2) Let $Q\colon X\to X/K$ be the quotient map. By {prf:ref}`prop-characters-ideals-quotients`(2), applied to multiples of norm at most $1$,
the characters of $X$ that vanish on $K$ are the functionals $\psi\circ Q$, where $\psi$ is a character of $X/K$. So $Q(H_K)$ is the
intersection of the kernels of the characters of $X/K$. It is $\{0\}$ if and only if $H_K=K$.

(3) Let $x\in X\setminus K$, and write $x=y+z$ with $y\in K$ and $z\in K^\perp$, where $z\neq0$. By {prf:ref}`prop-free-projective`(3) there
is a character $\chi$ with $\chi(z)\neq0$, so $\chi(|z|)=|\chi(z)|>0$. For $k\in K$ we have $|k|\wedge|z|=0$, hence
$\min\{\chi(|k|),\chi(|z|)\}=0$ and $\chi(k)=0$. So $\chi$ vanishes on $K$, and $\chi(x)=\chi(z)\neq0$. Therefore $x\notin H_K$.

(4) If $g\in K$ and $f\in C(T)$, then $|fg|\leq\|f\|\,|g|$, so $fg\in K$. Hence $K$ is a closed ideal of the ring $C(T)$. By
{prf:ref}`thm-closed-ideals`(1) it consists of all functions in $C(T)$ that vanish on the set $Z$ of the common zeros of $K$. For $p\in Z$
the evaluation at $p$ is a character that vanishes on $K$. So the functions in $H_K$ vanish on $Z$, and hence they belong to $K$.
:::

The hull $H_K$ can be larger than $K$, even if $X$ is a free Banach lattice ({prf:ref}`ex-nonseparated-kernel`).

(sec-retraction-constants)=
## Retractions and their constants

:::{prf:definition} Lattice retractions and retraction constants
:label: def-ideal-retraction-constant

Let $A\neq\{0\}$ and $K$ be Banach lattices. We say that $K$ *retracts onto* $A$ if there are lattice homomorphisms $V\colon A\to K$ and
$W\colon K\to A$ with $WV=\mathrm{id}_A$. Then $W$ is a *lattice retraction* of $K$ onto $A$, and $V$ is a *section* of $W$. The *retraction
constant* $b_A(K)$ of $K$ onto $A$ is the infimum of the numbers $\|V\|\,\|W\|$ over all pairs of lattice homomorphisms $V\colon A\to K$ and
$W\colon K\to A$ with $WV=\mathrm{id}_A$, and $b_A(K)=\infty$ if $K$ does not retract onto $A$.
:::

We have $1\leq b_A(K)\leq\infty$, because $1=\|\mathrm{id}_A\|\leq\|W\|\,\|V\|$. If $V'\colon A'\to A$ and $W'\colon A\to A'$ are lattice
homomorphisms with $W'V'=\mathrm{id}_{A'}$ and $A'\neq\{0\}$, then $W'WVV'=\mathrm{id}_{A'}$, and so $b_{A'}(K)\leq\|V'\|\,\|W'\|\,b_A(K)$.

:::{prf:example} The half-open interval
:label: ex-half-open-interval-c0

There are contractive lattice homomorphisms $P\colon C_0((0,1])\to c_0$ and $Q\colon c_0\to C_0((0,1])$ with $PQ=\mathrm{id}$. For
$j\in\mathbb{N}$ and $t\in[0,1]$ let

$$
 b_j(t)=\max\{0,1-2^{j+2}|t-2^{-j}|\}.
$$

The function $b_j$ is continuous with values in $[0,1]$, it vanishes outside the interval $(\frac342^{-j},\frac542^{-j})$, and
$b_j(2^{-j})=1$. These intervals are pairwise disjoint, since $\frac542^{-j-1}<\frac342^{-j}$, and $b_j(0)=0$. For $y=(y_j)\in c_0$ let
$Qy=\sum_jy_jb_j$. At each point at most one summand is not $0$, so $\bigl\|\sum_{j=m}^ny_jb_j\bigr\|\leq\max_{m\leq j\leq n}|y_j|$, the
series converges uniformly, and $Qy\in C_0((0,1])$ with $\|Qy\|\leq\|y\|$ and $|Qy|=Q|y|$. So $Q$ is a lattice homomorphism
({prf:ref}`prop-lattice-homomorphisms`). For $f\in C_0((0,1])$ let $Pf=(f(2^{-j}))_{j\in\mathbb{N}}$. This sequence converges to $f(0)=0$.
So $P$ is a contractive lattice homomorphism into $c_0$, and $PQ=\mathrm{id}$, because $b_j(2^{-i})=0$ for $i\neq j$. Hence
$b_{c_0}(C_0((0,1]))=1$, and for every Banach lattice $K$

$$
 b_{c_0}(K)\leq b_{C_0((0,1])}(K).
$$ (eq-interval-dominates-sequences)
:::

:::{prf:lemma} Retraction constants of $\ell^1$-sums
:label: lem-retraction-constant-sums

Let $(K_i)_{i\in I}$ be a non-empty family of Banach lattices, and let $A$ be one of the Banach lattices $c_0$ and $C_0((0,1])$. Then

$$
 b_A\Bigl(\Bigl(\bigoplus_{i\in I}K_i\Bigr)_{\ell^1}\Bigr)=\inf_{i\in I}b_A(K_i).
$$
:::

:::{prf:proof}
Let $K$ be the $\ell^1$-sum. For $i\in I$ let $\pi_i\colon K\to K_i$ be the coordinate map and $\iota_i\colon K_i\to K$ the map that puts an
element at the place $i$ and $0$ at the other places. They are contractive lattice homomorphisms with $\pi_i\iota_i=\mathrm{id}$. If $V$ and
$W$ are lattice homomorphisms with $V\colon A\to K_i$, $W\colon K_i\to A$, and $WV=\mathrm{id}_A$, then $(W\pi_i)(\iota_iV)=\mathrm{id}_A$.
This shows $b_A(K)\leq b_A(K_i)$.

*Characters of $K$.* Let $\varphi$ be a character of $K$. If $i\neq k$, $x\in(K_i)_+$, and $y\in(K_k)_+$, then $\iota_ix\wedge\iota_ky=0$,
so $\min\{\varphi(\iota_ix),\varphi(\iota_ky)\}=0$. So there is at most one index $i$ with $\varphi\iota_i\neq0$. Every $x\in K$ is the sum
of the summable family $(\iota_i\pi_ix)_{i\in I}$, and $\varphi$ is continuous. Hence there is exactly one such index $i$, and
$\varphi=\varphi\iota_i\pi_i$. We say that $\varphi$ lives on $K_i$.

Let $V\colon A\to K$ and $W\colon K\to A$ be lattice homomorphisms with $WV=\mathrm{id}_A$. We show that $b_A(K_i)\leq\|V\|\,\|W\|$ for some
$i\in I$.

*The case $A=c_0$.* For $j\in\mathbb{N}$ let $\varphi_j(x)$ be the $j$-th term of $Wx$. Since $\varphi_j(Ve_j)=1$, this is a character of
$K$. Let it live on $K_{i(j)}$. Then

$$
 1=\varphi_j(\iota_{i(j)}\pi_{i(j)}Ve_j)\leq\|W\|\,\|\pi_{i(j)}Ve_j\| .
$$

Let $j_1,\dots,j_m$ be indices for which $i(j_1),\dots,i(j_m)$ are distinct. The element $V(e_{j_1}+\dots+e_{j_m})$ is at least $Ve_{j_k}$
for every $k$, so

$$
 \|V\|\geq\|V(e_{j_1}+\dots+e_{j_m})\|\geq\sum_{k=1}^m\|\pi_{i(j_k)}Ve_{j_k}\|\geq\frac m{\|W\|}.
$$

Therefore the function $j\mapsto i(j)$ has at most $\|V\|\,\|W\|$ values, and there are an $i\in I$ and $j_1<j_2<\cdots$ with $i(j_k)=i$ for
all $k$. For $y\in c_0$ let $V'y=\pi_iV(\sum_ky_ke_{j_k})$, and for $x\in K_i$ let $W'x=(\varphi_{j_k}(\iota_ix))_{k\in\mathbb{N}}$. These
are lattice homomorphisms with $\|V'\|\leq\|V\|$ and $\|W'\|\leq\|W\|$. The $l$-th term of $W'V'y$ is
$\varphi_{j_l}(\iota_i\pi_iV(\sum_ky_ke_{j_k}))=\varphi_{j_l}(V(\sum_ky_ke_{j_k}))=y_l$. So $W'V'=\mathrm{id}$.

*The case $A=C_0((0,1])$.* For $0<u\leq1$ let $\varphi_u(x)=(Wx)(u)$. This is a character of $K$, because there is $f\in A$ with $f(u)=1$,
and $\varphi_u(Vf)=1$. Let $G_i$ be the set of the $u\in(0,1]$ for which $\varphi_u$ lives on $K_i$. Then $G_i=\bigcup_{x\in
K_i}\{u:(W\iota_ix)(u)\neq0\}$ is open in $(0,1]$. The sets $G_i$ are pairwise disjoint and cover $(0,1]$, which is connected
({prf:ref}`thm-connected-subsets-line`). If $G_i\neq\emptyset$, then $G_i$ and the union of the other sets are disjoint open sets with union
$(0,1]$, so $G_i=(0,1]$. Hence there is an $i$ with $\varphi_u\iota_i\pi_i=\varphi_u$ for all $u\in(0,1]$, that is, $W\iota_i\pi_i=W$. The
maps $V'=\pi_iV$ and $W'=W\iota_i$ satisfy $W'V'=W\iota_i\pi_iV=WV=\mathrm{id}_A$, $\|V'\|\leq\|V\|$, and $\|W'\|\leq\|W\|$.
:::

(sec-leaving-paths)=
## Paths that leave the annihilator of an ideal

:::{prf:definition} Paths leaving the annihilator, path constant
:label: def-character-path-constant

Let $K$ be a closed ideal of a Banach lattice $X$. A *path leaving the annihilator of $K$* is a weak* continuous map $\xi\colon[0,1]\to
X^*$, $u\mapsto\xi_u$, such that every $\xi_u$ is a character of $X$, the character $\xi_0$ vanishes on $K$, and $\xi_u$ does not vanish on
$K$ for $0<u\leq1$. For such a path let

$$
 m(\xi)=\frac{\|\xi_0\|}{\limsup_{u\to0}\|\xi_u\|} .
$$

The *path constant* $M_K$ of $K$ is the supremum of the numbers $m(\xi)$ over all paths $\xi$ leaving the annihilator of $K$, and $M_K=0$ if
there are no such paths.

The upper limit is finite, because the function $u\mapsto\xi_u(x)$ is bounded for every $x\in X$ and so the set $\{\xi_u:0\leq u\leq1\}$ is
bounded in $X^*$ ({prf:ref}`thm-uniform-boundedness`). If $\|x\|\leq1$, then
$|\xi_0(x)|=\lim_{u\to0}|\xi_u(x)|\leq\limsup_{u\to0}\|\xi_u\|$. So the upper limit is at least $\|\xi_0\|>0$. Hence $0<m(\xi)\leq1$ and
$0\leq M_K\leq1$.
:::

For $X=C([0,1])$ and $K=C_0((0,1])$, the evaluations $\xi_u(f)=f(u)$ form a path leaving the annihilator of $K$ with $m(\xi)=1$, so $M_K=1$.
The path constant depends on the norm of $X$. It is a measure for the jump of the norms of characters at the annihilator of $K$. The next
lemma describes the characters that are obtained from a section of a free quotient map. They provide the paths in the proofs of the main
theorems.

:::{prf:lemma} Characters defined by a section
:label: lem-free-section-characters

Let $X$ be a Banach lattice, $\Gamma$ a set, $q\colon\mathrm{FBL}(\Gamma)\to X$ a lattice homomorphism such that the elements
$a_\gamma=qd_\gamma$ satisfy $\|a_\gamma\|\leq1$ for all $\gamma\in\Gamma$, and $S\colon X\to\mathrm{FBL}(\Gamma)$ a lattice homomorphism
with $qS=\mathrm{id}_X$ and $\|S\|\leq\lambda$, where $0<\lambda<\infty$. Let $K$ be a closed ideal of $X$. The functions in
$\mathrm{FBL}(\Gamma)$ are extended to the bounded functions $z\colon\Gamma\to\mathbb{R}$ as in {prf:ref}`prop-free-lattice-set`(6), and
$\|z\|_\infty=\sup_\gamma|z(\gamma)|$. For bounded $z$ let

$$
 \psi_z(x)=(Sx)(z)\qquad(x\in X),
$$

and let $U$ be the set of the bounded functions $z$ on $\Gamma$ for which $\psi_z$ does not vanish on $K$. For $\varphi\in X^*$ let
$j\varphi$ be the bounded function $\gamma\mapsto\varphi(a_\gamma)$ on $\Gamma$.

1. For every bounded function $z$ on $\Gamma$ the map $\psi_z\colon X\to\mathbb{R}$ is a lattice homomorphism with
   $\|\psi_z\|\leq\lambda\|z\|_\infty$, and $\psi_{cz}=c\psi_z$ for $c\geq0$. For $x\in X$ and $c>0$ the function $z\mapsto\psi_z(x)$ is
   continuous on $[-c,c]^\Gamma$ with the product topology. If $z_1,\dots,z_m$ are bounded functions on $\Gamma$ and $c>0$ is such that
   $\sum_l|z_l(\gamma)|\leq c$ for all $\gamma\in\Gamma$, then

   $$
    \sum_{l=1}^m|\psi_{z_l}(x)|\leq c\|Sx\|\leq c\lambda\|x\|\qquad(x\in X).
   $$ (eq-section-tuple)
1. Let $\chi\colon X\to\mathbb{R}$ be a lattice homomorphism. Then $\|j\chi\|_\infty\leq\|\chi\|$, $\chi(qf)=f(j\chi)$ for all
   $f\in\mathrm{FBL}(\Gamma)$, and $\psi_{j\chi}=\chi$. So $j\chi\in U$ if and only if $\chi$ does not vanish on $K$.
1. For $c>0$ the set $U\cap[-c,c]^\Gamma$ is open in $[-c,c]^\Gamma$. If $z\in U$ and $c>0$, then $cz\in U$.
1. Let $z_1\in U$, and let $z_0\notin U$ be a bounded function on $\Gamma$. There is a unique point $w\notin U$ on the segment from $z_1$ to
   $z_0$ such that all points of the segment that come before $w$ belong to $U$. We call $w$ the *exit point* of the segment. If
   $\psi_w\neq0$, then there are points $w_n\in U$ on the segment that converge to $w$, for which $\|\psi_{w_n}\|$ converges to a number
   $\varrho>0$ with

   $$
    \|\psi_w\|\leq M_K\varrho .
   $$ (eq-exit-norm)

   In particular $M_K>0$ in this case.
:::

:::{prf:proof}
(1) For $z\in[-c,c]^\Gamma$ we have $f(z)=cf(c^{-1}z)$ for all $f\in\mathrm{FBL}(\Gamma)$. By {prf:ref}`prop-free-lattice-set`, (3) and (5),
the map $f\mapsto f(z)$ is a lattice homomorphism with $|f(z)|\leq\|f\|\,\|z\|_\infty$. So $\psi_z$ is a lattice homomorphism, and
$|\psi_z(x)|\leq\|Sx\|\,\|z\|_\infty\leq\lambda\|x\|\,\|z\|_\infty$. The other statements are part (6) of the same proposition for $f=Sx$.

(2) We have $|\chi(a_\gamma)|\leq\|\chi\|$. The maps $f\mapsto\chi(qf)$ and $f\mapsto f(j\chi)$ are lattice homomorphisms
$\mathrm{FBL}(\Gamma)\to\mathbb{R}$ with the same value $\chi(a_\gamma)$ at $d_\gamma$ for every $\gamma$. By the uniqueness in
{prf:ref}`prop-free-lattice-set`(4) they are equal. For $f=Sx$ we get $\psi_{j\chi}(x)=\chi(qSx)=\chi(x)$.

(3) By (1) the set $U\cap[-c,c]^\Gamma$ is the union of the open sets $\{z:\psi_z(x)\neq0\}$ with $x\in K$. The second statement follows
from $\psi_{cz}=c\psi_z$.

(4) For $s\in[0,1]$ let $z(s)=(1-s)z_1+sz_0$. These points belong to a cube $[-c,c]^\Gamma$, and $s\mapsto z(s)$ is continuous. By (3) the
set of the $s\in[0,1]$ with $z(s)\notin U$ is closed. It contains $1$ and does not contain $0$. Let $\sigma>0$ be its least element. Then
$w=z(\sigma)$ is the only point with the stated properties. Suppose that $\psi_w\neq0$. For $u\in[0,1]$ let $\xi_u=\psi_{z((1-u)\sigma)}$.
By (1) the map $u\mapsto\xi_u$ is weak* continuous. The functional $\xi_0=\psi_w$ is a character that vanishes on $K$, and for $u>0$ the
functional $\xi_u$ is a lattice homomorphism that does not vanish on $K$. So $\xi$ is a path leaving the annihilator of $K$. Let
$\varrho=\limsup_{u\to0}\|\xi_u\|$. Then $\|\psi_w\|/\varrho=m(\xi)\leq M_K$. We choose $u_n\in(0,1]$ with $u_n\to0$ and
$\|\xi_{u_n}\|\to\varrho$, and we put $w_n=z((1-u_n)\sigma)$.
:::

:::{prf:lemma} Retractions along paths
:label: lem-character-path-bound

Let $K$ be a closed ideal of a Banach lattice $X$.

1. If $X$ is $\infty$-projective and $H_K$ is not a projection band of $X$, then $M_K>0$.
1. Suppose that $M_K>0$, let $A$ be one of the Banach lattices $c_0$ and $C_0((0,1])$, and let $\varepsilon>0$. There are lattice
   homomorphisms $V\colon A\to K$ and $W\colon K\to A$ with $WV=\mathrm{id}_A$, $\|V\|\leq1$, and $\|W\|\leq M_K^{-1}+\varepsilon$. In
   particular $b_A(K)\leq M_K^{-1}$.
:::

:::{prf:proof}
(1) *There is $h\in X_+$ such that $[0,h]\cap H_K$ has no greatest element.* Suppose that for every $h\in X_+$ the set $[0,h]\cap H_K$ has a
greatest element $p$. Let $y\in H_K$ with $y\geq0$, and let $u=(h-p)\wedge y$. Then $u\in H_K$ and $0\leq p+u\leq h$, so $p+u\leq p$ and
$u=0$. So $h-p\in H_K^\perp$, and $h\in H_K+H_K^\perp$. Hence $X=H_K+H_K^\perp$, and $H_K$ is a projection band by
{prf:ref}`prop-order-dense-ideals`(5), a contradiction.

We fix such an element $h$. In particular $X\neq\{0\}$. Let $\Gamma=\{a\in X:\|a\|<1\}$, and let $q\colon\mathrm{FBL}(\Gamma)\to X$ be the
lattice homomorphism with $qd_a=a$ for $a\in\Gamma$. By {prf:ref}`prop-free-quotient-open-ball`(2) there is a lattice homomorphism $S\colon
X\to\mathrm{FBL}(\Gamma)$ with $qS=\mathrm{id}_X$. We use the notation $\psi_z$, $U$, and $j\varphi$ of
{prf:ref}`lem-free-section-characters`. Let $g\colon\Delta_\Gamma\to\mathbb{R}$ be the function with $g(t)=(Sh)(t)=\psi_t(h)$ for $t\in
U\cap\Delta_\Gamma$ and $g(t)=0$ for $t\in\Delta_\Gamma\setminus U$. We have $0\notin U$, and for $0<s\leq1$ a point $t\in\Delta_\Gamma$
belongs to $U$ if and only if $st$ does. So $g$ is positively homogeneous.

*The function $g$ is not continuous.* Otherwise $g\in\mathrm{FBL}(\Gamma)$ by {prf:ref}`lem-free-fragments`. Let $y=qg$. From $0\leq g\leq
Sh$ we get $0\leq y\leq qSh=h$. Let $\chi$ be a character of $X$ that vanishes on $K$. To see that $\chi(y)=0$ we can assume that
$\|\chi\|\leq1$. Then $j\chi\in\Delta_\Gamma\setminus U$, and $\chi(y)=g(j\chi)=0$ by {prf:ref}`lem-free-section-characters`(2). So $y\in
H_K$. Let $x\in[0,h]\cap H_K$. If $t\in U\cap\Delta_\Gamma$, then $(Sx)(t)\leq(Sh)(t)=g(t)$. If $t\in\Delta_\Gamma\setminus U$, then
$\psi_t$ is $0$ or a character that vanishes on $K$, and so $(Sx)(t)=\psi_t(x)=0=g(t)$. Hence $Sx\leq g$ and $x=qSx\leq y$. So $y$ is the
greatest element of $[0,h]\cap H_K$, a contradiction.

Let $g$ be discontinuous at $t_*\in\Delta_\Gamma$. Since $U\cap\Delta_\Gamma$ is open in $\Delta_\Gamma$ and $g$ agrees with the continuous
function $Sh$ on this set, we have $t_*\notin U$ and $g(t_*)=0$. If $(Sh)(t_*)$ were $0$, then $0\leq g\leq Sh$ would imply that $g$ is
continuous at $t_*$. So $\psi_{t_*}(h)>0$. There are a finite set $E\subseteq\Gamma$ and $\delta>0$ such that $\psi_t(h)>0$ for all $t$ in
the convex set

$$
 C=\{t\in\Delta_\Gamma:|t(\gamma)-t_*(\gamma)|<\delta\text{ for }\gamma\in E\}.
$$

The set $C$ contains a point $z_1\in U$, because otherwise $g$ would be $0$ on $C$. Let $w$ be the exit point of the segment from $z_1$ to
$t_*$. It belongs to $C$, so $\psi_w(h)>0$, and {prf:ref}`lem-free-section-characters`(4) gives $M_K>0$.

(2) It suffices to prove this for $A=C_0((0,1])$. Indeed, if $V$ and $W$ are the maps for this Banach lattice and $P$ and $Q$ are the
contractive lattice homomorphisms of {prf:ref}`ex-half-open-interval-c0`, then $(PW)(VQ)=PQ=\mathrm{id}$, and $VQ$ and $PW$ have the
required norms.

*The arc.* We choose a path $\xi$ leaving the annihilator of $K$ with $m(\xi)^{-1}<M_K^{-1}+\varepsilon$, and we put
$r=\limsup_{u\to0}\|\xi_u\|$, so $m(\xi)^{-1}=r/\|\xi_0\|$. We then choose $0<\eta<\|\xi_0\|$ with

$$
 c=\frac{r+\eta}{\|\xi_0\|-\eta}\leq\frac1{M_K}+\varepsilon .
$$

There is $v\in X_+$ with $\|v\|\leq1$ and $\xi_0(v)>\|\xi_0\|-\eta$. By the weak* continuity of $\xi$ and the definition of $r$ there is
$\delta\in(0,1]$ with $\xi_u(v)>\|\xi_0\|-\eta$ and $\|\xi_u\|<r+\eta$ for $0<u\leq\delta$. Both inequalities are also true for $u=0$,
because $\|\xi_0\|\leq r$. For $0\leq u\leq1$ let $\zeta_u=\xi_{\delta u}/\xi_{\delta u}(v)$. This is a weak* continuous map into the set of
the characters of $X$ with $\zeta_u(v)=1$ and $\|\zeta_u\|\leq c$. Only $\zeta_0$ vanishes on $K$, so $\zeta_0\neq\zeta_1$. By
{prf:ref}`lem-character-path-retraction`(1) there is an injective weak* continuous map $u\mapsto\rho_u$ of $[0,1]$ into $\{\zeta_u:0\leq
u\leq1\}$ with $\rho_0=\zeta_0$. So $\rho_0$ vanishes on $K$, and $\rho_u$ does not vanish on $K$ for $0<u\leq1$.

*The map $W$.* For $x\in X$ let $(Rx)(u)=\rho_u(x)$. This defines a lattice homomorphism $R\colon X\to C([0,1])$ with $Rv=1$ and $\|R\|\leq
c$. If $x\in K$, then $(Rx)(0)=\rho_0(x)=0$. So $R$ restricts to a lattice homomorphism $W\colon K\to C_0((0,1])$ with $\|W\|\leq c\leq
M_K^{-1}+\varepsilon$.

*The map $V$.* The principal ideal $X_v$ with the norm $\|x\|_v=\min\{s\geq0:|x|\leq sv\}$ is an AM-space with unit $v$
({prf:ref}`prop-principal-ideals`(1)), and $v\neq0$. By {prf:ref}`thm-kakutani-am` there are a compact Hausdorff space $T$ and an isometric
lattice isomorphism $\Phi$ of $C(T)$ onto $(X_v,\|\cdot\|_v)$ with $\Phi1=v$. We have $\|\Phi f\|\leq\|v\|\,\|\Phi f\|_v\leq\|f\|$. Since
$R\Phi1=1$, the same theorem gives a continuous map $\theta\colon[0,1]\to T$ with $R\Phi f=f\circ\theta$, that is,

$$
 \rho_u(\Phi f)=f(\theta(u))\qquad(f\in C(T),\ 0\leq u\leq1).
$$ (eq-arc-evaluations)

The map $\theta$ is injective. Indeed, if $\theta(u)=\theta(u')$, then the characters $\rho_u$ and $\rho_{u'}$ agree on the ideal $X_v$, and
they do not vanish on it. So they are equal by {prf:ref}`prop-character-ball`(4), and $u=u'$. By {prf:ref}`thm-compact-to-hausdorff`(2) the
map $\theta$ is a homeomorphism onto a closed subset of $T$.

Let $L=\{f\in C(T):\Phi f\in K\}$. Since $\Phi\colon C(T)\to X$ is a bounded lattice homomorphism and $K$ is a closed ideal, $L$ is a closed
linear subspace of $C(T)$, and $|f|\leq|g|$ with $g\in L$ implies $f\in L$. So $fg\in L$ for $g\in L$ and $f\in C(T)$, because
$|fg|\leq\|f\|\,|g|$. By {prf:ref}`thm-closed-ideals`(1) we have $L=\{f\in C(T):f=0\text{ on }Z\}$, where $Z$ is the set of the common zeros
of the functions in $L$. By {eq}`eq-arc-evaluations` the point $\theta(0)$ belongs to $Z$. Let $0<u\leq1$. There is $x\in K$ with $x\geq0$
and $\rho_u(x)>0$. The element $x\wedge v$ belongs to $K\cap X_v$, so $x\wedge v=\Phi f$ with $f\in L$, and $f(\theta(u))=\rho_u(x\wedge
v)=\min\{\rho_u(x),1\}>0$. Hence $\theta(u)\notin Z$. So

$$
 \theta([0,1])\cap Z=\{\theta(0)\}.
$$

On the closed set $\theta([0,1])\cup Z$ we define a function $a_0$ by $a_0(\theta(u))=u$ for $0\leq u\leq1$ and $a_0=0$ on $Z$. It is well
defined, and it is continuous on each of the two closed sets, so it is continuous ({prf:ref}`prop-pasting`(2)). By
{prf:ref}`thm-compact-normal` and {prf:ref}`thm-tietze-extension` it has a continuous extension $a\colon T\to[0,1]$. For $f\in C_0((0,1])$
the function $f\circ a$ vanishes on $Z$, because $f(0)=0$. So $f\circ a\in L$, and $Vf=\Phi(f\circ a)$ defines a lattice homomorphism
$V\colon C_0((0,1])\to K$ with $\|Vf\|\leq\|f\circ a\|\leq\|f\|$. By {eq}`eq-arc-evaluations` we have $(WVf)(u)=\rho_u(\Phi(f\circ
a))=f(a(\theta(u)))=f(u)$ for all $u\in[0,1]$.
:::

(sec-ideal-retraction-criterion)=
## The criterion

:::{prf:theorem} Ideals that retract onto $c_0$
:label: thm-ideal-retraction-criterion

Let $K$ be a closed ideal of an $\infty$-projective Banach lattice $X$. The following are equivalent.

1. The character hull $H_K$ is not a projection band of $X$.
1. $K$ retracts onto $c_0$.
1. $K$ retracts onto $C_0((0,1])$.

In this case one can choose the section $V$ of the retraction in (2) and in (3) with $\|V\|\leq1$.
:::

:::{prf:proof}
Suppose (1). Then $M_K>0$ by {prf:ref}`lem-character-path-bound`(1), and part (2) of the lemma gives (2) and (3) with $\|V\|\leq1$. By the
inequality {eq}`eq-interval-dominates-sequences` in {prf:ref}`ex-half-open-interval-c0`, (3) implies (2).

Let $V\colon c_0\to K$ and $W\colon K\to c_0$ be lattice homomorphisms with $WV=\mathrm{id}$, and suppose that $H_K$ is a projection band.
Then $H_K\neq\{0\}$, since $V\neq0$, and $H_K$ is $\infty$-projective ({prf:ref}`prop-projective-ideal`(2)). By
{prf:ref}`prop-free-quotient-open-ball`(2) there are a set $\Gamma$ and lattice homomorphisms $q\colon\mathrm{FBL}(\Gamma)\to H_K$ and
$S\colon H_K\to\mathrm{FBL}(\Gamma)$ with $qS=\mathrm{id}$. The elements $x_n=V(e_1+\dots+e_n)$ belong to $K\subseteq H_K$, they are
positive, and $x_n\leq x_{n+1}$ and $\|x_n\|\leq\|V\|$. So $\{Sx_n:n\in\mathbb{N}\}$ is an upward directed norm bounded set of positive
elements. By {prf:ref}`cor-free-strong-nakano` it has an upper bound $b\in\mathrm{FBL}(\Gamma)$. The element $h=qb\in H_K$ satisfies $h\geq
qSx_n=x_n$ for all $n$.

For $n\in\mathbb{N}$ let $\chi_n(x)$ be the $n$-th term of $Wx$, for $x\in K$. Then $\chi_n\colon K\to\mathbb{R}$ is a lattice homomorphism
with $\|\chi_n\|\leq\|W\|$. By {prf:ref}`lem-character-ideal-extension`(1) it extends to a lattice homomorphism $\widehat{\chi}_n\colon
X\to\mathbb{R}$ with $\|\widehat{\chi}_n\|\leq\|W\|$. We have

$$
 \widehat{\chi}_n(h)\geq\chi_n(x_n)\geq\chi_n(Ve_n)=1 .
$$

By {prf:ref}`thm-banach-alaoglu` and {prf:ref}`prop-compact-cluster-points`(1) the sequence $(\widehat{\chi}_n)$ has a weak* cluster point
$\chi\in X^*$. For every $x\in X$ the pair $(\chi(x),\chi(|x|))$ is a cluster point of the sequence of the pairs
$(\widehat{\chi}_n(x),\widehat{\chi}_n(|x|))$, which belong to the closed set $\{(s,s')\in\mathbb{R}^2:|s|=s'\}$. So $|\chi(x)|=\chi(|x|)$,
and $\chi$ is a lattice homomorphism ({prf:ref}`prop-lattice-homomorphisms`). In the same way $\chi(h)\geq1$, so $\chi$ is a character. If
$x\in K$, then $\widehat{\chi}_n(x)=\chi_n(x)\to0$, since $Wx\in c_0$. So $\chi$ vanishes on $K$, and hence on $H_K$. This contradicts $h\in
H_K$ and $\chi(h)\geq1$. So (2) implies (1).
:::

:::{prf:corollary} Ideals that are equal to their character hull
:label: cor-hull-closed-ideals

Let $X$ be an $\infty$-projective Banach lattice, and let $K$ be a closed ideal of $X$ with $H_K=K$. The following are equivalent.

1. $K$ is a projection band of $X$.
1. $K$ is $\infty$-projective.
1. $K$ is $\infty$-projective for separable Banach lattices.
1. $K$ does not retract onto $c_0$.

If $X$ is $1^+$-projective, then these conditions are also equivalent to the condition that $K$ is $\ell$-closed
({prf:ref}`def-semiprojective-banach-lattice`(2)).
:::

:::{prf:proof}
(1) and (2) are equivalent by {prf:ref}`prop-projective-ideal`(2), and (1) and (4) are equivalent by
{prf:ref}`thm-ideal-retraction-criterion`. (2) implies (3) by definition. Suppose (3). If $K$ retracted onto $c_0$, then $c_0$ would be
$\infty$-projective for separable Banach lattices, by {prf:ref}`lem-projective-retract`. This is not the case
({prf:ref}`cor-sequence-lattices-not-projective`). So (4) holds.

Let $X$ be $1^+$-projective. If $K$ is $\ell$-closed, then (3) holds by {prf:ref}`cor-ell-closed-ideals`(1). If (1) holds, then $K$ is
$1^+$-projective by {prf:ref}`prop-projective-ideal`(2), and so it is $\ell$-closed by {prf:ref}`thm-semiprojective-characterisation`.
:::

If $K$ is separable, the equivalence of (1), (2), and (3) is true without the condition $H_K=K$, by {prf:ref}`prop-projective-ideal`(2) and
{prf:ref}`lem-separable-quotient`(3). The equivalence of (1) and (4) is not, as the following example shows.

:::{prf:example} An ideal with a larger character hull
:label: ex-nonseparated-kernel

The Banach lattice $L^1([0,1])$ is separable ({prf:ref}`prop-separability-classical`(2)). Let $\Gamma$ be a countable dense subset of its
closed unit ball. By {prf:ref}`prop-free-projective`(2) there is a lattice quotient map $q$ of $\mathrm{FBL}(\Gamma)$ onto $L^1([0,1])$. The
Banach lattice $X=\mathrm{FBL}(\Gamma)$ is $1^+$-projective by part (1) of the same proposition, and it is separable
({prf:ref}`prop-free-lattice-truncations`(5)). Let $K=\ker q$, which is a closed ideal of $X$.

A character of $X$ that vanishes on $K$ is of the form $\psi\circ q$, where $\psi$ is a character of $L^1([0,1])$. But $L^1([0,1])$ has no
characters ({prf:ref}`ex-atoms-characters`(4)). So $H_K=X$. This is a projection band of $X$, and by
{prf:ref}`thm-ideal-retraction-criterion` the ideal $K$ does not retract onto $c_0$.

On the other hand $K\neq X=H_K$. So $K$ is not a projection band of $X$ by {prf:ref}`prop-character-hull-rules`(3), and it is not
$\infty$-projective by {prf:ref}`prop-projective-ideal`(1).
:::

(sec-ideal-retraction-bounds)=
## Bounds for the retraction constants

If $\lambda$ is an admissible factor of $X$, then the characters defined by a suitable section of a free quotient map have norm at most
$\lambda$ on the cube. For $\lambda<2$ this gives a lower bound for the path constant.

:::{prf:theorem} Bound for the retraction constants
:label: thm-ideal-retraction-bound

Let $1\leq\lambda<2$ be an admissible factor of a Banach lattice $X$, and let $K$ be a closed ideal of $X$ such that $H_K$ is not a
projection band of $X$. Then $M_K\geq2-\lambda$. Let $A$ be one of the Banach lattices $c_0$ and $C_0((0,1])$. For every $\varepsilon>0$
there are lattice homomorphisms $V\colon A\to K$ and $W\colon K\to A$ with $WV=\mathrm{id}_A$, $\|V\|\leq1$, and

$$
 \|W\|\leq\frac1{2-\lambda}+\varepsilon .
$$

In particular $b_A(K)\leq\dfrac1{2-\lambda}$.
:::

:::{prf:proof}
By {prf:ref}`lem-character-path-bound` it suffices to show that the number $M=M_K$ is at least $2-\lambda$, and we know that $M>0$. Since
$\lambda(2-\lambda)=1-(\lambda-1)^2\leq1$, this is true if $M\geq1/\lambda$. Suppose that $M<1/\lambda$. Then $\lambda M^2<M<1$. We fix
$\eta$ with $0<\eta<M$ and $M-\eta>\lambda M^2$.

*Notation.* Since $H_K$ is not a projection band, $X\neq\{0\}$. Let $\Gamma=\{a\in X:\|a\|<1\}$, and let $q\colon\mathrm{FBL}(\Gamma)\to X$
and $S\colon X\to\mathrm{FBL}(\Gamma)$ be the lattice homomorphisms of {prf:ref}`prop-free-quotient-open-ball`(2), with $qd_a=a$,
$qS=\mathrm{id}_X$, and $\|S\|\leq\lambda$. We use {prf:ref}`lem-free-section-characters` and its notation. For $\varphi\in X^*$ we have
$j\varphi=(\varphi(a))_{a\in\Gamma}$. For $t\in\Delta_\Gamma$ and $E\subseteq\Gamma$ let $t_E$ be the point that agrees with $t$ on $E$ and
is $0$ on $\Gamma\setminus E$.

*A point outside $U$ with finite support.* We choose a path $\xi$ leaving the annihilator of $K$ with $m(\xi)>M-\eta$, and a sequence
$u_n\to0$ in $(0,1]$ such that $\|\xi_{u_n}\|$ converges to $r_0=\limsup_{u\to0}\|\xi_u\|$. Let $\chi=\xi_0/r_0$ and
$\chi_n=\xi_{u_n}/\|\xi_{u_n}\|$. Then $\chi$ is a character that vanishes on $K$ with $M-\eta<\|\chi\|=m(\xi)\leq M$. The characters
$\chi_n$ have norm $1$, they do not vanish on $K$, and they converge weak* to $\chi$. Let $t_0=j\chi$. Then $\|t_0\|_\infty\leq M$ and
$t_0\notin U$, and $j\chi_n\in U\cap\Delta_\Gamma$ converges to $t_0$ in $\Delta_\Gamma$. We choose $v\in X_+$ with $\|v\|\leq1$ and
$\chi(v)>M-\eta$. Since $\psi_{t_0}=\chi$, there are a finite set $E\subseteq\Gamma$ and $\delta_0>0$ such that $\psi_t(v)>M-\eta$ for all
$t$ in the convex set

$$
 C=\{t\in\Delta_\Gamma:|t(a)-t_0(a)|<\delta_0\text{ for }a\in E\}.
$$

The point $(t_0)_E$ belongs to $C$. We claim that it does not belong to $U$. Otherwise let $w$ be the exit point of the segment from
$(t_0)_E$ to $t_0$. All points $z$ of this segment belong to $C$ and satisfy $\|z\|_\infty\leq M$, so $\|\psi_z\|\leq\lambda M$. Since
$\psi_w(v)>M-\eta>0$, part (4) of {prf:ref}`lem-free-section-characters` applies. It gives $\|\psi_w\|\leq M\varrho$ with
$\varrho\leq\lambda M$. So $M-\eta<\|\psi_w\|\leq\lambda M^2$, in contradiction to the choice of $\eta$.

*A segment with finite support.* For large $n$ the point $j\chi_n$ belongs to $C\cap U$. This set is open in $\Delta_\Gamma$, so it contains
a point $t'=(j\chi_n)_{E'}$ with a finite set $E'\subseteq\Gamma$. Let $D=E\cup E'$, and let $w$ be the exit point of the segment from
$t'\in U$ to $(t_0)_E\notin U$. The segment is contained in $C$, so $\psi_w(v)>M-\eta$, and all its points vanish outside $D$. Let $t_n\in
U$ be points of the segment as in {prf:ref}`lem-free-section-characters`(4), so $t_n\to w$ and $r_n=\|\psi_{t_n}\|\to\varrho>0$, and let
$s=\|\psi_w\|$. Then

$$
 M-\eta<s\leq M\varrho .
$$ (eq-norm-jump)

*Two evaluations.* The functionals $\varphi_n=\psi_{t_n}/r_n$ are characters of norm $1$. Let $0<\delta<1-M$ and $\alpha=1-M-\delta$. We
claim that for all sufficiently large $n$

$$
 \alpha|t_n(a)|+|\varphi_n(a)|\leq1\qquad(a\in\Gamma).
$$

If $a\notin D$, then $t_n(a)=0$ and $|\varphi_n(a)|\leq\|a\|<1$. If $a\in D$, then $|t_n(a)|\leq1$, and $|\varphi_n(a)|$ converges to
$|\psi_w(a)|/\varrho\leq s/\varrho\leq M$. So $|\varphi_n(a)|\leq M+\delta$ for all $a$ in the finite set $D$ if $n$ is sufficiently large.
This proves the claim. We apply {eq}`eq-section-tuple` to the two functions $\alpha t_n$ and $j\varphi_n$ with $c=1$. For $x\in X_+$ with
$\|x\|\leq1$ we obtain

$$
 (1+\alpha r_n)\varphi_n(x)=\alpha\psi_{t_n}(x)+\psi_{j\varphi_n}(x)\leq\lambda .
$$

The supremum of the numbers $\varphi_n(x)$ is $\|\varphi_n\|=1$, so $1+\alpha r_n\leq\lambda$. For $n\to\infty$ and then $\delta\to0$ this
gives $1+(1-M)\varrho\leq\lambda$. By {eq}`eq-norm-jump` we have $\varrho>(M-\eta)/M$, hence

$$
 1+(1-M)\frac{M-\eta}M\leq\lambda .
$$

This is true for all sufficiently small $\eta>0$. So $1+(1-M)\leq\lambda$, that is, $M\geq2-\lambda$.
:::

Only the Banach lattice $\{0\}$ has the admissible factor $1$ ({prf:ref}`prop-factor-one`), so the theorem concerns the factors $\lambda$
with $1<\lambda<2$. [](#sec-sharp-ideal-retractions) is about the sharpness of the bounds of this section and of the next one.

:::{prf:corollary} Retraction constants and projective distortion
:label: cor-ideal-retraction-distortion

Let $K$ be a closed ideal of a Banach lattice $X$ such that $H_K$ is not a projection band of $X$, and let $A$ be one of the Banach lattices
$c_0$ and $C_0((0,1])$. Then

$$
 b_A(K)\leq d(X).
$$

In particular, if $X$ is $1^+$-projective, then $b_A(K)=1$.
:::

:::{prf:proof}
We can assume that $d(X)<\infty$. Let $N$ be an equivalent lattice norm on $X$ such that $(X,N)$ is $1^+$-projective, and let $0<a\leq b$ be
such that $a\|x\|\leq N(x)\leq b\|x\|$ for all $x\in X$. The closed ideals, the projection bands, and the character hulls are the same for
both norms ({prf:ref}`prop-character-hull-rules`(1)). Let $1<\lambda<2$ and $\varepsilon>0$. By {prf:ref}`thm-ideal-retraction-bound` for
$(X,N)$ there are lattice homomorphisms $V\colon A\to K$ and $W\colon K\to A$ with $WV=\mathrm{id}_A$, $N(Vf)\leq\|f\|$, and
$\|Wx\|\leq((2-\lambda)^{-1}+\varepsilon)N(x)$. For the original norm we get $\|V\|\leq a^{-1}$ and
$\|W\|\leq((2-\lambda)^{-1}+\varepsilon)b$. So

$$
 b_A(K)\leq\frac ba\Bigl(\frac1{2-\lambda}+\varepsilon\Bigr).
$$

For $\lambda\to1$ and $\varepsilon\to0$ this gives $b_A(K)\leq b/a$. The infimum of these quotients is $d(X)$. If $X$ is $1^+$-projective,
then $d(X)=1$, and $b_A(K)\geq1$ is always true.
:::

So a single ideal $K$ can give a lower bound for the distortion of all equivalent lattice norms with which $X$ is $1^+$-projective.

(sec-open-rays)=
## Isolated rays of characters

The *ray* of a character $\beta$ is the set $\{c\beta:c>0\}$. Let $K$ be a closed ideal of a Banach lattice $X$. If a character $\beta$
vanishes on $K$ and its ray is an open subset of the set of all characters of $X$ that vanish on $K$, with the weak* topology, we call the
ray *isolated for $K$*. For $1<\lambda<2$ let

$$
 D(\lambda)=\frac{\lambda^2}{\lambda-(\lambda-1)^2} .
$$ (eq-ray-constant)

The denominator is positive, since $\lambda-(\lambda-1)^2=1+(\lambda-1)(2-\lambda)>1$. We have

$$
 \lambda<D(\lambda)<\frac1{2-\lambda}\qquad(1<\lambda<2).
$$

The first inequality is true because $\lambda-(\lambda-1)^2<\lambda$, and the second one because
$\lambda-(\lambda-1)^2-\lambda^2(2-\lambda)=(\lambda-1)^3>0$. For $\lambda=\frac32$ the three numbers are $\frac32$, $\frac95$, and $2$.

:::{prf:theorem} The bound for an isolated ray
:label: thm-open-ray-bound

Let $1<\lambda<2$ be an admissible factor of a Banach lattice $X$, and let $K$ be a closed ideal of $X$. Suppose that there is a path $\xi$
leaving the annihilator of $K$ such that the ray of $\xi_0$ is open in the set of the characters of $X$ that vanish on $K$, with the weak*
topology. Then

$$
 M_K>\frac{\lambda-(\lambda-1)^2}{\lambda^2},
$$

and for each of the Banach lattices $A=c_0$ and $A=C_0((0,1])$

$$
 b_A(K)<D(\lambda)=\frac{\lambda^2}{\lambda-(\lambda-1)^2} .
$$
:::

:::{prf:proof}
By {prf:ref}`lem-character-path-bound`(2) it suffices to prove the first inequality. Let $M=M_K$ and $r=\lambda-1\in(0,1)$. Since $\xi$
exists, $M>0$. Since $(\lambda-r^2)/\lambda^2<1/\lambda$, we can assume that $\lambda M<1$. Let $\beta=\xi_0/\|\xi_0\|$, let $R$ be the ray
of $\beta$, and let $v\in X_+$ be an element with $\beta(v)=1$. An element of $R$ is of the form $c\beta$, where $c$ is both its norm and
its value at $v$.

*Step 1: a section with an additional estimate.* Let $\Gamma=\{a\in X:\|a\|<1\}$, $I=\mathbb{N}\times\Gamma$, and $F=\mathrm{FBL}(I)$, and
let $q\colon F\to X$ be the lattice homomorphism with $qd_{(k,a)}=a$. It is contractive ({prf:ref}`prop-free-lattice-set`(4)). For
$N\in\mathbb{N}$ let $P_N\colon F\to F$ be the map of {prf:ref}`prop-free-lattice-truncations` for the subset $\{1,\dots,N\}\times\Gamma$ of
$I$. It is a contractive lattice homomorphism, which maps $d_{(k,a)}$ to itself if $k\leq N$ and to $0$ if $k>N$. So

$$
 \|f\|_*=\|f\|+\sum_{N=1}^\infty2^{-N}\|P_Nf\|
$$

defines a lattice norm on $F$ with $\|f\|\leq\|f\|_*\leq2\|f\|$, and $F$ with this norm is a Banach lattice $F_*$.

The map $q\colon F_*\to X$ is a lattice quotient map. It maps the open unit ball into the open unit ball, because
$\|qf\|\leq\|f\|\leq\|f\|_*$, and $q0=0$. Let $x\in X$ with $0<\|x\|<1$. We choose $c$ with $\|x\|<c<1$ and then $N_0\in\mathbb{N}$ with
$c(1+2^{-N_0})<1$. Let $f=c\,d_{(N_0+1,x/c)}$. Then $qf=x$, $\|f\|=c$, $P_Nf=0$ for $N\leq N_0$, and $P_Nf=f$ for $N>N_0$. So
$\|f\|_*=c(1+2^{-N_0})<1$.

Since $\lambda$ is an admissible factor of $X$, there is a lattice homomorphism $S\colon X\to F_*$ with $qS=\mathrm{id}_X$ and

$$
 \|Sx\|_*\leq\lambda\|x\|\qquad(x\in X).
$$ (eq-section-star-norm)

In particular $\|Sx\|\leq\lambda\|x\|$ for the norm of $F$. We use {prf:ref}`lem-free-section-characters` for the set $I$, the maps $q$ and
$S$, and the norm of $F$, with the notation $\psi_z$, $U$, and $j\varphi$. For $\varphi\in X^*$ we have $j\varphi(k,a)=\varphi(a)$. For a
function $z$ on $I$ and $E\subseteq I$ let $z_E$ be the function that agrees with $z$ on $E$ and is $0$ on $I\setminus E$.

*Step 2: truncations of $j\beta$.* We have $\psi_{j\beta}=\beta$. Let $O\subseteq X^*$ be a weak* open set such that $R$ is the set of the
characters in $O$ that vanish on $K$. By {prf:ref}`lem-free-section-characters`(1) there is for every $c\geq1$ and every $\eta>0$ a set of
the form

$$
 C=\{z\in[-c,c]^I:|z(i)-j\beta(i)|<\delta\text{ for }i\in E\},\qquad E\subseteq I\text{ finite},\ \delta>0,
$$ (eq-cylinder-at-ray)

such that $\psi_z\in O$ and $|\psi_z(v)-1|<\eta$ for all $z\in C$. Let $\eta\leq1-\lambda M$. We claim that then $(j\beta)_E\notin U$.
Suppose that $(j\beta)_E\in U$. Since $\beta$ vanishes on $K$, we have $j\beta\notin U$. Let $w$ be the exit point of the segment from
$(j\beta)_E$ to $j\beta$. This segment is contained in $C$ and in $\Delta_I$. So $\psi_w(v)>1-\eta\geq\lambda M$. In particular $\psi_w$ is
a character in $O$ that vanishes on $K$, so it belongs to $R$, and $\|\psi_w\|=\psi_w(v)>\lambda M$. On the other hand,
$\|\psi_z\|\leq\lambda$ for all points $z$ of the segment, so {eq}`eq-exit-norm` gives $\|\psi_w\|\leq\lambda M$. This is a contradiction.

We apply this with $c=1$ and $\eta=1-\lambda M$. Let $z_*=(j\beta)_E$ for the set $E$ that is obtained. Then $\psi_{z_*}$ vanishes on $K$,
it belongs to $O$, and $\psi_{z_*}(v)>0$. So $\psi_{z_*}=b_*\beta$ with $b_*>0$. Let $N\in\mathbb{N}$ be such that
$E\subseteq\{1,\dots,N\}\times\Gamma$. Then $(P_NSx)(z_*)=(Sx)(z_*)=b_*\beta(x)$, and so $\|P_NSx\|\geq b_*|\beta(x)|$ for all $x\in X$.
With $\kappa=2^{-N}b_*>0$ we get from {eq}`eq-section-star-norm`

$$
 \|Sx\|+\kappa|\beta(x)|\leq\lambda\|x\|\qquad(x\in X).
$$ (eq-ray-penalty)

*Step 3: the number $\alpha$.* Let $\Phi$ be the set of the characters $\varphi$ of $X$ that do not vanish on $K$ and satisfy
$\varphi(v)=1$. For $\varphi\in\Phi$ let

$$
 d_\varphi=\max\{s\geq0:\|s\varphi+M\beta\|\leq1\}.
$$

The maximum exists, because $s\|\varphi\|\leq\|s\varphi+M\beta\|\leq s\|\varphi\|+M$ for $s\geq0$ and $M\leq1$. So $\|s\varphi+M\beta\|>1$
for $s>d_\varphi$, and

$$
 \frac{1-M}{\|\varphi\|}\leq d_\varphi\leq\frac1{\|\varphi\|} .
$$ (eq-norm-slack)

Let $\alpha_0$ be the infimum of the numbers $\sup\{d_\varphi:\varphi\in\Phi\cap O'\}$ over all weak* neighbourhoods $O'$ of $\beta$, and
let $\alpha=\min\{1-M,\alpha_0\}$. For small $u>0$ the characters $\xi_u/\xi_u(v)$ belong to $\Phi$, they converge weak* to
$\xi_0/\xi_0(v)=\beta$ for $u\to0$, and their norms are bounded by some number $\tau$, because the norms $\|\xi_u\|$ are bounded and
$\xi_u(v)\to\xi_0(v)>0$. So $\alpha_0\geq(1-M)/\tau$ by {eq}`eq-norm-slack`, and $\alpha>0$.

*Step 4: a segment with finite support.* Let $c=1+2/\alpha$, and let $0<\eta<\min\{\alpha/2,1-\lambda M\}$. Let $C$, $E$, and $\delta$ be as
in {eq}`eq-cylinder-at-ray` for these numbers; we can assume that $\delta\leq\eta$. By Step 2 the point $z_0=(j\beta)_E$ does not belong to
$U$, and so $\psi_{z_0}=b\beta$ with $b=\psi_{z_0}(v)$ and $|b-1|<\eta$. By the definition of $\alpha$ there is $\varphi\in\Phi$ with
$d_\varphi>\alpha-\eta$ and $|j\varphi(i)-j\beta(i)|<\delta$ for all $i\in E$. By {eq}`eq-norm-slack` we have
$\|\varphi\|\leq1/d_\varphi<1/(\alpha-\eta)<2/\alpha<c$. So $j\varphi\in C$, and $j\varphi\in U$ because $\varphi$ does not vanish on $K$.
Since $U\cap[-c,c]^I$ is open in $[-c,c]^I$, there is a finite set $D$ with $E\subseteq D\subseteq I$ and $(j\varphi)_D\in U$. This point
belongs to $C$. Let $w$ be the exit point of the segment from $(j\varphi)_D$ to $z_0$. The segment is contained in the convex set $C$. So
$\psi_w$ belongs to $O$, it vanishes on $K$, and $\psi_w(v)>1-\eta>0$. Hence $\psi_w=a_\eta\beta$ with $|a_\eta-1|<\eta$. Let $w_n\in U$ be
the points on the segment, and $\varrho$ the limit of $\|\psi_{w_n}\|$, as in {prf:ref}`lem-free-section-characters`(4). We write

$$
 \psi_{w_n}=a_n\nu_n,\qquad a_n=\psi_{w_n}(v),\qquad m_n=\frac1{\|\nu_n\|}=\frac{a_n}{\|\psi_{w_n}\|} .
$$

Then $\nu_n\in\Phi$, $a_n\to a_\eta$, $\nu_n\to\beta$ in the weak* topology, and $m_n\to\mu_\eta=a_\eta/\varrho$. By {eq}`eq-exit-norm` and
since $\varrho\leq\lambda c$, we have

$$
 \frac{1-\eta}{\lambda c}\leq\mu_\eta\leq M .
$$ (eq-exit-ratio)

*Step 5: three evaluations.* Consider the three functions

$$
 (\alpha-\eta)w_n,\qquad m_n\,j\nu_n,\qquad(1-\mu_\eta-\alpha)z_0
$$

on $I$. The coefficients are nonnegative, since $\mu_\eta+\alpha\leq M+(1-M)=1$. Let $\sigma_n(i)$ be the sum of the absolute values of the
three functions at $i=(k,a)\in I$. We claim that $\sigma_n(i)\leq1+2\eta$ for all $i\in I$ if $n$ is sufficiently large.

- Let $i\in E$. Since $w_n\in C$ and $\delta\leq\eta$, we have $|w_n(i)|\leq|\beta(a)|+\eta$. Moreover $m_n|\nu_n(a)|\to\mu_\eta|\beta(a)|$,
  and $|z_0(i)|=|\beta(a)|$. So the upper limit of $\sigma_n(i)$ is at most
  $(\alpha-\eta)(|\beta(a)|+\eta)+\mu_\eta|\beta(a)|+(1-\mu_\eta-\alpha)|\beta(a)|\leq(1-\eta)|\beta(a)|+\alpha\eta\leq1+\eta$.
- Let $i\in D\setminus E$. Then $z_0(i)=0$, and $w_n(i)$ is a multiple of $\varphi(a)$ with a factor in $[0,1]$. So
  $|w_n(i)|\leq|\varphi(a)|=\varphi(|a|)$. Moreover $m_n|\nu_n(a)|\to\mu_\eta|\beta(a)|\leq M\beta(|a|)$. So the upper limit of
  $\sigma_n(i)$ is at most $(\alpha-\eta)\varphi(|a|)+M\beta(|a|)\leq\|d_\varphi\varphi+M\beta\|\,\|a\|\leq1$.
- Let $i\in I\setminus D$. Then $w_n(i)=z_0(i)=0$, and $\sigma_n(i)=m_n|\nu_n(a)|\leq m_n\|\nu_n\|=1$.

Since $D$ is finite, the claim follows. Let $n$ be so large that it holds. By {eq}`eq-section-tuple` and {eq}`eq-ray-penalty` we have for
$x\in X_+$ with $\|x\|\leq1$

$$
 \begin{aligned}
 (\alpha-\eta)\psi_{w_n}(x)+m_n\nu_n(x)+(1-\mu_\eta-\alpha)b\beta(x)&\leq(1+2\eta)\|Sx\|\\
 &\leq(1+2\eta)(\lambda-\kappa\beta(x)),
 \end{aligned}
$$

and therefore

$$
 \bigl(m_n+(\alpha-\eta)a_n\bigr)\nu_n(x)+\bigl((1-\mu_\eta-\alpha)b+\kappa\bigr)\beta(x)\leq(1+2\eta)\lambda .
$$ (eq-three-evaluations)

The numbers $\kappa$, $\alpha$, and $c$ do not depend on $\eta$ and $n$.

*Step 6: the first test.* By {eq}`eq-exit-ratio` there is a sequence of numbers $\eta$ that converges to $0$ and for which $\mu_\eta$
converges to a number $\mu$ with $0<\mu\leq M$. In the following $\eta$ runs through this sequence. We omit the second summand in
{eq}`eq-three-evaluations`, which is nonnegative, and take the supremum over $x$. Since $\|\nu_n\|=1/m_n$, this gives
$1+(\alpha-\eta)a_n/m_n\leq(1+2\eta)\lambda$. For $n\to\infty$ and then $\eta\to0$ we obtain $1+\alpha/\mu\leq\lambda$, that is,

$$
 \alpha\leq r\mu\leq rM .
$$ (eq-alpha-small)

Since $M+rM=\lambda M<1$, we have $rM<1-M$. So $\alpha<1-M$, and hence $\alpha=\alpha_0$.

*Step 7: the second test.* Let $\eta$ be fixed. Since $\nu_n\in\Phi$ converges to $\beta$ and $\alpha=\alpha_0$, we have
$d_{\nu_n}<\alpha+2\eta$ for all sufficiently large $n$. So $\|(\alpha+2\eta)\nu_n+M\beta\|>1$, and there is $x_n\in X_+$ with
$\|x_n\|\leq1$ and

$$
 (\alpha+2\eta)\nu_n(x_n)+M\beta(x_n)>1 .
$$

We insert $x_n$ into {eq}`eq-three-evaluations` and use $\nu_n(x_n)>(1-M\beta(x_n))/(\alpha+2\eta)$. We pass to a subsequence for which
$\beta(x_n)\in[0,1]$ converges for $n\to\infty$, and then to a subsequence of the numbers $\eta$ for which these limits converge to a number
$B\in[0,1]$. Since $m_n\to\mu_\eta\to\mu$, $a_n\to a_\eta\to1$, and $b\to1$, we obtain

$$
 G(B)\leq\lambda,\qquad\text{where}\quad G(s)=\Bigl(1+\frac\mu\alpha\Bigr)(1-Ms)+(1-\mu-\alpha+\kappa)s .
$$

The function $G$ is affine. By {eq}`eq-alpha-small` we have $G(0)=1+\mu/\alpha\geq1+1/r>2>\lambda$. If $G(1)>\lambda$, then $G>\lambda$ on
$[0,1]$, a contradiction. So $G(1)\leq\lambda$. Since $(1+\mu/\alpha)\alpha=\mu+\alpha$, this means that

$$
 \Bigl(1+\frac\mu\alpha\Bigr)(1-M-\alpha)+\kappa=G(1)-1\leq r .
$$

By {eq}`eq-alpha-small` we have $1+\mu/\alpha\geq1+1/r=\lambda/r$ and $1-M-\alpha\geq1-M-rM=1-\lambda M>0$. So $\lambda(1-\lambda
M)/r+\kappa\leq r$, and hence

$$
 M\geq\frac{\lambda-r^2+\kappa r}{\lambda^2}>\frac{\lambda-r^2}{\lambda^2} .
$$
:::

:::{prf:corollary} Discrete and scattered families of characters
:label: cor-discrete-ray-bound

Let $1<\lambda<2$ be an admissible factor of a Banach lattice $X$, and let $K$ be a closed ideal of $X$ such that $H_K$ is not a projection
band of $X$. The conclusions of {prf:ref}`thm-open-ray-bound`, that is, $M_K>(\lambda-(\lambda-1)^2)/\lambda^2$ and $b_A(K)<D(\lambda)$ for
$A=c_0$ and $A=C_0((0,1])$, with $D(\lambda)$ as in {eq}`eq-ray-constant`, are true in each of the following cases.

1. The ray of every character that vanishes on $K$ is open in the set of all characters that vanish on $K$, with the weak* topology. This is
   the case if the characters that vanish on $K$ form only finitely many rays.
1. $K$ is the kernel of a character $\chi$ of $X$. In this case $H_K=K$, and $H_K$ is not a projection band if and only if $\chi$ vanishes
   on all atoms of $X$.
1. $X$ has an order unit, and for some compact Hausdorff space $T$ and some lattice isomorphism $\Phi\colon C(T)\to X$ the set

   $$
    Z=\{t\in T:(\Phi^{-1}x)(t)=0\text{ for all }x\in K\}
   $$

   is scattered. This is the case if $Z$ is countable.
:::

:::{prf:proof}
By {prf:ref}`lem-character-path-bound`(1) we have $M_K>0$. So there is a path leaving the annihilator of $K$.

(1) The first statement follows from {prf:ref}`thm-open-ray-bound`. Let the characters that vanish on $K$ form the pairwise different rays
of $\beta_1,\dots,\beta_m$, and let $1\leq i\leq m$. For $k\neq i$ the functionals $\beta_i$ and $\beta_k$ are not proportional, so the
kernel of $\beta_k$ is not contained in the kernel of $\beta_i$, and there is $x_k\in X$ with $\beta_k(x_k)=0$ and $\beta_i(x_k)\neq0$. The
set $\{\varphi\in X^*:\varphi(x_k)\neq0\text{ for all }k\neq i\}$ is weak* open, it contains the ray of $\beta_i$, and it does not meet the
other rays.

(2) If a character vanishes on $\ker\chi$, it is a positive multiple of $\chi$. So $H_K=K$, and there is only one ray. By
{prf:ref}`prop-characters-atoms` the ideal $\ker\chi$ is a projection band if and only if $\chi$ does not vanish on some atom of $X$.

(3) By {prf:ref}`prop-positive-operators` the maps $\Phi$ and $\Phi^{-1}$ are bounded. So $C(T)$ is $\infty$-projective by
{prf:ref}`lem-projective-retract`, and $T$ is an absolute neighbourhood retract by {prf:ref}`thm-projective-continuous-functions`; we have
$T\neq\emptyset$, since $X\neq\{0\}$. Hence the path components of $T$ are open ({prf:ref}`ex-components-free-lattices`(2)). For $t\in T$
let $\delta_t(x)=(\Phi^{-1}x)(t)$. The map $t\mapsto\delta_t$ is weak* continuous. By {prf:ref}`cor-real-homomorphisms-continuous-functions`
every character of $X$ is of the form $c\delta_t$ for unique $c>0$ and $t\in T$. It vanishes on $K$ if and only if $t\in Z$.

Let $\xi$ be a path leaving the annihilator of $K$, and let $e=\Phi1$. The map $f\mapsto\bigl(u\mapsto\xi_u(\Phi f)/\xi_u(e)\bigr)$ is a
lattice homomorphism $C(T)\to C([0,1])$ that maps the constant function $1$ to $1$. By {prf:ref}`thm-kakutani-am` there is a continuous map
$\theta\colon[0,1]\to T$ with $\xi_u=\xi_u(e)\delta_{\theta(u)}$ for all $u$. So $\theta(0)\in Z$ and $\theta(u)\notin Z$ for $u>0$. Let $G$
be the path component of $T$ that contains $\theta(0)$. Then $Z\cap G\neq\emptyset$ and $G\setminus Z\neq\emptyset$. Since $Z$ is scattered,
there is an isolated point $p$ of $Z\cap G$. Since $G$ is open, $p$ is an isolated point of $Z$. Let $\gamma\colon[0,1]\to G$ be a path from
$p$ to a point of $G\setminus Z$ ({prf:ref}`prop-path-components`(1)), and let $s_0$ be the greatest $s\in[0,1]$ with $\gamma(s)=p$. Then
$s_0<1$. Since $p$ is isolated in $Z$, there is $s_1\in(s_0,1]$ such that $\gamma(s)\notin Z$ for $s_0<s\leq s_1$. So
$u\mapsto\delta_{\gamma(s_0+u(s_1-s_0))}$ is a path leaving the annihilator of $K$ that begins at $\delta_p$.

The ray of $\delta_p$ is open in the set of the characters that vanish on $K$. Indeed, $Z\setminus\{p\}$ is closed in $T$, so there is $f\in
C(T)$ with $f(p)=1$ and $f=0$ on $Z\setminus\{p\}$ ({prf:ref}`thm-compact-normal` and {prf:ref}`thm-urysohn-lemma`). A character $c\delta_t$
with $c>0$ and $t\in Z$ is positive at $\Phi f$ if and only if $t=p$. So {prf:ref}`thm-open-ray-bound` applies. If $Z$ is countable, it is
scattered by {prf:ref}`prop-countable-compact-scattered`(3), since it is a compact subset of $T$.
:::

A Banach lattice $X\neq\{0\}$ with an order unit always admits a lattice isomorphism as in (3), by {prf:ref}`prop-principal-ideals`(1) and
{prf:ref}`thm-kakutani-am`.

(sec-ell-one-kernels)=
## Kernels of retractions onto $\ell^1$

:::{prf:proposition} Kernels of lattice retractions onto $\ell^1$
:label: prop-kernel-ell-one-retraction

Let $X$ be an $\infty$-projective Banach lattice, and let $B\colon X\to\ell^1$ and $J\colon\ell^1\to X$ be lattice homomorphisms with
$BJ=\mathrm{id}$. Let $K=\ker B$, and for $n\in\mathbb{N}$ let $\chi_n(x)$ be the $n$-th term of $Bx$. Let $I$ be the set of the
$n\in\mathbb{N}$ for which there is an atom $a$ of $X$ with $\chi_n(a)\neq0$.

1. The characters of $X$ that vanish on $K$ are the positive multiples of the characters $\chi_n$. The ray of each of them is open in the
   set of these characters, with the weak* topology. We have $H_K=K$.
1. For $n\in I$ there is exactly one atom $a_n$ of $X$ with $\chi_n(a_n)=1$. It satisfies $Ba_n=e_n$ and $\|a_n\|\leq\|J\|$. We have

   $$
    K^\perp=\Bigl\{\sum_{n\in I}s_na_n:s_n\in\mathbb{R},\ \sum_{n\in I}|s_n|<\infty\Bigr\}.
   $$

   So $K$ is order dense in $X$ if and only if $I=\emptyset$. This is the case if $X$ is atomless.
1. The following are equivalent: $K$ is $\infty$-projective; $K$ is a projection band of $X$; $I=\mathbb{N}$.
1. If $I\neq\mathbb{N}$, then $K$ retracts onto $c_0$ and onto $C_0((0,1])$. If moreover $1<\lambda<2$ is an admissible factor of $X$, then
   $b_A(K)<D(\lambda)$ for $A=c_0$ and $A=C_0((0,1])$, where $D(\lambda)=\lambda^2/(\lambda-(\lambda-1)^2)$.
:::

:::{prf:proof}
(1) We have $\chi_n(Je_n)=1$ and $\chi_n(Je_m)=0$ for $m\neq n$. So $\chi_n$ is a character, and it vanishes on $K$. Let $\chi$ be a
character of $X$ that vanishes on $K$. For $x\in X$ we have $B(x-JBx)=0$, so $\chi(x)=(\chi J)(Bx)$. Hence $\chi J$ is a character of
$\ell^1$. By {prf:ref}`ex-atoms-characters`(2) it is of the form $y\mapsto cy_n$ with $c>0$ and $n\in\mathbb{N}$, and $\chi=c\chi_n$. A
character that vanishes on $K$ belongs to the ray of $\chi_n$ if and only if it is positive at $Je_n$. So this ray is open. Finally
$H_K=\bigcap_n\ker\chi_n=K$.

(2) Let $n\in I$. Characters are nonnegative on atoms, so some multiple $a_n$ of an atom satisfies $\chi_n(a_n)=1$. By
{prf:ref}`prop-characters-atoms` it is the only one, $\chi_n$ is the coefficient functional of $a_n$, and $\ker\chi_n=\{a_n\}^\perp$. Since
$K\subseteq\ker\chi_n$, we have $a_n\in K^\perp$. By {prf:ref}`prop-atom-coefficients`(1)

$$
 \chi_n(x)a_n\leq x\qquad(x\in X_+).
$$

For $x=Je_n$ this gives $0\leq a_n\leq Je_n$. So $\|a_n\|\leq\|J\|$ and $0\leq Ba_n\leq e_n$, and since the $n$-th term of $Ba_n$ is $1$, we
get $Ba_n=e_n$.

If $\sum_{n\in I}|s_n|<\infty$, then the series $\sum_{n\in I}s_na_n$ converges absolutely. Its sum belongs to $K^\perp$, which is a closed
subspace ({prf:ref}`prop-bands`(1) and {prf:ref}`prop-lattice-norm`(4)). Conversely, let $x\in K^\perp$ with $x\geq0$. The map $B$ is
injective on $K^\perp$, since $K\cap K^\perp=\{0\}$. Let $n\in\mathbb{N}$ with $\chi_n(x)>0$, and let $w=x\wedge\chi_n(x)Je_n$. Then $w\in
K^\perp$ and $Bw=Bx\wedge\chi_n(x)e_n=\chi_n(x)e_n\neq0$. If $0\leq y\leq w$, then $y\in K^\perp$ and $0\leq By\leq\chi_n(x)e_n$. So
$By=sBw$ for some $s\in[0,1]$, and $y=sw$. Therefore $w$ is an atom with $\chi_n(w)>0$, and $n\in I$. It follows that $Bx=\sum_{n\in
I}\chi_n(x)e_n=B\bigl(\sum_{n\in I}\chi_n(x)a_n\bigr)$, and since $B$ is injective on $K^\perp$, $x=\sum_{n\in I}\chi_n(x)a_n$ with
$\sum_{n\in I}\chi_n(x)\leq\|Bx\|<\infty$. Every element of the ideal $K^\perp$ is the difference of two positive elements of $K^\perp$, so
the formula for $K^\perp$ is proved. By {prf:ref}`prop-order-dense-ideals`(1) the ideal $K$ is order dense if and only if $K^\perp=\{0\}$,
and this is the case if and only if $I=\emptyset$.

(3) By {prf:ref}`prop-projective-ideal`(2) the first two conditions are equivalent. Let $K$ be a projection band, and let $n\in\mathbb{N}$.
We write $Je_n=y+x$ with $y\in K$ and $x\in K^\perp$. Then $\chi_n(x)=\chi_n(Je_n)=1$. By (2) we have $x=\sum_{m\in I}s_ma_m$, and
$Bx=\sum_{m\in I}s_me_m$. So $n\in I$. Conversely, let $I=\mathbb{N}$. For $x\in X$ let $Px=\sum_n\chi_n(x)a_n$, which converges, because
$\sum_n|\chi_n(x)|=\|Bx\|$. Then $Px\in K^\perp$ and $BPx=\sum_n\chi_n(x)e_n=Bx$, so $x-Px\in K$. Hence $X=K+K^\perp$, and $K$ is a
projection band by {prf:ref}`prop-order-dense-ideals`(5).

(4) Let $I\neq\mathbb{N}$. By (1) and (3) the character hull $H_K=K$ is not a projection band. So {prf:ref}`thm-ideal-retraction-criterion`
gives the first statement, and by (1) the second one is {prf:ref}`cor-discrete-ray-bound`(1).
:::

:::{prf:example} A sum of intervals
:label: ex-interval-sum-kernel

Let $Y$ be the $\ell^1$-sum of the Banach lattices $C([0,1])$ over the index set $\mathbb{N}$. The Banach lattice $C([0,1])$ is
$1^+$-projective, by {prf:ref}`lem-cube-retract` for a set $\Gamma$ with one element, and the constant function $1$ is an order unit and
hence a quasi-interior point of its positive cone. So $Y$ is $1^+$-projective by {prf:ref}`thm-ell-one-sums`(1). It is atomless, because
$[0,1]$ has no isolated point ({prf:ref}`prop-atomless-continuous-functions`, (1) and (3)). The formulas

$$
 Bf=(f_n(0))_{n\in\mathbb{N}},\qquad Jy=(y_n1)_{n\in\mathbb{N}}
$$

define contractive lattice homomorphisms $B\colon Y\to\ell^1$ and $J\colon\ell^1\to Y$ with $BJ=\mathrm{id}$. The kernel $K$ of $B$ is the
$\ell^1$-sum of the Banach lattices $C_0((0,1])$. By {prf:ref}`lem-retraction-constant-sums` and {prf:ref}`ex-half-open-interval-c0` we have
$b_A(K)=1$ for $A=c_0$ and $A=C_0((0,1])$.

Let $B'\colon Y\to\ell^1$ be any lattice retraction. By {prf:ref}`prop-kernel-ell-one-retraction`, (2), (3), and (4), the kernel of $B'$ is
order dense in $Y$, it is not $\infty$-projective, and it retracts onto $C_0((0,1])$.
:::

% history

De Pagter and Wickstead introduced projective Banach lattices in a paper of 2015. They proved that a closed ideal $K$ of a Banach lattice is
a projection band if all upward directed norm bounded sets of positive elements of $K$ are bounded above in $K$ (Proposition 12.3, p. 140 of
{cite}`DePagterWickstead2015`), and they asked whether every $\infty$-projective Banach lattice is lattice isomorphic to a $1^+$-projective
one (Question 12.21, p. 142 of {cite}`DePagterWickstead2015`). Avilés, Rodríguez, and Tradacete proved in 2018 that the free Banach lattices
over sets have the strong Nakano property, that is, that upward directed norm bounded sets of positive elements have upper bounds of the
least possible norm (Theorem 4.11, p. 2972 of {cite}`AvilesRodriguezTradacete2018`). This property is used in the proof of
{prf:ref}`thm-ideal-retraction-criterion`, to show that an ideal that retracts onto $c_0$ has a character hull that is not a projection
band.

Paths in sets of characters occur in work of Avilés, Martínez-Cervantes, Rodríguez, and Tradacete of 2022. They proved that the set of the
lattice homomorphisms $X\to\mathbb{R}$ of norm at most $1$ is locally path-connected in the weak* topology if $X$ has the isometric
lattice-lifting property (Proposition 3.11 and Corollary 3.12 of {cite}`AvilesEtAl2022`). The characterisation of the characters whose
kernel is a projection band by atoms, which is used in {prf:ref}`cor-discrete-ray-bound` and in {prf:ref}`prop-kernel-ell-one-retraction`,
is contained in a paper of Bilokopytov, García-Sánchez, de Hevia, Martínez-Cervantes, and Tradacete of 2026 (Proposition 2.2, p. 5 of
{cite}`BilokopytovEtAl2026`).

Kania and Niwiński, in a preprint of 2026 that has not been refereed, used retractions onto $c_0$ as an obstruction to semiprojectivity.
They proved for every $\sigma$-compact, locally compact Hausdorff space $L$ that is not compact that $C_0(L)$ retracts onto $c_0$ with maps
of norm at most $1$ (Proposition 6.4 of {cite}`KaniaNiwinski2026`), and they concluded that $C_0(L)$ is not semiprojective if $L$ is
moreover second countable (Theorem 6.5 of {cite}`KaniaNiwinski2026`). {prf:ref}`ex-half-open-interval-c0` is the case $L=(0,1]$.

The other results of this page are due to Lupini and are contained in two preprints of 2026 that have not been refereed. The first one
characterises the closed ideals that retract onto $c_0$ by their character hull, with the bound $\lambda/(2-\lambda)$ for the constant
$b_{c_0}(K)$ if $\lambda<2$ is an admissible factor (Theorem 7.1 of {cite}`LupiniProjectiveStructure2026`). It also compares this constant
with the projective distortion (Lemma 7.2 of {cite}`LupiniProjectiveStructure2026`), describes the kernels of the lattice retractions onto
$\ell^1$ (Proposition 7.3 of {cite}`LupiniProjectiveStructure2026`), and contains {prf:ref}`ex-nonseparated-kernel` and
{prf:ref}`ex-interval-sum-kernel`. The second one introduces the path constant, treats $c_0$ and $C_0((0,1])$ together, and improves the
bound to $1/(2-\lambda)$ (Lemma 2.2, Theorem 2.3, and Corollary 2.4 of {cite}`LupiniIdealRetractions2026`). It proves the bound for isolated
rays with its consequences for discrete and scattered families and the formula for $\ell^1$-sums (Theorem 3.1, Corollary 9.1, and Lemma 9.2
of {cite}`LupiniIdealRetractions2026`), and it shows that neither $1/(2-\lambda)$ nor $D(\lambda)$ can be replaced by a smaller number
(Theorem 1.1 of {cite}`LupiniIdealRetractions2026`). A third preprint of Lupini of 2026, which has not been refereed either, answers the
question of de Pagter and Wickstead in the negative (Theorem 1.1 of {cite}`LupiniRenormings2026`).

The proofs follow these two preprints with some changes. {prf:ref}`lem-free-section-characters` collects arguments that are used in the
second one several times. {prf:ref}`lem-character-path-bound`(2) is stated here for all Banach lattices, and
{prf:ref}`lem-retraction-constant-sums` for uncountable families too. The statement about $C_0((0,1])$ in
{prf:ref}`prop-kernel-ell-one-retraction`(4) is derived from {prf:ref}`thm-ideal-retraction-criterion`, while the first preprint uses the
path components of the set of characters.
