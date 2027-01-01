---
description: "Spans in a category with pullbacks and profunctors between categories: the bicategories they form, their adjoints, and small categories as monads in the bicategory of spans."
---
(sec-spans-and-profunctors)=
# Spans and profunctors

A span from $x$ to $y$ is a pair of morphisms $x\leftarrow s\to y$, and spans are the $1$-morphisms of a bicategory in which composites are formed by pullbacks. For example, a span of finite sets, up to isomorphism, is a matrix of natural numbers, and the composition of spans is the multiplication of matrices.

Spans are a common generalisation of morphisms and relations. Every morphism of the given category becomes a span in two ways, and the two spans are adjoint to each other. The bicategory of profunctors has the same property for functors, and profunctors between sets are the same thing as spans. The bicategory of spans also describes categories in a new way: a monad in the bicategory of spans of sets is a small category.

This page contains the following statements.

* {prf:ref}`def-span` introduces spans and their composition, and {prf:ref}`thm-bicategory-of-spans` constructs the bicategory of spans.
* {prf:ref}`prop-morphisms-as-spans` compares morphisms with spans, and {prf:ref}`thm-spans-with-right-adjoint` characterises the spans that have a right adjoint.
* {prf:ref}`prop-pullback-preserving-functors-and-spans` describes the behaviour of spans under functors that preserve pullbacks.
* {prf:ref}`prop-categories-as-monads-in-spans` describes small categories as monads.
* {prf:ref}`thm-bicategory-of-profunctors` constructs the bicategory of profunctors, and {prf:ref}`prop-functors-as-profunctors` compares functors with profunctors.
* {prf:ref}`prop-spans-as-profunctors` compares spans of sets with profunctors.
* {prf:ref}`ex-spans-and-profunctors` contains matrices of natural numbers and sets with two group actions.

In what follows, the composite of a $1$-morphism $f$ followed by a $1$-morphism $g$ is written $gf$, as in {prf:ref}`def-bicategory`.

## Spans

:::{prf:definition} Span
:label: def-span

Let $\mathcal L$ and $\mathcal R$ be classes of morphisms of a category $\mathcal C$ that contain the identities and are closed under composition. Assume that any two morphisms $r\colon s\to y$ in $\mathcal R$ and $l\colon t\to y$ in $\mathcal L$ have a pullback, and that for each such pullback $s\times_yt$ the projection to $s$ is in $\mathcal L$ and the projection to $t$ is in $\mathcal R$.

