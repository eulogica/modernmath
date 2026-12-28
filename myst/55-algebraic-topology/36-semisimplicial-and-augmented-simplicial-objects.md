(sec-semisimplicial-and-augmented-simplicial-objects)=
# Semisimplicial and augmented simplicial objects

A semisimplicial object has faces but no degeneracies, and an augmented simplicial object has one more term in degree $-1$. They are contravariant functors on two variants of the simplex category: the subcategory of the injective maps, and the category with the empty ordered set as an additional object.

For example, a triangle with its edges and vertices is a semisimplicial set with seven elements. The simplicial set $\Delta[2]$ arises from it by adjoining the degenerate simplices. The singular simplices of a space form a simplicial set, and hence also a semisimplicial set, and the map to a one-point set is an augmentation.

This page contains the following statements.

* {prf:ref}`thm-simplex-category-presentation` gives a normal form for the maps of the simplex category, and shows that the simplicial identities are all the relations between faces and degeneracies.
* {prf:ref}`prop-monotone-maps-to-the-interval` describes the simplices of $\Delta[1]$.
* {prf:ref}`def-semisimplicial-object` introduces semisimplicial objects, and {prf:ref}`prop-semisimplicial-face-operators` describes them by their face operators.
* {prf:ref}`def-braced-simplicial-set` introduces braced simplicial sets, and {prf:ref}`thm-adjoining-degeneracies` shows that they are the simplicial sets that arise from semisimplicial sets by adjoining degeneracies.
* {prf:ref}`def-augmented-simplex-category` introduces the augmented simplex category, and {prf:ref}`prop-augmented-objects-as-functors` describes augmented simplicial objects as functors.
* {prf:ref}`def-ordinal-sum` and {prf:ref}`prop-ordinal-sum` are about the ordinal sum of finite ordered sets.
* {prf:ref}`prop-colimit-of-a-simplicial-object` computes the colimit of a simplicial object as a coequaliser.

We write $\delta_i$ and $\sigma_i$ for the cofaces and codegeneracies of the simplex category $\Delta$, and $d_i$ and $s_i$ for the faces and degeneracies of a simplicial object.

## Generators and relations of the simplex category

:::{prf:theorem} Presentation of the simplex category
:label: thm-simplex-category-presentation

1. Every morphism $\theta\colon[m]\to[n]$ of $\Delta$ can be written in exactly one way as

   $$
   \theta=\delta_{i_1}\cdots\delta_{i_r}\sigma_{j_1}\cdots\sigma_{j_s}
   $$

   with $n\geq i_1>\dots>i_r\geq0$ and $0\leq j_1<\dots<j_s<m$. Here $i_1,\dots,i_r$ are the elements of $[n]$ that are not values of $\theta$, and $j_1,\dots,j_s$ are the elements $j<m$ with $\theta(j)=\theta(j+1)$.
