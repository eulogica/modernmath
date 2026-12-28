(sec-homotopies-model-categories)=
# Homotopies in model categories

Morphisms of a model category can be homotopic in two ways: by a morphism from a cylinder object of the domain, or by a morphism to a path object of the codomain. The two relations coincide for morphisms from a cofibrant object to a fibrant object, and the weak equivalences between objects that are both cofibrant and fibrant are exactly the homotopy equivalences.

For example, let $A$ and $X$ be objects of a model category in which every morphism is a weak equivalence. Then the coproduct of $A$ with itself is a cylinder object for $A$, and any two morphisms from $A$ to $X$ are homotopic. If only the isomorphisms are weak equivalences, then every cylinder object for $A$ is isomorphic to $A$, and homotopic morphisms are equal.

This page contains the following statements.

* {prf:ref}`def-cylinder-path-object` introduces cylinder objects and path objects, and {prf:ref}`prop-cylinder-objects` gives their basic properties.
* {prf:ref}`def-homotopy-model-category` introduces left and right homotopies, and {prf:ref}`prop-homotopy-relations` gives the properties of the homotopy relations.
* {prf:ref}`prop-left-right-homotopy` compares left and right homotopies.
* {prf:ref}`prop-covering-homotopy-model` lifts homotopies along fibrations and extends them along cofibrations.
* {prf:ref}`prop-weak-equivalences-homotopy-classes` shows that weak equivalences induce bijections between sets of homotopy classes.
* {prf:ref}`thm-whitehead-model-categories` is Whitehead's theorem.

We work in a model category $\mathcal C$ ({prf:ref}`def-model-category`), and we write composites from right to left. The morphism with components $f$ and $g$ from a coproduct $A\sqcup B$, or to a product $A\times B$, is $(f,g)$. Every statement has a dual one, which is the same statement for the opposite model category ({prf:ref}`prop-opposite-model-category`). Duality exchanges cylinder objects and path objects, cofibrant and fibrant objects, and left and right homotopies.

## Cylinder objects and path objects

:::{prf:definition} Cylinder objects and path objects
:label: def-cylinder-path-object

Let $A$ be an object of a model category. A *cylinder object* for $A$ consists of an object $I$ and morphisms $i_0,i_1\colon A\to I$ and $\pi\colon I\to A$ such that $\pi$ is a weak equivalence and $\pi i_0=\pi i_1=1_A$. It is *good* if $(i_0,i_1)\colon A\sqcup A\to I$ is a cofibration. It is *very good* if, moreover, $\pi$ is a fibration.

A *path object* for $A$ consists of an object $P$ and morphisms $p_0,p_1\colon P\to A$ and $\sigma\colon A\to P$ such that $\sigma$ is a weak equivalence and $p_0\sigma=p_1\sigma=1_A$. It is *good* if $(p_0,p_1)\colon P\to A\times A$ is a fibration. It is *very good* if, moreover, $\sigma$ is a cofibration.
:::

:::{prf:proposition} Properties of cylinder objects
:label: prop-cylinder-objects

Let $A$ be an object of a model category.

