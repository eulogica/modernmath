(sec-bounded-continuous-maps)=
# Bounded continuous maps and maps vanishing at infinity

The bounded continuous maps from a topological space to a metric space form a metric space, in which the distance of two
maps is the supremum of the distances of their values ({prf:ref}`def-bounded-continuous-maps`). Convergence for this
distance is uniform convergence, and the space is complete if the target is complete
({prf:ref}`prop-bounded-continuous-maps`). The bounded continuous maps into a Banach space form a Banach space
({prf:ref}`prop-bounded-continuous-normed`), and a series of maps converges in it if the series of the norms
converges ({prf:ref}`thm-normal-convergence`). The second part of the page is about the continuous maps that vanish at
infinity ({prf:ref}`def-vanishing-at-infinity`). They form a closed subspace, in which the maps with compact support
are dense ({prf:ref}`prop-vanishing-at-infinity`), and they are the continuous maps on the one-point
compactification with the value $0$ at the point at infinity ({prf:ref}`prop-vanishing-one-point`).

Throughout, $\mathbb{F}$ is one of the fields $\mathbb{R}$ and $\mathbb{C}$, and a normed space is a normed space over
$\mathbb{F}$. For a topological space $X$ and a uniform space $Y$, the set $C(X,Y)$ of the continuous maps $X\to Y$ is
written $C_u(X,Y)$ with the uniformity of uniform convergence and $C_c(X,Y)$ with the uniformity of compact convergence,
whose topology is the compact-open topology. Topological spaces need not be Hausdorff spaces.

:::{prf:definition} Space of bounded continuous maps
:label: def-bounded-continuous-maps

Let $X$ be a topological space and $Y$ a pseudometric space. The set of the bounded continuous maps $X\to Y$ is denoted by
$C_b(X,Y)$. For $f,g\in C_b(X,Y)$ let
$$
d_\infty(f,g)=\sup_{x\in X}d(f(x),g(x)),
$$
where the supremum is $0$ if $X$ is empty. For a point $x_0\in X$ we have
$d(f(x),g(x))\le d(f(x),f(x_0))+d(f(x_0),g(x_0))+d(g(x_0),g(x))$, so the supremum is finite. It follows that $d_\infty$ is a
pseudometric on $C_b(X,Y)$, and a metric if $Y$ is a metric space. The set $C_b(X,Y)$ always carries this pseudometric.
:::

:::{prf:proposition} Uniform distance
:label: prop-bounded-continuous-maps

Let $X$ be a topological space and $Y$ a pseudometric space.

1. For $f,g\in C_b(X,Y)$ and $r\ge0$ we have $d_\infty(f,g)\le r$ if and only if $d(f(x),g(x))\le r$ for all $x\in X$. The
   uniformity of $d_\infty$ is induced by the uniformity of $C_u(X,Y)$. In particular, a family in $C_b(X,Y)$ tends to
   $f\in C_b(X,Y)$ along a filter if and only if it converges uniformly to $f$.
1. The set $C_b(X,Y)$ is open and closed in $C_u(X,Y)$. If $Y$ is complete, $C_b(X,Y)$ is complete.
1. For every $x\in X$ the map $C_b(X,Y)\to Y$, $f\mapsto f(x)$, is $1$-Lipschitz, and the evaluation map
   $C_b(X,Y)\times X\to Y$, $(f,x)\mapsto f(x)$, is continuous. The topology of $C_b(X,Y)$ is finer than the topology induced
   by the compact-open topology.
1. If $X$ is a compact space, then $C_b(X,Y)=C(X,Y)$, and the topology of $d_\infty$ is the compact-open topology. If in
   addition $X$ is not empty, then for all $f,g\in C(X,Y)$ there is a point $x\in X$ with $d_\infty(f,g)=d(f(x),g(x))$.

:::

