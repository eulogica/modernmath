(sec-presentable-objects)=
# Presentable objects

An object of a category is finitely presentable if every morphism from it to a filtered colimit factors, in an essentially unique way, through a member of the diagram. For example, a set is finitely presentable if and only if it is finite, and a group is finitely presentable if and only if it has a presentation with finitely many generators and relators.

The notion depends only on the category, and it measures the size of an object without reference to elements. For a regular cardinal $\kappa$ ({prf:ref}`def-regular-cardinal`) there is a version with sets of fewer than $\kappa$ elements in the place of finite sets, and finite sets are the case $\kappa=\aleph_0$. The page develops the corresponding shapes of colimits first.

This page contains the following statements.

* {prf:ref}`def-kappa-filtered` describes $\kappa$-filtered categories and $\kappa$-directed sets.
* {prf:ref}`prop-kappa-filtered-characterisations` gives equivalent descriptions of them.
* {prf:ref}`prop-kappa-filtered-constructions` describes constructions of $\kappa$-filtered categories.
* {prf:ref}`thm-kappa-directed-set` replaces a $\kappa$-filtered category by a $\kappa$-directed set.
* {prf:ref}`thm-kappa-filtered-commutation` describes the commutation of $\kappa$-filtered colimits with limits.
* {prf:ref}`def-presentable-object` describes presentable objects and accessible functors.
* {prf:ref}`prop-presentable-factorisation` characterises presentable objects by factorisations.
* {prf:ref}`prop-presentable-closure` describes colimits and retracts of presentable objects.
* {prf:ref}`thm-presentable-adjunctions` describes presentable objects and adjoint functors.
* {prf:ref}`thm-presentable-sets` describes the presentable sets.
* {prf:ref}`ex-presentable-objects` describes the presentable objects of some categories.

In what follows, $\kappa$ is a regular cardinal. A set is *$\kappa$-small* if it has fewer than $\kappa$ elements, and a category is $\kappa$-small if its set of morphisms is. As $\kappa$ is regular, the union of a $\kappa$-small family of $\kappa$-small sets is $\kappa$-small. A $\kappa$-small limit or colimit is one that is indexed by a $\kappa$-small category.

:::{prf:definition} Filtered categories for a regular cardinal
:label: def-kappa-filtered

A category $\mathcal J$ is *$\kappa$-filtered* if there is a cone under every functor $\mathcal I\to\mathcal J$ on a $\kappa$-small category $\mathcal I$. An ordered set is *$\kappa$-directed* if each of its $\kappa$-small subsets has an upper bound. A *$\kappa$-filtered colimit* is a colimit that is indexed by a $\kappa$-filtered category.
:::

An ordered set is $\kappa$-directed if and only if it is $\kappa$-filtered as a category. The $\aleph_0$-filtered categories are the filtered categories, and if $\kappa\leq\lambda$, then every $\lambda$-filtered category is $\kappa$-filtered.

:::{prf:proposition} Descriptions of filtered categories for a cardinal
:label: prop-kappa-filtered-characterisations

For a category $\mathcal J$ the following conditions are equivalent.

1. The category $\mathcal J$ is $\kappa$-filtered.
1. For every $\kappa$-small set $O$ of objects there is an object $k$ with a morphism $i\to k$ for every $i\in O$. For any two objects $i$ and $j$ and every $\kappa$-small set $N$ of morphisms $i\to j$ there is a morphism $\gamma\colon j\to k$ such that all the morphisms $\gamma\alpha$ with $\alpha\in N$ are equal.
1. For every $\kappa$-small set $O$ of objects and every $\kappa$-small set $M$ of morphisms between objects of $O$ there are an object $k$ and morphisms $t_i\colon i\to k$, for $i\in O$, such that $t_j\alpha=t_i$ for every $\alpha\colon i\to j$ in $M$.

:::

:::{prf:proof}
The first condition implies the second, because a $\kappa$-small set of objects is a diagram on a discrete category, and a $\kappa$-small set of parallel morphisms is a diagram on a category with two objects.

Assume the second condition, and let $O$ and $M$ be as in the third. There are an object $k_0$ and morphisms $s_i\colon i\to k_0$ for $i\in O$. For $i\in O$ the set that consists of $s_i$ and of the morphisms $s_j\alpha$, for $\alpha\colon i\to j$ in $M$, is $\kappa$-small. So there is a morphism $\gamma_i\colon k_0\to k_i$ that has the same composite with all of them. Choose an object $k'$ with morphisms $\delta_i\colon k_i\to k'$ for $i\in O$, and a morphism
$\gamma\colon k'\to k$ such that all the morphisms $\gamma\delta_i\gamma_i\colon k_0\to k$ are equal to one morphism $w$. If $O$ is empty, any object $k$ will do. Let $t_i=ws_i$. For $\alpha\colon i\to j$ in $M$,

