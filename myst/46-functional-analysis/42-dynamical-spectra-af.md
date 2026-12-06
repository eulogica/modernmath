(sec-dynamical-spectra-af)=
# Dynamical spectra of AF algebras

The dynamical spectrum of a class of separable unital C*-algebras is the set of
the dynamical lengths $\ell(A)=(\ell_{\operatorname{aut}}(A),\ell_{\operatorname{Aut}}(A))$
of its members ({prf:ref}`def-la-dynamical-length`), and that of a class of
Cartan pairs the set of their dynamical lengths
$\ell(A,D)=(\rho,\tau,d,p,q)$ ({prf:ref}`def-la-dlc-dynamical-length`). The
results of this section, from a preprint of LogicArtificialis posted on Zenodo
{cite}`LupiniAFSpectra2026`, compute the spectra of AF algebras, of their standard
diagonals, of their C*-diagonals and of all their Cartan subalgebras. The positive
derivation lengths of AF algebras are exactly the countable successor ordinals and
the two upper fractional values $\alpha+\tfrac12$ and
$\alpha+\tfrac12+\varepsilon$ of the scale $\omega_1^{\mathrm{Ph}}$ over every
nonzero countable ordinal $\alpha$; each is the common value of the five
coordinates of a standard diagonal of a $2$-subhomogeneous Fell AF algebra
([](#sec-fell-algebras)). AF algebras thus realise every dynamical
length of a separable unital C*-algebra and every dynamical length of a
C*-diagonal; of the Cartan values, they miss only $(0,0,1,0,1)$. The fractional
values come from zero-dimensional incidence systems: suspended along ordinal
intervals over successor bases, and multiplied along cofinal ordinal blocks over
limit bases. The section also computes the spectra of the scattered,
continuous-trace, simple and homogeneous classes, and shows that a calculation on
finite blocks need not determine the length of their compact wedge. Its proofs are
reproduced in [](#sec-proofs-dynamical-spectra-af).

:::{prf:definition} Dynamical spectra
:label: def-la-afs-spectra

The *dynamical spectrum* $\operatorname{Spec}_{\mathrm{dyn}}(\mathcal X)$ of a
class $\mathcal X$ of separable unital C*-algebras is
$\{\ell(A):A\in\mathcal X\}$, and that of a class $\mathcal X$ of separable unital
Cartan pairs is $\{\ell(A,D):(A,D)\in\mathcal X\}$. Write $\mathsf{AF}$ for the
class of separable unital AF algebras, $\mathsf{AF}_{\mathsf{std}}$ for the
standard AF pairs ({prf:ref}`def-standard-af-diagonal`),
$\mathsf{AF}_{\mathsf{diag}}$ for the C*-diagonals in algebras of $\mathsf{AF}$ and
$\mathsf{AF}_{\mathsf{Cart}}$ for all Cartan pairs $(A,D)$ with $A\in\mathsf{AF}$;
and $\mathcal A$, $\mathcal K$ and $\mathcal C$ for the separable unital
C*-algebras, their C*-diagonal pairs and their Cartan pairs. For $v$ in the scale
let $\Delta_k(v)=(v,\ldots,v)$, with $k$ entries, and put

$$
O=\{\beta+1:\beta<\omega_1\},\qquad
\mathcal F=\{\alpha+\tfrac12,\ \alpha+\tfrac12+\varepsilon:0<\alpha<\omega_1\},
\qquad V_{\mathsf{AF}}=O\cup\mathcal F,
$$

$$
\mathbf H=(0,\tfrac12,0,\tfrac12,\tfrac12),\quad
\mathbf S=(0,0,1,\tfrac12,1),\quad
\mathbf J=(0,\tfrac12,1,\tfrac12,1),\quad
\mathbf T=(0,0,1,0,1)
$$

(Section 1 and equation (2) of {cite}`LupiniAFSpectra2026`).
:::

:::{prf:theorem} LogicArtificialis {cite}`LupiniAFSpectra2026`
:label: thm-la-afs-rigidity

Let $A$ be a separable unital AF algebra with $\ell_{\operatorname{aut}}(A)>0$.
Then $\ell_{\operatorname{aut}}(A)=\ell_{\operatorname{Aut}}(A)$. If $D$ is a
C*-diagonal of $A$, in particular a standard AF diagonal, then
$\ell(A,D)=\Delta_5(\ell_{\operatorname{aut}}(A))$; for an arbitrary Cartan
subalgebra $D$ of $A$ the same holds when $\ell_{\operatorname{aut}}(A)>1$.
For every separable unital Cartan pair, $\tau\geq1$ implies
$\rho=\tau=d=p=q$ (Corollary 1.1 of {cite}`LupiniAFSpectra2026`).
:::

:::{prf:proof}
This is {prf:ref}`cor-afs-rigidity`.
:::

*Proof summary.* The first assertion is the equality of positive derivation
and automorphism lengths ({prf:ref}`thm-la-der-equality`), which needs no AF
hypothesis. For a C*-diagonal of a nuclear algebra, the Weyl groupoid is principal
and its twist exact, and the relative comparison of
{cite}`LupiniNormalizer2026` gives $\rho=d$. If $d=1$, the list of low quintuples
in {prf:ref}`thm-la-dlc-comparison`(4) leaves only $\Delta_5(1)$; if $d>1$, all
five coordinates exceed $1$ and agree, by {prf:ref}`thm-la-dlc-comparison`, for
every Cartan subalgebra. The last assertion is
{prf:ref}`thm-la-dlc-comparison`(5).

:::{prf:theorem} LogicArtificialis {cite}`LupiniAFSpectra2026`
:label: thm-la-afs-realizations

For every $v\in\mathcal F$ there are a separable unital $2$-subhomogeneous AF Fell
algebra $A$ and a standard AF diagonal $D$ of $A$ with
$\ell(A,D)=\Delta_5(v)$; in particular
$\ell_{\operatorname{aut}}(A)=\ell_{\operatorname{Aut}}(A)=v$
(Theorem 1.3 of {cite}`LupiniAFSpectra2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-afs-realizations`.
:::

*Proof summary.* A compact incidence system consists of compact metrizable
spaces $K$ and $E$ with continuous maps $s,t\colon E\to K$. Its incidence gradients
$\partial f=f\circ s-f\circ t$, for $f\in C(K,\mathbb{R})$, form a separable Banach
space $N$ with the quotient norm of $C(K,\mathbb{R})/\ker\partial$, inside its
uniform closure $P$ in $C(E,\mathbb{R})$. Choosing a sequence $(e_n)$ that is
dense in every tail of $E$, one forms the boundary algebra of the pairs
$(f,(a_n))\in C(K)\oplus\prod_nM_2$ for which $a_n$ is asymptotically the diagonal
matrix with entries $f(s(e_n))$ and $f(t(e_n))$; with its diagonal it is a Cartan
pair whose first derivation residual is $P/N$ (Propositions 6.1
and 6.2 of {cite}`LupiniFell2026`). When $K$ is zero-dimensional the algebra is AF and
$2$-subhomogeneous, and its diagonal is a standard AF diagonal. Over a nonzero
successor base the preprint suspends a zero-dimensional incidence system along an
ordinal interval $[0,\omega^\beta]$ and computes every canonical Solecki stage of
the suspended cover through the gauges of the closures of intrinsic balls; two base
systems, one built from the translation of the $2$-adic integers by a topological
generator, whose coboundaries form an $F_\sigma$ subspace by the Gottschalk–Hedlund
theorem, give the two upper fractional values, and an ambient scalar test rules out
the lower one. Over a nonzero limit base $\lambda$, a product of ordinal blocks
cofinal in $\lambda$ has phantom length $\lambda+\tfrac12$, and identifying two of
its vertices gives $\lambda+\tfrac12+\varepsilon$. Separating the sources from the
targets of the incidence relation yields Fell algebras with the same residual. Since
the values exceed $1$, {prf:ref}`thm-la-afs-rigidity` makes the quintuple
constant.

:::{prf:theorem} LogicArtificialis {cite}`LupiniAFSpectra2026`
:label: thm-la-afs-spectrum

1. If $A$ is a separable unital AF algebra with $\ell_{\operatorname{aut}}(A)=0$,
   then $\ell(A)$ is $(0,0)$ or $(0,\tfrac12)$. If $\ell_{\operatorname{aut}}(A)>0$,
   then $\ell_{\operatorname{aut}}(A)=\ell_{\operatorname{Aut}}(A)\in V_{\mathsf{AF}}$.
   Every value in $O$ is realised by a scattered $2$-subhomogeneous AF Fell algebra.
2. At or below the first level, the dynamical lengths of standard AF pairs and
   of C*-diagonals in AF algebras are $\Delta_5(0)$, $\mathbf H$ and $\Delta_5(1)$,
   and those of Cartan subalgebras of AF algebras are $\Delta_5(0)$, $\mathbf H$,
   $\mathbf S$, $\mathbf J$ and $\Delta_5(1)$.
3. Every positive value of $\ell_{\operatorname{aut}}$ on $\mathsf{AF}$ is
   realised by a standard AF pair, all of whose five coordinates are equal.
4. Consequently
   
   
   $$
     \begin{aligned}
     \operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF})&=\{(0,0),(0,\tfrac12)\}\cup
       \{\Delta_2(v):v\in V_{\mathsf{AF}}\},\\
     \operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF}_{\mathsf{std}})
       =\operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF}_{\mathsf{diag}})
       &=\{\Delta_5(0),\mathbf H\}\cup\{\Delta_5(v):v\in V_{\mathsf{AF}}\},\\
     \operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF}_{\mathsf{Cart}})&=
       \{\Delta_5(0),\mathbf H,\mathbf S,\mathbf J\}\cup
       \{\Delta_5(v):v\in V_{\mathsf{AF}}\}
     \end{aligned}
   $$
   
   
   (Theorem 1.4 of {cite}`LupiniAFSpectra2026`).

