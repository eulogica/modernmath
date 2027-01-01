(sec-renormings-sums-banach-lattices)=
# Renormings of sums of Banach lattices

A sum of projective Banach lattices need not be projective, but often it becomes projective after its norm is replaced by an equivalent
lattice norm. How much the norm has to be changed depends on the norm of the sum and on the order units of the summands.

For example, let $X$ be the space of the pairs $(x,y)$ with $x\in\ell^1$ and $y\in\mathbb{R}$, with the norm $\max\{\|x\|_1,|y|\}$. For
$\lambda\geq1$ consider the property that every lattice homomorphism $T$ of $X$ into a quotient $E/J$ of a Banach lattice $E$ by a closed
ideal lifts to a lattice homomorphism $S\colon X\to E$ with $\|S\|\leq\lambda\|T\|$. For the given norm it holds exactly if $\lambda>2$.
With the norm $\|x\|_1+|y|$ the space is $1^+$-projective, which means that every $\lambda>1$ has the property, and this norm differs from
the given one by a factor of at most $2$. No equivalent $1^+$-projective lattice norm is closer to the given norm. So the infimum of the
numbers $\lambda$ with the property is equal to the smallest factor for the change of the norm. For other sums these two numbers are
different: in {prf:ref}`ex-two-clipped-summands` the first one is $\frac32$, and the second one is $2$.

This page contains, as its main results, the description, up to lattice isomorphism, of the separable Banach lattices with an equivalent
$1^+$-projective lattice norm as the ranges of certain projections of the free Banach lattice $\mathrm{FBL}(\mathbb{N})$
({prf:ref}`thm-renorming-projections`); a formula for the projective distortion of a separable Banach lattice in terms of weights on the
generators of a free Banach lattice ({prf:ref}`thm-distortion-fixed-quotient`); the theorem that a countable absolute sum of separable
Banach lattices has an equivalent $1^+$-projective lattice norm if and only if its chronological constant is finite and the summands have
such norms with a common bound for the distortions, with an estimate for the distortion of the sum ({prf:ref}`thm-renorming-sums`); and the
exact value of the projective distortion of a countable absolute sum of separable $1^+$-projective Banach lattices, for summands with
positive dual constant $0$ or $1$ ({prf:ref}`cor-distortion-cover-constant`) and for sums that contain also lattices of clipped generators
({prf:ref}`thm-distortion-clipped-sums`).

It also contains a sufficient condition for projectivity in terms of a section that is almost contractive on the generators
({prf:ref}`lem-asymptotic-section`); free quotient maps with generators in the unit sphere ({prf:ref}`lem-generators-unit-sphere`); an
iteration and a matrix inequality that determine the smallest weights for a given section ({prf:ref}`prop-diagonal-iteration`) and a
criterion with power bounded matrices ({prf:ref}`cor-power-bounded-matrix`); an example of sections for which there are no suitable weights,
although the lattice is $1^+$-projective ({prf:ref}`ex-choice-of-section`); a construction of equivalent norms from finite test sets
({prf:ref}`lem-test-set-norms`); the estimate of the distortion of a separable $\infty$-projective Banach lattice with an order unit by the
reciprocal of its positive dual constant ({prf:ref}`cor-renorming-order-units`); the distortion of countable $\ell^1$-sums
({prf:ref}`prop-distortion-ell-one-sums`); a lemma on real-valued lattice homomorphisms on lattices of clipped generators
({prf:ref}`lem-clipped-characters`); and the proof that the factor $2$ in the estimate for sums of $1^+$-projective Banach lattices is the
best possible one ({prf:ref}`cor-multiplier-two`).

