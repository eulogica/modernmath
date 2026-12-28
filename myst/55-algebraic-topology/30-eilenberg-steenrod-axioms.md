(sec-eilenberg-steenrod-axioms)=
# The Eilenberg–Steenrod axioms for homology

A homology theory assigns modules to pairs of topological spaces such that homotopy invariance, exactness, excision, and additivity hold. If the homology of a point is zero in all degrees except $0$, then these properties determine the homology of every CW complex, and it can be computed from the cells and from the way in which they are attached.

For example, let $h$ be a homology theory and let $S^1$ be the circle. The circle is the union of two closed arcs that meet in two points. Arcs have the same homology as a point. The axioms give an exact sequence that connects the homology of the two points, of the two arcs, and of $S^1$, and it follows that $h_n(S^1)\cong h_n(\mathrm{pt})\oplus h_{n-1}(\mathrm{pt})$ for all $n$. No chains are needed.

This page contains the following statements.

* {prf:ref}`def-homology-theory` introduces homology theories, and {prf:ref}`thm-singular-homology-axioms` states that singular homology is one.
* {prf:ref}`prop-homology-theory-triple` contains first consequences of the axioms, among them the exact sequence of a triple, and {prf:ref}`thm-homology-theory-mayer-vietoris` is the Mayer–Vietoris sequence.
* {prf:ref}`prop-homology-theory-cells` computes the relative homology if cells of one dimension are attached, and {prf:ref}`prop-homology-theory-spheres` the homology of discs and spheres.
* {prf:ref}`lem-homology-theory-cw-excision` is excision for subcomplexes, and {prf:ref}`thm-homology-theory-union` treats increasing unions of subcomplexes.
* {prf:ref}`thm-homology-theory-comparison` compares two homology theories on CW complexes.
* {prf:ref}`thm-homology-theory-cellular` computes an ordinary homology theory by the cellular chain complex.

Let $k$ be a commutative ring. Pairs of spaces and maps of pairs are defined in {prf:ref}`def-relative-homology`. A space $X$ is identified with the pair $(X,\varnothing)$. Two maps of pairs $f,g\colon(X,A)\to(Y,B)$ are *homotopic* if there is a homotopy $H\colon X\times[0,1]\to Y$ from $f$ to $g$ with $H(A\times[0,1])\subseteq B$. We write $\mathrm{pt}$ for a space with one point. The disc $D^0$ is a point, and $S^{-1}=\varnothing$.

## Homology theories

:::{prf:definition} Homology theory
:label: def-homology-theory

A *homology theory* $h$ with values in $k$-modules consists of functors $h_n$ from the category of pairs of spaces to the category of $k$-modules, for all $n\in\mathbb Z$, and of homomorphisms

$$
\partial\colon h_n(X,A)\to h_{n-1}(A)
$$

for all pairs $(X,A)$ and all $n$, where $h_n(X)=h_n(X,\varnothing)$. The homomorphisms $\partial$ are natural for maps of pairs, and the following axioms hold.

1. *Homotopy.* Homotopic maps of pairs $(X,A)\to(Y,B)$ induce the same homomorphisms $h_n(X,A)\to h_n(Y,B)$.
1. *Exactness.* For every pair $(X,A)$ the following sequence, in which the unnamed maps are induced by the inclusions, is exact.

   $$
   \cdots\to h_n(A)\to h_n(X)\to h_n(X,A)\xrightarrow{\partial}h_{n-1}(A)\to h_{n-1}(X)\to\cdots
   $$
1. *Excision.* If $Z\subseteq A\subseteq X$ and the closure of $Z$ in $X$ is contained in the interior of $A$, then the inclusion induces isomorphisms $h_n(X\setminus Z,A\setminus Z)\to h_n(X,A)$ for all $n$.
1. *Additivity.* If a space $X$ is the disjoint union of open subspaces $X_i$ with $i\in I$, then the inclusions induce isomorphisms $\bigoplus_{i\in I}h_n(X_i)\to h_n(X)$ for all $n$.

The modules $h_n(\mathrm{pt})$ are the *coefficients* of $h$. The theory $h$ is *ordinary* if it satisfies the *dimension axiom*, that is, if $h_n(\mathrm{pt})=0$ for all $n\neq0$. Then $h_0(\mathrm{pt})$ is its *coefficient module*.

A *morphism* $T\colon h\to h'$ of homology theories consists of homomorphisms $T\colon h_n(X,A)\to h'_n(X,A)$ for all $n$ and all pairs $(X,A)$ that are natural for maps of pairs and satisfy $\partial T=T\partial$.
:::

:::{prf:theorem} Singular homology is an ordinary homology theory
:label: thm-singular-homology-axioms

Let $M$ be a $k$-module. The singular homology modules $H_n(X,A;M)$ for $n\geq0$, the modules $H_n(X,A;M)=0$ for $n<0$, and the connecting homomorphisms $\partial$ of the exact sequences of pairs form an ordinary homology theory with the coefficient module $M$.
:::

