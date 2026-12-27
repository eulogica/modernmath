(sec-strict-maps)=
# Strict maps

A continuous map $f\colon X\to Y$ induces a continuous bijection from the quotient space of
$X$ by the relation $f(x)=f(x')$ onto the subspace $f(X)$ of $Y$. The map is strict if this
bijection is a homeomorphism. Continuous open maps, continuous closed maps, quotient maps, and
embeddings are strict; quotient maps are the surjective strict maps, and embeddings the
injective ones ({prf:ref}`prop-strict-surjective-injective`). For homomorphisms of
topological groups, strict maps are the strict morphisms of
{prf:ref}`prop-strict-morphisms`.

For a map $f\colon X\to Y$, the relation $f(x)=f(x')$ on $X$ is written $E(f)$, as in
[](#sec-quotient-spaces), and $\bar f\colon X/E(f)\to f(X)$ is the bijection that
sends the class of $x$ to $f(x)$.

:::{prf:definition} Strict map
:label: def-strict-map

Let $X$ and $Y$ be topological spaces. A map $f\colon X\to Y$ is *strict* if the map
$x\mapsto f(x)$ from $X$ onto the subspace $f(X)$ of $Y$ is a quotient map.
:::

:::{prf:theorem} Characterisations of strict maps
:label: thm-strict-map-criteria

Every strict map is continuous. Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a
continuous map. The following are equivalent:

- (a) $f$ is strict;
- (b) the bijection $\bar f\colon X/E(f)\to f(X)$ that sends the class of $x$ to $f(x)$ is a
   homeomorphism of the quotient space onto the subspace $f(X)$;
- (c) the injection $X/E(f)\to Y$ that sends the class of $x$ to $f(x)$ is an embedding;
- (d) $f(U)$ is open in the subspace $f(X)$ for every open set $U\subseteq X$ with
   $f^{-1}(f(U))=U$;
- (e) $f(F)$ is closed in the subspace $f(X)$ for every closed set $F\subseteq X$ with
   $f^{-1}(f(F))=F$.

:::

:::{prf:proof}
Let $q\colon X\to f(X)$ be the map $x\mapsto f(x)$, so that $f$ is the composite of $q$ and the
inclusion of $f(X)$ in $Y$. If $q$ is a quotient map, it is continuous, and so is $f$.

(a) and (b) are equivalent by {prf:ref}`prop-quotient-maps`, applied to the surjection
$q$, for which $E(q)=E(f)$. The map in (c) is the composite of $\bar f$ and the inclusion of
$f(X)$. If $\bar f$ is a homeomorphism, this composite is an embedding, and conversely an
embedding is a homeomorphism onto its image ({prf:ref}`prop-embeddings`). So (b) and
(c) are equivalent.

The map $q$ is continuous ({prf:ref}`prop-subspace-maps`), so it is a quotient map if
and only if every $B\subseteq f(X)$ with $q^{-1}(B)$ open is open in $f(X)$. The sets
$U=q^{-1}(B)$ with $B\subseteq f(X)$ are the sets $U\subseteq X$ with $f^{-1}(f(U))=U$, and
$f(U)=B$. So (a) and (d) are equivalent. By {prf:ref}`prop-quotient-maps` the same holds
with closed sets, so (a) and (e) are equivalent.
:::

:::{prf:proposition} Examples of strict maps
:label: prop-strict-map-examples

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a map.

1. If $f$ is continuous and open, or continuous and closed, then $f$ is strict.
1. If $f$ is a quotient map, an embedding, or a homeomorphism, then $f$ is strict. In
   particular, the identity of $X$ is strict.

:::

:::{prf:proof}
Let $q\colon X\to f(X)$ be the map $x\mapsto f(x)$. (1) The map $q$ is a continuous surjection.
If $f$ is open and $U\subseteq X$ is open, then $q(U)=f(U)$ is open in $Y$, hence in $f(X)$. So
$q$ is open, and likewise $q$ is closed if $f$ is. By {prf:ref}`prop-quotient-criteria`,
$q$ is a quotient map.

(2) If $f$ is a quotient map, then $f(X)=Y$ and $q=f$. If $f$ is an embedding, $q$ is a
homeomorphism ({prf:ref}`prop-embeddings`), and homeomorphisms are quotient maps
({prf:ref}`prop-quotient-maps`) and embeddings.
:::

:::{prf:proposition} Surjective and injective strict maps
:label: prop-strict-surjective-injective

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a map.

1. The map $f$ is a quotient map if and only if it is strict and surjective.
1. The map $f$ is an embedding if and only if it is strict and injective.
1. The map $f$ is a homeomorphism if and only if it is strict and bijective.

:::

:::{prf:proof}
Quotient maps are surjective, embeddings are injective, and homeomorphisms are bijective, and
they are strict by {prf:ref}`prop-strict-map-examples`. Conversely, let $f$ be strict,
so that the map $q\colon X\to f(X)$, $x\mapsto f(x)$, is a quotient map. If $f$ is surjective,
then $f=q$ is a quotient map. If $f$ is injective, then $q$ is an injective quotient map, hence
a homeomorphism by {prf:ref}`prop-quotient-map-composition`, and $f$ is the composite of
$q$ and the inclusion of $f(X)$ in $Y$, which is an embedding by
{prf:ref}`prop-embeddings`. If $f$ is bijective, then $f=q$ is a homeomorphism.
:::

:::{prf:proposition} Composition with quotient maps and embeddings
:label: prop-strict-map-composition

Let $X$, $Y$, and $Z$ be topological spaces and $f\colon X\to Y$ and $g\colon Y\to Z$ maps.

1. If $f$ is a quotient map, then $g\circ f$ is strict if and only if $g$ is strict.
1. If $g$ is an embedding, then $g\circ f$ is strict if and only if $f$ is strict.

In particular this holds if $f$, or $g$, is a homeomorphism.
:::

:::{prf:proof}
(1) Since $f$ is surjective, $g(f(X))=g(Y)$. Let $r\colon Y\to g(Y)$ be the map
$y\mapsto g(y)$, so that $r\circ f\colon X\to g(Y)$ is the map $x\mapsto g(f(x))$. If $r$ is a
quotient map, so is $r\circ f$. Conversely, let $r\circ f$ be a quotient map. Then $r\circ f$ is
continuous, so $r$ is continuous by {prf:ref}`prop-quotient-universal`, and $r$ is a
quotient map by {prf:ref}`prop-quotient-map-composition`.

(2) Let $q\colon X\to f(X)$ be the map $x\mapsto f(x)$. The restriction of $g$ to the subspace
$f(X)$ is an embedding, so $g$ induces a homeomorphism $k$ of $f(X)$ onto $g(f(X))$
({prf:ref}`prop-embeddings`), and $k\circ q\colon X\to g(f(X))$ is the map
$x\mapsto g(f(x))$. Homeomorphisms are quotient maps, so if $q$ is a quotient map, so is
$k\circ q$, and if $k\circ q$ is a quotient map, so is $q=k^{-1}\circ(k\circ q)$
({prf:ref}`prop-quotient-map-composition`). The last assertion follows, since
homeomorphisms are quotient maps and embeddings.
:::

:::{prf:example} Composites of strict maps
:label: ex-composite-of-strict-maps

The composite of two strict maps need not be strict. Let
$\pi\colon\mathbb{R}\to\mathbb{R}/\mathbb{Z}$ be the canonical map onto the quotient space by the
relation $x-x'\in\mathbb{Z}$ and $j$ the inclusion of the subspace $[0,1)$ in $\mathbb{R}$. Then
$j$ is an embedding and $\pi$ is a quotient map, so both are strict. The composite $\pi\circ j$ is
bijective. If it were strict, it would be a homeomorphism, and the image $B$ of the open set
$[0,\frac12)$ of $[0,1)$ would be open. But
$\pi^{-1}(B)=\bigcup_{n\in\mathbb{Z}}[n,n+\frac12)$ is not open in $\mathbb{R}$.
:::

% history

Whether a continuous map determines the topology of its image was first settled for special
maps. In 1927 Alexandroff answered the question for the closed ones: such a map identifies its
image with the space of its fibres {cite:p}`Alexandroff1927`. In 1932 Baer and Levi showed that
this holds for a map onto a space exactly when the topology of the image is the finest one for
which the map is continuous {cite:p}`BaerLevi1932`. For topological groups, van Dantzig asserted
in 1932 that every continuous homomorphism arises from a quotient {cite:p}`VanDantzig1932`;
Freudenthal pointed out in 1936 that this fails in general, and proved it for open homomorphisms
of separable groups {cite:p}`Freudenthal1936`.

The criterion of {prf:ref}`thm-strict-map-criteria` by open and by closed sets is a proposition
of Bourbaki (Chapter I, §3, no. 5, Proposition 8 of {cite}`Bourbaki1989`), who decomposes every
continuous map into a surjection onto a quotient space, a bijection, and the inclusion of a
subspace. Bourbaki gives no name to the maps whose bijection is a homeomorphism, but calls the
continuous homomorphisms of topological groups with this property strict morphisms (Chapter III,
§2, no. 8, Definition 1 of {cite}`Bourbaki1989`). The use of the word for maps between arbitrary
topological spaces, which the text adopts, is that of Mathlib, as is the division of the results
into {prf:ref}`prop-strict-map-examples` to {prf:ref}`prop-strict-map-composition`.

% formalisation-note

The statements are formalised in Mathlib, in the file
`Topology/Maps/Strict/Basic.lean`, by Ziyan Wei and Anatole Dedecker.
