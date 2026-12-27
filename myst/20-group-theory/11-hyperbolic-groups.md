(sec-hyperbolic-groups)=
# Hyperbolic groups and patterns of geodesics

Gromov-hyperbolic spaces are the geodesic spaces whose geodesic triangles are thin, and
hyperbolic groups are the finitely generated groups whose Cayley graphs are hyperbolic.
Quasi-geodesics in a hyperbolic space stay close to geodesics, so hyperbolicity is a
quasi-isometry invariant and quasiconvex subgroups are quasi-isometrically embedded. The
fundamental groups of closed hyperbolic manifolds are hyperbolic; in dimension three they are
large. Pattern rigidity recognises an isometry of hyperbolic space from the way it moves a
symmetric pattern of geodesics.

:::{prf:definition} Hyperbolic spaces and groups
:label: def-gromov-hyperbolic

Let $(X,d)$ be a metric space. The *Gromov product* of $x,y\in X$ with respect
to $p\in X$ is $(x,y)_p=\frac12\bigl(d(x,p)+d(y,p)-d(x,y)\bigr)$. For $\delta\geq0$,
$X$ is *$\delta$-hyperbolic* if
$(x,y)_p\geq\min\bigl((x,z)_p,(y,z)_p\bigr)-\delta$ for all $x,y,z,p\in X$, and *hyperbolic* if it is
$\delta$-hyperbolic for some $\delta$. A finitely generated group is *hyperbolic*
if one of its Cayley graphs is hyperbolic, and a hyperbolic group is
*elementary* if it is virtually cyclic. A
*$(\lambda,\varepsilon)$-quasi-geodesic* in $X$ is a
$(\lambda,\varepsilon)$-quasi-isometric embedding of an interval of $\mathbb R$
({prf:ref}`def-quasi-isometry`). If $X$ is geodesic, the *quasiconvex hull*
of a subset $Y$ is the union of all geodesics with end-points in $Y$, and $Y$ is
*$R$-quasiconvex* if its quasiconvex hull lies in the closed $R$-neighbourhood
of $Y$, and *quasiconvex* if it is $R$-quasiconvex for some $R<\infty$. A subgroup of a hyperbolic group is
*quasiconvex* if it is a quasiconvex subset of a Cayley graph of the group. A subgroup $H$ of a group $G$
is *malnormal* if $gHg^{-1}\cap H=\{1\}$ for every $g\in G\setminus H$.
:::

:::{prf:theorem} Morse lemma
:label: thm-morse-lemma

For all $\delta\geq0$, $\lambda\geq1$, and $\varepsilon\geq0$ there is a constant
$D=D(\lambda,\varepsilon,\delta)$ such that, if $X$ is a $\delta$-hyperbolic geodesic
space, the image of every $(\lambda,\varepsilon)$-quasi-geodesic $f\colon[a,b]\to X$
lies within Hausdorff distance $D$ of every geodesic segment from $f(a)$ to $f(b)$.
:::

:::{prf:theorem}
:label: thm-hyperbolicity-qi-invariant

Let $X$ and $X'$ be geodesic metric spaces and $f\colon X'\to X$ a quasi-isometric
embedding. If $X$ is hyperbolic, then so is $X'$. In particular, a finitely
generated group quasi-isometric to a hyperbolic group is hyperbolic, and every Cayley
graph of a hyperbolic group, with respect to a finite generating set, is hyperbolic.
:::

:::{prf:proof}

The Cayley graph of a group with respect to a finite
generating set is a geodesic space, and the inclusion of the group with its word
metric is a quasi-isometry onto it, since every point of the graph lies within
distance $\frac12$ of a vertex ({prf:ref}`def-word-metric`). A quasi-isometry
between finitely generated groups, composed with these inclusions and with a
quasi-isometry in the opposite direction, gives a quasi-isometric embedding of one
Cayley graph in the other; and by {prf:ref}`prop-word-metrics-equivalent` the
Cayley graphs of one group with respect to two finite generating sets are
quasi-isometric. The first assertion then gives the other two.
:::

:::{prf:theorem}
:label: thm-quasiconvex-subgroups

A quasiconvex subgroup $H$ of a hyperbolic group $G$ is quasi-isometrically embedded in
$G$ and is itself hyperbolic.
:::

:::{prf:theorem}
:label: thm-negatively-curved-hyperbolic

The fundamental group of a compact Riemannian manifold of negative sectional curvature
is hyperbolic. In
particular, the fundamental group of a closed hyperbolic manifold, a compact
Riemannian manifold of constant sectional curvature $-1$, is hyperbolic.
:::

:::{prf:theorem} Virtual fibering
:label: thm-agol-virtual-fibering

