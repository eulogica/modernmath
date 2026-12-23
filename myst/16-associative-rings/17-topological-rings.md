(sec-topological-rings)=
# Topological rings and modules

A topological ring is a ring with a topology in which addition, negation, and
multiplication are continuous; its additive group is then an abelian
topological group, and a filter of neighbourhoods of $0$ determines the
topology. Ideals, quotients, products, and completions behave as for groups:
every Hausdorff topological ring is a dense subring of a complete one, unique
up to isomorphism. Topological modules over a topological ring are defined in
the same way. The invertible elements of a topological ring form a topological
group, for a topology that can be finer than the induced one
([](#sec-groups-of-units)).

:::{prf:definition} Topological ring
:label: def-topological-ring

A *topological ring* is a ring $A$ with a topology for which the maps
$(x,y)\mapsto x-y$ and $(x,y)\mapsto xy$ from $A\times A$ to $A$ are
continuous; equivalently, $(A,+)$ is a topological group and the
multiplication is continuous. The uniformity of
a topological ring is that of its additive group, and the ring is
*complete* if its additive group is complete. Every
discrete ring and every indiscrete ring is a topological ring, and so are the
fields $\mathbb{R}$ and $\mathbb{C}$ and the ring $\mathbb{J}_p$ of $p$-adic
integers with its compact topology.
In a topological ring every left or right multiplication $x\mapsto ax$,
$x\mapsto xa$ is continuous.
:::

:::{prf:theorem}
:label: thm-ring-neighbourhoods

Let $A$ be a ring. The filter $\mathcal{V}$ of neighbourhoods of $0$ for a
ring topology on $A$ satisfies conditions (i) and (ii) of
{prf:ref}`thm-identity-neighbourhoods` for the additive group and:

1. for every $U\in\mathcal{V}$ and $a\in A$ there is $V\in\mathcal{V}$ with
   $aV\cup Va\subseteq U$;
1. for every $U\in\mathcal{V}$ there is $V\in\mathcal{V}$ with $VV\subseteq U$.

Conversely, every filter on $A$ with these properties is the filter of
neighbourhoods of $0$ for a unique ring topology on $A$.
:::

:::{prf:proof}
The additive group topology exists by {prf:ref}`thm-identity-neighbourhoods`.
For continuity of the multiplication at $(a,b)$, given $U\in\mathcal{V}$ choose
$V$ with $V+V+V\subseteq U$ and then $W$ with $WW\subseteq V$, $aW\subseteq V$,
and $Wb\subseteq V$; then
$(a+W)(b+W)\subseteq ab+aW+Wb+WW\subseteq ab+U$.
:::

:::{prf:example} Adic topologies
:label: ex-adic-topologies

A filter base of two-sided ideals of a ring $A$ is a basis of neighbourhoods
of $0$ for a ring topology, a *linear* ring topology. For a two-sided ideal
$I$ of $A$, the powers $I^n$ give the *$I$-adic topology*. The $p$-adic
topology of $\mathbb{J}_p$ is its $p\mathbb{J}_p$-adic topology. For a field $k$,
the completion of the polynomial ring $k[x_1,\dots,x_n]$ in the
$(x_1,\dots,x_n)$-adic topology is the ring $k[[x_1,\dots,x_n]]$ of formal power
series, with the corresponding adic topology, and it is compact if and only if
$k$ is finite.
:::

:::{prf:proposition}
:label: prop-ring-ideals

Let $A$ be a topological ring. The closure of a left, right, or two-sided ideal
is an ideal of the same kind; more generally, if $H$ is a dense subring of $A$,
the closure in $A$ of a subring or ideal of $H$ is a subring or ideal of $A$ of
the same kind. For a two-sided
ideal $I$, the quotient ring $A/I$ with the quotient topology is a topological
ring; in particular the closure $N$ of $\{0\}$ is a closed two-sided ideal and
$A/N$ is a Hausdorff topological ring, the *Hausdorff ring associated*
with $A$; and products of topological rings are topological rings. The connected
component of $0$ in a topological ring is a two-sided ideal, so a topological
ring that is a division ring is either connected or totally disconnected.
:::

:::{prf:theorem} Completion of a topological ring
:label: thm-ring-completion

Every Hausdorff topological ring $A$ is topologically isomorphic to a dense subring
of a complete Hausdorff ring $\widehat A$, unique up to isomorphism, its
*completion*; $\widehat A$ is commutative, or has an identity, if $A$
has, and every continuous homomorphism from $A$ to a complete Hausdorff ring
extends uniquely to $\widehat A$.
:::

:::{prf:proof}
We use repeatedly that two continuous maps into a Hausdorff space that agree
on a dense subset are equal, since the set where they agree is closed. The
additive group of $A$ is abelian, so its left and right uniformities coincide,
and it has a completion $\widehat A$ ({prf:ref}`thm-weil-completion`
and {prf:ref}`thm-raikov-completion`): a complete Hausdorff abelian group
containing $A$, with its topology, as a dense subgroup. The multiplication of
$A$, as a map from $A\times A$ to $\widehat A$, is continuous, and it is
$\mathbb{Z}$-bilinear because it is distributive; by
{prf:ref}`thm-bilinear-extension` it extends to a continuous
$\mathbb{Z}$-bilinear map $\widehat A\times\widehat A\to\widehat A$, and
bilinearity is the distributivity of this multiplication. It is associative,
because $(x,y,z)\mapsto(xy)z$ and $(x,y,z)\mapsto x(yz)$ are continuous on
$\widehat A^3$ and agree on the dense subset $A^3$. So $\widehat A$ is a
complete Hausdorff topological ring ({prf:ref}`def-topological-ring`)
containing $A$ as a dense subring. In the same way, if $A$ is commutative,
$(x,y)\mapsto xy$ and $(x,y)\mapsto yx$ agree on $A^2$, so $\widehat A$ is
commutative; and if $A$ has an identity $1$, the maps $x\mapsto 1x$ and
$x\mapsto x1$ agree with the identity map on $A$, so $1$ is an identity of
$\widehat A$.

Let $\varphi$ be a continuous homomorphism from $A$ to a complete Hausdorff
ring $B$. As a continuous homomorphism of the additive groups, it extends
uniquely to a continuous homomorphism $\widehat\varphi\colon\widehat A\to B$
of additive groups ({prf:ref}`thm-raikov-completion`). The continuous maps
$(x,y)\mapsto\widehat\varphi(xy)$ and
$(x,y)\mapsto\widehat\varphi(x)\widehat\varphi(y)$ agree on $A\times A$, so
$\widehat\varphi$ is multiplicative, and it maps the identity to
$\varphi(1)$ when $A$ has one; it is the only continuous extension, since any
two agree on $A$. Finally, if $C$ is another complete Hausdorff ring containing
$A$ as a dense subring with its topology, the additive group of $C$ is a
completion of that of $A$ ({prf:ref}`def-raikov-completion`), so what
was just shown applies to $C$ as well: the inclusions of $A$ in $C$ and in
$\widehat A$ extend to continuous homomorphisms $\widehat A\to C$ and
$C\to\widehat A$ whose composites extend the identity of $A$, and so are the
identities. Hence $\widehat A$ and $C$ are topologically isomorphic rings.
:::

:::{prf:definition} Topological modules
:label: def-topological-module

Let $A$ be a topological ring with an identity. A *topological left
$A$-module* is a left $A$-module $E$ with a topology compatible with its
additive group for which the map $(\lambda,x)\mapsto\lambda x$ from $A\times E$
to $E$ is continuous. Topological
vector spaces over $\mathbb{R}$ or $\mathbb{C}$ are topological modules, and
every abelian topological group is a topological $\mathbb{Z}$-module for the
discrete topology on $\mathbb{Z}$; if a filter base $\mathcal{B}$ of two-sided
ideals defines the topology of $A$, the sets $\mathfrak{a}E$,
$\mathfrak{a}\in\mathcal{B}$, are a basis of neighbourhoods of $0$ for a
topological module structure on every $A$-module $E$. As for rings, the
module topologies are characterised by their filters of neighbourhoods of $0$.
:::

:::{prf:proposition}
:label: prop-module-constructions

Submodules, quotient modules by submodules with the quotient topology, and
products of topological modules over a topological ring $A$ are topological
modules. If $A$ and $E$ are Hausdorff, the module operation extends by
continuity to $\widehat A\times\widehat E$ and makes the completion
$\widehat E$ of the additive group of $E$ a topological $\widehat A$-module,
the completion of $E$.
:::

% history

Rings with a topology were used before they had a definition. Hensel's $p$-adic numbers are of
this kind ([](#sec-topological-fields)). In 1925 Prüfer founded the theory of algebraic numbers
anew on ideal numbers, which are solutions of infinite systems of congruences, and proved that
their ring decomposes into the $\mathfrak{p}$-adic fields of Hensel {cite:p}`Pruefer1925`. In
present terms this is a completion for a linear topology. Warner sees in this paper the
beginning of the study of topological rings, although it uses no topological language (Section
45 of {cite}`Warner1993`).

The definition is due to van Dantzig, in the thesis of 1931 {cite:p}`VanDantzig1931` and in the
first of three papers on topological algebra {cite:p}`VanDantzig1932`. Van Dantzig assumed a
countable base and used sequences. In that setting a topological ring can be completed if and
only if the product of a sequence that tends to $0$ and a Cauchy sequence always tends to $0$.
Warner remarks that this condition was later shown to hold in all cases (Section 45 of
{cite}`Warner1993`), as in {prf:ref}`thm-ring-completion`. The second paper, of 1935, treats the
completions of a ring for a decreasing sequence of ideals, and among them those for the powers
of a prime ideal {cite:p}`VanDantzig1935`, the adic topologies of {prf:ref}`ex-adic-topologies`.
For local noetherian rings Krull showed in 1938 that the completion for the powers of the
maximal ideal is again a local noetherian ring {cite:p}`Krull1938`.

The structure of locally compact rings was studied from the 1930s on. Jacobson and Taussky
proved in 1935 that a connected, separable, locally compact ring in which no element except $0$
annihilates the ring on both sides is an algebra of finite dimension over the real numbers
{cite:p}`JacobsonTaussky1935`. Kaplansky developed the theory further in several papers,
beginning with one on compact rings; that of 1947 is cited in [](#sec-groups-of-units)
{cite:p}`Kaplansky1947`.

The text follows Section 6 of Chapter III of Bourbaki {cite:p}`Bourbaki1989` and Chapter 16 of
the book of Außenhofer, Dikranjan, and Giordano Bruno
{cite:p}`AussenhoferDikranjanGiordanoBruno2022`. Warner's book {cite:p}`Warner1993` is a
detailed account of the subject.
