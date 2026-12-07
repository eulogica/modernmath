(sec-derivation-automorphism-length)=
# Derivation length and automorphism length

Whether every derivation of a C*-algebra is inner, and whether the inner
derivations and the inner automorphisms form closed sets, are the classical
questions of [](#sec-derivations-automorphisms). LogicArtificialis
grades the answers by two countable (possibly fractional) ordinals, the
derivation length and the automorphism length of a separable unital
C*-algebra. They are the phantom lengths, in the sense of the theory of groups
with a Polish cover, of the quotients of the derivations by the inner
derivations and of the automorphisms by the inner automorphisms, so that
length $0$ means that every derivation, respectively automorphism, is inner,
and length at most $1$ means that the inner ones form a closed set. The results
of this section, from a preprint of LogicArtificialis posted on Zenodo
{cite}`LupiniDerivationLength2026`, show that the two lengths agree except in
one case, that neither is a nonzero limit ordinal, and that the low values
are characterised by the classical conditions. They rest on a dichotomy: an
outer derivation always produces the complexity of tail equivalence of
countably many binary sequences. The preprint has not been refereed; its
proofs are reproduced in [](#sec-proofs-derivation-automorphism-length).

:::{prf:definition} Phantom length
:label: def-la-phantom-length

Let $G$ be a Polish group and $N$ a Polish subgroup of $G$. The quotient
$G/N$ is a *homogeneous space with a Polish cover*. For every
$\alpha<\omega_1$ there is a least Polish subgroup $G_\alpha$ of $G$
containing $N$ whose Borel class in $G$ is at most $\alpha$
(Subsection 2.3 of {cite}`LupiniDerivationLength2026`). The *phantom length*
$\ell_{\mathrm{Ph}}(G/N)\in\omega_1^{\mathrm{Ph}}$ is the least index
satisfying the following bounds, where $\alpha<\omega_1$ and the Borel classes
of $N$ in $G_\alpha$ refer to the Polish topology of $G_\alpha$
(Definition 2.2 of {cite}`LupiniDerivationLength2026`):

1. $\ell_{\mathrm{Ph}}(G/N)\leq\alpha$ if and only if $G_\alpha=N$;
2. $\ell_{\mathrm{Ph}}(G/N)\leq\alpha+\tfrac12$ if and only if $N$ is an
   $F_\sigma$ subset of $G_\alpha$;
3. $\ell_{\mathrm{Ph}}(G/N)\leq\alpha+\tfrac12+\varepsilon$ if and only if
   $N$ is the difference of two $G_\delta$ subsets of $G_\alpha$;
4. for a successor ordinal $\alpha$,
   $\ell_{\mathrm{Ph}}(G/N)\leq\alpha+\tfrac12-\varepsilon$ if and only if
   the Borel class of $N$ in $G$ is at most $\alpha+\tfrac12-\varepsilon$.

A *Banach space with a Polish cover* is a quotient $V/L$ of a separable
Banach space $V$ by a linear subspace $L$ that is a separable Banach space for
a possibly finer topology making the inclusion continuous; it is
*phantom* if $L$ is dense in $V$
(Subsection 2.4 of {cite}`LupiniDerivationLength2026`).
:::

:::{prf:definition} Dynamical length
:label: def-la-dynamical-length

Let $A$ be a separable unital C*-algebra. Write $\operatorname{aut}(A)$ for the
real Banach space of bounded $*$-derivations of $A$ with the operator norm and
$\operatorname{inn}(A)$ for its subspace of inner $*$-derivations, which carries
the Banach space topology transported from $A_{\mathrm{sa}}/Z(A)_{\mathrm{sa}}$
by $a\mapsto\operatorname{ad}(ia)$. Write $\operatorname{Aut}(A)$ for the
automorphism group of $A$ with the topology of pointwise norm convergence,
$\operatorname{Inn}(A)=\{\operatorname{Ad}(u):u\in U(A)\}$, where
$\operatorname{Ad}(u)(b)=ubu^*$, with the Polish group topology of
$U(A)/U(Z(A))$, and $\operatorname{Out}(A)=\operatorname{Aut}(A)/\operatorname{Inn}(A)$.
The *residual* of $A$ is the Banach space with a Polish cover

$$
\mathcal R(A)=\overline{\operatorname{inn}(A)}/\operatorname{inn}(A),
$$

where the closure is in the operator norm, and its *automorphism residual*
is $\mathcal R_{\mathbb T}(A)=\overline{\operatorname{Inn}(A)}/\operatorname{Inn}(A)$,
where the closure is in the uniform metric $\|\alpha-\beta\|$
(Sections 2 and 5 of {cite}`LupiniPrimitive2026`). The *derivation length*
$\ell_{\operatorname{aut}}(A)\in\omega_1^{\mathrm{Ph}}$ is $0$ if every
$*$-derivation of $A$ is inner and $1+\ell_{\mathrm{Ph}}(\mathcal R(A))$
otherwise, and the *automorphism length*
$\ell_{\operatorname{Aut}}(A)\in\omega_1^{\mathrm{Ph}}$ is the phantom length
of $\operatorname{Out}(A)$ (Lemma 6.2, Definitions 6.3
and 7.1 of {cite}`LupiniDerivationLength2026`). The *dynamical length* of $A$ is the
pair

$$
\ell(A)=(\ell_{\operatorname{aut}}(A),\ell_{\operatorname{Aut}}(A))
$$

(Definition 1.1 of {cite}`LupiniPrimitive2026`).
:::

:::{prf:theorem} LogicArtificialis {cite}`LupiniDerivationLength2026`
:label: thm-la-der-dichotomy

Let $A$ be a separable C*-algebra. Call two $*$-derivations of $A$
*multiplier equivalent* if their difference is inner in $M(A)$, and two
automorphisms *unitarily equivalent* if they differ by an inner
automorphism. Let $E$ be either multiplier equivalence of contractive
$*$-derivations of $A$, or unitary equivalence of derivable automorphisms of
$A$. Then either $E$ has a single class, or the relation
$E_0^{\mathbb N}$ on $(2^{\mathbb N})^{\mathbb N}$, the product of countably
many copies of $E_0$, is Borel reducible to $E$
(Theorems 8.2 and 8.18 of {cite}`LupiniDerivationLength2026`). For derivable
automorphisms, a reduction is a Borel map into $\operatorname{Aut}(A)$, with
the topology of pointwise convergence, whose values are derivable
(Section 8.1 of {cite}`LupiniDerivationLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-dal-main`, proved through
{prf:ref}`thm-dal-main-long`.
:::

*Proof summary.* If every derivation is inner in $M(A)$, both relations
have one class. Otherwise the preprint shows that $A$ has a property it calls
APE, a variant of a property introduced earlier by the same author for
automorphisms. When $\operatorname{Prim}(A)$ is not $T_1$, or when a quotient
of $A$ with primitive ideal space homeomorphic to $\omega+1$ has an outer
derivation, this is direct. Otherwise Elliott's characterisation of the
separable C*-algebras whose derivations are all given by multipliers
(Theorem 16 of {cite}`Elliott1977`) leaves the case of a non-Hausdorff
$T_1$ primitive ideal space, where the density of separated points and a
compactness argument (Lemma 12 of {cite}`Elliott1977`) give a properly convergent
sequence of separated points with at least two limits; the quotient at these
limits either has nontrivial centre or fails to have continuous trace
(Lemma 3.1 and Theorems 2.4 and 3.9 of {cite}`AkemannPedersen1979`). Property APE
makes the two relations non-orthogonal in the sense of $c_0(\mathbb R)$, and a
dichotomy theorem of Shani for $E_0^{\mathbb N}$ then gives the reduction. The
proof is in [](#sec-proofs-derivation-automorphism-length).

:::{prf:theorem} LogicArtificialis {cite}`LupiniDerivationLength2026`
:label: thm-la-der-continuous-trace

For a separable unital C*-algebra $A$ the following are equivalent
(Theorem 8.3 of {cite}`LupiniDerivationLength2026`):

1. $A$ has continuous trace;
2. $\ell_{\operatorname{Aut}}(A)=0$, that is, $\operatorname{Inn}(A)$ is
   closed in $\operatorname{Aut}(A)$;
3. unitary equivalence of automorphisms of $A$ is classifiable by countable
   structures;
4. $E_0$ is not Borel reducible to unitary equivalence of automorphisms of
   $A$.

:::

:::{prf:proof}
This is {prf:ref}`thm-dal-outer-unital`, with the references given before
its statement.
:::

*Proof summary.* By a theorem of Raeburn and Rosenberg, the inner
automorphisms of a separable continuous-trace C*-algebra with compact
spectrum form a closed subgroup of the automorphism group
(Theorem 0.8 of {cite}`RaeburnRosenberg1988`). The preprint combines this with an
earlier dichotomy of the same author for unitary equivalence of automorphisms
and with the analysis of equivalence relations classifiable by countable
structures; the references are given in
[](#sec-proofs-derivation-automorphism-length).

:::{prf:theorem} LogicArtificialis {cite}`LupiniDerivationLength2026`
:label: thm-la-der-unital

Let $A$ be a separable unital C*-algebra. The following are equivalent
(Theorem 8.4 of {cite}`LupiniDerivationLength2026`):

1. every derivation of $A$ is inner, that is, $\ell_{\operatorname{aut}}(A)=0$;
2. $\ell_{\operatorname{Aut}}(A)\leq\tfrac12$, that is,
   $\operatorname{Inn}(A)$ is $\boldsymbol\Sigma^0_2$ in $\operatorname{Aut}(A)$;
3. $\operatorname{Inn}(A)$ is $\boldsymbol\Sigma^0_3$ in $\operatorname{Aut}(A)$;
4. $E_0^{\mathbb N}$ is not Borel reducible to the coset relation of
   $\operatorname{Inn}(A)$ in $\operatorname{Aut}(A)$.

The following are also equivalent:

- (a) $\ell_{\operatorname{aut}}(A)\leq1$, that is,
  $\operatorname{inn}(A)$ is norm closed in $\operatorname{aut}(A)$;
- (b) $\operatorname{Inn}(A)$ is closed in the uniform topology of
  $\operatorname{Aut}(A)$;
- (c) $\ell_{\operatorname{Aut}}(A)\leq1$, that is,
  $\operatorname{Inn}(A)$ is $\boldsymbol\Pi^0_3$ in $\operatorname{Aut}(A)$.

:::

:::{prf:proof}
This is {prf:ref}`thm-dal-main-unital`.
:::

*Proof summary.* If every derivation is inner, then every automorphism
within distance $2$ of the identity is derivable
({prf:ref}`thm-kadison-ringrose-log`), hence inner, so an automorphism is
inner exactly when it is within distance $1$ of some $\operatorname{Ad}(u_n)$
for a dense sequence $(u_n)$ of unitaries, a $\boldsymbol\Sigma^0_2$
condition. A $\boldsymbol\Sigma^0_3$ equivalence relation does not reduce
$E_0^{\mathbb N}$, while an outer derivation reduces $E_0^{\mathbb N}$ to the
coset relation by {prf:ref}`thm-la-der-dichotomy`. The
equivalence of (a) and (b) is the theorem of Kadison, Lance and Ringrose
({prf:ref}`thm-klr-closed`), and that of (b) and (c) is a computation with
the first phantom subgroup of $\operatorname{Out}(A)$. The proof is in
[](#sec-proofs-derivation-automorphism-length).

:::{prf:corollary} LogicArtificialis {cite}`LupiniDerivationLength2026`
:label: cor-la-der-excluded-values

The automorphism length of a separable unital C*-algebra $A$ is neither
$\tfrac12+\varepsilon$ nor $\tfrac32-\varepsilon$, and
$\ell_{\operatorname{Aut}}(A)\leq1$ implies
$\ell_{\operatorname{aut}}(A)\leq\ell_{\operatorname{Aut}}(A)$
(Corollary 8.5 of {cite}`LupiniDerivationLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`cor-dal-automorphism-length`.
:::

*Proof summary.* Below $\tfrac32$ the automorphism length is the Borel
class of $\operatorname{Inn}(A)$ in $\operatorname{Aut}(A)$. The value
$\tfrac32-\varepsilon$ would make $\operatorname{Inn}(A)$ a
$\boldsymbol\Sigma^0_3$ set, and the value $\tfrac12+\varepsilon$ a
$D(\boldsymbol\Pi^0_2)$ set, hence again $\boldsymbol\Sigma^0_3$; by
{prf:ref}`thm-la-der-unital` both force every derivation to be inner and
the length to be at most $\tfrac12$. The amended classification of the
complexity classes of Polishable subgroups lists the classes that remain. The
proof is in
[](#sec-proofs-derivation-automorphism-length).

:::{prf:proposition} LogicArtificialis {cite}`LupiniDerivationLength2026`
:label: prop-la-der-stagewise

Let $A$ be a separable unital C*-algebra and, for every countable ordinal
$\beta$, let $X_\beta$ and $Y_\beta$ be the phantom subgroups of index
$1+\beta$ of the derivations and of the automorphisms of $A$, so that
$X_0$ and $Y_0$ are the closures of $\operatorname{inn}(A)$ and
$\operatorname{Inn}(A)$. Then

$$
\ell_{\mathrm{Ph}}(X_\beta/\operatorname{inn}(A))
=\ell_{\mathrm{Ph}}(Y_\beta/\operatorname{Inn}(A)),
$$

and for $1\leq\eta<\omega_1$ the subgroup $\operatorname{inn}(A)$ belongs to
$\boldsymbol\Sigma^0_\eta$, $\boldsymbol\Pi^0_\eta$,
$\boldsymbol\Pi^0_\eta\cup\boldsymbol\Sigma^0_\eta$ or
$D(\boldsymbol\Pi^0_\eta)$ in $X_\beta$ if and only if $\operatorname{Inn}(A)$
belongs to the same class in $Y_\beta$
(Proposition 9.28 of {cite}`LupiniDerivationLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`prop-dal-from-automorphisms-to-derivations`.
:::

*Proof summary.* The exponential map from derivations to automorphisms
is a morphism of groups with a TSI Polish cover, and a local comparison
theorem for such groups, with stagewise reflection and estimates on closed
exponential charts, shows that the two phantom lengths can differ only by one
step at each stage. The first phantom covers are then presented by scalar
functions on the primitive ideal space, and their metrics are realised as real
and circle-valued coboundary norms on one compact zero-dimensional space.
Exponentiation turns the circle-valued denominator into an integral saturation
of the real one, and a periodic Lipschitz calculus with a uniform estimate of
integral separation shows that this saturation does not delay termination at a
successor Solecki rank. Hence the first-phantom ranks agree, and the bounds
force equality at every stage. The proof is in
[](#sec-proofs-derivation-automorphism-length).

:::{prf:theorem} LogicArtificialis {cite}`LupiniDerivationLength2026`
:label: thm-la-der-equality

Let $A$ be a separable unital C*-algebra. If $\ell_{\operatorname{aut}}(A)>0$,
then $\ell_{\operatorname{Aut}}(A)=\ell_{\operatorname{aut}}(A)$; if
$\ell_{\operatorname{aut}}(A)=0$, then
$\ell_{\operatorname{Aut}}(A)\in\{0,\tfrac12\}$. Thus $(0,\tfrac12)$ is the only
possible unequal pair of lengths, and neither length is a nonzero limit
ordinal (Theorem 9.29 of {cite}`LupiniDerivationLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-dal-equality`.
:::

*Proof summary.* The case of length zero is
{prf:ref}`thm-la-der-unital`. A positive derivation length is one plus the
phantom length of the first phantom stage of the derivations, the automorphism
length is then at least one and equal to one plus the corresponding length on
the automorphism side, and these agree by
{prf:ref}`prop-la-der-stagewise`. Nonzero limit values are excluded on
the derivation side by the classification of Banach spaces with a Polish cover,
and transfer through the equality. The proof is in
[](#sec-proofs-derivation-automorphism-length).

:::{prf:corollary} LogicArtificialis {cite}`LupiniDerivationLength2026`
:label: cor-la-der-thresholds

For a separable unital C*-algebra $A$ and every countable ordinal $\alpha$,
$\ell_{\operatorname{aut}}(A)\leq\alpha+\tfrac12$ if and only if
$\ell_{\operatorname{Aut}}(A)\leq\alpha+\tfrac12$, and
$\ell_{\operatorname{aut}}(A)\in[\alpha,\alpha+1)$ if and only if
$\ell_{\operatorname{Aut}}(A)\in[\alpha,\alpha+1)$
(Corollary 9.32 of {cite}`LupiniDerivationLength2026`).
:::

:::{prf:proof}
This is {prf:ref}`cor-dal-length-thresholds`.
:::

*Proof summary.* The lengths agree when the derivation length is
positive, and the only unequal pair, $(0,\tfrac12)$, satisfies the same bounds
and lies in $[0,1)$. The proof is in
[](#sec-proofs-derivation-automorphism-length).
