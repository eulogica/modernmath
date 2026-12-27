(sec-arzela-ascoli)=
# The Arzelà–Ascoli theorem

The Arzelà–Ascoli theorem describes the compact sets of continuous maps by two conditions: equicontinuity, and
compactness of the sets of values at each point ({prf:ref}`thm-arzela-ascoli`). There is a version for totally
bounded sets of maps ({prf:ref}`thm-totally-bounded-maps`). In the classical case, a pointwise bounded and
equicontinuous sequence of functions on a compact space has a uniformly convergent subsequence
({prf:ref}`cor-arzela-ascoli-sequences`).

We use the notation $\mathcal{F}_{\mathfrak{S}}(X,Y)$, $C_{\mathfrak{S}}(X,Y)$, and $C_c(X,Y)$ of
{prf:ref}`def-s-convergence`. For a set $H$ of maps $X\to Y$ and $x\in X$ we put $H(x)=\{u(x):u\in H\}$. Compact
spaces, locally compact spaces, and uniform spaces need not be Hausdorff spaces. In a uniform space, a set is contained
in a compact set if and only if its closure is compact ({prf:ref}`prop-compact-sets-r1`).

:::{prf:theorem} Totally bounded sets of maps
:label: thm-totally-bounded-maps

Let $X$ be a topological space, $\mathfrak{S}$ a covering of $X$ by compact sets, $Y$ a uniform space, and $H$ a set of
maps $X\to Y$ whose restrictions to the sets of $\mathfrak{S}$ are continuous. Then $H$ is totally bounded in
$\mathcal{F}_{\mathfrak{S}}(X,Y)$ if and only if $H$ is equicontinuous on every $A\in\mathfrak{S}$ and $H(x)$ is
totally bounded for every $x\in X$.
:::

:::{prf:proof}
Let $H$ be totally bounded. For $x\in X$ the map $\mathcal{F}_{\mathfrak{S}}(X,Y)\to Y$, $u\mapsto u(x)$, is uniformly
continuous ({prf:ref}`prop-s-convergence`(4)), so $H(x)$ is totally bounded
({prf:ref}`prop-totally-bounded-uniform`). Let $A\in\mathfrak{S}$, $a\in A$, let $V$ be an entourage of $Y$ and
$W$ a symmetric entourage with $W\circ W\circ W\subseteq V$. There are $u_1,\dots,u_n\in H$ such that for every
$u\in H$ there is $k$ with $(u_k,u)\in W(A,W)$ ({prf:ref}`prop-totally-bounded-uniform`). As the restrictions of
$u_1,\dots,u_n$ to $A$ are continuous, $a$ has a neighbourhood $U$ in $A$ with $(u_k(a),u_k(y))\in W$ for all $y\in U$
and all $k$. Let $u\in H$ and $y\in U$, and choose $k$ with $(u_k,u)\in W(A,W)$. The pairs $(u(a),u_k(a))$,
$(u_k(a),u_k(y))$, and $(u_k(y),u(y))$ belong to $W$, so $(u(a),u(y))\in V$. Hence $H$ is equicontinuous on $A$.

Conversely, let $H$ be equicontinuous on every $A\in\mathfrak{S}$, and let all sets $H(x)$ be totally bounded. The
uniformity of pointwise convergence is the product uniformity ({prf:ref}`prop-s-convergence`(5)), so $H$ is
totally bounded for it ({prf:ref}`prop-totally-bounded-uniform`). By
{prf:ref}`thm-equicontinuous-convergence`(1) it induces on $H$ the same uniformity as the uniformity of
$\mathfrak{S}$-convergence.
:::

:::{prf:theorem} Arzelà–Ascoli theorem
:label: thm-arzela-ascoli

Let $X$ be a topological space and $Y$ a uniform space.

1. Let $\mathfrak{S}$ be a covering of $X$ by compact sets and $H$ a set of maps $X\to Y$ whose restrictions to the
   sets of $\mathfrak{S}$ are continuous. The closure of $H$ in $\mathcal{F}_{\mathfrak{S}}(X,Y)$ is compact if and only
   if $H$ is equicontinuous on every $A\in\mathfrak{S}$ and $H(x)$ is contained in a compact subset of $Y$ for every
   $x\in X$.
