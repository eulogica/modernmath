(sec-non-archimedean-uniformities)=
# Non-Archimedean uniform spaces

A uniformity is non-Archimedean if the entourages that are equivalence relations form a fundamental system of
entourages ({prf:ref}`def-non-archimedean-uniformity`). The uniformities of ultrametric spaces have this
property, and so has the uniformity of finite partitions of a set. These uniformities stand to general ones as
ultrametrics stand to metrics: they have the same permanence properties
({prf:ref}`prop-non-archimedean-permanence`), the topological spaces that have a compatible non-Archimedean
uniformity are the zero-dimensional spaces ({prf:ref}`thm-zero-dimensional-uniformisable`), and such a uniformity
on a Hausdorff space is that of an ultrametric if it has a countable fundamental system of entourages
({prf:ref}`thm-ultrametric-uniformity`).

We use the notation $V\circ W$, $V(x)$, and $V(M)$ of {prf:ref}`def-entourage-base`. An equivalence relation on
$X$ is a set $E\subseteq X\times X$ that contains the diagonal, with $E^{-1}=E$ and $E\circ E\subseteq E$, and $E(x)$
is the equivalence class of $x$.

:::{prf:definition} Non-Archimedean uniformity
:label: def-non-archimedean-uniformity

A uniformity on a set $X$ is *non-Archimedean* if every entourage contains an entourage that is an equivalence
relation on $X$, that is, if it has a fundamental system of entourages that consists of equivalence relations.
:::

:::{prf:proposition} Entourages that are equivalence relations
:label: prop-non-archimedean-balls

Let $X$ be a uniform space.

1. If an equivalence relation $E$ on $X$ is an entourage, then $E$ is open and closed in $X\times X$, and the
   equivalence classes $E(x)$ are open and closed in $X$.
1. If the uniformity of $X$ is non-Archimedean, then $X$ is a zero-dimensional space.
1. The uniformity of a pseudometric that satisfies the strong triangle inequality is non-Archimedean. In
   particular, the uniformities of ultrametric spaces are non-Archimedean.

:::

:::{prf:proof}
(1) The set $E(x)$ is a neighbourhood of each of its points $y$, since $E(y)=E(x)$. So $E(x)$ is open. The complement
of $E(x)$ is a union of equivalence classes, so it is open, too. The set $E$ is the union of the sets
$E(x)\times E(x)$ with $x\in X$, and its complement is the union of the sets $E(x)\times E(y)$ with $(x,y)\notin E$.
So both sets are open in $X\times X$.

(2) By {prf:ref}`prop-uniform-topology`(1), the sets $E(x)$ for the entourages $E$ that are equivalence
relations form a fundamental system of neighbourhoods of $x$. By (1) these sets are open and closed. So $X$ is
zero-dimensional ({prf:ref}`prop-zero-dimensional-spaces`(1)).

(3) If $d$ is such a pseudometric and $\varepsilon>0$, then $\{(x,y):d(x,y)<\varepsilon\}$ is an equivalence relation.
:::

:::{prf:proposition} Permanence properties
:label: prop-non-archimedean-permanence

1. The initial uniformity for a family of maps into spaces with non-Archimedean uniformities is non-Archimedean. In
   particular this holds for inverse images, for the uniformities induced on subsets, for products, and for least upper
   bounds of non-Archimedean uniformities.
1. Let $f\colon X\to Y$ be a uniformly inducing map of uniform spaces with a dense image. The uniformity of $X$ is
   non-Archimedean if and only if the uniformity of $Y$ is non-Archimedean.
1. For a uniform space $X$ the following are equivalent: the uniformity of $X$ is non-Archimedean; the uniformity
   of the associated Hausdorff uniform space is non-Archimedean; the uniformity of a Hausdorff completion of $X$ is
   non-Archimedean.

:::

:::{prf:proof}
(1) If $E$ is an equivalence relation on $Y$ and $f\colon X\to Y$ is a map, then $(f\times f)^{-1}(E)$ is an
equivalence relation on $X$. Finite intersections of equivalence relations are equivalence relations.

(2) If the uniformity of $Y$ is non-Archimedean, so is that of $X$ by (1). Conversely, let the uniformity of $X$ be
non-Archimedean, and let $V$ be an entourage of $Y$. Let $W$ be a closed entourage of $Y$ with $W\subseteq V$
({prf:ref}`prop-uniform-topology`). There is an entourage $E$ of $X$ that is an equivalence relation with
$E\subseteq(f\times f)^{-1}(W)$. Let $E'$ be the closure of $(f\times f)(E)$ in $Y\times Y$. It is contained in $W$.

There is an open symmetric entourage $U$ of $Y$ with $(f\times f)^{-1}(U)\subseteq E$. The set $D=f(X)\times f(X)$ is
dense in $Y\times Y$ ({prf:ref}`prop-product-closure`), so $U\subseteq\overline{U\cap D}\subseteq E'$, and $E'$
is an entourage. In particular it contains the diagonal. It is symmetric, because $(f\times f)(E)$ is symmetric and
the map $(y,z)\mapsto(z,y)$ is a homeomorphism.

