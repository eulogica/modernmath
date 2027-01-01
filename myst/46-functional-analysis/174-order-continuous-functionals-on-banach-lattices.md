(sec-order-continuous-functionals)=
# Order continuous functionals on Banach lattices

A linear functional on a vector lattice is order continuous if it tends to zero along every net that decreases to zero in the order. On the
space of continuous functions on a compact Hausdorff space these functionals are the integrals with respect to normal measures, which vanish
on all closed sets with empty interior.

Every sequence $s\in\ell^1$ defines the order continuous functional $x\mapsto\sum_nx_ns_n$ on $\ell^\infty$, and there are no others. So an
order continuous functional on $\ell^\infty$ is known if its values at the unit vectors are known, and the unit vectors are atoms of
$\ell^\infty$. The space $C([0,1])$ has no atoms, and its only order continuous functional is $0$.

This page contains, as its main results, the identification of the order continuous functionals on $C(K)$ with the normal measures on $K$
({prf:ref}`prop-normal-measures`); the theorem that the order continuous functionals on certain lattices of continuous functions are
determined by their values at the atoms, and that they form the dual of the closed span of the atoms
({prf:ref}`thm-order-continuous-dual-atoms`); and its consequences for projective Banach lattices and for the sublattices of free Banach
lattices over sets ({prf:ref}`cor-free-order-continuous-dual`) and over Banach spaces ({prf:ref}`cor-free-space-order-continuous-dual`).

It also contains the definition of order continuous functionals ({prf:ref}`def-order-continuous-functional`) and their basic properties
({prf:ref}`prop-order-continuous-dual`); the order continuous functionals that are given by their values at the atoms
({prf:ref}`prop-order-continuous-extension`); the reduction of nets to sequences if order bounded disjoint sets are countable
({prf:ref}`lem-countable-disjoint-sets`); the definition of normal measures ({prf:ref}`def-normal-measure`); the countable chain condition
relative to a subset ({prf:ref}`def-relative-chain-condition`), which forces normal measures to be sums of point masses
({prf:ref}`lem-normal-measures-chain-condition`); the representation of principal ideals on compact spaces
({prf:ref}`lem-principal-ideal-chain-condition`); the chain condition for the unit ball of a dual space
({prf:ref}`lem-dual-ball-chain-condition` and {prf:ref}`ex-dual-ball-chain-condition`); and examples, which show in particular that the
topological hypotheses of the theorem cannot be omitted ({prf:ref}`ex-order-continuous-duals`).

