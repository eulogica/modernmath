(sec-accessible-categories)=
# Accessible categories

A category is accessible if, for some regular cardinal, all its objects are built by filtered colimits from a set of small objects, although it need not have all colimits. For example, the category of fields is accessible, because every field is the directed union of its finitely generated subfields, but it is not locally presentable, because it lacks coproducts.

For locally presentable categories the regular cardinal can always be replaced by a larger one. For accessible categories this holds for some larger cardinals only. The page describes the relation between cardinals that decides the question, and it treats accessible functors, comma categories, and pure morphisms.

This page contains the following statements.

* {prf:ref}`def-sharply-smaller` describes when a regular cardinal is sharply smaller than another.
* {prf:ref}`thm-sharply-smaller` characterises this relation by directed sets and by accessible categories.
* {prf:ref}`prop-sharply-smaller-examples` gives examples and shows that there are arbitrarily large cardinals in this relation.
* {prf:ref}`thm-accessible-presheaves` describes accessible categories as categories of presheaves.
* {prf:ref}`thm-uniformisation` describes presentable objects for larger cardinals and finds a common cardinal for a set of accessible functors.
* {prf:ref}`thm-accessible-comma` shows that comma categories of accessible functors are accessible.
* {prf:ref}`thm-accessible-solution-set` shows that accessible functors satisfy the solution set condition.
* {prf:ref}`thm-accessible-complete-cocomplete` shows that an accessible category is complete if and only if it is cocomplete.
* {prf:ref}`def-pure-morphism` describes pure morphisms.
* {prf:ref}`thm-pure-morphisms` gives the main properties of pure morphisms.
* {prf:ref}`ex-accessible-categories` describes accessible categories that are not locally presentable and a pure subgroup that is not a direct summand.

In what follows, $\kappa$ and $\lambda$ are regular cardinals. For a set $X$ let $P_\kappa(X)$ be the set of the $\kappa$-small subsets of $X$, that is, of the subsets with fewer than $\kappa$ elements, ordered by inclusion. For a locally small category $\mathcal C$ let $\mathcal C_\kappa$ be the full subcategory of the $\kappa$-presentable objects.

:::{prf:definition} Sharply smaller cardinals
:label: def-sharply-smaller

Let $\kappa$ and $\lambda$ be regular cardinals. The cardinal $\kappa$ is *sharply smaller* than $\lambda$, written $\kappa\vartriangleleft\lambda$, if $\kappa<\lambda$ and for every $\lambda$-small set $X$ the ordered set $P_\kappa(X)$ has a $\lambda$-small cofinal subset.
:::

:::{prf:theorem} Characterisations of sharply smaller cardinals
:label: thm-sharply-smaller

For regular cardinals $\kappa<\lambda$ the following conditions are equivalent.

1. The cardinal $\kappa$ is sharply smaller than $\lambda$.
1. In every $\kappa$-directed ordered set, every $\lambda$-small subset is contained in a $\lambda$-small $\kappa$-directed subset.
1. Every $\kappa$-accessible category is $\lambda$-accessible.

:::

:::{prf:proof}
*(1) implies (2).* Let $P$ be a $\kappa$-directed ordered set and $X_0$ a $\lambda$-small subset. Define $\lambda$-small subsets $X_\alpha$ of $P$ for $\alpha<\kappa$ by transfinite recursion. Choose a $\lambda$-small cofinal subset $\mathcal E_\alpha$ of $P_\kappa(X_\alpha)$ and an upper bound $b_E\in P$ of every $E\in\mathcal E_\alpha$, and let $X_{\alpha+1}$ be the union of $X_\alpha$ and the set of the elements $b_E$. For a limit ordinal $\alpha$ let $X_\alpha$ be the union of the preceding sets. As $\lambda$ is
regular and $\kappa<\lambda$, all these sets and their union $Q$ are $\lambda$-small. A $\kappa$-small subset of $Q$ is contained in $X_\alpha$ for some $\alpha<\kappa$, because $\kappa$ is regular. So it is contained in some $E\in\mathcal E_\alpha$, and it has the upper bound $b_E\in Q$. Hence $Q$ is $\kappa$-directed.

*(2) implies (3).* Let $\mathcal C$ be $\kappa$-accessible with a set $\mathcal G$ of $\kappa$-presentable objects as in {prf:ref}`def-locally-presentable`. The category $\mathcal C$ has small $\lambda$-filtered colimits, because $\lambda$-filtered categories are $\kappa$-filtered. Let $\mathcal G'$ be a set that contains, up to isomorphism, the colimits of all diagrams of elements of $\mathcal G$ indexed by $\lambda$-small $\kappa$-directed sets. By {prf:ref}`prop-presentable-closure` its elements are $\lambda$-presentable.

