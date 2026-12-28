(sec-simplicial-pairings)=
# Pairings and strong anodyne extensions

An inclusion of simplicial sets that is built by filling horns, step by step, is a strong anodyne extension. Filling a horn adds exactly two nondegenerate simplices, namely the new simplex and its missing facet. So such an inclusion pairs the nondegenerate simplices that it adds, and the pairs alone show whether it can be built in this way.

For example, let $n\geq1$, and consider the inclusion of the vertex $0$ into $\Delta[n]$. The nondegenerate simplices of $\Delta[n]$ correspond to the nonempty subsets $T$ of $\{0,\dots,n\}$. If $T\neq\{0\}$, then we pair $T\setminus\{0\}$ with $T\cup\{0\}$. If we add these pairs in the order of the size of $T\setminus\{0\}$, then every step fills horns, and in the end we have $\Delta[n]$.

This page contains the following statements.

* {prf:ref}`def-strong-anodyne-extension` introduces strong anodyne extensions.
* {prf:ref}`def-simplicial-pairing` introduces pairings and the ancestral relation.
* {prf:ref}`prop-pairing-rank` characterises regular pairings by rank functions.
* {prf:ref}`thm-pairing-strong-anodyne` shows that the strong anodyne extensions are the inclusions with a regular pairing.
* {prf:ref}`prop-cone-pairing` gives a pairing for subsets of a standard simplex that are cones.
* {prf:ref}`prop-horn-boundary-pairing` gives a pairing for the product of a horn and a boundary.

We use the notation of {prf:ref}`def-simplicial-set` and {prf:ref}`def-simplicial-subset`, and we call the inclusions $\Lambda_k[n]\to\Delta[n]$ with $n\geq1$ and $0\leq k\leq n$ *horn inclusions*. A *face* of a simplex $w$ of a simplicial set is an element of $\langle w\rangle$. If $w$ is nondegenerate of dimension $m$ and $x$ is a nondegenerate face of $w$, then $x=\theta^*w$ for an injective map $\theta$, by {prf:ref}`prop-simplex-category-image-factorisation` and {prf:ref}`thm-eilenberg-zilber-lemma`. So $x=w$, or the dimension of $x$ is less than $m$.

## Pairings

:::{prf:definition} Strong anodyne extension
:label: def-strong-anodyne-extension

A simplicial map is a *strong anodyne extension* if it is a relative $\mathcal J$-cell complex for the set $\mathcal J$ of the horn inclusions, that is, if it is a transfinite composition of pushouts of coproducts of horn inclusions.
:::

By {prf:ref}`thm-anodyne-factorisation` every strong anodyne extension is an anodyne extension, and the anodyne extensions are the retracts of the strong ones. In particular strong anodyne extensions are monomorphisms, and it suffices to consider inclusions of simplicial subsets.

:::{prf:definition} Pairing
:label: def-simplicial-pairing

Let $A$ be a simplicial subset of a simplicial set $X$, and let $M$ be the set of the nondegenerate simplices of $X$ that do not belong to $A$.

1. A *pairing* for $A\subseteq X$ consists of two disjoint sets $M_{\mathrm I}$ and $M_{\mathrm{II}}$ with the union $M$, which can be empty, and a bijection $P\colon M_{\mathrm{II}}\to M_{\mathrm I}$. The elements of $M_{\mathrm I}$ and of $M_{\mathrm{II}}$ are the simplices of *type* $\mathrm I$ and of *type* $\mathrm{II}$.
1. A pairing is *proper* if for every $x\in M_{\mathrm{II}}$ the dimension of $P(x)$ is one more than the dimension of $x$, and there is exactly one index $i$ with $d_iP(x)=x$. We call it the *index* of $x$.
1. The *ancestral relation* of a pairing is the relation $\prec$ on $M_{\mathrm{II}}$ such that $x\prec y$ if and only if $x\neq y$ and $x$ is a face of $P(y)$.
1. A pairing is *regular* if it is proper and its ancestral relation is well-founded.

:::

:::{prf:proposition} Rank functions
:label: prop-pairing-rank

For a proper pairing the following are equivalent.

1. The pairing is regular.
1. There is a function $\rho$ from $M_{\mathrm{II}}$ to the natural numbers with $\rho(x)<\rho(y)$ whenever $x\prec y$.
1. There is a function $\rho$ from $M_{\mathrm{II}}$ to the natural numbers with $\rho(x)<\rho(y)$ whenever $x\prec y$ and $x$ and $y$ have the same dimension.

