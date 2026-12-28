(sec-finite-simplicial-sets-and-products)=
# Finite simplicial sets and products

A simplicial set with finitely many nondegenerate simplices behaves like a finite set: it is built from finitely many
standard simplices, and a map from it into a union of a growing family lands in one member of the family.
Products of simplicial sets are harder to picture, because a product of two simplices has to be cut into simplices.

For example, the square $\Delta[1]\times\Delta[1]$ has two nondegenerate $2$-simplices. They are the two ways to walk from the corner $(0,0)$
to the corner $(1,1)$ in single steps, through $(1,0)$ or through $(0,1)$. The two triangles share the diagonal, which is the edge from
$(0,0)$ to $(1,1)$. So the product of two edges is $2$-dimensional, as it should be, although no $2$-simplex of $\Delta[1]$ is nondegenerate.

This page contains the following statements.

* {prf:ref}`def-simplicial-dimension` introduces the dimension of a simplicial set.
* {prf:ref}`prop-simplicial-dimension` describes the dimension of subsets, images, and colimits.
* {prf:ref}`def-finite-simplicial-set` introduces finite simplicial sets.
* {prf:ref}`prop-finite-simplicial-sets` characterises them and gives their stability properties.
* {prf:ref}`prop-nondegenerate-product-simplices` describes the simplices of a product of two standard simplices.
* {prf:ref}`prop-simplicial-product-dimension` computes the dimension of products and shows that products of finite simplicial sets are finite.
* {prf:ref}`thm-prism-filtration` builds the prism $\Delta[n]\times\Delta[1]$ from $n+1$ simplices.
* {prf:ref}`def-simplicial-function-complex` introduces the function complex of two simplicial sets.
* {prf:ref}`thm-simplicial-exponential-law` is the exponential law for function complexes.
* {prf:ref}`thm-finite-simplicial-sets-compact` characterises finite simplicial sets by maps into filtered colimits.

We use simplicial sets, their products, and the standard simplices from {prf:ref}`def-simplicial-set`, and the degenerate and
nondegenerate simplices from {prf:ref}`def-degenerate-simplex`.

:::{prf:definition} Dimension of a simplicial set
:label: def-simplicial-dimension

Let $k\geq-1$ be an integer. A simplicial set $X$ has *dimension at most $k$* if every $n$-simplex of $X$ with $n>k$ is degenerate.
It is *finite-dimensional* if it has dimension at most $k$ for some $k$, and the least such $k$ is its *dimension*. The empty simplicial set has dimension $-1$.
:::

:::{prf:proposition} Dimension of subsets, images, and colimits
:label: prop-simplicial-dimension

Let $k\geq-1$, and let $X$ and $Y$ be simplicial sets.

1. $X$ has dimension at most $k$ if and only if $\operatorname{sk}_kX=X$. If this holds, then every simplicial map $X\to Y$ has its values in $\operatorname{sk}_kY$.
1. For $n\geq0$ the simplicial set $\Delta[n]$ has dimension $n$, and a simplicial subset of $\Delta[n]$ other than $\Delta[n]$ has dimension at most $n-1$.
1. If $X$ has dimension at most $k$, then so does every simplicial subset of $X$, and so does $Y$ if there is an epimorphism $X\to Y$.
1. A colimit of simplicial sets of dimension at most $k$ has dimension at most $k$. A union of simplicial subsets of $X$ has dimension at most $k$
   if and only if each of them has.

:::

:::{prf:proof}
By {prf:ref}`thm-eilenberg-zilber-lemma` every simplex is $p^*y$ with $y$ nondegenerate, so $X$ is the union of the simplicial
subsets that its nondegenerate simplices generate. If none of these simplices has dimension greater than $k$, then
$\operatorname{sk}_kX=X$. Conversely, suppose that $\operatorname{sk}_kX=X$ and that $x$ is a simplex of dimension $n>k$. Then $x=\theta^*y$ with $y$ of dimension at most $k<n$, so
$x$ is degenerate. If $X$ has dimension at most $k$ and $f\colon X\to Y$ is a simplicial map, then $f(\theta^*y)=\theta^*f(y)$, and the simplex $f(y)$ of dimension at most $k$ belongs
to $\operatorname{sk}_kY$ by {prf:ref}`thm-eilenberg-zilber-lemma`. This proves (1).