:::

:::{prf:proof}
This is {prf:ref}`thm-afs-spectrum`: items (1)–(3) are its items (i)–(iii),
and item (4) collects {eq}`eq-afs-specabs`–{eq}`eq-afs-speccart`.
:::

*Proof summary.* The comparison of derivation and automorphism lengths gives
the two zero-derivation values and the equality of positive values; the exclusions
on the scale and the exclusion of the lower fractional values over successor bases
({prf:ref}`thm-la-dlc-successor-exclusion`) leave $V_{\mathsf{AF}}$. The successor
ordinals are realised by the scattered $2$-subhomogeneous Fell AF algebras of
Theorem 1.1 and Corollary 8.2 of {cite}`LupiniFell2026`, the fractional values by
{prf:ref}`thm-la-afs-realizations`, and the low values by matrix algebras, the
CAR algebra and the unitisation of $c_0(\mathbb{N},M_2)$ with their standard
diagonals. For C*-diagonals of the nuclear algebra $A$ one has $\rho=d$, which
removes $\mathbf S$, $\mathbf J$ and $\mathbf T$ from the low list of
{prf:ref}`thm-la-dlc-comparison`(4); every AF algebra has a standard AF diagonal,
which is a C*-diagonal ({prf:ref}`prop-standard-af-diagonal`). For arbitrary
Cartan subalgebras, {prf:ref}`prop-la-afs-low-exclusion` removes $\mathbf T$,
and $\mathbf S$ and $\mathbf J$ are realised by a reflection crossed product of a
countable compact space, alone and added to the CAR algebra.

