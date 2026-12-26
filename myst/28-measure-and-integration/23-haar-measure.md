(sec-haar-measure)=
# Haar measure

A Haar measure on a locally compact group is a regular Borel measure that is invariant under translations and is not zero. Every locally
compact group has one, and it is unique up to a factor. It generalises Lebesgue measure on $\mathbb{R}^n$ and the counting measure on a
discrete group, and it is the reason why integration can be used on all locally compact groups.

This page contains, as its main results, the existence of Haar measure ({prf:ref}`thm-existence-of-haar-measure`), its uniqueness
({prf:ref}`thm-uniqueness-of-haar-measure`), and the theorem that every Borel set of finite measure is, up to a small set, the set on
which a continuous function with compact support is equal to $1$ ({prf:ref}`thm-haar-measure-completion-regular`).

It also contains the first properties of Haar measures ({prf:ref}`prop-haar-measure-properties`); the two-sided invariance on
compact and on abelian groups ({prf:ref}`prop-haar-measure-compact-abelian`); the factor by which an automorphism changes the
measure ({prf:ref}`prop-modulus-of-automorphism`); and examples ({prf:ref}`ex-haar-measures`). Haar integrals, extensions of
groups, and the sets of positive measure are also treated on the page on locally compact groups ({prf:ref}`thm-haar-integral`
and {prf:ref}`thm-positive-haar-measure`, and {prf:ref}`prop-haar-integral-extension`).

**Conventions.** On this page $G$ is a locally compact group, which is assumed to be a Hausdorff space, and $e$ is its identity
element. For $A,B\subseteq G$ and $x\in G$ let $xA=\{xa:a\in A\}$, $Ax=\{ax:a\in A\}$, $AB=\{ab:a\in A,\ b\in B\}$, and
$A^{-1}=\{a^{-1}:a\in A\}$. We denote by $C_c(G)$ the space of the continuous functions $f\colon G\to\mathbb{R}$ with compact support. A
*Borel measure* is a measure on the $\sigma$-algebra of the Borel sets.

(sec-hm-existence)=
## Existence

:::{prf:definition} Haar measure
:label: def-haar-measure

Let $G$ be a locally compact group. A Borel measure $\mu$ on $G$ is *left invariant* if $\mu(xA)=\mu(A)$ for every $x\in G$ and every
Borel set $A\subseteq G$, and *right invariant* if $\mu(Ax)=\mu(A)$ for all $x$ and $A$. A *left Haar measure* on $G$ is a
regular Borel measure on $G$ that is left invariant and not zero, and a *right Haar measure* on $G$ is a regular Borel measure on $G$
that is right invariant and not zero.
:::

Translations and the map $x\mapsto x^{-1}$ are homeomorphisms of $G$, so they map Borel sets to Borel sets. Since
$(Ax)^{-1}=x^{-1}A^{-1}$, a Borel measure $\mu$ is a left Haar measure if and only if $A\mapsto\mu(A^{-1})$ is a right Haar measure. So it
is enough to study left Haar measures. If $\mu$ is left invariant, then $\int f(xy)\,d\mu(y)=\int f(y)\,d\mu(y)$ for every $x\in G$ and
every function $f$ that is integrable, or measurable with values in $[0,\infty]$.

:::{prf:theorem} Existence of Haar measure
:label: thm-existence-of-haar-measure

Let $G$ be a locally compact group, and let $K_0\subseteq G$ be a compact set with nonempty interior. There are a left Haar measure and a
right Haar measure on $G$. There is a left Haar measure $\mu$ on $G$ with $\mu(K_0)=1$.
:::

:::{prf:proof}
For a compact set $K$ and a set $V$ with nonempty interior let $(K:V)$ be the least number $n$ such that $K$ is covered by $n$ sets of the
form $xV$ with $x\in G$; it is finite by {prf:ref}`prop-translates-of-compact-sets`(1). Let $\mathcal{K}$ be the family of the
compact subsets of $G$, and for an open neighbourhood $U$ of $e$ let

