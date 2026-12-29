(sec-projective-bands)=
# Ideals and bands of projective Banach lattices

A Banach lattice is projective if every lattice homomorphism from it into a quotient of a Banach lattice lifts to that Banach lattice with
almost the same norm. Such a lattice has only countably many projection bands that cannot be decomposed further, and each of its elements is
the sum of its components in these bands.

In the space $\ell^1$, which is projective, these bands are the lines through the unit vectors. The space $C([0,1])$ is also projective, and
its only projection bands are $\{0\}$ and the whole space. In it the functions $f$ with $f(0)=0$ form a closed ideal that is not a
projection band, and this ideal is not projective, even if the norm of a lift may be a fixed multiple of the norm of the given homomorphism.

This page contains, as its main results, the theorem that a $\sigma$-Dedekind complete Banach lattice is $\infty$-projective if and only if
it is lattice isomorphic to an $\ell^1$-sum of countably many finite-dimensional Banach lattices ({prf:ref}`thm-sigma-complete-projective`);
the theorem that a closed ideal that is $\infty$-projective is a projection band ({prf:ref}`prop-projective-ideal`); the compactness of the
set of the band projections of an $\infty$-projective Banach lattice and the decomposition into indecomposable bands
({prf:ref}`thm-band-projections-compact`); the correspondence between the projection bands and the unions of path components of the set of
characters ({prf:ref}`thm-character-components`); and the splitting into an atomic and an atomless part, with bounds for the projective
distortion ({prf:ref}`cor-atomic-atomless-splitting`).

It also contains the rules for band projections ({prf:ref}`lem-band-projections`) and the definition of indecomposable bands
({prf:ref}`def-indecomposable-band`); sections of the free quotient map over the open unit ball ({prf:ref}`prop-free-quotient-open-ball`);
the approximate lifting property ({prf:ref}`def-approximate-lifting`), which passes to all closed ideals
({prf:ref}`prop-approximate-lifting-ideal`); a characterisation of the $\ell$-closed ideals ({prf:ref}`cor-ell-closed-ideals`); the ideals
of the spaces $C(K)$ ({prf:ref}`ex-projective-ideals-continuous-functions`); the projection bands of free Banach lattices and of the spaces
$C(K)$ ({prf:ref}`ex-components-free-lattices`); and a projective Banach lattice that is not lattice isomorphic to an absolute sum of its
indecomposable bands ({prf:ref}`ex-nonabsolute-bands`).