By {prf:ref}`prop-nondegenerate-standard-simplices` the nondegenerate $d$-simplices of $\Delta[n]$ are the monotone
injections $[d]\to[n]$. There is none for $d>n$, and the only one for $d=n$ is the identity. The identity is not in $\partial\Delta[n]$, which contains
every simplicial subset other than $\Delta[n]$ by {prf:ref}`prop-boundary-union-of-facets`(2). Together with {prf:ref}`prop-simplicial-subset-degeneracy` this gives (2).

Part (3) follows from {prf:ref}`prop-simplicial-subset-degeneracy`, since a simplicial map preserves degenerate simplices and an epimorphism is surjective in every degree by
{prf:ref}`prop-simplicial-limits-colimits`. For (4), every simplex of a colimit is the image of a simplex of one of the simplicial sets in the diagram, since colimits are
computed degree by degree. So it is degenerate if its dimension is greater than $k$. The same argument applies to a union, and the converse for unions is (3).
:::

:::{prf:definition} Finite simplicial set
:label: def-finite-simplicial-set

A simplicial set is *finite* if it has only finitely many nondegenerate simplices.
:::

:::{prf:proposition} Finite simplicial sets
:label: prop-finite-simplicial-sets

For a simplicial set $X$ the following are equivalent.

1. $X$ is finite.
1. $X$ is finite-dimensional, and each of the sets $X_n$ is finite.
1. There is an epimorphism from a coproduct of finitely many standard simplices to $X$.

In particular standard simplices are finite. Simplicial subsets of finite simplicial sets are finite, and so are the images of finite simplicial sets under simplicial maps and the colimits
of diagrams of finite simplicial sets that are indexed by a category with finitely many objects.
:::

:::{prf:proof}
Suppose that (1) holds, and let $x_1,\dots,x_r$ be the nondegenerate simplices of $X$, where $x_i$ has dimension $n_i$. By {prf:ref}`prop-simplicial-yoneda` they define
a simplicial map $\coprod_i\Delta[n_i]\to X$. It is surjective in every degree by {prf:ref}`thm-eilenberg-zilber-lemma`, so
it is an epimorphism by {prf:ref}`prop-simplicial-limits-colimits`, and (3) holds.

The sets $\Delta[n]_m$ of monotone maps $[m]\to[n]$ are finite, and $\Delta[n]$ has dimension $n$ by {prf:ref}`prop-simplicial-dimension`. So a coproduct of finitely many standard simplices satisfies (2).
By {prf:ref}`prop-simplicial-dimension`(3) this passes to $X$ in (3). Finally (2) implies (1), since the nondegenerate simplices have bounded dimension.

Condition (2) passes to simplicial subsets by {prf:ref}`prop-simplicial-dimension`(3), and condition (3) passes to images. A colimit of a diagram $(X_j)$ is an image of the coproduct $\coprod_jX_j$. If the $X_j$ are finite
and finite in number, then (3) holds for this coproduct.
:::

:::{prf:proposition} Simplices of a product of standard simplices
:label: prop-nondegenerate-product-simplices

Let $p,q\geq0$, and order $[p]\times[q]$ by $(a,b)\leq(a',b')$ if $a\leq a'$ and $b\leq b'$.

1. The $m$-simplices of $\Delta[p]\times\Delta[q]$ are the monotone maps $z\colon[m]\to[p]\times[q]$, with
   $\theta^*z=z\circ\theta$. Such a simplex is nondegenerate if and only if $z$ is injective, and this holds if and only if $z(i)<z(i+1)$ for $0\leq i<m$.
1. For simplices $z$ and $w$ we have $z\in\langle w\rangle$ if and only if the image of $z$ is contained in the image of $w$. A nondegenerate simplex is determined by its image, which is a chain
   in $[p]\times[q]$.
1. Every nondegenerate simplex has dimension at most $p+q$. A $(p+q)$-simplex $z$ is nondegenerate if and only if the two coordinates of $z(i)$ add up to $i$ for all $i$. Every simplex is contained in
   $\langle z\rangle$ for some nondegenerate $(p+q)$-simplex $z$.

