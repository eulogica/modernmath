(sec-weighted-am-spaces)=
# Weighted AM-spaces and projectivity

Every AM-space with an order unit is a space of continuous functions on a compact space with a weighted maximum norm, and the jumps of the
weight determine how large the lifts of lattice homomorphisms into quotients have to be.

For example, let $c\geq1$, and let $C([0,1])$ have the norm

$$
 N(f)=\max\{\|f\|_\infty,\,c\,|f(0)|\},
$$

whose weight is $c$ at the point $0$ and $1$ at all other points. Let $\lambda\geq1$. Then the statement that every lattice homomorphism $T$
of this Banach lattice into a quotient $E/J$ of a Banach lattice $E$ by a closed ideal lifts to a lattice homomorphism $S$ into $E$ with
$\|S\|\leq\lambda\|T\|$ is true if and only if $\lambda>c$. For $c=1$ this is a known property of $C([0,1])$, and for $c>1$ the obstruction
is that every function $h\in C([0,1])$ that is above all positive functions $f$ with $N(f)\leq1$ has norm $N(h)\geq c$.

This page contains, as its main results, the exact set of the admissible factors of an arbitrary AM-space
({prf:ref}`thm-am-space-constant`); the exact set of the admissible factors of a finite sum of such spaces and of separable $1^+$-projective
Banach lattices without order units, for an arbitrary absolute norm ({prf:ref}`thm-weighted-am-sums`); and the theorem that in an absolute
sum the summands that are AM-spaces with a unit can be replaced by $\mathbb{R}$ without any change of the norms of lifts
({prf:ref}`thm-scalar-replacement`).

It also contains the consequences of this replacement for admissible factors ({prf:ref}`lem-quotient-map-pullback`,
{prf:ref}`cor-scalar-replacement-factors`, and {prf:ref}`ex-cube-and-ell-one`); a lattice quotient map whose positive sections give small
upper bounds of upward directed sets ({prf:ref}`prop-directed-set-quotient`); the determination of all $1^+$-projective AM-spaces
({prf:ref}`prop-projective-am-unit`); the theorem that infinite sums with the maximum norm have no admissible factor
({prf:ref}`cor-infinite-maximum-sums`); the description of the norms that make a space of continuous functions an AM-space
({prf:ref}`def-weight-ratio`, {prf:ref}`lem-weight-envelope`, {prf:ref}`prop-weighted-am-norms`, and {prf:ref}`lem-weight-upper-bounds`);
and two examples on $C([0,1])$ ({prf:ref}`ex-weighted-interval` and {prf:ref}`ex-weighted-interval-sums`).

**Conventions.** The conventions of [](#sec-absolute-sums-banach-lattices) are used. In particular vector spaces are real,
$\mathbb{N}=\{1,2,\dots\}$, a linear map is contractive if its norm is at most $1$, and absolute sums of Banach lattices are those of
{prf:ref}`def-absolute-sum`. The space $C(K)$ of the continuous real functions on a compact Hausdorff space $K$ has the maximum norm
$\|\cdot\|_\infty$ if no other norm is named. Lattice quotient maps, lifts, and admissible factors are those of
{prf:ref}`def-lattice-quotient-map` and {prf:ref}`def-projective-banach-lattice`. An AM-space is a Banach lattice in which $\|x\vee
y\|=\max\{\|x\|,\|y\|\}$ for all positive $x$ and $y$. Lattice homomorphisms between Banach lattices are bounded
({prf:ref}`prop-positive-operators`). Two notions of a unit have to be distinguished ({prf:ref}`def-am-space`). An *order unit* of a Banach
lattice $A$ is an element $u\geq0$ such that every $x\in A$ satisfies $|x|\leq nu$ for some $n\in\mathbb{N}$. An *AM-space with unit $u$* is
an AM-space whose closed unit ball is the order interval $[-u,u]$. Then $u$ is an order unit, but an AM-space with an order unit need not
have a unit in this second sense. The *positive unit ball* of a Banach lattice $A$ is the set of all $x\in A$ with $x\geq0$ and
$\|x\|\leq1$. A *section* of a lattice quotient map $q\colon E\to F$ is a linear map $S\colon F\to E$ with $qS=\mathrm{id}_F$.

(sec-am-scalar-replacement)=
## Summands that are AM-spaces with a unit

:::{prf:theorem} Replacing summands with a unit by scalars
:label: thm-scalar-replacement

Let $\Gamma$ be a set, $I\subseteq\Gamma$, and $\rho$ an absolute norm on $c_{00}(\Gamma)$. Let $(X_i)_{i\in\Gamma}$ be a family of Banach
lattices such that for every $i\in I$ the Banach lattice $X_i$ is an AM-space with a unit $u_i$ and $X_i\neq\{0\}$. Let $Y_i=\mathbb{R}$ for
$i\in I$ and $Y_i=X_i$ for $i\in\Gamma\setminus I$, and let

$$
 X=\Bigl(\bigoplus_{i\in\Gamma}X_i\Bigr)_\rho,\qquad Y=\Bigl(\bigoplus_{i\in\Gamma}Y_i\Bigr)_\rho .
$$

For $y\in Y$ let $a(y)$ be the family with the members $a(y)_i=y_iu_i$ for $i\in I$ and $a(y)_i=y_i$ for $i\in\Gamma\setminus I$. For
$i\in\Gamma$ let $\iota_i\colon X_i\to X$ be the embedding of the $i$-th summand, that is, $\iota_i(v)$ has the $i$-th member $v$ and all
other members $0$.

1. $a$ is an isometric lattice homomorphism of $Y$ into $X$.
1. Let $q\colon E\to F$ be a lattice quotient map and $T\colon X\to F$ a lattice homomorphism such that $T\iota_i\colon X_i\to F$ has a lift
   along $q$ for every $i\in I$. Then $\|Ta\|=\|T\|$, and for every real number $C\geq0$ the map $T$ has a lift of norm at most $C$ along
   $q$ if and only if $Ta$ has one.
:::

In (2) nothing is assumed about the norms of the lifts of the maps $T\iota_i$.

:::{prf:proof}
(1) Let $i\in I$. Since $u_i\in[-u_i,u_i]$, we have $\|u_i\|\leq1$. There is $v\in X_i$ with $\|v\|=1$, and $|v|\leq u_i$ gives
$\|u_i\|\geq1$. So $\|u_i\|=1$ and $\|y_iu_i\|=|y_i|$. The conditions and the norm in the definition of an absolute sum depend only on the
norms of the members of a family. Hence $a(y)\in X$ and $\|a(y)\|=\|y\|$ for $y\in Y$. The operations are formed coordinatewise and
$u_i\geq0$, so $a$ is a lattice homomorphism.

(2) The maps $T$ and $Ta$ are bounded, since they are lattice homomorphisms ({prf:ref}`prop-positive-operators`). For $x\in X$ let $\nu(x)$
be the family with the members $\nu(x)_i=\|x_i\|$ for $i\in I$ and $\nu(x)_i=|x_i|$ for $i\in\Gamma\setminus I$. Then $\nu(x)\in Y$,
$\nu(x)\geq0$, and

$$
 |x|\leq a(\nu(x)),\qquad \|\nu(x)\|=\|x\|,
$$ (eq-scalar-replacement-domination)

since $|x_i|\leq\|x_i\|u_i$ for $i\in I$. It follows that $|Tx|=T|x|\leq Ta(\nu(x))$ and $\|Tx\|\leq\|Ta\|\,\|x\|$. So $\|T\|\leq\|Ta\|$,
and $\|Ta\|\leq\|T\|$ by (1).

If $S$ is a lift of $T$ with $\|S\|\leq C$, then $Sa$ is a lift of $Ta$ with $\|Sa\|\leq C$ by (1). Conversely, let $R\colon Y\to E$ be a
lift of $Ta$ with $\|R\|\leq C$. For $i\in I$ let $e_i\in Y$ be the family with $i$-th member $1$ and all other members $0$, let
$b_i=Re_i\in E_+$, let $U_i\colon X_i\to E$ be a lift of $T\iota_i$, and let

$$
 h_i=U_iu_i\in E_+,\qquad c_i=h_i\wedge b_i .
$$

Then $q(h_i)=T\iota_iu_i=Ta(e_i)=q(b_i)$, so $q(c_i)=q(h_i)\wedge q(b_i)=q(h_i)$. We construct a lattice homomorphism $V_i\colon X_i\to E$
with

$$
 qV_i=T\iota_i,\qquad |V_iv|\leq\|v\|\,b_i\quad(v\in X_i).
$$ (eq-scalar-replacement-block)

For $v\in X_i$ we have $|v|\leq\|v\|u_i$, so $|U_iv|=U_i|v|\leq\|v\|h_i$. If $h_i=0$, then $U_i=0$ and $T\iota_i=qU_i=0$, and we take
$V_i=0$. Let $h_i\neq0$. Then $U_i$ maps $X_i$ into the principal ideal $E_{h_i}$ of $E$. By {prf:ref}`prop-principal-ideals`(1) and
{prf:ref}`thm-kakutani-am` there are a compact Hausdorff space $K_i$ and a lattice isomorphism of $E_{h_i}$ onto $C(K_i)$ that maps $h_i$ to
the constant function $1$. We identify the two spaces. The element $c_i$ is a function with $0\leq c_i\leq1$. Let $V_iv=c_i\cdot U_iv$ be
the product in $C(K_i)$. Since multiplication by a nonnegative function is a lattice homomorphism of $C(K_i)$ and $E_{h_i}$ is a vector
sublattice of $E$, the map $V_i\colon X_i\to E$ is a lattice homomorphism. From $|U_iv|\leq\|v\|\cdot1$ in $C(K_i)$ we get

$$
 |V_iv|\leq\|v\|\,c_i\leq\|v\|\,b_i,\qquad |U_iv-V_iv|=(1-c_i)|U_iv|\leq\|v\|(h_i-c_i).
$$

Since $q(h_i-c_i)=0$, the second inequality implies that $q(U_iv)=q(V_iv)$. This proves {eq}`eq-scalar-replacement-block`. For
$i\in\Gamma\setminus I$ let $V_iv=R(e_i(v))$, where $e_i(v)\in Y$ is the family with $i$-th member $v\in X_i$ and all other members $0$.
Then $V_i$ is a lattice homomorphism, and $qV_iv=Ta(e_i(v))=T\iota_iv$.

Let $X_0$ be the set of the families of finite support in $X$, and let $Vx=\sum_iV_ix_i$ for $x\in X_0$. If $i\neq k$, then $V_ix_i$ and
$V_kx_k$ are disjoint. Indeed $|V_ix_i|\leq Rz_i$, where $z_i\in Y$ is the family whose $i$-th member is $\nu(x)_i$ and whose other members
are $0$, and $Rz_i\wedge Rz_k=R(z_i\wedge z_k)=0$. By {prf:ref}`prop-vector-lattice-rules`(4) and (5), applied repeatedly,

$$
 |Vx|=\sum_i|V_ix_i|=\sum_iV_i|x_i|=V|x|,\qquad |Vx|\leq\sum_iRz_i=R(\nu(x))
$$

for $x\in X_0$. So $V$ is a lattice homomorphism on the vector lattice $X_0$ ({prf:ref}`prop-lattice-homomorphisms`), and
$\|Vx\|\leq\|R\|\,\|\nu(x)\|=\|R\|\,\|x\|$ by {eq}`eq-scalar-replacement-domination`. Since $X_0$ is dense in $X$
({prf:ref}`prop-absolute-sum-rules`(1)) and $E$ is complete, $V$ extends to a bounded linear map $S\colon X\to E$ with $\|S\|\leq\|R\|\leq
C$. The modulus is continuous, so $|Sx|=S|x|$ for all $x\in X$, and $S$ is a lattice homomorphism. On $X_0$ we have
$qVx=\sum_iT\iota_ix_i=Tx$, and hence $qS=T$ by continuity.
:::

:::{prf:lemma} Pullback of a lattice quotient map
:label: lem-quotient-map-pullback

Let $X$ and $Y$ be Banach lattices, let $a\colon Y\to X$ and $r\colon X\to Y$ be contractive lattice homomorphisms with $ra=\mathrm{id}_Y$,
and let $q'\colon E'\to Y$ be a lattice quotient map. Then

$$
 W=\{(x,e)\in X\oplus_\infty E':r(x)=q'(e)\}
$$

is a closed vector sublattice of $X\oplus_\infty E'$, and $p(x,e)=x$ defines a lattice quotient map $p\colon W\to X$. If $X$ and $E'$ are
separable, then so is $W$. If $S\colon X\to W$ is a bounded linear map with $pS=\mathrm{id}_X$, then there is a bounded linear map $S'\colon
Y\to E'$ with $q'S'=\mathrm{id}_Y$ and $\|S'\|\leq\|S\|$, and $S'$ is positive if $S$ is.
:::

:::{prf:proof}
Since $r$ and $q'$ are continuous lattice homomorphisms, $W$ is a closed linear subspace that contains $(x\vee x',e\vee e')$ and $(x\wedge
x',e\wedge e')$ with $(x,e)$ and $(x',e')$. So $W$ is a Banach lattice, and $p$ is a contractive lattice homomorphism. If $x\in X$ and
$\|x\|<1$, then $\|r(x)\|<1$, and there is $e\in E'$ with $\|e\|<1$ and $q'(e)=r(x)$. Then $(x,e)\in W$ has norm less than $1$, and
$p(x,e)=x$. So $p$ is a lattice quotient map. If $X$ and $E'$ are separable, then the metric space $X\oplus_\infty E'$ is separable, and so
is its subspace $W$ ({prf:ref}`thm-separable-metric-spaces`).