Let $M$ be a closed hyperbolic $3$-manifold. Then $M$ has a finite-sheeted cover that
fibres over the circle, and $\pi_1(M)$ is LERF and *large*: it has a
finite-index subgroup that surjects onto the free group $\mathbb Z*\mathbb Z$.
:::

:::{prf:definition} Symmetric patterns of geodesics
:label: def-symmetric-pattern

A *symmetric pattern of geodesics* in $\mathbb H^n$ is a countable collection
$\Sigma$ of geodesics such that the group of isometries of $\mathbb H^n$ that preserve
$\Sigma$ is a cocompact lattice in $\operatorname{Isom}(\mathbb H^n)$, the stabiliser of
each geodesic of $\Sigma$ in it acts on that geodesic with compact quotient, and
there are only finitely many geodesics of $\Sigma$ modulo this group. For geodesics $g$
and $g'$ let $\delta(g,g')$ be the infimal distance between a point of $g$ and a point
of $g'$. For sets $S_1,S_2$ with functions $\delta_j\colon S_j\times S_j\to[0,\infty)$, a
map $\phi\colon S_1\to S_2$ is *uniformly proper* with respect to
$(\delta_1,\delta_2)$ if there is a function $p\colon\mathbb N\to\mathbb N$ such that
$\delta_1(s,s')\leq n$ implies $\delta_2(\phi(s),\phi(s'))\leq p(n)$ and
$\delta_2(\phi(s),\phi(s'))\leq n$ implies $\delta_1(s,s')\leq p(n)$, for all
$s,s'\in S_1$ and $n\in\mathbb N$; a map between sets of geodesics is uniformly proper
if it is so with respect to $(\delta,\delta)$. A set of geodesics has *bounded
geometry* if every point of $\mathbb H^n$ is within some uniform distance of one of
them.
:::

:::{prf:theorem} Pattern rigidity
:label: thm-schwartz-pattern-rigidity

Let $n\geq3$, let $\Sigma_1$ and $\Sigma_2$ be symmetric patterns of geodesics in
$\mathbb H^n$, and let $G_j\subseteq\Sigma_j$ have bounded geometry, for $j=1,2$. Then
every uniformly proper bijection from $G_1$ to $G_2$ is induced by an isometry of
$\mathbb H^n$.
:::

% history

Dehn solved the word problem and the conjugacy problem for surface groups with arguments from
the geometry of the hyperbolic plane ({cite}`Dehn1911`; {cite}`Dehn1912`). Cannon showed in 1984
that these solutions have simple geometric interpretations, and that they hold for all cocompact
discrete groups of isometries of hyperbolic space {cite:p}`Cannon1984`. Gromov introduced
hyperbolic groups in a long essay of 1987, with several equivalent definitions, and with the
fundamental groups of closed negatively curved manifolds among the examples
{cite:p}`Gromov1987`. The definition by thin triangles is attributed by Gromov to Rips, as Druţu
and Kapovich report (Section 11.1 of {cite}`DrutuKapovich2018`).

The Morse lemma has a longer history, which Druţu and Kapovich describe (Remark 11.41 of
{cite}`DrutuKapovich2018`). Morse proved in 1924 that on a closed surface of genus greater than
one the geodesics of two metrics stay close to each other in the universal cover
{cite:p}`Morse1924`. Mostow gave a version for quasi-geodesics in symmetric spaces of negative
curvature {cite:p}`Mostow1973`, and Gromov proved it for hyperbolic geodesic spaces in general
{cite:p}`Gromov1987`.

Thurston asked in 1982 whether every closed hyperbolic $3$-manifold has a finite cover that
fibres over the circle {cite:p}`Thurston1982`. Agol answered this in 2013, together with the
virtual Haken conjecture of Waldhausen {cite:p}`Agol2013`. The proof shows that hyperbolic
groups that act properly and cocompactly on cube complexes of non-positive curvature are
virtually special, and rests on the immersed surfaces of Kahn and Markovic
{cite:p}`KahnMarkovic2012` and on the work of Wise and others on cube complexes.
{prf:ref}`thm-schwartz-pattern-rigidity` was proved by Schwartz in 1997, as a version of
Mostow's rigidity theorem without equivariance, and was used there to classify pseudo-Anosov
automorphisms of surface groups by the large scale geometry of their orbits
{cite:p}`Schwartz1997`.

The definitions follow the book of Druţu and Kapovich {cite:p}`DrutuKapovich2018`. The
invariance under quasi-isometry, {prf:ref}`thm-hyperbolicity-qi-invariant`, is taken from the
book of Bridson and Haefliger {cite:p}`BridsonHaefliger1999`; the argument for its consequences
for groups was written for this text.