$$
t_j\alpha=ws_j\alpha=\gamma\delta_i\gamma_is_j\alpha=\gamma\delta_i\gamma_is_i=t_i .
$$

Assume the third condition, and let $D\colon\mathcal I\to\mathcal J$ be a functor on a $\kappa$-small category. The third condition for the set of the objects $Di$ and the set of the morphisms $D\alpha$ gives a cone under $D$.
:::

:::{prf:proposition} Constructions of filtered categories for a cardinal
:label: prop-kappa-filtered-constructions

1. A category with a terminal object is $\kappa$-filtered, and so is a category that has all $\kappa$-small colimits. A product of a family of $\kappa$-filtered categories is $\kappa$-filtered.
1. If $K\colon\mathcal J\to\mathcal D$ is a final functor and $\mathcal J$ is $\kappa$-filtered, then $\mathcal D$ is $\kappa$-filtered.
1. Let $L\colon\mathcal A\to\mathcal D$ and $R\colon\mathcal B\to\mathcal D$ be functors on $\kappa$-filtered categories with the following two properties. For every object $a$ of $\mathcal A$ there are an object $b$ of $\mathcal B$ and a morphism $La\to Rb$. For all $s,s'\colon La\to Rb$ there is a morphism $\gamma\colon b\to b'$ with $R\gamma\circ s=R\gamma\circ s'$. Then the category $L\downarrow R$ is
   $\kappa$-filtered, and its projections to $\mathcal A$ and to $\mathcal B$ are final. If $R$ is final, then the two properties hold.

:::

:::{prf:proof}
(1) The morphisms to a terminal object form a cone under every diagram, and a colimit cone is a cone. For products use the second condition of {prf:ref}`prop-kappa-filtered-characterisations` in each factor.

(2) Let $O$ be a $\kappa$-small set of objects of $\mathcal D$. As $K$ is final, there are morphisms $d\to Kj_d$ for $d\in O$. There are an object $j$ of $\mathcal J$ and morphisms $j_d\to j$, so every $d\in O$ has a morphism to $Kj$. Let $N$ be a $\kappa$-small set of morphisms $d\to d'$, and choose a morphism $v\colon d'\to Kj$. Fix $s_0\in N$. By {prf:ref}`thm-final-functor-filtered` there is for every $s\in N$ a morphism $\gamma_s\colon j\to j_s$ with
$K\gamma_s\circ vs=K\gamma_s\circ vs_0$. By the third condition of {prf:ref}`prop-kappa-filtered-characterisations` there are morphisms $\delta_s\colon j_s\to k$ such that all the composites $\delta_s\gamma_s$ are equal to one morphism $\gamma$. Then $K\gamma\circ vs=K\gamma\circ vs_0$ for all $s\in N$. So $\mathcal D$ is $\kappa$-filtered. If $N$ is empty, there is nothing to prove.