Let $\pi\colon W\to E'$, $\pi(x,e)=e$. This is a contractive lattice homomorphism with $q'\pi=rp$. For $S$ as in the statement let $S'=\pi
Sa$. Then $q'S'=rpSa=ra=\mathrm{id}_Y$ and $\|S'\|\leq\|S\|$, and $S'$ is positive if $S$ is.
:::

:::{prf:corollary} Admissible factors
:label: cor-scalar-replacement-factors

Let $\Gamma$, $I$, $\rho$, $(X_i)_{i\in\Gamma}$, $X$, and $Y$ be as in {prf:ref}`thm-scalar-replacement`, so that $Y$ arises from $X$ if the
summands $X_i$ with $i\in I$, which are AM-spaces with a unit, are replaced by $\mathbb{R}$.

1. If $X_i$ is $\infty$-projective for every $i\in I$, then $X$ and $Y$ have the same admissible factors. If $X_i$ is $\infty$-projective
   for separable Banach lattices for every $i\in I$, then $X$ and $Y$ have the same admissible factors for separable Banach lattices.
1. Let $q'\colon E'\to Y$ be a lattice quotient map and $C\geq0$ a real number such that every bounded linear map $S'\colon Y\to E'$ with
   $q'S'=\mathrm{id}_Y$ satisfies $\|S'\|>C$. Then there is a lattice quotient map $p\colon W\to X$ such that every bounded linear map
   $S\colon X\to W$ with $pS=\mathrm{id}_X$ satisfies $\|S\|>C$. If $X$ and $E'$ are separable, then $W$ can be chosen separable.
1. An AM-space with a unit that is $\infty$-projective is $1^+$-projective. An AM-space with a unit that is $\infty$-projective for
   separable Banach lattices is $1^+$-projective for separable Banach lattices.
:::

:::{prf:proof}
Let $a\colon Y\to X$ be the map of {prf:ref}`thm-scalar-replacement`. For $i\in I$ the Banach lattice $X_i$ is isometrically lattice
isomorphic to $C(K_i)$ for a compact Hausdorff space $K_i\neq\emptyset$, and $u_i$ corresponds to the constant function $1$
({prf:ref}`thm-kakutani-am`). The evaluation at a point of $K_i$ gives a contractive lattice homomorphism $\chi_i\colon X_i\to\mathbb{R}$
with $\chi_i(u_i)=1$. Let $r(x)_i=\chi_i(x_i)$ for $i\in I$ and $r(x)_i=x_i$ for $i\in\Gamma\setminus I$. By
{prf:ref}`prop-absolute-sum-rules`(7) this defines a contractive lattice homomorphism $r\colon X\to Y$, and $ra=\mathrm{id}_Y$.