A *span* from $x$ to $y$ is an object $s$, the *apex*, with a morphism $l\colon s\to x$ in $\mathcal L$ and a morphism $r\colon s\to y$ in $\mathcal R$. It is written $(l,s,r)$. A *morphism of spans* $(l,s,r)\to(l',s',r')$ is a morphism $\varphi\colon s\to s'$ with $l'\varphi=l$ and $r'\varphi=r$. The *composite* of a span $(l,s,r)$ from $x$ to $y$ and a span $(m,t,n)$ from $y$ to $z$ is the span

$$
(l\,p,\;s\times_yt,\;n\,q)
$$

from $x$ to $z$, where $p$ and $q$ are the projections of a chosen pullback of $r$ and $m$. The *identity span* of $x$ is $(1_x,x,1_x)$.
:::

If $\mathcal C$ has pullbacks, then $\mathcal L$ and $\mathcal R$ can be the class of all morphisms.

:::{prf:theorem} The bicategory of spans
:label: thm-bicategory-of-spans

In the situation of {prf:ref}`def-span` the objects of $\mathcal C$, the spans, and the morphisms of spans form a bicategory $\mathrm{Span}(\mathcal C;\mathcal L,\mathcal R)$ with the composites and identities of {prf:ref}`def-span`. The associators and the unitors are the isomorphisms that are compatible with the projections. If $\mathcal L$ and $\mathcal R$ are the class of all morphisms, then the bicategory is written $\mathrm{Span}(\mathcal C)$.
:::

:::{prf:proof}
The composite is a span by the assumptions on $\mathcal L$ and $\mathcal R$. Morphisms of spans $\varphi\colon s\to s'$ and $\psi\colon t\to t'$ induce a unique morphism $s\times_yt\to s'\times_yt'$ that is compatible with $\varphi$, $\psi$, and the projections. By the uniqueness this gives a functor.

Let $s$, $t$, and $u$ be the apices of composable spans, with the legs $r\colon s\to y$, $(m,n)\colon t\to y,z$, and $k\colon u\to z$ that occur in the composites. The morphisms from an object $v$ to $s\times_y(t\times_zu)$, and also those to $(s\times_yt)\times_zu$, correspond to the triples of morphisms $\alpha\colon v\to s$, $\beta\colon v\to t$, and $\gamma\colon v\to u$ with $r\alpha=m\beta$ and $n\beta=k\gamma$. So there is a unique isomorphism between the two objects that is compatible with the projections to $s$, $t$, and $u$. This is the associator. The projections $s\times_yy\to s$ and
$x\times_xs\to s$ are isomorphisms by {prf:ref}`prop-pullback-stability`. These are the unitors. All these isomorphisms are natural. The two sides of the pentagon identity, and also those of the triangle identity, are morphisms into iterated pullbacks that are compatible with all projections. So they are equal.
:::

:::{prf:proposition} Morphisms as spans
:label: prop-morphisms-as-spans

In the situation of {prf:ref}`def-span`, a morphism $f\colon x\to y$ in $\mathcal R$ gives the span $f_!=(1_x,x,f)$ from $x$ to $y$, and a morphism $f\colon x\to y$ in $\mathcal L$ gives the span $f^*=(f,x,1_x)$ from $y$ to $x$.

1. The rules $f\mapsto f_!$ and $f\mapsto f^*$ are strictly unitary pseudofunctors to $\mathrm{Span}(\mathcal C;\mathcal L,\mathcal R)$ from the category of the morphisms in $\mathcal R$ and from the opposite of the category of the morphisms in $\mathcal L$. Every span $(l,s,r)$ is isomorphic to $r_!\,l^*$.
1. If $f$ is in $\mathcal L$ and in $\mathcal R$, then $f_!\dashv f^*$. The unit is the diagonal $x\to x\times_yx$, and the counit is the morphism of spans $f\colon(f,x,f)\to(1_y,y,1_y)$.
1. Let $fp=gq$ be a pullback square with $f\colon b\to a$ in $\mathcal R$ and $g\colon c\to a$ in $\mathcal L$. Then $g^*f_!\cong q_!\,p^*$.

:::

:::{prf:proof}
(1) For $f\colon x\to y$ and $g\colon y\to z$ in $\mathcal R$ the composite $g_!f_!$ has the apex $x\times_yy\cong x$ and the legs $1_x$ and $gf$. So the projection to $x$ is an isomorphism $g_!f_!\cong(gf)_!$. The axioms of a pseudofunctor hold, since all isomorphisms in them are compatible with the projections to $x$. The proof for $f^*$ is the same. The composite $r_!\,l^*$ has the apex $s\times_ss\cong s$ and the legs $l$ and $r$.

(2) The composite $f^*f_!$ has the apex $x\times_yx$ with the two projections as legs, and $f_!f^*$ has the apex $x\times_xx\cong x$ with the legs $f$ and $f$. So the two morphisms are morphisms of spans. The composite
$f_!\Rightarrow f_!f^*f_!\Rightarrow f_!$ in the first triangle identity has the apices $x\to x\times_yx\to x$. The first morphism is the diagonal, and the second one is the projection to the first factor. So the composite is $1_x$. In the second triangle identity the second morphism is the projection to the second factor.

(3) Both spans have the pullback of $f$ and $g$ as apex and the legs $p$ and $q$.
:::

:::{prf:theorem} Spans with a right adjoint
:label: thm-spans-with-right-adjoint

Let $\mathcal C$ be a category with pullbacks. A span $(l,s,r)$ has a right adjoint in $\mathrm{Span}(\mathcal C)$ if and only if $l$ is an isomorphism, that is, if and only if it is isomorphic to $f_!$ for a morphism $f$.
:::

:::{prf:proof}
If $l$ is an isomorphism, then $l$ is an isomorphism from $(l,s,r)$ to $(rl^{-1})_!$, and this span has a right adjoint by {prf:ref}`prop-morphisms-as-spans`(2). Every span that is isomorphic to $f_!$ has an isomorphism as its left leg.

Conversely, let $S=(l,s,r)$ be a span from $x$ to $y$ with the right adjoint $T=(p,t,q)$, where $p\colon t\to y$ and $q\colon t\to x$. The apex of $TS$ is $s\times_yt$. So the unit is given by morphisms $\sigma\colon x\to s$ and $\tau\colon x\to t$ with

$$
l\sigma=1_x,\qquad q\tau=1_x,\qquad r\sigma=p\tau.
$$

The apex of $STS$ is $s\times_yt\times_xs$. The $2$-morphism $S\eta\colon S\Rightarrow STS$ has the components $\sigma l$, $\tau l$, and $1_s$. The $2$-morphism $\varepsilon S\colon STS\Rightarrow S$ is the projection to the first factor, since it is induced by the identity of the first factor and by $\varepsilon$, whose target is the identity span of $y$. So the triangle identity $(\varepsilon S)(S\eta)=1_S$ says that $\sigma l=1_s$. Together with $l\sigma=1_x$ this shows that $l$ is an isomorphism.
:::

:::{prf:proposition} Functors that preserve pullbacks
:label: prop-pullback-preserving-functors-and-spans

Let $\mathcal C$ and $\mathcal D$ be categories with pullbacks, and let $F\colon\mathcal C\to\mathcal D$ be a functor that preserves pullbacks. Then $x\mapsto Fx$, $(l,s,r)\mapsto(Fl,Fs,Fr)$, and $\varphi\mapsto F\varphi$ define a strictly unitary pseudofunctor $\mathrm{Span}(\mathcal C)\to\mathrm{Span}(\mathcal D)$.
:::

:::{prf:proof}
The rules preserve the identity spans and the vertical composition. For composable spans with the apices $s$ and $t$ the comparison morphism $F(s\times_yt)\to Fs\times_{Fy}Ft$ is an isomorphism of spans, since $F$ preserves pullbacks. Its inverse is the $2$-morphism $\mu$. The axioms are equations between morphisms that are compatible with the projections, so they hold.
:::

:::{prf:proposition} Categories as monads
:label: prop-categories-as-monads-in-spans

Let $X$ be a set. The monads on $X$ in the bicategory $\mathrm{Span}(\mathbf{Set})$ correspond to the small categories with the set of objects $X$.
:::

:::{prf:proof}
A span $(l,M,r)$ from $X$ to $X$ is a set $M$ of arrows with domains $l(f)$ and codomains $r(f)$. The apex of its composite with itself is the set of the pairs $(f,g)$ with $r(f)=l(g)$. So a multiplication is an operation $(f,g)\mapsto gf$ on composable arrows with $l(gf)=l(f)$ and $r(gf)=r(g)$, and a unit is a family of arrows $1_x$ from $x$ to $x$. The associativity and the unit axioms of a monad are those of a category.
:::

In a category $\mathcal C$ with pullbacks, a monad in $\mathrm{Span}(\mathcal C)$ is called an *internal category* of $\mathcal C$.

## Profunctors

Let $M$ be a profunctor from $\mathcal C$ to $\mathcal D$ and let $N$ be a profunctor from $\mathcal D$ to $\mathcal E$, as in {prf:ref}`def-profunctor`. For $m$ in $M(d,c)$, for $u\colon d'\to d$, and for $w\colon c\to c'$ we write $mu=M(u,c)(m)$ and $wm=M(d,w)(m)$. The elements of $(N\odot M)(e,c)$ are the classes $n\otimes m$ of pairs with $n$ in $N(e,d)$ and $m$ in $M(d,c)$, for the equivalence relation that is generated by

$$
vn\otimes m=n\otimes mv\qquad(v\colon d\to d',\ n\in N(e,d),\ m\in M(d',c)).
$$

