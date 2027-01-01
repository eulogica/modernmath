(sec-projective-ell-one)=
# Copies of $\ell^1$ in projective Banach lattices

Every projective Banach lattice of infinite dimension contains a copy of the space of absolutely summable sequences. If the lattice has no
order unit, the copy can be chosen as the range of a projection that preserves the lattice operations.

The space $\ell^1$ of the absolutely summable sequences is itself projective, and so is $C([0,1])$. The constant function $1$ is an order
unit of $C([0,1])$, and no lattice homomorphism maps this space onto $\ell^1$. But it contains a closed linear subspace isometric to
$\ell^1$, since it contains every separable Banach space. The free Banach lattice over an infinite set is projective and has no order unit.
A lattice homomorphism maps it onto $\ell^1$, and another one maps it onto the space of the sequences $(g_n)$ in $C([0,1])$ with
$\sum_n\|g_n\|<\infty$. Both have right inverses that are lattice homomorphisms.

This page contains, as its main results, the theorem that an $\infty$-projective Banach lattice without order unit has a lattice
homomorphism onto $\ell^1$ with a right inverse that is a lattice homomorphism, with an estimate of the norms
({prf:ref}`thm-ell-one-retract`); the theorem that every $\infty$-projective Banach lattice of infinite dimension contains $\ell^1$ as a
closed subspace ({prf:ref}`cor-projective-contains-ell-one`); the existence of a complemented copy of $\ell^1$ in every infinite-dimensional
Banach space whose free Banach lattice is $\infty$-projective ({prf:ref}`cor-free-projective-ell-one`); and retractions of atomless
$\infty$-projective Banach lattices without order unit onto the $\ell^1$-sum of a sequence of copies of $C([0,1])$
({prf:ref}`thm-interval-sum-retract`).

It also contains a description of the order units by means of characters ({prf:ref}`lem-order-units-by-characters`); the construction of
disjoint elements on which both theorems rest ({prf:ref}`lem-disjoint-normalised-points`); an example in which the estimate for the
retraction onto $\ell^1$ is sharp ({prf:ref}`ex-ell-one-retract-constant`); retractions onto $C([0,1])$ that come from paths of characters
({prf:ref}`lem-character-path-retraction`); a characterisation of the Banach spaces $E$ for which a lattice homomorphism maps the free
Banach lattice over $E$ onto $\ell^1$ ({prf:ref}`prop-free-quotient-ell-one`); characters that are limits of other characters
({prf:ref}`lem-nonisolated-characters`); and the consequences for the atomic and the atomless part of an $\infty$-projective Banach lattice
({prf:ref}`cor-atom-interval-dichotomy` and {prf:ref}`ex-atom-interval-dichotomy`).

