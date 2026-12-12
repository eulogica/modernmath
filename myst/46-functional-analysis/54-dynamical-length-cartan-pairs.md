(sec-dynamical-length-cartan-pairs)=
# Dynamical length of Cartan pairs

A Cartan pair $(A,D)$ ([](#sec-cartan-pairs)) carries two kinds of
symmetry: the continuous cocycles of its Weyl groupoid, modulo the coboundaries,
and the derivations and automorphisms of the algebra, modulo the inner ones.
LogicArtificialis measures both by phantom lengths
({prf:ref}`def-la-phantom-length`) and collects five of them, two from the
groupoid and three from the algebra, in the *dynamical length*
$\ell(A,D)=(\rho,\tau,d,p,q)$. The results of this section, from a preprint of
LogicArtificialis posted on Zenodo {cite}`LupiniCartanLength2026`, determine all
the relations among the five coordinates. Above the first level of the scale
$\omega_1^{\mathrm{Ph}}$ all five agree; at or below it exactly six quintuples
occur; and only one coordinate, the setwise relative automorphism length, can
depend on the twist, and only on one sheet. The comparison yields exclusions of
values on the scale for every separable unital C*-algebra, rigidity results for
residually topologically principal Weyl groupoids, invariance under groupoid
equivalence, and answers to two questions on cohomological lengths of groupoids
({prf:ref}`rem-la-gcl-open-problems`). The preprint has not been refereed; the results are proved below by its
arguments.

The cohomological lengths $\ell^1(G;\mathbb{R})$, $\ell^1(G;\mathbb{T})$ and
$\ell^1_{\mathrm b}(G;\mathbb{R})$ of a groupoid are those of
{prf:ref}`def-la-cohomological-length`
and {prf:ref}`def-la-bounded-cohomological-length`, and the derivation and
automorphism lengths $\ell_{\operatorname{aut}}(A)$ and
$\ell_{\operatorname{Aut}}(A)$ those of {prf:ref}`def-la-dynamical-length`.
A locally compact Hausdorff étale groupoid $G$ is *residually topologically
principal* if its reduction $G|_F$ to every closed invariant subset $F$ of
$G^{(0)}$ is topologically principal (Definition 6.1 and the paragraph after
it of {cite}`LupiniNormalizer2026`).

:::{prf:definition} Relative lengths
:label: def-la-dlc-relative-lengths

Let $A$ be a separable unital C*-algebra and $D$ a Cartan subalgebra of $A$.
Write $\operatorname{aut}(A|D)$ for the bounded $*$-derivations of $A$ that vanish
on $D$, equivalently that map $D$ into itself, and
$\operatorname{inn}(A|D)=\{\operatorname{ad}(h):h\in iD_{\mathrm{sa}}\}$;
$\operatorname{Aut}^D(A)$ for the automorphisms that fix $D$ pointwise and
$\operatorname{Inn}^D(A)=\{\operatorname{Ad}(u):u\in U(D)\}$; and
$\operatorname{Aut}(A|D)$ for the automorphisms that map $D$ onto itself and
$\operatorname{Inn}(A|D)=\operatorname{Inn}(A)\cap\operatorname{Aut}(A|D)$. Put

$$
\operatorname{out}(A|D)=\operatorname{aut}(A|D)/\operatorname{inn}(A|D),\quad
\operatorname{Out}^D(A)=\operatorname{Aut}^D(A)/\operatorname{Inn}^D(A),\quad
\operatorname{Out}(A|D)=\operatorname{Aut}(A|D)/\operatorname{Inn}(A|D).
$$

The *relative derivation length* $\ell_{\operatorname{aut}}(A|D)$ is $0$ if
$\operatorname{out}(A|D)=0$ and otherwise $1$ plus the phantom length of the
quotient of the norm closure of $\operatorname{inn}(A|D)$ by
$\operatorname{inn}(A|D)$. The *pointwise* and *setwise relative
automorphism lengths* are
$\ell^D_{\operatorname{Aut}}(A)=\ell_{\mathrm{Ph}}(\operatorname{Out}^D(A))$ and
$\ell_{\operatorname{Aut}}(A|D)=\ell_{\mathrm{Ph}}(\operatorname{Out}(A|D))$
(Section 2 of {cite}`LupiniCartanLength2026`), called the $D$-fixed and the
$D$-invariant lengths in Definition 5.13 of {cite}`LupiniNormalizer2026`.
:::

:::{prf:definition} Dynamical length of a Cartan pair
:label: def-la-dlc-dynamical-length

Let $(A,D)$ be a separable unital Cartan pair with Weyl twist $\Sigma\to G$
({prf:ref}`thm-renault-cartan`). Its *dynamical length* is

$$
\ell(A,D)=(\rho,\tau,d,p,q),\qquad
\rho=\ell^1_{\mathrm b}(G;\mathbb{R}),\quad \tau=\ell^1(G;\mathbb{T}),\quad
d=\ell_{\operatorname{aut}}(A),\quad p=\ell_{\operatorname{Aut}}(A|D),\quad
q=\ell_{\operatorname{Aut}}(A)
$$

(equation (6) of {cite}`LupiniCartanLength2026`). It depends only on the pair, since
the Weyl twist is unique up to isomorphism; the pair $(d,q)$ is the dynamical
length $\ell(A)$ of $A$ ({prf:ref}`def-la-dynamical-length`). Tuples are
compared coordinatewise.
:::

(sec-dlc-part-two-input)=
## Background, notation, and imported results

We use the definitions and results of Sections 2–4 of {cite}`LupiniGroupoidLength2026` with their stated
hypotheses. Here we recall the core notation; specialised notions not
repeated below are used in the sense of that paper. A group with a Polish
cover is a quotient $E/N$, where $E$ is Polish and $N\trianglelefteq E$ is a
Polish normal subgroup, meaning that $N$ carries its intrinsic Polish group
topology with continuous inclusion into $E$; equivalently, $N$ is
Polishable. This topology need not be the subspace topology. The associated
Solecki subgroups are denoted $s_\xi^N(E)$, and the phantom length of
$E/N$ by $\ell_{\mathrm{Ph}}(E/N)$.

We use the fractional-ordinal phantom scale of
Sections 2.1–2.3 of {cite}`LupiniDerivationLength2026`
and Section 2 of {cite}`LupiniNormalizer2026`, based on
Amended Theorem 6.1 of {cite}`LupiniCorrigendum2026`.
For a zero or limit ordinal $\lambda$ and a successor ordinal $\sigma$,
respectively, the order is

$$
 \lambda<\lambda+\tfrac12<\lambda+\tfrac12+\varepsilon<\lambda+1,
 \qquad
 \sigma<\sigma+\tfrac12-\varepsilon<\sigma+\tfrac12
          <\sigma+\tfrac12+\varepsilon<\sigma+1.
$$

The symbol $\varepsilon$ is formal. Left addition is
$\beta+(\alpha+i)=(\beta+\alpha)+i$ whenever the symbols exist;
this convention is not a general exact shift theorem.
For $\lambda$ zero or limit and $n<\omega$, the pointclasses attached to
the individual indices are

$$
\begin{array}{c|c}
\text{index}&\text{associated pointclass}\\\hline
\lambda&\mathbf{\Pi}^0_{1+\lambda}\\
\lambda+\tfrac12&\mathbf{\Sigma}^0_{1+\lambda+1}\\
\lambda+\tfrac12+\varepsilon&D(\mathbf{\Pi}^0_{1+\lambda+1})\\
\lambda+n,\ n\geq1&\mathbf{\Pi}^0_{1+\lambda+n+1}\\
\lambda+n+\tfrac12-\varepsilon,\ n\geq1&
 \mathbf{\Pi}^0_{1+\lambda+n+1}\cup
 \mathbf{\Sigma}^0_{1+\lambda+n+1}\\
\lambda+n+i,\ n\geq1,\ i\in\{\tfrac12,\tfrac12+\varepsilon\}&
 D(\mathbf{\Pi}^0_{1+\lambda+n+1}).
\end{array}
$$

For each index $\alpha$, let $\Gamma_\alpha$ denote the pointclass associated
with $\alpha$ in the preceding table. Thus

$$
 \Gamma_{\lambda+n+\frac12-\varepsilon}
 =\mathbf{\Pi}^0_{1+\lambda+n+1}\cup
  \mathbf{\Sigma}^0_{1+\lambda+n+1}\qquad(n\geq1).
$$

The multiplicative component has already been assigned at the preceding
integer index, so the sets newly available at
$\lambda+n+\tfrac12-\varepsilon$ are the additive ones. With this
convention the family $(\Gamma_\alpha)_\alpha$ is increasing:
$\Gamma_\alpha\subseteq\Gamma_\beta$ whenever $\alpha\leq\beta$.
The values of the Borel length are unaffected, since at a successor
$\sigma$ a set lying in $\mathbf{\Pi}^0_{1+\sigma+1}$ already lies in
$\Gamma_\sigma$.
The Borel length $\ell_{\mathbf{\Delta}}(E/N)$ is the least index $\alpha$
with $N\in\Gamma_\alpha(E)$. For the canonical
Solecki stages $S_\alpha=s_\alpha^N(E)$, with
$S_0=\overline N^{\,E}$, the phantom thresholds are

$$
\begin{aligned}
 \ell_{\mathrm{Ph}}(E/N)\leq\alpha
 &\ \Longleftrightarrow\ S_\alpha=N,\\
 \ell_{\mathrm{Ph}}(E/N)\leq\alpha+\tfrac12
 &\ \Longleftrightarrow\ N\in\mathbf{\Sigma}^0_2(S_\alpha),\\
 \ell_{\mathrm{Ph}}(E/N)\leq\alpha+\tfrac12+\varepsilon
 &\ \Longleftrightarrow\ N\in D(\mathbf{\Pi}^0_2)(S_\alpha),\\
 \ell_{\mathrm{Ph}}(E/N)\leq\sigma+\tfrac12-\varepsilon
 &\ \Longleftrightarrow\ \ell_{\mathbf{\Delta}}(E/N)
                    \leq\sigma+\tfrac12-\varepsilon
                    \quad(\sigma\text{ a successor}).
\end{aligned}
$$

Here $D(\mathbf{\Pi}^0_\eta)$ consists of differences of two
$\mathbf{\Pi}^0_\eta$ sets. In particular, at a successor
$\sigma$ with rank $\sigma+1$ and terminal $\mathbf{\Sigma}^0_2$ denominator,
the exact value is $\sigma+\tfrac12-\varepsilon$ precisely when
$N\in\mathbf{\Sigma}^0_{1+\sigma+1}(E)$, the multiplicative half of
$\Gamma_{\sigma+\frac12-\varepsilon}$ being already excluded by the rank
hypothesis; otherwise it is
$\sigma+\tfrac12$. For the operator lengths and the cohomological lengths
of Weyl groupoids studied here, the first alternative never occurs, by
{prf:ref}`thm-dlc-absolute-successor-exclusion` and {prf:ref}`cor-dlc-cartan-successor-exclusion`; the criterion is recorded
because the proof of that theorem uses it. A terminal
$D(\mathbf{\Pi}^0_2)\setminus\mathbf{\Sigma}^0_2$ denominator
gives $\sigma+\tfrac12+\varepsilon$.
For a group $E/N$ with a Polish cover, its canonical phantom subgroups
are defined by $\operatorname{Ph}^\alpha(E/N)=S_\alpha/N$.
The same conventions apply to homogeneous spaces and to separable
Banach covers; nonseparable Banach covers are used only before passing
to the separable first residual specified below.

All five coordinates and all Borel lengths in this paper use this
scale. Borel-definable isomorphisms preserve these invariants, and
{prf:ref}`lem-dlc-additive-coefficients` supplies the additional test
in the Polish cocycle groups $Z^1(G;\mathbb R)$ and $Z^1(G;\mathbb T)$ for
the ordinary real–circle equality. No projection is applied to the five
coordinates.

Let $G/N$ and $H/M$ be homogeneous spaces with Polish covers. A pointed map $
f:G/N\to H/M$ is *Borel-definable* if it admits a Borel lift $
\varphi:G\to H$, that is, 

$$
f(gN)=\varphi(g)M\qquad(g\in G).
$$

When $N$ and $M$ are normal, a group homomorphism that is Borel-definable in
this sense is called a *Borel-definable homomorphism*. A pointed map is
an *airomorphism* if it admits a lift that is a continuous homomorphism
of the covering Polish groups. An *iso-airomorphism* is a bijective
airomorphism whose inverse is also an airomorphism.
Here a *space with a Banach cover* means a quotient $V/L$, where
$V$ is a Banach space and $L\subseteq V$ is a linear subspace carrying
a Banach topology for which the inclusion into $V$ is continuous.
When both Banach spaces are separable, this is a Banach space with a
Polish cover in the terminology of
Section 2.4 of {cite}`LupiniDerivationLength2026`.
The analogous terminology for maps uses continuous linear lifts
between the covering Banach spaces. The covers need not be separable;
the first residual covers used to define the derivation lengths below
are separable.

We use the Borel length $\ell_{\mathbf{\Delta}}$ and the
phantom-to-Borel transfer map 

$$
\theta(p)=
\begin{cases}
\sigma+\tfrac12, & p=\sigma+\tfrac12+\varepsilon\text{ with $\sigma$ a
successor ordinal}, \\
p, & \text{otherwise},
\end{cases}
$$ (eq-dlc-part-two-delta-transfer)

so that $\ell_{\mathbf{\Delta}}=\theta\circ\ell_{\mathrm{Ph}}$ by
Corollary 2.4 of {cite}`LupiniNormalizer2026`, where this map is denoted $\tau$.
The map $\theta$ fixes every lower successor value. The
classification is used in the corrected form of
Amended Theorems 3.3 and 6.1 of {cite}`LupiniCorrigendum2026`.

We shall use the following functorial consequences of the Solecki
construction. Stagewise functoriality for Borel-definable group
homomorphisms is given in Corollaries 8–9 of {cite}`LupiniCorrigendum2026`;
the length inequalities are also recorded in
Subsection 2.5 of {cite}`LupiniDerivationLength2026` and
Lemma 2.5 of {cite}`LupiniNormalizer2026`.

:::{prf:lemma} Corollaries 8–9 of {cite}`LupiniCorrigendum2026` and Lemma 2.5 of {cite}`LupiniNormalizer2026`
:label: lem-dlc-airomorphism-transfer

Let $\varphi :G/N\rightarrow H/M$ be an
injective Borel-definable homomorphism between groups with a Polish cover.
Then, for every $\alpha <\omega _{1}$, it restricts to an injective
Borel-definable homomorphism
$\operatorname{Ph}^{\alpha }(G/N)\rightarrow \operatorname{Ph}^{\alpha }(H/M)$, and
$\ell _{\mathrm{Ph}}(G/N)\leq \ell _{\mathrm{Ph}}(H/M)$.
If $\varphi $ is bijective, these restrictions are bijective for every
$\alpha <\omega _{1}$, and
$\ell _{\mathrm{Ph}}(G/N)=\ell _{\mathrm{Ph}}(H/M)$.
:::

We write $\omega_1^{\mathrm{Ph}}$ for the phantom scale and
$\omega_1^{\mathbf{\Delta}}=\theta(\omega_1^{\mathrm{Ph}})$ for the
corresponding Borel scale. If $N\leq G$, then $E_N^G$ denotes the coset
equivalence relation on $G$. We write $E_0$ for eventual equality on $2^{
\mathbb{N}}$ and $E_0^{\mathbb{N}}$ for its coordinatewise product on $(2^{
\mathbb{N}})^{\mathbb{N}}$; thus $(x_n)E_0^{\mathbb{N}}(y_n)$ exactly when $
x_nE_0y_n$ for every $n$. Finally, $\leq_{\mathrm{B}}$ denotes Borel
reducibility.

For a locally compact Polish groupoid $G$ and a topological abelian group $M$
, regarded as a trivial $G$-module, write $s,r:G\to G^{(0)}$ for the source
and range maps. The continuous degree-one cocycles are the maps $c:G\to M$
satisfying $c(\gamma\eta)=c(\gamma)+c(\eta)$ on composable pairs. For $b\in
C(G^{(0)},\mathbb{R})$ and $u\in C(G^{(0)},\mathbb{T})$, put 

$$
\partial b=b\circ r-b\circ s, \qquad \partial^\times u=(u\circ r)\,\overline{
(u\circ s)}, \qquad \exp_i(t)=e^{it}.
$$

We write $Z^1(G;M)$, $B^1(G;M)$, and $H^1(G;M)$ for the continuous
degree-one cocycles, coboundaries, and cohomology, respectively, with the
compact-open topology on the cochain groups; for circle coefficients the
cocycle identity and coboundary formula are read multiplicatively. More
generally, with 

$$
G^{(n)}=\{(\gamma_1,\ldots,\gamma_n):s(\gamma_i)=r(\gamma_{i+1}) \text{ for }
1\leq i<n\},
$$

the continuous bar complex is $C^n(G;M)=C(G^{(n)},M)$. For $n\geq1$ its
differential is 

$$
\begin{aligned}
(d^n b)(\gamma_1,\ldots,\gamma_{n+1})={}&b(\gamma_2,\ldots,\gamma_{n+1}) \\
&+\sum_{i=1}^n(-1)^i b(\gamma_1,\ldots,\gamma_i\gamma_{i+1},\ldots,
\gamma_{n+1}) \\
&+(-1)^{n+1}b(\gamma_1,\ldots,\gamma_n),
\end{aligned}
$$

while $d^0b=b\circ r-b\circ s$. If $G$ is locally compact Polish and $M$ is
Polish, then the cochain groups are Polish for compact-open convergence, $
Z^n(G;M)$ is closed, and $B^n(G;M)$ carries the quotient Polish topology
induced by $d^{n-1}$. Thus $H^n(G;M)=Z^n(G;M)/B^n(G;M)$ is canonically a
group with a Polish cover, and 

$$
\ell^n(G;M)=\ell_{\mathrm{Ph}}(H^n(G;M)).
$$

This is continuous bar cohomology, rather than the derived or Čech
cohomology of equivariant sheaves.

In degree zero we use 

$$
I_{\mathbb{R}}=H^0(G;\mathbb{R})=C(G^{(0)},\mathbb{R})^G, \qquad I_{\mathbb{T
}}=H^0(G;\mathbb{T})=C(G^{(0)},\mathbb{T})^G.
$$

For real coefficients a subscript $\mathrm{b}$ denotes the bounded complex
with the supremum norm. For compact unit space, the three cohomological
lengths used here are 

$$
\ell_{\mathrm{b}}^1(G;\mathbb{R}),\qquad \ell^1(G;\mathbb{R}),\qquad
\ell^1(G;\mathbb{T}),
$$

with the bounded normalisation of Section 3 of {cite}`LupiniGroupoidLength2026`. When $G^{(0)}$ is
compact, one has 

$$
B_{\mathrm{b}}^1(G;\mathbb{R})=B^1(G;\mathbb{R}),
$$

and, following the notation of the cohomology companion, we write 

$$
\begin{aligned}
\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R}) &=\overline{B_{\mathrm{b}
}^{1}(G;\mathbb{R})}^{\,\|\cdot\|_\infty}, \\
\operatorname{Ph}^{1}Z^{1}(G;\mathbb{T})
&=s_1^{B^1(G;\mathbb{T})}\bigl(Z^1(G;\mathbb{T})\bigr)
=\overline{B^{1}(G;\mathbb{T})}^{\,\|\cdot\|_\infty}.
\end{aligned}
$$

The closures are taken in the corresponding cocycle groups. The
Solecki-subgroup identification is Proposition 3.3 of {cite}`LupiniGroupoidLength2026`.

In the operator-algebraic discussion, $G$ is locally compact Polish and
étale with compact unit space, unless different hypotheses are stated
explicitly. Effectiveness then agrees with topological principality
(Proposition 3.6 of {cite}`Renault2008`). We
use reduced twisted groupoid algebras throughout. A twist over $G$ is a
central groupoid extension 

$$
G^{(0)}\times\mathbb{T}\longrightarrow\Sigma \overset{\pi_\Sigma}{
\longrightarrow}G
$$

whose quotient map is a principal $\mathbb{T}$-bundle. Its associated Fell
line bundle is denoted $L_\Sigma\to G$, and $C_{\mathrm{r}}^*(G;\Sigma)$ is
the reduced completion of $C_c(G,L_\Sigma)$.

Put $A=C_{\mathrm{r}}^*(G;\Sigma)$ and $D=C(G^{(0)})$. Restriction to the
unit space extends to a faithful conditional expectation $A\to D$, and
compactly supported sections over open bisections linearly span a dense
regular subalgebra. Under the present second-countability hypotheses, 

$$
G\text{ is effective}\quad\Longleftrightarrow\quad D^{\prime }\cap A=D
\quad\Longleftrightarrow\quad (A,D)\text{ is a Cartan pair}.
$$ (eq-dlc-effective-cartan-characterization)

See Theorem 4.2, Proposition 4.3, and Corollary 4.9 of {cite}`Renault2008`. In this case the conditional expectation is unique.
The conclusion is uniform in the twist. If the full and reduced twisted
algebras coincide—for example, when $G$ is measurewise amenable—all the
relative operator conclusions below apply equally to the full completion 
(Theorem 1 of {cite}`SimsWilliams2013`).

For later use, write 

$$
N_A(D)=\{n\in A:n^*Dn\subseteq D\text{ and }nDn^*\subseteq D\}, \qquad
U(A|D)=U(A)\cap N_A(D).
$$

For clarity, the shifted bounded normalisation is 

$$
\ell_{\mathrm{b}}^1(G;\mathbb{R})=
\begin{cases}
0, & H_{\mathrm{b}}^1(G;\mathbb{R})=0, \\
1+\ell_{\mathrm{Ph}}\bigl(\operatorname{Ph}^0H_{\mathrm{b}}^1(G;\mathbb{R})\bigr), &
H_{\mathrm{b}}^1(G;\mathbb{R})\neq0.
\end{cases}
$$

The ordinary cohomological lengths use all continuous cocycles, with no
boundedness requirement. The cohomological and automorphism lengths not
designated as shifted are direct phantom lengths of their displayed groups
with a Polish cover, on the scale fixed above.

For a separable unital $C^*$-algebra $A$, the lowercase symbols $\operatorname{aut}(A)$
, $\operatorname{inn}(A)$, and $\operatorname{out}(A)$ denote bounded $*$-derivations, inner
derivations, and their quotient; explicitly, 

$$
\operatorname{inn}(A)=\{\operatorname{ad}(h):h\in iA_{\mathrm{sa}}\},
$$

with the quotient Banach topology induced by $iA_{\mathrm{sa}}$. Uppercase
symbols denote the analogous automorphism groups and quotients, with $\operatorname{
Aut}(A)$ carrying the point-norm topology and 

$$
\operatorname{Inn}(A)=\{\operatorname{Ad}(u):u\in U(A)\}
$$

carrying the quotient Polish topology induced by $U(A)$. If $D\subseteq A$
is a Cartan subalgebra, the superscript $D$ means pointwise fixation of $D$,
while $A|D$ means setwise preservation. For bounded derivations this is
equivalent to pointwise annihilation. Explicitly,

$$
\operatorname{aut}(A|D)
=\{\delta\in\operatorname{aut}(A):\delta(D)\subseteq D\}
=\{\delta\in\operatorname{aut}(A):\delta|_D=0\}.
$$

Indeed, a bounded derivation of the abelian $C^*$-algebra $D$ into itself is
zero. Thus

$$
\begin{aligned}
\operatorname{inn}(A|D)&=\{\operatorname{ad}(h):h\in iD_{\mathrm{sa}}\}, \\
\operatorname{Inn}^{D}(A)&=\{\operatorname{Ad}(u):u\in U(D)\}, \\
\operatorname{Inn}(A|D)&=\operatorname{Inn}(A)\cap\operatorname{Aut}(A|D).
\end{aligned}
$$

We use 

$$
\begin{gathered}
\operatorname{out}(A|D)=\operatorname{aut}(A|D)/\operatorname{inn}(A|D),\\
\operatorname{Out}^{D}(A)=\operatorname{Aut}^{D}(A)/
\operatorname{Inn}^{D}(A),\qquad
\operatorname{Out}(A|D)=\operatorname{Aut}(A|D)/\operatorname{Inn}(A|D),\\
\operatorname{Out}(A\ddagger
D)=\operatorname{Aut}(A|D)/\operatorname{Inn}^{D}(A). \end{gathered}
$$

We refer to $\operatorname{Out}(A\ddagger D)$ as the *intermediate outer group*: it receives $\operatorname{Out}^{D}(A)$ and surjects onto $\operatorname{Out}(A|D)$. We call the pointwise relative group and length $D$-fixed, and the
setwise relative group and length $D$-invariant, as in
Definition 5.13 of {cite}`LupiniNormalizer2026`. The pointwise and
setwise relative automorphism lengths are 

$$
\ell_{\mathrm{Aut}}^{D}(A)= \ell_{\mathrm{Ph}}(\operatorname{Out}^{D}(A)),\qquad
\ell_{\mathrm{Aut}}(A|D)= \ell_{\mathrm{Ph}}(\operatorname{Out}(A|D)).
$$

We denote the uniform closure of the setwise relative inner automorphism
group by 

$$
\operatorname{Ph}^{1}\operatorname{Aut}(A|D) :=\overline{\operatorname{Inn}(A|D)}^{\,\|\cdot\|}.
$$

For the relative derivation length put 

$$
\operatorname{Ph}^{1}\operatorname{aut}(A|D) =\overline{\operatorname{inn}(A|D)}^{\,\|\cdot\|}
$$

and 

$$
\operatorname{Ph}^{1}\operatorname{out}(A|D) :=\operatorname{Ph}^{1}\operatorname{aut}(A|D)/\operatorname{inn}(A|D).
$$

Define 

$$
\ell_{\mathrm{aut}}(A|D)=
\begin{cases}
0, & \operatorname{out}(A|D)=0, \\
1+\ell_{\mathrm{Ph}}\bigl(\operatorname{Ph}^{1}\operatorname{out}(A|D)\bigr), & \operatorname{out}
(A|D)\neq0.
\end{cases}
$$

For the absolute derivation length, the same definition uses
$\operatorname{inn}(A)$, $\operatorname{aut}(A)$, and
$\operatorname{out}(A)$ in place of their relative counterparts.
Every Cartan subalgebra satisfies metric normality with constant one and
the normaliser-correction property
(Corollary 4.24 of {cite}`LupiniNormalizer2026`).
Thus the hypotheses of the relative comparison theorems hold for the
Cartan pairs considered here.

The first-stage comparison that connects these three invariants will be used
repeatedly (Theorem 5.21 of {cite}`LupiniNormalizer2026`).

:::{prf:theorem} Relative first dichotomy, Theorem 5.21 of {cite}`LupiniNormalizer2026`
:label: thm-dlc-relative-first-dichotomy

Let $A$ be a separable unital
$C^*$-algebra and let $D\subseteq A$ be a regular masa that is the range of a
conditional expectation. Then the following conditions are equivalent: 

$$
\operatorname{out}(A|D)=0,\qquad \ell_{\mathrm{aut}}(A|D)=0,\qquad \ell_{\mathrm{Aut}
}^{D}(A)\leq\tfrac12,\qquad \ell_{\mathrm{Aut}}(A|D)\leq\tfrac12.
$$ (eq-dlc-relative-first-dichotomy)

They are also equivalent to $\operatorname{Inn}^{D}(A)$ being $\mathbf{\Sigma}^0_2$
in $\operatorname{Aut}^{D}(A)$ and to $\operatorname{Inn}(A|D)$ being $\mathbf{\Sigma}^0_2$
in $\operatorname{Aut}(A|D)$, in each case for the point-norm topology.
:::

The relative comparison also supplies the following unconditional
Cartan restriction (Theorem 7.8 of {cite}`LupiniNormalizer2026`).

:::{prf:theorem} Cartan initial-fractional exclusion, Theorem 7.8 of {cite}`LupiniNormalizer2026`
:label: thm-dlc-cartan-refined-half-exclusion

Let $(A,D)$ be a separable unital
Cartan pair. Then 

$$
\ell_{\mathrm{Aut}}^D(A),\ \ell_{\mathrm{Aut}}(A|D)
\notin\bigl\{\tfrac12+\varepsilon,\tfrac32-\varepsilon\bigr\},
$$ (eq-dlc-cartan-refined-half-exclusion)

and 

$$
\ell_{\mathrm{aut}}(A|D)\leq\ell_{\mathrm{Aut}}^D(A) \leq\ell_{\mathrm{Aut}
}(A|D).
$$ (eq-dlc-cartan-unconditional-forward-comparison)
:::

The exclusion of $\tfrac32-\varepsilon$ in
{eq}`eq-dlc-cartan-refined-half-exclusion` is the initial case of the general
one proved in [](#sec-dlc-successor-exclusion): no coordinate of a
separable unital Cartan pair takes a value $\sigma+\tfrac12-\varepsilon$
with $\sigma$ a countable successor. The displayed statement also excludes
$\tfrac12+\varepsilon$. We keep both initial exclusions here because they
follow from the relative comparison alone and are used before
[](#sec-dlc-successor-exclusion).

If $\Sigma\to G$ is the Weyl twist of $(A,D)$, the *dynamical length of
the Cartan pair $(A,D)$* is 

$$
\ell(A,D):=(\rho,\tau,d,p,q),
$$ (eq-dlc-dynamical-length-definition)

where 

$$
\begin{gathered} \rho=\ell_{\mathrm b}^{1}(G;\mathbb{R}),\qquad
\tau=\ell^{1}(G;\mathbb{T}),\\
d=\ell_{\mathrm{aut}}(A),\qquad p=\ell_{\mathrm{Aut}}(A|D),\qquad
q=\ell_{\mathrm{Aut}}(A). \end{gathered}
$$

Since the Weyl twist is unique up to isomorphism, $\ell(A,D)$ depends
only on the Cartan pair. The coordinate subtuple $(\tau,p,q)$ determines
the remaining coordinates $\rho,d$ by the recovery formulas below.
We retain $r=\ell^1(G;\mathbb R)$ as auxiliary notation for ordinary real
cohomology. This auxiliary length is not
an entry of $\ell(A,D)$. Since the unit space is
compact, $r=\tau$ in $\omega_1^{\mathrm{Ph}}$ by
{prf:ref}`lem-dlc-additive-coefficients`.

A subset $U\subseteq G^{(0)}$ is *full* if it meets every orbit,
equivalently $r(s^{-1}(U))=G^{(0)}$. For an effective groupoid, the
topological full group $[[G]]$ consists of the homeomorphisms
$r\circ(s|_O)^{-1}$ induced by full open bisections $O\subseteq G$; here
*full bisection* means $s(O)=r(O)=G^{(0)}$.
Since $G^{(0)}$ is compact, such bisections are compact. If $
o_x=(s|_O)^{-1}(x)$, the corresponding automorphism of $G$ is 

$$
\Phi_O(\gamma)=o_{r(\gamma)}\gamma o_{s(\gamma)}^{-1}.
$$

Effectiveness makes $O$ unique. We give $\operatorname{Aut}(G)$ the topology of
compact-open convergence for automorphisms and their inverses. The twist
stabiliser $\operatorname{Aut}(G)_{[\Sigma]}$ and its canonical quotient Polish
topology are defined in {prf:ref}`prop-dlc-twisted-weyl-extensions`; the
liftable topological full group $[[G]]_\Sigma$ is the image there of $\operatorname{Inn}(A|D)$.

The covered-pair identifications are proved in
{prf:ref}`prop-dlc-cohomological` and {prf:ref}`prop-dlc-cohomological-circle`,
and the Weyl extensions in
{prf:ref}`prop-dlc-twisted-weyl-extensions`. The cohomological
comparisons and closed-range results are imported from
Sections 3 and 4 of {cite}`LupiniGroupoidLength2026`. The notions of exact
twist, residual topological principality, and the diagonal
Akemann–Pedersen–Elliott (APE) property,
together with the relative operator-algebraic comparison results not proved
below, are taken from Definitions 6.1 and 6.5 of {cite}`LupiniNormalizer2026`. We recall
them informally. A twist $\Sigma\to G$ is *exact* when, for every open
invariant $U\subseteq G^{(0)}$ with $F=G^{(0)}\setminus U$, the restriction
maps give an exact sequence

$$
0\longrightarrow C_{\mathrm{r}}^*(G|_U;\Sigma|_U)
\longrightarrow C_{\mathrm{r}}^*(G;\Sigma)
\longrightarrow C_{\mathrm{r}}^*(G|_F;\Sigma|_F)\longrightarrow0,
$$

and $G$ is *inner exact* when its trivial twist is exact
(Definition 6.1 of {cite}`LupiniNormalizer2026`). The groupoid $G$ is
*residually topologically principal* when $G|_F$ is topologically
principal for every closed invariant $F\subseteq G^{(0)}$; under the present
second-countability hypotheses this is effectiveness of every such
reduction. Finally, for a masa $D\subseteq A$ and a dense sequence
$\boldsymbol c$ in $\operatorname{Ball}(A)$, a *diagonal APE sequence for
$\boldsymbol c$* is a sequence $(x_n)$ in $D_+$ with
$\sum_{n\leq N}x_n\leq1$ for every $N$ and
$\sum_n\|[x_n,c_j]\|<\infty$ for every $j$, such that, writing
$x_{\boldsymbol t}=\sum_nt_nx_n\in D^{**}$ and
$\alpha_{\boldsymbol t}=\operatorname{Ad}(\exp(ix_{\boldsymbol t}))|_A$,
every uncountable well-separated $Y\subseteq(0,1)^{\mathbb N}$ contains
$\boldsymbol t,\boldsymbol s$ with
$\alpha_{\boldsymbol t}\alpha_{\boldsymbol s}^{-1}\notin\operatorname{Inn}(A|D)$;
the pair $(A,D)$ has the *diagonal APE property* when such a sequence
exists for every $\boldsymbol c$
(Definition 6.5 of {cite}`LupiniNormalizer2026`). Its role is to force
the Borel reductions of
Proposition 6.9 of {cite}`LupiniNormalizer2026`.
In particular, the cohomological inputs are
Theorems 3.42, 4.1, and 4.3 of {cite}`LupiniGroupoidLength2026`
and the groupoid-level assertions of Corollary 4.6 of that paper: ordinary
real–circle coefficient stability, the bounded-real–circle value pairs,
and exclusion of the exceptional low pairs for open source maps.
In $\omega_1^{\mathrm{Ph}}$, {prf:ref}`lem-dlc-additive-coefficients`
supplies ordinary coefficient equality, while the relative operator
theorem supplies positive bounded-real–circle equality for the
effective étale groupoids considered here. Numbered references to the
cohomology companion refer to the Zenodo version of September 10, 2026.

The following result is Theorem 4.1 of {cite}`LupiniGroupoidLength2026`; we record its
precise form for later use. The displayed additive tests separate
$\sigma+\tfrac12-\varepsilon$ from both $\sigma$ and $\sigma+\tfrac12$,
but do not separate $\sigma$ from $\sigma+\tfrac12$, nor $\lambda$ from
$\lambda+\tfrac12$ at a zero or limit base. Indeed, the exact classes
$\mathbf{\Pi}^0_{1+\sigma+1}$ and $D(\mathbf{\Pi}^0_{1+\sigma+1})$
have the same additive membership thresholds. The length equality is
therefore recorded as a second assertion of the cited theorem rather
than deduced from the displayed equivalence.

:::{prf:lemma} Additive coefficient transfer between the cocycle Polish groups, Theorem 4.1 of {cite}`LupiniGroupoidLength2026`
:label: lem-dlc-additive-coefficients

Let $G$ be a locally compact Polish groupoid with compact unit space $X$.
Write $E=Z^1(G;\mathbb R)$, $F=Z^1(G;\mathbb T)$,
$N=B^1(G;\mathbb R)$, and $M=B^1(G;\mathbb T)$, where $E$ and $F$ carry
their compact-open Polish group topologies. For every
$2\leq\eta<\omega_1$,

$$
 N\in\mathbf{\Sigma}^0_\eta(E)
 \quad\Longleftrightarrow\quad
 M\in\mathbf{\Sigma}^0_\eta(F).
$$

Moreover the two ordinary cohomological lengths agree in
$\omega_1^{\mathrm{Ph}}$:

$$
 \ell^1(G;\mathbb R)=\ell^1(G;\mathbb T).
$$
:::

(sec-dlc-cohomological-dictionary)=
## The cocycle–operator-algebra dictionary

(sec-dlc-cohomological-identifications)=
### The two cohomological identifications

Let $\Sigma\to G$ be a twist over a locally compact Polish étale
groupoid with compact unit space, let $L=L_\Sigma$, and put 

$$
A=C_{\mathrm{r}}^*(G;\Sigma),\qquad D=C(G^{(0)}).
$$

The next two propositions prove, uniformly over the twist, the covered-pair
identifications used throughout the paper.

:::{prf:proposition} Cohomology and relative derivations, Proposition 3.1 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-cohomological

For a continuous function $c:G\to\mathbb{R}$,
define fibrewise multiplication on $C_c(G,L)$ by 

$$
(D_c\xi)(\gamma)=ic(\gamma)\xi(\gamma).
$$

Then the following hold.

1. If $c$ is bounded, then $D_c$ extends to a bounded $*$-derivation of 
   
   $
   A $
   
    if and only if $c\in Z_{\mathrm{b}}^1(G;\mathbb{R})$. In that case
   
   
   $$
   \|c\|_\infty\leq\|D_c\|\leq2\|c\|_\infty.
   $$ (eq-dlc-twisted-derivation-norms)
   
   
2. For $c\in Z_{\mathrm{b}}^1(G;\mathbb{R})$ and 
   
   $b\in C(G^{(0)},\mathbb{R
   })$
   
   , one has
   
   
   $$
   D_c=\operatorname{ad}(ib)\quad\Longleftrightarrow\quad c=\partial b.
   $$
3. If $G$ is effective, then $c\mapsto D_c$ is a Banach-space isomorphism
   
   
   $$
   Z_{\mathrm{b}}^1(G;\mathbb{R})\longrightarrow\operatorname{aut}(A|D)
   $$
   
   
   which maps $B_{\mathrm{b}}^1(G;\mathbb{R})$ onto $\operatorname{inn}(A|D)$ and maps 
   
   $
   \operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})$
   
    onto 
   
   $\operatorname{Ph}^{1}\operatorname{aut}
   (A|D)$
   
   . It therefore induces an isomorphism of spaces with a Banach cover
   
   
   $$
   H_{\mathrm{b}}^1(G;\mathbb{R})\cong\operatorname{out}(A|D)
   $$
   
   
   and an iso-airomorphism between the first residual quotients
   
   
   $$
   \operatorname{Ph}^0H_{\mathrm{b}}^1(G;\mathbb{R}) \cong \operatorname{Ph}^{1}\operatorname{out}(A|D).
   $$
4. If $G$ is effective, then
   
   
   $$
   \ell_{\mathrm{aut}}(A|D)=\ell_{\mathrm{b}}^1(G;\mathbb{R}).
   $$ (eq-dlc-cohomological-relative-derivation-length)

   Moreover, this length is greater than $1$ if and only if $\ell^1(G;\mathbb{R}
   )>1$, and in that case the two lengths are equal.
:::

:::{prf:proof}
For $f,g\in C_c(G,L)$, the Leibniz identity for $D_c$ is equivalent,
fibrewise, to 

$$
c(\alpha\beta)=c(\alpha)+c(\beta).
$$

The converse implication can be tested at an arbitrary composable pair by
choosing nonzero sections on small trivialising bisections through its two
arrows. Thus the derivation identity is equivalent to the cocycle identity.
If $c$ is a cocycle, then $c(\gamma^{-1})=-c(\gamma)$, so $D_c$ preserves
the involution and vanishes on $D$.

For $x\in G^{(0)}$, let $\pi_x$ be the twisted regular representation on $
\ell^2(G_x,L)$ and let $M_x$ be multiplication by $c|_{G_x}$. Then 

$$
\pi_x(D_cf)=[iM_x,\pi_x(f)],
$$

which gives the upper estimate in {eq}`eq-dlc-twisted-derivation-norms`. For
the lower estimate, choose a norm-one section on an open bisection with unit
value at a prescribed arrow. On a bisection the reduced norm is the supremum
norm, and hence $\|D_c\|\geq|c(\gamma)|$. Taking the supremum proves the
lower bound.

For $b\in D_{\mathrm{sa}}$ one computes 

$$
(\operatorname{ad}(ib)f)(\gamma) =i\bigl(b(r(\gamma))-b(s(\gamma))\bigr)f(\gamma)
=D_{\partial b}f(\gamma),
$$

and the injectivity supplied by the lower norm estimate proves (2).

Suppose now that $G$ is effective and let $\delta\in\operatorname{aut}(A|D)$. The
one-parameter group $\alpha_t=\exp(t\delta)$ fixes $D$ pointwise. The
twisted Cartan-fixing correspondence gives unique $\sigma_t\in Z^1(G;\mathbb{
T})$ such that $\alpha_t(f)=\sigma_tf$ on $C_c(G,L)$ (Corollary 2.1.17
and Proposition 2.1.19 of {cite}`Komura2026`). Uniqueness makes $
t\mapsto\sigma_t$ a one-parameter group. The estimate 

$$
|\sigma_t(\gamma)-\sigma_u(\gamma)| \leq\|\alpha_t-\alpha_u\| \leq
e^{|t-u|\|\delta\|}-1
$$

shows that $\sigma_t(\gamma)=e^{itc(\gamma)}$ for a bounded function $c$,
uniformly in $\gamma$. Moreover, $c$ is continuous, as the uniform limit of $
(\sigma_t-1)/(it)$ as $t\to0$, and is a cocycle. Differentiating on
bisection-supported sections gives $\delta=D_c$. This proves surjectivity.
The norm comparison and (2) then identify the two covered pairs, their
closures, and their first residual quotients. The equality of the normalised
lengths follows. The final comparison with ordinary real cohomology follows
from {prf:ref}`lem-dlc-additive-coefficients` and Theorem 4.3 of {cite}`LupiniGroupoidLength2026`, since the source map
of an étale groupoid is open.
:::

:::{prf:proposition} Cohomology and pointwise relative automorphisms, Proposition 3.2 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-cohomological-circle

For a continuous function $\sigma:G\to
\mathbb{T}$, define 

$$
(\alpha_\sigma\xi)(\gamma)=\sigma(\gamma)\xi(\gamma) \qquad(\xi\in C_c(G,L)).
$$

Then the following hold.

1. The map $\alpha_\sigma$ extends to a $*$-automorphism of $A$ if and
   only if $\sigma\in Z^1(G;\mathbb{T})$. The assignment 
   
   $\sigma\mapsto\alpha_
   \sigma$
   
    is injective and, for cocycles $\sigma,\tau$,
   
   
   $$
   \|\sigma-\tau\|_\infty \leq\|\alpha_\sigma-\alpha_\tau\|_{\mathcal{B}(A)}
   \leq2\|\sigma-\tau\|_\infty.
   $$ (eq-dlc-twisted-circle-uniform-norms)
2. For $\sigma\in Z^1(G;\mathbb{T})$ and $u\in U(D)$,
   
   
   $$
   \alpha_\sigma=\operatorname{Ad}(u) \quad\Longleftrightarrow\quad
   \sigma=\partial^\times u.
   $$
3. If $G$ is effective, then
   
   
   $$
   Z^1(G;\mathbb{T})\longrightarrow\operatorname{Aut}^{D}(A),
   \qquad\sigma\longmapsto\alpha_\sigma,
   $$ (eq-dlc-twisted-circle-homeomorphism)
   
   
   is an isomorphism of Polish groups mapping $B^1(G;\mathbb{T})$ onto 
   
   $\operatorname{
   Inn}^{D}(A)$
   
   . It induces an iso-airomorphism
   
   
   $$
   H^1(G;\mathbb{T})\cong\operatorname{Out}^{D}(A).
   $$
4. If $G$ is effective, then
   
   
   $$
   \ell_{\mathrm{Aut}}^{D}(A)=\ell^1(G;\mathbb{T}).
   $$ (eq-dlc-cohomological-relative-automorphism-length)
:::

:::{prf:proof}
Multiplicativity on $C_c(G,L)$ is equivalent, by the same bisection test as
above, to $\sigma(\alpha\beta)=\sigma(\alpha)\sigma(\beta)$. A circle-valued
cocycle is $1$ on units and satisfies $\sigma(\gamma^{-1})=\overline{
\sigma(\gamma)}$, so $\alpha_\sigma$ preserves the involution and fixes $D$
pointwise. In the regular representation at $x$, it is implemented by the
unitary that multiplies $\ell^2(G_x,L)$ by $\sigma|_{G_x}$; hence it is
isometric and extends to $A$, with inverse $\alpha_{\overline\sigma}$.

For $\eta=\sigma\overline\tau$, the bisection-section estimate gives
the lower bound in {eq}`eq-dlc-twisted-circle-uniform-norms`. For the upper
bound, let $U_{\eta,x}$ be multiplication by $\eta|_{G_x}$ in the regular
representation. Then

$$
 \|\operatorname{Ad}(U_{\eta,x})(T)-T\|
 \leq 2\|U_{\eta,x}-1\|\,\|T\|
 \leq 2\|\eta-1\|_\infty\|T\|.
$$

Taking the supremum over $x$ gives the required upper bound.
For $u\in U(D)$, direct convolution gives

$$
(\operatorname{Ad}(u)f)(\gamma) =u(r(\gamma))f(\gamma)\overline{u(s(\gamma))}
=\alpha_{\partial^\times u}f(\gamma),
$$

and injectivity proves (2).

The map in {eq}`eq-dlc-twisted-circle-homeomorphism` is continuous from
compact-open convergence to point-norm convergence: first check this on a
section supported in one bisection, then use a finite bisection partition
and density. Conversely, finitely many norm-one sections on trivialising
bisections covering a given compact subset of $G$ recover uniform
convergence of the cocycles there. Thus the map is a homeomorphism onto its
image; when $G$ is effective, the twisted Cartan-fixing correspondence makes
it surjective (Corollary 2.1.17 and Proposition 2.1.19 of {cite}`Komura2026`). Part (2) identifies the covered inner
subgroups, proving (3). The induced iso-airomorphism preserves the complete
filtration of phantom subgroups and yields (4).
:::

These identifications immediately give their twist-uniform consequences at
the level of the covered pairs.

:::{prf:corollary} Twist independence of the pointwise covered pairs, Corollary 3.3 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-pointwise-covered-pair-twist-independence

Let $G$ be an
effective locally compact Polish étale groupoid with compact unit space,
let $\Omega_j\to G$ be twists, and put 

$$
A_j=C_{\mathrm{r}}^*(G;\Omega_j),\qquad D=C(G^{(0)})\qquad(j=1,2).
$$

For $c\in Z_{\mathrm{b}}^1(G;\mathbb{R})$ and $\sigma\in Z^1(G;\mathbb{T})$,
write $D_c^{(j)}$ and $\alpha_\sigma^{(j)}$ for fibrewise multiplication on
the Fell line bundle of $\Omega_j$. The assignments 

$$
\begin{aligned}
D_c^{(1)}&\longmapsto D_c^{(2)}, & \alpha_\sigma^{(1)}&\longmapsto\alpha_
\sigma^{(2)}
\end{aligned}
$$

induce, respectively, an iso-airomorphism of spaces with a Banach cover 

$$
\operatorname{out}(A_1|D)\longrightarrow\operatorname{out}(A_2|D)
$$

and an iso-airomorphism of groups with a Polish cover 

$$
\operatorname{Out}^{D}(A_1)\longrightarrow\operatorname{Out}^{D}(A_2).
$$

The first restricts to an iso-airomorphism of spaces with a separable Banach
cover 

$$
\operatorname{Ph}^{1}\operatorname{out}(A_1|D) \longrightarrow \operatorname{Ph}^{1}\operatorname{out}
(A_2|D).
$$

Consequently, the complete filtrations of phantom subgroups used to define the
relative derivation and pointwise relative automorphism lengths, including
their canonical stage and terminal topologies, agree stage by stage for all
twists over $G$. This assertion concerns the pointwise relative pairs; it
does not identify the setwise or absolute operator pairs across different
twists.
:::

:::{prf:proof}

For the real pair, compose the two identifications in {prf:ref}`prop-dlc-cohomological`(3) through the common covering pair 

$$
\bigl(Z_{\mathrm{b}}^1(G;\mathbb{R}),B_{\mathrm{b}}^1(G;\mathbb{R})\bigr).
$$

For the circle pair, do the same with {prf:ref}`prop-dlc-cohomological-circle`(3) and the common pair 

$$
\bigl(Z^1(G;\mathbb{T}),B^1(G;\mathbb{T})\bigr).
$$

The real identification is a Banach-space isomorphism carrying the inner range for 
$A_1$ onto the inner range for $A_2$, so it descends to the asserted
iso-airomorphism of spaces with a Banach cover. It also carries their norm
closures onto one another; these closures are separable because the inner
ranges are separable. It therefore restricts to the asserted residual
iso-airomorphism. The circle identification is an isomorphism of Polish
groups carrying $\operatorname{Inn}^{D}(A_1)$ onto $\operatorname{Inn}^{D}(A_2)$, so it
descends to the asserted iso-airomorphism of groups with a Polish cover.
Functoriality of the Solecki construction gives the stagewise and terminal
assertions.
:::

(sec-dlc-weyl-extensions)=
### Weyl extensions

Assume throughout this subsection that $G$ is effective. Let $\operatorname{Aut}
(\Sigma;G)$ be the group of $\mathbb{T}$-equivariant groupoid automorphisms
of $\Sigma$ which cover automorphisms of $G$. Twisted Weyl reconstruction
gives a homomorphism 

$$
\kappa_\Sigma:\operatorname{Aut}(A|D)\longrightarrow\operatorname{Aut}(G)_{[\Sigma]},
$$

where the codomain is the stabiliser of the twist class under pullback. We
give this stabiliser the quotient topology induced by $\kappa_\Sigma$. Write 

$$
u_\Sigma:\operatorname{Aut}(G)_{[\Sigma]}\longrightarrow \operatorname{Homeo}
(G^{(0)}),\qquad \Phi\longmapsto\Phi^{(0)}.
$$

:::{prf:proposition} Twisted Weyl extensions, Proposition 3.4 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-twisted-weyl-extensions

Let $[[G]]_\Sigma$ be the image of $
\operatorname{Inn}(A|D)$ under $\kappa_\Sigma$. Equivalently, it consists of the
conjugation automorphisms $\Phi_O$ induced by full compact open bisections $
O $ for which $L_\Sigma|_O$ admits a continuous unit-norm section. Then:

1. Inverse pullback, $f\mapsto f\circ\Phi^{-1}$ for
   $\Phi\in\operatorname{Aut}(\Sigma;G)$, identifies $\operatorname{Aut}(\Sigma;G)$
   with $\operatorname{Aut}(A|D)$ and its gauge subgroup with 
   
   $\operatorname{Aut}^{D}(A)\cong
   Z^1(G;\mathbb{T})$
   
   . The map $\kappa_\Sigma$ is open, continuous, and onto,
   its codomain is Polish, and $u_\Sigma$ is continuous and injective. Thus
   
   
   $$
   1\longrightarrow Z^1(G;\mathbb{T}) \longrightarrow\operatorname{Aut}(A|D) \overset{
   \kappa_\Sigma}{\longrightarrow}\operatorname{Aut}(G)_{[\Sigma]} \longrightarrow1
   $$ (eq-dlc-twisted-weyl-aut)
   
   
   is exact in Polish groups.
2. The group $[[G]]_\Sigma$ is countable and normal in 
   
   $\operatorname{Aut}
   (G)_{[\Sigma]}$
   
   , and its action on $H^1(G;\mathbb{T})$ is trivial. Moreover,
   
   
   $$
   1\longrightarrow B^1(G;\mathbb{T}) \longrightarrow\operatorname{Inn}(A|D)
   \longrightarrow [[G]]_\Sigma\longrightarrow1
   $$ (eq-dlc-twisted-weyl-inner)
   
   
   is exact.
3. Quotienting the preceding sequences gives
   
   
   $$
   1\longrightarrow H^1(G;\mathbb{T}) \longrightarrow\operatorname{Out}(A|D)
   \longrightarrow\operatorname{Aut}(G)_{[\Sigma]}/[[G]]_\Sigma \longrightarrow1.
   $$ (eq-dlc-twisted-weyl-outer)
4. Inclusion induces a canonical bijective airomorphism
   
   
   $$
   \frac{\operatorname{Ph}^{1}Z^1(G;\mathbb{T})}{B^1(G;\mathbb{T})} \cong \frac{\operatorname{Ph
   }^{1}\operatorname{Aut}(A|D)}{\operatorname{Inn}(A|D)}.
   $$ (eq-dlc-twisted-uniform-first-sheet)

No splitting is asserted for a general twist.
:::

:::{prf:proof}
Taylor's twisted Weyl reconstruction identifies $\operatorname{Aut}(A|D)$ with
$\operatorname{Aut}(\Sigma;G)$ (Theorem 5.10 of {cite}`Taylor2025`); see also
Theorem 2.1.16 of {cite}`Komura2026`. The surjection
$\kappa_\Sigma$ is given by
Theorem 2.1.15 and Corollary 2.1.17 of {cite}`Komura2026`.
Its closed gauge kernel is the group in {prf:ref}`prop-dlc-cohomological-circle`; hence the quotient is Polish and the map is
open. The composite $u_\Sigma\kappa_\Sigma$ is the restriction homomorphism $
\operatorname{Aut}(A|D)\to\operatorname{Aut}(D)$ under the standard identification $\operatorname{Aut
}(D)\cong\operatorname{Homeo}(G^{(0)})$. It follows that $u_\Sigma$ is continuous,
and effectiveness makes it injective.

Renault's normaliser–bisection correspondence shows that each unitary
normaliser has a unique supporting full compact open bisection on which it
is represented by a continuous unit-norm section of $L_\Sigma$ (
Proposition 4.8 and Corollary 5.6(ii) of {cite}`Renault2008`). If the
underlying groupoid automorphism of an inner automorphism is trivial, its
supporting bisection lies in the interior of the isotropy. Effectiveness
forces this bisection to be $G^{(0)}$, so the implementing unitary lies in $
D $. {prf:ref}`prop-dlc-cohomological-circle`(2) therefore identifies the
kernel in {eq}`eq-dlc-twisted-weyl-inner` with $B^1(G;\mathbb{T})$.

The full group $[[G]]$ is normal in $\operatorname{Aut}(G)$ because $
\Phi\Phi_O\Phi^{-1}=\Phi_{\Phi(O)}$. It is countable: relative to a
countable basis, every compact open bisection is a finite union of basis
elements. For $\sigma\in Z^1(G;\mathbb{T})$ and a full bisection $O$, the
cocycle identity gives 

$$
\sigma\circ\Phi_O^{-1}=\partial^\times(\overline b)\sigma, \qquad
b=\sigma\circ(r|_O)^{-1}.
$$

Thus $[[G]]$, and hence $[[G]]_\Sigma$, acts trivially on cohomology.
Normality of $[[G]]_\Sigma$ also follows as the image of $\operatorname{Inn}
(A|D)\trianglelefteq\operatorname{Aut}(A|D)$. This proves (2), and quotienting
proves (3).

Finally, automorphisms with different underlying groupoid components have
operator-norm distance two already on $D$. Within one component, the norm
comparison {eq}`eq-dlc-twisted-circle-uniform-norms` controls the difference
by the uniform distance between the gauge cocycles. A norm-Cauchy sequence
of inner automorphisms therefore has eventually constant groupoid component,
and after translation by a fixed inner lift it is a uniformly Cauchy
sequence of coboundary gauges. Consequently, for $K=\{\alpha_\sigma:\sigma\in
\operatorname{Ph}^{1}Z^1(G;\mathbb{T})\}$, 

$$
\operatorname{Ph}^{1}\operatorname{Aut}(A|D)=K\operatorname{Inn}(A|D),\qquad K\cap\operatorname{Inn}
(A|D)=\{\alpha_\sigma:\sigma\in B^1(G;\mathbb{T})\}.
$$

The second isomorphism theorem, using $K$ as a homomorphic lift, gives 
{eq}`eq-dlc-twisted-uniform-first-sheet`.
:::

:::{prf:corollary} Trivial-twist Weyl decomposition, Corollary 3.5 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-trivial-twist-weyl-decomposition

Suppose that the twist is
trivial, so that $A=C_{\mathrm{r}}^*(G)$. Let $Z^1(G;\mathbb{T})$ carry the
right action $\sigma\cdot\Phi=\sigma\circ\Phi$ of $\operatorname{Aut}(G)$, with
multiplication 

$$
(\Phi,\sigma)(\Theta,\tau) =(\Phi\circ\Theta,(\sigma\circ\Theta)\tau).
$$

Then:

1. The formula
   
   
   $$
   \Psi(\Phi,\sigma)f=(\sigma f)\circ\Phi^{-1} \qquad(f\in C_c(G))
   $$ (eq-dlc-weyl-decomposition-map)
   
   
   defines an isomorphism of topological groups
   
   
   $$
   \Psi:\operatorname{Aut}(G)\ltimes Z^1(G;\mathbb{T}) \longrightarrow\operatorname{Aut}(A|D),
   $$
   
   
   carrying $\{\mathrm{id}\}\times Z^1(G;\mathbb{T})$ onto $\operatorname{Aut}^{D}(A)$.
2. Every $u\in U(A|D)$ has a unique expression $u=b\chi_O$, where 
   
   $b\in
   U(D)$
   
    and $O$ is a full compact open bisection. Furthermore,
   
   
   $$
   \Psi(\Phi_O,1)=\operatorname{Ad}(\chi_O)
   $$
   
   
   and
   
   
   $$
   \Psi^{-1}(\operatorname{Inn}(A|D))=[[G]]\ltimes B^1(G;\mathbb{T}).
   $$ (eq-dlc-weyl-inner-pair)
3. The group $[[G]]$ is countable and normal in $\operatorname{Aut}(G)$ and acts
   trivially on $H^1(G;\mathbb{T})$. There is a split exact sequence of groups
   with a Polish cover, whose structural maps are airomorphisms,
   
   
   $$
   1\longrightarrow H^1(G;\mathbb{T}) \longrightarrow\operatorname{Out}(A|D)
   \longrightarrow\operatorname{Aut}(G)/[[G]]\longrightarrow1.
   $$ (eq-dlc-weyl-outer-split-sequence)
   
   
   In particular,
   
   
   $$
   \operatorname{Out}(A|D)\simeq \bigl(\operatorname{Aut}(G)/[[G]]\bigr)\ltimes H^1(G;\mathbb{T}
   )
   $$
   
   
   as groups with a Polish cover.
:::

:::{prf:proof}

The algebraic decomposition is the untwisted form of Weyl reconstruction 
(Theorem 1.5.7 of {cite}`Komura2025`). Its topology can be checked
directly. Suppose that $(\Phi_n,\sigma_n)$ converges compact-open,
including the inverse groupoid maps. For a bisection-supported function,
the transformed functions have supports in the union of two bisections
when compared with their limit, and
$\|h\|_{\mathrm r}\leq\|h\|_I\leq2\|h\|_\infty$ on that union.
Compact-open convergence gives a common compact support and uniform
convergence there, hence norm convergence. A finite bisection partition
and density give point-norm convergence on $A$.
Conversely, suppose that the induced automorphisms converge point-norm.
The same holds for their inverses. Fix a compact subset $K\subseteq G$.
Choose finitely many bisection-supported functions equal to one on a
compact cover of $K$, with supports in arbitrarily small neighbourhoods
of those pieces. Their images under the limiting automorphism have
supports in the corresponding images under $\Phi$. Since
$\|h\|_\infty\leq\|h\|_{\mathrm r}$, point-norm convergence forces
$\Phi_n(\gamma)$ into these image neighbourhoods, uniformly for
$\gamma\in K$: the modulus of the transformed test function at
$\Phi_n(\gamma)$ is one. Refining the neighbourhoods proves uniform
convergence of $\Phi_n$ on $K$. Applying the argument to the inverse
automorphisms proves compact-open convergence of $\Phi_n^{-1}$.
The same test functions, now evaluated at $\Phi_n(\gamma)$, recover
uniform convergence of the cocycles on $K$. Thus $\Psi$ is a topological
isomorphism.

In the trivial line bundle the normaliser section supported on $O$ has the
unique form $b\chi_O$. Direct convolution gives 

$$
\chi_O*f*\chi_{O^{-1}}=f\circ\Phi_O^{-1},
$$

and {prf:ref}`prop-dlc-cohomological-circle`(2) gives 
{eq}`eq-dlc-weyl-inner-pair`. Give $[[G]]$ the quotient topology induced by $
U(A|D)\to[{{[G]}}]$. It is a countable Polish group and hence discrete, so
the intrinsic topology of the inner pair in {eq}`eq-dlc-weyl-inner-pair` is 

$$
[[G]]_{\mathrm{discrete}}\ltimes B^1(G;\mathbb{T})_{\mathrm{intrinsic}}.
$$

The countability, normality, and trivial cohomological action were proved in
{prf:ref}`prop-dlc-twisted-weyl-extensions`. Quotienting the covered-pair
identity and using the splitting $\Phi\mapsto(\Phi,1)$ proves the final
claims.
:::

(sec-dlc-twisted-weyl-sheets-and-cartan-transfer)=
### Twisted Weyl sheets and Cartan transfer

We next make precise how the sheets indexed by the liftable topological full
group affect the setwise relative automorphism length. For a trivial twist
these are the sheets of the topological full group. This is needed because
the circle-valued cohomological length, equivalently the pointwise relative
automorphism length, is not formally the same invariant as the phantom
length of $\operatorname{Out}(A|D)$.

:::{prf:lemma} Countable extension sheets, Lemma 3.6 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-countable-discrete-sheets

Let $Z\triangleleft P$ be an abelian
closed normal subgroup of a Polish group $P$, let $N\triangleleft P$ be
Polish, and put $B=N\cap Z$. Assume that $N/B$ is countable.
Then, for every $1\leq\gamma<\omega_1$,

$$
s_\gamma^N(P)=N s_\gamma^B(Z).
$$ (eq-dlc-countable-extension-sheets)

The right-hand side is the disjoint union, indexed by the group $N/B$ with
its discrete intrinsic quotient topology, of the sheets $n s_\gamma^B(Z)$;
its canonical Polish topology is the topological sum of the canonical
topology on those sheets. This does not assert that $N/B$, viewed as a
subgroup of the Polish quotient group $P/Z$, is discrete in the subspace
topology.

In particular, if $P=H\ltimes Z$ and $N=C\ltimes B$ for a countable $
C\triangleleft H$, then 

$$
s_\gamma^N(P)=C\ltimes s_\gamma^B(Z)
$$

with its usual discrete-sheet semidirect-product topology.
:::

:::{prf:proof}

The subgroup $B$ is closed in the intrinsic Polish topology of $N$, because $
Z$ is closed in $P$. Hence $N/B$ is a countable Polish group and is
discrete. In particular, $B$ is open in $N$, and the intrinsic identity
neighbourhoods contained in $B$ form a cofinal family. The induced topology
makes $B$ Polish in $Z$. Conjugation by an element of $N$ restricts to an
intrinsic homeomorphism of $B$, because a Borel automorphism of a Polish
group is continuous. Normality of $N$ and $Z$ gives $[n,z]\in B$
for $n\in N$ and $z\in Z$, so conjugation by $N$ acts trivially on $Z/B$.

Let $U$ range over intrinsic identity neighbourhoods in $B$. Since $Z$ is
closed in $P$, one has $\overline U^{\,P}=\overline U^{\,Z}$. The two-sided
first-Solecki formula (Lemma 2.3 of {cite}`Solecki1999`), in the notation of
Section 4 of {cite}`LupiniJEMS2026`, shows that every element of
$s_1^N(P)$ lies in $NZ$. Write such an element as $nz$, with $n\in N$ and $z\in Z$. Its two
membership conditions are, for every $U$, 

$$
z\in B\overline U^{\,Z}, \qquad z\in\bigl(n^{-1}\overline U^{\,Z}n\bigr)B.
$$

Conjugation by $n$ is an automorphism of the pair $(Z,B)$ and is the
identity modulo $B$. Shrinking simultaneously inside $U$ and $n^{-1}Un$
therefore makes these conditions equivalent to $z\in s_1^B(Z)$. This proves 
{eq}`eq-dlc-countable-extension-sheets` for $\gamma=1$.

The sheets indexed by $N/B$ are disjoint, and translation identifies each
with $s_1^B(Z)$. Choose representatives $n_c\in N$ for $c\in N/B$. Relative
to these representatives, multiplication and inversion between sheets are
compositions of multiplication and inversion in $s_1^B(Z)$, translations by
the fixed factors $n_cn_dn_{cd}^{-1}\in B$, and conjugations by the $n_c$.
Each such conjugation is a canonical homeomorphism of $s_1^B(Z)$ because it
is an automorphism of the covered pair $(Z,B)$. Since $N/B$ is discrete, the
topological sum is therefore a Polish group topology. It contains $N$
densely and embeds continuously in $P$; uniqueness of a Polish group
topology with a given Borel structure (p. 339 of {cite}`Solecki1999`)
identifies it with the canonical first-stage topology. At
a successor stage repeat this argument inside the preceding canonical
Solecki subgroup; functoriality under automorphisms of $(Z,B)$ ensures that the
conjugations remain canonical homeomorphisms. At a limit stage, both the
subgroup and its projective-limit topology are obtained by intersection,
which commutes with the fixed discrete family of sheets. Transfinite
induction proves the assertion. The final semidirect-product formula is
immediate.
:::

:::{prf:proposition} Twisted and split sheetwise filtrations of phantom subgroups, Proposition 3.7 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-effective-sheetwise-solecki-tower

Let $\Sigma\to G$ be a twist
over an effective locally compact Polish étale groupoid with compact
unit space, and put 

$$
A=C_{\mathrm{r}}^*(G;\Sigma),\qquad D=C(G^{(0)}),\qquad \tau=\ell^1(G;
\mathbb{T}),\qquad p=\ell_{\mathrm{Aut}}(A|D).
$$

Set 

$$
\mathcal{P}=\operatorname{Aut}(A|D),\quad \mathcal{N}=\operatorname{Inn}(A|D),\quad \mathcal{
Z}=\operatorname{Aut}^{D}(A),\quad \mathcal{B}=\operatorname{Inn}^{D}(A).
$$

For every countable ordinal $\gamma\geq1$, 

$$
s_\gamma^{\mathcal{N}}(\mathcal{P}) =\mathcal{N}\,s_\gamma^{\mathcal{B}}(
\mathcal{Z}),
$$ (eq-dlc-twisted-sheetwise-solecki-tower)

where $\mathcal{Z}$ is identified with $Z^1(G;\mathbb{T})$ by {prf:ref}`prop-dlc-cohomological-circle`. The canonical topology is the topological
sum of the sheets indexed by the discrete countable group $[[G]]_\Sigma$.
Moreover,

$$
p\in
\begin{cases}
\{0,\tfrac12\}, & \tau=0, \\
\{\tau\}, & \tau>0.
\end{cases}
$$ (eq-dlc-twisted-setwise-pointwise-lengths)

At the zero endpoint one also has the one-way implication 

$$
\tau=0\text{ and }[[G]]_\Sigma\text{ is closed in } \operatorname{Aut}(G)_{[\Sigma]}
\text{ for its quotient Polish topology} \quad\Longrightarrow\quad p=0.
$$ (eq-dlc-twisted-closed-liftable-implies-zero)

Consequently, if $\tau=0$ and $p=\tfrac12$, then $[[G]]_\Sigma$ is not
closed in $\operatorname{Aut}(G)_{[\Sigma]}$ for this topology. No converse is
asserted for a general twist.

There is nevertheless an exact intrinsic criterion at the zero endpoint. If $
\tau=0$, put 

$$
\mathcal{Q}_\Sigma=\mathcal{P}/\mathcal{B}, \qquad \mathcal{C}_\Sigma=
\mathcal{N}/\mathcal{B}\leq\mathcal{Q}_\Sigma.
$$

Then $\mathcal{Q}_\Sigma$ is Polish, $\mathcal{C}_\Sigma\cong[[G]]_\Sigma$
algebraically, and 

$$
p=0\ \Longleftrightarrow\ \mathcal{C}_\Sigma\text{ is closed in } \mathcal{Q}
_\Sigma, \qquad p=\tfrac12\ \Longleftrightarrow\ \mathcal{C}_\Sigma\text{ is
not closed in } \mathcal{Q}_\Sigma.
$$ (eq-dlc-twisted-zero-intrinsic-closedness-criterion)

If, in addition, $H^1(G;\mathbb{T})$ is compact, then the downstairs
criterion is also exact: 

$$
p=0\quad\Longleftrightarrow\quad [[G]]_\Sigma\text{ is closed in }\operatorname{Aut}
(G)_{[\Sigma]}.
$$ (eq-dlc-twisted-zero-compact-cohomology-closedness-criterion)

If $\Sigma$ is the trivial twist, put 

$$
H=\operatorname{Aut}(G),\qquad C=[[G]],\qquad Z=Z^1(G;\mathbb{T}),\qquad B=B^1(G;
\mathbb{T}),
$$

and $P=H\ltimes Z$, $N=C\ltimes B$. Then, for every countable ordinal $
\gamma\geq1$, 

$$
s_{\gamma}^{N}(P)=C\ltimes s_{\gamma}^{B}(Z),
$$ (eq-dlc-effective-sheetwise-solecki-tower)

and the canonical topology on the right is the semidirect-product topology
with $C$ discrete and the canonical topology on $s_{\gamma}^{B}(Z)$. In this
case the zero-endpoint alternative is decided by closedness of the full
group: 

$$
p=
\begin{cases}
\tau, & \tau>0, \\
0, & \tau=0\text{ and }[[G]]\text{ is closed in }\operatorname{Aut}(G), \\
\tfrac12, & \tau=0\text{ and }[[G]]\text{ is not closed in } \operatorname{Aut}(G).
\end{cases}
$$ (eq-dlc-effective-setwise-pointwise-exact-length)
:::

:::{prf:proof}
By {prf:ref}`prop-dlc-twisted-weyl-extensions`, $\mathcal{Z}$ is an
abelian closed normal subgroup of $\mathcal{P}$, $\mathcal{B}=\mathcal{N}\cap
\mathcal{Z}$, and 

$$
\mathcal{N}/\mathcal{B}\cong[{{[G]}}]_\Sigma
$$

is countable. Conjugation by $\mathcal{N}$ acts trivially on $\mathcal{Z}/
\mathcal{B}\cong H^1(G;\mathbb{T})$. {prf:ref}`lem-dlc-countable-discrete-sheets` therefore gives 
{eq}`eq-dlc-twisted-sheetwise-solecki-tower`, including its canonical topology.

The length alternatives follow directly from the Cartan comparison package.
If $\tau=0$, {prf:ref}`thm-dlc-relative-first-dichotomy` gives $p\leq\tfrac12$
. If $\tau=\tfrac12$, the inequalities $\tau\leq p\leq\tfrac12$ give $
p=\tfrac12$. {prf:ref}`thm-dlc-cartan-refined-half-exclusion` excludes $
\tau=\tfrac12+\varepsilon$, and the case $\tau\geq1$ is Theorem 5.26(3) of {cite}`LupiniNormalizer2026`.

Suppose that $\tau=0$ and that $[[G]]_\Sigma$ is closed in $\operatorname{Aut}
(G)_{[\Sigma]}$ for the quotient topology fixed above. This stabiliser is
Polish by {prf:ref}`prop-dlc-twisted-weyl-extensions`(1). Since $
[[G]]_\Sigma$ is countable, it is a discrete subgroup. Moreover, $\mathcal{B}
$ is closed in $\mathcal{Z}$, hence in $\mathcal{P}$. If a sequence in $
\mathcal{N}$ converges in $\mathcal{P}$, its images in $[[G]]_\Sigma$ are
eventually constant. After translation by one fixed term, its tail lies in $
\mathcal{B}$, so its limit lies in $\mathcal{N}$. Thus $\mathcal{N}$ is
closed in $\mathcal{P}$, which proves 
{eq}`eq-dlc-twisted-closed-liftable-implies-zero`.

Still assuming $\tau=0$, the subgroup $\mathcal{B}$ is closed and normal in $
\mathcal{P}$. Hence the quotient map $\mathcal{P}\to\mathcal{Q}_\Sigma$ is
open and $\mathcal{N}$ is the inverse image of $\mathcal{C}_\Sigma$. Thus $
\mathcal{N}$ is closed in $\mathcal{P}$ if and only if $\mathcal{C}_\Sigma$
is closed in $\mathcal{Q}_\Sigma$. Together with $p\in\{0,\tfrac12\}$, this
proves {eq}`eq-dlc-twisted-zero-intrinsic-closedness-criterion`.

The Weyl extension induces a continuous surjective homomorphism 

$$
\mathcal{Q}_\Sigma\longrightarrow\operatorname{Aut}(G)_{[\Sigma]}
$$

with kernel $\mathcal{Z}/\mathcal{B}\cong H^1(G;\mathbb{T})$ and maps $
\mathcal{C}_\Sigma$ bijectively onto $[[G]]_\Sigma$. If the kernel is
compact, this homomorphism is closed. Hence closedness of $\mathcal{C}
_\Sigma $ implies closedness of $[[G]]_\Sigma$; the converse is 
{eq}`eq-dlc-twisted-closed-liftable-implies-zero`. This proves 
{eq}`eq-dlc-twisted-zero-compact-cohomology-closedness-criterion`.

Suppose now that $\Sigma$ is trivial. Then {prf:ref}`cor-dlc-trivial-twist-weyl-decomposition` identifies the covered pair 

$$
(\operatorname{Aut}(A|D),\operatorname{Inn}(A|D))
$$

with $(P,N)$ and, by the intrinsic-topology computation in its proof, equips 
$N$ with $C_{\mathrm{discrete}}\ltimes B_{\mathrm{intrinsic}}$. Part (3) of
that corollary says that the action of $C$ on $Z$ is trivial modulo $B$. All
the hypotheses of {prf:ref}`lem-dlc-countable-discrete-sheets` are therefore
satisfied, and that lemma gives {eq}`eq-dlc-effective-sheetwise-solecki-tower`
, including the assertion about the canonical topology.

For $\tau>0$, the identity $p=\tau$ was already proved for every twist
in {eq}`eq-dlc-twisted-setwise-pointwise-lengths`.

If $\tau=0$, then $B$ is closed in $Z$. If $C$ is closed in $H$, then $
N=C\ltimes B$ is closed in $P$. Conversely, if $N$ is closed, then its
intersection with the closed copy $H\times\{1\}$ shows that $C\times\{1\}$,
and hence $C$, is closed. When $C$ is not closed, $N$ is therefore a
nonclosed countable union of closed $B$-sheets; it is $\mathbf{\Sigma}^0_2$
but not closed and so has exact length $\tfrac12$. This proves 
{eq}`eq-dlc-effective-setwise-pointwise-exact-length`.
:::

(sec-dlc-operator-consequences-of-the-cohomological-comparisons)=
### Operator consequences of the cohomological comparisons

:::{prf:corollary} Twist-uniform operator closed-range criteria, Corollary 3.8 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-twist-uniform-operator-closed-range

Let $G$ be an effective
locally compact Polish étale groupoid with compact unit space. For every
twist $\Omega\to G$, put 

$$
A_\Omega=C_{\mathrm{r}}^*(G;\Omega),\qquad D=C(G^{(0)}).
$$

The following conditions are equivalent:

1. $\ell_{\mathrm{b}}^1(G;\mathbb{R})\leq1$;
2. $\ell^1(G;\mathbb{T})\leq1$;
3. $\ell_{\mathrm{Aut}}^{D}(A_\Omega)\leq1$ for some twist $\Omega$;
4. $\ell_{\mathrm{Aut}}^{D}(A_\Omega)\leq1$ for every twist $\Omega$.

Likewise, the following are equivalent:

- (a) $\ell_{\mathrm{Aut}}^{D}(A_\Omega)=0$ for some twist $\Omega$;
- (b) $\ell_{\mathrm{Aut}}^{D}(A_\Omega)=0$ for every twist $\Omega$;
- (c) $\ell^1(G;\mathbb{R})=0$;
- (d) there are a compact set $K\subseteq G$ and $C>0$ such that
  
  
  $$
  \inf_{a\in C(G^{(0)},\mathbb{R})^G}\|f-a\|_\infty \leq C\sup_{\gamma\in
  K}|f(r(\gamma))-f(s(\gamma))|
  $$
  
  
  for every $f\in C(G^{(0)},\mathbb{R})$;
- (e) $\ell^1(G;\mathbb{T})=0$.

Under conditions (a)–(e),

$$
\operatorname{out}(A_\Omega|D)=0 \qquad\text{for every twist }\Omega\to G.
$$
:::

:::{prf:proof}

{prf:ref}`prop-dlc-cohomological-circle`(4) gives 

$$
\ell_{\mathrm{Aut}}^{D}(A_\Omega)=\ell^1(G;\mathbb{T})
$$

for every twist $\Omega$. Thus conditions (2)–(4) are
equivalent, and Theorem 3.22 of {cite}`LupiniGroupoidLength2026` identifies them with
condition (1).

The same dictionary identifies conditions (a) and (b) with
$\ell^1(G;\mathbb{T})=0$. Theorem 3.6 and Proposition 3.23 of {cite}`LupiniGroupoidLength2026` give the remaining
equivalences and also give $H_{\mathrm{b}}^1(G;\mathbb{R})=0$. {prf:ref}`prop-dlc-cohomological`(3) then yields $\operatorname{out}(A_\Omega|D)=0$ for every
twist.
:::

:::{prf:proposition} Outer bounded cocycles and diagonal APE, Proposition 3.9 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-uniformly-outer-cohomological-lower-bounds

Let $G$ be an
effective locally compact Polish étale groupoid with compact unit space $
X$. If 

$$
Z_{\mathrm{b}}^1(G;\mathbb{R})\neq B^1(G;\mathbb{R}),
$$ (eq-dlc-uniformly-outer-bounded-cocycle)

then, for every twist $\Omega\to G$, the pair $(C_{\mathrm{r}
}^*(G;\Omega),C(X))$ has the diagonal APE property, and 

$$
E_0^{\mathbb{N}}\leq_{\mathrm{B}} E_{B^1(G;\mathbb{R})}^{Z^1(G;\mathbb{R}
)},\qquad E_0^{\mathbb{N}}\leq_{\mathrm{B}} E_{B^1(G;\mathbb{T})}^{Z^1(G;
\mathbb{T})}.
$$ (eq-dlc-uniformly-outer-cohomological-reductions)

In particular, both $\ell^1(G;\mathbb{R})$ and $\ell^1(G;\mathbb{T})$ are at
least one. More generally, the reductions and lower bounds hold whenever one
associated Cartan pair has diagonal APE. No exactness or residual
topological principality is required.
:::

:::{prf:proof}

{prf:ref}`prop-dlc-cohomological` identifies 
{eq}`eq-dlc-uniformly-outer-bounded-cocycle` with 

$$
\operatorname{out}(A_\Omega|C(X))\neq0, \qquad A_\Omega=C_{\mathrm{r}}^*(G;\Omega).
$$

The bounded-cocycle arguments in Proposition 6.13 of {cite}`LupiniNormalizer2026` give the diagonal APE property for every
$\Omega$; they require
nonzero relative
outer derivations, and no exactness or residual topological principality. For
any Cartan pair with diagonal APE, Proposition 6.9 of {cite}`LupiniNormalizer2026` supplies the pointwise inner-automorphism
reduction and a relative inner-derivation reduction on a fixed norm-bounded
ball. {prf:ref}`prop-dlc-cohomological-circle` transports the former to
circle cocycles.

For the latter, on every supremum-norm bounded subset of $Z_{\mathrm{b}}^1(G;
\mathbb{R})$, the map $c\mapsto D_c$ of {prf:ref}`prop-dlc-cohomological`
is a homeomorphism for compact-open convergence of cocycles and pointwise
convergence of derivations. Indeed, compact-open convergence gives
convergence on each compactly supported bisection section, and the common
norm bound extends it to every element of $A_\Omega$. Conversely, cover a
compact subset of $G$ by finitely many twist-trivialising bisections and
test on sections bounded below on a compact refinement. Pointwise
convergence on these sections controls the supremum of the cocycle
difference on that compact set. The dictionary also identifies real
coboundary differences with relative inner-derivation differences. This
proves the real reduction in 
{eq}`eq-dlc-uniformly-outer-cohomological-reductions`.

The relation $E_0^{\mathbb{N}}$ is the coset relation of the Polishable
subgroup

$$
 P_3=\{x\in 2^{\mathbb{N}\times\mathbb{N}}:
       \forall m\,\forall^{\infty}n\ x(m,n)=0\}
$$

of the product group $2^{\mathbb{N}\times\mathbb{N}}$, with addition
modulo two. Indeed, $P_3$ has the finer Polish group topology of the
product of the countable discrete groups of finitely supported rows.
It is $\mathbf{\Pi}^0_3$-complete
(Section 23.A, p. 179 of {cite}`Kechris1995`), hence is not
$\mathbf{\Sigma}^0_3$. Therefore $E_0^{\mathbb{N}}$ is not potentially
$\mathbf{\Sigma}^0_3$ by
Amended Theorem 3.3(3) of {cite}`LupiniCorrigendum2026`.
On the other hand, the coset relation of a $\mathbf{\Sigma}^0_3$ subgroup
is itself $\mathbf{\Sigma}^0_3$, by continuity of $(x,y)\mapsto x^{-1}y$.
Thus neither coboundary group is $\mathbf{\Sigma}^0_3$ in its cocycle group. The first-level classification gives the
claimed lower bounds.
:::

The cohomology companion already gives the following cohomological
endpoints for every compact-unit groupoid whose source map is open, without
effectiveness or étaleness: these are the groupoid-level assertions of
Theorem 3.42 and Corollary 4.6 of {cite}`LupiniGroupoidLength2026`.
For effective étale groupoids the Cartan dictionary also identifies
the corresponding relative operator conditions.

:::{prf:theorem} The effective low endpoint, Theorem 3.10 of {cite}`LupiniCartanLength2026`
:label: thm-dlc-effective-low-endpoint

Let $G$ be an effective locally compact
Polish étale groupoid with compact unit space, and put 

$$
\rho=\ell_{\mathrm{b}}^{1}(G;\mathbb{R}),\qquad \tau=\ell^{1}(G;\mathbb{T}
),\qquad D=C(G^{(0)}).
$$

Then 

$$
\rho=0\quad\Longleftrightarrow\quad\tau\leq\tfrac12.
$$ (eq-dlc-effective-zero-half-equivalence)

For every twist $\Omega\to G$, put 

$$
A_\Omega=C_{\mathrm{r}}^*(G;\Omega).
$$

For a fixed twist $\Omega$, the following four conditions are equivalent: 

$$
\begin{gathered} \operatorname{out}(A_\Omega|D)=0,\qquad
\ell_{\mathrm{aut}}(A_\Omega|D)=0,\\
\ell_{\mathrm{Aut}}^{D}(A_\Omega)\leq\tfrac12,\qquad
\ell_{\mathrm{Aut}}(A_\Omega|D)\leq\tfrac12. \end{gathered}
$$ (eq-dlc-effective-relative-first-dichotomy-family)

For each of these four conditions, validity for some twist is equivalent to
validity for every twist, and the common condition is equivalent to the two
conditions in {eq}`eq-dlc-effective-zero-half-equivalence`. Moreover, 

$$
\tau\neq\tfrac12+\varepsilon,\qquad \ell_{\mathrm{Aut}}(A_\Omega|D)\neq
\tfrac12+\varepsilon \quad\text{for every twist }\Omega,
$$ (eq-dlc-effective-refined-half-exclusion)

and the first level is rigid: 

$$
\rho=1\quad\Longleftrightarrow\quad\tau=1 \quad\Longrightarrow\quad\ell^1(G;
\mathbb{R})=1.
$$ (eq-dlc-effective-first-level-real-rigidity)

Consequently a bounded-real–circle pair with at least one coordinate
below $1$ is one of 

$$
(0,0),\qquad(0,\tfrac12).
$$ (eq-dlc-value-effective-low-candidates)
:::

:::{prf:proof}
Fix an arbitrary twist $\Omega\to G$. {prf:ref}`prop-dlc-cohomological`
and {prf:ref}`prop-dlc-cohomological-circle` identify $\rho$ with $\ell_{\mathrm{aut}
}(A_\Omega|D)$ and $\tau$ with $\ell_{\mathrm{Aut}}^{D}(A_\Omega) $. Hence
{prf:ref}`thm-dlc-relative-first-dichotomy` gives 
{eq}`eq-dlc-effective-relative-first-dichotomy-family`. Since $\rho$ and $\tau$
depend only on $G$, each displayed condition holds for one twist if and only
if it holds for every twist, and all are equivalent to 
{eq}`eq-dlc-effective-zero-half-equivalence`. {prf:ref}`thm-dlc-cartan-refined-half-exclusion` gives 
{eq}`eq-dlc-effective-refined-half-exclusion`.

Suppose that $\rho=1$. The shifted normalisation says that the relative
inner derivations form a proper norm-closed subspace of the relative
derivations. The dictionary therefore gives 
{eq}`eq-dlc-uniformly-outer-bounded-cocycle`, and {prf:ref}`prop-dlc-uniformly-outer-cohomological-lower-bounds` gives $\ell^1(G;\mathbb{R}
),\tau\geq1$. The comparisons among the bounded-real, ordinary real, and circle-valued lengths (
Theorem 4.3 of {cite}`LupiniGroupoidLength2026`), whose exceptional pairs are excluded because the source map of an étale groupoid is open, bound both lengths by $
1$, so they equal $1$. Conversely, if $\tau=1$, the unconditional forward
comparison {eq}`eq-dlc-cartan-unconditional-forward-comparison` gives $
\rho\leq1$, while {eq}`eq-dlc-effective-zero-half-equivalence` excludes $
\rho=0 $. Every nonzero shifted bounded-real length is at least one, so $
\rho=1$. The zero/half equivalence and the initial-fractional exclusion now give 
{eq}`eq-dlc-value-effective-low-candidates`.
:::

:::{prf:corollary} Both low pairs occur, Theorem 3.10 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-effective-low-pairs

Let $G$, $\rho$ and $\tau$ be as in {prf:ref}`thm-dlc-effective-low-endpoint`. If $G$ is
finite and principal, then $(\rho,\tau)=(0,0)$; if $G$ is minimal and its
unit space is infinite, then $(\rho,\tau)=(0,\tfrac12)$. Thus both pairs in
{eq}`eq-dlc-value-effective-low-candidates` occur.
:::

:::{prf:proof}
A finite principal groupoid
realises $(0,0)$, and an infinite minimal effective groupoid realises
$(0,\tfrac12)$ by the cohomological part of
{prf:ref}`cor-dlc-five-minimal-endpoints`. That argument uses Renault's
bounded-cocycle theorem and the coefficient comparison, independently of
{prf:ref}`thm-dlc-effective-low-endpoint`.
:::

(sec-dlc-five-length-comparison)=
## The dynamical-length comparison theorem

(sec-dlc-universal-comparison-and-recovery-formulas)=
### Universal comparison and recovery formulas

We now assemble the preceding comparison results. Besides giving the
high-length conclusion in its sharp form, the theorem gives the exact
first-level spectrum. At circle length one all five coordinates equal one.
Below that level, the bounded-real and circle-valued lengths differ only
when the circle length is one half, and the countable liftable-bisection
sheets can contribute a half-step even when circle-valued cohomology has
length zero.

The notation $\ell(A,D)$ for the dynamical length was fixed in 
{eq}`eq-dlc-dynamical-length-definition`. We say that $(A,D)$ has *zero
dynamical length* when $\ell(A,D)=(0,0,0,0,0)$, and has the *basic-half dynamical length* when 

$$
\ell(A,D)=(0,\tfrac12,0,\tfrac12,\tfrac12).
$$

:::{prf:theorem} Complete dynamical-length comparison, Theorem 4.1 of {cite}`LupiniCartanLength2026`
:label: thm-dlc-five-length-comparison

Let $\Sigma\to G$ be a twist over an
effective locally compact Polish étale groupoid with compact unit space,
and put 

$$
A=C_{\mathrm{r}}^*(G;\Sigma),\qquad D=C(G^{(0)}).
$$

Then the following assertions hold.

1. The cohomological–operator-algebraic dictionary is
   
   
   $$
   \ell_{\mathrm{b}}^{1}(G;\mathbb{R})=\ell_{\mathrm{aut}}(A|D),\qquad
   \ell^{1}(G;\mathbb{T})=\ell_{\mathrm{Aut}}^{D}(A).
   $$ (eq-dlc-five-length-dictionary)
   
   
   Moreover,
   
   
   $$
   \ell_{\mathrm{b}}^{1}(G;\mathbb{R})\geq1 \quad\Longleftrightarrow\quad
   \ell^{1}(G;\mathbb{R})\geq1, \qquad \ell_{\mathrm{b}}^{1}(G;\mathbb{R})\geq1
   \quad\Longrightarrow\quad \ell^{1}(G;\mathbb{R})=\ell_{\mathrm{b}}^{1}(G;
   \mathbb{R}),
   $$ (eq-dlc-five-length-bounded-unbounded)
   
   
   while
   
   
   $$
   \ell_{\mathrm{b}}^{1}(G;\mathbb{R})=0 \quad\Longrightarrow\quad \ell^{1}(G;
   \mathbb{R})=\ell^{1}(G;\mathbb{T})\in\{0,\tfrac12\}.
   $$ (eq-dlc-five-length-zero-bounded-real)
   
   
   The zero endpoint is exact:
   
   
   $$
   \ell^{1}(G;\mathbb{R})=0 \quad\Longleftrightarrow\quad \ell^{1}(G;\mathbb{T}
   )=0 \quad\Longleftrightarrow\quad \ell_{\mathrm{b}}^{1}(G;\mathbb{R}
   )=\ell^{1}(G;\mathbb{T})=0.
   $$ (eq-dlc-five-length-zero-endpoint)
   
   
   Finally,
   
   
   $$
   \ell_{\mathrm{Ph}}\bigl(\operatorname{Out}(A\ddagger D)\bigr) =\ell^{1}(G;\mathbb{T}
   ).
   $$ (eq-dlc-five-length-intermediate-relative)
2. Independently of the size of the lengths,
   
   
   $$
   \ell^{1}(G;\mathbb{T})\leq\ell_{\mathrm{Aut}}(A|D) \leq\ell_{\mathrm{Aut}
   }(A),
   $$ (eq-dlc-five-length-automorphism-chain)
   
   
   and exactly one of the following alternatives holds:
   
   
   $$
   \ell_{\mathrm{aut}}(A)=\ell_{\mathrm{b}}^{1}(G;\mathbb{R}), \qquad\text{or}
   \qquad \bigl(\ell_{\mathrm{b}}^{1}(G;\mathbb{R}),\ell_{\mathrm{aut}}(A)
   \bigr) =(0,1).
   $$ (eq-dlc-five-length-derivation-alternative)
   
   
   Furthermore, either $\ell_{\mathrm{Aut}}(A)=\ell_{\mathrm{aut}}(A)$, or
   
   
   $$
   \ell_{\mathrm{aut}}(A)=0,\qquad \ell_{\mathrm{Aut}}(A)=\tfrac12;
   $$ (eq-dlc-five-length-absolute-comparison)
   
   
   that is, $(0,\tfrac12)$ is the only unequal pair.
   Consequently, at least one of
   
   
   $$
   \ell_{\mathrm{b}}^{1}(G;\mathbb{R})=\ell_{\mathrm{aut}}(A), \qquad \ell_{
   \mathrm{aut}}(A)=\ell_{\mathrm{Aut}}(A)
   $$
   
   
   always holds. The five entries of the dynamical length $\ell(A,D)$
   cross the first level simultaneously:
   
   
   $$
   \ell_{\mathrm{b}}^{1}(G;\mathbb{R})>1 \quad\Longleftrightarrow\quad
   \ell^{1}(G;\mathbb{T}
   )>1 \\
   \Longleftrightarrow\quad \ell_{\mathrm{aut}}(A)>1
   \quad\Longleftrightarrow\quad \ell_{\mathrm{Aut}}(A|D)>1
   \quad\Longleftrightarrow\quad \ell_{\mathrm{Aut}}(A)>1.
   $$ (eq-dlc-five-length-common-high-threshold)
3. At or below the first level, the following are the exhaustive forced
   alternatives for the dynamical length:
   
   
   $$
   \begin{array}{c|l}
   \ell^{1}(G;\mathbb{T}) & \ell(A,D) \\ \hline
   0 & (0,0,0,0,0),\quad (0,0,1,0,1),\quad (0,0,1,\tfrac12,1) \\ \hline
   \tfrac12 & (0,\tfrac12,0,\tfrac12,\tfrac12),\quad (0,\tfrac12,1,\tfrac12,1) \\ \hline
   1 & (1,1,1,1,1) \\ \hline
   \end{array}
   $$ (eq-dlc-five-length-complete-low-table)
   
   
   In particular, the
   first two rows give the five possible values with 
   
   $\ell^{1}(G;\mathbb{T}
   )\leq\tfrac12$
   
   .
4. If $\ell^{1}(G;\mathbb{T})\geq1$, then
   
   
   $$
   \ell_{\mathrm{b}}^{1}(G;\mathbb{R})
   =\ell^{1}(G;\mathbb{T})=\ell_{\mathrm{aut}}(A)
   =\ell_{\mathrm{Aut}}(A|D)=\ell_{\mathrm{Aut}}(A).
   $$ (eq-dlc-five-length-high-chain)
   
   
   Thus, writing $L=\ell^{1}(G;\mathbb{T})$, one has
   
   
   $$
   \ell(A,D)=(L,L,L,L,L)\qquad(L\geq1).
   $$ (eq-dlc-five-length-high-equality)
   
   
   No strict comparison between coordinates is possible in this range.
5. The cohomological comparisons hold without exception:
   
   
   $$
   \ell_{\mathrm{b}}^1(G;\mathbb{R})\leq \ell^1(G;\mathbb{R})=\ell^1(G;
   \mathbb{T}).
   $$ (eq-dlc-five-unconditional-cohomological-order)
   
   
   No entry of the dynamical length $\ell(A,D)$ is a nonzero limit
   ordinal, has value $\tfrac12+\varepsilon$, or has value
   $\sigma+\tfrac12-\varepsilon$ for any countable successor ordinal
   $\sigma$. At every higher
   level of the scale, for every countable ordinal $\alpha\geq1$, if any entry of the
   dynamical length equals $\alpha+\tfrac12+\varepsilon$, then
   
   
   $$
   \ell(A,D) =(\alpha+\tfrac12+\varepsilon,
   \alpha+\tfrac12+\varepsilon,\alpha+\tfrac12+\varepsilon,
   \alpha+\tfrac12+\varepsilon,\alpha+\tfrac12+\varepsilon).
   $$ (eq-dlc-five-length-high-refined-collapse)
:::

:::{prf:proof}
{prf:ref}`prop-dlc-cohomological` and {prf:ref}`prop-dlc-cohomological-circle`
give {eq}`eq-dlc-five-length-dictionary`. First,
{eq}`eq-dlc-cartan-unconditional-forward-comparison` gives $\rho\leq\tau$.
Thus $\rho>1$ implies $\tau>1$, so the relative-automorphism threshold in
Theorem 5.26(3) of {cite}`LupiniNormalizer2026` is met.
That theorem, Corollary 5.27 of {cite}`LupiniNormalizer2026`,
and {prf:ref}`lem-dlc-additive-coefficients` give
{eq}`eq-dlc-five-length-bounded-unbounded` above $1$ in
$\omega_1^{\mathrm{Ph}}$. Equation {eq}`eq-dlc-effective-first-level-real-rigidity`
supplies the endpoint $1$.
The zero bounded-real case, recalled next, gives the converse implication at
that endpoint. Meanwhile, Proposition 3.23 of {cite}`LupiniGroupoidLength2026` gives 
{eq}`eq-dlc-five-length-zero-bounded-real`, and Theorem 3.6 and
Proposition 3.23 of {cite}`LupiniGroupoidLength2026` give 
{eq}`eq-dlc-five-length-zero-endpoint`. (Corollary 5.12 of {cite}`LupiniNormalizer2026`) gives 
{eq}`eq-dlc-five-length-intermediate-relative`. The remaining inequalities in 
{eq}`eq-dlc-five-length-automorphism-chain` are Proposition 5.18(1) of {cite}`LupiniNormalizer2026`.

Since $D$ is a Cartan subalgebra of $A$, Theorem 5.10 of {cite}`LupiniNormalizer2026`, together with the first identity in 
{eq}`eq-dlc-five-length-dictionary`, gives 
{eq}`eq-dlc-five-length-derivation-alternative`. The absolute dichotomy 
{eq}`eq-dlc-five-length-absolute-comparison` and its strictness restriction are
the absolute derivation–automorphism comparison theorem (
Theorem 9.29 of {cite}`LupiniDerivationLength2026`). If the equality in 
{eq}`eq-dlc-five-length-derivation-alternative` fails, then $\ell_{\mathrm{aut}
}(A)=1$ is positive, so the strict alternative in 
{eq}`eq-dlc-five-length-absolute-comparison` is unavailable; hence $\ell_{
\mathrm{aut}}(A)=\ell_{\mathrm{Aut}}(A)$.

The ordinary real–circle equality follows from
{prf:ref}`lem-dlc-additive-coefficients`. The high
operator equality follows directly from
Theorem 5.26(3) and Corollary 5.27 of {cite}`LupiniNormalizer2026`
through the two cover dictionaries and preserves the whole
scale. The exclusion of its lower successor values is proved separately
in [](#sec-dlc-successor-exclusion).

The bounded-real–circle value-pair theorem (Theorem 4.3 of {cite}`LupiniGroupoidLength2026`), applicable because the
source map of an étale groupoid is open, together with
{prf:ref}`lem-dlc-additive-coefficients`, gives the simultaneous
first-level threshold for the bounded-real, ordinary real, and circle-valued
cohomological lengths. Equation 
{eq}`eq-dlc-five-length-derivation-alternative` gives the same threshold for
the absolute derivation length, {prf:ref}`prop-dlc-effective-sheetwise-solecki-tower` gives it for the setwise relative
automorphism length, and the absolute comparison gives it for the absolute
automorphism length. This proves {eq}`eq-dlc-five-length-common-high-threshold`.

We prove the low table. If $\ell^{1}(G;\mathbb{T})\leq\tfrac12$, the
effective endpoint equivalence {eq}`eq-dlc-effective-zero-half-equivalence`
gives $\ell_{\mathrm{b}}^{1}(G;\mathbb{R})=0$, and 
{eq}`eq-dlc-five-length-zero-bounded-real` gives 

$$
\ell^{1}(G;\mathbb{R})=\ell^{1}(G;\mathbb{T})\in\{0,\tfrac12\}.
$$

{prf:ref}`prop-dlc-effective-sheetwise-solecki-tower` gives $\ell_{
\mathrm{Aut}}(A|D)\in\{0,\tfrac12\}$ when $\ell^{1}(G;\mathbb{T})=0$ and
gives $\ell_{\mathrm{Aut}}(A|D)=\tfrac12$ when $\ell^{1}(G;\mathbb{T}
)=\tfrac12$. The derivation alternative gives $\ell_{\mathrm{aut}
}(A)\in\{0,1\}$. If $\ell_{\mathrm{aut}}(A)=0$, the absolute comparison
gives $\ell_{\mathrm{Aut}}(A)\in\{0,\tfrac12\}$, and Proposition 7.7 of {cite}`LupiniNormalizer2026` says that $\ell_{\mathrm{Aut}}(A)=\tfrac12$
forces 

$$
\ell^{1}(G;\mathbb{T})=\ell_{\mathrm{Aut}}(A|D)=\tfrac12.
$$

If $\ell_{\mathrm{aut}}(A)=1$, the strict absolute alternative is
unavailable, so $\ell_{\mathrm{Aut}}(A)=1$. Together with 
{eq}`eq-dlc-five-length-automorphism-chain`, these observations give the first
two rows.

{prf:ref}`thm-dlc-effective-low-endpoint` excludes $\ell^1(G;\mathbb{T}
)=\tfrac12+\varepsilon$. If $\ell^1(G;\mathbb{T})=1$, 
{eq}`eq-dlc-effective-first-level-real-rigidity` gives both real lengths equal
to one, and Theorem 5.26(3) of {cite}`LupiniNormalizer2026` gives 

$$
\ell_{\mathrm{aut}}(A)=\ell_{\mathrm{Aut}}(A|D) =\ell_{\mathrm{Aut}}(A)=1.
$$

This proves the last row and completes 
{eq}`eq-dlc-five-length-complete-low-table`.

Suppose now that $\ell^{1}(G;\mathbb{T})\geq1$.
The dictionary identifies the circle length with the pointwise
relative automorphism length and the bounded-real length with
the relative derivation length: these are isomorphisms of the relevant
Polish and Banach covers. Since $(A,D)$ is Cartan,
Theorem 5.26(3) and Corollary 5.27 of {cite}`LupiniNormalizer2026` identifies
the relative derivation, pointwise and setwise relative automorphism, and
absolute derivation and automorphism lengths in this range. The dictionary
therefore proves {eq}`eq-dlc-five-length-high-chain` and
{eq}`eq-dlc-five-length-high-equality`. This is also consistent with the
absolute equality (Theorem 9.29 of {cite}`LupiniDerivationLength2026`).

The low table and the high equality prove the order and equality in 
{eq}`eq-dlc-five-unconditional-cohomological-order`. (Lemma 3.25 and Theorem 4.3 of {cite}`LupiniGroupoidLength2026`) excludes nonzero limit
ordinals for the bounded-real and circle-valued cohomological lengths, while 
(Theorem 9.29 of {cite}`LupiniDerivationLength2026`) excludes them for the absolute
derivation and automorphism lengths. Equation 
{eq}`eq-dlc-twisted-setwise-pointwise-lengths` excludes them for the setwise
relative automorphism length. If $\ell^{1}(G;\mathbb{R})>1$, then it equals $
\ell_{\mathrm{b}}^{1}(G;\mathbb{R})$; below or at $1$ there is no nonzero
limit ordinal. Thus no entry of the dynamical length is a nonzero limit
ordinal.

The low table excludes $\tfrac12+\varepsilon$ for all five entries.
If any entry were $\sigma+\tfrac12-\varepsilon$ for a countable
successor $\sigma$, the high equality would force that value for the
absolute automorphism length. The absolute assertion of
{prf:ref}`thm-dlc-absolute-successor-exclusion`, proved independently of
this comparison in [](#sec-dlc-successor-exclusion), excludes it.
Finally,
if one entry of the dynamical length equals $\alpha+\tfrac12+\varepsilon$
with $\alpha\geq1$, the common threshold puts all entries of the dynamical
length above $1$, where {eq}`eq-dlc-five-length-high-equality` makes all
entries equal. This proves 
{eq}`eq-dlc-five-length-high-refined-collapse`.
:::

:::{prf:theorem} LogicArtificialis, Theorem 4.1 of {cite}`LupiniCartanLength2026`
:label: thm-la-dlc-comparison

Let $\Sigma\to G$ be a twist over an effective locally compact Polish étale
groupoid with compact unit space, and put $A=C^*_{\mathrm{r}}(G;\Sigma)$ and
$D=C(G^{(0)})$.

1. $\ell^1_{\mathrm b}(G;\mathbb{R})=\ell_{\operatorname{aut}}(A|D)$ and
   $\ell^1(G;\mathbb{T})=\ell^D_{\operatorname{Aut}}(A)$.
2. $\ell^1_{\mathrm b}(G;\mathbb{R})\leq\ell^1(G;\mathbb{R})=\ell^1(G;\mathbb{T})
   \leq\ell_{\operatorname{Aut}}(A|D)\leq\ell_{\operatorname{Aut}}(A)$, and
   $\ell^1(G;\mathbb{T})=0$ if and only if $\ell^1(G;\mathbb{R})=0$, if and only if
   $\ell^1_{\mathrm b}(G;\mathbb{R})=\ell^1(G;\mathbb{T})=0$.
3. Either $\ell_{\operatorname{aut}}(A)=\ell^1_{\mathrm b}(G;\mathbb{R})$, or
   $(\ell^1_{\mathrm b}(G;\mathbb{R}),\ell_{\operatorname{aut}}(A))=(0,1)$.
4. At or below the first level the dynamical length is one of

   $$
     (0,0,0,0,0),\ (0,0,1,0,1),\ (0,0,1,\tfrac12,1),\
     (0,\tfrac12,0,\tfrac12,\tfrac12),\ (0,\tfrac12,1,\tfrac12,1),\ (1,1,1,1,1),
   $$

   the first three when $\tau=0$, the next two when $\tau=\tfrac12$ and the last
   when $\tau=1$; and the five coordinates exceed $1$ together.
5. If $\ell^1(G;\mathbb{T})=L\geq1$, then $\ell(A,D)=(L,L,L,L,L)$.
6. No coordinate of $\ell(A,D)$ is a nonzero limit ordinal, equals
   $\tfrac12+\varepsilon$, or equals $\sigma+\tfrac12-\varepsilon$ for a countable
   successor ordinal $\sigma$.

In particular these conclusions hold for every separable unital Cartan pair,
with $G$ its Weyl groupoid (Theorem 4.1 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
Items (1)–(6) are the assertions of
{prf:ref}`thm-dlc-five-length-comparison`: (1) is
{eq}`eq-dlc-five-length-dictionary`; (2) combines
{eq}`eq-dlc-five-unconditional-cohomological-order`,
{eq}`eq-dlc-five-length-automorphism-chain` and
{eq}`eq-dlc-five-length-zero-endpoint`; (3) is
{eq}`eq-dlc-five-length-derivation-alternative`; (4) is
{eq}`eq-dlc-five-length-complete-low-table` with
{eq}`eq-dlc-five-length-common-high-threshold`; (5) is
{eq}`eq-dlc-five-length-high-equality`; and (6) is the last item of that
theorem. For a separable unital Cartan pair $(A,D)$, Renault's theorem
({prf:ref}`thm-renault-cartan`) identifies $(A,D)$ with
$(C^*_{\mathrm r}(G;\Sigma),C(G^{(0)}))$ for its Weyl twist $\Sigma\to G$, where
$G$ is second countable, locally compact, Hausdorff, topologically principal and
étale, hence Polish and effective; its unit space, the spectrum of $D$, is compact
because $D$ contains the unit of $A$.
:::

*Proof summary.* A bounded real cocycle $c$ on $G$ acts on the sections of
the line bundle of the twist by multiplication by $ic$; this is a $*$-derivation
vanishing on $D$, and the map $c\mapsto D_c$ identifies the bounded cocycles,
the coboundaries and the norm closure of the coboundaries with
$\operatorname{aut}(A|D)$, $\operatorname{inn}(A|D)$ and its closure, because $G$
is effective. Multiplication by circle cocycles identifies $Z^1(G;\mathbb{T})$
with $\operatorname{Aut}^D(A)$ as Polish groups, carrying $B^1(G;\mathbb{T})$ onto
$\operatorname{Inn}^D(A)$. This gives (1). The remaining comparisons combine this
dictionary with the relative comparison theorems for Cartan inclusions of
{cite}`LupiniNormalizer2026` (the relative first dichotomy and the threshold above
which relative and absolute lengths agree), the absolute comparison of derivation
and automorphism lengths ({prf:ref}`thm-la-der-equality`), the comparison of
coefficients ({prf:ref}`thm-la-gcl-coefficients`) and the zero–half
equivalence ({prf:ref}`prop-la-gcl-zero-half`). The excluded values in (6)
come from the same sources and from
{prf:ref}`thm-la-dlc-successor-exclusion`. That all six quintuples in (4)
occur is {prf:ref}`thm-la-dlc-small-values`.

For a fixed effective groupoid $G$, {prf:ref}`thm-dlc-five-length-comparison`
applies to every twist and places them in the same cohomological row. The
absolute twist-rigidity is proved in {prf:ref}`cor-dlc-five-zero-derivation-twist-rigidity`; for the trivial twist,
{eq}`eq-dlc-effective-setwise-pointwise-exact-length` shows that closedness of
$[[G]]$ decides the setwise choice in the row $\tau=0$.

:::{prf:theorem} Small-value realization and rigidity, Theorem 4.2 of {cite}`LupiniCartanLength2026`
:label: thm-dlc-five-small-value-realization-rigidity

The six dynamical-length values
in {eq}`eq-dlc-five-length-complete-low-table` are the exact spectrum at or
below the first level. Each is realized by a nuclear Cartan pair with
trivial twist. More explicitly, let $D_2$ be the diagonal masa of $M_2$, let 
$(A_{\mathrm{CAR}},D_{\mathrm{CAR}})$ be the CAR algebra with its canonical
tensor diagonal, and put 

$$
(A_Y,D_Y)=\bigl(C(Y)\rtimes_\sigma\mathbb{Z}/2\mathbb{Z},C(Y)\bigr), \qquad
\sigma(x)=-x,
$$

for $Y=[-1,1]$ or $Y=X_0=\{0\}\cup\{\pm1/n:n\geq1\}$. Then
[](#tab-dlc-small-value-realizations) gives realizations, where a tilde
denotes minimal unitization.

For a trivial twist, closedness of $[[G]]$ decides the setwise choice at $
\tau=0$ by {eq}`eq-dlc-effective-setwise-pointwise-exact-length`. For a
general twist, the exact criterion is 
{eq}`eq-dlc-twisted-zero-intrinsic-closedness-criterion`; closedness of the
liftable topological full group downstairs is sufficient and is equivalent when $H^1(G;
\mathbb{T})$ is compact.
:::

:::{table} Realizations of the six dynamical lengths at or below the first level.
:name: tab-dlc-small-value-realizations

| $\ell(A,D)$ | Cartan pair |
|---|---|
| $(0,0,0,0,0)$ | $(M_2,D_2)$ |
| $(0,0,1,0,1)$ | $(A_{[-1,1]},D_{[-1,1]})$ |
| $(0,0,1,\tfrac12,1)$ | $(A_{X_0},D_{X_0})$ |
| $(0,\tfrac12,0,\tfrac12,\tfrac12)$ | $(A_{\mathrm{CAR}},D_{\mathrm{CAR}})$ |
| $(0,\tfrac12,1,\tfrac12,1)$ | $(A_{\mathrm{CAR}}\oplus A_{[-1,1]},D_{\mathrm{CAR}}\oplus D_{[-1,1]})$ |
| $(1,1,1,1,1)$ | $(\widetilde{c_0(\mathbb{N},M_2)},\widetilde{c_0(\mathbb{N},D_2)})$ |
:::

:::{prf:proof}
The exhaustive restriction is {prf:ref}`thm-dlc-five-length-comparison`. The
operator lengths of the interval and countable reflection pairs are computed
in Propositions 7.13 and 7.14 of {cite}`LupiniNormalizer2026`. Both
have vanishing relative derivation and pointwise relative automorphism
lengths, so the
dictionary and the zero endpoint give $(\rho,r,\tau)=(0,0,0)$. Their
absolute derivation lengths are one and their setwise relative automorphism
lengths are
respectively zero and one half. The finite-dimensional and CAR examples and
the unitized matrix-sum example are also computed in Proposition 7.15 of {cite}`LupiniNormalizer2026`. For the last example, the setwise
relative and absolute automorphism lengths are both one; together with the
low table, this forces the quintuple $
(1,1,1,1,1)$. The direct sum of the CAR and interval reflection pairs
gives the remaining quintuple by the finite direct-sum formula 
{eq}`eq-dlc-five-universal-finite-sums`, whose proof is independent of these
realizations. Here all coordinate values are at most one, so only
{prf:ref}`lem-dlc-five-finite-product-operation` is needed in that proof:
its product operation is the ordinary maximum at these values, without
using {prf:ref}`thm-dlc-absolute-successor-exclusion`.
All these algebras are nuclear and their displayed Cartan
pairs have untwisted groupoid models. The full-group assertions are
{prf:ref}`prop-dlc-effective-sheetwise-solecki-tower`.
:::

:::{prf:theorem} LogicArtificialis, Theorem 4.2 of {cite}`LupiniCartanLength2026`
:label: thm-la-dlc-small-values

Each of the six quintuples of {prf:ref}`thm-la-dlc-comparison`(4) is the
dynamical length of a nuclear Cartan pair with trivial twist. Let $D_2$ be the
diagonal subalgebra of $M_2$, let $(A_{\mathrm{CAR}},D_{\mathrm{CAR}})$ be the CAR
algebra with its canonical tensor-product diagonal, and let
$(A_Y,D_Y)=(C(Y)\rtimes_\sigma\mathbb{Z}/2\mathbb{Z},C(Y))$ with $\sigma(x)=-x$, for
$Y=[-1,1]$ or $Y=X_0=\{0\}\cup\{\pm1/n:n\geq1\}$. Then

$$
\begin{array}{ll}
\ell(M_2,D_2)=(0,0,0,0,0), & \ell(A_{[-1,1]},D_{[-1,1]})=(0,0,1,0,1),\\
\ell(A_{X_0},D_{X_0})=(0,0,1,\tfrac12,1), &
\ell(A_{\mathrm{CAR}},D_{\mathrm{CAR}})=(0,\tfrac12,0,\tfrac12,\tfrac12),\\
\ell(A_{\mathrm{CAR}}\oplus A_{[-1,1]},D_{\mathrm{CAR}}\oplus D_{[-1,1]})
=(0,\tfrac12,1,\tfrac12,1), &
\ell(\widetilde{c_0(\mathbb{N},M_2)},\widetilde{c_0(\mathbb{N},D_2)})=(1,1,1,1,1),
\end{array}
$$

where the tilde denotes the unitisation
(Theorem 4.2 and Table 2 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-dlc-five-small-value-realization-rigidity` with
[](#tab-dlc-small-value-realizations).
:::

*Proof summary.* The derivation and automorphism lengths of these algebras,
absolute and relative, are computed in Propositions 7.13, 7.14
and 7.15 of {cite}`LupiniNormalizer2026`. For the two reflection pairs the relative
derivation and pointwise relative automorphism lengths vanish, so the dictionary
of {prf:ref}`thm-la-dlc-comparison`(1) gives $\rho=\tau=0$. The quintuple
$(0,\tfrac12,1,\tfrac12,1)$ comes from the direct-sum formula of
{prf:ref}`prop-la-dlc-direct-sums`, and the last example has setwise and
absolute automorphism lengths $1$, which the list of
{prf:ref}`thm-la-dlc-comparison`(4) completes to $(1,1,1,1,1)$.

:::{prf:theorem} Coordinate recovery and three-coordinate determination, Theorem 4.3 of {cite}`LupiniCartanLength2026`
:label: thm-dlc-dynamical-coordinate-recovery

Let $(A,D)$ be a separable unital
Cartan pair, let $G$ be its Weyl groupoid, and write
$\ell(A,D)=(\rho,\tau,d,p,q)$. Then

$$
\ell^1(G;\mathbb R)=\tau.
$$ (eq-dlc-dynamical-recover-ordinary-real)

$$
\begin{aligned}
d&=
\begin{cases}
0,&q\leq\tfrac12, \\
q,&q\geq1,
\end{cases}
\end{aligned}
$$ (eq-dlc-dynamical-coordinates-recover-derivation)

$$
\begin{aligned}
\rho&=
\begin{cases}
0,&\tau\leq\tfrac12, \\
\tau,&\tau\geq1.
\end{cases}
\end{aligned}
$$ (eq-dlc-dynamical-coordinates-recover-bounded)

Consequently, the subtuple $(\tau,p,q)$ determines the complete dynamical
length $\ell(A,D)$.
:::

:::{prf:proof}
Equation {eq}`eq-dlc-dynamical-recover-ordinary-real` is
{prf:ref}`lem-dlc-additive-coefficients` applied to the Weyl groupoid;
its additive test in the Polish cocycle groups $Z^1(G;\mathbb R)$ and
$Z^1(G;\mathbb T)$ retains the distinction between the two successor
half-values. The absolute comparison
{eq}`eq-dlc-five-length-absolute-comparison` gives the formula for $d$. The
zero–half equivalence {eq}`eq-dlc-effective-zero-half-equivalence` and
{eq}`eq-dlc-five-length-high-chain` give the formula for $\rho$, and the
excluded initial fractional value leaves no cases between $\tfrac12$ and $1$.
:::

:::{prf:corollary} Sharp absolute small fibres, Corollary 4.4 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-exact-absolute-small-fibres

Let $(A,D)$ be a separable
unital Cartan pair, and write $\ell(A,D)=(\rho,\tau,d,p,q)$. Then 

$$
\begin{aligned}
q=0 &\quad\Longleftrightarrow\quad \ell(A,D)=(0,0,0,0,0)
\quad\Longleftrightarrow\quad A\text{ has continuous trace},
\end{aligned}
$$ (eq-dlc-five-exact-zero-fibre)

$$
\begin{aligned}
q=\tfrac12 &\quad\Longleftrightarrow\quad \ell(A,D)
=(0,\tfrac12,0,\tfrac12,\tfrac12),
\end{aligned}
$$ (eq-dlc-five-exact-half-fibre)

$$
\begin{aligned}
d=0 &\quad\Longleftrightarrow\quad \ell(A,D)\in\bigl\{(0,0,0,0,0),(0,\tfrac12,0,\tfrac12,\tfrac12)\bigr\}.
\end{aligned}
$$ (eq-dlc-five-exact-zero-derivation-fibre)

In particular, 

$$
\tau=0\quad\Longrightarrow\quad d=q\in\{0,1\}.
$$ (eq-dlc-five-tau-zero-absolute-collapse)
:::

:::{prf:proof}
If $q=0$, then $d=0$ by the absolute comparison, while $\tau\leq p\leq q$
gives $p=\tau=0$. The derivation alternative gives $\rho=0$, and the zero
bounded-real endpoint gives $r=\tau=0$. Conversely, if the dynamical length
is zero, then $q=0$. The equivalence with continuous trace is the
continuous-trace/closed-inner-automorphism characterization, in the
normalized length form of Theorem 8.3 of {cite}`LupiniDerivationLength2026`; see
also Theorem 3.1 of {cite}`Phillips1987` for the nonclosedness of $\operatorname{
Inn}(A)$ in the absence of continuous trace.

If $q=\tfrac12$, Proposition 7.7 of {cite}`LupiniNormalizer2026`
gives $d=0$ and $\tau=p=\tfrac12$, using the twisted dictionary 
{eq}`eq-dlc-five-length-dictionary`. Again the derivation alternative gives $
\rho=0$, and Proposition 3.23 of {cite}`LupiniGroupoidLength2026` gives $r=\tau=\tfrac12$
. This proves {eq}`eq-dlc-five-exact-half-fibre`. Finally, the absolute
comparison says that $d=0$ exactly when $q\in\{0,\tfrac12\}$, proving 
{eq}`eq-dlc-five-exact-zero-derivation-fibre`. Formula 
{eq}`eq-dlc-five-tau-zero-absolute-collapse` follows from the low table.
:::

:::{prf:corollary} Universal maximum and exact gap loci, Corollary 4.5 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-universal-maximum-gap-loci

Let $(A,D)$ be a separable unital
Cartan pair, and write $\ell(A,D)=(\rho,\tau,d,p,q)$. Then 

$$
q=\max\{d,\tau\}=\max\{d,p\} =\max\{\rho,\tau,d,p\}, \qquad
\max\{\rho,\tau\}=\tau.
$$ (eq-dlc-five-universal-maximum)

The two joins have exact gap loci: 

$$
\begin{aligned}
d<q&\quad\Longleftrightarrow\quad d<\tau \quad\Longleftrightarrow\quad d<p,
& d<q&\quad\Longrightarrow\quad q=\tau=p,
\end{aligned}
$$ (eq-dlc-five-exact-absolute-join-gap)

$$
\begin{aligned}
\tau<q&\quad\Longleftrightarrow\quad \tau<d, & \tau<q&\quad\Longrightarrow
\quad q=d,
\end{aligned}
$$ (eq-dlc-five-exact-circle-join-gap)

$$
\begin{aligned}
p<q&\quad\Longleftrightarrow\quad p<d, & p<q&\quad\Longrightarrow\quad q=d.
\end{aligned}
$$ (eq-dlc-five-exact-relative-join-gap)

In particular, neither $d<p<q$ nor $\tau<d<q$ can occur. The strict
inequality $d<q$ holds if and only if

$$
\ell(A,D)=(0,\tfrac12,0,\tfrac12,\tfrac12).
$$ (eq-dlc-five-absolute-gap-basic-half)

Likewise, 

$$
\rho<d \quad\Longleftrightarrow\quad \ell(A,D)\in \bigl\{
(0,0,1,0,1),(0,0,1,\tfrac12,1), (0,\tfrac12,1,\tfrac12,1)\bigr\}
.
$$ (eq-dlc-five-derivation-gap-locus)
:::

:::{prf:proof}

The derivation alternative gives $\rho\leq d$, the absolute comparison gives 
$d\leq q$, and the relative automorphism chain gives $\tau\leq p\leq q$.
Suppose that $d<q$. The absolute comparison gives $d=0$ and
$q=\tfrac12$, so the exact half fibre {eq}`eq-dlc-five-exact-half-fibre`
gives {eq}`eq-dlc-five-absolute-gap-basic-half`. Conversely, that dynamical
length satisfies $d<q$. Hence whenever $d<q$ one has $\tau=p=q$;

when $d=q$, one instead has $d=q\geq p\geq\tau$. These two cases prove 

$$
q=\max\{d,\tau\}=\max\{d,p\}.
$$

They also prove all three equivalences and implications in 
{eq}`eq-dlc-five-exact-absolute-join-gap`– 
{eq}`eq-dlc-five-exact-relative-join-gap`.

The inequalities $\rho\leq d\leq q$ and $\rho\leq\tau$ give
{eq}`eq-dlc-five-universal-maximum` in full.

The derivation alternative says that $\rho<d$ is equivalent to $
(\rho,d)=(0,1)$. The effective zero/half equivalence then gives $
\tau\leq\tfrac12$, and the exact first two rows of the low table leave
exactly the three dynamical lengths in {eq}`eq-dlc-five-derivation-gap-locus`.
Conversely, all three have $\rho<d$.
:::

:::{prf:corollary} Endpoint bands and remaining strict-order loci, Corollary 4.6 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-endpoint-bands-order-loci

Let $(A,D)$ be a separable unital
Cartan pair, and write $\ell(A,D)=(\rho,\tau,d,p,q)$. Then 

$$
\begin{aligned}
\rho=0&\quad\Longleftrightarrow\quad \tau\leq\tfrac12, & \rho=1&\quad
\Longleftrightarrow\quad \tau=1, & \rho>1&\quad\Longleftrightarrow\quad
\tau>1,
\end{aligned}
$$ (eq-dlc-five-rho-endpoint-bands)

$$
\begin{aligned}
d=0&\quad\Longleftrightarrow\quad q<1, & d=1&\quad\Longleftrightarrow\quad
q=1, & d>1&\quad\Longleftrightarrow\quad q>1.
\end{aligned}
$$ (eq-dlc-five-d-endpoint-bands)

Moreover, 

$$
\begin{aligned}
\rho&\leq\tau,
\end{aligned}
$$ (eq-dlc-five-cohomological-order-loci)

$$
\begin{aligned}
\tau>\rho&\quad\Longleftrightarrow\quad\tau=\tfrac12,
\end{aligned}
$$ (eq-dlc-five-tau-greater-rho-locus)

$$
\begin{aligned}
\tau<p<q&\quad\Longleftrightarrow\quad \ell(A,D)=(0,0,1,\tfrac12,1).
\end{aligned}
$$ (eq-dlc-five-double-relative-gap-locus)

In particular, 

$$
p<q\ \Longrightarrow\ d=q=1, \qquad \tau<p\ \Longrightarrow\ d=q=1.
$$ (eq-dlc-five-relative-strictness-first-level)
:::

:::{prf:proof}
The three rows of {eq}`eq-dlc-five-length-complete-low-table` and the common
high threshold give {eq}`eq-dlc-five-rho-endpoint-bands`. {prf:ref}`cor-dlc-five-exact-absolute-small-fibres` and the same high threshold give 
{eq}`eq-dlc-five-d-endpoint-bands`. Equation 
{eq}`eq-dlc-five-cohomological-order-loci` is 
{eq}`eq-dlc-five-unconditional-cohomological-order`. The only low row with $
\tau>\rho$ is $\tau=\tfrac12$, while the high chain has $\tau=\rho$; this proves 
{eq}`eq-dlc-five-tau-greater-rho-locus`. Finally, inspection of the six low
dynamical lengths shows that simultaneous strictness $\tau<p<q$ occurs
exactly at $(0,0,1,\tfrac12,1)$, while either individual strictness
requires $d=q=1$.
:::

(sec-dlc-connecting-order-primeness-and-twist-rigidity)=
### Connecting order, primeness, and twist rigidity

:::{prf:definition} Connecting order, Definition 4.7 of {cite}`LupiniCartanLength2026`
:label: def-dlc-connecting-order

Let $Y$ be a topological space. Two points of $Y$ are *adjacent* if
they cannot be separated by disjoint open subsets of $Y$. Give each
adjacency component the resulting graph metric, and define the *connecting order* $\operatorname{Orc}(Y)$ to be the supremum of the diameters of
these components, with the convention that a one-point component has
diameter one. Thus $Y$ has *finite connecting order* when $\operatorname{Orc}
(Y)<\infty$. For a $C^*$-algebra $A$, its connecting order means $\operatorname{Orc}(
\operatorname{Prim}(A))$.
:::

:::{prf:corollary} Universal first-level criterion, Corollary 4.8 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-universal-first-level

Let $(A,D)$ be a separable unital
Cartan pair, and write $\ell(A,D)=(\rho,\tau,d,p,q)$. Then 

$$
\begin{aligned}
\operatorname{Prim}(A)\text{ has finite connecting order} &\quad\Longleftrightarrow
\quad \rho\leq1
\quad\Longleftrightarrow\quad \tau\leq1   \\
&\quad\Longleftrightarrow\quad d\leq1 \quad\Longleftrightarrow\quad p\leq1
\quad\Longleftrightarrow\quad q\leq1.
\end{aligned}
$$ (eq-dlc-five-universal-first-level)

These conditions are also equivalent to each of the following:

- (i) the relative derivation length of $A$ satisfies 
  
  $\ell_{\mathrm{aut
  }}(A|D)\leq1$
  
  ;
- (ii) the derivation length of $A$ satisfies $\ell_{\mathrm{aut}}(A)\leq1$.

Thus a first-level bound on any entry of the dynamical length forces the
same bound on every other entry.

Moreover, let $\Sigma\to G$ be the Weyl twist of $(A,D)$, and, for every
twist $\Omega\to G$, put 

$$
A_\Omega=C_{\mathrm{r}}^*(G;\Omega).
$$

A first-level bound for one entry of the dynamical length of the Cartan pair
associated with one twist over $G$ forces the same bound for every entry of
the dynamical lengths of the Cartan pairs associated with all twists over $G$
. Equivalently, 

$$
\operatorname{Orc}(\operatorname{Prim}(A_\Omega))<\infty \text{ for some twist }\Omega \\
\Longleftrightarrow \operatorname{Orc}(\operatorname{Prim}(A_\Omega))<\infty \text{ for
every twist }\Omega.
$$

The two derivation-length conditions above are likewise independent of the
twist.
:::

:::{prf:proof}
The classical Kadison–Lance–Ringrose and Somerset criteria (
Theorem 5.3 of {cite}`KadisonLanceRingrose1967`) (Corollary 4.6 of {cite}`Somerset1993`) give the equivalence of finite connecting order with $d\leq1$, while 
(Proposition 7.6 of {cite}`LupiniDerivationLength2026`) gives $d\leq1\Leftrightarrow q\leq1$. Together they give 

$$
\operatorname{Prim}(A)\text{ has finite connecting order} \quad\Longleftrightarrow
\quad d\leq1 \quad\Longleftrightarrow\quad q\leq1.
$$

The common high threshold {eq}`eq-dlc-five-length-common-high-threshold` says,
for each entry $L$ of the dynamical length, that $L>1$ if and only if $d>1$.
Taking complements in the totally ordered phantom scale proves all the
length equivalences in {eq}`eq-dlc-five-universal-first-level`. By definition, $
d=\ell_{\mathrm{aut}}(A)$, while the Cartan dictionary 
{eq}`eq-dlc-five-length-dictionary` gives $\rho=\ell_{\mathrm{aut}}(A|D)$. This
proves the equivalence with conditions (i) and (ii).

Let $\Omega\to G$ be another twist. If one of the equivalent conditions
holds for one twist, then the groupoid length $\tau$ is at most one. Since $
\tau$ is independent of the twist, the common-threshold equivalence in
{prf:ref}`thm-dlc-five-length-comparison`, applied to $A_\Omega$, bounds all
entries of $\ell(A_\Omega,D)$ by one. The equivalences already proved
then give finite connecting order and the two derivation-length conditions
for $A_\Omega$.
:::

Recall that a unital $C^*$-algebra $A$ is *weakly central* when the map
from maximal ideals of $A$ to maximal ideals of $Z(A)$, 

$$
M\longmapsto M\cap Z(A),
$$

is injective. For $a\in A$, its Dixmier set is 

$$
\mathcal{D}_A(a)= \overline{\operatorname{co}}^{\,\|\cdot\|} \{uau^*:u\in U(A)\}.
$$

The algebra has the *Dixmier property* when $\mathcal{D}_A(a)\cap
Z(A)\neq\varnothing$ for every $a$. It has the *centre-quotient property*
when $Z(A/I)=(Z(A)+I)/I$ for every closed two-sided ideal $I\triangleleft A$.

:::{prf:proposition} Closed inner derivations and weak centrality, Proposition 4.9 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-five-weak-central-first-band

Let $(A,D)$ be a separable unital
Cartan pair with Weyl twist $\Sigma\to G$. Suppose that $\operatorname{inn}(A)$ is
norm closed in $\operatorname{aut}(A)$, equivalently that $\operatorname{Prim}(A)$ has
finite connecting order. Then, for every twist $\Omega\to G$, the dynamical
length of 

$$
(A_\Omega,D)= \bigl(C_{\mathrm{r}}^*(G;\Omega),C(G^{(0)})\bigr)
$$

satisfies 

$$
\text{every entry of }\ell(A_\Omega,D)\text{ is at most }1.
$$ (eq-dlc-five-weak-central-first-band)

The closed-range hypothesis holds, in particular, when $A$ is weakly
central, and hence when $A$ has the Dixmier property. If, moreover, $G$ is
residually topologically principal, then the
Cartan pairs associated with all twists over $G$ have the same dynamical
length, which is one of the three dynamical lengths in 
{eq}`eq-dlc-five-principal-inner-exact-low-trichotomy`.
:::

:::{prf:proof}
The first conclusion, including its propagation to every twist, follows
directly from {prf:ref}`cor-dlc-five-universal-first-level`. It remains to
verify the stated sufficient conditions. Somerset proved that a weakly
central unital $C^*$-algebra satisfies 

$$
\operatorname{dist}(a,Z(A))\leq\|\operatorname{ad}(a)\| \qquad(a\in A)
$$

(Theorem 4.1 and the remarks following it of {cite}`Somerset1994`).
Applying this estimate to $-ik$, for $k\in iA_{\mathrm{sa}}$, and using 

$$
\operatorname{dist}\bigl(k,iZ(A)_{\mathrm{sa}}\bigr) =\operatorname{dist}(-ik,Z(A)), \qquad
\|\operatorname{ad}(k)\|=\|\operatorname{ad}(-ik)\|,
$$

shows that the inverse of 

$$
iA_{\mathrm{sa}}/iZ(A)_{\mathrm{sa}} \longrightarrow\operatorname{inn}(A),\qquad
k+iZ(A)_{\mathrm{sa}}\longmapsto\operatorname{ad}(k),
$$

is bounded on its range. Thus $\operatorname{inn}(A)$ is norm closed in $\operatorname{aut}
(A)$. The Dixmier property implies weak centrality by Theorem 2.6 of {cite}`ArchboldRobertTikuisis2017`. Under the final hypotheses, {prf:ref}`cor-dlc-five-length-principal-inner-exact`, proved below from the geometric
decomposition at vanishing bounded cohomology, says that the Cartan pairs associated
with all twists have the same dynamical length and reduces this common
first-band value to the stated three possibilities.
:::

:::{prf:proposition} Twist-uniform primeness and prime Cartan pairs, Proposition 4.10 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-five-prime-cartan-pairs

Let $(A,D)$ be a separable unital Cartan
pair with Weyl twist $\Sigma\to G$. For every twist $\Omega\to G$, put $
A_\Omega=C_{\mathrm{r}}^*(G;\Omega)$. The following are equivalent:

1. $A$ is prime;
2. $A_\Omega$ is prime for some twist $\Omega\to G$;
3. $A_\Omega$ is prime for every twist $\Omega\to G$;
4. $G$ is topologically transitive, in the sense that any two nonempty
   invariant open subsets of $G^{(0)}$ meet.

When these conditions hold, for every twist $\Omega\to G$, 

$$
\text{every entry of }\ell(A_\Omega,D)\text{ is at most }1.
$$ (eq-dlc-five-prime-first-band)

Moreover, without any residual topological principality or exactness hypothesis, for
every $\Omega\to G$, 

$$
\ell(A_\Omega,D)=
\begin{cases}
(0,0,0,0,0), & G\text{ is finite}, \\
(0,\tfrac12,0,\tfrac12,\tfrac12), & G\text{ is infinite and minimal}
, \\
(1,1,1,1,1), & G\text{ is topologically transitive but not minimal}.
\end{cases}
$$ (eq-dlc-five-prime-trichotomy)

In the three rows, respectively, every $A_\Omega$ is a full matrix algebra,
every $A_\Omega$ is simple and infinite-dimensional, or every $A_\Omega$ is
prime and nonsimple.
:::

:::{prf:proof}
Put $X=G^{(0)}$. Suppose first that $G$ is not topologically transitive.
Then there are disjoint nonempty invariant open subsets $U,V\subseteq X$.
For every twist $\Omega\to G$, extension by zero identifies 

$$
C_{\mathrm{r}}^*(G|_U;\Omega|_{G|_U}) \quad\text{and}\quad C_{\mathrm{r}
}^*(G|_V;\Omega|_{G|_V})
$$

with nonzero orthogonal ideals of $A_\Omega$. Hence no $A_\Omega$ is prime.
This proves that either of (1) or (2) implies (4).

Conversely, suppose that $G$ is topologically transitive, fix a twist $
\Omega\to G$, and let $I,J\triangleleft A_\Omega$ be nonzero ideals. Since $
G $ is effective, Armstrong's twisted uniqueness theorem (Theorem 6.3 of {cite}`Armstrong2022`) gives the diagonal ideal-intersection
property. Thus 

$$
I\cap D=C_0(U),\qquad J\cap D=C_0(V)
$$

for nonempty open subsets $U,V\subseteq X$. These sets are invariant:
conjugating their functions by normalizers supported on open bisections
shows that membership is transported along every arrow of $G$. Topological
transitivity gives $U\cap V\neq\varnothing$, and hence 

$$
0\neq C_0(U\cap V)\subseteq I\cap J.
$$

Therefore $A_\Omega$ is prime. Since $\Omega$ was arbitrary, this proves 
(4)$\Rightarrow$(3), and the remaining implications are
immediate.

For every prime $C^*$-algebra $B$, the space $\operatorname{Prim}(B)$ is topologically
irreducible. For an ideal $I\triangleleft B$, put 

$$
\mathcal{O}_I=\{P\in\operatorname{Prim}(B):I\nsubseteq P\}.
$$

If $I$ and $J$ are nonzero, primeness gives $I\cap J\neq0$, and the
corresponding basic open sets satisfy 

$$
\mathcal{O}_I\cap\mathcal{O}_J=\mathcal{O}_{I\cap J}\neq\varnothing.
$$

Thus any two primitive ideals are adjacent and the connecting order is at
most one. {prf:ref}`cor-dlc-five-universal-first-level` gives 
{eq}`eq-dlc-five-prime-first-band`.

Armstrong's twisted simplicity theorem (Corollary 6.9 of {cite}`Armstrong2022`) says, simultaneously for every twist,
that $A_\Omega$ is simple exactly when $G$ is minimal. If $G$ is finite,
effectiveness and topological transitivity make it the finite transitive
principal groupoid, so every $A_\Omega$ is a full matrix algebra. If $G$ is
minimal and infinite, every $A_\Omega$ is simple and infinite-dimensional.
Indeed, finite-dimensionality of one $A_\Omega$ would force its diagonal $
C(X)$, and hence $X$, to be finite. Then étaleness makes $G$ discrete
and effectiveness makes it principal, so $G$ is finite. {prf:ref}`cor-dlc-five-finite-hausdorff-primitive`, proved independently below, gives the first two rows of 
{eq}`eq-dlc-five-prime-trichotomy`.

If $G$ is not minimal, every $A_\Omega$ is prime and nonsimple. The prime
nonsimple theorem (Theorem 7.9 of {cite}`LupiniNormalizer2026`) gives
diagonal APE for $(A_\Omega,D)$ without exactness or residual topological
principality. {prf:ref}`cor-dlc-five-diagonal-ape-endpoint-collapse`,
proved independently below from the APE reductions, bounds
all entries of the dynamical length from below by one, while 
{eq}`eq-dlc-five-prime-first-band` bounds all five entries above by one. This
proves the final row of {eq}`eq-dlc-five-prime-trichotomy`.
:::

:::{prf:remark} Remark 4.11 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-connecting-order-primeness-and-twist-rigidity

The first-band conclusion above uses only primeness, through irreducibility
of the primitive spectrum; it does not require a generic primitive ideal.
Separability remains part of the proposition because the present Cartan
reconstruction and length framework uses a second-countable Weyl groupoid.
The prime–topological-transitivity equivalence remains valid under any
hypotheses that supply the twisted diagonal ideal-intersection property.
:::

:::{prf:corollary} Operator-algebraic zero-derivation fibre, Corollary 4.12 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-zero-derivation-structural

Let $(A,D)$ be a separable unital
Cartan pair. Then $\ell_{\mathrm{aut}}(A)=0$ if and only if there is a
decomposition 

$$
A=C\oplus A_1\oplus\cdots\oplus A_m,
$$ (eq-dlc-five-zero-derivation-ape-decomposition)

where $C$ has continuous trace and every $A_j$ is a simple unital
$C^*$-algebra. Here $C$ may be zero and $m$ may be zero. In this case 

$$
\ell(A,D)=
\begin{cases}
(0,0,0,0,0), & \text{if every $A_j$ is a matrix algebra}, \\
(0,\tfrac12,0,\tfrac12,\tfrac12), & \text{if some $A_j$ is
infinite-dimensional}.
\end{cases}
$$ (eq-dlc-five-zero-derivation-structural-dichotomy)

Equivalently, the two cases are distinguished by whether or not $A$ has
continuous trace. In particular, a type I Cartan pair cannot have the
basic-half dynamical length.
:::

:::{prf:proof}
By the normalization of derivation length, $\ell_{\mathrm{aut}}(A)=0$ means
that every bounded $*$-derivation of $A$ is inner. The Akemann–Pedersen
decomposition theorem (Theorem 3.9 and Corollary 3.10 of {cite}`AkemannPedersen1979`) characterizes this condition by a decomposition of $A$
as the direct sum of a continuous-trace algebra and a $c_0$-direct sum of
simple $C^*$-algebras. Since $A$ is unital, that $c_0$-sum is finite and each
of its nonzero summands is unital. This gives exactly 
{eq}`eq-dlc-five-zero-derivation-ape-decomposition`, and the converse is part
of the same theorem.

{prf:ref}`cor-dlc-five-exact-absolute-small-fibres` now leaves exactly the
zero and basic-half dynamical lengths. A finite direct sum has continuous
trace exactly when all its direct summands do. Moreover, a simple unital
continuous-trace $C^*$-algebra is a matrix algebra. Therefore 
{eq}`eq-dlc-five-zero-derivation-ape-decomposition` has continuous trace
exactly when every $A_j$ is a matrix algebra. The zero-fibre equivalence 
{eq}`eq-dlc-five-exact-zero-fibre` proves 
{eq}`eq-dlc-five-zero-derivation-structural-dichotomy`. Finally, if $A$ is type
I, then every simple unital summand $A_j$ is a matrix algebra, so the basic
half alternative is impossible.
:::

:::{prf:theorem} Twist-uniform geometric zero-derivation theorem, Theorem 4.13 of {cite}`LupiniCartanLength2026`
:label: thm-dlc-five-universal-zero-derivation-geometry

Let $G$ be a locally
compact Polish effective étale groupoid with compact unit space $X$. For
each twist $\Sigma\to G$, put 

$$
A_\Sigma=C_{\mathrm{r}}^*(G;\Sigma),\qquad D=C(X).
$$

The following conditions are equivalent:

1. $\ell_{\mathrm{aut}}(A_\Sigma)=0$ for some twist $\Sigma\to G$;
2. $\ell_{\mathrm{aut}}(A_\Sigma)=0$ for every twist $\Sigma\to G$;
3. there is a finite invariant clopen decomposition
   
   
   $$
   X=P\sqcup M_1\sqcup\cdots\sqcup M_k
   $$ (eq-dlc-five-universal-zero-derivation-decomposition)
   
   
   such that $G|_P$ is proper and principal and every $G|_{M_j}$ is minimal.

Here $P$ is allowed to be empty and $k$ is allowed to be zero. Thus
vanishing of the absolute derivation length depends only on the underlying
groupoid, not on the twist.
:::

We call a decomposition as in {eq}`eq-dlc-five-universal-zero-derivation-decomposition` a *zero-derivation decomposition* of $G$.

:::{prf:proof}

Assume that $\ell_{\mathrm{aut}}(A_\Sigma)=0$ for one twist and abbreviate $
A=A_\Sigma$. {prf:ref}`cor-dlc-five-zero-derivation-structural` gives 

$$
A=C\oplus A_1\oplus\cdots\oplus A_k,
$$ (eq-dlc-five-universal-zero-derivation-ape)

where $C$ has continuous trace and every $A_j$ is simple and unital. Let $
e_0,e_1,\ldots,e_k$ be the central units of the nonzero summands. Since $D$
is a masa, $Z(A)\subseteq D$, so $e_j=1_{U_j}$ for clopen sets $U_j\subseteq
X$.

Each $U_j$ is invariant. Indeed, if $\gamma\in G$ and $\xi$ is a local
section of the Fell line bundle, supported on a bisection and nonzero at $
\gamma$, then centrality gives 

$$
e_j(r(\gamma))\xi(\gamma) =(e_j\xi)(\gamma) =(\xi e_j)(\gamma)
=\xi(\gamma)e_j(s(\gamma)).
$$

Thus $e_j(r(\gamma))=e_j(s(\gamma))$. Consequently 
{eq}`eq-dlc-five-universal-zero-derivation-ape` is the direct-sum decomposition
into the reduced twisted algebras of the clopen reductions.

Suppose that $C\neq0$. The compression $(C,e_0D)$ is again a Cartan pair.
Renault's continuous-trace Cartan theorem gives the unique-extension
property for $e_0D\subseteq C$ (Proposition 6.1 of {cite}`Renault2008`).
For a canonical diagonal this property is equivalent to principality of its
Weyl groupoid (Proposition 5.11 of {cite}`Renault2008`); hence $G|_{U_0}$
is principal. Moreover, $C$ is nuclear, so Takeishi's theorem makes $
G|_{U_0} $ amenable (Theorem 5.4 of {cite}`Takeishi2014`). Full and
reduced twisted algebras consequently agree (Theorem 1 of {cite}`SimsWilliams2013`), and the continuous-trace converse for principal
twisted groupoids makes $G|_{U_0}$ proper (Theorem 4.3 of {cite}`MuhlyWilliams1992`).

For $j\geq1$, simplicity of $A_j$ implies that $G|_{U_j}$ is minimal.
Indeed, a nonempty proper invariant open set $V\subsetneq U_j$ would give
the nonzero ideal $C_{\mathrm{r}}^*(G|_V;\Sigma|_{G|_V})$; its intersection
with the diagonal is $C_0(V)$, so it is proper. We have therefore obtained 
{eq}`eq-dlc-five-universal-zero-derivation-decomposition`, with $P=U_0$ when $
C\neq0$ and $P=\varnothing$ when $C=0$, and with $M_j=U_j$. This proves 
(1)$\Rightarrow$(3).

Conversely, suppose that 
{eq}`eq-dlc-five-universal-zero-derivation-decomposition` holds and let $
\Omega\to G$ be any twist. The proper principal reduction $G|_P$ is
topologically amenable and hence measurewise amenable
(Corollary 2.1.17, Definition 2.2.8 and Proposition 3.3.5 of {cite}`AnantharamanDelarocheRenault2000`).
Its full and reduced twisted algebras therefore agree
(Theorem 1 of {cite}`SimsWilliams2013`); its reduced twisted algebra has
continuous trace by Theorem 4.2 of {cite}`MuhlyWilliams1992`. Every $
G|_{M_j}$ is effective, because $M_j$ is open, and is minimal by hypothesis.
Armstrong's twisted simplicity theorem therefore makes $C_{\mathrm{r}
}^*(G|_{M_j};\Omega|_{G|_{M_j}})$ simple (Corollary 6.9 of {cite}`Armstrong2022`); it is unital because $M_j$ is compact.
Hence 

$$
C_{\mathrm{r}}^*(G;\Omega) \cong C_{\mathrm{r}}^*(G|_P;\Omega|_{G|_P})
\oplus \bigoplus_{j=1}^{k} C_{\mathrm{r}}^*(G|_{M_j};\Omega|_{G|_{M_j}})
$$

is a finite direct sum of a continuous-trace algebra and simple unital
algebras. {prf:ref}`cor-dlc-five-zero-derivation-structural` gives $\ell_{
\mathrm{aut}}(C_{\mathrm{r}}^*(G;\Omega))=0$. Since $\Omega$ was arbitrary,
this proves (3)$\Rightarrow$(2); the remaining implication
is immediate.
:::

:::{prf:corollary} Geometric formulas and twist rigidity, Corollary 4.14 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-zero-derivation-twist-rigidity

Retain the hypotheses of
{prf:ref}`thm-dlc-five-universal-zero-derivation-geometry`, and write 

$$
\ell(A_\Sigma,D)=(\rho,\tau,d_\Sigma,p_\Sigma,q_\Sigma)
$$

for the dynamical length of the Cartan pair $(A_\Sigma,D)$, where 

$$
d_\Sigma=\ell_{\mathrm{aut}}(A_\Sigma),\qquad p_\Sigma=\ell_{\mathrm{Aut}
}(A_\Sigma|D),\qquad q_\Sigma=\ell_{\mathrm{Aut}}(A_\Sigma).
$$

Then 

$$
d_\Sigma=
\begin{cases}
0, & \text{if a zero-derivation decomposition exists},
\\
1, & \text{if $\rho=0$ and no zero-derivation decomposition exists}, \\
\rho, & \text{if $\rho>0$}.
\end{cases}
$$ (eq-dlc-five-geometric-derivation-formula)

In particular, 

$$
\rho<d_\Sigma \quad\Longleftrightarrow\quad \rho=0\ \text{and no zero-derivation decomposition exists}.
$$ (eq-dlc-five-geometric-derivation-gap)

Moreover, 

$$
q_\Sigma=\max\{d_\Sigma,\tau\}.
$$ (eq-dlc-five-geometric-absolute-automorphism-formula)

Thus the four entries of the dynamical length other than $p_\Sigma$, 

$$
(\rho,\tau,d_\Sigma,q_\Sigma)
$$ (eq-dlc-five-four-twist-independent-coordinates)

depend only on $G$.

For every twist $\Sigma\to G$, 

$$
\begin{aligned}
q_\Sigma=0 &\quad\Longleftrightarrow\quad G\text{ is proper and principal},
\end{aligned}
$$ (eq-dlc-five-geometric-q-zero)

$$
\begin{aligned}
q_\Sigma=\tfrac12 &\quad\Longleftrightarrow\quad 
\text{a zero-derivation decomposition exists and }G
\text{ is not proper and principal}.
\end{aligned}
$$ (eq-dlc-five-geometric-q-half)

Equivalently, 

$$
C_{\mathrm{r}}^*(G;\Omega)\text{ has continuous trace for some twist }
\Omega\to G \quad\Longleftrightarrow\quad G\text{ is proper and principal} \\
\quad\Longleftrightarrow\quad C_{\mathrm{r}}^*(G;\Omega)\text{ has
continuous trace for every twist } \Omega.
$$ (eq-dlc-five-continuous-trace-twist-independence)

When {eq}`eq-dlc-five-universal-zero-derivation-decomposition` exists, every
associated Cartan pair has 

$$
\ell(A_\Sigma,D)=
\begin{cases}
(0,0,0,0,0), & G\text{ is proper and principal}, \\
(0,\tfrac12,0,\tfrac12,\tfrac12), & G\text{ is not proper and
principal}.
\end{cases}
$$ (eq-dlc-five-geometric-zero-derivation-tuples)

The invariant clopen partition in
{prf:ref}`thm-dlc-five-universal-zero-derivation-geometry` works
simultaneously for every twist. It supplies common indexing for the
resulting decompositions, but no canonical isomorphisms between
corresponding summands are asserted.

Only $p_\Sigma$ can depend on the twist. Its only possible twist-sensitive
sheet is 

$$
\begin{array}{c|c}
(\tau,d_\Sigma,q_\Sigma) & p_\Sigma \\ \hline
(0,1,1) & 0\ \text{or}\ \tfrac12.
\end{array}
$$ (eq-dlc-five-only-twist-sensitive-sheets)

Outside this sheet one has $p_\Sigma=\tau$. In particular, the dynamical
length is twist-independent whenever $\tau>0$, and also when $\tau=0$ and 
{eq}`eq-dlc-five-universal-zero-derivation-decomposition` exists. All
strict comparisons in {prf:ref}`cor-dlc-five-universal-maximum-gap-loci`
and {prf:ref}`cor-dlc-five-endpoint-bands-order-loci` are therefore
twist-independent, except possibly $\tau<p_\Sigma$ on the displayed sheet.
If $d_\Sigma<q_\Sigma$, then
$p_\Omega=\tau=q_\Omega$ for every twist $\Omega$. The endpoint bands,
interpreted through the Cartan dictionary, likewise make the zero, one, and
above-one phases of both the relative and absolute derivation lengths
twist-independent.
:::

:::{prf:proof}
The derivation alternative in Theorem 5.10 of {cite}`LupiniNormalizer2026`, together with the twisted dictionary,
says that either $d_\Sigma=\rho$ or $(\rho,d_\Sigma)=(0,1)$. The preceding
theorem decides which alternative occurs when $\rho=0$, proving 
{eq}`eq-dlc-five-geometric-derivation-formula` and 
{eq}`eq-dlc-five-geometric-derivation-gap`. Formula 
{eq}`eq-dlc-five-geometric-absolute-automorphism-formula` is {prf:ref}`cor-dlc-five-universal-maximum-gap-loci`, so the four entries in 
{eq}`eq-dlc-five-four-twist-independent-coordinates` are twist-independent.

By {prf:ref}`cor-dlc-five-exact-absolute-small-fibres`, $q_\Sigma=0$ exactly
when $C_{\mathrm{r}}^*(G;\Sigma)$ has continuous trace. In that case, the
Renault–Takeishi–Muhly–Williams argument in the proof of the preceding
theorem, applied with the whole algebra as its continuous-trace summand,
shows that $G$ is proper and principal. Conversely, if $G$ is proper and
principal, then it is topologically and measurewise amenable
(Corollary 2.1.17, Definition 2.2.8 and Proposition 3.3.5 of {cite}`AnantharamanDelarocheRenault2000`),
so full and reduced twisted algebras agree
(Theorem 1 of {cite}`SimsWilliams2013`); then (Theorem 4.2 of {cite}`MuhlyWilliams1992`) makes the reduced algebra of every twist continuous
trace. This proves {eq}`eq-dlc-five-geometric-q-zero` and 
{eq}`eq-dlc-five-continuous-trace-twist-independence`.

If $d_\Sigma=0$, the absolute small-fibre theorem leaves only $q_\Sigma=0$
and $q_\Sigma=\tfrac12$. Combining the geometric characterization of $
d_\Sigma=0$ with {eq}`eq-dlc-five-geometric-q-zero` proves 
{eq}`eq-dlc-five-geometric-q-half`; the dynamical lengths are then 
{eq}`eq-dlc-five-geometric-zero-derivation-tuples`. Finally, inspection of the
low table {eq}`eq-dlc-five-length-complete-low-table` and the identity $
p_\Sigma=\tau$ for $\tau>0$ in {eq}`eq-dlc-twisted-setwise-pointwise-lengths`
gives exactly {eq}`eq-dlc-five-only-twist-sensitive-sheets`. The preceding
theorem supplies the common invariant partition, while {prf:ref}`cor-dlc-five-zero-derivation-structural` identifies the corresponding
algebraic decompositions for each twist. The remaining family assertions follow
from the independence of these four entries and from 
{eq}`eq-dlc-five-exact-absolute-join-gap`– {eq}`eq-dlc-five-exact-circle-join-gap`
; for $p_\Sigma<q_\Sigma$, note that outside the sheet 
{eq}`eq-dlc-five-only-twist-sensitive-sheets` this condition is $\tau<q_\Sigma$
, while on that sheet it always holds.
:::

:::{prf:corollary} LogicArtificialis, Corollary 4.14 of {cite}`LupiniCartanLength2026`
:label: cor-la-dlc-twist-rigidity

Let $G$ be an effective locally compact Polish étale groupoid with compact unit
space, and for a twist $\Sigma\to G$ write
$\ell(C^*_{\mathrm r}(G;\Sigma),C(G^{(0)}))=(\rho,\tau,d_\Sigma,p_\Sigma,q_\Sigma)$.
Then $d_\Sigma$ and $q_\Sigma=\max\{d_\Sigma,\tau\}$ do not depend on $\Sigma$, so
the four coordinates $(\rho,\tau,d_\Sigma,q_\Sigma)$ depend only on $G$. The
coordinate $p_\Sigma$ equals $\tau$ unless $(\tau,d_\Sigma,q_\Sigma)=(0,1,1)$, in
which case it is $0$ or $\tfrac12$. Moreover $C^*_{\mathrm r}(G;\Sigma)$ has
continuous trace for some twist if and only if $G$ is proper and principal, if and
only if it has continuous trace for every twist
(Corollary 4.14 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
These are the assertions
{eq}`eq-dlc-five-geometric-absolute-automorphism-formula`,
{eq}`eq-dlc-five-four-twist-independent-coordinates`,
{eq}`eq-dlc-five-only-twist-sensitive-sheets` and
{eq}`eq-dlc-five-continuous-trace-twist-independence` of
{prf:ref}`cor-dlc-five-zero-derivation-twist-rigidity`, together with the
statement there that $p_\Sigma=\tau$ outside the displayed sheet.
:::

*Proof summary.* When the derivation length is $0$, the groupoid splits into
a proper principal part and finitely many minimal parts on which every twisted
algebra is simple and unital, and this geometric decomposition does not refer to
the twist; when it is positive, the comparison theorem expresses it through $\rho$.
Proper principal groupoids are amenable, so full and reduced twisted algebras
agree and have continuous trace, while continuous trace forces properness. The
remaining coordinates are then read off the list in
{prf:ref}`thm-la-dlc-comparison`(4).

(sec-dlc-compactness-and-finite-dimensional-consequences)=
### Compactness and finite-dimensional consequences

:::{prf:corollary} Compact effective groupoids, Corollary 4.15 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-compact-effective-classification

Let $G$ be a compact Polish
effective étale groupoid. Then 

$$
\ell_{\mathrm{b}}^1(G;\mathbb{R})=\ell^1(G;\mathbb{R}) =\ell^1(G;\mathbb{T}
)=0.
$$ (eq-dlc-five-compact-effective-cohomological-zero)

Moreover, for every twist $\Sigma\to G$, put 

$$
A_\Sigma=C_{\mathrm{r}}^*(G;\Sigma),\qquad D=C(G^{(0)}).
$$

Then 

$$
\ell(A_\Sigma,D)=
\begin{cases}
(0,0,0,0,0), & G\text{ is principal}, \\
(0,0,1,0,1)\ \text{or}\ (0,0,1,\tfrac12,1), & G\text{ is not principal}.
\end{cases}
$$ (eq-dlc-five-compact-effective-classification)

Both values of the setwise relative automorphism entry in the nonprincipal
case occur already for untwisted compact examples; see {prf:ref}`thm-dlc-five-small-value-realization-rigidity`.
:::

:::{prf:proof}
The source map of a compact étale groupoid is a proper local
homeomorphism, hence a finite covering map. Its fibres are therefore finite
and their cardinalities are locally constant. If $c\in Z^1(G;\mathbb{R})$,
define 

$$
f(x)=-\frac{1}{|s^{-1}(x)|} \sum_{\gamma\in s^{-1}(x)}c(\gamma).
$$

This is continuous. If $\eta\in G$, right multiplication by $\eta$ bijects $
s^{-1}(r(\eta))$ with $s^{-1}(s(\eta))$, and the cocycle identity gives 

$$
c(\eta)=f(r(\eta))-f(s(\eta)).
$$

Thus every real cocycle is a coboundary. Since $G$ is compact, every real
cocycle is bounded, so the bounded-real and ordinary real cohomological
lengths both vanish. The real coboundary range is uniformly closed, and Theorem 3.22 of {cite}`LupiniGroupoidLength2026`,
together with equality of the compact-open and uniform topologies on a
compact groupoid, gives $\ell^1(G;\mathbb{T})=0$.

Fix a twist $\Sigma\to G$. If $G$ is principal, then it is proper, so 
{eq}`eq-dlc-five-geometric-zero-derivation-tuples` gives zero dynamical length.
Suppose that $G$ is not principal. We claim that 
{eq}`eq-dlc-five-universal-zero-derivation-decomposition` cannot exist. Indeed,
every reduction appearing there is compact. On a minimal reduction $G|_{M_j}$
, every orbit is finite and closed. Minimality therefore makes $M_j$ one
finite orbit. Effectiveness passes to every open, in particular every clopen
invariant, reduction. Thus $G|_{M_j}$ is a discrete effective groupoid, so
its isotropy is trivial and it is principal. The reduction over $P$ is
principal by definition. The decomposition would consequently make all of $G$
principal, a contradiction.

Formula {eq}`eq-dlc-five-geometric-derivation-formula` gives $\ell_{\mathrm{aut}
}(A_\Sigma)=1$, and {eq}`eq-dlc-five-geometric-absolute-automorphism-formula`
gives $\ell_{\mathrm{Aut}}(A_\Sigma)=1$. The first row of 
{eq}`eq-dlc-five-length-complete-low-table` leaves exactly the two displayed
possibilities for the setwise relative automorphism length.
:::

:::{prf:corollary} Twist-uniform finite-dimensionality, Corollary 4.16 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-finite-dimensional-twist-rigidity

Let $G$ be a locally
compact Polish effective étale groupoid with compact unit space $X$. For
every twist $\Omega\to G$, put 

$$
A_\Omega=C_{\mathrm{r}}^*(G;\Omega),\qquad D=C(X).
$$

The following conditions are equivalent:

1. $A_\Omega$ is finite-dimensional for some twist $\Omega\to G$;
2. $A_\Omega$ is finite-dimensional for every twist $\Omega\to G$;
3. $D$ is finite-dimensional;
4. $X$ is finite;
5. $G$ is finite.

When these conditions hold, $G$ is principal. If $\mathcal{O}_1,\ldots,
\mathcal{O}_m$ are its orbits, then, for every twist $\Omega\to G$, 

$$
A_\Omega\cong \bigoplus_{j=1}^{m}M_{|\mathcal{O}_j|}(\mathbb{C}).
$$ (eq-dlc-five-finite-dimensional-orbit-blocks)

Thus all the algebras $A_\Omega$ are noncanonically isomorphic, and every
associated Cartan pair has zero dynamical length.
:::

:::{prf:proof}

If $A_\Omega$ is finite-dimensional for one twist, then its $C^*$-subalgebra $
D=C(X)$ is finite-dimensional, so $X$ is finite. Conversely,
finite-dimensionality of $C(X)$ is equivalent to finiteness of $X$.

Suppose that $X$ is finite. It is then discrete. If $\gamma\in G$ and $B$ is
an open bisection containing $\gamma$, then 

$$
B\cap s^{-1}(\{s(\gamma)\})=\{\gamma\},
$$

so every arrow is open and $G$ is discrete. Effectiveness therefore forces
every isotropy group to be trivial, and $G$ is principal. The map $
(r,s):G\to X\times X$ is consequently injective, so $G$ is finite. The
converse implication from finiteness of $G$ to finiteness of $X$ is
immediate.

If $G$ is finite, then the compactly supported section space of the Fell
line bundle of any twist is finite-dimensional and hence already complete.
Thus every $A_\Omega$ is finite-dimensional. Finally, decompose $G$ over its
finitely many orbits. Each reduction $G|_{\mathcal{O}_j}$ is effective and
minimal, so 

$$
C_{\mathrm{r}}^*(G|_{\mathcal{O}_j}; \Omega|_{G|_{\mathcal{O}_j}})
$$

is a finite-dimensional simple $C^*$-algebra by Corollary 6.9 of {cite}`Armstrong2022`. Write it as $M_n(\mathbb{C})$. Its
canonical masa is $C(\mathcal{O}_j)$; since a masa in $M_n(\mathbb{C})$ has
dimension $n$, one has $n=|\mathcal{O}_j|$. This proves 
{eq}`eq-dlc-five-finite-dimensional-orbit-blocks`. Since the finite groupoid $G$
is compact and principal, {prf:ref}`cor-dlc-five-compact-effective-classification` gives zero dynamical length to
every associated Cartan pair.
:::

:::{prf:corollary} Twist-uniform finite Hausdorff primitive spectrum, Corollary 4.17 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-finite-hausdorff-primitive

Let $(A,D)$ be a separable unital
Cartan pair with Weyl twist $\Sigma\to G$, and suppose that $\operatorname{Prim}(A)$
is finite and Hausdorff. For every twist $\Omega\to G$, put $A_\Omega=C_{
\mathrm{r}}^*(G;\Omega)$. Then $\operatorname{Prim}(A_\Omega)$ is finite and
Hausdorff and 

$$
|\operatorname{Prim}(A_\Omega)|=|\operatorname{Prim}(A)|
$$ (eq-dlc-five-finite-primitive-cardinality)

for every twist $\Omega\to G$. These primitive spectra are indexed by the
same finite invariant clopen family of minimal reductions of $G$.

Moreover, the following conditions are equivalent:

1. $A_\Omega$ is type I for some twist $\Omega\to G$;
2. $A_\Omega$ is type I for every twist $\Omega\to G$;
3. $A_\Omega$ is finite-dimensional for some twist $\Omega\to G$;
4. $A_\Omega$ is finite-dimensional for every twist $\Omega\to G$;
5. $G$ is finite.

When these conditions hold, $A_\Omega\cong A$ for every twist $\Omega\to G$,
although no canonical isomorphism is asserted. For every twist $\Omega\to G$
, 

$$
\ell(A_\Omega,D)=
\begin{cases}
(0,0,0,0,0), & A\text{ is finite-dimensional}, \\
(0,\tfrac12,0,\tfrac12,\tfrac12), & A\text{ is infinite-dimensional}
.
\end{cases}
$$ (eq-dlc-five-finite-hausdorff-primitive-dichotomy)

In particular, if $A$ is an infinite-dimensional simple separable unital
$C^*$-algebra and $D$ is a Cartan subalgebra, then $(A,D)$ has the basic-half
dynamical length. Moreover, for its Weyl groupoid $G$ and every twist $
\Omega\to G$, the algebra $C_{\mathrm{r}}^*(G;\Omega)$ has one-point
primitive spectrum, and its associated Cartan pair has the same dynamical
length.
:::

:::{prf:proof}
Since $\operatorname{Prim}(A)$ is finite and Hausdorff, it is discrete. Its clopen
singleton sets give a finite central decomposition 

$$
A=A_1\oplus\cdots\oplus A_m
$$

into simple unital $C^*$-algebras. Let $e_j$ be the central unit of $A_j$.
Since $D$ is a masa, $e_j\in D$, so $e_j=1_{U_j}$ for a clopen subset $
U_j\subseteq G^{(0)}$. As in the proof of {prf:ref}`thm-dlc-five-universal-zero-derivation-geometry`, centrality gives 

$$
e_j(r(\gamma))\xi(\gamma)=\xi(\gamma)e_j(s(\gamma))
$$

for every $\gamma\in G$ and every local Fell-line-bundle section $\xi$
nonzero at $\gamma$. Hence $U_j$ is invariant, and 

$$
A_j\cong C_{\mathrm{r}}^*(G|_{U_j};\Sigma|_{G|_{U_j}}).
$$

Simplicity of $A_j$ implies that $G|_{U_j}$ is minimal: a nonempty proper
invariant open subset would give a nonzero proper ideal whose intersection
with the diagonal is the corresponding nonzero proper ideal of $C(U_j)$.

Let $\Omega\to G$ be arbitrary. Each $G|_{U_j}$ is effective and minimal, so
the twisted simplicity theorem (Corollary 6.9 of {cite}`Armstrong2022`) makes 

$$
C_{\mathrm{r}}^*(G|_{U_j};\Omega|_{G|_{U_j}})
$$

simple and unital. Hence 

$$
A_\Omega\cong\bigoplus_{j=1}^{m} C_{\mathrm{r}}^*(G|_{U_j};
\Omega|_{G|_{U_j}})
$$

has a finite discrete, and therefore Hausdorff, primitive spectrum. There
are exactly $m$ simple summands, so $|\operatorname{Prim}(A_\Omega)|=m=|\operatorname{Prim}
(A)|$, and the summands are indexed by the same reductions $
G|_{U_1},\ldots,G|_{U_m}$. This proves 
{eq}`eq-dlc-five-finite-primitive-cardinality` and the indexing assertion.

For each $\Omega$, the preceding decomposition writes $A_\Omega$ as a finite
direct sum of simple unital $C^*$-algebras. Such a direct sum is type I exactly
when each summand is type I, and every simple unital type I $C^*$-algebra is a
matrix algebra. Hence $A_\Omega$ is type I exactly when it is
finite-dimensional. {prf:ref}`cor-dlc-five-finite-dimensional-twist-rigidity`
now gives the five equivalences above and the asserted noncanonical
isomorphisms.

Finally, each $A_\Omega$ is a finite direct sum of simple unital algebras,
so {prf:ref}`cor-dlc-five-zero-derivation-structural` gives $\ell_{\mathrm{
aut}}(A_\Omega)=0$ and selects zero dynamical length exactly in the
finite-dimensional case; otherwise it selects the basic-half dynamical
length.
:::

:::{prf:corollary} Finite-component compact rigidity, Corollary 4.18 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-compact-finite-component-rigidity

Let $G$ be a compact
Polish effective étale groupoid, and suppose that $G^{(0)}$ has only
finitely many connected components. For a twist $\Sigma\to G$, put $
A_\Sigma=C_{\mathrm{r}}^*(G;\Sigma)$ and $D=C(G^{(0)})$. Then, for every
such twist, 

$$
\ell(A_\Sigma,D)=
\begin{cases}
(0,0,0,0,0), & G\text{ is principal}, \\
(0,0,1,0,1), & G\text{ is not principal}.
\end{cases}
$$ (eq-dlc-five-compact-finite-component-dichotomy)

Moreover, $G$ has only finitely many full open bisections. Consequently the
topological full group $[[G]]$ is finite and, for every twist $\Sigma\to G$,
its liftable topological full group $[[G]]_\Sigma$ is finite. Equivalently,
for every twist $\Sigma\to G$, the group 

$$
\operatorname{Inn}(A_\Sigma|D)/ \operatorname{Inn}^{D}(A_\Sigma) \cong [[G]]_\Sigma
$$ (eq-dlc-five-compact-finite-component-inner-quotient)

is finite. Thus the alternative with setwise relative automorphism entry $
\tfrac12$ in {prf:ref}`cor-dlc-five-compact-effective-classification`
requires infinitely many connected components of the unit space.
:::

:::{prf:proof}
Put $X=G^{(0)}$. Fix a twist $\Sigma\to G$, and put $A=C_{\mathrm{r}
}^*(G;\Sigma)$. {prf:ref}`cor-dlc-five-compact-effective-classification`
already gives three vanishing cohomological lengths and leaves only the
setwise relative automorphism length to determine. The source map $s:G\to X$
is a finite covering. Write 

$$
X=C_1\sqcup\cdots\sqcup C_m
$$

for its connected-component decomposition; the sets $C_j$ are clopen. A
continuous section of $s:s^{-1}(C_j)\to C_j$ is determined by its value at
one point of $C_j$: the coincidence set of two sections is both open and
closed. Since the source fibre over that point is finite, there are only
finitely many sections over $C_j$, and hence only finitely many global
sections of $s$. Every full open bisection determines such a section and is
compact because $X$ is compact. It follows that the collection of full open
bisections is finite. Hence $[[G]]$ is finite, and so is its subgroup $
[[G]]_\Sigma$ for every twist. The quotient assertion follows from the
inner Weyl exact sequence of {prf:ref}`prop-dlc-twisted-weyl-extensions`
(2) and the identification $B^1(G;\mathbb{T})\cong\operatorname{Inn}^{D}(A)$.

Since $\ell^1(G;\mathbb{T})=0$, the subgroup $B^1(G;\mathbb{T})$ is closed
in $Z^1(G;\mathbb{T})$. The topological isomorphism of {prf:ref}`prop-dlc-cohomological-circle`(3) therefore identifies $\operatorname{Inn}^{D}(A)$ with
a closed subgroup of $\operatorname{Aut}^{D}(A)$. The latter is closed in $\operatorname{Aut}
(A|D)$ for the point-norm topology. Under the twisted Weyl extension of
{prf:ref}`prop-dlc-twisted-weyl-extensions`(2), each sheet of $\operatorname{Inn}
(A|D)$ is a coset of $\operatorname{Inn}^{D}(A)$ and is hence closed in $\operatorname{Aut}
(A|D)$. There are only finitely many sheets, so their union is closed and $
\ell_{\mathrm{Aut}}(A|D)=0$. The asserted dichotomy now follows from
{prf:ref}`cor-dlc-five-compact-effective-classification`.
:::

:::{prf:proposition} Finite expectation modules characterize compactness, Proposition 4.19 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-five-finite-quasibasis-compactness

Let $(A,D)$ be a separable
unital Cartan pair, let $\Sigma\to G$ be its Weyl twist, and put $X=\widehat
D$. For every twist $\Omega\to G$, write 

$$
A_\Omega=C_{\mathrm{r}}^*(G;\Omega),\qquad E_\Omega:A_\Omega\to C(X)
$$

for the canonical expectation. The following conditions are equivalent:

1. $G$ is compact;
2. $L^2(A_\Omega,E_\Omega)$ is a finitely generated projective right 
   
   $
   C(X) $
   
   -module for some twist $\Omega\to G$;
3. $L^2(A_\Omega,E_\Omega)$ is a finitely generated projective right 
   
   $
   C(X) $
   
   -module for every twist $\Omega\to G$;
4. $E_\Omega$ admits a finite Watatani quasi-basis for some twist 
   
   $
   \Omega\to G$
   
   ;
5. $E_\Omega$ admits a finite Watatani quasi-basis for every twist 
   
   $
   \Omega\to G$
   
   .

When these conditions hold, the dynamical length of the Cartan pair
associated with every twist $\Omega\to G$ satisfies 

$$
\begin{aligned} G\text{ principal} &\quad\Longrightarrow\quad
\ell(A_\Omega,C(X))=(0,0,0,0,0),\\ G\text{ nonprincipal}
&\quad\Longrightarrow\quad \ell(A_\Omega,C(X))
=\bigl(0,0,1,\ell_{\mathrm{Aut}}(A_\Omega|C(X)),1\bigr). \end{aligned}
$$ (eq-dlc-five-finite-quasibasis-classification)

In the second case, $\ell_{\mathrm{Aut}}(A_\Omega|C(X))\in\{0,\tfrac12\}$.
If, in addition, $X$ has finitely many connected components, then $\ell_{
\mathrm{Aut}}(A_\Omega|C(X))=0$ for every twist $\Omega\to G$.
:::

:::{prf:proof}
If $\{(v_i,w_i)\}_{i=1}^{N}$ is a finite Watatani quasi-basis, then, on the
expectation Hilbert module, 

$$
1=\sum_{i=1}^{N}\theta_{v_i,w_i^*}, \qquad
\theta_{\xi,\eta}(z)=\xi\langle\eta,z\rangle.
$$

Thus the identity operator is compact, and the expectation Hilbert module is
finitely generated projective. Hence (4) implies (2) and 
(5) implies (3).

Assume (2), fix a twist $\Omega$ witnessing it, and let $
L_\Omega\to G$ be its Fell line bundle. Under the twisted groupoid
realization, the fibre of the expectation module at $x\in X$ is 

$$
L^2(A_\Omega,E_\Omega)\otimes_{C(X)}\mathbb{C}_x \cong\ell^2(G_x,L_\Omega).
$$

On $C_c(G,L_\Omega)$ the fibre inner product is 

$$
\langle\xi,\eta\rangle(x) =\sum_{\gamma\in G_x}
\langle\xi(\gamma),\eta(\gamma)\rangle_{(L_\Omega)_\gamma}.
$$

Consequently, 

$$
|G_x|=\dim\bigl( L^2(A_\Omega,E_\Omega)\otimes_{C(X)}\mathbb{C}_x \bigr).
$$

The rank function of a finitely generated projective $C(X)$-module is finite
and locally constant. Hence $x\mapsto|G_x|$ is finite and locally constant.

Fix $x\in X$, enumerate $G_x=\{\gamma_1,\ldots,\gamma_n\}$, and choose
pairwise disjoint bisection neighbourhoods of the $\gamma_j$. After
shrinking their common source neighbourhood inside a set on which the rank
is constantly $n$, these bisections exhaust every source fibre over that
neighbourhood. Thus $s:G\to X$ is a finite covering. Since $X$ is compact, $
G $ is compact. This proves (2)$\Rightarrow$(1).

Conversely, suppose that $G$ is compact and fix an arbitrary twist $
\Omega\to G$, with Fell line bundle $L_\Omega\to G$. Choose a finite open
cover $(U_i)_{i=1}^{N}$ of $G$ by bisections over which $L_\Omega$ admits
continuous unit sections. Choose a partition of unity $(h_i)_{i=1}^{N}$ on $
G $ subordinate to this cover, with $\operatorname{supp}(h_i)\subseteq U_i$, and let 
$u_i\in C_c(G,L_\Omega)$ be $h_i^{\tfrac12}$ times a unit section over $U_i$
, extended by zero.

For $a\in C_c(G,L_\Omega)$ and $\gamma\in G$, source injectivity of $U_i$
gives 

$$
\begin{aligned}
E_\Omega(u_i^*\ast a)(s(\gamma)) &=\sum_{\eta\in
G_{s(\gamma)}}u_i(\eta)^*a(\eta), \\
\bigl[u_i\ast E_\Omega(u_i^*\ast a)\bigr](\gamma) &=h_i(\gamma)a(\gamma).
\end{aligned}
$$

Summing over $i$ therefore gives 

$$
a=\sum_{i=1}^{N}u_iE_\Omega(u_i^*a).
$$

Taking adjoints yields the second quasi-basis identity 

$$
a=\sum_{i=1}^{N}E_\Omega(au_i)u_i^*.
$$

The identities extend from compactly supported sections to $A_\Omega$, so $
\{(u_i,u_i^*)\}_{i=1}^{N}$ is a finite Watatani quasi-basis. It is also a
finite Parseval frame for $L^2(A_\Omega,E_\Omega)$. Since $\Omega$ was
arbitrary, this proves (1)$\Rightarrow$(5) and (1)
$\Rightarrow$(3). The remaining formal implications prove the
equivalence.

Finally, compactness is a property of $G$, so {prf:ref}`cor-dlc-five-compact-effective-classification` and {prf:ref}`cor-dlc-five-compact-finite-component-rigidity`, applied to every twist $
\Omega\to G$, give the length assertions.
:::

:::{prf:remark} Remark 4.20 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-compactness-and-finite-dimensional-consequences

For canonical expectations of separable unital Cartan pairs, the preceding
proposition shows that finite projectivity of the expectation Hilbert module
and index-finite type in Watatani's sense (Definition 1.2.2 and p. 7 of {cite}`Watatani1990`) are equivalent. Mere finite Pimsner–Popa index does not in general
produce a finite quasi-basis: the flip expectation on $C(S^1)$ has
Pimsner–Popa index $2$ but no finite Watatani quasi-basis
(Example 3.3 of {cite}`FrankKirchberg1998`).
:::

(sec-dlc-multiplicity-and-borel-length-consequences)=
### Multiplicity and Borel-length consequences

:::{prf:corollary} Sharp multiplicity bounds, Corollary 4.21 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-sharp-multiplicity-bounds

Let $(A,D)$ be a separable
unital Cartan pair, and write
$\ell(A,D)=(L_1,\ldots,L_5)=(\rho,\tau,d,p,q)$. Then

$$
\max_{\xi\in\omega_1^{\mathrm{Ph}}}
\bigl|\{j\in\{1,\ldots,5\}:L_j=\xi\}\bigr|\geq2,
\qquad
\bigl|\{L_1,\ldots,L_5\}\bigr|\leq3.
$$ (eq-dlc-five-universal-double-multiplicity)

Both bounds are sharp, but no fixed pair of distinct coordinates agrees for
every separable unital Cartan pair.
:::

:::{prf:proof}
The low-value table in {prf:ref}`thm-dlc-five-length-comparison` and the
high-range equality {eq}`eq-dlc-five-length-high-chain` prove both
inequalities. The countable reflection pair in
{prf:ref}`thm-dlc-five-small-value-realization-rigidity` has dynamical length
$(0,0,1,\tfrac12,1)$, so both bounds are attained. For the last assertion,
the interval reflection, CAR, and countable reflection pairs give

$$
\begin{split}
R&=(0,0,1,0,1),\\
M&=(0,\tfrac12,0,\tfrac12,\tfrac12),\\
S&=(0,0,1,\tfrac12,1).
\end{split}
$$ (eq-dlc-five-fixed-pair-test-tuples)

The five coordinate columns of these three tuples are pairwise distinct.
This excludes every universal equality between a fixed pair of distinct
entries.
:::

The comparison theorem also determines the Borel lengths of the four
natural outer automorphism quotients.

:::{prf:corollary} Borel-length transfer, Corollary 4.22 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-length-borel-transfer

Let $\theta:\omega_1^{\mathrm{Ph}}\to
\omega_1^{\mathbf{\Delta}}$ denote the phantom-to-Borel transfer map
defined in {eq}`eq-dlc-part-two-delta-transfer`. Under the hypotheses and
notation of {prf:ref}`thm-dlc-five-length-comparison`, 

$$
\begin{aligned}
\ell_{\mathbf{\Delta}}\bigl(\operatorname{Out}^{D}(A)\bigr) &=\theta\bigl(
\ell^1(G;\mathbb{T})\bigr), \\
\ell_{\mathbf{\Delta}}\bigl(\operatorname{Out}(A\ddagger D)\bigr) &=\theta\bigl(
\ell^1(G;\mathbb{T})\bigr), \\
\ell_{\mathbf{\Delta}}\bigl(\operatorname{Out}(A|D)\bigr) &=\theta\bigl(\ell_{
\mathrm{Aut}}(A|D)\bigr), \\
\ell_{\mathbf{\Delta}}\bigl(\operatorname{Out}(A)\bigr) &=\theta\bigl(\ell_{
\mathrm{Aut}}(A)\bigr).
\end{aligned}
$$

The first two Borel lengths always agree, and the first three agree exactly
when the circle and setwise relative automorphism lengths agree. Their only
possible failure of equality is 

$$
\bigl(\ell^1(G;\mathbb{T}),\ell_{\mathrm{Aut}}(A|D)\bigr)=(0,\tfrac12).
$$

If $\ell^1(G;\mathbb{T})\geq1$, all four agree. For the trivial twist, the
first three agree exactly when either $\ell^1(G;\mathbb{T})>0$, or $\ell^1(G;
\mathbb{T})=0$ and $[[G]]$ is closed in $\operatorname{Aut}(G)$. In the six cases
with $\ell^1(G;\mathbb{T})\leq1$ listed in {prf:ref}`thm-dlc-five-length-comparison`(3), the transfer map is the identity, so the
corresponding Borel lengths equal the corresponding phantom lengths.

For a fixed effective groupoid $G$, write $A_\Sigma=C_{\mathrm{r}
}^*(G;\Sigma)$. The Borel lengths of $\operatorname{Out}^{D}(A_\Sigma)$, $\operatorname{Out}
(A_\Sigma\ddagger D)$, and $\operatorname{Out}(A_\Sigma)$ are independent of the
twist $\Sigma$. Only the Borel length of $\operatorname{Out}(A_\Sigma|D)$ can depend
on the twist, and such dependence is confined to the sheet 
{eq}`eq-dlc-five-only-twist-sensitive-sheets`. In particular, if $\ell^1(G;\mathbb{
T})\geq1$, this fourfold agreement holds simultaneously for every twist over 
$G$.
:::

:::{prf:proof}

(Lemma 2.1 of {cite}`LupiniGroupoidLength2026`),
applied to the four groups with a Polish cover, gives the displayed
formulas. {prf:ref}`thm-dlc-five-length-comparison` gives 

$$
\ell_{\mathrm{Ph}}(\operatorname{Out}(A\ddagger D))=\ell^1(G;\mathbb{T})
$$

and gives equality of the circle-valued cohomological, setwise relative
automorphism, and absolute automorphism lengths when the circle-valued
cohomological length is at least one. Equation 
{eq}`eq-dlc-five-only-twist-sensitive-sheets` gives the only possible failure for
the first three lengths, while 
{eq}`eq-dlc-effective-setwise-pointwise-exact-length` gives the stated
trivial-twist specialization. The transfer map is the identity on $[0,1]$ by 
Lemma 2.1 of {cite}`LupiniGroupoidLength2026`. The
first two Borel lengths are $\theta(\ell^1(G;\mathbb{T}))$, and the fourth
is twist-independent because the absolute automorphism length is
twist-independent by {prf:ref}`cor-dlc-five-zero-derivation-twist-rigidity`.
The only remaining length is the setwise relative automorphism length, whose
only possible twist-sensitive sheet is 
{eq}`eq-dlc-five-only-twist-sensitive-sheets`.
:::

(sec-dlc-residual-zero-sheets-and-localization)=
### Residual zero sheets and localization

The zero endpoint is especially rigid for residually topologically principal
groupoids. The next proposition also records the corresponding closed-sheet
phenomenon.

:::{prf:proposition} Compactness detection and the zero sheet, Proposition 4.23 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-principal-compactness-zero-sheet

Let $G$ be a residually
topologically principal locally compact Polish étale groupoid with
compact unit space. Then 

$$
\ell^1(G;\mathbb{R})=0 \quad\Longleftrightarrow\quad \ell^1(G;\mathbb{T})=0
\quad\Longleftrightarrow\quad G\text{ is compact}.
$$ (eq-dlc-principal-compactness-zero-sheet)

If these conditions hold, then $[[G]]$ is closed and discrete in $\operatorname{Aut}
(G)$. Consequently, for every twist $\Omega\to G$, the liftable topological
full group $[[G]]_\Omega$ is closed and discrete in $\operatorname{Aut}
(G)_{[\Omega]} $ for its canonical quotient Polish topology.
:::

:::{prf:proof}
Suppose first that $G$ is compact. Then $G$ is principal. Indeed, every
orbit is finite and closed; residual topological principality applied to the
closed invariant orbit says that its transitive reduction is topologically
principal, which forces its isotropy to be trivial. The source map is then a
finite-sheeted local homeomorphism, with locally constant fibre cardinality.
Averaging over source fibres defines a continuous projection onto $I_{
\mathbb{R}}$: 

$$
(Ef)(x)=\frac{1}{|s^{-1}(x)|} \sum_{\gamma\in s^{-1}(x)}f(r(\gamma)).
$$

Principality identifies $s^{-1}(x)$ with the orbit of $x$, so $Ef$ is
invariant, and 

$$
\|f-Ef\|_\infty\leq\|\partial f\|_\infty.
$$ (eq-dlc-compact-principal-averaging-bound)

Thus the injective coboundary operator 

$$
C(G^{(0)},\mathbb{R})/I_{\mathbb{R}}\longrightarrow Z^1(G;\mathbb{R})
$$

is bounded below. Its range is closed for the uniform topology, which is the
compact-open topology because $G$ is compact. Hence $\ell^1(G;\mathbb{R})=0$
, and Theorem 3.6 of {cite}`LupiniGroupoidLength2026`
gives $\ell^1(G;\mathbb{T})=0$.

Conversely, suppose that $G$ is noncompact. Apply Lemma 6.4 of {cite}`LupiniNormalizer2026` to obtain $f_n\in C(G^{(0)},[0,1])$ and $
\gamma_n\in G$ such that 

$$
f_n(s(\gamma_n))=1,\qquad f_n(r(\gamma_n))=0,\qquad \partial
f_n\longrightarrow0
$$

uniformly on compact subsets of $G$. Every invariant real function takes the
same value at the two endpoints of $\gamma_n$, and therefore 

$$
\operatorname{dist}_\infty(f_n,I_{\mathbb{R}})\geq\tfrac12.
$$

If the real coboundary group were closed, the continuous bijection from $
C(G^{(0)},\mathbb{R})/I_{\mathbb{R}}$ onto it would have continuous inverse
by the open mapping theorem for Polish groups, contradicting the preceding
two displays. Hence the ordinary real cohomological length is positive, and 
Theorem 3.6 of {cite}`LupiniGroupoidLength2026`
makes the circle-valued cohomological length positive as well. This proves 
{eq}`eq-dlc-principal-compactness-zero-sheet`.

It remains to prove the sheet assertion. Suppose that $G$ is compact, and
view $[[G]]$ through its faithful action on $X=G^{(0)}$. Let $h_n\in[{{[G]}}]$
converge to $h\in\operatorname{Homeo}(X)$. Write $h_n$ as the unit-space action of $
\Phi_{O_n}$. The relation 

$$
R=(r,s)(G)\subseteq X\times X
$$

is closed, since $G$ is compact. As $(h_n(x),x)\in R$ for every $n$ and $x$,
one has $(h(x),x)\in R$. The map $(r,s):G\to R$ is a homeomorphism: it is a
continuous bijection from a compact space to a Hausdorff space, with
injectivity supplied by principality. Consequently 

$$
x\longmapsto (r,s)^{-1}(h(x),x)
$$

is a continuous section of the local homeomorphism $s$. Its image is a full
compact open bisection $O$, and $h$ is the unit-space action of $\Phi_O$.
Hence the image of $[[G]]$ is closed in the Polish group $\operatorname{Homeo}(X)$.
It is countable by the proof of {prf:ref}`prop-dlc-twisted-weyl-extensions`, and
therefore discrete. Since a principal groupoid automorphism is determined by
its unit-space action, the continuous restriction map 

$$
\operatorname{Aut}(G)\longrightarrow\operatorname{Homeo}(X)
$$

pulls this image back to $[[G]]$. Thus $[[G]]$ is closed and discrete in $
\operatorname{Aut}(G)$.

For a twist $\Omega\to G$, let $C_\Omega=u_\Omega([[G]]_\Omega)$. Then
{prf:ref}`prop-dlc-twisted-weyl-extensions`(2) gives 

$$
C_\Omega\leq [[G]]\leq\operatorname{Homeo}(X).
$$

The subgroup $C_\Omega$ is closed and discrete in $\operatorname{Homeo}(X)$ because $
[[G]]$ is. By continuity and injectivity of $u_\Omega$, 

$$
[[G]]_\Omega=u_\Omega^{-1}(C_\Omega)
$$

is closed in the quotient Polish topology of $\operatorname{Aut}(G)_{[\Omega]}$;
being countable and closed in a Polish group, it is discrete.
:::

:::{prf:corollary} Residual zero-sheet dynamical-length collapse, Corollary 4.24 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-principal-zero-sheet-collapse

Let $G$ be a locally compact
Polish residually topologically principal étale groupoid with compact
unit space. For each twist $\Omega\to G$, put 

$$
A_\Omega=C_{\mathrm{r}}^*(G;\Omega).
$$

Then the following conditions are equivalent: 

$$
\begin{gathered} \ell^1(G;\mathbb{R})=0;\qquad \ell^1(G;\mathbb{T})=0;\qquad
G\text{ is compact};\\ A_\Omega\text{ has continuous trace for some twist
}\Omega; \qquad A_\Omega\text{ has continuous trace for every twist
}\Omega;\\ \ell_{\mathrm{Aut}}(A_\Omega)=0\text{ for some twist }\Omega;
\qquad \ell_{\mathrm{Aut}}(A_\Omega)=0\text{ for every twist }\Omega.
\end{gathered}
$$ (eq-dlc-five-principal-zero-sheet-equivalences)

Whenever they hold, the Cartan pair associated with every twist $\Omega\to G$
has 

$$
\ell(A_\Omega,C(G^{(0)}))=(0,0,0,0,0).
$$

No inner-exactness hypothesis is required.
:::

:::{prf:proof}
{prf:ref}`prop-dlc-principal-compactness-zero-sheet` gives the first
three equivalences. If $G$ is compact, residual topological principality
makes it principal; it is therefore proper and amenable. For every twist $
\Omega$, the full and reduced twisted algebras agree (Theorem 1 of {cite}`SimsWilliams2013`), and the proper twisted continuous-trace theorem 
(Theorem 4.2 of {cite}`MuhlyWilliams1992`) shows that $A_\Omega$ has
continuous trace. The continuous-trace characterization (Theorem 8.3 of {cite}`LupiniDerivationLength2026`) then gives $\ell_{\mathrm{Aut}}(A_\Omega)=0$, and
{prf:ref}`cor-dlc-five-exact-absolute-small-fibres` gives zero dynamical
length to the Cartan pair associated with every $\Omega$.

Conversely, if $\ell_{\mathrm{Aut}}(A_\Omega)=0$ for one
twist—equivalently, if one $A_\Omega$ has continuous trace—then the
pointwise and setwise relative automorphism lengths vanish as well. Hence $
\ell^1(G;\mathbb{T})=0$, and {prf:ref}`prop-dlc-principal-compactness-zero-sheet` makes $G$ compact.
:::

:::{prf:theorem} Disjoint slow localization without exactness, Theorem 4.25 of {cite}`LupiniCartanLength2026`
:label: thm-dlc-five-disjoint-slow-localization

Let $G$ be a locally compact
Polish étale groupoid with compact unit space $X$, and suppose that $
D=C(X)$ is a masa in $C_{\mathrm{r}}^*(G;\Sigma_0)$ for some twist $
\Sigma_0\to G$ (equivalently, $G$ is effective). Suppose there are pairwise
disjoint invariant open sets $U_n\subseteq X$, functions $f_n\in
C_0(U_n,[0,1])$, and arrows $\gamma_n\in G$ such that 

$$
f_n(s(\gamma_n))=1,\qquad f_n(r(\gamma_n))=0,
$$ (eq-dlc-five-disjoint-slow-values)

and, for every compact $K\subseteq G$, 

$$
\sup_{\gamma\in K} |f_n(r(\gamma))-f_n(s(\gamma))|\longrightarrow0.
$$ (eq-dlc-five-disjoint-slow-variation)

Then, for every twist $\Omega\to G$, the Cartan pair 

$$
(A_\Omega,D)= \bigl(C_{\mathrm{r}}^*(G;\Omega),C(X)\bigr)
$$

has the diagonal APE property. Consequently, for every $\Omega$, 

$$
\text{every entry of }\ell(A_\Omega,D)\text{ is at least }1.
$$ (eq-dlc-five-disjoint-slow-first-level)

In particular, if $\ell^1(G;\mathbb{T})=1$, or if $\operatorname{Prim}(A_\Omega)$
has finite connecting order for one (equivalently, every) twist $\Omega$,
then every associated Cartan pair has dynamical length $(1,1,1,1,1)$. No
principality or exactness hypothesis is used.
:::

:::{prf:proof}

By the effective–Cartan characterization 
{eq}`eq-dlc-effective-cartan-characterization`, the masa hypothesis makes $G $
effective and hence makes $D$ a masa in $A_\Omega$ for every twist. Fix an
arbitrary twist $\Omega\to G$, put $A=A_\Omega$, and fix a dense sequence $
(c_j)$ in $\operatorname{Ball}(A)$. The bisection formula 

$$
[f_n,a](\gamma) =\bigl(f_n(r(\gamma))-f_n(s(\gamma))\bigr)a(\gamma)
$$

for compactly supported bisection sections, followed by density, shows from 
{eq}`eq-dlc-five-disjoint-slow-variation` that $\|[f_n,a]\|\to0$ for every $
a\in A$. Pass to a subsequence so that 

$$
\sum_n\|[f_n,c_j]\|<\infty\qquad(j\in\mathbb{N}).
$$

Disjointness gives $f_nf_m=0$ for $n\neq m$ and $\sum_{n\leq N}f_n\leq1$.

Let $J_n=\langle C_0(U_n)\rangle$. Invariance and disjointness imply $
J_nJ_m=0$ for $n\neq m$. Choose a twist-trivializing bisection through $
\gamma_n$ and a norm-one section $a_n$ on it with $|a_n(\gamma_n)|=1$. Then $
[f_n,a_n]\in J_n$ and $\|[f_n,a_n]\|\geq1$. A pure state attaining the norm
of the positive element $[f_n,a_n]^*[f_n,a_n]$ exists by taking an extreme
point of its norm-attaining face. Let $\pi_n$ be its GNS representation; it
is irreducible and norms $[f_n,a_n]$. Since $\ker\pi_n$ is prime and $
J_n\not\subseteq\ker\pi_n$, orthogonality gives $\pi_n(J_m)=0$ for $m\neq n$
. Moreover, for every $t\in\mathbb{R}$, 

$$
1\leq\|\pi_n([f_n-t1,a_n])\| \leq2\|\pi_n(f_n-t1)\|,
$$

so 

$$
\inf_{t\in\mathbb{R}}\|\pi_n(f_n-t1)\|\geq\tfrac12.
$$

The disjoint-fibre and uniform fibre-separation hypotheses of 
Lemma 6.7(2) of {cite}`LupiniNormalizer2026` now hold, and $(f_n)$ is a
diagonal APE sequence. Apply {prf:ref}`cor-dlc-five-diagonal-ape-endpoint-collapse`, proved independently below from
the APE reductions; the endpoint conclusions then
follow from {prf:ref}`cor-dlc-five-universal-first-level`. Since $\Omega$
was arbitrary, the APE and length conclusions hold for every twist.
:::

:::{prf:corollary} Diagonal APE endpoint collapse, Corollary 4.26 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-diagonal-ape-endpoint-collapse

Let $G$ be a locally compact
Polish effective étale groupoid with compact unit space, and suppose
that, for some twist $\Sigma_0\to G$, the Cartan pair 

$$
(A_0,D)=\bigl(C_{\mathrm{r}}^*(G;\Sigma_0),C(G^{(0)})\bigr)
$$

has the diagonal APE property. For every twist $\Omega\to G$, put $
A_\Omega=C_{\mathrm{r}}^*(G;\Omega)$. Then 

$$
\text{every entry of }\ell(A_\Omega,D)\text{ is at least }1.
$$ (eq-dlc-five-diagonal-ape-all-first-level)

Every such pair $(A_\Omega,D)$ has the diagonal APE property. For every such 
$\Omega$, $E_0^{\mathbb{N}}$ Borel reduces to both the pointwise and setwise
relative inner-automorphism coset relations of $(A_\Omega,D)$ and to its
relative inner-derivation relation on a fixed norm-bounded ball, possibly
depending on $\Omega$. Moreover, the dynamical length is independent of $
\Omega$. In particular, $\ell^1(G;\mathbb{T})=1$ forces every associated
Cartan pair to have 

$$
\ell(A_\Omega,D)=(1,1,1,1,1),
$$

and if $\ell^1(G;\mathbb{T})>1$, the Cartan pairs associated with all twists
have the same constant quintuple in {eq}`eq-dlc-five-length-high-equality`.
:::

:::{prf:proof}

By Lemma 6.21 of {cite}`LupiniNormalizer2026`, every associated pair 
$(A_\Omega,D)$ has diagonal APE. Applying (Proposition 6.9 of {cite}`LupiniNormalizer2026`) to each such pair gives both relative
inner-automorphism reductions and the relative inner-derivation reduction on
a norm-bounded ball. {prf:ref}`prop-dlc-uniformly-outer-cohomological-lower-bounds` gives $r,\tau\geq1$. The
identity between the bounded-real and ordinary real lengths {eq}`eq-dlc-five-length-bounded-unbounded` gives $
\rho=r\geq1$. The low table at $\tau=1$ and the high comparison at $\tau>1$
now give 

$$
\rho=\tau=d_\Omega=p_\Omega=q_\Omega.
$$

This proves all five lower bounds and twist independence of the dynamical
length. At $\tau=1$ all five coordinates equal one; above one they satisfy
the equality in {eq}`eq-dlc-five-length-high-equality`.
:::

:::{prf:corollary} Primitive-quotient and spectral criteria, Corollary 4.27 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-visible-ideal-spectral-criteria

Let $(A,D)$ be a separable
unital Cartan pair with Weyl groupoid $G$. Each of the following hypotheses
forces diagonal APE for every twist over $G$, and forces every entry of its
dynamical length to be at least one:

1. There is $P\in\operatorname{Prim}(A)$ such that $A/P$ has a nonzero proper
   ideal $K$ with $K\cap q_P(D)\neq0$, where $q_P:A\to A/P$ is the quotient map.
2. Every ideal of $A$ is generated by its intersection with $D$, and 
   
   $
   \operatorname{Prim}(A)$
   
    is non-Hausdorff.
3. The Weyl twist of $(A,D)$ is exact, and $\operatorname{Prim}(A)$ is
   semiregular and non-Hausdorff. In particular, exactness of the Weyl twist
   here holds when $A$ is nuclear
   (Examples 4.32–4.33 of {cite}`KwasniewskiMeyer2023`).

Here semiregular means that regular open sets form a base. Under any of
these hypotheses, circle length one forces
$\ell(A_\Omega,D)=(1,1,1,1,1)$ for every twist $\Omega\to G$.
:::

:::{prf:proof}
The first two hypotheses give diagonal APE by Proposition 6.16 and
Theorem 6.19 of {cite}`LupiniNormalizer2026`, respectively. Under the
third hypothesis, Proposition 6.27 of {cite}`LupiniNormalizer2026`
gives the ideal generation required in the second. Apply {prf:ref}`cor-dlc-five-diagonal-ape-endpoint-collapse` for twist transfer and the five
lower bounds.
:::

(sec-dlc-five-residual-vanishing)=
### Bounded cohomology and residual comparison

We first prove a geometric decomposition for effective groupoids with
vanishing bounded cohomology. Residual topological principality makes
the compact part principal. This will remove the exactness assumption
from the residual length comparison.

Throughout the geometric argument, $G$ is a locally compact Polish
étale groupoid with compact unit space $X=G^{(0)}$, as in
[](#sec-dlc-part-two-input). We use inner exactness, residual
topological principality, and bounded cohomology as defined there.
A unit is *free* if its isotropy group is trivial. The compact
remainder may be empty, and there may be no minimal pieces; we omit
zero summands in finite decompositions. We write
$\partial f(\gamma)=f(r\gamma)-f(s\gamma)$ for the degree-zero
coboundary. In particular, $H_b^1(G;\mathbb R)=0$ means that every
bounded continuous real cocycle has a continuous real primitive on $X$.

:::{prf:theorem} Geometric structure at vanishing bounded cohomology, Theorem 4.28 of {cite}`LupiniCartanLength2026`
:label: thm-dlc-geo-thm-main

Suppose that $G$ is residually topologically principal and that $H_b^1(G;\mathbb R)=0$.
Then there is a finite invariant clopen decomposition

$$
 X=P\sqcup M_1\sqcup\cdots\sqcup M_k
$$ (eq-dlc-geo-eq-decomposition)

such that $G|_P$ is compact and principal and every
$G|_{M_j}$ is minimal. For every twist $\Sigma\to G$:

1. $\Sigma$ is exact: every invariant open $U\subseteq X$ gives an exact
   sequence
   
   
   $$
    0\longrightarrow C^*_{\mathrm r}(G|_U;\Sigma|_{G|_U})
    \longrightarrow C^*_{\mathrm r}(G;\Sigma)
    \longrightarrow C^*_{\mathrm r}(G|_{X\setminus U};
                            \Sigma|_{G|_{X\setminus U}})
    \longrightarrow0;
   $$ (eq-dlc-geo-eq-exact)
2. $C^*_{\mathrm r}(G;\Sigma)$ is a finite direct sum of a unital continuous-trace
   algebra and simple unital algebras, and all its bounded derivations are inner.
:::

:::{prf:remark} Remark 4.29 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-geo-rem-separable

If $H_b^1(G;\mathbb R)=0$, then $Z_b^1(G;\mathbb R)$ is separable in its uniform norm: the bounded linear
map $\partial:C(X,\mathbb R)\to Z_b^1(G;\mathbb R)$ is onto, and $C(X,\mathbb R)$ is separable.
We use this observation to rule out geometric configurations that
would produce an isomorphic copy of $\ell^\infty$ in $Z_b^1(G;\mathbb R)$.
:::

**Localized slow functions** 

For a compact symmetric $K\subseteq G$ containing $X$, put an undirected
graph on any orbit by joining the endpoints of arrows in $K$. Write
$d_K$ for its graph distance, allowing the value $\infty$. The set $K^N$
denotes all products of $N$ composable arrows from $K$. Since $X\subseteq K$,
it also contains all products with fewer than $N$ factors. For
$W\subseteq X$, write $KW=r(K\cap s^{-1}(W))$.

:::{prf:lemma} Localized slow function, Lemma 4.30 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-geo-lem-tower

Let $K\subseteq G$ be a compact symmetric set containing $X$, and let
$N\geq1$. Suppose $\gamma\notin K^N$ has free source $x$, and put
$y=r\gamma$. Define the finite set

$$
 F=\{v\in Gx:d_K(x,v)\leq N\}.
$$

For every open $O\subseteq X$ containing $F$ and every closed
$C\subseteq X$ disjoint from $F$, there is an $f\in C(X,[0,1])$ such that

$$
 \operatorname{supp} f\subseteq O\setminus(C\cup\{y\}),\qquad
 f(x)=1,\quad f(y)=0,\quad
 \sup_{\eta\in K}|\partial f(\eta)|\leq N^{-1}.
$$ (eq-dlc-geo-eq-tower)

In particular, the support is a compact subset of the prescribed open set.
:::

:::{prf:proof}
A finite cover of $K$ by open bisections bounds the cardinality of every
$K$-source fibre. Thus the $K$-graph has uniformly finite degree and $F$
is finite. Every unit in $Gx$ is free, and there is exactly one arrow
between any prescribed ordered pair of units in $Gx$. If $y$ belonged
to $F$, a $K$-path of length at most $N$ from $x$ to $y$ would multiply
to $\gamma$, contrary to $\gamma\notin K^N$. Hence $y\notin F$.

For $v\in F$ let $\alpha_v$ be the unique arrow from $x$ to $v$, and put

$$
 c_v=1-\frac{d_K(x,v)}N\in[0,1].
$$

Choose an open bisection $B_v$ containing $\alpha_v$. By shrinking these
finitely many bisections over a common open source neighbourhood $U$ of
$x$, we can arrange that their ranges are pairwise disjoint and are
contained in $O\setminus(C\cup\{y\})$. Write

$$
 \beta_v:U\longrightarrow B_v,
 \qquad \theta_v=r\circ\beta_v:U\longrightarrow r(B_v)
$$

for their source inverses and range maps. We take $B_x$ to be a unit
bisection, so $\theta_x(t)=t$.

Fix a vertex $v$ with $c_v>0$. The finite set
$E_v=K\cap s^{-1}(v)$ contains every $K$-arrow with source $v$.
For $\eta\in E_v$ put $w=r\eta$. Since $d_K(x,v)\leq N-1$, we have
$w\in F$, and symmetry of $K$ gives

$$
 |c_w-c_v|\leq N^{-1}.
$$ (eq-dlc-geo-eq-weight)

Freeness gives $\eta=\alpha_w\alpha_v^{-1}$. The product bisection
$B_wB_v^{-1}$ therefore contains $\eta$. Choose an open bisection
$T_{v,\eta}$ containing $\eta$ and contained in this product. The compact
set

$$
 L_v=K\setminus\bigcup_{\eta\in E_v}T_{v,\eta}
$$

has no arrow with source $v$. Hence $s(L_v)$ is compact and does not
contain $v$. Shrink the common base $U$ so that
$\theta_v(U)\cap s(L_v)=\varnothing$ for every positive-weight vertex
$v$. This is a finite list of restrictions, each holding at $x$.

The following consequence also explains the global gradient estimate.
If $\zeta\in K$ has source $\theta_v(t)$ at a positive-weight level, then
$\zeta$ belongs to some $T_{v,\eta}\subseteq B_wB_v^{-1}$ and therefore
has range $\theta_w(t)$ with the *same* parameter $t$. Indeed, the
unique arrow in $B_wB_v^{-1}$ with source $\theta_v(t)$ is
$\beta_w(t)\beta_v(t)^{-1}$. There are no additional $K$-arrows emerging
near this level: the compact remainder $L_v$ was excluded by its source.
The same assertion applies to an arrow with range at a positive-weight
level by using its inverse in the symmetric set $K$.

Choose $h\in C_c(U,[0,1])$ with $h(x)=1$. On the pairwise disjoint
open sets $\theta_v(U)$ define

$$
 f(\theta_v(t))=c_vh(t),
$$

and put $f=0$ elsewhere. Each of these functions has compact support in
its open level, because $h$ has compact support in $U$. Extension by zero
is consequently continuous, and there are only finitely many levels.
This proves continuity and the claimed support condition.

For $\zeta\in K$, if both endpoint values of $f$ vanish, its gradient
is zero. Otherwise an endpoint is at a positive-weight level with
$h(t)>0$. The preceding product-bisection argument identifies the other
endpoint as $\theta_w(t)$ and gives

$$
 |\partial f(\zeta)|
   =|c_w-c_v|h(t)\leq N^{-1}
$$

by {eq}`eq-dlc-geo-eq-weight`. This also covers levels of weight zero and arrows
meeting the boundary of the support. Finally $f(x)=c_xh(x)=1$ and
$y$ is outside the support.
:::

:::{prf:lemma} Disjoint slow functions, Lemma 4.31 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-geo-lem-linfty

Let $f_n\in C(X,[0,1])$ have pairwise disjoint supports. Suppose there
are arrows $\gamma_n$ such that

$$
 f_n(s\gamma_n)=1,\qquad f_n(r\gamma_n)=0,
 \qquad \partial f_m(\gamma_n)=0\quad(m\ne n),
$$ (eq-dlc-geo-eq-separation)

and such that $\sum_n\|\partial f_n\|_K<\infty$ for every compact
$K\subseteq G$. Then $H_b^1(G;\mathbb R)\ne0$.
:::

:::{prf:proof}
For $a=(a_n)\in\ell^\infty$ the series

$$
 T(a)=\sum_n a_n\partial f_n
$$

converges uniformly on every compact subset of $G$. It therefore defines
a continuous cocycle. For example, the cocycle identity follows by
passing to the limit at any fixed composable pair and its product.
Since the supports are pairwise disjoint and $0\leq f_n\leq1$,
$\sum_n f_n\leq1$ pointwise. It follows that

$$
 \|T(a)\|_\infty\leq2\|a\|_\infty.
$$

By {eq}`eq-dlc-geo-eq-separation`, $T(a)(\gamma_n)=-a_n$, so also
$\|T(a)\|_\infty\geq\|a\|_\infty$. Thus $T$ embeds the nonseparable
Banach space $\ell^\infty$ isomorphically into $Z_b^1(G;\mathbb R)$. This contradicts
{prf:ref}`rem-dlc-geo-rem-separable` if $H_b^1(G;\mathbb R)=0$.
:::

Fix from now on an increasing symmetric compact exhaustion $(K_n)$ of
$G$, with $X\subseteq K_n$ and with interiors covering $G$, and set

$$
 N_n=2^n,\qquad H_n=K_n^{N_n}.
$$ (eq-dlc-geo-eq-exhaustion)

Such an exhaustion exists by second countability and local compactness.
Each $H_n$ is compact: composable $N_n$-tuples form a closed subset of
$K_n^{\times N_n}$, and multiplication is continuous. Since $X\subseteq K_n$,
the sets $H_n$ are increasing. A sequence satisfying
$\|\partial f_n\|_{K_n}\leq2^{-n}$ has summable gradients on every
compact subset of $G$.

**Minimal orbit closures** 

:::{prf:proposition} Proposition 4.32 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-geo-prop-minimal

If $G$ is effective and $H_b^1(G;\mathbb R)=0$, every orbit closure is minimal.
:::

:::{prf:proof}
Effectiveness gives a dense set of free units
(Proposition 3.6 of {cite}`Renault2008`). Suppose that
$F=\overline{Gx}$ is not minimal, and choose a nonempty proper closed
invariant subset $L\subset F$. Orbit closures are invariant, as is
seen by transporting orbit points through a bisection. In particular
$x\notin L$. Choose disjoint open sets $O,V$ with $L\subset O$ and
$x\in V$, and fix $z\in L$.

We construct the functions in {prf:ref}`lem-dlc-geo-lem-linfty`. Suppose that
the first $n-1$ supports have been chosen as compact subsets of
$O\setminus L$, and let $C$ be their union. Using
{eq}`eq-dlc-geo-eq-exhaustion`, the compact set

$$
 s\bigl(H_n\cap r^{-1}((X\setminus O)\cup C)\bigr)
$$

does not contain $z$: every arrow from $z$ has range in $L$. Thus
there is a neighbourhood $W\subset O$ of $z$ such that
$H_nW\subset O\setminus C$. Since $z\in\overline{Gx}$, an arrow
from $x$ has range in $W$. Inverting it and shrinking a bisection gives
a nonempty open bisection with source in $W$ and range in $V$.
Choose an arrow $\gamma_n$ in this bisection with free source $x_n$.
Its range lies outside $O$, so $\gamma_n\notin H_n$. Moreover the
orbit of $x_n$ misses $L$, since $L$ is invariant and that orbit meets
$V$. Its $K_n$-ball of radius $N_n$ is consequently contained in
$O\setminus(L\cup C)$.

Apply {prf:ref}`lem-dlc-geo-lem-tower` with the open set $O$ and the closed
set $L\cup C$. It gives $f_n$ with support in $O\setminus(L\cup C)$,
$f_n(x_n)=1$, $f_n(r\gamma_n)=0$, and
$\|\partial f_n\|_{K_n}\leq2^{-n}$. The supports are pairwise
disjoint, every $r\gamma_n$ lies in $V$, and every $x_n$ lies in
the support of $f_n$. Hence the separation identities
{eq}`eq-dlc-geo-eq-separation` hold for all $m,n$. Their gradients are
summable on every compact subset of $G$, contradicting
{prf:ref}`lem-dlc-geo-lem-linfty`. Thus $F$ is minimal.
:::

**The space of minimal orbit closures** 

The following geometric decomposition requires only effectiveness.
Residual topological principality will be used afterwards to make its
compact part principal.

:::{prf:proposition} Compact remainder from minimal orbit closures, Proposition 4.33 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-geo-prop-compact-remainder

Suppose that $G$ is effective and $H_b^1(G;\mathbb R)=0$. Then there is a finite invariant clopen decomposition

$$
 X=P\sqcup M_1\sqcup\cdots\sqcup M_k
$$

such that $G|_P$ is compact and every $M_j$ is a minimal orbit closure.
:::

Assume the hypotheses of this proposition until its proof is complete. {prf:ref}`prop-dlc-geo-prop-minimal` gives minimality of every
orbit closure. In the present second-countable Hausdorff étale setting,
effectiveness implies topological principality
(Proposition 3.6 of {cite}`Renault2008`); thus the free units are dense.
Write $R\subseteq X\times X$ for the equivalence relation of belonging
to the same minimal orbit closure and $q_0:X\to Q=X/R$ for its quotient.

:::{prf:lemma} Lemma 4.34 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-geo-lem-minimal-classes

The quotient map $q_0$ is open, and $Q$ is $T_1$.
:::

:::{prf:proof}
Two minimal orbit closures that intersect are equal, so they partition
$X$. Their classes are closed, which makes the quotient $Q$ a $T_1$
space. If $O\subseteq X$ is open, a minimal class meeting $O$ has every
one of its orbits meeting $O$. Its class saturation therefore equals
its ordinary orbit saturation:

$$
 q_0^{-1}(q_0(O))=r(s^{-1}(O)).
$$

The right side is open because $G$ is étale. The quotient topology
now says that $q_0(O)$ is open.
:::

:::{prf:lemma} Lemma 4.35 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-geo-lem-hausdorff

Under the assumptions of {prf:ref}`prop-dlc-geo-prop-compact-remainder`, $R$ is closed.
Consequently $Q$ is compact Hausdorff and metrizable.
:::

:::{prf:proof}
Suppose $R$ is not closed. Since $X$ is metrizable, there are
$(x_i,y_i)\in R$ converging to $(x,y)\notin R$. Put
$F=\overline{Gx}$ and $L=\overline{Gy}$. These are disjoint compact
minimal invariant sets. Choose disjoint open neighbourhoods $O\supseteq F$
and $V\supseteq L$.

There are free-source arrows with source arbitrarily close to $x$ and
range arbitrarily close to $y$. Indeed, given neighbourhoods of $x,y$,
choose a sufficiently large $i$ and use density of $Gx_i$ in the common
minimal class of $x_i,y_i$ to find an arrow with source $x_i$ and range
in the second neighbourhood. A sufficiently small bisection around this
arrow has source and range in the two specified neighbourhoods. Its
source is open and hence meets the dense set of free units. The arrow
with that free source has the desired property.

We construct the functions in {prf:ref}`lem-dlc-geo-lem-linfty` inductively. Suppose
$f_1,\ldots,f_{n-1}$ have compact pairwise disjoint supports in
$O\setminus F$, and let $C$ be their union. The sets

$$
 s\bigl(H_n\cap r^{-1}(X\setminus O)\bigr),\qquad
 s\bigl(H_n\cap r^{-1}(C)\bigr)
$$

are compact and miss $x$. Indeed, an arrow with source $x$ has range
in $F$, which is contained in $O$ and disjoint from $C$. Choose an open
neighbourhood $W$ of $x$ avoiding these two compact sets. Then

$$
 H_nW\subseteq O\setminus C.
$$

Choose a free-source arrow $\gamma_n$ with source in $W$ and range in
$V$. Since $O\cap V=\varnothing$, this arrow lies outside $H_n$.
Its orbit is disjoint from $F$, because its range lies outside $F$ and
$F$ is invariant. The finite $K_n$-ball of radius $N_n$ about its source
is consequently contained in the open set $O\setminus(F\cup C)$.
{prf:ref}`lem-dlc-geo-lem-tower` gives $f_n$ supported in that set, with

$$
 f_n(s\gamma_n)=1,\qquad f_n(r\gamma_n)=0,
 \qquad \|\partial f_n\|_{K_n}\leq2^{-n}.
$$

This construction keeps the supports pairwise disjoint. Every range
$r\gamma_n$ lies in $V$, where all $f_m$ vanish. Also, since
$f_n(s\gamma_n)=1$, disjointness makes $f_m(s\gamma_n)=0$ for $m\ne n$,
including functions chosen at later stages. Thus {eq}`eq-dlc-geo-eq-separation`
holds. The exhaustion gives summability of gradients on each compact
set, so {prf:ref}`lem-dlc-geo-lem-linfty` contradicts $H_b^1(G;\mathbb R)=0$.

It follows that $R$ is closed. A closed equivalence relation on a compact
Hausdorff space has a compact Hausdorff quotient. By the openness of
$q_0$, the images of a countable basis for $X$ form a countable basis
for $Q$. A compact Hausdorff second-countable space is metrizable.
:::

**A compact remainder** 

The continuous map

$$
 q_G=q_0\circ s=q_0\circ r:G\longrightarrow Q
$$

is open because $s$ and $q_0$ are open. For the compact sets in
{eq}`eq-dlc-geo-eq-exhaustion`, define

$$
 S_n=q_G(G\setminus H_n).
$$

Each $S_n$ is open in $Q$.

:::{prf:lemma} Lemma 4.36 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-geo-lem-finite

Some $S_n$ is finite.
:::

:::{prf:proof}
Suppose every $S_n$ is infinite. Choose successively
$\gamma_n\in G\setminus H_n$ with free source, in such a way that
$z_n=q_G(\gamma_n)$ are distinct. At stage $n$, the open set

$$
 (G\setminus H_n)\cap
 q_G^{-1}\bigl(Q\setminus\{z_1,\ldots,z_{n-1}\}\bigr)
$$

is nonempty because $S_n$ is infinite. Its source is a nonempty open
subset of $X$, so it contains a free-source arrow.

Compact metrizability of $Q$ provides a convergent subsequence of these
distinct points. Discard the at most one point equal to its limit
$z_\infty$, and pass to a further subsequence with pairwise disjoint
open neighbourhoods $W_n$ about the retained $z_n$. For completeness,
choose the distances $d(z_n,z_\infty)$ to decrease by a factor greater
than four at each step, and take suitable open annuli about $z_\infty$.
The retained original indices $i_n$ satisfy $i_n\geq n$. Since the
$H_n$ are increasing, the retained arrow $\gamma_{i_n}$ is outside
$H_{i_n}$ and therefore outside $H_n$. Relabel these retained arrows
and points by $n$.

The set $q_0^{-1}(W_n)$ is open and invariant, and it contains the
entire orbit of $s\gamma_n$, including its finite $K_n$-ball of radius
$N_n$. {prf:ref}`lem-dlc-geo-lem-tower` supplies $f_n$ supported there with the
specified endpoint values and
$\|\partial f_n\|_{K_n}\leq2^{-n}$. The supports are pairwise disjoint.
Both endpoints of $\gamma_n$ are in $q_0^{-1}(W_n)$, so every $f_m$ with
$m\ne n$ vanishes at both endpoints. {prf:ref}`lem-dlc-geo-lem-linfty` again
contradicts $H_b^1(G;\mathbb R)=0$.
:::

:::{prf:proof}

*Proof of {prf:ref}`prop-dlc-geo-prop-compact-remainder`.* Choose $n$ with $S_n$ finite. In a $T_1$ space a finite open subset
consists of isolated points: remove from it the finitely many other
closed singletons. Since $Q$ is Hausdorff, each point of $S_n$ is clopen.
Let $M_1,\ldots,M_k$ be their inverse images under $q_0$, and put
$P=X\setminus\bigcup_jM_j$. These are invariant clopen subsets, and each
$M_j$ is a minimal orbit closure.

The reduction

$$
 G|_P=q_G^{-1}(Q\setminus S_n)
$$

is closed in $G$ and is contained in $H_n$ by definition of $S_n$.
It is therefore compact.
:::

:::{prf:proof}

*Proof of the geometric assertion of {prf:ref}`thm-dlc-geo-thm-main`.* {prf:ref}`prop-dlc-geo-prop-minimal` gives minimality of every orbit closure.
Apply {prf:ref}`prop-dlc-geo-prop-compact-remainder`. A source fibre in the
resulting compact étale groupoid is compact and discrete, hence finite; consequently every
orbit in $P$ is finite and closed. Residual topological principality
on any such orbit forces every one of its units to be free, since a
finite Hausdorff unit space is discrete and its dense free subset
must be the whole space. Thus $G|_P$ is principal. It is also
proper because it is compact and $P\times P$ is Hausdorff.
:::

**Exactness and dynamical lengths** 

:::{prf:proof}

*Proof of the remaining assertions of {prf:ref}`thm-dlc-geo-thm-main`.* Fix any twist $\Sigma\to G$. The geometric assertion gives the
decomposition {eq}`eq-dlc-five-universal-zero-derivation-decomposition`:
the compact principal reduction is proper. {prf:ref}`thm-dlc-five-universal-zero-derivation-geometry`
therefore gives a finite direct sum of a unital continuous-trace algebra
and simple unital algebras, and all bounded derivations are inner.
This proves assertion (2).

For exactness, let $U\subseteq X$ be invariant and open. Minimality
implies that $U\cap M_j$ is either $M_j$ or empty. The restriction
sequence on each minimal summand is consequently trivial and exact.
The reduction to $P$, and its invariant open and closed reductions,
are proper and hence measurewise amenable
(Corollary 2.1.17, Definition 2.2.8 and Proposition 3.3.5 of {cite}`AnantharamanDelarocheRenault2000`).
Their full and reduced twisted algebras therefore coincide
(Theorem 1 of {cite}`SimsWilliams2013`), while the full restriction
sequence is exact by Lemma 9 of {cite}`SimsWilliams2013`. The finite direct sum
of these sequences is {eq}`eq-dlc-geo-eq-exact`. This proves assertion (1).
:::

**Unconditional residual comparison** 

:::{prf:corollary} Residual full collapse, Corollary 4.37 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-length-principal-inner-exact

Let $G$ be a locally compact
Polish residually topologically principal étale groupoid with compact
unit space. For every twist $\Sigma\to G$, write 

$$
(A_\Sigma,D)=\bigl(C_{\mathrm{r}}^*(G;\Sigma),C(G^{(0)})\bigr), \qquad
\ell(A_\Sigma,D)=(\rho,\tau,d_\Sigma,p_\Sigma,q_\Sigma).
$$

Then 

$$
\rho=d_\Sigma,\qquad \tau=p_\Sigma=q_\Sigma.
$$ (eq-dlc-five-length-inner-exact-equalities)

In the low range 

$$
\ell(A_\Sigma,D)\in\bigl\{(0,0,0,0,0),
(0,\tfrac12,0,\tfrac12,\tfrac12),(1,1,1,1,1)\bigr\}.
$$ (eq-dlc-five-principal-inner-exact-low-trichotomy)

If $d_\Sigma>0$, all five entries agree. No exactness hypothesis is
required, and the dynamical length is independent of the twist.
:::

:::{prf:proof}
{prf:ref}`thm-dlc-five-length-comparison` leaves only
$(\rho,d_\Sigma)=(0,1)$ as a possible failure of $\rho=d_\Sigma$.
In that case $H_b^1(G;\mathbb R)=0$, and
{prf:ref}`thm-dlc-geo-thm-main` gives $d_\Sigma=0$, a contradiction.
Thus $\rho=d_\Sigma$ for every twist.
If $\rho>0$, the low table and the common high threshold in
{prf:ref}`thm-dlc-five-length-comparison` give equality of all five
coordinates. If $\rho=0$, then $d_\Sigma=0$, and
{prf:ref}`cor-dlc-five-exact-absolute-small-fibres` leaves precisely
the zero and basic-half dynamical lengths. These satisfy
{eq}`eq-dlc-five-length-inner-exact-equalities`. This proves the
equalities and the low trichotomy. Since $\rho$ and $\tau$ depend only
on $G$, the entire quintuple is independent of the twist.
:::

:::{prf:corollary} LogicArtificialis, Corollary 4.37 of {cite}`LupiniCartanLength2026`
:label: cor-la-dlc-residual-collapse

Let $G$ be a residually topologically principal locally compact Polish étale
groupoid with compact unit space. For every twist $\Sigma\to G$, writing
$\ell(C^*_{\mathrm r}(G;\Sigma),C(G^{(0)}))=(\rho,\tau,d,p,q)$, one has $\rho=d$
and $\tau=p=q$; at or below the first level the dynamical length is
$(0,0,0,0,0)$, $(0,\tfrac12,0,\tfrac12,\tfrac12)$ or $(1,1,1,1,1)$, and if $d>0$
all five coordinates agree. No exactness hypothesis is needed, and the dynamical
length does not depend on the twist (Corollary 4.37 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`cor-dlc-five-length-principal-inner-exact`.
:::

*Proof summary.* By {prf:ref}`thm-la-dlc-comparison` the only possible
failure of $\rho=d$ is $(\rho,d)=(0,1)$. If $\rho=0$, the geometric decomposition
of a residually topologically principal groupoid with vanishing bounded cohomology
into a compact principal part and finitely many minimal parts makes every twisted
algebra a finite direct sum of a unital continuous-trace algebra and simple unital
algebras, so all its derivations are inner and $d=0$. The list of
{prf:ref}`thm-la-dlc-comparison`(4) then gives the rest.

:::{prf:corollary} Residual outer-vanishing criterion, Corollary 4.38 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-residual-exact-witness-outer-vanishing

Let $G$ be a locally
compact Polish residually topologically principal étale groupoid with
compact unit space. For a twist $\Omega\to G$, put 

$$
A_\Omega=C_{\mathrm{r}}^*(G;\Omega),\qquad D=C(G^{(0)}).
$$

Then 

$$
\begin{aligned} \ell_{\mathrm b}^1(G;\mathbb{R})=0 &\Longleftrightarrow
\operatorname{out}(A_\Omega)=0\\ &\Longleftrightarrow
\operatorname{out}(A_\Omega|D)=0\\ &\Longleftrightarrow
\ell_{\mathrm{Aut}}^{D}(A_\Omega)\leq\tfrac12\\ &\Longleftrightarrow
\ell_{\mathrm{Aut}}(A_\Omega|D)\leq\tfrac12\\ &\Longleftrightarrow
\ell_{\mathrm{Aut}}(A_\Omega)\leq\tfrac12\\ &\Longleftrightarrow
(A_\Omega,D)\text{ does not have diagonal APE}. \end{aligned}
$$ (eq-dlc-five-residual-exact-witness-outer-vanishing)

The two relative automorphism bounds can equivalently be replaced
by the corresponding strict bounds $<1$. These conditions are also
equivalent to $\operatorname{Inn}^{D}(A_\Omega)$ being $\mathbf{\Sigma}^0_2$,
or $\mathbf{\Sigma}^0_3$, in $\operatorname{Aut}^{D}(A_\Omega)$ for the
point-norm topology.
Moreover,

$$
\ell_{\mathrm{aut}}(A_\Omega|D) =\ell_{\mathrm{aut}}(A_\Omega)=\ell_{\mathrm{
b}}^1(G;\mathbb{R}).
$$ (eq-dlc-five-residual-exact-witness-derivation-equality)

Consequently, each twist-dependent condition in 
{eq}`eq-dlc-five-residual-exact-witness-outer-vanishing` holds for one twist if
and only if it holds for every twist.
:::

:::{prf:proof}

The dictionary {eq}`eq-dlc-five-length-dictionary` and {prf:ref}`cor-dlc-five-length-principal-inner-exact` give, for every $\Omega$, 

$$
\ell_{\mathrm{aut}}(A_\Omega|D) =\ell_{\mathrm{b}}^1(G;\mathbb{R})=\ell_{
\mathrm{aut}}(A_\Omega)
$$

and 

$$
\ell_{\mathrm{Aut}}^{D}(A_\Omega)=\ell^1(G;\mathbb{T}) =\ell_{\mathrm{Aut}
}(A_\Omega|D)=\ell_{\mathrm{Aut}}(A_\Omega).
$$

The definitions of the two derivation lengths identify $\operatorname{out}
(A_\Omega)=0$ and $\operatorname{out}(A_\Omega|D)=0$ with $\ell_{\mathrm{b}}^1(G;
\mathbb{R})=0$. {prf:ref}`thm-dlc-relative-first-dichotomy`, together with $
\ell_{\mathrm{aut}}(A_\Omega|D)=\ell_{\mathrm{b}}^1(G;\mathbb{R})$,
identifies the same condition with 

$$
\ell_{\mathrm{Aut}}^{D}(A_\Omega)\leq\tfrac12 \quad\text{and}\quad \ell_{
\mathrm{Aut}}(A_\Omega|D)\leq\tfrac12.
$$

Finally, equality of the setwise relative and absolute automorphism lengths
identifies the latter setwise condition with $\ell_{\mathrm{Aut}
}(A_\Omega)\leq\tfrac12$. Since the two relevant cohomological lengths are
groupoid quantities, the truth of every twist-dependent condition is
independent of $\Omega$.

If $\operatorname{out}(A_\Omega|D)\neq0$, then $(A_\Omega,D)$ has diagonal APE
by Proposition 6.13 of {cite}`LupiniNormalizer2026`.
Conversely, diagonal APE forces
$\ell_{\mathrm{Aut}}^D(A_\Omega)\geq1$ and makes
$\operatorname{Inn}^D(A_\Omega)$ fail to be $\mathbf{\Sigma}^0_3$
(Proposition 6.9 of {cite}`LupiniNormalizer2026`).
This proves both the APE equivalence and the equivalence with the
$\mathbf{\Sigma}^0_3$ condition. The $\mathbf{\Sigma}^0_2$ condition
is {prf:ref}`thm-dlc-relative-first-dichotomy`; it implies the
$\mathbf{\Sigma}^0_3$ condition. The strict relative bounds follow
from {prf:ref}`thm-dlc-cartan-refined-half-exclusion`.
:::

:::{prf:corollary} LogicArtificialis, Corollary 4.38 of {cite}`LupiniCartanLength2026`
:label: cor-la-dlc-outer-vanishing

Let $G$ be as in {prf:ref}`cor-la-dlc-residual-collapse`, let $\Omega\to G$ be
a twist, and put $A=C^*_{\mathrm r}(G;\Omega)$ and $D=C(G^{(0)})$. The following
are equivalent: $\ell^1_{\mathrm b}(G;\mathbb{R})=0$; every derivation of $A$ is
inner; every derivation of $A$ vanishing on $D$ is inner;
$\ell^D_{\operatorname{Aut}}(A)\leq\tfrac12$; $\ell_{\operatorname{Aut}}(A|D)\leq\tfrac12$;
$\ell_{\operatorname{Aut}}(A)\leq\tfrac12$; $\operatorname{Inn}^D(A)$ is a
$\boldsymbol\Sigma^0_3$ subset of $\operatorname{Aut}^D(A)$; the pair $(A,D)$ does
not have the diagonal Akemann–Pedersen–Elliott property of
Definition 6.5 of {cite}`LupiniNormalizer2026`. Moreover
$\ell_{\operatorname{aut}}(A|D)=\ell_{\operatorname{aut}}(A)=\ell^1_{\mathrm b}(G;\mathbb{R})$
(Corollary 4.38 of {cite}`LupiniCartanLength2026`). This answers
(Problem 7.18 of {cite}`LupiniNormalizer2026`), which asked whether these equivalences
hold without an exact reference twist.
:::

:::{prf:proof}
This is {prf:ref}`cor-dlc-five-residual-exact-witness-outer-vanishing`: the
condition $\operatorname{out}(A)=0$ says that every derivation of $A$ is inner,
since every derivation of a C*-algebra is a combination of two $*$-derivations,
and $\operatorname{out}(A|D)=0$ says the same of the derivations vanishing on $D$.
:::

*Proof summary.* The dictionary of
{prf:ref}`thm-la-dlc-comparison`(1) and {prf:ref}`cor-la-dlc-residual-collapse`
give $\ell_{\operatorname{aut}}(A|D)=\ell^1_{\mathrm b}(G;\mathbb{R})=\ell_{\operatorname{aut}}(A)$
and $\ell^D_{\operatorname{Aut}}(A)=\ell^1(G;\mathbb{T})=\ell_{\operatorname{Aut}}(A|D)
=\ell_{\operatorname{Aut}}(A)$. The relative first dichotomy for Cartan inclusions
(Theorem 5.21 of {cite}`LupiniNormalizer2026`) identifies the vanishing of
$\operatorname{out}(A|D)$ with the bounds by $\tfrac12$. If
$\operatorname{out}(A|D)\neq0$ the pair has the diagonal APE property
(Proposition 6.13 of {cite}`LupiniNormalizer2026`), and the diagonal APE property forces
$\ell^D_{\operatorname{Aut}}(A)\geq1$ and prevents $\operatorname{Inn}^D(A)$ from being
$\boldsymbol\Sigma^0_3$ (Proposition 6.9 of {cite}`LupiniNormalizer2026`).

:::{prf:remark} Remark 4.39 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-unconditional-residual-comparison

{prf:ref}`cor-dlc-five-residual-exact-witness-outer-vanishing` removes
the exact-reference-twist hypothesis from all nine equivalences and
the length identity of Theorem 6.23 of {cite}`LupiniNormalizer2026`.
It therefore answers (Problem 7.18 of {cite}`LupiniNormalizer2026`)
in full. The diagonal APE property is also independent of the twist by
Lemma 6.21 of {cite}`LupiniNormalizer2026`.
:::

:::{prf:remark} Sharpness of residual topological principality, Remark 4.40 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-five-residual-effectiveness-sharpness

Residual topological
principality cannot be replaced by effectiveness or topological principality
in the preceding corollary. {prf:ref}`prop-dlc-five-postliminary-residual-sharpness` below supplies a compact amenable
effective and topologically principal groupoid which is not residually
topologically principal, together with an exact twist whose associated
Cartan pair has dynamical length 

$$
(0,0,1,0,1).
$$

This violates $\ell_{\mathrm{aut}}(A)=\ell_{\mathrm{b}}^1(G;\mathbb{R})$.
:::

(sec-dlc-nuclearity-exactness-and-sharpness)=
### Nuclearity, exactness, and sharpness

The length comparison now requires residual topological principality
alone. The hypotheses below provide additional nuclearity or exactness
information. Recall that $G$ is *Kirchberg–Wassermann exact* when
its reduced crossed-product functor preserves short exact sequences of
$G$-$C^*$-algebras
(Definition 8.3 of {cite}`AnantharamanDelaroche2026`).

:::{prf:proposition} Twist-uniform nuclearity, Proposition 4.41 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-five-twist-uniform-nuclearity

Let $G$ be a locally compact
Hausdorff étale groupoid. Then 

$$
\begin{split}
G\text{ is amenable} &\Longleftrightarrow C_{\mathrm{r}}^*(G;\Omega)\text{
is nuclear for some twist }\Omega\to G \\
&\Longleftrightarrow C_{\mathrm{r}}^*(G;\Omega)\text{ is nuclear for every
twist }\Omega\to G.
\end{split}
$$ (eq-dlc-five-nuclearity-some-every-twist)
:::

:::{prf:proof}
This is Theorem 5.4 of {cite}`Takeishi2014`, applied to Fell line
bundles.
:::

Here exactness of a $C^*$-algebra means tensor-product exactness;
exactness of a twist refers to its invariant-open restriction sequences.
Additional implications from a further preprint are recorded in {prf:ref}`rem-dlc-newex-scope`. We use strong surjectivity in
the sense of Definition 1.25 of {cite}`AnantharamanDelaroche2026`:
the unit map is surjective, each range fibre maps onto the corresponding
range fibre, and $(r,c)$ is open onto the appropriate fibre product.

:::{prf:corollary} Exactness and nuclearity in the residual setting, Corollary 4.42 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-sources-residual-collapse

Let $(A,D)$ be a separable
unital Cartan pair whose Weyl groupoid $G$ is residually topologically
principal, and let $\Sigma\to G$ be its Weyl twist. Suppose that at least one
of the following holds:

- (i) $A$ is nuclear;
- (ii) $G$ is topologically weakly amenable in the sense of
  Definition 5.5 of {cite}`Pacheco2025`;
- (iii) $\operatorname{dad}(G)<\infty$;
- (iv) $G$ admits a uniformly fibrewise coarse length function with
  polynomial growth, in the sense of
  Definitions 2.2 and 2.4 of {cite}`AustadBonicke2026`;
- (v) the dynamic asymptotic dimension growth of $G$, in the sense of
  Definition 4.6 of {cite}`WangWangZhangZhou2026`, is at most
  $t^\alpha$ for some $0<\alpha<1$;
- (vi) $G$ admits a locally proper continuous homomorphism into a locally
  compact groupoid with Haar system that is amenable at infinity;
- (vii) $G$ is a partial transformation groupoid of an exact discrete group;
- (viii) $G$ is the middle groupoid in an extension of second-countable locally
  compact Hausdorff groupoids, in the sense of Section 5 of {cite}`LaLonde2019`, whose kernel and quotient are
  Kirchberg–Wassermann exact;
- (ix) $G$ is the middle groupoid in an extension as in (viii) whose
  kernel is inner exact and whose quotient is Kirchberg–Wassermann exact.

For every twist $\Omega\to G$, put $A_\Omega=C_{\mathrm{r}}^*(G;\Omega)$. In
cases (i), (iii), (iv), and (v), every
$A_\Omega$ is nuclear and every twist is exact. In cases (ii)
and (ix), $G$ is inner exact. In cases
(vi), (vii), and (viii), $G$ is
Kirchberg–Wassermann exact; consequently every $A_\Omega$ is exact
as a $C^*$-algebra and every twist is exact.
Independently of these additional hypotheses, residual topological
principality gives

$$
\ell_{\mathrm{b}}^1(G;\mathbb{R})=\ell_{\mathrm{aut}}(A_\Omega),\qquad
\ell^1(G;\mathbb{T})=\ell_{\mathrm{Aut}}(A_\Omega|D) =\ell_{\mathrm{Aut}
}(A_\Omega),
$$ (eq-dlc-five-sources-residual-collapse)

and all the conclusions of {prf:ref}`cor-dlc-five-length-principal-inner-exact` hold simultaneously for every twist.
:::

:::{prf:proof}
In case (i), {prf:ref}`prop-dlc-five-twist-uniform-nuclearity`,
applied to the Weyl twist, makes $G$ amenable and makes every $A_\Omega$
nuclear. Amenability also makes every twist exact
(Example 4.32 of {cite}`KwasniewskiMeyer2023`).
In case (ii), topological weak amenability implies inner exactness
(Proposition 5.10 of {cite}`Pacheco2025`), so the trivial twist is
an exact witness.

In case (vi), Proposition 6.8 of {cite}`AnantharamanDelaroche2026` makes $G$ amenable at
infinity. In case (vii), Proposition 6.12 of {cite}`AnantharamanDelaroche2026` makes $G$ strongly amenable
at infinity. Since $G$ is second
countable and étale, Lemma 6.15 and
Proposition 9.2 of {cite}`AnantharamanDelaroche2026` then makes $
G$ Kirchberg–Wassermann exact in cases (vi) and (vii).
 
In case (viii), LaLonde's extension theorem (Theorem 5.4 of {cite}`LaLonde2019`) makes $G$ Kirchberg–Wassermann exact.
Thus, in cases (vi), (vii), and (viii),
every $A_\Omega$ is exact by
Theorem 3.6(ii) of {cite}`LaLonde2019`, and every twist is
exact by Theorem 4.14 and Corollary 4.15 of {cite}`LaLonde2019`. In
case (ix), Theorem 5.5 of {cite}`LaLonde2019` makes $G$
inner exact; no claim is made in that case that every twist is exact.
 
In case (iii), finite dynamic asymptotic dimension implies
amenability (Theorem 6.3 of {cite}`WangWangZhangZhou2026`).

Austad and Bönicke's revised theorem gives topological amenability
for a uniformly fibrewise coarse length function of subexponential growth
(Theorem 3.5 of {cite}`AustadBonicke2026`); polynomial growth
in case (iv) suffices. The main amenability theorem
(Theorem 6.4 of {cite}`WangWangZhangZhou2026`)
gives amenability in case (v); its $\sigma$-compactness and
compact-unit-space hypotheses hold here. {prf:ref}`prop-dlc-five-twist-uniform-nuclearity`
gives nuclearity for all twists in these amenable cases. The length
equalities are {prf:ref}`cor-dlc-five-length-principal-inner-exact`,
which now applies without any of the additional hypotheses.
:::

:::{prf:remark} Additional implications, Remark 4.43 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-newex-scope

A further preprint of LogicArtificialis {cite}`LupiniExactness2026` gives the
following additional implications for the Cartan pair and Weyl groupoid of
{prf:ref}`cor-dlc-five-sources-residual-collapse`:

- (a) If $A$ is exact as a $C^*$-algebra, then $G$ is
  Kirchberg–Wassermann exact (Corollary 1.3 of {cite}`LupiniExactness2026`).
- (b) If $G$ admits a continuous strongly surjective homomorphism into
  a second-countable locally compact Hausdorff groupoid with a Haar
  system that is amenable at infinity, and the kernel is amenable at
  infinity, then $G$ is amenable at infinity (Theorem 1.5 of {cite}`LupiniExactness2026`).
  The open-range and open-source hypotheses hold for $G$
  by étaleness and for the target by its Haar system. Consequently,
  $G$ is Kirchberg–Wassermann exact
  (Lemma 6.15 and Proposition 9.2 of {cite}`AnantharamanDelaroche2026`).

These implications rest on that preprint, whose proofs are not reproduced here. In either case, every twisted
reduced algebra is exact and every twist is exact
(Theorems 3.6(ii), 4.14 and Corollary 4.15 of {cite}`LaLonde2019`).
No length conclusion in this paper depends on either implication.
In (a), tensor-product exactness of the given algebra $A$
is intended, rather than exactness of its Weyl twist's restriction
sequences; the cited preprint requires no inner-amenability or groupoid-equivalence hypothesis.

In condition (v) of {prf:ref}`cor-dlc-five-sources-residual-collapse`,
the exponent bound $t^\alpha$, $0<\alpha<1$, is the available general
groupoid theorem; the broader subexponential statement in
Corollary 4.21 of {cite}`WangWangZhangZhou2026` concerns coarse
groupoids. The partial-action condition (vii) is stated
separately because the canonical homomorphism into the acting group
need be neither locally proper nor strongly surjective. Amenability at
infinity, local properness, and strong surjectivity have the meanings in
Definitions 6.1, 1.29, and 1.25 of {cite}`AnantharamanDelaroche2026`.
The extension theorem in (b) requires neither an
open kernel nor an étale source or target. It asserts amenability
at infinity, without an additional claim of strong amenability at infinity.
:::

:::{prf:remark} Length comparison without an exact reference twist, Remark 4.44 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-five-no-exact-reference-twist

{prf:ref}`cor-dlc-five-length-principal-inner-exact`
and {prf:ref}`cor-dlc-five-residual-exact-witness-outer-vanishing` answer
(Problem 7.18 of {cite}`LupiniNormalizer2026`) in full, including
the diagonal APE and descriptive-complexity criteria, without an exact
reference twist. In particular, the quintuple
$(0,\tfrac12,1,\tfrac12,1)$ cannot occur for a residually topologically
principal Weyl groupoid. The geometric proof avoids identifying a
reduced restriction algebra with a quotient. Such an identification
still requires exactness: for an invariant open $U\subseteq G^{(0)}$
and $F=G^{(0)}\setminus U$, the canonical ideal
$J_U=C_{\mathrm r}^*(G|_U;\Sigma|_U)$ can be properly contained in the
kernel $I_F$ of restriction to $F$. Although
$J_U\cap D=I_F\cap D=C_0(U)$, the ideal $I_F/J_U$ in $A_\Sigma/J_U$
can be nonzero and disjoint from the image of $D$. Residual topological
principality makes the reduced $F$-pair Cartan, but does not by itself
identify it with this quotient. The exactness conclusion of
{prf:ref}`thm-dlc-geo-thm-main` applies when $H_b^1(G;\mathbb R)=0$.
:::

:::{prf:corollary} Postliminary finite-connecting-order dichotomy, Corollary 4.45 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-postliminary-finite-orc-dichotomy

Let $(A,D)$ be a separable
unital Cartan pair with Weyl twist $\Sigma\to G$, where $G$ is residually
topologically principal. Suppose that $A$ is postliminary and that $\operatorname{inn}
(A)$ is norm closed in $\operatorname{aut}(A)$, equivalently, 

$$
\operatorname{Orc}(\operatorname{Prim}(A))<\infty.
$$

This norm-closedness hypothesis holds, in particular, when $A$ has the
centre-quotient property: that property is equivalent to weak centrality
(Corollary 3.9 of {cite}`ArchboldGogic2022`), and {prf:ref}`prop-dlc-five-weak-central-first-band` deduces norm closedness from weak
centrality. For every twist $\Omega\to G$, put $A_\Omega=C_{\mathrm{r}
}^*(G;\Omega)$. Then 

$$
\ell(A_\Omega,D)=
\begin{cases}
(0,0,0,0,0), & A\text{ has continuous trace}, \\
(1,1,1,1,1), & A\text{ does not have continuous trace}.
\end{cases}
$$ (eq-dlc-five-postliminary-finite-orc-dichotomy)

In the first case every $A_\Omega$ has continuous trace, and in the second
none does.
:::

:::{prf:proof}
{prf:ref}`prop-dlc-five-weak-central-first-band` bounds all five entries of
the dynamical length by one. {prf:ref}`cor-dlc-five-length-principal-inner-exact` applies simultaneously to all
twists, makes the dynamical lengths of their associated Cartan pairs equal,
and restricts the common value to 

$$
\left\{(0,0,0,0,0),
(0,\tfrac12,0,\tfrac12,\tfrac12),(1,1,1,1,1)\right\}.
$$

If $A$ has continuous trace, {eq}`eq-dlc-five-exact-zero-fibre` gives zero
dynamical length. Conversely, if $\ell_{\mathrm{aut}}(A)=0$, {prf:ref}`cor-dlc-five-zero-derivation-structural` decomposes $A$ into a continuous-trace
summand and finitely many simple unital summands. Every simple unital
postliminary $C^*$-algebra is a matrix algebra, so this finite direct sum has
continuous trace. Thus failure of continuous trace forces $\ell_{\mathrm{aut}
}(A)>0$, and {eq}`eq-dlc-five-principal-inner-exact-low-trichotomy` leaves only
$(1,1,1,1,1)$. Thus the
dynamical length of the original Cartan pair equals $(0,0,0,0,0)$ exactly
when $A$ has continuous trace, and otherwise equals $(1,1,1,1,1)$. The
preceding twist-independence propagates the selected value to every twist.
The continuous-trace assertion for the other twists also follows from 
{eq}`eq-dlc-five-continuous-trace-twist-independence`.
:::

:::{prf:proposition} Residual topological principality cannot be omitted, Proposition 4.46 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-five-postliminary-residual-sharpness

There is a separable unital
Cartan pair $(A,D)$ whose Weyl groupoid is compact Polish, amenable,
effective, and topologically principal, but not residually topologically
principal, and whose Weyl twist is exact, such that $A$ is subhomogeneous
(hence postliminary), has the centre-quotient property, and does not have
continuous trace. Its dynamical length is 

$$
\ell(A,D)=(0,0,1,0,1).
$$ (eq-dlc-five-dimension-drop-counterexample-length)

Consequently, residual topological principality in {prf:ref}`cor-dlc-five-postliminary-finite-orc-dichotomy` cannot be omitted or replaced
merely by effectiveness or topological principality, even in the compact
amenable case.
:::

:::{prf:proof}
Let $H=(\mathbb{Z}/2\mathbb{Z})^2$, written additively, and take the
normalized scalar cocycle 

$$
\sigma\bigl((a,b),(c,d)\bigr)=(-1)^{bc}.
$$

If $U$ and $V$ are the twisted canonical unitaries associated with $(1,0)$
and $(0,1)$, then 

$$
U^2=V^2=1,\qquad UV=-VU,
$$

and hence $C^*(H,\sigma)\cong M_2$.

Let 

$$
X=\bigl(H\times[0,1]\bigr)/\bigl(H\times\{0\}\bigr)
$$

be the cone on the discrete space $H$, and let $H$ act by translation on the
first coordinate. Put $G=X\rtimes H$. The action is free away from the cone
point $v$, while every nonidentity element of $H$ has fixed-point set $\{v\}$
, which has empty interior. Thus $G$ is compact, Hausdorff, étale,
effective, and topologically principal. It is not residually topologically
principal, since the reduction to the closed invariant set $\{v\}$ is the
one-object groupoid $H$.

Let $\Sigma_\sigma\to G$ be the twist induced by $\sigma$, and put 

$$
A=C_{\mathrm{r}}^*(G;\Sigma_\sigma) =C(X)\rtimes_{\sigma,\mathrm{r}}H,\qquad
D=C(X).
$$

The regular-field representation identifies 

$$
A\cong J_{2,2}:= \bigl\{F\in C([0,1],M_4):F(0)\in M_2\otimes1_2\bigr\}.
$$ (eq-dlc-five-dimension-drop-counterexample-algebra)

Here are the details of the identification. For $a=\sum_{g\in H}f_gu_g$ in
the algebraic twisted crossed product, the regular representation on the
free orbit at height $t>0$ is 

$$
\pi_t(a)=\sum_{g\in H}D_{g,t}\lambda_g^\sigma,
$$

where $D_{g,t}$ is diagonal and its entries are the values of $f_g$ on that
orbit. As $t\downarrow0$, continuity on the cone gives $D_{g,t}
\longrightarrow f_g(v)1$. Hence, before making any unitary change of
coordinates, the endpoint lies in the twisted left regular image $
\lambda^\sigma(C^*(H,\sigma))$. Conversely, every matrix in $M_4$ has a
unique expansion $\sum_{g\in H}D_g\lambda_g^\sigma$ with diagonal $D_g$.
Thus a continuous field whose endpoint belongs to $\lambda^\sigma(C^*(H,
\sigma))$ has continuous diagonal coefficients $D_{g,t}$ that become scalar
at zero. Their diagonal entries therefore extend uniquely to functions $
f_g\in C(X)$. This proves that the regular-field image is precisely 

$$
\bigl\{F\in C([0,1],M_4): F(0)\in\lambda^\sigma(C^*(H,\sigma))\bigr\}.
$$

The twisted left regular representation has multiplicity two; conjugating
the entire field by a fixed unitary that carries its image onto $
M_2\otimes1_2$ now proves 
{eq}`eq-dlc-five-dimension-drop-counterexample-algebra`.

Under this identification $D$ is the corresponding degenerate Cartan
subalgebra of $J_{2,2}$, the case $m=2$ of Example 4.3 of {cite}`BarlakRaum2021`. One can also verify the Cartan axioms
directly: topological principality gives maximal abelianness, the canonical
expectation onto $D$ is faithful, and the twisted bisection sections (in
this case the elements $fu_g$) normalize $D$ and linearly span a dense
subalgebra of $A$. Renault reconstruction identifies the Weyl groupoid and
Weyl twist of $(A,D)$ with $G$ and $\Sigma_\sigma$, respectively (
Theorem 5.9 of {cite}`Renault2008`).

The model {eq}`eq-dlc-five-dimension-drop-counterexample-algebra` shows that $A$
is unital and $4$-subhomogeneous. Its centre is $C([0,1])1$, and its central
fibres are $M_2$ at zero and $M_4$ at every positive point. Thus $\operatorname{Prim}
(A)\cong[0,1]$, every primitive ideal is maximal, and distinct maximal
ideals have distinct intersections with the centre. Hence $A$ is weakly
central and therefore has the centre-quotient property (Corollary 3.9 of {cite}`ArchboldGogic2022`). It is not continuous trace. Indeed,
if a positive section has rank one in the endpoint representation $M_2$,
then its boundary matrix in the continuous-field model is $a(0)\otimes1_2$,
of rank two. Continuity of the eigenvalues keeps at least two eigenvalues
bounded away from zero at all sufficiently small positive levels, so Fell's
local rank-one condition fails at zero.

Finally, $X$ is connected and $G$ is compact, effective, and nonprincipal.
{prf:ref}`cor-dlc-five-compact-finite-component-rigidity` therefore gives 
{eq}`eq-dlc-five-dimension-drop-counterexample-length`. Since $H$ is finite, $G$
and all of its invariant reductions are amenable. Their full and reduced
twisted algebras agree, and the full restriction sequence is exact
(Theorem 1 and Lemma 9 of {cite}`SimsWilliams2013`); hence $\Sigma_\sigma$ is exact. This
completes the proof.
:::

:::{prf:corollary} Finite primitive spectrum with twist-uniform conclusion, Corollary 4.47 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-principal-inner-exact-finite-primitive

Let $G$ be a locally
compact Polish residually topologically principal étale groupoid with
compact unit space. Fix a twist $\Sigma\to G$, put $A_\Sigma=C_{\mathrm{r}}^*(G;\Sigma)$, and assume that $
\operatorname{Prim}(A_\Sigma)$ is finite. For every twist $\Omega\to G$, write $
A_\Omega=C_{\mathrm{r}}^*(G;\Omega)$. Then 

$$
\ell(A_\Omega,C(G^{(0)}))=
\begin{cases}
(0,0,0,0,0), & G\text{ is compact}, \\
(0,\tfrac12,0,\tfrac12,\tfrac12), & G\text{ is noncompact and }
\operatorname{Prim}(A_\Sigma)\text{ is Hausdorff}, \\
(1,1,1,1,1), & \operatorname{Prim}(A_\Sigma)\text{ is non-Hausdorff}.
\end{cases}
$$ (eq-dlc-five-finite-primitive-trichotomy)

No amenability hypothesis is required.
:::

:::{prf:proof}
Since $\operatorname{Prim}(A_\Sigma)$ is finite, it has finite connecting order.
Hence {prf:ref}`cor-dlc-five-universal-first-level` bounds every entry of $
\ell(A_\Sigma,C(G^{(0)}))$ by one; {prf:ref}`cor-dlc-five-length-principal-inner-exact` then restricts the common dynamical
length of all associated Cartan pairs to $(0,0,0,0,0)$, the basic-half
value, or $(1,1,1,1,1)$. {prf:ref}`cor-dlc-five-principal-zero-sheet-collapse` identifies the zero case with
compactness.

Suppose that $\operatorname{Prim}(A_\Sigma)$ is finite Hausdorff. It is discrete,
and the corresponding complementary ideals give a finite central direct-sum
decomposition of $A_\Sigma$ into simple unital algebras. Sakai's theorem (Theorem, p. 205 of {cite}`Sakai1968`), applied summandwise, gives $\ell_{\mathrm{aut}
}(A_\Sigma)=0$. If $G $ is noncompact, zero dynamical length is excluded, so
{prf:ref}`cor-dlc-five-exact-absolute-small-fibres` gives the basic-half
dynamical length.

If $\operatorname{Prim}(A_\Sigma)$ is non-Hausdorff, then $\ell_{\mathrm{aut}
}(A_\Sigma)\neq0$. Indeed, if $\ell_{\mathrm{aut}}(A_\Sigma)=0$, then
{prf:ref}`cor-dlc-five-zero-derivation-structural` would express $A_\Sigma$
as a finite direct sum of a continuous-trace algebra and simple unital
algebras. Its primitive spectrum would then be Hausdorff, a contradiction.
The only remaining dynamical length is $(1,1,1,1,1)$.
:::

(sec-dlc-successor-exclusion)=
## Exclusion of lower fractions at successor ordinals

We now exclude all the lower successor fractions on the scale fixed in
[](#sec-dlc-part-two-input). The absolute assertion requires no Cartan
subalgebra or additional regularity hypothesis on the algebra.

:::{prf:theorem} Successor lower-fraction exclusion, Theorem 5.1 of {cite}`LupiniCartanLength2026`
:label: thm-dlc-absolute-successor-exclusion

For every separable unital $C^*$-algebra $A$ and every countable successor
ordinal $\sigma$,

$$
 \ell_{\mathrm{aut}}(A)\ne\sigma+\tfrac12-\varepsilon,
 \qquad
 \ell_{\mathrm{Aut}}(A)\ne\sigma+\tfrac12-\varepsilon.
$$ (eq-dlc-absolute-successor-exclusion)
:::

The proof proceeds through compact incidence ranges. We first establish
a $\mathbf{\Sigma}^0_3$ obstruction for a Banach space included in a
Fréchet space. Compact graph separation then produces this obstruction
whenever the next incidence completion is proper. Increasing countable
families of compact relations handle the canonical limit topologies.
Finally, additive relativization and the scalar presentation of the first
derivation residual give {eq}`eq-dlc-absolute-successor-exclusion`.

(sec-dlc-an-additive-obstruction-in-fr-echet-covers)=
### An additive obstruction in Fréchet covers

All vector spaces in this section are real. A Banach denominator always
carries its intrinsic Banach topology. The next lemma isolates the Vaught
regularization argument in proof of Proposition 12, Section 2.2 of {cite}`LupiniCorrigendum2026`.
Its proof uses only additive membership and is included in full.

:::{prf:lemma} Lemma 5.2 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-inc-lem-regularization

Let $N$ be a separable Banach space continuously and injectively
included in a separable Fréchet space $Y$. If
$N\in\mathbf{\Sigma}^0_3(Y)$, there are a $G_\delta$ set $\mathcal F\subseteq Y$
and $t_0>0$ such that

$$
B_N(0,t_0)\subseteq \mathcal F\subseteq N.
$$
:::

:::{prf:proof}
Write $N=\bigcup_j B_j$, with each $B_j$ a $G_\delta$ subset
of $Y$. For each nonempty member $U$ of a countable open basis
of intrinsic $N$, define

$$
\mathcal A_{j,U}=\{y\in Y:\{h\in U:y-h\in B_j\}
                      \text{ is comeager in }U\}.
$$

These sets are contained in $N$. They cover $N$: for $y\in N$,
the Borel sets $\{h\in N:y-h\in B_j\}$ cover the Baire space $N$;
one is nonmeager and hence comeager in some nonempty basic open set.

If $B_j=\bigcap_k O_{j,k}$, with $O_{j,k}$ open in $Y$, membership
in $\mathcal A_{j,U}$ says that for every $k$ and every nonempty basic open
$W\subseteq U$, some $h\in W$ satisfies $y-h\in O_{j,k}$.
Each such existential condition is open in $Y$, so $\mathcal A_{j,U}$
is $G_\delta$ in $Y$.

It is also closed in intrinsic $N$. Indeed, for $y\in N$, because
$B_j$ is $G_\delta$ in $N$,

$$
y\in \mathcal A_{j,U}\quad\Longleftrightarrow\quad
y-U\subseteq\overline{B_j}^{\,N}.
$$

The right side is an intersection of closed conditions on $y$.
Baire category in $N$ therefore gives an $\mathcal A_{j,U}$ with nonempty
intrinsic interior. Translate that set by a point of its interior
to obtain $\mathcal F$ containing a ball about zero.
:::

:::{prf:theorem} Terminal $c_0$ obstruction, Theorem 5.3 of {cite}`LupiniCartanLength2026`
:label: thm-dlc-inc-thm-terminal

Let $N$ be a separable Banach space continuously and injectively
included in a separable Fréchet space $Y$. Suppose $u_n\in N$
satisfy $\|u_n\|_N=1$,

$$
\sum_n \mathfrak p(u_n)<\infty
\quad\text{for every continuous seminorm }\mathfrak p\text{ on }Y,
\qquad
\left\|\sum_n a_nu_n\right\|_N\leq C\max_n|a_n|
$$

for every finitely supported real sequence $a$, with a fixed $C$.
Then $N\notin\mathbf{\Sigma}^0_3(Y)$.
:::

:::{prf:proof}
Suppose otherwise and choose $\mathcal F,t_0$ as in
{prf:ref}`lem-dlc-inc-lem-regularization`. Put $t=t_0/(2C)>0$ and
$\mathcal K=[-t,t]^{\mathbb N}$. The series

$$
\Phi(a)=\sum_n a_nu_n
$$

converges in $Y$ for $a\in \mathcal K$, and defines a product-continuous map:
its partial sums converge uniformly for every continuous seminorm.
The set $\mathcal D=(\Phi|_{\mathcal K})^{-1}(\mathcal F)$ is $G_\delta$ in $\mathcal K$ and contains
all finitely supported points of $\mathcal K$, by the $c_0$ estimate and
$Ct<t_0$.

For any $b\in \mathcal K$, the compact box

$$
\mathcal K_b=\mathcal K\cap(b+\mathcal K)
=\prod_n[\max(-t,b_n-t),\min(t,b_n+t)]
$$

has nondegenerate factors containing zero. Its finitely supported
points are dense and lie in $\mathcal D$, so $\mathcal D\cap \mathcal K_b$ is comeager in
$\mathcal K_b$. The same reasoning on $\mathcal K_b-b$, whose factors also contain
zero, shows that $(b+\mathcal D)\cap \mathcal K_b$ is comeager in $\mathcal K_b$.
Choose $c$ in their intersection. Then $\Phi(c)$ and
$\Phi(c-b)$ belong to $\mathcal F\subseteq N$, so
$\Phi(b)=\Phi(c)-\Phi(c-b)\in N$.
Thus $\Phi(\mathcal K)\subseteq N$.

Now restrict to the Cantor cube:

$$
\Psi:2^\mathbb N\longrightarrow N,\qquad
\Psi(a)=\sum_n t a_nu_n.
$$

It is continuous into $Y$ and Borel into intrinsic $N$, by
Lusin–Souslin (Theorem 15.1 and Corollary 15.2, p. 89 of {cite}`Kechris1995`)
applied to the inclusion $N\hookrightarrow Y$. In particular, the
inverse of the inclusion on its Borel image is Borel into intrinsic $N$.
Cover $N$ by countably many balls of radius $t/4$.
The preimage of one ball is comeager in a nonempty basic cylinder.
If $\mathcal A$ is this preimage and $\iota_n$ flips a coordinate beyond those
fixed by the cylinder, then $\mathcal A\cap\iota_n^{-1}(\mathcal A)$ is comeager in that
cylinder and hence nonempty. Thus two points differing only at coordinate
$n$ have images in the same ball.
Their intrinsic distance is less than $t/2$, but their difference
is $\pm t u_n$, of norm $t$. This contradiction proves the theorem.
:::

(sec-dlc-compact-relations-and-continuous-separation)=
### Compact relations and continuous separation

Throughout this section, $K$ is a nonempty compact metrizable space and
$C(K)$ denotes $C(K,\mathbb R)$. For a nonempty compact $J\subseteq K$,
write $\operatorname{osc}_J f=\max_J f-\min_J f$. For a reflexive symmetric relation $F$ on
$K$, write $F^m$ for the pairs joined by a path of length at most $m$,
$F^0=\Delta_K$, and

$$
 \operatorname{Eq}(F)=\bigcup_{m\geq0}F^m,
 \qquad \mathsf d_F(x,y)=\min\{m:(x,y)\in F^m\},
$$

with distance $\infty$ when no such path exists. For compact $F$, each
$F^m$ is compact, so $\mathsf d_F$ is lower semicontinuous. Its discrete metric
topology refines the given topology. Thus $(K,\mathsf d_F)$ is a compact
topometric space and is normal in the sense of
Definitions 0.1 and 1.2 of {cite}`BenYaacov2013`.
The topometric Urysohn lemma
(Theorem 1.6, p. 6 of {cite}`BenYaacov2013`) implies the following:
if $\mathcal A,\mathcal B\subseteq K$ are nonempty closed sets and $0<t<\mathsf d_F(\mathcal A,\mathcal B)$, there
is a continuous $u:K\to[0,1]$ with $u|_{\mathcal A}=0$, $u|_{\mathcal B}=1$, and

$$
 \sup_{(x,y)\in F}|u(x)-u(y)|\leq t^{-1}.
$$ (eq-dlc-inc-eq-urysohn)

This also applies when the distance is infinite.

For a compact reflexive symmetric relation $F$, put

$$
 T_Ff(x,y)=f(x)-f(y),\quad I_F=\ker T_F,\quad
 N_F=T_FC(K),\quad P_F=\overline{N_F}^{\,C(F)}.
$$

The intrinsic norm on $N_F$ is the quotient norm of $C(K)/I_F$.
If $R$ is an equivalence relation and $Q=\overline R$, then continuous
$R$-invariance is equivalent to continuous $Q$-invariance.

:::{prf:lemma} Compact graph geometry, Lemma 5.4 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-inc-lem-graph-geometry

Let $R$ be an equivalence relation on $K$ and $Q=\overline R$.

- (i) If finitely many radius-four $Q$-balls cover $K$, then
  $\operatorname{Eq}(Q)$ has finitely many clopen classes, each of finite
  $Q$-graph diameter.
- (ii) If $\mathsf d_Q(x_n,x_m)>4$ whenever $n\ne m$, then, after passing to a
  subsequence, the sets $\overline{R[x_n]}$ have open neighbourhoods with
  pairwise disjoint closures.
:::

:::{prf:proof}
For (i), every class contains one of the finitely many centres. In each
class choose a centre as representative and finite $Q$-paths joining the
other centres to it. A common finite bound $m_0$ for their lengths shows
that the class is the compact ball of radius $m_0+4$ about its
representative. There are finitely many classes, so each is clopen and
has diameter at most $2m_0+8$.

For (ii), put $C_n=\overline{R[x_n]}$. Then $C_n^2\subseteq Q$, and
the $C_n$ are pairwise disjoint: an intersection gives a path of length
two between the centres. The hyperspace of nonempty compact subsets of
$K$, equipped with the Hausdorff metric of a compatible metric on $K$,
is compact. Pass to a subsequence converging there to $L$. Closedness of $Q$
gives $L^2\subseteq Q$. The limit $L$ meets at most one $C_n$, since
points $z_n\in C_n\cap L$, $z_m\in C_m\cap L$ would give
$x_n\,Q\,z_n\,Q\,z_m\,Q\,x_m$. Discard that possible term.
Choose an open neighbourhood of one remaining $C_n$ whose closure
misses $L$. Hausdorff convergence puts all sufficiently late $C_m$
outside that closure. Recursively select a late term and a neighbourhood
whose closure misses $L$ and all previously chosen closures. This gives
the required subsequence.
:::

(sec-dlc-increasing-incidence-families)=
### Increasing incidence families

Let $F_1\subseteq F_2\subseteq\cdots\subseteq K^2$ be compact,
reflexive symmetric relations on a compact metrizable space $K$. Put

$$
 R=\operatorname{Eq}\!\left(\bigcup_kF_k\right),\qquad Q=\overline R,
 \qquad I=\{f\in C(K):T_{F_k}f=0\text{ for every }k\}.
$$

Thus $I$ is exactly the continuous $R$-invariant algebra.
Give $N=C(K)/I$ its quotient Banach norm, and define

$$
 Y=\overline{\{(T_{F_k}f)_k:f\in C(K)\}}
       ^{\,\prod_kC(F_k)}.
$$

This is a separable Fréchet space. The diagonal gradient map induces
a continuous injection $N\hookrightarrow Y$, with dense range.
Its defining increasing seminorms restrict on $N$ to

$$
 \mathfrak p_k(f+I)=\|T_{F_k}f\|_{C(F_k)}.
$$

Since the continuous invariant kernels of $R$ and $Q$ coincide,
$N_Q$ is the same intrinsic Banach space $N$.

:::{prf:theorem} Increasing incidence obstruction, Theorem 5.5 of {cite}`LupiniCartanLength2026`
:label: thm-dlc-inc-thm-directed-incidence

If $N_Q\subsetneq P_Q$, there are nonnegative $v_n\in C(K)$
and constants $M_0<\infty$, $\delta>0$ such that

$$
 \sup_{x\in K}\sum_n v_n(x)\leq M_0,\qquad
 \|v_n+I\|_N\geq\delta,
 \qquad
 \sum_n\|T_{F_k}v_n\|_{C(F_k)}<\infty
 \quad\text{for every fixed }k.
$$ (eq-dlc-inc-eq-directed-certificate)

Consequently,

$$
 N\in\mathbf{\Sigma}^0_3(Y)\quad\Longrightarrow\quad N_Q=P_Q.
$$ (eq-dlc-inc-eq-directed-additive)
:::

:::{prf:proof}
We prove the geometric assertion by contraposition. Assume no sequence
satisfying {eq}`eq-dlc-inc-eq-directed-certificate` exists. The kernel $I$
is a closed unital real subalgebra of $C(K)$. The Gelfand representation
of its complexification, or the real Stone–Weierstrass theorem on its
quotient, gives $I=\pi^*C(Z)$ for a continuous surjection
$\pi:K\to Z$ onto a compact metrizable space. Put

$$
 K_z=\pi^{-1}(z),\quad
 \mathcal E=\{(x,y):\pi(x)=\pi(y)\},\quad
 F_{k,z}=F_k\cap K_z^2,\quad
 R_z=R\cap K_z^2,\quad Q_z=\overline{R_z}^{\,K_z^2}.
$$

Every $F_k$-edge stays in one fibre. Hence
$R_z=\operatorname{Eq}(\bigcup_kF_{k,z})$, and $Q_z\subseteq Q$.
For later use, set

$$
 I_z=\{u\in C(K_z):T_{F_{k,z}}u=0\text{ for all }k\},
 \qquad N_z=C(K_z)/I_z
$$

with its intrinsic quotient norm. The global quotient norm is

$$
 \|f+I\|_N=\frac12\sup_{z\in Z}\operatorname{osc}_{K_z}f.
$$ (eq-dlc-inc-eq-directed-quotient)

Indeed, every invariant is constant on each $K_z$, giving the lower
bound. For the reverse bound, let $t$ be the right-hand side and fix
$\theta>0$. For each $z$, let $c_z$ be the midpoint of the extreme
values of $f$ on $K_z$. The function
$w\mapsto\max_{x\in K_w}|f(x)-c_z|$ is upper semicontinuous, so it is
less than $t+\theta$ on a neighbourhood of $z$. A finite such cover
and a subordinate partition of unity give $c\in C(Z)$ with
$\|f-c\circ\pi\|_\infty\leq t+\theta$. Let $\theta$ tend to zero.

For $v\in C(K)$, each function

$$
 a_{k,v}(z)=\max\{|v(x)-v(y)|:(x,y)\in F_{k,z}\}
$$

is upper semicontinuous, by compactness of $F_k$.

*First, every restricted continuous $R_z$-invariant is
constant.* Suppose otherwise, and extend a nonconstant invariant
$f\in C(K_z,[0,1])$ to $v\in C(K,[0,1])$.
For each $n$, $a_{n,v}(z)=0$. Choose central cutoffs
$\chi_n\in C(Z,[0,1])$ decreasing pointwise, equal to one at $z$,
and supported in $\{w:a_{n,v}(w)<2^{-n}\}$. They may be obtained
by multiplying each new cutoff by the preceding ones. Set
$b_n=(\chi_n\circ\pi)v$. Then

$$
 b_n\downarrow,
 \qquad \|T_{F_n}b_n\|\leq2^{-n},
 \qquad \|b_n+I\|_N\geq\frac12\operatorname{osc}_{K_z}f>0.
$$

For each fixed $k$, $T_{F_k}b_n\to0$, since $F_k\subseteq F_n$
for $n\geq k$. The sequence $(b_n+I)$ cannot be intrinsically
Cauchy: its Banach limit would have zero image in $Y$, hence would
be zero by injectivity, contrary to the displayed lower bound.
Choose successive index pairs $r_j<s_j<r_{j+1}$ with
$\|(b_{r_j}-b_{s_j})+I\|_N\geq\delta>0$.
The functions $v_j=b_{r_j}-b_{s_j}$ are nonnegative and have
pointwise sum at most one. For every fixed $k$, the sufficiently
late terms satisfy

$$
 \|T_{F_k}v_j\|\leq2^{-r_j}+2^{-s_j}.
$$

Thus they satisfy {eq}`eq-dlc-inc-eq-directed-certificate`, a contradiction.

*Second, a sequence satisfying the corresponding estimates on
one fibre lifts to a global such sequence.* By the first step,
$I_z=\mathbb R1$. Suppose $u_j\in C(K_z)$ are nonnegative, have bounded
pointwise sum and $\|u_j+I_z\|_{N_z}\geq\delta>0$, and have summable
$F_{k,z}$-gradients for every fixed $k$. Pass to a subsequence, relabeled $u_n$, with
$\|T_{F_{n,z}}u_n\|<2^{-n}$. Such a subsequence exists because,
for each fixed $n$, those gradient norms tend to zero.
Let $\Lambda:C(K_z)\to C(K)$ be a positive unital linear Dugundji
extension (Theorem 5.1, p. 360, and paragraph 4.3, pp. 358–359 of {cite}`Dugundji1951`).
The extension is a convex combination of point evaluations off $K_z$;
in particular it is positive and sends $1$ to $1$. Thus $\Lambda u_n\geq0$,
and $\sum_{n\leq m}u_n\leq M_01$ implies
$\sum_{n\leq m}\Lambda u_n\leq M_01$ for every $m$. Choose $\eta_n\in C(Z,[0,1])$,
equal to one at $z$, supported where
$a_{n,\Lambda u_n}<2^{1-n}$, and set
$v_n=(\eta_n\circ\pi)\Lambda u_n$. Their pointwise sum is bounded by
the original constant, and
$\|T_{F_n}v_n\|\leq2^{1-n}$. This gives summability on every
fixed $F_k$. Restricting global continuous invariants to the
fibre can only decrease quotient norms, so the global intrinsic
norms retain the local positive lower bound. This proves the lifting
assertion. In particular, our assumption excludes such a sequence
on every fibre.

*Third, every fibre has finite $Q_z$-graph diameter.*
Fix $z$. If no finite union of radius-four $Q_z$-balls covers
$K_z$, greedily choose points $x_n\in K_z$ at mutual
$Q_z$-graph distance greater than four. The compact sets
$C_n=\overline{R_z[x_n]}$ satisfy $C_n^2\subseteq Q_z$.
The Hausdorff-limit argument of {prf:ref}`lem-dlc-inc-lem-graph-geometry`(ii) gives, after
passing to a subsequence, disjoint open sets $U_n\subseteq K_z$
containing $C_n$. Every finite $F_{n,z}$-path from $x_n$
stays in $R_z[x_n]$, so

$$
 \mathsf d_{F_{n,z}}(x_n,K_z\setminus U_n)=\infty.
$$

Topometric Urysohn separation as in {eq}`eq-dlc-inc-eq-urysohn` supplies $u_n\in C(K_z,[0,1])$
with $u_n(x_n)=1$, zero outside $U_n$, and
$\|T_{F_{n,z}}u_n\|\leq2^{-n}$.
Their pointwise sum is at most one, and their intrinsic norms equal
$1/2$, because the restricted continuous invariant kernel consists
of constants. They contradict the preceding lifting assertion.
Hence a finite radius-four cover exists. The finite-cover argument
of {prf:ref}`lem-dlc-inc-lem-graph-geometry`(i) now shows that $\operatorname{Eq}(Q_z)$ has finitely
many clopen classes and finite diameter on each. Indicators of
these classes are continuous $R_z$-invariants; thus there is only
one class. We have proved that some finite integer $m_z$ satisfies

$$
 K_z^2=Q_z^{m_z}.
$$ (eq-dlc-inc-eq-directed-local-diameter)

*Fourth, only finitely many fibres require a diameter bound
larger than one for $Q$.* We claim there are a finite set
$S\subseteq Z$, an index $k$, and an integer $M\geq1$ such that

$$
 R_z\subseteq(F_{k,z})^M\qquad(z\notin S).
$$ (eq-dlc-inc-eq-directed-finite-exceptions)

Otherwise, choose successively distinct $z_n$ and pairs
$(x_n,y_n)\in R_{z_n}$ with
$\mathsf d_{F_n}(x_n,y_n)>2^n$, permitting distance $\infty$.
Pass to a subsequence whose central parameters converge to a point
different from all retained parameters, and choose disjoint open
neighbourhoods $V_n$ of those parameters. If the original indices
are $j_n$, their bounds for $F_{j_n}$ imply the needed bounds
for $F_n$, because $j_n\geq n$.
Topometric Urysohn separation as in {eq}`eq-dlc-inc-eq-urysohn` gives $w_n\in C(K,[0,1])$ with

$$
 w_n(x_n)=0,\quad w_n(y_n)=1,\quad
 \|T_{F_n}w_n\|\leq2^{-n}.
$$

Multiply by a central cutoff equal to one at $z_n$ and supported
in $V_n$. The resulting nonnegative functions have disjoint
nonzero sets, summable gradients on every fixed $F_k$, and
intrinsic quotient norm at least $1/2$, by
{eq}`eq-dlc-inc-eq-directed-quotient`. This contradicts our assumption and
proves {eq}`eq-dlc-inc-eq-directed-finite-exceptions`.
For $z\notin S$, the reverse inclusion in {eq}`eq-dlc-inc-eq-directed-finite-exceptions` holds because
$F_{k,z}\subseteq R_z$ and $R_z$ is an equivalence relation.
Thus $R_z=(F_{k,z})^M$ is a closed equivalence relation. A
nontrivial compact Hausdorff quotient would give a nonconstant
continuous $R_z$-invariant. Consequently

$$
 R_z=K_z^2\subseteq Q\qquad(z\notin S).
$$

Combine this with {eq}`eq-dlc-inc-eq-directed-local-diameter` on the finitely
many exceptional fibres and $Q_z\subseteq Q$. For
$m_*=\max(\{1\}\cup\{m_z:z\in S\})$, we obtain

$$
 \mathcal E\subseteq Q^{m_*},
 \qquad
 \|f+I\|_N\leq\frac{m_*}2\|T_Qf\|_{C(Q)}.
$$

The reverse norm comparison is automatic. Completeness of the
intrinsic quotient therefore gives $N_Q=P_Q$, completing the
contrapositive proof of the geometric assertion.

Finally, put $c_n=\|v_n+I\|_N\geq\delta$ and $u_n=(v_n+I)/c_n$ for a sequence in
{eq}`eq-dlc-inc-eq-directed-certificate`. For every finitely supported real sequence $a$,

$$
 \left\|\sum_n a_nu_n\right\|_N
 \leq\left\|\sum_n(a_n/c_n)v_n\right\|_\infty
 \leq(M_0/\delta)\max_n|a_n|.
$$

Moreover, $\|u_n\|_N=1$, and summability holds for all the defining seminorms of
$Y$, hence for every continuous seminorm. The Fréchet version
of {prf:ref}`thm-dlc-inc-thm-terminal` gives
$N\notin\mathbf{\Sigma}^0_3(Y)$. This proves
{eq}`eq-dlc-inc-eq-directed-additive`.
:::

(sec-dlc-the-canonical-incidence-tower)=
### The canonical incidence tower

Fix a compact reflexive symmetric $F\subseteq K^2$, and write
$N=N_F$, $P=P_F$, and $H_\alpha=s_\alpha^N(P)$, with $H_0=P$.
At a limit ordinal the topology is the projective topology. We record
the relation model, including the gauge calculation needed at limits.

:::{prf:lemma} Successor gauges, Lemma 5.6 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-inc-lem-gauges

Let $B_N$ be the intrinsic closed unit ball of $N$, and put
$C_\alpha=\overline{B_N}^{\,H_\alpha}$. Define the extended gauge

$$
 \mathfrak p_{\alpha+1}(h)=\inf\{t>0:h\in tC_\alpha\},\qquad h\in H_\alpha,
$$

with $\inf\varnothing=+\infty$. Its finite domain
$V_\alpha=\bigcup_{t>0}tC_\alpha$ is Banach for this norm, and

$$
 H_{\alpha+1}=\overline N^{\,(V_\alpha,\mathfrak p_{\alpha+1})}.
$$

This equality respects the canonical topology.
:::

:::{prf:proof}
Every continuous seminorm $\mathfrak q$ on $H_\alpha$ is bounded by a constant
times the intrinsic norm on $N$, and hence by the same constant times
the gauge on $V_\alpha$. The ambient norm on $P$ is at most twice the
gauge, so the latter is a norm. Closedness, convexity, balance, and
scaling of $C_\alpha$ imply that its gauge unit ball is exactly
$C_\alpha$: if the gauge of $h$ is at most one, then
$h/(1+\theta)\in C_\alpha$ for every $\theta>0$, and closedness
allows $\theta\downarrow0$. A gauge-Cauchy sequence converges in $H_\alpha$, and
closedness of these balls gives convergence in the gauge norm.
The linear form of the Solecki construction
(Subsection 4.1, equation (1) of {cite}`LupiniDerivationLength2026`) is

$$
 H_{\alpha+1}=\bigcap_{t>0}\bigl(N+tC_\alpha\bigr).
$$

The right side is the gauge closure of $N$. It is separable Banach;
uniqueness of Polishable group topologies identifies the canonical topology.
:::

:::{prf:lemma} The path gauge, Lemma 5.7 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-inc-lem-path-gauge

For $c\in P_F$ define

$$
 W_F(c)=\sup\left\{\left|\sum_{j=1}^m c(x_{j-1},x_j)\right|:
       m\geq1,\ (x_{j-1},x_j)\in F\right\}.
$$

Then $\mathfrak p_1(c)=\tfrac12W_F(c)$, allowing infinite values. In particular,

$$
 \mathfrak p_1(T_Ff)=\frac12\sup_{(x,y)\in\operatorname{Eq}(F)}|f(x)-f(y)|.
$$
:::

:::{prf:proof}
Uniform limits of gradients are antisymmetric and have zero sums around
finite cycles. Telescoping gives $\mathfrak p_1(c)\geq W_F(c)/2$: the closures of
the quotient unit ball and of $T_F\{f:\|f\|_\infty\leq1\}$ coincide,
using representatives with arbitrarily small excess norm and contraction.

If $W=W_F(c)<\infty$, let $g(x)$ be the supremum of all path sums
starting at $x$, including the empty path. For each fixed length the
maximum is upper semicontinuous, by compactness of the path space.
Thus $g$ is Borel, $0\leq g\leq W$, and prepending an edge and its
reverse shows $g(x)-g(y)=c(x,y)$ on $F$. For every signed regular
Borel measure $\mu$ on $F$, let $\pi_1(x,y)=x$ and $\pi_2(x,y)=y$.
Then $T_F^*\mu=(\pi_1)_*\mu-(\pi_2)_*\mu$ and

$$
 \left|\int_Fc\,d\mu\right|
 =\left|\int_K(g-W/2)\,d(T_F^*\mu)\right|
 \leq (W/2)\|T_F^*\mu\|.
$$

The support function of $T_F\{f:\|f\|_\infty\leq1\}$ at $\mu$ is
$\|T_F^*\mu\|$. Hahn–Banach separation therefore puts $c$ in the
uniform closure of its $W/2$ dilate. This proves the reverse inequality;
the formula on continuous gradients follows by telescoping. The Borel
primitive is used only to compute the gauge of the closed intrinsic ball.
:::

Define increasing compact reflexive symmetric relations by

$$
 \begin{split}
 Q_0&=\overline{\operatorname{Eq}(F)},\qquad
 Q_{\beta+1}=\overline{\operatorname{Eq}(Q_\beta)},\\
 Q_\lambda&=\overline{\bigcup_{\beta<\lambda}Q_\beta}
       \qquad(\lambda\text{ a nonzero limit}).
 \end{split}
$$ (eq-dlc-inc-eq-relation-recursion)

All closures are in $K^2$. The invariant kernels all equal $I_F$,
because continuous invariance extends along paths and through closure.

:::{prf:proposition} The relation model of the tower, Proposition 5.8 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-inc-prop-relation-tower

For every countable ordinal $\beta$, the identification on intrinsic
denominators extends to an isomorphism of canonically topologized spaces

$$
 H_{\beta+1}\cong P_{Q_\beta},\qquad
 \mathfrak p_{\beta+1}(T_Ff)=\frac12\|T_{Q_\beta}f\|_{C(Q_\beta)}.
$$ (eq-dlc-inc-eq-relation-tower)

The norm on the right is half the uniform norm. Inclusions between
successor stages correspond to restriction of gradients.
:::

:::{prf:proof}
{prf:ref}`lem-dlc-inc-lem-gauges` and {prf:ref}`lem-dlc-inc-lem-path-gauge` prove the
first successor case. Applied to $Q_\beta$, they also prove the
successor-of-successor step; scaling the ambient norm leaves closures
unchanged.

Let $\lambda$ be a nonzero countable limit. For $h\in H_\lambda$,

$$
 h\in C_\lambda\quad\Longleftrightarrow\quad
 h\in C_\alpha\text{ for every }\alpha<\lambda.
$$

One direction follows from continuous inclusions. Conversely, a
neighbourhood in the projective topology contains the pullback of a
neighbourhood from one earlier stage; membership in its ball closure
provides an element of $B_N$ in that neighbourhood. Moreover,
$h\in H_{\alpha+1}$ for every $\alpha<\lambda$, and
$C_\alpha\cap H_{\alpha+1}$ is its closed unit ball for
$\mathfrak p_{\alpha+1}$. Applying the equivalence above to every positive
dilate therefore gives, on $H_\lambda$, the extended gauge

$$
 \mathfrak p_{\lambda+1}(h)=\sup_{\alpha<\lambda}\mathfrak p_{\alpha+1}(h).
$$

On $N$, induction identifies this supremum with
$\tfrac12\sup_{Q_\lambda}|T_{Q_\lambda}f|$. {prf:ref}`lem-dlc-inc-lem-gauges`
identifies its completion with $H_{\lambda+1}$, proving
{eq}`eq-dlc-inc-eq-relation-tower`. Restriction agrees on the dense continuous
gradients, and hence on their completions.
:::

:::{prf:corollary} Additive collapse at every stage, Corollary 5.9 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-inc-cor-all-stage-obstruction

For every countable ordinal $\alpha$,

$$
 N\in\mathbf{\Sigma}^0_3(H_\alpha)
 \quad\Longrightarrow\quad H_{\alpha+1}=N.
$$ (eq-dlc-inc-eq-all-stage-obstruction)
:::

:::{prf:proof}
For $\alpha=0$, apply {prf:ref}`thm-dlc-inc-thm-directed-incidence` to the
constant family $F_k=F$, and use
{prf:ref}`prop-dlc-inc-prop-relation-tower`. For a successor $\alpha$,
that proposition identifies $H_\alpha$ with a compact incidence
completion with the same intrinsic denominator. Apply the same
constant-family argument there.

If $\alpha=\lambda$ is a nonzero countable limit, choose a strictly
increasing cofinal sequence $(\beta_k)$ in $\lambda$ and put
$F_k=Q_{\beta_k}$. Their union is already an equivalence relation:
two composable pairs belong to a common $Q_\beta$, and their composite
belongs to $Q_{\beta+1}$, still below $\lambda$. Thus

$$
 R=\bigcup_kF_k=\bigcup_{\beta<\lambda}Q_\beta,
 \qquad \overline R=Q_\lambda.
$$

The canonical topology on $H_\lambda$ is defined on $N$ by the cofinal
seminorms $\tfrac12\|T_{F_k}f\|$. The denominator is dense in this
topology: every neighbourhood contains the pullback of a neighbourhood
from one earlier successor stage, where $N$ is dense. Completeness
therefore identifies $H_\lambda$ with the Fréchet completion in
{prf:ref}`thm-dlc-inc-thm-directed-incidence`, up to the harmless common
factor $1/2$. That theorem gives $N_{Q_\lambda}=P_{Q_\lambda}$, which
is precisely $H_{\lambda+1}=N$ by
{prf:ref}`prop-dlc-inc-prop-relation-tower`.
:::

(sec-dlc-additive-relativization-and-the-absolute-lengths)=
### Additive relativization and the absolute lengths

:::{prf:corollary} Exclusion for compact incidence residuals, Corollary 5.10 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-inc-cor-all-successor-residuals

For every compact incidence pair $N\subseteq P$ and every countable
ordinal $\beta$,

$$
 N\in\mathbf{\Sigma}^0_{1+\beta+2}(P)
 \quad\Longrightarrow\quad H_{\beta+1}=N.
$$ (eq-dlc-inc-eq-transfinite-additive-collapse)

In particular, $\ell_{\mathrm{Ph}}(P/N)$ cannot equal
$\nu+\tfrac12-\varepsilon$ for any countable successor ordinal $\nu$.
:::

:::{prf:proof}
The additive part of Corollary 5.3 of {cite}`LupiniJEMS2026`, applied
to the subgroup $N$, at stage $\beta$ and with residual index $2$, gives

$$
 N\in\mathbf{\Sigma}^0_{1+\beta+2}(P)
 \quad\Longrightarrow\quad N\in\mathbf{\Sigma}^0_3(H_\beta).
$$

This consequence follows from the Vaught-transform lemma preceding that
corollary and remains valid under
Amended Theorem 6.1 of {cite}`LupiniCorrigendum2026`.
{prf:ref}`cor-dlc-inc-cor-all-stage-obstruction` now gives
{eq}`eq-dlc-inc-eq-transfinite-additive-collapse`.

If $\nu=\beta+1$ and the exact residual length were
$\nu+\tfrac12-\varepsilon$, the lower-refinement test would give
$N\in\mathbf{\Sigma}^0_{1+\nu+1}(P)
=\mathbf{\Sigma}^0_{1+\beta+2}(P)$, while the ordinal threshold gives
$H_\nu\ne N$. This contradicts
{eq}`eq-dlc-inc-eq-transfinite-additive-collapse`. The multiplicative component
of the cumulative class $\Gamma_{\nu+\frac12-\varepsilon}$ is already
excluded by this exact rank. No exact shift assertion for arbitrary lower
fractional residuals is needed.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-dlc-absolute-successor-exclusion`.* The absolute comparison (Theorem 9.29 of {cite}`LupiniDerivationLength2026`)
gives $\ell_{\mathrm{Aut}}(A)=\ell_{\mathrm{aut}}(A)$ whenever the latter
is positive, and $\ell_{\mathrm{Aut}}(A)\in\{0,\tfrac12\}$ otherwise.
The case $\sigma=1$ is
Corollary 8.5 of {cite}`LupiniDerivationLength2026`. It remains to exclude an
absolute derivation length $\sigma+\tfrac12-\varepsilon$ with $\sigma>1$.

By Proposition 9.20 and Lemma 9.21 of {cite}`LupiniDerivationLength2026`,
the first derivation residual has a scalar presentation by the gradient
of continuous real functions on a compact metrizable Stone space $K$.
More precisely, the denominator is $T_{F_0}C(K)$ with its intrinsic quotient
Banach norm, for a symmetric incidence relation $F_0\subseteq K^2$ whose
closure contains the diagonal. The ambient is its uniform completion.
Passing to $F=\overline{F_0}$ preserves the gradient uniform norm and its
kernel, so it preserves both the ambient completion and the intrinsic
denominator. The resulting compact incidence pair $N_F\subseteq P_F$
has the same canonical stages and additive, multiplicative, and
difference-class tests as the first residual. These scalar presentation
results apply to every separable unital algebra.

The defining derivation normalisation
(Definition 6.3 of {cite}`LupiniDerivationLength2026`) is

$$
 \ell_{\mathrm{aut}}(A)=1+\ell_{\mathrm{Ph}}(P_F/N_F)
       \qquad\text{when }\ell_{\mathrm{aut}}(A)>0.
$$

Put

$$
 \nu=\begin{cases}
 n-1,&\sigma=n<\omega,\\
 \sigma,&\sigma\geq\omega.
 \end{cases}
$$

Then $\nu$ is a countable successor and $1+\nu=\sigma$. For the
infinite case, write $\sigma=\lambda+n$ with $\lambda$ a nonzero limit
and $1\leq n<\omega$; then $1+\lambda=\lambda$. The length scale and
the displayed normalisation therefore force

$$
 \ell_{\mathrm{Ph}}(P_F/N_F)=\nu+\tfrac12-\varepsilon,
$$

contrary to {prf:ref}`cor-dlc-inc-cor-all-successor-residuals`. This proves
both absolute exclusions.
:::

:::{prf:corollary} Successor lower-fraction exclusion for Cartan pairs, Theorem 5.1 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-cartan-successor-exclusion

For every separable unital Cartan pair and every countable successor
ordinal $\sigma$, no coordinate of its dynamical length equals
$\sigma+\tfrac12-\varepsilon$, and neither does the ordinary real-valued
cohomological length of its Weyl groupoid.
:::

:::{prf:proof}
If a coordinate of a Cartan pair had a listed
value, it would exceed one, and the high equality in
{prf:ref}`thm-dlc-five-length-comparison` would force that value for the
absolute automorphism length, which {prf:ref}`thm-dlc-absolute-successor-exclusion` excludes. The ordinary real-valued cohomological
length equals the circle-valued length by {prf:ref}`lem-dlc-additive-coefficients`,
so it is excluded as well.
:::

:::{prf:theorem} LogicArtificialis, Theorem 5.1 of {cite}`LupiniCartanLength2026`
:label: thm-la-dlc-successor-exclusion

Let $A$ be a separable unital C*-algebra and $\sigma$ a countable successor
ordinal. Then $\ell_{\operatorname{aut}}(A)\neq\sigma+\tfrac12-\varepsilon$ and
$\ell_{\operatorname{Aut}}(A)\neq\sigma+\tfrac12-\varepsilon$. Hence no coordinate
of the dynamical length of a separable unital Cartan pair takes such a value,
and neither does the real cohomological length of its Weyl groupoid
(Theorem 5.1 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-dlc-absolute-successor-exclusion` and {prf:ref}`cor-dlc-cartan-successor-exclusion`.
:::

*Proof summary.* By the absolute comparison
({prf:ref}`thm-la-der-equality`) it suffices to treat the derivation length,
and the case $\sigma=1$ was known (Corollary 8.5 of {cite}`LupiniDerivationLength2026`).
The residual of the inner derivations has a scalar presentation by the gradients
of continuous real functions on a compact metrizable space along a closed
symmetric incidence relation (Proposition 9.20 and
Lemma 9.21 of {cite}`LupiniDerivationLength2026`). The proof then works with such compact
incidence ranges: a $\boldsymbol\Sigma^0_3$ obstruction for a Banach space
continuously included in a Fréchet space, proved by a Vaught regularisation
argument; compact graph separation, which produces this obstruction whenever the
next incidence completion is proper; increasing countable families of compact
relations for the canonical limit topologies; and additive relativisation at all
canonical stages.

The limit case of {prf:ref}`cor-dlc-inc-cor-all-stage-obstruction` is essential
for successors immediately following a nonzero limit. It uses all the
cofinal seminorms of the Fréchet stage; a single compact Banach
completion would not describe that topology. The theorem concerns the
formal lower fractions. It does not exclude countable successor ordinals
themselves or the ordinary and upper half-values.

(sec-dlc-five-further-rigidity)=
## Further rigidity and invariance

For the operator-algebraic statements in this section, let $G$ be effective,
locally compact Polish and étale, with compact unit space. For a twist
$\Sigma\to G$, we write

$$
A_{\Sigma }=C_{\mathrm{r}}^{\ast }(G;\Sigma ),\qquad D_{G}=C(G^{(0)}),
$$

and use the following shorthand when the groupoid and twist are fixed: 

$$
\begin{gathered} \rho:=\ell_{\mathrm b}^1(G;\mathbb{R}),\qquad
r:=\ell^1(G;\mathbb{R}),\qquad \tau:=\ell^1(G;\mathbb{T}),\\
d_\Sigma:=\ell_{\mathrm{aut}}(A_\Sigma),\qquad
p_\Sigma:=\ell_{\mathrm{Aut}}(A_\Sigma|D_G),\qquad
q_\Sigma:=\ell_{\mathrm{Aut}}(A_\Sigma). \end{gathered}
$$

Thus 

$$
\ell(A_{\Sigma },D_{G})=\bigl(\rho ,\tau ,d_{\Sigma },p_{\Sigma
},q_{\Sigma }\bigr).
$$

By the Cartan dictionary, $\ell _{\mathrm{b}}^{1}(G;\mathbb{R})$ is also the
relative derivation length, $\ell ^{1}(G;\mathbb{T})$ the pointwise relative
automorphism length, and $p_{\Sigma }$ the setwise relative automorphism
length of $(A_{\Sigma },D_{G})$. The operator-length subscripts may also be
omitted when the twist is fixed. The purely cohomological statements below
have the more general groupoid hypotheses specified in their statements.

(sec-dlc-successor-termination)=
### Successor termination

The cohomology companion's successor-termination theorem gives the following
statement about the canonical Solecki subgroups.

:::{prf:proposition} Transfer of successor termination, Proposition 6.1 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-five-transfer-successor-termination

Let $G$ be a locally
compact Polish groupoid with compact unit space. For $\xi<\omega_1$, put

$$
\begin{aligned}
R_\xi&=s_\xi^{B^1(G;\mathbb R)}
   \bigl(\operatorname{Ph}^{0}Z_{\mathrm b}^{1}(G;\mathbb R)\bigr),\\
T_\xi&=s_\xi^{B^1(G;\mathbb T)}
   \bigl(\operatorname{Ph}^{1}Z^{1}(G;\mathbb T)\bigr).
\end{aligned}
$$

For every countable ordinal $\gamma$,

$$
R_{\gamma+1}=B^1(G;\mathbb R)
\quad\Longrightarrow\quad
T_{\gamma+1}=B^1(G;\mathbb T)
=B^1(G;\mathbb T)\exp_i(R_{\gamma+1}).
$$ (eq-dlc-five-terminal-absorption)
:::

:::{prf:proof}
The implication between the first two equalities is precisely
(Proposition 3.34 of {cite}`LupiniGroupoidLength2026`).
Exponentiation sends real coboundaries to circle coboundaries, which gives
the last equality in {eq}`eq-dlc-five-terminal-absorption`.
:::

:::{prf:remark} Remark 6.2 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-successor-termination

Equality of numerical lengths does not assert that exponentiation gives a
bijection between the residual cohomology groups. The coefficient and
integral-lattice criteria below supply such stronger identifications under
additional hypotheses.
:::

(sec-dlc-covered-coefficient-identifications-and-minimal-groupoids)=
### Covered coefficient identifications and minimal groupoids

The cohomological coefficient criteria are established in 
Proposition 3.11 and Corollary 3.12 of {cite}`LupiniGroupoidLength2026`. We record their
consequences for the covered cohomology groups; the numerical equality
$r=\tau$ is already unconditional for compact unit space.

:::{prf:corollary} Sheaf–Bockstein identification, Corollary 6.3 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-sheaf-bockstein-identification

Let $G$ be a locally
compact Polish effective étale groupoid with compact unit space, and
suppose that exponentiation 

$$
H^1(G;\mathbb{R})\longrightarrow H^1(G;\mathbb{T})
$$

is algebraically bijective; in particular, this holds under the two
conditions in Corollary 3.12 of {cite}`LupiniGroupoidLength2026`. Then exponentiation is a bijective airomorphism and preserves every
phantom subgroup, and hence the phantom lengths.
:::

:::{prf:proof}
Exponentiation has a continuous homomorphic lift on cocycles, so its
algebraic bijectivity makes it a bijective airomorphism. The bijective
clause of {prf:ref}`lem-dlc-airomorphism-transfer` gives equality of all
phantom subgroups and of the phantom lengths.
:::

:::{prf:proposition} Coefficient comparison under degreewise exactness, Proposition 6.4 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-five-ample-integral-image-equality

Let $G$ be a locally compact
Polish groupoid. Assume that the sequence 

$$
0\longrightarrow C^k(G;2\pi\mathbb{Z}) \longrightarrow C^k(G;\mathbb{R})
\overset{\exp_i}{\longrightarrow}C^k(G;\mathbb{T}) \longrightarrow0
$$ (eq-dlc-five-degreewise-exponential-exactness)

is exact for $k=0,1$, and suppose that 

$$
\operatorname{im}\bigl(H^1(G;\mathbb{Z})\longrightarrow H^1(G;\mathbb{R})\bigr)=0
\quad\text{and}\quad H^2(G;\mathbb{Z})\longrightarrow H^2(G;\mathbb{R})
\text{ is injective},
$$ (eq-dlc-five-ample-integral-hypotheses)

where $2\pi\mathbb{Z}$ is identified with $\mathbb{Z}$ by scaling. Then
exponentiation induces a bijective airomorphism 

$$
H^1(G;\mathbb{R})\cong H^1(G;\mathbb{T}),
$$ (eq-dlc-five-ample-covered-coefficient-isomorphism)

and consequently

$$
\ell^1(G;\mathbb{R})=\ell^1(G;\mathbb{T}).
$$ (eq-dlc-five-ample-r-equals-tau)

This equality requires neither a discrete integral kernel nor a continuous
homomorphic lift of the inverse. Under the continuous homomorphic logarithm
criterion in Corollary 3.12 of {cite}`LupiniGroupoidLength2026`, the bijection in
{eq}`eq-dlc-five-ample-covered-coefficient-isomorphism` is, more strongly,
an iso-airomorphism.

The same conclusions hold, in particular, when $H^1(G;
\mathbb{Z})=0$ and the displayed degree-two map is injective. The degreewise
exactness hypothesis is automatic when $G$ is ample.
:::

:::{prf:proof}
We give the continuous-bar argument directly. For
$\sigma\in Z^1(G;\mathbb T)$, degree-one exactness supplies
$a\in C^1(G;\mathbb R)$ with $\exp_i(a)=\sigma$. Then
$d^1a\in Z^2(G;2\pi\mathbb Z)$, and its class maps to zero in
$H^2(G;\mathbb R)$. The degree-two injectivity assumption gives
$z\in C^1(G;2\pi\mathbb Z)$ with $d^1z=d^1a$. Thus $a-z$ is a real
cocycle exponentiating to $\sigma$, proving surjectivity. No
degree-two logarithm is needed.

For injectivity, suppose $c\in Z^1(G;\mathbb R)$ and
$\exp_i(c)=\partial^\times u$. Degree-zero exactness gives
$b\in C(G^{(0)},\mathbb R)$ with $\exp_i(b)=u$. The cocycle
$c-\partial b$ is integral, so its real cohomology class vanishes by the
degree-one integral-image assumption. Hence $c$ is a real coboundary.
This argument uses continuous-bar cohomology in every degree. The mixed
sheaf–bar sequence of Proposition 3.11 of {cite}`LupiniGroupoidLength2026`, used in
{prf:ref}`cor-dlc-five-sheaf-bockstein-identification`, has sheaf
cohomology in its integral and degree-two terms and requires no
degreewise logarithm hypothesis.

We retain the topology of the covers. Surjectivity on cohomology and the
existence of logarithms on $G^{(0)}$ give 

$$
\exp_i\bigl(Z^1(G;\mathbb{R})\bigr)=Z^1(G;\mathbb{T}),\qquad \exp_i\bigl(
B^1(G;\mathbb{R})\bigr)=B^1(G;\mathbb{T}).
$$

The first map is a continuous surjective homomorphism between Polish groups
and is therefore open. Its kernel is 

$$
K=Z^1(G;2\pi\mathbb{Z}).
$$

Vanishing of the integral image says precisely that $K\subseteq B^1(G;
\mathbb{R})$. The subgroup $K$ is closed for the intrinsic Polish topology
of $B^1(G;\mathbb{R})$: its inverse image under the defining map $C(G^{(0)},
\mathbb{R})\to B^1(G;\mathbb{R})$ is closed. Consequently exponentiation
identifies the Polish quotient group $Z^1(G;\mathbb{R})/K$ with the Polish
group $Z^1(G;\mathbb{T})$ and carries $B^1(G;\mathbb{R})/K$ onto
$B^1(G;\mathbb{T})$. The
latter identification also preserves the intrinsic denominator topologies:
it is a continuous surjective homomorphism between the corresponding Polish
coboundary groups, hence is open. Thus exponentiation is a continuous
homomorphic lift of the algebraic bijection 
{eq}`eq-dlc-five-ample-covered-coefficient-isomorphism`, so this bijection is
an airomorphism. Notice that quotienting numerator and denominator by the
same closed kernel does not, by itself, provide a continuous homomorphic
lift in the reverse direction. Such a lift is not needed for equality
of phantom lengths: the bijective clause of
{prf:ref}`lem-dlc-airomorphism-transfer` gives
{eq}`eq-dlc-five-ample-r-equals-tau` directly. A continuous homomorphic
logarithm supplies the stronger iso-airomorphism conclusion.

If $G$ is ample, every nerve space $G^{(k)}$ is zero-dimensional and
paracompact. Every continuous circle-valued cochain therefore has a
continuous real logarithm, which proves 
{eq}`eq-dlc-five-degreewise-exponential-exactness` in all degrees.
:::

:::{prf:corollary} Bounded integral torsion and residual exponentiation, Corollary 6.5 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-bounded-integral-torsion-residual-exponentiation

Let $G$ be a
locally compact Polish effective étale groupoid with compact unit space $
X$. Suppose that $\check{\mathrm{H}}^1(X;\mathbb{Z})=0$ and that the
coefficient homomorphism 

$$
H^1(G;2\pi\mathbb{Z})\longrightarrow H^1(G;\mathbb{R})
$$

vanishes on every class represented by a bounded cocycle. The latter
hypothesis holds, in particular, if every boundedly represented integral
class is torsion. Then residual exponentiation

$$
\operatorname{Ph}^{0}H_{\mathrm b}^{1}(G;\mathbb R)
\longrightarrow\operatorname{Ph}^{1}H^{1}(G;\mathbb T)
$$

is a bijective airomorphism and preserves every phantom subgroup.
:::

:::{prf:proof}
The residual assertion is Corollary 3.46 of {cite}`LupiniGroupoidLength2026`.
:::

:::{prf:corollary} Closed-lattice residual identification, Corollary 6.6 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-closed-lattice-residual-identification

Let $G$ be a locally compact
Polish effective étale groupoid with compact unit space. Put 

$$
\Lambda=Z_{\mathrm{b}}^1(G;2\pi\mathbb{Z}),
$$

and recall that $\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})$ is the
closure of $B_{\mathrm{b}}^{1}(G;\mathbb{R})=B^1(G;\mathbb{R})$ in $Z_{
\mathrm{b}}^{1}(G;\mathbb{R})$ for the supremum norm. Assume that real
exponentiation lifts all circle coboundaries, 

$$
B^1(G;\mathbb{T})=\exp_i\bigl(B^1(G;\mathbb{R})\bigr),
$$

and, for the quotient map 

$$
\pi_{\mathrm{quot}}:Z_{\mathrm{b}}^{1}(G;\mathbb{R})\longrightarrow \frac{Z_{
\mathrm{b}}^{1}(G;\mathbb{R})} {\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})
},
$$

suppose that 

$$
\operatorname{Ph}^{0}Z_{\mathrm{b}}^{1}(G;\mathbb{R})\cap\Lambda \subseteq B^1(G;
\mathbb{R}) \quad\text{and}\quad \pi_{\mathrm{quot}}(\Lambda)\text{ is
closed in } \frac{Z_{\mathrm{b}}^{1}(G;\mathbb{R})} {\operatorname{Ph}^{0}Z_{\mathrm{
b}}^{1}(G;\mathbb{R})}.
$$

Then residual exponentiation from $\operatorname{Ph}^{0}H_{\mathrm b}^{1}(G;\mathbb R)$
to $\operatorname{Ph}^{1}H^{1}(G;\mathbb T)$ is a bijective airomorphism and
preserves every phantom subgroup.
:::

:::{prf:proof}
The residual identification is Proposition 3.45 of {cite}`LupiniGroupoidLength2026`, using the circle
residual model transported by exponentiation. Its bijective airomorphism
preserves all phantom subgroups by {prf:ref}`lem-dlc-airomorphism-transfer`.
:::

:::{prf:corollary} A free infinite orbit at the bounded-zero endpoint, Corollary 6.7 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-free-infinite-orbit-endpoint

Let $G$ be a locally compact
Polish étale groupoid with compact unit space. Suppose that some $x\in
G^{(0)}$ has trivial isotropy and an infinite orbit, and that $\rho=0$. Then 

$$
r=\tau=\tfrac12,
$$ (eq-dlc-five-free-infinite-orbit-real-circle)

without any effectiveness assumption. If, in addition, $G$ is effective,
then, for every twist $\Sigma\to G$, 

$$
\ell(A_\Sigma,D_G)\in \left\{
(0,\tfrac12,0,\tfrac12,\tfrac12),
(0,\tfrac12,1,\tfrac12,1) \right\}.
$$ (eq-dlc-five-free-infinite-orbit-tuples)

The Cartan pairs $(A_\Sigma,D_G)$ have the same one of these two dynamical
lengths for all twists $\Sigma\to G$. If $G$ is also residually
topologically principal, every such Cartan pair has the first dynamical length.
:::

:::{prf:proof}
Proposition 3.23 of {cite}`LupiniGroupoidLength2026`
gives $r=\tau\in\{0,\tfrac12\}$. Lemma 6.4(2) of {cite}`LupiniNormalizer2026` supplies $f_n\in C(G^{(0)},[0,1])$ with $\partial f_n\to0$ compact-open and with two points of one orbit on which $f_n$ takes the values zero and one. Therefore

$$
\operatorname{dist}_\infty \bigl(f_n,C(G^{(0)},\mathbb{R})^G\bigr)\geq\tfrac12.
$$

If $B^1(G;\mathbb{R})$ were compact-open closed, the induced continuous
bijection 

$$
C(G^{(0)},\mathbb{R})/C(G^{(0)},\mathbb{R})^G \longrightarrow B^1(G;\mathbb{R
})
$$

would have continuous inverse by the open mapping theorem for Polish groups,
contradicting these estimates. Hence $r>0$, proving 
{eq}`eq-dlc-five-free-infinite-orbit-real-circle`.

Assume now that $G$ is effective. The exact low table gives 
{eq}`eq-dlc-five-free-infinite-orbit-tuples`. The twist rigidity of the four
entries in {eq}`eq-dlc-five-four-twist-independent-coordinates`, together with $
p_\Sigma=\tau$ at $\tau=\tfrac12$, shows that the associated Cartan pairs
have the same dynamical length for every twist. Under residual topological
principality, {prf:ref}`cor-dlc-five-length-principal-inner-exact` excludes the second dynamical length.
:::

:::{prf:proposition} Minimal bounded cocycles, Proposition 6.8 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-five-minimal-bounded-cocycle-vanishing

Let $G$ be a minimal
locally compact Polish groupoid with compact unit space and open source map.
Then every bounded continuous real cocycle is a coboundary. In particular, 

$$
H_{\mathrm{b}}^1(G;\mathbb{R})=0, \qquad \ell_{\mathrm{b}}^1(G;\mathbb{R})=0.
$$
:::

:::{prf:proof}
Renault's bounded-cocycle theorem (Theorem 1.2 of {cite}`Renault2012`)
gives a continuous transfer function for every bounded continuous real
cocycle. The transfer function is bounded because $G^{(0)}$ is compact. Thus
the bounded cocycle group equals its coboundary subgroup, and both displayed
conclusions follow.
:::

:::{prf:corollary} Minimal-groupoid endpoint classification, Corollary 6.9 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-minimal-endpoints

Let $G$ be a minimal effective locally
compact Polish étale groupoid with compact unit space. For every twist $
\Sigma\to G$, put 

$$
A_\Sigma=C_{\mathrm{r}}^*(G;\Sigma),\qquad D=C(G^{(0)}).
$$

Then 

$$
(\rho,r,\tau)=
\begin{cases}
(0,0,0), & G^{(0)}\text{ is finite}, \\
(0,\tfrac12,\tfrac12), & G^{(0)}\text{ is infinite}.
\end{cases}
$$ (eq-dlc-five-minimal-cohomological-triples)

The corresponding dynamical lengths are those in the minimal case of
{prf:ref}`prop-dlc-five-prime-cartan-pairs`.
:::

:::{prf:proof}
{prf:ref}`prop-dlc-five-minimal-bounded-cocycle-vanishing` gives $\rho=0$.
Hence (Proposition 3.23 of {cite}`LupiniGroupoidLength2026`) gives $r=\tau\in\{0,\tfrac12\}$. If the unit space is finite, effectiveness and
minimality make $G$ a finite transitive principal groupoid, so {prf:ref}`prop-dlc-principal-compactness-zero-sheet` gives $r=\tau=0$.

Suppose that the unit space is infinite. Effectiveness supplies a unit with
trivial isotropy; its orbit is dense by minimality and hence infinite.
{prf:ref}`cor-dlc-five-free-infinite-orbit-endpoint` therefore gives $
r=\tau=\tfrac12$. This proves {eq}`eq-dlc-five-minimal-cohomological-triples`.

The assertion about dynamical lengths is the minimal case of
{prf:ref}`prop-dlc-five-prime-cartan-pairs`.
:::

:::{prf:corollary} Property-(T) zero rigidity, Corollary 6.10 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-property-t-zero-rigidity

Let $G$ be a locally compact Polish 
étale groupoid with compact unit space. Suppose that $G$ is minimal,
a-T-menable, has topological property (T), and $G^{(0)}$ admits a $
G $-invariant probability measure. Then $G$ is finite and transitive, and 

$$
\bigl(\ell_{\mathrm{b}}^1(G;\mathbb{R}),\ell^1(G;\mathbb{R}), \ell^1(G;
\mathbb{T})\bigr)=(0,0,0).
$$

If, in addition, $G$ is effective, then it is principal. Writing $X=G^{(0)}$
and $n=|X|$, for every twist $\Omega\to G$ one then has an isomorphism of
Cartan pairs 

$$
\bigl(C_{\mathrm{r}}^*(G;\Omega),C(X)\bigr) \cong\bigl(M_n(\mathbb{C}),
\mathbb{C}^n\bigr),
$$

and every such pair has zero dynamical length.

In particular, if $(A,D)$ is a simple separable unital nuclear Cartan pair, $
A$ has a tracial state, and its Weyl groupoid has topological property 
(T), then, with $n=\dim_{\mathbb{C}}D$, 

$$
(A,D)\cong\bigl(M_n(\mathbb{C}),\mathbb{C}^n\bigr),\qquad \ell
(A,D)=(0,0,0,0,0).
$$
:::

:::{prf:proof}
Dell'Aiera and Willett prove that a minimal a-T-menable groupoid with
topological property (T) and an invariant probability measure is
finite (Theorem 6.1 of {cite}`DellAieraWillett2022`). Minimality
makes it transitive. Fix $x_0\in G^{(0)}$ and arrows $\gamma_x:x_0\to x$.
The restriction of a real cocycle $c$ to the finite isotropy group at $x_0$
is a homomorphism into $\mathbb{R}$ and hence vanishes. Applying this to $
\gamma_{r(g)}^{-1}g\gamma_{s(g)}$ gives 

$$
c(g)=c(\gamma_{r(g)})-c(\gamma_{s(g)}),
$$

so every real cocycle is a coboundary and $\rho=r=0$. The circle coboundary
map has compact domain, and therefore closed range, so $\tau=0$.

Assume now that $G$ is effective. A finite effective groupoid is principal,
so it is isomorphic to the pair groupoid $X\times X$ on the finite set $
X=G^{(0)}$. After fixing such an identification, let $L_\Omega$ be the Fell
line bundle of a twist $\Omega$, fix $x_0\in X$, and choose unit vectors $
v_x\in(L_\Omega)_{(x,x_0)}$. Then 

$$
e_{xy}=v_xv_y^*\in(L_\Omega)_{(x,y)}\qquad(x,y\in X)
$$

form matrix units, with $e_{xx}$ the canonical diagonal units. Thus $\bigl(
C_{\mathrm{r}}^*(G;\Omega),C(X)\bigr)\cong \bigl(M_n(\mathbb{C}),\mathbb{C}^n
\bigr)$ for every twist $\Omega$. The conclusion that each of these Cartan
pairs has zero dynamical length also follows from {prf:ref}`cor-dlc-five-compact-effective-classification`.

For the final assertion, simplicity makes the Weyl groupoid minimal,
nuclearity makes it amenable and hence a-T-menable, and the restriction of a
tracial state to $D=C(G^{(0)})$ gives an invariant probability measure. The
first assertion now applies; since $|G^{(0)}|=\dim_{\mathbb{C}}D$, it gives
the displayed Cartan-pair isomorphism and zero dynamical length.
:::

:::{prf:lemma} Finite products on the phantom scale, Lemma 6.11 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-five-finite-product-operation

For a finite nonempty list $v_1,\ldots,v_m\in\omega_1^{\mathrm{Ph}}$,
write $v=\max_jv_j$ and define the following operation, where $\sigma$
in the exceptional case is a countable successor ordinal:

$$
\mathcal J(v_1,\ldots,v_m)=
\begin{cases}
\sigma+\tfrac12,&
 v=\sigma+\tfrac12-\varepsilon
 \text{ and }v_j=\sigma\text{ for some }j,\\
v,&\text{otherwise}.
\end{cases}
$$ (eq-dlc-five-finite-product-operation)

For groups with Polish covers $E_j/N_j$, one has

$$
\ell_{\mathrm{Ph}}\left(\prod_j E_j\big/\prod_jN_j\right)
=\mathcal J\left(\ell_{\mathrm{Ph}}(E_1/N_1),\ldots,
                  \ell_{\mathrm{Ph}}(E_m/N_m)\right).
$$
:::

:::{prf:proof}
The canonical stages and their topologies commute with finite products:

$$
s_\alpha^{\prod_jN_j}(\prod_jE_j)
 =\prod_js_\alpha^{N_j}(E_j).
$$

Indeed, product neighbourhoods give the first-stage identity, and
transfinite induction gives the successor and limit identities.
Coordinate sections and projections provide the lower bounds.
The ordinal, ordinary-half, and upper-half threshold conditions
are preserved by finite products, since the terminal pointclasses
$\mathbf{\Sigma}^0_2$ and $D(\mathbf{\Pi}^0_2)$ are closed under
finite intersections and continuous inverse images.
Consequently the product length is $v$ unless
$v=\sigma+\tfrac12-\varepsilon$ for a successor $\sigma$; in that
case it is either $\sigma+\tfrac12-\varepsilon$ or
$\sigma+\tfrac12$.

Put $\eta=1+\sigma+1$. At least one component has exact lower
fractional value, so $\prod_jN_j$ is not $\mathbf{\Pi}^0_\eta$ as a subset
of the Polish product group $\prod_jE_j$.
By Amended Theorem 6.1 of {cite}`LupiniCorrigendum2026`, a component of length
$\sigma$ has exact multiplicative class $\mathbf{\Pi}^0_\eta$
and does not belong to $\mathbf{\Sigma}^0_\eta$.
A component of length less than $\sigma$, or of length
$\sigma+\tfrac12-\varepsilon$, belongs to
$\mathbf{\Sigma}^0_\eta$.
If a component has length $\sigma$, its coordinate section therefore
excludes additive membership for the product, giving the ordinary
half value. Otherwise every component is additive at level $\eta$;
finite intersections preserve this class, giving the lower half value.
These are precisely the alternatives in
{eq}`eq-dlc-five-finite-product-operation`.
:::

:::{prf:proposition} Universal finite direct-sum formula, Proposition 6.12 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-five-universal-finite-sums

Let $(A_j,D_j)$, $1\leq j\leq m$, be
separable unital Cartan pairs and put 

$$
(A,D)=(\bigoplus_{j=1}^{m}A_j,\, \bigoplus_{j=1}^{m}D_j).
$$

$$
\ell(A,D)=\max_{1\leq j\leq m}\ell(A_j,D_j),
$$ (eq-dlc-five-universal-finite-sums)

where the maximum is taken coordinatewise.
No principality hypothesis,
exactness assumption, or existence of an exact twist is required.
:::

:::{prf:proof}
The Weyl groupoid and twist of the sum are the finite disjoint unions of
those of the summands. Hence each real or circle cocycle pair is the finite
product of the corresponding component pairs. {prf:ref}`lem-dlc-five-finite-product-operation` first computes the ordinary circle
length as $\tau=\mathcal J(\tau_1,\ldots,\tau_m)$. We compute the other
coordinates by the same operation before using the exclusion theorem.

For the bounded-real normalisation, let $a_j$ be the phantom length of
the uniform closure of the real coboundaries modulo the coboundaries
in the $j$th component. Then $a_j=0$ if $\rho_j=0$, and
$\rho_j=1+a_j$ otherwise. The sum has bounded-real length zero
exactly when every $\rho_j$ is zero. In the other case its length is
$1+\mathcal J(a_1,\ldots,a_m)$. This equals
$\mathcal J(\rho_1,\ldots,\rho_m)$: left addition by one preserves
the order and the exceptional configuration in
{eq}`eq-dlc-five-finite-product-operation`, and replacing any zero
$\rho_j$ by $1+a_j=1$ cannot create that configuration, whose base
after addition is at least two. This proves the formula for $\rho$.

Every derivation annihilates the centre, so restriction gives 

$$
\bigl(\operatorname{aut}(A),\operatorname{inn}(A)\bigr) \cong \prod_j\bigl(\operatorname{aut}(A_j),
\operatorname{inn}(A_j)\bigr).
$$

The first residual is also the product of the component first residuals.
The same normalisation argument as for $\rho$, including the separate
case in which all derivations are inner, gives the formula for $d$.

Let $e_j$ be the central unit of $A_j$ and put 

$$
K=\{\alpha\in\operatorname{Aut}(A):\alpha(e_j)=e_j\ (1\leq j\leq m)\}.
$$

Distinct central projections have norm distance one, so $K$ is clopen; it
contains $\operatorname{Inn}(A)$ and 

$$
\bigl(K,\operatorname{Inn}(A)\bigr) \cong \prod_j\bigl(\operatorname{Aut}(A_j),\operatorname{Inn}
(A_j)\bigr).
$$

Invariance of the filtration of phantom subgroups under passage from the
Polish group $\operatorname{Aut}(A)$ to its clopen subgroup $K$ computes $q$ in $K$,
and {prf:ref}`lem-dlc-five-finite-product-operation` gives the claimed value.
The identical argument inside $\operatorname{Aut}(A|D)$, with
$K_D=K\cap\operatorname{Aut}(A|D)$, gives the formula for $p$.
Finally, $\operatorname{Aut}^{D}(A)$ already fixes every $e_j$, so
its pair with $\operatorname{Inn}^{D}(A)$ is the direct product of the component
pairs; this recovers, in its operator-algebraic model, the formula for
$\tau$ already obtained above. The formulas for all five
coordinates give the operation $\mathcal J$ coordinatewise.
{prf:ref}`cor-dlc-cartan-successor-exclusion` excludes every lower
fractional value from all summand coordinates. Hence $\mathcal J$ is
their coordinatewise maximum, proving
{eq}`eq-dlc-five-universal-finite-sums`.
:::

:::{prf:proposition} LogicArtificialis, Proposition 6.12 of {cite}`LupiniCartanLength2026`
:label: prop-la-dlc-direct-sums

For separable unital Cartan pairs $(A_1,D_1),\dots,(A_m,D_m)$,

$$
\ell\Bigl(\bigoplus_{j=1}^mA_j,\bigoplus_{j=1}^mD_j\Bigr)=\max_{1\leq j\leq m}\ell(A_j,D_j),
$$

the maximum being taken coordinatewise (Proposition 6.12 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`prop-dlc-five-universal-finite-sums`.
:::

*Proof summary.* The Weyl groupoid and twist of the sum are the disjoint
unions of those of the summands, so the cocycle pairs and the derivation and
automorphism pairs of the sum are finite products of those of the summands. The
phantom length of a finite product is computed by an operation on the scale that
agrees with the maximum except at lower fractional values, and these are excluded
by {prf:ref}`thm-la-dlc-successor-exclusion`.

:::{prf:remark} Remark 6.13 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-covered-coefficient-identifications-and-minimal-groupoids

The correction in {eq}`eq-dlc-five-finite-product-operation` remains
necessary for general groups with Polish covers. The realisations in
Theorem 21 and Amended Theorem 1.1 of {cite}`LupiniCorrigendum2026`
supply factors of lengths $\sigma$ and $\sigma+\tfrac12-\varepsilon$;
their product has length $\sigma+\tfrac12$ by
{prf:ref}`lem-dlc-five-finite-product-operation`. For Cartan pairs,
{prf:ref}`cor-dlc-cartan-successor-exclusion` rules out every summand
coordinate that could trigger it, yielding the unrestricted maximum
formula {eq}`eq-dlc-five-universal-finite-sums`.
:::

:::{prf:corollary} Finite sums of prime Cartan pairs, Corollary 6.14 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-finite-prime-sum-trichotomy

Let $(A,D)$ be a separable
unital Cartan pair and suppose that 

$$
A=\bigoplus_{j=1}^m A_j
$$

with every $A_j$ prime. Then 

$$
\ell(A,D)=
\begin{cases}
(0,0,0,0,0), & \text{if every $A_j$ is finite-dimensional}, \\
(0,\tfrac12,0,\tfrac12,\tfrac12), & \text{if every $A_j$ is simple
and some $A_j$ is infinite-dimensional}, \\
(1,1,1,1,1), & \text{if some $A_j$ is nonsimple}.
\end{cases}
$$ (eq-dlc-five-finite-prime-sum-trichotomy)

In particular, all the automorphism coordinates agree, and their common
value is $0$, $\tfrac12$, or $1$.
:::

:::{prf:proof}

The central summand units $e_j$ belong to the masa $D$. Thus $
D=\bigoplus_jD_j$, where $D_j=e_jD$, and every $(A_j,D_j)$ is a Cartan pair.
Indeed, the conditional expectation restricts to each summand, while
regularity follows by multiplying normalizers by $e_j$. {prf:ref}`prop-dlc-five-prime-cartan-pairs` gives the dynamical length of each Cartan pair 
$(A_j,D_j)$: it is respectively the zero, basic-half, or $(1,1,1,1,1)$
value according as $A_j$ is finite-dimensional, simple and
infinite-dimensional, or nonsimple. All these coordinates lie in
$\{0,\tfrac12,1\}$, on which $\mathcal J$ is the ordinary maximum.
Formula 
{eq}`eq-dlc-five-universal-finite-sums` now gives the displayed trichotomy
coordinatewise.
:::

(sec-dlc-finitely-generated-transformation-groupoids)=
### Finitely generated transformation groupoids

The zero-endpoint compactness criterion does not require principality for
finitely generated transformation groupoids.

:::{prf:corollary} Cohomological stability of finitely generated actions, Corollary 6.15 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-finitely-generated-action-zero-criterion

Let a finitely
generated discrete group $\Gamma$ act continuously on a compact metrizable
space $X$, and put $G=X\rtimes\Gamma$. Then 

$$
\ell^1(G;\mathbb{R})=0 \quad\Longleftrightarrow\quad \text{the image of $
\Gamma\to\operatorname{Homeo}(X)$ is finite}.
$$ (eq-dlc-five-finitely-generated-action-zero-criterion)

If $G$ is effective, these conditions are further equivalent to 

$$
\Gamma\text{ is finite} \quad\Longleftrightarrow\quad G\text{ is compact}
\quad\Longleftrightarrow\quad \ell_{\mathrm{b}}^1(G;\mathbb{R})=\ell^1(G;
\mathbb{R}) =\ell^1(G;\mathbb{T})=0.
$$ (eq-dlc-five-effective-finitely-generated-compactness)

When these effective conditions hold, the Cartan pair associated with every
twist $\Sigma\to G$ has 

$$
\ell(A_\Sigma,D_G)=
\begin{cases}
(0,0,0,0,0), & \text{if the action is free}, \\
(0,0,1,p_\Sigma,1),\quad p_\Sigma\in\{0,\tfrac12\}, & \text{otherwise}.
\end{cases}
$$ (eq-dlc-five-effective-finitely-generated-twisted-tuples)
:::

:::{prf:proof}
Fix a finite symmetric generating set $S$ of $\Gamma$. A real cocycle is
determined by its restrictions to $X\times S$, and the norm 

$$
\|c\|_S=\max_{s\in S}\|c(\cdot,s)\|_\infty
$$

induces the compact-open topology on $Z^1(G;\mathbb{R})$: the cocycle
identity bounds the value on a word by its length times $\|c\|_S$. In
particular $\|c(\cdot,g)\|_\infty\leq|g|_S\|c\|_S$ for every $g\in\Gamma$,
so $\|\cdot\|_S$ induces on $Z^1(G;\mathbb{R})$ the topology of uniform
convergence of $c(\cdot,g)$ for every $g\in\Gamma$, which is the topology used in Remark 2.2 and Definition 2.3 of {cite}`Petkovic2026`.
For an action generated by one homeomorphism, the equivalence
between closed coboundaries and finite order is Kocsard's
(Theorem A of {cite}`Kocsard2013`).
Petković's classification of cohomologically $C^0$-stable finitely
generated actions (Theorem A of {cite}`Petkovic2026`) says
exactly that $B^1(G;\mathbb{R})$ is closed for this topology if and only if
the action image is finite. This is 
{eq}`eq-dlc-five-finitely-generated-action-zero-criterion`.

If $G$ is effective, the action has trivial kernel. Finiteness of its image
is therefore equivalent to finiteness of $\Gamma$, and hence to compactness
of $X\rtimes\Gamma$. A compact groupoid has zero ordinary real and
circle-valued cohomological lengths. Conversely, $r=0$ already forces a
finite image by the first part. This proves 
{eq}`eq-dlc-five-effective-finitely-generated-compactness`. The twist-uniform
formula follows from {prf:ref}`cor-dlc-five-compact-effective-classification`
; for a transformation groupoid, principality is exactly freeness of the
action.
:::

:::{prf:remark} Remark 6.16 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-finitely-generated-transformation-groupoids

The Cartan-pair dynamical length $(0,0,1,0,1)$ shows why freeness is
necessary for zero dynamical length, even for a finite effective action.
:::

(sec-dlc-finite-connecting-order-and-finite-quasi-orbit-spaces)=
### Finite connecting order and finite quasi-orbit spaces

Define $x\sim_Gy$ when the orbit closures of $x$ and $y$ agree, and give the 
*quasi-orbit space* 

$$
Q(G)=G^{(0)}/\!\sim_G
$$

the quotient topology. The final results of this subsection turn the three
low candidates at finite connecting order into an intrinsic groupoid
trichotomy. The length comparison uses residual topological principality
alone; exact twists are used below to identify primitive spectra with
quasi-orbit spaces and obtain the finite-connecting-order bound.

:::{prf:corollary} Finite Hausdorff quasi-orbit spaces, Corollary 6.17 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-finite-hausdorff-quasi-orbit

Let $G$ be a locally compact
Polish effective étale groupoid with compact unit space, and suppose
that $Q(G)$ is finite and Hausdorff. Then, for every twist $\Sigma\to G$, 

$$
\ell(A_\Sigma,D_G)=
\begin{cases}
(0,0,0,0,0), & G\text{ is compact}, \\
(0,\tfrac12,0,\tfrac12,\tfrac12), & G\text{ is noncompact}.
\end{cases}
$$ (eq-dlc-five-finite-hausdorff-quasi-orbit-dichotomy)

No principality, amenability, or exactness hypothesis is required.
:::

:::{prf:proof}

Since $Q(G)$ is finite Hausdorff, it is discrete. The inverse images $
M_1,\ldots,M_k$ of its points form a finite invariant clopen partition of
the unit space. Every $G|_{M_j}$ is minimal. Indeed, if $x,y\in M_j$, their
orbit closures agree; the common orbit closure is contained in $M_j$ because 
$M_j$ is closed, and contains every $y\in M_j$. Thus $\overline{Gx}=M_j$.
{prf:ref}`thm-dlc-five-universal-zero-derivation-geometry`, with $
P=\varnothing $, gives $d_\Sigma=0$ for every twist.

It remains to identify the zero alternative. If $G$ is proper and principal,
compactness of the unit space makes $G=(r,s)^{-1}(X\times X)$ compact.
Conversely, suppose that $G$ is compact. Its orbits are finite and closed,
so the finite quasi-orbit space is its ordinary orbit space. Hence the unit
space is a finite union of finite orbits and is itself finite. The groupoid
is then discrete, and effectiveness forces it to be principal; it is
automatically proper. Therefore $G$ is proper and principal exactly when it
is compact. Formula {eq}`eq-dlc-five-geometric-zero-derivation-tuples` proves
the dichotomy.
:::

:::{prf:corollary} Bounded-cohomology zero sheet under residual topological principality, Corollary 6.18 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-exact-witness-zero-sheet-decomposition

Let $G$ be a locally
compact Polish residually topologically principal étale groupoid with
compact unit space $X$. Then the following are equivalent:

1. $\rho=0$;
2. for one twist $\Sigma\to G$, 
   
   $\ell_{\mathrm{aut}}(C_{\mathrm{r}
   }^*(G;\Sigma))=0$
   
   ;
3. for every twist $\Sigma\to G$, 
   
   $\ell_{\mathrm{aut}}(C_{\mathrm{r}
   }^*(G;\Sigma))=0$
   
   ;
4. the decomposition
   {eq}`eq-dlc-five-universal-zero-derivation-decomposition` exists.

When these conditions hold, every twist is exact, and every associated
Cartan pair $(A_\Sigma,D_G)$ has zero dynamical length if $G$ is compact
and basic-half dynamical length if $G$ is noncompact.
:::

:::{prf:proof}
{prf:ref}`cor-dlc-five-length-principal-inner-exact` gives $d_\Sigma=\rho$
for every twist, so (1)–(3) are equivalent. {prf:ref}`thm-dlc-five-universal-zero-derivation-geometry` identifies them with (4). Finally, a proper groupoid with compact unit space is compact, while a
compact residually topologically principal groupoid is principal. The final
length assertion is therefore {eq}`eq-dlc-five-geometric-zero-derivation-tuples`.
Exactness of every twist follows from {prf:ref}`thm-dlc-geo-thm-main`.
:::

:::{prf:theorem} Structural dynamical-length trichotomy at finite connecting order, Theorem 6.19 of {cite}`LupiniCartanLength2026`
:label: thm-dlc-five-finite-connecting-structural-trichotomy

Let $G$ be a locally
compact Polish residually topologically principal étale groupoid with
compact unit space $X$. Suppose that $G$ admits an exact twist and that $
Q(G) $ has finite connecting order. Then, for every twist $\Sigma\to G$, 

$$
\ell(C_{\mathrm{r}}^*(G;\Sigma),C(X))=
\begin{cases}
(0,0,0,0,0), & \text{if a zero-derivation decomposition exists and $G$ is compact}, \\
(0,\tfrac12,0,\tfrac12,\tfrac12), & \text{if it exists and $G$ is
noncompact}, \\
(1,1,1,1,1), & \text{if it does not exist}.
\end{cases}
$$ (eq-dlc-five-finite-connecting-exact-trichotomy)
:::

:::{prf:proof}
Choose an exact twist $\Sigma _0\to G$ and put $A_0=C_{\mathrm{r}
}^*(G;\Sigma _0)$. For the Fell line bundle of $\Sigma_0$, the unit-fibre
algebra is $C(X)$, its primitive spectrum is $X$, and its dual groupoid
identifies with $G$. Every closed invariant reduction of $G$ is
topologically principal and hence topologically free in the sense of Definition 5.3 of {cite}`KwasniewskiMeyer2023`; thus the dual groupoid is residually
topologically free. Since $G$ is Hausdorff, the unit space of the dual
groupoid is closed and the action is closed, so the essential and reduced
section algebras coincide and essential exactness agrees with exactness
(Example 3.17 and Remark 4.24 of {cite}`KwasniewskiMeyer2023`). The bundle is
exact in the sense of Examples 4.18 and 4.19 of {cite}`KwasniewskiMeyer2023`,
and $X$ is second countable. Therefore
(Corollary 5.10, case (2) of {cite}`KwasniewskiMeyer2023`) gives 

$$
\operatorname{Prim}(A_0)\cong Q(G).
$$ (eq-dlc-five-exact-witness-primitive-quasi-orbit)

Consequently $\operatorname{Prim}(A_0)$ has finite connecting order. {prf:ref}`cor-dlc-five-universal-first-level` gives $d_{\Sigma_0}\leq1$, and {prf:ref}`cor-dlc-five-length-principal-inner-exact` restricts the dynamical length of
every associated Cartan pair to $(0,0,0,0,0)$, the basic-half value, or $
(1,1,1,1,1)$.

If the decomposition exists, {prf:ref}`cor-dlc-five-exact-witness-zero-sheet-decomposition` selects zero as the
dynamical length of the associated Cartan pairs exactly when $G$ is compact
and otherwise selects the basic-half value. If it does not exist, the same
corollary gives $\rho>0$, so the first two dynamical lengths are impossible
and only $(1,1,1,1,1)$ remains. This is precisely 
{eq}`eq-dlc-five-finite-connecting-exact-trichotomy`.
:::

:::{prf:corollary} Exact quasi-orbit correspondence and finite-space trichotomy, Corollary 6.20 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-finite-quasi-orbit-exact-trichotomy

Let $G$ be a locally
compact Polish residually topologically principal étale groupoid with
compact unit space, and suppose that $G$ admits an exact twist. For every
exact twist $\Omega\to G$ there is a homeomorphism 

$$
\operatorname{Prim}\bigl(C_{\mathrm{r}}^*(G;\Omega)\bigr)\cong Q(G).
$$

Consequently, the reduced twisted algebras associated with all exact twists
have homeomorphic primitive spectra and isomorphic ideal lattices. In
particular, every exact twist $\Omega\to G$ satisfies 

$$
Q(G)\text{ is finite} \quad\Longleftrightarrow\quad \operatorname{Prim}\bigl(C_{
\mathrm{r}}^*(G;\Omega)\bigr)\text{ is finite} \quad\Longleftrightarrow\quad
C_{\mathrm{r}}^*(G;\Omega)\text{ has finitely many ideals}.
$$ (eq-dlc-five-finite-quasi-orbit-ideal-equivalences)

Moreover, either twist-dependent finiteness condition need only hold for one
exact twist; it then holds for every exact twist. If, in addition, $Q(G)$ is
finite, then, for every twist $\Sigma\to G$, 

$$
\ell(A_\Sigma,D_G)=
\begin{cases}
(0,0,0,0,0), & G\text{ is compact}, \\
(0,\tfrac12,0,\tfrac12,\tfrac12), & G\text{ is noncompact and }Q(G)
\text{ is Hausdorff}, \\
(1,1,1,1,1), & Q(G)\text{ is non-Hausdorff}.
\end{cases}
$$ (eq-dlc-five-finite-quasi-orbit-exact-trichotomy)

If $G$ is Kirchberg–Wassermann exact or amenable, every twist is exact, so
“exact twist” may be replaced by “twist” throughout the preceding
conclusions.
:::

:::{prf:proof}
Assume first that $Q(G)$ is finite. If it is Hausdorff, {prf:ref}`cor-dlc-five-finite-hausdorff-quasi-orbit` already gives the first two rows,
without residual topological principality or the existence of an exact twist.

If $Q(G)$ is non-Hausdorff, then the decomposition in 
{eq}`eq-dlc-five-universal-zero-derivation-decomposition` cannot exist: if it
did, $Q(G)$ would be the finite clopen disjoint union of the Hausdorff orbit
space of the proper reduction and one point for every minimal reduction, and
hence would be Hausdorff. Since a finite quasi-orbit space has finite
connecting order, {prf:ref}`thm-dlc-five-finite-connecting-structural-trichotomy` applies, and the three
cases now follow from {eq}`eq-dlc-five-finite-connecting-exact-trichotomy`;
they do not overlap because a compact principal groupoid is proper.

For an arbitrary exact twist $\Omega\to G$, the same application of 
Corollary 5.10, case (2) of {cite}`KwasniewskiMeyer2023` to its Fell line bundle gives $
\operatorname{Prim}\bigl(C_{\mathrm{r}}^*(G;\Omega)\bigr)\cong Q(G)$. Since $\Omega$
was arbitrary, the corresponding reduced twisted algebras have homeomorphic
primitive spectra through $Q(G)$; their ideal lattices, being the lattices
of open subsets of their primitive spectra, are therefore isomorphic. A
finite space has finitely many open subsets. Conversely, in a $T_0$ space
distinct points have distinct families of open neighborhoods; if there
are only finitely many open subsets, there are only finitely many such
families, hence finitely many points. This proves 
{eq}`eq-dlc-five-finite-quasi-orbit-ideal-equivalences`, including the
one-versus-every exact twist formulation. The last assertion uses exactness
of every twist in the Kirchberg–Wassermann exact or amenable cases.
:::

(sec-dlc-categorical-equivalence-and-ample-reductions)=
### Categorical equivalence and ample reductions

:::{prf:theorem} Continuous categorical-equivalence invariance, Theorem 6.21 of {cite}`LupiniCartanLength2026`
:label: thm-dlc-five-categorical-equivalence-invariance

Let $G$ and $H$ be
locally compact Polish groupoids. Suppose that there are continuous functors 

$$
F:G\longrightarrow H,\qquad K:H\longrightarrow G
$$

and continuous natural isomorphisms 

$$
\operatorname{id}_G\Longrightarrow KF,\qquad \operatorname{id}_H\Longrightarrow FK.
$$

Then pullback induces iso-airomorphisms 

$$
\begin{aligned}
H^1(H;\mathbb{R})&\cong H^1(G;\mathbb{R}),
\end{aligned}
$$ (eq-dlc-five-categorical-real-invariance)

$$
\begin{aligned}
H^1(H;\mathbb{T})&\cong H^1(G;\mathbb{T}).
\end{aligned}
$$ (eq-dlc-five-categorical-circle-invariance)

Consequently, 

$$
\bigl(\ell^1(H;\mathbb{R}),\ell^1(H;\mathbb{T})\bigr) =\bigl(\ell^1(G;
\mathbb{R}),\ell^1(G;\mathbb{T})\bigr).
$$

If both unit spaces are compact, pullback also induces an iso-airomorphism 

$$
H_{\mathrm{b}}^1(H;\mathbb{R})\cong H_{\mathrm{b}}^1(G;\mathbb{R}),
$$ (eq-dlc-five-categorical-bounded-invariance)

and hence $\ell_{\mathrm{b}}^1(H;\mathbb{R})=\ell_{\mathrm{b}}^1(G;\mathbb{R}
)$. If, in addition to compactness of both unit spaces, $G$ and $H$ are
effective étale groupoids, then, for all twists $\Sigma\to G$ and $
\Omega\to H$, 

$$
\bigl(\ell_{\mathrm
b}^1(G;\mathbb R), \ell^1(G;\mathbb
T),d_\Sigma,q_\Sigma\bigr) =\bigl(\ell_{\mathrm b}^1(H;\mathbb
R), \ell^1(H;\mathbb T),d_\Omega,q_\Omega\bigr).
$$ (eq-dlc-five-categorical-four-tuple-invariance)

Under these latter hypotheses, equality of the dynamical lengths of the
associated Cartan pairs, 

$$
\ell(A_\Sigma,D_G)=\ell(A_\Omega,D_H),
$$ (eq-dlc-five-categorical-full-tuple-invariance)

holds unless 

$$
\ell^1(G;\mathbb{T})=\ell^1(H;\mathbb{T})=0,\qquad
d_\Sigma=d_\Omega=1,\qquad q_\Sigma=q_\Omega=1.
$$

It holds without this exclusion if, in addition, $G$ and $H$ are residually
topologically principal.
:::

:::{prf:proof}
Pullback by $F$ and $K$ gives continuous homomorphisms on cocycle groups and
carries coboundaries to coboundaries. Let $\eta:\operatorname{id}_G\Rightarrow KF$
and $\zeta:\operatorname{id}_H\Rightarrow FK$ be the given natural isomorphisms. For 
$c\in Z^1(G;\mathbb{R})$ put 

$$
b_c(x)=c(\eta_x),\qquad x\in G^{(0)}.
$$

Naturality and the cocycle identity give 

$$
(KF)^*c-c=\partial b_c.
$$

For $\sigma\in Z^1(G;\mathbb{T})$, putting $w_\sigma(x)=\sigma(\eta_x)$
gives similarly 

$$
(KF)^*\sigma\,\overline{\sigma}=\partial^\times w_\sigma.
$$

The other natural isomorphism gives the corresponding formulas for $FK$.
Hence $F^*$ and $K^*$ induce mutually inverse maps on the real-valued and
circle-valued cohomology groups.

Precomposition by a continuous functor is compact-open continuous. On
coboundaries the pullback lifts are induced by the continuous maps 

$$
C(H^{(0)},M)\longrightarrow C(G^{(0)},M),\qquad f\longmapsto f\circ F^{(0)},
$$

and their analogues for $K$; hence they are continuous for the intrinsic
Polish coboundary topologies. The maps $c\mapsto b_c$ and $\sigma\mapsto
w_\sigma$ are compact-open continuous: for every compact subset $C$ of a
unit space, its image under the corresponding natural transformation is
compact. Thus the induced maps on the real-valued and circle-valued
quotients are iso-airomorphisms.

Suppose now that both unit spaces are compact. On bounded-real cocycles, 

$$
\|F^*c\|_\infty\leq\|c\|_\infty, \qquad \|b_c\|_\infty\leq\|c\|_\infty,
$$

and similarly for $K$. Thus $F^*$ and $K^*$ are continuous homomorphic lifts
in both directions, while the preceding coboundary identities show that the
induced quotient maps are mutually inverse. They therefore give the bounded
iso-airomorphism {eq}`eq-dlc-five-categorical-bounded-invariance`.
Moreover, the norm-continuous pullbacks preserve coboundaries and hence
their uniform closures. They therefore restrict to the separable
residual covers $\operatorname{Ph}^0Z_{\mathrm b}^1$, still inducing mutually
inverse quotient maps. Together with vanishing of the full bounded
cohomology, which is also preserved, this gives equality of the shifted
bounded-real lengths.

Assume in addition that $G$ and $H$ are effective and étale. The
formulas 

$$
\Phi(U)=(K^{(0)})^{-1}(U),\qquad \Psi(V)=(F^{(0)})^{-1}(V)
$$

define inverse lattice isomorphisms between the invariant open subsets of $
G^{(0)}$ and those of $H^{(0)}$, and restrict to inverse Boolean
isomorphisms between their invariant clopen subsets. Indeed, for invariant $
U\subseteq G^{(0)}$, the arrow $\eta_x:x\to KF(x)$ gives $x\in U$ if and
only if $KF(x)\in U$, so $\Psi\Phi(U)=U$; the identity $\Phi\Psi(V)=V$
follows similarly from $\zeta$. In particular, the corresponding reductions
are minimal simultaneously.

The proper-principal part of 
{eq}`eq-dlc-five-universal-zero-derivation-decomposition` is also preserved.
Let $U\subseteq G^{(0)}$ be invariant and clopen, put $V=\Phi(U)$, and
suppose that $G|_U$ is proper and principal. Principality of $H|_V$ follows
directly: if $h\in H|_V$ is isotropy at $y$, then $K(h)$ is isotropy in $
G|_U $, hence is a unit, and naturality of $\zeta$ gives 

$$
h=\zeta_y^{-1}FK(h)\zeta_y=1_y.
$$

Because $G|_U$ is proper and $U$ is compact, $G|_U$ has compact arrow space.
The space 

$$
Z=\bigl\{(y,g,z)\in V\times(G|_U)\times V: K^{(0)}(y)=r(g),\ K^{(0)}(z)=s(g)
\bigr\}
$$

is compact, and the continuous map 

$$
Z\longrightarrow H|_V, \qquad (y,g,z)\longmapsto\zeta_y^{-1}F(g)\zeta_z
$$

is surjective: for $h:z\to y$ take $g=K(h)$ and use naturality of $\zeta$.
Thus $H|_V$ has compact arrow space and is proper. The converse follows by
interchanging $G$ and $H$. Consequently, a decomposition of the form 
{eq}`eq-dlc-five-universal-zero-derivation-decomposition` exists for $G$ if and
only if one exists for $H$.

The equality of the bounded-real cohomological lengths, formula 
{eq}`eq-dlc-five-geometric-derivation-formula`, and the preceding equivalence
give $d_\Sigma=d_\Omega$ for arbitrary twists. Equality of the circle-valued
cohomological lengths and 
{eq}`eq-dlc-five-geometric-absolute-automorphism-formula` then give $
q_\Sigma=q_\Omega$, proving {eq}`eq-dlc-five-categorical-four-tuple-invariance`
. Outside the sheet {eq}`eq-dlc-five-only-twist-sensitive-sheets`, one has $
p_\Sigma=\ell^1(G;\mathbb{T})=\ell^1(H;\mathbb{T})=p_\Omega$, proving 
{eq}`eq-dlc-five-categorical-full-tuple-invariance` there.

Finally, under residual topological principality, {prf:ref}`cor-dlc-five-length-principal-inner-exact` gives 

$$
d_\Sigma=\ell_{\mathrm{b}}^1(G;\mathbb{R}),\qquad p_\Sigma=q_\Sigma=\ell^1(G;
\mathbb{T})
$$

for every twist $\Sigma\to G$, and gives the analogous identities for every $
\Omega\to H$. Hence {eq}`eq-dlc-five-categorical-full-tuple-invariance` also
holds on the exceptional sheet.
:::

:::{prf:theorem} LogicArtificialis, Theorem 6.21 of {cite}`LupiniCartanLength2026`
:label: thm-la-dlc-categorical-invariance

Let $G$ and $H$ be locally compact Polish groupoids, and suppose there are
continuous functors $F\colon G\to H$ and $K\colon H\to G$ with continuous natural
isomorphisms $\operatorname{id}_G\Rightarrow KF$ and $\operatorname{id}_H\Rightarrow FK$.
Then $\ell^1(G;\mathbb{R})=\ell^1(H;\mathbb{R})$ and
$\ell^1(G;\mathbb{T})=\ell^1(H;\mathbb{T})$, and if both unit spaces are compact,
$\ell^1_{\mathrm b}(G;\mathbb{R})=\ell^1_{\mathrm b}(H;\mathbb{R})$. If moreover $G$
and $H$ are effective and étale, then for all twists $\Sigma\to G$ and
$\Omega\to H$ the associated Cartan pairs have the same coordinates $\rho$,
$\tau$, $d$, $q$, and the same dynamical length unless
$(\tau,d,q)=(0,1,1)$ for both; this exception disappears if $G$ and $H$ are
residually topologically principal (Theorem 6.21 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-dlc-five-categorical-equivalence-invariance`.
:::

*Proof summary.* Pullback along $F$ and $K$ maps cocycles to cocycles and
coboundaries to coboundaries, and the natural isomorphisms provide explicit
potentials showing that the composites act as the identity on cohomology. The
resulting isomorphisms of groups with a Polish cover preserve phantom lengths.
The statements on Cartan pairs follow from
{prf:ref}`cor-la-dlc-twist-rigidity` and {prf:ref}`cor-la-dlc-residual-collapse`.

:::{prf:remark} Categorical equivalence versus Morita equivalence, Remark 6.22 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-five-bar-cohomology-not-general-morita

{prf:ref}`thm-dlc-five-categorical-equivalence-invariance` is not a general
Morita-invariance theorem. Tu's sheaf and Čech cohomology groups are
Morita invariant (Proposition 8.1 of {cite}`Tu2006`), but $H^1(G;
\mathbb{T})$ in this paper is the continuous-bar subgroup corresponding to
equivariant circle bundles whose underlying bundle over $G^{(0)}$ is
trivial. That subgroup need not be preserved by an arbitrary Morita
equivalence.

For example, let $\pi:S^2\to\mathbb{RP}^2$ be the antipodal double cover and
let 

$$
R(\pi)=S^2\times_{\mathbb{RP}^2}S^2\rightrightarrows S^2
$$

be its Čech groupoid. The groupoid $R(\pi)$ is Morita equivalent to the
unit groupoid on $\mathbb{RP}^2$, whose continuous-bar $H^1(-;\mathbb{T})$
is zero. On the other hand, the nontrivial principal circle bundle over $
\mathbb{RP}^2$, with Chern class the nonzero element of 

$$
\check{\mathrm{H}}^2(\mathbb{RP}^2;\mathbb{Z})\cong\mathbb{Z}/2,
$$

pulls back to a trivial bundle over $S^2$. A choice of pullback
trivialization supplies a circle cocycle on $R(\pi)$. If this cocycle were a
continuous-bar coboundary, modifying the chosen trivialization by its
transfer function would make the descent cocycle identically one. The
modified trivialization would then descend to a global trivialization of the
original circle bundle over $\mathbb{RP}^2$, a contradiction. Thus 

$$
H^1(R(\pi);\mathbb{T})\neq0.
$$

This does not affect the full-open ample result below, whose return-section
argument directly preserves the continuous-bar subgroups.
:::

:::{prf:theorem} Return-section invariance, Theorem 6.23 of {cite}`LupiniCartanLength2026`
:label: thm-dlc-five-return-section-invariance

Let $G$ be a locally compact
Polish topological groupoid with unit space $X$, let $U\subseteq X$ be open,
and suppose there is a continuous map $\eta:X\to G$ such that 

$$
r(\eta(x))=x,\qquad s(\eta(x))\in U.
$$ (eq-dlc-five-return-section-hypothesis)

Then restriction induces iso-airomorphisms 

$$
H^1(G;\mathbb{R})\cong H^1(G|_U;\mathbb{R}),\qquad H^1(G;\mathbb{T})\cong
H^1(G|_U;\mathbb{T}),
$$ (eq-dlc-five-return-section-isomorphisms)

and consequently $\ell^1(G;\mathbb{R})=\ell^1(G|_U;\mathbb{R})$ and $
\ell^1(G;\mathbb{T})=\ell^1(G|_U;\mathbb{T})$. If $X$ is compact and $U$ is
clopen, restriction also induces an iso-airomorphism 

$$
H_{\mathrm{b}}^1(G;\mathbb{R})\cong H_{\mathrm{b}}^1(G|_U;\mathbb{R}),
$$

and hence preserves the bounded-real cohomological length. If, moreover, $G$
is effective and étale, then, for all twists $\Sigma\to G$ and $
\Omega\to G|_U$, 

$$
\begin{aligned} &\bigl(\ell_{\mathrm b}^1(G;\mathbb R),
\ell^1(G;\mathbb T),d_\Sigma,q_\Sigma\bigr)\\ &\qquad=\bigl(\ell_{\mathrm
b}^1(G|_U;\mathbb R),\ell^1(G|_U;\mathbb
T),d_\Omega,q_\Omega\bigr). \end{aligned}
$$

Unless 

$$
\ell^1(G;\mathbb{T})=\ell^1(G|_U;\mathbb{T})=0,\qquad
d_\Sigma=d_\Omega=1,\qquad q_\Sigma=q_\Omega=1,
$$

one has 

$$
\ell(A_\Sigma,D_G)=\ell(A_\Omega,D_{G|_U}).
$$

The exclusion is unnecessary if both $G$ and $G|_U$ are residually
topologically principal.
:::

:::{prf:proof}
Put $\kappa=s\circ\eta:X\to U$, let $i:G|_U\hookrightarrow G$ be inclusion,
and define 

$$
P(\gamma)=\eta(r(\gamma))^{-1}\gamma\eta(s(\gamma)).
$$

Then $P:G\to G|_U$ is a continuous functor. The arrows $\eta(x):\kappa(x)\to
x$ form a continuous natural isomorphism $iP\Rightarrow\operatorname{id}_G$, while
their restriction to $U$ forms a natural isomorphism $Pi\Rightarrow\operatorname{id}
_{G|_U}$. Thus $i$ and $P$ are continuous categorical quasi-inverses. Apply
{prf:ref}`thm-dlc-five-categorical-equivalence-invariance`. Under the latter
hypotheses, $G|_U$ is again effective and étale, so the conclusions of
that theorem for the four twist-independent entries of the dynamical length
and for its off-sheet invariance apply.
:::

:::{prf:corollary} Full-open cohomological invariance, Corollary 6.24 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-full-open-cohomological-invariance

Let $G$ be a locally
compact Polish ample groupoid with unit space $X$, and let $U\subseteq X$ be
full and open. Then $(G,U)$ satisfies the return-section hypothesis
{eq}`eq-dlc-five-return-section-hypothesis`. Consequently, all the
cohomological conclusions of {prf:ref}`thm-dlc-five-return-section-invariance`
hold for $G$ and $G|_U$; under the additional hypotheses stated there, so do
its dynamical conclusions.
:::

:::{prf:proof}
Fullness and ampleness give compact open bisections $B_n$, $n\in\mathbb{N}$,
such that $s(B_n)\subseteq U$ and the sets $r(B_n)$ cover $X$. Put 

$$
V_n=r(B_n)\setminus\bigcup_{j<n}r(B_j).
$$

After discarding the empty sets, the $V_n$ form a disjoint compact open
partition of $X$. Define $\eta$ on $V_n$ to be the inverse of $
r|_{B_n}:B_n\to r(B_n)$. This gives a continuous map $\eta:X\to G$ with 

$$
r(\eta(x))=x,\qquad s(\eta(x))\in U.
$$ (eq-dlc-five-full-open-return-section)

{prf:ref}`thm-dlc-five-return-section-invariance` gives the two unconditional
iso-airomorphisms and all the additional conclusions under the theorem's
hypotheses.
:::

:::{prf:corollary} Morita–Kakutani invariance, Corollary 6.25 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-five-morita-kakutani-invariance

Let $G$ and $H$ be locally
compact Polish ample groupoids. If they are equivalent in any of the Morita,
Kakutani, or weak Kakutani senses identified in Theorem 3.12 of {cite}`FarsiKumjianPaskSims2019`, then 

$$
\bigl(\ell^1(G;\mathbb{R}),\ell^1(G;\mathbb{T})\bigr) =\bigl(\ell^1(H;
\mathbb{R}),\ell^1(H;\mathbb{T})\bigr).
$$

If both unit spaces are compact, then also $\ell_{\mathrm{b}}^1(G;\mathbb{R}
)=\ell_{\mathrm{b}}^1(H;\mathbb{R})$. If, moreover, $G$ and $H$ are
effective, then, for all twists $\Sigma\to G$ and $\Omega\to H$, 

$$
\begin{aligned} &\bigl(\ell_{\mathrm b}^1(G;\mathbb R),
\ell^1(G;\mathbb T),d_\Sigma,q_\Sigma\bigr)\\ &\qquad=\bigl(\ell_{\mathrm
b}^1(H;\mathbb R), \ell^1(H;\mathbb
T),d_\Omega,q_\Omega\bigr). \end{aligned}
$$ (eq-dlc-five-morita-kakutani-four-tuple-invariance)

Unless 

$$
\ell^1(G;\mathbb{T})=\ell^1(H;\mathbb{T})=0,\qquad
d_\Sigma=d_\Omega=1,\qquad q_\Sigma=q_\Omega=1,
$$

one has 

$$
\ell(A_\Sigma,D_G)=\ell(A_\Omega,D_H).
$$

The dynamical lengths of the associated Cartan pairs agree without this
exclusion if one (and hence both) of the groupoids is residually
topologically principal.
:::

:::{prf:proof}
The cited equivalence theorem, whose ampleness and $\sigma$-compact unit space hypotheses hold here, supplies through its Kakutani clause full clopen subsets $U\subseteq
G^{(0)}$ and $V\subseteq H^{(0)}$ such that $G|_U\cong H|_V$. Apply
{prf:ref}`cor-dlc-five-full-open-cohomological-invariance` on both sides and
{prf:ref}`thm-dlc-five-categorical-equivalence-invariance` to the isomorphism
of the reductions. This proves equality of the real and circle-valued
cohomological lengths. If the unit spaces are compact, then $U$ and $V$ are
compact and the same argument also proves equality of the bounded-real
cohomological lengths; under effectiveness it proves 
{eq}`eq-dlc-five-morita-kakutani-four-tuple-invariance`. Outside the sheet 
{eq}`eq-dlc-five-only-twist-sensitive-sheets`, equality of the dynamical
lengths of the associated Cartan pairs follows because $p_\Sigma=\ell^1(G;
\mathbb{T})=\ell^1(H;\mathbb{T})=p_\Omega$.

Residual topological principality—called essential principality in the
cited paper—is preserved by groupoid equivalence (Theorem 3.4(ii) of {cite}`VanWykWilliams2024`). For a residually topologically
principal groupoid, {prf:ref}`cor-dlc-five-length-principal-inner-exact` gives $d_\Sigma=\ell_{\mathrm{b}}^1(G;
\mathbb{R})$ and $p_\Sigma=q_\Sigma=\ell^1(G;\mathbb{T})$ for every twist $
\Sigma\to G$, and likewise $d_\Omega=\ell_{\mathrm{b}}^1(H;\mathbb{R})$ and $
p_\Omega=q_\Omega=\ell^1(H;\mathbb{T})$ for every twist $\Omega\to H$. Thus
the bounded-real and circle-valued cohomological lengths determine the
dynamical lengths of the
associated Cartan pairs also on the exceptional sheet.
:::

:::{prf:corollary} LogicArtificialis, Corollary 6.25 of {cite}`LupiniCartanLength2026`
:label: cor-la-dlc-morita-kakutani

The conclusions of {prf:ref}`thm-la-dlc-categorical-invariance` hold for locally
compact Polish ample groupoids that are Morita equivalent, Kakutani equivalent or
weakly Kakutani equivalent in the sense of Theorem 3.12 of {cite}`FarsiKumjianPaskSims2019`
(Corollary 6.25 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`cor-dlc-five-morita-kakutani-invariance`.
:::

*Proof summary.* By Theorem 3.12 of {cite}`FarsiKumjianPaskSims2019` the two
groupoids have isomorphic reductions $G|_U\cong H|_V$ to full clopen subsets of
their unit spaces. For an ample groupoid, reduction to a full open subset of the
unit space preserves the cohomology and, under the hypotheses of the
theorem, the dynamical length, and
{prf:ref}`thm-la-dlc-categorical-invariance` applies to the isomorphism of the
reductions. Residual topological principality is preserved by groupoid
equivalence (Theorem 3.4(ii) of {cite}`VanWykWilliams2024`).

:::{prf:remark} Remark 6.26 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-categorical-equivalence-and-ample-reductions

The residual-principality conclusion of
{prf:ref}`cor-dlc-five-morita-kakutani-invariance` requires no exact
twist. Exactness is still used for the primitive-spectrum and ideal-lattice
identifications in {prf:ref}`cor-dlc-five-finite-quasi-orbit-exact-trichotomy`.
Kirchberg–Wassermann exactness is itself preserved by groupoid
equivalence (Theorem 4.9 of {cite}`LaLonde2016`).
:::

(sec-dlc-sharpness-realizations-and-twist-dependence)=
### Sharpness, realizations, and twist dependence

{prf:ref}`thm-dlc-five-small-value-realization-rigidity` and
{prf:ref}`cor-dlc-five-sharp-multiplicity-bounds` settle the low-value
sharpness questions. At and above circle length one,
{prf:ref}`thm-dlc-five-length-comparison` forces a constant quintuple and
excludes nonzero limit ordinals and $\tfrac12+\varepsilon$.
{prf:ref}`cor-dlc-cartan-successor-exclusion` further excludes every
$\sigma+\tfrac12-\varepsilon$ with $\sigma$ a countable successor.
Thus every dynamical length with $\ell^1(G;\mathbb{T})\geq1$ has the form
$(L,L,L,L,L)$, where $L$ is a countable successor ordinal, an ordinary
half-value $\alpha+\tfrac12>1$, or an upper half-value
$\alpha+\tfrac12+\varepsilon>1$.

:::{prf:remark} Common values above the first level, Remark 6.27 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-fractional-common-values

Every value $L>1$ allowed by the preceding exclusions is realized as
the common dynamical length of a separable unital Cartan pair, already
with trivial twist and principal amenable Weyl groupoid. More precisely, a further preprint of LogicArtificialis gives
standard AF diagonals realizing all countable successor ordinals
(Theorem 1.4(i), (iii) of {cite}`LupiniAFSpectra2026`), and both ordinary and upper
half-values over every nonzero countable ordinal
(Corollaries 8.19 and 9.15 of {cite}`LupiniAFSpectra2026`). Its long
transfinite constructions are contained in that preprint. Those results apply the comparison and exclusion
theorems proved here; they are recorded for completeness and are not
used in any proof in the present paper.
:::

:::{prf:remark}
:label: rem-la-dlc-af

Every value $L>1$ of the scale not excluded by
{prf:ref}`thm-la-dlc-comparison`(6) is the common value of all five
coordinates of the dynamical length of a separable unital Cartan pair, already
with trivial twist and principal amenable Weyl groupoid: standard AF diagonals of
$2$-subhomogeneous AF algebras realise every countable successor ordinal and,
over every nonzero countable ordinal $\mu$, both $\mu+\tfrac12$ and
$\mu+\tfrac12+\varepsilon$ (Remark 6.27 of {cite}`LupiniCartanLength2026`)
({prf:ref}`thm-la-afs-spectrum` and {prf:ref}`thm-la-afs-realizations`).
[](#sec-dynamical-spectra-af) computes all the dynamical spectra of AF
algebras and their Cartan pairs.
:::

The two exceptional general-groupoid pairs from
Question 3.44 and Problem 4.8 of {cite}`LupiniGroupoidLength2026`
are settled in [](#sec-dlc-op-sec-exceptional-groupoid-pairs).
{prf:ref}`thm-dlc-op-thm-exceptional-pair-realization` realizes
$(1,\tfrac12+\varepsilon)$ with a nonopen source map, whereas
{prf:ref}`cor-la-dlc-no-lower-pair` excludes
$(\tfrac32,\tfrac32-\varepsilon)$ for all locally compact Polish
groupoids with compact units. Neither pair occurs for Weyl groupoids.
These results are independent of the common-value realizations in
{prf:ref}`rem-dlc-fractional-common-values`.
In the Cartan setting, {prf:ref}`cor-dlc-five-length-principal-inner-exact`
excludes $(0,\tfrac12,1,\tfrac12,1)$ under residual topological
principality without an exact reference twist.
The remaining possible twist dependence does occur, even for a compact
amenable groupoid.

:::{prf:proposition} Twist dependence at the zero circle endpoint, Proposition 6.28 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-twist-dependent-setwise-length

There is a compact metrizable effective Hausdorff étale groupoid $G$
and a twist $\Sigma_L\to G$ such that, for

$$
 D=C(G^{(0)}),\qquad A_L=C_{\mathrm r}^*(G;\Sigma_L),\qquad
 A_0=C_{\mathrm r}^*(G),
$$

both inclusions are separable unital Cartan pairs and

$$
 \ell(A_L,D)=(0,0,1,0,1),\qquad
 \ell(A_0,D)=(0,0,1,\tfrac12,1).
$$

The groupoid $G$ is amenable, and every unitary normalizer of $D$ in
$A_L$ belongs to $D$.
:::

:::{prf:proof}
Let $Y=\mathbb{RP}^2$, let $\pi:S^2\to Y$ be the antipodal double cover,
and consider the Hermitian complex line bundle

$$
 L=(S^2\times\mathbb C)/((z,w)\sim(-z,-w)).
$$

Multiplication in the second coordinate identifies $L^{\otimes2}$ with
the trivial line bundle. However, $L$ has no continuous nowhere-zero
section. Indeed, such a section would give, after pullback and
normalization, a continuous map $v:S^2\to\mathbb T$ with
$v(-z)=-v(z)$. On an equator parametrized by $z(t)$,
$0\leq t\leq2\pi$, choose a continuous argument $a(t)$ for $v(z(t))$.
The continuous function $a(t+\pi)-a(t)$ takes values in
$\pi+2\pi\mathbb Z$ for $0\leq t\leq\pi$, so it is constant.
Consequently $a(2\pi)-a(0)=2\pi(2k+1)$ for some integer $k$.
The equatorial map has odd degree, whereas its extension over a
hemisphere forces its degree to be zero. This is a contradiction.

Put

$$
 S=\{0\}\cup\{\pm1/n:n\geq1\},\qquad X=Y\times S,
 \qquad\Gamma=\mathbb Z/2\mathbb Z,
$$

and let $\Gamma$ act by $g\cdot(y,x)=(y,(-1)^g x)$.
Set $G=X\rtimes\Gamma$, writing an arrow as $(y,x,g)$ with source
$(y,x)$ and range $(y,(-1)^g x)$. Thus

$$
 (y,(-1)^h x,g)(y,x,h)=(y,x,g+h).
$$

This groupoid is compact, metrizable, Hausdorff, and étale. Its free
units are the dense set $Y\times(S\setminus\{0\})$, so it is
topologically principal and effective. The finite acting group makes
it amenable. Its reduction to $Y\times\{0\}$ has isotropy $\Gamma$
at every unit; in particular, $G$ is neither principal nor residually
topologically principal.

Define $\Sigma_L$ as the quotient of
$S^2\times S\times\Gamma\times\mathbb T$ by

$$
 (z,x,g,\lambda)\sim(-z,x,g,(-1)^g\lambda),
$$

with projection $[z,x,g,\lambda]\mapsto(\pi(z),x,g)$.
Using composable representatives over the same $z$, set

$$
 [z,(-1)^h x,g,\lambda]\,[z,x,h,\mu]
       =[z,x,g+h,\lambda\mu].
$$

Changing both representatives from $z$ to $-z$ multiplies the last
coordinate by $(-1)^{g+h}$, as prescribed by the equivalence relation
for the product. Multiplication is therefore well-defined, and

$$
 [z,x,g,\lambda]^{-1}=[z,(-1)^g x,g,\overline\lambda].
$$

Local sections of the double cover give local charts for these maps
and make the projection a locally trivial principal circle bundle.
Scalar multiplication on $\lambda$ is central, and the bundle above
the unit arrows is canonically $X\times\mathbb T$. These formulas
define a twist whose associated line bundle above the arrows labelled
$1$ is the pullback of $L$ along $X\to Y$.
Renault's theorem now gives the two asserted Cartan pairs with Weyl
groupoid $G$ (Theorem 5.2 of {cite}`Renault2008`).

We next compute the two cohomological coordinates. A real cocycle is
determined by its values $c(y,x)=c(y,x,1)$, which satisfy
$c(y,-x)=-c(y,x)$. The function $b(y,x)=-c(y,x)/2$ has
$\partial b=c$. Every real cocycle is bounded because $G$ is compact,
so $H_b^1(G;\mathbb R)=0$ and $\rho=0$.
A circle-valued cocycle is similarly determined by a continuous
$a:X\to\mathbb T$ satisfying $a(y,-x)a(y,x)=1$.
Connectedness of $Y$ makes $a(y,0)\in\{1,-1\}$ independent of $y$.
This value is $1$ for every coboundary. Conversely, if $a(y,0)=1$, set

$$
 b(y,0)=1,\qquad b(y,1/n)=1,\qquad b(y,-1/n)=a(y,1/n).
$$

Compactness of $Y$ and continuity of $a$ give uniform convergence
$a(y,1/n)\to1$ in $y$, so $b$ is continuous and
$b(y,-x)\overline{b(y,x)}=a(y,x)$.
Evaluation at $Y\times\{0\}$ therefore induces
$H^1(G;\mathbb T)\cong\mathbb Z/2\mathbb Z$; the nontrivial class
is represented by $a\equiv-1$.
In particular, $B^1(G;\mathbb T)$ is the kernel of a continuous map
from $Z^1(G;\mathbb T)$ to $\{1,-1\}$, hence is closed, and $\tau=0$.

Let $u\in U(A_L)$ normalize $D$. The normalizer–bisection
correspondence used in {prf:ref}`prop-dlc-twisted-weyl-extensions`
represents $u$ as a continuous unit-norm section on a full compact open
bisection $B$. Its source section has the form

$$
 (y,x)\longmapsto(y,x,e(y,x)),\qquad e:X\to\Gamma\text{ continuous}.
$$

For each fixed $x$, connectedness of $Y$ makes $e(y,x)$ constant in $y$.
If this constant were $1$, the restriction of $u$ to that slice would
give a nowhere-zero section of $L$, which is impossible. Thus
$e\equiv0$ and $u\in U(D)$. It follows that

$$
 \operatorname{Inn}(A_L|D)=\operatorname{Inn}^{D}(A_L).
$$

By {prf:ref}`prop-dlc-cohomological-circle`, this is the closed
subgroup $B^1(G;\mathbb T)$ of
$\operatorname{Aut}^{D}(A_L)\cong Z^1(G;\mathbb T)$.
Pointwise fixation of $D$ is closed in $\operatorname{Aut}(A_L|D)$, so
$\operatorname{Inn}(A_L|D)$ is closed and
$\ell_{\mathrm{Aut}}(A_L|D)=0$.
The Cartan inclusion is nevertheless regular: sections on small
bisections give normalizers that generate $A_L$, using local
triviality of the line bundle.

For the trivial twist, write $A_0=C(X)\rtimes\Gamma$ and denote the
canonical order-two unitary by $U$.
For $E\subseteq\mathbb N$, let $h_E$ fix $Y\times\{0\}$ and flip
the pair $\{1/n,-1/n\}$ exactly when $n\in E$. This is a
homeomorphism of $X$ commuting with the action of $\Gamma$, and hence
defines an automorphism $\alpha_E$ of $A_0$ by

$$
 \alpha_E(f)=f\circ h_E^{-1}\quad(f\in D),\qquad\alpha_E(U)=U.
$$

For finite $E$, let $p_E$ be the characteristic function of the
invariant clopen set $Y\times\{\pm1/n:n\in E\}$. Then
$w_E=(1-p_E)+p_EU$ is a unitary normalizer and
$\alpha_E=\operatorname{Ad}(w_E)$.
Choose $E$ infinite and coinfinite and put
$E_m=E\cap\{1,\ldots,m\}$.
The maps $h_{E_m}$ and their inverses converge uniformly to $h_E$ and
its inverse: their discrepancies are confined to $|x|\leq1/(m+1)$.
Thus $\alpha_{E_m}(f)\to\alpha_E(f)$ in norm for every $f\in D$.
Since all these automorphisms fix $U$ and $D$ together with $U$
generates $A_0$, one has $\alpha_{E_m}\to\alpha_E$ in point norm.

The automorphism $\alpha_E$ is not inner. An implementing unitary
would normalize $D$, and its supporting full bisection would have a
continuous label $e:X\to\Gamma$ equal to $1$ on the slices
$Y\times\{\pm1/n\}$ for $n\in E$ and to $0$ on those for
$n\notin E$. Restriction to any fixed $y$ would be discontinuous at
$x=0$. Thus $\operatorname{Inn}(A_0|D)$ is not closed.
{prf:ref}`prop-dlc-effective-sheetwise-solecki-tower`, applied with
$\tau=0$, now gives $\ell_{\mathrm{Aut}}(A_0|D)=\tfrac12$.
Finally, $G$ is compact, effective, and nonprincipal, so
{prf:ref}`cor-dlc-five-compact-effective-classification` gives $d=q=1$
for both twists. This proves the two asserted quintuples.
:::

:::{prf:proposition} LogicArtificialis, Proposition 6.28 of {cite}`LupiniCartanLength2026`
:label: prop-la-dlc-twist-dependence

There are a compact metrizable, effective, amenable Hausdorff étale groupoid $G$
and a twist $\Sigma_L\to G$ such that, with $D=C(G^{(0)})$,

$$
\ell(C^*_{\mathrm r}(G;\Sigma_L),D)=(0,0,1,0,1),\qquad
\ell(C^*_{\mathrm r}(G),D)=(0,0,1,\tfrac12,1)
$$

(Proposition 6.28 of {cite}`LupiniCartanLength2026`). Thus the exceptional sheet of
{prf:ref}`cor-la-dlc-twist-rigidity` occurs.
:::

:::{prf:proof}
This is {prf:ref}`prop-dlc-twist-dependent-setwise-length`; its two
quintuples lie on the sheet $(\tau,d,q)=(0,1,1)$ and differ in the coordinate $p$.
:::

*Proof summary.* Let $Y$ be the real projective plane and
$S=\{0\}\cup\{\pm1/n:n\geq1\}$, and let $G$ be the transformation groupoid of the
action of $\mathbb{Z}/2\mathbb{Z}$ on $Y\times S$ by $(y,x)\mapsto(y,-x)$. The twist
$\Sigma_L$ is built from the Hermitian line bundle $L$ on $Y$ obtained from the
trivial bundle on the sphere by the antipodal identification $(z,w)\sim(-z,-w)$;
its square is trivial, but it has no nowhere-zero continuous section. For this
reason every unitary normaliser of $D$ in $C^*_{\mathrm r}(G;\Sigma_L)$ lies in
$D$, so the setwise relative inner automorphisms coincide with the pointwise ones,
which form a closed subgroup, and $p=0$. For the trivial twist, automorphisms that
flip infinitely many of the pairs $\{1/n,-1/n\}$ are limits of inner ones without
being inner, and $p=\tfrac12$. The other coordinates are computed directly.

(sec-dlc-op-sec-exceptional-groupoid-pairs)=
## Exceptional cohomological pairs beyond open source maps

The following results distinguish the two exceptional pairs left open in
Question 3.44 and Problem 4.8 of {cite}`LupiniGroupoidLength2026`.
The pair $(\tfrac32,\tfrac32-\varepsilon)$ is impossible, whereas
$(1,\tfrac12+\varepsilon)$ occurs for a principal groupoid on the circle
whose source map is not open. We also give obstructions locating the
geometry needed for the latter construction. These are statements about
general locally compact Polish groupoids, not additional Weyl-groupoid
or AF realization results.

(sec-dlc-op-sec-unequal-pairs)=
### Exclusion of the initial lower-fractional discrepancy

Throughout this section $G$ is a locally compact Polish
groupoid with compact unit space $X$. Neither source nor range
is assumed open. Put

$$
 E=Z^1(G;\mathbb R),\qquad B=\partial C(X,\mathbb R),\qquad
 I=\ker(\partial:C(X,\mathbb R)\to E),
$$

where $E$ has its compact-open Fréchet topology and $B$ its
intrinsic quotient Banach norm from $C(X,\mathbb R)/I$.

:::{prf:proposition} Proposition 7.1 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-op-prop-sigma-three-closed

If $B\in\boldsymbol\Sigma^0_3(E)$, then $B$ is closed in the
uniform norm on $Z_b^1(G;\mathbb R)$.
:::

:::{prf:proof}
Choose increasing compact subsets $H_k$ whose interiors cover $G$,
and set

$$
 F_k=\Delta_X\cup(r,s)(H_k)\cup(s,r)(H_k),\qquad
 R=(r,s)(G),\qquad Q=\overline R\subseteq X^2.
$$

The $F_k$ are compact reflexive symmetric relations. Their union
is $R$, which is an equivalence relation. For $f\in C(X,\mathbb R)$,

$$
 \|\partial f\|_{C(H_k)}=\|T_{F_k}f\|_{C(F_k)},\qquad
 T_Ff(x,y)=f(x)-f(y).
$$

The compact-open closure $Y=\overline B^{\,E}$ is therefore
isomorphic to the Fréchet completion of the increasing compact
incidence family $(F_k)$, with the same intrinsic denominator
$C(X,\mathbb R)/I$. More explicitly, the seminorm identities identify
the two dense gradient spaces and their complete Hausdorff
completions. The topology on $E$ is defined by the $H_k$, and
$E$ is closed in $C(G,\mathbb R)$.

Membership in $\boldsymbol\Sigma^0_3(E)$ implies membership in
$\boldsymbol\Sigma^0_3(Y)$. Apply the increasing-incidence
obstruction {prf:ref}`thm-dlc-inc-thm-directed-incidence`. In its notation the conclusion is

$$
 N_Q=T_Q C(X,\mathbb R)=P_Q,
 \qquad P_Q=\overline{T_Q C(X,\mathbb R)}^{\,C(Q)}.
$$

For continuous gradients, density of $R$ in $Q$ gives

$$
 \|\partial f\|_\infty
 =\sup_{(x,y)\in R}|f(x)-f(y)|
 =\|T_Qf\|_{C(Q)}.
$$

Thus the uniform completion of $B$ is isometric to $P_Q$.
The equality $N_Q=P_Q$ says exactly that $B$ is already complete,
and hence uniformly closed in $Z_b^1(G;\mathbb R)$.
:::

:::{prf:corollary} LogicArtificialis, Corollary 7.2 of {cite}`LupiniCartanLength2026`
:label: cor-la-dlc-no-lower-pair

No locally compact Polish groupoid $G$ with compact unit space has
$(\ell^1_{\mathrm b}(G;\mathbb{R}),\ell^1(G;\mathbb{T}))=(\tfrac32,\tfrac32-\varepsilon)$
(Corollary 7.2 of {cite}`LupiniCartanLength2026`).
:::

:::{prf:proof}
The ordinary real and circle lengths are equal by
Theorem 4.1 of {cite}`LupiniGroupoidLength2026`. The proposed ordinary length
$\tfrac32-\varepsilon$ therefore puts $B$ in
$\boldsymbol\Sigma^0_3(E)$, as also recorded in
Remark 4.7 of {cite}`LupiniGroupoidLength2026`. {prf:ref}`prop-dlc-op-prop-sigma-three-closed`
makes $B$ uniformly closed. In the bounded normalization of
Definition 3.2 of {cite}`LupiniGroupoidLength2026`, the length is zero when
$B=Z_b^1(G;\mathbb R)$ and otherwise equals

$$
 1+\ell_{\mathrm{Ph}}\bigl(\overline B^{\,\|\cdot\|_\infty}/B\bigr).
$$

Uniform closedness makes this at most one, contradicting
$\rho=\tfrac32$.
:::

*Proof summary.* Since $\ell^1(G;\mathbb{R})=\ell^1(G;\mathbb{T})$
({prf:ref}`thm-la-gcl-coefficients`), the value $\tfrac32-\varepsilon$ makes the
real coboundaries a $\boldsymbol\Sigma^0_3$ subset of the cocycles. The norms of
coboundaries on an increasing sequence of compact sets of arrows are the norms of
gradients along compact incidence relations on the unit space, and the incidence
theorem behind {prf:ref}`thm-la-dlc-successor-exclusion` shows that a
$\boldsymbol\Sigma^0_3$ space of coboundaries is closed in the bounded cocycles for
the uniform norm, which forces $\ell^1_{\mathrm b}(G;\mathbb{R})\leq1$.

:::{prf:remark} Proof dependency, Remark 7.3 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-proof-dependency

{prf:ref}`cor-la-dlc-no-lower-pair` answers (Problem 4.8 of {cite}`LupiniGroupoidLength2026`)
by applying {prf:ref}`thm-dlc-inc-thm-directed-incidence`. Its proof does
not invoke this cohomological exclusion, so the dependency is one-way.
:::

(sec-dlc-op-sec-remaining-pair)=
### Obstructions to the initial exceptional pair

The pair $(\rho,\tau)=(1,\tfrac12+\varepsilon)$ of
Question 3.44 of {cite}`LupiniGroupoidLength2026` is not settled by
{prf:ref}`prop-dlc-op-prop-sigma-three-closed`: its coboundary space
is already required to be a proper uniformly closed subspace of
$Z_b^1(G;\mathbb R)$. The following obstruction strengthens the
open-source argument without assuming openness.

:::{prf:proposition} A bounded-variation primitive obstruction, Proposition 7.4 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-op-prop-dbsc-obstruction

Suppose that a bounded continuous real cocycle $c\notin B$ has
a primitive $h=a-b$, where $a,b:X\to\mathbb R$ are bounded lower
semicontinuous functions. Then
$B\notin\boldsymbol\Sigma^0_3(E)$. In particular the exceptional
pair $(1,\tfrac12+\varepsilon)$ cannot occur under this hypothesis.
:::

:::{prf:proof}
Write $a_n\uparrow a$ and $b_n\uparrow b$ with bounded continuous
functions, all uniformly bounded, and put $f_n=a_n-b_n$.
On each compact $H\subseteq G$, the functions $\partial f_n$
converge weakly in $C(H,\mathbb R)$ to $c|_H$, by bounded convergence
against finite signed measures. Mazur's lemma, successively on
an increasing compact exhaustion, gives finite convex blocks
$q_n$ of $(f_j)$ with successive disjoint index supports such that

$$
 \|\partial q_n-c\|_{C(H_n)}<2^{-n}.
$$

Using the same blocks on $(a_j)$ and $(b_j)$ writes $q_n=A_n-B_n$
with both $A_n$ and $B_n$ increasing and uniformly bounded.
Consequently there is $V<\infty$ with

$$
 \sum_n|q_{n+1}(x)-q_n(x)|\leq V\qquad(x\in X).
$$

The sequence $\partial q_n$ cannot be Cauchy in intrinsic $B$:
its Banach limit would map to $c$ in $E$, contrary to $c\notin B$.
Choose $\delta>0$ and successive disjoint intervals
$[n_j,m_j]$ with $n_j<m_j<n_{j+1}$ and

$$
 y_j=q_{m_j}-q_{n_j},\qquad
 d_j=\|\partial y_j\|_B\geq\delta.
$$

The variation estimate gives $\sum_j|y_j(x)|\leq V$ and
$d_j\leq V$. For each fixed $k$, the approximation estimate
gives summability of $\|\partial y_j\|_{C(H_k)}$.
Set $u_j=\partial y_j/d_j$. Then $\|u_j\|_B=1$, all
compact-open seminorms of $(u_j)$ are summable, and for finite
scalar sequences $(t_j)$,

$$
 \left\|\sum_j t_j u_j\right\|_B
 \leq\left\|\sum_j(t_j/d_j)y_j\right\|_\infty
 \leq(V/\delta)\max_j|t_j|.
$$

The terminal $c_0$ obstruction {prf:ref}`thm-dlc-inc-thm-terminal`
excludes $\boldsymbol\Sigma^0_3$ membership. The exceptional
pair would require the smaller class $D(\boldsymbol\Pi^0_2)$,
so is excluded as well.
:::

:::{prf:corollary} Corollary 7.5 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-op-cor-finite-height

If $X$ has finite Cantor–Bendixson height, the exceptional pair
$(1,\tfrac12+\varepsilon)$ cannot occur, for any locally compact Polish
groupoid topology on $G$.
:::

:::{prf:proof}
Every bounded function on such $X$ is a difference of bounded
lower semicontinuous functions. Here is an induction on the
height. The assertion is immediate for finite $X$. Put $F=X'$.
By induction write $h|_F=a-b$ with bounded lower semicontinuous
$a,b$ on $F$. Choose a common constant $M$ above their bounds
and extend both functions by $M$ on $X\setminus F$.
These extensions are lower semicontinuous on $X$; their
difference equals $h$ on $F$ and zero off $F$. The positive
and negative parts of $h\mathbf1_{X\setminus F}$, extended by
zero on $F$, are nonnegative bounded lower semicontinuous
functions, since every point off $F$ is isolated. Adding those
two terms yields the desired representation of $h$.

Every bounded real cocycle has a bounded primitive, without
continuity being asserted: one may take

$$
 h(x)=\sup\{c(g):r(g)=x\}.
$$

The unit and inverse arrows give $0\leq h\leq\|c\|_\infty$,
and left multiplication on range fibers gives
$h(r(g))-h(s(g))=c(g)$. If $H_b^1(G;\mathbb R)\ne0$, choose such a
$c\notin B$ and apply {prf:ref}`prop-dlc-op-prop-dbsc-obstruction`.
If $H_b^1(G;\mathbb R)=0$, then $\rho=0$ and the proposed pair is
again impossible.
:::

:::{prf:proposition} A discrete nonunit component, Proposition 7.6 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-op-prop-discrete-nonunits

Suppose that $G$, as a topological space, is the disjoint union
$X\sqcup D$, where $X$ is its compact unit space and $D$ is discrete.
If $H_b^1(G;\mathbb R)\ne0$, then
$B\notin\boldsymbol\Sigma^0_3(E)$. Consequently the exceptional
pair $(1,\tfrac12+\varepsilon)$ cannot occur in this class either.
:::

:::{prf:proof}
Let $S\subseteq X$ consist of the units whose orbits have at least
two points. Suppose first that $S$ is infinite. Choose distinct
$x_n\in S$ converging to a point $x_*$, with $x_n\ne x_*$.
After passing to a subsequence, choose pairwise disjoint open
neighborhoods $U_n$ of $x_n$ whose closures avoid $x_*$. Choose
$y_n\ne x_n$ in the orbit of $x_n$ and shrink $U_n$ to exclude
$y_n$. There are $f_n\in C(X,[0,1])$ supported in $U_n$ with
$f_n(x_n)=1$. In particular $\sum_n f_n\leq1$ pointwise.
Every element of $I$ has equal values at $x_n$ and $y_n$, so

$$
 d_n=\|\partial f_n\|_B\geq\tfrac12.
$$

Every compact $H\subseteq G$ meets $D$ in finitely many arrows.
Each fixed arrow has nonzero $\partial f_n$ for at most two
indices, since the supports are disjoint; the gradients vanish
on unit arrows. Thus

$$
 \sum_n\|\partial f_n\|_{C(H)}<\infty.
$$

For $u_n=\partial f_n/d_n$ we have $\|u_n\|_B=1$, summability
of every compact-open seminorm, and

$$
 \left\|\sum_n t_nu_n\right\|_B
 \leq\left\|\sum_n(t_n/d_n)f_n\right\|_\infty
 \leq2\max_n|t_n|
$$

for every finitely supported scalar sequence. Apply
{prf:ref}`thm-dlc-inc-thm-terminal`.

If $S$ is finite, every bounded real cocycle vanishes on isotropy:
its restriction to any isotropy group is a bounded homomorphism
to $\mathbb R$. Choose a primitive on each of the finitely many nontrivial
orbits, and extend the resulting function from the finite closed
set $S$ continuously to $X$. This extension is a primitive on all
of $G$, because the other orbits are singletons. Hence
$H_b^1(G;\mathbb R)=0$ in this case. The two alternatives prove the
proposition and exclude the exceptional pair.
:::

:::{prf:remark} The limitation of these obstructions, Remark 7.7 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-the-limitation-of-these-obstructions

For general compact metrizable $X$, a bounded primitive obtained
from range-fiber suprema need not be a difference of bounded
lower semicontinuous functions. Neither its boundedness nor
uniform closedness of $B$ supplies that representation.
Moreover a bounded continuous cocycle need not extend continuously
from the orbit relation to its closure $Q$; the isometry used in
{prf:ref}`prop-dlc-op-prop-sigma-three-closed` concerns the uniform
closure of continuous gradients only. Thus it cannot identify
all of $Z_b^1(G;\mathbb R)$ with $P_Q$.
These arguments alone do not settle $(1,\tfrac12+\varepsilon)$.
[](#sec-dlc-op-sec-countable-fibers) narrows the possible unit spaces,
and [](#sec-dlc-op-sec-split-point-realization) constructs a realization
outside the excluded classes.
:::

(sec-dlc-op-sec-countable-fibers)=
### Countable fibers of the invariant quotient

Throughout this section, $G$ is a locally compact Polish groupoid
with compact metrizable unit space $X$. No openness of the source
map is assumed. Put

$$
 E=Z^1(G;\mathbb R),\qquad I=C(X,\mathbb R)^G,\qquad N=C(X,\mathbb R)/I.
$$

The compact-open topology makes $E$ a separable Fréchet space,
and the quotient norm makes $N$ a separable Banach space.
The coboundary operator induces a continuous injection
$T:N\to E$ with image $B=B^1(G;\mathbb R)$.
Let $\pi:X\to Z$ be the quotient defined by all continuous
invariant functions, so $Z$ is compact metrizable and
$I=\pi^*C(Z,\mathbb R)$. Write $K_z=\pi^{-1}(z)$.
These fibers need not be individual orbits.

We call a Banach space $c_0$-saturated if every infinite-dimensional
closed subspace contains a closed subspace isomorphic to $c_0$.
In particular $C(K,\mathbb R)$ is $c_0$-saturated for countable compact
metrizable $K$: such $K$ is scattered, and this is the implication
(a)$\Rightarrow$(d) of
Main Theorem 11, pp. 237–238 of {cite}`LotzPeckPorta1979`.

:::{prf:lemma} Small images of $c_0$-saturated spaces, Lemma 7.8 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-op-lem-c0-small-image

Let $V$ be a separable $c_0$-saturated Banach space and let
$A:V\to W$ be a continuous linear injection into a separable
Fréchet space. If $A(V)\in\boldsymbol\Sigma^0_3(W)$, then
$A$ is an isomorphic embedding and $A(V)$ is closed in $W$.
:::

:::{prf:proof}
Finite-dimensional $V$ causes no difficulty. Otherwise, suppose
that $A$ is not an isomorphic embedding. By
Lemma 1.10, p. 65 of {cite}`Banakh2000`, there is an infinite-dimensional
closed subspace $V_0\subseteq V$ on which $A$ is compact.
Choose a copy of $c_0$ in $V_0$ and normalize its canonical
basis to obtain $u_n$ with $\|u_n\|_V=1$ and a constant $C$ such that

$$
 \left\|\sum_n a_nu_n\right\|_V\leq C\max_n|a_n|
$$

for all finitely supported real sequences $(a_n)$.
This basis is weakly null. Compactness of $A|_{V_0}$ implies
$Au_n\to0$ in $W$: every subsequential limit must be zero,
since continuous linear functionals separate points of $W$.
For a countable defining family $(p_k)$ of seminorms of $W$,
pass to a subsequence with $p_k(Au_n)\leq2^{-n}$ whenever
$k\leq n$. Every continuous seminorm is then summable on
$(Au_n)$. The terminal $c_0$ obstruction
{prf:ref}`thm-dlc-inc-thm-terminal` contradicts
$A(V)\in\boldsymbol\Sigma^0_3(W)$.
An isomorphic embedding of the complete space $V$ has closed image.
:::

:::{prf:lemma} The invariant quotient norm, Lemma 7.9 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-op-lem-fiber-quotient-norm

For every $f\in C(X,\mathbb R)$,

$$
 \|f+I\|_N=\frac12\sup_{z\in Z}\operatorname{osc}_{K_z}f.
$$

Consequently, with $F_\pi=\{(x,y):\pi(x)=\pi(y)\}$, the map

$$
 f+I\longmapsto\bigl((x,y)\longmapsto\tfrac12(f(x)-f(y))\bigr)
$$

is an isometric embedding of $N$ as a closed subspace of $C(F_\pi,\mathbb R)$.
:::

:::{prf:proof}
Every member of $I$ is constant on each $K_z$, giving the lower
bound in the norm formula. Let $t$ be its right-hand side and
fix $\theta>0$. For each $z$, choose the midpoint $c_z$ of the
extreme values of $f$ on $K_z$. The function
$w\mapsto\max_{x\in K_w}|f(x)-c_z|$ is upper semicontinuous,
so is less than $t+\theta$ on a neighborhood of $z$.
A finite such cover and a subordinate partition of unity give
$c\in C(Z,\mathbb R)$ with $\|f-c\circ\pi\|_\infty\leq t+\theta$.
Letting $\theta\downarrow0$ proves the formula.
The asserted embedding follows immediately; completeness of $N$
makes its image closed.
:::

:::{prf:corollary} Countable compact unit spaces, Corollary 7.10 of {cite}`LupiniCartanLength2026`
:label: cor-dlc-op-cor-countable-units

If $X$ is countable, then

$$
 B\in\boldsymbol\Sigma^0_3(E)\quad\Longrightarrow\quad
 B\text{ is compact-open closed}.
$$

In particular, $(\ell_b^1(G;\mathbb R),\ell^1(G;\mathbb T))$
cannot equal $(1,\tfrac12+\varepsilon)$.
:::

:::{prf:proof}
The closed subspace $F_\pi$ of $X^2$ is countable and compact.
{prf:ref}`lem-dlc-op-lem-fiber-quotient-norm` and $c_0$-saturation of
$C(F_\pi,\mathbb R)$ show that $N$ is $c_0$-saturated.
Apply {prf:ref}`lem-dlc-op-lem-c0-small-image` to $T$.
The proposed pair requires a nonclosed coboundary image of class
$D(\boldsymbol\Pi^0_2)\subseteq\boldsymbol\Sigma^0_3$;
see Question 3.44 and Theorem 4.1 of {cite}`LupiniGroupoidLength2026`.
:::

To treat countable fibers when $X$ itself is uncountable, we
need a descriptive-set-theoretic quotient observation.

:::{prf:lemma} Descent through an open quotient, Lemma 7.11 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-op-lem-sigma-three-descent

Let $q:P\to Q$ be a continuous open surjection of Polish spaces.
If $A\subseteq P$ is saturated, meaning $A=q^{-1}(q(A))$, and
$A\in\boldsymbol\Sigma^0_3(P)$, then
$q(A)\in\boldsymbol\Sigma^0_3(Q)$.
:::

:::{prf:proof}
Write $A=\bigcup_n G_n$, where $G_n=\bigcap_m V_{nm}$ and all
$V_{nm}$ are open. Let $(U_j)$ be a countable base of $P$.
Define

$$
 C_{nj}=q(U_j)\cap
 \bigcap_{m,\ell}
 \left[(Q\setminus q(U_j\cap U_\ell))
       \cup q(U_j\cap U_\ell\cap V_{nm})\right].
$$

The map $q$ is open, so each bracket is the union of a closed
and an open set, hence is $G_\delta$ in the metrizable space $Q$.
Thus $C_{nj}$ is $G_\delta$.

For $y\in q(U_j)$, the defining condition says that every
$V_{nm}$ is dense in the nonempty relatively open fiber
$U_j\cap q^{-1}(y)$. This fiber is Polish, so the condition is
equivalent to $G_n$ being comeager there. If $y\in q(A)$,
saturation gives $q^{-1}(y)\subseteq\bigcup_nG_n$.
By Baire category some $G_n$ is nonmeager in that fiber and,
having the Baire property, is comeager in a nonempty relatively
open basic piece. Hence $y\in C_{nj}$ for some $n,j$.
Conversely, membership in $C_{nj}$ implies that the fiber meets
$G_n\subseteq A$, so $y\in q(A)$. Therefore
$q(A)=\bigcup_{n,j}C_{nj}$, as required.
:::

:::{prf:theorem} Countable fibers suffice, Theorem 7.12 of {cite}`LupiniCartanLength2026`
:label: thm-dlc-op-thm-countable-fibers

If every fiber $K_z$ of the continuous invariant quotient is
countable, then

$$
 B\in\boldsymbol\Sigma^0_3(E)\quad\Longrightarrow\quad
 B\text{ is compact-open closed}.
$$

Consequently the exceptional pair $(1,\tfrac12+\varepsilon)$ is
impossible under this hypothesis.
:::

:::{prf:proof}
Choose an increasing compact exhaustion $(H_k)$ of $G$, cofinal
among its compact subsets, and put

$$
 F_k=\Delta_X\cup(r,s)(H_k)\cup(s,r)(H_k),
 \qquad F_{k,z}=F_k\cap K_z^2.
$$

On $N$, the corresponding incidence seminorm equals
$\|\partial f\|_{C(H_k)}$.
Assume $B\in\boldsymbol\Sigma^0_3(E)$. By the terminal
$c_0$ obstruction there is no nonnegative incidence certificate
of the type constructed in {prf:ref}`thm-dlc-inc-thm-directed-incidence`.
We use the following stronger intermediate conclusion of that
theorem's proof, rather than just its stated uniform-closedness
conclusion: there exist a finite set $S\subseteq Z$, an index
$k$, and an integer $M\geq1$ such that

$$
 K_z^2=(F_{k,z})^M\qquad(z\notin S).
$$ (eq-dlc-op-eq-finite-exception-fibers)

Indeed, the first step of that proof shows that every continuous
invariant on a restricted fibre is constant. Its fourth step
gives $R_z=(F_{k,z})^M$ off a finite set, where $R_z$ is the
restricted orbit relation. This is a closed equivalence relation;
a nontrivial compact Hausdorff quotient would give a nonconstant
continuous invariant. Thus $R_z=K_z^2$, proving
{eq}`eq-dlc-op-eq-finite-exception-fibers`.

Let $L\subseteq N$ be the closed subspace consisting of classes
whose representatives are constant on every $K_z$ with $z\in S$.
{prf:ref}`lem-dlc-op-lem-fiber-quotient-norm` and
{eq}`eq-dlc-op-eq-finite-exception-fibers` give, for $f+I\in L$,

$$
 \|f+I\|_N\leq\frac M2\|\partial f\|_{C(H_k)}.
$$

Hence $T|_L$ is an isomorphic embedding and $T(L)$ is closed in $E$.
If $S$ is empty, this already proves the assertion.

Restriction to the finitely many exceptional fibres induces a
Banach-space isomorphism

$$
 N/L\ \cong\ \bigoplus_{z\in S} C(K_z,\mathbb R)/\mathbb R1.
$$

Its kernel is $L$, and surjectivity follows by extending continuous
functions from the finite disjoint union of the closed fibres;
the open mapping theorem then gives the isomorphism.
The right-hand side, with the maximum of the quotient norms,
embeds isometrically as a closed subspace of
$C(\bigcup_{z\in S}K_z^2,\mathbb R)$ by the half-gradient map on each
fibre. That union is countable compact, so $N/L$ is $c_0$-saturated.

Let $q:E\to E/T(L)$ be the open Fréchet quotient.
The space $B$ is $T(L)$-saturated. By
{prf:ref}`lem-dlc-op-lem-sigma-three-descent`,
$q(B)\in\boldsymbol\Sigma^0_3(E/T(L))$.
The induced continuous injection
$N/L\to E/T(L)$ has image $q(B)$, which is closed by
{prf:ref}`lem-dlc-op-lem-c0-small-image`. Therefore
$B=q^{-1}(q(B))$ is closed in $E$.
The exclusion of the exceptional pair follows as in
{prf:ref}`cor-dlc-op-cor-countable-units`.
:::

:::{prf:remark} Necessary geometry of a realising example, Remark 7.13 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-necessary-geometry-of-a-realizing-example

The theorem strengthens {prf:ref}`cor-dlc-op-cor-finite-height` to
arbitrary countable compact unit spaces and also covers
uncountable $X$ with countable invariant fibres. In fact its proof
only needs the finitely many exceptional fibres in
{eq}`eq-dlc-op-eq-finite-exception-fibers` to be countable.
Any groupoid realising $(1,\tfrac12+\varepsilon)$ would therefore have
an uncountable exceptional fibre, hence one containing a nonempty
perfect subset. Countability of individual orbits does not imply
countability of these fibres. The example in
[](#sec-dlc-op-sec-split-point-realization) has countable dense orbits
and a single invariant fibre equal to the whole circle, so it
falls precisely outside this obstruction.
:::

(sec-dlc-op-sec-split-point-realization)=
### A split-point realisation of the exceptional pair

We now answer (Question 3.44 of {cite}`LupiniGroupoidLength2026`) affirmatively. The
construction changes the topology of the arrow components of an
irrational rotation while retaining the usual compact topology
on the unit space.

:::{prf:theorem} Theorem 7.14 of {cite}`LupiniCartanLength2026`
:label: thm-dlc-op-thm-exceptional-pair-realization

There is a locally compact Polish principal groupoid $G$ with
unit space $\mathbb R/\mathbb Z$ and nonopen source map such that

$$
 H_b^1(G;\mathbb R)\cong\mathbb R,
 \qquad
 B^1(G;\mathbb R)\in D(\boldsymbol\Pi^0_2)(Z^1(G;\mathbb R))
                 \setminus\boldsymbol\Sigma^0_2(Z^1(G;\mathbb R)).
$$

The real coboundaries are uniformly closed in the bounded real
cocycles. Consequently

$$
 \bigl(\ell_b^1(G;\mathbb R),\ell^1(G;\mathbb R),\ell^1(G;\mathbb T)\bigr)
 =\left(1,\tfrac12+\varepsilon,\tfrac12+\varepsilon\right).
$$

In particular $G$ realises $(\rho,\tau)=(1,\tfrac12+\varepsilon)$.
:::

:::{prf:theorem} LogicArtificialis, Theorem 7.14 of {cite}`LupiniCartanLength2026`
:label: thm-la-dlc-exceptional-pair

There is a locally compact Polish principal groupoid $G$ with unit space
$\mathbb{R}/\mathbb{Z}$ and nonopen source map such that
$H^1_{\mathrm b}(G;\mathbb{R})\cong\mathbb{R}$ and the real coboundaries are the
difference of two $G_\delta$ subsets of the real cocycles but not an $F_\sigma$
subset; consequently

$$
\bigl(\ell^1_{\mathrm b}(G;\mathbb{R}),\ell^1(G;\mathbb{R}),\ell^1(G;\mathbb{T})\bigr)
=(1,\tfrac12+\varepsilon,\tfrac12+\varepsilon)
$$

(Theorem 7.14 of {cite}`LupiniCartanLength2026`). By
{prf:ref}`thm-la-gcl-open-source` such a groupoid cannot have an open source
map, so it is not the Weyl groupoid of a Cartan pair.
:::

:::{prf:proof}
The construction is {prf:ref}`thm-dlc-op-thm-exceptional-pair-realization`;
$D(\boldsymbol\Pi^0_2)$ is the class of differences of two $G_\delta$ sets and
$\boldsymbol\Sigma^0_2$ the class of $F_\sigma$ sets. By
{prf:ref}`thm-la-gcl-open-source` the pair
$(\ell^1_{\mathrm b}(G;\mathbb{R}),\ell^1(G;\mathbb{T}))=(1,\tfrac12+\varepsilon)$
does not occur when the source map is open, and the Weyl groupoid of a Cartan pair
is étale, so its source map is open.
:::

*Proof summary.* The groupoid is the orbit equivalence relation of an
irrational rotation of the circle, with the usual topology on the unit space but a
finer topology on the arrows of each length $n$, obtained by splitting them at a
finite set of points that depends on $n$; this makes the source map nonopen. Its bounded real cohomology is spanned by one cocycle, the
coboundaries are uniformly closed in the bounded cocycles, which gives
$\ell^1_{\mathrm b}=1$, and an exact computation of the Borel class of the
coboundaries in the cocycles gives the value $\tfrac12+\varepsilon$.

**The groupoid topology and cocycle coordinates** 

Put $X=\mathbb R/\mathbb Z$, choose an irrational $\alpha$, and let
$T(x)=x+\alpha$. Fix $a\in X$. For $n\in\mathbb Z$, define

$$
 J_n=
 \begin{cases}
 \{0,\ldots,n-1\},&n>0,\\
 \varnothing,&n=0,\\
 \{n,\ldots,-1\},&n<0,
 \end{cases}
 \qquad D_n=\{T^{-j}a:j\in J_n\}.
$$

Let $X_n$ be the set $X$ with the topological disjoint-union
structure

$$
 X_n=(X\setminus D_n)\sqcup D_n,
$$

where the first summand retains its usual topology and every
point of the finite second summand is isolated. In particular
$X_0=X$ and $X_1=(X\setminus\{a\})\sqcup\{a\}$.

As an abstract groupoid take the transformation groupoid of $T$,
with arrows $(n,x)$, source $x$, range $T^nx$, and operations

$$
 (m,T^nx)(n,x)=(m+n,x),\qquad
 (n,x)^{-1}=(-n,T^nx).
$$

Give it the topological disjoint-union structure
$G=\bigsqcup_{n\in\mathbb Z}(\{n\}\times X_n)$.

For a function $\psi:X\to\mathbb R$, write

$$
 S_n\psi(x)=
 \begin{cases}
 \sum_{j=0}^{n-1}\psi(T^jx),&n>0,\\
 0,&n=0,\\
 -\sum_{j=n}^{-1}\psi(T^jx),&n<0.
 \end{cases}
$$

These sums satisfy
$S_{n+m}\psi(x)=S_n\psi(x)+S_m\psi(T^nx)$ for all integers
$m,n$.

:::{prf:lemma} Lemma 7.15 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-op-lem-split-point-topology

The preceding topology makes $G$ a locally compact Polish
principal groupoid with compact open unit space $X$ and nonopen
source map. Restriction to the $1$-arrow component induces a
topological linear isomorphism

$$
 E:=Z^1(G;\mathbb R)\ \cong\ C(X_1,\mathbb R)
       \cong C(X\setminus\{a\},\mathbb R)\times\mathbb R.
$$

Its inverse sends $\psi$ to the cocycle
$c_\psi(n,x)=S_n\psi(x)$.
:::

:::{prf:proof}
Each $X_n$ is locally compact and Polish, so their countable
topological disjoint union is locally compact and Polish.
The source and range maps are continuous because each $X_n$
has a topology finer than that of $X$. The unit inclusion is
the inclusion of the compact open $0$-component.

The identities

$$
 T^nD_n=D_{-n},\qquad
 D_{n+m}\subseteq D_n\cup T^{-n}D_m
$$

follow directly from the integer intervals $J_n$.
The first makes inversion a homeomorphism between the $n$ and
$-n$ components. For multiplication, the composable component
parametrised by $x\mapsto((m,T^nx),(n,x))$ has exactly the
topology on $X$ that isolates the finite set
$D_n\cup T^{-n}D_m$: its topology is the join of those induced
by $X_n$ and by $x\mapsto T^nx$ into $X_m$.
The second displayed inclusion makes its identity map into
$X_{n+m}$ continuous. This proves continuity of multiplication,
including products with units and cancellation products.
Irrationality makes the action free, so the groupoid is principal.
The open singleton $\{(1,a)\}$ has source image $\{a\}$,
which is not open in $X$.

An algebraic real cocycle is determined by
$\psi(x)=c(1,x)$ and equals $c_\psi$. If $\psi\in C(X_1,\mathbb R)$,
each map $x\mapsto T^jx$ from $X_n$ to $X_1$ for $j\in J_n$
is continuous: the preimage of the isolated point $a$ is
$T^{-j}a\in D_n$. Thus every $S_n\psi$ is continuous on $X_n$.
Restriction is continuous for compact-open topologies.
Conversely, a compact subset of $G$ meets only finitely many
integer components; its images under the finitely many maps
$x\mapsto T^jx$ used in the sums are compact in $X_1$.
Uniform convergence of $\psi$ on those compact sets therefore
implies uniform convergence of the corresponding cocycles on
the given compact subset of $G$. This proves the asserted
topological isomorphism.
:::

Under this identification put

$$
 V=Z_b^1(G;\mathbb R)
   =\{\psi\in C(X_1,\mathbb R):
            \sup_{n\in\mathbb Z,\,x\in X}|S_n\psi(x)|<\infty\},
 \qquad
 B=\{f\circ T-f:f\in C(X,\mathbb R)\}.
$$

The norm on $V$ is
$\|c_\psi\|_\infty=\sup_{n,x}|S_n\psi(x)|$.
Let $\psi_a=\mathbf1_{\{a\}}\in C(X_1,\mathbb R)$ and
$c_a=c_{\psi_a}$. Each orbit visits $a$ at most once in any
orbit segment, so $\|c_a\|_\infty=1$.

**Removal of the puncture for bounded cocycles** 

:::{prf:lemma} Lemma 7.16 of {cite}`LupiniCartanLength2026`
:label: lem-dlc-op-lem-one-puncture-removal

Suppose $\psi:X\to\mathbb R$ is continuous on $X\setminus\{a\}$
and its two-sided sums $S_n\psi(x)$ are uniformly bounded.
Then there are $u\in C(X,\mathbb R)$ and $\lambda\in\mathbb R$ such that

$$
 \psi(x)=u(Tx)-u(x)+\lambda\mathbf1_{\{a\}}(x)
 \qquad(x\in X).
$$

The scalar $\lambda$ is unique, and $u$ is unique up to a constant.
:::

:::{prf:proof}
Choose $M$ with $|S_n\psi(x)|\leq M$ for all $n,x$, and put

$$
 h(x)=-\sup_{n\in\mathbb Z}S_n\psi(x).
$$

Then $-M\leq h\leq0$. The identity
$S_n\psi(Tx)=S_{n+1}\psi(x)-\psi(x)$ gives

$$
 h(Tx)-h(x)=\psi(x)
$$

at every point. No regularity of $h$ is asserted.
Let $u$ be its upper semicontinuous envelope,

$$
 u(x)=\limsup_{y\to x}h(y),
$$

where the limit superior is taken over neighbourhoods including
the point itself. The function $u$ is bounded and upper
semicontinuous. Because $T$ is a homeomorphism and $\psi$ is
continuous at each $x\ne a$, taking upper limits in the
coboundary identity gives

$$
 u(Tx)-u(x)=\psi(x)\qquad(x\ne a).
$$ (eq-dlc-op-eq-upper-envelope-coboundary)

Let $u_*(x)=\liminf_{y\to x}u(y)$ be the lower semicontinuous
envelope of $u$. Taking lower limits in
{eq}`eq-dlc-op-eq-upper-envelope-coboundary`, on a neighbourhood of
$x\ne a$ avoiding $a$, gives
$u_*(Tx)-u_*(x)=\psi(x)$. Consequently

$$
 d=u-u_*\geq0
$$

is upper semicontinuous and satisfies $d(Tx)=d(x)$ whenever
$x\ne a$.

A bounded upper semicontinuous function on a compact metrizable
space has a point of continuity, by Baire category. Choose such
a point $z$ for $u$; then $d(z)=0$.
For every $x\in X$ there is a dense half-orbit on which $d$
is constantly $d(x)$. If $x$ is outside the orbit of $a$, use
its forward half-orbit. If $x=T^ja$ with $j\geq1$, again use
the forward half-orbit; if $j\leq0$, use the backward half-orbit.
In the latter two cases the chosen edges never have source $a$,
so the invariance identity applies at every step. Both forward
and backward half-orbits of an irrational rotation are dense.
Taking a sequence along the chosen half-orbit converging to $z$
and using upper semicontinuity yields
$0=d(z)\geq d(x)$. Hence $d=0$ everywhere, so $u=u_*$ is
continuous. Equation {eq}`eq-dlc-op-eq-upper-envelope-coboundary`
now gives the conclusion with
$\lambda=\psi(a)-u(Ta)+u(a)$.

For uniqueness, the difference of two such decompositions is a
continuous coboundary supported at $a$. It vanishes on the dense
set $X\setminus\{a\}$, hence also at $a$. The remaining
continuous transfer function is $T$-invariant and therefore
constant by density of the orbits.
:::

:::{prf:proposition} Proposition 7.17 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-op-prop-split-bounded-cohomology

For the split-point groupoid,

$$
 V=B\oplus\mathbb R c_a.
$$

The space $B$ is uniformly closed and proper in $V$, and
$H_b^1(G;\mathbb R)$ is a one-dimensional Banach space.
:::

:::{prf:proof}
{prf:ref}`lem-dlc-op-lem-one-puncture-removal` proves the direct-sum
decomposition in generator coordinates. Fix any sequence
$x_j\in X\setminus\{a\}$ converging to $a$. For every
$\psi\in V$, the same lemma shows that $\psi|_{X\setminus\{a\}}$
extends continuously across $a$, and that the coefficient is

$$
 \lambda(\psi)=\psi(a)-\lim_j\psi(x_j).
$$

This is a linear functional on $V$ with
$|\lambda(\psi)|\leq2\|c_\psi\|_\infty$.
Its kernel is $B$ and $\lambda(\psi_a)=1$.
The space of bounded continuous cocycles is complete for the
uniform norm, so these facts prove all assertions.
:::

**The exact Borel class** 

:::{prf:proposition} Proposition 7.18 of {cite}`LupiniCartanLength2026`
:label: prop-dlc-op-prop-split-exact-borel

In the compact-open cocycle space $E$ of the split-point groupoid,

$$
 B\in D(\boldsymbol\Pi^0_2)(E)
            \setminus\boldsymbol\Sigma^0_2(E).
$$
:::

:::{prf:proof}
First, $V$ is $F_\sigma$ in $E$, since

$$
 V=\bigcup_{m\geq1}
   \bigcap_{n\in\mathbb Z,\,x\in X}
   \{\psi:|S_n\psi(x)|\leq m\}.
$$

Each inner intersection is closed: evaluation at any arrow is
continuous on $E$. For the fixed sequence $(x_j)$ above, put

$$
 H=\bigcap_{k,N\geq1}\bigcup_{j\geq N}
    \{\psi:|\psi(x_j)-\psi(a)|<1/k\}.
$$

This is $G_\delta$ in $E$. On $V$ the sequence $\psi(x_j)$
converges by {prf:ref}`lem-dlc-op-lem-one-puncture-removal`, so its
limit agrees with $\psi(a)$ exactly when $\psi\in H$.
Therefore

$$
 B=V\cap H=H\setminus(E\setminus V),
$$

a difference of two $G_\delta$ sets.

To show that $B$ is not $F_\sigma$, we construct continuous
primitives bounded uniformly by one whose coboundaries converge
to $c_a$ in $E$. For each $N\geq1$, choose a neighbourhood $U_N$
of $a$, contained in the ball of radius $1/N$ in a fixed compatible
metric, such that the sets $T^j\overline{U_N}$ for
$0\leq j\leq N$ are pairwise disjoint. This is possible because
$a,Ta,\ldots,T^Na$ are distinct. Choose
$b_N\in C(X,[0,1])$ supported in $U_N$ with $b_N(a)=1$, and set

$$
 f_N=\sum_{j=1}^N\left(1-\frac{j-1}{N}\right)b_N\circ T^{-j}.
$$

The disjoint supports give $0\leq f_N\leq1$. Direct telescoping
gives

$$
 f_N\circ T-f_N
 =b_N-\frac1N\sum_{j=1}^N b_N\circ T^{-j}.
$$ (eq-dlc-op-eq-split-tower-gradient)

At $a$ the right-hand side is one. Off $U_N$ its absolute value
is at most $1/N$, again by disjointness of the supports.
Every compact subset of $X\setminus\{a\}$ eventually misses
$U_N$, so {eq}`eq-dlc-op-eq-split-tower-gradient` converges to
$\psi_a$ in $C(X_1,\mathbb R)$. {prf:ref}`lem-dlc-op-lem-split-point-topology`
then gives $\partial f_N\to c_a$ in $E$.
Moreover $\|\partial f_N\|_\infty\leq1$ on all of $G$,
since these are differences of values of $f_N\in[0,1]$.

Suppose now that $B=\bigcup_q A_q$ with $A_q$ closed in $E$.
Their inverse images under the continuous linear map
$\partial:C(X,\mathbb R)\to E$ are closed and cover the Banach
space $C(X,\mathbb R)$. Baire category gives $q$, $f_0\in C(X,\mathbb R)$,
and $r>0$ such that

$$
 \partial\bigl(f_0+r\operatorname{Ball}^{\circ}(C(X,\mathbb R))\bigr)
 \subseteq A_q.
$$

Fix $0<t<r$. Since $\|f_N\|_\infty\leq1$, all
$\partial f_0+t\partial f_N$ belong to $A_q$.
Closedness and compact-open convergence imply
$\partial f_0+t c_a\in A_q\subseteq B$, and hence $c_a\in B$.
This is impossible: its generator $\psi_a$ is discontinuous in
the original topology of $X$, whereas $f\circ T-f$ is continuous
on $X$ for every continuous primitive $f$.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-dlc-op-thm-exceptional-pair-realization`.* {prf:ref}`lem-dlc-op-lem-split-point-topology` verifies every topological
groupoid hypothesis. {prf:ref}`prop-dlc-op-prop-split-bounded-cohomology`
gives proper uniform closedness and one-dimensional bounded
cohomology. In the normalisation of Definition 3.2 of {cite}`LupiniGroupoidLength2026`,
proper uniform closedness gives $\ell_b^1(G;\mathbb R)=1$.
The exact Borel class in {prf:ref}`prop-dlc-op-prop-split-exact-borel`
also holds in the closed subspace $\overline B^{\,E}$:
membership restricts to this subspace, while relative $F_\sigma$
membership there would imply $F_\sigma$ membership in $E$.
Thus the ordinary real length is exactly $\tfrac12+\varepsilon$.
The unconditional real–circle
comparison (Theorem 4.1 of {cite}`LupiniGroupoidLength2026`) gives the same ordinary
circle length. This comparison does not assume an answer to
the realisation question, so the proof has no circular dependency.
:::

:::{prf:remark} Compatibility with the preceding obstructions, Remark 7.19 of {cite}`LupiniCartanLength2026`
:label: rem-dlc-compatibility-with-the-preceding-obstructions

Every continuous invariant function for this groupoid is constant,
since the orbits are the dense irrational-rotation orbits. Thus
the invariant quotient has a single fibre, the uncountable circle.
The topology does not arise by placing one common finer topology
on all nonunit components: the finite split set $D_n$ depends on
$n$. The unit space stays compact, but the source map is nonopen.
Accordingly the realisation violates neither the countable-fibre
exclusion above nor the open-source exclusion in Theorem 3.42 of {cite}`LupiniGroupoidLength2026`.
:::
