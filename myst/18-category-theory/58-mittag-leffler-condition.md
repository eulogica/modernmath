(sec-mittag-leffler-condition)=
# Mittag-Leffler condition

An inverse system of sets satisfies the Mittag-Leffler condition if, at every index, the images of the later sets become constant. For example, every inverse system of finite sets satisfies the condition, because a decreasing sequence of finite sets becomes constant.

The inverse limit of a system of nonempty sets can be empty. By {prf:ref}`thm-mittag-leffler-countable` this does not happen for countable systems that satisfy the condition, and by {prf:ref}`thm-cofiltered-finite-nonempty` it does not happen for systems of finite sets of any size. For countable systems of abelian groups the condition
gives exact sequences of limits.

This page contains the following statements.

* {prf:ref}`def-eventual-range` describes the eventual ranges of an inverse system.
* {prf:ref}`prop-eventual-range` shows that the eventual ranges have the same limit as the system.
* {prf:ref}`thm-cofiltered-finite-nonempty` describes limits of finite sets.
* {prf:ref}`def-mittag-leffler` describes the Mittag-Leffler condition.
* {prf:ref}`prop-mittag-leffler-characterisation` gives equivalent forms of the condition.
* {prf:ref}`prop-mittag-leffler-sufficient` gives sufficient conditions.
* {prf:ref}`prop-mittag-leffler-eventual-subsystem` describes the eventual ranges under the condition.
* {prf:ref}`thm-mittag-leffler-countable` describes limits of countable systems.
* {prf:ref}`thm-mittag-leffler-exact` describes limits of exact sequences of abelian groups.
* {prf:ref}`prop-eventually-bijective` describes systems of finite sets with a finite limit.
* {prf:ref}`ex-mittag-leffler` describes some inverse systems, among them two with an empty limit.

In what follows, $\mathcal J$ is a small cofiltered category, that is, $\mathcal J^{\mathrm{op}}$ is filtered ({prf:ref}`def-filtered`), and an *inverse system of sets* indexed by $\mathcal J$ is a functor $F\colon\mathcal J\to\mathbf{Set}$. An inverse system indexed by a directed set $I$ is the special case $\mathcal J=I^{\mathrm{op}}$,
in which there is one map $F(i)\to F(j)$ for $j\leq i$. The limit of $F$ is the set of the families $(x_j)_j$ with $x_j\in F(j)$ and $F(f)(x_i)=x_j$ for every $f\colon i\to j$ ({prf:ref}`ex-limits`).

:::{prf:definition} Eventual range
:label: def-eventual-range

Let $F\colon\mathcal J\to\mathbf{Set}$ be an inverse system. The *eventual range* of $F$ at an object $j$ is the subset

$$
F'(j)=\bigcap_{f\colon i\to j}F(f)\bigl(F(i)\bigr)
$$

of $F(j)$, where the intersection is over all morphisms of $\mathcal J$ with codomain $j$. Its elements are also called *universal images*.
:::

:::{prf:proposition} Limit of the eventual ranges
:label: prop-eventual-range

Let $F\colon\mathcal J\to\mathbf{Set}$ be an inverse system. For every morphism $g\colon j\to k$ the map $F(g)$ sends $F'(j)$ to $F'(k)$. So the eventual ranges form an inverse system $F'$, and $\lim F'=\lim F$.
:::

:::{prf:proof}
Let $x\in F'(j)$, and let $h\colon i\to k$ be a morphism. By {prf:ref}`prop-filtered-characterisations` for $\mathcal J^{\mathrm{op}}$ there are an object $l$ and morphisms $a\colon l\to j$ and $b\colon l\to i$ with $ga=hb$. As $x$ is in the image of $F(a)$, there is $y\in F(l)$ with $x=F(a)(y)$, and

$$
F(g)(x)=F(ga)(y)=F(h)\bigl(F(b)(y)\bigr).
$$

So $F(g)(x)$ is in the image of $F(h)$ for every $h$, and it lies in $F'(k)$. If $(x_j)_j$ is an element of $\lim F$, then $x_j=F(f)(x_i)$ for every $f\colon i\to j$, and so $x_j\in F'(j)$.
:::

