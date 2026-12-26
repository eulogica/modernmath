(sec-h-spaces)=
# H-spaces

An H-space is a topological space with a continuous multiplication that has a unit up to homotopy. If moreover the multiplication is associative up to homotopy and has inverses up to homotopy, the space is an H-group. Topological groups are H-groups, and so are loop spaces, whose multiplication is the concatenation of loops ({prf:ref}`thm-loop-space-h-group`).

An H-space structure passes to products and along homotopy equivalences whose maps and homotopies respect the base points ({prf:ref}`prop-h-space-constructions`). The homotopy classes of the maps from a space into an H-group form a group ({prf:ref}`thm-h-space-maps`). The multiplication of an H-space also gives the product of its homotopy groups at the homotopy unit, and this forces the fundamental group at this point to be abelian ({prf:ref}`thm-h-space-homotopy-groups`). In particular the fundamental group of a topological group is abelian, at every point.

The homotopies in the definition of an H-space keep the unit fixed. The loop spaces $\Omega^n(X,x)$, the constant loops $c_x$, and the operations $\alpha\cdot_i\beta$ and $\overline{\alpha}^{\,i}$ are those of {prf:ref}`def-loop-space`.

## Multiplications up to homotopy

:::{prf:definition} H-space
:label: def-h-space

An *H-space* is a topological space $X$ with a continuous map $m\colon X\times X\to X$, the *multiplication*, and a point $e\in X$, the *homotopy unit*, such that $m(e,e)=e$ and the maps $x\mapsto m(e,x)$ and $x\mapsto m(x,e)$ from $X$ to $X$ are homotopic relative to $\{e\}$ to the identity map.

Let $X$ be an H-space with the multiplication $m$ and the homotopy unit $e$.

1. $X$ is *homotopy associative* if the maps $(x,y,z)\mapsto m(m(x,y),z)$ and $(x,y,z)\mapsto m(x,m(y,z))$ from $X\times X\times X$ to $X$ are homotopic relative to $\{(e,e,e)\}$.
1. $X$ is *homotopy commutative* if the maps $(x,y)\mapsto m(x,y)$ and $(x,y)\mapsto m(y,x)$ from $X\times X$ to $X$ are homotopic relative to $\{(e,e)\}$.
1. A *homotopy inverse* is a continuous map $\nu\colon X\to X$ with $\nu(e)=e$ such that the maps $x\mapsto m(x,\nu(x))$ and $x\mapsto m(\nu(x),x)$ are homotopic relative to $\{e\}$ to the constant map with value $e$.
1. $X$ is an *H-group* if it is homotopy associative and has a homotopy inverse.

:::

:::{prf:proposition} Constructions of H-spaces
:label: prop-h-space-constructions

1. Let $X$ be a topological space with a continuous map $m\colon X\times X\to X$ and a point $e$ such that $m(e,x)=x=m(x,e)$ for every $x\in X$. Then $X$ is an H-space with the multiplication $m$ and the homotopy unit $e$. In particular a topological group with its product and its identity element is an H-group, and $x\mapsto x^{-1}$ is a homotopy inverse.
1. Let $(X_i)_{i\in I}$ be H-spaces with multiplications $m_i$ and homotopy units $e_i$. Then $\prod_{i\in I}X_i$ is an H-space with the multiplication $((x_i)_{i\in I},(y_i)_{i\in I})\mapsto(m_i(x_i,y_i))_{i\in I}$ and the homotopy unit $(e_i)_{i\in I}$. If all $X_i$ are homotopy associative, then so is the product. The same holds for homotopy commutative H-spaces and for H-groups.
1. Let $X$ be an H-space with the multiplication $m$ and the homotopy unit $e$, let $Y$ be a topological space, and let $f\colon X\to Y$ and $g\colon Y\to X$ be continuous maps with $g(f(e))=e$ such that $f\circ g$ is homotopic to $\mathrm{id}_Y$ relative to $\{f(e)\}$. Then $Y$ is an H-space with the multiplication $(y,y')\mapsto f(m(g(y),g(y')))$ and the homotopy unit $f(e)$. If $X$ is homotopy commutative, then so is $Y$. If $g\circ f$ is homotopic to $\mathrm{id}_X$ relative to $\{e\}$ and $X$ is homotopy associative or an H-group, then so is $Y$.