1. There is a very good cylinder object for $A$.
1. If $(I,i_0,i_1,\pi)$ is a cylinder object for $A$, then $i_0$ and $i_1$ are weak equivalences. If it is good and $A$ is cofibrant, then $i_0$ and $i_1$ are trivial cofibrations and $I$ is cofibrant. If it is very good and $A$ is fibrant, then $I$ is fibrant.
1. If $(I,i_0,i_1,\pi)$ is a cylinder object for $A$, then so is $(I,i_1,i_0,\pi)$. If the first one is good or very good, then so is the second one.
1. Let $A$ be cofibrant, let $(I,i_0,i_1,\pi)$ be a cylinder object for $A$, and let $(I',i'_0,i'_1,\pi')$ be a good cylinder object for $A$. Form the pushout

   $$
   \begin{array}{ccc}
   A&\xrightarrow{\;i'_0\;}&I'\\
   {\scriptstyle i_1}\downarrow&&\downarrow{\scriptstyle k'}\\
   I&\xrightarrow{\;k\;}&I''
   \end{array}
   $$

   and let $\pi''\colon I''\to A$ be the morphism with $\pi''k=\pi$ and $\pi''k'=\pi'$. Then $(I'',ki_0,k'i'_1,\pi'')$ is a cylinder object for $A$. If the first cylinder object is good too, then so is this one.

The dual statements hold for path objects.
:::

:::{prf:proof}
Path objects in $\mathcal C$ are cylinder objects in the opposite category, so the last statement follows from {prf:ref}`prop-opposite-model-category`. We use the closure properties of cofibrations in {prf:ref}`cor-model-category-lifting`(3).

(1) We factor $(1_A,1_A)\colon A\sqcup A\to A$ as a cofibration $(i_0,i_1)\colon A\sqcup A\to I$ followed by a trivial fibration $\pi\colon I\to A$.

(2) Since $\pi i_0=\pi i_1=1_A$, the two-out-of-three property shows that $i_0$ and $i_1$ are weak equivalences. If $A$ is cofibrant, then the two morphisms $A\to A\sqcup A$ are cofibrations by {prf:ref}`prop-cofibrant-fibrant-objects`(1), and so are their composites $i_0$ and $i_1$ with $(i_0,i_1)$ if the cylinder object is good. Then $I$ is cofibrant by the same proposition. If $\pi$ is a fibration and $A$ is fibrant, then $I$ is fibrant by part (2) of that proposition.

(3) The morphism $(i_1,i_0)$ is the composite of $(i_0,i_1)$ and the isomorphism of $A\sqcup A$ that exchanges the two summands.

(4) By (2) the morphism $i'_0$ is a trivial cofibration, so its pushout $k$ is one too. Since $\pi''k=\pi$ is a weak equivalence, so is $\pi''$. Moreover $\pi''ki_0=\pi i_0=1_A$ and $\pi''k'i'_1=\pi'i'_1=1_A$. Suppose that both cylinder objects are good. The morphism $(ki_0,k'i'_1)$ is the composite of $i_0\sqcup1\colon A\sqcup A\to I\sqcup A$ and $(k,k'i'_1)\colon I\sqcup A\to I''$. The first one is a cofibration, because it is a coproduct of cofibrations. The second one is the pushout of $(i'_0,i'_1)\colon A\sqcup A\to I'$ along $i_1\sqcup1\colon A\sqcup A\to I\sqcup A$. In fact, both the pushout of these two morphisms and $I''$ represent the pairs of morphisms $a\colon I\to T$ and $c\colon I'\to T$ with $ai_1=ci'_0$. So the second one is a cofibration too.
:::

## The homotopy relations

:::{prf:definition} Left and right homotopies
:label: def-homotopy-model-category

Let $f,g\colon A\to X$ be morphisms of a model category. A *left homotopy* from $f$ to $g$ consists of a cylinder object $(I,i_0,i_1,\pi)$ for $A$ and a morphism $h\colon I\to X$ with $hi_0=f$ and $hi_1=g$. A *right homotopy* from $f$ to $g$ consists of a path object $(P,p_0,p_1,\sigma)$ for $X$ and a morphism $h\colon A\to P$ with $p_0h=f$ and $p_1h=g$. We write $f\sim_\ell g$ if there is a left homotopy from $f$ to $g$, and $f\sim_rg$ if there is a right homotopy.

We write $\pi_\ell(A,X)$ and $\pi_r(A,X)$ for the quotients of the set $\mathcal C(A,X)$ of morphisms by the equivalence relations generated by $\sim_\ell$ and by $\sim_r$. A morphism $f\colon X\to Y$ between bifibrant objects is a *homotopy equivalence* if there is a morphism $g\colon Y\to X$ with $gf\sim_\ell1_X$ and $fg\sim_\ell1_Y$.
:::

:::{prf:proposition} Properties of the homotopy relations
:label: prop-homotopy-relations

Let $f,g\colon A\to X$ be morphisms of a model category.

1. If $f\sim_\ell g$, then there is a left homotopy from $f$ to $g$ on a good cylinder object. If moreover $X$ is fibrant, then there is one on a very good cylinder object.
1. If $f\sim_\ell g$, then $kf\sim_\ell kg$ for every morphism $k\colon X\to Y$. If moreover $X$ is fibrant, then $fu\sim_\ell gu$ for every morphism $u\colon B\to A$.
1. If $A$ is cofibrant, then $\sim_\ell$ is an equivalence relation on $\mathcal C(A,X)$.
1. If $f\sim_\ell g$, then $f$ is a weak equivalence if and only if $g$ is one.

The dual statements hold for right homotopies. In particular, if $X$ is fibrant, then $\sim_r$ is an equivalence relation on $\mathcal C(A,X)$. If $f\sim_rg$, then $fu\sim_rgu$ for every morphism $u\colon B\to A$.
:::

:::{prf:proof}
Let $h\colon I\to X$ be a left homotopy from $f$ to $g$ on a cylinder object $(I,i_0,i_1,\pi)$.

(1) We write $(i_0,i_1)\colon A\sqcup A\to I$ as a cofibration $(j_0,j_1)\colon A\sqcup A\to J$ followed by a trivial fibration $q\colon J\to I$. Then $(J,j_0,j_1,\pi q)$ is a good cylinder object, and $hq$ is a left homotopy from $f$ to $g$ on it.

Let $X$ be fibrant. By the first statement we can assume that $I$ is good. We write $\pi=pk$ with a cofibration $k\colon I\to K$ and a trivial fibration $p\colon K\to A$. By the two-out-of-three property $k$ is a trivial cofibration. So $(K,ki_0,ki_1,p)$ is a very good cylinder object. Since $X\to*$ is a fibration, there is $h'\colon K\to X$ with $h'k=h$, and $h'$ is a left homotopy from $f$ to $g$.

(2) The morphism $kh$ is a left homotopy from $kf$ to $kg$. Now let $X$ be fibrant. By (1) we can assume that $I$ is very good. Let $(J,j_0,j_1,\rho)$ be a good cylinder object for $B$, which exists by {prf:ref}`prop-cylinder-objects`(1). In the square

$$
\begin{array}{ccc}
B\sqcup B&\xrightarrow{\;(i_0u,i_1u)\;}&I\\
{\scriptstyle(j_0,j_1)}\downarrow&&\downarrow{\scriptstyle\pi}\\
J&\xrightarrow{\;u\rho\;}&A
\end{array}
$$

both composites are $(u,u)$. The left side is a cofibration and the right side is a trivial fibration, so there is a lift $t\colon J\to I$. Then $ht$ is a left homotopy from $hi_0u=fu$ to $hi_1u=gu$.

(3) The composite $f\pi$ is a left homotopy from $f$ to itself, and cylinder objects exist by {prf:ref}`prop-cylinder-objects`(1). By part (3) of that proposition the relation is symmetric. Let $h\colon I\to X$ and $h'\colon I'\to X$ be left homotopies from $f$ to $g$ and from $g$ to $e$. By (1) we can assume that both cylinder objects are good. Since $hi_1=g=h'i'_0$, the two homotopies induce a morphism $h''\colon I''\to X$ on the pushout of {prf:ref}`prop-cylinder-objects`(4), and this is a left homotopy from $f$ to $e$.

(4) By {prf:ref}`prop-cylinder-objects`(2) the morphisms $i_0$ and $i_1$ are weak equivalences. So the two-out-of-three property shows that $f=hi_0$ is a weak equivalence if and only if $h$ is one, and if and only if $g=hi_1$ is one.

The statements on right homotopies are dual ({prf:ref}`prop-opposite-model-category`).
:::

So a morphism $k\colon X\to Y$ induces a map $k_*\colon\pi_\ell(A,X)\to\pi_\ell(A,Y)$ for every object $A$, and a morphism $j\colon B\to A$ induces a map $j^*\colon\pi_r(A,X)\to\pi_r(B,X)$ for every object $X$.

:::{prf:proposition} Comparison of left and right homotopies
:label: prop-left-right-homotopy

Let $f,g\colon A\to X$ be morphisms of a model category.

1. If $A$ is cofibrant and $f\sim_\ell g$, then there is a right homotopy from $f$ to $g$ on every good path object for $X$.
1. If $X$ is fibrant and $f\sim_rg$, then there is a left homotopy from $f$ to $g$ on every good cylinder object for $A$.
1. If $A$ is cofibrant and $X$ is fibrant, then $f\sim_\ell g$ if and only if $f\sim_rg$. In this case there are homotopies from $f$ to $g$ on every good cylinder object for $A$ and on every good path object for $X$.

:::

:::{prf:proof}
(1) Let $h\colon I\to X$ be a left homotopy from $f$ to $g$. By {prf:ref}`prop-homotopy-relations`(1) we can assume that the cylinder object $(I,i_0,i_1,\pi)$ is good, so $i_0$ is a trivial cofibration by {prf:ref}`prop-cylinder-objects`(2). Let $(P,p_0,p_1,\sigma)$ be a good path object for $X$. In the square

$$
\begin{array}{ccc}
A&\xrightarrow{\;\sigma f\;}&P\\
{\scriptstyle i_0}\downarrow&&\downarrow{\scriptstyle(p_0,p_1)}\\
I&\xrightarrow{\;(f\pi,h)\;}&X\times X
\end{array}
$$

both composites are $(f,f)$. So there is a lift $H\colon I\to P$. The morphism $Hi_1\colon A\to P$ is a right homotopy from $f$ to $g$, since $p_0Hi_1=f\pi i_1=f$ and $p_1Hi_1=hi_1=g$.

Part (2) is dual to (1) ({prf:ref}`prop-opposite-model-category`). Good cylinder objects and good path objects exist by {prf:ref}`prop-cylinder-objects`(1) and its dual. So (3) follows from (1) and (2).
:::

If $A$ is cofibrant and $X$ is fibrant, we write $f\sim g$ for the common relation, which is an equivalence relation, and $\pi(A,X)$ for the set of its classes. Then $\pi_\ell(A,X)=\pi(A,X)=\pi_r(A,X)$.

:::{prf:proposition} Covering homotopies and homotopy extension
:label: prop-covering-homotopy-model

1. Let $A$ be a cofibrant object with a good cylinder object $(I,i_0,i_1,\pi)$, and let $p\colon E\to B$ be a fibration. If $h\colon I\to B$ and $u\colon A\to E$ are morphisms with $pu=hi_0$, then there is a morphism $H\colon I\to E$ with $pH=h$ and $Hi_0=u$.
1. Let $X$ be a fibrant object with a good path object $(P,p_0,p_1,\sigma)$, and let $i\colon A\to B$ be a cofibration. If $h\colon A\to P$ and $u\colon B\to X$ are morphisms with $ui=p_0h$, then there is a morphism $H\colon B\to P$ with $Hi=h$ and $p_0H=u$.

:::

:::{prf:proof}
In (1) the morphism $i_0$ is a trivial cofibration by {prf:ref}`prop-cylinder-objects`(2). So it has the left lifting property with respect to $p$, and this gives $H$. Part (2) is the dual statement ({prf:ref}`prop-opposite-model-category`).
:::

## Weak equivalences and homotopy classes

:::{prf:proposition} Weak equivalences and homotopy classes
:label: prop-weak-equivalences-homotopy-classes

1. Let $A$ be a cofibrant object, and let $f\colon X\to Y$ be a trivial fibration or a weak equivalence between fibrant objects. Then $f_*\colon\pi_\ell(A,X)\to\pi_\ell(A,Y)$ is bijective.
1. Let $X$ be a fibrant object, and let $f\colon A\to B$ be a trivial cofibration or a weak equivalence between cofibrant objects. Then $f^*\colon\pi_r(B,X)\to\pi_r(A,X)$ is bijective.

:::

:::{prf:proof}
By duality ({prf:ref}`prop-opposite-model-category`) it suffices to prove (1). Let $f$ be a trivial fibration. Since $\emptyset\to A$ is a cofibration, every morphism $A\to Y$ is $fu$ for some $u\colon A\to X$. So $f_*$ is surjective. Let $u,v\colon A\to X$ be morphisms whose classes have the same image. By {prf:ref}`prop-homotopy-relations`(3) and (1) there is a left homotopy $h\colon I\to Y$ from $fu$ to $fv$ on a good cylinder object $(I,i_0,i_1,\pi)$ for $A$. A lift in the square

$$
\begin{array}{ccc}
A\sqcup A&\xrightarrow{\;(u,v)\;}&X\\
{\scriptstyle(i_0,i_1)}\downarrow&&\downarrow{\scriptstyle f}\\
I&\xrightarrow{\;h\;}&Y
\end{array}
$$

is a left homotopy from $u$ to $v$. So $f_*$ is injective.

Now let $f$ be a weak equivalence between fibrant objects. By {prf:ref}`prop-brown-factorisation`(2) we have $f=pi$ with a fibration $p\colon Z\to Y$, which is a trivial fibration because $f$ is a weak equivalence, and with a morphism $i\colon X\to Z$ for which there is a trivial fibration $r\colon Z\to X$ with $ri=1_X$. By the first case $p_*$ and $r_*$ are bijective. Since $r_*i_*$ is the identity, $i_*$ is bijective, and so is $f_*=p_*i_*$.
:::

:::{prf:theorem} Whitehead's theorem in a model category
:label: thm-whitehead-model-categories

A morphism between bifibrant objects of a model category is a weak equivalence if and only if it is a homotopy equivalence.
:::

:::{prf:proof}
For morphisms between bifibrant objects left and right homotopy are the same relation $\sim$ by {prf:ref}`prop-left-right-homotopy`(3). By {prf:ref}`prop-homotopy-relations`(2) and (3) it is an equivalence relation that is compatible with composition on both sides.

Let $f\colon X\to Y$ be a weak equivalence between bifibrant objects. By {prf:ref}`prop-weak-equivalences-homotopy-classes` the map $f_*\colon\pi(Y,X)\to\pi(Y,Y)$ is bijective. So there is $g\colon Y\to X$ with $fg\sim1_Y$. Then $fgf\sim f=f1_X$. Since $f_*\colon\pi(X,X)\to\pi(X,Y)$ is bijective too, $gf\sim1_X$. Hence $f$ is a homotopy equivalence.

Conversely, let $f\colon X\to Y$ and $g\colon Y\to X$ be morphisms between bifibrant objects with $gf\sim1_X$ and $fg\sim1_Y$. We write $f=pi$ with a trivial cofibration $i\colon X\to Z$ and a fibration $p\colon Z\to Y$. The object $Z$ is bifibrant by {prf:ref}`prop-cofibrant-fibrant-objects`. So by the first part there is $r\colon Z\to X$ with $ri\sim1_X$ and $ir\sim1_Z$. We have $p(ig)=fg\sim1_Y$. Let $h\colon I\to Y$ be a left homotopy from $pig$ to $1_Y$ on a good cylinder object $(I,i_0,i_1,\pi)$ for $Y$, which exists by {prf:ref}`prop-homotopy-relations`(1). By {prf:ref}`prop-covering-homotopy-model`(1) there is $H\colon I\to Z$ with $pH=h$ and $Hi_0=ig$. We put $q=Hi_1\colon Y\to Z$. Then $pq=hi_1=1_Y$, and $H$ is a left homotopy from $ig$ to $q$. Therefore

$$
qp\sim igp\sim igp\,ir=i(gf)r\sim ir\sim1_Z .
$$

So $qp$ is a weak equivalence by {prf:ref}`prop-homotopy-relations`(4). Since $pq=1_Y$, the diagram

$$
\begin{array}{ccccc}
Z&\xrightarrow{\;1\;}&Z&\xrightarrow{\;1\;}&Z\\
{\scriptstyle p}\downarrow&&{\scriptstyle qp}\downarrow&&\downarrow{\scriptstyle p}\\
Y&\xrightarrow{\;q\;}&Z&\xrightarrow{\;p\;}&Y
\end{array}
$$

commutes and shows that $p$ is a retract of $qp$. So $p$ is a weak equivalence, and hence so is $f=pi$.
:::

% history

Quillen introduced left and right homotopies in 1967, together with cylinder objects and path
objects (Section I.1, Definitions 3 and 4 of {cite}`Quillen1967`). In Quillen's text a cylinder
object is what is called a good cylinder object here, and a left homotopy is a morphism on such an
object. Two morphisms are called left homotopic there if there is a corresponding morphism on any
factorisation of the codiagonal whose second morphism is a weak equivalence. The lemmas after
these definitions contain the covering homotopy theorem, the gluing of homotopies, the comparison
of left and right homotopies, and the bijection that a trivial fibration induces on homotopy
classes (Section I.1, Lemmas 1–7 of {cite}`Quillen1967`).

Goerss and Jardine present the theorem on homotopy equivalences as the analogue of Whitehead's
theorem on CW complexes, and they prove that a weak equivalence between objects that are fibrant
and cofibrant is a homotopy equivalence (Section II.1, Theorem 1.10 of {cite}`GoerssJardine2009`).
The converse is contained in the proof of a later proposition there (Section II.1, Proposition
1.14 of {cite}`GoerssJardine2009`). Hovey states both directions as one result (Proposition 1.2.8
of {cite}`Hovey1999`). Cisinski presents homotopies on cylinder objects whose inclusion is a
cofibration (Definition 2.2.11 and Lemma 2.2.12 of {cite}`Cisinski2019`).

% formalisation-note

In Mathlib, homotopies in model categories are treated in the folder `AlgebraicTopology/ModelCategory` by Joël Riou, in the files `Cylinder.lean`, `PathObject.lean`, `LeftHomotopy.lean`, `RightHomotopy.lean`, and `Homotopy.lean`. The words “good” and “very good” are used there as here. Mathlib has Whitehead's theorem in one direction, from weak equivalences to homotopy equivalences.
