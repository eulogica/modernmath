(sec-flows)=
# Flows

Abstract topological dynamics studies continuous actions of topological groups
on compact spaces. The basic objects and morphisms are the following.

:::{prf:definition} Flow
:label: def-flow

Let $G$ be a topological group. A *$G$-flow* is a nonempty compact space $X$
together with a continuous action $G\times X\to X$, $(g,x)\mapsto gx$. If $X$ and $Y$
are $G$-flows, a *$G$-map* is a continuous map $\varphi\colon X\to Y$ such
that $\varphi(gx)=g\varphi(x)$ for all $g\in G$ and $x\in X$. A *subflow* of
$X$ is a nonempty closed $G$-invariant subset of $X$. A $G$-flow $Y$ is a
*factor* of $X$ if there is a surjective $G$-map $X\to Y$, and $X$ and $Y$ are
*isomorphic* if there is a bijective $G$-map $X\to Y$. Flows are nonempty; the empty space has neither a minimal
subflow nor a fixed point.
:::

:::{prf:remark}
:label: rem-flow-terminology

By compactness, the inverse of a bijective $G$-map is continuous, so
isomorphic flows are isomorphic in every reasonable sense. Flows are also
called compact $G$-spaces, $G$-systems, or dynamical systems.
:::

:::{prf:example}
:label: ex-flows

1. A compact group $G$ acting on itself by left translation.
2. A $\mathbb{Z}$-flow is the same thing as a compact space together with a
   homeomorphism $T$, the action being $(n,x)\mapsto T^n x$.
3. The group $\mathrm{Homeo}_+(\mathbb{S}^1)$ of orientation-preserving
   homeomorphisms of the circle, with the compact-open topology, acting on
   $\mathbb{S}^1$; see [](#sec-pestov).
4. The group $S_\infty$ of all permutations of $\mathbb{N}$ acting on the space
   of linear orders on $\mathbb{N}$; see [](#sec-glasner-weiss).
:::

% history

Topological dynamics goes back to Poincaré, who brought topological methods to the study of
ordinary differential equations, and to Birkhoff, who developed it systematically, as Gottschalk
recounts {cite:p}`Gottschalk1958`. Birkhoff's first paper on it is of 1912
{cite:p}`Birkhoff1912`, and the general theory fills Chapter VII of the book of 1927
{cite:p}`Birkhoff1927`. The systems of that time are the motions defined by differential
equations, that is, actions of the additive group of the real numbers. In the following years
many results were freed from the differential equations.

The passage from one-parameter groups to arbitrary topological groups is the subject of the book
of Gottschalk and Hedlund, which was published in 1955 {cite:p}`GottschalkHedlund1955`. A
transformation group is there a topological group acting continuously, on the right, on a
topological space; compactness is assumed where a theorem needs it. For compact spaces and
discrete groups Ellis built an algebraic theory of these actions in papers from the end of the
1950s and in lectures published in 1969 {cite:p}`Ellis1969`. The homomorphisms of transformation
groups, which are the $G$-maps of {prf:ref}`def-flow`, are studied in a paper of Ellis and
Gottschalk {cite:p}`EllisGottschalk1960`. Auslander's book of 1988, whose introduction describes
the books that came before it, gives an account of the theory for minimal flows
{cite:p}`Auslander1988`.

The definitions of this section are those of Kechris, Pestov, and Todorcevic (Section 1(A) of
{cite}`KPT2005`), who study the flows of automorphism groups of countable structures.