$$
h_U(K)=\frac{(K:U)}{(K_0:U)}\qquad(K\in\mathcal{K}).
$$

For $K,L\in\mathcal{K}$ and $x\in G$ we have:

1. $0\leq h_U(K)\leq(K:K_0)$ and $h_U(K_0)=1$;
1. $h_U(xK)=h_U(K)$, and $h_U(K)\leq h_U(L)$ if $K\subseteq L$;
1. $h_U(K\cup L)\leq h_U(K)+h_U(L)$, with equality if $KU^{-1}\cap LU^{-1}=\varnothing$.

The inequality in (1) holds because $(K:U)\leq(K:K_0)(K_0:U)$. For the equality in (3), let $x_1U,\dots,x_nU$ cover $K\cup L$ with
$n=(K\cup L:U)$. If $x_iU$ met both $K$ and $L$, then $x_i$ would belong to $KU^{-1}\cap LU^{-1}$. So the sets $x_iU$ that meet $K$ and
those that meet $L$ are different, and $n\geq(K:U)+(L:U)$. The other claims are clear.

By (1) every $h_U$ is a point of the product $P=\prod_{K\in\mathcal{K}}[0,(K:K_0)]$ of compact intervals, which is compact by Tychonoff's
theorem. For an open neighbourhood $V$ of $e$ let $S(V)$ be the closure in $P$ of the set $\{h_U:U\subseteq V\}$. Finitely many of these
closed sets have a common point, since $h_{V_1\cap\dots\cap V_n}\in S(V_1)\cap\dots\cap S(V_n)$. So there is a point $h$ that belongs to
all sets $S(V)$. For fixed $K,L\in\mathcal{K}$ the numbers $p(K)$, $p(L)$, and $p(K\cup L)$ depend continuously on $p\in P$. So $h$ has
the properties (1), (2), and the inequality in (3). If $K$ and $L$ are disjoint, they have disjoint open neighbourhoods, and by
{prf:ref}`prop-compact-sets-in-groups`(1) there is an open neighbourhood $V$ of $e$ with $KV\cap LV=\varnothing$. Then
$h_U(K\cup L)=h_U(K)+h_U(L)$ for every $U\subseteq V^{-1}$, and so $h(K\cup L)=h(K)+h(L)$, because $h\in S(V^{-1})$.

Hence $h$ is a content on the compact sets of $G$ with $h(xK)=h(K)$ and $h(K_0)=1$. Let $\mu$ be the regular Borel measure that $h$
defines by {prf:ref}`thm-measure-from-content`. The formulas for $\mu$ in that theorem show that $\mu$ is left invariant, and
$1=h(K_0)\leq\mu(K_0)<\infty$. So $\mu(K_0)^{-1}\mu$ is a left Haar measure with value $1$ at $K_0$, and $A\mapsto\mu(A^{-1})$ is a right
Haar measure.
:::

:::{prf:proposition} First properties of Haar measures
:label: prop-haar-measure-properties

Let $G$ be a locally compact group, and let $\mu$ be a left Haar measure on $G$.

1. $\mu(U)>0$ for every nonempty open set $U$. If $f\in C_c(G)$, $f\geq0$, and $f\neq0$, then $\int f\,d\mu>0$.
1. $\mu(G)<\infty$ if and only if $G$ is compact.
1. $G$ is discrete if and only if $\mu(\{e\})>0$. In this case $\mu$ is a multiple of the counting measure.

The first claim in (1) holds for every left invariant Borel measure $\mu\neq0$ such that
$\mu(U)=\sup\{\mu(K):K\subseteq U,\ K\text{ compact}\}$ for $U=G$.
:::