(1) Let $\lambda$ be an admissible factor of $Y$, $q\colon E\to F$ a lattice quotient map, and $T\colon X\to F$ a lattice homomorphism. The
maps $T\iota_i$, $i\in I$, have lifts along $q$, because $X_i$ is $\infty$-projective, and $Ta$ has a lift of norm at most
$\lambda\|Ta\|=\lambda\|T\|$. By {prf:ref}`thm-scalar-replacement`(2) the map $T$ has a lift of norm at most $\lambda\|T\|$. So $\lambda$ is
an admissible factor of $X$. Conversely, every admissible factor of $X$ is one of $Y$ by {prf:ref}`lem-projective-retract` for the maps $a$
and $r$, whose norms are at most $1$. If only separable Banach lattices $E$ are considered, the same arguments prove the second statement.

(2) This is {prf:ref}`lem-quotient-map-pullback` for the maps $a$ and $r$.

(3) The Banach lattice $\{0\}$ is $1$-projective. For an AM-space $B\neq\{0\}$ with a unit apply (1) to a set $\Gamma=I$ with one element,
to $X_i=B$, and to the norm $\rho(t)=|t|$. Then $X=B$ and $Y=\mathbb{R}$, which is $1^+$-projective by
{prf:ref}`cor-finite-dimensional-projective`.
:::

In particular, if all summands of $X$ are $\infty$-projective AM-spaces with a unit and different from $\{0\}$, then the admissible factors
of $X$ depend only on the set $\Gamma$ and the norm $\rho$. For a non-empty finite set $\Gamma$ they are the numbers $\lambda>1$, because
$Y$ is then a finite-dimensional Banach lattice different from $\{0\}$ ({prf:ref}`cor-finite-dimensional-projective` and
{prf:ref}`prop-factor-one`).

:::{prf:example} Continuous functions on a cube
:label: ex-cube-and-ell-one

Let $\Gamma$ be a set. The compact Hausdorff space $[0,1]^\Gamma$ ({prf:ref}`thm-tychonoff`) is an absolute neighbourhood retract. Indeed,
let it be a subspace of a compact Hausdorff space $L$. It is closed in $L$, and $L$ is normal ({prf:ref}`thm-compact-normal`). By
{prf:ref}`thm-tietze-extension` the coordinate functions have continuous extensions $L\to[0,1]$, and these are the coordinates of a
continuous map $L\to[0,1]^\Gamma$ that is the identity on $[0,1]^\Gamma$. By {prf:ref}`thm-projective-continuous-functions` the Banach
lattice $C([0,1]^\Gamma)$ is $1^+$-projective.

The space $\ell^1$ has no order unit. If $u\in\ell^1$ and $u\geq0$, there are indices $n_1<n_2<\cdots$ with $u_{n_k}\leq4^{-k}$, and for
$x=\sum_k2^{-k}e_{n_k}$ there is no $n\in\mathbb{N}$ with $x\leq nu$. It is $1^+$-projective by {prf:ref}`thm-ell-one-sums`(1), applied to
countably many summands $\mathbb{R}$. By {prf:ref}`cor-sums-without-order-units`(2) the admissible factors of
$\mathbb{R}\oplus_\infty\ell^1$ are exactly the numbers $\lambda>2$. By {prf:ref}`cor-scalar-replacement-factors`(1), in which the first of
the two summands is replaced by $\mathbb{R}$, the same is true for $C([0,1]^\Gamma)\oplus_\infty\ell^1$. If $\Gamma$ is uncountable, this
Banach lattice is not separable, since any two different coordinate functions on $[0,1]^\Gamma$ have distance $1$.
:::

(sec-directed-sets-projectivity)=
## Upper bounds of directed sets

:::{prf:proposition} Positive sections and directed sets
:label: prop-directed-set-quotient

Let $X\neq\{0\}$ be a Banach lattice. There are a Banach lattice $E$, which is separable if $X$ is separable, and a lattice quotient map
$q\colon E\to X$ with the following property. If $S\colon X\to E$ is a positive linear map with $qS=\mathrm{id}_X$ and $\mathcal{D}\subseteq
X_+$ is a norm bounded, upward directed set that contains an element different from $0$, then $\mathcal{D}$ has an upper bound $b\in X$ with

$$
 \|b\|<\sup_{d\in\mathcal{D}}\|Sd\|\leq\|S\|\sup_{d\in\mathcal{D}}\|d\| .
$$
:::

:::{prf:proof}
Let $\Gamma$ be a dense subset of the closed unit ball of $X$, countable if $X$ is separable. By {prf:ref}`prop-free-projective`(2) there is
a lattice quotient map $p\colon\mathrm{FBL}(\Gamma)\to X$, and $\mathrm{FBL}(\Gamma)\neq\{0\}$ since $X\neq\{0\}$. Let
$E=c(\mathrm{FBL}(\Gamma))$ be the Banach lattice of the convergent sequences $u=(u_k)_{k\in\mathbb{N}}$ in $\mathrm{FBL}(\Gamma)$ with the
norm $\|u\|=\sup_k\|u_k\|+\sum_k2^{-k}\|u_k\|$ of {prf:ref}`prop-factor-one`, and let $q(u)=p(\lim_ku_k)$. As a composition of two lattice
quotient maps, $q$ is a lattice quotient map. If $X$ is separable, then $\mathrm{FBL}(\Gamma)$ is separable by
{prf:ref}`prop-free-lattice-truncations`(5), and so is $E$.

Let $S$ and $\mathcal{D}$ be as in the statement. By {prf:ref}`prop-positive-operators` the map $S$ is bounded, so that
$M=\sup_{d\in\mathcal{D}}\|Sd\|$ is finite. Choose $d_0\in\mathcal{D}$ with $d_0\neq0$, and let $\mathcal{D}_0$ be the set of all
$d\in\mathcal{D}$ with $d\geq d_0$. Since $\mathcal{D}$ is upward directed, so is $\mathcal{D}_0$, and every element of $\mathcal{D}$ lies
below an element of $\mathcal{D}_0$. From $qSd_0=d_0\neq0$ we get $Sd_0\neq0$, and hence

$$
 \delta=\sum_{k=1}^\infty2^{-k}\|(Sd_0)_k\|>0 .
$$

For $d\in\mathcal{D}_0$ we have $(Sd)_k\geq(Sd_0)_k\geq0$ for all $k$, and therefore

$$
 \bigl\|\lim_k(Sd)_k\bigr\|+\delta\leq\sup_k\|(Sd)_k\|+\sum_{k=1}^\infty2^{-k}\|(Sd)_k\|=\|Sd\|\leq M .
$$

The elements $\lim_k(Sd)_k$ with $d\in\mathcal{D}_0$ form an upward directed set of positive elements of $\mathrm{FBL}(\Gamma)$ whose norms
are at most $M-\delta$. By {prf:ref}`cor-free-strong-nakano` it has an upper bound $v$ with $\|v\|\leq M-\delta$. Let $b=p(v)$. For
$d\in\mathcal{D}_0$ we have $d=qSd=p(\lim_k(Sd)_k)\leq b$. So $b$ is an upper bound of $\mathcal{D}_0$ and of $\mathcal{D}$, and
$\|b\|\leq\|v\|\leq M-\delta<M$.
:::

One lattice quotient map $q$ serves here for all sets $\mathcal{D}$. A lift of $\mathrm{id}_X$ along $q$ is a positive linear map $S$ with
$qS=\mathrm{id}_X$. So the proposition gives lower bounds for the admissible factors of $X$, and these are bounds for the norms of all
positive sections, not only of those that are lattice homomorphisms.

:::{prf:proposition} The $1^+$-projective AM-spaces
:label: prop-projective-am-unit

Let $A\neq\{0\}$ be an AM-space.

1. If $A$ is $1^+$-projective, then $A$ is an AM-space with a unit.
1. $A$ is $1^+$-projective if and only if it is isometrically lattice isomorphic to $C(K)$ for a non-empty compact Hausdorff space $K$ that
   is an absolute neighbourhood retract.
:::

