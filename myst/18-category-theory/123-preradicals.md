(sec-preradicals)=
# Preradicals and radicals

A preradical is a subfunctor of the identity functor of an abelian category. So it selects a subobject of every object, and every morphism is compatible with the selection. Examples are the torsion subgroup of an abelian group, the multiples of a fixed integer, and the socle of a module. Preradicals can be composed and extended by each other, and these operations describe idempotent preradicals and radicals.

This page contains the following statements.

* {prf:ref}`def-preradical` and {prf:ref}`prop-properties-of-preradicals` introduce preradicals, idempotent preradicals, and radicals.
* {prf:ref}`prop-duality-of-preradicals` is the duality that exchanges idempotent preradicals and radicals.
* {prf:ref}`def-product-and-colon-of-preradicals` and {prf:ref}`thm-product-and-colon-of-preradicals` treat the product and the colon of two preradicals.
* {prf:ref}`thm-idempotent-preradicals-and-classes` describes idempotent preradicals by classes of objects, and {prf:ref}`cor-idempotent-core-and-radical-closure` constructs the largest idempotent preradical below a preradical and the smallest radical above it.
* {prf:ref}`thm-left-exact-preradicals` characterises left exact preradicals.
* {prf:ref}`ex-preradicals` contains examples.

Throughout, $\mathcal A$ is an abelian category ({prf:ref}`def-abelian-category`). The notation for subobjects is that of [](#sec-exact-colimits). For a morphism $f\colon X\to Y$ and a subobject $U$ of $X$ let $f(U)$ be the image of $U$ in $Y$.

## Preradicals

:::{prf:definition} Preradicals and radicals
:label: def-preradical

A *preradical* of $\mathcal A$ assigns to every object $X$ a subobject $r(X)$ of $X$ such that $f(r(X))\le r(Y)$ for every morphism $f\colon X\to Y$. So $r$ is a functor $\mathcal A\to\mathcal A$, and the inclusions $r(X)\to X$ form a natural transformation from $r$ to the identity functor. For preradicals $r$ and $s$ we write $r\le s$ if $r(X)\le s(X)$ for every object $X$.

The preradical $r$ is *idempotent* if $r(r(X))=r(X)$ for every object $X$. It is a *radical* if $r(X/r(X))=0$ for every object $X$. Let

$$
\mathcal T_r=\{X\mid r(X)=X\}\qquad\text{and}\qquad\mathcal F_r=\{X\mid r(X)=0\}.
$$

:::

:::{prf:proposition} Properties of preradicals
:label: prop-properties-of-preradicals

Let $r$ be a preradical of $\mathcal A$.

1. The functor $r$ is additive and preserves monomorphisms. If $\mathcal A$ satisfies AB 5), then $r$ preserves small coproducts.
1. If $X\in\mathcal T_r$ and $Y\in\mathcal F_r$, then every morphism $X\to Y$ is zero. The class $\mathcal T_r$ is closed under quotient objects and under all coproducts that exist in $\mathcal A$. The class $\mathcal F_r$ is closed under subobjects and under all products that exist in $\mathcal A$.
1. If $r$ is idempotent and $r(X)\le U\le X$, then $r(U)=r(X)$. In this case $\mathcal F_r$ is closed under extensions.
1. If $r$ is a radical and $U\le r(X)$, then $r(X/U)=r(X)/U$. In this case $\mathcal T_r$ is closed under extensions.

:::

:::{prf:proof}
(1) The functor $r$ is given by the restriction of morphisms, and so it is additive. If $f\colon X\to Y$ is a monomorphism, then so is its restriction to $r(X)$. Let $X$ be the coproduct of a family $(X_i)$, with the inclusions $\iota_i$ and the projections $p_i$. We have $\iota_i(r(X_i))\le r(X)$ and $p_i(r(X))\le r(X_i)$. So the sum $S$ of the subobjects $\iota_i(r(X_i))$ satisfies $S\le r(X)$. For a finite set $F$ of indices let $X_F$ be the sum of the subobjects $\iota_i(X_i)$ with $i\in F$. The identity of $X_F$ is $\sum_{i\in F}\iota_ip_i$, and so $r(X)\cap X_F\le S$. By AB 5) the object $r(X)$ is the union of the subobjects $r(X)\cap X_F$, and so $r(X)\le S$. The coproduct of the monomorphisms $r(X_i)\to X_i$ is a monomorphism by {prf:ref}`thm-ab5-implies-ab4`(1), and its image is $S=r(X)$. So $\coprod_ir(X_i)\to r(X)$ is an isomorphism.

