(sec-complete-uniform-spaces)=
# Complete and totally bounded uniform spaces

A Cauchy filter on a uniform space is a proper filter that contains arbitrarily small sets, and a uniform space is
complete if every Cauchy filter converges ({prf:ref}`def-cauchy-filter`). Completeness can also be tested with
ultrafilters, with nets, and with families of closed sets ({prf:ref}`thm-complete-uniform-criteria`), and with
sequences if the uniformity has a countable fundamental system of entourages
({prf:ref}`thm-sequential-completeness`). A set is totally bounded if it is a finite union of arbitrarily small
sets. The main result is that a set is compact if and only if it is complete and totally bounded
({prf:ref}`thm-compact-uniform`). For pseudometric spaces these notions agree with those of
{prf:ref}`def-cauchy-sequence` and {prf:ref}`def-totally-bounded`.

We use the notation $V\circ W$, $V(x)$, and $V(M)$ of {prf:ref}`def-entourage-base`. Uniform spaces need not be
Hausdorff spaces.

:::{prf:definition} Cauchy filter, complete set
:label: def-cauchy-filter

Let $X$ be a uniform space.

1. Let $V$ be an entourage of $X$. A set $M\subseteq X$ is *$V$-small* if $M\times M\subseteq V$.
1. A *Cauchy filter* on $X$ is a proper filter on $X$ that contains a $V$-small set for every entourage $V$ of
   $X$.
1. A net in $X$ is a *Cauchy net* if the image of its filter of sections is a Cauchy filter. So a sequence
   $(x_n)$ in $X$ is a *Cauchy sequence* if for every entourage $V$ there is $N\in\mathbb{N}$ with $(x_m,x_n)\in V$
   for all $m,n\ge N$.
1. A set $A\subseteq X$ is *complete* if every Cauchy filter on $X$ that contains $A$ converges to a point of
   $A$. The space $X$ is *complete* if the set $X$ is complete, that is, if every Cauchy filter on $X$ converges.

:::

:::{prf:proposition} Cauchy filters
:label: prop-cauchy-filters

Let $X$ and $Y$ be uniform spaces and $\mathcal{F}$ a proper filter on $X$.

1. If $\mathcal{B}$ is a fundamental system of entourages of $X$ and $\mathcal{F}$ contains a $V$-small set for
   every $V\in\mathcal{B}$, then $\mathcal{F}$ is a Cauchy filter. A proper filter that is finer than a Cauchy filter is
   a Cauchy filter.
1. If $\mathcal{F}$ converges, it is a Cauchy filter; in particular the filter of neighbourhoods of a point is one.
   A Cauchy filter converges to each of its cluster points.
1. If $f\colon X\to Y$ is uniformly continuous and $\mathcal{F}$ is a Cauchy filter, then $f_*(\mathcal{F})$ is a
   Cauchy filter.
1. Let $X$ carry the initial uniformity for a family of maps $f_i\colon X\to Y_i$ into uniform spaces. Then
   $\mathcal{F}$ is a Cauchy filter if and only if $(f_i)_*(\mathcal{F})$ is a Cauchy filter for every $i$. In
   particular, for a uniformly inducing map $f\colon X\to Y$, $\mathcal{F}$ is a Cauchy filter if and only if
   $f_*(\mathcal{F})$ is one, and a proper filter on a product of uniform spaces is a Cauchy filter if and only if its
   images under the projections are Cauchy filters.

:::

:::{prf:proof}
(1) If $V\subseteq V'$, every $V$-small set is $V'$-small. This gives the first claim, and the second one is clear.

(2) Let $\mathcal{F}$ converge to $x$, let $V$ be an entourage, and $W$ a symmetric entourage with
$W\circ W\subseteq V$ ({prf:ref}`prop-entourage-bases`). Then $W(x)\in\mathcal{F}$, and $W(x)$ is $V$-small.
Now let $x$ be a cluster point of a Cauchy filter $\mathcal{F}$, let $V$ and $W$ be as before, and let
$M\in\mathcal{F}$ be $W$-small. There is $p\in M\cap W(x)$ ({prf:ref}`prop-cluster-points`). For every $q\in M$
we have $(x,p)\in W$ and $(p,q)\in W$, so $q\in V(x)$. Hence $M\subseteq V(x)$ and $V(x)\in\mathcal{F}$. So
$\mathcal{F}$ converges to $x$.

