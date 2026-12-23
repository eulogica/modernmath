(sec-subspaces)=
# Subspaces and embeddings

A subset of a topological space carries the coarsest topology for which its inclusion is
continuous, whose open sets are the traces of the open sets of the space
({prf:ref}`def-subspace`). Closed sets, neighbourhoods, and closures in a subspace are traced in
the same way ({prf:ref}`prop-subspaces` and {prf:ref}`prop-subspace-closure`), and a map into a
subspace is continuous if and only if it is continuous as a map into the whole space
({prf:ref}`prop-subspace-maps`). An embedding is an injective map for which its domain carries
the inverse image of the topology of its codomain ({prf:ref}`def-embedding`); the embeddings are
the homeomorphisms onto subspaces ({prf:ref}`prop-embeddings`). Finally, the locally closed
sets, the intersections of an open set and a closed set, are the sets that are open in their
closures ({prf:ref}`def-locally-closed` and {prf:ref}`prop-locally-closed`).

A subset $A$ of a topological space $X$ is regarded as a topological space with the
topology of {prf:ref}`def-subspace`, unless the contrary is said, and
$\iota_A\colon A\to X$ denotes its inclusion. A map whose domain
carries the inverse image of the topology of its codomain is called *inducing*,
and an injective inducing map an *embedding*; elsewhere the embeddings are also called
homeomorphic embeddings. Homeomorphisms are those of
{prf:ref}`def-homeomorphism`.

:::{prf:definition} Subspace
:label: def-subspace

Let $X$ be a topological space and $A\subseteq X$. The *topology induced* on $A$
by the topology of $X$, or *subspace topology*, is the inverse image of the
topology of $X$ under the inclusion $\iota_A\colon A\to X$: its open sets are the sets
$U\cap A$ with $U$ open in $X$, and it is the coarsest topology on $A$ for which
$\iota_A$ is continuous. The set $A$ with this topology is a *subspace* of $X$.
:::

:::{prf:proposition} Subspaces
:label: prop-subspaces

Let $X$ be a topological space and $B\subseteq A\subseteq X$.

1. The closed sets of the subspace $A$ are the sets $F\cap A$ with $F$ closed in
   $X$, and for $x\in A$ the neighbourhoods of
   $x$ in $A$ are the sets $V\cap A$ with $V$ a neighbourhood of $x$ in $X$.
1. The topology of $B$ as a subspace of the subspace $A$ is the topology of $B$ as a
   subspace of $X$.
1. If $A$ is open in $X$, every set open in $A$ is open in $X$; if $A$ is closed in
   $X$, every set closed in $A$ is closed in $X$.

:::

:::{prf:proof}
The closed sets of $A$ are the complements in $A$ of the sets $U\cap A$ with $U$ open
in $X$, that is, the sets $(X\setminus U)\cap A$ ({prf:ref}`prop-initial-topologies`).
A set $W\subseteq A$ is a neighbourhood of $x$ in $A$ if it contains a set $U\cap A$
with $U$ open in $X$ and $x\in U$; then $W=(W\cup(X\setminus A))\cap A$ and
$W\cup(X\setminus A)$ contains $U$, so it is a neighbourhood of $x$ in $X$; conversely
$V\cap A$ contains $U\cap A$ whenever $V$ contains an open set $U$ containing $x$
({prf:ref}`prop-neighbourhoods`). For the second part, the open sets of $B$ as
a subspace of $A$ are the sets $(U\cap A)\cap B=U\cap B$ with $U$ open in $X$, which are
the open sets of $B$ as a subspace of $X$. For the third part, if $A$ is open, a set
$U\cap A$ with $U$ open is an intersection of two open sets, hence open; the closed
case is the same with closed sets ({prf:ref}`prop-open-closed-sets`).
:::

:::{prf:proposition} Closure in a subspace
:label: prop-subspace-closure

Let $X$ be a topological space and $B\subseteq A\subseteq X$. The closure of $B$ in the
subspace $A$ is $A\cap\overline{B}$, where $\overline{B}$ is the closure of $B$ in $X$.
Consequently $B$ is dense in $A$ if and only if $A\subseteq\overline{B}$.
:::