:::

:::{prf:proof}
(1) The maps $x\mapsto m(e,x)$ and $x\mapsto m(x,e)$ are equal to the identity map. In a topological group the maps that are compared in {prf:ref}`def-h-space`(1) and (3) are equal.

(2) The multiplication is continuous, because its components are ({prf:ref}`prop-product-continuity`). The equality $m(e,e)=e$ holds in every component. Every other condition of {prf:ref}`def-h-space` says that two continuous maps $u,v\colon Z\to\prod_{i\in I}X_i$ are homotopic relative to a point $z_0\in Z$. In each case the components of $u$ and $v$ with index $i$ are composites $u_i\circ p_i$ and $v_i\circ p_i$ of a continuous map $p_i$ and the maps $u_i$ and $v_i$ of the same condition for $X_i$, which are homotopic relative to $\{p_i(z_0)\}$. So these components are homotopic relative to $\{z_0\}$ ({prf:ref}`prop-homotopy-operations`(2)), and $u$ and $v$ are homotopic relative to $\{z_0\}$ ({prf:ref}`prop-homotopy-operations`(3)). A homotopy inverse of the product is $(x_i)_{i\in I}\mapsto(\nu_i(x_i))_{i\in I}$, where $\nu_i$ is a homotopy inverse of $X_i$. It keeps the homotopy unit fixed, because $\nu_i(e_i)=e_i$ for every $i\in I$.

(3) Let $y_0=f(e)$ and $m'(y,y')=f(m(g(y),g(y')))$. The map $m'$ is continuous ({prf:ref}`prop-continuous-composition` and {prf:ref}`prop-product-continuity`), and $m'(y_0,y_0)=f(m(e,e))=y_0$. In the following all homotopies are relative to the point whose coordinates are $y_0$, and we use {prf:ref}`prop-homotopy-operations`(2) and (3) and the equality $g(y_0)=e$. The map $y\mapsto m'(y_0,y)=f(m(e,g(y)))$ is homotopic to $f\circ g$, and so to $\mathrm{id}_Y$. The same holds for $y\mapsto m'(y,y_0)$. If $X$ is homotopy commutative, the maps $(y,y')\mapsto f(m(g(y),g(y')))$ and $(y,y')\mapsto f(m(g(y'),g(y)))$ are homotopic.

Let $g\circ f$ be homotopic to $\mathrm{id}_X$ relative to $\{e\}$. Then $m'(m'(y,y'),y'')=f(m(g(f(m(g(y),g(y')))),g(y'')))$ gives a map of $(y,y',y'')$ that is homotopic to $f(m(m(g(y),g(y')),g(y'')))$, and $m'(y,m'(y',y''))$ gives a map that is homotopic to $f(m(g(y),m(g(y'),g(y''))))$. If $X$ is homotopy associative, these maps are homotopic. If $\nu$ is a homotopy inverse of $X$, let $\nu'=f\circ\nu\circ g$. Then $\nu'(y_0)=y_0$, and $y\mapsto m'(y,\nu'(y))=f(m(g(y),g(f(\nu(g(y))))))$ is homotopic to $y\mapsto f(m(g(y),\nu(g(y))))$, and so to the constant map with value $f(e)=y_0$. The same holds for $y\mapsto m'(\nu'(y),y)$. So $\nu'$ is a homotopy inverse of $Y$.
:::

:::{prf:example} Topological groups and convex sets
:label: ex-h-spaces

