(sec-fundamental-groupoid)=
# The fundamental groupoid

Two paths in a space that have the same end points are homotopic if one can be deformed into the other with fixed end points. Paths can be concatenated, and up to homotopy the concatenation obeys the laws of a group, except that it is not always defined: the second path has to start where the first one ends. So the homotopy classes of the paths in a space $X$ are the morphisms of a groupoid $\Pi(X)$ whose objects are the points of $X$. The group of the morphisms from a point to itself is, up to the order of the factors, the fundamental group.

{prf:ref}`prop-path-homotopy-operations` shows that homotopies of paths are compatible with concatenation, reversal, continuous maps, and products, and that a path is homotopic to its reparametrisations. The laws of a groupoid follow in {prf:ref}`prop-path-homotopy-laws`. The groupoid $\Pi(X)$ is defined in {prf:ref}`def-fundamental-groupoid`. Continuous maps induce functors, homotopies induce natural isomorphisms, and homotopy equivalences induce equivalences of categories ({prf:ref}`thm-fundamental-groupoid-functor`). The groupoid of a product is the product of the groupoids ({prf:ref}`prop-fundamental-groupoid-products`). The consequences for the fundamental group are on [](#sec-fundamental-group).

Paths, their reverses, and their concatenations are those of {prf:ref}`def-path`. In a concatenation $\gamma\cdot\delta$ the path $\gamma$ is traversed first. The reverse of a path $\gamma$ is denoted by $\overline{\gamma}$, and the constant path at a point $x$ by $c_x$. Categories and functors are used as on [](#sec-functors), and groupoids as in {prf:ref}`def-groupoid`.

## Homotopic paths

:::{prf:definition} Homotopic paths
:label: def-path-homotopy

Let $X$ be a topological space and $x,y\in X$. Two paths $\gamma$ and $\delta$ from $x$ to $y$ are *homotopic* if they are homotopic relative to $\{0,1\}$, that is, if there is a continuous map $h\colon[0,1]\times[0,1]\to X$ with
$$
h(s,0)=\gamma(s),\qquad h(s,1)=\delta(s),\qquad h(0,t)=x,\qquad h(1,t)=y
$$
for all $s,t\in[0,1]$. Then every map $h_t$ is a path from $x$ to $y$. The *homotopy class* of $\gamma$ is the set $[\gamma]$ of all paths from $x$ to $y$ that are homotopic to $\gamma$. A *loop* at $x$ is a path from $x$ to $x$.
:::

:::{prf:proposition} Operations on homotopic paths
:label: prop-path-homotopy-operations

Let $X$ and $Y$ be topological spaces and $x,y,z\in X$.

1. The relation “$\gamma$ is homotopic to $\delta$” is an equivalence relation on the set of the paths from $x$ to $y$.
1. If $\gamma$ and $\gamma'$ are homotopic paths from $x$ to $y$, and $\delta$ and $\delta'$ are homotopic paths from $y$ to $z$, then $\gamma\cdot\delta$ and $\gamma'\cdot\delta'$ are homotopic, and so are $\overline{\gamma}$ and $\overline{\gamma'}$.
1. If $\gamma$ and $\gamma'$ are homotopic paths in $X$ and $f\colon X\to Y$ is continuous, the paths $f\circ\gamma$ and $f\circ\gamma'$ are homotopic.
1. Let $\gamma$ be a path in $X$ and $\varphi\colon[0,1]\to[0,1]$ a continuous map with $\varphi(0)=0$ and $\varphi(1)=1$. Then $\gamma\circ\varphi$ is homotopic to $\gamma$.
1. Let $(X_i)_{i\in I}$ be topological spaces, and let $\gamma=(\gamma_i)_{i\in I}$ and $\delta=(\delta_i)_{i\in I}$ be paths in $\prod_{i\in I}X_i$ with the same end points. Then $\gamma$ and $\delta$ are homotopic if and only if $\gamma_i$ and $\delta_i$ are homotopic for every $i\in I$.

:::

:::{prf:proof}
The maps in (2) and (3) are paths by {prf:ref}`prop-paths`. Parts (1), (3), and (5) are special cases of {prf:ref}`prop-homotopy-operations`(1)–(3), with $A=\{0,1\}$. For (5) apply {prf:ref}`prop-homotopy-operations`(2) to the projections for one direction, and {prf:ref}`prop-homotopy-operations`(3) for the other.

(2) Let $h$ and $k$ be homotopies relative to $\{0,1\}$ from $\gamma$ to $\gamma'$ and from $\delta$ to $\delta'$. Let $m(s,t)=h(2s,t)$ for $0\le s\le\frac12$ and $m(s,t)=k(2s-1,t)$ for $\frac12\le s\le1$. The two formulas give $y$ for $s=\frac12$, so $m$ is well defined, and it is continuous by {prf:ref}`prop-pasting`. It is a homotopy relative to $\{0,1\}$ from $\gamma\cdot\delta$ to $\gamma'\cdot\delta'$. The map $(s,t)\mapsto h(1-s,t)$ is a homotopy relative to $\{0,1\}$ from $\overline{\gamma}$ to $\overline{\gamma'}$.

(4) The map $\varphi$ and the identity map of the convex set $[0,1]$ agree on $\{0,1\}$. So they are homotopic relative to $\{0,1\}$ ({prf:ref}`thm-star-convex-contractible`(2)), and the assertion follows from {prf:ref}`prop-homotopy-operations`(2).
:::

By (2), concatenation and reversal are defined for homotopy classes.

:::{prf:proposition} Laws of concatenation
:label: prop-path-homotopy-laws

Let $X$ be a topological space, let $\gamma$ be a path from $w$ to $x$, let $\delta$ be a path from $x$ to $y$, and let $\varepsilon$ be a path from $y$ to $z$.

1. The paths $(\gamma\cdot\delta)\cdot\varepsilon$ and $\gamma\cdot(\delta\cdot\varepsilon)$ are homotopic.
1. The paths $c_w\cdot\gamma$ and $\gamma\cdot c_x$ are homotopic to $\gamma$.
1. The path $\gamma\cdot\overline{\gamma}$ is homotopic to $c_w$, and $\overline{\gamma}\cdot\gamma$ is homotopic to $c_x$.

:::

:::{prf:proof}
(1) Let $\varphi(s)=2s$ for $0\le s\le\frac14$, $\varphi(s)=s+\frac14$ for $\frac14\le s\le\frac12$, and $\varphi(s)=\frac12(s+1)$ for $\frac12\le s\le1$. This map is continuous, and $\varphi(0)=0$ and $\varphi(1)=1$. We have $(\gamma\cdot\delta)\cdot\varepsilon=(\gamma\cdot(\delta\cdot\varepsilon))\circ\varphi$, because both sides are $\gamma(4s)$, $\delta(4s-1)$, and $\varepsilon(2s-1)$ on the three intervals. So the assertion follows from {prf:ref}`prop-path-homotopy-operations`(4).

(2) We have $c_w\cdot\gamma=\gamma\circ\varphi$ with $\varphi(s)=\max\{0,2s-1\}$ and $\gamma\cdot c_x=\gamma\circ\varphi$ with $\varphi(s)=\min\{2s,1\}$. Again {prf:ref}`prop-path-homotopy-operations`(4) applies.

(3) We have $\gamma\cdot\overline{\gamma}=\gamma\circ\psi$ with $\psi(s)=\min\{2s,2-2s\}$. The map $\psi\colon[0,1]\to[0,1]$ and the constant map with value $0$ agree on $\{0,1\}$. So they are homotopic relative to $\{0,1\}$ ({prf:ref}`thm-star-convex-contractible`(2)), and $\gamma\circ\psi$ is homotopic to $c_w$ relative to $\{0,1\}$ ({prf:ref}`prop-homotopy-operations`(2)). The second assertion is the first one for the path $\overline{\gamma}$, whose reverse is $\gamma$.
:::

:::{prf:lemma} The boundary of a square
:label: lem-homotopy-square

Let $h\colon[0,1]\times[0,1]\to X$ be a continuous map to a topological space, and let $\alpha(s)=h(s,0)$, $\beta(t)=h(1,t)$, $\gamma(t)=h(0,t)$, and $\delta(s)=h(s,1)$. The paths $\alpha\cdot\beta$ and $\gamma\cdot\delta$ from $h(0,0)$ to $h(1,1)$ are homotopic.
:::

:::{prf:proof}
Let $\alpha',\beta',\gamma',\delta'$ be the paths in $[0,1]\times[0,1]$ that are defined in the same way with the identity map in place of $h$. The paths $\alpha'\cdot\beta'$ and $\gamma'\cdot\delta'$ lead from $(0,0)$ to $(1,1)$ in the convex set $[0,1]\times[0,1]$. So they are homotopic ({prf:ref}`thm-star-convex-contractible`(2)), and their composites with $h$ are $\alpha\cdot\beta$ and $\gamma\cdot\delta$. The assertion follows from {prf:ref}`prop-path-homotopy-operations`(3).
:::

## The groupoid of a space

:::{prf:definition} Fundamental groupoid
:label: def-fundamental-groupoid

Let $X$ be a topological space. The *fundamental groupoid* $\Pi(X)$ of $X$ is the following category. Its objects are the points of $X$, and the morphisms from $x$ to $y$ are the homotopy classes of the paths from $x$ to $y$. The composite of $[\gamma]\colon x\to y$ and $[\delta]\colon y\to z$ is
$$
[\delta]\circ[\gamma]=[\gamma\cdot\delta]\colon x\to z.
$$
This is well defined by {prf:ref}`prop-path-homotopy-operations`(2). By {prf:ref}`prop-path-homotopy-laws` the composition is associative, $[c_x]$ is the identity morphism of $x$, and $[\overline{\gamma}]$ is the inverse of $[\gamma]$. So $\Pi(X)$ is a groupoid.

Two objects $x$ and $y$ of $\Pi(X)$ are isomorphic if and only if there is a path from $x$ to $y$. The isotropy group of $\Pi(X)$ at $x$ consists of the homotopy classes of the loops at $x$. As a set it is the fundamental group $\pi_1(X,x)$, whose product is $[\alpha][\beta]=[\alpha\cdot\beta]=[\beta]\circ[\alpha]$. So the isotropy group is the opposite group of $\pi_1(X,x)$, and $[\alpha]\mapsto[\overline{\alpha}]$ is an isomorphism between the two groups.
:::

:::{prf:example} Fundamental groupoids
:label: ex-fundamental-groupoids

Let $X$ be a convex subset of a real topological vector space, for instance $X=[0,1]$. For any $x,y\in X$ there is exactly one morphism from $x$ to $y$ in $\Pi(X)$. It is the class of the path $t\mapsto(1-t)x+ty$, and there is no other by {prf:ref}`thm-star-convex-contractible`(2).

Let $X$ be a totally disconnected space, for instance a discrete space or $\mathbb{Q}$. The image of a path is a connected set ({prf:ref}`prop-path-connected-spaces`), so every path in $X$ is constant, and $\Pi(X)$ has only the identity morphisms.
:::

:::{prf:theorem} Functors induced by continuous maps
:label: thm-fundamental-groupoid-functor

Let $X$, $Y$, and $Z$ be topological spaces and $f\colon X\to Y$ a continuous map.

1. There is a functor $\Pi(f)\colon\Pi(X)\to\Pi(Y)$ that sends $x$ to $f(x)$ and $[\gamma]$ to $[f\circ\gamma]$. We have $\Pi(\mathrm{id}_X)=\mathrm{id}_{\Pi(X)}$ and $\Pi(g\circ f)=\Pi(g)\circ\Pi(f)$ for every continuous map $g\colon Y\to Z$. So $\Pi$ is a functor from the category of topological spaces to the category of small groupoids.
1. Let $h$ be a homotopy from $f$ to a continuous map $g\colon X\to Y$. For $x\in X$ let $h^x$ be the path $t\mapsto h(x,t)$ from $f(x)$ to $g(x)$. The morphisms $[h^x]$ form a natural isomorphism $\Pi(f)\Rightarrow\Pi(g)$. In other words, for every path $\gamma$ from $x$ to $y$ in $X$ the paths $(f\circ\gamma)\cdot h^y$ and $h^x\cdot(g\circ\gamma)$ are homotopic.
1. If $f$ is a homotopy equivalence, $\Pi(f)$ is an equivalence of categories. In particular $[\gamma]\mapsto[f\circ\gamma]$ is then a bijection from the set of the homotopy classes of the paths from $x$ to $y$ onto the set of the homotopy classes of the paths from $f(x)$ to $f(y)$, for all $x,y\in X$.

:::

:::{prf:proof}
(1) The class $[f\circ\gamma]$ depends only on $[\gamma]$ by {prf:ref}`prop-path-homotopy-operations`(3). Moreover $f\circ c_x=c_{f(x)}$ and $f\circ(\gamma\cdot\delta)=(f\circ\gamma)\cdot(f\circ\delta)$, so $\Pi(f)$ is a functor. The other assertions are clear.

(2) The map $h^x$ is a path by {prf:ref}`prop-product-sections`(3). Apply {prf:ref}`lem-homotopy-square` to the map $(s,t)\mapsto h(\gamma(s),t)$. The four paths of the lemma are $f\circ\gamma$, $h^y$, $h^x$, and $g\circ\gamma$. So $(f\circ\gamma)\cdot h^y$ is homotopic to $h^x\cdot(g\circ\gamma)$, that is, $[h^y]\circ\Pi(f)([\gamma])=\Pi(g)([\gamma])\circ[h^x]$. All morphisms of $\Pi(Y)$ are isomorphisms.

(3) Let $f'$ be a homotopy inverse of $f$. By (1) and (2) the functor $\Pi(f')\circ\Pi(f)=\Pi(f'\circ f)$ is naturally isomorphic to the identity functor of $\Pi(X)$, and $\Pi(f)\circ\Pi(f')$ is naturally isomorphic to the identity functor of $\Pi(Y)$. The last assertion holds because equivalences of categories are fully faithful ({prf:ref}`thm-equivalence-criterion`).
:::

:::{prf:proposition} Products
:label: prop-fundamental-groupoid-products

Let $(X_i)_{i\in I}$ be topological spaces with product $X=\prod_{i\in I}X_i$ and projections $\mathrm{pr}_i\colon X\to X_i$. Let $\prod_{i\in I}\Pi(X_i)$ be the product category, whose objects and morphisms are the families of objects and of morphisms of the categories $\Pi(X_i)$, with componentwise composition. The functors $\Pi(\mathrm{pr}_i)$ are the components of an isomorphism of categories
$$
\Pi(X)\to\prod_{i\in I}\Pi(X_i).
$$
:::

:::{prf:proof}
The functor is bijective on objects. The paths in $X$ from $(x_i)_{i\in I}$ to $(y_i)_{i\in I}$ are the maps $t\mapsto(\gamma_i(t))_{i\in I}$, where $\gamma_i$ is a path from $x_i$ to $y_i$ for every $i$ ({prf:ref}`prop-product-continuity`), and two of them are homotopic if and only if all their components are homotopic ({prf:ref}`prop-path-homotopy-operations`(5)). So the functor is bijective on the morphisms between any two objects. The inverse maps form a functor, since the functor is compatible with composition.
:::

% history

Classes of paths first appear for closed paths. In 1895 Poincaré considered the closed contours on
a manifold that start from a point $M_0$, wrote $C\equiv0$ if a contour $C$ reduces to a path that
is traversed forwards and then backwards, and introduced equivalences between sums of contours. If
three paths lead from $M_0$ to $M_1$, the contour made of the first and the third is equivalent to
the sum of the contour made of the first and the second and the contour made of the second and the
third. Poincaré stresses that the order of the terms in a sum must not be changed (§12 of
{cite}`Poincare1895`). The group that he obtains is the fundamental group.

Groupoids were defined by Brandt in 1926 {cite:p}`Brandt1926`. The fundamental groupoid has a
central role in the book of Brown, whose first edition appeared in 1968. Brown reports in the
preface to the second edition that he was led to it by an exercise on the fundamental groupoid of
a union of two spaces. Its solution gives a theorem that computes the fundamental group of the
circle, which the usual theorem for the fundamental group of a union does not do (p. xvi of
{cite}`Brown2006`). The book also has the groupoid of a product of two spaces (Section 6.4, no.
6.4.4 of {cite}`Brown2006`).

Spanier's book, from 1966, first defines the homotopy groups by means of suspensions (Chapter 1,
Section 6 of {cite}`Spanier1966`). It then introduces the category of path classes, also called
the fundamental groupoid (Chapter 1, Section 7 of {cite}`Spanier1966`), and obtains from it the
fundamental group, which is shown to be isomorphic to the first homotopy group (Chapter 1, Section
8 of {cite}`Spanier1966`). The text follows Section 2.5 of tom Dieck's book
{cite:p}`tomDieck2008`, with its convention that the composite $[\delta]\circ[\gamma]$ is the
class of $\gamma\cdot\delta$. Hatcher proves the same laws for the concatenation of paths and
restricts himself to groups (Section 1.1 of {cite}`Hatcher2002`).

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/Homotopy/Path.lean` and `AlgebraicTopology/FundamentalGroupoid/Basic.lean`, by Shing Tak Lam, `Topology/Homotopy/Product.lean` and `AlgebraicTopology/FundamentalGroupoid/Product.lean`, by Praneeth Kolichala, and `AlgebraicTopology/FundamentalGroupoid/InducedMaps.lean`, by Praneeth Kolichala and Yury G. Kudryashov. The files do not contain {prf:ref}`lem-homotopy-square`, and of {prf:ref}`ex-fundamental-groupoids` they contain only the case of a one-point space.