(3) Let $V$ be an entourage of $Y$ and $M\in\mathcal{F}$ a $(f\times f)^{-1}(V)$-small set. Then $f(M)$ is $V$-small,
and $f(M)\in f_*(\mathcal{F})$.

(4) One direction is (3). Conversely, let $(f_i)_*(\mathcal{F})$ be a Cauchy filter for every $i$. By (1) it is enough
to consider an entourage $V=\bigcap_{k=1}^n(f_{i_k}\times f_{i_k})^{-1}(V_k)$ with entourages $V_k$ of $Y_{i_k}$. Let
$M_k\in(f_{i_k})_*(\mathcal{F})$ be $V_k$-small. Then $\bigcap_{k=1}^nf_{i_k}^{-1}(M_k)$ belongs to $\mathcal{F}$ and
is $V$-small.
:::

:::{prf:theorem} Criteria for completeness
:label: thm-complete-uniform-criteria

Let $X$ be a uniform space and $A\subseteq X$. The following are equivalent:

- (a) $A$ is complete;
- (b) every Cauchy filter on $X$ that contains $A$ has a cluster point in $A$;
- (c) every ultrafilter on $X$ that contains $A$ and is a Cauchy filter converges to a point of $A$;
- (d) every Cauchy net in $A$ converges to a point of $A$;
- (e) the uniform space $A$ is complete for the uniformity induced by $X$.

In particular, $X$ is complete if and only if every Cauchy net in $X$ converges. Moreover, $X$ is complete if and only
if every set $\mathcal{C}$ of closed subsets of $X$ that has the finite intersection property and contains a $V$-small
set for every entourage $V$ has a nonempty intersection.
:::

:::{prf:proof}
(a)$\Rightarrow$(b): A limit of a proper filter is a cluster point of it ({prf:ref}`prop-cluster-points`).
(b)$\Rightarrow$(a) holds because a Cauchy filter converges to its cluster points
({prf:ref}`prop-cauchy-filters`). (a)$\Rightarrow$(c) is clear.

(c)$\Rightarrow$(b): Let $\mathcal{F}$ be a Cauchy filter that contains $A$. It is contained in an ultrafilter
$\mathcal{U}$ ({prf:ref}`lem-ultrafilter-lemma`), which is a Cauchy filter and contains $A$. So $\mathcal{U}$
converges to a point $x\in A$, and $x$ is a cluster point of $\mathcal{F}$ ({prf:ref}`prop-cluster-points`).

(a)$\Rightarrow$(d): The image of the filter of sections of a Cauchy net in $A$ is a Cauchy filter that contains $A$.