**Conventions.** Vector spaces are real, and $\mathbb{N}=\{1,2,\dots\}$. The notions of [](#sec-banach-lattices) are used: ideals, bands,
disjoint complements $A^\perp$, projection bands and their band projections ({prf:ref}`def-vector-lattice-ideal`), and lattice homomorphisms
({prf:ref}`def-regular-operator`). A linear map is contractive if its norm is at most $1$. A lattice isomorphism between Banach lattices is
bounded with bounded inverse ({prf:ref}`prop-positive-operators`). Lattice quotient maps, $\lambda$-projective, $1^+$-projective, and
$\infty$-projective Banach lattices, and admissible factors are defined in {prf:ref}`def-lattice-quotient-map` and
{prf:ref}`def-projective-banach-lattice`. The projective distortion $d(X)$ is the infimum of the distortions of the equivalent lattice norms
for which $X$ is $1^+$-projective ({prf:ref}`def-projective-distortion`); we have $d(\{0\})=1$. The free Banach lattice
$\mathrm{FBL}(\Gamma)$ over a set $\Gamma$, with the free generators $d_\gamma$, consists of continuous functions on
$\Delta_\Gamma=[-1,1]^\Gamma$ ({prf:ref}`prop-free-lattice-set`). The set of the characters $\chi$ of a Banach lattice $X$ with
$\|\chi\|\leq1$, with the weak* topology, is denoted by $\mathcal{H}_X$ ({prf:ref}`def-character-ball`). The set $\mathrm{At}(X)$ of the
atoms of norm $1$ and its closed linear span $X_{\mathrm{at}}$ are those of {prf:ref}`def-atomic-banach-lattice`, and $c_a$ is the
coefficient functional of an atom $a$ ({prf:ref}`prop-atom-coefficients`). Sums over infinite index sets are sums of summable families in
the norm topology ({prf:ref}`def-summable` and {prf:ref}`def-tsum`). The $\ell^1$-sum of an empty family is $\{0\}$.

(sec-algebra-of-bands)=
## Band projections

:::{prf:lemma} Rules for band projections
:label: lem-band-projections

Let $X$ be a vector lattice, and let $\mathfrak{B}(X)$ be the set of the band projections onto the projection bands of $X$. We write $1$ for
the identity map of $X$.

1. A linear map $P\colon X\to X$ belongs to $\mathfrak{B}(X)$ if and only if $P^2=P$ and $0\leq Px\leq x$ for all $x\in X_+$. Then $P$ is
   the band projection onto $P(X)$, the kernel of $P$ is $P(X)^\perp$, and $Px\wedge(x-Px)=0$ for all $x\in X_+$.
1. Any two elements $P,Q$ of $\mathfrak{B}(X)$ commute. The maps $1-P$, $PQ$, and $P+Q-PQ$ are the band projections onto $P(X)^\perp$,
   $P(X)\cap Q(X)$, and $P(X)+Q(X)$. If $PQ=0$, then $P(X)\perp Q(X)$.
1. For $P,Q\in\mathfrak{B}(X)$ let $P\leq Q$ mean that $PQ=P$. This is the case if and only if $P(X)\subseteq Q(X)$, and if and only if
   $Px\leq Qx$ for all $x\in X_+$. With this order $\mathfrak{B}(X)$ is a Boolean algebra. Its least element is $0$, its greatest element is
   $1$, the meet and the join of $P$ and $Q$ are $PQ$ and $P+Q-PQ$, and the complement of $P$ is $1-P$.
1. Let $B$ be a projection band of $X$. The projection bands of the vector lattice $B$ are the projection bands of $X$ that are contained in
   $B$.
:::

:::{prf:proof}
(1) Let $P$ be the band projection onto a projection band. Then $P^2=P$, and $0\leq Px\leq x$ for $x\in X_+$ by {prf:ref}`prop-bands`(2).
Conversely, let $P$ be a linear map with $P^2=P$ and $0\leq Px\leq x$ for $x\in X_+$. Then $P$ and $1-P$ are positive. Let $x,y\in X_+$ and
$z=Px\wedge(y-Py)$. From $0\leq z\leq Px$ we get $0\leq(1-P)z\leq(1-P)Px=0$, and from $0\leq z\leq(1-P)y$ we get $0\leq Pz\leq P(1-P)y=0$.
So $z=Pz+(1-P)z=0$. The case $y=x$ is the last assertion of (1).

Let $u\in P(X)$ and $v\in\ker P$. Then $|u|=|Pu|\leq P|u|$ and $|v|=|(1-P)v|\leq(1-P)|v|$, because $P$ and $1-P$ are positive. So
$|u|\wedge|v|\leq P|u|\wedge(1-P)|v|=0$. Hence $P(X)\perp\ker P$, and $X=P(X)+\ker P$. Let $w\in P(X)^\perp$, and let $w=u+v$ with $u\in
P(X)$ and $v\in\ker P$. Then $|u|\leq|w|+|v|$, and $|u|$ is disjoint from $w$ and from $v$, so
$|u|=|u|\wedge(|w|+|v|)\leq|u|\wedge|w|+|u|\wedge|v|=0$. Therefore $w=v\in\ker P$, and $\ker P=P(X)^\perp$. The map $1-P$ satisfies the same
hypotheses, so $P(X)=\ker(1-P)=(\ker P)^\perp$ is a band ({prf:ref}`prop-bands`(1)). It is a projection band, and $P$ is its band
projection.

(2) Let $P,Q\in\mathfrak{B}(X)$ and $x\in X_+$. Since $0\leq QPx\leq Px$, we have $0\leq(1-P)QPx\leq(1-P)Px=0$. So $QP=PQP$. By (1) the map
$1-P$ belongs to $\mathfrak{B}(X)$, and it is the band projection onto $\ker P=P(X)^\perp$. The same argument for $1-P$ gives
$Q(1-P)=(1-P)Q(1-P)$, hence $PQ(1-P)=0$, that is, $PQ=PQP=QP$. So $(PQ)^2=PQ$, and $0\leq PQx\leq Qx\leq x$ for $x\in X_+$. By (1) the map
$PQ$ is the band projection onto its range. The range is contained in $P(X)$ and in $Q(X)$, and $PQx=x$ for $x\in P(X)\cap Q(X)$. The map
$P+Q-PQ=1-(1-P)(1-Q)$ belongs to $\mathfrak{B}(X)$ as well. Its range is contained in $P(X)+Q(X)$. It contains $P(X)$ and $Q(X)$, because
$(P+Q-PQ)P=P$ and $(P+Q-PQ)Q=Q$. If $PQ=0$, then $Q(X)\subseteq\ker P=P(X)^\perp$.

(3) If $PQ=P$, then $QP=P$ and $P(X)\subseteq Q(X)$. If $P(X)\subseteq Q(X)$, then $PQ=QP=P$, and $Px=P(Qx)\leq Qx$ for $x\in X_+$. If
$Px\leq Qx$ for all $x\in X_+$, then $0\leq(1-Q)Px\leq(1-Q)Qx=0$ for $x\in X_+$, so $QP=P$ and $PQ=P$. Hence the three conditions are
equivalent. Since a band projection is determined by its range, the relation is a partial order, with least element $0$ and greatest element
$1$. By (2) the element $PQ$ is the greatest lower bound of $P$ and $Q$, because its range is $P(X)\cap Q(X)$; and $P+Q-PQ$ is their least
upper bound, because its range is $P(X)+Q(X)$. For $R\in\mathfrak{B}(X)$ we have $P(Q+R-QR)=PQ+PR-(PQ)(PR)$, which is the distributive law.
Finally $P(1-P)=0$ and $P+(1-P)-P(1-P)=1$.

(4) Let $P$ be the band projection onto $B$. Let $C$ be a projection band of $B$ with band projection $R\colon B\to B$. Then $RP$ is a
linear map of $X$ into itself with $RPRP=RRP=RP$ and $0\leq RPx\leq Px\leq x$ for $x\in X_+$. By (1) its range $C$ is a projection band of
$X$. Conversely, let $C\subseteq B$ be a projection band of $X$ with band projection $Q$. Then $Q$ maps $B$ into $B$, and its restriction to
$B$ satisfies the condition in (1). So $C=Q(B)$ is a projection band of $B$.
:::

:::{prf:definition} Indecomposable bands
:label: def-indecomposable-band

A vector lattice $Y$ is *indecomposable* if $Y\neq\{0\}$ and its only projection bands are $\{0\}$ and $Y$. A projection band $B$ of a
vector lattice $X$ is *indecomposable* if the vector lattice $B$ is indecomposable. By {prf:ref}`lem-band-projections`, (3) and (4), this is
the case if and only if the band projection onto $B$ is an atom of the Boolean algebra $\mathfrak{B}(X)$ of the band projections of $X$.
:::

The one-dimensional projection bands are indecomposable. For a connected non-empty compact Hausdorff space $K$ the space $C(K)$ is
indecomposable. Indeed, let $P$ be a band projection of $C(K)$. Then $P1\wedge(1-P1)=0$, so the continuous function $P1$ takes only the
values $0$ and $1$, and it is constant. If $P1=0$, then $|Pf|\leq P|f|\leq\|f\|P1=0$ for all $f\in C(K)$, and $P=0$. If $P1=1$, the same
argument gives $1-P=0$.

(sec-sigma-complete-projective)=
## $\sigma$-Dedekind complete lattices

An admissible factor of a Banach lattice can be tested with one free quotient map. For separable lattices one can use a dense sequence in
the open unit ball ({prf:ref}`prop-free-quotient-section`). In general the whole open unit ball is taken as the set of generators.

:::{prf:proposition} The free quotient map over the open unit ball
:label: prop-free-quotient-open-ball

Let $X\neq\{0\}$ be a Banach lattice and $\Gamma=\{a\in X:\|a\|<1\}$, and let $q\colon\mathrm{FBL}(\Gamma)\to X$ be the lattice homomorphism
with $qd_a=a$ for all $a\in\Gamma$.

1. $q$ is a lattice quotient map.
1. Let $1\leq\lambda<\infty$. Then $X$ is $\lambda$-projective if and only if there is a lattice homomorphism $S\colon
   X\to\mathrm{FBL}(\Gamma)$ with $qS=\mathrm{id}_X$ and $\|S\|\leq\lambda$.
1. If $X$ is $\infty$-projective, then $X$ is lattice isomorphic to a closed vector sublattice of $\mathrm{FBL}(\Gamma)$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-free-lattice-set`(4) the lattice homomorphism $q$ exists, it is unique, and $\|q\|=\sup_{a\in\Gamma}\|a\|\leq1$. So it
maps the open unit ball into $\Gamma$. If $x\in X$ and $\|x\|<t<1$, then $x/t\in\Gamma$, $x=q(td_{x/t})$, and $\|td_{x/t}\|=t<1$.

(2) If $X$ is $\lambda$-projective, a lift $S$ of the identity map of $X$ along $q$ with $\|S\|\leq\lambda$ exists. Conversely, let $S$ be
as in the statement, let $p\colon E\to F$ be a lattice quotient map, and let $T\colon X\to F$ be a lattice homomorphism. If $T=0$, it has
the lift $0$. Otherwise we may replace $T$ by $\|T\|^{-1}T$ and assume that $\|T\|=1$. For $a\in\Gamma$ we have $\|Ta\|<1$, so there is
$e_a\in E$ with $\|e_a\|<1$ and $pe_a=Ta$. Let $R\colon\mathrm{FBL}(\Gamma)\to E$ be the lattice homomorphism with $Rd_a=e_a$ for all
$a\in\Gamma$. Then $\|R\|\leq1$. The lattice homomorphisms $pR$ and $Tq$ agree on the free generators, so they are equal by the uniqueness
in {prf:ref}`prop-free-lattice-set`(4). Hence $pRS=TqS=T$ and $\|RS\|\leq\lambda$.

(3) Let $S$ be as in (2) for an admissible factor $\lambda$. Then $\|x\|=\|qSx\|\leq\|Sx\|\leq\lambda\|x\|$ for all $x\in X$. So $S$ is a
lattice isomorphism of $X$ onto $S(X)$, which is a vector sublattice ({prf:ref}`prop-lattice-homomorphisms`) and complete, hence closed.
:::

:::{prf:theorem} $\sigma$-Dedekind complete projective Banach lattices
:label: thm-sigma-complete-projective

For a $\sigma$-Dedekind complete Banach lattice $X$ the following are equivalent.

1. $X$ is $\infty$-projective.
1. $X$ is lattice isomorphic to the $\ell^1$-sum of a countable family of finite-dimensional Banach lattices.
1. $d(X)<\infty$, that is, $X$ is $1^+$-projective for an equivalent lattice norm.

If these conditions hold, then the norm of $X$ is order continuous, $X$ is Dedekind complete, $\mathrm{At}(X)$ is countable,
$X=X_{\mathrm{at}}$, and $d(X)$ is the infimum of the admissible factors of $X$.
:::

:::{prf:proof}
The space $\{0\}$ is $1^+$-projective, it is the $\ell^1$-sum of the empty family, $d(\{0\})=1$, and every $\lambda\geq1$ is an admissible
factor of it. So let $X\neq\{0\}$.

Suppose that (1) holds. By {prf:ref}`prop-free-quotient-open-ball`(3) there are a set $\Gamma$ and a lattice isomorphism of $X$ onto a
closed vector sublattice of $\mathrm{FBL}(\Gamma)$. A closed vector sublattice of $X$ that is lattice isomorphic to $\ell^\infty$ would be
mapped onto such a sublattice of $\mathrm{FBL}(\Gamma)$, and there is none ({prf:ref}`prop-free-no-ell-infinity`). By
{prf:ref}`thm-order-continuity-ell-infinity` the norm of $X$ is order continuous, and then $X$ is Dedekind complete by
{prf:ref}`thm-order-continuous-norm`. The characters of $X$ separate its points by {prf:ref}`prop-free-projective`(3), so
$X=X_{\mathrm{at}}$ by {prf:ref}`thm-separating-characters-atomic`(2). The elements of $A=\mathrm{At}(X)$ are pairwise disjoint
({prf:ref}`prop-closed-span-atoms`(1)), so $A$ is countable by {prf:ref}`prop-projective-disjoint-families`. So $X\neq\{0\}$ is a Banach
lattice whose atoms of norm $1$ form a countable set that spans a dense subspace. By {prf:ref}`thm-atomic-norms-windows`(3) there is a
normalised absolute norm $N$ on $c_{00}(A)$ such that $X$ is isometrically lattice isomorphic to the absolute sum $\bigl(\bigoplus_{a\in
A}\mathbb{R}\bigr)_N$, and by part (1) of that theorem $X$ is lattice isomorphic to the $\ell^1$-sum of a countable family of
finite-dimensional Banach lattices. This is (2). The space $\mathbb{R}$ is separable and $1^+$-projective
({prf:ref}`cor-finite-dimensional-projective`), and its positive dual constant is $1$ ({prf:ref}`prop-positive-dual-constant-sums`(1)). By
{prf:ref}`cor-distortion-cover-constant`, applied to the family of the copies of $\mathbb{R}$ indexed by $A$, the number $d(X)$ is the
infimum of the admissible factors of $X$.

Suppose that (2) holds, and let $U$ be a lattice isomorphism of $X$ onto the $\ell^1$-sum $Y$ of a countable family of finite-dimensional
Banach lattices. The family is not empty, since $X\neq\{0\}$. Finite-dimensional Banach lattices are $1^+$-projective by
{prf:ref}`cor-finite-dimensional-projective`, and they are separable, so their cones have quasi-interior points
({prf:ref}`prop-principal-ideals`(4)). By {prf:ref}`thm-ell-one-sums`(1) the Banach lattice $Y$ is $1^+$-projective, and
$d(X)\leq\|U\|\,\|U^{-1}\|<\infty$ by {prf:ref}`prop-projective-distortion`(5). So (3) holds. By {prf:ref}`prop-projective-distortion`(2)
condition (3) implies (1).
:::

In (2) one cannot ask for an isometric lattice isomorphism. The Banach lattice $X$ of {prf:ref}`ex-overlap-norm` is $1^+$-projective and
lattice isomorphic to $\ell^1$, so it is Dedekind complete, but it is not isometrically lattice isomorphic to an $\ell^1$-sum of
finite-dimensional Banach lattices. If the conditions of the theorem hold and $X\neq\{0\}$, then $X$ is the completion of
$c_{00}(\mathrm{At}(X))$ for the norm $N(s)=\bigl\|\sum_as_aa\bigr\|$. So the admissible factors of $X$ can be determined with the criterion
of {prf:ref}`thm-cover-criterion`, and {prf:ref}`cor-cover-constant` contains a formula for $d(X)$. A Banach lattice that is not
$\sigma$-Dedekind complete can be $1^+$-projective without being atomic, for example $C([0,1])$.

(sec-projective-ideals)=
## Projective ideals

:::{prf:proposition} Closed ideals that are $\infty$-projective
:label: prop-projective-ideal

Let $K$ be a closed ideal of a Banach lattice $X$.

1. If $K$ is $\infty$-projective, then $K$ is a projection band of $X$.
1. Let $X$ be $\infty$-projective. Then $K$ is $\infty$-projective if and only if it is a projection band of $X$. In this case every
   admissible factor of $X$ is an admissible factor of $K$, and $d(K)\leq d(X)$.
:::

:::{prf:proof}
(1) We may assume that $K\neq\{0\}$. Let $q\colon\mathrm{FBL}(\Gamma)\to K$ and $S\colon K\to\mathrm{FBL}(\Gamma)$ be lattice homomorphisms
with $qS=\mathrm{id}_K$, which exist by {prf:ref}`prop-free-quotient-open-ball`. Let $\mathcal{A}$ be a nonempty upward directed set of
positive elements of $K$ whose norms are bounded. Then $S(\mathcal{A})$ has the same properties in $\mathrm{FBL}(\Gamma)$. By the strong
Nakano property of $\mathrm{FBL}(\Gamma)$ ({prf:ref}`cor-free-strong-nakano`) it has an upper bound $b\in\mathrm{FBL}(\Gamma)$. For
$x\in\mathcal{A}$ we have $x=qSx\leq qb$. So $\mathcal{A}$ has the upper bound $qb$, which is an element of $K$.

Let $x\in X_+$. The set $D=\{y\in K:0\leq y\leq x\}$ contains $0$. It is upward directed, because it contains $y\vee y'$ with $y$ and $y'$,
and the norms of its elements are at most $\|x\|$. So it has an upper bound $v\in K$. The element $y=x\wedge v$ satisfies $0\leq y\leq v$,
hence $y\in K$ and $y\in D$, and every $y'\in D$ satisfies $y'\leq x\wedge v=y$. So $y$ is the greatest element of $D$. Let $z\in K$ and
$w=(x-y)\wedge|z|$. Then $0\leq w\leq|z|$, so $w\in K$, and $0\leq y+w\leq x$, so $y+w\in D$. Therefore $y+w\leq y$, and $w=0$. This shows
that $x-y\in K^\perp$. Hence $X_+\subseteq K+K^\perp$, so $X=K+K^\perp$, and $K$ is a projection band by
{prf:ref}`prop-order-dense-ideals`(5).

(2) If $K$ is a projection band, then every admissible factor of $X$ is an admissible factor of $K$, and $d(K)\leq d(X)$
({prf:ref}`prop-projective-distortion`(3)). In particular $K$ is $\infty$-projective. The converse is (1).
:::

In (1) nothing is assumed about $X$. For example, a closed ideal that is lattice isomorphic to $\ell^1$ is a projection band in every Banach
lattice.

(sec-ideal-approximate-lifting)=
## Approximate lifting on ideals

By {prf:ref}`prop-projective-ideal` a closed ideal of a projective Banach lattice is not $\infty$-projective unless it is a projection band.
But lifts with an arbitrarily small error on a given finite set always exist, with the same bound for the norms as for the whole lattice.

:::{prf:definition} Approximate lifting
:label: def-approximate-lifting

Let $1\leq\lambda<\infty$. A Banach lattice $X$ has the *approximate lifting property with bound* $\lambda$ if for every lattice quotient
map $q\colon E\to F$, every contractive lattice homomorphism $T\colon X\to F$, all $x_1,\dots,x_m\in X$, and every $\varepsilon>0$ there is
a lattice homomorphism $L\colon X\to E$ with $\|L\|\leq\lambda$ and $\|qLx_i-Tx_i\|<\varepsilon$ for $i=1,\dots,m$.
:::

A $\lambda$-projective Banach lattice has this property with bound $\lambda$. If $X$ has the property with every bound $\mu>\lambda$, then
also with bound $\lambda$. To see this, let $c=1+\max_i\|x_i\|$, and choose $\mu>\lambda$ with $(\mu-\lambda)c\leq\varepsilon/2$ and then
$L$ with $\|L\|\leq\mu$ and errors less than $\varepsilon/2$. Then $L'=(\lambda/\mu)L$ satisfies $\|L'\|\leq\lambda$ and

$$
 \|qL'x_i-Tx_i\|\leq\|qLx_i-Tx_i\|+\Bigl(1-\frac{\lambda}{\mu}\Bigr)\mu\|x_i\|<\varepsilon .
$$

So a $1^+$-projective Banach lattice has the approximate lifting property with bound $1$, although the factor $1$ is not admissible for it
unless it is $\{0\}$ ({prf:ref}`prop-factor-one`).

:::{prf:proposition} Approximate lifting on closed ideals
:label: prop-approximate-lifting-ideal

If a Banach lattice $X$ has the approximate lifting property with bound $\lambda$, then every closed ideal of $X$ has it with the same
bound.
:::

:::{prf:proof}
Let $K$ be a closed ideal of $X$. We may assume that $K\neq\{0\}$. Let $p\colon E\to Y$ be a lattice quotient map, $T\colon K\to Y$ a
contractive lattice homomorphism, $x_1,\dots,x_m\in K$, and $\varepsilon>0$. Put $\eta=\varepsilon/6$. Let $\Gamma$ be the open unit ball of
$X$ and $q\colon\mathrm{FBL}(\Gamma)\to X$ the lattice quotient map with $qd_a=a$ ({prf:ref}`prop-free-quotient-open-ball`). For
$D\subseteq\Gamma$ let $P_D$ be the contractive lattice homomorphism of $\mathrm{FBL}(\Gamma)$ into itself with $P_Dd_a=d_a$ for $a\in D$
and $P_Dd_a=0$ for $a\in\Gamma\setminus D$ ({prf:ref}`prop-free-lattice-truncations`).

*Exact preimages with finitely many generators.* The hypothesis on $X$, applied to $q$ and the identity map of $X$, gives a lattice
homomorphism $S\colon X\to\mathrm{FBL}(\Gamma)$ with $\|S\|\leq\lambda$ and $\|qSx_i-x_i\|<\eta$ for all $i$. By
{prf:ref}`prop-free-lattice-truncations`(3) there is a finite set $D_0\subseteq\Gamma$ such that the elements $g_i=P_{D_0}Sx_i$ satisfy
$\|g_i-Sx_i\|\leq\eta$. Let $r_i=qg_i-x_i$. Then $\|r_i\|\leq\|q(g_i-Sx_i)\|+\|qSx_i-x_i\|<2\eta$. If $r_i\neq0$, let

$$
 a_i=\frac{r_i}{2\|r_i\|}\in\Gamma,\qquad h_i=g_i-2\|r_i\|\,d_{a_i},
$$

and let $h_i=g_i$ if $r_i=0$. Then $qh_i=qg_i-r_i=x_i$ and $\|h_i-Sx_i\|<4\eta+\eta=5\eta$. Let $D\subseteq\Gamma$ be a finite nonempty set
that contains $D_0$ and all $a_i$. Then $P_Dh_i=h_i$.

*Cutting off the kernel.* The range $G$ of $P_D$ is a closed vector sublattice of $\mathrm{FBL}(\Gamma)$. It is separable, because it is
isometrically lattice isomorphic to $\mathrm{FBL}(D)$. The set $J=\{g\in G:qg\in K\}$ is a closed linear subspace of $G$. It is an ideal of
$G$, because $|g'|\leq|g|$ with $g\in J$ and $g'\in G$ implies $|qg'|=q|g'|\leq q|g|=|qg|$. It contains $h_1,\dots,h_m$. Let $M_n\colon G\to
G$, $n\in\mathbb{N}$, be lattice homomorphisms as in {prf:ref}`lem-ideal-cutoffs` for the ideal $J$, and choose $n$ with $\|M_nh_i\|<\eta$
for all $i$. Let $A=\mathrm{id}_G-M_n$. Then $A$ maps $G$ into $J$, and $0\leq Ax\leq x$ for $x\in G_+$. If $x\wedge y=0$ in $G$, then
$0\leq Ax\wedge Ay\leq x\wedge y=0$. So $A$ is a lattice homomorphism ({prf:ref}`prop-lattice-homomorphisms`), and $|Ag|=A|g|\leq|g|$ for
$g\in G$. Now let

$$
 V\colon K\to G,\quad Vx=P_DSx,\qquad\text{and}\qquad W\colon G\to K,\quad Wg=qAg .
$$

These are lattice homomorphisms with $\|V\|\leq\lambda$ and $\|W\|\leq1$. For $a\in D$ we have $|Wd_a|=qA|d_a|\leq q|d_a|=|a|$, so
$\|Wd_a\|\leq\|a\|<1$. Since $Wh_i=q(h_i-M_nh_i)=x_i-qM_nh_i$ and $Vx_i-h_i=P_D(Sx_i-h_i)$, we have

$$
 \|WVx_i-x_i\|\leq\|W(Vx_i-h_i)\|+\|Wh_i-x_i\|<5\eta+\eta=6\eta\qquad(i=1,\dots,m).
$$

*The lift.* For $a\in D$ we have $\|TWd_a\|<1$, so there is $e_a\in E$ with $\|e_a\|<1$ and $pe_a=TWd_a$. Since $G$ is isometrically lattice
isomorphic to $\mathrm{FBL}(D)$ by a map that preserves the free generators, there is a contractive lattice homomorphism $R\colon G\to E$
with $Rd_a=e_a$ for all $a\in D$. The lattice homomorphisms $pR$ and $TW$ agree on the free generators, so $pR=TW$. Let $L=RV\colon K\to E$.
Then $\|L\|\leq\lambda$, and

$$
 \|pLx_i-Tx_i\|=\|TWVx_i-Tx_i\|\leq\|WVx_i-x_i\|<6\eta=\varepsilon\qquad(i=1,\dots,m).
$$
:::

A Banach lattice $K$ is $\ell$-closed if for every lattice quotient map $q\colon E\to F$ with $E$ separable the $1^+$-liftable maps form a
closed set in the set of all contractive lattice homomorphisms $K\to F$, with the topology of pointwise convergence in the norm of $F$
({prf:ref}`def-semiprojective-banach-lattice`). For ideals this property is as strong as projectivity.

:::{prf:corollary} $\ell$-closed ideals
:label: cor-ell-closed-ideals

Let $K$ be a closed ideal of a Banach lattice $X$.

1. If $X$ is $\lambda$-projective and $K$ is $\ell$-closed, then every $\mu>\lambda$ is an admissible factor of $K$ for separable Banach
   lattices.
1. If $X$ is $\infty$-projective and $K$ is separable and $\ell$-closed, then $K$ is a projection band of $X$.
1. Let $X$ be $1^+$-projective. Then $K$ is $\ell$-closed if and only if it is semiprojective. If $K$ is separable, then each of the
   following conditions is equivalent to this: $K$ is a projection band of $X$; $K$ is $\infty$-projective; $K$ is $1^+$-projective.
:::

:::{prf:proof}
(1) The Banach lattice $X$ has the approximate lifting property with bound $\lambda$, so $K$ has it as well
({prf:ref}`prop-approximate-lifting-ideal`). Let $\mu>\lambda$, let $q\colon E\to F$ be a lattice quotient map with $E$ separable, and let
$T\colon K\to F$ be a lattice homomorphism. We may assume that $\|T\|=1$, since for $T=0$ there is the lift $0$, and otherwise $T$ can be
replaced by $\|T\|^{-1}T$. For every finite set of elements $x_1,\dots,x_m$ of $K$ and every $\varepsilon>0$ there is a lattice homomorphism
$L\colon K\to E$ with $\|L\|\leq\lambda$ and $\|qLx_i-Tx_i\|<\varepsilon$ for all $i$. Then $\lambda^{-1}qL$ is a contractive lattice
homomorphism with the contractive lift $\lambda^{-1}L$, so it is $1^+$-liftable, and $\|\lambda^{-1}qLx_i-\lambda^{-1}Tx_i\|<\varepsilon$
for all $i$. Hence $\lambda^{-1}T$ belongs to the closure of the set of the $1^+$-liftable maps along $q$. Since $K$ is $\ell$-closed,
$\lambda^{-1}T$ is $1^+$-liftable. So there is a lattice homomorphism $S\colon K\to E$ with $qS=\lambda^{-1}T$ and $\|S\|\leq\mu/\lambda$.
The map $\lambda S$ is a lift of $T$ with $\|\lambda S\|\leq\mu$.

(2) By (1) the Banach lattice $K$ is $\mu$-projective for separable Banach lattices, for some $\mu$. Since $K$ is separable, it is
$\mu$-projective ({prf:ref}`lem-separable-quotient`(3)), and it is a projection band by {prf:ref}`prop-projective-ideal`(1).

(3) Every $\lambda>1$ is an admissible factor of $X$. If $K$ is $\ell$-closed, then by (1) it is $1^+$-projective for separable Banach
lattices, and this means that $K$ is semiprojective ({prf:ref}`thm-semiprojective-characterisation`). By the same theorem every
semiprojective Banach lattice is $\ell$-closed. Let $K$ be separable. By {prf:ref}`prop-projective-ideal`(2) the ideal $K$ is
$\infty$-projective if and only if it is a projection band, and then every $\lambda>1$ is an admissible factor of $K$, so $K$ is
$1^+$-projective. By {prf:ref}`lem-separable-quotient`(3) and {prf:ref}`thm-semiprojective-characterisation` the separable Banach lattice
$K$ is $1^+$-projective if and only if it is semiprojective.
:::

:::{prf:example} Ideals of spaces of continuous functions
:label: ex-projective-ideals-continuous-functions

Let $K$ be a non-empty compact Hausdorff space, $Z$ a closed subset of $K$, and $J_Z=\{f\in C(K):f=0\text{ on }Z\}$.

1. The closed ideal $J_Z$ is a projection band of $C(K)$ if and only if $Z$ is open. If $Z$ is open, then multiplication by the function
   that is $1$ on $K\setminus Z$ and $0$ on $Z$ is a linear map that satisfies the conditions of {prf:ref}`lem-band-projections`(1), and its
   range is $J_Z$. Conversely, let $P$ be the band projection onto $J_Z$, and let $u=P1$. Then $u\wedge(1-u)=0$, so $u$ takes only the
   values $0$ and $1$, and $U=\{u=1\}$ is open and closed. Since $u\in J_Z$, we have $U\cap Z=\emptyset$. If $t\in K\setminus Z$, then by
   {prf:ref}`thm-compact-normal` and {prf:ref}`thm-urysohn-lemma` there is $f\in J_Z$ with $0\leq f\leq1$ and $f(t)=1$. Then $f=Pf\leq
   P1=u$, so $t\in U$. Hence $Z=K\setminus U$ is open.
1. Let $K$ be an absolute neighbourhood retract. By {prf:ref}`thm-projective-continuous-functions` the space $C(K)$ is $1^+$-projective. So
   by {prf:ref}`prop-projective-ideal` the ideal $J_Z$ is $\infty$-projective if and only if $Z$ is open, and in this case it is
   $1^+$-projective. For every closed set $Z$ the ideal $J_Z$ has the approximate lifting property with bound $1$, by
   {prf:ref}`prop-approximate-lifting-ideal`.
1. Let $K=[0,1]$ and $Z=\{0\}$. The interval is an absolute neighbourhood retract by {prf:ref}`lem-cube-retract`, where the set $\Gamma$ has
   one element and both maps are the identity. The ideal $J_{\{0\}}=\{f\in C([0,1]):f(0)=0\}$, which is also written $C_0((0,1])$, has the
   approximate lifting property with bound $1$, but it is not $\infty$-projective, because $\{0\}$ is not open in $[0,1]$. It is separable,
   as a subspace of the separable space $C([0,1])$ ({prf:ref}`prop-separability-classical`). So by {prf:ref}`cor-ell-closed-ideals`(3) it is
   not $\ell$-closed and not semiprojective.
:::

(sec-compact-band-projections)=
## Compactness of the set of band projections

In this section the set $\mathfrak{B}(X)$ of the band projections of a Banach lattice $X$ has the topology of pointwise convergence in the
norm of $X$. This is the coarsest topology for which the maps $P\mapsto Px$, $x\in X$, are continuous from $\mathfrak{B}(X)$ into $X$ with
the norm topology. A net $(P_i)$ converges to $P$ if and only if $\|P_ix-Px\|\to0$ for every $x\in X$. It suffices that this holds for $x\in
X_+$. Band projections are contractive, because $|Px|\leq P|x|\leq|x|$.

:::{prf:theorem} Decomposition into indecomposable bands
:label: thm-band-projections-compact

Let $X$ be a Banach lattice that is lattice isomorphic to a closed vector sublattice of $\mathrm{FBL}(\Gamma)$ for some set $\Gamma$. By
{prf:ref}`prop-free-quotient-open-ball`(3) this is the case if $X$ is $\infty$-projective. Let $\mathfrak{B}(X)$ be the Boolean algebra of
the band projections of $X$ with the topology of pointwise convergence in the norm of $X$, and let $\mathcal{A}$ be the set of its atoms,
which are the band projections onto the indecomposable projection bands of $X$.

1. $\mathfrak{B}(X)$ is a compact Hausdorff space, and the maps $(P,Q)\mapsto PQ$, $(P,Q)\mapsto P+Q-PQ$, and $P\mapsto1-P$ are continuous.
1. The Boolean algebra $\mathfrak{B}(X)$ is complete. For every $\mathcal{D}\subseteq\mathfrak{B}(X)$ the suprema of the finite subsets of
   $\mathcal{D}$, which form a net indexed by these subsets, converge to $\sup\mathcal{D}$.
1. The Boolean algebra $\mathfrak{B}(X)$ is atomic, and $\mathcal{A}$ is countable. For every $\mathcal{S}\subseteq\mathcal{A}$ and $x\in X$
   the family $(Px)_{P\in\mathcal{S}}$ is summable, and

   $$
    (\sup\mathcal{S})x=\sum_{P\in\mathcal{S}}Px .
   $$ (eq-indecomposable-sum)

   The map $\mathcal{S}\mapsto\sup\mathcal{S}$ is an order isomorphism of the set of all subsets of $\mathcal{A}$, ordered by inclusion,
   onto $\mathfrak{B}(X)$. It is a homeomorphism if the set of the subsets is identified with the product space $\{0,1\}^{\mathcal{A}}$. In
   particular

   $$
    x=\sum_{P\in\mathcal{A}}Px\qquad(x\in X).
   $$
:::

:::{prf:proof}
For $X=\{0\}$ we have $\mathfrak{B}(X)=\{0\}$ and $\mathcal{A}=\emptyset$, and all assertions are true. Let $X\neq\{0\}$.

(1) If $x\in X$ and $Px\neq Qx$, then $P$ and $Q$ have disjoint neighbourhoods, so $\mathfrak{B}(X)$ is a Hausdorff space. For $x\in X_+$
let $\mathcal{F}(x)$ be the set of the fragments of $x$, that is, of the $y\in X$ with $0\leq y\leq x$ and $y\wedge(x-y)=0$. It is compact
in the norm topology by {prf:ref}`cor-free-fragments-compact`, so the product $\Phi=\prod_{x\in X_+}\mathcal{F}(x)$ is compact by
{prf:ref}`thm-tychonoff`. By {prf:ref}`lem-band-projections`(1) the map $P\mapsto(Px)_{x\in X_+}$ maps $\mathfrak{B}(X)$ into $\Phi$. It is
injective and a homeomorphism onto its image. We show that the image is closed. Let $(P_i)$ be a net in $\mathfrak{B}(X)$ such that $(P_ix)$
converges to an element $Sx$ of $\mathcal{F}(x)$ for every $x\in X_+$. The map $S\colon X_+\to X_+$ is additive, so it extends to a positive
linear map $P\colon X\to X$ ({prf:ref}`lem-additive-extension`; $X$ is Archimedean by {prf:ref}`prop-lattice-norm`(2)), and $P_ix\to Px$ for
every $x\in X$. For $x\in X_+$ we have $0\leq Px\leq x$. Moreover $P_iPx\to P^2x$, and

$$
 \|P_iPx-P_ix\|=\|P_i(Px-P_ix)\|\leq\|Px-P_ix\|\to0 .
$$

Since $P_ix\to Px$, it follows that $P^2x=Px$. By {prf:ref}`lem-band-projections`(1) we have $P\in\mathfrak{B}(X)$. So the image of
$\mathfrak{B}(X)$ is closed in $\Phi$, and $\mathfrak{B}(X)$ is compact ({prf:ref}`prop-compact-sets`(2)).

If $P_i\to P$ and $Q_i\to Q$ in $\mathfrak{B}(X)$, then for $x\in X$

$$
\begin{aligned}
 \|P_iQ_ix-PQx\|&\leq\|P_i(Q_ix-Qx)\|+\|P_iQx-PQx\|\\
 &\leq\|Q_ix-Qx\|+\|P_iQx-PQx\|\to0 .
\end{aligned}
$$

So the product is continuous. The addition of $X$ is continuous, so the other two maps are continuous as well.

(2) For a finite set $F\subseteq\mathcal{D}$ let $Q_F$ be the supremum of $F$ in $\mathfrak{B}(X)$, with $Q_\emptyset=0$. Since
$\mathfrak{B}(X)$ is compact, the net $(Q_F)$ has a cluster point ({prf:ref}`prop-compact-cluster-points`(1)). Let $Q$ be a cluster point.
If $P\in\mathcal{D}$, then $PQ_F=P$ for every $F$ that contains $P$. The set of the $R\in\mathfrak{B}(X)$ with $PR=P$ is closed by (1), so
it contains $Q$, and $P\leq Q$. If $P'\in\mathfrak{B}(X)$ is an upper bound of $\mathcal{D}$, then $P'Q_F=Q_F$ for all $F$, and in the same
way $P'Q=Q$, that is, $Q\leq P'$. So $Q$ is the supremum of $\mathcal{D}$. It is the only cluster point of the net, so the net converges to
it by {prf:ref}`prop-compact-cluster-points`(2).

(3) Let $J$ be a lattice isomorphism of $X$ onto a closed vector sublattice of $\mathrm{FBL}(\Gamma)$.

*Characters and band projections.* Let $x\in X$ with $x\neq0$. There is $t\in\Delta_\Gamma$ with $(Jx)(t)\neq0$, and $y\mapsto(Jy)(t)$ is a
character of $X$ ({prf:ref}`prop-free-lattice-set`(5)). So the characters of $X$ separate its points. Let $\chi$ be a character of $X$ and
$P\in\mathfrak{B}(X)$. Then $\chi P=\chi$ or $\chi P=0$. This follows from {prf:ref}`prop-characters-ideals-quotients`(3) for the character
$\|\chi\|^{-1}\chi$.

*There is an atom below every nonzero element.* Let $P\in\mathfrak{B}(X)$ and $P\neq0$. Choose $x\in X$ with $Px\neq0$ and a character
$\chi$ of $X$ with $\chi(Px)\neq0$. Then $\chi P=\chi$. The set $\mathcal{E}=\{R\in\mathfrak{B}(X):\chi R=\chi\}$ contains $1$ and $P$ and
with two elements their product. It is closed, because $R\mapsto\chi(Ry)$ is continuous for every $y\in X$. By (2), applied to the set
$\{1-R:R\in\mathcal{E}\}$, the products of the finite nonempty subsets of $\mathcal{E}$ converge to the infimum $Q$ of $\mathcal{E}$. So
$Q\in\mathcal{E}$, that is, $\chi Q=\chi$. In particular $Q\neq0$, and $Q\leq P$. Let $R\in\mathfrak{B}(X)$ and $R\leq Q$. If $\chi R=\chi$,
then $R\in\mathcal{E}$, so $Q\leq R$, and $R=Q$. If $\chi R=0$, then the element $Q(1-R)=Q-R$ of $\mathfrak{B}(X)$ belongs to $\mathcal{E}$.
Hence $Q\leq Q(1-R)$, which means that $QQ(1-R)=Q$. So $R=QR=0$. Therefore $Q$ is an atom, and $\mathfrak{B}(X)$ is atomic.

*There are countably many atoms.* For $P\in\mathcal{A}$ choose $x_P\in P(X)$ with $x_P\neq0$. If $P,P'\in\mathcal{A}$ are different, then
$PP'=0$ ({prf:ref}`prop-boolean-atoms`(2)), and $x_P\perp x_{P'}$ by {prf:ref}`lem-band-projections`(2). So the elements $Jx_P$ of
$\mathrm{FBL}(\Gamma)$ are nonzero and pairwise disjoint, and $\mathcal{A}$ is countable by {prf:ref}`prop-free-disjoint-families`.

*Sums.* Let $\mathcal{S}\subseteq\mathcal{A}$. Since $PP'=0$ for different $P,P'\in\mathcal{S}$, the supremum of a finite set
$F\subseteq\mathcal{S}$ is $\sum_{P\in F}P$ ({prf:ref}`lem-band-projections`(3)). By (2) the finite sums $\sum_{P\in F}Px$ converge to
$(\sup\mathcal{S})x$ for every $x\in X$. This is {eq}`eq-indecomposable-sum`. If $P\in\mathcal{A}\setminus\mathcal{S}$, then
$P\sup\mathcal{S}=0$ by {eq}`eq-indecomposable-sum`, because $PP'=0$ for $P'\in\mathcal{S}$. So an atom $P$ satisfies $P\leq\sup\mathcal{S}$
if and only if $P\in\mathcal{S}$. Hence for $\mathcal{S},\mathcal{S}'\subseteq\mathcal{A}$ we have $\sup\mathcal{S}\leq\sup\mathcal{S}'$ if
and only if $\mathcal{S}\subseteq\mathcal{S}'$. By {prf:ref}`prop-boolean-atoms`(3) every $Q\in\mathfrak{B}(X)$ is the supremum of the set
of the atoms below $Q$. So $\mathcal{S}\mapsto\sup\mathcal{S}$ is an order isomorphism onto $\mathfrak{B}(X)$, and for
$\mathcal{S}=\mathcal{A}$ we obtain $\sup\mathcal{A}=1$ and the last formula.

*The topology.* Let $x\in X$ and $\varepsilon>0$. There is a finite set $F\subseteq\mathcal{A}$ with $\|x-\sum_{P\in F}Px\|\leq\varepsilon$.
For every $\mathcal{S}\subseteq\mathcal{A}$ the map $\sup\mathcal{S}$ is contractive, so $\|(\sup\mathcal{S})x-\sum_{P\in
F\cap\mathcal{S}}Px\|\leq\varepsilon$. If $\mathcal{S}$ and $\mathcal{S}'$ have the same intersection with $F$, then
$\|(\sup\mathcal{S})x-(\sup\mathcal{S}')x\|\leq2\varepsilon$. So $\mathcal{S}\mapsto\sup\mathcal{S}$ is continuous on
$\{0,1\}^{\mathcal{A}}$. It is a bijection of a compact space onto a Hausdorff space, and hence a homeomorphism
({prf:ref}`thm-compact-to-hausdorff`(2)).
:::

Without the hypothesis on $X$ the theorem fails. In $L^1([0,1])$ the multiplication by the indicator function of a measurable set $M$ is a
band projection $Q_M$. Let $P\neq0$ be a band projection and $f>0$ an element of its range. There is a measurable set $M$ such that $f$
vanishes almost everywhere neither on $M$ nor on its complement. Then $PQ_Mf=Q_Mf$ is not $0$ and not $f$, so $PQ_M$ is different from $0$
and $P$. Hence the Boolean algebra $\mathfrak{B}(L^1([0,1]))$ has no atoms.

(sec-character-path-components)=
## Path components of the character ball

For an $\infty$-projective Banach lattice the indecomposable bands can be found with the topology of the set $\mathcal{H}_X$ of the
characters of norm at most $1$. If $B$ is a projection band of $X$, then the set $U_B$ of the characters $\chi\in\mathcal{H}_X$ that do not
vanish on $B$ is open and closed in $\mathcal{H}_X$ ({prf:ref}`prop-characters-ideals-quotients`(3)). The path component of
$\chi\in\mathcal{H}_X$ contains all $s\chi$ with $0<s\leq1/\|\chi\|$.

:::{prf:theorem} Projection bands and path components
:label: thm-character-components

Let $X\neq\{0\}$ be an $\infty$-projective Banach lattice. For a projection band $B$ of $X$ let $U_B$ be the set of the
$\chi\in\mathcal{H}_X$ that do not vanish on $B$.

1. The path components of $\mathcal{H}_X$ are open, and there are only countably many.
1. The map $B\mapsto U_B$ is an order isomorphism, for the inclusion, of the Boolean algebra of the projection bands of $X$ onto the Boolean
   algebra of the unions of path components of $\mathcal{H}_X$. The projection band $B$ is the set of the $x\in X$ with $\chi(x)=0$ for all
   $\chi\in\mathcal{H}_X\setminus U_B$.
1. A projection band $B$ is indecomposable if and only if $U_B$ is a path component of $\mathcal{H}_X$.
1. A projection band $B$ has dimension $1$ if and only if there is $\chi\in\mathcal{H}_X$ with $U_B=\{s\chi:0<s\leq1/\|\chi\|\}$.
:::

:::{prf:proof}
Let $\lambda$ be an admissible factor of $X$, let $q\colon\mathrm{FBL}(\Gamma)\to X$ be the lattice quotient map over the open unit ball
$\Gamma$ of $X$, and let $S\colon X\to\mathrm{FBL}(\Gamma)$ be a lattice homomorphism with $qS=\mathrm{id}_X$ and $\|S\|\leq\lambda$
({prf:ref}`prop-free-quotient-open-ball`).

*A continuous family of lattice homomorphisms.* For $t\in\Delta_\Gamma$ let

$$
 \psi_t(x)=(Sx)(t)\qquad(x\in X).
$$

By {prf:ref}`prop-free-lattice-set`, (3) and (5), $\psi_t\colon X\to\mathbb{R}$ is a lattice homomorphism with $\|\psi_t\|\leq\lambda$, the
function $t\mapsto\psi_t(x)$ is continuous on $\Delta_\Gamma$ for every $x\in X$, and $\psi_{st}=s\psi_t$ for $0\leq s\leq1$. The set

$$
 O=\{t\in\Delta_\Gamma:\psi_t\neq0\}
$$

is therefore open in $\Delta_\Gamma$, and $\varphi(t)=\lambda^{-1}\psi_t$ defines a continuous map $\varphi\colon O\to\mathcal{H}_X$. For
$\chi\in\mathcal{H}_X$ let $j\chi=(\chi(a))_{a\in\Gamma}$. This is a point of $\Delta_\Gamma$, and $j\colon\mathcal{H}_X\to\Delta_\Gamma$ is
continuous. The lattice homomorphisms $\chi q$ and $f\mapsto f(j\chi)$ of $\mathrm{FBL}(\Gamma)$ into $\mathbb{R}$ agree on the free
generators, since $\chi(qd_a)=\chi(a)=d_a(j\chi)$. So they are equal, that is,

$$
 \chi(qf)=f(j\chi)\qquad(f\in\mathrm{FBL}(\Gamma),\ \chi\in\mathcal{H}_X).
$$ (eq-character-evaluation)

For $f=Sx$ we obtain $\psi_{j\chi}=\chi$. Hence $j\chi\in O$ and $\varphi(j\chi)=\lambda^{-1}\chi$.

(1) Let $\chi\in\mathcal{H}_X$. Since $O$ is open, there is a convex neighbourhood $C$ of $j\chi$ in $\Delta_\Gamma$ with $C\subseteq O$,
namely a product of intervals. The set $j^{-1}(C)$ is a neighbourhood of $\chi$. Let $\chi'\in j^{-1}(C)$. The segment from $j\chi$ to
$j\chi'$ lies in $C$, and $\varphi$ maps it to a path in $\mathcal{H}_X$ from $\lambda^{-1}\chi$ to $\lambda^{-1}\chi'$. The paths $s\mapsto
s\chi$ and $s\mapsto s\chi'$ for $\lambda^{-1}\leq s\leq1$ lie in $\mathcal{H}_X$ as well. So $\chi'$ belongs to the path component of
$\chi$. This shows that every path component is a neighbourhood of each of its points, so it is open. The countability follows from (2) and
(3), because $X$ has only countably many indecomposable projection bands ({prf:ref}`thm-band-projections-compact`).

(2) Let $B$ be a projection band of $X$ with band projection $P$. By {prf:ref}`prop-characters-ideals-quotients`(3) we have

$$
 \chi(Px)=1_{U_B}(\chi)\,\chi(x)\qquad(\chi\in\mathcal{H}_X,\ x\in X),
$$ (eq-character-band-projection)

where $1_{U_B}$ is the indicator function of $U_B$, and $U_B$ is open and closed in $\mathcal{H}_X$. A path component is connected
({prf:ref}`prop-path-connected-spaces`(1)), so it is contained in $U_B$ if it meets $U_B$ ({prf:ref}`prop-connected-subsets`(3)). Hence
$U_B$ is a union of path components. The characters of $X$ separate its points ({prf:ref}`prop-free-projective`(3)), and every character is
a positive multiple of an element of $\mathcal{H}_X$. So $x\in B$, that is, $Px=x$, if and only if $\chi(Px)=\chi(x)$ for all
$\chi\in\mathcal{H}_X$, and by {eq}`eq-character-band-projection` this means that $\chi(x)=0$ for all $\chi\in\mathcal{H}_X\setminus U_B$.
This is the second assertion of (2). It shows that $U_B\subseteq U_{B'}$ implies $B\subseteq B'$ for projection bands $B$ and $B'$. The
converse implication is contained in the definition. So $B\mapsto U_B$ is an order isomorphism onto its image.

It remains to show that every union $U$ of path components of $\mathcal{H}_X$ has the form $U_B$. By (1) the set $U$ is open, and so is its
complement, which is also a union of path components. If $\chi\in\mathcal{H}_X$, $s>0$, and $s\chi\in\mathcal{H}_X$, then $s\chi\in U$ if
and only if $\chi\in U$, because $\chi$ and $s\chi$ are joined by the path of the multiples of $\chi$ between them. For $x\in X_+$ let
$g_x\colon\Delta_\Gamma\to\mathbb{R}$ be the function

$$
 g_x(t)=\begin{cases}(Sx)(t)&\text{if }t\in O\text{ and }\varphi(t)\in U,\\ 0&\text{otherwise.}\end{cases}
$$

We have $Sx\geq0$ and $g_x(t)\in\{0,(Sx)(t)\}$ for all $t$. The function $g_x$ is continuous. Indeed, $O$ is the union of the disjoint open
sets $\varphi^{-1}(U)$ and $\varphi^{-1}(\mathcal{H}_X\setminus U)$, on which $g_x$ is equal to $Sx$ and to $0$. At a point
$t_0\in\Delta_\Gamma\setminus O$ we have $(Sx)(t_0)=\psi_{t_0}(x)=0$, and $0\leq g_x\leq Sx$ shows that $g_x(t)\to0=g_x(t_0)$ for $t\to
t_0$. The function $g_x$ is positively homogeneous: for $0<s\leq1$ the points $t$ and $st$ both belong to $O$ or both do not, and in the
first case $\varphi(st)=s\varphi(t)$ belongs to $U$ if and only if $\varphi(t)$ does; and $g_x(0)=0$, since $\psi_0=0$. By
{prf:ref}`lem-free-fragments` we have $g_x\in\mathrm{FBL}(\Gamma)$.

The map $x\mapsto qg_x$ from $X_+$ into $X_+$ is additive, because $S$ and $q$ are linear. So it extends to a positive linear map $P\colon
X\to X$ ({prf:ref}`lem-additive-extension`; $X$ is Archimedean by {prf:ref}`prop-lattice-norm`(2)). For $x\in X_+$ we have $0\leq g_x\leq
Sx$, hence $0\leq Px\leq qSx=x$. For $\chi\in\mathcal{H}_X$ the point $j\chi$ belongs to $O$, and $\varphi(j\chi)=\lambda^{-1}\chi$ belongs
to $U$ if and only if $\chi\in U$. So {eq}`eq-character-evaluation` gives

$$
 \chi(Px)=g_x(j\chi)=1_U(\chi)\,(Sx)(j\chi)=1_U(\chi)\,\chi(x)\qquad(x\in X_+),
$$

and this formula holds for all $x\in X$ by linearity. Applied twice, it gives $\chi(P^2x)=\chi(Px)$ for all $\chi\in\mathcal{H}_X$, so
$P^2=P$. By {prf:ref}`lem-band-projections`(1) the map $P$ is the band projection onto a projection band $B$. If $\chi\in U$, then $\chi
P=\chi\neq0$, so $\chi$ does not vanish on $B$; if $\chi\in\mathcal{H}_X\setminus U$, then $\chi P=0$, so $\chi$ vanishes on $B$. Hence
$U_B=U$.

(3) By {prf:ref}`def-indecomposable-band` the indecomposable projection bands correspond to the atoms of the Boolean algebra
$\mathfrak{B}(X)$, that is, to the minimal elements among the nonzero projection bands. By (2) the sets $U_B$ for these $B$ are the minimal
elements among the nonempty unions of path components, and these are the path components.

(4) Let $B$ have dimension $1$. There is $b\in B$ with $b\neq0$. Then $a=|b|$ is a nonzero positive element of $B$, and $B=\mathbb{R}a$. If
$0\leq y\leq a$, then $y\in B$, so $y$ is a multiple of $a$. Hence $a$ is an atom of $X$. Let $c_a$ be its coefficient functional. A
character $\chi$ of $X$ does not vanish on $B$ if and only if $\chi(a)\neq0$, and by {prf:ref}`prop-atom-coefficients`, (2) and (3), these
characters are the functionals $sc_a$ with $s>0$. So $U_B=\{sc_a:0<s\leq1/\|c_a\|\}$, which is the set in (4) for $\chi=\|c_a\|^{-1}c_a$.

Conversely, let $U_B=\{s\chi:0<s\leq1/\|\chi\|\}$ with $\chi\in\mathcal{H}_X$. Let $x\in B$ and $\chi(x)=0$. Every element of
$\mathcal{H}_X$ vanishes at $x$, since it is a multiple of $\chi$ or vanishes on $B$. So $x=0$. Therefore the restriction of $\chi$ to $B$
is injective, and it is not $0$, because $\chi\in U_B$. So $B$ has dimension $1$.
:::

By (1) the path components of $\mathcal{H}_X$ are open and closed, and so they are also the connected components of $\mathcal{H}_X$. By (2)
an element $x$ of an $\infty$-projective Banach lattice belongs to the indecomposable band of a path component $C$ if and only if all
characters in the other path components vanish at $x$.

:::{prf:example} Free Banach lattices and the spaces $C(K)$
:label: ex-components-free-lattices

1. Let $\Gamma$ be a set with at least two elements. The Banach lattice $\mathrm{FBL}(\Gamma)$ is indecomposable. To see this, let
   $\delta_t(f)=f(t)$ for $f\in\mathrm{FBL}(\Gamma)$. By {prf:ref}`prop-free-lattice-set`, (3) and (5), $t\mapsto\delta_t$ is a continuous
   bijection of $\Delta_\Gamma\setminus\{0\}$ onto $\mathcal{H}_{\mathrm{FBL}(\Gamma)}$. The space $\Delta_\Gamma\setminus\{0\}$ is
   path-connected. Let $s$ and $t$ be two of its points. If the segment from $s$ to $t$ does not contain $0$, it is a path between them.
   Otherwise $t$ is a multiple of $s$. Since $\Gamma$ has at least two elements, there is a point $u\in\Delta_\Gamma$ that is not a multiple
   of $s$, and the segments from $s$ to $u$ and from $u$ to $t$ do not contain $0$. So $\mathcal{H}_{\mathrm{FBL}(\Gamma)}$ is
   path-connected, and since $\mathrm{FBL}(\Gamma)$ is $1^+$-projective ({prf:ref}`prop-free-projective`(1)),
   {prf:ref}`thm-character-components`(3) applies. If $\Gamma$ has one element, then $\mathrm{FBL}(\Gamma)$ is isometrically lattice
   isomorphic to $\mathbb{R}^2$ with the maximum norm ({prf:ref}`prop-free-infinite-order-unit`(2)), and it is the sum of two bands of
   dimension $1$.
1. Let $K$ be a non-empty compact Hausdorff space that is an absolute neighbourhood retract. By
   {prf:ref}`thm-projective-continuous-functions` the space $C(K)$ is $1^+$-projective. For $t\in K$ let $\delta_t(f)=f(t)$. By
   {prf:ref}`ex-atoms-characters`(1) the map $(t,r)\mapsto r\delta_t$ is a homeomorphism of $K\times(0,1]$ onto $\mathcal{H}_{C(K)}$. The
   path components of $K\times(0,1]$ are the sets $V\times(0,1]$, where $V$ is a path component of $K$ ({prf:ref}`prop-path-components`(4)).
   So {prf:ref}`thm-character-components`(1) shows that the path components of $K$ are open, and since $K$ is compact, there are only
   finitely many. By part (2) of the theorem the projection bands of $C(K)$ are the ideals $\{f\in C(K):f=0\text{ on }K\setminus V\}$, where
   $V$ is a union of path components of $K$, and the indecomposable ones belong to the path components $V$.
:::

(sec-atomic-atomless-parts)=
## The atomic and the atomless part

:::{prf:corollary} Splitting off the atoms
:label: cor-atomic-atomless-splitting

Let $X$ be an $\infty$-projective Banach lattice, and let $Z=(X_{\mathrm{at}})^\perp$.

1. The set $\mathrm{At}(X)$ is countable, $X_{\mathrm{at}}$ is a projection band with the band projection
   $x\mapsto\sum_{a\in\mathrm{At}(X)}c_a(x)a$, and $Z$ is atomless. So $X$ is the direct sum of the disjoint bands $X_{\mathrm{at}}$ and
   $Z$. Every admissible factor of $X$ is an admissible factor of $X_{\mathrm{at}}$ and of $Z$.
1. $X_{\mathrm{at}}$ is lattice isomorphic to the $\ell^1$-sum of a countable family of finite-dimensional Banach lattices, and
   $d(X_{\mathrm{at}})$ is the infimum of the admissible factors of $X_{\mathrm{at}}$. So $d(X_{\mathrm{at}})\leq\lambda$ for every
   admissible factor $\lambda$ of $X$.
1. We have $d(Z)\leq d(X)$. If $X_+$ has a quasi-interior point, for example if $X$ is separable, and if $X_{\mathrm{at}}\neq\{0\}$ and
   $Z\neq\{0\}$, then for every admissible factor $\lambda$ of $X$

   $$
    d(X)\leq d(X_{\mathrm{at}})+d(Z)\leq\lambda+d(Z) .
   $$
1. The following are equivalent: $X$ is atomic; $X=X_{\mathrm{at}}$; the norm of $X$ is order continuous; $X$ is Dedekind complete; $X$ is
   $\sigma$-Dedekind complete; $X$ is lattice isomorphic to the $\ell^1$-sum of a countable family of finite-dimensional Banach lattices.
:::

:::{prf:proof}
(1) The elements of $\mathrm{At}(X)$ are pairwise disjoint ({prf:ref}`prop-closed-span-atoms`(1)), so $\mathrm{At}(X)$ is countable by
{prf:ref}`prop-projective-disjoint-families`. For $a\in\mathrm{At}(X)$ let $P_a$ be the band projection onto $\mathbb{R}a$, that is,
$P_ax=c_a(x)a$ ({prf:ref}`prop-atom-coefficients`(2)). For different $a,b\in\mathrm{At}(X)$ we have $c_a(b)=0$
({prf:ref}`prop-atom-coefficients`(4)), so $P_aP_b=0$. So the supremum of $\{P_a:a\in F\}$ in $\mathfrak{B}(X)$ is $\sum_{a\in F}P_a$ for
every finite set $F\subseteq\mathrm{At}(X)$. By {prf:ref}`thm-band-projections-compact`(2) the supremum $Q$ of all $P_a$ exists in
$\mathfrak{B}(X)$, and $Qx=\sum_{a\in\mathrm{At}(X)}c_a(x)a$ for all $x\in X$. So $Qx\in X_{\mathrm{at}}$ for all $x\in X$, and $Qx=x$ for
$x\in X_{\mathrm{at}}$ by {prf:ref}`prop-closed-span-atoms`(2). Hence $X_{\mathrm{at}}=Q(X)$ is a projection band with band projection $Q$,
and $X=X_{\mathrm{at}}+Z$. The band $Z$ is atomless by {prf:ref}`prop-closed-span-atoms`(4). It is a projection band as well, so the last
assertion follows from {prf:ref}`prop-projective-distortion`(3).

(2) By (1) the Banach lattice $X_{\mathrm{at}}$ is $\infty$-projective. Its norm is order continuous ({prf:ref}`prop-closed-span-atoms`(3)),
so it is Dedekind complete ({prf:ref}`thm-order-continuous-norm`). Hence {prf:ref}`thm-sigma-complete-projective` applies to it. By (1) the
admissible factors of $X$ are among those of $X_{\mathrm{at}}$.

(3) The inequality $d(Z)\leq d(X)$ is part of {prf:ref}`prop-projective-distortion`(3). To prove the other inequalities let
$A=X_{\mathrm{at}}$, and let $e$ be a quasi-interior point of $X_+$. If $X$ is separable, there is one by
{prf:ref}`prop-principal-ideals`(4). Let $Q$ be as in (1). Then $Qe$ is a quasi-interior point of $A_+$. Indeed, for $x\in A$ there are
$y_n\in X$ and $m_n\in\mathbb{N}$ with $|y_n|\leq m_ne$ and $y_n\to x$; then $|Qy_n|\leq Q|y_n|\leq m_nQe$ and $Qy_n\to Qx=x$. In the same
way $e-Qe$ is a quasi-interior point of $Z_+$. We may assume that $d(Z)<\infty$, and $d(A)<\infty$ by (2). Let $\alpha>d(A)$ and
$\beta>d(Z)$. There are equivalent lattice norms $N_A$ on $A$ and $N_Z$ on $Z$ such that $(A,N_A)$ and $(Z,N_Z)$ are $1^+$-projective and

$$
 \|u\|\leq N_A(u)\leq\alpha\|u\|\quad(u\in A),\qquad \|z\|\leq N_Z(z)\leq\beta\|z\|\quad(z\in Z).
$$

For the lower bounds with constant $1$ the norms are multiplied by positive numbers. This does not change the $1^+$-projectivity, because
$u\mapsto c^{-1}u$ is an isometric lattice isomorphism of $(A,N)$ onto $(A,cN)$ for $c>0$. Let $N(x)=N_A(Qx)+N_Z(x-Qx)$ for $x\in X$. This
is a lattice norm, since $|Qx|=Q|x|$ and $|x-Qx|=|x|-Q|x|$, and

$$
 \|x\|\leq\|Qx\|+\|x-Qx\|\leq N(x)\leq\alpha\|Qx\|+\beta\|x-Qx\|\leq(\alpha+\beta)\|x\| .
$$

The map $x\mapsto(Qx,x-Qx)$ is an isometric lattice isomorphism of $(X,N)$ onto the $\ell^1$-sum of $(A,N_A)$ and $(Z,N_Z)$. These two
Banach lattices are $1^+$-projective, and their cones have quasi-interior points, because equivalent norms have the same quasi-interior
points. By {prf:ref}`thm-ell-one-sums`(1) the Banach lattice $(X,N)$ is $1^+$-projective, so $d(X)\leq\alpha+\beta$. This proves the first
inequality in the display of (3), and the second one follows from (2).

(4) If $X$ is atomic, then $Z=\{0\}$ by {prf:ref}`prop-closed-span-atoms`(4), so $X=X_{\mathrm{at}}$ by (1). If $X=X_{\mathrm{at}}$, then
the norm of $X$ is order continuous by {prf:ref}`prop-closed-span-atoms`(3), and then $X$ is Dedekind complete by
{prf:ref}`thm-order-continuous-norm`. If $X$ is Dedekind complete, it is $\sigma$-Dedekind complete. In that case $X$ is lattice isomorphic
to a sum as in (4) by {prf:ref}`thm-sigma-complete-projective`. Finally let $X$ be lattice isomorphic to the $\ell^1$-sum $Y$ of a countable
family of finite-dimensional Banach lattices. Each summand that is not $\{0\}$ has a basis that consists of atoms
({prf:ref}`prop-finite-dimensional-absolute-norm`). The families in $Y$ with one nonzero coordinate that is an atom of its summand are atoms
of $Y$ ({prf:ref}`prop-atomless-continuous-functions`(2)). So the linear span of the atoms of $Y$ contains the families of finite support,
and it is dense in $Y$. By {prf:ref}`prop-order-continuous-atomic`(3) the Banach lattice $Y$ is atomic, and so is $X$, because a lattice
isomorphism maps atoms to atoms.
:::

If the cone of $X$ has a quasi-interior point, then by (3) the Banach lattice $X$ is $1^+$-projective for an equivalent lattice norm if and
only if its atomless part $Z$ is. In the case $X_{\mathrm{at}}=\{0\}$ this is trivial, and for $Z=\{0\}$ it is true by (2).

(sec-nonabsolute-sum)=
## A sum that is not absolute

In a $\sigma$-Dedekind complete $\infty$-projective Banach lattice the indecomposable bands are the lines spanned by the atoms, and by
{prf:ref}`thm-sigma-complete-projective` they can be grouped into finite-dimensional bands such that the norm is equivalent to the
$\ell^1$-norm of the norms of the components. In general the norm of the sum in {prf:ref}`thm-band-projections-compact` is not even
equivalent to a function of the norms of the components in the indecomposable bands. In the following example the norm of a sum of functions
also depends on the points at which these functions are large.

:::{prf:example} Bands that do not form an absolute sum
:label: ex-nonabsolute-bands

Let $L=[0,1]^{\mathbb{N}}$, let $h_k\in C(L)$ be the function $h_k(t)=t_k$ for $k\in\mathbb{N}$, and let $1$ denote the constant function.
Let $X_0$ be the vector lattice of the sequences $x=(x_i)_{i\in\mathbb{N}}$ in $C(L)$ with only finitely many nonzero members, with the
coordinatewise order. Let $\mathcal{T}$ be the set of the sequences $f=(f_i)_{i\in\mathbb{N}}$ in $C(L)^*$ with only finitely many nonzero
members such that $f_i\geq0$ and $\|f_i\|\leq1$ for all $i$ and

$$
 \sum_{i=1}^kf_i(h_k)\leq1\qquad\text{for all }k\in\mathbb{N}.
$$ (eq-nonabsolute-tests)

Let

$$
 N(x)=\sup_{f\in\mathcal{T}}\sum_{i=1}^\infty f_i(|x_i|)\qquad(x\in X_0).
$$

Then $N$ is a lattice norm on $X_0$ with $\max_i\|x_i\|\leq N(x)\leq\sum_i\|x_i\|$. Let $X$ be the completion of $X_0$ for $N$, and for
$i\in\mathbb{N}$ let $\iota_i\colon C(L)\to X$ map $u$ to the sequence with the $i$-th member $u$ and all other members $0$.

1. $X$ is a separable, atomless, $1^+$-projective Banach lattice, and the maps $\iota_i$ are isometric lattice homomorphisms.
1. The indecomposable projection bands of $X$ are the bands $B_i=\iota_i(C(L))$ with $i\in\mathbb{N}$.
1. Let $I\subseteq\mathbb{N}$, and let $X_I$ be the closed linear span of the union of the bands $B_i$ with $i\in I$. If $X_I$ is lattice
   isomorphic to an absolute sum $\bigl(\bigoplus_{\alpha\in\Lambda}Y_\alpha\bigr)_\rho$ of Banach lattices $Y_\alpha\neq\{0\}$, then
   $\Lambda$ is finite. So for infinite $I$ the Banach lattice $X_I$ is not lattice isomorphic to an absolute sum of the bands $B_i$, $i\in
   I$, and this remains true if these bands are first grouped into infinitely many bands.
:::

:::{prf:proof}
*The norm.* Let $x\in X_0$. For $f\in\mathcal{T}$ we have $\sum_if_i(|x_i|)\leq\sum_i\|x_i\|$. Let $j\in\mathbb{N}$. By
{prf:ref}`thm-dual-banach-lattice`(4) there is a positive functional $g\in C(L)^*$ with $\|g\|\leq1$ and $g(|x_j|)=\|x_j\|$. The sequence
with $f_j=g$ and $f_i=0$ for $i\neq j$ belongs to $\mathcal{T}$, because $0\leq h_k\leq1$. So $\|x_j\|\leq N(x)\leq\sum_i\|x_i\|$. Since the
functionals $f_i$ are positive, $|x|\leq|y|$ implies $N(x)\leq N(y)$, and $N(x+y)\leq N(x)+N(y)$. So $N$ is a lattice norm, and
$N(\iota_iu)=\|u\|$ for $u\in C(L)$. The completion $X$ is a Banach lattice that contains $X_0$ as a dense vector sublattice
({prf:ref}`lem-seminorm-completion`(1)), and the maps $\iota_i$ are lattice homomorphisms. We write $\|\cdot\|$ for the norm of $X$.

*The bands $B_i$.* The map of $X_0$ into itself that keeps the $i$-th member and replaces the other members by $0$ does not increase $N$. It
extends to a contractive linear map $P_i\colon X\to X$ with $P_i^2=P_i$. Every $x\in X_+$ is the limit of a sequence of elements of $X_0$,
and also of their positive parts. Since $X_+$ is closed ({prf:ref}`prop-lattice-norm`), we have $0\leq P_ix\leq x$ for $x\in X_+$. By
{prf:ref}`lem-band-projections`(1) the map $P_i$ is a band projection. Its range is the closure of $P_i(X_0)=\iota_i(C(L))$, which is
complete, so $P_i(X)=B_i$. For $i\neq l$ we have $P_iP_l=0$. For a finite set $F\subseteq\mathbb{N}$ let $P_F=\sum_{i\in F}P_i$. This is a
band projection, so it is contractive, and $P_Fx=x$ if $x\in X_0$ and $F$ contains all $i$ with $x_i\neq0$. By density

$$
 P_Fx\to x\qquad(x\in X)
$$ (eq-nonabsolute-partial-sums)

along the finite subsets $F$ of $\mathbb{N}$, ordered by inclusion.

(1) *Separability.* The lattice homomorphism of $\mathrm{FBL}(\{0\}\cup\mathbb{N})$ into $C(L)$ that maps $d_0$ to $1$ and $d_k$ to $h_k$
has dense range by {prf:ref}`lem-lattice-stone-weierstrass`, because the functions $h_k$ separate the points of $L$. The free Banach lattice
over a countable set is separable ({prf:ref}`prop-free-lattice-truncations`(5)), so $C(L)$ is separable. Hence $X_0$ and $X$ are separable.

*Atoms.* The space $L$ has no isolated point, so $C(L)$ is atomless ({prf:ref}`prop-atomless-continuous-functions`(1)). Suppose that $a$ is
an atom of $X$. By {eq}`eq-nonabsolute-partial-sums` there is $i$ with $P_ia\neq0$. Since $0\leq P_ia\leq a$, the element $P_ia$ is a
positive multiple of $a$. So $a\in B_i$, and $a$ is an atom of $B_i$ ({prf:ref}`prop-atoms-ideals-quotients`(1)). This is impossible,
because $B_i$ is lattice isomorphic to $C(L)$.

*Projectivity.* Let $(a_l)_{l\in\mathbb{N}}$ be a dense sequence in the open unit ball of $X$, let $E=\mathrm{FBL}(\mathbb{N})$, and let
$q\colon E\to X$ be the lattice homomorphism with $qd_l=a_l$ for all $l$. Let $\varepsilon>0$. We construct a lattice homomorphism $S\colon
X\to E$ with $qS=\mathrm{id}_X$ and $\|S\|\leq1+\varepsilon$. By {prf:ref}`prop-free-quotient-section` it follows that $X$ is
$(1+\varepsilon)$-projective, and since $\varepsilon$ is arbitrary, $X$ is $1^+$-projective.

The map $q$ is a lattice quotient map, and $E$ is separable. By {prf:ref}`lem-cube-retract`, applied to $K=L$ and $\Gamma=\mathbb{N}$ with
the identity maps, $C(L)$ is $1^+$-projective. So there are lattice homomorphisms $U_i\colon C(L)\to E$ with $qU_i=\iota_i$ and
$\|U_i\|\leq1+\varepsilon$ for $i\in\mathbb{N}$. For $i\neq l$ the ranges of $\iota_i$ and $\iota_l$ are disjoint. By
{prf:ref}`lem-disjoint-ranges` we may assume that the ranges of $U_i$ and $U_l$ are disjoint for $i\neq l$, with the same bound for the
norms.

For $k\in\mathbb{N}$ let $y_k=\sum_{i=1}^kU_ih_k\in E_+$. Then $qy_k=\sum_{i=1}^k\iota_ih_k$, and $\|qy_k\|=N(qy_k)\leq1$ by
{eq}`eq-nonabsolute-tests`. Let $M_n\colon E\to E$, $n\in\mathbb{N}$, be the contractive lattice homomorphisms of
{prf:ref}`cor-decreasing-cutoffs` for $q$. So $qM_n=q$, $0\leq M_nx\leq x$ for $x\in E_+$, and $\|M_ny_k\|\to\|qy_k\|$. For every $k$ choose
$n_k\in\mathbb{N}$ with

$$
 \|M_{n_k}y_k\|\leq1+\varepsilon .
$$ (eq-nonabsolute-cutoff)

Let $i\in\mathbb{N}$ and $w_i=U_i1$. Then $w_i\in E_+$, $\|w_i\|\leq1+\varepsilon$, and $w_i\neq0$, because $qw_i=\iota_i1\neq0$. For
$k\in\mathbb{N}$ let $c_{i,k}=M_{n_k}U_ih_k$ if $i\leq k$, and $c_{i,k}=U_ih_k$ if $i>k$. In both cases $0\leq c_{i,k}\leq U_ih_k\leq w_i$
and $qc_{i,k}=\iota_ih_k$. The principal ideal $E_{w_i}$ of $E$ with the norm $\|\cdot\|_{w_i}$ is an AM-space with unit $w_i$
({prf:ref}`prop-principal-ideals`(1)). By {prf:ref}`thm-kakutani-am` there are a compact Hausdorff space $L_i$ and an isometric lattice
isomorphism $\Phi_i$ of $C(L_i)$ onto $E_{w_i}$ with $\Phi_i1=w_i$. Let $\theta_{i,k}=\Phi_i^{-1}c_{i,k}$. These are continuous functions on
$L_i$ with $0\leq\theta_{i,k}\leq1$, so they are the coordinates of a continuous map $\theta_i\colon L_i\to L$. Let

$$
 V_i\colon C(L)\to E,\qquad V_iu=\Phi_i(u\circ\theta_i).
$$

This is a lattice homomorphism with $V_i1=w_i$ and $V_ih_k=c_{i,k}$ for all $k$, and

$$
 \|V_iu\|\leq\|w_i\|\,\|V_iu\|_{w_i}\leq(1+\varepsilon)\|u\|\qquad(u\in C(L)).
$$

The set of the $u\in C(L)$ with $qV_iu=\iota_iu$ is a closed vector sublattice of $C(L)$. It contains $1$ and all $h_k$, so it is equal to
$C(L)$ by {prf:ref}`lem-lattice-stone-weierstrass`. Hence $qV_i=\iota_i$. For $i\neq l$ we have $w_i\perp w_l$, and the ranges of $V_i$ and
$V_l$ are contained in $E_{w_i}$ and $E_{w_l}$, so they are disjoint.

Let $S_0\colon X_0\to E$, $S_0x=\sum_iV_ix_i$. Since the ranges of the maps $V_i$ are pairwise disjoint,
$|S_0x|=\sum_i|V_ix_i|=\sum_iV_i|x_i|=S_0|x|$. So $S_0$ is a lattice homomorphism ({prf:ref}`prop-lattice-homomorphisms`), and
$qS_0x=\sum_i\iota_ix_i=x$ for $x\in X_0$. We show that

$$
 \|S_0x\|\leq(1+\varepsilon)N(x)\qquad(x\in X_0).
$$ (eq-nonabsolute-section)

By {prf:ref}`thm-dual-banach-lattice`(4) there is a positive functional $g\in E^*$ with $\|g\|\leq1$ and $g(S_0|x|)=\|S_0|x|\,\|=\|S_0x\|$.
Let $F$ be the finite set of the $i$ with $x_i\neq0$, and let $f_i=(1+\varepsilon)^{-1}g\circ V_i$ for $i\in F$ and $f_i=0$ for
$i\in\mathbb{N}\setminus F$. Then $f_i\geq0$ and $\|f_i\|\leq1$. For $k\in\mathbb{N}$ we have

$$
 (1+\varepsilon)\sum_{i=1}^kf_i(h_k)\leq g\Bigl(\sum_{i=1}^kV_ih_k\Bigr)=g\Bigl(\sum_{i=1}^kM_{n_k}U_ih_k\Bigr)=g(M_{n_k}y_k)\leq1+\varepsilon
$$

by {eq}`eq-nonabsolute-cutoff`. So $f=(f_i)$ belongs to $\mathcal{T}$, and
$\|S_0x\|=(1+\varepsilon)\sum_if_i(|x_i|)\leq(1+\varepsilon)N(x)$. This is {eq}`eq-nonabsolute-section`. Therefore $S_0$ extends to a
lattice homomorphism $S\colon X\to E$ with $\|S\|\leq1+\varepsilon$ and $qS=\mathrm{id}_X$.

(2) The space $L$ is connected ({prf:ref}`thm-products-connected-spaces`), so $C(L)$ is indecomposable, as shown after
{prf:ref}`def-indecomposable-band`. Hence the bands $B_i$ are indecomposable. Let $B$ be an indecomposable projection band with band
projection $P$, and suppose that $B\neq B_i$ for all $i$. Then $P$ and $P_i$ are different atoms of $\mathfrak{B}(X)$, so $PP_i=0$ for all
$i$ ({prf:ref}`prop-boolean-atoms`(2)). By {eq}`eq-nonabsolute-partial-sums` we have $Px=\lim_FPP_Fx=0$ for all $x\in X$, a contradiction.

(3) The sum of the ideals $B_i$ with $i\in I$ is an ideal, and so is its closure $X_I$ ({prf:ref}`prop-lattice-norm`(4)). In particular
$X_I$ is a Banach lattice. Let $T$ be a lattice isomorphism of $X_I$ onto $Y=\bigl(\bigoplus_{\alpha\in\Lambda}Y_\alpha\bigr)_\rho$, let
$\Pi_\alpha$ be the band projection of $Y$ that keeps the $\alpha$-th coordinate and replaces the others by $0$
({prf:ref}`prop-absolute-sum-rules`(2)), and let $R_\alpha=T^{-1}\Pi_\alpha T$. By {prf:ref}`lem-band-projections`(1) the maps $R_\alpha$
are band projections of the Banach lattice $X_I$. They are not $0$, and $R_\alpha R_\beta=0$ for $\alpha\neq\beta$. For $i\in I$ the
restriction of $P_i$ to $X_I$ is a band projection of $X_I$ onto $B_i$, and it is an atom of $\mathfrak{B}(X_I)$, because $B_i$ is
indecomposable. The linear span of the bands $B_i$ with $i\in I$ is dense in $X_I$, and $R_\alpha\neq0$. So for every $\alpha\in\Lambda$
there is an element $i(\alpha)\in I$ such that $R_\alpha$ does not vanish on $B_{i(\alpha)}$, that is, $R_\alpha P_{i(\alpha)}\neq0$ on
$X_I$. Since $P_{i(\alpha)}$ is an atom, $R_\alpha u=u$ for all $u\in B_{i(\alpha)}$. In particular $i(\alpha)\neq i(\beta)$ for
$\alpha\neq\beta$.

Let $\alpha_1,\dots,\alpha_m$ be different elements of $\Lambda$, let $i_r=i(\alpha_r)$, and let $k\in\mathbb{N}$ with $k\geq i_r$ for
$r=1,\dots,m$. Consider

$$
 x=\sum_{r=1}^m\iota_{i_r}h_k\qquad\text{and}\qquad y=\sum_{r=1}^m\iota_{i_r}1 .
$$

By {eq}`eq-nonabsolute-tests` we have $N(x)\leq1$. Let $\delta$ be the evaluation of the functions in $C(L)$ at the point $0\in L$. The
sequence $f$ with $f_{i_r}=\delta$ for $r=1,\dots,m$ and $f_i=0$ for all other $i$ belongs to $\mathcal{T}$, because $\delta(h_l)=0$ for all
$l$. So $N(y)\geq m$. The elements $Tx$ and $Ty$ have the components $u_r=T\iota_{i_r}h_k$ and $v_r=T\iota_{i_r}1$ in $\Pi_{\alpha_r}(Y)$,
and no other nonzero components, since $\Pi_{\alpha_r}T\iota_{i_r}=TR_{\alpha_r}\iota_{i_r}=T\iota_{i_r}$. Let $C=\|T\|\,\|T^{-1}\|$. Since
$\|h_k\|=\|1\|=1$, we have $\|v_r\|\leq\|T\|$ and $1\leq\|T^{-1}\|\,\|u_r\|$, and so

$$
 \|v_r\|\leq C\|u_r\|\qquad(r=1,\dots,m).
$$

The norms of elements of $\Pi_\alpha(Y)$ are the norms of their $\alpha$-th coordinates, multiplied by the number $\rho(e_\alpha)$. By the
monotonicity of absolute norms ({prf:ref}`prop-absolute-norm-rules`(1)) and the formula for the norm in
{prf:ref}`prop-absolute-sum-rules`(1) it follows that $\|Ty\|\leq C\|Tx\|$. Therefore

$$
 m\leq N(y)\leq\|T^{-1}\|\,\|Ty\|\leq C\|T^{-1}\|\,\|Tx\|\leq C\|T^{-1}\|\,\|T\|\,N(x)\leq C^2 .
$$

So $\Lambda$ has at most $C^2$ elements. The last assertion of (3) follows, because an absolute sum of the bands $B_i$ with $i\in I$ has the
index set $I$, and for a grouping into infinitely many bands the index set is infinite as well.
:::

% history

The rules for band projections in {prf:ref}`lem-band-projections` are in the textbooks. Aliprantis and Burkinshaw describe the band
projections as the linear projections $P$ with $0\leq P\leq1$, give the formulas for the band projections onto intersections and sums of
bands, and compare them with the inclusion of bands (Theorem 1.44, pp. 36–37, Theorem 1.45, pp. 37–38, and Theorem 1.46, p. 38 of
{cite}`AliprantisBurkinshaw2006`). Meyer-Nieberg states that the projection bands form a Boolean algebra (Theorem 1.2.10, p. 17 of
{cite}`MeyerNieberg1991`).

De Pagter and Wickstead introduced free and projective Banach lattices in a paper of 2015. They proved that a vector sublattice of $C(T)$
has no projection bands except $\{0\}$ and itself if the open set of the points of $T$ at which some of its elements do not vanish is
connected, and they derived the statement on free Banach lattices in {prf:ref}`ex-components-free-lattices`(1) (Proposition 6.1 and
Corollary 6.2, p. 120 of {cite}`DePagterWickstead2015`). They also proved that a closed ideal $K$ of a Banach lattice is a projection band
if all upward directed norm bounded sets of positive elements of $K$ are bounded above in $K$, by means of the greatest element of
$K\cap[0,x]$ (Proposition 12.3, p. 140 of {cite}`DePagterWickstead2015`). Two of their questions concern this page: whether the
$\ell^1$-sums of sequences of finite-dimensional Banach lattices are the only Dedekind complete, or $\sigma$-Dedekind complete, projective
Banach lattices, and whether every $\infty$-projective Banach lattice is lattice isomorphic to a $1^+$-projective one (Questions 12.18 and
12.21, p. 142 of {cite}`DePagterWickstead2015`).

Avilés, Rodríguez, and Tradacete introduced the strong Nakano property in 2018 and proved it for the free Banach lattices over sets (Theorem
4.11, p. 2972 of {cite}`AvilesRodriguezTradacete2018`). Azouzi, Ben Rjeb, and Tradacete showed in 2025 that projective Banach lattices have
a variant of it with constants larger than $1$, and that closed ideals with the strong Nakano property are projection bands (Corollary 2.12
and Proposition 2.13, p. 8 of {cite}`AzouziBenRjebTradacete2025`). The proof of {prf:ref}`prop-projective-ideal`(1) combines these
arguments.

Paths in sets of characters were used before. Avilés, Martínez-Cervantes, Rodríguez, and Tradacete proved in 2022 that the set of the
lattice homomorphisms $X\to\mathbb{R}$ of norm at most $1$, with $0$ included, is locally path-connected in the weak* topology if $X$ has
the isometric lattice-lifting property, a property that requires a section of norm $1$ of the canonical quotient map from the free Banach
lattice over the Banach space $X$ onto $X$ (Proposition 3.11 and Corollary 3.12 of {cite}`AvilesEtAl2022`). Ben Rjeb and Tradacete showed in
2026 with a path argument that the free Banach lattice generated by a distributive lattice with more than one element has no nontrivial
projection bands (Lemma 5.2, p. 12, and Theorem 5.4, p. 13 of {cite}`BenRjebTradacete2026`). A preprint of Kania and Niwiński of 2026, which
has not been refereed, introduced $\ell$-closed Banach lattices and proved that the Banach lattices that are $1^+$-projective for separable
Banach lattices have this property (Definition 7.1 and Theorem 7.2 of {cite}`KaniaNiwinski2026`). It characterises the semiprojective closed
ideals of $C(K)$ for compact metric spaces $K$, and it shows that $C_0((0,1])$ is not semiprojective (Corollary 6.6 and Proposition 6.7 of
{cite}`KaniaNiwinski2026`). By a preprint of Lupini of 2026, which has not been refereed either, the semiprojective Banach lattices are
exactly those that are $1^+$-projective for separable Banach lattices, so they are $\ell$-closed as well (Theorem 1.1 of
{cite}`LupiniSemiprojectivity2026`).

{prf:ref}`thm-sigma-complete-projective`, {prf:ref}`prop-projective-ideal` and {prf:ref}`prop-approximate-lifting-ideal`,
{prf:ref}`cor-ell-closed-ideals`, {prf:ref}`thm-band-projections-compact` and {prf:ref}`thm-character-components`,
{prf:ref}`cor-atomic-atomless-splitting`, and {prf:ref}`ex-nonabsolute-bands` are results of Lupini, in a preprint of 2026 that has not been
refereed (Theorem 3.4, Propositions 5.1 and 5.2, Theorems 5.4 and 5.5, Corollary 5.6, and Example 5.7 of
{cite}`LupiniProjectiveStructure2026`). {prf:ref}`thm-sigma-complete-projective` answers the first of the two questions: the answer is
positive up to lattice isomorphism and, by {prf:ref}`ex-overlap-norm`, negative up to isometric lattice isomorphism. For $\sigma$-Dedekind
complete Banach lattices the theorem also gives a positive answer to the second question. In general the answer to it is negative, by
another preprint of Lupini of 2026 that has not been refereed (Theorem 1.1 of {cite}`LupiniRenormings2026`).

The proofs follow the preprint with some changes. In {prf:ref}`prop-projective-ideal`(1) the lattice $X$ is arbitrary, while the preprint
assumes that it is $\infty$-projective. The completeness and the atoms of the Boolean algebra in {prf:ref}`thm-band-projections-compact` are
obtained here from cluster points of nets, and in the preprint from an embedding of $\mathfrak{B}(X)$ into the product of copies of
$\{0,1\}$ over the characters. {prf:ref}`cor-atomic-atomless-splitting`(3) is stated in the preprint for separable lattices. In
{prf:ref}`ex-nonabsolute-bands` the first lifts of the maps $\iota_i$ are obtained from the projectivity of $C([0,1]^{\mathbb{N}})$.

% formalisation-note

The formalisation links on this page point to two files of Mathlib, `Mathlib/Analysis/Normed/Module/MStructure.lean` and
`Mathlib/Order/Atoms.lean`. The first one contains the Boolean algebra of the L-projections of a normed space, that is, of the projections
$P$ with $\|x\|=\|Px\|+\|x-Px\|$, whose operations are given by the same formulas as those for band projections in
{prf:ref}`lem-band-projections`. The second one contains the fact that a complete atomic Boolean algebra is isomorphic to the set of all
subsets of its set of atoms, which corresponds to the order isomorphism in {prf:ref}`thm-band-projections-compact`(3). Band projections,
free and projective Banach lattices, and the other results of this page are not covered by the code.
