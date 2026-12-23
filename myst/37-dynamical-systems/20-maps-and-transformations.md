(sec-maps-transformations)=
# Universal minimal flows of groups of continuous maps

When a compact group $K$ is path-connected, continuous maps from a Tychonoff space $X$ to $K$
can take any finitely many prescribed values, so the group $C_p(X,K)$ of continuous maps with
the topology of pointwise convergence is dense in $K^X$, and its universal minimal flow is $K^X$
({prf:ref}`prop-ea-normal`). This entry treats this computation ({prf:ref}`thm-lupini-cp`) and
its variants: maps vanishing on a closed set, compact Lie groups that are not connected,
projective quotients, sections of bundles, real-analytic, Lipschitz, compactly supported, and
holomorphic maps, and the unitary groups of one-dimensional NCCW algebras. Groups of measurable
maps, with convergence in measure, are treated in [](#sec-measurable-umf).

(sec-pw-umf)=
## Pointwise convergence

:::{prf:theorem} Continuous maps with pointwise convergence
:label: thm-lupini-cp

Let $X$ be a Tychonoff space and $K$ a compact path-connected topological
group, and let $C_p(X,K)$ be the group of continuous maps $X\to K$, with
pointwise multiplication and the topology of pointwise convergence. Then
$M(C_p(X,K))\cong K^X$, with $C_p(X,K)$ acting by left translation.
:::

:::{prf:proof}
Fix distinct points $x_1,\ldots,x_m\in X$ and values $k_1,\ldots,k_m\in K$.
Complete regularity supplies continuous functions $\psi_i\colon X\to[0,1]$ with
$\psi_i(x_i)=1$ and $\psi_i(x_j)=0$ for $j\neq i$. Choose paths
$c_i\colon[0,1]\to K$ from the identity to $k_i$. Then

$$
f(x)=\prod_{i=1}^m c_i(\psi_i(x))
$$

is continuous and $f(x_i)=k_i$ for every $i$. So $C_p(X,K)$ is dense in $K^X$,
whose topology induces the pointwise topology, and part (2) of
{prf:ref}`prop-ea-normal` gives $M(C_p(X,K))\cong K^X$.
:::

:::{prf:remark}
:label: rem-lupini-cp

The argument of {prf:ref}`thm-lupini-cp` computes, for the pointwise topology,
the universal minimal flows of path, loop, and gauge groups of compact Lie groups;
in the finer natural topologies of path and loop groups the same compact group is
still a factor of the universal minimal flow, which is therefore not metrizable
when the target group has nontrivial identity component.
:::

:::{prf:theorem}
:label: thm-pw-cp-umf

Let $X$ be a Tychonoff space, let $K$ be a compact path-connected topological
group, let $A\subseteq X$ be closed, and let

$$
C_p(X,A;K)=\{f\in C(X,K):f|_A=e\},
$$

with its pointwise topology. Then

$$
M(C_p(X,A;K))\cong K^{X\setminus A},
$$

the coordinates on $A$ being fixed at the identity.
:::

:::{prf:proof}
In the proof of {prf:ref}`thm-lupini-cp`, take the separating functions
$\psi_i$ to vanish on the closed set $A$ as well as at the other prescribed
points. The same construction gives density in the closed subgroup of $K^X$ whose
coordinates on $A$ are the identity, which is therefore the compact completion of
$C_p(X,A;K)$, and part (2) of {prf:ref}`prop-ea-normal` applies.
:::

The connectedness assumption can be removed if one records the Boolean
information carried by the components. For a Tychonoff space $X$, write
$x\sim_{\mathrm{clop}}y$ when every clopen subset of $X$ contains either
both $x,y$ or neither of them. Thus the equivalence classes are the
quasi-components of $X$. If $A\subseteq X$, put

$$
 \operatorname{bcl}_X(A)
 =\bigcap\{U\subseteq X:U\text{ is clopen and }A\subseteq U\},
$$

with $\operatorname{bcl}_X(\varnothing)=\varnothing$. We call this the
Boolean hull of $A$.

Let $K$ be a compact Lie group, let $q_0:K\to K/K_0$ be the component
quotient, and define

$$
\begin{aligned}
 \mathcal B_X(K)
 &=\{u\in K^X:q_0(u(x))=q_0(u(y))
          \text{ whenever }x\sim_{\mathrm{clop}}y\},\\
 \mathcal B_{X,A}(K)
 &=\{u\in\mathcal B_X(K):u|_A=e,\quad
       q_0(u(x))=K_0\text{ for }x\in\operatorname{bcl}_X(A)\}.
\end{aligned}
$$

:::{prf:theorem}
:label: thm-pw-cp-disconnected-umf

Let $X$ be Tychonoff and let $K$ be a compact Lie group, not necessarily
connected. Then

$$
 M(C_p(X,K))\cong\mathcal B_X(K).
$$

If $A\subseteq X$ is closed, then

$$
 M(C_p(X,A;K))\cong\mathcal B_{X,A}(K).
$$

In particular, the completion is $K^X$ whenever the quasi-components of
$X$ are singletons, and it is the subgroup of $K^X$ with globally
constant component coordinate whenever $X$ is connected.
:::

:::{prf:proof}
Every continuous map from $X$ to the finite discrete group $K/K_0$ is
locally constant. Its pointwise closure consists exactly of the functions
$c:X\to K/K_0$ which are constant on the
$\sim_{\mathrm{clop}}$-classes.
Indeed, finitely many distinct classes can be separated by a finite clopen
partition. In the relative case the locally constant maps which equal $K_0$
on $A$ have as their pointwise closure the functions which, in addition,
equal $K_0$ on $\operatorname{bcl}_X(A)$. To see the converse, separate
each of the finitely many points outside the Boolean hull from $A$ by a
clopen set, and refine these sets together with the pairwise separating
clopen sets to a finite clopen partition.

It remains to interpolate inside the components. Fix finitely many points
$x_1,\ldots,x_m$ and target values prescribed by an element of the displayed
compact group. Choose a locally constant component map with the required
values and, in the relative case, equal to $K_0$ on $A$. Choose one
representative of every component of $K$, taking the representative of
$K_0$ to be $e$; composition gives a continuous preliminary map
$f_0:X\to K$. For each $x_i\notin A$, the correction
$f_0(x_i)^{-1}u(x_i)$ lies in the connected compact Lie group $K_0$.
Choose a path in $K_0$ from $e$ to this correction and a continuous scalar
function which is one at $x_i$ and zero on $A$ and at the other prescribed
points. Multiplying the resulting corrections into $f_0$ gives a continuous
map, equal to $e$ on $A$ in the relative case, with all the prescribed
values. Thus the evaluation images are dense in the stated compact groups,
which are their compact group completions. Apply
{prf:ref}`prop-ea-normal`.
:::

There is also a projective version. If $Z\leq K$ is closed and central,
write $\Delta Z$ for the compact subgroup of constant $Z$-valued maps.

:::{prf:corollary}
:label: cor-pw-projective-cp-umf

With the quotient of the pointwise topology,

$$
 M\bigl(C_p(X,K)/\Delta Z\bigr)
 \cong \mathcal B_X(K)/\Delta Z.
$$

For connected $K$, this reduces to $K^X/\Delta Z$.
:::

:::{prf:proof}
The completion of the quotient by the compact subgroup $\Delta Z$ is the
quotient of the compact completion by $\Delta Z$. The result follows from
{prf:ref}`thm-pw-cp-disconnected-umf` and
{prf:ref}`prop-ea-normal`.
:::

There is a bundle version. Let $\mathcal H\to X$ be a locally trivial bundle
of topological groups with typical fibre $K$, and let
$\Gamma_p(X,\mathcal H)$ be its continuous-section group with pointwise
convergence.

:::{prf:corollary}
:label: cor-pw-topological-section-umf

Let $X$ be paracompact Hausdorff and let $\mathcal H\to X$ be a locally
trivial bundle of compact path-connected groups. Then

$$
M(\Gamma_p(X,\mathcal H))
 \cong\prod_{x\in X}\mathcal H_x.
$$

If $A\subseteq X$ is closed, the section group fixed at the identity on
$A$ has universal minimal flow

$$
\prod_{x\in X\setminus A}\mathcal H_x.
$$
:::

:::{prf:proof}
Given finitely many base points, choose pairwise disjoint trivializing
neighbourhoods. In each neighbourhood, a scalar function which is one at the
chosen point and zero off the neighbourhood, composed with a path in the fibre
from the identity to the prescribed value, gives a local section which patches
with the identity section. Multiplying the finitely many local sections proves
density in the displayed fibre product. If the section must be the identity on
$A$, choose the scalar functions to vanish on $A$. Apply
{prf:ref}`prop-ea-normal`.
:::

The finite-interpolation principle also applies to a regularity class which
does not contain the smooth maps.

:::{prf:corollary}
:label: cor-pw-analytic-mapping-umf

Let $X$ be a compact real-analytic manifold and let $K$ be a connected
compact Lie group. With the topology of pointwise convergence,

$$
M(C^\omega(X,K))\cong K^X.
$$
:::

:::{prf:proof}
By the real-analytic embedding theorem, choose a real-analytic
embedding $j:X\to\mathbb R^N$. For distinct
$x_1,\ldots,x_m$, ordinary polynomial interpolation on the finite subset
$\{j(x_1),\ldots,j(x_m)\}$ gives polynomials $p_i$ with
$p_i(j(x_r))=\delta_{ir}$. Given $k_i\in K$, choose
$A_i\in\mathfrak k$ with $\exp(A_i)=k_i$; the exponential map is
surjective for connected compact Lie groups. The real-analytic map

$$
x\longmapsto\prod_{i=1}^m
 \exp\bigl(p_i(j(x))A_i\bigr)
$$

takes the prescribed values. Hence $C^\omega(X,K)$ is dense in $K^X$,
and the conclusion follows from {prf:ref}`prop-ea-normal`.
:::

The same argument applies to metric regularity classes which permit finite
scalar interpolation. Fix a compatible bi-invariant Riemannian metric on a
compact connected Lie group $K$. For a metric space $X$, write
$\operatorname{Lip}_p(X,K)$ for all Lipschitz maps with pointwise
convergence, and, for $0<\gamma\leq1$, define
$C_p^{0,\gamma}(X,K)$ analogously.

:::{prf:corollary}
:label: cor-pw-lipschitz-mapping-umf

Let $X$ be any metric space and let $K$ be a compact connected Lie group.
Then

$$
 M(\operatorname{Lip}_p(X,K))\cong K^X,
 \qquad
 M(C_p^{0,\gamma}(X,K))\cong K^X
 \quad(0<\gamma\leq1).
$$
:::

:::{prf:proof}
On a finite subset $\{x_1,\ldots,x_m\}\subseteq X$, choose bounded
Lipschitz functions $\psi_i:X\to[0,1]$ with
$\psi_i(x_j)=\delta_{ij}$. Given $k_i\in K$, choose
$A_i\in\mathfrak k$ with $\exp(A_i)=k_i$. Then

$$
 x\longmapsto\prod_{i=1}^m\exp(\psi_i(x)A_i)
$$

is Lipschitz and takes the prescribed values. A bounded Lipschitz map is
$\gamma$-Hölder for every $0<\gamma\leq1$, after changing the constant.
Thus both evaluation images are dense in $K^X$, and
{prf:ref}`prop-ea-normal` applies.
:::

There is also a topological compact-support version, extending {prf:ref}`thm-lupini-cp`.  Write $C_{c,p}(X,K)$ for the group of continuous
maps $f:X\to K$ that equal the identity outside a compact subset of $X$,
equipped with the topology of pointwise convergence.

:::{prf:corollary}
:label: cor-pw-lch-compact-support-umf

Let $X$ be locally compact Hausdorff and let $K$ be a compact
path-connected topological group. With pointwise convergence,

$$
 M(C_{c,p}(X,K))\cong K^X.
$$
:::

:::{prf:proof}
Given finitely many points, local compactness and complete regularity provide
scalar separating functions with compact support. Composing them with paths
in $K$ and multiplying as in the proof of {prf:ref}`thm-lupini-cp` realises every
finite prescription. Hence the compact completion is $K^X$, and part (2) of
{prf:ref}`prop-ea-normal` applies.
:::

Finite interpolation has a holomorphic form as well. If $S$ is a Stein
manifold and $T$ is a complex Lie group, write
$\mathcal O_p(S,T)$ for the holomorphic mapping group with pointwise
convergence.

:::{prf:theorem}
:label: thm-pw-holomorphic-mapping-umf

Let $S$ be a Stein manifold and let $T$ be a connected compact complex Lie
group. Then

$$
 M(\mathcal O_p(S,T))\cong T^S.
$$

If $Z\leq T$ is closed and central, then

$$
 M(\mathcal O_p(S,T)/\Delta Z)\cong T^S/\Delta Z.
$$
:::

:::{prf:proof}
A connected compact complex Lie group $T$ is abelian. Indeed, the
holomorphic matrix entries of its adjoint representation are constant by
compactness, so its Lie algebra is abelian; connectedness then gives the
assertion for $T$. Its exponential map is onto, since its image is an open
subgroup. Fix distinct $x_1,\ldots,x_m\in S$. Holomorphic separability of
the Stein manifold supplies functions $h_j$ with
$h_j(x_i)=\delta_{ij}$: for each $i\ne j$, normalise a separating
function to be zero at $x_i$ and one at $x_j$, and take the product over
$i$. Given $t_j\in T$, choose $v_j$ in its Lie algebra with
$\exp(v_j)=t_j$. Then

$$
 x\longmapsto\exp\!\left(\sum_{j=1}^m h_j(x)v_j\right)
$$

is a holomorphic interpolant. Thus $\mathcal O_p(S,T)$ is dense in
$T^S$, and {prf:ref}`prop-ea-normal` and the compact central
quotient give the two formulas. The Oka interpolation theorem provides a more general route, but is unnecessary
under the present compact-target hypotheses.
:::

These regularity examples are applications of finite interpolation and the
precompact-flow calculation of {prf:ref}`prop-ea-normal`.

(sec-nccw-umf)=
## Unitary groups of one-dimensional NCCW algebras

Let $E$ and $F$ be finite-dimensional unital $C^*$-algebras, let

$$
\phi=(\phi_0,\phi_1):E\longrightarrow F\oplus F
$$

be a unital $*$-homomorphism, and consider the one-dimensional NCCW algebra

$$
A=\{(p,u)\in C(I,F)\oplus E:(p(0),p(1))=\phi(u)\}.
$$

Write

$$
\phi_{\mathrm U}=\phi|_{\mathrm U(E)}:
\mathrm U(E)\longrightarrow\mathrm U(F)\times\mathrm U(F),
$$

and put

$$
\mathcal B_A=
\left\{(x,u)\in\mathrm U(F)^I\times\mathrm U(E):
 (x(0),x(1))=\phi_{\mathrm U}(u)\right\}.
$$ (eq-pw-nccw-pointwise-completion)

Equip $\mathrm U(A)$ with the pointwise topology induced by the
$\mathrm U(E)$-coordinate and by all evaluations of the path coordinate.

:::{prf:proposition}
:label: prop-pw-nccw-umf

The compact group $\mathcal B_A$ is the group completion and universal
minimal flow of pointwise-topological $\mathrm U(A)$:

$$
M(\mathrm U(A),\tau_{\mathrm{pw}})\cong\mathcal B_A.
$$

For the norm topology, $\mathcal B_A$ is a compact minimal
$\mathrm U(A)$-flow, and hence there is a factor map

$$
M(\mathrm U(A)_{\|\cdot\|})\longrightarrow\mathcal B_A.
$$

If the fibre algebra $F$ is nonzero, as in the standard unital
one-dimensional NCCW convention, then
$M(\mathrm U(A)_{\|\cdot\|})$ is nonmetrizable.
:::

:::{prf:proof}
The space $\mathcal B_A$ is the fibre product of the endpoint homomorphism
$\mathrm U(F)^I\to\mathrm U(F)\times\mathrm U(F)$ and
$\phi_{\mathrm U}$, so it is a closed subgroup of the compact group
$\mathrm U(F)^I\times\mathrm U(E)$.

The finite-dimensional group $\mathrm U(F)$ is a finite product of connected
unitary groups. Given $(x,u)\in\mathcal B_A$ and finitely many coordinates,
add $0$ and $1$ to the coordinate set, and join the prescribed values in
their order by continuous paths in $\mathrm U(F)$, retaining the endpoint
values prescribed by $\phi_{\mathrm U}(u)$. This gives
$(p,u)\in\mathrm U(A)$ agreeing with $(x,u)$ at the selected coordinates.
Hence $\mathrm U(A)$ is dense in $\mathcal B_A$, and
{prf:ref}`prop-ea-normal` proves both the pointwise calculation and the
norm-topological factor assertion.

Taking $u=1_E$ and fixing the endpoint coordinates at $1_F$ gives a closed
copy of $\mathrm U(F)^{(0,1)}$ in $\mathcal B_A$. Since $F$ is a
nonzero unital finite-dimensional $C^*$-algebra under the stated
convention, $\mathrm U(F)$ is
nontrivial, and this product is nonmetrizable. Since a Hausdorff continuous
image of a compact metrizable space is metrizable, the displayed factor map
forces $M(\mathrm U(A)_{\|\cdot\|})$ to be nonmetrizable.
:::

:::{prf:remark}
:label: rem-pw-nccw-pointwise-coordinate

Including the $\mathrm U(E)$-coordinate in $\tau_{\mathrm{pw}}$ is
essential. If the topology is induced only by evaluations of the path
coordinate, then the compact kernel $\ker(\phi_{\mathrm U})$ is not
separated; the Hausdorff quotient instead completes to

$$
\{x\in\mathrm U(F)^I:
  (x(0),x(1))\in\phi_{\mathrm U}(\mathrm U(E))\}.
$$

{prf:ref}`prop-pw-nccw-umf` identifies $\mathcal B_A$ only as a
factor in the norm topology, not as the full norm-topological universal
minimal flow.
:::

% history

Groups of continuous maps into a topological group have been studied for what they say about the
space on which the maps are defined. In 2007 Hernández and Ródenas treated the question which
homomorphisms between two groups of continuous maps come from a continuous map between the
spaces {cite:p}`HernandezRodenas2007`. They assume that a map can take any prescribed value at a
point and be trivial on a given closed set that does not contain the point, and note that this
is so when the target group is path-connected (Definition 2.1 and Remark 2.2 of
{cite}`HernandezRodenas2007`); the density of $C_p(X,K)$ in $K^X$ is implicit in this condition.
Shakhmatov and Spěvák considered in 2010 the topology of pointwise convergence, and the
properties of the space that the topological group $C_p(X,G)$ determines
{cite:p}`ShakhmatovSpevak2010`. The completion of $C_p(X,G)$ is explicit in their paper (proof
of Theorem 3.3, equation (10) of {cite}`ShakhmatovSpevak2010`).

The universal minimal flow of a dense subgroup of a compact group is that compact group
({prf:ref}`prop-ea-normal`). So {prf:ref}`thm-lupini-cp` is a consequence of these results, as
is recorded in a preprint of Lupini posted on Zenodo in 2026, which has not been refereed
{cite:p}`LupiniPointwise2026`. The proof given here is that of Theorem 2.7 of
{cite}`LupiniPointwise2026`. All the other computations of this section, from maps that vanish
on a closed set to holomorphic maps and unitary groups, are from the same preprint, with the
path, loop, and gauge groups of {prf:ref}`rem-lupini-cp` (Section 2.1 of
{cite}`LupiniPointwise2026`). They rest on the interpolation of finitely many values. The
preprint claims neither a new principle of interpolation nor priority for every formulation.

Two theorems of analytic geometry stand behind the variants. Grauert proved in 1958 that
real-analytic manifolds embed in Euclidean spaces {cite:p}`Grauert1958`, which
{prf:ref}`cor-pw-analytic-mapping-umf` uses. Forstnerič and Prezelj extended holomorphic maps
from closed complex subvarieties of Stein manifolds in 2001 (Theorem 1.1 of
{cite}`ForstnericPrezelj2001`), generalising results of Grauert and of Forster and Ramspott;
this is the more general route mentioned in the proof of
{prf:ref}`thm-pw-holomorphic-mapping-umf`. The one-dimensional NCCW algebras of
[](#sec-nccw-umf) are C*-algebras with a cell structure. Eilers, Loring, and Pedersen proved in
1998 that they are semiprojective {cite:p}`EilersLoringPedersen1998`; the pullbacks of
C*-algebras, by which they are defined, are the subject of a paper of Pedersen of 1999
{cite:p}`Pedersen1999`.