:::{prf:theorem} Inverse limits of finite sets
:label: thm-cofiltered-finite-nonempty

Let $F\colon\mathcal J\to\mathbf{Set}$ be an inverse system of finite sets.

1. If all the sets $F(j)$ are nonempty, then $\lim F$ is nonempty.
1. For every object $j$ the image of the projection $\lim F\to F(j)$ is the eventual range $F'(j)$. In particular, if the maps $F(f)$ are surjective, then the projections $\lim F\to F(j)$ are surjective.

:::

:::{prf:proof}
(1) Give each $F(j)$ the discrete topology. The product $X=\prod_jF(j)$ is compact by Tychonoff's theorem, {prf:ref}`thm-tychonoff`. For a finite set $M$ of morphisms of $\mathcal J$ let $X_M$ be the set of the families $(x_j)_j\in X$ with $F(f)(x_i)=x_j$ for every $f\colon i\to j$ in $M$. This is a closed subset of $X$. It is nonempty: by
{prf:ref}`prop-filtered-characterisations` for $\mathcal J^{\mathrm{op}}$ there are an object $c$ and morphisms $t_i\colon c\to i$, for the domains and codomains $i$ of the elements of $M$, such that $ft_i=t_j$ for every $f\colon i\to j$ in $M$. Let $y\in F(c)$, put $x_i=F(t_i)(y)$ for these $i$, and choose the other components arbitrarily. Then
$(x_j)_j\in X_M$. As $X_M\cap X_N=X_{M\cup N}$, any finite number of the sets $X_M$ have a common point. Since $X$ is compact, all of them have a common point. It is an element of $\lim F$.

(2) The image is contained in $F'(j)$ by {prf:ref}`prop-eventual-range`. Let $x\in F'(j)$. For an object $(i,f)$ of the slice category $\mathcal J/j$, with $f\colon i\to j$, let $G(i,f)$ be the set of the $y\in F(i)$ with $F(f)(y)=x$. These sets are finite, and they are nonempty because $x\in F'(j)$. They form an inverse system indexed by $\mathcal J/j$, which is
cofiltered by {prf:ref}`prop-filtered-constructions` for $\mathcal J^{\mathrm{op}}$. By the first part it has an element $(y_{(i,f)})$ in its limit, and this is an element of the limit of the diagram $(i,f)\mapsto F(i)$ on $\mathcal J/j$. By the same proposition the forgetful functor $\mathcal J/j\to\mathcal J$ is initial, so by {prf:ref}`thm-final-functor-colimits` there is an element $(x_i)_i$ of $\lim F$ with $x_i=y_{(i,f)}$ for all $(i,f)$. Then
$x_j=y_{(j,1)}=x$.

If the maps $F(f)$ are surjective, then $F'(j)=F(j)$ for all $j$.
:::

:::{prf:definition} Mittag-Leffler condition
:label: def-mittag-leffler

An inverse system $F\colon\mathcal J\to\mathbf{Set}$ satisfies the *Mittag-Leffler condition* if for every object $j$ there is a morphism $f\colon i\to j$ such that

$$
F(f)\bigl(F(i)\bigr)\subseteq F(g)\bigl(F(k)\bigr)\qquad\text{for every morphism }g\colon k\to j .
$$

An inverse system of groups or of modules satisfies the condition if the underlying inverse system of sets does.
:::

:::{prf:proposition} Forms of the Mittag-Leffler condition
:label: prop-mittag-leffler-characterisation

For an inverse system $F\colon\mathcal J\to\mathbf{Set}$ the following conditions are equivalent.

1. The system $F$ satisfies the Mittag-Leffler condition.
1. For every object $j$ there is a morphism $f\colon i\to j$ with $F(f)(F(i))=F'(j)$.
1. For every object $j$ there is a morphism $f\colon i\to j$ such that $F(fg)(F(k))=F(f)(F(i))$ for every morphism $g\colon k\to i$.

:::

