(sec-ends-and-coends)=
# Ends and coends

The end of a functor of two variables, contravariant in the first and covariant in the second, is a universal
object that maps to all its diagonal values compatibly with the action of every morphism on the two variables.
For example, let $F$ and $G$ be functors from a small category $\mathcal C$ to $\mathcal D$. The end of the functor that sends $(c,c')$ to
$\mathcal D(Fc,Gc')$ is the set of natural transformations from $F$ to $G$: a compatible family
of elements of the sets $\mathcal D(Fc,Gc)$ is a natural transformation.

Coends are the dual notion. The tensor product of a right module and a left module over a ring is a coend, and so is the
geometric realisation of a simplicial set. Profunctors, which are composed by a coend, generalise functors in the way in which
relations generalise functions.

This page contains the following statements.

* {prf:ref}`def-dinatural-transformation` describes dinatural transformations, wedges, and cowedges.
* {prf:ref}`def-end` describes ends and coends.
* {prf:ref}`prop-ends-as-limits` expresses ends as limits and limits as ends.
* {prf:ref}`prop-ends-of-sets` describes ends and coends of sets.
* {prf:ref}`prop-hom-ends` describes the morphisms into an end and out of a coend.
* {prf:ref}`prop-ends-parameters` describes ends that depend on a parameter.
* {prf:ref}`thm-natural-transformations-end` expresses the set of natural transformations as an end.
* {prf:ref}`thm-fubini-ends` describes ends over a product of categories as iterated ends.
* {prf:ref}`thm-coyoneda` expresses a functor with values in sets as a coend of representable functors.
* {prf:ref}`def-profunctor` describes profunctors and their composites.
* {prf:ref}`thm-profunctor-composition` shows that the composition of profunctors is unital and associative.
* {prf:ref}`ex-ends-coends` describes tensor products, geometric realisations, and centres of monoids.

:::{prf:definition} Dinatural transformations, wedges, and cowedges
:label: def-dinatural-transformation

A functor $F\colon\mathcal C^{\mathrm{op}}\times\mathcal C\to\mathcal D$ sends a morphism $f\colon c\to c'$ to
$F(f,1)\colon F(c',x)\to F(c,x)$ in the first variable and to $F(1,f)\colon F(x,c)\to F(x,c')$ in the second.

Let $F,G\colon\mathcal C^{\mathrm{op}}\times\mathcal C\to\mathcal D$ be functors. A *dinatural transformation* from $F$ to
$G$ is a family of morphisms $\alpha_c\colon F(c,c)\to G(c,c)$, one for every object $c$ of $\mathcal C$, such that for every morphism
$f\colon c\to c'$ of $\mathcal C$

$$
G(1,f)\circ\alpha_c\circ F(f,1)=G(f,1)\circ\alpha_{c'}\circ F(1,f)\colon F(c',c)\to G(c,c').
$$

Let $x$ be an object of $\mathcal D$, regarded as a constant functor. A *wedge* from $x$ to $F$ is a dinatural transformation
from $x$ to $F$. It is a family of morphisms $w_c\colon x\to F(c,c)$ with $F(1,f)\circ w_c=F(f,1)\circ w_{c'}$ for every
$f\colon c\to c'$. A *cowedge* from $F$ to $x$ is a dinatural transformation from $F$ to $x$. It is a family of morphisms
$v_c\colon F(c,c)\to x$ with $v_c\circ F(f,1)=v_{c'}\circ F(1,f)$ for every $f\colon c\to c'$.
:::

:::{prf:definition} End and coend
:label: def-end

Let $F\colon\mathcal C^{\mathrm{op}}\times\mathcal C\to\mathcal D$ be a functor. An *end* of $F$ is an object
$\int_cF(c,c)$ of $\mathcal D$ with a wedge $w$ from it to $F$ that is universal: for every wedge $u$ from an object $x$ to $F$
there is a unique morphism $h\colon x\to\int_cF(c,c)$ with $w_ch=u_c$ for all $c$. A *coend* of $F$ is an object
$\int^cF(c,c)$ of $\mathcal D$ with a cowedge $v$ from $F$ to it such that for every cowedge $u$ from $F$ to an object $x$
there is a unique morphism $h\colon\int^cF(c,c)\to x$ with $hv_c=u_c$ for all $c$.
:::

An end, when it exists, is unique up to a unique isomorphism compatible with the wedges, and so is a coend. A coend of $F$ is an
end in $\mathcal D^{\mathrm{op}}$ of the functor $\mathcal C^{\mathrm{op}}\times\mathcal C\to\mathcal D^{\mathrm{op}}$ that sends $(c,c')$ to $F(c',c)$. So every statement on ends has a dual on coends.

:::{prf:proposition} Ends as limits
:label: prop-ends-as-limits

Let $\mathcal C$ be a small category.

1. Let $\mathcal C^{\mathrm{sd}}$ be the category whose objects are the objects $\bar c$, for $c$ an object of $\mathcal C$, and $\bar f$, for $f$ a morphism of $\mathcal C$, and
   whose morphisms besides identities are, for each $f\colon c\to c'$, a morphism $\bar c\to \bar f$ and a morphism $\bar{c'}\to \bar f$, which are different also when
   $c=c'$. An end of a functor $F\colon\mathcal C^{\mathrm{op}}\times\mathcal C\to\mathcal D$ is the same thing as a limit of the diagram
   $F^{\mathrm{sd}}\colon\mathcal C^{\mathrm{sd}}\to\mathcal D$ that sends $\bar c$ to $F(c,c)$, $\bar f$ to $F(c,c')$, and the two morphisms to $F(1,f)$ and $F(f,1)$.
1. If $\mathcal D$ has products, an end of $F$ is the same thing as an equaliser of the two morphisms

   $$
   \prod_cF(c,c)\rightrightarrows\prod_{f\colon c\to c'}F(c,c')
   $$

   whose components at $f\colon c\to c'$ are the composites of the projections to $F(c,c)$ and to $F(c',c')$ with $F(1,f)$ and with $F(f,1)$.
1. If $\mathcal D$ is complete, then every functor $\mathcal C^{\mathrm{op}}\times\mathcal C\to\mathcal D$ has an end. If moreover
   $H\colon\mathcal D\to\mathcal E$ is continuous, then $H$ sends an end of $F$ to an end of $HF$.
1. Let $T\colon\mathcal C\to\mathcal D$ be a functor. An end of the functor $(c,c')\mapsto Tc'$ is the same thing as a limit of $T$.
:::

:::{prf:proof}
A cone over $F^{\mathrm{sd}}$ with summit $x$ has components $w_c\colon x\to F(c,c)$ and $w_f\colon x\to F(c,c')$ with $w_f=F(1,f)w_c=F(f,1)w_{c'}$ for
every $f\colon c\to c'$. So it is determined by the family $(w_c)$, which can be any wedge. This bijection between cones and wedges is
compatible with composition with a morphism $x'\to x$, and universal cones correspond to universal wedges. This proves the first part.

A morphism $x\to\prod_cF(c,c)$ is a family $(w_c)$ of morphisms $x\to F(c,c)$. It equalises the two morphisms if and only if the family is a wedge, which
proves the second part. The third part follows from the first, because $\mathcal C^{\mathrm{sd}}$ is small and
$(HF)^{\mathrm{sd}}=HF^{\mathrm{sd}}$.

A wedge from $x$ to the functor $(c,c')\mapsto Tc'$ is a family $w_c\colon x\to Tc$ with $Tf\circ w_c=w_{c'}$ for all $f\colon c\to c'$, which is a cone
over $T$.
:::

:::{prf:proposition} Ends and coends of sets
:label: prop-ends-of-sets

Let $F\colon\mathcal C^{\mathrm{op}}\times\mathcal C\to\mathbf{Set}$ be a functor, where $\mathcal C$ is a small category.

1. The end of $F$ is the set of the families $(a_c)_c$ with $a_c\in F(c,c)$ and $F(1,f)(a_c)=F(f,1)(a_{c'})$ for every morphism
   $f\colon c\to c'$, with the maps $(a_c)_c\mapsto a_c$.
1. The coend of $F$ is the quotient of the disjoint union $\coprod_cF(c,c)$ by the smallest equivalence relation for which
   $F(f,1)(y)$ in $F(c,c)$ is equivalent to $F(1,f)(y)$ in $F(c',c')$ for every morphism $f\colon c\to c'$ and every
   $y\in F(c',c)$. The maps $F(c,c)\to\int^cF(c,c)$ send an element to its class.
:::

:::{prf:proof}
A wedge $u$ from a set $X$ to $F$ sends each $x\in X$ to a family $(u_c(x))_c$ of the stated kind, and the map from $X$ to the set of these families is the only one
compatible with $u$. A cowedge $u$ from $F$ to a set $X$ is a map $\coprod_cF(c,c)\to X$ that takes equal values at
$F(f,1)(y)$ and $F(1,f)(y)$ for all $f$ and $y$. Such maps are those that factor through the stated quotient, and the factorisation is unique.
:::

:::{prf:proposition} Morphisms into an end and out of a coend
:label: prop-hom-ends

Let $F\colon\mathcal C^{\mathrm{op}}\times\mathcal C\to\mathcal D$ be a functor from a small category $\mathcal C$ to a locally small category
$\mathcal D$, and let $x$ be an object of $\mathcal D$. If $F$ has an end, respectively a coend, then there is a bijection

$$
\mathcal D\Bigl(x,\int_cF(c,c)\Bigr)\cong\int_c\mathcal D(x,F(c,c)),
$$

respectively

$$
\mathcal D\Bigl(\int^cF(c,c),x\Bigr)\cong\int_c\mathcal D(F(c,c),x),
$$

natural in $x$, which sends a morphism to the family of its composites with the universal wedge or cowedge.
:::

:::{prf:proof}
By {prf:ref}`prop-ends-of-sets`, an element of $\int_c\mathcal D(x,F(c,c))$ is a family of morphisms $u_c\colon x\to F(c,c)$ with
$F(1,f)u_c=F(f,1)u_{c'}$ for all $f\colon c\to c'$, that is, a wedge from $x$ to $F$. So the first bijection is the universal property of
the end. In the second formula the end is that of the functor $(c,c')\mapsto\mathcal D(F(c',c),x)$, and its elements are the cowedges from $F$ to
$x$. Naturality is clear from the description of the maps.
:::

:::{prf:proposition} Ends with parameters
:label: prop-ends-parameters

1. Let $\gamma\colon F\Rightarrow G$ be a natural transformation between functors
   $\mathcal C^{\mathrm{op}}\times\mathcal C\to\mathcal D$ that have ends, with universal wedges $w$ and $w'$. There is a unique morphism
   $\int_c\gamma\colon\int_cF(c,c)\to\int_cG(c,c)$ with $w'_c\circ\int_c\gamma=\gamma_{c,c}\circ w_c$ for all $c$.
1. Let $F\colon\mathcal P\times\mathcal C^{\mathrm{op}}\times\mathcal C\to\mathcal D$ be a functor such that $F(p,-,-)$ has an end
   for every object $p$ of $\mathcal P$, with universal wedge $w^p$. There is a unique functor $\mathcal P\to\mathcal D$ with values
   $\int_cF(p,c,c)$ for which the morphisms $w^p_c\colon\int_cF(p,c,c)\to F(p,c,c)$ are natural in $p$ for every $c$.

The dual statements hold for coends.
:::

:::{prf:proof}
For $f\colon c\to c'$ the naturality of $\gamma$ gives

$$
G(1,f)\circ\gamma_{c,c}\circ w_c=\gamma_{c,c'}\circ F(1,f)\circ w_c=\gamma_{c,c'}\circ F(f,1)\circ w_{c'}=G(f,1)\circ\gamma_{c',c'}\circ w_{c'} .
$$

So the morphisms $\gamma_{c,c}\circ w_c$ form a wedge, and the first part follows from the universal property of $w'$.

A morphism $s\colon p\to q$ of $\mathcal P$ gives a natural transformation $F(s,-,-)$ from $F(p,-,-)$ to $F(q,-,-)$. The naturality of
the $w^p_c$ in $p$ says that the functor sends $s$ to the end of this natural transformation, so the functor is unique. By the uniqueness in the first part,
the ends of an identity and of a composite are the identity and the composite of the ends, so this does define a functor.
:::

:::{prf:theorem} Natural transformations as an end
:label: thm-natural-transformations-end

Let $F,G\colon\mathcal C\to\mathcal D$ be functors from a small category to a locally small category. The set
$\mathrm{Nat}(F,G)$ of natural transformations from $F$ to $G$, with the maps $\alpha\mapsto\alpha_c$, is the end of the functor
$(c,c')\mapsto\mathcal D(Fc,Gc')$. Thus

$$
\mathrm{Nat}(F,G)\cong\int_c\mathcal D(Fc,Gc).
$$
:::

:::{prf:proof}
By {prf:ref}`prop-ends-of-sets`, the end consists of the families of morphisms $\alpha_c\colon Fc\to Gc$ with
$Gf\circ\alpha_c=\alpha_{c'}\circ Ff$ for every $f\colon c\to c'$. These are the natural transformations.
:::

:::{prf:theorem} Fubini theorem for ends
:label: thm-fubini-ends

Let $F\colon(\mathcal C\times\mathcal E)^{\mathrm{op}}\times(\mathcal C\times\mathcal E)\to\mathcal D$ be a functor such that the end
$I(c,c')=\int_eF((c,e),(c',e))$ exists for all objects $c$ and $c'$ of $\mathcal C$. Regard $I$ as a functor
$\mathcal C^{\mathrm{op}}\times\mathcal C\to\mathcal D$ by {prf:ref}`prop-ends-parameters`. Then $F$ has an end if
and only if $I$ has one, and in that case

$$
\int_{(c,e)}F((c,e),(c,e))\cong\int_c\int_eF((c,e),(c,e)).
$$

If the ends $\int_cF((c,e),(c,e'))$ exist too, for all objects $e$ and $e'$ of $\mathcal I$, then

$$
\int_c\int_eF((c,e),(c,e))\cong\int_e\int_cF((c,e),(c,e)),
$$

where either side exists if the other one does. The dual statements hold for coends.
:::

:::{prf:proof}
Let $u_{c,e}\colon x\to F((c,e),(c,e))$ be a family of morphisms. If it is a wedge, then for every $c$ the family $(u_{c,e})_e$ is a wedge to $F((c,-),(c,-))$, and for
every $e$ the family $(u_{c,e})_c$ is a wedge to $F((-,e),(-,e))$. The converse holds as well. For $f\colon c\to c'$ and $g\colon e\to e'$ the morphism $(f,g)$ is $(f,1)(1,g)$, and

$$
\begin{aligned}
F(1,(f,g))\,u_{c,e}&=F(1,(f,1))\,F(1,(1,g))\,u_{c,e}\\
&=F(1,(f,1))\,F((1,g),1)\,u_{c,e'}\\
&=F((1,g),1)\,F(1,(f,1))\,u_{c,e'}\\
&=F((1,g),1)\,F((f,1),1)\,u_{c',e'}\\
&=F((f,g),1)\,u_{c',e'} .
\end{aligned}
$$

Let $w^{c,c'}$ be the universal wedge of $I(c,c')$. Families $u$ that are wedges in $e$ for every $c$ correspond to families of
morphisms $h_c\colon x\to I(c,c)$, with $u_{c,e}=w^{c,c}_eh_c$. By the naturality of $w^{c,c'}_e$ in $c$ and $c'$, for $f\colon c\to c'$

$$
\begin{aligned}
F(1,(f,1))\,u_{c,e}&=w^{c,c'}_e\,I(1,f)\,h_c ,\\
F((f,1),1)\,u_{c',e}&=w^{c,c'}_e\,I(f,1)\,h_{c'} .
\end{aligned}
$$

A morphism into $I(c,c')$ is determined by its composites with all the $w^{c,c'}_e$. So $u$ is also a wedge in $c$ for every $e$ if and only
if $(h_c)$ is a wedge to $I$. Thus the wedges from $x$ to $F$ correspond to those from $x$ to $I$, compatibly with morphisms $x'\to x$, and
the universal ones correspond. This is the first statement. The second follows by applying the first to the two orders of the variables.
:::

:::{prf:theorem} Co-Yoneda lemma
:label: thm-coyoneda

Let $\mathcal C$ be a small category and $x$ an object of $\mathcal C$.

1. For every functor $F\colon\mathcal C\to\mathbf{Set}$ the maps
   $\mathcal C(c,x)\times Fc\to Fx$ with $(h,a)\mapsto Fh(a)$ induce a bijection

   $$
   \int^c\mathcal C(c,x)\times Fc\cong Fx .
   $$

1. For every functor $P\colon\mathcal C^{\mathrm{op}}\to\mathbf{Set}$ the maps
   $Pc\times\mathcal C(x,c)\to Px$ with $(a,h)\mapsto Ph(a)$ induce a bijection

   $$
   \int^cPc\times\mathcal C(x,c)\cong Px .
   $$

Both bijections are natural in $x$.
:::

:::{prf:proof}
The first coend is that of the functor $(c,c')\mapsto\mathcal C(c,x)\times Fc'$. A cowedge from it to a set $X$ is a family of maps
$v_c\colon\mathcal C(c,x)\times Fc\to X$ such that for $f\colon c\to c'$, $h\colon c'\to x$, and $a\in Fc$

$$
v_c(hf,a)=v_{c'}(h,Ff(a)).
$$

The maps of the statement satisfy this condition, because $F(hf)=Fh\circ Ff$. Let $v$ be any cowedge, and define
$t\colon Fx\to X$ by $t(a)=v_x(1_x,a)$. The condition for $f=h\colon c\to x$ and $1_x$ gives

$$
v_c(h,a)=v_x(1_x,Fh(a))=t(Fh(a)),
$$

so $v$ factors through $t$. A map $t$ with this property satisfies $t(a)=t(F1_x(a))=v_x(1_x,a)$, so it is unique. Naturality in $x$ is clear from the formula for the maps. The second part
is the first one for $\mathcal C^{\mathrm{op}}$, after the two factors are exchanged.
:::

:::{prf:definition} Profunctors
:label: def-profunctor

Let $\mathcal C$, $\mathcal D$, and $\mathcal E$ be small categories. A *profunctor*, or *distributor*, from $\mathcal C$ to $\mathcal D$ is a functor
$M\colon\mathcal D^{\mathrm{op}}\times\mathcal C\to\mathbf{Set}$. A morphism of profunctors is a natural transformation. The *composite* of $M$ and a
profunctor $N$ from $\mathcal D$ to $\mathcal E$ is the profunctor $N\odot M$ from $\mathcal C$ to $\mathcal E$ with

$$
(N\odot M)(e,c)=\int^dN(e,d)\times M(d,c).
$$

The *identity profunctor* of $\mathcal C$ is $\mathcal C(-,-)$. The profunctor of a functor $F\colon\mathcal C\to\mathcal D$ is
$\mathcal D(-,F-)$.
:::

An element of $(N\odot M)(e,c)$ is a class of pairs $(n,m)$, where $m\in M(d,c)$ and $n\in N(e,d)$ for some $d$, and two pairs are identified if they are
related by moving a morphism of $\mathcal D$ from one side to the other. If the three categories have only identities as morphisms and all the sets have at most one element, then profunctors are
relations, and $(N\odot M)(e,c)$ is non-empty precisely when some $d$ is related to both $c$ and $e$.

:::{prf:theorem} Composition of profunctors
:label: thm-profunctor-composition

Let $M$ be a profunctor from $\mathcal C$ to $\mathcal D$, $N$ one from $\mathcal D$ to $\mathcal E$, and $L$ one from $\mathcal E$ to
$\mathcal B$, where the four categories are small.

1. There are isomorphisms $\mathcal D(-,-)\odot M\cong M$ and $M\odot\mathcal C(-,-)\cong M$, natural in $M$.
1. There is an isomorphism $(L\odot N)\odot M\cong L\odot(N\odot M)$, natural in $L$, $N$, and $M$.
1. For functors $F\colon\mathcal C\to\mathcal D$ and $G\colon\mathcal D\to\mathcal E$ there is an isomorphism
   $\mathcal E(-,G-)\odot\mathcal D(-,F-)\cong\mathcal E(-,GF-)$.
:::

:::{prf:proof}
The first part is {prf:ref}`thm-coyoneda`. For the profunctor $\mathcal D(-,-)\odot M$ its second part, applied to the functor $M(-,c)$, gives

$$
\int^{d'}\mathcal D(d,d')\times M(d',c)\cong M(d,c).
$$

For $M\odot\mathcal C(-,-)$ its first part, applied to $M(d,-)$, gives

$$
\int^{c'}M(d,c')\times\mathcal C(c',c)\cong M(d,c).
$$

The isomorphisms are natural in all variables by their explicit form.

For a set $A$, a cowedge from $A\times H(-,-)$ to a set $X$ is a family of cowedges from $H$ to $X$ indexed by $A$. Hence
$A\times\int^dH(d,d)$ is a coend of $A\times H(-,-)$, and the same holds for products with $A$ on the right. Therefore both sides of the second
part are, at an object $b$ of $\mathcal B$ and an object $c$ of $\mathcal C$, iterated coends of
$L(b,e)\times N(e,d)\times M(d,c)$, over $e$ and then $d$, and over $d$ and then $e$. By {prf:ref}`thm-fubini-ends` they are isomorphic, and the isomorphism sends the class
of $((l,n),m)$ to the class of $(l,(n,m))$. So it is natural.

For the third part, {prf:ref}`thm-coyoneda` for the functor $\mathcal E(e,G-)$ and the object $Fc$ of $\mathcal D$ gives

$$
\int^d\mathcal E(e,Gd)\times\mathcal D(d,Fc)\cong\mathcal E(e,GFc).
$$

It sends the class of $(g,h)$ to $Gh\circ g$, so it is natural in $e$ and $c$.
:::

:::{prf:example} Tensor products, geometric realisations, and centres
:label: ex-ends-coends

1. Let $R$ be a ring, $M$ a right $R$-module, and $N$ a left $R$-module. Regard the multiplicative monoid of $R$ as a category with one object. Then $M\otimes_{\mathbb Z}N$ is the value of a
   functor of two variables from this category to abelian groups, contravariant in the first and covariant in the second. An element $r$ acts by $m\otimes n\mapsto mr\otimes n$ in the first variable and by $m\otimes n\mapsto m\otimes rn$ in the second. A cowedge to an abelian group $A$ is a homomorphism
   $v\colon M\otimes_{\mathbb Z}N\to A$ with $v(mr\otimes n)=v(m\otimes rn)$. So the coend is $M\otimes_RN$.
1. Let $\Delta$ be the category of the finite non-empty ordered sets $[n]=\{0,\dots,n\}$ and order-preserving maps, and let $\Delta^n$ be the standard topological simplex of
   dimension $n$. Let $S\colon\Delta^{\mathrm{op}}\to\mathbf{Set}$ be a simplicial set. The coend $\int^{[n]}S_n\times\Delta^n$ in topological spaces, where $S_n$ is discrete, is the geometric
   realisation of $S$. It is obtained from the disjoint union of one simplex $\Delta^n$ for every $n\geq0$ and every element of $S_n$ by gluing them along the faces and the
   degeneracies.
1. Let $\mathcal C$ have one object, so that its morphisms form a monoid $M$. The end $\int_c\mathcal C(c,c)$ is the set of natural transformations from the identity functor of $\mathcal C$ to
   itself, by {prf:ref}`thm-natural-transformations-end`. This is the centre of $M$: the elements $z$ with $zm=mz$ for all $m\in M$.
:::

% history

In his paper on adjoint functors of 1958, Kan defined the tensor product of two functors, one of them with values in sets, as a colimit over a category of elements. It is now
written as a coend (Section 14 of {cite}`Kan1958`), (Notes to Chapter IX, p. 232 of {cite}`MacLane1998`). According to
Mac Lane's notes, ends were discovered by Yoneda {cite:p}`Yoneda1960`, and their efficient use is due to Day and Kelly, who saw that they are essential for categories
enriched in closed categories other than sets {cite:p}`DayKelly1969`, (Notes to Chapter IX, p. 232 of {cite}`MacLane1998`). The same notes attribute the extranatural transformations, of which wedges are an example, to
Eilenberg and Kelly {cite:p}`EilenbergKelly1966` and the dinatural transformations to Dubuc and Street (Notes to Chapter IX, p. 232 of {cite}`MacLane1998`). The note of Dubuc and Street, received in
1969, introduces the concept and explains the name: the components lie between the values of the functors on the diagonal (pp. 126–127 of {cite}`DubucStreet1970`). It proves that for a small category
$\mathcal C$ the dinatural transformations from $F$ to $G$ are the elements of the end of the functor $(c,c')\mapsto\mathcal D(F(c',c),G(c,c'))$ (Theorem 1, pp. 127–128 of {cite}`DubucStreet1970`).

The page follows Mac Lane for the reduction of ends to limits, the ends with parameters, and the iterated ends (Sections IX.4–IX.8 of {cite}`MacLane1998`). The name “Fubini theorem” for
the last of these is used by Mac Lane (pp. 230 and 241 of {cite}`MacLane1998`) and in Kelly's book on enriched categories, first published in 1982. Kelly's book proves the theorem for enriched categories and describes the formulas of
{prf:ref}`thm-coyoneda` as a form of the Yoneda lemma (Section 2.1, (2.8), and Section 3.10, (3.71) of {cite}`Kelly2005`).

Borceux introduces distributors as the generalisation of relations from sets to categories, mentions the names “profunctor” and “bimodule”, and proves
that they form a bicategory and that the passage from functors to distributors is compatible with composition (Definition 7.8.1 and Propositions 7.8.2 and 7.8.5 of {cite}`Borceux1994Vol1`).

% formalisation-note

In Mathlib, dinatural transformations are defined by Andrea Laretto and Fernando Chu in `Mathlib/CategoryTheory/DinatTrans.lean`. Ends and coends, as limits of the diagram of
{prf:ref}`prop-ends-as-limits`, are in `Mathlib/CategoryTheory/Limits/Shapes/End.lean`, by Joël Riou. Those of sets are in
`Mathlib/CategoryTheory/Limits/Types/End.lean`, by Dagur Asgeirsson. Profunctors are in the directory `Mathlib/CategoryTheory/Profunctor`, by Dagur Asgeirsson, Adam Topaz, and Adrian Marti, where the
co-Yoneda lemma is contained in the unit isomorphisms. The links do not cover {prf:ref}`thm-fubini-ends` and {prf:ref}`ex-ends-coends`, and {prf:ref}`prop-hom-ends` has no
separate statement in Mathlib.
