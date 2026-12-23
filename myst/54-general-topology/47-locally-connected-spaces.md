(sec-locally-connected-spaces)=
# Locally connected spaces

A space is locally connected if every point has arbitrarily small connected neighbourhoods ({prf:ref}`def-locally-connected-space`).
Equivalently, the components of its open subsets are open ({prf:ref}`prop-locally-connected-criteria`). So a locally connected space is the
sum of its components ({prf:ref}`prop-locally-connected-components`). Local connectedness passes to open subspaces and to quotients
({prf:ref}`prop-locally-connected-permanence`), and to products in which only finitely many factors are not connected
({prf:ref}`thm-products-locally-connected`).

As in {prf:ref}`def-connected-space`, connected sets are not empty. The connected neighbourhoods
of the definition need not be open. The requirement that they are open, which is also in use,
gives the same spaces ({prf:ref}`prop-locally-connected-criteria`).

:::{prf:definition} Locally connected space
:label: def-locally-connected-space

A topological space $X$ is *locally connected* if for every $x\in X$ every neighbourhood of $x$ contains a connected neighbourhood of $x$.
:::

:::{prf:proposition} Criteria for local connectedness
:label: prop-locally-connected-criteria

For a topological space $X$ the following conditions are equivalent.

- (a) $X$ is locally connected.
- (b) The connected components of every open subset of $X$ are open in $X$.
- (c) The connected open subsets of $X$ form a base of the topology of $X$.
- (d) For every $x\in X$ every neighbourhood of $x$ contains a connected open set that contains $x$.
:::

:::{prf:proof}
(a) implies (b). Let $C$ be a component of an open set $U$ and $x\in C$. There is a connected neighbourhood $V$ of $x$ in $X$ with $V\subseteq U$, and
$V\subseteq C$ ({prf:ref}`prop-connected-components`(1)). So $C$ is a neighbourhood of each of its points, and it is open
({prf:ref}`prop-neighbourhoods`).

(b) implies (d). A neighbourhood of $x$ contains an open set $U$ with $x\in U$. The component of $x$ in $U$ is open and connected.

(d) implies (a), because an open set that contains $x$ is a neighbourhood of $x$. The conditions (c) and (d) are equivalent
({prf:ref}`prop-topological-basis`).
:::

:::{prf:proposition} Components of locally connected spaces
:label: prop-locally-connected-components

Let $X$ be a locally connected space.

1. The connected components of $X$ are clopen, and they are the quasi-components of $X$. So $X$ is the sum of
   its components, and $\operatorname{Comp}(X)$ is discrete.
1. If $X$ is compact, it has only finitely many components.

:::

:::{prf:proof}
(1) The components are open ({prf:ref}`prop-locally-connected-criteria`) and closed ({prf:ref}`prop-connected-components`). The quasi-component of $x$ is
contained in the clopen set $C(x)$, and it contains $C(x)$ ({prf:ref}`prop-quasi-components`). A subset of $X$ is open if and only if its intersection with every
component is open, because the components are open and cover $X$. So $X$ is the sum of its components ({prf:ref}`prop-sum-topology`). The last assertion is
contained in {prf:ref}`prop-space-of-components`(2).

(2) The components form an open cover of $X$, and no proper subfamily covers $X$, because they are disjoint and not empty.
:::

:::{prf:proposition} Permanence of local connectedness
:label: prop-locally-connected-permanence

1. Open subspaces of locally connected spaces are locally connected. More generally, if there is an open embedding of $X$ into a locally connected space, $X$ is
   locally connected.
1. If $f\colon X\to Y$ is a quotient map, or only a coinducing map, and $X$ is locally connected, then $Y$ is locally connected. In particular quotient spaces of
   locally connected spaces are locally connected.
1. The sum of a family of topological spaces is locally connected if and only if every space of the family is locally connected.

:::

:::{prf:proof}
(1) Let $U$ be an open subspace of a locally connected space. An open subset $W$ of $U$ is open in the whole space, so its components are open there, and so in $U$
({prf:ref}`prop-subspaces` and {prf:ref}`prop-locally-connected-criteria`). An open embedding is a homeomorphism onto an open subspace.

(2) Let $U\subseteq Y$ be open and $C$ a component of $U$. We show that $f^{-1}(C)$ is open in $X$; then $C$ is open in $Y$, because $f$ is coinducing. Let
$x\in f^{-1}(C)$, and let $K$ be the component of $x$ in the open set $f^{-1}(U)$. It is open ({prf:ref}`prop-locally-connected-criteria`), and $f(K)$ is a
connected subset of $U$ ({prf:ref}`thm-connected-image`) that contains $f(x)\in C$. So $f(K)\subseteq C$ ({prf:ref}`prop-connected-components`(1)), and
$K\subseteq f^{-1}(C)$. So $Y$ satisfies condition (b) of {prf:ref}`prop-locally-connected-criteria`.

(3) The summands are open subspaces of the sum ({prf:ref}`prop-sum-topology`), so (1) gives one half of the assertion. For the other half let $x$ be a point of the
sum and $U$ a neighbourhood of $x$. The point $x$ belongs to one summand, which is open, and which contains a connected neighbourhood of $x$ that is contained in $U$.
:::

