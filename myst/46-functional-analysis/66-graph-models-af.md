(sec-graph-models-af)=
# Graph models of AF algebras

A Bratteli diagram determines an AF algebra up to isomorphism. If the sizes of the matrix blocks
are the numbers of paths that lead to the vertices from the vertices without incoming edges,
then the diagram does more: pairs of such paths with the same end are matrix units, and the AF
algebra is the C*-algebra of the groupoid of tail equivalence on the space of infinite paths.
The AF algebras are exactly the C*-algebras of the groupoids called approximately finite, and
every AF algebra can be obtained from the paths in one of its Bratteli diagrams that start at
certain chosen vertices.

This page treats such models for directed graphs that need not be divided into levels: a
Bratteli graph is a countable, locally finite, and well-founded directed graph. Its paths form an
inverse semigroup, whose tight groupoid is an approximately finite groupoid; every AF algebra
arises in this way; and the ideals, the primitive ideal space, the type, and the ordered
$K_0$-group of the algebra can be read from the graph. The first subsection collects the
definitions of inverse semigroups, of their groupoids of germs, and of their tight spectra. The
proofs compute with matrix units at the finite stages of the graph.

(sec-inverse-semigroups)=
## Inverse semigroups and their groupoids

:::{prf:definition} Inverse semigroups
:label: def-inverse-semigroup

A semigroup $S$ is an *inverse semigroup* if for every $s\in S$ there is a unique $s^*\in S$ with
$ss^*s=s$ and $s^*ss^*=s^*$. Then $s\mapsto s^*$ is an antihomomorphism with $s^{**}=s$. The set $E(S)$ of
idempotents of $S$, which contains $s^*s$ for every $s\in S$, is a commutative subsemigroup, ordered by
$e\leq f$ if $ef=e$; the product $ef$ is the infimum of $e$ and $f$. A *zero* of $S$ is an element $0$
with $0s=s0=0$ for all $s$. The bijections between subsets of a set $X$ form an inverse semigroup
$\mathcal{I}(X)$, in which the product is the composition on the largest set on which it is defined.

An *action* of $S$ on a locally compact Hausdorff space $X$ is a homomorphism
$\theta\colon S\to\mathcal{I}(X)$ such that every $\theta_s$ is continuous with open domain and the domains of
the maps $\theta_s$ cover $X$. If $D_e$ is the domain of $\theta_e$ for $e\in E(S)$, then $\theta_e$ is the
identity of $D_e$, and $\theta_s$ is a homeomorphism of $D_{s^*s}$ onto $D_{ss^*}$ for $s\in S$.
:::

:::{prf:definition} Groupoid of germs
:label: def-groupoid-of-germs

Let $\theta$ be an action of an inverse semigroup $S$ on a locally compact Hausdorff space $X$. The
*germ* $[s,x]$ of $s\in S$ at $x\in D_{s^*s}$ is the class of $(s,x)$ for the equivalence relation in
which $(s,x)$ and $(t,y)$ are equivalent if $x=y$ and there is $e\in E(S)$ with $x\in D_e$ and $se=te$. The
*groupoid of germs* of $\theta$ is the set of all germs with the operations

$$
[s,\theta_t(x)]\,[t,x]=[st,x],\qquad [s,x]^{-1}=[s^*,\theta_s(x)].
$$

The source of $[s,x]$ is $x$ and its range is $\theta_s(x)$, when the unit $[e,x]$, for $e\in E(S)$ and
$x\in D_e$, is identified with $x$. Its topology has the basis of the sets
$\Theta(s,U)=\{[s,x]:x\in U\}$, for $s\in S$ and $U\subseteq D_{s^*s}$ open.
:::

:::{prf:proposition}
:label: prop-groupoid-of-germs

The groupoid of germs of an action of an inverse semigroup $S$ on a locally compact Hausdorff space $X$ is an
étale topological groupoid with unit space $X$. Each set $\Theta(s,U)$ is open, the range and source maps are
injective on it, and $x\mapsto[s,x]$ is a homeomorphism of $U$ onto it.
:::

:::{prf:definition} Tight representations
:label: def-tight-representation

Let $S$ be an inverse semigroup with zero and $E=E(S)$. For finite sets $X,Y\subseteq E$ let $E^{X,Y}$ be the
set of the $z\in E$ with $z\leq x$ for all $x\in X$ and $zy=0$ for all $y\in Y$. A *cover* of $E^{X,Y}$ is
a subset $Z$ of it such that every nonzero $x\in E^{X,Y}$ has a product $xz\neq0$ with some $z\in Z$. A
*representation* of $S$ on a Hilbert space $H$ is a map $\sigma\colon S\to B(H)$ with
$\sigma(st)=\sigma(s)\sigma(t)$ and $\sigma(s^*)=\sigma(s)^*$ for all $s,t\in S$; the operators $\sigma(e)$, for
$e\in E$, are then commuting projections. It is *tight* if

$$
\bigvee_{z\in Z}\sigma(z)=\prod_{x\in X}\sigma(x)\prod_{y\in Y}(1-\sigma(y))
$$

for all finite sets $X,Y\subseteq E$ and every finite cover $Z$ of $E^{X,Y}$, where an empty supremum is $0$
and an empty product is $1$; in particular $\sigma(0)=0$.
:::

:::{prf:definition} Tight spectrum
:label: def-tight-spectrum

Let $S$ be an inverse semigroup with zero and $E=E(S)$. A *filter* in $E$ is a nonempty set
$\xi\subseteq E\setminus\{0\}$ such that $ef\in\xi$ for $e,f\in\xi$, and $f\in\xi$ whenever $e\leq f$ and
$e\in\xi$; a maximal filter is an *ultrafilter*. The set of filters is a locally compact Hausdorff space
for the topology induced from the product space $\{0,1\}^E$. The *tight spectrum*
$\widehat{E}_{\mathrm{tight}}$ is the closure of the set of ultrafilters in this space. The semigroup $S$ acts
on it: the domain of $\theta_s$ is the set of the $\xi$ that contain $s^*s$, and
$\theta_s(\xi)=\{e\in E:s^*es\in\xi\}$. The *tight groupoid* $\mathcal{G}_{\mathrm{tight}}(S)$ is the
groupoid of germs of this action. Elsewhere $\widehat{E}_{\mathrm{tight}}$ is defined by the condition of {prf:ref}`def-tight-representation`, for maps to $\{0,1\}$; the
two definitions agree.
:::

:::{prf:theorem} Tight representations and the tight groupoid
:label: thm-exel-tight

Let $S$ be a countable inverse semigroup with zero whose tight groupoid $\mathcal{G}_{\mathrm{tight}}(S)$ is
Hausdorff. There is a one-to-one correspondence between the tight representations $\sigma$ of $S$ on Hilbert
spaces $H$ for which the vectors $\sigma(s)\xi$, with $s\in S$ and $\xi\in H$, have a dense linear span, and the
non-degenerate representations $\rho$ of the full C*-algebra $C^*(\mathcal{G}_{\mathrm{tight}}(S))$. It is given by
$\rho(1_{\Theta(s)})=\sigma(s)$ for $s\in S$, where $1_{\Theta(s)}$ is the characteristic function of the set
$\Theta(s)$ of all germs $[s,\xi]$. The theorem also holds for
groupoids that are not Hausdorff.
:::

(sec-bratteli-graphs)=
## Bratteli graphs

:::{prf:definition} Bratteli graphs
:label: def-bratteli-graph

A *directed graph* $\Gamma$ consists of countable sets $\Gamma^0$ of *vertices* and $\Gamma^1$ of
*edges* and of maps $s,r\colon\Gamma^1\to\Gamma^0$; an edge $e$ goes from $s(e)$ to $r(e)$, and $r(e)$ is a
*successor* of $s(e)$. A *sink* is a vertex without successors. A *finite path* is a vertex $v$,
with $s(v)=r(v)=v$, or a sequence $\alpha=e_1e_2\cdots e_n$ of edges with $r(e_i)=s(e_{i+1})$ for $i<n$, and then
$s(\alpha)=s(e_1)$ and $r(\alpha)=r(e_n)$; an *infinite path* is an infinite sequence of edges with the same
property. If $r(\alpha)=s(\beta)$, then $\alpha\beta$ is the path that follows $\alpha$ and then $\beta$, and
$\alpha$ is an *initial segment* of $\alpha\beta$. A path is *maximal* if it is infinite or ends at a
sink. For vertices $v$ and $w$ write $v\leq w$ if there is a finite path from $v$ to $w$. A set $\Lambda$ of
vertices is *downward closed* if $v\leq w\in\Lambda$ implies $v\in\Lambda$.

A *Bratteli graph* is a directed graph $\Gamma$ such that

1. $\Gamma$ is *well-founded*: every nonempty set of vertices contains a vertex that is not a successor of
   a vertex of the set;
2. $\Gamma$ is *locally finite*: for every vertex $v$ there are only finitely many edges $e$ with $s(e)=v$
   and only finitely many with $r(e)=v$.

A *minimal* vertex is one that is not a successor. For a vertex
$v$ let $\mathcal{P}_v$ be the set of the finite paths from a minimal vertex to $v$, and let $\Gamma_\infty$ be the
set of the maximal paths that start at a minimal vertex. For $\alpha\in\mathcal{P}_v$ let
$U_\alpha\subseteq\Gamma_\infty$ be the set of the paths in $\Gamma_\infty$ with initial segment $\alpha$, and give
$\Gamma_\infty$ the topology with the basis of the sets $U_\alpha$.
:::

A Bratteli diagram is a Bratteli graph, since its edges go from one finite level to the next. A Bratteli graph may
have sinks, infinitely many minimal vertices, and paths of different lengths between two vertices.

:::{prf:lemma}
:label: lem-bratteli-graph-paths

Let $\Gamma$ be a Bratteli graph.

1. A path does not pass through a vertex twice, and $\leq$ is a partial order.
2. For every vertex $v$ the set $\{w:w\leq v\}$ is finite, and $\mathcal{P}_v$ is finite and nonempty.
3. Every vertex $v$ lies on a path of $\Gamma_\infty$.
4. The space $\Gamma_\infty$ is locally compact, second countable, Hausdorff, and totally disconnected, and the sets
   $U_\alpha$ are compact and open. It is compact if and only if $\Gamma$ has only finitely many minimal vertices.
:::

:::{prf:proof}
(1) The vertices of a path from $v$ to $v$ with at least one edge would form a set in which every vertex is a
successor of a vertex of the set.

(2) If the statement fails for some vertices, then by (1) of {prf:ref}`def-bratteli-graph` it fails for a
vertex $v$ such that it holds for all $u$ of which $v$ is a successor. If $v$ is minimal, then $\{w:w\leq v\}=\{v\}$ and
$\mathcal{P}_v=\{v\}$. Otherwise $\{w:w\leq v\}$ is the union of $\{v\}$ and of the sets $\{w:w\leq s(e)\}$ for the
finitely many edges $e$ with $r(e)=v$, and $\mathcal{P}_v$ is the union of the sets
$\{\alpha e:\alpha\in\mathcal{P}_{s(e)}\}$ for these edges. This is a contradiction.

