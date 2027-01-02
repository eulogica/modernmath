(sec-polish-metric-spaces)=
# Classification of Polish metric spaces

The distances between the terms of a dense sequence code a nonempty Polish
metric space, including a finite one. Closed subsets of the Urysohn space
provide another coding, with the same Borel complexity for isometry. Isometry
of compact metric spaces is smooth. Isometry of all Polish metric spaces
and homeomorphism of compact metric spaces are both Borel bireducible with the
universal orbit equivalence relation of Polish group actions. Homeomorphism
attains the same complexity on continua, on locally connected continua, and on the
continua in the Hilbert cube that are locally star-convex. For the last class there is
a continuous reduction from homeomorphism of compact metric spaces whose values are all
star-convex with the same centre.

(sec-isometry-polish-metric-spaces)=
## Codes and isometry

:::{prf:definition} The Urysohn space
:label: def-urysohn-space

A Polish metric space is *universal* if every Polish metric space embeds
isometrically into it, and *ultrahomogeneous* if every isometry between
finite subsets extends to an isometry of the whole space. The *Urysohn
space* $\mathbb{U}$ is a universal, ultrahomogeneous Polish metric space; any
two Polish metric spaces with these properties are isometric. Its
isometry group $\mathrm{Iso}(\mathbb{U})$ is a universal Polish group
({prf:ref}`thm-uspenskij-urysohn`).
:::

:::{prf:definition} Codes of Polish metric spaces
:label: def-metric-codes

Let $\mathcal{X}\subseteq[0,\infty)^{\mathbb{N}\times\mathbb{N}}$ consist of the
pseudometrics $r=(r_{i,j})$, where $r_{i,i}=0$, $r_{i,j}=r_{j,i}$, and
$r_{i,j}\leq r_{i,k}+r_{k,j}$ for all $i,j,k$. These are closed conditions in the
product topology, so $\mathcal{X}$ is Polish. For $r\in\mathcal{X}$, let $X_r$
be the completion of the metric quotient of $\mathbb{N}$ by the relation
$i\sim j$ if $r_{i,j}=0$. The triangle inequality makes the quotient distance
well defined. For a nonempty Polish metric space, take the
distances between the terms of a dense sequence, allowing repetitions. In
particular a sequence can list every point of a finite space and then repeat
points.

Alternatively, use the nonempty closed subsets of $\mathbb{U}$, with the
relative Effros Borel structure. Write $\cong_i$ for isometry on either coding
space. The empty space can be included by adjoining one isolated code to
$\mathcal{X}$ and using $\emptyset$ in $F(\mathbb{U})$.
:::

:::{prf:proposition}
:label: prop-metric-coding-reductions

The pseudometric coding and the Effros Borel coding are Borel bireducible
for isometry. The reductions send every code to a code of an isometric space.
:::

:::{prf:proof}
On nonempty closed subsets $F$ of $\mathbb{U}$, choose Borel functions
$s_n(F)\in F$ whose values are dense in $F$, by the
Kuratowski–Ryll-Nardzewski selection theorem. The matrix
$(d(s_i(F),s_j(F)))_{i,j\in\mathbb{N}}$ is Borel in $F$ and codes $F$.

For the reverse direction, fix $u_0\in\mathbb{U}$. Given Borel choices
$u_i(r)$ for $i<n$ realising the distances $r_{i,j}$ for $i,j<n$, let

$$
A_n(r)=\{u\in\mathbb{U}:d(u,u_i(r))=r_{i,n}\text{ for every }i<n\}.
$$

Universality and finite ultrahomogeneity give the finite metric extension
property of $\mathbb{U}$, so $A_n(r)$ is nonempty and closed. For an open ball
$B(c,t)$ it satisfies

$$
A_n(r)\cap B(c,t)\neq\emptyset
\quad\Longleftrightarrow\quad
\max_{i<n}|r_{i,n}-d(c,u_i(r))|<t.
$$

The maximum is a lower bound on the distance to $c$ of any realisation.
It is at most $r_{i,n}+d(c,u_i(r))$ for each $i<n$, by the triangle inequalities
on the given distances. It therefore gives a consistent distance from the new
point to $c$. The finite extension property realises that distance after
identifying points at distance zero. Using a countable basis of balls, the
display shows that $A_n$ is Effros Borel. A Borel selector gives $u_n(r)$.
Finally, $r\mapsto\overline{\{u_n(r):n\in\mathbb{N}\}}$ is Effros Borel, since
a closure hits an open set exactly when the sequence hits it. This closure is
isometric to $X_r$. The two maps extend by matching the two empty-space codes.
:::

:::{prf:theorem} Isometry of compact metric spaces
:label: thm-gromov-compact

Isometry of compact metric spaces is smooth.
:::

:::{prf:theorem}
:label: thm-graphs-below-isometry

Isomorphism of countable graphs is Borel reducible to isometry of Polish metric
spaces; in particular, isometry of Polish metric spaces is not smooth.
:::

:::{prf:theorem} Isometry as an orbit equivalence relation
:label: thm-isometry-orbit

Let $E_I$ be the orbit equivalence relation of the action of
$\mathrm{Iso}(\mathbb{U})$ on $F(\mathbb{U})$. Then ${\cong_i}\leq_BE_I$: isometry of
Polish metric spaces is Borel reducible to an orbit equivalence relation of a
Polish group action. The reduction acts on
$F(\mathbb{U})$ and sends the empty set to itself.
:::

:::{prf:theorem} Universality of isometry
:label: thm-clemens-gao-kechris

For every Polish group $G$ and Borel $G$-space $X$, $E^X_G\leq_B{\cong_i}$.
Consequently $E_I$ is a universal orbit
equivalence relation, and isometry of Polish metric spaces is Borel bireducible
with the universal orbit equivalence relation $E_{\mathrm{orb}}$.
:::

:::{prf:remark}
:label: rem-metric-subclasses