**Conventions.** Vector spaces are real, and $\mathbb{N}=\{1,2,\dots\}$. The notions of [](#sec-banach-lattices) are used. An order unit of
a vector lattice $X$ is an element $u\in X_+$ such that every $x\in X$ satisfies $|x|\leq nu$ for some $n\in\mathbb{N}$
({prf:ref}`def-am-space`); so $0$ is an order unit of the vector lattice $\{0\}$. The spaces $\ell^1$ and $C(K)$ have the coordinatewise and
the pointwise order, and $e_n$ is the $n$th unit vector of $\ell^1$. A lattice isomorphism between Banach lattices is bounded with bounded
inverse ({prf:ref}`prop-positive-operators`). Admissible factors and $\infty$-projective Banach lattices are defined in
{prf:ref}`def-projective-banach-lattice`. A character of $X$ is a nonzero lattice homomorphism $X\to\mathbb{R}$, and $\mathcal{H}_X$ is the
set of the characters $\chi$ of $X$ with $\|\chi\|\leq1$, with the weak* topology ({prf:ref}`def-character-ball`). The free Banach lattice
$\mathrm{FBL}(\Gamma)$ over a set $\Gamma$, with the free generators $d_\gamma$, consists of continuous functions on
$\Delta_\Gamma=[-1,1]^\Gamma$ ({prf:ref}`prop-free-lattice-set`). For $t\in\Delta_\Gamma$ and $D\subseteq\Gamma$ let $t_D$ be the point of
$\Delta_\Gamma$ that agrees with $t$ on $D$ and vanishes on $\Gamma\setminus D$.

Let $A$ and $X$ be Banach lattices, and let $J\colon A\to X$ and $B\colon X\to A$ be lattice homomorphisms with $BJ=\mathrm{id}_A$. We then
say that $B$ is a *lattice retraction* of $X$ onto $A$. In this case $\|a\|\leq\|B\|\,\|Ja\|$ for all $a\in A$. So $J$ is a lattice
isomorphism of $A$ onto the closed vector sublattice $J(A)$ of $X$, and $JB$ is a lattice homomorphism with $(JB)^2=JB$ and with range
$J(A)$.

(sec-ell-one-order-units)=
## Order units and characters

:::{prf:lemma} Order units, images, and characters
:label: lem-order-units-by-characters

Let $X$ be a Banach lattice.

1. Let $T$ be a lattice homomorphism of $X$ onto a Banach lattice $F$. If $u$ is an order unit of $X$, then $Tu$ is an order unit of $F$.
1. Let $(E_n)_{n\in\mathbb{N}}$ be a sequence of Banach lattices different from $\{0\}$. Then
   $\bigl(\bigoplus_{n\in\mathbb{N}}E_n\bigr)_{\ell^1}$ has no order unit. In particular $\ell^1$ has no order unit.
1. Suppose that $X\neq\{0\}$ and that the characters of $X$ separate the points of $X$. An element $h\in X_+$ is an order unit of $X$ if and
   only if

   $$
    \inf\{\chi(h):\chi\text{ is a character of }X\text{ with }\|\chi\|=1\}>0 .
   $$
:::

:::{prf:proof}
(1) Let $y\in F$ and $x\in X$ with $Tx=y$. If $|x|\leq nu$, then $|y|=T|x|\leq nTu$.

(2) Let $w=(w_n)$ be an order unit of $F=\bigl(\bigoplus_nE_n\bigr)_{\ell^1}$. By {prf:ref}`prop-principal-ideals`(2) there is $C>0$ with
$|y|\leq C\|y\|w$ for all $y\in F$. For $n\in\mathbb{N}$ let $z_n\in(E_n)_+$ with $\|z_n\|=1$, and let $y$ have the $n$th coordinate $z_n$
and all other coordinates $0$. We get $z_n\leq Cw_n$, so $\|w_n\|\geq C^{-1}$ for all $n$. This contradicts $\sum_n\|w_n\|<\infty$. The
space $\ell^1$ is the case $E_n=\mathbb{R}$.

(3) Let $h$ be an order unit. By {prf:ref}`prop-principal-ideals`(2) there is $C>0$ with $|x|\leq C\|x\|h$ for all $x\in X$. A character
$\chi$ of norm $1$ satisfies $|\chi(x)|=\chi(|x|)\leq C\|x\|\chi(h)$ for all $x$, hence $1=\|\chi\|\leq C\chi(h)$. So the infimum is at
least $C^{-1}$.

Conversely, let the infimum $\tau$ be positive, let $x\in X$, and let $z=|x|-\tau^{-1}\|x\|h$. For every character $\chi$ of norm $1$ we
have $\chi(z)\leq\|x\|-\tau^{-1}\|x\|\chi(h)\leq0$, hence $\chi(z^+)=\max\{\chi(z),0\}=0$. Since every character is a positive multiple of a
character of norm $1$ and the characters separate the points of $X$, it follows that $z^+=0$, that is, $|x|\leq\tau^{-1}\|x\|h$. So $h$ is
an order unit.
:::

By {prf:ref}`prop-free-projective`(3) the characters of every $\infty$-projective Banach lattice separate its points. So if such a lattice
$X\neq\{0\}$ has no order unit, then for all $h\in X_+$ and $\tau>0$ there is a character $\chi$ of norm $1$ with $\chi(h)<\tau$. The
following constructions choose one character after the other in this way.

(sec-ell-one-retractions)=
## Retractions onto $\ell^1$

:::{prf:lemma} Disjoint elements and normalised points
:label: lem-disjoint-normalised-points

Let $X\neq\{0\}$ be a Banach lattice with an admissible factor $\lambda$, let $\Gamma=\{a\in X:\|a\|<1\}$, let
$q\colon\mathrm{FBL}(\Gamma)\to X$ be the lattice homomorphism with $qd_a=a$ for all $a\in\Gamma$, and let $S\colon
X\to\mathrm{FBL}(\Gamma)$ be a lattice homomorphism with $qS=\mathrm{id}_X$ and $\|S\|\leq\lambda$, which exists by
{prf:ref}`prop-free-quotient-open-ball`(2). For $t\in\Delta_\Gamma$ let

$$
 \psi_t(x)=(Sx)(t)\qquad(x\in X).
$$

1. For every $t\in\Delta_\Gamma$ the map $\psi_t$ is a lattice homomorphism $X\to\mathbb{R}$ with $\|\psi_t\|\leq\lambda$, and for every
   $x\in X$ the function $t\mapsto\psi_t(x)$ is continuous on $\Delta_\Gamma$. If $\chi\colon X\to\mathbb{R}$ is a lattice homomorphism with
   $\|\chi\|\leq1$, then $j\chi=(\chi(a))_{a\in\Gamma}$ is a point of $\Delta_\Gamma$, and $\psi_{j\chi}=\chi$.
1. Let $\delta>0$ be such that $b=1-(3+\lambda)\delta$ is positive, and let $c_n=\bigl(\frac{\delta}{1+\delta}\bigr)^n$ for
   $n\in\mathbb{N}$. Let $(x_n)$ be a sequence in $X_+$ with $\|x_n\|\leq1$, let $\emptyset=D_0\subseteq D_1\subseteq D_2\subseteq\cdots$ be
   finite subsets of $\Gamma$, and let $V_1,V_2,\dots$ be subsets of $\Delta_\Gamma$. Let

   $$
    y_n=\Bigl(x_n-c_n^{-1}\sum_{k\neq n}c_kx_k\Bigr)^+\qquad\text{and}\qquad
    y_n^0=\Bigl(x_n-c_n^{-1}\sum_{k<n}c_kx_k\Bigr)^+ .
   $$

   Suppose that every $n\in\mathbb{N}$ and every $v\in V_n$ satisfy the following conditions:

   1. $v(a)=0$ for $a\in\Gamma\setminus D_n$, and $|v(a)|\leq\|a\|$ for all $a\in\Gamma$;
   1. $|v(a)|\leq2^{-n}(1-\|a\|)$ for all $a\in D_{n-1}$;
   1. $\psi_v(y_n^0)>1-3\delta$.

   Then the elements $y_1,y_2,\dots$ are pairwise disjoint, $0\leq y_n\leq x_n$ for all $n$, and $\psi_v(y_n)>b$ for all $n$ and all $v\in
   V_n$. If $F\subseteq\mathbb{N}$ is finite and $v_n\in V_n$ for $n\in F$, then

   $$
    \sum_{n\in F}|\psi_{v_n}(x)|\leq\lambda\|x\|\qquad(x\in X).
   $$ (eq-sum-of-evaluations)
:::

:::{prf:proof}
(1) By {prf:ref}`prop-free-lattice-set`, (3) and (5), the evaluation at $t$ is a lattice homomorphism of $\mathrm{FBL}(\Gamma)$ into
$\mathbb{R}$ of norm at most $1$, and the elements of $\mathrm{FBL}(\Gamma)$ are continuous functions. This gives the first two assertions.
Let $\|\chi\|\leq1$. Then $|\chi(a)|\leq\|a\|<1$ for $a\in\Gamma$, so $j\chi\in\Delta_\Gamma$. The lattice homomorphisms $f\mapsto\chi(qf)$
and $f\mapsto f(j\chi)$ of $\mathrm{FBL}(\Gamma)$ into $\mathbb{R}$ agree on the free generators, since $\chi(qd_a)=\chi(a)=d_a(j\chi)$. By
the uniqueness in {prf:ref}`prop-free-lattice-set`(4) they are equal. For $f=Sx$ we get $\psi_{j\chi}(x)=\chi(qSx)=\chi(x)$.

(2) We have $\sum_{k>n}c_k=\delta c_n$ for all $n$, since $r=\frac{\delta}{1+\delta}$ satisfies $\frac{r}{1-r}=\delta$. So the series in the
definition of $y_n$ converge, and $r_n=c_n^{-1}\sum_{k>n}c_kx_k$ is an element of $X_+$ with $\|r_n\|\leq\delta$. Let
$s_n=x_n-c_n^{-1}\sum_{k<n}c_kx_k$. Then $y_n^0=s_n^+$ and $y_n=(s_n-r_n)^+$. Since $s_n\leq x_n$ and $x_n\geq0$, we have $0\leq y_n\leq
y_n^0\leq x_n$, and $|y_n^0-y_n|\leq r_n$ by {prf:ref}`prop-vector-lattice-rules`(3). Hence $\|y_n^0-y_n\|\leq\delta$.

Let $k\neq n$. All $x_l$ are positive, so $c_ny_n=\bigl(c_nx_n-\sum_{l\neq n}c_lx_l\bigr)^+\leq(c_nx_n-c_kx_k)^+$, and in the same way
$c_ky_k\leq(c_kx_k-c_nx_n)^+=(c_nx_n-c_kx_k)^-$. The positive and the negative part of an element are disjoint
({prf:ref}`prop-vector-lattice-rules`(1)). So $y_n$ and $y_k$ are disjoint.

For $v\in V_n$ we have $\|\psi_v\|\leq\lambda$ by (1), hence

$$
 \psi_v(y_n)\geq\psi_v(y_n^0)-\lambda\|y_n^0-y_n\|>1-3\delta-\lambda\delta=b .
$$

Let $F$ be finite and $v_n\in V_n$ for $n\in F$. We show that these points form a normalised sequence, that is, $\sum_{n\in F}|v_n(a)|\leq1$
for every $a\in\Gamma$. If $a$ belongs to none of the sets $D_n$ with $n\in F$, then the sum is $0$ by (a). Otherwise let $m$ be the
smallest element of $F$ with $a\in D_m$. For $n\in F$ with $n<m$ we have $v_n(a)=0$. For $n\in F$ with $n>m$ we have $a\in D_m\subseteq
D_{n-1}$, so $|v_n(a)|\leq2^{-n}(1-\|a\|)$ by (b). Hence

$$
 \sum_{n\in F}|v_n(a)|\leq\|a\|+\sum_{n>m}2^{-n}(1-\|a\|)\leq\|a\|+(1-\|a\|)=1 .
$$

By the definition of the norm of $\mathrm{FBL}(\Gamma)$ in {prf:ref}`prop-free-lattice-set` we get $\sum_{n\in
F}|(Sx)(v_n)|\leq\|Sx\|\leq\lambda\|x\|$, which is {eq}`eq-sum-of-evaluations`.
:::

:::{prf:theorem} Retractions onto $\ell^1$
:label: thm-ell-one-retract

1. Let $X$ be an $\infty$-projective Banach lattice without order unit, let $\lambda$ be an admissible factor of $X$, and let
   $\varepsilon>0$. There are lattice homomorphisms

   $$
    J\colon\ell^1\to X\qquad\text{and}\qquad B\colon X\to\ell^1
   $$

   with $BJ=\mathrm{id}_{\ell^1}$, $\|J\|=1$, $\|B\|\leq\lambda+\varepsilon$, and $\|Je_n\|=1$ for all $n\in\mathbb{N}$. The elements $Je_n$
   are positive and pairwise disjoint, we have

   $$
    (\lambda+\varepsilon)^{-1}\|s\|_1\leq\|Js\|\leq\|s\|_1\qquad(s\in\ell^1),
   $$

   and $JB$ is a lattice homomorphism with $(JB)^2=JB$ and $\|JB\|\leq\lambda+\varepsilon$, whose range is the closed vector sublattice
   $J(\ell^1)$ of $X$.
1. No lattice homomorphism maps a Banach lattice with an order unit onto $\ell^1$. So for an $\infty$-projective Banach lattice $X$ there is
   a surjective lattice homomorphism $X\to\ell^1$ if and only if $X$ has no order unit.
:::

:::{prf:proof}
(1) We have $X\neq\{0\}$, because $0$ is an order unit of $\{0\}$. Let $\Gamma$, $q$, $S$, $\psi_t$, and $j\chi$ be as in
{prf:ref}`lem-disjoint-normalised-points`. We choose $\delta>0$ so small that $b=1-(3+\lambda)\delta$ is positive and
$\lambda/b\leq\lambda+\varepsilon$, and we use the numbers $c_n$ and the elements $y_n$ and $y_n^0$ of
{prf:ref}`lem-disjoint-normalised-points`(2).

*The choice of the elements $x_n$ and of the points $v_n$.* Let $D_0=\emptyset$. Let $n\in\mathbb{N}$, and suppose that $D_{n-1}$ and
$x_1,\dots,x_{n-1}$ have been chosen. Let

$$
 h_n=\sum_{a\in D_{n-1}}|a|+\sum_{k<n}c_kx_k,\qquad
 \tau_n=\min\bigl(\{\delta c_n\}\cup\{2^{-n}(1-\|a\|):a\in D_{n-1}\}\bigr)>0 .
$$

The characters of $X$ separate its points ({prf:ref}`prop-free-projective`(3)), and $h_n$ is not an order unit. So by
{prf:ref}`lem-order-units-by-characters`(3) there is a character $f_n$ of $X$ with $\|f_n\|=1$ and $f_n(h_n)<\tau_n$. Since $f_n$ is
positive, this implies

$$
 |f_n(a)|\leq f_n(|a|)\leq2^{-n}(1-\|a\|)\quad(a\in D_{n-1}),\qquad \sum_{k<n}c_kf_n(x_k)\leq\delta c_n .
$$ (eq-small-tests)

Since $\|f_n\|=\sup\{f_n(x):x\in X_+,\ \|x\|=1\}$ ({prf:ref}`prop-positive-operators`), there is $x_n\in X_+$ with $\|x_n\|=1$ and
$f_n(x_n)>1-\delta$. The element $y_n^0$ depends only on $x_1,\dots,x_n$, and by {eq}`eq-small-tests`

$$
 f_n(y_n^0)\geq f_n(x_n)-c_n^{-1}\sum_{k<n}c_kf_n(x_k)>1-2\delta .
$$

By {prf:ref}`lem-disjoint-normalised-points`(1) this means that $(Sy_n^0)(jf_n)>1-2\delta$. The points $(jf_n)_D$, where $D$ runs through
the finite subsets of $\Gamma$ directed by inclusion, converge to $jf_n$ in $\Delta_\Gamma$, and $Sy_n^0$ is continuous. So there is a
finite set $D_n$ with $D_{n-1}\subseteq D_n\subseteq\Gamma$ such that $v_n=(jf_n)_{D_n}$ satisfies
$\psi_{v_n}(y_n^0)=(Sy_n^0)(v_n)>1-3\delta$. This completes the construction.

The sets $V_n=\{v_n\}$ satisfy the conditions (a), (b), and (c) of {prf:ref}`lem-disjoint-normalised-points`(2). Indeed, $v_n$ vanishes
outside $D_n$, and $|v_n(a)|\leq|f_n(a)|\leq\|a\|$ for all $a\in\Gamma$; condition (b) follows from {eq}`eq-small-tests`; and (c) is the
choice of $D_n$. So the lemma applies.

*The maps $J$ and $B$.* Let $g_n=\psi_{v_n}$. By the lemma $g_n(y_n)>b$, so $y_n\neq0$, and $u_n=\|y_n\|^{-1}y_n$ satisfies $g_n(u_n)>b$,
because $\|y_n\|\leq\|x_n\|=1$. The elements $u_n$ are positive, pairwise disjoint, and of norm $1$. For $k\neq n$ we have
$\min\{g_n(u_n),g_n(u_k)\}=g_n(u_n\wedge u_k)=0$, hence $g_n(u_k)=0$.

For $s\in\ell^1$ let $Js=\sum_ns_nu_n$. The series converges absolutely, and $J$ is linear with $\|J\|\leq1$ and $Je_n=u_n$, so $\|J\|=1$.
By {prf:ref}`prop-vector-lattice-rules`(5) we have $\bigl|\sum_{n\leq m}s_nu_n\bigr|=\sum_{n\leq m}|s_n|u_n$ for all $m$. The modulus is
continuous, so $|Js|=J|s|$ for $m\to\infty$, and $J$ is a lattice homomorphism ({prf:ref}`prop-lattice-homomorphisms`).

For $x\in X$ let $Bx=\bigl(g_n(x)/g_n(u_n)\bigr)_{n\in\mathbb{N}}$. By {eq}`eq-sum-of-evaluations` every finite set $F\subseteq\mathbb{N}$
satisfies

$$
 \sum_{n\in F}\frac{|g_n(x)|}{g_n(u_n)}\leq\frac{1}{b}\sum_{n\in F}|\psi_{v_n}(x)|\leq\frac{\lambda}{b}\|x\|\leq(\lambda+\varepsilon)\|x\| .
$$

So $Bx\in\ell^1$ and $\|B\|\leq\lambda+\varepsilon$. Each coordinate of $B$ is a lattice homomorphism, and therefore $B$ is one. We have
$BJe_n=Bu_n=e_n$ for all $n$, hence $BJ=\mathrm{id}_{\ell^1}$ by linearity and continuity. The remaining assertions follow from
$\|s\|_1=\|BJs\|_1\leq(\lambda+\varepsilon)\|Js\|$ and $(JB)^2=J(BJ)B=JB$.

(2) Let $T$ be a lattice homomorphism of a Banach lattice with an order unit onto $\ell^1$. Then $\ell^1$ has an order unit by
{prf:ref}`lem-order-units-by-characters`(1), which contradicts part (2) of the same lemma. The second assertion follows from this and from
(1), because $BJ=\mathrm{id}_{\ell^1}$ implies that $B$ is surjective.
:::

In (1) the elements $Je_n$ form a disjoint sequence that is found together with the homomorphism $B$. {prf:ref}`prop-ell-one-subsequence`
treats the case in which a disjoint sequence is given that a lattice homomorphism maps to the unit vectors of $c_0$.

:::{prf:example} The constant in the theorem
:label: ex-ell-one-retract-constant

In {prf:ref}`thm-ell-one-retract`(1) the bound $\lambda+\varepsilon$ cannot be replaced by a number smaller than $\lambda$. Let $0<a<1$, and
let $X$ be the vector lattice $\ell^1$ with the norm

$$
 \rho(x)=a\|x\|_1+(1-a)\|x\|_\infty .
$$

We have $a\|x\|_1\leq\rho(x)\leq\|x\|_1$, so $X$ is a Banach lattice, and it has no order unit by
{prf:ref}`lem-order-units-by-characters`(2). We show that the admissible factors of $X$ are exactly the numbers $\lambda\geq1/a$, and that

$$
 \|J\|\,\|B\|\geq\frac1a
$$ (eq-retraction-lower-bound)

for all lattice homomorphisms $J\colon\ell^1\to X$ and $B\colon X\to\ell^1$ with $BJ=\mathrm{id}_{\ell^1}$. Here $1/a$ can be any number
greater than $1$.

*The factor $\lambda=1/a$ is admissible.* The restriction of $\rho$ to $c_{00}(\mathbb{N})$ is a normalised absolute norm, and $X$ is the
absolute sum $\bigl(\bigoplus_{i\in\mathbb{N}}\mathbb{R}\bigr)_\rho$ of {prf:ref}`def-absolute-sum`. The Banach lattice $\mathbb{R}$ is
$1^+$-projective ({prf:ref}`cor-ell-one-index-set`), and its positive dual constant is $1$ ({prf:ref}`prop-positive-dual-constant-sums`(1)).
So {prf:ref}`thm-cover-criterion`(2) can be applied, and the index set that is called $J$ there is empty. Let $\mathcal{G}$ be the cover of
$\mathbb{N}$ by the sets $\{i\}$. Its decomposition norm ({prf:ref}`def-cover-decomposition-norm`) is
$H_{\mathcal{G}}(s)=\sum_i\rho(s_ie_i)=\|s\|_1$. With $\varepsilon_i=2^{-i}(\lambda-1)$ we get

$$
 \lambda\rho(s)-H_{\mathcal{G}}(s)=\frac{1-a}{a}\|s\|_\infty=(\lambda-1)\|s\|_\infty\geq\sum_i\varepsilon_is_i
 \qquad(s\in c_{00}(\mathbb{N}),\ s\geq0).
$$

So the criterion is satisfied, and $1/a$ is an admissible factor. Hence so is every larger number.

*The lower bound.* Let $J$ and $B$ be as in {eq}`eq-retraction-lower-bound`, and let $B_n$ be the $n$th coordinate of $B$. It is a lattice
homomorphism $X\to\mathbb{R}$ with $B_n(Je_n)=1$ and $B_n(Je_k)=0$ for $k\neq n$. By {prf:ref}`ex-atoms-characters`(2) there are $b_n>0$ and
$m_n\in\mathbb{N}$ with $B_n(x)=b_nx_{m_n}$ for all $x$. The numbers $m_n$ are pairwise distinct: if $m_n=m_k$, then $B_n$ and $B_k$ are
positive multiples of each other, so $B_k(Je_n)>0$ and $k=n$. Since $\|x\|_\infty\leq\rho(x)$, we have $1=b_n(Je_n)_{m_n}\leq
b_n\rho(Je_n)\leq b_n\|J\|$. For $k\in\mathbb{N}$ let $w=e_{m_1}+\dots+e_{m_k}$. Then

$$
 \|B\|\geq\frac{\|Bw\|_1}{\rho(w)}\geq\frac{b_1+\dots+b_k}{ak+1-a}\geq\frac{1}{\|J\|}\cdot\frac{k}{ak+1-a},
$$

and $k\to\infty$ gives {eq}`eq-retraction-lower-bound`. If a number $\lambda<1/a$ were an admissible factor, then
{prf:ref}`thm-ell-one-retract`(1) with $\varepsilon<1/a-\lambda$ would contradict {eq}`eq-retraction-lower-bound`.

The identity maps $J\colon\ell^1\to X$ and $B\colon X\to\ell^1$ satisfy $\|J\|=1$ and $\|B\|\leq1/a$. So equality holds for them in
{eq}`eq-retraction-lower-bound`.
:::

(sec-character-paths)=
## Paths of characters and retractions onto $C([0,1])$

:::{prf:lemma} Retractions along a path of characters
:label: lem-character-path-retraction

Let $X$ be a Banach lattice, $u\in X_+$, and let $\gamma\colon[0,1]\to X^*$ be a weak* continuous map such that every $\gamma(\theta)$ is a
lattice homomorphism $X\to\mathbb{R}$ with $\gamma(\theta)(u)=1$. Suppose that $\gamma(0)\neq\gamma(1)$.

1. There is an injective weak* continuous map $s\mapsto\varphi_s$ of $[0,1]$ into the set $\gamma([0,1])$ with $\varphi_0=\gamma(0)$ and
   $\varphi_1=\gamma(1)$.
1. For every map as in (1), $(Rx)(s)=\varphi_s(x)$ defines a lattice homomorphism $R\colon X\to C([0,1])$ with $Ru=1$ and
   $\|R\|=\sup_s\|\varphi_s\|$. There is a lattice homomorphism $T\colon C([0,1])\to X$ with

   $$
    RT=\mathrm{id}_{C([0,1])},\qquad T1=u,\qquad |Tg|\leq\|g\|u\quad(g\in C([0,1])).
   $$

   In particular $\|T\|=\|u\|$, and the range of $T$ is contained in the principal ideal $X_u$.
:::

:::{prf:proof}
(1) The space $X^*$ with the weak* topology is a Hausdorff space. By {prf:ref}`thm-arc-theorem` the set $\gamma([0,1])$ contains an arc from
$\gamma(0)$ to $\gamma(1)$. A homeomorphism of $[0,1]$ onto it that maps $0$ to $\gamma(0)$ and $1$ to $\gamma(1)$ has the stated
properties.

(2) For $x\in X$ the function $s\mapsto\varphi_s(x)$ is continuous, and the lattice operations of $C([0,1])$ are pointwise. So $R$ is a
lattice homomorphism with $Ru=1$, and it is bounded by {prf:ref}`prop-positive-operators`. Its norm is the supremum of the numbers
$|\varphi_s(x)|$ with $0\leq s\leq1$ and $\|x\|\leq1$, which is $\sup_s\|\varphi_s\|$.

We have $u\neq0$. The principal ideal $X_u$ with the norm $\|x\|_u=\min\{t\geq0:|x|\leq tu\}$ is an AM-space with unit $u$
({prf:ref}`prop-principal-ideals`(1)). By {prf:ref}`thm-kakutani-am` there are a compact Hausdorff space $L$ and an isometric lattice
isomorphism $\Phi$ of $C(L)$ onto $(X_u,\|\cdot\|_u)$ with $\Phi1=u$. The map $R\Phi\colon C(L)\to C([0,1])$ is a lattice homomorphism with
$R\Phi1=1$. By the same theorem there is a continuous map $\omega\colon[0,1]\to L$ with $R\Phi g=g\circ\omega$ for all $g\in C(L)$, that is,

$$
 \varphi_s(\Phi g)=g(\omega(s))\qquad(g\in C(L),\ 0\leq s\leq1).
$$

The map $\omega$ is injective. Indeed, if $\omega(s)=\omega(s')$, then $\varphi_s$ and $\varphi_{s'}$ agree on the ideal $X_u$. They do not
vanish on it, because $\varphi_s(u)=1$. By {prf:ref}`lem-character-ideal-extension`(2) a nonzero real lattice homomorphism on an ideal has
at most one extension to a lattice homomorphism $X\to\mathbb{R}$. So $\varphi_s=\varphi_{s'}$, and $s=s'$.

By {prf:ref}`thm-compact-to-hausdorff`(2) the map $\omega$ is a homeomorphism of $[0,1]$ onto the closed subset $\omega([0,1])$ of $L$. The
space $L$ is normal ({prf:ref}`thm-compact-normal`). By {prf:ref}`thm-tietze-extension` the inverse of this homeomorphism has an extension
to a continuous map $r\colon L\to[0,1]$, so $r(\omega(s))=s$ for all $s\in[0,1]$. Let $Tg=\Phi(g\circ r)$ for $g\in C([0,1])$. This is a
lattice homomorphism into $X$ with $T1=\Phi1=u$ and

$$
 RTg=(g\circ r)\circ\omega=g .
$$

Moreover $\|Tg\|_u=\|g\circ r\|\leq\|g\|$, hence $|Tg|\leq\|g\|u$. So $\|Tg\|\leq\|g\|\,\|u\|$, and $T1=u$ shows that $\|T\|=\|u\|$.
:::

:::{prf:corollary} Subspaces isomorphic to $\ell^1$
:label: cor-projective-contains-ell-one

Let $X$ be an $\infty$-projective Banach lattice of infinite dimension.

1. If $X$ has no order unit, there are lattice homomorphisms $J\colon\ell^1\to X$ and $B\colon X\to\ell^1$ with $BJ=\mathrm{id}_{\ell^1}$.
1. If $X$ has an order unit, there are lattice homomorphisms $T\colon C([0,1])\to X$ and $R\colon X\to C([0,1])$ with
   $RT=\mathrm{id}_{C([0,1])}$.

In both cases $X$ has a closed linear subspace that is isomorphic to $\ell^1$.
:::

:::{prf:proof}
(1) is contained in {prf:ref}`thm-ell-one-retract`(1), and $J(\ell^1)$ is a closed subspace of $X$ that is isomorphic to $\ell^1$.

(2) By {prf:ref}`prop-projective-order-unit` there are a compact Hausdorff space $K$ that is an absolute neighbourhood retract and a lattice
isomorphism $V$ of $X$ onto $C(K)$. Since $X$ has infinite dimension, $K$ is infinite. By {prf:ref}`ex-components-free-lattices`(2) the
space $K$ has only finitely many path components. So one of them has two distinct points $k_0$ and $k_1$, and there is a continuous map
$\kappa\colon[0,1]\to K$ with $\kappa(0)=k_0$ and $\kappa(1)=k_1$. For $k\in K$ let $\delta_k(f)=f(k)$. The map
$\theta\mapsto\delta_{\kappa(\theta)}$ of $[0,1]$ into $C(K)^*$ is weak* continuous, its values are lattice homomorphisms
$C(K)\to\mathbb{R}$ with the value $1$ at the constant function $1$, and $\delta_{k_0}\neq\delta_{k_1}$ by the uniqueness of the point in
{prf:ref}`cor-real-homomorphisms-continuous-functions`. By {prf:ref}`lem-character-path-retraction`, applied to $C(K)$ and the constant
function $1$, there are lattice homomorphisms $R_0\colon C(K)\to C([0,1])$ and $T_0\colon C([0,1])\to C(K)$ with $R_0T_0=\mathrm{id}$. The
maps $R=R_0V$ and $T=V^{-1}T_0$ have the stated property.

The map $T$ is an isomorphism of $C([0,1])$ onto a closed subspace of $X$. By {prf:ref}`thm-banach-mazur-universal` the separable space
$\ell^1$ is isometrically isomorphic to a closed subspace of $C([0,1])$, and $T$ maps this subspace onto a closed subspace of $X$ that is
isomorphic to $\ell^1$.
:::

By {prf:ref}`thm-ell-one-retract`(2) the cases (1) and (2) are also distinguished by the existence of a surjective lattice homomorphism
$X\to\ell^1$. In case (2) the projective distortion $d(X)$ of {prf:ref}`def-projective-distortion` is finite
({prf:ref}`prop-projective-order-unit`). So the $\infty$-projective Banach lattices that are not lattice isomorphic to a $1^+$-projective
one belong to case (1), and each of them has a lattice retraction onto $\ell^1$. [](#sec-renormings-projectivity) contains examples.

(sec-ell-one-free-lattices)=
## Free Banach lattices over Banach spaces

The free Banach lattice $\mathrm{FBL}[E]$ over a Banach space $E$ is that of {prf:ref}`def-free-banach-lattice`, and
$\delta_x\in\mathrm{FBL}[E]$ is the image of $x\in E$ under the canonical map.

:::{prf:proposition} Lattice homomorphisms onto $\ell^1$
:label: prop-free-quotient-ell-one

Let $Y=\bigl(\bigoplus_{n\in\mathbb{N}}C([0,1])\bigr)_{\ell^1}$. For a real Banach space $E$ the following are equivalent.

1. $E$ has a closed subspace that is isomorphic to $\ell^1$ and complemented in $E$.
1. There is a surjective lattice homomorphism $\mathrm{FBL}[E]\to\ell^1$.
1. There are lattice homomorphisms $J\colon\ell^1\to\mathrm{FBL}[E]$ and $B\colon\mathrm{FBL}[E]\to\ell^1$ with $BJ=\mathrm{id}_{\ell^1}$.
1. There are lattice homomorphisms $J\colon Y\to\mathrm{FBL}[E]$ and $B\colon\mathrm{FBL}[E]\to Y$ with $BJ=\mathrm{id}_Y$.
:::

:::{prf:proof}
By {prf:ref}`def-free-banach-lattice`, applied to a multiple of the map, every bounded linear map $R$ of a Banach space $G$ into a Banach
lattice $F$ has the form $Rx=\widehat{R}\delta_x$ with a unique lattice homomorphism $\widehat{R}\colon\mathrm{FBL}[G]\to F$.

(1)$\Rightarrow$(4). By {prf:ref}`prop-complemented-projections` there is a bounded projection of $E$ onto a subspace isomorphic to
$\ell^1$. We compose it with an isomorphism of this subspace onto $\ell^1$ and get bounded linear maps $T\colon E\to\ell^1$ and
$V\colon\ell^1\to E$ with $TV=\mathrm{id}_{\ell^1}$. Let $\overline{T}\colon\mathrm{FBL}[E]\to\mathrm{FBL}[\ell^1]$ and
$\overline{V}\colon\mathrm{FBL}[\ell^1]\to\mathrm{FBL}[E]$ be the lattice homomorphisms with $\overline{T}\delta_x=\delta_{Tx}$ and
$\overline{V}\delta_s=\delta_{Vs}$. Then $\overline{T}\,\overline{V}\delta_s=\delta_s$ for all $s\in\ell^1$, and
$\overline{T}\,\overline{V}$ is the identity map by uniqueness.

The space $C([0,1])$ is separable ({prf:ref}`prop-separability-classical`(3)), so $Y$ is separable. The closed unit ball of $Y$ has a
countable infinite dense subset. By {prf:ref}`prop-free-projective`(2) and {prf:ref}`prop-free-lattice-set`(1) there is a lattice quotient
map $Q\colon\mathrm{FBL}[\ell^1]\to Y$. The Banach lattice $C([0,1])$ is $1^+$-projective ({prf:ref}`lem-cube-retract`) and has an order
unit, so $Y$ is $1^+$-projective by {prf:ref}`thm-ell-one-sums`(1). Hence there is a lattice homomorphism $J_0\colon
Y\to\mathrm{FBL}[\ell^1]$ with $QJ_0=\mathrm{id}_Y$. The maps $J=\overline{V}J_0$ and $B=Q\overline{T}$ satisfy
$BJ=Q\overline{T}\,\overline{V}J_0=\mathrm{id}_Y$.

(4)$\Rightarrow$(2). The map $B$ is surjective. The map $(g_n)\mapsto(g_n(0))$ is a lattice homomorphism of $Y$ onto $\ell^1$, since
$(s_n)\in\ell^1$ is the image of the sequence of the constant functions with the values $s_n$. The composition of the two maps has the
property in (2).

(2)$\Rightarrow$(3). Let $B\colon\mathrm{FBL}[E]\to\ell^1$ be a surjective lattice homomorphism, $N$ its kernel, which is a closed ideal,
and $Q\colon\mathrm{FBL}[E]\to\mathrm{FBL}[E]/N$ the quotient map. By {prf:ref}`prop-lattice-quotients` the space $\mathrm{FBL}[E]/N$ with
the quotient norm is a Banach lattice and $Q$ is a lattice homomorphism, and by the definition of the quotient norm $Q$ is a lattice
quotient map ({prf:ref}`def-lattice-quotient-map`). We have $B=\overline{B}Q$ with a lattice isomorphism
$\overline{B}\colon\mathrm{FBL}[E]/N\to\ell^1$. The space $\ell^1$ is $1^+$-projective ({prf:ref}`cor-ell-one-index-set`). So there is a
lattice homomorphism $J\colon\ell^1\to\mathrm{FBL}[E]$ with $QJ=\overline{B}^{-1}$, and $BJ=\overline{B}QJ=\mathrm{id}_{\ell^1}$.

(3)$\Rightarrow$(1). Let $Tx=B\delta_x$ for $x\in E$. This is a bounded linear map $E\to\ell^1$. By
{prf:ref}`lem-noncompact-operators-ell-one` it suffices to show that $T$ is not compact. Suppose that $T$ is compact, and let
$\eta=\frac{1}{2\|J\|}$. There are finitely many elements $z_1,\dots,z_r$ of $\ell^1$ such that for every $x\in E$ with $\|x\|\leq1$ there
is $i$ with $\|Tx-z_i\|_1\leq\eta/2$. We choose $m\in\mathbb{N}$ with $\sum_{k>m}|(z_i)_k|\leq\eta/2$ for $i=1,\dots,r$. Then
$\sum_{k>m}|(Tx)_k|\leq\eta$ for all $x\in E$ with $\|x\|\leq1$. So the set

$$
 C=\Bigl\{w\in\mathrm{FBL}[E]:\sum_{k>m}|(Bw)_k|\leq\eta\Bigr\}
$$

contains $\delta_x$ for all $x\in E$ with $\|x\|\leq1$. It is closed and convex, because $w\mapsto\sum_{k>m}|(Bw)_k|$ is a continuous
seminorm. It is solid, because $|w|\leq|w'|$ implies $|Bw|=B|w|\leq B|w'|=|Bw'|$. By {prf:ref}`prop-free-unit-ball`(2) it contains the
closed unit ball of $\mathrm{FBL}[E]$, and hence the element $w=\|J\|^{-1}Je_{m+1}$. But $Bw=\|J\|^{-1}e_{m+1}=2\eta e_{m+1}$, and $w\notin
C$. This is a contradiction.
:::

:::{prf:corollary} Free Banach lattices that are $\infty$-projective
:label: cor-free-projective-ell-one

Let $E$ be a real Banach space of infinite dimension such that $\mathrm{FBL}[E]$ is $\infty$-projective. Then $E$ has a closed subspace that
is isomorphic to $\ell^1$ and complemented in $E$.
:::

:::{prf:proof}
By {prf:ref}`prop-free-order-unit` the Banach lattice $\mathrm{FBL}[E]$ has no order unit. So {prf:ref}`thm-ell-one-retract`(1) gives the
lattice homomorphisms in {prf:ref}`prop-free-quotient-ell-one`(3), and the assertion is part (1) of that proposition.
:::

For $E=\ell^1(\Gamma)$ with a set $\Gamma$ the Banach lattice $\mathrm{FBL}[E]$ is $1^+$-projective by {prf:ref}`prop-free-projective`(1).
On the other hand, $\mathrm{FBL}[E]$ is not $\infty$-projective if $E$ is reflexive and has infinite dimension, for example if $E$ is an
infinite-dimensional Hilbert space. Indeed, closed subspaces of reflexive spaces are reflexive ({prf:ref}`prop-reflexive-permanence`), and
$\ell^1$ is not reflexive ({prf:ref}`ex-reflexive-spaces`).

(sec-interval-sums)=
## Retractions onto sums of intervals

:::{prf:lemma} Characters that are limits of other characters
:label: lem-nonisolated-characters

Let $X$ be an atomless $\infty$-projective Banach lattice without order unit, let $I$ be an order dense ideal of $X$, and let $h\in X_+$ and
$\tau>0$. There are characters $f$ and $f_1,f_2,\dots$ of $X$ of norm $1$ such that $f(h)<\tau$, $f$ does not vanish on $I$, $f_k\neq f$ for
all $k\in\mathbb{N}$, and $f_k\to f$ in the weak* topology of $X^*$.
:::

:::{prf:proof}
*A test element.* There is $x\in X_+$ with $\|x\|=1$ and $(x-\tau^{-1}h)^+\neq0$. Otherwise $x\leq\tau^{-1}h$ for all $x\in X_+$ with
$\|x\|=1$, hence $|z|\leq\tau^{-1}\|z\|h$ for all $z\in X$, and $h$ would be an order unit. Since $I$ is order dense, there is $v\in I$ with
$0<v\leq(x-\tau^{-1}h)^+$. We have $v\leq x$, since $x\geq0$ and $h\geq0$. If $\chi$ is a character with $\chi(v)>0$, then
$0<\chi((x-\tau^{-1}h)^+)=\max\{\chi(x)-\tau^{-1}\chi(h),0\}$, so

$$
 \chi(h)<\tau\chi(x)\leq\tau\|\chi\| .
$$ (eq-character-test)

So it suffices to find characters $f$ and $f_k$ of norm $1$ with $f(v)>0$, $f_k\neq f$, and $f_k\to f$.

*A path of characters.* The characters of $X$ separate its points ({prf:ref}`prop-free-projective`(3)). So there is a character $\chi_0$
with $\chi_0(v)>0$, and we may assume that $\|\chi_0\|=1$. Let $U$ be the path component of $\chi_0$ in $\mathcal{H}_X$. It contains the set
$\{s\chi_0:0<s\leq1\}$. If $U$ were equal to this set, then by {prf:ref}`thm-character-components`, (2) and (4), there would be a projection
band of $X$ of dimension $1$. Such a band is an ideal of the form $\mathbb{R}a$ with $a>0$, so $a$ would be an atom of $X$
({prf:ref}`prop-atoms-ideals-quotients`(1)), but $X$ is atomless. Hence there is a continuous map $t\mapsto\varphi_t$ of $[0,1]$ into
$\mathcal{H}_X$ such that $\varphi_0=\chi_0$ and $\varphi_1$ is not a multiple of $\chi_0$.

The set of the $t\in[0,1]$ for which $\varphi_t$ is a multiple of $\chi_0$ is closed, since the line $\mathbb{R}\chi_0$ is weak* closed. Let
$t_0$ be the greatest number such that $\varphi_t$ is a multiple of $\chi_0$ for all $t\in[0,t_0]$. Then $t_0<1$. The character
$\varphi_{t_0}$ is a positive multiple of $\chi_0$, so $\varphi_{t_0}(v)>0$, and by continuity there is $\eta>0$ with $t_0+\eta\leq1$ and
$\varphi_t(v)>0$ for all $t\in[t_0,t_0+\eta]$. For these $t$ we have $\varphi_t(x)\geq\varphi_t(v)>0$. By the choice of $t_0$ there is
$t'\in(t_0,t_0+\eta]$ such that $\varphi_{t'}$ is not a multiple of $\varphi_{t_0}$. So there is $z\in X$ for which the continuous function

$$
 p(t)=\frac{\varphi_t(z)}{\varphi_t(x)}\qquad(t_0\leq t\leq t_0+\eta)
$$

satisfies $p(t')\neq p(t_0)$. Its range contains an interval of positive length and is uncountable. Let $A\subseteq[t_0,t_0+\eta]$ be a set
that $p$ maps bijectively onto this range. If $s,t\in A$ and $s\neq t$, then $p(s)\neq p(t)$, and so $\varphi_s$ and $\varphi_t$ are not
multiples of each other.

*The limit.* Consider the subspace

$$
 M=\{(t,\|\varphi_t\|):t\in A\}
$$

of $\mathbb{R}^2$. It is uncountable, and by {prf:ref}`prop-second-countable`, (3) and (2), it is second countable and hence separable. If
all its points were isolated, then $M$ would be a discrete separable space, and it would be countable by
{prf:ref}`prop-separable-spaces`(4). So $M$ has a point that is not isolated ({prf:ref}`def-accumulation-point`). That is, there are $t_*\in
A$ and $t_k\in A\setminus\{t_*\}$, $k\in\mathbb{N}$, with $t_k\to t_*$ and $\|\varphi_{t_k}\|\to\|\varphi_{t_*}\|$. Let

$$
 f=\|\varphi_{t_*}\|^{-1}\varphi_{t_*},\qquad f_k=\|\varphi_{t_k}\|^{-1}\varphi_{t_k} .
$$

These are characters of norm $1$ with $f(v)>0$. We have $f_k\neq f$, because $\varphi_{t_k}$ is not a multiple of $\varphi_{t_*}$. For every
$y\in X$ we have $\varphi_{t_k}(y)\to\varphi_{t_*}(y)$, and hence $f_k(y)\to f(y)$. By {eq}`eq-character-test` we have $f(h)<\tau$, and $f$
does not vanish on $I$, because $v\in I$.
:::

:::{prf:theorem} Retractions onto sums of intervals
:label: thm-interval-sum-retract

Let $Y=\bigl(\bigoplus_{n\in\mathbb{N}}C([0,1])\bigr)_{\ell^1}$, and for $n\in\mathbb{N}$ let $\iota_n\colon C([0,1])\to Y$ be the map for
which $\iota_ng$ has the $n$th coordinate $g$ and all other coordinates $0$. Let $X$ be an atomless $\infty$-projective Banach lattice
without order unit, let $\lambda$ be an admissible factor of $X$, let $\varepsilon>0$, and let $I_1,I_2,\dots$ be order dense ideals of $X$.
There are lattice homomorphisms

$$
 J\colon Y\to X\qquad\text{and}\qquad B\colon X\to Y
$$

with $BJ=\mathrm{id}_Y$, $\|J\|=1$, $\|B\|\leq\lambda+\varepsilon$, and, for all $n\in\mathbb{N}$,

$$
 \|J\iota_n1\|=1\qquad\text{and}\qquad J\iota_n(C([0,1]))\subseteq I_1\cap\dots\cap I_n .
$$

In particular, if $I$ is a closed order dense ideal of $X$, then $J$ can be chosen with $J(Y)\subseteq I$.
:::

:::{prf:proof}
We have $X\neq\{0\}$, because $0$ is an order unit of $\{0\}$. Let $\Gamma$, $q$, $S$, $\psi_t$, and $j\chi$ be as in
{prf:ref}`lem-disjoint-normalised-points`. We choose $\delta>0$ so small that $b=1-(3+\lambda)\delta$ is positive and
$\lambda/b\leq\lambda+\varepsilon$, and we use the numbers $c_n$ and the elements $y_n$ and $y_n^0$ of
{prf:ref}`lem-disjoint-normalised-points`(2). For $n\in\mathbb{N}$ let $I'_n=I_1\cap\dots\cap I_n$. This is an order dense ideal by
{prf:ref}`prop-order-dense-ideals`(2).

*The choice of the elements $x_n$ and of the segments $V_n$.* Let $D_0=\emptyset$. Let $n\in\mathbb{N}$, and suppose that $D_{n-1}$ and
$x_1,\dots,x_{n-1}$ have been chosen. As in the proof for $\ell^1$ let

$$
 h_n=\sum_{a\in D_{n-1}}|a|+\sum_{k<n}c_kx_k,\qquad
 \tau_n=\min\bigl(\{\delta c_n\}\cup\{2^{-n}(1-\|a\|):a\in D_{n-1}\}\bigr)>0 .
$$

By {prf:ref}`lem-nonisolated-characters` there is a character $f_n$ of norm $1$ with $f_n(h_n)<\tau_n$ that does not vanish on $I'_n$ and is
the weak* limit of a sequence of characters of norm $1$ that are different from $f_n$. By {prf:ref}`prop-character-ball`(4) the restriction
of $f_n$ to $I'_n$ has the norm $1$, and since $f_n$ is positive, there is $x_n\in I'_n$ with $x_n\geq0$, $\|x_n\|=1$, and
$f_n(x_n)>1-\delta$. As $c_n^{-1}\sum_{k<n}c_kf_n(x_k)\leq\delta$, we get

$$
 (Sy_n^0)(jf_n)=f_n(y_n^0)>1-2\delta
$$

by {prf:ref}`lem-disjoint-normalised-points`(1). The function $Sy_n^0$ is continuous. So there are a finite set $E_n\subseteq\Gamma$ and
$\eta_n>0$ such that $Sy_n^0>1-3\delta$ on the convex set

$$
 W_n=\{t\in\Delta_\Gamma:|t(a)-f_n(a)|<\eta_n\text{ for all }a\in E_n\} .
$$

We choose a character $f'_n\neq f_n$ of norm $1$ with $f'_n(h_n)<\tau_n$ and $|f'_n(a)-f_n(a)|<\eta_n$ for all $a\in E_n$; the elements of
the sequence above with a sufficiently large index have these properties.

The functionals $f_n$ and $f'_n$ are linearly independent, since a character of norm $1$ that is a multiple of $f_n$ is equal to $f_n$. So
there are $z,z'\in X$ with $f_n(z)f'_n(z')\neq f_n(z')f'_n(z)$. For finite sets $D\subseteq\Gamma$, directed by inclusion, the points
$(jf_n)_D$ and $(jf'_n)_D$ converge to $jf_n$ and $jf'_n$, and by {prf:ref}`lem-disjoint-normalised-points`(1) the values of $\psi$ at these
points, applied to $z$ and to $z'$, converge to those of $f_n$ and $f'_n$. Hence there is a finite set $D_n\subseteq\Gamma$ with
$D_{n-1}\cup E_n\subseteq D_n$ such that for $v_n=(jf_n)_{D_n}$ and $v'_n=(jf'_n)_{D_n}$

$$
 \psi_{v_n}(z)\psi_{v'_n}(z')\neq\psi_{v_n}(z')\psi_{v'_n}(z) .
$$

So $\psi_{v_n}$ and $\psi_{v'_n}$ are linearly independent. For $0\leq\theta\leq1$ let

$$
 v_{n,\theta}=(1-\theta)v_n+\theta v'_n,\qquad V_n=\{v_{n,\theta}:0\leq\theta\leq1\} .
$$

This completes the construction.

The sets $V_n$ satisfy the conditions (a), (b), and (c) of {prf:ref}`lem-disjoint-normalised-points`(2). The conditions (a) and (b) hold at
the endpoints $v_n$ and $v'_n$, since $f=f_n$ and $f=f'_n$ satisfy $|f(a)|\leq\|a\|$ for $a\in\Gamma$ and $|f(a)|\leq
f(h_n)<\tau_n\leq2^{-n}(1-\|a\|)$ for $a\in D_{n-1}$. So they hold on the segment. Since $E_n\subseteq D_n$, the endpoints belong to $W_n$.
As $W_n$ is convex, $V_n\subseteq W_n$, and this gives (c). So the lemma applies.

*The homomorphisms for one index.* Let $g_{n,\theta}=\psi_{v_{n,\theta}}$. By the lemma $g_{n,\theta}(y_n)>b$. So $y_n\neq0$, and for
$u_n=\|y_n\|^{-1}y_n$ we have $g_{n,\theta}(u_n)>b$, since $\|y_n\|\leq\|x_n\|=1$. Let

$$
 \gamma_n(\theta)=\frac{g_{n,\theta}}{g_{n,\theta}(u_n)}\qquad(0\leq\theta\leq1).
$$

By {prf:ref}`lem-disjoint-normalised-points`(1) this is a weak* continuous map into $X^*$, whose values are lattice homomorphisms with the
value $1$ at $u_n$, and $\gamma_n(0)\neq\gamma_n(1)$ because $g_{n,0}$ and $g_{n,1}$ are linearly independent.
{prf:ref}`lem-character-path-retraction` gives a weak* continuous map $s\mapsto\varphi_{n,s}$ of $[0,1]$ into $\gamma_n([0,1])$ and lattice
homomorphisms $R_n\colon X\to C([0,1])$ and $T_n\colon C([0,1])\to X$ with $(R_nx)(s)=\varphi_{n,s}(x)$, $R_nT_n=\mathrm{id}$, $T_n1=u_n$,
and $|T_ng|\leq\|g\|u_n$ for $g\in C([0,1])$.

*The map $B$.* Let $x\in X$, and let $F\subseteq\mathbb{N}$ be finite. For $n\in F$ there is $s_n\in[0,1]$ with
$\|R_nx\|=|\varphi_{n,s_n}(x)|$, and there is $\theta_n\in[0,1]$ with $\varphi_{n,s_n}=\gamma_n(\theta_n)$. By {eq}`eq-sum-of-evaluations`,
applied to the points $v_{n,\theta_n}\in V_n$,

$$
 \sum_{n\in F}\|R_nx\|=\sum_{n\in F}\frac{|g_{n,\theta_n}(x)|}{g_{n,\theta_n}(u_n)}\leq\frac1b\sum_{n\in F}|\psi_{v_{n,\theta_n}}(x)|
 \leq\frac{\lambda}{b}\|x\|\leq(\lambda+\varepsilon)\|x\| .
$$

So $Bx=(R_nx)_{n\in\mathbb{N}}$ defines a linear map $B\colon X\to Y$ with $\|B\|\leq\lambda+\varepsilon$. It is a lattice homomorphism,
since its coordinates are.

*The map $J$.* For $g=(g_n)\in Y$ let $Jg=\sum_nT_ng_n$. Since $\|T_ng_n\|\leq\|g_n\|\,\|u_n\|=\|g_n\|$, the series converges absolutely,
and $J$ is linear with $\|J\|\leq1$. We have $J\iota_n1=T_n1=u_n$, which has norm $1$, so $\|J\|=1$. The elements $u_n$ are pairwise
disjoint and $|T_ng_n|\leq\|g_n\|u_n$, so the elements $T_ng_n$ are pairwise disjoint. By {prf:ref}`prop-vector-lattice-rules`(5) and the
continuity of the modulus $|Jg|=\sum_n|T_ng_n|=\sum_nT_n|g_n|=J|g|$, and $J$ is a lattice homomorphism.

Let $m\neq n$. For $s\in[0,1]$ we have $\min\{\varphi_{m,s}(u_m),\varphi_{m,s}(u_n)\}=\varphi_{m,s}(u_m\wedge u_n)=0$ and
$\varphi_{m,s}(u_m)=1$, hence $\varphi_{m,s}(u_n)=0$. So $|\varphi_{m,s}(T_ng)|\leq\|g\|\varphi_{m,s}(u_n)=0$ for $g\in C([0,1])$, that is,
$R_mT_n=0$. Together with $R_nT_n=\mathrm{id}$ and the continuity of $B$ this shows that $BJg=g$ for all $g\in Y$.

*The ideals.* We have $0\leq y_n\leq x_n\in I'_n$, so $u_n\in I'_n$. Since $|J\iota_ng|=|T_ng|\leq\|g\|u_n$, the range of $J\iota_n$ is
contained in the ideal $I'_n$. If $I$ is a closed order dense ideal and $I_n=I$ for all $n$, then $Jg\in I$ for all $g\in Y$, because $I$ is
closed.
:::

(sec-atom-interval-dichotomy)=
## The atomic and the atomless part

Let $X$ be an $\infty$-projective Banach lattice. The set $\mathrm{At}(X)$ of its atoms of norm $1$ is countable, the closed linear span
$X_{\mathrm{at}}$ of $\mathrm{At}(X)$ is a projection band, and $Z=(X_{\mathrm{at}})^\perp$ is atomless. The admissible factors of $X$ are
admissible factors of both bands ({prf:ref}`cor-atomic-atomless-splitting`(1)).

:::{prf:corollary} Atoms, intervals, and order units
:label: cor-atom-interval-dichotomy

Let $X$ be an $\infty$-projective Banach lattice, $Z=(X_{\mathrm{at}})^\perp$, and
$Y=\bigl(\bigoplus_{n\in\mathbb{N}}C([0,1])\bigr)_{\ell^1}$.

1. The set $\mathrm{At}(X)$ is infinite if and only if $X$ has a projection band that is lattice isomorphic to $\ell^1$. In this case, for
   every admissible factor $\lambda$ of $X$, there are pairwise distinct elements $a_1,a_2,\dots$ of $\mathrm{At}(X)$ such that
   $Us=\sum_ns_na_n$ defines a lattice isomorphism $U$ of $\ell^1$ onto a projection band of $X$ with $\|U\|=1$ and $\|U^{-1}\|\leq\lambda$.
1. The following are equivalent:

   1. $Z$ has no order unit;
   1. there is a surjective lattice homomorphism $X\to Y$;
   1. there are lattice homomorphisms $J\colon Y\to X$ and $B\colon X\to Y$ with $BJ=\mathrm{id}_Y$.

   In this case, for every admissible factor $\lambda$ of $X$ and every $\varepsilon>0$, the maps in (c) can be chosen with $\|J\|=1$,
   $\|B\|\leq\lambda+\varepsilon$, and $J(Y)\subseteq Z$.
1. $X$ has an order unit if and only if $\mathrm{At}(X)$ is finite and $Z$ has an order unit. So if $X$ has no order unit, then $X$ has a
   projection band that is lattice isomorphic to $\ell^1$, or a surjective lattice homomorphism $X\to Y$, or both.
:::

:::{prf:proof}
(1) Let $X$ have a projection band that is lattice isomorphic to $\ell^1$. This band has infinitely many pairwise disjoint atoms. They are
atoms of $X$ by {prf:ref}`prop-atoms-ideals-quotients`(1), and their positive multiples of norm $1$ are infinitely many elements of
$\mathrm{At}(X)$.

Conversely, let $A=\mathrm{At}(X)$ be infinite, and let $\lambda$ be an admissible factor of $X$. By
{prf:ref}`cor-atomic-atomless-splitting`(1) the set $A$ is countable, and $\lambda$ is an admissible factor of $X_{\mathrm{at}}$. The atoms
of the ideal $X_{\mathrm{at}}$ of norm $1$ are the elements of $A$ ({prf:ref}`prop-atoms-ideals-quotients`(1)), and they span a dense
subspace of $X_{\mathrm{at}}$. By {prf:ref}`thm-atomic-norms-windows`(3) the function

$$
 N(s)=\Bigl\|\sum_{a\in A}s_aa\Bigr\|
$$

is a normalised absolute norm on $c_{00}(A)$, and $X_{\mathrm{at}}$ is isometrically lattice isomorphic to $\bigl(\bigoplus_{a\in
A}\mathbb{R}\bigr)_N$. The Banach lattice $\mathbb{R}$ is $1^+$-projective ({prf:ref}`cor-ell-one-index-set`), and its positive dual
constant is $1$ ({prf:ref}`prop-positive-dual-constant-sums`(1)). So by {prf:ref}`thm-cover-criterion`(2), in which all summands are
$\mathbb{R}$, there is a locally finite cover $\mathcal{G}$ of $A$ with

$$
 H_{\mathcal{G}}(s)\leq\lambda N(s)\qquad(s\in c_{00}(A),\ s\geq0),
$$

where $H_{\mathcal{G}}$ is the decomposition norm of $N$ for $\mathcal{G}$.

We choose $a_1,a_2,\dots$ in $A$ one after the other. If $a_1,\dots,a_{n-1}$ have been chosen, then only finitely many members of
$\mathcal{G}$ contain one of these elements, and all members of $\mathcal{G}$ are finite sets. So the union of these members is a finite
set, and we choose $a_n\in A$ outside this union. The elements $a_n$ are pairwise distinct, and no member of $\mathcal{G}$ contains two of
them. Let $M=\{a_n:n\in\mathbb{N}\}$, and let $s\in c_{00}(A)$ with $s\geq0$ and $\operatorname{supp}s\subseteq M$. If
$(y_G)_{G\in\mathcal{G}}$ is a family as in the definition of $H_{\mathcal{G}}(s)$ ({prf:ref}`def-cover-decomposition-norm`), then $0\leq
y_G\leq s$ and $\operatorname{supp}y_G\subseteq G$. So $\operatorname{supp}y_G$ has at most one element, and $N(y_G)=\|y_G\|_1$. Hence
$\sum_GN(y_G)=\|s\|_1$, and $H_{\mathcal{G}}(s)=\|s\|_1$. It follows that

$$
 \|s\|_1\leq\lambda N(s)\leq\lambda\|s\|_1 ,
$$ (eq-atoms-ell-one)

and since $N$ is absolute, this holds for all $s\in c_{00}(A)$ with $\operatorname{supp}s\subseteq M$.

The elements of $A$ are pairwise disjoint and of norm $1$ ({prf:ref}`prop-closed-span-atoms`(1)). So $Us=\sum_ns_na_n$ defines a linear map
$U\colon\ell^1\to X$ with $\|U\|=1$ and $|Us|=U|s|$ ({prf:ref}`prop-vector-lattice-rules`(5)), and $\|s\|_1\leq\lambda\|Us\|$ for all
$s\in\ell^1$ by {eq}`eq-atoms-ell-one` and continuity. So $U$ is a lattice isomorphism onto a closed vector sublattice $H$ of $X$ with
$\|U^{-1}\|\leq\lambda$. We show that $H$ is an ideal. Let $|x|\leq|y|$ with $y\in H$. Then $y\in X_{\mathrm{at}}$, and $x\in
X_{\mathrm{at}}$, because $X_{\mathrm{at}}$ is an ideal. For $a\in A\setminus M$ the coefficient functional $c_a$ vanishes at all $a_n$
({prf:ref}`prop-atom-coefficients`(4)), hence on $H$, and $|c_a(x)|=c_a(|x|)\leq c_a(|y|)=0$. By {prf:ref}`prop-closed-span-atoms`(2) the
element $x$ is the sum of the summable family $(c_a(x)a)_{a\in A}$, so $x=\sum_{a\in M}c_a(x)a$ belongs to the closed subspace $H$.

So $H$ is a closed ideal that is lattice isomorphic to $\ell^1$. The space $\ell^1$ is $1^+$-projective ({prf:ref}`cor-ell-one-index-set`),
so $d(H)<\infty$ and $H$ is $\infty$-projective by {prf:ref}`prop-projective-distortion`, (5) and (2). By
{prf:ref}`prop-projective-ideal`(1) $H$ is a projection band of $X$.

(2) (a)$\Rightarrow$(c). By {prf:ref}`cor-atomic-atomless-splitting`(1) the Banach lattice $Z$ is atomless, and every admissible factor
$\lambda$ of $X$ is an admissible factor of $Z$. If $Z$ has no order unit, then {prf:ref}`thm-interval-sum-retract`, with $I_n=Z$ for all
$n$, gives lattice homomorphisms $J_0\colon Y\to Z$ and $B_0\colon Z\to Y$ with $B_0J_0=\mathrm{id}_Y$, $\|J_0\|=1$, and
$\|B_0\|\leq\lambda+\varepsilon$. Let $P$ be the band projection of $X$ onto $Z$, which is a lattice homomorphism with $\|P\|\leq1$. The
maps $J=J_0$, regarded as a map into $X$, and $B=B_0P$ have the stated properties.

(c)$\Rightarrow$(b) is clear, since $BJ=\mathrm{id}_Y$ implies that $B$ is surjective.

(b)$\Rightarrow$(a). Let $T\colon X\to Y$ be a surjective lattice homomorphism. The space $[0,1]$ has no isolated point, so $C([0,1])$ and
$Y$ are atomless ({prf:ref}`prop-atomless-continuous-functions`, (1) and (3)). By {prf:ref}`prop-atoms-ideals-quotients`(3) we have $Ta=0$
for every atom $a$ of $X$, hence $T=0$ on $X_{\mathrm{at}}$, and $T(Z)=T(X)=Y$. If $Z$ had an order unit, then $Y$ would have one by
{prf:ref}`lem-order-units-by-characters`(1), which contradicts part (2) of that lemma.

(3) Let $u$ be an order unit of $X$. The band projection $P$ of $X$ onto $Z$ is a surjective lattice homomorphism onto $Z$, so $Pu$ is an
order unit of $Z$ ({prf:ref}`lem-order-units-by-characters`(1)). If $\mathrm{At}(X)$ were infinite, then by (1) there would be a band
projection of $X$ onto a band that is lattice isomorphic to $\ell^1$, and $\ell^1$ would have an order unit, which contradicts
{prf:ref}`lem-order-units-by-characters`(2). So $\mathrm{At}(X)$ is finite. Conversely, let $\mathrm{At}(X)=\{a_1,\dots,a_m\}$ and let $w$
be an order unit of $Z$. Every $x\in X$ has the form $x=\sum_{k\leq m}t_ka_k+z$ with $t_k\in\mathbb{R}$ and $z\in Z$, so
$|x|\leq\sum_k|t_k|a_k+|z|\leq n(a_1+\dots+a_m+w)$ for some $n\in\mathbb{N}$. So $a_1+\dots+a_m+w$ is an order unit of $X$.

If $X$ has no order unit, then $\mathrm{At}(X)$ is infinite or $Z$ has no order unit, and (1) or (2) applies.
:::

:::{prf:example} All cases occur
:label: ex-atom-interval-dichotomy

Let $Y=\bigl(\bigoplus_{n\in\mathbb{N}}C([0,1])\bigr)_{\ell^1}$. The Banach lattices $\mathbb{R}$ and $C([0,1])$ are $1^+$-projective
({prf:ref}`cor-ell-one-index-set` and {prf:ref}`lem-cube-retract`) and have order units. So $\ell^1$-sums of countable families of copies of
$\mathbb{R}$ and $C([0,1])$ are $1^+$-projective by {prf:ref}`thm-ell-one-sums`(1). Their atoms are described in
{prf:ref}`prop-atomless-continuous-functions`. We consider the two properties of $X$ that appear in {prf:ref}`cor-atom-interval-dichotomy`:
(i) $X$ has a projection band that is lattice isomorphic to $\ell^1$; (ii) there is a surjective lattice homomorphism $X\to Y$.

1. The space $X=\ell^1$ has infinitely many atoms of norm $1$, and the band $Z$ is $\{0\}$, which has an order unit. So it has the property
   (i) and not (ii).
1. The space $X=C([0,1])$ is atomless and has an order unit. So it has neither of the two properties.
1. The space $X=Y$ is atomless and has no order unit ({prf:ref}`lem-order-units-by-characters`(2)). So it has the property (ii) and not (i).
   The same is true for $X=\mathrm{FBL}(\Gamma)$ if $\Gamma$ is an infinite set, by {prf:ref}`prop-free-projective`(1) and
   {prf:ref}`prop-free-infinite-order-unit`. Every $\lambda>1$ is an admissible factor of $\mathrm{FBL}(\Gamma)$. So by
   {prf:ref}`thm-interval-sum-retract` there are, for every $\varepsilon>0$, lattice homomorphisms $J\colon Y\to\mathrm{FBL}(\Gamma)$ and
   $B\colon\mathrm{FBL}(\Gamma)\to Y$ with $BJ=\mathrm{id}_Y$, $\|J\|=1$, and $\|B\|\leq1+\varepsilon$.
1. The space $X=\ell^1\oplus_1Y$ has both properties, by the projections onto the two summands.
:::

% history

De Pagter and Wickstead introduced projective Banach lattices in 2015. They proved that $\ell^1$ and, more generally, countable
$\ell^1$-sums of $1^+$-projective Banach lattices with a quasi-interior point are $1^+$-projective (Theorem 11.11 of
{cite}`DePagterWickstead2015`), and they asked whether every $\infty$-projective Banach lattice is lattice isomorphic to a $1^+$-projective
one (Question 12.21, p. 142 of {cite}`DePagterWickstead2015`).

Avilés, Martínez-Cervantes, and Rodríguez Abellán proved in 2020 that a bounded sequence in an $\infty$-projective Banach lattice has a
subsequence equivalent to the unit vector basis of $\ell^1$ if a lattice homomorphism into $c_0$ maps it to the unit vectors. They deduced
that all weakly convergent sequences in $E$ converge in norm if $\mathrm{FBL}[E]$ is $\infty$-projective, and they asked whether every
$\infty$-projective Banach lattice of infinite dimension contains a subspace isomorphic to $\ell^1$ (Theorems 1.2 and 1.3, and Section 4,
Problem 2 of {cite}`AvilesMartinezCervantesRodriguezAbellan2020`). Kania and Niwiński showed in a preprint of 2026, which has not been
refereed, that every separable semiprojective Banach lattice of infinite dimension with order continuous norm contains a closed sublattice
that is lattice isomorphic to $\ell^1$ (Theorem 5.5 of {cite}`KaniaNiwinski2026`).

The equivalence of (1), (2), and (3) in {prf:ref}`prop-free-quotient-ell-one` is part of a theorem of Oikhberg, Taylor, Tradacete, and
Troitsky, which has further equivalent conditions, among them that $\mathrm{FBL}[E]$ contains a sublattice lattice isomorphic to $\ell^1$
(Theorem 9.20, p. 4467 of the published version of {cite}`OikhbergEtAl2026`). Their proof uses a representation by a space of integrable
functions and weakly compact operators. The proof of (3)$\Rightarrow$(1) given here was written for this page, and it uses the description
of the unit ball of $\mathrm{FBL}[E]$ instead. The condition (4) is taken from the preprint named next (Section 6 of
{cite}`LupiniProjectiveStructure2026`).

{prf:ref}`thm-ell-one-retract` and {prf:ref}`thm-interval-sum-retract`, {prf:ref}`cor-projective-contains-ell-one`,
{prf:ref}`cor-free-projective-ell-one`, and {prf:ref}`cor-atom-interval-dichotomy`, {prf:ref}`ex-ell-one-retract-constant`, and the lemmas
that prepare them are from a preprint of Lupini of 2026, which has not been refereed (Theorem 4.1 and the text after it, Corollaries 4.2 and
4.3, Lemma 6.1, Theorem 6.2, and Corollary 6.3 of {cite}`LupiniProjectiveStructure2026`). {prf:ref}`cor-projective-contains-ell-one` answers
the question of 2020 on subspaces isomorphic to $\ell^1$. Another preprint of Lupini of 2026, which has not been refereed either, gives a
negative answer to the question of de Pagter and Wickstead (Theorem 1.1 of {cite}`LupiniRenormings2026`). By the remark after
{prf:ref}`cor-projective-contains-ell-one` all examples of this kind have a lattice retraction onto $\ell^1$.

The proofs follow the preprint with some changes. The common part of the two constructions is stated once, in
{prf:ref}`lem-disjoint-normalised-points`. In {prf:ref}`cor-projective-contains-ell-one`(2) the preprint embeds $C([0,1])$ isometrically
into $C(K)$ by composition with a function on $K$; the retraction onto $C([0,1])$ and its proof by a path of characters were added here. The
preprint states {prf:ref}`thm-interval-sum-retract` for closed order dense ideals $I_n$; the proof does not use that they are closed.
