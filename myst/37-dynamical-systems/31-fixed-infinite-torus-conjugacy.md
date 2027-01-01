(sec-fixed-torus-conjugacy)=
# Conjugacy of minimal homeomorphisms of the infinite torus

How complicated is it to decide whether two minimal homeomorphisms of a prescribed compact space
are topologically conjugate? A conjugacy is determined by the image of one point, because that
point has dense orbit. On the infinite torus, deciding whether such an image exists already has
the universal degree for orbit equivalence relations of Polish group actions.

Let $\mathbb T=\mathbb R/\mathbb Z$ and give $A=\mathbb T^{\mathbb N}$ the product topology. A homeomorphism $T$ of $A$ is minimal when each of its orbits is dense ({prf:ref}`def-minimal`). Two such maps $T$ and $U$ are conjugate if a homeomorphism $h$ of $A$ satisfies $hT=Uh$. We write $E_{\min}(A)$ for this equivalence relation, and $E_{\mathrm{orb}}$ for the universal Polish group orbit relation of {prf:ref}`thm-universal-orbit-er`, up to Borel bireducibility ({prf:ref}`def-borel-reduction`).

We encode a compact metric space inside one fibre of a torus quotient. Regular points of the
quotient have unique lifts. In an exceptional fibre, a further circle map records the encoded
space as the set where particular intervals have length zero. Repeating the quotient along an
orbit makes these fibres intrinsic to the dynamics. In the other direction, a homeomorphism of
the compacta has to lift through the entire construction. Finite permutations of increasingly
fine samples produce the required lift.

Throughout, $D=[0,1]^{\mathbb N}$ is equipped with the product Lebesgue measure and the metric $d(v,w)=\sum_{n\ge1}2^{-n}|v_n-w_n|$. Its Vietoris hyperspace of non-empty compact subsets, denoted by $\mathcal K(D)$, parametrises all non-empty compact metric spaces up to homeomorphism. For $j\geq1$ let $V_j$ index the grid of points whose first $j$ coordinates belong to $\{0,2^{-j},\ldots,1\}$ and whose remaining coordinates equal $1/2$. Write its nodes as $v_{j,i}$, $i\in V_j$. These grids are nested.

(sec-fixed-torus-symmetries)=
## Finite samples and symmetries

:::{prf:lemma} Matching finite samples
:label: lem-fixed-torus-grid-matching

Put $\iota(x)=(0,x_1,x_2,\ldots)$ in $D$. Every homeomorphism $\iota(K)\to\iota(L)$, with $K,L\in\mathcal K(D)$, extends to a measure-preserving homeomorphism $H$ of $D$. For any such extension there are permutations $p_j$ of $V_j$ satisfying
$$
\max_{i\in V_j}d(Hv_{j,i},v_{j,p_j(i)})\longrightarrow0.
$$

:::

:::{prf:proof}

The face $\{0\}\times [0,1]^{\mathbb N}$ is null. It is also a $Z$-set, since the identity of
the cube can be approximated uniformly by maps missing the face, by moving the first coordinate
off zero. Every closed subset of this face is a null $Z$-set. A homeomorphism between two null
$Z$-sets of $D$ extends to a measure-preserving homeomorphism of $D$; this is given here without
proof, and it applies to the given homeomorphism.

Divide each of the first $j$ unit intervals into $2^j+1$ Borel intervals of equal length, assigning endpoints to one of the neighbours. Associate the interval numbered $r$, starting at zero, with the grid coordinate $r2^{-j}$. Their products, with arbitrary tail coordinates, form a partition $(B_{j,i})_{i\in V_j}$ into cells of equal measure. Put $\varepsilon_j=\max_i\sup_{x\in B_{j,i}}d(x,v_{j,i})$. The mesh of the first $j$ coordinate partitions and the total metric weight of the tail both tend to zero, so $\varepsilon_j\to0$.

Join source cell $i$ to target cell $i'$ whenever $H(B_{j,i})$ meets $B_{j,i'}$. The images of any $k$ source cells have total measure $k/|V_j|$, so they meet at least $k$ target cells. Hall's marriage theorem gives a matching permutation $p_j$. Indeed, if a matching of maximum size misses a source vertex, follow alternating paths from it. Either one reaches a free target and enlarges the matching, or the reachable source vertices have fewer neighbours than their own number. For each matched pair the distance between $Hv_{j,i}$ and $v_{j,p_j(i)}$ is at most $\omega_H(\varepsilon_j)+\varepsilon_j$, where $\omega_H$ is a modulus of uniform continuity of $H$.

:::

To use the permutations in a minimal system, their product must act freely and commute with one homeomorphism. We also need this homeomorphism to remain minimal after adjoining an independent rotation. Uniform rigidity means that some sequence of positive iterates with exponents tending to infinity converges uniformly to the identity.

:::{prf:lemma} A uniformly rigid torus with prescribed symmetries
:label: lem-fixed-torus-symmetries

Let $P=\prod_{j\in\mathbb N}P_j$ be a product of finite groups. There is an infinite torus $M$, a continuous free action of $P$ on $M$, and a minimal,
uniformly rigid $S\in\operatorname{Homeo}(M)$ commuting with that action.
One can also prescribe a translation $R_\beta$ of a finite or countably
infinite torus $K$ and an angle $\alpha\in\mathbb T$ provided that
$(x,z)\mapsto (x+\alpha,z+\beta)$ is minimal on $\mathbb T\times K$.
Then $M=\mathbb T\times Y$ can be chosen so that $P$ fixes the first coordinate, $S$ induces $x\mapsto x+\alpha$ there,
and $S\times R_\beta$ is both minimal and uniformly rigid.

:::

:::{prf:proof}

For a finite group $D$ and each cyclic subgroup $C\le D$ choose an
injective character $\chi_C:C\to\mathbb T$. The space
$$
Y_C=\{f:D\to\mathbb T:f(xc)=f(x)+\chi_C(c)\quad (x\in D,\ c\in C)\}
$$
is a torus in coordinates supplied by coset representatives for $D/C$.
The action $(d f)(x)=f(d^{-1}x)$ permutes and translates these coordinates.
If $d\in C$ is non-identity, then $(df)(1)=f(1)-\chi_C(d)\ne f(1)$.
Using $C=\langle d\rangle$ shows that the diagonal action on
$Y_D=\prod_{C\le D,\ C\mathrm{\ cyclic}}Y_C$ is free.
Each $Y_D$ is a connected torus of positive finite dimension.

Let $G_D$ be the path component of the identity in the group of
$D$-equivariant homeomorphisms of $Y_D$, with the uniform topology on maps and inverses.
The $G_D$-orbit of each $y\in Y_D$ is open. Indeed, take a small coordinate
ball about $y$ with disjoint $D$-translates. An isotopy supported in that
ball moves $y$ to any sufficiently close point (use a compactly supported
smooth vector field equal to the required displacement along the short
straight segment). Transport the isotopy to all translates by conjugation
and take the identity elsewhere. This gives an equivariant isotopy.
Connectedness now makes $G_D$ transitive.

