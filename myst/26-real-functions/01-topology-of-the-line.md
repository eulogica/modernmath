(sec-topology-of-the-line)=
# The topology of the real line

This page collects what is particular to the real line among the topological spaces, groups, and fields: how the integers, the rational numbers, and the irrational numbers lie in it, which subgroups it has, and how its topology determines its algebraic structure.

The integers form a closed discrete set ({prf:ref}`prop-integers-in-line`). The rational and the irrational numbers are dense, and each of the two sets carries the order topology as its subspace topology ({prf:ref}`prop-rationals-irrationals-dense`). Compact sets of rational numbers have no interior points, and so the one-point compactification of $\mathbb{Q}$ is a countable space that is not first countable ({prf:ref}`thm-rationals-one-point`). Fractions with bounded denominators stay away from an irrational number ({prf:ref}`prop-bounded-denominators`). A subgroup of an Archimedean ordered group is dense or cyclic ({prf:ref}`thm-archimedean-subgroups`), and this decides when two real numbers generate a dense subgroup of $\mathbb{R}$. Finally, continuous additive maps between real topological vector spaces are linear if the target is a Hausdorff space ({prf:ref}`thm-continuous-additive-linear`), and the only closed subfields of $\mathbb{C}$ are $\mathbb{R}$ and $\mathbb{C}$ ({prf:ref}`thm-closed-subfields-complex`).