We show that $E'\circ E'\subseteq E'$. Let $(y_1,y_2)$ and $(y_2,y_3)$ belong to $E'$, and let $O$ be a neighbourhood
of $(y_1,y_3)$. There is a symmetric entourage $U_1$ of $Y$ with $U_1\circ U_1\subseteq U$ and
$U_1(y_1)\times U_1(y_3)\subseteq O$. There are $(x_1,x_2)\in E$ with $f(x_1)\in U_1(y_1)$ and $f(x_2)\in U_1(y_2)$,
and $(x_2',x_3)\in E$ with $f(x_2')\in U_1(y_2)$ and $f(x_3)\in U_1(y_3)$. Then
$(f(x_2),f(x_2'))\in U_1\circ U_1\subseteq U$, so $(x_2,x_2')\in E$. Hence $(x_1,x_3)\in E$, and
$(f(x_1),f(x_3))\in O$. So $(y_1,y_3)\in E'$. Thus $E'$ is an entourage that is an equivalence relation, and
$E'\subseteq V$.

(3) The canonical maps from $X$ to the associated Hausdorff uniform space and to a Hausdorff completion are uniformly
inducing, and their images are dense. So this follows from (2).
:::

:::{prf:theorem} Zero-dimensional spaces
:label: thm-zero-dimensional-uniformisable

A topological space has a compatible non-Archimedean uniformity if and only if it is zero-dimensional.
:::

:::{prf:proof}
One direction is {prf:ref}`prop-non-archimedean-balls`(2). Let $X$ be zero-dimensional. For an open and closed
set $A\subseteq X$ let $E_A=(A\times A)\cup((X\setminus A)\times(X\setminus A))$. This is an equivalence relation. The
finite intersections of the sets $E_A$ are equivalence relations, and by {prf:ref}`prop-entourage-bases` they
form a fundamental system of entourages of a non-Archimedean uniformity on $X$. The sets $E_A(x)$ are equal to $A$ or
$X\setminus A$, so they are open in $X$. By {prf:ref}`prop-uniform-topology`(1), the topology of $X$ is finer
than the topology of the uniformity. Conversely, let $U$ be open in $X$ and $x\in U$. There is an open and closed set
$A$ with $x\in A\subseteq U$, and $E_A(x)=A$. So $U$ is open for the topology of the uniformity.
:::

:::{prf:theorem} Uniformities of ultrametrics
:label: thm-ultrametric-uniformity

A uniformity on a set $X$ is the uniformity of a pseudometric that satisfies the strong triangle inequality if and
only if it is non-Archimedean and has a countable fundamental system of entourages. If moreover its topology is a
$T_0$ topology, every such pseudometric is an ultrametric.
:::

:::{prf:proof}
The uniformity of such a pseudometric $d$ is non-Archimedean by {prf:ref}`prop-non-archimedean-balls`(3), and
the sets $\{(x,y):d(x,y)<\frac1n\}$ with $n\ge1$ form a fundamental system of entourages.

Conversely, let the uniformity be non-Archimedean, and let $V_1,V_2,\dots$ be entourages that form a fundamental
system. Put $E_0=X\times X$. Choose entourages $E_1,E_2,\dots$ that are equivalence relations with
$E_n\subseteq V_n\cap E_{n-1}$ for $n\ge1$. For $x,y\in X$ put $d(x,y)=0$ if $(x,y)\in E_n$ for all $n$, and
$d(x,y)=2^{-n}$ if $n$ is the largest number with $(x,y)\in E_n$. Then $d(x,x)=0$ and $d(x,y)=d(y,x)$, and
$$
E_n=\{(x,y)\in X\times X:d(x,y)\le2^{-n}\}\qquad\text{for all }n\ge0 .
$$
If $(x,y)$ and $(y,z)$ belong to $E_n$, then so does $(x,z)$. So $d(x,z)\le\max(d(x,y),d(y,z))$. The sets $E_n$ form a
fundamental system of entourages of the given uniformity and of the uniformity of $d$, so these uniformities are
equal. The last claim is contained in {prf:ref}`thm-metrizable-uniformity`(1).
:::

% history

Monna introduced non-Archimedean uniformities in 1950 (Definition 4, p. 481 of
{cite}`Monna1950`), in connection with normed vector spaces over non-Archimedean valued fields
(p. 21 of {cite}`vanRooij1970`), and noticed that non-Archimedean metrics induce uniformities
of this kind (Theorem 10, p. 481 of {cite}`Monna1950`; Section 1 of {cite}`Windisch2021`). In
1955 Banaschewski showed that a Hausdorff space has a compatible non-Archimedean uniformity if
and only if it is zero-dimensional (Satz 1, p. 130 of {cite}`Banaschewski1955`; Section 3 of
{cite}`Windisch2021`). Results close to {prf:ref}`thm-ultrametric-uniformity`, for Hausdorff
uniformities and ultrametrics, were given by Monna, by Banaschewski (no. 1, p. 130 of
{cite}`Banaschewski1955`), and in 1956 by de Groot ({cite}`deGroot1956`; Section 1 of
{cite}`Windisch2021`).

Van Rooij studied the completions of non-Archimedean uniform spaces in 1970
{cite:p}`vanRooij1970`, and showed that they are non-Archimedean. In a paper of 2021, published in
2023, Windisch treated spaces that need not be Hausdorff spaces, and characterised non-Archimedean
uniformities by coverings and by families of pseudometrics {cite:p}`Windisch2021`.

The text follows these two papers. {prf:ref}`thm-zero-dimensional-uniformisable` and
{prf:ref}`thm-ultrametric-uniformity` are stated as in Windisch's paper (Theorems 3.2 and 4.1 of
{cite}`Windisch2021`), and the permanence properties are from van Rooij's (Example 1.6 and Theorem
2.2 of {cite}`vanRooij1970`).

% formalisation-note

The definition and parts of the results are formalised in Mathlib, in the files `Basic.lean`, `Constructions.lean`, and
`Completion.lean` of the folder `Topology/UniformSpace/Ultra`, by Yakov Pechersky, where these uniformities are called
`IsUltraUniformity`.