:::{prf:theorem} Products of locally connected spaces
:label: thm-products-locally-connected

Let $(X_i)_{i\in I}$ be a family of nonempty topological spaces. The product $\prod_{i\in I}X_i$ is locally connected if and only if every $X_i$ is locally connected and $X_i$ is
connected for all but finitely many $i\in I$.
:::

:::{prf:proof}
Let $X=\prod_{i\in I}X_i$. Suppose that every $X_i$ is locally connected and that $X_i$ is connected for every $i$ outside a finite set $J$. Let $x\in X$ and let $U$ be a
neighbourhood of $x$. There are a finite set $K\subseteq I$ and open sets $U_i\subseteq X_i$ for $i\in K$ with $x_i\in U_i$ such that $U$ contains the set of the points $y$ with
$y_i\in U_i$ for all $i\in K$ ({prf:ref}`prop-product-topology`). For $i\in J\setminus K$ let $U_i=X_i$. For $i\in J\cup K$ choose a connected open set $V_i$ with
$x_i\in V_i\subseteq U_i$ ({prf:ref}`prop-locally-connected-criteria`), and for the other $i$ let $V_i=X_i$. The set $\prod_{i\in I}V_i$ is an open set that contains $x$, it is
contained in $U$, and it is connected ({prf:ref}`thm-products-connected-spaces`). So $X$ is locally connected.

Conversely let $X$ be locally connected. Since the $X_i$ are not empty, there is a point $x\in X$, and it has a connected neighbourhood $V$. The projection of $V$ to $X_i$ is $X_i$ for all but
finitely many $i$ ({prf:ref}`prop-product-topology`), and it is connected ({prf:ref}`thm-connected-image`). So $X_i$ is connected for all but finitely many $i$. Let $i\in I$, let
$z\in X_i$, and let $W$ be a neighbourhood of $z$. There is a point $x\in X$ with $x_i=z$. The inverse image of $W$ under the projection $X\to X_i$ is a neighbourhood of $x$
({prf:ref}`prop-product-continuity`), so it contains a connected open set $V$ with $x\in V$. The image of $V$ in $X_i$ is open ({prf:ref}`prop-product-sections`), connected, contained in $W$, and
contains $z$. So $X_i$ is locally connected.
:::

:::{prf:example} Locally connected spaces
:label: ex-locally-connected

1. Discrete spaces, $\mathbb{R}^n$, and all open subsets of $\mathbb{R}^n$ are locally connected
   ({prf:ref}`thm-connected-subsets-line`
   and {prf:ref}`thm-products-locally-connected`).
1. A totally disconnected space is locally connected if and only if it is discrete, because its
   components are its points
   ({prf:ref}`prop-locally-connected-components`). So $\mathbb{Q}$ is not locally connected.
1. Let $X\subseteq\mathbb{R}^2$ be the union of $[0,1]\times\{0\}$, $\{0\}\times[0,1]$, and
   the segments $\{1/n\}\times[0,1]$ with $n\ge1$. The space $X$ is connected and compact,
   but it is not locally connected: the set $\{(s,t)\in X:t>0\}$ is open, its component that
   contains $(0,1)$ is $\{0\}\times(0,1]$, and this set is not open in $X$.

:::

% history

Local connectedness was found as the property that singles out the continuous images of a
segment. In 1914 Hahn announced that a set in the plane is such an image if and only if it is
bounded, closed, connected, and “connected im kleinen”: for every point $P$ of the set and every
$\varepsilon>0$ there is $\eta>0$ such that each point of the set at distance less than $\eta$
from $P$ lies together with $P$ in a closed connected part of the set within distance
$\varepsilon$ of $P$ {cite:p}`Hahn1914`. Mazurkiewicz had obtained a theorem of this kind
independently, in papers in Polish from 1913 on {cite:p}`Mazurkiewicz1913`, and gave a systematic
account in French in 1920 {cite:p}`Mazurkiewicz1920`. The result is the Hahn–Mazurkiewicz
theorem.

In 1921 Hahn proved that a metric space is locally connected if and only if the components of
its open subsets are open {cite:p}`Hahn1921`. This is condition (b) of
{prf:ref}`prop-locally-connected-criteria`, from which most of the other statements of this
entry follow. The definition for all topological spaces is given here as in Bourbaki (Chapter I,
§11, no. 6 of {cite}`Bourbaki1989`), and the theorems on quotients and on products are also
taken from there.

The text follows Bourbaki, Section 27 of Willard's book {cite:p}`Willard1970`, and Problems 6.3.3
and 6.3.4 of Engelking's {cite:p}`Engelking1989`. Engelking's connected neighbourhoods need not
be open, and those of Willard are Definition 27.7 of {cite}`Willard1970`. The third space of
{prf:ref}`ex-locally-connected` is of the same kind as one in Examples 27.8 of
{cite}`Willard1970`.

% formalisation-note

In Mathlib the connected neighbourhoods of the definition are open. The statements are
formalised in Mathlib, in the file `Topology/Connected/LocallyConnected.lean`, by Anatole
Dedecker.