(2) If $r(X)=X$ and $r(Y)=0$, then $f(X)=f(r(X))\le r(Y)=0$. Let $r(X)=X$, and let $p\colon X\to X''$ be an epimorphism. Then $X''=p(r(X))\le r(X'')$. If $r(X_i)=X_i$ for all $i$ and $X$ is a coproduct of the family, then all morphisms $X_i\to X$ factor through $r(X)$. So the identity of $X$ factors through $r(X)$, and $r(X)=X$. The statements on $\mathcal F_r$ are dual, or follow in the same way.

(3) We have $r(X)=r(r(X))\le r(U)\le r(X)$. Let $0\to X'\to X\to X''\to0$ be exact with $X',X''\in\mathcal F_r$. The image of $r(X)$ in $X''$ is contained in $r(X'')=0$. So $r(X)\le X'$, and $r(X)=r(r(X))\le r(X')=0$.

(4) The projection $X\to X/U$ gives $r(X)/U\le r(X/U)$. The projection $X/U\to X/r(X)$ maps $r(X/U)$ into $r(X/r(X))=0$, and so $r(X/U)\le r(X)/U$. Let $0\to X'\to X\to X''\to0$ be exact with $X',X''\in\mathcal T_r$. Then $X'\le r(X)$, and $X/r(X)$ is a quotient object of $X''$. By (2) it belongs to $\mathcal T_r$. It also belongs to $\mathcal F_r$, and so it is zero.
:::

:::{prf:proposition} Duality of preradicals
:label: prop-duality-of-preradicals

Let $r$ be a preradical of $\mathcal A$. For an object $X$ let $r^\circ(X)$ be the quotient object $X/r(X)$, considered as a subobject of $X$ in $\mathcal A^{\mathrm{op}}$. Then $r^\circ$ is a preradical of $\mathcal A^{\mathrm{op}}$, and $r^{\circ\circ}=r$. We have $r\le s$ if and only if $s^\circ\le r^\circ$. The preradical $r$ is idempotent if and only if $r^\circ$ is a radical, and $r$ is a radical if and only if $r^\circ$ is idempotent. Moreover, $\mathcal T_{r^\circ}=\mathcal F_r$ and $\mathcal F_{r^\circ}=\mathcal T_r$.
:::

:::{prf:proof}
A morphism $f\colon X\to Y$ of $\mathcal A$ induces a morphism $X/r(X)\to Y/r(Y)$, because $f(r(X))\le r(Y)$. So $r^\circ$ is a preradical of $\mathcal A^{\mathrm{op}}$. In $\mathcal A^{\mathrm{op}}$ the quotient of $X$ by $r^\circ(X)$ is $r(X)$, which gives $r^{\circ\circ}=r$. The quotient $r^\circ(r(X))$ of $r(X)$ is $r(X)/r(r(X))$. It is zero for all $X$ if and only if $r$ is idempotent, and by definition it is zero for all $X$ if and only if $r^\circ$ is a radical. The statement for radicals $r$ follows by the application of this one to $r^\circ$. The other statements are clear from the definition.
:::

## Products and colons

:::{prf:definition} Product and colon
:label: def-product-and-colon-of-preradicals

Let $r$ and $s$ be preradicals of $\mathcal A$. The *product* $rs$ is the preradical with $(rs)(X)=r(s(X))$. The *colon* $(r:s)$ is the preradical for which $(r:s)(X)$ is the subobject of $X$ that contains $r(X)$ and satisfies

$$
(r:s)(X)/r(X)=s(X/r(X)).
$$

:::

So $(r:s)(X)$ is the inverse image of $s(X/r(X))$ under the projection $X\to X/r(X)$. A morphism $f\colon X\to Y$ induces a morphism $X/r(X)\to Y/r(Y)$, which maps $s(X/r(X))$ into $s(Y/r(Y))$. This shows that $(r:s)$ is a preradical.

:::{prf:theorem} Properties of the product and the colon
:label: thm-product-and-colon-of-preradicals

Let $r$, $s$, and $t$ be preradicals of $\mathcal A$.

1. We have $rs\le r$, $rs\le s$, $r\le(r:s)$, and $s\le(r:s)$.
1. We have $(r:s)=r$ if and only if $s(X/r(X))=0$ for every object $X$. In particular, $r$ is a radical if and only if $(r:r)=r$, and $r$ is idempotent if and only if $rr=r$.
1. We have $(rs)^\circ=(s^\circ:r^\circ)$ and $(r:s)^\circ=s^\circ r^\circ$.
1. We have $(rs)t=r(st)$ and $((r:s):t)=(r:(s:t))$.
1. If $r$ and $s$ are idempotent, then so is $(r:s)$. If $r$ and $s$ are radicals, then so is $rs$.