:::

:::{prf:proof}
A pair of monotone maps $[m]\to[p]$ and $[m]\to[q]$ is a monotone map to $[p]\times[q]$. If $z=w\circ\theta$ with $\theta\colon[m]\to[\ell]$ and $\ell<m$, then $z$ is not injective.
Conversely, suppose that a monotone $z$ is not injective. Then $z(i)=z(j)$ for some $i<j$, and $z(i)\leq z(i+1)\leq z(j)$ gives $z(i)=z(i+1)$. So $z$ factors through $\sigma_i\colon[m]\to[m-1]$ and is
degenerate. A monotone map $z$ is injective if and only if $z(i)\neq z(i+1)$ for all $i$. This proves (1).

In (2) it is clear that $w\circ\theta$ has its image in that of $w$. Conversely, let $w\colon[\ell]\to[p]\times[q]$, and suppose that $\operatorname{im}z\subseteq\operatorname{im}w$.
Define $\theta(i)$ as the least $t$ with $w(t)=z(i)$. If $i\leq j$ and $\theta(j)<\theta(i)$, then $z(j)=w(\theta(j))\leq w(\theta(i))=z(i)$, so $z(i)=z(j)$ and $\theta(i)=\theta(j)$, a contradiction.
So $\theta$ is monotone and $z=w\circ\theta$. The image of a monotone map is a chain. An injective monotone map lists its image in increasing order, so it is determined by the image.

For (3), let $h(a,b)=a+b$. Along a strictly increasing map $z$ the integers $h(z(i))$ increase strictly between $0$ and $p+q$, so $m\leq p+q$. For $m=p+q$ this forces $h(z(i))=i$, and
conversely $h(z(i))=i$ for all $i$ makes $z$ injective. By (2) it remains to see that the image $C$ of any simplex is contained in the image of a nondegenerate $(p+q)$-simplex.
Add $(0,0)$ and $(p,q)$ to the chain $C$. Between two consecutive elements $(a,b)<(a',b')$ insert the elements $(a+1,b),\dots,(a',b)$ and then $(a',b+1),\dots,(a',b'-1)$, as far as they are not yet present. The result is a chain on which $h$ takes every value from
$0$ to $p+q$ exactly once.
:::

:::{prf:proposition} Dimension and finiteness of products
:label: prop-simplicial-product-dimension

Let $X$ and $Y$ be simplicial sets.

1. If $X$ has dimension at most $p$ and $Y$ has dimension at most $q$, where $p,q\geq0$, then $X\times Y$ has dimension at most $p+q$.
1. If $X$ and $Y$ are finite, then so is $X\times Y$, and so is $X\times_ZY$ for all simplicial maps $X\to Z$ and $Y\to Z$.

:::

:::{prf:proof}
Let $x$ and $y$ run through the nondegenerate simplices of $X$ and of $Y$, of dimensions $r$ and $s$. By {prf:ref}`prop-simplicial-yoneda` each pair defines a simplicial map
$\Delta[r]\times\Delta[s]\to X\times Y$. By {prf:ref}`thm-eilenberg-zilber-lemma` each simplex of $X\times Y$ has the form $(\theta^*x,\eta^*y)$, so it belongs to the image of one of these maps.
By {prf:ref}`prop-nondegenerate-product-simplices` the simplicial set $\Delta[r]\times\Delta[s]$ has dimension at most $r+s$, and it has finitely many simplices in each degree. So it is finite by
{prf:ref}`prop-finite-simplicial-sets`. Now (1) follows from {prf:ref}`prop-simplicial-dimension`, applied to the images and to their union. If $X$ and $Y$ are finite, there are finitely many pairs, and
$X\times Y$ is an image of the finite coproduct of the $\Delta[r]\times\Delta[s]$. So it is finite by {prf:ref}`prop-finite-simplicial-sets`. The fibre product $X\times_ZY$ is a simplicial subset
of $X\times Y$ by {prf:ref}`prop-simplicial-limits-colimits`.
:::

:::{prf:theorem} Decomposition of the prism
:label: thm-prism-filtration

Let $n\geq0$. For $0\leq i\leq n$ let $h_i\colon[n+1]\to[n]\times[1]$ be the map with $h_i(t)=(t,0)$ for $t\leq i$ and $h_i(t)=(t-1,1)$ for $t>i$.

