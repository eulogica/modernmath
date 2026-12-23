(sec-pestov)=
# Pestov's theorems

The order-preserving bijections of the rationals and the orientation-preserving homeomorphisms
of an interval form extremely amenable groups. The second fact gives an explicit description of
the nontrivial universal minimal flow of a non-locally compact group.

:::{prf:theorem} Automorphisms of the rationals and homeomorphisms of the interval
:label: thm-pestov-ea

The group $\mathrm{Aut}(\mathbb{Q},<)$ of order-preserving bijections of the
rationals, with the topology of pointwise convergence, and the group
$\mathrm{Homeo}_+[0,1]$ of orientation-preserving homeomorphisms of the unit
interval, with the compact-open topology, are extremely amenable
({prf:ref}`def-ea`).
:::

:::{prf:remark}
:label: rem-pestov-ramsey

Extreme amenability of $\mathrm{Aut}(\mathbb{Q},<)$ is a consequence of the
finite Ramsey theorem. This is the prototype of the
Kechris–Pestov–Todorcevic correspondence of [](#sec-kpt).
:::

:::{prf:theorem} Homeomorphisms of the circle
:label: thm-pestov-circle

The universal minimal flow of $\mathrm{Homeo}_+(\mathbb{S}^1)$ is the circle
$\mathbb{S}^1$ with the natural action.
:::

:::{prf:proof}
*Idea.* The stabiliser of a point $\theta\in\mathbb{S}^1$ is isomorphic to
$\mathrm{Homeo}_+[0,1]$, hence extremely amenable by
{prf:ref}`thm-pestov-ea`. If $X$ is a $\mathrm{Homeo}_+(\mathbb{S}^1)$-flow,
the stabiliser therefore fixes a point $x'\in X$, and one checks that
$g\theta\mapsto gx'$ is a well-defined continuous $G$-map
$\mathbb{S}^1\to X$. Since $\mathbb{S}^1$ is minimal, it maps onto every
minimal flow.
:::

:::{figure} ../../figures/pestov-circle.svg
:name: fig-pestov-circle
:figclass: enc-figure
:alt: The circle cut at a point theta becomes an interval, and the map from the circle to a flow X sending g theta to g x'
:width: 100%

The idea of the proof of {prf:ref}`thm-pestov-circle`. (a) Cutting the circle at $\theta$ turns the orientation-preserving homeomorphisms that fix $\theta$ into the increasing homeomorphisms of an interval, so the stabiliser of $\theta$ is isomorphic to $\mathrm{Homeo}_+[0,1]$. (b) The stabiliser fixes a point $x'$ of a flow $X$, and $g\theta\mapsto gx'$ is a $G$-map $\mathbb{S}^1\to X$. Since $\mathbb{S}^1$ is minimal, it maps onto every minimal flow.
:::

:::{prf:remark} Spaces of higher dimension
:label: rem-uspenskij

The circle cannot be replaced here by the Hilbert cube
or by a compact manifold of dimension greater than one, since the action of a topological group on its universal minimal
flow is never 3-transitive.
:::

% history

{prf:ref}`thm-pestov-ea` and {prf:ref}`thm-pestov-circle` are due to Pestov, in a paper that was
circulated in 1996 and published in 1998 {cite:p}`Pestov1998`. It started from a problem of
Ellis on the greatest ambit, for which an extremely amenable group is a counterexample
({prf:ref}`rem-ellis-problem`). Its main theorem is more general than the first part of
{prf:ref}`thm-pestov-ea`: a group of automorphisms of an infinite linearly ordered set that acts
transitively on the $n$-element subsets for each $n$ is extremely amenable in the topology of
pointwise convergence (Theorem 5.4 of {cite}`Pestov1998`). The proof there uses the infinite
Ramsey theorem. The homeomorphism groups of the interval and of the line are treated as groups
of automorphisms of their own orders, since the compact-open topology is coarser than pointwise
convergence on the discrete set (Theorem 6.2 of {cite}`Pestov1998`). In the monograph of 2006
Pestov notes that extreme amenability of $\mathrm{Aut}(\mathbb{Q},<)$ is equivalent to Ramsey's
theorem for finite sets (Remark 2.3.4 of {cite}`Pestov2006`).

The description of the universal minimal flow of $\mathrm{Homeo}_+(\mathbb{S}^1)$ was, as Pestov
writes, possibly the first explicit one of its kind; Glasner and Weiss call it the first
nontrivial example of a metrizable universal minimal flow {cite:p}`GlasnerWeiss2002`. Pestov
asked at the end of the paper of 1998 whether the Hilbert cube plays the same part for its own
homeomorphism group. Uspenskij answered in the negative in 2000, by the theorem on 3-transitive
actions of [](#sec-maximal-chains), which also excludes the compact manifolds of dimension
greater than one {cite:p}`Uspenskij2000`.