On smaller classes
of Polish metric spaces the complexity of isometry can be lower. Isometry of
ultrametric Polish spaces, and isometry of zero-dimensional locally compact Polish
metric spaces, are Borel bireducible with isomorphism of countable graphs; isometry of
zero-dimensional Polish metric spaces is not Borel reducible to isomorphism of
countable graphs; and
isometry of connected locally compact Polish metric spaces is Borel bireducible
with $E_\infty$.
:::

(sec-homeomorphism-compact-continua)=
## Homeomorphism of compact spaces and continua

:::{prf:definition} Other classifications of metric spaces
:label: def-metric-equivalences

Metric spaces $X$ and $Y$ are *homeomorphic*, *uniformly
homeomorphic*, or *Lipschitz isomorphic* if there is a bijection $f\colon X\to Y$
such that $f$ and $f^{-1}$ are continuous, uniformly continuous, or Lipschitz, and
*isometrically biembeddable* if each embeds isometrically into the other. On the space of codes of Polish metric spaces,
uniform homeomorphism, Lipschitz isomorphism, and isometric biembeddability are
analytic equivalence relations.
:::

:::{prf:proposition}
:label: prop-homeomorphism-compact

Let $\approx$ be homeomorphism of Polish metric spaces and $\approx_c$ its
restriction to compact metric spaces. Then $\approx$ is $\boldsymbol{\Sigma}^1_2$, $\approx_c$ is analytic, and $=^+\leq_B\approx_c$.

For homeomorphism of nonempty compact metric spaces we also use the Vietoris
hyperspace $K(Q)$ of nonempty compact subsets of the Hilbert cube
$Q=[0,1]^{\mathbb{N}}$. To pass from nonempty compact codes in the matrix model
to $K(Q)$, use {prf:ref}`prop-metric-coding-reductions` and a fixed
topological embedding $\mathbb{U}\to Q$. On compact subsets the image map is
Borel by the open-set hit tests. In the reverse direction take the distances,
in a fixed compatible metric on $Q$, between the terms of a Borel dense
sequence in each compact subset. These maps preserve homeomorphism types.
Compactness of a completed matrix code is Borel. Total boundedness means that
for each $k\geq1$ some finite initial segment is a $1/k$-net of the dense
sequence.
:::

:::{prf:theorem} Homeomorphism of compact metric spaces
:label: thm-zielinski-compact-homeomorphism

On $K(Q)$, homeomorphism of compact metric spaces is Borel bireducible with
$E_{\mathrm{orb}}$, the universal orbit equivalence relation of Polish group
actions.
:::

:::{prf:proof}
For the upper reduction, embed $Q$ as a $Z$-set in $Q$,
for example as the face with first coordinate zero. Each compact subset of
that face is a $Z$-set, and a homeomorphism between two such subsets extends
to an autohomeomorphism of $Q$. Taking images under the fixed embedding thus
reduces intrinsic homeomorphism to the orbit relation of $\mathrm{Homeo}(Q)$
on $K(Q)$.
The lower reduction is given here without proof. It starts from affine
homeomorphism of metrizable Choquet simplices and uses closed relations and
isolated points to code the affine structure in the homeomorphism type of a
compact space.
If the empty compactum is included, give it a separate value in the upper
orbit model by adjoining one fixed point to that model's domain.
:::

:::{prf:theorem} Homeomorphism of continua
:label: thm-chang-gao-continua

Homeomorphism of continua, the nonempty connected compact metric spaces, is
Borel bireducible with $E_{\mathrm{orb}}$. The lower reduction can be chosen with
path-connected values.

For the upper reduction apply {prf:ref}`thm-zielinski-compact-homeomorphism`
to the inclusion of the closed subspace of continua in $K(Q)$. Its restriction
gives the upper reduction on path-connected continua with the trace Borel
structure. The domain of all path-connected continua is not a Borel subset of
$K(Q)$ by the Ajtai–Becker theorem on path-connected compacta in
$\mathbb{R}^3$ and a fixed embedding of $\mathbb{R}^3$ in $Q$. The path-connected assertion uses the
trace Borel structure for both reductions.
:::

(sec-star-convex-continua)=
## Star-convex and locally connected continua

The statements from {prf:ref}`def-star-convex-continua` to {prf:ref}`cor-star-convex-continua`
determine the complexity of homeomorphism on continua that are locally star-convex in the
Hilbert cube. A compact set $K\subseteq Q$ is recorded as the contact set of two concave roofs
over a Hilbert cube. Finite-dimensional pages are attached to the hypographs of the two roofs,
of even dimension for one and of odd dimension for the other, so that the topology of the union
determines both hypographs, and hence $K$.

:::{prf:definition} Locally star-convex continua
:label: def-star-convex-continua

For points $p,q$ of a real vector space let $[p,q]=\{(1-s)p+sq:0\leq s\leq1\}$. A
subset $S$ of a real vector space is *star-convex* with *centre*
$c\in S$ if $[c,q]\subseteq S$ for every $q\in S$. A subset $X$ of a real
topological vector space is *locally star-convex* if every $p\in X$ has a
basis of neighbourhoods in $X$ that are star-convex. A neighbourhood of $p$ in
$X$ is a subset of $X$ whose interior relative to $X$ contains $p$, and the
centre of a star-convex neighbourhood of $p$ may differ from $p$.

A *continuum* is a nonempty connected compact metrizable space. The continua
in the Hilbert cube $Q=[0,1]^{\mathbb{N}}$ are the connected members of the
hyperspace $K(Q)$ of nonempty compact subsets of $Q$
({prf:ref}`prop-homeomorphism-compact`). For them, star-convexity and
local star-convexity refer to the affine structure of
$\mathbb{R}^{\mathbb{N}}\supseteq Q$, so they depend on the embedding in $Q$.
Homeomorphism of such continua is homeomorphism of the spaces themselves, with no
condition on the embeddings.
:::

:::{prf:lemma}
:label: lem-star-convex-borel

