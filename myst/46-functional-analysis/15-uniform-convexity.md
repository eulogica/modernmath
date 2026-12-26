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
is $\delta>0$ such that $\|x\|\leq1$, $\|y\|\leq1$, and $\|x-y\|>\varepsilon$ imply
$\|(x+y)/2\|<1-\delta$. Uniform convexity is a property of
the norm, not of the isomorphism class.
:::

:::{prf:example}
:label: ex-uniformly-convex-spaces

1. Hilbert spaces are uniformly convex, by the parallelogram law
   ({prf:ref}`prop-parallelogram-law`).
1. $L^p$ and $\ell^p$ are uniformly convex for $1<p<\infty$, by Clarkson's
   inequalities.
1. On $\mathbb{R}^2$ the norms $|x_1|+|x_2|$ and $\max(|x_1|,|x_2|)$ are not
   uniformly convex.
1. Quotients of uniformly convex spaces by closed subspaces are uniformly
   convex.

:::

:::{prf:theorem} Milman–Pettis theorem
:label: thm-milman-pettis

Every uniformly convex Banach space is reflexive.
:::

:::{prf:proof}
Let $\xi\in X^{**}$ with $\|\xi\|=1$, let $\varepsilon>0$, and let $\delta$ be as
in {prf:ref}`def-uniformly-convex`. Choose $f\in X^*$ with $\|f\|=1$ and
$\xi(f)>1-\delta/2$, and let $V=\{\eta:|(\eta-\xi)(f)|<\delta/2\}$, a weak\*
neighbourhood of $\xi$. By {prf:ref}`thm-goldstine` there is $x\in B_X$ with
$Jx\in V$. If $\|\xi-Jx\|>\varepsilon$, then $\xi$ lies in the weak\* open set
$W=X^{**}\setminus(Jx+\varepsilon B_{X^{**}})$, and {prf:ref}`thm-goldstine`
gives $y\in B_X$ with $Jy\in V\cap W$. Then
$2\xi(f)<f(x+y)+\delta\leq\|x+y\|+\delta$, so $\|(x+y)/2\|>1-\delta$ and hence
$\|x-y\|\leq\varepsilon$, contradicting $Jy\in W$. Thus $\xi$ is in the norm
closure of $J(B_X)$, which is closed, so $\xi\in J(X)$.
:::

:::{prf:proposition}
:label: prop-uniformly-convex-kadec

In a uniformly convex Banach space, if $x_n\rightharpoonup x$ weakly and
$\limsup_n\|x_n\|\leq\|x\|$, then $x_n\to x$ in norm.
:::

:::{prf:definition} Uniformly smooth space
:label: def-uniformly-smooth

A Banach space $X$ is *uniformly smooth* if the limit
$\lim_{t\to0}(\|x+ty\|-\|x\|)/t$ exists uniformly for $x$ and $y$ in the unit
sphere of $X$.
:::

A Banach space $X$ is uniformly smooth if and only if $X^*$ is uniformly convex, and uniformly
convex if and only if $X^*$ is uniformly smooth; this duality is given here without proof. In
particular uniformly smooth Banach spaces are reflexive, by {prf:ref}`thm-milman-pettis` and
{prf:ref}`prop-reflexive-permanence`. Uniform smoothness can also be defined by the modulus of
smoothness, which gives the condition of {prf:ref}`def-uniformly-smooth`.

:::{prf:definition} Uniformly non-square space
:label: def-uniformly-non-square

The unit ball of a normed space is *uniformly non-square* if there is
$\delta>0$ such that there are no $x,y$ in the unit ball with
$\|(x+y)/2\|>1-\delta$ and $\|(x-y)/2\|>1-\delta$. A uniformly convex unit ball is
uniformly non-square.
:::

:::{prf:theorem} Uniformly non-square spaces are reflexive
:label: thm-james-non-square

A Banach space whose unit ball is uniformly non-square is reflexive. There is a large
class of reflexive spaces that are not isomorphic to any space with a uniformly
non-square unit ball.
:::

% history

Clarkson introduced uniformly convex spaces in 1936, and proved, by what are now called
Clarkson's inequalities, that $L^p$ and $\ell^p$ are uniformly convex for $1<p<\infty$
{cite:p}`Clarkson1936`. The purpose was to differentiate functions of bounded variation with
values in a Banach space, which is possible almost everywhere when the space is uniformly convex
but not in general.

That uniform convexity implies reflexivity was proved by Milman in 1938 {cite:p}`Milman1938`
and, by another argument with finitely additive measures on the unit ball, by Pettis in 1939
{cite:p}`Pettis1939`. The proof given for {prf:ref}`thm-milman-pettis` is the one in the book of
Brezis (proof of Theorem 3.31 of {cite}`Brezis2011`). Day showed in 1941 that the converse fails
even up to isomorphism, by separable reflexive spaces that are not isomorphic to any uniformly
convex space {cite:p}`Day1941`. The property in {prf:ref}`prop-uniformly-convex-kadec` is older
than uniform convexity. Radon proved it for the spaces $L^p$ in 1913 {cite:p}`Radon1913`, and
Riesz again in 1928 {cite:p}`Riesz1928`; see Section 2.5 of {cite}`Megginson1998`.

The duality between uniform convexity and uniform smoothness is a result of Šmulian of 1940,
stated for the uniform differentiability of the norm, together with the reflexivity of uniformly
smooth spaces {cite:p}`Smulian1940`. The definition in the text and the statement of the duality
are in Chapter VIII, Notes and Remarks, p. 142 of {cite}`Diestel1984`. Megginson defines uniform
smoothness by the modulus of smoothness, shows that this is the same condition (Definitions
5.5.2 and 5.5.4 and Proposition 5.5.6 of {cite}`Megginson1998`), and proves the duality and the
reflexivity (Proposition 5.5.6 and Theorem 5.5.12 of {cite}`Megginson1998`; Theorem 5.5.13 of
{cite}`Megginson1998`).

James introduced uniformly non-square spaces in 1964, proved {prf:ref}`thm-james-non-square`,
and conjectured that a Banach space is reflexive if for some $n$ its subspaces are uniformly not
close to the $n$-dimensional $\ell^1$ space {cite:p}`James1964NonSquare`. The spaces that have
an equivalent norm with a uniformly non-square unit ball turned out to be the superreflexive
ones; see {prf:ref}`thm-enflo-renorming`.

% formalisation-note

The formalisation links on this page point to Mathlib, to the files
`Mathlib/Analysis/Convex/Uniform.lean` (by Yaël Dillies), and `Convex.lean` and `Basic.lean`
(by Zhouhang Zhou, Sébastien Gouëzel, and Frédéric Dupuis) and `OfNorm.lean` (by Heather
Macbeth) of the directory `Mathlib/Analysis/InnerProductSpace`. The other links point to Tau
Ceti, to the files `TauCeti/MeasureTheory/Function/Lp/UniformConvex.lean`; and `Basic.lean`,
`Smoothness.lean`, and `TwoUniform.lean` of the directory `TauCeti/Analysis/Convex/Uniform`.
Tau Ceti has the modulus of smoothness, and the duality of uniform convexity and uniform
smoothness of power type 2. {prf:ref}`prop-uniformly-convex-kadec`, the duality of uniformly
convex and uniformly smooth spaces in general, and the results on uniformly non-square
spaces were not found in either library.
