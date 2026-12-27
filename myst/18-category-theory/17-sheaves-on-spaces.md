(sec-sheaves-on-spaces)=
# Presheaves and sheaves on a space

A presheaf on a topological space assigns to each open set a set of
“sections”, with restriction maps to smaller open sets; it is a sheaf when
sections are determined by their restrictions to an open cover and compatible
local sections glue. Continuous functions, continuous sections of a map, and
locally constant functions form sheaves, and the stalks of a sheaf at the
points of the space determine its morphisms. The sheaf
condition says that a presheaf sends the colimits that express open sets as
unions to limits.

:::{prf:definition} Presheaf
:label: def-presheaf

Let $X$ be a topological space and $\mathcal{O}(X)$ the ordered set of its
open subsets, viewed as a category with one morphism $V\to U$ when
$V\subseteq U$. A *presheaf* on $X$ with values in a category
$\mathcal{A}$ is a functor $F\colon\mathcal{O}(X)^{\mathrm{op}}\to\mathcal{A}$,
and a morphism of presheaves is a natural transformation. For $V\subseteq U$, the
morphism $F(U)\to F(V)$ is the *restriction*; for presheaves of sets or
of abelian groups, the elements of $F(U)$ are the *sections* of $F$ on
$U$, and the restriction of $s$ is written $s|_V$. The presheaves of sets on $X$
form a category $\mathrm{PSh}(X)$, and the presheaves of abelian groups form an
abelian category, with kernels and cokernels computed open set by open set.
:::

:::{prf:definition} Sheaf
:label: def-sheaf-on-space

A presheaf $F$ of sets on $X$ is a *sheaf* if, for every open set $U$ and
every cover $U=\bigcup_{i\in I}U_i$ by open sets, two sections of $F$ on $U$
with the same restrictions to all $U_i$ are equal, and every family
$s_i\in F(U_i)$ with $s_i|_{U_i\cap U_j}=s_j|_{U_i\cap U_j}$ for all $i,j$ is
the family of restrictions of a section $s\in F(U)$. The same definition applies to presheaves of sets on a
locale, such as the lattice $\mathcal{O}(X)$. Equivalently, for every such
cover the diagram
$$
F(U)\to\prod_{i\in I}F(U_i)\rightrightarrows\prod_{i,j\in I}F(U_i\cap U_j)
$$
is an equaliser. The same definition, with
the equaliser taken in $\mathbf{Ab}$, gives the sheaves of abelian groups. A
morphism of sheaves is a morphism of presheaves, so the sheaves of sets form a
full subcategory $\mathrm{Sh}(X)$ of $\mathrm{PSh}(X)$, and the sheaves of
abelian groups a full additive subcategory of the presheaves of abelian groups.
:::

:::{prf:example}
:label: ex-sheaves-on-spaces

1. For spaces $X$ and $Y$, the continuous maps $U\to Y$, for $U$ open in
   $X$, with the usual restrictions, form a sheaf on $X$; and for a continuous
   map $p\colon Y\to X$, the continuous sections $s\colon U\to Y$ of $p$, with
   $p\circ s=1_U$, form a subsheaf of it.
1. If $F$ is a sheaf of abelian groups, then $F(\emptyset)=0$, and the
   restriction of $F$ to an open subset is a sheaf. For a non-zero abelian group $M$, the
   presheaf $U\mapsto M$ is therefore not a sheaf; its associated sheaf
   ({prf:ref}`thm-sheafification-space`) is the *constant sheaf*
   $M_X$.

:::

:::{prf:definition} Stalk
:label: def-stalk

The *stalk* of a presheaf $F$ at a point $x$ of $X$ is the colimit
$F_x=\mathrm{colim}_{U\ni x}F(U)$ over the open neighbourhoods of $x$, a
filtered colimit: for presheaves of sets, it is the quotient of the disjoint
union of the sets $F(U)$, $x\in U$, that identifies $a\in F(U)$ and
$b\in F(V)$ when they have the same restriction to some open neighbourhood
$W\subseteq U\cap V$ of $x$. The image of $s\in F(U)$ in $F_x$ is the
*germ* $s_x$ of $s$ at $x$. A morphism of presheaves
induces maps of stalks, and taking stalks is a functor.
:::

:::{prf:proposition}
:label: prop-stalks-detect-isomorphisms

A morphism $\phi\colon F\to G$ of sheaves of abelian groups on $X$ is an
isomorphism if and only if the induced morphism $\phi_x\colon F_x\to G_x$ is
an isomorphism for every point $x$ of $X$.
:::

:::{prf:proof}
If each $\phi_x$ is bijective and $s\in F(U)$ has $\phi_U(s)=0$, then every
germ $s_x$ is zero, so $s$ restricts to zero on an open cover of $U$, and
$s=0$. Given $t\in G(U)$, there are an open cover $(U_i)$ of $U$ and sections
$s_i\in F(U_i)$ with $\phi(s_i)=t|_{U_i}$; by injectivity the $s_i$ agree on
the intersections, so they glue to $s\in F(U)$, and $\phi_U(s)=t$.
:::

:::{prf:definition} Étale space
:label: def-etale-space

A continuous map $p\colon Y\to X$ is *étale*, or a local
homeomorphism, if every point of $Y$ has an open neighbourhood that $p$ maps
homeomorphically onto an open subset of $X$. For a presheaf $F$ on $X$, the
disjoint union $\coprod_{x\in X}F_x$ of its stalks, with the final topology for
the maps $U\to\coprod_xF_x$, $x\mapsto s_x$, defined by the sections $s$ of
$F$, is the *total space* of $F$.
:::

% history

Sheaves were introduced by Leray to compare the homology of a space with that of its image and
of the fibres of a continuous map. The idea was announced in 1946 {cite:p}`Leray1946` and
developed in courses at the Collège de France. A sheaf in the sense of Leray assigned a ring to
each closed subset of a locally compact space, with a homomorphism for every inclusion. This
account, and that of the next paragraph, follow the history of the subject by Houzel (pp. 7–22
of {cite}`KashiwaraSchapira1990`).

The seminar of Cartan gave the theory a new form in 1950–51. There a sheaf was a space over $X$
with a local homeomorphism to $X$ and a module on each fibre, a definition that goes back to
Lazard. The stalk at a point is the direct limit of the modules of sections over its
neighbourhoods. Serre {cite:p}`Serre1955` used this definition when bringing sheaves to
algebraic geometry. The name étale space, for the spaces of {prf:ref}`def-etale-space`, is due
to Godement.

{prf:ref}`def-sheaf-on-space`, by restrictions and a gluing condition, is the one that
Grothendieck (§3.1 of {cite}`Grothendieck1957`) adopted. A presheaf was there an inductive
system of sets on the ordered set of the non-empty open sets, and values in other categories
were allowed. The book of Godement {cite:p}`Godement1958`, the first systematic one on sheaves
according to Houzel, starts from the same definition and identifies a sheaf with its étale
space.

The text follows Kashiwara and Schapira {cite:p}`KashiwaraSchapira1990` for sheaves of abelian
groups, and Borceux {cite:p}`Borceux1994Vol3` for sheaves of sets, which are treated there on a
locale. The description of the sheaf condition by limits is taken from Riehl (Definition 3.3.4
of {cite}`Riehl2016`).