:::{prf:proof}
(1) The positive unit ball $\mathcal{D}$ of $A$ is upward directed, because $A$ is an AM-space. Let $q\colon E\to A$ be the lattice quotient
map of {prf:ref}`prop-directed-set-quotient`. For $n\in\mathbb{N}$ there is a lift $S$ of $\mathrm{id}_A$ along $q$ with
$\|S\|\leq1+\frac1n$, and so $\mathcal{D}$ has an upper bound $h_n$ with $\|h_n\|\leq1+\frac1n$. Let $m,n\in\mathbb{N}$. Since
$\frac{n}{n+1}h_n\in\mathcal{D}$, we have $\frac{n}{n+1}h_n\leq h_m$, and hence

$$
 h_n-h_m\leq\tfrac1{n+1}h_n,\qquad \|(h_n-h_m)^+\|\leq\tfrac1{n+1}\bigl(1+\tfrac1n\bigr)=\tfrac1n .
$$

By symmetry $\|(h_n-h_m)^-\|\leq\frac1m$. As $|x|=x^+\vee x^-$ for $x\in A$, the norm of $h_n-h_m$ is at most $\max\{\frac1n,\frac1m\}$. So
$(h_n)$ converges to an element $u$ with $\|u\|\leq1$. Since $A_+$ is closed, $u$ is an upper bound of $\mathcal{D}$. If $\|x\|\leq1$, then
$|x|\in\mathcal{D}$ and $|x|\leq u$. Conversely, $|x|\leq u$ implies $\|x\|\leq\|u\|\leq1$. So the closed unit ball of $A$ is $[-u,u]$.

(2) By (1) and {prf:ref}`thm-kakutani-am` a $1^+$-projective AM-space $A\neq\{0\}$ is isometrically lattice isomorphic to $C(K)$ for a
compact Hausdorff space $K\neq\emptyset$. For these spaces the claim is {prf:ref}`thm-projective-continuous-functions`.
:::

:::{prf:corollary} Infinite sums with the maximum norm
:label: cor-infinite-maximum-sums

Let $(X_i)_{i\in\Gamma}$ be a family of Banach lattices such that $X_i\neq\{0\}$ for infinitely many $i\in\Gamma$.

1. The $c_0$-sum $(\bigoplus_{i\in\Gamma}X_i)_{c_0}$ is not $\infty$-projective. If all $X_i$ are separable, it is not $\infty$-projective
   for separable Banach lattices.
1. The $\ell^\infty$-sum $(\bigoplus_{i\in\Gamma}X_i)_{\ell^\infty}$ is not $\infty$-projective.
:::

:::{prf:proof}
Both sums are Banach lattices for the coordinatewise order and the norm $\sup_i\|x_i\|$ ({prf:ref}`thm-lp-sum-complete`). Let
$i_1,i_2,\dots$ be different indices with $X_{i_k}\neq\{0\}$, and let $a_k\in X_{i_k}$ with $a_k\geq0$ and $\|a_k\|=1$.

(1) Let $X$ be the $c_0$-sum. It is the absolute sum for the maximum norm on $c_{00}(\Gamma)$. Let $d_n\in X$ be the family with the member
$a_k$ at $i_k$ for $k\leq n$ and all other members $0$. The set $\mathcal{D}=\{d_n:n\in\mathbb{N}\}$ is upward directed, and $\|d_n\|=1$. If
$b\in X$ were an upper bound of $\mathcal{D}$, then $b_{i_k}\geq a_k$ and $\|b_{i_k}\|\geq1$ for all $k\in\mathbb{N}$, which is impossible
for an element of the $c_0$-sum. By {prf:ref}`prop-directed-set-quotient` there is a lattice quotient map onto $X$ along which
$\mathrm{id}_X$ has no lift. So $X$ is not $\infty$-projective.

Let all $X_i$ be separable. The sum over the countable set $\{i_k:k\in\mathbb{N}\}$ is separable ({prf:ref}`prop-absolute-sum-rules`(5)) and
not $\infty$-projective. By {prf:ref}`lem-separable-quotient`(3) it is not $\infty$-projective for separable Banach lattices, and by
{prf:ref}`prop-absolute-sum-rules`(4) neither is $X$.

(2) Let $X$ be the $\ell^\infty$-sum, and suppose that it is $\infty$-projective. By {prf:ref}`prop-free-projective`(2) there are a set
$\Delta$ and a lattice quotient map $p\colon\mathrm{FBL}(\Delta)\to X$. Let $S\colon X\to\mathrm{FBL}(\Delta)$ be a lift of $\mathrm{id}_X$
along $p$. For $t\in\ell^\infty$ let $J(t)\in X$ be the family with the member $t_ka_k$ at $i_k$ for $k\in\mathbb{N}$ and all other members
$0$. Then $J\colon\ell^\infty\to X$ is an isometric lattice homomorphism, and $\|SJ(t)\|\geq\|pSJ(t)\|=\|J(t)\|=\|t\|$ for all
$t\in\ell^\infty$. This contradicts {prf:ref}`prop-free-no-ell-infinity`.
:::

(sec-weighted-maximum-norms)=
## Weighted maximum norms

:::{prf:definition} Weights
:label: def-weight-ratio

Let $K$ be a non-empty compact Hausdorff space. A *weight* on $K$ is an upper semicontinuous function $w\colon K\to(0,\infty)$ with
$\inf_{x\in K}w(x)>0$. The *weighted maximum norm* of $w$ is the function

$$
 N_w(f)=\sup_{x\in K}w(x)|f(x)|\qquad(f\in C(K)).
$$

The *lower envelope* $w_*\colon K\to(0,\infty)$ and the *ratio* $r(w)$ of $w$ are defined by

$$
 w_*(x)=\sup\Bigl\{\inf_{y\in U}w(y):U\subseteq K\text{ open},\ x\in U\Bigr\},\qquad
 r(w)=\sup_{x\in K}\frac{w(x)}{w_*(x)} .
$$

These names are used on this page and on the pages that cite this definition.
:::

:::{prf:lemma} The ratio of a weight
:label: lem-weight-envelope

Let $w$ be a weight on a non-empty compact Hausdorff space $K$.

1. $w$ is bounded, $w_*$ is lower semicontinuous, and $0<\inf_{y\in K}w(y)\leq w_*(x)\leq w(x)$ for all $x\in K$.
1. $w/w_*$ is upper semicontinuous, and there is $x\in K$ with $w(x)/w_*(x)=r(w)$. In particular $1\leq r(w)<\infty$.
1. $r(w)=1$ if and only if $w=w_*$, and if and only if $w$ is continuous.
:::

:::{prf:proof}
An upper semicontinuous function on a non-empty compact space has a greatest value. This is {prf:ref}`thm-semicontinuous-minimum`(1) for the
opposite order.

(1) So $w$ is bounded. The inequalities follow from the definition of $w_*$, with $U=K$ for the second one. If $w_*(x)>c$, then $\inf_{y\in
U}w(y)>c$ for some open set $U$ with $x\in U$, and $w_*>c$ on $U$. So $w_*$ is lower semicontinuous.

(2) Let $w(x)/w_*(x)<c$. There are real numbers $s>w(x)$ and $t$ with $0<t<w_*(x)$ and $s/t<c$. On the open set $\{w<s\}\cap\{w_*>t\}$,
which contains $x$, we have $w/w_*<s/t<c$. So $w/w_*$ is upper semicontinuous and has a greatest value. This value is $r(w)$, and it is at
least $1$ since $w_*\leq w$.

(3) Since $w_*\leq w$, we have $r(w)=1$ if and only if $w=w_*$. In this case $w$ is upper and lower semicontinuous, and hence continuous
({prf:ref}`prop-semicontinuity-criteria`(2)). Conversely, let $w$ be continuous, $x\in K$, and $\varepsilon>0$. There is an open set $U$
with $x\in U$ and $w>w(x)-\varepsilon$ on $U$, so that $w_*(x)\geq w(x)-\varepsilon$. Hence $w_*=w$.
:::

:::{prf:proposition} AM-norms on spaces of continuous functions
:label: prop-weighted-am-norms

Let $K$ be a non-empty compact Hausdorff space.

