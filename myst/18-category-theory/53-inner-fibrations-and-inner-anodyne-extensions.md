(sec-inner-fibrations)=
# Inner fibrations and inner anodyne extensions

Inner fibrations are the simplicial maps along which the extension of an inner horn to a simplex can be lifted. They are to quasicategories what Kan fibrations are to Kan complexes, and the inclusions that have the lifting property against all of them are the inner anodyne extensions.

For example, every functor between small categories gives an inner fibration of their nerves, whereas it gives a Kan fibration only under strong assumptions. The inclusion of the chain of the edges from $i-1$ to $i$ into the simplex $\Delta[n]$ is an inner anodyne extension. So every sequence of composable morphisms of a quasicategory can be extended to a simplex.

This page contains the following statements.

* {prf:ref}`def-inner-fibration` introduces inner fibrations, and {prf:ref}`prop-inner-fibration-closure` gives their elementary properties.
* {prf:ref}`def-inner-anodyne-extension` introduces inner anodyne extensions, and {prf:ref}`thm-inner-anodyne-factorisation` is the factorisation of simplicial maps.
* {prf:ref}`def-strong-inner-anodyne-extension` and {prf:ref}`thm-inner-pairings` treat the inner anodyne extensions that are given by pairings.
* {prf:ref}`prop-spine-inner-anodyne` concerns the spine of a simplex.
* {prf:ref}`thm-inner-anodyne-pushout-product` treats products of inner anodyne extensions and inclusions.
* {prf:ref}`thm-inner-fibration-function-complexes` shows that the function complex of the simplicial maps into a quasicategory is a quasicategory.
* {prf:ref}`thm-joyal-composition-criterion` characterises quasicategories by the composition of two morphisms.

We use the notation of {prf:ref}`def-simplicial-set`. The *inner horn inclusions* are the inclusions $\Lambda_k[n]\to\Delta[n]$ with $0<k<n$, and the *boundary inclusions* are the inclusions $\partial\Delta[n]\to\Delta[n]$ with $n\geq0$. Trivial fibrations are the simplicial maps with the right lifting property with respect to the boundary inclusions ({prf:ref}`def-kan-fibration`).

## Inner fibrations

:::{prf:definition} Inner fibration
:label: def-inner-fibration

A simplicial map is an *inner fibration* if it has the right lifting property with respect to all inner horn inclusions.
:::

:::{prf:proposition} Properties of inner fibrations
:label: prop-inner-fibration-closure

1. A simplicial set $X$ is a quasicategory if and only if the map $X\to\Delta[0]$ is an inner fibration.
1. Every Kan fibration is an inner fibration.
1. The class of inner fibrations contains the isomorphisms and is closed under composition, pullbacks, products, and retracts. It is also closed under small filtered colimits in the category of the morphisms of $\mathbf{sSet}$.
1. Let $p\colon E\to B$ be an inner fibration. If $b$ is a vertex of $B$, then the fibre $\{b\}\times_BE$ is a quasicategory. If $B$ is a quasicategory, then so is $E$.
1. A simplicial map $p$ is an inner fibration if and only if $p^{\mathrm{op}}$ is an inner fibration.
1. Let $\mathcal C$ be a small category. A simplicial map $p\colon X\to N\mathcal C$ is an inner fibration if and only if $X$ is a quasicategory. In particular $NF$ is an inner fibration for every functor $F$ between small categories.

:::

:::{prf:proof}
(1) There is exactly one simplicial map from any simplicial set to $\Delta[0]$. So a lift in a square from an inner horn inclusion $\Lambda_k[n]\to\Delta[n]$ to $X\to\Delta[0]$ is the same as an extension of the map $\Lambda_k[n]\to X$. Part (2) is clear from the definitions.