1. The circle group $\mathbb{S}$ and the groups $\mathrm{GL}_n(\mathbb{R})$ and $\mathrm{GL}_n(\mathbb{C})$ are topological groups ({prf:ref}`ex-topological-groups`), so they are H-groups by {prf:ref}`prop-h-space-constructions`(1).
1. Let $X$ be a topological space and $e\in X$ such that $\mathrm{id}_X$ is homotopic relative to $\{e\}$ to the constant map with value $e$. Then $X$ is a homotopy commutative H-group with the homotopy unit $e$ for every continuous map $m\colon X\times X\to X$ with $m(e,e)=e$. Indeed, let $Z$ be a topological space, $z_0\in Z$, and $f\colon Z\to X$ a continuous map with $f(z_0)=e$. By {prf:ref}`prop-homotopy-operations`(2) the map $f=\mathrm{id}_X\circ f$ is homotopic relative to $\{z_0\}$ to the constant map with value $e$. So any two such maps are homotopic relative to $\{z_0\}$, and all conditions of {prf:ref}`def-h-space` hold, with $\nu=\mathrm{id}_X$ as a homotopy inverse.
1. Let $C$ be a convex subset of a real topological vector space and $e\in C$. The map $(x,t)\mapsto(1-t)x+te$ is a homotopy relative to $\{e\}$ from $\mathrm{id}_C$ to the constant map with value $e$. So by (2) the set $C$ is an H-group with the multiplication $m(x,y)=\frac12(x+y)$, and every point of $C$ is a homotopy unit for it. The multiplication is commutative, but if $C$ has more than one point, it is not associative and has no unit. Indeed, if $u$ is a unit, then $x=\frac12(u+x)$ for every $x\in C$, so $C=\{u\}$. For $x\ne y$ we have $m(m(x,x),y)=\frac12(x+y)$ and $m(x,m(x,y))=\frac34x+\frac14y$, and these points are different.

:::

## Maps into H-spaces

:::{prf:theorem} Homotopy classes of maps into an H-space
:label: thm-h-space-maps

Let $Y$ be an H-space with the multiplication $m$ and the homotopy unit $e$. For a topological space $X$ and a set $A\subseteq X$ let $[X,Y]_A$ be the set of the continuous maps $f\colon X\to Y$ with $f(A)\subseteq\{e\}$, where two maps are identified if they are homotopic relative to $A$.

1. The product $[f][g]=[m\circ(f,g)]$, where $m\circ(f,g)$ is the map $x\mapsto m(f(x),g(x))$, is well defined on $[X,Y]_A$, and the class of the constant map with value $e$ is a two-sided unit. If $Y$ is an H-group with a homotopy inverse $\nu$, then $[X,Y]_A$ is a group, and the inverse of $[f]$ is $[\nu\circ f]$. If $Y$ is homotopy commutative, the product is commutative.
1. Let $X'$ be a topological space, $A'\subseteq X'$, and $p\colon X'\to X$ a continuous map with $p(A')\subseteq A$. The map $[X,Y]_A\to[X',Y]_{A'}$, $[f]\mapsto[f\circ p]$, is well defined and compatible with the products and the units.
1. The path components of $Y$ have a product such that the product of the components of $y$ and $y'$ is the component of $m(y,y')$, and the component of $e$ is a two-sided unit. If $Y$ is an H-group, $\pi_0(Y)$ is a group for this product.

:::

:::{prf:proof}
(1) If $f$ and $f'$ are homotopic relative to $A$ and $g$ and $g'$ are homotopic relative to $A$, then so are the maps $(f,g)$ and $(f',g')$ from $X$ to $Y\times Y$, and $m\circ(f,g)$ and $m\circ(f',g')$ ({prf:ref}`prop-homotopy-operations`(3) and (2)). These maps send $A$ into $\{e\}$, because $m(e,e)=e$. So the product is well defined. The other claims follow from the conditions of {prf:ref}`def-h-space` by composition with maps into $Y$, $Y\times Y$, and $Y\times Y\times Y$ ({prf:ref}`prop-homotopy-operations`(2)). For example, let $c$ be the constant map with value $e$. The map $m\circ(c,f)$ is the composite of $f$ and $y\mapsto m(e,y)$. Since $f(A)\subseteq\{e\}$, it is homotopic to $f$ relative to $A$. Similarly $m\circ(m\circ(f,g),h)$ is the composite of the map $(f,g,h)$, which sends $A$ into $\{(e,e,e)\}$, and $(y,y',y'')\mapsto m(m(y,y'),y'')$. If $Y$ is homotopy associative, it is homotopic relative to $A$ to $m\circ(f,m\circ(g,h))$.