:::

:::{prf:proof}
Let the pairing be regular. For $y\in M_{\mathrm{II}}$ there are only finitely many $x$ with $x\prec y$, since every nondegenerate face of $P(y)$ is of the form $\theta^*P(y)$ with an injective map $\theta$ ({prf:ref}`thm-eilenberg-zilber-lemma`). So by recursion ({prf:ref}`thm-well-founded-induction`) there is a function $\rho$ with values in the natural numbers such that $\rho(y)$ is the least number that is greater than $\rho(x)$ for all $x\prec y$. This proves (2), and (2) implies (3).

Let $\rho$ be as in (3), and let $S$ be a nonempty subset of $M_{\mathrm{II}}$. Among the elements of $S$ of the smallest dimension $d$ we choose $y$ with the smallest value $\rho(y)$. Suppose that $x\prec y$ for some $x\in S$. Then $x$ is a nondegenerate face of $P(y)$, which has the dimension $d+1$, and $x\neq P(y)$, since $P(y)$ is of type $\mathrm I$. So the dimension of $x$ is at most $d$, and hence it is $d$. This gives $\rho(x)<\rho(y)$, which is a contradiction. So $y$ is a minimal element of $S$, and the ancestral relation is well-founded.
:::

:::{prf:theorem} Strong anodyne extensions and regular pairings
:label: thm-pairing-strong-anodyne

Let $A$ be a simplicial subset of a simplicial set $X$. The inclusion $A\to X$ is a strong anodyne extension if and only if there is a regular pairing for $A\subseteq X$.

More precisely, let a regular pairing be given, let $\rho$ be a function as in {prf:ref}`prop-pairing-rank`(2), and let $X(m)$ be the union of $A$ and the simplicial subsets $\langle P(x)\rangle$ with $x\in M_{\mathrm{II}}$ and $\rho(x)<m$. Then $X(0)=A$, the union of the $X(m)$ is $X$, and for every $m\geq0$ there is a pushout square

$$
\begin{array}{ccc}
\displaystyle\coprod_{\rho(x)=m}\Lambda_{i(x)}[n(x)+1]&\longrightarrow&X(m)\\
\downarrow&&\downarrow\\
\displaystyle\coprod_{\rho(x)=m}\Delta[n(x)+1]&\longrightarrow&X(m+1)
\end{array}
$$

in which $n(x)$ is the dimension of $x$, $i(x)$ is its index, and the lower map is given by the simplices $P(x)$.
:::

:::{prf:proof}
*Simplices outside a horn.* The simplices of $\Delta[n+1]$ outside $\Lambda_i[n+1]$ are the monotone maps whose image is $[n+1]$ or $[n+1]\setminus\{i\}$, that is, the maps $\sigma$ and $\delta_i\circ\sigma$ with a monotone surjection $\sigma$ to $[n+1]$ or $[n]$. For an $(n+1)$-simplex $w$ of $X$ they are mapped to $\sigma^*w$ and to $\sigma^*d_iw$ by the simplicial map $w\colon\Delta[n+1]\to X$.

*From a pairing to a presentation.* Let a regular pairing be given, and let $\rho$ be a function as in {prf:ref}`prop-pairing-rank`(2). Every nondegenerate simplex of $X$ belongs to $A$, or it is of the form $x$ or $P(x)$ with $x\in M_{\mathrm{II}}$. In the last two cases it belongs to $\langle P(x)\rangle$. So $X$ is the union of the $X(m)$. Let $x\in M_{\mathrm{II}}$, $\rho(x)=m$, $n=n(x)$, $i=i(x)$, and $w=P(x)$. We claim that the inverse image of $X(m)$ under the simplicial map $w\colon\Delta[n+1]\to X$ is $\Lambda_i[n+1]$. By {prf:ref}`prop-boundary-union-of-facets`(1) and (3) it is enough to show that $d_jw\in X(m)$ for $j\neq i$ and that $d_iw=x$ does not belong to $X(m)$.