1. Let $\mathcal C$ be a category, let $X_0,X_1,\dots$ be objects of $\mathcal C$, and let $d_i\colon X_n\to X_{n-1}$ for $0\leq i\leq n$ and $n\geq1$, and $s_i\colon X_n\to X_{n+1}$ for $0\leq i\leq n$, be morphisms that satisfy the simplicial identities of {prf:ref}`prop-simplicial-identities`. There is exactly one simplicial object of $\mathcal C$ with these objects, faces, and degeneracies.
1. Let $X$ and $Y$ be simplicial objects of $\mathcal C$. A family of morphisms $f_n\colon X_n\to Y_n$ is a morphism of simplicial objects if and only if $d_if_n=f_{n-1}d_i$ and $s_if_n=f_{n+1}s_i$ for all $i$ and $n$ for which these are defined.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-simplex-category-image-factorisation` we have $\theta=u\circ p$ for exactly one pair of a surjective map $p\colon[m]\to[k]$ and an injective map $u\colon[k]\to[n]$. The composite $\delta_{i_1}\cdots\delta_{i_r}$ with $i_1>\dots>i_r$ is injective. The map $\delta_{i_r}$ omits $i_r$, and the maps that follow it do not move the elements that are smaller than their index. So the elements that are omitted by the composite are $i_1,\dots,i_r$. An injective monotone map with values in $[n]$ is determined by its image. So $u$ has exactly one representation of this form. The composite $\sigma_{j_1}\cdots\sigma_{j_s}$ with $j_1<\dots<j_s$ is surjective. It first identifies $j_s$ and $j_s+1$, and this does not change the smaller elements. So the elements $j<m$ at which $j$ and $j+1$ have the same image are $j_1,\dots,j_s$. A surjective monotone map on $[m]$ is determined by the set of these elements. So $p$ has exactly one representation of this form.

(2) The uniqueness follows from {prf:ref}`prop-simplex-category-generated-by-cofaces-and-codegeneracies`. For the existence we consider words in the generators $\delta_i$ and $\sigma_j$ that can be composed. The simplicial identities correspond to the relations

$$
\delta_a\delta_b=\delta_{b+1}\delta_a\ (a\leq b),\qquad\sigma_a\sigma_b=\sigma_b\sigma_{a+1}\ (a\geq b),
$$

$$
\sigma_j\delta_i=\delta_i\sigma_{j-1}\ (i<j),\qquad\sigma_j\delta_i=\mathrm{id}\ (i=j,j+1),\qquad\sigma_j\delta_i=\delta_{i-1}\sigma_j\ (i>j+1).
$$

We claim that every word can be transformed into a normal form as in (1) by replacing, finitely many times, a part of the word that is a left-hand side of one of these relations by the right-hand side. First we apply the relations of the second line as long as possible. Every step decreases the number of the pairs that consist of a $\sigma$ and a $\delta$ to the right of it. So the process ends, and then all letters $\delta$ are to the left of all letters $\sigma$. Then we apply the relations of the first line. They do not change the number and the kinds of the letters, and every step increases the sum of the indices by $1$. This sum is bounded for words with a given target and a given number of letters. So the process ends with a word in which the indices of the letters $\delta$ are strictly decreasing and the indices of the letters $\sigma$ are strictly increasing.

A word $w$ from $[m]$ to $[n]$ defines a map $\theta_w\colon[m]\to[n]$ in $\Delta$ and, by $\delta_i\mapsto d_i$ and $\sigma_i\mapsto s_i$ with the opposite order of composition, a morphism $X_w\colon X_n\to X_m$. Both $\theta_w$ and $X_w$ are not changed by the replacements above, by {prf:ref}`prop-simplicial-identities` and by the assumption. If two words $v$ and $w$ have $\theta_v=\theta_w$, then by the uniqueness in (1) they are transformed into the same normal form. So $X_v=X_w$. Hence $\theta_w^*=X_w$ is well defined for all morphisms of $\Delta$. It is a functor, because the composite of two words belongs to the composite of the maps.

(3) If the family commutes with the faces and degeneracies, then it commutes with $\theta^*$ for all composites $\theta$ of cofaces and codegeneracies, and these are all morphisms of $\Delta$.
:::

:::{prf:proposition} Monotone maps to the interval
:label: prop-monotone-maps-to-the-interval

For $n\geq0$ and $0\leq i\leq n+1$ let $\kappa_i\colon[n]\to[1]$ be the monotone map with $\kappa_i(t)=0$ for $t<i$ and $\kappa_i(t)=1$ for $t\geq i$. The maps $\kappa_0,\dots,\kappa_{n+1}$ are pairwise different, and they are all the monotone maps $[n]\to[1]$. So the simplicial set $\Delta[1]$ has exactly $n+2$ simplices of dimension $n$. Moreover, for $0\leq j\leq n$ we have

$$
\kappa_i\circ\delta_j=\begin{cases}\kappa_{i-1}&\text{if }j<i,\\\kappa_i&\text{if }j\geq i,\end{cases}\quad(n\geq1),\qquad
\kappa_i\circ\sigma_j=\begin{cases}\kappa_{i+1}&\text{if }j<i,\\\kappa_i&\text{if }j\geq i.\end{cases}
$$
:::

:::{prf:proof}
A monotone map $\kappa\colon[n]\to[1]$ is determined by the number $i$ of the elements that it maps to $0$, and then $\kappa=\kappa_i$. The $n$-simplices of $\Delta[1]$ are the monotone maps $[n]\to[1]$. The number of elements $t\in[n-1]$ with $\delta_j(t)<i$ is $i-1$ if $j<i$, and $i$ if $j\geq i$, because the values of $\delta_j$ are the elements of $[n]$ other than $j$. The number of elements $t\in[n+1]$ with $\sigma_j(t)<i$ is $i+1$ if $j<i$, and $i$ if $j\geq i$, because $\sigma_j$ takes the value $j$ twice and all other values once.
:::

## Semisimplicial objects

:::{prf:definition} Semisimplicial object
:label: def-semisimplicial-object

Let $\Delta_{\mathrm{inj}}$ be the subcategory of $\Delta$ with the same objects and with the injective monotone maps as morphisms. A *semisimplicial object* of a category $\mathcal C$ is a functor $S\colon\Delta_{\mathrm{inj}}^{\mathrm{op}}\to\mathcal C$, and morphisms are natural transformations. We write $S_n=S([n])$, and $d_i\colon S_n\to S_{n-1}$ for the morphism that belongs to $\delta_i$. A *semisimplicial set* is a semisimplicial object of $\mathbf{Set}$. The restriction of a simplicial object to $\Delta_{\mathrm{inj}}^{\mathrm{op}}$ is its *underlying semisimplicial object*.
:::

:::{prf:proposition} Semisimplicial objects and faces
:label: prop-semisimplicial-face-operators

Let $S_0,S_1,\dots$ be objects of a category $\mathcal C$, and let $d_i\colon S_n\to S_{n-1}$ for $0\leq i\leq n$ and $n\geq1$ be morphisms. There is a semisimplicial object with these objects and morphisms if and only if $d_id_j=d_{j-1}d_i$ on $S_n$ for $n\geq2$ and $0\leq i<j\leq n$. It is unique. A family of morphisms $S_n\to T_n$ between semisimplicial objects is a morphism if and only if it commutes with the morphisms $d_i$.
:::

:::{prf:proof}
The identities hold in $\Delta_{\mathrm{inj}}$ by {prf:ref}`prop-simplicial-identities`. By {prf:ref}`prop-simplex-category-generated-by-cofaces-and-codegeneracies` every injective monotone map is a composite of cofaces, and this gives the uniqueness and the assertion on morphisms. For the existence we argue as in the proof of {prf:ref}`thm-simplex-category-presentation`(2) with the words in the letters $\delta_i$ alone. Such a word is transformed into a normal form by the relations $\delta_a\delta_b=\delta_{b+1}\delta_a$ for $a\leq b$, and these correspond to the given identities. By part (1) of the theorem two words with the same composite in $\Delta_{\mathrm{inj}}$ have the same normal form.
:::

:::{prf:definition} Braced simplicial set
:label: def-braced-simplicial-set

A simplicial set $X$ is *braced* if for every $n\geq1$ and every nondegenerate simplex $x\in X_n$ the faces $d_0x,\dots,d_nx$ are nondegenerate. Then the nondegenerate simplices of $X$ form a semisimplicial set $X^{\mathrm{nd}}$ with the faces of $X$, by {prf:ref}`prop-semisimplicial-face-operators`.
:::

For example, every nonsingular simplicial set is braced ({prf:ref}`prop-nonsingular-criteria`(2)), and in particular the nerve of a partially ordered set is braced. The simplicial set $\Delta[1]/\partial\Delta[1]$ is braced but not nonsingular. The simplicial set $\Delta[2]/\partial\Delta[2]$ is not braced, because the faces of its nondegenerate triangle are degenerate.

:::{prf:theorem} Adjoining degeneracies
:label: thm-adjoining-degeneracies

Let $S$ be a semisimplicial set. Let $S^+_n$ be the set of the pairs $(p,s)$ with a monotone surjection $p\colon[n]\to[k]$ and $s\in S_k$. For a monotone map $\beta\colon[m]\to[n]$ let $\beta^*(p,s)=(q,u^*s)$, where $p\circ\beta=u\circ q$ with $q$ surjective and $u$ injective.

1. $S^+$ is a simplicial set. The map $\iota\colon S\to S^+$, $s\mapsto(\mathrm{id},s)$, is a morphism of semisimplicial sets, and it is an isomorphism from $S$ to the semisimplicial set of the nondegenerate simplices of $S^+$. In particular $S^+$ is braced.
1. For every simplicial set $Y$ the rule $f\mapsto f\circ\iota$ is a bijection from the simplicial maps $S^+\to Y$ to the semisimplicial maps $S\to Y$. So the functor $S\mapsto S^+$ is left adjoint to the functor from simplicial sets to semisimplicial sets that forgets the degeneracies.
1. The functor $S\mapsto S^+$ is an equivalence from the category of semisimplicial sets to the category of braced simplicial sets with the simplicial maps that carry nondegenerate simplices to nondegenerate simplices. For a braced simplicial set $X$ the rule $(p,x)\mapsto p^*x$ is an isomorphism $(X^{\mathrm{nd}})^+\cong X$.

:::

:::{prf:proof}
(1) Clearly $\mathrm{id}^*(p,s)=(p,s)$. Let $\gamma\colon[l]\to[m]$ and $\beta\colon[m]\to[n]$ be monotone maps, let $p\circ\beta=u\circ q$, and let $q\circ\gamma=v\circ r$, with $q$ and $r$ surjective and $u$ and $v$ injective. Then $\gamma^*\beta^*(p,s)=(r,v^*u^*s)$. Since $p\circ\beta\circ\gamma=(u\circ v)\circ r$ is the image factorisation, this is equal to $(\beta\circ\gamma)^*(p,s)$. So $S^+$ is a simplicial set. For an injective map $\beta$ we have $\beta^*(\mathrm{id},s)=(\mathrm{id},\beta^*s)$, so $\iota$ is a morphism of semisimplicial sets, and it is injective. For a surjective map $\beta$ we have $\beta^*(p,s)=(p\circ\beta,s)$. So $(p,s)=p^*(\mathrm{id},s)$ is degenerate if $p$ is not an identity map. Conversely, by {prf:ref}`prop-degeneracy-via-elementary-degeneracies` a degenerate simplex is equal to $\beta^*(p',s')=(p'\circ\beta,s')$ for a surjective map $\beta$ that is not injective, and then $p'\circ\beta$ is not an identity map. So a simplex $(p,s)$ is nondegenerate if and only if $p$ is an identity map. This shows the remaining assertions.

(2) Let $f_0\colon S\to Y$ be a semisimplicial map. A simplicial map $f$ with $f\circ\iota=f_0$ has $f(p,s)=f(p^*\iota(s))=p^*f_0(s)$. So there is at most one. Conversely we define $f$ by this formula. With $p\circ\beta=u\circ q$ as above,

$$
f(\beta^*(p,s))=f(q,u^*s)=q^*f_0(u^*s)=q^*u^*f_0(s)=\beta^*p^*f_0(s)=\beta^*f(p,s).
$$

So $f$ is a simplicial map. By {prf:ref}`prop-adjoint-universal-arrows` these bijections define a left adjoint functor.

(3) Let $X$ be a braced simplicial set. By (2) the inclusion $X^{\mathrm{nd}}\to X$ extends to the simplicial map $(X^{\mathrm{nd}})^+\to X$, $(p,x)\mapsto p^*x$. By {prf:ref}`thm-eilenberg-zilber-lemma` it is bijective in every dimension. So every braced simplicial set is isomorphic to some $S^+$, and such an isomorphism preserves nondegenerate simplices. Let $S$ and $T$ be semisimplicial sets. By (2) the simplicial maps $S^+\to T^+$ correspond to the semisimplicial maps $S\to T^+$. Such a map preserves nondegenerate simplices if and only if the corresponding map has its values in $\iota(T)$, by (1). So these maps correspond to the semisimplicial maps $S\to T$. Hence the functor is fully faithful and essentially surjective, and it is an equivalence by {prf:ref}`thm-equivalence-criterion`.
:::

## The augmented simplex category

:::{prf:definition} Augmented simplex category
:label: def-augmented-simplex-category

Let $[-1]$ be the empty ordered set. The *augmented simplex category* $\Delta_+$ has as objects the ordered sets $[n]$ for $n\geq-1$, and as morphisms the monotone maps. So $\Delta$ is a full subcategory of $\Delta_+$. For every $n\geq-1$ there is exactly one morphism $[-1]\to[n]$, and there is no morphism $[n]\to[-1]$ for $n\geq0$.
:::

:::{prf:proposition} Augmented simplicial objects as functors
:label: prop-augmented-objects-as-functors

Let $\mathcal C$ be a category. A functor $Y\colon\Delta_+^{\mathrm{op}}\to\mathcal C$ defines an augmented simplicial object of $\mathcal C$. It consists of the restriction of $Y$ to $\Delta^{\mathrm{op}}$, the object $Y([-1])$, and the morphism $\varepsilon\colon Y([0])\to Y([-1])$ that belongs to $[-1]\to[0]$. This is an isomorphism from the category of the functors $\Delta_+^{\mathrm{op}}\to\mathcal C$ to the category of the augmented simplicial objects of $\mathcal C$.
:::

:::{prf:proof}
We have $\varepsilon d_0=\varepsilon d_1$, because there is only one morphism $[-1]\to[1]$. So the functor $Y$ defines an augmented simplicial object. Conversely let $\varepsilon\colon X\to X_{-1}$ be an augmented simplicial object. For $n\geq0$ let $\varepsilon_n\colon X_n\to X_{-1}$ be the composite $\varepsilon\alpha^*$ for a map $\alpha\colon[0]\to[n]$. By {prf:ref}`def-augmented-simplicial-object` it does not depend on $\alpha$. For a morphism $\theta\colon[m]\to[n]$ of $\Delta$ we have $\varepsilon_m\theta^*=\varepsilon(\theta\circ\alpha)^*=\varepsilon_n$ for every $\alpha\colon[0]\to[m]$. So we get exactly one functor $Y$ on $\Delta_+^{\mathrm{op}}$ that extends $X$, has the value $X_{-1}$ at $[-1]$, and maps $[-1]\to[0]$ to $\varepsilon$: it maps $[-1]\to[n]$ to $\varepsilon_n$. A family of morphisms that is compatible with the operators of $X$ and with $\varepsilon$ is also compatible with the morphisms $\varepsilon_n$. So the two notions of morphisms agree.
:::

:::{prf:definition} Ordinal sum
:label: def-ordinal-sum

For $m,n\geq-1$ the *ordinal sum* of $[m]$ and $[n]$ is $[m]\oplus[n]=[m+n+1]$. Let

$$
\lambda\colon[m]\to[m]\oplus[n],\ t\mapsto t,\qquad\rho\colon[n]\to[m]\oplus[n],\ t\mapsto m+1+t .
$$

For monotone maps $f\colon[m]\to[m']$ and $g\colon[n]\to[n']$ let $f\oplus g\colon[m]\oplus[n]\to[m']\oplus[n']$ be the map with $(f\oplus g)\circ\lambda=\lambda\circ f$ and $(f\oplus g)\circ\rho=\rho\circ g$.
:::

So $[m]\oplus[n]$ is the disjoint union of the two ordered sets, where all elements of $[m]$ are smaller than all elements of $[n]$. For example, $\delta_i=\mathrm{id}_{[i-1]}\oplus\delta_0$ for the coface $\delta_i\colon[n-1]\to[n]$ and the map $\delta_0\colon[n-i-1]\to[n-i]$ that omits $0$, where $\delta_0$ is the map $[-1]\to[0]$ if $i=n$.

:::{prf:proposition} Properties of the ordinal sum
:label: prop-ordinal-sum

1. The ordinal sum is a functor $\Delta_+\times\Delta_+\to\Delta_+$. It is strictly associative with the strict unit $[-1]$. So $\Delta_+$ is a monoidal category whose associativity and unit isomorphisms are identities.
1. A morphism $h\colon[m]\oplus[n]\to[k]$ is determined by $h\circ\lambda$ and $h\circ\rho$. For morphisms $a\colon[m]\to[k]$ and $b\colon[n]\to[k]$ there is a morphism $h$ with $h\circ\lambda=a$ and $h\circ\rho=b$ if and only if $a(s)\leq b(t)$ for all $s\in[m]$ and $t\in[n]$.
1. For every morphism $h\colon[k]\to[m]\oplus[n]$ there are exactly one pair $(i,j)$ with $i,j\geq-1$ and $i+j+1=k$, and exactly one pair of morphisms $f\colon[i]\to[m]$ and $g\colon[j]\to[n]$, with $h=f\oplus g$.

:::

:::{prf:proof}
Every element of $[m]\oplus[n]$ belongs to the image of exactly one of the injective maps $\lambda$ and $\rho$, and every value of $\lambda$ is smaller than every value of $\rho$. This gives (2), since a map $h$ with the given restrictions exists as a map of sets, and it is monotone if and only if the condition holds. It also shows that $f\oplus g$ is a well-defined monotone map.

(1) The compatibility with identities and composition follows from the uniqueness in (2). Both $([m]\oplus[n])\oplus[k]$ and $[m]\oplus([n]\oplus[k])$ are equal to $[m+n+k+2]$. In both cases the elements of $[m]$, $[n]$, and $[k]$ correspond to $t$, $m+1+t$, and $m+n+2+t$. So $(f\oplus g)\oplus h$ and $f\oplus(g\oplus h)$ are equal. The assertion on the unit is clear, and the conditions for the associativity and unit isomorphisms hold for identities.

(3) Let $i+1$ be the number of the elements $t\in[k]$ with $h(t)\leq m$. Since $h$ is monotone, these are the elements $0,\dots,i$. If $h=f\oplus g$ with $f$ defined on $[i']$, then the elements $0,\dots,i'$ are those with values at most $m$. So $i'=i$ and $j=k-i-1$, and $f$ and $g$ are determined by $\lambda\circ f=h\circ\lambda$ and $\rho\circ g=h\circ\rho$. Conversely these equations define monotone maps $f$ and $g$ with $h=f\oplus g$.
:::

## Colimits of simplicial objects

:::{prf:proposition} Colimit of a simplicial object
:label: prop-colimit-of-a-simplicial-object

For $N\geq0$ let $\Delta_{\leq N}$ be the full subcategory of $\Delta$ with the objects $[0],\dots,[N]$.

1. For $N\geq1$ the inclusions $\Delta_{\leq N}\to\Delta$ and $\Delta_{\leq N}\to\Delta_{\leq M}$ for $M\geq N$ are initial functors. The inclusion $\Delta_{\mathrm{inj}}\to\Delta$ is also initial.
1. Let $X$ be a simplicial object of a category $\mathcal C$. A morphism $\varepsilon\colon X_0\to C$ is a coequaliser of $d_0,d_1\colon X_1\to X_0$ if and only if it is an augmentation of $X$ for which the morphisms $\varepsilon_n=\varepsilon\alpha^*\colon X_n\to C$, with $\alpha\colon[0]\to[n]$, are a colimit of the diagram $X\colon\Delta^{\mathrm{op}}\to\mathcal C$. So $X$ has a colimit if and only if this coequaliser exists.

:::

:::{prf:proof}
(1) Let $\mathcal B$ be one of the categories $\Delta_{\leq N}$ and $\Delta_{\mathrm{inj}}$, and let $n\geq0$. We have to show that the category of the pairs $([k],\theta)$ with an object $[k]$ of $\mathcal B$ and a monotone map $\theta\colon[k]\to[n]$ is connected. Its morphisms $([k],\theta)\to([l],\eta)$ are the morphisms $\beta\colon[k]\to[l]$ of $\mathcal B$ with $\eta\circ\beta=\theta$. For $a\in[n]$ let $\bar a\colon[0]\to[n]$ be the map with the value $a$. For $\theta\colon[k]\to[n]$ the map $[0]\to[k]$ with the value $0$ is a morphism from $([0],\overline{\theta(0)})$ to $([k],\theta)$. For $a<b$ the map $\theta\colon[1]\to[n]$ with the values $a$ and $b$ has morphisms from $([0],\bar a)$ and from $([0],\bar b)$. All these morphisms are injective, and they are in $\mathcal B$ because $N\geq1$. So the category is connected. It is not empty, because it contains $([0],\bar0)$. The same argument applies to $\Delta_{\leq N}\to\Delta_{\leq M}$.

(2) By {prf:ref}`prop-augmented-objects-as-functors` the augmentations $\varepsilon\colon X_0\to C$ of $X$ correspond to the cocones of the diagram $X$ with the vertex $C$: a cocone $(\varepsilon_n)$ and the object $C$ are an extension of $X$ to a functor on $\Delta_+^{\mathrm{op}}$. The cocone is given by $\varepsilon_n=\varepsilon\alpha^*$. On the other hand, the augmentations $\varepsilon$ are the morphisms with $\varepsilon d_0=\varepsilon d_1$. So the universal property of the colimit is the universal property of the coequaliser.
:::

For a simplicial set $X$ the coequaliser of $d_0,d_1\colon X_1\to X_0$ is the set $\pi_0(X)$ of the connected components, by {prf:ref}`prop-simplicial-connected-components`(1).

% history

Weibel reports that a semi-simplicial complex in the paper of Eilenberg and Zilber from 1950 has
only faces, and that the word complete was used for the complexes with degeneracies (Section 8 of
{cite}`EilenbergZilber1950`). Since 1954 this word was often omitted, so that semi-simplicial had
the meaning that simplicial has now. Weibel returned to the original meaning of the word
semi-simplicial (Historical Remark 8.1.10 of {cite}`Weibel1994`). Fritsch and Piccinini use the
name presimplicial set for a semisimplicial set. They also state that a simplicial set arises from
a presimplicial set if and only if it is braced (Section 4.4 of {cite}`FritschPiccinini1990`). The
name braced is used in Lurie's text (Section 3.3.1 of {cite}`Kerodon`).

Gabriel and Zisman deduced the presentation of the simplex category from the normal form of its
maps (Section II.2.2 of {cite}`GabrielZisman1967`). Joyal used the ordinal sum on the augmented
simplex category to define the join of simplicial sets (Section 3.2 of {cite}`Joyal2008`).
Cisinski (Section 3.4 of {cite}`Cisinski2019`) and Riehl and Verity (Section D.2 of
{cite}`RiehlVerity2022`) describe this monoidal structure and the join in the same way. Riehl
treats augmented simplicial objects as functors on the augmented simplex category, and the colimit
of a simplicial object as the coequaliser of the two faces $X_1\to X_0$ (Section 4.5 and Example
8.3.8 of {cite}`Riehl2014`).

% formalisation-note

In Mathlib, the category that is presented by cofaces, codegeneracies, and the simplicial identities is defined in the folder `GeneratorsRelations` of `AlgebraicTopology/SimplexCategory`, by Robin Carlier, with the factorisation of its morphisms and with normal forms for the composites of codegeneracies. That the functor from it to the simplex category is an equivalence is announced there, and it is not proved at the commit used here. The augmented simplex category and the ordinal sum are in the folder `Augmented` of `SimplexCategory`, also by Robin Carlier. The category $\Delta_{\mathrm{inj}}$ is in `SemiSimplexCategory.lean` and the maps to $[1]$ are in `ToMkOne.lean`, both by Joël Riou, and the inclusions of the truncated simplex categories are in `Truncated.lean`, by Jakob von Raumer.
