(sec-groups-of-diffeomorphisms-of-compact-manifolds)=
# Groups of diffeomorphisms of compact manifolds

The diffeomorphisms of a compact smooth manifold form a group, and this group becomes a Polish group if two diffeomorphisms are regarded as
close when all their partial derivatives in finitely many charts are uniformly close. This topology is the $C^\infty$ topology. For example,
the rotations and the reflections of the circle form a compact subgroup of its group of diffeomorphisms, and every diffeomorphism of the
circle can be deformed through diffeomorphisms to the identity or to the reflection $x\mapsto-x$. Subgroups are given by an invariant
measure or by the condition that the diffeomorphisms are real-analytic. The path components of such a group are its isotopy classes. In
smooth dynamics the group is the space in which one looks for a diffeomorphism with prescribed properties, and vector fields give paths in
it by their flows.

This page contains, as its main results, the theorems that the diffeomorphisms form an open set among the smooth maps
({prf:ref}`thm-diffeomorphisms-form-an-open-set`) and that the group of the diffeomorphisms of a compact manifold is a Polish group
({prf:ref}`thm-diffeomorphism-group-is-polish`); a continuous retraction of the group of the diffeomorphisms of a torus onto the subgroup of
those that preserve the Haar measure, which respects real-analytic diffeomorphisms
({prf:ref}`thm-retraction-onto-volume-preserving-diffeomorphisms`); the density of the real-analytic diffeomorphisms of a torus in both
groups ({prf:ref}`thm-density-of-real-analytic-diffeomorphisms-of-tori`); the theorem that isotopy classes of diffeomorphisms of a torus are
open, that isotopic diffeomorphisms are joined by smooth isotopies, and that the isotopy classes are the same in all these groups
({prf:ref}`thm-isotopy-classes-of-real-analytic-diffeomorphisms`); and the continuous dependence of the flow of a vector field on a torus on
the field, with the correspondence between fields without divergence and flows that preserve the Haar measure
({prf:ref}`prop-flows-of-divergence-free-fields`).

