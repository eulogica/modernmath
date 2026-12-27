(sec-zero-dim)=
# Homeomorphism groups of zero-dimensional spaces

For the Cantor set, and more generally for every compact zero-dimensional
space whose nonempty clopen subsets are all homeomorphic, the flow of maximal
chains is the universal minimal flow of the homeomorphism group.

:::{prf:definition} Proximal flows
:label: def-proximal

Two points $x,y$ of a $G$-flow $X$ are *proximal* if there is a net
$(g_i)$ in $G$ such that $(g_ix)$ and $(g_iy)$ converge to the same point. The
flow is *proximal* if every pair of its points is proximal. A factor of
a proximal flow is proximal.
:::

:::{prf:theorem} Homeomorphisms of the Cantor set
:label: thm-gw-cantor

Let $E$ be the Cantor set and let $G=\mathrm{Homeo}(E)$, with the topology of
uniform convergence. Then $M(G)$ is isomorphic to the flow $\Phi(E)$ of
maximal chains in $E$. In particular $M(G)$ is metrizable, and in fact
homeomorphic to the Cantor set. Moreover, $\Phi(E)$ is proximal, so every
minimal $G$-flow is proximal.
:::

:::{prf:example} The standard chain
:label: ex-standard-chain

Realise $E$ as the ternary Cantor set in $[0,1]$. The chain
$c_0=\{E\cap[0,t] : t\in[0,1]\}$ is maximal, with root $0$. Its stabiliser is
the group $P$ of order-preserving homeomorphisms of $E$, and $P$ is isomorphic
to $\mathrm{Aut}(\mathbb{Q},<)$, through its action on the complementary open
intervals of $E$, which are ordered like the rationals. Hence $P$ is extremely
amenable by {prf:ref}`thm-pestov-ea`. Moreover, $P$ has exactly six fixed
points in $\Phi(E)$, and the action of $G$ on $\Phi(E)$ is minimal.
:::

:::{prf:proof}
Let $c_1,c_2\in\Phi(E)$ and let $Z$ be the closure of the orbit of
$(c_1,c_2)$ in $\Phi(E)\times\Phi(E)$. Since $P$ is extremely amenable, $Z$
contains a pair $(a_1,a_2)$ of $P$-fixed points, and one checks
directly that any two of the six $P$-fixed chains are proximal. So $Z$
contains a diagonal point $(a,a)$, which means that $c_1$ and $c_2$ are
proximal.
:::

:::{figure} ../../figures/cantor-chain.svg
:name: fig-cantor-chain
:figclass: enc-figure
:alt: The Cantor set E and the members E ∩ [0, t] of the standard chain for six values of t
:width: 100%

The standard chain of {prf:ref}`ex-standard-chain`: the ternary Cantor set $E$, drawn to depth six, and the members $E\cap[0,t]$ for six values of $t$. For $t=0$ the member is the root $\{0\}$. Every $t$ in a gap gives the same member, and the member for $t=2/3$ is the one for $t=1/3$ together with the point $2/3$.
:::

:::{prf:remark} Stone duality
:label: rem-stone-duality

The clopen subsets of $E$ form the countable atomless Boolean algebra
$\mathbf{B}_\infty$, and $\mathrm{Homeo}(E)$ is isomorphic, as a topological
group, to $\mathrm{Aut}(\mathbf{B}_\infty)$ with the topology of pointwise
convergence. By {prf:ref}`ex-kpt-computations`, the universal minimal flow
of $\mathrm{Aut}(\mathbf{B}_\infty)$ is the space of natural orders on this algebra. By {prf:ref}`thm-ellis`, this flow is
isomorphic to $\Phi(E)$.
:::

:::{prf:definition} h-homogeneous spaces
:label: def-h-homogeneous

A compact zero-dimensional space $X$ is *h-homogeneous* if all its
nonempty clopen subsets are homeomorphic to each other; equivalently, by Stone
duality, if its algebra of clopen sets is a homogeneous Boolean algebra. A
metrizable h-homogeneous space with more than one point is homeomorphic to the
Cantor set.
:::

:::{prf:theorem} Homeomorphisms of h-homogeneous spaces
:label: thm-glasner-gutman

Let $X$ be an h-homogeneous compact zero-dimensional space and let
$G=\mathrm{Homeo}(X)$, with the compact-open topology. Then $M(G)$ is isomorphic
to $\Phi(X)$.
:::

:::{prf:remark}
:label: rem-glasner-gutman

For metrizable $X$ this is {prf:ref}`thm-gw-cantor`. The main combinatorial tool for both theorems is the dual Ramsey theorem, a consequence of the
Graham–Rothschild theorem on $n$-parameter sets. The fixed point theorem for the group $P$ of
{prf:ref}`ex-standard-chain` is not needed.
Non-metrizable h-homogeneous spaces give many new examples, among them the
generalised Cantor cubes $\{0,1\}^\kappa$ for uncountable $\kappa$ and the
corona $\beta\omega\setminus\omega$.
:::

% history

Glasner and Weiss proved {prf:ref}`thm-gw-cantor` in 2003 {cite:p}`GlasnerWeiss2003`, as a
sequel to their description of the universal minimal flow of the permutation group of the
integers {cite:p}`GlasnerWeiss2002`. The space of maximal chains came from Uspenskij
{cite:p}`Uspenskij2000`, whose theorem already implied that the Cantor set is not the universal
minimal flow. The combinatorial tool, a theorem on finite partitions dual to Ramsey's, is in
the paper of Graham and Rothschild of 1971 (Corollary 10, p. 287 of
{cite}`GrahamRothschild1971`). {prf:ref}`ex-standard-chain`, with its six fixed chains, and the
proof of proximality are from the same paper (Theorems 1.2 and 1.3 of
{cite}`GlasnerWeiss2003`).

Pairs of proximal points were considered by Gottschalk and Hedlund under the name of
nonseparated points; the terms proximal and distal were proposed by Gottschalk, as the notes to
Section 10 of their book record {cite:p}`GottschalkHedlund1955`. Glasner's lectures of 1976 are
devoted to proximal flows {cite:p}`Glasner1976`.

Kechris, Pestov, and Todorcevic obtained the flow in 2005 in the second form of
{prf:ref}`rem-stone-duality`, from natural orders on the Boolean algebra of clopen sets, and
gave an explicit isomorphism between the two (Theorem 8.3 of {cite}`KPT2005`). Glasner and
Gutman extended the theorem to all h-homogeneous spaces in 2012 {cite:p}`GlasnerGutman2012`.
Their proof is new for the Cantor set as well, because it uses no fixed point theorem.