:::{prf:proof}
Let $x\in A$. By {prf:ref}`prop-subspaces`, the neighbourhoods of $x$ in $A$
are the sets $V\cap A$ with $V$ a neighbourhood of $x$ in $X$, and
$(V\cap A)\cap B=V\cap B$. So every neighbourhood of $x$ in $A$ meets $B$ if and only
if every neighbourhood of $x$ in $X$ meets $B$, that is, $x$ lies in the closure of $B$
in $A$ if and only if $x\in\overline{B}$ ({prf:ref}`prop-closure`). The set $B$ is dense
in $A$ if and only if its closure in $A$, which is $A\cap\overline{B}$, is $A$.
:::

:::{prf:proposition} Maps into and from subspaces
:label: prop-subspace-maps

Let $X$, $Y$, and $Z$ be topological spaces, $A\subseteq X$, and $B\subseteq Y$.

1. The inclusion $\iota_A$ is continuous, and a map $g\colon Z\to A$ is continuous if
   and only if $\iota_A\circ g$ is continuous. In particular, if $f\colon Z\to X$ is
   continuous and $f(Z)\subseteq A$, then $f$ is continuous as a map from $Z$ to the
   subspace $A$.
1. If $f\colon X\to Y$ is continuous and $f(A)\subseteq B$, the map from $A$ to $B$
   that agrees with $f$ is continuous; in particular the restriction $f|_A\colon A\to Y$
   is continuous.
1. A map $f\colon X\to Y$ is continuous on $A$ if and only if its restriction
   $f|_A\colon A\to Y$ is continuous.
:::

:::{prf:proof}
The first part is the case of the inclusion of {prf:ref}`prop-initial-topologies`,
by which a map into a set carrying an initial topology is continuous if and only if
its composites with the maps defining the topology are; the subspace topology is the
initial topology of $\iota_A$. In the second part, the map $A\to B$ agreeing with $f$
is continuous by the first part, since its composite with $\iota_B$ is
$f\circ\iota_A$, which is continuous ({prf:ref}`prop-continuous-composition`).
For the third, let $x\in A$. The neighbourhoods of $x$ in $A$ are the sets $V\cap A$
with $V$ a neighbourhood of $x$ in $X$ ({prf:ref}`prop-subspaces`), so $f|_A$ is
continuous at $x$ if and only if for every neighbourhood $W$ of $f(x)$ there is a
neighbourhood $V$ of $x$ with $f(V\cap A)\subseteq W$, which is continuity of $f$ at $x$
relative to $A$ ({prf:ref}`def-relative-continuity`).
:::

:::{prf:definition} Inducing map, embedding
:label: def-embedding

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a map. The map $f$ is
*inducing* if the topology of $X$ is the inverse image under $f$ of the topology
of $Y$, that is, if the open sets of $X$ are the sets $f^{-1}(V)$ with $V$ open in $Y$.
It is an *embedding* if it is inducing and injective. The inclusion of a subspace
is an embedding ({prf:ref}`def-subspace`); equivalently, the embeddings are the composites of a homeomorphism of $X$
onto a subspace $L$ of $Y$ with the inclusion of $L$ (cf. {prf:ref}`prop-embeddings`).
:::

:::{prf:proposition} Embeddings
:label: prop-embeddings

Let $X$, $Y$, $Z$, and $W$ be topological spaces and $f\colon X\to Y$ and
$g\colon Y\to Z$ maps.

1. The map $f$ is inducing if and only if for every $x\in X$ a set $V\subseteq X$ is
   a neighbourhood of $x$ exactly when it contains $f^{-1}(U)$ for a neighbourhood $U$
   of $f(x)$. If $f$ is
   inducing, it is continuous, a map $h\colon W\to X$ is continuous if and only if
   $f\circ h$ is continuous,
   and the closure of every $A\subseteq X$ is $f^{-1}\bigl(\overline{f(A)}\bigr)$.
1. If $f$ and $g$ are inducing, so is $g\circ f$; if $g$ is inducing, then $g\circ f$
   is inducing if and only if $f$ is. The same holds with embeddings in place of
   inducing maps; in particular composites of embeddings are embeddings.
1. The inclusion of a subspace and every homeomorphism are embeddings. If $f$ is an
   embedding, the map from $X$ to the subspace $f(X)$ of $Y$ that agrees with $f$ is a
   homeomorphism.