1. Let $H\subseteq C(X,Y)$ be equicontinuous, and let $H(x)$ be contained in a compact subset of $Y$ for every
   $x\in X$. Then the closure of $H$ in $C_c(X,Y)$ is compact.
1. Let $X$ be compactly coherent and $H\subseteq C(X,Y)$. The closure of $H$ in $C_c(X,Y)$ is compact if and only if
   $H$ is equicontinuous on every compact subset of $X$ and $H(x)$ is contained in a compact subset of $Y$ for every
   $x\in X$. If $X$ is weakly locally compact, $H$ is equicontinuous on every compact subset of $X$ if and only if it is
   equicontinuous.

:::

In particular, a closed subset $H$ of $C_c(X,Y)$ is compact if and only if it satisfies the conditions in (3), if $X$ is
compactly coherent. If $X$ is a compact space, the topology of $C_c(X,Y)$ is the topology of uniform convergence.

:::{prf:proof}
(1) Let the closure $\overline{H}$ of $H$ be compact. Then $H$ is totally bounded ({prf:ref}`thm-compact-uniform` and
{prf:ref}`prop-totally-bounded-uniform`), so it is equicontinuous on every $A\in\mathfrak{S}$ by
{prf:ref}`thm-totally-bounded-maps`. For $x\in X$ the set $H(x)$ is contained in the image of $\overline{H}$ under
the continuous map $u\mapsto u(x)$, and this image is compact.

Conversely, let the two conditions hold. A uniform space is regular ({prf:ref}`prop-uniform-separation`), so for
$x\in X$ the closure $Q_x$ of $H(x)$ is compact ({prf:ref}`prop-compact-sets-r1`). The topology of
$\mathcal{F}_p(X,Y)$ is the product topology on $\prod_{x\in X}Y$. So $\prod_{x\in X}Q_x$ is a compact subset of
$\mathcal{F}_p(X,Y)$ by Tychonoff's theorem ({prf:ref}`thm-tychonoff`), and it is closed. Let $H'$ be the closure of
$H$ in $\mathcal{F}_p(X,Y)$. It is contained in $\prod_{x\in X}Q_x$, so it is compact.

Let $A\in\mathfrak{S}$. The restriction map $\mathcal{F}_p(X,Y)\to\mathcal{F}_p(A,Y)$ is continuous, so it maps $H'$
into the closure of $H|_A$, which is equicontinuous by {prf:ref}`thm-equicontinuous-closure`. Hence $H'$ is
equicontinuous on every $A\in\mathfrak{S}$. By {prf:ref}`thm-equicontinuous-convergence`(1) the topologies of
$\mathfrak{S}$-convergence and of pointwise convergence agree on $H'$. So $H'$ is a compact subset of
$\mathcal{F}_{\mathfrak{S}}(X,Y)$. The topology of $\mathfrak{S}$-convergence is finer than that of pointwise
convergence, so $H'$ is closed in $\mathcal{F}_{\mathfrak{S}}(X,Y)$. Hence $\overline{H}\subseteq H'$, and
$\overline{H}$ is compact as a closed subset of a compact set.

(2) Let $\mathfrak{S}$ be the set of the compact subsets of $X$. The set $H$ is equicontinuous on every subset of $X$, so
by (1) the closure $\overline{H}$ of $H$ in $\mathcal{F}_c(X,Y)$ is compact. It is contained in the closure of $H$ in
$\mathcal{F}_p(X,Y)$, whose elements are continuous by {prf:ref}`thm-equicontinuous-closure`. So
$\overline{H}\subseteq C(X,Y)$, and $\overline{H}$ is the closure of $H$ in $C_c(X,Y)$.