Let $X$ be an object of $\mathcal C$. By {prf:ref}`thm-kappa-directed-set` it is the colimit of a diagram $(G_p)_{p\in P}$ of elements of $\mathcal G$ on a $\kappa$-directed set $P$. Let $\mathcal Q$ be the set of the $\lambda$-small $\kappa$-directed subsets of $P$, ordered by inclusion. The union of a $\lambda$-small family of elements of $\mathcal Q$ is $\lambda$-small, so it is contained in an element of $\mathcal Q$. Hence $\mathcal Q$ is $\lambda$-directed. For $Q\in\mathcal Q$ let $B_Q$ be the colimit of the restriction of the diagram
to $Q$. We show that $X$ is the colimit of the objects $B_Q$. A cone $(f_Q\colon B_Q\to Z)_Q$ gives morphisms $f_p\colon G_p\to Z$, namely the composites of $G_p\to B_Q$ and $f_Q$ for the sets $Q$ that contain $p$. They do not depend on $Q$, because $\{p\}$ belongs to $\mathcal Q$ and is contained in $Q$. For $p\leq q$ they are compatible with $G_p\to G_q$, because $\{p,q\}$ belongs to $\mathcal Q$. So cones under $(B_Q)_Q$ correspond to cones under $(G_p)_p$. Hence $\mathcal C$ is $\lambda$-accessible.

*(3) implies (1).* Let $\mathcal D$ be the category whose objects are the $\kappa$-directed ordered sets and whose morphisms are the maps $f$ such that $p\leq q$ if and only if $f(p)\leq f(q)$. These maps are injective. We show that $\mathcal D$ is $\kappa$-accessible. For a diagram $(P_j)_j$ in $\mathcal D$ on a $\kappa$-directed set, let $U$ be the colimit of the sets $P_j$. The maps $P_j\to U$ are injective, and there is a unique order on $U$ that makes them order embeddings. A $\kappa$-small subset of $U$ lies in the image of some $P_j$, so it has an
upper bound. Hence $U$ is an object of $\mathcal D$, and it is the colimit of the diagram. By {prf:ref}`thm-kappa-directed-set`, $\mathcal D$ has small $\kappa$-filtered colimits, and the forgetful functor from $\mathcal D$ to the category of sets preserves them.

A $\kappa$-directed ordered set $P$ that is $\kappa$-small is $\kappa$-presentable in $\mathcal D$. Indeed, let $U$ be a colimit as before and $f\colon P\to U$ a morphism. The image of $f$ lies in the image of some $P_j$, so $f$ factors through $P_j\to U$, and the factorisation is unique, because $P_j\to U$ is injective. So {prf:ref}`prop-presentable-factorisation` applies. Every object $P$ of $\mathcal D$ is the union of its $\kappa$-small subsets that have a greatest element. These subsets are $\kappa$-directed, and they form
a $\kappa$-directed set, because an upper bound can be added to the union of a $\kappa$-small family of them. So $\mathcal D$ is $\kappa$-accessible.

By the third condition $\mathcal D$ is $\lambda$-accessible. We claim that every $\lambda$-presentable object $P$ of $\mathcal D$ is $\lambda$-small. Let $P^\top$ be the ordered set that arises from $P$ by adding a new greatest element $\top$. It is the union of the subsets $S\cup\{\top\}$ for the $\lambda$-small subsets $S$ of $P$. They are $\kappa$-directed, because they have a greatest element, and they form a $\lambda$-directed set. So the inclusion $P\to P^\top$ factors through one of these subsets, and $P$ is $\lambda$-small.

Let $X$ be a $\lambda$-small set. The ordered set $P_\kappa(X)$ is $\kappa$-directed, because $\kappa$ is regular. So it is the colimit in $\mathcal D$ of a small $\lambda$-filtered diagram $(Q_j)_j$ of $\lambda$-small objects. The set of the subsets $\{x\}$ with $x\in X$ is $\lambda$-small, so it lies in the image $Q$ of one of the maps $Q_j\to P_\kappa(X)$. The set $Q$ is $\lambda$-small and $\kappa$-directed. For a $\kappa$-small subset $A$ of $X$ the elements $\{x\}$ with $x\in A$ have an upper bound in $Q$, and it contains $A$. So
$Q$ is cofinal in $P_\kappa(X)$.
:::

:::{prf:proposition} Examples of sharply smaller cardinals
:label: prop-sharply-smaller-examples

1. If $\kappa\vartriangleleft\lambda$ and $\lambda\vartriangleleft\mu$, then $\kappa\vartriangleleft\mu$.
1. The cardinal $\aleph_0$ is sharply smaller than every uncountable regular cardinal.
1. Every regular cardinal $\kappa$ is sharply smaller than its successor $\kappa^+$.
1. If $\mu\geq\kappa$ is a cardinal, then $\kappa$ is sharply smaller than the successor $(2^\mu)^+$ of $2^\mu$. So for every set of regular cardinals there are arbitrarily large regular cardinals $\lambda$ such that every element of the set is sharply smaller than $\lambda$.
1. The cardinal $\aleph_1$ is not sharply smaller than $\aleph_{\omega+1}$.

:::

:::{prf:proof}
(1) This follows from the third condition of {prf:ref}`thm-sharply-smaller`.

(2) If $X$ is a $\lambda$-small set for an uncountable cardinal $\lambda$, then the set of the finite subsets of $X$ is finite or has the cardinality of $X$, by {prf:ref}`prop-infinite-cardinal-powers`. So it is $\lambda$-small.

(3) Let $X$ be a set with at most $\kappa$ elements. If it has fewer, then $X$ is the greatest element of $P_\kappa(X)$. Otherwise we may assume that $X$ is the ordinal $\kappa$. As $\kappa$ is regular, every $\kappa$-small subset of $\kappa$ has an upper bound $\beta<\kappa$, so it is contained in the initial segment $\{\alpha:\alpha\leq\beta\}$. These $\kappa$ initial segments form a cofinal subset of $P_\kappa(\kappa)$.

