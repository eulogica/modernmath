(sec-ultrafilter-spaces)=
# Spaces of ultrafilters

The set of the ultrafilters on a set $X$ carries a topology in which the sets $\widehat{A}$ of the ultrafilters that
contain a given $A\subseteq X$ form a base ({prf:ref}`def-ultrafilter-space`). It is a compact Hausdorff space
({prf:ref}`thm-ultrafilter-space-compact`) that contains the discrete space $X$ as a dense subspace, and every map from
$X$ to a compact Hausdorff space extends to it in exactly one way ({prf:ref}`thm-ultrafilter-extension`). It is
therefore the Stone–Čech compactification of the discrete space $X$ ({prf:ref}`prop-stone-cech-discrete`), and the
Stone–Čech compactification of any topological space is a quotient of such a space
({prf:ref}`def-stone-cech-compactification`).

Filters, ultrafilters and their images are those of {prf:ref}`def-ultrafilter` and {prf:ref}`def-filter-convergence` and
of {prf:ref}`prop-ultrafilter-images`; compact sets are those of {prf:ref}`def-compact-space`. The number of
the points of the space is computed in {prf:ref}`thm-number-of-ultrafilters`.

:::{prf:definition} Ultrafilter space
:label: def-ultrafilter-space

Let $X$ be a set and $\operatorname{Ult}(X)$ the set of the ultrafilters on $X$. For $A\subseteq X$ let
$$
\widehat{A}=\{u\in\operatorname{Ult}(X):A\in u\}.
$$
Since $\widehat{A}\cap\widehat{B}=\widehat{A\cap B}$ for all $A,B\subseteq X$ ({prf:ref}`prop-ultrafilter-properties`)
and $\widehat{X}=\operatorname{Ult}(X)$, the sets $\widehat{A}$ form a base of the topology that they generate
({prf:ref}`prop-topological-basis`). The set $\operatorname{Ult}(X)$ with this topology is the *ultrafilter
space* of $X$ (Chapter I, §9, Exercises 25 and 26 of {cite}`Bourbaki1989`). For $x\in X$ let $\pi_X(x)$ be the principal
ultrafilter at $x$; this defines a map $\pi_X\colon X\to\operatorname{Ult}(X)$.
:::

:::{prf:proposition} Basic properties of ultrafilter spaces
:label: prop-ultrafilter-space

Let $X$ be a set.

1. For all $A,B\subseteq X$ we have $\widehat{A\cap B}=\widehat{A}\cap\widehat{B}$,
   $\widehat{A\cup B}=\widehat{A}\cup\widehat{B}$ and $\widehat{X\setminus A}=\operatorname{Ult}(X)\setminus\widehat{A}$. Every
   set $\widehat{A}$ is clopen, and $\pi_X^{-1}(\widehat{A})=A$.
1. The map $\pi_X$ is a dense embedding of the discrete space $X$ in $\operatorname{Ult}(X)$, and
   $\overline{\pi_X(A)}=\widehat{A}$ for every $A\subseteq X$.
1. Let $u\in\operatorname{Ult}(X)$. The map $\pi_X$ has limit $u$ along the ultrafilter $u$, and a set $A\subseteq X$ belongs
   to $u$ if and only if $\pi_X^{-1}(N)\subseteq A$ for some neighbourhood $N$ of $u$.

For the first assertion of (2) see Chapter I, §9, Exercises 25(c) and 26 of {cite}`Bourbaki1989`.
:::

:::{prf:proof}
(1) The three equalities restate properties of ultrafilters ({prf:ref}`prop-ultrafilter-properties`). The set
$\widehat{A}$ and its complement $\widehat{X\setminus A}$ are open. The set $A$ belongs to the principal ultrafilter at $x$ if
and only if $x\in A$.