:::{prf:proof}
(1) There is a compact set $K$ with $\mu(K)>0$. It is covered by finitely many sets $x_1U,\dots,x_nU$
({prf:ref}`prop-translates-of-compact-sets`(1)), and so $0<\mu(K)\leq n\mu(U)$. If $f$ is as in the second claim, there are
$\delta>0$ and a nonempty open set $U$ with $f\geq\delta1_U$, and $\int f\,d\mu\geq\delta\mu(U)>0$.

(2) A regular measure is finite on compact sets. Let $\mu(G)<\infty$, and let $K$ be a compact neighbourhood of $e$. If $x_1K,\dots,x_nK$
are disjoint, then $n\leq\mu(G)/\mu(K)$. So we can choose disjoint sets $x_1K,\dots,x_nK$ with $n$ maximal. For every $x\in G$ the set
$xK$ meets one of them, and so $x\in x_iKK^{-1}$ for some $i$. Hence $G$ is the union of the compact sets $x_iKK^{-1}$.

(3) If $G$ is discrete, then $\{e\}$ is open, and $\mu(\{e\})>0$ by (1). Conversely let $c=\mu(\{e\})>0$. Then every point has measure
$c$, and a compact set $K$ has at most $\mu(K)/c$ points. A compact neighbourhood of $e$ is therefore finite, and since $G$ is a Hausdorff
space, $\{e\}$ is open. For a discrete group every set is the union of its finite subsets, which are its compact subsets, and so $\mu(A)$
is $c$ times the number of elements of $A$ by the regularity of $\mu$.
:::

(sec-hm-uniqueness)=
## Uniqueness

:::{prf:lemma} Uniform continuity and translated integrals
:label: lem-translated-integrals-continuous

Let $G$ be a locally compact group, and let $f\in C_c(G)$.

1. For every $\varepsilon>0$ there is an open neighbourhood $V$ of $e$ such that $|f(xv)-f(x)|<\varepsilon$ for all $x\in G$ and
   $v\in V$.
1. Let $\nu$ be a Borel measure on $G$ that is finite on the compact sets. The function $x\mapsto\int f(y^{-1}x)\,d\nu(y)$ is
   continuous on $G$.
:::

:::{prf:proof}
Let $S$ be the support of $f$.

(1) Let $W=W^{-1}$ be a compact neighbourhood of $e$. Then $SW$ is compact. For every $y\in SW$ there is an open neighbourhood $U_y$ of
$e$ with $|f(yu)-f(y)|<\frac\varepsilon2$ for $u\in U_y$, and there is an open neighbourhood $V_y$ of $e$ with $V_yV_y\subseteq U_y$.
Finitely many of the sets $yV_y$ cover $SW$, say for the points $y_1,\dots,y_n$. Let $V$ be the intersection of the interior of $W$ with
the sets $V_{y_1},\dots,V_{y_n}$. Let $x\in G$ and $v\in V$. If $x\in SW$, then $x\in y_iV_{y_i}$ for some $i$, and $x$ and $xv$ both
belong to $y_iU_{y_i}$. So $|f(xv)-f(x)|<\varepsilon$. If $x\notin SW$, then neither $x$ nor $xv$ belongs to $S$, and $f(xv)=f(x)=0$.

(2) Let $x_0\in G$, let $W$ be a compact neighbourhood of $e$, and let $L$ be the compact set $x_0WS^{-1}$. For $x\in x_0W$ the function
$y\mapsto f(y^{-1}x)$ vanishes outside $L$. For $\varepsilon>0$ let $V$ be as in (1). If $x=x_0v$ with $v\in V\cap W$, then
$|f(y^{-1}x)-f(y^{-1}x_0)|<\varepsilon$ for every $y\in G$. So the two integrals differ by at most $\varepsilon\nu(L)$.
:::

:::{prf:theorem} Uniqueness of Haar measure
:label: thm-uniqueness-of-haar-measure

Let $G$ be a locally compact group, and let $\mu$ be a left Haar measure on $G$.