:::{prf:theorem} The bicategory of profunctors
:label: thm-bicategory-of-profunctors

The small categories, the profunctors, and the natural transformations between profunctors form a bicategory $\mathbf{Prof}$ with the composite $N\odot M$ and the identity profunctors $\mathcal C(-,-)$. The associators and the unitors are given by

$$
(l\otimes n)\otimes m\mapsto l\otimes(n\otimes m),\qquad u\otimes m\mapsto mu,\qquad m\otimes w\mapsto wm.
$$

:::

:::{prf:proof}
Natural transformations $\alpha\colon M\Rightarrow M'$ and $\beta\colon N\Rightarrow N'$ give the natural transformation $n\otimes m\mapsto\beta(n)\otimes\alpha(m)$, which is well defined by the naturality of $\alpha$ and $\beta$. This is a functor. The last two maps are isomorphisms by {prf:ref}`thm-coyoneda`, and the first one is the isomorphism that is constructed in the proof of {prf:ref}`thm-profunctor-composition`(2). They are natural. Both sides of the pentagon identity send $((k\otimes l)\otimes n)\otimes m$ to $k\otimes(l\otimes(n\otimes m))$. The two sides of the triangle identity send $(n\otimes v)\otimes m$, with $v\colon d\to d'$, to $n\otimes mv$ and to $vn\otimes m$. These elements are
equal.
:::