(4) The cardinal $(2^\mu)^+$ is regular by {prf:ref}`thm-successor-cardinal-regular`, and it is larger than $\kappa$. Let $X$ be a set with at most $2^\mu$ elements. A nonempty subset of $X$ with fewer than $\kappa$ elements is the image of a map $\mu\to X$. The number of these maps is at most $(2^\mu)^\mu=2^{\mu\cdot\mu}=2^\mu$. So $P_\kappa(X)$ has at most $2^\mu$ elements. For the last assertion, let $\mu$ be an upper bound of the given set of cardinals that is as large as required.

(5) Let $X$ be a set with $\aleph_\omega$ elements. Suppose that $P_{\aleph_1}(X)$ has a cofinal subset with fewer than $\aleph_{\omega+1}$ elements, and write it as a family $(C_\xi)_{\xi<\omega_\omega}$, with repetitions if necessary. For every natural number $n$ the union of the sets $C_\xi$ with $\xi<\omega_n$ has at most $\aleph_n$ elements by {prf:ref}`thm-cardinal-absorption`, so there is an element $x_n\in X$ outside this union. The countable set $\{x_n:n\in\mathbb N\}$ is contained in $C_\xi$ for some $\xi$. But $\xi<\omega_n$ for some $n$, and
$x_n\notin C_\xi$. This is a contradiction.
:::

:::{prf:theorem} Accessible categories as categories of presheaves
:label: thm-accessible-presheaves

For a small category $\mathcal A$ let $\mathrm{Ind}_\kappa(\mathcal A)$ be the full subcategory of the category of presheaves on $\mathcal A$ whose objects are the presheaves $P$ such that the category of elements $\int P$ is $\kappa$-filtered.

1. The category $\mathrm{Ind}_\kappa(\mathcal A)$ is closed under small $\kappa$-filtered colimits of presheaves. Its objects are the colimits of small $\kappa$-filtered diagrams of representable presheaves.
1. The category $\mathrm{Ind}_\kappa(\mathcal A)$ is $\kappa$-accessible, and representable presheaves are $\kappa$-presentable in it.
1. Let $\mathcal C$ be a $\kappa$-accessible category, and let $\mathcal A$ be a small full subcategory of $\mathcal C_\kappa$ that contains an object of every isomorphism class of $\mathcal C_\kappa$. The functor $X\mapsto\mathcal C(-,X)|_{\mathcal A}$ is an equivalence $\mathcal C\to\mathrm{Ind}_\kappa(\mathcal A)$.

:::

:::{prf:proof}
(1) Let $P$ be the colimit of a small $\kappa$-filtered diagram $(P_j)_j$ of objects of $\mathrm{Ind}_\kappa(\mathcal A)$. Let $O$ be a $\kappa$-small set of objects $(a,x)$ of $\int P$ and $M$ a $\kappa$-small set of morphisms between them. The colimit is computed at each object of $\mathcal A$, by {prf:ref}`prop-limits-functor-categories`. By the description of filtered colimits of sets in {prf:ref}`thm-filtered-colimits-finite-limits` there is an index $j$ such that all the elements $x\in Pa$ with $(a,x)\in O$ are images of elements $x'\in P_ja$, and after passing to a further index all the equations that make the
elements of $M$ morphisms of $\int P$ hold for the elements $x'$. By {prf:ref}`prop-kappa-filtered-characterisations`, applied to $\int P_j$, there are an object $(b,y')$ of $\int P_j$ and morphisms $(a,x')\to(b,y')$ that are compatible with the elements of $M$. Their images in $\int P$ show that $\int P$ is $\kappa$-filtered.

For a representable presheaf $\mathcal A(-,a)$ the category of elements has the terminal object $(a,1_a)$, so it is $\kappa$-filtered by {prf:ref}`prop-kappa-filtered-constructions`. Hence small $\kappa$-filtered colimits of representable presheaves belong to $\mathrm{Ind}_\kappa(\mathcal A)$. Conversely, every presheaf $P$ is the colimit of representable presheaves over $\int P$ by {prf:ref}`thm-density`.

(2) By the first part, $\mathrm{Ind}_\kappa(\mathcal A)$ has small $\kappa$-filtered colimits, and they are computed as for presheaves. Representable presheaves are finitely presentable in the category of presheaves by {prf:ref}`thm-locally-presentable-functor-category`, so they are $\kappa$-presentable in $\mathrm{Ind}_\kappa(\mathcal A)$. They form a set, and every object is a $\kappa$-filtered colimit of them.

(3) Let $NX=\mathcal C(-,X)|_{\mathcal A}$. By {prf:ref}`prop-canonical-presentation` the inclusion $\mathcal A\to\mathcal C$ is dense, and the category $\int NX$ is $\kappa$-filtered, because it is equivalent to $\mathcal C_\kappa/X$. So $N$ is a functor to $\mathrm{Ind}_\kappa(\mathcal A)$, and it is fully faithful by {prf:ref}`prop-dense-characterisation`. It preserves small $\kappa$-filtered colimits, because the objects of $\mathcal A$ are $\kappa$-presentable. For $P$ in $\mathrm{Ind}_\kappa(\mathcal A)$ let $X$ be the colimit in
$\mathcal C$ of the objects $a$ over $\int P$. Then $NX$ is the colimit of the presheaves $Na=\mathcal A(-,a)$ over $\int P$, which is $P$. So $N$ is essentially surjective, and {prf:ref}`thm-equivalence-criterion` applies.
:::

