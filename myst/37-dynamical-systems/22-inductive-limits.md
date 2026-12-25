(sec-inductive-limits)=
# Inductive limits of compact Lie groups

Increasing unions of compact Lie groups, such as the infinite unitary group,
can carry several natural group topologies, and extreme amenability depends on
the choice. Concentration of measure gives extreme amenability for coarser
operator topologies ([](#sec-gromov-milman)), such as the trace norm
({prf:ref}`thm-lupini-trace-class`); for the finest topology, the final
topology, the answer is negative. This page treats the dynamics of these groups
with the final topology: they act without fixed points on compact metrizable
spaces, their universal minimal flows are not metrizable, and they admit no free
action on a compact space, although their universal minimal flows are free on a
large set.

:::{prf:definition} Final topology
:label: def-final-topology

Let $K_1\subseteq K_2\subseteq\cdots$ be compact Lie groups, each a closed
subgroup of the next. The *final topology* on $G=\bigcup_nK_n$ declares
$A\subseteq G$ open if and only if $A\cap K_n$ is open in $K_n$ for every $n$.
It is a Hausdorff group topology. For the standard block embeddings
$u\mapsto\mathrm{diag}(u,1)$ this defines the groups $SU(\infty)$,
$SO(\infty)$, $Sp(\infty)$, $U(\infty)$, and $O(\infty)$.
:::

{prf:ref}`thm-union-locally-compact-groups` proves that the final topology is a Hausdorff
group topology, more generally for increasing unions of locally compact groups. The groups
of {prf:ref}`def-final-topology` are $k_\omega$-groups in the sense of [](#sec-k-omega-groups).

For a compact Lie group $K$, write $K^0$ for its identity component. Since
$K/K^0$ is finite and an abelian identity component is a torus (the trivial
group allowed as a zero-dimensional torus), a compact Lie group $K$ is solvable
exactly when $K^0$ is abelian and $K/K^0$ is solvable. The symbols
$\operatorname{SU}(\infty)$, $\operatorname{SO}(\infty)$, $\operatorname{Sp}(\infty)$,
$\operatorname{U}(\infty)$, and $\operatorname{O}(\infty)$ denote the increasing unions
$\varinjlim\operatorname{SU}(n)$, and so on, with the final topology for the
standard block embeddings ({prf:ref}`def-final-topology`), unless another
topology is specified.

(sec-ind-inverse)=
## Inverse limits of compact actions

The following construction needs no smoothness.

:::{prf:lemma}
:label: lem-ind-inverse-action

Let $G=\bigcup_{n\ge1}K_n$ be a topological group with the final
topology for an increasing sequence of topological groups. Suppose
that $X_n$ is a nonempty compact Hausdorff $K_n$-space and that

$$
p_n:X_{n+1}\longrightarrow X_n
$$

is continuous and $K_n$-equivariant, where the action on $X_{n+1}$ is
restricted from $K_{n+1}$. Then $X=\varprojlim(X_n,p_n)$ is a nonempty
compact Hausdorff $G$-space. The projection $X\to X_n$ is
$K_n$-equivariant. If every $X_n$ is metrizable, so is $X$.
:::

:::{prf:proof}
The compatibility equations $p_n(x_{n+1})=x_n$ define closed subsets
of the compact product $\prod_nX_n$. Every finite collection of these
equations is satisfiable: choose the largest relevant coordinate and
apply the bonding maps downwards, then fill later coordinates
arbitrarily. The finite intersection property gives $X\ne\varnothing$.
This argument does not require any bonding map to be surjective.

For $n<m$, write $p_{n,m}=p_n\circ\cdots\circ p_{m-1}$, and set
$p_{m,m}=\operatorname{id}$. If $g\in K_m$, define

$$
(g\cdot x)_n=
\begin{cases}
g\cdot x_n,&n\ge m,\\
p_{n,m}(g\cdot x_m),&n<m.
\end{cases}
$$ (eq-ind-tail-action)

For $n\ge m$, equivariance of $p_n$ preserves the compatibility
equations. At earlier coordinates compatibility follows by composition.
If $r\ge m$, then for $m\le n\le r$,

$$
p_{n,r}(g\cdot x_r)=g\cdot p_{n,r}(x_r)=g\cdot x_n.
$$

Thus the formula is independent of the chosen stage containing $g$.
To check the action law, choose a common stage containing two given
group elements and use the action law on all later coordinates;
earlier coordinates follow by applying the bonding maps.

For a fixed $m$, every coordinate of the map $K_m\times X\to X$ in
{eq}`eq-ind-tail-action` is continuous. Hence each stage action is
jointly continuous and induces a continuous homomorphism

$$
\rho_m:K_m\longrightarrow\operatorname{Homeo}(X),
$$

where $\operatorname{Homeo}(X)$ has the compact-open topology. For completeness,
if $C\subseteq X$ is compact, $U\subseteq X$ is open, and
$g_0C\subseteq U$, joint continuity and compactness of $C$ give a
neighbourhood $V$ of $g_0$ with $VC\subseteq U$. This proves
continuity for the subbasic compact-open sets.

The maps $\rho_m$ agree on overlaps, and finality makes the assembled
homomorphism $\rho:G\to\operatorname{Homeo}(X)$ continuous. Evaluation
$\operatorname{Homeo}(X)\times X\to X$ is continuous because $X$ is compact
Hausdorff. Therefore the action of $G$ is jointly continuous.
Projection to $X_n$ is $K_n$-equivariant by the formula. Finally, a
closed subspace of a countable product of compact metrizable spaces
is compact metrizable.
:::

:::{prf:remark}
:label: rem-ind-remark-1

Joint continuity above follows by passing through $\operatorname{Homeo}(X)$.
It is not inferred merely from continuity of individual orbit maps.
:::

(sec-ind-oliver)=
## Actions on disks and the general obstruction

For a compact Lie group $K$, define

$$
\mathcal F(K)=\{H\le K:H\text{ is closed},\ H^0\text{ is a torus},
\ H/H^0\text{ is solvable}\}.
$$ (eq-ind-family)

Equivalently, $\mathcal F(K)$ is the family of closed solvable subgroups of
$K$: a compact Lie group $H$ is solvable if and only if $H^0$ is a torus
and $H/H^0$ is solvable. The condition is intrinsic to $H$. In
particular, if $K\le L$ is a closed subgroup inclusion, then for every
closed $H\le K$,

$$
H\in\mathcal F(K)\quad\Longleftrightarrow\quad H\in\mathcal F(L).
$$ (eq-ind-intrinsic)

:::{prf:theorem} Disks with prescribed fixed-point sets
:label: thm-ind-oliver

For every compact Lie group $K$, there is a smooth action on a compact
disk $D_K$ such that, for every closed subgroup $H\le K$,

$$
D_K^H\text{ is a disk if }H\in\mathcal F(K),
\qquad D_K^H=\varnothing\text{ otherwise}.
$$ (eq-ind-fixed-sets)
:::

:::{prf:proof}

The two assertions from which the theorem follows are given here without proof. A compact Lie group is *$p$-toral*
if its identity component is a torus and its component group is a
$p$-group, and *prime toral* if it is $p$-toral for some prime $p$. A family $\mathcal G$ of closed subgroups is
*separating* if, for every pair $H\trianglelefteq L$ of closed
subgroups with $L/H$ prime toral, either both $H$ and $L$ lie in
$\mathcal G$ or neither does; *closed* refers to the Hausdorff
topology on the space of closed subgroups, not to closure under passage
to subgroups. The first assertion is that {eq}`eq-ind-family` is a closed
separating family. It is nonempty because it contains the trivial
subgroup, and it is conjugation invariant because its defining condition
is intrinsic. The second assertion is that a nonempty, conjugation invariant, closed separating
family is realised by a smooth action of $K$ on a disk. For $\mathcal F(K)$ this gives precisely
{eq}`eq-ind-fixed-sets`.
:::

:::{prf:lemma}
:label: lem-ind-bonding

If $K\le L$ are compact Lie groups and $D_K,D_L$ are chosen as in
{prf:ref}`thm-ind-oliver`, there is a continuous $K$-equivariant map
$D_L\to D_K$.
:::

:::{prf:proof}
The restricted smooth action of $K$ on $D_L$ admits a $K$-CW
structure, by equivariant triangulation for smooth compact Lie group
actions, including the boundary case.
There are two notions of an equivariant CW complex, which differ in
general; they agree for a
smooth compact manifold, and all that is used below is the decomposition
into equivariant cells $K/H\times B^q$ with closed stabilisers $H$.
For a cell stabiliser $H$, the fixed set $D_L^H$ is nonempty. Hence
$H\in\mathcal F(L)$, and {eq}`eq-ind-intrinsic` gives $H\in\mathcal F(K)$.

Construct the map cell by cell. On a zero-dimensional equivariant
cell $K/H$, choose a point of the nonempty space $D_K^H$.
For a cell $K/H\times B^q$ with $q>0$, an equivariant map already
defined on its boundary is determined by a map
$\partial B^q\to D_K^H$. Since $D_K^H$ is contractible, this map
extends over $B^q$. The weak topology of the equivariant CW structure
gives a continuous map on the whole space. The resulting map need not
be surjective; {prf:ref}`lem-ind-inverse-action` does not require
surjective bonding maps.
:::

:::{prf:remark}
:label: rem-ind-remark-2

The two $K$-disks in {prf:ref}`lem-ind-bonding` have exactly the same
fixed-set prescription. In fact two
disk actions corresponding to the same family are equivariantly homotopy
equivalent; this is stated here without proof. The cellular proof above spells out the
existence of the map needed here.
:::

The proof of {prf:ref}`thm-lupini-inductive` below uses the full fixed-set prescription in
{prf:ref}`thm-ind-oliver` to provide equivariant maps between successive disks; an inverse limit
({prf:ref}`lem-ind-inverse-action`) then carries the action of the whole union. The existence of
a fixed-point-free disk for each stage would not by itself provide those maps.
{prf:ref}`prop-ind-obstructing-observables` gives a finite-observable version of the
obstruction.

:::{prf:theorem} Actions without fixed points
:label: thm-lupini-inductive

Let $G=\bigcup_nK_n$ have the final topology, and suppose that, for some $j$,
the identity component $K_j^0$ is nonabelian or the finite group $K_j/K_j^0$
is not solvable; equivalently, $K_j$ is not solvable, since a compact
connected solvable Lie group is a torus. Then $G$ acts continuously on a
nonempty compact metrizable space $X$ in which no point is fixed by $K_j$. In
particular, $G$ is not extremely amenable.
:::

:::{prf:proof}
Discarding the finitely many stages before $K_j$ does not change the
union or its final topology. Choose $D_n=D_{K_n}$ for $n\ge j$.
{prf:ref}`lem-ind-bonding` provides $K_n$-equivariant maps
$p_n:D_{n+1}\to D_n$. {prf:ref}`lem-ind-inverse-action` yields a
nonempty compact metrizable $G$-space

$$
X=\varprojlim_{n\ge j}(D_n,p_n).
$$

By hypothesis $K_j\notin\mathcal F(K_j)$, so
$D_j^{K_j}=\varnothing$. The $K_j$-equivariant projection $X\to D_j$
implies $X^{K_j}=\varnothing$, and therefore $X^G=\varnothing$.
:::

:::{figure} ../../figures/inverse-limit-disks.svg
:name: fig-inverse-limit-disks
:figclass: enc-figure
:alt: The disks D_j, D_(j+1), D_(j+2) with the groups K_n acting on them and the maps p_n between them, their inverse limit X with the action of G, and the projection from X to D_j
:width: 100%

The proof of {prf:ref}`thm-lupini-inductive`. {prf:ref}`lem-ind-bonding` gives $K_n$-equivariant maps $p_n\colon D_{n+1}\to D_n$ between the disks $D_n=D_{K_n}$ of {prf:ref}`thm-ind-oliver`, and {prf:ref}`lem-ind-inverse-action` makes $X=\varprojlim_{n\ge j}(D_n,p_n)$ a nonempty compact metrizable $G$-space whose projection to $D_j$ is $K_j$-equivariant. Since $D_j^{K_j}=\varnothing$, also $X^{K_j}=\varnothing$, and therefore $X^G=\varnothing$. (Illustration added for the encyclopaedia.)
:::

:::{prf:remark}
:label: rem-lupini-inductive

In particular $SU(\infty)$, with the final topology, is not extremely amenable. The proof of
{prf:ref}`thm-lupini-inductive` uses smooth actions of compact Lie
groups on disks with prescribed fixed-point sets, joined into an inverse
system of equivariant maps. For $U(\infty)$ and $O(\infty)$ the determinant
already gives a nontrivial compact quotient. The theorem does not cover the case of solvable stages: if every $K_n$ is solvable and $G$ is minimally
almost periodic, is $G$ extremely amenable?
:::

:::{prf:remark}
:label: rem-ind-sharpness

The hypothesis of {prf:ref}`thm-lupini-inductive` says exactly that some stage is
not solvable, and it cannot be dropped from the present method. Let $K$ be
a solvable compact Lie group. The trivial subgroup lies in $\mathcal F(K)$, and
$K^0$ is a torus and therefore prime toral, so the separating property
places $K^0$ in $\mathcal F(K)$. The finite solvable group $K/K^0$ has a chief
series with elementary abelian factors; pulling it back gives a chain
$K^0=N_0\trianglelefteq\cdots\trianglelefteq N_m=K$ with each $N_{i+1}/N_i$
a finite elementary abelian $p$-group, hence prime toral. Applying the
separating property along the chain gives $K\in\mathcal F(K)$, so the disk of
{prf:ref}`thm-ind-oliver` satisfies $D_K^K\ne\varnothing$. This does
not say that a solvable compact Lie group admits no fixed-point-free smooth
action on a disk, only that no such action has all of its subgroup fixed
sets disks or empty.
:::

When every stage is solvable, extreme amenability can still fail for
unrelated reasons. For $G=\bigcup_n\mathbb T^n$ with the standard inclusions the
first coordinate $z\mapsto z_1$ is compatible with the inclusions and
defines a continuous surjective homomorphism $G\to\mathbb T$, so $G$ acts on $\mathbb T$
without a fixed point. This obstruction is absent as soon as $G$ is
minimally almost periodic.

:::{prf:remark} Question
:label: rem-ind-solvable-stages

Let $G=\bigcup_nK_n$ be an increasing union of solvable compact Lie groups
with the final topology, and suppose that $G$ is minimally almost periodic.
Is $G$ extremely amenable?
:::

The coordinate projection $\bigcup_n\mathbb T^n\to\mathbb T$ is excluded by the
minimal almost periodicity hypothesis, so the question is not settled
by that elementary quotient.

(sec-ind-classical)=
## The classical groups

The embeddings are the standard block inclusions over
$\mathbb R$, $\mathbb C$, or the quaternions, as appropriate.

:::{prf:corollary}
:label: cor-ind-semisimple-classical

The groups $\varinjlim\operatorname{SU}(n)$, $\varinjlim\operatorname{SO}(n)$, and
$\varinjlim\operatorname{Sp}(n)$, with their final topologies, are not extremely
amenable. They admit compact metrizable actions with no
$\operatorname{SU}(2)$-fixed point, no $\operatorname{SO}(3)$-fixed point, and no
$\operatorname{Sp}(1)$-fixed point, respectively.
:::

:::{prf:proof}
The compact Lie groups $\operatorname{SU}(2)$, $\operatorname{SO}(3)$, and
$\operatorname{Sp}(1)\cong\operatorname{SU}(2)$ are connected and nonabelian. Apply
{prf:ref}`thm-lupini-inductive` at these stages. The real and quaternionic block
embeddings are smooth closed subgroup embeddings, so they satisfy the
same hypotheses.
:::

The special orthogonal and symplectic cases are instances of the
same obstruction. For the full unitary and orthogonal groups there
are simpler obstructions.

:::{prf:proposition}
:label: prop-ind-determinants

The final-topology groups $\varinjlim\operatorname{U}(n)$ and
$\varinjlim\operatorname{O}(n)$ are not extremely amenable.
:::

:::{prf:proof}
Compatibility with the embeddings gives surjective homomorphisms

$$
\det:\varinjlim\operatorname{U}(n)\longrightarrow\mathbb T,
\qquad
\det:\varinjlim\operatorname{O}(n)\longrightarrow\{1,-1\}.
$$

Both are continuous by finality, because their restrictions to every
finite stage are continuous. Acting by multiplication through the
first homomorphism on $\mathbb T$, or through the second on $\{1,-1\}$,
gives a jointly continuous compact action without a global fixed
point. In either case an element of determinant $-1$ fixes no point
of the indicated space.
:::

{prf:ref}`thm-lupini-inductive` also applies directly to these two groups by
using $\operatorname{U}(2)$ and $\operatorname{O}(3)$. The determinant proof records the
elementary reason specific to the standard embeddings.

:::{prf:corollary} The classical groups
:label: cor-lupini-inductive

With the final topology, none of $SU(\infty)$, $SO(\infty)$, $Sp(\infty)$,
$U(\infty)$, and $O(\infty)$ is extremely amenable.
:::

:::{prf:proof}
{prf:ref}`cor-ind-semisimple-classical` covers $\varinjlim\operatorname{SU}(n)$,
$\varinjlim\operatorname{SO}(n)$, and $\varinjlim\operatorname{Sp}(n)$, and
{prf:ref}`prop-ind-determinants` covers $\varinjlim\operatorname{U}(n)$ and
$\varinjlim\operatorname{O}(n)$.
:::

(sec-ind-bohr)=
## Bohr compactifications

The *Bohr compactification* of a topological group $G$ is a compact
Hausdorff group $bG$ with a continuous homomorphism $\eta_G:G\to bG$
having dense image, such that every continuous homomorphism from $G$
to a compact Hausdorff group factors uniquely through $\eta_G$ by a
continuous homomorphism. A group with $bG=\{1\}$ is called
*minimally almost periodic*. These notions are treated in
[](#sec-bohr-compactification).

:::{prf:lemma}
:label: lem-ind-no-finite-representations

Every continuous finite-dimensional unitary representation of
$\operatorname{SU}(\infty)$, $\operatorname{SO}(\infty)$, or $\operatorname{Sp}(\infty)$ is trivial.
The same conclusion holds for any topology on the algebraic union
for which all stage inclusions are continuous.
:::

:::{prf:proof}
Let $\rho:G\to\operatorname{U}(d)$ be such a representation. Its restriction to a
finite stage $K_n$ is a continuous homomorphism of Lie groups, hence
is smooth. For all sufficiently large $n$, the real Lie algebra
$\mathfrak k_n$ is simple and

$$
\dim\mathfrak k_n>d^2=\dim\mathfrak u(d).
$$

Here the dimensions of $\mathfrak{su}(n)$, $\mathfrak{so}(n)$, and
$\mathfrak{sp}(n)$ are respectively $n^2-1$, $n(n-1)/2$, and
$n(2n+1)$; in the orthogonal case we take $n\ge5$ to avoid the
low-dimensional exceptions. The kernel of
$d\rho_n:\mathfrak k_n\to\mathfrak u(d)$ is an ideal, so simplicity
makes $d\rho_n$ either zero or injective. The dimension inequality
excludes injectivity. Since $K_n$ is connected, $\rho|_{K_n}=1$.
Every element of $G$ belongs to an arbitrarily large stage, proving
the assertion.
:::

:::{prf:proposition}
:label: prop-ind-bohr-classical

For the standard classical limits with their final topologies,

$$
\begin{aligned}
b\operatorname{SU}(\infty)=b\operatorname{SO}(\infty)=b\operatorname{Sp}(\infty)=\{1\},\\
b\operatorname{U}(\infty)\cong\mathbb T,\qquad b\operatorname{O}(\infty)\cong\{1,-1\}.
\end{aligned}
$$

The last two Bohr maps are the determinants.
:::

:::{prf:proof}
If $G$ is one of the first three groups and $\phi:G\to C$ is a
continuous homomorphism to a compact Hausdorff group, compose $\phi$
with every finite-dimensional continuous unitary representation of
$C$. {prf:ref}`lem-ind-no-finite-representations` makes all these
compositions trivial. The Peter–Weyl theorem says that these
representations separate points of $C$, so $\phi$ is trivial.

For $G=\operatorname{U}(\infty)$, the same argument applied to the special unitary
subgroup shows that every such $\phi$ kills $\operatorname{SU}(\infty)$. The
inclusion of this subgroup, equipped with its own final topology, is
continuous by finality. Since
$\ker(\det:G\to\mathbb T)=\operatorname{SU}(\infty)$, the homomorphism factors uniquely
through $\det$. The factor is continuous because
$s(z)=\operatorname{diag}(z,1,1,\ldots)$ is a continuous section: the factor is
$\phi\circ s$. The determinant is continuous by finality and is
surjective, so it has the required universal property.

The orthogonal case is identical, using
$\ker(\det:\operatorname{O}(\infty)\to\{1,-1\})=\operatorname{SO}(\infty)$ and the section
$s(\varepsilon)=\operatorname{diag}(\varepsilon,1,1,\ldots)$.
:::

(sec-ind-umf)=
## Nonmetrizable universal minimal flows

A *minimal flow* is a nonempty compact Hausdorff $G$-space in
which every orbit is dense. The *universal minimal flow* $M(G)$
is the minimal flow admitting a continuous equivariant surjection onto
every minimal $G$-flow; it exists and is unique up to isomorphism.
We prove that the classical groups considered here have universal
minimal flows containing $\beta\mathbb N$. The embedding is topological;
no prescribed action on $\beta\mathbb N$ is asserted. The same conclusion is proved in
[](#sec-meagre-orbits) for all $k_\omega$-groups that have a minimal flow with a meagre orbit.

### Finite-stage orbits and commuting tails

:::{prf:lemma}
:label: lem-ind-compact-centralizer

Suppose a compact Hausdorff group $K$ acts transitively on a compact
Hausdorff space $Y$, and write $Y\cong K/L$ for a closed subgroup
$L\le K$. The centraliser of $K$ in $\operatorname{Homeo}(Y)$, with the compact-open
topology, is a compact group isomorphic to $N_K(L)/L$.
:::

:::{prf:proof}
A $K$-equivariant homeomorphism is determined by the image $aL$ of
$L$. Since a bijective equivariant map preserves stabilisers, we have
$aLa^{-1}=L$, so $a\in N_K(L)$. Conversely, each $a\in N_K(L)$
defines a $K$-equivariant homeomorphism by $kL\mapsto ka^{-1}L$.
This convention gives a homomorphism from $N_K(L)$ with kernel $L$.
The resulting map $N_K(L)/L\to\operatorname{Homeo}(Y)$ is continuous: the displayed
action is jointly continuous, and compactness of $Y$ gives continuity
into the compact-open topology. It is a bijection onto the centraliser.
Its domain is compact and its codomain Hausdorff, so it is a
homeomorphism onto that centraliser.
:::

For the rest of this subsection let $(G,G_{\mathrm{ss}},L_0)$ be one of the triples
in the following table. The middle column is a closed subgroup of $G$
isomorphic to one of $\operatorname{SU}(\infty)$, $\operatorname{SO}(\infty)$, or $\operatorname{Sp}(\infty)$.
All subgroups use the standard coordinate
blocks; $K_n$ denotes the corresponding full finite stage of $G$.

$$
\begin{array}{c|c|c}
G&G_{\mathrm{ss}}&L_0\\\hline
\operatorname{SU}(\infty)&\operatorname{SU}(\infty)&\operatorname{SU}(2)\\
\operatorname{SO}(\infty)&\operatorname{SO}(\infty)&\operatorname{SO}(3)\\
\operatorname{Sp}(\infty)&\operatorname{Sp}(\infty)&\operatorname{Sp}(1)\\
\operatorname{U}(\infty)&\operatorname{SU}(\infty)&\operatorname{SU}(2)\\
\operatorname{O}(\infty)&\operatorname{SO}(\infty)&\operatorname{SO}(3)
\end{array}
$$

:::{prf:lemma}
:label: lem-ind-stage-orbits-nowhere-dense

Let $Y$ be a minimal $G$-flow on which $G_{\mathrm{ss}}$ acts nontrivially.
Then $K_ny$ is nowhere dense in $Y$ for every $n$ and $y\in Y$.
:::

:::{prf:proof}
Suppose $A=\operatorname{Int}(K_ny)$ is nonempty. Minimality implies
that the translates $gA$, $g\in G$, cover $Y$. Choose a finite
subcover $g_1A,\ldots,g_rA$, and a stage $K_N$ containing $K_n$ and
all $g_i$. Then $Y=K_Ny$.

Let $T_N$ be the copy of $G_{\mathrm{ss}}$ acting on coordinates strictly after $N$
and fixing the first $N$ coordinates. Give it its own final topology.
Its inclusion into $G$ is continuous, since this holds on every stage.
The groups $T_N$ and $K_N$ commute, so the action of $T_N$ takes
values in the compact centraliser supplied by
{prf:ref}`lem-ind-compact-centralizer`. {prf:ref}`prop-ind-bohr-classical`
applies to this shifted copy of $G_{\mathrm{ss}}$ and makes its action trivial.

Every element of $G_{\mathrm{ss}}$ is conjugate in $G$ to an element of $T_N$:
move its finite coordinate block into the tail by a finitary
orthogonal, unitary, or quaternionic unitary matrix. In the special
orthogonal and special unitary cases, correct the determinant on an
additional unused coordinate if necessary. The kernel of the action
is normal in $G$, and hence contains all of $G_{\mathrm{ss}}$. This contradicts
the hypothesis. Finally, $K_ny$ is compact and therefore closed, so
empty interior implies that it is nowhere dense.
:::

:::{prf:lemma}
:label: lem-ind-semisimple-witness

For every triple above there is a nonempty compact metrizable minimal
$G$-flow $Y$ with $Y^{L_0}=\varnothing$.
:::

:::{prf:proof}
For $\operatorname{SU}(\infty)$, $\operatorname{SO}(\infty)$, and $\operatorname{Sp}(\infty)$, use the
actions in {prf:ref}`cor-ind-semisimple-classical` and take a minimal
subflow. For $\operatorname{U}(\infty)$, apply {prf:ref}`thm-lupini-inductive` to the chain

$$
\operatorname{SU}(2)\subset\operatorname{U}(2)\subset\operatorname{U}(3)\subset\cdots.
$$

For $\operatorname{O}(\infty)$ use
$\operatorname{SO}(3)\subset\operatorname{O}(3)\subset\operatorname{O}(4)\subset\cdots$ instead.
Adding the first compact subgroup does not change the union or its
final topology: continuity of its inclusion into the next stage
makes its open-set condition redundant. The initial subgroup is
connected and nonabelian, so the resulting action has no $L_0$-fixed
point. Every nonempty compact flow has a minimal subflow; this
subflow remains metrizable and has no $L_0$-fixed point.
:::

### Separation in the final topology

The next lemma isolates the topological step. It does not require
minimality or any Lie structure on the stages.

:::{prf:lemma}
:label: lem-ind-final-open-separation

Let $G=\bigcup_{n\ge1}K_n$ be a topological group with the final
topology for an increasing sequence of compact subgroups. Suppose
$X$ is a compact metrizable $G$-space and $x\in X$ satisfies
$\operatorname{Int}(K_nx)=\varnothing$ for every $n$. Then there
exist an open identity neighbourhood $W\subseteq G$ and nonempty open
sets $A_n\subseteq X$ such that the sets $WA_n$ are pairwise disjoint.
:::

:::{prf:proof}
Fix a compatible metric on $X$. Being compact metrizable, $X$ is locally
compact, and the action is jointly continuous, so $K_nB$ is compact for
every compact $B\subseteq X$. Recursively choose nested open
neighbourhoods $V_n$ of $x$ with $\operatorname{diam}(V_n)\le2^{-n}$,
and compact sets $Q_n$ with nonempty interior, so that

$$
Q_n\subset V_n\setminus K_nx,\qquad
V_{n+1}\subset V_n\setminus K_nQ_n.
$$ (eq-ind-separation-recursion)

Indeed, $K_nx$ is closed with empty interior, so
$V_n\setminus K_nx$ contains a compact neighbourhood of some point.
Choose this as $Q_n$. Since $K_n$ is a group,
$Q_n\cap K_nx=\varnothing$ implies $x\notin K_nQ_n$; the latter
set is compact. Thus an appropriate $V_{n+1}$ exists. We obtain

$$
\sup_{z\in Q_n}d(z,x)\longrightarrow0,\qquad
K_iQ_i\cap Q_j=\varnothing\quad(i<j).
$$ (eq-ind-separation-compact-sets)

In particular, the $Q_n$ are pairwise disjoint and none contains $x$.

Define the set of forbidden group elements

$$
\begin{aligned}
E={}&\{g\in G:\text{there exist }i\ne j\text{ with }gQ_i\cap Q_j\ne\varnothing\}\\
&\quad\cup\{g\in G:\text{there exists }i\text{ with }gx\in Q_i
                    \text{ or }x\in gQ_i\}.
\end{aligned}
$$

Then $e\notin E$. We claim that $E\cap K_m$ is closed for every $m$.
For this purpose put

$$
C_i=\{x\}\cup\bigcup_{j\ne i}Q_j.
$$

Each $C_i$ is compact: any neighbourhood of $x$ contains all but
finitely many $Q_j$, and the remaining sets are compact. For compact
$B,C\subseteq X$, the set

$$
\mathcal T_m(B,C)=\{g\in K_m:gB\cap C\ne\varnothing\}
$$

is closed, as the projection of a closed subset of $K_m\times B$.
We have the finite-union identity

$$
E\cap K_m=\bigcup_{i<m}
\bigl(\mathcal T_m(Q_i,C_i)\cup\mathcal T_m(C_i,Q_i)\bigr).
$$ (eq-ind-forbidden-stage)

To check it, a transporter $gQ_i\cap Q_j\ne\varnothing$ with
$g\in K_m$ cannot have both $i,j\ge m$: use
{eq}`eq-ind-separation-compact-sets` with the smaller index, replacing
$g$ by $g^{-1}$ when necessary. Also, $gx\in Q_i$ or $x\in gQ_i$
is impossible for $i\ge m$, because $Q_i\cap K_ix=\varnothing$.
All remaining cases are exactly the terms in
{eq}`eq-ind-forbidden-stage`. Thus $E\cap K_m$ is closed.

The final topology now makes $E$ closed in $G$. Choose an open
identity neighbourhood $W$ such that $W^{-1}W\subseteq G\setminus E$,
and let $A_n=\operatorname{Int}(Q_n)$. If $w_i a_i=w_j a_j$ with
$w_i,w_j\in W$, $a_i\in A_i$, $a_j\in A_j$, and $i\ne j$, then
$w_j^{-1}w_iQ_i\cap Q_j\ne\varnothing$, contrary to the choice of
$W$. Hence the sets $WA_n$ are pairwise disjoint.
:::

:::{prf:proposition} Universal minimal flows containing $\beta\mathbb N$
:label: prop-ind-basso-zucker

Let $G$ be any topological group. Suppose some minimal $G$-flow $Y$
has nonempty open sets $A_n$ and an open identity neighbourhood $W$
such that the sets $WA_n$ are pairwise disjoint. Then $M(G)$ contains
a homeomorphic copy of $\beta\mathbb N$.
:::

:::{prf:proof}
Let $\pi:M(G)\to Y$ be an equivariant surjection. The sets
$B_n=\pi^{-1}(A_n)$ are nonempty and open, and the sets $WB_n$ are
pairwise disjoint, because $\pi(WB_n)\subseteq WA_n$.
Shrinking $W$, we may assume that it belongs to a base of symmetric
open identity neighbourhoods. For an arbitrary topological group $G$, the existence of
such separated open sets in $M(G)$ implies that $\beta\mathbb N$ embeds in $M(G)$; this is given
here without proof.
:::

:::{prf:theorem}
:label: thm-ind-classical-umf

With their standard block embeddings and final topologies, each of

$$
\operatorname{SU}(\infty),\quad\operatorname{SO}(\infty),\quad\operatorname{Sp}(\infty),\quad
\operatorname{U}(\infty),\quad\operatorname{O}(\infty)
$$

has a universal minimal flow containing a homeomorphic copy of
$\beta\mathbb N$. In particular, all five universal minimal flows are
nonmetrizable.
:::

:::{prf:proof}
Choose the compact metrizable minimal flow $Y$ from
{prf:ref}`lem-ind-semisimple-witness`. Its subgroup $G_{\mathrm{ss}}$ acts nontrivially,
since $L_0\le G_{\mathrm{ss}}$ and $Y^{L_0}=\varnothing$. Thus every finite-stage
orbit is nowhere dense by {prf:ref}`lem-ind-stage-orbits-nowhere-dense`.
Apply {prf:ref}`lem-ind-final-open-separation` at any point of $Y$, then
{prf:ref}`prop-ind-basso-zucker`. The compact space $\beta\mathbb N$ is
nonmetrizable, so no compact metrizable space can contain it.
:::

:::{prf:theorem} Nonmetrizable universal minimal flows
:label: thm-lupini-inductive-umf

For each of $SU(\infty)$, $SO(\infty)$, $Sp(\infty)$, $U(\infty)$, and
$O(\infty)$, with the final topology, the universal minimal flow contains a
homeomorphic copy of $\beta\mathbb{N}$, and is therefore not metrizable. The
Bohr compactifications of $SU(\infty)$, $SO(\infty)$, and $Sp(\infty)$ are
trivial, and those of $U(\infty)$ and $O(\infty)$ are $\mathbb{T}$ and
$\{1,-1\}$, through the determinant.
:::

:::{prf:proof}
The assertion on the Bohr compactifications is
{prf:ref}`prop-ind-bohr-classical`, and the assertion on the universal minimal
flows is {prf:ref}`thm-ind-classical-umf`.
:::

The Bohr calculation uses only finite-dimensional representations and is
independent of the actions on disks. The assertion about $M(G)$ uses the
compact metrizable actions of {prf:ref}`thm-lupini-inductive`, a separation
lemma specific to the final topology ({prf:ref}`lem-ind-final-open-separation`),
and a criterion valid for arbitrary topological groups
({prf:ref}`prop-ind-basso-zucker`); a compact metrizable action without fixed points alone
would not imply that $M(G)$ is not metrizable. In the unitary and orthogonal cases,
determinant actions alone would not suffice: the witnesses in
{prf:ref}`lem-ind-semisimple-witness` detect $\operatorname{SU}(2)$ and
$\operatorname{SO}(3)$ inside the determinant kernels.

(sec-ind-free-locus)=
## Nonfreeness and the free locus

For a $G$-flow $Z$, write $G_z=\{g\in G:g\cdot z=z\}$ and

$$
\operatorname{Free}(Z)=\{z\in Z:G_z=\{e\}\}.
$$

We call a Borel subset of $Z$ *universally invariant-conull* if
it has measure one for every $G$-invariant Radon probability measure
on $Z$. The invariance qualification is essential: a proper subset
cannot have full measure for every Radon probability measure.

### An involution with fixed points in every compact flow

For a nilpotent finite CW complex $P$, write $\widehat P$ for its Sullivan profinite completion.
We use, without proof, two facts from homotopy theory. The first is that

$$
\operatorname{Map}_*(W,\widehat P)\simeq_w *
$$ (eq-ind-mcgibbon-null)

whenever $W$ is a connected infinite loop space with torsion fundamental group. Here
$\operatorname{Map}_*$ denotes the pointed mapping space, and weak contractibility includes the
assertion that it has only one path component. The second is the Zabrodsky lemma in the
following form: if $F\to E\to B$ is a fibration with $B$ of connected CW homotopy type and
$\operatorname{Map}_*(F,Y)$ is weakly contractible, then

$$
\operatorname{Map}_*(B,Y)\longrightarrow\operatorname{Map}_*(E,Y)
$$ (eq-ind-zabrodsky-mapping)

is a weak equivalence.
This formulation requires neither $B$ nor $Y$ to be simply connected.
These facts are treated in more detail in [](#sec-infinite-loop-spaces), and they are used in
[](#sec-torsion-fixed-points) for elements of all prime orders and for
other groups that are infinite loop spaces.

:::{prf:lemma}
:label: lem-ind-no-odd-stable-su

Put $a=\operatorname{diag}(-1,-1,1,\ldots)\in\operatorname{SU}(\infty)$. There is no
continuous map $f:\operatorname{SU}(\infty)\to S^d$, for any finite $d\ge0$,
such that $f(ag)=-f(g)$ for every $g\in\operatorname{SU}(\infty)$.
:::

:::{prf:proof}
Let

$$
T=\operatorname{Tel}\bigl(\operatorname{SU}(2)\hookrightarrow\operatorname{SU}(3)
\hookrightarrow\cdots\bigr)
$$

be the mapping telescope. The compatible left actions of
$C_2=\langle a\rangle$ give a free action on $T$ and a canonical
continuous equivariant map $T\to\operatorname{SU}(\infty)$. The telescope has
the usual stable special-unitary homotopy type. In particular, it
is simply connected and has the homotopy type of an infinite loop
space: the stable unitary space is an infinite loop space by Bott
periodicity, and its simply connected cover is again an infinite
loop space. The telescope allows us to work with CW homotopy types
without making any assertion about the literal quotient of the
final-topology group.

Suppose $f$ exists. Compose with the map from $T$ and an equivariant
equatorial inclusion to obtain an odd map $T\to S^m$, where
$m\ge3$ is odd. Set

$$
E=EC_2\times_{C_2}T,\qquad P=\mathbb{RP}^m.
$$

The finite CW complex $P$ is nilpotent. Its universal cover is
$S^m$, and the antipodal deck transformation has degree $+1$, hence
is homotopic to the identity. Thus $\pi_1(P)=C_2$ acts trivially
on every higher homotopy group.

Both $T$ and $BC_2=K(C_2,1)$ satisfy the hypothesis of
{eq}`eq-ind-mcgibbon-null`. Apply {eq}`eq-ind-zabrodsky-mapping` to
the Borel fibration

$$
T\longrightarrow E\longrightarrow BC_2.
$$

It follows that

$$
\operatorname{Map}_*(E,\widehat P)\simeq_w *.
$$ (eq-ind-borel-completion-null)

On the other hand, the odd map induces a map of Borel fibrations
over $BC_2$ and hence a map

$$
\bar f:E\longrightarrow EC_2\times_{C_2}S^m\simeq P.
$$

Both projections to $BC_2$ induce isomorphisms on fundamental
groups, because their fibres $T$ and $S^m$ are simply connected.
Therefore $\bar f_*$ is an isomorphism $C_2\to C_2$.

Completion preserves the finite fundamental group of the nilpotent
complex $P$. Consequently the composite $E\to P\to\widehat P$
still induces a nontrivial map on fundamental groups, contradicting
{eq}`eq-ind-borel-completion-null`. Equivalently, completion
naturality factors the covering classifier $P\to BC_2$ through
$\widehat P\to\widehat{BC_2}\simeq BC_2$; a null composite
$E\to\widehat P$ would make the projection $E\to BC_2$ null.
:::

:::{prf:remark}
:label: rem-ind-index-three

{prf:ref}`lem-ind-no-odd-stable-su` cannot be obtained from the usual
cohomological index of the involution. Let $w$ generate
$H^1(BC_2;\mathcal F_2)$ and let $i:C_2\to\operatorname{SU}(\infty)$ send the generator to
$a$. The Borel fibration $T\to E\to BC_2$ maps to the universal
fibration over $B\operatorname{SU}$ along $Bi$, and $c_2$ transgresses to the
generator $x_3$ of $H^3(T;\mathcal F_2)$ there, so the transgression of $x_3$
is $(Bi)^*c_2$ by naturality. The representation underlying $i$ is
$\sigma\oplus\sigma$, with $\sigma$ the sign character, so its total
Chern class is $(1+t)^2$ for $t=c_1(\sigma)$, giving
$(Bi)^*c_2=t^2$, whose mod $2$ reduction is $w^4$. Hence $w^4=0$ in
$H^4(E;\mathcal F_2)$, while $w^3\ne0$ because $\operatorname{SU}(2)=S^3$ sits inside
$\operatorname{SU}(\infty)$ equivariantly for the antipodal action. The largest
$k$ with $w^k\ne0$ is therefore $3$, and no argument based on the
height of $w$ can exclude an odd map to a finite-dimensional sphere.
The homotopy-theoretic input above is not a convenience.
:::

:::{prf:proposition}
:label: prop-ind-involution-fixed

Let $G$ be any of the five classical limits. Every nonempty compact
Hausdorff $G$-flow has a point fixed by a nonidentity involution. For
$\operatorname{SU}(\infty)$ one may take $a=\operatorname{diag}(-1,-1,1,\ldots)$, and for the
other groups one may take its image under the embeddings used below.
Consequently, none of the five groups admits a free action on a nonempty compact space, and
their universal minimal actions are nonfree.
:::

:::{prf:proof}
Let $Z$ be a nonempty compact $\operatorname{SU}(\infty)$-flow and suppose $Z^a$ is
empty. Continuous real functions separate points. Compactness
therefore supplies $u_1,\ldots,u_r\in C(Z,\mathbb R)$ such that

$$
D(z)=\bigl(u_1(az)-u_1(z),\ldots,u_r(az)-u_r(z)\bigr)\ne0
\qquad(z\in Z).
$$

The map $F(z)=D(z)/\lVert D(z)\rVert$ takes values in $S^{r-1}$ and
satisfies $F(az)=-F(z)$. For any $z_0\in Z$, the continuous map
$g\mapsto F(gz_0)$ contradicts {prf:ref}`lem-ind-no-odd-stable-su`.

For the other groups, use the compatible stagewise embeddings

$$
\operatorname{SU}(n)\hookrightarrow\operatorname{U}(n),\qquad
\operatorname{SU}(n)\hookrightarrow\operatorname{Sp}(n),\qquad
\operatorname{SU}(n)\hookrightarrow\operatorname{SO}(2n)\hookrightarrow\operatorname{O}(2n).
$$

The second views complex matrices as quaternionic matrices, and
the third is realification. They induce continuous injective
homomorphisms on the final-topology unions. Restricting any compact
flow along one of these homomorphisms gives a fixed point for the
nonidentity image of $a$. In the real groups this image is
$\operatorname{diag}(-I_4,I,\ldots)$. Apply the assertion to the universal
minimal flow of each group.
:::

:::{prf:remark}
:label: rem-ind-pestov-question-four

The final-topology group $\operatorname{SU}(\infty)=\bigcup_n\operatorname{SU}(n)$ is a
$k_\omega$-space, since the stages are compact and determine its closed
sets. By {prf:ref}`prop-ind-involution-fixed`, this
$k_\omega$-group admits no free action on a nonempty compact Hausdorff
space. The proof gives the same conclusion for all five classical
limits. There are also abelian $k_\omega$-groups without free actions on nonempty compact
spaces, by {prf:ref}`thm-abelian-k-omega-ea`.
:::

### Generic vectors and stage stabilisers

:::{prf:lemma}
:label: lem-ind-generic-free-vectors

Let $L\le\operatorname{U}(V)$ be a compact subgroup whose identity component is
a torus, where $V$ is a finite-dimensional complex inner-product
space. Almost every vector of $V$, and almost every vector of its
unit sphere, has trivial $L$-stabiliser. If $L\le\operatorname{O}(W)$ has the
same property and $\dim_{\mathbb R}W\ge2$, then almost every ordered
orthonormal two-frame in $W$ has trivial pointwise $L$-stabiliser.
The measures on spheres and frame spaces are the invariant
probability measures.
:::

:::{prf:proof}
Put $T=L^0$ and decompose $V$ into its $T$-weight spaces,
$V=\bigoplus_\chi V_\chi$. Choose representatives $b$ of the
finite quotient $L/T$. Outside a set of Lebesgue measure zero,
the components $v_\chi$ of a vector $v$ are all nonzero and have
pairwise distinct norms. If $b$ permutes the weight spaces
nontrivially, these norm conditions prevent $btv=v$ for every
$t\in T$. If $b$ preserves every weight space but is nonscalar
on some $V_\chi$, the equation $btv=v$ forces $v_\chi$ into an
eigenspace of $b|_{V_\chi}$. Exclude these finitely many proper
eigenspaces for each such representative. Finally, if $b$ acts
scalarly on every weight space, $btv=v$ forces $bt$ to act as the
identity on all of $V$, so $bt=e$. The same argument covers the
identity coset. All excluded sets are cones of measure zero, so
their intersections with the unit sphere also have measure zero.

For the real assertion, apply the complex assertion to the faithful
complexification of the representation on $W$. If $u,v$ are
independent standard real Gaussian vectors, then $u+iv$ has trivial
stabiliser almost surely. Its stabiliser is precisely the common
stabiliser of $u$ and $v$. The pair is linearly independent almost
surely, and Gram–Schmidt preserves this common stabiliser while
giving the invariant distribution on ordered orthonormal
two-frames.
:::

:::{prf:lemma}
:label: lem-ind-compact-free-open

For a continuous action of a compact Lie group $K$ on a compact
Hausdorff space $Z$, the $K$-free locus is open.
:::

:::{prf:proof}
Let $z$ be $K$-free and choose a faithful unitary representation
$\rho:K\to\operatorname{U}(d)$. The matrix function $kz\mapsto\rho(k)$ is
continuous on the closed orbit $Kz$. Extend its real and imaginary
entries by the Tietze extension theorem to a continuous
$A:Z\to M_d(\mathbb C)$, and put

$$
B(y)=\int_K\rho(k)^{-1}A(ky)\,\mathrm d k.
$$

Then $B$ is continuous, $B(z)=I$, and
$B(hy)=\rho(h)B(y)$. If $B(y)$ is invertible and $hy=y$, this
identity implies $\rho(h)=I$, hence $h=e$. Invertibility therefore
provides the required open neighbourhood of $z$.
:::

:::{prf:proposition}
:label: prop-ind-generic-free-locus

Let $G$ be one of the five classical final-topology unions, with
standard stages $K_n$. Suppose that a nonempty compact Hausdorff
$G$-flow $Z$ satisfies

$$
(G_z\cap K_m)^0\text{ is a torus}\qquad(z\in Z,\ m\in\mathbb N).
$$

Then $\operatorname{Free}(Z)$ is a dense $G_\delta$ and is
universally invariant-conull.
:::

:::{prf:proof}
Put $F_n=\{z\in Z:G_z\cap K_n=\{e\}\}$. These sets are open
by {prf:ref}`lem-ind-compact-free-open`. Fix $z\in Z$ and $n$.
For the unitary and symplectic chains take $m=n+1$ and let $b=e_m$
be the last coordinate vector. For the orthogonal chains take
$m=n+2$ and let $b=(e_{m-1},e_m)$ be the last ordered two-frame.
In each case $K_n$ fixes $b$ pointwise and $K_m$ is transitive on
the relevant sphere or frame space. Haar probability under
$k\mapsto k^{-1}b$ is its invariant probability measure.

Apply {prf:ref}`lem-ind-generic-free-vectors` to $L=G_z\cap K_m$.
For the symplectic chain use its standard complex unitary
representation on $\mathbb C^{2m}$, whose unit sphere is the unit sphere
of $\mathbb H^m$. For Haar-almost every $k\in K_m$, the vector
or frame $k^{-1}b$ has trivial $L$-stabiliser. If
$h\in G_{kz}\cap K_n$, then $k^{-1}hk\in L$ fixes $k^{-1}b$,
so $h=e$. We have proved

$$
\int_{K_m}\mathbf1_{F_n}(kz)\,\mathrm d k=1\qquad(z\in Z).
$$ (eq-ind-haar-stage-free)

Every identity neighbourhood in $K_m$ has positive Haar measure.
Thus, by continuity of the orbit map at the identity, every
neighbourhood of $z$ meets $F_n$. Hence $F_n$ is dense. Since $Z$
is compact Hausdorff, it is Baire, and

$$
\operatorname{Free}(Z)=\bigcap_n F_n
$$

is a dense $G_\delta$.

If $\mu$ is any $G$-invariant Radon probability measure, Fubini's theorem and
{eq}`eq-ind-haar-stage-free` give

$$
1=\int_Z\int_{K_m}\mathbf1_{F_n}(kz)\,\mathrm d k\,\mathrm d\mu(z)
=\int_{K_m}\mu(k^{-1}F_n)\,\mathrm d k=\mu(F_n).
$$

The integrand is product measurable even if $Z$ is nonmetrizable:
the inverse image of $F_n$ under the action map is open in
$K_m\times Z$, and every such open set is a countable union of
open rectangles because $K_m$ has a countable base. Taking the
countable intersection gives $\mu(\operatorname{Free}(Z))=1$.
:::

:::{prf:theorem}
:label: thm-ind-classical-free-locus

Let $G$ be any of the five classical limits in
{prf:ref}`cor-lupini-inductive`, with its standard final topology.
Then $\operatorname{Free}(M(G))$ is a proper dense $G_\delta$ and is
universally invariant-conull. Invariant Radon probability measures
on $M(G)$ exist. The nonfree locus is an invariant dense meager
$F_\sigma$ and is null for every such measure.
:::

:::{prf:proof}
Let $X=\varprojlim D_m$ be the flow constructed in the proof
of {prf:ref}`thm-lupini-inductive`. A minimal subflow of $X$ is a factor of
$M(G)$, so there is a $G$-map $q:M(G)\to X$. For $z\in M(G)$,
the compact subgroup $L=G_z\cap K_m$ fixes $\pi_m(q(z))$.
The fixed-set prescription {eq}`eq-ind-fixed-sets` implies that
$L$ is solvable, and hence $L^0$ is a torus. If the construction
discarded some initial stages, handle them inside a later stage.
{prf:ref}`prop-ind-generic-free-locus` gives density, the
$G_\delta$ property, and universal invariant-conullness.

For completeness, invariant Radon probability measures exist on
every nonempty compact $G$-flow. For each $n$, Haar averaging gives
a $K_n$-invariant probability measure. The sets of such measures
are nonempty weak-* compact subsets of the space of Radon
probabilities, and are nested as $n$ increases. Their intersection
is nonempty and consists of $G$-invariant measures. On $M(G)$ every
such measure has full support by minimality.

{prf:ref}`prop-ind-involution-fixed` shows that the free locus
is proper. Its complement is invariant, meager, $F_\sigma$, and
null for every invariant Radon probability. It is dense as well:
the orbit of a nonfree point consists of nonfree points and is
dense by minimality.
:::

:::{prf:theorem} Freeness of the universal minimal flows
:label: thm-lupini-inductive-free

Let $G$ be one of $SU(\infty)$, $SO(\infty)$, $Sp(\infty)$, $U(\infty)$, and
$O(\infty)$, with the final topology. Every continuous action of $G$ on a
nonempty compact Hausdorff space has a point fixed by an element of order
two; in particular, $G$ admits no free action on a nonempty compact space, and the
action of $G$ on $M(G)$ is not free. Nevertheless, the points of $M(G)$ with
trivial stabiliser form a dense $G_\delta$ set, which has full measure for
every invariant Radon probability measure on $M(G)$, and such measures exist.
:::

:::{prf:proof}
By {prf:ref}`prop-ind-involution-fixed`, every action of $G$ on a nonempty
compact Hausdorff space has a point fixed by an element of order two; so no
such action is free, and in particular the action on $M(G)$ is not free. The
assertions about the points with trivial stabiliser, and the existence of
invariant Radon probability measures on $M(G)$, are
{prf:ref}`thm-ind-classical-free-locus`.
:::

:::{prf:remark}
:label: rem-lupini-inductive-free

These groups are $k_\omega$-groups: each carries the final topology of an
increasing sequence of compact subsets that cover it. By {prf:ref}`thm-lupini-inductive-free`,
Veech's theorem, that every locally compact group acts freely on a nonempty
compact space, does not extend to $k_\omega$-groups.
:::

Nonfreeness follows from {eq}`eq-ind-mcgibbon-null`, on maps from infinite loop spaces, and
the Zabrodsky lemma ({prf:ref}`prop-ind-involution-fixed`); the assertion
about the free locus uses the stage stabilisers supplied by the actions on disks
and a generic-vector argument ({prf:ref}`prop-ind-generic-free-locus`).

:::{prf:remark}
:label: rem-ind-remark-3

{prf:ref}`thm-ind-classical-free-locus` concerns the five classical
chains and their specified topologies. It does not hold for every
chain covered by {prf:ref}`thm-lupini-inductive`: for a constant chain at
a compact Lie group $K$, the universal minimal flow is $K$ with
its free translation action. Also, the existence of a fixed point
for each individual involution does not give a common fixed point
for different involutions.
:::

(sec-ind-observables)=
## A finite family of obstructing observables

We use the convention

$$
f\in\operatorname{RUCB}(G)
\quad\Longleftrightarrow\quad
f\text{ is bounded and }
\sup_{h\in G}\lvert f(uh)-f(h)\rvert\longrightarrow0\quad(u\to e).
$$ (eq-ind-ruc-convention)

All functions in this subsection are real-valued.

:::{prf:proposition}
:label: prop-ind-obstructing-observables

Under the hypotheses of {prf:ref}`thm-lupini-inductive`, there are finitely
many $f_1,\ldots,f_d\in\operatorname{RUCB}(G)$ and a constant $\delta>0$ such that

$$
\sum_{i=1}^d\operatorname{Var}_{k\in K_j}f_i(kh)\ge\delta
\qquad(h\in G).
$$ (eq-ind-variance-obstruction)
:::

:::{prf:proof}
Identify the ordinary compact disk $D_j$ with a closed ball in
$\mathbb R^d$, and let $a_1,\ldots,a_d$ be its coordinate functions. Define

$$
v(y)=\sum_{i=1}^d\operatorname{Var}_{k\in K_j}a_i(k\cdot y),\qquad y\in D_j.
$$

This is a continuous nonnegative function. If $v(y)=0$, each
continuous orbit function $k\mapsto a_i(k\cdot y)$ is constant,
because Haar measure has full support. The coordinates separate
points, so the orbit of $y$ is a singleton. This contradicts
$D_j^{K_j}=\varnothing$. Thus compactness gives
$\delta=\min_{D_j}v>0$.

For the inverse-limit action constructed above, fix $x_*\in X$, put
$A_i=a_i\circ\pi_j\in C(X)$, and define $f_i(g)=A_i(g\cdot x_*)$.
Joint continuity and compactness of $X$ imply

$$
\sup_{h\in G}\lvert f_i(uh)-f_i(h)\rvert
\le\sup_{x\in X}\lvert A_i(u\cdot x)-A_i(x)\rvert\longrightarrow0.
$$

Hence $f_i\in\operatorname{RUCB}(G)$. Equivariance of $\pi_j$ gives

$$
\sum_i\operatorname{Var}_{k\in K_j}f_i(kh)
=v\bigl(\pi_j(h\cdot x_*)\bigr)\ge\delta.
$$
:::

The obstruction is uniform over every translate $K_jh$. In particular,
failure of extreme amenability is witnessed by a fixed finite family
of observables, rather than by a family whose size grows with the
ambient stage.

(sec-ind-separation)=
## An explicit separation of the right uniformities

Let $G_{\mathrm{alg}}=\bigcup_n\operatorname{SU}(n)$, and write $G_{\mathrm{fin}}$ and
$G_{\mathrm{tr}}$ for $G_{\mathrm{alg}}$ with the final topology and with the trace-norm
metric $d_1(g,h)=\operatorname{Tr}\lvert g-h\rvert$ ([](#sec-ind-trace-ea)). The
difference between the two topologies can be seen directly at
the level of bounded right-uniformly continuous functions. On

$$
E=\left\{x:\sum_{j\ge1}2^{-j}\lvert x_j\rvert^2<\infty\right\},
$$

let $T_g$ be the finitary matrix action of $g\in G_{\mathrm{alg}}$.
Each $T_g$ is a bounded invertible operator on $E$. On every finite
stage, $g\mapsto T_g$ is continuous in operator norm, so it is
continuous for the final topology. Put

$$
\ell(g)=\log\max\{\lVert T_g\rVert_{\mathrm{op}},\lVert T_g^{-1}\rVert_{\mathrm{op}}\},
\qquad f(g)=\min\{1,\ell(g)\}.
$$

The function $\ell$ is nonnegative, symmetric, continuous, and
subadditive. Hence
$\lvert f(ug)-f(g)\rvert\le\ell(u)$ uniformly in $g$, and
$f\in\operatorname{RUCB}(G_{\mathrm{fin}})$.

For $n\ge2$, let $u_n$ be a real determinant-one rotation on the
plane of coordinates $1,n$, through the angle
$\theta_n=4\,2^{-(n-1)/2}$, and the identity elsewhere. Then

$$
\lVert u_n-I\rVert_1=4\sin(\theta_n/2)\longrightarrow0.
$$

In an orthonormal basis of this plane for the weighted norm of $E$,
one off-diagonal entry of $T_{u_n}$ has absolute value

$$
2^{(n-1)/2}\sin\theta_n\longrightarrow4.
$$

Thus $\ell(u_n)>1$ eventually, and $f(u_n)=1$ while $f(e)=0$.
The function $f$ is not trace-norm continuous. In particular, the final
topology is strictly finer than the trace-norm topology, and final-RUC
functions need not be uniformly approximable by trace-Lipschitz
functions.

This example separates uniformities; the actual fixed-point
obstruction is {prf:ref}`prop-ind-obstructing-observables`.

:::{prf:remark}
:label: rem-lupini-trace-class

The final topology on $\bigcup_nSU(n)$ is strictly finer than the trace-norm
topology. The determinant-one condition is needed in
{prf:ref}`thm-lupini-trace-class`: on the full group of trace-class
perturbations of the identity, the Fredholm determinant is a nontrivial
compact quotient.
:::

% history

Gromov and Milman had obtained extremely amenable groups from increasing unions of compact
groups by concentration of measure, and Pestov, following an older question of Furstenberg,
asked whether every extremely amenable group with a dense union of compact subgroups arises in
this way. Pestov proposed $\operatorname{SU}(\infty)$ with the final topology as a possible
counterexample, and asked whether it is extremely amenable: this is Question 19 of Pestov's list
of open problems of 2007 {cite:p}`Pestov2007`. Question 4 of the same list is whether Veech's
theorem on free actions of locally compact groups {cite:p}`Veech1977` extends to
$k_\omega$-groups (p. 440 of {cite}`Pestov2007`). For the infinite unitary group with this
topology, Cacciatori and Ursino noted in 2023 that the determinant excludes extreme amenability
{cite:p}`CacciatoriUrsino2023`.

Both questions have a negative answer, by {prf:ref}`thm-lupini-inductive` and
{prf:ref}`thm-lupini-inductive-free`. The results of the section are due to Codenotti, Geiß, and
Lupini. They come from a preprint posted on Zenodo, which has not been refereed; its posted
version, of 13 September 2026, lists Codenotti and Lupini as its authors
{cite:p}`LupiniInductive2026`. The question in {prf:ref}`rem-ind-solvable-stages` is theirs.
A manuscript of the three authors of December 2026, which has not been refereed either, contains a
part of these results with variants of the proofs, extends them to other groups with a topology
determined by compact sets, and shows that there are abelian groups of this kind without free
actions on compact spaces {cite:p}`CodenottiGeissLupini2026`. The new results are in
[](#sec-torsion-fixed-points) and [](#sec-meagre-orbits).

The actions without fixed points start from work of Oliver of 1976. Oliver determined the
families of subgroups of a compact Lie group for which there is a smooth action on a disk such
that the fixed-point set of a subgroup is a disk if the subgroup is in the family, and empty
otherwise (Theorem 4, p. 94 of {cite}`Oliver1976`). That $\mathcal F(K)$ is such a family is
Proposition 8, p. 95 of {cite}`Oliver1976`, and the two are combined in Theorem 5, p. 96 of
{cite}`Oliver1976`. The remark that the method gives no action without fixed points for a
solvable group is also Oliver's, as is the statement, without proof, that two disks for the same
family are equivariantly homotopy equivalent. The cell structures used to compare the disks come
from the equivariant triangulation theorem of Illman, of 1983 {cite:p}`Illman1983`, who compares
the equivariant CW complexes of the paper with those of Matumoto (Remark 6.2 of
{cite}`Illman1983`).

The criterion for a universal minimal flow to contain $\beta\mathbb{N}$ is due to Basso and
Zucker, who extended results on Polish groups to arbitrary topological groups
{cite:p}`BassoZucker2021`; the numbers of their statements are those of the version
arXiv:2008.08471v2.

The absence of free actions rests on homotopy theory. Miller proved in 1984 that the space of
pointed maps from the classifying space of a locally finite discrete group to a
finite-dimensional complex is weakly contractible {cite:p}`Miller1984`. McGibbon deduced from
this in 1996 the statement on infinite loop spaces used here (Theorem 3 of
{cite}`McGibbon1996`), which Kihara and Oda also record (Example 1.6(iii), p. 68 of
{cite}`KiharaOda2012`). The Zabrodsky lemma in the form {eq}`eq-ind-zabrodsky-mapping` is taken
from Cencelj, Dydak, Smrekar, Vavpetič, and Virk (Lemma 2.1 of {cite}`CenceljEtAl2007`).