**Conventions.** The conventions of [](#sec-absolute-sums-banach-lattices) and [](#sec-projectivity-constants-countable-sums) are used. In
particular vector spaces are real, $\mathbb{N}=\{1,2,\dots\}$, countable sets may be finite, and suprema of empty sets of nonnegative
numbers are $0$. If $\rho$ is a normalised absolute norm on $c_{00}(K)$ and $X=\bigl(\bigoplus_{i\in K}X_i\bigr)_\rho$
({prf:ref}`def-absolute-norm` and {prf:ref}`def-absolute-sum`), then $\iota_i\colon X_i\to X$ are the canonical isometric lattice
homomorphisms and $\pi_i\colon X\to X_i$ the coordinate maps, which are contractive lattice homomorphisms
({prf:ref}`prop-absolute-sum-rules`(3)). For a family $(r_i)_{i\in B}$ of real numbers with a finite set $B\subseteq K$ we write
$\rho((r_i)_{i\in B})$ for the value of $\rho$ at the vector with the coordinates $r_i$ for $i\in B$ and $0$ otherwise, and similarly for
the dual norm $\rho^*$. The positive dual constant of a Banach lattice $A\neq\{0\}$ is $\gamma(A)$ ({prf:ref}`def-positive-dual-constant`).
The free generators of $F=\mathrm{FBL}(\mathbb{N})$ are $d_1,d_2,\dots$, and the elements of $F$ are functions on $[-1,1]^{\mathbb{N}}$
({prf:ref}`prop-free-lattice-set`). By {prf:ref}`cor-free-weighted-domination`, for a function $h\colon\mathbb{N}\to(0,\infty)$ with
$\inf_nh_n>0$ and $\sup_nh_n<\infty$ there is a unique lattice homomorphism $D_h\colon F\to F$ with $D_hd_n=h_nd_n$ for all $n$, and it is a
lattice isomorphism. We call such a function $h$ a *weight*. By {prf:ref}`prop-free-lattice-set`(4) $\|D_h\|=\sup_nh_n$ and
$D_h^{-1}=D_{1/h}$. Lattice quotient maps, lifts, and admissible factors are those of {prf:ref}`def-lattice-quotient-map` and
{prf:ref}`def-projective-banach-lattice`. Equivalent lattice norms $N$, their distortion, and the projective distortion $d(X)$ are those of
{prf:ref}`def-projective-distortion`, and $(X,N)$ is $X$ with the norm $N$.

(sec-renormings-free-quotients)=
## Renormings and sections of free quotients

Every $\infty$-projective separable Banach lattice $Y$ is a quotient of $F=\mathrm{FBL}(\mathbb{N})$ with a lattice homomorphism as a
section, which may have a large norm. The next lemma shows that a new section of norm close to $1$ can be found if the old one is almost
contractive on the images of all but finitely many generators.

:::{prf:lemma} Sections that are almost contractive on the generators
:label: lem-asymptotic-section

Let $F=\mathrm{FBL}(\mathbb{N})$ with the free generators $d_1,d_2,\dots$, let $Y$ be a Banach lattice, $q\colon F\to Y$ a lattice quotient
map, and $R\colon Y\to F$ a lattice homomorphism with $qR=\mathrm{id}_Y$ and

$$
 \limsup_{l\to\infty}\|Rqd_l\|\leq1 .
$$

For every $\varepsilon>0$ there is a contractive lattice homomorphism $M\colon F\to F$ with $qM=q$ and $\|MR\|\leq1+\varepsilon$. In
particular $Y$ is $1^+$-projective.
:::

:::{prf:proof}
Since $F$ is separable ({prf:ref}`prop-free-lattice-truncations`(5)), {prf:ref}`cor-decreasing-cutoffs` gives contractive lattice
homomorphisms $M_k\colon F\to F$ with $qM_k=q$ and $\|M_kf\|\to\|qf\|$ for $f\in F$. Let $\varepsilon>0$, and let $A$ be the finite set of
all $l$ with $\|Rqd_l\|>1+\varepsilon$. For $l\in A$ we have $\|M_kRqd_l\|\to\|qRqd_l\|=\|qd_l\|\leq1$. So there is $k$ with
$\|M_kRqd_l\|\leq1+\varepsilon$ for all $l\in A$, and since $M_k$ is contractive, this holds for all $l\in\mathbb{N}$. Let $M=M_k$. The
lattice homomorphism $MRq\colon F\to F$ has norm $\sup_l\|MRqd_l\|\leq1+\varepsilon$ by {prf:ref}`prop-free-lattice-set`(4). If $y\in Y$ and
$\|y\|<1$, then $y=qf$ for some $f\in F$ with $\|f\|<1$, and $\|MRy\|=\|MRqf\|\leq1+\varepsilon$. So $\|MR\|\leq1+\varepsilon$.

We have $q(MR)=qR=\mathrm{id}_Y$, and $F$ is $1^+$-projective ({prf:ref}`prop-free-projective`(1)). By {prf:ref}`lem-projective-retract`
with $i=MR$ and $r=q$ the number $(1+\varepsilon)^2$ is an admissible factor of $Y$. This is true for every $\varepsilon>0$.
:::

By {prf:ref}`prop-free-quotient-section` a separable Banach lattice $Y\neq\{0\}$ is $\infty$-projective if and only if it is lattice
isomorphic to the range of a lattice homomorphism $P\colon F\to F$ with $P^2=P$: if $S$ is a section of the quotient map $q$, one takes
$P=Sq$, and the converse follows from {prf:ref}`lem-projective-retract`. An equivalent $1^+$-projective lattice norm exists if and only if
$P$ can be chosen with an additional property.

:::{prf:theorem} Renormings and projections of a free Banach lattice
:label: thm-renorming-projections

Let $F=\mathrm{FBL}(\mathbb{N})$ with the free generators $d_1,d_2,\dots$. For a separable Banach lattice $Y$ the following are equivalent.

1. There is an equivalent lattice norm $N$ on $Y$ such that $(Y,N)$ is $1^+$-projective.
1. There is a lattice homomorphism $P\colon F\to F$ with

   $$
    P^2=P\qquad\text{and}\qquad\limsup_{l\to\infty}\|Pd_l\|\leq1
   $$

   such that $Y$ is lattice isomorphic to the range $P(F)$, which is a closed vector sublattice of $F$.
:::

:::{prf:proof}
If $P\colon F\to F$ is a lattice homomorphism with $P^2=P$, then $P$ is bounded ({prf:ref}`prop-positive-operators`), and its range is the
kernel of $\mathrm{id}-P$. So it is a closed vector sublattice of $F$ ({prf:ref}`prop-lattice-homomorphisms`). If $Y=\{0\}$, both conditions
hold, the second one with $P=0$. Let $Y\neq\{0\}$.

(1)$\Rightarrow$(2). The Banach lattice $(Y,N)$ is separable and $1^+$-projective. {prf:ref}`lem-finite-batches` with $\delta_m=\frac1m$
gives disjoint nonempty finite sets $D_m$, $m\in\mathbb{N}$, with union $D$, and lattice homomorphisms $S\colon Y\to\mathrm{FBL}(D)$ and
$p\colon\mathrm{FBL}(D)\to Y$ with $pS=\mathrm{id}_Y$, such that $\|Sy\|\leq N(y)$ for $y\in Y$ and $N(pd_\kappa)\leq1+\frac1m$ for
$\kappa\in D_m$. The set $D$ is countable and infinite. We enumerate first the elements of $D_1$, then those of $D_2$, and so on, and
identify $\mathrm{FBL}(D)$ in this way with $F$. Let $P=Sp$. Then $P^2=S(pS)p=P$. For every $m$ we have $\|Pd_l\|\leq N(pd_l)\leq1+\frac1m$
for all $l$ with at most finitely many exceptions. So the condition on the limit superior holds. Since $p$ is surjective, $P(F)=S(Y)$, and
$S$ is an injective lattice homomorphism, so it is a lattice isomorphism of $Y$ onto $P(F)$.

(2)$\Rightarrow$(1). Let $Z=P(F)$ with the norm of $F$. This is a Banach lattice different from $\{0\}$. For $z\in Z$ let

$$
 N(z)=\inf\{\|f\|:f\in F,\ Pf=z\}.
$$

This is the norm for which $P$ induces an isometry of $F/\ker P$ onto $Z$. By {prf:ref}`prop-lattice-quotients` it is a complete lattice
norm, and $P\colon F\to(Z,N)$ is a lattice quotient map. Since $Pz=z$, we have $N(z)\leq\|z\|$, and $\|z\|=\|Pf\|\leq\|P\|\,\|f\|$ for
$Pf=z$ gives $\|z\|\leq\|P\|N(z)$. So $N$ is an equivalent lattice norm on $Z$. Let $R\colon(Z,N)\to F$ be the inclusion map. It is a
lattice homomorphism with $PR=\mathrm{id}_Z$ and $RPd_l=Pd_l$. By {prf:ref}`lem-asymptotic-section` $(Z,N)$ is $1^+$-projective. So
$d(Z)<\infty$, and $d(Y)<\infty$ by {prf:ref}`prop-projective-distortion`(4).
:::

In (2) the range of $P$ is only lattice isomorphic to $Y$, and the theorem gives no information on the distortion. For this one can fix a
quotient map of $F$ onto $Y$ that maps the generators into the unit sphere, and compare the sections of this map with weights.

:::{prf:lemma} Generators in the unit sphere
:label: lem-generators-unit-sphere

Let $Y\neq\{0\}$ be a separable Banach lattice and $F=\mathrm{FBL}(\mathbb{N})$.

1. There is a sequence $a_1,a_2,\dots$ in $Y$ with $\|a_n\|=1$ for all $n$ such that for every $m\in\mathbb{N}$ the set $\{a_n:n\geq m\}$ is
   dense in the unit sphere $\{y\in Y:\|y\|=1\}$.
1. For every such sequence the lattice homomorphism $q\colon F\to Y$ with $qd_n=a_n$ for all $n$ is a lattice quotient map.
1. Let $q$ be as in (2), and let $h\colon\mathbb{N}\to(0,\infty)$ satisfy $\alpha\leq h_n\leq\beta$ for all $n$, where
   $0<\alpha\leq\beta<\infty$. Let $D_h\colon F\to F$ be the lattice isomorphism with $D_hd_n=h_nd_n$ for all $n$. Then

   $$
    N_h(y)=\inf\{\|D_hf\|:f\in F,\ qf=y\}\qquad(y\in Y)
   $$

   is an equivalent lattice norm on $Y$ with $\alpha\|y\|\leq N_h(y)\leq\beta\|y\|$, and $qD_h^{-1}\colon F\to(Y,N_h)$ is a lattice quotient
   map.
:::

:::{prf:proof}
(1) Let $y_1,y_2,\dots$ be the nonzero members of a dense sequence in $Y$. There are infinitely many of them, because $Y\neq\{0\}$. The
sequence of the elements $b_k=y_k/\|y_k\|$ is dense in the unit sphere: if $\|y\|=1$ and $y_{k(i)}\to y$, then $b_{k(i)}\to y$. The sequence
$b_1;\,b_1,b_2;\,b_1,b_2,b_3;\dots$ contains every $b_k$ infinitely often, so it has the required property.

(2) By {prf:ref}`prop-free-lattice-set`(4) $\|q\|=1$. If $0<\|y\|<1$, then $y$ is a limit of elements $\|y\|a_n=q(\|y\|d_n)$, and
$\bigl\|\,\|y\|d_n\bigr\|<1$. So the image of the open unit ball of $F$ is dense in the open unit ball of $Y$, and $q$ is a lattice quotient
map by {prf:ref}`lem-separable-quotient`(1).

(3) The map $p=qD_h^{-1}$ is a surjective lattice homomorphism, and $N_h(y)$ is the infimum of $\|g\|$ over all $g\in F$ with $pg=y$. So
$N_h$ is the norm for which $p$ induces an isometry of $F/\ker p$ onto $Y$. By {prf:ref}`prop-lattice-quotients` it is a complete lattice
norm, and $p$ is a lattice quotient map onto $(Y,N_h)$. If $qf=y$, then $\|y\|\leq\|f\|\leq\alpha^{-1}\|D_hf\|$, because
$\|D_h^{-1}\|=\sup_nh_n^{-1}\leq\alpha^{-1}$. So $\alpha\|y\|\leq N_h(y)$. Moreover $\|D_hf\|\leq\beta\|f\|$, and the infimum of $\|f\|$
over all $f$ with $qf=y$ is $\|y\|$. So $N_h(y)\leq\beta\|y\|$.
:::

:::{prf:theorem} The distortion and a fixed free quotient
:label: thm-distortion-fixed-quotient

Let $Y\neq\{0\}$ be a separable Banach lattice, let $a_1,a_2,\dots$ be a sequence in the unit sphere of $Y$ such that $\{a_n:n\geq m\}$ is
dense in the unit sphere for every $m\in\mathbb{N}$, and let $q\colon\mathrm{FBL}(\mathbb{N})\to Y$ be the lattice homomorphism with
$qd_n=a_n$ for all $n$.

1. Let $S\colon Y\to\mathrm{FBL}(\mathbb{N})$ be a lattice homomorphism with $qS=\mathrm{id}_Y$, and let $h\colon\mathbb{N}\to(0,\infty)$
   satisfy $\inf_nh_n>0$, $\sup_nh_n<\infty$, and

   $$
    \limsup_{n\to\infty}\frac{\|D_hSa_n\|}{h_n}\leq1 ,
   $$ (eq-weighted-section)

   where $D_h$ is the lattice isomorphism of $\mathrm{FBL}(\mathbb{N})$ onto itself with $D_hd_n=h_nd_n$ for all $n$. Then $(Y,N_h)$ is
   $1^+$-projective for the equivalent lattice norm $N_h$ of {prf:ref}`lem-generators-unit-sphere`(3), and the distortion of $N_h$ is at
   most $\sup_nh_n/\inf_nh_n$.
1. The projective distortion of $Y$ is

   $$
    d(Y)=\inf\Bigl\{\frac{\sup_nh_n}{\inf_nh_n}:(S,h)\text{ is a pair as in (1)}\Bigr\},
   $$

   where the infimum of the empty set is $\infty$.
:::

:::{prf:proof}
Write $F=\mathrm{FBL}(\mathbb{N})$. By {prf:ref}`lem-generators-unit-sphere`(2) $q$ is a lattice quotient map.

(1) By {prf:ref}`lem-generators-unit-sphere`(3) $p=qD_h^{-1}$ is a lattice quotient map onto $(Y,N_h)$, and the distortion of $N_h$ is at
most the given quotient. The map $R=D_hS\colon Y\to F$ is a lattice homomorphism with $pR=qS=\mathrm{id}_Y$. We have $pd_n=h_n^{-1}a_n$, so
$\|Rpd_n\|=\|D_hSa_n\|/h_n$. By {eq}`eq-weighted-section` and {prf:ref}`lem-asymptotic-section` $(Y,N_h)$ is $1^+$-projective.

(2) By (1) $d(Y)$ is at most the infimum. For the other inequality we may suppose that $d(Y)<\infty$. Let $N$ be an equivalent lattice norm
such that $(Y,N)$ is $1^+$-projective, and let $C$ be its distortion. After multiplication by a positive number we have $\|y\|\leq N(y)\leq
C\|y\|$ for $y\in Y$. Let $0<\alpha\leq1$. We construct a pair $(S,h)$ as in (1) with $\sup_nh_n/\inf_nh_n\leq(1+2\alpha)C$. Since $\alpha$
and $N$ are arbitrary, this proves (2).

*The generators.* We apply {prf:ref}`lem-finite-batches` to $(Y,N)$ with the tolerances $\alpha/m$ for $m\in\mathbb{N}$. Let $D$ be the
union of the finite sets $D_m$. We enumerate first $D_1$, then $D_2$, and so on, and write $u_1,u_2,\dots$ for the free generators of
$G=\mathrm{FBL}(D)$ in this order. Let $\delta_k=\alpha/m$ if $u_k$ belongs to $D_m$. Then $0<\delta_k\leq\alpha$ and $\delta_k\to0$. The
lemma gives lattice homomorphisms $T\colon Y\to G$ and $p_0\colon G\to Y$ with $p_0T=\mathrm{id}_Y$ and

$$
 \|Ty\|\leq N(y)\quad(y\in Y),\qquad N(b_k)\leq1+\delta_k,\quad\text{where }b_k=p_0u_k\quad(k\in\mathbb{N}).
$$

Let $t_k=\|b_k\|$, and let $\Omega$ be the set of all $k$ with $b_k\neq0$. By the density of $\{a_n:n\geq m\}$ for all $m$ we can choose
$l_k\in\mathbb{N}$ for $k\in\Omega$, strictly increasing in $k$, such that the elements

$$
 e_k=b_k-t_ka_{l_k}\qquad\text{satisfy}\qquad\|e_k\|\leq\frac{\delta_k}{12C} .
$$

*The weight.* Let $h_{l_k}=N(a_{l_k})/(1+2\delta_k)$ for $k\in\Omega$, and $h_n=N(a_n)$ for all other $n$. Since $1\leq N(a_n)\leq C$ and
$\delta_k\leq\alpha$, we have $(1+2\alpha)^{-1}\leq h_n\leq C$. The quotients $N(a_n)/h_n$ converge to $1$, because they are $1$ or
$1+2\delta_k$ with $n=l_k$, and $\delta_k\to0$.

*The section.* Since $q$ is a lattice quotient map, there are $f_k\in F$ with $qf_k=e_k$ and $\|f_k\|\leq2\|e_k\|$ for $k\in\Omega$. The
elements $t_kd_{l_k}+f_k$ are bounded in norm by $t_k+2\|e_k\|\leq N(b_k)+1\leq3$. So by {prf:ref}`prop-free-lattice-set`(4) there is a
lattice homomorphism $V\colon G\to F$ with $Vu_k=t_kd_{l_k}+f_k$ for $k\in\Omega$ and $Vu_k=0$ for $k\notin\Omega$. We have
$qVu_k=t_ka_{l_k}+e_k=b_k=p_0u_k$ for $k\in\Omega$, and $qVu_k=0=p_0u_k$ for the other $k$. So $qV=p_0$ by the uniqueness in the same
statement. Let $S=VT$. This is a lattice homomorphism $Y\to F$ with $qS=p_0T=\mathrm{id}_Y$.

*The estimate.* For $k\in\Omega$ we have $D_hVu_k=t_kh_{l_k}d_{l_k}+D_hf_k$, and

$$
 t_kh_{l_k}=\frac{N(t_ka_{l_k})}{1+2\delta_k}\leq\frac{N(b_k)+N(e_k)}{1+2\delta_k}\leq\frac{1+\delta_k+C\|e_k\|}{1+2\delta_k},
$$

and $\|D_hf_k\|\leq2C\|e_k\|$. Since $\delta_k\leq1$, it follows that

$$
 \|D_hVu_k\|\leq\frac{1+\delta_k}{1+2\delta_k}+3C\|e_k\|\leq1-\frac{\delta_k}{1+2\delta_k}+\frac{\delta_k}4\leq1-\frac{\delta_k}3+\frac{\delta_k}4\leq1 .
$$

So $\|D_hV\|\leq1$ by {prf:ref}`prop-free-lattice-set`(4), and $\|D_hSa_n\|\leq\|Ta_n\|\leq N(a_n)$ for all $n$. Hence the limit superior in
{eq}`eq-weighted-section` is at most $\lim_nN(a_n)/h_n=1$, and $\sup_nh_n/\inf_nh_n\leq(1+2\alpha)C$.
:::

For a given section $S$ the smallest possible weight can be computed by an iteration.

:::{prf:proposition} The smallest weight for a section
:label: prop-diagonal-iteration

Let $Y$, $(a_n)$, and $q$ be as in {prf:ref}`thm-distortion-fixed-quotient`, let $S\colon Y\to\mathrm{FBL}(\mathbb{N})$ be a lattice
homomorphism with $qS=\mathrm{id}_Y$, and let $\eta=(\eta_n)$ be a sequence of nonnegative numbers with $\eta_n\to0$. Define
$u^k=(u^k_n)_{n\in\mathbb{N}}$ for $k=0,1,2,\dots$ by

$$
 u^0_n=1,\qquad u^{k+1}_n=\max\Bigl\{1,\frac{\|D_{u^k}Sa_n\|}{1+\eta_n}\Bigr\} ,
$$ (eq-diagonal-iteration)

where $D_u$, for a bounded function $u\colon\mathbb{N}\to[1,\infty)$, is the lattice isomorphism of $\mathrm{FBL}(\mathbb{N})$ onto itself
with $D_ud_n=u_nd_n$ for all $n$. All $u^k$ are bounded functions with values in $[1,\infty)$. For $1\leq H<\infty$ the following are
equivalent.

1. $u^k_n\leq H$ for all $k$ and $n$.
1. There is $h\colon\mathbb{N}\to[1,H]$ with $\|D_hSa_n\|\leq(1+\eta_n)h_n$ for all $n$.
1. There are $h\colon\mathbb{N}\to[1,H]$ and numbers $A_{nj}\geq0$, $n,j\in\mathbb{N}$, with $\sup_n\sum_jA_{nj}<\infty$ and

   $$
    |Sa_n|\leq\sum_{j=1}^\infty A_{nj}|d_j|,\qquad\sum_{j=1}^\infty A_{nj}h_j\leq(1+\eta_n)h_n\qquad(n\in\mathbb{N}).
   $$ (eq-matrix-domination)

Moreover

$$
 d(Y)=\inf_{S,\eta}\,\sup_{k,n}u^k_n\in[1,\infty],
$$

where the infimum is taken over all $S$ and $\eta$ of this kind, and it is $\infty$ if there is no such $S$.
:::

:::{prf:proof}
Write $F=\mathrm{FBL}(\mathbb{N})$. If $u$ is bounded with values in $[1,\infty)$, then $\|D_uSa_n\|\leq\sup_ju_j\,\|S\|$ for all $n$, and
$S$ is bounded ({prf:ref}`prop-positive-operators`). So all $u^k$ are bounded.

Let $u,v\colon\mathbb{N}\to[1,\infty)$ be bounded with $u\leq v$. Then $D_u=D_{u/v}D_v$, because both sides agree at the generators, and
$\|D_{u/v}\|\leq1$. So $\|D_uf\|\leq\|D_vf\|$ for all $f\in F$. Since $u^0\leq u^1$, induction gives $u^k\leq u^{k+1}$ for all $k$.

(2)$\Rightarrow$(1). We have $u^0\leq h$. If $u^k\leq h$, then $\|D_{u^k}Sa_n\|\leq\|D_hSa_n\|\leq(1+\eta_n)h_n$ for all $n$. So
$u^{k+1}\leq h$.

(1)$\Rightarrow$(2). Let $h_n=\lim_ku^k_n\in[1,H]$. The set of all $f\in F$ with $\|D_{u^k}f-D_hf\|\to0$ is a vector sublattice, since the
lattice operations are continuous ({prf:ref}`prop-lattice-norm`(1)), and it is closed, since all these maps have norm at most $H$. It
contains the generators, because $\|D_{u^k}d_n-D_hd_n\|=|u^k_n-h_n|$. So it is $F$. By {eq}`eq-diagonal-iteration`
$\|D_{u^k}Sa_n\|\leq(1+\eta_n)u^{k+1}_n$, and for $k\to\infty$ we get (2).

(2)$\Leftrightarrow$(3). By {prf:ref}`cor-free-weighted-domination` the norm $\|D_hSa_n\|$ is the smallest of the numbers $\sum_jc_jh_j$ for
the sequences $c_j\geq0$ with $\sum_jc_j<\infty$ and $|Sa_n|\leq\sum_jc_j|d_j|$. So (3) implies (2). If (2) holds, let $(A_{nj})_j$ be a
sequence for which the smallest value is attained. Since $h\geq1$, we have
$\sum_jA_{nj}\leq\sum_jA_{nj}h_j=\|D_hSa_n\|\leq(1+\sup_l\eta_l)H$.

*The formula.* Suppose that $H=\sup_{k,n}u^k_n<\infty$ for some $S$ and $\eta$. Let $h$ be as in (2). Then $(S,h)$ satisfies
{eq}`eq-weighted-section`, and $d(Y)\leq\sup_nh_n/\inf_nh_n\leq H$ by {prf:ref}`thm-distortion-fixed-quotient`. Conversely let $\lambda$ be
a real number with $\lambda>d(Y)$. By the same theorem there is a pair $(S,h)$ with {eq}`eq-weighted-section` and
$\sup_nh_n/\inf_nh_n<\lambda$. Since $D_{ch}=cD_h$ for $c>0$, we may suppose that $\inf_nh_n=1$. Let $\eta_n=\max\{0,\|D_hSa_n\|/h_n-1\}$.
Then $\eta_n\to0$, and (2) holds with $H=\sup_nh_n$. By (1) $\sup_{k,n}u^k_n\leq H<\lambda$.
:::

If the numbers $\eta_n$ in {eq}`eq-matrix-domination` are $0$, then $\sum_j(A^k)_{nj}\leq\sum_j(A^k)_{nj}h_j\leq h_n\leq H$ for all $k$ and
$n$, because $h\geq1$. So the row sums of all powers of $A$ are bounded by $H$. This last property alone is sufficient, and it gives a norm
in which the section $D_hS$ is isometric for a suitable weight $h$.

:::{prf:corollary} Power bounded matrices
:label: cor-power-bounded-matrix

Let $Y$, $(a_n)$, and $q$ be as in {prf:ref}`thm-distortion-fixed-quotient`, and let $S\colon Y\to\mathrm{FBL}(\mathbb{N})$ be a lattice
homomorphism with $qS=\mathrm{id}_Y$. Let $1\leq H<\infty$, and let $A=(A_{nj})_{n,j\in\mathbb{N}}$ be a matrix with entries $A_{nj}\geq0$
such that $|Sa_n|\leq\sum_jA_{nj}|d_j|$ for all $n$ and such that for every $k\in\mathbb{N}$ all row sums of the matrix power $A^k$ are at
most $H$. Then there is an equivalent lattice norm $N$ on $Y$ of distortion at most $H$ such that $(Y,N)$ is isometrically lattice
isomorphic to the range of a contractive lattice homomorphism $Q\colon\mathrm{FBL}(\mathbb{N})\to\mathrm{FBL}(\mathbb{N})$ with $Q^2=Q$. In
particular $(Y,N)$ is $1^+$-projective.
:::

:::{prf:proof}
Write $F=\mathrm{FBL}(\mathbb{N})$, let $A^0$ be the identity matrix, and let $s^k_n=\sum_j(A^k)_{nj}$. The map $P=Sq$ is a lattice
homomorphism of $F$ into itself with $P^2=P$ and $Pd_n=Sa_n$. We show by induction that

$$
 |Pd_n|\leq\sum_{j=1}^\infty(A^k)_{nj}|d_j|\qquad(k\geq1,\ n\in\mathbb{N}).
$$

For $k=1$ this is the assumption. If it holds for $k$, we apply the continuous positive map $P$ and get

$$
\begin{aligned}
 |Pd_n|&=|PPd_n|=P|Pd_n|\leq\sum_j(A^k)_{nj}P|d_j|=\sum_j(A^k)_{nj}|Pd_j|\\
 &\leq\sum_j\sum_i(A^k)_{nj}A_{ji}|d_i|=\sum_i(A^{k+1})_{ni}|d_i| .
\end{aligned}
$$

Since $q$ is contractive and $qPd_n=qSa_n=a_n$, we have $1=\|a_n\|\leq\|Pd_n\|\leq s^k_n$. So $1\leq s^k_n\leq H$ for all $k\geq0$ and $n$.

*A fixed vector.* Let $g^m_n=\frac1m\sum_{k=0}^{m-1}s^k_n\in[1,H]$ for $m\in\mathbb{N}$. Every bounded sequence of real numbers has a
convergent subsequence. By a diagonal argument there are $m(1)<m(2)<\cdots$ such that $h_n=\lim_ig^{m(i)}_n$ exists for every $n$. We have
$1\leq h_n\leq H$. Since $\sum_jA_{nj}s^k_j=s^{k+1}_n$,

$$
 \Bigl|\sum_jA_{nj}g^m_j-g^m_n\Bigr|=\frac1m|s^m_n-s^0_n|\leq\frac Hm .
$$

For fixed $n$ the terms $A_{nj}g^{m(i)}_j$ are at most $HA_{nj}$, and $\sum_jA_{nj}<\infty$. So $\sum_jA_{nj}g^{m(i)}_j\to\sum_jA_{nj}h_j$
for $i\to\infty$, and hence $\sum_jA_{nj}h_j=h_n$ for all $n$.

*The norm.* Let $Q=D_hPD_h^{-1}$. This is a lattice homomorphism with $Q^2=Q$, and

$$
 |Qd_n|=h_n^{-1}D_h|Pd_n|\leq h_n^{-1}\sum_jA_{nj}h_j|d_j| .
$$

So $\|Qd_n\|\leq h_n^{-1}\sum_jA_{nj}h_j=1$ for all $n$, and $\|Q\|\leq1$ by {prf:ref}`prop-free-lattice-set`(4). Let $N=N_h$ be the norm of
{prf:ref}`lem-generators-unit-sphere`(3). Its distortion is at most $H$, and $p=qD_h^{-1}$ is a lattice quotient map of $F$ onto $(Y,N)$.
The lattice homomorphism $R=D_hS\colon Y\to F$ satisfies $pR=\mathrm{id}_Y$ and $Rp=D_hSqD_h^{-1}=Q$. Let $y\in Y$. For every $g\in F$ with
$pg=y$ we have $\|Ry\|=\|Qg\|\leq\|g\|$, so $\|Ry\|\leq N(y)$. Since $y=pRy$, also $N(y)\leq\|Ry\|$. So $R$ is an isometric lattice
isomorphism of $(Y,N)$ onto its range, which is $R(Y)=Rp(F)=Q(F)$. The last assertion follows from {prf:ref}`lem-projective-retract` with
$i=R$ and $r=p$, since $F$ is $1^+$-projective ({prf:ref}`prop-free-projective`(1)).
:::

In {prf:ref}`thm-distortion-fixed-quotient`(2) the infimum is taken over all sections. The next example shows that a single section is not
sufficient, even if $Y$ is $1^+$-projective and the norm of the section is close to $1$.

:::{prf:example} The choice of the section
:label: ex-choice-of-section

Let $Y=\ell^1$ with the coordinatewise order and with the unit vectors $e_1,e_2,\dots$. Let $(a_n)$ and $q$ be as in
{prf:ref}`thm-distortion-fixed-quotient`, where the sequence is chosen such that there are pairwise distinct indices $n_j,m_j$,
$j\in\mathbb{N}$, with $a_{n_j}=a_{m_j}=e_j$. A *weight* is a function $h\colon\mathbb{N}\to(0,\infty)$ with $\inf_nh_n>0$ and
$\sup_nh_n<\infty$. For a real number $L\geq1$ and $j\in\mathbb{N}$ let

$$
 w_j=|d_{n_j}|+(L-1)\bigl(|d_{n_j}|-|d_{m_j}|\bigr)^+,\qquad f_j=\Bigl(w_j-\sum_{k\neq j}2^{j-k}w_k\Bigr)^+ .
$$

1. There is a lattice homomorphism $S\colon\ell^1\to\mathrm{FBL}(\mathbb{N})$ with $Se_j=f_j$ for all $j$. It satisfies $qS=\mathrm{id}$ and
   $\|S\|=L$.
1. If $L=1$, then the constant weight $h=1$ satisfies {eq}`eq-weighted-section`. If $L>1$, then no weight satisfies
   {eq}`eq-weighted-section` for this $S$, and for every sequence $\eta$ as in {prf:ref}`prop-diagonal-iteration` the numbers in
   {eq}`eq-diagonal-iteration` satisfy $u^k_{n_j}\geq\bigl(L/(1+\eta_{n_j})\bigr)^k$ for all $k$ and $j$.
1. Let $L>1$, and let $T\colon\ell^1\to\mathrm{FBL}(\mathbb{N})$ be a lattice homomorphism with $qT=\mathrm{id}$ for which there is a weight
   $h$ with {eq}`eq-weighted-section`, where $T$ takes the place of $S$. Then there are bounded linear maps $J\colon\ell^1\to\ell^1$ and
   $W\colon\mathrm{FBL}(\mathbb{N})\to\ell^1$ with $W(S-T)J=\mathrm{id}$. So $S-T$ maps the complemented subspace $J(\ell^1)$ of $\ell^1$,
   which is isomorphic to $\ell^1$, isomorphically onto a complemented subspace of $\mathrm{FBL}(\mathbb{N})$. In particular $S-T$ is not
   strictly singular, since it is bounded below on an infinite-dimensional closed subspace, and it is not weakly compact, that is, no weakly
   compact set contains the image of the closed unit ball of $\ell^1$.
:::

:::{prf:proof}
Sequences of this kind exist: starting from a sequence as in {prf:ref}`lem-generators-unit-sphere`(1) one inserts every $e_j$ twice. Write
$F=\mathrm{FBL}(\mathbb{N})$. For $j\in\mathbb{N}$ let $\xi_j\in[-1,1]^{\mathbb{N}}$ be the point with the coordinate $1$ at the place $n_j$
and $0$ elsewhere. By {prf:ref}`cor-free-weighted-domination` and {prf:ref}`prop-free-lattice-set`(6), for every weight $h$

$$
 (D_hf)(\xi_j)=f(h_{n_j}\xi_j)=h_{n_j}f(\xi_j)\qquad(f\in F).
$$ (eq-weights-at-points)

(1) We have $0\leq w_j\leq L|d_{n_j}|$, so $\|w_j\|\leq L$, and the series converge. Since $q$ is a lattice homomorphism,
$qw_j=e_j+(L-1)(e_j-e_j)^+=e_j$ and $qf_j=(e_j-\sum_{k\neq j}2^{j-k}e_k)^+=e_j$. For $k\neq j$ we have
$2^{-j}f_j\leq(2^{-j}w_j-2^{-k}w_k)^+$ and $2^{-k}f_k\leq(2^{-k}w_k-2^{-j}w_j)^+$, and the right-hand sides are disjoint. So the elements
$f_j\geq0$ are pairwise disjoint. Moreover $\|f_j\|\leq\|w_j\|\leq L$. Hence $Sx=\sum_jx_jf_j$ defines a linear map with $\|S\|\leq L$, and
$|Sx|=\sum_j|x_j|f_j=S|x|$, first for $x$ of finite support ({prf:ref}`prop-vector-lattice-rules`(5)), and then for all $x$ by continuity.
So $S$ is a lattice homomorphism, and $qS=\mathrm{id}$. At the point $\xi_j$ we have $w_j(\xi_j)=1+(L-1)=L$ and $w_k(\xi_j)=0$ for $k\neq
j$. So $f_j(\xi_j)=L$, and $\|S\|\geq\|f_j\|\geq L$ by {prf:ref}`prop-free-lattice-set`(3).

(2) If $L=1$, then $\|Sa_n\|\leq1$ for all $n$. Let $L>1$. By {eq}`eq-weights-at-points` and {prf:ref}`prop-free-lattice-set`(3), for every
weight $h$

$$
 \|D_hSa_{n_j}\|\geq(D_hf_j)(\xi_j)=Lh_{n_j}\qquad(j\in\mathbb{N}).
$$

So the limit superior in {eq}`eq-weighted-section` is at least $L$. With $h=u^k$ we get $u^{k+1}_{n_j}\geq Lu^k_{n_j}/(1+\eta_{n_j})$, and
the last assertion follows by induction.

(3) For $m\in\mathbb{N}$ the points $\xi_1,\dots,\xi_m$ form a normalised sequence, since the numbers $n_1,\dots,n_m$ are distinct. So
$\sum_{j=1}^m|f(\xi_j)|\leq\|f\|$ for $f\in F$, and $A_0f=(f(\xi_j))_j$ defines a contractive linear map $A_0\colon F\to\ell^1$. Let
$B=A_0(S-T)$, a bounded linear map of $\ell^1$ into itself, and let $c=\frac{L-1}2$. The $j$-th coordinate of $Be_j$ is $L-(Te_j)(\xi_j)$.
By {eq}`eq-weights-at-points`

$$
 h_{n_j}|(Te_j)(\xi_j)|=|(D_hTa_{n_j})(\xi_j)|\leq\|D_hTa_{n_j}\| ,
$$

so $\limsup_j|(Te_j)(\xi_j)|\leq1$, and $(Be_j)_j\geq L-1-c=c$ for all sufficiently large $j$.

Since the elements $Be_j$ are bounded in $\ell^1$, there is by a diagonal argument an infinite set $\Omega\subseteq\mathbb{N}$ such that
$(Be_j)_j\geq c$ for $j\in\Omega$ and such that $Be_j$ converges in every coordinate if $j$ runs through $\Omega$. Let $r_0=0$. By induction
we choose $p_k<q_k$ in $\Omega$ and $r_k\in\mathbb{N}$ with $r_{k-1}<p_k$ and $q_k\leq r_k$ such that $v_k=Be_{p_k}-Be_{q_k}$ satisfies

$$
 \sum_{i\leq r_{k-1}}|(v_k)_i|\leq\frac c8,\qquad|(Be_{p_k})_{q_k}|\leq\frac c4,\qquad\sum_{i>r_k}|(v_k)_i|\leq\frac c8 .
$$

This is possible. Because of the convergence in the first $r_{k-1}$ coordinates there is $p_k$ such that the first inequality holds for all
$q_k>p_k$ in $\Omega$. The second one holds for all large $q_k$, since $Be_{p_k}\in\ell^1$, and the third one holds for all large $r_k$.
Then $(v_k)_{q_k}=(Be_{p_k})_{q_k}-(Be_{q_k})_{q_k}\leq\frac c4-c$, so $|(v_k)_{q_k}|\geq\frac{3c}4$.

Let $J\colon\ell^1\to\ell^1$ be the bounded linear map with $Je_k=e_{p_k}-e_{q_k}$, let $U\colon\ell^1\to\ell^1$ be the map with
$Ux=(x_{q_i})_i$, and let $\Delta\colon\ell^1\to\ell^1$ be the linear map with $\Delta e_k=(v_k)_{q_k}e_k$. Then $UBJe_k=((v_k)_{q_i})_i$.
For $i<k$ we have $q_i\leq r_{k-1}$, and for $i>k$ we have $q_i>r_k$. So $\|UBJe_k-\Delta e_k\|\leq\frac c4$ for all $k$, and therefore
$\|UBJ-\Delta\|\leq\frac c4$. The map $\Delta$ is invertible with $\|\Delta^{-1}\|\leq\frac4{3c}$. Hence
$\|\Delta^{-1}UBJ-\mathrm{id}\|\leq\frac13$, and $\Delta^{-1}UBJ$ is invertible by {prf:ref}`prop-neumann-series`. So $G=UBJ$ is invertible,
and $W=G^{-1}UA_0$ satisfies $W(S-T)J=G^{-1}UBJ=\mathrm{id}$.

It follows that $J$ is an isomorphism of $\ell^1$ onto $J(\ell^1)$, that $JW(S-T)$ is a bounded projection of $\ell^1$ onto $J(\ell^1)$, and
that $(S-T)JW$ is a bounded projection of $F$ onto $(S-T)J(\ell^1)$. So both subspaces are complemented
({prf:ref}`prop-complemented-projections`), and $S-T$ is bounded below on the infinite-dimensional subspace $J(\ell^1)$. If $S-T$ mapped the
closed unit ball of $\ell^1$ into a weakly compact set, then so would $\mathrm{id}=W(S-T)J$, because bounded linear maps are continuous for
the weak topologies. Then the closed unit ball of $\ell^1$, which is weakly closed ({prf:ref}`thm-mazur`), would be weakly compact, and
$\ell^1$ would be reflexive ({prf:ref}`thm-kakutani`). This is not so ({prf:ref}`ex-reflexive-spaces`).
:::

(sec-renorming-a-sum)=
## Renorming a sum

Let $X$ be the absolute sum of Banach lattices $X_j$ with equivalent $1^+$-projective norms $N_j$. The norm on $X$ that is constructed in
the next lemma is a supremum of positive functionals. The functionals are restricted by the norms $N_j$, and, for finitely many summands at
a time, by their values at finitely many elements. These restrictions are weak enough to be satisfied by the compositions of functionals
with lifts after a cut-off.

:::{prf:lemma} Norms defined by finite test sets
:label: lem-test-set-norms

Let $K$ be a nonempty countable set, $\rho$ a normalised absolute norm on $c_{00}(K)$, $(X_j)_{j\in K}$ a family of separable Banach
lattices different from $\{0\}$, and $X=\bigl(\bigoplus_{j\in K}X_j\bigr)_\rho$ with the canonical maps $\iota_j\colon X_j\to X$. Let
$c\geq1$ be a real number, and for $j\in K$ let $N_j$ be a lattice norm on $X_j$ with $\|u\|\leq N_j(u)\leq c\|u\|$ for $u\in X_j$ such that
$(X_j,N_j)$ is $1^+$-projective.

Let $(B_a)_{a\in\Omega}$ be a family of nonempty finite subsets of $K$ such that every $j\in K$ belongs to $B_a$ for only finitely many
$a\in\Omega$. The set $\Omega$ may be empty. For $a\in\Omega$ and $j\in B_a$ let $E_{a,j}$ be a finite nonempty set of elements
$b\in(X_j)_+$ with $\|b\|\leq1$. Let $\mathcal{Q}$ be the set of all families $g=(g_j)_{j\in K}$ of positive functionals $g_j\in X_j^*$ with
$g_j=0$ for all but finitely many $j$ and

$$
\begin{aligned}
g_j(u)&\leq N_j(u)&&(j\in K,\ u\in(X_j)_+),
\end{aligned}
$$ (eq-test-single)

$$
\begin{aligned}
\rho^*\Bigl(\bigl(\max_{b\in E_{a,j}}g_j(b)\bigr)_{j\in B_a}\Bigr)&\leq1&&(a\in\Omega).
\end{aligned}
$$ (eq-test-groups)

Suppose that the number $W=\sup\{\rho^*((\|g_j\|)_{j\in K}):g\in\mathcal{Q}\}$ is finite, where $\|g_j\|$ is the norm of $g_j$ as a
functional on $X_j$ with the given norm. Then

$$
 N(x)=\sup_{g\in\mathcal{Q}}\sum_{j\in K}g_j(|x_j|)\qquad(x\in X)
$$

is an equivalent lattice norm on $X$ with

$$
\begin{aligned}
 \|x\|\leq N(x)&\leq W\|x\|&&(x\in X),\\
 N(\iota_ju)&\leq N_j(u)&&(j\in K,\ u\in X_j),
\end{aligned}
$$

and $(X,N)$ is $1^+$-projective.
:::

:::{prf:proof}
*The norm.* For $g\in\mathcal{Q}$ the functional $x\mapsto\sum_jg_j(x_j)$ on $X$ is positive and has the norm $\rho^*((\|g_j\|)_j)\leq W$ by
{prf:ref}`prop-absolute-sum-duality`(1). So $N(x)\leq W\|x\|$ for $x\in X$. It is clear that $N(tx)=|t|N(x)$ for $t\in\mathbb{R}$, that
$N(x+y)\leq N(x)+N(y)$, and that $|x|\leq|y|$ implies $N(x)\leq N(y)$. Condition {eq}`eq-test-single` gives $N(\iota_ju)\leq N_j(u)$.

Let $x\in X$. By {prf:ref}`thm-dual-banach-lattice`(4) there is $f\in X^*$ with $f\geq0$, $\|f\|\leq1$, and $f(|x|)=\|x\|$. For a finite set
$A\subseteq K$ let $g_j=f\circ\iota_j$ for $j\in A$ and $g_j=0$ for $j\in K\setminus A$. Then $g_j(u)\leq\|\iota_ju\|=\|u\|\leq N_j(u)$ for
$j\in A$ and $u\in(X_j)_+$. The numbers in {eq}`eq-test-groups` satisfy $\max_bg_j(b)\leq\|g_j\|$, and $\rho^*((\|g_j\|)_{j\in
A})\leq\|f\|\leq1$ by {prf:ref}`prop-absolute-sum-duality`(1). Since $\rho^*$ is monotone ({prf:ref}`prop-absolute-norm-rules`(1)),
{eq}`eq-test-groups` holds, and $g\in\mathcal{Q}$. So $N(x)\geq\sum_{j\in A}f(\iota_j|x_j|)$. The supremum of these sums over all finite $A$
is $f(|x|)=\|x\|$ by {prf:ref}`prop-absolute-sum-duality`(1). Hence $N(x)\geq\|x\|$, and $N$ is an equivalent lattice norm.

Let $a\in\Omega$, let $b_j\in E_{a,j}$ for $j\in B_a$, and let $t\in c_{00}(K)$ with $t\geq0$ and $\operatorname{supp}t\subseteq B_a$. By
{eq}`eq-test-groups` and {prf:ref}`prop-absolute-norm-rules`(4)

$$
 N\Bigl(\sum_{j\in B_a}t_j\iota_jb_j\Bigr)=\sup_{g\in\mathcal{Q}}\sum_{j\in B_a}t_jg_j(b_j)\leq\rho(t).
$$ (eq-test-elements)

*The lifts of the summands.* By {prf:ref}`prop-absolute-sum-rules`(5) $X$ is separable. Let $a_1,a_2,\dots$ be a dense sequence in the open
unit ball of $(X,N)$, let $F=\mathrm{FBL}(\mathbb{N})$, and let $q\colon F\to(X,N)$ be the lattice homomorphism with $qd_l=a_l$ for all $l$.
By {prf:ref}`prop-free-quotient-section`(1) it is a lattice quotient map. Let $0<\varepsilon\leq1$. We show that there is a lattice
homomorphism $V\colon X\to F$ with $qV=\mathrm{id}_X$ and $\|Vx\|\leq(1+\varepsilon)N(x)$ for $x\in X$. By
{prf:ref}`prop-free-quotient-section`(2) $1+\varepsilon$ is then an admissible factor of $(X,N)$, and since $\varepsilon$ is arbitrary,
$(X,N)$ is $1^+$-projective.

For $j\in K$ the map $\iota_j\colon(X_j,N_j)\to(X,N)$ is a contractive lattice homomorphism. Since $(X_j,N_j)$ is $1^+$-projective, it has a
lift along $q$ of norm at most $1+\varepsilon$. The ranges of $\iota_i$ and $\iota_j$ are disjoint for $i\neq j$. By
{prf:ref}`lem-disjoint-ranges`, applied to these lifts and, if $K$ is finite, to zero maps on $\{0\}$, there are lattice homomorphisms
$U_j\colon X_j\to F$ with $qU_j=\iota_j$ and $\|U_ju\|\leq(1+\varepsilon)N_j(u)$ for $u\in X_j$ such that the ranges of $U_i$ and $U_j$ are
disjoint for $i\neq j$. Since $F$ is separable ({prf:ref}`prop-free-lattice-truncations`(5)), there are the contractive lattice
homomorphisms $M_k\colon F\to F$ of {prf:ref}`cor-decreasing-cutoffs` for $q$. So $qM_k=q$, and for $f\in F_+$ the elements $M_kf\geq0$
decrease and $\|M_kf\|\to N(qf)$.

*The cut-offs.* Let $a\in\Omega$, and let $Q_a$ be the set of all $t\in c_{00}(K)$ with $t\geq0$, $\operatorname{supp}t\subseteq B_a$, and
$\rho(t)\leq1$. We show that there is $k_a\in\mathbb{N}$ with

$$
 \Bigl\|M_{k_a}\sum_{j\in B_a}t_jU_jb_j\Bigr\|\leq1+\varepsilon\qquad(t\in Q_a,\ b_j\in E_{a,j}\text{ for }j\in B_a).
$$ (eq-test-cutoffs)

There are only finitely many choices of the elements $b_j$, so we fix one of them and show that {eq}`eq-test-cutoffs` holds for all
sufficiently large numbers in place of $k_a$. Let $y(t)=\sum_{j\in B_a}t_jU_jb_j\geq0$. By {eq}`eq-test-elements` $N(qy(t))\leq1$, so
$\lim_k\|M_ky(t)\|\leq1$ for $t\in Q_a$. Since $\|U_jb_j\|\leq(1+\varepsilon)c\|b_j\|\leq2c$, we have $\|M_ky(t)-M_ky(t')\|\leq2c\sum_{j\in
B_a}|t_j-t'_j|$ for all $k$. By {prf:ref}`prop-absolute-norm-rules`(2) the set $Q_a$ is closed and bounded in a finite-dimensional space, so
it is compact ({prf:ref}`thm-heine-borel`). Hence it has a finite subset $Q'$ such that for every $t\in Q_a$ there is $t'\in Q'$ with
$2c\sum_j|t_j-t'_j|\leq\frac\varepsilon2$. For all large $k$ we have $\|M_ky(t')\|\leq1+\frac\varepsilon2$ for $t'\in Q'$, and then
$\|M_ky(t)\|\leq1+\varepsilon$ for all $t\in Q_a$.

