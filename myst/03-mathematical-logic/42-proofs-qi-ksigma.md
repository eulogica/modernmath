(sec-proofs-qi-ksigma)=
# Proofs: quasi-isometry is universal among $K_\sigma$ equivalence relations

This section reproduces, from the paper of LogicArtificialis {cite}`LupiniQIKsigma2026` in its
second version, of 28 November 2026, deposited on Zenodo, the proofs of the results of
{prf:ref}`thm-map-vi-qi`: quasi-isometry of finitely generated groups is a universal
$K_\sigma$ equivalence relation, virtual isomorphism is strictly Borel reducible to it, by a
continuous reduction, and no Borel map selects a virtual-isomorphism class, or an isomorphism
class, within each quasi-isometry class. These answer Thomas's universality conjecture, his
question whether virtual isomorphism is strictly Borel reducible to quasi-isometry, and his
non-selection conjectures ({prf:ref}`rem-quasi-isometry-problems`). The paper has not been
refereed. The text is that of the paper, with British spelling: its sections appear as
subsections, its macros are expanded and its labels renamed, and of its introduction only the
definitions used by the main results and the statements of Theorems A and C and Corollary B are
kept. This section reproduces Sections 2–5 of the paper, without the remark that closes
Section 5, which compares its Theorem 5.15 with the literature; Section 6 gives a second proof
of the non-selection theorem, and Sections 7 and 8 study the Borel degree of virtual
isomorphism and its relation to the summable ideal, and are not reproduced. The groups, spaces
and theorems of geometric group theory on which the proofs rest are those of the entries on
trees, small cancellation, quasi-isometries and hyperbolic groups of the area Group theory and
generalizations ([](#sec-about-group-theory)). Where the encyclopaedia requires every
statement to be self-contained and every result to be proved or sourced, the reproduced text is
amended: each statement that uses notation fixed in the text around it names the subsections
that fix it, and the references to Section 6 and to the introduction of the paper name them as
such.

(sec-qk-main-results)=
## Main results of the paper

A finitely generated group carries a word metric that is well defined up to bi-Lipschitz equivalence, and Gromov's programme classifies such groups by the large-scale geometry of these metrics. The coarsest natural notion of sameness is *quasi-isometry*. Two finitely generated groups $G$ and $H$ are quasi-isometric, written $G\mathrel{\simeq_{\mathrm{QI}}} H$, if there are a map $\varphi\colon G\to H$ and constants $\lambda\ge1$, $\epsilon\ge0$ with

$$
 \lambda^{-1}d_G(x,y)-\epsilon\le d_H(\varphi(x),\varphi(y))\le\lambda d_G(x,y)+\epsilon
$$

for all $x,y\in G$ and with image $\epsilon$-dense in $H$. Algebra enters through *virtual isomorphism*: $G\mathrel{\simeq_{\mathrm{VI}}} H$ if there are finite-index subgroups $G_0\le G$, $H_0\le H$ and finite normal subgroups $E\lhd G_0$, $F\lhd H_0$ such that $G_0/E\cong H_0/F$. Passing to a finite-index subgroup or dividing by a finite normal subgroup does not change the quasi-isometry type, so

$$
 {\cong}\ \subseteq\ {\mathrel{\simeq_{\mathrm{VI}}}}\ \subseteq\ {\mathrel{\simeq_{\mathrm{QI}}}}.
$$

Let $\mathcal G_d$ be the compact space of normal subgroups of the free group $F_d$ with ordered basis; a normal subgroup $N$ represents the marked group $F_d/N$, and a basic neighbourhood prescribes finitely many relations and nonrelations. The space of finitely generated marked groups is $\mathcal G=\bigsqcup_{d\ge1}\mathcal G_d$, and we compare marked groups through their underlying groups. If $E$ and $F$ are equivalence relations on standard Borel spaces $X$ and $Y$, then $E\mathrel{\le_B} F$ means that there is a Borel map $f\colon X\to Y$ with $x\mathrel Ey\Leftrightarrow f(x)\mathrel Ff(y)$, and $E\mathrel{<_B} F$ means $E\mathrel{\le_B} F$ and $F\mathrel{\not\le_B} E$. An equivalence relation on a Polish space is *$K_\sigma$* if it is a countable union of compact subsets of the square; it is a *universal $K_\sigma$ equivalence relation* if moreover every $K_\sigma$ equivalence relation on a Polish space is Borel reducible to it. Rosendal showed that the relation

$$
 x\mathrel{E_{\mathrm{bd}}}y\quad\Longleftrightarrow\quad \sup_{i\ge1}|x_i-y_i|<\infty
 \qquad\Bigl(x,y\in X_{\mathrm{bd}}=\prod_{i\ge1}\{0,\ldots,i\}\Bigr)
$$

of bounded coordinate difference is universal $K_\sigma$ (Theorem 17, Definition 18 and Proposition 19, pp. 1333–1335 of {cite}`Rosendal2005`). His coordinate sets are $\{0,\ldots,i-1\}$. Dropping the one-point first coordinate and reindexing gives the displayed model. The coordinatewise translation $x_i\mapsto x_i-1$ takes the convention in (Definition 4.1 and Theorem 4.2, p. 290 of {cite}`Thomas2008`) to Rosendal's model.

:::{prf:theorem}
:label: thm-qk-universal

With the notation of [](#sec-qk-main-results), there are an integer $d$ and a continuous map $x\mapsto J_x$ from $X_{\mathrm{bd}}=\prod_{i\ge1}\{0,\ldots,i\}$ to $\mathcal G_d$ such that, for all $x,y\in X_{\mathrm{bd}}$,

$$
 \sup_{i\ge1}|x_i-y_i|<\infty\quad\Longleftrightarrow\quad J_x\mathrel{\simeq_{\mathrm{QI}}} J_y .
$$

If $\sup_i|x_i-y_i|<\infty$, there is a bi-Lipschitz bijection $J_x\to J_y$ for the marked word metrics.
:::

Combined with Thomas's theorems, {prf:ref}`thm-qk-universal` implies the following answers.

:::{prf:corollary}
:label: cor-qk-answers

With the notation of [](#sec-qk-main-results), the following hold.

1. Quasi-isometry on $\mathcal G$ is a universal $K_\sigma$ equivalence relation.
2. ${\cong}\mathrel{<_B}{\mathrel{\simeq_{\mathrm{VI}}}}\mathrel{<_B}{\mathrel{\simeq_{\mathrm{QI}}}}$ on $\mathcal G$. In particular, virtual isomorphism is strictly Borel reducible to quasi-isometry.
3. There is no Borel map $\sigma\colon\mathcal G\to\mathcal G$ such that $\sigma(G)\mathrel{\simeq_{\mathrm{QI}}} G$ for all $G$ and $G\mathrel{\simeq_{\mathrm{QI}}} H\Rightarrow\sigma(G)\mathrel{\simeq_{\mathrm{VI}}}\sigma(H)$. A fortiori, no Borel map selects an isomorphism class within each quasi-isometry class.
:::

The following theorem gives the continuous reduction used in {prf:ref}`cor-qk-answers`(2) and describes the family of output groups.

:::{prf:theorem}
:label: thm-qk-vi

With the notation of [](#sec-qk-main-results) and [](#sec-qk-marked), there are an integer $D$ and a continuous map $\mathcal R\colon\mathcal G\to\mathcal G_D$ such that $G\mathrel{\simeq_{\mathrm{VI}}} H\Leftrightarrow\mathcal R(G)\mathrel{\simeq_{\mathrm{QI}}}\mathcal R(H)$ for all finitely generated marked groups $G,H$, including finite ones. More precisely, there are a fixed finitely generated group $L$ and a free subgroup $P\le L$ of rank four such that the groups

$$
 J_m(H)=L*_H\bigl(H\times(\mathbb Z^m*\mathbb Z^m)\bigr)\qquad(H\le P,\ m\ge4)
$$

depend continuously on $H$ in a marking space fixed for each $m$ and satisfy $J_m(H)\mathrel{\simeq_{\mathrm{QI}}} J_m(K)$ if and only if $pHp^{-1}$ and $K$ are commensurable for some $p\in P$.
:::

(sec-qk-prelim)=
## Preliminaries

This section fixes conventions and proves two geometric tools used in [](#sec-qk-universal) and [](#sec-qk-vi-reduction), and in Section 6 of the paper. The first, {prf:ref}`thm-qk-confinement`, confines quasi-isometric embeddings of high-dimensional manifolds into trees of spaces whose edge spaces are coarsely low-dimensional. The coarse separation input develops the method of Mosher, Sageev and Whyte (Proposition 3.7 and Lemma 3.8, pp. 36–37 of {cite}`MosherSageevWhyte2011`) and applies to midpoint fibres that may be disconnected. The orientation of the tree follows the argument of Papasoglu and Whyte for bounded edge spaces (Lemma 3.2 of {cite}`PapasogluWhyte2002`). The domain is an admissible manifold homeomorphic to $\mathbb R^n$, with $n\ge3$. The midpoint fibres are uniformly coarsely equivalent to subsets of finitely many admissible models of dimension at most $n-2$. The second, {prf:ref}`lem-qk-pattern-rigidity`, recovers an isometry of $\mathbb H^3$ from a quasi-isometry that permutes a symmetric pattern of geodesics, combining Schwartz's theorem with a boundary argument.

(sec-qk-marked)=
### Marked groups and Borel reducibility

We use the space $\mathcal G=\bigsqcup_{d\ge1}\mathcal G_d$ of marked groups of [](#sec-qk-main-results). Trivial and repeated entries in a marking are allowed. The trivial group occurs in each $\mathcal G_d$, and every finite group occurs in some $\mathcal G_d$ and in every higher component by padding its marking. A Borel map defined on each $\mathcal G_d$ is Borel on $\mathcal G$, and a map that is continuous on each $\mathcal G_d$ is continuous on $\mathcal G$. Isomorphism, virtual isomorphism and quasi-isometry compare the underlying groups. Thomas works in the space of infinite finitely generated groups with universe $\mathbb N$ (pp. 777–778 of {cite}`Thomas2003BLMS`); to obtain a marking, choose the first generating tuple in a fixed enumeration of finite tuples and take its relation kernel. Conversely, enumerate the elements of an infinite marked quotient by their shortlex-least word representatives and transport the group law to $\mathbb N$. Generation is Borel because each element must be the value of some word in the tuple. The tests for least word representatives and multiplication use membership in the relation kernel. Both maps are thus Borel and preserve the isomorphism type of the underlying group, so they preserve and reflect all three relations. For each relation, adjoining the finite marked groups leaves its Borel degree unchanged. Indeed, finite groups form countably many classes disjoint from the infinite-group locus, and these classes can be absorbed into a sequence of pairwise distinct classes there, for example the classes of the groups $\mathbb Z^n$, $n\ge1$. To do this, send the classes in the sequence and the finite-group classes to distinct representatives in the sequence, and use the identity elsewhere. Thus the Borel degree comparisons apply in both codings. All continuity statements refer to the marked-group topology.

It is often convenient to stabilise markings. Let $A=F(x_1,x_2,\ldots)$ and let $p_d\colon A\to F_d$ kill $x_j$ for $j>d$. Then $N\mapsto p_d^{-1}(N)$ is a homeomorphism of $\mathcal G_d$ onto a closed subset $\mathcal A_d$ of the space of subgroups of $A$, and $\mathcal A=\bigcup_d\mathcal A_d$ is the space of normal subgroups of $A$ that contain all but finitely many of the $x_j$ (Section 2 of {cite}`Thomas2008`). For such $N$ the quotient $A/N$ is the underlying group of the corresponding marked group, and every $N\in\mathcal A$ is infinite.

Two subgroups $U,V$ of a group are *commensurable*, written $U\mathrel{\sim_{\mathrm{com}}} V$, if $U\cap V$ has finite index in both. Two groups are *abstractly commensurable* if they have isomorphic finite-index subgroups. Thomas proved that abstract commensurability is a countable Borel equivalence relation on $\mathcal G$ (proof of Theorem 1.1, p. 903 of {cite}`Thomas2009`). We write $E_1$ for eventual equality on $(2^\mathbb N)^\mathbb N$ and $E_\infty$ for the orbit relation of the shift action of $F_2$ on $2^{F_2}$. By Kechris and Louveau, $E_1$ is not Borel reducible to any countable Borel equivalence relation (Proposition 1.4, p. 220 of {cite}`KechrisLouveau1997`); a Borel equivalence relation is *hypersmooth* if it is an increasing union of smooth Borel equivalence relations, equivalently if it is Borel reducible to $E_1$ (Proposition 1.3, p. 220 of {cite}`KechrisLouveau1997`).

(sec-qk-coarse)=
### Coarse conventions

Word metrics are left invariant and come from finite symmetric generating sets. A map $f\colon X\to Y$ is a *$(\lambda,\epsilon)$ quasi-isometric embedding* if $\lambda^{-1}d(x,x')-\epsilon\le d(f(x),f(x'))\le\lambda d(x,x')+\epsilon$, and a quasi-isometry if moreover its image is $\epsilon$-dense. We write $N_r(S)$ for the closed $r$-neighbourhood of $S$, $S\mathrel{\preccurlyeq_c} T$ if $S\subseteq N_r(T)$ for some $r<\infty$, and $S\mathrel{\sim_c} T$ if $S$ and $T$ have finite Hausdorff distance $d_{\mathrm H}(S,T)$. Subsets and subgroups carry the metric induced from the ambient space; in particular, no word metric is assigned to an infinitely generated subgroup.

:::{prf:lemma}
:label: lem-qk-coarse-index

With the notation of [](#sec-qk-marked) and [](#sec-qk-coarse), for subgroups $U,V$ of a finitely generated group, $U\mathrel{\preccurlyeq_c} V$ if and only if $[U:U\cap V]<\infty$. Consequently $U\mathrel{\sim_c} V$ if and only if $U\mathrel{\sim_{\mathrm{com}}} V$. For every fixed $g$, the sets $gV$ and $gVg^{-1}$ have finite Hausdorff distance.
:::

:::{prf:proof}

If $U\mathrel{\preccurlyeq_c} V$, a bounded neighbourhood of $V$ covers $U$ and lies in finitely many right cosets of $V$. If $u\in U\cap Vb$, then $U\cap Vb=(U\cap V)u$. This gives $[U:U\cap V]<\infty$. Conversely, a finite decomposition into right cosets of $U\cap V$ puts $U$ in a bounded neighbourhood of $V$. Finally, right multiplication by $g^{-1}$ moves every point by $|g|$ and sends $gV$ onto $gVg^{-1}$.
:::

A *coarse equivalence* between metric spaces $S$ and $S'$ consists of maps $\varphi\colon S\to S'$ and $\psi\colon S'\to S$ and nondecreasing functions $\rho_-,\rho_+\colon[0,\infty)\to[0,\infty)$ with $\rho_-(t)\to\infty$, such that both maps satisfy $\rho_-(d(u,v))\le d(\varphi u,\varphi v)\le\rho_+(d(u,v))$ (and likewise for $\psi$), and such that $\psi\varphi$ and $\varphi\psi$ move points by at most a constant $C$. The triple $(\rho_-,\rho_+,C)$ is the *control data*. A quasi-isometry has linear control data. A *coarse embedding* of $S$ into $S'$ is a map satisfying the two inequalities above.

(sec-qk-nonseparation)=
### Coarse nonseparation

We call a metric space *admissible* if it is CAT(0) and has a locally finite triangulation invariant under a cocompact group of isometries. The spaces $\mathbb H^3\times\mathbb R^k$ for $k\ge0$, the spaces $\mathbb R^k$, and the regular Cayley trees used below are admissible. The dimension is that of the triangulation. These spaces are proper. Indeed, local compactness and cocompactness give a uniform radius of relatively compact balls, hence completeness, and the locally compact length-space version of Hopf–Rinow gives properness. Cocompactness and local finiteness then give a uniform bound on simplex diameters and, for each radius, on the number of simplices that meet a ball of that radius.

A vertex map that sends adjacent vertices within distance $\rho$ of one another extends continuously over the complex. Inductively extend over each simplex by coning the map on its boundary to the image of one of its vertices. Geodesics in the target vary continuously with their endpoints, and the image of each simplex lies in the closed convex hull of its vertex images. In particular it lies in the ball of radius $\rho$ about any one of those images.

:::{prf:lemma}
:label: lem-qk-nonseparation

With the notation of [](#sec-qk-coarse) and [](#sec-qk-nonseparation), let $Y$ be an admissible manifold homeomorphic to $\mathbb R^n$, with $n\ge3$, and let $Z$ be an admissible space of dimension at most $n-2$. Suppose $S\subseteq Y$ is coarsely equivalent to a subset of $Z$ with control data $c$. For every $r\ge0$ there is $R\ge r$, depending only on $r$, $c$, $Y$ and $Z$, such that $Y\setminus N_R(S)$ lies in a single path component of $Y\setminus N_r(S)$; this component contains points arbitrarily far from $S$. Moreover, there is no coarse embedding of $Y$ into an admissible space of dimension less than $n$.
:::

:::{prf:proof}

For the construction below let $S\subseteq Y$ be nonempty and coarsely equivalent to a subset of an admissible space $Z$ of any dimension. Let $K_s$ be the subcomplex formed by the closed simplices meeting $N_s(S)$ and their faces. If $\delta$ bounds the simplex diameters, then $N_s(S)\subseteq K_s\subseteq N_{s+\delta}(S)$. Use the coarse maps $\varphi\colon S\to Z$ and $\psi\colon\varphi(S)\to S$. At every vertex of $K_s$, choose a point of $S$ within $s+\delta+1$ and apply $\varphi$. Images of adjacent vertices are at distance at most $\rho_+(2s+3\delta+2)$. The simplicial extension described above gives a continuous map $\alpha\colon K_s\to Z$ with image in a controlled neighbourhood of $\varphi(S)$. The lower control $\rho_-$ bounds the distance between points with images in a bounded set, so $\alpha$ is proper. Let $L\subseteq Z$ be the subcomplex formed by the simplices meeting that neighbourhood and their faces. At its vertices, choose nearby points of $\varphi(S)$ and apply $\psi$. This gives a proper continuous map $\beta\colon L\to Y$ with image in a controlled neighbourhood of $S$. The composite $\beta\alpha$ moves each point of $K_s$ by a uniformly bounded amount. The geodesic homotopy to the inclusion is proper and has image in $K_{s'}$ for a controlled $s'\ge s$.

Proper maps and proper homotopies extend to the one-point compactifications. The finite subcomplexes in an exhaustion of $L$, together with the compactification point, form a countable closed cover of the compact metrizable space $L^+$. The countable closed sum theorem for covering dimension (Theorem 3.1.8, p. 212 of {cite}`Engelking1978`) gives $\dim L^+\le\dim L$, so $L^+$ has no Čech cohomology in higher degrees. In particular, there is no coarse embedding of $Y$ into an admissible space of dimension less than $n$. Indeed, a coarse embedding is a coarse equivalence onto its image. Applying the construction with $S=Y$, and hence $K_s=K_{s'}=Y$, would factor the identity on $Y^+=S^n$ up to homotopy through the compactification of a complex of dimension less than $n$. This contradicts $\check H^n(S^n;\mathbb Z)\cong\mathbb Z$.

Under the dimension bound $\dim Z\le n-2$ the same factorisation makes the restriction $\check H^{n-1}(K_{s'}^+;\mathbb Z)\to\check H^{n-1}(K_s^+;\mathbb Z)$ zero. Also, $S$ cannot be coarsely dense in $Y$, for otherwise $Y$ would coarsely embed in $Z$ by choosing a nearby point of $S$ first. Hence $K_s^+$ and $K_{s'}^+$ are proper subsets of $S^n$. Alexander duality for compact subsets of $S^n$, in the Čech form of (Theorem 3.44 and the discussion on pp. 254–257 of {cite}`Hatcher2002`), gives the zero map

$$
 \widetilde H_0(Y\setminus K_{s'};\mathbb Z)\longrightarrow
 \widetilde H_0(Y\setminus K_s;\mathbb Z).
$$

Thus $Y\setminus K_{s'}$ lies in one path component of $Y\setminus K_s$. Taking $s=r$ and $R=s'+\delta$ gives the component in $Y\setminus N_r(S)$ containing $Y\setminus N_R(S)$. Its points have unbounded distance from $S$ because $S$ is not coarsely dense. If $S=\varnothing$, take $R=r$ and the component to be $Y$.
:::

(sec-qk-trees-of-spaces)=
### Trees of spaces and confinement

The graphs that model our groups have the following structure. A *tree of spaces* is a connected metric graph $X$ whose edges have length one, together with a simplicial tree $T$ and a $1$-Lipschitz map $p\colon X\to T$ that maps vertices to vertices and maps each edge of $X$ either to a vertex or isometrically onto an edge. For a vertex $v$ of $T$, the *vertex subset* $X_v$ is the set of vertices of $X$ over $v$, with the metric induced from $X$; it need not be connected. For an edge $e$ of $T$ with midpoint $m_e$, the *midpoint fibre* is $E_e=p^{-1}(m_e)$. Its complement is the disjoint union of the two open sets $p^{-1}(T_\pm)$, where $T_\pm$ are the components of $T\setminus\{m_e\}$, and every path from one of these *sides* to the other meets $E_e$.

:::{prf:lemma} Cut observation
:label: lem-qk-cut

With the notation of [](#sec-qk-trees-of-spaces), let $u\ne w$ be vertices of $T$. If a subset $S\subseteq X$ lies within distance $r$ of both $X_u$ and $X_w$, then $S$ lies within distance $r$ of the midpoint fibre of every edge on the geodesic from $u$ to $w$.
:::

:::{prf:proof}

Fix $s\in S$ and $\eta>0$. There are paths of length less than $r+\eta$ from $s$ to $X_u$ and to $X_w$. As $u,w$ lie on opposite sides of $m_e$ for every $e$ on $[u,w]$, at least one path meets $E_e$. Thus $d(s,E_e)\le r$ by taking the infimum over $\eta>0$.
:::

:::{prf:theorem} Confinement
:label: thm-qk-confinement

With the notation of [](#sec-qk-coarse)–[](#sec-qk-trees-of-spaces), let $X$ be a tree of spaces, and suppose that every midpoint fibre, with its induced metric, is coarsely equivalent to a subset of one of finitely many admissible spaces $Z_1,\ldots,Z_k$, with control data independent of the fibre. Let $Y$ be an admissible manifold homeomorphic to $\mathbb R^n$ with $n\ge3$ and $n\ge\max_j\dim Z_j+2$. For all $\lambda,\epsilon$ there is $D$, depending only on $\lambda,\epsilon$, $Y$, the spaces $Z_j$ and the control data, such that every $(\lambda,\epsilon)$ quasi-isometric embedding $F\colon Y\to X$ satisfies $F(Y)\subseteq N_D(X_v)$ for a vertex $v$ of $T$. The vertex $v$ is unique: $F(Y)$ is not contained in a finite neighbourhood of $X_w$ for any $w\ne v$.
:::

:::{prf:proof}

The image $p(X)$ is a subtree since $X$ is connected and each edge maps to a vertex or onto an edge. Restrict to that subtree, so every edge has a nonempty midpoint fibre. Put $\kappa=\lambda+\epsilon$. For each midpoint fibre $E$, let

$$
 S_E=\{y\in Y:d(F(y),E)\le\kappa+1\}.
$$

If $S_E$ is nonempty, choose for every $y\in S_E$ a point of $E$ within $\kappa+2$ of $F(y)$. This is a coarse embedding of $S_E$ into $E$. Composing with a coarse map from $E$ to its model gives a coarse equivalence of $S_E$ with a subset of some $Z_j$, with uniform control data. Let $R$ be the bound from {prf:ref}`lem-qk-nonseparation` at $r=1$, chosen uniformly over the fibres with $S_E\ne\varnothing$ and over the finite set of models. Take $R=1$ if every $S_E$ is empty.

For a path in $Y\setminus N_1(S_E)$, take finitely many consecutive samples at distance at most one, including the endpoints. Consecutive images can be joined by paths of length less than $\kappa+1$, so these paths avoid $E$. Thus the image of each component of this complement lies on one side of $E$. If $S_E$ is empty, the same path argument applies to all of $Y$. Otherwise {prf:ref}`lem-qk-nonseparation` puts $Y\setminus N_R(S_E)$ in one such component. The image of every point of $N_R(S_E)$ lies within $\Delta=\lambda(R+1)+\epsilon+\kappa+2$ of $E$. In both cases call the distinguished side the *deep side*. All image points outside it lie within $\Delta$ of $E$. The deep side has image points arbitrarily far from $E$, because any finite neighbourhood of $E$ coarsely embeds into $Z_j$ and {prf:ref}`lem-qk-nonseparation` excludes a coarse embedding of $Y$ into that model.

Orient each edge $e$ toward its deep side. If two edges $e_1,e_2$ pointed away from one vertex, an image point on the deep side of $e_1$ at distance greater than $\Delta$ from $E_{e_1}$ would lie within $\Delta$ of $E_{e_2}$. Every path to $E_{e_2}$ would then cross $E_{e_1}$, which is impossible. There is also no infinite ray of edges all pointing along it. A fixed image point lies on the shallow side of all sufficiently late edges of such a ray, while its distances to their fibres tend to infinity because $p$ is $1$-Lipschitz. Following arrows from any vertex therefore ends at a sink $v$. Two sinks would give a vertex with two outgoing edges on the path between them, so $v$ is unique and every edge points toward it.

If an image point projects to $v$ or to the segment from $v$ to the midpoint of an incident edge, it is within distance one of $X_v$. Otherwise take the last edge on the tree path from its projection to $v$. The point lies on the shallow side of that midpoint fibre and is therefore within $\Delta$ of it. Every point of the fibre is within distance one of $X_v$. This gives $D=\Delta+1$. If the image also lay within a finite distance of some $X_w$ for $w\ne v$, {prf:ref}`lem-qk-cut` would put it in a finite neighbourhood of a midpoint fibre, which has already been excluded.
:::

(sec-qk-patterns)=
### Pattern rigidity

Let $\Gamma_0<\operatorname{Isom}(\mathbb H^3)$ be a torsion-free uniform lattice, $c\in\Gamma_0$ a nontrivial element, $\ell$ its axis and $C=\operatorname{Stab}_{\Gamma_0}(\ell)$, which is infinite cyclic. The *pattern* of $\ell$ is $\mathcal J=\{g\ell:g\in\Gamma_0\}$, and $Q=\operatorname{Isom}(\mathbb H^3,\mathcal J)$ is its setwise stabiliser. Fix $o\in\ell$ and identify $\Gamma_0$ with the orbit $\Gamma_0o$; by the Švarc–Milnor lemma this is a quasi-isometry for any word metric.

:::{prf:lemma}
:label: lem-qk-pattern-group

With the notation of [](#sec-qk-patterns), the group $Q$ is discrete and contains $\Gamma_0$ with finite index. The map $gC\mapsto g\ell$ is a bijection from left cosets of $C$ onto $\mathcal J$, and $d_{\mathrm H}(gC\cdot o,g\ell)$ is bounded independently of $g$.
:::

:::{prf:proof}

The pattern is locally finite: a compact segment of $\ell$ is a fundamental domain for $C$, and only finitely many translates of it meet a given compact set. Hence $Q$ is closed, and its identity component preserves every axis and fixes both endpoints of each. The endpoints of axes in $\mathcal J$ form a $\Gamma_0$-invariant subset of the sphere at infinity, which is dense because $\Gamma_0$ acts minimally on the sphere. An isometry fixing a dense set of boundary points is the identity, so the identity component is trivial and $Q$ is discrete. A discrete group containing a uniform lattice contains it with finite index. The bijection follows from $C=\operatorname{Stab}_{\Gamma_0}(\ell)$, and the Hausdorff bound from the cocompactness of $C$ on $\ell$.
:::

:::{prf:lemma}
:label: lem-qk-pattern-rigidity

With the notation of [](#sec-qk-patterns), let $f_0\colon\Gamma_0\to\Gamma_0$ be a quasi-isometry. Suppose there are $M<\infty$ and a bijection $\theta$ of $\Gamma_0/C$ with $d_{\mathrm H}(f_0(gC),\theta(gC))\le M$ for all $g\in\Gamma_0$, the Hausdorff distance being taken in a word metric. Then there is $q\in Q$ such that $\sup_{g\in\Gamma_0}d(f_0(g)o,q\,go)<\infty$ and $q(g\ell)$ is the axis corresponding to $\theta(gC)$ for every $g$.
:::

:::{prf:proof}

Extend the orbit map of $f_0$ to a quasi-isometry $F\colon\mathbb H^3\to\mathbb H^3$ by bounded-distance choices from the orbit net, and let $\bar\theta$ be the bijection of $\mathcal J$ induced by $\theta$ through {prf:ref}`lem-qk-pattern-group`. Then $d_{\mathrm H}(F(\ell_1),\bar\theta(\ell_1))\le M'$ for all $\ell_1\in\mathcal J$ and a fixed $M'$. The pattern is symmetric in the sense of Schwartz (p. 177 of {cite}`Schwartz1997`): by {prf:ref}`lem-qk-pattern-group` its symmetry group is a cocompact lattice, each axis stabiliser contains a conjugate of $C$ and acts cocompactly on its axis, and $\Gamma_0$ acts transitively on $\mathcal J$. It has bounded geometry, since the orbit $\Gamma_0o$ lies in its union and is coarsely dense. If $F$ has constants $(\lambda,\epsilon)$, the infimal distances $\delta$ between axes satisfy

$$
 \delta(\bar\theta\ell_1,\bar\theta\ell_2)\le\lambda\delta(\ell_1,\ell_2)+\epsilon+2M',
 \qquad
 \delta(\ell_1,\ell_2)\le\lambda\bigl(\delta(\bar\theta\ell_1,\bar\theta\ell_2)+\epsilon+2M'\bigr),
$$

so $\bar\theta$ is uniformly proper in the sense of (Section 1.1, pp. 177–178 of {cite}`Schwartz1997`). By (Theorem 1.1, p. 178 of {cite}`Schwartz1997`), $\bar\theta$ is induced by an isometry $q$, which preserves $\mathcal J$ and so lies in $Q$.

It remains to show that $F$ is a bounded distance from $q$. The quasi-isometry $q^{-1}F$ moves each axis of $\mathcal J$ within bounded Hausdorff distance of itself, so its boundary homeomorphism $h$ preserves each unordered pair of endpoints of an axis. Let $\gamma\in\Gamma_0$ be nontrivial with attracting and repelling fixed points $\gamma^\pm$, and choose an axis $\ell_1\in\mathcal J$ with both endpoints different from $\gamma^-$. Both endpoints of $\gamma^k\ell_1\in\mathcal J$ converge to $\gamma^+$, and $h$ preserves their endpoint pairs, so $h(\gamma^+)=\gamma^+$ by continuity. Attracting fixed points of elements of $\Gamma_0$ are dense in the sphere, hence $h$ is the identity. For every $u\in\mathbb H^3$ choose two perpendicular geodesics through $u$. Their images under $q^{-1}F$ are uniform quasigeodesics with the same endpoints, so by quasigeodesic stability $q^{-1}F(u)$ lies within a constant $M''$ of both geodesics, depending only on $(\lambda,\epsilon)$. If $u'$ is the projection of $q^{-1}F(u)$ to the first geodesic, perpendicularity gives $d(u',u)\le 2M''$, so $d(q^{-1}F(u),u)\le3M''$.
:::

(sec-qk-characters)=
## Characters of a small cancellation relation module

This section contains the algebraic and metric input of the universality reduction. We fix an infinite small cancellation presentation of a quotient of $F(a,b)$ whose relators fall into two sequences. Each parameter $x\in X_{\mathrm{bd}}$ determines a conjugation-invariant character of the relation subgroup with prescribed periods on the relators. Bounded changes of $x$ produce characters whose difference is Lipschitz ({prf:ref}`lem-qk-character-extension`), which is what makes the forward direction of {prf:ref}`thm-qk-universal` possible. Conversely, the periods can be read off from any coarse Lipschitz map that respects the graphs of the characters ({prf:ref}`lem-qk-period-detection`); this is the final step of the reverse direction.

(sec-qk-presentation)=
### The presentation

We use disjoint sets of $b$-run lengths to put the data relators and the calibration relators in a single small cancellation presentation. A common subword containing a complete run between two occurrences of $a$ then determines its position.

Let $F=F(a,b)$ with its standard word metric, and for $j\ge1$ put

$$
 w_j=\prod_{l=1}^{100}a\,b^{100j+l},\qquad r_i=w_{2i-1},\qquad s_i=w_{2i}\quad(i\ge1),
$$

the product being taken in increasing order of $l$. Let $N\lhd F$ be the normal closure of $\{r_i,s_i:i\ge1\}$ and write $L_u=|u|_F$ for the length of a relator $u$; thus $L_{w_j}=10000j+5150$.

:::{prf:lemma}
:label: lem-qk-presentation

With the notation of [](#sec-qk-main-results) and [](#sec-qk-presentation), the symmetrised closure of $\{w_j:j\ge1\}$ satisfies $C'(1/12)$. No $w_j$ is a proper power, and no two distinct $w_j$ are conjugate or inverse-conjugate in $F$.
:::

:::{prf:proof}

The words $w_j$ are positive, and the $b$-runs of $w_j$ have the pairwise distinct lengths $100j+1,\ldots,100j+100$; runs of different relators have different lengths. A common subword of two cyclic permutations of relators or their inverses lies in two positive or in two negative words. If it contains two occurrences of $a^{\pm1}$, it contains a complete $b$-run between them, whose length determines the relator and the position; the two cyclic permutations then coincide. Hence a piece contains at most one occurrence of $a^{\pm1}$ and has length at most $2(100j+100)+1<L_{w_j}/12$ in $w_j$. The distinct run lengths also show that $w_j$ is not a proper power and that distinct relators are not cyclic permutations of one another or of their inverses.
:::

We use two standard consequences of {prf:ref}`lem-qk-presentation`. Greendlinger's lemma gives an ordinary subword of a cyclic permutation of some $w_j^{\pm1}$ of length greater than $(1-3/12)L_{w_j}$ in every nontrivial freely reduced word of $N$ (Chapter V, Theorem 4.4, p. 249 of {cite}`LyndonSchupp2001`). The presentation complex is also aspherical. The original relator list is concise, since no two distinct defining relators are conjugate up to inversion, and none is a proper power. Its $C'(1/12)$ condition implies $C(6)$. Under these hypotheses the classical presentation is a graphical $C(6)$ presentation with the same presentation complex, and Gruber's theorem gives asphericity for the whole complex, including an infinite relator list (§1.1, p. 2053, and Theorem 2.18 with the preceding paragraph, p. 2063 of {cite}`Gruber2015`). The classical diagrammatic argument is due to Ol'shanskii (Theorem 13.3, p. 147 of {cite}`Olshanskii1991`). The relation between combinatorial asphericity and asphericity of the presentation complex is given in (Propositions 1.3 and 1.5, pp. 6–7 of {cite}`ChiswellCollinsHuebschmann1981`).

:::{prf:lemma}
:label: lem-qk-relation-module

With the notation of [](#sec-qk-main-results) and [](#sec-qk-presentation), the abelian group $N/[F,N]$ is free on the images of the relators $r_i,s_i$. Consequently, for every $x\in X_{\mathrm{bd}}$ there is a unique homomorphism $\phi_x\colon N\to\mathbb Z$, invariant under conjugation by $F$, such that

$$
 \phi_x(r_i)=L_{r_i}x_i,\qquad\phi_x(s_i)=L_{s_i}\,i\qquad(i\ge1).
$$ (eq-qk-central-characters)

For each fixed $n\in N$, the value $\phi_x(n)$ depends on only finitely many coordinates of $x$.
:::

:::{prf:proof}

Let $\widetilde X$ be the universal cover of the presentation complex and $Y$ its $1$-skeleton, the Cayley graph of $G=F/N$; thus $\pi_1(Y)=N$ and $H_1(Y)=N/[N,N]$. Since $\widetilde X$ is contractible and two-dimensional, the cellular boundary map identifies the free abelian group on the $2$-cells of $\widetilde X$ with the cycle group $Z_1(Y)=H_1(Y)$. The $2$-cells over a relator $w$ form one free $G$-orbit, and the identification is $G$-equivariant when $G$ acts on $N/[N,N]$ by conjugation; it sends the cell over $w$ at the identity to the class of $w$. Hence $N/[N,N]$ is a free $\mathbb Z G$-module on the relators, and taking coinvariants identifies $N/[F,N]$ with the free abelian group on the relators. The last assertion holds because $n$ is a finite product of conjugates of relators.
:::

(sec-qk-lipschitz-extension)=
### Lipschitz extension of a bounded change

The forward direction of {prf:ref}`thm-qk-universal` needs an explicit bi-Lipschitz map from $J_x$ to $J_y$ when $x\mathrel{E_{\mathrm{bd}}}y$. Its source is the following observation: the difference of the two characters, although it is defined only on $N$ and is unbounded there, grows at most linearly in word length and extends to a Lipschitz function on $F$ with the right covariance.

:::{prf:lemma}
:label: lem-qk-character-extension

With the notation of [](#sec-qk-main-results) and [](#sec-qk-presentation), suppose $\Delta=\sup_i|x_i-y_i|<\infty$ and put $\delta=\phi_x-\phi_y$. Then $|\delta(n)|\le2\Delta|n|_F$ for all $n\in N$, and $\delta$ extends to a Lipschitz function $\beta\colon F\to\mathbb Z$ with $\beta(1)=0$ and

$$
 \beta(gn)=\beta(g)+\delta(n)\qquad(g\in F,\ n\in N).
$$ (eq-qk-character-covariance)
:::

:::{prf:proof}

Let $n\in N$ be represented by a nonempty freely reduced word. By Greendlinger's lemma it contains a subword $v$ of a cyclic permutation $u=vt$ of some $w_j^{\pm1}$ with $|v|>\frac34L_{w_j}$. Writing the word as $v_1vv_2$, we have $n=(v_1uv_1^{-1})(v_1t^{-1}v_2)$, and the second factor is represented by a word of length less than $|n|_F-\frac12L_{w_j}$. Iterating expresses $n$ as a product of conjugates of relators and their inverses whose lengths sum to less than $2|n|_F$. By conjugation invariance and {eq}`eq-qk-central-characters`, $|\delta(u)|\le\Delta L_u$ for every relator $u$, which gives the first assertion.

Choose an integer $\Lambda\ge\max(1,2\Delta)$ and define

$$
 \beta(g)=\min_{n\in N}\bigl(\delta(n)+\Lambda\,d_F(g,n)\bigr).
$$

Each term is an integer and is at least $-2\Delta|n|_F+\Lambda(|n|_F-|g|_F)\ge-\Lambda|g|_F$, so the minimum exists. The function $\beta$ is $\Lambda$-Lipschitz. For $n_0\in N$ the term at $n=n_0$ is $\delta(n_0)$, while $\delta(n)+\Lambda d_F(n_0,n)\ge\delta(n_0)-2\Delta|n_0^{-1}n|_F+\Lambda|n_0^{-1}n|_F\ge\delta(n_0)$; thus $\beta$ restricts to $\delta$ on $N$. Substituting $n=n_0n'$ and using left invariance gives $\beta(n_0g)=\delta(n_0)+\beta(g)$. Finally $gn=(gng^{-1})g$ and conjugation invariance of $\delta$ give {eq}`eq-qk-character-covariance`.
:::

(sec-qk-periods)=
### Periods in a product with a lattice

Fix a finitely generated group $\Gamma$ and a split epimorphism $\pi\colon\Gamma\to F$ with section $\sigma\colon F\to\Gamma$. Put $\widetilde N=\pi^{-1}(N)$, which is normal in $\Gamma$, and $\psi_x=\phi_x\circ\pi|_{\widetilde N}$, which is invariant under conjugation by $\Gamma$. Let $V=\Gamma\times\mathbb Z^5$ with the sum of a word metric on $\Gamma$ and the standard word metric on $\mathbb Z^5$, let $e_1$ be the first standard basis vector, and define

$$
 M_x=\{(p,-\psi_x(p)e_1):p\in\widetilde N\}\le V .
$$ (eq-qk-period-subgroup)

This is a subgroup, as the graph of a homomorphism. It is normal in $V$, since conjugation by $(g,z)$ sends $(p,-\psi_x(p)e_1)$ to $(gpg^{-1},-\psi_x(gpg^{-1})e_1)$. For each fixed element of $V$, membership in $M_x$ is a clopen condition on $x$ by {prf:ref}`lem-qk-relation-module`.

:::{prf:proposition}
:label: prop-qk-period-cosets

With the notation of [](#sec-qk-presentation) and [](#sec-qk-periods), if $\sup_i|x_i-y_i|<\infty$, there is a bi-Lipschitz bijection $B\colon V\to V$ such that $B(vM_x)=B(v)M_y$ for every $v\in V$ and $B(v(c^k,w))=B(v)(c^k,w)$ for all $v\in V$, $c\in\ker\pi$, $k\in\mathbb Z$ and $w\in\mathbb Z^5$. In particular $B$ maps each left coset of $\langle c\rangle\times\mathbb Z^5$, for $c\in\ker\pi$, onto itself.
:::

:::{prf:proof}

With $\beta$ from {prf:ref}`lem-qk-character-extension`, put $B(g,z)=(g,z+\beta(\pi g)e_1)$. Since $\pi$ and $\beta$ are Lipschitz, $B$ and its inverse $(g,z)\mapsto(g,z-\beta(\pi g)e_1)$ are Lipschitz. For $p\in\widetilde N$, {eq}`eq-qk-character-covariance` gives

$$
 B\bigl((g,z)(p,-\psi_x(p)e_1)\bigr)=\bigl(gp,\,z-\psi_x(p)e_1+\beta(\pi g)e_1+\delta(\pi p)e_1\bigr)=B(g,z)(p,-\psi_y(p)e_1),
$$

because $\delta(\pi p)=\psi_x(p)-\psi_y(p)$. As $p$ ranges over $\widetilde N$, this gives $B(vM_x)=B(v)M_y$. If $c\in\ker\pi$, then $\beta(\pi(gc^k))=\beta(\pi g)$, which gives the second identity.
:::

:::{prf:lemma} Period detection
:label: lem-qk-period-detection

With the notation of [](#sec-qk-presentation) and [](#sec-qk-periods), let $f\colon V\to V$ be coarse Lipschitz. Suppose that there is a constant $C$ such that $d_\Gamma(\operatorname{pr}_\Gamma f(g,z),g)\le C$ for all $(g,z)\in V$, and that $f(M_x)$ lies in a finite neighbourhood of a left coset of $M_y$. Then $\sup_i|x_i-y_i|<\infty$.
:::

:::{prf:proof}

Let $(h,z_0)M_y$ be the coset and let $T(k)$ denote the first coordinate of the $\mathbb Z^5$-component of $f(1,ke_1)$; the function $T\colon\mathbb Z\to\mathbb Z$ is coarse Lipschitz. For $g\in\widetilde N$ choose $p_g\in\widetilde N$ such that $f(g,-\psi_x(g)e_1)$ lies within a fixed distance of $(hp_g,z_0-\psi_y(p_g)e_1)$. The hypothesis on horizontal projections puts $b_g=g^{-1}hp_g$ in a fixed finite ball of $\Gamma$. Since $\widetilde N$ is normal, $h^{-1}b_g=(h^{-1}g^{-1}h)p_g\in\widetilde N$, so $p_g=(h^{-1}gh)(h^{-1}b_g)$ and $\psi_y(p_g)=\psi_y(g)+\psi_y(h^{-1}b_g)$, where the last term takes finitely many values. The points $(g,-\psi_x(g)e_1)$ and $(1,-\psi_x(g)e_1)$ are at distance $|g|_\Gamma$. Hence there are constants $A_0,B_0$ such that

$$
 \bigl|T(-\psi_x(g))+\psi_y(g)\bigr|\le A_0|g|_\Gamma+B_0\qquad(g\in\widetilde N).
$$ (eq-qk-period-test)

Let $C_0$ satisfy $|\sigma(u)|_\Gamma\le C_0|u|_F$ for $u\in F$. For $g=\sigma(s_i)^m$, {eq}`eq-qk-central-characters` gives $\psi_x(g)=\psi_y(g)=mL_{s_i}i$, so

$$
 |T(-mL_{s_i}i)+mL_{s_i}i|\le A_0C_0|m|L_{s_i}+B_0\qquad(m\in\mathbb Z).
$$

Every integer $k$ lies within $L_{s_i}i$ of an integer of the form $-mL_{s_i}i$, and $T$ is coarse Lipschitz, so $\limsup_{|k|\to\infty}|T(k)-k|/|k|\le A_0C_0/i$. Since $i$ is arbitrary, $T(k)=k+o(|k|)$. Now fix $i$ and take $g=\sigma(r_i)^m$ with $m>0$ in {eq}`eq-qk-period-test`:

$$
 |T(-mL_{r_i}x_i)+mL_{r_i}y_i|\le A_0C_0mL_{r_i}+B_0 .
$$

If $x_i>0$, substitute $T(-mL_{r_i}x_i)=-mL_{r_i}x_i+o(m)$; if $x_i=0$, the first term is $T(0)$. Dividing by $mL_{r_i}$ and letting $m\to\infty$ gives $|x_i-y_i|\le A_0C_0$ in both cases. The bound does not depend on $i$.
:::

The relators $s_i$ thus serve as a calibration: their periods are the same for all parameters and grow faster than their lengths, so they force the vertical coordinate of $f$ to be asymptotically the identity, after which the periods along the relators $r_i$ can be compared.

(sec-qk-universal)=
## Universality of quasi-isometry

We now construct the groups $J_x$ of {prf:ref}`thm-qk-universal`. After choosing a hyperbolic lattice with two transverse patterns of marker geodesics ({prf:ref}`lem-qk-lattice`), we define $J_x$ as the fundamental group of a star of groups and record its algebraic structure and the continuity of $x\mapsto J_x$. The forward direction of {prf:ref}`thm-qk-universal` is then a direct consequence of {prf:ref}`prop-qk-period-cosets`. For the reverse direction we pass to a tree-of-spaces model, identify the vertex spaces by {prf:ref}`thm-qk-confinement`, and recover the horizontal coordinate with the marker patterns, so that {prf:ref}`lem-qk-period-detection` applies.

(sec-qk-lattice)=
### A lattice with two marker patterns

The central vertex group of $J_x$ is built from a hyperbolic lattice. A surjection onto $F(a,b)$ lets us pull back the characters of [](#sec-qk-characters). In its kernel we choose two elements whose axes give distinct orbit patterns and whose common pattern stabiliser is the original lattice. The two patterns will determine the horizontal part of a quasi-isometry up to bounded distance from a left translation.

:::{prf:lemma}
:label: lem-qk-lattice

With the notation of [](#sec-qk-patterns), there are a torsion-free uniform lattice $\Gamma<\operatorname{Isom}^+(\mathbb H^3)$, a split epimorphism $\pi\colon\Gamma\to F(a,b)$, and elements $c_1,c_2\in\ker\pi$ with axes $\ell_1,\ell_2$ and $C_i=\langle c_i\rangle=\operatorname{Stab}_\Gamma(\ell_i)$, such that the following hold.

1. No nonzero power of $c_1$ is conjugate in $\Gamma$ to a power of $c_2$.
2. The group $Q=\operatorname{Isom}(\mathbb H^3,\Gamma\ell_1)$ is discrete and contains $\Gamma$ with finite index.
3. Every element of $Q$ that preserves $\Gamma\ell_2$ belongs to $\Gamma$.
:::

:::{prf:proof}

By Agol's theorem, the fundamental group of a closed hyperbolic three-manifold is large (Theorem 9.2, p. 1065 of {cite}`Agol2013`), so some finite-index subgroup $\Gamma$ of a torsion-free uniform lattice in $\operatorname{Isom}^+(\mathbb H^3)$ maps onto $F(a,b)$; lifting the two generators gives a section. The kernel $\ker\pi$ is nontrivial, since $\Gamma$ has cohomological dimension three; as an infinite normal subgroup of $\Gamma$ it has the whole sphere as limit set. Choose a nontrivial $c_1\in\ker\pi$ generating its maximal cyclic subgroup; its root lies in $\ker\pi$ because $F(a,b)$ is torsion-free, and $\operatorname{Stab}_\Gamma(\ell_1)=C_1$ because $\Gamma$ is torsion-free. {prf:ref}`lem-qk-pattern-group` gives (2).

The group $Q$ is a cocompact lattice, hence hyperbolic, and acts acylindrically on its Cayley graph. We claim that $\ker\pi$ is a suitable subgroup of $Q$ in the sense of Hull (Definition 1.4 of {cite}`Hull2016`). It is non-elementary. If it normalised a finite subgroup $K\le Q$, a finite-index subgroup of $\ker\pi$ would centralise $K$; that subgroup still has the whole sphere as limit set, so its attracting fixed points are dense and are fixed by every element of $K$, forcing $K=1$. By (Corollary 5.7, p. 1105 of {cite}`Hull2016`) there are two noncommensurable loxodromic elements $h\in\ker\pi$ with maximal elementary subgroup $E_Q(h)=\langle h\rangle$. At most one of them is commensurable with $c_1$ in $Q$. Choose $c_2$ among them with no nonzero power conjugate in $Q$ to a power of $c_1$. This gives (1), and $\operatorname{Stab}_\Gamma(\ell_2)=E_Q(c_2)\cap\Gamma=C_2$. If $q\in Q$ preserves $\Gamma\ell_2$, then $q\ell_2=\gamma\ell_2$ for some $\gamma\in\Gamma$, and $\gamma^{-1}q$ preserves the endpoint pair of $c_2$, so $\gamma^{-1}q\in E_Q(c_2)=C_2\le\Gamma$. This proves (3).
:::

From now on we fix these data. We choose a finite symmetric generating set of $\Gamma$ containing $c_1^{\pm1},c_2^{\pm1}$, and we fix the presentation of [](#sec-qk-characters) in $F=F(a,b)$, the subgroup $\widetilde N=\pi^{-1}(N)$ and the subgroups $M_x\le V=\Gamma\times\mathbb Z^5$ of {eq}`eq-qk-period-subgroup`.

(sec-qk-groups-jx)=
### The groups $J_x$

Put $A_1=C_1\times\mathbb Z^5$, $A_2=C_2\times\mathbb Z^5$ and $A_3=A_3^x=M_x$, all subgroups of $V$. Let $t_1=20$, $t_2=40$, $t_3=60$, and $D_j=\mathbb Z^{t_j}$. The group $J_x$ is the fundamental group of the star of groups with central vertex group $V$, three peripheral vertex groups $P_j=A_j\times D_j$, and edge groups $A_j$, included in $V$ as given and in $P_j$ as the first factor:

$$
 J_x=V*_{A_1}(A_1\times D_1)*_{A_2}(A_2\times D_2)*_{A_3}(A_3\times D_3).
$$

It is generated by the fixed generators of $V$ together with the standard bases of $D_1,D_2,D_3$; this is the marking of $J_x$, and its length $d$ does not depend on $x$. The subgroup $M_x$ lies in $\Gamma\times\mathbb Z e_1$ and maps onto $N$ by projection to $\Gamma$ followed by $\pi$. Since $N/[F,N]$ has infinite rank by {prf:ref}`lem-qk-relation-module`, every $M_x$ is infinitely generated.

:::{prf:lemma}
:label: lem-qk-Jx-structure

With the notation of [](#sec-qk-periods)–[](#sec-qk-groups-jx), the following hold.

1. There is a retraction $R_x\colon J_x\to V$ that is the identity on $V$ and kills $D_1,D_2,D_3$. For each $j$ there is a homomorphism $J_x\to D_j$ that is the identity on $D_j$ and kills $V$ and the other two $D_k$.
2. The kernel $K_x$ of $R_x$ is the free product of the groups $D_{j,uA_j}=uD_ju^{-1}$ over $j\in\{1,2,3\}$ and $uA_j\in V/A_j$, each with the basis transported from $D_j$, and $J_x=K_x\rtimes V$, where $V$ permutes the factors by left translation of the indices.
3. The map $x\mapsto J_x$ is continuous from $X_{\mathrm{bd}}$ to $\mathcal G_d$.
:::

:::{prf:proof}

(1) The maps are compatible with the edge inclusions. (2) The conjugate $uD_ju^{-1}$ depends only on $uA_j$ because $A_j$ centralises $D_j$, and these conjugates generate $K_x$. The universal property of the free product defines a homomorphism from the free product of the indexed copies, extended by the left translation action of $V$, to $J_x$; conversely the defining relations of $J_x$ hold in the semidirect product, since the copy indexed by the coset $A_j$ commutes with $A_j$. The two homomorphisms are inverse to each other on generators. (3) A marked word determines a final $V$-coordinate and a finite sequence of factor symbols, each consisting of a colour $j$, a coset $vA_j$ given by a fixed element $v\in V$, and a basis letter. The word is trivial in $J_x$ if and only if its $V$-coordinate is trivial and the free-product reduction of the symbol sequence is empty. This reduction depends only on which of finitely many pairs of indices define the same coset. For $j=1,2$ these equalities are fixed; for $j=3$ each is a membership test of a fixed element of $V$ in $M_x$, which is clopen in $x$.
:::

:::{prf:proposition} Forward direction
:label: prop-qk-forward

With the notation of [](#sec-qk-periods)–[](#sec-qk-groups-jx), if $\sup_i|x_i-y_i|<\infty$, then there is a bi-Lipschitz bijection $J_x\to J_y$ for the marked word metrics.
:::

:::{prf:proof}

Let $B$ be the bijection of {prf:ref}`prop-qk-period-cosets`. It maps every left coset of $A_1$ or $A_2$ onto itself and maps $vM_x$ onto $B(v)M_y$, so it induces bijections of the three index sets $V/A_j$ and hence an isomorphism $\widehat B\colon K_x\to K_y$ that relabels the free factors and preserves their bases. In the coordinates of {prf:ref}`lem-qk-Jx-structure`(2) define $\Phi(k,v)=(\widehat B(k),B(v))$. This is a bijection. Right multiplication by a generator $s$ of $V$ changes $(k,v)$ to $(k,vs)$, and the images differ by $B(v)^{-1}B(vs)$, of length at most the Lipschitz constant of $B$. Right multiplication by a basis element $d$ of $D_j$ changes $(k,v)$ to $(k\,d_{vA_j},v)$, where $d_{vA_j}$ is its copy in the factor indexed by $vA_j$; the image is $(\widehat B(k)\,d_{B(v)A_j},B(v))$, which is the right multiplication of $\Phi(k,v)$ by $d$. Thus $\Phi$ is Lipschitz, and the same argument applies to $\Phi^{-1}$.
:::

(sec-qk-univ-model)=
### A tree-of-spaces model

Let $T_x$ be the Bass–Serre tree of the star of groups. Its vertices are the left cosets of $V$ and of the $P_j$, and its edges the left cosets of the $A_j$. Build a graph $X_x$ as follows. At a vertex $gV$ place a copy of the Cayley graph of $V$ with vertices labelled by the elements of $gV$. At $gP_j$ with $j=1,2$ place the standard Cayley graph of $P_j\cong\mathbb Z^{6+t_j}$, generated by $c_j$, the basis of $\mathbb Z^5$ and the basis of $D_j$, with labels in $gP_j$. At $gP_3$ place the disjoint union of the lattice graphs $ghD_3$, $h\in M_x$, each a copy of the standard Cayley graph of $\mathbb Z^{60}$; these disjoint flats together form one vertex subset. For each edge $uA_j$ join the two copies of every element of $uA_j$ in the adjacent charts by a bridge of length one. The map to $T_x$ that collapses charts and sends bridges to edges makes $X_x$ a tree of spaces.

:::{prf:lemma}
:label: lem-qk-univ-model

With the notation of [](#sec-qk-groups-jx) and [](#sec-qk-univ-model), uniformly in $x$:

1. $X_x$ is a connected graph of bounded valence on whose vertices $J_x$ acts freely with finitely many orbits, and labels define a quasi-isometry $X_x\to J_x$ with constants independent of $x$.
2. Central charts are isometrically embedded. The charts of $P_1,P_2$ and each flat $ghD_3$ are bi-Lipschitz embedded, with constants independent of $x$, and so are quasi-isometric to $\mathbb R^{26}$, $\mathbb R^{46}$ and $\mathbb R^{60}$, respectively. Two flats in the same $P_3$-vertex subset have finite Hausdorff distance.
3. Each midpoint fibre over an edge of type $A_j$ is coarsely equivalent, with control data independent of $x$ and of the edge, to a subset of $\mathbb R^6$ if $j=1,2$ and of $\mathbb H^3\times\mathbb R$ if $j=3$.
:::

:::{prf:proof}

(1) Each chart vertex lies on exactly one bridge of each incident edge type and on finitely many chart edges, so valences are bounded. Every generator of $J_x$ can be applied by a path of at most three edges: a generator of $V$ within a central chart, and a basis element of $D_j$ by crossing to the adjacent peripheral chart, taking a chart edge and crossing back. Conversely, reading labels along a path bounds word length by path length. Every vertex is within distance one of a central chart. This gives the quasi-isometry and the free cocompact action.

(2) The normalised retraction $u\mapsto R_x(g^{-1}u)$ on labels is $1$-Lipschitz from the vertices of $X_x$ to $V$ and restricts to the identity on the chart $gV$; since chart paths give the reverse inequality, central charts are isometrically embedded. In a chart of $P_j$, $j=1,2$, the normalised retraction bounds below the $A_j$-coordinate in the metric of $V$, which is comparable to the standard metric of $A_j=C_j\times\mathbb Z^5$ because cyclic subgroups of the uniform lattice $\Gamma$ are undistorted, and the homomorphism $J_x\to D_j$ bounds below the $D_j$-coordinate. The homomorphism $J_x\to D_3$ shows that each flat $ghD_3$ is isometrically embedded. For each $d\in D_3$, the points labelled $ghd$ and $gh'd$ in the two flats have copies in the central chart $gdV$ because $D_3$ commutes with $M_x$. Passing through those copies uses two bridges and a central path of length $|h^{-1}h'|_V$. This bounds the Hausdorff distance between the flats by $|h^{-1}h'|_V+2$.

(3) A midpoint fibre over $uA_j$ is within distance one half of the copy of $uA_j$ in the adjacent central chart $gV$. By the normalised retraction, the metric induced from $X_x$ on that copy differs by at most a bounded additive constant from the metric induced from $V$. For $j=1,2$ the subgroup $A_j$ is undistorted in $V$ and bi-Lipschitz to $\mathbb Z^6$. For $j=3$, the coset $uM_x$ lies in the coset $u(\Gamma\times\mathbb Z e_1)$ of an undistorted subgroup quasi-isometric to $\mathbb H^3\times\mathbb R$; a fixed quasi-isometry gives the required coarse equivalence. No generating set of $M_x$ is used.
:::

(sec-qk-recognition)=
### Recognition of the vertex spaces

The admissible model spaces of the vertex charts are $\mathbb H^3\times\mathbb R^5$ for central charts, and $\mathbb R^{26}$, $\mathbb R^{46}$, $\mathbb R^{60}$ for $P_1$-charts, $P_2$-charts and flats in $P_3$-vertices. Their dimensions are $8,26,46,60$, while the midpoint fibres are modelled on spaces of dimension $6$ and $4$; so {prf:ref}`thm-qk-confinement` applies to all of them in $X_y$ for every $y$, with constants independent of $y$.

:::{prf:proposition}
:label: prop-qk-univ-matching

With the notation of [](#sec-qk-groups-jx) and [](#sec-qk-univ-model), let $f\colon X_x\to X_y$ be a quasi-isometry with coarse inverse $\bar f$. Then $f$ induces a bijection from the vertex subsets of $X_x$ to those of $X_y$ that preserves the four types (central, $P_1$, $P_2$, $P_3$) and moves each vertex subset within a uniformly bounded Hausdorff distance of its image; the inverse bijection is induced by $\bar f$. For matched central charts, nearest-point projection of the restriction of $f$ is a quasi-isometry between the charts.
:::

:::{prf:proof}

Consider first a $P_3$-vertex subset $W$. By {prf:ref}`lem-qk-univ-model`(2) and {prf:ref}`thm-qk-confinement`, each flat in $W$ is mapped within a uniform distance of a unique vertex subset of $X_y$. That vertex subset cannot be central, of type $P_1$ or of type $P_2$, since otherwise $\mathbb R^{60}$ would coarsely embed into an admissible space of dimension $8$, $26$ or $46$, contradicting {prf:ref}`lem-qk-nonseparation`. All flats of $W$ have finite mutual Hausdorff distances, so uniqueness in {prf:ref}`thm-qk-confinement` assigns them the same target $W'$, and the uniform bound gives $f(W)\subseteq N_{R_1}(W')$ for a constant $R_1$. The same holds for $\bar f$. A $P_3$-vertex subset is not contained in a finite neighbourhood of a different vertex subset, since by {prf:ref}`lem-qk-cut` one of its flats would then lie near a midpoint fibre, contrary to {prf:ref}`lem-qk-nonseparation`. Comparing $\bar ff$ and $f\bar f$ with the identity shows that the two assignments of $P_3$-vertex subsets are inverse bijections with uniform Hausdorff bounds.

Next let $U$ be a vertex subset of one of the other three types. By {prf:ref}`thm-qk-confinement`, $f(U)$ lies uniformly near a unique vertex subset $U'$. If $U'$ were of type $P_3$, then $U\subseteq N_{R_2}(\bar f(U'))$ for a constant $R_2$ and $\bar f(U')$ lies near a $P_3$-vertex subset of $X_x$, which is different from $U$; by {prf:ref}`lem-qk-cut`, $U$ would lie near a midpoint fibre, which is impossible. Arguing as before, the assignments are inverse bijections with uniform Hausdorff bounds, and restrictions to matched vertex subsets are quasi-isometries of the induced metrics. A quasi-isometry between charts of different types would give a coarse embedding of an admissible manifold into one of smaller dimension, so the types are preserved.
:::

:::{prf:proposition}
:label: prop-qk-univ-horizontal

With the notation of [](#sec-qk-periods)–[](#sec-qk-groups-jx), if $J_x\mathrel{\simeq_{\mathrm{QI}}} J_y$, there are a quasi-isometry $f\colon V\to V$ and an element $\eta\in\Gamma$ such that $f(M_x)$ lies in a finite neighbourhood of a left coset of $M_y$ and

$$
 \sup_{(g,z)\in V}d_\Gamma\bigl(\operatorname{pr}_\Gamma f(g,z),\eta g\bigr)<\infty .
$$
:::

:::{prf:proof}

Pass to the models and let $V_0$ be the central chart at the identity of $X_x$. Let $g_0V$ be the central chart matched with it by {prf:ref}`prop-qk-univ-matching`. Identifying $g_0V$ with $V$ by left translation and projecting to the chart, we obtain a quasi-isometry $f\colon V\to V$.

*Step 1: peripheral cosets.* Let $aA_j\subseteq V$ be a left coset. Its points are at distance one from the adjacent peripheral vertex subset, so their images are uniformly close both to $g_0V$ and to the matched peripheral vertex subset $W'$, which has the same type. Let $e$ be the edge of $T_y$ on the geodesic from $g_0V$ to $W'$ that is incident to $W'$; its endpoint sets are copies of a coset $uA_j^y$. By {prf:ref}`lem-qk-cut`, $f(aA_j)$ lies uniformly close to the copy of $uA_j^y$. The normalised retraction $w\mapsto R_y(g_0^{-1}w)$ is $1$-Lipschitz, fixes the coordinates of $g_0V$ and maps the labels of that copy onto the coset $R_y(g_0^{-1}u)A_j^y$ of $V$. Hence $f(aA_j)$ lies within a uniform distance of a left coset of $A_j^y$ in $V$; the coset depends on $a$, the bound does not. For $j=3$ and $a=1$ this proves the assertion about $M_x$.

*Step 2: the horizontal coordinate.* For $g\in\Gamma$, the fibre $\{g\}\times\mathbb Z^5$ lies in $gA_1\cap gA_2$, so by Step 1 the horizontal coordinates of its image lie within a uniform distance $R_0$ of a coset $h_1C_1$ and of a coset $h_2C_2$. We claim that $N_{R_0}(h_1C_1)\cap N_{R_0}(h_2C_2)$ has diameter bounded independently of $h_1,h_2$. Translating a point of the intersection to the identity leaves finitely many possibilities for the pair of cosets, so it suffices to show that each intersection is bounded. If one were unbounded, there would be infinitely many pairs $(m,n)$ with $h_1c_1^m$ and $h_2c_2^n$ within $2R_0$ of each other; two of these pairs would give the same element $(h_1c_1^m)^{-1}h_2c_2^n$, and then $c_1^{m'-m}=\gamma c_2^{n'-n}\gamma^{-1}$ with $\gamma=h_1^{-1}h_2$ and $m'\ne m$, contradicting {prf:ref}`lem-qk-lattice`(1). Consequently, with $f_0(g)=\operatorname{pr}_\Gamma f(g,0)$,

$$
 \sup_{(g,z)\in V}d_\Gamma\bigl(\operatorname{pr}_\Gamma f(g,z),f_0(g)\bigr)<\infty .
$$

The same construction applied to $\bar f$ gives a map $\bar f_0$, and the uniform bounds on horizontal variation along the vertical fibres show that $f_0$ and $\bar f_0$ are coarse inverses. Thus $f_0$ is a quasi-isometry of $\Gamma$.

*Step 3: rigidity.* By Step 1 applied to $j=1,2$, $f_0$ maps each coset $gC_j$ within a uniform distance of a coset of $C_j$. Projecting to that coset gives a quasi-isometric embedding of $\mathbb Z$ into $\mathbb Z$ with uniform constants. Properness and bounded jumps send each tail to one end. The two ends must differ, since two tails going to the same end would, by the jump bound, contain points with arbitrarily distant preimages and uniformly close images. Every integer then lies within the jump bound of the image. Distinct cosets of $C_j$ have infinite Hausdorff distance by {prf:ref}`lem-qk-pattern-group`. Applying the same argument to $\bar f_0$, we obtain for $j=1,2$ bijections $\theta_j$ of $\Gamma/C_j$ with $d_{\mathrm H}(f_0(gC_j),\theta_j(gC_j))$ bounded independently of $g$. {prf:ref}`lem-qk-pattern-rigidity` for the first pattern gives $q\in Q$ at bounded distance from $f_0$. The isometry $q$ maps each axis of the second pattern to the unique geodesic at finite Hausdorff distance from $f_0$ of it, which is an axis of the second pattern by $\theta_2$. Hence $q$ preserves $\Gamma\ell_2$, and $q=\eta\in\Gamma$ by {prf:ref}`lem-qk-lattice`(3). Under the orbit map, the isometry $\eta$ acts as left multiplication by $\eta$, which proves the displayed estimate.
:::

(sec-qk-proof-universal)=
### Proof of {prf:ref}`thm-qk-universal` and {prf:ref}`cor-qk-answers`

The shear gives the forward reduction. In the reverse direction the matched central chart and its marker patterns give a map to which period detection applies. The Borel consequences then follow from the known degree bounds.

:::{prf:proof}

*Proof of {prf:ref}`thm-qk-universal`.* Continuity is {prf:ref}`lem-qk-Jx-structure`(3), and the forward direction is {prf:ref}`prop-qk-forward`. Suppose $J_x\mathrel{\simeq_{\mathrm{QI}}} J_y$, and let $f$ and $\eta$ be as in {prf:ref}`prop-qk-univ-horizontal`. Composing $f$ with left translation by $(\eta^{-1},0)$, which maps left cosets of $M_y$ to left cosets of $M_y$, we obtain a coarse Lipschitz map satisfying the hypotheses of {prf:ref}`lem-qk-period-detection`. Hence $\sup_i|x_i-y_i|<\infty$.
:::

:::{prf:proof}

*Proof of {prf:ref}`cor-qk-answers`.* (1) Quasi-isometry is $K_\sigma$ (Theorem 3.2, p. 288 of {cite}`Thomas2008`), and $E_{\mathrm{bd}}$ is universal $K_\sigma$ by Rosendal's theorem (Theorem 4.2, p. 290 of {cite}`Thomas2008`; Proposition 19 of {cite}`Rosendal2005`). {prf:ref}`thm-qk-universal` gives $E_{\mathrm{bd}}\mathrel{\le_B}{\mathrel{\simeq_{\mathrm{QI}}}}$.

(2) Isomorphism and virtual isomorphism are $K_\sigma$ (Theorems 3.1 and 6.4 of {cite}`Thomas2008`), so both reduce to quasi-isometry by (1), and ${\cong}\mathrel{<_B}{\mathrel{\simeq_{\mathrm{VI}}}}$ by (Theorem 1.5 of {cite}`Thomas2003BLMS`). If quasi-isometry reduced to virtual isomorphism, then so would the universal $K_\sigma$ relation, contradicting (Theorem 6.11 of {cite}`Thomas2008`).

(3) A map $\sigma$ as in (3) satisfies $G\mathrel{\simeq_{\mathrm{QI}}} H\Leftrightarrow\sigma(G)\mathrel{\simeq_{\mathrm{VI}}}\sigma(H)$: the forward implication is assumed, and conversely $\sigma(G)\mathrel{\simeq_{\mathrm{VI}}}\sigma(H)$ implies $G\mathrel{\simeq_{\mathrm{QI}}}\sigma(G)\mathrel{\simeq_{\mathrm{QI}}}\sigma(H)\mathrel{\simeq_{\mathrm{QI}}} H$. It would therefore be a Borel reduction of quasi-isometry to virtual isomorphism, contrary to (2). A selection of isomorphism classes is in particular a selection of virtual-isomorphism classes.
:::

:::{prf:remark}
:label: rem-qk-summable

Composing {prf:ref}`thm-qk-universal` with explicit reductions to $E_{\mathrm{bd}}$ gives concrete families. For instance, enumerate the nonempty finite binary strings in order of nondecreasing length as $u_1,u_2,\ldots$; for $t\in2^\mathbb N$ and $u_j$ of length $m\le j$ put $b_j(t)=\lfloor\sum_{k<m}|t(k)-u_j(k)|/(k+1)\rfloor\in\{0,\ldots,j\}$. Then $b(t)\mathrel{E_{\mathrm{bd}}}b(t')$ if and only if $\sum_k|t(k)-t'(k)|/(k+1)<\infty$: if the sum is finite, every coordinate difference is at most its ceiling, and otherwise the coordinates at $u_j=t\restriction m$ are $0$ and the integer part of an unbounded partial sum. Hence $t\mapsto J_{b(t)}$ is a continuous family whose quasi-isometry relation is equality modulo the summable ideal, and every summable change of parameter is realised by a bi-Lipschitz bijection.
:::

:::{prf:corollary}
:label: cor-qk-bilipschitz-universal

With the notation of [](#sec-qk-main-results), bi-Lipschitz equivalence of the marked word metrics on $\mathcal G$ is a universal $K_\sigma$ equivalence relation.
:::

:::{prf:proof}

{prf:ref}`thm-qk-universal` reduces $E_{\mathrm{bd}}$ to bi-Lipschitz equivalence, since a bi-Lipschitz bijection is a quasi-isometry. For the upper bound, fix marking sizes $d,e$ and an integer $L\ge1$. Give each ball its induced word metric. Left translation in the target lets us require that an $L$-bi-Lipschitz bijection send identity to identity. Such a bijection exists if and only if, for every integer $n\ge1$, there is an identity-preserving $L$-bi-Lipschitz map from the radius-$n$ ball in the source to the radius-$Ln$ ball in the target whose image contains the target ball of radius $\lfloor n/L\rfloor$. Necessity follows by restriction. For sufficiency, each map on a larger ball restricts to one satisfying the conditions on a smaller ball. Indeed, a preimage of a point of target length at most $\lfloor n/L\rfloor$ has source length at most $n$ by the lower Lipschitz bound. König's lemma gives a coherent sequence of maps whose union is an $L$-bi-Lipschitz bijection.

For fixed $n$, the condition is clopen in $\mathcal G_d\times\mathcal G_e$ because the balls and all required word distances are determined by finitely many relation tests. Intersecting over $n$ gives a closed subset of the compact product, as in the finite-ball argument for quasi-isometry (Theorem 3.2 of {cite}`Thomas2008`). The union over $d,e,L$ is $K_\sigma$.
:::

(sec-qk-vi-reduction)=
## A continuous reduction of virtual isomorphism

By {prf:ref}`cor-qk-answers`, virtual isomorphism Borel reduces to quasi-isometry, but the resulting reduction passes through Rosendal's universality theorem and is not explicit. This section constructs a continuous reduction with a fixed number of output generators, proving {prf:ref}`thm-qk-vi`. The construction has two independent halves. [](#sec-qk-code) encodes virtual isomorphism as conjugacy up to commensurability among subgroups of a free group $P$ of rank four. [](#sec-qk-vi-fixed)–[](#sec-qk-vi-realization) realise the latter relation, for arbitrary subgroups of $P$, by quasi-isometry of the groups $J_m(H)$.

(sec-qk-code)=
### A faithful subgroup code

We use the stabilised kernels $\mathcal A$ of [](#sec-qk-marked). Write $\operatorname{Aut}_f(A)$ for the group of automorphisms of $A=F(x_1,x_2,\ldots)$ generated by the elementary Nielsen moves $x_i\mapsto x_i^{-1}$ and $x_i\mapsto x_ix_j$ ($i\ne j$), which fix all other generators.

:::{prf:lemma}
:label: lem-qk-stabilized-kernels

With the notation of [](#sec-qk-marked) and [](#sec-qk-code), if $K_1,K_2\in\mathcal A$ and $A/K_1\cong A/K_2$, then $\tau(K_1)=K_2$ for some $\tau\in\operatorname{Aut}_f(A)$.
:::

:::{prf:proof}

This is the stabilised form of Tietze's theorem (Proposition 3.1 of {cite}`Champetier2000`); we recall the argument. Choose $n$ such that both kernels contain $x_j$ for all $j>n$, and fix an isomorphism $\theta\colon A/K_1\to A/K_2$. In $A/K_2$ the tuples $\mathbf a=(x_1K_2,\ldots,x_nK_2)$ and $\mathbf b=(\theta(x_1K_1),\ldots,\theta(x_nK_1))$ both generate. Finitely many Nielsen moves transform $(\mathbf a,\mathbf 1)$ into $(\mathbf a,\mathbf b)$, then into $(\mathbf 1,\mathbf b)$, and finally into $(\mathbf b,\mathbf1)$: first multiply the spare generators by words in $\mathbf a$ representing the entries of $\mathbf b$, then cancel the entries of $\mathbf a$ by words in $\mathbf b$, and interchange the two blocks. The corresponding automorphism $\tau$ of $A$, acting on the first $2n$ basis elements, satisfies $q_2\tau=\theta q_1$ for the quotient maps $q_i$, hence $\tau(K_1)=K_2$.
:::

A *chart map* is an isomorphism between finite-index subgroups of $A$ of the following form. Choose $n_0\ge1$, finite-index subgroups $U,V\le F_{n_0}$ with inverse images $U',V'\le A$, ordered free bases of $U,V$, and ordered finite Schreier transversals. To each free basis append the transversal conjugates of $x_j$ in increasing order of $j>n_0$, using the transversal order for each fixed $j$. These are ordered bases of $U',V'$ and give isomorphisms $\varphi_U\colon U'\to A$ and $\varphi_V\colon V'\to A$. For $\tau\in\operatorname{Aut}_f(A)$ the map $\varphi_V^{-1}\tau\varphi_U\colon U'\to V'$ is a chart map. There are countably many chart maps, and the identity of $A$ is one of them. Enumerate them as $\alpha_i\colon D_i\to R_i$, $i\in\mathbb N$.

:::{prf:lemma}
:label: lem-qk-coverage

With the notation of [](#sec-qk-marked) and [](#sec-qk-code), for all $N,M\in\mathcal A$,

$$
 A/N\mathrel{\simeq_{\mathrm{VI}}} A/M\quad\Longrightarrow\quad(\exists i)\ \bigl[N\le D_i\ \text{and}\ \alpha_i(N)\mathrel{\sim_{\mathrm{com}}} M\bigr].
$$ (eq-qk-coverage)
:::

:::{prf:proof}

Chart maps are the maps used by Thomas in (proof of Lemma 6.9, pp. 304–305 of {cite}`Thomas2008`); we make the finite-kernel step explicit. If both quotients are finite, then $N\mathrel{\sim_{\mathrm{com}}} M$ and the identity suffices; an infinite group is not virtually isomorphic to a finite one. Otherwise choose $n_0$ such that both kernels are stabilised from $F_{n_0}$, and finite-index subgroups $U,V\le F_{n_0}$ containing the respective images of the kernels, such that $U'/N$ and $V'/M$ have isomorphic quotients by finite normal subgroups $E_1,E_2$. Choose bases and transversals as above. For all sufficiently large $j$, every transversal conjugate of $x_j$ belongs to the corresponding kernel, by stabilisation and normality in $A$. Only finitely many basis vectors precede those blocks. Thus $\varphi_U(N)$ and $\varphi_V(M)$ belong to $\mathcal A$. Let $K_1,K_2\in\mathcal A$ be the inverse images of $E_1,E_2$ under $A/\varphi_U(N)\cong U'/N$ and $A/\varphi_V(M)\cong V'/M$. Then $K_1$ and $K_2$ contain $\varphi_U(N)$ and $\varphi_V(M)$ with finite index and $A/K_1\cong A/K_2$, so {prf:ref}`lem-qk-stabilized-kernels` gives $\tau\in\operatorname{Aut}_f(A)$ with $\tau(K_1)=K_2$. Thus $\tau\varphi_U(N)$ and $\varphi_V(M)$ have finite index in $K_2$ and are commensurable, and the chart map $\varphi_V^{-1}\tau\varphi_U\colon U'\to V'$ satisfies {eq}`eq-qk-coverage`.
:::

Form the multiple HNN extension

$$
 \Lambda=\bigl\langle A,(s_i)_{i\in\mathbb N}\ \big|\ s_ids_i^{-1}=\alpha_i(d)\ \ (i\in\mathbb N,\ d\in D_i)\bigr\rangle .
$$ (eq-qk-hnn)

:::{prf:lemma}
:label: lem-qk-hnn

With the notation of [](#sec-qk-marked) and [](#sec-qk-code), the group $\Lambda$ is countable and torsion-free, $A$ embeds in $\Lambda$, and every element of $\Lambda$ commensurates $A$.
:::

:::{prf:proof}

The normal form theorem for graphs of groups embeds $A$. The action on the Bass–Serre tree is without inversions, and an element of finite order fixes a vertex, namely the centre of the finite subtree spanned by one of its orbits; it is therefore conjugate into the torsion-free group $A$. The subgroup $R_i=s_iD_is_i^{-1}$ has finite index in $A$ and in $s_iAs_i^{-1}$, so each $s_i$ commensurates $A$; so do the elements of $A$, and the commensurator of $A$ is a subgroup.
:::

:::{prf:lemma}
:label: lem-qk-range

With the notation of [](#sec-qk-main-results) and [](#sec-qk-marked), let $A$ be a commensurated subgroup of a group $\Lambda$ and $N,M\lhd A$. If $wNw^{-1}\mathrel{\sim_{\mathrm{com}}} M$ for some $w\in\Lambda$, then $A/N\mathrel{\simeq_{\mathrm{VI}}} A/M$.
:::

:::{prf:proof}

Put $A_-=A\cap w^{-1}Aw$ and $A_+=wA_-w^{-1}=A\cap wAw^{-1}$, both of finite index in $A$. The subgroups $N_+=w(N\cap A_-)w^{-1}$ and $M_+=M\cap A_+$ are normal in $A_+$ and of finite index in $wNw^{-1}$ and $M$, so $N_+\mathrel{\sim_{\mathrm{com}}} M_+$. Their product $S=N_+M_+$ is normal in $A_+$, and $S/N_+$, $S/M_+$ are finite. Hence $A_+/N_+$ and $A_+/M_+$ have the common quotient $A_+/S$ by finite normal subgroups, while $A_+/N_+\cong A_-/(N\cap A_-)\cong A_-N/N$ and $A_+/M_+\cong A_+M/M$ are finite-index subgroups of $A/N$ and $A/M$.
:::

{prf:ref}`lem-qk-coverage` and {prf:ref}`lem-qk-range` give, for $N,M\in\mathcal A$,

$$
 A/N\mathrel{\simeq_{\mathrm{VI}}} A/M\quad\Longleftrightarrow\quad(\exists w\in\Lambda)\ wNw^{-1}\mathrel{\sim_{\mathrm{com}}} M ;
$$ (eq-qk-lambda-faithful)

for the forward implication, the stable letter $s_i$ conjugates $N\le D_i$ onto $\alpha_i(N)$. By Minasyan's theorem (Lemma 3.4, p. 269 of {cite}`Minasyan2009`), the countable torsion-free group $\Lambda$ embeds as a malnormal subgroup of a two-generated group $\Omega=\langle b_1,b_2\rangle$. If $vNv^{-1}\mathrel{\sim_{\mathrm{com}}} M$ with $v\in\Omega$, then the intersection is infinite, because $N$ contains every sufficiently late $x_j$, and lies in $v\Lambda v^{-1}\cap\Lambda$, so $v\in\Lambda$. Thus {eq}`eq-qk-lambda-faithful` remains valid with $\Omega$ in place of $\Lambda$. These choices are made once and for all.

Let $P$ be free with basis $a,b,t_0,t_1$, let $\eta\colon P\to\Omega$ send $a\mapsto b_1$, $b\mapsto b_2$, $t_0,t_1\mapsto1$, and put $H_N=\eta^{-1}(N)$ for $N\in\mathcal A$. Every $H_N$ contains $t_0$.

:::{prf:theorem}
:label: thm-qk-code

With the notation of [](#sec-qk-marked) and [](#sec-qk-code), the map $N\mapsto H_N$ from $\mathcal A$ to the space $\operatorname{Sub}(P)\subseteq2^P$ of subgroups of $P$ is continuous, and

$$
 A/N\mathrel{\simeq_{\mathrm{VI}}} A/M\quad\Longleftrightarrow\quad(\exists p\in P)\ pH_Np^{-1}\mathrel{\sim_{\mathrm{com}}} H_M\qquad(N,M\in\mathcal A).
$$
:::

:::{prf:proof}

For fixed $p\in P$, membership in $H_N$ is false for all $N$ if $\eta(p)\notin A$, and is the single test $\eta(p)\in N$ otherwise. Full inverse images under the epimorphism $\eta$ commute with conjugation and intersection and preserve indices, and every element of $\Omega$ lifts to $P$. The equivalence therefore follows from {eq}`eq-qk-lambda-faithful` for $\Omega$.
:::

:::{prf:remark}
:label: rem-qk-nesting

The realisation below must accommodate proper coarse inclusions among conjugates. Let $N_r$ be the normal closure in $A$ of $\{x_j:j>r\}$. The subgroup $D\le A$ of elements of even $x_1$-exponent has ordered Schreier basis $x_1^2,x_2,x_1x_2x_1^{-1},x_3,x_1x_3x_1^{-1},\ldots$, and the isomorphism $D\to A$ sending this basis to $x_1,x_2,\ldots$ is one of the maps of {prf:ref}`lem-qk-coverage`; it maps $N_2$ onto $N_3$, since $D/N_2$ is free on the images of the first three basis elements. Since $N_2/N_3$ is the infinite normal closure of $x_3$ in $F_3$, after pullback there is $p\in P$ with $pH_{N_2}p^{-1}=H_{N_3}\lneq H_{N_2}$ and $[H_{N_2}:H_{N_3}]=\infty$. Thus the conjugates of $H_{N_2}$ do not form an antichain under coarse inclusion. The realisation must handle such inclusions and the unequal finite indices allowed in {prf:ref}`thm-qk-vi`.
:::

(sec-qk-vi-fixed)=
### The fixed geometric data

The notation $\Gamma$, $\pi$, $C$ and $Q$ in this and the following subsections is independent of [](#sec-qk-universal). By the virtual fibring theorem (Theorem 9.2 of {cite}`Agol2013`), there exists a closed orientable hyperbolic three-manifold fibring over the circle. Let $\Gamma$ be its fundamental group and $\pi\colon\Gamma\to\mathbb Z$ its fibration homomorphism. Choose $c\in\Gamma$ with $\pi(c)=1$ and put $C=\langle c\rangle$. Generate $\Gamma$ by $c^{\pm1}$ and a finite symmetric generating set of the surface group $\ker\pi$. Then $\pi$ is $1$-Lipschitz and $|c^n|_\Gamma=|n|$ for every $n\in\mathbb Z$. In particular, $c$ is not a proper power. The stabiliser of its axis $\ell$ in the torsion-free lattice $\Gamma$ is cyclic, so it is $C$. Let $\mathcal J=\{g\ell:g\in\Gamma\}$ and $Q=\operatorname{Isom}(\mathbb H^3,\mathcal J)$. {prf:ref}`lem-qk-pattern-group` gives that $Q$ is discrete and $[Q:\Gamma]<\infty$.

:::{prf:lemma}
:label: lem-qk-vi-malnormal

With the notation of [](#sec-qk-vi-fixed), there is a quasiconvex free subgroup $P\leq\ker\pi$ of rank four which is malnormal in $Q$.
:::

:::{prf:proof}

Let $\Gamma_0=\operatorname{core}_Q(\Gamma)$ and $N_0=[\Gamma_0,\Gamma_0]$. Then $N_0\lhd Q$ and $N_0\leq\ker\pi$. It is infinite and nonelementary: $\Gamma_0$ is a torsion-free nonabelian cocompact lattice, and the nontrivial normal subgroup $N_0$ has the whole sphere as its limit set. If $N_0$ normalised a finite subgroup $K$ of $Q$, a finite-index subgroup of $N_0$ would centralise $K$. Each element of $K$ would fix the attracting endpoints of all loxodromic elements of that finite-index subgroup of $N_0$. Those endpoints are dense in the sphere, so faithfulness of the boundary action gives $K=1$.

Fix a finite generating set $S$ of $Q$. Its Cayley graph is hyperbolic, and its proper cocompact action is acylindrical. Thus $Q$ is acylindrically hyperbolic, and the preceding paragraph shows that $N_0$ is suitable with respect to $S$ in the sense of (Definition 1.4 of {cite}`Hull2016`): it is nonelementary and normalises no nontrivial finite subgroup. Equivalently, $K_Q(N_0)=\{1\}$ by (Lemma 5.5 and the discussion on p. 1104 of {cite}`Hull2016`). By (Corollary 5.7 of {cite}`Hull2016`), there are twelve pairwise noncommensurable elements $h_1,\ldots,h_{12}\in N_0$ such that

$$
 E_Q(h_i)=\langle h_i\rangle,
 \qquad
 \{\langle h_1\rangle,\ldots,\langle h_{12}\rangle\}
 \hookrightarrow_h(Q,S).
$$

Here $E_Q(h_i)$ is the maximal elementary subgroup containing $h_i$, and $\hookrightarrow_h$ denotes hyperbolic embedding. The cyclic groups have pairwise trivial intersection.

We apply the disjoint-triple construction from the proof of (Theorem 6.14(c), Memoir pp. 94–95 of {cite}`DahmaniGuirardelOsin2017`), checking its hypotheses in the present rank-four setting. Put $H_i=\langle h_i\rangle$ and let

$$
 \mathcal C=\operatorname{Cay}\!\left(Q,S\sqcup\bigsqcup_{i=1}^{12}(H_i\setminus\{1\})\right).
$$

This relative Cayley graph is hyperbolic. Let $\widehat d_i$ be the relative metric on $H_i$, and let $D_0=D(1,0)$ be the constant from (Proposition 4.14 of {cite}`DahmaniGuirardelOsin2017`). Local finiteness of these twelve relative metrics, meaning that their finite-radius balls are finite, permits a common exponent $m$ such that

$$
 \widehat d_i(1,h_i^m)>50D_0\qquad(1\leq i\leq12).
$$

Define

$$
 p_j=h_{3j-2}^m h_{3j-1}^m h_{3j}^m
 \quad(1\leq j\leq4),\qquad
 P=\langle p_1,p_2,p_3,p_4\rangle.
$$

Hull's theorem has supplied pure infinite cyclic factors, so no finite normal factor has to be carried through these blocks.

Expand a freely reduced word $W$ in the $p_j^{\pm1}$ into three-letter blocks. The three conditions (W1)–(W3) of (Lemma 4.21 of {cite}`DahmaniGuirardelOsin2017`) hold: there are no $S$ letters, so (W1) is vacuous; every cyclic-factor letter satisfies the displayed relative-length bound, giving (W2), also for $h_i^{-m}$ by symmetry and left invariance of $\widehat d_i$; and consecutive letters belong to distinct cyclic factors, giving (W3). The last assertion holds also at block joins, since the triples are disjoint and inverse adjacent blocks are excluded. Part (a) therefore makes every expanded path a $(4,1)$ quasigeodesic in $\mathcal C$. In the path convention of that paper this means $\ell(q)\leq4d(q_-,q_+)+1$ for every subpath $q$. In particular,

$$
 d_{\mathcal C}(1,W)\geq\frac{3|W|-1}{4}.
$$ (eq-qk-relative-block-bound)

Even a single nonempty block has distinct endpoints, and this proves that the four $p_j$ freely generate $P$. The same estimate shows that a bounded relative ball meets $P$ in finitely many elements. Thus the $P$-action on $\mathcal C$ is proper. Expanded paths between elements of $P$ stay within distance two of $P$, because their complete-block vertices lie in $P$. Stability of quasigeodesics in the hyperbolic graph $\mathcal C$ consequently makes the orbit $P\cdot1$ quasiconvex.

We next verify geometric separation, in the sense of (Definition 4.40 of {cite}`DahmaniGuirardelOsin2017`). Fix $\varepsilon>0$. Put $R_0=R(\varepsilon+1,4)$, the threshold in (Lemma 4.21(b) of {cite}`DahmaniGuirardelOsin2017`), and take $R_{\mathrm{sep}}=R_0+2(\varepsilon+1)+2$. If $P\cap N_\varepsilon(gP)$ has diameter at least $R_{\mathrm{sep}}$, choose $u_0,u_1\in P$ at distance greater than $R_0+2(\varepsilon+1)$ and $v_0,v_1\in gP$ with $d_{\mathcal C}(u_i,v_i)\leq\varepsilon+1$. Join $u_0$ to $u_1$ and $v_0$ to $v_1$ by expanded reduced words, oriented in that order. Their endpoints are $(\varepsilon+1)$-close and both lengths exceed $R_0$. That lemma gives four consecutive components $a_1,\ldots,a_4$ on the first path connected respectively to four consecutive components $b_1,\ldots,b_4$ on the second, *in the same order*. The ordered factor indices synchronise a complete-block boundary: an ordered pair occurring at a block join never occurs inside a block, including joins of a block with another copy of itself. Indeed, a window of four components either contains a complete triple, or contains an internal pair on each side of a block boundary. Each internal ordered pair determines its triple and its direction, so in either case an intervening vertex is a complete-block boundary on both paths. At that vertex the connector belongs to each of the two distinct cyclic factors on its sides. Their intersection is trivial; hence the two vertices coincide. Reading complete blocks from the initial vertices puts this common vertex in both $P$ and $gP$, and therefore $g\in P$. This proves geometric separation at the basepoint $1$, which suffices by (Remark 4.41 of {cite}`DahmaniGuirardelOsin2017`).

The hypotheses (a)–(c) of (Theorem 4.42 of {cite}`DahmaniGuirardelOsin2017`) now hold for the one-element family $\{P\}$: $Q$ acts isometrically on the hyperbolic space $\mathcal C$, the $P$-orbit is quasiconvex, and the family is geometrically separated. The theorem supplies a relative generating set $X$ of $Q$ with respect to $P$. Since the $P$-action is also proper, its final clause gives $\{P\}\hookrightarrow_h(Q,X)$. Almost malnormality (Proposition 4.33(b) of {cite}`DahmaniGuirardelOsin2017`), together with torsion-freeness of $P$, gives malnormality. All the chosen blocks lie in $N_0$, so the construction retains the height-zero constraint.

We also require quasiconvexity in the ordinary metric, rather than merely a relative metric. Since the latter has more edges, the same expanded-word estimate gives

$$
 |W|_S\geq\frac34|W|_{\{p_1,\ldots,p_4\}}-1.
$$

The reverse linear bound follows from the fixed $S$-lengths of the four generators. Thus $P$ is undistorted in $Q$, and hence quasiconvex by stability of quasigeodesics. It is quasiconvex in the finite-index subgroup $\Gamma$ as well. Finally all $p_j$ lie in $N_0\leq\ker\pi$.
:::

Choose a free basis $a,b,t_0,t_1$ of $P$ to identify it with the group of [](#sec-qk-code). Let $B=\mathbb Z^3$ and identify its first basis vector with $c$. Put $L=\Gamma*_CB$ and $D(H)=L*_HL$ for $H\le P$. For $m\ge4$ let $Z_1,Z_2$ be two copies of $\mathbb Z^m$, $K_m=Z_1*Z_2$, and

$$
 J_m(H)=L*_H(H\times K_m)=L*_H(H\times Z_1)*_H(H\times Z_2)\qquad(H\le P),
$$ (eq-qk-Jm)

marked by the fixed generators of $L$ and the standard bases of $Z_1,Z_2$.

(sec-qk-absorption)=
### Absorbing finite-index changes

We first show that commensurable subgroups give quasi-isometric groups. A finite-index change replaces one copy of $K_m$ by a free product of finitely many copies of $\mathbb Z^m$, and such free products are bi-Lipschitz equivalent to $K_m$. Whyte's theorem already gives a bi-Lipschitz equivalence for these quasi-isometric nonamenable groups (Theorem 5.2 of {cite}`Whyte1999`). For the gluing, we construct one that fixes the identity by using Hall's selection theorem in the form of (Lemma 4.2 and Theorem 4.3 of {cite}`Whyte1999`). The example $N=A$ and $M=\ker(A\to\mathbb Z/2)$, where $x_1\mapsto1$ and the other generators die, gives $[H_N:H_M]=2$; no common finite-index overgroup gives equal indices for these two subgroups.

:::{prf:lemma}
:label: lem-qk-freeproducts

With the notation of [](#sec-qk-vi-fixed), for each $r\ge2$ there is a bi-Lipschitz bijection between $*_{j=1}^r\mathbb Z^m$ and $K_m$, with their standard word metrics, fixing the identity.
:::

:::{prf:proof}

Put $d=r-1$, map one coordinate of $Z_1$ onto $\mathbb Z/d$, killing $Z_2$, and let $N$ be the kernel. By the normal form theorem, $N$ is the free product of $\ker(Z_1\to\mathbb Z/d)$ and the conjugates $a^jZ_2a^{-j}$, $0\le j<d$, where $a$ is the chosen coordinate generator; so $N\cong*_{j=1}^{r}\mathbb Z^m$, and by Schreier rewriting its word metric is bi-Lipschitz to the metric induced from $K_m$. It remains to find a bounded-displacement bijection $N\to K_m$ fixing the identity. Choose nontrivial standard generators $a\in Z_1$, $b\in Z_2$. Their edges partition the Cayley graph of $K_m$ into left cosets of the $4$-regular tree of $\langle a,b\rangle\cong F_2$. A finite set $E$ of vertices of such a tree has at least $2|E|$ boundary edges, and an exterior vertex meets at most four of them, so $|N_1(E)|\ge\frac32|E|$ and $|N_s(E)|\ge(\frac32)^s|E|$ for every finite $E\subseteq K_m$. Choose a finite right transversal of $N$; the map $p(nu)=n$ has fibres of size $d$ and displacement at most some $R_0$. Choose $s$ with $(3/2)^s\ge d$ and consider the bipartite graph on $N\sqcup K_m$ joining points at distance at most $s+R_0$. Hall's condition for finite subsets of $N$ follows from $N\subseteq K_m$, and for finite subsets $E$ of $K_m$ from $|p(N_s(E))|\ge|N_s(E)|/d\ge|E|$. The locally finite marriage theorem gives a perfect matching, that is, a bijection of bounded displacement; exchanging two values makes it fix the identity. A bijection of bounded displacement between uniformly discrete spaces is bi-Lipschitz.
:::

:::{prf:proposition}
:label: prop-qk-absorption

With the notation of [](#sec-qk-vi-fixed), let $G$ be a finitely generated group and define $J_m^G(U)=G*_U(U\times K_m)$ for $U\le G$. If $H,K\le G$ are commensurable, then $J_m^G(H)\mathrel{\simeq_{\mathrm{QI}}} J_m^G(K)$. The subgroups need not be finitely generated.
:::

:::{prf:proof}

It suffices to treat $H\le V\le G$ with $d=[V:H]<\infty$, and then to apply the result to $H\cap K\le H$ and $H\cap K\le K$. Regroup $J_m^G(H)=G*_VW_H$ with $W_H=V*_H(H\times K_m)$. Then

$$
 W_H=R_d\rtimes V,\qquad R_d=*_{q\in V/H}(K_m)_q\cong*_{j=1}^{2d}\mathbb Z^m ,
$$ (eq-qk-semidirect)

where $V$ permutes the factors by left translation on $V/H$: the copy of $k\in K_m$ in the factor $q=uH$ corresponds to $uku^{-1}$, which is independent of the representative because $H$ centralises $K_m$. Give each nontrivial $v\in V$ a generator of weight $|v|_G$ and the standard generators of the distinguished copy of $K_m$ weight one. In coordinates $(f,u)\in R_d\times V$ this weighted metric is bi-Lipschitz to $d_{R_d}(f,f')+|u^{-1}u'|_G$: right multiplication by an element of $V$ changes only the $V$-coordinate, right multiplication by a generator of $K_m$ changes $f$ by one standard generator in the factor $uH$, and conversely a standard generator in factor $q$ can be applied at coordinate $u$ by the word $r_{u^{-1}q}kr_{u^{-1}q}^{-1}$ for fixed coset representatives $r_q$. Let $b\colon R_d\to K_m$ be the bijection of {prf:ref}`lem-qk-freeproducts`. Then $(f,u)\mapsto(b(f),u)$ is a bi-Lipschitz bijection $W_H\to W_V=V\times K_m$ for the weighted metrics, which maps each left $V$-coset onto a left $V$-coset, fixes the distinguished coset pointwise and commutes with right multiplication by $V$.

Use Bass–Serre models of $G*_VW_H$ and $G*_VW_V$ whose points are the group elements of the charts, with generator steps of the prescribed weights and bridge steps of length one. Glue the maps just constructed to identity maps on $G$-charts, recursively from a root chart: at each nonroot chart choose the incoming coset as the distinguished $V$-coset, and on the next $G$-chart use the left translation determined by the matched incoming bridge points. Right $V$-equivariance ensures agreement along each attaching coset, so this defines a global bi-Lipschitz bijection with uniform constants. At every vertex the chart map bijects the incident $V$-cosets and matches the incoming coset. The inverse chart maps therefore give the inverse recursion and cover the entire target model. Finally, these weighted models are quasi-isometric to the groups: a weighted step of length $|v|_G$ is replaced by two bridges and a path of length $|v|_G$ in the adjacent $G$-chart, while the finite generators have bounded weighted length. Since $G*_VW_V=J_m^G(V)$, the proof is complete.
:::

(sec-qk-vi-models)=
### A tree-of-spaces model

Expand {eq}`eq-qk-Jm` as a star of groups with centre $\Gamma$, one edge with group $C$ to $B$, and one edge with group $H$ to each $W_i=H\times Z_i$. Let $T_H$ be its Bass–Serre tree. At $\Gamma$- and $B$-vertices place Cayley graphs labelled by the elements of the corresponding cosets; at a $W_i$-vertex place the disjoint union of the lattice graphs $\{h\}\times Z_i$, $h\in H$ (translated by the coset representative). For each edge coset join equally labelled points of the adjacent charts by bridges of length one, and let $X_m(H)$ be the resulting tree of spaces.

:::{prf:lemma}
:label: lem-qk-vi-model

With the notation of [](#sec-qk-vi-fixed) and [](#sec-qk-vi-models), uniformly over $H\le P$:

1. $X_m(H)$ is a connected bounded-valence graph, and labels give a quasi-isometry to $J_m(H)$ with uniform constants.
2. $\Gamma$- and $B$-charts are isometrically embedded. In a $W_i$-chart,

   $$
    |h^{-1}h'|_\Gamma+|z-z'|\le d((h,z),(h',z'))\le|h^{-1}h'|_\Gamma+|z-z'|+2 ,
   $$ (eq-qk-W-metric)

   so each flat $\{h\}\times Z_i$ is isometric to $\mathbb Z^m$, and two flats in one $W_i$-chart have finite Hausdorff distance.
3. Every midpoint fibre, with its induced metric, quasi-isometrically embeds into the Cayley tree $T_*$ of $P$ with uniform constants.
4. There is a $1$-Lipschitz function $\chi\colon X_m(H)\to\mathbb R$, constant on every endpoint set of an $H$-edge and changing by one at each step along every endpoint line of a $C$-edge, such that for each such endpoint set $E$, each such endpoint line $\ell_C$ and each $r\ge0$,

   $$
    \operatorname{diam}\bigl(N_r(E)\cap N_r(\ell_C)\bigr)\le6r+2 .
   $$ (eq-qk-height-intersection)
:::

:::{prf:proof}

(1) is proved as {prf:ref}`lem-qk-univ-model`(1). (2) The homomorphism $\rho_\Gamma\colon J_m(H)\to\Gamma$ that fixes $\Gamma$, projects $B$ to its first coordinate and kills $Z_1,Z_2$, and the analogous homomorphism to $B$ that uses $\pi$ on $\Gamma$, are $1$-Lipschitz on labels and give the isometric embeddings. In {eq}`eq-qk-W-metric`, $\rho_\Gamma$ bounds the first summand by the number of edges with labels in $L$, projection to $Z_i$ bounds the second by the number of $Z_i$-edges, and the upper bound uses two bridges and a path in the adjacent $\Gamma$-chart. (3) A midpoint fibre is within distance one half of its endpoint set in a $\Gamma$-chart. For an $H$-edge this set lies in a translate of $P$, which is quasiconvex in $\Gamma$, so its induced metric admits a quasi-isometric embedding into $T_*$; for a $C$-edge it is an isometric copy of $\mathbb Z$, which embeds isometrically in $T_*$. (4) The homomorphism $J_m(H)\to\mathbb Z$ given by $\pi$ on $\Gamma$, the first coordinate on $B$ and zero on $Z_1,Z_2$ is well defined because $H\le P\le\ker\pi$; extend it affinely over chart edges and constantly over bridges. It is constant on $H$-endpoint sets and changes by one along $C$-lines, which are isometric integer lines by $|c^n|_\Gamma=|n|$. If $E$ has height $k$ and $u,v\in N_r(E)\cap N_r(\ell_C)$, choose points $a,b\in\ell_C$ at distance less than $r+\eta$ from $u,v$, respectively, and points of $E$ within the same bound. Then $\chi(a)$ and $\chi(b)$ lie in $[k-2(r+\eta),k+2(r+\eta)]$. Along $\ell_C$ the height measures distance, so $d(u,v)\le6(r+\eta)$. Letting $\eta$ decrease to zero gives {eq}`eq-qk-height-intersection`.
:::

All midpoint fibres are modelled on the tree $T_*$, of dimension one, and the vertex charts on $\mathbb H^3$, $\mathbb R^3$ and $\mathbb R^m$. {prf:ref}`thm-qk-confinement` therefore applies to all of them, with constants independent of $H$.

:::{prf:proposition}
:label: prop-qk-vi-vertices

With the notation of [](#sec-qk-vi-fixed) and [](#sec-qk-vi-models), a quasi-isometry $f\colon X_m(H)\to X_m(K)$ induces a bijection of vertex subsets that preserves the types $\Gamma$, $B$ and $W$ (not necessarily the index $i$ of $W_i$) and moves each vertex subset within a uniform Hausdorff distance of its image.
:::

:::{prf:proof}

The argument of {prf:ref}`prop-qk-univ-matching` applies verbatim. Each flat of a $W$-vertex subset is confined near a unique vertex subset, which is of type $W$ because $\mathbb R^m$, $m\ge4$, does not coarsely embed into $\mathbb H^3$ or $\mathbb R^3$ ({prf:ref}`lem-qk-nonseparation`); all flats of one $W$-vertex subset have the same target by uniqueness; and the remaining vertex subsets cannot be matched with $W$-vertex subsets by the cut observation. Finally $\mathbb H^3$ and $\mathbb R^3$ are not quasi-isometric, for instance by their volume growth.
:::

:::{prf:lemma}
:label: lem-qk-greatest

With the notation of [](#sec-qk-vi-fixed) and [](#sec-qk-vi-models), let $W$ be a $W$-vertex subset. Among subsets $S\subseteq W$ with $S\mathrel{\preccurlyeq_c} U$ for some $\Gamma$-vertex subset $U$, ordered by coarse inclusion, there is a greatest coarse class; in a chart it is represented by $H\times\{0\}$.
:::

:::{prf:proof}

If $S\subseteq W$ lies near a $\Gamma$-vertex subset $U$, then short paths from $S$ to $U$ cross the first endpoint set on the tree path from $W$ to $U$, so $S$ lies near that endpoint set. The endpoint sets in $W$ are the slices $H\times\{z\}$, which have finite Hausdorff distance from $H\times\{0\}$ by {eq}`eq-qk-W-metric`, and each of them is near its adjacent $\Gamma$-vertex subset.
:::

:::{prf:lemma}
:label: lem-qk-recover

With the notation of [](#sec-qk-vi-fixed) and [](#sec-qk-vi-models), let $f\colon X_m(H)\to X_m(K)$ be a quasi-isometry, $U$ the $\Gamma$-chart at the identity, and $U'=h\Gamma$ its matched $\Gamma$-chart. Let $f_0\colon\Gamma\to\Gamma$ be the quasi-isometry obtained by moving $f|_U$ a bounded distance into $U'$ and translating by $h^{-1}$. Then $f_0(H)\mathrel{\sim_c} aK$ in $\Gamma$ for some $a\in\Gamma$.
:::

:::{prf:proof}

Let $W$ be a $W$-vertex subset adjacent to $U$ along the identity $H$-edge, and $W'=g(K\times Z_j)$ its matched vertex subset. Project $f(W)$ a uniformly bounded distance into $W'$, and project the image of $W'$ under a coarse inverse back into $W$. These maps preserve coarse containment, and their composites are a bounded distance from the corresponding identities. Since all $\Gamma$-vertex subsets are matched, they send subsets coarsely contained in some $\Gamma$-vertex subset to subsets with the same property. They therefore give inverse order isomorphisms of the coarse classes in {prf:ref}`lem-qk-greatest`. The greatest class maps to the greatest class, so $f(H\times\{0\})\mathrel{\sim_c} gK$. The copy of $H$ in $U$ is one bridge away from the slice $H\times\{0\}$, so $f_0(H)\mathrel{\sim_c} h^{-1}gK$ in $J_m(K)$. Applying the $1$-Lipschitz retraction $\rho_\Gamma$, which fixes $\Gamma\supseteq K$, gives $f_0(H)\mathrel{\sim_c}\rho_\Gamma(h^{-1}g)K$ in $\Gamma$.
:::

:::{prf:lemma}
:label: lem-qk-markers

With the notation of [](#sec-qk-vi-fixed) and [](#sec-qk-vi-models), at every matched pair of $\Gamma$-charts, the induced quasi-isometry maps the endpoint lines of $C$-edges at the source within a uniform Hausdorff distance of the endpoint lines of $C$-edges at the target, inducing a bijection between them.
:::

:::{prf:proof}

A source $C$-line is uniformly close to its adjacent $\Gamma$- and $B$-vertex subsets, so its image is uniformly close to the matched vertex subsets $U',B'$. All edges at $B'$ are $C$-edges. If the first edge on the tree path from $U'$ to $B'$ were an $H$-edge, {prf:ref}`lem-qk-cut` would place the image line close both to an $H$-endpoint set and to a $C$-line, and {eq}`eq-qk-height-intersection` would make it bounded. So the first edge is a $C$-edge, whose endpoint line at $U'$ contains the image coarsely. Nearest-point projection gives a quasi-isometric embedding $\mathbb Z\to\mathbb Z$ with uniform constants, which is coarsely onto. Distinct $C$-cosets have distinct axes and hence infinite Hausdorff distance, and applying the argument to a coarse inverse gives the bijection.
:::

(sec-qk-vi-realization)=
### The realisation theorem and the reduction

We can now combine the recognition of vertex spaces with the absorption of finite-index changes. The following theorem is the geometric half of {prf:ref}`thm-qk-vi`; composed with the subgroup code of {prf:ref}`thm-qk-code`, it yields the reduction.

:::{prf:theorem}
:label: thm-qk-realization

With the notation of [](#sec-qk-vi-fixed), let $m\ge4$. The map $H\mapsto J_m(H)$ is continuous from $\operatorname{Sub}(P)$ to one fixed marking space, and for all subgroups $H,K\le P$,

$$
 J_m(H)\mathrel{\simeq_{\mathrm{QI}}} J_m(K)\quad\Longleftrightarrow\quad(\exists p\in P)\ pHp^{-1}\mathrel{\sim_{\mathrm{com}}} K .
$$
:::

:::{prf:proof}

Suppose the groups are quasi-isometric and pass to the models. {prf:ref}`lem-qk-recover` and {prf:ref}`lem-qk-markers` give a quasi-isometry $f_0$ of $\Gamma$ with $f_0(H)\mathrel{\sim_c} aK$ for some $a\in\Gamma$ that maps the cosets of $C$ uniformly near cosets of $C$, bijectively. If $H=1$, then $K$ is bounded, hence trivial since $P$ is torsion-free. Otherwise $H$ is infinite. {prf:ref}`lem-qk-pattern-rigidity` gives $q_0\in Q$ at bounded distance from $f_0$, so $q_0H\mathrel{\sim_c} aK$ in $Q$, using a word metric on $Q$ and its orbit quasi-isometry. With $q=a^{-1}q_0$, right multiplication by $q^{-1}$ has bounded displacement, so $qHq^{-1}\mathrel{\sim_c} K$, and {prf:ref}`lem-qk-coarse-index` gives $qHq^{-1}\mathrel{\sim_{\mathrm{com}}} K$ in $Q$. The intersection is infinite and lies in $qPq^{-1}\cap P$, so malnormality of $P$ in $Q$ forces $q\in P$.

Conversely, conjugation by $p\in P\le L$ on the factor $L$, fixing the lattice generators, identifies $J_m(H)$ with $J_m(pHp^{-1})$, and {prf:ref}`prop-qk-absorption` applies when $pHp^{-1}\mathrel{\sim_{\mathrm{com}}} K$.

For continuity, a fixed marked word alternates between fixed blocks in $L$ and fixed blocks in $K_m$. In the normal-form reduction for the amalgam, an $L$-block can be moved across precisely when its value lies in $H$, which is false for values outside $P$ and is a single membership test otherwise; a block of $H\times K_m$ lies in $H$ precisely when its $K_m$-coordinate is trivial. Each transfer reduces the number of blocks, so only finitely many membership coordinates of $H$ are consulted.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-qk-vi`.* Use the subgroup $P$ of [](#sec-qk-vi-fixed) in {prf:ref}`thm-qk-code` and fix $m=4$. For $N\in\mathcal G_d$ put $\mathcal R(F_d/N)=J_4(H_{p_d^{-1}(N)})$. By {prf:ref}`thm-qk-code` and {prf:ref}`thm-qk-realization`, for all $d,e$ and $N\in\mathcal G_d$, $M\in\mathcal G_e$,

$$
 F_d/N\mathrel{\simeq_{\mathrm{VI}}} F_e/M\ \Longleftrightarrow\ (\exists p\in P)\ pH_{p_d^{-1}(N)}p^{-1}\mathrel{\sim_{\mathrm{com}}} H_{p_e^{-1}(M)}\ \Longleftrightarrow\ \mathcal R(F_d/N)\mathrel{\simeq_{\mathrm{QI}}}\mathcal R(F_e/M),
$$

including finite and trivial quotients. Stabilisation, the code and the realisation are continuous on each $\mathcal G_d$, and the output marking does not depend on $d$; if $L$ is marked by $\ell$ elements, $D=\ell+8$.
:::