:::{prf:proof}
The set $F'(j)$ is the intersection of the images of all the maps $F(g)$ with $g\colon k\to j$. So the image of $F(f)$ is contained in all of them if and only if it is equal to $F'(j)$. This shows that the first two conditions are equivalent. They imply the third for the same $f$, because the image of $F(fg)$ contains $F'(j)$ and is contained in the image of $F(f)$.

Assume the third condition for $f\colon i\to j$, and let $h\colon k\to j$ be a morphism. There are morphisms $a\colon l\to i$ and $b\colon l\to k$ with $fa=hb$. Then
$F(f)(F(i))=F(fa)(F(l))=F(hb)(F(l))\subseteq F(h)(F(k))$.
:::

:::{prf:proposition} Sufficient conditions
:label: prop-mittag-leffler-sufficient

Let $F\colon\mathcal J\to\mathbf{Set}$ be an inverse system. Each of the following properties implies the Mittag-Leffler condition.

1. All the maps $F(f)$ are surjective.
1. For every object $j$ there is a morphism $f\colon i\to j$ such that the image of $F(f)$ is finite. This holds if all the sets $F(j)$ are finite.
1. The system $F$ is a system of finite-dimensional vector spaces and linear maps, or more generally a system of modules over a ring and homomorphisms such that every nonempty set of submodules of each module $F(j)$ has a minimal element.

:::

:::{prf:proof}
The first property is clear, with $f=1_j$. For the other two, consider for a given $j$ the images of the maps $F(f)$ for all $f\colon i\to j$. In the second case choose $f$ such that the image is finite and has the least possible number of elements. In the third case choose $f$ such that the image is minimal among these submodules. In both cases the image of
$F(fg)$, which is contained in the image of $F(f)$, is equal to it for every $g\colon k\to i$. So the third condition of {prf:ref}`prop-mittag-leffler-characterisation` holds.
:::

:::{prf:proposition} Eventual ranges under the Mittag-Leffler condition
:label: prop-mittag-leffler-eventual-subsystem

Let $F\colon\mathcal J\to\mathbf{Set}$ be an inverse system that satisfies the Mittag-Leffler condition. For every morphism $g\colon i\to j$ the map $F'(i)\to F'(j)$ given by $F(g)$ is surjective. If all the sets $F(j)$ are nonempty, then so are the sets $F'(j)$.
:::

:::{prf:proof}
By {prf:ref}`prop-mittag-leffler-characterisation` there is a morphism $f\colon k\to i$ such that the image of $F(f)$ is $F'(i)$. So $F'(i)$ is nonempty if $F(k)$ is. Let $y\in F'(j)$. Since $y$ is in the image of $F(gf)$, there is $z\in F(k)$ with $y=F(g)(F(f)(z))$, and $F(f)(z)\in F'(i)$.
:::

:::{prf:theorem} Limits of countable systems
:label: thm-mittag-leffler-countable

Suppose that $\mathcal J$ has countably many morphisms, and let $F\colon\mathcal J\to\mathbf{Set}$ be an inverse system that satisfies the Mittag-Leffler condition. For every object $j$ the image of the projection $\lim F\to F(j)$ is the eventual range $F'(j)$. In particular, if all the sets $F(j)$ are nonempty, then $\lim F$ is nonempty.
:::

:::{prf:proof}
The image is contained in $F'(j)$ by {prf:ref}`prop-eventual-range`. By {prf:ref}`prop-filtered-countable-sequence` for $\mathcal J^{\mathrm{op}}$ there is a sequence $\cdots\to k_1\to k_0$ in $\mathcal J$ that defines an initial functor $\omega^{\mathrm{op}}\to\mathcal J$. By
{prf:ref}`thm-final-functor-colimits`, restriction is a bijection from $\lim F'$ to $\lim_nF'(k_n)$, and $\lim F'=\lim F$ by {prf:ref}`prop-eventual-range`.