For $j\in K$ let $V_j=U_j$ if $j$ belongs to no set $B_a$, and otherwise let $V_j=M_{l_j}U_j$ with $l_j=\max\{k_a:a\in\Omega,\ j\in B_a\}$.
This maximum exists, because $j$ belongs to only finitely many $B_a$. In both cases $V_j$ is a lattice homomorphism with $qV_j=\iota_j$, and
for $u\in(X_j)_+$

$$
 0\leq V_ju\leq U_ju,\qquad V_ju\leq M_{k_a}U_ju\quad(a\in\Omega,\ j\in B_a).
$$ (eq-test-comparison)

So the ranges of $V_i$ and $V_j$ are disjoint for $i\neq j$.

*The section.* Let $\varphi\in F^*$ with $\varphi\geq0$ and $\|\varphi\|\leq1$, and let $A\subseteq K$ be finite. Let
$g_j=(1+\varepsilon)^{-1}\varphi\circ V_j$ for $j\in A$ and $g_j=0$ for $j\in K\setminus A$. We show that $g=(g_j)_{j\in K}$ belongs to
$\mathcal{Q}$. For $u\in(X_j)_+$ we have $g_j(u)\leq(1+\varepsilon)^{-1}\|U_ju\|\leq N_j(u)$. Let $a\in\Omega$, and for $j\in B_a$ let $b_j$
be an element of $E_{a,j}$ at which $g_j$ is maximal. By {eq}`eq-test-comparison` and {eq}`eq-test-cutoffs`, for $t\in Q_a$