**Conventions.** Vector spaces and scalars are real, and $\mathbb{N}=\{1,2,\dots\}$. The notions of [](#sec-banach-lattices) are used, and
for elements of a vector lattice $x>0$ means that $x\geq0$ and $x\neq0$. For a net, $x_i\downarrow0$ means that it is decreasing and that
its infimum is $0$ ({prf:ref}`def-vector-lattice`). If $i_0$ is an index of such a net, then the elements $x_i$ with $i\geq i_0$ also form a
net with $x_i\downarrow0$, because for every index $j$ there is an index $i\geq i_0$ with $i\geq j$, and then $x_i\leq x_j$. The dual $X^*$
of a Banach lattice $X$ is a Dedekind complete Banach lattice ({prf:ref}`thm-dual-banach-lattice`). The set $\mathrm{At}(X)$ of the atoms of
norm $1$, their closed linear span $X_{\mathrm{at}}$, and the coefficient functionals $c_a$ of atoms $a$ are those of
{prf:ref}`def-atomic-banach-lattice` and {prf:ref}`prop-atom-coefficients`. The zero space is a Banach lattice, and it is atomless. For a
topological space $T$ the space $C(T)$ of all continuous functions $T\to\mathbb{R}$ is a vector lattice with the pointwise order; the
functions in $C(T)$ need not be bounded.

(sec-order-continuous-dual)=
## Order continuous functionals

:::{prf:definition} Order continuous functionals
:label: def-order-continuous-functional

Let $X$ be a vector lattice and $\varphi\colon X\to\mathbb{R}$ a linear functional. It is *order continuous* if $\varphi(x_i)\to0$ for every
net $(x_i)$ in $X$ with $x_i\downarrow0$, and *$\sigma$-order continuous* if $\varphi(x_n)\to0$ for every sequence $(x_n)$ in $X$ with
$x_n\downarrow0$.

Let $X$ be a Banach lattice. The *order continuous dual* $X^*_{\mathrm{oc}}$ is the set of the order continuous functionals in $X^*$, and
the *$\sigma$-order continuous dual* $X^*_{\sigma\mathrm{oc}}$ is the set of the $\sigma$-order continuous functionals in $X^*$.
:::

For a positive functional $\varphi$ and $x_i\downarrow0$ the net $(\varphi(x_i))$ is decreasing and nonnegative, and it converges to its
infimum. So a positive functional is order continuous in this sense if and only if it is order continuous as a positive map
({prf:ref}`def-regular-operator`). Other notations for the two duals are $X^\sim_n$ and $X^\sim_c$. A sequence is a net, so
$X^*_{\mathrm{oc}}\subseteq X^*_{\sigma\mathrm{oc}}$.

:::{prf:proposition} The order continuous dual
:label: prop-order-continuous-dual

Let $X$ be a Banach lattice.

1. Every $\sigma$-order continuous linear functional on $X$ is bounded. So $X^*_{\mathrm{oc}}$ is the set of all order continuous linear
   functionals on $X$, and $X^*_{\sigma\mathrm{oc}}$ is the set of all $\sigma$-order continuous ones.
1. For $\varphi\in X^*$ the following are equivalent: $\varphi$ is order continuous; $|\varphi|$ is order continuous; $\varphi^+$ and
   $\varphi^-$ are order continuous. The same holds for $\sigma$-order continuity.
1. $X^*_{\mathrm{oc}}$ and $X^*_{\sigma\mathrm{oc}}$ are bands of $X^*$. In particular they are closed ideals of $X^*$, and hence Banach
   lattices.
1. $X^*_{\mathrm{oc}}=X^*$ if and only if the norm of $X$ is order continuous.
1. Let $I$ be an ideal of $X$ that is a Banach lattice with the order of $X$ and some norm, for instance a closed ideal with the norm of
   $X$. Then $\varphi\mapsto\varphi|_I$ is a lattice homomorphism $X^*\to I^*$, which maps $X^*_{\mathrm{oc}}$ into $I^*_{\mathrm{oc}}$ and
   $X^*_{\sigma\mathrm{oc}}$ into $I^*_{\sigma\mathrm{oc}}$.
:::

:::{prf:proof}
(1) Let $\varphi$ be a linear functional on $X$ that is not bounded. For every $n\in\mathbb{N}$ there is $x_n\in X$ with $\|x_n\|\leq2^{-n}$
and $|\varphi(x_n)|\geq2$. Since $x_n=x_n^+-x_n^-$, one of the two elements $x_n^+$ and $x_n^-$, which we call $u_n$, satisfies
$|\varphi(u_n)|\geq1$, and $\|u_n\|\leq\|x_n\|\leq2^{-n}$. The series $v_n=\sum_{k\geq n}u_k$ converges in norm. We have $v_n\geq0$, because
$X_+$ is closed ({prf:ref}`prop-lattice-norm`(2)), and $v_n-v_{n+1}=u_n\geq0$. If $z\leq v_n$ for all $n$, then $0\leq z^+\leq v_n$, so
$\|z^+\|\leq\|v_n\|\to0$ and $z\leq0$. Hence $v_n\downarrow0$. If $\varphi$ were $\sigma$-order continuous, then
$\varphi(u_n)=\varphi(v_n)-\varphi(v_{n+1})\to0$, a contradiction.

(2) We give the proof for order continuity; for $\sigma$-order continuity it is the same with sequences. Let $\varphi$ be order continuous,
$x_i\downarrow0$, let $i_0$ be an index, and $x=x_{i_0}$. The numbers $\varphi^+(x_i)$ decrease to a limit $\alpha\geq0$. Let $y\in[0,x]$
and $i\geq i_0$. Then $0\leq y-y\wedge x_i=(y-x_i)^+\leq(x-x_i)^+=x-x_i$, so

$$
 \varphi(y)-\varphi(y\wedge x_i)\leq\varphi^+(y-y\wedge x_i)\leq\varphi^+(x-x_i),
$$

and therefore

$$
 \alpha\leq\varphi^+(x_i)\leq\varphi^+(x)-\varphi(y)+\varphi(y\wedge x_i).
$$

The net $(y\wedge x_i)_{i\geq i_0}$ is decreasing, its members are nonnegative, and every lower bound of it is a lower bound of
$(x_i)_{i\geq i_0}$. So $y\wedge x_i\downarrow0$, and $\varphi(y\wedge x_i)\to0$. We obtain $\alpha\leq\varphi^+(x)-\varphi(y)$ for every
$y\in[0,x]$. Since $\varphi^+(x)$ is the supremum of the numbers $\varphi(y)$ ({prf:ref}`thm-dual-banach-lattice`), it follows that
$\alpha=0$. So $\varphi^+$ is order continuous, and so is $\varphi^-=(-\varphi)^+$. If $\varphi^+$ and $\varphi^-$ are order continuous, so
is their sum $|\varphi|$. If $|\varphi|$ is order continuous, so is $\varphi$, because $|\varphi(x_i)|\leq|\varphi|(x_i)$ for $x_i\geq0$.

(3) Again we consider $X^*_{\mathrm{oc}}$; the argument for $X^*_{\sigma\mathrm{oc}}$ is the same. It is a linear subspace. If
$|\psi|\leq|\varphi|$ and $\varphi$ is order continuous, then $|\varphi|$ is order continuous by (2), so $|\psi|$ is order continuous, and
so is $\psi$ by (2). Hence $X^*_{\mathrm{oc}}$ is an ideal. Let $A\subseteq X^*_{\mathrm{oc}}$ be a nonempty set with supremum $\varphi$ in
$X^*$. The suprema of the nonempty finite subsets of $A$ belong to $X^*_{\mathrm{oc}}$, and they form an increasing net $(\varphi_\alpha)$
with supremum $\varphi$. By {prf:ref}`thm-dual-banach-lattice`(1), and because order intervals of $X$ are bounded in norm, $X^*$ is the
space of the order bounded linear functionals on $X$. So {prf:ref}`thm-riesz-kantorovich` shows that
$\varphi(x)=\sup_\alpha\varphi_\alpha(x)$ for $x\in X_+$. Let $x_i\downarrow0$ and let $i_0$ be an index. For $i\geq i_0$ and every $\alpha$

$$
 |\varphi(x_i)|\leq(\varphi-\varphi_\alpha)(x_i)+|\varphi_\alpha(x_i)|
 \leq(\varphi-\varphi_\alpha)(x_{i_0})+|\varphi_\alpha(x_i)| ,
$$

so $\limsup_i|\varphi(x_i)|\leq(\varphi-\varphi_\alpha)(x_{i_0})$. The infimum of the right side over $\alpha$ is $0$. So $\varphi\in
X^*_{\mathrm{oc}}$, and $X^*_{\mathrm{oc}}$ is a band. Bands are closed by {prf:ref}`prop-lattice-norm`(4).

(4) By {prf:ref}`thm-order-continuous-norm` the norm of $X$ is order continuous if and only if every positive functional on $X$ is order
continuous. Positive functionals are bounded ({prf:ref}`prop-positive-operators`), and every $\varphi\in X^*$ is the difference of the
positive functionals $\varphi^+$ and $\varphi^-$. So this is the case if and only if $X^*_{\mathrm{oc}}=X^*$.

(5) The inclusion $I\to X$ is a positive map from a Banach lattice to a Banach lattice, so it is bounded
({prf:ref}`prop-positive-operators`). Let $\varphi\in X^*$, and let $\psi\in I^*$ be its restriction to $I$. Let $x\in I$ with $x\geq0$.
Every $y\in X$ with $|y|\leq x$ belongs to $I$. So the formula for the modulus in {prf:ref}`thm-dual-banach-lattice` gives the same value
for $|\varphi|(x)$ and for $|\psi|(x)$. Hence $|\psi|$ is the restriction of $|\varphi|$, and the restriction map is a lattice homomorphism
by {prf:ref}`prop-lattice-homomorphisms`(2). Let $(x_i)$ be a net in $I$ that decreases to $0$ in the vector lattice $I$, and let $z\in X$
be a lower bound of it. Then $0\leq z^+\leq x_i$ for all $i$, so $z^+\in I$, and $z^+\leq0$. Thus $x_i\downarrow0$ in $X$. So the
restriction of an order continuous functional is order continuous, and the same holds for sequences.
:::

By (2) an order continuous functional $\varphi\in X^*$ has the following stronger property. If $(x_i)$ and $(y_i)$ are nets in $X$ with the
same index set, $|x_i|\leq y_i$ for all $i$, and $y_i\downarrow0$, then $\varphi(x_i)\to0$, because
$|\varphi(x_i)|\leq|\varphi|(|x_i|)\leq|\varphi|(y_i)\to0$. So this property characterises the order continuous functionals in $X^*$.

:::{prf:proposition} Functionals given by their values at the atoms
:label: prop-order-continuous-extension

Let $X$ be a Banach lattice and $A=\mathrm{At}(X)$. For $f\in(X_{\mathrm{at}})^*$ let $\widetilde{f}\in X^*$ be the extension
$\widetilde{f}(x)=\sum_{a\in A}c_a(x)f(a)$ of $f$ with $\|\widetilde{f}\|=\|f\|$ from {prf:ref}`prop-closed-span-atoms`(5).

1. For every $f\in(X_{\mathrm{at}})^*$ the functional $\widetilde{f}$ is order continuous and vanishes on the band
   $(X_{\mathrm{at}})^\perp$. It is the only order continuous linear functional on $X$ that extends $f$ and vanishes on this band.
1. The restriction $\rho\colon X^*_{\mathrm{oc}}\to(X_{\mathrm{at}})^*$, $\rho(\varphi)=\varphi|_{X_{\mathrm{at}}}$, is a surjective lattice
   homomorphism. The map $f\mapsto\widetilde{f}$ is an isometric lattice homomorphism of $(X_{\mathrm{at}})^*$ into $X^*_{\mathrm{oc}}$ with
   $\rho(\widetilde{f})=f$.
1. The following are equivalent.

   - (a) Every $\varphi\in X^*_{\mathrm{oc}}$ vanishes on $(X_{\mathrm{at}})^\perp$.
   - (b) The map $\rho$ is injective, that is, every $\varphi\in X^*_{\mathrm{oc}}$ with $\varphi(a)=0$ for all $a\in A$ is $0$.
   - (c) $\varphi(x)=\sum_{a\in A}c_a(x)\varphi(a)$ for all $\varphi\in X^*_{\mathrm{oc}}$ and $x\in X$.

   If they hold, then $\rho$ is an isometric lattice isomorphism of $X^*_{\mathrm{oc}}$ onto $(X_{\mathrm{at}})^*$ with the inverse
   $f\mapsto\widetilde{f}$. They hold if $X$ is atomic.
:::

:::{prf:proof}
(1) Let $x_i\downarrow0$ in $X$, let $i_0$ be an index, $y=x_{i_0}$, and $\varepsilon>0$. The sum $\sum_{a\in A}|c_a(y)f(a)|$ is finite, so
there is a finite set $F\subseteq A$ with $\sum_{a\in A\setminus F}|c_a(y)f(a)|<\varepsilon$. The functionals $c_a$ are positive, so $0\leq
c_a(x_i)\leq c_a(y)$ for $i\geq i_0$, and

$$
 |\widetilde{f}(x_i)|\leq\sum_{a\in F}c_a(x_i)|f(a)|+\varepsilon\qquad(i\geq i_0).
$$

Each $c_a$ is order continuous ({prf:ref}`prop-atom-coefficients`(2)), so the finite sum tends to $0$. Hence
$|\widetilde{f}(x_i)|\leq2\varepsilon$ for all sufficiently large $i$, and $\widetilde{f}$ is order continuous. By
{prf:ref}`prop-closed-span-atoms`(4) all $c_a$ with $a\in A$ vanish on $(X_{\mathrm{at}})^\perp$, and so does $\widetilde{f}$.

Let $\varphi$ be an order continuous linear functional on $X$ that extends $f$ and vanishes on $(X_{\mathrm{at}})^\perp$. Then
$\psi=\varphi-\widetilde{f}$ is order continuous and vanishes on $J=X_{\mathrm{at}}+(X_{\mathrm{at}})^\perp$. By
{prf:ref}`prop-closed-span-atoms`(2) the space $X_{\mathrm{at}}$ is an ideal, so $J$ is an order dense ideal by
{prf:ref}`prop-order-dense-ideals`(3). Let $x\in X_+$. The set $\{y\in J:0\leq y\leq x\}$ is directed upwards, because $J$ is a vector
sublattice, and its supremum is $x$ by {prf:ref}`prop-order-dense-ideals`(4), since $X$ is Archimedean ({prf:ref}`prop-lattice-norm`(2)). So
the net $(x-y)_y$, indexed by this set, decreases to $0$, and $\psi(x)=\psi(x-y)\to0$. Hence $\psi(x)=0$ for all $x\in X_+$, and $\psi=0$.

(2) By {prf:ref}`prop-order-continuous-dual`, (3) and (5), the lattice operations of the band $X^*_{\mathrm{oc}}$ are those of $X^*$, and
$\rho$ is a lattice homomorphism, whose values are bounded functionals. By (1), $\widetilde{f}\in X^*_{\mathrm{oc}}$ for
$f\in(X_{\mathrm{at}})^*$, and $\rho(\widetilde{f})=f$, so $\rho$ is surjective. The map $f\mapsto\widetilde{f}$ is linear and isometric,
and it is positive because $c_a(x)\geq0$ for $x\in X_+$. Let $f,g\in(X_{\mathrm{at}})^*$ with $f\wedge g=0$. The functional
$\psi=\widetilde{f}\wedge\widetilde{g}$ belongs to $X^*_{\mathrm{oc}}$. Since $0\leq\psi\leq\widetilde{f}$, it vanishes on the positive
elements of $(X_{\mathrm{at}})^\perp$ and hence on this band, and $\rho(\psi)=f\wedge g=0$. By the uniqueness in (1), applied to the
functional $0$ on $X_{\mathrm{at}}$, we get $\psi=0$. So $f\mapsto\widetilde{f}$ is a lattice homomorphism by
{prf:ref}`prop-lattice-homomorphisms`(3).

(3) A bounded functional that vanishes on $A$ vanishes on $X_{\mathrm{at}}$, so the two formulations of (b) agree. Assume (a), and let
$\varphi\in X^*_{\mathrm{oc}}$. By the uniqueness in (1), $\varphi=\widetilde{f}$ for $f=\rho(\varphi)$, and this is (c). If (c) holds,
$\varphi$ is determined by its values on $A$, and (b) follows. Assume (b), and let $\varphi\in X^*_{\mathrm{oc}}$. The functional
$\varphi-\widetilde{\rho(\varphi)}$ belongs to the kernel of $\rho$, so $\varphi=\widetilde{\rho(\varphi)}$, which vanishes on
$(X_{\mathrm{at}})^\perp$ by (1). This is (a).

If these conditions hold, then $\rho$ is a bijective lattice homomorphism, and $f\mapsto\widetilde{f}$ is its inverse, which is isometric by
(2). If $X$ is atomic, then $(X_{\mathrm{at}})^\perp=\{0\}$ by {prf:ref}`prop-closed-span-atoms`(4), so (a) holds.
:::

:::{prf:lemma} Countable disjoint sets and sequences
:label: lem-countable-disjoint-sets

Let $X$ be an Archimedean vector lattice in which every order bounded set of pairwise disjoint elements $x>0$ is countable. Let $(x_i)$ be a
net in $X$ with $x_i\downarrow0$.

1. There are indices $i_1\leq i_2\leq\cdots$ with $x_{i_n}\downarrow0$.
1. If $(j_n)$ is a sequence of indices with $j_1\leq j_2\leq\cdots$ and $j_n\geq i_n$ for all $n$, where $(i_n)$ is as in (1), then
   $x_{j_n}\downarrow0$.

Hence every $\sigma$-order continuous linear functional on $X$ is order continuous.
:::

:::{prf:proof}
(1) Let $i_0$ be an index and $e=x_{i_0}\geq0$. In this proof $i$ denotes indices with $i\geq i_0$, so that $0\leq x_i\leq e$. For
$m\in\mathbb{N}$ let $e_m=\frac1me$, and note that $0\leq(e_m-x_i)^+\leq e_m\leq e$. Let $\mathcal{D}_m$ be a maximal set of pairwise
disjoint elements $d>0$ of $X$ such that $d\leq(e_m-x_i)^+$ for some $i$. It exists by Zorn's lemma ({prf:ref}`thm-zorn-lemma`). The element
$e$ is an upper bound of $\mathcal{D}_m$, so $\mathcal{D}_m$ is countable by assumption. For each $m$ and each $d\in\mathcal{D}_m$ we choose
an index $i(m,d)\geq i_0$ with $d\leq(e_m-x_{i(m,d)})^+$. These are countably many indices, so there is a sequence $i_0\leq i_1\leq
i_2\leq\cdots$ of indices such that for each $m$ and each $d\in\mathcal{D}_m$ there is $n$ with $i_n\geq i(m,d)$.

We show that $x_{i_n}\downarrow0$. Let $z\in X$ with $z\leq x_{i_n}$ for all $n$. We have to show that $z\leq0$, and since $0\leq z^+\leq
x_{i_n}$ for all $n$, we may assume that $z\geq0$. Let $m\in\mathbb{N}$ and $w=(z-e_m)^+$. Let $d\in\mathcal{D}_m$, and choose $n$ with
$i_n\geq i(m,d)$. Then

$$
 0\leq w\wedge d\leq(x_{i_n}-e_m)^+\wedge(e_m-x_{i_n})^+=0 ,
$$

since $z\leq x_{i_n}\leq x_{i(m,d)}$. So $w$ is disjoint from all elements of $\mathcal{D}_m$. For every $i$ the element
$v=w\wedge(e_m-x_i)^+$ is then also disjoint from all elements of $\mathcal{D}_m$, and $0\leq v\leq(e_m-x_i)^+$. If $v\neq0$, then
$v\notin\mathcal{D}_m$, because $v$ is not disjoint from itself, and $\mathcal{D}_m\cup\{v\}$ contradicts the maximality of $\mathcal{D}_m$.
So $w\wedge(e_m-x_i)^+=0$ for every $i$. Now $e_m=(e_m-x_i)^++e_m\wedge x_i$, so by {prf:ref}`prop-vector-lattice-rules`(4)

$$
 w\wedge e_m\leq w\wedge(e_m-x_i)^++w\wedge(e_m\wedge x_i)\leq x_i
$$

for every $i\geq i_0$. Since $x_i\downarrow0$, we get $w\wedge e_m=0$. But $0\leq w\leq z\leq e$, so $\frac1mw\leq w\wedge e_m=0$ and $w=0$.
This means that $z\leq\frac1me$. It holds for every $m\in\mathbb{N}$, so $z\leq0$, because $X$ is Archimedean.

(2) The sequence $(x_{j_n})$ is decreasing, and $0\leq x_{j_n}\leq x_{i_n}$. So $0$ is a lower bound of it, and each of its lower bounds is
a lower bound of $(x_{i_n})$ and therefore at most $0$.

Let $\varphi$ be a $\sigma$-order continuous linear functional on $X$, and suppose that $\varphi(x_i)$ does not tend to $0$ for some net
$x_i\downarrow0$. Then there is $\varepsilon>0$ such that for every index $j$ there is an index $i\geq j$ with
$|\varphi(x_i)|\geq\varepsilon$. With $(i_n)$ as in (1) we choose inductively indices $j_1\leq j_2\leq\cdots$ with $j_n\geq i_n$ and
$|\varphi(x_{j_n})|\geq\varepsilon$. By (2) we have $x_{j_n}\downarrow0$, so $\varphi(x_{j_n})\to0$, a contradiction.
:::

(sec-normal-measures)=
## Normal measures

A signed Borel measure on a compact Hausdorff space $K$ is regular if its variation is regular. Let $M(K)$ be the space of the regular
signed Borel measures on $K$ with the norm $\|\mu\|=|\mu|(K)$. By {prf:ref}`thm-riesz-representation` the map that sends $\mu\in M(K)$ to
the functional

$$
 \Phi_\mu(f)=\int_Kf\,d\mu\qquad(f\in C(K))
$$

is a linear isometry of $M(K)$ onto $C(K)^*$. Here $|\mu|$ is the variation of $\mu$, a finite regular Borel measure.

:::{prf:definition} Normal measures
:label: def-normal-measure

Let $K$ be a compact Hausdorff space. A signed Borel measure $\mu$ on $K$ whose variation $|\mu|$ is regular is *normal* if $|\mu|(H)=0$ for
every closed set $H\subseteq K$ with empty interior.
:::

:::{prf:proposition} Normal measures and order continuous functionals
:label: prop-normal-measures

Let $K$ be a compact Hausdorff space, $\mu$ a regular signed Borel measure on $K$, and $\Phi_\mu(f)=\int_Kf\,d\mu$ for $f\in C(K)$.

1. $|\Phi_\mu|=\Phi_{|\mu|}$.
1. The functional $\Phi_\mu$ on the Banach lattice $C(K)$ is order continuous if and only if $\mu$ is normal. So $\mu\mapsto\Phi_\mu$ maps
   the space of the normal measures on $K$, with the norm $\|\mu\|=|\mu|(K)$, isometrically onto $C(K)^*_{\mathrm{oc}}$.
1. Let $\mu$ be normal. Then $|\mu|(B)=0$ for every Borel set $B$ that is contained in a countable union of nowhere dense sets. Moreover
   $|\mu|(F)=|\mu|(\operatorname{int}F)$ for every closed set $F\subseteq K$, and $\mu(\{t\})=0$ for every point $t\in K$ that is not
   isolated.
:::

:::{prf:proof}
(1) Let $f\in C(K)$ with $f\geq0$. For $g\in C(K)$ with $|g|\leq f$ we have $|\Phi_\mu(g)|\leq\int|g|\,d|\mu|\leq\Phi_{|\mu|}(f)$. So
$|\Phi_\mu|\leq\Phi_{|\mu|}$ by {prf:ref}`thm-dual-banach-lattice`, and the functional $\psi=\Phi_{|\mu|}-|\Phi_\mu|$ is positive. A
positive functional $\chi$ on $C(K)$ satisfies $|\chi(g)|\leq\chi(|g|)\leq\|g\|\chi(1)$, so its norm is $\chi(1)$. Hence

$$
 |\Phi_\mu|(1)=\|\,|\Phi_\mu|\,\|=\|\Phi_\mu\|=\|\mu\|=|\mu|(K)=\Phi_{|\mu|}(1),
$$

so $\|\psi\|=\psi(1)=0$, and $\psi=0$.

(2) Let $\mu$ be normal, $f_i\downarrow0$ in $C(K)$, and $\varepsilon,\delta>0$. Fix an index $i_0$, and let $C=\|f_{i_0}\|$. The set

$$
 H=\{t\in K:f_i(t)\geq\varepsilon\text{ for all }i\geq i_0\}
$$

is closed. Suppose that $H$ has an interior point $t$. Since $K$ is normal ({prf:ref}`thm-compact-normal`), {prf:ref}`thm-urysohn-lemma`
gives $g\in C(K)$ with $0\leq g\leq1$, $g(t)=1$, and $g=0$ outside the interior of $H$. Then $\varepsilon g\leq f_i$ for all $i\geq i_0$, so
$\varepsilon g\leq0$, a contradiction. So $H$ has empty interior, and $|\mu|(H)=0$. As $|\mu|$ is regular, there is an open set $U\supseteq
H$ with $|\mu|(U)<\delta$. The sets $\{t\in K\setminus U:f_i(t)\geq\varepsilon\}$ with $i\geq i_0$ are compact, they decrease as $i$
increases, and their intersection is empty. So one of them, with the index $i_1$, is empty, and then this holds for all $i\geq i_1$. For
$i\geq i_1$ we have $f_i<\varepsilon$ on $K\setminus U$ and $0\leq f_i\leq C$ on $U$, so

$$
 |\Phi_\mu(f_i)|\leq\int f_i\,d|\mu|\leq\varepsilon|\mu|(K)+C\delta .
$$

Hence $\Phi_\mu(f_i)\to0$.

Conversely, let $\Phi_\mu$ be order continuous. By (1) and {prf:ref}`prop-order-continuous-dual`(2) the functional $\Phi_{|\mu|}=|\Phi_\mu|$
is order continuous. Let $H\subseteq K$ be closed with empty interior, and

$$
 D=\{h\in C(K):0\leq h\leq1,\ h=1\text{ on }H\}.
$$

If $h,h'\in D$, then $h\wedge h'\in D$. So $D$, ordered by $h\preceq h'$ if $h'\leq h$, is a directed set, and $(h)_{h\in D}$ is a
decreasing net. Let $g\in C(K)$ be a lower bound of $D$. For $t\in K\setminus H$ there is $h\in D$ with $h(t)=0$ by
{prf:ref}`thm-compact-normal` and {prf:ref}`thm-urysohn-lemma`, so $g(t)\leq0$. Since $K\setminus H$ is dense in $K$, we get $g\leq0$. So
the net decreases to $0$ in $C(K)$, and $|\mu|(H)\leq\Phi_{|\mu|}(h)\to0$. Thus $\mu$ is normal. The last assertion of (2) follows from
{prf:ref}`thm-riesz-representation`.

(3) The closure of a nowhere dense set is a closed set with empty interior, so it is a null set of $|\mu|$, and $|\mu|(B)=0$ follows. If $F$
is closed, then $F\setminus\operatorname{int}F$ is closed with empty interior, so $|\mu|(F)=|\mu|(\operatorname{int}F)$. If $t$ is not
isolated, then $\{t\}$ is a closed set with empty interior, and $|\mu(\{t\})|\leq|\mu|(\{t\})=0$.
:::

(sec-order-continuous-dual-atoms)=
## Lattices of continuous functions

:::{prf:definition} Chain condition relative to a subset
:label: def-relative-chain-condition

Let $T$ be a topological space and $S\subseteq T$. The space $T$ satisfies the *countable chain condition relative to* $S$ if every set of
pairwise disjoint open subsets of $T$ that all meet $S$ is countable.
:::

For $S=T$ this is the countable chain condition ({prf:ref}`def-topological-chain-condition`). If the subspace $S$ satisfies the countable
chain condition, then $T$ satisfies it relative to $S$: for pairwise disjoint open sets $U$ that meet $S$, the sets $U\cap S$ are nonempty,
open in $S$, pairwise disjoint, and different for different sets $U$. The converse is false ({prf:ref}`ex-dual-ball-chain-condition`).

:::{prf:lemma} Normal measures and the chain condition
:label: lem-normal-measures-chain-condition

Let $T$ be a locally connected topological space that satisfies the countable chain condition relative to a set $S\subseteq T$. Let $K$ be a
compact Hausdorff space, $D$ an open subset of $T$, and $p\colon D\to K$ a continuous map such that $p(D\cap S)$ is dense in $K$. Then the
set $K_0$ of the isolated points of $K$ is countable, and $|\mu|(K\setminus K_0)=0$ for every normal measure $\mu$ on $K$. So

$$
 \int_Kf\,d\mu=\sum_{k\in K_0}f(k)\mu(\{k\})\qquad(f\in C(K)).
$$
:::

:::{prf:proof}
For $k\in K_0$ the set $\{k\}$ is open and not empty, so it contains a point of $p(D\cap S)$, and $p^{-1}(\{k\})$ is an open subset of $D$,
and hence of $T$, that meets $S$. These sets are pairwise disjoint. So $K_0$ is countable.

Let $\mu$ be a normal measure on $K$. The set $K_0$ is open. Let $\nu(B)=|\mu|(B\setminus K_0)$ for Borel sets $B\subseteq K$. This is a
finite Borel measure, and it is regular by {prf:ref}`prop-regular-measures`(4). Since $\nu\leq|\mu|$, it is normal. We have $\nu(\{k\})=0$
for every $k\in K$: for $k\in K_0$ this number is $|\mu|(\emptyset)$, and for the other points we use {prf:ref}`prop-normal-measures`(3).
Suppose that $\nu(K)>0$.

*Step 1. There is a closed set $F\subseteq K$ with $\nu(F)>0$ such that $\nu(\overline{C})=0$ for every connected set $C\subseteq F$.* Let
$n\in\mathbb{N}$. By outer regularity every point of $K$ has an open neighbourhood $U$ with $\nu(U)<\frac1n$. As $K$ is compact, it is the
union of finitely many such sets $U_1,\dots,U_q$. The Borel sets $B_j=U_j\setminus(U_1\cup\dots\cup U_{j-1})$ are pairwise disjoint with
union $K$, and $\nu(B_j)<\frac1n$. By {prf:ref}`prop-regular-measures`(2) there are compact sets $L_j\subseteq B_j$ with $\nu(B_j\setminus
L_j)<2^{-n-1}\nu(K)/q$. The set $F_n=L_1\cup\dots\cup L_q$ is closed, and $\nu(K\setminus F_n)<2^{-n-1}\nu(K)$. The sets $L_1,\dots,L_q$ are
closed and pairwise disjoint, so each of them is open and closed in the subspace $F_n$. A nonempty connected subset $C$ of $F_n$ is
therefore contained in one of them, and $\nu(\overline{C})\leq\nu(L_j)<\frac1n$. Let $F=\bigcap_{n\in\mathbb{N}}F_n$. Then $\nu(K\setminus
F)\leq\sum_n2^{-n-1}\nu(K)=\frac12\nu(K)$, so $\nu(F)\geq\frac12\nu(K)>0$, and $\nu(\overline{C})<\frac1n$ for every connected set
$C\subseteq F$ and every $n$.

*Step 2. Let $V$ be the interior of $F$. There is a Borel set $N$ with $\nu(N)=0$ and $V\cap p(D\cap S)\subseteq N$.* The set $W=p^{-1}(V)$
is open in $T$. Since $T$ is locally connected, the connected components of $W$ are open in $T$
({prf:ref}`prop-locally-connected-criteria`(b)), and they are pairwise disjoint. So the set $\mathcal{C}$ of those components of $W$ that
meet $S$ is countable. For $C\in\mathcal{C}$ the set $p(C)$ is connected ({prf:ref}`thm-connected-image`) and contained in $V\subseteq F$,
so $\nu(\overline{p(C)})=0$ by Step 1. Let $N$ be the union of the closed sets $\overline{p(C)}$ with $C\in\mathcal{C}$. Then $\nu(N)=0$. A
point of $V\cap p(D\cap S)$ is $p(t)$ for some $t\in W\cap S$, and the component of $W$ that contains $t$ belongs to $\mathcal{C}$. So
$p(t)\in N$.

*Step 3. Contradiction.* By {prf:ref}`prop-normal-measures`(3) we have $\nu(V\setminus N)=\nu(V)=\nu(F)>0$. By
{prf:ref}`prop-regular-measures`(2) there is a compact set $M\subseteq V\setminus N$ with $\nu(M)>0$. Since $\nu$ is normal, the interior of
$M$ is not empty, so it contains a point of the dense set $p(D\cap S)$. This point belongs to $V\cap p(D\cap S)\subseteq N$, but $M\cap
N=\emptyset$.

Hence $\nu(K)=0$, that is, $|\mu|(K\setminus K_0)=0$. So $\int_Kf\,d\mu=\int_{K_0}f\,d\mu$ for $f\in C(K)$, and this is the sum in the
lemma, because $K_0$ is countable. The sum converges absolutely, since $\sum_{k\in K_0}|\mu(\{k\})|\leq|\mu|(K)$.
:::

:::{prf:lemma} Principal ideals of lattices of continuous functions
:label: lem-principal-ideal-chain-condition

Let $X$ be a Banach lattice, $T$ a topological space, $S\subseteq T$, and $C(T)$ the vector lattice of all continuous functions
$T\to\mathbb{R}$ with the pointwise order. Let $J\colon X\to C(T)$ be a lattice homomorphism such that $x=0$ whenever $Jx$ vanishes on $S$.
Let $u\in X$ with $u>0$, and let $D=\{t\in T:(Ju)(t)>0\}$. Let $X_u$ be the principal ideal generated by $u$, with the norm
$\|x\|_u=\min\{s\geq0:|x|\leq su\}$. There are a compact Hausdorff space $K$, an isometric lattice isomorphism $R$ of $X_u$ onto $C(K)$ with
$Ru=1$, and a continuous map $p\colon D\to K$ such that $p(D\cap S)$ is dense in $K$ and

$$
 (Rx)(p(t))=\frac{(Jx)(t)}{(Ju)(t)}\qquad(x\in X_u,\ t\in D).
$$
:::

:::{prf:proof}
By {prf:ref}`prop-principal-ideals`(1) the space $X_u$ with the norm $\|\cdot\|_u$ is an AM-space with unit $u$, and $X_u\neq\{0\}$. So
{prf:ref}`thm-kakutani-am` gives $K$ and $R$. Let $t\in D$. The map

$$
 \chi_t\colon C(K)\to\mathbb{R},\qquad\chi_t(f)=\frac{(JR^{-1}f)(t)}{(Ju)(t)},
$$

is a lattice homomorphism, because $R^{-1}$ and $J$ are lattice homomorphisms and the lattice operations of $C(T)$ are pointwise, and
$\chi_t(1)=1$. By {prf:ref}`cor-real-homomorphisms-continuous-functions` there is a unique point $p(t)\in K$ with $\chi_t(f)=f(p(t))$ for
all $f\in C(K)$. With $f=Rx$ this is the formula of the lemma.

For $f\in C(K)$ the function $t\mapsto f(p(t))=\chi_t(f)$ is continuous on $D$. Let $t_0\in D$, and let $U$ be an open neighbourhood of
$p(t_0)$ in $K$. By {prf:ref}`thm-compact-normal` and {prf:ref}`thm-urysohn-lemma` there is $f\in C(K)$ with $f(p(t_0))=1$ and $f=0$ on
$K\setminus U$. The set $\{t\in D:f(p(t))>0\}$ is an open neighbourhood of $t_0$ that $p$ maps into $U$. So $p$ is continuous.

Suppose that $p(D\cap S)$ is not dense in $K$. By the same theorems there is $f\in C(K)$ with $f\neq0$ that vanishes on $p(D\cap S)$. Let
$x=R^{-1}f$, so that $x\neq0$. For $t\in D\cap S$ we have $(Jx)(t)=(Ju)(t)f(p(t))=0$. For $t\in S\setminus D$ we have $(Ju)(t)=0$, because
$Ju\geq0$, and $|(Jx)(t)|=(J|x|)(t)\leq\|x\|_u(Ju)(t)=0$. So $Jx$ vanishes on $S$, and $x=0$ by the hypothesis on $J$, a contradiction.
:::

:::{prf:theorem} Order continuous functionals and atoms
:label: thm-order-continuous-dual-atoms

Let $T$ be a locally connected topological space that satisfies the countable chain condition relative to a set $S\subseteq T$, and let
$C(T)$ be the vector lattice of all continuous functions $T\to\mathbb{R}$ with the pointwise order. Let $X$ be a Banach lattice and $J\colon
X\to C(T)$ a lattice homomorphism such that $x=0$ whenever $Jx$ vanishes on $S$.

1. Every set of pairwise disjoint elements $x>0$ of $X$ is countable. In particular $\mathrm{At}(X)$ is countable.
1. $X^*_{\mathrm{oc}}=X^*_{\sigma\mathrm{oc}}$.
1. For every $\varphi\in X^*_{\mathrm{oc}}$ and $x\in X$

   $$
    \varphi(x)=\sum_{a\in\mathrm{At}(X)}c_a(x)\varphi(a).
   $$

   The restriction $\varphi\mapsto\varphi|_{X_{\mathrm{at}}}$ is an isometric lattice isomorphism of $X^*_{\mathrm{oc}}$ onto
   $(X_{\mathrm{at}})^*$, and its inverse maps $f\in(X_{\mathrm{at}})^*$ to the functional $x\mapsto\sum_{a\in\mathrm{At}(X)}c_a(x)f(a)$.
1. $X^*_{\mathrm{oc}}=\{0\}$ if and only if $X$ is atomless.
:::

:::{prf:proof}
(1) Let $G$ be a set of pairwise disjoint elements $x>0$ of $X$. For $x\in G$ let $U_x=\{t\in T:(Jx)(t)>0\}$. This is an open subset of $T$.
It meets $S$, because $Jx\geq0$ and $Jx$ does not vanish on $S$. If $x,y\in G$ are distinct, then $Jx\wedge Jy=J(x\wedge y)=0$, so $U_x\cap
U_y=\emptyset$, and $U_x\neq U_y$ since these sets are not empty. So $\{U_x:x\in G\}$ is countable by the chain condition, and $G$ is
countable. Distinct elements of $\mathrm{At}(X)$ are disjoint by {prf:ref}`prop-closed-span-atoms`(1).

(2) The vector lattice $X$ is Archimedean ({prf:ref}`prop-lattice-norm`(2)). So by (1) {prf:ref}`lem-countable-disjoint-sets` applies, and
every functional in $X^*_{\sigma\mathrm{oc}}$ is order continuous. The other inclusion holds because a sequence is a net.

(3) By {prf:ref}`prop-order-continuous-extension`(3) it suffices to show that every $\varphi\in X^*_{\mathrm{oc}}$ with $\varphi(a)=0$ for
all $a\in\mathrm{At}(X)$ is $0$. Let $\varphi$ be such a functional, and let $u>0$ in $X$. Let $D$, $K$, $R\colon X_u\to C(K)$, and $p\colon
D\to K$ be as in {prf:ref}`lem-principal-ideal-chain-condition`. The ideal $X_u$ is a Banach lattice with the norm $\|\cdot\|_u$
({prf:ref}`prop-principal-ideals`(1)), so by {prf:ref}`prop-order-continuous-dual`(5) the restriction $\varphi|_{X_u}$ belongs to
$(X_u)^*_{\mathrm{oc}}$. Since $R$ is an isometric lattice isomorphism, $\psi(f)=\varphi(R^{-1}f)$ defines an element of
$C(K)^*_{\mathrm{oc}}$. By {prf:ref}`thm-riesz-representation` and {prf:ref}`prop-normal-measures`(2) there is a normal measure $\mu$ on $K$
with $\psi(f)=\int_Kf\,d\mu$ for all $f\in C(K)$. The set $D$ is open in $T$, the map $p$ is continuous, and $p(D\cap S)$ is dense in $K$.
So by {prf:ref}`lem-normal-measures-chain-condition`

$$
 \psi(f)=\sum_{k\in K_0}f(k)\mu(\{k\})\qquad(f\in C(K)),
$$

where $K_0$ is the set of the isolated points of $K$. Let $k\in K_0$, and let $1_{\{k\}}\in C(K)$ be the function that is $1$ at $k$ and $0$
elsewhere. It is an atom of $C(K)$ ({prf:ref}`prop-atomless-continuous-functions`(1)), so $a=R^{-1}1_{\{k\}}$ is an atom of $X_u$, and hence
of $X$ ({prf:ref}`prop-atoms-ideals-quotients`(1)). It is a multiple of an element of $\mathrm{At}(X)$, so
$\mu(\{k\})=\psi(1_{\{k\}})=\varphi(a)=0$. Thus $\psi=0$, and $\varphi(u)=\psi(1)=0$. Since $u>0$ was arbitrary and $X=X_+-X_+$, we get
$\varphi=0$.

(4) If $X$ is atomless, then $X_{\mathrm{at}}=\{0\}$, and $X^*_{\mathrm{oc}}=\{0\}$ by (3). If $X$ has an atom $a$, then $c_a$ is an order
continuous functional with $c_a(a)=1$ ({prf:ref}`prop-atom-coefficients`(2)).
:::

The parts (1) and (2) and their proofs do not use that $T$ is locally connected. If $S=T$, the hypothesis on $J$ says that $J$ is injective.
No bound for $J$ or for its inverse is assumed. A smaller set $S$ is needed below, because the unit ball of a dual space need not satisfy
the countable chain condition.

(sec-order-continuous-dual-free)=
## Free and projective Banach lattices

:::{prf:corollary} Sublattices of free Banach lattices over sets, projective Banach lattices
:label: cor-free-order-continuous-dual

Let $X$ be a Banach lattice, and suppose that there are a set $\Gamma$ and an injective lattice homomorphism of $X$ into the free Banach
lattice $\mathrm{FBL}(\Gamma)$ over $\Gamma$. Then $\mathrm{At}(X)$ is countable, $X^*_{\mathrm{oc}}=X^*_{\sigma\mathrm{oc}}$, and

$$
 \varphi(x)=\sum_{a\in\mathrm{At}(X)}c_a(x)\varphi(a)\qquad(\varphi\in X^*_{\mathrm{oc}},\ x\in X).
$$

Restriction to $X_{\mathrm{at}}$ is an isometric lattice isomorphism of $X^*_{\mathrm{oc}}$ onto $(X_{\mathrm{at}})^*$, and
$X^*_{\mathrm{oc}}=\{0\}$ if and only if $X$ is atomless.

The assumption is satisfied if $X$ is $\infty$-projective, and in particular if $X$ is $1^+$-projective. For every set $\Gamma$ that does
not have exactly one element,

$$
 \mathrm{FBL}(\Gamma)^*_{\mathrm{oc}}=\mathrm{FBL}(\Gamma)^*_{\sigma\mathrm{oc}}=\{0\}.
$$
:::

:::{prf:proof}
The cube $\Delta_\Gamma=[-1,1]^\Gamma$ is locally connected by {prf:ref}`thm-products-locally-connected`, since the interval $[-1,1]$ is
connected and locally connected, and it satisfies the countable chain condition by {prf:ref}`prop-product-chain-condition`. By
{prf:ref}`prop-free-lattice-set`(3) the elements of $\mathrm{FBL}(\Gamma)$ are continuous functions on $\Delta_\Gamma$, and
$\mathrm{FBL}(\Gamma)$ is a vector sublattice of a vector lattice of functions with the pointwise order, which contains with $v$ the
function $t\mapsto|v(t)|$. So its lattice operations are pointwise, and the inclusion of $\mathrm{FBL}(\Gamma)$ in $C(\Delta_\Gamma)$ is an
injective lattice homomorphism. Its composition $J$ with the given lattice homomorphism of $X$ into $\mathrm{FBL}(\Gamma)$ is injective. So
{prf:ref}`thm-order-continuous-dual-atoms` applies with $T=S=\Delta_\Gamma$, and it gives the first part.

Let $X$ be $\infty$-projective, and let $\Gamma$ be the closed unit ball of $X$. By {prf:ref}`prop-free-projective`(2) there is a lattice
quotient map $q$ of $\mathrm{FBL}(\Gamma)$ onto $X$. Since $X$ is $\lambda$-projective for some $\lambda$, there is a lattice homomorphism
$s\colon X\to\mathrm{FBL}(\Gamma)$ such that $qs$ is the identity of $X$. So $s$ is injective. A $1^+$-projective Banach lattice is
$\infty$-projective by definition.

If $\Gamma$ does not have exactly one element, then $\mathrm{FBL}(\Gamma)$ is atomless by {prf:ref}`prop-free-infinite-order-unit`(2). The
first part for $X=\mathrm{FBL}(\Gamma)$ shows that both duals are $\{0\}$.
:::

If $\Gamma$ has exactly one element, then $\mathrm{FBL}(\Gamma)$ is isometrically lattice isomorphic to $\mathbb{R}^2$ with the maximum norm
({prf:ref}`prop-free-infinite-order-unit`(2)), and all functionals on it are order continuous. The corollary says that on a projective
Banach lattice every order continuous functional is determined by its values at the atoms.

For a Banach space $E$ let $B_{E^*}$ be the closed unit ball of $E^*$ with the weak* topology, and let $\frac13B_{E^*}$ be the set of the
$\xi\in E^*$ with $\|\xi\|\leq\frac13$.

:::{prf:lemma} A chain condition for dual balls
:label: lem-dual-ball-chain-condition

Let $E$ be a real Banach space. The space $B_{E^*}$ with the weak* topology satisfies the countable chain condition relative to
$\frac13B_{E^*}$.
:::

:::{prf:proof}
Suppose that there is an uncountable set $\mathcal{W}$ of pairwise disjoint weak* open subsets of $B_{E^*}$ that all meet $\frac13B_{E^*}$.
For $W\in\mathcal{W}$ choose $\xi_W\in W$ with $\|\xi_W\|\leq\frac13$. By the definition of the weak* topology there are $m\in\mathbb{N}$
and $e_1,\dots,e_m\in E$, which depend on $W$, such that $W$ contains all $\eta\in B_{E^*}$ with $|(\eta-\xi_W)(e_k)|<1$ for $k=1,\dots,m$;
a tolerance different from $1$ is absorbed by the vectors $e_k$. Let $r\in\mathbb{N}$ be such that $\|e_k\|\leq r$ for $k=1,\dots,m$. There
are only countably many pairs $(m,r)$, so uncountably many $W\in\mathcal{W}$ have the same pair. We fix such a pair $(m,r)$ and a sequence
$W_1,W_2,\dots$ of distinct members of $\mathcal{W}$ with this pair, and we write $\xi_i=\xi_{W_i}$ and $e_{i,1},\dots,e_{i,m}$ for the
vectors that belong to $W_i$.

Let $\lfloor s\rfloor$ be the greatest integer that is not greater than $s$. We give the set $\{i,j\}$ with $i<j$ the colour

$$
 c(i,j)=\bigl(\lfloor2\xi_i(e_{j,k})\rfloor,\lfloor2\xi_j(e_{i,k})\rfloor\bigr)_{k=1,\dots,m}.
$$

Since $|\xi_i(e_{j,k})|\leq\frac r3$ for all $i,j,k$, there are only finitely many colours. By {prf:ref}`thm-ramsey-infinite` there are
$i<j<l$ with $c(i,j)=c(i,l)=c(j,l)$. Let $\eta=\xi_i-\xi_j+\xi_l$. Then $\|\eta\|\leq1$. The second components of $c(i,j)$ and $c(i,l)$ are
equal, so $\lfloor2\xi_j(e_{i,k})\rfloor=\lfloor2\xi_l(e_{i,k})\rfloor$ and

$$
 |(\eta-\xi_i)(e_{i,k})|=|\xi_l(e_{i,k})-\xi_j(e_{i,k})|<\tfrac12\qquad(k=1,\dots,m).
$$

Hence $\eta\in W_i$. The first components of $c(i,l)$ and $c(j,l)$ are equal, so
$\lfloor2\xi_i(e_{l,k})\rfloor=\lfloor2\xi_j(e_{l,k})\rfloor$ and

$$
 |(\eta-\xi_l)(e_{l,k})|=|\xi_i(e_{l,k})-\xi_j(e_{l,k})|<\tfrac12\qquad(k=1,\dots,m).
$$

Hence $\eta\in W_l$. This contradicts $W_i\cap W_l=\emptyset$.
:::

:::{prf:example} The relative condition is weaker
:label: ex-dual-ball-chain-condition

Let $\Gamma$ be an uncountable set, $E=c_0(\Gamma)$, and let $e_\gamma$ be the unit vectors of $E$. For $\gamma\in\Gamma$ the set
$W_\gamma=\{\xi\in B_{E^*}:\xi(e_\gamma)>\frac12\}$ is weak* open in $B_{E^*}$, and it contains the functional $x\mapsto x_\gamma$. If
$\gamma\neq\delta$, then $\|e_\gamma+e_\delta\|=1$, so $\xi(e_\gamma)+\xi(e_\delta)\leq1$ for $\xi\in B_{E^*}$, and $W_\gamma\cap
W_\delta=\emptyset$. So $B_{E^*}$ does not satisfy the countable chain condition. In the same way the nonempty sets
$\{\xi\in\frac13B_{E^*}:\xi(e_\gamma)>\frac16\}$ show that the subspace $\frac13B_{E^*}$ does not satisfy it. But by
{prf:ref}`lem-dual-ball-chain-condition` the space $B_{E^*}$ satisfies the countable chain condition relative to $\frac13B_{E^*}$. The sets
$W_\gamma$ do not meet $\frac13B_{E^*}$.
:::

:::{prf:corollary} Sublattices of free Banach lattices over Banach spaces
:label: cor-free-space-order-continuous-dual

Let $E$ be a real Banach space, and let $C_h(B_{E^*})$ be the vector lattice of the weak* continuous functions $f\colon
B_{E^*}\to\mathbb{R}$ with $f(s\xi)=sf(\xi)$ for $\xi\in B_{E^*}$ and $0\leq s\leq1$, with the pointwise order. Let $X$ be a Banach lattice,
and suppose that there is an injective lattice homomorphism of $X$ into $C_h(B_{E^*})$. Then $\mathrm{At}(X)$ is countable,
$X^*_{\mathrm{oc}}=X^*_{\sigma\mathrm{oc}}$, and

$$
 \varphi(x)=\sum_{a\in\mathrm{At}(X)}c_a(x)\varphi(a)\qquad(\varphi\in X^*_{\mathrm{oc}},\ x\in X).
$$

Restriction to $X_{\mathrm{at}}$ is an isometric lattice isomorphism of $X^*_{\mathrm{oc}}$ onto $(X_{\mathrm{at}})^*$, and
$X^*_{\mathrm{oc}}=\{0\}$ if and only if $X$ is atomless.

The assumption is satisfied if there is an injective lattice homomorphism of $X$ into the free Banach lattice
$\mathrm{FBL}[E]=\mathrm{FBL}^{(1)}[E]$ over $E$. If the dimension of $E$ is not $1$, then $\mathrm{FBL}[E]$ is atomless and

$$
 \mathrm{FBL}[E]^*_{\mathrm{oc}}=\mathrm{FBL}[E]^*_{\sigma\mathrm{oc}}=\{0\}.
$$

If the dimension of $E$ is $1$, then $\mathrm{FBL}[E]$ is isometrically lattice isomorphic to $\mathbb{R}^2$ with the maximum norm.
:::

:::{prf:proof}
Let $B=B_{E^*}$. The maximum and the minimum of two functions in $C_h(B)$ belong to $C_h(B)$, so $C_h(B)$ is a vector sublattice of $C(B)$,
and the given lattice homomorphism is a lattice homomorphism $J\colon X\to C(B)$. We apply {prf:ref}`thm-order-continuous-dual-atoms` with
$T=B$ and $S=\frac13B$. For $\xi\in B$ the sets $\{\eta\in B:|(\eta-\xi)(e_k)|<\varepsilon\text{ for }k=1,\dots,m\}$ with $m\in\mathbb{N}$,
$e_k\in E$, and $\varepsilon>0$ form a base of the neighbourhoods of $\xi$. They are convex, so any two points of such a set are joined in
it by a segment, which is a path for the weak* topology, and the set is connected by {prf:ref}`prop-path-connected-spaces`(1). So $B$ is
locally connected. The chain condition is {prf:ref}`lem-dual-ball-chain-condition`. If $Jx$ vanishes on $\frac13B$, then
$(Jx)(\xi)=3(Jx)(\frac13\xi)=0$ for $\xi\in B$, so $Jx=0$ and $x=0$. This proves the first part.

By {prf:ref}`thm-free-p-convex` with $C=\{0\}$ and $p=1$ the space $\mathrm{FBL}[E]$ is a closed vector sublattice of a Banach lattice
$\Lambda$ of functions $v\colon B\to\mathbb{R}$ with the pointwise order. For $\xi\in B$ the sequence that consists of $\xi$ alone is
allowed in the definition of the norm of $\Lambda$, so $|v(\xi)|\leq\|v\|$ for $v\in\Lambda$. By the same theorem the elements
$h(\delta_{x_1},\dots,\delta_{x_m})$, where $m\in\mathbb{N}$, $h\in H_m$, $x_1,\dots,x_m\in E$, and $\delta_x(\xi)=\xi(x)$, are dense in
$\mathrm{FBL}[E]$. By {prf:ref}`thm-homogeneous-calculus`(2), applied to the inclusion of $\mathrm{FBL}[E]$ in $\Lambda$ and to the
evaluations $\Lambda\to\mathbb{R}$ at the points of $B$, this element is the function $\xi\mapsto h(\xi(x_1),\dots,\xi(x_m))$, which belongs
to $C_h(B)$. So every element of $\mathrm{FBL}[E]$ is a uniform limit of functions in $C_h(B)$, and it belongs to $C_h(B)$. The lattice
operations of $\Lambda$ are pointwise, since $\Lambda$ contains with $v$ the function $\xi\mapsto|v(\xi)|$. Hence the inclusion of
$\mathrm{FBL}[E]$ in $C_h(B)$ is an injective lattice homomorphism, and its composition with an injective lattice homomorphism
$X\to\mathrm{FBL}[E]$ is injective.

If $E=\{0\}$, then $B=\{0\}$ and $\mathrm{FBL}[E]=\{0\}$. Let the dimension of $E$ be at least $2$, and let $f\in\mathrm{FBL}[E]$ with
$f>0$. We show that $f$ is not an atom. There is $\xi\in B$ with $f(\xi)>0$. Then $\xi\neq0$, because $f(0)=0$. Since
$f(\frac12\xi)=\frac12f(\xi)$, we may replace $\xi$ by $\frac12\xi$ and assume that $\|\xi\|\leq\frac12$. The dimension of $E^*$ is at least
$2$, so there is $\zeta\in E^*$ with $\|\zeta\|\leq\frac12$ that is not a multiple of $\xi$. For $0<s\leq1$ the functional $\eta=\xi+s\zeta$
belongs to $B$ and is not a multiple of $\xi$, and if $s$ is small enough, then $f(\eta)>0$ by the continuity of $f$. The kernel of $\xi$ is
not contained in the kernel of $\eta$, since otherwise $\eta$ would be a multiple of $\xi$. So there is $x\in E$ with $\xi(x)=0$ and
$\eta(x)\neq0$. The function $g=f\wedge|\delta_x|$ belongs to $\mathrm{FBL}[E]$, and $0\leq g\leq f$. If $g=sf$ for some $s\in\mathbb{R}$,
then $g(\xi)=0$ gives $s=0$, but $g(\eta)>0$. So $g$ is not a multiple of $f$, and $f$ is not an atom. Hence $\mathrm{FBL}[E]$ is atomless
if the dimension of $E$ is not $1$, and the first part shows that both duals are $\{0\}$.

If the dimension of $E$ is $1$, then $E$ is isometrically isomorphic to $\ell^1(\Gamma)$ for a set $\Gamma$ with one element. By the
universal property $\mathrm{FBL}[E]$ is isometrically lattice isomorphic to $\mathrm{FBL}[\ell^1(\Gamma)]$, and so to $\mathrm{FBL}(\Gamma)$
by {prf:ref}`prop-free-lattice-set`(1). Now apply {prf:ref}`prop-free-infinite-order-unit`(2).
:::

By {prf:ref}`prop-free-lattice-set`(1), {prf:ref}`cor-free-order-continuous-dual` for sublattices of $\mathrm{FBL}(\Gamma)$ is the case
$E=\ell^1(\Gamma)$ of {prf:ref}`cor-free-space-order-continuous-dual`. The direct proof is shorter, because the cube $[-1,1]^\Gamma$
satisfies the countable chain condition.

(sec-order-continuous-dual-examples)=
## Examples

:::{prf:example} Order continuous duals
:label: ex-order-continuous-duals

1. Let $K=[0,1]^\Gamma$ for a nonempty set $\Gamma$. This compact Hausdorff space is locally connected
   ({prf:ref}`thm-products-locally-connected`), it satisfies the countable chain condition ({prf:ref}`prop-product-chain-condition`), and it
   has no isolated points, so $C(K)$ is atomless by {prf:ref}`prop-atomless-continuous-functions`(1).
   {prf:ref}`thm-order-continuous-dual-atoms` with $T=S=K$ and the identity $J$ gives

   $$
    C(K)^*_{\mathrm{oc}}=C(K)^*_{\sigma\mathrm{oc}}=\{0\} .
   $$

   So $0$ is the only normal measure on $K$. In particular this holds for $K=[0,1]$.
1. Let $X$ be the space $c$ of the convergent sequences or the space $\ell^\infty$. The elements of $X$ are functions on the discrete space
   $\mathbb{N}$, which is locally connected and satisfies the countable chain condition. The atoms of norm $1$ of $X$ are the unit vectors
   $e_n$: if $a$ is an atom and $a_n>0$, then $a_ne_n\leq a$, so $a$ is a multiple of $e_n$. The coefficient functional of $e_n$ is
   $x\mapsto x_n$, and $X_{\mathrm{at}}=c_0$. By {prf:ref}`thm-sequence-space-duals` the elements of $(c_0)^*$ are the functionals
   $x\mapsto\sum_nx_ns_n$ with $s\in\ell^1$, and their norms are $\|s\|_1$. So by {prf:ref}`thm-order-continuous-dual-atoms` the order
   continuous functionals on $X$ are the functionals

   $$
    x\mapsto\sum_{n=1}^\infty x_ns_n\qquad(s\in\ell^1),
   $$

   the $\sigma$-order continuous functionals are the same, and the norm of this functional is $\|s\|_1$. The functional $x\mapsto\lim_nx_n$
   on $c$ is a bounded lattice homomorphism that vanishes at all atoms, but it is not $0$. So it is not $\sigma$-order continuous.
1. Let $X=L^p([0,1])$ with $1\leq p<\infty$. This Banach lattice is atomless ({prf:ref}`ex-atoms-characters`(4)), and its norm is order
   continuous ({prf:ref}`ex-order-continuity`). So $X_{\mathrm{at}}=\{0\}$, but $X^*_{\mathrm{oc}}=X^*\neq\{0\}$ by
   {prf:ref}`prop-order-continuous-dual`(4). It follows from {prf:ref}`thm-order-continuous-dual-atoms` and its corollaries that there is no
   injective lattice homomorphism of $L^p([0,1])$ into a free Banach lattice $\mathrm{FBL}(\Gamma)$ or $\mathrm{FBL}[E]$, or into $C(T)$ for
   a locally connected space $T$ that satisfies the countable chain condition.
1. The hypothesis that $T$ is locally connected cannot be omitted in parts (3) and (4) of {prf:ref}`thm-order-continuous-dual-atoms`. Let
   $X=L^\infty([0,1])$, with the Lebesgue measure $\lambda$. By {prf:ref}`thm-kakutani-am` there are a compact Hausdorff space $K$ and an
   isometric lattice isomorphism $R$ of $X$ onto $C(K)$. Let $G$ be a set of pairwise disjoint elements $f>0$ of $X$, and $B_f=\{f>0\}$ for
   $f\in G$. We have $\lambda(B_f\cap B_g)=0$ for distinct $f,g\in G$, so $\sum_{f\in F}\lambda(B_f)\leq1$ for every finite set $F\subseteq
   G$. Since $\lambda(B_f)>0$ for all $f\in G$, the set $G$ is countable. Therefore $K$ satisfies the countable chain condition, since for a
   nonempty open set $U\subseteq K$ there is $h\in C(K)$ with $h>0$ and $h=0$ outside $U$ ({prf:ref}`thm-compact-normal` and
   {prf:ref}`thm-urysohn-lemma`), and such functions for disjoint sets are disjoint. So all hypotheses of the theorem hold for $T=S=K$ and
   $J=R$, except that $K$ might not be locally connected.

   The functional $\varphi(f)=\int_0^1f\,d\lambda$ on $X$ is order continuous. To see this, let $f_n\downarrow0$ in $X$. The pointwise
   infimum $g$ of representatives of the $f_n$ satisfies $0\leq g\leq f_n$ almost everywhere, so $g=0$ almost everywhere. Hence $f_n\to0$
   almost everywhere, and $\varphi(f_n)\to0$ by {prf:ref}`thm-dominated-convergence`. So $\varphi$ is $\sigma$-order continuous. Since $X$
   is Archimedean ({prf:ref}`prop-lattice-norm`(2)) and sets of pairwise disjoint elements $f>0$ of $X$ are countable, $\varphi$ is order
   continuous by {prf:ref}`lem-countable-disjoint-sets`. But $X$ is atomless ({prf:ref}`ex-atoms-characters`(4)). So (3) and (4) of the
   theorem do not hold for $X$, and $K$ is not locally connected.
1. The chain condition cannot be omitted in these parts either. With $K$ and $R$ as before, let $T=S$ be the set $K$ with the discrete
   topology, and let $J$ be $R$ followed by the inclusion of $C(K)$ in $C(T)$. The space $T$ is locally connected, and $J$ is injective, but
   (3) and (4) do not hold for $X=L^\infty([0,1])$.
1. The chain condition cannot be omitted in parts (1) and (2). Let $\Gamma$ be an uncountable set, and let $X$ be the set of the bounded
   functions $x\colon\Gamma\to\mathbb{R}$ for which there is a number $\ell(x)$ such that $x(\gamma)=\ell(x)$ for all but countably many
   $\gamma\in\Gamma$. The number $\ell(x)$ is unique. The set $X$ is a closed vector sublattice of the Banach lattice $\ell^\infty(\Gamma)$
   of the bounded functions, since the union of countably many countable sets is countable. The unit vectors $e_\gamma$ belong to $X$, so
   $X$ has uncountably many pairwise disjoint positive elements. The functional $\ell$ is linear, positive, and bounded. Let
   $x_n\downarrow0$ in $X$. For $\gamma\in\Gamma$ we have $\inf_nx_n(\gamma)=0$, since $x_n\geq\alpha e_\gamma$ for all $n$, where
   $\alpha=\inf_nx_n(\gamma)$. There is $\gamma\in\Gamma$ with $x_n(\gamma)=\ell(x_n)$ for all $n$, so $\ell(x_n)\to0$. Hence $\ell$ is
   $\sigma$-order continuous. It is not order continuous: the functions $1-\sum_{\gamma\in F}e_\gamma$ for the finite sets
   $F\subseteq\Gamma$, ordered by inclusion, form a net that decreases to $0$, and $\ell$ is $1$ at each of them. So $X^*_{\mathrm{oc}}\neq
   X^*_{\sigma\mathrm{oc}}$. Here $X$ consists of functions on the discrete space $\Gamma$, which is locally connected.
1. An order continuous functional on a closed vector sublattice need not have an order continuous extension. Let $X=\mathrm{FBL}(\{1,2\})$,
   $f\in X$ with $f>0$, and $Y=\mathbb{R}f$. The functional $sf\mapsto s$ on $Y$ is order continuous. But $0$ is the only order continuous
   functional on $X$ by {prf:ref}`cor-free-order-continuous-dual`. The element $f$ is an atom of $Y$, and it is not an atom of $X$
   ({prf:ref}`prop-free-infinite-order-unit`(2)).
:::

% history

F. Riesz studied the linear functionals on ordered vector spaces in a paper of 1940 {cite:p}`Riesz1940`. According to Zaanen, its last page
contains the theorem that the order continuous functionals and the $\sigma$-order continuous functionals form bands of the order dual (p.
127 of {cite}`Zaanen1983`). Aliprantis and Burkinshaw attribute to Ogasawara the definition of order continuous operators, around 1940, and
the corresponding theorem on bands of operators (p. 45 and Theorem 1.57, p. 48 of {cite}`AliprantisBurkinshaw2006`). They credit Nakano with
the term, and add that Luxemburg and Zaanen call an order continuous functional a normal integral and a $\sigma$-order continuous one an
integral (footnote 10, p. 41 of {cite}`AliprantisBurkinshaw2003`). The proof of {prf:ref}`prop-order-continuous-dual`(2) follows the book of
Aliprantis and Burkinshaw (Theorem 1.56, p. 47 of {cite}`AliprantisBurkinshaw2006`). The book of Zaanen shows that $\sigma$-order continuous
operators are order continuous if every subset of the domain that has a supremum has a countable subset with the same supremum (Theorem
84.4(i), pp. 128–129 of {cite}`Zaanen1983`). By an exercise of Aliprantis and Burkinshaw an Archimedean space has this property if and only
if its order bounded disjoint sets of positive elements are countable (Chapter 1, Exercise 15, p. 46 of {cite}`AliprantisBurkinshaw2003`).
{prf:ref}`lem-countable-disjoint-sets` joins the two statements.

Normal measures were introduced by Dixmier in 1951 {cite:p}`Dixmier1951`, for the compact spaces in which the closure of every open set is
open (Section 6, p. 604 of {cite}`DeJeuVanDerWalt2019`). Semadeni's book contains {prf:ref}`prop-normal-measures` with the remark that
Dixmier proved it for these spaces and that his proof is valid for all compact spaces after slight modifications (Theorem 19.9.2, p. 341,
and 19.9.6, p. 342 of {cite}`Semadeni1971`). Dixmier's theorem that $C(K)$ is isomorphic to the dual of a Banach lattice if and only if $K$
is a space of this kind with sufficiently many normal measures is proved in the book of Meyer-Nieberg (Theorem 2.1.7, p. 56 of
{cite}`MeyerNieberg1991`). Semadeni also shows that a separable compact space without isolated points has no normal measure except $0$
(Proposition 19.9.4, pp. 341–342 of {cite}`Semadeni1971`). Fishel and Papert extended the notion to completely regular spaces in 1964
{cite:p}`FishelPapert1964`, as de Jeu and van der Walt report (Section 6, p. 604 of {cite}`DeJeuVanDerWalt2019`). Plebanek quotes from their
paper that locally connected compact spaces carry no normal probability measures; for this the space must have no isolated points. He
constructed a connected compact space that is the support of a normal probability measure (Section 1 of {cite}`Plebanek2015`).

De Pagter and Wickstead introduced free and projective Banach lattices in a paper of 2015. They proved that disjoint sets of positive
elements in the free Banach lattices over sets and in projective Banach lattices are countable (Corollary 6.6, p. 120, and Corollary 10.5,
p. 133 of {cite}`DePagterWickstead2015`), and that $\mathrm{FBL}(\Gamma)$ has a nonzero order continuous functional only if $\Gamma$ has
exactly one element (Theorem 8.1, p. 125 of {cite}`DePagterWickstead2015`). They conjectured that the order continuous functionals on a
projective Banach lattice are determined by its atoms (Conjecture 12.19, p. 142 of {cite}`DePagterWickstead2015`). Avilés, Plebanek, and
Rodríguez Abellán proved in 2018 that free Banach lattices over Banach spaces satisfy a strengthened chain condition (Theorem 1.2, p. 1224
of {cite}`AvilesPlebanekRodriguezAbellan2018`). The combination $\xi_i-\xi_j+\xi_l$ in the proof of
{prf:ref}`lem-dual-ball-chain-condition`, the use of a third of the unit ball, and the application of Ramsey's theorem are theirs (Lemma 2.2
and Theorem 2.3, pp. 1225–1227 of {cite}`AvilesPlebanekRodriguezAbellan2018`). De Jeu and van der Walt proved in 2019 that on vector
lattices of continuous functions on a space with the countable chain condition all $\sigma$-order continuous functionals are order
continuous, and that the order continuous dual is zero for sufficiently rich vector lattices of continuous functions on locally connected
$T_1$ Baire spaces without isolated points (Proposition 2.4, p. 585, and Theorem 5.11, p. 603 of {cite}`DeJeuVanDerWalt2019`).

