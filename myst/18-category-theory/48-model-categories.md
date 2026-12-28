(sec-model-categories)=
# Model categories

A model category is a category with three classes of morphisms, called weak equivalences, cofibrations, and fibrations, whose axioms are modelled on the homotopy theory of topological spaces. The axioms make it possible to invert the weak equivalences and to describe the result by means of homotopies.

For example, the category of sets is a model category in which every map is a weak equivalence, the cofibrations are the injective maps, and the fibrations are the surjective maps. Every map $f\colon X\to Y$ is the composite of the inclusion of $X$ into the disjoint union of $X$ and $Y$ and the surjective map that is $f$ on $X$ and the identity on $Y$. The axiom of choice provides the lifts that the axioms require.

This page contains the following statements.

* {prf:ref}`def-model-category` introduces model categories.
* {prf:ref}`prop-model-structure-factorisation-systems` describes a model structure by two weak factorisation systems, and {prf:ref}`cor-model-category-lifting` characterises the classes of morphisms by lifting properties.
* {prf:ref}`prop-elementary-model-structures` gives elementary examples.
* {prf:ref}`prop-opposite-model-category`, {prf:ref}`prop-slice-model-category`, and {prf:ref}`prop-transport-model-structure` construct model structures on opposite categories, on slice categories, and on equivalent categories.
* {prf:ref}`prop-joyal-trick` deduces one of the lifting axioms from the other one.
* {prf:ref}`def-cofibrant-fibrant-object` introduces cofibrant and fibrant objects, and {prf:ref}`prop-cofibrant-fibrant-objects` gives their basic properties.
* {prf:ref}`prop-brown-factorisation` factors the morphisms between cofibrant objects and those between fibrant objects, and {prf:ref}`prop-ken-brown-lemma` is Ken Brown's lemma.

We write composites from right to left. The class of the morphisms with the left lifting property with respect to all elements of a class $\mathcal I$ is $\operatorname{llp}(\mathcal I)$, and $\operatorname{rlp}(\mathcal I)$ is the class of those with the right lifting property, as in {prf:ref}`def-lifting-property`. The initial object of a model category is $\emptyset$ and the terminal object is $*$. The coproduct of $X$ and $Y$ is $X\sqcup Y$, and $(f,g)\colon X\sqcup Y\to Z$ is the morphism with components $f$ and $g$. We use the same notation $(f,g)\colon Z\to X\times Y$ for a morphism to a product.

## The axioms

:::{prf:definition} Model category
:label: def-model-category

A *model structure* on a category $\mathcal C$ consists of three classes of morphisms of $\mathcal C$, called the *weak equivalences*, the *cofibrations*, and the *fibrations*. A *trivial cofibration* is a cofibration that is a weak equivalence, and a *trivial fibration* is a fibration that is a weak equivalence. These classes have to satisfy the following axioms.

1. If $f\colon X\to Y$ and $g\colon Y\to Z$ are morphisms such that two of $f$, $g$, and $gf$ are weak equivalences, then the third one is a weak equivalence too. This is the *two-out-of-three property*.
1. Each of the three classes is closed under retracts.
1. Every trivial cofibration has the left lifting property with respect to every fibration, and every cofibration has the left lifting property with respect to every trivial fibration.
1. Every morphism is a composite $pi$ of a trivial cofibration $i$ and a fibration $p$, and also a composite $qj$ of a cofibration $j$ and a trivial fibration $q$.

A *model category* is a category that has all finite limits and all finite colimits, together with a model structure on it.
:::

:::{prf:proposition} Model structures and weak factorisation systems
:label: prop-model-structure-factorisation-systems

Let $\mathcal C$ be a category with finite limits and finite colimits. Let $\mathcal W$, $\mathrm{Cof}$, and $\mathrm{Fib}$ be classes of morphisms of $\mathcal C$ such that $\mathcal W$ has the two-out-of-three property. They are the weak equivalences, the cofibrations, and the fibrations of a model structure if and only if $(\mathrm{Cof}\cap\mathcal W,\mathrm{Fib})$ and $(\mathrm{Cof},\mathrm{Fib}\cap\mathcal W)$ are weak factorisation systems.
:::

