(sec-exactness-amenability-groupoids)=
# Exactness and amenability at infinity for groupoids

For a discrete group, three conditions coincide: the reduced group C*-algebra is
exact, reduced crossed products preserve equivariant short exact sequences, and the
group acts amenably on a compact space. For a locally compact groupoid $G$
([](#sec-topological-groupoids)) the three become C*-exactness, that is,
exactness of $C^*_{\mathrm{r}}(G)$, Kirchberg–Wassermann exactness and amenability
at infinity ({prf:ref}`def-gex-exact` and {prf:ref}`def-gex-amenable-at-infinity`).
Amenability at infinity implies KW-exactness, which implies C*-exactness
(Propositions 9.1 and 9.2 of {cite}`AnantharamanDelaroche2026`). Anantharaman-Delaroche
proved the converses for inner amenable étale groupoids
(Theorem 10.8 of {cite}`AnantharamanDelaroche2026`), and asked in 2016 whether
C*-exactness implies KW-exactness and whether KW-exactness implies amenability at
infinity (Section 9(3), p. 49 of {cite}`AnantharamanDelaroche2016`). The results of this
section, from a preprint of LogicArtificialis posted on Zenodo
{cite}`LupiniExactness2026`, answer both questions for second-countable étale
groupoids: all three conditions are equivalent, and equivalent to exactness of the
reduced algebra of any one twist ({prf:ref}`cor-gex-exactness-equivalences`).
Consequently an exact étale groupoid with the weak containment property is amenable,
and an étale groupoid with compact unit space is exact exactly when it acts amenably
on its Furstenberg boundary. Amenability at infinity, and its strong form, pass to
extensions whose kernel and quotient have them. Finally, exactness of the fibres does
not make an étale group bundle exact, even when the bundle is inner exact: this
answers negatively a question of LaLonde
(Question 3, p. 27 of the author version of {cite}`LaLonde2020`). The preprint has not been
refereed; its proofs are reproduced in
[](#sec-proofs-exactness-amenability-groupoids).

Throughout this section, locally compact groupoids are Hausdorff, with open range
and source maps.

:::{prf:definition} Haar systems, full and reduced C*-algebras
:label: def-gex-haar-system

Let $G$ be a locally compact Hausdorff groupoid, and write $G^x=r^{-1}(x)$ for a
unit $x$. A (left) *Haar system* on $G$ is a family $(\lambda^x)_{x\in G^{(0)}}$
of Radon measures, $\lambda^x$ on $G$ with support exactly $G^x$, such that
$x\mapsto\int f\,d\lambda^x$ is continuous for every $f\in C_c(G)$ and
$\int f(\gamma\gamma_1)\,d\lambda^{s(\gamma)}(\gamma_1)=\int f(\gamma_1)\,d\lambda^{r(\gamma)}(\gamma_1)$
for every $\gamma\in G$ and $f\in C_c(G)$
(Definition 1.2 of {cite}`AnantharamanDelaroche2026`). An étale groupoid has the Haar
system of counting measures. With a Haar system, $C_c(G)$ is a $*$-algebra under
convolution. The *full C*-algebra* $C^*(G)$ is the enveloping C*-algebra of the
completion of $C_c(G)$ for the norm $\|f\|_I$, the larger of
$\sup_x\int|f|\,d\lambda^x$ and $\sup_x\int|f(\gamma^{-1})|\,d\lambda^x(\gamma)$, and
the *reduced C*-algebra* $C^*_{\mathrm{r}}(G)$ is its image under the regular
representation, whose norm is the supremum of the norms of the representations on
the spaces $L^2(G^x,\lambda^x)$ (Section 7.1 of {cite}`AnantharamanDelaroche2026`). For an étale
groupoid, $C^*_{\mathrm{r}}(G)$ is the reduced C*-algebra of the trivial twist
({prf:ref}`def-twist`). The groupoid has the *weak containment property*
if the canonical surjection $C^*(G)\to C^*_{\mathrm{r}}(G)$ is injective
(Definition 11.1 of {cite}`AnantharamanDelaroche2026`).
:::

:::{prf:definition} Amenable groupoids and amenable actions
:label: def-gex-amenable

Let $G$ be a locally compact Hausdorff groupoid with unit space $X$. It is
*amenable* if there is a net $(m_i)$ of families $m_i=(m_i^x)_{x\in X}$ of
probability measures, $m_i^x$ on $G^x$, such that $x\mapsto\int f\,dm_i^x$ is
continuous for every $f\in C_c(G)$ and
$\|\gamma m_i^{s(\gamma)}-m_i^{r(\gamma)}\|_1\to0$ uniformly on the compact subsets of
$G$, where $\gamma m$ is the image of a measure $m$ on $G^{s(\gamma)}$ under left
translation by $\gamma$ (Definition 4.1 of {cite}`AnantharamanDelaroche2026`). A
*left $G$-space* is a locally compact Hausdorff space $Y$ with a continuous
*anchor* $p\colon Y\to X$ and a continuous action $(g,y)\mapsto gy$, defined when
$s(g)=p(y)$, with $p(gy)=r(g)$, $p(y)y=y$ and $g(hy)=(gh)y$
(Definition 1.4 of {cite}`AnantharamanDelaroche2026`). Its *transformation groupoid* is

$$
Y\rtimes G=\{(y,g):p(y)=r(g)\},\qquad r(y,g)=y,\qquad s(y,g)=g^{-1}y,
$$

with $(y,g)(g^{-1}y,h)=(y,gh)$ and unit space $Y$; thus $(y,g)$ is an arrow from
$g^{-1}y$ to $y$, whereas the arrow $(x,h)$ of {prf:ref}`ex-groupoids` goes from $x$
to $hx$. The action is *amenable* if $Y\rtimes G$ is amenable
(Section 2.1 of {cite}`LupiniExactness2026`).
:::

:::{prf:definition} Amenability at infinity
:label: def-gex-amenable-at-infinity

A locally compact Hausdorff groupoid $G$ is *amenable at infinity* if it has an
amenable action on a second-countable locally compact Hausdorff space $Y$ whose
anchor $p\colon Y\to G^{(0)}$ is proper and surjective; the anchor need not be open.
It is *strongly amenable at infinity* if, in addition, the anchor of such a
space can be chosen to have a continuous, not necessarily equivariant, section
(Definition 6.1 of {cite}`AnantharamanDelaroche2026`),
Section 1 of {cite}`LupiniExactness2026`. For an étale groupoid $G$, the
*fibrewise Stone–Čech compactification* $\beta_rG$ of the range map is a
$G$-space with proper anchor, which contains $G$ and need not be second countable
(Section 3 and Appendix A of {cite}`AnantharamanDelaroche2026`).
:::

:::{prf:definition} Exactness
:label: def-gex-exact

A C*-algebra $A$ is *exact* if for every short exact sequence
$0\to J\to B\to B/J\to0$ of C*-algebras the sequence

$$
0\longrightarrow A\otimes_{\min}J\longrightarrow A\otimes_{\min}B
\longrightarrow A\otimes_{\min}(B/J)\longrightarrow0
$$

is exact (Definition 8.1 of {cite}`AnantharamanDelaroche2026`). A locally compact
Hausdorff groupoid $G$ with a Haar system is *C*-exact* if
$C^*_{\mathrm{r}}(G)$ is exact, and *Kirchberg–Wassermann exact*, or
*KW-exact*, if for every $G$-equivariant exact sequence
$0\to I\to A\to B\to0$ of $G$-C*-algebras the sequence
$0\to C^*_{\mathrm{r}}(G,I)\to C^*_{\mathrm{r}}(G,A)\to C^*_{\mathrm{r}}(G,B)\to0$ of
reduced crossed products is exact
(Section 7.3 and Definition 8.3 of {cite}`AnantharamanDelaroche2026`); for a locally
compact group these are the reduced crossed products of
{prf:ref}`def-reduced-crossed-product`.
The groupoid is *inner exact* if for every invariant open set
$U\subseteq G^{(0)}$, with $F=G^{(0)}\setminus U$, the sequence

$$
0\longrightarrow C^*_{\mathrm{r}}(G|_U)\longrightarrow C^*_{\mathrm{r}}(G)
\longrightarrow C^*_{\mathrm{r}}(G|_F)\longrightarrow0
$$

given by extension by zero and restriction is exact
(Definition 8.5 of {cite}`AnantharamanDelaroche2026`); KW-exact groupoids are inner exact.
:::

:::{prf:definition} Strongly surjective homomorphisms
:label: def-gex-strongly-surjective

A continuous homomorphism $c\colon G\to H$ of locally compact groupoids is
*strongly surjective* if its restriction $c^{(0)}$ to the unit spaces is onto
and the map

$$
(r,c)\colon G\longrightarrow G^{(0)}*_{c^{(0)},r}H=\{(x,h):c^{(0)}(x)=r(h)\}
$$

is an open surjection; surjectivity on arrows alone does not suffice. Its
*kernel* is the closed wide subgroupoid $\ker c=c^{-1}(H^{(0)})$ of $G$
(Definitions 1.25 and 1.27 of {cite}`AnantharamanDelaroche2026`).
:::

:::{prf:theorem} LogicArtificialis {cite}`LupiniExactness2026`
:label: thm-gex-general-etale-exactness

Let $G$ be a second-countable locally compact Hausdorff étale groupoid. If
$C_r^*(G)$ is exact, then $G$ admits an amenable action on a second-countable locally
compact Hausdorff space with proper open surjective anchor admitting a continuous
section. In particular, $G$ is strongly amenable at infinity and KW-exact
(Theorem 1.1 of {cite}`LupiniExactness2026`).
:::

*Proof summary.* Nishikawa's partial-translation criterion relates exactness to
property A (Theorem A and Proposition 19 of {cite}`Nishikawa2025`). In an étale groupoid
the characteristic functions of bisections need not lie in $C^*_{\mathrm{r}}(G)$, so
they are replaced by continuous contractions that agree locally with the
translations; two controlled graphs keep a ghost operator in a smaller Roe algebra
and the contractions in a larger one, and exactness gives property A of the range
fibres, uniformly on compact sets. The admissible kernels on the range fibres then
form a fibre space with proper anchor; a perturbation to kernels with strict margins
and an interpolation between nearby fibres make the anchor open, and a continuous
selection of probabilities gives the section. The proof is in
[](#sec-gex-range-fibers).

:::{prf:theorem} LogicArtificialis {cite}`LupiniExactness2026`
:label: thm-gex-twisted-exactness

Let $G$ be a second-countable locally compact Hausdorff étale groupoid and $L\to G$
a Fell line bundle, that is, the line bundle of a twist over $G$
({prf:ref}`def-twist`), with reduced C*-algebra $C^*_{\mathrm{r}}(G,L)$. If
$C^*_{\mathrm{r}}(G,L)$ is exact, then $C^*_{\mathrm{r}}(G)$ is exact
(Theorem 1.2 of {cite}`LupiniExactness2026`).
:::

*Proof summary.* The reduced algebra of the exterior product of $L$ and its
conjugate over $G\times G$ is the minimal tensor product of $C^*_{\mathrm{r}}(G,L)$
and its conjugate, hence exact. The union of the sets $U\times U$ over the open
bisections $U$ of $G$ is an open subgroupoid of $G\times G$ in which the diagonal
of the units is closed and invariant, and restriction to it makes
$C^*_{\mathrm{r}}(G)$ a subquotient of that tensor product; exactness passes to
subalgebras and to quotients. The proof is in
[](#sec-gex-twisted-exactness).

:::{prf:corollary} LogicArtificialis {cite}`LupiniExactness2026`
:label: cor-gex-exactness-equivalences

For a second-countable locally compact Hausdorff étale groupoid $G$, with $\beta_rG$
the fibrewise Stone–Čech compactification of its range map
({prf:ref}`def-gex-amenable-at-infinity`), the following conditions are
equivalent (Corollary 1.3 of {cite}`LupiniExactness2026`):

- (i) $G$ is amenable at infinity;
- (ii) $G$ is strongly amenable at infinity;
- (iii) $G$ admits a second-countable amenable action with proper open
  surjective anchor admitting a continuous section;
- (iv) $G$ is KW-exact;
- (v) $C_r^*(G)$ is exact;
- (vi) $C_r^*(G,L)$ is exact for some Fell line bundle $L\to G$;
- (vii) $C_r^*(G,L)$ is exact for every Fell line bundle $L\to G$;
- (viii) the action of $G$ on $\beta_rG$ is amenable;
- (ix) $C_r^*(\beta_rG\rtimes G)$ is nuclear;
- (x) $C_r^*(\beta_rG\rtimes G)$ is exact.
:::

*Proof summary.* Amenability at infinity gives KW-exactness and KW-exactness
gives C*-exactness (Propositions 9.1 and 9.2 of {cite}`AnantharamanDelaroche2026`);
{prf:ref}`thm-gex-general-etale-exactness` closes the circle and gives (ii)
and (iii). LaLonde's theorem on Fell bundles over exact groupoids
(Theorem 3.2 of {cite}`LaLonde2019`) gives (vii) from KW-exactness, and
{prf:ref}`thm-gex-twisted-exactness` returns from (vi) to (v). The last three
conditions are linked to strong amenability at infinity by
Proposition 6.16 and Theorem 9.5 of {cite}`AnantharamanDelaroche2026`. The proof is in
[](#sec-gex-twisted-exactness).

:::{prf:theorem} LogicArtificialis {cite}`LupiniExactness2026`
:label: thm-gex-weak-containment

Let $G$ be a second-countable locally compact Hausdorff étale groupoid with the weak
containment property. If $C_r^*(G)$ is exact, or if $C_r^*(G,L)$ is exact for some
Fell line bundle $L\to G$, then $G$ is amenable
(Theorem 1.4(i) of {cite}`LupiniExactness2026`).
:::

*Proof summary.* Exactness gives strong amenability at infinity
({prf:ref}`thm-gex-general-etale-exactness`), and Kranz proved that strong
amenability at infinity and the weak containment property imply amenability
(Theorem 5.6 of {cite}`Kranz2023`). The proof is in [](#sec-gex-weak-boundary).

:::{prf:theorem} LogicArtificialis {cite}`LupiniExactness2026`
:label: thm-gex-furstenberg-boundary

Let $G$ be a second-countable locally compact Hausdorff étale groupoid with compact
unit space $X$, and let $\partial_FG$ be its *Furstenberg boundary*, the
spectrum of the $G$-injective envelope of $C(X)$, a compact $G$-space
(Theorems 4.9 and 4.19 of {cite}`KennedyKimLiRaumUrsu2024`), which agrees with the
boundary constructed by Borys (Theorem 4.11 of {cite}`Borys2020`),
Theorem 4.20 of {cite}`KennedyKimLiRaumUrsu2024`. Then $C_r^*(G)$ is exact if and only if
the action of $G$ on $\partial_FG$ is amenable. No metrizability of $\partial_FG$ is
assumed (Theorem 1.4(ii) of {cite}`LupiniExactness2026`).
:::

*Proof summary.* This extends the theorem of Kalantar and Kennedy for discrete
groups (Theorem 4.5 of {cite}`KalantarKennedy2017`). If $C_r^*(G)$ is exact, injectivity
of the boundary maps a second-countable amenable witness of
{prf:ref}`thm-gex-general-etale-exactness` to $\partial_FG$ through probability
measures, which carry the approximately invariant densities across. Conversely, an
amenable action on $\partial_FG$ makes $C^*_{\mathrm{r}}(\partial_FG\rtimes G)$ nuclear,
and $C^*_{\mathrm{r}}(G)$ embeds in it. The proof is in
[](#sec-gex-weak-boundary).

:::{prf:theorem} LogicArtificialis {cite}`LupiniExactness2026`
:label: thm-gex-general-kernel-infinity

Let $c\colon G\to H$ be a continuous strongly surjective homomorphism between
second-countable locally compact Hausdorff groupoids with open range and source maps,
and suppose that $H$ has a Haar system. If $\ker c$ and $H$ are amenable at infinity,
then $G$ is amenable at infinity (Theorem 1.5 of {cite}`LupiniExactness2026`).
:::

:::{prf:theorem} LogicArtificialis {cite}`LupiniExactness2026`
:label: thm-gex-strong-kernel-infinity

Let $c\colon G\to H$ be a continuous strongly surjective homomorphism between
second-countable locally compact Hausdorff groupoids with Haar systems. If $\ker c$
and $H$ are strongly amenable at infinity, then $G$ is strongly amenable at infinity.
No Haar system on $\ker c$ is required, and its strong amenable witness need not be
second countable. Alternatively, the Haar system on $G$ may be omitted if $G$ has open
range and source maps and $\ker c$ admits a second-countable strong amenable witness
(Theorem 1.6 of {cite}`LupiniExactness2026`).
:::

*Proof summary of the two theorems.* The kernel acts amenably on a witness;
probability measures with prescribed marginals on the coset space $\ker c\backslash G$,
whose continuous density ratio defines the action, induce from it a space on which $G$ acts
so that its restriction to the kernel is amenable, and amenability of the kernel
action together with amenability at infinity of $H$ gives amenability at infinity of
$G$ (Proposition 6.11 of {cite}`AnantharamanDelaroche2026`). In the strong version, a
selection of probabilities on an equivalence space provides the section. For locally
compact groups this permanence follows from the extension theorem of Kirchberg and
Wassermann (Theorem 5.1 of {cite}`KirchbergWassermann1999`) and the equivalence of
KW-exactness with amenability at infinity proved by Brodzki, Cave and Li
(Theorem A of {cite}`BrodzkiCaveLi2017`). The proofs are in
[](#sec-gex-probability-extension).

:::{prf:theorem} LogicArtificialis {cite}`LupiniExactness2026`
:label: thm-gex-bundle-counterexample

There is a second-countable locally compact Hausdorff étale group bundle
$\mathcal G$ over $\mathbb{N}\cup\{\infty\}$, the one-point compactification of
$\mathbb{N}$, which is inner exact and whose fibre groups are exact, but for which
$C_r^*(\mathcal G)$ is not exact. The isolated fibres can be chosen hyperbolic and the
fibre at infinity a fixed finitely generated free group. In particular, $\mathcal G$
is not KW-exact (Theorem 1.7 of {cite}`LupiniExactness2026`).
:::

*Proof summary.* Finite graphs of increasing girth, labelled over one fixed free
alphabet, give graphical small cancellation presentations of hyperbolic groups
(Theorem 2.16 of {cite}`Gruber2015`). Every scalar reduced group-ring norm of these
groups converges to the norm of the free group: random proper labels make a local
face activity small, and planar diagram counting with a tree recursion bounds the
Green functions of all finite-range symmetric walks over the whole normal closure.
This strong convergence gives inner exactness of the bundle, while finite subgraphs
of minimum degree three obstruct uniform property A of the Cayley graphs of the
fibres, hence exactness of $C^*_{\mathrm{r}}(\mathcal G)$, by a variant of Willett's
theorem on graphs of large girth (Theorem 1.2 of {cite}`Willett2011`). The proof is in
[](#sec-gex-bundle-example).

(sec-proofs-exactness-amenability-groupoids)=
## Proofs: exactness and amenability at infinity for groupoids

This subsection and the eight that follow reproduce, from the preprint of
LogicArtificialis {cite}`LupiniExactness2026` in its version of 14 October 2026, the
proofs of the results stated above. The text is that of the preprint, with British
spelling: its sections appear as subsections, its macros are expanded, its labels
renamed and its figure redrawn; its introduction, whose results are stated above and
whose account of the questions they answer is summarised there, is left out, and so
are its acknowledgments. The preprint has not been refereed. Its
Theorems 1.1, 1.2, 1.5, 1.6 and 1.7 and its Corollary 1.3 are the results stated above
as {prf:ref}`thm-gex-general-etale-exactness`, {prf:ref}`thm-gex-twisted-exactness`,
{prf:ref}`thm-gex-general-kernel-infinity`, {prf:ref}`thm-gex-strong-kernel-infinity`
and {prf:ref}`thm-gex-bundle-counterexample` and
{prf:ref}`cor-gex-exactness-equivalences`, and its Theorem 1.4 is stated above as
{prf:ref}`thm-gex-weak-containment` and {prf:ref}`thm-gex-furstenberg-boundary`, its
parts (i) and (ii); they are not stated again, and the proofs that the preprint gives
of them are their proofs.
As the encyclopaedia requires a statement to name the place that fixes its notation,
twenty-two statements open with “With the notation of Section …”, which in
{prf:ref}`prop-gex-fixed-marginal-space` replaces “With the preceding
notation”, and {prf:ref}`rem-gex-diagonal-argument` names the proof whose argument
it discusses.

(sec-gex-preliminaries)=
## Preliminaries and a countability reduction

(sec-gex-groupoids-actions-and-exactness)=
### Groupoids, actions, and exactness

All groupoids are locally compact and Hausdorff with open range and
source maps. Unless stated otherwise they are second countable. Write
$G^x=r^{-1}(x)$ and $G_x=s^{-1}(x)$, and compose $gh$ when
$s(g)=r(h)$. A left action on $Y$ with anchor $p$ is denoted by $gy$,
where $s(g)=p(y)$. We use the transformation-groupoid convention

$$
 Y\rtimes G=\{(y,g):p(y)=r(g)\},\qquad
 r(y,g)=y,\qquad s(y,g)=g^{-1}y.
$$

Then $(y,g)(g^{-1}y,h)=(y,gh)$. The anchor of a space witnessing
amenability at infinity is always required to be proper and onto,
and its domain is required to be second countable unless explicitly
stated otherwise, as for the original kernel witness in
{prf:ref}`thm-gex-strong-kernel-infinity`.
Other action anchors are not assumed to be proper or open.

A Haar system $(\lambda^x)$ consists of full-support Radon measures
on $G^x$, invariant under left translation, for which
$x\mapsto\int f\,d\lambda^x$ is continuous for every $f\in C_c(G)$.
For an étale groupoid, counting measures give the Haar system, and
open bisections form a basis. A bisection is an open set on which
both $r$ and $s$ are injective. The unit space of a Hausdorff étale
groupoid is open and closed.

We use the continuous-probability-means definition of amenability
(Definition 4.1 of {cite}`AnantharamanDelaroche2026`). For an action $G\curvearrowright Y$, this
amounts to continuous families $b_i^y\in\mathcal P(G^{p(y)})$ with

$$
 \|g_*b_i^{g^{-1}y}-b_i^y\|_1\longrightarrow0
 \quad\text{uniformly on compact subsets of }Y\rtimes G.
$$

Continuity means continuity of integration against compactly supported
continuous functions on the transformation groupoid. Equivalently one
may test the projected measures against $C_c(G)$ locally on $Y$;
cutoffs and finite sums of products give the equivalence. This
formulation applies without requiring a Haar system on every closed
subgroupoid that occurs below.

A $C^*$-algebra $A$ is exact if tensoring any short exact sequence
with $A$ using the minimal tensor product preserves exactness.
We use permanence under subalgebras, conjugation, unitisation, minimal
tensor products, and quotients. In the separable case needed for the
quotient argument, the last assertion is Kirchberg's theorem, as
recalled in Introduction, Theorem 1.1 and Section 4, Application 2 of {cite}`Dadarlat2001`,
after unitisation when necessary.
KW-exactness concerns the analogous assertion for equivariant
sequences and the reduced crossed-product functor. These definitions
are not assertions about any single invariant-open restriction
sequence.

We use the following established permanence facts with their indicated
hypotheses. Amenability passes to closed locally compact subgroupoids
with open range: their inclusions are faithful and locally proper
(Example 1.30(a), Proposition 1.34 and Proposition 4.8 of {cite}`AnantharamanDelaroche2026`).
Amenability at infinity is invariant under groupoid equivalence
(Proposition 6.6 of {cite}`AnantharamanDelaroche2026`). These two permanence results use invariance
of amenability under equivalence, which holds without Haar systems
(Chapter 2, p. 32, and Theorem 2.2.17 of {cite}`AnantharamanDelarocheRenault2000`): its proof uses
continuous systems of probability measures on the equivalence space.
If $p:Y\to G^{(0)}$
is a proper surjective anchor and $Y\rtimes G$ is amenable at infinity,
then $G$ is amenable at infinity (Proposition 6.4(ii) of {cite}`AnantharamanDelaroche2026`).
Finally, a continuous strongly surjective homomorphism with amenable
kernel and amenable-at-infinity target has amenable-at-infinity source
(Proposition 6.11 of {cite}`AnantharamanDelaroche2026`). Its proof, through
(Theorem 4.9 of {cite}`AnantharamanDelaroche2026`), uses continuous systems of probability measures
and requires no Haar system on the source, target, or kernel.
Only the amenable-kernel version is used
as an input to our extension theorem.

(sec-gex-second-countable-amenable-action-witnesses)=
### Second-countable amenable action witnesses

In the étale case the required reduction is available in
Lemma 6.15 of {cite}`AnantharamanDelaroche2026`. The following version for groupoids with Haar
systems shows that our convention does not restrict amenability at
infinity in that setting. The proof retains countably
many evaluations of the approximate means, so that those means
descend along the resulting quotient.

:::{prf:lemma}
:label: lem-gex-general-metrizable-witness

Let $L$ be a second-countable locally compact Hausdorff groupoid
with a Haar system, and put $X=L^{(0)}$.
Suppose $L$ has an amenable action on a locally compact Hausdorff
space $Y$, not assumed second countable, with proper surjective anchor.
Then it has a second-countable locally compact Hausdorff amenable
$L$-space with proper surjective anchor. If the original anchor has
a continuous section, the new anchor can be chosen to have one.
:::

:::{prf:proof}
Let $p:Y\to X$ be a proper surjective anchor of an amenable
$L$-space. We do not initially assume that $Y$ is second countable.
It is $\sigma$-compact, as is $Y\rtimes L$; both admit compact
exhaustions cofinal among compact subsets. From the definition of
amenability choose a sequence of continuous approximate invariant
probability means on $Y\rtimes L$, using such an exhaustion to
pass from a net to a sequence. Projecting to the $L$ coordinate
gives probability measures $b_j^y$ on $L^{p(y)}$ satisfying

$$
 \|g_*b_j^{g^{-1}y}-b_j^y\|_1\longrightarrow0
 \quad\text{uniformly on compact subsets of }Y\rtimes L.
$$

For $f\in C_c(L)$, the function $y\mapsto b_j^y(f)$ is bounded
continuous: near any fixed $y$, multiply the pullback of $f$
by a compactly supported cutoff on $Y$. This uses only the
definition of continuous means, even when $Y$ is not metrizable.

Choose a countable family $(f_k)\subset C_c(L)$ dense for uniform
approximation with supports in fixed compact sets, and functions
$\chi_m\in C_c(X)$ such that for every $x$ some $\chi_m(x)=1$.
Put all the compactly supported continuous functions

$$
 y\longmapsto \chi_m(p(y))b_j^y(f_k)
 \qquad(m,j,k\in\mathbb N)
$$

and a countable compactly supported generating family for
$p^*C_0(X)$ in $\mathcal S_0$.
Choose a countable subset $\mathcal H\subset C_c(L)$ dense for
uniform approximation with supports in fixed compact sets.
Starting with $\mathcal S_0$, repeatedly adjoin the functions

$$
 T_hf(y)=\int_{L^{p(y)}}h(g)f(g^{-1}y)\,d\lambda^{p(y)}(g),
 \qquad h\in\mathcal H,\ f\in\mathcal S_n.
$$

They are continuous by the Haar-system property and are supported
in $p^{-1}(r(\operatorname{supp} h))$, which is compact. Let
$\mathcal S=\bigcup_n\mathcal S_n$, and let $A$ be the separable
$C^*$-subalgebra of $C_0(Y)$ generated by $\mathcal S$.
It contains $p^*C_0(X)$.

Put $Y'=\operatorname{Spec}(A)$. The inclusion $A\subset C_0(Y)$
defines continuous maps $q:Y\to Y'$ and $p':Y'\to X$ with
$p=p'q$. The maps are defined everywhere: $p^*C_0(X)$ has no
common zero and contains an approximate identity for $C_0(Y)$,
hence for $A$. The image of $q$ is dense, since
$A$ is faithfully represented as functions on $Y$; it is closed
since $q$ is proper. Indeed, for compact $C\subset Y'$, its inverse
image is closed in the compact set $p^{-1}(p'(C))$.
Thus $q$ and $p'$ are surjective, and $Y'$ is second countable.
For compact $K\subset X$, the identity
$(p')^{-1}(K)=q(p^{-1}(K))$ proves properness of $p'$.

We check that the equivalence relation defined by $q$ is
$L$-invariant. Suppose $q(y)=q(y')$, so $p(y)=p(y')=x$.
For each $f\in\mathcal S$ the integrals defining $T_hf$ agree
at $y,y'$ for every $h\in\mathcal H$, hence for every
$h\in C_c(L)$ by the stated density. Full support of $\lambda^x$
and continuity imply

$$
 f(g^{-1}y)=f(g^{-1}y')\qquad(g\in L^x).
$$

The generators therefore show $q(g^{-1}y)=q(g^{-1}y')$.
The action descends to $Y'$. It is continuous because the map
$L*Y\to L*Y'$ induced by $q$ is proper and surjective, hence
a quotient map, and the action on $Y$ is continuous.

If $q(y)=q(y')$, the choice of $\mathcal S_0$ and a cutoff
$\chi_m(p(y))=1$ give $b_j^y(f_k)=b_j^{y'}(f_k)$ for all $k$.
Density shows that $b_j^y=b_j^{y'}$. Thus these probability
measures descend to $Y'$. Their integrals against $C_c(L)$ are
continuous because $q$ is a quotient map. They define continuous
means on $Y'\rtimes L$: finite sums of products in the two
coordinates approximate every compactly supported test function.
The invariance errors are unchanged, and compact-uniform
convergence descends because
$Y\rtimes L\to Y'\rtimes L$ is proper and onto. Therefore
$Y'\rtimes L$ is amenable. This argument does not require a
density characterisation of amenability for a groupoid with
nonmetrizable unit space. Finally, if $\sigma:X\to Y$ is a
section of $p$, then $q\sigma$ is a continuous section of $p'$.
:::

(sec-gex-weighted-translations)=
## Local translations in an exact algebra

For a bounded-geometry discrete metric space, Sako proved that
exactness of its uniform Roe algebra characterises property A
(Theorem 1.1 of {cite}`Sako2020`).
Nishikawa proves that exactness of the algebra generated by partial
translations characterises property A of their coarse structure
(Theorem A and Proposition 19 of {cite}`Nishikawa2025`).
For ample groupoids with exact reduced algebra, applying
Proposition 19 of {cite}`Nishikawa2025` to
the partial translations furnished by compact open bisections gives
property A of the range-fibre coarse structure; combined with
{prf:ref}`prop-gex-coarse-A-to-infinity`, this proves
{prf:ref}`thm-gex-general-etale-exactness` in that case.
General étale groupoids instead provide continuous weighted
translations, requiring the local-agreement criterion below. The following
argument
uses functions which are identically one on prescribed compact sets;
it does not adjoin discontinuous spectral projections to the exact
algebra. All discontinuous diagonal operators below occur in the
*left* uniform Roe algebra, whose exactness is not assumed.

(sec-gex-a-localized-translation-criterion)=
### A localised translation criterion

We regard a bounded-degree graph $E$ on an arbitrary set $S$ as a
symmetric relation containing the diagonal. Its graph distance may
take the value $\infty$. Write $D_E=C_u^*(S,E)$ for the norm closure
of the finite-propagation operators on $\ell^2(S)$. A ghost is an
operator whose matrix entries belong to $c_0(S\times S)$. Ghosts in
$D_E$ form a closed two-sided ideal; see
Definition 1.2 of {cite}`RoeWillett2014`. Indeed, multiplication by a
finite-propagation operator involves uniformly bounded finite sums
in each row or column, and the graph neighbourhoods of finite sets
are finite. The general assertion follows by norm approximation.
Property A is used in its positive-kernel formulation: at every
controlled scale and tolerance there is a positive definite kernel
of controlled support, with diagonal one, uniformly close to one
at that scale. Normalisation of kernels whose diagonal is uniformly
close to one gives the diagonal-one convention.

:::{prf:lemma} Ghost vectors
:label: lem-gex-two-graph-ghosts

With the notation of [](#sec-gex-a-localized-translation-criterion), let $E$ be a bounded-degree graph on $S$ such that
$(S,E)$ does not have property A. Given $0<\delta<1$, there are
a positive norm-one ghost $T\in D_E$ and nonnegative unit vectors
$\xi_n\in\ell^2(S)$ such that $\xi_n\rightharpoonup0$ and

$$
 \|(T-1)\xi_n\|<\delta.
$$

For every permutation $\sigma$ whose graph is contained in $E$,
there is a positive invertible $h_\sigma\in\ell^\infty(S)$ such that

$$
 \|h_\sigma U_\sigma\xi_n-\xi_n\|\longrightarrow0,
 \qquad U_\sigma\delta_x=\delta_{\sigma x}.
$$
:::

:::{prf:proof}
We first reduce the ghost theorem to a countable space with a
finite-valued metric. Fix a scale $R$ and tolerance $\varepsilon>0$ witnessing
failure of property A. For every integer $m\geq1$, some $E$-component
admits no normalised positive kernel of propagation at most $m$
with uniform error at most $\varepsilon$ at scale $R$; otherwise their block sum
would give such a kernel on $S$. Choose one such component for each
$m$, allowing repetitions. Their union $S_0$ is countable, since each
bounded-degree connected component is countable, and still fails
property A at $(R,\varepsilon)$.

Enumerate the distinct chosen components as $C_i$ and choose $o_i\in C_i$.
Keep the graph metric within each $C_i$ and, for $i\ne j$, set

$$
 d(x,y)=d_E(x,o_i)+i+j+d_E(o_j,y)
 \qquad(x\in C_i,\ y\in C_j).
$$

This is a finite-valued bounded-geometry metric: at a fixed radius
only finitely many components can meet a ball across components, and
their graph balls have uniformly bounded size. It cannot have property A,
since restricting its kernels to the blocks $C_i\times C_i$ would give
property A for $(S_0,E)$. By Theorem 1.3 of {cite}`RoeWillett2014` it admits
a noncompact ghost. The off-block part of every finite-$d$-propagation
operator has finite rank, since its entries lie in finitely many finite
balls about the $o_i$. Hence the off-block part of every operator in
$C_u^*(S_0,d)$ is compact. Block-diagonal compression therefore retains
a noncompact ghost, now in $D_E(S_0)$; extending by zero gives a
noncompact ghost in $D_E$. This also covers a single selected component.
Taking its adjoint times itself gives a positive noncompact ghost $T_0$.
Choose $c>0$ smaller than its essential norm.
For every finite $Q\subset S$ the compression of $T_0$ to
$\ell^2(S\setminus Q)$ still has norm greater than $c$.
Inductively choose finite sets $V_n$ with

$$
 \|P_{V_n}T_0P_{V_n}\|>c,
 \qquad d_E(V_n,V_m)>n+m+2\quad(n\ne m).
$$

At each step only a finite union of finite $E$-balls is excluded,
so a finite-support vector witnessing the compression norm supplies
the next set. The block compression
$T_0\mapsto\sum_nP_{V_n}T_0P_{V_n}$ is contractive and preserves
$E$-propagation. Normalizing the blocks by a bounded diagonal
operator therefore gives a positive norm-one ghost $T\in D_E$
whose compression to each $V_n$ has norm one. Conjugating by a
diagonal unitary, if necessary, we can choose nonnegative unit
vectors $v_n$ supported on $V_n$ with $Tv_n=v_n$.

We give the smoothing step explicitly.
For sufficiently large $\kappa>1$, put

$$
 \widetilde\mu_n(x)=\sum_{y\in S}\kappa^{-d_E(x,y)}v_n(y)^2,
 \qquad
 \mu_n=\frac{\widetilde\mu_n}{\|\widetilde\mu_n\|_1},
 \qquad \xi_n(x)=\sqrt{\mu_n(x)},
$$

where $\kappa^{-\infty}=0$. Bounded degree gives, uniformly in $y$,
$\sum_x\kappa^{-d_E(x,y)}\to1$ as $\kappa\to\infty$. Consequently
$\|\mu_n-v_n^2\|_1$ can be made arbitrarily small, uniformly in $n$,
and $\|\xi_n-v_n\|_2^2\leq\|\mu_n-v_n^2\|_1$.
Choose $\kappa$ so that $\|(T-1)\xi_n\|<\delta$.
The same geometric-series estimate gives constants $C>0$ and
$0<\theta<1$, independent of $n$, such that

$$
 \sum_{d_E(x,V_n)>R}\mu_n(x)\leq C\theta^R.
$$

Let $Q_n$ be the closed $E$-neighbourhood of radius $n$ of $V_n$.
These sets are pairwise disjoint and
$\|(1-P_{Q_n})\xi_n\|\to0$, so $\xi_n\rightharpoonup0$.

On $Q_n$ define

$$
 h_\sigma(x)=\frac{\xi_n(x)}{\xi_n(\sigma^{-1}x)}
$$

when the denominator is positive, and set it equal to one when
both entries are zero; outside $\bigcup_n Q_n$ set it equal to one.
Adjacent values of $\mu_n$ have ratio between $\kappa^{-1}$ and $\kappa$,
and vanish simultaneously. Hence $\kappa^{-1/2}\leq h_\sigma\leq \kappa^{1/2}$.
On $Q_n$ the desired identity holds exactly. On its complement,
both $\xi_n$ and $U_\sigma\xi_n$ have norm tending to zero,
using the tail estimate with radii $n$ and $n-1$.
This proves the assertion. The smoothing is the argument of
Lemma 5 and Proposition 6 of {cite}`Nishikawa2025`.
:::

:::{prf:proposition} Local agreement with contractions
:label: prop-gex-localized-translations

With the notation of [](#sec-gex-a-localized-translation-criterion), let $E\subseteq F$ be bounded-degree graphs on a set $S$.
Let $\sigma_1,\ldots,\sigma_d$ be involutions whose graphs cover
$E$ and are contained in $E$. Suppose $B\subseteq D_F$ is an exact
$C^*$-algebra containing the identity of $\mathcal B(\ell^2(S))$.
For each $\sigma_j$, suppose there is a finite
partition of $S$ with diagonal projections $p_{j,k}$ and contractions
$a_{j,k}\in B$ satisfying

$$
 p_{j,k}a_{j,k}=p_{j,k}U_{\sigma_j}.
$$ (eq-gex-local-row-agreement)

Then $(S,E)$ has property A.
:::

:::{prf:proof}
Suppose otherwise, and apply {prf:ref}`lem-gex-two-graph-ghosts` to $E$
with $\delta=1/4$. The larger graph $F$ is needed here to control
the propagation of the left and right actions below; the ghost
and its smoothing use only $E$.
Fix a free ultrafilter $\mathcal U$ on $\mathbb N$.
Write $\mathrm{HS}^{\leq R}_F$ for the Hilbert–Schmidt operators
of $F$-propagation at most $R$, and set

$$
 \mathcal H_0=
 \left(\bigcup_{R<\infty}\prod_{\mathcal U}\mathrm{HS}^{\leq R}_F\right)
 \cap\ker(\mathrm{weak}\!\lim_{\mathcal U}),
 \qquad \mathcal H=\overline{\mathcal H_0}.
$$

We represent $B^{\mathrm{op}}$ faithfully on $\overline{\ell^2(S)}$ by

$$
 b^{\mathrm{op}}\bar v=\overline{b^*v}.
$$

Under $\mathrm{HS}\cong\ell^2(S)\otimes\overline{\ell^2(S)}$, right
multiplication satisfies
$|u\rangle\langle v|\,b=|u\rangle\langle b^*v|$.
Thus left and right multiplication on Hilbert–Schmidt operators induce
a representation

$$
 \Pi:D_F\otimes_{\min}B^{\mathrm{op}}\longrightarrow\mathcal B(\mathcal H),
 \qquad \Pi(a\otimes b^{\mathrm{op}})\Omega=a\Omega b.
$$

Indeed, the original left-right representation is spatial, its
ultrapower remains min-continuous, and the finite-propagation
subalgebras preserve $\mathcal H_0$. Approximation then gives
invariance under $D_F$ and $B$, including their adjoints.
Denote the left representation by $\pi_L$.

Every ghost in $D_F$ belongs to $\ker\pi_L$. To verify this, let
$\eta=(\eta_n)_{\mathcal U}\in\mathcal H_0$ have propagation $R$.
Its $y$-th column is supported on the finite ball $B_F(y,R)$.
For a ghost $b$, the matrices

$$
 P_{B_F(y,R)}b^*bP_{B_F(y,R)}
$$

have norms tending to zero off finite sets of $y$: the ball sizes
are uniformly bounded, and $b^*b$ is a ghost. The contributions
from any fixed finite set of columns tend to zero along
$\mathcal U$, because $\eta_n\rightharpoonup_{\mathcal U}0$ and
those columns have support in a fixed finite set. Splitting the
column sum therefore gives $\|b\eta_n\|\to_{\mathcal U}0$.
Density proves the assertion on $\mathcal H$.

Set $\Xi_n=\operatorname{diag}(\xi_n)$ and
$\Xi=(\Xi_n)_{\mathcal U}\in\mathcal H_0$.
Exactness of $B^{\mathrm{op}}$ implies that $\Pi$ factors through

$$
 \pi_L(D_F)\otimes_{\min}B^{\mathrm{op}}.
$$

The representations are unital: $D_F$ and $B$ contain the identity
and $\pi_L(1)=1_{\mathcal H}$. The vector functional
$\tau=\varphi_\Xi\circ\Pi$ is therefore a state on this quotient algebra.
Its faithful unital spatial representation on
$\mathcal H\otimes\overline{\ell^2(S)}$ has, after countable
amplification, a net of unit-vector states converging weak$^*$
to $\tau$.
This is the state-approximation theorem recalled in
Lemma 7 of {cite}`Nishikawa2025`. By density choose the approximating
vectors $\zeta_i$ in the algebraic tensor product of $\mathcal H_0$
with $\overline{\ell^2(S)}\otimes\ell^2$.

Choose bounded lifts $\zeta_{i,n}$ with uniformly finite propagation
and finitely many coefficients in the last two factors, and put

$$
 \eta_{i,n}(x,y)=\|\zeta_{i,n}(x,y)\|,
 \qquad \eta_i=(\eta_{i,n})_{\mathcal U}.
$$

These are unit vectors in $\mathcal H_0$: taking entrywise norms
preserves propagation and norm, and finite-dimensionality of the
coefficient span preserves coordinatewise, hence weak, convergence
to zero. Write

$$
 \omega(a)=\lim_{\mathcal U}\langle\xi_n,a\xi_n\rangle
 \quad(a\in D_F).
$$

For every diagonal $f\in\ell^\infty(S)$, state approximation gives

$$
 \langle\eta_i,f\eta_i\rangle\longrightarrow\omega(f).
$$ (eq-gex-diagonal-state-limit)

Fix one of the involutions $\sigma$, write $h=h_\sigma$, and fix
one piece $p$ of its partition, with corresponding contraction $a$.
Set $b=phU_\sigma$. Equation {eq}`eq-gex-local-row-agreement` says
that the row of $a$ at every $x$ with $p(x)=1$ is the unit row
at $\sigma^{-1}x$. Since $a$ is a contraction, the column at
$\sigma^{-1}x$ has no other nonzero entry. It follows that

$$
 b\Xi_n a^*=\operatorname{diag}(phU_\sigma\xi_n),
 \qquad (b\otimes(a^*)^{\mathrm{op}})\Xi=p\Xi.
$$

Let $R_a$ denote the contraction representing $(a^*)^{\mathrm{op}}$
on the coefficient space $\overline{\ell^2(S)}\otimes\ell^2$:
$R_a(\bar v\otimes e)=\overline{av}\otimes e$.
Let $m=\omega(p)$. The entries of $b$ are nonnegative.
The triangle and Cauchy–Schwarz
inequalities, applied entry by entry, give

$$
\begin{aligned}
 \langle p\eta_i,b\eta_i\rangle
 &\geq\left|\langle\zeta_i,
       (\pi_L(b)\otimes(a^*)^{\mathrm{op}})\zeta_i\rangle\right|
   \longrightarrow m,\\
 \|p\eta_i\|^2&\longrightarrow m,\\
 \|b\eta_i\|^2
 &=\langle\zeta_i,(\pi_L(b^*b)\otimes1)\zeta_i\rangle
   \longrightarrow\omega(b^*b)=m.
\end{aligned}
$$

For the last equality use
$\|b\xi_n-p\xi_n\|\to0$; the equality before the limit uses
that $b^*b$ is diagonal. Explicitly, the first inequality follows
by bounding each summand of

$$
 \lim_{\mathcal U}\sum_{x,y}p(x)h(x)
 \langle\zeta_{i,n}(x,y),
 R_a\zeta_{i,n}(\sigma^{-1}x,y)\rangle
$$

by $p(x)h(x)\eta_{i,n}(x,y)\eta_{i,n}(\sigma^{-1}x,y)$.
The same norm bounds show that the
first displayed inner product also has upper limit at most $m$.
Consequently $\|b\eta_i-p\eta_i\|\to0$.
Summing over the finite partition proves

$$
 \|h_\sigma U_\sigma\eta_i-\eta_i\|\longrightarrow0
 \quad\text{for every generating involution }\sigma.
$$ (eq-gex-weighted-invariance)

We only need state convergence on $D_E$, not on $D_F$.
Put $b_\sigma=h_\sigma U_\sigma$. Finite products of these
operators approximately fix $\eta_i$, by telescoping
{eq}`eq-gex-weighted-invariance`, and approximately fix $\xi_n$
as $n\to\infty$. Each such product is an invertible diagonal
operator times the permutation corresponding to the same word
in the $\sigma_j$. Together with arbitrary diagonal operators,
their linear span is dense in $D_E$. Indeed every bounded
$E$-propagation matrix is a finite sum of diagonal multiples of
such word permutations, by assigning each matrix entry to the
first word of the required length realising it.
Equation {eq}`eq-gex-diagonal-state-limit` now implies

$$
 \langle\eta_i,a\eta_i\rangle\longrightarrow\omega(a)
 \qquad(a\in D_E).
$$

But the ghost $T\in D_E\subseteq D_F$ annihilates $\mathcal H$,
whereas $\omega(T)\geq3/4$. Applying the last convergence to $T$
is a contradiction.
:::

(sec-gex-range-fibers)=
## Range fibres and an amenable action

(sec-gex-property-a-of-the-range-fibers)=
### Property A of the range fibres

Let $G$ be second-countable, locally compact, Hausdorff and étale,
and set $X=G^{(0)}$. Regard its arrow set $S=G$ temporarily as
discrete. For a compact symmetric $K\subseteq G$, put

$$
 E_K=\Delta_S\cup
 \{(\alpha,\beta):r(\alpha)=r(\beta),\ \alpha^{-1}\beta\in K\}.
$$

This is a bounded-degree graph: a compact set is covered by
finitely many bisections. The relations $E_K$ generate the
compact-controlled coarse structure of the range fibres.

:::{prf:proposition}
:label: prop-gex-exact-range-fiber-A

With the notation of [](#sec-gex-property-a-of-the-range-fibers), if $C_r^*(G)$ is exact, $(S,E_K)$ has property A for every compact
symmetric $K$. In particular, the compact-controlled coarse
structure on $S$ has property A.
:::

:::{prf:proof}
Use the faithful direct sum of the range-fibre regular
representations, in the convention

$$
 \Lambda(f)(\alpha,\beta)=
 \begin{cases}
 f(\alpha^{-1}\beta),&r(\alpha)=r(\beta),\\
 0,&\text{otherwise}.
 \end{cases}
$$

This convention is the right-convolution form of the regular
representation, obtained from the source-fibre convention by inversion.
It is faithful after taking the sum over all units.
Cover $K$ by finitely many compact sets $K_l$, each lying in an
open bisection $V_l$, and choose $f_l\in C_c(V_l)$ with
$0\leq f_l\leq1$ and $f_l|_{K_l}=1$.
Such a compact refinement follows by shrinking a finite
bisection cover of $K$. Choose a compact symmetric $K'$ containing
$K$ and all $\operatorname{supp} f_l$, and set $E=E_K$, $F=E_{K'}$.
The operators $a_l=\Lambda(f_l)$ are contractions of $F$-propagation
one. The unital algebra $B=C^*(1,a_1,\ldots,a_q)$ is exact because
it is a subalgebra of the unitised regular image of $C_r^*(G)$.

A finite edge colouring of $E$ expresses it as the union of the
graphs of finitely many involutions, with fixed points off the
edges of each colour; see Lemma 17 of {cite}`Nishikawa2025`.
For one such involution $\sigma$, partition its nonfixed output
points $\alpha$ according to the first $l$ for which
$\alpha^{-1}\sigma^{-1}(\alpha)\in K_l$.
On this piece the row of $a_l$ is exactly the row of $U_\sigma$:
there is only one possible arrow in $V_l$ with the required range,
and its coefficient is one. On the fixed-point piece use $a=1$.
This gives the finite partitions and row identities in
{prf:ref}`prop-gex-localized-translations`, proving property A
of $(S,E_K)$.

Finally, a finite-propagation kernel for $E_K$ has propagation in
$E_K^m$ for some $m$. Products of at most $m$ arrows of $K$ form
a compact set, so $E_K^m\subseteq E_L$ for some compact symmetric
$L$, with the full diagonal understood. Applying property A of
$(S,E_K)$ at scale one and arbitrary tolerance proves the assertion
for every compact control set.
:::

(sec-gex-turning-discrete-kernels-into-a-continuous-actio)=
### Turning discrete kernels into a continuous action

For étale groupoids, strong amenability at infinity is
characterised by bounded continuous positive definite kernels
supported in tubes and converging uniformly to one on tubes
(Theorem 6.22 of {cite}`AnantharamanDelaroche2026`).
No continuity of the kernels furnished by
{prf:ref}`prop-gex-exact-range-fiber-A` is asserted. We instead
make their possible values the points of a compact fibre space.
The weighted constraints below give this space an open anchor;
passing to fibrewise probability measures then supplies a continuous
section and hence strong amenability at infinity.

:::{prf:lemma} A compact space of fibrewise functions
:label: lem-gex-fiberwise-function-space

With the notation of [](#sec-gex-property-a-of-the-range-fibers), let $t:I\to X$ be a surjective local homeomorphism between
second-countable locally compact Hausdorff spaces, and let $D$
be nonempty compact metrizable. There is a second-countable locally compact
Hausdorff space $\mathcal Q$ with proper surjective map to $X$
whose fibre at $x$ consists of all functions $I_x\to D$.
Evaluation $\mathcal Q\times_X I\to D$ is continuous.
If $I$ is a continuous $G$-space over $X$, precomposition by the
inverse action defines a continuous action on $\mathcal Q$.
:::

:::{prf:proof}
For a second-countable locally compact Hausdorff space $W$, its Fell
space $\mathcal F(W)$ of closed subsets, including the empty set, is
compact metrizable. It identifies with the closed subspace of the compact
hyperspace of the one-point compactification $W^+$ consisting of sets
containing the point at infinity, by $F\mapsto F\cup\{\infty\}$.
To see compactness, choose a compatible metric on the compact space
$W^+$ and give its nonempty closed subsets the Hausdorff metric.
This metric is complete, and finite nets in $W^+$ give finite nets
in the hyperspace, so it is compact. The subsets containing infinity
form a closed subspace; the induced hit and miss topology is exactly
the Fell topology on $W$.
For a sequence $F_n$, convergence to $F$ means that each point of $F$
is a limit of points of $F_n$ (for all sufficiently large $n$), and that
every convergent subsequence $w_{n_j}\in F_{n_j}$ has its limit in $F$.
These are the hit and compact miss conditions in this metrizable setting.
Apply this with $W=I\times D$. Identify a function
on $I_x$ with its graph, and define $\mathcal Q$ to be the set
of pairs $(x,F)$ such that $F\subset I_x\times D$ and projection
maps $F$ bijectively onto $I_x$. These graphs are closed because
$I_x$ is closed discrete.

This is a closed subspace of $X\times\mathcal F(I\times D)$.
Indeed, in a convergent sequence $(x_n,F_n)\to(x,F)$ every point
of $F$ lies over $x$. At each $u\in I_x$, a local section gives
$u_n\in I_{x_n}$ with $u_n\to u$. Compactness of $D$ forces a
limit graph point above $u$. Two distinct limit values are
impossible: disjoint neighbourhoods of them, above a single
$t$-injective neighbourhood of $u$, would force two values of
$F_n$ at the same point. Thus the projection is proper and onto.
The same local-section argument proves continuity of evaluation.

For the action, if $g_n\to g$ and $F_n\to F$ in the appropriate
fibres, each graph point of $gF$ is a limit of graph points of
$g_nF_n$. Conversely, a convergent sequence of graph points in
$g_nF_n$ can be translated by $g_n^{-1}$; its limit then belongs
to $F$. These two assertions verify respectively the Fell hit
and compact miss conditions. The action is therefore continuous.
:::

:::{prf:lemma} Openness of weighted kernel spaces
:label: lem-gex-open-kernel-space

With the notation of [](#sec-gex-property-a-of-the-range-fibers), suppose the compact-controlled range-fibre coarse structure of $G$
has property A. Given a symmetric $\phi\in C_c(G,[0,1])$ and
$0<\varepsilon<1$, there is a symmetric $\psi\in C_c(G,[0,1])$ such
that the space $\mathcal F$ of normalised positive definite
kernels $k$ on individual range fibres satisfying

$$
\begin{aligned}
\phi(a^{-1}b)|1-k(a,b)|&\leq\varepsilon,
\end{aligned}
$$ (eq-gex-weighted-error)

$$
\begin{aligned}
|k(a,b)|&\leq\psi(a^{-1}b)\quad(a\ne b)
\end{aligned}
$$ (eq-gex-weighted-support)

has a proper open surjective anchor to $X$ in the topology of
{prf:ref}`lem-gex-fiberwise-function-space`. It is a second-countable
locally compact Hausdorff $G$-space under simultaneous translation.
:::

:::{prf:proof}
Put $K=\operatorname{supp}\phi$. Property A gives normalised positive definite
kernels $k_0^x$ with error at most $\varepsilon/8$ on $E_K$ and
off-diagonal support in one compact symmetric set $L_0$.
Choose symmetric $\psi\in C_c(G,[0,1])$ equal to one on $L_0$.
Apply {prf:ref}`lem-gex-fiberwise-function-space` with
$I=G*_rG$ and the closed unit disk. The indicated constraints
define a closed subspace: a violation of positivity, normalisation,
or either weighted inequality persists along finitely many local
range sections. Distinct indices stay distinct on smaller
disjoint charts, so the off-diagonal qualification causes no
problem. Each fibre is nonempty because $k_0^x$ is admissible.
Properness, countability and local compactness follow. Translation
preserves the differences $a^{-1}b$, hence preserves the space
and acts continuously. It remains to prove openness.

We first obtain strict margins. Write $\delta_x$ for the diagonal
kernel on $G^x$, put $\tau=\varepsilon/16$, and set

$$
 b^x=(1-\tau)k_0^x+\tau\delta_x.
$$

Its weighted error is at most $3\varepsilon/16$, its off-diagonal values
have modulus at most $1-\tau$, and they vanish outside $L_0$.
For an arbitrary $k\in\mathcal F_x$ and $0<\alpha<1$, the kernel
$\kappa=(1-\alpha)k+\alpha b^x$ satisfies

$$
 \|\kappa-k\|_\infty\leq2\alpha,\qquad
 \phi(a^{-1}b)|1-\kappa(a,b)|\leq\varepsilon-3\alpha\varepsilon/4.
$$ (eq-gex-strict-kernel-margin)

Every nonzero off-diagonal value satisfies
$|\kappa(a,b)|<\psi(a^{-1}b)$. Indeed, where $\psi<1$ the
background vanishes and the factor $1-\alpha$ gives strictness;
where $\psi=1$ the diagonal perturbation gives strictness.
A zero copied entry satisfies the support inequality on every
nearby fibre without a strict margin.

We describe a neighbourhood of $(x,k)$ by a finite pattern.
Given an ambient neighbourhood $O$, there are a finite nonempty
$E_0\subset G^x$, $\eta>0$, a neighbourhood $V$ of $x$, and
disjoint local range sections $a_e:V\to G$, such that matching
the values on $E_0\times E_0$ within $\eta$ ensures membership in
$O$. To check this for the Fell topology, a basic neighbourhood
requires finitely many open hits and avoidance of a compact
$C\subset I\times D$. The projection of $C$ meets the closed
discrete fibre $I_x$ in finitely many points. Include their
coordinates, and coordinates for the hits, in $E_0$.
After shrinking $V$, every projected point of $C$ over $V$
lies in these index charts; otherwise compactness gives an
additional point over $x$. Small value neighbourhoods avoid $C$
and preserve the hits. Their finite minimum gives $\eta$.
We may adjoin $1_x$ to $E_0$.

Choose $\alpha$ with $2\alpha<\eta$ and put $\gamma=3\alpha\varepsilon/8$.
Join distinct vertices $a,b\in G^x$ when $a^{-1}b\in K$.
This graph has bounded degree since $K$ is covered by finitely
many bisections. Choose an integer $R\geq2$ so large that

$$
 1-\cos\bigl(\pi/(2(R-1))\bigr)<\gamma,
$$

and let $P$ be the finite graph neighbourhood of radius $R$
of $E_0$. Transport $P$ by disjoint local range sections
$a_v:V\to G$, extending the sections already chosen.
On $G^y$ assign the angles

$$
 \theta(a_v(y))=
 \min\{\pi/2,\pi d_K(v,E_0)/(2(R-1))\},\qquad
 \theta(a)=\pi/2\quad(a\notin P_y),
$$

where $P_y=\{a_v(y):v\in P\}$.
After shrinking $V$ these angles satisfy

$$
 |\theta(a)-\theta(b)|\leq\pi/(2(R-1))
 \quad\text{if }a^{-1}b\in K.
$$ (eq-gex-angle-control)

Here are the two required transport checks. Every $K$-neighbor
of a vertex with angle less than $\pi/2$ is represented in
$P_y$ near $x$. Otherwise, compactness of $K$ and a relatively
compact range section gives a convergent subnet of unrepresented
neighbors, whose limit lies in $P$. Local injectivity of the
range map then forces that neighbor to be the chosen section.
There are only finitely many active vertices. Further, a pair
in $P$ which is not a $K$-edge cannot become one near $x$,
because its difference depends continuously on $y$ and $K$
is closed. Thus every nearby controlled edge with an active
endpoint comes from an original edge; inactive endpoints have
equal angles. This proves {eq}`eq-gex-angle-control`.

Copy the finite Gram matrix $\kappa|_{P\times P}$ unchanged
to $P_y$. By {eq}`eq-gex-strict-kernel-margin` and the strict
support inequalities, a smaller $V$ makes its weighted errors
at most $\varepsilon-\gamma$ and its nonzero off-diagonal moduli less
than the corresponding $\psi$ values. Only finitely many
conditions are involved. Choose unit Gram vectors $\xi_v$
for this matrix and unit Gram vectors $\zeta_a$ for $b^y$.
No continuity of this choice in $y$ is required. Define

$$
 \eta_a=
 \begin{cases}
 \cos\theta(a)\,\xi_v\oplus\sin\theta(a)\,\zeta_a,
       &a=a_v(y),\\
 0\oplus\zeta_a,&a\notin P_y,
 \end{cases}
$$

and let $\ell_y$ be their Gram kernel. It is normalised and
positive definite.

We verify all constraints, including the edge of the patch.
If an off-diagonal background entry is nonzero, its difference
lies in $L_0$, where $\psi=1$, and
$|\ell_y(a,b)|\leq1$ by positivity and normalisation.
Otherwise the background term is zero and the copied term
has modulus at most $\psi$ by its transported constraint.
Thus the compact propagation bound remains $\operatorname{supp}\psi$,
independently of $R$ and the chosen neighbourhood.

On a $K$-edge put
$A=\cos\theta(a)\cos\theta(b)$ and
$B=\sin\theta(a)\sin\theta(b)$. Then
$A+B=\cos(\theta(a)-\theta(b))$ and $1-A-B<\gamma$.
Where $A>0$ the copied error is at most $\varepsilon-\gamma$;
the background error is at most $3\varepsilon/16\leq\varepsilon-\gamma$.
The triangle inequality gives

$$
 \phi(a^{-1}b)|1-\ell_y(a,b)|
 \leq(A+B)(\varepsilon-\gamma)+(1-A-B)<\varepsilon.
$$

Outside $K$ the weight is zero, and diagonal errors vanish.
Hence $\ell_y\in\mathcal F_y$. Its values on $E_0\times E_0$
equal the copied values of $\kappa$, so they differ from
those of $k$ by less than $\eta$. Therefore $(y,\ell_y)\in O$
for every $y$ in a neighbourhood of $x$. The image of every
neighbourhood of every admissible kernel is a neighbourhood.
This proves openness of the entire closed space $\mathcal F$.
:::

:::{prf:proposition}
:label: prop-gex-coarse-A-to-infinity

With the notation of [](#sec-gex-property-a-of-the-range-fibers), if the compact-controlled range-fibre coarse structure of $G$
has property A, then $G$ has a second-countable amenable action
with proper open surjective anchor admitting a continuous section.
In particular, it is strongly amenable at infinity.
:::

:::{prf:proof}
Choose an increasing compact exhaustion $C_n$ of $G$ with
interiors cofinal among compact sets, symmetric
$\phi_n\in C_c(G,[0,1])$ equal to one on $C_n\cup C_n^{-1}$,
and $\varepsilon_n\downarrow0$. Let $\mathcal F_n$ and $\psi_n$ be
given by {prf:ref}`lem-gex-open-kernel-space`. The countable
fibre product $Z=\prod_X\mathcal F_n$ is second countable,
locally compact and Hausdorff, and its anchor $\pi$ is proper:
over each compact subset of $X$ it is a closed subspace of a
countable product of compact spaces. It is surjective because
each factor fibre is nonempty. It is open because the image
of a basic cylinder is the intersection of the open images
of its finitely many restricted coordinates. The diagonal
$G$-action is continuous.

If $k_n^z$ is the $n$th kernel at $z$, set
$h_n(z,g)=k_n^z(1_{r(g)},g)$.
Evaluation is continuous. For arrows with common range $z$
the positive-type matrix has entries

$$
 h_n(g_i^{-1}z,g_i^{-1}g_j)=k_n^z(g_i,g_j),
$$

so $h_n$ is of positive type. Choose
$\chi_n\in C_c(X,[0,1])$ equal to one on
$r(C_n)\cup s(C_n)$ and put
$H_n(z,g)=\chi_n(r(g))\chi_n(s(g))h_n(z,g)$.
Both cutoffs are required to preserve positive type.
Off the units, the support projects into $\operatorname{supp}\psi_n$;
on the units it projects into $\operatorname{supp}\chi_n$.
Properness of $\pi$ makes this support compact upstairs,
even when $X$ is noncompact. The functions are bounded by
one on units and converge uniformly to one on compact arrow
sets, by {eq}`eq-gex-weighted-error`. The transformation groupoid
$Z\rtimes G$ is étale and therefore carries the counting Haar
system. The positive-type criterion
(Proposition 4.2 of {cite}`AnantharamanDelaroche2026`) proves its amenability.
Finally {prf:ref}`lem-gex-probability-convexification` below,
applied to the open anchor $\pi$, produces an amenable
fibrewise probability space whose anchor is still proper and open
and has a continuous section.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-gex-general-etale-exactness`.* Combine {prf:ref}`prop-gex-exact-range-fiber-A`
and {prf:ref}`prop-gex-coarse-A-to-infinity`. The witness in the latter is
second countable, so (Proposition 9.2 of {cite}`AnantharamanDelaroche2026`) gives
Kirchberg–Wassermann exactness.
:::

(sec-gex-twisted-exactness)=
## Exactness and twists

A Fell line bundle $L\to G$ has one-dimensional complex Hilbert
fibres and continuous multiplication and involution compatible with
those of $G$. The restriction to the units is canonically the trivial
complex line bundle. Compactly supported continuous sections form a
convolution $*$-algebra, and its completion in the supremum of the
regular representation norms is $C_r^*(G,L)$. The trivial bundle gives
$C_r^*(G)$. The central-circle-extension description of a twist
determines such a Fell line bundle, with the same reduced algebra,
as explained in Section 3.1 of {cite}`LaLonde2019`.

The point of the proof below is to obtain a reduced quotient without
assuming exactness of a restriction sequence. Passing first to an
open subgroupoid makes the diagonal unit subset invariant; this is
what permits the quotient construction.

:::{prf:proof}

*Proof of {prf:ref}`thm-gex-twisted-exactness`.* Write $X=G^{(0)}$, $A=C_r^*(G,L)$, and let $\overline L$ be the
conjugate Fell line bundle. The exterior product
$\mathcal L=L\boxtimes\overline L$ over $G\times G$ satisfies

$$
 C_r^*(G\times G,\mathcal L)
 \cong A\otimes_{\min}\overline A.
$$

Indeed, regular representations on product source fibres are tensor
products of the two regular representations. Local trivializations and
partitions of unity give density of elementary compactly supported
sections. The algebra on the right is exact when $A$ is exact.

Define

$$
 K=\bigcup\{U\times U:U\text{ is an open bisection of }G\}.
$$

This is an open wide subgroupoid of $G\times G$: the unit bisection
$X$ gives $X\times X\subseteq K$, inversion uses $U^{-1}$, and
products of composable pairs from $U\times U$ and $V\times V$ lie in
$UV\times UV$, where $UV$ is again an open bisection.

The closed unit subset $\Delta X$ is invariant in $K$. In fact, for
$(g,h)\in U\times U$, injectivity of both source and range on $U$ gives

$$
 s(g)=s(h)\quad\Longleftrightarrow\quad g=h
 \quad\Longleftrightarrow\quad r(g)=r(h).
$$

Consequently $K|_{\Delta X}=\Delta G$.

Extension by zero embeds

$$
 B=C_r^*(K,\mathcal L|_K)\ \hookrightarrow\
 C_r^*(G\times G,\mathcal L).
$$

For the reduced-norm assertion, decompose each source fibre of
$G\times G$ into left $K$-cosets. Restricted to $C_c(K,\mathcal L|_K)$,
its regular representation is a direct sum of regular $K$
representations: multiplication by a unit vector in the line over a
coset representative implements the unitary identification. Conversely,
the coset containing the unit supplies the regular representation of
$K$ at that unit. The two reduced norms therefore agree.

Restriction to the closed invariant subset $\Delta X$ gives a
surjective $*$-homomorphism

$$
 B\longrightarrow C_r^*(\Delta G,\mathcal L|_{\Delta G}).
$$

For a diagonal unit, its entire $K$ source fibre lies in $\Delta G$,
so restriction decreases the reduced norm. The restriction map on
compactly supported sections has dense range: extend sections locally
from the closed subset in line-bundle trivializations and use a finite
partition of unity on each compact support. The completed image is
closed, proving surjectivity. This does not identify the kernel with
the complementary reduction ideal and needs no inner exactness.

The diagonal line $L_g\otimes\overline{L_g}$ is canonically trivial.
For a unit vector $e\in L_g$, the tensor $e\otimes\overline e$ is
independent of $e$. These local descriptions form a continuous unit
section compatible with multiplication and involution. Thus the last
algebra is $C_r^*(G)$.

We have realised $C_r^*(G)$ as a $C^*$-subquotient of
$A\otimes_{\min}\overline A$. Exactness passes to subalgebras and
to $C^*$-quotients; for the latter, use Kirchberg's theorem as recalled
in Introduction, Theorem 1.1 and Section 4, Application 2 of {cite}`Dadarlat2001`,
applying it to unitizations when necessary. All algebras here are
separable. This proves the assertion.
:::

:::{prf:proof}

*Proof of {prf:ref}`cor-gex-exactness-equivalences`.* If $G$ is amenable at infinity, its action witness is second countable
by our convention, so
(Proposition 9.2 of {cite}`AnantharamanDelaroche2026`) gives KW-exactness.
KW-exactness implies exactness of $C_r^*(G)$ by
Proposition 9.1 of {cite}`AnantharamanDelaroche2026`, and {prf:ref}`thm-gex-general-etale-exactness`
gives the converse implication to amenability at infinity.
Apply Theorem 3.2 of {cite}`LaLonde2019` directly to a Fell line bundle:
it is separable and saturated, the groupoid has its counting Haar
system, and the unit algebra $C_0(G^{(0)})$ is nuclear and hence exact.
Thus KW-exactness implies exactness of every twisted reduced algebra.
Exactness for every twist implies
exactness for some twist, and {prf:ref}`thm-gex-twisted-exactness`
then gives exactness of the untwisted algebra.
{prf:ref}`thm-gex-general-etale-exactness` supplies the open
witness with a section from exactness. Such a witness is an
ordinary witness, completing the first seven equivalences.
Proposition 6.16 of {cite}`AnantharamanDelaroche2026` identifies strong amenability at
infinity with amenability of $\beta_rG\rtimes G$. By
Theorem 9.5 of {cite}`AnantharamanDelaroche2026`, strong amenability at infinity implies
nuclearity of $C_r^*(\beta_rG\rtimes G)$, which implies its
exactness, which in turn implies exactness of $C_r^*(G)$.
This proves the last three equivalences, without assuming that
$\beta_rG$ is metrizable.
:::

:::{prf:remark}
:label: rem-gex-diagonal-argument

The diagonal argument of the proof of {prf:ref}`thm-gex-twisted-exactness` uses only the étale topology and exactness of
the given twisted algebra. In particular, it needs no principality,
compact unit space, or inner exactness hypothesis. The proof does not
identify the kernel of the diagonal restriction map with the ideal
associated to the complementary open reduction.
:::

(sec-gex-weak-boundary)=
## Weak containment, boundaries, and exact actions

The additional control on the anchor permits a direct use of Kranz's
weak-containment theorem. The following proof invokes his theorem in
its strong-amenability form, rather than assuming that weak containment
alone supplies amenability.

:::{prf:proof}

*Proof of {prf:ref}`thm-gex-weak-containment`.* Exactness of $C_r^*(G)$ gives strong amenability at infinity by
{prf:ref}`thm-gex-general-etale-exactness`. By
Proposition 6.16 of {cite}`AnantharamanDelaroche2026`, this is equivalent to amenability
of the action on $\beta_rG$, which is the definition used by
Kranz. Together with injectivity
of the canonical quotient $C^*(G)\to C_r^*(G)$, this implies
amenability by Theorem 5.6 of {cite}`Kranz2023`; that theorem does not
require compact units. If instead $C_r^*(G,L)$ is exact for one
Fell line bundle, {prf:ref}`thm-gex-twisted-exactness` supplies
exactness of $C_r^*(G)$. The weak-containment hypothesis used
in both cases is the untwisted one.
:::

:::{prf:lemma}
:label: lem-gex-proper-action-embedding

Let an étale groupoid $G$ act on a locally compact Hausdorff
space $Y$ with proper surjective anchor $p$. Pullback defines
an isometric inclusion $C_r^*(G)\hookrightarrow C_r^*(Y\rtimes G)$.
:::

:::{prf:proof}
The projection $Y\rtimes G\to G$ is proper, being the pullback
of $p$ along $r$, so $f(g)$ defines a compactly supported
continuous function upstairs whenever $f\in C_c(G)$.
Pullback preserves convolution and involution. For $y\in Y$,
the source fibre upstairs is
$\{(gy,g):s(g)=p(y)\}$, identified with $G_{p(y)}$.
The regular representation on pulled-back functions is
therefore the regular representation at $p(y)$.
Surjectivity of $p$ gives equality of the suprema of these
norms. No openness or metrizability of $Y$ is needed.
:::

Assume now that $X$ is compact. We use
$Z=\partial_FG$ in the sense of Theorems 4.9 and 4.19 of {cite}`KennedyKimLiRaumUrsu2024`.
By Theorem 4.20 of {cite}`KennedyKimLiRaumUrsu2024` it agrees with the boundary
constructed in Theorem 4.11 of {cite}`Borys2020`.
Thus $C(Z)$ is a commutative equivariantly injective extension
of $C(X)$, and its anchor $\pi:Z\to X$ is onto.
Equivariant unital completely positive maps between the
commutative algebras are understood as $C(X)$-maps, as in
Proposition 3.10 of {cite}`KennedyKimLiRaumUrsu2024`. In particular, evaluating such
a map gives probabilities on the correct anchor fibres.

:::{prf:proof}

*Proof of {prf:ref}`thm-gex-furstenberg-boundary`.* If $C_r^*(G)$ is exact, choose a second-countable amenable
witness $p:Y\to X$ by {prf:ref}`thm-gex-general-etale-exactness`.
It is compact because $X$ is compact. Equivariant injectivity
extends the identity of $C(X)$ to a $G$-equivariant unital
completely positive map $T:C(Y)\to C(Z)$.
For $z\in Z$ let $\nu_z$ represent the state
$f\mapsto T(f)(z)$. These probabilities depend weak-$*$ continuously
on $z$, and

$$
 p_*\nu_z=\delta_{\pi(z)},\qquad \nu_{gz}=g_*\nu_z.
$$

The first identity follows by testing $C(X)$; it puts the
measure on the closed fibre $Y_{\pi(z)}$. The second is
the fibrewise covariance of $T$, or follows by evaluating
bisection covariance with a base cutoff equal to one.

Here is the amenability transfer with no countability
assumption on $Z$. Choose nonnegative continuous compactly
supported approximate invariant densities $f_i$ for
$Y\rtimes G$, with fibre masses at most one and converging
to one, using Proposition 4.3 of {cite}`AnantharamanDelaroche2026` for the second-countable
étale groupoid $Y\rtimes G$. Set

$$
 F_i(z,h)=\int_{Y_{\pi(z)}} f_i(y,h)\,d\nu_z(y).
$$

Each $F_i$ is continuous. Indeed, extend $f_i$ from the
closed fibre product to $Y\times G$, using normality of
this second-countable locally compact space and a compact
cutoff in $G$. On a compact product, approximate that
extension uniformly by finite sums $a(y)b(h)$ and use
weak-$*$ continuity of $\nu_z$. This argument places no
metric requirement on $Z$. The support is contained in
the closed pullback of the compact projection of
$\operatorname{supp} f_i$ inside $Z\times G$, and is compact.
Tonelli gives fibre masses at most one; their convergence
to one is uniform since $Y$ is compact. Equivariance gives

$$
 \sum_h|F_i(z,h)-F_i(g^{-1}z,g^{-1}h)|
 \leq\int_Y\sum_h
 |f_i(y,h)-f_i(g^{-1}y,g^{-1}h)|\,d\nu_z(y).
$$

For a compact set of $(z,g)$ the integrands are controlled
on the compact pullback of its arrow projection to $Y$.
Their supremum tends to zero, proving amenability.
This is the groupoid form of the probability-transfer
argument behind (Lemma 4.4 and Theorem 4.5 of {cite}`KalantarKennedy2017`).

Conversely, amenability of $Z\rtimes G$ makes its reduced
algebra nuclear by Proposition 9.4 of {cite}`AnantharamanDelaroche2026`, which
explicitly permits a non-second-countable fibrewise compact
witness. {prf:ref}`lem-gex-proper-action-embedding` embeds
$C_r^*(G)$ in that algebra, so it is exact. If a countable
amenable witness is desired, {prf:ref}`lem-gex-general-metrizable-witness`
applies to $G$; no assertion that $Z$ itself is metrizable follows.
:::

:::{prf:corollary}
:label: cor-gex-exact-action-descent

Let $G$ be a second-countable locally compact Hausdorff étale
groupoid and $Y$ a locally compact Hausdorff $G$-space with
proper surjective anchor. If $C_r^*(Y\rtimes G)$ is exact,
then $G$ is strongly amenable at infinity and admits a
second-countable amenable action with proper open surjective
anchor admitting a continuous section. In particular, this holds
when $Y$ is second countable
and $Y\rtimes G$ is KW-exact.
:::

:::{prf:proof}
{prf:ref}`lem-gex-proper-action-embedding` gives exactness of
$C_r^*(G)$, and {prf:ref}`thm-gex-general-etale-exactness`
applies. In the final case use Proposition 9.1 of {cite}`AnantharamanDelaroche2026`.
:::

This answers LaLonde's Question 1 in the étale case
(Question 1, author version p. 24 of {cite}`LaLonde2020`).
The output anchor is open as required by his convention,
even though openness was unnecessary for the input embedding.
The assertion concerns existence of a new amenable witness;
it does not repair the anchor of a specified witness.

(sec-gex-probability-extension)=
## Extensions and fixed-marginal probabilities

We prove {prf:ref}`thm-gex-general-kernel-infinity` by constructing
an action whose restriction to the kernel is amenable. We then retain
a section to prove {prf:ref}`thm-gex-strong-kernel-infinity`.
Spaces in this section are locally compact Hausdorff; countability is
specified where needed. Groupoids have open range and source maps.
The ordinary extension theorem assumes a Haar system only on $H$;
the strong theorem also allows a nonmetrizable kernel witness
when $G$ has a Haar system. If that witness is second countable,
only the target Haar system is needed. Neither version assumes
a Haar system on the kernel. The probability arguments also allow nonmetrizable
proper witnesses.
For a space $V$, write $\mathcal P(V)$ for its Radon probability
measures. On $\mathcal P(V)$, the weak-$*$ topology inherited from
$C_0(V)^*$ is also the topology of integration against bounded
continuous functions. In particular a compact family in
$\mathcal P(V)$ is uniformly tight. One can see the latter directly:
for each measure choose a compactly supported continuous function
between zero and one with integral greater than $1-\varepsilon$, and take
a finite subcover of the resulting neighbourhoods of the family.

(sec-gex-averaging-amenability-over-probability-measures)=
### Averaging amenability over probability measures

The use of fibre-supported probability measures to convexify an
amenable groupoid space appears in
Section 4.3, pp. 2354–2355 of {cite}`BonickeProietti2024`; for groups,
see also Lemma 4.4 of {cite}`KalantarKennedy2017`. We give the averaging
argument with compact-uniform estimates and then combine it with
Valov's selection theorem. In conjunction with the open anchor
constructed above, this yields a proper open probability anchor
with a section. Selection is used under the stated Polish-space
hypotheses. The subsequent induction argument handles a possibly
nonmetrizable strong witness by selecting probabilities on the
second-countable equivalence space.

:::{prf:lemma}
:label: lem-gex-probability-amenability-transfer

With the notation of [](#sec-gex-probability-extension), let $L$ act on $E$ and $Z$, with anchors $a:E\to L^{(0)}$ and
$\pi:Z\to L^{(0)}$. Suppose $E\rtimes L$ is amenable and there is
a continuous map $z\mapsto\nu_z\in\mathcal P(E)$ such that

$$
 \nu_z(E_{\pi(z)})=1,
 \qquad \nu_{lz}=l_*\nu_z.
$$

Then $Z\rtimes L$ is amenable. A Haar system on $L$ is not needed
for this assertion.
:::

:::{prf:proof}
Use continuous approximate invariant probability means, as in
Definition 4.1 of {cite}`AnantharamanDelaroche2026`. Projecting the means for $E\rtimes L$
to the $L$-coordinate gives continuous maps

$$
 e\longmapsto b_i^e\in\mathcal P(L^{a(e)})
$$

with

$$
 \|l_*b_i^{l^{-1}e}-b_i^e\|_1\longrightarrow0
 \quad\hbox{uniformly on compact subsets of }E\rtimes L.
$$

Continuity of these projected means is checked locally on $E$
by multiplying a test function on $L$ by a compactly supported
cutoff on $E$.
Define a probability measure on $L^{\pi(z)}$ by

$$
 B_i^z=\int_E b_i^e\,d\nu_z(e).
$$

For $f\in C_c(L)$, the function $e\mapsto b_i^e(f)$ is bounded
and continuous. Thus $z\mapsto B_i^z(f)$ is continuous. These
measures define continuous probability means on $Z\rtimes L$;
continuity for general compactly supported test functions follows
by approximation by finite sums of products in the $Z$ and $L$
coordinates.

Equivariance of $\nu$ gives

$$
 \|l_*B_i^{l^{-1}z}-B_i^z\|_1
 \leq \int_E\|l_*b_i^{l^{-1}e}-b_i^e\|_1\,d\nu_z(e).
$$

Fix a compact subset $K\subset Z\rtimes L$. The measures $\nu_z$
for $(z,l)\in K$ are uniformly tight. Given $\varepsilon>0$, choose a
compact $C\subset E$ for which their masses outside $C$ are less
than $\varepsilon$. The integrand is at most $2$, and tends to zero
uniformly on

$$
 \{(e,l):e\in C,\ l\in\operatorname{pr}_L(K),\ a(e)=r(l)\},
$$

which is compact. The displayed error therefore has limiting
supremum at most $2\varepsilon$, uniformly on $K$. Since $\varepsilon$ is
arbitrary, the means $B_i$ prove amenability.
:::

:::{prf:lemma} Fibrewise probabilities and sections
:label: lem-gex-probability-convexification

Let $p:S\to B$ be a proper surjection of locally compact
Hausdorff spaces. Then

$$
 \mathcal P_B(S)=\{(x,\nu)\in B\times B_+(S):
                          p_*\nu=\delta_x\}
$$

is locally compact Hausdorff with proper surjective anchor
to $B$. Here $B_+(S)$ is the positive unit ball of $C_0(S)^*$
with its weak-$*$ topology. If $S$ is an amenable space for
a groupoid over $B$, its pushforward action on $\mathcal P_B(S)$
is amenable. If $S,B$ are second countable and $p$ is open,
the probability anchor is open and has a continuous section,
and its space is second countable.
:::

:::{prf:proof}
Properness of $p$ makes $p_*$ weak-$*$ continuous, so the
displayed subset is closed in $B\times B_+(S)$. Its measures
have mass one and support in $p^{-1}(x)$: test the defining
equations against an approximate identity of $C_0(B)$, whose
pullback is an approximate identity of $C_0(S)$.
The fibre is precisely the compact space of probabilities
on $p^{-1}(x)$. This proves properness and surjectivity.
If $S$ is second countable the dual ball is metrizable.

Pushforward by the action is jointly continuous. Near a
given base and arrow, the source measures are supported
in one compact $p^{-1}(K)$ and the arrows lie in one compact
set. Extend a continuous test integrand from the closed
composable subset of their compact product and approximate
by finite sums of products. This proves convergence of
its integrals, also for nets and nonmetrizable $S$.
{prf:ref}`lem-gex-probability-amenability-transfer`, applied
to the tautological probability map, proves amenability.
The lemma's compact-cutoff proof of tightness and transfer
does not require metrizability.

If $S,B$ are second countable and $p$ is open, they are Polish.
By Theorem 1.1 of {cite}`Valov2009`, the map
$\mathcal P(p):\mathcal P(S)\to\mathcal P(B)$ is soft;
in particular it is open and admits a continuous right inverse.
Its restriction over the Dirac subspace $\delta(B)$ is a base
change, hence remains open. This restriction is precisely the
anchor of $\mathcal P_B(S)$, under $x\leftrightarrow\delta_x$.
The narrow topology used by Valov agrees here with the weak-$*$
topology on probabilities, as observed at the start of this section.
Restricting the right inverse to $\delta(B)$ gives the desired
section $x\mapsto(x,\nu_x)$.

Thus an open second-countable amenable witness can be replaced
by one whose anchor is simultaneously proper, open, and equipped
with a section. This supplies a probability-space proof of the
open-anchor-to-section implication discussed in
Remarks 6.2 of {cite}`AnantharamanDelaroche2026`, where inaccuracies in Lassagne's argument
are noted.
:::

:::{prf:lemma} Strong induction through an equivalence
:label: lem-gex-strong-equivalence

With the notation of [](#sec-gex-probability-extension), let $T$ be a second-countable locally compact Hausdorff
$(L,N)$-equivalence, with open anchors $b:T\to L^{(0)}$
and $d:T\to N^{(0)}$. If $N$ has a proper amenable witness
$a:W\to N^{(0)}$ with a continuous section, then $L$ has
such a witness, not necessarily second countable. The original
$W$ need not be second countable. If $W$ is second countable,
the induced witness can also be chosen second countable.
:::

:::{prf:proof}
Induce the space

$$
 S=(T*_d W)/N,\qquad p([t,w])=b(t),
$$

where $(t,w)n=(tn,n^{-1}w)$. The action is free and proper,
so its quotient is locally compact Hausdorff and the quotient
map is open (Lemma 2.1.11 and Proposition 2.1.12 of {cite}`AnantharamanDelarocheRenault2000`).
Their proofs apply without second countability: the action
projection is an open base change of the range map; properness
makes the orbit relation closed. An open quotient by this closed
relation is Hausdorff, and images of relatively compact
neighbourhoods give local compactness.
For compact $K\subset L^{(0)}$, openness of $b$ gives a
compact $C\subset T$ with $b(C)=K$: choose finitely many
relatively compact neighbourhoods whose images cover $K$
and intersect their closed union with $b^{-1}(K)$.
Every class over $K$ has a representative with $t\in C$,
and $C*_dW$ is compact since $a$ is proper. Hence $p$
is proper and onto.

We detail amenability of the induced action, including the
nonmetrizable case. Put $P=S\rtimes L$, $Q=W\rtimes N$ and
$U=T*_dW$. This is a $(P,Q)$-equivalence. Its map to $S$
is a base change of $b$, under the homeomorphism

$$
 (t,w)\longmapsto(t,[t,w])\quad
 U\cong T*_b S.
$$

The inverse uses the continuous division map of the principal
$N$-action: if $t'=tn$, replace $(t',w')$ by $(t,nw')$.
The other anchor $U\to W$ is the base change of $d$.
Valov's theorem gives probability systems on $b$ and $d$,
and their base changes give continuous Radon probability
systems $\alpha_x$ and $\beta_v$ on the two anchors of $U$.
To verify continuity after a possibly nonmetrizable base
change, restrict parameters to a compact neighbourhood,
truncate the original probabilities to a common compact
set using tightness, and approximate a test function on
the closed pullback by finite products. Tail errors tend
to zero. Compact approximation also proves the measures
are Radon.

The following is the explicit averaging argument for
equivalence invariance (Theorem 2.2.17 of {cite}`AnantharamanDelarocheRenault2000`).
Let $m_i^v$ be approximate invariant means on $Q^v$.
For $u\in U$ put
$p_i^u=(h\mapsto uh)_*m_i^{s_U(u)}$, and average these
against $\alpha_x$ to obtain $p_i^x$ on $r_U^{-1}(x)$.
These are continuous Radon probabilities: integrate
compact tests, truncate the parameter probabilities
uniformly on compact sets, and then use finite-product
approximation. Norm one follows from the same cutoffs.
For a compact arrow set $D\subset P$, choose compact
$C\subset U$ carrying mass greater than $1-\eta$ for
all $\alpha_x$, $x\in r(D)\cup s(D)$.
When $g\in D$ and $u,v\in C$ have the appropriate anchors,
the division element $h$ with $v=(gu)h$ ranges over a compact
subset of $Q$. Approximate invariance of $m_i$ therefore gives
$\|g_*p_i^u-p_i^v\|\to0$ uniformly for these triples.
Averaging and bounding the complement of $C\times C$ gives

$$
 \sup_{g\in D}\|g_*p_i^{s(g)}-p_i^{r(g)}\|
 \leq o_i(1)+4\eta.
$$

For each $u$, push $\beta_{s_U(u)}$ forward by the division
map $v\mapsto g$ determined by $gv=u$, obtaining $k^u$
on $P^{r_U(u)}$. This continuous probability system is
exactly $P$-equivariant. Thus
$M_i^x=\int k^u\,dp_i^x(u)$ are continuous means on $P^x$
whose invariance errors are bounded by the displayed
errors. Letting $\eta\downarrow0$ proves that $P$ is
amenable. All selections came from the original
second-countable bibundle, not from an arbitrary
nonmetrizable open map.

Let $\sigma$ be the section of $a$ and put
$F(t)=[t,\sigma(d(t))]$. Choose continuous probabilities
$\lambda_x$ on $b^{-1}(x)$ by Valov's theorem. Then

$$
 x\longmapsto (x,F_*\lambda_x)
$$

is a section of $\mathcal P_{L^{(0)}}(S)$.
Pushforward is narrow continuous by testing bounded
continuous functions composed with $F$, and is Radon
by compact approximation. {prf:ref}`lem-gex-probability-convexification`
makes this proper probability witness amenable.
If $W$ is second countable, so are the closed fibre product, its
open quotient $S$, and its fibrewise probability space.
Unlike the construction in Proposition 6.7 of {cite}`AnantharamanDelaroche2026`, this
argument requires no continuous section of $b$.
:::

(sec-gex-the-coset-space-and-its-continuous-probability-m)=
### The coset space and its continuous probability measures

Let $c:G\to H$ be continuous and strongly surjective, put
$X=G^{(0)}$, and write $N=c^{-1}(H^{(0)})$. Inversion and strong
surjectivity show that

$$
 g\longmapsto (s(g),c(g))
 \quad\hbox{maps }G\hbox{ openly onto }
 M=\{(x,h)\in X\times H:c^{(0)}(x)=s(h)\}.
$$

Its fibres are exactly the left $N$-orbits: two arrows $g,g'$
have the same image precisely when $g'=ng$ for an arrow $n\in N$.
Consequently $M$ is the topological quotient $N\backslash G$.
Its anchor is $t(x,h)=x$, and its left $G$-action is

$$
 l\cdot(s(l),h)=(r(l),h c(l)^{-1}).
$$ (eq-gex-coset-left-action)

The groupoid $M\rtimes G$ is equivalent to $N$. Explicitly the
equivalence space is $G$, with left multiplication by $N$, and
right action of $M\rtimes G$ given by $g\cdot([g],l)=gl$.
The anchors are $r:G\to X$ and $g\mapsto[g]\in M$.
They are open and onto; the actions are free and proper and their
orbit spaces are $M$ and $X$, respectively. This is also the
closed-subgroupoid case of Proposition 2.4 of {cite}`AnantharamanDelaroche2026`.

Let $(\lambda_u)_{u\in H^{(0)}}$ be a right Haar system on $H$,
obtained by inversion from a left Haar system. Choose
$w\in C_0(H)$ strictly positive such that

$$
 0<A(u):=\int_{H_u}w(h)\,d\lambda_u(h)<\infty,
 \qquad A\in C_0(H^{(0)}).
$$

Here is an explicit existence argument. Choose nonnegative
$f_j\in C_c(H)$ whose positivity sets cover $H$. Choose constants
$a_j>0$ such that both
$\sum_j a_j\|f_j\|_\infty$ and
$\sum_j a_j\|u\mapsto\int f_j\,d\lambda_u\|_\infty$ are finite.
Then $w=\sum_j a_jf_j$ has the required properties. Set

$$
 \rho(h)=\frac{w(h)}{A(s(h))},\qquad
 \int_M F\,d\mu_x
   =\int_{H_{c^{(0)}(x)}}F(x,h)\rho(h)\,d\lambda_{c^{(0)}(x)}(h).
$$

Thus $\mu_x\in\mathcal P(M_x)$, and $x\mapsto\mu_x$ is
continuous. For compactly supported test functions this follows
from the Haar-system property and approximation by products in
the $X$ and $H$ coordinates; total mass one then gives continuity
in $\mathcal P(M)$.

For $l\in G$, put $k=c(l)$. Right invariance of the Haar system
shows that, on the target coset fibre, the measure $l_*\mu_{s(l)}$
has density $\rho(h'k)$ with respect to $\lambda_{c^{(0)}(r(l))}$,
whereas $\mu_{r(l)}$ has density $\rho(h')$. Hence these measures
are equivalent, with a strictly positive continuous density ratio.
For $n\in N$, that ratio is one, so

$$
 n_*\mu_{s(n)}=\mu_{r(n)}.
$$ (eq-gex-kernel-marginal-invariance)

(sec-gex-compact-fibers-with-a-weighted-action)=
### Compact fibres with a weighted action

:::{prf:proposition}
:label: prop-gex-fixed-marginal-space

With the notation of [](#sec-gex-the-coset-space-and-its-continuous-probability-m), let $E$ be a second-countable
locally compact $G$-space and let $q:E\to M$ be a continuous
$G$-equivariant proper surjection. There is a second-countable
locally compact $G$-space $Z$ with proper surjective anchor
$\pi:Z\to X$, together with a continuous map
$Z\to\mathcal P(E)$ that is equivariant for $N$ and supported
on the corresponding anchor fibres of $E$.
If $q$ has a continuous section $u:M\to E$, then $\pi$
has the continuous section $x\mapsto(x,u_*\mu_x)$.
:::

:::{prf:proof}
Let $B_+(E)$ denote the weak-$*$ compact positive part of the
unit ball of $C_0(E)^*$. Define

$$
 Z=\{(x,\nu)\in X\times B_+(E):q_*\nu=\mu_x\},
 \qquad \pi(x,\nu)=x.
$$

Since $q$ is proper, $q^*C_0(M)\subset C_0(E)$. The defining
equations are therefore weak-$*$ closed, so $Z$ is closed in
$X\times B_+(E)$. Every such $\nu$ has total mass one and is
supported on $(tq)^{-1}(x)$: its pushforward is the probability
measure $\mu_x$ supported on $M_x$.

Each fibre is nonempty. Indeed, the positive norm-one functional
$f\circ q\mapsto\mu_x(f)$ on $q^*C_0(M)$ extends to a positive
norm-one functional on $C_0(E)$, by the positive form of the
Hahn–Banach theorem. This extension is the required measure.
As $C_0(E)$ is separable, $B_+(E)$ is compact metrizable.
Thus $Z$ is second countable and locally compact, and $\pi$ is
proper and surjective. The map $(x,\nu)\mapsto\nu$ is continuous
into $\mathcal P(E)$.

Write $q(e)=(s(l),h)$ when $l$ and $e$ are composable. Define
the action by the following formula for $f\in C_c(E)$:

$$
 \int_E f\,d(l\star\nu)
 =\int_E f(le)
       \frac{\rho(hc(l)^{-1})}{\rho(h)}\,d\nu(e).
$$ (eq-gex-weighted-measure-action)

This gives a Radon probability measure. In fact, pushing forward
by $q$, right invariance of the Haar system gives, for $F\in C_c(M)$,

$$
\begin{aligned}
 \int_E F(q(le))\frac{\rho(hk^{-1})}{\rho(h)}\,d\nu(e)
 &=\int_{H_{c^{(0)}(s(l))}}
      F(r(l),hk^{-1})\rho(hk^{-1})\,d\lambda_{c^{(0)}(s(l))}(h)\\
 &=\int_{H_{c^{(0)}(r(l))}}
      F(r(l),h')\rho(h')\,d\lambda_{c^{(0)}(r(l))}(h').
\end{aligned}
$$

The same calculation with $F=1$ proves total mass one.
Consequently $l\star\nu\in Z_{r(l)}$. The weights multiply
correctly under composition: if $l_1,l_2$ are composable, then

$$
 \frac{\rho(hc(l_2)^{-1})}{\rho(h)}
 \frac{\rho(hc(l_2)^{-1}c(l_1)^{-1})}{\rho(hc(l_2)^{-1})}
 =\frac{\rho(hc(l_1l_2)^{-1})}{\rho(h)}.
$$

Units act identically, so this defines a left action on $Z$.

We check joint continuity, including the potentially unbounded
weight. Let $l_j\to l$ and $(s(l_j),\nu_j)\to(s(l),\nu)$, and
fix $f\in C_c(E)$. The arrows $l_j$ and $l$ lie in a compact
set $J\subset G$. Whenever the integrand in
{eq}`eq-gex-weighted-measure-action` is nonzero, $e$ belongs to

$$
 C=\{l'^{-1}e':l'\in J,\ e'\in\operatorname{supp} f,\ r(l')=(tq)(e')\},
$$

which is compact. The integrand is continuous on the closed
composable-pair space and its weight is bounded on $J*C$,
because $\rho$ is strictly positive. It is zero off $J*C$ within
that composable-pair space. Tietze extension, followed by
multiplication by a function in $C_c(E)$ equal to one on $C$,
extends the integrand to $J\times E$ with compact support in
the $E$ coordinate. Approximation by finite sums of products
then proves convergence of the integrals. Thus the action is
continuous in the weak-$*$ topology on $Z$.

Finally, if $n\in N$ then $c(n)$ is a unit, and the weight in
{eq}`eq-gex-weighted-measure-action` is identically one. Therefore
$n\star\nu=n_*\nu$, which preserves the prescribed marginal by
{eq}`eq-gex-kernel-marginal-invariance`. The map $Z\to\mathcal P(E)$ has precisely
the $N$-equivariance asserted in the statement.
If $u$ is a section of $q$, the measure $u_*\mu_x$ has
marginal $\mu_x$ and gives a section of $\pi$. For a bounded
continuous $f$ on $E$, the function $f\circ u$ is bounded
continuous on $M$, so this section is continuous. Properness
of $u$ is not needed.
:::

(sec-gex-the-general-kernel-theorem)=
### The general kernel theorem

:::{prf:proof}

*Proof of {prf:ref}`thm-gex-general-kernel-infinity`.* Use the coset $G$-space $M$ constructed above, and set $L=M\rtimes G$.
It is second countable with open range and source maps.
Since $L$ is equivalent to $N$, Proposition 6.6 of {cite}`AnantharamanDelaroche2026` supplies
a second-countable amenable $L$-space $E$ with proper surjective
anchor $q:E\to M$. More explicitly, start with a second-countable
witness for $N$, as required by our convention. The induced space
in that proposition is an open quotient of a closed subspace of the
product of this witness with the equivalence space $G$, and is therefore
second countable. No countability reduction or Haar system on $G$
is used here.

Equivalently, $E$ is a $G$-space, $q$ is $G$-equivariant, and

$$
 E\rtimes G\cong E\rtimes(M\rtimes G)
$$

is amenable; see Lemma 1.17(ii) of {cite}`AnantharamanDelaroche2026`. Restricting the action
to $N$ shows that $E\rtimes N$ is amenable. Here $N$ is a closed
wide subgroupoid with open range by strong surjectivity
(Proposition 1.26(i) of {cite}`AnantharamanDelaroche2026`), and
$E\rtimes N$ is a closed subgroupoid of $E\rtimes G$.
More explicitly, its inclusion $i$ induces the proper injective map
$\gamma\mapsto(r(\gamma),i(\gamma),s(\gamma))$ into
$E\times(E\rtimes G)\times E$: its image is the closed graph of the
range and source maps on the closed subgroupoid $E\rtimes N$.
Thus $i$ is faithful and locally proper in the sense of
Definition 1.29 of {cite}`AnantharamanDelaroche2026`. The associated generalised morphism has
the same properties by Proposition 1.34 of {cite}`AnantharamanDelaroche2026`, so
(Proposition 4.8 of {cite}`AnantharamanDelaroche2026`) gives amenability of $E\rtimes N$ without
requiring a Haar system on $N$.

{prf:ref}`prop-gex-fixed-marginal-space` gives a $G$-space $Z$
with proper surjective anchor $\pi:Z\to X$ and a continuous
$N$-equivariant probability-measure map into $E$.
{prf:ref}`lem-gex-probability-amenability-transfer` now proves that
$Z\rtimes N$ is amenable.

The homomorphism

$$
 c_Z:Z\rtimes G\longrightarrow H,\qquad (z,g)\longmapsto c(g)
$$

is strongly surjective. Its unit map is $c^{(0)}\pi$, which is
onto, and its range-fibre maps are onto by strong surjectivity
of $c$. More precisely, $(r,c_Z)$ is the base change of the open
surjection $(r,c)$ along $\pi$. Its kernel is $Z\rtimes N$.
The amenable-kernel extension theorem
(Proposition 6.11 of {cite}`AnantharamanDelaroche2026`), with the assumed amenability at
infinity of $H$, implies that $Z\rtimes G$ is amenable at infinity.
As noted in [](#sec-gex-preliminaries), that result requires no
Haar system on $Z\rtimes G$ or its kernel $Z\rtimes N$.
Since $\pi$ is proper and surjective,
Proposition 6.4(ii) of {cite}`AnantharamanDelaroche2026` implies that $G$ is amenable at infinity.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-gex-strong-kernel-infinity`.* Use the same coset space $M=N\backslash G$ and put $L=M\rtimes G$.
Its equivalence with $N$ has the second-countable bibundle $G$.
{prf:ref}`lem-gex-strong-equivalence` gives a strong amenable
$L$-witness. If the original $N$-witness is second countable,
the induced witness is already second countable by that lemma.
Otherwise, the Haar system of $G$ supplies one on $L$, and
{prf:ref}`lem-gex-general-metrizable-witness` gives a second-countable
witness while retaining a section. In either case denote the
result by $q:E\to M$ and its section by $u:M\to E$.
This is the only use of the source Haar system; no countability
reduction is applied to $N$.

As in the ordinary proof, $E\rtimes N$ is amenable.
{prf:ref}`prop-gex-fixed-marginal-space` now gives
$Z\to X$ together with the explicit section
$x\mapsto(x,u_*\mu_x)$. On $N$ the weighted action
{eq}`eq-gex-weighted-measure-action` is ordinary pushforward,
so {prf:ref}`lem-gex-probability-amenability-transfer` gives
amenability of $Z\rtimes N$.
The strongly surjective map $c_Z:Z\rtimes G\to H$
has this amenable kernel. Its source and target are second
countable. As explained in [](#sec-gex-preliminaries),
the amenable-kernel argument does not require a Haar system
on the source. The strong form
of Proposition 6.11 of {cite}`AnantharamanDelaroche2026`, applied to a countable
strong $H$-witness if necessary, gives strong amenability
at infinity of $Z\rtimes G$.
Finally compose its proper witness anchor with $Z\to X$.
The composition is proper and onto, and the two sections
compose to a section. The associated action of $G$ is
amenable, as in Proposition 6.4(iii) of {cite}`AnantharamanDelaroche2026`.
This proves the assertion without openness of $c^{(0)}$
or a Haar system on the kernel.
:::

:::{prf:corollary}
:label: cor-gex-etale-extension-exactness

Let $c:G\to H$ be as in {prf:ref}`thm-gex-general-kernel-infinity`,
and suppose that $G$ and $H$ are étale and that $\ker c$ is KW-exact.
If $H$ is KW-exact, then $G$ is KW-exact, and every twisted reduced
algebra of $G$ is exact.
:::

:::{prf:proof}
Since $H^{(0)}$ is open, the kernel is an open étale subgroupoid
of $G$. {prf:ref}`cor-gex-exactness-equivalences` makes the kernel
and $H$ amenable at infinity. Apply
{prf:ref}`thm-gex-general-kernel-infinity` and then
{prf:ref}`cor-gex-exactness-equivalences` to $G$.
:::

(sec-gex-graphical-convergence)=
## Graphical quotients with a free strong limit

We construct exact marked groups whose reduced norms converge to
those of a free group, but whose Cayley graphs have no common
property-A approximation. The norm assertion is the main issue.
Short relations disappearing only gives convergence of moments;
it gives no upper bound on operator norms. We obtain the upper
bound by summing Green functions over entire normal subgroups.

Fix a free group $F_d$ with symmetric free alphabet of size
$Q=2d$. Word length and literal reduction in this section refer
to this alphabet. A graph labelling assigns a letter to each
oriented edge and its inverse to the reverse edge. It is
*proper* when the outgoing labels at every vertex are
distinct. An immersed path then has a freely reduced label.
The graphical group of a connected labelled graph $\Theta$ is
$F_d/N_\Theta$, where $N_\Theta$ is the normal closure of the
labels of its closed paths. Simple cycles generate the same
normal subgroup. A *piece* is a labelled path with two
distinct immersions in $\Theta$. We use the graphical
$C'(\lambda)$ condition that each piece has length less
than $\lambda$ times the length of every simple cycle
containing it. Our labels will satisfy the stronger bound
that every piece has length less than $\lambda\,\operatorname{girth}(\Theta)$.
These are the ordinary graphical notions of {cite}`Gruber2015`,
without identifying immersions by label-preserving automorphisms.
A family of bounded-degree graphs has *uniform property A*
if, for every error $\varepsilon>0$ and distance $R$, it admits normalised
positive definite kernels with error at most $\varepsilon$ on pairs at
distance at most $R$ and with a propagation bound common to the family.
Equivalently one may use unit vectors with common support and variation
bounds, as in Proposition 2.4 of {cite}`Sako2014`. We spell out why the
constants can be chosen uniformly over the family. A normalised
positive definite kernel of propagation $S$ defines a positive
operator $T$ on $\ell^2$ of each graph, with $\|T\|\leq M_S$,
where $M_S$ is the common bound on the sizes of $S$-balls.
Its square-root columns have norm one and satisfy
$\|T^{1/2}\delta_x-T^{1/2}\delta_y\|^2
=2-2\operatorname{Re}k(x,y)$.
One polynomial approximating the square root on $[0,M_S]$
therefore approximates all these columns uniformly. If its
degree is $n$, its columns have propagation at most $nS$.
Normalise them and take coordinatewise absolute values to
obtain nonnegative unit vectors with uniform support and
variation bounds. Conversely, their Gram kernels have at most
twice the support radius as propagation. This argument works
componentwise and needs no metric assigning finite distances
between different graphs.

:::{prf:theorem}
:label: thm-gex-strong-graphical-limit

With the notation of [](#sec-gex-graphical-convergence), for some fixed finite $d\geq2$ there are quotients
$p_n:F_d\to\Gamma_n$ with the following properties:

- (i) each $\Gamma_n$ is hyperbolic;
- (ii) the marked groups $\Gamma_n$ converge to $F_d$, and
  for every $f\in\mathbb C[F_d]$,

  $$
   \|\lambda_{\Gamma_n}(p_n(f))\|
         \longrightarrow\|\lambda_{F_d}(f)\|;
  $$
- (iii) the marked Cayley graphs of $\Gamma_n$ do not have
  uniform property A.
:::

We first establish the analytic and combinatorial estimates
which yield the strong convergence in part (ii).

(sec-gex-proper-labels-over-one-fixed-alphabet)=
### Proper labels over one fixed alphabet

Let $\Theta$ be a finite simple graph with $V$ vertices,
maximum degree $q$, and girth $g$. Choose one orientation
of each unoriented edge, and use the uniform law on all
proper labellings by the $Q$ signed letters. Put
$A=Q-2(q-1)>1$. The set of proper labellings is nonempty:
successively labelling edges excludes at most $2(q-1)$
letters at each step.

:::{prf:lemma}
:label: lem-gex-proper-labels

With the notation of [](#sec-gex-graphical-convergence), conditional on any prescribed collection of other edge
variables, every atom of one unexposed variable has
probability at most $A^{-1}$. For distinct immersed
oriented paths of length $\ell$ with $2\ell<g$, the
probability that their label words agree is at most
$A^{-\ell/2}$.
Consequently, for graphs $\Theta_n$ with $g_n\to\infty$
and $V_n\leq C e^{bg_n}$, graphical $C'(\lambda)$ holds
with probability tending to one if $0<\lambda<1/2$ and

$$
 \frac{\lambda}{2}\log A>
       2b+2\lambda\log(q-1).
$$ (eq-gex-label-alphabet)
:::

:::{prf:proof}
Given all other variables, the remaining edge is uniform
on its legal letters, at least $A$ in number. Conditioning
on a smaller collection is a mixture of these full
conditional laws. Successive exposure thus bounds every
joint atom on $k$ distinct edges by $A^{-k}$.
This is a conditional bound, not an independence assertion.

The two paths of length $\ell$ are simple. If they use
the same oriented edge in one aligned position, agreement
of words and properness propagate in both directions,
forcing equality of the paths. An oppositely oriented
copy in an aligned position would require a letter to
equal its inverse. In the remaining case the $\ell$
equalities compare distinct edge variables, possibly
with inversion. Form a multigraph whose vertices are
these variables and whose edges are the equality
constraints. Each variable occurs at most once in each
path, so this graph has maximum degree two and no loops.
A spanning forest has at least $\ell/2$ edges, including
when a component consists of two parallel constraints.
Expose a root variable in each component, then the
others in forest order. Each forest equation prescribes
one letter and costs at most $A^{-1}$. Discarding the
remaining equations gives the asserted bound.

There are at most $Vq(q-1)^{\ell-1}$ immersed oriented
paths. Hence the probability of a collision is at most

$$
 V^2q^2(q-1)^{2\ell-2}A^{-\ell/2}.
$$

Take $\ell=\lceil\lambda g_n\rceil$. Under
{eq}`eq-gex-label-alphabet` this tends to zero. In the
absence of a collision every piece has length at most
$\ell-1<\lambda g_n$, as required.
:::

(sec-gex-green-functions-and-first-hit-matrices)=
### Green functions and first-hit matrices

For a symmetric finitely supported probability $\mu$ generating
$F_d$, put $\rho=\|\lambda_{F_d}(\mu)\|$ and choose
$\rho<s_0<s$. Define the nonnegative functions

$$
 G_{\mu,s_0}(h)=\sum_{k\geq0}\mu^{*k}(h)s_0^{-k},
 \qquad
 H_{\mu,s}(h)=\sum_{k\geq1}k\mu^{*k}(h)s^{-k}.
$$

The first belongs to $\ell^2(F_d)$ because
$\|\mu^{*k}\|_2\leq\rho^k$. A spectral margin gives

$$
 H_{\mu,s}(h)\leq
 \left(\sup_{k\geq1}k(s_0/s)^k\right)G_{\mu,s_0}(h).
$$ (eq-gex-green-margin)

We require multiplicative upper bounds only for
*literally reduced* concatenations. They follow
from a finite-state encoding of the walk, in the spirit
of the Markovian linearisation of {cite}`BordenaveDubail2023`.
The following constant-clock version records the precise
resolvent parameter.

:::{prf:lemma}
:label: lem-gex-first-hit

With the notation of [](#sec-gex-graphical-convergence), there are nonnegative finite matrices $\mathsf K$ and $F_w$,
indexed by reduced words $w\in F_d$, such that, with
$f(w)=\|F_w\|$,

$$
\begin{aligned}
f(e)=1,\qquad
 \sigma^2:=\sum_w f(w)^2<\infty,\qquad
 B:=\sum_w f(w)f(w^{-1})\leq\sigma^2,
\end{aligned}
$$ (eq-gex-first-hit-l2)

$$
\begin{aligned}
G_{\mu,s_0}(w)\leq\|\mathsf K\|f(w),\qquad
 f(w_1\cdots w_k)\leq\prod_j f(w_j)
\end{aligned}
$$ (eq-gex-first-hit-product)

whenever the displayed concatenation is literally reduced.
:::

:::{prf:proof}
Let $R_\mu\geq1$ bound the length of every increment in $\operatorname{supp}\mu$.
Write each increment in reduced letters and pad it by
identity steps to length $R_\mu$. A base colour $0$ chooses
the increment with its $\mu$-probability; distinct
intermediate colours $(w,j)$ then execute its remaining
letters deterministically and return to $0$ at time $R_\mu$.
For $R_\mu=1$ there are no intermediate colours. This is a
nearest-neighbor-or-holding walk on the free tree with
finitely many colours, possibly nonreversible.
Discount each step by $z=s_0^{-1/R_\mu}$.
Its matrix Green function $\mathsf K(e,h)$ satisfies
$[\mathsf K(e,h)]_{00}=G_{\mu,s_0}(h)$.

Every matrix entry, as a function of $h$, is square
summable. Indeed, from an initial intermediate colour
finish its fixed suffix, then execute $k$ complete
increments, and finally the fixed prefix specified by
the terminal colour. Apart from finitely many times
before the first suffix ends, the entry is a fixed
finite scalar multiple of
$G_{\mu,s_0}(t^{-1}hp^{-1})$. The exceptional times
give finitely many point masses. The estimate
$\|G_{\mu,s_0}\|_2\leq(1-\rho/s_0)^{-1}$
proves the claim, even if $z>1$.

For $w\ne e$ let $F_w$ be the discounted first-hit
matrix for the first visit to group coordinate $w$,
with colours retained, and put $F_e=I$.
Tree separation and the Markov property give

$$
 F_{a_1\cdots a_m}=F_{a_1}\cdots F_{a_m},
 \qquad \mathsf K(e,w)=F_w\mathsf K(e,e)
$$

for a reduced word. All sums are nonnegative, and
first-hit paths are a subset of Green paths.
Thus $f(w)\leq\|\mathsf K(e,w)\|_{\mathrm{HS}}$,
also at $e$, and $f$ is square summable.
Take $\mathsf K=\mathsf K(e,e)$; the product estimate follows from
the operator norm and the estimate for $B$ from
Cauchy–Schwarz.
:::

:::{prf:lemma} Removing conjugating stems
:label: lem-gex-green-rotation

With the notation of [](#sec-gex-graphical-convergence), let $\mathcal W$ be a set of nonempty cyclically reduced
words closed under cyclic rotation, and let $\mathcal M$
be the union of their conjugacy classes. If $R$ bounds
the range of $\mu$, then

$$
 \sum_{h\in\mathcal M}G_{\mu,s}(h)
 \leq\sum_{|a|\leq R}\sum_{w\in\mathcal W}
                  H_{\mu,s}(awa^{-1}).
$$

In particular this is at most a finite constant depending
on $\mu,s_0,s$ times $\sum_{w\in\mathcal W}G_{\mu,s_0}(w)$.
:::

:::{prf:proof}
Consider an increment tuple $(a_1,\ldots,a_k)$ with
product $h\in\mathcal M$ and prefixes $x_j$.
Expand its increments into paths in the free tree.
The resulting path from $e$ to $h$ contains the
geodesic $[e,h]$, which meets the axis of $h$.
Some prefix $x_j$, $0\leq j<k$, is within $R$
of that axis. Choose one such $j$ deterministically.
The cyclically rotated tuple has product
$x_j^{-1}hx_j$ of length at most
$\ell(h)+2R$, where $\ell(h)$ is the cyclic length.
The map from tuples to the pair consisting of $j$
and the rotated tuple is injective and preserves
the scalar probability weight. Every resulting
short conjugate is $awa^{-1}$ with $|a|\leq R$
and $w\in\mathcal W$. Summing in $k$ proves the
inequality, with the factor $k$ giving $H$.

Use {eq}`eq-gex-green-margin`. For each of the finitely
many $a$, choose a positive-probability $\mu$-path
to $a$, of length $k_a$ and probability $p_a$,
and reverse it. Prepending the path to $a^{-1}$
and appending the path to $a$ gives

$$
 G_{\mu,s_0}(w)\geq
 p_a^2s_0^{-2k_a}G_{\mu,s_0}(awa^{-1}).
$$

The final assertion follows.
:::

(sec-gex-disk-diagrams-and-local-activities)=
### Disk diagrams and local activities

Fix $\lambda=1/12$. We use the following established
diagram input. A null word for a graphical $C'(\lambda)$
presentation has a finite contractible plane diagram
whose face boundaries embed, lift to simple cycles of
$\Theta$, and have no originating interior edges
(Lemma 2.13 and its proof, pp. 13–14 of {cite}`Gruber2015`).
An originating edge is one for which the two face lifts
agree along that edge; absence of such edges makes
every interior arc a piece. The diagrams are $(3,7)$-diagrams
after suppression of vertices of valence two.
Every nonsingular disk with more than one face has
a boundary face with one exterior arc and at most
three interior arcs, by the Greendlinger consequence
of the curvature formula
(Section 3.1, Lemma 3.7 and the following paragraph of {cite}`ArzhantsevaCashenGruberHume2019`).
We call a nonsingular disk made of these faces a
*disk packet*. This term will only keep track
of the blocks in a possibly singular diagram.

:::{prf:lemma}
:label: lem-gex-ownership

With the notation of [](#sec-gex-graphical-convergence), a disk packet with $F$ faces admits a decomposition of
its interior edges into oriented seams. Every seam
is an arc between two faces and has length less than
$\lambda$ times each incident perimeter. At each face
at most three seams are directed towards the face.
If $i_P,j_P$ denote their number and total length,
and $r_P,D_P$ those of the outgoing seams, then

$$
 i_P\leq3,\quad j_P\leq3\lambda L_P,\quad
 m:=\sum_Pi_P=\sum_Pr_P\leq3F,\quad
 \sum_Pj_P=\sum_PD_P=I.
$$

Here $L_P$ is the perimeter and $I$ the number of
interior physical edges. In particular the packet
boundary has positive length and

$$
 |\partial D|=\sum_PL_P-2I
                  \geq(1-6\lambda)\sum_PL_P.
$$ (eq-gex-packet-boundary)
:::

:::{prf:proof}
Repeatedly remove a boundary shell with at most three
current interior arcs. If the residual diagram has cut
vertices, split it into its disk blocks and continue.
Removing a face connected to the exterior through an
outer arc creates no hole. The remaining faces are
still embedded, and reducedness is inherited.
Direct each of that shell's current interior arcs
towards the removed face. The face on the other side
is constant along the interior of the arc: a change
of neighbor requires a branching vertex.
No removal merges two surviving interior arcs. Indeed, only
edges exposed to the exterior are deleted. If a surviving vertex
loses an incident edge, it lies on the new boundary; if its
valence becomes two, both remaining edges are boundary edges.
Suppressing that vertex therefore merges only boundary arcs.
Splitting at a cut vertex has the same property. Consequently
each current interior arc is an original interior arc (or a
subarc), and remains a graphical piece. Its length is less
than $\lambda$ times each original incident perimeter.
Every interior edge is assigned exactly when the
first of its incident faces is removed. The stated
identities and inequalities follow by counting these
assignments. Summing the incoming-length bound gives
$I\leq3\lambda\sum_PL_P$ and hence
{eq}`eq-gex-packet-boundary`.
:::

The seams form a connected plane dual multigraph with
$F$ vertices and at most $3F$ edges. We will need an
exponential count which includes arbitrary cycles and
multiple contacts in this graph.

:::{prf:lemma}
:label: lem-gex-plane-map-count

With the notation of [](#sec-gex-graphical-convergence), the oriented plane seam maps with $F$ vertices arising above,
with a starting incident dart at each nonisolated vertex and
an ordered pair of exterior corners (possibly equal), admit
at most $C_0^F$ combinatorial codes, where $C_0=2^{40}$.
The marked corners indicate the gaps containing the first
and last edges of the rooted outer boundary; its direction
is also recorded. Lengths and positions along face cycles
are not part of the map code.
:::

:::{prf:proof}
For a connected plane multigraph with $m$ edges and
$F\geq2$ vertices, choose a spanning tree canonically.
There are at most $4^{F-1}$ rooted plane-tree shapes.
Put $k=m-F+1$. The $2k$ remaining half-edges form
ordered lists in the $2F-2$ tree corners; the number
of distributions is at most
$\binom{2k+2F-3}{2F-3}\leq4^m$.
Cutting open a regular neighbourhood of the tree leaves
a disk; the remaining edges have a noncrossing pairing
there, with at most $4^k$ choices. Marking a directed
root costs at most $2m$. Thus the number is at most
$2m16^m\leq64^m$.
Seam directions cost $2^m$, and starting darts cost
at most $\prod_v\deg(v)\leq2^{2m}$.
There are $2m$ corners in total. An ordered pair of corners
and a boundary direction cost at most $8m^2\leq2^{4m}$.
Thus, for fixed $m$, all these choices cost at most $2^{13m}$.
Summing over $1\leq m\leq3F$ gives less than
$2^{39F+1}\leq2^{40F}$ for $F\geq2$.
The one-face map with no seam is a single code.
The root's position inside an exposed interval will
be recorded by its rooted face cycle, so there is
no omitted factor depending on a perimeter.
:::

Fix the walk and the matrices in {prf:ref}`lem-gex-first-hit`.
For every rooted oriented simple cycle $c$ in $\Theta$,
of length $L$, choose $k=i+r$ disjoint positive-length
contact intervals in their linear cyclic order, leaving
$k+1$ possibly empty gaps. Mark $i\leq3$ contacts
incoming and $r$ outgoing. Their total lengths are
$j$ and $D$, respectively, and we require
$j\leq3\lambda L$. No outgoing length restriction is
needed in the upper enumeration. Choose $b$ additional
weakly ordered cuts in the gaps, allowing repeated
positions and endpoints. Denote the resulting
$k+b+1$ retained words by $v_a$.
All are literally reduced because the cycle is
properly labelled.

For $0<t\leq1$ and $u>0$ define the nonnegative activity

$$
 Z_\Theta(t,u)=
 \sum_{c,\,\text{contacts},\,\text{cuts}}
       t^ru^b A^{(j-D)/2}\prod_a f(v_a).
$$ (eq-gex-local-activity)

All geometric cycles and roots are included, even
when they give the same word. The factor $A^{(j-D)/2}$
will cancel across seams. The two linear copies of
a rooted cycle's endpoint are distinguished.

For a nonempty *formal* word $p$, not necessarily
freely reduced, define

$$
 \widehat J(p;u)=
 \sum_{b\geq0}u^b
 \sum_{\ell_0+\cdots+\ell_b=|p|}
 \mathbf1_{\{p_0,\ldots,p_b\ {\rm reduced}\}}
                  \prod_{a=0}^bf([p_a]).
$$

Here the $p_a$ are consecutive literal segments,
$[p_a]$ is the represented free-group element, and
empty segments are allowed. Cut positions $0$ and
$|p|$ are distinct. Let $\mathcal P_\Theta$ be the
set of nonempty formal rooted boundary words of
all valid disk packets, including rotations and
inversions, and put
$\Phi_\Theta(u)=\sum_{p\in\mathcal P_\Theta}\widehat J(p;u)$.
Words are not identified by free reduction. For each
formal word choose one packet representing it.

:::{prf:lemma} Reconstructing a cut packet
:label: lem-gex-packet-reconstruction

With the notation of [](#sec-gex-graphical-convergence), choose one representing disk packet for each
$p\in\mathcal P_\Theta$. Every term of $\widehat J(p;u)$
has a code consisting of a map from
{prf:ref}`lem-gex-plane-map-count` and one local cycle/contact/cut
datum from {eq}`eq-gex-local-activity` at each face. The code
determines $p$ and its original weakly ordered cuts, including
their multiplicities and the distinction between $0$ and $|p|$.
The number of local cut marks equals the number of original cuts.
:::

:::{prf:proof}
Orient the face boundaries consistently with the plane and
use the seam orientation from {prf:ref}`lem-gex-ownership`.
The rotation of the darts around each dual vertex is the
cyclic order of its contacts. At a face not containing the
first or last outer edge, choose a starting dart and root
its cycle at the initial vertex of that contact. At each
face containing one of those two edges, root its cycle
at the packet root instead, and choose the first contact
encountered after that root as starting dart. Thus its
linear contact list agrees with the dart rotation. Contacts
starting at $0$ or ending at the perimeter are permitted.
For a single face with no contacts, use its rooted outer cycle.

Mark the two dual exterior corners corresponding to the
first and last outer edges. If these edges lie in different
faces, both face cycles have the packet root as origin. If
they lie in one face, its initial and terminal gap copies
remain distinct, even when they represent the same cyclic
gap. This is the reason for retaining two corner marks.
No additional choice of a position along a perimeter is
needed: that position is already in the rooted cycle datum.

Assign each non-root cut at a boundary corner to the exposed
gap containing the immediately following outer edge, and
assign a cut inside a gap to that gap. At the root, assign
cuts at $0$ to the initial gap and cuts at $|p|$ to the
terminal gap. Preserve multiplicities. Refine the original
segments at all other exposed-gap endpoints, but do not
mark these automatically inserted endpoints as cuts.
Every exposed edge occurs in exactly one face gap, so this
assigns every original cut exactly once.

Here is the inverse procedure. Put a polygon with the recorded
rooted cycle at each dual vertex, and match its contacts in
linear order with the darts starting at the recorded dart.
For every seam glue its paired intervals in reverse boundary
orientation, edge by edge. Equal lengths, compatible labels,
and a disk quotient are validity tests, not further data.
All corner identifications in a disk packet are forced by
these gluings. At an interior vertex the incident faces form
a circular fan, and at a boundary vertex they form an interval
fan; consecutive faces in either fan meet across a seam.
Identifying additional unrelated corners would make a pinched
vertex rather than a point of a disk. Thus the quotient
recovers the packet, including its outer edge order.

Start at the origin of the face containing the first marked
gap and follow the outer boundary in the recorded direction.
The terminal marked gap specifies its other linear endpoint;
the two recorded origins must be identified by the gluing.
Read the letters without free reduction. Each local cut mark
now has a definite outer-boundary index, and the root marks
distinguish index $0$ from index $|p|$. Sorting these indices
with multiplicity recovers precisely the original cuts.
Consequently two different pairs consisting of a word and
its cut positions cannot have the same valid code.
:::

:::{figure} ../../figures/packet-root.svg
:name: fig-gex-packet-root
:figclass: enc-figure
:alt: Two adjacent boxes P and Q sharing a vertical side, the seam, whose top end is the vertex v. The last edge, an arrow along the top of P, ends at v; the first edge, an arrow along the top of Q, starts at v. Below P: terminal copy |p|; below Q: initial copy 0
:width: 75%

A packet rooted where two exposed gaps meet.
Both face cycles are rooted at $v$, but the last edge is in
$P$ and the first in $Q$. The ordered corner marks retain
the two linear copies of the root.
:::

:::{prf:proposition} Summation over disk packets
:label: prop-gex-disk-activity

With the notation of [](#sec-gex-graphical-convergence), for fixed labels satisfying $C'(\lambda)$, if
$\eta=C_0t^{-3}Z_\Theta(t,u)<1$, then

$$
 \Phi_\Theta(u)\leq\frac{\eta}{1-\eta}.
$$ (eq-gex-disk-bound)

For the uniform proper-label law on a graph of order
$V$ and girth $g$, if
$2\sqrt{\sigma t}+2\sigma u<1$, then

$$
 \mathbb E Z_\Theta(t,u)
 \leq C_{\mu,s_0,t,u,q}\,V\sum_{L\geq g}\beta^L,
 \qquad
 \beta=\frac{(q-1)A^{-(1/2-3\lambda)}}
                 {1-2\sqrt{\sigma t}-2\sigma u}.
$$ (eq-gex-expected-activity)

The expectation is not conditioned on small cancellation.
:::

:::{prf:proof}
Use the ownership of {prf:ref}`lem-gex-ownership` and the
injective coding of {prf:ref}`lem-gex-packet-reconstruction`.
Refine each original cut segment at exposed-gap endpoints.
If it was reduced, all refined segments are reduced, and
{eq}`eq-gex-first-hit-product` bounds its $f$ value by their
product. Original cuts contribute exactly $u^b$; the
automatically inserted gap boundaries contribute no $u$.

Multiply the local weights {eq}`eq-gex-local-activity`
over the faces. Each seam contributes its length
once to $j$ and once to $D$, so all powers of $A$
cancel. Removing the remaining factor $t^m$ costs
at most $t^{-3F}$. For a fixed oriented map,
discard matching equations and validity conditions,
and sum each face's data separately. This gives
the upper bound $Z_\Theta(t,u)^F$.
{prf:ref}`lem-gex-packet-reconstruction` ensures that distinct
word-and-cut terms have not been merged in this enumeration.
Including invalid maps only enlarges the sum.
Now sum the $C_0^F$ map codes and all $F\geq1$.
This proves {eq}`eq-gex-disk-bound`. The argument is
deterministic after labels are fixed. A cycle or
edge variable may be reused in arbitrarily many faces.

For the expectation, fix one simple cycle and its
contacts and cuts. Its retained length is
$\ell_{\mathrm{ret}}=L-j-D$; these positions involve distinct graph-edge
variables. Their tuple law has maximum atom at most
$A^{-\ell_{\mathrm{ret}}}$, hence $\ell^2$ norm at most $A^{-\ell_{\mathrm{ret}}/2}$.
The tuple of retained subwords determines the
retained letters. The square sum of their $f$
products is at most $\sigma^{2(k+b+1)}$.
Cauchy–Schwarz therefore bounds the expected
product by $A^{-\ell_{\mathrm{ret}}/2}\sigma^{k+b+1}$.
Multiplying the compensation gives

$$
 A^{(j-D)/2}A^{-\ell_{\mathrm{ret}}/2}=A^{j-L/2}
                \leq A^{-(1/2-3\lambda)L}.
$$

This estimate uses distinct variables only within
one simple cycle, never independence of faces.

There are at most $2^k$ contact-type patterns,
at most $2^{b+k}$ distributions of cuts among
the gaps, and at most
$\binom{L+2k+b}{2k+b}$ length assignments.
Allowing zero contact lengths and ignoring the
incoming-length restriction in this counting
step only increases the bound; the preceding
decay estimate was applied before this relaxation.
Put $x=2\sqrt{\sigma t}$ and $y=2\sigma u$.
For a fixed rooted cycle the expectation is at most

$$
 A^{-(1/2-3\lambda)L}
 \sum_{i=0}^3 4^i\sigma^{i+1}
 \sum_{r,b\geq0}x^{2r}y^b
             \binom{L+2r+2i+b}{2r+2i+b}.
$$

For each $i$, the inner sum is bounded by

$$
 x^{-2i}\sum_{a,b\geq0}x^ay^b
                  \binom{L+a+b}{a+b}
 \leq x^{-2i}(1-x-y)^{-L-1}.
$$

The last inequality uses
$\sum_{a+b=n}x^ay^b\leq(x+y)^n$.
Finally there are at most $Vq(q-1)^{L-1}$
rooted oriented simple cycles of length $L$.
Summing proves {eq}`eq-gex-expected-activity`.
:::

This is the point at which a full diagram estimate
differs from a bound on one face or a tree of face
contacts. Arbitrary planar contacts are counted,
and repeated labels are harmless because local
activity bounds are multiplied only after the
labelling has been chosen.

(sec-gex-singular-diagrams-and-the-full-normal-closure)=
### Singular diagrams and the full normal closure

:::{prf:lemma} Existence of contour codes
:label: lem-gex-contour-code

With the notation of [](#sec-gex-graphical-convergence), every nonempty cyclically reduced word in $N_\Theta$ has a
finite rooted ordered code whose nodes are disk packets or
face-free branching vertices. Each non-root branching vertex
has at least two children; a branching root also has at least
two children. Edges carry reduced connection words, possibly
empty. At a packet, ordered child excursions are attached at
weakly ordered positions in its formal boundary interval
$[0,|p|]$, with $0$ and $|p|$ distinguished. Reading the code
recovers the original word literally, without free reduction.
:::

:::{prf:proof}
Choose the graphical diagram supplied by
Lemma 2.13 and its proof of {cite}`Gruber2015`: faces lift to simple
cycles, no interior edge originates from $\Theta$, and the
diagram is contractible and planar. The block-cut decomposition
of its one-skeleton is a tree of two-connected blocks and
bridge edges. Every embedded face boundary belongs to one
block. Every bounded complementary region is filled, since
a loop around an unfilled region would have nonzero winding
number about a missing point and could not contract.
The outer facial boundary of a two-connected plane graph is
simple. Filling its bounded faces therefore gives a disk
packet. No other block or bridge can be inside one of these
faces: the intervening region would repeat a cut vertex or
bridge on its boundary, whereas every bounded region is a
face with embedded boundary. Thus the diagram is a tree of
disk packets, articulation vertices, and bridges.

Root this tree at the specified occurrence of the contour
root, using the plane order for excursions. At a packet,
cut its outer cycle at the entry vertex and retain the
entire formal word $p$, which is nonempty by
{eq}`eq-gex-packet-boundary`. Excursions before its first edge
are assigned to position $0$; those after its last edge are
assigned to $|p|$. The intervening excursions have their
literal boundary indices. Excursions at the same index retain
their order from the planar contour. Packets meeting only
at a vertex are joined by empty connection words. This records
both endpoint copies even when an excursion interrupts a
cancellation that would occur in the isolated packet word.

Delete empty face-free leaves. A nonempty face-free leaf
would force an immediate inverse pair in the contour and
cannot occur. Suppress non-root face-free vertices of degree
two, retaining the concatenated word along the connection;
this word is reduced because it is an uninterrupted subword
of the reduced contour. A nonempty stem at a face-free root
would make the first and last letters inverse, contrary to
cyclic reduction. If the root is in the middle of a bridge,
keep it as a root with its two ordered children. If it is
an articulation between packets, use a face-free root with
empty connections, or a packet root with the corresponding
endpoint excursions. All remaining non-root face-free
vertices have at least two children. Every uninterrupted
packet segment is likewise reduced as a subword of the
original contour, although the isolated packet need not be.

To decode, traverse the rooted ordered tree depth first.
For an edge labelled $a$, read $a$, then its child code,
then $a^{-1}$. At a packet interleave these excursions with
its literal boundary segments in the recorded order.
Repeated positions contribute empty intervening segments;
positions $0$ and $|p|$ occur before and after the whole
packet, respectively. This is exactly the outer contour
of the original diagram and proves the assertion.
:::

:::{prf:lemma} Formal packets joined by trees
:label: lem-gex-formal-packets

With the notation of [](#sec-gex-graphical-convergence), let $\mathcal P$ be any countable set of nonempty formal
words closed under rotations and inversions. Define
$\Phi(u)=\sum_{p\in\mathcal P}\widehat J(p;u)$.
If $0<u\leq1/2$ and

$$
 \frac{Bu}{1-u}\leq\frac12,\qquad B\Phi(u)\leq u/2,
$$

then the distinct nonempty cyclically reduced literal
contours formed by tree connections of packets in
$\mathcal P$ have total $G_{\mu,s_0}$ mass at most
$2\|\mathsf K\|\Phi(u)$. Connections can be arbitrary reduced
words, including the empty word, and packets may repeat.
:::

:::{prf:proof}
Suppress degree-two connecting vertices except the
root, retaining the entire reduced word on each
connection. A face-free leaf with nonempty label
would cause backtracking in the final contour,
and can be excluded; an empty one can be pruned.
A nonempty stem at the root is incompatible with
cyclic reduction. Each remaining node is either
a packet with ordered excursions at its weakly
ordered boundary positions, or a branching vertex
with at least two ordered children. A root in
the middle of a connection is a degree-two
branching root. Empty connecting words allow
packets to meet at a vertex.

A connection with word $a$ contributes
$f(a)f(a^{-1})$, whose sum is $B$.
At a packet the uninterrupted arcs must be
literally reduced if the final contour is reduced.
Thus its node activity is exactly the series
$\Phi$, with the reduction indicator retained.
Dropping the final global reduction test only
enlarges the nonnegative code sum.
The excursion sums of height at most $h$ satisfy

$$
 X_0=0,\qquad
 X_{h+1}=B\left(\Phi(X_h)+\frac{X_h^2}{1-X_h}\right).
$$

Induction gives $X_h\leq u$. They increase, so
their limit $X\leq u$ sums all finite codes.
Moreover
$X\leq B\Phi(u)+(Bu/(1-u))X$,
and hence $X\leq2B\Phi(u)$.
The root code sum is
$\Phi(X)+X^2/(1-X)=X/B$.
For a valid final contour, the first-hit product
formula along its uninterrupted packet arcs
and both traversals of each bridge bounds its
Green value by $\|\mathsf K\|$ times its code weight.
The depth-first decoding just described determines a unique
literal word from a code. Select one valid code for each
distinct word and sum. Countably many packet types are handled
by monotone truncation; all terms are nonnegative.
No free reduction of an individual packet has
been used.
:::

(sec-gex-a-contour-code-with-repeated-endpoint-cuts)=
#### A contour code with repeated endpoint cuts.

Here is an example of the factors in the preceding recursion.
Take reduced packet words $p,q_1,\ldots,q_4\in\mathcal P$.
At $p$, attach three leaf excursions with reduced connection
words $a_1,a_2,a_3$ at positions $0,0,|p|$, in that order.
The four uninterrupted arcs are $e,e,p,e$, so these cuts contribute
$u^3f(p)$ to $\widehat J(p;u)$. The repeated initial cut and the
terminal cut are retained separately. Put the root in a connecting
bridge, with ordered children given by this decorated packet and
the leaf packet $q_4$, and let their connection words be $a,c$.
The literal depth-first reading is

$$
 \begin{aligned}
 w={}&a\bigl(a_1q_1a_1^{-1}\,a_2q_2a_2^{-1}\,
             p\,a_3q_3a_3^{-1}\bigr)a^{-1}\,c q_4c^{-1}.
 \end{aligned}
$$

Writing $\omega(v)=f(v)f(v^{-1})$, the code weight is

$$
 \omega(a)\omega(c)\prod_{i=1}^3\omega(a_i)
          \,f(p)\prod_{j=1}^4 f(q_j).
$$

The branching root uses the $X^2$ term of $X^2/(1-X)$.
Its first child uses the cubic term of $B\Phi(X)$; each of
the four leaves uses a term of $B\Phi(0)$. Thus the five
connection sums supply five factors $B$, with no additional
factor at the root. If $w$ is cyclically reduced, its Green
value is bounded by $\|\mathsf K\|$ times the displayed weight.
Choices for which $w$ is not cyclically reduced are simply
among the extra nonnegative terms in the majorizing code sum;
no cancellation of this literal reading is used.

:::{prf:proposition} Full Green summability
:label: prop-gex-full-green

With the notation of [](#sec-gex-graphical-convergence), let $\Theta_n$ have degrees at most $q$, girths
$g_n\to\infty$, and orders $V_n\leq Ce^{bg_n}$.
Choose one fixed even $Q$ so large that
{eq}`eq-gex-label-alphabet` holds for $\lambda=1/12$ and

$$
 e^b(q-1)A^{-(1/2-3\lambda)}<1.
$$ (eq-gex-activity-alphabet)

For every prescribed countable family of symmetric
generating finite-range walks $\mu$ on $F_d$ and
parameters $s>\|\lambda_{F_d}(\mu)\|$, a subsequence
admits proper $C'(\lambda)$ labellings such that,
eventually for each test,

$$
 \sum_{h\in N_{\Theta_n}}G_{\mu,s}(h)<\infty.
$$

For each fixed test the contribution from $h\ne e$
can be made to tend to zero.
:::

:::{prf:proof}
Fix one test, choose $\rho<s_0<s$, and use
{prf:ref}`lem-gex-first-hit`. The strict inequality
{eq}`eq-gex-activity-alphabet` allows positive $t,u$
so small that $e^b\beta<1$ in
{eq}`eq-gex-expected-activity`. Make $u$ smaller if
necessary to have $u\leq1/2$ and $Bu/(1-u)\leq1/2$.
Then $\mathbb EZ_{\Theta_n}(t,u)\to0$, so the
activities tend to zero in probability.
On labels which also satisfy small cancellation,
{prf:ref}`prop-gex-disk-activity` makes
$\Phi_{\Theta_n}(u)\to0$ whenever these activities
tend to zero.

By {prf:ref}`lem-gex-contour-code`, every nonempty cyclically
reduced word in the normal subgroup has a code of the type
summed in {prf:ref}`lem-gex-formal-packets`. This includes
endpoint excursions, repeated cut positions, and roots in
the middle of a connecting bridge.
For sufficiently small activity, $B\Phi(u)\leq u/2$,
so

$$
 \sum_{\substack{w\in N_{\Theta_n}\setminus\{e\}\\
                         w\ {\rm cyclically\ reduced}}}
 G_{\mu,s_0}(w)
 \leq2\|\mathsf K\|\Phi_{\Theta_n}(u).
$$

This cyclic kernel set is rotation invariant.
{prf:ref}`lem-gex-green-rotation` sums all its
conjugates, which are exactly
$N_{\Theta_n}\setminus\{e\}$. The identity has
finite Green mass.

Every estimate of expected local activity used
the original proper-label law, without conditioning
on small cancellation. {prf:ref}`lem-gex-proper-labels`
makes the small-cancellation event have probability
tending to one under that same law. Markov's
inequality and finite intersections therefore
allow the first $k$ tests to have their activities
at most $1/k$ and below all required thresholds,
jointly with small cancellation, on a sufficiently
large graph. Select such a labelling at each
stage of a girth subsequence. The alphabet was
fixed before the tests; only $t,u$ and the
subsequence depend on them. This proves the
simultaneous assertion.
:::

(sec-gex-from-positive-walks-to-all-scalar-norms)=
### From positive walks to all scalar norms

The following power argument is the regular-representation
form of positivization; compare
Section 2.6, Lemma 2.26 of {cite}`vanHandel2026`.
It uses rapid decay only for the limiting free group.

:::{prf:lemma}
:label: lem-gex-scalar-positivization

With the notation of [](#sec-gex-graphical-convergence), suppose marked quotients $\Gamma_n$ converge to $F_d$
and, for every symmetric finitely supported probability
$\mu$ on $F_d$,

$$
 \limsup_n\|\lambda_{\Gamma_n}(p_n(\mu))\|
                    \leq\|\lambda_{F_d}(\mu)\|.
$$

Then their regular representations converge strongly
on every scalar element of $\mathbb C[F_d]$.
:::

:::{prf:proof}
For $f$ supported in the word ball of radius $R$,
let $|f|$ denote coefficientwise absolute value.
Pointwise domination of convolution gives
$\|\lambda_{\Gamma_n}(p_n(f))\|
\leq\|\lambda_{\Gamma_n}(p_n(|f|))\|$.
Apply the hypothesis to the normalised positive-coefficient
element $|f|^*|f|$, which is symmetric, to obtain

$$
 \limsup_n\|\lambda_{\Gamma_n}(p_n(f))\|
 \leq\|\lambda_{F_d}(|f|)\|
 \leq C(1+R)^a\|f\|_2
 \leq C(1+R)^a\|\lambda_{F_d}(f)\|.
$$

The middle bound is the free-group rapid-decay
estimate following from Haagerup's sphere inequality
(Lemma 1.4 of {cite}`Haagerup1979`).
Apply this estimate to $(f^*f)^k$, whose support
has radius at most $2kR$, and take the $2k$th root.
First taking $\limsup$ in $n$ and then $k\to\infty$
removes the polynomial factor and gives the sharp
upper bound. The case $f=0$ is immediate.

For the lower bound, marked convergence gives
convergence of every fixed canonical trace moment
of $(p_n(f)^*p_n(f))^k$. Each moment is bounded by
$\|\lambda_{\Gamma_n}(p_n(f))\|^{2k}$.
Faithfulness of the free regular trace gives

$$
 \lim_{k\to\infty}
 \tau((f^*f)^k)^{1/(2k)}=\|\lambda_{F_d}(f)\|,
$$

and hence the required lower limit.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-gex-strong-graphical-limit`.* We first specify the finite graphs. Let

$$
 U=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
 V=\begin{pmatrix}1&0\\2&1\end{pmatrix}.
$$

Their projective actions satisfy ping-pong on
$\{|x|<1\}$ and $\{|x|>1\}$: every nonzero power
of $U$ sends the first into the second and every
nonzero power of $V$ sends the second into the
first. Thus they generate a free subgroup.
For primes $p\geq5$ take the Cayley graph of
their images in the subgroup they generate in
$\operatorname{SL}_2(\mathbb F_p)$. It is finite,
connected, simple and four-regular. Its order
is less than $p^3$. The row-sum norms of
$U,V$ and their inverses are at most $3$.
A nonempty reduced word of length $L$ which
is identity modulo $p$ is not identity over
$\mathbb Z$; a nonzero entry of its difference
from the identity has modulus at least $p$
and at most $3^L+1$. Thus the girth $g_p$
tends to infinity and

$$
 |V(\Theta_p)|<p^3\leq8e^{(3\log3)g_p}.
$$

These finite matrix groups supply only the
graphs, not the groups $\Gamma_n$.

Take $q=4$, $b=3\log3$, and choose a fixed even
$Q$ satisfying {eq}`eq-gex-label-alphabet` and
{eq}`eq-gex-activity-alphabet`. Apply
{prf:ref}`prop-gex-full-green` to all symmetric
generating rational finite-support probabilities
on $F_d$ and all rational $s$ above their free
norms. Pass to the resulting subsequence and
set $\Gamma_n=F_d/N_{\Theta_n}$.
Every finite graphical $C'(1/12)$ presentation
is a finite graphical $\operatorname{Gr}(7)$
presentation, so each $\Gamma_n$ is hyperbolic
by Theorem 2.16 of {cite}`Gruber2015`.

The shortest nontrivial relation tends to
infinity. Indeed, a cyclically reduced relation
has a minimal diagram containing a face.
Its packet decomposition and
{eq}`eq-gex-packet-boundary` show that its literal
length is at least $(1-6\lambda)g_n$.
Cyclic reduction only shortens an arbitrary
reduced relation. Consequently the marked
groups converge to $F_d$.

For a selected walk, Tonelli and quotient return
probabilities give

$$
 \sum_{h\in N_{\Theta_n}}G_{\mu,s}(h)
       =\sum_{k\geq0}p_n(\mu)^{*k}(e)s^{-k}.
$$

Finiteness implies
$\|\lambda_{\Gamma_n}(p_n(\mu))\|\leq s$:
the even return moment roots converge to this
norm under the faithful regular trace.
Taking all rational $s$ above the free norm
gives its upper limit. Coefficient $\ell^1$
approximation, which controls every regular
norm, extends the conclusion from rational
walks. An arbitrarily small mixture with a
fixed generating symmetric walk handles
nongenerating walks. {prf:ref}`lem-gex-scalar-positivization`
now gives part (ii).

Hyperbolic groups are exact: apply
Theorem 1 of {cite}`Ozawa2006` to a locally
finite Cayley graph, whose vertex stabilizers
are trivial. No common hyperbolicity constant
is required. The finite graph $\Theta_n$
maps to $\operatorname{Cay}(\Gamma_n,S)$ by
integrating its labels from a base vertex;
all closed-path labels vanish. Marked
convergence makes $e$ and all signed generators
distinct for large $n$. Proper labels therefore
give distinct nonidentity neighbors at the
image of each vertex. The finite image
subgraph has minimum degree at least four,
even if distant vertices fold together.
{prf:ref}`lem-gex-finite-core` below excludes
uniform property A for such a family with
girth tending to infinity. This proves (iii).
:::

(sec-gex-bundle-example)=
## An inner-exact nonexact group bundle

We give the finite-graph obstruction used above
and then pass from strong convergence to a
continuous bundle. This separates two different
notions of uniformity: continuity tests each
fixed group-ring element, whereas exactness
would impose common property-A data on all
fibres at once.

Willett proved that a coarse disjoint union of finite graphs of
uniformly bounded degree, minimum degree at least three, and girth
tending to infinity does not have property A
(Theorem 1.2 of {cite}`Willett2011`). We need an ambient finite-core
variant: the finite subgraphs below need not be isometrically
embedded, since paths outside a core can shorten distances.
The proof therefore uses balls in the ambient graph and retains
the core's original degrees when compressing its adjacency operator.

:::{prf:lemma}
:label: lem-gex-finite-core

With the notation of [](#sec-gex-graphical-convergence), a family of simple graphs of uniformly bounded
degree, whose girths tend to infinity and which
has uniform property A, eventually contains
no nonempty finite subgraph of minimum degree
at least three.
:::

:::{prf:proof}
We use the unit-vector formulation of property A
(Proposition 2.4 of {cite}`Sako2014`), with uniform constants as justified
at the start of [](#sec-gex-graphical-convergence).
At edge scale choose
nonnegative unit vectors $\eta_x$ supported
in $B_R(x)$, with common $R$, and
$\|\eta_x-\eta_y\|_2<1/4$ on edges.
Taking coordinatewise absolute values preserves
these properties. Choose a graph with girth
greater than $2R+1$, so every radius-$R$ ball
is a tree.

Suppose it contains a finite subgraph $F$
with degrees $d_x\geq3$, and put $D=\sum_{x\in F}d_x$.
Its normalised adjacency $P$, extended by
zero outside $F$, has entries
$1/\sqrt{d_xd_y}$ on its edges.
It has norm one and fixes the unit vector
$v(x)=\sqrt{d_x/D}$. For each coordinate
$z$ put $u_z(x)=v(x)\eta_x(z)$.
Then $\sum_z\|u_z\|^2=1$, and each $u_z$
is supported in a forest inside $B_R(z)$.

The compression of $P$ to such a forest has
norm at most $c=2\sqrt2/3$. To see this,
root its components and put
$y_x=|u(x)|/\sqrt{d_x}$. On a parent-child
edge use
$2y_xy_w\leq y_x^2/\sqrt2+\sqrt2\,y_w^2$.
A nonroot vertex has at most $d_x-1$ children,
so its coefficient, divided by $d_x$, is
at most $(d_x+1)/(\sqrt2d_x)\leq c$.
At a root it is at most $1/\sqrt2$.
Crucially these are the original degrees
in $F$, not the smaller compressed degrees.
Thus $\sum_z\langle Pu_z,u_z\rangle\leq c$.
On the other hand,

$$
 \sum_z\langle Pu_z,u_z\rangle
 =D^{-1}\sum_{(x,y)\in E(F)_{\rm or}}
                     \langle\eta_y,\eta_x\rangle
 >1-\frac1{32}=\frac{31}{32}>c.
$$

There are $D$ oriented edges. This contradiction
proves the assertion without an expansion or
isometric-embedding hypothesis on $F$.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-gex-bundle-counterexample`.* Let $\Gamma_n$ and $p_n:F_d\to\Gamma_n$ be given by
{prf:ref}`thm-gex-strong-graphical-limit`, and let
$X=\mathbb N\cup\{\infty\}$ be the convergent-sequence
compact space. Take the group bundle

$$
 \mathcal G=\coprod_{n\in\mathbb N}\{n\}\times\Gamma_n
                  \ \sqcup\ \{\infty\}\times F_d.
$$

Every arrow over a finite index is isolated.
For $w\in F_d$ a neighbourhood basis at $(\infty,w)$
consists of the tails of the word sections

$$
 S_w=\{(n,p_n(w)):n\in\mathbb N\}\cup\{(\infty,w)\}.
$$

Marked convergence separates distinct limiting
words on a tail, so this topology is Hausdorff.
Each section tail is compact open and maps
homeomorphically onto a tail of $X$.
Countably many words and isolated arrows give
a countable basis. Multiplication and inversion
are continuous because on word sections they
are given by word multiplication and inversion.
Thus $\mathcal G$ is locally compact Hausdorff,
second countable and étale, with counting
Haar system and compact unit space.
All its groups are exact, since the isolated
ones are hyperbolic and the limit is free.

We check inner exactness for every open
reduction. Compact open word sections and
isolated-fibre sections span a dense subalgebra
of $C_r^*(\mathcal G)$. Indeed, a compact support
meets only finitely many word-section tails
near infinity and finitely many remaining
isolated arrows; continuous functions on
each tail are uniformly approximated by
eventually constant functions.
For an eventually fixed group-ring expression,
continuity of its fibre norms at infinity
is exactly the scalar strong convergence of
{prf:ref}`thm-gex-strong-graphical-limit`.
Uniform norm approximation extends continuity
of
$x\mapsto\|a_x\|$ to every
$a\in C_r^*(\mathcal G)$. The reduced norm
is $\sup_x\|a_x\|$ by the regular representations.

Every subset of $X$ is invariant. If $U$ is
open and $\infty\notin U$, an element in the
kernel of restriction to $X\setminus U$
vanishes at infinity and has fibre norms
tending to zero. It is therefore the norm
limit of its finite sums of isolated-fibre
components in $U$, each belonging to
$C_r^*(\mathcal G|_U)$. The reverse inclusion
in the kernel is immediate. If $\infty\in U$,
the complement is finite and clopen, and the
same assertion follows from its central
characteristic projection. Restriction is
onto in either case: word sections and
finite-fibre sections restrict to a dense
subalgebra, and the range of a $C^*$-homomorphism
is closed. Thus all the required restriction
sequences are exact. This also verifies
directly the continuous-field characterisation
in Proposition 5.12, arXiv version 2 of {cite}`AnantharamanDelaroche2023`.

Suppose, for contradiction, that
$C_r^*(\mathcal G)$ were exact.
{prf:ref}`prop-gex-exact-range-fiber-A`
gives property A with compact control on
the range fibres. The finitely many generator
word sections, and their products of any
fixed length, are compact. Conversely every
compact arrow set is contained in finitely
many word sections and finitely many isolated
arrows; hence its fibrewise word lengths
have one common bound. The positive kernels
for each generator scale therefore give
uniform property A on the marked Cayley
graphs, contradicting
{prf:ref}`thm-gex-strong-graphical-limit`(iii).
Consequently the reduced algebra is nonexact.
KW-exactness would imply its exactness by
Proposition 9.1 of {cite}`AnantharamanDelaroche2026`, so $\mathcal G$
is not KW-exact.
:::

The example answers LaLonde's Question 3 negatively
already among étale group bundles
(Question 3, author version p. 27 of {cite}`LaLonde2020`).
Since it has a counting Haar system, it also
refutes the unrestricted implication for group
bundles with Haar systems. Its continuous
reduced field gives the example sought in 2016 in
Section 9(4), p. 49 of {cite}`AnantharamanDelaroche2016` and again in
Section 7.3(5) of {cite}`AnantharamanDelaroche2023`.
The distinction is between exactness of each
fibre and a common approximation over the base;
inner exactness supplies continuity without
that common approximation.