:::{prf:proof}
The exactness axiom, the naturality of $\partial$, and the homotopy axiom are {prf:ref}`prop-relative-homology`. The excision axiom is {prf:ref}`thm-excision`(2). If $X$ is the disjoint union of open subspaces $X_i$, then the image of every singular simplex is connected, so it is contained in exactly one $X_i$. Hence $C(X;M)$ is the direct sum of the complexes $C(X_i;M)$, and the additivity axiom follows. The homology of a point is given by {prf:ref}`prop-singular-homology-components`(3).
:::

:::{prf:proposition} Consequences of exactness
:label: prop-homology-theory-triple

Let $h$ be a homology theory.

1. Let $f\colon(X,A)\to(Y,B)$ be a map of pairs. If two of the three families of homomorphisms $h_n(X)\to h_n(Y)$, $h_n(A)\to h_n(B)$, and $h_n(X,A)\to h_n(Y,B)$, for all $n$, consist of isomorphisms, then so does the third. This applies in particular if $X\to Y$ and $A\to B$ are homotopy equivalences.
1. If the inclusion $A\to X$ is a homotopy equivalence, then $h_n(X,A)=0$ for all $n$. In particular $h_n(X,X)=0$ and $h_n(\varnothing)=0$.
1. If $X$ is the disjoint union of open subspaces $X_i$ with $i\in I$ and $A_i\subseteq X_i$, then the inclusions induce isomorphisms $\bigoplus_ih_n(X_i,A_i)\to h_n(X,\bigcup_iA_i)$ for all $n$.
1. For subspaces $B\subseteq A\subseteq X$ the following sequence is exact, where $\Delta$ is the composite $h_n(X,A)\xrightarrow{\partial}h_{n-1}(A)\to h_{n-1}(A,B)$ and the other maps are induced by the inclusions.

   $$
   \cdots\to h_n(A,B)\to h_n(X,B)\to h_n(X,A)\xrightarrow{\Delta}h_{n-1}(A,B)\to\cdots
   $$

:::

:::{prf:proof}
(1) The map $f$ gives a homomorphism between the exact sequences of the two pairs. The first claim follows from the five lemma, {prf:ref}`thm-diagram-lemmas`. By the homotopy axiom homotopy equivalences induce isomorphisms.

(2) The homomorphisms $h_n(A)\to h_n(X)$ are bijective, so $h_n(X,A)=0$ by exactness. For $X=A$ this gives $h_n(X,X)=0$, and $h_n(\varnothing)=h_n(\varnothing,\varnothing)=0$.

(3) The direct sum of the exact sequences of the pairs $(X_i,A_i)$ is exact, and it maps to the exact sequence of the pair $(X,\bigcup_iA_i)$. The set $\bigcup_iA_i$ is the disjoint union of its open subsets $A_i$. So the claim follows from the additivity axiom and the five lemma.

(4) Let $i\colon h_n(A,B)\to h_n(X,B)$ and $j\colon h_n(X,B)\to h_n(X,A)$ be induced by the inclusions. We call the image of an element under a homomorphism induced by an inclusion simply its image. The composite $ji$ is zero, since it factors through $h_n(A,A)=0$. For $x\in h_n(X,B)$ the element $\partial jx$ is the image of $\partial x\in h_{n-1}(B)$ in $h_{n-1}(A)$, so its image in $h_{n-1}(A,B)$ is zero, and $\Delta j=0$. For $u\in h_n(X,A)$ the element $i\Delta u$ is the image of $\partial u$ in $h_{n-1}(X,B)$. It is zero, since the image of $\partial u$ in $h_{n-1}(X)$ is zero.

*Exactness at $h_n(X,B)$.* Let $jx=0$. Then $\partial x\in h_{n-1}(B)$ has the image $\partial jx=0$ in $h_{n-1}(A)$, so $\partial x=\partial a$ for some $a\in h_n(A,B)$. Since $\partial(x-ia)=0$, the element $x-ia$ is the image of some $y\in h_n(X)$. The image of $y$ in $h_n(X,A)$ is $j(x-ia)=0$, so $y$ is the image of some $z\in h_n(A)$. Let $z'$ be the image of $z$ in $h_n(A,B)$. Then $x-ia=iz'$.

*Exactness at $h_n(X,A)$.* Let $\Delta u=0$. Then $\partial u$ is the image of some $b\in h_{n-1}(B)$. The image of $b$ in $h_{n-1}(X)$ is zero, so $b=\partial x$ for some $x\in h_n(X,B)$. Since $\partial(u-jx)=0$, the element $u-jx$ is the image of some $y\in h_n(X)$. Let $y'$ be the image of $y$ in $h_n(X,B)$. Then $u=j(x+y')$.

*Exactness at $h_n(A,B)$.* Let $v\in h_n(A,B)$ with $iv=0$. Then $\partial v=\partial iv=0$, so $v$ is the image of some $z\in h_n(A)$. The image of $z$ in $h_n(X)$ has the image $iv=0$ in $h_n(X,B)$, so it is the image of some $b\in h_n(B)$. Let $b'$ be the image of $b$ in $h_n(A)$. Then $z-b'$ has the image $0$ in $h_n(X)$, so $z-b'=\partial u$ for some $u\in h_{n+1}(X,A)$. The image of $b'$ in $h_n(A,B)$ is zero, so $\Delta u=v$.
:::