:::{prf:theorem} Uniformisation
:label: thm-uniformisation

1. Let $\mathcal C$ be a $\kappa$-accessible category and $\kappa\vartriangleleft\lambda$. An object of $\mathcal C$ is $\lambda$-presentable if and only if it is a retract of the colimit of a diagram of $\kappa$-presentable objects indexed by a $\lambda$-small $\kappa$-directed set.
1. Let $(F_i\colon\mathcal C_i\to\mathcal D_i)_{i\in I}$ be a family of accessible functors between accessible categories, where $I$ is a set. There are arbitrarily large regular cardinals $\lambda$ such that for every $i$ the categories $\mathcal C_i$ and $\mathcal D_i$ are $\lambda$-accessible and the functor $F_i$ is $\lambda$-accessible and sends $\lambda$-presentable objects to $\lambda$-presentable objects.

:::

:::{prf:proof}
(1) A colimit as in the statement is $\lambda$-presentable by {prf:ref}`prop-presentable-closure`, and so are its retracts. Conversely, the proof that the second condition of {prf:ref}`thm-sharply-smaller` implies the third shows that every object is the colimit of a small $\lambda$-filtered diagram of objects $B_Q$, each of which is the colimit of $\kappa$-presentable objects over a $\lambda$-small $\kappa$-directed set $Q$. By {prf:ref}`prop-presentable-closure`, a $\lambda$-presentable object is a retract of some $B_Q$.

(2) By {prf:ref}`prop-sharply-smaller-examples` there is a regular cardinal $\kappa$ such that for every $i$ the categories $\mathcal C_i$ and $\mathcal D_i$ and the functor $F_i$ are $\kappa$-accessible: for every $i$ there are cardinals for which the categories and the functor are accessible, and we choose $\kappa$ so that all of them are sharply smaller than $\kappa$. Let $\mathcal G_i$ be a set of $\kappa$-presentable objects of $\mathcal C_i$ that contains one of each isomorphism class ({prf:ref}`prop-canonical-presentation`). By
{prf:ref}`cor-raising-index` there is for every $i$ a regular cardinal $\mu_i$ such that the objects $F_iG$ with $G\in\mathcal G_i$ are $\mu_i$-presentable, and by {prf:ref}`thm-successor-cardinal-regular` there is a regular cardinal $\mu$ with $\mu_i<\mu$ for all $i$. Let $\lambda\geq\mu$ be a regular cardinal with $\kappa\vartriangleleft\lambda$. By {prf:ref}`prop-sharply-smaller-examples` it can be chosen arbitrarily large.

By {prf:ref}`thm-sharply-smaller` the categories $\mathcal C_i$ and $\mathcal D_i$ are $\lambda$-accessible, and $F_i$ is $\lambda$-accessible, because $\lambda$-filtered categories are $\kappa$-filtered. Let $X$ be a $\lambda$-presentable object of $\mathcal C_i$. By the first part it is a retract of the colimit of a diagram $(G_p)_{p\in Q}$ of elements of $\mathcal G_i$ on a $\lambda$-small $\kappa$-directed set $Q$. The functor $F_i$ preserves this colimit, so $F_iX$ is a retract of the colimit of the $\lambda$-small diagram of the
$\lambda$-presentable objects $F_iG_p$. By {prf:ref}`prop-presentable-closure` it is $\lambda$-presentable.
:::

:::{prf:theorem} Comma categories
:label: thm-accessible-comma

Let $F\colon\mathcal A\to\mathcal C$ and $G\colon\mathcal B\to\mathcal C$ be functors between accessible categories.