:::{prf:proposition} Functors as profunctors
:label: prop-functors-as-profunctors

For a functor $F\colon\mathcal C\to\mathcal D$ of small categories let $F_*=\mathcal D(-,F-)$, a profunctor from $\mathcal C$ to $\mathcal D$, and $F^*=\mathcal D(F-,-)$, a profunctor from $\mathcal D$ to $\mathcal C$.

1. The rule $F\mapsto F_*$ is a strictly unitary pseudofunctor $\mathbf{Cat}\to\mathbf{Prof}$. It sends a natural transformation $\alpha\colon F\Rightarrow G$ to the transformation $u\mapsto\alpha_c\circ u$. The functors $\mathbf{Cat}(\mathcal C,\mathcal D)\to\mathbf{Prof}(\mathcal C,\mathcal D)$ are fully faithful.
1. We have $F_*\dashv F^*$. The unit is $w\mapsto F(w)\otimes1_{Fc}$ for $w\colon c'\to c$ in $\mathcal C$, and the counit is $u\otimes v\mapsto v\circ u$ for $u\colon d'\to Fc$ and $v\colon Fc\to d$ in $\mathcal D$.
1. The unit of $F_*\dashv F^*$ is an isomorphism if and only if $F$ is fully faithful.

:::

:::{prf:proof}
(1) By the proof of {prf:ref}`thm-profunctor-composition`(3) the map $g\otimes h\mapsto G(h)\circ g$ is an isomorphism $G_*\odot F_*\cong(GF)_*$, and it is natural in $F$ and $G$. The associativity axiom holds, since both sides send $(k\otimes g)\otimes h$ to $(HG)(h)\circ H(g)\circ k$ for a further functor $H$. The unit axioms hold by the definition of the unitors. By the Yoneda lemma, {prf:ref}`thm-yoneda`, the transformations $\mathcal D(-,Fc)\Rightarrow\mathcal D(-,Gc)$ are the maps $u\mapsto\alpha_c\circ u$ with $\alpha_c$ in
$\mathcal D(Fc,Gc)$. The naturality in $c$ is the naturality of $\alpha$.

(2) By {prf:ref}`thm-coyoneda` the map $v\otimes u\mapsto u\circ v$, for $v\colon Fc'\to d$ and $u\colon d\to Fc$, is an isomorphism from $(F^*\odot F_*)(c',c)$ to $\mathcal D(Fc',Fc)$. With this isomorphism the unit is the map $w\mapsto F(w)$ from $\mathcal C(c',c)$ to this set. The counit is well defined, since composition is associative. For $u$ in $F_*(d,c)=\mathcal D(d,Fc)$ the composite in the first triangle identity is

$$
u\mapsto u\otimes1_c\mapsto u\otimes(1_{Fc}\otimes1_{Fc})\mapsto(u\otimes1_{Fc})\otimes1_{Fc}\mapsto u\otimes1_{Fc}\mapsto u.
$$

The second identity is proved in the same way for the elements of $F^*(c,d)=\mathcal D(Fc,d)$.

(3) By (2) the unit is an isomorphism if and only if all maps $\mathcal C(c',c)\to\mathcal D(Fc',Fc)$ are bijective.
:::

:::{prf:proposition} Spans of sets as profunctors
:label: prop-spans-as-profunctors

Regard sets as categories whose only morphisms are identities. The rule that sends a span $(l,S,r)$ from $X$ to $Y$ to the profunctor