(3) The statements about isomorphisms, composition, pullbacks, products, and retracts follow from {prf:ref}`prop-lifting-closure`. Let $p\colon E\to B$ be the colimit of a filtered diagram of inner fibrations $p_s\colon E_s\to B_s$, and consider a square from an inner horn inclusion $\Lambda_k[n]\to\Delta[n]$ to $p$. The simplicial sets $\Lambda_k[n]$ and $\Delta[n]$ are finite by {prf:ref}`prop-finite-simplicial-sets`. By {prf:ref}`thm-finite-simplicial-sets-compact` there is an index $s$ such that the maps $\Lambda_k[n]\to E$ and $\Delta[n]\to B$ factor through $E_s$ and $B_s$, and after we pass to a larger index the resulting square commutes. A lift in this square gives a lift in the original one.

(4) The map $\{b\}\times_BE\to\{b\}\cong\Delta[0]$ is a pullback of $p$, so it is an inner fibration by (3). If $B$ is a quasicategory, then $E\to B\to\Delta[0]$ is a composite of inner fibrations. In both cases we apply (1).

(5) The rule $X\mapsto X^{\mathrm{op}}$ is an isomorphism from $\mathbf{sSet}$ to itself. By {prf:ref}`prop-opposite-standard-simplices` it exchanges, up to isomorphism, the horn inclusions $\Lambda_k[n]\to\Delta[n]$ and $\Lambda_{n-k}[n]\to\Delta[n]$, and $0<k<n$ if and only if $0<n-k<n$.

(6) The nerve $N\mathcal C$ is a quasicategory by {prf:ref}`thm-nerve-inner-horns`. So $X$ is a quasicategory by (4) if $p$ is an inner fibration. Conversely let $X$ be a quasicategory, and let $u\colon\Lambda_k[n]\to X$ and $v\colon\Delta[n]\to N\mathcal C$ be simplicial maps with $0<k<n$ such that $v$ and $pu$ agree on $\Lambda_k[n]$. Let $h\colon\Delta[n]\to X$ be an extension of $u$. Then $ph$ and $v$ are extensions of $pu$, and they are equal by {prf:ref}`thm-nerve-inner-horns`. So $h$ is a lift.
:::

## Inner anodyne extensions

:::{prf:definition} Inner anodyne extension
:label: def-inner-anodyne-extension

A simplicial map is an *inner anodyne extension* if it has the left lifting property with respect to all inner fibrations.
:::

:::{prf:theorem} Factorisation into an inner anodyne extension and an inner fibration
:label: thm-inner-anodyne-factorisation

Let $\mathcal J$ be the set of the inner horn inclusions.

1. There is a functorial factorisation of the simplicial maps $f$ as $f=pi$, where $i$ is a relative $\mathcal J$-cell complex and $p$ is an inner fibration. The inner anodyne extensions and the inner fibrations form a weak factorisation system.
1. A simplicial map $f$ is an inner anodyne extension if and only if it is a retract of a relative $\mathcal J$-cell complex with the same domain, by a diagram whose morphisms between the domains are identities. The class of inner anodyne extensions is the smallest class of simplicial maps that contains the inner horn inclusions and is closed under coproducts, pushouts, transfinite composition, and retracts.
1. Every inner anodyne extension is an anodyne extension, and in particular a monomorphism. It is bijective on vertices. If $i$ is an inner anodyne extension, then so is $i^{\mathrm{op}}$.
1. There are a functor $X\mapsto X'$ from $\mathbf{sSet}$ to itself with values in the quasicategories and a natural transformation whose components $X\to X'$ are inner anodyne extensions.

:::

:::{prf:proof}
The class of inner fibrations is $\operatorname{rlp}(\mathcal J)$, and the class of inner anodyne extensions is $\operatorname{llp}(\operatorname{rlp}(\mathcal J))$. The horns are finite by {prf:ref}`prop-finite-simplicial-sets`, so $\mathcal J$ permits the small object argument with respect to $\omega$ by {prf:ref}`thm-finite-simplicial-sets-compact`. Now (1) is {prf:ref}`thm-small-object-argument`, and (2) is {prf:ref}`cor-small-object-argument-retracts`.