Let $x\in F'(j)$. As the functor is initial, there is a morphism $g\colon k_n\to j$ for some $n$. The maps between the sets $F'(i)$ are surjective by {prf:ref}`prop-mittag-leffler-eventual-subsystem`. So there is $x_n\in F'(k_n)$ with $F(g)(x_n)=x$, and one can choose, one after the other, elements $x_m\in F'(k_m)$ for $m>n$ such that $x_{m+1}$ has the image $x_m$ for all $m\geq n$. Let $x_m$ be the image
of $x_n$ for $m<n$. The sequence $(x_m)_m$ is an element of $\lim_nF'(k_n)$. The corresponding element of $\lim F$ has the component $x_n$ at $k_n$, and therefore the component $F(g)(x_n)=x$ at $j$.

If all the sets $F(j)$ are nonempty, then so are the sets $F'(j)$, by {prf:ref}`prop-mittag-leffler-eventual-subsystem`. The category $\mathcal J$ has an object, so $\lim F$ is nonempty.
:::

:::{prf:theorem} Limits of exact sequences
:label: thm-mittag-leffler-exact

Suppose that $\mathcal J$ has countably many morphisms. Let $A$, $B$, and $C$ be inverse systems of abelian groups indexed by $\mathcal J$, with natural homomorphisms such that the sequence

$$
0\to A(j)\xrightarrow{\;u_j\;}B(j)\xrightarrow{\;v_j\;}C(j)\to0
$$

is exact for every object $j$. If $A$ satisfies the Mittag-Leffler condition, then the sequence

$$
0\to\lim A\to\lim B\to\lim C\to0
$$

is exact.
:::

:::{prf:proof}
Regard $A(j)$ as a subgroup of $B(j)$. A family $(b_j)_j$ in $\lim B$ has image $0$ in $\lim C$ if and only if all $b_j$ lie in $A(j)$. So the sequence is exact except possibly at $\lim C$.

Let $(c_j)_j\in\lim C$, and let $E(j)=v_j^{-1}(c_j)$. These sets are nonempty, and they form an inverse system of sets with the restrictions of the maps $B(f)$. An element of $\lim E$ is an element of $\lim B$ with image $(c_j)_j$. By {prf:ref}`thm-mittag-leffler-countable` it suffices to show that $E$ satisfies the Mittag-Leffler condition.