Let $j\neq i$, and let $u$ be the nondegenerate simplex with $d_jw=\sigma^*u$ for a monotone surjection $\sigma$ ({prf:ref}`thm-eilenberg-zilber-lemma`). If $u\in A$, then $d_jw\in X(m)$. Let $u\notin A$. There is $v\in M_{\mathrm{II}}$ with $u=v$ or $u=P(v)$, and $v$ is a face of $u$ and hence of $w$. We have $v\neq x$. Indeed, if $v=x$ and $u=v$, then $\sigma$ is the identity map and $d_jw=x$, which contradicts $j\neq i$, since $i$ is the only index with $d_iw=x$. If $v=x$ and $u=P(v)$, then $u=w$, although the dimension of $u$ is at most $n$. So $v\prec x$ and $\rho(v)<m$. It follows that $u\in\langle P(v)\rangle\subseteq X(m)$, and $d_jw\in X(m)$.

Suppose that $x\in X(m)$. Since $x\notin A$, there is $y\in M_{\mathrm{II}}$ with $\rho(y)<m$ such that $x$ is a face of $P(y)$. Then $x=y$ or $x\prec y$, and so $m=\rho(x)\leq\rho(y)<m$, which is a contradiction. This proves the claim.

By the claim the square in the theorem is defined and commutes, and the simplices of the coproduct of the $\Delta[n(x)+1]$ outside the horns are mapped to simplices outside $X(m)$. They are mapped to the simplices $\sigma^*P(x)$ and $\sigma^*x$ with $\rho(x)=m$ and monotone surjections $\sigma$. These are pairwise different by {prf:ref}`thm-eilenberg-zilber-lemma`, and together with $X(m)$ they are all the simplices of $X(m+1)$. So in every degree the set $X(m+1)$ is the disjoint union of $X(m)$ and of the simplices of the coproduct outside the horns, and the square is a pushout by {prf:ref}`prop-simplicial-limits-colimits`. Hence $A\to X$ is the composition of an $\omega$-sequence of maps that are obtained by attaching $\mathcal J$-cells, for the set $\mathcal J$ of the horn inclusions.

*From a presentation to a pairing.* Let $A\to X$ be a strong anodyne extension. It is the composition of a $\lambda$-sequence whose maps are obtained by attaching $\mathcal J$-cells. For every $\alpha$ the map $X_\alpha\to X$ is the composition of the part of the sequence that begins with $X_\alpha$. So it is a strong anodyne extension, and it is a monomorphism by {prf:ref}`thm-anodyne-factorisation`(3). Therefore we may regard the terms $X_\alpha$ of the sequence as simplicial subsets of $X$ with $X_0=A$ and with union $X$. Let $X_{\alpha+1}$ be obtained from $X_\alpha$ by attaching the simplices $w_s\colon\Delta[n_s+1]\to X_{\alpha+1}$ along the horns $\Lambda_{k_s}[n_s+1]$, for $s$ in a set $S_\alpha$, and let $x_s=d_{k_s}w_s$. By the first paragraph and {prf:ref}`prop-simplicial-limits-colimits` every simplex of $X_{\alpha+1}$ outside $X_\alpha$ can be written in exactly one way as $\sigma^*w_s$ or $\sigma^*x_s$ with $s\in S_\alpha$ and a monotone surjection $\sigma$.

It follows that the nondegenerate simplices of $X_{\alpha+1}$ outside $X_\alpha$ are the simplices $w_s$ and $x_s$. To prove this, let $z$ be one of the simplices $w_s$ and $x_s$, and let $z=\tau^*u$ with a monotone surjection $\tau$ and a nondegenerate simplex $u$. Then $u$ lies outside $X_\alpha$, and so $u$ is of the form $\sigma^*w_t$ or $\sigma^*x_t$. By uniqueness $\sigma\circ\tau$ is an identity map, and hence so is $\tau$. The other simplices outside $X_\alpha$ are of the form $\sigma^*w_s$ or $\sigma^*x_s$ with $\sigma$ not injective, and so they are degenerate. By {prf:ref}`prop-simplicial-subset-degeneracy` the simplices $w_s$ and $x_s$ are nondegenerate in $X$ as well.

Every nondegenerate simplex of $X$ outside $A$ lies in $X_{\alpha+1}$ but not in $X_\alpha$ for exactly one $\alpha$, since $X_\gamma$ is the union of the $X_\alpha$ with $\alpha<\gamma$ if $\gamma$ is a limit ordinal. So we obtain a pairing with $M_{\mathrm{II}}=\{x_s\}$ and $P(x_s)=w_s$. It is proper, because $d_jw_s$ belongs to $X_\alpha$ for $s\in S_\alpha$ and $j\neq k_s$. Now let $x_s\prec x_t$ with $s\in S_\alpha$ and $t\in S_\beta$. Then $x_s$ is a face of $w_t$. The nondegenerate faces of $w_t$ that lie outside $X_\beta$ are $w_t$ and $x_t$, by the first paragraph. Since $x_s\neq x_t$ and $x_s\neq w_t$, we have $x_s\in X_\beta$ and $\alpha<\beta$. By {prf:ref}`cor-ordinal-valued-well-founded` the ancestral relation is well-founded.
:::

