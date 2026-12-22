(sec-locally-convex-spaces)=
# Seminorms and locally convex spaces

A locally convex space is a topological vector space in which every point has a
base of convex neighbourhoods; over the real or complex numbers these are exactly
the spaces whose topology is defined by a family of seminorms. Normed spaces,
products of copies of the scalar field and the weak topologies of
[](#sec-dual-pairs) are examples.

In this entry and in the three that follow it
([](#sec-bounded-sets), [](#sec-dual-pairs)
and [](#sec-barrelled-spaces)) a *topological vector space* need not be
Hausdorff, as in Section 2.1 of {cite}`Osborne2014`; the Hausdorff property is
assumed where it is needed. Rudin requires the points of a topological vector space to
be closed (Section 1.6 of {cite}`Rudin1991`), and the locally convex spaces of
Davidson are Hausdorff by definition (Definition 3.1.2 of {cite}`Davidson2025`); a
result credited to them is credited for the spaces they treat. The scalar field
$\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and the *dual* $E^*$ of a
topological vector space $E$ is the space of continuous linear functionals on $E$.

This entry contains topological vector spaces
({prf:ref}`def-topological-vector-space`); balanced, absorbent and absolutely
convex sets ({prf:ref}`def-balanced-absorbent` and
{prf:ref}`prop-balanced-sets`), their hulls and cores
({prf:ref}`def-balanced-hull` and {prf:ref}`prop-balanced-hulls`) and
the balanced neighbourhoods of the origin
({prf:ref}`prop-balanced-neighbourhoods`); locally convex spaces and their
bases of absolutely convex neighbourhoods ({prf:ref}`def-locally-convex-space`
and {prf:ref}`prop-locally-convex-bases`); seminorms
({prf:ref}`def-seminorm` and {prf:ref}`prop-seminorm-properties`) and
Minkowski functionals ({prf:ref}`def-minkowski-functional` and
{prf:ref}`prop-minkowski-functionals`
and {prf:ref}`prop-minkowski-functional-continuity`); the topology defined by a family of
seminorms ({prf:ref}`def-seminorm-topology` and
{prf:ref}`prop-seminorm-topology`), with the theorem that a space is locally
convex exactly when its topology is defined by seminorms
({prf:ref}`thm-locally-convex-seminorms`); the Hausdorff property and the
continuity of seminorms and linear maps in these terms
({prf:ref}`prop-seminorm-hausdorff` and {prf:ref}`prop-seminorm-continuity`);
metrizable locally convex spaces ({prf:ref}`thm-locally-convex-metrizable`) and
Fréchet spaces ({prf:ref}`def-frechet-space`); and examples
({prf:ref}`ex-locally-convex-spaces`). Its statements are formalised in Mathlib,
in the files named in the formalisation note at the end of the entry.

:::{prf:definition} Topological vector spaces
:label: def-topological-vector-space

A *topological vector space* over $\mathbb{F}$ is a vector space $E$ over
$\mathbb{F}$ with a topology for which addition $E\times E\to E$ and scalar
multiplication $\mathbb{F}\times E\to E$ are continuous
(Section 2.1 of {cite}`Osborne2014`). Translations $x\mapsto x+a$ and dilations $x\mapsto
cx$ with $c\neq0$ are then homeomorphisms of $E$, so the topology of $E$ is determined by
the neighbourhoods of $0$, and a set $U$ is a neighbourhood of $x$ if and only if
$U-x$ is a neighbourhood of $0$. A complex topological vector space is a real
topological vector space by restriction of scalars.
:::

:::{prf:definition} Balanced, absorbent and absolutely convex sets
:label: def-balanced-absorbent

Let $E$ be a vector space over $\mathbb{F}$ and let $A,B\subseteq E$. The set $A$ is
*balanced* if $aA\subseteq A$ for every $a\in\mathbb{F}$ with $|a|\leq1$. The set
$A$ *absorbs* $B$ if there is $r>0$ with $B\subseteq cA$ for every
$c\in\mathbb{F}$ with $|c|\geq r$, and $A$ is *absorbent* if it absorbs $\{x\}$
for every $x\in E$. The set $A$ is *absolutely convex* if it is convex and
balanced (Definition 2.4 and Section 3.1 of {cite}`Osborne2014`).
:::

:::{prf:proposition} Operations on balanced sets
:label: prop-balanced-sets

Let $E$ and $F$ be vector spaces over $\mathbb{F}$.

1. Intersections and unions of balanced subsets of $E$ are balanced. If
   $A,B\subseteq E$ are balanced and $c\in\mathbb{F}$, then $A+B$ and $cA$ are
   balanced, and so are $T(A)$ and $S^{-1}(C)$ for linear maps $T\colon E\to F$ and
   $S\colon F\to E$ and balanced $C\subseteq E$.
1. A non-empty balanced set contains $0$, and every balanced set $A$ satisfies $-A=A$.
1. Let $E$ be a topological vector space and $A\subseteq E$ balanced. Then the
   closure of $A$ is balanced, and if $0$ lies in the interior of $A$, the interior of
   $A$ is balanced.
1. Every neighbourhood of $0$ in a topological vector space is absorbent.

Osborne proves the assertions on intersections, on the origin, on closures and
interiors and on neighbourhoods (Proposition 2.5(a)–(c), the remark after Definition 2.4 and the remark after Proposition 2.7 of {cite}`Osborne2014`).
:::

:::{prf:proof}
(1) If every $A_i$ is balanced and $|a|\leq1$, then $a\bigcap_iA_i\subseteq\bigcap_iaA_i
\subseteq\bigcap_iA_i$, and similarly for unions. For sums, $a(A+B)=aA+aB\subseteq A+B$;
for multiples, $a(cA)=c(aA)\subseteq cA$; and $aT(A)=T(aA)\subseteq T(A)$, while
$S(ay)=aS(y)\in C$ when $S(y)\in C$. (2) If $x\in A$, then $0=0x\in A$ and $-x=(-1)x\in
A$; so $-A\subseteq A$, and applying this to $-A$ gives equality. (3) Let $|a|\leq1$.
Multiplication by $a$ is continuous, so it maps the closure of $A$ into the closure of
$aA\subseteq A$. If $a\neq0$, multiplication by $a$ is a homeomorphism, so $a$ times the
interior of $A$ is an open subset of $aA\subseteq A$, hence lies in the interior of $A$;
if $a=0$, then $a$ times the interior is $\{0\}$, which lies in the interior by
hypothesis. (4) Let $U$ be a neighbourhood of $0$ and $x\in E$. Since $t\mapsto tx$ is
continuous at $t=0$, there is $\delta>0$ with $tx\in U$ for $|t|\leq\delta$. For
$|c|\geq\delta^{-1}$ we get $c^{-1}x\in U$, that is $x\in cU$
(proof of Proposition 2.5 of {cite}`Osborne2014`).
:::

:::{prf:definition} Balanced hulls and cores
:label: def-balanced-hull

Let $E$ be a vector space over $\mathbb{F}$ and $A\subseteq E$. By
{prf:ref}`prop-balanced-sets`(1), there are a smallest balanced set containing
$A$, the *balanced hull* $\operatorname{bal}(A)$, and a largest balanced set
contained in $A$, the *balanced core* $\operatorname{core}(A)$, the union of all
balanced subsets of $A$. The intersection of all absolutely convex sets containing $A$
is the *absolutely convex hull* $\operatorname{absconv}(A)$, the smallest
absolutely convex set containing $A$. If $E$ is a topological vector space, the
intersection of all closed absolutely convex sets containing $A$ is the *closed absolutely convex hull* of $A$. Bourbaki calls these sets the balanced envelope, the
balanced core, the balanced convex envelope and the balanced closed convex envelope; he
defines the first two for vector spaces over valued division rings
(Chapter I, §1, no. 5 of {cite}`Bourbaki1987TVS`), and the last two for real spaces
(Chapter II, §2, nos 3 and 6 of {cite}`Bourbaki1987TVS`) and for complex spaces
(Chapter II, §8, no. 2 of {cite}`Bourbaki1987TVS`).
:::

:::{prf:proposition} Balanced hulls and cores
:label: prop-balanced-hulls

Let $E$ be a vector space over $\mathbb{F}$ and $A\subseteq E$.

1. $\operatorname{bal}(A)=\bigcup_{|a|\leq1}aA$.
1. If $0\in A$, then $\operatorname{core}(A)=\bigcap_{|r|\geq1}rA$; if $0\notin A$,
   then $\operatorname{core}(A)=\emptyset$.
1. $\operatorname{absconv}(A)$ is the convex hull of $\operatorname{bal}(A)$; if
   $\mathbb{F}=\mathbb{R}$, it is the convex hull of $A\cup(-A)$.
1. If $E$ is a topological vector space, the closed absolutely convex hull of $A$ is
   the closure of $\operatorname{absconv}(A)$.

Bourbaki notes (1) and (2) (Chapter I, §1, no. 5 of {cite}`Bourbaki1987TVS`), (3) and (4) for real
spaces (Chapter II, §2, nos 3 and 6 of {cite}`Bourbaki1987TVS`), and (4) for complex spaces
(Chapter II, §8, no. 2 of {cite}`Bourbaki1987TVS`).
:::

:::{prf:proof}
(1) The union $U=\bigcup_{|a|\leq1}aA$ contains $A$ and is balanced, since $b(aA)=(ba)A$
with $|ba|\leq1$ when $|a|,|b|\leq1$; every balanced set containing $A$ contains each
$aA$. (2) If $0\notin A$, no non-empty balanced set lies in $A$, by
{prf:ref}`prop-balanced-sets`(2). Let $0\in A$ and $V=\bigcap_{|r|\geq1}rA$. Then
$V\subseteq A$ (take $r=1$) and $0\in V$. If $x\in V$, $0<|a|\leq1$ and $|r|\geq1$, then
$|r/a|\geq1$, so $x\in(r/a)A$ and $ax\in rA$; so $ax\in V$, and $0x=0\in V$. Hence $V$ is
balanced. If $B\subseteq A$ is balanced and $|r|\geq1$, then $B=r(r^{-1}B)\subseteq
rB\subseteq rA$, so $B\subseteq V$. Thus $V$ is the largest balanced subset of $A$. (3)
The convex hull $C$ of the balanced set $\operatorname{bal}(A)$ is balanced: if
$y=\sum_it_ix_i$ is a convex combination of points of $\operatorname{bal}(A)$ and
$|a|\leq1$, then $ay=\sum_it_i(ax_i)$ is a convex combination of points of
$\operatorname{bal}(A)$. So $C$ is absolutely convex and contains $A$; and every
absolutely convex set containing $A$ contains $\operatorname{bal}(A)$, hence $C$. If
$\mathbb{F}=\mathbb{R}$, then $\operatorname{bal}(A)=\bigcup_{-1\leq a\leq1}aA$, and
$ax=\frac{1+a}2x+\frac{1-a}2(-x)$ lies in the convex hull of $A\cup(-A)$; so the two convex
hulls agree. (4) The closure of an absolutely convex set is convex
(Proposition 2.13 of {cite}`Osborne2014`) and balanced
({prf:ref}`prop-balanced-sets`(3)), so the closure of $\operatorname{absconv}(A)$
is a closed absolutely convex set containing $A$; and it lies in every such set.
:::

:::{prf:proposition} Balanced neighbourhoods of the origin
:label: prop-balanced-neighbourhoods

Let $E$ be a topological vector space over $\mathbb{F}$. The balanced core of a
neighbourhood of $0$ is a neighbourhood of $0$. Hence the balanced neighbourhoods of $0$
form a base of neighbourhoods of $0$, and so do the open balanced neighbourhoods and the
closed balanced neighbourhoods of $0$ (Proposition 2.5(d) and (e) of {cite}`Osborne2014`).
:::

:::{prf:proof}
Let $U$ be a neighbourhood of $0$. Scalar multiplication is continuous at $(0,0)$, so
there are an open neighbourhood $W$ of $0$ and $\delta>0$ with $cW\subseteq U$ whenever
$|c|<\delta$. The set $B=\bigcup_{0<|c|<\delta}cW$ is open, as a union of open sets,
contains $0$ and lies in $U$. It is balanced: if $x\in cW$ with $0<|c|<\delta$ and
$0<|a|\leq1$, then $ax\in(ac)W$ with $0<|ac|<\delta$, and $0x=0\in B$. So $B$ lies in the
balanced core of $U$, which is therefore a neighbourhood of $0$, and the open balanced
neighbourhoods of $0$ form a base. For closed ones, choose a neighbourhood $V$ of $0$
with $V+V\subseteq U$, by continuity of addition at $(0,0)$. If $x$ lies in the closure of
$V$, the neighbourhood $x-V$ of $x$ meets $V$, so $x\in V+V\subseteq U$. Thus the closure
of $V$ lies in $U$. If $B'\subseteq V$ is a balanced neighbourhood of $0$, its closure is
a closed balanced neighbourhood of $0$ ({prf:ref}`prop-balanced-sets`(3)) contained
in $U$ (proof of Proposition 2.5 of {cite}`Osborne2014`).
:::

:::{prf:definition} Locally convex spaces
:label: def-locally-convex-space

A topological vector space $E$ over $\mathbb{F}$ is *locally convex* if every
point of $E$ has a base of neighbourhoods consisting of convex sets
(Section 2.1 of {cite}`Osborne2014`). A *locally convex space* is a locally convex
topological vector space.
:::

:::{prf:proposition} Neighbourhood bases of locally convex spaces
:label: prop-locally-convex-bases

Let $E$ be a topological vector space over $\mathbb{F}$.

1. $E$ is locally convex if and only if $0$ has a base of convex neighbourhoods.
1. If $E$ is locally convex, the absolutely convex neighbourhoods of $0$ form a base
   of neighbourhoods of $0$, and so do the open absolutely convex neighbourhoods and the
   closed absolutely convex neighbourhoods of $0$.

(Proposition 3.1 of {cite}`Osborne2014`).
:::

:::{prf:proof}
(1) Translations are homeomorphisms that preserve convexity
({prf:ref}`def-topological-vector-space`), so a base of convex neighbourhoods of
$0$ translates to one at every point. (2) Let $U$ be a neighbourhood of $0$ and $C\subseteq
U$ a convex neighbourhood of $0$. Its interior is convex
(Proposition 2.13 of {cite}`Osborne2014`) and contains $0$. By
{prf:ref}`prop-balanced-neighbourhoods` there is an open balanced set $W$ with
$0\in W$ contained in the interior of $C$. The convex hull $V$ of $W$ lies in the
interior of $C$, is a neighbourhood of $0$, and is balanced, as in the proof of
{prf:ref}`prop-balanced-hulls`(3). Its interior is then open, convex and, by
{prf:ref}`prop-balanced-sets`(3), balanced, and it contains $W$. So the open
absolutely convex neighbourhoods of $0$ form a base. The closure of an open
absolutely convex neighbourhood $V'$ of $0$ is closed, convex and balanced; choosing
$V'$ inside a closed neighbourhood of $0$ contained in $U$, as in the proof of
{prf:ref}`prop-balanced-neighbourhoods`, its closure lies in $U$
(proof of Proposition 3.1 of {cite}`Osborne2014`).
:::

:::{prf:definition} Seminorms
:label: def-seminorm

Let $E$ be a vector space over $\mathbb{F}$. A *seminorm* on $E$ is a function
$p\colon E\to\mathbb{R}$ with $p(x+y)\leq p(x)+p(y)$ and $p(ax)=|a|\,p(x)$ for all
$x,y\in E$ and $a\in\mathbb{F}$ (Definition 1.33 of {cite}`Rudin1991`; Definition 3.5 of {cite}`Osborne2014`). For $x\in E$ and $r\in\mathbb{R}$, the
*open ball* and *closed ball* of $p$ are $B_p(x,r)=\{y\in E:p(y-x)<r\}$ and
$\bar B_p(x,r)=\{y\in E:p(y-x)\leq r\}$. A family $(p_i)_{i\in I}$ of seminorms on $E$ is
*separating* if for every $x\neq0$ there is $i\in I$ with $p_i(x)\neq0$
(Definition 1.33 of {cite}`Rudin1991`). For a finite set $F\subseteq I$, we write
$p_F(x)=\max_{i\in F}p_i(x)$, with $p_\emptyset=0$.
:::

:::{prf:proposition} Basic properties of seminorms
:label: prop-seminorm-properties

Let $p$ be a seminorm on a vector space $E$ over $\mathbb{F}$.

1. $p(0)=0$, $p\geq0$, and $|p(x)-p(y)|\leq p(x-y)$ for all $x,y\in E$.
1. For every $r>0$ the ball $B_p(0,r)$ is absolutely convex and absorbent.
1. If $(p_i)_{i\in I}$ is a family of seminorms on $E$ and $F\subseteq I$ is finite,
   then $p_F$ is a seminorm, and $B_{p_F}(x,r)=\bigcap_{i\in F}B_{p_i}(x,r)$ for $r>0$.

Rudin proves (1), and (2) for $r=1$ (Theorem 1.34 of {cite}`Rudin1991`). Schaefer notes the inequality $|p(x)-p(y)|\leq p(x-y)$ and that
$B_p(0,1)$ is absolutely convex and absorbent
(Chapter II, §1, proofs of 1.6 and 1.4 of {cite}`Schaefer1966`).
:::

:::{prf:proof}
(1) $p(0)=p(0\cdot0)=0$. Subadditivity gives $p(x)\leq p(x-y)+p(y)$, and since
$p(x-y)=p(y-x)$, also $p(y)\leq p(x-y)+p(x)$; so $|p(x)-p(y)|\leq p(x-y)$, and $y=0$ gives
$p(x)\geq0$. (2) If $p(x),p(y)<r$ and $0\leq t\leq1$, then $p(tx+(1-t)y)\leq
tp(x)+(1-t)p(y)<r$; if $|a|\leq1$, then $p(ax)\leq p(x)<r$. If $x\in E$ and $|c|>p(x)/r$,
then $c\neq0$ and $p(c^{-1}x)<r$, so $x\in cB_p(0,r)$. (3) The maximum of finitely many
subadditive, absolutely homogeneous functions has both properties, and the maximum of
the empty family is $0$; and $p_F(y-x)<r$ if and only if $p_i(y-x)<r$ for every $i\in F$,
as $r>0$ (proof of Theorem 1.34 of {cite}`Rudin1991`).
:::

:::{prf:definition} Minkowski functionals
:label: def-minkowski-functional

Let $E$ be a vector space over $\mathbb{F}$ and let $A\subseteq E$ be absorbent. The
*Minkowski functional* (or *gauge*) of $A$ is
$$
g_A(x)=\inf\{t>0:x\in tA\}\qquad(x\in E),
$$
a real number for every $x$, because $A$ is absorbent (Definition 1.33 of {cite}`Rudin1991`; Section 3.2 of {cite}`Osborne2014`).
:::

:::{prf:proposition} Minkowski functionals
:label: prop-minkowski-functionals

Let $E$ be a vector space over $\mathbb{F}$ and let $A\subseteq E$ be convex and
absorbent.

1. $g_A(x+y)\leq g_A(x)+g_A(y)$ and $g_A(tx)=tg_A(x)$ for all $x,y\in E$ and
   $t\geq0$.
1. $\{x:g_A(x)<1\}\subseteq A\subseteq\{x:g_A(x)\leq1\}$.
1. If $A$ is moreover balanced, then $g_A$ is a seminorm.
1. If $p$ is a seminorm on $E$, then $p$ is the Minkowski functional of $B_p(0,1)$.

(Theorems 1.34(e) and 1.35 of {cite}`Rudin1991`; Theorem 3.7 of {cite}`Osborne2014`). Schaefer proves (3) and (4) (Chapter II, §1, 1.4 of {cite}`Schaefer1966`), and states (2) for
balanced $A$ (Chapter II, §1, 1.5 of {cite}`Schaefer1966`).
:::

:::{prf:proof}
Since $A$ is absorbent, $0\in A$, and by convexity $sA\subseteq tA$ for $0<s\leq t$. (1)
Let $\varepsilon>0$, $s=g_A(x)+\varepsilon$ and $t=g_A(y)+\varepsilon$. Then $x\in sA$ and
$y\in tA$, so
$$
\frac{x+y}{s+t}=\frac s{s+t}\cdot\frac xs+\frac t{s+t}\cdot\frac yt\in A,
$$
and $g_A(x+y)\leq g_A(x)+g_A(y)+2\varepsilon$. Homogeneity for $t>0$ follows from $tx\in
(tu)A$ if and only if $x\in uA$, and $g_A(0)=0$ since $0\in uA$ for all $u>0$. (2) If
$g_A(x)<1$, then $x\in tA\subseteq A$ for some $t<1$; if $x\in A$, then $g_A(x)\leq1$.
(3) If $A$ is balanced and $|a|=1$, then $aA=A$, so $g_A(ax)=g_A(x)$; with (1) this gives
$g_A(ax)=|a|g_A(x)$ for all $a$. (4) For $t>0$, $x\in tB_p(0,1)$ if and only if $p(x)<t$; so
$g_{B_p(0,1)}(x)=\inf\{t>0:t>p(x)\}=p(x)$, as $p(x)\geq0$
(proofs of Theorems 1.34 and 1.35 of {cite}`Rudin1991`).
:::

:::{prf:proposition} Continuity of Minkowski functionals
:label: prop-minkowski-functional-continuity

Let $E$ be a topological vector space over $\mathbb{F}$ and let $A\subseteq E$ be a
convex neighbourhood of $0$. Then $g_A$ is continuous, the interior of $A$ is
$\{x:g_A(x)<1\}$, and the closure of $A$ is $\{x:g_A(x)\leq1\}$. Osborne proves the
continuity (Theorem 3.7 of {cite}`Osborne2014`).
:::

:::{prf:proof}
The set $A$ is absorbent by {prf:ref}`prop-balanced-sets`(4). For $\varepsilon>0$,
the set $\varepsilon(A\cap(-A))$ is a neighbourhood of $0$ on which
$g_A\leq\varepsilon$ and $g_A(-\,\cdot\,)\leq\varepsilon$. If $x-x_0$ lies in it, then by
{prf:ref}`prop-minkowski-functionals`(1)
$$
-\varepsilon\leq-g_A(x_0-x)\leq g_A(x)-g_A(x_0)\leq g_A(x-x_0)\leq\varepsilon,
$$
so $g_A$ is continuous. Hence $\{g_A<1\}$ is open, and it lies in $A$, so in the interior
of $A$. Conversely, if $x$ lies in the interior of $A$, then $(1+\delta)x\in A$ for some
$\delta>0$, by continuity of $t\mapsto tx$, so $g_A(x)\leq(1+\delta)^{-1}<1$. The set
$\{g_A\leq1\}$ is closed and contains $A$, so it contains the closure of $A$; if
$g_A(x)\leq1$, then $tx\in\{g_A<1\}\subseteq A$ for $0<t<1$, and $tx\to x$ as $t\to1$, so
$x$ lies in the closure of $A$ (proof of Proposition 3.6 of {cite}`Osborne2014`).
:::

:::{prf:definition} Topology defined by a family of seminorms
:label: def-seminorm-topology

Let $(p_i)_{i\in I}$ be a family of seminorms on a vector space $E$ over $\mathbb{F}$.
The *topology defined by* $(p_i)_{i\in I}$ is the topology in which a set $U$ is open
if and only if for every $x\in U$ there are a finite set $F\subseteq I$ and $r>0$ with
$B_{p_F}(x,r)\subseteq U$. The topology of a topological vector space $E$ is
*defined by* the family if it is this topology. A topological vector space is
*polynormable* if its topology is defined by some family of seminorms, and
*normable* if it is defined by a single seminorm; neither notion requires the
space to be Hausdorff (Definition 3.32 and the remarks after Corollary 3.34 of {cite}`Osborne2014`; Definition 3.1.2 and Theorem 3.1.3(1) of {cite}`Davidson2025`).
Davidson considers separating families only.
:::

:::{prf:proposition} Topologies defined by seminorms
:label: prop-seminorm-topology

Let $E$ be a vector space over $\mathbb{F}$ with the topology defined by a family
$(p_i)_{i\in I}$ of seminorms.

1. $E$ is a topological vector space, and the balls $B_{p_F}(0,r)$, with $F\subseteq
   I$ finite and $r>0$, form a base of neighbourhoods of $0$.
1. Every $p_i$ and every $p_F$, with $F$ finite, is continuous.
1. A net $(x_\lambda)$ converges to $x$ if and only if $p_i(x_\lambda-x)\to0$ for every
   $i\in I$.
1. The topology is the coarsest topology on $E$ that contains, for each $i\in I$, the
   topology defined by $p_i$ alone.
1. $E$ is locally convex.
1. If $E$ is a normed space, its norm topology is defined by the norm.

Osborne proves (1), (2), (3) and (5) (Theorem 3.2, Definition 3.32 and the remarks after Corollary 3.34 of {cite}`Osborne2014`), and Davidson proves (1), (2), (3) and (6)
for separating families (Theorem 3.1.3 and Examples 3.1.4(1) of {cite}`Davidson2025`).
:::

:::{prf:proof}
By {prf:ref}`prop-seminorm-properties`(3) the sets $B_{p_F}(x,r)$ are the finite
intersections of balls of the $p_i$, and $B_{p_F}(x,r)\cap B_{p_G}(x,s)\supseteq
B_{p_{F\cup G}}(x,\min(r,s))$; so they form a base of neighbourhoods of $x$, and the
topology is invariant under translation. (2) and (3): $|p_F(y)-p_F(x)|\leq p_F(y-x)<r$ on
$B_{p_F}(x,r)$, so $p_F$ is continuous; a net converges to $x$ if and only if it is
eventually in every $B_{p_F}(x,r)$, that is, if and only if $p_i(x_\lambda-x)\to0$ for every
$i$. (1) If $x_\lambda\to x$, $y_\lambda\to y$ and $a_\lambda\to a$, then
$p_i(x_\lambda+y_\lambda-x-y)\leq p_i(x_\lambda-x)+p_i(y_\lambda-y)\to0$ and
$p_i(a_\lambda x_\lambda-ax)\leq|a_\lambda|p_i(x_\lambda-x)+|a_\lambda-a|p_i(x)\to0$, so the
operations are continuous by (3). (4) A set is open in the topology defined by $p_i$
if it contains a ball of $p_i$ about each of its points; the coarsest topology containing
these topologies has the finite intersections of such balls as a base at each point, which
are the sets $B_{p_F}(x,r)$ up to shrinking. (5) The balls $B_{p_F}(x,r)$ are convex by
{prf:ref}`prop-seminorm-properties`(2) and (3). (6) The balls of the norm are the
open balls of the metric
(proof of Theorem 3.1.3 of {cite}`Davidson2025`).
:::

:::{prf:theorem} Locally convex spaces and seminorms
:label: thm-locally-convex-seminorms

A topological vector space $E$ over $\mathbb{F}$ is locally convex if and only if it is
polynormable. More precisely, if $E$ is locally convex, then for every open absolutely
convex neighbourhood $U$ of $0$ the Minkowski functional $g_U$ is a continuous seminorm
with $B_{g_U}(0,1)=U$, and the topology of $E$ is defined by the family of these
seminorms, and also by the family of all continuous seminorms on $E$
(Proposition 3.33 and Corollary 3.34 of {cite}`Osborne2014`; Theorem 1.36 and Remark 1.38(b) of {cite}`Rudin1991`). Rudin treats spaces whose points are closed.
:::

:::{prf:proof}
A polynormable space is locally convex by {prf:ref}`prop-seminorm-topology`(5).
Let $E$ be locally convex and $U$ an open absolutely convex neighbourhood of $0$. By
{prf:ref}`prop-minkowski-functionals`(3)
and {prf:ref}`prop-minkowski-functional-continuity`, $g_U$ is a continuous seminorm and
$B_{g_U}(0,1)=\{g_U<1\}$ is the interior of $U$, which is $U$. Every set $B_{p_F}(0,r)$
built from such seminorms is open in $E$, since the $g_U$ are continuous; conversely every
neighbourhood of $0$ contains some $U=B_{g_U}(0,1)$, by
{prf:ref}`prop-locally-convex-bases`(2). The two topologies are invariant under
translation and have the same neighbourhoods of $0$, so they coincide. The family of all
continuous seminorms contains these and consists of continuous functions, so it defines
the same topology (proof of Proposition 3.33 of {cite}`Osborne2014`).
:::

:::{prf:proposition} Hausdorff topologies defined by seminorms
:label: prop-seminorm-hausdorff

Let $E$ be a vector space over $\mathbb{F}$ with the topology defined by a family
$(p_i)_{i\in I}$ of seminorms. The following are equivalent: the family is separating;
the points of $E$ are closed; $E$ is Hausdorff (Theorem 3.2 of {cite}`Osborne2014`; Theorems 1.12 and 1.37 of {cite}`Rudin1991`).
:::

:::{prf:proof}
If the family is separating and $x\neq y$, choose $i$ with $r=p_i(x-y)>0$; the balls
$B_{p_i}(x,r/2)$ and $B_{p_i}(y,r/2)$ are disjoint, by the triangle inequality. So $E$ is
Hausdorff, and its points are closed. If the points are closed and $x\neq0$, the
complement of $\{x\}$ is a neighbourhood of $0$, so it contains some $B_{p_F}(0,r)$; then
$p_F(x)\geq r>0$, and $p_i(x)>0$ for some $i\in F$
(proof of Theorem 3.1.3(2) of {cite}`Davidson2025`).
:::

:::{prf:proposition} Continuous seminorms and linear maps
:label: prop-seminorm-continuity

Let $E$ and $G$ be topological vector spaces over $\mathbb{F}$.

1. A seminorm $q$ on $E$ is continuous if and only if it is continuous at $0$, if and
   only if $B_q(0,r)$ is a neighbourhood of $0$ for some $r>0$.
1. If $q\leq p$ for seminorms $p$, $q$ on $E$ and $p$ is continuous, then $q$ is
   continuous.
1. If the topology of $E$ is defined by a family $(p_i)_{i\in I}$, a seminorm $q$ on
   $E$ is continuous if and only if there are a finite set $F\subseteq I$ and $C\geq0$ with
   $q\leq Cp_F$.
1. If the topologies of $E$ and $G$ are defined by families $(p_i)_{i\in I}$ and
   $(q_j)_{j\in J}$, a linear map $T\colon E\to G$ is continuous if and only if every
   $q_j\circ T$ is continuous, if and only if for every $j\in J$ there are a finite set
   $F\subseteq I$ and $C\geq0$ with $q_j\circ T\leq Cp_F$.

(Proposition 3.6 of {cite}`Osborne2014`; Proposition 3.1.6 of {cite}`Davidson2025`). Osborne
states (1) for gauges on real spaces, and Davidson states (4) for linear functionals.
:::

:::{prf:proof}
(1) If $B_q(0,r)$ is a neighbourhood of $0$, then so is $B_q(0,\varepsilon)=(\varepsilon/r)
B_q(0,r)$ for every $\varepsilon>0$, and $|q(x)-q(x_0)|\leq q(x-x_0)<\varepsilon$ when
$x-x_0\in B_q(0,\varepsilon)$, by {prf:ref}`prop-seminorm-properties`(1). So $q$ is
continuous; the other implications are clear. (2) $B_p(0,1)\subseteq B_q(0,1)$, so (1)
applies. (3) If $q\leq Cp_F$, then $q$ is continuous by (2) and
{prf:ref}`prop-seminorm-topology`(2), as $Cp_F$ is a continuous seminorm. If $q$ is
continuous, $B_q(0,1)$ contains some $B_{p_F}(0,r)$. Let $x\in E$. If $p_F(x)>0$, then
$p_F(tx)<r$ for $t=r/(2p_F(x))$, so $q(tx)<1$ and $q(x)\leq(2/r)p_F(x)$. If $p_F(x)=0$, then
$p_F(tx)=0<r$ for all $t>0$, so $q(x)<1/t$ for all $t$ and $q(x)=0$. Thus $q\leq(2/r)p_F$.
(4) If $T$ is continuous, so is each $q_j\circ T$, a seminorm on $E$, and (3) gives the
bounds. If every $q_j\circ T$ is continuous and $x_\lambda\to x$, then
$q_j(Tx_\lambda-Tx)=(q_j\circ T)(x_\lambda-x)\to0$ for every $j$, so $Tx_\lambda\to Tx$ by
{prf:ref}`prop-seminorm-topology`(3); and the bounds imply continuity of each
$q_j\circ T$ by (3).
:::

:::{prf:theorem} Metrizable locally convex spaces
:label: thm-locally-convex-metrizable

Let $E$ be a Hausdorff locally convex space over $\mathbb{F}$. The following are
equivalent:

1. $E$ is first countable;
1. $E$ is metrizable;
1. the topology of $E$ is defined by a translation-invariant metric;
1. the topology of $E$ is defined by a countable family of seminorms.

If the topology of $E$ is defined by seminorms $(p_n)_{n\in\mathbb{N}}$, then
$d(x,y)=\sum_n2^{-n}\min(1,p_n(x-y))$ is such a metric. If the topology of a topological
vector space, Hausdorff or not, is defined by a countable family of seminorms, it is first
countable. Osborne proves the equivalence (Theorem 3.35 of {cite}`Osborne2014`), with the
metric $\sum_n2^{-n}p_n/(1+p_n)$ for an increasing sequence of seminorms; Rudin uses
$\max_nc_np_n/(1+p_n)$ for a sequence $c_n\to0$ of positive numbers
(Remark 1.38(c) of {cite}`Rudin1991`).
:::

:::{prf:proof}
(4) implies (3): the function $\varphi(t)=\min(1,t)$ is non-decreasing and subadditive on
$[0,\infty)$, so $d$ is a translation-invariant pseudometric, and a metric because the
family is separating ({prf:ref}`prop-seminorm-hausdorff`). If
$d(x,0)<2^{-N}\min(1,\varepsilon)$, then $p_n(x)<\varepsilon$ for $n\leq N$; and if
$p_n(x)<\varepsilon$ for $n\leq N$, then $d(x,0)\leq 2\varepsilon+2^{1-N}$. So the
$d$-balls about $0$ and the sets $B_{p_F}(0,r)$ define the same neighbourhoods of $0$, and
by translation invariance the same topology. Without the Hausdorff property the same
argument gives countably many neighbourhoods $B_{p_{\{0,\dots,N\}}}(0,1/N)$ forming a base
at $0$, hence first countability. (3) implies (2) and (2) implies (1) are clear. (1)
implies (4): if $(V_n)$ is a countable base at $0$, the absolutely convex open
neighbourhoods inside the $V_n$ given by {prf:ref}`prop-locally-convex-bases` form a
countable base, and their Minkowski functionals define the topology, as in the proof of
{prf:ref}`thm-locally-convex-seminorms` (Corollary 3.34 and proof of Theorem 3.35 of {cite}`Osborne2014`).
:::

:::{prf:definition} Fr\'echet spaces
:label: def-frechet-space

A *Fréchet space* is a Hausdorff locally convex space over $\mathbb{F}$ that is
metrizable and complete, that is, whose topology is defined by a complete
translation-invariant metric, equivalently by a countable separating family of
seminorms with respect to which it is complete
(Corollary 3.36 and Definition 3.37 of {cite}`Osborne2014`; Section 1.8(f) of {cite}`Rudin1991`).
Every Banach space is a Fréchet space.
:::

:::{prf:example} Locally convex spaces
:label: ex-locally-convex-spaces

1. The topology of a normed space is defined by its norm, so a normed space is a
   Hausdorff locally convex space, and it is normable
   (Examples 3.1.4(1) of {cite}`Davidson2025`).
1. For a set $S$, the product topology on $\mathbb{F}^S$ is the topology of pointwise
   convergence, which is defined by the separating family of seminorms $x\mapsto|x(s)|$,
   $s\in S$. So $\mathbb{F}^S$ is a Hausdorff locally convex space, metrizable if $S$ is
   countable.

:::

% formalisation-note

The formalisation links in this entry point to Mathlib, including the files
`Basic.lean` (by Jean Lo, Bhavik Mehta and Yaël Dillies),
`BalancedCoreHull.lean`, `AbsConvex.lean` and `AbsConvexOpen.lean`
(by Moritz Doll) and `WithSeminorms.lean` (by Moritz Doll and Anatole Dedecker) of
the directory `Mathlib/Analysis/LocallyConvex`, `Basic.lean` (by Jean Lo,
Yaël Dillies and Moritz Doll) of the directory
`Mathlib/Analysis/Normed/Module/Seminorm`, `Gauge.lean` (by Yaël Dillies
and Bhavik Mehta) of the directory `Mathlib/Analysis/Convex`, and
`LocallyConvex.lean` (by Anatole Dedecker) of the directory
`Mathlib/Topology/Algebra/Module`; and to the file `SeminormMetric.lean` of
the directory `TauCeti/Analysis/LocallyConvex` of Tau Ceti, for the metric of
{prf:ref}`thm-locally-convex-metrizable`. Mathlib has no class of Fréchet spaces
({prf:ref}`def-frechet-space`): it assumes `LocallyConvexSpace`,
`CompleteSpace` and `MetrizableSpace` together. Mathlib expresses convergence with filters
rather than nets. Its Minkowski functional is defined for every set, with the value $0$
where the infimum is over the empty set, and its results on it are stated for real vector
spaces, which covers complex ones by restriction of scalars. Its separation statement for
seminorm topologies concerns points being closed. The implication from (1) to (4) of
{prf:ref}`thm-locally-convex-metrizable` is not covered by the links.