(3) The set $C(X,Y)$ is closed in $\mathcal{F}_c(X,Y)$ ({prf:ref}`thm-function-space-complete`), so the closures of
$H$ in $C_c(X,Y)$ and in $\mathcal{F}_c(X,Y)$ agree. The first claim is (1) for the set $\mathfrak{S}$ of the compact
subsets of $X$. Now let $X$ be weakly locally compact, which implies that it is compactly coherent
({prf:ref}`thm-compactly-coherent-examples`), let $H$ be equicontinuous on every compact subset of $X$, and let
$x\in X$. There is a compact neighbourhood $K$ of $x$. As $H$ is equicontinuous on $K$, and the neighbourhoods of $x$ in
$K$ are neighbourhoods of $x$ in $X$, $H$ is equicontinuous at $x$. The converse is clear.
:::

:::{prf:corollary} Convergent subsequences
:label: cor-arzela-ascoli-sequences

1. Let $X$ be a weakly locally compact and $\sigma$-compact space, for example a compact space, let $Y$ be a
   pseudometric space, and let $(f_n)$ be an equicontinuous sequence of maps $X\to Y$ such that for every $x\in X$ the set
   $\{f_n(x):n\in\mathbb{N}\}$ is contained in a compact subset of $Y$. Then $(f_n)$ has a subsequence that converges
   uniformly on every compact subset of $X$ to a continuous map.
1. Let $X$ be a compact space and $(f_n)$ an equicontinuous sequence of functions $X\to\mathbb{C}$ such that the set
   $\{f_n(x):n\in\mathbb{N}\}$ is bounded for every $x\in X$. Then there is $M$ with $|f_n(x)|\le M$ for all $n$ and all
   $x\in X$, and $(f_n)$ has a uniformly convergent subsequence.
1. Let $X$ be a compact space, $Y$ a pseudometric space, and $H\subseteq C(X,Y)$ a set such that every sequence in $H$
   has a uniformly convergent subsequence. Then $H$ is equicontinuous, and $H(x)$ is contained in a compact subset of $Y$
   for every $x\in X$.

:::

:::{prf:proof}
(1) The space $X$ has an exhaustion by compact sets ({prf:ref}`thm-locally-compact-sigma-compact`), so the uniformity
of compact convergence on $C(X,Y)$ is the uniformity of a pseudometric ({prf:ref}`prop-uniform-metric`). The
closure of $\{f_n:n\in\mathbb{N}\}$ in $C_c(X,Y)$ is compact by {prf:ref}`thm-arzela-ascoli`(2), so it is sequentially
compact ({prf:ref}`thm-compact-metric-spaces`).

(2) Bounded subsets of $\mathbb{C}$ are contained in compact sets, so the last claim is a case of (1). The closure of
$\{f_n:n\in\mathbb{N}\}$ in $C_u(X,\mathbb{C})$ is compact, and the function $u\mapsto\sup_{x\in X}|u(x)|$ is continuous
on $C_u(X,\mathbb{C})$ ({prf:ref}`prop-uniform-metric`). So this function is bounded on the closure.

(3) Let $d'(u,v)=\sup_{x\in X}d(u(x),v(x))$ be the pseudometric of $C_u(X,Y)$ ({prf:ref}`prop-uniform-metric`), and
let $(g_n)$ be a sequence in the closure $\overline{H}$ of $H$ in $C_u(X,Y)$. There are $h_n\in H$ with
$d'(g_n,h_n)<\frac1{n+1}$. If a subsequence of $(h_n)$ converges uniformly to $h$, then $h$ is continuous
({prf:ref}`thm-uniform-limits`), so $h\in\overline{H}$, and the corresponding subsequence of $(g_n)$ converges to $h$.
So $\overline{H}$ is sequentially compact, and it is compact ({prf:ref}`thm-compact-metric-spaces`). The claim follows
from {prf:ref}`thm-arzela-ascoli`(3).
:::

:::{prf:example}
:label: ex-arzela-ascoli

1. The set of the functions $u\in C([0,1],\mathbb{R})$ with $|u(x)|\le1$ for all $x\in[0,1]$ is closed in
   $C_u([0,1],\mathbb{R})$, and its sets of values are contained in $[-1,1]$, but it is not compact: the sequence of the
   functions $x\mapsto x^n$ has no uniformly convergent subsequence, since its pointwise limit is not continuous
   ({prf:ref}`ex-uniform-convergence`(1)). It is not equicontinuous.
