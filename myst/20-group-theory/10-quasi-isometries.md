(sec-quasi-isometries)=
# Quasi-isometries of finitely generated groups

A finitely generated group is a metric space, its word metric, which is well defined
up to quasi-isometry; by the Švarc–Milnor lemma it is quasi-isometric to every
length space on which it acts properly and cocompactly. Quasi-isometry is the coarsest
of the relations between finitely generated groups whose Borel complexity is studied
in [](#sec-fg-groups-classification). Between quasi-isometry and isometry lies
bi-Lipschitz equivalence; for nonamenable groups it is the same as quasi-isometry.

:::{prf:definition} Quasi-isometries and bi-Lipschitz maps
:label: def-quasi-isometry

Let $(X_1,d_1)$ and $(X_2,d_2)$ be metric spaces. A map $f\colon X_1\to X_2$, not
necessarily continuous, is a *$(\lambda,\varepsilon)$-quasi-isometric embedding*,
for constants $\lambda\geq1$ and $\varepsilon\geq0$, if

$$
 \frac1\lambda d_1(x,y)-\varepsilon\leq d_2(f(x),f(y))\leq\lambda d_1(x,y)+\varepsilon
 \qquad(x,y\in X_1);
$$

it is a *$(\lambda,\varepsilon)$-quasi-isometry* if moreover there is a constant
$C\geq0$ such that every point of $X_2$ lies within distance $C$ of the image of $f$.
The spaces are *quasi-isometric* if there is a quasi-isometry from one to the
other. A map $f$ is
*$L$-bi-Lipschitz*, for a constant $L\geq1$, if
$L^{-1}d_1(x,y)\leq d_2(f(x),f(y))\leq Ld_1(x,y)$ for all $x,y\in X_1$, and the spaces
are *bi-Lipschitz equivalent* if there is a bi-Lipschitz bijection between them.
Two maps $f,g\colon X_1\to X_2$ are *at bounded distance* if
$\sup_{x\in X_1}d_2(f(x),g(x))<\infty$.
:::

:::{prf:definition} Word metrics
:label: def-word-metric

Let $G$ be a group with a finite generating set $A$. The *word metric* $d_A$ on
$G$ is defined by letting $d_A(g,h)$ be the length of a shortest word in
$A^{\pm1}$ that represents $g^{-1}h$; it is the restriction to $G$ of the path metric
of the Cayley graph of $G$ with respect to $A$, in which every edge has length one. Two finitely generated
groups are *quasi-isometric*, or *bi-Lipschitz equivalent*, if they are so
for some word metrics ({prf:ref}`def-quasi-isometry`).
:::

:::{prf:proposition}
:label: prop-word-metrics-equivalent

The word metrics $d_A$ and $d_{A'}$ associated with two finite generating sets $A$ and
$A'$ of a group $G$ are Lipschitz equivalent: there is $\lambda>0$ with
$\lambda^{-1}d_{A'}(g,h)\leq d_A(g,h)\leq\lambda d_{A'}(g,h)$ for all $g,h\in G$; the
identity map of $G$ is therefore a quasi-isometry from $(G,d_A)$ to $(G,d_{A'})$, and
whether two finitely generated groups are quasi-isometric, or bi-Lipschitz equivalent,
does not depend on the finite generating sets chosen.
:::

:::{prf:theorem} Švarc–Milnor lemma
:label: thm-svarc-milnor

Let $X$ be a length space. If a group $\Gamma$ acts properly and cocompactly by
isometries on $X$, then $\Gamma$ is finitely generated and, for every choice of a base
point $x_0\in X$, the map $\gamma\mapsto\gamma\cdot x_0$ is a quasi-isometry from
$\Gamma$, with a word metric, to $X$.
:::

:::{prf:theorem} Hall's selection theorem
:label: thm-hall-selection

Let $A$ and $B$ be sets and let $\alpha$ assign to each $a\in A$ a finite subset
$\alpha(a)$ of $B$. There is an injective map $f\colon A\to B$ with $f(a)\in\alpha(a)$
for every $a\in A$ if and only if
$|S|\leq\bigl|\bigcup_{s\in S}\alpha(s)\bigr|$ for every finite subset $S$ of $A$.
:::

:::{prf:theorem} Bi-Lipschitz equivalence of nonamenable groups
:label: thm-whyte-bilipschitz

Quasi-isometric finitely generated nonamenable groups are bi-Lipschitz equivalent. More precisely, if $f$ is a quasi-isometry
between finitely generated nonamenable groups with word metrics, then there is a
bi-Lipschitz bijection at bounded distance from $f$. The injection at bounded distance from $f$ on
which the proof rests is obtained from Hall's selection theorem.
:::

% history

The lemma of Švarc and Milnor goes back to a note of Švarc of 1955 on a volume invariant of
coverings {cite:p}`Svarc1955` and to a paper of Milnor of 1968 on curvature and the fundamental
group {cite:p}`Milnor1968`. Both appeared before quasi-isometries were defined, and state the
result in another form. Efremovich had observed in 1953 that the growth of volume in the
universal cover of a compact Riemannian manifold depends only on the fundamental group, as Druţu
and Kapovich report {cite:p}`DrutuKapovich2018`. Gromov then studied infinite groups
systematically as geometric objects. The address of Gromov to the International Congress of
Mathematicians in Warsaw defines the word metric and quasi-isometries, and explains that many
algebraic properties of a finitely generated group depend only on its quasi-isometry class
{cite:p}`Gromov1984`.

Gromov also asked when quasi-isometric groups are bi-Lipschitz equivalent. Papasoglu proved in
1995 that homogeneous trees are bi-Lipschitz equivalent to each other, so that all non-abelian
free groups of finite rank are {cite:p}`Papasoglu1995`. Whyte showed in 1999, for uniformly
discrete spaces of bounded geometry, that a quasi-isometry is at bounded distance from a
bi-Lipschitz map exactly when it respects the fundamental classes in uniformly finite homology,
a homology theory of Block and Weinberger that vanishes in degree zero for nonamenable spaces;
{prf:ref}`thm-whyte-bilipschitz` is a consequence (Theorem 1.1 of {cite}`Whyte1999`). Without
the hypothesis of nonamenability it fails: Dymarz found in 2010 finitely generated groups that
are quasi-isometric but not bi-Lipschitz equivalent {cite:p}`Dymarz2010`.

Hall's selection theorem is due to Philip Hall for finite families of sets, in 1935
{cite:p}`Hall1935`, and to Marshall Hall for infinite families of finite sets, in 1948
{cite:p}`Hall1948`. The definitions follow the book of Bridson and Haefliger
{cite:p}`BridsonHaefliger1999`, and the last two theorems the paper of Whyte
{cite:p}`Whyte1999`.