## Examples of pairings

:::{prf:proposition} Cones in a standard simplex
:label: prop-cone-pairing

Let $n\geq0$ and $k\in[n]$, and let $A$ be a simplicial subset of $\Delta[n]$ such that $k$ is a vertex of $A$ and such that $\Delta[T\cup\{k\}]\subseteq A$ for all nonempty $T\subseteq[n]$ with $\Delta[T]\subseteq A$. Then the inclusion $A\to\Delta[n]$ is a strong anodyne extension. This applies to the following simplicial subsets.

1. The faces $\Delta[S]$ with $\varnothing\neq S\subseteq[n]$. In particular, the inclusion of a vertex into $\Delta[n]$ is a strong anodyne extension.
1. The unions of the facets $\Delta[[n]\setminus\{j\}]$ with $j\in J$, where $J$ is a nonempty subset of $[n]\setminus\{k\}$.

:::

:::{prf:proof}
By {prf:ref}`prop-nondegenerate-standard-simplices` and {prf:ref}`prop-simplex-faces` the nondegenerate simplices of $\Delta[n]$ outside $A$ correspond to the nonempty subsets $T$ of $[n]$ with $\Delta[T]\not\subseteq A$. Let such a $T$ be of type $\mathrm{II}$ if $k\notin T$ and of type $\mathrm I$ if $k\in T$, and let $P(T)=T\cup\{k\}$ for $T$ of type $\mathrm{II}$. Then $\Delta[P(T)]\not\subseteq A$. If $T$ is of type $\mathrm I$, then $T\neq\{k\}$ and $\Delta[T\setminus\{k\}]\not\subseteq A$, by the assumptions on $A$. So $P$ is a bijection, and we have a proper pairing. If $T'\prec T$, then $T'\subseteq T\cup\{k\}$, $k\notin T'$, and $T'\neq T$, so $T'$ has fewer elements than $T$. The pairing is regular by {prf:ref}`prop-pairing-rank`, and the first statement follows from {prf:ref}`thm-pairing-strong-anodyne`.

In (1) we choose $k\in S$. In (2) the vertex $k$ belongs to $A$, since $J$ is not empty and $k\notin J$. If $\Delta[T]$ is contained in $A$, then some $j\in J$ does not belong to $T$, by {prf:ref}`prop-simplex-faces`, and it does not belong to $T\cup\{k\}$ either.
:::

:::{prf:proposition} Product of a horn and a boundary
:label: prop-horn-boundary-pairing

Let $m\geq1$, $0\leq k\leq m$, and $n\geq0$. There is a regular pairing for the simplicial subset

$$
(\Lambda_k[m]\times\Delta[n])\cup(\Delta[m]\times\partial\Delta[n])
$$

of $\Delta[m]\times\Delta[n]$. So its inclusion into $\Delta[m]\times\Delta[n]$ is a strong anodyne extension. If $0<k<m$, then the pairing can be chosen such that for every simplex $x$ of type $\mathrm{II}$, of dimension $d$, the index of $x$ is neither $0$ nor $d+1$.
:::

:::{prf:proof}
Let $A$ be the simplicial subset in question. By {prf:ref}`prop-nondegenerate-product-simplices` a nondegenerate $d$-simplex $w$ of $\Delta[m]\times\Delta[n]$ is an injective monotone map $w\colon[d]\to[m]\times[n]$. We write $w(t)=(\mu(t),\nu(t))$, and we call $w(0),\dots,w(d)$ the *points* of $w$. The simplex $w$ does not belong to $A$ if and only if the image of $\mu$ contains $[m]\setminus\{k\}$ and $\nu$ is surjective.