:::

:::{prf:proof}
(1) The object $r(s(X))$ is contained in $s(X)$, and it is contained in $r(X)$ because $s(X)$ is a subobject of $X$. The projection $X\to X/r(X)$ maps $s(X)$ into $s(X/r(X))$, and so $s(X)\le(r:s)(X)$. The inequality $r\le(r:s)$ holds by definition.

(2) This follows from the definitions.

(3) In $\mathcal A^{\mathrm{op}}$ the object $(s^\circ:r^\circ)(X)$ is the quotient object of $X$ in $\mathcal A$ that has the quotient $s^\circ(X)=X/s(X)$, with the kernel $r^\circ(s(X))=s(X)/r(s(X))$ of the projection. This is $X/r(s(X))$, which is $(rs)^\circ(X)$. The second equation follows from the first one for $\mathcal A^{\mathrm{op}}$, since $r^{\circ\circ}=r$.

(4) The first equation is clear, and the second one follows from the first one for $\mathcal A^{\mathrm{op}}$ and (3).

(5) Let $r$ and $s$ be idempotent, and let $Y=(r:s)(X)$. By {prf:ref}`prop-properties-of-preradicals`(3) $r(Y)=r(X)$. So

$$
(r:s)(Y)/r(X)=s(Y/r(X))=s\bigl(s(X/r(X))\bigr)=s(X/r(X))=Y/r(X),
$$

and $(r:s)(Y)=Y$. The second statement follows by duality with (3) and {prf:ref}`prop-duality-of-preradicals`.
:::

## Preradicals and classes of objects

:::{prf:theorem} Idempotent preradicals and classes of objects
:label: thm-idempotent-preradicals-and-classes

Let $\mathcal A$ be a well-powered abelian category with small coproducts.

1. The map $r\mapsto\mathcal T_r$ is a bijection from the idempotent preradicals of $\mathcal A$ to the classes of objects that are closed under quotient objects and small coproducts. For such a class $\mathcal T$, the corresponding preradical assigns to $X$ the sum of all subobjects of $X$ that belong to $\mathcal T$.
1. An idempotent preradical $r$ is a radical if and only if $\mathcal T_r$ is closed under extensions.

:::

:::{prf:proof}
(1) The class $\mathcal T_r$ has the stated properties by {prf:ref}`prop-properties-of-preradicals`(2). Let $\mathcal T$ be a class that is closed under quotient objects and small coproducts, and let $r(X)$ be the sum of the subobjects of $X$ that belong to $\mathcal T$. It exists because $\mathcal A$ is well-powered. It is a quotient of a coproduct of objects of $\mathcal T$, and so it is the largest subobject of $X$ in $\mathcal T$. For a morphism $f\colon X\to Y$ the image $f(r(X))$ belongs to $\mathcal T$, and so it is contained in $r(Y)$. Hence $r$ is a preradical, it is idempotent, and $\mathcal T_r=\mathcal T$. Conversely, let $s$ be an idempotent preradical with $\mathcal T_s=\mathcal T$. The object $s(X)$ belongs to $\mathcal T$, and every subobject $U$ of $X$ in $\mathcal T$ satisfies $U=s(U)\le s(X)$. So $s(X)=r(X)$.

(2) If $r$ is a radical, then $\mathcal T_r$ is closed under extensions by {prf:ref}`prop-properties-of-preradicals`(4). Conversely, let $\mathcal T_r$ be closed under extensions, and let $V$ be the subobject of $X$ with $V/r(X)=r(X/r(X))$. Then $r(X)$ and $V/r(X)$ belong to $\mathcal T_r$, and so does $V$. Hence $V\le r(X)$ and $r(X/r(X))=0$.
:::

By {prf:ref}`prop-duality-of-preradicals` there is a dual statement. If $\mathcal A$ has small products and the quotient objects of every object form a set, then $r\mapsto\mathcal F_r$ is a bijection from the radicals of $\mathcal A$ to the classes of objects that are closed under subobjects and small products.

:::{prf:corollary} Largest idempotent preradical and smallest radical
:label: cor-idempotent-core-and-radical-closure