:::

:::{prf:proof}
If the topology of $X$ is the inverse image of that of $Y$, a neighbourhood of $x$
contains an open set $f^{-1}(U)$ containing $x$, with $U$ open and $f(x)\in U$, and
every set containing such a set $f^{-1}(U)$ is a neighbourhood of $x$, as $f^{-1}(U)$ is
open. Conversely, suppose the condition on neighbourhoods. Then $f^{-1}(U)$ is a
neighbourhood of $x$ for every neighbourhood $U$ of $f(x)$, so $f$ is continuous and
every $f^{-1}(V)$ with $V$ open is open; and if $O\subseteq X$ is open, then for every
$x\in O$ there is an open set $U_x$ containing $f(x)$ with $f^{-1}(U_x)\subseteq O$, so
$O=f^{-1}\bigl(\bigcup_{x\in O}U_x\bigr)$ ({prf:ref}`prop-neighbourhoods`). The
statement on continuity is the case of one map of
{prf:ref}`prop-initial-topologies`. For the
closure, $x\in\overline{A}$ if and only if every $f^{-1}(U)$ with $U$ a neighbourhood
of $f(x)$ meets $A$, that is, every such $U$ meets $f(A)$, that is,
$f(x)\in\overline{f(A)}$ ({prf:ref}`prop-closure`). The second part is the
transitivity of inverse images of topologies, $(g\circ f)^{-1}(V)=f^{-1}(g^{-1}(V))$:
if the topology of $Y$ is the inverse image of that of $Z$, the inverse images under
$f$ of the open sets of $Y$ are the inverse images under $g\circ f$ of the open sets of
$Z$; composites of injective maps are injective, and if $g\circ f$ is injective, so is
$f$. In the third part the inclusion of a subspace is injective and inducing by
{prf:ref}`def-subspace`, and a homeomorphism is a bijection whose inverse image
of the open sets of $Y$ are the open sets of $X$. If $f$ is an embedding, the map
$f'\colon X\to f(X)$ agreeing with $f$ is a bijection; it is inducing by the second
part, since $f=\iota_{f(X)}\circ f'$ and $\iota_{f(X)}$ is inducing, and an inducing
bijection maps the open sets $f'^{-1}(V)$ of $X$ onto the open sets $V$ of $f(X)$, so it
is a homeomorphism ({prf:ref}`prop-homeomorphisms`).
:::

:::{prf:definition} Locally closed set
:label: def-locally-closed

Let $X$ be a topological space, $L\subseteq X$, and $x\in X$. The set $L$ is
*locally closed at* $x$ if there are a neighbourhood $V$ of $x$ and a closed set
$F\subseteq X$ with $V\cap L=V\cap F$, that is, if $V\cap L$ is closed in the subspace
$V$ ({prf:ref}`prop-subspaces`). The set $L$ is *locally closed* if it is
the intersection of an open set and a closed set of $X$. Equivalently, $L$ is locally closed at each of its points
(cf. {prf:ref}`prop-locally-closed`).
:::

:::{prf:proposition} Locally closed sets
:label: prop-locally-closed

Let $X$ be a topological space and $L\subseteq X$. The following are equivalent:

- (a) $L$ is locally closed;
- (b) $L$ is locally closed at each of its points;
- (c) $L$ is open in the subspace $\overline{L}$, that is, $L=U\cap\overline{L}$
   for an open set $U\subseteq X$;
- (d) $\overline{L}\setminus L$ is closed in $X$.

Moreover, open sets and
closed sets are locally closed, the intersection of two locally closed sets is locally
closed, and if $f\colon Y\to X$ is a continuous map from a topological space $Y$ and
$L$ is locally closed, then $f^{-1}(L)$ is locally closed.
:::