(2) By (1) the inverse image under $\pi_X$ of the topology of $\operatorname{Ult}(X)$ contains every subset $A$ of $X$, so it is
the discrete topology, and $\pi_X$ is inducing. If $x\neq y$, the ultrafilter $\pi_X(x)$ contains $\{x\}$ and $\pi_X(y)$ does not,
so $\pi_X$ is injective. The set $\widehat{A}$ is closed and contains $\pi_X(A)$. Let $u\in\widehat{A}$, and let $\widehat{B}$ be a
set of the base that contains $u$. Then $A\cap B\in u$, so there is $x\in A\cap B$, and $\pi_X(x)\in\widehat{B}\cap\pi_X(A)$.
So $u\in\overline{\pi_X(A)}$ ({prf:ref}`prop-topological-basis`). For $A=X$ this shows that $\pi_X(X)$ is dense.

(3) The sets $\widehat{A}$ with $A\in u$ form a fundamental system of neighbourhoods of $u$
({prf:ref}`prop-topological-basis`), and $\pi_X^{-1}(\widehat{A})=A$. So $\pi_X$ has limit $u$ along $u$
({prf:ref}`prop-map-limits`), and if $A\in u$, we may take $N=\widehat{A}$. Conversely, if $N$ is a neighbourhood of $u$
with $\pi_X^{-1}(N)\subseteq A$, there is $B\in u$ with $\widehat{B}\subseteq N$, so $B\subseteq A$ and $A\in u$.
:::

:::{prf:theorem} Ultrafilter spaces are compact Hausdorff spaces
:label: thm-ultrafilter-space-compact

Let $X$ be a set. Every ultrafilter $\mathcal{U}$ on the space $\operatorname{Ult}(X)$ converges to exactly one point, the
ultrafilter
$$
\{A\subseteq X:\widehat{A}\in\mathcal{U}\}.
$$
In particular $\operatorname{Ult}(X)$ is a compact Hausdorff space
(Chapter I, §9, Exercise 26 of {cite}`Bourbaki1989`).
:::

:::{prf:proof}
Let $w=\{A\subseteq X:\widehat{A}\in\mathcal{U}\}$. We have $\widehat{X}=\operatorname{Ult}(X)\in\mathcal{U}$ and
$\widehat{\emptyset}=\emptyset\notin\mathcal{U}$, and $A\subseteq B$ implies $\widehat{A}\subseteq\widehat{B}$. With the equalities
of {prf:ref}`prop-ultrafilter-space` it follows that $w$ is a proper filter that contains $A$ or $X\setminus A$ for
every $A\subseteq X$, so $w$ is an ultrafilter. Let $u\in\operatorname{Ult}(X)$. The sets $\widehat{A}$ with $A\in u$ form a
fundamental system of neighbourhoods of $u$, so $\mathcal{U}$ converges to $u$ if and only if it contains all of them
({prf:ref}`prop-filter-convergence`), that is, if and only if $u\subseteq w$. Since $u$ is a maximal proper filter
({prf:ref}`prop-ultrafilter-properties`), this means that $u=w$. So $w$ is the only limit of $\mathcal{U}$. The last
assertion follows from {prf:ref}`thm-compact-criteria` and {prf:ref}`thm-hausdorff-criteria`.
:::

:::{prf:theorem} Extension of maps to ultrafilter spaces
:label: thm-ultrafilter-extension

Let $X$ be a set, $Y$ a compact Hausdorff space and $f\colon X\to Y$ a map. For every ultrafilter $u$ on $X$ the map $f$ has
exactly one limit $\widehat{f}(u)$ along $u$. The map $\widehat{f}\colon\operatorname{Ult}(X)\to Y$ is continuous, it satisfies
$\widehat{f}\circ\pi_X=f$, and it is the only continuous map with this property. See also
Chapter I, §9, Exercises 25(d) and 26 of {cite}`Bourbaki1989`.
:::

:::{prf:proof}
The image $f_*(u)$ is an ultrafilter on $Y$ ({prf:ref}`prop-ultrafilter-images`). It converges, because $Y$ is compact
({prf:ref}`thm-compact-criteria`), and it has only one limit, because $Y$ is a Hausdorff space
({prf:ref}`thm-hausdorff-criteria`).