$$
 \sum_{j\in B_a}t_jg_j(b_j)\leq\frac1{1+\varepsilon}\,\varphi\Bigl(M_{k_a}\sum_{j\in B_a}t_jU_jb_j\Bigr)\leq1 .
$$

By {prf:ref}`prop-absolute-norm-rules`(4) the value of $\rho^*$ in {eq}`eq-test-groups` is the largest of the sums on the left. So
{eq}`eq-test-groups` holds, and $g\in\mathcal{Q}$.

For a family $x\in X$ of finite support let $Vx=\sum_jV_jx_j$. Since the ranges of the $V_j$ are disjoint, $|Vx|=\sum_jV_j|x_j|=V|x|$
({prf:ref}`prop-vector-lattice-rules`(5)). If the support of $x$ is contained in the finite set $A$, then with the notation above
$\varphi(|Vx|)=(1+\varepsilon)\sum_{j\in A}g_j(|x_j|)\leq(1+\varepsilon)N(x)$. Taking the maximum over all $\varphi$ we get
$\|Vx\|\leq(1+\varepsilon)N(x)$ by {prf:ref}`thm-dual-banach-lattice`(4). The families of finite support are dense in $X$. So $V$ extends to
a bounded linear map $V\colon X\to F$ with $\|Vx\|\leq(1+\varepsilon)N(x)$. By continuity ({prf:ref}`prop-lattice-norm`(1)) $|Vx|=V|x|$ and
$qVx=x$ for all $x\in X$. So $V$ is a lattice homomorphism ({prf:ref}`prop-lattice-homomorphisms`) with $qV=\mathrm{id}_X$.
:::