:::{prf:proposition} LogicArtificialis {cite}`LupiniAFSpectra2026`
:label: prop-la-afs-low-exclusion

No Cartan pair whose ambient algebra is a separable unital AF algebra has dynamical
length $\mathbf T=(0,0,1,0,1)$, although $\mathbf T$ is the dynamical length of the
reflection crossed product $(C([-1,1])\rtimes\mathbb{Z}/2\mathbb{Z},C([-1,1]))$
({prf:ref}`thm-la-dlc-small-values`)
(Proposition 4.5 of {cite}`LupiniAFSpectra2026`).
:::

:::{prf:proof}
This is {prf:ref}`prop-afs-lowexclude`; the reflection crossed product of
the interval realises $\mathbf T$ by {prf:ref}`thm-la-dlc-small-values`.
:::

*Proof summary.* For $\mathbf T$ the real cohomological length vanishes, so
the real coboundaries of the Weyl groupoid form a closed subspace. For an effective
groupoid with compact unit space this forces the groupoid to be compact, and a
compact étale groupoid whose twisted algebra is AF has a zero-dimensional unit
space. A compact
principal groupoid has a Hausdorff orbit space and trivial isotropy, so it is
measurewise amenable (Theorem 4 of {cite}`SimsWilliams2013`); the reduced algebra of its
twist then has continuous trace (Theorem 1 of {cite}`SimsWilliams2013`),
Theorem 4.2 of {cite}`MuhlyWilliams1992`, so every derivation is inner and $d=0$. If
the groupoid is not principal, a nonclosed set of inner normalisers coming from the
isotropy over the zero-dimensional unit space gives $p>0$. Either conclusion is
incompatible with $\mathbf T$.