The star-convex members of $K(Q)$ form a closed subset of $K(Q)$, and the locally
star-convex continua in $Q$ form an $F_{\sigma\delta}$ subset of $K(Q)$.
:::

:::{prf:proof}
Fix a compatible metric on $Q$ and write $B(p,r)$ for its open balls. Let
$\mathcal{C}$ be the set of star-convex members of $K(Q)$. Let
$C^l\in\mathcal{C}$ converge to $C$ in $K(Q)$, with centres $c^l$, and pass to a
subsequence such that $c^l$ converges to a point $c$, which belongs to $C$. Every
$q\in C$ is a limit of points $q^l\in C^l$, and $(1-s)c^l+sq^l\in C^l$ converges to
$(1-s)c+sq$ for every $s\in[0,1]$. Hence $[c,q]\subseteq C$, and $\mathcal{C}$ is
closed.

For $m,N,k\geq1$ let $\mathcal{L}_{m,N,k}$ be the set of $X\in K(Q)$ for which
there are $C_1,\dots,C_N\in\mathcal{C}$, contained in $X$ and of diameter at most
$1/m$, such that for every $p\in X$ some $C_i$ contains $X\cap B(p,1/k)$. These
conditions on $(X,C_1,\dots,C_N)$ are closed in $K(Q)^{N+1}$. This is clear for
the inclusions and the diameters. For the last condition, let
$(X^l,C^l_1,\dots,C^l_N)$ satisfy it and converge to $(X,C_1,\dots,C_N)$, and let
$p\in X$. Choose $p^l\in X^l$ converging to $p$, and pass to a subsequence such
that the same $i$ has $X^l\cap B(p^l,1/k)\subseteq C^l_i$ for every $l$. If
$q\in X\cap B(p,1/k)$, choose $q^l\in X^l$ converging to $q$. Then
$q^l\in B(p^l,1/k)$ for all large $l$, so $q^l\in C^l_i$ and $q\in C_i$. Since
$K(Q)^N$ is compact, the projection $\mathcal{L}_{m,N,k}$ of this closed set is
closed.

A continuum $X$ in $Q$ is locally star-convex if and only if it belongs to
$\bigcap_m\bigcup_{N,k}\mathcal{L}_{m,N,k}$. If $X$ is locally star-convex and $m\geq1$,
every point of $X$ has a star-convex neighbourhood in $X$ of diameter at most $1/m$. The
closure of this neighbourhood has the same diameter and is star-convex with the same
centre. By compactness, finitely many of these closures have relative interiors that
cover $X$, and a Lebesgue number of this cover gives $k$. Conversely, if $X$ belongs to
this set, then for every $m$ each point of $X$ has one of the corresponding sets $C_i$
as a star-convex neighbourhood in $X$ of diameter at most $1/m$, so $X$ is locally
star-convex. Finally, the connected members of $K(Q)$ form a closed set, since a
disconnected member is contained in the union of two disjoint open sets and meets both,
and so do all nearby members.
:::

:::{prf:definition} Hypograph spaces
:label: def-hypograph-spaces

Let $H=\prod_{j\geq1}[0,1]^2$, with points $z=(z_j)_{j\geq1}$ and blocks
$z_j=(x_j,y_j)$, and write also $z=(x,y)$ with $x=(x_j)_{j\geq1}$ and
$y=(y_j)_{j\geq1}$. For $n\geq1$ let $H_n$ be the set of $z\in H$ with $z_j=0$ for
every $j>n$, and let $P_n\colon H\to H_n$ replace the blocks $z_j$ with $j>n$ by
$0$. Give $H$ the metric of the norm

$$
\|z\|^2=\frac14\sum_{j\geq1}2^{-j}(x_j^2+y_j^2),
$$

which induces the product topology, and write $\langle\cdot,\cdot\rangle$ for the
corresponding inner product. Number the coordinates of $Q$ by $j\geq1$, and embed
$Q$ in $H$ by

$$
i(a)_j=\Bigl(\frac14+\frac{a_j}2,\frac12\Bigr).
$$

Let $K$ be a nonempty compact subset of $Q$. Put $\widehat{K}=i(K)$, and define
the two *roofs* $f,g_K\colon H\to\mathbb{R}$ by

$$
f(z)=1-\|z\|^2,\qquad
g_K(z)=f(z)+\frac12\operatorname{dist}(z,\widehat{K})^2.
$$

Let $A=H\times[0,3]$, and let

$$
R=\{(z,t)\in A:t\leq f(z)\},\qquad
S_K=\{(z,t)\in A:t\leq g_K(z)\}
$$

be the hypographs. For $n\geq1$ put $R_n=R\cap(H_n\times[0,3])$ and
$S_{K,n}=S_K\cap(H_n\times[0,3])$.

Let $D=\prod_{n\geq1}([0,1]\times[0,1]^2)$. Let $I_n\subseteq D$ be the interval of
the points whose coordinates vanish except possibly the first coordinate of block
$n$, and $J_n\subseteq D$ the square of the points whose coordinates vanish except
possibly the last two coordinates of block $n$. The *hypograph space* of $K$
is

$$
\begin{aligned}
Z_K&=(A\times\{0\})\cup\bigcup_{n\geq1}
\bigl((R_n\times I_n)\cup(S_{K,n}\times J_n)\bigr)\\
&\subseteq H\times[0,3]\times D.
\end{aligned}
$$

Its *core* is $A\times\{0\}$, its *pages* of index $n$ are $R_n\times I_n$, attached to
$R$, and $S_{K,n}\times J_n$, attached to $S_K$. The *bases* of these pages are
$R_n\times\{0\}$ and $S_{K,n}\times\{0\}$. Fix a homeomorphism
$\theta\colon H\times[0,3]\times D\to Q$ that divides the coordinate in $[0,3]$ by $3$
and takes all the coordinates, in a fixed order, as the coordinates of $Q$. It maps
segments onto segments and the origin to the origin. Put
$\Phi(K)=\theta(Z_K)\subseteq Q$.
:::