:::{prf:proof}
Suppose (a), $L=U\cap F$ with $U$ open and $F$ closed. Then $\overline{L}\subseteq F$, so
$L\subseteq U\cap\overline{L}\subseteq U\cap F=L$, which is (c); and (c) gives (a), as
$\overline{L}$ is closed. If (c) holds, $U$ is a neighbourhood of each point of $L$
with $U\cap L=U\cap\overline{L}$, which is (b). Conversely, suppose (b). For each $x\in L$
there are a neighbourhood $V$ of $x$ and a closed set $F_x$ with $V\cap L=V\cap F_x$;
intersecting with an open set $V_x\subseteq V$ containing $x$ gives
$V_x\cap L=V_x\cap F_x$. If $y\in V_x\cap\overline{L}$ and $W$ is a neighbourhood of
$y$, then $W\cap V_x$ is a neighbourhood of $y$, so it meets $L$; hence $y$ lies in the
closure of $V_x\cap L=V_x\cap F_x$, which is contained in $F_x$
({prf:ref}`prop-closure`). So $V_x\cap\overline{L}\subseteq V_x\cap F_x
=V_x\cap L$. The union $U$ of the sets $V_x$ is open, contains $L$, and
$U\cap\overline{L}\subseteq L$, which is (c). Finally, (c) is
equivalent to (d): if $L=U\cap\overline{L}$ with $U$ open, then
$\overline{L}\setminus L=\overline{L}\setminus U$ is closed; and if
$\overline{L}\setminus L$ is closed, $U=X\setminus(\overline{L}\setminus L)$ is open and
$U\cap\overline{L}=L$. Open and closed sets are intersections of themselves with $X$;
$(U\cap F)\cap(U'\cap F')=(U\cap U')\cap(F\cap F')$; and
$f^{-1}(U\cap F)=f^{-1}(U)\cap f^{-1}(F)$, whose terms are open and closed for
continuous $f$ ({prf:ref}`thm-continuity-criteria`).
:::

% history

Subspaces are due to Hausdorff, who in the book of 1914 called a subset of a set $M$ relatively
closed, or relatively open, when it is the trace on $M$ of a closed or of an open set, and
observed that the traces on $M$ of the neighbourhoods of its points satisfy the axioms on
neighbourhoods again, so that every set of points is itself a space (Chapter VII, §6, pp.
240–242 of {cite}`Hausdorff1914`); the systematic study of subspaces begins there (notes to
Section 2.1 of {cite}`Engelking1989`). Kuratowski introduced the corresponding relative notions
for the closure in 1922 {cite:p}`Kuratowski1922Closure`. Before that, in 1910, Fréchet had
compared the dimensions of two abstract sets by asking whether the one is homeomorphic to a part
of the other, that is, whether there is an embedding between them {cite:p}`Frechet1910`. The
subspace topology as the coarsest topology for which the inclusion is continuous, a case of the
initial topologies, is the point of view of Bourbaki.

The text follows Bourbaki (Chapter I, §3, no. 1–3 of {cite}`Bourbaki1989`) and Engelking
(Section 2.1 of {cite}`Engelking1989`). Bourbaki defines a set to be locally closed when it is
locally closed at each of its points, and proves the equivalence with the definition given here
and with the condition (c) of {prf:ref}`prop-locally-closed` (Chapter I, §3, no. 3, Proposition
5 of {cite}`Bourbaki1989`). Engelking calls the embeddings homeomorphic embeddings, and defines
them as the composites of a homeomorphism onto a subspace with the inclusion of the subspace.
The word “inducing” is that of Mathlib.

% formalisation-note

The statements of this entry are formalised in Mathlib. In the folder
`Mathlib/Topology` they are in the files `Defs/Basic.lean`,
`Defs/Filter.lean`, `Defs/Induced.lean`, and `Basic.lean` (by
Johannes Hölzl, Mario Carneiro, and Jeremy Avigad), `Constructions.lean` and
`Maps/Basic.lean` (by Johannes Hölzl, Mario Carneiro, and Patrick Massot),
`Order.lean` (by Johannes Hölzl and Mario Carneiro), `ContinuousOn.lean`
(by Sébastien Gouëzel), `Homeomorph/Defs.lean` and `Homeomorph/Lemmas.lean`
(by Johannes Hölzl, Patrick Massot, Sébastien Gouëzel, Zhouhang Zhou, and Reid Barton),
and `LocallyClosed.lean` (by Andrew Yang and Anatole Dedecker).
Mathlib describes a subspace as the subtype of a set, a type of its own whose
elements are the points of the set, and its inclusion as the coercion
`Subtype.val`. It writes the conditions of
{prf:ref}`prop-locally-closed` with the *coborder* of a set, the complement
of $\overline{L}\setminus L$.