(2) By {prf:ref}`prop-homotopy-operations`(2) the map is well defined. We have $(m\circ(f,g))\circ p=m\circ(f\circ p,g\circ p)$.

(3) Let $X$ be a space with one point and $A=\emptyset$. A map from $X$ to $Y$ is a point of $Y$, and a homotopy between two such maps is a path between the points. So $[X,Y]_A=\pi_0(Y)$, and (1) applies.
:::

:::{prf:theorem} Loop spaces are H-groups
:label: thm-loop-space-h-group

Let $X$ be a topological space, $x\in X$, $n\ge1$, and $1\le i\le n$.

1. The space $\Omega^n(X,x)$ is an H-group with the multiplication $(\alpha,\beta)\mapsto\alpha\cdot_i\beta$ and the homotopy unit $c_x$, and $\alpha\mapsto\overline{\alpha}^{\,i}$ is a homotopy inverse. In particular the loop space $\Omega(X,x)$ is an H-group for the concatenation of loops.
1. If $n\ge2$, the H-group $\Omega^n(X,x)$ is homotopy commutative, and the multiplications for two different values of $i$ are homotopic relative to $\{(c_x,c_x)\}$.
1. The group $\pi_0(\Omega^n(X,x))$ of {prf:ref}`thm-h-space-maps`(3) is the homotopy group $\pi_n(X,x)$ ({prf:ref}`def-homotopy-groups`).

:::

:::{prf:proof}
(1) The multiplication and the map $\alpha\mapsto\overline{\alpha}^{\,i}$ are continuous ({prf:ref}`prop-loop-space-maps`(3)). The homeomorphism $\alpha\mapsto\alpha^{(i)}$ of {prf:ref}`thm-iterated-loop-spaces`(2) carries them to the concatenation and the reversal of loops in the space $\Omega^{n-1}(X,x)$, and it carries $c_x$ to the constant loop. So it suffices to consider $\Omega(X,x)$, for an arbitrary space $X$. We have $c_x\cdot c_x=c_x$ and $\overline{c_x}=c_x$.

Let $\varphi\colon[0,1]\to[0,1]$ be a continuous map with $\varphi(0)=0$ and $\varphi(1)=1$. For $\alpha\in\Omega(X,x)$ and $t\in[0,1]$ let $h(\alpha,t)$ be the loop $s\mapsto\alpha((1-t)\varphi(s)+ts)$. The map $h\colon\Omega(X,x)\times[0,1]\to\Omega(X,x)$ is continuous by {prf:ref}`prop-loop-space-maps`(1), and $h(c_x,t)=c_x$ for every $t$. So $\alpha\mapsto\alpha\circ\varphi$ is homotopic to the identity map relative to $\{c_x\}$. We have
$$
c_x\cdot\alpha=\alpha\circ\varphi\quad\text{for }\varphi(s)=\max(2s-1,0),\qquad\alpha\cdot c_x=\alpha\circ\varphi\quad\text{for }\varphi(s)=\min(2s,1).
$$
So $c_x$ is a homotopy unit. Now let $\varphi$ be the map that is affine on $[0,\frac14]$, $[\frac14,\frac12]$, and $[\frac12,1]$ with $\varphi(0)=0$, $\varphi(\frac14)=\frac12$, $\varphi(\frac12)=\frac34$, and $\varphi(1)=1$. Then $(\alpha\cdot\beta)\cdot\gamma=(\alpha\cdot(\beta\cdot\gamma))\circ\varphi$. So the map $((\alpha,\beta,\gamma),t)\mapsto h(\alpha\cdot(\beta\cdot\gamma),t)$ shows that $\Omega(X,x)$ is homotopy associative.