:::{prf:theorem} Mayer–Vietoris sequence of a homology theory
:label: thm-homology-theory-mayer-vietoris

Let $h$ be a homology theory. Let $A$ and $B$ be subspaces of a space $X$ such that the inclusion induces isomorphisms $h_n(B,A\cap B)\to h_n(X,A)$ for all $n$. Then there is an exact sequence

$$
\cdots\to h_n(A\cap B)\xrightarrow{(i_*,-j_*)}h_n(A)\oplus h_n(B)\xrightarrow{i'_*+j'_*}h_n(X)\xrightarrow{D}h_{n-1}(A\cap B)\to\cdots
$$

with the inclusions $i\colon A\cap B\to A$, $j\colon A\cap B\to B$, $i'\colon A\to X$, and $j'\colon B\to X$. The homomorphism $D$ is the composite of $h_n(X)\to h_n(X,A)\cong h_n(B,A\cap B)$ and $\partial$. The condition is satisfied if the interiors of $A$ and $B$ cover $X$.
:::

:::{prf:proof}
Let $\varphi\colon h_n(B,A\cap B)\to h_n(X,A)$ be the isomorphism, and let $q\colon h_n(X)\to h_n(X,A)$ and $q'\colon h_n(B)\to h_n(B,A\cap B)$ be induced by the inclusions. So $\varphi q'=qj'_*$ and $\partial\varphi=i_*\partial$ and $D=\partial\varphi^{-1}q$.

The composites of successive maps are zero. Indeed $i'_*i_*=j'_*j_*$, $Di'_*=\partial\varphi^{-1}qi'_*=0$, $Dj'_*=\partial q'=0$, $i_*D=\partial q=0$, and $j_*D=j_*\partial\varphi^{-1}q=0$.

*Exactness at $h_n(X)$.* Let $Dx=0$. Then $\varphi^{-1}qx=q'b$ for some $b\in h_n(B)$, and $q(x-j'_*b)=qx-\varphi q'b=0$. So $x-j'_*b=i'_*a$ for some $a\in h_n(A)$.

*Exactness at $h_{n-1}(A\cap B)$.* Let $i_*c=0$ and $j_*c=0$. Then $c=\partial w$ for some $w\in h_n(B,A\cap B)$, and $\partial\varphi w=i_*\partial w=0$. So $\varphi w=qx$ for some $x\in h_n(X)$, and $Dx=\partial w=c$.

*Exactness at $h_n(A)\oplus h_n(B)$.* Let $i'_*a+j'_*b=0$. Then $\varphi q'b=qj'_*b=-qi'_*a=0$, so $q'b=0$ and $b=-j_*c$ for some $c\in h_n(A\cap B)$. Now $i'_*(a-i_*c)=i'_*a+j'_*b=0$. So $a-i_*c=\partial u$ for some $u\in h_{n+1}(X,A)$. Let $u=\varphi w$. Then $\partial u=i_*\partial w$ and $j_*\partial w=0$. So $(i_*,-j_*)$ maps $c+\partial w$ to $(a,b)$.

Let the interiors of $A$ and $B$ cover $X$, and let $Z=X\setminus B$. The closure of $Z$ is the complement of the interior of $B$, so it is contained in the interior of $A$. We have $(X\setminus Z,A\setminus Z)=(B,A\cap B)$, and the condition holds by the excision axiom.
:::

## Cells and subcomplexes

:::{prf:proposition} Attaching cells of one dimension
:label: prop-homology-theory-cells

Let $h$ be a homology theory, $L$ a subcomplex of a CW complex $K$, and $d\geq0$. Suppose that all cells of $K$ outside $L$ have dimension $d$, and let $(\Phi_j)_{j\in J}$ be their characteristic maps. Then $\Phi_j(S^{d-1})\subseteq L$ for all $j$, and the maps $\Phi_j\colon(D^d,S^{d-1})\to(K,L)$ induce isomorphisms

$$
\bigoplus_{j\in J}h_n(D^d,S^{d-1})\to h_n(K,L)\qquad(n\in\mathbb Z).
$$
:::

:::{prf:proof}
The set $\Phi_j(S^{d-1})$ is contained in a union of cells of dimension less than $d$, and these belong to $L$. Let $D$ be the disjoint union of discs $D_j=D^d$ for $j\in J$, let $S\subseteq D$ be the union of their boundary spheres, and let $O\subseteq D$ be the set of their centres. The maps $\Phi_j$ form a continuous map $\Phi\colon D\to K$. Let $P=\Phi(O)$. The set $P$ is closed in $K$, since $\Phi_e^{-1}(P)$ has at most one point for every cell $e$ of $K$. We consider the following commutative diagram of maps of pairs.