(3) Every Kan fibration is an inner fibration. So an inner anodyne extension has the left lifting property with respect to all Kan fibrations, that is, it is an anodyne extension. It is a monomorphism by {prf:ref}`thm-anodyne-factorisation`(3). For the second statement let $0<k<n$. The horn $\Lambda_k[n]$ contains all vertices of $\Delta[n]$ by {prf:ref}`prop-boundary-union-of-facets`(1), since $n\geq2$. Colimits of simplicial sets are formed in every degree separately ({prf:ref}`prop-simplicial-limits-colimits`). So the class of the simplicial maps that are bijective on vertices contains $\mathcal J$ and is closed under coproducts, pushouts, transfinite composition, and retracts. By (2) it contains all inner anodyne extensions. The last statement holds because $p$ is an inner fibration if and only if $p^{\mathrm{op}}$ is, by {prf:ref}`prop-inner-fibration-closure`(5).

(4) We apply the factorisation in (1) to the map $X\to\Delta[0]$ and use {prf:ref}`prop-inner-fibration-closure`(1).
:::

:::{prf:definition} Inner pairing and strong inner anodyne extension
:label: def-strong-inner-anodyne-extension

A regular pairing for a simplicial subset $A$ of a simplicial set $X$ is *inner* if for every simplex $x$ of type $\mathrm{II}$, of dimension $d$, the index $i$ of $x$ satisfies $0<i<d+1$.

A simplicial map is a *strong inner anodyne extension* if it is a relative $\mathcal J$-cell complex for the set $\mathcal J$ of the inner horn inclusions, that is, if it is a transfinite composition of pushouts of coproducts of inner horn inclusions.
:::

:::{prf:theorem} Inner anodyne extensions from pairings
:label: thm-inner-pairings

1. Every strong inner anodyne extension is an inner anodyne extension.
1. Let $A$ be a simplicial subset of a simplicial set $X$. The inclusion $A\to X$ is a strong inner anodyne extension if and only if there is an inner regular pairing for $A\subseteq X$.

:::

:::{prf:proof}
(1) This follows from {prf:ref}`thm-inner-anodyne-factorisation`(2).

(2) Let an inner regular pairing for $A\subseteq X$ be given. By {prf:ref}`prop-pairing-rank` there is a function $\rho$ as in {prf:ref}`thm-pairing-strong-anodyne`. The pushout squares of this theorem show that $A\to X$ is the composition of a sequence of pushouts of coproducts of the inclusions $\Lambda_{i(x)}[n(x)+1]\to\Delta[n(x)+1]$, where $n(x)$ is the dimension and $i(x)$ the index of $x$. These are inner horn inclusions, because $0<i(x)<n(x)+1$.

Conversely let $A\to X$ be a strong inner anodyne extension. It is a strong anodyne extension, and the proof of {prf:ref}`thm-pairing-strong-anodyne` constructs a regular pairing from its presentation. The simplices of type $\mathrm I$ are the simplices $w_s$ that are attached along the horns $\Lambda_{k_s}[n_s+1]$, and the simplices of type $\mathrm{II}$ are their faces $d_{k_s}w_s$, of dimension $n_s$ and with the index $k_s$. In our case $0<k_s<n_s+1$, so the pairing is inner.
:::

:::{prf:proposition} The spine of a simplex
:label: prop-spine-inner-anodyne

For every $n\geq1$ the inclusion $\operatorname{Sp}[n]\to\Delta[n]$ is a strong inner anodyne extension. So if $X$ is a quasicategory, then every path of length $n$ in $X$ is the path of an $n$-simplex of $X$.
:::

:::{prf:proof}
By {prf:ref}`prop-nondegenerate-standard-simplices` and {prf:ref}`prop-simplex-faces` the nondegenerate simplices of $\Delta[n]$ outside $\operatorname{Sp}[n]$ correspond to the subsets $S$ of $[n]$ that have at least two elements and are not of the form $\{i-1,i\}$. For such a set let $a(S)$ be its smallest element. Let $S$ be of type $\mathrm I$ if $a(S)+1\in S$, and of type $\mathrm{II}$ otherwise.