1. The simplices $h_0,\dots,h_n$ are the nondegenerate $(n+1)$-simplices of $\Delta[n]\times\Delta[1]$.
1. Let $P_j=\langle h_0\rangle\cup\dots\cup\langle h_j\rangle$. Then $P_0\subseteq P_1\subseteq\dots\subseteq P_n=\Delta[n]\times\Delta[1]$.
1. For $0\leq j<n$ we have $d_{j+1}h_j=d_{j+1}h_{j+1}$, and $P_j\cap\langle h_{j+1}\rangle$ is the simplicial subset generated by this $n$-simplex. The square

   $$
   \begin{array}{ccc}
   \Delta[n]&\longrightarrow&P_j\\
   {\scriptstyle(\delta_{j+1})_*}\downarrow&&\downarrow\\
   \Delta[n+1]&\longrightarrow&P_{j+1}
   \end{array}
   $$

   is a pushout, where the lower map belongs to $h_{j+1}$ and the upper one to $d_{j+1}h_{j+1}$.

:::

:::{prf:proof}
By {prf:ref}`prop-nondegenerate-product-simplices` a nondegenerate $(n+1)$-simplex is a map $z$ such that the coordinates of $z(t)$ add up to $t$. Its second coordinate is monotone, starts at $0$, and ends at $1$. So
$z=h_i$, where $i$ is the last index at which the second coordinate is $0$. This proves (1). By the same proposition every simplex belongs to some $\langle h_i\rangle$, which proves (2).

The image of $h_i$ is the chain $C_i=\{(a,0):a\leq i\}\cup\{(a,1):a\geq i\}$. Both $h_j$ and $h_{j+1}$, composed with $\delta_{j+1}$, omit exactly one element of the image, namely $(j,1)$ and $(j+1,0)$. So both give the injective monotone map $k_j\colon[n]\to[n]\times[1]$ with the image
$K_j=\{(a,0):a\leq j\}\cup\{(a,1):a>j\}$. For $i\leq j$ we have $C_i\cap C_{j+1}=\{(a,0):a\leq i\}\cup\{(a,1):a>j\}\subseteq K_j$, with equality for $i=j$. By {prf:ref}`prop-nondegenerate-product-simplices`(2) a simplex belongs to $\langle h_i\rangle$ if and only if its image is contained in $C_i$. So
$P_j\cap\langle h_{j+1}\rangle=\langle k_j\rangle$.

By {prf:ref}`prop-simplicial-union-colimit`(1) the simplicial set $P_{j+1}=P_j\cup\langle h_{j+1}\rangle$ is the pushout of $P_j$ and $\langle h_{j+1}\rangle$ along $\langle k_j\rangle$. Since $h_{j+1}$ and $k_j$ are injective, the maps
$\Delta[n+1]\to\langle h_{j+1}\rangle$ and $\Delta[n]\to\langle k_j\rangle$ that belong to them are injective in every degree, and they are surjective by the definition of the generated simplicial subsets. So
they are isomorphisms, and they identify the inclusion $\langle k_j\rangle\subseteq\langle h_{j+1}\rangle$ with $(\delta_{j+1})_*$.
:::

:::{prf:definition} Function complex
:label: def-simplicial-function-complex

Let $X$ and $Y$ be simplicial sets. The *function complex* $\mathbf{Hom}(X,Y)$ is the simplicial set whose $n$-simplices are the simplicial maps $X\times\Delta[n]\to Y$. For $\theta\colon[m]\to[n]$ the operator $\theta^*$ is the composition
with $\mathrm{id}_X\times\theta_*\colon X\times\Delta[m]\to X\times\Delta[n]$. The *evaluation map* $\mathrm{ev}\colon X\times\mathbf{Hom}(X,Y)\to Y$ sends the pair $(x,f)$ of $n$-simplices to $f(x,\mathrm{id}_{[n]})$.
:::

In particular the vertices of $\mathbf{Hom}(X,Y)$ are the simplicial maps $X\to Y$, and its edges are the homotopies between them in the sense of {prf:ref}`def-simplicial-set`. The evaluation map is simplicial, since
$\theta^*f(x,\mathrm{id}_{[n]})=f(\theta^*x,\theta)=(\theta^*f)(\theta^*x,\mathrm{id}_{[m]})$.