:::{prf:proof}
(1) The first claim is clear. By {prf:ref}`prop-uniform-metric`(1) the uniformity of $C_u(X,Y)$ is the uniformity of
the pseudometric $d'(f,g)=\sup_{x\in X}\min(1,d(f(x),g(x)))$. On $C_b(X,Y)$ we have $d'=\min(1,d_\infty)$, so the relations
$d'(f,g)<\varepsilon$ and $d_\infty(f,g)<\varepsilon$ are equivalent for $0<\varepsilon\le1$. So the uniformities agree. The last
claim follows from {prf:ref}`prop-s-convergence`.

(2) Let $f,g\in C(X,Y)$ with $d'(f,g)<1$. Then $d(f(x),g(x))<1$ for all $x\in X$, so $f$ is bounded if and only if $g$ is
bounded. So for every $f\in C(X,Y)$ the set of the $g$ with $d'(f,g)<1$, which is a neighbourhood of $f$, is contained in
$C_b(X,Y)$ or in its complement. This shows the first claim. If $Y$ is complete, $C_u(X,Y)$ is complete
({prf:ref}`thm-function-space-complete`), and so is its closed subset $C_b(X,Y)$
({prf:ref}`prop-complete-uniform-permanence`).

(3) The first claim is clear. For $f,g\in C_b(X,Y)$ and $x,y\in X$ we have
$d(g(y),f(x))\le d_\infty(g,f)+d(f(y),f(x))$. So the evaluation map is continuous at $(f,x)$. For a compact set
$K\subseteq X$ and an entourage $V$ of $Y$ we have $W(X,V)\subseteq W(K,V)$ in the notation of
{prf:ref}`def-s-convergence`. So the uniformity of uniform convergence is finer than the uniformity of compact
convergence ({prf:ref}`prop-s-convergence`), whose topology is the compact-open topology
({prf:ref}`thm-compact-open-compact-convergence`).

(4) If $f\colon X\to Y$ is continuous, $f(X)$ is compact ({prf:ref}`prop-compact-sets`), so it is bounded
({prf:ref}`prop-bounded-sets`). The second claim is {prf:ref}`thm-compact-open-compact-convergence`(3). The
function $x\mapsto d(f(x),g(x))$ is continuous ({prf:ref}`prop-distance-function`), so it has a greatest value if $X$
is compact and not empty ({prf:ref}`thm-extreme-values`).
:::

:::{prf:proposition} Composition with a fixed map
:label: prop-bounded-continuous-composition

Let $X$ and $X'$ be topological spaces, and let $Y$ and $Y'$ be pseudometric spaces.