1. Let $\nu$ be a left invariant Borel measure on $G$ that is finite on the compact sets. There is a number $c\geq0$ such that
   $\int f\,d\nu=c\int f\,d\mu$ for every $f\in C_c(G)$. If $\nu$ is regular, or if $G$ has a countable base, then $\nu=c\mu$.
1. Any two left Haar measures on $G$ are positive multiples of each other, and so are any two right Haar measures on $G$.
:::

:::{prf:proof}
(1) Let $\varrho$ be a right Haar measure on $G$, and let $g\in C_c(G)$ with $g\geq0$ and $g\neq0$. The function
$D(x)=\int g(y^{-1}x)\,d\varrho(y)$ is continuous by {prf:ref}`lem-translated-integrals-continuous`. For every $x$ the function
$y\mapsto g(y^{-1}x)$ is continuous and nonnegative with compact support, and it is not zero. So $D(x)>0$ by
{prf:ref}`prop-haar-measure-properties`(1), which holds for right Haar measures as well.

Let $\nu$ be a left invariant Borel measure that is finite on the compact sets, and let $f\in C_c(G)$. We show that

$$
\int f\,d\nu=\int g\,d\nu\cdot\int\frac{f(y)}{D(y)}\,d\varrho(y).
$$

The function $(x,y)\mapsto f(x)D(x)^{-1}g(y^{-1}x)$ on $G\times G$ is continuous, and it vanishes outside the compact set
$S\times ST^{-1}$, where $S$ and $T$ are the supports of $f$ and $g$. The function $(x,y)\mapsto f(yx)D(yx)^{-1}g(x)$ is continuous too,
and it vanishes outside the compact set $T\times ST^{-1}$. So {prf:ref}`thm-fubini-compact-support` applies to both functions, and

$$
\begin{gathered}
\int f\,d\nu=\int\int\frac{f(x)}{D(x)}\,g(y^{-1}x)\,d\varrho(y)\,d\nu(x)=\int\int\frac{f(x)}{D(x)}\,g(y^{-1}x)\,d\nu(x)\,d\varrho(y)\\
=\int\int\frac{f(yx)}{D(yx)}\,g(x)\,d\nu(x)\,d\varrho(y)\\
=\int g(x)\int\frac{f(yx)}{D(yx)}\,d\varrho(y)\,d\nu(x)
=\int g\,d\nu\cdot\int\frac{f(y)}{D(y)}\,d\varrho(y).
\end{gathered}
$$

Here the third equality uses that $\nu$ is left invariant, and the last one that $\varrho$ is right invariant.

The last integral does not depend on $\nu$. The formula for $\mu$ in place of $\nu$ therefore gives $\int f\,d\nu=c\int f\,d\mu$ with
$c=\int g\,d\nu/\int g\,d\mu$, where $\int g\,d\mu>0$ by {prf:ref}`prop-haar-measure-properties`(1). If $\nu$ is regular, then
$\nu$ and $c\mu$ are regular measures with the same integrals, and they are equal by {prf:ref}`thm-riesz-markov-kakutani`. If $G$ has a
countable base, then $\nu=c\mu$ by {prf:ref}`cor-regular-measure-same-integrals`.

(2) If $\nu$ is a left Haar measure in (1), then $c>0$, since $\nu\neq0$. The claim for right Haar measures follows with the map
$x\mapsto x^{-1}$.
:::

A left invariant Borel measure that is finite on the compact sets need not be a multiple of a left Haar measure if it is not regular. On
the group $\mathbb{R}\times\mathbb{R}_d$ of {prf:ref}`ex-regular-and-inner-regular`(2) both measures of that example are invariant
under translations, but only one of them is regular.

:::{prf:proposition} Haar measure on compact groups and on abelian groups
:label: prop-haar-measure-compact-abelian

Let $G$ be a locally compact group that is compact or abelian, and let $\mu$ be a left Haar measure on $G$.