For $S$ of type $\mathrm{II}$ let $P(S)=S\cup\{a(S)+1\}$. This is a subset of $[n]$ with at least three elements, since $S$ has an element that is larger than $a(S)+1$. It has the same smallest element as $S$, and it is of type $\mathrm I$. Conversely, let $T$ be of type $\mathrm I$. Then $T$ has at least three elements, because $T\neq\{a(T),a(T)+1\}$, and $T\setminus\{a(T)+1\}$ is of type $\mathrm{II}$. It is the only set $S$ of type $\mathrm{II}$ with $P(S)=T$. So we have a pairing. It is proper, and the index of every simplex of type $\mathrm{II}$ is $1$, because $a(S)+1$ is the second element of $P(S)$. If $S$ has the dimension $d$, that is, if it has $d+1$ elements, then $d\geq1$ and $0<1<d+1$.

Let $\rho(S)=n-a(S)$ for $S$ of type $\mathrm{II}$, and let $S\prec T$, where $S$ and $T$ have the same number of elements. Then $S$ is obtained from $P(T)$ by omitting one element, and this element is not $a(T)+1$, since $S\neq T$. If it were different from $a(T)$, then $S$ would contain $a(T)$ and $a(T)+1$, and it would be of type $\mathrm I$. So the element is $a(T)$, and $a(S)=a(T)+1$. Hence $\rho(S)<\rho(T)$, and the pairing is regular by {prf:ref}`prop-pairing-rank`(3). By {prf:ref}`thm-inner-pairings` the inclusion is a strong inner anodyne extension, and it is an inner anodyne extension.

Let $X$ be a quasicategory. By {prf:ref}`prop-spine-maps` a path of length $n$ in $X$ is the same as a simplicial map $\operatorname{Sp}[n]\to X$. It has an extension to $\Delta[n]$, since $X\to\Delta[0]$ is an inner fibration by {prf:ref}`prop-inner-fibration-closure`(1).
:::

## Products and function complexes

:::{prf:theorem} Products with inner anodyne extensions
:label: thm-inner-anodyne-pushout-product

Let $A\subseteq X$ and $B\subseteq Y$ be simplicial subsets of simplicial sets such that one of the inclusions $A\to X$ and $B\to Y$ is an inner anodyne extension. Then the inclusion

$$
(A\times Y)\cup(X\times B)\longrightarrow X\times Y
$$

is an inner anodyne extension. In particular, if $A\to X$ is an inner anodyne extension, then so is $A\times Y\to X\times Y$ for every simplicial set $Y$.
:::

:::{prf:proof}
By symmetry we may assume that $A\to X$ is an inner anodyne extension. Let $p$ be an inner fibration. For an inclusion $i\colon C\to D$ of a simplicial subset let $\langle i,p\rangle$ be the pullback-hom of {prf:ref}`def-pushout-product` for the product and $\mathbf{Hom}$. Let $j\colon B\to Y$ be the inclusion. By {prf:ref}`prop-simplicial-union-colimit`(1) the pushout-product of $i$ and $j$ is the inclusion

$$
(C\times Y)\cup(D\times B)\longrightarrow D\times Y,
$$

and the pushout-product of $j$ and $i$ is the same map up to the order of the factors. So by {prf:ref}`thm-simplicial-exponential-law` and {prf:ref}`prop-pushout-product-lifting` the following are equivalent: this inclusion has the left lifting property with respect to $p$; the map $j$ has the left lifting property with respect to $\langle i,p\rangle$; the map $i$ has the left lifting property with respect to $\langle j,p\rangle$.