Finally let $\varrho(s)=\min(2s,2-2s)$. Then $\alpha\cdot\overline{\alpha}=\alpha\circ\varrho$. For $\alpha\in\Omega(X,x)$ and $t\in[0,1]$ let $k(\alpha,t)$ be the map $s\mapsto\alpha((1-t)\varrho(s))$. Since $\varrho(0)=\varrho(1)=0$, it is a loop at $x$. The map $k$ is continuous by {prf:ref}`prop-loop-space-maps`(1), and $k(\alpha,0)=\alpha\cdot\overline{\alpha}$, $k(\alpha,1)=c_x$, and $k(c_x,t)=c_x$. So $\alpha\mapsto\alpha\cdot\overline{\alpha}$ is homotopic relative to $\{c_x\}$ to the constant map with value $c_x$. The map $(\alpha,t)\mapsto k(\overline{\alpha},t)$ shows the same for $\alpha\mapsto\overline{\alpha}\cdot\alpha$.

(2) Let $j\ne i$ be another number between $1$ and $n$. Let $K=\Omega^n(X,x)\times\Omega^n(X,x)$ and $k_0=(c_x,c_x)$. By (1) and {prf:ref}`thm-h-space-maps`(1) the set $M=[K,\Omega^n(X,x)]_{\{k_0\}}$ has two group structures, whose products $[f]\bullet[g]$ and $[f]*[g]$ are the classes of the maps $k\mapsto f(k)\cdot_ig(k)$ and $k\mapsto f(k)\cdot_jg(k)$. By {prf:ref}`prop-loop-space-maps`(5) they satisfy the assumption of {prf:ref}`thm-eckmann-hilton`, so they are equal and commutative. Apply this to the classes of the two projections $K\to\Omega^n(X,x)$. The first statement gives that $(\alpha,\beta)\mapsto\alpha\cdot_i\beta$ and $(\alpha,\beta)\mapsto\alpha\cdot_j\beta$ are homotopic relative to $\{k_0\}$, and the second that $(\alpha,\beta)\mapsto\alpha\cdot_i\beta$ and $(\alpha,\beta)\mapsto\beta\cdot_i\alpha$ are.

(3) By {prf:ref}`prop-homotopy-classes-loop-spaces`(1) the path components of $\Omega^n(X,x)$ are the elements of $\pi_n(X,x)$, and by {prf:ref}`thm-homotopy-group-structure`(1) and (2) the product of the classes of $\alpha$ and $\beta$ is the class of $\alpha\cdot_i\beta$ in both groups.
:::

:::{prf:theorem} Homotopy groups of an H-space
:label: thm-h-space-homotopy-groups

Let $X$ be an H-space with the multiplication $m$ and the homotopy unit $e$, and let $n\ge1$.

1. If $\alpha$ and $\beta$ are $n$-dimensional loops at $e$, then $[\alpha][\beta]=[m\circ(\alpha,\beta)]$ in $\pi_n(X,e)$. If $\nu$ is a homotopy inverse of $X$, then $[\alpha]^{-1}=[\nu\circ\alpha]$.
1. The group $\pi_n(X,e)$ is abelian. In particular the fundamental group $\pi_1(X,e)$ is abelian.
1. If $X$ is path-connected, the group $\pi_1(X,x)$ is abelian for every $x\in X$.
1. If $G$ is a topological group, the group $\pi_1(G,g)$ is abelian for every $g\in G$.

:::

:::{prf:proof}
(1) and (2) The set $\pi_n(X,e)$ is the set $[[0,1]^n,X]_A$ of {prf:ref}`thm-h-space-maps`(1) for $A=\partial[0,1]^n$. So it has, besides the product $[\alpha]\bullet[\beta]=[\alpha\cdot_1\beta]$ of the homotopy group, the product $[\alpha]*[\beta]=[m\circ(\alpha,\beta)]$. The class of the constant map is a two-sided unit for both. For $n$-dimensional loops $\alpha$, $\beta$, $\gamma$, and $\delta$ at $e$ we have
$$
m\circ(\alpha\cdot_1\beta,\gamma\cdot_1\delta)=(m\circ(\alpha,\gamma))\cdot_1(m\circ(\beta,\delta)).
$$
Indeed, both sides are given by $m\circ(\alpha,\gamma)$ where $s_1\le\frac12$ and by $m\circ(\beta,\delta)$ where $s_1\ge\frac12$, in each case with the coordinate $s_1$ replaced by $2s_1$ or $2s_1-1$. So the assumption of {prf:ref}`thm-eckmann-hilton` holds, and the two products are equal and commutative. If $\nu$ is a homotopy inverse, then $m\circ(\alpha,\nu\circ\alpha)$ is the composite of $\alpha$ and $x\mapsto m(x,\nu(x))$, so its class is the unit ({prf:ref}`prop-homotopy-operations`(2)).