:::{prf:theorem} Renormings of countable sums
:label: thm-renorming-sums

Let $K$ be a nonempty countable set, $\rho$ a normalised absolute norm on $c_{00}(K)$, $(X_i)_{i\in K}$ a family of separable Banach
lattices different from $\{0\}$, and $X=\bigl(\bigoplus_{i\in K}X_i\bigr)_\rho$ with the canonical maps $\iota_i\colon X_i\to X$. Let
$\gamma_i=\gamma(X_i)$ for $i\in K$ and $\gamma=(\gamma_i)_{i\in K}$.

1. We have

   $$
    \max\Bigl\{D_{\mathrm{seq}}(\rho,\gamma),\,\sup_{i\in K}d(X_i)\Bigr\}\leq d(X)\leq\Bigl(1+\sup_{i\in K}d(X_i)\Bigr)D_{\mathrm{seq}}(\rho,\gamma).
   $$

   In particular there is an equivalent lattice norm $N$ on $X$ such that $(X,N)$ is $1^+$-projective if and only if
   $D_{\mathrm{seq}}(\rho,\gamma)<\infty$ and $\sup_{i\in K}d(X_i)<\infty$.
1. Let $c\geq1$ be a real number, and for $i\in K$ let $N_i$ be a lattice norm on $X_i$ with $\|u\|\leq N_i(u)\leq c\|u\|$ for $u\in X_i$
   such that $(X_i,N_i)$ is $1^+$-projective. Let $i(1),i(2),\dots$ and $\mathcal{C}=(C_n)_{n\in\mathbb{N}}$ be as in
   {prf:ref}`def-chronological-constant`, with $D(\mathcal{C})<\infty$. Then there is an equivalent lattice norm $N$ on $X$ such that
   $(X,N)$ is $1^+$-projective and

   $$
   \begin{aligned}
    \|x\|\leq N(x)&\leq(1+c)D(\mathcal{C})\|x\|&&(x\in X),\\
    N(\iota_iu)&\leq N_i(u)&&(i\in K,\ u\in X_i).
   \end{aligned}
   $$
1. Suppose that all $X_i$ are $1^+$-projective. Then $d(X)\leq2D_{\mathrm{seq}}(\rho,\gamma)$. If $\lambda$ is an admissible factor of $X$,
   then there is an equivalent lattice norm $N$ on $X$ such that $(X,N)$ is $1^+$-projective, $\|x\|\leq N(x)\leq2\lambda\|x\|$ for $x\in
   X$, and $N(\iota_iu)=\|u\|$ for $i\in K$ and $u\in X_i$.
:::

:::{prf:proof}
(2) Let $I=\{i\in K:\gamma_i>0\}$. For $i\in I$ let $\nu_i$ be the smallest $n$ with $i(n)=i$, and let

$$
 B_i=\{j\in I\cap C_{\nu_i}:\nu_j\geq\nu_i\}.
$$

The numbers $\nu_i$ are pairwise distinct. The set $B_i$ is finite, and it contains $i$, because $i(\nu_i)\in C_{\nu_i}$. If $j\in B_i$,
then $\nu_i\leq\nu_j$. So every $j\in K$ belongs to only finitely many sets $B_i$. For $i\in I$ and $j\in B_i$ we have
$\gamma_j/(1+c\gamma_i)<\gamma_j$. So by {prf:ref}`lem-positive-dual-tests`(1) there is a finite nonempty set $E_{i,j}$ of elements
$b\in(X_j)_+$ with $\|b\|\leq1$ and

$$
 \max_{b\in E_{i,j}}f(b)\geq\frac{\gamma_j}{1+c\gamma_i}\|f\|\qquad(f\in X_j^*,\ f\geq0).
$$ (eq-renorming-tests)

We apply {prf:ref}`lem-test-set-norms` to $\Omega=I$, to the sets $B_i$ and $E_{i,j}$, and to the norms $N_j$. It is enough to show that
$W\leq(1+c)D(\mathcal{C})$.

Let $g\in\mathcal{Q}$ and $z_j=\|g_j\|$ for $j\in K$. By {eq}`eq-test-single` $0\leq z_j\leq c$. For $i\in I$ the inequalities
{eq}`eq-renorming-tests` and {eq}`eq-test-groups` give $\rho^*((\gamma_jz_j)_{j\in B_i})\leq1+c\gamma_i$. If the coordinate $\gamma_iz_i$ is
replaced by $z_i$, the norm increases by at most $(1-\gamma_i)z_i\leq(1-\gamma_i)c$. So

$$
 \rho^*\Bigl(z_ie_i+\sum_{j\in B_i\setminus\{i\}}\gamma_jz_je_j\Bigr)\leq1+c\gamma_i+(1-\gamma_i)c=1+c\qquad(i\in I).
$$ (eq-renorming-rows)

We have to show that $\rho^*(z)\leq(1+c)D(\mathcal{C})$, and we may suppose that $z\neq0$. Let $H$ be the support of $z$, a finite nonempty
set. For $i\in H\cap I$ let $n_i=\nu_i$. For $i\in H\setminus I$ let $n_i$ be a number with $i(n_i)=i$ that is larger than all $\nu_j$ with
$j\in H\cap I$. It exists, because $i$ occurs infinitely often in the sequence. This is a selection. We consider the rows $r_i(z)$ of
{eq}`eq-chronological-row`, in which the terms with $\gamma_j=0$ vanish. For $i\in H\cap I$ all other terms belong to indices $j\in I\cap
C_{\nu_i}$ with $\nu_j>\nu_i$, that is, to $j\in B_i\setminus\{i\}$. So $\rho^*(r_i(z))\leq1+c$ by {eq}`eq-renorming-rows`. For $i\in
H\setminus I$ all $j\in H$ with $n_j>n_i$ belong to $H\setminus I$. So $r_i(z)=z_ie_i$ and $\rho^*(r_i(z))=z_i\leq c$. Hence
$\rho^*(r_i(z/(1+c)))\leq1$ for all $i\in H$, and $\rho^*(z)\leq(1+c)D(\mathcal{C})$ by the definition of $D(\mathcal{C})$.

(1) For $i\in K$ the band $\iota_i(X_i)$ of $X$ is a projection band that is isometrically lattice isomorphic to $X_i$
({prf:ref}`prop-absolute-sum-rules`(2)). So $d(X_i)\leq d(X)$ by {prf:ref}`prop-projective-distortion`(3). If $\lambda$ is a real number
with $\lambda>d(X)$, then $\lambda$ is an admissible factor of $X$ by {prf:ref}`prop-projective-distortion`(2), and $\lambda\geq
D_{\mathrm{seq}}(\rho,\gamma)$ by {prf:ref}`thm-countable-sums-constant`(1). So $D_{\mathrm{seq}}(\rho,\gamma)\leq d(X)$. For the upper
estimate we may suppose that $D_{\mathrm{seq}}(\rho,\gamma)<\infty$ and that there is a real number $c>\sup_id(X_i)$. For $i\in K$ there is
an equivalent lattice norm on $X_i$ of distortion less than $c$ for which $X_i$ is $1^+$-projective, and a multiple $N_i$ of it satisfies
the assumption in (2). Let $\mathcal{C}$ satisfy $D(\mathcal{C})<\infty$. By (2) $d(X)\leq(1+c)D(\mathcal{C})$. We take the infimum over
$\mathcal{C}$ and then over $c$.

(3) The first assertion follows from (1), because $d(X_i)=1$ for all $i$. Let $\lambda$ be an admissible factor of $X$. By
{prf:ref}`thm-countable-sums-constant`(1) $\lambda\in\Lambda(\rho,\gamma)$. So there are $\mathcal{C}$ and margins with
{eq}`eq-chronological-margins`, and in particular $D(\mathcal{C})\leq\lambda$. We apply (2) with $c=1$ and with the given norms
$N_i=\|\cdot\|$. Then $\|u\|=\|\iota_iu\|\leq N(\iota_iu)\leq\|u\|$ for $u\in X_i$.
:::

If a summand has an order unit and is $\infty$-projective, its projective distortion is bounded by the reciprocal of its positive dual
constant. So the condition on the numbers $d(X_i)$ in {prf:ref}`thm-renorming-sums` has to be checked only for the summands for which
$\gamma(X_i)$ is small.

:::{prf:corollary} Order units
:label: cor-renorming-order-units

1. Let $Y\neq\{0\}$ be a separable $\infty$-projective Banach lattice with an order unit. Then $\gamma(Y)>0$ and

   $$
    d(Y)\leq\frac1{\gamma(Y)} .
   $$

   More precisely, let $0<\beta<\gamma(Y)$, and let $E$ be a finite nonempty set of elements $b\in Y_+$ with $\|b\|\leq1$ such that
   $\max_{b\in E}g(b)\geq\beta\|g\|$ for all $g\in Y^*$ with $g\geq0$. Then

   $$
    N(x)=\sup\Bigl\{g(|x|):g\in Y^*,\ g\geq0,\ \max_{b\in E}g(b)\leq1\Bigr\}\qquad(x\in Y)
   $$

   is a lattice norm with $\|x\|\leq N(x)\leq\beta^{-1}\|x\|$ for $x\in Y$, and $(Y,N)$ is $1^+$-projective. In particular a separable
   $\infty$-projective Banach lattice $Y\neq\{0\}$ with $\gamma(Y)=1$ is $1^+$-projective.
1. Let $K$, $\rho$, $(X_i)_{i\in K}$, $X$, and $\gamma$ be as in {prf:ref}`thm-renorming-sums`. Suppose that $X$ is $\infty$-projective, let
   $0<\tau\leq1$ and $c\geq1$, and suppose that $d(X_i)\leq c$ for all $i\in K$ with $\gamma_i<\tau$. Then
   $D_{\mathrm{seq}}(\rho,\gamma)<\infty$ and

   $$
    d(X)\leq\bigl(1+\max\{c,\tau^{-1}\}\bigr)D_{\mathrm{seq}}(\rho,\gamma).
   $$
:::

:::{prf:proof}
(1) By {prf:ref}`lem-positive-dual-tests`(2) $\gamma(Y)>0$, and by part (1) of the same lemma there is a set $E$ for every $\beta$ with
$0<\beta<\gamma(Y)$. If $g\geq0$ and $\max_{b\in E}g(b)\leq1$, then $\|g\|\leq\beta^{-1}$, so $N(x)\leq\beta^{-1}\|x\|$. Every $g\geq0$ with
$\|g\|\leq1$ is admitted in the supremum, so $N(x)\geq\|x\|$ by {prf:ref}`thm-dual-banach-lattice`(4). It is clear that $N$ is a lattice
norm and that $N(b)\leq1$ for $b\in E$.

By {prf:ref}`lem-projective-retract`, applied to the identity maps, $(Y,N)$ is $\infty$-projective. Let $F=\mathrm{FBL}(\mathbb{N})$, and
let $q\colon F\to(Y,N)$ be the lattice quotient map of {prf:ref}`prop-free-quotient-section` for a dense sequence in the open unit ball of
$(Y,N)$. By part (2) of that proposition there is a lattice homomorphism $S\colon Y\to F$ with $qS=\mathrm{id}_Y$. Let $M_k\colon F\to F$ be
the contractive lattice homomorphisms of {prf:ref}`cor-decreasing-cutoffs` for $q$; note that $F$ is separable by
{prf:ref}`prop-free-lattice-truncations`(5). For $b\in E$ we have $\|M_kSb\|\to N(qSb)=N(b)\leq1$. Let $\varepsilon>0$. There is $k$ with
$\|M_kSb\|\leq1+\varepsilon$ for all $b\in E$. The lattice homomorphism $V=M_kS$ satisfies $qV=\mathrm{id}_Y$. Let $\varphi\in F^*$ with
$\varphi\geq0$ and $\|\varphi\|\leq1$. The functional $(1+\varepsilon)^{-1}\varphi\circ V$ is positive, and its values on $E$ are at most
$1$. So $\varphi(|Vx|)=\varphi(V|x|)\leq(1+\varepsilon)N(x)$ for $x\in Y$, and $\|Vx\|\leq(1+\varepsilon)N(x)$ by
{prf:ref}`thm-dual-banach-lattice`(4). By {prf:ref}`prop-free-quotient-section`(2) $1+\varepsilon$ is an admissible factor of $(Y,N)$. So
$(Y,N)$ is $1^+$-projective, and $d(Y)\leq\beta^{-1}$. Letting $\beta\to\gamma(Y)$ we get the estimate for $d(Y)$. If $\gamma(Y)=1$, then
$d(Y)=1$, and $Y$ is $1^+$-projective by {prf:ref}`prop-projective-distortion`(2). The assumption that $Y$ has an order unit is satisfied in
this case by {prf:ref}`lem-positive-dual-tests`(2).

