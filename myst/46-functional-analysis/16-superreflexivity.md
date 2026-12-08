(sec-superreflexivity)=
# Finite representability and superreflexivity

Reflexivity is not determined by the finite-dimensional subspaces of a space,
but superreflexivity is: it asks that every space whose finite-dimensional
subspaces look like those of $X$ be reflexive. Enflo's theorem identifies the
superreflexive spaces with the spaces admitting an equivalent uniformly convex
norm.

:::{prf:definition} Finite representability
:label: def-finitely-representable

An infinite-dimensional Banach space $X$ is *finitely representable* in an
infinite-dimensional Banach space $Y$ if for every finite-dimensional subspace
$E$ of $X$ and $\varepsilon>0$ there are a subspace $F$ of $Y$ with $\dim
F=\dim E$ and an isomorphism $T\colon E\to F$ with
$\|T\|\,\|T^{-1}\|<1+\varepsilon$ (Definition 11.1.1 of {cite}`AlbiacKalton2006`).
The notion is due to James as attributed in (Section 11.1 of {cite}`AlbiacKalton2006`).
:::

:::{prf:proposition} Finite representability
:label: prop-finitely-representable

Finite representability is transitive (Proposition 11.1.4 of {cite}`AlbiacKalton2006`);
$\ell^\infty$ is finitely representable in $c_0$ without embedding in it, and
$L^p$ is finitely representable in $\ell^p$ for $1\leq p<\infty$
(Remark 11.1.3(b) and Proposition 11.1.7 of {cite}`AlbiacKalton2006`). A separable
space finitely representable in $\ell^p$ is isometric to a subspace of $L^p$
(Theorem 11.1.8 of {cite}`AlbiacKalton2006`).
:::

:::{prf:definition} Superreflexive space
:label: def-superreflexive

A Banach space $X$ is *superreflexive* if every Banach space finitely
representable in $X$ is reflexive (Problem 11.6 of {cite}`AlbiacKalton2006`). Since
$X$ is finitely representable in itself, a superreflexive space is reflexive.
The concept was introduced by James (p. 287 of {cite}`Enflo1972`).
:::

:::{prf:definition} Finite tree property
:label: def-finite-tree-property

A pair $(x_1,x_2)$ in a Banach space is a $(1,\varepsilon)$-part of a tree if
$\|x_1-x_2\|>\varepsilon$; a $2^{n+1}$-tuple $(x_1,\dots,x_{2^{n+1}})$ is an
$(n+1,\varepsilon)$-part of a tree if $\|x_{2j-1}-x_{2j}\|>\varepsilon$ for all
$j$ and the midpoints $((x_1+x_2)/2,\dots,(x_{2^{n+1}-1}+x_{2^{n+1}})/2)$ form an
$(n,\varepsilon)$-part of a tree. A Banach space has the *finite tree
property* if for some $\varepsilon>0$ and every $n$ there is an
$(n,\varepsilon)$-part of a tree in its unit ball
(Definitions of {cite}`Enflo1972`).
:::

:::{prf:theorem} Enflo
:label: thm-enflo-renorming

For a Banach space $X$ the following are equivalent:

1. $X$ has an equivalent uniformly convex norm;
1. $X$ does not have the finite tree property;
1. $X$ is superreflexive;
1. $X$ has an equivalent uniformly smooth norm;
1. $X$ has an equivalent norm that is both uniformly convex and uniformly
   smooth;
1. $X$ has an equivalent norm whose unit ball is uniformly non-square.

(Main Theorem and Corollaries 1, 2 and 3 of {cite}`Enflo1972`). Moreover $X$ has an
equivalent uniformly smooth norm if and only if $X^*$ has one
(Corollary 4 of {cite}`Enflo1972`), so by the equivalence of (3) and (4), $X$ is
superreflexive if and only if $X^*$ is.
:::

Enflo's proof of the equivalences uses James's theorem that a uniformly
non-square space does not have the finite tree property, James's theorem that a
space isomorphic to a uniformly convex or uniformly non-square space is
superreflexive, and Asplund's averaging theorem for (5), as quoted in
(statement (1) and p. 287 of {cite}`Enflo1972`); Corollary 4 there is obtained
from the duality between uniform convexity and uniform Fréchet
differentiability of the norm. Albiac and Kalton attribute the renorming of
superreflexive spaces by uniformly convex norms to Enflo and Pisier
(Problem 11.6 of {cite}`AlbiacKalton2006`), and Diestel records Pisier's theorem that
every uniformly convexifiable space has an equivalent uniformly convex norm with
modulus of convexity of power type
(Chapter VIII, Notes and Remarks, p. 143 of {cite}`Diestel1984`).

:::{prf:example}
:label: ex-superreflexive-spaces

Hilbert spaces and $L^p$, $1<p<\infty$, are superreflexive
({prf:ref}`ex-uniformly-convex-spaces`). Tsirelson's space is reflexive but
contains no superreflexive subspace (introduction of {cite}`FigielJohnson1974`),
so it is not superreflexive.
:::
