(sec-superreflexivity)=
# Finite representability and superreflexivity

Reflexivity is not determined by the finite-dimensional subspaces of a space,
but superreflexivity is: it asks that every space whose finite-dimensional
subspaces look like those of $X$ be reflexive. The main theorem identifies the
superreflexive spaces with the spaces admitting an equivalent uniformly convex
norm.

:::{prf:definition} Finite representability
:label: def-finitely-representable

A Banach space $X$ is *finitely representable* in a
Banach space $Y$ if for every finite-dimensional subspace
$E$ of $X$ and $\varepsilon>0$ there are a subspace $F$ of $Y$ with $\dim
F=\dim E$ and an isomorphism $T\colon E\to F$ with
$\|T\|\,\|T^{-1}\|<1+\varepsilon$.
:::

:::{prf:proposition} Finite representability
:label: prop-finitely-representable

Finite representability is transitive;
$\ell^\infty$ is finitely representable in $c_0$ without embedding in it, and
$L^p$ is finitely representable in $\ell^p$ for $1\leq p<\infty$. A separable
space finitely representable in $\ell^p$ is isometric to a subspace of $L^p$.
:::

:::{prf:definition} Superreflexive space
:label: def-superreflexive

A Banach space $X$ is *superreflexive* if every Banach space finitely
representable in $X$ is reflexive. Since
$X$ is finitely representable in itself, a superreflexive space is reflexive.
Every finite-dimensional space $X$ is superreflexive, since a space finitely representable
in $X$ has dimension at most $\dim X$.
:::

:::{prf:definition} Finite tree property
:label: def-finite-tree-property

A pair $(x_1,x_2)$ in a Banach space is a $(1,\varepsilon)$-part of a tree if
$\|x_1-x_2\|>\varepsilon$; a $2^{n+1}$-tuple $(x_1,\dots,x_{2^{n+1}})$ is an
$(n+1,\varepsilon)$-part of a tree if $\|x_{2j-1}-x_{2j}\|>\varepsilon$ for all
$j$ and the midpoints $((x_1+x_2)/2,\dots,(x_{2^{n+1}-1}+x_{2^{n+1}})/2)$ form an
$(n,\varepsilon)$-part of a tree. A Banach space has the *finite tree
property* if for some $\varepsilon>0$ and every $n$ there is an
$(n,\varepsilon)$-part of a tree in its unit ball.
:::

:::{prf:theorem} Renorming of superreflexive spaces
:label: thm-enflo-renorming

For a Banach space $X$ the following are equivalent:

1. $X$ has an equivalent uniformly convex norm;
1. $X$ does not have the finite tree property;
1. $X$ is superreflexive;
1. $X$ has an equivalent uniformly smooth norm;
1. $X$ has an equivalent norm that is both uniformly convex and uniformly
   smooth;
1. $X$ has an equivalent norm whose unit ball is uniformly non-square.

Moreover $X$ has an
equivalent uniformly smooth norm if and only if $X^*$ has one, so by the equivalence of (3) and (4), $X$ is
superreflexive if and only if $X^*$ is.
:::

The equivalences rest on four facts: a space without the finite tree property has an equivalent
uniformly convex norm, a uniformly non-square space does not have the finite tree property, a
space isomorphic to a uniformly convex or uniformly non-square space is superreflexive, and a
space with an equivalent uniformly convex norm and an equivalent uniformly smooth norm has, by
averaging the two, one that is both, which gives (5). The last assertion follows from the
duality between uniform convexity and uniform Fréchet differentiability of the norm. Moreover
every space with an equivalent uniformly convex norm has one with modulus of convexity of power
type. All this is given here without proof.

:::{prf:example}
:label: ex-superreflexive-spaces

Hilbert spaces and $L^p$, $1<p<\infty$, are superreflexive
({prf:ref}`ex-uniformly-convex-spaces`). Tsirelson's space is reflexive but
contains no infinite-dimensional superreflexive subspace,
so it is not superreflexive.
:::

% history

Reflexivity cannot be read off from the finite-dimensional subspaces of a space. James isolated
the part of it that can, in two papers of 1972. The first, in the proceedings of a symposium of
1967, is the origin of finite representability and has results on the finite tree property
{cite:p}`James1972SelfDual`; see Section 11.9 of {cite}`Pisier2016`, Section 11.1 of
{cite}`AlbiacKalton2006`, and p. 281 of {cite}`Enflo1972`. The second defines the superreflexive
spaces (Definition 3 of {cite}`James1972SuperReflexive`), and proves directly that
superreflexivity is invariant under isomorphisms and that a space is superreflexive if and only
if its dual is (Theorem 2 of {cite}`James1972SuperReflexive`). It defines finite
representability for all normed spaces (Definition 1 of {cite}`James1972SuperReflexive`), Albiac
and Kalton for infinite-dimensional Banach spaces (Definition 11.1.1 of
{cite}`AlbiacKalton2006`). This continued the work of 1964 on uniformly non-square spaces
{cite:p}`James1964NonSquare`. James showed that a uniformly non-square space does not have the
finite tree property, and that a space isomorphic to a uniformly convex or to a uniformly
non-square space is superreflexive, and asked whether the converses hold; see statement (1) and
p. 287 of {cite}`Enflo1972` and Section 11.9 of {cite}`Pisier2016`.

Enflo answered in 1972 by constructing an equivalent uniformly convex norm on every space
without the finite tree property (Main Theorem of {cite}`Enflo1972`). Together with the results
of James this gives the equivalence of (1) to (4) and (6) in {prf:ref}`thm-enflo-renorming`, and
with it another proof that superreflexivity passes to the dual. Condition (5) comes from a
theorem of Asplund of 1967 on averaging two norms {cite:p}`Asplund1967`. Pisier gave another
proof in 1975, by inequalities for martingales, and showed that the norm can be chosen with
modulus of convexity of power type {cite:p}`Pisier1975`; see Chapter VIII, Notes and Remarks, p.
143 of {cite}`Diestel1984`. Albiac and Kalton credit the renorming to Enflo and Pisier together
(Problem 11.6 of {cite}`AlbiacKalton2006`).

James had conjectured in 1964 that a space is reflexive if for some $n$ its subspaces stay
uniformly away from the $n$-dimensional $\ell^1$ space, and Enflo remarked that such spaces
would then be superreflexive too. James refuted the conjecture in 1974, already for $n=3$
{cite:p}`James1974Nonoctahedral`. The reflexive space without infinite-dimensional
superreflexive subspaces in {prf:ref}`ex-superreflexive-spaces` is Tsirelson's space of 1974
{cite:p}`Tsirelson1974`, as Figiel and Johnson noted (introduction of
{cite}`FigielJohnson1974`). The text follows Section 11.1 of the book of Albiac and Kalton
{cite:p}`AlbiacKalton2006` and the paper of Enflo {cite:p}`Enflo1972`.

% formalisation-note

The formalisation links on this page point to Tau Ceti, to the files
`TauCeti/Analysis/Normed/Module/FinitelyRepresentable.lean` and
`TauCeti/Analysis/Normed/Module/Dual/LocalReflexivity.lean`. Superreflexive spaces were not
found in either library.