Put $Y=\prod_jY_{P_j}$ and $G=\prod_j G_{P_j}$, acting coordinatewise
on $Y$. This action is continuous for the product topology, is transitive,
and $G$ is path connected by taking coordinatewise paths.
The diagonal $P$-action is continuous and free and commutes with $G$.
Give $M=\mathbb T\times Y$ this $P$-action, fixing the circle coordinate.

On $M$ put $R(x,y)=(x+\alpha,y)$ and, for continuous $\phi:\mathbb T\to G$,
put $H_\phi(x,y)=(x,\phi(x)y)$. Let $\mathcal C$ be the closure of
$\{H_\phi^{-1}RH_\phi:\phi\in C(\mathbb T,G)\}$ in $\operatorname{Homeo}(M)$.
It is a non-empty Baire space, since it is closed in a Polish group.
Every member covers $x\mapsto x+\alpha$ and commutes with $P$.
We give an elementary version, over the circle, of the general
construction of minimal skew products, retaining the auxiliary
rotation throughout.

For a non-empty open set $U\subset M\times K$, let $\mathcal E_U$ consist
of those $S\in\mathcal C$ for which finitely many integer translates of
$U$ under $S\times R_\beta$ cover $M\times K$. This condition is open:
a finite open cover has a closed shrinking and finite powers depend
continuously on the homeomorphism. To approximate $R$ by members of
$\mathcal E_U$, take a product $I\times V\times J\subset U$ of non-empty
open sets, with $I$ an arc in $\mathbb T$. By transitivity and compactness choose
$g_1,\ldots,g_m\in G$ with $\bigcup_i g_i V=Y$. Take a continuous loop
$\gamma:\mathbb T\to G$ passing through each $g_i$.
There are integers $q\to\infty$ with $\|q\alpha\|_{\mathbb T}\to0$.
Set $\phi_q(x)=\gamma(qx)$. The fibre map of $H_{\phi_q}^{-1}RH_{\phi_q}$
at $x$ is $\gamma(qx+q\alpha)^{-1}\gamma(qx)$, which tends uniformly to
the identity on $Y$ by joint continuity on the compact parameter circle
and $Y$. Its inverse obeys the same estimate, so these conjugates tend to $R$.

For all sufficiently large $q$, $qI=\mathbb T$. Given $y\in Y$ we therefore
have $y\in\phi_q(x)V$ for some $x\in I$, and this inclusion persists on
an open subarc about $x$. It follows that
$(H_{\phi_q}\times\mathrm{id})U$ meets each slice $\mathbb T\times\{y\}\times K$
in a non-empty relatively open set. On that slice $R\times R_\beta$ acts
as the minimal translation by $(\alpha,\beta)$. All its translates of the
open set thus cover the slice. Taking the union over slices and a finite
subcover shows $H_{\phi_q}^{-1}RH_{\phi_q}\in\mathcal E_U$.
To obtain density near $H_\psi^{-1}RH_\psi$, use
$(H_\psi\times\mathrm{id})U$ in place of $U$, and conjugate the approximants
back by $H_\psi$; the product of two continuous fibre coordinate changes
is another such change. Density of the original set of conjugates gives
density everywhere. Intersecting the $\mathcal E_U$ for a countable open
basis shows that minimality of $S\times R_\beta$ holds on a dense
$G_\delta$ of $\mathcal C$.

In the same space the condition
$$
\bigcap_{k,N\ge1}\ \bigcup_{n\ge N}
 \bigl\{S:\sup_{w\in M\times K}
        d((S\times R_\beta)^nw,w)<1/k\bigr\}
$$
is $G_\delta$ for a compatible metric $d$ and is precisely uniform
rigidity of the product. It contains every initial conjugate by recurrence
of $(\alpha,\beta)$ and uniform continuity of conjugators on compact
spaces. It is therefore dense. Choose $S$ in the intersection of the two
dense $G_\delta$ sets. Projection gives minimality and uniform rigidity of
$S$, and $M$ is an infinite torus by coordinate reindexing.

:::

(sec-fixed-torus-charts)=
## Affine charts and probability paths

Apply {prf:ref}`lem-fixed-torus-symmetries` with $P_j=\operatorname{Sym}(V_j)$ and with the auxiliary
rotation on $V\times\mathbb T$, where $V=\mathbb T^{\mathbb N}$. Choose real lifts of $\alpha$,
the coordinates of $\beta\in V$, and $\gamma\in\mathbb T$ which, together with $1$,
are linearly independent over the rationals. Each finite coordinate
projection of the joint translation has dense orbits, hence so does the
translation. Fix the resulting $M,S$ and a point $u\in\{0\}\times Y$.
The action map $p\mapsto pu$ identifies $P$ with its compact orbit $O$.

To make a permutation act continuously near an exceptional fibre, we interpolate its action on finite probability distributions. Write $I=[-1,1]$ and $C=I^{\mathbb N}$, again with the weighted sum metric. Give the probability measures $\mathcal P(D)$ their weak topology, metrised by the $1$-Wasserstein distance for $d$. A *finite-coordinate homeomorphism* of $C$ acts on an initial finite cube and is the identity on the remaining coordinates.

:::{prf:lemma} Approximating affine projections by product coordinates
:label: lem-fixed-torus-affine-charts

Suppose $L:U\to V$ is an affine surjection between full-dimensional
compact convex polytopes of dimensions $m\geq d$ in their affine
hulls. For each $\epsilon>0$ there is a homeomorphism
$\Psi:U\to V\times I^{m-d}$ with
$\|\pi_V\Psi-L\|_\infty<\epsilon$.

:::

:::{prf:proof}

Fix $z\in\operatorname{int}U$ and put $b=Lz$.
For $0<\delta<1$ set
$$
V'=b+(1-\delta)(V-b),\qquad U'=U\cap L^{-1}(V').
$$
Then $z+(1-\delta)(U-z)\subseteq U'\subseteq U$. The radial
homeomorphism $U\to U'$ about $z$, linear on each radial
segment, moves points by at most $\delta\operatorname{diam}U$.
Over $V'\subset\operatorname{int}V$, every fibre of $L|U$
meets $\operatorname{int}U$: extend the ray from $b$ through
the desired point to the boundary of $V$ and interpolate its
chosen lift with $z$. Choose such interior lifts at the vertices
of a triangulation of $V'$; affine interpolation gives a continuous
section $c:V'\to\operatorname{int}U$. Write $U$ using finitely
many affine inequalities $\ell_e(y)\leq b_e$, with linear parts
$\ell_e^0$. For a unit direction $v\in\ker L^0$, the radius
of $(U\cap L^{-1}(x))-c(x)$ in direction $v$ has reciprocal
$$
\max_e \frac{\max(0,\ell_e^0(v))}{b_e-\ell_e(c(x))}.
$$
Take an irredundant facet description. The denominators and the
displayed maximum are positive. Thus the radii vary continuously
in $(x,v)$. Radial parametrisation gives a homeomorphism
$U'\simeq V'\times I^{m-d}$ over $V'$ (the dimension-zero fibre
requires no parametrisation). Compose with the inverse homothety
$V'\to V$ on the first coordinate. As $\delta\downarrow0$ the
resulting first coordinate tends uniformly to $L$, proving the claim.