(3) If $X$ is path-connected, $\pi_1(X,x)$ is isomorphic to $\pi_1(X,e)$ ({prf:ref}`prop-change-of-base-point`(2)).

(4) By {prf:ref}`prop-h-space-constructions`(1) the space $G$ is an H-space, and its homotopy unit is the identity element $e$. The translation $x\mapsto gx$ is a homeomorphism of $G$ onto itself that sends $e$ to $g$ ({prf:ref}`prop-translations`). It induces an isomorphism of $\pi_1(G,e)$ onto $\pi_1(G,g)$ by {prf:ref}`prop-homotopy-groups-functorial`(1).
:::

% history

The letter H stands for Hopf (Section 3.C of {cite}`Hatcher2002`; Section 4.5 of
{cite}`tomDieck2008`). Tom Dieck writes that Hopf studied the algebraic structure that the
multiplication gives on the homology and the cohomology of such a space (Section 19.6, p. 485 of
{cite}`tomDieck2008`). Serre used the term in 1951, for a space with a multiplication and an idempotent point whose translations
are homotopic to the identity map relative to this point, and proved that the spaces of loops are H-spaces (Chapter IV, Section 1,
p. 474 of {cite}`Serre1951`). In the book of Hu, from 1959, a homotopy unit of a continuous
multiplication is an idempotent point whose translations are homotopic to the identity map
relative to this point, as in {prf:ref}`def-h-space`. His first examples of H-spaces are the
spaces of loops and the topological groups. He proves that the fundamental group of an H-space is
abelian, with a direct construction of the homotopies, and that the product in it can be computed
with the multiplication of the space (Chapter III, Section 11 of {cite}`Hu1959`). He derives from
this that the higher homotopy groups are abelian (Chapter IV, Proposition 2.1 of {cite}`Hu1959`).

Eckmann and Hilton obtained the commutativity in 1962 from a statement about categories, in which
a structure on the source and a structure on the target of a set of morphisms induce the same
operation. They call the case of the fundamental group of a topological group classical (Theorems
4.17 and 5.4.4, and Section 5.3 of {cite}`EckmannHilton1962`). The proof of
{prf:ref}`thm-h-space-homotopy-groups` follows this idea.

The term H-group is in the book of Spanier, from 1966. He transfers the structure along homotopy
equivalences, shows that the homotopy classes of maps into an H-group form a group, and proves the
converse: if the homotopy classes of the maps from every pointed space $X$ into a pointed space
$P$ form a group, in a way that is natural in $X$, then $P$ is an H-group (Chapter 1, Section 5 of
{cite}`Spanier1966`). Tom Dieck describes H-groups as the group objects of the category of pointed
spaces and homotopy classes of maps (Section 4.5 of {cite}`tomDieck2008`). Hatcher remarks that
for CW complexes one gets the same spaces if the homotopies need not fix the unit, or if the unit
is strict (Section 3.C of {cite}`Hatcher2002`), and that the homotopy classes of maps into a
double loop space form an abelian group (Section 4.3, p. 396 of {cite}`Hatcher2002`).

% formalisation-note

H-spaces are formalised in Mathlib, in the file `Topology/Homotopy/HSpaces.lean`, by Filippo A. E. Nuccio and Junyan Xu, which says that it mainly follows Jean-Pierre Serre's paper *Homologie singulière des espaces fibrés. Applications*, from 1951. The file contains the definition of an H-space, products of two H-spaces, topological groups, and the H-space structure of the loop space $\Omega(X,x)$. It does not contain homotopy associativity and commutativity, homotopy inverses, {prf:ref}`prop-h-space-constructions`(3), {prf:ref}`ex-h-spaces`(2) and (3), {prf:ref}`thm-h-space-maps`, {prf:ref}`thm-loop-space-h-group`(2) and (3), or {prf:ref}`thm-h-space-homotopy-groups`.
