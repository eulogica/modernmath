(sec-proofs-qi-isomorphism)=
# Proofs: isomorphism is strictly below quasi-isometry

This section reproduces, from the paper of LogicArtificialis {cite}`LupiniQuasiIsometry2026` in
its second version, of 17 October 2026, deposited on Zenodo, the proofs of the results of
{prf:ref}`thm-map-preprints`: on the space of finitely generated marked groups, continuous
maps reduce $E_\infty$ to isomorphism and to quasi-isometry at once and $E_1$ to
quasi-isometry, so that isomorphism is strictly Borel reducible to quasi-isometry, as Thomas
conjectured, and quasi-isometry is not Borel reducible to the orbit equivalence relation of a
Borel action of a Polish group. The paper has not been refereed. The text is that of the paper,
with British spelling: its sections appear as subsections, its macros are expanded and its
labels renamed, and of its introduction only the definitions used by the main results and
their statements are kept. This section reproduces Sections 2–9 of the paper and Section 10
up to the paragraph that follows the proof of its Corollary 10.1; the passages that compare
its methods with the literature are omitted, namely Remarks 6.4 and 7.2, two sentences of the
paragraph before Proposition 5.2, which compare its confinement argument with a theorem of
Bensaid, Genevois and Tessera, the references to Whyte, to Cashen and to Cashen and Martin in
the second paragraph of Section 7, with the three sentences that discuss them, three sentences
of the paragraph that opens Section 8, on the work of Andretta, Camerlo and Hjorth and of Marks,
and the last paragraph of Section 10. The groups, spaces and theorems of geometric group theory on which the proofs rest
are those of the entries on trees, small cancellation, quasi-isometries and hyperbolic groups of
the area Group theory and generalizations ([](#sec-about-group-theory)). Where the
encyclopaedia requires every statement to be self-contained and every result to be proved or
sourced, the reproduced text is amended: each statement that uses notation fixed in the text
around it names the subsections that fix it, and the argument for
{prf:ref}`thm-qo-continuous`, which the paper gives in the text of its Sections 8 and 9, is
set out as two proofs, one for each assertion.

(sec-qo-main-results)=
## Main results of the paper

We work in the standard Borel space $\mathcal G$ of finitely generated marked groups, with the marking forgotten when comparing underlying groups. Write $\cong_{\mathrm{fg}}$ for isomorphism and $\mathrel{\approx_{\mathrm{QI}}}$ for quasi-isometry on $\mathcal G$. For equivalence relations $E$ on $X$ and $F$ on $Y$, a Borel reduction is a Borel map $f:X\to Y$ satisfying

$$
 x\mathrel E y\quad\Longleftrightarrow\quad f(x)\mathrel F f(y).
$$

We write $E\mathrel{\le_B} F$ when such a map exists, and $E\mathrel{<_B} F$ when $E\mathrel{\le_B} F$ but $F\mathrel{\nleq_B} E$. On the marked-group space, $\cong_{\mathrm{fg}}$ is itself countable Borel.

:::{prf:theorem}
:label: thm-qo-main

With the notation of [](#sec-qo-main-results), on the space of finitely generated marked groups,

$$
 \mathord{\cong_{\mathrm{fg}}}\mathrel{<_B}\mathord{\mathrel{\approx_{\mathrm{QI}}}}.
$$

Moreover, quasi-isometry is not Borel reducible to the orbit equivalence relation of any Borel action of a Polish group on a standard Borel space.
:::

The proof gives two continuous lower bounds. Let $U$ be the free group on two generators, acting on $2^U$ by

$$
 (u\cdot x)(g)=x(u^{-1}g).
$$

Its full orbit relation is a universal countable Borel equivalence relation, denoted $E_\infty$. Let $E_1$ on $(2^\mathbb N)^\mathbb N$ be given by

$$
 x\mathrel E_1 y\quad\Longleftrightarrow\quad
 x_n=y_n\text{ for all but finitely many }n.
$$

Here a coordinate $x_n$ is an entire binary sequence. Kechris and Louveau proved that $E_1$ does not Borel reduce to an orbit relation of a Borel Polish-group action (Theorem 4.2 of {cite}`KechrisLouveau1997`). Write $\mathcal G_d$ for the space of groups marked by an ordered generating $d$-tuple. The following concrete statement therefore implies {prf:ref}`thm-qo-main`.

:::{prf:theorem}
:label: thm-qo-continuous

With the notation of [](#sec-qo-main-results), there is an integer $d$ and continuous maps

$$
 \Phi:2^U\longrightarrow\mathcal G_d,
 \qquad
 \Psi:(2^\mathbb N)^\mathbb N\longrightarrow\mathcal G_d
$$

such that

$$
\begin{aligned}
 x\mathrel E_\infty y
 &\quad\Longleftrightarrow\quad \Phi(x)\cong_{\mathrm{fg}}\Phi(y)
 \quad\Longleftrightarrow\quad\Phi(x)\mathrel{\approx_{\mathrm{QI}}}\Phi(y),\\
 x\mathrel E_1 y
 &\quad\Longleftrightarrow\quad\Psi(x)\mathrel{\approx_{\mathrm{QI}}}\Psi(y).
\end{aligned}
$$
:::

(sec-qo-background)=
## Marked groups and coarse conventions

For $d\geq1$, let $F_d$ be the free group with its ordered free basis. The space $\mathcal G_d$ is the closed subspace of $2^{F_d}$ consisting of normal subgroups, with $N$ representing the marked quotient $F_d/N$. A basic neighbourhood specifies finitely many relations and nonrelations. We take $\mathcal G$ to be the disjoint union of the $\mathcal G_d$, with its standard Borel structure. Repeated or trivial marking entries are allowed. Adding trivial entries lets us put finitely many constructions into the same $\mathcal G_d$.

The isomorphism relation on this space is countable: a countable group has only countably many finite generating tuples. It is Borel because an isomorphism between two finitely generated groups is specified by finite word tuples for the images of the generators and their inverse images; the required identities are countable intersections of relation-coordinate conditions, followed by a countable union over those tuples. Universality of this relation is the theorem of Thomas and Veličković cited above. The deduction of {prf:ref}`thm-qo-main` uses only its countability and Borelness: universality of $E_\infty$ gives $\cong_{\mathrm{fg}}\mathrel{\le_B} E_\infty$. We use the full shift $2^U$, including points with stabilisers, as the standard representative of $E_\infty$, by Dougherty–Jackson–Kechris (Proposition 1.8 of {cite}`DJK1994`); see also (pp. 357–358 of {cite}`ThomasVelickovic1999`). The quasi-isometry relation is $K_\sigma$, by (Theorem 3.2 of {cite}`Thomas2008`).

Thomas's original coding space consists of infinite finitely generated groups with universe $\mathbb N$ (pp. 777–778 of {cite}`Thomas2003BLMS`). Isomorphism there is an $S_\infty$-orbit relation with uncountable classes. The following interchange maps make it Borel bireducible with isomorphism on the infinite marked groups, and transfer the strict comparison between the two settings. The two codings are Borel interchangeable on infinite groups: from a structure on $\mathbb N$, choose the first finite generating tuple in a fixed enumeration and take its relation kernel; from an infinite marked quotient, enumerate its elements by the shortlex-least word representatives and transport multiplication to $\mathbb N$. Generation is a Borel condition, and each word-representative test uses relation coordinates, so both maps are Borel and preserve and reflect isomorphism and quasi-isometry. All our output doubles contain $\Gamma$ and are therefore infinite. Thus the reductions also give the asserted answers in Thomas's original setting.

All word metrics come from finite symmetric generating sets and are left invariant. A map $f:X\to Y$ is a $(\lambda,\epsilon)$ quasi-isometric embedding if

$$
 \lambda^{-1}d_X(x,x')-\epsilon
 \leq d_Y(f(x),f(x'))
 \leq\lambda d_X(x,x')+\epsilon.
$$

It is a quasi-isometry if its image is a bounded distance from all of $Y$. Every quasi-isometry has a coarse inverse. A change of finite generating set changes the word metric by a bilipschitz equivalence.

We use closed neighbourhoods, $N_R(A)=\{x:d(x,A)\leq R\}$. For subsets $A,B$ of a metric space, write $A\mathrel{\preccurlyeq_c} B$ if $A\subseteq N_R(B)$ for some finite $R$, and $A\mathrel{\sim_c} B$ if $d_{\mathrm H}(A,B)<\infty$. Thus $\mathrel{\sim_c}$ is the equivalence relation associated with the preorder $\mathrel{\preccurlyeq_c}$. Every subgroup or edge fibre below carries the metric induced from the ambient word metric or graph metric, unless another metric is specified. In particular, we do not assign a finite word metric to an infinitely generated subgroup.

:::{prf:lemma}
:label: lem-qo-coarse-index

With the notation of [](#sec-qo-background), for subgroups $A,B$ of a finitely generated group,

$$
 A\mathrel{\preccurlyeq_c} B\quad\Longleftrightarrow\quad[A:A\cap B]<\infty.
$$

Consequently $A\mathrel{\sim_c} B$ if and only if $A$ and $B$ are commensurable as subgroups. Also $gB\mathrel{\sim_c} gBg^{-1}$ for every fixed $g$.
:::

:::{prf:proof}

A bounded neighbourhood of $B$ lies in a finite union of right cosets of $B$. If a right coset $Bb$ meets $A$, choosing $a\in A\cap Bb$ identifies that intersection with $(A\cap B)a$. This proves one implication. A finite right-coset decomposition of $A$ over $A\cap B$ proves the other. The last assertion follows because right multiplication by $g^{-1}$ moves each point a distance $|g|$.
:::

A subset is *coarsely connected* if some $r<\infty$ permits any two of its points to be joined by a finite chain in the subset with successive distances at most $r$. A subgroup $H$ with its induced word metric is coarsely connected exactly when it is finitely generated: the successive differences of such a chain belong to $H\cap B_r(1)$, a finite generating set. Coarse connectedness is preserved by finite Hausdorff distance and by quasi-isometries onto subsets.

We call the left cosets of $H\leq\Gamma$ an *antichain up to finite Hausdorff distance* if

$$
 gH\mathrel{\preccurlyeq_c} g'H\quad\Longrightarrow\quad gH\mathrel{\sim_c} g'H
 \qquad(g,g'\in\Gamma).
$$ (eq-qo-antichain)

This condition concerns cosets of one fixed subgroup. It neither asserts malnormality of $H$ nor compares different parameter values.

(sec-qo-fixed)=
## Fixed geometric data

Choose a closed orientable hyperbolic three-manifold fibring over the circle, and let $\Gamma$ be its fundamental group. Let $\pi:\Gamma\to\mathbb Z$ be the fibration homomorphism. Its kernel is a finitely generated surface group. Choose $c\in\Gamma$ with $\pi(c)=1$, put $C=\langle c\rangle$, and generate $\Gamma$ by $c$ and a finite symmetric generating set of $\ker\pi$. Then $\pi$ is $1$-Lipschitz and

$$
 |c^n|_\Gamma=|n|\qquad(n\in\mathbb Z).
$$ (eq-qo-height-line)

In particular, $c$ is not a proper power. Only the epimorphism $\pi$ and the displayed form of a finite generating set are used below; fibring provides a convenient fixed example. In fact any epimorphism of a finitely generated group onto $\mathbb Z$ admits such a generating set: if $S_0$ is finite, the elements $gc^{-\pi(g)}$ for $g\in S_0$ lie in $\ker\pi$ and, together with $c$, generate the group.

Let $\ell\subset\mathbb H^3$ be the axis of $c$, let $\mathcal J=\{g\ell:g\in\Gamma\}$, and set

$$
 Q=\operatorname{Isom}(\mathbb H^3,\mathcal J).
$$

This is the symmetry group of the full geodesic pattern.

:::{prf:lemma}
:label: lem-qo-pattern-group

With the notation of [](#sec-qo-fixed), the group $Q$ is discrete and contains $\Gamma$ with finite index. The stabiliser of $\ell$ in $\Gamma$ and the commensurator $\operatorname{Comm}_\Gamma(C)$ are both equal to $C$.
:::

:::{prf:proof}

The pattern is locally finite: a compact segment of $\ell$ is a fundamental domain for $C$, and properness of the $\Gamma$-action implies that only finitely many translated axes meet a given compact set. Its stabiliser in the isometry group is closed. Indeed a limit of pattern-preserving isometries sends each axis into the pattern by local finiteness, and the same argument for inverses gives equality. The identity component of this closed subgroup fixes every axis and both its endpoints. The endpoints of the pattern are dense in the boundary sphere, so that component is trivial. The closed-subgroup theorem for Lie groups now makes $Q$ discrete. A discrete group containing a cocompact lattice has that lattice as a finite-index subgroup; this also follows by reducing elements of $Q$ modulo $\Gamma$ into a compact set of isometries.

The stabiliser of an axis in a torsion-free discrete hyperbolic group is cyclic. Its generator cannot have a proper power equal to $c$, by $\pi(c)=1$. Thus that stabiliser is $C$. A commensurating element preserves the two limit points of $C$, so it stabilises $\ell$; hence $\operatorname{Comm}_\Gamma(C)=C$.
:::

For a torsion-free hyperbolic ambient group, Kapovich proved that every nonelementary subgroup contains a rank-two free subgroup which is malnormal and quasiconvex in the ambient group (Theorem 7.7 in arXiv v1 of {cite}`Kapovich1999`). Here malnormality is required in $Q$, because the isometry supplied by pattern rigidity lies in $Q$, and $Q$ may have torsion. We also require rank four and containment in the height-zero subgroup of $\Gamma$. The following consequence of established hyperbolic-group constructions records these requirements.

:::{prf:lemma}
:label: lem-qo-free-subgroup

With the notation of [](#sec-qo-fixed), there is a quasiconvex free subgroup $P\leq\ker\pi$ of rank four which is malnormal in $Q$.
:::

:::{prf:proof}

Let $\Gamma_0=\operatorname{core}_Q(\Gamma)$ and $N_0=[\Gamma_0,\Gamma_0]$. Then $N_0\lhd Q$ and $N_0\leq\ker\pi$. It is infinite and nonelementary: $\Gamma_0$ is a torsion-free nonabelian cocompact lattice, and the nontrivial normal subgroup $N_0$ has the whole sphere as its limit set. If $N_0$ normalised a finite subgroup $K$ of $Q$, a finite-index subgroup of $N_0$ would centralise $K$. Each element of $K$ would fix the attracting endpoints of all loxodromic elements of that finite-index subgroup of $N_0$. Those endpoints are dense in the sphere, so faithfulness of the boundary action gives $K=1$.

Fix a finite generating set $S$ of $Q$. Its Cayley graph is hyperbolic, and its proper cocompact action is acylindrical. Thus $Q$ is acylindrically hyperbolic, and the preceding paragraph shows that $N_0$ is suitable with respect to $S$ in the sense of (Definition 1.4 of {cite}`Hull2016`): it is nonelementary and normalises no nontrivial finite subgroup. This is the intended reading of the definition, equivalently $K_Q(N_0)=\{1\}$ by (Lemma 5.5 and the discussion on p. 1104 of {cite}`Hull2016`). By (Corollary 5.7 of {cite}`Hull2016`), there are twelve pairwise noncommensurable elements $h_1,\ldots,h_{12}\in N_0$ such that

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
$$ (eq-qo-relative-block-bound)

Even a single nonempty block has distinct endpoints, and this proves that the four $p_j$ freely generate $P$. The same estimate shows that a bounded relative ball meets $P$ in finitely many elements. Thus the $P$-action on $\mathcal C$ is proper. Expanded paths between elements of $P$ stay within distance two of $P$, because their complete-block vertices lie in $P$. Stability of quasigeodesics in the hyperbolic graph $\mathcal C$ consequently makes the orbit $P\cdot1$ quasiconvex.

We next verify geometric separation, in the sense of (Definition 4.40 of {cite}`DahmaniGuirardelOsin2017`). Fix $\varepsilon>0$. Put $R_0=R(\varepsilon+1,4)$, the threshold in (Lemma 4.21(b) of {cite}`DahmaniGuirardelOsin2017`), and take $R_{\mathrm{sep}}=R_0+2(\varepsilon+1)+2$. If $P\cap N_\varepsilon(gP)$ has diameter at least $R_{\mathrm{sep}}$, choose $u_0,u_1\in P$ at distance greater than $R_0+2(\varepsilon+1)$ and $v_0,v_1\in gP$ with $d_{\mathcal C}(u_i,v_i)\leq\varepsilon+1$. Join $u_0$ to $u_1$ and $v_0$ to $v_1$ by expanded reduced words, oriented in that order. Their endpoints are $(\varepsilon+1)$-close and both lengths exceed $R_0$. That lemma gives four consecutive components $a_1,\ldots,a_4$ on the first path connected respectively to four consecutive components $b_1,\ldots,b_4$ on the second, *in the same order*. The ordered factor indices synchronise a complete-block boundary: an ordered pair occurring at a block join never occurs inside a block, including joins of a block with another copy of itself. Indeed, a window of four components either contains a complete triple, or contains an internal pair on each side of a block boundary. Each internal ordered pair determines its triple and its direction, so in either case an intervening vertex is a complete-block boundary on both paths. At that vertex the connector belongs to each of the two distinct cyclic factors on its sides. Their intersection is trivial; hence the two vertices coincide. Reading complete blocks from the initial vertices puts this common vertex in both $P$ and $gP$, and therefore $g\in P$. This proves geometric separation at the basepoint $1$, which suffices by (Remark 4.41 of {cite}`DahmaniGuirardelOsin2017`).

The hypotheses (a)–(c) of (Theorem 4.42 of {cite}`DahmaniGuirardelOsin2017`) now hold for the one-element family $\{P\}$: $Q$ acts isometrically on the hyperbolic space $\mathcal C$, the $P$-orbit is quasiconvex, and the family is geometrically separated. The theorem supplies a relative generating set $X$ of $Q$ with respect to $P$. Since the $P$-action is also proper, its final clause gives $\{P\}\hookrightarrow_h(Q,X)$. This new set $X$ need not be the original set $S$. Almost malnormality (Proposition 4.33(b) of {cite}`DahmaniGuirardelOsin2017`), together with torsion-freeness of $P$, gives malnormality. All the chosen blocks lie in $N_0$, so the construction retains the height-zero constraint.

We also require quasiconvexity in the ordinary metric, rather than merely a relative metric. Since the latter has more edges, the same expanded-word estimate gives

$$
 |W|_S\geq\frac34|W|_{\{p_1,\ldots,p_4\}}-1.
$$

The reverse linear bound follows from the fixed $S$-lengths of the four generators. Thus $P$ is undistorted in $Q$, and hence quasiconvex by stability of quasigeodesics. It is quasiconvex in the finite-index subgroup $\Gamma$ as well. Finally all $p_j$ lie in $N_0\leq\ker\pi$.
:::

Fix a free basis $a,b,t_0,t_1$ of $P$. Let $B=\mathbb Z^3$, with first coordinate generator $z$, and define

$$
 L=\Gamma*_{c=z}B,
 \qquad
 D(H)=L*_H L\quad(H\leq P).
$$ (eq-qo-ambient-L)

All these groups have a fixed finite marking, obtained from the two copies of fixed generators of $L$.

Write $\operatorname{Sub}(P)$ for the closed space of subgroups of $P$ in $2^P$, equipped with the product topology.

:::{prf:lemma}
:label: lem-qo-continuity

With the notation of [](#sec-qo-fixed), the map $H\mapsto D(H)$ from $\operatorname{Sub}(P)$ to that fixed marked-group space is continuous.
:::

:::{prf:proof}

For a fixed word in the generators of the two factors, the normal form theorem for an amalgam decides triviality by finitely many subgroup-membership tests. Evaluate each factor block in the fixed group $L$. Whenever a block is in $H$, transfer that same element into the neighbouring factor and reduce the number of alternating blocks. If no transfer is possible, the remaining alternating normal form is nontrivial, unless it consists of a trivial single block in $L$. The number of transfers is bounded by the initial number of blocks, and each stage tests only the finitely many remaining blocks. Hence the binary decision tree has only finitely many branches. Each test of membership in $H$ is clopen in $\operatorname{Sub}(P)$; an element outside $P$ is never in $H$. Thus every relation-coordinate of $D(H)$ is clopen. No effective word-problem algorithm for the fixed groups is required.
:::

(sec-qo-models)=
## A graph model with disconnected edge fibres

The expanded graph of groups for $D(H)$ is the finite tree

$$
 B_0\ \mathop{-}\limits^{C}\ \Gamma_0
 \ \mathop{-}\limits^{H}\ \Gamma_1
 \ \mathop{-}\limits^{C}\ B_1.
$$ (eq-qo-expanded)

Subscripts here distinguish copies, and do not refer to the normal core used in {prf:ref}`lem-qo-free-subgroup`. Let $T_H$ be its Bass–Serre tree. For each vertex coset $gA$ take an independent copy $V_{gA}$ of $\operatorname{Cay}(A)$, using the fixed generators of $\Gamma$ and the standard generators of $B=\mathbb Z^3$, with points labelled by the elements of $gA$. For each edge coset $gJ$, attach a unit interval between the equally labelled vertices in its two endpoint spaces, for every element of $gJ$. These intervals will be called bridges. Denote the resulting metric graph by $X_H$.

This construction uses no generating set for $H$. The projection $p_H:X_H\to T_H$ collapses vertex spaces and maps each bridge isometrically onto its tree edge. The fibre $E_e$ over an edge midpoint consists of bridge midpoints and separates the two tree sides of $X_H$, although it can be disconnected at every fixed coarse scale. The two endpoint subsets of that bridge family will be called the edge endpoint sets.

:::{prf:lemma}
:label: lem-qo-model-properties

With the notation of [](#sec-qo-fixed) and [](#sec-qo-models), the following statements hold, uniformly over $H\leq P$.

1. $X_H$ is a connected bounded-valence graph on which $D(H)$ acts properly and cocompactly. It is quasi-isometric to $D(H)$, with uniform constants for the fixed markings.
2. Each vertex space is isometrically embedded in $X_H$.
3. Each midpoint edge fibre, with its induced metric, quasi-isometrically embeds in one fixed bounded-valence tree, with uniform constants.
4. There is a $1$-Lipschitz height function $\chi_H:X_H\to\mathbb R$ which is constant on every $H$ endpoint set. Every $C$ endpoint set is an isometric integer line along which height changes by one at each step.
:::

:::{prf:proof}

At a graph vertex there is one bridge for each incident edge type in the finite quotient {eq}`eq-qo-expanded`, as well as finitely many Cayley edges. This proves bounded valence. Left multiplication gives a free action on graph vertices, with finite quotient; it is proper and cocompact. For uniformity, take a base vertex $o$ in the distinguished $\Gamma_0$ space. The four vertex types in {eq}`eq-qo-expanded` have chart distances $0,1,1,2$ from it, so each marked generator moves $o$ by at most five. Conversely, reading labels along a graph path bounds the marking length of its endpoint difference by the path length: Cayley edges read generators and bridges preserve labels. Thus $d_{D(H)}(g,h)\leq d_{X_H}(go,ho)\leq5d_{D(H)}(g,h)$. Every graph vertex is within two of this orbit, and every point of the metric graph is within three. These bounds are independent of $H$.

There is a $1$-Lipschitz retraction onto either distinguished $\Gamma$ space: fold the two $L$ factors and retract each $B$ onto its first coordinate $C$. There is also one onto either distinguished $B$ space: use $\pi$ on both $\Gamma$ groups, the identity on that $B$, and first-coordinate projection on the other $B$. The maps agree on $C$ by construction and on $H$ because the two $\Gamma$ restrictions are the same map. Each generator maps to a generator or to the identity. On $X_H$, apply the homomorphism to labels and send every bridge constantly, since its two labels agree. These maps restrict to the identity on the selected vertex spaces. Translating gives the assertion for every vertex space.

An $H$ midpoint fibre is within a uniformly bounded distance of its endpoint subset, isometric to a translate of $H$ in $\Gamma$. Since the fixed group $P$ is quasiconvex, its induced metric is quasi-isometric to its Cayley-tree metric. For a translate $gH\subseteq gP$, translate back to $H\subseteq P$ and then use the identity identification of $P$ with the vertices of $\operatorname{Cay}(P,\{a,b,t_0,t_1\})$. Restricting this fixed quasi-isometry gives the required embedding for every $H$. Equation {eq}`eq-qo-height-line` supplies it for $C$. A common tree and common constants work for the finitely many types.

Finally, $\pi$ on the $\Gamma$ groups and first-coordinate projection on the $B$ groups agree on the edge groups, giving a homomorphism $D(H)\to\mathbb Z$. Extend it affinely over Cayley edges and constantly over bridges. This is the claimed height function, with the stated behaviour on edge endpoint sets.
:::

We shall use two elementary consequences of the model. If a subset $S$ lies within distance $r$ of two distinct vertex spaces, then it lies within $r+1$ of both endpoint sets of every edge on the tree path between them. Indeed, for each point of $S$, one of its two short paths to the vertex spaces must cross the corresponding midpoint fibre. Also, for any $H$ endpoint set $A$ and any $C$ endpoint line $J$, anywhere in $X_H$,

$$
 \operatorname{diam}\bigl(N_r(A)\cap N_r(J)\bigr)\leq 6r+2.
$$ (eq-qo-height-intersection)

If height equals $k$ on $A$, the points on $J$ contributing to the intersection have heights between $k-2r-1$ and $k+2r+1$. Equation {eq}`eq-qo-height-line` bounds their spread, and the two neighbourhood errors give {eq}`eq-qo-height-intersection`, with harmless rounding of radii. We shall use only that the bound is uniform and linear in $r$.

(sec-qo-vertices)=
## Confinement of vertex spaces

The only coarse-duality input is the following special case of Mosher–Sageev–Whyte's arbitrary-subset nonseparation lemma. We state the quantitative part because uniformity over edge fibres is essential.

:::{prf:lemma} {(Lemma 3.8 of {cite}`MosherSageevWhyte2011`)}
:label: lem-qo-MSW

With the notation of [](#sec-qo-background) and [](#sec-qo-fixed), let $Y$ be $\mathbb H^3$ or $\mathbb R^3$, with a fixed triangulation lifted from the compact quotient $\mathbb H^3/\Gamma$ or $\mathbb R^3/\mathbb Z^3$, respectively, and let $T_*$ be a fixed bounded-valence tree. If $A\subseteq Y$ is uniformly properly equivalent to a subset of $T_*$, then for every $r$ there is $R(r)$ such that all points of $Y\setminus N_r(A)$ at depth greater than $R(r)$ belong to one component of that complement. This component contains points of arbitrarily large depth. The function depends only on the fixed spaces and the uniform properness controls. Moreover, $Y$ itself is not uniformly properly equivalent to a subset of $T_*$.
:::

Here depth means distance from the complement of the open region $Y\setminus N_r(A)$. Uniform proper equivalence means that maps in both directions have distance controls and their compositions are a bounded distance from the identities. Quasi-isometric equivalence with the induced metrics is more than sufficient.

:::{prf:proof}

The lifted triangulations have bounded geometry and bounded mesh. Their CW path metrics are quasi-isometric to the Riemannian metrics: the same group acts properly and cocompactly on both. These uniformly contractible triangulated manifolds are therefore good coarse Poincaré duality spaces of dimension three, while the tree is uniformly contractible of dimension one. Thus the hypotheses of the cited lemma hold. Its statement includes both the nonembedding assertion and arbitrarily deep points; the printed proof concentrates on the duality bound for components. We give that manifold argument with explicit neighbourhoods in Step 1, and verify the other two assertions in Steps 2–3.

*Step 1. Controlled neighbourhoods and duality.*

If $A$ is empty, the assertions about its complement are immediate, so assume $A\ne\varnothing$. For a fixed radius $r$, replace $N_r(A)$ by the closed subcomplex $A_r$ formed from all simplices meeting it. If the mesh bound is $\delta$, then

$$
 N_r(A)\subseteq A_r\subseteq N_{r+\delta}(A).
$$

First fix $r$ and hence $A_r$. Choose nearby points of $A$ at its vertices, apply the given map to the tree, and extend over cells using contractions of bounded tree balls. Next choose $s$ large enough that the resulting proper continuous map $\alpha$ takes values in the subcomplex $B_s$ formed from the closed tree edges meeting the $s$-neighbourhood of the image subset. The tree has bounded valence, so $B_s$ is locally finite. Choose nearby inverse images in $A$ at the vertices of $B_s$ and extend over its edges by geodesic segments in $Y$. Finally choose $r'\geq r$ large enough to contain both the image of this proper continuous map $\beta$ and the pointwise geodesic homotopy from $\beta\alpha$ to the inclusion $\iota:A_r\hookrightarrow Y$. The composite is a bounded distance from $\iota$, so this homotopy is proper and remains in a fixed neighbourhood of $A$; enlarging $r'$ puts the entire homotopy in $A_{r'}$. We thus have proper maps

$$
 A_r\xrightarrow{\alpha}B_s\xrightarrow{\beta}A_{r'},
 \qquad \beta\alpha\simeq_{\mathrm{proper}}\iota.
$$

All enlargement bounds depend only on $r$, the fixed triangulations and the properness controls. No raw metric neighbourhood is being assumed to be a subcomplex.

Cohomology with compact supports is contravariant for proper maps and invariant under proper homotopy. Since the locally finite complex $B_s$ is one-dimensional, $H_c^2(B_s;\mathbb Z)=0$, and

$$
 \iota^*=\alpha^*\beta^*:H_c^2(A_{r'};\mathbb Z)\longrightarrow H_c^2(A_r;\mathbb Z)
$$

factors through this zero group. For a closed locally finite subcomplex $K\subseteq Y\cong\mathbb R^3$, put $K^+=K\cup\{\infty\}\subseteq S^3$. The compact-support identification and Alexander duality give natural isomorphisms

$$
 H_c^2(K;\mathbb Z)\cong\widetilde{\check H}^{\,2}(K^+;\mathbb Z)
 \cong\widetilde H_0(Y\setminus K;\mathbb Z).
$$

Here $\check H$ is Čech cohomology; using it at $K^+$ avoids any local-contractibility assumption at the added point. On the locally finite complex $K$, compactly supported Čech and cellular cohomology agree. The identifications are natural under closed-subcomplex inclusions, as follows from the one-point compactification and the natural compact-set form of Alexander duality; see (§3.3, pp. 244–245 and 254–257 of {cite}`Hatcher2002`). Consequently the inclusion

$$
 \widetilde H_0(Y\setminus A_{r'})\longrightarrow
 \widetilde H_0(Y\setminus A_r)
$$

is zero. Hence all points outside $A_{r'}$, when present, lie in one component of $Y\setminus A_r$, and therefore in one component of $Y\setminus N_r(A)$. The neighbourhood bounds give the asserted function $R(r)$. This is the manifold case of the argument in (Memoir pp. 37–38 of {cite}`MosherSageevWhyte2011`) (pp. 39–40 in arXiv v2), whose general form uses Kapovich–Kleiner's coarse Alexander duality (Theorem 7.5, p. 318 of {cite}`KapovichKleiner2005`).

*Step 2. No uniformly proper map into a tree.*
Neither $\mathbb H^3$ nor $\mathbb R^3$ admits a uniformly proper map $f$ to a tree with an upper distance control. Choose $\lambda_0\geq1$ bounding image distances of source pairs at distance at most one, then choose $R_0$ so that image distance at most $2\lambda_0$ implies source distance at most $R_0$. Let $M_0$ bound image distances of source pairs at distance at most $R_0+2$. Uniform properness and unboundedness permit points $x,y$ with $d(f(x),f(y))>2(M_0+\lambda_0)$. Let $p$ be the midpoint of $[f(x),f(y)]$. Sample any path from $x$ to $y$ in steps of length at most one. The tree polygon joining its image points contains $p$, so some sample $z$ satisfies $d(f(z),p)\leq\lambda_0$. It follows that $x,y$ lie outside the closed ball of radius $R_0+2$ about $z$. The complement of the closed ball of radius $R_0+1$ is path connected in either manifold. Sample a second path there from $x$ to $y$. Some sample $w$ again satisfies $d(f(w),p)\leq\lambda_0$, whence $d(f(w),f(z))\leq2\lambda_0$ and $d(w,z)\leq R_0$, a contradiction. This argument does not require $f$ to be continuous.

*Step 3. Arbitrarily deep points.*
If $A$ were coarsely dense in $Y$, nearest-point choices would extend its map to a uniformly proper map from all of $Y$ to the tree, contradicting Step 2. Thus $d(\,\cdot\,,A)$ is unbounded. Points arbitrarily far from $A$ also have arbitrarily large depth in $Y\setminus N_r(A)$, proving the existence assertion in the lemma.
:::

We may consequently use the arbitrary-subset lemma without a finite-type hypothesis on the edge groups, as anticipated in the remark after (Proposition 3.16 of {cite}`MosherSageevWhyte2011`).

The confinement argument below follows the orientation-to-a-sink method of Papasoglu–Whyte (Lemma 3.2, p. 143 of {cite}`PapasogluWhyte2002`). The separation input here is dimension rather than a growth bound.

:::{prf:proposition}
:label: prop-qo-confinement

With the notation of [](#sec-qo-fixed)–[](#sec-qo-vertices), let $Y$ be either of the two fixed models in {prf:ref}`lem-qo-MSW`. Every quasi-isometric embedding $F:Y\to X_H$ lies within a bounded distance of a unique vertex space. The bound depends only on the constants of $F$ and the fixed data, and not on $H$.
:::

:::{prf:proof}

Suppose $F$ has constants $(\lambda,\epsilon)$, and put $\tau=\lambda+\epsilon+2$. For each midpoint fibre $E$, define

$$
 A_E=\{y\in Y:d(F(y),E)\leq\tau\}.
$$

For $y\in A_E$ choose $b_E(y)\in E$ within $\tau+1$ of $F(y)$, and compose $b_E$ with the uniform tree embedding of {prf:ref}`lem-qo-model-properties`. If that embedding has constants $(\mu,\nu)$, the resulting map $\beta_E$ satisfies

$$
\begin{aligned}
 d(\beta_E(y),\beta_E(y'))
 &\leq\mu\lambda d(y,y')+\mu(\epsilon+2\tau+2)+\nu,\\
 d(\beta_E(y),\beta_E(y'))
 &\geq(\mu\lambda)^{-1}d(y,y')
       -\mu^{-1}(\epsilon+2\tau+2)-\nu.
\end{aligned}
$$

Thus $A_E$ is uniformly properly equivalent to the image of $\beta_E$, with controls independent of $E$ and $H$. Choosing one representative of each image point gives a coarse inverse even if $\beta_E$ is not injective.

For nonempty $A_E$, apply {prf:ref}`lem-qo-MSW` at radius $1$. Increasing its bound by a fixed amount to handle neighbourhood conventions, choose a common $R$ so that all points sufficiently far from $A_E$ lie in a single component $U_E$ of $Y\setminus N_1(A_E)$. There is a common $\Delta$ such that

$$
 d(F(y),E)>\Delta\quad\Longrightarrow\quad y\in U_E;
$$

for example the upper inequality for $F$ permits $\Delta=\lambda(R+3)+\epsilon+\tau+3$ after the preceding enlargement of $R$.

All images of points in $U_E$ lie on the same side of $E$. Join two points of $U_E$ by a path in that component and subdivide it into steps of length at most one. Each sampled image is farther than $\tau$ from $E$, and consecutive images are less than $\tau$ apart. Joining them by short paths in $X_H$ cannot cross $E$. This argument does not assume that $F$ is continuous. If $A_E$ is empty, the same argument applies on all of $Y$.

The image $F(Y)$ has points arbitrarily far from $E$: otherwise bounded-distance projection to $E$ and its tree embedding would uniformly properly equate all of $Y$ to a subset of the tree, contradicting {prf:ref}`lem-qo-MSW`. Here depth on a side of $E$ means distance from $E$ in $X_H$. Hence one side contains image points of arbitrarily large depth, while all image points on the other side are within the same bound $\Delta$ of $E$. Orient the corresponding edge of $T_H$ toward the first side.

No vertex of $T_H$ has two outgoing edges. If it did, a point of $F(Y)$ arbitrarily deep in one outgoing branch would lie on the shallow side of the other edge. A path from that point to the other midpoint fibre crosses the first midpoint fibre, contradicting the bound $\Delta$. There is also no infinite directed ray. A fixed point of $F(Y)$ lies on the shallow side of all sufficiently late edges of such a ray, hence within $\Delta$ of their fibres, whereas the $1$-Lipschitz projection to $T_H$ makes those distances tend to infinity. Following outgoing edges therefore terminates at a sink. The sink is unique, since a path between two sinks would contain a vertex with two outgoing edges.

Let $v$ be this sink. A point on an initial half-bridge incident to $V_v$ is already within $1/2$ of $V_v$. For any other point of $F(Y)$ outside $V_v$, the first edge on the path from $v$ toward its projection points toward $v$, and the point lies on its shallow side. It is therefore within $\Delta$ of that midpoint fibre, and hence within $\Delta+1$ of $V_v$. This proves confinement.

Finally suppose $F(Y)$ lay near distinct vertex spaces $V_v,V_w$. The short-path observation following {prf:ref}`lem-qo-model-properties` would put it near a midpoint fibre on $[v,w]$. The last assertion of {prf:ref}`lem-qo-MSW` again gives a contradiction. This proves uniqueness, for any finite containment bound.
:::

:::{prf:corollary}
:label: cor-qo-vertices

With the notation of [](#sec-qo-fixed)–[](#sec-qo-vertices), A quasi-isometry $f:X_H\to X_K$ induces a bijection $f_\#$ between their vertex spaces, with uniformly bounded Hausdorff distance between $f(V)$ and $f_\#(V)$. It matches $\Gamma$ spaces to $\Gamma$ spaces and $B$ spaces to $B$ spaces.
:::

:::{prf:proof}

Use the uniform quasi-isometries from the vertex spaces to their $\mathbb H^3$ and $\mathbb R^3$ models and apply {prf:ref}`prop-qo-confinement`. Apply it also to a coarse inverse $g$ of $f$. No vertex space is coarsely contained in a distinct vertex space: such containment, together with the midpoint cut, would contradict {prf:ref}`lem-qo-MSW`. Consequently the containments for $gf$ and $fg$ force the two vertex assignments to be inverse bijections. Applying $f$ to the containment furnished by $g$ upgrades containment to a uniform Hausdorff bound. Restrictions to matched spaces are quasi-isometries. Their types agree because bounded-geometry nets in $\mathbb H^3$ have exponential growth and those in $\mathbb R^3$ have polynomial growth.
:::

(sec-qo-reflection)=
## Recovering the variable subgroup

We now separate two recovery problems. The cyclic marker pattern must be preserved with a uniform Hausdorff bound, in order to invoke Schwartz's theorem. Recovery of a particular variable edge coset requires only a finite bound, which may depend on that coset. Keeping these assertions distinct avoids imposing an unnecessary uniformity condition on the infinitely generated subgroups.

:::{prf:lemma}
:label: lem-qo-markers

With the notation of [](#sec-qo-background)–[](#sec-qo-vertices), let $H,K\leq P$ and let $f:X_H\to X_K$ be a quasi-isometry. At every matched pair of $\Gamma$ vertex spaces, $f$ induces a bijection between the incident $C$ endpoint lines, up to finite Hausdorff distance. The Hausdorff bounds are uniform over all such lines and vertices.
:::

:::{prf:proof}

Let $J$ be a $C$ line between a $\Gamma$ vertex $V$ and a $B$ vertex $W$. {prf:ref}`cor-qo-vertices` puts $f(J)$ uniformly close to the distinct matched vertices $V',W'$. The tree path between them contains a $C$ edge because its endpoints have different types. If the first edge at $V'$ were an $H$-type edge, the short-path observation after {prf:ref}`lem-qo-model-properties` would put $f(J)$ uniformly close both to an $H$ endpoint set and to a $C$ endpoint line. Equation {eq}`eq-qo-height-intersection` would then make $f(J)$ bounded, which is impossible. Thus that first edge is a $C$ edge, and $f(J)$ is uniformly close to its endpoint line $J'$ at $V'$.

Nearest-point choices give a quasi-isometric embedding $\mathbb Z\to\mathbb Z$ with uniform constants. Such an embedding is coarsely onto, with a bound determined by the constants. To see this directly, properness forces each tail to tend to an end, and bounded successive jumps prevent a tail from alternating between ends. If the two tails tended to the same end, their bounded jumps would yield arbitrarily distant source points with uniformly close images, contradicting the lower quasi-isometry bound. They therefore tend to opposite ends, and the discrete intermediate-value argument gives coarse surjectivity. Hence $f(J)\mathrel{\sim_c} J'$ with a uniform bound.

Different $C$ cosets in a $\Gamma$ vertex have different coarse classes. By {prf:ref}`lem-qo-pattern-group` their corresponding axes have stabiliser $C$; two axes at finite Hausdorff distance coincide. Applying the same argument to a coarse inverse of $f$ now gives the asserted bijection of full patterns.
:::

:::{prf:lemma}
:label: lem-qo-H-recovery

With the notation of [](#sec-qo-background)–[](#sec-qo-vertices), suppose $H,K\leq P$ are infinitely generated and their $\Gamma$ cosets satisfy {eq}`eq-qo-antichain`. Let $f:X_H\to X_K$ be a quasi-isometry. Identify the distinguished source vertex $V_{\Gamma_0}$ with $\Gamma$ by its labels, and identify its matched vertex $V_{y\Gamma_i}$ with $\Gamma$ by $z\mapsto y^{-1}z$ and the fixed identification $\Gamma_i\cong\Gamma$. The induced quasi-isometry $f_0:\Gamma\to\Gamma$ then satisfies

$$
 f_0(H)\mathrel{\sim_c} gK
$$

for some $g\in\Gamma$.
:::

:::{prf:proof}

Take $V=V_{\Gamma_0}$, so that $H$ is its distinguished variable-edge endpoint set. Let $\mathcal P(V)$ consist of the $\mathrel{\sim_c}$-classes of subsets $S\subseteq V$ such that $S\mathrel{\preccurlyeq_c} W$ for some $\Gamma$ vertex space $W\ne V$, ordered by $\mathrel{\preccurlyeq_c}$. The short-path observation shows that these classes are cofinally represented by the incident $H$ cosets and $C$ lines. Namely the first edge of the path to the other vertex supplies such an endpoint set containing $S$ coarsely.

Each incident $H$ coset belongs to the poset because it is close to the adjacent $\Gamma$ space. Each $C$ line does as well: cross into its $B$ space and then into a different neighbouring $\Gamma$ space along a parallel $C$ coset. The two parallel integer lines in this copy of $\mathbb Z^3$ have finite Hausdorff distance.

By hypothesis there are no proper coarse inclusions between the incident $H$ cosets. There are none between distinct $C$ lines: a one-sided coarse inclusion forces the two corresponding axes to have the same pair of ideal endpoints, hence to coincide, and their stabiliser is $C$ by {prf:ref}`lem-qo-pattern-group`. There are no inclusions between the two kinds, by {eq}`eq-qo-height-intersection`, since every such coset is unbounded. Therefore these incident endpoint classes are exactly the maximal elements of the poset. Among them, the $H$ classes are precisely those which are not coarsely connected: $H$ is infinitely generated, whereas $C$ is cyclic.

Put $V'=f_\#(V)$ and move $f|_V$ a uniform bounded distance into $V'$ to obtain $f_0:V\to V'$. Type preservation in {prf:ref}`cor-qo-vertices` ensures that $f_\#(W)$ is another $\Gamma$ space whenever $W\ne V$ is one. Hence $[S]\mapsto[f_0(S)]$ is a well-defined order-preserving map $\mathcal P(V)\to\mathcal P(V')$, independent of the bounded-distance choices. A coarse inverse induces its inverse, because the two compositions are a bounded distance from the identities. This order-isomorphism preserves maximality and coarse connectedness. Under the specified identification of $V'$ with $\Gamma$, its incident variable-edge endpoint sets are the cosets $gK$. Thus the class of the distinguished endpoint set $H$ maps to the class of some $gK$, as asserted.
:::

:::{prf:theorem} Geometric reflection
:label: thm-qo-reflection

With the notation of [](#sec-qo-background)–[](#sec-qo-vertices), let $H,K\leq P$ be infinitely generated subgroups whose $\Gamma$ cosets satisfy {eq}`eq-qo-antichain`. If $D(H)\mathrel{\approx_{\mathrm{QI}}} D(K)$, then there is $q\in Q$ such that $qHq^{-1}$ and $K$ are commensurable as subgroups of $Q$.
:::

:::{prf:proof}

Pass to the models $X_H,X_K$ and choose a quasi-isometry between them. At a matched pair of $\Gamma$ vertices, {prf:ref}`lem-qo-markers` and {prf:ref}`lem-qo-H-recovery` give a quasi-isometry $f_0:\Gamma\to\Gamma$ preserving the cyclic coset pattern uniformly and sending $H$ a finite Hausdorff distance from some $gK$.

Transport $f_0$ to a quasi-isometry $F:\mathbb H^3\to\mathbb H^3$ by orbit quasi-isometries based at a point $o\in\ell$. Each cyclic coset orbit has a uniform Hausdorff distance from its axis. Hence $F$ induces a bijection $\theta:\mathcal J\to\mathcal J$ with uniform Hausdorff error on all axes. If $\rho(J,J')$ denotes the infimum of distances between points on two lines, the quasi-isometry inequalities and these uniform errors give one function $p:\mathbb N\to\mathbb N$ such that, for every $n\in\mathbb N$,

$$
\begin{aligned}
 \rho(J,J')\leq n&\quad\Longrightarrow\quad \rho(\theta(J),\theta(J'))\leq p(n),\\
 \rho(\theta(J),\theta(J'))\leq n&\quad\Longrightarrow\quad \rho(J,J')\leq p(n).
\end{aligned}
$$
 Thus $\theta$ is uniformly proper in the sense of (§1.1 of {cite}`Schwartz1997`). All hypotheses of (Theorem 1.1, pp. 177–178 of {cite}`Schwartz1997`) are satisfied. The dimension is three. The pattern is symmetric: its full symmetry group $Q$ is a cocompact lattice, each axis stabiliser acts cocompactly because it contains a conjugate of $C$, and there is a single $Q$-orbit of axes. The full pattern has bounded geometry in Schwartz's sense, since the coarsely dense $\Gamma$ orbit of $o$ lies in its union. The bijection $\theta$ is uniformly proper by the common control just established. His theorem therefore supplies an isometry $q_0\in Q$ inducing $\theta$.

We check that $F$ is a bounded distance from $q_0$; this does not follow merely by choosing an ordering of each axis's two endpoints. The boundary homeomorphism

$$
 h=(\partial q_0)^{-1}\circ\partial F
$$

preserves each *unordered* endpoint pair of a pattern axis. Given a loxodromic $\gamma\in\Gamma$, choose an axis of the pattern whose two endpoints avoid the repelling fixed point $\gamma^-$. Under $\gamma^n$ both endpoints tend to $\gamma^+$. Since $h$ preserves each translated pair, continuity forces $h(\gamma^+)=\gamma^+$. Such attracting fixed points are dense in the sphere, so $h$ is the identity. Quasi-isometries of $\mathbb H^3$ with the same boundary map have bounded distance: stability of quasigeodesics puts the image of each geodesic near the geodesic with the prescribed endpoints, and two uniformly transverse geodesics through a point give a uniform bound on its displacement. Hence $F$ and $q_0$ have bounded distance.

It follows that $q_0(Ho)\mathrel{\sim_c} g(Ko)$ in $\mathbb H^3$. The proper cocompact action of $Q$ converts this into $q_0H\mathrel{\sim_c} gK$ in an ordinary word metric on $Q$. Put $q=g^{-1}q_0$. Then $qH\mathrel{\sim_c} K$, and right multiplication by $q^{-1}$ shows $qHq^{-1}\mathrel{\sim_c} K$. {prf:ref}`lem-qo-coarse-index` yields the asserted commensurability.
:::

(sec-qo-gluing)=
## Balanced finite-index changes of the edge group

For the $E_1$ reduction we need a converse in a particular algebraic situation. Equality of the two finite indices will match the incident edge multiplicities, while exact left translations on vertex spaces keep the metric errors uniform. The following elementary gluing lemma supplies this converse without a finite-generation assumption on the edge subgroups.

Recursive matching of vertex spaces has predecessors in the gluing argument of Papasoglu and Whyte for groups with infinitely many ends (Lemma 1.1 of {cite}`PapasogluWhyte2002`). We prove the required gluing statement directly, with both bridge estimates and the prescribed incoming-edge constraint made explicit.

:::{prf:lemma}
:label: lem-qo-balanced

Let $L$ be a finitely generated group and let $H,K\leq M\leq L$ satisfy

$$
 [M:H]=[M:K]<\infty.
$$

Then $L*_H L$ and $L*_K L$ are quasi-isometric. No finite-generation or normality assumption is imposed on $H,K,M$.
:::

:::{prf:proof}

Use the bridge models over the Bass–Serre trees of these two doubles, now with vertex spaces copies of $\operatorname{Cay}(L)$. Root both trees and match their roots. In a vertex chart, an edge labelled by a coset $pH$ has bridges from $ph$ in that chart to $h$ in a child chart, for every $h\in H$. Choose the child chart using the representative $p$. The analogous convention holds for $K$.

We recursively construct a tree isomorphism and a map on each matched pair of vertex charts of the form

$$
 f_v(z)=t_vz.
$$

At the roots take $t_v=1$. Suppose a pair of vertices has been matched. Partition its translated source cosets $t_vpH$ and its target cosets into blocks over left $M$ cosets in $L$. Every block has the same finite number $[M:H]=[M:K]$ of cosets on each side, so match them bijectively. At a nonroot vertex the incoming cosets in its charts are $H$ and $K$. Inductively $t_v\in M$, so the translated incoming source coset $t_vH$ and incoming target coset $K$ lie in the same block. We can therefore require that their already prescribed matching be retained. All other matched cosets specify new matched children, with no conflict because the underlying graphs are trees.

For a source child attached at $pH$, choose a representative $q$ for its matched target coset. Being in the same $M$ block means that

$$
 q=t_vpm\quad\text{for some }m\in M.
$$

Use $p,q$ as the child-chart representatives and define the child translation by $t_w=m^{-1}$. This preserves the induction condition $t_w\in M$. The recursion matches every vertex and every incident edge, including incoming edges, so defines a tree isomorphism. On the disjoint union of vertex sets it gives a bijection, and each local map is a Cayley-graph isometry.

To obtain uniform bridge bounds, choose finite sets of right-coset representatives with

$$
 M=\bigcup_{r\in\mathcal R_H}Hr
   =\bigcup_{s\in\mathcal R_K}Ks,
 \qquad
 R_H=\max_{r\in\mathcal R_H}|r|_L,
 \quad R_K=\max_{s\in\mathcal R_K}|s|_L.
$$

Left invariance gives $d_L(hr,h)=|r|_L$ and $d_L(ks,k)=|s|_L$. Thus every element of $M$ is within $R_H$ of $H$ and within $R_K$ of $K$, without any normality assumption. The image endpoints of a source bridge with coordinate $h\in H$ are

$$
 t_vph=q(m^{-1}h)
 \quad\text{and}\quad m^{-1}h.
$$

Their common target edge coordinate $m^{-1}h$ belongs to $M$. Move it a distance at most $R_K$ to an element of $K$, cross the corresponding target bridge, and move back. Thus the endpoints are at distance at most $2R_K+1$.

Conversely the endpoints of a target bridge with coordinate $k\in K$ pull back to

$$
 pmk\quad\text{and}\quad mk.
$$

Their common source coordinate $mk$ lies in $M$, so the source distance is at most $2R_H+1$. Consequently the vertex bijection and its inverse are Lipschitz for the path metrics, with constants independent of the depth of the vertex in the tree. It is therefore a bilipschitz equivalence of graph vertex sets. The proper cocompact actions identify these bridge graphs with the doubles up to quasi-isometry, proving the lemma.
:::

The lemma deliberately assumes a common finite-index overgroup and equality of the two indices. The proof does not require a quasi-isometry theorem for arbitrary commensurable edge changes. In particular, it does not use the natural quotient between two doubles as a proposed quasi-isometry.

(sec-qo-shift)=
## The full-shift reduction

Gao's coding sends an infinite subset $A$ of a countable group $G$ to $\langle gtg^{-1}:g\in A\rangle\leq G*\langle t\rangle$, where $\langle t\rangle$ is nontrivial cyclic, and reflects subset shift by subgroup conjugacy (Lemma 2, pp. 654–656 of {cite}`Gao2000`). It gives a shorter proof of the subgroup-conjugacy universality theorem of Thomas and Veličković (Theorem 7, p. 371 of {cite}`ThomasVelickovic1999`). We use the selected-basis mechanism with two choices over each coordinate. The extra requirement is that even a one-sided finite-index intersection reflect the shift orbit, as needed for geometric reflection.

Write $P=F(a,b,t_0,t_1)$ as in [](#sec-qo-fixed), and put $U=\langle a,b\rangle$. Let $N$ be the kernel of the retraction $P\to U$ killing $t_0,t_1$. The free-product normal form, or Schreier rewriting, gives a free basis

$$
 b_{g,i}=gt_ig^{-1}
 \qquad(g\in U,\ i\in\{0,1\})
$$

of $N$, and $P=N\rtimes U$. For $x\in2^U$, set

$$
 H_x=\langle b_{g,x(g)}:g\in U\rangle.
$$ (eq-qo-shift-code)

These are infinite-rank free groups, and

$$
 uH_xu^{-1}=H_{u\cdot x}\qquad(u\in U).
$$ (eq-qo-shift-equivariance)

For a fixed element of $N$, membership in $H_x$ says that each basis letter occurring in its reduced word is selected by $x$. It therefore depends on finitely many coordinates. Elements outside $N$ never belong to $H_x$, so the map $x\mapsto H_x$ is continuous in $\operatorname{Sub}(P)$.

:::{prf:lemma}
:label: lem-qo-basis-intersection

Let $V,W$ be subsets of a free basis of a free group $N$, and write $J(V)=\langle V\rangle$. If

$$
 J(V)\cap nJ(W)n^{-1}\ne\{1\},
$$

then $n\in J(V)J(W)$. Writing $n=vw$ with $v\in J(V)$ and $w\in J(W)$, the intersection is $vJ(V\cap W)v^{-1}$. A subgroup generated by a proper subset of a free basis has infinite index in the group generated by the full basis.
:::

:::{prf:proof}

Choose a shortest reduced representative $d$ of the double coset $J(V)nJ(W)$. If $d$ is nonempty, its first letter does not belong to $V^{\pm1}$ and its last letter does not belong to $W^{\pm1}$. For any nonidentity $w\in J(W)$, the word $dwd^{-1}$ has no cancellation at the two displayed joins and begins outside $V^{\pm1}$. It cannot belong to $J(V)$. Thus a nontrivial intersection forces $d$ to be empty, giving the asserted factorisation of $n$. Intersecting the two basis-generated subgroups now gives the formula. Finally a missing basis element can be sent to $1\in\mathbb Z$, with all retained elements sent to zero; the kernel containing the smaller subgroup has infinite index.
:::

:::{prf:lemma}
:label: lem-qo-shift-algebra

With the notation of [](#sec-qo-fixed) and [](#sec-qo-shift), if $p=nu\in P=N\rtimes U$ and either of the indices

$$
 [pH_xp^{-1}:pH_xp^{-1}\cap H_y],
 \qquad
 [H_y:pH_xp^{-1}\cap H_y]
$$

is finite, then $y=u\cdot x$, $n\in H_y$, and $pH_xp^{-1}=H_y$.
The same finite-index condition with a conjugator in $Q$ implies that $x$ and $y$ are in the same $U$ orbit.
:::

:::{prf:proof}

Both selected-basis subgroups have infinite rank. Thus a finite-index intersection on either side is nontrivial, and {prf:ref}`lem-qo-basis-intersection` applies to the selected sets corresponding to $y$ and $u\cdot x$. Finite index on either side forces an inclusion of one selected set in the other. Each set contains exactly one of $b_{g,0},b_{g,1}$ for every $g$, so inclusion forces equality. The double-coset condition then gives $n\in H_y$, proving the first assertion.

For a conjugator $q\in Q$, either finite index makes the intersection infinite. It is contained in $qPq^{-1}\cap P$, so malnormality of $P$ forces $q\in P$. Apply the first assertion.
:::

:::{prf:proof}

*Proof of the first assertion of {prf:ref}`thm-qo-continuous`.* Taking $y=x$ and using {prf:ref}`lem-qo-coarse-index` shows that the $\Gamma$ cosets of each $H_x$ satisfy {eq}`eq-qo-antichain`. Indeed left translation and the bounded displacement of right multiplication turn a coarse inclusion of cosets into a one-sided finite-index intersection between $H_x$ and a conjugate $qH_xq^{-1}$, with $q\in\Gamma\leq Q$. This intersection is infinite, so malnormality of $P$ first forces $q\in P$. The first assertion of {prf:ref}`lem-qo-shift-algebra`, with $y=x$, then gives $qH_xq^{-1}=H_x$, and {prf:ref}`lem-qo-coarse-index` gives the required finite Hausdorff distance.

Define

$$
 \Phi(x)=D(H_x).
$$

It is continuous by {prf:ref}`lem-qo-continuity`. If $y=u\cdot x$, conjugation by $u$ on each entire $L$ factor gives an isomorphism $D(H_x)\to D(H_y)$, by {eq}`eq-qo-shift-equivariance`. An isomorphism of finitely generated groups is a quasi-isometry. Conversely, if these doubles are quasi-isometric, {prf:ref}`thm-qo-reflection` supplies a conjugator in $Q$ making $H_x$ and $H_y$ commensurable. {prf:ref}`lem-qo-shift-algebra` yields $x\mathrel E_\infty y$. This proves the first assertion of {prf:ref}`thm-qo-continuous`.
:::

(sec-qo-E1)=
## A normalised commensurability code for $E_1$

We adapt Thomas's coding of eventual equality by central quotients (§3 of {cite}`Thomas2003BLMS`), reused in (Lemma 5.7 and Theorem 5.6 of {cite}`Thomas2008`). Our version uses normalised binary characters, and the central extension it needs has an elementary construction. Let

$$
 A=\bigoplus_{i\in\mathbb Z}\mathbb Z e_i,
 \qquad Z=\bigoplus_{k\geq1}\mathbb Z\zeta_k,
$$

and define the bilinear map $\beta:A\times A\to Z$ by

$$
 \beta(e_i,e_j)=
 \begin{cases}\zeta_{j-i},&i<j,\\0,&i\geq j.\end{cases}
$$

Give $\mathcal N=A\times Z$ the multiplication

$$
 (u,z)(v,z')=(u+v,z+z'+\beta(u,v)).
$$

Bilinearity gives, for $u,v,w\in A$, the cocycle identity
$\beta(u,v)+\beta(u+v,w)=\beta(v,w)+\beta(u,v+w)$, so this multiplication is associative. Its identity is $(0,0)$ and the inverse of $(u,z)$ is $(-u,-z+\beta(u,u))$. The subgroup $\{0\}\times Z$ is visibly central and free abelian of countably infinite rank.

The shift $e_i\mapsto e_{i+1}$ preserves $\beta$ and fixes $Z$, so it defines an automorphism of $\mathcal N$. Form $T=\mathcal N\rtimes\langle s\rangle$ using this shift, and put $u_i=(e_i,0)$. Then $su_is^{-1}=u_{i+1}$ and, for $i<j$,

$$
 u_i u_j u_i^{-1}u_j^{-1}=(0,\zeta_{j-i}).
$$

Consequently $s,u_0$ generate $T$: their conjugates give all the $u_i$, their commutators give every $\zeta_k$, and these generate $\mathcal N$ together with $s$. We have the central extension

$$
 1\longrightarrow Z\longrightarrow T\longrightarrow
 G=A\rtimes\mathbb Z\cong\mathbb Z\wr\mathbb Z\longrightarrow1.
$$ (eq-qo-central-extension)

In particular $G$ is infinite. These are all the properties of the extension used below.

Reindex a basis of $Z$ as $\{r_{n,j}:n,j\in\mathbb N\}$. For $x=(x_n)\in(2^\mathbb N)^\mathbb N$, define a character on each row by

$$
\begin{aligned}
 \chi_{x,n}:\bigoplus_{j\in\mathbb N}\mathbb Z r_{n,j}&\longrightarrow\mathbb Z/2\mathbb Z,\\
 \chi_{x,n}(r_{n,0})&=1,\\
 \chi_{x,n}(r_{n,j+1})&=x_n(j).
\end{aligned}
$$

Set

$$
 Z_x=\bigoplus_{n\in\mathbb N}\ker\chi_{x,n},
 \qquad
 K_x=\eta^{-1}(Z_x),
$$ (eq-qo-normal-code)

where $\eta:P\to T$ is the epimorphism sending $a$ to $s$, $b$ to $u_0$, and $t_0,t_1$ to the identity. The fixed coefficient $1$ distinguishes this normalisation from an arbitrary binary character. It makes every row surjective and forces distinct binary rows to contribute equal indices on both sides.

:::{prf:lemma}
:label: lem-qo-normal-code

With the notation of [](#sec-qo-background), [](#sec-qo-fixed) and [](#sec-qo-E1), the map $x\mapsto K_x$ is continuous, and each $K_x$ is a nontrivial infinitely generated normal subgroup of infinite index in $P$. Let $m$ denote the number of rows in which $x$ and $y$ differ, with $m=\infty$ if there are infinitely many. Then

$$
 [K_x:K_x\cap K_y]=[K_y:K_x\cap K_y]
 =\begin{cases}
 2^m,&m<\infty,\\
 \aleph_0,&m=\infty.
 \end{cases}
$$ (eq-qo-balanced-index)

Thus $K_x$ and $K_y$ are commensurable if and only if $x\mathrel E_1y$. In that case

$$
 M=K_xK_y\leq P,
 \qquad [M:K_x]=[M:K_y]<\infty.
$$ (eq-qo-common-overgroup)
:::

:::{prf:proof}

Since $Z_x$ is central in $T$, its preimage is normal. It contains the nonidentity element $t_0$, and $P/K_x$ surjects onto the infinite group $G$, proving nontriviality and infinite index. A nontrivial normal subgroup of infinite index in a finite-rank nonabelian free group has infinite rank. For completeness, its Schreier graph is a regular cover of a finite rose. A nontrivial cyclically reduced normal-subgroup word gives a closed reduced loop at every vertex, by normality. Hence every vertex lies in the core. Finite generation would make that core finite, so the cover would have finitely many vertices, contradicting infinite index.

For fixed $w\in P$, if $\eta(w)\notin Z$ then $w\notin K_x$ for all $x$. Otherwise $\eta(w)$ is a finite integral linear combination of the displayed basis elements. Membership in $Z_x$ is determined by finitely many parity conditions involving finitely many binary coordinates. This is a clopen condition, proving continuity.

In a fixed row, equal binary sequences give equal characters. If $x_n\ne y_n$, the joint map

$$
 (\chi_{x,n},\chi_{y,n}):
 \bigoplus_j\mathbb Z r_{n,j}\longrightarrow(\mathbb Z/2\mathbb Z)^2
$$

is onto: $r_{n,0}$ maps to $(1,1)$, and a coordinate at which the sequences differ maps to $(1,0)$ or $(0,1)$. These two images generate $(\mathbb Z/2\mathbb Z)^2$, so the common kernel has index two in either single kernel. The rows are direct summands. If $m<\infty$, their indices multiply to $2^m$. If $m=\infty$, finite subcollections give arbitrarily large finite lower bounds, so the indices are infinite. Pulling back through the common epimorphism $\eta$ preserves the indices. Since $K_x$ and $K_y$ are countable, the infinite indices are $\aleph_0$, proving {eq}`eq-qo-balanced-index`. Normality makes $K_xK_y$ a subgroup, and the usual product-quotient identifications give

$$
 [K_xK_y:K_x]=[K_y:K_x\cap K_y],
 \qquad
 [K_xK_y:K_y]=[K_x:K_x\cap K_y].
$$

This proves {eq}`eq-qo-common-overgroup`.
:::

:::{prf:lemma}
:label: lem-qo-normal-reflection

With the notation of [](#sec-qo-background), [](#sec-qo-fixed) and [](#sec-qo-E1), the $\Gamma$ cosets of each $K_x$ satisfy {eq}`eq-qo-antichain`. If $q\in Q$ and $qK_xq^{-1}$ is commensurable with $K_y$, then $x\mathrel E_1y$.
:::

:::{prf:proof}

Any one-sided finite-index intersection between $qK_xq^{-1}$ and $K_y$ is infinite. Malnormality of $P$ therefore forces $q\in P$. Normality then gives $qK_xq^{-1}=K_x$. For $y=x$ this proves the coset antichain property by {prf:ref}`lem-qo-coarse-index`, just as in [](#sec-qo-shift). For general $y$, commensurability and {eq}`eq-qo-balanced-index` give $x\mathrel E_1y$.
:::

:::{prf:proof}

*Proof of the second assertion of {prf:ref}`thm-qo-continuous`.* Define

$$
 \Psi(x)=D(K_x).
$$

This map is continuous. If $x\mathrel E_1y$, equations {eq}`eq-qo-common-overgroup` and {prf:ref}`lem-qo-balanced`, applied inside the fixed group $L$, give $D(K_x)\mathrel{\approx_{\mathrm{QI}}} D(K_y)$. Conversely, {prf:ref}`thm-qo-reflection` and {prf:ref}`lem-qo-normal-reflection` turn any such quasi-isometry into $x\mathrel E_1y$. This proves the second assertion of {prf:ref}`thm-qo-continuous`. The two constructions use the same $L$ and the same output marking, so their target dimension $d$ is common.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-qo-main`.* Since $\cong_{\mathrm{fg}}$ is a countable Borel relation, it reduces to $E_\infty$. Composition with $\Phi$ gives $\mathord{\cong_{\mathrm{fg}}}\mathrel{\le_B}\mathord{\mathrel{\approx_{\mathrm{QI}}}}$. If $\mathord{\mathrel{\approx_{\mathrm{QI}}}}\mathrel{\le_B}\mathord{\cong_{\mathrm{fg}}}$, composition with $\Psi$ would give $E_1\mathrel{\le_B}\mathord{\cong_{\mathrm{fg}}}\mathrel{\le_B} E_\infty$. This contradicts (Theorem 4.2 of {cite}`KechrisLouveau1997`), since $E_\infty$ is the orbit relation of the countable discrete, hence Polish, group $U$. The same theorem excludes $E_1$ from the orbit relation of every Borel Polish-group action, so composition with $\Psi$ gives the stronger final assertion.
:::

(sec-qo-consequences)=
## Consequences and the remaining comparisons

The $E_1$ lower bound gives an immediate answer to the isomorphism-class selection question accompanying Thomas's complexity conjectures. Thomas stated this as Conjecture 4.1 in (§4, p. 907 of {cite}`Thomas2009`), and repeated it as Conjecture 2.6 in {cite}`Thomas2026`. The following corollary formalises that selection question.

:::{prf:corollary}
:label: cor-qo-nonselection

With the notation of [](#sec-qo-main-results), there is no Borel map $\sigma:\mathcal G\to\mathcal G$ such that

$$
 \sigma(G)\mathrel{\approx_{\mathrm{QI}}} G
 \quad\text{for all }G,
 \qquad
 G\mathrel{\approx_{\mathrm{QI}}} H\Longrightarrow\sigma(G)\cong_{\mathrm{fg}}\sigma(H).
$$
:::

:::{prf:proof}

Such a map would be a reduction from quasi-isometry to isomorphism. The forward implication is assumed; the reverse follows because isomorphic outputs are quasi-isometric and each output is quasi-isometric to its input. This contradicts {prf:ref}`thm-qo-main`.
:::

This proves the cited nonselection conjecture. More generally, the main theorem rules out classification by the orbit relation of any Borel Polish-group action, including isomorphism of countable structures. It does not settle the stronger question of choosing a virtual-isomorphism class inside each quasi-isometry class (Conjecture 4.2 of {cite}`Thomas2009`; Conjecture 2.5 of {cite}`Thomas2026`).