1. The measure $\mu$ is also a right Haar measure, and $\mu(A^{-1})=\mu(A)$ for every Borel set $A\subseteq G$.
1. If $G$ is compact, there is exactly one left Haar measure $\mu_G$ on $G$ with $\mu_G(G)=1$.
1. Let $G$ be compact, and let $\varphi\colon G\to H$ be a continuous surjective homomorphism onto a Hausdorff topological group $H$.
   Then $H$ is compact, and the image measure $\varphi_*\mu_G$ is $\mu_H$.
:::

:::{prf:proof}
(2) This follows from {prf:ref}`thm-existence-of-haar-measure` and {prf:ref}`thm-uniqueness-of-haar-measure`, since $0<\mu(G)<\infty$.

(1) If $G$ is abelian, left and right translations are the same. Let $G$ be compact and $x\in G$. The measure $A\mapsto\mu(Ax)$ is a left
Haar measure with the same value at $G$ as $\mu$, so it is $\mu$ by (2). Hence $\mu$ is right invariant in both cases, and
$A\mapsto\mu(A^{-1})$ is a left Haar measure. So there is $c>0$ with $\mu(A^{-1})=c\mu(A)$ for every Borel set $A$. For a compact
neighbourhood $A=A^{-1}$ of $e$ this gives $c=1$, since $0<\mu(A)<\infty$.

(3) As an image of a compact space, $H$ is compact. The image measure $\nu=\varphi_*\mu_G$ is a Borel measure on $H$ with $\nu(H)=1$. It
is inner regular: if $B\subseteq H$ is a Borel set and $\varepsilon>0$, there is a compact set $K\subseteq\varphi^{-1}(B)$ with
$\mu_G(K)>\mu_G(\varphi^{-1}(B))-\varepsilon$, and $\varphi(K)$ is a compact subset of $B$ with $\nu(\varphi(K))\geq\mu_G(K)$. So $\nu$ is
regular by {prf:ref}`prop-regular-measures`(3). For $h=\varphi(x)$ we have $\varphi^{-1}(hB)=x\varphi^{-1}(B)$, and so
$\nu(hB)=\nu(B)$. Hence $\nu=\mu_H$ by (2).
:::

:::{prf:proposition} Automorphisms and Haar measure
:label: prop-modulus-of-automorphism

Let $G$ be a locally compact group, and let $\alpha\colon G\to G$ be an automorphism of the group $G$ that is a homeomorphism.

1. There is a unique number $\delta(\alpha)>0$ such that $\mu(\alpha(A))=\delta(\alpha)\mu(A)$ for every left Haar measure $\mu$ on $G$
   and every Borel set $A\subseteq G$. If $\mu$ is a left Haar measure and $f$ is integrable for $\mu$, then
   $\int f\,d\mu=\delta(\alpha)\int f\circ\alpha\,d\mu$.
1. If $\beta$ is another automorphism of this kind, then $\delta(\alpha\circ\beta)=\delta(\alpha)\delta(\beta)$. In particular
   $\delta(\alpha^{-1})=\delta(\alpha)^{-1}$.
1. If $G$ is compact, or if $G$ is discrete, then $\delta(\alpha)=1$.
:::

:::{prf:proof}
(1) Let $\mu$ be a left Haar measure. The measure $A\mapsto\mu(\alpha(A))$ is regular by {prf:ref}`prop-regular-measures`(6), and
it is left invariant, because $\alpha(xA)=\alpha(x)\alpha(A)$. So it is $\delta\mu$ for a number $\delta>0$ by
{prf:ref}`thm-uniqueness-of-haar-measure`(2). A multiple of $\mu$ gives the same number, and so $\delta$ does not depend on $\mu$. The
formula for the integrals is the statement that $\delta(\alpha)\mu$ is the image of $\mu$ under $\alpha^{-1}$. (2) This follows from
$\mu(\alpha(\beta(A)))=\delta(\alpha)\mu(\beta(A))$. (3) For a compact group put $A=G$ in (1), and for a discrete group put $A=\{e\}$.
:::