*The case $k<m$.* Let $w$ be a nondegenerate simplex outside $A$. Since $k+1$ is a value of $\mu$, there is a smallest index $q=q(w)$ with $\mu(q)=k+1$, and $\mu(t)\leq k$ for $t<q$. Let $w$ be of type $\mathrm I$ if $q\geq1$ and $w(q-1)=(k,\nu(q))$, and of type $\mathrm{II}$ otherwise. For $w$ of type $\mathrm{II}$ let $P(w)$ be the simplex whose points are the points of $w$ and the additional point $(k,\nu(q))$, which is inserted immediately before $w(q)$. This is a nondegenerate simplex. For if $q\geq1$, then $w(q-1)\leq(k,\nu(q))$, and these points are different because $w$ is not of type $\mathrm I$. Clearly $P(w)$ lies outside $A$, it is of type $\mathrm I$, and $d_qP(w)=w$. Conversely, let $w$ be of type $\mathrm I$, and let us omit the point $w(q-1)=(k,\nu(q))$. The result is a simplex $x$ outside $A$, since the first coordinate of this point is $k$ and its second coordinate is also that of $w(q)$. If $q\geq2$, then $w(q-2)\neq(k,\nu(q))$. So $x$ is of type $\mathrm{II}$, and it is the only simplex with $P(x)=w$. Hence $P$ is a bijection. The pairing is proper, because the $d_jw$ are pairwise different for an injective map $w$.

For $x$ of type $\mathrm{II}$ let $\rho(x)$ be the number of the points of $x$ with first coordinate $k+1$. Let $x\prec y$, where $x$ and $y$ have the same dimension, let $q=q(y)$, and let $w=P(y)$. The points $w(q)=(k,\nu)$ and $w(q+1)=(k+1,\nu)$ have the same second coordinate $\nu$, and $w(q+1)$ is the first point of $w$ with first coordinate $k+1$. We have $x=d_jw$ for some $j$. If $j$ were different from $q$ and $q+1$, then these two points would be consecutive points of $x$, and $x$ would be of type $\mathrm I$. If $j=q$, then $x=y$. So $j=q+1$ and $\rho(x)=\rho(y)-1$. By {prf:ref}`prop-pairing-rank` the pairing is regular.

If $k>0$, then $\mu(0)=0<k+1$, because $0$ is a value of $\mu$. So $q\geq1$, and the additional point is neither the first nor the last point of $P(w)$. This is the last statement.

*The case $k=m$.* A pairing for a simplicial subset $B$ of a simplicial set $Y$ is also a pairing for $B^{\mathrm{op}}\subseteq Y^{\mathrm{op}}$, with the same ancestral relation, and one of them is proper if the other is, since $Y$ and $Y^{\mathrm{op}}$ have the same simplices with the opposite numbering of the faces. By {prf:ref}`prop-opposite-standard-simplices` we can apply this to the simplicial subset $(\Lambda_0[m]\times\Delta[n])\cup(\Delta[m]\times\partial\Delta[n])$ of $\Delta[m]\times\Delta[n]$, which has a regular pairing by the first case.

By {prf:ref}`thm-pairing-strong-anodyne` the inclusion of $A$ is a strong anodyne extension.
:::

% history

Gabriel and Zisman, who introduced anodyne extensions, closed the class under retracts (Section
IV.2.1 of {cite}`GabrielZisman1967`). Moss studied the extensions that are obtained without
retracts, called them strong anodyne extensions, and characterised them by regular pairings
(Section 2 of {cite}`Moss2020`). The same paper contains an example of an anodyne extension that
is not strong (Remark 2.3 of {cite}`Moss2020`) and the pairing for the product of a horn and a
boundary (Lemma 2.17 of {cite}`Moss2020`). It uses pairings to show that a simplicial set is
included into its image under a functor of Kan by a strong anodyne extension, and it derives the
model category of simplicial sets from this (Sections 3 and 4 of {cite}`Moss2020`). Moss remarks
that regular pairings are essentially a special case of Forman's discrete vector fields on CW
complexes (Section 1 of {cite}`Moss2020`). Fritsch and Piccinini show that the union of some, but
not all, facets of a standard simplex is included into the simplex by an anodyne extension
(Section 4.5, Example 3, p. 173 of {cite}`FritschPiccinini1990`). Lurie shows that the inclusion
of a vertex into a standard simplex is anodyne (Example 3.1.2.5 of {cite}`Kerodon`).

% formalisation-note

In Mathlib, pairings are formalised by Joël Riou in the folder `AlgebraicTopology/SimplicialSet/AnodyneExtensions`. There a strong anodyne extension is by definition a monomorphism with a regular pairing for its image, and the presentation by horns is constructed in `RelativeCellComplex.lean`. The converse, that every presentation by horns gives a regular pairing, and {prf:ref}`prop-cone-pairing` are not formalised there.