:::

:::{prf:lemma} Finite-coordinate paths for probability measures
:label: lem-fixed-torus-probability-paths

Let $\Delta_j$ be the probability simplex on $V_j$. In disjoint consecutive coordinate blocks of $C$ of lengths $|V_j|-1$, choose homeomorphisms onto $\Delta_j$, and let $\lambda_j(z)$ denote the distribution specified by block $j$ of $z$. For $k\in\operatorname{Sym}(V_j)$ put
$$
\nu_{j,k}(z)=\sum_{i\in V_j}\lambda_j(z)(i)\,\delta_{v_{j,k(i)}}.
$$
There are a homeomorphism $A_0:\mathcal P(D)\to C$, finite-coordinate homeomorphisms $g_{j,k}$, and continuous paths $g_{j,k,l}(t)$ from $g_{j,k}$ to $g_{j+1,l}$, for $0\leq t\leq1$ and $l\in\operatorname{Sym}(V_{j+1})$, such that
$$
\sup_{k,l,t,z} d_C\!\left(g_{j,k,l}(t)z,\,
 A_0\big((1-t)\nu_{j,k}(z)+t\nu_{j+1,l}(z)\big)\right)\longrightarrow0 .
$$
All paths at level $j$ act on a common finite initial cube. The paths at level one can be preceded by finite-coordinate isotopies from the identity to each $g_{1,k}$.

:::

:::{prf:proof}

Write $d_j=|V_j|-1$ and denote by $b_j:\Delta_j\to\mathcal P(D)$ the atomic inclusion. Multilinear barycentric interpolation in the
first $j$ coordinates and projection of the remaining coordinates
give a continuous probability vector on $V_j$ at each point of
$D$. Integration defines an affine map $m_j:\mathcal P(D)\to\Delta_j$.
Its barycentric basis functions remain multilinear on each finer
dyadic cell. Since $V_j\subset V_{j+1}$, this proves
$$
m_jb_j=\mathrm{id},\qquad m_j=L_jm_{j+1},\qquad
 L_j=m_jb_{j+1}:\Delta_{j+1}\twoheadrightarrow\Delta_j.
$$
Coupling each point with its barycentric samples gives
$$
\sup_\mu d_{\rm W}(b_jm_j\mu,\mu)\leq 2^{1-j}=:\delta_j.
$$