For example, on $\mathbb{R}^n$ an invertible matrix $T$ changes Lebesgue measure by the factor $\delta(T)=|\det T|$; see
{prf:ref}`thm-linear-images-of-lebesgue-measure`. If $N$ is a closed normal subgroup of $G$, then the inner automorphisms of $G$ give a
homomorphism $x\mapsto\delta(n\mapsto xnx^{-1})$ from $G$ to the group of the positive real numbers.

(sec-hm-completion)=
## Haar measure and continuous functions

:::{prf:theorem} Haar measure is completion regular
:label: thm-haar-measure-completion-regular

Let $G$ be a locally compact group, and let $\mu$ be a left Haar measure on $G$.

1. Let $K\subseteq G$ be a compact set such that $\mu(K\cap U)>0$ for every open set $U$ with $K\cap U\neq\varnothing$. Then $K$ is a
   $G_\delta$ set.
1. Let $A\subseteq G$ be a Borel set with $\mu(A)<\infty$, and let $\varepsilon>0$. There is a continuous function $f\colon G\to[0,1]$
   with compact support such that the set $L=\{x\in G:f(x)=1\}$ satisfies $L\subseteq A$ and $\mu(A\setminus L)<\varepsilon$.
:::

:::{prf:proof}
(1) We first show that for every $\eta>0$ there is an open neighbourhood $V$ of $e$ with $\mu(gK\setminus K)<\eta$ for every $g\in V$. Let
$U\supseteq K$ be an open set with $\mu(U)<\mu(K)+\eta$. By {prf:ref}`prop-compact-sets-in-groups`(1), applied to $K^{-1}$, there
is an open neighbourhood $V$ of $e$ with $VK\subseteq U$, and $\mu(gK\setminus K)\leq\mu(U\setminus K)<\eta$ for $g\in V$.

So there are open neighbourhoods $V_1\supseteq V_2\supseteq\cdots$ of $e$ such that $\mu(gK\setminus K)<\frac1n$ for every $g\in V_nV_n$.
We claim that $K=\bigcap_nV_nK$. This proves (1), since the sets $V_nK$ are open. Let $x$ belong to the intersection, and write $x=v_ny_n$
with $v_n\in V_n$ and $y_n\in K$. Since $K$ is compact, the sequence $(y_n)$ has a cluster point $z\in K$. Let $n\geq1$. The set $V_nz$ is
a neighbourhood of $z$, and so there is $m\geq n$ with $y_m\in V_nz$. Then $xz^{-1}=v_my_mz^{-1}\in V_mV_n\subseteq V_nV_n$, and so
$\mu(xz^{-1}K\setminus K)<\frac1n$. This holds for every $n$. Hence $xz^{-1}K\setminus K$ is a null set, and so is its translate
$K\setminus zx^{-1}K$. Suppose that $x\notin K$. Then $z\notin zx^{-1}K$, and $U=G\setminus zx^{-1}K$ is an open neighbourhood of $z\in K$
with $\mu(K\cap U)=0$, a contradiction.

(2) By {prf:ref}`prop-regular-measures`(1) there is a compact set $K\subseteq A$ with $\mu(A\setminus K)<\varepsilon$. By
{prf:ref}`prop-self-supporting-sets` there is a compact set $L\subseteq K$ with $\mu(K\setminus L)=0$ that has the property in (1).
So $L$ is a $G_\delta$ set, and by {prf:ref}`thm-urysohn-locally-compact`(2) there is a continuous function $f\colon G\to[0,1]$ with
compact support and $L=\{f=1\}$.
:::