:::{prf:proof}
Suppose that the three classes form a model structure. Then $\mathrm{Cof}\cap\mathcal W$ and $\mathrm{Fib}\cap\mathcal W$ are closed under retracts, since $\mathrm{Cof}$, $\mathrm{Fib}$, and $\mathcal W$ are. So the axioms say that both pairs satisfy the hypotheses of {prf:ref}`prop-weak-factorisation-criterion` and that all four classes in them are closed under retracts. Hence both pairs are weak factorisation systems.

Conversely, suppose that both pairs are weak factorisation systems. Then the axioms on liftings and factorisations hold, and $\mathrm{Cof}$ and $\mathrm{Fib}$ are closed under retracts, because they are defined by lifting properties ({prf:ref}`prop-lifting-closure`). It remains to show that $\mathcal W$ is closed under retracts. Let $f\colon A\to B$ be a retract of an element $w\colon A'\to B'$ of $\mathcal W$. So there are morphisms $s\colon A\to A'$, $r\colon A'\to A$, $s'\colon B\to B'$, and $r'\colon B'\to B$ with $rs=1$, $r's'=1$, $ws=s'f$, and $fr=r'w$.

Suppose first that $f\in\mathrm{Fib}$. We write $w=vu$ with $u\in\mathrm{Cof}\cap\mathcal W$ and $v\in\mathrm{Fib}$, and we let $Z$ be the codomain of $u$. By the two-out-of-three property $v\in\mathcal W$. Since $fr=(r'v)u$, there is $t\colon Z\to A$ with $tu=r$ and $ft=r'v$. Then $t(us)=1$ and $v(us)=ws=s'f$, so $f$ is a retract of $v$. The class $\mathrm{Fib}\cap\mathcal W=\operatorname{rlp}(\mathrm{Cof})$ is closed under retracts by {prf:ref}`prop-lifting-closure`. Hence $f\in\mathcal W$.

In general we write $f=qj$ with $j\colon A\to C$ in $\mathrm{Cof}\cap\mathcal W$ and $q\colon C\to B$ in $\mathrm{Fib}$. We form the pushout

$$
\begin{array}{ccc}
A&\xrightarrow{\;s\;}&A'\\
{\scriptstyle j}\downarrow&&\downarrow{\scriptstyle j'}\\
C&\xrightarrow{\;\sigma\;}&C'
\end{array}
$$

By {prf:ref}`prop-lifting-closure` we have $j'\in\mathrm{Cof}\cap\mathcal W$. Since $s'qj=s'f=ws$, there is $w'\colon C'\to B'$ with $w'j'=w$ and $w'\sigma=s'q$. Since $jrs=j$, there is $\rho\colon C'\to C$ with $\rho j'=jr$ and $\rho\sigma=1$. Moreover $q\rho=r'w'$, because $q\rho j'=qjr=fr=r'w=r'w'j'$ and $q\rho\sigma=q=r's'q=r'w'\sigma$. So $q$ is a retract of $w'$. The two-out-of-three property gives $w'\in\mathcal W$. By the first case $q\in\mathcal W$, and so $f=qj\in\mathcal W$.
:::

:::{prf:corollary} Lifting characterisation of the classes of a model structure
:label: cor-model-category-lifting

Let $\mathcal C$ be a model category.

1. A morphism is a cofibration if and only if it has the left lifting property with respect to all trivial fibrations, and it is a trivial cofibration if and only if it has the left lifting property with respect to all fibrations.
1. A morphism is a fibration if and only if it has the right lifting property with respect to all trivial cofibrations, and it is a trivial fibration if and only if it has the right lifting property with respect to all cofibrations.
1. The cofibrations and the trivial cofibrations are closed under composition, transfinite composition, pushouts, coproducts, and retracts. The fibrations and the trivial fibrations are closed under composition, pullbacks, products, and retracts. All isomorphisms belong to these four classes, and hence they are weak equivalences.
1. Any two of the three classes of the model structure determine the third one. A morphism is a weak equivalence if and only if it is a composite $pi$ of a trivial cofibration $i$ and a trivial fibration $p$.

:::

:::{prf:proof}
The first two parts say that the two pairs in {prf:ref}`prop-model-structure-factorisation-systems` are weak factorisation systems. The third part follows from them by {prf:ref}`prop-lifting-closure`.

For the last part, let $f$ be a weak equivalence. We write $f=pi$ with a trivial cofibration $i$ and a fibration $p$. Then $p$ is a weak equivalence by the two-out-of-three property. Conversely, a composite of two weak equivalences is a weak equivalence. By the first two parts, the trivial cofibrations are determined by the fibrations, and the trivial fibrations are determined by the cofibrations. So the cofibrations and the fibrations together determine the weak equivalences. The first two parts also show that the weak equivalences and the cofibrations together determine the fibrations, and that the weak equivalences and the fibrations together determine the cofibrations.
:::

:::{prf:proposition} Elementary examples of model structures
:label: prop-elementary-model-structures

Let $\mathcal C$ be a category with finite limits and finite colimits.

1. There is a model structure on $\mathcal C$ in which the weak equivalences are the isomorphisms and every morphism is a cofibration and a fibration.
1. If $(\mathcal L,\mathcal R)$ is a weak factorisation system in $\mathcal C$, then there is a model structure on $\mathcal C$ in which every morphism is a weak equivalence, the cofibrations are the elements of $\mathcal L$, and the fibrations are the elements of $\mathcal R$.

In particular, there is a model structure in which the fibrations are the isomorphisms and every morphism is a cofibration and a weak equivalence, and there is one in which the cofibrations are the isomorphisms and every morphism is a fibration and a weak equivalence.
:::

:::{prf:proof}
Let $\mathcal A$ be the class of all morphisms and $\mathcal J$ the class of the isomorphisms. Isomorphisms have both lifting properties with respect to every morphism, and a morphism with the left lifting property with respect to itself is an isomorphism, by {prf:ref}`prop-lifting-galois`(4). Hence $\operatorname{llp}(\mathcal A)=\mathcal J=\operatorname{rlp}(\mathcal A)$ and $\operatorname{llp}(\mathcal J)=\mathcal A=\operatorname{rlp}(\mathcal J)$. Every morphism $f$ is equal to $f\circ1$ and to $1\circ f$. So $(\mathcal A,\mathcal J)$ and $(\mathcal J,\mathcal A)$ are weak factorisation systems.

We apply {prf:ref}`prop-model-structure-factorisation-systems`. In (1) the two pairs are $(\mathcal J,\mathcal A)$ and $(\mathcal A,\mathcal J)$, and the isomorphisms have the two-out-of-three property. In (2) both pairs are $(\mathcal L,\mathcal R)$. The last statement is (2) for the pairs $(\mathcal A,\mathcal J)$ and $(\mathcal J,\mathcal A)$.
:::

## Constructions of model structures

:::{prf:proposition} Opposite model category
:label: prop-opposite-model-category

Let $\mathcal C$ be a model category. The opposite category $\mathcal C^{\mathrm{op}}$ is a model category whose weak equivalences, cofibrations, and fibrations are the weak equivalences, the fibrations, and the cofibrations of $\mathcal C$, respectively.
:::

:::{prf:proof}
Finite limits in $\mathcal C^{\mathrm{op}}$ are finite colimits in $\mathcal C$, and conversely. The axioms on two out of three and on retracts are the same for $\mathcal C$ and for $\mathcal C^{\mathrm{op}}$. By {prf:ref}`prop-lifting-galois`(1) the two lifting axioms are exchanged. The two factorisation axioms are exchanged too, since a factorisation $f=pi$ in $\mathcal C$ is a factorisation of $f$ in $\mathcal C^{\mathrm{op}}$ with $p$ as the first morphism and $i$ as the second one.
:::

So every statement on model categories has a dual one, in which cofibrations and fibrations exchange their roles.

:::{prf:proposition} Slice model categories
:label: prop-slice-model-category

Let $S$ be an object of a model category $\mathcal C$. Let $\mathcal C/S$ be the category whose objects are the morphisms of $\mathcal C$ with codomain $S$ and whose morphisms from $x\colon X\to S$ to $y\colon Y\to S$ are the morphisms $f\colon X\to Y$ with $yf=x$. Let $S\backslash\mathcal C$ be the category whose objects are the morphisms with domain $S$ and whose morphisms from $x\colon S\to X$ to $y\colon S\to Y$ are the morphisms $f\colon X\to Y$ with $fx=y$. Both of them are model categories in which a morphism is a weak equivalence, a cofibration, or a fibration if and only if it is one in $\mathcal C$.
:::

:::{prf:proof}
We consider $\mathcal C/S$. The identity of $S$ is a terminal object, a pullback $X\times_SY$ with its morphism to $S$ is a product of $x$ and $y$, and an equaliser in $\mathcal C$ of two morphisms from $x$ to $y$ is an equaliser in $\mathcal C/S$ with the morphism to $S$ induced by $x$. So $\mathcal C/S$ has finite limits by {prf:ref}`thm-limits-products-equalisers`. Let $X_\bullet$ be a finite diagram in $\mathcal C/S$. The morphisms to $S$ induce a morphism to $S$ from a colimit in $\mathcal C$ of the objects $X_j$, and this is a colimit in $\mathcal C/S$. In fact, let $(f_j)$ be a cocone with vertex $t\colon T\to S$ in $\mathcal C/S$. The morphism $f\colon\operatorname{colim}_jX_j\to T$ that it induces satisfies $tf=c$, where $c$ is the morphism to $S$, because both sides agree on every $X_j$.

A commutative diagram in $\mathcal C/S$ is one in $\mathcal C$, so the axioms on two out of three and on retracts hold. Let $i\colon A\to B$ and $p\colon X\to Y$ be morphisms of $\mathcal C/S$, and let $h\colon B\to X$ be a lift in $\mathcal C$ in a square of $\mathcal C/S$ from $i$ to $p$ with lower side $v\colon B\to Y$. If $x$, $y$, and $b$ are the morphisms from $X$, $Y$, and $B$ to $S$, then $xh=yph=yv=b$. So $h$ is a lift in $\mathcal C/S$. If a morphism $f$ from $x$ to $y$ has a factorisation $f=pi$ in $\mathcal C$ through an object $Z$, then $yp\colon Z\to S$ is an object of $\mathcal C/S$ and both $i$ and $p$ are morphisms of $\mathcal C/S$. So the axioms on liftings and factorisations hold.

The category $S\backslash\mathcal C$ is the opposite of $\mathcal C^{\mathrm{op}}/S$. So the statement for it follows by {prf:ref}`prop-opposite-model-category`.
:::

:::{prf:proposition} Transport of a model structure along an equivalence
:label: prop-transport-model-structure

Let $F\colon\mathcal C\to\mathcal D$ be an equivalence of categories, and let $\mathcal D$ be a model category. Then $\mathcal C$ is a model category in which a morphism $f$ is a weak equivalence, a cofibration, or a fibration if and only if $F(f)$ is one in $\mathcal D$.
:::

:::{prf:proof}
The category $\mathcal C$ has finite limits and finite colimits, since they are invariant under equivalence ({prf:ref}`rem-equivalence-invariance`). A functor preserves composites and retracts, so the axioms on two out of three and on retracts hold.

By {prf:ref}`thm-equivalence-criterion` the functor $F$ is fully faithful and essentially surjective. Consider a square in $\mathcal C$ from $i\colon A\to B$ to $p\colon X\to Y$. A lift in its image under $F$ is $F(h)$ for a morphism $h\colon B\to X$, and $h$ is a lift in the given square because $F$ is faithful. So the lifting axioms hold. Let $f\colon X\to Y$ be a morphism of $\mathcal C$, and let $F(f)=pi$ be a factorisation in $\mathcal D$ through an object $E$. There are an object $Z$ of $\mathcal C$ and an isomorphism $a\colon E\to F(Z)$. Since $F$ is full, $ai=F(i')$ and $pa^{-1}=F(p')$ for morphisms $i'\colon X\to Z$ and $p'\colon Z\to Y$, and $p'i'=f$ since $F$ is faithful. By {prf:ref}`cor-model-category-lifting`(3) the four classes that occur in the factorisation axioms contain the isomorphisms and are closed under composition. So $F(i')$ and $F(p')$ belong to the same classes as $i$ and $p$.
:::

The next statement is useful when a model structure is constructed. It says that one of the two lifting axioms follows from the other one and from closure properties of the cofibrations.

:::{prf:proposition} Joyal's trick
:label: prop-joyal-trick

Let $\mathcal C$ be a category with pushouts, and let $\mathcal W$, $\mathrm{Cof}$, and $\mathrm{Fib}$ be classes of morphisms of $\mathcal C$ with the following properties.

1. The class $\mathcal W$ has the two-out-of-three property of {prf:ref}`def-model-category`(1).
1. The class $\mathrm{Cof}$ is closed under composition and pushouts.
1. Every morphism is a composite $pi$ with $i\in\mathrm{Cof}$ and $p\in\mathrm{Fib}\cap\mathcal W$.
1. Every element of $\mathrm{Cof}\cap\mathcal W$ has the left lifting property with respect to every element of $\mathrm{Fib}$.

Then every element of $\mathrm{Cof}$ has the left lifting property with respect to every element of $\mathrm{Fib}\cap\mathcal W$.
:::

:::{prf:proof}
Let $i\colon A\to B$ be an element of $\mathrm{Cof}$ and $p\colon X\to Y$ an element of $\mathrm{Fib}\cap\mathcal W$, and let $u\colon A\to X$ and $v\colon B\to Y$ be morphisms with $pu=vi$. We form the pushout

$$
\begin{array}{ccc}
A&\xrightarrow{\;u\;}&X\\
{\scriptstyle i}\downarrow&&\downarrow{\scriptstyle j}\\
B&\xrightarrow{\;k\;}&P
\end{array}
$$

and we let $q\colon P\to Y$ be the morphism with $qj=p$ and $qk=v$. We write $q=p'i'$ with $i'\colon P\to Z$ in $\mathrm{Cof}$ and $p'\colon Z\to Y$ in $\mathrm{Fib}\cap\mathcal W$. Then $i'j$ belongs to $\mathrm{Cof}$ by (2), and it belongs to $\mathcal W$ by (1), since $p'i'j=p$. So by (4) there is a lift in the square

$$
\begin{array}{ccc}
X&\xrightarrow{\;1\;}&X\\
{\scriptstyle i'j}\downarrow&&\downarrow{\scriptstyle p}\\
Z&\xrightarrow{\;p'\;}&Y
\end{array}
$$

that is, a morphism $l\colon Z\to X$ with $li'j=1$ and $pl=p'$. We put $h=li'k\colon B\to X$. Then $hi=li'ki=li'ju=u$ and $ph=p'i'k=qk=v$. So $h$ is a lift in the given square.
:::

By {prf:ref}`prop-lifting-galois`(1) there is a dual statement. If $\mathcal C$ has pullbacks, if $\mathcal W$ has the two-out-of-three property, if $\mathrm{Fib}$ is closed under composition and pullbacks, and if every morphism is a composite of an element of $\mathrm{Cof}\cap\mathcal W$ and an element of $\mathrm{Fib}$, then the lifting property for $\mathrm{Cof}$ and $\mathrm{Fib}\cap\mathcal W$ implies the one for $\mathrm{Cof}\cap\mathcal W$ and $\mathrm{Fib}$.

## Cofibrant and fibrant objects

:::{prf:definition} Cofibrant and fibrant objects
:label: def-cofibrant-fibrant-object

An object $X$ of a model category $\mathcal C$ is *cofibrant* if the morphism $\emptyset\to X$ from the initial object is a cofibration. It is *fibrant* if the morphism $X\to*$ to the terminal object is a fibration. It is *bifibrant* if it is both cofibrant and fibrant. We write $\mathcal C_{\mathrm c}$, $\mathcal C_{\mathrm f}$, and $\mathcal C_{\mathrm{cf}}$ for the full subcategories of $\mathcal C$ on the cofibrant, the fibrant, and the bifibrant objects.

A *cofibrant replacement* of $X$ is a trivial fibration $X'\to X$ with a cofibrant object $X'$. A *fibrant replacement* of $X$ is a trivial cofibration $X\to X'$ with a fibrant object $X'$.
:::

:::{prf:proposition} Properties of cofibrant and fibrant objects
:label: prop-cofibrant-fibrant-objects

Let $\mathcal C$ be a model category.

1. If $X$ is cofibrant and $X\to Y$ is a cofibration, then $Y$ is cofibrant. If $Y$ is cofibrant, then the morphism $X\to X\sqcup Y$ is a cofibration for every object $X$. So the coproduct of two cofibrant objects is cofibrant.
1. If $Y$ is fibrant and $X\to Y$ is a fibration, then $X$ is fibrant. If $Y$ is fibrant, then the projection $X\times Y\to X$ is a fibration for every object $X$. So the product of two fibrant objects is fibrant.
1. Every object has a cofibrant replacement and a fibrant replacement. The fibrant replacements of a cofibrant object and the cofibrant replacements of a fibrant object are bifibrant.
1. Let $f\colon X\to Y$ be a morphism. If $p\colon X'\to X$ and $q\colon Y'\to Y$ are cofibrant replacements, then there is a morphism $f'\colon X'\to Y'$ with $qf'=fp$. If $i\colon X\to X'$ and $j\colon Y\to Y'$ are fibrant replacements, then there is a morphism $f'\colon X'\to Y'$ with $f'i=jf$. In both cases $f'$ is a weak equivalence if and only if $f$ is one.

:::

:::{prf:proof}
By {prf:ref}`prop-opposite-model-category` it suffices to prove the statements on cofibrant objects and cofibrant replacements. We use the closure properties of cofibrations in {prf:ref}`cor-model-category-lifting`(3).

(1) The morphism $\emptyset\to Y$ is the composite of the cofibrations $\emptyset\to X$ and $X\to Y$. For every $X$, the morphism $X\to X\sqcup Y$ is a pushout of $\emptyset\to Y$. If $X$ is cofibrant too, then the first statement applies to $X\to X\sqcup Y$.

(3) A factorisation of $\emptyset\to X$ as a cofibration $\emptyset\to X'$ followed by a trivial fibration $X'\to X$ gives a cofibrant replacement. If $X$ is fibrant, then $X'$ is fibrant by (2).

(4) The cofibration $\emptyset\to X'$ has the left lifting property with respect to the trivial fibration $q$. This gives $f'$ with $qf'=fp$. Since $p$ and $q$ are weak equivalences, the two-out-of-three property shows that $f'$ is a weak equivalence if and only if $qf'=fp$ is one, and if and only if $f$ is one.
:::

:::{prf:proposition} Brown factorisation
:label: prop-brown-factorisation

Let $f\colon X\to Y$ be a morphism of a model category.

1. If $X$ and $Y$ are cofibrant, then $f=pi$ with a cofibration $i\colon X\to Z$ and a trivial fibration $p\colon Z\to Y$ such that there is a trivial cofibration $s\colon Y\to Z$ with $ps=1_Y$.
1. If $X$ and $Y$ are fibrant, then $f=pi$ with a trivial cofibration $i\colon X\to Z$ and a fibration $p\colon Z\to Y$ such that there is a trivial fibration $r\colon Z\to X$ with $ri=1_X$.

If $f$ is a weak equivalence, then the cofibration $i$ in (1) and the fibration $p$ in (2) are weak equivalences too.
:::

:::{prf:proof}
(1) We factor $(f,1_Y)\colon X\sqcup Y\to Y$ as a cofibration $k\colon X\sqcup Y\to Z$ followed by a trivial fibration $p$. Let $i$ and $s$ be the composites of $k$ with the morphisms $X\to X\sqcup Y$ and $Y\to X\sqcup Y$, which are cofibrations by {prf:ref}`prop-cofibrant-fibrant-objects`(1). Then $i$ and $s$ are cofibrations by {prf:ref}`cor-model-category-lifting`, and we have $pi=f$ and $ps=1_Y$. Since $p$ and $1_Y$ are weak equivalences, so is $s$. Part (2) is the dual statement ({prf:ref}`prop-opposite-model-category`). The last statement follows from the two-out-of-three property.
:::

:::{prf:proposition} Ken Brown's lemma
:label: prop-ken-brown-lemma

Let $F\colon\mathcal C\to\mathcal D$ be a functor from a model category to a category $\mathcal D$, and let $\mathcal W$ be a class of morphisms of $\mathcal D$ that contains all identities and has the two-out-of-three property.

1. If $F$ takes the trivial cofibrations between cofibrant objects to elements of $\mathcal W$, then it takes all weak equivalences between cofibrant objects to elements of $\mathcal W$.
1. If $F$ takes the trivial fibrations between fibrant objects to elements of $\mathcal W$, then it takes all weak equivalences between fibrant objects to elements of $\mathcal W$.

:::

:::{prf:proof}
Let $f\colon X\to Y$ be a weak equivalence between cofibrant objects, and let $f=pi$ and $s$ be as in {prf:ref}`prop-brown-factorisation`(1). The object $Z$ is cofibrant by {prf:ref}`prop-cofibrant-fibrant-objects`(1), since $i$ is a cofibration. So $F(i)$ and $F(s)$ belong to $\mathcal W$. Since $F(p)F(s)$ is an identity, $F(p)$ belongs to $\mathcal W$ too, and so does $F(f)=F(p)F(i)$. The second part is the dual statement ({prf:ref}`prop-opposite-model-category`).
:::

% history

Quillen introduced model categories in 1967 (Section I.1, Definition 1 of {cite}`Quillen1967`). In
the original definition a category is a model category under weaker axioms, and it is called
closed if the cofibrations, the fibrations, and the weak equivalences are determined by lifting
properties. Quillen shows that a model category is closed if and only if the three classes are
closed under retracts (Section I.5, Proposition 2 of {cite}`Quillen1967`). Goerss and Jardine keep
the word “closed” and five axioms, with finite limits and colimits (Section II.1 of
{cite}`GoerssJardine2009`). Hovey writes in 1999 that recent authors have considered only closed
model categories, and drops the word. Hovey also requires all small limits and colimits, makes the
factorisations functorial and part of the structure, and attributes the first changes to Kan
(Section 1.1, p. 3 of {cite}`Hovey1999`).

Joyal and Tierney define a model structure on a category with finite limits and colimits by the
two weak factorisation systems (Definition 7.7 of {cite}`JoyalTierney2007`), and prove that the
weak equivalences are then closed under retracts (Proposition 7.8 of {cite}`JoyalTierney2007`).
Riehl says that this definition is perhaps first due to them (Section 11.3 of {cite}`Riehl2014`).
It is also the definition in the books of Riehl (Definition 11.3.1 of {cite}`Riehl2014`), of
Cisinski (Definition 2.2.1 of {cite}`Cisinski2019`), and of Riehl and Verity (Definition C.3.1 of
{cite}`RiehlVerity2022`). Joyal and Tierney attribute the lemma on functors that preserve trivial
cofibrations to Ken Brown (Lemma 7.10 of {cite}`JoyalTierney2007`), and it is called Ken Brown's
lemma by Hovey, Riehl, and Cisinski (Lemma 1.1.12 of {cite}`Hovey1999`; Lemma 11.3.14 of
{cite}`Riehl2014`; Proposition 2.2.7 of {cite}`Cisinski2019`).

% formalisation-note

In Mathlib, model categories are treated in the folder `AlgebraicTopology/ModelCategory` by Joël Riou. The definition there has finite limits and colimits and factorisations that need not be functorial. The slice categories are in the file `Over.lean`, the transport along an equivalence is in `Transport.lean`, and the statement that is called Joyal's trick there is in `JoyalTrick.lean`. The two factorisations of {prf:ref}`prop-brown-factorisation` are in the file `BrownLemma.lean`. Ken Brown's lemma for functors and the elementary examples are not formalised in Mathlib.