$$
\begin{array}{ccccc}
(D,S)&\to&(D,D\setminus O)&\leftarrow&(D\setminus S,(D\setminus S)\setminus O)\\
\downarrow&&\downarrow&&\downarrow\\
(K,L)&\to&(K,K\setminus P)&\leftarrow&(K\setminus L,(K\setminus L)\setminus P)
\end{array}
$$

By {prf:ref}`prop-homology-theory-triple`(3) it is enough to show that the left vertical map induces isomorphisms on $h_n$ for all $n$. We show this for all the other maps.

*The horizontal maps on the right.* The sets $S$ and $L$ are closed, and they are contained in the open sets $D\setminus O$ and $K\setminus P$. So the claim is the excision axiom.

*The horizontal maps on the left.* We show that the inclusion $L\to K\setminus P$ is a homotopy equivalence. The formula

$$
\varrho_t(\Phi_j(x))=\Phi_j\bigl((1-t)x+t\,x/|x|\bigr)\qquad(x\in D_j\setminus\{0\}),\qquad\varrho_t(y)=y\quad(y\in L),
$$

defines a map $\varrho\colon(K\setminus P)\times[0,1]\to K\setminus P$. By {prf:ref}`prop-cw-basic`(4) the space $K\times[0,1]$ carries the quotient topology with respect to the maps $\Phi_e\times\mathrm{id}\colon D^m\times[0,1]\to K\times[0,1]$ for all cells $e$ of $K$. The set $(K\setminus P)\times[0,1]$ is open in it, so it carries the quotient topology with respect to the restrictions of these maps. The composites of $\varrho$ with these restrictions are continuous, so $\varrho$ is continuous. The map $\varrho_0$ is the identity, $\varrho_1$ has its image in $L$, and every $\varrho_t$ is the identity on $L$. So $L\to K\setminus P$ is a homotopy equivalence. In the same way $S\to D\setminus O$ is a homotopy equivalence. The claim follows from {prf:ref}`prop-homology-theory-triple`(1).

*The vertical map on the right.* The map $D\setminus S\to K\setminus L$ is a continuous bijection. If $U\subseteq D\setminus S$ is open, then $K\setminus\Phi(U)$ is closed in $K$, since $\Phi_j^{-1}(K\setminus\Phi(U))=D_j\setminus U$ for $j\in J$ and $\Phi_e^{-1}(K\setminus\Phi(U))$ is the whole disc for every cell $e$ of $L$. So this map is a homeomorphism, and it maps $O$ onto $P$.
:::

:::{prf:proposition} Homology of discs and spheres in a homology theory
:label: prop-homology-theory-spheres

Let $h$ be a homology theory, $d\geq0$, and $e\in S^d$. For all $n\in\mathbb Z$ there are isomorphisms

$$
\begin{aligned}
h_n(D^d,S^{d-1})&\cong h_{n-d}(\mathrm{pt}),\\
h_n(S^d,\{e\})&\cong h_{n-d}(\mathrm{pt}),\\
h_n(S^d)&\cong h_n(\mathrm{pt})\oplus h_{n-d}(\mathrm{pt}).
\end{aligned}
$$

They commute with the homomorphisms that belong to a morphism $h\to h'$ of homology theories.
:::

:::{prf:proof}
The sphere $S^d$ is a CW complex with the two cells $\{e\}$ and $S^d\setminus\{e\}$, of the dimensions $0$ and $d$. So {prf:ref}`prop-homology-theory-cells` gives $h_n(S^d,\{e\})\cong h_n(D^d,S^{d-1})$.

