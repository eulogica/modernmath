(sec-final-functors)=
# Connected categories and final functors

A functor is final if restricting a diagram along it never changes the colimit of the diagram.
For example, let $k_0\leq k_1\leq\cdots$ be an unbounded sequence of natural numbers. The colimit of a sequence of
sets $X_0\to X_1\to\cdots$ is also the colimit of $X_{k_0}\to X_{k_1}\to\cdots$, because every element of the
colimit comes from some $X_{k_n}$, and two elements of $X_{k_m}$ with the same image in the colimit already have
the same image in some later $X_{k_n}$.

Whether a functor is final can be read from its comma categories ({prf:ref}`def-comma-category`), which have to be connected.

This page contains the following statements.

* {prf:ref}`def-connected-category` describes connected categories and connected components.
* {prf:ref}`prop-category-components` decomposes a category into its connected components.
* {prf:ref}`prop-connected-constant-diagram` describes limits and colimits of constant diagrams.
* {prf:ref}`prop-slice-connected-limits` constructs connected limits in slice categories.
* {prf:ref}`def-final-functor` describes final and initial functors.
* {prf:ref}`lem-hom-colimit-components` describes a colimit of hom-sets as a set of connected components.
* {prf:ref}`thm-final-functor-colimits` characterises final functors by colimits.
* {prf:ref}`prop-final-composition` describes composites of final functors.
* {prf:ref}`prop-final-examples` describes final functors from the point and to the point, and final right adjoints.
* {prf:ref}`thm-final-functor-filtered` characterises final functors on filtered categories.
* {prf:ref}`cor-final-full-subcategory` describes final full subcategories of filtered categories.
* {prf:ref}`ex-final-functors` describes some functors that are final and some that are not.

Another name for final functors is *cofinal functors*.

:::{prf:definition} Connected category
:label: def-connected-category

Let $i$ and $j$ be objects of a category $\mathcal J$. A *zigzag* from $i$ to $j$ is a finite
sequence of objects $i=i_0,i_1,\dots,i_n=j$ with $n\geq0$, together with a morphism $i_{m-1}\to i_m$ or a morphism $i_m\to i_{m-1}$ for each
$m$ with $1\leq m\leq n$. The existence of a zigzag is an equivalence relation on the objects. Its classes are the *connected
components* of $\mathcal J$, and $\pi_0(\mathcal J)$ denotes the collection of these classes. The category $\mathcal J$ is *connected* if it has exactly
one connected component, that is, if it has an object and any two of its objects are joined by a zigzag.
:::

:::{prf:proposition} Decomposition into connected components
:label: prop-category-components

Let $\mathcal J$ be a category.

1. For each connected component $a$, let $\mathcal J_a$ be the full subcategory of $\mathcal J$ on the objects
   in $a$. Each $\mathcal J_a$ is connected, and every morphism of $\mathcal J$ lies in exactly one of these subcategories. Thus $\mathcal J$ is the disjoint union of
   the categories $\mathcal J_a$.
1. If $\mathcal J$ has an object, then $\mathcal J$ is connected if and only if every functor from $\mathcal J$ to a
   discrete category, that is, to a category whose only morphisms are identities, is constant.
:::

:::{prf:proof}
A morphism $i\to j$ is a zigzag, so $i$ and $j$ lie in the same component, and the morphism lies in $\mathcal J_a$ for
this component $a$ only. Every object of a zigzag that starts in $a$ is in $a$, so the zigzag lies in $\mathcal J_a$. Therefore two
objects of $\mathcal J_a$ are joined by a zigzag in $\mathcal J_a$.

A functor from $\mathcal J$ to a discrete category sends every morphism to an identity, so it takes the same value at any two objects joined
by a zigzag. If $\mathcal J$ is connected, the functor is constant. Conversely, sending an object to its
connected component defines a functor to the discrete category with the elements of $\pi_0(\mathcal J)$ as objects. If it is constant and $\mathcal J$ has
an object, then $\mathcal J$ has exactly one connected component.
:::

:::{prf:proposition} Limits and colimits of constant diagrams
:label: prop-connected-constant-diagram

Let $\mathcal J$ be a small category.