(2) By {prf:ref}`prop-absolute-sum-rules`(4) all $X_i$ are $\infty$-projective. If $\gamma_i\geq\tau$, then $X_i$ has an order unit
({prf:ref}`lem-positive-dual-tests`(2)), and $d(X_i)\leq\gamma_i^{-1}\leq\tau^{-1}$ by (1). So $\sup_id(X_i)\leq\max\{c,\tau^{-1}\}$. By
{prf:ref}`thm-countable-sums-constant`(1) $D_{\mathrm{seq}}(\rho,\gamma)<\infty$. The estimate follows from
{prf:ref}`thm-renorming-sums`(1).
:::

The estimate in (1) is not sharp in general. The lattices of clipped generators in {prf:ref}`ex-clipped-free-lattice` are $1^+$-projective,
and their positive dual constants take all values in $(0,1]$. For sums with the $\ell^1$-norm the distortion is determined by the summands.

:::{prf:proposition} Sums with the $\ell^1$-norm
:label: prop-distortion-ell-one-sums

Let $(Y_n)_{n\in K}$ be a family of separable Banach lattices, where $K$ is countable and nonempty, and let $Y=\bigl(\bigoplus_{n\in
K}Y_n\bigr)_{\ell^1}$. Then

$$
 d(Y)=\sup_{n\in K}d(Y_n).
$$
:::

:::{prf:proof}
By {prf:ref}`prop-ell-one-fixed-factor`(3) $d(Y_n)\leq d(Y)$ for every $n$. Let $c$ be a real number with $c>\sup_nd(Y_n)$. For $n\in K$
there is a lattice norm $N_n$ on $Y_n$ with $\|u\|\leq N_n(u)\leq c\|u\|$ for $u\in Y_n$ such that $(Y_n,N_n)$ is $1^+$-projective. Then
$N(y)=\sum_nN_n(y_n)$ is a lattice norm on $Y$ with $\|y\|\leq N(y)\leq c\|y\|$, and $(Y,N)$ is the $\ell^1$-sum of the Banach lattices
$(Y_n,N_n)$. These are separable, so their positive cones have quasi-interior points ({prf:ref}`prop-principal-ideals`(4)), and $(Y,N)$ is
$1^+$-projective by {prf:ref}`thm-ell-one-sums`(1). So $d(Y)\leq c$.
:::