$$
(y,x)\mapsto\{s\in S:l(s)=x,\ r(s)=y\}
$$

is a pseudofunctor from $\mathrm{Span}(\mathbf{Set})$ to the full sub-bicategory of $\mathbf{Prof}$ whose objects are the sets. It is the identity on objects, and it is an equivalence on the categories of $1$-morphisms and $2$-morphisms between two given sets.
:::

:::{prf:proof}
A set $S$ with maps to $X$ and $Y$ is the disjoint union of the sets in the statement, and a morphism of spans is a family of maps between these sets. Every family of sets indexed by $Y\times X$ comes from its disjoint union. This gives the equivalences. For $x$ in $X$ and $z$ in $Z$, the part over $(z,x)$ of the composite of $(l,S,r)$ with a span $(m,T,n)$ from $Y$ to $Z$ is the set of the pairs $(s,t)$ with $l(s)=x$, $r(s)=m(t)$, and $n(t)=z$. This is the disjoint union over $y$ in $Y$ of the products of the parts over $(z,y)$ and
$(y,x)$, up to the order of the factors. Since $Y$ has only identities as morphisms, this is the value of the composite of the profunctors. The identity span of $X$ gives one element over $(x,x)$ and no element over $(x',x)$ for $x'\neq x$, as the identity profunctor does. The axioms are clear.
:::

:::{prf:example} Matrices and sets with two actions
:label: ex-spans-and-profunctors

1. Consider spans of finite sets. By {prf:ref}`prop-spans-as-profunctors` the isomorphism classes of spans from $X$ to $Y$ correspond to the matrices $A=(a_{yx})$ of natural numbers, where $a_{yx}$ is the number of elements over $(y,x)$. The composite of spans with the matrices $A$ and $B$ has the matrix with the entries $\sum_yb_{zy}a_{yx}$, which is the product $BA$. A map $f\colon X\to Y$ gives the matrix of $f_!$ with $a_{yx}=1$ for $y=f(x)$ and $a_{yx}=0$ otherwise, and the matrix of $f^*$ is its transpose.
1. Let $G$, $H$, and $K$ be groups, regarded as categories $BG$, $BH$, and $BK$ with one object. A profunctor from $BG$ to $BH$ is a set $M$ with a left action of $G$ and a right action of $H$ that commute. The composite with a profunctor $N$ from $BH$ to $BK$ is the set of the orbits of $H$ on $N\times M$ for the action $h\cdot(n,m)=(hn,mh^{-1})$. For a homomorphism $F\colon G\to H$ the profunctor $F_*$ is the set $H$ on which $H$ acts by multiplication from the right, and $G$ acts from the left through $F$.

:::

% history

Lack's survey attributes the idea that categories are monads in the bicategory of spans to Bénabou's paper on bicategories of 1967 (Section 2.4 of {cite}`Lack2010`) {cite:p}`Benabou1967`. The survey also compares spans with matrices of sets (Section 1.5 of {cite}`Lack2010`). Verity's thesis of 1992 describes the bicategories of spans and of profunctors as examples of equipments, in which every morphism of a given category has a right adjoint (Section 1.2 of {cite}`Verity2011`). Profunctors and their composition are treated in Borceux's handbook (Section 7.8 of {cite}`Borceux1994Vol1`), and the pseudofunctor that belongs to a functor that preserves pullbacks is a result in the book of Johnson and Yau (Proposition 4.1.24 of {cite}`JohnsonYau2020`).

% formalisation-note

In Mathlib, the bicategory of spans with legs in two classes of morphisms is by Robin Carlier in `Mathlib/CategoryTheory/Bicategory/Span/Basic.lean`. The definition of profunctors is by Dagur Asgeirsson, Adam Topaz, and Adrian Marti in `Mathlib/CategoryTheory/Profunctor/Basic.lean`, and the composition and the bicategory of profunctors are by Asgeirsson in `Mathlib/CategoryTheory/Profunctor/Comp.lean` and `Mathlib/CategoryTheory/Profunctor/Bicategory.lean`. The links cover {prf:ref}`def-span`, {prf:ref}`thm-bicategory-of-spans`, and
{prf:ref}`thm-bicategory-of-profunctors`, and the definition of the two profunctors in {prf:ref}`prop-functors-as-profunctors`. They do not cover the other statements.
