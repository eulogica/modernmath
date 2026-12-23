(sec-dynamical-realisation)=
# Orders and actions on the line

Left orders are dynamical objects. A group acting faithfully on a totally
ordered set by order-preserving bijections is left-orderable, and conversely
the countable left-orderable groups are, up to isomorphism, exactly the
countable groups of orientation-preserving homeomorphisms of the real line
({prf:ref}`thm-homeo-embedding`). Convexity of a
subgroup is the same as the existence of an invariant order on its cosets, and
stabilisers of points are its examples.

:::{prf:theorem} Cantor's isomorphism theorem
:label: thm-cantor

A non-empty countable totally ordered set without least or greatest element,
in which every two elements have another one strictly between them, is
order-isomorphic to $\mathbb{Q}$.
:::

:::{prf:theorem}
:label: thm-homeo-embedding

A countable group is left-orderable if and only if it is isomorphic to a
subgroup of $\mathrm{Homeo}_+(\mathbb{R})$.
:::

:::{prf:proof}
Subgroups of $\mathrm{Homeo}_+(\mathbb{R})$ are left-orderable by
{prf:ref}`ex-homeo-line`. Conversely, replacing a countable left-ordered
group $G$ by $G\times\mathbb{Q}$ with the lexicographic order, we may assume
that the order is dense, and {prf:ref}`thm-cantor` gives an
order-preserving bijection $t\colon G\to\mathbb{Q}$. Each $g\in G$ acts on
$\mathbb{Q}$ by $t(h)\mapsto t(gh)$, preserving the order, so that $G$ embeds
in the group $\mathrm{Aut}(\mathbb{Q},<)$ of order-preserving bijections of
$\mathbb{Q}$ (compare {prf:ref}`thm-pestov-ea`), and this action extends
uniquely to an order-preserving homeomorphism of $\mathbb{R}$.
:::

:::{prf:definition} Dynamical realisation
:label: def-dynamical-realisation

Let $(G,<)$ be a non-trivial countable left-ordered group with an enumeration
$g_0=1,g_1,\dots$. Define $t\colon G\to\mathbb{R}$ inductively by $t(g_0)=0$,
$t(g_{i+1})=\max_{j\leq i}t(g_j)+1$ or $\min_{j\leq i}t(g_j)-1$ if $g_{i+1}$
is greater or smaller than $g_0,\dots,g_i$, and otherwise
$t(g_{i+1})=(t(g_j)+t(g_k))/2$ for the $g_j<g_{i+1}<g_k$ adjacent among
$g_0,\dots,g_i$. The action $g\cdot t(h)=t(gh)$ extends to the closure of
$t(G)$ and affinely to its complementary intervals, giving a
homomorphism $\rho\colon G\to\mathrm{Homeo}_+(\mathbb{R})$, the
*dynamical realisation* of $<$.
:::

:::{prf:proposition} Properties of the dynamical realisation
:label: prop-dynamical-realisation

Let $(G,<)$ be a non-trivial countable left-ordered group with an enumeration,
and $\rho$ its dynamical realisation. Then $\rho$ is faithful, the order is
recovered as $g>1$ if and only if $\rho(g)(0)>0$, and $\rho(G)$ has no global
fixed point. The dynamical
realisation depends on the enumeration.
:::

:::{prf:definition} Relatively convex subgroups
:label: def-relatively-convex

A subgroup of a group $G$ is *relatively convex* if it is convex, in the
sense of {prf:ref}`def-convex-subgroup`, for some left order of $G$. The convex subgroups of a left order form
a chain closed under unions and intersections, as in
{prf:ref}`prop-convex-chain`.
:::

:::{prf:proposition}
:label: prop-convex-cosets

A subgroup $C$ of a left-orderable group $G$ is relatively convex if and only if
the set $G/C$ of left cosets has a total order invariant under left
multiplication by $G$. In particular, the
kernel of a homomorphism from a left-orderable group onto a left-orderable
group is relatively convex.
:::

:::{prf:proposition}
:label: prop-stabilisers-convex

If $G$ acts faithfully on a totally ordered set $X$ by order-preserving
bijections, then $G$ is left-orderable and the stabiliser of every point of $X$
is relatively convex.
:::

:::{prf:proof}
Choose a well-order $\prec$ of $X$ beginning with the given point $x_0$, and
for $f\neq g$ compare $f(x)$ and $g(x)$ at the $\prec$-least point $x$ where
they differ (compare {prf:ref}`ex-homeo-line`). This is a left order in which
the stabiliser of $x_0$ is convex.
:::

:::{prf:proposition}
:label: prop-intersection-relatively-convex

Every intersection of relatively convex subgroups of a left-orderable group is
relatively convex.
:::

:::{prf:proof}
If $C_i$ is convex for a left order $<_i$, order each $G/C_i$ invariantly by
{prf:ref}`prop-convex-cosets`, and $\prod_iG/C_i$ lexicographically
along a well-order of the index set. Adding a copy of $G$ above this product,
with a left order of $G$, makes the action of $G$ faithful; the stabiliser of
the point $(C_i)_i$ is $\bigcap_iC_i$, which is relatively convex by
{prf:ref}`prop-stabilisers-convex`.
:::

% history

Cantor characterised the order type of the rational numbers in 1895, as in {prf:ref}`thm-cantor`
{cite:p}`Cantor1895`. Groups of order automorphisms of totally ordered sets were studied by Cohn
in 1957 {cite:p}`Cohn1957`. Conrad proved in 1959 that every group of order-preserving
permutations of a totally ordered set can be right-ordered, and that every right-ordered group
acts in this way on itself (Section 5 of {cite}`Conrad1959`). Holland showed in 1963 that every
lattice-ordered group, too, acts faithfully by order automorphisms on a totally ordered set
{cite:p}`Holland1963`.

For countable groups the ordered set can be replaced by the real line, as in
{prf:ref}`thm-homeo-embedding`. Navas calls this criterion classical and refers for it to the
survey of Ghys on groups acting on the circle (Section 2.1 of {cite}`Navas2010`;
{cite}`Ghys2001`). Navas gave the action of {prf:ref}`def-dynamical-realisation` its name, noted
that it has no global fixed point, and noted that the realisations obtained from different
enumerations of the group are all topologically conjugate. In the same paper the dynamical
realisation is the tool for the study of one-sided orders, and new proofs of several algebraic
theorems are obtained with it {cite:p}`Navas2010`.

Relatively convex subgroups are treated in the fifth chapter of the book of Kopytov and Medvedev
on right-ordered groups {cite:p}`KopytovMedvedev1996`. The text follows the second chapter of
the book of Clay and Rolfsen {cite:p}`ClayRolfsen2016`.