(3) If $R$ is final, the two properties hold by {prf:ref}`thm-final-functor-filtered`. In general they imply, together with the fact that $\mathcal B$ is filtered, that the categories $La\downarrow R$ are filtered. For an object of $La\downarrow R$ exists by the first property. For objects $(b,s)$ and $(b',s')$ choose $\beta\colon b\to b_1$ and $\beta'\colon b'\to b_1$ and, by the second property, a morphism $\gamma\colon b_1\to b_2$ with $R(\gamma\beta)\circ s=R(\gamma\beta')\circ s'$. A
morphism that makes two parallel morphisms of $\mathcal B$ equal does so in $La\downarrow R$ too. So the projections are final by {prf:ref}`thm-filtered-comma-final`.

Let $((a_x,b_x,u_x))_{x\in X}$ be a $\kappa$-small family of objects of $L\downarrow R$, let $a$ be an object of $\mathcal A$, and let $\alpha_x\colon a_x\to a$ be morphisms. There are an object $(a,b,u)$ of $L\downarrow R$ and morphisms of the form $(\alpha_x,\beta_x)\colon(a_x,b_x,u_x)\to(a,b,u)$. To see this, choose a morphism $w\colon La\to Rb_0$, an object $b_1$ with morphisms $\varepsilon\colon b_0\to b_1$ and $\varepsilon_x\colon b_x\to b_1$ for $x\in X$, and
morphisms $\gamma_x\colon b_1\to b'_x$ with $R(\gamma_x\varepsilon_x)\circ u_x=R(\gamma_x\varepsilon)\circ w\circ L\alpha_x$. As $\mathcal B$ is $\kappa$-filtered, there are morphisms $\delta_x\colon b'_x\to b$ such that all the composites $\delta_x\gamma_x$ are equal to one morphism $\gamma\colon b_1\to b$. Put $\beta_x=\gamma\varepsilon_x$ and $u=R(\gamma\varepsilon)\circ w$. If $X$ is empty, take $b=b_0$ and $u=w$.

As $\mathcal A$ is $\kappa$-filtered, every $\kappa$-small family of objects $(a_x,b_x,u_x)$ has morphisms $\alpha_x\colon a_x\to a$ to a common object of $\mathcal A$. So the family has morphisms to a common object of $L\downarrow R$. Let $((\alpha_x,\beta_x))_{x\in X}$ be a $\kappa$-small family of parallel morphisms $(a,b,u)\to(a_1,b_1,u_1)$. Choose $\delta\colon a_1\to a_2$ such that all the composites $\delta\alpha_x$ are equal. By the preceding
paragraph, for the family that consists of $(a_1,b_1,u_1)$ alone, there is a morphism $(\delta,\varepsilon)\colon(a_1,b_1,u_1)\to(a_2,b_2,u_2)$. Choose $\gamma\colon b_2\to b_3$ such that all the composites $\gamma\varepsilon\beta_x$ are equal. Then $(\delta,\gamma\varepsilon)\colon(a_1,b_1,u_1)\to(a_2,b_3,R\gamma\circ u_2)$ has the same composite with all the morphisms $(\alpha_x,\beta_x)$. So $L\downarrow R$ is $\kappa$-filtered by
{prf:ref}`prop-kappa-filtered-characterisations`.
:::

:::{prf:theorem} Directed sets for a regular cardinal
:label: thm-kappa-directed-set

For every small $\kappa$-filtered category $\mathcal J$ there are a $\kappa$-directed set $P$ and a final functor $P\to\mathcal J$. Consequently, a category that has colimits of all diagrams indexed by $\kappa$-directed sets has all small $\kappa$-filtered colimits, and a functor on it that preserves the former preserves the latter.
:::

:::{prf:proof}
The proof is that of {prf:ref}`thm-filtered-directed-set` with $\kappa$-small sets in the place of finite sets. Regard $\kappa$ as an ordinal. It is a $\kappa$-directed set, since $\kappa$ is regular. The category $\mathcal K=\mathcal J\times\kappa$ is $\kappa$-filtered by {prf:ref}`prop-kappa-filtered-constructions`, and its projection to $\mathcal J$ is final, as in the proof of {prf:ref}`thm-filtered-directed-set`. By {prf:ref}`prop-final-composition` it suffices to find
$P$ and a final functor $P\to\mathcal K$.

Let $P$ be the set of the triples $(O,M,t)$ of a $\kappa$-small set $O$ of objects of $\mathcal K$, a $\kappa$-small set $M$ of morphisms between objects of $O$, and an object $t\in O$, such that $M$ contains exactly one morphism $m_x\colon x\to t$ for each $x\in O$, with $m_t=1_t$ and $m_yf=m_x$ for every $f\colon x\to y$ in $M$. The order, given by $(O,M,t)<(O',M',t')$ if $O\subseteq O'$, $M\subseteq M'$, and $t'\notin O$, and the functor
$F\colon P\to\mathcal K$ with $F(O,M,t)=t$ are defined as in that proof.

Let $O$ be a $\kappa$-small set of objects of $\mathcal K$ and $M$ a $\kappa$-small set of morphisms between them. By {prf:ref}`prop-kappa-filtered-characterisations` there are an object $e$ and morphisms $c_x\colon x\to e$, for $x\in O$, with $c_yf=c_x$ for every $f\colon x\to y$ in $M$. The second coordinates of the elements of $O$ have an upper bound in $\kappa$, since $\kappa$ is regular. So $e$ can be moved along a morphism to an object that does not lie in $O$. Then
$q=(O\cup\{e\},M\cup\{c_x:x\in O\}\cup\{1_e\},e)$ is an element of $P$. If $((O_x,M_x,t_x))_x$ is a $\kappa$-small family of elements of $P$, the sets $O=\bigcup_xO_x$ and $M=\bigcup_xM_x$ are $\kappa$-small, and the element $q$ constructed from them is an upper bound. So $P$ is $\kappa$-directed. The two conditions of {prf:ref}`thm-final-functor-filtered` for $F$ are verified as in the proof of {prf:ref}`thm-filtered-directed-set`.

The last statement follows from {prf:ref}`thm-final-functor-colimits`.
:::

:::{prf:theorem} Commutation with small limits
:label: thm-kappa-filtered-commutation

In the category of sets, small $\kappa$-filtered colimits commute with $\kappa$-small limits. In other words, for a $\kappa$-small category $\mathcal I$, a small $\kappa$-filtered category $\mathcal J$, and a functor $F\colon\mathcal I\times\mathcal J\to\mathbf{Set}$, the canonical map

$$
\mathrm{colim}_{j\in\mathcal J}\,\lim_{i\in\mathcal I}F(i,j)\to\lim_{i\in\mathcal I}\,\mathrm{colim}_{j\in\mathcal J}F(i,j)
$$

is a bijection.
:::

:::{prf:proof}
The category $\mathcal J$ is filtered, so elements of a colimit over $\mathcal J$ are described by {prf:ref}`thm-filtered-colimits-finite-limits`. If two elements of $F(i,j)$ represent the same element of $\mathrm{colim}_jF(i,j)$, then there is a morphism $j\to k$ under which they have the same image in $F(i,k)$. By {prf:ref}`prop-kappa-filtered-characterisations`, for every $\kappa$-small family of morphisms $\gamma_x\colon j\to j_x$ there is a morphism $\gamma\colon j\to k$ that factors
through each $\gamma_x$.

Let $(x_i)_i$ and $(x'_i)_i$ be elements of $\lim_iF(i,j)$ with the same image on the right-hand side. For each $i$ there is a morphism $\gamma_i\colon j\to j_i$ under which $x_i$ and $x'_i$ have the same image. A morphism $\gamma$ that factors through all of them shows that the two elements are equal in the colimit on the left. So the map is injective.

Let $(z_i)_i$ be an element of the right-hand side. Each $z_i$ is represented by an element of some $F(i,j_i)$. The objects $j_i$ have morphisms to a common object $j$, so $z_i$ is represented by an element $x_i\in F(i,j)$ for every $i$. For a morphism $\alpha\colon i\to i'$ of $\mathcal I$ the elements $F(\alpha,1_j)(x_i)$ and $x_{i'}$ of $F(i',j)$ represent the same element $z_{i'}$. So there is a morphism $\gamma_\alpha\colon j\to j_\alpha$ under which they have the
same image. Let $\gamma\colon j\to k$ factor through all the morphisms $\gamma_\alpha$. The images of the elements $x_i$ in the sets $F(i,k)$ form an element of $\lim_iF(i,k)$ that is mapped to $(z_i)_i$.
:::

:::{prf:definition} Presentable objects and accessible functors
:label: def-presentable-object

A functor is *$\kappa$-accessible* if it preserves the small $\kappa$-filtered colimits that exist in its domain, and it is *accessible* if it is $\kappa$-accessible for some regular cardinal $\kappa$. An object $X$ of a locally small category $\mathcal C$ is *$\kappa$-presentable* if the functor $\mathcal C(X,-)\colon\mathcal C\to\mathbf{Set}$ is $\kappa$-accessible. It is *finitely presentable* if it is $\aleph_0$-presentable, and *presentable* if it is
$\kappa$-presentable for some regular cardinal $\kappa$.
:::

If $\kappa\leq\lambda$, then $\kappa$-accessible functors are $\lambda$-accessible, and $\kappa$-presentable objects are $\lambda$-presentable. Presentable objects are also called compact or small, and a $\kappa$-accessible functor is also said to have rank $\kappa$ or at most $\kappa$.

:::{prf:proposition} Factorisations through filtered colimits
:label: prop-presentable-factorisation

Let $X$ be an object of a locally small category $\mathcal C$. The object $X$ is $\kappa$-presentable if and only if every colimit cone $(\lambda_j\colon Y_j\to Y)_j$ under a small $\kappa$-filtered diagram in $\mathcal C$ has the following two properties.

1. For every morphism $f\colon X\to Y$ there are an index $j$ and a morphism $g\colon X\to Y_j$ with $\lambda_jg=f$.
1. For all $g,g'\colon X\to Y_j$ with $\lambda_jg=\lambda_jg'$ there is a morphism $j\to k$ of the index category such that $g$ and $g'$ have the same composite with $Y_j\to Y_k$.

If $\mathcal C$ has small $\kappa$-filtered colimits, it suffices that this holds for diagrams indexed by $\kappa$-directed sets.
:::

:::{prf:proof}
By the description of filtered colimits of sets in {prf:ref}`thm-filtered-colimits-finite-limits`, the two properties say that the map $\mathrm{colim}_j\,\mathcal C(X,Y_j)\to\mathcal C(X,Y)$ is surjective and injective. The last statement follows from {prf:ref}`thm-kappa-directed-set`.
:::

:::{prf:proposition} Colimits and retracts of presentable objects
:label: prop-presentable-closure

Let $\mathcal C$ be a locally small category.

1. The colimit of a $\kappa$-small diagram of $\kappa$-presentable objects, if it exists, is $\kappa$-presentable.
1. A retract of a $\kappa$-presentable object is $\kappa$-presentable.
1. If a $\kappa$-presentable object is the colimit of a small $\kappa$-filtered diagram $(Y_j)_j$, then it is a retract of one of the objects $Y_j$.

:::

:::{prf:proof}
(1) Let $X$ be the colimit of a $\kappa$-small diagram $(X_i)_i$ of $\kappa$-presentable objects. Then $\mathcal C(X,Y)\cong\lim_i\mathcal C(X_i,Y)$, naturally in $Y$, by {prf:ref}`prop-representables-preserve-limits`. If $Y$ is the colimit of a small $\kappa$-filtered diagram $(Y_j)_j$, then

$$
\mathcal C(X,Y)\cong\lim_i\,\mathrm{colim}_j\,\mathcal C(X_i,Y_j)\cong\mathrm{colim}_j\,\lim_i\,\mathcal C(X_i,Y_j)\cong\mathrm{colim}_j\,\mathcal C(X,Y_j)
$$

by {prf:ref}`thm-kappa-filtered-commutation`, and the composite is the inverse of the canonical map.

(2) Let $i\colon X\to X'$ and $r\colon X'\to X$ satisfy $ri=1_X$, let $X'$ be $\kappa$-presentable, and let $(\lambda_j\colon Y_j\to Y)_j$ be a colimit cone under a small $\kappa$-filtered diagram. For $f\colon X\to Y$ there is $g\colon X'\to Y_j$ with $\lambda_jg=fr$, and then $\lambda_jgi=f$. If $\lambda_jg=\lambda_jg'$ for $g,g'\colon X\to Y_j$, then $gr$ and $g'r$ become equal in some $Y_k$, and so do $g=gri$ and $g'=g'ri$. So the conditions of
{prf:ref}`prop-presentable-factorisation` hold.

(3) The identity of the object factors through some $Y_j$.
:::

:::{prf:theorem} Presentable objects and adjoint functors
:label: thm-presentable-adjunctions

Let $L\colon\mathcal C\to\mathcal D$ be a functor between locally small categories with a right adjoint $R$.

1. If $R$ is $\kappa$-accessible, then $L$ sends $\kappa$-presentable objects to $\kappa$-presentable objects.
1. Suppose that $\mathcal C$ has small $\kappa$-filtered colimits and a detecting class $\mathcal G$ of $\kappa$-presentable objects such that $LG$ is $\kappa$-presentable for every $G\in\mathcal G$. Then $R$ is $\kappa$-accessible.

:::

:::{prf:proof}
(1) If $X$ is $\kappa$-presentable, then $\mathcal D(LX,-)\cong\mathcal C(X,R-)$ is a composite of two functors that preserve small $\kappa$-filtered colimits.

(2) Let $Y$ be the colimit of a small $\kappa$-filtered diagram $(Y_j)_j$ in $\mathcal D$, and let $\varphi\colon\mathrm{colim}_jRY_j\to RY$ be the canonical morphism. For $G\in\mathcal G$ the map

$$
\begin{aligned}
\mathcal C(G,\mathrm{colim}_jRY_j)&\cong\mathrm{colim}_j\,\mathcal C(G,RY_j)\cong\mathrm{colim}_j\,\mathcal D(LG,Y_j)\\
&\cong\mathcal D(LG,Y)\cong\mathcal C(G,RY)
\end{aligned}
$$

is the composition with $\varphi$. So this composition is bijective for every $G\in\mathcal G$, and $\varphi$ is an isomorphism because $\mathcal G$ is detecting.
:::

:::{prf:theorem} Presentable sets
:label: thm-presentable-sets

A set is $\kappa$-presentable in the category of sets if and only if it is $\kappa$-small. In particular, every set is presentable, and the finitely presentable sets are the finite sets.
:::

:::{prf:proof}
A set with one element is $\kappa$-presentable, because it represents the identity functor. A $\kappa$-small set is a coproduct of a $\kappa$-small family of sets with one element, so it is $\kappa$-presentable by {prf:ref}`prop-presentable-closure`.

Conversely, let $X$ be $\kappa$-presentable. The $\kappa$-small subsets of $X$ form a $\kappa$-directed set under inclusion, because $\kappa$ is regular, and $X$ is their colimit. By {prf:ref}`prop-presentable-closure` the set $X$ is a retract of a $\kappa$-small set. So it is $\kappa$-small.

By {prf:ref}`thm-successor-cardinal-regular` there is a regular cardinal that is larger than the cardinality of a given set.
:::

:::{prf:example} Presentable objects of some categories
:label: ex-presentable-objects

1. A group $G$ is finitely presentable in the category of groups if and only if it is finitely presented ({prf:ref}`def-finitely-presented-group`). The forgetful functor to sets preserves filtered colimits by {prf:ref}`ex-filtered-categories`, so the free group on a finite set is finitely presentable by {prf:ref}`thm-presentable-adjunctions`. A group with a finite presentation is a coequaliser of two homomorphisms between such free groups, and it is finitely
   presentable by {prf:ref}`prop-presentable-closure`. Conversely, let $G=\langle S\mid R\rangle$ be finitely presentable. The groups $\langle S_0\mid R_0\rangle$, for finite subsets $S_0\subseteq S$ and $R_0\subseteq R$ such that only elements of $S_0$ occur in $R_0$, form a filtered diagram with colimit $G$. So $G$ is a retract of such a group $H=\langle S_0\mid R_0\rangle$, with homomorphisms $i\colon G\to H$ and $r\colon H\to G$. Let
   $e=ir$, and let $Q$ be the quotient of $H$ by the finitely many relations $e(s)=s$, for $s\in S_0$. As $r(e(s))=r(s)$, the homomorphism $r$ induces $Q\to G$. The composite $G\to H\to Q$ is an inverse of it, because $i(r(s))=e(s)=s$ in $Q$. So $G$ is finitely presented.
1. In the same way, a module over a ring is finitely presentable in the category of modules if and only if it is finitely presented ({prf:ref}`def-finitely-presented-module`).
1. Let $E$ be an ordered set in which every directed subset has a least upper bound, viewed as a category. An element $x$ is finitely presentable if and only if every directed subset $D$ with $x\leq\sup D$ has an element $d$ with $x\leq d$. In the ordered set of the subgroups of a group these are the finitely generated subgroups.

:::

% history

Kelly defines finitely presentable objects, for categories enriched in a suitable category, by the preservation of filtered colimits, and proves that they are closed under finite colimits, that the finitely presentable sets are the finite sets, and that finitely presented algebras are finitely presentable ((2.4)–(2.7) of {cite}`Kelly1982`). The same paper describes the generalisation from finite sets to sets of fewer than $\kappa$ elements, for a regular
cardinal $\kappa$, and uses the terms $\kappa$-filtered, $\kappa$-presentable, and rank ((7.4) of {cite}`Kelly1982`).

Low treats $\kappa$-presentable objects with a second cardinal that bounds the size of the diagrams (Definition 1.2 and Lemma 1.5 of {cite}`Low2016`). Riehl defines accessible functors by the preservation of $\kappa$-filtered colimits (Definition 4.7.16 of {cite}`Riehl2016`). The Stacks Project calls finitely presentable objects categorically compact (Tag 0FWX of {cite}`StacksProject`). The page follows the terminology of Kelly and of Riehl. Its results on
$\kappa$-filtered categories extend those of [](#sec-filtered-categories), with proofs of the same form.

% formalisation-note

In Mathlib, $\kappa$-filtered categories, accessible functors, and presentable objects are defined by Joël Riou in `Mathlib/CategoryTheory/Presentable/IsCardinalFiltered.lean` and `Mathlib/CategoryTheory/Presentable/Basic.lean`. The files `Directed.lean`, `Limits.lean`, `Retracts.lean`, `Adjunction.lean`, and `Type.lean` in the same directory treat directed sets, colimits of presentable objects, retracts, adjunctions, and presentable
sets. Finitely presentable objects are in `Finite.lean`, by Andrew Yang. The links do not cover {prf:ref}`ex-presentable-objects`.