First let $i$ be an inner horn inclusion $\Lambda_k[m]\to\Delta[m]$. If $j$ is a boundary inclusion $\partial\Delta[n]\to\Delta[n]$, then by {prf:ref}`prop-horn-boundary-pairing` there is an inner regular pairing for the domain of the inclusion above, and by {prf:ref}`thm-inner-pairings` the inclusion is an inner anodyne extension. So $\langle i,p\rangle$ has the right lifting property with respect to all boundary inclusions, that is, it is a trivial fibration. By {prf:ref}`prop-simplicial-monomorphisms-saturated`(2) every inclusion $j$ of a simplicial subset has the left lifting property with respect to $\langle i,p\rangle$.

Now let $j\colon B\to Y$ be the given inclusion. We have shown that every inner horn inclusion $i$ has the left lifting property with respect to $\langle j,p\rangle$, so $\langle j,p\rangle$ is an inner fibration. Therefore the inner anodyne extension $A\to X$ has the left lifting property with respect to $\langle j,p\rangle$, and the inclusion of $(A\times Y)\cup(X\times B)$ into $X\times Y$ has the left lifting property with respect to $p$. Since $p$ was an arbitrary inner fibration, this proves the first statement. The last statement is the case $B=\varnothing$.
:::

:::{prf:theorem} Inner fibrations and function complexes
:label: thm-inner-fibration-function-complexes

Let $A$ be a simplicial subset of a simplicial set $X$, and let $p\colon E\to B$ be an inner fibration. Consider the simplicial map

$$
\rho\colon\mathbf{Hom}(X,E)\longrightarrow\mathbf{Hom}(A,E)\times_{\mathbf{Hom}(A,B)}\mathbf{Hom}(X,B)
$$

that is given by the restriction to $A$ and the composition with $p$.

1. The map $\rho$ is an inner fibration. If $A\to X$ is an inner anodyne extension, then $\rho$ is a trivial fibration.
1. The map $\mathbf{Hom}(X,E)\to\mathbf{Hom}(X,B)$ that is given by the composition with $p$ is an inner fibration.
1. If $C$ is a quasicategory, then $\mathbf{Hom}(X,C)$ is a quasicategory. The restriction $\mathbf{Hom}(X,C)\to\mathbf{Hom}(A,C)$ is an inner fibration, and it is a trivial fibration if $A\to X$ is an inner anodyne extension.

:::

:::{prf:proof}
The map $\rho$ is the pullback-hom of the inclusion $A\to X$ and $p$, for the product and $\mathbf{Hom}$. By {prf:ref}`thm-simplicial-exponential-law`, {prf:ref}`prop-pushout-product-lifting`, and {prf:ref}`prop-simplicial-union-colimit`(1) an inclusion $C\to D$ of a simplicial subset has the left lifting property with respect to $\rho$ if and only if the inclusion

$$
(A\times D)\cup(X\times C)\longrightarrow X\times D
$$

has the left lifting property with respect to $p$. By {prf:ref}`thm-inner-anodyne-pushout-product` this is the case for all inner horn inclusions $C\to D$, and if $A\to X$ is an inner anodyne extension, then it is the case for all boundary inclusions $C\to D$. This proves (1).

Part (2) is the case $A=\varnothing$ of (1), because $\mathbf{Hom}(\varnothing,E)$ and $\mathbf{Hom}(\varnothing,B)$ have exactly one simplex in every degree. Part (3) follows from (1) and (2) for the map $C\to\Delta[0]$ and from {prf:ref}`prop-inner-fibration-closure`(1), since $\mathbf{Hom}(X,\Delta[0])\cong\Delta[0]$.
:::

:::{prf:theorem} Quasicategories and the composition of two morphisms
:label: thm-joyal-composition-criterion

A simplicial map $p\colon E\to B$ is an inner fibration if and only if the map

$$
\mathbf{Hom}(\Delta[2],E)\longrightarrow\mathbf{Hom}(\Lambda_1[2],E)\times_{\mathbf{Hom}(\Lambda_1[2],B)}\mathbf{Hom}(\Delta[2],B)
$$