1. Suppose that $\mathcal A$, $\mathcal B$, and $\mathcal C$ are $\kappa$-accessible, that $F$ and $G$ are $\kappa$-accessible, and that $F$ sends $\kappa$-presentable objects to $\kappa$-presentable objects. Then $F\downarrow G$ is $\kappa$-accessible, and an object $(a,b,h)$ of it is $\kappa$-presentable if and only if $a$ and $b$ are $\kappa$-presentable. The projections to $\mathcal A$ and to $\mathcal B$ are $\kappa$-accessible.
1. If $F$ and $G$ are accessible, then $F\downarrow G$ is accessible, and so are its projections. In particular, the category of morphisms of $\mathcal C$ and the slice categories $\mathcal C/c$ and $c/\mathcal C$, for an object $c$ of $\mathcal C$, are accessible.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-comma-limits` the category $F\downarrow G$ has small $\kappa$-filtered colimits, and the projections preserve them. Let $a$ and $b$ be $\kappa$-presentable objects of $\mathcal A$ and $\mathcal B$ and $h\colon Fa\to Gb$. The morphisms from $(a,b,h)$ to an object $(a',b',h')$ are the pairs in the fibre product

$$
\mathcal A(a,a')\times_{\mathcal C(Fa,Gb')}\mathcal B(b,b')
$$

for the maps $u\mapsto h'\circ Fu$ and $v\mapsto Gv\circ h$. As functors of $(a',b',h')$, the three sets preserve small $\kappa$-filtered colimits, because $a$, $b$, and $Fa$ are $\kappa$-presentable and $G$ is $\kappa$-accessible. By {prf:ref}`thm-kappa-filtered-commutation` the fibre product preserves them too. So $(a,b,h)$ is $\kappa$-presentable. Up to isomorphism there is only a set of such objects, because $\mathcal A_\kappa$ and $\mathcal B_\kappa$ are equivalent to small categories and $\mathcal C$ is locally small.

In what follows, let $\mathcal A_\kappa$ and $\mathcal B_\kappa$ denote small full subcategories that contain one object of every isomorphism class of $\kappa$-presentable objects ({prf:ref}`prop-canonical-presentation`). Let $(a,b,h)$ be any object of $F\downarrow G$, and let $\mathcal J$ be the category of the morphisms $(k,l,s)\to(a,b,h)$ with $k$ in $\mathcal A_\kappa$ and $l$ in $\mathcal B_\kappa$. It is small, because $\mathcal C$ is locally small. An object of $\mathcal J$ consists of $u\colon k\to a$, $v\colon l\to b$, and $s\colon Fk\to Gl$ with $Gv\circ s=h\circ Fu$. So $\mathcal J$ is the comma category $L\downarrow R$ for the functors

$$
\begin{aligned}
&L\colon\mathcal A_\kappa/a\to\mathcal C/Gb,\quad(k,u)\mapsto(Fk,h\circ Fu),\\
&R\colon\mathcal B_\kappa/b\to\mathcal C/Gb,\quad(l,v)\mapsto(Gl,Gv).
\end{aligned}
$$

By {prf:ref}`prop-canonical-presentation` the categories $\mathcal A_\kappa/a$ and $\mathcal B_\kappa/b$ are $\kappa$-filtered, with the canonical colimits $a$ and $b$. As $G$ is $\kappa$-accessible, $Gb$ is the colimit of the objects $Gl$ over $\mathcal B_\kappa/b$. For $(k,u)$ in $\mathcal A_\kappa/a$ the object $Fk$ is $\kappa$-presentable, so by {prf:ref}`prop-presentable-factorisation` the morphism $h\circ Fu\colon Fk\to Gb$ factors through some $Gv\colon Gl\to Gb$, and two morphisms $Fk\to Gl$ over $Gb$ have the same composite with
$G\gamma$ for some morphism $\gamma\colon(l,v)\to(l',v')$ of $\mathcal B_\kappa/b$. These are the two properties in the third part of {prf:ref}`prop-kappa-filtered-constructions`. Hence $\mathcal J$ is $\kappa$-filtered, and its projections to $\mathcal A_\kappa/a$ and to $\mathcal B_\kappa/b$ are final. By {prf:ref}`thm-final-functor-colimits`, $a$ is the colimit of the objects $k$ over $\mathcal J$, and $b$ is the colimit of the objects $l$. As $F$ preserves the first colimit, the objects $(k,l,s)$ have the colimit $(a,b,h)$ in $F\downarrow G$. So
$F\downarrow G$ is $\kappa$-accessible.

If $(a,b,h)$ is $\kappa$-presentable, then by {prf:ref}`prop-presentable-closure` it is a retract of some $(k,l,s)$. So $a$ and $b$ are retracts of $k$ and $l$, and they are $\kappa$-presentable.

(2) The first assertion follows from the first part and {prf:ref}`thm-uniformisation`. The category of morphisms is the comma category of the functors $1_{\mathcal C}$ and $1_{\mathcal C}$. The category $\mathbf 1$ with one object and one morphism is $\kappa$-accessible for every $\kappa$. The functor $\mathbf 1\to\mathcal C$ with value $c$ is $\kappa$-accessible, because $\kappa$-filtered categories are connected by {prf:ref}`prop-filtered-connected`, so $c$ is the colimit of the constant diagram with value $c$ by
{prf:ref}`prop-connected-constant-diagram`. The slice categories are the comma categories of $1_{\mathcal C}$ and this functor.
:::

:::{prf:theorem} Solution sets for accessible functors
:label: thm-accessible-solution-set

Let $F\colon\mathcal C\to\mathcal D$ be an accessible functor between accessible categories. For every object $d$ of $\mathcal D$ there is a set of morphisms $d\to Fc_i$ through one of which every morphism $d\to Fc$ factors, as $Fg\circ f_i$ with $g\colon c_i\to c$. Hence, if $\mathcal C$ is complete, then $F$ has a left adjoint if and only if it is continuous.
:::

:::{prf:proof}
By {prf:ref}`thm-accessible-comma` the comma category $d\downarrow F$ is accessible. So there are a regular cardinal $\kappa$ and a set $\mathcal G$ of objects of $d\downarrow F$ such that every object is the colimit of a small $\kappa$-filtered diagram of elements of $\mathcal G$. A $\kappa$-filtered category is not empty. So every object of $d\downarrow F$ receives a morphism from an element of $\mathcal G$, and $\mathcal G$ is the required set. The last assertion follows from {prf:ref}`thm-adjoints-preserve-limits`
and {prf:ref}`thm-general-adjoint-functor`, since accessible categories are locally small.
:::

:::{prf:theorem} Complete and cocomplete accessible categories
:label: thm-accessible-complete-cocomplete

For an accessible category $\mathcal C$ the following conditions are equivalent.

1. The category $\mathcal C$ is locally presentable.
1. The category $\mathcal C$ is cocomplete.
1. The category $\mathcal C$ is complete.

:::

:::{prf:proof}
The first two conditions are equivalent by definition, and the first implies the third by {prf:ref}`thm-locally-presentable-embedding`. Let $\mathcal C$ be complete, and let $D\colon\mathcal I\to\mathcal C$ be a small diagram. We show that $D$ has a colimit. Let $\Delta\colon\mathcal C\to\mathcal C^{\mathcal I}$ be the functor that sends an object to the constant diagram. It is continuous, because limits in $\mathcal C^{\mathcal I}$ are computed at each object, by {prf:ref}`prop-limits-functor-categories`. The category $D\downarrow\Delta$ is the
category of cones under $D$, and a colimit of $D$ is an initial object of it.

By {prf:ref}`cor-raising-index`, {prf:ref}`prop-sharply-smaller-examples`, and {prf:ref}`thm-sharply-smaller` there is a regular cardinal $\lambda$ such that $\mathcal C$ is $\lambda$-accessible, $\mathcal I$ is $\lambda$-small, and all the objects $Di$ are $\lambda$-presentable. Let $\mathcal G$ be a set of $\lambda$-presentable objects as in {prf:ref}`def-locally-presentable`. Let $(f_i\colon Di\to X)_i$ be a cone under $D$, and write $X$ as the colimit of a small $\lambda$-filtered diagram $(G_j)_{j\in\mathcal J}$ of elements of $\mathcal G$.
By {prf:ref}`prop-presentable-factorisation` every $f_i$ factors through some $G_j$. As $\mathcal I$ has fewer than $\lambda$ objects, the same index $j$ can be used for all of them, with factorisations $g_i\colon Di\to G_j$. For every morphism $\alpha\colon i\to i'$ of $\mathcal I$ the morphisms $g_{i'}\circ D\alpha$ and $g_i$ have the same composite with $G_j\to X$, so they agree after composition with $G_j\to G_k$ for some morphism $j\to k$. As $\mathcal I$ has fewer than $\lambda$ morphisms, the same morphism $j\to k$ can be used
for all of them, by {prf:ref}`prop-kappa-filtered-characterisations`. So the cone $(f_i)_i$ factors through a cone with nadir $G_k$.

Hence the set of all cones under $D$ whose nadir is in $\mathcal G$ satisfies the solution set condition of {prf:ref}`thm-general-adjoint-functor` for $\Delta$ and the object $D$. This holds for every small diagram $D$ with index category $\mathcal I$, so $\Delta$ has a left adjoint. By {prf:ref}`prop-adjoint-universal-arrows` every diagram $D$ on $\mathcal I$ has a colimit.
:::

:::{prf:definition} Pure morphism
:label: def-pure-morphism

A morphism $f\colon X\to Y$ of a locally small category is *$\kappa$-pure* if for every commutative square

$$
f\circ l=r\circ t,\qquad t\colon A\to B,\quad l\colon A\to X,\quad r\colon B\to Y,
$$

in which $A$ and $B$ are $\kappa$-presentable, there is a morphism $\rho\colon B\to X$ with $\rho\circ t=l$.
:::

:::{prf:theorem} Properties of pure morphisms
:label: thm-pure-morphisms

Let $\mathcal C$ be a locally small category.

1. Split monomorphisms are $\kappa$-pure, and composites of $\kappa$-pure morphisms are $\kappa$-pure. If $g\circ f$ is $\kappa$-pure, then $f$ is $\kappa$-pure.
1. If $\mathcal C$ has small $\kappa$-filtered colimits, then every small $\kappa$-filtered colimit of $\kappa$-pure morphisms, in the category of morphisms of $\mathcal C$, is $\kappa$-pure.
1. If $\mathcal C$ is $\kappa$-accessible, then every $\kappa$-pure morphism is a monomorphism.
1. If $\mathcal C$ is $\kappa$-accessible and has pushouts, then a morphism is $\kappa$-pure if and only if it is a small $\kappa$-filtered colimit of split monomorphisms, in the category of morphisms of $\mathcal C$.
1. If $\mathcal C$ is $\kappa$-accessible and $F\colon\mathcal C\to\mathcal D$ is a $\kappa$-accessible functor to a locally small category, then $F$ sends $\kappa$-pure morphisms to $\kappa$-pure morphisms.

:::

:::{prf:proof}
(1) Let $f\circ l=r\circ t$ be a square as in {prf:ref}`def-pure-morphism`. If $e\circ f=1_X$, then $\rho=e\circ r$ satisfies $\rho\circ t=e\circ f\circ l=l$. Let $f\colon X\to Y$ and $g\colon Y\to Z$. If $f$ and $g$ are $\kappa$-pure and $g\circ f\circ l=r\circ t$, then there is $\sigma\colon B\to Y$ with $\sigma\circ t=f\circ l$, and then there is $\rho\colon B\to X$ with $\rho\circ t=l$. If $g\circ f$ is $\kappa$-pure and $f\circ l=r\circ t$, then $g\circ f\circ l=(g\circ r)\circ t$, and this gives $\rho$.

(2) Let $f\colon X\to Y$ be the colimit of $\kappa$-pure morphisms $f_j\colon X_j\to Y_j$ over a small $\kappa$-filtered category. By {prf:ref}`prop-comma-limits`, $X$ and $Y$ are the colimits of the objects $X_j$ and $Y_j$. Let $f\circ l=r\circ t$ be a square as in {prf:ref}`def-pure-morphism`. By {prf:ref}`prop-presentable-factorisation` there are an index $j$ and morphisms $l'\colon A\to X_j$ and $r'\colon B\to Y_j$ that induce $l$ and $r$. The morphisms $f_j\circ l'$ and $r'\circ t$ have the same composite with $Y_j\to Y$,
so, after passing to a further index, they are equal. As $f_j$ is $\kappa$-pure, there is $\rho'\colon B\to X_j$ with $\rho'\circ t=l'$. The composite of $\rho'$ and $X_j\to X$ is the required morphism.

(3) Let $f\colon X\to Y$ be $\kappa$-pure. Every object of $\mathcal C$ is a colimit of $\kappa$-presentable objects. So it suffices to show that $p=q$ for all $p,q\colon K\to X$ with $f\circ p=f\circ q$ and $K$ $\kappa$-presentable. Write $X$ and $Y$ as colimits of small $\kappa$-filtered diagrams $(X_i)_i$ and $(Y_j)_j$ of $\kappa$-presentable objects, with colimit cones $(\lambda_i)_i$ and $(\mu_j)_j$. By {prf:ref}`prop-presentable-factorisation` there are an index $i$ and morphisms $p',q'\colon K\to X_i$ with $p=\lambda_ip'$ and $q=\lambda_iq'$, and there
are an index $j$ and $t\colon X_i\to Y_j$ with $f\lambda_i=\mu_jt$. As $\mu_jtp'=fp=fq=\mu_jtq'$, we may assume that $tp'=tq'$, after passing to a further index $j$. As $f$ is $\kappa$-pure, there is $\rho\colon Y_j\to X$ with $\rho t=\lambda_i$. Hence $p=\rho tp'=\rho tq'=q$.

(4) By the first two parts, a small $\kappa$-filtered colimit of split monomorphisms is $\kappa$-pure. Conversely, let $f\colon X\to Y$ be $\kappa$-pure. By {prf:ref}`thm-accessible-comma` the category of morphisms of $\mathcal C$ is $\kappa$-accessible, and its $\kappa$-presentable objects are the morphisms between $\kappa$-presentable objects. So $f$ is the colimit of a small $\kappa$-filtered diagram of morphisms $t_j\colon A_j\to B_j$ between $\kappa$-presentable objects, with the colimit cone given by $l_j\colon A_j\to X$ and $r_j\colon B_j\to Y$. Let $P_j$ be
the pushout of $t_j$ and $l_j$, and let $s_j\colon X\to P_j$ be its coprojection. As $f$ is $\kappa$-pure, there is $\rho_j\colon B_j\to X$ with $\rho_jt_j=l_j$. The morphisms $1_X$ and $\rho_j$ induce a morphism $P_j\to X$, which shows that $s_j$ is a split monomorphism. The morphisms $s_j$ form a $\kappa$-filtered diagram. By {prf:ref}`thm-interchange-limits` the colimit of the objects $P_j$ is the pushout of $\mathrm{colim}_jA_j\to\mathrm{colim}_jB_j$ and $\mathrm{colim}_jA_j\to\mathrm{colim}_jX$. By {prf:ref}`prop-filtered-connected`
and {prf:ref}`prop-connected-constant-diagram` the colimit of the constant diagram is $X$, so this is the pushout of $f\colon X\to Y$ and $1_X$, which is $Y$. So $f$ is the colimit of the morphisms $s_j$.

(5) Let $f\colon X\to Y$ be $\kappa$-pure, and let $Ff\circ l=r\circ t$ with $t\colon A\to B$ a morphism between $\kappa$-presentable objects of $\mathcal D$. Write $X$ and $Y$ as colimits as in the third part. Then $FX$ and $FY$ are the colimits of the objects $FX_i$ and $FY_j$. So there are an index $i$ and $l'\colon A\to FX_i$ with $l=F\lambda_i\circ l'$, and there are an index $j$, $r'\colon B\to FY_j$ with $r=F\mu_j\circ r'$, and $s\colon X_i\to Y_j$ with $f\lambda_i=\mu_js$. Now

$$
F\mu_j\circ Fs\circ l'=Ff\circ F\lambda_i\circ l'=Ff\circ l=r\circ t=F\mu_j\circ r'\circ t,
$$

so we may assume that $Fs\circ l'=r'\circ t$, after passing to a further index $j$. As $f$ is $\kappa$-pure, there is $\rho\colon Y_j\to X$ with $\rho s=\lambda_i$. Then $F\rho\circ r'\circ t=F\rho\circ Fs\circ l'=F\lambda_i\circ l'=l$, so $F\rho\circ r'$ is the required morphism.
:::

:::{prf:example} Accessible categories and pure morphisms
:label: ex-accessible-categories

1. The category of sets and injective maps is $\aleph_0$-accessible. Filtered colimits are computed as for sets, finite sets are finitely presentable, and every set is the directed union of its finite subsets. The category is not locally presentable: the two maps from a set with one element to a set with two elements have no coequaliser, because an injective map does not identify them.
1. The category of fields is $\aleph_0$-accessible. A filtered colimit of fields, computed on the underlying sets as for rings ({prf:ref}`ex-filtered-categories`), is a field. A field $E$ that is generated by a finite subset $S$ is finitely presentable: for a homomorphism from $E$ to a filtered colimit of fields $K_j$, the image of $S$ lies in the image of some $K_j$, and so does the image of $E$. The factorisation through $K_j$ is unique, because homomorphisms of fields are injective. Every field is the directed union of its finitely generated subfields, and there is only a set of them
   up to isomorphism. The category is not locally presentable, because no field is the coproduct of $\mathbb Q$ and the field with two elements.
1. By {prf:ref}`prop-sharply-smaller-examples` and {prf:ref}`thm-sharply-smaller` there is an $\aleph_1$-accessible category that is not $\aleph_{\omega+1}$-accessible. By the proof of the theorem, the category of $\aleph_1$-directed ordered sets and order embeddings is an example.
1. The direct sum $\bigoplus_{n\in\mathbb N}\mathbb Z$ is a subgroup of the product $\prod_{n\in\mathbb N}\mathbb Z$, and the inclusion $f$ is $\aleph_0$-pure in the category of abelian groups. Let $f\circ l=r\circ t$ be a square as in {prf:ref}`def-pure-morphism`. As $A$ is finitely generated by {prf:ref}`ex-presentable-objects`, the image of $l$ lies in the subgroup $\mathbb Z^m$ of the first $m$ coordinates for some $m$. Let $\pi$ be the projection of the product onto $\mathbb Z^m$. Then $\rho=\pi\circ r$ satisfies
   $\rho\circ t=\pi\circ f\circ l=l$. But $f$ is not a split monomorphism. Otherwise the quotient of the product by the direct sum would be isomorphic to a subgroup of $\prod_{n\in\mathbb N}\mathbb Z$, in which no element except $0$ is divisible by all powers of $2$. The class of $(2^n)_n$ in the quotient is not $0$, and it is divisible by $2^k$ for every $k$, because all but finitely many of the numbers $2^n$ are.
1. The inclusion $\mathbb Z\to\mathbb Q$ of abelian groups is a monomorphism that is not $\kappa$-pure for any $\kappa$. Consider the square with $t\colon\mathbb Z\to\mathbb Z$ the multiplication by $2$, $l=1_{\mathbb Z}$, and $r(1)=1/2$. There is no homomorphism $\rho\colon\mathbb Z\to\mathbb Z$ with $\rho\circ t=1_{\mathbb Z}$.

:::

% history

Lair defined these categories in 1981, relative to an inaccessible cardinal, under the name *catégories modelables*, and proved that, up to equivalence, they are the categories of the models of small sketches in the category of sets (Section 1 and Propositions 1 and 2 of {cite}`Lair1981`). The name *accessible* comes from the book of Makkai and Paré {cite:p}`MakkaiPare1989`, to which Positselski credits the concept as well (Introduction, 0.6 of {cite}`Positselski2024`). Adámek and Rosický credit
the concept of a finitely accessible category to Lair and to Makkai and Paré (p. 33 of {cite}`AdamekRosicky2001`), and Lair identifies the two notions (Notes 1 and 7, pp. 53 and 77 of {cite}`Lair1996`). The relation of {prf:ref}`def-sharply-smaller` is due to Makkai and Paré as well (p. 36 of {cite}`Low2016`), and Low calls the smaller cardinal sharply less than the other.

Categories of objects with additional structure, such as comma categories, go back further. Positselski finds results of this kind, stated for locally presentable categories with a remark about others, in a preprint of Ulmer from 1977, and discusses their later history and the size of the cardinals that they need (Introduction of {cite}`Positselski2024`). The limit theorem of Makkai and Paré shows that accessible categories are closed under many limits of categories (p. 33 of {cite}`Low2016`).

The page follows Low (Sections 1 and 2 of {cite}`Low2016`) for the definition of the relation between cardinals, for the presentable objects for a larger cardinal, and for comma categories. For the proofs of the last two topics Low refers to other works, and the page gives direct arguments. Low assumes that both functors in {prf:ref}`thm-accessible-comma` preserve presentable objects, but the argument uses this for the first functor only.

% formalisation-note

In Mathlib, the theory is in the directory `Mathlib/CategoryTheory/Presentable`, written mostly by Joël Riou. The files `SharplyLT/Basic.lean` and `SharplyLT/Lemmas.lean` treat the relation between cardinals, and `SharplyLT/Basic.lean` defines it by the category of directed ordered sets that the proof of {prf:ref}`thm-sharply-smaller` uses. The files `Uniformization.lean`, `Comma.lean`, and `CardinalPure.lean` contain the uniformisation theorem, comma categories, and pure morphisms, and
`SolutionSetCondition.lean`, by Joël Riou and Dagur Asgeirsson, contains the solution set condition. The links do not cover {prf:ref}`thm-accessible-presheaves`, {prf:ref}`thm-accessible-complete-cocomplete`, and {prf:ref}`ex-accessible-categories`.