:::{prf:theorem} LogicArtificialis {cite}`LupiniAFSpectra2026`
:label: thm-la-afs-transfer

For every separable unital C*-algebra $A$ with $\ell_{\operatorname{aut}}(A)>0$ there
are a separable unital $2$-subhomogeneous AF Fell algebra $B$ and a standard AF
diagonal $D_B$ of $B$ with

$$
\ell_{\operatorname{aut}}(B)=\ell_{\operatorname{Aut}}(B)=\ell_{\operatorname{aut}}(A)
=\ell_{\operatorname{Aut}}(A),\qquad \ell(B,D_B)=\Delta_5(\ell_{\operatorname{aut}}(A)).
$$

Consequently $\operatorname{Spec}_{\mathrm{dyn}}(\mathcal A)
=\operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF})$
(Proposition 5.3 and Corollaries 5.4 and 5.8 of {cite}`LupiniAFSpectra2026`).
:::

:::{prf:proof}
{prf:ref}`prop-afs-universalaf` gives a $2$-subhomogeneous AF algebra with
a standard AF diagonal and the asserted lengths, and
{prf:ref}`cor-afs-universal-fell-structure` gives one that is moreover a
Fell algebra. The equality of spectra is
{prf:ref}`cor-afs-absolutespectrumuniversal`.
:::

*Proof summary.* The first derivation residual of $A$ has a scalar
presentation (Proposition 9.20 and Lemma 9.21 of {cite}`LupiniDerivationLength2026`)
over the Stone space $K$ of the Boolean algebra generated by a countable base of
$\operatorname{Prim}(A)$: it is the quotient of the uniform closure of the gradients
$f(u)-f(v)$, for pairs $(u,v)$ in a symmetric relation $E\subseteq K^2$ determined
by $\operatorname{Prim}(A)$, by the gradients themselves, with the oscillation norm.
Replacing $E$ by its closure $F$ changes neither the norms nor the kernel, so $A$
has the same residual as the compact incidence system given by the compact
zero-dimensional space $K$ and the compact reflexive symmetric relation $F$. The boundary algebra of
{prf:ref}`thm-la-afs-realizations` built on $(K,F)$ is AF and
$2$-subhomogeneous; its outer derivations include the commutators with bounded
sequences of traceless diagonal matrices, so its derivation length is positive,
and canceling the common summand of null sequences of traceless matrices shows that
its residual is that of $A$. Polarising the relation gives a Fell algebra with the
same residual. Both zero-derivation values already occur in $\mathsf{AF}$.