The statement (1) is not a matter of course, because in a group without a countable base a compact set need not be a $G_\delta$ set. For
other regular measures (2) can fail: for the point mass at a point $x$ of a compact Hausdorff space such that $\{x\}$ is not a $G_\delta$
set, the set $A=\{x\}$ has measure $1$, but it does not contain a nonempty set of the form $\{f=1\}$.

:::{prf:example} Haar measures
:label: ex-haar-measures

1. Lebesgue measure is a Haar measure on $\mathbb{R}^n$. The counting measure is a Haar measure on a discrete group.
1. On the group of the positive real numbers with multiplication, $\mu(A)=\int_A\frac1x\,dx$ is a Haar measure. It is the image of
   Lebesgue measure under the isomorphism $\exp\colon\mathbb{R}\to(0,\infty)$.
1. Let $G=(0,\infty)\times\mathbb{R}$ with the multiplication $(a,b)(a',b')=(aa',ab'+b)$. This is the group of the maps $x\mapsto ax+b$
   with $a>0$. A left translation by $(a,b)$ multiplies areas by $a^2$, and a right translation by $(a',b')$ multiplies them by $a'$, as
   one sees by computing the sections. So $\mu(A)=\int\int_Aa^{-2}\,da\,db$ is a left Haar measure and $\nu(A)=\int\int_Aa^{-1}\,da\,db$ is
   a right Haar measure. They are not multiples of each other. In particular the assumption in
   {prf:ref}`prop-haar-measure-compact-abelian` cannot be omitted.
:::

% history

The history of the existence and the uniqueness of Haar measure, from the invariant integrals on particular groups to the papers of Haar,
von Neumann, Weil, and Cartan of the years 1933 to 1940, is told on [](#sec-locally-compact-groups). Haar treated groups with a
countable base {cite:p}`Haar1933`, and Weil {cite:p}`Weil1940` removed this assumption. Hewitt and Ross remark that Kakutani had also pointed
out that Haar's construction works for all locally compact groups (Notes to Section 15 of {cite}`HewittRoss1979`).

The proof of the existence in the text is the one in the books of Halmos and Cohn: the covering numbers of Haar are used to define a
content on the compact sets, and the content defines the measure (§58 of {cite}`Halmos1950`, Section 9.2 of {cite}`Cohn2013`). For the uniqueness
Kakutani gave in 1948 a short proof for measures with the regularity properties of a Haar measure, and he noted that the uniqueness fails
without them {cite:p}`Kakutani1948Haar`. The proof in the text compares a left invariant measure with a right Haar measure. It gives at the
same time the formula for the integrals of the continuous functions with compact support for left invariant measures that are not regular.

{prf:ref}`thm-haar-measure-completion-regular` goes back to Kakutani and Kodaira. A Haar measure can be defined on all Borel sets, or
only on the Baire sets, which are the sets given by continuous functions. In 1944 they proved for $\sigma$-compact groups that the two
definitions lead to the same measure after completion, because every open set is measurable for the completion of the measure on the Baire
sets (§4, Satz 7 of {cite}`KakutaniKodaira1944`). Halmos (§64, Theorems H and I of {cite}`Halmos1950`) and Hewitt and Ross
((19.30) of {cite}`HewittRoss1979`) give the theorem in the form that a Borel set lies between two Baire sets whose difference is a null set.
All these proofs use a compact normal subgroup such that the quotient has a countable base. The proof in the text is the one of the
formalisation in Mathlib, which works directly with the compact set.

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/MeasureTheory/Measure`: the files
`Haar/Basic.lean` (by Floris van Doorn), `Haar/Unique.lean` and `EverywherePos.lean` (by Sébastien Gouëzel),
`Haar/MulEquivHaarChar.lean` (by Kevin Buzzard), and `Haar/DistribChar.lean` (by Andrew Yang, Yaël Dillies, and Javier
López-Contreras). In Mathlib a Haar measure need not be regular: it is a left invariant measure that is finite on the compact sets and
positive on the nonempty open sets.
