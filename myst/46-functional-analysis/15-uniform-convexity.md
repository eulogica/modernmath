(sec-uniform-convexity)=
# Uniform convexity and uniform smoothness

Uniform convexity is a geometric property of the norm: midpoints of distant
points of the unit ball stay away from the unit sphere. By the Milman–Pettis
theorem it implies reflexivity, a property that does not depend on the choice
of equivalent norm. Uniform smoothness is the dual property, and James's
uniformly non-square spaces give a common weakening of both.

:::{prf:definition} Uniformly convex space
:label: def-uniformly-convex

A Banach space $X$ is *uniformly convex* if for every $\varepsilon>0$ there
is $\delta>0$ such that $\|x\|\leq1$, $\|y\|\leq1$ and $\|x-y\|>\varepsilon$ imply
$\|(x+y)/2\|<1-\delta$ (Section 3.7, Definition of {cite}`Brezis2011`; introduction of {cite}`James1964NonSquare`). Uniform convexity is a property of
the norm, not of the isomorphism class (Section 3.7, Remark 21 of {cite}`Brezis2011`).
:::

:::{prf:example}
:label: ex-uniformly-convex-spaces

1. Hilbert spaces are uniformly convex, by the parallelogram law
   ({prf:ref}`prop-parallelogram-law`)
   (Proposition 5.1 of {cite}`Brezis2011`).
1. $L^p$ and $\ell^p$ are uniformly convex for $1<p<\infty$, by Clarkson's
   inequalities (proof of Theorem 4.10, Section 4.3, Remark 3, and
   Proposition 11.15 of {cite}`Brezis2011`).
1. On $\mathbb{R}^2$ the norms $|x_1|+|x_2|$ and $\max(|x_1|,|x_2|)$ are not
   uniformly convex (Section 3.7, Example 1 of {cite}`Brezis2011`).
1. Quotients of uniformly convex spaces by closed subspaces are uniformly
   convex (Proposition 11.12 of {cite}`Brezis2011`).

:::

:::{prf:theorem} Milman–Pettis
:label: thm-milman-pettis

Every uniformly convex Banach space is reflexive
(Theorem 3.31 of {cite}`Brezis2011`).
:::

:::{prf:proof}
Let $\xi\in X^{**}$ with $\|\xi\|=1$, let $\varepsilon>0$ and let $\delta$ be as
in {prf:ref}`def-uniformly-convex`. Choose $f\in X^*$ with $\|f\|=1$ and
$\xi(f)>1-\delta/2$, and let $V=\{\eta:|(\eta-\xi)(f)|<\delta/2\}$, a weak\*
neighbourhood of $\xi$. By {prf:ref}`thm-goldstine` there is $x\in B_X$ with
$Jx\in V$. If $\|\xi-Jx\|>\varepsilon$, then $\xi$ lies in the weak\* open set
$W=X^{**}\setminus(Jx+\varepsilon B_{X^{**}})$, and {prf:ref}`thm-goldstine`
gives $y\in B_X$ with $Jy\in V\cap W$. Then
$2\xi(f)<f(x+y)+\delta\leq\|x+y\|+\delta$, so $\|(x+y)/2\|>1-\delta$ and hence
$\|x-y\|\leq\varepsilon$, contradicting $Jy\in W$. Thus $\xi$ is in the norm
closure of $J(B_X)$, which is closed, so $\xi\in J(X)$
(proof of Theorem 3.31 of {cite}`Brezis2011`).
:::

:::{prf:proposition}
:label: prop-uniformly-convex-kadec

In a uniformly convex Banach space, if $x_n\rightharpoonup x$ weakly and
$\limsup_n\|x_n\|\leq\|x\|$, then $x_n\to x$ in norm
(Proposition 3.32 of {cite}`Brezis2011`).
:::

:::{prf:definition} Uniformly smooth space
:label: def-uniformly-smooth

A Banach space $X$ is *uniformly smooth* if the limit
$\lim_{t\to0}(\|x+ty\|-\|x\|)/t$ exists uniformly for $x$ and $y$ in the unit
sphere of $X$ (Chapter VIII, Notes and Remarks, p. 142 of {cite}`Diestel1984`).
:::

By a theorem of Šmulian, a Banach space $X$ is uniformly smooth if and only
if $X^*$ is uniformly convex, and uniformly convex if and only if $X^*$ is
uniformly smooth (Chapter VIII, Notes and Remarks, p. 142 of {cite}`Diestel1984`; Proposition 5.5.6 and Theorem 5.5.12 of {cite}`Megginson1998`); in particular
uniformly smooth Banach spaces are reflexive, by
{prf:ref}`thm-milman-pettis` and {prf:ref}`prop-reflexive-permanence`
(Theorem 5.5.13 of {cite}`Megginson1998`). Megginson defines uniform smoothness by
the modulus of smoothness and shows that it is the condition of
{prf:ref}`def-uniformly-smooth` (Definitions 5.5.2 and 5.5.4 and
Proposition 5.5.6 of {cite}`Megginson1998`).

:::{prf:definition} Uniformly non-square space
:label: def-uniformly-non-square

The unit ball of a normed space is *uniformly non-square* if there is
$\delta>0$ such that there are no $x,y$ in the unit ball with
$\|(x+y)/2\|>1-\delta$ and $\|(x-y)/2\|>1-\delta$
(Definition 1.1 of {cite}`James1964NonSquare`). A uniformly convex unit ball is
uniformly non-square (introduction of {cite}`James1964NonSquare`).
:::

:::{prf:theorem} James
:label: thm-james-non-square

A Banach space whose unit ball is uniformly non-square is reflexive
(Theorem 1.1 of {cite}`James1964NonSquare`). James also shows that there is a large
class of reflexive spaces that are not isomorphic to any space with a uniformly
non-square unit ball (introduction of {cite}`James1964NonSquare`).
:::