(3) Start with a path in $\mathcal{P}_v$, and add edges until a sink is reached, or forever.

(4) Two sets $U_\alpha$ and $U_\beta$ are disjoint, unless one of the paths $\alpha$, $\beta$ is an initial segment of
the other; then one set contains the other. So they are the basis of a topology, and the basis is countable. If
$x\neq y$ in $\Gamma_\infty$, then neither path is an initial segment of the other, so they have initial segments
$\alpha$ and $\beta$ with $U_\alpha\cap U_\beta=\varnothing$. Suppose that $U_\alpha$ is covered by sets $U_\beta$,
$\beta\in B$, but by no finite number of them. If $r(\alpha)$ were a sink, then $U_\alpha$ would have just one element.
So $U_\alpha$ is the union of the finitely many sets $U_{\alpha e}$ with $s(e)=r(\alpha)$, one of which is not covered by
finitely many of the $U_\beta$. Repeating this gives an infinite path $x$, all of whose initial segments that extend
$\alpha$ have this property. But $x\in U_\beta$ for some $\beta\in B$, and the sets of the longer initial segments of $x$
are contained in $U_\beta$, a contradiction. Hence the sets $U_\alpha$ are compact and open, and $\Gamma_\infty$ is
totally disconnected. Finally $\Gamma_\infty$ is the disjoint union of the nonempty open sets $U_v$, for $v$ minimal.
:::

:::{prf:definition} The inverse semigroup of a Bratteli graph
:label: def-bratteli-inverse-semigroup

Let $\Gamma$ be a Bratteli graph. The *Bratteli inverse semigroup* $B_\Gamma$ consists of a zero and of the pairs
$(\alpha,\beta)$ of finite paths that start at minimal vertices and have $r(\alpha)=r(\beta)$, with
$(\alpha,\beta)^*=(\beta,\alpha)$ and the product

$$
(\alpha,\beta)(\beta\mu,\delta)=(\alpha\mu,\delta),\qquad
(\alpha,\gamma\mu)(\gamma,\delta)=(\alpha,\delta\mu),
$$

all other products being zero. It is an inverse subsemigroup of the *graph inverse semigroup*,
which is defined in the same way with all pairs of finite paths with the same end. The nonzero
idempotents are the pairs $(\alpha,\alpha)$, and $(\alpha,\alpha)\leq(\beta,\beta)$ if and only
if $\beta$ is an initial segment of $\alpha$.

Two paths $x,y\in\Gamma_\infty$ are *tail equivalent* if $x=\alpha z$ and $y=\beta z$ for a pair
$(\alpha,\beta)\in B_\Gamma$ and a maximal path $z$. For $(\alpha,\beta)\in B_\Gamma$ put

$$
Z(\alpha,\beta)=\{(\alpha z,\beta z):z\text{ is a maximal path that starts at }r(\alpha)=r(\beta)\}.
$$

Let $\mathcal{G}_\Gamma$ be the groupoid of the tail equivalence relation on $\Gamma_\infty$
({prf:ref}`ex-groupoids`), with the topology that has the sets $Z(\alpha,\beta)$ as a basis.
:::

If $(\alpha z,\beta z)=(\alpha'z',\beta'z')$, where $\beta'=\beta\mu$, then $z=\mu z'$, and both $\alpha\mu$ and
$\alpha'$ are initial segments of the same path with the same end; as a path does not pass through a vertex twice,
$\alpha'=\alpha\mu$. So two sets $Z(\alpha,\beta)$ and $Z(\alpha',\beta')$ are disjoint or one contains the other, and
they are indeed a basis.

:::{prf:proposition}
:label: prop-bratteli-tight-groupoid

Let $\Gamma$ be a Bratteli graph. For $x\in\Gamma_\infty$ let $\xi_x$ be the set of the idempotents $(\alpha,\alpha)$ with
$\alpha$ an initial segment of $x$. Then $x\mapsto\xi_x$ is a homeomorphism of $\Gamma_\infty$ onto the tight spectrum of
$B_\Gamma$, whose points are all ultrafilters, and $[(\alpha,\beta),\beta z]\mapsto(\alpha z,\beta z)$ is an isomorphism
of topological groupoids of the tight groupoid of $B_\Gamma$ onto $\mathcal{G}_\Gamma$. In particular $\mathcal{G}_\Gamma$ is a principal, second countable, locally
compact Hausdorff étale groupoid with unit space $\Gamma_\infty$.
:::

:::{prf:proof}
The product of $(\alpha,\alpha)$ and $(\beta,\beta)$ is nonzero only if one path is an initial segment of the other. So a
filter corresponds to a nonempty set of paths, each two of them comparable, that contains all the initial segments of its
elements: it consists of the initial segments of a finite or infinite path $x$ that starts at a minimal vertex. It is an
ultrafilter if and only if $x$ is maximal. If $x=\alpha$ is finite and $r(\alpha)$ is not a sink, then the filters that contain
$(\alpha,\alpha)$ but none of the finitely many idempotents $(\alpha e,\alpha e)$, with $s(e)=r(\alpha)$, form an open set, and
the filter of $\alpha$ is its only element. Hence the set of ultrafilters is closed, and it is the tight spectrum. The
topology induced on it from $\{0,1\}^E$ is generated by the sets $U_\alpha$ and their complements. These are open in
$\Gamma_\infty$, because the $U_\alpha$ are compact; so it is the topology of $\Gamma_\infty$.