:::{prf:theorem} LogicArtificialis {cite}`LupiniAFSpectra2026`
:label: thm-la-afs-general-spectrum

$$
\operatorname{Spec}_{\mathrm{dyn}}(\mathcal A)=\operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF}),
\qquad
\operatorname{Spec}_{\mathrm{dyn}}(\mathcal K)=\operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF}_{\mathsf{std}}),
\qquad
\operatorname{Spec}_{\mathrm{dyn}}(\mathcal C)=\operatorname{Spec}_{\mathrm{dyn}}(\mathsf{AF}_{\mathsf{Cart}})\cup\{\mathbf T\}.
$$

Every positive value of the derivation length of a separable unital C*-algebra is
realised by a standard AF pair whose algebra is $2$-subhomogeneous and Fell, and in
each of the three spectra the positive values of constant tuples form
$V_{\mathsf{AF}}$ (Theorem 1.5 of {cite}`LupiniAFSpectra2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-afs-generalspectrum`; the C*-diagonal pairs are the
Kumjian pairs of {eq}`eq-afs-specallkumjian`.
:::

*Proof summary.* The absolute equality is {prf:ref}`thm-la-afs-transfer`.
Above the first level every Cartan quintuple is constant, with a positive derivation
length as common value, so {prf:ref}`thm-la-afs-transfer` realises it by a
standard AF pair. At or below the first level, a residual comparison for
residually topologically principal Weyl groupoids
(Theorem 4.28 and Corollary 4.37 of {cite}`LupiniCartanLength2026`), which applies to
every C*-diagonal because its Weyl groupoid is principal, leaves only
$\Delta_5(0)$, $\mathbf H$ and $\Delta_5(1)$, the low values of standard AF pairs.
For arbitrary Cartan pairs the low list of {prf:ref}`thm-la-dlc-comparison`(4)
adds $\mathbf S$, $\mathbf J$ and $\mathbf T$; the first two occur in AF algebras,
and $\mathbf T$ occurs for the reflection crossed product of the interval but, by
{prf:ref}`prop-la-afs-low-exclusion`, in no AF algebra.

:::{prf:theorem} LogicArtificialis {cite}`LupiniAFSpectra2026`
:label: thm-la-afs-structural

All algebras below are separable and unital. Put $V=V_{\mathsf{AF}}$ and
$\Delta_k(V)=\{\Delta_k(v):v\in V\}$, and write $\mathbf Z=\Delta_5(0)$. The
dynamical spectra of the algebras, of their Cartan pairs and of their C*-diagonal
pairs in the following classes are:

$$
\begin{array}{c|c|c|c}
\text{class} & \ell(A) & \ell(A,D),\ D\text{ Cartan} & \ell(A,D),\ D\text{ C*-diagonal}\\
\hline
\text{preliminary} & \{(0,0)\}\cup\Delta_2(V) & \{\mathbf Z,\mathbf S,\mathbf T\}\cup\Delta_5(V)
  & \{\mathbf Z\}\cup\Delta_5(V)\\
\text{preliminary AF} & \{(0,0)\}\cup\Delta_2(V) & \{\mathbf Z,\mathbf S\}\cup\Delta_5(V)
  & \{\mathbf Z\}\cup\Delta_5(V)\\
\text{scattered} & \{(0,0)\}\cup\Delta_2(O) & \{\mathbf Z,\mathbf S\}\cup\Delta_5(O)
  & \{\mathbf Z\}\cup\Delta_5(O)\\
\text{simple} & \{(0,0),(0,\tfrac12)\} & \{\mathbf Z,\mathbf H\} & \{\mathbf Z,\mathbf H\}\\
\text{continuous trace} & \{(0,0)\} & \{\mathbf Z\} & \{\mathbf Z\}
\end{array}
$$

The first two rows remain valid with preliminary replaced by liminal, Fell,
$n$-subhomogeneous, or $n$-subhomogeneous Fell, for any fixed $n\geq2$, also when
the largest dimension of an irreducible representation is required to equal $n$;
the last row applies to $n$-homogeneous algebras for every $n\geq1$. An algebra
with a fractional common length is not scattered. Every positive value has a Fell
AF realisation, which is liminal, does not have continuous trace and has a
non-Hausdorff primitive ideal space (Theorem 5.11 of {cite}`LupiniAFSpectra2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-afs-structural-spectra`; liminal and liminary are
synonyms.
:::

*Proof summary.* A unital algebra is liminal exactly when it is preliminary, and Fell
algebras are liminal ({prf:ref}`prop-unital-liminal-fdi` and
{prf:ref}`thm-fell-algebras`). For preliminary Cartan pairs the orbits of the Weyl
groupoid are finite, because the vectors obtained from normalisers at a point of the
orbit are orthogonal in a finite-dimensional irreducible representation; then the
compact-remainder decomposition of Proposition 4.33 of {cite}`LupiniCartanLength2026`
shows that $\rho=0$ only for compact Weyl groupoids, which excludes $\mathbf H$ and
$\mathbf J$. preliminary algebras are nuclear, so $\rho=d$ for C*-diagonals. The reflection
crossed products realising $\mathbf S$ and $\mathbf T$ are $2$-subhomogeneous and
Fell, the rank-one projections $(1\pm u)/2$ given by the order-two unitary $u$
covering the spectrum. The scattered row is the scattered spectrum of
Theorems 1.1 and 1.2 of {cite}`LupiniScattered2026`. Simple unital algebras have only
inner derivations; a separable unital algebra has automorphism length $0$ exactly
when it has continuous trace ({prf:ref}`thm-la-der-continuous-trace`), which for
a simple unital algebra means that it is a matrix algebra. A Fell algebra has
Hausdorff spectrum exactly when it has continuous trace.

:::{prf:corollary} LogicArtificialis {cite}`LupiniAFSpectra2026`
:label: cor-la-afs-structural-subclasses

The scattered row of {prf:ref}`thm-la-afs-structural` remains valid under any
combination of the AF, preliminary, liminal, Fell and $n$-subhomogeneous conditions, for a
fixed $n\geq2$, and the spectrum of the standard AF diagonals in these scattered
classes is $\{\Delta_5(0)\}\cup\Delta_5(O)$. The simple row remains valid in the
simple AF class, also for standard AF pairs, while simple preliminary, liminal, Fell and
subhomogeneous algebras are matrix algebras. The continuous-trace, homogeneous,
commutative and finite-dimensional classes, and their AF subclasses, have spectra
$\{(0,0)\}$ and $\{\Delta_5(0)\}$ (Corollary 5.12 of {cite}`LupiniAFSpectra2026`).
:::

:::{prf:proof}
This is {prf:ref}`cor-afs-resolved-structural`.
:::

*Proof summary.* The witnesses of the scattered row can be chosen scattered,
$2$-subhomogeneous, Fell and AF, with standard AF diagonals, and a matrix summand
fixes the largest dimension of an irreducible representation. A simple preliminary unital
algebra is a matrix algebra, and the remaining classes have continuous trace.

:::{prf:theorem} LogicArtificialis {cite}`LupiniAFSpectra2026`
:label: thm-la-afs-corridor

For $m\geq2$ let $K_m$ be the compact countable space with vertices
$v_0,\ldots,v_m$ and $m$ copies $(x_{j,n})_{n\in\mathbb{Z}}$ of $\mathbb{Z}$, with
$x_{j,n}\to v_{j-1}$ as $n\to-\infty$ and $x_{j,n}\to v_j$ as $n\to+\infty$, with
nearest-neighbour edges along each copy, their limiting loops at the vertices, and
one edge from $v_0$ to $v_m$. On the one-point compactification of the disjoint
union of the $K_m$, the uniform closure $X$ of the real incidence gradients and the
space $N$ of gradients have $\ell_{\mathrm{Ph}}(X/N)=2$, and the corresponding
standard AF pair $(A,D)$ has $\ell(A)=(3,3)$ and $\ell(A,D)=\Delta_5(3)$
(Theorem 1.7 of {cite}`LupiniAFSpectra2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-afs-corridorintro`, for the wedge of
[](#sec-afs-corridor); its phantom length is computed in
{prf:ref}`prop-afs-wedgestage`.
:::

*Proof summary.* On each block the oscillation norm of a gradient and the
gauge of the closure of the intrinsic unit ball are inequivalent, with constants
depending on $m$ (Proposition A.1 of {cite}`LupiniScattered2026`). The first canonical
Solecki stage of the wedge consists of the families of block gradients whose gauges
tend to zero, and in it $N$ is $\boldsymbol\Pi^0_3$-complete, so the phantom length
is $2$, not $1$. The vertex space is countable and compact, hence zero-dimensional,
so the boundary algebra is AF; the shift by $1$ and
{prf:ref}`thm-la-afs-rigidity` give the quintuple.

:::{prf:proposition} LogicArtificialis {cite}`LupiniAFSpectra2026`
:label: prop-la-afs-cantor

For every nonzero countable successor ordinal $\beta$ there are a separable real
Banach space $Z_\beta$ and an injective bounded operator
$S_\beta\colon C(2^{\mathbb{N}},\mathbb{R})\to Z_\beta$ with dense range $N_\beta$
such that $N_\beta\in\boldsymbol\Sigma^0_{1+\beta+1}(Z_\beta)\setminus
\boldsymbol\Pi^0_{1+\beta+1}(Z_\beta)$ and
$\ell_{\mathrm{Ph}}(Z_\beta/N_\beta)=\beta+\tfrac12-\varepsilon$
(Corollary 10.11 of {cite}`LupiniAFSpectra2026`).
:::

:::{prf:proof}
This is {prf:ref}`cor-afs-lr-cor-cantor`.
:::

*Proof summary.* An injective operator between separable Banach spaces whose
range has exactly the additive class $\boldsymbol\Sigma^0_{1+\beta+1}$
(Theorem 21 of {cite}`LupiniCorrigendum2026`) is extended to the domain
$C(2^{\mathbb{N}},\mathbb{R})$ in the manner of the product decompositions of
operator images of Propositions 6.1 and 6.5(1) of {cite}`Banakh2000`, preserving its
ambient Borel class; the amended classification
(Amended Theorem 6.1 of {cite}`LupiniCorrigendum2026`) then gives the Solecki rank and the
length.

:::{prf:remark}
:label: rem-la-afs-lower-values

The lower fractional values $\sigma+\tfrac12-\varepsilon$ over countable successor
ordinals $\sigma$ are excluded for every separable unital C*-algebra and every
coordinate of every Cartan pair by {prf:ref}`thm-la-dlc-successor-exclusion`.
{prf:ref}`prop-la-afs-cantor` shows that this exclusion cannot follow from
the Banach space geometry of the incidence residuals alone, since operator ranges
on the domain $C(2^{\mathbb{N}},\mathbb{R})$ of incidence gradients take these
values; it rests on the two-point form of the incidence operator and its ambient
norm (Section 1 and Corollary 10.15 of {cite}`LupiniAFSpectra2026`). At a zero or limit
base there is no lower symbol, and the two upper values are told apart by terminal
$F_\sigma$ and terminal $D(\boldsymbol\Pi^0_2)\setminus\boldsymbol\Sigma^0_2$
membership.
:::