:::{prf:theorem} Exponential law
:label: thm-simplicial-exponential-law

Let $K$, $X$, and $Y$ be simplicial sets. The rule that sends a simplicial map $g\colon K\to\mathbf{Hom}(X,Y)$ to

$$
X\times K\xrightarrow{\mathrm{id}_X\times g}X\times\mathbf{Hom}(X,Y)\xrightarrow{\mathrm{ev}}Y
$$

is a bijection between the simplicial maps $K\to\mathbf{Hom}(X,Y)$ and the simplicial maps $X\times K\to Y$. It is natural in all variables. So the functor $X\times-$ is left adjoint to $\mathbf{Hom}(X,-)$, and it
preserves colimits. Moreover there is a natural isomorphism $\mathbf{Hom}(X\times K,Y)\cong\mathbf{Hom}(K,\mathbf{Hom}(X,Y))$.
:::

:::{prf:proof}
Let $f\colon X\times K\to Y$ be a simplicial map. For $c\in K_n$ let $g(c)\in\mathbf{Hom}(X,Y)_n$ be the composite of $\mathrm{id}_X\times c\colon X\times\Delta[n]\to X\times K$ and $f$, where $c$ also denotes the map that belongs to $c$. So
$g(c)(x,\varphi)=f(x,\varphi^*c)$. By {prf:ref}`prop-simplicial-yoneda` the map $g$ commutes with the operators $\theta^*$. The map that the rule assigns to $g$ sends
$(x,c)$ to $g(c)(x,\mathrm{id}_{[n]})=f(x,c)$.

Conversely, let $g\colon K\to\mathbf{Hom}(X,Y)$ be a simplicial map and $f(x,c)=g(c)(x,\mathrm{id}_{[n]})$. For $c\in K_n$, $\varphi\in\Delta[n]_m$, and $x\in X_m$ we have

$$
f(x,\varphi^*c)=g(\varphi^*c)(x,\mathrm{id}_{[m]})=(\varphi^*g(c))(x,\mathrm{id}_{[m]})=g(c)(x,\varphi).
$$

So the construction above gives back $g$. The formula for $f$ shows that the bijection is natural in $K$, $X$, and $Y$. So $X\times-$ is left adjoint to $\mathbf{Hom}(X,-)$, and it
preserves colimits by {prf:ref}`thm-adjoints-preserve-limits`.

For the last claim, the $n$-simplices of $\mathbf{Hom}(X\times K,Y)$ are the simplicial maps $X\times(K\times\Delta[n])\to Y$. They correspond to the simplicial maps $K\times\Delta[n]\to\mathbf{Hom}(X,Y)$, which are the
$n$-simplices of $\mathbf{Hom}(K,\mathbf{Hom}(X,Y))$. This is compatible with the operators $\theta^*$ by naturality.
:::

:::{prf:theorem} Finite simplicial sets and filtered colimits
:label: thm-finite-simplicial-sets-compact

A simplicial set $X$ is finite if and only if the functor $\mathrm{Hom}(X,-)\colon\mathbf{sSet}\to\mathbf{Set}$ preserves filtered colimits. So if $X$ is finite and $Y$ is the colimit of a small filtered diagram
$(Y_j)$ of simplicial sets, then every simplicial map $X\to Y$ factors through some $Y_j$, and two maps $X\to Y_j$ with the same composite to $Y$ become equal in some $Y_k$.
:::

:::{prf:proof}
For $X=\Delta[n]$ the functor $\mathrm{Hom}(X,-)$ is isomorphic to $Y\mapsto Y_n$ by {prf:ref}`prop-simplicial-yoneda`. It preserves all small colimits by {prf:ref}`prop-simplicial-limits-colimits`.
If $X$ is a colimit of a finite diagram $(X_i)$ such that the functors $\mathrm{Hom}(X_i,-)$ preserve filtered colimits, then so does $\mathrm{Hom}(X,-)$. Indeed, $\mathrm{Hom}(X,-)$ is the limit of the functors
$\mathrm{Hom}(X_i,-)$ by {prf:ref}`prop-representables-preserve-limits`, and finite limits commute with filtered colimits of sets by {prf:ref}`thm-filtered-colimits-finite-limits`. This applies to coproducts of finitely many standard simplices.

