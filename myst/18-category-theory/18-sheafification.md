(sec-sheafification)=
# Sheafification and sheaves of abelian groups

Every presheaf has an associated sheaf, its best approximation by a sheaf;
the associated sheaf functor is left adjoint to the inclusion of sheaves in
presheaves, it preserves finite limits, and it does not change the stalks.
Through it, the sheaves of abelian groups on a space form an abelian category
in which exactness is tested on stalks; and through the total space of a
presheaf, sheaves on a space are the same as étale spaces over it.

:::{prf:theorem} Associated sheaf
:label: thm-sheafification-space

Let $X$ be a topological space.

1. For every presheaf $F$ of abelian groups on $X$ there are a sheaf $F^+$
   and a morphism $\theta\colon F\to F^+$ such that every morphism from $F$ to a
   sheaf factors uniquely through $\theta$; so $F\mapsto F^+$ is left adjoint to
   the inclusion of sheaves in presheaves. The pair $(F^+,\theta)$ is unique up
   to isomorphism, and $\theta_x\colon F_x\to F^+_x$ is an isomorphism for every
   point $x$.
1. The sheaves of sets on $X$ form a reflective subcategory of the
   presheaves of sets, and the reflection, the *associated sheaf functor*,
   preserves finite limits.

:::

:::{prf:proof}
For (1), let $F^+(U)$ be the set of functions $s$ on $U$ with $s(x)\in F_x$
such that every point of $U$ has a neighbourhood $V$ and a section
$t\in F(V)$ with $s(y)=t_y$ for $y\in V$, and let $\theta$ send a section to
the function $x\mapsto s_x$. Then $F^+$ is a sheaf, $\theta_x$ is bijective for
every $x$, and so $\theta\colon G\to G^+$ is an isomorphism for every sheaf $G$
by {prf:ref}`prop-stalks-detect-isomorphisms`. A morphism
$\phi\colon F\to G$ induces $\phi^+\colon F^+\to G^+$, sending $s$ to
$x\mapsto\phi_x(s(x))$, with $\phi^+\theta=\theta\phi$; so, if $G$ is a sheaf, the morphism
$\theta^{-1}\phi^+\colon F^+\to G$ satisfies $(\theta^{-1}\phi^+)\theta=\phi$.
The factorisation is unique: if $\psi\theta=\psi'\theta$ for
$\psi,\psi'\colon F^+\to G$, then $\psi_x=\psi'_x$ for every $x$, because
$\theta_x$ is bijective, so every section $(\psi-\psi')(s)$ has zero germs and
is zero, since $G$ is a sheaf.
:::

:::{prf:theorem}
:label: thm-sheaves-abelian

The sheaves of abelian groups on a topological space $X$ form an abelian
category. The kernel of a morphism of sheaves $\phi$ is the presheaf
$U\mapsto\ker\phi_U$, which is a sheaf; its cokernel is the sheaf associated
with the presheaf $U\mapsto\mathrm{coker}\,\phi_U$; and stalks commute with
kernels and cokernels.
A sequence of sheaves $F'\to F\to F''$ is exact if and only if
$F'_x\to F_x\to F''_x$ is exact for every point $x$, so that taking the stalk
at a point is an exact functor, while taking sections over an open set is only
left exact.
:::

:::{prf:proof}
For a morphism $\phi$ of sheaves, the canonical morphism from its coimage to
its image induces isomorphisms on all stalks, because stalks commute with
kernels and cokernels; by {prf:ref}`prop-stalks-detect-isomorphisms`
it is an isomorphism.
:::

:::{prf:theorem}
:label: thm-sheaves-etale

For a topological space $X$, the category of sheaves of sets on $X$ is
equivalent to the category of étale maps $Y\to X$ and continuous maps over
$X$: a sheaf corresponds to its total space, and an étale map to its sheaf
of continuous sections. The étale
maps form a coreflective subcategory of the category of all continuous maps
to $X$.
:::

:::{prf:definition} Direct and inverse images
:label: def-direct-inverse-image

Let $f\colon Y\to X$ be a continuous map. For sheaves of abelian groups, the
*direct image* of a sheaf $G$ on $Y$ is the sheaf $f_*G\colon U\mapsto G(f^{-1}(U))$ on $X$, and the
*inverse image* $f^{-1}F$ of a sheaf $F$ on $X$ is the sheaf associated
with the presheaf $V\mapsto\mathrm{colim}_{U\supseteq f(V)}F(U)$ on $Y$.
:::

:::{prf:proposition} Direct and inverse images
:label: prop-direct-inverse-image

Let $f\colon Y\to X$ be a continuous map. On sheaves of abelian groups, the
inverse image functor is left adjoint to the direct image functor:
$\mathrm{Hom}(f^{-1}F,G)\cong\mathrm{Hom}(F,f_*G)$. For the map from $X$ to a
point, the direct image is the functor of global sections, and the inverse
image of an abelian group $M$ is the constant sheaf $M_X$. The inverse image functor is
exact, since $(f^{-1}F)_y\cong F_{f(y)}$, while the direct image functor is
only left exact.
:::

:::{prf:theorem}
:label: thm-sheaves-injectives

For a sheaf of rings $\mathcal{R}$ on a topological space, the category of
sheaves of $\mathcal{R}$-modules has enough injectives; in particular so does the
category of sheaves of abelian groups. This category
satisfies AB 5) ({prf:ref}`ex-grothendieck-axioms`), and the existence of
enough injective objects is an
instance of {prf:ref}`thm-grothendieck-injectives`. In general the
category of sheaves of $\mathcal{R}$-modules does not have enough projectives.
:::

% history

In the seminar of Cartan of 1950–51, where a sheaf was a space over the base with a local
homeomorphism, the sheaf associated with a presheaf was built from the disjoint union of the
stalks with a suitable topology (pp. 12–13 of {cite}`KashiwaraSchapira1990`). This is the total
space of {prf:ref}`def-etale-space`. Godement (Théorème 1.2.1 of {cite}`Godement1958`) proved
that every sheaf of sets is isomorphic to the sheaf of sections of an étale space, unique up to
isomorphism, which is the correspondence of {prf:ref}`thm-sheaves-etale` on objects.

Serre {cite:p}`Serre1955` treated subsheaves, quotient sheaves, and exact sequences of sheaves of
modules, stalk by stalk. Grothendieck {cite:p}`Grothendieck1957` regarded the sheaves of abelian
groups on a space as an abelian category. The aim of that paper was a common framework for the
cohomology of a space with coefficients in a sheaf and for the derived functors of functors of
modules. It gave criteria for the existence of enough injective objects, such as
{prf:ref}`thm-grothendieck-injectives`, and noted that the category of sheaves satisfies AB 5).
So {prf:ref}`thm-sheaves-injectives` followed for every topological space, and the cohomology of
sheaves could be defined by derived functors without a condition on the space (p. 18 of
{cite}`KashiwaraSchapira1990`).

The text follows Kashiwara and Schapira {cite:p}`KashiwaraSchapira1990` for sheaves of abelian
groups and for direct and inverse images, and Borceux {cite:p}`Borceux1994Vol3` for sheaves of
sets.