that is given by the restriction and the composition with $p$ is a trivial fibration. In particular, a simplicial set $X$ is a quasicategory if and only if the restriction $\mathbf{Hom}(\Delta[2],X)\to\mathbf{Hom}(\Lambda_1[2],X)$ is a trivial fibration. In this case the fibre of the restriction over every vertex of $\mathbf{Hom}(\Lambda_1[2],X)$ is a contractible Kan complex.
:::

:::{prf:proof}
If $p$ is an inner fibration, then the map in the theorem is a trivial fibration by {prf:ref}`thm-inner-fibration-function-complexes`(1), because $\Lambda_1[2]\to\Delta[2]$ is an inner horn inclusion.

Conversely, let this map be a trivial fibration. By {prf:ref}`prop-simplicial-monomorphisms-saturated`(2) all monomorphisms have the left lifting property with respect to it. As in the proof of {prf:ref}`thm-inner-fibration-function-complexes`, it follows from {prf:ref}`thm-simplicial-exponential-law` and {prf:ref}`prop-pushout-product-lifting` and {prf:ref}`prop-simplicial-union-colimit`(1) that for all $0<k<n$ the inclusion of

$$
C=(\Delta[n]\times\Lambda_1[2])\cup(\Lambda_k[n]\times\Delta[2])
$$

into $\Delta[n]\times\Delta[2]$ has the left lifting property with respect to $p$. By {prf:ref}`prop-lifting-closure` it remains to show that the inclusion $\Lambda_k[n]\to\Delta[n]$ is a retract of this inclusion.

By {prf:ref}`prop-nerve-preorders` monotone maps between the partially ordered sets $[n]$ and $[n]\times[2]$ give simplicial maps between $\Delta[n]$ and $\Delta[n]\times\Delta[2]$. Let $s\colon[n]\to[n]\times[2]$ and $r\colon[n]\times[2]\to[n]$ be the maps with

$$
s(j)=\begin{cases}(j,0)&\text{if }j<k,\\(k,1)&\text{if }j=k,\\(j,2)&\text{if }j>k,\end{cases}\qquad
r(i,j)=\begin{cases}i&\text{if }i<k\text{ and }j=0,\\i&\text{if }i>k\text{ and }j=2,\\k&\text{otherwise.}\end{cases}
$$

Clearly $s$ is monotone and $rs$ is the identity of $[n]$. We show that $r$ is monotone. Let $L$ be the set of the pairs $(i,0)$ with $i<k$ and $U$ the set of the pairs $(i,2)$ with $i>k$. The map $r$ has values smaller than $k$ on $L$, values larger than $k$ on $U$, and the value $k$ elsewhere. If an element of $[n]\times[2]$ is less than or equal to an element of $L$, then it belongs to $L$, and if it is greater than or equal to an element of $U$, then it belongs to $U$. On $L$ and on $U$ the map $r$ is the first projection. So $r$ is monotone.

The map $s$ sends $\Lambda_k[n]$ to $\Lambda_k[n]\times\Delta[2]\subseteq C$, because its first component is the identity. We show that $r$ sends $C$ to $\Lambda_k[n]$. Let $z$ be a simplex of $C$, that is, a monotone map $t\mapsto(\mu(t),\nu(t))$ from some $[q]$ to $[n]\times[2]$. If $\mu$ belongs to $\Lambda_k[n]$, then there is $l\neq k$ in $[n]$ that is not a value of $\mu$. The values of $r\circ z$ are values of $\mu$ or equal to $k$, so $l$ is not a value of $r\circ z$. Now let $\nu$ belong to $\Lambda_1[2]$. If $0$ is not a value of $\nu$, then $z$ has no value in $L$, and all values of $r\circ z$ are at least $k$. So $0$ is not a value of $r\circ z$. If $2$ is not a value of $\nu$, then $n$ is not a value of $r\circ z$ for the same reason. In all cases $r\circ z$ belongs to $\Lambda_k[n]$, since $0\neq k$ and $n\neq k$. Hence $s$ and $r$ show that $\Lambda_k[n]\to\Delta[n]$ is a retract of $C\to\Delta[n]\times\Delta[2]$.