(d)$\Rightarrow$(b): Let $\mathcal{F}$ be a Cauchy filter that contains $A$. Let $D$ be the set of the pairs $(M,x)$
with $M\in\mathcal{F}$, $M\subseteq A$, and $x\in M$, with $(M,x)\le(M',x')$ if $M'\subseteq M$. Two elements $(M,x)$
and $(M',x')$ have the upper bounds $(M\cap M',y)$ with $y\in M\cap M'$. Let $f\colon D\to X$ be the net $f(M,x)=x$.
For an entourage $V$ there is a $V$-small set $M\in\mathcal{F}$ with $M\subseteq A$, and $f(M',x')\in M$ for all
$(M',x')\ge(M,x)$. So $f$ is a Cauchy net, and it converges to a point $a\in A$. Let $U$ be a neighbourhood of $a$ and
$N\in\mathcal{F}$. There is $(M,x)\in D$ with $f(M',x')\in U$ for all $(M',x')\ge(M,x)$. For $y\in M\cap N$ we have
$(M\cap N,y)\ge(M,x)$, so $y\in U\cap N$. Hence $a$ is a cluster point of $\mathcal{F}$.

(a)$\Leftrightarrow$(e): Let $\iota\colon A\to X$ be the inclusion. It is uniformly inducing, and
$\mathcal{G}\mapsto\iota_*(\mathcal{G})$ is a bijection from the set of filters on $A$ onto the set of filters on $X$
that contain $A$. It preserves Cauchy filters in both directions ({prf:ref}`prop-cauchy-filters`(4)), and
$\mathcal{G}$ converges to $a\in A$ if and only if $\iota_*(\mathcal{G})$ converges to $a$, because the neighbourhoods
of $a$ in $A$ are the sets $U\cap A$ for neighbourhoods $U$ of $a$ in $X$.

Now let $X$ be complete and $\mathcal{C}$ as in the last claim. The filter generated by $\mathcal{C}$ is proper
({prf:ref}`prop-filter-generation`) and a Cauchy filter. It has a cluster point $x$, and $x\in\overline{C}=C$
for every $C\in\mathcal{C}$. Conversely, let every such set have a nonempty intersection, and let $\mathcal{F}$ be a
Cauchy filter. The set $\mathcal{C}=\{\overline{M}:M\in\mathcal{F}\}$ has the finite intersection property. If $V$ is
a closed entourage and $M\in\mathcal{F}$ is $V$-small, then $\overline{M}\times\overline{M}=\overline{M\times
M}\subseteq V$ ({prf:ref}`prop-product-closure`). As every entourage contains a closed one
({prf:ref}`prop-uniform-topology`), $\mathcal{C}$ contains a $V$-small set for every entourage $V$. A point of
$\bigcap_{M\in\mathcal{F}}\overline{M}$ is a cluster point of $\mathcal{F}$. So (b) holds for $A=X$.
:::

:::{prf:proposition} Subsets, images, and products
:label: prop-complete-uniform-permanence

Let $X$ be a uniform space.

1. If $A\subseteq X$ is complete and $B\subseteq X$ is closed, then $A\cap B$ is complete. In particular, closed
   subsets of a complete space are complete. If $X$ is a Hausdorff space, every complete subset of $X$ is closed.
1. The union of two complete subsets of $X$ is complete, and every compact subset of $X$ is complete.
1. Let $f\colon X\to Y$ be a uniformly inducing map to a uniform space $Y$. A set $A\subseteq X$ is complete if and
   only if $f(A)$ is complete. In particular, if $f$ is also surjective, then $X$ is complete if and only if $Y$ is
   complete.
1. Let $A\subseteq X$ be dense, and let every Cauchy filter on $X$ that contains $A$ converge in $X$. Then $X$ is
   complete.
1. Products of complete uniform spaces are complete. If the product of a family of nonempty uniform spaces is
   complete, all its factors are complete.

:::

:::{prf:proof}
(1) Let $\mathcal{F}$ be a Cauchy filter that contains $A\cap B$. It converges to a point $x\in A$, and
$x\in\overline{B}=B$ ({prf:ref}`prop-closure-filters`). Let $X$ be a Hausdorff space, $A$ complete, and
$x\in\overline{A}$. There is a proper filter that contains $A$ and converges to $x$
({prf:ref}`prop-closure-filters`). It is a Cauchy filter, so it converges to a point $a\in A$. As limits are
unique ({prf:ref}`thm-hausdorff-criteria`), $x=a\in A$.

(2) Let $A$ and $B$ be complete, and let the ultrafilter $\mathcal{U}$ be a Cauchy filter that contains $A\cup B$. It
contains $A$ or $B$ ({prf:ref}`prop-ultrafilter-properties`), so it converges to a point of $A$ or of $B$, and
{prf:ref}`thm-complete-uniform-criteria`(c) applies. If $A$ is compact, every proper filter that contains $A$ has a
cluster point in $A$ ({prf:ref}`thm-compact-criteria`), and {prf:ref}`thm-complete-uniform-criteria`(b) applies.

(3) Let $f(A)$ be complete and $\mathcal{F}$ a Cauchy filter on $X$ that contains $A$. Then $f_*(\mathcal{F})$ is a
Cauchy filter that contains $f(A)$, so it converges to $f(a)$ for some $a\in A$. As $f$ is inducing, every
neighbourhood of $a$ contains $f^{-1}(U)$ for some neighbourhood $U$ of $f(a)$
({prf:ref}`prop-initial-topologies`). So $\mathcal{F}$ converges to $a$. Conversely, let $A$ be complete and
$\mathcal{G}$ a Cauchy filter on $Y$ that contains $f(A)$. The sets $A\cap f^{-1}(M)$ with $M\in\mathcal{G}$ are
nonempty, and they generate a proper filter $\mathcal{F}$ on $X$. The filter $f_*(\mathcal{F})$ is finer than
$\mathcal{G}$, so it is a Cauchy filter, and so is $\mathcal{F}$ ({prf:ref}`prop-cauchy-filters`(4)). Hence
$\mathcal{F}$ converges to a point $a\in A$, and $f_*(\mathcal{F})$ converges to $f(a)$. So $f(a)$ is a cluster point
of the coarser filter $\mathcal{G}$, which converges to it ({prf:ref}`prop-cluster-points`
and {prf:ref}`prop-cauchy-filters`).

(4) Let $\mathcal{F}$ be a Cauchy filter on $X$. For entourages $V,V'$ and $M,M'\in\mathcal{F}$ the set
$V(M)\cap V'(M')$ contains $(V\cap V')(M\cap M')$. So the sets that contain $V(M)$ for an entourage $V$ and some
$M\in\mathcal{F}$ form a filter $\mathcal{G}$. As $M\subseteq V(M)$, it is coarser than $\mathcal{F}$. It is a Cauchy
filter: for an entourage $V$ choose a symmetric entourage $W$ with $W^3\subseteq V$ and a $W$-small set
$M\in\mathcal{F}$. If $p\in W(m)$ and $q\in W(m')$ with $m,m'\in M$, then $(p,m)$, $(m,m')$, and $(m',q)$ belong to
$W$. So $W(M)$ is $V$-small. Each set $V(M)$ is a neighbourhood of the points of the nonempty set $M$, so it meets the
dense set $A$. Hence $\mathcal{G}$ and $A$ generate a proper filter $\mathcal{H}$. It is a Cauchy filter that contains
$A$, and by assumption it converges to a point $x\in X$. So $x$ is a cluster point of $\mathcal{G}$, the filter
$\mathcal{G}$ converges to $x$, and so does the finer filter $\mathcal{F}$.

(5) Let $X=\prod_{i\in I}X_i$ with complete uniform spaces $X_i$, and let $\mathcal{F}$ be a Cauchy filter on $X$. Its
images under the projections are Cauchy filters, so $(\mathrm{pr}_i)_*(\mathcal{F})$ converges to a point $x_i$. Then
$\mathcal{F}$ contains $\mathrm{pr}_i^{-1}(U)$ for every $i$ and every neighbourhood $U$ of $x_i$, and it converges to
$(x_i)_{i\in I}$ ({prf:ref}`prop-product-topology`). Conversely, let $X$ be complete and nonempty, $p\in X$, and
$j\in I$. Let $s\colon X_j\to X$ be the map for which $s(y)$ has the $j$th coordinate $y$ and the $i$th coordinate
$p_i$ for $i\ne j$. If $\mathcal{F}$ is a Cauchy filter on $X_j$, then $s_*(\mathcal{F})$ is a Cauchy filter, because
$s$ is uniformly continuous. It converges to a point $q\in X$, and $\mathcal{F}=(\mathrm{pr}_j\circ s)_*(\mathcal{F})$
converges to $q_j$.
:::

:::{prf:theorem} Completeness by sequences
:label: thm-sequential-completeness

Let $X$ be a uniform space whose uniformity has a countable fundamental system of entourages. Then $X$ is complete if
and only if every Cauchy sequence in $X$ converges. More precisely, let $(U_n)_{n\in\mathbb{N}}$ be a sequence of
entourages, and let every sequence $(x_n)$ in $X$ converge for which $(x_m,x_k)\in U_n$ for all $n\in\mathbb{N}$ and
$m,k\ge n$. Then $X$ is complete.
:::

:::{prf:proof}
If $X$ is complete, Cauchy sequences converge, because the image of the filter of sections of $\mathbb{N}$ is a Cauchy
filter. We prove the second claim, which contains the converse: if $(U_n)$ is a sequence whose terms form a
fundamental system of entourages, the sequences in this claim are Cauchy sequences.

Let $(V_n)_{n\in\mathbb{N}}$ be a sequence whose terms form a fundamental system of entourages, and put
$W_n=U_n\cap V_0\cap\dots\cap V_n$. Let $\mathcal{F}$ be a Cauchy filter on $X$. Choose $W_n$-small sets
$M_n\in\mathcal{F}$ and points $x_n\in M_0\cap\dots\cap M_n$. For $m,k\ge n$ we have $x_m,x_k\in M_n$, so
$(x_m,x_k)\in W_n\subseteq U_n$. By assumption $(x_n)$ converges to a point $x$. We show that $x$ is a cluster point
of $\mathcal{F}$; then $\mathcal{F}$ converges to $x$ ({prf:ref}`prop-cauchy-filters`). Let $M\in\mathcal{F}$
and let $V$ be an entourage. There is $n$ with $V_n\circ V_n\subseteq V$, and there is $m\ge n$ with $x_m\in V_n(x)$.
Let $y\in M\cap M_n$. As $x_m$ and $y$ belong to $M_n$, we have $(x_m,y)\in W_n\subseteq V_n$, and
$y\in(V_n\circ V_n)(x)\subseteq V(x)$. So $V(x)$ meets $M$.
:::

:::{prf:definition} Totally bounded set
:label: def-totally-bounded-uniform

A set $A$ in a uniform space $X$ is *totally bounded*, or *precompact*, if for every entourage $V$ of $X$
there is a finite set $F\subseteq X$ with $A\subseteq V(F)$. The space $X$ is *totally bounded* if the set $X$ is
totally bounded.
:::

The space $X$ is also called *precompact* if its Hausdorff completion is compact, which is equivalent (see
{prf:ref}`prop-uniform-completion-properties`).

:::{prf:proposition} Totally bounded sets
:label: prop-totally-bounded-uniform

Let $X$ be a uniform space and $A\subseteq X$.

1. The following are equivalent: $A$ is totally bounded; for every entourage $V$ the set $A$ is a finite union of
   $V$-small sets; for every entourage $V$ there is a finite set $F\subseteq A$ with $A\subseteq V(F)$. So $A$ is totally
   bounded if and only if the uniform subspace $A$ is totally bounded.
1. Subsets, closures, and finite unions of totally bounded sets are totally bounded.
1. If $A$ is totally bounded and $f\colon X\to Y$ is uniformly continuous, then $f(A)$ is totally bounded. If $X$
   carries the initial uniformity for a family of maps $f_i\colon X\to Y_i$, then $A$ is totally bounded if and only if
   all sets $f_i(A)$ are totally bounded. In particular, a product of nonempty uniform spaces is totally bounded if and
   only if all factors are totally bounded.
1. The following are equivalent: $A$ is totally bounded; every ultrafilter on $X$ that contains $A$ is a Cauchy
   filter; every proper filter on $X$ that contains $A$ is contained in a Cauchy filter.
1. The set of the terms of a Cauchy sequence is totally bounded.

:::

:::{prf:proof}
(1) Let $A$ be totally bounded and $V$ an entourage. Choose a symmetric entourage $W$ with $W\circ W\subseteq V$ and a
finite set $F$ with $A\subseteq W(F)$. The sets $A\cap W(x)$ with $x\in F$ are $V$-small, and their union is $A$. If
$A$ is the union of nonempty $V$-small sets $A_1,\dots,A_n$ and $a_k\in A_k$, then $A_k\subseteq V(a_k)$, so
$A\subseteq V(F)$ for $F=\{a_1,\dots,a_n\}\subseteq A$. The last condition implies that $A$ is totally bounded. The
second condition is the same for $A$ in $X$ and for $A$ in the subspace $A$, whose entourages are the sets
$V\cap(A\times A)$.

(2) For subsets and finite unions this follows from (1). For the closure let $V$ be an entourage. It contains a closed
entourage $W$ ({prf:ref}`prop-uniform-topology`). If $A=A_1\cup\dots\cup A_n$ with $W$-small sets $A_k$, then
$\overline{A}=\overline{A_1}\cup\dots\cup\overline{A_n}$, and $\overline{A_k}\times\overline{A_k}=\overline{A_k\times
A_k}\subseteq W$.

(3) If $V$ is an entourage of $Y$ and $A$ is the union of the $(f\times f)^{-1}(V)$-small sets $A_1,\dots,A_n$, then
$f(A)$ is the union of the $V$-small sets $f(A_1),\dots,f(A_n)$. Now let $X$ carry the initial uniformity and let all
$f_i(A)$ be totally bounded. An entourage of $X$ contains a set $V=\bigcap_{k=1}^n(f_{i_k}\times f_{i_k})^{-1}(V_k)$
with entourages $V_k$ of $Y_{i_k}$. For each $k$ let $\mathcal{P}_k$ be a finite set of $V_k$-small sets with the
union $f_{i_k}(A)$. The sets $A\cap\bigcap_{k=1}^nf_{i_k}^{-1}(P_k)$ with $P_k\in\mathcal{P}_k$ are $V$-small, there
are finitely many of them, and their union is $A$. The last claim follows with $A=X$, since the projections of a
nonempty product are surjective.

(4) Let $A$ be totally bounded, $\mathcal{U}$ an ultrafilter that contains $A$, and $V$ an entourage. One of finitely
many $V$-small sets with the union $A$ belongs to $\mathcal{U}$ ({prf:ref}`prop-ultrafilter-properties`). So
$\mathcal{U}$ is a Cauchy filter. The second condition implies the third one, because every proper filter is contained
in an ultrafilter ({prf:ref}`lem-ultrafilter-lemma`). Suppose that the third condition holds and that $A$ is not
totally bounded. Then there is an entourage $V$ such that $A$ is not contained in a finite union of $V$-small sets. So
the sets $A\setminus P$, where $P$ is a finite union of $V$-small sets, are nonempty. They are closed under finite
intersections, and they generate a proper filter that contains $A$. A Cauchy filter that contains it contains a
$V$-small set $M$ and the set $A\setminus M$, so it contains the empty set. This is a contradiction.

(5) Let $(x_n)$ be a Cauchy sequence and $V$ an entourage. There is $N$ such that $\{x_n:n\ge N\}$ is $V$-small, and
the sets $\{x_n\}$ with $n<N$ are $V$-small.
:::

:::{prf:theorem} Compactness in uniform spaces
:label: thm-compact-uniform

A subset of a uniform space is compact if and only if it is complete and totally bounded.
:::

:::{prf:proof}
Let $X$ be a uniform space. By {prf:ref}`thm-compact-criteria`, a set $A\subseteq X$ is compact if and only if
every ultrafilter that contains $A$ converges to a point of $A$. As convergent ultrafilters are Cauchy filters
({prf:ref}`prop-cauchy-filters`), this holds if and only if every ultrafilter that contains $A$ is a Cauchy
filter and every ultrafilter that contains $A$ and is a Cauchy filter converges to a point of $A$. The first condition
says that $A$ is totally bounded ({prf:ref}`prop-totally-bounded-uniform`(4)), and the second one that $A$ is
complete ({prf:ref}`thm-complete-uniform-criteria`).
:::

:::{prf:corollary} Compact closures
:label: cor-compact-closure-uniform

Let $X$ be a complete uniform space.

1. A set $A\subseteq X$ is totally bounded if and only if $\overline{A}$ is compact.
1. Let $(V_n)_{n\in\mathbb{N}}$ be a sequence of entourages whose terms form a fundamental system of entourages,
   $(x_m)_{m\in\mathbb{N}}$ a sequence in $X$, and $u\colon\mathbb{N}\to\mathbb{N}$ a map. Then the closure of the set
   $$
   \bigcap_{n\in\mathbb{N}}\ \bigcup_{m\le u(n)}V_n(x_m)
   $$
   is compact.

:::

:::{prf:proof}
(1) If $A$ is totally bounded, then so is $\overline{A}$ ({prf:ref}`prop-totally-bounded-uniform`), and
$\overline{A}$ is complete ({prf:ref}`prop-complete-uniform-permanence`). So $\overline{A}$ is compact by
{prf:ref}`thm-compact-uniform`. Conversely, a compact set and its subsets are totally bounded.

(2) Let $K$ be the set in the claim and $V$ an entourage. There is $n$ with $V_n\subseteq V$, and
$K\subseteq V(\{x_0,\dots,x_{u(n)}\})$. So $K$ is totally bounded, and (1) applies.
:::

:::{prf:example}
:label: ex-complete-uniform-spaces

1. A set with the discrete uniformity is complete: a Cauchy filter contains a set $\{x\}$, so it converges to $x$.
   It is totally bounded only if it is finite.
1. Let $X$ be an infinite set with the uniformity of finite partitions ({prf:ref}`ex-uniformities`(3)). Its
   topology is also the discrete topology. This uniform space is totally bounded, since each set $V_\varpi$ gives a
   finite covering of $X$ by $V_\varpi$-small sets. It is not complete, because otherwise the infinite discrete space $X$
   would be compact. For example, every nonprincipal ultrafilter on $X$ is a Cauchy filter that does not converge.
1. A pseudometric space is complete in the sense of {prf:ref}`def-cauchy-sequence` if and only if it is
   complete for its uniformity ({prf:ref}`thm-complete-criteria`). So the space $\mathbb{R}$ is complete, and the
   subspace $\mathbb{Q}$ is not. The totally bounded sets of a pseudometric space are those of
   {prf:ref}`def-totally-bounded`.

:::

% history

Bolzano and Cauchy stated the condition that the terms of a sequence come arbitrarily close to
each other as a criterion for convergence, which Cauchy seems to have thought self-evident; Cauchy
sequences and Cauchy filters are named after it (Historical Note to Chapter II, p. 216 of
{cite}`Bourbaki1989`). Fréchet carried the condition over to abstract spaces in 1906
{cite:p}`Frechet1906`. The histories of complete and of totally bounded metric spaces are in
[](#sec-complete-metric-spaces) and [](#sec-compact-metric-spaces).

Weil introduced complete and totally bounded uniform spaces in a note of 1936, which also
announced that the completion of a Hausdorff uniform space is compact if and only if the space is
totally bounded (p. 1004 of {cite}`Weil1936`). For complete spaces this is a case of
{prf:ref}`thm-compact-uniform`. The proof is in the memoir of 1937, together with the theorem on
closed subspaces of complete spaces (notes to Section 8.3 of {cite}`Engelking1989`). The theorems
on products of complete spaces and of totally bounded spaces were proved by Bourbaki in 1940
({cite}`Bourbaki1940`; notes to Section 8.3 of {cite}`Engelking1989`). In a book of the same year
Tukey stated both for Hausdorff uniform spaces, and left the proofs to the reader (Chapter VII,
3.3 and 3.4, pp. 73–74 of {cite}`Tukey1940`). Cauchy filters use the filters that Cartan had
introduced in 1937 {cite:p}`Cartan1937`.

The text follows Bourbaki (Chapter II, §§3–4 of {cite}`Bourbaki1989`), with Kelley (Chapter 6 of
{cite}`Kelley1975`) for the criteria by closed sets and by sequences, and Engelking (Section 8.3
of {cite}`Engelking1989`) for the criterion by Cauchy nets. The definition of totally bounded sets
by finite sets of points is in the books of Engelking and Kelley. Bourbaki defines precompact
spaces as those with a compact Hausdorff completion, and proves that the two properties agree
(Chapter II, §4, no. 2, Definition 2 and Theorem 3 of {cite}`Bourbaki1989`).

% formalisation-note

Most of the statements are formalised in Mathlib, in the folder `Topology/UniformSpace`: in the files
`Cauchy.lean` (by Johannes Hölzl and Mario Carneiro), `UniformEmbedding.lean` (by Johannes Hölzl, Sébastien
Gouëzel, and Patrick Massot), `Pi.lean` (by Patrick Massot), and `CompleteSeparated.lean` (by Sébastien Gouëzel).