Let $s=(\alpha,\beta)$. Then $s^*s=(\beta,\beta)$, and the domain of $\theta_s$ is $U_\beta$. For an initial segment $\gamma$ of
$\alpha$ one has $s^*(\gamma,\gamma)s=(\beta,\beta)$, for $\gamma=\alpha\mu$ one has $s^*(\gamma,\gamma)s=(\beta\mu,\beta\mu)$,
and for other paths $\gamma$ the product is zero. So $\theta_s(\beta z)=\alpha z$. The map
$[(\alpha,\beta),\beta z]\mapsto(\alpha z,\beta z)$ is therefore well defined, as it is the pair of the range and the source of
the germ, and it is a homomorphism of groupoids onto $\mathcal{G}_\Gamma$. It is injective: if
$(\alpha z,\beta z)=(\alpha'z',\beta'z')$, where one may assume that $\beta'=\beta\mu$, then $\alpha'=\alpha\mu$ as shown before
the proposition, and $(\alpha,\beta)(\beta',\beta')=(\alpha',\beta')=(\alpha',\beta')(\beta',\beta')$, so the two germs at the
point $\beta'z'\in U_{\beta'}$ are equal. Finally $\Theta(s,U_{\beta\mu})$ is mapped onto $Z(\alpha\mu,\beta\mu)$, so the map is a
homeomorphism. By {prf:ref}`prop-groupoid-of-germs` the groupoid is étale. It is locally compact since each
$Z(\alpha,\beta)$ is homeomorphic to $U_\beta$, and it is Hausdorff since $(r,s)$ is a continuous injection into
$\Gamma_\infty\times\Gamma_\infty$.
:::

:::{prf:definition} AF groupoids
:label: def-af-groupoid

For $n\in\{1,2,\ldots,\infty\}$, a groupoid is *elementary of type $n$* if it is isomorphic to the product of a second
countable, locally compact Hausdorff space and the transitive principal groupoid on a set of $n$ elements, countably infinite if $n=\infty$, and it is
*elementary* if it is the disjoint union of a sequence of groupoids that are elementary of some types. A groupoid $G$ is
an *AF groupoid*, or approximately finite, if its unit space is totally disconnected and $G$ is the union of an
increasing sequence of open elementary subgroupoids with the same unit space as $G$.
:::

:::{prf:theorem} AF groupoids and AF algebras
:label: thm-renault-af-groupoids

AF groupoids are principal and amenable. A C*-algebra is AF if and only if it is the
C*-algebra of an AF groupoid, and the groupoid is then unique up to isomorphism. Another notion of elementary groupoid leads to the same AF
groupoids: an étale groupoid with a locally compact Hausdorff, second countable, and totally disconnected unit space is an AF
groupoid if it is an increasing union of open subgroupoids with the same unit space, each isomorphic to the groupoid of the
pairs $(x,y)$ with $\psi(x)=\psi(y)$ for some surjective local homeomorphism $\psi$ onto a space of the same kind, and
conversely.
:::

:::{prf:proposition}
:label: prop-bratteli-af-groupoid

For every Bratteli graph $\Gamma$ the groupoid $\mathcal{G}_\Gamma$ is an AF groupoid.
:::

:::{prf:proof}
By
{prf:ref}`lem-bratteli-graph-paths`, $\Gamma^0$ is the union of an increasing sequence of finite downward closed sets. Let
$\Lambda$ be such a set. If a path leaves $\Lambda$, it does not return. So every $x\in\Gamma_\infty$ that starts in $\Lambda$ has
a longest initial segment $x_\Lambda$ that ends in $\Lambda$, and $x=x_\Lambda z$, where no vertex of $z$ other than the first is
in $\Lambda$. For $v\in\Lambda$ let $X_v^\Lambda$ be the set of the maximal paths $z$ from $v$ with this property. For
$\alpha\in\mathcal{P}_v$ the set $\{\alpha z:z\in X_v^\Lambda\}$ is the complement in $U_\alpha$ of the sets $U_{\alpha e}$ with
$s(e)=v$ and $r(e)\in\Lambda$, so it is compact and open in $\Gamma_\infty$.

Let $H_\Lambda$ be the union of the unit space of $\mathcal{G}_\Gamma$ and the sets $Z(\alpha,\beta)$ with
$r(\alpha)=r(\beta)\in\Lambda$. If $(x,y)=(\alpha z,\beta z)\in Z(\alpha,\beta)$, then the longest initial segment $\mu$ of $z$ that
ends in $\Lambda$ gives $x_\Lambda=\alpha\mu$ and $y_\Lambda=\beta\mu$, and the rest of the two paths is the same. So $H_\Lambda$
consists of the units and of the pairs $(\alpha z,\beta z)$ with $\alpha,\beta\in\mathcal{P}_v$, $v\in\Lambda$, and
$z\in X_v^\Lambda$. Give $X_v^\Lambda$ the topology in which $z\mapsto\alpha z$ is a homeomorphism onto its image for one, and so for
every, $\alpha\in\mathcal{P}_v$. Then $H_\Lambda$ is the disjoint union of the open subgroupoids
$(\mathcal{P}_v\times\mathcal{P}_v)\times X_v^\Lambda$, for $v\in\Lambda$, and of the space of the paths that start outside
$\Lambda$, which is open and closed in $\Gamma_\infty$. Hence $H_\Lambda$ is an open elementary subgroupoid with unit space
$\Gamma_\infty$. It increases with $\Lambda$, and $\mathcal{G}_\Gamma$ is the union of the $H_\Lambda$, since $Z(\alpha,\beta)$ is
contained in $H_\Lambda$ when $r(\alpha)\in\Lambda$.
:::

(sec-bratteli-graph-algebra)=
## The C*-algebra of a Bratteli graph

:::{prf:definition}
:label: def-bratteli-graph-algebra

For a Bratteli graph $\Gamma$ let $A_\Gamma=C^*_{\mathrm{r}}(\mathcal{G}_\Gamma)$ be the reduced C*-algebra of its groupoid, let
$D_\Gamma=C_0(\Gamma_\infty)\subseteq A_\Gamma$, and let $\Phi\colon A_\Gamma\to D_\Gamma$ be the conditional expectation given by
the restriction of functions to the unit space. For $(\alpha,\beta)\in B_\Gamma$ let $e_{\alpha\beta}\in A_\Gamma$ be the
characteristic function of $Z(\alpha,\beta)$. A *$\Gamma$-system* in a C*-algebra $B$ is a family of elements
$T_{\alpha\beta}\in B$, for $(\alpha,\beta)\in B_\Gamma\setminus\{0\}$, such that

1. $T_{\alpha\beta}^*=T_{\beta\alpha}$, and $T_{\alpha\beta}T_{\gamma\delta}$ is $T_{\alpha'\delta'}$ if
   $(\alpha,\beta)(\gamma,\delta)=(\alpha',\delta')$ in $B_\Gamma$, and $0$ if $(\alpha,\beta)(\gamma,\delta)=0$;
2. $T_{\alpha\beta}=\sum_{s(e)=v}T_{\alpha e,\beta e}$ if $v=r(\alpha)=r(\beta)$ is not a sink.

:::

The elements $e_{\alpha\beta}$ form a $\Gamma$-system. Indeed, the product of the characteristic functions of two compact open
bisections is the characteristic function of the product of the bisections, and $Z(\alpha,\beta)$ is the disjoint union of the sets
$Z(\alpha e,\beta e)$ with $s(e)=r(\alpha)$, when $r(\alpha)$ is not a sink. Also

$$
\Phi(e_{\alpha\alpha})=e_{\alpha\alpha}=1_{U_\alpha},\qquad \Phi(e_{\alpha\beta})=0\quad(\alpha\neq\beta),
$$

because a path $\alpha z=\beta z$ with $r(\alpha)=r(\beta)$ has $\alpha=\beta$.

:::{prf:lemma} Finite stages
:label: lem-bratteli-stages

Let $\Gamma$ be a Bratteli graph, $(T_{\alpha\beta})$ a $\Gamma$-system in a C*-algebra $B$, and $\Lambda$ a finite downward closed
set of vertices. For $\alpha,\beta\in\mathcal{P}_v$ with $v\in\Lambda$ put

$$
q_\alpha=T_{\alpha\alpha}-\sum_{s(e)=v,\ r(e)\in\Lambda}T_{\alpha e,\alpha e},\qquad
T^\Lambda_{\alpha\beta}=T_{\alpha\beta}\,q_\beta .
$$

1. The $q_\alpha$ are pairwise orthogonal projections, and $T^\Lambda_{\alpha\beta}=q_\alpha T_{\alpha\beta}$. The elements
   $T^\Lambda_{\alpha\beta}$ are matrix units: $(T^\Lambda_{\alpha\beta})^*=T^\Lambda_{\beta\alpha}$, and
   $T^\Lambda_{\alpha\beta}T^\Lambda_{\gamma\delta}$ is $T^\Lambda_{\alpha\delta}$ if $\beta=\gamma$ and $0$ otherwise.
2. $T_{\alpha\beta}=\sum_\mu T^\Lambda_{\alpha\mu,\beta\mu}$, where $\mu$ runs over the finitely many paths from $v$ to vertices
   of $\Lambda$.
3. $T^\Lambda_{\alpha\beta}=0$ if $v$ is not a sink and all its successors are in $\Lambda$.

For the $\Gamma$-system $(e_{\alpha\beta})$ of $A_\Gamma$, the element $e^\Lambda_{\alpha\beta}$ is the characteristic function of
$\{(\alpha z,\beta z):z\in X_v^\Lambda\}$, where $X_v^\Lambda$ is the set of the maximal paths from $v$ with no vertex in $\Lambda$ other
than $v$. It is nonzero if and only if $v$ is an *exit* of $\Lambda$, that is, a sink or a vertex with a successor outside
$\Lambda$. The pairs with ends in $\Lambda$ and the zero form a finite inverse subsemigroup of $B_\Gamma$; the lemma describes its linear span in $A_\Gamma$.
:::

:::{prf:proof}
(1) By the product formula the $T_{\alpha\alpha}$ are projections, and $T_{\alpha\alpha}T_{\beta\beta}$ is $T_{\alpha\alpha}$ if
$\beta$ is an initial segment of $\alpha$, and $0$ if neither path is an initial segment of the other. So $q_\alpha$ is
$T_{\alpha\alpha}$ minus a sum of pairwise orthogonal subprojections. From
$T_{\alpha\beta}T_{\beta e,\beta e}=T_{\alpha e,\beta e}=T_{\alpha e,\alpha e}T_{\alpha\beta}$ one gets
$T_{\alpha\beta}q_\beta=q_\alpha T_{\alpha\beta}$. Let $\alpha\neq\beta$ with ends in $\Lambda$. If neither is an initial
segment of the other, then $q_\alpha q_\beta=0$. If $\beta=\alpha e\mu$ with an edge $e$, then $r(e)\leq r(\beta)\in\Lambda$, so
$r(e)\in\Lambda$, and $q_\beta\leq T_{\beta\beta}\leq T_{\alpha e,\alpha e}$ is orthogonal to $q_\alpha$. The product
$T^\Lambda_{\alpha\beta}T^\Lambda_{\gamma\delta}=T_{\alpha\beta}q_\beta q_\gamma T_{\gamma\delta}$ is therefore $0$ if
$\beta\neq\gamma$, and for $\beta=\gamma$ it is $T_{\alpha\beta}T_{\beta\delta}q_\delta=T_{\alpha\delta}q_\delta$.

(2) By the definition of $q_\beta$, $T_{\alpha\beta}=T^\Lambda_{\alpha\beta}+\sum_eT_{\alpha e,\beta e}$, where $e$ runs over the
edges from $v$ to vertices of $\Lambda$. Apply this repeatedly to the terms of the sum; since $\Lambda$ is finite and paths do not
pass through a vertex twice, the process ends.

(3) This is condition (2) of {prf:ref}`def-bratteli-graph-algebra`.

The statement on $e^\Lambda_{\alpha\beta}$ is clear, since $Z(\alpha,\beta)$ minus the sets $Z(\alpha e,\beta e)$ with
$r(e)\in\Lambda$ consists of the pairs $(\alpha z,\beta z)$ for which the second vertex of $z$, if there is one, is not in $\Lambda$.
Since $\Lambda$ is downward closed, no later vertex is in $\Lambda$ either.
:::

:::{prf:theorem} Structure of $A_\Gamma$
:label: thm-bratteli-graph-algebra

Let $\Gamma$ be a Bratteli graph.

1. For a finite downward closed set $\Lambda$ of vertices, the span $A_\Gamma^\Lambda$ of the $e_{\alpha\beta}$ with
   $r(\alpha)\in\Lambda$ is a C*-subalgebra with the matrix units $e^\Lambda_{\alpha\beta}$, isomorphic to the direct sum of the full
   matrix algebras over the sets $\mathcal{P}_v$, for the exits $v$ of $\Lambda$. If $\Lambda\subseteq\Lambda'$, then
   $A_\Gamma^\Lambda\subseteq A_\Gamma^{\Lambda'}$, and the summand of $v$ is embedded in that of $w$ with multiplicity the number of
   paths from $v$ to $w$ with no vertex in $\Lambda$ other than $v$. The union of the algebras $A_\Gamma^\Lambda$ is dense in
   $A_\Gamma$, which is an AF algebra.
2. For every $\Gamma$-system $(T_{\alpha\beta})$ in a C*-algebra $B$ there is exactly one $*$-homomorphism $A_\Gamma\to B$ that maps
   $e_{\alpha\beta}$ to $T_{\alpha\beta}$ for all pairs $(\alpha,\beta)$. The canonical homomorphism of the full C*-algebra
   $C^*(\mathcal{G}_\Gamma)$ onto $A_\Gamma$ is an isomorphism. For every tight representation $\sigma$ of $B_\Gamma$ on a Hilbert
   space there is exactly one representation $\rho$ of $A_\Gamma$ with $\rho(e_{\alpha\beta})=\sigma(\alpha,\beta)$ for all pairs
   $(\alpha,\beta)$, and all non-degenerate representations of $A_\Gamma$ arise in this way.
3. The subalgebra $D_\Gamma$ is a C*-diagonal of $A_\Gamma$, with the faithful conditional expectation $\Phi$. If
   $\Lambda\subseteq\Lambda'$, then $D_\Gamma\cap A_\Gamma^{\Lambda'}$ is generated by $D_\Gamma\cap A_\Gamma^\Lambda$ and by its
   intersection with the commutant of $A_\Gamma^\Lambda$, which is a maximal abelian subalgebra of
   $(A_\Gamma^\Lambda)'\cap A_\Gamma^{\Lambda'}$. If $\Gamma$ has only finitely many minimal vertices, then $A_\Gamma$ is unital and
   $D_\Gamma$ is a standard AF diagonal.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-bratteli-stages`, $A_\Gamma^\Lambda$ is spanned by the matrix units $e^\Lambda_{\alpha\beta}$, and those with an
exit as end are nonzero, while the others vanish. This gives the first statement, and the inclusion for
$\Lambda\subseteq\Lambda'$ is clear. Let $v$ be an exit of $\Lambda$ and $\alpha,\beta\in\mathcal{P}_v$. The set
$\{(\alpha z,\beta z):z\in X_v^\Lambda\}$ is the disjoint union of the sets $\{(\alpha\mu z,\beta\mu z):z\in X_w^{\Lambda'}\}$, where
$\mu$ runs over the paths from $v$ to vertices $w$ of $\Lambda'$ with no vertex in $\Lambda$ other than $v$: here $\mu$ is the longest
initial segment, with end in $\Lambda'$, of an element of $X_v^\Lambda$. So
$e^\Lambda_{\alpha\beta}=\sum_\mu e^{\Lambda'}_{\alpha\mu,\beta\mu}$, which gives the multiplicities. The sets $U_{\alpha\mu}$ are a basis
of the topology of the compact space $U_\alpha$, so every continuous function on the compact open set $Z(\alpha,\beta)$ is a uniform
limit of linear combinations of the functions $e_{\alpha\mu,\beta\mu}$; on functions with support in a bisection, the C*-norm is the
supremum norm. A compact subset of $\mathcal{G}_\Gamma$ is covered by finitely many sets $Z(\alpha,\beta)$, which may be taken
disjoint. Hence the linear span of the $e_{\alpha\beta}$, which is the union of the $A_\Gamma^\Lambda$, is dense in $A_\Gamma$.

(2) Define a linear map on $A_\Gamma^\Lambda$ by $e^\Lambda_{\alpha\beta}\mapsto T^\Lambda_{\alpha\beta}$, for the pairs whose end is an exit
of $\Lambda$. By (1) and (3) of {prf:ref}`lem-bratteli-stages` it is a $*$-homomorphism that maps $e^\Lambda_{\alpha\beta}$ to
$T^\Lambda_{\alpha\beta}$ for all pairs with end in $\Lambda$, and by (2) of the lemma it maps $e_{\alpha\beta}$ to $T_{\alpha\beta}$.
So these maps agree for different $\Lambda$. They are contractive, and extend to $A_\Gamma$. Uniqueness is clear. The
characteristic functions of the sets $Z(\alpha,\beta)$ form a $\Gamma$-system in the full C*-algebra
$C^*(\mathcal{G}_\Gamma)$ as well, and by the argument in (1) they have a dense linear span there. The resulting homomorphism
$A_\Gamma\to C^*(\mathcal{G}_\Gamma)$ is the inverse of the canonical map. If $\sigma$ is a tight representation of
$B_\Gamma$, then the operators $\sigma(\alpha,\beta)$ form a $\Gamma$-system: if $r(\alpha)$ is not a sink, tightness for
$X=\{(\alpha,\alpha)\}$, $Y=\emptyset$, and the cover by the idempotents $(\alpha e,\alpha e)$ with $s(e)=r(\alpha)$ is condition (2) of
{prf:ref}`def-bratteli-graph-algebra` for $\alpha=\beta$, and the general case follows by multiplication with
$\sigma(\alpha,\beta)$. The converse for non-degenerate representations is in {prf:ref}`thm-exel-tight`, by
{prf:ref}`prop-bratteli-tight-groupoid`.

(3) By {prf:ref}`prop-bratteli-tight-groupoid` the groupoid $\mathcal{G}_\Gamma$ is principal, so $D_\Gamma$ is a Cartan
subalgebra with Weyl groupoid $\mathcal{G}_\Gamma$ by {prf:ref}`thm-renault-cartan`, and a C*-diagonal by
{prf:ref}`prop-cstar-diagonal`. Since $\Phi$ is $0$ on the matrix units
$e^\Lambda_{\alpha\beta}$ with $\alpha\neq\beta$ and the identity on the others, $D_\Gamma\cap A_\Gamma^\Lambda$ is spanned by the
$e^\Lambda_{\alpha\alpha}$. Let $\Lambda\subseteq\Lambda'$, and let $w$ be an exit of $\Lambda'$. For $v\in\Lambda$ let $M_{v}$ be the set of the
paths $\mu$ from $v$ to $w$ with no vertex in $\Lambda$ other than $v$, and let $R$ be the set of the paths in $\mathcal{P}_w$ with no
vertex in $\Lambda$. Then $\mathcal{P}_w$ is the disjoint union of $R$ and the sets of the paths $\alpha\mu$ with
$\alpha\in\mathcal{P}_v$ and $\mu\in M_v$, for $v\in\Lambda$. In the matrix algebra over $\mathcal{P}_w$, the commutant of
$A_\Gamma^\Lambda$ is the direct sum of the matrix algebra over $R$ and of the algebras of the elements
$\sum_{\alpha\in\mathcal{P}_v}e^{\Lambda'}_{\alpha\mu,\alpha\nu}$, $\mu,\nu\in M_v$, which are matrix units. The elements of
$D_\Gamma$ in this commutant are the linear combinations of the $e^{\Lambda'}_{\alpha\alpha}$ with $\alpha\in R$ and of the diagonal
matrix units
$f_\mu=\sum_{\alpha\in\mathcal{P}_v}e^{\Lambda'}_{\alpha\mu,\alpha\mu}$, $\mu\in M_v$. So they form a maximal abelian subalgebra, and
together with $D_\Gamma\cap A_\Gamma^\Lambda$ they generate $D_\Gamma\cap A_\Gamma^{\Lambda'}$, because
$e^{\Lambda'}_{\alpha\mu,\alpha\mu}=e^\Lambda_{\alpha\alpha}f_\mu$.

If there are only finitely many minimal vertices, then $\sum_ve_{vv}$, over the minimal vertices $v$, is the unit of
$C(\Gamma_\infty)$, and it is the unit of $A_\Gamma$ by the product formula. Choose an increasing sequence of finite downward closed sets
$\Lambda_1\subseteq\Lambda_2\subseteq\cdots$ with union $\Gamma^0$, where $\Lambda_1$ is the set of the minimal vertices. Then $A_\Gamma^{\Lambda_1}$ is
commutative, spanned by the projections $e_{vv}$. With $A_0=\mathbb{C}1$ and $A_n=A_\Gamma^{\Lambda_n}$, what was proved shows that the
algebras $C_n=D_\Gamma\cap A_n$ satisfy the recursion of {prf:ref}`def-standard-af-diagonal`, and the closure of their union is
$D_\Gamma$.
:::

The next result compares $A_\Gamma$ with the C*-algebra that is usually attached to a directed graph.

:::{prf:definition} Graph C*-algebras
:label: def-graph-cstar-algebra

Let $\Gamma$ be a directed graph in which every vertex $v$ has only finitely many edges $e$ with $s(e)=v$. A
*Cuntz–Krieger $\Gamma$-family* in a C*-algebra consists of pairwise orthogonal projections $p_v$, for $v\in\Gamma^0$, and of
elements $s_e$, for $e\in\Gamma^1$, with $s_e^*s_e=p_{r(e)}$, and $p_v=\sum_{s(e)=v}s_es_e^*$ if $v$ is not a sink. The *graph
C*-algebra* $C^*(\Gamma)$ is generated by a universal Cuntz–Krieger $\Gamma$-family. In it all the $p_v$ are nonzero. With
$s_\alpha=s_{e_1}\cdots s_{e_n}$ for a path $\alpha=e_1\cdots e_n$ and $s_v=p_v$ for a vertex $v$, the elements
$s_\alpha s_\beta^*$ with $r(\alpha)=r(\beta)$ span a dense subspace of $C^*(\Gamma)$.
:::

:::{prf:theorem} $A_\Gamma$ in the graph C*-algebra
:label: thm-bratteli-graph-corner

For every Bratteli graph $\Gamma$ there is an isomorphism $e_{\alpha\beta}\mapsto s_\alpha s_\beta^*$ of $A_\Gamma$ onto a full hereditary
C*-subalgebra of $C^*(\Gamma)$. In particular $A_\Gamma$ and $C^*(\Gamma)$ are stably isomorphic.
:::

:::{prf:proof}
The relations give $s_e^*s_f=0$ for edges $e\neq f$: for $s(e)=s(f)$ the projections $s_es_e^*$ and $s_fs_f^*$ are summands of the same
projection, and for $s(e)\neq s(f)$ one uses $s_e=p_{s(e)}s_e$. Hence $s_\beta^*s_\gamma$ is $s_\mu$ if $\gamma=\beta\mu$, it is
$s_\mu^*$ if $\beta=\gamma\mu$, and it is $0$ if neither path is an initial segment of the other. So the elements
$s_\alpha s_\beta^*$, for $(\alpha,\beta)\in B_\Gamma$, satisfy (1) of {prf:ref}`def-bratteli-graph-algebra`, and (2) follows
from $s_\alpha s_\beta^*=s_\alpha p_vs_\beta^*$. By {prf:ref}`thm-bratteli-graph-algebra` there is a $*$-homomorphism
$\varphi\colon A_\Gamma\to C^*(\Gamma)$ with $\varphi(e_{\alpha\beta})=s_\alpha s_\beta^*$. Let $v$ be an exit of a finite downward closed
set $\Lambda$, and $\alpha\in\mathcal{P}_v$. If $v$ is a sink, then $\varphi(e^\Lambda_{\alpha\alpha})=s_\alpha s_\alpha^*\neq0$, since
$s_\alpha^*s_\alpha=p_v$. Otherwise there is an edge $f$ from $v$ to a vertex outside $\Lambda$, and
$\varphi(e^\Lambda_{\alpha\alpha})\geq s_{\alpha f}s_{\alpha f}^*\neq0$. So $\varphi$ is injective on every summand of
$A_\Gamma^\Lambda$, hence isometric on the union of these algebras, and on $A_\Gamma$.

Let $B=\varphi(A_\Gamma)$, the closed linear span of the $s_\alpha s_\beta^*$ with $(\alpha,\beta)\in B_\Gamma$. Let
$(\alpha,\beta)$ and $(\gamma,\delta)$ be nonzero elements of $B_\Gamma$, and let $\kappa$ and $\lambda$ be finite paths with
$r(\kappa)=r(\lambda)$. Then the product $s_\alpha s_\beta^*\,s_\kappa s_\lambda^*\,s_\gamma s_\delta^*$ is $0$ or of the form $s_{\alpha'}s_{\delta'}^*$, where $\alpha$ is an initial
segment of $\alpha'$ and $\delta$ one of $\delta'$, so it is in $B$. Hence $BC^*(\Gamma)B\subseteq B$. This implies that $B$ is hereditary: if
$0\leq a\leq b$ with $b\in B$ and $(u_i)$ is an approximate unit of $B$, then
$\|a^{1/2}(1-u_i)\|^2\leq\|(1-u_i)b(1-u_i)\|\to0$, so $a=\lim u_iau_i$ is in $B$. A closed ideal that contains $B$
contains $p_v=s_\alpha^*(s_\alpha s_\alpha^*)s_\alpha$ for every vertex $v$ and $\alpha\in\mathcal{P}_v$, so it is $C^*(\Gamma)$. Thus $B$ is full,
and the last statement is {prf:ref}`thm-brown-stable-isomorphism`.
:::

:::{prf:theorem} Every AF algebra has a graph model
:label: thm-bratteli-graph-realisation

Every AF algebra is isomorphic to $A_\Gamma$ for some Bratteli graph $\Gamma$.
:::

:::{prf:proof}
Let $A$ be the closure of the union of finite-dimensional algebras $A_1\subseteq A_2\subseteq\cdots$, and
consider the Bratteli diagram of this sequence. For a vertex $t$ of it let $m_t$ be the size of the corresponding matrix algebra, and let
$\sigma_t=m_t-\sum_{r(e)=t}m_{s(e)}\geq0$. Let $\Gamma$ be the graph obtained from the diagram by adding, for every vertex $t$ with
$\sigma_t>0$, a new vertex $t^*$ and $\sigma_t$ edges from $t^*$ to $t$. Give $t^*$ the level $n-1$ if $t$ has level $n$. All edges go from
a level to the next, the levels are nonnegative integers, and $\Gamma$ is locally finite, so $\Gamma$ is a Bratteli graph. A vertex $t$ of
the diagram to which no edge of the diagram leads has $\sigma_t=m_t>0$. So the minimal vertices of $\Gamma$ are the new ones, and by
induction on the level $\mathcal{P}_t$ has $\sum_{r(e)=t}m_{s(e)}+\sigma_t=m_t$ elements for every vertex $t$ of the diagram.

Let $\Lambda_n$ be the set of the vertices $t$ of the diagram of level at most $n$ and of the corresponding new vertices. It is finite and
downward closed, and $\Gamma^0$ is the union of these sets. Since $A_n\to A_{n+1}$ is injective, every vertex of the diagram has a
successor at the next level. Therefore the exits of $\Lambda_n$ are the vertices of the diagram of level $n$, and the paths from such a
vertex $t$ to a vertex $u$ of level $n+1$ are the edges from $t$ to $u$. By (1) of {prf:ref}`thm-bratteli-graph-algebra` the sequence of
the algebras $A_\Gamma^{\Lambda_n}$ has the same Bratteli diagram as $(A_n)$, so $A_\Gamma\cong A$ by {prf:ref}`prop-same-diagram`.
:::

(sec-bratteli-graph-ideals)=
## Ideals and the primitive ideal space

:::{prf:definition} Ideals and ends of a Bratteli graph
:label: def-bratteli-graph-ideals

Let $\Gamma$ be a Bratteli graph. An *ideal* of $\Gamma$ is a set $L$ of vertices such that $w\in L$ whenever $v\leq w$ and $v\in L$, and
such that $v\in L$ whenever $v$ is not a sink and all the successors of $v$ are in $L$. For an ideal $L$ let
$U_L\subseteq\Gamma_\infty$ be the set of the paths in $\Gamma_\infty$ that pass through a vertex of $L$, and let $J_L\subseteq A_\Gamma$ be the
closed linear span of the $e_{\alpha\beta}$ with $r(\alpha)=r(\beta)\in L$. The sets $L$ and $\Gamma^0\setminus L$, with all the edges of
$\Gamma$ between their vertices, are again Bratteli graphs.

For $x\in\Gamma_\infty$ let $\mathord{\downarrow}x$ be the set of the vertices $v$ with $v\leq w$ for some vertex $w$ of $x$. For
$x,y\in\Gamma_\infty$ write $x\precsim y$ if $\mathord{\downarrow}x\subseteq\mathord{\downarrow}y$, that is, if for every vertex $v$ of $x$ there is
a vertex $w$ of $y$ with $v\leq w$, and $x\asymp y$ if $x\precsim y$ and $y\precsim x$; then $x$ and $y$ have *the same end*. The space
$\operatorname{End}(\Gamma)$ of *ends* of $\Gamma$ is the quotient $\Gamma_\infty/\mathord{\asymp}$ with the quotient topology.
:::

Tail equivalent paths have the same end. An open subset of $\Gamma_\infty$ is called invariant if it contains, with each path, all the
paths that are tail equivalent to it.

:::{prf:theorem} Ideals and quotients
:label: thm-bratteli-graph-ideals

Let $\Gamma$ be a Bratteli graph.

1. The map $L\mapsto J_L$ is an inclusion-preserving bijection from the ideals of $\Gamma$ onto the closed ideals of $A_\Gamma$. Its
   inverse maps $J$ to the set of the vertices $v$ with $e_{\alpha\alpha}\in J$ for some, equivalently for every, $\alpha\in\mathcal{P}_v$.
2. The map $L\mapsto U_L$ is a bijection from the ideals of $\Gamma$ onto the invariant open subsets of $\Gamma_\infty$. Its inverse maps $U$
   to the set of the vertices $v$ such that all the paths in $\Gamma_\infty$ through $v$ are in $U$. Moreover $J_L\cap D_\Gamma=C_0(U_L)$.
3. If $\Delta$ is the Bratteli graph on $\Gamma^0\setminus L$, then $A_\Gamma/J_L$ is isomorphic to $A_\Delta$, and $\Delta_\infty$ is
   the set $\Gamma_\infty\setminus U_L$.
4. If $L$ is regarded as a Bratteli graph, then $A_L$ is isomorphic to a full hereditary C*-subalgebra of $J_L$; so $A_L$ and $J_L$
   are stably isomorphic.

The closed ideals of an AF algebra and the quotients by them are described in the same
way by subsets of a Bratteli diagram. For unital AF
algebras, the closed ideals also correspond to the invariant open subsets of the spectrum of a standard AF diagonal. These
two facts are given here without proof.
:::

:::{prf:proof}
The following is used several times. If $L$ is an ideal and $v\notin L$, then there is a path in $\Gamma_\infty$ through $v$ with no vertex in
$L$. Indeed, if $v$ is not a sink, then it has a successor that is not in $L$, and so on; this gives a maximal path $z$ from $v$ with no
vertex in $L$. The vertices of a path $\alpha\in\mathcal{P}_v$ are not in $L$ either, since $v\notin L$. So $\alpha z$ is as required.

(1) Let $L$ be an ideal of $\Gamma$. If $r(\beta)\in L$ and $e_{\alpha\beta}e_{\gamma\delta}\neq0$, then this product is $e_{\alpha'\delta'}$ with
$r(\beta)\leq r(\alpha')$, so it is in $J_L$. Hence $J_L$ is a closed ideal. Let $J$ be any closed ideal of $A_\Gamma$, and let $L$ be the set
of the $v$ with $e_{\alpha\alpha}\in J$ for some $\alpha\in\mathcal{P}_v$; then $e_{\beta\beta}=e_{\beta\alpha}e_{\alpha\alpha}e_{\alpha\beta}\in J$ for
every $\beta\in\mathcal{P}_v$. If $v\in L$ and $\mu$ is a path from $v$ to $w$, then
$e_{\alpha\mu,\alpha\mu}=e_{\alpha\alpha}e_{\alpha\mu,\alpha\mu}\in J$, so $w\in L$. If all the successors of $v$ are in $L$ and $v$ is not a sink,
then $e_{\alpha\alpha}=\sum_{s(e)=v}e_{\alpha e,\alpha e}\in J$, so $v\in L$. Thus $L$ is an ideal of $\Gamma$. Clearly $J_L\subseteq J$.
Conversely, $J$ is the closure of the union of the ideals $J\cap A_\Gamma^\Lambda$ of the finite-dimensional algebras $A_\Gamma^\Lambda$, and each of these is spanned by the matrix units $e^\Lambda_{\alpha\beta}$ whose end is in a certain set of
exits of $\Lambda$. Let $v$ be in this set and $\alpha,\beta\in\mathcal{P}_v$. If $v$ is a sink, then $e_{\alpha\alpha}=e^\Lambda_{\alpha\alpha}\in J$,
so $v\in L$ and $e^\Lambda_{\alpha\beta}=e_{\alpha\beta}\in J_L$. Otherwise $e^\Lambda_{\alpha\alpha}$ is the sum of the projections
$e_{\alpha e,\alpha e}$ over the edges $e$ from $v$ to vertices outside $\Lambda$. These projections are then in $J$, so $r(e)\in L$ for each
of these edges, and $e^\Lambda_{\alpha\beta}=\sum_ee_{\alpha e,\beta e}\in J_L$. Hence $J=J_L$.

It remains to show that $L$ is the set of the $v$ with $e_{\alpha\alpha}\in J_L$ for $\alpha\in\mathcal{P}_v$. Let $v\notin L$ and
$\alpha\in\mathcal{P}_v$, and let $x=\alpha z$ be a path in $\Gamma_\infty$ with no vertex in $L$. The functional
$a\mapsto\Phi(a)(x)$ vanishes on $J_L$, since $\Phi(e_{\beta\gamma})$ is $0$ or $1_{U_\beta}$, and $x\notin U_\beta$ when $r(\beta)\in L$. But
$\Phi(e_{\alpha\alpha})(x)=1$. So $e_{\alpha\alpha}\notin J_L$.

(2) The set $U_L$ is the union of the open sets $U_\alpha$ with $r(\alpha)\in L$. It is invariant: if $\alpha z$ passes through $w\in L$ and
$r(\beta)=r(\alpha)$, then either $w$ lies on $z$, or $w\leq r(\alpha)$ and so $r(\alpha)\in L$; in both cases $\beta z$ passes through a vertex of
$L$. Let $U$ be an invariant open set, and let $L$ be the set of the $v$ such that all the paths in $\Gamma_\infty$ through $v$ are in $U$. Let
$v\in L$, let $\mu$ be a path from $v$ to $w$, and let $x=\alpha z\in\Gamma_\infty$ with $r(\alpha)=w$. For $\beta\in\mathcal{P}_v$ the path
$\beta\mu z$ passes through $v$, so it is in $U$, and so is the tail equivalent path $x$. Hence $w\in L$. If $v$ is not a sink and its successors
are in $L$, then every path in $\Gamma_\infty$ through $v$ passes through one of them, so $v\in L$. Thus $L$ is an ideal, and
$U_L\subseteq U$. If $x\in U$, then $x\in U_\alpha\subseteq U$ for an initial segment $\alpha$ of $x$, and every path $\beta z$ in $\Gamma_\infty$
with $r(\beta)=r(\alpha)$ is tail equivalent to $\alpha z\in U_\alpha$; so $r(\alpha)\in L$ and $x\in U_L$. Thus $U=U_L$. If one starts with an
ideal $L$, then a vertex $v\notin L$ lies on a path in $\Gamma_\infty$ that is not in $U_L$, so the ideal obtained from $U_L$ is $L$. Finally, $C_0(U_L)$ is
the closed linear span of the functions $1_{U_\alpha}=e_{\alpha\alpha}$ with $r(\alpha)\in L$, because every compact open subset of $U_L$ is a finite
disjoint union of such sets $U_\alpha$. So $C_0(U_L)\subseteq J_L$, and $J_L\cap D_\Gamma\subseteq\Phi(J_L)\subseteq C_0(U_L)$.

(3) Since $\Gamma^0\setminus L$ is downward closed, the minimal vertices of $\Delta$ are those of $\Gamma$ that are not in $L$, and the sets
$\mathcal{P}_v$ for $v\notin L$ are the same in $\Delta$ and in $\Gamma$. A sink of $\Delta$ is a sink of $\Gamma$ by the second property of
ideals. So $\Delta_\infty=\Gamma_\infty\setminus U_L$. Let $T_{\alpha\beta}$ be the element $e_{\alpha\beta}$ of $A_\Delta$ if $r(\alpha)\notin L$, and
$0$ if $r(\alpha)\in L$. This is a $\Gamma$-system in $A_\Delta$, since the end of a product $(\alpha,\beta)(\gamma,\delta)\neq0$ is the larger one
of $r(\beta)$ and $r(\gamma)$, which is in $L$ if and only if one of these two vertices is. By {prf:ref}`thm-bratteli-graph-algebra` it gives a homomorphism of $A_\Gamma$ onto
$A_\Delta$. The vertices $v$ with $T_{\alpha\alpha}=0$ for $\alpha\in\mathcal{P}_v$ are those of $L$, so its kernel is $J_L$ by (1).

(4) For every minimal vertex $v$ of the graph $L$ choose a path $\alpha_v\in\mathcal{P}_v$ in $\Gamma$. Its vertices other than $v$ are not in $L$:
otherwise, the one before $v$ would be in $L$, and $v$ would not be minimal in $L$. For finite paths $\gamma$, $\delta$ in $L$ that start at
minimal vertices $v$, $w$ of $L$ and have the same end, put $T_{\gamma\delta}=e_{\alpha_v\gamma,\alpha_w\delta}$. If $\alpha_v\gamma$ is an initial
segment of $\alpha_w\delta$, then both have the same first vertex in $L$, so $v=w$, and $\gamma$ is an initial segment of $\delta$. A vertex of
$L$ has the same successors in $L$ as in $\Gamma$. So $(T_{\gamma\delta})$ is an $L$-system, and gives a homomorphism $\varphi\colon A_L\to J_L$. Its kernel
corresponds to the empty ideal of $L$, so it is injective by (1). Let $B=\varphi(A_L)$. Consider a product
$e_{\alpha_v\gamma,\alpha_w\delta}\,e_{\kappa\lambda}\,e_{\alpha_{v'}\gamma',\alpha_{w'}\delta'}\neq0$, where $r(\kappa)\in L$. If $\kappa$ is an initial
segment of $\alpha_w\delta$, then it contains $\alpha_w$, since it ends in $L$. So the product of the first two factors has the form
$e_{\alpha_v\gamma'',\lambda'}$, where $\gamma''$ is a path in $L$ that starts at $v$, and the whole product has the form
$e_{\alpha_v\gamma''',\alpha_{w'}\delta'''}$ for similar reasons. Hence $BJ_LB\subseteq B$, and $B$ is hereditary in $J_L$, as in the proof of
{prf:ref}`thm-bratteli-graph-corner`. A closed ideal of $J_L$ that contains $B$ is a closed ideal of $A_\Gamma$. By (1) it is $J_{L'}$ for an ideal $L'\subseteq L$ that
contains all the minimal vertices of $L$, so $L'=L$. Thus $B$ is full, and {prf:ref}`thm-brown-stable-isomorphism` applies.
:::

The algebras $A_L$ and $J_L$ need not be isomorphic. If $\Gamma$ consists of three vertices $u$, $v$, and $w$, of one edge from $v$ to $u$, and
of two edges from $v$ to $w$, then $L=\{w\}$ is an ideal of $\Gamma$, $J_L\cong M_2$, and $A_L=\mathbb{C}$.

:::{prf:lemma}
:label: lem-bratteli-path-representations

Let $\Gamma$ be a Bratteli graph, $x\in\Gamma_\infty$, and let $[x]$ be the countable set of the paths that are tail equivalent to $x$. There is a
representation $\pi_x$ of $A_\Gamma$ on $\ell^2([x])$ such that, for the canonical basis $(\delta_y)_{y\in[x]}$,

$$
\pi_x(e_{\alpha\beta})\delta_{\beta z}=\delta_{\alpha z},\qquad \pi_x(e_{\alpha\beta})\delta_y=0\quad(y\notin U_\beta).
$$

1. The representation $\pi_x$ is irreducible, and its kernel is $P_x=J_L$ for the ideal $L=\Gamma^0\setminus\mathord{\downarrow}x$ of $\Gamma$.
2. If $\pi$ is an irreducible representation of $A_\Gamma$ on $H$ and $\xi\in H$ is a nonzero vector with $\pi(e_{\alpha\alpha})\xi=\xi$ for every
   initial segment $\alpha\in\bigcup_v\mathcal{P}_v$ of $x$, then $\pi$ is unitarily equivalent to $\pi_x$.
3. For $y\in\Gamma_\infty$, the representations $\pi_x$ and $\pi_y$ are unitarily equivalent if and only if $x$ and $y$ are tail equivalent.

:::

:::{prf:proof}
The displayed operators form a $\Gamma$-system, so $\pi_x$ exists by {prf:ref}`thm-bratteli-graph-algebra`. Let $\omega$ be a state of $A_\Gamma$
with $\omega(e_{\alpha\alpha})=1$ for every initial segment $\alpha$ of $x$. If $\beta$ is a finite path from a minimal vertex that is not an initial
segment of $x$, then $x$ has an initial segment $\alpha$ such that neither of $\alpha$ and $\beta$ is an initial segment of the other. So
$e_{\alpha\alpha}+e_{\beta\beta}$ is a projection, and $\omega(e_{\beta\beta})=0$. For $(\alpha,\beta)\in B_\Gamma$ with $\alpha\neq\beta$, at most one of
the two paths is an initial segment of $x$, since $r(\alpha)=r(\beta)$. The Cauchy–Schwarz inequality gives
$|\omega(e_{\alpha\beta})|^2\leq\omega(e_{\alpha\alpha})\,\omega(e_{\beta\beta})=0$, because
$e_{\alpha\beta}=e_{\alpha\alpha}e_{\alpha\beta}$ and $e_{\alpha\beta}^*e_{\alpha\beta}=e_{\beta\beta}$. So $\omega$ is the state
$\omega_x\colon a\mapsto\Phi(a)(x)$. If $\omega_x$ is a convex combination of two states with positive coefficients, then both have the value $1$ at these
$e_{\alpha\alpha}$, so both are equal to $\omega_x$. Hence $\omega_x$ is pure. The vector $\delta_x$ is cyclic for $\pi_x$, and
$\langle\pi_x(a)\delta_x,\delta_x\rangle=\omega_x(a)$, as one sees for $a=e_{\alpha\beta}$. So $\pi_x$ is irreducible by
{prf:ref}`thm-pure-irreducible`. In (2) the state $a\mapsto\langle\pi(a)\xi,\xi\rangle$, for $\|\xi\|=1$, is $\omega_x$, and $\xi$ is cyclic, so $\pi$
is unitarily equivalent to $\pi_x$ by the uniqueness in {prf:ref}`thm-gns`.

For $\alpha\in\mathcal{P}_v$ the operator $\pi_x(e_{\alpha\alpha})$ is the projection onto $\ell^2([x]\cap U_\alpha)$. It is nonzero if and only if
$v\in\mathord{\downarrow}x$: if $\alpha z\in[x]$, then the path $\alpha z$ has the same end as $x$, so $v\in\mathord{\downarrow}x$; and if $x=\beta z$ and $\mu$ is a path
from $v$ to $r(\beta)$, then $\alpha\mu z\in[x]\cap U_\alpha$. By (1) of {prf:ref}`thm-bratteli-graph-ideals` this gives the kernel. For (3), if $\pi_x$ and
$\pi_y$ are unitarily equivalent, then there is a unit vector $\eta\in\ell^2([x])$ that is in the range of $\pi_x(e_{\alpha\alpha})$ for every initial
segment $\alpha$ of $y$. So $\eta$ is a multiple of $\delta_y$, and $y\in[x]$. The converse is clear, since $\pi_x$ depends only on $[x]$.
:::

:::{prf:theorem} Primitive ideal space
:label: thm-bratteli-graph-spectrum

Let $\Gamma$ be a Bratteli graph and $x,y\in\Gamma_\infty$.

1. The path $y$ is in the closure of the set of the paths tail equivalent to $x$ if and only if $y\precsim x$. So $x\asymp y$ if and only if the
   two sets of tail equivalent paths have the same closure.
2. The map that sends the end of $x$ to the kernel $P_x$ of $\pi_x$ is a homeomorphism of $\operatorname{End}(\Gamma)$ onto the primitive ideal space
   $\operatorname{Prim}(A_\Gamma)$.
3. The end of $x$ is in the closure of the end of $y$ in $\operatorname{End}(\Gamma)$ if and only if $x\precsim y$, and if and only if every initial
   segment of $x$ is an initial segment of some $z\in\Gamma_\infty$ with $z\asymp y$.

For unital AF algebras, the primitive ideal space is also the quotient of the spectrum of a standard AF diagonal by the relation of having the same orbit closure, a fact given here
without proof.
:::

:::{prf:proof}
(1) As shown in the proof of {prf:ref}`lem-bratteli-path-representations`, for an initial segment $\alpha$ of $y$ the set $U_\alpha$ contains a path tail
equivalent to $x$ if and only if $r(\alpha)\in\mathord{\downarrow}x$. Every vertex of $y$ is the end of such a path $\alpha$.

(2) By {prf:ref}`lem-bratteli-path-representations` the ideals $P_x$ are primitive, and $P_x=P_y$ if and only if $x\asymp y$. Let $P$ be a primitive
ideal, $P=J_L$ with an ideal $L$ of $\Gamma$, and $F=\Gamma^0\setminus L$, which is nonempty and downward closed. First, any $v,w\in F$ have a common upper
bound in $F$. Suppose not. Let $I_v$ be the set of the vertices $u$ such that every path in $\Gamma_\infty$ through $u$ passes through a vertex $v'\geq v$,
and define $I_w$ in the same way. By (2) of {prf:ref}`thm-bratteli-graph-ideals`, applied to the invariant open set of the paths that pass through a
vertex $v'\geq v$, the set $I_v$ is an ideal of $\Gamma$; it contains $v$. If $u\in I_v\cap I_w$ were not in $L$, there would be a path in
$\Gamma_\infty$ through $u$ with no vertex in $L$. It would pass through vertices $v'\geq v$ and $w'\geq w$, and the later one of them would be a common
upper bound of $v$ and $w$ in $F$. So $I_v\cap I_w\subseteq L$, and $J_{I_v}J_{I_w}\subseteq J_{I_v}\cap J_{I_w}=J_{I_v\cap I_w}\subseteq P$ by (1) of {prf:ref}`thm-bratteli-graph-ideals`,
while neither $J_{I_v}$ nor $J_{I_w}$ is contained in $P$. This is impossible, because $P$ is prime ({prf:ref}`prop-primitive-prime`).

Next, $F=\mathord{\downarrow}x$ for some $x\in\Gamma_\infty$. If $F$ has a largest element $w$, then $w$ is a sink: otherwise, some successor of $w$ would be in
$F$, because $L$ is an ideal. Take $x\in\mathcal{P}_w$. If $F$ has no largest element, enumerate $F$ as $v_1,v_2,\ldots$, with repetitions if necessary, and choose
$w_1\leq w_2\leq\cdots$ in $F$ with $w_n\geq v_n$ and $w_{n+1}\neq w_n$, which is possible since any two elements of $F$ have a common upper bound in $F$. A path
in $\mathcal{P}_{w_1}$, followed by paths from $w_n$ to $w_{n+1}$ for $n=1,2,\ldots$, is an infinite path $x$ with $\mathord{\downarrow}x=F$. So $P=P_x$, and the map
is a bijection.

The open subsets of $\operatorname{Prim}(A_\Gamma)$ are the sets of the primitive ideals that do not contain $J_L$, for the ideals $L$ of $\Gamma$. Now
$J_L\not\subseteq P_x$ if and only if $L$ contains a vertex of $\mathord{\downarrow}x$, that is, if and only if $x\in U_L$. The set $U_L$ therefore contains with
$x$ all the paths with the same end. Conversely, an open set with this property is invariant, so it is $U_L$ for some $L$ by
{prf:ref}`thm-bratteli-graph-ideals`. So the open sets correspond to each other.

(3) By (2) the end of $x$ is in the closure of that of $y$ if and only if $P_y\subseteq P_x$, that is, $\mathord{\downarrow}x\subseteq\mathord{\downarrow}y$. If this
holds and $\alpha$ is an initial segment of $x$, then by (1) there is a path $z\in U_\alpha$ that is tail equivalent to $y$. Conversely, if $\alpha$ is an initial
segment of $z\asymp y$, then $r(\alpha)\in\mathord{\downarrow}z=\mathord{\downarrow}y$.
:::

:::{prf:proposition}
:label: prop-bratteli-graph-hausdorff

For a Bratteli graph $\Gamma$ the following are equivalent:

1. $\operatorname{Prim}(A_\Gamma)$ is a Hausdorff space;
2. if $x,y\in\Gamma_\infty$ do not have the same end, then there are disjoint ideals $L$ and $M$ of $\Gamma$ such that $x$ passes through a
   vertex of $L$ and $y$ through a vertex of $M$;
3. if $x,y\in\Gamma_\infty$ do not have the same end, then there are a vertex $v$ of $x$ and a vertex $w$ of $y$ without a common upper bound.

The spectrum of a liminal AF algebra is Hausdorff if and only if a condition like (3) holds for a Bratteli diagram of the
algebra; this is given here without proof.
:::

:::{prf:proof}
If a path passes through a vertex of $L$ and a vertex of $M$, for ideals $L$ and $M$, then the later one of the two vertices is in $L\cap M$. So
$U_L\cap U_M=U_{L\cap M}$, and this is empty if and only if $L\cap M=\varnothing$, since every vertex lies on a path in $\Gamma_\infty$. Thus (1) and (2) are
equivalent by {prf:ref}`thm-bratteli-graph-ideals` and {prf:ref}`thm-bratteli-graph-spectrum`. If (2) holds, take a vertex $v\in L$ of $x$ and a vertex
$w\in M$ of $y$; their common upper bounds would be in $L\cap M$. If $v$ and $w$ are as in (3), then the set of the paths in $\Gamma_\infty$ that pass through a vertex
$v'\geq v$ and the corresponding set for $w$ are open. Each contains, with a path, all the paths with the same end, because it consists of the $z$ with
$v\in\mathord{\downarrow}z$, or $w\in\mathord{\downarrow}z$. They are disjoint, since otherwise $v$ and $w$ would have a common upper bound. So (1) holds.
:::

(sec-bratteli-graph-type)=
## Scattered, elementary, liminal, and postliminal algebras

:::{prf:theorem} Scattered and elementary ideals
:label: thm-bratteli-graph-scattered

Let $\Gamma$ be a Bratteli graph and $L$ an ideal of $\Gamma$.

1. The ideal $J_L$ of $A_\Gamma$ is a scattered C*-algebra if and only if $U_L$ is countable. In particular $A_\Gamma$ is scattered if and only if
   $\Gamma_\infty$ is countable.
2. The ideal $J_L$ is nonzero and elementary if and only if $U_L$ is nonempty and countable and all the paths in $U_L$ have the same end. In particular
   $A_\Gamma$ is nonzero and elementary if and only if $\Gamma_\infty$ is countable and $\operatorname{End}(\Gamma)$ has exactly one point.

The second statement has an analogue for Bratteli
diagrams (see also {prf:ref}`rem-lazar-taylor-diagrams`).
:::

:::{prf:proof}
(1) By {prf:ref}`thm-scattered-cstar` it must be shown that the spectrum of the separable algebra $J_L$ is countable if and only if $U_L$ is. Suppose
first that $U_L$ is countable, and let $\pi$ be an irreducible representation of $J_L$ on $H$. By {prf:ref}`lem-extension-from-ideal` it is the restriction of an
irreducible representation of $A_\Gamma$, also denoted by $\pi$. Since $e_{\alpha\beta}=e_{\alpha\alpha}e_{\alpha\beta}$, the span of $C_0(U_L)J_L$ is dense in
$J_L$, so the restriction of $\pi$ to $C_0(U_L)$ is non-degenerate. For a unit vector $\xi\in H$ there is a Radon probability measure $\mu$ on $U_L$ with
$\langle\pi(f)\xi,\xi\rangle=\int f\,d\mu$ for $f\in C_0(U_L)$ ({prf:ref}`thm-riesz-representation`). As $U_L$ is countable, $\mu(\{x\})>0$ for some
$x\in U_L$. For the initial segments $\alpha$ of $x$ the projections $\pi(e_{\alpha\alpha})$ decrease when $\alpha$ becomes longer. Let $p$ be their strong limit, or
the last of them if $x$ is finite. Then $\langle p\xi,\xi\rangle=\mu(\{x\})>0$, because the sets $U_\alpha$ with $r(\alpha)\in L$ are contained in $U_L$ and decrease to $\{x\}$.
A nonzero vector in the range of $p$ is fixed by all the $\pi(e_{\alpha\alpha})$, so $\pi$ is unitarily equivalent to $\pi_x$ by
{prf:ref}`lem-bratteli-path-representations`. Hence the spectrum of $J_L$ is countable.

Suppose now that the spectrum of $J_L$ is countable. For $x\in U_L$ the representation $\pi_x$ does not vanish on $J_L$, because $L$ contains a
vertex of $\mathord{\downarrow}x$. So its restriction to $J_L$ is irreducible by {prf:ref}`lem-restriction-to-ideal`, and it determines $\pi_x$ by
{prf:ref}`lem-extension-from-ideal`. By {prf:ref}`lem-bratteli-path-representations`, paths in $U_L$ that are not tail equivalent give inequivalent
representations of $J_L$. So $U_L$ contains only countably many classes of tail equivalence, each of which is countable.

(2) Since $J_L$ is an ideal, its closed ideals are the closed ideals of $A_\Gamma$ contained in it. They are the $J_M$ for the ideals $M\subseteq L$ of
$\Gamma$, and $J_M$ determines $M$ and $U_M$ by {prf:ref}`thm-bratteli-graph-ideals`. If $J_L$ is elementary and nonzero, then it is simple, and it has only one
irreducible representation up to unitary equivalence ({prf:ref}`cor-representations-compacts`), so it is scattered by
{prf:ref}`thm-scattered-cstar`, and $U_L$ is countable by (1). For $x\in U_L$ the ideal $P_x\cap J_L$ is not $J_L$, as shown in (1), so it is zero, and
$L\setminus\mathord{\downarrow}x$ is empty by {prf:ref}`thm-bratteli-graph-ideals`. If $y\in U_L$ had a vertex $u$ outside $\mathord{\downarrow}x$, then the later one of $u$ and of a
vertex of $y$ in $L$ would be in $L\setminus\mathord{\downarrow}x$. So $y\precsim x$, and by symmetry all the paths in $U_L$ have the same end. Conversely, let $U_L$ be nonempty and countable, and suppose that its elements have the same end. If $M\subseteq L$ is a
nonempty ideal, then $U_M$ is a nonempty subset of $U_L$ that contains with a path all the paths with the same end, so $U_M=U_L$ and $M=L$. So $J_L$ is
simple. It is scattered by (1), so it is of type I ({prf:ref}`thm-scattered-cstar`) and elementary ({prf:ref}`prop-type-i-elementary`).
:::

:::{prf:example}
:label: ex-bratteli-graph-uhf

If $\Gamma_\infty$ is countable, then $\operatorname{End}(\Gamma)$ is countable. The converse is false. Let $\Gamma$ have vertices $v_0,v_1,v_2,\ldots$ and two edges
from $v_n$ to $v_{n+1}$ for every $n$. Then $\mathcal{P}_{v_n}$ has $2^n$ elements, and for $\Lambda=\{v_0,\ldots,v_n\}$ the algebra $A_\Gamma^\Lambda$ is
isomorphic to $M_{2^n}$ and contains the unit of $A_\Gamma$. So $A_\Gamma$ is the UHF algebra of type $2^\infty$, and $\Gamma_\infty$ is homeomorphic to the Cantor
set. But all the paths in $\Gamma_\infty$ have the same end, since they pass through all the vertices.
:::

For $x\in\Gamma_\infty$ let $\Gamma(x)$ be the Bratteli graph on the set $\mathord{\downarrow}x$, the complement of an ideal of $\Gamma$. By (3) of
{prf:ref}`thm-bratteli-graph-ideals`, $A_\Gamma/P_x$ is isomorphic to $A_{\Gamma(x)}$, and $\Gamma(x)_\infty$ is the set of the $y\in\Gamma_\infty$ with
$y\precsim x$. For $y\in\Gamma(x)_\infty$ the set $\mathord{\downarrow}y$ is the same in $\Gamma(x)$ and in $\Gamma$.

:::{prf:theorem} Liminal and postliminal algebras
:label: thm-bratteli-graph-type

Let $\Gamma$ be a Bratteli graph.

1. The algebra $A_\Gamma$ is liminal if and only if for every $x\in\Gamma_\infty$ the set of the $y\in\Gamma_\infty$ with $y\precsim x$ is countable and all its
   elements have the same end as $x$.
2. The algebra $A_\Gamma$ is postliminal if and only if for every $x\in\Gamma_\infty$ the graph $\Gamma(x)$ has an ideal $L$ such that the set of the paths in
   $\Gamma(x)_\infty$ that pass through a vertex of $L$ is nonempty and countable and all its elements have the same end.
:::

:::{prf:proof}
(1) By (2) of {prf:ref}`thm-bratteli-graph-scattered`, applied to the graph $\Gamma(x)$, the condition says that $A_\Gamma/P_x$ is elementary for every
$x\in\Gamma_\infty$. If $A_\Gamma$ is liminal, then $A_\Gamma/P_x\cong\pi_x(A_\Gamma)$ is the algebra of all compact operators on $\ell^2([x])$. Conversely, let $\pi$ be an
irreducible representation of $A_\Gamma$. Its kernel is $P_x$ for some $x\in\Gamma_\infty$ by {prf:ref}`thm-bratteli-graph-spectrum`. So $\pi$ is an irreducible
representation of the elementary algebra $A_\Gamma/P_x$, hence unitarily equivalent to the identity representation ({prf:ref}`cor-representations-compacts`),
and its image consists of compact operators.

(2) By {prf:ref}`thm-glimm-type-i`, $A_\Gamma$ is postliminal if and only if $\pi(A_\Gamma)$ contains a nonzero compact operator for every irreducible
representation $\pi$; then it contains all of them ({prf:ref}`cor-compacts-simple`). Suppose that this holds. For $x\in\Gamma_\infty$ the representation $\pi_x$ induces a
faithful irreducible representation of $A_{\Gamma(x)}\cong A_\Gamma/P_x$, and the inverse image of the ideal of compact operators is a nonzero elementary ideal of
$A_{\Gamma(x)}$. It is $J_L$ for an ideal $L$ of $\Gamma(x)$, which has the required property by {prf:ref}`thm-bratteli-graph-scattered`. Conversely, let $\pi$ be an
irreducible representation of $A_\Gamma$, with kernel $P_x$, and let $L$ be as in the statement. Then $\pi$ induces a faithful irreducible representation of
$A_{\Gamma(x)}$, in which $J_L$ is a nonzero elementary ideal by {prf:ref}`thm-bratteli-graph-scattered`. Its restriction to $J_L$ is irreducible
({prf:ref}`lem-restriction-to-ideal`), so it is unitarily equivalent to the identity representation of an algebra of compact operators. Hence
$\pi(A_\Gamma)$ contains nonzero compact operators.
:::

:::{prf:remark}
:label: rem-lazar-taylor-diagrams

By (3) of {prf:ref}`thm-bratteli-graph-spectrum`, the condition that $x\asymp y$ whenever every initial segment of
$x$ is an initial segment of some $z\asymp y$ says that the points of $\operatorname{Prim}(A_\Gamma)$ are closed. The
elementary, liminal, and postliminal AF algebras can also be characterised by conditions on a Bratteli diagram of the algebra in which multiplicities occur, that is, numbers of paths
between two vertices; for elementary algebras, any two vertices must also have a common upper bound. The condition of this kind for liminal algebras with Hausdorff spectrum is about common upper bounds, like (3) of {prf:ref}`prop-bratteli-graph-hausdorff`. The conditions with
multiplicities describe the same properties of the algebras as those given here, but they should not be compared clause by clause: in a rooted binary tree, with the
edges directed away from the root, there is at most one path between two vertices, while $\Gamma_\infty$ is homeomorphic to the Cantor set. In this case every $\mathcal{P}_v$ has one
element, and $A_\Gamma=C(\Gamma_\infty)$.
:::

(sec-bratteli-graph-k-theory)=
## Ordered K-theory

For a set $S$ let $\mathbb{Z}^{(S)}$ be the free abelian group with basis $(\delta_v)_{v\in S}$, and $\mathbb{N}^{(S)}$ the set of the linear combinations of the
$\delta_v$ with nonnegative integer coefficients.

:::{prf:theorem} Ordered $K_0$-group
:label: thm-bratteli-graph-k-theory

Let $\Gamma$ be a Bratteli graph, and let $\Gamma^0_{\mathrm{reg}}$ be the set of the vertices that are not sinks. Define a homomorphism

$$
\partial_\Gamma\colon\mathbb{Z}^{(\Gamma^0_{\mathrm{reg}})}\to\mathbb{Z}^{(\Gamma^0)},\qquad
\partial_\Gamma(\delta_v)=\delta_v-\sum_{s(e)=v}\delta_{r(e)} .
$$

There is an isomorphism of $K_0(A_\Gamma)$ onto the cokernel of $\partial_\Gamma$ that maps $[e_{\alpha\alpha}]$ to the class of $\delta_{r(\alpha)}$ for every
finite path $\alpha$ from a minimal vertex, and maps $K_0(A_\Gamma)_+$ onto the image of $\mathbb{N}^{(\Gamma^0)}$. The algebra $A_\Gamma$ is unital if and only if
$\Gamma$ has only finitely many minimal vertices, and then $[1]$ is mapped to the class of $\sum_v\delta_v$, where $v$ runs over the minimal vertices.
:::

:::{prf:proof}
Let $\Lambda$ be a finite downward closed set of vertices, and let $C_\Lambda$ be the quotient of $\mathbb{Z}^{(\Lambda)}$ by the subgroup generated by the elements
$\partial_\Gamma(\delta_v)$ for the $v\in\Lambda$ that are not exits of $\Lambda$, that is, for the $v\in\Gamma^0_{\mathrm{reg}}$ such that $v$ and all its successors are in
$\Lambda$. The class of $e_{\alpha\alpha}$ in $K_0(A_\Gamma^\Lambda)$ depends only on $r(\alpha)$, since $e_{\alpha\alpha}=e_{\alpha\beta}e_{\alpha\beta}^*$ and
$e_{\beta\beta}=e_{\alpha\beta}^*e_{\alpha\beta}$ for $r(\alpha)=r(\beta)$. By (2) of {prf:ref}`def-bratteli-graph-algebra` there is a homomorphism
$\theta_\Lambda\colon C_\Lambda\to K_0(A_\Gamma^\Lambda)$ that maps the class of $\delta_v$ to $[e_{\alpha\alpha}]$ for $\alpha\in\mathcal{P}_v$. It is an isomorphism. To
see this, note that $K_0(A_\Gamma^\Lambda)$ is free abelian with basis $g_v=[e^\Lambda_{\alpha\alpha}]$, $\alpha\in\mathcal{P}_v$, for the exits $v$ of $\Lambda$. Let
$\theta'$ be the homomorphism from this group to $C_\Lambda$ that maps $g_v$ to the class $h_v$ of $\delta_v-\sum_e\delta_{r(e)}$, where $e$ runs over the edges from
$v$ to vertices of $\Lambda$. Then $\theta_\Lambda(\theta'(g_v))=g_v$ by the definition of $e^\Lambda_{\alpha\alpha}$. By (2) of {prf:ref}`lem-bratteli-stages`,
$\theta_\Lambda(\delta_v)=\sum_\mu g_{r(\mu)}$, where $\mu$ runs over the paths from $v$ to exits of $\Lambda$ inside $\Lambda$. If $h_w$ is defined by the same formula for all $w\in\Lambda$, then
$h_w=0$ when $w$ is not an exit. So $\theta'(\theta_\Lambda(\delta_v))=\sum_\mu h_{r(\mu)}$, where now $\mu$ runs over all the paths from $v$ to vertices of
$\Lambda$. This sum is the class of $\sum_\mu\bigl(\delta_{r(\mu)}-\sum_e\delta_{r(\mu e)}\bigr)$, where $e$ runs over the edges from $r(\mu)$ to vertices of $\Lambda$. Here every
path with at least one edge occurs once with each sign, so the sum is the class of $\delta_v$.

By {prf:ref}`thm-elliott-af`, $K_0(A_\Gamma)$ is the inductive limit of the groups $K_0(A_\Gamma^\Lambda)$, along an increasing sequence of finite downward closed sets with union
$\Gamma^0$. Since the isomorphisms $\theta_\Lambda$ are compatible with the inclusions, it is isomorphic to the limit of the groups $C_\Lambda$. This is the cokernel of
$\partial_\Gamma$, because every $v\in\Gamma^0_{\mathrm{reg}}$ is, together with its successors, in the sets $\Lambda$ from some point on. The positive cone
$K_0(A_\Gamma)_+$ is generated by the images of the elements $g_v$, because the isomorphism is one of ordered groups. If $v$ is a sink,
then $g_v=[e_{\alpha\alpha}]$, and otherwise $e^\Lambda_{\alpha\alpha}$ is the sum of the projections $e_{\alpha e,\alpha e}$ for the edges $e$ from $v$ to
vertices outside $\Lambda$. So $K_0(A_\Gamma)_+$ is generated by the classes $[e_{\alpha\alpha}]$.

By the product formula, an increasing approximate unit of $A_\Gamma$ is given by the projections $\sum_ve_{vv}$, where $v$ runs over the minimal vertices in finite sets. If $A_\Gamma$
is unital, then one of these projections is the unit, so there are only finitely many minimal vertices. The converse and the last statement are clear.
:::

The homomorphism $\partial_\Gamma$ is injective: if $f\neq0$, choose $v$ with $f(v)\neq0$ that
is not a successor of a vertex with this property; then the coefficient of $\delta_v$ in
$\partial_\Gamma(f)$ is $f(v)$. For an arbitrary graph in which every vertex has only finitely
many outgoing edges, $K_0(C^*(\Gamma))$ and $K_1(C^*(\Gamma))$
({prf:ref}`def-k-zero-cstar` and {prf:ref}`rem-cuntz-k-theory`) are the cokernel and the kernel
of the homomorphism defined in the same way, and the monoid of the equivalence classes of
projections in matrix algebras over $C^*(\Gamma)$ is given by generators, one for each vertex,
and relations. These two facts are stated here without proof; with
{prf:ref}`thm-bratteli-graph-corner` they give another proof of
{prf:ref}`thm-bratteli-graph-k-theory`.

% history

Bratteli diagrams come from Bratteli's paper of 1972 on AF algebras {cite:p}`Bratteli1972`. In
1975 Strătilă and Voiculescu described a unital AF algebra by a maximal abelian subalgebra and a
group that acts on its spectrum. They read the closed ideals off the invariant open sets and the
primitive ideals off the closures of the orbits (Theorem I.2.4 and Sections I.2.9 and I.2.11 of
{cite}`StratilaVoiculescu1975`). Renault put groupoids in the place of the group in 1980,
defined the approximately finite ones, and showed that their C*-algebras are exactly the AF
algebras (Definition III.1.1, Remarks III.1.2, and Proposition III.1.15 of {cite}`Renault1980`).
Another definition of these groupoids came into use later; Clark, an Huef, Lima, and Sehnem
proved in 2025 that the two agree, although they are built on different notions of an elementary
groupoid (Definition 3.1 and Theorem 4.6 of {cite}`ClarkanHuefLimaSehnem2025`).

Lazar and Taylor studied in 1980 how an AF algebra is reflected in its Bratteli diagrams. They
described its closed ideals and quotients (Proposition 2.14 of {cite}`LazarTaylor1980Diagrams`),
and characterised the elementary, liminal, and postliminal algebras and the liminal ones with
Hausdorff spectrum (Corollary 3.7 and Theorems 3.8, 3.11, and 3.13 of
{cite}`LazarTaylor1980Diagrams`). For ideals, and for the inductive limits in the last
subsection, see also Davidson's book (Lemma III.4.1, Theorems III.4.2 and IV.3.3 of
{cite}`Davidson1996`).

The C*-algebras of graphs grew out of those that Cuntz and Krieger attached in 1980 to matrices
of zeros and ones {cite:p}`CuntzKrieger1980`. Kumjian, Pask, Raeburn, and Renault treated locally
finite graphs in 1997, by the groupoid of the infinite paths
{cite:p}`KumjianPaskRaeburnRenault1997`, and in 1998 Kumjian, Pask, and Raeburn proved that the
algebra of a graph is AF if and only if the graph has no loops {cite:p}`KumjianPaskRaeburn1998`.
The definition used here is in Section 1 of {cite}`BatesPaskRaeburnSzymanski2000`. Drinen showed
in 2000 that every AF algebra comes from a graph obtained from one of its Bratteli diagrams, and
that the diagonal subalgebras of AF algebras in the two senses in use are the same (Theorems 1
and 2 of {cite}`Drinen2000`). Up to the number of new vertices, the graph in the proof of
{prf:ref}`thm-bratteli-graph-realisation` is one that Drinen attributes to Kumjian (end of
Section 3 of {cite}`Drinen2000`). The $K$-theory of graph C*-algebras is due to Raeburn and
Szymański (Theorem 3.2 of {cite}`RaeburnSzymanski2004`), and the description of the monoid of
projections to Ara, Moreno, and Pardo (Theorem 7.1 of {cite}`AraMorenoPardo2007`).

Inverse semigroups were defined by Vagner in 1952, under the name of generalised groups
{cite:p}`Vagner1952`, and by Preston in 1954 {cite:p}`Preston1954`. The graph inverse semigroup
in the form used here is that of Paterson (Section 3 of {cite}`Paterson2002`). Tight
representations, the tight spectrum, and {prf:ref}`thm-exel-tight` are due to Exel, in a paper of
2008 {cite:p}`Exel2008`, which the first subsection follows. There the tight spectrum is defined
by the tightness condition, and the ultrafilters are shown to be dense in it (Theorem 12.9 of
{cite}`Exel2008`).

Bratteli graphs that need not be divided into levels, and the results on them, are due to
Lupini. They come from a preprint of 2026, posted on Zenodo, which has not been refereed
{cite:p}`LupiniBratteliGraphs2026`. The preprint mostly applies general theorems on groupoids
and on graph C*-algebras, and derives {prf:ref}`thm-bratteli-graph-k-theory` from the results of
Raeburn and Szymański and of Ara, Moreno, and Pardo, while the proofs given here compute with
matrix units. It also compares its conditions with those of Lazar and Taylor (Remark 8.15 of
{cite}`LupiniBratteliGraphs2026`).