1. If $\varphi\colon X'\to X$ is continuous, the map $C_b(X,Y)\to C_b(X',Y)$, $f\mapsto f\circ\varphi$, is
   $1$-Lipschitz. It is isometric if $\varphi(X')$ is dense in $X$.
1. If $h\colon Y\to Y'$ is $K$-Lipschitz, then $f\mapsto h\circ f$ is a $K$-Lipschitz map
   $C_b(X,Y)\to C_b(X,Y')$. It is isometric if $h$ is isometric.

:::

:::{prf:proof}
(1) Let $f,g\in C_b(X,Y)$. The map $f\circ\varphi$ is continuous and bounded, and $d_\infty(f\circ\varphi,g\circ\varphi)$ is the
supremum of $d(f(x),g(x))$ over $x\in\varphi(X')$. So it is at most $d_\infty(f,g)$. Let $\varphi(X')$ be dense, and let $r$
be this supremum. The function $x\mapsto d(f(x),g(x))$ is continuous ({prf:ref}`prop-distance-function`) and at most
$r$ on a dense set, so it is at most $r$ on $X$ ({prf:ref}`prop-closed-conditions-dense`). So $d_\infty(f,g)\le r$.

(2) For $f\in C_b(X,Y)$ and $x,x'\in X$ we have $d(h(f(x)),h(f(x')))\le K\,d(f(x),f(x'))$, so $h\circ f$ is bounded, and it is
continuous. For $f,g\in C_b(X,Y)$ and $x\in X$ we have $d(h(f(x)),h(g(x)))\le K\,d(f(x),g(x))$, with equality for $K=1$ if
$h$ is isometric.
:::

:::{prf:proposition} Bounded maps into normed spaces
:label: prop-bounded-continuous-normed

Let $X$ be a topological space and $E$ a normed space.

1. With the pointwise operations $C_b(X,E)$ is a vector space, and $\|f\|_\infty=\sup_{x\in X}\|f(x)\|$ is a norm on it
   with the metric $d_\infty$. If $E$ is a Banach space, so is $C_b(X,E)$. If $X$ is not empty, the map $E\to C_b(X,E)$ that
   sends a vector $e$ to the constant map with value $e$ is linear and isometric.
1. Let $T\colon E\to F$ be a bounded linear operator into a normed space $F$. The map $C_b(X,E)\to C_b(X,F)$,
   $f\mapsto T\circ f$, is a bounded linear operator. Its norm is at most $\|T\|$, and equal to $\|T\|$ if $X$ is not empty.
1. Let $A$ be an associative algebra over $\mathbb{F}$ with a norm such that $\|ab\|\le\|a\|\,\|b\|$ for all $a,b\in A$.
   With the pointwise product $C_b(X,A)$ is an algebra with the same property. In particular $C_b(X,\mathbb{C})$ is a
   commutative C*-algebra for the involution $f\mapsto\overline{f}$, and the constant function $1$ is its unit.

:::

:::{prf:proof}
(1) For $f,g\in C_b(X,E)$ and $\lambda\in\mathbb{F}$ the maps $f+g$ and $\lambda f$ are continuous, and
$\|f(x)+g(x)\|\le\|f\|_\infty+\|g\|_\infty$ and $\|\lambda f(x)\|=|\lambda|\,\|f(x)\|$ for all $x\in X$. So they are bounded, and
$\|\cdot\|_\infty$ is a norm. The distance of $f$ and $g$ for it is $d_\infty(f,g)$. If $E$ is complete, so is $C_b(X,E)$
({prf:ref}`prop-bounded-continuous-maps`(2)). The claim on constant maps is clear.

(2) The operator $T$ is $\|T\|$-Lipschitz ({prf:ref}`prop-bounded-operators`), so
{prf:ref}`prop-bounded-continuous-composition`(2) gives the first two claims. If $X$ is not empty, the constant map with
value $e$ is sent to the constant map with value $Te$, and their norms are $\|e\|$ and $\|Te\|$.

(3) For $f,g\in C_b(X,A)$ the map $fg$ is continuous, and $\|f(x)g(x)\|\le\|f\|_\infty\|g\|_\infty$ for all $x\in X$. For
$A=\mathbb{C}$ we have $\|\overline{f}f\|_\infty=\sup_{x\in X}|f(x)|^2=\|f\|_\infty^2$.
:::

For a compact space $X$ the space $C(X,E)=C_b(X,E)$ always carries the norm $\|\cdot\|_\infty$, and its topology is the
compact-open topology ({prf:ref}`prop-bounded-continuous-maps`(4)).

:::{prf:theorem} Normally convergent series
:label: thm-normal-convergence

Let $X$ be a topological space, $E$ a Banach space, and $(f_i)_{i\in I}$ a family in $C(X,E)$. For a finite set $J\subseteq I$
let $s_J=\sum_{i\in J}f_i$.

1. If all $f_i$ are bounded and $\sum_{i\in I}\|f_i\|_\infty<\infty$, there is exactly one map $f\in C_b(X,E)$ with the
   following property: for every $\varepsilon>0$ there is a finite set $J_0\subseteq I$ with $\|f-s_J\|_\infty\le\varepsilon$ for
   all finite sets $J$ with $J_0\subseteq J\subseteq I$. Moreover $\|f\|_\infty\le\sum_{i\in I}\|f_i\|_\infty$.
1. Let $X$ be compactly coherent, for example locally compact or first countable, and let
   $\sum_{i\in I}\sup_{x\in K}\|f_i(x)\|<\infty$ for every compact set $K\subseteq X$. Then there is exactly one map
   $f\in C(X,E)$ such that for every compact set $K\subseteq X$ and every $\varepsilon>0$ there is a finite set $J_0\subseteq I$
   with $\sup_{x\in K}\|f(x)-s_J(x)\|\le\varepsilon$ for all finite sets $J$ with $J_0\subseteq J\subseteq I$. In other words, the
   maps $s_J$ converge to $f$ in $C_c(X,E)$.

:::

:::{prf:proof}
(1) For $n\ge1$ choose a finite set $J_n\subseteq I$ with $\sum_{i\in I\setminus J_n}\|f_i\|_\infty\le1/n$ and
$J_n\subseteq J_{n+1}$. If $J$ is a finite set with $J_n\subseteq J\subseteq I$, then $\|s_J-s_{J_n}\|_\infty\le1/n$. So
$(s_{J_n})_n$ is a Cauchy sequence in the Banach space $C_b(X,E)$ ({prf:ref}`prop-bounded-continuous-normed`). Let $f$
be its limit. Then $\|f-s_{J_n}\|_\infty\le1/n$, and $\|f-s_J\|_\infty\le2/n$ for all finite $J\supseteq J_n$. The estimate for
$\|f\|_\infty$ follows from the estimate for the norms of the $s_J$. If $f$ and $f'$ have the property, then
$\|f-f'\|_\infty\le2\varepsilon$ for every $\varepsilon>0$.

(2) For a compact set $K\subseteq X$ let $f_K\in C(K,E)$ be the map that (1) gives for the restrictions $f_i|_K$. For compact
sets $K\subseteq L$ the restriction of $f_L$ to $K$ has the property that characterises $f_K$, so $f_L|_K=f_K$. So there is a
map $f\colon X\to E$ with $f|_K=f_K$ for every compact set $K$, because every set with one point is compact and the
union of two compact sets is compact ({prf:ref}`prop-compact-sets`). The restrictions of $f$ to the compact sets are continuous, so $f$ is continuous
({prf:ref}`prop-compactly-coherent-criteria`). By construction $f$ has the property in the claim, and it is unique by
the uniqueness in (1). The last sentence is {prf:ref}`thm-compact-open-compact-convergence`(2). For the examples see
{prf:ref}`thm-compactly-coherent-examples`.
:::

:::{prf:definition} Maps vanishing at infinity
:label: def-vanishing-at-infinity

Let $X$ be a topological space and $E$ a normed space.

1. A continuous map $f\colon X\to E$ *vanishes at infinity* if for every $\varepsilon>0$ there is a compact set
   $K\subseteq X$ with $\|f(x)\|<\varepsilon$ for all $x\in X\setminus K$. The set of these maps is denoted by $C_0(X,E)$.
1. A continuous map $f\colon X\to E$ has *compact support* if the closure of $\{x\in X:f(x)\neq0\}$ is compact. The
   set of these maps is denoted by $\mathcal{K}(X,E)$.

:::

The set $\{x\in X:\|f(x)\|\ge\varepsilon\}$ is closed. So a continuous map $f$ vanishes at infinity if and only if these sets
are compact for all $\varepsilon>0$. For a compact Hausdorff space, or a locally compact Hausdorff space, and $E=\mathbb{F}$
the Banach spaces $C(X,\mathbb{F})$ and $C_0(X,\mathbb{F})$ are the ones of {prf:ref}`ex-continuous-function-spaces`.

:::{prf:proposition} Space of maps vanishing at infinity
:label: prop-vanishing-at-infinity

Let $X$ be a topological space and $E$ a normed space.

1. The set $C_0(X,E)$ is a closed linear subspace of $C_b(X,E)$. If $E$ is a Banach space, so is $C_0(X,E)$ for the norm
   $\|\cdot\|_\infty$. For an algebra $A$ as in {prf:ref}`prop-bounded-continuous-normed`(3), the products $fg$ and $gf$
   of maps $f\in C_0(X,A)$ and $g\in C_b(X,A)$ belong to $C_0(X,A)$.
1. The set $\mathcal{K}(X,E)$ is a dense linear subspace of $C_0(X,E)$.
1. If $X$ is a compact space, then $\mathcal{K}(X,E)=C_0(X,E)=C(X,E)$. If a constant map $X\to E$ with value $e\ne0$ vanishes
   at infinity, $X$ is a compact space.
1. Let $\varphi\colon X'\to X$ be a continuous map such that $\varphi^{-1}(K)$ is compact for every closed compact set
   $K\subseteq X$, for example a proper map. If $f\in C_0(X,E)$, then $f\circ\varphi\in C_0(X',E)$.
1. If $X$ is a uniform space, every map in $C_0(X,E)$ is uniformly continuous.

:::

:::{prf:proof}
For $f\in C(X,E)$ and $\varepsilon>0$ let $K_\varepsilon(f)=\{x\in X:\|f(x)\|\ge\varepsilon\}$. This is a closed set, and
$f\in C_0(X,E)$ if and only if $K_\varepsilon(f)$ is compact for every $\varepsilon>0$. Closed subsets of compact sets are
compact ({prf:ref}`prop-compact-sets`).

(1) Let $f,g\in C_0(X,E)$. The map $f$ is bounded on the compact set $K_1(f)$ by {prf:ref}`prop-compact-sets`
and {prf:ref}`prop-bounded-sets`, and $\|f(x)\|<1$ for the other points $x$. So $f\in C_b(X,E)$. Since
$K_\varepsilon(f+g)\subseteq K_{\varepsilon/2}(f)\cup K_{\varepsilon/2}(g)$ and $K_\varepsilon(\lambda f)=K_{\varepsilon/|\lambda|}(f)$
for $\lambda\ne0$, the set $C_0(X,E)$ is a linear subspace. Let $f\in C_b(X,E)$ belong to its closure, and let $\varepsilon>0$.
There is $g\in C_0(X,E)$ with $\|f-g\|_\infty\le\varepsilon/2$. Then $K_\varepsilon(f)\subseteq K_{\varepsilon/2}(g)$, so
$K_\varepsilon(f)$ is compact. So $C_0(X,E)$ is closed. If $E$ is a Banach space, so is
$C_b(X,E)$ ({prf:ref}`prop-bounded-continuous-normed`(1)), and then its closed subspace $C_0(X,E)$ is a Banach space. If
$f\in C_0(X,A)$ and $g\in C_b(X,A)$, then $\|f(x)g(x)\|\le\|g\|_\infty\|f(x)\|$ for all $x$, so
$K_\varepsilon(fg)\subseteq K_\delta(f)$ for $\delta=\varepsilon/(1+\|g\|_\infty)$. The same holds for $gf$.

(2) The support of $f+g$ is contained in the union of the supports of $f$ and $g$, so $\mathcal{K}(X,E)$ is a linear subspace.
A map $f\in\mathcal{K}(X,E)$ is $0$ outside its support, so it vanishes at infinity. Let $f\in C_0(X,E)$ and
$\varepsilon>0$. Let $g(x)=(1-\varepsilon/\|f(x)\|)f(x)$ if $\|f(x)\|>\varepsilon$ and $g(x)=0$ otherwise. Then
$\|f(x)-g(x)\|\le\varepsilon$ for all $x\in X$. On the open set $\{x:f(x)\neq0\}$ we have
$g(x)=\max(0,1-\varepsilon/\|f(x)\|)f(x)$, and on the open set $\{x:\|f(x)\|<\varepsilon\}$ we have $g(x)=0$. These two sets cover
$X$, so $g$ is continuous. The set $\{x:g(x)\ne0\}$ is contained in the closed compact set $K_\varepsilon(f)$, so
$g\in\mathcal{K}(X,E)$.

(3) If $X$ is a compact space, all closed subsets are compact, so all continuous maps have compact support. If the constant
map $f$ with value $e\neq0$ vanishes at infinity, then $X=K_{\|e\|}(f)$ is compact.

(4) We have $K_\varepsilon(f\circ\varphi)=\varphi^{-1}(K_\varepsilon(f))$. Inverse images of compact sets under proper maps are
compact ({prf:ref}`prop-proper-map-compact`).

(5) This is {prf:ref}`prop-uniform-continuity-compact`(1) for the point $0$ of $E$.
:::

:::{prf:proposition} Maps on the one-point compactification
:label: prop-vanishing-one-point

Let $X$ be a topological space, $X^{+}$ its one-point compactification, and $E$ a normed space. For $f\in C(X,E)$ let
$\tilde{f}\colon X^{+}\to E$ be the map with $\tilde{f}|_X=f$ and $\tilde{f}(\infty)=0$.

1. The map $\tilde{f}$ is continuous if and only if $f$ vanishes at infinity. The map $f\mapsto\tilde{f}$ is a linear
   isometric map of $C_0(X,E)$ onto the subspace $\{g\in C(X^{+},E):g(\infty)=0\}$ of $C(X^{+},E)$.
1. The map $(f,e)\mapsto\tilde{f}+e$, where $e$ stands for the constant map with value $e$, is a linear bijection of
   $C_0(X,E)\oplus E$ onto $C(X^{+},E)$. The inverse map sends $g$ to $\bigl((g-g(\infty))|_X,g(\infty)\bigr)$.
1. For $E=\mathbb{F}$ the bijection of (2) is an isomorphism of algebras, if $C_0(X,\mathbb{F})\oplus\mathbb{F}$ has the
   product $(f,\lambda)(g,\mu)=(fg+\lambda g+\mu f,\lambda\mu)$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-one-point-maps`(1) the map $\tilde{f}$ is continuous if and only if for every $\varepsilon>0$
there is a closed compact set $K\subseteq X$ with $\|f(x)\|<\varepsilon$ for all $x\in X\setminus K$. If $f$ vanishes at
infinity, the set $\{x\in X:\|f(x)\|\ge\varepsilon\}$ is such a set $K$. The converse is clear. The restriction to $X$ of a
continuous map on $X^{+}$ is continuous ({prf:ref}`thm-one-point-compactification`). So the map $f\mapsto\tilde{f}$ is onto
the given subspace. It is linear, and $\|\tilde{f}\|_\infty=\|f\|_\infty$.

(2) Let $g\in C(X^{+},E)$ and $e=g(\infty)$. The map $g-e$ is continuous and has the value $0$ at $\infty$, so by (1) it is equal to
$\tilde{f}$ for $f=(g-e)|_X\in C_0(X,E)$. If $\tilde{f}+e=g$, then $e=g(\infty)$ and $f=(g-e)|_X$.

(3) We have $(\tilde{f}+\lambda)(\tilde{g}+\mu)=\widetilde{fg}+\lambda\tilde{g}+\mu\tilde{f}+\lambda\mu$.
:::

If $X$ is a locally compact Hausdorff space that is not compact, {prf:ref}`prop-vanishing-one-point`(3) describes the
unitisation of the C*-algebra $C_0(X,\mathbb{C})$ ({prf:ref}`prop-unitisation`).

:::{prf:example}
:label: ex-bounded-continuous-maps

1. Let $\Gamma$ be a set with the discrete topology. Then $C_b(\Gamma,\mathbb{F})=\ell^\infty(\Gamma)$ and
   $C_0(\Gamma,\mathbb{F})=c_0(\Gamma)$, because the compact subsets of $\Gamma$ are the finite ones, and
   $\mathcal{K}(\Gamma,\mathbb{F})$ is the space of the functions that are $0$ outside a finite set. For the discrete space
   $\mathbb{N}$, the map $g\mapsto g|_{\mathbb{N}}$ is a linear isometric map of $C(\mathbb{N}^{+},\mathbb{F})$ onto the space
   $c$ of the convergent sequences ({prf:ref}`prop-one-point-maps`(3)).
1. For $n\ge1$ let $f_n\in C_b(\mathbb{R},\mathbb{R})$ be the function $f_n(x)=\min(1,|x|/n)$. If $|x|\le r$, then
   $|f_n(x)|\le r/n$. So the sequence $(f_n)$ converges to $0$ in the compact-open topology, and it does not converge to $0$ in
   $C_b(\mathbb{R},\mathbb{R})$, because $\|f_n\|_\infty=1$. So the topology of $C_b(\mathbb{R},\mathbb{R})$ is strictly finer
   than the topology induced by $C_c(\mathbb{R},\mathbb{R})$.
1. We have $C_0(\mathbb{Q},\mathbb{F})=\{0\}$. Let $f\in C_0(\mathbb{Q},\mathbb{F})$ and $\varepsilon>0$. The set
   $K=\{x\in\mathbb{Q}:|f(x)|\ge\varepsilon\}$ is compact, so it is closed in $\mathbb{R}$. A closed subset of $\mathbb{R}$ that
   contains $(a,b)\cap\mathbb{Q}$ with $a<b$ contains the interval $[a,b]$, in which there are irrational numbers. So $K$ does not
   contain a nonempty open subset of $\mathbb{Q}$, and the open set $\{x\in\mathbb{Q}:|f(x)|>\varepsilon\}$ is empty. This holds for all $\varepsilon>0$, so $f=0$.

:::

% history

The maximum of $|f-g|$ as the distance of two continuous functions $f$ and $g$ on an interval
occurs in Fréchet's thesis of 1906, as an example of his general notion of a distance. Fréchet
notes that Cauchy's criterion holds for it, and that there is a sequence of functions such that
every continuous function is the limit of a subsequence. He writes that Weierstrass seems to have
been the first to use this distance systematically (no. 56, p. 36 of {cite}`Frechet1906`). In 1937
Stone stated that the bounded continuous real-valued functions on a $T_0$ space form a complete
metric space and a Banach space, and that addition and multiplication are continuous. He left the
proofs to the reader, as familiar from elementary analysis (Theorem 75 of {cite}`Stone1937`). For
maps into a complete metric space, Engelking credits the completeness of $C_b(X,Y)$ to
Kuratowski's book of 1933 (§29, V, p. 199 of {cite}`Kuratowski1933`; notes to Section 4.3 of
{cite}`Engelking1989`).

The page follows Bourbaki (Chapter X, §3, nos. 1 and 2 of {cite}`Bourbaki1989b`), where a
series that satisfies the condition of {prf:ref}`thm-normal-convergence`(1) is called *normally
convergent*, Engelking (Sections 4.2 and 4.3 of {cite}`Engelking1989`), and Conway (Section III.1
of {cite}`Conway1985`). In Rudin's book the case of a sequence of functions is a criterion for
uniform convergence (Theorem 7.10 of {cite}`Rudin1976`). Conway defines maps vanishing at infinity
on locally compact Hausdorff spaces, and shows that they form a closed subspace (Proposition
III.1.7 of {cite}`Conway1985`).

% formalisation-note

The statements are formalised in Mathlib, in files of the folder `Topology/ContinuousMap`: `Bounded/Basic.lean`
and `Bounded/Normed.lean` (by Sébastien Gouëzel, Mario Carneiro, Yury Kudryashov, and Heather Macbeth),
`Compact.lean` (by Kim Morrison), `ZeroAtInfty.lean` and `ZeroAtInftyUnitization.lean` (by Jireh
Loreaux), and `CompactlySupported.lean` (by Yoh Tanimoto). In Mathlib a map vanishes at infinity if it tends to $0$
along the filter that is generated by the complements of the compact sets. This is the condition of
{prf:ref}`def-vanishing-at-infinity`(1).