The statement about simplicial sets is the case $B=\Delta[0]$, by {prf:ref}`prop-inner-fibration-closure`(1), since $\mathbf{Hom}(K,\Delta[0])\cong\Delta[0]$ for every simplicial set $K$. The fibre $F$ of a trivial fibration over a vertex is the pullback of the trivial fibration along the simplicial map from $\Delta[0]$ that belongs to this vertex by {prf:ref}`prop-simplicial-yoneda`, so $F\to\Delta[0]$ is a trivial fibration by {prf:ref}`prop-kan-fibration-closure`(2). This is a Kan fibration by {prf:ref}`prop-simplicial-monomorphisms-saturated`(4), so $F$ is a Kan complex, and it is contractible by {prf:ref}`prop-contractible-kan-complexes`.
:::

The fibre over the pair of two composable morphisms $e$ and $e'$ parametrises the simplices $w$ with $d_2w=e$ and $d_0w=e'$. So a composite of two morphisms of a quasicategory is unique up to a contractible space of choices.

% history

Joyal developed the theory of these maps. In the lectures {cite:p}`Joyal2008` they are called mid
fibrations and mid anodyne maps, and they are treated together with the left and the right
fibrations (Chapter 2 of {cite}`Joyal2008`). {prf:ref}`thm-inner-anodyne-factorisation`,
{prf:ref}`thm-inner-anodyne-pushout-product`, and
{prf:ref}`thm-inner-fibration-function-complexes` are Theorems 2.8, 2.17, and 2.18 of
{cite}`Joyal2008`, and {prf:ref}`thm-joyal-composition-criterion` for simplicial sets is
Proposition 2.24 of {cite}`Joyal2008`. The retraction in its proof is taken from (Lemma 2.23 of
{cite}`Joyal2008`). Lurie uses the names that are common today (Definition 2.0.0.3 of
{cite}`Lurie2009`), credits the results to Joyal, and proves that the inclusions of
$(\partial\Delta[m]\times\Delta[2])\cup(\Delta[m]\times\Lambda_1[2])$ into
$\Delta[m]\times\Delta[2]$ generate all inner anodyne extensions (Proposition 2.3.2.1 of
{cite}`Lurie2009`). A detailed account is given in Sections 1.5.6, 1.5.7, and 4.1 of
{cite}`Kerodon`.

Joyal and Tierney quote the weak factorisation system and the statement on the spine of a simplex
from Joyal's work (Propositions 1.11 and 1.12 and Lemma 1.21 of {cite}`JoyalTierney2007`). The
factorisation is a case of the small object argument (Theorem 2.1.14 of {cite}`Hovey1999`). The
results on function complexes are also treated by Riehl (Section 15.2 of {cite}`Riehl2014`) and by
Cisinski (Section 3.2 of {cite}`Cisinski2019`), who proves that the inclusion of the spine is an
inner anodyne extension (Proposition 3.7.4 of {cite}`Cisinski2019`). Riehl and Verity note that
this inclusion is obtained from the inner horn inclusions without retracts (footnote on pp.
539–540 of {cite}`RiehlVerity2022`).

The pairings of {prf:ref}`thm-inner-pairings` are those of [](#sec-simplicial-pairings). The
restriction to inner horns is taken from Mathlib.

% formalisation-note

In Mathlib, inner fibrations are defined in `Quasicategory/InnerFibration.lean`, by Jack McKoen. Inner anodyne extensions and their products are treated in the folder `SimplicialSet/AnodyneExtensions/Inner`, by Jack McKoen and Joël Riou. As in the case of strong anodyne extensions, a strong inner anodyne extension is there by definition a monomorphism with an inner regular pairing for its image. The theorem that the simplicial maps into a quasicategory form a quasicategory was first formalised by McKoen. All these files belong to the folder `AlgebraicTopology`. {prf:ref}`prop-spine-inner-anodyne` and {prf:ref}`thm-joyal-composition-criterion` are not formalised there.