1. Let $w$ be a weight on $K$. Then $N_w$ is a lattice norm on $C(K)$ that is equivalent to $\|\cdot\|_\infty$, and $(C(K),N_w)$ is an
   AM-space. For every $x\in K$

   $$
    \sup\{f(x):f\in C(K),\ f\geq0,\ N_w(f)\leq1\}=\frac1{w(x)} .
   $$

   In particular different weights have different norms.
1. If $N$ is a norm on the vector lattice $C(K)$ for which $(C(K),N)$ is an AM-space, then $N=N_w$ for exactly one weight $w$ on $K$, namely
   for

   $$
    w(x)=\inf\Bigl\{\frac{N(g)}{g(x)}:g\in C(K),\ g\geq0,\ g(x)>0\Bigr\}\qquad(x\in K).
   $$
1. Every AM-space $A\neq\{0\}$ with an order unit is isometrically lattice isomorphic to $(C(K'),N_w)$ for some non-empty compact Hausdorff
   space $K'$ and some weight $w$ on $K'$.
:::

:::{prf:proof}
(1) Let $m=\inf_Kw$ and $M=\sup_Kw$. Then $0<m\leq M<\infty$ by {prf:ref}`lem-weight-envelope`(1), and $m\|f\|_\infty\leq N_w(f)\leq
M\|f\|_\infty$ for $f\in C(K)$. So $N_w$ is an equivalent norm, and $(C(K),N_w)$ is complete. It is a lattice norm, and for $f,g\geq0$

$$
 N_w(f\vee g)=\sup_{x\in K}\max\{w(x)f(x),w(x)g(x)\}=\max\{N_w(f),N_w(g)\}.
$$

Let $x\in K$. If $f\geq0$ and $N_w(f)\leq1$, then $f(x)\leq1/w(x)$. Let $c>w(x)$. The set $\{w<c\}$ is open and contains $x$. By
{prf:ref}`thm-compact-normal` and {prf:ref}`thm-urysohn-lemma` there is a continuous function $\varphi\colon K\to[0,1]$ with $\varphi(x)=1$
that vanishes outside $\{w<c\}$. Then $f=\varphi/c$ satisfies $wf\leq1$ on $K$, and $f(x)=1/c$. Since $c>w(x)$ is arbitrary, the supremum is
$1/w(x)$. So $w$ is determined by $N_w$.

(2) By {prf:ref}`prop-positive-operators` the norms $N$ and $\|\cdot\|_\infty$ are equivalent, so there are numbers $0<m\leq M$ with
$m\|f\|_\infty\leq N(f)\leq M\|f\|_\infty$ for $f\in C(K)$. If $g\geq0$ and $g(x)>0$, then $N(g)\geq m\|g\|_\infty\geq mg(x)$. Together with
the function $g=1$ this gives $m\leq w(x)\leq M$. If $w(x)<c$, there is $g\geq0$ with $g(x)>0$ and $N(g)<cg(x)$, and then $w(y)\leq
N(g)/g(y)<c$ for all $y$ in the open set $\{g>N(g)/c\}$, which contains $x$. So $w$ is upper semicontinuous, and $w$ is a weight.

If $f\in C(K)$ and $f(x)\neq0$, then $w(x)|f(x)|\leq N(|f|)=N(f)$. So $N_w\leq N$. For the other inequality it is enough to show that
$N(f)<R$ if $f\in C(K)$, $f\geq0$, and $N_w(f)<R$. For every $x\in K$ there is $g_x\in C(K)$ with $g_x\geq0$, $g_x(x)>f(x)$, and $N(g_x)<R$.
If $f(x)=0$, a small positive constant function has these properties. If $f(x)>0$, then $w(x)<R/f(x)$, and there is $g\geq0$ with $g(x)>0$
and $N(g)/g(x)<R/f(x)$. Then $f(x)/g(x)<R/N(g)$, and we take $g_x=tg$ with a number $t$ between these two. The open sets $\{g_x>f\}$ cover
the compact space $K$, so there are $x_1,\dots,x_n\in K$ with $f\leq g_{x_1}\vee\dots\vee g_{x_n}$. Since $(C(K),N)$ is an AM-space,

$$
 N(f)\leq\max\{N(g_{x_1}),\dots,N(g_{x_n})\}<R .
$$

Hence $N=N_w$. By (1) no other weight has this norm.

(3) Let $u$ be an order unit of $A$. By {prf:ref}`prop-principal-ideals`(1) and (2) the vector lattice $A=A_u$ with the norm $\|\cdot\|_u$
is an AM-space with unit $u$, and $\|\cdot\|_u$ is equivalent to the norm of $A$. By {prf:ref}`thm-kakutani-am` there is a lattice
isomorphism $V$ of $A$ onto $C(K')$ for a compact Hausdorff space $K'$, and $K'\neq\emptyset$ since $A\neq\{0\}$. Then $N(f)=\|V^{-1}f\|$ is
a norm on $C(K')$ for which $(C(K'),N)$ is an AM-space, and (2) applies.
:::

:::{prf:lemma} Upper bounds of the positive unit ball
:label: lem-weight-upper-bounds

Let $w$ be a weight on a non-empty compact Hausdorff space $K$, and let $B$ be the set of all $f\in C(K)$ with $f\geq0$ and $N_w(f)\leq1$.

1. If $h\in C(K)$ is an upper bound of $B$, then $h\geq1/w_*$ and $N_w(h)\geq r(w)$.
1. Let $d>r(w)$. There is a continuous function $g\colon K\to(0,\infty)$ with

   $$
    \frac{w(x)}d<g(x)<w_*(x)\qquad(x\in K).
   $$ (eq-weight-insertion)

   Every such $g$ is a weight on $K$, the function $1/g$ is an upper bound of $B$ with $N_w(1/g)\leq d$, we have $N_g\leq N_w\leq d\,N_g$,
   and $f\mapsto gf$ is an isometric lattice isomorphism of $(C(K),N_g)$ onto $C(K)$.
1. $r(w)$ is the infimum of the norms of the upper bounds of the positive unit ball of $(C(K),N_w)$. So $r(w)=r(v)$ if $v$ is a weight on a
   compact Hausdorff space $L$ and the Banach lattices $(C(K),N_w)$ and $(C(L),N_v)$ are isometrically lattice isomorphic.
1. The Banach lattice $(C(K),N_w)$ is an AM-space with a unit if and only if $w$ is continuous. Then its unit is $1/w$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-weighted-am-norms`(1) we have $h\geq1/w$. Let $x\in K$. For every open set $U$ with $x\in U$

$$
 \sup_{y\in U}h(y)\geq\sup_{y\in U}\frac1{w(y)}=\frac1{\inf_{y\in U}w(y)}\geq\frac1{w_*(x)} .
$$

Since $h$ is continuous, the infimum of the left side over all $U$ is $h(x)$. So $h\geq1/w_*$, and $N_w(h)\geq\sup_Kw/w_*=r(w)$.

(2) We have $w/d<w_*$ on $K$, because $w/w_*\leq r(w)<d$. For $x\in K$ choose a real number $t_x$ with $w(x)/d<t_x<w_*(x)$. The set
$U_x=\{y\in K:w(y)/d<t_x<w_*(y)\}$ contains $x$, and it is open, since $w$ is upper semicontinuous and $w_*$ is lower semicontinuous
({prf:ref}`lem-weight-envelope`(1)). So $K=U_{x_1}\cup\dots\cup U_{x_n}$ for some points $x_1,\dots,x_n$. By {prf:ref}`thm-compact-normal`
and {prf:ref}`thm-partition-of-unity-normal`(1) there are continuous functions $\varphi_1,\dots,\varphi_n\colon K\to[0,1]$ with sum $1$ such
that $\varphi_k$ vanishes outside $U_{x_k}$. Let $g=\sum_kt_{x_k}\varphi_k$. For $y\in K$ the value $g(y)$ is a convex combination of
numbers $t_{x_k}$ with $y\in U_{x_k}$, all of which lie strictly between $w(y)/d$ and $w_*(y)$. This proves {eq}`eq-weight-insertion`.

Let $g$ be as in {eq}`eq-weight-insertion`. It is a weight, since it is continuous and has a positive least value on the compact space $K$.
For $f\in B$ we have $f\leq1/w\leq1/w_*\leq1/g$, and $N_w(1/g)=\sup_Kw/g\leq d$. From $g<w_*\leq w<dg$ we get $N_g\leq N_w\leq dN_g$. The
map $f\mapsto gf$ is a lattice isomorphism of $C(K)$ onto itself with the inverse $f\mapsto f/g$, and $\|gf\|_\infty=N_g(f)$.

(3) By (1) every upper bound has norm at least $r(w)$, and by (2) there are upper bounds of norm at most $d$ for every $d>r(w)$. An
isometric lattice isomorphism maps the positive unit ball onto the positive unit ball and preserves upper bounds and norms.

(4) If $w$ is continuous, then $1/w\in C(K)$, and $N_w(f)\leq1$ if and only if $|f|\leq1/w$. So $1/w$ is a unit. An AM-space has at most one
unit, because a unit is the greatest element of the closed unit ball. Conversely, if $u$ is a unit, then $u$ is an upper bound of $B$ with
$N_w(u)\leq1$. By (1) $r(w)\leq1$, and $w$ is continuous by {prf:ref}`lem-weight-envelope`(3).
:::

By {prf:ref}`lem-weight-upper-bounds`(3) every AM-space $A\neq\{0\}$ with an order unit has a ratio $r(w)$ that does not depend on its
representation as $(C(K),N_w)$. It is $1$ exactly if $A$ is an AM-space with a unit, by (4).

(sec-am-space-admissible-factors)=
## The admissible factors of an AM-space

:::{prf:theorem} Admissible factors of AM-spaces
:label: thm-am-space-constant

Let $A\neq\{0\}$ be an AM-space.

1. If $A$ has no order unit, then $A$ is not $\infty$-projective. More precisely, there are a Banach lattice $E$ and a lattice quotient map
   $q\colon E\to A$ for which there is no positive linear map $S\colon A\to E$ with $qS=\mathrm{id}_A$.
1. Let $A$ have an order unit, and let $K$ and $w$ be a non-empty compact Hausdorff space and a weight on $K$ such that $A$ is isometrically
   lattice isomorphic to $(C(K),N_w)$. There are a Banach lattice $E$ and a lattice quotient map $q\colon E\to A$ such that $\|S\|>r(w)$ for
   every positive linear map $S\colon A\to E$ with $qS=\mathrm{id}_A$.
1. Let $A$, $K$, and $w$ be as in (2). If $K$ is an absolute neighbourhood retract, then the admissible factors of $A$ are exactly the
   numbers $\lambda>r(w)$, and the projective distortion of $A$ is $d(A)=r(w)$. If $K$ is not an absolute neighbourhood retract, then $A$ is
   not $\infty$-projective, and $d(A)=\infty$.
1. If $A$ is separable, then $E$ can be chosen separable in (1) and (2), and the admissible factors of $A$ are the same as its admissible
   factors for separable Banach lattices.
:::

:::{prf:proof}
Let $q\colon E\to A$ be the lattice quotient map of {prf:ref}`prop-directed-set-quotient`, where $E$ is separable if $A$ is separable. The
positive unit ball $\mathcal{D}$ of $A$ is upward directed, because $A$ is an AM-space, and it contains elements different from $0$. If
$S\colon A\to E$ is a positive linear map with $qS=\mathrm{id}_A$, then $\mathcal{D}$ has an upper bound $b$ with $\|b\|<\|S\|$.

(1) From $|x|\leq\|x\|b$ for $x\in A$ it follows that $b$ is an order unit. So there is no such map $S$ if $A$ has no order unit. A lift of
$\mathrm{id}_A$ along $q$ would be such a map.

(2) By {prf:ref}`lem-weight-upper-bounds`(3) we have $\|b\|\geq r(w)$, and hence $\|S\|>r(w)$.

(3) We may assume that $A=(C(K),N_w)$. If $\lambda$ is an admissible factor of $A$, then $\mathrm{id}_A$ has a lift of norm at most
$\lambda$ along the map $q$ of (2), so $\lambda>r(w)$.

Let $K$ be an absolute neighbourhood retract and $\lambda>r(w)$. Choose $d$ with $r(w)<d<\lambda$, and let $g$ be a function as in
{prf:ref}`lem-weight-upper-bounds`(2). The Banach lattice $P=(C(K),N_g)$ is isometrically lattice isomorphic to $C(K)$, which is
$1^+$-projective by {prf:ref}`thm-projective-continuous-functions`. So $P$ is $\lambda/d$-projective. The identity maps $A\to P$ and $P\to
A$ have norms at most $1$ and $d$. By {prf:ref}`lem-projective-retract` the number $\lambda$ is an admissible factor of $A$. Moreover
$d(A)\leq d$ by {prf:ref}`prop-projective-distortion`(5), and since $d>r(w)$ can be chosen arbitrarily close to $r(w)$, we get $d(A)\leq
r(w)$. By {prf:ref}`prop-projective-distortion`(2) every number $\lambda>d(A)$ is an admissible factor of $A$ and therefore larger than
$r(w)$. So $d(A)\geq r(w)$.

Let $A$ be $\infty$-projective. The identity map of $C(K)$ is a lattice isomorphism between $A$ and the space $C(K)$ with the maximum norm,
and it is bounded in both directions. By {prf:ref}`lem-projective-retract` $C(K)$ is $\infty$-projective, and by
{prf:ref}`thm-projective-continuous-functions` $K$ is an absolute neighbourhood retract. So if $K$ is not one, then $A$ is not
$\infty$-projective, and $d(A)=\infty$ by {prf:ref}`prop-projective-distortion`(2).

(4) The statement on $E$ was shown above, and the statement on admissible factors is {prf:ref}`lem-separable-quotient`(3).
:::

So the infimum of the admissible factors of $A$, if there are any, is not an admissible factor. If this infimum is $1$, compare
{prf:ref}`prop-factor-one`. For the question whether there is any admissible factor compare {prf:ref}`prop-projective-order-unit`, which
concerns all Banach lattices with an order unit.

:::{prf:example} One point with a larger weight
:label: ex-weighted-interval

Let $c\geq1$, and let $w(0)=c$ and $w(x)=1$ for $0<x\leq1$. The sets $\{w<s\}$ with $s\in\mathbb{R}$ are $\emptyset$, $(0,1]$, and $[0,1]$,
or only $\emptyset$ and $[0,1]$ if $c=1$, so $w$ is a weight on $[0,1]$. By continuity

$$
 N_w(f)=\max\{\|f\|_\infty,c\,|f(0)|\}\qquad(f\in C([0,1])).
$$

Every open set that contains $0$ contains points $x>0$, so $w_*=1$ and $r(w)=c$. The interval $[0,1]$ is an absolute neighbourhood retract
({prf:ref}`ex-convergent-sequences-not-projective`). By {prf:ref}`thm-am-space-constant` the admissible factors of $A_c=(C([0,1]),N_w)$ are
exactly the numbers $\lambda>c$, also for separable Banach lattices, and $d(A_c)=c$. So for every real $c>1$ there is a separable
$\infty$-projective AM-space that is $\lambda$-projective for all $\lambda>c$ but not $c$-projective.

This also shows that {prf:ref}`thm-scalar-replacement` becomes false if its hypothesis on the summands $X_i$ is weakened to the existence of
an order unit $u_i$ of norm $1$. For $c>1$ the constant function $1/c$ is an order unit of $A_c$ of norm $1$. If the theorem were true for
$\Gamma=I$ with one element and $X_i=A_c$, then every admissible factor of $\mathbb{R}$ would be one of $A_c$, as in the proof of
{prf:ref}`cor-scalar-replacement-factors`(1), because $A_c$ is $\infty$-projective. But all numbers $\lambda>1$ are admissible factors of
$\mathbb{R}$ ({prf:ref}`cor-finite-dimensional-projective`).
:::

(sec-finite-sums-weighted-am)=
## Finite sums with weighted AM-spaces

:::{prf:theorem} Finite sums
:label: thm-weighted-am-sums

Let $I$ and $J$ be disjoint finite sets with $I\cup J\neq\emptyset$. For $i\in I$ let $K_i$ be a non-empty compact Hausdorff space that is
an absolute neighbourhood retract, let $w_i$ be a weight on $K_i$, and let $B_i=(C(K_i),N_{w_i})$ and $r_i=r(w_i)$. For $j\in J$ let
$A_j\neq\{0\}$ be a separable $1^+$-projective Banach lattice without an order unit. Let $\rho$ be a normalised absolute norm on
$\mathbb{R}^{I\cup J}$, and let $X$ be the absolute sum of the Banach lattices $B_i$, $i\in I$, and $A_j$, $j\in J$, for the norm $\rho$. We
write the elements of $\mathbb{R}^{I\cup J}$ as pairs $(s,t)$ with $s\in\mathbb{R}^I$ and $t\in\mathbb{R}^J$. Let

$$
 D=\max\Bigl\{\rho\bigl((r_is_i)_{i\in I},0\bigr)+\sum_{j\in J}t_j:\ s\in[0,\infty)^I,\ t\in[0,\infty)^J,\
 \rho(s,t)\leq1\Bigr\}.
$$ (eq-weighted-am-sum-constant)

1. The admissible factors of $X$ are exactly the numbers $\lambda>D$.
1. There are a Banach lattice $E$ and a lattice quotient map $q\colon E\to X$ such that $\|S\|>D$ for every positive linear map $S\colon
   X\to E$ with $qS=\mathrm{id}_X$.
1. If all $B_i$ are separable, then $E$ can be chosen separable in (2), and the admissible factors of $X$ for separable Banach lattices are
   also exactly the numbers $\lambda>D$.
:::

:::{prf:proof}
The maximum in {eq}`eq-weighted-am-sum-constant` exists, because $\rho$ is a norm on a space of finite dimension, so that a continuous
function is considered on a compact set ({prf:ref}`thm-finite-dimensional-norms` and {prf:ref}`thm-heine-borel`). For $x\in X$ we write
$x=(b,a)$ with $b=(b_i)_{i\in I}$ and $a=(a_j)_{j\in J}$. Then $\|x\|=\rho(s,t)$ for $s_i=N_{w_i}(b_i)$ and $t_j=\|a_j\|$. As the expression
in {eq}`eq-weighted-am-sum-constant` is positively homogeneous in $(s,t)$,

$$
 \rho\bigl((r_is_i)_{i\in I},0\bigr)+\sum_{j\in J}t_j\leq D\,\rho(s,t)\qquad(s,t\geq0).
$$ (eq-weighted-am-sum-homogeneous)

*Every $\lambda>D$ is an admissible factor.* Choose $\theta>1$ with $\theta^2D\leq\lambda$, and let $d_i=\theta r_i$ for $i\in I$. By
{prf:ref}`lem-weight-upper-bounds`(2) there are continuous functions $g_i\colon K_i\to(0,\infty)$ with

$$
 N_{g_i}\leq N_{w_i}\leq d_iN_{g_i}\qquad(i\in I).
$$ (eq-weighted-am-sum-blocks)

Let $X'$ be the vector lattice $X$ with the norm

$$
 \|(b,a)\|'=\rho\bigl((d_iN_{g_i}(b_i))_{i\in I},0\bigr)+\sum_{j\in J}\|a_j\| .
$$

We show that $X'$ is $1^+$-projective. The map $f\mapsto d_ig_if$ is an isometric lattice isomorphism of $(C(K_i),d_iN_{g_i})$ onto
$C(K_i)$. So $X'$ is isometrically lattice isomorphic to the sum with the $\ell^1$-norm of the Banach lattices $A_j$, $j\in J$, and, if
$I\neq\emptyset$, of the absolute sum $G$ of the spaces $C(K_i)$, $i\in I$, for the norm $s\mapsto\rho(s,0)$. The spaces $C(K_i)$ are
AM-spaces with a unit, and they are $1^+$-projective by {prf:ref}`thm-projective-continuous-functions`. By
{prf:ref}`cor-scalar-replacement-factors`(1) $G$ has the same admissible factors as $\mathbb{R}^I$ with the norm $s\mapsto\rho(s,0)$, which
is $1^+$-projective by {prf:ref}`cor-finite-dimensional-projective`. The family of the constant functions $1$ is an order unit of $G$, and
hence a quasi-interior point of $G_+$. The cones of the separable Banach lattices $A_j$ have quasi-interior points by
{prf:ref}`prop-principal-ideals`(4). By {prf:ref}`thm-ell-one-sums`(1) $X'$ is $1^+$-projective.

Let $x=(b,a)\in X$, and let $s$ and $t$ be as above. By {eq}`eq-weighted-am-sum-blocks` we have $s_i\leq d_iN_{g_i}(b_i)\leq d_is_i=\theta
r_is_i$. From {prf:ref}`prop-absolute-norm-rules`(1) and (2) we get

$$
 \|x\|=\rho(s,t)\leq\rho(s,0)+\rho(0,t)\leq\rho(s,0)+\sum_{j\in J}t_j\leq\|x\|',
$$

and from {eq}`eq-weighted-am-sum-homogeneous`

$$
 \|x\|'\leq\theta\,\rho\bigl((r_is_i)_{i\in I},0\bigr)+\sum_{j\in J}t_j\leq\theta D\|x\| .
$$

So the identity maps $X\to X'$ and $X'\to X$ have norms at most $\theta D$ and $1$. Since $X'$ is $\theta$-projective,
{prf:ref}`lem-projective-retract` shows that $\theta^2D$ is an admissible factor of $X$, and so is $\lambda$.

*The lattice quotient map in (2).* Let $(s,t)$ be a pair at which the maximum in {eq}`eq-weighted-am-sum-constant` is attained.

Suppose first that $s_i>0$ for some $i\in I$. Let $H$ be the set of all $(b,a)\in X$ with $a=0$. It is a Banach lattice with the norm
$\|b\|=\rho((N_{w_i}(b_i))_{i\in I},0)$, and $H\neq\{0\}$. Let $q_H\colon E_H\to H$ be the lattice quotient map of
{prf:ref}`prop-directed-set-quotient`. We number the set $I\cup J$ such that the elements of $I$ come first, and take for $q\colon E\to X$
the lattice quotient map that {prf:ref}`lem-moving-layers` gives for $q_H$. Let $S\colon X\to E$ be a positive linear map with
$qS=\mathrm{id}_X$. It is bounded ({prf:ref}`prop-positive-operators`). By {prf:ref}`lem-moving-layers`(1) there is a positive linear map
$S_H\colon H\to E_H$ with $q_HS_H=\mathrm{id}_H$ such that

$$
 \|S\|\,\rho\bigl((N_{w_i}(h_i))_{i\in I},t\bigr)\geq\|S_Hh\|+\sum_{j\in J}t_j\qquad(h\in H).
$$ (eq-weighted-am-sum-root)

The set $\mathcal{D}$ of all $h\in H$ with $h\geq0$ and $N_{w_i}(h_i)\leq s_i$ for all $i\in I$ is norm bounded, and it is upward directed,
because the $B_i$ are AM-spaces. It contains elements different from $0$, since some $s_i$ is positive. For $h\in\mathcal{D}$ the left side
of {eq}`eq-weighted-am-sum-root` is at most $\|S\|\rho(s,t)\leq\|S\|$. Let $b\in H$ be an upper bound of $\mathcal{D}$ as in
{prf:ref}`prop-directed-set-quotient`. Then

$$
 \|S\|\geq\sup_{h\in\mathcal{D}}\|S_Hh\|+\sum_{j\in J}t_j>\|b\|+\sum_{j\in J}t_j .
$$

If $s_i>0$, then $b_i/s_i$ is an upper bound of the positive unit ball of $B_i$, and $N_{w_i}(b_i)\geq r_is_i$ by
{prf:ref}`lem-weight-upper-bounds`(1). If $s_i=0$, this inequality is trivial. So $\|b\|\geq\rho((r_is_i)_{i\in I},0)$, and $\|S\|>D$.

Now let $s=0$. Then $D=\sum_jt_j$ is also the maximum of $\sum_jt'_j$ for all $t'\in[0,\infty)^J$ with $\rho(0,t')\leq1$, and
$J\neq\emptyset$ because $D\geq1$. Let $Y$ be the absolute sum of the $A_j$, $j\in J$, for the norm $t'\mapsto\rho(0,t')$. By
{prf:ref}`cor-sums-without-order-units`(1) there are a separable Banach lattice $E'$ and a lattice quotient map $q'\colon E'\to Y$ such that
every bounded linear map $S'\colon Y\to E'$ with $q'S'=\mathrm{id}_Y$ has norm $\|S'\|>D$. Let $y\mapsto(0,y)$ be the embedding of $Y$ into
$X$ and $(b,a)\mapsto a$ the projection of $X$ onto $Y$, which is contractive by {prf:ref}`prop-absolute-norm-rules`(1). By
{prf:ref}`lem-quotient-map-pullback` there is a lattice quotient map $p\colon W\to X$ such that every bounded linear map $S\colon X\to W$
with $pS=\mathrm{id}_X$ has norm $\|S\|>D$. We take $q=p$. This proves (2).

*Conclusion.* If $\lambda$ is an admissible factor of $X$, then $\mathrm{id}_X$ has a lift $S$ with $\|S\|\leq\lambda$ along the map $q$ of
(2), and $\lambda>D$. This completes the proof of (1). If all $B_i$ are separable, then so are $X$ and $H$, and the Banach lattices $E_H$,
$E$, and $W$ above are separable. The statement on admissible factors in (3) is {prf:ref}`lem-separable-quotient`(3).
:::

For the maximum norm $\rho$ we have $D=\max_{i\in I}r_i+|J|$, where the maximum over the empty set is $0$. For the $\ell^1$-norm
$D=\max_{i\in I}r_i$ if $I\neq\emptyset$ and $D=1$ if $I=\emptyset$. If $I$ has only one element $i$, then

$$
 D=\max\Bigl\{r_is_i+\sum_{j\in J}t_j:s_i\geq0,\ t\in[0,\infty)^J,\ \rho(s_i,t)\leq1\Bigr\}=\rho^*(r_i,1,\dots,1)
$$ (eq-weighted-am-one-block)

for the dual norm $\rho^*$ of $\rho$ ({prf:ref}`def-absolute-norm`). If all weights $w_i$ are continuous, then $r_i=1$ for all $i\in I$; for
separable summands compare {prf:ref}`thm-finite-sums-constant` and {prf:ref}`prop-ordered-constant-bounds`(4).

The hypotheses on the summands $B_i$ cannot be omitted. An AM-space without an order unit is not $\infty$-projective, and neither is
$(C(K),N_w)$ if $K$ is not an absolute neighbourhood retract ({prf:ref}`thm-am-space-constant`). By {prf:ref}`prop-absolute-sum-rules`(4) a
sum with such a summand has no admissible factor.

:::{prf:example} Sums of a weighted space and $\ell^1$
:label: ex-weighted-interval-sums

Let $c\geq1$, let $A_c$ be the space $C([0,1])$ with the norm $\max\{\|f\|_\infty,c\,|f(0)|\}$ of {prf:ref}`ex-weighted-interval`, whose
weight has the ratio $c$, and let $1\leq p\leq\infty$ and $\frac1p+\frac1q=1$. Let $X=A_c\times\ell^1$ with the norm
$\bigl\|(\|f\|_{A_c},\|x\|_1)\bigr\|_p$ of a pair $(f,x)$. The space $\ell^1$ is separable and $1^+$-projective, and it has no order unit
({prf:ref}`ex-cube-and-ell-one`). By {prf:ref}`thm-weighted-am-sums` the admissible factors of $X$ are exactly the numbers $\lambda>D$,
where

$$
 D=\max\{cs+t:s,t\geq0,\ \|(s,t)\|_p\leq1\}=\|(c,1)\|_q ,
$$

by Hölder's inequality with its case of equality ({prf:ref}`thm-hoelder-sums`) if $1<p<\infty$. If $p=1$, then $cs+t\leq c(s+t)\leq c$ with
equality for $(s,t)=(1,0)$, and if $p=\infty$, then $cs+t\leq c+1$ with equality for $(s,t)=(1,1)$; compare {eq}`eq-weighted-am-one-block`.
So $D=c$ for $p=1$, $D=\sqrt{c^2+1}$ for $p=2$, and $D=c+1$ for $p=\infty$.
:::

% history

De Pagter and Wickstead showed in 2015 that $K$ is an absolute neighbourhood retract if $C(K)$ is $1^+$-projective for the maximum norm or
for an equivalent norm (Proposition 11.7 of {cite}`DePagterWickstead2015`). Avilés, Martínez-Cervantes, and Rodríguez Abellán proved the
converse for the maximum norm (Theorem 1.4 of {cite}`AvilesMartinezCervantesRodriguezAbellan2020`). These authors and Rueda Zoca observed
that the property of being $\infty$-projective does not change if an equivalent norm is chosen, and they used this for the free Banach
lattice generated by a lattice with a least and a greatest element, which is lattice isomorphic to a space $C(K)$ (p. 2077 of
{cite}`AvilesMartinezCervantesRodriguezAbellanRuedaZoca2022`). In the same paper of 2022 they noted that no $\infty$-projective Banach
lattice was known that is not $1^+$-projective (p. 2073 and Remark 3.10 of {cite}`AvilesMartinezCervantesRodriguezAbellanRuedaZoca2022`).

Avilés, Rodríguez, and Tradacete introduced the strong Nakano property in 2018 and proved it for the free Banach lattices over sets (Theorem
4.11 of {cite}`AvilesRodriguezTradacete2018`). Azouzi, Ben Rjeb, and Tradacete proved that an AM-space has this property if and only if it
has a unit, that the property passes, with a constant, to closed sublattices that are the ranges of regular projections, and that every
$1^+$-projective Banach lattice has it with every constant larger than $1$ (Propositions 2.1 and 2.11 and Corollary 2.12 of
{cite}`AzouziBenRjebTradacete2025`). Avilés reported in a talk of 2026 on joint work with Rosendal, Taylor, and Tradacete, in which this is
used to show that $C([0,1])$ with the norm $\|f\|_\infty+\alpha|f(0)|$ is $\infty$-projective but not $1^+$-projective (slides 1 and 5 of
{cite}`Aviles2026`). For $\alpha>0$ this norm does not make $C([0,1])$ an AM-space, as the functions $f(x)=\frac12$ and $g(x)=x$ show;
{prf:ref}`ex-weighted-interval` has a similar norm that does.

The theorems on this page come from a preprint of Lupini of 2026 on absolute sums, which is on Zenodo and has not been refereed
{cite:p}`LupiniAbsoluteSums2026`. It contains the replacement of summands by scalars (Theorem 9.1 of {cite}`LupiniAbsoluteSums2026`), the
obstruction given by upward directed sets (Proposition 10.1 of {cite}`LupiniAbsoluteSums2026`), the constants of AM-spaces and of their
finite sums (Theorems 10.2 and 10.3 of {cite}`LupiniAbsoluteSums2026`), the example with one point of larger weight, and the result on
infinite sums with the maximum norm (Corollary 10.4 of {cite}`LupiniAbsoluteSums2026`).

The arguments differ from the preprint in a few places. The lattice quotient map in {prf:ref}`prop-directed-set-quotient` is the same for
all directed sets, while the preprint states the result for one set at a time. The equality of the projective distortion and the ratio in
{prf:ref}`thm-am-space-constant`(3) is added, and so are the statement on separable Banach lattices in
{prf:ref}`cor-infinite-maximum-sums`(1), {prf:ref}`ex-cube-and-ell-one`, and {prf:ref}`ex-weighted-interval-sums`. That the norm of an
AM-space with an order unit $u$ is equivalent to the norm $\|\cdot\|_u$ is taken from {prf:ref}`prop-principal-ideals`, where the preprint
uses the Baire category theorem.

% formalisation-note

The formalisation links on this page concern two steps on semicontinuous functions. The file `TauCeti/Topology/Semicontinuity/Basic.lean` of
Tau Ceti (by the Tau Ceti contributors) shows that lower envelopes are lower semicontinuous, which is a part of
{prf:ref}`lem-weight-envelope`(1). The file `Mathlib/Analysis/Convex/PartitionOfUnity.lean` of Mathlib (by Yury Kudryashov) contains the
construction of a continuous function with values in given convex sets by a partition of unity, which gives the function $g$ in
{prf:ref}`lem-weight-upper-bounds`(2). AM-spaces, lattice quotient maps, and projective Banach lattices are in neither library.