1. The colimit of the constant diagram $\mathcal J\to\mathbf{Set}$ at a set with one element is $\pi_0(\mathcal J)$, where the
   component at $j$ of the colimit cone has as value the connected component of $j$. So $\mathcal J$ is connected if and only if this
   colimit has exactly one element.
1. If $\mathcal J$ is connected, then for every object $x$ of a category $\mathcal C$ the constant diagram
   $\mathcal J\to\mathcal C$ at $x$ has limit $x$ and colimit $x$, and all the components of the limit cone and of the colimit cone are equal to $1_x$.
:::

:::{prf:proof}
A cone under the constant diagram at a set with one element, with nadir a set $E$, is a function from the objects of $\mathcal J$ to
$E$ that takes equal values at the ends of every morphism. Such a function is constant on each connected component. So it factors uniquely
through $\pi_0(\mathcal J)$. This proves the first part.

A cone over the constant diagram at $x$ with summit $c$ is a family of morphisms $\lambda_j\colon c\to x$ with
$\lambda_j=\lambda_k$ whenever there is a morphism $j\to k$. If $\mathcal J$ is connected, all the $\lambda_j$ are equal
to one morphism $c\to x$, and there is at least one index $j$. So the cone factors uniquely through the cone with
components $1_x$. The argument for colimits is dual.
:::

:::{prf:proposition} Connected limits in slice categories
:label: prop-slice-connected-limits

Let $c$ be an object of a category $\mathcal C$ and $\mathcal J$ a small connected category. The forgetful functor
$\mathcal C/c\to\mathcal C$ creates limits of diagrams of shape $\mathcal J$. Dually, the forgetful functor
$c/\mathcal C\to\mathcal C$ creates colimits of diagrams of shape $\mathcal J$.
:::

:::{prf:proof}
Let $K\colon\mathcal J\to\mathcal C/c$ have values $Kj=(x_j,f_j)$, let $U$ be the forgetful functor, and let
$K^+$ be the diagram of {prf:ref}`thm-slice-limits`. Let $\lambda_j\colon x\to x_j$ be a cone over $UK$. If $u\colon x_j\to x_k$ is the image of a morphism
$j\to k$, then $f_ku=f_j$ and $\lambda_k=u\lambda_j$, so $f_k\lambda_k=f_j\lambda_j$. As $\mathcal J$ is connected, all the composites
$f_j\lambda_j$ are equal to one morphism $\lambda_\infty\colon x\to c$. So every cone over $UK$ extends in exactly one way to a cone
over $K^+$, that is, to a cone over $K$, and morphisms of cones over $UK$ are morphisms of cones over $K^+$. By
{prf:ref}`thm-slice-limits`, the limit cones over $UK$ correspond to those over $K$. The dual statement holds because $c/\mathcal C$ is
the opposite of a slice of $\mathcal C^{\mathrm{op}}$.
:::

:::{prf:definition} Final and initial functors
:label: def-final-functor

A functor $K\colon\mathcal J\to\mathcal D$ is *final* if for every object $d$ of $\mathcal D$ the comma category
$d\downarrow K$ is connected. The objects of this category are the pairs $(j,u)$ with $u\colon d\to Kj$, and the morphisms $(j,u)\to(j',u')$ are the morphisms
$\alpha\colon j\to j'$ with $K\alpha\circ u=u'$. The functor $K$ is *initial* if $K\downarrow d$ is connected for every $d$, that is, if
$K^{\mathrm{op}}\colon\mathcal J^{\mathrm{op}}\to\mathcal D^{\mathrm{op}}$ is final. A subcategory is final or initial if its inclusion is.
:::

:::{prf:lemma} Colimits of hom-sets as sets of components
:label: lem-hom-colimit-components

Let $K\colon\mathcal J\to\mathcal D$ be a functor from a small category to a locally small category, and let $d$ be an object of $\mathcal D$. Then

$$
\mathrm{colim}_j\,\mathcal D(d,Kj)\cong\pi_0(d\downarrow K),
$$

where $u\in\mathcal D(d,Kj)$ corresponds to the connected component of $(j,u)$.
:::