Let $u\in\operatorname{Ult}(X)$ and let $W$ be a neighbourhood of $\widehat{f}(u)$. The space $Y$ is normal
({prf:ref}`thm-compact-normal`) and its points are closed, so it is regular, and there is a closed neighbourhood
$N\subseteq W$ of $\widehat{f}(u)$ ({prf:ref}`thm-regular-criteria`). The set $A=f^{-1}(N)$ belongs to $u$. If
$v\in\widehat{A}$, then $N\in f_*(v)$, and $f_*(v)$ converges to $\widehat{f}(v)$, so $\widehat{f}(v)\in\overline{N}=N$
({prf:ref}`prop-closure-filters`). So $\widehat{f}(\widehat{A})\subseteq W$, and $\widehat{A}$ is a neighbourhood of $u$.
Hence $\widehat{f}$ is continuous.

For $x\in X$ the image of $\pi_X(x)$ under $f$ is the principal ultrafilter at $f(x)$ ({prf:ref}`prop-ultrafilter-images`),
which converges to $f(x)$ ({prf:ref}`prop-filter-convergence`). So $\widehat{f}(\pi_X(x))=f(x)$. Since $\pi_X(X)$ is dense in
$\operatorname{Ult}(X)$, a continuous map to a Hausdorff space is determined by its composite with $\pi_X$
({prf:ref}`prop-closed-conditions-dense`).
:::

:::{prf:proposition} Proper maps and ultrafilter spaces
:label: prop-proper-map-ultrafilter-space

Let $X$ and $Y$ be topological spaces. A map $f\colon X\to Y$ is proper if and only if it is continuous and the map
$$
f\times\mathrm{id}\colon X\times\operatorname{Ult}(X)\to Y\times\operatorname{Ult}(X),\qquad(x,u)\mapsto(f(x),u),
$$
is closed.
:::

:::{prf:proof}
A proper map has these properties by definition. Conversely, let $f$ be continuous and $f\times\mathrm{id}$ closed. Let $u$ be
an ultrafilter on $X$ and $y$ a limit of $f_*(u)$. By {prf:ref}`thm-proper-map-criteria` we have to find a limit $x$ of
$u$ with $f(x)=y$. Let $F$ be the closure of $\{(z,\pi_X(z)):z\in X\}$ in $X\times\operatorname{Ult}(X)$. The set
$(f\times\mathrm{id})(F)$ is closed in $Y\times\operatorname{Ult}(X)$ and contains $(f(z),\pi_X(z))$ for every $z\in X$. Along $u$
the map $f$ has limit $y$, and $\pi_X$ has limit $u$ ({prf:ref}`prop-ultrafilter-space`). So the map
$z\mapsto(f(z),\pi_X(z))$ has limit $(y,u)$ along $u$, because every neighbourhood of $(y,u)$ contains the product of a
neighbourhood of $y$ and a neighbourhood of $u$. Hence $(y,u)\in(f\times\mathrm{id})(F)$
({prf:ref}`prop-closure-filters`), and there is $x\in X$ with $f(x)=y$ and $(x,u)\in F$.

We show that $u$ converges to $x$. Let $U$ be an open set that contains $x$, and suppose that $U\notin u$. Then
$X\setminus U\in u$, so $U\times\widehat{X\setminus U}$ is a neighbourhood of $(x,u)$. It contains a point $(z,\pi_X(z))$, because
$(x,u)\in F$. Then $z\in U$ and $z\in X\setminus U$, a contradiction.
:::

For a continuous map $f$, {prf:ref}`def-proper-map` asks that $f\times\mathrm{id}_Z$ be closed for all topological
spaces $Z$. By {prf:ref}`prop-proper-map-ultrafilter-space` one compact Hausdorff space $Z$, which depends only on the set
$X$, is enough.

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/Compactification/StoneCech.lean`, by Reid Barton,
and `Topology/Maps/Proper/UniversallyClosed.lean`, by Anatole Dedecker and Etienne Marion.
