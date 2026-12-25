(sec-metric-completion)=
# Completions of metric spaces

Every pseudometric space $X$ has a completion, a complete metric space with an isometric map from $X$ that has a dense image ({prf:ref}`def-metric-completion`), and any two completions are isometric in a unique
way ({prf:ref}`thm-metric-completion`). This follows from the extension of uniformly continuous maps from a dense subset ({prf:ref}`thm-uniform-extension`), which also shows that Lipschitz maps and isometric maps extend
to the completions with the same constants ({prf:ref}`prop-completion-maps`). A completion is compact if and only if the space is totally bounded ({prf:ref}`prop-completion-properties`).

As before, spaces are pseudometric spaces where this is possible, but a completion is always a metric space, and so limits in it are unique. Completions of uniform spaces are treated in [](#sec-uniform-completion), and completions of topological groups are
treated on the page about them ({prf:ref}`def-cauchy-nets`).

:::{prf:theorem} Extension of uniformly continuous maps
:label: thm-uniform-extension

Let $X$ and $Z$ be pseudometric spaces, $\iota\colon X\to Z$ an isometric map with dense image, $Y$ a complete metric space, and $f\colon X\to Y$ a uniformly continuous map.

1. There is exactly one continuous map $g\colon Z\to Y$ with $g(\iota(x))=f(x)$ for all $x\in X$,
   and it is uniformly continuous.
1. If $(x_n)$ is a sequence in $X$ such that $(\iota(x_n))$ converges to $z\in Z$, then $(f(x_n))$
   converges to $g(z)$.

:::

:::{prf:proof}
*Uniqueness.* The metric space $Y$ is a Hausdorff space ({prf:ref}`thm-metric-perfectly-normal`), and two continuous maps to $Y$ that agree on the dense set $\iota(X)$ are equal ({prf:ref}`prop-coincidence-set`).

*Existence.* Let $z\in Z$. As $\iota(X)$ is dense, there is a sequence $(x_n)$ in $X$ with $\iota(x_n)\to z$ ({prf:ref}`prop-metric-convergence`). Then $(\iota(x_n))$ is a Cauchy sequence, so $(x_n)$ is one, because $\iota$ is
isometric, and $(f(x_n))$ is one, because $f$ is uniformly continuous ({prf:ref}`prop-cauchy-sequences`). As $Y$ is a complete metric space, $(f(x_n))$ converges to exactly one point. If $(x_n')$ is another sequence with
$\iota(x_n')\to z$, then the sequence $x_0,x_0',x_1,x_1',\dots$ has the same property, so its image under $f$ converges, and $(f(x_n))$ and $(f(x_n'))$ have the same limit. So we can define $g(z)$ as this limit, and (2) holds. For $x\in X$ the
constant sequence with the value $x$ shows that $g(\iota(x))=f(x)$.

Let $\varepsilon>0$, and let $\delta>0$ be such that $d(f(x),f(x'))<\varepsilon$ for all $x,x'\in X$ with $d(x,x')<\delta$. Let $z,z'\in Z$ with $d(z,z')<\delta$, and let $(x_n)$ and $(x_n')$ be sequences in $X$ with $\iota(x_n)\to z$ and
$\iota(x_n')\to z'$. Then $d(x_n,x_n')=d(\iota(x_n),\iota(x_n'))\to d(z,z')$ and $d(f(x_n),f(x_n'))\to d(g(z),g(z'))$ ({prf:ref}`prop-distance-function`). So $d(x_n,x_n')<\delta$ for all large $n$, and $d(g(z),g(z'))\le\varepsilon$. This proves
that $g$ is uniformly continuous.
:::

:::{prf:definition} Completion
:label: def-metric-completion

Let $X$ be a pseudometric space. A *completion* of $X$ is a complete metric space $\widehat{X}$ with an isometric map $\iota\colon X\to\widehat{X}$ whose image is dense in $\widehat{X}$.
:::

If $X$ is a metric space, $\iota$ is injective, and one often identifies $X$ with its image, a dense subspace of $\widehat{X}$.

:::{prf:proposition} Extension to the completion
:label: prop-completion-extension

Let $\iota\colon X\to\widehat{X}$ be a completion of a pseudometric space $X$, $Y$ a complete metric space, and $f\colon X\to Y$ a uniformly continuous map, and let $g\colon\widehat{X}\to Y$ be the continuous map with $g\circ\iota=f$. If $f$ is
$K$-Lipschitz, then $g$ is $K$-Lipschitz. If $f$ is isometric, then $g$ is isometric.
:::

:::{prf:proof}
Let $z,z'\in\widehat{X}$, and let $(x_n)$ and $(x_n')$ be sequences in $X$ with $\iota(x_n)\to z$ and $\iota(x_n')\to z'$ ({prf:ref}`prop-metric-convergence`). Then $d(x_n,x_n')=d(\iota(x_n),\iota(x_n'))\to d(z,z')$, and
$d(f(x_n),f(x_n'))\to d(g(z),g(z'))$ by {prf:ref}`thm-uniform-extension`(2) and {prf:ref}`prop-distance-function`. If $d(f(x_n),f(x_n'))\le K\,d(x_n,x_n')$ for all $n$, then $d(g(z),g(z'))\le K\,d(z,z')$, and in the same way equalities
are preserved.
:::

:::{prf:theorem} Existence and uniqueness of the completion
:label: thm-metric-completion

Every pseudometric space $X$ has a completion. If $\iota\colon X\to\widehat{X}$ and $\kappa\colon X\to\widetilde{X}$ are completions of $X$, there is exactly one continuous map $\varphi\colon\widehat{X}\to\widetilde{X}$ with
$\varphi\circ\iota=\kappa$, and $\varphi$ is an isometry.
:::

:::{prf:proof}
*Existence.* If $X$ is empty, the empty space is a completion. Let $X$ be nonempty, and let $\ell^\infty(X)$ be the metric space of bounded functions $u\colon X\to\mathbb{R}$ with the metric $\sup_{x\in X}|u(x)-v(x)|$. This space is
complete: if $(u_n)$ is a Cauchy sequence in it, then $(u_n(x))$ is a Cauchy sequence in $\mathbb{R}$ for every $x\in X$ and has a limit $u(x)$, and if $d(u_m,u_n)\le\varepsilon$ for all $m,n\ge N$, then $|u(x)-u_n(x)|\le\varepsilon$ for all
$x\in X$ and $n\ge N$; so $u$ is bounded and $u_n\to u$. By {prf:ref}`thm-kuratowski-embedding` there is an isometric map $\Phi\colon X\to\ell^\infty(X)$. The closure of $\Phi(X)$ is a complete metric space
({prf:ref}`prop-complete-subspaces`), and $\Phi(X)$ is dense in it. So it is a completion of $X$.

*Uniqueness.* By {prf:ref}`thm-uniform-extension` there is exactly one continuous map $\varphi\colon\widehat{X}\to\widetilde{X}$ with $\varphi\circ\iota=\kappa$, and it is isometric
({prf:ref}`prop-completion-extension`). In the same way there is an isometric map
$\psi\colon\widetilde{X}\to\widehat{X}$ with $\psi\circ\kappa=\iota$. Then $\psi\circ\varphi\circ\iota=\iota$ and $\varphi\circ\psi\circ\kappa=\kappa$, and the uniqueness in {prf:ref}`thm-uniform-extension` gives
$\psi\circ\varphi=\mathrm{id}$ and $\varphi\circ\psi=\mathrm{id}$. So $\varphi$ is bijective.
:::

:::{prf:proposition} Completion of maps
:label: prop-completion-maps

Let $\iota_X\colon X\to\widehat{X}$, $\iota_Y\colon Y\to\widehat{Y}$, and $\iota_Z\colon Z\to\widehat{Z}$ be completions of pseudometric spaces, and let $f\colon X\to Y$ and $g\colon Y\to Z$ be uniformly continuous maps.

1. There is exactly one continuous map $\widehat{f}\colon\widehat{X}\to\widehat{Y}$ with
   $\widehat{f}\circ\iota_X=\iota_Y\circ f$, and it is uniformly continuous.
1. We have $\widehat{g\circ f}=\widehat{g}\circ\widehat{f}$ and
   $\widehat{\mathrm{id}_X}=\mathrm{id}_{\widehat{X}}$.
1. If $f$ is $K$-Lipschitz, then $\widehat{f}$ is $K$-Lipschitz. If $f$ is isometric, then
   $\widehat{f}$ is isometric. If $f$ is an isometry, then $\widehat{f}$ is an isometry.

:::

:::{prf:proof}
(1) The map $\iota_Y\circ f\colon X\to\widehat{Y}$ is uniformly continuous, and we can apply {prf:ref}`thm-uniform-extension`. (2) In both cases the two maps are continuous and have the same compositions with $\iota_X$, so they are equal by the uniqueness
in (1). (3) If $f$ is $K$-Lipschitz or isometric, so is $\iota_Y\circ f$, and we can apply {prf:ref}`prop-completion-extension`. If $f$ is an isometry and $h$ is its inverse, then $\widehat{f}\circ\widehat{h}$ and $\widehat{h}\circ\widehat{f}$ are
identity maps by (2), so $\widehat{f}$ is bijective.
:::

:::{prf:proposition} The map to the completion
:label: prop-completion-map

Let $\iota\colon X\to\widehat{X}$ be a completion of a pseudometric space $X$.

1. The map $\iota$ is inducing. If $X$ is a metric space, it is an embedding, and if $X$ is a complete metric space, it is an isometry.
1. If $X$ is separable, then $\widehat{X}$ is separable.
1. Let $\pi\colon X\to X_0$ be the separation quotient, with the metric $d_0(\pi(x),\pi(y))=d(x,y)$. There is exactly one map $\iota_0\colon X_0\to\widehat{X}$ with $\iota_0\circ\pi=\iota$, and it is a completion of $X_0$.

:::

:::{prf:proof}
(1) The first two claims are {prf:ref}`prop-isometric-maps`. If $X$ is a complete metric space, then $\iota(X)$ is a complete subset of the metric space $\widehat{X}$, so it is closed ({prf:ref}`prop-complete-subspaces`). As it is dense, it is
equal to $\widehat{X}$.

(2) If $D\subseteq X$ is a countable dense set, then $\iota(D)$ is dense in $\iota(X)$, because $\iota$ is continuous, and so it is dense in $\widehat{X}$.

(3) If $\pi(x)=\pi(y)$, then $d(\iota(x),\iota(y))=d(x,y)=0$, and $\iota(x)=\iota(y)$. So $\iota_0$ exists, and it is unique, because $\pi$ is surjective. It is isometric for the metric of {prf:ref}`prop-metric-identification`, and its image is
$\iota(X)$.
:::

:::{prf:proposition} Properties of the completion
:label: prop-completion-properties

Let $\iota\colon X\to\widehat{X}$ be a completion of a pseudometric space $X$.

1. If $Z$ is a complete metric space and $A\subseteq Z$, the closure $\overline{A}$ with the
   inclusion $A\to\overline{A}$ is a completion of $A$.
1. The space $\widehat{X}$ is separable if and only if $X$ is separable.
1. The space $\widehat{X}$ is compact if and only if $X$ is totally bounded.
1. We have $\operatorname{diam}(\widehat{X})=\operatorname{diam}(X)$. If $X$ is connected, then
   $\widehat{X}$ is connected.

:::

:::{prf:proof}
(1) The set $\overline{A}$ is complete by {prf:ref}`prop-complete-subspaces`, and $A$ is dense in it.

(2) One direction is {prf:ref}`prop-completion-map`. If $\widehat{X}$ is separable, then its subspace $\iota(X)$ is separable ({prf:ref}`thm-separable-metric-spaces`). Choose a countable set $D\subseteq X$ such that $\iota(D)$ is dense in $\iota(X)$; as
$\iota$ is isometric, $D$ is dense in $X$.

(3) If $\widehat{X}$ is compact, it is totally bounded, and so are its subset $\iota(X)$ ({prf:ref}`prop-totally-bounded-sets`) and $X$, because $\iota$ is isometric. If $X$ is totally bounded, so are $\iota(X)$ and its closure
$\widehat{X}$ ({prf:ref}`prop-totally-bounded-sets`). As $\widehat{X}$ is complete, it is compact ({prf:ref}`thm-compact-metric-spaces`).

(4) We have $\operatorname{diam}(X)=\operatorname{diam}(\iota(X))=\operatorname{diam}(\overline{\iota(X)})$ ({prf:ref}`prop-isometric-maps` and {prf:ref}`prop-bounded-sets`). The second claim is {prf:ref}`prop-connected-closure`.
:::

:::{prf:example}
:label: ex-metric-completions

1. The set $\mathbb{Q}$ is dense in the complete metric space $\mathbb{R}$. So $\mathbb{R}$ is a
   completion of $\mathbb{Q}$ with the metric $|x-y|$. For the same reason $[0,1]$ is a completion
   of $(0,1)$.
1. The spaces $(0,1)$ and $\mathbb{R}$ are homeomorphic, but their completions $[0,1]$ and
   $\mathbb{R}$ are not. So the topology of the completion depends on the metric.
1. If $X$ is the set $\{\frac1n:n\ge1\}$ with the metric $|x-y|$, then $X\cup\{0\}$ is a
   completion of $X$. With the discrete metric the same set is complete.

:::

:::{prf:proof}
(1) and (3) follow from {prf:ref}`prop-completion-properties`(1), because $\mathbb{R}$ is complete. In (2) the space $[0,1]$ is compact and $\mathbb{R}$ is not ({prf:ref}`thm-heine-borel`).
:::

% history

Cantor and Méray constructed the real numbers from sequences of rational numbers that satisfy
the condition of Cauchy. In 1914 Hausdorff applied their method to an arbitrary metric space,
and so obtained a complete metric space that contains it as a dense subset (Chapter VIII, §6,
pp. 315–316 of {cite}`Hausdorff1914`). That this space is unique was noted in Hausdorff's book
of 1927 ({cite}`Hausdorff1927`; notes to Section 4.3 of {cite}`Engelking1989`). Weil announced
the corresponding theorem for uniform spaces in 1936 (p. 1004 of {cite}`Weil1936`; notes to
Section 8.3 of {cite}`Engelking1989`).

The proof of {prf:ref}`thm-metric-completion` does not use classes of Cauchy sequences. It takes
the closure of the space in a space of bounded functions, by the embedding of
{prf:ref}`thm-kuratowski-embedding`, which goes back to a paper of Kuratowski of 1935
{cite:p}`Kuratowski1935`.

The statements follow Engelking, who proves them for metric spaces and for the inclusions of
dense subsets (Section 4.3 of {cite}`Engelking1989`): the extension of uniformly continuous maps
is Theorem 4.3.17 there, the extension of isometries Corollary 4.3.18, the existence and
uniqueness of the completion Theorem 4.3.19, and the compactness of the completion of a totally
bounded space Corollary 4.3.30. The completion of a pseudometric space, in which points at
distance zero are identified, is arranged as in Mathlib.

% formalisation-note

Most of the statements are formalised in Mathlib, which constructs the completion of a uniform space. The construction is in the file `Topology/UniformSpace/Completion.lean`, by Patrick Massot and Johannes Hölzl, the extension of
uniformly continuous maps is in the file `UniformEmbedding.lean` of the same folder, by Johannes Hölzl, Sébastien Gouëzel, and Patrick Massot, and the metric of the completion is in the file
`Topology/MetricSpace/Completion.lean`, by Sébastien Gouëzel.