Now let $X$ be finite. By {prf:ref}`prop-finite-simplicial-sets` there is an epimorphism $f\colon P\to X$ from a coproduct $P$ of finitely many standard simplices. By {prf:ref}`prop-simplicial-product-dimension` the simplicial set $P\times_XP$ is finite, so there is
an epimorphism $Q\to P\times_XP$ of the same kind. By {prf:ref}`prop-simplicial-limits-colimits`(3) the map $f$ is the coequaliser of the two projections $P\times_XP\to P$, and hence of the two composites $Q\to P$. So $\mathrm{Hom}(X,-)$ preserves filtered colimits.

Conversely, suppose that $\mathrm{Hom}(X,-)$ preserves filtered colimits. The finite simplicial subsets of $X$, ordered by inclusion, are a filtered diagram, since the union of two of them is finite. Its colimit is $X$, since every simplex $x$ belongs to the finite simplicial set
$\langle x\rangle$, an image of a standard simplex. So the identity of $X$ factors through the inclusion of a finite simplicial subset $A$. Then $A=X$, and $X$ is finite.

The last claim spells out what it means that $\mathrm{Hom}(X,Y)$ is the colimit of the sets $\mathrm{Hom}(X,Y_j)$, by the description of filtered colimits in {prf:ref}`thm-filtered-colimits-finite-limits`.
:::

% history

Gabriel and Zisman define the dimension of a simplicial set by its skeletons, introduce the
function complex together with its adjunction, and describe the product of two standard simplices
by the maximal chains in the product of the ordered sets (Sections II.2.5.3, II.3.6, and II.5.5 of
{cite}`GabrielZisman1967`).

Goerss and Jardine list the simplices $h_0,\dots,h_n$ of the prism and their faces, and they
attach them one after the other in order to compare different families of anodyne extensions
(proof of Proposition I.4.2, pp. 17–18 of {cite}`GoerssJardine2009`). They introduce function
complexes and prove the exponential law (Section I.5 and Proposition I.5.1 of
{cite}`GoerssJardine2009`).

Hovey calls a simplicial set finite if it has finitely many nondegenerate simplices, and shows
that maps out of such a simplicial set commute with the colimits of sequences (Section 3.1 and
Lemma 3.1.2 of {cite}`Hovey1999`). Cisinski extends this to all filtered colimits (Corollary
1.3.12 of {cite}`Cisinski2019`). Fritsch and Piccinini observe that the dimensions add up in a
product (p. 160 of {cite}`FritschPiccinini1990`), and Riehl and Verity describe the nondegenerate
simplices of highest dimension in a product of two standard simplices (Digression D.3.9 of
{cite}`RiehlVerity2022`). Lurie treats the dimension of a simplicial set (Definition 1.1.3.1 and
Proposition 1.1.3.6 of {cite}`Kerodon`). The same work identifies the nondegenerate simplices of
highest dimension in a product of standard simplices with shuffles (Notation 2.5.7.2 of
{cite}`Kerodon`), and proves that the finite simplicial sets are exactly the ones from which the
maps commute with all filtered colimits (Proposition 3.6.1.9 of {cite}`Kerodon`).

% formalisation-note

In the `AlgebraicTopology/SimplicialSet` folder of Mathlib, Joël Riou treats dimension in `Dimension.lean`, finite simplicial sets in `Finite.lean`, `FiniteProd.lean`, and `FiniteColimits.lean`, and products of standard simplices in
`ProdStdSimplex.lean`. The prism is decomposed in `ProdStdSimplexOne.lean`, and it is shown in `Presentable.lean` that finite simplicial sets are finitely presentable. The converse in {prf:ref}`thm-finite-simplicial-sets-compact` is not stated there.
Jack McKoen constructs function complexes for all functors with values in sets, in `CategoryTheory/Monoidal/Closed/FunctorToTypes.lean`. Mathlib counts the dimension from above: `HasDimensionLT` with bound $d$ means that the dimension is at most $d-1$.