:::{prf:lemma} Extension of homeomorphisms
:label: lem-block-cube-extension

With the notation of {prf:ref}`def-hypograph-spaces`, let $K,L\in K(Q)$ and
let $h\colon K\to L$ be a homeomorphism. There is a homeomorphism $U\colon H\to H$
such that $U(i(a))=i(h(a))$ for every $a\in K$ and $U(H_n)=H_n$ for every
$n\geq1$.
:::

:::{prf:proof}
Let $M=\prod_{j\geq1}[0,1]$, so that $H$ is the set of pairs $(x,y)$ with
$x,y\in M$. For $a\in Q$ let $a'\in M$ have the coordinates $a'_j=1/4+a_j/2$, and
let $\mathbf{m}\in M$ have all its coordinates equal to $1/2$, so that
$i(a)=(a',\mathbf{m})$. By Tietze's extension theorem there are continuous
functions $F_j,G_j\colon M\to[1/4,3/4]$ such that $F_j(a')=h(a)'_j$ for $a\in K$
and $G_j(b')=h^{-1}(b)'_j$ for $b\in L$. For $s\in[1/4,3/4]$ let $\beta_s$ be the
increasing homeomorphism of $[0,1]$ that fixes $0$ and $1$, maps $1/2$ to $s$, and
is affine on $[0,1/2]$ and on $[1/2,1]$. Both $\beta_s(r)$ and $\beta_s^{-1}(r)$
are continuous in $(s,r)$.

Define two shears and a swap of $H$ by

$$
\begin{aligned}
V_1(x,y)&=\bigl(x,(\beta_{F_j(x)}(y_j))_j\bigr),\\
V_2(x,y)&=\bigl((\beta_{G_j(y)}^{-1}(x_j))_j,y\bigr),\\
V_3(x,y)&=(y,x).
\end{aligned}
$$

They are continuous, since each coordinate is. They are homeomorphisms: the
inverse of $V_1$ is $(x,y)\mapsto(x,(\beta_{F_j(x)}^{-1}(y_j))_j)$, the inverse of
$V_2$ is $(x,y)\mapsto((\beta_{G_j(y)}(x_j))_j,y)$, and $V_3$ is its own inverse.
Let $U=V_3V_2V_1$. For $a\in K$ the successive images of $i(a)$ are

$$
(a',\mathbf{m})\mapsto(a',h(a)')\mapsto(\mathbf{m},h(a)')\mapsto(h(a)',\mathbf{m})
=i(h(a)).
$$

The first step holds because $\beta_{F_j(a')}(1/2)=F_j(a')=h(a)'_j$, and the second
because $G_j(h(a)')=a'_j$ and $\beta_{a'_j}^{-1}(a'_j)=1/2$. Since every $\beta_s$
fixes $0$, the maps $V_1,V_2,V_3$ and their inverses send a point whose block $j$
is $0$ to a point whose block $j$ is $0$. Hence each of them maps $H_n$ onto $H_n$,
and so does $U$.
:::

:::{prf:lemma} The two roofs
:label: lem-hypograph-roofs

With the notation of {prf:ref}`def-hypograph-spaces`, let $K\in K(Q)$.

1. The functions $f$ and $g_K$ are continuous and concave, and
   $1/2\leq f\leq g_K\leq5/4$.
1. $f(P_nz)\geq f(z)$ and $g_K(P_nz)\geq g_K(z)$ for every $z\in H$ and
   $n\geq1$.
1. The sets $R$ and $S_K$ are compact and convex. Their frontiers relative to
   $A$ are the graphs of $f$ and of $g_K$, and the intersection of the two
   frontiers is $\{(z,f(z)):z\in\widehat{K}\}$, which is homeomorphic to $K$.
:::

:::{prf:proof}
(1) Continuity is clear. Since $\|z\|^2\leq1/2$ on $H$ and the squared diameter of
$H$ is at most $1/2$, we have $1/2\leq f\leq1$ and $f\leq g_K\leq f+1/4$. The
function $f$ is concave because $\|z\|^2$ is convex. Expanding $\|z-u\|^2$ gives

$$
g_K(z)=1-\frac12\|z\|^2+\frac12\min_{u\in\widehat{K}}
\bigl(\|u\|^2-2\langle z,u\rangle\bigr),
$$

where the minimum of affine functions of $z$ is concave. So $g_K$ is concave.

(2) All the coordinates of $z$ and of $u\in\widehat{K}$ are nonnegative, so
$\|P_nz\|^2\leq\|z\|^2$ and $\langle P_nz,u\rangle\leq\langle z,u\rangle$. The first
inequality gives $f(P_nz)\geq f(z)$. By the two inequalities, replacing $z$ by
$P_nz$ in the displayed formula decreases neither $-\frac12\|z\|^2$ nor any of the
functions $\|u\|^2-2\langle z,u\rangle$, hence not their minimum either. So
$g_K(P_nz)\geq g_K(z)$.

(3) The hypographs of continuous concave functions on $H$, cut off at height $0$,
are closed and convex in the compact convex set $A$. The points of $A$ with
$t<f(z)$ form an open subset of $A$ contained in $R$, and those with $t>f(z)$ form
an open set disjoint from $R$. A point $(z,f(z))$ belongs to $R$ and is a limit of
points $(z,t)$ with $f(z)<t\leq3$, since $f(z)<3$. So the frontier of $R$ is the
graph of $f$. The same argument applies to $S_K$, since $g_K<3$. The two graphs
meet over the points $z$ with $\operatorname{dist}(z,\widehat{K})=0$, which are the
points of the compact set $\widehat{K}=i(K)$, and $z\mapsto(z,f(z))$ is an
embedding.
:::

:::{prf:lemma} Star centres
:label: lem-hypograph-star-convex

With the notation of {prf:ref}`def-hypograph-spaces`, let $K\in K(Q)$. The
space $Z_K$ is a continuum and is star-convex with centre the origin of
$H\times[0,3]\times D$. Every point of $Z_K$ has a basis of neighbourhoods in $Z_K$
that are relatively open and star-convex.
:::

:::{prf:proof}
Give $D$ the metric $d_D(v,w)=\sum_{n\geq1}2^{-n}\|v_n-w_n\|_\infty$, where
$v_n,w_n\in[0,1]^3$ are the blocks of $v,w$. The points of a page of index $n$ have
$D$-coordinate at distance at most $2^{-n}$ from $0$. A sequence in $Z_K$ has a
subsequence in the core, or in one page, or in pages whose indices tend to
infinity. The core and each page are compact. In the last case a further
subsequence converges in $H\times[0,3]\times D$, and the $D$-coordinate of its limit
is $0$, so the limit is in the core. Hence $Z_K$ is compact. The core and the pages
are convex by {prf:ref}`lem-hypograph-roofs`, and all contain the origin, since
$f\geq0$ and $g_K\geq0$. So $Z_K$ is star-convex with centre the origin, and
therefore connected.

Let $(z,t,v)\in Z_K$ with $v\neq0$. Some coordinate of $v$ is positive. The points
of $Z_K$ at which this coordinate is positive form a relatively open set contained
in one page. The intersections of this set with the convex open neighbourhoods of
$(z,t,v)$ in $H\times[0,3]\times D$ are convex, and they form a basis of
neighbourhoods of $(z,t,v)$ in $Z_K$.

Let $p=(z,t,0)$ be a point of the core and let $O$ be a neighbourhood of $p$ in
$Z_K$. Call $R$ *active* if $(z,t)\in R$, and $S_K$ active if $(z,t)\in S_K$.
Since $R$ and $S_K$ are closed, there is a convex open neighbourhood $W$ of $p$ in
$H\times[0,3]\times D$ such that $W\cap Z_K\subseteq O$ and the projection of $W$ to
$A$ is disjoint from each of $R$ and $S_K$ that is not active. So every page that
meets $W$ is attached to an active set.

Suppose first that infinitely many blocks of $z$ are nonzero. The points
$c_m=(P_mz,t,0)$ of the core converge to $p$. Choose $m$ such that $c_m\in W$ and
the block $z_m$ is nonzero, and let $\zeta>0$ be the value at $z$ of a nonzero
coordinate of block $m$. Let $W'$ be the set of points of $W$ at which this
coordinate is greater than $\zeta/2$. It is the intersection of $W$ with an open
half-space, so it is open and convex. It contains $p$, and it contains $c_m$,
because $z$ and $P_mz$ have the same block $m$. It is disjoint from the pages of
index $n<m$, because block $m$ vanishes on $H_n$. We show that $W'\cap Z_K$ is
star-convex with centre $c_m$. Let $q\in W'\cap Z_K$. Then $[c_m,q]\subseteq W'$. If
$q$ is in the core, so is $[c_m,q]$. Otherwise $q$ is in a page of index $n\geq m$
attached to an active set. If this set is $R$, then $t\leq f(z)\leq f(P_mz)$ by
{prf:ref}`lem-hypograph-roofs`(2), so $(P_mz,t)\in R_m\subseteq R_n$. If it is
$S_K$, then $t\leq g_K(z)\leq g_K(P_mz)$ in the same way, so
$(P_mz,t)\in S_{K,m}\subseteq S_{K,n}$. In both cases $c_m$ belongs to the base of
the page that contains $q$, and $[c_m,q]$ is contained in this page, which is
convex. Thus $W'\cap Z_K$ is a relatively open star-convex neighbourhood of $p$
contained in $O$.

If $z\neq0$ has only finitely many nonzero blocks, let $m$ be the index of the last
one. Then $P_mz=z$ and $c_m=p$, and the same argument applies. If $z=0$, take
$W'=W$ and the centre $p$. Since $0\in H_n$ for every $n$, the point $p$ belongs to
every page attached to an active set, and $W\cap Z_K$ is star-convex with centre
$p$.
:::

:::{prf:lemma} Recovery of the input
:label: lem-hypograph-recovery

With the notation of {prf:ref}`def-hypograph-spaces`, let $K,L\in K(Q)$. Every
homeomorphism from $Z_K$ onto $Z_L$ maps the core of $Z_K$ onto the core of $Z_L$,
$R\times\{0\}$ onto $R\times\{0\}$, and $S_K\times\{0\}$ onto $S_L\times\{0\}$. If
$Z_K$ and $Z_L$ are homeomorphic, then $K$ and $L$ are homeomorphic.
:::

:::{prf:proof}
Dimension means covering dimension. A neighbourhood of a point of the core contains,
for every $d$, a copy of $[0,1]^d$ in the core, obtained by varying $d$ of the
coordinates of $H$ that a basic open neighbourhood leaves unrestricted. So it is not
finite-dimensional. A point $(z,t,v)\in Z_K$ with $v\neq0$ has a neighbourhood
contained in one page, hence in a finite-dimensional Euclidean space. The core is
therefore the set of points of $Z_K$ that have no finite-dimensional neighbourhood.

The complement of the core is the disjoint union of the sets
$R_n\times(I_n\setminus\{0\})$ and $S_{K,n}\times(J_n\setminus\{0\})$ for $n\geq1$. The
first is the set of points of $Z_K$ at which the first coordinate of block $n$ of $D$ is
positive, and the second the set at which one of the last two coordinates of this block
is positive, so both are open in $Z_K$. They are path connected, since $R_n$ and
$S_{K,n}$ are convex and $I_n\setminus\{0\}$ and $J_n\setminus\{0\}$ are path connected.
So they are the connected components of the complement of the core. By
{prf:ref}`lem-hypograph-roofs`(1), $R_n$ and $S_{K,n}$ contain $H_n\times[0,1/2]$, so
they have nonempty interior in $H_n\times[0,3]$, which has dimension $2n+1$. The
component $R_n\times(I_n\setminus\{0\})$ is contained in a Euclidean space of dimension
$2n+2$ and contains a ball of that space, so its dimension is $2n+2$. In the same way
$S_{K,n}\times(J_n\setminus\{0\})$ has dimension $2n+3$. The parity of the dimension
thus tells the two families of components apart.

The closure in $Z_K$ of the component $R_n\times(I_n\setminus\{0\})$ is
$R_n\times I_n$, which meets the core in the base $R_n\times\{0\}$. The closure of
$\bigcup_nR_n$ in $A$ is $R$, since for $(z,t)\in R$ the points $(P_nz,t)$ belong to
$R_n$ by {prf:ref}`lem-hypograph-roofs`(2) and converge to $(z,t)$. So
$R\times\{0\}$ is the closure of the union, over the components of even dimension,
of the intersections of their closures with the core. In the same way
$S_K\times\{0\}$ is obtained from the components of odd dimension. This proves the
first statement. A homeomorphism from $Z_K$ onto $Z_L$ therefore maps the
intersection of the frontiers of $R\times\{0\}$ and $S_K\times\{0\}$ relative to the
core onto the corresponding intersection for $L$, and by
{prf:ref}`lem-hypograph-roofs`(3) these are homeomorphic to $K$ and to $L$.
:::

:::{prf:proposition} A continuous reduction
:label: prop-star-convex-coding

With the notation of {prf:ref}`def-hypograph-spaces`, $\Phi$ is a continuous map
from $K(Q)$ to $K(Q)$, and for all $K,L\in K(Q)$ the spaces $K$ and $L$ are
homeomorphic if and only if $\Phi(K)$ and $\Phi(L)$ are homeomorphic. For every
$K\in K(Q)$ the space $\Phi(K)$ is a continuum, it is star-convex with centre the
origin of $Q$, the same point for every $K$, and each of its points has a basis of
neighbourhoods in $\Phi(K)$ that are relatively open and star-convex.
:::

:::{prf:proof}
The map $\theta$ is a homeomorphism that maps segments onto segments and the origin
to the origin. So the last statement is {prf:ref}`lem-hypograph-star-convex`, and
$\Phi$ is defined on $K(Q)$. If $\Phi(K)$ and $\Phi(L)$ are homeomorphic, so are
$Z_K$ and $Z_L$, and $K$ and $L$ are homeomorphic by
{prf:ref}`lem-hypograph-recovery`.

*Homeomorphic inputs.* Let $h\colon K\to L$ be a homeomorphism, and let $U$ be
the homeomorphism of $H$ given by {prf:ref}`lem-block-cube-extension`, so that
$U(\widehat{K})=\widehat{L}$ and $U(H_n)=H_n$ for every $n$. For $z\in H$,
{prf:ref}`lem-hypograph-roofs`(1) gives

$$
0<f(z)\leq g_K(z)<3,\qquad 0<f(Uz)\leq g_L(Uz)<3.
$$

The middle inequality on the left is an equality exactly when $z\in\widehat{K}$, and
the one on the right exactly when $Uz\in\widehat{L}$. These conditions are
equivalent, so there is a unique increasing homeomorphism $\lambda_z$ of $[0,3]$ that
maps $0,f(z),g_K(z),3$ to $0,f(Uz),g_L(Uz),3$, in this order, and is affine between
consecutive distinct points of the first list. Let $V(z,t)=(Uz,\lambda_z(t))$. This is
a bijection of $A$ onto itself.

The map $V$ is continuous, also where the strip between the two roofs collapses. Let
$b_0=0$, $b_1=f$, $b_2=g_K$, $b_3=3$ and $b'_0=0$, $b'_1=f$, $b'_2=g_L$, $b'_3=3$ as
functions on $H$. For $k=1,2,3$ define maps $H\times[0,1]\to A$ by

$$
\begin{aligned}
\pi_k(z,s)&=\bigl(z,(1-s)b_{k-1}(z)+sb_k(z)\bigr),\\
\pi'_k(z,s)&=\bigl(Uz,(1-s)b'_{k-1}(Uz)+sb'_k(Uz)\bigr).
\end{aligned}
$$

Then $V\circ\pi_k=\pi'_k$. This holds where $b_{k-1}(z)<b_k(z)$ because $\lambda_z$ is
affine on $[b_{k-1}(z),b_k(z)]$. In the remaining case $k=2$ and $z\in\widehat{K}$,
and then $\pi_2(z,s)=(z,f(z))$ and $\pi'_2(z,s)=(Uz,f(Uz))=V(z,f(z))$ for every $s$.
The maps $\pi_1,\pi_2,\pi_3$ together form a continuous map from the disjoint union of
three copies of the compact space $H\times[0,1]$ onto the Hausdorff space $A$, which
is a quotient map. Since the maps $V\circ\pi_k=\pi'_k$ are continuous, $V$ is
continuous. As a continuous bijection of a compact Hausdorff space onto itself, $V$
is a homeomorphism.

By construction $V$ maps the points with $t\leq f(z)$ onto the points with
$t\leq f(z)$, and those with $t\leq g_K(z)$ onto those with $t\leq g_L(z)$. Since
$U(H_n)=H_n$, it follows that $V(R_n)=R_n$ and $V(S_{K,n})=S_{L,n}$ for every $n$. So
$(z,t,v)\mapsto(V(z,t),v)$ maps $Z_K$ homeomorphically onto $Z_L$, and $\Phi(K)$ and
$\Phi(L)$ are homeomorphic.

*Continuity of $\Phi$.* Use on $H\times[0,3]\times D$ the sum of the metric of $H$,
the usual metric of $[0,3]$, and a compatible metric of $D$. Let $K,L\in K(Q)$ and let
$\delta$ be the Hausdorff distance between $\widehat{K}$ and $\widehat{L}$ in $H$. For
$z\in H$ the distances from $z$ to $\widehat{K}$ and to $\widehat{L}$ differ by at most
$\delta$ and are at most $\operatorname{diam}(H)\leq1$, so

$$
|g_K(z)-g_L(z)|=\frac12\bigl|\operatorname{dist}(z,\widehat{K})^2
-\operatorname{dist}(z,\widehat{L})^2\bigr|\leq\operatorname{diam}(H)\,\delta
\leq\delta.
$$

Clipping the height, $(z,t,v)\mapsto(z,\min(t,g_L(z)),v)$, maps the page
$S_{K,n}\times J_n$ into the page $S_{L,n}\times J_n$ and moves every point by at most
$\delta$, whatever $n$ is. The core and the pages $R_n\times I_n$ are the same for $K$
and for $L$. So every point of $Z_K$ is at distance at most $\delta$ from a point of
$Z_L$, and by symmetry the Hausdorff distance between $Z_K$ and $Z_L$ is at most
$\delta$. Since $K\mapsto\widehat{K}$ is continuous and $\theta$ induces a homeomorphism
of the hyperspaces, $\Phi$ is continuous.
:::

:::{prf:theorem} Homeomorphism of locally star-convex continua
:label: thm-ciesla-locally-star-convex-continua

On the $F_{\sigma\delta}$ set of locally star-convex continua in $Q$, homeomorphism is
Borel bireducible with the universal orbit equivalence relation $E_{\mathrm{orb}}$ of
Polish group actions.
:::

:::{prf:proof}
For the lower bound, $E_{\mathrm{orb}}$ is Borel
reducible to homeomorphism on $K(Q)$ by
{prf:ref}`thm-zielinski-compact-homeomorphism`. The map $\Phi$ of
{prf:ref}`prop-star-convex-coding` is continuous, its values are locally
star-convex continua, and it reduces homeomorphism on $K(Q)$ to homeomorphism of its
values. The composite is a Borel reduction of $E_{\mathrm{orb}}$ to homeomorphism of
locally star-convex continua.

For the upper bound, compose the inclusion of the set of locally star-convex continua
in $K(Q)$ with the upper reduction in the proof of
{prf:ref}`thm-zielinski-compact-homeomorphism`. That reduction takes images under a
fixed embedding of $Q$ in itself, and two continua are homeomorphic if and only if
their images are in the same orbit of $\mathrm{Homeo}(Q)$ on the ambient hyperspace
$K(Q)$. The orbit equivalence relation of this action is Borel reducible to
$E_{\mathrm{orb}}$.
:::

:::{prf:corollary}
:label: cor-star-convex-continua

The continua in $Q$ that are both star-convex and locally star-convex form a Borel
subset of $K(Q)$, on which homeomorphism is Borel bireducible with $E_{\mathrm{orb}}$.
:::

:::{prf:proof}
The set is Borel by {prf:ref}`lem-star-convex-borel`. The values of $\Phi$ belong to
it by {prf:ref}`prop-star-convex-coding`, so the lower reduction in the proof of
{prf:ref}`thm-ciesla-locally-star-convex-continua`, the composite of the lower
reduction of {prf:ref}`thm-zielinski-compact-homeomorphism` with $\Phi$, takes its
values in this set. The upper bound is the restriction of the upper bound of
{prf:ref}`thm-ciesla-locally-star-convex-continua`.
:::

:::{prf:remark} Cones over convex bases
:label: rem-ciesla-cones

Another construction attaches to a carrier in $Q$ sequences of cones over countably many closed
convex bases, each cone in an auxiliary coordinate direction of its own, and segments at the
apices of the cones. In this embedding, cones over disjoint bases can approach the same point
$p$ of the carrier. When the construction is applied twice, this happens for bases of the form
$(\{b_n\}\times S_1\times S_2)\times[0,1]_{5n+2}$, where $S_1,S_2$ are fixed cones of the inner
space and the $b_n$ are its apices, which accumulate at its carrier. Every neighbourhood of such
a point $p$ contains points of two of the cones over disjoint bases, at heights strictly between
$0$ and $1$, and it is not star-convex. A centre on the carrier would belong to both bases,
since the segments from it to the two points would run in the two closed cones. A centre off the
carrier would give a segment with two nonzero auxiliary coordinates at its interior points,
whereas the points of the space have at most one. So the continua constructed in this way are
not locally star-convex in the given embedding.

Moreover, to extend a homeomorphism between two carriers to the attached cones, one requires
it to be affine on every base. This is a further condition when one of the bases is a distinguished copy of
the whole cube $Q$. The hypograph spaces avoid both difficulties. A lower reduction from affine homeomorphism of metrizable Choquet simplices to homeomorphism of locally
star-convex continua is the
composite of the reduction of that relation to homeomorphism of compact metric
spaces with the map $\Phi$ of {prf:ref}`prop-star-convex-coding`.
:::

:::{prf:theorem} Homeomorphism of locally connected continua
:label: thm-ciesla-locally-connected-continua

The locally connected continua in $Q$ form an $F_{\sigma\delta}$ subset of $K(Q)$, on which homeomorphism is Borel bireducible with $E_{\mathrm{orb}}$.
:::

:::{prf:proof}
For the lower bound, compose the lower reduction
of {prf:ref}`thm-zielinski-compact-homeomorphism` with the map $\Phi$ of
{prf:ref}`prop-star-convex-coding`. Every point of $\Phi(K)$ has a basis of relatively
open star-convex neighbourhoods. A star-convex set is path connected, so $\Phi(K)$ is a
locally connected continuum. For the upper bound, compose the inclusion of the set of
locally connected continua in $K(Q)$ with the upper reduction of
{prf:ref}`thm-zielinski-compact-homeomorphism`.
:::

% history

The space of {prf:ref}`def-urysohn-space` was constructed by Urysohn in a note of 1925, which
shows, with short indications of the proofs, that it is universal, that isometries of the whole
space carry congruent finite subsets onto one another, and that these properties determine it (pp.
803–806 of {cite}`Urysohn1925Universel`). A longer paper followed in 1927 ({cite}`Urysohn1927`;
see pp. 181–182 of {cite}`Uspenskij1990`). Gao credits the coding of Polish metric spaces by
matrices of distances to Vershik (p. 324 of {cite}`Gao2009`). A paper of Vershik of 1998 considers
the infinite matrices of distances, in which distinct indices may have the distance $0$, and
observes that each of them gives a Polish space by completion (pp. 923 and 925 of
{cite}`Vershik1998`). So finite spaces have codes too, as in Hjorth's book of 2000 (Definition
4.19, p. 72 of {cite}`Hjorth2000`). The coding by closed subsets of $\mathbb{U}$ is in the paper
of Clemens, Gao, and Kechris of 2001 (p. 362 of {cite}`ClemensGaoKechris2001`).

That isometry of compact metric spaces is smooth is credited by Clemens, Gao, and Kechris to
Gromov's book on metric structures; they state it as concrete classifiability (Theorem 3.9 of
{cite}`ClemensGaoKechris2001`). Gromov proves that two compact metric spaces are isometric if,
for every $r$, the same matrices occur as the distances between $r$ points of each (pp. 94–95 of
{cite}`Gromov1999`). Hjorth sketched another proof, by the Gromov–Hausdorff distance (Section
4.4 of {cite}`Hjorth2000`). Vershik remarked in the same paper, without a proof, that isometry of
all Polish metric spaces is not smooth (p. 922 of {cite}`Vershik1998`). Clemens, Gao, and Kechris
refer to this remark (p. 361 of {cite}`ClemensGaoKechris2001`), which led to the determination of
the exact complexity.

{prf:ref}`thm-clemens-gao-kechris` was announced in 2001 by Clemens, Gao, and Kechris, with
sketches of two proofs (Theorem 2.1 of {cite}`ClemensGaoKechris2001`). Gao and Kechris proved
both reductions in a memoir of 2003 (Lemma 2.2 and Theorem 2.1 of {cite}`GaoKechris2003`).
Clemens proved independently, by another method, that every orbit equivalence relation is
reducible to isometry; the proof is in a thesis of 2001 and was published in 2012
{cite:p}`Clemens2012`, and it is the one in Gao's book (Section 14.3 of {cite}`Gao2009`). Of the
results in {prf:ref}`rem-metric-subclasses`, the two on ultrametric and on zero-dimensional
locally compact spaces are due to Gao and Kechris, the one on all zero-dimensional spaces to
Clemens, and the one on connected locally compact spaces to Hjorth (Section 3 of
{cite}`ClemensGaoKechris2001`). Their proofs are in the memoir (Theorems 4.3, 4.4, and 7.1 of
{cite}`GaoKechris2003`) and, for all zero-dimensional spaces, in the paper of Clemens (Corollary
19 of {cite}`Clemens2012`).

For homeomorphism, Gao attributes the bound $\boldsymbol{\Sigma}^1_2$ to Ferenczi, Louveau, and
Rosendal, and the proof given in the book to Kechris (Section 14.4 of {cite}`Gao2009`). Isometric
biembeddability was treated by Louveau and Rosendal in 2005 (p. 4855 of
{cite}`LouveauRosendal2005`), and Lipschitz isomorphism and uniform homeomorphism by Ferenczi,
Louveau, and Rosendal in 2009 (pp. 326 and 336 of {cite}`FerencziLouveauRosendal2009`). That
homeomorphism of compact metric spaces is analytic is proved in Hjorth's book (Lemma 4.20 of
{cite}`Hjorth2000`). Camerlo and Gao proved in 2001 that isomorphism of countable graphs is
reducible to its restriction to zero-dimensional spaces (p. 502 of {cite}`CamerloGao2001`).
Kechris and Solecki found the upper bound for compact spaces, by means of $Z$-sets in the Hilbert
cube, and Hjorth proved that the relation is strictly above isomorphism of countable graphs
(Exercises 4.21 and 4.22 of {cite}`Hjorth2000`). Its exact complexity was asked for by Gao and
Kechris (Problem 10.3 of {cite}`GaoKechris2003`). Zielinski answered the question in 2016 (Theorem
1 of {cite}`Zielinski2016`), starting from a result of Sabok on affine homeomorphism of Choquet
simplices (Theorem 1.4, p. 836 of {cite}`Sabok2016`). Rosendal and Zielinski showed in 2018 how to
start without simplices (Proposition 4.1 of {cite}`RosendalZielinski2018`). Chang and Gao treated
continua in 2017 {cite:p}`ChangGao2017`. The theorem of Ajtai and Becker used in
{prf:ref}`thm-chang-gao-continua` is in Kechris's book (Theorem 37.11 of {cite}`Kechris1995`).

Chang and Gao asked for the complexity on locally connected continua. Kuratowski had proved in
1931 that these form an $F_{\sigma\delta}$ set, a theorem that is credited there to Mazurkiewicz
(pp. 269–270 of {cite}`Kuratowski1931`). Cieśla answered the question in 2019, and stated also the
result on locally star-convex continua, as completeness among orbit equivalence relations (p. 1270
of {cite}`Ciesla2019`). The published argument uses the cones of {prf:ref}`rem-ciesla-cones`. By
that remark the continua constructed in Proposition 11, p. 1275 of {cite}`Ciesla2019` are not
locally star-convex in the given embedding. The proof of that proposition also applies Proposition
7, p. 1273 of {cite}`Ciesla2019`, which requires a homeomorphism that is affine on every base, and
does not supply one that is affine on the distinguished copy of $Q$. Krupski and Vejnar gave a
different argument in 2020: they reduced homeomorphism of compact metrizable spaces to
homeomorphism of absolute retracts, which are locally connected continua (Theorem 6 of
{cite}`KrupskiVejnar2020`).

The proofs of {prf:ref}`thm-ciesla-locally-star-convex-continua` and
{prf:ref}`thm-ciesla-locally-connected-continua` given here do not use these two propositions. The
hypograph spaces and all the proofs from {prf:ref}`lem-star-convex-borel` on were written for this
encyclopaedia, and rest on Zielinski's theorem. Otherwise the text follows Gao's book.