{prf:ref}`thm-order-continuous-dual-atoms`, the two lemmas before it, and {prf:ref}`cor-free-order-continuous-dual` and
{prf:ref}`cor-free-space-order-continuous-dual` are results of Lupini, in a preprint of 2026 that has not been refereed (Theorem 8.1,
Corollary 8.2, Lemmas 9.1 and 9.2, and Corollary 11.2 of {cite}`LupiniProjectiveStructure2026`). The preprint also shows that the extension
of a functional on $X_{\mathrm{at}}$ by the series of {prf:ref}`prop-order-continuous-extension` is order continuous (Section 10 of
{cite}`LupiniProjectiveStructure2026`). {prf:ref}`cor-free-order-continuous-dual` gives a positive answer to the conjecture of de Pagter and
Wickstead. The proofs of the lemma on normal measures and of the injectivity in the theorem follow the preprint. Two steps are different
here: nets are reduced to sequences by {prf:ref}`lem-countable-disjoint-sets` instead of an argument with open subsets of $T$, and the
compact space of {prf:ref}`lem-principal-ideal-chain-condition` comes from Kakutani's theorem and not from an explicit construction.

% formalisation-note

The formalisation link on this page points to Tau Ceti (by the Tau Ceti contributors), to the file
`TauCeti/MeasureTheory/Integral/RieszMarkovKakutani/Dual.lean`. It contains the representation of the bounded functionals on $C(K)$ by
regular measures, on which {prf:ref}`prop-normal-measures` rests. Order continuous functionals, normal measures, and the other results of
this page are not covered by the code.