For an object $j$ let $f\colon i\to j$ be such that the maps $A(fg)$ and $A(f)$ have the same image for every $g\colon k\to i$, as in {prf:ref}`prop-mittag-leffler-characterisation`. Let $g\colon k\to i$ and $e\in E(i)$. Choose $e'\in E(k)$. Then $e-B(g)(e')$ lies in $A(i)$, because both terms have the image $c_i$. So there is $a\in A(k)$ with $A(fg)(a)=A(f)(e-B(g)(e'))$, and
$e'+a\in E(k)$ satisfies

$$
B(fg)(e'+a)=B(fg)(e')+B(f)(e)-B(fg)(e')=B(f)(e).
$$

Hence $E(fg)$ and $E(f)$ have the same image, and $E$ satisfies the condition by {prf:ref}`prop-mittag-leffler-characterisation`.
:::

:::{prf:proposition} Systems of finite sets with a finite limit
:label: prop-eventually-bijective

Let $F\colon\mathcal J\to\mathbf{Set}$ be an inverse system.

1. If $j$ is an object such that $F(f)$ is injective for every $f\colon i\to j$, then the projection $\lim F\to F(j)$ is injective.
1. Suppose that the sets $F(j)$ are finite, that the maps $F(f)$ are surjective, and that $\lim F$ is finite. Then there is an object $j$ such that $F(f)$ is bijective for every $f\colon i\to j$, and for such a $j$ the projection $\lim F\to F(j)$ is bijective.

:::

:::{prf:proof}
(1) Let $x$ and $y$ be elements of $\lim F$ with $x_j=y_j$. For an object $k$ choose morphisms $f\colon i\to j$ and $g\colon i\to k$. Then $F(f)(x_i)=x_j=y_j=F(f)(y_i)$, so $x_i=y_i$ and $x_k=F(g)(x_i)=y_k$.

(2) By {prf:ref}`thm-cofiltered-finite-nonempty` the projections $\lim F\to F(j)$ are surjective, so no set $F(j)$ has more elements than $\lim F$. Choose $j$ such that $F(j)$ has the largest number of elements. If $f\colon i\to j$ is a morphism, then $F(f)$ is a surjective map from a set that has at most as many elements as $F(j)$, so it is bijective. By the first
part the projection to $F(j)$ is injective.
:::

:::{prf:example} Inverse systems and their limits
:label: ex-mittag-leffler

1. Let $F(n)=\{m\in\mathbb N:m\geq n\}$, with the inclusions $F(n+1)\to F(n)$. The limit is the intersection of these sets, which is empty. The system does not satisfy the Mittag-Leffler condition, because the images in $F(0)$ of the later sets never become constant.
1. The surjections $\mathbb Z/p^{n+1}\mathbb Z\to\mathbb Z/p^n\mathbb Z$ form an inverse system of finite sets. Its limit is the ring of $p$-adic integers, and all the projections from it are surjective.
1. {prf:ref}`thm-mittag-leffler-countable` fails for uncountable systems. Let $X$ be an uncountable set and $\mathcal J$ the set of its finite subsets, with one morphism $S\to T$ if $T\subseteq S$. Let $F(S)$ be the set of the injective maps $S\to\mathbb N$, and let $F(S)\to F(T)$ be the restriction of maps. These sets are nonempty, and the maps are
   surjective, because an injective map on a finite set $T$ extends to an injective map on $S$. So the system satisfies the Mittag-Leffler condition. An element of the limit would be an injective map $X\to\mathbb N$, so the limit is empty.
1. For sequences of finite nonempty sets, the first part of {prf:ref}`thm-cofiltered-finite-nonempty` is a special case of Kőnig's infinity lemma, {prf:ref}`cor-koenig-finite-sets`.
1. The condition in {prf:ref}`thm-mittag-leffler-exact` cannot be omitted. The subgroups $p^n\mathbb Z$ of $\mathbb Z$, with the inclusions, give the exact sequences $0\to p^n\mathbb Z\to\mathbb Z\to\mathbb Z/p^n\mathbb Z\to0$. The limits are $0$, $\mathbb Z$, and the $p$-adic integers, and the map $\mathbb Z\to\mathbb Z_p$ is not surjective.

:::

% history

Grothendieck formulated the condition in 1961, in the third chapter of the *Éléments de géométrie algébrique*, for inverse systems of objects of an abelian category with infinite products, and noted that it makes sense for sets ((13.1.2) and (13.1.3) of {cite}`EGAIII1`). There the eventual range is called the subobject of universal images. The same section gives the criterion for surjective
maps, the criterion for artinian objects, and {prf:ref}`thm-mittag-leffler-exact` for abelian groups and an ordered set of indices with a countable cofinal subset ((13.1.1), (13.1.2), and Proposition (13.2.2) of {cite}`EGAIII1`). For the statement that a system of nonempty sets that satisfies the condition has a nonempty limit the text
refers to a theorem of Bourbaki in general topology, and it remarks that the same argument applies to complete metric spaces and maps with dense images (Proposition (13.2.2) and Remarks (13.2.4) of {cite}`EGAIII1`).

The page follows the Stacks Project for the definition by the stabilisation of the images, for countable systems of sets, and for exact sequences (Tags 0595, 0596, 0597, and 0598 of {cite}`StacksProject`), with cofiltered categories in the place of directed sets. The nonemptiness of limits of finite nonempty sets is also there
(Tag 086J of {cite}`StacksProject`).

% formalisation-note

In Mathlib, the results on inverse systems of sets are in `Mathlib/CategoryTheory/CofilteredSystem.lean`, by Kyle Miller, Adam Topaz, Rémi Bottinelli, and Junyan Xu. The file proves that a cofiltered limit of finite nonempty sets is nonempty, defines the eventual range and the Mittag-Leffler condition, and compares the limits. The links do not cover
{prf:ref}`thm-mittag-leffler-countable`, {prf:ref}`thm-mittag-leffler-exact`, and {prf:ref}`ex-mittag-leffler`.