Let $d\geq1$ and $e'\in S^{d-1}$. The inclusion $\{e'\}\to D^d$ is a homotopy equivalence, so $h_n(D^d,\{e'\})=0$ for all $n$. The exact sequence of the triple $\{e'\}\subseteq S^{d-1}\subseteq D^d$ in {prf:ref}`prop-homology-theory-triple`(4) shows that

$$
\Delta\colon h_n(D^d,S^{d-1})\to h_{n-1}(S^{d-1},\{e'\})
$$

is an isomorphism, and $h_{n-1}(S^{d-1},\{e'\})\cong h_{n-1}(D^{d-1},S^{d-2})$ by the first step. After $d$ steps we obtain $h_n(D^d,S^{d-1})\cong h_{n-d}(D^0,\varnothing)=h_{n-d}(\mathrm{pt})$.

The composite $\{e\}\to S^d\to\{e\}$ is the identity. So the homomorphisms $h_n(\{e\})\to h_n(S^d)$ are injective with the left inverses $h_n(S^d)\to h_n(\{e\})$, and the exact sequence of the pair $(S^d,\{e\})$ gives the last isomorphism. All the isomorphisms are composed of homomorphisms that are induced by maps of pairs, of homomorphisms $\partial$, and of inverses of such homomorphisms, so they commute with morphisms of homology theories.
:::

:::{prf:lemma} Excision for subcomplexes
:label: lem-homology-theory-cw-excision

Let $h$ be a homology theory, and let a CW complex $K$ be the union of subcomplexes $A$ and $B$. The inclusion induces isomorphisms $h_n(B,A\cap B)\to h_n(K,A)$ for all $n$.
:::

:::{prf:proof}
Let $C=A\cap B$, and let

$$
K'=(A\times\{0\})\cup(C\times[0,1])\cup(B\times\{1\})\subseteq K\times[0,1]
$$

with the projection $p\colon K'\to K$. We show that $p$ is a homotopy equivalence. By {prf:ref}`thm-cw-homotopy-extension` there is a continuous map $H\colon B\times[0,1]\to K'$ with $H(b,0)=(b,1)$ for $b\in B$ and $H(c,s)=(c,1-s)$ for $c\in C$. Let $r\colon K\to K'$ be given by $r(a)=(a,0)$ for $a\in A$ and $r(b)=H(b,1)$ for $b\in B$. The two formulas agree on $C$, and $A$ and $B$ are closed by {prf:ref}`prop-cw-basic`(3), so $r$ is continuous. The map $pr$ is homotopic to the identity of $K$ by the homotopy that is constant on $A$ and equal to $pH$ on $B\times[0,1]$. The formulas

$$
G_s(a,0)=(a,0),\qquad G_s(c,t)=(c,t(1-s)),\qquad G_s(b,1)=H(b,s)
$$

for $a\in A$, $c\in C$, $t\in[0,1]$, and $b\in B$ agree where two of them apply. So they define a homotopy from the identity of $K'$ to $rp$.

Let $A'=(A\times\{0\})\cup(C\times[0,\tfrac23])$ and $Z=(A\times\{0\})\cup(C\times[0,\tfrac13])$. The set $Z$ is closed in $K'$, and it is contained in the set $(A\times\{0\})\cup(C\times[0,\tfrac23))$, which is open in $K'$. So the excision axiom applies to $Z\subseteq A'\subseteq K'$. We obtain the commutative diagram

$$
\begin{array}{ccc}
h_n(K'\setminus Z,A'\setminus Z)&\to&h_n(K',A')\\
\downarrow&&\downarrow\\
h_n(B,C)&\to&h_n(K,A)
\end{array}
$$

in which the vertical maps are induced by $p$ and the upper map is an isomorphism. The map $A'\to A$ is a homotopy equivalence with the homotopy inverse $a\mapsto(a,0)$, and $K'\to K$ is a homotopy equivalence. The map from $K'\setminus Z=(C\times(\tfrac13,1])\cup(B\times\{1\})$ to $B$ is a homotopy equivalence with the homotopy inverse $b\mapsto(b,1)$, and so is $A'\setminus Z=C\times(\tfrac13,\tfrac23]\to C$. By {prf:ref}`prop-homology-theory-triple`(1) the vertical maps are isomorphisms. So the lower map is an isomorphism.
:::

:::{prf:theorem} Increasing unions of subcomplexes
:label: thm-homology-theory-union

Let $h$ be a homology theory, let $K_0\subseteq K_1\subseteq\cdots$ be subcomplexes of a CW complex $K$ with $K=\bigcup_iK_i$, and let $L$ be a subcomplex of $K$. The inclusions induce isomorphisms

$$
\varinjlim_ih_n(K_i)\to h_n(K)\qquad\text{and}\qquad\varinjlim_ih_n(K_i,K_i\cap L)\to h_n(K,L)
$$

for all $n$.
:::

:::{prf:proof}
Let $R=K\times[0,\infty)$. For every integer $j\geq1$ the space $K\times[0,j]$ is a CW complex by {prf:ref}`prop-cw-basic`(4), where $[0,j]$ has the integers as vertices. A subset of $R$ is closed if its intersection with every $K\times[0,j]$ is closed, since the sets $K\times[0,j)$ are open in $R$. So $R$ is a CW complex by {prf:ref}`thm-cw-attaching`(1). The *telescope*

$$
T=\bigcup_{i\geq0}K_i\times[i,i+1]
$$

is a subcomplex of $R$. Let $p\colon R\to K$ be the projection.

*Step 1. A retraction of $R$ onto $T$.* For $j\geq0$ let $T_j=T\cap(K_j\times[0,\infty))$. So

$$
T_j=\bigcup_{0\leq i<j}(K_i\times[i,i+1])\cup(K_j\times[j,\infty)),
$$

and $T_j=T_{j-1}\cup(K_j\times[j,\infty))$ for $j\geq1$. We construct continuous maps $r_j\colon K_j\times[0,\infty)\to T_j$ that are the identity on $T_j$, such that $r_j$ extends $r_{j-1}$ for $j\geq1$. Let $r_0$ be the identity of $K_0\times[0,\infty)=T_0$. Let $j\geq1$, and let $r_{j-1}$ be given. We define $r_j$ to be $r_{j-1}$ on $K_{j-1}\times[0,\infty)$ and to be the identity on $K_j\times[j,\infty)$. This is consistent, since $K_{j-1}\times[j,\infty)\subseteq T_{j-1}$. By {prf:ref}`thm-cw-homotopy-extension`, applied to $K_{j-1}\subseteq K_j$ and to the interval $[0,j]$ in the reverse direction, the map that is now given on $(K_{j-1}\times[0,j])\cup(K_j\times\{j\})$ has a continuous extension $K_j\times[0,j]\to T_j$. This completes the construction. The maps $r_j$ form a map $r\colon R\to T$ that is the identity on $T$. Every cell of $R$ is contained in some $K_j\times[0,\infty)$ together with its closure, so $r$ is continuous by {prf:ref}`prop-cw-basic`(1).

*Step 2. The restriction $p|_T\colon T\to K$ is a homotopy equivalence.* Let $\iota\colon T\to R$ be the inclusion. So $r\iota=\mathrm{id}_T$. We show that $p\iota r$ is homotopic to $p$. For $x\in K$ and $t\geq0$ let

$$
H_s(x,t)=pr\Bigl(x,\,t+\frac{s}{1-s}\Bigr)\quad(0\leq s<1),\qquad H_1(x,t)=x .
$$

If $x\in K_j$ and $s>j/(j+1)$, then $s/(1-s)>j$, so $H_s(x,t)=x$. Hence $H$ is continuous on $K_j\times[0,\infty)\times[0,1]$ for every $j$. By {prf:ref}`prop-cw-basic`, parts (4) and (1), it is continuous on $R\times[0,1]$. So $H$ is a homotopy from $p\iota r$ to $p$. The projection $p$ is a homotopy equivalence with the homotopy inverse $q\colon x\mapsto(x,0)$. So $\iota r$ is homotopic to $qp\iota r$, which is homotopic to $qp$ and hence to $\mathrm{id}_R$. Therefore $\iota$ is a homotopy equivalence, and so is $p|_T=p\iota$.

*Step 3. The Mayer–Vietoris sequence.* Let $A$ be the union of the sets $K_i\times[i,i+1]$ with $i$ even, and $B$ the union of those with $i$ odd. These are subcomplexes of $T$ with $T=A\cup B$, and each is the disjoint union of the sets $K_i\times[i,i+1]$ as open subspaces. The intersection $A\cap B$ is the disjoint union of its open subspaces $K_i\times\{i+1\}$ for $i\geq0$. By the additivity and homotopy axioms $h_n(A)\oplus h_n(B)\cong\bigoplus_ih_n(K_i)$ and $h_n(A\cap B)\cong\bigoplus_ih_n(K_i)$. Let $\varphi_i\colon h_n(K_i)\to h_n(K_{i+1})$ be induced by the inclusion. The set $K_i\times\{i+1\}$ is contained in $K_i\times[i,i+1]$ and in $K_{i+1}\times[i+1,i+2]$. So with $\varepsilon_i=(-1)^i$ the homomorphism $h_n(A\cap B)\to h_n(A)\oplus h_n(B)$ of {prf:ref}`thm-homology-theory-mayer-vietoris` is

$$
\Phi\colon\bigoplus_ih_n(K_i)\to\bigoplus_ih_n(K_i),\qquad\Phi(x)=\varepsilon_i\bigl(x-\varphi_i(x)\bigr)\quad(x\in h_n(K_i)).
$$

This theorem applies to $T$ by {prf:ref}`lem-homology-theory-cw-excision`. The homomorphism $\Phi$ is injective: if $(x_i)\neq0$ and $i$ is the smallest index with $x_i\neq0$, then the component of $\Phi((x_i))$ in $h_n(K_i)$ is $\varepsilon_ix_i\neq0$. The cokernel of $\Phi$ is $\varinjlim_ih_n(K_i)$. Since $\Phi$ is injective in every degree, the Mayer–Vietoris sequence gives an isomorphism from the cokernel of $\Phi$ onto $h_n(T)$. On $h_n(K_i)$ its composite with $h_n(T)\to h_n(K)$ is induced by the inclusion $K_i\to K$. By Step 2 this proves the first statement.

*Step 4. Pairs.* By the first statement the inclusions also induce isomorphisms $\varinjlim_ih_n(K_i\cap L)\to h_n(L)$. It follows from {prf:ref}`prop-direct-limits-of-modules`(2) that direct limits of exact sequences of modules are exact. So the second statement follows from the exact sequences of the pairs $(K_i,K_i\cap L)$ and $(K,L)$ and from the five lemma in {prf:ref}`thm-diagram-lemmas`.
:::

## Comparison and cellular homology

:::{prf:theorem} Comparison of homology theories
:label: thm-homology-theory-comparison

Let $T\colon h\to h'$ be a morphism of homology theories. Suppose that $T\colon h_n(\mathrm{pt})\to h'_n(\mathrm{pt})$ is an isomorphism for all $n$. Then $T\colon h_n(K,L)\to h'_n(K,L)$ is an isomorphism for every CW complex $K$, every subcomplex $L$ of $K$, and all $n$.
:::

:::{prf:proof}
By {prf:ref}`prop-homology-theory-spheres` the homomorphism $T$ is an isomorphism for the pairs $(D^d,S^{d-1})$ with $d\geq0$. Let $K_d$ be the $d$-skeleton of $K$, with $K_{-1}=\varnothing$. By {prf:ref}`prop-homology-theory-cells` $T$ is an isomorphism for the pairs $(K_d,K_{d-1})$. We have $h_n(\varnothing)=0=h'_n(\varnothing)$ by {prf:ref}`prop-homology-theory-triple`(2). By induction on $d$ it follows from the exact sequences of these pairs and from the five lemma, {prf:ref}`thm-diagram-lemmas`, that $T$ is an isomorphism for every $K_d$. By {prf:ref}`thm-homology-theory-union` it is an isomorphism for $K$. This holds for $L$ too, and by the five lemma $T$ is an isomorphism for the pair $(K,L)$.
:::

:::{prf:theorem} Cellular chain complex of an ordinary homology theory
:label: thm-homology-theory-cellular

Let $h$ be an ordinary homology theory with the coefficient module $M$. Let $L$ be a subcomplex of a CW complex $K$. For $n\geq-1$ let $K^n$ be the union of $L$ and of the $n$-skeleton $K_n$, with $K_{-1}=\varnothing$. For $n\geq0$ let

$$
D_n(K,L)=h_n(K^n,K^{n-1}),
$$

where $K^{-1}=L$. For $n\geq1$ let $\partial_n\colon D_n(K,L)\to D_{n-1}(K,L)$ be the composite

$$
h_n(K^n,K^{n-1})\xrightarrow{\ \partial\ }h_{n-1}(K^{n-1})\to h_{n-1}(K^{n-1},K^{n-2}).
$$

1. $D(K,L)$ is a chain complex. The characteristic maps give an isomorphism from the direct sum of copies of $M\cong h_n(D^n,S^{n-1})$, one for each $n$-cell of $K$ outside $L$, onto $D_n(K,L)$.
1. There are isomorphisms $H_n(D(K,L))\cong h_n(K,L)$ for all $n\geq0$, and $h_n(K,L)=0$ for $n<0$. They are natural for the maps of pairs $f\colon(K,L)\to(K',L')$ with $f(K_n)\subseteq K'_n$ for all $n$.
1. The sequence $0\to D(L,\varnothing)\to D(K,\varnothing)\to D(K,L)\to0$ of complexes is exact. By the isomorphisms of (2) its connecting homomorphisms are the homomorphisms $\partial\colon h_n(K,L)\to h_{n-1}(L)$.

:::

:::{prf:proof}
The cells of $K^n$ outside $K^{n-1}$ are the $n$-cells of $K$ outside $L$. By {prf:ref}`prop-homology-theory-cells` and {prf:ref}`prop-homology-theory-spheres` the module $h_m(K^n,K^{n-1})$ is a direct sum of copies of $h_{m-n}(\mathrm{pt})$, one for each of these cells. So the second statement of (1) holds, and $h_m(K^n,K^{n-1})=0$ for $m\neq n$.

*Proof of (2).* We use the exact sequences of the triples $L\subseteq K^{n-1}\subseteq K^n$ in {prf:ref}`prop-homology-theory-triple`(4). By induction on $n\geq-1$ they give

$$
h_m(K^n,L)=0\qquad(m>n).
$$

They also show that $h_m(K^n,L)\to h_m(K^{n+1},L)$ is an isomorphism for $m<n$, and that it is surjective for $m=n$ with the kernel $\Delta(D_{n+1}(K,L))$. By {prf:ref}`thm-homology-theory-union` it follows that $h_m(K^n,L)\to h_m(K,L)$ is an isomorphism for $m<n$. For $m<0$ the module $h_m(K^{-1},L)=h_m(L,L)$ is zero, and $h_m(K^{-1},L)\to h_m(K,L)$ is surjective, so $h_m(K,L)=0$.

Let $n\geq0$. Let $j_n\colon h_n(K^n,L)\to D_n(K,L)$ be induced by the inclusion, and let

$$
\Delta_n\colon D_n(K,L)\to h_{n-1}(K^{n-1},L)
$$

be the homomorphism $\Delta$ of the triple $L\subseteq K^{n-1}\subseteq K^n$. Since $h_n(K^{n-1},L)=0$, the homomorphism $j_n$ is injective, and its image is the kernel of $\Delta_n$. For $n\geq1$ we have $\partial_n=j_{n-1}\Delta_n$, since both sides are the composite of $\partial\colon D_n(K,L)\to h_{n-1}(K^{n-1})$ and of the homomorphism that is induced by the inclusion. So $\partial_n\partial_{n+1}=j_{n-1}\Delta_nj_n\Delta_{n+1}=0$, and $D(K,L)$ is a complex. The kernel of $\partial_n$ is the kernel of $\Delta_n$, that is, the image of $j_n$. For $n=0$ this holds too, since $h_{-1}(K^{-1},L)=0$. The image of $\partial_{n+1}$ is $j_n(\Delta_{n+1}(D_{n+1}(K,L)))$. So $j_n$ induces an isomorphism

$$
h_n(K,L)\cong h_n(K^n,L)/\Delta_{n+1}(D_{n+1}(K,L))\cong H_n(D(K,L)).
$$

It is natural, since all the homomorphisms in question are natural.

*Proof of (3).* By (1) the module $D_n(K,\varnothing)$ is the direct sum of the parts that belong to the $n$-cells of $L$ and to the other $n$-cells. The homomorphism $D_n(L,\varnothing)\to D_n(K,\varnothing)$ is an isomorphism onto the first part. This part is mapped to zero in $D_n(K,L)$, since the characteristic map of an $n$-cell of $L$ has its image in $K^{n-1}$. The second part is mapped isomorphically onto $D_n(K,L)$. So the sequence is exact.

Let $n\geq1$ and $u\in h_n(K,L)$. By (2) $u$ is the image of some $v\in h_n(K^n,L)$. Let $z=j_n(v)$, a cycle of $D(K,L)$. We choose $z'\in D_n(K,\varnothing)=h_n(K_n,K_{n-1})$ with the image $z$. Then $\partial_nz'$ is the image of a cycle $y\in D_{n-1}(L,\varnothing)$, and the connecting homomorphism of {prf:ref}`thm-long-exact-homology-sequence` maps the class of $z$ to the class of $y$. By the proof of (2) for the complex $L$, the cycle $y$ is the image of some $w\in h_{n-1}(L_{n-1})$, and the class of $y$ belongs to the image of $w$ in $h_{n-1}(L)$. So we need to show that $\partial u$ is the image of $w$ in $h_{n-1}(L)$.

Let $w'$ be the image of $w$ in $h_{n-1}(K_{n-1})$. The elements $w'$ and $\partial z'$ have the same image $\partial_nz'$ in $D_{n-1}(K,\varnothing)$. By the proof of (2) for the pair $(K,\varnothing)$ the homomorphism $h_{n-1}(K_{n-1})\to D_{n-1}(K,\varnothing)$ is injective, so $w'=\partial z'$. The image of $w'$ in $h_{n-1}(K_{n-1},L_{n-1})$ is zero. By the exact sequence of the triple $L_{n-1}\subseteq K_{n-1}\subseteq K_n$ there is $v'\in h_n(K_n,L_{n-1})$ with the image $z'$. The elements $\partial v'$ and $w$ of $h_{n-1}(L_{n-1})$ have the same image $\partial z'=w'$ in $h_{n-1}(K_{n-1})$. The homomorphism $h_{n-1}(L_{n-1})\to h_{n-1}(K_{n-1})$ is injective, since the composite $h_{n-1}(L_{n-1})\to D_{n-1}(L,\varnothing)\to D_{n-1}(K,\varnothing)$ is injective and factors through it. So $\partial v'=w$. The images of $v'$ and of $v$ in $h_n(K^n,L)$ have the same image $z$ under $j_n$, so they are equal. Hence $u$ is the image of $v'$, and $\partial u$ is the image of $\partial v'=w$.

For $n=0$ both homomorphisms have the target $h_{-1}(L)=0$.
:::

% history

Eilenberg and Steenrod introduced the axioms (Section I.3 of {cite}`EilenbergSteenrod1952`). Their
list contains the dimension axiom, but not additivity, and excision is required there only for
open sets $Z$. They derive the exact sequences of triples and the Mayer–Vietoris sequences from
the axioms (Sections I.10 and I.15 of {cite}`EilenbergSteenrod1952`), compute the homology of
spheres (Section I.16 of {cite}`EilenbergSteenrod1952`), and prove that a homology theory on
triangulable pairs is determined by its coefficient group (Section III.10 of
{cite}`EilenbergSteenrod1952`).

Milnor added the additivity axiom, and extended the uniqueness theorem to all pairs of spaces that
have the homotopy type of CW complexes. The telescope and the computation of its homology by a
Mayer–Vietoris sequence are part of the proof (Lemma 1 of {cite}`Milnor1962`). Milnor remarks that
this part does not use the dimension axiom, and refers to work of Atiyah and others on theories
without it (p. 338 of {cite}`Milnor1962`). Hatcher develops homology theories on CW complexes and
proves the comparison with cellular homology for them (Sections 2.3 and 4.3 of
{cite}`Hatcher2002`). The comparison of two theories by a natural transformation is proved there
for cohomology theories without the dimension axiom (Proposition 3.19 of {cite}`Hatcher2002`).

% formalisation-note

In Mathlib, homology theories are defined in the file `AlgebraicTopology/EilenbergSteenrod` by Jakob Scharmberg, with values in any category that has zero morphisms and with more general sets of indices. The category of pairs of spaces and the excisive maps of pairs are defined in `Topology/Category/TopPair`. The theorem that singular homology satisfies the axioms and the consequences of the axioms are not formalised in Mathlib. The files `Basic` by Andrew Yang and `HomotopyInvariance` by Joël Riou and Fabian Odermatt in the folder `AlgebraicTopology/SingularHomology` contain two parts of that theorem, the homotopy invariance of the singular homology of spaces and the homology of a point. The exact sequence, homotopy invariance for pairs, and excision for singular homology are formalised in Tau Ceti, in the folder `TauCeti/AlgebraicTopology`.
