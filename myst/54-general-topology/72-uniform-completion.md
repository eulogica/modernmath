(sec-uniform-completion)=
# Completions of uniform spaces

Every uniform space $X$ has a Hausdorff completion, a complete Hausdorff uniform space with a uniformly inducing map
from $X$ that has a dense image ({prf:ref}`def-uniform-completion`). It is unique up to a unique uniform
isomorphism, and every uniformly continuous map from $X$ to a complete Hausdorff uniform space factors through it in
exactly one way ({prf:ref}`thm-uniform-completion`). This rests on the extension of uniformly continuous maps from
a dense subspace ({prf:ref}`thm-uniform-space-extension`). For metric spaces the completion is that of
{prf:ref}`def-metric-completion`. Completions of topological groups are treated in
[](#sec-group-completions).

Uniform spaces need not be Hausdorff spaces. We therefore begin with the Hausdorff uniform space that is associated
with a uniform space ({prf:ref}`prop-uniform-separation-quotient`). The points of the completion of $X$ are
given by the Cauchy filters on $X$. For this reason this section uses the results of
[](#sec-complete-uniform-spaces).

:::{prf:proposition} Associated Hausdorff uniform space
:label: prop-uniform-separation-quotient

Let $X$ be a uniform space, $X_0$ its separation quotient, and $\pi\colon X\to X_0$ the canonical map.

1. There is exactly one uniformity on $X_0$ for which $\pi$ is uniformly inducing. Its entourages are the sets
   $(\pi\times\pi)(V)$ for the entourages $V$ of $X$, its topology is the quotient topology of $X_0$, and $X_0$ is a
   Hausdorff space. The uniform space $X_0$ is the *Hausdorff uniform space associated with* $X$.
1. For every uniformly continuous map $f$ from $X$ to a Hausdorff uniform space $Y$ there is exactly one map
   $\bar f\colon X_0\to Y$ with $\bar f\circ\pi=f$, and it is uniformly continuous. So for every uniformly continuous map
   $f\colon X\to Y$ to a uniform space $Y$ there is exactly one map $f_0\colon X_0\to Y_0$ with
   $f_0\circ\pi=\pi_Y\circ f$, where $\pi_Y\colon Y\to Y_0$ is the canonical map, and $f_0$ is uniformly continuous.
1. If $f$ is a surjective and uniformly inducing map from $X$ to a Hausdorff uniform space $Y$, then $\bar f$ is a
   uniform isomorphism.

:::

:::{prf:proof}
Let $N$ be the intersection of all entourages of $X$. By {prf:ref}`prop-uniform-separation`, two points
$x,y\in X$ are inseparable if and only if $(x,y)\in N$, and then $\pi(x)=\pi(y)$. Put $\pi^{(2)}=\pi\times\pi$.

(1) For a set $W\subseteq X\times X$ we have $(\pi^{(2)})^{-1}(\pi^{(2)}(W))=N\circ W\circ N$, and
$\pi^{(2)}(W)\circ\pi^{(2)}(W)=\pi^{(2)}(W\circ N\circ W)$. Let $V$ be an entourage of $X$, and let $W$ be an
entourage with $W^3\subseteq V$. As $N\subseteq W$, we get
$$
W\subseteq(\pi^{(2)})^{-1}(\pi^{(2)}(W))\subseteq V\qquad\text{and}\qquad
\pi^{(2)}(W)\circ\pi^{(2)}(W)\subseteq\pi^{(2)}(V).
$$
Moreover $\pi^{(2)}(V)$ contains the diagonal, because $\pi$ is surjective, $\pi^{(2)}(V)^{-1}=\pi^{(2)}(V^{-1})$, and
$\pi^{(2)}(V\cap V')\subseteq\pi^{(2)}(V)\cap\pi^{(2)}(V')$. So the sets $\pi^{(2)}(V)$ form a fundamental system of
entourages of a uniformity on $X_0$ ({prf:ref}`prop-entourage-bases`). A set $U$ that contains $\pi^{(2)}(V)$
is $\pi^{(2)}((\pi^{(2)})^{-1}(U))$, and $(\pi^{(2)})^{-1}(U)\supseteq V$ is an entourage. So every entourage is of
this form. By the first inclusions the uniformity of $X$ is the inverse image of this uniformity under $\pi$.

Let $\mathcal{U}_1$ and $\mathcal{U}_2$ be uniformities on $X_0$ for which $\pi$ is uniformly inducing, and
$U\in\mathcal{U}_1$. Then $(\pi^{(2)})^{-1}(U)$ is an entourage of $X$, so it contains $(\pi^{(2)})^{-1}(U')$ for some
$U'\in\mathcal{U}_2$. As $\pi$ is surjective, $U'\subseteq U$, and so $U\in\mathcal{U}_2$. Hence
$\mathcal{U}_1=\mathcal{U}_2$.

The map $\pi$ is surjective, and it is inducing for the topology $\mathcal{T}_1$ of the uniformity
({prf:ref}`prop-uniform-embeddings`) and for the quotient topology $\mathcal{T}_2$
({prf:ref}`thm-separation-quotient`). For $O\in\mathcal{T}_1$ the set $\pi^{-1}(O)$ is open in $X$, so it is
$\pi^{-1}(O')$ for some $O'\in\mathcal{T}_2$, and $O=O'$ because $\pi$ is surjective. The same holds with
$\mathcal{T}_1$ and $\mathcal{T}_2$ exchanged. So $\mathcal{T}_1=\mathcal{T}_2$. As $X_0$ is a $T_0$ space
({prf:ref}`thm-separation-quotient`), it is a Hausdorff space ({prf:ref}`prop-uniform-separation`).

(2) If $(x,y)\in N$, then $(f(x),f(y))$ belongs to all entourages of $Y$, so $f(x)=f(y)$
({prf:ref}`prop-uniform-separation`). So there is exactly one map $\bar f$ with $\bar f\circ\pi=f$. It is
uniformly continuous: for an entourage $U$ of $Y$ the set $V=(f\times f)^{-1}(U)=(\pi^{(2)})^{-1}((\bar f\times\bar
f)^{-1}(U))$ is an entourage of $X$, and $(\bar f\times\bar
f)^{-1}(U)=\pi^{(2)}(V)$. The second claim is the first one for the map $\pi_Y\circ f$.

(3) The map $\bar f$ is surjective. By (2) it is uniformly continuous, and $\bar f\circ\pi=f$ is uniformly inducing.
Let $U$ be an entourage of $X_0$. Then $(\pi^{(2)})^{-1}(U)$ is an entourage of $X$, so it contains $(f\times
f)^{-1}(U')=(\pi^{(2)})^{-1}((\bar f\times\bar f)^{-1}(U'))$ for some entourage $U'$ of $Y$, and $(\bar f\times\bar
f)^{-1}(U')\subseteq U$. So $\bar f$ is uniformly inducing. As $X_0$ is a $T_0$ space, $\bar f$ is a uniform
embedding, and since it is surjective, it is a uniform isomorphism ({prf:ref}`prop-uniform-embeddings`).
:::

:::{prf:proposition} Extension by continuity to complete spaces
:label: prop-extension-cauchy

Let $i\colon X\to Z$ be a dense inducing map of topological spaces, $Y$ a complete Hausdorff uniform space, and
$f\colon X\to Y$ a map. For $z\in Z$ let $\mathcal{F}_z$ be the filter on $X$ that consists of the sets that contain
$i^{-1}(U)$ for some neighbourhood $U$ of $z$. There is a continuous map $g\colon Z\to Y$ with $g\circ i=f$ if and
only if $f_*(\mathcal{F}_z)$ is a Cauchy filter for every $z\in Z$. This map $g$ is then unique, and $g(z)$ is the
limit of $f_*(\mathcal{F}_z)$.
:::

:::{prf:proof}
The filter $\mathcal{F}_z$ is proper, because $i(X)$ is dense. So $f_*(\mathcal{F}_z)$ is a proper filter on the
complete space $Y$, and it converges if and only if it is a Cauchy filter ({prf:ref}`prop-cauchy-filters`). It
converges to $y$ if and only if every neighbourhood of $y$ contains $f(i^{-1}(U))$ for some neighbourhood $U$ of $z$.
As $Y$ is a $T_3$ space ({prf:ref}`prop-uniform-separation`), the claim is
{prf:ref}`cor-extension-dense-inducing`.
:::

:::{prf:theorem} Extension of uniformly continuous maps
:label: thm-uniform-space-extension

Let $i\colon X\to Z$ be a uniformly inducing map of uniform spaces whose image is dense in $Z$, $Y$ a complete
Hausdorff uniform space, and $f\colon X\to Y$ a uniformly continuous map.

1. There is exactly one continuous map $g\colon Z\to Y$ with $g\circ i=f$, and it is uniformly continuous.
1. If $f$ is uniformly inducing, then $g$ is uniformly inducing. If moreover $Z$ is a complete Hausdorff space and
   $f(X)$ is dense in $Y$, then $g$ is a uniform isomorphism.

:::

:::{prf:proof}
(1) The map $i$ is inducing ({prf:ref}`prop-uniform-embeddings`), so it is dense inducing. Let $z\in Z$ and let
$\mathcal{F}_z$ be the filter of {prf:ref}`prop-extension-cauchy`. The proper filter $i_*(\mathcal{F}_z)$ is
finer than the filter of neighbourhoods of $z$, so it is a Cauchy filter. Hence $\mathcal{F}_z$ is a Cauchy filter,
because $i$ is uniformly inducing, and so is $f_*(\mathcal{F}_z)$, because $f$ is uniformly continuous
({prf:ref}`prop-cauchy-filters`). By {prf:ref}`prop-extension-cauchy` there is exactly one continuous
map $g$ with $g\circ i=f$.

Let $V'$ be a closed entourage of $Y$. The set $(f\times f)^{-1}(V')$ is an entourage of $X$, so there is an entourage
$V$ of $Z$ with $(i\times i)^{-1}(V)\subseteq(f\times f)^{-1}(V')$, and we can choose $V$ open in $Z\times Z$
({prf:ref}`prop-uniform-topology`). The set $D=i(X)\times i(X)$ is dense in $Z\times Z$
({prf:ref}`prop-product-closure`), and $V$ is open, so $V\subseteq\overline{V\cap D}$. The continuous map
$g\times g$ sends $V\cap D$ into $V'$: if $(i(x),i(x'))\in V$, then $(f(x),f(x'))\in V'$. As $V'$ is closed,
$(g\times g)(V)\subseteq V'$. Since the closed entourages form a fundamental system of entourages of $Y$, the map $g$
is uniformly continuous.

(2) Let $f$ be uniformly inducing and $V$ a closed entourage of $Z$. The set $(i\times i)^{-1}(V)$ is an entourage of
$X$, so there is an open entourage $V'$ of $Y$ with $(f\times f)^{-1}(V')\subseteq(i\times i)^{-1}(V)$. The set
$U=(g\times g)^{-1}(V')$ is open in $Z\times Z$, so $U\subseteq\overline{U\cap D}$. If $(i(x),i(x'))\in U$, then
$(f(x),f(x'))\in V'$, so $(i(x),i(x'))\in V$. Hence $U\cap D\subseteq V$, and $U\subseteq V$ because $V$ is closed. So
$g$ is uniformly inducing. If $Z$ is a Hausdorff space, $g$ is a uniform embedding
({prf:ref}`prop-uniform-embeddings`). If $Z$ is also complete, then $g(Z)$ is complete, so it is closed in $Y$
({prf:ref}`prop-complete-uniform-permanence`). It contains $f(X)$. If $f(X)$ is dense, then $g(Z)=Y$, and $g$
is a uniform isomorphism.
:::

:::{prf:definition} Hausdorff completion
:label: def-uniform-completion

Let $X$ be a uniform space. A *Hausdorff completion* of $X$ is a complete Hausdorff uniform space $\widehat{X}$
with a uniformly inducing map $\iota\colon X\to\widehat{X}$ whose image is dense in $\widehat{X}$.
:::

By {prf:ref}`thm-uniform-completion`, every uniform space $X$ has a Hausdorff completion, and any two of them are
isomorphic, by a unique isomorphism that is compatible with the maps from $X$. If $X$ is a Hausdorff space, $\iota$ is
a uniform embedding ({prf:ref}`prop-uniform-embeddings`). Then $\widehat{X}$ is called the *completion* of
$X$, and $X$ is often identified with its image.

:::{prf:theorem} Existence and universal property of the completion
:label: thm-uniform-completion

Let $X$ be a uniform space.

1. The space $X$ has a Hausdorff completion.
1. Let $\iota\colon X\to\widehat{X}$ be a Hausdorff completion of $X$. For every uniformly continuous map $f$ from
   $X$ to a complete Hausdorff uniform space $Y$ there is exactly one continuous map $g\colon\widehat{X}\to Y$ with
   $g\circ\iota=f$, and it is uniformly continuous.
1. Let $\iota\colon X\to\widehat{X}$ and $\kappa\colon X\to\widetilde{X}$ be Hausdorff completions of $X$. There is
   exactly one continuous map $\varphi\colon\widehat{X}\to\widetilde{X}$ with $\varphi\circ\iota=\kappa$, and it is a
   uniform isomorphism.
1. If $X$ is a pseudometric space, every completion of $X$ in the sense of {prf:ref}`def-metric-completion`
   is a Hausdorff completion of the uniform space $X$.

:::

:::{prf:proof}
(2) and (3) follow from {prf:ref}`thm-uniform-space-extension`.

(1) Let $C$ be the set of the Cauchy filters on $X$. For an entourage $V$ of $X$ let $\widetilde{V}$ be the set of the
pairs $(\mathcal{F},\mathcal{G})\in C\times C$ such that $M\times N\subseteq V$ for some $M\in\mathcal{F}$ and
$N\in\mathcal{G}$. Then $(\mathcal{F},\mathcal{F})\in\widetilde{V}$ for $\mathcal{F}\in C$, because $\mathcal{F}$
contains a $V$-small set. We have $\widetilde{V}^{-1}=\widetilde{V^{-1}}$ and
$\widetilde{V\cap V'}\subseteq\widetilde{V}\cap\widetilde{V'}$. If $M\times N\subseteq W$ and $N'\times P\subseteq W$
with $M\in\mathcal{F}$, $N,N'\in\mathcal{G}$, and $P\in\mathcal{H}$, then $N\cap N'\neq\emptyset$ and
$M\times P\subseteq W\circ W$. So $\widetilde{W}\circ\widetilde{W}\subseteq\widetilde{W\circ W}$. By
{prf:ref}`prop-entourage-bases` the sets $\widetilde{V}$ form a fundamental system of entourages of a
uniformity on $C$.

For $x\in X$ the filter $j(x)$ of the neighbourhoods of $x$ belongs to $C$ ({prf:ref}`prop-cauchy-filters`). We
have $(j(x),j(y))\in\widetilde{V}$ if and only if $(x,y)$ belongs to the interior of $V$ in $X\times X$. As the
interiors of the entourages of $X$ form a fundamental system of entourages ({prf:ref}`prop-uniform-topology`),
the map $j\colon X\to C$ is uniformly inducing.

For every $\mathcal{F}\in C$ the filter $j_*(\mathcal{F})$ converges to the point $\mathcal{F}$ of $C$. Namely, let
$V$ be an entourage of $X$, let $W$ be an entourage with $W\circ W\subseteq V$, and let $M\in\mathcal{F}$ be
$W$-small. For $x\in M$ we have $M\times W(x)\subseteq W\circ W\subseteq V$, so $(\mathcal{F},j(x))\in\widetilde{V}$.
Hence $j(M)\subseteq\widetilde{V}(\mathcal{F})$, and this neighbourhood of $\mathcal{F}$ belongs to
$j_*(\mathcal{F})$. In particular $j(X)$ is dense in $C$.

We show that $C$ is complete. By {prf:ref}`prop-complete-uniform-permanence`(4) it is enough to consider a
Cauchy filter $\mathcal{G}$ on $C$ that contains $j(X)$. The sets $j^{-1}(A)$ with $A\in\mathcal{G}$ are nonempty and
generate a proper filter $\mathcal{F}$ on $X$, and $j_*(\mathcal{F})$ is finer than $\mathcal{G}$. So
$j_*(\mathcal{F})$ is a Cauchy filter, and $\mathcal{F}$ is a Cauchy filter because $j$ is uniformly inducing
({prf:ref}`prop-cauchy-filters`), that is, $\mathcal{F}\in C$. As $j_*(\mathcal{F})$ converges to the point
$\mathcal{F}$, this point is a cluster point of the coarser filter $\mathcal{G}$
({prf:ref}`prop-cluster-points`), and the Cauchy filter $\mathcal{G}$ converges to it.

Let $\widehat{X}$ be the Hausdorff uniform space associated with $C$, let $\pi\colon C\to\widehat{X}$ be the canonical
map, which is surjective and uniformly inducing ({prf:ref}`prop-uniform-separation-quotient`), and let
$\iota=\pi\circ j$. Then $\iota$ is uniformly inducing ({prf:ref}`prop-uniform-embeddings`), and $\widehat{X}$
is complete ({prf:ref}`prop-complete-uniform-permanence`(3)). The set $\iota(X)=\pi(j(X))$ is dense in
$\widehat{X}$, because $\pi^{-1}(U)$ is a nonempty open set for every nonempty open set $U\subseteq\widehat{X}$, so it
meets $j(X)$.

(4) Let $\iota\colon X\to\widehat{X}$ be such a completion. The map $\iota$ is isometric, so it is uniformly inducing,
and its image is dense. The metric space $\widehat{X}$ is a Hausdorff space
({prf:ref}`thm-metric-perfectly-normal`), and its uniformity is complete by {prf:ref}`thm-complete-criteria`.
:::

:::{prf:proposition} Completion of maps and products
:label: prop-uniform-completion-maps

For a uniform space $X$ let $\iota_X\colon X\to\widehat{X}$ be a Hausdorff completion.

1. For every uniformly continuous map $f\colon X\to Y$ of uniform spaces there is exactly one continuous map
   $\widehat{f}\colon\widehat{X}\to\widehat{Y}$ with $\widehat{f}\circ\iota_X=\iota_Y\circ f$, and it is uniformly
   continuous. We have $\widehat{\mathrm{id}_X}=\mathrm{id}_{\widehat{X}}$ and
   $\widehat{g\circ f}=\widehat{g}\circ\widehat{f}$ for uniformly continuous maps $f\colon X\to Y$ and $g\colon Y\to Z$.
   If $f$ is uniformly inducing, then $\widehat{f}$ is a uniform embedding, and if moreover $f(X)$ is dense in $Y$, then
   $\widehat{f}$ is a uniform isomorphism.
1. Let $\pi\colon X\to X_0$ be the canonical map to the associated Hausdorff uniform space and
   $\iota\colon X_0\to\widehat{X_0}$ a completion. Then $\iota\circ\pi\colon X\to\widehat{X_0}$ is a Hausdorff completion
   of $X$.
1. If $(X_i)_{i\in I}$ is a family of uniform spaces, the map $\prod_{i\in I}X_i\to\prod_{i\in I}\widehat{X_i}$
   with the components $\iota_{X_i}$ is a Hausdorff completion of $\prod_{i\in I}X_i$.
1. If $A$ is a subspace of $X$, then $\iota_X$ defines a Hausdorff completion $A\to\overline{\iota_X(A)}$ of $A$.
1. Let $f\colon X\times Y\to Z$ be a uniformly continuous map to a complete Hausdorff uniform space. There is
   exactly one continuous map $g\colon\widehat{X}\times\widehat{Y}\to Z$ with $g(\iota_X(x),\iota_Y(y))=f(x,y)$ for all
   $x\in X$ and $y\in Y$, and it is uniformly continuous.

:::

:::{prf:proof}
(1) The first claim is {prf:ref}`thm-uniform-completion`(2) for the map $\iota_Y\circ f$. The maps
$\mathrm{id}_{\widehat{X}}$ and $\widehat{g}\circ\widehat{f}$ are continuous and have the properties that determine
$\widehat{\mathrm{id}_X}$ and $\widehat{g\circ f}$. If $f$ is uniformly inducing, so is $\iota_Y\circ f$, and
$\widehat{f}$ is uniformly inducing by {prf:ref}`thm-uniform-space-extension`(2). As $\widehat{X}$ is a Hausdorff
space, it is a uniform embedding. If $f(X)$ is dense in $Y$, then $\iota_Y(f(X))$ is dense in $\widehat{Y}$, since its
closure contains $\iota_Y(\overline{f(X)})=\iota_Y(Y)$. So $\widehat{f}$ is a uniform isomorphism by the same theorem.

(2) The map $\iota\circ\pi$ is uniformly inducing ({prf:ref}`prop-uniform-embeddings`), and it has the same
image as $\iota$.

(3) A product of uniformly inducing maps is uniformly inducing ({prf:ref}`prop-uniform-embeddings`), and a
product of dense sets is dense ({prf:ref}`prop-product-closure`). The product of the spaces $\widehat{X_i}$ is
complete ({prf:ref}`prop-complete-uniform-permanence`), and it is a Hausdorff space
({prf:ref}`prop-hausdorff-permanence`).

(4) The composite of the inclusion of $A$ with $\iota_X$ is uniformly inducing, and so is the map
$A\to\overline{\iota_X(A)}$ ({prf:ref}`prop-uniform-embeddings`). Its image is dense, and the closed subset
$\overline{\iota_X(A)}$ of $\widehat{X}$ is complete ({prf:ref}`prop-complete-uniform-permanence`).

(5) This is {prf:ref}`thm-uniform-completion`(2) for the completion of $X\times Y$ of (3).
:::

:::{prf:proposition} Complete and totally bounded spaces
:label: prop-uniform-completion-properties

Let $\iota\colon X\to\widehat{X}$ be a Hausdorff completion of a uniform space $X$.

1. The space $X$ is complete if and only if $\iota$ is surjective. It is a complete Hausdorff space if and only if
   $\iota$ is a uniform isomorphism.
1. The space $\widehat{X}$ is compact if and only if $X$ is totally bounded.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-complete-uniform-permanence`(3), $X$ is complete if and only if $\iota(X)$ is complete. A
complete subset of $\widehat{X}$ is closed, and $\iota(X)$ is dense, so if $\iota(X)$ is complete, then
$\iota(X)=\widehat{X}$. The converse is clear. If $X$ is a complete Hausdorff space, $\iota$ is a surjective uniform
embedding, so it is a uniform isomorphism ({prf:ref}`prop-uniform-embeddings`). The converse is clear.

(2) As $\iota$ is uniformly inducing, $X$ is totally bounded if and only if $\iota(X)$ is totally bounded
({prf:ref}`prop-totally-bounded-uniform`(3)). By {prf:ref}`cor-compact-closure-uniform` this holds if and
only if $\widehat{X}=\overline{\iota(X)}$ is compact.
:::

:::{prf:example} The real numbers
:label: ex-completion-rationals

On $\mathbb{Q}$ the sets $\{(x,y):|x-y|<\varepsilon\}$ with $\varepsilon\in\mathbb{Q}$ and $\varepsilon>0$ form a
fundamental system of entourages of a uniformity ({prf:ref}`ex-uniformities`(4) with $K=\mathbb{Q}$). It is the
uniformity induced by that of $\mathbb{R}$, because for every real number $\delta>0$ there is a rational number
$\varepsilon$ with $0<\varepsilon\le\delta$. As $\mathbb{R}$ is a complete Hausdorff space and $\mathbb{Q}$ is dense
in it, the inclusion $\mathbb{Q}\to\mathbb{R}$ is a completion. The field $\mathbb{R}$ can also be defined in this
way, starting from the completion of the additive group $\mathbb{Q}$.

So a construction of the real numbers by Cauchy sequences of rational numbers and the construction of
$\widehat{\mathbb{Q}}$ by Cauchy filters give uniform spaces between which there is exactly one uniform isomorphism
that is the identity on $\mathbb{Q}$ ({prf:ref}`thm-uniform-completion`(3)).
:::

% history

Cantor constructed the real numbers in 1872 from the sequences of rational numbers that satisfy
Cauchy's condition {cite:p}`Cantor1872`. Heine developed the construction along the lines of
Cantor's ideas {cite:p}`Heine1872`, and Méray found it independently (Historical Note to Chapter
II, p. 216 of {cite}`Bourbaki1989`). In 1914 Hausdorff applied it to metric spaces
{cite:p}`Hausdorff1914`, and the history of that completion is in [](#sec-metric-completion).

Weil announced in 1936 that every Hausdorff uniform space has a completion, which is unique up to
a uniform isomorphism ({cite}`Weil1936`; notes to Section 8.3 of {cite}`Engelking1989`). The proof
is in the memoir of 1937 {cite:p}`Weil1937`, with the theorem that uniformly continuous maps into
complete spaces extend from dense subspaces (notes to Section 8.3 of {cite}`Engelking1989`). For
Bourbaki, uniform spaces need not be Hausdorff spaces, and the Hausdorff completion is defined for
all of them. The points of Bourbaki's completion are the minimal Cauchy filters (Chapter II, §3,
no. 7 of {cite}`Bourbaki1989`), and the theorem is described as a transposition of Cantor's
construction without essential modifications (Historical Note to Chapter II, p. 217 of
{cite}`Bourbaki1989`). The proof given here takes all Cauchy filters, and then passes to the
associated Hausdorff space.

The text follows Bourbaki (Chapter II, §3 of {cite}`Bourbaki1989`), with Kelley (Chapter 6 of
{cite}`Kelley1975`) and Engelking (Section 8.3 of {cite}`Engelking1989`) for the extension of
maps. In these books the extension theorem is stated for inclusions of dense subspaces, and here
for uniformly inducing maps with a dense image. In {prf:ref}`ex-completion-rationals`, the
definition of the real numbers as a completion is Bourbaki's (Chapter IV, §1, no. 3, Definition 2
of {cite}`Bourbaki1989`).

% formalisation-note

Most of the statements are formalised in Mathlib, in the folder `Topology/UniformSpace`: in the files `Separation.lean` (by
Johannes Hölzl, Patrick Massot, and Yury Kudryashov), `UniformEmbedding.lean` (by Johannes Hölzl, Sébastien Gouëzel, and Patrick
Massot), `CompleteSeparated.lean` (by Sébastien Gouëzel), `Completion.lean` (by Patrick Massot and Johannes Hölzl),
`AbstractCompletion.lean`, and `CompareReals.lean` (by Patrick Massot).