General facts on $\mathbb{R}$ are on other pages: connected sets on [](#sec-connected-spaces), compact sets and suprema on [](#sec-complete-linear-orders), and the completion of $\mathbb{Q}$ on [](#sec-uniform-completion). The extended real numbers are the subject of [](#sec-extended-real-numbers). Subsets of $\mathbb{R}$ and of $\mathbb{C}$ carry the usual metric $|x-y|$ and the subspace topology. For a real number $x$ we denote by $\lfloor x\rfloor$ the greatest integer $n\le x$ and by $\lceil x\rceil$ the least integer $n\ge x$.

:::{prf:proposition} Integers
:label: prop-integers-in-line

1. Every set of integers is closed in $\mathbb{R}$, and its subspace topology is discrete. So the inclusions of the discrete spaces $\mathbb{N}$ and $\mathbb{Z}$ in $\mathbb{R}$ and in $\mathbb{Q}$ are closed embeddings.
1. Let $a\ne0$ be a real number. Every compact subset of $\mathbb{R}$ contains $na$ for only finitely many integers $n$.
1. For $n\in\mathbb{Z}$ and $r\in\mathbb{R}$ the balls of the metric space $\mathbb{Z}$ are
   $$
   \begin{aligned}
   B(n,r)&=\{m\in\mathbb{Z}:\lfloor n-r\rfloor<m<\lceil n+r\rceil\},\\
   B[n,r]&=\{m\in\mathbb{Z}:\lceil n-r\rceil\le m\le\lfloor n+r\rfloor\}.
   \end{aligned}
   $$
   They are finite. So $\mathbb{Z}$ is a proper metric space.

:::

:::{prf:proof}
(1) We have $|m-n|\ge1$ for all integers $m\ne n$, so {prf:ref}`prop-uniformly-discrete` applies to every set of integers in the metric spaces $\mathbb{R}$ and $\mathbb{Q}$.

(2) A compact set is contained in $[-c,c]$ for some $c>0$ by {prf:ref}`prop-bounded-sets`, and $|na|\le c$ holds only if $|n|\le c/|a|$.

(3) For an integer $m$ and a real number $t$ we have $m>t$ if and only if $m>\lfloor t\rfloor$, and $m\ge t$ if and only if $m\ge\lceil t\rceil$. In the same way $m<t$ if and only if $m<\lceil t\rceil$, and $m\le t$ if and only if $m\le\lfloor t\rfloor$. Hence the formulas follow from $B(n,r)=\{m:n-r<m<n+r\}$ and $B[n,r]=\{m:n-r\le m\le n+r\}$. The sets are finite, and finite sets are compact.
:::

:::{prf:proposition} Rational and irrational numbers
:label: prop-rationals-irrationals-dense

Let $A$ be the set $\mathbb{Q}$ of rational numbers or the set $\mathbb{R}\setminus\mathbb{Q}$ of irrational numbers.

1. If $x<y$ are real numbers, there is $a\in A$ with $x<a<y$. So $A$ is dense in $\mathbb{R}$, it is densely ordered, and it has no least and no greatest element.
1. The subspace topology of $A$ is the order topology of $A$.
1. The intervals $(a,b)$ with $a,b\in A$ and $a<b$ form a base of the topology of $\mathbb{R}$. For $A=\mathbb{Q}$ this base is countable.
1. If $S\subseteq\mathbb{R}$ is an interval with more than one point, then $\overline{S\cap A}=\overline{S}$. For example, the closure of $\{a\in A:x<a<y\}$ in $\mathbb{R}$ is $[x,y]$ for all real numbers $x<y$, and the closure of $\{a\in A:a<x\}$ is $(-\infty,x]$.
1. For every real number $x$ there are a strictly increasing sequence and a strictly decreasing sequence in $A$ that converge to $x$ and do not contain $x$.

:::

:::{prf:proof}
(1) Let first $A=\mathbb{Q}$. Choose an integer $n\ge1$ with $n(y-x)>1$, and let $m$ be the least integer with $m>nx$. Then $m\le nx+1<ny$, so $x<\frac mn<y$. Let now $A=\mathbb{R}\setminus\mathbb{Q}$. By the first case there are rational numbers $q$ and $r$ with $x<q<r<y$. The number $q+(r-q)/\sqrt2$ is irrational, because $\sqrt2$ is irrational, and it lies between $q$ and $r$. The remaining claims follow.

(2) This is {prf:ref}`prop-order-topology-subspace`(3), whose hypothesis holds by (1).

(3) Let $U\subseteq\mathbb{R}$ be open and $x\in U$. There is $\varepsilon>0$ with $(x-\varepsilon,x+\varepsilon)\subseteq U$. By (1) there are $a,b\in A$ with $x-\varepsilon<a<x<b<x+\varepsilon$. So $x\in(a,b)\subseteq U$.

(4) Let $x\in S$ and $\varepsilon>0$. Since $S$ is an interval with more than one point, $S\cap(x-\varepsilon,x+\varepsilon)$ contains an interval $(c,d)$ with $c<d$, and this interval contains an element of $A$ by (1). So $x\in\overline{S\cap A}$. Hence $S\subseteq\overline{S\cap A}\subseteq\overline{S}$, and the claim follows.

(5) By (1) there is $a_0\in A$ with $x-1<a_0<x$, and recursively we find $a_n\in A$ with $\max(a_{n-1},x-\frac1{n+1})<a_n<x$ for $n\ge1$. The sequence $(a_n)$ is strictly increasing and converges to $x$. A decreasing sequence is found in the same way.
:::

:::{prf:theorem} Compact sets of rational numbers
:label: thm-rationals-one-point

Let $\mathbb{Q}^{+}=\mathbb{Q}\cup\{\infty\}$ be the one-point compactification of the space $\mathbb{Q}$.

1. Every compact subset of $\mathbb{Q}$ has empty interior in $\mathbb{Q}$. So no point of $\mathbb{Q}$ has a compact neighbourhood in $\mathbb{Q}$, and $\mathbb{Q}$ is not weakly locally compact.
1. Every neighbourhood of $\infty$ in $\mathbb{Q}^{+}$ contains a dense subset of $\mathbb{Q}$. In particular the compact $T_1$ space $\mathbb{Q}^{+}$ is not a Hausdorff space.
1. The point $\infty$ has no countable fundamental system of neighbourhoods in $\mathbb{Q}^{+}$. So the countable space $\mathbb{Q}^{+}$ is not first countable, and it is neither second countable nor metrizable.

:::

:::{prf:proof}
(1) Let $K\subseteq\mathbb{Q}$ be compact, and suppose that $K$ contains a nonempty open subset of $\mathbb{Q}$. Then there are real numbers $x<y$ with $(x,y)\cap\mathbb{Q}\subseteq K$. The set $K$ is compact also as a subset of $\mathbb{R}$, so it is closed in $\mathbb{R}$. By {prf:ref}`prop-rationals-irrationals-dense`(4) it contains $[x,y]$, and so it contains irrational numbers. This is a contradiction.

(2) By {prf:ref}`thm-one-point-compactification`(3) a neighbourhood of $\infty$ contains $\mathbb{Q}\setminus K$ for a compact set $K\subseteq\mathbb{Q}$, and this set is dense in $\mathbb{Q}$ by (1). So a neighbourhood of $\infty$ meets every neighbourhood of $0$. The space $\mathbb{Q}^{+}$ is a $T_1$ space by {prf:ref}`prop-one-point-separation`(2).

(3) Let $(U_n)_{n\ge1}$ be a sequence of neighbourhoods of $\infty$. By (2) there is for every $n\ge1$ a rational number $q_n\in U_n$ with $0<q_n<\frac1n$. The set $K=\{0\}\cup\{q_n:n\ge1\}$ is compact, because every neighbourhood of $0$ contains all but finitely many of the $q_n$, and it is closed in the Hausdorff space $\mathbb{Q}$. So $\mathbb{Q}^{+}\setminus K$ is a neighbourhood of $\infty$. It does not contain $U_n$ for any $n$, since $q_n\in U_n\cap K$. Hence the sets $U_n$ do not form a fundamental system of neighbourhoods of $\infty$. Second countable spaces and metrizable spaces are first countable.
:::

:::{prf:proposition} Fractions with bounded denominators
:label: prop-bounded-denominators

Let $x$ be an irrational number.

1. For every integer $N\ge1$ there is $\varepsilon>0$ such that $|x-\frac pq|\ge\varepsilon$ for all integers $p$ and $q$ with $1\le q\le N$.
1. Let $(p_k)$ and $(q_k)$ be sequences of integers with $q_k\ge1$ such that $\frac{p_k}{q_k}\to x$. Then $q_k\to\infty$.

:::

:::{prf:proof}
(1) For an integer $q\ge1$ the set $\{\frac pq:p\in\mathbb{Z}\}$ is the image of the closed set $\mathbb{Z}$ under the homeomorphism $t\mapsto\frac tq$ of $\mathbb{R}$. So it is closed, and the union of these sets for $q=1,\dots,N$ is closed as well. This union does not contain $x$, so its complement contains $(x-\varepsilon,x+\varepsilon)$ for some $\varepsilon>0$.

(2) Let $N\ge1$ and let $\varepsilon$ be as in (1). For all sufficiently large $k$ we have $|x-\frac{p_k}{q_k}|<\varepsilon$, and so $q_k>N$.
:::

:::{prf:example} Thomae's function
:label: ex-thomae-function

Let $f\colon\mathbb{R}\to\mathbb{R}$ be the function with $f(x)=0$ for irrational $x$ and $f(\frac pq)=\frac1q$ if $p$ and $q$ are coprime integers and $q\ge1$. This function is continuous at every irrational number and discontinuous at every rational number.

Let $x$ be irrational and $N\ge1$, and let $\varepsilon$ be as in {prf:ref}`prop-bounded-denominators`(1). If $|x-y|<\varepsilon$, then $y$ is irrational or a fraction $\frac pq$ in lowest terms with $q>N$. So $0\le f(y)<\frac1N$. Hence $f$ is continuous at $x$. If $x$ is rational, then $f(x)>0$, but every neighbourhood of $x$ contains irrational numbers $y$, for which $f(y)=0$.
:::

:::{prf:theorem} Subgroups of Archimedean ordered groups
:label: thm-archimedean-subgroups

Let $G$ be an abelian group with a linear order for which it is an Archimedean ordered group, for example $G=\mathbb{R}$. Let $G$ carry the order topology, and let $H$ be a subgroup of $G$.

1. The subgroup $H$ is dense in $G$ or cyclic. It is cyclic if and only if there is $e>0$ in $G$ such that no $h\in H$ satisfies $0<h<e$, or $G=\{0\}$.
1. The subgroup $H$ is cyclic if and only if its subspace topology is discrete.
1. If $G\ne\{0\}$ is densely ordered, then $H$ is not both dense and cyclic.

:::

:::{prf:proof}
We may assume that $G\ne\{0\}$. Then $G$ has no least and no greatest element, and the intervals $(a,b)$ with $a<b$ in $G$ form a base of the topology by {prf:ref}`prop-order-topology-base`(1).

Suppose first that there is $e>0$ in $G$ with $H\cap(0,e)=\emptyset$. We show that $H$ is cyclic. Let $H\ne\{0\}$, and let $h>0$ be an element of $H$. If $x<y$ are elements of $H$, then $y-x\in H$ is positive, so $y-x\ge e$. Hence, if $H$ contains $k$ elements in $(0,h]$, then $ke\le h$. Since $G$ is Archimedean, there is $n$ with $h<ne$, so $k<n$. So $H\cap(0,h]$ is finite and not empty. Its least element $g$ is the least positive element of $H$. Let $x\in H$. Because $G$ is Archimedean, there is an integer $m$ with $mg\le x<(m+1)g$. Then $0\le x-mg<g$, and $x-mg\in H$, so $x=mg$. Hence $H$ is generated by $g$.

Suppose now that $H\cap(0,e)\ne\emptyset$ for every $e>0$ in $G$. We show that $H$ is dense. Let $a<c<b$ in $G$. There is $h\in H$ with $0<h<c-a$, and there is an integer $m$ with $mh\le c<(m+1)h$. Then $mh>c-h>a$ and $mh\le c<b$. So $mh\in H\cap(a,b)$, and $H$ meets every nonempty open set.

Moreover, if $H=\{ng:n\in\mathbb{Z}\}$ is cyclic, there is $e>0$ with $H\cap(0,e)=\emptyset$: for $g=0$ every $e>0$ has this property, and otherwise $e=\max(g,-g)$. This completes the proof of (1).

(2) If $H$ is cyclic and $e$ is as in (1), then $H\cap(x-e,x+e)=\{x\}$ for every $x\in H$, so $H$ is discrete. If $H$ is discrete, there are $a<0<b$ in $G$ with $H\cap(a,b)=\{0\}$, and $H$ is cyclic by (1), with $e=b$.

(3) If $H$ is cyclic and $e$ is as in (1), then $(0,e)$ is a nonempty open set that does not meet $H$.
:::

For subgroups of $\mathbb{R}$ see also {prf:ref}`ex-subgroups-of-reals`, and for subgroups of the circle group [](#sec-circle-group).

:::{prf:corollary} Subgroups with two generators
:label: cor-two-generator-subgroups

Let $a$ and $b\ne0$ be real numbers.

1. The subgroup $\mathbb{Z}a+\mathbb{Z}b$ is dense in $\mathbb{R}$ if and only if $\frac ab$ is irrational. If $\frac ab=\frac mn$ with coprime integers $m$ and $n\ge1$, then $\mathbb{Z}a+\mathbb{Z}b=\mathbb{Z}\frac bn$.
1. Let $X$ be a Hausdorff space and $f\colon\mathbb{R}\to X$ a continuous map with $f(t+a)=f(t)=f(t+b)$ for all $t\in\mathbb{R}$. If $\frac ab$ is irrational, then $f$ is constant. If $\frac ab=\frac mn$ as in (1), then $f(t+\frac bn)=f(t)$ for all $t\in\mathbb{R}$.

:::

:::{prf:proof}
(1) Let $H=\mathbb{Z}a+\mathbb{Z}b$. If $\frac ab=\frac mn$ with coprime integers $m$ and $n\ge1$, then $a=m\frac bn$ and $b=n\frac bn$, and there are integers $k$ and $l$ with $km+ln=1$. So $\frac bn=ka+lb$, and $H=\mathbb{Z}\frac bn$ is cyclic. By {prf:ref}`thm-archimedean-subgroups`(3) it is not dense. Conversely, if $H$ is not dense, it is cyclic by {prf:ref}`thm-archimedean-subgroups`(1). Let $c$ be a generator of $H$. Then $a=kc$ and $b=lc$ with integers $k$ and $l$, and $l\ne0$ since $b\ne0$. So $\frac ab=\frac kl$ is rational.

(2) We have $f(t+h)=f(t)$ for all $t\in\mathbb{R}$ and $h\in\mathbb{Z}a+\mathbb{Z}b$. This proves the second claim. If $\frac ab$ is irrational, the continuous map $f$ has the value $f(0)$ on the dense set $\mathbb{Z}a+\mathbb{Z}b$, and so it is constant by {prf:ref}`prop-unique-limits`(1).
:::

:::{prf:proposition} Bounded sets and signs
:label: prop-bounded-real-sets

1. A nonempty set $S\subseteq\mathbb{R}$ is bounded if and only if it has an upper and a lower bound. In this case
   $$
   \operatorname{diam}(S)=\sup S-\inf S.
   $$
   In particular the four intervals with the end points $a<b$ have the diameter $b-a$.
1. Let $\operatorname{sgn}(x)$ be $1$ for $x>0$, $0$ for $x=0$, and $-1$ for $x<0$. The function $\operatorname{sgn}\colon\mathbb{R}\to\mathbb{R}$ is continuous at every $x\ne0$, and it is not continuous at $0$.
1. Let $X$ be a topological space, $C\subseteq X$ a preconnected set, and $f\colon C\to\mathbb{R}$ a continuous function without zeros. Then $\operatorname{sgn}\circ f$ is constant.

:::

:::{prf:proof}
(1) If $d=\operatorname{diam}(S)<\infty$ and $s\in S$, then $S\subseteq[s-d,s+d]$. Conversely, let $u=\sup S$ and $v=\inf S$ be real numbers. Then $|x-y|\le u-v$ for all $x,y\in S$. For $\varepsilon>0$ there are $x,y\in S$ with $x>u-\varepsilon$ and $y<v+\varepsilon$, so $|x-y|>u-v-2\varepsilon$. Hence $\operatorname{diam}(S)=u-v$.

(2) The function is constant on the open sets $(0,\infty)$ and $(-\infty,0)$. At $0$ it has the value $0$, but every neighbourhood of $0$ contains $x$ with $\operatorname{sgn}(x)=1$.

(3) The set $f(C)$ is preconnected, so it is an interval by {prf:ref}`thm-connected-subsets-line`. Since it does not contain $0$, it is contained in $(0,\infty)$ or in $(-\infty,0)$.
:::

:::{prf:theorem} Continuous additive maps are linear
:label: thm-continuous-additive-linear

1. Let $E$ and $F$ be real topological vector spaces, let $F$ be a Hausdorff space, and let $f\colon E\to F$ be an additive map such that the map $t\mapsto f(tx)$ from $\mathbb{R}$ to $F$ is continuous for every $x\in E$. Then $f$ is $\mathbb{R}$-linear. In particular every continuous additive map $E\to F$ is $\mathbb{R}$-linear.
1. Let $F$ be a real topological vector space that is a Hausdorff space. The continuous homomorphisms from the topological group $\mathbb{R}$ to the additive group of $F$ are the maps $t\mapsto tv$ with $v\in F$. For $F=\mathbb{R}$ they are the maps $t\mapsto ct$ with $c\in\mathbb{R}$.
1. On a Hausdorff abelian topological group there is at most one scalar multiplication by real numbers with which it is a real topological vector space.

:::

:::{prf:proof}
(1) Let $x\in E$. The map $g\colon\mathbb{R}\to F$ with $g(t)=f(tx)-tf(x)$ is additive and continuous, and $g(1)=0$. For integers $m$ and $n\ge1$ we have $n\,g(\frac mn)=g(m)=m\,g(1)=0$, so $g(\frac mn)=0$. Hence $g$ is $0$ on $\mathbb{Q}$. Since $\mathbb{Q}$ is dense in $\mathbb{R}$ and $F$ is a Hausdorff space, $g(t)=0$ for all $t\in\mathbb{R}$ by {prf:ref}`prop-unique-limits`(1). If $f$ is continuous, so are the maps $t\mapsto f(tx)$, because scalar multiplication is continuous.

(2) By (1) a continuous homomorphism $f\colon\mathbb{R}\to F$ is linear, so $f(t)=tf(1)$. Conversely, the maps $t\mapsto tv$ are continuous homomorphisms.

(3) Let $E$ and $F$ be the topological vector spaces that two scalar multiplications on the group define. The identity map $E\to F$ is additive and continuous, so it is $\mathbb{R}$-linear by (1). Hence the two scalar multiplications are equal.
:::

The Hausdorff condition is needed: if $F$ carries the indiscrete topology, every map $E\to F$ is continuous, and there are additive maps $\mathbb{R}\to\mathbb{R}$ that are not $\mathbb{R}$-linear.

:::{prf:theorem} Closed subfields of the complex numbers
:label: thm-closed-subfields-complex

1. Every subfield of $\mathbb{R}$ is dense in $\mathbb{R}$. So $\mathbb{R}$ is the only closed subfield of $\mathbb{R}$.
1. The closed subfields of $\mathbb{C}$ are $\mathbb{R}$ and $\mathbb{C}$. The closure of a subfield $K$ of $\mathbb{C}$ is $\mathbb{R}$ if $K\subseteq\mathbb{R}$, and it is $\mathbb{C}$ otherwise.
1. Let $K$ be a subfield of $\mathbb{C}$ and $f\colon K\to\mathbb{C}$ a continuous ring homomorphism with $f(1)=1$. Then $f(z)=z$ for all $z\in K$, or $f(z)=\overline{z}$ for all $z\in K$. In particular the identity and the complex conjugation are the only continuous automorphisms of the field $\mathbb{C}$.

:::

:::{prf:proof}
(1) A subfield of $\mathbb{R}$ contains $\mathbb{Q}$, which is dense in $\mathbb{R}$.

(2) Let $K$ be a closed subfield of $\mathbb{C}$. It contains $\mathbb{Q}$, and so it contains $\overline{\mathbb{Q}}=\mathbb{R}$. If $K\ne\mathbb{R}$, there is an element $a+bi$ of $K$ with $a,b\in\mathbb{R}$ and $b\ne0$. Then $i\in K$, and $K=\mathbb{C}$. Let now $K$ be any subfield of $\mathbb{C}$. Its closure is a subfield by {prf:ref}`prop-division-ring-topologies`, so it is $\mathbb{R}$ or $\mathbb{C}$. Since $\mathbb{R}$ is closed in $\mathbb{C}$, it is $\mathbb{R}$ if and only if $K\subseteq\mathbb{R}$.

(3) The map $f$ is additive and continuous at $0$. So for every $\varepsilon>0$ there is $\delta>0$ with $|f(z)-f(w)|=|f(z-w)|<\varepsilon$ for all $z,w\in K$ with $|z-w|<\delta$, and $f$ is uniformly continuous. By {prf:ref}`thm-uniform-extension` it extends to a continuous map $g\colon\overline{K}\to\mathbb{C}$. The equations $g(z+w)=g(z)+g(w)$ and $g(zw)=g(z)g(w)$ hold on the dense set $K\times K$, and so they hold on $\overline{K}\times\overline{K}$ by {prf:ref}`prop-unique-limits`(1). Thus $g$ is a ring homomorphism with $g(1)=1$, and $g(q)=q$ for $q\in\mathbb{Q}$. Again by continuity $g(x)=x$ for all $x\in\mathbb{R}$. If $\overline{K}=\mathbb{R}$, this proves the claim. Otherwise $\overline{K}=\mathbb{C}$ by (2). We have $g(i)^2=g(-1)=-1$, so $g(i)=i$ or $g(i)=-i$. Hence $g(x+yi)=x+yi$ for all $x,y\in\mathbb{R}$, or $g(x+yi)=x-yi$ for all $x,y\in\mathbb{R}$. An automorphism of the field $\mathbb{C}$ is a ring homomorphism with $f(1)=1$, and the two maps are continuous automorphisms.
:::

:::{prf:example}
:label: ex-topology-of-the-line

1. The subfield $\{a+b\sqrt2:a,b\in\mathbb{Q}\}$ of $\mathbb{R}$ is dense in $\mathbb{R}$, and the ring homomorphism $a+b\sqrt2\mapsto a-b\sqrt2$ of this field into $\mathbb{C}$ is neither the inclusion nor the complex conjugation, which are equal on this field. So it is not continuous by {prf:ref}`thm-closed-subfields-complex`(3). The field $\{a+bi:a,b\in\mathbb{Q}\}$ is dense in $\mathbb{C}$.
1. The subgroup $H=\mathbb{Z}+\mathbb{Z}\sqrt2$ is dense in $\mathbb{R}$ by {prf:ref}`cor-two-generator-subgroups`, although it is the sum of the closed discrete subgroups $\mathbb{Z}$ and $\mathbb{Z}\sqrt2$. The numbers $(\sqrt2-1)^n$ with $n\ge1$ belong to $H$, are positive, and converge to $0$.
1. The group $\mathbb{Z}$ with its order topology is discrete, and all its subgroups are cyclic. The subgroup $\mathbb{Z}$ is dense in $\mathbb{Z}$ and cyclic. So the condition in {prf:ref}`thm-archimedean-subgroups`(3) that $G$ is densely ordered cannot be omitted.

:::

% history

The continuous functions $\varphi$ on the real line with $\varphi(x+y)=\varphi(x)+\varphi(y)$ are
determined in Chapter V, §1, Problem 1 of {cite}`Cauchy1821`: the equation gives the values at the
rational multiples of a number, and a passage to the limit gives all others. The proof of
{prf:ref}`thm-continuous-additive-linear` is this argument for topological vector spaces. The
continuous homomorphisms from $\mathbb{R}$ to such spaces are treated in Chapter V, §1, no. 3,
Proposition 5 and its Corollary of {cite}`Bourbaki1989b`.

The function of {prf:ref}`ex-thomae-function` appears in §20 of {cite}`Thomae1875`, on the
interval from $0$ to $1$, as an example of an integrable function with infinitely many
discontinuities; the text observes that both one-sided limits are $0$ everywhere. The statement on
the points of continuity is Chapter 4, Exercise 18 of {cite}`Rudin1976`.

The values of $aw+a'w'$ for given real numbers $a$, $a'$ and integers $w$, $w'$ are studied in §1
of {cite}`Kronecker1884`, as the simplest case of a theorem on systems of linear equations. If the
ratio $a:a'$ is rational, these values are the multiples of one number, and otherwise they come
arbitrarily close to every real number. The paper concludes that a uniformly continuous function
that has both numbers as periods is constant in the second case. It refers to earlier work on
functions with several periods and mentions that some approximate solutions were known before. All
subgroups of $\mathbb{R}$ are determined in Chapter V, §1, no. 1, Proposition 1 of
{cite}`Bourbaki1989b`: a closed subgroup that is not $\mathbb{R}$ is cyclic, and a subgroup that
is not discrete is dense. The proof of {prf:ref}`thm-archimedean-subgroups` is the same argument
for Archimedean ordered groups.

The density of the rational numbers and the base of intervals with end points in a dense set are
Chapter IV, §1, no. 4, Propositions 4 and 5 of {cite}`Bourbaki1989`, and the statement that the
rational and the irrational numbers do not form locally compact spaces is Examples 18.3(b) of
{cite}`Willard1970`. In Exercise 27.1 of {cite}`Warner1989` it is stated that $\mathbb{C}$ has
many subfields that are isomorphic to $\mathbb{R}$, of which only $\mathbb{R}$ is closed, and that
a locally compact proper subfield of $\mathbb{C}$ is $\mathbb{R}$.

% formalisation-note

The results of this page are formalised in Mathlib, mostly in the files on the spaces $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{R}$, and $\mathbb{C}$ in the folder `Topology/Instances`. The files `Int.lean`, `Rat.lean`, `Real/Lemmas.lean`, and `Irrational.lean` contain {prf:ref}`prop-integers-in-line`, {prf:ref}`prop-rationals-irrationals-dense`, and {prf:ref}`prop-bounded-denominators`, and `RatLemmas.lean` contains {prf:ref}`thm-rationals-one-point`. The subgroups of Archimedean groups are in `Topology/Algebra/Order/ArchimedeanDiscrete.lean`, the additive maps in `RealVectorSpace.lean`, and the closed subfields of $\mathbb{C}$ in `Complex.lean`.