By {prf:ref}`prop-projective-distortion`(2) a Banach lattice with $d(Y)<\infty$ is $\infty$-projective. The converse is not true, even for
separable Banach lattices. This is shown on [](#sec-renormings-projectivity). By {prf:ref}`prop-distortion-ell-one-sums` and
{prf:ref}`prop-ell-one-fixed-factor`(2) it is enough to find separable Banach lattices $Y_n$, $n\in\mathbb{N}$, with a common admissible
factor $\lambda$ and with $\sup_nd(Y_n)=\infty$: their $\ell^1$-sum $Y$ is separable and $\lambda$-projective, and $d(Y)=\infty$.

(sec-exact-distortions)=
## Exact values of the distortion

If every summand has the positive dual constant $1$ or no order unit, then the factor $2$ in {prf:ref}`thm-renorming-sums`(3) is not needed.
The number $D$ in the next result is the infimum of the admissible factors of $X$ by {prf:ref}`cor-cover-constant`(1).

:::{prf:corollary} The distortion for locally finite covers
:label: cor-distortion-cover-constant

Let $K$ be a nonempty countable set that is the union of two disjoint sets $I$ and $J$, and let $\rho$ be a normalised absolute norm on
$c_{00}(K)$. Let $(X_k)_{k\in K}$ be a family of separable $1^+$-projective Banach lattices different from $\{0\}$ such that $\gamma(X_i)=1$
for $i\in I$ and $X_j$ has no order unit for $j\in J$. Let $X=\bigl(\bigoplus_{k\in K}X_k\bigr)_\rho$, and let $D\in[1,\infty]$ be the
number in {eq}`eq-cover-constant`. Then $d(X)=D$. In particular $X$ has an equivalent lattice norm $N$ for which $(X,N)$ is $1^+$-projective
if and only if $X$ is $\infty$-projective, and $d(X)$ is the infimum of the admissible factors of $X$.
:::

:::{prf:proof}
By {prf:ref}`prop-projective-distortion`(2) every real number $\lambda>d(X)$ is an admissible factor of $X$, so $\lambda\geq D$ by
{prf:ref}`cor-cover-constant`(1). Hence $D\leq d(X)$. For the other inequality let $\lambda$ be a real number with $\lambda>D$. By the
definition of $D$ there are a locally finite cover $\mathcal{G}$ of $I$ and a number $C\leq\lambda$ with

$$
 H_{\mathcal{G}}(s)+\sum_{j\in J}|t_j|\leq C\rho(s,t)\qquad(s\in c_{00}(I),\ t\in c_{00}(J)),
$$

where $H_{\mathcal{G}}$ is the decomposition norm of $\rho_I$ for $\mathcal{G}$. Let $\widetilde\rho(s,t)$ be the left-hand side. By
{prf:ref}`prop-cover-decomposition-norm`(1) $\widetilde\rho$ is a normalised absolute norm on $c_{00}(K)$, and by the same statement

$$
 \rho(s,t)\leq\rho_I(s)+\sum_{j\in J}|t_j|\leq\widetilde\rho(s,t)\leq C\rho(s,t) .
$$

So by {prf:ref}`prop-absolute-sum-rules`(7) $X$ and $\widetilde X=\bigl(\bigoplus_{k\in K}X_k\bigr)_{\widetilde\rho}$ are the same vector
lattice, and the norm $N$ of $\widetilde X$ satisfies $\|x\|\leq N(x)\leq C\|x\|$. The restriction of $\widetilde\rho$ to $c_{00}(I)$ is
$H_{\mathcal{G}}$, and the decomposition norm of $H_{\mathcal{G}}$ for $\mathcal{G}$ is $H_{\mathcal{G}}$
({prf:ref}`prop-cover-decomposition-norm`(5)). So the supremum in {eq}`eq-cover-constant` for $\widetilde\rho$ and $\mathcal{G}$ is
$\sup\{\widetilde\rho(s,t):s,t\geq0,\ \widetilde\rho(s,t)\leq1\}=1$, and the number that belongs to $\widetilde X$ is $1$. By
{prf:ref}`cor-cover-constant`(3) $\widetilde X=(X,N)$ is $1^+$-projective. Hence $d(X)\leq C\leq\lambda$.

The last assertion follows, because $X$ is $\infty$-projective if and only if $D<\infty$, by {prf:ref}`cor-cover-constant`(1).
:::

For example, let $X=\ell^1\oplus_\infty\mathbb{R}$. Here $J$ and $I$ have one element each, $\gamma(\mathbb{R})=1$, and
$D=\sup\{s+t:s,t\geq0,\ \max\{s,t\}\leq1\}=2$. So $d(X)=2$, and the norm $\|x\|_1+|y|$, which satisfies
$\max\{\|x\|_1,|y|\}\leq\|x\|_1+|y|\leq2\max\{\|x\|_1,|y|\}$, has the smallest possible distortion.

If some of the positive dual constants are strictly between $0$ and $1$, the distortion can be larger than the infimum of the admissible
factors. It can be computed if the summands with these constants are the lattices $B_C$ of {prf:ref}`ex-clipped-free-lattice`. The next
lemma describes the lattice homomorphisms $B_C\to\mathbb{R}$ that are needed for this.

:::{prf:lemma} Real-valued lattice homomorphisms on lattices of clipped generators
:label: lem-clipped-characters

Let $C\geq1$, let $P\colon\mathrm{FBL}(\mathbb{N})\to\mathrm{FBL}(\mathbb{N})$ and $B_C=P(\mathrm{FBL}(\mathbb{N}))$ be as in
{prf:ref}`ex-clipped-free-lattice`, and let $w_k=Pd_k$ for $k\in\mathbb{N}$. Then $w_1=d_1$ and $\|w_k\|=1$ for all $k$.

1. $\omega(f)=f(1/C,0,0,\dots)$ defines a lattice homomorphism $\omega\colon B_C\to\mathbb{R}$ with $\omega(|w_1|)=\|\omega\|=1/C$.
1. Let $\varphi\colon B_C\to\mathbb{R}$ be a lattice homomorphism with $\varphi(|w_1|)>0$. For $k\geq2$ there are lattice homomorphisms
   $\varphi_k\colon B_C\to\mathbb{R}$ with

   $$
    \varphi_k(|w_1|)=\varphi(|w_1|),\qquad\|\varphi_k\|=\varphi_k(|w_k|)=C\varphi(|w_1|),
   $$

   and $\varphi_k(f)\to\varphi(f)$ for $k\to\infty$ and every $f\in B_C$.
:::

:::{prf:proof}
By {prf:ref}`ex-clipped-free-lattice`(1) $\|w_k\|\leq1$. We have $w_1=d_1$ and $w_k=(d_k\wedge C|d_1|)\vee(-C|d_1|)$ for $k\geq2$. So
$w_k(t)=1$ for the point $t\in[-1,1]^{\mathbb{N}}$ with $t_1=1/C$, $t_k=1$, and $0$ elsewhere, and $\|w_k\|\geq1$ by
{prf:ref}`prop-free-lattice-set`(3).

(1) Evaluations at points are lattice homomorphisms, and $|f(1/C,0,0,\dots)|\leq\|f\|/C$ by {prf:ref}`prop-free-lattice-set`(3). Moreover
$\omega(|w_1|)=1/C$ and $\|w_1\|=1$.

(2) Let $v_k=\varphi(w_k)$ and $a=|v_1|=\varphi(|w_1|)>0$. By {prf:ref}`ex-clipped-free-lattice`(2) $|w_k|\leq C|w_1|$, so $|v_k|\leq Ca$
for all $k$. For a sequence $s=(s_n)$ with $|s_n|\leq Ca$ for all $n$ the map $f\mapsto f(s)=Ca\,f(s/(Ca))$ of
{prf:ref}`prop-free-lattice-set`(6) is a lattice homomorphism of $\mathrm{FBL}(\mathbb{N})$ into $\mathbb{R}$ with
$|f(s)|\leq\|f\|\sup_n|s_n|$. For $s=v$ it agrees with $\varphi\circ P$ at the generators. So $\varphi(Pf)=f(v)$ for
$f\in\mathrm{FBL}(\mathbb{N})$ by the uniqueness in part (4) of that proposition, and $\varphi(f)=f(v)$ for $f\in B_C$, because $Pf=f$.

For $k\geq2$ let $v^{(k)}$ be the sequence that agrees with $v$ except that its $k$-th member is $Ca$, and let $\varphi_k(f)=f(v^{(k)})$ for
$f\in B_C$. Then $\varphi_k(w_1)=v_1$, so $\varphi_k(|w_1|)=a$, and $\|\varphi_k\|\leq Ca$. Moreover $\varphi_k(w_k)=(Ca\wedge
C|v_1|)\vee(-C|v_1|)=Ca$, and $\|w_k\|=1$. So $\|\varphi_k\|=\varphi_k(|w_k|)=Ca$. For $k\to\infty$ the sequences $v^{(k)}$ converge to $v$
in every coordinate. So $\varphi_k(f)\to\varphi(f)$ for $f\in B_C$ by the continuity in {prf:ref}`prop-free-lattice-set`(6).
:::

:::{prf:theorem} The distortion of sums with clipped generators
:label: thm-distortion-clipped-sums

Let $K$ be a nonempty countable set, $\rho$ a normalised absolute norm on $c_{00}(K)$, $(X_i)_{i\in K}$ a family of separable
$1^+$-projective Banach lattices different from $\{0\}$, and $X=\bigl(\bigoplus_{i\in K}X_i\bigr)_\rho$ with the canonical maps
$\iota_i\colon X_i\to X$. Let $\gamma_i=\gamma(X_i)$ for $i\in K$. For a locally finite cover $\mathcal{G}$ of $K$ let

$$
 R(\mathcal{G})=\sup\bigl\{\rho^*(z):z\in c_{00}(K)\cap[0,1]^K,\ \rho^*\bigl((\gamma_iz_i)_{i\in B}\bigr)\leq1\text{ for all }B\in\mathcal{G}\bigr\},
$$ (eq-cover-distortion)

a number in $[1,\infty]$.

1. $d(X)\leq\inf_{\mathcal{G}}R(\mathcal{G})$, where the infimum is taken over all locally finite covers $\mathcal{G}$ of $K$.
1. If every $X_i$ with $0<\gamma_i<1$ is isometrically lattice isomorphic to the Banach lattice $B_{1/\gamma_i}$ of
   {prf:ref}`ex-clipped-free-lattice`, then $d(X)=\inf_{\mathcal{G}}R(\mathcal{G})$.
1. If $K$ is finite, then $\inf_{\mathcal{G}}R(\mathcal{G})=D_{\mathrm{sim}}(\rho,(\gamma_i)_{i\in K})$, where $K$ is identified with
   $\{1,\dots,m\}$ for the number $m$ of its elements. If moreover every $X_i$ is isometrically lattice isomorphic to $B_{C_i}$ for some
   $C_i\geq1$, then there is an equivalent lattice norm $N$ on $X$ of distortion $d(X)=D_{\mathrm{sim}}(\rho,(1/C_i)_{i\in K})$ such that
   $(X,N)$ is $1^+$-projective and $N(\iota_iu)=\|u\|$ for $i\in K$ and $u\in X_i$.
:::

:::{prf:proof}
We have $R(\mathcal{G})\geq1$, because $z=e_i$ is admitted in {eq}`eq-cover-distortion`.

(1) Let $R(\mathcal{G})<\infty$ and $0<\varepsilon<1$. For $B\in\mathcal{G}$ and $j\in B$ {prf:ref}`lem-positive-dual-tests`(1) gives a
finite nonempty set $E_{B,j}$ of elements $b\in(X_j)_+$ with $\|b\|\leq1$ and $\max_{b\in E_{B,j}}f(b)\geq(1-\varepsilon)\gamma_j\|f\|$ for
all $f\geq0$ in $X_j^*$; for $\gamma_j=0$ we take $\{0\}$. We apply {prf:ref}`lem-test-set-norms` to $\Omega=\mathcal{G}$, to the sets
$B_a=a$ for $a\in\mathcal{G}$ and $E_{B,j}$, to the given norms $N_j=\|\cdot\|$, and to $c=1$. Let $g\in\mathcal{Q}$ and
$z_j=(1-\varepsilon)\|g_j\|$. By {eq}`eq-test-single` $0\leq z_j\leq1$, and by {eq}`eq-test-groups` $\rho^*((\gamma_jz_j)_{j\in B})\leq1$
for $B\in\mathcal{G}$. So $\rho^*(z)\leq R(\mathcal{G})$. Hence $W\leq R(\mathcal{G})/(1-\varepsilon)$, and the lemma gives $d(X)\leq
R(\mathcal{G})/(1-\varepsilon)$. This is true for all $\varepsilon\in(0,1)$.

(2) Let $N$ be an equivalent lattice norm on $X$ such that $(X,N)$ is $1^+$-projective, multiplied by a positive number such that $\|x\|\leq
N(x)\leq C\|x\|$ for $x\in X$, where $C$ is its distortion. We show that for every $\varepsilon$ with $0<\varepsilon<1$ there is a locally
finite cover $\mathcal{G}$ of $K$ with

$$
 (1-\varepsilon)R(\mathcal{G})\leq(1+\varepsilon)C .
$$ (eq-cover-distortion-lower)

Then $\inf_{\mathcal{G}}R(\mathcal{G})\leq C$, and (2) follows from (1). For $f\in X^*$ let $N^*(f)=\sup\{|f(x)|:N(x)\leq1\}$.

*Notation.* By {prf:ref}`prop-absolute-sum-rules`(1) and (5) there is a dense sequence $a_1,a_2,\dots$ in the open unit ball of $(X,N)$ such
that every $a_l$ has finite support. Write $a_l(i)\in X_i$ for its coordinates. Let $F=\mathrm{FBL}(\mathbb{N})$, and let $q\colon
F\to(X,N)$ be the lattice quotient map with $qd_l=a_l$ for all $l$. By {prf:ref}`prop-free-quotient-section`(2), for every $\eta>0$ there is
a lattice homomorphism $S\colon X\to F$ with $qS=\mathrm{id}_X$ and $\|Sx\|\leq(1+\eta)N(x)$ for $x\in X$. If $\Psi\in F^*$ is positive,
then $\Psi\circ S$ is positive, and by {prf:ref}`cor-free-positive-functionals`

$$
 N^*(\Psi\circ S)\leq(1+\eta)\|\Psi\|=(1+\eta)\sup_{l\in\mathbb{N}}\Psi(|d_l|).
$$ (eq-pullback-by-section)

For $M\in\mathbb{N}$ let $P_M\colon F\to F$ be the truncation of {prf:ref}`prop-free-lattice-truncations` for the set $\{1,\dots,M\}$. It is
a contractive lattice homomorphism with $P_Md_l=d_l$ for $l\leq M$ and $P_Md_l=0$ for $l>M$, and $P_Mf\to f$ for $M\to\infty$ and $f\in F$.
If $S$ is a section as above and $\psi\in X^*$, then $\psi(qP_MSx)\to\psi(x)$ for $x\in X$. If $\psi$ is positive, or a lattice homomorphism
into $\mathbb{R}$, then so is $\psi\circ qP_MS$.

Let $K_0$, $K_1$, and $K_2$ be the sets of all $i\in K$ with $\gamma_i=0$, with $\gamma_i=1$, and with $0<\gamma_i<1$. For $i\in K_2$ let
$C_i=1/\gamma_i$. We identify $X_i$ with $B_{C_i}$ and use the elements $w_1,w_2,\dots$ of {prf:ref}`lem-clipped-characters`.

*The first functionals and the cover.* For $i\in K_1$ choose $y_i\in(X_i)_+$ with $\|y_i\|=1$ and a positive functional $\omega_i\in X_i^*$
with $\|\omega_i\|=\omega_i(y_i)=1$ ({prf:ref}`thm-dual-banach-lattice`(4)). For $i\in K_2$ let $\omega_i$ be the lattice homomorphism of
{prf:ref}`lem-clipped-characters`(1) on $B_{C_i}$. So $\|\omega_i\|=\omega_i(|w_1|)=\gamma_i$. For $i\in K_0$ let $\omega_i=0$. Then
$\|\omega_i\|=\gamma_i$ for all $i\in K$. Let $S_0$ be a section as above for $\eta=\varepsilon$. For $i\in K$ we choose $M_i\in\mathbb{N}$
such that

$$
 \psi^0_i=\omega_i\circ\pi_i\circ qP_{M_i}S_0
$$

satisfies $\psi^0_i(\iota_iy_i)\geq1-\varepsilon$ if $i\in K_1$, and $|\psi^0_i(\iota_i|w_1|)-\gamma_i|\leq\varepsilon\gamma_i$ if $i\in
K_2$. For $i\in K_0$ we take $M_i=1$. Let $\mathcal{G}$ consist of all sets $\{i\}$ with $i\in K$ and of all nonempty sets among

$$
 G_l=\{i\in K:l\leq M_i,\ a_l(i)\neq0\}\qquad(l\in\mathbb{N}).
$$

These sets are finite, and $i$ belongs to $G_l$ only if $l\leq M_i$. So $\mathcal{G}$ is a locally finite cover of $K$. It does not depend
on the elements $z$ that are considered now.

Let $z\in c_{00}(K)$ be an element that is admitted in {eq}`eq-cover-distortion` for this cover, and let $H$ be its support. We show that
$(1-\varepsilon)\rho^*(z)\leq(1+\varepsilon)C$, and we may suppose that $z\neq0$. Let $\Phi_0=\sum_{i\in H}z_i\psi^0_i$. This is
$\Psi_0\circ S_0$ for the positive functional $\Psi_0=\sum_{i\in H}z_i\,\omega_i\circ\pi_i\circ qP_{M_i}$ on $F$. Since $q|d_l|=|a_l|$, we
have for all $l$

$$
 \Psi_0(|d_l|)=\sum_{i\in H,\,l\leq M_i}z_i\omega_i(|a_l(i)|)\leq\sum_{i\in G_l}\gamma_iz_i\|a_l(i)\|\leq\rho^*\bigl((\gamma_iz_i)_{i\in G_l}\bigr)\|a_l\|\leq1
$$

by {prf:ref}`prop-absolute-norm-rules`(4), and $\|a_l\|\leq N(a_l)<1$. So $N^*(\Phi_0)\leq1+\varepsilon$ by {eq}`eq-pullback-by-section`.

*Replacing the functionals.* Let $j_1,\dots,j_r$ be the different elements of $H\setminus K_1$. If $r=0$, the next step is omitted. Let
$s\in\mathbb{N}$ with $s\geq2$ and $r/s<(1-\varepsilon)\gamma_i$ for all $i\in H\cap K_2$. For $n=1,\dots,r$ we construct positive
functionals $\psi^n_i\in X^*$, $i\in H$, and an element $y_{j_n}\in(X_{j_n})_+$ with $\|y_{j_n}\|=1$ with the following properties, where
$\Phi_n=\sum_{i\in H}z_i\psi^n_i$. We call $j_1,\dots,j_n$ the indices that are treated in the first $n$ steps.

- (a) If $i\in H\cap K_2$ is not treated in the first $n$ steps, then $\psi^n_i$ is a lattice homomorphism into $\mathbb{R}$, and
  $\psi^n_i(\iota_i|w_1|)$ differs from $\psi^{n-1}_i(\iota_i|w_1|)$ by at most $\frac1s$. If $i\in H\cap K_0$ is not treated in the first
  $n$ steps, then $\psi^n_i=0$.
- (b) If $i\in H\cap K_1$, or if $i$ is treated in the first $n-1$ steps, then $\psi^n_i(\iota_iy_i)$ differs from
  $\psi^{n-1}_i(\iota_iy_i)$ by at most $\frac1s$.
- (c) For $j=j_n$ we have $\psi^n_j(\iota_jy_j)\geq(1-\frac1s)\|\psi^n_j\|$. If $\gamma_j=0$, then $\|\psi^n_j\|=1$. If $\gamma_j>0$, then
  $\|\psi^n_j\|=C_j\psi^{n-1}_j(\iota_j|w_1|)$.
- (d) $N^*(\Phi_n)\leq(1+\frac1s)\max\{N^*(\Phi_{n-1})+\frac1s,\ \|\psi^n_{j_n}\|\}$.

Suppose that the functionals with the upper index $n-1$ are constructed, and let $j=j_n$. Let $S$ be a section as above for $\eta=\frac1s$.
For $i\in H\setminus\{j\}$ let

$$
 \psi^n_i=\psi^{n-1}_i\circ qP_MS ,
$$

where $M\in\mathbb{N}$ is so large that the inequalities in (a) and (b) hold; these are conditions at finitely many elements of $X$. Then
(a) and (b) are satisfied.

Let $\gamma_j=0$. Then $\psi^{n-1}_j=0$. By {prf:ref}`lem-positive-dual-tests`(4) there are positive functionals $f_k\in X_j^*$,
$k\in\mathbb{N}$, with $\|f_k\|=1$ that converge weak* to $0$. Let $\psi^n_j=f_k\circ\pi_j$, where $k$ is so large that

$$
 \bigl|\psi^n_j(|a_l|)-\psi^{n-1}_j(|a_l|)\bigr|\leq\frac1s\qquad(l\leq M),
$$ (eq-replacement-close)

and let $y_j\in(X_j)_+$ with $\|y_j\|=1$ and $f_k(y_j)\geq1-\frac1s$ ({prf:ref}`thm-dual-banach-lattice`(2)). This gives (c), since
$\|f_k\circ\pi_j\|=\|f_k\|$.

Let $\gamma_j>0$, so $j\in K_2$. By (a) for the smaller indices $\psi=\psi^{n-1}_j$ is a lattice homomorphism into $\mathbb{R}$, and
$\psi(\iota_j|w_1|)\geq(1-\varepsilon)\gamma_j-\frac{n-1}s>0$. For $i\neq j$ and $u\in X_i$ we have $\iota_i|u|\wedge\iota_j|w_1|=0$, so
$\min\{\psi(\iota_i|u|),\psi(\iota_j|w_1|)\}=0$ and $\psi(\iota_iu)=0$. Since the families of finite support are dense in $X$, it follows
that $\psi=\varphi\circ\pi_j$ for the lattice homomorphism $\varphi=\psi\circ\iota_j$ on $X_j=B_{C_j}$. Let $\varphi_k$ be as in
{prf:ref}`lem-clipped-characters`(2) for $\varphi$, let $\psi^n_j=\varphi_k\circ\pi_j$, where $k$ is so large that
{eq}`eq-replacement-close` holds, and let $y_j=|w_k|$. This gives (c), since
$\psi^n_j(\iota_jy_j)=\varphi_k(|w_k|)=\|\varphi_k\|=\|\psi^n_j\|=C_j\varphi(|w_1|)$.

It remains to prove (d). Since $qS=\mathrm{id}_X$, we have $\Phi_n=\Psi\circ S$ for the positive functional

$$
 \Psi=\sum_{i\in H\setminus\{j\}}z_i\,\psi^{n-1}_i\circ qP_M+z_j\,\psi^n_j\circ q
$$

on $F$. For $l\leq M$ we have, by {eq}`eq-replacement-close` and since $z_j\leq1$ and $N(a_l)<1$,

$$
 \Psi(|d_l|)=\sum_{i\in H\setminus\{j\}}z_i\psi^{n-1}_i(|a_l|)+z_j\psi^n_j(|a_l|)\leq\Phi_{n-1}(|a_l|)+\frac1s\leq N^*(\Phi_{n-1})+\frac1s .
$$

For $l>M$ we have $\Psi(|d_l|)=z_j\psi^n_j(|a_l|)\leq\|\psi^n_j\|\,\|a_l\|\leq\|\psi^n_j\|$. So (d) follows from
{eq}`eq-pullback-by-section`.

*The conclusion.* The numbers $r$, $\varepsilon$, and $\gamma_i$, $i\in H$, are fixed, and $s$ can be arbitrarily large. In this paragraph
$\kappa(s)$ stands for numbers that depend only on these data and on $s$ and converge to $0$ for $s\to\infty$. If $j=j_n$ and $\gamma_j>0$,
then (a) gives $|\psi^{n-1}_j(\iota_j|w_1|)-\gamma_j|\leq\varepsilon\gamma_j+\frac{n-1}s$. So by (c) the number $\|\psi^n_j\|$ lies between
$1-\varepsilon-\kappa(s)$ and $1+\varepsilon+\kappa(s)$. This is also true if $\gamma_j=0$. Since $N^*(\Phi_0)\leq1+\varepsilon$, we get
$N^*(\Phi_r)\leq1+\varepsilon+\kappa(s)$ from (d) by induction. By (b) and (c) $\psi^r_i(\iota_iy_i)\geq1-\varepsilon-\kappa(s)$ for all
$i\in H$.

By {prf:ref}`prop-absolute-norm-rules`(4) there is $t\in c_{00}(K)$ with $t\geq0$, $\operatorname{supp}t\subseteq H$, $\rho(t)\leq1$, and
$\sum_iz_it_i=\rho^*(z)$. The element $x=\sum_{i\in H}t_i\iota_iy_i\geq0$ of $X$ has the norm $\rho(t)\leq1$, so $N(x)\leq C$. All
functionals $\psi^r_i$ are positive. Hence

$$
 (1-\varepsilon-\kappa(s))\rho^*(z)\leq\sum_{i\in H}z_it_i\psi^r_i(\iota_iy_i)\leq\Phi_r(x)\leq N^*(\Phi_r)N(x)\leq(1+\varepsilon+\kappa(s))C .
$$

For $s\to\infty$ we get $(1-\varepsilon)\rho^*(z)\leq(1+\varepsilon)C$. Since $z$ was arbitrary and the cover $\mathcal{G}$ does not depend
on $z$, this proves {eq}`eq-cover-distortion-lower`.

(3) Let $K$ be finite. The set $\{K\}$ is a locally finite cover of $K$, and $R(\{K\})=D_{\mathrm{sim}}(\rho,(\gamma_i)_{i\in K})$ by
{prf:ref}`def-ordered-constant`. If $\mathcal{G}$ is any locally finite cover and $\rho^*((\gamma_iz_i)_{i\in K})\leq1$, then
$\rho^*((\gamma_iz_i)_{i\in B})\leq1$ for all $B\in\mathcal{G}$. So $R(\{K\})\leq R(\mathcal{G})$. This proves the first assertion. Now let
$X_i=B_{C_i}$ for all $i\in K$, where $C_i\geq1$. Then $\gamma_i=1/C_i$ by {prf:ref}`ex-clipped-free-lattice`(3). Let $b_i=|w_1|\in X_i$. By
part (2) of the same example $\|b_i\|=1$ and $|u|\leq C_i\|u\|b_i$ for $u\in X_i$. So $f(b_i)\geq\gamma_i\|f\|$ for all $f\geq0$ in $X_i^*$.
We apply {prf:ref}`lem-test-set-norms` to the single set $B_a=K$, to the sets $E_{a,i}=\{b_i\}$, and to $N_i=\|\cdot\|$ and $c=1$. If
$g\in\mathcal{Q}$ and $z_i=\|g_i\|$, then $0\leq z_i\leq1$ and $\rho^*((\gamma_iz_i)_{i\in K})\leq\rho^*((g_i(b_i))_{i\in K})\leq1$. So
$W\leq D_{\mathrm{sim}}(\rho,(\gamma_i)_{i\in K})$, and the norm $N$ of the lemma has at most this distortion. It has exactly this
distortion, because $d(X)=D_{\mathrm{sim}}(\rho,(\gamma_i)_{i\in K})$ by (2). Moreover $\|u\|=\|\iota_iu\|\leq N(\iota_iu)\leq\|u\|$ for
$u\in X_i$.
:::

For a finite absolute sum of separable $1^+$-projective Banach lattices the infimum of the admissible factors is the number
$D_{\mathrm{ord}}(\rho,\gamma)$ ({prf:ref}`thm-finite-sums-constant`), in which the summands are compared one after the other, while in
$D_{\mathrm{sim}}(\rho,\gamma)$ they are all compared at the same time. The two numbers are different already for two equal summands.

:::{prf:example} Two summands with clipped generators
:label: ex-two-clipped-summands

Let $B_2$ be the Banach lattice of {prf:ref}`ex-clipped-free-lattice` for $C=2$, and let $X=B_2\oplus_\infty B_2$. The admissible factors of
$X$ are the numbers $\lambda>\frac32$, and $d(X)=2$.
:::

:::{prf:proof}
Here $\rho$ is the maximum norm on $\mathbb{R}^2$, $\rho^*(z)=|z_1|+|z_2|$, and both positive dual constants are $\frac12$. By
{prf:ref}`thm-finite-sums-constant`(2) the admissible factors are the numbers $\lambda>D_{\mathrm{ord}}(\rho,(\frac12,\frac12))$. By
symmetry this constant is the maximum of $z_1+z_2$ for $z\geq0$ with $z_1+\frac12z_2\leq1$ and $z_2\leq1$. Since $z_1+z_2\leq1+\frac12z_2$,
it is $\frac32$, which is attained at $z=(\frac12,1)$. By {prf:ref}`thm-distortion-clipped-sums`(3) $d(X)$ is the maximum of $z_1+z_2$ for
$z\in[0,1]^2$ with $\frac12z_1+\frac12z_2\leq1$, which is $2$.
:::

:::{prf:corollary} The factor two
:label: cor-multiplier-two

For every real number $\kappa<2$ there are $C\geq1$, $m\in\mathbb{N}$, and a normalised absolute norm $\rho$ on $\mathbb{R}^m$ such that the
absolute sum $X$ for $\rho$ of $m$ copies of the $1^+$-projective Banach lattice $B_C$ of {prf:ref}`ex-clipped-free-lattice` has an
admissible factor $\lambda$ with $d(X)>\kappa\lambda$. So the factor $2$ in {prf:ref}`thm-renorming-sums`(3) cannot be replaced by a smaller
number.
:::

:::{prf:proof}
We may suppose that $\kappa>0$. Let $m\geq3$, and let $R=1+\log(m-1)$ with the natural logarithm, so $R>1$. For $z\in\mathbb{R}^m$ let

$$
 \sigma(z)=\max_{i,S}\Bigl(|z_i|+\frac{\log|S|}{|S|}\sum_{j\in S}|z_j|\Bigr),
$$

where the maximum is taken over all $i\in\{1,\dots,m\}$ and all nonempty sets $S\subseteq\{1,\dots,m\}\setminus\{i\}$. This is an absolute
norm, and it is normalised, because $\log k\leq k$ for $k\in\mathbb{N}$. Let $\rho=\sigma^*$. Then $\rho^*=\sigma$ by
{prf:ref}`prop-absolute-norm-rules`(5). Let $X$ be the absolute sum of $m$ copies of $B_R$ for $\rho$, and let
$\gamma=(\frac1R,\dots,\frac1R)$, the family of the positive dual constants ({prf:ref}`ex-clipped-free-lattice`(3)).

*The distortion.* We have $\sigma(1,\dots,1)=1+\log(m-1)=R$ and $\sigma(\gamma)=1$. So $z=(1,\dots,1)$ is admitted in the definition of
$D_{\mathrm{sim}}(\rho,\gamma)$, and $D_{\mathrm{sim}}(\rho,\gamma)=\rho^*(1,\dots,1)=R$ by {prf:ref}`prop-ordered-constant-bounds`(1).
Hence $d(X)=R$ by {prf:ref}`thm-distortion-clipped-sums`(3).

*The ordered constant.* We show that

$$
 D_{\mathrm{ord}}(\rho,\gamma)\leq3+\frac{R(R-1)}{2R-1} .
$$ (eq-multiplier-two)

Since $\sigma$ is invariant under permutations, it is enough to consider the identity permutation in {prf:ref}`def-ordered-constant`. Let
$z\geq0$ satisfy

$$
 \sigma\Bigl(z_ke_k+\frac1R\sum_{l=k+1}^mz_le_l\Bigr)\leq1\qquad(1\leq k\leq m).
$$ (eq-multiplier-two-rows)

In particular $z_k\leq1$ for all $k$. Let $S\subseteq\{1,\dots,m\}$ have $k$ elements $s_1>s_2>\dots>s_k$, where $1\leq k\leq m-1$. For
$1\leq n\leq k$ let

$$
 A_n=\frac1n\sum_{i=1}^nz_{s_i}\qquad\text{and}\qquad\alpha_n=\frac{\log n}R .
$$

For $2\leq n\leq k$ we use {eq}`eq-multiplier-two-rows` for the index $s_n$ and the set $\{s_1,\dots,s_{n-1}\}$ in the definition of
$\sigma$. This gives $z_{s_n}+\alpha_{n-1}A_{n-1}\leq1$. So $nA_n\leq(n-1)A_{n-1}+1-\alpha_{n-1}A_{n-1}$, that is,

$$
 A_n\leq\frac1n+\Bigl(1-\frac{1+\alpha_{n-1}}n\Bigr)A_{n-1}\qquad(2\leq n\leq k).
$$

We show by induction that

$$
 A_n\leq\frac1{1+\alpha_n}+\frac2R\qquad(1\leq n\leq k).
$$

For $n=1$ this is true, since $A_1\leq1$ and $\alpha_1=0$. Let $n\geq2$. The affine function $x\mapsto\frac1n+(1-\frac{1+\alpha_{n-1}}n)x$
has the fixed point $1/(1+\alpha_{n-1})$. Its slope is at most $1-\frac1n$, and it is not negative, because
$1+\alpha_{n-1}\leq1+\log(n-1)\leq n$. So the assumption for $n-1$ gives

$$
 A_n\leq\frac1{1+\alpha_{n-1}}+\Bigl(1-\frac1n\Bigr)\frac2R .
$$

Moreover

$$
 \frac1{1+\alpha_{n-1}}-\frac1{1+\alpha_n}\leq\alpha_n-\alpha_{n-1}=\frac1R\log\frac n{n-1}\leq\frac1{R(n-1)}\leq\frac2{nR} .
$$

The two estimates together give the assertion for $n$.

For $i\notin S$ we have $z_i\leq1$. Since $\log k\leq\log(m-1)=R-1$ and since $x/(1+x/R)$ increases for $x\geq0$, it follows that

$$
 z_i+\frac{\log k}k\sum_{j\in S}z_j=z_i+(\log k)A_k\leq1+\frac{\log k}{1+(\log k)/R}+\frac{2\log k}R\leq1+\frac{R(R-1)}{2R-1}+2 .
$$

The maximum of the left-hand sides over all $i$ and $S$ is $\sigma(z)=\rho^*(z)$. This proves {eq}`eq-multiplier-two`.

*The conclusion.* If $m\to\infty$, then $R\to\infty$, and the right-hand side of {eq}`eq-multiplier-two` divided by $R$ converges to
$\frac12<\frac1\kappa$. So for a sufficiently large $m$ we have $d(X)=R>\kappa D_{\mathrm{ord}}(\rho,\gamma)$, and there is a number
$\lambda>D_{\mathrm{ord}}(\rho,\gamma)$ with $R>\kappa\lambda$. By {prf:ref}`thm-finite-sums-constant`(2) $\lambda$ is an admissible factor
of $X$.
:::

By {prf:ref}`thm-renorming-sums`(3) and {prf:ref}`prop-projective-distortion`(2) a countable absolute sum of $1^+$-projective separable
Banach lattices is $\infty$-projective if and only if it has an equivalent $1^+$-projective lattice norm. So no sum of this kind is
$\infty$-projective and has infinite projective distortion.

% history

Question 12.21 in the paper of 2015 in which de Pagter and Wickstead introduced projective Banach lattices is, in the terms of this page,
whether every $\infty$-projective Banach lattice is lattice isomorphic to a $1^+$-projective one (Question 12.21 of
{cite}`DePagterWickstead2015`). The same paper describes the $1^+$-projective Banach lattices by projections of free Banach lattices that
are lattice homomorphisms of norm at most $1+\varepsilon$, for every $\varepsilon>0$ (Theorem 10.3 of {cite}`DePagterWickstead2015`).
{prf:ref}`thm-renorming-projections` is a similar description of the separable Banach lattices that have an equivalent $1^+$-projective
lattice norm.

The results of this page come from a preprint of Lupini of 2026 on absolute sums, which is on Zenodo {cite:p}`LupiniAbsoluteSums2026`. It
contains the theorem on renormings of countable sums, with the estimate for summands with an order unit and the description by projections
(Section 8.2 and Theorem 8.4 of {cite}`LupiniAbsoluteSums2026`); the formula for the distortion with weights on the generators of a fixed
free quotient, the iteration, the criterion with power bounded matrices, and the example on the choice of the section (Theorem 8.5,
Proposition 8.6, Corollary 8.7, and Example 8.8 of {cite}`LupiniAbsoluteSums2026`); and the exact distortion of sums with clipped
generators, with the proof that the factor $2$ is the best possible one (Theorem 8.9 and Corollary 8.10 of {cite}`LupiniAbsoluteSums2026`).
It also shows that the distortion and the infimum of the admissible factors agree for the sums in {prf:ref}`cor-distortion-cover-constant`
(Section 8.6 of {cite}`LupiniAbsoluteSums2026`). For sums of copies of $\mathbb{R}$ this is also proved in a second preprint, on the
structure of projective Banach lattices (Corollary 3.2 of {cite}`LupiniProjectiveStructure2026`).

The first preprint remarks that a sequence of separable Banach lattices with a common admissible factor and with unbounded distortions would
give a negative answer to the question of de Pagter and Wickstead in the separable case. A third preprint of Lupini of the same year gives
the negative answer (Theorem 1.1 of {cite}`LupiniRenormings2026`); see [](#sec-renormings-projectivity). None of the three preprints has
been refereed.

The arguments on this page differ from those of the first preprint in some places. The two constructions of equivalent norms in it are
combined in {prf:ref}`lem-test-set-norms`, and the argument with cut-off maps that it uses for projections and for a fixed free quotient is
stated once as {prf:ref}`lem-asymptotic-section`. In {prf:ref}`cor-renorming-order-units` the estimate of the distortion by $1/\gamma(Y)$ is
derived here from the construction in the preprint, which states the estimate $2/\tau$ for $\gamma(Y)\geq\tau$. The equality in
{prf:ref}`prop-distortion-ell-one-sums` and {prf:ref}`ex-two-clipped-summands` are not in the preprint.