It also contains the partial derivatives of composites ({prf:ref}`lem-partial-derivatives-of-composites`); the definition of the $C^\infty$
topology ({prf:ref}`def-smooth-topology-on-diffeomorphisms`), the spaces of smooth maps to a vector space
({prf:ref}`prop-space-of-smooth-functions-is-polish`), and the description of convergence in charts
({prf:ref}`prop-convergence-of-smooth-maps-in-charts`); lifts of diffeomorphisms of tori ({prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`)
and the topology in terms of lifts ({prf:ref}`prop-smooth-topology-on-maps-of-tori`); the subgroup given by an invariant measure
({prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`); the Borel set of the real-analytic diffeomorphisms of a torus
({prf:ref}`prop-real-analytic-diffeomorphisms-form-a-borel-set`); the continuity of the triangular map of a density
({prf:ref}`lem-continuity-of-the-triangular-map`); real-analytic manifolds ({prf:ref}`def-real-analytic-manifold`), the density of the
real-analytic maps, which is cited without a proof ({prf:ref}`thm-density-of-real-analytic-maps`), and its consequence for diffeomorphisms
({prf:ref}`cor-density-of-real-analytic-diffeomorphisms`); Fourier series of smooth functions
({prf:ref}`lem-fourier-series-in-the-smooth-topology`); isotopies ({prf:ref}`def-isotopy-of-diffeomorphisms`), their rules
({prf:ref}`prop-isotopies-and-isotopy-classes`), and examples ({prf:ref}`ex-isotopy-classes-of-diffeomorphisms-of-tori`); vector fields
without divergence ({prf:ref}`def-divergence-free-field-on-a-torus` and {prf:ref}`prop-divergence-free-fields-on-a-torus`); the return maps
of periodic fields ({prf:ref}`cor-return-maps-of-periodic-fields`); and the Polish spaces of the diffeomorphisms whose lifts extend to a
complex strip of a given width ({prf:ref}`def-diffeomorphisms-with-lifts-to-a-strip` and
{prf:ref}`prop-diffeomorphisms-with-lifts-to-a-strip`).

**Conventions.** A map is *smooth* if it is of class $C^\infty$. Smooth manifolds are those of {prf:ref}`def-smooth-manifold`: they are
Hausdorff spaces with a countable base and have no boundary. The manifolds $M$, $N$, and $P$ are not empty. For a finite-dimensional real
vector space $E$ we choose a norm $|\cdot|$. All norms on $E$ are equivalent ({prf:ref}`thm-finite-dimensional-norms`), so nothing below
depends on the choice. For $x\in\mathbb{R}^m$ and $r>0$ let $B(x,r)$ and $\overline B(x,r)$ be the open and the closed ball for the
Euclidean norm. Here $\mathbb{N}=\{0,1,2,\dots\}$, and multi-indices $\alpha\in\mathbb{N}^m$ and the partial derivatives $\partial^\alpha$
are as on [](#sec-real-analytic-functions-on-tori). The identity matrix, and the identity map of a vector space, is denoted by $1$.
Sequences of functions converge *uniformly on* a set $K$ if they are defined on $K$ from some index on and the suprema over $K$ of the norms
of the differences tend to zero.

For tori we use the notation of [](#sec-real-analytic-functions-on-tori): $d\geq1$ and $d'\geq1$ are integers,
$\varepsilon_1,\dots,\varepsilon_d$ is the standard basis of $\mathbb{R}^d$, $|z|=\max_j|z_j|$ for $z\in\mathbb{C}^d$, and
$\pi\colon\mathbb{R}^d\to\mathbb{T}^d=(\mathbb{R}/\mathbb{Z})^d$, $\lambda$, $e_n$, $\widehat f(n)$, $\langle n,x\rangle$, and $|n|_1$ have
the same meaning as there. The translations by the elements of $\mathbb{Z}^d$ act freely and properly discontinuously by isometries on
$\mathbb{R}^d$. So $\mathbb{T}^d$ is a compact smooth manifold of dimension $d$ with the smooth structure for which $\pi$ is a local
diffeomorphism ({prf:ref}`prop-riemannian-covering-metric`(2) and {prf:ref}`prop-properties-of-the-torus`(1)). If $\pi$ is injective on an
open set $Q\subseteq\mathbb{R}^d$, for example on an open cube with sides of length $1$, then $\pi|_Q$ is a diffeomorphism onto the open set
$\pi(Q)$ ({prf:ref}`prop-local-diffeomorphisms`(2)), and the inverse of $\pi|_Q$ is a chart of $\mathbb{T}^d$. A $\mathbb{Z}^d$-periodic
function $w$ on $\mathbb{R}^d$ and the function on $\mathbb{T}^d$ whose composite with $\pi$ is $w$ are denoted by the same letter. *Lifts*
of a continuous map $f\colon\mathbb{T}^d\to\mathbb{T}^{d'}$ are those of {prf:ref}`def-real-analytic-function-on-a-torus`(2). The integer
matrix $A$ with $F(x+m)=F(x)+Am$ for every lift $F$ of $f$ ({prf:ref}`prop-lifts-of-maps-of-tori`(1)) is *the matrix of* $f$, and the
$\mathbb{Z}^d$-periodic function $x\mapsto F(x)-Ax$ is the *periodic part* of the lift $F$.

(sec-smooth-topology-on-smooth-maps)=
## The smooth topology on spaces of smooth maps

:::{prf:lemma} Partial derivatives of composites
:label: lem-partial-derivatives-of-composites

Let $E$ be a finite-dimensional real vector space.

1. Let $O\subseteq\mathbb{R}^m$ and $O'\subseteq\mathbb{R}^n$ be open, let $\chi=(\chi_1,\dots,\chi_n)\colon O\to O'$ and $g\colon O'\to E$
   be smooth, and let $\alpha\in\mathbb{N}^m$ with $|\alpha|\geq1$. Then

   $$
     \partial^\alpha(g\circ\chi)=\sum_{\beta\in\mathbb{N}^n,\ 1\leq|\beta|\leq|\alpha|}P_{\alpha,\beta}(\chi)\cdot(\partial^\beta g)\circ\chi ,
   $$ (eq-derivatives-of-a-composite)

   where $P_{\alpha,\beta}(\chi)$ is a polynomial in the partial derivatives $\partial^\gamma\chi_l$ with $1\leq|\gamma|\leq|\alpha|$ and
   $1\leq l\leq n$, whose coefficients are nonnegative integers that depend only on $\alpha$, $\beta$, and $n$. Moreover
   $P_{\alpha,\varepsilon_l}(\chi)=\partial^\alpha\chi_l$, and if $|\beta|\geq2$, then only derivatives with $|\gamma|<|\alpha|$ occur in
   $P_{\alpha,\beta}(\chi)$.
1. Let $0\leq k\leq\infty$, and let $K\subseteq\mathbb{R}^m$ and $L\subseteq\mathbb{R}^n$ be compact. Let $u,u_1,u_2,\dots$ be smooth maps
   to $\mathbb{R}^n$, each defined on an open neighbourhood of $K$, and let $g,g_1,g_2,\dots$ be smooth maps to $E$, each defined on an open
   neighbourhood of $L$. Suppose that $u(K)$ is contained in the interior of $L$, that $\partial^\alpha u_i\to\partial^\alpha u$ uniformly
   on $K$ for all $\alpha\in\mathbb{N}^m$ with $|\alpha|\leq k$, and that $\partial^\beta g_i\to\partial^\beta g$ uniformly on $L$ for all
   $\beta\in\mathbb{N}^n$ with $|\beta|\leq k$. Then $u_i(K)$ is contained in the interior of $L$ for all large $i$, and
   $\partial^\alpha(g_i\circ u_i)\to\partial^\alpha(g\circ u)$ uniformly on $K$ for all $\alpha\in\mathbb{N}^m$ with $|\alpha|\leq k$.
:::

:::{prf:proof}
(1) We use induction on $|\alpha|$. For $\alpha=\varepsilon_j$ the chain rule gives
$\partial_j(g\circ\chi)=\sum_l\partial_j\chi_l\cdot(\partial_lg)\circ\chi$. Suppose that the claim holds for $\alpha$, and let
$P_{\alpha,\beta}=0$ if $\beta=0$ or $|\beta|>|\alpha|$. By the product rule and the chain rule

$$
\partial_j\bigl(P_{\alpha,\beta}(\chi)\cdot(\partial^\beta g)\circ\chi\bigr)
=\partial_j\bigl(P_{\alpha,\beta}(\chi)\bigr)\cdot(\partial^\beta g)\circ\chi
+\sum_{l=1}^nP_{\alpha,\beta}(\chi)\,\partial_j\chi_l\cdot(\partial^{\beta+\varepsilon_l}g)\circ\chi .
$$

So {eq}`eq-derivatives-of-a-composite` holds for $\alpha+\varepsilon_j$ with

$$
P_{\alpha+\varepsilon_j,\beta}(\chi)=\partial_j\bigl(P_{\alpha,\beta}(\chi)\bigr)+\sum_{l\,:\,\beta_l\geq1}P_{\alpha,\beta-\varepsilon_l}(\chi)\,\partial_j\chi_l .
$$

This is a polynomial of the required form. For $\beta=\varepsilon_l$ it is $\partial_j\partial^\alpha\chi_l$, because $P_{\alpha,0}=0$. If
$|\beta|\geq2$, then only derivatives of order less than $|\alpha|$ occur in $P_{\alpha,\beta}(\chi)$, so only derivatives of order at most
$|\alpha|$ occur in the first term, and the same is true for the other terms.

(2) The set $u(K)$ is compact and contained in the interior $L^\circ$ of $L$. So there is a number $r>0$ such that $L^\circ$ contains every
$y$ with $|y-u(x)|<r$ for some $x\in K$. Since $u_i\to u$ uniformly on $K$, we have $u_i(K)\subseteq L^\circ$ for all large $i$. For these
$i$ the composite $g_i\circ u_i$ is defined and smooth on an open neighbourhood of $K$. For $|\beta|\leq k$ and $x\in K$

$$
|\partial^\beta g_i(u_i(x))-\partial^\beta g(u(x))|\leq\max_{y\in L}|\partial^\beta g_i(y)-\partial^\beta g(y)|
+|\partial^\beta g(u_i(x))-\partial^\beta g(u(x))| .
$$

The function $\partial^\beta g$ is uniformly continuous on the compact set $L$ ({prf:ref}`thm-heine-cantor`). So $(\partial^\beta g_i)\circ
u_i\to(\partial^\beta g)\circ u$ uniformly on $K$. This is the claim for $\alpha=0$. For $1\leq|\alpha|\leq k$ we insert $u_i$ and $g_i$ in
{eq}`eq-derivatives-of-a-composite`. All functions that occur on the right converge uniformly on $K$ to those for $u$ and $g$, and these are
continuous, hence bounded on $K$. So the finite sums of products converge uniformly on $K$ as well.
:::

:::{prf:definition} The $C^\infty$ topology, the group of diffeomorphisms
:label: def-smooth-topology-on-diffeomorphisms

Let $M$ be a compact smooth manifold of dimension $m$.

1. Let $E$ be a finite-dimensional real vector space. For a chart $\varphi\colon U\to\varphi(U)$ of $M$, a compact set
   $K\subseteq\varphi(U)$, and $k\in\mathbb{N}$ let

   $$
     \|h\|_{\varphi,K,k}=\max_{|\alpha|\leq k}\ \max_{x\in K}\bigl|\partial^\alpha(h\circ\varphi^{-1})(x)\bigr|\qquad(h\in C^\infty(M,E)),
   $$

   which is $0$ if $K$ is empty. The *$C^\infty$ topology* on the vector space $C^\infty(M,E)$ is the topology defined by all these
   seminorms.
1. Let $N$ be a compact smooth manifold, and let $C^\infty(M,N)$ be the set of the smooth maps $M\to N$. The *$C^\infty$ topology* on
   $C^\infty(M,N)$ is the coarsest topology for which the maps

   $$
     C^\infty(M,N)\to C^\infty(M),\qquad f\mapsto h\circ f ,
   $$

   are continuous for all $h\in C^\infty(N)$.
1. The group of the diffeomorphisms of $M$ onto itself, with the composition of maps, is denoted by $\operatorname{Diff}^\infty(M)$. It
   carries the topology of a subspace of $C^\infty(M,M)$.
:::

In (1) the topology does not depend on the choice of the norm of $E$. By the definition in (2), a sequence $(f_n)$ converges to $f$ in
$C^\infty(M,N)$ if and only if $h\circ f_n\to h\circ f$ in $C^\infty(M)$ for all $h\in C^\infty(N)$. The next two propositions show that the
topology is given by finitely many charts.

:::{prf:proposition} Smooth maps to a vector space
:label: prop-space-of-smooth-functions-is-polish

Let $M$ be a compact smooth manifold, and let $E$ be a finite-dimensional real vector space.

1. Let $\varphi_i\colon U_i\to\varphi_i(U_i)$, for $i$ in a finite set $I$, be charts of $M$, and let $K_i\subseteq\varphi_i(U_i)$ be
   compact sets such that $M=\bigcup_{i\in I}\varphi_i^{-1}(K_i)$. The $C^\infty$ topology on $C^\infty(M,E)$ is defined by the seminorms

   $$
     \|h\|_k=\max_{i\in I}\|h\|_{\varphi_i,K_i,k}\qquad(k\in\mathbb{N}) .
   $$
1. The space $C^\infty(M,E)$ is a separable Fréchet space. In particular it is a Polish space.
1. Let $O\subseteq E$ be open, let $E'$ be a finite-dimensional real vector space, and let $H\colon O\to E'$ be smooth. The set
   $C^\infty(M,O)$ of the $h\in C^\infty(M,E)$ with $h(M)\subseteq O$ is open in $C^\infty(M,E)$, and the map $C^\infty(M,O)\to
   C^\infty(M,E')$, $h\mapsto H\circ h$, is continuous.
:::

:::{prf:proof}
(1) Let $\varphi\colon U\to\varphi(U)$ be a chart of $M$, let $K\subseteq\varphi(U)$ be compact, and let $k\in\mathbb{N}$. For $i\in I$ let
$L_i=\varphi\bigl(\varphi^{-1}(K)\cap\varphi_i^{-1}(K_i)\bigr)$. This is a compact subset of the open set $\varphi(U\cap U_i)$, and
$K=\bigcup_iL_i$. On $\varphi(U\cap U_i)$ we have $h\circ\varphi^{-1}=(h\circ\varphi_i^{-1})\circ\chi$ with the smooth map
$\chi=\varphi_i\circ\varphi^{-1}$, and $\chi(L_i)\subseteq K_i$. By {prf:ref}`lem-partial-derivatives-of-composites`(1) there is a number
$C_i$, which does not depend on $h$, such that $|\partial^\alpha(h\circ\varphi^{-1})(x)|\leq C_i\,\|h\|_{\varphi_i,K_i,k}$ for $x\in L_i$
and $|\alpha|\leq k$, because the continuous functions $P_{\alpha,\beta}(\chi)$ are bounded on $L_i$. So
$\|h\|_{\varphi,K,k}\leq\max_iC_i\cdot\|h\|_k$. Conversely $\|\cdot\|_k$ is the maximum of finitely many of the seminorms of the definition.
By {prf:ref}`prop-seminorm-topology`(1) both families have the same neighbourhoods of $0$, and they define the same topology.

(2) By {prf:ref}`prop-maximal-smooth-atlas`(4) every point $p$ of $M$ has a chart with $\varphi(p)=0$ and $\varphi(U)=B(0,2)$. Since $M$ is
compact, there are finitely many of these charts $\varphi_i$ such that the open sets $\varphi_i^{-1}(B(0,1))$ cover $M$. Let $K_i=\overline
B(0,1)$. By (1) the topology is defined by the sequence of the seminorms $\|\cdot\|_k$. Here $\|h\|_0=\max_{p\in M}|h(p)|$. So the family is
separating, the space is Hausdorff ({prf:ref}`prop-seminorm-hausdorff`), and $\sum_k2^{-k}\min(1,\|g-h\|_k)$ is a translation-invariant
metric that defines the topology ({prf:ref}`thm-locally-convex-metrizable`).

The space is complete for this metric. Let $(h_n)$ be a Cauchy sequence, and let $h_{n,i}=h_n\circ\varphi_i^{-1}$. For every $\alpha$ the
functions $\partial^\alpha h_{n,i}$ form a uniform Cauchy sequence on $\overline B(0,1)$. So they converge uniformly on this ball to a
continuous map $g_i^\alpha$ ({prf:ref}`thm-uniform-limits`(1) and {prf:ref}`thm-finite-dimensional-norms`). For $x\in B(0,1)$ and small
$|s|$ we pass to the limit in

$$
\partial^\alpha h_{n,i}(x+s\varepsilon_j)-\partial^\alpha h_{n,i}(x)=\int_0^s\partial^{\alpha+\varepsilon_j}h_{n,i}(x+\sigma\varepsilon_j)\,d\sigma ,
$$

and we get the same equation for $g_i^\alpha$ and $g_i^{\alpha+\varepsilon_j}$. So $\partial_jg_i^\alpha=g_i^{\alpha+\varepsilon_j}$ on
$B(0,1)$. By {prf:ref}`thm-partial-derivatives`(3) the map $g_i=g_i^0$ is smooth on $B(0,1)$, with the partial derivatives $\partial^\alpha
g_i=g_i^\alpha$. The maps $h_n$ converge uniformly on $M$ to a map $h$ with $h\circ\varphi_i^{-1}=g_i$ on $B(0,1)$, and $h$ is smooth by
{prf:ref}`prop-smooth-map-charts`(3). So $\partial^\alpha h_{n,i}\to\partial^\alpha(h\circ\varphi_i^{-1})$ uniformly on $B(0,1)$. The
maximum of a continuous function on $\overline B(0,1)$ is its supremum on $B(0,1)$. Hence $\|h_n-h\|_k\to0$ for every $k$.

The space is separable. The space $C(K_i,E)$ with the topology of uniform convergence is Polish, by
{prf:ref}`thm-compact-open-metrizable`(4) and {prf:ref}`thm-compact-open-compact-convergence`(3), and so is the product
$\Pi=\prod_{i,\alpha}C(K_i,E)$ of countably many such spaces ({prf:ref}`prop-polish-operations`(3)). The map that takes $h$ to the family of
the restrictions of $\partial^\alpha(h\circ\varphi_i^{-1})$ to $K_i$ is injective, and a sequence converges in $C^\infty(M,E)$ if and only
if its image converges in $\Pi$. So this map is a homeomorphism onto a subspace of $\Pi$, and subspaces of $\Pi$ are separable
({prf:ref}`thm-separable-metric-spaces`).

(3) Let $h\in C^\infty(M,O)$. The set $h(M)$ is compact, so there is $r>0$ such that $O$ contains every $y$ with $|y-h(p)|<r$ for some $p\in
M$. With the seminorm $\|\cdot\|_0$ of (2), all $g\in C^\infty(M,E)$ with $\|g-h\|_0<r$ belong to $C^\infty(M,O)$. So this set is open. Let
$h_n\to h$ in $C^\infty(M,O)$. We take the charts $\varphi_i$ of (2), identify $E$ with some $\mathbb{R}^n$ by a basis, and choose a compact
set $L\subseteq O$ whose interior contains $h(M)$. By {prf:ref}`lem-partial-derivatives-of-composites`(2), with $K=\overline B(0,1)$,
$u_n=h_n\circ\varphi_i^{-1}$, and $g_n=g=H$, all partial derivatives of $H\circ h_n\circ\varphi_i^{-1}$ converge uniformly on $\overline
B(0,1)$ to those of $H\circ h\circ\varphi_i^{-1}$. So $H\circ h_n\to H\circ h$ by (1). Since the spaces are metrizable, this proves the
continuity.
:::

:::{prf:proposition} Smooth maps between compact manifolds
:label: prop-convergence-of-smooth-maps-in-charts

Let $M$ and $N$ be compact smooth manifolds.

1. Let $\iota\colon N\to\mathbb{R}^k$ be a smooth embedding. The map $f\mapsto\iota\circ f$ is a homeomorphism of $C^\infty(M,N)$ onto a
   closed subset of $C^\infty(M,\mathbb{R}^k)$. In particular $C^\infty(M,N)$ is a Polish space.
1. If $f_n\to f$ in $C^\infty(M,N)$, then $f_n\to f$ uniformly for every metric that defines the topology of $N$. So if $K\subseteq M$ is
   compact, $V\subseteq N$ is open, and $f(K)\subseteq V$, then $f_n(K)\subseteq V$ for all large $n$.
1. Let $f\in C^\infty(M,N)$. Let $I$ be a finite set, and for $i\in I$ let $\varphi_i\colon U_i\to\varphi_i(U_i)$ be a chart of $M$,
   $\psi_i\colon V_i\to\psi_i(V_i)$ a chart of $N$, and $K_i\subseteq U_i$ a compact set with $f(K_i)\subseteq V_i$, such that
   $\bigcup_{i\in I}K_i=M$. Such families exist. A sequence $(f_n)$ in $C^\infty(M,N)$ converges to $f$ if and only if for every $i\in I$ we
   have $f_n(K_i)\subseteq V_i$ for all large $n$ and

   $$
     \partial^\alpha(\psi_i\circ f_n\circ\varphi_i^{-1})\to\partial^\alpha(\psi_i\circ f\circ\varphi_i^{-1})\quad\text{uniformly on }\varphi_i(K_i)\text{ for every }\alpha .
   $$
:::

:::{prf:proof}
(1) We show that every $h\in C^\infty(N)$ has the form $h=H\circ\iota$ with a smooth function $H$ on $\mathbb{R}^k$. The set $A=\iota(N)$ is
compact, and $g=h\circ\iota^{-1}\colon A\to\mathbb{R}$ is defined. By {prf:ref}`cor-smooth-separation-extension`(2) it is enough to extend
$g$ smoothly near every point $y_0=\iota(q)$ of $A$. By {prf:ref}`prop-immersion-local-form`(1) there are a chart $\varphi\colon
U\to\varphi(U)$ of $N$ at $q$ and a chart $\psi\colon V\to\psi(V)$ of $\mathbb{R}^k$ at $y_0$ with $\iota(U)\subseteq V$ and
$\psi(\iota(\varphi^{-1}(x)))=(x,0)$ for $x\in\varphi(U)$. Since $\iota$ is a homeomorphism onto $A$, there is an open set $W'\subseteq V$
with $\iota(U)=A\cap W'$. Let $\operatorname{pr}_1$ be the projection to the first $\dim N$ coordinates, and let $W$ be the set of the $y\in
W'$ with $\operatorname{pr}_1(\psi(y))\in\varphi(U)$. This is an open neighbourhood of $y_0$, and $y\mapsto
h(\varphi^{-1}(\operatorname{pr}_1(\psi(y))))$ is smooth on $W$. If $y\in W\cap A$, then $y=\iota(q')$ with $q'\in U$, and the value of this
function at $y$ is $h(q')=g(y)$. So it extends $g|_{W\cap A}$.

The map $f\mapsto\iota\circ f$ is injective. It is continuous, because its components $f\mapsto\iota_l\circ f$ are continuous by the
definition of the topology. By the first step and {prf:ref}`prop-space-of-smooth-functions-is-polish`(3) every map $f\mapsto h\circ
f=H\circ(\iota\circ f)$ with $h\in C^\infty(N)$ is a continuous function of $\iota\circ f$. So the topology of $C^\infty(M,N)$ is the
coarsest one for which $f\mapsto\iota\circ f$ is continuous, and this map is a homeomorphism onto its image. The image is closed. Let
$\iota\circ f_n\to u$ in $C^\infty(M,\mathbb{R}^k)$. Then $u(M)\subseteq\iota(N)$, because $\iota(N)$ is closed. The map $f=\iota^{-1}\circ
u\colon M\to N$ is continuous, and $\iota\circ f=u$ is smooth. By {prf:ref}`prop-immersion-local-form`(3) the map $f$ is smooth. Smooth
embeddings $\iota$ exist by {prf:ref}`thm-compact-manifold-embedding`. So $C^\infty(M,N)$ is Polish by
{prf:ref}`prop-space-of-smooth-functions-is-polish`(2) and {prf:ref}`prop-polish-operations`(2).

(2) Let $\iota$ be as in (1), and let $\varrho$ be a metric that defines the topology of $N$. By (1) and
{prf:ref}`prop-space-of-smooth-functions-is-polish`(1) we have $\iota\circ f_n\to\iota\circ f$ uniformly on $M$. The map
$\iota^{-1}\colon\iota(N)\to N$ is continuous on a compact set, hence uniformly continuous. So $f_n\to f$ uniformly. If $f(K)\subseteq V$,
then the distance $\varrho(f(p),y)$ for $p\in K$ and $y\in N\setminus V$ has a positive lower bound $r$, because $f(K)$ and $N\setminus V$
are disjoint compact sets. So $f_n(K)\subseteq V$ as soon as $\varrho(f_n(p),f(p))<r$ for all $p\in M$.

(3) Such families exist. For $p\in M$ choose a chart $\psi_p\colon V_p\to\psi_p(V_p)$ of $N$ at $f(p)$ and, by
{prf:ref}`prop-maximal-smooth-atlas`(4), a chart $\varphi_p$ of $M$ at $p$ with a domain contained in $f^{-1}(V_p)$ and the image $B(0,2)$.
Finitely many of the open sets $\varphi_p^{-1}(B(0,1))$ cover $M$, and we take the compact sets $\varphi_p^{-1}(\overline B(0,1))$ for these
points $p$.

Let $f_n\to f$, and let $i\in I$. By (2) we have $f_n(K_i)\subseteq V_i$ for all large $n$. By {prf:ref}`cor-smooth-separation-extension`(1)
there is a smooth function $\chi\colon N\to[0,1]$ whose support is contained in $V_i$ and that is equal to $1$ on an open set $V'\supseteq
f(K_i)$. The map $h$ that is $\chi\psi_i$ on $V_i$ and $0$ elsewhere is smooth on $N$ ({prf:ref}`prop-smooth-bump-functions`(1)). Hence
$h\circ f_n\to h\circ f$ in $C^\infty(M,\mathbb{R}^{\dim N})$, because this holds for every component. For large $n$ we have
$f_n(K_i)\subseteq V'$ by (2), and then $h\circ f_n=\psi_i\circ f_n$ on the open neighbourhood $U_i\cap f_n^{-1}(V')$ of $K_i$. The same
holds for $f$. So the partial derivatives of $\psi_i\circ f_n\circ\varphi_i^{-1}$ converge uniformly on $\varphi_i(K_i)$ to those of
$\psi_i\circ f\circ\varphi_i^{-1}$.

Conversely suppose that the condition holds for all $i\in I$, and let $h\in C^\infty(N)$. For large $n$ we have $h\circ
f_n\circ\varphi_i^{-1}=(h\circ\psi_i^{-1})\circ(\psi_i\circ f_n\circ\varphi_i^{-1})$ on a neighbourhood of $\varphi_i(K_i)$. Let
$L_i\subseteq\psi_i(V_i)$ be a compact set whose interior contains $\psi_i(f(K_i))$. By {prf:ref}`lem-partial-derivatives-of-composites`(2)
all partial derivatives of $h\circ f_n\circ\varphi_i^{-1}$ converge uniformly on $\varphi_i(K_i)$ to those of $h\circ f\circ\varphi_i^{-1}$.
By {prf:ref}`prop-space-of-smooth-functions-is-polish`(1) this means that $h\circ f_n\to h\circ f$ in $C^\infty(M)$. Since $h$ is arbitrary,
$f_n\to f$.
:::

In particular, for $N=M$ and $f=\mathrm{id}$ one can take $\psi_i=\varphi_i$. A sequence of smooth maps of $M$ to itself tends to the
identity if and only if its coordinate expressions in finitely many charts tend to the identity with all partial derivatives.

(sec-diffeomorphism-group-of-a-compact-manifold)=
## The group of the diffeomorphisms of a compact manifold

:::{prf:theorem} Composition, and openness of the set of diffeomorphisms
:label: thm-diffeomorphisms-form-an-open-set

Let $M$ and $N$ be compact smooth manifolds.

1. Let $P$ be a compact smooth manifold or a finite-dimensional real vector space. The map

   $$
     C^\infty(N,P)\times C^\infty(M,N)\to C^\infty(M,P),\qquad(g,f)\mapsto g\circ f ,
   $$

   is continuous.
1. The set of the diffeomorphisms of $M$ onto $N$ is open in $C^\infty(M,N)$.
:::

:::{prf:proof}
All spaces are metrizable by {prf:ref}`prop-space-of-smooth-functions-is-polish`(2) and
{prf:ref}`prop-convergence-of-smooth-maps-in-charts`(1). So we can work with sequences.

(1) Let $g_n\to g$ in $C^\infty(N,P)$ and $f_n\to f$ in $C^\infty(M,N)$. First let $P$ be a vector space. We take a family
$(\varphi_i,\psi_i,K_i)_{i\in I}$ for $f$ as in {prf:ref}`prop-convergence-of-smooth-maps-in-charts`(3) and compact sets
$L_i\subseteq\psi_i(V_i)$ whose interiors contain $\psi_i(f(K_i))$. By that proposition the partial derivatives of $\psi_i\circ
f_n\circ\varphi_i^{-1}$ converge uniformly on $\varphi_i(K_i)$. The partial derivatives of $g_n\circ\psi_i^{-1}$ converge uniformly on
$L_i$, by the definition of the topology on $C^\infty(N,P)$. So {prf:ref}`lem-partial-derivatives-of-composites`(2) shows that the partial
derivatives of $g_n\circ f_n\circ\varphi_i^{-1}$ converge uniformly on $\varphi_i(K_i)$ to those of $g\circ f\circ\varphi_i^{-1}$. By
{prf:ref}`prop-space-of-smooth-functions-is-polish`(1) we get $g_n\circ f_n\to g\circ f$. Now let $P$ be a compact manifold, and let $h\in
C^\infty(P)$. Then $h\circ g_n\to h\circ g$ in $C^\infty(N)$, and by the first case $h\circ g_n\circ f_n\to h\circ g\circ f$ in
$C^\infty(M)$. So $g_n\circ f_n\to g\circ f$ in $C^\infty(M,P)$.

(2) Let $f\colon M\to N$ be a diffeomorphism, and let $f_n\to f$ in $C^\infty(M,N)$. We show that $f_n$ is a diffeomorphism for all large
$n$. By (1) the maps $g_n=f^{-1}\circ f_n$ tend to the identity in $C^\infty(M,M)$, and $f_n=f\circ g_n$. So it is enough to show that $g_n$
is a diffeomorphism of $M$ for all large $n$.

Let $m=\dim M$. By {prf:ref}`prop-maximal-smooth-atlas`(4) there are charts $\varphi_i\colon U_i\to B(0,3)$ of $M$, for $i$ in a finite set
$I$, such that the sets $\varphi_i^{-1}(B(0,1))$ cover $M$. Let $K_i=\varphi_i^{-1}(\overline B(0,2))$. By
{prf:ref}`prop-convergence-of-smooth-maps-in-charts`(3), for all large $n$ and all $i\in I$ we have $g_n(K_i)\subseteq U_i$, and the map
$g_{n,i}=\varphi_i\circ g_n\circ\varphi_i^{-1}$, which is defined on a neighbourhood of $\overline B(0,2)$, satisfies

$$
\|Dg_{n,i}(x)-1\|\leq\tfrac12\qquad\text{for }x\in\overline B(0,2),
$$

where the norm is the operator norm for the Euclidean norm. We consider only such $n$. If $Dg_{n,i}(x)v=0$, then $|v|\leq\frac12|v|$, so
$v=0$. Hence the derivative of $g_n$ is bijective at every point of $M$. By {prf:ref}`thm-mean-value-inequality-normed`(3) we have
$|g_{n,i}(x)-g_{n,i}(y)-(x-y)|\leq\frac12|x-y|$ for $x,y\in\overline B(0,2)$. Therefore $|g_{n,i}(x)-g_{n,i}(y)|\geq\frac12|x-y|$, and $g_n$
is injective on $K_i$.

We claim that $g_n$ is injective for all large $n$. Otherwise there are, for infinitely many $n$, points $p_n\neq q_n$ of $M$ with
$g_n(p_n)=g_n(q_n)$. Since $M$ is compact and metrizable, we can pass to a subsequence with $p_n\to p$ and $q_n\to q$
({prf:ref}`thm-compact-metric-spaces`). By {prf:ref}`prop-convergence-of-smooth-maps-in-charts`(2) the maps $g_n$ tend to the identity
uniformly. So $p=\lim g_n(p_n)=\lim g_n(q_n)=q$. The point $p$ lies in $\varphi_i^{-1}(B(0,1))$ for some $i$, and then $p_n,q_n\in K_i$ for
large $n$. This contradicts the injectivity of $g_n$ on $K_i$.

For all large $n$ the map $g_n$ is therefore a diffeomorphism of $M$ onto an open subset $g_n(M)$ of $M$
({prf:ref}`thm-inverse-function-manifolds`(2)). The connected components of $M$ are open ({prf:ref}`prop-smooth-manifold-topology`(1)). So
there are only finitely many of them, say $C_1,\dots,C_r$, and they are compact. By {prf:ref}`prop-convergence-of-smooth-maps-in-charts`(2)
we have $g_n(C_j)\subseteq C_j$ for all $j$ and all large $n$. The set $g_n(C_j)$ is nonempty, compact, and open, hence it is equal to the
connected space $C_j$. So $g_n(M)=M$.
:::

:::{prf:theorem} The group of diffeomorphisms is a Polish group
:label: thm-diffeomorphism-group-is-polish

Let $M$ be a compact smooth manifold. The group $\operatorname{Diff}^\infty(M)$ is an open subset of $C^\infty(M,M)$, and with the
$C^\infty$ topology it is a Polish group. The inclusion of $\operatorname{Diff}^\infty(M)$ in the group $H(M)$ of the homeomorphisms of $M$,
with the topology of uniform convergence, is a continuous homomorphism.
:::

:::{prf:proof}
The group is open in $C^\infty(M,M)$ by {prf:ref}`thm-diffeomorphisms-form-an-open-set`(2), and $C^\infty(M,M)$ is a Polish space
({prf:ref}`prop-convergence-of-smooth-maps-in-charts`(1)). So $\operatorname{Diff}^\infty(M)$ is a Polish space
({prf:ref}`thm-gdelta-polish`). The composition is continuous by {prf:ref}`thm-diffeomorphisms-form-an-open-set`(1), and the inclusion in
$H(M)$ is continuous by {prf:ref}`prop-convergence-of-smooth-maps-in-charts`(2). It remains to show that the inversion is continuous.

Let $f_n\to f$ in $\operatorname{Diff}^\infty(M)$, and let $g_n=f^{-1}\circ f_n$. Then $g_n\to\mathrm{id}$. Since $f_n^{-1}=g_n^{-1}\circ
f^{-1}$ and the composition is continuous, it is enough to show that $g_n^{-1}\to\mathrm{id}$. Let $\varrho$ be a metric that defines the
topology of $M$. Then

$$
\max_{p\in M}\varrho(g_n^{-1}(p),p)=\max_{q\in M}\varrho(q,g_n(q))\to0
$$

by {prf:ref}`prop-convergence-of-smooth-maps-in-charts`(2). So $g_n^{-1}\to\mathrm{id}$ uniformly. Let $\varphi_i\colon U_i\to B(0,3)$, for
$i$ in a finite set $I$, be charts of $M$ such that the sets $\varphi_i^{-1}(B(0,1))$ cover $M$. We fix $i$ and consider only $n$ so large
that $g_n$ maps the compact set $\varphi_i^{-1}(\overline B(0,2))$ into $U_i$ and $g_n^{-1}$ maps $\varphi_i^{-1}(\overline B(0,1))$ into
$\varphi_i^{-1}(B(0,2))$. Let

$$
G_n=\varphi_i\circ g_n\circ\varphi_i^{-1}\quad\text{near }\overline B(0,2),\qquad k_n=\varphi_i\circ g_n^{-1}\circ\varphi_i^{-1}\quad\text{near }\overline B(0,1) .
$$

By {prf:ref}`prop-convergence-of-smooth-maps-in-charts`(3) all partial derivatives of $G_n$ converge uniformly on $\overline B(0,2)$ to
those of the identity. We show that all partial derivatives of $k_n$ converge uniformly on $\overline B(0,1)$ to those of the identity. By
the same proposition, used with the sets $\varphi_i^{-1}(\overline B(0,1))$, this proves $g_n^{-1}\to\mathrm{id}$.

Let $\operatorname{Inv}$ be the map $T\mapsto T^{-1}$ on the open set of the invertible real matrices with $m=\dim M$ rows. It is smooth
({prf:ref}`prop-inversion-differentiable`). The closed ball of the matrices $T$ with $\|T-1\|\leq\frac34$ consists of invertible matrices
({prf:ref}`prop-neumann-series`). By {prf:ref}`lem-partial-derivatives-of-composites`(2), used for this ball and the maps $DG_n$, the maps
$A_n=\operatorname{Inv}\circ DG_n$ are defined and smooth near $\overline B(0,2)$ for all large $n$, and all their partial derivatives
converge uniformly on $\overline B(0,2)$ to those of the constant map $1$. Since $G_n\circ k_n=\mathrm{id}$ near $\overline B(0,1)$, the
chain rule gives

$$
Dk_n=A_n\circ k_n\qquad\text{near }\overline B(0,1).
$$ (eq-derivative-of-the-inverse-diffeomorphism)

We show by induction on $r\geq0$ that the partial derivatives of $k_n$ of order at most $r$ converge uniformly on $\overline B(0,1)$ to
those of the identity. For $r=0$ this holds, because $g_n^{-1}\to\mathrm{id}$ uniformly and $\varphi_i$ is uniformly continuous on the
compact set $\varphi_i^{-1}(\overline B(0,2))$. Suppose that it holds for $r$. By {prf:ref}`lem-partial-derivatives-of-composites`(2) with
the order $r$, $K=\overline B(0,1)$, and $L=\overline B(0,2)$, the partial derivatives of $A_n\circ k_n$ of order at most $r$ converge
uniformly on $\overline B(0,1)$ to those of the constant map $1$. By {eq}`eq-derivative-of-the-inverse-diffeomorphism` the claim holds for
$r+1$.
:::

(sec-diffeomorphisms-of-tori-and-lifts)=
## Diffeomorphisms of tori and their lifts

:::{prf:lemma} Lifts of diffeomorphisms of tori
:label: lem-lifts-of-diffeomorphisms-of-tori

1. Let $f\colon\mathbb{T}^d\to\mathbb{T}^{d'}$ be a continuous map with a lift $F$. Then $f$ is smooth if and only if $F$ is smooth.
1. Let $f\in\operatorname{Diff}^\infty(\mathbb{T}^d)$ with a lift $F$ and the matrix $A$. Then $F$ is a diffeomorphism of $\mathbb{R}^d$,
   $\det DF(x)\neq0$ for all $x\in\mathbb{R}^d$, and $F^{-1}$ is a lift of $f^{-1}$, with the matrix $A^{-1}$.
1. Let $A$ be a $d\times d$ matrix that is invertible over $\mathbb{Z}$, and let $F\colon\mathbb{R}^d\to\mathbb{R}^d$ be a smooth bijective
   map with $\det DF(x)\neq0$ for all $x\in\mathbb{R}^d$ and $F(x+m)=F(x)+Am$ for all $x\in\mathbb{R}^d$ and $m\in\mathbb{Z}^d$. Then $F$ is
   a lift of exactly one element of $\operatorname{Diff}^\infty(\mathbb{T}^d)$.
1. An element $f$ of $\operatorname{Diff}^\infty(\mathbb{T}^d)$ is a real-analytic diffeomorphism if and only if it has a real-analytic
   lift. In this case all lifts of $f$ and of $f^{-1}$ are real-analytic.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-local-diffeomorphisms`(4) the map $f$ is smooth if and only if $f\circ\pi=\pi\circ F$ is. By item (3) of the same
proposition this holds if and only if $F$ is smooth.

(2) By {prf:ref}`prop-lifts-of-maps-of-tori`(2) the map $F$ is a homeomorphism, and $F^{-1}$ is a lift of $f^{-1}$ with the matrix $A^{-1}$.
By (1) both maps are smooth. So $DF(x)$ is invertible for every $x$ ({prf:ref}`thm-chain-rule-manifolds`(3)).

(3) By {prf:ref}`prop-lifts-of-maps-of-tori`(1) the map $F$ is a lift of exactly one map $f\colon\mathbb{T}^d\to\mathbb{T}^d$, and $f$ is
continuous because $\pi$ is open and $f\circ\pi=\pi\circ F$. By {prf:ref}`cor-diffeomorphisms`(2) the map $F^{-1}$ is smooth. From
$F^{-1}(y+Am)=F^{-1}(y)+m$ for $m\in\mathbb{Z}^d$ and $A\mathbb{Z}^d=\mathbb{Z}^d$ we get $F^{-1}(y+m)=F^{-1}(y)+A^{-1}m$. So $F^{-1}$ is a
lift of a continuous map $g$. The maps $f\circ g$ and $g\circ f$ have the lift $\mathrm{id}$, so $g=f^{-1}$. By (1) the maps $f$ and $g$ are
smooth.

(4) A real-analytic diffeomorphism has a real-analytic lift by definition. Conversely let $f\in\operatorname{Diff}^\infty(\mathbb{T}^d)$
have a real-analytic lift $F$. Then $\det DF(x)\neq0$ for all $x$ by (2), and $f$ is a real-analytic diffeomorphism by
{prf:ref}`prop-lifts-of-maps-of-tori`(4). All lifts of $f$ and of $f^{-1}$ are then real-analytic by item (3) of that proposition.
:::

:::{prf:proposition} The $C^\infty$ topology and lifts
:label: prop-smooth-topology-on-maps-of-tori

1. For $k\in\mathbb{N}$, $l\geq1$, and $h\in C^\infty(\mathbb{T}^d;\mathbb{C}^l)$ let $\|h\|_{C^k}$ be the norm of
   {prf:ref}`def-smooth-functions-on-a-torus`. These norms define the $C^\infty$ topology on $C^\infty(\mathbb{T}^d;\mathbb{C}^l)$.
1. Let $f,f_1,f_2,\dots\in C^\infty(\mathbb{T}^d,\mathbb{T}^{d'})$, and let $F$ be a lift of $f$. The following are equivalent: (a) $f_n\to
   f$ in $C^\infty(\mathbb{T}^d,\mathbb{T}^{d'})$; (b) $e_{\varepsilon_j}\circ f_n\to e_{\varepsilon_j}\circ f$ in
   $C^\infty(\mathbb{T}^d;\mathbb{C})$ for $j=1,\dots,d'$; (c) for all large $n$ the map $f_n$ has the same matrix as $f$ and a lift $F_n$,
   such that the periodic functions $F_n-F$ satisfy $\|F_n-F\|_{C^k}\to0$ for every $k\in\mathbb{N}$.
1. The map $\mathcal{E}\colon f\mapsto(e_{\varepsilon_1}\circ f,\dots,e_{\varepsilon_{d'}}\circ f)$ is a homeomorphism of
   $C^\infty(\mathbb{T}^d,\mathbb{T}^{d'})$ onto a closed subset of $C^\infty(\mathbb{T}^d;\mathbb{C}^{d'})$.
1. The map that assigns to $f\in\operatorname{Diff}^\infty(\mathbb{T}^d)$ its matrix is a surjective homomorphism onto the group
   $\operatorname{GL}_d(\mathbb{Z})$, and it is continuous for the discrete topology on $\operatorname{GL}_d(\mathbb{Z})$. The matrix of the
   toral automorphism $T_A$ is $A$.
:::

:::{prf:proof}
(1) For $a\in\{0,\frac12\}^d$ let $Q_a=a+(-\frac12,\frac12)^d$ and $K_a=a+[-\frac14,\frac14]^d$. The inverse $\sigma_a$ of $\pi|_{Q_a}$ is a
chart of $\mathbb{T}^d$, and the sets $\pi(K_a)$ cover $\mathbb{T}^d$, because every real number is congruent modulo $1$ to an element of
$[-\frac14,\frac14]$ or of $[\frac14,\frac34]$. Since $\partial^\alpha(h\circ\pi)$ is periodic, $\max_a\|h\|_{\sigma_a,K_a,k}=\|h\|_{C^k}$.
So the claim is {prf:ref}`prop-space-of-smooth-functions-is-polish`(1).

(3) and (a)$\Leftrightarrow$(b). The map $\iota\colon\mathbb{T}^{d'}\to\mathbb{C}^{d'}$ with the components
$e_{\varepsilon_1},\dots,e_{\varepsilon_{d'}}$ is smooth, because $\iota(\pi(x))=(e^{2\pi ix_1},\dots,e^{2\pi ix_{d'}})$. It is injective,
and the derivative of $\iota\circ\pi$ at $x$ takes $v$ to the vector with the components $2\pi iv_je^{2\pi ix_j}$, so it is injective. Hence
$\iota$ is a smooth embedding ({prf:ref}`prop-compact-injective-immersion`). Since $\mathcal{E}(f)=\iota\circ f$, item (3) is
{prf:ref}`prop-convergence-of-smooth-maps-in-charts`(1), and it implies that (a) and (b) are equivalent.

(b)$\Rightarrow$(c). Let $E_j=(e_{\varepsilon_j}\circ f)\circ\pi=e^{2\pi iF_j}$ and $E_{n,j}=(e_{\varepsilon_j}\circ f_n)\circ\pi$, and let
$F_n^0$ be any lift of $f_n$. We have $|e^{2\pi is}-1|=2|\sin\pi s|\geq4\operatorname{dist}(s,\mathbb{Z})$ for $s\in\mathbb{R}$. So

$$
4\operatorname{dist}\bigl(F^0_{n,j}(x)-F_j(x),\mathbb{Z}\bigr)\leq|E_{n,j}(x)-E_j(x)|\leq\|e_{\varepsilon_j}\circ f_n-e_{\varepsilon_j}\circ f\|_{C^0}
$$

for all $x\in\mathbb{R}^d$. Let $n$ be so large that the right-hand side is less than $1$ for all $j$. The continuous function
$F^0_{n,j}-F_j$ on the connected space $\mathbb{R}^d$ has values in the union of the pairwise disjoint intervals $(k-\frac14,k+\frac14)$
with $k\in\mathbb{Z}$. So all its values lie in one of them, with the centre $k_{n,j}$. The map $F_n=F_n^0-(k_{n,1},\dots,k_{n,d'})$ is a
lift of $f_n$ with

$$
|F_{n,j}(x)-F_j(x)|\leq\tfrac14\|e_{\varepsilon_j}\circ f_n-e_{\varepsilon_j}\circ f\|_{C^0} .
$$

Let $A_n$ and $A$ be the matrices of $f_n$ and $f$. The function $F_n-F$ is bounded, and $(F_n-F)(x+m)=(F_n-F)(x)+(A_n-A)m$ for all
$m\in\mathbb{Z}^d$. So $A_n=A$, and $F_n-F$ is periodic and tends to $0$ uniformly. Moreover

$$
\partial_lF_{n,j}=\frac1{2\pi i}\,\overline{E_{n,j}}\,\partial_lE_{n,j}\qquad(1\leq l\leq d),
$$

because $E_{n,j}=e^{2\pi iF_{n,j}}$. By (b) and (1) all partial derivatives of $E_{n,j}$ converge uniformly to those of $E_j$, and these are
bounded. By the product rule all partial derivatives of $\partial_lF_{n,j}$ converge uniformly to those of $\partial_lF_j$. This proves (c).

(c)$\Rightarrow$(a). Let $h\in C^\infty(\mathbb{T}^{d'})$. We have $h\circ f_n\circ\pi=(h\circ\pi)\circ F_n$. By
{prf:ref}`lem-partial-derivatives-of-composites`(2), used for the compact set $K=[0,1]^d$ and a closed ball $L$ whose interior contains
$F(K)$, all partial derivatives of $h\circ f_n\circ\pi$ converge uniformly on $K$ to those of $h\circ f\circ\pi$. By periodicity they
converge uniformly on $\mathbb{R}^d$. So $h\circ f_n\to h\circ f$ in $C^\infty(\mathbb{T}^d)$ by (1), and $f_n\to f$ by the definition of
the topology.

(4) By {prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(2) the matrix of a diffeomorphism is invertible over $\mathbb{Z}$. If $F$ and $G$ are
lifts of $f$ and $g$, with the matrices $A$ and $B$, then $G\circ F$ is a lift of $g\circ f$, and $G(F(x+m))=G(F(x)+Am)=G(F(x))+BAm$. So we
have a homomorphism. It is continuous, because $f_n\to f$ implies that the matrices of $f_n$ and of $f$ are equal for large $n$, by (2). Let
$A\in\operatorname{GL}_d(\mathbb{Z})$. The linear map $x\mapsto Ax$ is a lift of $T_A$ ({prf:ref}`prop-rules-for-toral-endomorphisms`(1)),
so $A$ is the matrix of $T_A$. The map $T_A$ is bijective with the inverse $T_{A^{-1}}$ ({prf:ref}`prop-toral-automorphisms`), and both maps
are smooth by {prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(1). So $T_A\in\operatorname{Diff}^\infty(\mathbb{T}^d)$.
:::

(sec-subgroups-of-diffeomorphism-groups)=
## Diffeomorphisms that preserve a measure, and real-analytic diffeomorphisms

For a Borel probability measure $\mu$ on a compact smooth manifold $M$ let $\operatorname{Diff}^\infty(M,\mu)$ be the group of the
$f\in\operatorname{Diff}^\infty(M)$ that preserve $\mu$.

:::{prf:proposition} Diffeomorphisms that preserve a measure
:label: prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup

Let $\mu$ be a Borel probability measure on a compact smooth manifold $M$.

1. The group $\operatorname{Diff}^\infty(M,\mu)$ is a closed subgroup of $\operatorname{Diff}^\infty(M)$. So it is a Polish group.
1. The map $\operatorname{Diff}^\infty(M,\mu)\to\operatorname{Aut}(M,\mu)$ that takes a diffeomorphism to its class is a continuous
   homomorphism for the weak topology on $\operatorname{Aut}(M,\mu)$. If $\mu$ is strictly positive, it is injective, and it takes Borel
   sets to Borel sets.
1. Let $M=\mathbb{T}^d$. An element $f$ of $\operatorname{Diff}^\infty(\mathbb{T}^d)$ with a lift $F$ preserves $\lambda$ if and only if the
   function $\det DF$ is constant with the value $1$ or $-1$. The toral automorphisms preserve $\lambda$. So the restriction to
   $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$ of the homomorphism of {prf:ref}`prop-smooth-topology-on-maps-of-tori`(4) is still
   surjective.
:::

:::{prf:proof}
(1) The space $M$ is compact and metrizable, hence Polish. By {prf:ref}`prop-homeomorphisms-as-automorphisms`(2) the homeomorphisms that
preserve $\mu$ form a closed subgroup $H(M,\mu)$ of $H(M)$. By {prf:ref}`thm-diffeomorphism-group-is-polish` its preimage
$\operatorname{Diff}^\infty(M,\mu)$ in $\operatorname{Diff}^\infty(M)$ is a closed subgroup, and closed subgroups of Polish groups are
Polish ({prf:ref}`prop-closed-subgroups`).

(2) The map is the composite of the continuous inclusion $\operatorname{Diff}^\infty(M,\mu)\to H(M,\mu)$ with the continuous homomorphism
$H(M,\mu)\to\operatorname{Aut}(M,\mu)$ of {prf:ref}`prop-homeomorphisms-as-automorphisms`(2), and the latter is injective if $\mu$ is
strictly positive. Since $\operatorname{Aut}(M,\mu)$ is a Polish space ({prf:ref}`thm-automorphism-group-is-polish`(2)), an injective
continuous map takes Borel sets to Borel sets ({prf:ref}`thm-lusin-souslin`).

(3) By {prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(2) and {prf:ref}`lem-densities-under-diffeomorphisms-of-tori`(2) the map $f$
preserves $\lambda$ if and only if $|\det DF(x)|=1$ for all $x\in\mathbb{R}^d$. The continuous function $\det DF$ on the connected space
$\mathbb{R}^d$ is then constant. For $T_A$ with $A\in\operatorname{GL}_d(\mathbb{Z})$ the lift $x\mapsto Ax$ has the constant determinant
$\det A\in\{1,-1\}$. So $T_A$ preserves $\lambda$, and its matrix is $A$ by {prf:ref}`prop-smooth-topology-on-maps-of-tori`(4).
:::

The set of the real-analytic diffeomorphisms of $\mathbb{T}^d$ is denoted by $\operatorname{Diff}^\omega(\mathbb{T}^d)$, and
$\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)=\operatorname{Diff}^\omega(\mathbb{T}^d)\cap\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$.
By {prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(1) and {prf:ref}`prop-rules-for-real-analytic-functions`(3) we have
$\operatorname{Diff}^\omega(\mathbb{T}^d)\subseteq\operatorname{Diff}^\infty(\mathbb{T}^d)$. Both sets carry the topology of subspaces of
$\operatorname{Diff}^\infty(\mathbb{T}^d)$.

:::{prf:proposition} The real-analytic diffeomorphisms form a Borel set
:label: prop-real-analytic-diffeomorphisms-form-a-borel-set

1. The set $\operatorname{Diff}^\omega(\mathbb{T}^d)$ is a subgroup of $\operatorname{Diff}^\infty(\mathbb{T}^d)$.
1. For an integer $m\geq1$ let $\mathcal{K}_m$ be the set of the $f\in\operatorname{Diff}^\infty(\mathbb{T}^d)$ with

   $$
     |\widehat{e_{\varepsilon_j}\circ f}(n)|\leq m\,e^{-|n|_1/m}\qquad\text{for all }n\in\mathbb{Z}^d\text{ and }j=1,\dots,d .
   $$

   Then $\mathcal{K}_m\subseteq\mathcal{K}_{m+1}$ for all $m$, and $\operatorname{Diff}^\omega(\mathbb{T}^d)=\bigcup_{m\geq1}\mathcal{K}_m$.
   Every $\mathcal{K}_m$ is the intersection of $\operatorname{Diff}^\infty(\mathbb{T}^d)$ with a compact subset of
   $C^\infty(\mathbb{T}^d,\mathbb{T}^d)$.
1. The sets $\operatorname{Diff}^\omega(\mathbb{T}^d)$ and $\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$ are $\sigma$-compact subsets
   of $\operatorname{Diff}^\infty(\mathbb{T}^d)$. So they are countable unions of closed sets, and in particular Borel sets.
:::

:::{prf:proof}
(1) If $F$ and $G$ are real-analytic lifts of $f$ and $g$, then $G\circ F$ is a real-analytic lift of $g\circ f$
({prf:ref}`prop-rules-for-real-analytic-functions`(2)), and $F^{-1}$ is a real-analytic lift of $f^{-1}$ by
{prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(2) and (4). So the claim follows from item (4) of that lemma.

(2) The inclusions hold because $m\,e^{-|n|_1/m}$ grows with $m$. By {prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(4) the elements of
$\operatorname{Diff}^\omega(\mathbb{T}^d)$ are the elements of $\operatorname{Diff}^\infty(\mathbb{T}^d)$ that are real-analytic maps, and
by {prf:ref}`cor-fourier-coefficients-of-real-analytic-maps-of-tori` these are the elements of $\bigcup_m\mathcal{K}_m$. Let $K_m$ be the
compact subset of $C^\infty(\mathbb{T}^d;\mathbb{C}^d)$ of {prf:ref}`prop-compact-sets-of-real-analytic-functions`, and let $\mathcal{E}$ be
the homeomorphism onto a closed set of {prf:ref}`prop-smooth-topology-on-maps-of-tori`(3), with $d'=d$. Then $C_m=\mathcal{E}^{-1}(K_m)$ is
a compact subset of $C^\infty(\mathbb{T}^d,\mathbb{T}^d)$, and $\mathcal{K}_m=C_m\cap\operatorname{Diff}^\infty(\mathbb{T}^d)$.

(3) By {prf:ref}`thm-diffeomorphisms-form-an-open-set`(2) the set $\operatorname{Diff}^\infty(\mathbb{T}^d)$ is open in the metrizable space
$C^\infty(\mathbb{T}^d,\mathbb{T}^d)$. So it is the union of a sequence of closed subsets $D_1,D_2,\dots$ of this space. The sets $C_m\cap
D_r$ are compact, and their union is $\operatorname{Diff}^\omega(\mathbb{T}^d)$ by (2). By
{prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(1) the sets $C_m\cap
D_r\cap\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$ are compact as well, and their union is
$\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$. Compact subsets of a metrizable space are closed.
:::

(sec-retraction-onto-volume-preserving-diffeomorphisms)=
## Correction of a diffeomorphism to one that preserves the Haar measure

Let $\mathcal{D}$ be the set of the positive functions $\rho\in C^\infty(\mathbb{T}^d;\mathbb{R})$ with $\int\rho\,d\lambda=1$, with the
$C^\infty$ topology. For $\rho\in\mathcal{D}$ let $\Theta_\rho$ and $\theta_\rho$ be the triangular map and the diffeomorphism of
$\mathbb{T}^d$ of {prf:ref}`thm-triangular-map-of-a-density`, for $l=0$. So $\theta_\rho$ takes the measure $\rho\lambda$ to $\lambda$.

:::{prf:lemma} Continuity of the triangular map
:label: lem-continuity-of-the-triangular-map

For every $\rho\in\mathcal{D}$ the map $\theta_\rho$ belongs to $\operatorname{Diff}^\infty(\mathbb{T}^d)$, and its matrix is $1$. The map
$\mathcal{D}\to\operatorname{Diff}^\infty(\mathbb{T}^d)$, $\rho\mapsto\theta_\rho$, is continuous.
:::

:::{prf:proof}
By {prf:ref}`thm-triangular-map-of-a-density`(1)–(3) for the class $C^\infty$, the map $\Theta_\rho$ is smooth and bijective, it commutes
with the translations by the elements of $\mathbb{Z}^d$, and $\det D\Theta_\rho=\rho>0$. So
$\theta_\rho\in\operatorname{Diff}^\infty(\mathbb{T}^d)$ by {prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(3), with the matrix $1$.

Let $\rho_n\to\rho$ in $\mathcal{D}$. For $0\leq j\leq d$ let $\rho_{n,j}$ and $\rho_j$ be the functions of $x_1,\dots,x_j$ that are
obtained from $\rho_n$ and $\rho$ by integration over $x_{j+1},\dots,x_d$ from $0$ to $1$. We can differentiate under the integral sign
({prf:ref}`thm-integrals-with-parameter`(2)). So $\|\rho_{n,j}-\rho_j\|_{C^k}\leq\|\rho_n-\rho\|_{C^k}$ for every $k$, where functions of
$x_1,\dots,x_j$ are regarded as functions of $x$. The function $\rho_{j-1}$ is positive and periodic, so it has a positive minimum. By
{prf:ref}`lem-partial-derivatives-of-composites`(2), used for the map $(\rho_{n,j},\rho_{n,j-1})$ and the function $(a,b)\mapsto a/b$ near a
compact set of pairs of positive numbers, the quotients $q_{n,j}=\rho_{n,j}/\rho_{n,j-1}$ converge with all partial derivatives uniformly to
$q_j=\rho_j/\rho_{j-1}$, for $1\leq j\leq d$. By definition

$$
\Theta_{\rho_n,j}(x)-\Theta_{\rho,j}(x)=\int_0^{x_j}(q_{n,j}-q_j)(x_1,\dots,x_{j-1},s)\,ds .
$$

Let $\alpha\in\mathbb{N}^d$. If $\alpha_j=0$, then $\partial^\alpha$ of the right-hand side is the integral of
$\partial^\alpha(q_{n,j}-q_j)$, and for $x\in[0,1]^d$ its absolute value is at most $\|q_{n,j}-q_j\|_{C^{|\alpha|}}$. If $\alpha_j\geq1$,
then it is $\partial^{\alpha-\varepsilon_j}(q_{n,j}-q_j)(x)$, with the same bound. Since $\Theta_{\rho_n}-\Theta_\rho$ is periodic,
$\|\Theta_{\rho_n}-\Theta_\rho\|_{C^k}\to0$ for every $k$. So $\theta_{\rho_n}\to\theta_\rho$ by
{prf:ref}`prop-smooth-topology-on-maps-of-tori`(2).
:::

:::{prf:theorem} Retraction onto the diffeomorphisms that preserve the Haar measure
:label: thm-retraction-onto-volume-preserving-diffeomorphisms

1. For every $f\in\operatorname{Diff}^\infty(\mathbb{T}^d)$ there is exactly one $\rho_f\in\mathcal{D}$ with $f_*\lambda=\rho_f\lambda$. If
   $F$ is a lift of $f$, then

   $$
     \rho_f(f(\pi(x)))=\frac1{|\det DF(x)|}\qquad(x\in\mathbb{R}^d).
   $$

   The map $\operatorname{Diff}^\infty(\mathbb{T}^d)\to\mathcal{D}$, $f\mapsto\rho_f$, is continuous, and $\rho_f=1$ if and only if $f$
   preserves $\lambda$.
1. For $f\in\operatorname{Diff}^\infty(\mathbb{T}^d)$ and $0\leq s\leq1$ let $r_s(f)=\theta_{1-s+s\rho_f}\circ f$. The map

   $$
     [0,1]\times\operatorname{Diff}^\infty(\mathbb{T}^d)\to\operatorname{Diff}^\infty(\mathbb{T}^d),\qquad(s,f)\mapsto r_s(f),
   $$

   is continuous. We have $r_0(f)=f$ and $r_1(f)\in\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$. If $f$ preserves $\lambda$, then
   $r_s(f)=f$ for all $s$. The diffeomorphisms $r_s(f)$ and $f$ have the same matrix, and if $f$ is real-analytic, then so is $r_s(f)$.
1. Let $W\subseteq\mathbb{R}^l$ be open, and let $\Phi\colon W\times\mathbb{R}^d\to\mathbb{R}^d$ be a smooth map such that for every $t\in
   W$ the map $\Phi(t,\cdot)$ is a lift of an element $f_t$ of $\operatorname{Diff}^\infty(\mathbb{T}^d)$. There is a smooth map $\Psi\colon
   W\times\mathbb{R}^d\to\mathbb{R}^d$ such that for every $t\in W$ the map $\Psi(t,\cdot)$ is a lift of $r_1(f_t)$, and
   $\Psi(t,\cdot)=\Phi(t,\cdot)$ if $f_t$ preserves $\lambda$. If $\Phi$ is real-analytic, one can choose $\Psi$ real-analytic.

In particular $r_1$ is a continuous retraction of $\operatorname{Diff}^\infty(\mathbb{T}^d)$ onto
$\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$ that takes $\operatorname{Diff}^\omega(\mathbb{T}^d)$ onto
$\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(2) and {prf:ref}`lem-densities-under-diffeomorphisms-of-tori`(1) with $p=1$ we have
$f_*\lambda=\rho_f\lambda$ for the function $\rho_f$ given by the formula. Let $j_f(\pi(x))=1/|\det DF(x)|$. This function does not depend
on the choice of $F$, and it is periodic, because $DF$ is. Its values are positive, and it is smooth, because $\det DF$ is a smooth function
without zeros. So $\rho_f=j_f\circ f^{-1}$ is smooth and positive, and $\int\rho_f\,d\lambda=(f_*\lambda)(\mathbb{T}^d)=1$. A continuous
density is determined by the measure, because $\lambda$ is strictly positive ({prf:ref}`prop-strictly-positive-measures`(2)). So $\rho_f$ is
unique, and $\rho_f=1$ if and only if $f_*\lambda=\lambda$.

Let $f_n\to f$ in $\operatorname{Diff}^\infty(\mathbb{T}^d)$. By {prf:ref}`prop-smooth-topology-on-maps-of-tori`(2) there are, for large
$n$, lifts $F_n$ of $f_n$ such that $DF_n\to DF$ uniformly with all partial derivatives. So $\det DF_n\to\det DF$ in
$C^\infty(\mathbb{T}^d)$, and $j_{f_n}\to j_f$ by {prf:ref}`prop-space-of-smooth-functions-is-polish`(3) for the function $y\mapsto1/|y|$ on
$\mathbb{R}\setminus\{0\}$. The inversion in $\operatorname{Diff}^\infty(\mathbb{T}^d)$ is continuous
({prf:ref}`thm-diffeomorphism-group-is-polish`), and so is the composition ({prf:ref}`thm-diffeomorphisms-form-an-open-set`(1)). Hence
$\rho_{f_n}=j_{f_n}\circ f_n^{-1}\to j_f\circ f^{-1}=\rho_f$ in $C^\infty(\mathbb{T}^d)$.

(2) The function $1-s+s\rho_f$ belongs to $\mathcal{D}$ and depends continuously on $(s,f)$, by (1) and because $C^\infty(\mathbb{T}^d)$ is
a topological vector space. So the map is continuous by {prf:ref}`lem-continuity-of-the-triangular-map` and
{prf:ref}`thm-diffeomorphisms-form-an-open-set`(1). For $s=0$, and for every $s$ if $f$ preserves $\lambda$, the density is $1$, and its
triangular map is the identity ({prf:ref}`thm-triangular-map-of-a-density`(5)). For $s=1$ we have
$r_1(f)_*\lambda=(\theta_{\rho_f})_*(\rho_f\lambda)=\lambda$. The matrix of $\theta_{1-s+s\rho_f}$ is $1$, so $r_s(f)$ has the matrix of $f$
by {prf:ref}`prop-smooth-topology-on-maps-of-tori`(4). Let $f$ be real-analytic. Then $\rho_f\circ\pi=(1/|\det DF|)\circ F^{-1}$ is
real-analytic by {prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(4) and {prf:ref}`prop-rules-for-real-analytic-functions`, because $\det DF$
has a constant sign. So the triangular map of $1-s+s\rho_f$ is a real-analytic diffeomorphism by
{prf:ref}`thm-triangular-map-of-a-density`(2), and $r_s(f)$ is real-analytic by
{prf:ref}`prop-real-analytic-diffeomorphisms-form-a-borel-set`(1).

(3) The map $\widehat\Phi(t,x)=(t,\Phi(t,x))$ of $W\times\mathbb{R}^d$ to itself is smooth and bijective, and the determinant of its
derivative at $(t,x)$ is $\det D_x\Phi(t,x)\neq0$. By {prf:ref}`cor-diffeomorphisms`(2) its inverse $(t,y)\mapsto(t,\Phi(t,\cdot)^{-1}(y))$
is smooth. So the function

$$
\rho(t,y)=\frac1{|\det D_x\Phi(t,x)|}\quad\text{with }x=\Phi(t,\cdot)^{-1}(y)
$$

is smooth on $W\times\mathbb{R}^d$, and $\rho(t,\cdot)=\rho_{f_t}$ by (1). Let $\Theta\colon W\times\mathbb{R}^d\to\mathbb{R}^d$ be the
smooth map of {prf:ref}`thm-triangular-map-of-a-density` for $\rho$. Then $\Psi(t,x)=\Theta(t,\Phi(t,x))$ is smooth, and
$\Psi(t,\cdot)=\Theta_{\rho_{f_t}}\circ\Phi(t,\cdot)$ is a lift of $r_1(f_t)$. If $f_t$ preserves $\lambda$, then $\rho(t,\cdot)=1$ and
$\Theta(t,\cdot)=\mathrm{id}$, so $\Psi(t,\cdot)=\Phi(t,\cdot)$. If $\Phi$ is real-analytic, then $\Psi$ is real-analytic by
{prf:ref}`cor-correction-of-a-family-of-diffeomorphisms`(2).

The last claim follows from (2), because $r_1$ is the identity on $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$.
:::

(sec-density-of-real-analytic-diffeomorphisms)=
## Density of the real-analytic diffeomorphisms

:::{prf:definition} Real-analytic manifold
:label: def-real-analytic-manifold

Let $M$ be a smooth manifold. A *real-analytic atlas* of $M$ is a set $\mathcal{A}$ of charts of $M$ whose domains cover $M$, such that
$\psi\circ\varphi^{-1}$ is real-analytic for all $\varphi,\psi\in\mathcal{A}$. The charts $\psi$ of $M$ for which $\psi\circ\varphi^{-1}$
and $\varphi\circ\psi^{-1}$ are real-analytic for all $\varphi\in\mathcal{A}$ then form the largest real-analytic atlas of $M$ that contains
$\mathcal{A}$, because composites of real-analytic maps are real-analytic and real-analyticity is a local property. A *real-analytic
manifold* is a smooth manifold with a real-analytic atlas that is maximal in this sense.

A map $f\colon M\to N$ between real-analytic manifolds is *real-analytic* if it is continuous and all its coordinate expressions $\psi\circ
f\circ\varphi^{-1}$, for $\varphi$ and $\psi$ in the atlases of $M$ and $N$, are real-analytic. A *real-analytic diffeomorphism* is a
bijective real-analytic map whose inverse is real-analytic.
:::

The inverses of the maps $\pi|_Q$, for all open cubes $Q\subseteq\mathbb{R}^d$ with sides of length $1$, form a real-analytic atlas of
$\mathbb{T}^d$, because their changes of coordinates are locally translations by elements of $\mathbb{Z}^d$. A continuous map between tori
is real-analytic in the sense of the definition if and only if it is so in the sense of {prf:ref}`def-real-analytic-function-on-a-torus`,
because its coordinate expressions agree locally with its lifts, up to translations in the domain and in the range.

:::{prf:theorem} Density of the real-analytic maps
:label: thm-density-of-real-analytic-maps

Let $M$ and $N$ be compact real-analytic manifolds. The real-analytic maps form a dense subset of $C^\infty(M,N)$.
:::

This theorem is stated without a proof. Its proof rests on two theorems on real-analytic manifolds: they have real-analytic embeddings onto
closed submanifolds of some $\mathbb{R}^k$, and the real-analytic functions on them are dense among the smooth functions.
{prf:ref}`thm-density-of-real-analytic-diffeomorphisms-of-tori` below, on tori, is proved without it.

:::{prf:corollary} Density of the real-analytic diffeomorphisms
:label: cor-density-of-real-analytic-diffeomorphisms

Let $M$ and $N$ be compact real-analytic manifolds. The real-analytic diffeomorphisms of $M$ onto $N$ are dense in the space of all
diffeomorphisms of $M$ onto $N$, with the $C^\infty$ topology. In particular, if $M$ and $N$ are diffeomorphic as smooth manifolds, then
there is a real-analytic diffeomorphism of $M$ onto $N$. The real-analytic diffeomorphisms of $M$ onto itself form a dense subgroup of
$\operatorname{Diff}^\infty(M)$.
:::

:::{prf:proof}
By {prf:ref}`thm-diffeomorphisms-form-an-open-set`(2) the set of the diffeomorphisms of $M$ onto $N$ is open in $C^\infty(M,N)$. So by
{prf:ref}`thm-density-of-real-analytic-maps` every nonempty open subset of it contains a real-analytic map $f$, and $f$ is a diffeomorphism.
In charts of the real-analytic atlases, $f$ is an injective real-analytic map with an invertible derivative at every point. So $f^{-1}$ is
real-analytic by {prf:ref}`thm-real-analytic-inverse-function`(1). For $N=M$ the real-analytic diffeomorphisms form a group, because
composites of real-analytic maps are real-analytic.
:::

:::{prf:lemma} Fourier series of smooth functions
:label: lem-fourier-series-in-the-smooth-topology

Let $l\geq1$ and $u\in C^\infty(\mathbb{T}^d;\mathbb{C}^l)$, and for $r\in\mathbb{N}$ let $S_ru=\sum_{|n|_1\leq r}\widehat u(n)\,e_n$.

1. For $\alpha\in\mathbb{N}^d$ and $n\in\mathbb{Z}^d$ we have $\widehat{\partial^\alpha u}(n)=(2\pi i)^{|\alpha|}n^\alpha\,\widehat u(n)$,
   where $n^\alpha=\prod_jn_j^{\alpha_j}$. For every $k\in\mathbb{N}$ the numbers $(1+|n|_1)^k\,|\widehat u(n)|$ with $n\in\mathbb{Z}^d$ are
   bounded.
1. We have $S_ru\to u$ in $C^\infty(\mathbb{T}^d;\mathbb{C}^l)$ as $r\to\infty$.
1. If $u$ has values in $\mathbb{R}^l$, then so has every $S_ru$.
:::

:::{prf:proof}
(1) It is enough to treat $\alpha=\varepsilon_j$. By {prf:ref}`prop-properties-of-the-torus`(3) the Fourier coefficient is an integral over
the unit cube. We integrate by parts in the variable $x_j$ ({prf:ref}`thm-integration-by-parts-on-an-interval`). The boundary terms cancel
by periodicity, so

$$
\begin{aligned}
\widehat{\partial_ju}(n)&=\int_{[0,1]^d}\partial_j(u\circ\pi)(x)\,e^{-2\pi i\langle n,x\rangle}\,dx\\
&=2\pi in_j\int_{[0,1]^d}u(\pi(x))\,e^{-2\pi i\langle n,x\rangle}\,dx=2\pi in_j\,\widehat u(n).
\end{aligned}
$$

Consequently $|n^\alpha|\,|\widehat u(n)|\leq\|u\|_{C^{|\alpha|}}$ for all $\alpha$. By the multinomial theorem $(1+|n|_1)^k$ is a linear
combination of the numbers $|n^\alpha|$ with $|\alpha|\leq k$, whose coefficients do not depend on $n$. This gives the bound.

(2) Let $\alpha\in\mathbb{N}^d$. By (1), with $k=|\alpha|+2d$, there is a number $C$ with

$$
|(2\pi i)^{|\alpha|}n^\alpha\,\widehat u(n)|\leq C\,(1+|n|_1)^{-2d}\leq C\prod_{j=1}^d(1+|n_j|)^{-2}\qquad(n\in\mathbb{Z}^d),
$$

and the sum of the right-hand sides over $n$ is finite. So the series $\sum_n(2\pi i)^{|\alpha|}n^\alpha\,\widehat u(n)\,e_n$ converges
absolutely and uniformly. Its partial sums are $\partial^\alpha S_ru$. Hence $(S_ru)_r$ is a Cauchy sequence in the space
$C^\infty(\mathbb{T}^d;\mathbb{C}^l)$, which is complete ({prf:ref}`prop-space-of-smooth-functions-is-polish`(2) and
{prf:ref}`prop-smooth-topology-on-maps-of-tori`(1)), and it has a limit $w$. The Fourier coefficients of $w$ are the limits of those of
$S_ru$, so $\widehat w=\widehat u$ ({prf:ref}`prop-rules-for-the-characters-of-the-torus`). By {prf:ref}`thm-fourier-series-on-the-torus` we
have $w=u$ almost everywhere. Both functions are continuous, so $w=u$ by {prf:ref}`prop-strictly-positive-measures`(2).

(3) If $u$ has real components, then $\widehat u(-n)$ is the complex conjugate of $\widehat u(n)$, and $e_{-n}=\overline{e_n}$. So the terms
of $S_ru$ for $n$ and $-n$ are complex conjugates of each other.
:::

:::{prf:theorem} Density of the real-analytic diffeomorphisms of a torus
:label: thm-density-of-real-analytic-diffeomorphisms-of-tori

1. The group $\operatorname{Diff}^\omega(\mathbb{T}^d)$ is dense in $\operatorname{Diff}^\infty(\mathbb{T}^d)$.
1. The group $\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$ is dense in $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$.
1. The group $\operatorname{Diff}^\omega(\mathbb{T}^d)$ is not closed in $\operatorname{Diff}^\infty(\mathbb{T}^d)$, and for $d\geq2$ the
   group $\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$ is not closed in $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$. So these
   two groups are not Polish groups with the topology of subspaces.
:::

:::{prf:proof}
(1) Let $f\in\operatorname{Diff}^\infty(\mathbb{T}^d)$ have the matrix $A$ and a lift with the periodic part $u$. By
{prf:ref}`lem-fourier-series-in-the-smooth-topology` the functions $S_ru$ have values in $\mathbb{R}^d$ and tend to $u$ in
$C^\infty(\mathbb{T}^d;\mathbb{C}^d)$. The map $F_r(x)=Ax+S_ru(x)$ is real-analytic, and it is a lift of a map $f_r$
({prf:ref}`prop-lifts-of-maps-of-tori`(1)). By {prf:ref}`prop-smooth-topology-on-maps-of-tori`(2) we have $f_r\to f$ in
$C^\infty(\mathbb{T}^d,\mathbb{T}^d)$. So $f_r\in\operatorname{Diff}^\infty(\mathbb{T}^d)$ for all large $r$ by
{prf:ref}`thm-diffeomorphisms-form-an-open-set`(2), and then $f_r\in\operatorname{Diff}^\omega(\mathbb{T}^d)$ by
{prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(4).

(2) Let $f\in\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$. By (1) there are $f_r\in\operatorname{Diff}^\omega(\mathbb{T}^d)$ with
$f_r\to f$. With the retraction $r_1$ of {prf:ref}`thm-retraction-onto-volume-preserving-diffeomorphisms`, the diffeomorphisms $r_1(f_r)$
belong to $\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$ and tend to $r_1(f)=f$.

(3) By {prf:ref}`cor-smooth-separation-extension`(1) there is a smooth function $b\colon\mathbb{T}\to[0,1]$ that is equal to $1$ on a
nonempty open set and to $0$ on another one. It is not real-analytic. For otherwise $b\circ\pi$ would extend to a holomorphic function on a
strip ({prf:ref}`thm-fourier-coefficients-of-real-analytic-functions`(3)). This function would vanish on a nonempty open interval, so on the
whole strip by the identity theorem ({prf:ref}`thm-identity-theorem`), but $b\neq0$. For small $\delta>0$ the map $x\mapsto x+\delta b(x)$
has a positive derivative on $\mathbb{R}$, and it is a lift of an element of $\operatorname{Diff}^\infty(\mathbb{T})$
({prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(3)) that is not real-analytic by item (4) of the same lemma. The product of this
diffeomorphism with the identity of $\mathbb{T}^{d-1}$ is an element of $\operatorname{Diff}^\infty(\mathbb{T}^d)$ that is not
real-analytic. For $d\geq2$ the map with the lift $x\mapsto x+b(x_1)\,\varepsilon_2$ belongs to
$\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$, because the determinant of the derivative of the lift is $1$
({prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(3)), and it is not real-analytic. So both dense subgroups are
different from the whole groups, and they are not closed. By {prf:ref}`prop-closed-subgroups` a subgroup of a Polish group is Polish in the
topology of a subspace only if it is closed.
:::

(sec-isotopies-of-diffeomorphisms)=
## Isotopies and isotopy classes

:::{prf:definition} Isotopy
:label: def-isotopy-of-diffeomorphisms

Let $M$ be a compact smooth manifold, and let $G$ be a subgroup of $\operatorname{Diff}^\infty(M)$, with the topology of a subspace.

1. Let $f,g\in G$. An *isotopy in $G$* from $f$ to $g$ is a path in $G$ from $f$ to $g$, that is, a continuous map $[0,1]\to G$, $t\mapsto
   f_t$, with $f_0=f$ and $f_1=g$. If there is one, then $f$ and $g$ are *isotopic in $G$*. If $G$ is not mentioned, then
   $G=\operatorname{Diff}^\infty(M)$.
1. The *isotopy classes* in $G$ are the path components of $G$. The isotopy class of the identity is denoted by $G_0$.
1. An isotopy $(f_t)$ in $G$ is *smooth* if there are an open interval $J\supseteq[0,1]$ and a smooth map $\varphi\colon J\times M\to M$
   with $\varphi(t,p)=f_t(p)$ for all $t\in[0,1]$ and $p\in M$. If $M=\mathbb{T}^d$, it is *real-analytic* if there are an open interval
   $J\supseteq[0,1]$ and a real-analytic map $\Phi\colon J\times\mathbb{R}^d\to\mathbb{R}^d$ such that $\Phi(t,\cdot)$ is a lift of $f_t$
   for every $t\in[0,1]$.
:::

:::{prf:proposition} Rules for isotopies
:label: prop-isotopies-and-isotopy-classes

Let $M$ and $N$ be compact smooth manifolds.

1. Let $W$ be a smooth manifold, and let $\varphi\colon W\times M\to N$ be a smooth map. Then $w\mapsto\varphi(w,\cdot)$ is a continuous map
   $W\to C^\infty(M,N)$. In particular, if $J\supseteq[0,1]$ is an open interval, if $\varphi\colon J\times M\to M$ is smooth, and if
   $\varphi(t,\cdot)$ belongs to a subgroup $G$ of $\operatorname{Diff}^\infty(M)$ for all $t\in[0,1]$, then $t\mapsto\varphi(t,\cdot)$ is
   an isotopy in $G$.
1. Let $G$ be a subgroup of $\operatorname{Diff}^\infty(M)$. Then $G_0$ is a normal subgroup of $G$, and the isotopy classes in $G$ are the
   cosets $fG_0$ with $f\in G$.
1. Isotopic diffeomorphisms of $\mathbb{T}^d$ have the same matrix. In particular, toral automorphisms of $\mathbb{T}^d$ with different
   matrices are not isotopic.
:::

:::{prf:proof}
(1) By the definition of the topology it is enough that $w\mapsto h\circ\varphi(w,\cdot)$ is a continuous map $W\to C^\infty(M)$ for every
$h\in C^\infty(N)$. Let $\varphi_i\colon U_i\to\varphi_i(U_i)$ and $K_i$, for $i$ in a finite set, be as in
{prf:ref}`prop-space-of-smooth-functions-is-polish`(1), and let $\alpha$ be a multi-index. The function
$D(w,x)=\partial_x^\alpha\bigl(h(\varphi(w,\varphi_i^{-1}(x)))\bigr)$ is continuous on $W\times\varphi_i(U_i)$, because $(w,x)\mapsto
h(\varphi(w,\varphi_i^{-1}(x)))$ is smooth. Let $w_0\in W$ and $\varepsilon>0$. The open set of the $(w,x)$ with
$|D(w,x)-D(w_0,x)|<\varepsilon$ contains $\{w_0\}\times K_i$. By the tube lemma ({prf:ref}`thm-tube-lemma`) it contains $U\times K_i$ for a
neighbourhood $U$ of $w_0$. So $\|h\circ\varphi(w,\cdot)-h\circ\varphi(w_0,\cdot)\|_k$ is small if $w$ is close to $w_0$, for every $k$.

(2) By {prf:ref}`thm-diffeomorphism-group-is-polish` the group $G$ is a topological group. If $(f_t)$ and $(g_t)$ are paths in $G$ from
$\mathrm{id}$ to $f$ and $g$, then $(f_tg_t^{-1})$ is a path from $\mathrm{id}$ to $fg^{-1}$, and for $h\in G$ the path $(hf_th^{-1})$ leads
from $\mathrm{id}$ to $hfh^{-1}$. So $G_0$ is a normal subgroup. The translation $g\mapsto fg$ is a homeomorphism of $G$, so it takes the
path component of $\mathrm{id}$ to that of $f$.

(3) By {prf:ref}`prop-smooth-topology-on-maps-of-tori`(4) the matrix is a continuous function on $\operatorname{Diff}^\infty(\mathbb{T}^d)$
with values in a discrete space. So it is constant on paths, because $[0,1]$ is connected. The matrix of $T_A$ is $A$.
:::

:::{prf:theorem} Isotopy classes on tori
:label: thm-isotopy-classes-of-real-analytic-diffeomorphisms

Let $G$ be one of the groups $\operatorname{Diff}^\infty(\mathbb{T}^d)$, $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$,
$\operatorname{Diff}^\omega(\mathbb{T}^d)$, and $\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$, with the $C^\infty$ topology.

1. Every $f\in G$ has an open neighbourhood $\mathcal{U}_f$ in $G$ with the following property. Let $g\in\mathcal{U}_f$, let $F$ be a lift
   of $f$, and let $J=(-1,2)$. There is a smooth map $\Phi\colon J\times\mathbb{R}^d\to\mathbb{R}^d$ such that $\Phi(t,\cdot)$ is a lift of
   an element of $G$ for every $t\in J$, $\Phi(0,\cdot)=F$, and $\Phi(1,\cdot)$ is a lift of $g$. If $G$ is one of the two groups of
   real-analytic diffeomorphisms, then $\Phi$ can be chosen real-analytic. In particular $f$ and $g$ are isotopic in $G$.
1. The isotopy classes in $G$ are open and closed in $G$, and they are the connected components of $G$. There are only countably many of
   them.
1. If $f$ and $g$ are isotopic in $G$, then there is a smooth map $\varphi\colon\mathbb{R}\times\mathbb{T}^d\to\mathbb{T}^d$ with
   $\varphi(t,\cdot)\in G$ for all $t\in\mathbb{R}$, $\varphi(t,\cdot)=f$ for $t\leq\frac13$, and $\varphi(t,\cdot)=g$ for $t\geq\frac23$.
   So $f$ and $g$ are joined by a smooth isotopy in $G$.
1. Two elements of $G$ are isotopic in $G$ if and only if they are isotopic in $\operatorname{Diff}^\infty(\mathbb{T}^d)$, and every isotopy
   class in $\operatorname{Diff}^\infty(\mathbb{T}^d)$ contains an element of $G$. So $\mathcal{C}\mapsto\mathcal{C}\cap G$ is a bijection
   from the set of the isotopy classes in $\operatorname{Diff}^\infty(\mathbb{T}^d)$ onto the set of the isotopy classes in $G$.
1. If $G$ is one of the two groups of real-analytic diffeomorphisms, then every isotopy class in $G$ is a $\sigma$-compact subset of
   $\operatorname{Diff}^\infty(\mathbb{T}^d)$. In particular it is a Borel set.
:::

:::{prf:proof}
(1) Let $\|\cdot\|$ be the operator norm for the norm $|\cdot|$ of $\mathbb{R}^d$. Let $\mathcal{U}$ be the set of the
$j\in\operatorname{Diff}^\infty(\mathbb{T}^d)$ with the matrix $1$ whose lifts have a periodic part $\delta$ with
$\max_x\|D\delta(x)\|<\frac12$. The derivative $D\delta$ does not depend on the choice of the lift. By
{prf:ref}`prop-smooth-topology-on-maps-of-tori`(2) the set $\mathcal{U}$ is open, and it contains the identity. For $f\in G$ let
$\mathcal{U}_f$ be the set of the $g\in G$ with $g\circ f^{-1}\in\mathcal{U}$. It is an open neighbourhood of $f$ in $G$
({prf:ref}`thm-diffeomorphism-group-is-polish`).

Let $g\in\mathcal{U}_f$. The diffeomorphism $j=g\circ f^{-1}$ belongs to $G$. Let $x\mapsto x+\delta(x)$ be a lift of $j$, and let
$c=\max_x\|D\delta(x)\|<\frac12$. For $t\in J$ let

$$
\Delta(t,x)=x+t\,\delta(x)\qquad(x\in\mathbb{R}^d).
$$

This map is smooth on $J\times\mathbb{R}^d$, and it is real-analytic if $f$ and $g$ are, by
{prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(4). We have $\Delta(t,x+m)=\Delta(t,x)+m$ for $m\in\mathbb{Z}^d$. For every
$y\in\mathbb{R}^d$ the map $x\mapsto y-t\delta(x)$ is a contraction of $\mathbb{R}^d$ with the constant $|t|c<1$, by the mean value
inequality ({prf:ref}`thm-mean-value-inequality-normed`(3)). So it has exactly one fixed point ({prf:ref}`thm-banach-fixed-point`), which
means that $\Delta(t,x)=y$ for exactly one $x$. If $D_x\Delta(t,x)v=v+tD\delta(x)v=0$, then $|v|\leq|t|c\,|v|$, so $v=0$. By
{prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(3) the map $\Delta(t,\cdot)$ is a lift of an element $j_t$ of
$\operatorname{Diff}^\infty(\mathbb{T}^d)$. We have $j_0=\mathrm{id}$ and $j_1=j$, and $j_t$ is real-analytic if $f$ and $g$ are.

If $G$ is $\operatorname{Diff}^\infty(\mathbb{T}^d)$ or $\operatorname{Diff}^\omega(\mathbb{T}^d)$, let $\Phi(t,x)=\Delta(t,F(x))$. Then
$\Phi(t,\cdot)$ is a lift of $j_t\circ f\in G$, $\Phi(0,\cdot)=F$, and $\Phi(1,\cdot)$ is a lift of $j\circ f=g$. If $G$ is one of the other
two groups, let $\Psi$ be the map that {prf:ref}`thm-retraction-onto-volume-preserving-diffeomorphisms`(3) gives for $\Delta$, which is
real-analytic if $\Delta$ is, and let $\Phi(t,x)=\Psi(t,F(x))$. Then $\Phi(t,\cdot)$ is a lift of $r_1(j_t)\circ f$, which belongs to $G$ by
item (2) of the same theorem. The diffeomorphisms $j_0=\mathrm{id}$ and $j_1=g\circ f^{-1}$ preserve $\lambda$. So
$\Psi(t,\cdot)=\Delta(t,\cdot)$ for $t=0$ and $t=1$, and again $\Phi(0,\cdot)=F$, and $\Phi(1,\cdot)$ is a lift of $g$.

In all cases $\varphi(t,\pi(x))=\pi(\Phi(t,x))$ defines a map $\varphi\colon J\times\mathbb{T}^d\to\mathbb{T}^d$ with $\varphi(t,\cdot)\in
G$ for all $t$. It is smooth by {prf:ref}`prop-local-diffeomorphisms`(4), because $\mathrm{id}\times\pi$ is a surjective local
diffeomorphism. So $f$ and $g$ are isotopic in $G$ by {prf:ref}`prop-isotopies-and-isotopy-classes`(1).

(2) By (1) every isotopy class is open in $G$. Its complement is a union of isotopy classes, so it is also closed. Since a path component is
connected ({prf:ref}`prop-path-components`(2)), an isotopy class is a connected open and closed set, hence a connected component. The space
$G$ is a subspace of a separable metrizable space. So it is separable, and a family of pairwise disjoint nonempty open subsets of $G$ is
countable ({prf:ref}`thm-separable-metric-spaces`).

(3) For $f,g\in G$ let $f\approx g$ mean that there is a map $\varphi$ as in the statement. We first show the following. Let
$J\supseteq[0,1]$ be an open interval, let $\varphi\colon J\times\mathbb{T}^d\to\mathbb{T}^d$ be smooth, and let $\varphi(t,\cdot)\in G$ for
all $t\in[0,1]$. Then $\varphi(0,\cdot)\approx\varphi(1,\cdot)$. Indeed, by {prf:ref}`cor-smooth-separation-extension`(1) there is a smooth
function $\beta\colon\mathbb{R}\to[0,1]$ with $\beta(t)=0$ for $t\leq\frac13$ and $\beta(t)=1$ for $t\geq\frac23$, and
$(t,u)\mapsto\varphi(\beta(t),u)$ has the required properties.

The relation $\approx$ is an equivalence relation. It is reflexive, and $\varphi(1-t,u)$ shows that it is symmetric. Let $\varphi$ and
$\psi$ be maps that show $f\approx g$ and $g\approx h$. Let $\chi(t,\cdot)=\varphi(2t,\cdot)$ for $t<\frac23$ and
$\chi(t,\cdot)=\psi(2t-1,\cdot)$ for $t>\frac13$. For $\frac13<t<\frac23$ both are equal to $g$. So $\chi$ is a smooth map on
$\mathbb{R}\times\mathbb{T}^d$ with $\chi(t,\cdot)\in G$ for all $t$, $\chi(0,\cdot)=f$, and $\chi(1,\cdot)=h$. By the first step $f\approx
h$.

By the proof of (1) and the first step, $f\approx g$ for all $g\in\mathcal{U}_f$. So the equivalence classes of $\approx$ are open, and
therefore they are also closed. Every connected component of $G$ is contained in one of them. If $f$ and $g$ are isotopic in $G$, they
belong to the same connected component, so $f\approx g$.

(4) Let $G'=\operatorname{Diff}^\infty(\mathbb{T}^d)$ if $G$ is $\operatorname{Diff}^\infty(\mathbb{T}^d)$ or
$\operatorname{Diff}^\omega(\mathbb{T}^d)$, and $G'=\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$ in the other two cases. By
{prf:ref}`thm-density-of-real-analytic-diffeomorphisms-of-tori` the group $G$ is dense in $G'$. Let $f,g\in G$ be isotopic in
$\operatorname{Diff}^\infty(\mathbb{T}^d)$. Then they are isotopic in $G'$. This is clear in the first case. In the second case let
$(\gamma_t)$ be an isotopy from $f$ to $g$ in $\operatorname{Diff}^\infty(\mathbb{T}^d)$. By
{prf:ref}`thm-retraction-onto-volume-preserving-diffeomorphisms` the maps $r_1(\gamma_t)$ form an isotopy in $G'$ from $r_1(f)=f$ to
$r_1(g)=g$.

So let $(\gamma_t)$ be an isotopy from $f$ to $g$ in $G'$. The map $(s,t)\mapsto\gamma_t\circ\gamma_s^{-1}$ from $[0,1]^2$ to
$\operatorname{Diff}^\infty(\mathbb{T}^d)$ is continuous, and it is the identity on the diagonal. So the preimage of the open set
$\mathcal{U}$ of the proof of (1) is an open set $O$ that contains the diagonal. By {prf:ref}`thm-lebesgue-number`, used for the diagonal
and the set $O$, there is an integer $q\geq1$ such that $O$ contains all $(s,t)$ with $|s-t|\leq1/q$. So
$\gamma_{i/q}\circ\gamma_{(i-1)/q}^{-1}\in\mathcal{U}$ for $1\leq i\leq q$. The set of the $(h_1,\dots,h_{q-1})\in(G')^{q-1}$ such that,
with $h_0=f$ and $h_q=g$, we have $h_i\circ h_{i-1}^{-1}\in\mathcal{U}$ for $1\leq i\leq q$, is open, and it contains
$(\gamma_{1/q},\dots,\gamma_{(q-1)/q})$. Since $G$ is dense in $G'$, it contains an element with $h_1,\dots,h_{q-1}\in G$. Then
$h_i\in\mathcal{U}_{h_{i-1}}$ for all $i$, and by (1) the elements $h_{i-1}$ and $h_i$ are isotopic in $G$. So $f$ and $g$ are isotopic in
$G$. Conversely an isotopy in $G$ is one in $\operatorname{Diff}^\infty(\mathbb{T}^d)$.

Now let $\mathcal{C}$ be an isotopy class in $\operatorname{Diff}^\infty(\mathbb{T}^d)$. It is open by (2), so it contains some
$g\in\operatorname{Diff}^\omega(\mathbb{T}^d)$ by {prf:ref}`thm-density-of-real-analytic-diffeomorphisms-of-tori`(1). By
{prf:ref}`thm-retraction-onto-volume-preserving-diffeomorphisms`(2) the path $s\mapsto r_s(g)$ joins $g$ to the element $r_1(g)$ of
$\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$. So $\mathcal{C}$ contains an element of each of the four groups.

(5) By {prf:ref}`prop-real-analytic-diffeomorphisms-form-a-borel-set`(3) the space $G$ is $\sigma$-compact. An isotopy class is closed in
$G$ by (2), so it is $\sigma$-compact ({prf:ref}`prop-sigma-compact-sets`(2)). Compact subsets of the metrizable space
$\operatorname{Diff}^\infty(\mathbb{T}^d)$ are closed.
:::

By item (4) one can speak of isotopic real-analytic diffeomorphisms of a torus that preserve the Haar measure without saying in which of the
groups the isotopy runs.

:::{prf:example} Isotopy classes of diffeomorphisms of tori
:label: ex-isotopy-classes-of-diffeomorphisms-of-tori

1. For $w\in\mathbb{R}^d$ the translation of $\mathbb{T}^d$ by $\pi(w)$ is isotopic to the identity in
   $\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$, by the real-analytic isotopy of the translations by $\pi(tw)$.
1. Let $d=1$. The matrix of a diffeomorphism $f$ of $\mathbb{T}$ is a number $\varepsilon\in\{1,-1\}$. A lift $F$ of $f$ satisfies
   $F(x+1)=F(x)+\varepsilon$, and $F'$ has no zeros. So $\varepsilon F'>0$. For $0\leq t\leq1$ the map $F_t(x)=(1-t)F(x)+t\varepsilon x$
   satisfies $F_t(x+1)=F_t(x)+\varepsilon$ and $\varepsilon F_t'>0$. Hence it is bijective, and by
   {prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(3) it is a lift of an element $f_t$ of $\operatorname{Diff}^\infty(\mathbb{T})$. By
   {prf:ref}`prop-isotopies-and-isotopy-classes`(1) this is an isotopy from $f$ to $u\mapsto\varepsilon u$. So
   $\operatorname{Diff}^\infty(\mathbb{T})$ has exactly two isotopy classes, the diffeomorphisms with the matrix $1$ and those with the
   matrix $-1$. By {prf:ref}`thm-isotopy-classes-of-real-analytic-diffeomorphisms`(4) the same holds for the other three groups. The
   elements of $\operatorname{Diff}^\infty(\mathbb{T},\lambda)$ are the maps $u\mapsto\pm u+c$ with $c\in\mathbb{T}$, because $|F'|=1$ for
   their lifts ({prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(3)). They are real-analytic. So
   $\operatorname{Diff}^\infty(\mathbb{T},\lambda)=\operatorname{Diff}^\omega(\mathbb{T},\lambda)$, and this group is compact, because
   $(\pm1,c)\mapsto\pm u+c$ is a continuous map of $\{1,-1\}\times\mathbb{T}$ onto it.
1. Let $d\geq2$. The group $\operatorname{GL}_d(\mathbb{Z})$ is infinite. By {prf:ref}`prop-isotopies-and-isotopy-classes`(3) the toral
   automorphisms show that each of the four groups of {prf:ref}`thm-isotopy-classes-of-real-analytic-diffeomorphisms` has infinitely many
   isotopy classes.
:::

(sec-flows-of-divergence-free-fields)=
## Flows of divergence-free vector fields on tori

Let $V\colon\mathbb{T}^d\to\mathbb{R}^d$ be a smooth map. Since $\pi$ is a local diffeomorphism, the derivatives
$d\pi_x\colon\mathbb{R}^d\to T_{\pi(x)}\mathbb{T}^d$ are bijective, and $d\pi_x=d\pi_{x+m}$ for $m\in\mathbb{Z}^d$. So there is exactly one
vector field on $\mathbb{T}^d$ whose value at $\pi(x)$ is $d\pi_x(V(\pi(x)))$ for all $x\in\mathbb{R}^d$, and every smooth vector field on
$\mathbb{T}^d$ is obtained in this way from exactly one $V$. We identify the vector field with $V$, and the smooth vector fields on
$\mathbb{T}^d$ with the elements of the real vector space $C^\infty(\mathbb{T}^d;\mathbb{R}^d)$. This is a closed subset of
$C^\infty(\mathbb{T}^d;\mathbb{C}^d)$, and it carries the $C^\infty$ topology.

:::{prf:definition} Divergence-free vector fields on a torus
:label: def-divergence-free-field-on-a-torus

1. The *divergence* of $V=(V_1,\dots,V_d)\in C^\infty(\mathbb{T}^d;\mathbb{R}^d)$ is the function
   $\operatorname{div}V=\sum_{j=1}^d\partial_jV_j\in C^\infty(\mathbb{T}^d;\mathbb{R})$. So $(\operatorname{div}V)\circ\pi$ is the
   divergence of the field $V\circ\pi$ on $\mathbb{R}^d$. The field $V$ is *divergence-free* if $\operatorname{div}V=0$.
1. The set of the divergence-free fields in $C^\infty(\mathbb{T}^d;\mathbb{R}^d)$ is denoted by $\mathcal{V}(\mathbb{T}^d)$, and the set of
   the real-analytic ones by $\mathcal{V}^\omega(\mathbb{T}^d)$. Both carry the $C^\infty$ topology.
1. The *flow* of $V\in C^\infty(\mathbb{T}^d;\mathbb{R}^d)$ is the smooth action $(t,u)\mapsto e^{tV}(u)$ of $\mathbb{R}$ on $\mathbb{T}^d$
   whose curves $t\mapsto e^{tV}(u)$ are the integral curves of $V$. It exists, because vector fields on compact manifolds are complete.
:::

:::{prf:proposition} The spaces of divergence-free fields
:label: prop-divergence-free-fields-on-a-torus

1. A field $V\in C^\infty(\mathbb{T}^d;\mathbb{R}^d)$ is divergence-free if and only if $\langle n,\widehat V(n)\rangle=0$ for all
   $n\in\mathbb{Z}^d$.
1. The set $\mathcal{V}(\mathbb{T}^d)$ is a closed real linear subspace of $C^\infty(\mathbb{T}^d;\mathbb{R}^d)$. It is a Polish space.
1. Let $K_m$, for $m\geq1$, be the compact subsets of $C^\infty(\mathbb{T}^d;\mathbb{C}^d)$ of
   {prf:ref}`prop-compact-sets-of-real-analytic-functions`. The set $\mathcal{V}^\omega(\mathbb{T}^d)$ is the union of the compact sets
   $K_m\cap\mathcal{V}(\mathbb{T}^d)$. So it is a $\sigma$-compact subset of $\mathcal{V}(\mathbb{T}^d)$, and in particular a Borel set. It
   is dense in $\mathcal{V}(\mathbb{T}^d)$.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-fourier-series-in-the-smooth-topology`(1) the Fourier coefficient of $\operatorname{div}V$ at $n$ is $2\pi i\langle
n,\widehat V(n)\rangle$, and by item (2) of that lemma a smooth function is $0$ if and only if all its Fourier coefficients are $0$.

(2) The map $V\mapsto\operatorname{div}V$ is linear and continuous, because $\|\operatorname{div}V\|_{C^k}\leq d\,\|V\|_{C^{k+1}}$. So
$\mathcal{V}(\mathbb{T}^d)$ is closed in $C^\infty(\mathbb{T}^d;\mathbb{R}^d)$, which is Polish by
{prf:ref}`prop-space-of-smooth-functions-is-polish`(2). Closed subspaces of Polish spaces are Polish ({prf:ref}`prop-polish-operations`(2)).

(3) The set $\mathcal{V}(\mathbb{T}^d)$ is closed in $C^\infty(\mathbb{T}^d;\mathbb{C}^d)$. So the first claim is
{prf:ref}`prop-compact-sets-of-real-analytic-functions`(4). Let $V\in\mathcal{V}(\mathbb{T}^d)$. By
{prf:ref}`lem-fourier-series-in-the-smooth-topology` the trigonometric polynomials $S_rV$ have values in $\mathbb{R}^d$ and tend to $V$ in
$C^\infty(\mathbb{T}^d;\mathbb{C}^d)$. They are real-analytic. The Fourier coefficients of $S_rV$ are $\widehat V(n)$ for $|n|_1\leq r$ and
$0$ for the other $n$, so $S_rV$ is divergence-free by (1).
:::

:::{prf:proposition} Flows of divergence-free fields
:label: prop-flows-of-divergence-free-fields

1. For $V\in C^\infty(\mathbb{T}^d;\mathbb{R}^d)$ there is exactly one smooth map $\mathbb{R}\times\mathbb{R}^d\to\mathbb{R}^d$,
   $(t,x)\mapsto X_t(x)$, with

   $$
     \frac{\partial}{\partial t}X_t(x)=V(\pi(X_t(x)))\quad\text{and}\quad X_0(x)=x\qquad(t\in\mathbb{R},\ x\in\mathbb{R}^d).
   $$

   We have $X_{s+t}=X_s\circ X_t$ for all $s,t\in\mathbb{R}$, and $X_t$ is a lift of $e^{tV}$ with the matrix $1$.
1. The map $C^\infty(\mathbb{T}^d;\mathbb{R}^d)\times\mathbb{R}\to\operatorname{Diff}^\infty(\mathbb{T}^d)$, $(V,t)\mapsto e^{tV}$, is
   continuous.
1. The diffeomorphisms $e^{tV}$ preserve $\lambda$ for all $t\in\mathbb{R}$ if and only if $V$ is divergence-free. So $(V,t)\mapsto e^{tV}$
   is a continuous map from $\mathcal{V}(\mathbb{T}^d)\times\mathbb{R}$ to $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$, and also to
   $\operatorname{Aut}(\mathbb{T}^d,\lambda)$ with the weak topology.
1. If $V$ is real-analytic, then the map $(t,x)\mapsto X_t(x)$ of (1) is real-analytic on $\mathbb{R}\times\mathbb{R}^d$. In particular
   $e^{tV}\in\operatorname{Diff}^\omega(\mathbb{T}^d)$ for all $t\in\mathbb{R}$.
1. Let $t\in\mathbb{R}$. The diffeomorphisms $e^{stV}$ with $0\leq s\leq1$ form a smooth isotopy from the identity to $e^{tV}$. It is an
   isotopy in $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$ if $V$ is divergence-free, and it is a real-analytic isotopy if $V$ is
   real-analytic.
:::

:::{prf:proof}
On $\mathbb{R}^d$ we write $V$ for $V\circ\pi$. Since the partial derivatives of $V$ are periodic, they are bounded, and $V$ is Lipschitz.

(1) Let $X(t,s)$ be the evolution family of the field $V$ on $\mathbb{R}^d$, which does not depend on the time, and let $X_t=X(t,0)$. This
is the only solution, because integral curves are determined by their starting points
({prf:ref}`thm-integral-curves-of-time-dependent-fields`), and $(t,x)\mapsto X_t(x)$ is smooth by {prf:ref}`thm-variational-equation`(4). By
{prf:ref}`prop-suspension-of-a-time-dependent-field`(2) and {prf:ref}`thm-evolution-family`(1) we have $X_{s+t}=X(s+t,t)\circ
X(t,0)=X_s\circ X_t$. For $m\in\mathbb{Z}^d$ the curve $t\mapsto X_t(x)+m$ is the integral curve that starts at $x+m$. So
$X_t(x+m)=X_t(x)+m$. The curve $t\mapsto\pi(X_t(x))$ is an integral curve of the vector field on $\mathbb{T}^d$ that starts at $\pi(x)$, so
it is $t\mapsto e^{tV}(\pi(x))$ ({prf:ref}`thm-maximal-integral-curves`(2)). Hence $X_t$ is a lift of $e^{tV}$.

(2) Let $V_n\to V$ in $C^\infty(\mathbb{T}^d;\mathbb{R}^d)$ and $t_n\to t$ in $\mathbb{R}$, and let $T>0$ be a number with $|t_n|\leq T$ for
all $n$ and $|t|\leq T$. Let $X^n_s$ and $X_s$ be the maps of (1) for $V_n$ and $V$. We claim that for every $\alpha\in\mathbb{N}^d$

$$
\sup_{|s|\leq T,\ x\in\mathbb{R}^d}\bigl|\partial^\alpha X^n_s(x)-\partial^\alpha X_s(x)\bigr|\to0\qquad(n\to\infty),
$$ (eq-convergence-of-flows)

where the derivatives are taken in $x$. It is enough to consider $0\leq s\leq T$, because the flow of $-V$ at the time $s$ is $X_{-s}$. We
use induction on $|\alpha|$.

Let $\alpha=0$. For fixed $x$ let $w(s)=X^n_s(x)-X_s(x)$. Then $w(0)=0$, and

$$
\begin{aligned}
|w'(s)|&\leq|V_n(X^n_s(x))-V(X^n_s(x))|+|V(X^n_s(x))-V(X_s(x))|\\
&\leq\|V_n-V\|_{C^0}+L\,|w(s)|
\end{aligned}
$$

with a Lipschitz constant $L$ of $V$. By {prf:ref}`thm-gronwall` we have $|w(s)|\leq G(0,L,\|V_n-V\|_{C^0},T)$ for $0\leq s\leq T$, with the
bound of {prf:ref}`def-gronwall-bound`. It does not depend on $x$ and tends to $0$.

Let $|\alpha|\geq1$, and suppose that {eq}`eq-convergence-of-flows` holds for all $\gamma$ with $|\gamma|<|\alpha|$. Since $X$ is smooth in
$(s,x)$, {prf:ref}`lem-partial-derivatives-of-composites`(1) for $g=V$ and $\chi=X_s$ gives

$$
\begin{aligned}
\frac{\partial}{\partial s}\,\partial^\alpha X_s&=\partial^\alpha(V\circ X_s)=DV(X_s)\,\partial^\alpha X_s+R_s,\\
R_s&=\sum_{2\leq|\beta|\leq|\alpha|}P_{\alpha,\beta}(X_s)\cdot(\partial^\beta V)\circ X_s ,
\end{aligned}
$$

and only derivatives $\partial^\gamma X_s$ with $1\leq|\gamma|<|\alpha|$ occur in $R_s$. The same holds for $V_n$ and $X^n_s$, with the
remainder $R^n_s$. For $|\gamma|\geq1$ the function $\partial^\gamma X_s(x)$ is continuous in $(s,x)$ and periodic in $x$, so it is bounded
for $0\leq s\leq T$ and $x\in\mathbb{R}^d$. The functions $\partial^\beta V$ are bounded and uniformly continuous, and $\partial^\beta
V_n\to\partial^\beta V$ uniformly. So $(\partial^\beta V_n)\circ X^n_s\to(\partial^\beta V)\circ X_s$ uniformly for $0\leq s\leq T$ and
$x\in\mathbb{R}^d$, by the case $\alpha=0$. With the hypothesis of the induction it follows that $R^n_s-R_s\to0$ uniformly. For fixed $x$
let $w(s)=\partial^\alpha X^n_s(x)-\partial^\alpha X_s(x)$. We have $w(0)=0$, because $X^n_0=X_0$, and

$$
\begin{aligned}
w'(s)={}&DV_n(X^n_s(x))\,w(s)+\bigl(DV_n(X^n_s(x))-DV(X_s(x))\bigr)\,\partial^\alpha X_s(x)\\
&+R^n_s(x)-R_s(x).
\end{aligned}
$$

Let $L'$ be an upper bound for the norms of the values of all $DV_n$. The sum of the last three terms is bounded by a number $\varepsilon_n$
that does not depend on $s$ and $x$ and tends to $0$. By {prf:ref}`thm-gronwall` we have $|w(s)|\leq G(0,L',\varepsilon_n,T)$, and this
tends to $0$. This proves {eq}`eq-convergence-of-flows`.

The function $(s,x)\mapsto\partial^\alpha(X_s(x)-x)$ is continuous and periodic in $x$. So it is uniformly continuous for $|s|\leq T$ and
$x\in\mathbb{R}^d$, and $\partial^\alpha X_{t_n}\to\partial^\alpha X_t$ uniformly. With {eq}`eq-convergence-of-flows` we get
$\partial^\alpha(X^n_{t_n}-X_t)\to0$ uniformly for every $\alpha$. By (1) and {prf:ref}`prop-smooth-topology-on-maps-of-tori`(2) this means
that $e^{t_nV_n}\to e^{tV}$.

(3) By Liouville's formula ({prf:ref}`thm-liouville-formula`)

$$
\det DX_t(x)=\exp\int_0^t\operatorname{div}V(X_s(x))\,ds\qquad(t\in\mathbb{R},\ x\in\mathbb{R}^d).
$$

If $V$ is divergence-free, then this is $1$, and $e^{tV}$ preserves $\lambda$ by {prf:ref}`lem-densities-under-diffeomorphisms-of-tori`(2).
Conversely, if all $e^{tV}$ preserve $\lambda$, then the same lemma shows that the exponential is $1$ for all $t$ and $x$. So
$\int_0^t\operatorname{div}V(X_s(x))\,ds=0$ for all $t$, and the derivative at $t=0$ is $\operatorname{div}V(x)=0$. The continuity follows
from (2) and {prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(2).

(4) By {prf:ref}`thm-fourier-coefficients-of-real-analytic-functions`(3) the function $V$ has a holomorphic extension $H\colon
S_\rho\to\mathbb{C}^d$ for some $\rho>0$, and $H$ is $\mathbb{Z}^d$-periodic. Let $0<\sigma<\rho$. By periodicity $H$ and $DH$ are bounded
on the closed strip $\overline S_\sigma$. Let $B>0$ and $L>0$ be numbers with $|H|\leq B$ and $\|DH\|\leq L$ there. Since $S_\sigma$ is
convex, $|H(z)-H(z')|\leq L\,|z-z'|$ for $z,z'\in S_\sigma$ ({prf:ref}`thm-mean-value-inequality-normed`(3)). Let $\tau=\sigma/(2B)$, and
let $\Omega$ be the open set of the $(t,z)\in\mathbb{C}\times S_{\sigma/2}$ with $|t|<\tau$. We define $Z_0(t,z)=z$ and

$$
Z_{k+1}(t,z)=z+\int_0^1t\,H(Z_k(st,z))\,ds\qquad((t,z)\in\Omega,\ k\geq0).
$$ (eq-picard-iteration-on-a-strip)

By induction $Z_k$ is defined and holomorphic on $\Omega$, and $|Z_k(t,z)-z|\leq B|t|<\sigma/2$, so that $Z_k$ has its values in $S_\sigma$.
Indeed, if this holds for $k$, then the integrand in {eq}`eq-picard-iteration-on-a-strip` is continuous in $(s,t,z)$, bounded, and
holomorphic in each of the variables $t,z_1,\dots,z_d$. Cauchy's estimates ({prf:ref}`thm-cauchy-estimates`) bound its partial derivatives
in these variables on smaller discs. So by {prf:ref}`thm-integrals-with-parameter` $Z_{k+1}$ is continuous and holomorphic in each variable,
hence holomorphic by Osgood's lemma ({prf:ref}`thm-osgood-lemma`), and the bound is clear. Moreover

$$
|Z_{k+1}(t,z)-Z_k(t,z)|\leq\frac{B\,L^k|t|^{k+1}}{(k+1)!}\qquad(k\geq0).
$$

For $k=0$ this is the bound above, and for $k\geq1$ the left-hand side is at most
$|t|\int_0^1L\,|Z_k(st,z)-Z_{k-1}(st,z)|\,ds\leq|t|\,L\int_0^1B\,L^{k-1}(s|t|)^k/k!\,ds$. So the maps $Z_k$ converge uniformly on $\Omega$
to a map $Z$, which is holomorphic ({prf:ref}`thm-limits-holomorphic-several-variables`), has its values in $S_\sigma$, because
$|Z(t,z)-z|\leq B|t|$, and satisfies $Z(t,z)=z+\int_0^1t\,H(Z(st,z))\,ds$. For $x\in\mathbb{R}^d$ and real $t$ with $|t|<\tau$ all
$Z_k(t,x)$ belong to $\mathbb{R}^d$, because $H$ has real values on $\mathbb{R}^d$. So $Z(t,x)\in\mathbb{R}^d$, and

$$
Z(t,x)=x+\int_0^tV(Z(s,x))\,ds .
$$

By {prf:ref}`thm-evolution-family`(2), for the field $V$ over the interval $(-\tau,\tau)$, we have $Z(t,x)=X_t(x)$ for $|t|<\tau$. So
$(t,x)\mapsto X_t(x)$ is real-analytic on $(-\tau,\tau)\times\mathbb{R}^d$
({prf:ref}`prop-holomorphic-extensions-of-real-analytic-functions`(1)).

Let $T>0$, and let $q$ be an integer with $q>T/\tau$. The map $Y(t,x)=(t,X_{t/q}(x))$ of $(-T,T)\times\mathbb{R}^d$ to itself is
real-analytic, and its iterate of order $q$ is $(t,x)\mapsto(t,X_t(x))$ by (1). So $(t,x)\mapsto X_t(x)$ is real-analytic on
$(-T,T)\times\mathbb{R}^d$ by {prf:ref}`prop-rules-for-real-analytic-functions`(2). In particular $X_t$ is a real-analytic lift of $e^{tV}$,
and $e^{tV}\in\operatorname{Diff}^\omega(\mathbb{T}^d)$ by {prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(4).

(5) The map $(s,u)\mapsto e^{stV}(u)$ is smooth on $\mathbb{R}\times\mathbb{T}^d$. So the claims follow from
{prf:ref}`prop-isotopies-and-isotopy-classes`(1), (3), and (4).
:::

Fields that depend periodically on the time are fields on a torus with one more coordinate. We write the points of
$\mathbb{T}^{d+1}=\mathbb{T}^d\times\mathbb{T}$ as $(u,r)$, where $r$ is the time. For $V\in C^\infty(\mathbb{T}^{d+1};\mathbb{R}^d)$ let
$(V,1)\in C^\infty(\mathbb{T}^{d+1};\mathbb{R}^{d+1})$ be the vector field with the last component $1$.

:::{prf:corollary} Return maps of periodic fields
:label: cor-return-maps-of-periodic-fields

Let $V\in C^\infty(\mathbb{T}^{d+1};\mathbb{R}^d)$. For every $t\in\mathbb{R}$ there is exactly one map
$p_t^V\colon\mathbb{T}^d\to\mathbb{T}^d$ with $e^{t(V,1)}(u,0)=(p_t^V(u),\pi(t))$ for all $u\in\mathbb{T}^d$. In particular $e^{(V,1)}$ maps
$\mathbb{T}^d\times\{0\}$ to itself by the *return map* $P_V=p_1^V$.

1. All $p_t^V$ belong to $\operatorname{Diff}^\infty(\mathbb{T}^d)$, and the maps $p_t^V$ with $0\leq t\leq1$ form a smooth isotopy from the
   identity to $P_V$. The map $C^\infty(\mathbb{T}^{d+1};\mathbb{R}^d)\to\operatorname{Diff}^\infty(\mathbb{T}^d)$, $V\mapsto P_V$, is
   continuous.
1. If $\sum_{j=1}^d\partial_jV_j=0$, then all $p_t^V$ preserve the Haar measure of $\mathbb{T}^d$. So $P_V$ is isotopic to the identity in
   $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$.
1. If $V$ is real-analytic, then all $p_t^V$ are real-analytic diffeomorphisms, and the isotopy of (1) is real-analytic.
:::

:::{prf:proof}
Let $X_t$ be the lift of $e^{t(V,1)}$ of {prf:ref}`prop-flows-of-divergence-free-fields`(1), on
$\mathbb{R}^{d+1}=\mathbb{R}^d\times\mathbb{R}$. The last component of $X_t(x,a)$ is $a+t$, because its derivative in $t$ is $1$. So
$X_t(x,a)=(q_t(x,a),a+t)$ with a smooth map $q_t$. The map $x\mapsto q_t(x,0)$ commutes with the translations by the elements of
$\mathbb{Z}^d$. So it is a lift of a map $p_t^V$ with the required property, and this map is unique.

(1) The map $X_t$ is a diffeomorphism with the inverse $X_{-t}$, and it maps $\mathbb{R}^d\times\{0\}$ onto $\mathbb{R}^d\times\{t\}$. So
$x\mapsto q_t(x,0)$ is a smooth bijection of $\mathbb{R}^d$ with the smooth inverse $y\mapsto q_{-t}(y,t)$. By
{prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(3) we have $p_t^V\in\operatorname{Diff}^\infty(\mathbb{T}^d)$. The map $(t,u)\mapsto
p_t^V(u)$ is the first component of the smooth map $(t,u)\mapsto e^{t(V,1)}(u,0)$, so it is smooth, and $p_0^V=\mathrm{id}$. By
{prf:ref}`prop-isotopies-and-isotopy-classes`(1) we have a smooth isotopy. Let $V_n\to V$. Then $(V_n,1)\to(V,1)$, and $e^{(V_n,1)}\to
e^{(V,1)}$ in $\operatorname{Diff}^\infty(\mathbb{T}^{d+1})$ by {prf:ref}`prop-flows-of-divergence-free-fields`(2). We obtain $P_V$ from
$e^{(V,1)}$ by composition with the smooth maps $u\mapsto(u,0)$ and $(u,r)\mapsto u$. So $P_{V_n}\to P_V$ by
{prf:ref}`thm-diffeomorphisms-form-an-open-set`(1).

(2) The divergence of $(V,1)$ is $\sum_{j\leq d}\partial_jV_j=0$. By {prf:ref}`prop-flows-of-divergence-free-fields`(3) and
{prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(3) the determinant of $DX_t$ is constant with the value $1$ or
$-1$. The last row of the matrix of $DX_t(x,0)$ is $(0,\dots,0,1)$. So this determinant is the determinant of the derivative of $x\mapsto
q_t(x,0)$, and $p_t^V$ preserves the Haar measure by {prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(3).

(3) If $V$ is real-analytic, then so are $(V,1)$ and, by {prf:ref}`prop-flows-of-divergence-free-fields`(4), the map $(t,x)\mapsto
q_t(x,0)$. The claim follows from {prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(4).
:::

(sec-diffeomorphisms-with-lifts-to-a-strip)=
## Diffeomorphisms with lifts to a strip

By {prf:ref}`thm-density-of-real-analytic-diffeomorphisms-of-tori`(3) the group $\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$ is not a
Polish group with the $C^\infty$ topology if $d\geq2$. But it is the union of an increasing sequence of Polish spaces with finer topologies.
For these spaces the width of the strip on which the lifts extend is prescribed.

For $\rho>0$ let $\mathcal{O}_\rho$ be the real vector space of the continuous $\mathbb{Z}^d$-periodic maps $w\colon\overline
S_\rho\to\mathbb{C}^d$ that are holomorphic on $S_\rho$ and have values in $\mathbb{R}^d$ on $\mathbb{R}^d$, with the norm
$\|w\|_\rho=\sup_{z\in\overline S_\rho}|w(z)|$, which is finite because $w$ is periodic. For $w\in\mathcal{O}_\rho$ let
$[w]_\rho=\min_{k\in\mathbb{Z}^d}\|w+k\|_\rho$. The minimum exists, because $\|w+k\|_\rho\geq|k|-\|w\|_\rho$. An element of
$\mathcal{O}_\rho$ is determined by its values on $\mathbb{R}^d$ ({prf:ref}`lem-holomorphic-functions-vanishing-at-real-points`(1)).

:::{prf:definition} Diffeomorphisms with lifts to a strip
:label: def-diffeomorphisms-with-lifts-to-a-strip

Let $\rho>0$. The set $\mathcal{A}_\rho(\mathbb{T}^d)$ consists of the $f\in\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$ such that the
periodic parts of the lifts of $f$ and of $f^{-1}$ are restrictions of elements of $\mathcal{O}_\rho$. For
$f\in\mathcal{A}_\rho(\mathbb{T}^d)$ let $u_f$ and $v_f$ be the elements of $\mathcal{O}_\rho$ that extend the periodic parts of a lift of
$f$ and of a lift of $f^{-1}$. They are determined up to the addition of elements of $\mathbb{Z}^d$. Let $d_\rho(f,g)=1$ if $f$ and $g$ have
different matrices, and otherwise let

$$
d_\rho(f,g)=\min\bigl(1,\ [u_f-u_g]_\rho+[v_f-v_g]_\rho\bigr).
$$
:::

The function $[\cdot]_\rho$ satisfies the triangle inequality, and $[w]_\rho=0$ only if $w$ is a constant in $\mathbb{Z}^d$. So $d_\rho$ is
a metric. The triangle inequality $d_\rho(f,h)\leq d_\rho(f,g)+d_\rho(g,h)$ is clear if $g$ does not have the matrix of $f$ or not that of
$h$, because then one of the terms on the right is $1$.

:::{prf:proposition} Polish spaces of diffeomorphisms with lifts to a strip
:label: prop-diffeomorphisms-with-lifts-to-a-strip

Let $\rho>0$.

1. The metric space $\mathcal{A}_\rho(\mathbb{T}^d)$ is complete and separable. So it is a Polish space.
1. The inclusion of $\mathcal{A}_\rho(\mathbb{T}^d)$ in $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$ is continuous, and it takes Borel
   sets to Borel sets. The map $f\mapsto f^{-1}$ is an isometry of $\mathcal{A}_\rho(\mathbb{T}^d)$ onto itself.
1. If $0<\rho'\leq\rho$, then $\mathcal{A}_\rho(\mathbb{T}^d)\subseteq\mathcal{A}_{\rho'}(\mathbb{T}^d)$, and $d_{\rho'}\leq d_\rho$ on
   $\mathcal{A}_\rho(\mathbb{T}^d)$. The union of the sets $\mathcal{A}_{1/m}(\mathbb{T}^d)$ with $m\geq1$ is
   $\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$.
1. If $d\geq2$, then $\mathcal{A}_\rho(\mathbb{T}^d)$ is not closed under composition. So it is not a group.
:::

:::{prf:proof}
The space $\mathcal{O}_\rho$ is a separable Banach space. It is complete, because a uniform limit of continuous periodic maps is continuous
and periodic, it is holomorphic on $S_\rho$ if the maps are ({prf:ref}`thm-limits-holomorphic-several-variables`), and it is real on
$\mathbb{R}^d$ if they are. It is separable, because continuous periodic maps on $\overline S_\rho$ are continuous maps on the compact
metrizable space $\mathbb{T}^d\times[-\rho,\rho]^d$, and the space of these maps with the topology of uniform convergence is separable
({prf:ref}`thm-compact-open-metrizable`(4) and {prf:ref}`thm-compact-open-compact-convergence`(3)), and so are its subspaces
({prf:ref}`thm-separable-metric-spaces`).

(1) For $A\in\operatorname{GL}_d(\mathbb{Z})$ let $\mathcal{A}^A$ be the set of the elements of $\mathcal{A}_\rho(\mathbb{T}^d)$ with the
matrix $A$. The pairs $(u_f,v_f)$, for all $f\in\mathcal{A}^A$ and all choices of the lifts, form a subspace of the separable metric space
$\mathcal{O}_\rho\times\mathcal{O}_\rho$, and the map $(u_f,v_f)\mapsto f$ of this subspace onto $\mathcal{A}^A$ is continuous, because
$d_\rho(f,g)\leq\|u_f-u_g\|_\rho+\|v_f-v_g\|_\rho$. So $\mathcal{A}^A$ is separable ({prf:ref}`prop-separable-pseudometrizable`(4)), and
$\mathcal{A}_\rho(\mathbb{T}^d)$ is the union of these countably many sets.

Let $(f_n)$ be a Cauchy sequence. We show that a subsequence converges. After passing to a subsequence we may suppose that
$d_\rho(f_n,f_{n+1})<2^{-n}$ for all $n\geq1$. So all $f_n$ have the same matrix $A$. We choose the lifts one after the other in such a way
that $u_n=u_{f_n}$ and $v_n=v_{f_n}$ satisfy $\|u_n-u_{n+1}\|_\rho+\|v_n-v_{n+1}\|_\rho<2^{-n}$. Then $u_n\to u$ and $v_n\to v$ in
$\mathcal{O}_\rho$. The maps $F_n(x)=Ax+u_n(x)$ and $G_n(x)=A^{-1}x+v_n(x)$ converge uniformly on $\mathbb{R}^d$ to $F(x)=Ax+u(x)$ and
$G(x)=A^{-1}x+v(x)$. The maps $F$ and $G$ are lifts of continuous maps $f$ and $g$ of $\mathbb{T}^d$
({prf:ref}`prop-lifts-of-maps-of-tori`(1)), and they are real-analytic, because $u$ and $v$ are holomorphic on $S_\rho$. The map $F_n\circ
G_n$ is a lift of $f_n\circ f_n^{-1}=\mathrm{id}$. So $F_n(G_n(x))=x+c_n$ with $c_n\in\mathbb{Z}^d$. Since $F$ is uniformly continuous, we
have $F_n(G_n(x))\to F(G(x))$ for every $x$. So $(c_n)$ converges to an element $c$ of $\mathbb{Z}^d$, and $F(G(x))=x+c$. Hence $f\circ
g=\mathrm{id}$, and in the same way $g\circ f=\mathrm{id}$. So $f$ is a real-analytic diffeomorphism with the inverse $g$
({prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(1) and (4)). Moreover $f_n\to f$ uniformly, so $f$ preserves $\lambda$, because the
homeomorphisms that preserve $\lambda$ form a closed subset of $H(\mathbb{T}^d)$ ({prf:ref}`prop-homeomorphisms-as-automorphisms`(2)).
Therefore $f\in\mathcal{A}_\rho(\mathbb{T}^d)$, and we can choose $u_f=u$ and $v_f=v$. So
$d_\rho(f_n,f)\leq\|u_n-u\|_\rho+\|v_n-v\|_\rho\to0$. A Cauchy sequence with a convergent subsequence converges.

(2) Let $d_\rho(f_n,f)\to0$. For large $n$ the matrices of $f_n$ and $f$ are equal, and for suitable lifts $\|u_{f_n}-u_f\|_\rho\to0$. By
{prf:ref}`prop-derivative-estimates-on-strips`(2) the periodic parts converge in $C^\infty(\mathbb{T}^d;\mathbb{C}^d)$. So $f_n\to f$ in
$\operatorname{Diff}^\infty(\mathbb{T}^d)$ by {prf:ref}`prop-smooth-topology-on-maps-of-tori`(2). Since the inclusion is injective and
continuous between Polish spaces, it takes Borel sets to Borel sets ({prf:ref}`thm-lusin-souslin` and
{prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(1)). The inversion interchanges $u_f$ and $v_f$, and it takes
diffeomorphisms with different matrices to diffeomorphisms with different matrices.

(3) The restrictions to $\overline S_{\rho'}$ of the elements of $\mathcal{O}_\rho$ belong to $\mathcal{O}_{\rho'}$, and the norms do not
increase. This proves the first claim. Let $f\in\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$. By
{prf:ref}`lem-lifts-of-diffeomorphisms-of-tori`(4) the periodic parts of the lifts of $f$ and $f^{-1}$ are real-analytic. By
{prf:ref}`thm-fourier-coefficients-of-real-analytic-functions`(3) they have $\mathbb{Z}^d$-periodic holomorphic extensions to $S_\sigma$ for
some $\sigma>0$. If $1/m<\sigma$, their restrictions to $\overline S_{1/m}$ belong to $\mathcal{O}_{1/m}$. So
$f\in\mathcal{A}_{1/m}(\mathbb{T}^d)$.

(4) For $\zeta\in\mathbb{C}$ with $|\operatorname{Im}\zeta|\leq\rho$ let

$$
a(\zeta)=\sum_{n=1}^\infty\frac{e^{-2\pi\rho n}}{n^2}\cos(2\pi n\zeta),\qquad b(\zeta)=\cos(2\pi\zeta).
$$

Since $|\cos(2\pi n\zeta)|\leq e^{2\pi n|\operatorname{Im}\zeta|}\leq e^{2\pi\rho n}$, the series converges uniformly. So $a$ is continuous
on the closed strip and holomorphic on the open strip, it has the period $1$, and it is real on $\mathbb{R}$. Let $f$ and $g$ be the maps of
$\mathbb{T}^d$ with the lifts

$$
F(x)=x+a(x_1)\,\varepsilon_2,\qquad G(x)=x+b(x_2)\,\varepsilon_1 .
$$

Their inverses have the lifts $x-a(x_1)\,\varepsilon_2$ and $x-b(x_2)\,\varepsilon_1$, and the determinants of $DF$ and $DG$ are $1$. So $f$
and $g$ belong to $\mathcal{A}_\rho(\mathbb{T}^d)$. The second component of the periodic part of the lift $F\circ G$ of $f\circ g$ is the
function $x\mapsto a(x_1+b(x_2))$. Suppose that $f\circ g\in\mathcal{A}_\rho(\mathbb{T}^d)$. Then there is a function $C$ that is
holomorphic on the open set of the $(\zeta,\eta)\in\mathbb{C}^2$ with $|\operatorname{Im}\zeta|<\rho$ and $|\operatorname{Im}\eta|<\rho$,
with $C(\zeta,\eta)=a(\zeta+b(\eta))$ for real $\zeta$ and $\eta$. For $d>2$ one obtains it by setting the other coordinates equal to $0$.
Let $O$ be the open set of the $(\zeta,\eta)$ in this set for which also $|\operatorname{Im}(\zeta+b(\eta))|<\rho$. By
{prf:ref}`lem-holomorphic-functions-vanishing-at-real-points`(1) the equation $C(\zeta,\eta)=a(\zeta+b(\eta))$ holds on every connected
component of $O$ that contains a real point.

For $s\in\mathbb{R}$ we have $b(\frac14-is)=\sin(2\pi is)=i\sinh(2\pi s)$. We choose $s_1>0$ with $s_1<\rho$ and $\sinh(2\pi s_1)<\rho$, and
for $0\leq\tau\leq1$ let $s_\tau\geq0$ be the number with $\sinh(2\pi s_\tau)=\tau\sinh(2\pi s_1)$. Let

$$
\kappa(\tau)=\bigl(i\tau(\rho-\sinh(2\pi s_1)),\ \tfrac14-is_\tau\bigr)\qquad(0\leq\tau\leq1).
$$

This is a continuous curve in the domain of $C$, because $0<\rho-\sinh(2\pi s_1)<\rho$ and $s_\tau\leq s_1<\rho$. The value of
$\zeta+b(\eta)$ at $\kappa(\tau)$ is $i\tau\rho$. So $\kappa(\tau)\in O$ for $0\leq\tau<1$, and $\kappa(0)=(0,\frac14)$ is real. Hence

$$
\frac{\partial C}{\partial\zeta}(\kappa(\tau))=a'(i\tau\rho)=-2\pi i\sum_{n=1}^\infty\frac{e^{-2\pi\rho n}}n\,\sinh(2\pi n\tau\rho)\qquad(0\leq\tau<1).
$$

As $\tau\to1$, the left-hand side tends to $\frac{\partial C}{\partial\zeta}(\kappa(1))$. But the terms of the sum on the right are positive
and increase to $\frac1{2n}(1-e^{-4\pi\rho n})$, and the sum of these numbers over $n$ is infinite. So the absolute value of the right-hand
side tends to infinity. This is a contradiction, and $f\circ g\notin\mathcal{A}_\rho(\mathbb{T}^d)$.
:::

By (3) and (4) the sets $\mathcal{A}_\rho(\mathbb{T}^d)$ are adapted to statements about single diffeomorphisms and about continuous
families of them. The group structure is seen only in their union.

% history

In 1958 Grauert {cite:p}`Grauert1958` proved that real-analytic manifolds have real-analytic embeddings in the spaces $\mathbb{R}^k$, and
that smooth functions on them can be approximated by real-analytic functions. Kriegl and Michor (Lemma 42.7, pp. 442–443 of
{cite}`KrieglMichor1997`) deduce the density of the real-analytic maps from these two results, by means of a tubular neighbourhood.

Leslie {cite:p}`Leslie1967` gave the group of the diffeomorphisms of a manifold a differentiable structure in 1967. Kriegl and Michor report
that his treatment, and others of that kind, needed inverse function theorems that were made for the purpose (introduction to Chapter IX, p.
430 of {cite}`KrieglMichor1997`). Ebin and Marsden studied groups of diffeomorphisms in connection with the motion of an incompressible
fluid. They proved that, on a compact orientable manifold without boundary with a smooth volume element, the group of the diffeomorphisms
that preserve the orientation is the product of the group of those that preserve the volume element and of the convex space of all volume
elements with the same total volume. So the second group is a deformation retract of the first (Theorem 5.1, p. 115 of
{cite}`EbinMarsden1970`). They extended this to manifolds with boundary (Theorem 8.6, p. 126 of {cite}`EbinMarsden1970`). The decomposition
is a diffeomorphism for a structure that is defined by Sobolev spaces; they report that Omori {cite:p}`Omori1970` had proved that it is a
homeomorphism (p. 103 of {cite}`EbinMarsden1970`). We have not seen Omori's paper. The proof of Ebin and Marsden uses the method by which
Moser {cite:p}`Moser1965` had shown that the diffeomorphisms act transitively on these volume elements, as they say (p. 115 of
{cite}`EbinMarsden1970`): it integrates a vector field that depends on the time. Kriegl and Michor prove the decomposition, for a compact
orientable manifold with a volume form of total mass $1$, in their calculus for infinite-dimensional spaces, where the vector field is found
with the theorem of Hodge (Theorem 43.7, p. 459 of {cite}`KrieglMichor1997`). On a torus the triangular map takes the place of this step on
this page.

The monograph of Kriegl and Michor also contains the theorem that the diffeomorphisms of a smooth manifold form a Lie group in a calculus
for infinite-dimensional spaces, whose exponential map is the flow at time $1$ (Theorem 43.1, pp. 454–455 of {cite}`KrieglMichor1997`), and
the corresponding theorem for the real-analytic diffeomorphisms of a compact real-analytic manifold, which have a topology of their own
there (Theorem 43.4, p. 458 of {cite}`KrieglMichor1997`). The terms isotopy and diffeotopy and the $C^\infty$ topology on spaces of maps are
explained in the lectures of Benedetti {cite:p}`Benedetti2021`.

In smooth ergodic theory the group is used as a Polish space of dynamical systems. Foreman and Weiss (Section 4.2.2, p. 2615 of
{cite}`ForemanWeiss2022`) recall that the diffeomorphisms of a compact manifold that preserve a smooth volume form a closed set, which is
therefore a Polish space, before they show that the isomorphism relation of the diffeomorphisms of the two-dimensional torus that preserve
the area is not a Borel set. For real-analytic diffeomorphisms Banerjee {cite:p}`Banerjee2017`, on the two-dimensional torus, and Banerjee
and Kunde {cite:p}`BanerjeeKunde2019`, on tori of higher dimension as well, worked with the diffeomorphisms whose lifts extend to a complex
strip of a fixed width, with a distance that is defined by the lifts, in constructions by successive conjugations.

Lupini (Section 8 of {cite}`LupiniFiveTorus2026`) proved that the isotopy classes of real-analytic diffeomorphisms of the five-dimensional
torus that preserve the Haar measure are relatively open and therefore Borel (Lemma 8.1), with the straight path of lifts and the correction
by the triangular map. He also noted that the diffeomorphisms with lifts to a closed strip form a Polish space (Remark 8.2), and he used the
space of the divergence-free fields on the three-dimensional torus and the return maps of periodic fields (Section 5.5, Lemma 5.2). That
work is a preprint and has not been refereed.

% formalisation-note

The formalisation links on this page point to Mathlib (by the Mathlib community) and to Tau Ceti (by the Tau Ceti contributors). In Mathlib,
diffeomorphisms are defined in `Mathlib/Geometry/Manifold/Diffeomorph.lean`. Tau Ceti contains the topology of uniform convergence of all
partial derivatives in charts on the set of the diffeomorphisms of a compact manifold (`TauCeti/Geometry/Diffeomorphism/Topology.lean`), the
continuity of the composition and of the inversion (`Composition.lean` and `Inversion.lean` in the same directory), paths that are given by
smooth families, and the quotient by the path component of the identity (`MappingClassGroup.lean`). It also contains the retraction of the
group of the diffeomorphisms of a circle onto the rotations and reflections (`AddCircle.lean`), the convergence of the Fourier series of a
smooth function on a torus with all derivatives (`TauCeti/Analysis/Fourier/Torus/Smooth.lean`), and the invariance of the volume under flows
of fields without divergence on a vector space (`TauCeti/Dynamics/Flow/Volume.lean`). The code does not cover the openness of the set of the
diffeomorphisms, the Polish topology, the real-analytic diffeomorphisms and their density, the retraction onto the diffeomorphisms that
preserve the Haar measure, the comparison of the isotopy classes, the continuous dependence of the flow on the field, or the diffeomorphisms
with lifts to a strip.