Write $\pi_d:C\to I^d$ for coordinate projection and $e_d$
for padding by zeros.
Choose homeomorphisms $\iota_j:I^{d_j}\to\Delta_j$ recursively.
Given $\iota_j$, apply {prf:ref}`lem-fixed-torus-affine-charts`
to $L_j$ and use $\iota_j$ on its base factor to obtain
$\iota_{j+1}$. The error bound may be made as small as needed;
by uniform continuity of $\iota_j^{-1}$ and $b_j$, require
simultaneously for all $w\in I^{d_{j+1}}$, with $w'$ its
first $d_j$ coordinates,
$$
\|\iota_j^{-1}L_j\iota_{j+1}(w)-w'\|_\infty<2^{-j},
 \qquad
 d_{\rm W}\bigl(b_jL_j\iota_{j+1}(w),b_j\iota_j(w')\bigr)<2^{-j}.
$$
Define $H_j=b_j\iota_j\pi_{d_j}$ and
$A_j=e_{d_j}\iota_j^{-1}m_j$. Consecutive $H_j$'s differ
by at most $\delta_j+2^{-j}$, consecutive $A_j$'s by at most
$2^{-j}+2^{1-d_j}$. Both sequences converge uniformly to
continuous maps $H:C\to\mathcal P(D)$ and $A_0:\mathcal P(D)\to C$.
The identities $A_jH_j=e_{d_j}\pi_{d_j}$ and
$H_jA_j=b_jm_j$, followed by passage to the limit, prove
$A_0=H^{-1}$. This choice of the common probability chart will be
used at every level.

*Approximating a mixture.*
For the independent block distributions $\lambda_j$ in the statement, abbreviate the interpolated measure by
$$
M_{j,k,l,s}(z)=(1-s)b_j k_*\lambda_j(z)+s b_{j+1}l_*\lambda_{j+1}(z).
$$
After the two finite input block identifications,
$m_j M_{j,k,l,s}$ is an affine surjection
$\Delta_j\times\Delta_{j+1}\to\Delta_j$. Both individual
terms give surjections onto $\Delta_j$, and their preimages
may be chosen independently, including at the endpoints.
Take an initial input cube containing these two blocks. Pass to
the corresponding product of polytopes, keeping every unused
coordinate as an interval. Apply {prf:ref}`lem-fixed-torus-affine-charts`
and then $\iota_j^{-1}$ to the base coordinate. This yields a
finite-coordinate homeomorphism $f$ with
$$
\sup_z d_{\rm W}\bigl(
  b_j\iota_j\pi_{d_j}f(z),\, b_jm_jM_{j,k,l,s}(z)\bigr)<2^{-j}.
$$
Consequently $\sup_zd_{\rm W}(Hf(z),M_{j,k,l,s}(z))\leq \|H-H_j\|_\infty+2^{-j}+\delta_j$. These errors tend to zero
uniformly over the permutations and times. The pure probabilities
$b_j k_*\lambda_j$ admit the same approximation by the identical
argument using the single block. Choose one such pure chart for
each $j,k$.

*Joining the charts.*
There are square homeomorphisms $R_t:I^2\to I^2$ joining the
identity to $R_1(x,y)=(-y,x)$, with a common Lipschitz bound $K$.
Conjugate ordinary disk rotations through angles $t\pi/2$ by
the radial square-to-disk map $v\mapsto \|v\|_\infty v/\|v\|_2$ (zero maps to zero). This map and its
inverse are Lipschitz: their homogeneous angular factors are
bounded and Lipschitz on the unit circle, and the bound on
the angular change is multiplied by the smaller of the two radii.
Use $R_t$ simultaneously on pairs of corresponding coordinates
of two successive $d$-blocks, writing $\mathcal R_t$ for the
product map. For a cube homeomorphism $f$ on the first block,
the path
$$
(f\times\mathrm{id})\mathcal R_t(f^{-1}\times\mathrm{id})
       \mathcal R_t^{-1}
$$
joins the identity to $f\times f^{-1}$.
Thus every chart just chosen can be replaced by $f\times f^{-1}$
on two equal successive blocks, after padding $f$ by identities
on the first block as needed. This alters none of the first
$d_j$ output coordinates in the approximation estimate. In
particular all charts so chosen are orientation preserving and
come with isotopies to the identity on finite initial cubes.

Suppose $f_0,f_1$ are two such finite charts and
$\eta=\sup_z d_C(f_0z,f_1z)$. With $h=f_1 f_0^{-1}$ one has
$\sup_z d_C(hz,z)=\eta$. Choose $d$ arbitrarily large containing
the supports of the charts and their finite isotopies. Conjugate
$h\times\mathrm{id}$ by $\mathcal R_t$. The path ends at
$\mathrm{id}\times h$. At every time the displacement in the
weighted cube metric is at most $2K\eta$: before the square rotations
the only change in the $i$-th coordinate pair is in its first
entry, and the two output coordinates have weights
$2^{-i}$ and $2^{-d-i}$. Sum the coordinatewise
Lipschitz estimates. Now deform the copy of $h$ in the second
block to the identity using its given finite isotopy, obtained by
composing the chart isotopies. Throughout this deformation the
displacement on $C$ is at most $2^{1-d}$. Reverse the resulting
path and compose on the right with $f_0$: this connects $f_0$
to $f_1$ by finite-coordinate homeomorphisms, with forward
distance to $f_0$ bounded by $\max(2K\eta,2^{1-d})$.
The path and its inverse are continuous in the uniform topology,
since all operations take place on one finite compact cube.

*Uniformity in the interpolation parameter.*
For each fixed pair $(j,k)$, denote the stabilised pure chart by
$g_{j,k}$. Subdivide $[0,1]$ into intervals of length at most
$2^{-j}$. At their interior endpoints take stabilised finite
charts for $M_{j,k,l,s}$ as above. At the two exterior endpoints
use the already fixed $g_{j,k}$ and $g_{j+1,l}$. The errors
$\sup_z d_C(f(z),A_0 M_{j,k,l,s}(z))$ for all these endpoints
are bounded by numbers $\gamma_j\to0$, independently of
$k,l$, by uniform continuity of $A_0$. Since the diameter of
$D$ is at most one, the Wasserstein distance between mixtures
at two times is at most the difference of those times. Thus the
cube distance between consecutive endpoint charts is bounded by
$2\gamma_j+\omega_A(2^{-j})$, where $\omega_A$ is a uniform
modulus for $A_0$. Apply the controlled path lemma on each interval
with $d\geq j$ and concatenate. The resulting paths $g_{j,k,l}(s)$
join $g_{j,k}$ to $g_{j+1,l}$ and satisfy
$$
\lim_{j\to\infty}
   \max_{k,l}\ \sup_{s\in[0,1],\ z\in C}
      d_C\bigl(g_{j,k,l}(s)z,A_0 M_{j,k,l,s}(z)\bigr)=0 .
$$
There are only finitely many permutations and subintervals at a fixed
$j$. A single finite initial cube therefore supports all the paths
at that level, including their isotopies and the fixed endpoint charts. The stabilisations also give the finitely many paths from the identity required at level one.

:::

(sec-fixed-torus-quotients)=
## Quotients of the torus

We next collapse a Hilbert cube inside a torus. The regular part of the quotient forces the map between two fibres over matched points. The finite-coordinate paths control this map as it approaches a collapsed cube.

:::{prf:proposition} Lifting the finite permutations through a torus quotient
:label: prop-fixed-torus-primary-quotient

Let $P=\prod_j\operatorname{Sym}(V_j)$ act continuously on a compact metric space $M$ with a free orbit $O=Pu$, and put $V=\mathbb T^{\mathbb N}$. There is a continuous surjection $q:M\times V\to M\times V$ preserving the first coordinate. Its only non-singleton fibres lie over $O\times\{0\}$. Their union identifies with $P\times\mathcal P(D)$ over $p\mapsto(pu,0)$. For every neighbourhood $U$ of $O$, the map $q$ is a uniform limit of homeomorphisms preserving the $M$ coordinate agreeing with $q$ over $M\setminus U$.

Suppose $H$ is a homeomorphism of $D$ and $p=(p_j)\in P$ satisfies $\max_i d(Hv_{j,i},v_{j,p_j(i)})\to0$. Then $(x,v)\mapsto(px,v)$ lifts through $q$ to a homeomorphism of $M\times V$ whose restriction to the exceptional fibres is $(k,\mu)\mapsto(pk,H_*\mu)$, where $H_*$ denotes pushforward of probability measures.

:::

:::{prf:proof}

Use a compatible $P$-invariant metric on $M$, obtained by taking the supremum of the translates of a compatible metric. Identify $P$ homeomorphically with the orbit $O$ by compactness. Take $A_0$ and the paths of {prf:ref}`lem-fixed-torus-probability-paths` and fix an increasing sequence $m_j\to\infty$ of common support dimensions, including the paths from the identity at level zero. If $p$ matches $H$ as in the statement, let $h=A_0H_*A_0^{-1}$. Then
$$
g_{j,p_jk,p_{j+1}l}(t)g_{j,k,l}(t)^{-1}\longrightarrow h
 \quad\text{uniformly in }k,l,t\text{ and on }C .
$$
Indeed, couple corresponding atoms of each of the two convex combinations. Their distances after applying $H$ to the source atoms are bounded by the maximum of the two mesh errors. The coupling estimate for any continuous test function, followed by uniform continuity of $A_0$ and $h$, proves the assertion. The inverses converge to $h^{-1}$ as well by uniform continuity of $h^{-1}$.

*A common radial coordinate.*
Choose $0<c_1<c_2<\cdots<1/2$ tending to $1/2$ and put $\tau_i=(2c_i)^{-1}$. For a circle coordinate $z_i$, let $|z_i|$ be its distance to $0$.
Set
$$
E=\prod_i[-c_i,c_i]\subset V,\quad
 e(v)_i=c_i v_i,\qquad
 r(z)=\max\{1,\sup_i |z_i|/c_i\}.
$$
The map $r:V\to[1,\tau_1]$ is continuous because the tail excess above $1$ is bounded by $\tau_{i}-1\to0$, and $E=r^{-1}(1)$. For $r>1$ an index $i$ is active when $r<\tau_i$. Its coordinate lies in the single embedded arc $[-rc_i,rc_i]$ and has an unambiguous signed representative. There are finitely many active coordinates.

For $1\leq r\leq\tau_i$ and $0\leq\eta\leq1$, put
$$
a_i(\eta,r)=\eta c_i+
 \frac{r-1}{\tau_i-1}\bigl(\tfrac12-\eta c_i\bigr).
$$
Define $D_\eta:V\to V$ as follows. On $E$, send $z_i$ to $\eta z_i$ for every $i$. For $r=r(z)>1$ send an active coordinate to
$a_i(\eta,r)z_i/(r c_i)$ and leave each inactive coordinate fixed. At $r=\tau_i$ the two formulas agree, including at the identified endpoints of the circle. Coordinatewise continuity proves joint continuity in $(\eta,z)$.
The original radius is recovered from $w=D_\eta z$ by
$$
r=\max\left(1,\sup_i
 \left[1+(\tau_i-1)\frac{|w_i|-\eta c_i}{1/2-\eta c_i}\right]\right).
$$
For $r>1$, some index attaining the original maximum has $\tau_i\geq r$, and gives equality here. All other terms are bounded by $r$. The tail excess is uniformly bounded by $\tau_i-1$. Reversing the coordinate scalings proves that $D_\eta$ is a homeomorphism for $\eta>0$. For $\eta=0$ it carries $V\setminus E$ homeomorphically onto $V\setminus\{0\}$, with whole fibre $E$ above $0$.

*Locally available labels and support.*
For each $j$, the compact sets $O_{j,k}=\{pu:p_j=k\}$, as $k$ varies, are pairwise disjoint. Choose pairwise disjoint equal-radius neighbourhoods of these compact sets. Their union $U_j$ is a $P$-invariant neighbourhood of $O$, with a continuous label $k_j:U_j\to\operatorname{Sym}(V_j)$ satisfying $k_j(px)=p_jk_j(x)$. One can choose a continuous depth function $b:M\to[0,\infty]$ with $b=\infty$ exactly on $O$, depending only on $d(x,O)$, such that $b(x)>0$ implies $x\in U_1$, and $b(x)\ge j$ implies $x\in U_j\cap U_{j+1}$ for $j\ge1$. This follows by linear interpolation on shrinking distance thresholds. Its support can be placed in any prescribed neighbourhood of $O$.

Choose a continuous $a:[1,\tau_1]\to[0,\infty]$, finite for $r>1$, with $a(1)=\infty$ and tending to infinity as $r\downarrow1$. Make $a$ increase sufficiently slowly that whenever $a(r)>j$ for $j\ge0$, all of $1,\ldots,m_j$ are active whenever $r>1$. Impose the same condition for $a(r)=j>0$ with $m_{j-1}$. Shrinking thresholds and interpolating again suffices. We may choose $a=0$ near $\tau_1$.
At $(x,z)$ set $s=\min(b(x),a(r(z)))$. For $j<s<j+1$ use the chart $G=g_{j,k_j(x),k_{j+1}(x)}(s-j)$, omitting $k_0$. At an integer $s=j$ use $g_{j,k_j(x)}$, with the identity at $0$. The endpoint convention makes this continuous for bounded $s$. Finitely many labels are involved near each such point. At transitions where $s=0$ the common endpoint suffices even where the first label is undefined.

On a shell $r=r(z)>1$, apply $G$ or $G^{-1}$ to the normalised coordinates $z_i/(rc_i)$ for its finite active head, multiply the resulting coordinates by $rc_i$, and leave every other coordinate unchanged. Denote the resulting operations by $\Gamma_x$ and $\Gamma_x^{-1}$. They preserve the radius exactly. If some untouched coordinate attains the defining maximum for $r$, it continues to do so. Otherwise the normalised head belongs to the boundary of its finite cube, which $G$ and $G^{-1}$ preserve. This also covers a critical $r=\tau_i$, since that potentially identified coordinate is always untouched. Thus the formulas for $\Gamma$ and its inverse are genuinely inverse on each shell. At $r=1$, if $b(x)<\infty$, set $\Gamma_x=eGe^{-1}$ on $E$ and similarly for the inverse. For such $x$, $\Gamma_x$ is a homeomorphism of $V$; its dependence and that of its inverse are continuous near $(x,z)$. Indeed $s=b(x)$ for radii sufficiently close to $1$ locally in $x$, and only finitely many signed coordinates then enter. At $x\in O$ both shell operations remain continuous at every $z\notin E$: near such a point the radial depth imposes a finite cap, and all required horizontal labels are locally constant.

*The one-site map and its relative approximation.*
Choose continuous $\eta:M\to[0,1]$, depending only on $d(x,O)$, with zero locus $O$, equal to $1$ off a neighbourhood of $O$. Define
$$
q(x,z)=
 \begin{cases}
 (x,D_{\eta(x)}\Gamma_x^{-1}z) & (x,z)\notin O\times E,\\
 (x,0) & (x,z)\in O\times E .
 \end{cases}
$$
All regular points are covered by the preceding continuity arguments. If $x_n\to x\in O$ and $z_n\to z\in E$, then $r_n=r(z_n)\to1$. For each fixed $i$, the absolute value of the $i$-th output coordinate is at most $a_i(\eta(x_n),r_n)\to0$ for large $n$. This proves continuity independently of the unbounded label depth. The compact-domain quotient is one-to-one off $O\times E$; on the complement of the closed exceptional image it is a homeomorphism.

For $\epsilon>0$ replace $\eta$ by $\max(\eta,\epsilon)$ (take $\epsilon<1$), and $b$ by $\min(b,1/\epsilon)$. The resulting everywhere defined formula is a fibrewise homeomorphism $q_\epsilon:M\times V\to M\times V$, hence a homeomorphism by compactness. These maps converge uniformly to $q$. To see this, take arbitrary $\epsilon_n\downarrow0$ and $(x_n,z_n)\to(x,z)$. Off $O\times E$ use the bounded radial or horizontal depth and the continuity already established. On $O\times E$ the same coordinate bound applies with $\max(\eta(x_n),\epsilon_n)$. For any neighbourhood $U$ of $O$, $q_\epsilon=q$ over $M\setminus U$ for all sufficiently small $\epsilon$, since $\eta$ there is bounded away from zero and $b$ is bounded. In particular this is a relative near-homeomorphism of the precise kind needed for finite fibre products and the inverse-limit construction.

*Lifting the matched permutations.*
Let $p$ match $H$ as in the statement. There is a homeomorphism $\widetilde p$ of $M\times V$ covering $(x,w)\mapsto(px,w)$ for $q$, whose restriction $\{x\}\times E\to\{px\}\times E$ at $x\in O$ is $ehe^{-1}$. Away from $O\times E$ the lift is forced by the singleton inverse. In the shell notation it is exactly
$$
(x,z)\longmapsto(px,\Gamma_{px}\Gamma_x^{-1}z)
$$
because $\eta,b$ are $P$-invariant and both factors preserve $r$. This formula also applies on $E$ when $x\notin O$.
To verify continuity at $x\in O,z\in E$, take $(x_n,z_n)\to(x,z)$. At regular points the joint depth tends to infinity. In normalised head coordinates the relative operation is the relative chart $g_{j,p_jk,p_{j+1}l}(t)g_{j,k,l}(t)^{-1}$ displayed at the start of the proof. When $r_n>1$, extend the normalised coordinates of all active indices by zero beyond the active head. These resulting points of $C$ tend to $e^{-1}z$ coordinatewise, since every fixed index eventually is active. The relative operation gives their output head coordinates exactly and tends uniformly to $h$. Multiplying back by $r_nc_i\to c_i$ gives the required limit in every fixed coordinate. One may pad the charts by identically acted-on coordinates $m_j\uparrow\infty$. The argument at $r_n=1$ uses $e^{-1}z_n$ directly. Points already over $O\times E$ obey the same limit by continuity of $h$. This proves continuity. Applying the same argument to $p^{-1}$ and $H^{-1}$, or using compactness and fibrewise bijectivity, proves that the lift is a homeomorphism.

The quotient and its reference fibres are fixed independently of the input compactum.

:::

A modification above one compact set becomes part of a minimal system by repeating it at every integer time. The separate coordinates for the translates make points in a common fibre forward asymptotic. Uniform rigidity of the base gives the converse, so every conjugacy has to preserve these fibres.

:::{prf:proposition} Repeating a quotient along a minimal orbit
:label: prop-fixed-torus-orbit-repetition

Let $M=\mathbb T\times Y$ be an infinite torus. Let
$V=V_0\times L$, where $V_0=\mathbb T^{\mathbb N}$ and $L$ is a
torus (possibly trivial). Write $v=(w,b)$, $\omega=(\beta,\gamma)$
in these coordinates and set $B=M\times V$. Suppose that $S$ on $M$ covers translation by an
irrational $\alpha$ in the first coordinate, and that
$R(x,w,b)=(Sx,w+\beta,b+\gamma)$ is minimal and uniformly rigid on $B$.
Let a compact group $P$ act continuously on $M$, preserving its first
coordinate and commuting with $S$. Fix $u\in \{0\}\times Y$ and put
$O=Pu$. Write $A_{p,c}(x,w,b)=(px,w,b+c)$ for $p\in P,c\in L$.
Consider a continuous surjection
$$
q(x,z)=(x,Q(x,z)):\ M\times V\longrightarrow B.
$$
Assume its non-singleton fibres occur exactly over $D=O\times\{0\}\times L$.
We use the following local approximation hypothesis.  For every open
neighbourhood $U$ of $O$ in $M$ and every $\varepsilon>0$ there is a
horizontal-coordinate-preserving homeomorphism $q'$ from $M\times V$
onto $B$, within $\varepsilon$ of $q$, that agrees with $q$ when
$x\notin U$.  All distances here and below can be taken from any fixed
compatible product metrics. In comparing two such quotients, keep $M,V,O,R$ fixed.

Such a model has an extension $(X,T)\to(B,R)$ with $X$ homeomorphic to
$B$. The system is minimal. The fibres are its forward-asymptotic
classes. For two models $q_1,q_2$, their extensions are conjugate if
and only if, for some $p\in P$ and $c\in L$, there is a homeomorphism
$H$ between the single-site domains satisfying $q_2H=A_{p,c}q_1$.

:::

:::{prf:proof}

For $i\in\mathbb Z$ put $Q_i(x,z)=i\omega+Q(S^{-i}x,z)$.
For $F\subseteq\mathbb Z$ let
$$
X_F=\{(x,v,(z_i)_{i\in F})\in B\times V^F:
                    Q_i(x,z_i)=v\text{ for every }i\in F\}.
$$
These are compact spaces, with surjective coordinate projections.
The exceptional values at index $i$ form $D_i=R^iD$ and have first
horizontal coordinate $i\alpha$. The $D_i$ are therefore disjoint.
Off $D_i$ the lift into the single-sheeted part of coordinate $i$
is continuous, by compactness and uniqueness.

First take $F$ finite and $j\notin F$. Choose an open horizontal
strip $U$ around $j\alpha$ whose closure misses the horizontal slices
$i\alpha$, $i\in F$. Over $\overline U$ all the $F$-coordinates are
uniquely and continuously given by $(x,v)$. Hence over this strip the
map $X_{F\cup\{j\}}\to X_F$ identifies with $(x,z_j)\mapsto (x,Q_j(x,z_j))$. Replace that map there by a local homeomorphic
approximation equal to the original outside a smaller strip. Keep the
forgetful map on the complement of $U$, where the $j$-coordinate
is uniquely determined. The pieces agree in a collar of the strip.
They give a global homeomorphism since the two formulas preserve $x$
and are bijective on their respective regions. By uniform continuity
of the old coordinate lifts on the compact closed strip, the resulting
homeomorphisms are arbitrarily close to the forgetful map in the
metric of $X_F$. This proves that every finite-stage bonding map is a
near-homeomorphism. In particular every finite stage is homeomorphic
to $B$. Exhaust $\mathbb Z$ by increasing finite sets. Their inverse
limit is $X=X_{\mathbb Z}$. Brown's inverse-limit theorem gives $X\cong B$.

Let $\pi:X\to B$ be projection. Then
$$
T(x,v,(z_i)_i)=(Sx,v+\omega,(z_{i-1})_i)
$$
is a homeomorphism lifting $R$. Points in singleton fibres are dense
upstairs. Indeed, if $(x,v)$ belongs to $D_j$, fix the prescribed
$z_j$ and take $x_n\to x$ with first coordinate outside
$\{i\alpha:i\in\mathbb Z\}$. Set $v_n=Q_j(x_n,z_j)$. The lifts of
$(x_n,v_n)$ have precisely the prescribed $j$-coordinate, and all
other coordinates converge by uniqueness of their limiting lifts.
Any closed non-empty $T$-invariant subset projects onto $B$ and must
contain these dense singleton lifts. Hence $T$ is minimal. Two
distinct points in the same fibre can differ only at one index $j$.
After $n$ forward iterates their only possible difference is at index
$j+n$, so their distance tends to zero in a product metric.
Forward-asymptotic points downstairs are equal by uniform rigidity,
which gives the converse.

It follows from the compact quotient property that a conjugacy
induces a homeomorphism of $B$ commuting with $R$ and preserving
$\bigcup_i D_i$ in both directions. The image of $(u,0,0)$ is
$R^i(pu,0,c)$ for some $p\in P$, $c\in L$, and $i\in\mathbb Z$. The induced map
and $R^iA_{p,c}$ agree on the dense $R$-orbit of $(u,0,0)$, hence
everywhere. Compose the conjugacy with $T^{-i}$ on the target.
Its base map is now $A_{p,c}$, which preserves each $D_j$. Forgetting
all coordinates except index zero is a compact quotient onto
$X_{\{0\}}\cong M\times V$. Its only nontrivial fibres are whole
$\pi$-fibres over $\bigcup_{j\ne0}D_j$. The normalised conjugacy and
its inverse respect those fibres. It therefore descends to the desired
homeomorphism $H$ at index zero.

Conversely write a single-site lift as $H(x,z)=(px,H_x(z))$.
On the full fibre product the formula
$$
(x,v,(z_i)_i)\longmapsto
           (px,v+(0,c),(H_{S^{-i}x}(z_i))_i)
$$
is a continuous lift of $A_{p,c}$ and commutes with the shift. The
corresponding formula for $H^{-1}$ supplies its inverse.

:::

:::{prf:lemma} A Borel choice of the torus phase space
:label: lem-fixed-torus-borel-family

Suppose that the quotients in {prf:ref}`prop-fixed-torus-orbit-repetition` are indexed by a standard Borel space. If their evaluation maps are Borel jointly in the parameter and the point, the resulting minimal systems can be represented by a Borel map into the homeomorphism group of a fixed infinite torus.

:::

:::{prf:proof}

For a parameter $a$ let $Q^a$ be its vertical coordinate map and let $X^a$ be the closed space
of compatible lifts at all integer times defined in the preceding proof. The incidence condition
is a countable conjunction of Borel equalities. Its sections are compact, and intersecting them
with an open subset gives $\sigma$-compact sections. The Arsenin–Kunugui theorem therefore makes
$a\mapsto X^a$ Borel for the Vietoris Borel structure. Embed their common compact ambient space
in a Hilbert cube face $Q_0\times\{0\}\subset Q_0\times[0,1]$. All the $X^a$ are $Z$-sets there.
By the extension theorem for null $Z$-sets, their copies form part of one
$\operatorname{Homeo}(Q_0\times[0,1])$-orbit in the hyperspace. The stabiliser of a fixed copy
is closed. The orbit map from the corresponding standard Borel coset space is injective and
Borel, and has Borel inverse on its image by the Lusin–Souslin theorem
({prf:ref}`thm-lusin-souslin`). A Borel coset section thus provides a Borel choice of
homeomorphisms onto $X^a$. Transporting the displayed shift by these homeomorphisms gives a
Borel family in the homeomorphism group of a fixed torus. Indeed the shift and its inverse are
restrictions of fixed ambient homeomorphisms on the common fibre-product ambient space.
Transported evaluation at each member of a fixed countable dense set is consequently Borel for
both maps, and these evaluations generate the indicated Borel structure.

:::

(sec-fixed-torus-reduction)=
## The reduction

An additional circle coordinate marks the Dirac measures supported on the input compactum. At a fixed ordinate, exactly those measures have singleton circle fibres. A conjugacy that descends to time zero must preserve this marked set.

:::{prf:theorem} The universal orbit degree on the fixed infinite torus
:label: thm-fixed-torus-conjugacy

For the fixed torus $A=\mathbb T^{\mathbb N}$ there is a Borel map $K\mapsto T_K$ from $\mathcal K(D)$ to the minimal elements of $\operatorname{Homeo}(A)$ such that
$$
K\cong L\quad\Longleftrightarrow\quad
    T_K\text{ and }T_L\text{ are topologically conjugate}.
$$
Consequently $E_{\min}(A)\sim_B E_{\mathrm{orb}}$.

:::

:::{prf:proof}

Write $U=M\times V$, $D_*=O\times\{0\}$, and let
$q:U\to U$ be the fixed single-site map of
{prf:ref}`prop-fixed-torus-primary-quotient`. Its reference family
$E_*=q^{-1}(D_*)$ is identified with $P\times\mathcal P(D)$,
where $\mathcal P(D)$ is the space of Borel probability
measures on the sampling Hilbert cube. The identification is
over $D_*$, via $k\mapsto(ku,0)$. For a compact $K$ embedded in
the chosen null $Z$-face of $D$, let $Z_K$ correspond in $E_*$
to $P\times\{\delta_z:z\in K\}$. In a bounded compatible
metric on the primary domain let
$$
a_K(w)=\min(1,d(w,Z_K)).
$$
The Dirac embedding and the reference-fibre identification are uniformly continuous on their compact domains. Hence $K\mapsto Z_K$ is continuous in the Hausdorff metric, and $K\mapsto a_K$ is continuous for the uniform norm. Use a compatible
$P$-invariant metric on the primary target and put
$s(v)=\min(1/8,d(v,D_*))$.

On the fixed torus $U\times\mathbb T$ define a secondary
quotient $p_K(w,z)=(w,b)$ by the lifted periodic graph
$$
z\in b+\theta a_K(w) D_{s(qw)}(b)\pmod1,\qquad
                                      0<\theta<1/2.
$$
On $[-1/2,1/2]$ put
$$
C_r(b)=\min\{1,\max\{0,(1+b/r)/2\}\}\qquad(r>0).
$$
At $r=0$ use the step function with filled value $[0,1]$ at zero.
Extend by $C_r(b+1)=1+C_r(b)$ and put $D_r(b)=C_r(b)-b$. At $r=0$ it
has a filled unit jump at zero. Multiplying that interval by zero gives the singleton zero. The identity map has weight
at least $1-\theta>0$, so the completed degree-one graph has strictly ordered sections at distinct ordinates. Its sections fill the range, and each $z$ determines a unique $b$. The graph is closed even when $a_K$ vanishes because
$D_r$ is uniformly bounded. This proves joint continuity in input
and phase. The $p_K$-fibre over $(w,b)$ is an interval of length
$\theta a_K(w)$ when $qw\in D_*$, $b=0$, and $a_K(w)>0$;
all other fibres are singletons.

Apply the global construction of {prf:ref}`prop-fixed-torus-orbit-repetition`
to the single-site composite
$$
Q_K=(q\times\mathrm{id}_{\mathbb T})p_K
                     : U\times\mathbb T\longrightarrow U\times\mathbb T
$$
over the minimal uniformly rigid base $(x,v,b)\mapsto(Sx,v+\beta,b+\gamma)$ of {prf:ref}`lem-fixed-torus-symmetries`. The exceptional
set is exactly $D_*\times\mathbb T$: over each $(v,b)$ with $v\in D_*$
the composite fibre projects onto the non-singleton primary
fibre $q^{-1}(v)$. For the relative near-homeomorphism assumption,
replace the secondary width $s$ by $\max(s,\varepsilon)$. This
gives a horizontal-coordinate-preserving homeomorphism converging
uniformly to $p_K$, by compactness and closedness of the ramp graph as the width tends to zero.
It agrees with $p_K$ outside any prescribed horizontal neighbourhood
of $O$ for sufficiently small $\varepsilon$, as its original
width there is bounded away from zero. Compose with a relative
homeomorphic approximation of $q\times\mathrm{id}$. By uniform
continuity of the latter quotient these compositions approximate
$Q_K$ uniformly and still agree with it off the prescribed
horizontal neighbourhood. {prf:ref}`lem-fixed-torus-borel-family` now gives a Borel family of minimal homeomorphisms on the fixed torus.

Suppose the two extensions are conjugate. {prf:ref}`prop-fixed-torus-orbit-repetition`
supplies a homeomorphism $\Psi$ between the single-site domains over
$(\bar p,R_c)$. Here $\bar p$ acts by $p$ on $M$ and fixes the $V$ coordinate, and $R_c$ is circle translation by $c$.
The $U$ coordinate of $\Psi(w,z)$ depends only on $w$. For
$qw\notin D_*$ it belongs to $q^{-1}(\bar p qw)$, a singleton,
regardless of $z$. Such $w$ are dense, since all primary points
whose horizontal time is non-zero are regular. Keeping any two
$z,z'$ fixed and taking limits gives independence everywhere.
The inverse has the same property. The resulting homeomorphism
$h:U\to U$ satisfies $qh=\bar p q$ and
$$
p_L\Psi=(h\times R_c)p_K .
$$
Each individual reference cube contains a point $w$ of positive
amplitude because $\{\delta_z:z\in K\}$ omits every non-Dirac
measure. Its secondary fibre at $b=0$ is non-singleton, forcing
the secondary fibre over $(h(w),c)$ to be non-singleton too.
The only split secondary ordinate is zero, hence $c=0$.
At each $w\in E_*$ the fibre of $p_K$ over $(w,0)$ is a singleton
exactly when $w\in Z_K$. Consequently $h[Z_K]=Z_L$. Restricting
to any single primary reference cube gives a homeomorphism of its
marked Dirac subset onto the target cube's marked Dirac subset.
This proves $K\cong L$.

Conversely, for $K\cong L$ take the measure-preserving ambient
homeomorphism $J$ and matching permutations $p$ of {prf:ref}`lem-fixed-torus-grid-matching`. The primary lift $h$ covers $\bar p$ and on
every reference cube reads $(k,\nu)\mapsto(pk,J_*\nu)$, so
$h[Z_K]=Z_L$. Lift $h\times\mathrm{id}$ across $p_K,p_L$ by
retaining the same ramp reading in each pair of matched arcs. More explicitly, if $z=b+\theta a_K(w)d$ with $d\in D_{s(qw)}(b)$, set $z'=b+\theta a_L(h(w))d$ at $h(w)$, using local real lifts. If $d$ is not determined by the source point, both coefficients vanish.
The argument and width agree because $s(\bar p v)=s(v)$.
At a positive limiting jump the graph equation determines the
source reading, while keeping that reading gives a unique target
limit even if the two heights differ. At a vanishing-height
limiting jump both amplitudes vanish, since $h[Z_K]=Z_L$, and
boundedness of the correction proves continuity there. At all
other limits the reading is unique. The same argument for $h^{-1}$
gives continuity of the inverse. This lifts $(\bar p,\mathrm{id})$
for the single-site composites, so the global extensions are
conjugate by the coordinatewise construction.

By {prf:ref}`thm-zielinski-compact-homeomorphism`, homeomorphism on $\mathcal K(D)$ has the
universal Polish group orbit degree. The reduction just constructed therefore gives
$E_{\mathrm{orb}}\le_B E_{\min}(A)$. For the reverse inequality, equip $\operatorname{Homeo}(A)$
with the uniform topology on maps and inverses. Minimality is a $G_\delta$ condition: for each
member $U$ of a countable open basis, finitely many integer translates of $U$ must cover $A$,
and this condition is open by compactness. The conjugation action on this invariant Polish
subspace has orbit relation $E_{\min}(A)$.

:::

:::{prf:corollary} Equality modulo null sequences
:label: cor-fixed-torus-null-sequences

Equality modulo null sequences on $\mathbb R^{\mathbb N}$ is Borel reducible to conjugacy of minimal homeomorphisms of $\mathbb T^{\mathbb N}$.

:::

:::{prf:proof}

The Banach space $c_0$ of real null sequences, with the supremum norm, is an abelian Polish group. Its addition action on $\mathbb R^{\mathbb N}$ with the product topology is continuous. Its orbits are exactly the classes for equality modulo null sequences. Apply {prf:ref}`thm-fixed-torus-conjugacy`.

:::

% history

Rotations of the circle, and the homeomorphisms of the circle with a dense orbit, were
classified by Poincaré by means of the rotation number ({prf:ref}`thm-poincare-classification`), as Vejnar and Peng recall
{cite:p}`vejnarClassificationComplexityChaotic2026, pengAnticlassificationTheoremMinimal2025`.
For minimal homeomorphisms of other compact spaces no comparable classification is to be
expected. Li and Peng proved that conjugacy of all minimal systems on compact metric spaces
cannot be classified by countable structures, and they record a conjecture of Sabok, that this
relation has the universal degree of Polish group actions (Section 1 of
{cite}`daiBorelComplexityConjugacy2026`). The conjecture concerns systems whose phase spaces
vary. A preprint of Dai, Deng, Shi, Wu, and Yang of December 2026 proves it, by means of
equal-measure partitions, Hall's theorem, and finite permutations (Theorem 1.1 and Lemma 3.6 of
{cite}`daiBorelComplexityConjugacy2026`).

The question for a fixed space is due to Vejnar, who had proved with Bruin that conjugacy of all
homeomorphisms of the Hilbert cube has the universal degree {cite:p}`BruinVejnar2023`. In a
seminar talk of 2024 Vejnar suggested the infinite torus as phase space for minimal systems
(slide 14 of {cite}`vejnarHowComplexTopological2024`), and then asked for the degree of
conjugacy of its minimal homeomorphisms (Question 1.2 of
{cite}`vejnarClassificationComplexityChaotic2026`). {prf:ref}`thm-fixed-torus-conjugacy` answers
this question. The theorem, with the construction on the fixed torus, is due to
LogicArtificialis, in a research manuscript of 11 December 2026 that has not been refereed
{cite:p}`LogicArtificialisFixedTorus2026`. For the torus of dimension two, Peng had shown in a
preprint of 2025 that equality modulo $c_0$ reduces to conjugacy of minimal homeomorphisms, so
that they cannot be classified by countable structures (Theorems 6.9 and 6.10 of
{cite}`pengAnticlassificationTheoremMinimal2025`); {prf:ref}`cor-fixed-torus-null-sequences` is
the analogue for the infinite torus.

The proof reduces from the homeomorphism relation of compact metric spaces, whose universality
was proved by Zielinski in 2016 (Theorem 1 of {cite}`Zielinski2016`). The extension theorem for
null $Z$-sets of the Hilbert cube is due to Oxtoby and Prasad (Theorem 4 of
{cite}`oxtobyHomeomorphicMeasuresHilbert1978`), and the theorem on inverse limits to Brown
(Theorem 4 of {cite}`brownApplicationsApproximationTheorem1960`). The method of
{prf:ref}`lem-fixed-torus-symmetries`, which finds minimal skew products by the Baire category
theorem, is that of Glasner and Weiss (Theorem 1 of
{cite}`GlasnerWeiss1979MinimalSkewProducts`). The facts on Borel sets with compact sections and
on Borel selectors are quoted from the book of Kechris {cite:p}`Kechris1995`.