:::{prf:proof}
A cone under the diagram $j\mapsto\mathcal D(d,Kj)$ with nadir a set $E$ is a family of functions
$s_j\colon\mathcal D(d,Kj)\to E$ with $s_{j'}(K\alpha\circ u)=s_j(u)$ for all $\alpha\colon j\to j'$ and $u\colon d\to Kj$. It is the same thing as a function
$(j,u)\mapsto s_j(u)$ on the objects of $d\downarrow K$ that takes equal values at the ends of every morphism, and hence as a function
$\pi_0(d\downarrow K)\to E$.
:::

:::{prf:theorem} Final functors and colimits
:label: thm-final-functor-colimits

For a functor $K\colon\mathcal J\to\mathcal D$ between small categories the following conditions are equivalent.

1. The functor $K$ is final.
1. For every functor $F\colon\mathcal D\to\mathcal C$ and every object $c$ of $\mathcal C$, sending a cone
   $(\lambda_d)_d$ under $F$ to $(\lambda_{Kj})_j$ is a bijection from the cones under $F$ with nadir $c$ to the
   cones under $FK$ with nadir $c$.
1. For every functor $F\colon\mathcal D\to\mathcal C$, the diagram $F$ has a colimit if and only if $FK$ has one, and then the
   canonical morphism $\mathrm{colim}\,FK\to\mathrm{colim}\,F$ is an isomorphism.
1. For every functor $F\colon\mathcal D\to\mathbf{Set}$ the canonical map $\mathrm{colim}\,FK\to\mathrm{colim}\,F$ is a bijection.
1. For every object $d$ of $\mathcal D$ the set $\mathrm{colim}_j\,\mathcal D(d,Kj)$ has exactly one element.

Dually, $K$ is initial if and only if for every functor $F\colon\mathcal D\to\mathcal C$ the diagram $F$ has a limit exactly when $FK$ has one, and
then the canonical morphism $\lim F\to\lim FK$ is an isomorphism.
:::

:::{prf:proof}
Let $K$ be final, and let $(\mu_j)_j$ be a cone under $FK$ with nadir $c$. For an object $d$ choose an object $(j,u)$ of
$d\downarrow K$ and put $\lambda_d=\mu_j\circ Fu$. For a morphism $\alpha\colon(j,u)\to(j',u')$ of $d\downarrow K$,

$$
\mu_{j'}\circ Fu'=\mu_{j'}\circ FK\alpha\circ Fu=\mu_j\circ Fu .
$$

Since $d\downarrow K$ is connected, $\lambda_d$ does not depend on the choice. For $v\colon d\to d'$ and an object $(j,u)$ of $d'\downarrow K$, the pair $(j,uv)$ is an
object of $d\downarrow K$, so $\lambda_{d'}\circ Fv=\mu_j\circ F(uv)=\lambda_d$. Therefore $\lambda$ is a cone under $F$. The object
$(j,1_{Kj})$ of $Kj\downarrow K$ gives $\lambda_{Kj}=\mu_j$. Any cone $\lambda$ under $F$ with this property satisfies
$\lambda_d=\lambda_{Kj}\circ Fu=\mu_j\circ Fu$, so it is unique. Thus the first condition implies the second.

Assume the second condition. The bijections are natural in $c$. So the functor that sends $c$ to the set of cones under $F$ with nadir $c$ is
representable if and only if the corresponding functor for $FK$ is, and restriction along $K$ sends a colimit cone under $F$ to a colimit cone under $FK$. This is
the third condition. It implies the fourth, because the category of sets is cocomplete ({prf:ref}`ex-limits`).

Assume the fourth condition. {prf:ref}`lem-hom-colimit-components`, for the identity functor of $\mathcal D$, identifies the colimit of $\mathcal D(d,-)$
with $\pi_0(d\downarrow1_{\mathcal D})$. The object $(d,1_d)$ has a morphism to every object of $d\downarrow1_{\mathcal D}$, so this category is connected, and the colimit
has exactly one element. The fourth condition for $F=\mathcal D(d,-)$ gives the fifth condition. Finally, the
fifth condition implies the first by {prf:ref}`lem-hom-colimit-components`.

The last statement is the equivalence of the first and third conditions for $K^{\mathrm{op}}$.
:::

:::{prf:proposition} Composites of final functors
:label: prop-final-composition

Let $K\colon\mathcal I\to\mathcal J$ and $L\colon\mathcal J\to\mathcal D$ be functors between small categories.

1. If $K$ and $L$ are final, then $LK$ is final.
1. If $K$ and $LK$ are final, then $L$ is final.
1. If $L$ is fully faithful and $LK$ is final, then $K$ and $L$ are final.
:::

:::{prf:proof}
Let $F\colon\mathcal D\to\mathbf{Set}$ be a functor. The canonical map
$\mathrm{colim}\,FLK\to\mathrm{colim}\,F$ is the composite of the canonical maps
$\mathrm{colim}\,FLK\to\mathrm{colim}\,FL$ and $\mathrm{colim}\,FL\to\mathrm{colim}\,F$. If $K$ is final, the first of them is a bijection
by {prf:ref}`thm-final-functor-colimits`. So the composite is a bijection for every $F$ if and only if the second map is one for every $F$. By the
same theorem, $LK$ is final if and only if $L$ is. This proves the first two parts.

Let $L$ be fully faithful and $LK$ final. For an object $j$ of $\mathcal J$, sending $(i,u)$ to $(i,Lu)$ is an isomorphism of
categories from $j\downarrow K$ to $Lj\downarrow LK$. It is bijective on objects because $L$ is fully faithful. A morphism
$\alpha\colon i\to i'$ satisfies $K\alpha\circ u=u'$ if and only if $LK\alpha\circ Lu=Lu'$, because $L$ is faithful. So $j\downarrow K$ is connected, and $K$ is final. By the second part,
$L$ is final.
:::

:::{prf:proposition} Terminal objects, right adjoints, and connected categories
:label: prop-final-examples

Let $\mathbf 1$ be the category with one object and one morphism.

1. The functor $\mathbf 1\to\mathcal D$ with value an object $t$ is final if and only if $t$ is a terminal object of $\mathcal D$. So a
   diagram $F\colon\mathcal D\to\mathcal C$ on a small category with a terminal object $t$ has the colimit $Ft$.
1. A functor that has a left adjoint is final. In particular, equivalences of categories are final.
1. The functor $\mathcal J\to\mathbf 1$ is final if and only if $\mathcal J$ is connected.
:::

:::{prf:proof}
For the functor with value $t$, the comma category under $d$ has as objects the morphisms $d\to t$, and only identities as morphisms. It is
connected if and only if there is exactly one morphism $d\to t$. The statement on colimits follows from
{prf:ref}`thm-final-functor-colimits`.

If $K$ has a left adjoint, the category $d\downarrow K$ has an initial object for every $d$, by
{prf:ref}`prop-adjoint-universal-arrows`. A category with an initial object is connected. By
{prf:ref}`prop-adjoint-equivalence` every equivalence has a left adjoint.

For the functor $\mathcal J\to\mathbf 1$, the comma category under the only object of $\mathbf 1$ is isomorphic to $\mathcal J$.
:::

:::{prf:theorem} Final functors on filtered categories
:label: thm-final-functor-filtered

Let $\mathcal J$ be a filtered category. A functor $K\colon\mathcal J\to\mathcal D$ is final if and only if it satisfies the following two conditions.

1. For every object $d$ of $\mathcal D$ there are an object $j$ of $\mathcal J$ and a morphism $d\to Kj$.
1. For all morphisms $s,s'\colon d\to Kj$ there is a morphism $\gamma\colon j\to j'$ of $\mathcal J$ with
   $K\gamma\circ s=K\gamma\circ s'$.

If these conditions hold, then $\mathcal D$ is filtered too.
:::

:::{prf:proof}
A category is filtered if and only if it has an object, any two of its objects have morphisms to a common object, and
for any two parallel morphisms $\alpha,\beta\colon j\to k$ there is $\gamma\colon k\to l$ with $\gamma\alpha=\gamma\beta$. Each of these properties
gives a cone under a finite diagram. Conversely, in a category with these properties
a finite diagram has a cone under it: choose an object that receives morphisms from all the objects of the diagram, and then, for the finitely many morphisms of the
diagram one after the other, compose with a morphism that makes the resulting triangle commute.

Let $K$ be final. The first condition holds because $d\downarrow K$ has an object. For the second, call two objects $(j,s)$ and $(k,r)$ of
$d\downarrow K$ related if there are $\alpha\colon j\to l$ and $\beta\colon k\to l$ with $K\alpha\circ s=K\beta\circ r$. Objects
joined by a morphism are related, and the relation is reflexive and symmetric. It is also transitive. For let $(k,r)$ and $(m,q)$ be related by
$\alpha'\colon k\to l'$ and $\beta'\colon m\to l'$. Since $\mathcal J$ is filtered there are $\mu\colon l\to n$ and $\nu\colon l'\to n$ with
$\mu\beta=\nu\alpha'$. Then

$$
K(\mu\alpha)\circ s=K(\mu\beta)\circ r=K(\nu\alpha')\circ r=K(\nu\beta')\circ q .
$$

As $d\downarrow K$ is connected, any two of its objects are related. For $s,s'\colon d\to Kj$ this gives morphisms $\alpha,\beta\colon j\to l$ with
$K\alpha\circ s=K\beta\circ s'$. Choose $\delta\colon l\to j'$ with $\delta\alpha=\delta\beta$ and put $\gamma=\delta\alpha$. Then
$K\gamma\circ s=K\gamma\circ s'$.

Conversely, assume the two conditions. By the first, $d\downarrow K$ has an object. Let $(j,s)$ and $(k,r)$ be two of its objects,
and choose $\alpha\colon j\to l$ and $\beta\colon k\to l$. By the second condition, applied to $K\alpha\circ s$ and $K\beta\circ r$, there is $\gamma\colon l\to m$ with
$K(\gamma\alpha)\circ s=K(\gamma\beta)\circ r$. So both objects have a morphism to the same object of $d\downarrow K$, and $d\downarrow K$ is connected.

Assume the two conditions again. The category $\mathcal D$ has an object because $\mathcal J$ has one. For objects $d$ and $d'$ choose $d\to Kj$ and $d'\to Kk$,
and morphisms $j\to l$ and $k\to l$. So $d$ and $d'$ have morphisms to $Kl$. For parallel morphisms $v,w\colon d\to d'$ choose
$u\colon d'\to Kj$. By the second condition there is $\gamma\colon j\to j'$ with $K\gamma\circ uv=K\gamma\circ uw$. Hence $\mathcal D$ is filtered.
:::

:::{prf:corollary} Final full subcategories
:label: cor-final-full-subcategory

Let $\mathcal J$ be a full subcategory of a filtered category $\mathcal D$ such that every object of $\mathcal D$ has a
morphism to an object of $\mathcal J$. Then $\mathcal J$ is filtered and final in $\mathcal D$.
:::

:::{prf:proof}
A finite diagram in $\mathcal J$ has a cone under it in $\mathcal D$. Composing it with a morphism from its nadir to an object
of $\mathcal J$ gives a cone in $\mathcal J$, because $\mathcal J$ is full. So $\mathcal J$ is filtered. The first condition of
{prf:ref}`thm-final-functor-filtered` holds by hypothesis. For $s,s'\colon d\to j$ with $j$ in $\mathcal J$ there is
$t\colon j\to e$ in $\mathcal D$ with $ts=ts'$, and composing $t$ with a morphism from $e$ to an object of $\mathcal J$ gives the second condition.
:::

:::{prf:example} Functors that are final and functors that are not
:label: ex-final-functors

1. Let $D$ be a directed ordered set, that is, an ordered set that is filtered as a category. By
   {prf:ref}`cor-final-full-subcategory`, a subset $J$ of $D$ is final if every element of $D$ is less than or equal to an element
   of $J$. This condition is also necessary, because $d\downarrow J$ must have an object.
1. Let $\mathcal D$ be the category with two objects $a$ and $b$ and two morphisms $a\to b$ besides the identities. The colimit of a diagram on
   $\mathcal D$ is a coequaliser. The full subcategory on $b$ is not final, although every object has a morphism to $b$: its comma category under $a$ has the
   two morphisms $a\to b$ as objects, and no morphism between them. This is no contradiction to {prf:ref}`cor-final-full-subcategory`, as $\mathcal D$ is not filtered.
1. By {prf:ref}`prop-final-examples` an initial object of a category $\mathcal D$ gives a final functor
   $\mathbf 1\to\mathcal D$ only if it is also terminal. It always gives an initial functor, so that the limit of a diagram on $\mathcal D$ is its value at the initial object.
:::

% history

The seminar SGA 4, in the enlarged edition of 1972, calls a functor cofinal if restriction along it does not change colimits, and it gives the two conditions
of {prf:ref}`thm-final-functor-filtered` for filtered categories (Exposé I, Définition 8.1.1 and Proposition 8.1.3 of {cite}`ArtinGrothendieckVerdier1972`).
In a paper of 1973, Paré calls such functors final and describes the characterisation by connected comma categories as well known.
He assigned to every diagram $K\colon\mathcal J\to\mathcal D$ the functor that sends $d$ to the set of components of $d\downarrow K$, and he proved that two diagrams in $\mathcal D$ have the
same colimits after composition with every functor on $\mathcal D$ precisely when these functors are isomorphic. This contains the characterisation of
final functors (p. 21 of {cite}`Pare1973`).

Mac Lane defines final functors by connected comma categories. He notes that an infinite subset of the ordered set of natural numbers
was called “cofinal” in classical terminology (Section IX.3, p. 217 of {cite}`MacLane1998`). Kashiwara and Schapira keep the word
cofinal (Definition 2.5.1 of {cite}`KashiwaraSchapira2006`), and the page follows them for
{prf:ref}`lem-hom-colimit-components`, {prf:ref}`thm-final-functor-colimits`, {prf:ref}`prop-final-composition`, the second part of {prf:ref}`prop-final-examples`, and
the filtered case (Lemma 2.4.7, Propositions 2.5.2, 2.5.4, 3.2.2, and 3.2.4, and Lemma 3.3.10 of {cite}`KashiwaraSchapira2006`). In Borceux's book a
final functor is one along which limits can be restricted, so the word has the opposite meaning there
(Definition 2.11.1 of {cite}`Borceux1994Vol1`).

Connected categories and the statements on constant diagrams are in the books of Mac Lane
(Section IV.2, p. 88 and Exercises 7 and 8 of {cite}`MacLane1998`) and of Kashiwara and Schapira
(p. 13, Definition 1.2.17, Lemma 2.1.12, and Corollaries 2.4.4 and 2.4.5 of {cite}`KashiwaraSchapira2006`). In Mac Lane's definition a connected category
may have no object, while Riehl (Section 3.3, p. 91 of {cite}`Riehl2016`) and Kashiwara and Schapira ask for at least one. Riehl proves
{prf:ref}`prop-slice-connected-limits` for coslices (Proposition 3.3.8 of {cite}`Riehl2016`).

% formalisation-note

In Mathlib, connected categories are treated by Bhavik Mehta and Jakob von Raumer in
`Mathlib/CategoryTheory/IsConnected.lean`, their components by Bhavik Mehta in
`Mathlib/CategoryTheory/ConnectedComponents.lean`, and the colimit of a constant diagram of sets by Paul Reichert in
`Mathlib/CategoryTheory/Limits/IsConnected.lean`. The limits and colimits of constant diagrams are in
`Mathlib/CategoryTheory/Limits/Connected.lean`, by Bhavik Mehta and Joël Riou, and the connected limits in slices are in
`Mathlib/CategoryTheory/Limits/Constructions/Over/Connected.lean`, by Johan Commelin, Reid Barton, and Bhavik Mehta. Final functors are in
`Mathlib/CategoryTheory/Limits/Final.lean`, by Kim Morrison and Jakob von Raumer, those to the point in
`Mathlib/CategoryTheory/Limits/Final/Connected.lean`, by Joël Riou, and the results on filtered categories are in
`Mathlib/CategoryTheory/Filtered/Final.lean`, by Markus Himmel. The links do not cover {prf:ref}`ex-final-functors`.