1. Let $X$ and $Y$ be compact metric spaces and $K\ge0$. The set of the $K$-Lipschitz maps $X\to Y$ is a compact
   subset of $C_u(X,Y)$, because it is equicontinuous ({prf:ref}`ex-equicontinuous`(1)) and closed. The same holds for
   the set of the isometric maps $X\to Y$.
1. For $n\in\mathbb{N}$ let $f_n(x)=\max(0,1-|x-n|)$ for $x\in\mathbb{R}$. The functions $f_n$ are $1$-Lipschitz with
   values in $[0,1]$. The sequence converges to $0$ uniformly on every compact subset of $\mathbb{R}$, but no subsequence
   converges uniformly on $\mathbb{R}$, because $f_n(n)=1$. So for noncompact spaces the theorem holds for compact
   convergence, and not for uniform convergence.
1. For $f\in C([0,1],\mathbb{R})$ let $(Tf)(x)=\int_0^xf(t)\,dt$. If $|f(t)|\le1$ for all $t$, then $Tf$ is
   $1$-Lipschitz with values in $[-1,1]$. So the operator $T$ maps the unit ball of $C([0,1],\mathbb{R})$ to a set whose
   closure is compact.

:::

% history

Ascoli introduced equicontinuity in 1883 and proved the theorem that characterises the compact
sets of continuous functions (Historical Note to Chapter X, p. 347 of {cite}`Bourbaki1989b`). For
functions on a closed interval the theorem was also proved by Arzelà in 1895 (no. 3, pp. 226–230
of {cite}`Arzela1895`; notes to Section 43, p. 320 of {cite}`Willard1970`). Montel made the theorem popular with his
theory of normal families, which are the relatively compact sets of analytic functions
(Historical Note to Chapter X, p. 347 of {cite}`Bourbaki1989b`). In 1906 Fréchet generalised
Arzelà's theorem to real-valued functions on compact sets of an abstract kind that contain a
dense countable subset (nos. 18 and 19, pp. 13–14 of {cite}`Frechet1906`).

Myers proved in 1946 a theorem on sets of continuous maps from a space $X$ to a metric space $Y$,
with the compact-open topology. If $X$ is locally compact or first countable, every relatively
compact set of maps is equicontinuous. If $X$ is connected and $Y$ is locally compact and
complete, an equicontinuous set of maps is relatively compact as soon as its values at one point
form a relatively compact set (Theorem 4.1, pp. 497–498 of {cite}`Myers1946`). Gale extended the
theorem in 1950 to $k$-spaces and regular spaces $Y$, with a condition in the place of
equicontinuity that needs no uniformity (p. 303 and Theorem 1 of {cite}`Gale1950`). According to
Engelking, Bourbaki's book of 1949 has the theorem for uniform spaces $Y$ and locally compact
spaces $X$, and implicitly, in an exercise, for $k$-spaces, for which Kelley proved it in 1955
(notes to Section 8.2 of {cite}`Engelking1989`; Chapter 7, Theorem 18 of {cite}`Kelley1975`).

The text follows Bourbaki (Chapter X, §2, no. 5 of {cite}`Bourbaki1989b`). There
{prf:ref}`thm-totally-bounded-maps` is the main form of the theorem. Bourbaki, Kelley, and
Engelking assume that $Y$ is a Hausdorff space in the statements on compact sets.
{prf:ref}`cor-arzela-ascoli-sequences`(2) is the form that Rudin gives for complex functions on a
compact metric space (Theorem 7.25 of {cite}`Rudin1976`).

% formalisation-note

The theorem is formalised in Mathlib, in the files `UniformSpace/Ascoli.lean` (by Anatole Dedecker) and
`ContinuousMap/Bounded/ArzelaAscoli.lean` (by Sébastien Gouëzel, Mario Carneiro, Yury Kudryashov, and Heather Macbeth) of the
folder `Topology`. {prf:ref}`thm-totally-bounded-maps` and the necessity of the conditions in {prf:ref}`thm-arzela-ascoli` are
not in these files.