Let $\mathcal A$ be a well-powered abelian category with small coproducts and small products, and let $r$ be a preradical of $\mathcal A$. Among the idempotent preradicals $s\le r$ there is a largest one $\hat r$, and among the radicals $s\ge r$ there is a smallest one $\bar r$. They satisfy $\mathcal T_{\hat r}=\mathcal T_r$ and $\mathcal F_{\bar r}=\mathcal F_r$.
:::

:::{prf:proof}
Let $\hat r$ be the idempotent preradical that belongs to the class $\mathcal T_r$. Then $\hat r(X)$ is an object of $\mathcal T_r$, and so $\hat r(X)=r(\hat r(X))\le r(X)$. If $s\le r$ is idempotent, then $s(X)=s(s(X))\le r(s(X))\le s(X)$. So $s(X)$ belongs to $\mathcal T_r$, and $s(X)\le\hat r(X)$. The statement on radicals follows by duality, because the quotient objects of an object correspond to its subobjects ({prf:ref}`thm-subobjects-and-quotient-objects`).
:::

:::{prf:theorem} Left exact preradicals
:label: thm-left-exact-preradicals

For a preradical $r$ of $\mathcal A$ the following conditions are equivalent.

1. The functor $r$ is left exact.
1. For every object $X$ and every subobject $U$ of $X$ we have $r(U)=U\cap r(X)$.
1. The preradical $r$ is idempotent, and the class $\mathcal T_r$ is closed under subobjects.

:::

:::{prf:proof}
(1) implies (2). The subobject $r(U)$ is the kernel of the morphism $r(X)\to r(X/U)$, and this kernel is $U\cap r(X)$.

(2) implies (1). Let $U$ be the kernel of $f\colon X\to Y$. The kernel of $r(f)\colon r(X)\to r(Y)$ is $U\cap r(X)=r(U)$.

(2) implies (3). For $U=r(X)$ we obtain $r(r(X))=r(X)$. If $r(X)=X$, then $r(U)=U$ for every subobject $U$ of $X$.

(3) implies (2). The object $U\cap r(X)$ is a subobject of $r(X)\in\mathcal T_r$. So it belongs to $\mathcal T_r$, and $U\cap r(X)=r(U\cap r(X))\le r(U)$. The other inclusion holds for every preradical.
:::

:::{prf:example} Preradicals of modules
:label: ex-preradicals

1. For an abelian group $X$ let $t(X)$ be the subgroup of the elements of finite order. This is an idempotent radical, and it is left exact.
1. Let $n\ge2$ be an integer. The multiples $nX$ of the elements of an abelian group $X$ form a radical $m_n$, since $n(X/nX)=0$. It is not idempotent, because $n(n\mathbb Z)\neq n\mathbb Z$. The largest idempotent preradical below $m_n$ assigns to $X$ the largest subgroup $D$ with $nD=D$.
1. The subgroup $X[n]=\{x\in X\mid nx=0\}$ defines an idempotent and left exact preradical. It is not a radical. For $X=\mathbb Z/n^2$ we have $X[n]=nX$, and $X/nX\cong\mathbb Z/n$ is equal to its own subgroup of elements annihilated by $n$. The colon of this preradical with itself is $X\mapsto X[n^2]$.
1. The sum of the simple submodules of a module is its *socle*. It is an idempotent and left exact preradical of the category of modules over a ring. The intersection of the maximal submodules of a module, or the module itself if it has no maximal submodule, defines a radical, which gives the Jacobson radical for the ring as a module over itself. It is not idempotent for modules over $\mathbb Z/4$.

:::

% history

The paper by Fernández-Alonso, Magaña, Sandoval-Miranda, and Santiago-Vargas extends the operations on preradicals of module categories to arbitrary abelian categories. It treats the product, the colon under the name of coproduct, and the duality of {prf:ref}`prop-duality-of-preradicals` (Section 3 of {cite}`FernandezAlonsoMaganaSandovalMirandaSantiagoVargas2025`). It also shows that a join of idempotent preradicals is idempotent, and that a meet of radicals is a radical (Propositions 7.8 and 7.12 of {cite}`FernandezAlonsoMaganaSandovalMirandaSantiagoVargas2025`).

% formalisation-note

In Mathlib, preradicals are in the directory `Mathlib/CategoryTheory/Abelian/Preradical`, by Blake Farman, with references to the lecture notes and the book of Stenström on rings of quotients. A preradical is defined there as a monomorphism in the category of endofunctors with the identity functor as its target. The links cover the definitions, the colon, and the characterisation of radicals by the colon. They do not cover the product, the duality, the correspondence with classes of objects, and left exact preradicals.
