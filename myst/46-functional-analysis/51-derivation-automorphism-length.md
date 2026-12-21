---
description: "The derivation length and the automorphism length of a separable unital C*-algebra grade whether its derivations and automorphisms are inner, and whether the inner ones form closed sets."
---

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
countably many binary sequences. The consequence for unital algebras of type I
({prf:ref}`cor-dal-type-i-zero`) is from a second preprint of
LogicArtificialis posted on Zenodo, on scattered C*-algebras
{cite}`LupiniScattered2026`, and the comparisons of
[](#sec-dal-closed-open-subgroups) are from a third, on normaliser correction
{cite}`LupiniNormalizer2026`. The preprints have not been refereed; their results
are proved below by their arguments.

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

Definition 1.1 of {cite}`LupiniPrimitive2026`.
:::

(sec-dal-phantom)=
## Phantom spaces

In this section we recall some notions from the theory of *homogeneous
spaces with a Polish cover* and *Borel complexity theory*; see also
{cite}`BergfalkLupiniPanagiotopoulos2024a,BergfalkLupiniPanagiotopoulos2024b,Lupini2024Heart,CasarosaCodenottiLupini2026,LupiniJEMS2026`
.

(sec-dal-ordinal-notation)=
### Ordinal notation

We use $\mathbb{N}=\{0,1,2,\ldots\}$ for sequence indices.
For a normed space $E$, $\mathrm{Ball}(E)$ denotes its closed unit ball,
whereas $\mathrm{Ball}_r(E)=\{x:\|x\|<r\}$ denotes an open ball. Thus the
subscripted symbol always denotes an *open* ball, and in particular
$\mathrm{Ball}_1(E)\neq \mathrm{Ball}(E)$. The analogous subscripted notation
for invariant group metrics is specified in [](#sec-dal-tsi).
When the subscripted notation is applied to $\mathrm{inn}(A)$ in [](#sec-dal-automorphism) and [](#sec-dal-comparison), the radius always
refers to the *intrinsic* quotient norm of $\mathrm{inn}(A)$ recalled in
[](#sec-dal-comparison), whereas for $\mathrm{Ph}^{1}\mathrm{aut}(A)$
it refers to the operator norm.

In this section we introduce some notation about ordinals and
“fractional ordinals” . We let $\omega$
be the first *infinite* ordinal, and $\omega _{1}$ be the first
*uncountable *ordinal. We let $\omega _{1}[1/2]$ be the set that contains,
for every countable ordinal $\alpha$, both $\alpha$ and $\alpha +1/2$
subject to the relations

$$
\alpha <\alpha +\frac{1}{2}<\alpha +1
$$

and

$$
\beta +(\alpha +\frac{1}{2})=\left( \beta +\alpha \right) +\frac{1}{2}\text{.
}
$$

We also let $\omega _{1}^{\mathrm{Ph}}$ be the set that contains $\omega
_{1}[1/2]$ and, for every $\sigma <\omega _{1}$ successor and $\lambda
<\omega _{1}$ zero or limit, the elements $\lambda +1/2+\varepsilon$, $\sigma +1/2+\varepsilon$, and $\sigma +1/2-\varepsilon$ subject to the
relations

$$
\lambda <\lambda +1/2<\lambda +1/2+\varepsilon <\lambda +1
$$

and

$$
\sigma <\sigma +\frac{1}{2}-\varepsilon <\sigma +\frac{1}{2}<\sigma +\frac{1
}{2}+\varepsilon <\sigma +1\text{.}
$$

For $\beta<\omega_1$, extend addition to the fractional symbols by
$\beta+(\alpha+1/2\pm\varepsilon)=(\beta+\alpha)+1/2\pm\varepsilon$
whenever the symbols involved are defined. These are formal arithmetic
conventions, not assertions about the effect of taking phantom subgroups.

For every countable ordinal $\alpha$, we use the abbreviation

$$
\alpha+3/2-\varepsilon:=(\alpha+1)+1/2-\varepsilon.
$$

The symbol $\varepsilon$ is used here, and only here, as a *formal*
symbol: it never occurs on its own, but only as part of one of the composite
expressions $\alpha +1/2\pm \varepsilon$ just introduced. Elsewhere in the
paper $\varepsilon$ denotes a positive real number. A similar warning applies to $\eta$: in
complexity-theoretic contexts it denotes a countable ordinal, an index of the
Borel hierarchy, whereas in the analytic estimates of [](#sec-dal-banach-lie), [](#sec-dal-automorphism) and [](#sec-dal-comparison)
it denotes a positive real number.

Define also $\omega _{1}^{\boldsymbol{\Delta }}$ to be the subset of $\omega
_{1}^{\mathrm{Ph}}$ containing all elements apart from $\sigma
+1/2+\varepsilon$ where $\sigma$ is a successor ordinal.

(sec-dal-complexity-classes)=
### Complexity classes

Recall that a *Polish space* is a second countable topological space
that admits a compatible complete metric. A *Polish group* is a
topological group whose topology is Polish. A *pointclass*, also called
a *complexity class*, $\Gamma$ is an assignment $X\mapsto \Gamma
\left( X\right)$ of a collection
$\Gamma \left( X\right)$ of Borel subsets of $X$ to each Polish space $X$,
in such a way that a continuous function $f:X\rightarrow Y$ induces a
function $\Gamma \left( Y\right) \rightarrow \Gamma \left( X\right)$ by
taking preimages. We will consider the complexity classes $\boldsymbol{\Pi }
_{\alpha }^{0}$ and $\boldsymbol{\Sigma }_{\alpha }^{0}$ for $\alpha <\omega
_{1}$ as defined in Section 11.B of {cite}`Kechris1995`; see also {cite}`Gao2009`. For $\alpha <\omega _{1}$ we will also consider the
complexity class $D(\boldsymbol{\Pi }_{\alpha }^{0})$ comprising the sets
that can be written as the intersection of an element of $\boldsymbol{\Pi }
_{\alpha }^{0}$ and an element of $\boldsymbol{\Sigma }_{\alpha }^{0}$.

The *dual class* $\check{\Gamma}$ of a complexity class $\Gamma$
contains the *complements* of the elements of $\Gamma$. A complexity
class is not *self-dual* if it is different from its dual class. In
this case, for a Polish space $X$ and a Borel subset $A$, one says that $\Gamma$ is the complexity class of $A$ if $A\in \Gamma \left( X\right)$
and $A\notin \check{\Gamma}\left( X\right)$.

We assign a complexity class $\Gamma _\alpha$ to each
$\alpha\in\omega_1^{\mathrm{Ph}}$ as follows: For $\lambda <\omega _{1}$ that is either zero or a limit ordinal, $n<\omega$,
and $i\in \left\{ 0,1/2-\varepsilon ,1/2,1/2+\varepsilon \right\}$, define:

$$
\Gamma _{\lambda +n+i}:=\left\{
\begin{array}{ll}
\boldsymbol{\Pi }_{1+\lambda }^{0} & \text{for }n=0\text{ and }i=0\text{;}
\\
\boldsymbol{\Sigma }_{1+\lambda +1}^{0} & \text{for }n=0\text{ and }i=1/2
\text{;} \\
D(\boldsymbol{\Pi }_{1+\lambda +1}^{0}) & \text{for }n=0\text{ and }
i=1/2+\varepsilon \text{;} \\
\boldsymbol{\Pi }_{1+\lambda +n+1}^{0}\cup \boldsymbol{\Sigma }
_{1+\lambda+n+1}^{0} & \text{for }n\geq 1\text{ and }
i=1/2-\varepsilon \text{;} \\
D(\boldsymbol{\Pi }_{1+\lambda +n+1}^{0}) & \text{for }n\geq 1\text{ and }
i\in \{1/2,1/2+\varepsilon \}\text{;} \\
\boldsymbol{\Pi }_{1+\lambda +n+1}^{0} & \text{for }n\geq 1\text{ and }i=0
\text{;}
\end{array}
\right.
$$

For a Borel subset $A$ of a Polish space $X$, we define the *Borel
class *of $A$ in $X$ to be the least $\alpha \in \omega _{1}^{\mathrm{Ph}}$
such that $A\in \Gamma _{\alpha }\left( X\right)$. Notice that for every
successor ordinal $\sigma$, the classes $\Gamma _{\sigma +1/2}$ and $\Gamma
_{\sigma +1/2+\varepsilon }$ are equal. Thus, by definition the Borel class
of $A$ in $X$ must be in $\omega _{1}^{\boldsymbol{\Delta }}$.

At a successor lower fractional index $\sigma+1/2-\varepsilon$ the assigned
class is the union of the multiplicative class already assigned at $\sigma$
and the additive class $\boldsymbol{\Sigma}^0_{1+\sigma+1}$, so the sets
newly available there are the additive ones. With this convention the family
$(\Gamma_\alpha)_\alpha$ is increasing, and $\alpha$ may be used as an upper
bound directly: $A$ has Borel class at most $\alpha$ precisely when
$A\in\Gamma_\alpha(X)$. An exact Borel class $\sigma+1/2-\varepsilon$ still
means membership in $\boldsymbol{\Sigma}^0_{1+\sigma+1}$ and failure of
membership in $\boldsymbol{\Pi}^0_{1+\sigma+1}$. Unlike the other assigned
classes, $\Gamma_{\sigma+1/2-\varepsilon}$ is self-dual; accordingly the
convention above for the complexity class of a set applies only to the
non-self-dual classes, while the Borel class is always the least-index
notion just defined.

The following lemma is established in Amended Theorem 3.3 and Corollary 1 of {cite}`LupiniErratum2026`
for each $\Gamma \in \{\boldsymbol{\Sigma }_{\eta }^{0},\boldsymbol{\Pi }_{\eta
}^{0},D(\boldsymbol{\Pi }_{\eta }^{0})\}$, and hence also for the union
$\boldsymbol{\Pi }_{\eta }^{0}\cup \boldsymbol{\Sigma }_{\eta }^{0}$ assigned
at a lower fractional index, since membership in a union of two pointclasses
is membership in one of them. Applying it separately to the
assigned pointclasses $\Gamma_\beta$ gives the following threshold form.

:::{prf:lemma} Amended Theorem 3.3 and Corollary 1 of {cite}`LupiniErratum2026`
:label: lem-dal-complexity-class

Suppose that $G$ is a Polish group, and $H$ is
a Polish subgroup of $G$. If $U\subseteq G$ is a nonempty open subset,
define $E_{H}^{U}$ to be the restriction to $U$ of the coset relation $E_{H}^{G}$ of $H$ in $G$. Then for every $\alpha \in \omega _{1}^{\mathrm{Ph}
}$, the following assertions are equivalent:

1. there is some $\beta\leq\alpha$ such that $E_{H}^{U}$ is potentially
   $\Gamma_\beta$;
2. $\ell _{\boldsymbol{\Delta }}\left( G/H\right) \leq \alpha$.
:::

(sec-dal-homogeneous-spaces-with-a-polish-cover)=
### Homogeneous spaces with a Polish cover

Let $G$ be a Polish group. We call a subgroup $N$ of $G$ a *Polish
subgroup* if it is a Polish group with respect to a (necessarily unique)
Polish group topology that makes the inclusion $N\rightarrow G$ continuous.
This is the notion traditionally called a *Polishable subgroup* in the
literature, and we retain the traditional name only when referring to results
quoted from the literature; in particular, the topology on $N$ need not be the subspace
topology inherited from $G$. A *homogeneous space with a Polish cover*
is a pointed space of the form $G/N$ where $G$ is a Polish group and $N$ is
a Polish subgroup of $G$, with distinguished point $\ast$ corresponding to
the trivial $N$-coset. A *homogeneous subspace* with a Polish cover of
$G/N$ is a subspace of the form $H/N$ where $H$ is a Polish subgroup of $G$
containing $N$. In particular, $\left\{ \ast \right\} =N/N$ is a
homogeneous subspace with a Polish cover. We define the Borel class of $H/N$
in $G/N$ to be the Borel class of $H$ in $G$. It is proved in Theorem 5.4 of {cite}`LupiniJEMS2026` building on {cite}`FarahSolecki2006,Solecki1999` that for every $\alpha \in \omega
_{1}$ there exists a *least* homogeneous subspace with a Polish cover $\mathrm{Ph}^{\alpha }\left( G/N\right) =G_{\alpha }/N$ of $G/N$ of Borel
class at most $\alpha$.

We define the *Borel length* $\ell _{\boldsymbol{\Delta }}\left(
G/N\right) \in \omega _{1}^{\boldsymbol{\Delta }}$ of $G/N$ to be the Borel
class of $\left\{ \ast \right\}$ in $G/N$ or, equivalently, the Borel class
of $N$ in $G$. One defines the *phantom length* $\ell _{\mathrm{Ph}
}\left( G/N\right) \in \omega _{1}^{\mathrm{Ph}}$ of $G/N$ as follows:

:::{prf:definition} Definition 2.2 of {cite}`LupiniDerivationLength2026`
:label: def-dal-phantom-length

Let $G/N$ be a homogeneous space with a Polish cover. Set $\mathrm{Ph}
^{\alpha }\left( G/N\right) :=G_{\alpha }/N$. For $\alpha <\omega _{1}$ define the first three conditions below;
the fourth condition is imposed only when $\alpha$ is a successor ordinal:

- $\ell _{\mathrm{Ph}}\left( G/N\right) \leq \alpha \Leftrightarrow
  \mathrm{Ph}^{\alpha }\left( G/N\right) =\left\{ \ast \right\}$;
- $\ell _{\mathrm{Ph}}\left( G/N\right) \leq \alpha +1/2\Leftrightarrow
  \left\{ \ast \right\} \in \boldsymbol{\Sigma }_{2}^{0}(\mathrm{Ph}^{\alpha
  }\left( G/N\right) )$;
- $\ell _{\mathrm{Ph}}\left( G/N\right) \leq \alpha +1/2+\varepsilon
  \Leftrightarrow \left\{ \ast \right\} \in D(\boldsymbol{\Pi }_{2}^{0})(
  \mathrm{Ph}^{\alpha }\left( G/N\right) )$;
- $\ell _{\mathrm{Ph}}\left( G/N\right) \leq \alpha +1/2-\varepsilon
  \Leftrightarrow \ell _{\boldsymbol{\Delta }}\left( G/N\right) \leq \alpha
  +1/2-\varepsilon$.
:::

The *Solecki rank* of $G/N$ is

$$
\mathrm{rk}_{\mathrm{S}}(G/N)
=\min\{\alpha<\omega_1:\mathrm{Ph}^\alpha(G/N)=\{\ast\}\}.
$$

It is the least ordinal greater than or equal to the phantom length.
If $r$ is this rank, canonical iteration shows that the rank of
$\mathrm{Ph}^\beta(G/N)$ is
$\min\{\eta<\omega_1:\beta+\eta\geq r\}$: further iteration through
$\eta$ stages gives stage $\beta+\eta$, and termination persists.

If $N$ is open in $G$, then it is also closed, and both the phantom length
and the Borel length of $G/N$ are zero. If $N$ is not open, it follows from
Amended Theorem 6.1 of {cite}`LupiniErratum2026` that the phantom
length of $G/N$ completely determines the Borel length of $\left\{ \ast
\right\}$ in $G/N$. Thus, in all cases:

:::{prf:theorem} Amended Theorem 6.1 of {cite}`LupiniErratum2026`
:label: thm-dal-lupini-complexity

Let $G/N$ be a homogeneous space with a
Polish cover. Then

$$
\ell _{\boldsymbol{\Delta }}\left( G/N\right) \leq \ell _{\mathrm{Ph}}\left(
G/N\right) \text{.}
$$

Furthermore, either equality holds or

$$
\left( \ell _{\boldsymbol{\Delta }}\left( G/N\right) ,\ell _{\mathrm{Ph}
}\left( G/N\right) \right) =\left( \sigma +1/2,\sigma +1/2+\varepsilon
\right)
$$

for some successor ordinal $\sigma$, which happens precisely when

$$
N\in D(\boldsymbol{\Pi}^0_2)(G_\sigma)
       \setminus\boldsymbol{\Sigma}^0_2(G_\sigma).
$$

In particular, the phantom length determines the Borel length. The converse
fails: the Borel class of $N$ in $G$, namely
$\Gamma _{\sigma +1/2}=D(\boldsymbol{\Pi }
_{1+\sigma +1}^{0})$ at a successor index $\sigma$ does not determine whether
the terminal *relative* class of $N$ in $G_{\sigma }$ is
$\boldsymbol{\Sigma}^0_2$ or
$D(\boldsymbol{\Pi}^0_2)\setminus\boldsymbol{\Sigma}^0_2$, and hence does
not determine the phantom length.
:::

One defines a group with a Polish cover to be a homogeneous space with a
Polish cover $G/N$ where $N$ is furthermore normal in $G$. In this case, a
subgroup with a Polish cover is a homogeneous subspace with a Polish cover $H/N$ with $H$ a Polish subgroup of $G$ containing $N$; it is normal
when $H$ is normal in $G$. When $G/N$ is a group with a Polish
cover, $\mathrm{Ph}^{\alpha }\left( G/N\right)$ is a subgroup with a Polish
cover for every $\alpha <\omega _{1}$.

(sec-dal-classes-of-polish-groups)=
### Classes of Polish groups

Let $G$ be a Polish group. Then $G$ admits a compatible left-invariant
metric (Theorem 2.1.1 of {cite}`Gao2009`), and a compatible complete
metric; see also Corollary 2.2.2 of {cite}`Gao2009`. However, $G$
may not admit a compatible metric that is both complete and left-invariant.
Recall that a Polish group $G$ is:

- non-Archimedean if every identity neighbourhood of $G$ contains an open subgroup (p. 344 of {cite}`GaoXuan2014`);
- CLI if it admits a compatible complete left-invariant metric (
  Definition 2.2.5 of {cite}`Gao2009`);
- TSI if it admits a compatible two-sided invariant metric (p. 344 of {cite}`GaoXuan2014`).

For example, the Polish group $S_{\infty }$ of permutations of $\mathbb{N}$
endowed with the topology of pointwise convergence, where $\mathbb{N}$ has
the discrete topology, is not CLI

. Since a compatible two-sided invariant metric on a Polish group is
necessarily complete (Corollary 1.2.2 of {cite}`BeckerKechris1996`), every
*abelian* Polish group is TSI, and every TSI Polish group is CLI

. A Polish group is TSI if and only if it is SIN (Section 1.9 of {cite}`Rosendal2013`)
, i.e., it admits a basis of *conjugation-invariant* neighbourhoods of the identity (1.5 of {cite}`Klee1952`). A Polish group is both TSI and
non-Archimedean if and only if it admits a basis of neighbourhoods of the
identity consisting of *open normal subgroups* (p. 345 of {cite}`GaoXuan2014`).

Suppose that $X=G/N$ is a homogeneous space with a Polish cover and that $N$
is non-Archimedean. If $N$ is open in $G$, then it is also closed and the
phantom length of $X$ is zero. If $N$ is not open, it follows from
Amended Theorem 6.1 of {cite}`LupiniErratum2026` that the phantom length of $X$ belongs
to $\omega _{1}[1/2]$. Thus, in all cases the phantom length of $X$ belongs
to $\omega _{1}[1/2]$. In particular, if $X$ and $X^{\prime }$ are two homogeneous spaces with a
Polish cover whose denominators are *both* non-Archimedean, and there is
a Borel-definable basepoint-preserving bijection between them, then $X$ and
$X^{\prime }$ have the same phantom length. Indeed, such a bijection preserves
the Borel length by {prf:ref}`lem-dal-compare-phantom`(1) applied in both
directions, and by {prf:ref}`thm-dal-lupini-complexity` the Borel length
determines the phantom length once the values $\sigma +1/2+\varepsilon$ are
excluded, as they are here. Without the hypothesis on both denominators, only
the Borel lengths are seen to agree.

A *Banach space with a Polish cover* is a quotient $V/L$ of a
separable Banach space by a linear subspace that is itself separable
Banach for a possibly finer topology making the inclusion continuous.
It is *phantom* when $L$ is dense in $V$. The analogous terminology
for Fréchet spaces is used at limit stages.

(sec-dal-homomorphisms)=
### Homomorphisms

Suppose that $G/N$ and $H/M$ are homogeneous spaces with a Polish cover.
Then a
*Borel-definable *function $f:G/N\rightarrow H/M$ is a function that admits a
*Borel lift* $\varphi :G\rightarrow H$. By definition, this means that $\varphi$ is a Borel function such that, for every $g\in G$, $\varphi
(g)M=f(gN)$. It follows from Proposition 3.11 of {cite}`BergfalkLupiniPanagiotopoulos2024b` that if $f$ is a Borel-definable
bijection, then its inverse is also Borel-definable; see also Lemma 3.8
of {cite}`KechrisMacdonald2016`.

We have the following result:

:::{prf:lemma} Lemma 2.4 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-compare-phantom

Suppose that $G/N$ and $H/M$ are homogeneous
spaces with a Polish cover. Suppose that there exists a Borel function $f:G\rightarrow H$ that induces an injective function $G/N\rightarrow H/M$.\
Then:

1. $\ell _{\boldsymbol{\Delta }}\left( G/N\right) \leq \ell _{\boldsymbol{
   \Delta }}\left( H/M\right)$;
2. if it furthermore satisfies

   $$
   f\left( xy\right) M=f\left( x\right) f\left( y\right) M\text{\qquad }\left(
   x,y\in G\right) \text{.}
   $$

   then $\ell _{\mathrm{Ph}}\left( G/N\right) \leq \ell _{\mathrm{Ph}}\left(
   H/M\right)$.
:::

:::{prf:proof}
(1) follows from Amended Theorem 3.3 of {cite}`LupiniErratum2026`.

(2) follows from the corollary on nonnormal subgroups and compatible lifts (Corollary 8 of {cite}`LupiniErratum2026`): the multiplicativity
assumption maps each canonical stage into the corresponding stage.
The restrictions induce coset injections, so (1), applied at each stage,
transfers both relative $\boldsymbol{\Sigma}^0_2$ and relative
$D(\boldsymbol{\Pi}^0_2)$ membership. The ordinal and lower fractional
conditions follow from stage inclusion and (1), respectively.
:::

Suppose that $G/N$ and $H/M$ are groups with a Polish cover. It follows from
{prf:ref}`lem-dal-compare-phantom` that if there exists an *injective
Borel-definable* *group homomorphism* $G/N\rightarrow H/M$ , then $\ell
_{\mathrm{Ph}}\left( G/N\right) \leq \ell _{\mathrm{Ph}}\left( H/M\right)$
(Corollary 9 of {cite}`LupiniErratum2026`). Thus, if there exists a bijective
Borel-definable group homomorphism $G/N\rightarrow H/M$ then $\ell _{\mathrm{
Ph}}\left( G/N\right) =\ell _{\mathrm{Ph}}\left( H/M\right)$.

We say that a function $f:G/N\rightarrow H/M$ is an *airomorphism* if
it admits a lift $\varphi :G\rightarrow H$ that is a continuous group
homomorphism, and an iso-airomorphism if it is an airomorphism, it is
bijective, and its inverse is also an airomorphism.

(sec-dal-shani)=
## Dichotomy

In this section we recall Shani's Dichotomy Theorem from Theorem 1.1 of {cite}`Shani2024`. We use it to obtain a sufficient criterion to
establish a lower bound to the complexity of certain equivalence relations.

(sec-dal-orthogonality)=
### $c_{0}\left( \mathbb{R}\right)$-orthogonality

To simplify the statement and proofs of our main results, we introduce a new
notion concerning equivalence relations on Polish spaces. Denote by $c_{0}$
the separable Banach space of vanishing sequences of real numbers, endowed
with the supremum norm. We regard $c_{0}$ as a subspace of $\mathbb{R}^{
\mathbb{N}}$. For a subset $X$ of $\mathbb{R}^{\mathbb{N}}$, we let $X/c_{0}$
be the quotient of $X$ by the restriction of the coset relation of $c_{0}$
on $\mathbb{R}^{\mathbb{N}}$ to $X$. For $\boldsymbol{t}\in \mathbb{R}^{
\mathbb{N}}$ we define

$$
\left\Vert \boldsymbol{t}\right\Vert _{\infty }:=\sup_{n}\left\vert
t_{n}\right\vert
$$

to be its supremum norm. A subset $Y$ of $\mathbb{R}^{\mathbb{N}}$ is:

- $\theta$-separated if, for every distinct $\boldsymbol{t},\boldsymbol{
  s}\in Y$, $\left\Vert \boldsymbol{t}-\boldsymbol{s}\right\Vert _{\infty
  }\geq \theta$;
- well-separated if it is $\theta$-separated for some $\theta >0$.

:::{prf:definition} Definition 3.1 of {cite}`LupiniDerivationLength2026`
:label: def-dal-c0-orthogonal

An equivalence relation $E$ on a Polish
space $X$ is $c_{0}$-*orthogonal* if for every Borel function

$$
f:\left( 0,1\right) ^{\mathbb{N}}\rightarrow X
$$

that induces a function

$$
f_{0}:\left( 0,1\right) ^{\mathbb{N}}/c_{0}\rightarrow X/E\text{,}
$$

there exists an uncountable well-separated $Y\subseteq \left( 0,1\right) ^{
\mathbb{N}}$ such that $f_{0}$ is constant on $Y/c_{0}$.
:::

Clearly, in the definition of $c_{0}$-orthogonal one can replace $\left(
0,1\right)$ with any other open interval.

(sec-dal-tail-equivalence-and-dichotomy)=
### Tail equivalence and dichotomy

We now establish a relation between the notion of $c_{0}$-orthogonality and
the relation of tail equivalence of countably many binary sequences. Recall
that $E_{0}$ denotes the relation on $2^{\mathbb{N}}$ of *tail
equivalence *of binary sequences. Let $\left\langle \cdot ,\cdot
\right\rangle :\mathbb{N}\times \mathbb{N}\rightarrow \mathbb{N}$ be a
bijection such that $\left\langle n,m\right\rangle \leq \left\langle
n^{\prime },m^{\prime }\right\rangle$ for all $n,m,n^{\prime },m^{\prime
}\in \mathbb{N}$ such that $n\leq n^{\prime }$ and $m\leq m^{\prime }$.
Define $\varphi :\left( 2^{\mathbb{N}}\right) ^{\mathbb{N}}\rightarrow
\mathbb{R}^{\mathbb{N}}$ by setting

$$
\varphi \left( x\right) _{\left\langle n,m\right\rangle }=2^{-n}(x_{n})_{m}
\text{.}
$$

Then $\varphi$ is continuous and, by Lemma 8.5.3 of {cite}`Gao2009`
, is a reduction of $E_{0}^{\mathbb{N}}$ to the coset relation of $c_{0}$;
explicitly,

$$
xE_{0}^{\mathbb{N}}y\Leftrightarrow \varphi \left( x\right) -\varphi \left(
y\right) \in c_{0}\text{.}
$$

In particular,

$$
\varphi \left( x\right) \in c_{0}\Leftrightarrow \forall n\exists m\forall
k\geq m\text{, }x_{n,k}=0\text{;}
$$

thus, $\varphi$ induces an injective function

$$
\varphi _{0}:\left( 2^{\mathbb{N}}\right) ^{\mathbb{N}}/E_{0}^{\mathbb{N}
}\rightarrow \lbrack 0,1]^{\mathbb{N}}/c_{0}\text{.}
$$

We recall the statement of Shani's Dichotomy Theorem for the relation $E_{0}^{\mathbb{N}}$ on $\left( 2^{\mathbb{N}}\right) ^{\mathbb{N}}$ (
Theorem 1.1 of {cite}`Shani2024`).

:::{prf:theorem} Shani, Theorem 1.1 of {cite}`Shani2024`
:label: thm-dal-shani

Let $F$ be an analytic equivalence relation on a Polish
space $Y$. Suppose that the relation $E_{0}^{\mathbb{N}}$ of tail
equivalence of countably many binary sequences is not Borel reducible to $F$
. Let

$$
f:\left( 2^{\mathbb{N}}\right) ^{\mathbb{N}}\rightarrow Y
$$

be a Borel function that induces a function

$$
f_{0}:\left( 2^{\mathbb{N}}\right) ^{\mathbb{N}}/E_{0}^{\mathbb{N}
}\rightarrow Y/F\text{.}
$$

Then there exist $k\in \mathbb{N}$, a comeager $X\subseteq \left( 2^{\mathbb{N}
}\right) ^{\mathbb{N}}$, and a Borel function $g:(2^{\mathbb{N}
})^{k}\rightarrow Y$ that induces a function

$$
g_{0}:\left( 2^{\mathbb{N}}\right) ^{k}/E_{0}^{k}\rightarrow Y/F
$$

such that

$$
f_{0}|_{X/E_{0}^{\mathbb{N}}}=(g_{0}\circ \pi _{k})|_{X/E_{0}^{\mathbb{N}}}
\text{,}
$$

where

$$
\pi _{k}:\left( 2^{\mathbb{N}}\right) ^{\mathbb{N}}/E_{0}^{\mathbb{N}
}\rightarrow \left( 2^{\mathbb{N}}\right) ^{k}/E_{0}^{k}
$$

is the projection on the first $k$ coordinates.
:::

The formulation above is the totalized form of Shani's theorem. Indeed, Theorem 1.1 of {cite}`Shani2024` initially provides a Borel homomorphism $\widetilde{g}:C\rightarrow Y$ on a comeager Borel subset $C$ of $\left( 2^{
\mathbb{N}}\right) ^{k}$. Let

$$
\Gamma _{k}:=\biggl(\bigoplus_{\mathbb{N}}\mathbb{Z}/2\mathbb{Z}\biggr)^{k}
$$

act on $\left( 2^{\mathbb{N}}\right) ^{k}$ by coordinatewise addition. Its
orbit equivalence relation is $E_{0}^{k}$. The set

$$
C_{\ast}:=\bigcap_{\gamma \in \Gamma _{k}}\gamma C
$$

is Borel, comeager, and $E_{0}^{k}$-invariant. Restrict $\widetilde{g}$ to $C_{\ast}$ and extend it to all of $\left( 2^{\mathbb{N}}\right) ^{k}$ by
assigning a fixed value $y_{0}\in Y$ on the complement of $C_{\ast}$. Since $C_{\ast}$ is $E_{0}^{k}$-invariant, the resulting map is a total Borel
homomorphism. Finally, intersecting the comeager factorization set supplied
by Shani's theorem with the inverse image of $C_{\ast}$ under the coordinate
projection onto the first $k$ coordinates preserves comeagerness and the
asserted factorization. This yields precisely the formulation stated above.

We isolate the following consequence of Shani's Dichotomy Theorem.

:::{prf:corollary} Corollary 3.3 of {cite}`LupiniDerivationLength2026`
:label: cor-dal-shani

Let $F$ be an analytic equivalence relation on a
Polish space $Y$. If $F$ is not $c_{0}$-orthogonal, then the relation $E_{0}^{\mathbb{N}}$ is Borel reducible to $F$.
:::

:::{prf:proof}
We prove the contrapositive. Suppose that the relation $E_{0}^{\mathbb{N}}$
of tail equivalence of countably many binary sequences is *not Borel
reducible* to $F$. We verify that $F$ is $c_{0}$-orthogonal. Let

$$
h:\left( -2,2\right) ^{\mathbb{N}}\rightarrow Y
$$

be a Borel function that induces a function

$$
h_{0}:\left( -2,2\right) ^{\mathbb{N}}/c_{0}\rightarrow Y/F\text{.}
$$

Consider the Borel function $h\circ \varphi :\left( 2^{\mathbb{N}}\right) ^{
\mathbb{N}}\rightarrow Y$. By Shani's Dichotomy Theorem, there exist $k\in \mathbb{N}$, a comeager subset $X\subseteq \left( 2^{\mathbb{N}}\right) ^{
\mathbb{N}}$ and a Borel function

$$
g:\left( 2^{\mathbb{N}}\right) ^{k}\rightarrow Y
$$

that induces a function

$$
g_{0}:\left( 2^{\mathbb{N}}\right) ^{k}/E_{0}^{k}\rightarrow Y/F
$$

such that

$$
(h_{0}\circ \varphi _{0})|_{X/E_{0}^{\mathbb{N}}}=(g_{0}\circ \pi
_{k})|_{X/E_{0}^{\mathbb{N}}}\text{.}
$$

By the Kuratowski–Ulam theorem (Theorem 8.41 of {cite}`Kechris1995`),
there exist $x_{0}\in \left( 2^{\mathbb{N}}\right) ^{k}$ and a comeager
subset $Z\subseteq 2^{\mathbb{N}}$ such that for every $z\in Z$ there exists
$w_{z}\in X$ such that $w_{z}$ has as initial segment the concatenation $x_{0}\smallfrown z$. Consider

$$
X_{0}:=\left\{ w_{z}:z\in Z\right\} \text{.}
$$

Observe that, for distinct $w,w^{\prime }\in X_{0}$,

$$
\left\Vert \varphi \left( w\right) -\varphi \left( w^{\prime }\right)
\right\Vert _{\infty }\geq 2^{-(k+1)}\text{.}
$$

Thus, we have that

$$
\left\{ \varphi \left( w\right) :w\in X_{0}\right\}
$$

is an uncountable well-separated subset of $\left( -2,2\right) ^{\mathbb{N}}$
. Furthermore, for $x,x^{\prime }\in X_{0}/E_{0}^{\mathbb{N}}$ we have that

$$
\left( h_{0}\circ \varphi _{0}\right) \left( x\right) =\left( g_{0}\circ \pi
_{k}\right) \left( x\right) =\left( g_{0}\circ \pi _{k}\right) \left(
x^{\prime }\right) =\left( h_{0}\circ \varphi _{0}\right) \left( x^{\prime
}\right) \text{.}
$$

This concludes the proof.
:::

(sec-dal-tsi)=
## Groups with a TSI Polish cover

In this section we introduce *groups with a TSI Polish cover*. We
consider a natural notion of *pseudomorphism* between such groups,
which we use to obtain a comparison criterion for their phantom lengths.
We also establish invariance under closed quotients and a closure identity
for intrinsically open denominators.

(sec-dal-metrics)=
### Metrics

In a Polish group $G$, one can define the canonical *left*, *right*
, and *two-sided* uniformities (Section 1.1 of {cite}`Rosendal2013`). A Polish
group $G$ is TSI if and only if these three uniformities coincide, in which
case we refer to it as *the uniformity* of $G$. For a TSI Polish group
$G$, we endow $G^{n}$ with the product uniformity, and a subset $X\subseteq
G^{n}$ with the induced uniformity. A function $f$ between uniform spaces is
a *uniform isomorphism* if it is uniformly continuous with uniformly
continuous inverse. For a group $G$ with a distinguished two-sided
invariant metric $\varrho$ we define, for $\varepsilon >0$,

$$
\mathrm{Ball}_{\varepsilon }\left( G\right) :=\left\{ g\in
G:\varrho\left( g,1\right) <\varepsilon \right\} \text{.}
$$

:::{prf:definition} Definition 4.1 of {cite}`LupiniDerivationLength2026`
:label: def-dal-tsi

A group with a Polish cover $G/N$ has a *TSI
Polish cover* if
there exist compatible two-sided invariant metrics $\varrho_{\infty }$ and $\varrho_{0}$
on $N$ and $G$, respectively, such that $\varrho_0\leq1$ on $G$,
$\varrho_{0}\leq \varrho_{\infty }\leq 1$ on $N$, and
the canonical action $G\curvearrowright \left( N,\varrho_{\infty }\right)$ by
conjugation is isometric.
:::

Suppose that $G/N$ is a group with a TSI Polish cover. Write $\mathrm{Ph}
^{\alpha }\left( G/N\right) =G_{\alpha }/N$ for $\alpha <\omega _{1}$. Let $\varrho_{\infty }$ be a compatible two-sided invariant metric on $N$ and $\varrho_{0}$
be a compatible two-sided invariant metric on $G$, with $\varrho_{0}\leq \varrho_{\infty
}\leq 1$ as in {prf:ref}`def-dal-tsi`.
Here $G_0=\overline N^{\,G}$, and the notation $\varrho_0$ on $G_0$
means the restriction to $G_0$ of the chosen metric on $G$. For $r>0$ put

$$
K_{\alpha,r}:=
\overline{\{w\in N:\varrho_\infty(w,1)<r\}}^{\,G_\alpha}.
$$

The Solecki construction for a TSI Polish cover gives

$$
G_{\alpha+1}=\bigcap_{r>0}N K_{\alpha,r},
\qquad
\{K_{\alpha,r}\cap G_{\alpha+1}:r>0\}
\text{ is an identity neighborhood basis.}
$$ (eq-dal-tsi-successor-neighborhoods)

One may take only positive rational $r$. The corresponding right-sided
conditions agree with these, because the balls and their closures are
invariant under conjugation. At a limit, take the intersection of the earlier
phantom subgroups and equip it with its projective-limit topology. These facts use
the canonical construction in Theorem 2.1 and Lemma 2.3 of {cite}`Solecki1999`,
as recalled in Section 4 of {cite}`LupiniJEMS2026`; they do not
use the complexity collapses corrected by the erratum.

:::{prf:definition} Section 4 of {cite}`LupiniDerivationLength2026`
:label: def-dal-phantom-metrics

Let $G/N$ be a group with a TSI Polish cover, as witnessed by metrics
$\varrho_{\infty }$ and $\varrho_{0}$, let $\varrho_0$ also denote the restriction of
$\varrho_0$ to $G_0=\overline N^{\,G}$, and write
$\mathrm{Ph}^{\alpha }\left( G/N\right) =G_{\alpha }/N$ for $\alpha <\omega _{1}$.
We define recursively two-sided invariant metrics $\varrho_{\alpha }$ on $G_{\alpha }$ for $\alpha
<\omega _{1}$ by setting

$$
\varrho_{\alpha +1}\left( x,1\right) :=\inf R_{\alpha }\left( x\right) \text{,}
$$

where $R_{\alpha }\left( x\right)$ is the set of those $r>0$ for which
there exists a sequence $\left( w_{n}\right)$ in $N$ such that:

- $\varrho_{\infty }\left( w_{n},1\right) \leq r$ for every $n\in \mathbb{N}$,
  and
- $\lim_{k}\ \varrho_{\alpha }\left( w_{k},x\right) =0$,

and, for $\lambda$ a limit ordinal,

$$
\varrho_{\lambda }=\sum_{n\in \mathbb{N}}2^{-n-1}\varrho_{\lambda _{n}}\text{,}
$$

where $\left( \lambda _{n}\right)$ is an increasing sequence of successor
ordinals that is cofinal in $\lambda$.
:::

The set $R_{\alpha }\left( x\right)$ is upward closed, so that $\varrho_{\alpha
+1}\left( x,1\right) \leq r$ whenever $r\in R_{\alpha }\left( x\right)$,
and $r\in R_{\alpha }\left( x\right)$ for every $r>\varrho_{\alpha +1}\left(
x,1\right)$. (We do *not* claim that $R_{\alpha }\left( x\right)$
contains its infimum, and we will only use the two implications just stated.)
At a limit ordinal the weights are normalised so that $\sum_{n\in \mathbb{N}}2^{-n-1}=1$, whence $\varrho_{\lambda }\leq \varrho_{\infty }\leq
1$ on $N$, as required by {prf:ref}`def-dal-tsi`.

:::{prf:lemma} Lemma 4.2 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-metric

Let $G/N$ be a group with a TSI Polish cover, as
witnessed by metrics $\varrho_{\infty }$ and $\varrho_{0}$. Set $\mathrm{Ph}^{\alpha
}\left( G/N\right) =G_{\alpha }/N$ and define metrics $\varrho_{\alpha }$ for $\alpha <\omega _{1}$ as in {prf:ref}`def-dal-phantom-metrics`. Then $\mathrm{Ph}^{\alpha }\left( G/N\right)$
is a *normal* subgroup of $G/N$. The metric $\varrho_\alpha$ is
compatible and complete, $\varrho_0\leq \varrho_\alpha\leq1$ on $G_\alpha$,
and $\varrho_\alpha\leq \varrho_\infty$ on $N$.
Thus $\varrho_{\infty }$ and $\varrho_{\alpha }$
witness that $\mathrm{Ph}^{\alpha }\left( G/N\right)$ is a group with a TSI
Polish cover.
:::

:::{prf:proof}
Consider initially the case when $\alpha =1$. We need to verify that, for $x,x^{\prime }\in G_{1}$ and $g\in G$:

- $gxg^{-1}\in G_{1}$;
- $\varrho_{1}(gxg^{-1},1)\leq \varrho_{1}\left( x,1\right)$;
- $\varrho_{1}(x^{-1},1)\leq \varrho_{1}\left( x,1\right)$;
- $\varrho_{1}\left( xx^{\prime },1\right) \leq \varrho_{1}\left( x,1\right)
  +\varrho_{1}\left( x^{\prime },1\right)$.

Since $x\in G_{1}$, for every $\varepsilon >0$ there exist $w\in N$ and a
sequence $\left( z_{n}\right)$ in $\mathrm{Ball}_{\varepsilon
}\left( N\right)$ such that

$$
\lim_{n}\ \varrho_{0}\left( z_{n},wx\right) =0\text{.}
$$

Then $gwg^{-1}\in N$ and $\left( gz_{n}g^{-1}\right)$ is a sequence in $\mathrm{Ball}_{\varepsilon }\left( N\right)$ with

$$
\lim_{n}\varrho_{0}\left( gz_{n}g^{-1},gwg^{-1}gxg^{-1}\right) =0\text{.}
$$

As this holds for every $\varepsilon >0$, $gxg^{-1}\in G_{1}$.

Let $r\in R_{0}(x)$, and let $\left( w_{n}\right)$ be a sequence in $N$
witnessing this. Since $\varrho_{\infty }$ and $\varrho_{0}$ are two-sided invariant and
$N$ is normal in $G$ and the action $G\curvearrowright \left( N,\varrho_{\infty
}\right)$ is isometric, $(gw_{n}g^{-1})_{n\in \mathbb{N}}$ is a sequence in
$N$ witnessing that $r\in R_{0}(gxg^{-1})$, and $(w_{n}^{-1})$ is a sequence
in $N$ witnessing that $r\in R_{0}(x^{-1})$. Taking infima gives the second
and third assertions above. Applying these inequalities with $g^{-1}$ and $x^{-1}$, respectively, gives the reverse inequalities as well.

Similarly, let $r\in R_{0}(x)$ and $r^{\prime }\in R_{0}(x^{\prime })$, and
choose corresponding witnessing sequences $\left( w_{n}\right)$ and $\left(
w_{n}^{\prime }\right)$. Then $\left( w_{n}w_{n}^{\prime }\right)$ is a
sequence in $N$ witnessing that $r+r^{\prime }\in R_{0}(xx^{\prime })$.
Taking the infimum over $r$ and $r^{\prime }$ proves the fourth assertion.

For $r>0$, set

$$
V_{r}:=\overline{\mathrm{Ball}_{r}\left( N\right) }^{G_{0}}\text{.}
$$

For $x\in G_{1}$ and $0<s<r$, the definition of $\varrho_{1}$ and the two
implications preceding the lemma give

$$
\left\{ y\in G_{1}:\varrho_{1}\left( x,y\right) <r\right\} \subseteq \left(
xV_{r}\cap V_{r}x\right) \cap G_{1}
$$

and

$$
\left( xV_{s}\cap V_{s}x\right) \cap G_{1}\subseteq \left\{ y\in
G_{1}:\varrho_{1}\left( x,y\right) <r\right\} \text{.}
$$

The sets $\left( xV_{r}\cap V_{r}x\right) \cap G_{1}$ form a neighbourhood
basis for the canonical Polish group topology of $G_{1}$ (Claim 2 in
the proof of Lemma 2.3 of {cite}`Solecki1999`). Therefore the two displayed inclusions show that $\varrho_{1}$ is compatible with this topology. The case for arbitrary $\alpha$
follows by induction, noticing that:

1. $\mathrm{Ph}^{\alpha +1}\left( G/N\right) =\mathrm{Ph}^{1}(\mathrm{Ph}
   ^{\alpha }(G/N))$, and
2. for $\lambda$ limit, $G_{\lambda }$ is the intersection of $G_{\beta
   }$ for $\beta <\lambda$ endowed with the projective-limit topology,

as shown in Theorem 2.1 and its proof of {cite}`Solecki1999`.
The lower bound by the restriction of the metric on $G$ follows by taking
limits in every witnessing sequence; it gives definiteness. Constant
sequences give $\varrho_{\alpha+1}\leq \varrho_\infty$ on $N$, and density gives
$\varrho_{\alpha+1}\leq1$. At limits the normalised sum preserves these
bounds. Finally, a compatible two-sided invariant metric on a Polish
group is complete, as recalled in [](#sec-dal-phantom).
:::

:::{prf:lemma} Lemma 4.3 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-terminal-complexity-tests

Let $N$ be a Polish subgroup of
a Polish group $G$.

1. $N\in\boldsymbol{\Sigma}^0_2(G)$ if and only if some identity
   neighbourhood in $N$ has closure in $G$ contained in $N$.
2. If $N\in\boldsymbol{\Pi}^0_3(G)\cap
   \boldsymbol{\Sigma}^0_3(G)$, then $N\in D(\boldsymbol{\Pi}^0_2)(G)$.
3. Fix any countable identity neighbourhood basis $(V_n)$ in the
   intrinsic topology of $N$, and put $K_n=\overline{V_n}^{\,G}$.
   Then $N\in D(\boldsymbol{\Pi}^0_2)(G)$ if and only if
   $N\cap K_n$ is $G_\delta$ in $K_n$ for some $n$.
   The neighbourhoods $V_n$ need not be open.
:::

:::{prf:proof}
For (1), write $N$ as a countable union of sets closed in $G$ and
apply the Baire category theorem in the Polish topology of $N$.
A translate of one of those sets contains an identity neighbourhood.
Conversely, the closure of the given neighbourhood is contained in $N$,
and countably many of its translates by elements of $N$ cover $N$.
Part (2) is the valid $\boldsymbol{\Delta}^0_3$ replacement proved in
Section 1 of {cite}`LupiniErratum2026`.
Part (3) is the local neighbourhood criterion in the same section.
:::

:::{prf:remark}
:label: rem-dal-pi03-hypothesis

The $\boldsymbol{\Pi}^0_3$ hypothesis in (2) is essential.
At a canonical stage $G_\alpha$ it is available when
$G_{\alpha+1}=N$. Neither
$\boldsymbol{\Sigma}^0_3$ membership alone nor a bound on a later
stage supplies this hypothesis. Also, a Borel reduction of coset
relations compares Borel lengths; comparing phantom lengths additionally
requires control of the canonical stages and their relative terminal
classes, as in {prf:ref}`prop-dal-local-comparison`.
:::

(sec-dal-quotients-and-open-denominators)=
### Quotients and open denominators

We record two changes of presentation that preserve the canonical
information used below. The first applies to arbitrary Polish groups;
the second concerns abelian groups and uses the successor neighbourhood
formula {eq}`eq-dal-tsi-successor-neighborhoods`.

:::{prf:lemma} Closed-quotient invariance, Lemma 4.5 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-closed-quotient-invariance

Let $G/N$ be a group with a Polish cover, and let $K\subseteq N$ be
a closed normal subgroup of $G$. Let $p:G\to G/K$ be the quotient map,
and write

$$
\mathrm{Ph}^{\alpha}(G/N)=G_\alpha/N,\qquad
\mathrm{Ph}^{\alpha}((G/K)/(N/K))=H_\alpha/(N/K).
$$

Then $G_\alpha=p^{-1}(H_\alpha)$ for every countable ordinal $\alpha$,
and $p:G_\alpha\to H_\alpha$ is an open quotient of the canonical
Polish groups. For every $1\leq\eta<\omega_1$ and

$$
\Gamma\in\{\boldsymbol{\Sigma}^0_\eta,
\boldsymbol{\Pi}^0_\eta,\boldsymbol{\Pi}^0_\eta\cup\boldsymbol{\Sigma}^0_\eta,
D(\boldsymbol{\Pi}^0_\eta)\},
$$

one has

$$
N\in\Gamma(G_\alpha)
\quad\Longleftrightarrow\quad
N/K\in\Gamma(H_\alpha).
$$

The same equivalence holds in the original covering groups $G$ and
$G/K$. In particular, the natural identification
$G/N\cong(G/K)/(N/K)$ preserves phantom length and Borel length.
:::

:::{prf:proof}
First, inverse image under $p$ gives a correspondence between Polish
subgroups of $G/K$ containing $N/K$ and Polish subgroups of $G$
containing $N$. Indeed, if $J$ is such a subgroup of $G/K$, with its
intrinsic Polish topology, then

$$
\{(g,j)\in G\times J:p(g)=j\}
$$

is a closed subgroup of $G\times J$. Its projection onto $G$ is
continuous and injective, with image $p^{-1}(J)$, and therefore
supplies the required Polish topology on the preimage. Conversely,
if $I$ is a Polish subgroup of $G$ containing $N$, then $K$ is
closed also in the intrinsic topology of $I$. Its quotient $I/K$
is Polish and maps continuously and injectively into $G/K$.

We recall why open quotient maps preserve and reflect the indicated
pointclasses on saturated sets. For a Borel subset $B$ of a Polish
space mapping openly onto another Polish space, let $B^\Delta$ and
$B^*$ denote the sets of fibres in which $B$ is respectively nonmeager
and comeager. The usual category-quantifier induction gives

$$
B\in\boldsymbol{\Sigma}^0_\eta
\ \Longrightarrow\ B^\Delta\in\boldsymbol{\Sigma}^0_\eta,
\qquad
B\in\boldsymbol{\Pi}^0_\eta
\ \Longrightarrow\ B^*\in\boldsymbol{\Pi}^0_\eta.
$$

For the open-set case, a nonempty relatively open subset of a fibre
is nonmeager, and the image of an open set is open. The induction
uses complementation, countable unions, and a countable open basis
to express nonmeagerness as comeagerness on some nonempty relatively
open part of a fibre. These are the same category operations used
in the proof of Theorem 16.1 of {cite}`Kechris1995`.

For a saturated set $p^{-1}(S)$ every fibre is either contained in
the set or disjoint from it, so both category quantifiers recover
$S$. If $p^{-1}(S)=B_0\setminus B_1$, where the $B_i$ belong to
$\boldsymbol{\Pi}^0_\eta$, then

$$
S=B_0^*\setminus B_1^*.
$$

In a fibre disjoint from the difference, $B_0$ is contained in
$B_1$, so comeagerness of the former implies comeagerness of the
latter. In a fibre contained in the difference, $B_0$ is the whole
fibre and $B_1$ is empty. This proves difference-class reflection;
preservation follows from continuity.

Corresponding Polish subgroups therefore have the same pointclasses in their
respective covering Polish groups. The least-subgroup characterization of
canonical Solecki subgroups (Theorem 5.4 of {cite}`LupiniJEMS2026`) gives
$G_\alpha=p^{-1}(H_\alpha)$ at every ordinal stage. The fibre-product
topology agrees with its canonical Polish topology by uniqueness.
Thus $p:G_\alpha\to H_\alpha$ is a continuous surjective
homomorphism of Polish groups, and hence is open. Applying the same
pointclass argument at this stage proves the relative equivalences, the
union case again following from the additive and multiplicative ones.
All ordinal and fractional conditions defining phantom length are
preserved, including the lower fractional conditions defined by the Borel
complexity in the corresponding covering Polish group.
:::

:::{prf:lemma} Open-denominator closure, Lemma 4.6 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-open-denominator-closure

Let $F$ be an abelian Polish group, and let $N\subseteq L\subseteq F$
be Polish subgroups. Suppose that $N$ is open in the intrinsic
topology of $L$, and that the topology induced on $N$ is its given
intrinsic topology. Write

$$
\mathrm{Ph}^{\alpha}(F/N)=H_\alpha/N,\qquad
\mathrm{Ph}^{\alpha}(F/L)=G_\alpha/L.
$$

Then, for every countable ordinal $\alpha$, $H_\alpha$ is the
closure of $N$ in $G_\alpha$, with the topology induced by the
canonical Polish topology of $G_\alpha$.
:::

:::{prf:proof}
At zero, $H_0=\overline N^{\,F}$ and $G_0=\overline L^{\,F}$,
so the assertion is immediate. Suppose it holds at $\alpha$.
Choose a countable cofinal family $(U_j)$ of symmetric identity
neighbourhoods in $N$. These also form an identity neighbourhood
basis in $L$. Since $H_\alpha$ is closed in $G_\alpha$ with the
induced topology, the closures

$$
D_j=\overline{U_j}^{\,H_\alpha}
   =\overline{U_j}^{\,G_\alpha}
$$

agree. The successor construction gives

$$
H_{\alpha+1}=\bigcap_j(N+D_j),\qquad
G_{\alpha+1}=\bigcap_j(L+D_j).
$$

Moreover, the intersections of the $D_j$ with either successor Solecki
subgroup form a cofinal family of closed identity neighbourhoods
for its canonical topology. Since $N\subseteq G_{\alpha+1}$,
the closure of $N$ in $G_{\alpha+1}$ is

$$
\bigcap_j\bigl(N+(D_j\cap G_{\alpha+1})\bigr)
=\bigcap_j(N+D_j)=H_{\alpha+1}.
$$

Here the second intersection is already contained in
$G_{\alpha+1}$; for $x\in G_{\alpha+1}$ and $n\in N$, the
condition $x-n\in D_j$ also gives $x-n\in G_{\alpha+1}$.
The same neighbourhood families show that the topology on
$H_{\alpha+1}$ is induced from $G_{\alpha+1}$.

At a countable limit $\lambda$, take projective intersections of
the predecessor stages. The intersection of the $H_\alpha$ is
closed in $G_\lambda$, and its induced topology is the canonical
projective-limit topology of $H_\lambda$. Any finite family of
predecessor neighbourhoods is controlled by one later predecessor.
Density of $N$ in that predecessor therefore implies density in
$H_\lambda$, proving the assertion at the limit as well.
This lemma is also Lemma 4.5 of {cite}`LupiniScattered2026`, with the same argument.
:::

(sec-dal-closed-open-subgroups)=
### Closed subgroups, open subgroups and the additive index

The following comparisons of phantom and Borel lengths are from a preprint of
LogicArtificialis on normaliser correction (Section 2 of {cite}`LupiniNormalizer2026`). For a
Polish subgroup $N$ of a Polish group $G$ write $G_\alpha=s_\alpha^N(G)$ for its Solecki
subgroups ({prf:ref}`def-cc-solecki-subgroups`) and
$\operatorname{rk}_{\mathrm S}(G/N)=\min\{\alpha:G_\alpha=N\}$ for its Solecki rank. It equals
the Saint-Raymond rank, the least $\alpha$ such that every open subset of the Polish
group $N$ is $N\cap B$ for some $B\in\boldsymbol\Sigma^0_{1+\alpha}(G)$
(Theorem 7.2 of {cite}`LupiniJEMS2026`).
Canonical iteration gives, for ordinals $\beta,\eta$ and
$i\in\{0,\tfrac12,\tfrac12+\varepsilon\}$,

$$
 \ell_{\mathrm{Ph}}\bigl(\operatorname{Ph}^\beta(G/N)\bigr)\leq\eta+i
 \quad\Longleftrightarrow\quad
 \ell_{\mathrm{Ph}}(G/N)\leq\beta+\eta+i;
$$

there is no such equivalence for the lower fractional offset, whose definition
involves the ambient Borel class, so the identity
$\ell_{\mathrm{Ph}}(G/N)=\beta+\ell_{\mathrm{Ph}}(\operatorname{Ph}^\beta(G/N))$ needs a
separate argument. Airomorphisms are as in {prf:ref}`def-gcl-airomorphism`; the
comparison of lengths along Borel-definable maps is
{prf:ref}`lem-dal-compare-phantom` (also (Lemma 2.5 of {cite}`LupiniNormalizer2026`)), and the
relation between phantom and Borel length is {prf:ref}`lem-gcl-phantom-vs-delta`
(also (Corollary 2.4 of {cite}`LupiniNormalizer2026`)).

:::{prf:lemma} Lemma 2.3 of {cite}`LupiniNormalizer2026`
:label: lem-dal-phantom-rank

Let $N$ be a Polish subgroup of a Polish group $G$, write
$G_\alpha=s_\alpha^N(G)$, and let $p=\ell_{\mathrm{Ph}}(G/N)$, $d=\ell_{\boldsymbol{\Delta}}(G/N)$,
and $r=\mathrm{rk}_{\mathrm S}(G/N)$. Then:

1. The rank $r$ is the least ordinal greater than or equal to $p$.
   If $p$ is an ordinal $\alpha$, then $r=d=\alpha$.
   If $r$ is zero or limit, then $p=d=r$.
   If $r=\alpha+1$, then $p=\alpha+1$ precisely when
   $N\notin D(\boldsymbol{\Pi}^0_2)(G_\alpha)$.
2. Suppose $r=\alpha+1$. If
   $N\in D(\boldsymbol{\Pi}^0_2)(G_\alpha)
   \setminus\boldsymbol{\Sigma}^0_2(G_\alpha)$, then
   $p=\alpha+1/2+\varepsilon$.
   If $N\in\boldsymbol{\Sigma}^0_2(G_\alpha)$, then
   $p=\alpha+1/2$ when $\alpha$ is zero or limit. At a successor
   $\alpha$, the two possibilities are

   $$
   p=\begin{cases}
   \alpha+1/2-\varepsilon,&
    N\in\boldsymbol{\Sigma}^0_{1+\alpha+1}(G),\\
   \alpha+1/2,&
    N\notin\boldsymbol{\Sigma}^0_{1+\alpha+1}(G).
   \end{cases}
   $$
3. One has $d=p$, except that $d=\sigma+1/2$ when
   $p=\sigma+1/2+\varepsilon$ for a successor ordinal $\sigma$.
:::

:::{prf:proof}
If $N$ is open, both lengths and the rank are zero. Otherwise apply
Amended Theorem 6.1 of {cite}`LupiniErratum2026`.
At rank $\lambda+n$, its cases (2a), (2b), and (2c) give respectively
the terminal multiplicative, difference, and zero-or-limit additive
alternatives. In case (2d), the ambient additive alternative gives
the lower fractional value, while the ambient difference alternative
with a terminal $\boldsymbol{\Sigma}^0_2$ subgroup gives the ordinary
half. Comparing the displayed pointclasses $\Gamma_\xi$ proves (3).
:::

:::{prf:lemma} Lemma 2.6 of {cite}`LupiniNormalizer2026`
:label: lem-dal-phantom-closed-subgroup

If $G/N$ is a group with a Polish cover and $H$ is a closed subgroup
of $G$, then

$$
\ell_{\mathrm{Ph}}(H/(N\cap H))\leq\ell_{\mathrm{Ph}}(G/N).
$$
:::

:::{prf:proof}
The inclusion $H\to G$ lifts an injective homomorphism of the quotient
groups, so {prf:ref}`lem-dal-compare-phantom` applies.
:::

:::{prf:lemma} Lemma 2.7 of {cite}`LupiniNormalizer2026`
:label: lem-dal-closed-ambient-solecki

Let $H$ be a closed subgroup of a Polish group $G$, and let $N$ be a
Polish subgroup of $H$. For every countable ordinal $\alpha$,

$$
s_\alpha^N(G)=s_\alpha^N(H)
$$

with the same canonical Polish topology. Consequently

$$
\ell_{\mathrm{Ph}}(G/N)=\ell_{\mathrm{Ph}}(H/N),\qquad
\ell_{\boldsymbol{\Delta}}(G/N)=\ell_{\boldsymbol{\Delta}}(H/N).
$$

Normality of $N$ is not required.
:::

:::{prf:proof}
The least-subgroup characterisation shows that $s_\alpha^N(G)$ is
contained in $H$. A $\boldsymbol{\Pi}^0_{1+\alpha+1}$ subset of the
closed subspace $H$ has the same pointclass in $G$, and restriction
also preserves this pointclass. Minimality in the two ambient groups
therefore gives equality of the subgroups. Uniqueness of the Polish
group topology making inclusion continuous identifies their topologies.
For a closed ambient subspace, additive pointclasses of level at least
two, multiplicative pointclasses of level at least one, and the
difference classes used here are preserved and reflected. Thus both the terminal relative conditions and
the ambient lower fractional conditions agree, proving both length
equalities.
:::

:::{prf:lemma} Lemma 2.8 of {cite}`LupiniNormalizer2026`
:label: lem-dal-borel-vs-phantom

Let $K$ be a Polish subgroup of a Polish group $G$, and let
$a(G/K)=\min\{\gamma:K\in\boldsymbol{\Sigma}^0_{1+\gamma}(G)\}$ be its *additive
index*, which is zero exactly when $K$ is open in $G$. Suppose that $K$ is not open in $G$, and put
$p=\ell_{\mathrm{Ph}}(G/K)$. For $\lambda$ zero or limit and
$1\leq n<\omega$, one has

1. $a(G/K)=\lambda+1$ if and only if
   $p\in\{\lambda,\lambda+1/2\}$;
2. $a(G/K)=\lambda+2$ if and only if
   $p\in\{\lambda+1/2+\varepsilon,\lambda+3/2-\varepsilon\}$;
3. $a(G/K)=\lambda+n+2$ if and only if

   $$
   p\in\{\lambda+n,\lambda+n+1/2,\lambda+n+1/2+\varepsilon,
             \lambda+n+3/2-\varepsilon\}.
   $$
:::

:::{prf:proof}
Use {prf:ref}`lem-dal-phantom-rank` and the displayed definition of
$\Gamma_\xi$. An exact multiplicative or difference class at Borel
level $\zeta$ first belongs to the additive hierarchy at level
$\zeta+1$, while an exact additive class first belongs at level
$\zeta$. The zero-or-limit multiplicative classes, together with the
two additive alternatives and the difference alternatives of the
amended classification, give exactly the three displayed lists.
:::

:::{prf:lemma} Lemma 2.9 of {cite}`LupiniNormalizer2026`
:label: lem-dal-relative-open

Let $G/N$ be a group with a Polish cover, and suppose that $L$ is open
in the intrinsic Polish topology of $N$ and normal in $G$.
Write $p_L=\ell_{\mathrm{Ph}}(G/L)$, $p_N=\ell_{\mathrm{Ph}}(G/N)$,
and $d_L=\ell_{\boldsymbol{\Delta}}(G/L)$,
$d_N=\ell_{\boldsymbol{\Delta}}(G/N)$. Let $a(\cdot)$ be the additive index of {prf:ref}`lem-dal-borel-vs-phantom`. Then:

1. $a(G/L)=a(G/N)$ and $p_L\leq p_N$.
2. If $p_N$ is an ordinal, then $p_L=p_N$. If neither denominator
   is open in $G$, the two phantom lengths belong to the same one of the
   sets in {prf:ref}`lem-dal-borel-vs-phantom`, and satisfy $p_L\leq p_N$.
3. One has $d_L\leq d_N$, with equality if $d_N$ is an ordinal.
   More precisely, when the denominators are not open in $G$, $d_L$ and
   $d_N$ belong to the same one of the following sets, and $d_L\leq d_N$:

   $$
   \begin{gathered}
   \{\lambda,\lambda+1/2\},\\
   \{\lambda+1/2+\varepsilon,\lambda+3/2-\varepsilon\},\\
   \{\lambda+n,\lambda+n+1/2,\lambda+n+3/2-\varepsilon\}
   \quad(1\leq n<\omega),
   \end{gathered}
   $$

   where $\lambda$ is zero or limit. The relevant set is determined by
   the common additive index as in {prf:ref}`lem-dal-borel-vs-phantom`.
:::

:::{prf:proof}
The subgroup $L$ is open in $G$ exactly when $N$ is open in $G$;
in that case every asserted length and additive index is zero.
Otherwise, choose countably many left coset representatives $x_m$ for
$L$ in $N$. For every $\gamma<\omega_1$ we claim

$$
L\in\boldsymbol{\Sigma}^0_{1+\gamma}(G)
\quad\Longleftrightarrow\quad
N\in\boldsymbol{\Sigma}^0_{1+\gamma}(G).
$$ (eq-dal-relative-open-additive)

The forward implication follows from $N=\bigcup_m x_mL$.
Conversely, the assumed additive bound on $N$ gives Solecki rank at
most $\gamma$. Equality with the Saint-Raymond rank supplies
$A\in\boldsymbol{\Sigma}^0_{1+\gamma}(G)$ with $L=N\cap A$.
Finite intersections preserve this additive class, proving the claim.

For each $\alpha$, minimality gives a continuous inclusion
$s_\alpha^L(G)\subseteq s_\alpha^N(G)$. If $p_N\leq\alpha$, then
$s_\alpha^L(G)\subseteq N$. In its intrinsic topology $L$ is both open
and dense, hence equals $s_\alpha^L(G)$. Thus $p_L\leq\alpha$.
If $p_N\leq\alpha+1/2$ or $p_N\leq\alpha+1/2+\varepsilon$, then
$N$ belongs, respectively, to $\boldsymbol{\Sigma}^0_2$ or
$D(\boldsymbol{\Pi}^0_2)$ in $s_\alpha^N(G)$.
In either case its rank there is at most one. The Saint-Raymond
description therefore writes $L=N\cap A$ for an
$A\in\boldsymbol{\Sigma}^0_2(s_\alpha^N(G))$.
Intersecting with $A$ and restricting to $s_\alpha^L(G)$ preserves
each of these two relative pointclasses. This proves the corresponding
upper bound for $p_L$.
Finally, if $p_N=\sigma+1/2-\varepsilon$, then
$N\in\boldsymbol{\Sigma}^0_{1+\sigma+1}(G)$; by
{eq}`eq-dal-relative-open-additive` the same holds for $L$, so
$p_L\leq\sigma+1/2-\varepsilon$ by the lower fractional definition.
All possible exact values of $p_N$ have now been considered, proving (1).

The common additive index and {prf:ref}`lem-dal-borel-vs-phantom` put the
two phantom lengths in the same displayed set. In each such set an
ordinal, if present, is its least element. Thus $p_N$ ordinal and
$p_L\leq p_N$ force equality, proving (2).
Apply the monotone transfer rule $\tau$ to those sets to obtain (3).
:::

:::{prf:proposition} Proposition 2.10 of {cite}`LupiniNormalizer2026`
:label: prop-dal-closed-product-comparison

Let $G/N$ be a group with a Polish cover, let $H$ be a closed subgroup
of $G$, and suppose that $HN$ is closed in $G$. Then

$$
\vartheta:H/(N\cap H)\longrightarrow HN/N,
\qquad h(N\cap H)\longmapsto hN
$$

is a bijective airomorphism, and it preserves both phantom length and
Borel length.
:::

:::{prf:proof}
The inclusion $H\to HN$ is a continuous homomorphic lift.
Apply {prf:ref}`lem-dal-compare-phantom` to the induced bijective group homomorphism.
:::

(sec-dal-pseudomorphisms)=
### Pseudomorphisms

We prove that in the context of groups with a TSI Polish cover, locally
defined uniformly continuous functions must map phantom subgroups to phantom
subgroups. In the following definitions, we assume that $G/N$ and $H/M$ are
groups with a TSI Polish cover.

:::{prf:definition} Definition 4.7 of {cite}`LupiniDerivationLength2026`
:label: def-dal-local-uniformly-continuous

A local uniformly continuous
map $G/N\rightarrow H/M$ is given by:

- an open symmetric identity neighbourhood $W\subseteq G$;
- an open identity neighbourhood $U\subseteq N$;
- a $\left( G,H\right)$-uniformly continuous function $\varphi
  :W\rightarrow H$;

such that, setting $W_{\infty }:=W\cap N$:

1. $\varphi \left( 1\right) =1$;
2. $\varphi (x^{-1})=\varphi \left( x\right) ^{-1}$;
3. $\varphi$ maps $W_{\infty }$ to $M$;
4. $U\subseteq W_{\infty }$;
5. $\varphi |_{U}$ is $\left( N,M\right)$-uniformly continuous.
:::

:::{prf:definition} Definition 4.8 of {cite}`LupiniDerivationLength2026`
:label: def-dal-pseudomorphism

A *pseudomorphism* $G/N\rightarrow H/M$
is given by a local uniformly continuous map $\left( W,U,\varphi \right)
:G/N\rightarrow H/M$ for which there exists a function $\varsigma :D\rightarrow
M$ where

$$
D:=\left\{ \left( z,x\right) \in N\times W:zx\in W\right\}
$$

such that, setting

$$
D_{U}:=\left\{ \left( z,x\right) \in D:z\in U\right\} \text{:}
$$

- $\varphi \left( zx\right) =\varsigma \left( z,x\right) \varphi \left(
  x\right)$ for $\left( z,x\right) \in D$;
- $\varsigma |_{D_{U}}$ is $\left( N,M\right)$-uniformly continuous in the
  first variable, with modulus independent of the second variable.
:::

:::{prf:proposition} Proposition 4.9 of {cite}`LupiniDerivationLength2026`
:label: prop-dal-local-comparison

Let $G/N$ and $H/M$ be groups with a TSI
Polish cover. For $\alpha <\omega _{1}$ write $\mathrm{Ph}^{\alpha }\left(
G/N\right) =G_{\alpha }/N$ and $\mathrm{Ph}^{\alpha }\left( H/M\right)
=H_{\alpha }/M$. Suppose that $\left( W,U,\varphi \right) :G/N\rightarrow
H/M$ is a pseudomorphism. For $\alpha <\omega _{1}$, define

$$
W_{\alpha }:=W\cap G_{\alpha }\text{.}
$$

Then, for every $\alpha <\omega _{1}$:

1. $\varphi$ maps $W_{\alpha }$ to $H_{\alpha }$;
2. $\varphi |_{W_{\alpha }}$ is $\left( G_{\alpha },H_{\alpha }\right)$
   -uniformly continuous.
:::

:::{prf:proof}
(1) and (2): Let us fix compatible two-sided invariant metrics $\varrho_{0}$ and $\varrho_{\infty }$ on $G$ and $N$ witnessing that $G/N$ has a TSI Polish cover,
and let $\varrho_{\alpha
}$ be the corresponding metric on $G_{\alpha }$ defined as in {prf:ref}`lem-dal-metric`. Let us do the same for $H$.

For $\alpha =0$ we have that $G_{0}$ and $H_{0}$ are the closures of $N$ in $G$ and of $M$ in $H$, respectively, endowed with the induced metrics.
Suppose that $x\in W_{0}=W\cap G_{0}$. Then $x$ is the limit of a sequence $\left( w_{k}\right)$ in $N$ and, $W$ being open, we can assume that $w_{k}\in W\cap N=W_{\infty }$ for every $k\in \mathbb{N}$. Hence $\varphi
\left( w_{k}\right) \in M$ for every $k\in \mathbb{N}$ and, by continuity of
$\varphi$,

$$
\varphi \left( x\right) =\lim_{k}\varphi \left( w_{k}\right) \in H_{0}\text{,
}
$$

which proves (1). Assertion (2) for $\alpha =0$ is immediate from the $\left( G,H\right)$-uniform continuity of $\varphi$.

We now consider the case $\alpha =1$. Suppose that $x\in W\cap G_{1}$. We
claim that $\varphi \left( x\right) \in H_{1}$. Fix $\varepsilon >0$. By the
uniform continuity of $\varphi |_{U}:U\rightarrow M$, choose $\delta >0$
such that $\varphi \left( \mathrm{Ball}_{\delta }\left( N\right)
\right) \subseteq \mathrm{Ball}_{\varepsilon }(M)$, $\mathrm{Ball}_{\delta }\left( N\right) \subseteq U$, and the closed $\varrho_{0}$
-ball of radius $\delta$ around the identity is contained in $W$. There
exist $z\in N$ and a sequence $\left( w_{k}\right)$ in $\mathrm{
Ball}_{\delta }\left( N\right)$ such that $\lim_{k}\ \varrho_{0}\left(
zx,w_{k}\right) =0$. It follows that $zx\in W$, so that $\left( z,x\right)
\in D$. Then:

- $\varphi \left( zx\right) =\varsigma \left( z,x\right) \varphi \left(
  x\right)$;
- $\varsigma \left( z,x\right) \in M$;
- $\varphi \left( w_{k}\right) \in \mathrm{Ball}_{\varepsilon
  }(M)$;
- $\lim_{k}\ \varrho_{0}(\varphi \left( w_{k}\right) ,\varsigma \left( z,x\right)
  \varphi \left( x\right) )=0$.

This, together with the same argument applied to $x^{-1}$, shows that $\varphi \left( x\right) \in H_{1}$.

We now show that $\varphi |_{W_{1}}:W_{1}\rightarrow H_{1}$ is $\left(
G_{1},H_{1}\right)$-uniformly continuous. Suppose that $\varepsilon >0$.
Notice first that $\varsigma \left( 1,x\right) =1$ for every $x\in W$. By the $\left( N,M\right)$-uniform continuity of $\varsigma$ in the first variable,
with modulus independent of the second variable, we can choose $\eta >0$
such that the closed $\varrho_{\infty }$-ball of radius $\eta$ around the
identity is contained in $U$ and

$$
\varrho_{\infty }\left( z,1\right) \leq \eta \Rightarrow \varsigma \left( z,x\right)
\in \mathrm{Ball}_{\varepsilon }(M)
$$

whenever $x,zx\in W$. Set $\delta :=\eta /2$. Suppose that $x,x^{\prime }\in
W_{1}$ satisfy $\varrho_{1}\left( x,x^{\prime }\right) \leq \delta$. Since $\eta >\varrho_{1}\left( x,x^{\prime }\right)$, we have $\eta \in R_{0}(x^{\prime
}x^{-1})$. Hence there exists a sequence $\left( w_{n}\right)$ in $N$ such
that $\varrho_{\infty }\left( w_{n},1\right) \leq \eta$ for every $n$ and, after
discarding finitely many terms if necessary:

- $\lim_{k}\ \varrho_{0}(w_{k}x,x^{\prime })=0$;
- $w_{n}x\in W$ and hence $\left( w_{n},x\right) \in D_{U}$ for every $n\in \mathbb{N}$.

Then, for every $n\in \mathbb{N}$,

$$
\varphi \left( w_{n}x\right) =\varsigma \left( w_{n},x\right) \varphi \left(
x\right)
$$

where

$$
\varsigma \left( w_{n},x\right) \in \mathrm{Ball}_{\varepsilon }(M)
$$

and

$$
\lim_{k}\ \varrho_{0}(\varsigma \left( w_{k},x\right) \varphi \left( x\right)
,\varphi \left( x^{\prime }\right) )=\lim_{k}\ \varrho_{0}(\varphi \left(
w_{k}x\right) ,\varphi \left( x^{\prime }\right) )=0\text{.}
$$

This, together with the same argument for $x^{-1}$, shows that

$$
\varrho_{1}\left( \varphi \left( x\right) ,\varphi \left( x^{\prime }\right)
\right) \leq \varepsilon \text{.}
$$

This concludes the proof for $\alpha =1$.

We now proceed by transfinite induction. Suppose that (1) and (2) hold at
some $\alpha <\omega _{1}$. We claim that

$$
\left( W_{\alpha },U,\varphi |_{W_{\alpha }}\right) :G_{\alpha
}/N\rightarrow H_{\alpha }/M
$$

is a pseudomorphism between groups with a TSI Polish cover. Indeed, $G_{\alpha }/N$ and $H_{\alpha }/M$ are groups with a TSI Polish cover by
{prf:ref}`lem-dal-metric`; $W_{\alpha }=W\cap G_{\alpha }$ is an open
symmetric identity neighbourhood of $G_{\alpha }$, and $U\subseteq W_{\infty
}\subseteq N\subseteq G_{\alpha }$ is an open identity neighbourhood of $N$; $\varphi |_{W_{\alpha }}$ takes values in $H_{\alpha }$ and is $\left(
G_{\alpha },H_{\alpha }\right)$-uniformly continuous by the inductive
hypothesis; conditions (1)–(3) and (5) of {prf:ref}`def-dal-local-uniformly-continuous` are inherited from $\left(
W,U,\varphi \right)$, using that $W_{\alpha }\cap N=W\cap N=W_{\infty }$;
and the restriction of $\varsigma$ to

$$
\left\{ \left( z,x\right) \in N\times W_{\alpha }:zx\in W_{\alpha }\right\}
$$

witnesses {prf:ref}`def-dal-pseudomorphism`, since $\varphi \left(
zx\right) =\varsigma \left( z,x\right) \varphi \left( x\right)$ and the
modulus of uniform continuity of $\varsigma$ in the first variable is
independent of the second variable. Since

$$
\mathrm{Ph}^{1}\left( \mathrm{Ph}^{\alpha }\left( G/N\right) \right) =
\mathrm{Ph}^{\alpha +1}\left( G/N\right)
$$

and likewise for $H/M$, and since $\varrho_{\alpha +1}$ is obtained from $\varrho_{\alpha }$ and $\varrho_{\infty }$ exactly as $\varrho_{1}$ is obtained from $\varrho_{0}$
and $\varrho_{\infty }$, the case $\alpha =1$ applied to this pseudomorphism
yields (1) and (2) at $\alpha +1$.

Finally, let $\lambda <\omega _{1}$ be a limit ordinal, and suppose that (1)
and (2) hold at every $\beta <\lambda$. Since

$$
G_{\lambda }=\bigcap_{\beta <\lambda }G_{\beta }\text{\quad and\quad }
H_{\lambda }=\bigcap_{\beta <\lambda }H_{\beta }\text{,}
$$

assertion (1) at $\lambda$ is immediate from assertion (1) below $\lambda$
. We prove (2). Let $\left( \lambda _{n}\right)$ and $\left( \mu
_{n}\right)$ be the increasing sequences of successor ordinals cofinal in $\lambda$ used to define $\varrho_{\lambda }^{G}$ and $\varrho_{\lambda }^{H}$,
respectively. We will use the following two facts. First, by definition,

$$
\varrho_{\lambda }^{G}\geq 2^{-j-1}\varrho_{\lambda _{j}}^{G}\text{\quad for every }j\in
\mathbb{N}\text{.}
$$ (eq-dal-limit-metric-lower-bound)

Second, for $\beta \leq \gamma <\lambda$ the inclusion $G_{\gamma
}\rightarrow G_{\beta }$ is a continuous group homomorphism between Polish
groups, hence uniformly continuous with respect to the two-sided
uniformities; since $\varrho_{\gamma }$ and $\varrho_{\beta }$ are compatible
*two-sided invariant *metrics on $G_{\gamma }$ and $G_{\beta }$, these
uniformities are the ones induced by $\varrho_{\gamma }$ and $\varrho_{\beta }$. Hence,
for every $\eta >0$ there exists $\eta ^{\prime }>0$ such that, for $x,x^{\prime }\in G_{\gamma }$,

$$
\varrho_{\gamma }\left( x,x^{\prime }\right) \leq \eta ^{\prime }\Rightarrow
\varrho_{\beta }\left( x,x^{\prime }\right) \leq \eta \text{.}
$$ (eq-dal-nested-uniform-continuity)

Now fix $\varepsilon >0$ and choose $N_{0}\in \mathbb{N}$ with $\sum_{n>N_{0}}2^{-n-1}<\varepsilon /2$; this is possible since $\varrho_{\mu
_{n}}^{H}\leq 1$ for every $n$. For each $n\leq N_{0}$, the inductive
hypothesis at $\mu _{n}$ provides $\delta _{n}>0$ such that $x,x^{\prime
}\in W_{\mu _{n}}$ and $\varrho_{\mu _{n}}^{G}\left( x,x^{\prime }\right) \leq
\delta _{n}$ imply

$$
\varrho_{\mu _{n}}^{H}\left( \varphi \left( x\right) ,\varphi \left( x^{\prime
}\right) \right) \leq \varepsilon /2\text{.}
$$

Choose $j(n)\in \mathbb{N}$ with $\lambda _{j(n) }\geq \mu _{n}$, and let $\eta _{n}>0$ be obtained from $\delta _{n}$ by
{eq}`eq-dal-nested-uniform-continuity` applied to $\beta =\mu _{n}$ and $\gamma =\lambda _{j(n)}$. Set

$$
\delta :=\min_{n\leq N_{0}}2^{-j(n)-1}\eta _{n}>0\text{.}
$$

Suppose that $x,x^{\prime }\in W_{\lambda }$ satisfy $\varrho_{\lambda }^{G}\left(
x,x^{\prime }\right) \leq \delta$. By {eq}`eq-dal-limit-metric-lower-bound`, $\varrho_{\lambda _{j(n)}}^{G}\left( x,x^{\prime }\right) \leq 2^{j(n)+1}\delta
\leq \eta _{n}$ for every $n\leq N_{0}$, whence $\varrho_{\mu _{n}}^{G}\left(
x,x^{\prime }\right) \leq \delta _{n}$ and therefore $\varrho_{\mu _{n}}^{H}\left(
\varphi \left( x\right) ,\varphi \left( x^{\prime }\right) \right) \leq
\varepsilon /2$. Consequently,

$$
\varrho_{\lambda }^{H}\left( \varphi \left( x\right) ,\varphi \left( x^{\prime
}\right) \right) =\sum_{n\in \mathbb{N}}2^{-n-1}\varrho_{\mu _{n}}^{H}\left(
\varphi \left( x\right) ,\varphi \left( x^{\prime }\right) \right) \leq
\frac{\varepsilon }{2}\sum_{n\leq N_{0}}2^{-n-1}+\sum_{n>N_{0}}2^{-n-1}\leq
\varepsilon \text{.}
$$

This proves (2) at $\lambda$ and completes the induction.
:::

(sec-dal-banach-lie)=
## Banach–Lie groups

In this section, we recall some notions pertaining to Lie groups modelled
over possibly infinite-dimensional Banach spaces, known as Banach–Lie
groups; see {cite}`GlocknerNeeb2026,GlocknerNeeb2003,AndoDouchaMatsuzawa2022,Pestov1993,Omori1978,Neeb2004,AndoDoucha2025`
. The theory of Lie groups and Lie algebras is also treated in {cite}`BourbakiLie1989,BourbakiLie2002,BourbakiLie2005,Serre2006`.

(sec-dal-banach-lie-algebras)=
### Banach–Lie algebras

Recall that a Lie algebra (Section 2 of {cite}`Upmeier1985`) is a
vector space $X$ endowed with a binary operation $[\cdot ,\cdot ]$ (Lie
bracket) that is linear in each variable and satisfies, for $x,y,z\in X$,

$$
\lbrack x,x]=0
$$

and

$$
\lbrack \lbrack x,y],z]+[[y,z],x]+[[z,x],y]=0\text{.}
$$

A Banach–Lie algebra is a Banach space that is also a Lie algebra, such
that the Lie bracket is a bounded bilinear map. Following Definition
5.22 of {cite}`BonfiglioliFulci2012`, we say that the norm of a Banach–Lie
algebra $\mathfrak{g}$ is *compatible* with the Lie bracket if

$$
\left\Vert \left[ x,y\right] \right\Vert \leq \left\Vert x\right\Vert
\left\Vert y\right\Vert \text{\quad for }x,y\in \mathfrak{g}\text{.}
$$

Every Banach–Lie algebra admits an equivalent compatible norm: if $\left\Vert \left[ x,y\right] \right\Vert \leq M\left\Vert x\right\Vert
\left\Vert y\right\Vert$ with $M>0$, then $M\left\Vert \cdot \right\Vert$
is compatible (Remark 5.27 of {cite}`BonfiglioliFulci2012`). For an
associative Banach algebra $A$ one has $\left\Vert \left[ x,y\right]
\right\Vert \leq 2\left\Vert x\right\Vert \left\Vert y\right\Vert$, so that
twice the norm of $A$ is compatible with the commutator bracket of $\mathrm{g
}(A)$ (Remark 5.26 of {cite}`BonfiglioliFulci2012`).

If $A$ is an (associative) Banach algebra, then it becomes a Banach–Lie
algebra $\mathrm{g}(A)$ with respect to the *commutator product*

$$
\lbrack x,y]:=xy-yx
$$

for $x,y\in A$ (Example 2.14 of {cite}`Upmeier1985`). For a Banach
space $X$ one lets $L\left( X\right)$ be the space of bounded linear
operators on $X$ and $\mathrm{gl}\left( X\right)$ be $\mathrm{g}\left(
L\left( X\right) \right)$.

(sec-dal-banach-lie-groups)=
### Banach–Lie groups

Recall that a *Banach manifold* is a Hausdorff topological space $X$ together
with a Banach space $Z$, an open cover $\mathcal{U}$ of $X$ and, for $U\in
\mathcal{U}$, a homeomorphism $\varphi _{U}$ (*chart*) between $U$ and
an open subset $\varphi _{U}[U]$ of $Z$ such that, for $U,V\in \mathcal{U}$,
the “change of coordinates” function

$$
\varphi _{U}\circ \varphi _{V}^{-1}:\varphi _{V}(U\cap V)\rightarrow \varphi
_{U}(U\cap V)
$$

is smooth. A function between Banach manifolds is smooth if it is so
“in the charts”. A topological group is a
*Banach–Lie group* if it is also a Banach manifold and the group
operations are smooth (Definition 2.7 of {cite}`AndoDouchaMatsuzawa2022`).
If its topology is Polish, we call it a *Banach–Lie Polish group*.
The general definition does not impose separability.

As in the case of Lie groups, one can assign to a Banach–Lie group a
*Lie algebra *$\mathfrak{g}$ as its tangent space at the identity (
Section 2.2 of {cite}`AndoDouchaMatsuzawa2022`). It also admits an exponential function $\exp:\mathfrak{g}\rightarrow G$ that establishes a diffeomorphism
between an open zero neighbourhood of $\mathfrak{g}$ and an open identity
neighbourhood of $G$ (Proposition 7.1.2 of {cite}`GlocknerNeeb2026`). This amounts to saying that $G$ is
*locally exponential* in the sense of Definition 7.1.1 of {cite}`GlocknerNeeb2026`. In particular, $\exp$ is
locally Lipschitz in norm charts, as is its local inverse. A Banach–Lie group is furthermore *exponential*
if the exponential map $\exp :\mathfrak{g}\rightarrow G$ is a global
diffeomorphism.

More generally, one can define *locally convex* Lie groups (Chapter
5 of {cite}`GlocknerNeeb2026`), that is, locally convex manifolds
such that the group operations are smooth; a *Fréchet–Lie group* is
one modelled on a Fréchet space. Such a group need not be locally
exponential (Example 5.6.11 of {cite}`GlocknerNeeb2026`).

If $A$ is an associative unital Banach algebra, then one denotes by $\mathrm{
G}(A)$ the (open) set of invertible elements of $A$. One has that $\mathrm{G}
(A)$ is a Banach–Lie group (Example 6.9 of {cite}`Upmeier1985`),
whose Lie algebra can be identified with $\mathrm{g}(A)$. The exponential
map of $\mathrm{G}(A)$ is given by holomorphic functional calculus.

If $X$ is a Banach space, we set

$$
\mathrm{GL}\left( X\right) :=\mathrm{G}\left( L\left( X\right) \right) \text{
.}
$$

The Lie algebra of $\mathrm{GL}\left( X\right)$ is then $\mathrm{gl}\left(
X\right)$.

(sec-dal-derivations-of-banach-algebras)=
### Derivations of Banach algebras

If $A$ is a (not necessarily associative) algebra, then a bimodule over $A$
is a vector space $X$ endowed with bilinear operations $A\times X\rightarrow
X$ and $X\times A\rightarrow X$. A *derivation* of $A$ into $X$ is then
a linear map

$$
\delta :A\rightarrow X
$$

satisfying

$$
\delta \left( xy\right) =\left( \delta x\right) y+x\left( \delta y\right)
$$

for $x,y\in A$ (Section 2 of {cite}`Upmeier1985`).

If $A$ is a (not necessarily associative) Banach algebra, then the set $\mathrm{aut}(A)$ of continuous derivations of $A$ is a closed subalgebra of $\mathrm{gl}(A)$, whence a Banach–Lie algebra (Proposition 2.15 of {cite}`Upmeier1985`). Likewise, the set $\mathrm{Aut}(A)$ of continuous
algebra automorphisms of $A$ is a closed subgroup of $\mathrm{GL}(A)$ (
Proposition 2.15 of {cite}`Upmeier1985`). The same proposition shows
that the operator exponential maps $\mathrm{aut}(A)$ into
$\mathrm{Aut}(A)$. For the C*-algebras used below, the Banach–Lie
group structure and its identification with the *-derivation algebra
follow from the local logarithm theorem, as explained in
[](#sec-dal-cstar-lie). We warn the reader that, from
[](#sec-dal-cstar-lie) onwards, the symbols $\mathrm{aut}(A)$
and $\mathrm{Aut}(A)$ are used exclusively in their C*-algebraic sense: $\mathrm{aut}(A)$ denotes the real Banach–Lie algebra of **-derivations*
of $A$, which is a real form of the complex Banach–Lie algebra of all
bounded derivations considered here, and $\mathrm{Aut}(A)$ denotes the group
of **-automorphisms* of $A$, which is a subgroup of the group of
Banach algebra automorphisms considered here.

If $A$ is an associative Banach algebra, then

$$
\mathrm{ad}:\mathrm{g}(A)\rightarrow \mathrm{aut}(A)\text{, }x\mapsto
\mathrm{ad}\left( x\right) =[x,-]
$$

is a continuous Lie algebra homomorphism (Proposition 2.16 of {cite}`Upmeier1985`). More generally, if $\mathfrak{g}$ is a Banach–Lie
algebra, then

$$
\mathrm{ad}:\mathfrak{g}\rightarrow \mathrm{aut}\left( \mathfrak{g}\right)
\text{, }x\mapsto \mathrm{ad}\left( x\right) :=[x,-]
$$

is a continuous Lie algebra homomorphism. Its kernel is the *centre* of
$\mathfrak{g}$. The image

$$
\mathrm{int}\left( \mathfrak{g}\right) =\left\{ \mathrm{ad}\left( x\right)
:x\in \mathfrak{g}\right\}
$$

is an ideal of $\mathrm{aut}\left( \mathfrak{g}\right)$, whose elements are
called *inner* derivations (Proposition 2.17 of {cite}`Upmeier1985`).

If $A$ is an associative unital Banach algebra, one can also define a
continuous group homomorphism

$$
\mathrm{Ad}:\mathrm{G}(A)\rightarrow \mathrm{Aut}(A)\text{, }
u\mapsto \mathrm{Ad}\left( u\right)
$$

where

$$
\mathrm{Ad}\left( u\right) :x\mapsto uxu^{-1}\text{.}
$$

The diagram

$$
\begin{array}{ccc}
\mathrm{G}(A) & \overset{\mathrm{Ad}}{\longrightarrow } & \mathrm{Aut
}(A) \\
\exp\uparrow &  & \uparrow \exp \\
\mathrm{g}(A) & \underset{\mathrm{ad}}{\longrightarrow } & \mathrm{aut}(A)
\end{array}
$$

commutes (Proposition 2.18 of {cite}`Upmeier1985`).

(sec-dal-bch)=
### The Baker–Campbell–Hausdorff Formula

Let $\mathfrak{g}$ be a Banach–Lie algebra whose norm is *compatible*
with the Lie bracket. We adopt the notation from Section 5.2.2 of {cite}`BonfiglioliFulci2012`, where the convergence domain is the set

$$
\Delta :=\left\{ \left( x,y\right) \in \mathfrak{g}\times \mathfrak{g}:\left\Vert
x\right\Vert +\left\Vert y\right\Vert <\log 2\right\} \text{.}
$$

Note that $\Delta$ contains the product $Q\times Q$ of the open ball $Q$ of
radius $2^{-1}\log 2$ with itself.
The Hausdorff series converges absolutely on $\Delta$ and defines a
continuous function

$$
\Delta \rightarrow \mathfrak{g}\text{, }\left( a,b\right) \mapsto a\ast b
\text{;}
$$

see Theorem 5.30 of {cite}`BonfiglioliFulci2012`, and also Theorem
8.4.1 of {cite}`GlocknerNeeb2026`, where the same domain occurs;
see {cite}`Wojtynski1998` for the Banach–Lie algebras on
which the Hausdorff series converges *globally*. On every set

$$
\Delta _{\delta }:=\left\{ \left( a,b\right) :\left\Vert a\right\Vert +\left\Vert
b\right\Vert \leq \delta \right\}
$$

with $0<\delta <\log 2$, this function is uniformly continuous. Indeed, the
Fundamental Estimate (Theorem 5.29 of {cite}`BonfiglioliFulci2012`) and
Theorem 5.30 of {cite}`BonfiglioliFulci2012` give normal, hence uniform,
convergence there. Each homogeneous term of the Hausdorff series is the
diagonal restriction of a continuous multilinear map, and is therefore
uniformly continuous on bounded sets. The partial sums are consequently
uniformly continuous, and so is their uniform limit.

If the norm of $\mathfrak{g}$ satisfies $\left\Vert \left[ x,y\right]
\right\Vert \leq M\left\Vert x\right\Vert \left\Vert y\right\Vert$ rather
than being compatible, the same conclusions hold with $\log 2$
replaced by $M^{-1}\log 2$, as one sees by passing to the compatible norm
$M\left\Vert \cdot \right\Vert$ of Remark 5.27 of {cite}`BonfiglioliFulci2012`.

We record once and for all the normalisation that will be used below. The
Baker–Campbell–Hausdorff formula will only be applied to the Banach–Lie
algebra $\mathrm{aut}(A)$ of *-derivations of a C*-algebra $A$, regarded as
a Banach–Lie subalgebra of $\mathrm{gl}(A)$. There the operator norm
satisfies $\left\Vert \left[ \delta ,\delta ^{\prime }\right] \right\Vert
\leq 2\left\Vert \delta \right\Vert \left\Vert \delta ^{\prime }\right\Vert$
, so that *twice* the operator norm is compatible with the Lie bracket.
Accordingly we set

$$
\Delta _{A}:=\left\{ \left( x,y\right) \in \mathrm{aut}(A)\times \mathrm{aut}
(A):\left\Vert x\right\Vert +\left\Vert y\right\Vert <2^{-1}\log 2\right\}
\text{,}
$$

where $\left\Vert \cdot \right\Vert$ denotes the operator norm. This is
precisely the set $\Delta$ formed with respect to the compatible norm $2\left\Vert \cdot \right\Vert$; so, by the above with $M=2$, the Hausdorff
series converges absolutely on $\Delta _{A}$, and normally—hence
uniformly—on

$$
\left\{ \left( x,y\right) :\left\Vert x\right\Vert +\left\Vert y\right\Vert
\leq \delta \right\}
$$

for every $\delta <2^{-1}\log 2$. *All the Hausdorff products occurring
below are formed within *$\Delta _{A}$. Only the existence of *some*
positive radius with these properties is used, so the precise value of the
constant is immaterial.

Suppose that $G$ is a Banach–Lie group with Banach–Lie algebra $\mathfrak{g
}$. Then $G$ is locally exponential (Proposition 7.1.2 of {cite}`GlocknerNeeb2026`), and the local multiplication that $\exp$ transports from $G$ to a sufficiently small ball around $0$ in $\mathfrak{g}$ is given by the Hausdorff series (Lemma 8.2.2 and Theorem
8.4.1 of {cite}`GlocknerNeeb2026`). Thus, there exists $\rho >0$
such that

$$
\exp \left( a\ast b\right) =\exp \left( a\right) \exp \left( b\right)
$$

whenever $\left\Vert a\right\Vert ,\left\Vert b\right\Vert \leq \rho$. This
is the only form of the Banach–Lie Baker–Campbell–Hausdorff theorem that
will be used below.

(sec-dal-ideals)=
### Ideals

Let $\mathfrak{g}$ be a Banach–Lie algebra whose norm is compatible with
its Lie bracket. An *ideal* of $\mathfrak{g}$ is a subspace $\mathfrak{h
}$ such that for $x\in \mathfrak{h}$ and $a\in \mathfrak{g}$, $\left[ a,x
\right] \in \mathfrak{h}$. Thus, $\mathfrak{h}$ is invariant with respect to
all the inner derivations of $\mathfrak{g}$. A *Banach–Lie ideal* of $\mathfrak{g}$ is a (not
necessarily closed) ideal that is also a Banach–Lie algebra, with respect
to a norm $\left\Vert \cdot \right\Vert _{\mathfrak{h}}$ for which the
inclusion $\mathfrak{h}\rightarrow \mathfrak{g}$ is continuous and which
satisfies

$$
\left\Vert \left[ a,x\right] \right\Vert _{\mathfrak{h}}\leq \left\Vert
a\right\Vert _{\mathfrak{g}}\left\Vert x\right\Vert _{\mathfrak{h}}
$$

for $x\in \mathfrak{h}$ and $a\in \mathfrak{g}$. After multiplying $\left\Vert \cdot \right\Vert _{\mathfrak{h}}$ by a constant, we also assume
that $\left\Vert x\right\Vert _{\mathfrak{g}}\leq \left\Vert x\right\Vert _{
\mathfrak{h}}$ for $x\in \mathfrak{h}$. Thus, the restriction of inner
derivations from $\mathfrak{g}$ to $\mathfrak{h}$ defines a linear map

$$
\mathfrak{g}\rightarrow \mathrm{aut}\left( \mathfrak{h}\right) \text{, }
a\mapsto \mathrm{ad}\left( a\right) |_{\mathfrak{h}}
$$

of norm at most $1$, which factors through $\mathrm{int}\left( \mathfrak{g}
\right)$.

The Fundamental Estimate and the convergence estimates for the Hausdorff
series (Theorems 5.29 and 5.30 of {cite}`BonfiglioliFulci2012`), applied both
in $\mathfrak{g}$ and with the mixed estimate above, show that, if one sets

$$
\Delta _{\mathfrak{h}}:=\left\{ \left( x,a\right) \in \mathfrak{h}\times
\mathfrak{g}:\max \left\{ \left\Vert a\right\Vert _{\mathfrak{g}},\left\Vert
x\right\Vert _{\mathfrak{g}},\left\Vert x\right\Vert _{\mathfrak{h}}\right\}
<2^{-1}\log 2\right\} \text{,}
$$

then for $\left( x,a\right) \in \Delta _{\mathfrak{h}}$, the terms of $x\ast
a-a$ converge in $\mathfrak{h}$. Since the inclusion $\mathfrak{h}
\rightarrow \mathfrak{g}$ is continuous, this sum agrees with the Hausdorff
sum computed in $\mathfrak{g}$. In particular,

$$
x\ast a-a\in \mathfrak{h}\text{,}
$$

and the function

$$
\begin{aligned}
\Delta _{\mathfrak{h}} &\rightarrow \mathfrak{h} \\
\left( x,a\right) &\mapsto x\ast a-a
\end{aligned}
$$

is continuous. The same multilinear estimate used above shows that its
restriction to every subdomain obtained by replacing the strict bound in the
definition of $\Delta _{\mathfrak{h}}$ by $\leq r$, where $0<r<2^{-1}\log 2$
, is uniformly continuous with respect to the product uniform structure.

(sec-dal-cstar-lie)=
### Unitary groups of C*-algebras

Let $A$ be a separable *unital* C*-algebra {cite}`Blackadar2006,Pedersen2018`. Define $U(A)$ to be its
*unitary group*, which is a Banach–Lie Polish group (Section 2.2 of {cite}`AndoDouchaMatsuzawa2022`). Likewise, we can regard $A$ as a Banach–Lie algebra with
respect to the Lie bracket

$$
\lbrack x,y]:=xy-yx\text{.}
$$

The Lie algebra of $U(A)$ can be identified with $iA_{\mathrm{sa}}$ with
exponential map given by holomorphic functional calculus; see Section
2.2 of {cite}`AndoDouchaMatsuzawa2022`.

The group of Banach algebra automorphisms of $A$ is a closed subgroup of $\mathrm{GL}(A)$ (Proposition 2.15 of {cite}`Upmeier1985`), and the
group $\mathrm{Aut}(A)$ of C*-algebra automorphisms of $A$ is in
turn closed in it, being the set of those Banach algebra automorphisms that
commute with the involution. Equipped with the uniform topology induced by
the operator norm, it is
a Banach–Lie group modelled on the Banach–Lie algebra $\mathrm{aut}(A)$ of
*-derivations of $A$. Indeed, if $\left\Vert \alpha-\mathrm{id}
_{A}\right\Vert <2$, then the principal logarithm $\mathrm{Log}(\alpha)$ is
a *-derivation and $\exp(\mathrm{Log}(\alpha))=\alpha$; thus $\mathrm{Log}$
is a local chart at the identity inverse to the exponential map; see
Theorem 8.7.7 of {cite}`Pedersen2018`. By definition, the *-derivations are
the derivations mapping self-adjoint elements to self-adjoint elements (
Section 8.6 of {cite}`Pedersen2018`).

(sec-dal-derivation)=
## Derivation length

In this section, we define the notion of *derivation length* of a
unital C*-algebra, which measures the complexity of its space of
*-derivations modulo inner ones.

(sec-dal-derivations)=
### Derivations

Let $A$ be a separable unital C*-algebra. If $M$ is the double dual of $A$,
or any von Neumann algebra that contains $A$ as a $\sigma$-weakly dense
subalgebra, every *-derivation of $A$ extends to a $\sigma$-weakly
continuous derivation of $M$. Furthermore, such an extension is inner (as a
derivation of $M$). If $\delta$ is a *-derivation, then by Theorem 3.1
of {cite}`KadisonLanceRingrose1967` there exists a *unique* $a\in M_{\mathrm{sa}
}$ with $\delta =\mathrm{ad}\left( ia\right)$ and such that for every
central projection $p$ of $M$,

$$
\left\Vert pa\right\Vert =\frac{1}{2}\left\Vert \delta |_{pM}\right\Vert
\text{.}
$$

We let $\mathrm{aut}(A)$ be the space of *-derivations of $A$. This is a
Banach space with respect to the operator norm, and a locally convex
topological vector space with respect to the strong operator topology. We
regard the subspace $\mathrm{inn}(A)$ of inner derivations as a separable
Banach space with respect to the norm induced by the surjective linear map $iA_{\mathrm{sa}}\rightarrow \mathrm{inn}\left( A\right)$, $a\mapsto \mathrm{
ad}\left( a\right)$ with kernel $Z\left( iA_{\mathrm{sa}}\right)$. We write

$$
\mathrm{out}(A):=\frac{\mathrm{aut}(A)}{\mathrm{inn}(A)}\text{.}
$$

The relevant bounded
approximation statement distinguishes the intrinsic norm on
$\mathrm{inn}(A)$ from the operator norm: every $\delta\in\mathrm{aut}(A)$
is a strong-operator limit of $\mathrm{ad}(ih_n)$ with
$h_n\in A_{\mathrm{sa}}$ and $\|h_n\|\leq\|\delta\|/2$.
Indeed, by Theorem 8.6.5 of {cite}`Pedersen2018` one has
$\delta=\mathrm{ad}(ih)$ for a positive $h$ in the enveloping algebra with
$\|h\|=\|\delta\|$, and Lemma 8.6.12 of {cite}`Pedersen2018` produces
an increasing sequence $(h_n)$ in $A_+$ with $h_n\nearrow h$ and
$\|\mathrm{ad}(ih_n)(a)-\delta(a)\|\to0$ for every $a\in A$; subtracting the
scalar $\|\delta\|1/2$, which does not change the associated derivations,
gives self-adjoint elements $h_n$ with $\|h_n\|\leq\|\delta\|/2$.

:::{prf:remark}
:label: rem-dal-aut-not-polish

The pair $\left( \mathrm{aut}(A),\mathrm{inn}
(A)\right)$ is *not* in general a group with a Polish cover in the
sense of [](#sec-dal-phantom): neither the operator norm topology
nor the strong operator topology on $\mathrm{aut}(A)$ need be Polish. For
instance, let

$$
A:=\left\{ x\in \prod_{n\in \mathbb{N}}M_{2}\left( \mathbb{C}\right) :\left(
x_{n}\right) \text{ converges to a scalar}\right\} \text{,}
$$

a separable unital C*-algebra. Every *-derivation of $A$ preserves each
summand $M_{2}\left( \mathbb{C}\right)$, whence $\mathrm{aut}(A)\cong \ell
_{\infty }(\mathbb{N},\mathfrak{su}(2))$ and $\mathrm{inn}(A)\cong c_{0}(
\mathbb{N},\mathfrak{su}(2))$. In particular $\mathrm{aut}(A)$ is not
separable in the operator norm, and it is not Polish in the strong operator
topology either, being the increasing union of the countably many closed
balls $n\mathrm{Ball}\left( \mathrm{aut}(A)\right)$, none of which
has nonempty interior.

Accordingly, we do *not* apply the theory of [](#sec-dal-phantom) to $\mathrm{out}(A)$ itself, but only to its first phantom
subspace, where it does apply; see {prf:ref}`lem-dal-phantom-derivation-order-1` and the convention introduced immediately
below. This is no loss, since all the invariants considered in this paper
are computed inside $\mathrm{Ph}^{1}\mathrm{out}\left( A\right)$.
:::

We warn the reader that, on the derivation side, $\mathrm{Ph}^{0}$ is
*not* the operation $\mathrm{Ph}^{0}$ of [](#sec-dal-phantom):
the analogue of the latter is $\mathrm{Ph}^{1}\mathrm{aut}(A)$, the closure
of the denominator in $\mathrm{aut}(A)$ for the operator norm. This shift is what the
reindexing $\alpha =1+\xi$ below records.
We set $\mathrm{Ph}^{0}\mathrm{aut}(A):=\mathrm{aut}(A)$, and we let $\mathrm{Ph}^{1}\mathrm{aut}(A)$ be the closure of $\mathrm{inn}(A)$ in $\mathrm{aut}(A)$ with respect to the operator norm, so that

$$
\mathrm{Ph}^{1}\mathrm{out}(A)=\frac{\mathrm{Ph}^{1}\mathrm{aut}(A)}{\mathrm{
inn}(A)}\text{.}
$$

By {prf:ref}`lem-dal-phantom-derivation-order-1` below, $\mathrm{Ph}^{1}
\mathrm{aut}(A)$ is a *separable* Banach space in which $\mathrm{inn}
(A)$ is a Polish subspace; thus $\mathrm{Ph}^{1}\mathrm{out}(A)$
*is *a phantom Banach space, and the theory of [](#sec-dal-phantom)
applies to it. For $1\leq \alpha <\omega _{1}$ we write $\alpha =1+\xi$ and
define $\mathrm{Ph}^{\alpha }\mathrm{aut}(A)$ to be the subspace of $\mathrm{
Ph}^{1}\mathrm{aut}(A)$ determined by

$$
\mathrm{Ph}^{\xi }\left( \mathrm{Ph}^{1}\mathrm{out}(A)\right) =\frac{
\mathrm{Ph}^{1+\xi }\mathrm{aut}(A)}{\mathrm{inn}(A)}\text{,}
$$

which is consistent at $\alpha =1$. A *-derivation of $A$ is phantom of
order at least $\alpha$ if and only if it belongs to $\mathrm{Ph}^{\alpha }
\mathrm{aut}(A)$. Whenever $\mathrm{out}\left( A\right)$ is nonzero, $\mathrm{Ph}^{1}\mathrm{out}\left( A\right)$ is a *proper* subspace of $\mathrm{out}\left( A\right)$. Indeed, if $\mathrm{inn}(A)$ were norm-dense
in $\mathrm{aut}(A)$, then $\mathrm{aut}(A)$ would be separable, being the
norm-closure of the separable space $\mathrm{inn}(A)$; and by the theorem
in Section 3 of {cite}`Elliott1977`, a separable C*-algebra whose space
of derivations is separable has only inner derivations.

:::{prf:lemma} Lemma 6.2 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-phantom-derivation-order-1

Let $A$ be a separable *unital*
C*-algebra. Then:

1. the norm-closure $\mathrm{Ph}^{1}\mathrm{aut}(A)$ of $\mathrm{inn}(A)$
   in $\mathrm{aut}(A)$ coincides with the set of *-derivations $\delta$ of $A$
   such that, for every $\varepsilon >0$, there exist $b\in A_{\mathrm{sa}}$
   and a sequence $\left( z_{n}\right)$ in $\mathrm{Ball}
   _{\varepsilon }\left( A_{\mathrm{sa}}\right)$ with $\mathrm{ad}\left(
   iz_{n}\right) \rightarrow \delta +\mathrm{ad}\left( ib\right)$ in the
   strong operator topology; in particular, $\mathrm{Ph}^{1}\mathrm{aut}(A)$ is
   a separable Banach space in which $\mathrm{inn}(A)$ is a Polish subspace;
2. the topology on $\mathrm{Ph}^{1}\mathrm{aut}(A)$ induced by
   the operator norm is the unique Polish group topology on $\mathrm{Ph}^{1}
   \mathrm{aut}\left( A\right)$ making the inclusion $\mathrm{Ph}^{1}
   \mathrm{aut}\left( A\right) \rightarrow \mathrm{aut}\left( A\right)$
   continuous, where $\mathrm{aut}\left( A\right)$ is endowed with the strong
   operator topology.
:::

:::{prf:proof}
(1) For $k\in \mathbb{N}$ let $V_{k}$ be the set of inner derivations of $A$ of
the form $\mathrm{ad}\left( ix\right)$ for some $x\in A_{\mathrm{sa}}$ with
$\left\Vert x\right\Vert \leq 2^{-(k+1)}$. Then $\left( V_{k}\right)$ is a
basis of zero neighbourhoods of $\mathrm{inn}(A)$. Furthermore, the closure $\overline{V}_{k}^{\mathrm{aut}(A)}$ of $V_{k}$ in $\mathrm{aut}(A)$ with
respect to the strong operator topology is contained in the closed ball
$\{\delta\in\mathrm{aut}(A):\|\delta\|\leq2^{-k}\}$. Denote by $X$ the
closure of $\mathrm{inn}(A)$ with respect to the topology induced by the
operator norm, and by $Y$ the set of *-derivations described in the
statement. Suppose that $\delta \in Y$. Then for every $\varepsilon >0$
there exist a sequence $\left( z_{n}\right)$ in $\mathrm{Ball}
_{\varepsilon }\left( A_{\mathrm{sa}}\right)$ and $b\in A_{\mathrm{sa}}$
such that $\delta +\mathrm{ad}\left( ib\right)$ is the limit of the
sequence $\left( \mathrm{ad}\left( iz_{n}\right) \right)$ in the strong
operator topology. In particular, this implies that $\left\Vert \delta +
\mathrm{ad}\left( ib\right) \right\Vert \leq 2\varepsilon$ and hence $\delta \in X$.

Conversely, suppose that $\delta \in X$. Fix $\varepsilon >0$. Then there
exists $b\in A_{\mathrm{sa}}$ such that $\left\Vert \delta +\mathrm{ad}
\left( ib\right) \right\Vert <\varepsilon$. Thus, by Theorem 8.6.5 of {cite}`Pedersen2018` and Lemma 8.6.12 of {cite}`Pedersen2018`,
there exists a sequence $\left( z_{n}\right)$ in $\mathrm{Ball}
_{\varepsilon }\left( A_{\mathrm{sa}}\right)$ such that $\delta +\mathrm{ad}
\left( ib\right)$ is the limit of $\left( \mathrm{ad}\left( iz_{n}\right)
\right)$ in the strong operator topology. Since $\varepsilon$ was
arbitrary, $\delta \in Y$. Thus $X=Y$. Finally, $X$ is separable, being the
norm-closure of the separable space $\mathrm{inn}(A)$, and $\mathrm{inn}(A)$
is a Polish subspace of $X$, since it is a separable Banach space whose
inclusion into $X$ is continuous.

(2) Suppose that $\tau$ is a Polish group topology on $\mathrm{Ph}^{1}
\mathrm{aut}\left( A\right)$ making the inclusion into $\mathrm{aut}\left(
A\right)$, endowed with the strong operator topology, continuous, and let $\tau _{0}$ be the operator norm topology. Both $\tau$ and $\tau _{0}$ are
Polish group topologies whose inclusions into the Hausdorff space $\mathrm{
aut}\left( A\right)$ with the strong operator topology are continuous.
Hence the diagonal

$$
\Gamma :=\left\{ \left( \delta ,\delta \right) :\delta \in \mathrm{Ph}^{1}
\mathrm{aut}\left( A\right) \right\}
$$

is closed in the product of $\mathrm{Ph}^{1}\mathrm{aut}\left( A\right)$
endowed with $\tau$ and the same group endowed with $\tau _{0}$. Thus $\Gamma$ is a Polish group, and its two coordinate projections are
continuous bijective homomorphisms onto the two Polish groups. By the
Lusin–Souslin theorem (Theorem 15.1 of {cite}`Kechris1995`), the
inverses of these projections are Borel. Therefore the identity map between
the two topologies is Borel in both directions. By Theorem 9.10 of {cite}`Kechris1995`, a Borel—hence Baire measurable—group
homomorphism between Polish groups is continuous, so $\tau =\tau _{0}$.
:::

The first phantom subgroup $\mathrm{Ph}^1\mathrm{aut}(A)$ is a separable Banach
space and $\mathrm{Ph}^1\mathrm{out}(A)$ is a phantom Banach space.
By Proposition 10.1 of {cite}`LupiniJEMS2026`, every successor
phantom subgroup $\mathrm{Ph}^\alpha\mathrm{aut}(A)$ is Banach.
At limit stages the canonical topology is Fréchet; being Banach
is not asserted there. The Fréchet assertion follows from
Theorem 9.3 of {cite}`LupiniJEMS2026`.

:::{prf:definition} Definition 6.3 of {cite}`LupiniDerivationLength2026`
:label: def-dal-derivation-length

Let $A$ be a separable unital
C*-algebra. The *derivation length* $\ell _{\mathrm{aut}}(A)\in \omega
_{1}^{\mathrm{Ph}}$ of $A$ is:

- $0$ if every *-derivation of $A$ is inner;
- $1+\alpha$ where $\alpha$ is the phantom length of $\mathrm{Ph}^{1}
  \mathrm{out}\left( A\right)$, if $A$ has outer derivations.
:::

One can recursively characterize the phantom derivations of order $\alpha$
as follows:

:::{prf:definition} Definition 6.4 of {cite}`LupiniDerivationLength2026`
:label: def-dal-derivations

Suppose that $A$ is a separable unital C*-algebra. We denote by $r$ an
element of $\left[ 0,\infty \right]$. A *-derivation $\delta$ of $A$ is:

1. $r$-phantom of order at least $1$ if, for every $\eta >0$, there
   exists $a\in A_{\mathrm{sa}}$ such that $\left\Vert a\right\Vert \leq r$ and
   $\left\Vert \delta +\mathrm{ad}\left( ia\right) \right\Vert \leq \eta$;
2. $r$-phantom of order at least $\beta +1$ for some $\beta \geq 1$ if,
   for every $\eta >0$, there exists $a\in A_{\mathrm{sa}}$ such that $\left\Vert a\right\Vert \leq r$ and $\delta +\mathrm{ad}\left( ia\right)$
   is $\eta$-phantom of order at least $\beta$;
3. $r$-phantom of order at least $\lambda$ for some limit ordinal $\lambda$ if it is $r$-phantom of order at least $\beta$ for every $1\leq
   \beta <\lambda$;
4. phantom of order at least $\alpha$ if and only if it is $\infty$
   -phantom of order at least $\alpha$.
:::

:::{prf:proposition} Section 6 of {cite}`LupiniDerivationLength2026`
:label: prop-dal-phantom-derivations

With the notation of [](#sec-dal-derivations), let $A$ be a separable
unital C*-algebra, let $1\leq\alpha<\omega_1$, and for $0<r<\infty$ let
$V_r=\{\mathrm{ad}(ia):a\in A_{\mathrm{sa}},\ \|a\|<r\}$.

1. A *-derivation of $A$ belongs to $\mathrm{Ph}^{\alpha}\mathrm{aut}(A)$ if
   and only if it is $\infty$-phantom of order at least $\alpha$ in the sense of
   {prf:ref}`def-dal-derivations`.
2. For $0<r<s<\infty$, the closure of $V_r$ in $\mathrm{Ph}^{\alpha}\mathrm{aut}(A)$,
   with its Polish group topology, is contained in the set of $r$-phantom
   derivations of order at least $\alpha$, and this set is contained in the
   closure of $V_s$ in $\mathrm{Ph}^{\alpha}\mathrm{aut}(A)$.
:::

:::{prf:proof}
(Added for the encyclopaedia.) Write $G=\mathrm{Ph}^{1}\mathrm{aut}(A)$, with
the operator norm, and $N=\mathrm{inn}(A)$, with its intrinsic norm $q$. By
{prf:ref}`lem-dal-phantom-derivation-order-1`, $G$ is a separable Banach space,
and $N$ is a Polish subgroup of $G$, dense in it. For $\xi<\omega_1$ write
$G_\xi=\mathrm{Ph}^{1+\xi}\mathrm{aut}(A)$, so that
$G_\xi/N=\mathrm{Ph}^{\xi}(G/N)$ and $G_0=G$, and write $\overline{X}^{\,\xi}$
for the closure of a set $X$ in $G_\xi$ with its Polish group topology. By the
construction recalled in [](#sec-dal-tsi)
(Theorem 2.1 and Lemma 2.3 of {cite}`Solecki1999`), the groups $G_\xi$ are the
Solecki subgroups of $N$ in $G$ ({prf:ref}`def-cc-solecki-subgroups`).
The sets $V_r$, for $r>0$, are the open balls of $q$: $q(\mathrm{ad}(ia))<r$ if
and only if $\mathrm{ad}(ia)=\mathrm{ad}(ia')$ for some $a'\in A_{\mathrm{sa}}$
with $\|a'\|<r$. They form a basis of neighbourhoods of $0$ in $N$, so, as $N$ is
abelian, for every $\xi<\omega_1$:

- (S1) $G_{\xi+1}=\bigcap_{r>0}\bigl(N+\overline{V_r}^{\,\xi}\bigr)$;
- (S2) the sets $\overline{V_r}^{\,\xi}\cap G_{\xi+1}$, for $r>0$, form a basis
  of neighbourhoods of $0$ in $G_{\xi+1}$
  (Claim 2 in the proof of Lemma 2.3 of {cite}`Solecki1999`);
- (S3) for a limit ordinal $\lambda$, $G_\lambda=\bigcap_{\xi<\lambda}G_\xi$,
  with the coarsest topology that makes the inclusions into the groups $G_\xi$
  continuous (Theorem 2.1 and its proof of {cite}`Solecki1999`);

and the inclusion of $G_\eta$ in $G_\xi$ is continuous whenever $\xi\leq\eta$.

For $0<r<\infty$ let $B_r=\{\mathrm{ad}(ia):a\in A_{\mathrm{sa}},\ \|a\|\leq r\}$,
and let $B_\infty=N$. Then $B_r=-B_r$, and $V_r\subseteq B_r\subseteq V_s$ for
$r<s$. Let $P_\beta(r)$ be the set of $r$-phantom derivations of order at least
$\beta$. By {prf:ref}`def-dal-derivations`, $P_1(r)$ is the closure of
$B_r$ in $\mathrm{aut}(A)$ for the operator norm,
$P_{\beta+1}(r)=\bigcap_{\eta>0}\bigl(B_r+P_\beta(\eta)\bigr)$ for $\beta\geq1$,
and $P_\lambda(r)=\bigcap_{1\leq\beta<\lambda}P_\beta(r)$ for a limit ordinal
$\lambda$. We show by induction on $\xi<\omega_1$ that

$$
\overline{V_r}^{\,\xi}\subseteq P_{1+\xi}(r)\subseteq\overline{V_s}^{\,\xi}
\quad(0<r<s<\infty)
\qquad\text{and}\qquad
P_{1+\xi}(\infty)=G_\xi;
$$

since $\mathrm{Ph}^{1+\xi}\mathrm{aut}(A)=G_\xi$, this is the proposition.

For $\xi=0$: $G$ is closed in $\mathrm{aut}(A)$ for the operator norm, which
gives its topology, so $P_1(r)=\overline{B_r}^{\,0}$, which lies between
$\overline{V_r}^{\,0}$ and $\overline{V_s}^{\,0}$; and
$P_1(\infty)=\overline{N}^{\,0}=G_0$, as $N$ is dense in $G$.

Suppose that the claims hold for $\xi$, and let $\beta=1+\xi$, so that
$\beta+1=1+(\xi+1)$. By the claims for $\xi$, each of the sets $P_\beta(\eta)$
contains $\overline{V_\eta}^{\,\xi}$ and is contained in
$\overline{V_{2\eta}}^{\,\xi}$, so

$$
P_{\beta+1}(r)=\bigcap_{\eta>0}\bigl(B_r+\overline{V_\eta}^{\,\xi}\bigr)
\qquad(0<r\leq\infty).
$$

For $r=\infty$, this is $G_{\xi+1}$ by (S1). Let $0<r<s<\infty$. If
$x\in\overline{V_r}^{\,\xi+1}$ and $\eta>0$, then by (S2) there is
$v\in V_r\subseteq B_r$ with $x-v\in\overline{V_\eta}^{\,\xi}$, the sets
$\overline{V_\eta}^{\,\xi}$ being symmetric; so $x\in P_{\beta+1}(r)$.
Conversely, let $x\in P_{\beta+1}(r)$. Then $x\in G_{\xi+1}$ by (S1), as
$B_r\subseteq N$, and for every $\eta>0$ there is $b\in B_r\subseteq V_s$ with
$x-b\in\overline{V_\eta}^{\,\xi}\cap G_{\xi+1}$; by (S2), every neighbourhood
of $x$ in $G_{\xi+1}$ meets $V_s$, so $x\in\overline{V_s}^{\,\xi+1}$.

Let $\lambda$ be a limit ordinal, and suppose that the claims hold for every
$\xi<\lambda$; then $1+\lambda=\lambda$, and $1+\xi$ runs over $[1,\lambda)$
as $\xi$ runs over $[0,\lambda)$. By (S3) and the continuity of the inclusions,
the sets $U\cap G_\lambda$, with $U$ a neighbourhood of $0$ in some $G_\xi$ with
$\xi<\lambda$, form a basis of neighbourhoods of $0$ in $G_\lambda$; hence
$\overline{X}^{\,\lambda}=\bigcap_{\xi<\lambda}\overline{X}^{\,\xi}$ for every
$X\subseteq N$. So

$$
\overline{V_r}^{\,\lambda}=\bigcap_{\xi<\lambda}\overline{V_r}^{\,\xi}
\subseteq\bigcap_{\xi<\lambda}P_{1+\xi}(r)=P_\lambda(r)
\subseteq\bigcap_{\xi<\lambda}\overline{V_s}^{\,\xi}=\overline{V_s}^{\,\lambda},
$$

and $P_\lambda(\infty)=\bigcap_{\xi<\lambda}G_\xi=G_\lambda$ by (S3).
:::

(sec-dal-vn-corona)=
### The von Neumann corona

The next two subsections give a concrete model of $\mathrm{Ph}^{1}\mathrm{out}
(A)$ and, later, of $\mathrm{Ph}^{1}\mathrm{Out}(A)$, in terms of the
enveloping von Neumann algebra. They are not used in the sequel: the
comparison in [](#sec-dal-comparison) rests instead on the scalar
models of [](#sec-dal-scalar-presentations), which are built
over the primitive spectrum and are better adapted to the coboundary
calculus. We record them because they are the shortest description of the
two first phantom covers, and because they show that the covers do not
depend on the chosen faithful representation.

Suppose now that $A\subseteq B\left( H\right)$ is a concrete separable
unital C*-algebra with centre $ZA$. Let $M$ be the $\sigma$-weak closure of
$A$ in $B\left( H\right)$, and $ZM$ be its centre. We define the
*reduced* versions

$$
\rho A:=A_{\mathrm{sa}}/ZA_{\mathrm{sa}}
$$

and

$$
\rho M:=M_{\mathrm{sa}}/ZM_{\mathrm{sa}}
$$

of $A$ and $M$, respectively. We can identify $\rho A$ with a subspace of $\rho M$, and let $\delta A$ be the norm-closure of $\rho A$ in $\rho M$. We
can thus consider the phantom Banach space

$$
\partial A:=\delta A/\rho A\text{.}
$$

:::{prf:lemma} Lemma 6.5 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-vn-corona

Let $A\subseteq B\left( H\right)$ be a concrete
separable unital C*-algebra. The continuous linear map

$$
L:\delta A\rightarrow \mathrm{Ph}^{1}\mathrm{aut}(A)
$$

$$
x\mapsto \mathrm{ad}\left( ix\right)
$$

induces an iso-airomorphism

$$
\partial A\rightarrow \mathrm{Ph}^{1}\mathrm{out}(A)
$$

and, in particular,

$$
\ell _{\mathrm{Ph}}\left( \partial A\right) =\ell _{\mathrm{Ph}}\left(
\mathrm{Ph}^{1}\mathrm{out}(A)\right) \text{.}
$$
:::

:::{prf:proof}
For $x\in M_{\mathrm{sa}}$, regard $\mathrm{ad}(ix)|_A$ initially as
an operator from $A$ to $M$. The von Neumann algebra norm formula (Corollary, p. 148 of {cite}`Zsido1973`) and Kaplansky density
(I.9.1.3 of {cite}`Blackadar2006`) give

$$
\|\mathrm{ad}(ix)|_A\|_{L(A,M)}
=2\operatorname{dist}(x,ZM_{\mathrm{sa}}).
$$

Thus restriction of this map to $\rho A$ is a bounded-below linear
map onto $\mathrm{inn}(A)$, where both sides here carry their respective
operator norms. It extends to an isomorphism from the closure
$\delta A$ onto the operator-norm closure of $\mathrm{inn}(A)$.
To see that its values are derivations into $A$, take a sequence
from $\rho A$ converging to a given class in $\delta A$. The
corresponding commutators converge in $L(A,M)$; since $A$ is
norm-closed in $M$, their limit takes values in $A$ and satisfies
the *-derivation identities. Hence the image is precisely
$\mathrm{Ph}^1\mathrm{aut}(A)$.

On the denominators, the restriction of $L$ also respects the
intrinsic quotient Banach topologies, since both $\rho A$ and
$\mathrm{inn}(A)$ are quotients of $A_{\mathrm{sa}}$ by
$ZA_{\mathrm{sa}}$. Consequently $L$ and $L^{-1}$ are continuous
homomorphism lifts of the induced bijection and its inverse.
This is an iso-airomorphism, and the equality of phantom lengths
follows from [](#sec-dal-homomorphisms).
:::

(sec-dal-multipliers)=
### Multipliers

Suppose now that $A$ is a (not necessarily unital) separable C*-algebra. Let
$M(A)$ be the *multiplier algebra* of $A$ (Section II.7.3 of {cite}`Blackadar2006`). Then $\mathrm{Ball}\left( M(A)\right)$
is a Polish space with respect to the *strict topology*, generated by
the seminorms

$$
\nu _{a}\left( x\right) :=\left\Vert xa\right\Vert +\left\Vert ax\right\Vert
$$

for $a\in A$.

Derivations and *-derivations on $A$ are defined as in the unital case (
Section 8.6 of {cite}`Pedersen2018`). In this case, one defines the space $\mathrm{inn}(M(A))$ of *-derivations of $A$ of the form $\mathrm{ad}\left(
ix\right)$ for $x\in M(A)_{\mathrm{sa}}$. Two *-derivations $\delta ,\delta
^{\prime }$ of $A$ are *multiplier equivalent* if $\delta ^{\prime
}-\delta \in \mathrm{inn}(M(A))$.

The operator norm $\left\Vert \delta \right\Vert$ of a *-derivation of $A$
is equal to its spectral radius (Theorem 8.6.5 of {cite}`Pedersen2018`)
. The corresponding implementation statement also holds when $A$ is not
unital. Indeed, let $\widetilde{A}$ be the unitization of $A$ (and take $\widetilde{A}=A$ when $A$ is unital), and extend $\delta$ to $\widetilde{A}$
by setting $\delta(1)=0$. If $M$ contains $A$ as a $w^{\ast }$-dense
subalgebra, the inclusion of $A$ in $M$ extends to a unital representation
of $\widetilde{A}$ whose weak closure is still $M$. Applying Theorem
3.1 of {cite}`KadisonLanceRingrose1967` to this unitization shows that $\delta$ is $\sigma$-weakly continuous and extends to a *-derivation of $M$.
Furthermore, there exists a *unique* $a\in M_{\mathrm{sa}}$ with $\delta =\mathrm{ad}\left( ia\right)$ and such that for every central
projection $p$ of $M$,

$$
\left\Vert pa\right\Vert =\frac{1}{2}\left\Vert \delta |_{pM}\right\Vert
\text{.}
$$

:::{prf:proposition} Proposition 6.6 of {cite}`LupiniDerivationLength2026`
:label: prop-dal-multiplier-equivalence-derivations-analytic

Let $A$ be a
separable C*-algebra. For every $n\in \mathbb{N}$, the relation of
multiplier equivalence on the closed ball $n\mathrm{Ball}(\mathrm{
aut}(A))$ is analytic.
:::

:::{prf:proof}
Fix $n,m\in \mathbb{N}$. The space $n\mathrm{Ball}(\mathrm{aut}(A))$
, with the strong operator topology, is Polish: it is a closed subspace of
the norm-$n$ ball of bounded linear maps from $A$ to $A$, endowed with the
topology of pointwise convergence. The space $m\mathrm{Ball}(M(A)_{
\mathrm{sa}})$ is Polish in the strict topology. Define

$$
\begin{aligned}
R_{n,m}:=\{&(\delta ,\delta ^{\prime },x)\in n\mathrm{Ball}(\mathrm{
aut}(A))^{2}\times m\mathrm{Ball}(M(A)_{\mathrm{sa}}): \\
&\delta ^{\prime }-\delta =\mathrm{ad}(ix)\}.
\end{aligned}
$$

Fix a dense sequence $(a_{k})$ in $A$. Since all the maps under
consideration are bounded, membership in $R_{n,m}$ is equivalent to

$$
\delta ^{\prime }(a_{k})-\delta (a_{k})=i[x,a_{k}] \quad\text{for every }
k\in \mathbb{N}.
$$

The evaluation maps on $n\mathrm{Ball}(\mathrm{aut}(A))$ are
continuous, while on the bounded multiplier ball the maps $x\mapsto xa_{k}$
and $x\mapsto a_{k}x$ are strict-to-norm continuous. Hence $R_{n,m}$ is
closed. Finally, multiplier equivalence on $n\mathrm{Ball}(\mathrm{
aut}(A))$ is the analytic set

$$
\bigcup_{m\in \mathbb{N}}\mathrm{proj}_{1,2}(R_{n,m}),
$$

which concludes the proof.
:::

(sec-dal-automorphism)=
## Automorphism length

We now recall the definition of the *automorphism length* of a
separable unital C*-algebra $A$ used in work in preparation by Bergfalk,
Lupini, and Panagiotopoulos {cite}`BergfalkLupiniPanagiotopoulos2026`. This measures
the complexity of describing the group of automorphisms of $A$ modulo inner
ones.

(sec-dal-automorphisms)=
### Automorphisms

Let $A$ be a separable C*-algebra, and let $M(A)$ be its multiplier algebra.
We write $U(A):=U(M(A))$ for the unitary group of $M(A)$, consistently with
the notation of [](#sec-dal-banach-lie) when $A$ is unital. On the
bounded set $\mathrm{Ball}(M(A))$, multiplication is jointly continuous in
the strict topology, and the involution is strictly continuous. Consequently,

$$
U(A)=\left\{u\in \mathrm{Ball}(M(A)):u^{\ast }u=uu^{\ast }=1\right\}
$$

is strictly closed in $\mathrm{Ball}(M(A))$. It is therefore a Polish group
in the strict topology.

From now on, and unless the contrary is stated explicitly, $\mathrm{Aut}(A)$
carries the topology of *pointwise convergence*, for which it is a
Polish group; the uniform topology of [](#sec-dal-cstar-lie) is used only on $\mathrm{Ph}^{1}\mathrm{Aut}(A)$ and
its canonical subgroups. In particular every assertion below of the form
“$\mathrm{Inn}(A)$ belongs to $\Gamma (\mathrm{Aut}(A))$
” refers to the pointwise topology. The normal subgroup

$$
\mathrm{Inn}(A)=\left\{ \mathrm{Ad}\left( u\right) :u\in U(A)\right\}
$$

of *inner* automorphisms is a Polish subgroup in the sense of [](#sec-dal-phantom). Indeed, the kernel of the continuous homomorphism

$$
u\mapsto \mathrm{Ad}\left( u\right) \text{.}
$$

is closed in $U(A)$, so $U(A)/\ker(\mathrm{Ad})$ is a Polish group. The
induced homomorphism from this quotient into $\mathrm{Aut}(A)$ is continuous
and injective, with image $\mathrm{Inn}(A)$. In particular, $\mathrm{Inn}(A)$
is Borel in $\mathrm{Aut}(A)$ by the Lusin–Souslin theorem (Theorem
15.1 of {cite}`Kechris1995`). We define the group with a Polish cover

$$
\mathrm{Out}(A):=\frac{\mathrm{Aut}(A)}{\mathrm{Inn}(A)}\text{.}
$$

We have the corresponding phantom subgroups

$$
\mathrm{Ph}^{\alpha }\mathrm{Out}(A)=\frac{\mathrm{Ph}^{\alpha }\mathrm{
\mathrm{Aut}}(A)}{\mathrm{Inn}(A)}
$$

for $\alpha <\omega _{1}$. The elements of $\mathrm{Ph}^{\alpha }\mathrm{Aut
}(A)$ are called phantom automorphisms of order at least $\alpha$. In
particular, $\mathrm{Ph}^{0}\mathrm{Aut}(A)$ is the closure of $\mathrm{Inn}(A)$ within $\mathrm{Aut}(A)$ with respect to the
topology of pointwise convergence. The elements of $\mathrm{Ph}^{0}\mathrm{
\mathrm{Aut}}(A)$ are also called *approximately inner* automorphisms.

:::{prf:definition} Corollary 8.5 of {cite}`LupiniDerivationLength2026`
:label: def-dal-automorphism-length

Let $A$ be a separable C*-algebra. The *automorphism length* $\ell _{
\mathrm{Aut}}(A)\in \omega _{1}^{\mathrm{Ph}}$ of $A$ is the phantom length
of $\mathrm{Out}(A)$.
:::

A *unital* separable C*-algebra has automorphism length zero if and
only if every central sequence is trivial or, equivalently, if and only if
it has continuous trace; see Theorem 2.4 of {cite}`AkemannPedersen1979` and
{prf:ref}`thm-dal-outer-unital` below. The following is the analogue for
automorphisms of {prf:ref}`lem-dal-phantom-derivation-order-1`.

:::{prf:lemma} Lemma 7.2 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-phantom-automorphism-1

Let $A$ be a separable *unital*\
C*-algebra. Then:

1. $\mathrm{Ph}^{1}\mathrm{Aut}(A)$ is the closure of $\mathrm{Inn}(A)$
   in the uniform topology;
2. the Polish group topology on $\mathrm{Ph}^{1}\mathrm{Aut}(A)$ is the
   uniform topology.
:::

:::{prf:proof}
For $k\in \mathbb{N}$ let $V_{k}$ be the set of inner automorphisms $\beta$ of
$A$ such that $\beta =\mathrm{Ad}\left( u\right)$ for some $u\in U(A)$ with
$\left\Vert u-1\right\Vert \leq 2^{-(k+1)}$. Then $\left( V_{k}\right)$ is
a basis of identity neighbourhoods of $\mathrm{Inn}(A)$. Furthermore, the
closure $\overline{V}_{k}^{\mathrm{Aut}(A)}$ of $V_{k}$ in $\mathrm{
Aut}(A)$ is contained in the set of automorphisms $\beta$ of $A$
such that $\left\Vert \beta -\mathrm{id}_{A} \right\Vert \leq 2^{-k}$.
Denote by $H$ the closure of $\mathrm{Inn}(A)$ in the uniform topology. Let
$\left( u_{n}\right) _{n\in \mathbb{N}}$ be a dense sequence in $U(A)$. Then we have that $\alpha \in H$ if and only if for every $k\in \mathbb{N}$ there exists $n\in \mathbb{N}$ such that $\left\Vert \alpha -\mathrm{Ad
}\left( u_{n}\right) \right\Vert \leq 2^{-k}$. This shows that $H$ is $\boldsymbol{\Pi }_{3}^{0}$ in $\mathrm{Aut}(A)$.

We next record that $H$ is a *Polish subgroup* of $\mathrm{Aut}(A)$; the
argument is independent of the rest of the proof. The uniform metric on
$\mathrm{Aut}(A)$ is complete: a uniform Cauchy sequence of automorphisms and
the sequence of their inverses both converge uniformly, and the two limits
are mutually inverse *-homomorphisms. Its restriction to the uniformly closed
subgroup $H$ is therefore complete, and $H$ is separable, being the uniform
closure of the continuous image of the separable group $U(A)$. Thus the
uniform topology makes $H$ a Polish group whose inclusion into the pointwise Polish
group $\mathrm{Aut}(A)$ is continuous.

Since $\Gamma _{1}=\boldsymbol{\Pi }_{3}^{0}$, the two preceding paragraphs
and the minimality of $\mathrm{Ph}^{1}\mathrm{Aut}(A)$ among the Polish
subgroups of Borel class at most $1$ containing $\mathrm{Inn}(A)$ give $\mathrm{Ph}^{1}\mathrm{Aut}(A)\subseteq H$. Conversely, suppose
that $\alpha \in H$. Fix $\varepsilon >0$. Let $\xi >0$ be such that for
every $\lambda \in \mathbb{C}$ with $\left\vert \lambda \right\vert \leq \xi$ one has that $\left\vert \exp \left( i\lambda \right) -1\right\vert \leq
\varepsilon$. Let also $\eta \in (0,1)$ be such that

$$
-\log(1-\eta)=\log\frac{1}{1-\eta}<\xi \text{.}
$$

Then there exists $u\in U(A)$ such that $\left\Vert \mathrm{id}_{A}-\mathrm{
Ad}\left( u\right) \circ \alpha \right\Vert <\eta$. Thus, by Theorem
8.7.7 of {cite}`Pedersen2018`,

$$
\delta :=\mathrm{Log}\left( \mathrm{Ad}\left( u\right) \circ \alpha \right)
$$

is a *-derivation of $A$, which satisfies

$$
\mathrm{Ad}\left( u\right) \circ \alpha =\exp \left( \delta \right) \text{.}
$$

By the choice of $\eta$, $\left\Vert \delta \right\Vert <\xi$. Indeed,

$$
\left\Vert \delta \right\Vert =\left\Vert \mathrm{Log}\left( \mathrm{Ad}
\left( u\right) \circ \alpha \right) \right\Vert \leq \sum_{n\geq 1}\frac{
\left\Vert \mathrm{Ad}\left( u\right) \circ \alpha -\mathrm{id}
_{A}\right\Vert ^{n}}{n}\leq \sum_{n\geq 1}\frac{\eta ^{n}}{n}=-\log \left(
1-\eta \right) <\xi \text{.}
$$

Setting

$$
\beta _{t}:=\exp \left( t\delta \right)
$$

for $t\in \mathbb{R}$ produces a uniformly continuous one-parameter group of
automorphisms $\left( \beta _{t}\right) _{t\in \mathbb{R}}$ of $A$ (
Chapter 8 of {cite}`Pedersen2018`). By Proposition 8.6.14 of {cite}`Pedersen2018`, there exists a sequence $\left( v^{(n) }\right)
_{n\in \mathbb{N}}$ of uniformly continuous representations $(v_{t}^{(n)})_{t\in \mathbb{R}}$ with values in $U(A)$ such that,

$$
(\mathrm{Ad}(v_{t}^{(n)}))_{n\in \mathbb{N}}
$$

converges to $\beta _{t}$ in $\mathrm{Aut}(A)$ for every $t\in
\mathbb{R}$, uniformly on compact subsets of $\mathbb{R}$. In particular,

$$
(\mathrm{Ad}(v_{1}^{(n)}))_{n\in \mathbb{N}}
$$

converges to $\mathrm{Ad}\left( u\right) \circ \alpha$ in $\mathrm{
Aut}(A)$. The proofs of Proposition 8.6.14 of {cite}`Pedersen2018`,
Lemma 8.6.12 of {cite}`Pedersen2018`, and Theorem 8.6.5 of {cite}`Pedersen2018`, show that in fact

$$
v_{1}^{(n)}=\exp(ih^{(n)})
$$

for some $h^{(n)}\in A_{\mathrm{sa}}$ with

$$
\Vert h^{(n)}\Vert \leq \left\Vert \delta \right\Vert <\xi \text{.}
$$

Thus, by the choice of $\xi$ we have that the norm-distance between $v_{1}^{(n)}$ and $1$ is at most $\varepsilon$. Since $\varepsilon$ was
arbitrary, this proves (1).

Part (2) now follows: by the paragraph above, the uniform topology
makes $H=\mathrm{Ph}^{1}\mathrm{Aut}(A)$ a Polish group whose inclusion into
$\mathrm{Aut}(A)$ is continuous, and by uniqueness of the Polish subgroup
topology this is the canonical topology on $\mathrm{Ph}^1\mathrm{Aut}(A)$.
:::

(sec-dal-the-unitary-corona)=
### The unitary corona

This is the automorphism counterpart of [](#sec-dal-vn-corona);
as there, it is recorded for orientation and is not used later.

Let $A$ be a separable unital C*-algebra, realised as a C*-subalgebra of $B\left( H\right)$. As before, define $M$ to be the $\sigma$-weak closure
of $A$ in $B\left( H\right)$. Define $ZU(A)$ to be the centre of $U(A)$,
which is equal to $U(A)\cap ZM=U(ZA)$. Define

$$
\rho U(A):=U(A)/ZU(A)
$$

and

$$
\rho U(M):=U(M)/ZU(M)\text{,}
$$

both endowed with the quotient topology induced by the norm topology. We can
identify $\rho U(A)$ with a subgroup of $\rho U(M)$. Let

$$
\delta U(A)\subseteq \rho U(M)
$$

be the norm-closure of $\rho U(A)$, which is a Polish group, and consider
the group with a Polish cover

$$
\partial U(A):=\frac{\delta U(A)}{\rho U(A)}\text{.}
$$

For $u\in U(M)$ and $X\subseteq M$ we define

$$
d\left( u,X\right) =\inf_{x\in X}\left\Vert u-x\right\Vert \text{.}
$$

Note that, if $B$ is a unital C*-algebra and $u\in U(B)$, then

$$
d\left( u,ZB\right) \leq d\left( u,U(ZB)\right) \leq 2d\left( u,ZB\right)
\text{;}
$$

see Lemma 5.1 of {cite}`KadisonLanceRingrose1967`. We will use this for $B=A$
and for $B=M$.

:::{prf:proposition} Proposition 7.3 of {cite}`LupiniDerivationLength2026`
:label: prop-dal-unitary-corona

Let $A\subseteq B\left( H\right)$ be a
concrete separable unital C*-algebra, and denote by $M$ its $w^{\ast }$-closure. The
continuous homomorphism

$$
\Theta :\delta U(A)\rightarrow \mathrm{Ph}^{1}\mathrm{Aut}(A)
$$

$$
u\mapsto \mathrm{Ad}\left( u\right)
$$

induces an iso-airomorphism

$$
\partial U(A)\rightarrow \mathrm{Ph}^{1}\mathrm{Out}(A)
$$

and, in particular,

$$
\ell _{\mathrm{Ph}}\left( \partial U(A)\right) =\ell _{\mathrm{Ph}}\left(
\mathrm{Ph}^{1}\mathrm{Out}(A)\right) \text{.}
$$
:::

:::{prf:proof}
Choose a representative $u\in U(M)$ of a class in $\delta U(A)$.
Then for every $\varepsilon >0$ there exist $w\in
ZU(M)$ and $v\in U(A)$ such that $\left\Vert u-vw\right\Vert <\varepsilon$
. Thus, we have that $\left\Vert \mathrm{Ad}\left( u\right) -\mathrm{Ad}
\left( v\right) \right\Vert \leq 2\varepsilon$ and $\mathrm{Ad}\left(
u\right) \in \mathrm{Ph}^{1}\mathrm{Aut}(A)$. The kernel of $\mathrm{Ad}$ on $U(M)$ is $ZU(M)$, so $\Theta$ is injective, and clearly $\Theta [\rho U(A)]=\mathrm{Inn}(A)$.

It remains to prove that $\Theta$ is surjective. If $\alpha \in \mathrm{Ph}
^{1}\mathrm{Aut}(A)$, choose $u\in U(A)$ such that $\left\Vert \mathrm{Ad}
\left( u\right) \circ \alpha -\mathrm{id}_{A} \right\Vert <2$. By
Theorem 8.7.7 of {cite}`Pedersen2018`, $\mathrm{Ad}\left( u\right) \circ
\alpha =\exp \left( \delta \right)$ for some *-derivation $\delta$ of $A$.
As recalled at the beginning of [](#sec-dal-derivation), $\delta$
extends to a $\sigma$-weakly continuous derivation of $M$, and
Theorem 3.1 of {cite}`KadisonLanceRingrose1967` provides $a\in M_{\mathrm{sa}}$ with $\delta =\mathrm{ad}\left( ia\right)$. Since $\exp \left( \mathrm{ad}\left(
ia\right) \right) =\mathrm{Ad}\left( \exp \left( ia\right) \right)$, the
unitary $w:=\exp \left( ia\right) \in U(M)$ satisfies $\mathrm{Ad}\left(
u\right) \circ \alpha =\mathrm{Ad}\left( w\right)$.

We claim that $wZU(M)\in \delta U(A)$. Fix $\varepsilon >0$. Since $\mathrm{
Ad}\left( w\right) \in \mathrm{Ph}^{1}\mathrm{Aut}(A)$, there
exists $v\in U(A)$ such that $\left\Vert \mathrm{Ad}\left( w\right) -\mathrm{
Ad}\left( v\right) \right\Vert <\varepsilon /2$. Set $x:=v^{\ast }w\in U(M)$
. Since

$$
\mathrm{Ad}\left( x\right) -\mathrm{id}_{A} =\mathrm{Ad}\left( v^{\ast
}\right) \circ \left( \mathrm{Ad}\left( w\right) -\mathrm{Ad}\left( v\right)
\right)
$$

and $\mathrm{Ad}\left( v^{\ast }\right)$ is isometric, we obtain that

$$
\sup_{a\in \mathrm{Ball}\left( A\right) }\left\Vert
xa-ax\right\Vert =\left\Vert \mathrm{Ad}\left( x\right) -\mathrm{id}_{A}
\right\Vert =\left\Vert \mathrm{Ad}\left( w\right) -\mathrm{Ad}\left(
v\right) \right\Vert <\varepsilon /2\text{,}
$$

where the first equality holds since $\left\Vert xax^{\ast }-a\right\Vert
=\left\Vert xa-ax\right\Vert$ for every $a\in A$. By the Kaplansky Density
Theorem (I.9.1.3 of {cite}`Blackadar2006`), the left-hand side is equal
to the norm of $\mathrm{ad}\left( x\right)$ regarded as a derivation of $M$
. Hence, by the formula for the norm of a derivation on a von Neumann algebra (Corollary, p. 148 of {cite}`Zsido1973`),

$$
2d\left( x,ZM\right) =\left\Vert \mathrm{ad}\left( x\right) \right\Vert <
\varepsilon /2\text{.}
$$

By the inequality above applied to $B=M$, this gives $d\left( x,ZU(M)\right)
\leq 2d\left( x,ZM\right) <\varepsilon /2$, and hence there exists $z\in
ZU(M)$ such that

$$
\left\Vert w-vz\right\Vert =\left\Vert x-z\right\Vert <\varepsilon \text{.}
$$

As $\varepsilon >0$ was arbitrary, this shows that $wZU(M)$ belongs to the
norm-closure $\delta U(A)$ of $\rho U(A)$. Hence $u^{\ast }wZU(M)\in \delta
U(A)$ and $\Theta (u^{\ast }wZU(M))=\alpha$, proving surjectivity. Since $\Theta$ is a continuous bijective homomorphism between Polish groups, its
inverse is continuous. Thus $\Theta$ and $\Theta ^{-1}$ are continuous
homomorphism lifts of the induced bijection and its inverse. The induced map
is therefore an iso-airomorphism, and the equality of phantom lengths
follows from [](#sec-dal-homomorphisms).
:::

(sec-dal-phantom-length-one)=
### Phantom length one

Let $A$ be a C*-algebra. If a *-derivation $\delta$ is of the form $\mathrm{
ad}\left( a\right)$ for some $a\in iM\left( A\right) _{\mathrm{sa}}$, then

$$
\exp \left( \delta \right) =\mathrm{Ad}\left( \exp \left( a\right) \right)
$$

is an inner automorphism of $A$. The converse holds in certain cases.

:::{prf:proposition} Proposition 7.4 of {cite}`LupiniDerivationLength2026`
:label: prop-dal-derivation-automorphism

Let $A\subseteq B\left( H\right)$
be a concrete C*-algebra acting nondegenerately, and let $M$ be its $w^{\ast
}$-closure. Suppose that the centre $ZM$ of $M$ is contained in $M(A)$. Then
a *-derivation $\delta$ of $A$ satisfying $\left\Vert \delta \right\Vert
<2\pi$ is of the form $\mathrm{ad}\left( a\right)$ for some $a\in iM\left(
A\right) _{\mathrm{sa}}$ if and only if $\exp\left( \delta \right)$ is an inner automorphism.
:::

:::{prf:proof}
The proof is similar to that of Theorem 4.6 of {cite}`KadisonLanceRingrose1967`
. Let $U(A)$ be the unitary group of $M(A)$. Let $\delta$ be a *-derivation
of $A$ such that $\exp\left( \delta \right)$ is an inner
automorphism. Since $\left\Vert \delta \right\Vert <2\pi$, there exists a
self-adjoint element $b$ of $M$ such that $\delta =\mathrm{ad}\left(
ib\right)$ and $\left\Vert b\right\Vert <\pi$, whence $\exp \left( \delta
\right) =\mathrm{Ad}\left( \exp \left( ib\right) \right)$. If $\exp \left(
\delta \right)$ is inner, there exists a unitary multiplier $u$ of $A$ such
that $\exp \left( \delta \right) =\mathrm{Ad}\left( u\right)$. This shows
that

$$
z:=\exp\left( ib\right) u^{\ast }
$$

belongs to $U\left( ZM\right) \subseteq U(A)$. Thus,

$$
\exp \left( ib\right) \in U(A)\text{.}
$$

Since $\left\Vert b\right\Vert <\pi$ we have that $-1$ does not belong to
the spectrum of $\exp \left( ib\right)$. Hence, by continuous functional
calculus we have $b\in M(A)$, concluding the proof. The other implication is
obvious.
:::

:::{prf:corollary} Corollary 7.5 of {cite}`LupiniDerivationLength2026`
:label: cor-dal-primitive-small-derivations

Let $A$ be a separable *primitive* C*-algebra. Then a *-derivation $\delta$ of $A$ satisfying $\left\Vert \delta \right\Vert <2\pi$ is of the
form $\mathrm{ad}\left( a\right)$ for some $a\in iM\left( A\right) _{
\mathrm{sa}}$ if and only if $\exp\left( \delta \right)$ is inner.
:::

:::{prf:proof}
(Added for the encyclopaedia.) Since $A$ is primitive, it has a faithful
irreducible representation on a Hilbert space $H$, which is nondegenerate.
By the bicommutant theorem, the $w^{\ast }$-closure $M$ of $A\subseteq B(H)$ is
$B(H)$, whose centre $\mathbb{C}1$ is contained in $M(A)$. Thus {prf:ref}`prop-dal-derivation-automorphism` applies.
:::

From Theorem 5.3 and Corollary 5.5 of {cite}`KadisonLanceRingrose1967` one has
the following:

:::{prf:proposition} Proposition 7.6 of {cite}`LupiniDerivationLength2026`
:label: prop-dal-klr

Let $A$ be a separable *unital* C*-algebra.

1. $\ell _{\mathrm{Aut}}\left( A\right) \leq 1\Leftrightarrow \ell _{
   \mathrm{aut}}\left( A\right) \leq 1$;
2. if $A\subseteq B\left( H\right)$ acts nondegenerately, has $w^{\ast }$
   -closure $M$, and the centre $ZM$ of $M$ is contained in $A$, then $\ell _{
   \mathrm{aut}}\left( A\right) \leq 1$.
:::

:::{prf:proof}
(1) is the content of the equivalence of (i) and (iv) in Theorem 5.3 of {cite}`KadisonLanceRingrose1967`.

(2) follows from Corollary 5.5 of {cite}`KadisonLanceRingrose1967`.
:::

(sec-dal-from-derivations-to-automorphisms)=
### The exponential pseudomorphism

Let $A$ be a separable unital C*-algebra. We now construct a pseudomorphism $\mathrm{Ph}^{1}\mathrm{out}(A)\rightarrow \mathrm{Ph}^{1}\mathrm{Out}(A)$ in
the sense of {prf:ref}`def-dal-pseudomorphism`. Recall that $\mathrm{Ph}^{1}\mathrm{Aut}(A)$ is the closure of $\mathrm{Inn}(A)$ in the
uniform topology by {prf:ref}`lem-dal-phantom-automorphism-1`, and
that $\mathrm{Ph}^{1}\mathrm{aut}(A)$ is the norm-closure of $\mathrm{inn}
(A)$ in $\mathrm{aut}(A)$ by {prf:ref}`lem-dal-phantom-derivation-order-1`.
In particular, $\mathrm{Ph}^{1}\mathrm{aut}(A)$ carries the operator-norm
topology, whereas $\mathrm{Ph}^{1}\mathrm{Aut}(A)$ carries the uniform
topology.

Set

$$
r_{0}:=2^{-1}\log 2
$$

and define

$$
W:=\mathrm{Ball}_{r_{0}}\left( \mathrm{Ph}^{1}\mathrm{aut}\left(
A\right) \right) \text{, }U:=\mathrm{Ball}_{r_{0}/2}\left( \mathrm{
inn}\left( A\right) \right) \text{, }\varphi :=\exp |_{W}\text{.}
$$

Thus, $W$ is an open symmetric zero neighbourhood in $\mathrm{Ph}^{1}\mathrm{
aut}\left( A\right)$, while $U$ is an open zero neighbourhood in $\mathrm{inn
}\left( A\right)$. Since the inclusion $\mathrm{inn}\left( A\right)
\rightarrow \mathrm{aut}\left( A\right)$ has norm at most $2$, we have that

$$
U\subseteq W\cap \mathrm{inn}\left( A\right) \text{.}
$$

As $\exp \left( \mathrm{ad}\left( ih\right) \right) =\mathrm{Ad}\left( \exp
\left( ih\right) \right)$ for $h\in A_{\mathrm{sa}}$, and $\exp$ is
norm-continuous, $\varphi$ maps $W\cap \mathrm{inn}\left( A\right)$ to $\mathrm{Inn}\left( A\right)$ and $W$ to $\mathrm{Ph}^{1}\mathrm{Aut}
\left( A\right)$. Furthermore, $\varphi$ is Lipschitz, as

$$
\left\Vert \exp \left( \delta \right) -\exp \left( \delta ^{\prime }\right)
\right\Vert \leq \left\Vert \delta -\delta ^{\prime }\right\Vert \exp \left(
\max \left\{ \left\Vert \delta \right\Vert ,\left\Vert \delta ^{\prime
}\right\Vert \right\} \right) \leq \sqrt{2}\left\Vert \delta -\delta
^{\prime }\right\Vert
$$

for $\delta ,\delta ^{\prime }\in W$. In particular, $\varphi$ is $\left(
\mathrm{Ph}^{1}\mathrm{aut}\left( A\right) ,\mathrm{Ph}^{1}\mathrm{
Aut}\left( A\right) \right)$-uniformly continuous, as required in
{prf:ref}`def-dal-local-uniformly-continuous`. Likewise, $\varphi
|_{U}$ is $\left( \mathrm{inn}\left( A\right) ,\mathrm{Inn}\left( A\right)
\right)$-uniformly continuous. As $r_{0}<\log 2$, the function $\varphi$
is moreover injective; see {prf:ref}`lem-dal-exp-homeomorphism` below, where
this is proved in the form in which it will be used.

The following argument was suggested by Ilja Gogić. Define

$$
\varsigma :\mathrm{inn}(A)\times \mathrm{aut}(A)\rightarrow \mathrm{Inn}(A)
$$

$$
\left( \mathrm{ad}\left( ih\right) ,\delta \right) \mapsto \mathrm{Ad}\left(
u_{1}\right)
$$

where:

1. $h\in A_{\mathrm{sa}}$;
2. $\alpha _{t}=\exp \left( t\delta \right)$ for $t\in \mathbb{R}$;
3. $u_{t}$ for $t\in \mathbb{R}$ is the solution of

   $$
   \frac{d}{dt}u_{t}=u_{t}\alpha _{t}\left( ih\right)
   $$

   subject to $u_{0}=1$.

:::{prf:proposition} Proposition 7.7 of {cite}`LupiniDerivationLength2026`
:label: prop-dal-from-derivation-to-automorphism

Let $A\subseteq B\left(
H\right)$ be a separable unital C*-algebra with $w^{\ast }$-closure $M$.
Then:

1. $\mathrm{Ad}\left( u_{1}\right)$ is well-defined and independent of
   the choice of the self-adjoint element $h$;
2. for every $\delta \in \mathrm{aut}(A)$, the function

   $$
   \mathrm{inn}\left( A\right) \rightarrow \mathrm{Inn}\left( A\right) \text{, }
   \mathrm{ad}\left( ih\right) \mapsto \varsigma \left( \mathrm{ad}\left(
   ih\right) ,\delta \right)
   $$

   is uniformly continuous on $U$ with modulus independent of $\delta$;
3. for $\delta ,\delta ^{\prime }\in \mathrm{aut}(A)$, $h\in A_{\mathrm{sa
   }}$, and $u_{1}\in U(A)$ such that

   $$
   \varsigma \left( \mathrm{ad}\left( ih\right) ,\delta \right) =\mathrm{Ad}\left(
   u_{1}\right) \text{\quad and\quad }\delta ^{\prime }=\mathrm{ad}\left(
   ih\right) +\delta \text{,}
   $$

   one has

   $$
   \exp\left( \delta ^{\prime }\right) =\mathrm{Ad}\left(
   u_{1}\right) \circ \exp \left( \delta \right) \text{;}
   $$
4. $\left( W,U,\varphi \right) :\mathrm{Ph}^{1}\mathrm{out}\left(
   A\right) \rightarrow \mathrm{Ph}^{1}\mathrm{Out}\left( A\right)$ is a
   pseudomorphism.
:::

:::{prf:proof}
The differential equation

$$
\frac{d}{dt}u_{t}=u_{t}\alpha _{t}\left( ih\right)
$$

subject to $u_{0}=1$ has a unique solution for all $t\in \mathbb{R}$.
Indeed, Section IV.1, Proposition 1.1 of {cite}`Lang1999` gives
local existence and uniqueness, and the identity $\left\Vert \alpha
_{t}\left( ih\right) \right\Vert =\left\Vert h\right\Vert$ allows the local
solution to be continued stepwise across every bounded time interval. The
resulting global solution produces a uniformly continuous unitary cocycle $\left( u_{t}\right)$ in $A$. Furthermore, if $h,h^{\prime }$ are two
self-adjoint elements of $A$ with $\mathrm{ad}\left( ih\right) =\mathrm{ad}
\left( ih^{\prime }\right)$, then $h-h^{\prime }\in ZA$. Thus, if $\left(
u_{t}\right) ,\left( u_{t}^{\prime }\right)$ are the corresponding
uniformly continuous unitary cocycles in $A$, then $\left( u_{t}^{\ast
}u_{t}^{\prime }\right)$ is a uniformly continuous unitary cocycle in $ZA$.
Thus, $\mathrm{Ad}\left( u_{t}\right) =\mathrm{Ad}\left( u_{t}^{\prime
}\right)$ for every $t\in \mathbb{R}$ and in particular $\mathrm{Ad}\left(
u_{1}\right) =\mathrm{Ad}\left( u_{1}^{\prime }\right)$. This shows that $\varsigma$ is well-defined. We can obtain the required uniform
continuity directly. Let $u_t$ and $v_t$ solve the equations for
$h$ and $h'$, with the same $\alpha_t$. Differentiation gives

$$
\frac{d}{dt}(u_tv_t^*)
=u_t\alpha_t\bigl(i(h-h')\bigr)v_t^*.
$$

Since all these multipliers are unitary and $\alpha_t$ is isometric,
integration from $0$ to $1$ yields
$\|u_1-v_1\|\leq\|h-h'\|$.
Replacing $h'$ by $h'+z$ for $z\in ZA_{\mathrm{sa}}$ changes
$v_1$ only by a central unitary. Taking the infimum over $z$ therefore
gives, for $n=\mathrm{ad}(ih)$ and $n'=\mathrm{ad}(ih')$,

$$
q\bigl(\varsigma(n,\delta),\varsigma(n',\delta)\bigr)
\leq\|n-n'\|_{\mathrm{inn}(A)},
$$

where $q(\mathrm{Ad}(u),\mathrm{Ad}(v))=
\inf_{z\in U(ZA)}\|u-vz\|$ is the intrinsic quotient metric.
This estimate is independent of $\delta$.

We claim that for every $t\in \mathbb{R}$,

$$
\alpha _{t}^{\prime }=\exp\left( t\delta ^{\prime }\right) =
\mathrm{Ad}\left( u_{t}\right) \circ \alpha _{t}\text{.}
$$ (eq-dal-identity-differential)

For $t=0$ the identity holds. Notice that

$$
\frac{d}{dt}\alpha _{t}=\alpha _{t}\delta =\delta \alpha _{t}\text{.}
$$

The derivative with respect to $t$ of the left-hand side of
{eq}`eq-dal-identity-differential` yields

$$
\exp \left( t\delta ^{\prime }\right) \delta ^{\prime }=\alpha _{t}^{\prime
}\delta ^{\prime }\text{.}
$$

For $a\in A$, we let $L\left( a\right)$ and $R\left( a\right)$ be the left
and right multiplication operators. The derivative of the right-hand side
gives

$$
\begin{aligned}
&\frac{d\,\mathrm{Ad}\left( u_{t}\right)}{dt}\,\alpha _{t}+\mathrm{Ad}
\left( u_{t}\right) \frac{d\alpha _{t}}{dt} \\
&= L\left( u_{t}\alpha _{t}\left( ih\right) \right) R\left( u_{t}^{\ast
}\right) \alpha _{t}-L\left( u_{t}\right) R\left( \alpha _{t}\left(
ih\right) u_{t}^{\ast }\right) \alpha _{t}+\mathrm{Ad}\left( u_{t}\right)
(\alpha _{t}\delta ) \\
&= \mathrm{Ad}\left( u_{t}\right) \alpha _{t}\left( L\left( ih\right)
-R\left( ih\right) +\delta \right) \\
&= \mathrm{Ad}\left( u_{t}\right) \alpha _{t}\left( \mathrm{ad}\left(
ih\right) +\delta \right) =\left( \mathrm{Ad}\left( u_{t}\right) \circ
\alpha _{t}\right) \delta ^{\prime }\text{.}
\end{aligned}
$$

Thus, both the left-hand side and the right-hand side of
{eq}`eq-dal-identity-differential` are solutions to the same differential
equation in $L(A)$ with the same initial value. Local uniqueness (
Section IV.1, Proposition 1.1 of {cite}`Lang1999`) shows that the set of
times at which the two solutions agree is open; it is closed by continuity
and contains $0$. Hence it is all of $\mathbb{R}$, and we obtain the desired
equality. In particular, for $t=1$ we obtain $\alpha _{1}^{\prime }=\mathrm{
Ad}\left( u_{1}\right) \circ \alpha _{1}$.

Finally, (4) follows from (1), (2), and (3), together with the observations
preceding the statement. Indeed, $W$ is an open symmetric zero neighbourhood
in $\mathrm{Ph}^{1}\mathrm{aut}\left( A\right)$, $U$ is an open zero
neighbourhood in $\mathrm{inn}\left( A\right)$ with $U\subseteq W\cap
\mathrm{inn}\left( A\right)$, the function $\varphi$ is $\left( \mathrm{Ph}
^{1}\mathrm{aut}\left( A\right) ,\mathrm{Ph}^{1}\mathrm{Aut}\left(
A\right) \right)$-uniformly continuous and maps $W\cap \mathrm{inn}\left(
A\right)$ to $\mathrm{Inn}\left( A\right)$, and

$$
\varphi \left( 0\right) =\mathrm{id}_{A} \text{, }\varphi \left( -\delta
\right) =\varphi \left( \delta \right) ^{-1}
$$

for $\delta \in W$. Thus $\left( W,U,\varphi \right)$ is a local uniformly
continuous map in the sense of {prf:ref}`def-dal-local-uniformly-continuous`, and $\varsigma$ witnesses that it is
a pseudomorphism in the sense of {prf:ref}`def-dal-pseudomorphism`
by (2) and (3).
:::

(sec-dal-dichotomy)=
## A dichotomy for derivations and automorphisms

In this section we obtain a dichotomy for the complexity of the relation of
unitary equivalence of automorphisms and multiplier equivalence of
*-derivations of a given C*-algebra, building on previous work of Elliott (Theorem 1 of {cite}`Elliott1977`), Akemann–Pedersen (Theorem 3.9 of {cite}`AkemannPedersen1979`), and the author (Section 6 of {cite}`Lupini2014`). In the proof of such a dichotomy, we
will apply recent results of Shani (Theorem 1.1 of {cite}`Shani2024`)
from descriptive set theory.

(sec-dal-only-inner-derivations)=
### Only inner derivations

Throughout this section $A$ is a separable, and *not necessarily unital*,
C*-algebra. We adopt the following two conventions.

First, a derivation of $A$ is called *inner* when it is of the form $\mathrm{ad}(ix)$ for some $x\in M(A)_{\mathrm{sa}}$, that is, when it belongs
to $\mathrm{inn}(M(A))$, and *outer* otherwise. For unital $A$ this is
the notion used in [](#sec-dal-derivation), since then $M(A)=A$ and $\mathrm{inn}(M(A))=\mathrm{inn}(A)$; for nonunital $A$ it is in general weaker
than membership in $\mathrm{inn}(A)$, and strictly weaker for some $A$, for
instance $A=\mathcal{K}(H)$, although the two coincide for others, such as $A=c_{0}$. It is the notion for which the results of this section are stated.
Here a derivation of $A$ is identified with a derivation of $M(A)$ by the
unique extension recalled after {prf:ref}`thm-dal-aep`. Thus “$A$ has an outer
derivation” means that some *-derivation of $A$ is not
multiplier equivalent to $0$, and *not* that $\mathrm{out}(A)\neq0$.
We also write $\mathrm{aut}(A)$ for the space of *-derivations of $A$, as in
[](#sec-dal-derivation); this makes sense for nonunital $A$ as well.

Second, we recall the terminology of Section 2 of {cite}`AkemannPedersen1979`. A bounded
sequence $\left( a_{j}\right)$ in $A$ is a *central sequence* if $\left\Vert \left[ a_{j},a\right] \right\Vert \rightarrow 0$ for every $a\in
A$, and it is *trivial* if there is a sequence $\left( z_{j}\right)$ in
the centre of $M(A)$ with $a_{j}-z_{j}\rightarrow 0$ *strictly*. A
central sequence $\left( a_{j}\right)$ in $A_{+}$ is *summable* if $\sum_{j}a_{j}$ converges strongly in the enveloping von Neumann algebra of $A$
or, equivalently, if its partial sums $\sum_{j\leq n}a_{j}$ are uniformly
bounded. Finally, by the *strict-topology criterion* we mean the
elementary fact, used repeatedly below, that for a fixed strictly positive
contraction $b_{0}\in A$ a bounded sequence $\left( x_{j}\right)$ in $M(A)$
converges strictly to $0$ if and only if $\left\Vert x_{j}b_{0}\right\Vert
\rightarrow 0$ and $\left\Vert b_{0}x_{j}\right\Vert \rightarrow 0$. In
particular a central sequence $\left( a_{j}\right)$ of self-adjoint elements
is trivial if and only if $\inf_{z}\left\Vert \left( a_{j}-z\right)
b_{0}\right\Vert \rightarrow 0$, the infimum being over the self-adjoint part
of the centre of $M(A)$: for the nontrivial implication one uses Lemma
2.1 of {cite}`AkemannPedersen1979` with $a=b_{0}$, which allows the infimum to be
restricted to those $z$ with $\left\Vert z\right\Vert \leq \left\Vert
a_{j}\right\Vert$, so that the resulting sequence is bounded and the
criterion applies; one may then replace $z$ by its real part.

A major result in the study of derivations is the result from Theorem 1 of {cite}`Elliott1977` and Theorem 3.9 of {cite}`AkemannPedersen1979` characterizing C*-algebras with
only inner derivations.

:::{prf:theorem} Akemann–Elliott–Pedersen, Theorem 1 of {cite}`Elliott1977` and Theorem 3.9 of {cite}`AkemannPedersen1979`
:label: thm-dal-aep

Let $A$ be a separable C*-algebra. The following
assertions are equivalent:

1. every derivation of $A$ is inner (in the multiplier algebra);
2. every summable central sequence of $A_{+}$ is trivial;
3. $A=B\oplus C$ where $B$ has continuous trace and $C$ is a direct sum
   of simple C*-algebras.
:::

In item (3), “direct sum” means the restricted (that is, $c_{0}$-) direct
sum, as in Theorem 3.9 of {cite}`AkemannPedersen1979`. Item (1) is the
condition, denoted (B) in Theorem 3.9 of {cite}`AkemannPedersen1979`, that
every derivation of $M(A)$ be inner; the two formulations agree because
every derivation of $A$ extends uniquely to a derivation of $M(A)$, and
conversely every derivation of $M(A)$ restricts to one of $A$, compatibly
with innerness in $M(A)$.

We will give a *complexity-theoretic* refinement of such a
characterization, in the context of Borel complexity of sets and equivalence
relations {cite}`Gao2009`. Recall that $E_{0}$ denotes the
relation of *tail equivalence* on the space $2^{\mathbb{N}}$ of binary
sequences. The relation $E_{0}^{\mathbb{N}}$ on $\left( 2^{\mathbb{N}
}\right) ^{\mathbb{N}}$ is the countable product of copies of $E_{0}$. It
can thus be seen as the relation of *tail equivalence of countably many
binary sequences*. In terms of such a relation, we obtain the following
Dichotomy Theorem for the relations of multiplier equivalence of derivations
and unitary equivalence of *derivable* automorphisms. Recall that an
automorphism of $A$ is derivable if it is of the form $\exp \left( \delta
\right)$ for some *-derivation $\delta$ (Section 8.7 of {cite}`Pedersen2018`).

We do not know whether the set of derivable automorphisms is Borel in $\mathrm{Aut}(A)$, and we do not need to know.
Accordingly, we adopt the following terminology, which does not presuppose a
standard Borel structure on the set of all derivable automorphisms.

:::{prf:definition} Section 8, before Theorem 8.2 of {cite}`LupiniDerivationLength2026`
:label: def-dal-derivable-reduction

Let $A$ be a separable C*-algebra. An equivalence relation is *Borel
reducible to unitary equivalence of derivable automorphisms* of $A$ if there
is a Borel map from its domain into the Polish space $\mathrm{Aut}(A)$,
endowed with the topology of pointwise convergence, whose range consists of
derivable automorphisms and which is a reduction to unitary equivalence.
:::

(sec-dal-property-ape)=
### Property APE

*Property AEP* for a separable C*-algebra $A$ was introduced in
Definition 4.4 of {cite}`Lupini2014`. This notion is inspired by the work of
Elliott and Akemann–Pedersen (Theorem 1 of {cite}`Elliott1977`), Theorem 3.9 of {cite}`AkemannPedersen1979`
characterizing C*-algebras with only inner derivations. It is asserted in
Theorem 4.5 of {cite}`Lupini2014` that Property AEP is equivalent to
the property of having an outer derivation. A correction needed in the proof
there is explained in {prf:ref}`rem-dal-ape` and is incorporated in the
proof below.

Property AEP was defined in terms of the relation of $\ell _{1}$-equivalence
of sequences. It was motivated by the goal of showing that, for C*-algebras
with outer derivations, the relation of unitary equivalence of automorphisms
of C*-algebras is not classifiable by countable structures. We now introduce
a variant, which we term Property Akemann–Pedersen–Elliott (APE).\

Suppose that $A$ is a separable C*-algebra and $\boldsymbol{a}=\left(
a_{n}\right)$ is a dense sequence in $\mathrm{Ball}(A)$. Suppose
that $\boldsymbol{x}:=\left( x_{n}\right)$ is a sequence of pairwise
orthogonal positive contractions of $A$ such that, for every $n\in \mathbb{N}$ and $i\leq n$,

$$
\left\Vert \left[ x_{n},a_{i}\right] \right\Vert \leq 2^{-n}\text{.}
$$

As remarked in p. 1015 of {cite}`Lupini2014`, if $\boldsymbol{t}
\in \left( 0,1\right) ^{\mathbb{N}}$, then the series

$$
\sum_{n\in \mathbb{N}}t_{n}x_{n}
$$

converges in the strong operator topology to a self-adjoint element $x_{
\boldsymbol{t}}$ of $A^{\ast \ast }$.

For $n\in \mathbb{N}$, let $\alpha _{\boldsymbol{t},n}$ be the inner
automorphism associated with the unitary

$$
\exp (i\sum_{k\leq n}t_{k}x_{k})\text{.}
$$

Then the sequence $\left( \alpha _{\boldsymbol{t},n}\right) _{n\in \mathbb{N}
}$ converges to an automorphism $\alpha _{\boldsymbol{t}}$ of $A$. This is a
*derivable* automorphism, associated with the *-derivation $\delta _{
\boldsymbol{t}}:=\mathrm{ad}(ix_{\boldsymbol{t}})$ induced by the positive
contraction $x_{\boldsymbol{t}}\in A^{\ast \ast }$.

We record the three assertions just made. First, $\mathrm{ad}(ix_{\boldsymbol{
t}})$ maps $A$ into $A$: for $a_{i}$ in the dense sequence and $n>i$ one has $\left\Vert \left[ x_{n},a_{i}\right] \right\Vert \leq 2^{-n}$, so the series
$\sum_{n}t_{n}\left[ x_{n},a_{i}\right]$ converges in norm and $\left[ x_{
\boldsymbol{t}},a_{i}\right] \in A$; since $0\leq x_{\boldsymbol{t}}\leq 1$
the operator $\mathrm{ad}(ix_{\boldsymbol{t}})$ has norm at most $2$, so by
density it maps all of $A$ into the norm-closed set $A$. Second, $\delta _{
\boldsymbol{t}}$ is a *-derivation of $A$, so $\exp \left( \delta _{
\boldsymbol{t}}\right)$ is a *-automorphism of $A$: the exponential series
converges in norm, the Leibniz rule $\delta ^{n}(ab)=\sum_{k}\binom{n}{k}
\delta ^{k}(a)\delta ^{n-k}(b)$ gives multiplicativity, $\delta _{
\boldsymbol{t}}(a^{\ast })=-\delta _{\boldsymbol{t}}(a)^{\ast }$ gives
*-preservation, and $\exp (-\delta _{\boldsymbol{t}})$ is a two-sided inverse;
see Section 8.7 of {cite}`Pedersen2018`. Third, writing $\delta _{
\boldsymbol{t},n}:=\mathrm{ad}(i\sum_{k\leq n}t_{k}x_{k})$, so that $\alpha
_{\boldsymbol{t},n}=\exp (\delta _{\boldsymbol{t},n})$, one has $\left\Vert
\delta _{\boldsymbol{t},n}\right\Vert \leq 2$ for every $n$ and $\delta _{
\boldsymbol{t},n}(a)\rightarrow \delta _{\boldsymbol{t}}(a)$ in norm for
every $a\in A$, by the first assertion for $a=a_{i}$ and by uniform
boundedness and density in general. The exponential series converges uniformly
on the ball of radius $2$, so $\alpha _{\boldsymbol{t},n}\rightarrow \exp
\left( \delta _{\boldsymbol{t}}\right)$ pointwise in norm; thus $\alpha _{
\boldsymbol{t}}=\exp \left( \delta _{\boldsymbol{t}}\right)$.

Since the $x_{n}$'s are pairwise orthogonal, if $\boldsymbol{t},\boldsymbol{s
}\in \left( 0,1\right) ^{\mathbb{N}}$ are such that $\boldsymbol{t}-
\boldsymbol{s}\in c_{0}$, then the series

$$
\sum_{n\in \mathbb{N}}\left( t_{n}-s_{n}\right) x_{n}
$$

converges to a self-adjoint contraction $x_{\boldsymbol{t}-\boldsymbol{s}
}\in A$. Then we have that

$$
\delta _{\boldsymbol{t}}=\mathrm{ad}\left( ix_{\boldsymbol{t}-\boldsymbol{s}
}\right) +\delta _{\boldsymbol{s}}
$$

and

$$
\alpha _{\boldsymbol{t}}=\mathrm{Ad}\left( \exp\left( ix_{
\boldsymbol{t}-\boldsymbol{s}}\right) \right) \circ \alpha _{\boldsymbol{s}}
\text{.}
$$

:::{prf:definition} Definition 8.6 of {cite}`LupiniDerivationLength2026`
:label: def-dal-ape-sequence

Let $A$ be a separable C*-algebra, and $\boldsymbol{a}=\left( a_{n}\right)$ be a dense sequence in $\mathrm{
Ball}(A)$. Let $\boldsymbol{x}=\left( x_{n}\right)$ be a sequence of pairwise
orthogonal positive contractions of $A$ such that
$\left\Vert \left[ x_{n},a_{i}\right] \right\Vert \leq 2^{-n}$ for every
$n\in \mathbb{N}$ and $i\leq n$, and, for $\boldsymbol{t}\in \left( 0,1\right) ^{\mathbb{N}}$,
let $\alpha _{\boldsymbol{t}}=\exp \left( \mathrm{ad}(ix_{\boldsymbol{t}})\right)$,
where $x_{\boldsymbol{t}}\in A^{\ast \ast }$ is the sum of the series
$\sum_{n}t_{n}x_{n}$ in the strong operator topology. Then $\boldsymbol{x}$ is an
APE sequence for $\boldsymbol{a}$ if for every uncountable well-separated (that is,
$\theta$-separated in the supremum norm for some $\theta >0$) $Y\subseteq \left( 0,1\right) ^{\mathbb{N}}$ there exist $\boldsymbol{s},
\boldsymbol{t}\in Y$ such that $\alpha _{\boldsymbol{t}}$ and $\alpha _{
\boldsymbol{s}}$ are not unitarily equivalent.
:::

:::{prf:definition} Definition 8.7 of {cite}`LupiniDerivationLength2026`
:label: def-dal-ape-property

Let $A$ be a separable C*-algebra. Then $A$
satisfies Property APE if for every dense sequence $\boldsymbol{a}$ in $\mathrm{Ball}(A)$ there exists an APE sequence for $\boldsymbol{a}$.
:::

We now consider the implications that Property APE has for the relations of
multiplier equivalence of derivations and unitary equivalence of
automorphisms.

As just observed, we do not assume that the set $\exp \left( \mathrm{aut}
(A)\right)$ of derivable automorphisms is Borel in $\mathrm{Aut}(A)$. We
therefore work
instead with the following two relations, both of which live on *Polish
*spaces: the relation $E_{\mathrm{aut}}$ of multiplier equivalence on $\mathrm{Ball}\left( \mathrm{aut}(A)\right)$, and the relation $E_{
\mathrm{Aut}}$ on $2\mathrm{Ball}\left( \mathrm{aut}(A)\right)$
defined by

$$
\delta \mathrel{E_{\mathrm{Aut}}}\delta ^{\prime }\Leftrightarrow \exp
\left( \delta \right) \circ \exp \left( \delta ^{\prime }\right) ^{-1}\in
\mathrm{Inn}(A)\text{.}
$$

The relation $E_{\mathrm{aut}}$ is analytic by {prf:ref}`prop-dal-multiplier-equivalence-derivations-analytic`. The relation $E_{
\mathrm{Aut}}$ is Borel. Indeed, on a uniformly norm-bounded set of
derivations, the exponential map is continuous from the strong operator
topology to the topology of pointwise convergence: this follows directly
from its power series, which converges uniformly on norm-bounded sets.
Therefore the map $\left( \delta ,\delta ^{\prime }\right)\mapsto \exp
\left( \delta \right) \circ \exp \left( \delta ^{\prime }\right) ^{-1}$ is
continuous on $2\mathrm{Ball}(\mathrm{aut}(A))^{2}$. The subgroup $\mathrm{
Inn}(A)$ is Borel in $\mathrm{Aut}(A)$, as observed above, so its preimage $E_{\mathrm{Aut}}$ is Borel.

:::{prf:lemma} Lemma 8.8 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-ape-orthogonality

Let $A$ be a separable C*-algebra. Consider
the following conditions:

1. $A$ satisfies Property APE;
2. neither $E_{\mathrm{aut}}$ nor $E_{\mathrm{Aut}}$ is $c_{0}$
   -orthogonal;
3. the relation $E_{0}^{\mathbb{N}}$ of tail equivalence of countably
   many binary sequences is Borel reducible to $E_{\mathrm{aut}}$, that is, to
   the relation of multiplier equivalence of (contractive) *-derivations of $A$,
   and to $E_{\mathrm{Aut}}$, and hence also to the relation of unitary
   equivalence of derivable automorphisms of $A$ in the sense of
   {prf:ref}`def-dal-derivable-reduction`.

Then (1)$\Rightarrow$(2)$\Rightarrow$(3).
:::

:::{prf:proof}
(1)$\Rightarrow$(2). Let $\boldsymbol{a}$ be a dense sequence in $\mathrm{Ball}(A)$ and let $\boldsymbol{x}$ be an APE sequence for $\boldsymbol{a}$. Since $x_{\boldsymbol{t}}$ is a positive contraction, $\left\Vert \delta _{\boldsymbol{t}}\right\Vert \leq 2$, so that $\boldsymbol{
t}\mapsto \delta _{\boldsymbol{t}}$ maps $\left( 0,1\right) ^{\mathbb{N}}$
into $2\mathrm{Ball}\left( \mathrm{aut}(A)\right)$, and $\boldsymbol{t}\mapsto \delta _{\boldsymbol{t}}/2$ maps it into $\mathrm{
\mathrm{Ball}}\left( \mathrm{aut}(A)\right)$; both maps are Borel, and both
induce functions on the quotients by $c_{0}$, since $\boldsymbol{t}-
\boldsymbol{s}\in c_{0}$ implies $\delta _{\boldsymbol{t}}=\mathrm{ad}\left(
ix_{\boldsymbol{t}-\boldsymbol{s}}\right) +\delta _{\boldsymbol{s}}$ with $x_{\boldsymbol{t}-\boldsymbol{s}}\in A$ and $\alpha _{\boldsymbol{t}}=
\mathrm{Ad}\left( \exp \left( ix_{\boldsymbol{t}-\boldsymbol{s}}\right)
\right) \circ \alpha _{\boldsymbol{s}}$, as observed before {prf:ref}`def-dal-ape-sequence`. By that definition, for every uncountable
well-separated $Y\subseteq \left( 0,1\right) ^{\mathbb{N}}$ there are $\boldsymbol{s},\boldsymbol{t}\in Y$ with $\alpha _{\boldsymbol{t}}$ and $\alpha _{\boldsymbol{s}}$ not unitarily equivalent, that is, with $\neg
\left( \delta _{\boldsymbol{t}}\mathrel{E_{\mathrm{Aut}}}\delta _{
\boldsymbol{s}}\right)$. For such $\boldsymbol{s},\boldsymbol{t}$ we also
have $\neg \left( \delta _{\boldsymbol{t}}/2\mathrel{E_{\mathrm{aut}}}\delta
_{\boldsymbol{s}}/2\right)$: otherwise $\delta _{\boldsymbol{t}}-\delta _{
\boldsymbol{s}}=\mathrm{ad}\left( ia\right)$ for some $a\in M(A)_{\mathrm{sa
}}$, since $\mathrm{inn}(M(A))$ is a linear subspace, and then, the $x_{n}$
being pairwise orthogonal, $\delta _{\boldsymbol{t}}$ and $\delta _{
\boldsymbol{s}}$ commute, whence

$$
\alpha _{\boldsymbol{t}}\circ \alpha _{\boldsymbol{s}}^{-1}=\exp \left(
\delta _{\boldsymbol{t}}-\delta _{\boldsymbol{s}}\right) =\exp \left(
\mathrm{ad}\left( ia\right) \right) =\mathrm{Ad}\left( \exp \left( ia\right)
\right) \text{,}
$$

which is inner. Thus neither $E_{\mathrm{aut}}$ nor $E_{\mathrm{Aut}}$ is $c_{0}$-orthogonal.

(2)$\Rightarrow$(3). The relation $E_{\mathrm{aut}}$ is analytic and $E_{
\mathrm{Aut}}$ is Borel, hence both are analytic equivalence relations on
Polish spaces. Thus {prf:ref}`cor-dal-shani` applies to each of them
and yields Borel reductions of $E_{0}^{\mathbb{N}}$ to $E_{\mathrm{aut}}$
and to $E_{\mathrm{Aut}}$. The first is a Borel reduction of $E_{0}^{\mathbb{
N}}$ to multiplier equivalence of contractive *-derivations. Composing the
second with the exponential map produces a Borel function into $\mathrm{Aut}
(A)$ whose range is contained in $\exp \left( 2\mathrm{Ball}\left(
\mathrm{aut}(A)\right) \right)$. It is a Borel reduction of $E_{0}^{\mathbb{
N}}$ to unitary equivalence of derivable automorphisms in the sense of
{prf:ref}`def-dal-derivable-reduction`.
:::

(sec-dal-the-primitive-case)=
### The primitive case

Recall that an ideal of a C*-algebra is *primitive* if it is the kernel
of an irreducible representation. A C*-algebra is primitive if the trivial
ideal is primitive, i.e., if it has a faithful irreducible representation.

:::{prf:lemma} Lemma 8.9 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-primitive

Let $A$ be a separable primitive nonsimple
C*-algebra. Then $A$ satisfies Property APE. (Such an $A$ is automatically
infinite-dimensional, since a finite-dimensional primitive C*-algebra is
isomorphic to a matrix algebra, hence simple.)
:::

:::{prf:proof}
We follow the ideas of Lemma 4.6 of {cite}`Lupini2014`. Since $A$ is
primitive, we can fix a faithful irreducible representation $\pi$ of $A$ on
a separable Hilbert space. Then $\pi$ has a unique extension to a $\sigma$
-weakly continuous representation of $A^{\ast \ast }$ on $H$, which we still
denote by $\pi$.

Let $\boldsymbol{a}=\left( a_{n}\right)$ be a dense sequence in $\mathrm{
\mathrm{Ball}}(A)$, and fix a strictly positive contraction $b_{0}$ of $A$;
such an element exists because every separable C*-algebra is $\sigma$
-unital (Proposition II.4.2.4 of {cite}`Blackadar2006`). Following the
argument of Lemma 3.2 of {cite}`AkemannPedersen1979`, one can define a
sequence $\boldsymbol{x}=\left( x_{n}\right)$ of pairwise orthogonal
positive contractions and an $\varepsilon >0$ such that, for every $n\in
\mathbb{N}$,

$$
\left\Vert x_{n}b_{0}\right\Vert >\varepsilon
$$

and, for every $k\leq n$,

$$
\left\Vert \left[ x_{n},a_{k}\right] \right\Vert <2^{-n}\text{.}
$$

We claim that $\boldsymbol{x}$ is an APE sequence for $\boldsymbol{a}$. Fix
$\theta >0$ and a $\theta$-separated uncountable subset $Y\subseteq \left(
0,1\right) ^{\mathbb{N}}$. Suppose, toward a contradiction, that for every $\boldsymbol{s},\boldsymbol{t}\in Y$, the automorphisms $\alpha _{\boldsymbol{
t}}$ and $\alpha _{\boldsymbol{s}}$ are unitarily equivalent. This means
that $\alpha _{\boldsymbol{t}}\circ \alpha _{\boldsymbol{s}}^{-1}$ is inner.
The latter automorphism is equal to $\exp \left( \delta _{\boldsymbol{t}
}-\delta _{\boldsymbol{s}}\right)$. Since the elements $x_{n}$ are pairwise
orthogonal positive contractions,

$$
\left\Vert \delta _{\boldsymbol{t}}-\delta _{\boldsymbol{s}}\right\Vert
=\left\Vert \mathrm{ad}\left( i\left( x_{\boldsymbol{t}}-x_{\boldsymbol{s}
}\right) \right) \right\Vert \leq 2\left\Vert x_{\boldsymbol{t}}-x_{
\boldsymbol{s}}\right\Vert \leq 2<2\pi \text{.}
$$

Furthermore, as $\pi$ is irreducible, the $w^{\ast }$-closure of $\pi
\lbrack A]$ is $B\left( H\right)$, whose centre consists of the scalar
multiples of the identity and is therefore contained in the multiplier
algebra of $\pi \lbrack A]$. Thus, {prf:ref}`prop-dal-derivation-automorphism` applies and gives that

$$
\delta _{\boldsymbol{t}}-\delta _{\boldsymbol{s}}=\mathrm{ad}\left( i\left(
x_{\boldsymbol{t}}-x_{\boldsymbol{s}}\right) \right)
$$

is inner in the multiplier algebra. Thus, there exists $z_{\boldsymbol{t},
\boldsymbol{s}}$ in the centre of $A^{\ast \ast }$ such that

$$
x_{\boldsymbol{t}}-x_{\boldsymbol{s}}+z_{\boldsymbol{t},\boldsymbol{s}}\in
M(A)\text{.}
$$

By irreducibility, the commutant of $\pi\lbrack A]$ in
$B(H)$ consists only of scalar multiples of the identity. In
particular, we have that $\pi \left( z_{\boldsymbol{t},\boldsymbol{s}
}\right) \in \mathbb{C}1$ for every $\boldsymbol{s},\boldsymbol{t}\in Y$.
This implies that

$$
\pi \left( x_{\boldsymbol{t}}-x_{\boldsymbol{s}}\right) \in \pi \lbrack M(A)]
$$

and hence

$$
\pi \left( b_{0}\left( x_{\boldsymbol{t}}-x_{\boldsymbol{s}}\right) \right)
\in \pi \lbrack A]\text{.}
$$

Fix $\boldsymbol{s}\in Y$. For distinct $\boldsymbol{t},\boldsymbol{t}
^{\prime }\in Y$ there exists $m\in \mathbb{N}$ such that

$$
\left\vert t_{m}-t_{m}^{\prime }\right\vert \geq \theta \text{.}
$$

Since the elements $x_{n}$ are pairwise orthogonal, we have that

$$
\left( x_{\boldsymbol{t}}-x_{\boldsymbol{t}^{\prime }}\right) x_{m}=\left(
t_{m}-t_{m}^{\prime }\right) x_{m}^{2}\text{.}
$$

Moreover, since $b_{0}$ and $x_{m}$ are self-adjoint contractions,

$$
\left\Vert b_{0}x_{m}^{2}\right\Vert =\left\Vert x_{m}^{2}b_{0}\right\Vert
\geq \left\Vert b_{0}x_{m}^{2}b_{0}\right\Vert =\left\Vert
x_{m}b_{0}\right\Vert ^{2}>\varepsilon ^{2}\text{.}
$$

As $b_{0}x_{m}^{2}$ belongs to $A$, on which $\pi$ is isometric, and $\pi$
is contractive on $A^{\ast \ast }$, we conclude that

$$
\begin{aligned}
\left\Vert \pi \left( b_{0}\left( x_{\boldsymbol{t}}-x_{\boldsymbol{s}
}\right) \right) -\pi \left( b_{0}\left( x_{\boldsymbol{t}^{\prime }}-x_{
\boldsymbol{s}}\right) \right) \right\Vert &= \left\Vert \pi \left(
b_{0}\left( x_{\boldsymbol{t}}-x_{\boldsymbol{t}^{\prime }}\right) \right)
\right\Vert \\
&\geq \left\Vert \pi \left( b_{0}\left( x_{\boldsymbol{t}}-x_{\boldsymbol{t}
^{\prime }}\right) \right) \pi \left( x_{m}\right) \right\Vert \\
&= \left\vert t_{m}-t_{m}^{\prime }\right\vert \left\Vert \pi \left(
b_{0}x_{m}^{2}\right) \right\Vert \\
&= \left\vert t_{m}-t_{m}^{\prime }\right\vert \left\Vert
b_{0}x_{m}^{2}\right\Vert \geq \varepsilon ^{2}\theta \text{.}
\end{aligned}
$$

As $Y$ is uncountable, this contradicts the separability of $\pi \lbrack A]$.
:::

(sec-dal-lifting)=
### Lifting

A crucial step in the proof of the main result of {cite}`Lupini2014` consists of showing that Property AEP is *liftable* (Lemma 4.7 of {cite}`Lupini2014`). Here we prove that
the same holds for Property APE.

:::{prf:lemma} Lemma 8.10 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-lifting

Let $A$ and $B$ be separable C*-algebras, and $q
:A\rightarrow B$ be a surjective *-homomorphism. If $B$ satisfies Property
APE, then so does $A$.
:::

:::{prf:proof}
Denote by $J$ the kernel of $q$. Let $\boldsymbol{a}=\left( a_{n}\right)$
be a dense sequence in $\mathrm{Ball}(A)$. Observe that $q \left(
\boldsymbol{a}\right) =\left( q \left( a_{n}\right) \right)$ is a dense
sequence in $\mathrm{Ball}\left( B\right)$; this uses that a surjective
*-homomorphism maps the open unit ball of $A$ onto the open unit ball of $B$,
which follows from II.5.1.1(iv) of {cite}`Blackadar2006`: the norm of $B=A/J$ is the quotient norm, an infimum, so every $b$ with $\left\Vert
b\right\Vert <1$ is of the form $q (a)$ with $\left\Vert a\right\Vert <1$. Since by hypothesis $B$
satisfies Property APE, we can consider an APE sequence $\boldsymbol{y}
=\left( y_{n}\right)$ for $q \left( \boldsymbol{a}\right)$. Replacing $y_{n}$ by $c_{n}y_{n}$, where $c_{n}=1-2^{-n-2}$, we can assume that

$$
\left\Vert \left[ y_{n},q \left( a_{i}\right) \right] \right\Vert <2^{-n}
$$

for every $i\leq n$. This replacement preserves the property of being an APE
sequence, since the coordinatewise map

$$
\left( t_{n}\right) \mapsto \left( c_{n}t_{n}\right)
$$

maps well-separated sets to well-separated sets, and the automorphisms
defined by the rescaled sequence with parameters $\left( t_{n}\right)$ are
the automorphisms defined by the original sequence with parameters $\left(
c_{n}t_{n}\right)$. Then by Lemma 10.1.12 of {cite}`Loring1997` we
can find a sequence $\boldsymbol{z}=\left( z_{n}\right)$ of pairwise
orthogonal positive contractions in $A$ such that $q \left( z_{n}\right)
=y_{n}$ for every $n\in \mathbb{N}$.

Let $\left( e_{k}\right)$ be an *increasing approximate unit* for $J$
that is *quasicentral* in $A$. This means that $\left( e_{k}\right)$
is an increasing sequence of positive elements of $J$ such that, for every $b\in J$ and $a\in A$, the sequence $\left( [e_{k},a]\right) _{k\in \mathbb{N}
}$ converges to $0$ and the sequences $\left( e_{k}b\right)$ and $\left(
be_{k}\right)$ converge to $b$.

By II.5.1.1 of {cite}`Blackadar2006`, for every $x\in A$ one has that

$$
\left\Vert q \left( x\right) \right\Vert =\lim_{k}\left\Vert x\left(
1-e_{k}\right) \right\Vert =\inf_{k}\left\Vert x\left( 1-e_{k}\right)
\right\Vert \text{.}
$$

Fix $n\in \mathbb{N}$ and apply this to $x:=z_{n}a_{i}-a_{i}z_{n}$ for $i\leq n$, obtaining $\lim_{k}\Vert \lbrack z_{n},a_{i}]\left(
1-e_{k}\right) \Vert =\Vert \lbrack y_{n},q (a_{i})]\Vert <2^{-n}$; it is the
limit form, also supplied by II.5.1.1(iii) of {cite}`Blackadar2006`,
that is needed, since the other two estimates below are small only for large $k$.
Since $\left( e_{k}\right)$ is quasicentral in $A$ and increasing, one also
has $\Vert \lbrack 1-e_{k},a_{i}]\Vert \rightarrow 0$ and $\Vert
z_{n}^{1/2}\left( 1-e_{k}\right) z_{n}^{1/2}-z_{n}\left( 1-e_{k}\right)
\Vert \rightarrow 0$, the latter because $\left( 1-e_{k}\right)$ commutes
with $z_{n}$ up to a vanishing error. Combining the three estimates, for
every $n\in \mathbb{N}$ one can find $k_{n}\in \mathbb{N}$ such that,
setting

$$
x_{n}:=z_{n}^{\frac{1}{2}}\left( 1-e_{k_{n}}\right) z_{n}^{\frac{1}{2}}
$$

one has that

$$
\left\Vert \lbrack x_{n},a_{i}]\right\Vert <2^{-n}
$$

for $i\leq n$. Each $x_{n}$ is a positive contraction, being of the form $z_{n}^{1/2}cz_{n}^{1/2}$ with $0\leq c\leq 1$, and they are pairwise
orthogonal because $z_{n}z_{m}=0$ for $n\neq m$ forces $z_{n}^{1/2}z_{m}^{1/2}=0$. Finally $q (x_{n})=y_{n}$: extending $q$ to the
unitizations, $q (1-e_{k_{n}})=1$ because $e_{k_{n}}\in J$. Suppose that $\boldsymbol{s},\boldsymbol{t}\in \left(
0,1\right) ^{\mathbb{N}}$ are such that the corresponding automorphisms $\alpha _{\boldsymbol{s}}$ and $\alpha _{\boldsymbol{t}}$ defined in terms of
the sequence $\boldsymbol{x}$ are unitarily equivalent. Then the
automorphisms $\beta _{\boldsymbol{s}}$ and $\beta _{\boldsymbol{t}}$
obtained from $\boldsymbol{s}$ and $\boldsymbol{t}$ in terms of the sequence
$\boldsymbol{y}$ are also unitarily equivalent. Indeed $q \circ \alpha _{
\boldsymbol{t}}=\beta _{\boldsymbol{t}}\circ q$, since $q
(x_{n})=y_{n}$, and $q$ extends to a unital *-homomorphism $\widetilde q
:M(A)\rightarrow M(B)$ carrying $U(A)$ into $U(B)$; so an implementing
unitary for $\alpha _{\boldsymbol{s}},\alpha _{\boldsymbol{t}}$ maps to one
for $\beta _{\boldsymbol{s}},\beta _{\boldsymbol{t}}$. Since $\boldsymbol{y}$ is an
APE sequence for $q (\boldsymbol{a})$, this implies that $\boldsymbol{x}$
is an APE sequence for $\boldsymbol{a}$.
:::

:::{prf:corollary} Corollary 8.11 of {cite}`LupiniDerivationLength2026`
:label: cor-dal-nott1

If $A$ is a separable C*-algebra whose primitive
spectrum $\mathrm{Prim}(A)$ is not $T_{1}$, then $A$ has Property APE.
:::

:::{prf:proof}
Since the primitive spectrum of $A$ is not $T_{1}$, $A$ has a nonsimple
primitive quotient. The conclusion follows from {prf:ref}`lem-dal-primitive`
and liftability of Property APE ({prf:ref}`lem-dal-lifting`).
:::

(sec-dal-a-stronger-property)=
### A stronger property

As in the proof of Theorem 4.5 of {cite}`Lupini2014`, it is
convenient to consider a stronger property, called Property APE$^{+}$. The
following is a corrected version of Definition 4.9 of {cite}`Lupini2014`.

:::{prf:definition} Lemma 8.15 of {cite}`LupiniDerivationLength2026`
:label: def-dal-ape

A C*-algebra $A$ has Property APE$^{+}$ if there
exist a sequence $\left( \pi _{n}\right)$ of irreducible representations of
$A$, a positive contraction $b_{0}$ of $A$, and a central sequence $\left(
x_{n}\right)$ of pairwise orthogonal positive contractions of $A$, such
that:

1. for every $\lambda \in \mathbb{C}$,

   $$
   \liminf_{n\rightarrow \infty}\left\Vert \pi _{n}\left( \left( x_{n}-\lambda
   \right) b_{0}\right) \right\Vert >0;
   $$
2. for every pair of *distinct* natural numbers $n$ and $m$, $x_{n}\in \ker\left( \pi _{m}\right)$.
:::

:::{prf:remark}
:label: rem-dal-ape

The condition in Definition 4.9 of {cite}`Lupini2014` needs to be strengthened: condition (1) there requires
that the corresponding sequence “does not converge to
zero”. The stronger condition in {prf:ref}`def-dal-ape` is the one needed in the proof of Proposition 4.11 of {cite}`Lupini2014`. There is also a missing hypothesis in Lemma 4.13
of {cite}`Lupini2014`: the spectrum condition alone does not imply Property
APE$^{+}$ (for example, consider $C(\omega +1)$). Corrected versions of the
source results, with the uniform estimate required by {prf:ref}`def-dal-ape`, are given in {prf:ref}`lem-dal-quotient` and {prf:ref}`lem-dal-omega` below.
:::

With the caveat from {prf:ref}`rem-dal-ape`, the following perturbation
lemma is obtained in Lemma 4.10 of {cite}`Lupini2014`.

:::{prf:lemma} Lemma 4.10 of {cite}`Lupini2014`
:label: lem-dal-perturbation

For every $\varepsilon >0$ there exists $\kappa >0$
such that for every C*-algebra $A$ and every pair of positive contractions $x,b$ of $A$ and $\mu \in \mathbb{C}$ such that

$$
\left\Vert b\right\Vert \geq \varepsilon
$$

and

$$
\left\Vert \left( \exp\left( ix\right) -\mu \right) b\right\Vert
\leq \kappa
$$

one must have that

$$
\left\Vert \left( x-\lambda \right) b\right\Vert \leq \varepsilon
$$

for some $\lambda \in \mathbb{C}$.
:::

With this lemma, we can show that Property APE$^{+}$ is indeed stronger than
Property APE.

:::{prf:lemma} Lemma 8.15 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-ape

Let $A$ be a separable C*-algebra. If $A$ satisfies
Property APE$^{+}$, then it satisfies Property APE.
:::

:::{prf:proof}
We follow the outline of the proof of Proposition 4.11 of {cite}`Lupini2014`. Let $\left( \pi _{n}\right)$ be a sequence of
irreducible representations of $A$, $b_{0}$ be a positive contraction of $A$
, and $\left( x_{n}\right)$ be a sequence of pairwise orthogonal positive
contractions of $A$ that witness Property APE$^{+}$ for $A$. Rescaling $b_{0}$, we may assume that it has norm $1$. For $n\in \mathbb{N}$ and $\mu\in\mathbb{C}$, set

$$
f_{n}(\mu):=\left\Vert \pi _{n}\left( \left( x_{n}-\mu \right) b_{0}\right)
\right\Vert\text{.}
$$

We claim that

$$
\liminf_{n\rightarrow\infty}\inf_{\mu\in\mathbb{C}}f_{n}(\mu)>0.
$$

Indeed, condition (1) with $\mu=0$ gives, after discarding finitely many
terms, a constant $c>0$ such that

$$
\left\Vert \pi _{n}(b_{0})\right\Vert \geq f_{n}(0)\geq c.
$$

If the claim failed, there would be a strictly increasing sequence $\left(
n_{k}\right)$ and scalars $\mu _{k}$ such that $f_{n_{k}}(\mu _{k})$
converges to zero. Since

$$
\left\vert \mu _{k}\right\vert \left\Vert \pi _{n_{k}}(b_{0})\right\Vert
\leq f_{n_{k}}(\mu _{k})+\left\Vert \pi _{n_{k}}(x_{n_{k}}b_{0}) \right\Vert
,
$$

the sequence $\left( \mu _{k}\right)$ is bounded. After passing to a
subsequence, suppose that $\mu _{k}$ converges to $\mu$. The estimate

$$
\left\vert f_{n}(\mu)-f_{n}(\nu)\right\vert \leq \left\vert
\mu-\nu\right\vert \left\Vert \pi _{n}(b_{0})\right\Vert \leq \left\vert
\mu-\nu\right\vert
$$

then gives $f_{n_{k}}(\mu)\rightarrow0$, contradicting {prf:ref}`def-dal-ape`(1).

Let $\boldsymbol{a}=\left( a_{n}\right)$ be a dense sequence in $\mathrm{
Ball}(A)$. After discarding finitely many terms and then passing to a common
subsequence of the pairs $\left( \pi _{n},x_{n}\right)$, we may therefore
assume that there exists an $\varepsilon >0$ such that for every $\mu \in
\mathbb{C}$ and $i,n\in \mathbb{N}$ with $i\leq n$,

$$
\left\Vert \pi _{n}\left( \left( x_{n}-\mu \right) b_{0}\right) \right\Vert
\geq \varepsilon
$$

and

$$
\left\Vert \lbrack x_{n},a_{i}]\right\Vert <2^{-n}\text{.}
$$

Thus, for $\theta >0$, $\mu \in \mathbb{C}$, $n\in \mathbb{N}$, and $t\in
\lbrack \theta ,1)$ we have

$$
\left\Vert \pi _{n}\left( \left( tx_{n}-\mu \right) b_{0}\right) \right\Vert
\geq \theta \varepsilon \text{.}
$$

We claim that $\boldsymbol{x}$ is an APE sequence for $\boldsymbol{a}$.
Indeed, let $Y$ be an uncountable $\theta$-separated subset of $\left(
0,1\right) ^{\mathbb{N}}$ for some $\theta >0$. Suppose, toward a
contradiction, that $\alpha _{\boldsymbol{s}}$ and $\alpha _{\boldsymbol{t}}$
are unitarily equivalent for all $\boldsymbol{s}$ and $\boldsymbol{t}$ in $Y$
. Taking a skew-adjoint logarithm of the resulting central unitary, we
obtain an element $z_{\boldsymbol{t},\boldsymbol{s}}$ in the centre of $A^{\ast \ast }$ such that

$$
\exp \left( i\left( x_{\boldsymbol{t}}-x_{\boldsymbol{s}}\right) +z_{
\boldsymbol{t},\boldsymbol{s}}\right) \in M(A)
$$

and hence

$$
y_{\boldsymbol{t},\boldsymbol{s}}:=\exp \left( i\left( x_{\boldsymbol{t}}-x_{
\boldsymbol{s}}\right) +z_{\boldsymbol{t},\boldsymbol{s}}\right) b_{0}\in A
\text{.}
$$

Fix $\boldsymbol{s}\in Y$ and let $\boldsymbol{t}$ and $\boldsymbol{t}
^{\prime }$ be distinct elements of $Y$. Then there exists $m\in \mathbb{N}$
such that $\left\vert t_{m}-t_{m}^{\prime }\right\vert \geq\theta$.
Interchanging $\boldsymbol{t}$ and $\boldsymbol{t}^{\prime }$ if necessary,
we may assume that

$$
t_{m}-t_{m}^{\prime }\geq \theta \text{.}
$$

Since $\pi _{m}$ is an irreducible representation of $A$, there exists $\mu
_{\boldsymbol{t},\boldsymbol{t}^{\prime }}\in \mathbb{C}$ such that

$$
\pi _{m}\left( \exp \left( z_{\boldsymbol{t}^{\prime },\boldsymbol{s}}-z_{
\boldsymbol{t},\boldsymbol{s}}\right) \right) =\mu _{\boldsymbol{t},
\boldsymbol{t}^{\prime }}1
$$

is a scalar multiple of the identity.

Let $\kappa >0$ be obtained from $\theta \varepsilon /2$ as in {prf:ref}`lem-dal-perturbation`. Since $\left\Vert \pi _{n}(b_{0})\right\Vert \geq
f_{n}(0)\geq\varepsilon$, the perturbation lemma, applied in $\pi _{n}[A]$,
shows that for every $t\in \lbrack \theta ,1)$, $n\in \mathbb{N}$, and $\mu
\in \mathbb{C}$,

$$
\left\Vert \pi _{n}\left( \left( \exp \left( itx_{n}\right) -\mu \right)
b_{0}\right) \right\Vert \geq \kappa \text{.}
$$

Thus, we have

$$
\begin{aligned}
\left\Vert y_{\boldsymbol{t},\boldsymbol{s}}-y_{\boldsymbol{t}^{\prime },
\boldsymbol{s}}\right\Vert &= \left\Vert \left( \exp \left( i\left( x_{
\boldsymbol{t}}-x_{\boldsymbol{t}^{\prime }}\right) \right) -\exp \left( z_{
\boldsymbol{t}^{\prime },\boldsymbol{s}}-z_{\boldsymbol{t},\boldsymbol{s}
}\right) \right) b_{0}\right\Vert \\
&\geq \left\Vert \pi _{m}\left( \left( \exp \left( i\left( x_{\boldsymbol{t}
}-x_{\boldsymbol{t}^{\prime }}\right) \right) -\mu _{\boldsymbol{t},
\boldsymbol{t}^{\prime }}\right) b_{0}\right) \right\Vert \\
&\geq \left\Vert \pi _{m}\left( \left( \exp \left( i\left(
t_{m}-t_{m}^{\prime }\right) x_{m}\right) -\mu _{\boldsymbol{t},\boldsymbol{t
}^{\prime }}\right) b_{0}\right) \right\Vert \geq \kappa \text{.}
\end{aligned}
$$

As this holds for every distinct $\boldsymbol{t}$ and $\boldsymbol{t}
^{\prime }$ in $Y$, it contradicts the separability of $A$, concluding the
proof.
:::

The following two lemmas are corrected forms of Lemmas 4.12 and 4.13 of {cite}`Lupini2014`. The first follows from the constructions in
Lemmas 3.6 and 3.7 of {cite}`AkemannPedersen1979`; the second uses the construction
in the proof of Theorem 1, pp. 139–141 of {cite}`Elliott1977`.

:::{prf:lemma} Lemma 8.16 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-quotient

Let $A$ be a separable C*-algebra with $T_{1}$
primitive spectrum $\mathrm{Prim}(A)$. Let $\left( \xi _{n}\right)$ be a
convergent sequence of pairwise distinct separated points in $\mathrm{Prim}
(A)$, where separated is meant in the sense of Section 1 of {cite}`Dixmier1961`. Assume that the sequence is *properly
convergent*: it converges to every one of its cluster points. Set

$$
F:=\bigcap_m\overline{\{\xi_n:n\geq m\}}^{\,\mathrm{Prim}(A)}.
$$

Thus $F$ is nonempty and closed, and is also the set of limits of
every subsequence. Let $I$ be the closed ideal of $A$
corresponding to $F$. If either the quotient $A/I$ does not have continuous
trace, or the multiplier algebra of $A/I$ has nontrivial centre, then $A$
has Property *APE*$^{+}$.
:::

:::{prf:proof}
Put $B=A/I$, and let $q:A\rightarrow B$ be the quotient map. We give the
quantitative part of the constructions in Lemmas 3.6 and 3.7 of {cite}`AkemannPedersen1979`, since this is where the uniformity in the scalar is
obtained. Fix a dense sequence $\left(d_r\right)$ in $A$.

Suppose first that $B$ does not have continuous trace. By Theorem 2.4 of {cite}`AkemannPedersen1979`, $B$ has a nontrivial central sequence. The real and
imaginary parts of a central sequence are central sequences, and so are the
positive and negative parts of a self-adjoint one, since the continuous
functional calculus preserves asymptotic centrality of bounded self-adjoint
sequences; if all four parts were trivial, the original sequence would be
trivial. Hence $B_{+}$ has a nontrivial central sequence. Lemma 3.4 of the
same paper lifts it to a nontrivial central sequence $\left( c_{j}\right)$
of positive contractions in $A$. Fix a strictly positive contraction $b_{0}$
in $A$. The strict-topology criterion and Lemma 2.1 of {cite}`AkemannPedersen1979` show that, after passing to a subsequence, there is $\varepsilon>0$ such that

$$
\inf_{w\in Z(M(B))}\|(q(c_j)-w)q(b_0)\|>\varepsilon \qquad(j\in\mathbb{N}).
$$

Here is the boundedness point in this argument. Since $0\leq q(c_j)\leq1$,
the infimum may be restricted to positive central contractions: applying the
pointwise metric projection $\mathbb{C}\rightarrow[0,1]$ to a central
multiplier $w$ can only decrease $\|(q(c_j)-w)q(b_0)\|$. If the displayed
separation failed, positive central contractions $w_j$ could be chosen for
which this norm tends to zero. The differences $q(c_j)-w_j$ are bounded and
self-adjoint, so the corresponding left products also tend to zero; since $q(b_0)$ is strictly positive, the strict-topology criterion would make the
sequence $q(c_j)$ trivial. This proves the display. Since $\widetilde
q(Z(M(A)))\subseteq Z(M(B))$, it follows that

$$
\left\Vert q\left(\left(c_{j}-z\right)b_{0}\right)\right\Vert >\varepsilon
$$ (eq-dal-quotient-central-separation)

for every $j$ and every $z\in Z(M(A))$, where $\widetilde q:M(A)\rightarrow
M(B)$ denotes the multiplier extension. By passing to a further subsequence,
we also arrange that

$$
\|[c_j,d_r]\|<2^{-j}\qquad(r\leq j).
$$

For each $P\in\mathrm{Prim}(A)$ choose an irreducible representation $\pi _P$ with kernel $P$, and abbreviate $\pi _{\xi_k}$ to $\pi _k$. We use
the same symbols for their strict extensions to $M(A)$. We claim that for
every $j$ and $k_{0}$ there is $k>k_{0}$ such that

$$
\inf_{\lambda\in\mathbb{C}} \left\Vert\pi _{k}\left(\left(c_{j}-\lambda\right)b_{0}\right) \right\Vert>\frac{
\varepsilon}{2}.
$$ (eq-dal-quotient-fibre-separation)

Otherwise choose, for all $k>k_{0}$, a scalar $\lambda _{k}$ for which the
displayed norm is at most $\varepsilon/2+2^{-k}$. The sequence $\left(\lambda
_{k}\right)$ is bounded: if $\rho\in F$, strict positivity gives $\|\pi _{\rho}(b_{0})\|>0$, and lower semicontinuity gives a uniform positive lower
bound for $\|\pi _{k}(b_{0})\|$ eventually, while

$$
|\lambda _{k}|\,\|\pi _{k}(b_{0})\| \leq \|\pi _{k}((c_{j}-\lambda
_{k})b_{0})\|+ \|\pi _{k}(c_{j}b_{0})\|.
$$

Pass to a subsequence for which $\lambda _{k}\rightarrow\lambda$. Since

$$
\|\pi _k((c_j-\lambda)b_0)\| \leq\|\pi _k((c_j-\lambda_k)b_0)\|
+|\lambda_k-\lambda|\,\|\pi _k(b_0)\|,
$$

the right-hand side has limit superior at most $\varepsilon/2$. Since this
subsequence converges to every $\rho\in F$, lower semicontinuity of $P\mapsto\|a+P\|$ gives

$$
\left\Vert\pi _{\rho}\left(\left(c_{j}-\lambda\right)b_{0}\right)
\right\Vert\leq\frac{\varepsilon}{2}\qquad(\rho\in F).
$$

Taking the supremum over $F=\mathrm{Prim}(B)$ contradicts
{eq}`eq-dal-quotient-central-separation` with $z=\lambda1$.

Using {eq}`eq-dal-quotient-fibre-separation`, choose recursively a
subsequence, still denoted by $\left(\xi _{j}\right)$, for which the
corresponding $\pi _{j}$ satisfies that estimate with $c_{j}$. As in Lemma 3.6 of {cite}`AkemannPedersen1979`, separatedness permits a further
subsequence and pairwise disjoint open sets $G_{j}\subseteq\mathrm{Prim}(A)$
with $\xi _{j}\in G_{j}$. Let $J_{j}$ be the ideal corresponding to $G_{j}$.
Because $\mathrm{Prim}(A)$ is $T_1$, $\xi_j$ is maximal. Hence $\pi _j(A)$
is simple, and $\pi _j(J_j)=\pi _j(A)$ because $J_j\not\subseteq\xi_j$.
If $\left(u_{j,\alpha}\right)_\alpha$ is a quasicentral approximate unit of $J_j$, it follows that $\pi _j(u_{j,\alpha})$ is an approximate unit of $\pi _j(A)$. Choosing $\alpha$ sufficiently large and setting

$$
x_j=u_{j,\alpha}c_ju_{j,\alpha},
$$

we obtain positive contractions $x_j\in J_j$ such that

$$
\|[x_{j},d_{r}]\|<2^{-j}\quad(r\leq j), \qquad \left\Vert\pi _{j}\left(\left(c_{j}-x_{j}\right)b_{0}\right) \right\Vert<\frac{\varepsilon
}{4}.
$$

This is the localisation step in the second paragraph of the proof of
Lemma 3.6 of {cite}`AkemannPedersen1979`. Consequently $\left(x_{j}\right)$ is
central, the $x_{j}$'s are pairwise orthogonal, $x_{j}\in\ker(\pi _{l})$
for $j\ne l$, and

$$
\inf_{\lambda\in\mathbb{C}} \left\Vert\pi _{j}\left(\left(x_{j}-\lambda\right)b_{0}\right) \right\Vert>\frac{
\varepsilon}{4}\qquad(j\in\mathbb{N}).
$$ (eq-dal-quotient-final-separation)

It remains to treat the case $Z(M(B))\ne\mathbb{C}1$. By the Dauns–Hofmann
theorem (Theorem 3 of {cite}`ElliottOlesen1974`), $Z(M(B))$ is isomorphic to $C_{b}(\mathrm{Prim}(B))=C_{b}(F)$, so this hypothesis provides a nonconstant
real-valued element of $Z(M(B))$; composing it with a suitable affine map
and truncating into $[0,1]$ yields a positive central contraction whose
values at two *distinct* points $\rho _{0},\rho _{1}\in F$ are
respectively $0$ and $1$. The multiplier-lifting
result used in Lemma 3.7 of {cite}`AkemannPedersen1979` lifts it to a positive
contraction $h\in M(A)$ with $\widetilde q(h)$ central and with the same two
scalar values at $\rho _{0}$ and $\rho _{1}$; here one uses that $\widetilde q$
maps $M(A)$ *onto* $M(B)$, $A$ being separable, which is the opening step
of the proof of Lemma 3.7 of {cite}`AkemannPedersen1979`. As in the first case,
boundedness of the witnessing scalars below follows from the fact that $\left\Vert \pi _{k}(b_{0})\right\Vert$ is bounded below near $\rho _{0}$
and $\rho _{1}$. For a strictly positive contraction $b_{0}$ put

$$
c=\min\{\|\pi _{\rho _{0}}(b_{0})\|, \|\pi _{\rho _{1}}(b_{0})\|\}>0.
$$

For all sufficiently large $k$ one has

$$
\inf_{\lambda\in\mathbb{C}} \|\pi _{k}((h-\lambda)b_{0})\|\geq\frac c4.
$$ (eq-dal-center-fibre-separation)

For if this failed, boundedness of the witnessing scalars and passage to a
convergent subsequence, followed by lower semicontinuity at both $\rho _0$
and $\rho _1$, would give

$$
|\lambda|\,\|\pi _{\rho _0}(b_{0})\|\leq c/4, \qquad
|1-\lambda|\,\|\pi _{\rho _1}(b_{0})\|\leq c/4,
$$

which is impossible because $\max\{|\lambda|,|1-\lambda|\}\geq1/2$.

We now arrange centrality before making the cut-downs. For $m\in\mathbb{N}$
set

$$
K_m:=\bigcup_{r\leq m}\left\{P\in\mathrm{Prim}(A):
\|\pi _P([h,d_r])\|\geq2^{-m}\right\}.
$$

These sets are compact and disjoint from $F$, because $\widetilde q(h)$ is
central. Moreover

$$
F_n:=F\cup\{\xi_k:k\geq n\}
$$

is closed for every $n$; this is the separated-point argument in the first
paragraph of the proof of Lemma 3.7 of {cite}`AkemannPedersen1979`. Hence, by
compactness, $K_m\cap F_n=\varnothing$ for some $n$. A diagonal passage to a
subsequence therefore gives

$$
\|\pi _k([h,d_r])\|<2^{-k}\qquad(r\leq k).
$$

After passing to one more subsequence, choose pairwise disjoint open sets $G_k$ with $\xi_k\in G_k$, and let $J_k$ be their corresponding ideals.

Finally perform the two quasicentral cut-downs from the second paragraph of
the proof of Lemma 3.7 of {cite}`AkemannPedersen1979`. Fix $k$. Let $(u_\alpha)_\alpha$ be an approximate unit for $\ker(\pi _k)$ that is
quasicentral relative to the separable C*-subalgebra of $M(A)$ generated by $A$,
$h$ and the $d_{r}$, and put $h_k:=h^{1/2}(1-u_\alpha)h^{1/2}$ for $\alpha$
large. Since $\pi _k(u_\alpha)=0$ and the strict extension of $\pi _k$ is
unital, one has $\pi _k(h_k)=\pi _k(h)$ *exactly*, for every $\alpha$,
while

$$
\lim_\alpha\bigl\|h^{1/2}(1-u_\alpha)h^{1/2}d_r
-d_rh^{1/2}(1-u_\alpha)h^{1/2}\bigr\|=\|\pi _k([h,d_r])\|<2^{-k}
\qquad(r\leq k),
$$

so this cut-down converts the pointwise commutator bound just obtained into
a norm bound. Now let $(v_\alpha)_\alpha$ be an approximate unit for $J_k$,
quasicentral relative to the same subalgebra. As in the first case, $\mathrm{Prim}(A)$ being $T_{1}$ makes $\xi _{k}$ maximal, so $\pi _k(A)$ is
simple and $\pi _k(J_k)=\pi _k(A)$; hence $(\pi _k(v_\alpha))_\alpha$ is an
approximate unit for $\pi _k(A)$. Putting $x_k:=v_\alpha h_kv_\alpha$ for $\alpha$ large therefore produces positive contractions $x_{k}\in J_{k}$ with

$$
\|[x_{k},d_{r}]\|<2^{-k}\quad(r\leq k), \qquad \|\pi _k((h-x_k)b_0)\|<c/8.
$$

Thus the first cut-down preserves the $\pi _k$-image and makes the
commutators of $h_k$ with $d_{1},\ldots ,d_{k}$ small in norm, and the second
one puts $x_k$ in $J_k$. Consequently
$(x_k)$ is a central sequence, the $x_k$'s are pairwise orthogonal because
the $G_k$ are disjoint, and they have the required cross-kernel property.
Discarding the finitely many $k$ for which
{eq}`eq-dal-center-fibre-separation` may fail, that estimate gives

$$
\inf_{k}\inf_{\lambda\in\mathbb{C}} \|\pi _k((x_k-\lambda)b_0)\|\geq c/8.
$$

Together with {eq}`eq-dal-quotient-final-separation`, which was established
under the other hypothesis, this proves Property APE$^{+}$ in either case.
:::

:::{prf:lemma} Lemma 8.17 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-omega

Let $A$ be a separable C*-algebra with $\mathrm{Prim}(A)$
homeomorphic to $\omega +1$, i.e., the one-point compactification of a
countable discrete space. If $A$ has an outer derivation, then $A$ has
Property *APE*$^{+}$.
:::

:::{prf:proof}
Write

$$
\mathrm{Prim}(A)=\left\{ t_{n}:n\in\mathbb{N}\right\}\mathbin{\dot\cup}
\left\{ t_{\infty}\right\},
$$

where the points $t_{n}$ are isolated. For every $s\in\mathrm{Prim}(A)$
choose an irreducible representation $\pi_s$ with kernel $s$, and abbreviate
$\pi_{t_n}$ to $\pi_n$. By {prf:ref}`thm-dal-aep`, there is a nontrivial
summable central sequence $\left(a_{j}\right)$ of positive contractions. Fix
a strictly positive contraction $b_{0}\in A$. By the strict-topology
criterion and Lemma 2.1 of {cite}`AkemannPedersen1979`, after passing to a
subsequence there is $\varepsilon>0$ such that

$$
\inf\left\{\|(a_j-z)b_0\|:z\in Z(M(A))_{\mathrm{sa}},\ \|z\|\leq1\right\}
>4\varepsilon
$$ (eq-dal-omega-central-distance)

for every $j$. Otherwise central self-adjoint contractions could be chosen
so that $a_j-z_j$ converges strictly to zero, contradicting nontriviality.

We recall explicitly the fibre-localisation step in the proof of
Theorem 1, pp. 138 and 141 of {cite}`Elliott1977`. For a positive contraction $a$ it is enough, in minimising

$$
\|\pi_t((a-\lambda)b_0)\|,
$$

to take $\lambda\in[0,1]$: if $P:\mathbb{C}\rightarrow \lbrack 0,1]$ denotes
the metric projection and $\lambda \notin \lbrack 0,1]$, then $h\left(
x\right) :=\left( x-P(\lambda )\right) \left( x-\lambda \right) ^{-1}$
defines a function of modulus at most $1$ on $\left[ 0,1\right] \supseteq
\mathrm{sp}(\pi _{t}(a))$, and

$$
\pi _{t}\left( \left( a-P(\lambda )\right) b_{0}\right) =h\left( \pi
_{t}\left( a\right) \right) \pi _{t}\left( \left( a-\lambda \right)
b_{0}\right) \text{.}
$$

Suppose that every fibre admits a scalar $\lambda_t \in[0,1]$ satisfying $\|\pi_t((a-\lambda_t)b_0)\|\leq2\varepsilon$. The local upper-semicontinuity
step used on page 138 gives a neighbourhood $U_t$ on which the same scalar
satisfies

$$
\|\pi_s((a-\lambda_t)b_0)\|<3\varepsilon\qquad(s\in U_t).
$$

Choose a locally finite partition of unity $\left(f_i\right)$ subordinate to
a refinement of this cover and scalars $\lambda_i\in[0,1]$ associated with
the corresponding members. By the Dauns–Hofmann theorem,

$$
z:=\sum_i f_i\lambda_i
$$

is a self-adjoint central contraction, and the fibrewise triangle inequality
gives $\|(a-z)b_0\|\leq3\varepsilon$. Applied to $a=a_j$, this contradicts
{eq}`eq-dal-omega-central-distance`. Hence for every $j$ some $s_j\in \mathrm{
Prim}(A)$ satisfies

$$
\inf_{\lambda\in\mathbb{C}}\|\pi_{s_j}((a_j-\lambda)b_0)\|>2\varepsilon.
$$

The function

$$
t\longmapsto\inf_{\lambda\in[0,1]} \|\pi_t((a_j-\lambda)b_0)\|
$$

is lower semicontinuous: the norm is jointly lower semicontinuous in $\left(t,\lambda\right)$ and the parameter set is compact. Since the isolated
points $t_n$ are dense, after decreasing $\varepsilon$ we may therefore
choose indices $k(j)$ such that

$$
\inf_{\lambda\in\mathbb{C}}\left\Vert \pi _{k(j)}\left( \left(
a_{j}-\lambda\right)b_{0}\right) \right\Vert \geq\varepsilon
$$

for every $j$.

Each fixed value occurs only finitely often among the indices $k(j)$.
Indeed, otherwise the image of a subsequence of $\left( a_{j}\right)$ in
the corresponding simple quotient would be a summable central sequence. It
is trivial by Lemma 3.3 of {cite}`AkemannPedersen1979`, contradicting the
displayed estimate. Passing to a further subsequence, we may therefore
assume that the indices $k(j)$ are pairwise distinct.

Since $t_{k(j)}$ is isolated and closed, the simple quotient with primitive
spectrum $\left\{t_{k(j)}\right\}$ is a direct summand of $A$. Let $p_{j}$
be the corresponding central multiplier projection and set

$$
x_{j}:=p_{j}a_{j}.
$$

The projections $p_{j}$ are pairwise orthogonal and $\pi_{k(j)}(p_j)=1$.
Hence $\left( x_{j}\right)$ is a central sequence of pairwise orthogonal
positive contractions, $x_{j}\in\ker(\pi _{k(l)})$ when $j\neq l$, and

$$
\inf_{\lambda\in\mathbb{C}}\left\Vert \pi _{k(j)}\left( \left(
x_{j}-\lambda\right)b_{0}\right) \right\Vert \geq\varepsilon.
$$

Thus $\left( \pi _{k(j)}\right)$, $b_{0}$, and $\left( x_{j}\right)$
witness Property APE$^{+}$.
:::

(sec-dal-proof-of-dichotomy)=
### The dichotomy theorem

The following result provides in particular a proof of {prf:ref}`thm-dal-main`. It is a refinement of the Akemann–Elliott–Pedersen Theorem
characterizing C*-algebras with outer derivations; see {prf:ref}`thm-dal-aep`.

:::{prf:theorem} Theorem 8.18 of {cite}`LupiniDerivationLength2026`
:label: thm-dal-main-long

Let $A$ be a separable C*-algebra. The following
assertions are equivalent:

1. $A$ has an outer derivation;
2. $A$ has an outer derivable automorphism;
3. $A$ has Property *APE*;
4. the relation of multiplier equivalence of (contractive) *-derivations
   of $A$ is not $c_{0}$-orthogonal;
5. the relation $E_{\mathrm{Aut}}$ on $2\mathrm{Ball}(
   \mathrm{aut}(A))$ is not $c_{0}$-orthogonal;
6. the relation $E_{0}^{\mathbb{N}}$ of tail equivalence of countably
   many binary sequences is Borel reducible to the relation of multiplier
   equivalence of (contractive) *-derivations of $A$;
7. the relation $E_{0}^{\mathbb{N}}$ is Borel reducible to the coded
   relation $E_{\mathrm{Aut}}$ on $2\mathrm{Ball}(\mathrm{aut}(A))$,
   and hence to unitary equivalence of derivable automorphisms in the sense of
   {prf:ref}`def-dal-derivable-reduction`.
:::

:::{prf:proof}
(1)$\Rightarrow$(3). Suppose that $A$ has an outer derivation. If $\mathrm{
Prim}(A)$ is not $T_{1}$, the conclusion follows from {prf:ref}`cor-dal-nott1`. We may therefore assume that $\mathrm{Prim}(A)$ is $T_{1}$
.

By the contrapositive of Theorem 16 of {cite}`Elliott1977`, either $\mathrm{Prim}(A)$ is not Hausdorff, or there is an ideal $J$ of $A$ such
that the quotient $B=A/J$ has $\mathrm{Prim}(B)$ homeomorphic to $\omega+1$
and $B$ has an outer derivation. If such a quotient exists, then $B$ has
Property APE$^{+}$ by {prf:ref}`lem-dal-omega`, hence Property APE by {prf:ref}`lem-dal-ape`; liftability ({prf:ref}`lem-dal-lifting`) shows that $A$ has
Property APE

. We may therefore assume that no such quotient exists, in which case $\mathrm{Prim}(A)$ is not Hausdorff.

It remains to consider the case in which $\mathrm{Prim}(A)$ is $T_{1}$ but
not Hausdorff. Choose distinct points $\rho _{0},\rho _{1}$ which do not
have disjoint neighbourhoods. The separated points are dense in $\mathrm{Prim}
(A)$: Dixmier proves this for the spectrum $\widehat{A}$ (Proposition 1 of {cite}`Dixmier1961`), and the topology of $\widehat{A}$ is the inverse
image of that of $\mathrm{Prim}(A)$ under the canonical surjection $p:
\widehat{A}\rightarrow \mathrm{Prim}(A)$, so that a point of $\widehat{A}$
is separated if and only if its image is, and $p$ maps dense sets onto dense
sets. Using this density, and passing to a subsequence as in Lemma 12 of {cite}`Elliott1977`, one obtains a sequence $\left( \xi _{n}\right)$ of
pairwise distinct separated points which is properly convergent, with
the same set of limits for every subsequence. Its closed set of limits is

$$
F:=\left\{ \rho\in\mathrm{Prim}(A):\left( \xi _{n}\right) \text{ converges
to }\rho\right\},
$$

which agrees with the cluster set $\bigcap_m\overline{\{\xi_n:n\geq
m\}}$ appearing in {prf:ref}`lem-dal-quotient`, by proper convergence.
Here the sequence $(\xi_n)$ may be chosen so that $F$ has at least two
points. Indeed, $\mathrm{Prim}(A)$ is second countable; choose decreasing
neighbourhood bases $(U_n)$ at $\rho _{0}$ and $(V_n)$ at $\rho _{1}$. Since $\rho _{0}$ and $\rho _{1}$ have no disjoint neighbourhoods, each $U_n\cap V_n$
is a nonempty open set, so by density it contains a separated point $\xi
_{n}$. No value can be repeated infinitely often: if $\xi$ occurred for
infinitely many $n$ then $\xi \in U_{n}\cap V_{n}$ for cofinally many $n$,
whence $\rho _{0},\rho _{1}\in \overline{\left\{ \xi \right\} }=\left\{ \xi
\right\}$ by $T_{1}$, contradicting $\rho _{0}\neq \rho _{1}$; passing to a
subsequence we may therefore take the $\xi _{n}$ pairwise distinct. Then $\xi
_{n}\rightarrow \rho _{0}$ and $\xi _{n}\rightarrow \rho _{1}$, so $\rho
_{0},\rho _{1}\in F$. Finally, as in the proof of Lemma 12 of {cite}`Elliott1977`, pass to a further subsequence along which the closed
sets $\overline{\left\{ \xi _{n}\right\} }$ converge in the Fell topology,
which is compact and second countable; the limit is then the set of limits of
every further subsequence, that is, the convergence is proper. Subsequences of
a convergent sequence still converge, so $\rho _{0},\rho _{1}$ remain in $F$. Let $I$ be the closed ideal corresponding
to $F$. Since $F$ contains at least two points, $A/I$ is nonsimple. If $A/I$
has continuous trace, then (Lemma 3.1 and Theorem 3.9 of {cite}`AkemannPedersen1979`) imply that the centre of $M(A/I)$ is nontrivial. If $A/I$ does not have continuous trace, the other alternative in {prf:ref}`lem-dal-quotient` applies. Thus, in both cases, $A$ has Property APE$^{+}$,
and hence Property APE by {prf:ref}`lem-dal-ape`. This concludes the proof
of the implication (1)$\Rightarrow$(3).

It remains to close the cycle. {prf:ref}`lem-dal-ape-orthogonality` gives
(3)$\Rightarrow$(4) and (3)$\Rightarrow$(5), and also (3)$\Rightarrow$(6)
and (3)$\Rightarrow$(7); moreover (4)$\Rightarrow$(6) and
(5)$\Rightarrow$(7) follow from {prf:ref}`cor-dal-shani`, since $E_{
\mathrm{aut}}$ is analytic and $E_{\mathrm{Aut}}$ is Borel, and these are the
implications that carry (4) and (5) back into the cycle. For
(6)$\Rightarrow$(1): if every derivation of $A$ were inner, then multiplier
equivalence of *-derivations would have a single class, and $E_{0}^{\mathbb{N
}}$ is not Borel reducible to a relation with one class. The same argument
gives (7)$\Rightarrow$(2): if $E_{0}^{\mathbb{N}}\leq _{B}E_{\mathrm{Aut}}$,
then $E_{\mathrm{Aut}}$ has at least two classes, so there are $\delta
,\delta ^{\prime }\in 2\mathrm{Ball}(\mathrm{aut}(A))$ with $\exp (\delta
)\circ \exp (\delta ^{\prime })^{-1}\notin \mathrm{Inn}(A)$, and hence at
least one of the derivable automorphisms $\exp (\delta )$, $\exp (\delta
^{\prime })$ is outer. Finally (2)$\Rightarrow$(1) is immediate, since an
outer derivable automorphism $\exp (\delta )$ has $\delta$ outer.
:::

:::{prf:theorem} Theorem 8.2 of {cite}`LupiniDerivationLength2026`
:label: thm-dal-main

Let $A$ be a separable C*-algebra. Let $E$ be either the
relation of multiplier equivalence of (contractive) *-derivations of $A$, or
the relation of unitary equivalence of derivable automorphisms of $A$. Then
either $E$ is trivial, or the relation $E_{0}^{\mathbb{N}}$ of tail
equivalence of countably many binary sequences is Borel reducible to $E$.
:::

:::{prf:proof}
(Added for the encyclopaedia: the preprint obtains {prf:ref}`thm-dal-main` from {prf:ref}`thm-dal-main-long`
without writing out the deduction.) If $A$ has an outer derivation, the
implications (1)$\Rightarrow$(6) and (1)$\Rightarrow$(7) of {prf:ref}`thm-dal-main-long` give
Borel reductions of $E_{0}^{\mathbb{N}}$ to both relations. Otherwise
every *-derivation of $A$ is multiplier equivalent to $0$, so that multiplier
equivalence of (contractive) *-derivations of $A$ has a single class; and,
by (2)$\Rightarrow$(1) of {prf:ref}`thm-dal-main-long`, every derivable automorphism of $A$ is
inner, so that any two of them are unitarily equivalent, and unitary
equivalence of derivable automorphisms of $A$ has a single class as well.
In this case, therefore, $E$ is trivial.
:::

In the proof of {prf:ref}`thm-dal-main` we will provide several
equivalent characterizations of separable C*-algebras with outer
derivations; see {prf:ref}`thm-dal-main-long`. One of these is Property
APE, a variation of Property AEP introduced in Definition 4.4 of {cite}`Lupini2014`. A
major ingredient in the proof of {prf:ref}`thm-dal-main` is Shani's
Dichotomy Theorem for the relation $E_{0}^{\mathbb{N}}$ (Theorem 1.1 of {cite}`Shani2024`).

:::{prf:theorem} LogicArtificialis, Theorem 8.2 of {cite}`LupiniDerivationLength2026`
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
dichotomy theorem of Shani for $E_0^{\mathbb N}$ then gives the reduction.

(sec-dal-derivation-and-automorphism-lengths)=
### Derivation and automorphism lengths

In the *unital* case, one can rephrase {prf:ref}`thm-dal-main` in
terms of derivation and automorphism length. The following result
characterizing the separable unital C*-algebras $A$ of automorphism length $0$, i.e., such that $\mathrm{Inn}(A)$ is closed in $\mathrm{Aut}(A)$, is a
consequence of Theorem 0.8 of {cite}`RaeburnRosenberg1988`, Theorem 1.2 of {cite}`Lupini2014`, and Theorem 6.3.1 of {cite}`Gao2009`; see
also Theorem 3.1 of {cite}`Phillips1987`.

:::{prf:theorem} Theorem 0.8 of {cite}`RaeburnRosenberg1988`, Theorem 1.2 of {cite}`Lupini2014` and Theorem 6.3.1 of {cite}`Gao2009`
:label: thm-dal-outer-unital

Let $A$ be a separable unital C*-algebra. The
following assertions are equivalent:

1. $A$ has continuous trace;
2. $A$ has automorphism length $0$, i.e., $\mathrm{Inn}(A)$ is closed in $\mathrm{Aut}(A)$;
3. the relation of unitary equivalence of automorphisms of $A$ is
   classifiable by countable structures;
4. $E_{0}$ is not Borel reducible to the relation of unitary equivalence
   of automorphisms of $A$.
:::

We extend this by characterizing the separable unital C*-algebras $A$ whose
automorphism length is at most $1/2$ or at most $1$, and ruling out $1/2+\varepsilon$ as a possible value of the automorphism length.

:::{prf:theorem} LogicArtificialis, Theorem 8.4 of {cite}`LupiniDerivationLength2026`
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
(1)$\Rightarrow$(2). If $\alpha$ is an automorphism of $A$ such that $\left\Vert \alpha -\mathrm{id}_{A}\right\Vert <2$, then $\alpha$ is
*derivable *(Theorem 8.7.7 of {cite}`Pedersen2018`). Thus, there exists
a *-derivation $\delta$ of $A$ such that $\alpha =\exp \left( \delta
\right)$. Since by assumption $\delta$ is inner, also $\alpha$ must be
inner. Let $\left( u_{n}\right)$ be a dense sequence in $U(A)$. Then we
have that an automorphism $\alpha$ of $A$ is inner if and only if there
exists $n\in \mathbb{N}$ such that $\left\Vert \mathrm{Ad}\left(
u_{n}\right) -\alpha \right\Vert \leq 1$. This shows that $\mathrm{Inn}(A)$
is $\boldsymbol{\Sigma }_{2}^{0}$ in $\mathrm{Aut}(A)$.

(2)$\Rightarrow$(3). Obvious.

(3)$\Rightarrow$(4). By Theorem 8.5.2 of {cite}`Gao2009`,
$E_0^{\mathbb{N}}$ is not Borel reducible to any
$\boldsymbol\Sigma^0_3$ equivalence relation. If
$\mathrm{Inn}(A)\in\boldsymbol\Sigma^0_3(\mathrm{Aut}(A))$,
continuity of $(\alpha,\beta)\mapsto\alpha^{-1}\beta$ makes its
coset relation $\boldsymbol\Sigma^0_3$. The required nonreducibility
follows directly.

(4)$\Rightarrow$(1). If $A$ has an outer derivation, then by {prf:ref}`thm-dal-main`, $E_{0}^{\mathbb{N}}$ is Borel reducible to the relation of
unitary equivalence of automorphisms of $A$.

The equivalence of (a) and (b) is the equivalence of (i) and (iv) in
Theorem 5.3 of {cite}`KadisonLanceRingrose1967`; in the language of lengths this is
{prf:ref}`prop-dal-klr`(1), which asserts the equivalence of (a)
and (c). The equivalence of (b) and (c) follows from
{prf:ref}`lem-dal-phantom-automorphism-1`.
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
the first phantom subgroup of $\operatorname{Out}(A)$.

:::{prf:corollary} LogicArtificialis, Corollary 8.5 of {cite}`LupiniDerivationLength2026`
:label: cor-la-der-excluded-values

The automorphism length of a separable unital C*-algebra $A$ is neither
$\tfrac12+\varepsilon$ nor $\tfrac32-\varepsilon$, and
$\ell_{\operatorname{Aut}}(A)\leq1$ implies
$\ell_{\operatorname{aut}}(A)\leq\ell_{\operatorname{Aut}}(A)$
(Corollary 8.5 of {cite}`LupiniDerivationLength2026`).
:::

:::{prf:proof}
We first observe that below the value $3/2$ the automorphism length
coincides with the Borel class of $\mathrm{Inn}(A)$ in $\mathrm{Aut}(A)$: by
{prf:ref}`thm-dal-lupini-complexity` the two can differ only at the pair $\left( \sigma +1/2,\sigma +1/2+\varepsilon \right)$ with $\sigma$ a
*successor* ordinal, and no such value is smaller than $3/2$.

We treat the two excluded values separately, beginning with $3/2-\varepsilon$, whose exclusion does not use any assumption on $\mathrm{
Inn}(A)$. An exact value $\ell _{\mathrm{Aut}}(A)=3/2-\varepsilon$ means
that $\mathrm{Inn}(A)$ belongs to $\Gamma _{3/2-\varepsilon }=
\boldsymbol{\Pi }_{3}^{0}\cup \boldsymbol{\Sigma }_{3}^{0}$ but not to $\Gamma _{1}=\boldsymbol{\Pi }_{3}^{0}$; so $\mathrm{Inn}(A)\in \boldsymbol{\Sigma }
_{3}^{0}(\mathrm{Aut}(A))$, and {prf:ref}`thm-la-der-unital` gives $\mathrm{out}(A)=0$ and hence $\ell _{\mathrm{Aut}}(A)\leq 1/2$, contradicting
$3/2-\varepsilon >1$.

For the value $1/2+\varepsilon$ we may assume that $\mathrm{Inn}(A)$ is $\boldsymbol{\Pi }_{3}^{0}$, since otherwise $\ell _{\mathrm{Aut}}(A)>1$.
By Amended Theorem 1.1 of {cite}`LupiniErratum2026`, if $\mathrm{Inn}(A)$ is $\boldsymbol{\Pi }_{3}^{0}$ and not closed, then its complexity class is
either $\boldsymbol{\Sigma }_{2}^{0}$, or $D(\boldsymbol{\Pi }_{2}^{0})$, or
$\boldsymbol{\Pi }_{3}^{0}$, corresponding to the values $1/2$, $1/2+\varepsilon$, and $1$ for the automorphism length. By {prf:ref}`thm-la-der-unital`, such a complexity class cannot be $D(\boldsymbol{\Pi }
_{2}^{0})$, since $D(\boldsymbol{\Pi }_{2}^{0})\subseteq \boldsymbol{\Sigma }
_{3}^{0}$ would force $\mathrm{out}(A)=0$ and hence the exact class $\boldsymbol{\Sigma }_{2}^{0}$.

If $\ell _{\mathrm{Aut}}\left( A\right) \leq 1/2+\varepsilon$ then
$\ell _{\mathrm{Aut}}\left( A\right) \leq 1/2$ as just established.
This implies $\mathrm{out}\left( A\right) =0$ and $\ell _{\mathrm{aut}
}\left( A\right) =0$ by {prf:ref}`thm-la-der-unital`. If $\ell _{
\mathrm{Aut}}\left( A\right) \leq 1$ then $\ell _{\mathrm{aut}
}\left( A\right) \leq 1$ by {prf:ref}`prop-dal-klr`.
:::

*Proof summary.* Below $\tfrac32$ the automorphism length is the Borel
class of $\operatorname{Inn}(A)$ in $\operatorname{Aut}(A)$. The value
$\tfrac32-\varepsilon$ would make $\operatorname{Inn}(A)$ a
$\boldsymbol\Sigma^0_3$ set, and the value $\tfrac12+\varepsilon$ a
$D(\boldsymbol\Pi^0_2)$ set, hence again $\boldsymbol\Sigma^0_3$; by
{prf:ref}`thm-la-der-unital` both force every derivation to be inner and
the length to be at most $\tfrac12$. The amended classification of the
complexity classes of Polishable subgroups lists the classes that remain.

:::{prf:theorem} LogicArtificialis, Theorem 8.3 of {cite}`LupiniDerivationLength2026`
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
structures.
The conclusion of {prf:ref}`cor-la-der-excluded-values` does not
hold if $A$ is not unital. A construction of a separable continuous trace
C*-algebra such that $\mathrm{Inn}(A)$ has complexity class $D(\boldsymbol{
\Pi }_{2}^{0})$ in $\mathrm{Aut}(A)$ is described in work in
preparation {cite}`BergfalkLupiniPanagiotopoulos2026`.

*Note.* This assertion is corrected in [](#sec-spectral-ranks): by
{prf:ref}`thm-la-spr-continuous-trace`, the automorphism length of a separable
continuous-trace C*-algebra is an ordinal or a half-stage value, so its inner
automorphisms never form a subset of exact class $D(\boldsymbol\Pi^0_2)$ in
$\operatorname{Aut}(A)$ ({prf:ref}`rem-la-spr-corrections`).

For algebras of type I the two low values of the dynamical length cannot
separate.

:::{prf:corollary} Unital type I algebras, Remark 2.3 of {cite}`LupiniScattered2026`
:label: cor-dal-type-i-zero

Let $A$ be a separable unital C*-algebra of type I. If
$\ell_{\operatorname{aut}}(A)=0$, that is, every $*$-derivation of $A$ is
inner, then $A$ has continuous trace and $\operatorname{Inn}(A)$ is closed in
$\operatorname{Aut}(A)$. Consequently $\ell(A)\neq(0,\tfrac12)$: either
$\ell(A)=(0,0)$ or $\ell_{\operatorname{aut}}(A)\geq1$.
:::

:::{prf:proof}
Every bounded derivation $\delta$ of $A$ is $\delta_1+i\delta_2$, where
$\delta^*(a)=\delta(a^*)^*$, $\delta_1=(\delta+\delta^*)/2$ and
$\delta_2=(\delta-\delta^*)/(2i)$ are $*$-derivations; so every derivation of
$A$ is inner. By {prf:ref}`thm-dal-aep`, $A=B\oplus C$, where $B$ has continuous trace and
$C$ is the $c_0$-direct sum of a family $(C_i)_{i\in I}$ of simple C*-algebras.
The algebra $C$ is a quotient of the unital algebra $A$, so it is unital; the
unit of a $c_0$-direct sum has norm one in every coordinate, so the family is
finite. Each $C_i$ is a quotient of $A$. Since $A$ is separable and of type I,
it is postliminal by {prf:ref}`thm-glimm-type-i`, so every quotient of $A$
is postliminal ({prf:ref}`prop-type-i-elementary`), hence of type I by
{prf:ref}`thm-glimm-type-i` again. A simple C*-algebra of type I is
isomorphic to $\mathcal K(H)$ for a Hilbert space $H$
({prf:ref}`prop-type-i-elementary`); as $C_i$ is unital, the identity
of $H$ is compact and $H$ is finite-dimensional, so $C_i$ is a matrix algebra.

A matrix algebra has continuous trace: its spectrum is a single point, and
every positive element has finite trace in its irreducible representation.
A finite direct sum of algebras with continuous trace has continuous trace,
since its spectrum is the disjoint union of the spectra of the summands, each
open and closed, and the trace function of a positive element is computed on
each summand separately. Hence $A$ has continuous trace, and
{prf:ref}`thm-la-der-continuous-trace` gives $\ell_{\operatorname{Aut}}(A)=0$,
that is, $\operatorname{Inn}(A)$ is closed in $\operatorname{Aut}(A)$, and
$\ell(A)=(0,0)$. When $\ell_{\operatorname{aut}}(A)\neq0$, the definition of the
derivation length gives $\ell_{\operatorname{aut}}(A)\geq1$.
:::

(sec-dal-comparison)=
## Comparison

We prove equality of positive derivation and automorphism lengths and
of the relative Borel complexities at every canonical stage. The local
comparison estimates yield preliminary bounds. Scalar coboundary models
and integral separation then give equality of the first-phantom Solecki
ranks, which removes both strict alternatives in those bounds.
The final conclusions are {prf:ref}`thm-la-der-equality` and {prf:ref}`prop-la-der-stagewise`.

(sec-dal-comparison-from-derivations-to-automorphisms)=
### From derivations to automorphisms

Let $A$ be a separable unital C*-algebra. We now establish that the
derivation length of $A$ is less than or equal to the automorphism length of
$A$. In the proof of the following lemmas, we consider the pseudomorphism

$$
\left( W,U,\varphi \right) :\mathrm{Ph}^{1}\mathrm{out}\left( A\right)
\rightarrow \mathrm{Ph}^{1}\mathrm{Out}\left( A\right)
$$

defined in {prf:ref}`prop-dal-from-derivation-to-automorphism`,
where

$$
W=\mathrm{Ball}_{r_{0}}\left( \mathrm{Ph}^{1}\mathrm{aut}\left(
A\right) \right) \text{, }U=\mathrm{Ball}_{r_{0}/2}\left( \mathrm{
inn}\left( A\right) \right) \text{, }\varphi =\exp |_{W}\text{, }
r_{0}=2^{-1}\log 2\text{.}
$$

We use the intrinsic quotient norm

$$
\left\Vert \mathrm{ad}\left( ih\right) \right\Vert _{\mathrm{inn}\left(
A\right)} :=\inf_{z\in ZA_{\mathrm{sa}}}\left\Vert h-z\right\Vert
$$

on $\mathrm{inn}\left( A\right)$, and the complete two-sided invariant
quotient metric

$$
q\left( \mathrm{Ad}\left( u\right) ,\mathrm{Ad}\left( v\right) \right)
:=\inf_{z\in U\left( ZA\right) }\left\Vert u-vz\right\Vert
$$

on $\mathrm{Inn}\left( A\right)$. In particular,

$$
\left\Vert d\right\Vert \leq 2\left\Vert d\right\Vert _{\mathrm{inn}\left(
A\right)}\quad \text{for }d\in \mathrm{inn}\left( A\right)
$$ (eq-dal-operator-intrinsic-derivation)

and

$$
\left\Vert \mathrm{Ad}\left( u\right) -\mathrm{id}_{A}\right\Vert \leq
2q\left( \mathrm{Ad}\left( u\right) ,1\right) \text{.}
$$

After truncation by $1$, the operator norm divided by $2$ on $\mathrm{Ph}^{1}
\mathrm{aut}\left( A\right)$, the intrinsic norm on $\mathrm{inn}\left(
A\right)$, the uniform metric divided by $2$ on $\mathrm{Ph}^{1}\mathrm{Aut}
\left( A\right)$, and $q$ on $\mathrm{Inn}\left( A\right)$ witness that $\mathrm{Ph}^{1}\mathrm{out}\left( A\right)$ and $\mathrm{Ph}^{1}\mathrm{Out}
\left( A\right)$ are groups with a TSI Polish cover. Indeed, the conjugation
action on $\mathrm{Inn}\left( A\right)$ is isometric for $q$, since every
automorphism of $A$ acts isometrically on $A$ and maps $U\left( ZA\right)$
onto itself. This rescaling by $1/2$ serves only to normalise the metrics as
required by {prf:ref}`def-dal-tsi`; all norms and radii in the
estimates below refer to the operator norm on $\mathrm{Ph}^{1}\mathrm{aut}
\left( A\right)$ and to $\left\Vert \cdot \right\Vert _{\mathrm{inn}\left(
A\right) }$ on $\mathrm{inn}\left( A\right)$. We denote the corresponding
canonical metrics from {prf:ref}`lem-dal-metric` by $\varrho_{\xi }^{\mathrm{Ph}^{1}
\mathrm{out}\left( A\right) }$ and $\varrho_{\xi }^{\mathrm{Ph}^{1}\mathrm{Out}
\left( A\right) }$, respectively.

Adopt the notation from {prf:ref}`prop-dal-local-comparison`. The
following lemma is the content of Theorem 4.3 of {cite}`KadisonLanceRingrose1967`.

:::{prf:lemma} Theorem 4.3 of {cite}`KadisonLanceRingrose1967`
:label: lem-dal-inner-inner

Let $A$ be a separable unital C*-algebra. If $\delta \in \mathrm{aut}\left( A\right)$ satisfies $\exp \left( t\delta
\right) \in \mathrm{Inn}\left( A\right)$ for uncountably many $t\in \mathbb{
R}$, then $\delta \in \mathrm{inn}\left( A\right)$.
:::

:::{prf:lemma} Lemma 9.2 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-comparison-ordinal

Let $A$ be a separable unital C*-algebra.
For $\alpha <\omega _{1}$, if $\ell _{\mathrm{Aut}}\left( A\right) \leq
1+\alpha$ then $\ell _{\mathrm{aut}}\left( A\right) \leq 1+\alpha$.
:::

:::{prf:proof}
Suppose that $\delta \in W_{\alpha }\subseteq \mathrm{Ph}^{1+\alpha }\mathrm{
aut}\left( A\right)$. Then for every $t\in \lbrack 0,1]$, we have $t\delta
\in W_{\alpha }\subseteq \mathrm{Ph}^{1+\alpha }\mathrm{aut}\left( A\right)$
. Thus, for every $t\in \left[ 0,1\right]$, we have

$$
\exp \left( t\delta \right) \in \mathrm{Ph}^{1+\alpha }\mathrm{Aut}\left(
A\right) \text{.}
$$

Thus, for every $t\in \left[ 0,1\right]$, $\exp \left( t\delta \right)$ is
an inner automorphism of $A$. By {prf:ref}`lem-dal-inner-inner`, $\delta \in
\mathrm{inn}\left( A\right)$. As this holds for an arbitrary $\delta \in
W_{\alpha }$ and $W_{\alpha }$ is an open subset of $\mathrm{Ph}^{1+\alpha }
\mathrm{aut}\left( A\right)$, while $\mathrm{inn}\left( A\right)$ is dense
in every canonical phantom subgroup, it follows that $\mathrm{Ph}^{1+\alpha
}\mathrm{aut}\left( A\right) =\mathrm{inn}\left( A\right)$.
:::

:::{prf:lemma} Lemma 9.3 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-comparison-sigma

Let $A$ be a separable unital C*-algebra and $\beta <\omega _{1}$. If

$$
\ell _{\mathrm{Ph}}\left( \mathrm{Ph}^{1}\mathrm{Out}\left( A\right) \right)
\leq \beta +1/2,
$$

then

$$
\ell _{\mathrm{Ph}}\left( \mathrm{Ph}^{1}\mathrm{out}\left( A\right) \right)
\leq \beta +1/2.
$$
:::

:::{prf:proof}
Since $\mathrm{Inn}\left( A\right)$ is $\boldsymbol{\Sigma }_{2}^{0}$ in $\mathrm{Ph}^{1+\beta }\mathrm{Aut}\left( A\right)$, {prf:ref}`lem-dal-terminal-complexity-tests`(1) provides an identity
neighbourhood $V$ in $\mathrm{Inn}\left( A\right)$ that is *closed* in $\mathrm{Ph}^{1+\beta }\mathrm{Aut}\left( A\right)$. By continuity of

$$
\exp :\mathrm{inn}\left( A\right) \rightarrow \mathrm{Inn}\left( A\right)
$$

there exists $r\in \left( 0,r_{0}/2\right)$ such that

$$
\mathrm{Ball}_{r}\left( \mathrm{inn}\left( A\right) \right) \subseteq U
$$

and

$$
\exp \left( \mathrm{Ball}_{r}\left( \mathrm{inn}\left( A\right) \right)
\right) \subseteq V\text{.}
$$

We claim that

$$
\overline{\mathrm{Ball}_{r}\left( \mathrm{inn}\left( A\right) \right) }^{
\mathrm{Ph}^{1+\beta }\mathrm{aut}\left( A\right) }\subseteq \mathrm{inn}
\left( A\right) \text{.}
$$

Indeed, suppose that

$$
\delta \in \overline{\mathrm{Ball}_{r}\left( \mathrm{inn}\left( A\right)
\right) }^{\mathrm{Ph}^{1+\beta }\mathrm{aut}\left( A\right) }\text{.}
$$

Then there exists a sequence $\left( \delta _{n}\right)$ in $\mathrm{Ball}
_{r}\left( \mathrm{inn}\left( A\right) \right)$ such that

$$
\delta _{n}\longrightarrow \delta \quad \text{in }\mathrm{Ph}^{1+\beta }
\mathrm{aut}\left( A\right) \text{.}
$$

Since the inclusion $\mathrm{inn}(A)\rightarrow \mathrm{aut}(A)$ has norm at
most $2$, the choice $2r<r_{0}$ also ensures that $t\delta _{n}$ and $t\delta$ belong to $W_{\beta }$ for every $t\in \lbrack 0,1]$. For every
such $t$ we obtain

$$
t\delta _{n}\longrightarrow t\delta \quad \text{in }\mathrm{Ph}^{1+\beta }
\mathrm{aut}\left( A\right)
$$

and, for every $n\in \mathbb{N}$,

$$
t\delta _{n}\in \mathrm{Ball}_{r}\left( \mathrm{inn}\left( A\right) \right)
\text{.}
$$

Since $\exp |_{W_{\beta }}:W_{\beta }\rightarrow \mathrm{Ph}^{1+\beta }
\mathrm{Aut}\left( A\right)$ is $(\mathrm{Ph}^{1+\beta }\mathrm{aut}\left(
A\right) ,\mathrm{Ph}^{1+\beta }\mathrm{Aut}\left( A\right) )$-uniformly
continuous by {prf:ref}`prop-dal-local-comparison`, we obtain

$$
\exp \left( t\delta _{n}\right) \longrightarrow \exp \left( t\delta \right)
\quad \text{in }\mathrm{Ph}^{1+\beta }\mathrm{Aut}\left( A\right)
$$

and, for every $k\in \mathbb{N}$,

$$
\exp \left( t\delta _{k}\right) \in V\text{.}
$$

Since $V$ is closed in $\mathrm{Ph}^{1+\beta }\mathrm{Aut}\left( A\right)$,
this implies $\exp \left( t\delta \right) \in V\subseteq \mathrm{Inn}\left(
A\right)$. Since this holds for every $t\in \left[ 0,1\right]$, {prf:ref}`lem-dal-inner-inner` implies that $\delta \in \mathrm{inn}(A)$. This
concludes the proof that

$$
\overline{\mathrm{Ball}_{r}\left( \mathrm{inn}\left( A\right) \right) }^{
\mathrm{Ph}^{1+\beta }\mathrm{aut}\left( A\right) }\subseteq \mathrm{inn}
\left( A\right) \text{.}
$$

This shows that $\mathrm{inn}\left( A\right)$ has a zero neighbourhood that
is closed in $\mathrm{Ph}^{1+\beta }\mathrm{aut}\left( A\right)$. This
implies that $\mathrm{inn}\left( A\right) \in \boldsymbol{\Sigma }_{2}^{0}(
\mathrm{Ph}^{1+\beta }\mathrm{aut}\left( A\right) )$, concluding the proof.
:::

:::{prf:lemma} Pointclass reflection, Lemma 9.4 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-comparison-pointclass

Let $\beta<\omega_1$,
$1\leq\eta<\omega_1$, and

$$
\Gamma\in\{\boldsymbol{\Sigma}^0_\eta,
\boldsymbol{\Pi}^0_\eta,\boldsymbol{\Pi}^0_\eta\cup\boldsymbol{\Sigma}^0_\eta,
D(\boldsymbol{\Pi}^0_\eta)\}.
$$

If $\mathrm{Inn}(A)\in\Gamma(\mathrm{Ph}^{1+\beta}\mathrm{Aut}(A))$,
then $\mathrm{inn}(A)\in\Gamma(\mathrm{Ph}^{1+\beta}\mathrm{aut}(A))$.
:::

:::{prf:proof}
Put $X=\mathrm{Ph}^{1+\beta}\mathrm{aut}(A)$,
$Y=\mathrm{Ph}^{1+\beta}\mathrm{Aut}(A)$, $N=\mathrm{inn}(A)$, and
$M=\mathrm{Inn}(A)$. The canonical topology makes $X$ a
Fréchet space, and its inclusion into the operator-norm space
$\mathrm{Ph}^1\mathrm{aut}(A)$ is continuous. For $d\in X$ put

$$
c(d)=\frac{r_0}{2(r_0+\|d\|)},\qquad
F(d,t)=\exp(t c(d)d)\quad(0<t<1).
$$

The map $(d,t)\mapsto t c(d)d$ is continuous and has range in $W_\beta$.
Thus $F:X\times(0,1)\to Y$ is continuous by
{prf:ref}`prop-dal-local-comparison`. Let $S=F^{-1}(M)$.
If $d\in N$, then $S_d=(0,1)$. If $d\notin N$, then $S_d$ is
countable by {prf:ref}`lem-dal-inner-inner`, since $c(d)>0$.

For a Borel subset $B$ of $X\times(0,1)$, write $B^\Delta$ for
the set of points with nonmeager section and $B^*$ for the set of
points with comeager section. The former operation preserves
$\boldsymbol{\Sigma}^0_\eta$ and the latter preserves
$\boldsymbol{\Pi}^0_\eta$; see the category-quantifier argument in
proof of Theorem 16.1 of {cite}`Kechris1995`, also used in
proof of Corollary 1 of {cite}`LupiniErratum2026`,
which is the source of {prf:ref}`lem-dal-complexity-class`.
Our section dichotomy gives $N=S^\Delta=S^*$, proving the additive
and multiplicative cases; the union case follows at once, since a set
belonging to a union of two pointclasses belongs to one of them.

For the difference case, write $S=P\setminus Q$ with
$P,Q\in\boldsymbol{\Pi}^0_\eta(X\times(0,1))$. Then

$$
N=P^*\setminus Q^*.
$$

Indeed, if $d\in N$, then $P_d=(0,1)$ and $Q_d=\varnothing$.
If $d\notin N$ and $P_d$ is comeager, then the meagerness of
$P_d\setminus Q_d$ forces $Q_d$ to be comeager too.
Both transforms are $\boldsymbol{\Pi}^0_\eta$, proving the claim.
:::

:::{prf:lemma} Lemma 9.5 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-comparison-d

Let $A$ be a separable unital C*-algebra and $\beta <\omega _{1}$. Suppose that $\ell _{\mathrm{Ph}}\left( \mathrm{Ph}^{1}
\mathrm{Out}\left( A\right) \right) \leq \beta +1/2+\varepsilon$. Then $\ell _{\mathrm{Ph}}\left( \mathrm{Ph}^{1}\mathrm{out}\left( A\right) \right)
\leq \beta +1/2+\varepsilon$.
:::

:::{prf:proof}
The hypothesis says that
$\mathrm{Inn}(A)\in D(\boldsymbol{\Pi}^0_2)
(\mathrm{Ph}^{1+\beta}\mathrm{Aut}(A))$.
{prf:ref}`lem-dal-comparison-pointclass`, with
$\Gamma=D(\boldsymbol{\Pi}^0_2)$, gives the same relative membership
for $\mathrm{inn}(A)$, which is the required phantom-length bound.
:::

:::{prf:lemma} Lemma 9.6 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-automorphism-shift

Suppose that $\ell_{\mathrm{Aut}}(A)\geq1$,
and put $b=\ell_{\mathrm{Ph}}(\mathrm{Ph}^1\mathrm{Out}(A))$.
Then $\ell_{\mathrm{Aut}}(A)=1+b$.
:::

:::{prf:proof}
Put $G=\mathrm{Aut}(A)$, $M=\mathrm{Inn}(A)$, and
$Y=\mathrm{Ph}^1\mathrm{Aut}(A)$.
The identities
$\mathrm{Ph}^\xi(\mathrm{Ph}^1\mathrm{Out}(A))
=\mathrm{Ph}^{1+\xi}\mathrm{Out}(A)$ preserve all ordinal thresholds
and the relative $\boldsymbol{\Sigma}^0_2$ and
$D(\boldsymbol{\Pi}^0_2)$ thresholds.
Thus only the distinction between a half-stage and its preceding
lower fractional value needs to be checked.
First we record the needed change-of-topology bound:

$$
M\in\boldsymbol{\Sigma}^0_\eta(Y)
\quad\Longrightarrow\quad
M\in\boldsymbol{\Sigma}^0_{1+\eta}(G)
\qquad(3\leq\eta<\omega_1).
$$ (eq-dal-additive-uniform-to-pointwise)

Indeed, every ball in $Y$ for the uniform metric is the intersection
of $Y$ with an $F_\sigma$ subset of $G$: the corresponding closed
uniform-metric balls are closed for pointwise convergence. Since $Y$ is
separable in the uniform topology, every open subset for that topology has
the same relative $F_\sigma$ description. Induction on the Borel hierarchy therefore
gives
$\boldsymbol{\Sigma}^0_\eta(Y)\subseteq
\boldsymbol{\Sigma}^0_{1+\eta}(G)|Y$.
Also $Y\in\boldsymbol{\Pi}^0_3(G)$, so intersecting with $Y$
does not increase $\boldsymbol{\Sigma}^0_{1+\eta}$ when $\eta\geq3$.
This proves {eq}`eq-dal-additive-uniform-to-pointwise`.

For a successor $\sigma$, put $\alpha=1+\sigma$, which is again a successor
ordinal.
If $\ell_{\mathrm{Aut}}(A)=\alpha+1/2-\varepsilon$, then

$$
\mathrm{Inn}(A)\in\boldsymbol{\Sigma}^0_{1+\alpha+1}
(\mathrm{Aut}(A)).
$$

Indeed, $\alpha+1/2-\varepsilon$ is not of the form $\sigma^{\prime
}+1/2+\varepsilon$, so {prf:ref}`thm-dal-lupini-complexity` gives
$\ell_{\boldsymbol{\Delta}}=\alpha+1/2-\varepsilon$ as well; exactness of
this Borel class means that $\mathrm{Inn}(A)$ lies in $\Gamma _{\alpha
+1/2-\varepsilon }=\boldsymbol{\Pi }_{1+\alpha +1}^{0}\cup \boldsymbol{\Sigma
}_{1+\alpha +1}^{0}$ but not in $\Gamma _{\alpha }=\boldsymbol{\Pi }_{1+\alpha
+1}^{0}$.
Restriction to the first canonical stage, using
Corollary 5.3 of {cite}`LupiniJEMS2026`, gives

$$
\mathrm{Inn}(A)\in\boldsymbol{\Sigma}^0_{1+\sigma+1}
(\mathrm{Ph}^1\mathrm{Aut}(A)).
$$

The exact ordinal and half-stage thresholds force
$b=\sigma+1/2-\varepsilon$.
Conversely, this value of $b$ is again exact, so $M$ lies in
$\Gamma _{\sigma +1/2-\varepsilon }\setminus \Gamma _{\sigma }$ and hence
$M\in\boldsymbol{\Sigma}^0_{1+\sigma+1}(Y)$.
Apply {eq}`eq-dal-additive-uniform-to-pointwise` with
$\eta=1+\sigma+1\geq3$ to get
$M\in\boldsymbol{\Sigma}^0_{1+\alpha+1}(G)$.
The same thresholds force
$\ell_{\mathrm{Aut}}(A)=\alpha+1/2-\varepsilon$.
The remaining initial possibility $b=1/2$ cannot give
$\ell_{\mathrm{Aut}}(A)=3/2-\varepsilon$, by
{prf:ref}`cor-la-der-excluded-values`.
The definitions in [](#sec-dal-phantom) now give the equality.
:::

:::{prf:proposition} Proposition 9.7 of {cite}`LupiniDerivationLength2026`
:label: prop-dal-from-derivations-to-automorphisms

Let $A$ be a separable
unital C*-algebra. Then

$$
\ell_{\mathrm{Ph}}(\mathrm{Ph}^1\mathrm{out}(A))
\leq\ell_{\mathrm{Ph}}(\mathrm{Ph}^1\mathrm{Out}(A)),
\qquad
\ell_{\mathrm{aut}}(A)\leq\ell_{\mathrm{Aut}}(A).
$$
:::

:::{prf:proof}
The first inequality follows by considering all four types of threshold
in [](#sec-dal-phantom). Ordinal thresholds follow from
{prf:ref}`lem-dal-comparison-ordinal` (or its proof inside the first
phantom spaces). Half-stage and upper fractional thresholds follow
from {prf:ref}`lem-dal-comparison-sigma` and {prf:ref}`lem-dal-comparison-d`.
At a lower fractional threshold $\sigma+1/2-\varepsilon$, either the
target length is at most $\sigma$, already covered by the ordinal
case, or its denominator belongs to
$\boldsymbol{\Sigma}^0_{1+\sigma+1}$ in its covering Polish group.
{prf:ref}`lem-dal-comparison-pointclass`, with $\beta=0$, transfers this
membership and gives the required bound for the source.

For the second inequality the case $\ell_{\mathrm{Aut}}(A)\leq1$ is
{prf:ref}`cor-la-der-excluded-values`. Otherwise apply the first
inequality, {prf:ref}`def-dal-derivation-length`, and
{prf:ref}`lem-dal-automorphism-shift`.
:::

(sec-dal-from-automorphisms-to-derivations)=
### From automorphisms to derivations

We continue to denote by $A$ a separable unital C*-algebra. We also consider
the pseudomorphism

$$
\left( W,U,\varphi \right) :\mathrm{Ph}^{1}\mathrm{out}\left( A\right)
\rightarrow \mathrm{Ph}^{1}\mathrm{Out}\left( A\right)
$$

defined in {prf:ref}`prop-dal-from-derivation-to-automorphism`,
and adopt the notation from {prf:ref}`prop-dal-local-comparison`.
Recall from {prf:ref}`lem-dal-phantom-derivation-order-1` and {prf:ref}`lem-dal-phantom-automorphism-1` that $\mathrm{Ph}^{1}\mathrm{aut}\left(
A\right)$ is the norm-closure of $\mathrm{inn}\left( A\right)$ in $\mathrm{
aut}\left( A\right)$ and $\mathrm{Ph}^{1}\mathrm{Aut}\left(
A\right)$ is the closure of $\mathrm{Inn}\left( A\right)$ in the uniform
topology of $\mathrm{Aut}\left( A\right)$. The former group carries the
operator-norm topology, whereas the latter carries the uniform topology.
The following lemma is what
allows one to transfer complexity classes from $\mathrm{Ph}^{1}\mathrm{aut}
\left( A\right)$ to $\mathrm{Ph}^{1}\mathrm{Aut}\left( A\right)$
along $\varphi$. Its point is that $\varphi$ is not merely injective and
continuous on the relevant sets, but a homeomorphism onto a *closed*
subset of $\mathrm{Ph}^{1}\mathrm{Aut}\left( A\right)$.

:::{prf:lemma} Lemma 9.8 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-exp-homeomorphism

Let $A$ be a separable unital C*-algebra, and
let $0<s<\log 2$. Define

$$
C_{s}:=\left\{ \delta \in \mathrm{Ph}^{1}\mathrm{aut}\left( A\right)
:\left\Vert \delta \right\Vert \leq s\right\}
$$

and

$$
O_{s}:=\left\{ \delta \in \mathrm{inn}\left( A\right) :\left\Vert \delta
\right\Vert _{\mathrm{inn}\left( A\right) }<s/2\right\} \text{.}
$$

Then:

1. $\exp$ maps $C_{s}$ to $\mathrm{Ph}^{1}\mathrm{Aut}\left(
   A\right)$, and $O_{s}$ to $\mathrm{Inn}\left( A\right)$;
2. $\exp$ is injective on $C_{s}$, and it induces a homeomorphism from $C_{s}$ onto $\exp \left( C_{s}\right)$ with respect to the topologies of $\mathrm{Ph}^{1}\mathrm{aut}\left( A\right)$ and $\mathrm{Ph}^{1}\mathrm{
   \mathrm{Aut}}\left( A\right)$;
3. $\exp \left( C_{s}\right)$ is closed in $\mathrm{Ph}^{1}\mathrm{
   \mathrm{Aut}}\left( A\right)$;
4. $O_{s}\subseteq C_{s}$, and $\exp \left( O_{s}\right)$ is an identity
   neighbourhood in $\mathrm{Inn}\left( A\right)$.
:::

:::{prf:proof}
Throughout the proof we use that $\mathrm{Ph}^{1}\mathrm{aut}\left( A\right)$ is norm-closed in $\mathrm{aut}\left( A\right)$, and hence that $C_{s}$
is norm-closed in $\mathrm{aut}\left( A\right)$.

(1) If $h\in A_{\mathrm{sa}}$ then $\exp \left( \mathrm{ad}\left( ih\right)
\right) =\mathrm{Ad}\left( \exp \left( ih\right) \right) \in \mathrm{Inn}
\left( A\right)$. If $\delta \in \mathrm{Ph}^{1}\mathrm{aut}\left( A\right)$ then $\delta$ is the limit in norm of a sequence $\left( \mathrm{ad}
\left( ih_{n}\right) \right)$ with $h_{n}\in A_{\mathrm{sa}}$, and hence $\exp \left( \delta \right)$ is the uniform limit of $\left( \mathrm{Ad}
\left( \exp \left( ih_{n}\right) \right) \right)$, since $\exp$ is
continuous from the operator-norm topology to the uniform topology. Thus
$\exp \left( \delta \right) \in \mathrm{Ph}^{1}\mathrm{
\mathrm{Aut}}\left( A\right)$.

(2) For $\delta \in C_{s}$ we have that

$$
\left\Vert \exp \left( \delta \right) -\mathrm{id}_{A} \right\Vert \leq
\sum_{n\geq 1}\frac{\left\Vert \delta \right\Vert ^{n}}{n!}\leq e^{s}-1<1
\text{.}
$$

The series defining $\mathrm{Log}$ converges uniformly on every closed
uniform ball of radius $c<1$ about $\mathrm{id}_{A}$. Hence it defines on
the open uniform unit ball a continuous function from the uniform topology
to the operator-norm topology. Furthermore,
since $\left\Vert \delta \right\Vert <\log 2$, the series obtained by
substituting the exponential series into the logarithmic series converges
absolutely, and therefore the formal identity between the exponential and
the logarithmic series gives

$$
\mathrm{Log}\left( \exp \left( \delta \right) \right) =\delta \text{.}
$$

In particular $\exp$ is injective on $C_{s}$, and the inverse of $\exp
|_{C_{s}}$ is the restriction of $\mathrm{Log}$ to $\exp \left( C_{s}\right)$. Thus $\exp$ and $\mathrm{Log}$ are continuous between the operator-norm
topology on $\mathrm{Ph}^{1}\mathrm{aut}\left( A\right)$ and the uniform
topology on $\mathrm{Ph}^{1}\mathrm{Aut}\left( A\right)$, proving (2).

(3) Suppose that $\left( \delta _{n}\right)$ is a sequence in $C_{s}$ such
that $\left( \exp \left( \delta _{n}\right) \right)$ converges to some $\beta$ in $\mathrm{Ph}^{1}\mathrm{Aut}\left( A\right)$, and hence
uniformly. Then $\left\Vert \beta -\mathrm{id}_{A} \right\Vert \leq e^{s}-1<1$
, and therefore

$$
\delta _{n}=\mathrm{Log}\left( \exp \left( \delta _{n}\right) \right)
\longrightarrow \mathrm{Log}\left( \beta \right) =:\delta
$$

in norm. Since $C_{s}$ is norm-closed, $\delta \in C_{s}$, and $\beta =\exp
\left( \delta \right) \in \exp \left( C_{s}\right)$ by (2).

(4) If $\delta \in O_{s}$, then the inclusion $\mathrm{inn}\left( A\right)
\rightarrow \mathrm{aut}\left( A\right)$ has norm at most $2$, so

$$
\left\Vert \delta \right\Vert \leq 2\left\Vert \delta \right\Vert _{\mathrm{
inn}\left( A\right) }<s\text{.}
$$

Hence $\delta \in C_{s}$. Suppose now that $v\in U(A)$ satisfies $\left\Vert
v-1\right\Vert <2\sin \left( s/4\right)$. Since $\left\vert \exp \left(
i\vartheta \right) -1\right\vert =2\left\vert \sin \left( \vartheta
/2\right) \right\vert$ for $\vartheta \in (-\pi ,\pi ]$, and $s/4<\pi /2$,
the spectrum of $v$ is contained in

$$
\left\{ \exp \left( i\vartheta \right) :\left\vert \vartheta \right\vert
<s/2\right\} \text{.}
$$

Thus, by continuous functional calculus, $v=\exp \left( ih\right)$ for some
$h\in A_{\mathrm{sa}}$ with $\left\Vert h\right\Vert <s/2$, whence

$$
\mathrm{Ad}\left( v\right) =\exp \left( \mathrm{ad}\left( ih\right) \right)
\in \exp \left( O_{s}\right) \text{,}
$$

as $\left\Vert \mathrm{ad}\left( ih\right) \right\Vert _{\mathrm{inn}\left(
A\right) }\leq \left\Vert h\right\Vert <s/2$. Since $\mathrm{Inn}\left(
A\right)$ is endowed with the quotient topology induced by the surjective
homomorphism $U(A)\rightarrow \mathrm{Inn}(A)$, $v\mapsto \mathrm{Ad}\left(
v\right)$, which is therefore an open map, this shows that $\exp \left(
O_{s}\right)$ is an identity neighbourhood in $\mathrm{Inn}\left( A\right)$.
:::

For $\xi <\omega _{1}$, the recursive identity for phantom subgroups
recalled in {prf:ref}`lem-dal-metric` gives

$$
\mathrm{Ph}^{\xi }\left( \mathrm{Ph}^{1}\mathrm{out}\left( A\right) \right) =
\frac{\mathrm{Ph}^{1+\xi }\mathrm{aut}\left( A\right) }{\mathrm{inn}\left(
A\right) }
$$

and

$$
\mathrm{Ph}^{\xi }\left( \mathrm{Ph}^{1}\mathrm{Out}\left( A\right) \right) =
\frac{\mathrm{Ph}^{1+\xi }\mathrm{Aut}\left( A\right) }{\mathrm{Inn}\left(
A\right) }\text{.}
$$

Consistently with the notation of [](#sec-dal-derivation), we write

$$
\mathrm{Ph}^{1+\xi }\mathrm{out}(A):=\mathrm{Ph}^{\xi }\left( \mathrm{Ph}^{1}
\mathrm{out}(A)\right) =\frac{\mathrm{Ph}^{1+\xi }\mathrm{aut}(A)}{\mathrm{
inn}(A)}\text{,\qquad }\mathrm{Ph}^{1+\xi }\mathrm{Out}(A):=\mathrm{Ph}^{\xi
}\left( \mathrm{Ph}^{1}\mathrm{Out}(A)\right) \text{,}
$$

the latter being consistent with the notation of [](#sec-dal-automorphism).

We will use the following threshold form of the shift rule. If
$\ell_{\mathrm{Ph}}(G/N)\geq1$, then, for every ordinal $\xi$ and
$i\in\{0,1/2,1/2+\varepsilon\}$,

$$
\ell_{\mathrm{Ph}}(G/N)\leq1+\xi+i
\quad\Longleftrightarrow\quad
\ell_{\mathrm{Ph}}(\mathrm{Ph}^1(G/N))\leq\xi+i.
$$

This follows directly from the recursive identity for the phantom subgroups
and the relative terminal conditions. It does not assert the exact
identity $\ell_{\mathrm{Ph}}(G/N)=1+
\ell_{\mathrm{Ph}}(\mathrm{Ph}^1(G/N))$ at the new lower fractional
values: their definition also involves the Borel class in the original
covering Polish group.
{prf:ref}`lem-dal-automorphism-shift` supplies that exact identity for
the automorphism cover using its uniform topology and the unital dichotomy.

:::{prf:lemma} Lemma 9.9 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-intrinsic-local-estimates

The following assertions hold.

1. There exist constants $C>0$ and $t_{0}>0$ such that, whenever $w\in
   \mathrm{Inn}\left( A\right)$ and $q\left( w,1\right) <t<t_{0}$, there exists
   $e\in \mathrm{inn}\left( A\right)$ in the principal exponential chart such
   that

   $$
   w=\exp \left( e\right) \quad \text{and}\quad \left\Vert e\right\Vert _{
   \mathrm{inn}\left( A\right)}\leq Ct\text{.}
   $$
2. The Banach–Lie algebra $\mathrm{inn}\left( A\right)$ is an ideal of $\mathrm{Ph}^{1}\mathrm{aut}\left( A\right)$, and

   $$
   \left\Vert \left[ \delta ,e\right] \right\Vert _{\mathrm{inn}\left( A\right)
   }\leq \left\Vert \delta \right\Vert \left\Vert e\right\Vert _{\mathrm{inn}
   \left( A\right) }
   $$ (eq-dal-intrinsic-bracket-estimate)

   for $\delta \in \mathrm{Ph}^{1}\mathrm{aut}\left( A\right)$ and $e\in
   \mathrm{inn}\left( A\right)$. Consequently, for every sufficiently small $R>0$, there is an increasing modulus $\omega _{R}$, with $\omega _{R}\left(
   t\right) \rightarrow 0$ as $t\rightarrow 0$, such that

   $$
   e\ast d-d\in \mathrm{inn}\left( A\right) \quad \text{and}\quad \left\Vert
   e\ast d-d\right\Vert _{\mathrm{inn}\left( A\right) }\leq \omega
   _{R}(\left\Vert e\right\Vert _{\mathrm{inn}\left( A\right) })
   $$ (eq-dal-intrinsic-bch-modulus)

   whenever $d\in \mathrm{inn}\left( A\right)$, $\left\Vert d\right\Vert _{
   \mathrm{inn}\left( A\right) }\leq R$, and $e\in \mathrm{inn}\left( A\right)$
   is sufficiently small.
:::

:::{prf:proof}
(1) Write $w=\mathrm{Ad}\left( u\right)$. By the definition of $q$, after
replacing a central unitary by its adjoint if necessary, there exists $z\in
U\left( ZA\right)$ such that

$$
\left\Vert uz-1\right\Vert <t\text{.}
$$

For $t_{0}<1$, the principal logarithm of $uz$ is defined. Hence $uz=\exp
\left( ih\right)$ for some $h\in A_{\mathrm{sa}}$ satisfying

$$
\left\Vert h\right\Vert \leq 2\arcsin \left( t/2\right) \leq Ct\text{.}
$$

Set $e=\mathrm{ad}\left( ih\right)$. Since $z$ is central,

$$
\exp \left( e\right) =\mathrm{Ad}\left( \exp \left( ih\right) \right) =
\mathrm{Ad}\left( uz\right) =w
$$

and $\left\Vert e\right\Vert _{\mathrm{inn}\left( A\right)}\leq \left\Vert
h\right\Vert \leq Ct$. Shrinking $t_{0}$ places $e$ in the principal chart.

(2) If $e=\mathrm{ad}\left( ih\right)$, then

$$
\left[ \delta ,e\right] =\mathrm{ad}\left( i\delta \left( h\right) \right)
\text{.}
$$

Every derivation $\delta$ of $A$ annihilates $ZA$: for $z\in ZA$ and $a\in A$
the identity $\delta (za)=\delta (az)$ gives $\left[ \delta (z),a\right] =0$,
so $\delta$ restricts to a bounded derivation of the commutative C*-algebra $ZA$, which vanishes by the Singer–Wermer theorem. Therefore, for $z\in ZA_{
\mathrm{sa}}$,

$$
\mathrm{dist}\left( \delta \left( h\right) ,ZA_{\mathrm{sa}}\right) \leq
\left\Vert \delta \left( h-z\right) \right\Vert \leq \left\Vert \delta
\right\Vert \left\Vert h-z\right\Vert \text{.}
$$

Taking the infimum over $z$ proves {eq}`eq-dal-intrinsic-bracket-estimate`.

We now deduce the conclusion concerning the Hausdorff series from the
Banach–Lie ideal estimates in [](#sec-dal-ideals). Recall
from {eq}`eq-dal-operator-intrinsic-derivation` that $\left\Vert d\right\Vert
\leq 2\left\Vert d\right\Vert _{\mathrm{inn}\left( A\right) }$, and fix $0<R<
\frac{1}{8}\log 2$, so that the operator norms of $d$ and of the (smaller) $e$
are below $2R<4^{-1}\log 2$ and the Hausdorff series $e\ast d$ is defined.
The difference $e\ast d-d$ is a sum of Lie monomials in $e$ and $d$, each of
which contains at least one occurrence of $e$; we claim that each such
monomial $\mathfrak{m}$, of total degree $n\geq 1$, satisfies

$$
\mathfrak{m}\in \mathrm{inn}\left( A\right) \quad \text{and}\quad \left\Vert
\mathfrak{m}\right\Vert _{\mathrm{inn}\left( A\right) }\leq \left\Vert
e\right\Vert _{\mathrm{inn}\left( A\right) }\mu ^{n-1}\text{, where }\mu
:=\max \left\{ \left\Vert e\right\Vert ,\left\Vert d\right\Vert \right\}
\text{.}
$$ (eq-dal-monomial-intrinsic-bound)

Indeed, write $\mathfrak{m}$ in right-nested form and consider the
*innermost *occurrence of $e$ in it. That occurrence sits inside a bracket $\left[ u,e\right]$ or $\left[ e,u\right]$ with $u\in \left\{ e,d\right\}$
: a monomial whose innermost occurrence of $e$ lay above the innermost
bracket would have a pure-$d$ right-nested tail, which vanishes since $\left[
d,d\right] =0$, so every nonzero monomial is of the stated form. By
{eq}`eq-dal-intrinsic-bracket-estimate` and the antisymmetry of the bracket,
that sub-bracket lies in $\mathrm{inn}\left( A\right)$ with intrinsic norm
at most $\left\Vert u\right\Vert \left\Vert e\right\Vert _{\mathrm{inn}
\left( A\right) }$ (if $\mathfrak{m}=e$ itself, there is nothing to prove).
Applying {eq}`eq-dal-intrinsic-bracket-estimate` once for each of the
remaining $n-2$ entries, all of which are bracketed against an element of $\mathrm{inn}\left( A\right)$ and are estimated in the operator norm,
yields {eq}`eq-dal-monomial-intrinsic-bound`.

By {eq}`eq-dal-monomial-intrinsic-bound`, the series obtained from $e\ast d-d$
by replacing each monomial by its intrinsic norm is dominated by $\left\Vert
e\right\Vert _{\mathrm{inn}\left( A\right) }\sum_{n\geq 1}M_{n}\mu ^{n-1}$,
where $\sum_{n\geq 1}M_{n}s^{n}$ is the majorant of the Hausdorff series
provided by the Fundamental Estimate (Theorem 5.29 of {cite}`BonfiglioliFulci2012`), with both arguments equal to $s$. Since $\mu
\leq 2R<4^{-1}\log 2$, the pair $\left( \mu ,\mu \right)$ belongs to $\Delta _{A}$, so this majorant converges at $s=\mu$ (Theorem 5.30 of {cite}`BonfiglioliFulci2012`); as the $M_{n}$ are nonnegative,

$$
\sum_{n\geq 1}M_{n}\mu ^{n-1}\leq \sum_{n\geq 1}M_{n}\left( 2R\right)
^{n-1}=:K_{R}<\infty \text{.}
$$

Hence $e\ast d-d\in \mathrm{inn}\left( A\right)$ and

$$
\left\Vert e\ast d-d\right\Vert _{\mathrm{inn}\left( A\right) }\leq
K_{R}\left\Vert e\right\Vert _{\mathrm{inn}\left( A\right) }
$$

for a constant $K_{R}$ depending only on $R$. This gives
{eq}`eq-dal-intrinsic-bch-modulus` with the linear modulus $\omega _{R}\left(
t\right) :=K_{R}t$.
:::

:::{prf:lemma} Lemma 9.10 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-transfinite-chart-reflection

There exists $R_{\ast }>0$ such
that the following holds simultaneously for every countable ordinal $\xi$
and every $0<R<R_{\ast }$. Suppose that $d_{n}\in \mathrm{inn}\left(
A\right)$, $\left\Vert d_{n}\right\Vert _{\mathrm{inn}\left( A\right)}\leq
R$, and that $\exp \left( d_{n}\right)$ converges to $a$ in the canonical
topology of $\mathrm{Ph}^{1+\xi }\mathrm{Aut}\left( A\right)$. Then there is
a unique $d$ in the fixed closed principal chart such that

$$
a=\exp \left( d\right) \text{, }d\in \mathrm{Ph}^{1+\xi }\mathrm{aut}\left(
A\right)\text{, and }d_{n}\longrightarrow d\quad \text{in }\mathrm{Ph}
^{1+\xi }\mathrm{aut}\left( A\right)\text{.}
$$
:::

:::{prf:proof}
Choose $R_{\ast }>0$ so small that the closed operator-norm ball of radius $2R_{\ast }$ is contained in a set $C_{s}$ as in {prf:ref}`lem-dal-exp-homeomorphism`, and so that all the BCH products below belong to
a fixed polydisc on which {prf:ref}`lem-dal-intrinsic-local-estimates`(2)
applies. We prove the assertion by transfinite induction, simultaneously for
every $R<R_{\ast }$.

Suppose first that $\xi =0$. By {eq}`eq-dal-operator-intrinsic-derivation`, $\left\Vert d_{n}\right\Vert \leq 2R$. {prf:ref}`lem-dal-exp-homeomorphism`
(2)–(3) gives a unique $d\in \mathrm{Ph}^{1}\mathrm{aut}\left( A\right)$
in the fixed chart such that

$$
a=\exp \left( d\right) \quad \text{and}\quad d_{n}\longrightarrow d
$$

in the operator norm, which is the canonical topology of $\mathrm{Ph}^{1}
\mathrm{aut}\left( A\right)$.

Suppose that the assertion holds at $\gamma$, and that

$$
\exp \left( d_{n}\right) \longrightarrow a\quad \text{in }\mathrm{Ph}
^{1+\gamma +1}\mathrm{Aut}\left( A\right) \text{.}
$$

The inclusion $\mathrm{Ph}^{1+\gamma +1}\mathrm{Aut}\left(
A\right)\rightarrow \mathrm{Ph}^{1+\gamma }\mathrm{Aut}\left( A\right)$ is
continuous, so the induction hypothesis supplies the unique principal-chart
logarithm $d\in \mathrm{Ph}^{1+\gamma }\mathrm{aut}\left( A\right)$ such
that

$$
a=\exp \left( d\right) \quad \text{and}\quad d_{n}\longrightarrow d \quad
\text{in }\mathrm{Ph}^{1+\gamma }\mathrm{aut}\left( A\right)\text{.}
$$

After passing to a tail, choose $\varepsilon _{n}\downarrow 0$ such that

$$
\varrho_{\gamma +1}^{\mathrm{Ph}^{1}\mathrm{Out}\left( A\right) }\left( \exp
\left( d_{n}\right) ,\exp \left( d\right) \right) <\varepsilon _{n}<1\text{.}
$$

The successor-stage metric formula from {prf:ref}`lem-dal-metric` provides,
for every $n$, a sequence $\left( w_{n,k}\right) _{k}$ in $\mathrm{Inn}
\left( A\right)$ such that

$$
q\left( w_{n,k},1\right) <\varepsilon _{n}\quad \text{and}\quad
w_{n,k}\longrightarrow \exp \left( d\right) \exp \left( -d_{n}\right) \quad
\text{in }\mathrm{Ph}^{1+\gamma }\mathrm{Aut}\left( A\right)\text{.}
$$

By {prf:ref}`lem-dal-intrinsic-local-estimates`(1), after discarding finitely
many $n$, we can write

$$
w_{n,k}=\exp \left( e_{n,k}\right) \text{, }e_{n,k}\in \mathrm{inn}\left(
A\right)\text{, and }\left\Vert e_{n,k}\right\Vert _{\mathrm{inn}\left(
A\right)}\leq C\varepsilon _{n}\text{.}
$$

Define $c_{n,k}:=e_{n,k}\ast d_{n}$. Then

$$
\exp \left( c_{n,k}\right) =w_{n,k}\exp \left( d_{n}\right) \longrightarrow
\exp \left( d\right) \quad \text{in }\mathrm{Ph}^{1+\gamma }\mathrm{Aut}
\left( A\right)\text{,}
$$

and {prf:ref}`lem-dal-intrinsic-local-estimates`(2) gives

$$
c_{n,k}-d_{n}\in \mathrm{inn}\left( A\right)\quad \text{and}\quad \left\Vert
c_{n,k}-d_{n}\right\Vert _{\mathrm{inn}\left( A\right)}\leq r_{n}:=\omega
_{R}\left( C\varepsilon _{n}\right) ,
$$

where $r_{n}\rightarrow 0$, uniformly in $k$.

Fix $R^{\prime }$ with $R<R^{\prime }<R_{\ast }$. For all sufficiently large
$n$, $R+r_{n}<R^{\prime }$. For each such fixed $n$, the sequence $\left(
c_{n,k}\right) _{k}$ lies in the intrinsic $\mathrm{inn}\left( A\right)$
-ball of radius $R^{\prime }$. The induction hypothesis at stage $\gamma$,
applied to this sequence, gives

$$
c_{n,k}\longrightarrow d\quad \text{in }\mathrm{Ph}^{1+\gamma }\mathrm{aut}
\left( A\right)\text{.}
$$

Consequently,

$$
d-d_{n}\in \overline{\left\{ e\in \mathrm{inn}\left( A\right):\left\Vert
e\right\Vert _{\mathrm{inn}\left( A\right)} \leq r_{n}\right\}}^{\mathrm{Ph}
^{1+\gamma }\mathrm{aut}\left( A\right)}\text{.}
$$

The successor-stage membership criterion and metric formula now imply

$$
d\in \mathrm{Ph}^{1+\gamma +1}\mathrm{aut}\left( A\right)\quad \text{and}
\quad \varrho_{\gamma +1}^{\mathrm{Ph}^{1}\mathrm{out}\left( A\right) }\left(
d_{n},d\right) \leq r_{n}\longrightarrow 0\text{.}
$$

This proves the successor step.

Finally, let $\lambda$ be a nonzero countable limit ordinal, and choose
successor ordinals $\xi _{j}\uparrow \lambda$. Convergence in $\mathrm{Ph}
^{1+\lambda }\mathrm{Aut}\left( A\right)$ implies convergence in every $\mathrm{Ph}^{1+\xi _{j}}\mathrm{Aut}\left( A\right)$. The induction
hypothesis and uniqueness in the fixed principal chart yield a single $d$
such that

$$
a=\exp \left( d\right) \text{, }d\in \bigcap_{j}\mathrm{Ph}^{1+\xi _{j}}
\mathrm{aut}\left( A\right)=\mathrm{Ph}^{1+\lambda }\mathrm{aut}\left(
A\right) \text{, and }d_{n}\longrightarrow d\quad \text{in every }\mathrm{Ph}
^{1+\xi _{j}}\mathrm{aut}\left( A\right)\text{.}
$$

The projective-limit formula for $\varrho_{\lambda }^{\mathrm{Ph}^{1}\mathrm{out}
\left( A\right) }$ and dominated convergence give $d_{n}\rightarrow d$ in $\mathrm{Ph}^{1+\lambda }\mathrm{aut}\left( A\right)$. This completes the
induction.
:::

:::{prf:lemma} Closed exponential charts at every stage, Lemma 9.11 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-closed-hull-chart

Put $N=\mathrm{inn}(A)$ and
$M=\mathrm{Inn}(A)$. For every countable ordinal $\beta$ and every
sufficiently small $R>0$, let

$$
X_\beta=\mathrm{Ph}^{1+\beta}\mathrm{aut}(A),\qquad
Y_\beta=\mathrm{Ph}^{1+\beta}\mathrm{Aut}(A),\qquad
B_R=\{d\in N:\|d\|_N\leq R\},
$$

and set $K_{\beta,R}=\overline{B_R}^{\,X_\beta}$ and
$L_{\beta,R}=\overline{\exp(B_R)}^{\,Y_\beta}$.
Then

$$
\exp:K_{\beta,R}\longrightarrow L_{\beta,R}
$$

is a homeomorphism, with inverse the principal logarithm.
The set $\exp(N\cap K_{\beta,R})$ is contained in $M$ and contains
an identity neighbourhood for the intrinsic topology of $M$.
:::

:::{prf:proof}
Choose $0<R<R_{\ast }$ as in {prf:ref}`lem-dal-transfinite-chart-reflection`,
with $2R<r_0$. Since the topology of $X_\beta$ dominates the operator
norm and $\|d\|\leq2\|d\|_N$ on $N$, the set $K_{\beta,R}$ is
contained in the closed operator-norm ball of radius $2R$, hence in $W_\beta$.
{prf:ref}`prop-dal-local-comparison` gives continuity of
$\exp$ on this set, so $\exp(K_{\beta,R})\subseteq L_{\beta,R}$.
Conversely, if $\exp(d_n)\to y$ in $Y_\beta$ with $d_n\in B_R$,
{prf:ref}`lem-dal-transfinite-chart-reflection` gives $d_n\to d$ in
$X_\beta$ and $y=\exp(d)$. Thus $d\in K_{\beta,R}$, proving
surjectivity. Injectivity follows from the principal chart.

To check continuity of the inverse, suppose that $x_n\in K_{\beta,R}$
and $\exp(x_n)\to\exp(x)$ in $Y_\beta$, with $x\in K_{\beta,R}$.
Choose $d_n\in B_R$ approximating $x_n$ within $1/(n+1)$ in a compatible
metric on $X_\beta$, and such that $\exp(d_n)$ approximates
$\exp(x_n)$ within $1/(n+1)$ in a compatible metric on $Y_\beta$.
This is possible by density and continuity.
{prf:ref}`lem-dal-transfinite-chart-reflection` and uniqueness in the
principal chart give $d_n\to x$ in $X_\beta$, hence $x_n\to x$.
Finally $B_R\subseteq N\cap K_{\beta,R}$, and $\exp(B_R)$ contains
an intrinsic identity neighbourhood in $M$ by
{prf:ref}`lem-dal-exp-homeomorphism`(4).
:::

:::{prf:proposition} Proposition 9.12 of {cite}`LupiniDerivationLength2026`
:label: prop-dal-closed-terminal-exponential-ball

Let $\xi <\omega _{1}$
and suppose that $\mathrm{Ph}^{1+\xi }\mathrm{aut}\left( A\right)=\mathrm{inn
}\left( A\right)$. For every sufficiently small $R>0$, the set

$$
F_{R}:=\left\{ \exp \left( d\right) :d\in \mathrm{inn}\left( A\right)\text{
and }\left\Vert d\right\Vert _{\mathrm{inn}\left( A\right)}\leq R\right\}
$$

is closed in $\mathrm{Ph}^{1+\xi }\mathrm{Aut}\left( A\right)$.
Consequently,

$$
\mathrm{Inn}\left( A\right)\in \boldsymbol{\Sigma }_{2}^{0}\left( \mathrm{Ph}
^{1+\xi }\mathrm{Aut}\left( A\right)\right) \quad \text{and}\quad \ell _{
\mathrm{Ph}}\left( \mathrm{Ph}^{1}\mathrm{Out}\left( A\right)\right) \leq
\xi +1/2\text{.}
$$
:::

:::{prf:proof}
Suppose that $\exp \left( d_{n}\right) \in F_{R}$ converges to $a$ in $\mathrm{Ph}^{1+\xi }\mathrm{Aut}\left( A\right)$. {prf:ref}`lem-dal-transfinite-chart-reflection` gives

$$
a=\exp \left( d\right) \text{, }d\in \mathrm{Ph}^{1+\xi }\mathrm{aut}\left(
A\right)=\mathrm{inn}\left( A\right)\text{, and }d_{n}\longrightarrow d\quad
\text{in }\mathrm{Ph}^{1+\xi }\mathrm{aut}\left( A\right)\text{.}
$$

The canonical topology on the underlying group $\mathrm{Ph}^{1+\xi }\mathrm{
aut}\left( A\right)=\mathrm{inn}\left( A\right)$ and the intrinsic Banach
topology of $\mathrm{inn}\left( A\right)$ are Polish group topologies making
the inclusion into $\mathrm{Ph}^{1}\mathrm{aut}\left( A\right)$ continuous.
They therefore coincide by the uniqueness of the Polish group topology
witnessing that $\mathrm{inn}\left( A\right)$ is a Polish subgroup of $\mathrm{Ph}^{1}\mathrm{aut}\left( A\right)$; see Theorems 9.10 and 15.1
of {cite}`Kechris1995`. Hence

$$
\left\Vert d_{n}-d\right\Vert _{\mathrm{inn}\left( A\right)}\longrightarrow 0
$$

and $\left\Vert d\right\Vert _{\mathrm{inn}\left( A\right)}\leq R$. Thus $a\in F_{R}$, proving that $F_{R}$ is closed in $\mathrm{Ph}^{1+\xi }\mathrm{
Aut}\left( A\right)$.

By {prf:ref}`lem-dal-exp-homeomorphism`(4), for sufficiently small $r<R$, the
set

$$
\left\{ \exp \left( d\right) :d\in \mathrm{inn}\left( A\right)\text{ and }
\left\Vert d\right\Vert _{\mathrm{inn}\left( A\right)}<r\right\}
$$

contains an identity neighbourhood $V$ in the intrinsic Polish group $\mathrm{
Inn}\left( A\right)$. Since $\mathrm{Inn}\left( A\right)$ is separable,
there are $g_{j}\in \mathrm{Inn}\left( A\right)$ such that

$$
\mathrm{Inn}\left( A\right)=\bigcup_{j}g_{j}V\subseteq
\bigcup_{j}g_{j}F_{R}\subseteq \mathrm{Inn}\left( A\right)\text{.}
$$

Translations preserve the canonical topology, so the preceding cover
expresses $\mathrm{Inn}\left( A\right)$ as a countable union of closed
subsets of $\mathrm{Aut}(A)$. This proves the first conclusion, and the
second follows from the definition of phantom length.
:::

:::{prf:proposition} Proposition 9.13 of {cite}`LupiniDerivationLength2026`
:label: prop-dal-half-stage-equivalence

For every countable ordinal $\xi$
,

$$
\mathrm{inn}\left( A\right)\in \boldsymbol{\Sigma }_{2}^{0}\left( \mathrm{Ph}
^{1+\xi }\mathrm{aut}\left( A\right)\right) \quad \Longleftrightarrow \quad
\mathrm{Inn}\left( A\right)\in \boldsymbol{\Sigma }_{2}^{0}\left( \mathrm{Ph}
^{1+\xi }\mathrm{Aut}\left( A\right)\right) \text{.}
$$
:::

:::{prf:proof}
The reverse implication is {prf:ref}`lem-dal-comparison-pointclass`.
For the forward implication use the notation of
{prf:ref}`lem-dal-closed-hull-chart`, with $\beta=\xi$ and $R$ small.
If $N\in\boldsymbol{\Sigma}^0_2(X_\xi)$, then $N\cap K_{\xi,R}$
is relatively $\boldsymbol{\Sigma}^0_2$ in $K_{\xi,R}$.
The homeomorphism onto the closed set $L_{\xi,R}$ gives

$$
\exp(N\cap K_{\xi,R})\in\boldsymbol{\Sigma}^0_2(Y_\xi).
$$

This set is contained in $M$ and contains an intrinsic identity
neighbourhood in $M$. Separability of $M$ therefore expresses $M$
as a countable union of its translates. Translations preserve the
canonical topology, so $M\in\boldsymbol{\Sigma}^0_2(Y_\xi)$.
:::

:::{prf:corollary} Corollary 9.14 of {cite}`LupiniDerivationLength2026`
:label: cor-dal-half-level-equivalence

Let $A$ be a separable unital
C*-algebra. For every countable ordinal $\alpha$,

$$
\ell_{\mathrm{aut}}(A)\leq\alpha+1/2
\quad\Longleftrightarrow\quad
\ell_{\mathrm{Aut}}(A)\leq\alpha+1/2.
$$
:::

:::{prf:proof}
The reverse implication is {prf:ref}`prop-dal-from-derivations-to-automorphisms`.
If $\ell_{\mathrm{aut}}(A)=0$, the forward implication follows from
{prf:ref}`thm-la-der-unital`; this also handles $\alpha=0$.
Otherwise $\alpha>0$, and we write $\alpha=1+\xi$.
{prf:ref}`def-dal-derivation-length` and the hypothesis give
$\mathrm{inn}(A)\in\boldsymbol{\Sigma}^0_2
(\mathrm{Ph}^{1+\xi}\mathrm{aut}(A))$.
{prf:ref}`prop-dal-half-stage-equivalence` gives the same
relative membership for $\mathrm{Inn}(A)$ in
$\mathrm{Ph}^{1+\xi}\mathrm{Aut}(A)$, which is exactly the desired
automorphism-length bound. Only the half-stage threshold is used.
:::

Recall the Solecki rank notation from [](#sec-dal-phantom).
The local estimates give the following preliminary bounds.

:::{prf:corollary} Corollary 9.15 of {cite}`LupiniDerivationLength2026`
:label: cor-dal-solecki-ranks

For every countable ordinal $\xi$,

$$
\mathrm{Ph}^{1+\xi }\mathrm{Aut}\left( A\right)=\mathrm{Inn}\left(
A\right)\quad \Longrightarrow \quad \mathrm{Ph}^{1+\xi }\mathrm{aut}\left(
A\right)=\mathrm{inn}\left( A\right) \quad \Longrightarrow \quad \mathrm{Ph}
^{1+\xi +1}\mathrm{Aut}\left( A\right)=\mathrm{Inn}\left( A\right)\text{.}
$$

Consequently,

$$
\mathrm{rk}_{\mathrm{S}}\left( \mathrm{Ph}^{1}\mathrm{out}(A)\right) \leq
\mathrm{rk}_{\mathrm{S}}\left( \mathrm{Ph}^{1}\mathrm{Out}(A)\right) \leq
\mathrm{rk}_{\mathrm{S}}\left( \mathrm{Ph}^{1}\mathrm{out}(A)\right) +1\text{
.}
$$
:::

:::{prf:proof}
If $\mathrm{Ph}^{1+\xi }\mathrm{Aut}\left( A\right)=\mathrm{Inn}\left(
A\right)$, then the automorphism length is at most $1+\xi$. {prf:ref}`lem-dal-comparison-ordinal` gives that the derivation length is at most $1+\xi$, and hence $\mathrm{Ph}^{1+\xi }\mathrm{aut}\left( A\right)=\mathrm{
inn}\left( A\right)$. If $\mathrm{Ph}^{1+\xi }\mathrm{aut}\left( A\right)=
\mathrm{inn}\left( A\right)$, {prf:ref}`prop-dal-closed-terminal-exponential-ball` gives

$$
\mathrm{Inn}\left( A\right)\in \boldsymbol{\Sigma }_{2}^{0}\left( \mathrm{Ph}
^{1+\xi }\mathrm{Aut}\left( A\right)\right) \text{,}
$$

so the recursive identity in {prf:ref}`lem-dal-metric` gives $\mathrm{Ph}
^{1+\xi +1}\mathrm{Aut}\left( A\right)=\mathrm{Inn}\left( A\right)$. The
inequalities follow by taking the least such stages.
:::

:::{prf:lemma} Additive complexity at every stage, Lemma 9.16 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-complexity

Let $\beta<\omega_1$ and
$2\leq\eta<\omega_1$. Put
$X_\beta=\mathrm{Ph}^{1+\beta}\mathrm{aut}(A)$,
$Y_\beta=\mathrm{Ph}^{1+\beta}\mathrm{Aut}(A)$,
$N=\mathrm{inn}(A)$, and $M=\mathrm{Inn}(A)$.

1. $N\in\boldsymbol{\Sigma}^0_\eta(X_\beta)$ if and only if
   $M\in\boldsymbol{\Sigma}^0_\eta(Y_\beta)$.
2. If $N\in D(\boldsymbol{\Pi}^0_\eta)(X_\beta)$, or if
   $N\in\boldsymbol{\Pi}^0_\eta(X_\beta)$, then
   $M\in\boldsymbol{\Sigma}^0_{\eta+1}(Y_\beta)$.
:::

:::{prf:proof}
Use the closed sets $K_{\beta,R}$ and $L_{\beta,R}$ from
{prf:ref}`lem-dal-closed-hull-chart`. For each of the pointclasses
$\Gamma$ in the statement, membership $N\in\Gamma(X_\beta)$ implies

$$
\exp(N\cap K_{\beta,R})\in\Gamma(Y_\beta),
$$

because restriction to a closed set, a homeomorphism, and extension
from a closed subspace preserve $\Gamma$ when $\eta\geq2$.
This image is contained in $M$ and contains an intrinsic identity
neighbourhood in $M$. Countably many $M$-translates cover $M$.
The class $\boldsymbol{\Sigma}^0_\eta$ is closed under countable
unions, proving the forward implication in (1). The reverse
implication is {prf:ref}`lem-dal-comparison-pointclass`.
Finally, both $\boldsymbol{\Pi}^0_\eta$ and
$D(\boldsymbol{\Pi}^0_\eta)$ are contained in
$\boldsymbol{\Sigma}^0_{\eta+1}$, proving (2).
:::

(sec-dal-preliminary-stagewise-bounds)=
### Preliminary stagewise bounds

:::{prf:proposition} Proposition 9.17 of {cite}`LupiniDerivationLength2026`
:label: prop-dal-preliminary-stage-bounds

For every
countable ordinal $\beta$, put

$$
a=\ell_{\mathrm{Ph}}(\mathrm{Ph}^{1+\beta}\mathrm{out}(A)),\qquad
b=\ell_{\mathrm{Ph}}(\mathrm{Ph}^{1+\beta}\mathrm{Out}(A)).
$$

Then $a\leq b$, and the following preliminary bounds hold:

$$
\begin{array}{c|c}
a & \text{possible values of }b\\ \hline
\xi & \xi,\ \xi+1/2\\
\sigma+1/2-\varepsilon & \sigma+1/2-\varepsilon\\
\xi+1/2 & \xi+1/2\\
\xi+1/2+\varepsilon & \xi+1/2+\varepsilon,\
\xi+3/2-\varepsilon
\end{array}
$$

Here $\xi$ is a countable ordinal and $\sigma$ is a countable successor
ordinal. Neither $a$ nor $b$ is a nonzero limit ordinal.
For $\beta=0$, the first row sharpens to $b=0$ when $a=0$.
:::

:::{prf:proof}
Write $X=\mathrm{Ph}^{1+\beta}\mathrm{aut}(A)$,
$Y=\mathrm{Ph}^{1+\beta}\mathrm{Aut}(A)$,
$N=\mathrm{inn}(A)$, and $M=\mathrm{Inn}(A)$.
The canonical-stage identity is

$$
\mathrm{Ph}^\xi(X/N)=\mathrm{Ph}^{1+\beta+\xi}\mathrm{out}(A),
\qquad
\mathrm{Ph}^\xi(Y/M)=\mathrm{Ph}^{1+\beta+\xi}\mathrm{Out}(A).
$$

Ordinal reflection at $\beta+\xi$, and pointclass reflection
at $\beta+\xi$ or $\beta$ for the relative or global fractional
thresholds, give $a\leq b$ exactly as in {prf:ref}`prop-dal-from-derivations-to-automorphisms`.

Suppose $a=\xi$. {prf:ref}`prop-dal-closed-terminal-exponential-ball`, applied at
$\beta+\xi$, gives $b\leq\xi+1/2$.
If $\xi=0$ or is a limit, there is no lower fractional symbol in this
interval. If $\xi$ is a successor and
$b=\xi+1/2-\varepsilon$, then
$M\in\boldsymbol{\Sigma}^0_{1+\xi+1}(Y)$. Indeed, by {prf:ref}`thm-dal-lupini-complexity` the Borel and phantom lengths of $Y/M$ can
differ only at a value of the form $\sigma+1/2+\varepsilon$, so here
$\ell_{\boldsymbol{\Delta}}(Y/M)=b=\xi+1/2-\varepsilon$; the exactness of
this Borel class means that $M$ lies in
$\Gamma_{\xi+1/2-\varepsilon}=\boldsymbol{\Pi}^0_{1+\xi+1}\cup
\boldsymbol{\Sigma}^0_{1+\xi+1}$ but not in
$\Gamma_\xi=\boldsymbol{\Pi}^0_{1+\xi+1}$, hence in
$\boldsymbol{\Sigma}^0_{1+\xi+1}(Y)$.
{prf:ref}`lem-dal-complexity`(1) gives the same membership for $N$ in $X$.
But $a=\xi$ has exact multiplicative complexity
$\boldsymbol{\Pi}^0_{1+\xi+1}$, by the amended classification,
a contradiction. This proves the first row.

Suppose $a=\sigma+1/2-\varepsilon$. As in the preceding paragraph,
$\ell_{\boldsymbol{\Delta}}(X/N)=a$, so the complexity class of $N$ in $X$
is $\boldsymbol{\Sigma}^0_{1+\sigma+1}$.
{prf:ref}`lem-dal-complexity`(1) gives this additive upper bound for $M$.
By the definition of phantom length it implies
$b\leq\sigma+1/2-\varepsilon$, proving the second row.

The third row follows from $a\leq b$ and
{prf:ref}`prop-dal-half-stage-equivalence` at $\beta+\xi$.

Finally suppose $a=\xi+1/2+\varepsilon$, and put $\eta=1+\xi+1$.
The amended classification gives $N\in D(\boldsymbol{\Pi}^0_\eta)(X)$,
so {prf:ref}`lem-dal-complexity`(2) gives
$M\in\boldsymbol{\Sigma}^0_{\eta+1}(Y)$.
Since $\eta+1=1+(\xi+1)+1$, the definition of the lower fractional
threshold implies
$b\leq\xi+3/2-\varepsilon$.
Between $a$ and this bound the only other value is the ordinal $\xi+1$.
That value would give exact complexity
$\boldsymbol{\Pi}^0_{\eta+1}$ for $M$, contradicting its additive
upper bound. This proves the last row.
All uses of the classification here refer to
Amended Theorem 6.1 of {cite}`LupiniErratum2026`.
If $a$ were a nonzero limit $\lambda$, {prf:ref}`thm-dal-lupini-complexity` would give exact complexity
$\boldsymbol{\Pi}^0_{1+\lambda}$ for the Banach subspace $N$ of
the Fréchet space $X$. This is excluded by
Amended Theorem 10.2 of {cite}`LupiniErratum2026`.
The table then excludes nonzero limit $b$ as well.
Finally, when $\beta=0$, the condition $a=0$ says that inner
derivations are norm-closed. {prf:ref}`prop-dal-klr`
implies that inner automorphisms are closed in the uniform topology, so $b=0$.
:::

(sec-dal-scalar-presentations)=
### Scalar presentations on the primitive spectrum

We replace the two first phantom spaces by scalar presentations over a
common compact space. This makes it possible to compare their ranks
using periodic functions, without requiring an inner principal logarithm
for each inner automorphism in the original exponential chart.

The zero algebra has both lengths zero, so we may assume $A\ne0$
in the scalar construction. Fix a separable unital C*-algebra $A$,
put $X=\mathrm{Prim}(A)$, and
represent $A$ faithfully in the C*-algebra

$$
\mathcal M=\prod_{x\in X}^{\ell^\infty}A/x.
$$

We write $a_x=a+x$ and regard bounded scalar functions on $X$ as central
fields in $\mathcal M$. For bounded real $f$ and circle-valued $u$, set

$$
f^*(x)=\inf_{U\ni x}\sup_{y\in U}f(y),\qquad
f_*(x)=\sup_{U\ni x}\inf_{y\in U}f(y),
$$

$$
o_X(f)=\frac12\sup_{x\in X}(f^*(x)-f_*(x)),\qquad
\Omega_X(u)=\sup_{x\in X}\inf_{U\ni x}
\operatorname{diam}_{\mathbb C}u(U),
$$

where $U$ ranges over open neighbourhoods. The kernels are respectively
$C_b(X,\mathbb R)$ and $C(X,\mathbb T)$. Multiplication by a continuous
circle-valued function leaves $\Omega_X$ unchanged.

:::{prf:lemma} Scalar distance, Lemma 9.18 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-scalar-distance

For every bounded real function $f$ and
every circle-valued function $u$ on $X$,

$$
\operatorname{dist}_{\mathcal M}(f1,A_{\mathrm{sa}})=o_X(f),\qquad
\frac{\Omega_X(u)}{2\sqrt2}\leq
\operatorname{dist}_{\mathcal M}(u1,U(A))\leq2\Omega_X(u).
$$
:::

:::{prf:proof}
For $a=a^*\in A$, the functions
$m_a(x)=\min\sigma(a_x)$ and $M_a(x)=\max\sigma(a_x)$ are upper and
lower semicontinuous, respectively: $\{x:M_a(x)>t\}$ is the primitive
support of $(a-t)_+$, and the assertion for the minimum follows by
replacing $a$ by $-a$. If $\|a-f1\|\leq r$, then

$$
f-r\leq m_a\leq M_a\leq f+r.
$$

Semicontinuous regularization gives
$f^*-r\leq m_a\leq M_a\leq f_*+r$, proving $o_X(f)\leq r$.

For the converse, fix $r>o_X(f)$ and put $v=f^*-r$, $w=f_*+r$.
For each $x$, choose $c_x\in(v(x),w(x))$. The open sets
$U_x=\{y:v(y)<c_x<w(y)\}$ cover $X$. Since $A$ is unital, $X$ is
quasi-compact; retain a finite cover $U_1,\ldots,U_m$, with corresponding
scalars $c_1,\ldots,c_m$. There is a positive partition of the identity
$e_i\in A_+$ subordinate to these sets. Indeed, the ideals $I_i$ with
primitive supports $U_i$ have sum $A$. Choose $x_i\in I_i$ with
$\sum_i x_i=1$. Then $b=\sum_i x_i^*x_i\geq m^{-1}1$, and

$$
e_i=b^{-1/2}x_i^*x_i b^{-1/2}\in(I_i)_+,\qquad \sum_i e_i=1.
$$

For $a=\sum_i c_i e_i$, every nonzero term at $y$ has
$v(y)<c_i<w(y)$, so
$(f(y)-r)1\leq a_y\leq(f(y)+r)1$. Thus $\|a-f1\|\leq r$.
This proves the real distance formula; the partition is not assumed
central, and no scalar partition of unity on $X$ is used.

If $\|z-u1\|\leq r$ for $z\in U(A)$, apply the real formula to the
real and imaginary parts. Intersecting neighbourhoods for the two
coordinates gives $\Omega_X(u)\leq2\sqrt2r$. For the other inequality
the diameter bound suffices when $\Omega_X(u)\geq1$. Otherwise fix
$\Omega_X(u)<r<1$, choose a finite open cover $U_i$ with
$\operatorname{diam}u(U_i)<r$, and choose $x_i\in U_i$. Using a positive
ideal partition as above, put $a=\sum_i u(x_i)e_i\in A$.
At each primitive quotient the nonzero coefficients lie within $r$ of
$u(y)$. A positive unital map from the finite-dimensional commutative
algebra of coefficients is contractive, so $\|a-u1\|\leq r$.
Hence $a$ is invertible in $\mathcal M$ and, by spectral permanence,
in $A$. Its polar unitary $z=a|a|^{-1}$ satisfies
$\|z-a\|\leq r$, since the singular values of $a$ lie in $[1-r,1+r]$.
Thus $\|z-u1\|\leq2r$, proving the assertion.
:::

Choose a countable base for $X$, and let $\mathcal B$ be the Boolean
algebra of subsets it generates. Let $\mathcal F$ be the uniform closure
of the complex Boolean step functions. This is a separable unital
commutative C*-algebra. It contains
$\mathcal C=C_b(X,\mathbb C)$: for a continuous function and a positive
error, quasi-compactness gives a finite base cover of sufficiently small
oscillation, and its first-member Boolean partition gives a uniform
step approximation. The Dauns–Hofmann theorem identifies $\mathcal C1$
with $ZA$; see Theorem 3 of {cite}`ElliottOlesen1974`. In particular
$A\cap\mathcal F1=\mathcal C1$ inside $\mathcal M$.

:::{prf:lemma} Boolean approximation, Lemma 9.19 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-scalar-boolean

For $a=a^*\in A$ and $u\in U(A)$,

$$
\frac12\|\mathrm{ad}(ia)\|\leq
\operatorname{dist}(a,\mathcal F_{\mathrm{sa}}1)
\leq\|\mathrm{ad}(ia)\|,
$$

$$
\frac12\|\mathrm{Ad}(u)-\mathrm{id}_A\|\leq
\operatorname{dist}(u,U(\mathcal F)1)
\leq4\|\mathrm{Ad}(u)-\mathrm{id}_A\|.
$$
:::

:::{prf:proof}
The lower bounds follow from the commutator estimate, since scalar
fields commute with $A$. Put $\kappa=\|\mathrm{ad}(ia)\|$.
Stampfli's formula for irreducible C*-algebras
(Theorem 5 of {cite}`Stampfli1970`), applied to faithful irreducible
representations of $A/x$, gives $M_a(x)-m_a(x)\leq\kappa$.
Fix $\eta>0$ and choose $c_x\in[m_a(x),M_a(x)]$. The open sets

$$
U_x=\{y:m_a(y)<c_x+\eta\}\cap\{y:M_a(y)>c_x-\eta\}
$$

cover $X$. On $U_x$,
$(c_x-\kappa-\eta)1\leq a_y\leq(c_x+\kappa+\eta)1$.
A finite base refinement and its first-member Boolean partition
therefore give $f\in\mathcal F_{\mathrm{sa}}$ with
$\|a-f1\|\leq\kappa+\eta$. Let $\eta$ decrease to zero.

For the unitary estimate put $\kappa=\|\mathrm{Ad}(u)-\mathrm{id}_A\|$.
The commutator norms of $\Re u$ and $\Im u$ are at most $\kappa$,
because $\|\mathrm{ad}(u)\|=\|\mathrm{ad}(u^*)\|=\kappa$.
The real approximation applied to both coordinates gives a complex
Boolean step function $h$ with $\|u-h1\|\leq2\kappa+2\eta$.
Replace each nonzero value of $h$ by its phase and each zero value
by an arbitrary phase, obtaining $z\in U(\mathcal F)$. For every $x$,

$$
\|u_x-z(x)1\|\leq2\|u_x-h(x)1\|.
$$

For $h(x)\ne0$ this follows from
$|1-|h(x)||\leq\|u_x-h(x)1\|$; for $h(x)=0$ use the diameter bound.
Letting $\eta$ decrease proves the result.
:::

:::{prf:proposition} Scalar presentations, Proposition 9.20 of {cite}`LupiniDerivationLength2026`
:label: prop-dal-scalar-presentations

Let $H$ be the completion of
$\mathcal F_{\mathrm{sa}}/\mathcal C_{\mathrm{sa}}$ for $o_X$, and let
$G$ be the completion of $U(\mathcal F)/U(\mathcal C)$ for the invariant
metric induced by $\Omega_X$. Give the denominators their intrinsic
quotient uniform topologies. There are identifications of Polish covers

$$
\mathrm{Ph}^1\mathrm{out}(A)\cong
H/(\mathcal F_{\mathrm{sa}}/\mathcal C_{\mathrm{sa}}),\qquad
\mathrm{Ph}^1\mathrm{Out}(A)\cong G/(U(\mathcal F)/U(\mathcal C))
$$

preserving all canonical stages and the relative additive,
multiplicative, and difference-class memberships of the denominators.
:::

:::{prf:proof}
Inside $\mathcal M$, set

$$
W=\overline{A_{\mathrm{sa}}+\mathcal F_{\mathrm{sa}}1}^{\|\cdot\|},
\qquad L=A_{\mathrm{sa}}+\mathcal F_{\mathrm{sa}}1.
$$

Both summands are closed subspaces of the separable Banach space $W$,
with intersection $\mathcal C_{\mathrm{sa}}1$. Give $L$ the quotient
Banach topology from their direct sum. {prf:ref}`lem-dal-scalar-boolean` identifies $W/\mathcal F_{\mathrm{sa}}1$
with the norm completion of $\mathrm{inn}(A)$, namely
$\mathrm{Ph}^1\mathrm{aut}(A)$: the map on the dense subspace sends
$a+\mathcal F_{\mathrm{sa}}1$ to $\mathrm{ad}(ia)$, and the two norms
are equivalent. Its intrinsic denominator
$L/\mathcal F_{\mathrm{sa}}1$ is $A_{\mathrm{sa}}/ZA_{\mathrm{sa}}$,
with the prescribed norm of $\mathrm{inn}(A)$. On the other hand,
{prf:ref}`lem-dal-scalar-distance` identifies $W/A_{\mathrm{sa}}$ with
$H$, and its intrinsic denominator $L/A_{\mathrm{sa}}$ with
$\mathcal F_{\mathrm{sa}}/\mathcal C_{\mathrm{sa}}$.
Apply {prf:ref}`lem-dal-closed-quotient-invariance` to each closed
summand of $W$ contained in $L$.

For the unitary comparison set

$$
V=\overline{U(A)U(\mathcal F)1}^{\|\cdot\|},\qquad
J=U(A)U(\mathcal F)1.
$$

This is a separable complete group for the uniform metric. The scalar
factor is closed central. The other factor $U(A)$ is closed and normal:
it is normalised by the dense product subgroup, and conjugation is
continuous. Their intersection is $U(ZA)=U(\mathcal C)1$. Give $J$
the intrinsic quotient Polish topology from $U(A)\times U(\mathcal F)$;
the kernel is the closed subgroup
$\{(c,c^{-1}):c\in U(\mathcal C)\}$.
{prf:ref}`lem-dal-scalar-boolean` identifies $V/U(\mathcal F)1$ with
the uniform completion of $\mathrm{Inn}(A)$, which is
$\mathrm{Ph}^1\mathrm{Aut}(A)$. Its intrinsic denominator is
$U(A)/U(ZA)$ with the prescribed topology of $\mathrm{Inn}(A)$.
{prf:ref}`lem-dal-scalar-distance` identifies $V/U(A)$ with $G$,
up to equivalent invariant metrics, and its intrinsic denominator
with $U(\mathcal F)/U(\mathcal C)$. Applying {prf:ref}`lem-dal-closed-quotient-invariance` to both factors proves the
second identification and all the asserted preservation statements.
:::

We now express these scalar metrics as coboundary metrics. Let $K$ be
the Stone space of $\mathcal B$. It is compact, metrizable, and
zero-dimensional, and the uniform step-function identification gives
$\mathcal F=C(K)$. Evaluation defines $j:X\to K$ with dense image;
continuity of $j$ for the original topology of $X$ is not required.
For $x\in X$ put

$$
K_x=\bigcap_{U\ni x}\overline{j(U)}^{\,K},\qquad
E=\bigcup_{x\in X}K_x\times K_x\subseteq K^2.
$$

Each $K_x$ is nonempty and compact. Give $E$ its subspace topology
and denote its coordinate maps by $s,t:E\to K$. Although $E$ need
not be closed or locally compact, $C_b(E,\mathbb R)$ is a Banach
space for the uniform norm.

:::{prf:lemma} Oscillation as a coboundary norm, Lemma 9.21 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-scalar-coboundary

For $f\in C(K,\mathbb R)$ and
$u\in C(K,\mathbb T)$ define

$$
\partial f=f\circ s-f\circ t,\qquad
\partial_{\mathbb T}u=(u\circ s)\overline{u\circ t}.
$$

Identifying these functions on $K$ with their restrictions to $j(X)$,

$$
\|\partial f\|_\infty=2o_X(f),\qquad
\|\partial_{\mathbb T}u-1\|_\infty=\Omega_X(u).
$$

Their kernels are $\mathcal C_{\mathrm{sa}}$ and $U(\mathcal C)$,
respectively. Consequently, if

$$
N=\partial C(K,\mathbb R),\quad
M=\partial_{\mathbb T}C(K,\mathbb T),\quad
P=\overline N^{\|\cdot\|_\infty},\quad
Q=\overline M^{\|\cdot-1\|_\infty},
$$

with the intrinsic quotient topologies on $N$ and $M$, then $P/N$ and
$Q/M$ are the two first phantom covers in {prf:ref}`prop-dal-scalar-presentations`.
:::

:::{prf:proof}
The compact sets $\overline{j(U)}$ are downward directed. Compactness
and continuity therefore give

$$
\max_{K_x}f=\inf_{U\ni x}\sup_{j(U)}f=f^*(x),\qquad
\min_{K_x}f=f_*(x).
$$

The same compact-intersection argument applied to their squares gives

$$
\operatorname{diam}u(K_x)=
\inf_{U\ni x}\operatorname{diam}u(j(U)).
$$

Taking the supremum over $x$ proves both identities. Vanishing local
oscillation at every point is equivalent to continuity on $X$, giving
the kernel assertions. The completion and denominator identifications
now follow from {prf:ref}`prop-dal-scalar-presentations`.
:::

(sec-dal-scalar-integral-saturation)=
### Integral saturation of scalar coboundaries

Retain the compact zero-dimensional space $K$, the space $E$, and the
coboundary groups $N\subseteq P$ and $M\subseteq Q$ above. Give $N$ the
quotient Banach norm

$$
\|\partial f\|_N=\operatorname{dist}(f,\ker\partial),
$$

and give $M$ its intrinsic quotient topology from $C(K,\mathbb T)$.
In particular, $\|n\|_\infty\leq2\|n\|_N$ for $n\in N$.

:::{prf:lemma} Separable exponential lift, Lemma 9.22 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-scalar-separable-exponential-lift

There is a uniformly closed separable additive subgroup
$F_0\subseteq C_b(E,\mathbb R)$ containing $P$ such that

$$
e:F_0\longrightarrow Q,\qquad e(c)=\exp(2\pi i c),
$$

is an open surjection with countable integral kernel $\Lambda$.
Its inverse image of $M$ is $L=N+\Lambda$. With the quotient
topology from $N\times\Lambda_{\mathrm{discrete}}$, the group $L$
is Polish, $N$ is open in $L$ with its original topology, and
$F_0/L\cong Q/M$ preserves canonical stages and relative Borel
pointclasses.
:::

:::{prf:proof}
Exponentiation on $C_b(E,\mathbb R)$ has open image in
$C_b(E,\mathbb T)$, since a circle-valued function uniformly close
to $1$ has a bounded continuous principal logarithm. Its image is
therefore also closed. Every continuous circle-valued function on
$K$ has a continuous real logarithm, by a finite clopen refinement
of local logarithm charts. Consequently $M=e(N)$, and the
exponential image contains $Q$.

Put $F=e^{-1}(Q)$, a uniformly closed subgroup of $C_b(E,\mathbb R)$.
Choose a small symmetric open identity neighbourhood $U$ in $F$ on
which $e$ is a homeomorphism onto a neighbourhood in $Q$. The subgroup
$F_0$ generated by $U$ is open and closed in $F$. It is separable,
since $U$ is separable and $F_0$ is the union of its finite sums, and
it is complete in the uniform metric. It contains the connected
subgroup $N$, hence $P$. Its image is an open, and therefore closed,
subgroup of $Q$ containing the dense subgroup $M$, so $e(F_0)=Q$.
The kernel consists of integral-valued fields and is uniformly
discrete. Separability makes it countable. Since $M=e(N)$,
$e^{-1}(M)=N+\Lambda$, and openness of $e$ makes this subgroup dense
in $F_0$.

The addition map $N\times\Lambda_{\mathrm{discrete}}\to F_0$ has
closed kernel, so its quotient topology makes $L$ Polish. The image
of $N\times\{0\}$ is open and has precisely the intrinsic topology
of $N$. The map $N\to M$ induced by exponentiation is continuous and
surjective, hence open by the Polish-group open mapping theorem.
Its continuity follows by descending the exponential-boundary
square from $C(K,\mathbb R)$. Thus $L/\Lambda$ has the prescribed
intrinsic topology of $M$. The last assertion now follows from
{prf:ref}`lem-dal-closed-quotient-invariance` applied to
$\Lambda\subseteq L\subseteq F_0$.
For the coboundaries of a principal AF groupoid with compact countable unit space,
the same covering is Lemma 5.2 of {cite}`LupiniScattered2026`.
:::

For the remainder of this subsection, write

$$
H_\gamma/N=\mathrm{Ph}^{\gamma}(P/N).
$$

The following arguments require only that $K$ be compact metrizable
and that $s,t:E\to K$ be continuous. For $a>0$ define

$$
D_{\gamma,a}=
\overline{\{n\in N:\|n\|_N\leq a\}}^{\,H_\gamma},\qquad
V_\gamma=\bigcup_{a>0}D_{\gamma,a},\qquad
p_\gamma(v)=\inf\{a>0:v\in D_{\gamma,a}\}.
$$

:::{prf:lemma} Successor gauges, Lemma 9.23 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-scalar-successor-gauges

The gauge $p_\gamma$ makes $V_\gamma$ a Banach space continuously
included in $H_\gamma$, and

$$
\|v\|_\infty\leq2p_\gamma(v),\qquad
H_{\gamma+1}=\overline{N}^{\,(V_\gamma,p_\gamma)}.
$$ (eq-dal-scalar-successor-gauge)

The latter identity respects the canonical topology. If
$H_{\gamma+1}=N$, there is $C\geq1$ such that

$$
\|n\|_N\leq C p_\gamma(n)\qquad(n\in N).
$$ (eq-dal-scalar-terminal-gauge-constant)
:::

:::{prf:proof}
The canonical real stages are separable Fréchet spaces. Every
continuous seminorm $q$ on $H_\gamma$ satisfies
$q(n)\leq C_q\|n\|_N$ on $N$, hence $q(v)\leq C_q a$ on
$D_{\gamma,a}$. These disks are closed, balanced, and convex, and
scale with $a$. Their gauge is a norm because
$\|v\|_\infty\leq2p_\gamma(v)$. Its closed radius-$a$ ball is
$D_{\gamma,a}$: if $p_\gamma(v)\leq a$, scale $v$ from radius
$a+\eta$ into $D_{\gamma,a}$ and let $\eta$ decrease to zero.
A gauge-Cauchy sequence is Cauchy for every seminorm of $H_\gamma$;
completeness there and closedness of the disks prove gauge
completeness. The canonical successor formula

$$
H_{\gamma+1}=\bigcap_{a>0}(N+D_{\gamma,a})
$$

identifies this stage with the gauge closure of $N$, with the same
neighbourhood basis and hence the same topology. When this closure
is $N$, the Banach open mapping theorem gives
{eq}`eq-dal-scalar-terminal-gauge-constant`.
The same gauges are Lemma 4.1 of {cite}`LupiniScattered2026`.
:::

:::{prf:lemma} Periodic calculus, Lemma 9.24 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-scalar-periodic-calculus

Let $\phi:\mathbb R\to\mathbb R$ be Lipschitz and $1$-periodic.
For every countable ordinal $\gamma$ and every integral-valued
$k\in H_\gamma$,

$$
\partial f_j\longrightarrow k\text{ in }H_\gamma
\quad\Longrightarrow\quad
\partial(\phi\circ f_j)\longrightarrow0\text{ in }H_\gamma.
$$

Moreover, whenever $\partial f-k\in V_\gamma$,

$$
p_\gamma\bigl(\partial(\phi\circ f)\bigr)
\leq\operatorname{Lip}(\phi)\,p_\gamma(\partial f-k).
$$ (eq-dal-scalar-periodic-gauge-estimate)
:::

:::{prf:proof}
At stage zero use

$$
|\partial(\phi\circ f)(\zeta)|\leq
\operatorname{Lip}(\phi)\,
\operatorname{dist}(\partial f(\zeta),\mathbb Z)\qquad(\zeta\in E).
$$

Suppose the convergence assertion holds at $\gamma$. For
$a>p_\gamma(\partial f-k)$ choose $g_j\in C(K,\mathbb R)$ with
$\|g_j\|_\infty<a$ and
$\partial g_j\to\partial f-k$ in $H_\gamma$. Such representatives
exist by the quotient norm, after first choosing a slightly smaller
radius. Then $\partial(f-g_j)\to k$, so
$\partial(\phi\circ(f-g_j))\to0$. Since

$$
\|\phi\circ f-\phi\circ(f-g_j)\|_\infty
\leq\operatorname{Lip}(\phi)a,
$$

taking boundaries and closures gives
{eq}`eq-dal-scalar-periodic-gauge-estimate` as $a$ decreases to
$p_\gamma(\partial f-k)$. Together with
{eq}`eq-dal-scalar-successor-gauge`, this estimate proves the
convergence assertion at $\gamma+1$. At a countable limit use the
projective-limit topology. This proves both assertions by
transfinite induction.
The same calculus, by the same induction, is
Theorem 4.2 of {cite}`LupiniScattered2026`.
:::

:::{prf:lemma} Terminal integral separation, Lemma 9.25 of {cite}`LupiniDerivationLength2026`
:label: lem-dal-scalar-terminal-integral-gap

Suppose $H_{\gamma+1}=N$, and choose $C$ as in
{eq}`eq-dal-scalar-terminal-gauge-constant`. In the Banach quotient
$V_\gamma/N$, every nonzero class represented by an integral-valued
element has norm at least $1/(32C)$. In particular the subgroup of
such classes, and each of its subgroups, is closed.
:::

:::{prf:proof}
Write $p=p_\gamma$. Suppose that an integral-valued $k\in V_\gamma$
has quotient norm less than $\eta<1/(32C)$. Choose
$f\in C(K,\mathbb R)$ with $p(k-\partial f)<\eta$. Periodic
calculus applied to sine and cosine, followed by
{eq}`eq-dal-scalar-terminal-gauge-constant`, gives
$a,b\in I=\ker\partial$ such that

$$
\|a-\cos(2\pi f)\|_\infty<3\pi C\eta,\qquad
\|b-\sin(2\pi f)\|_\infty<3\pi C\eta.
$$

Put $u=e^{2\pi if}$, $w=a+ib$, and
$c=3\sqrt2\pi C\eta<1/2$. Then $\|w-u\|_\infty<c$.
The invariant polar unitary $v=w/|w|$ satisfies
$\|v-u\|_\infty<2c<1$. Consequently $u\overline v$ has a
continuous principal logarithm $\theta_0:K\to(-1/2,1/2)$ with

$$
e^{2\pi i\theta_0}=u\overline v,\qquad
\|\theta_0\|_\infty<c/2<7C\eta.
$$

The bound follows from
$|e^{2\pi it}-1|\geq4|t|$ for $|t|\leq1/2$.
Set $h=f-\theta_0$. Since $e^{2\pi ih}=v$ is invariant,
$\partial h$ is integral-valued and belongs to $N$. Moreover,

$$
\|k-\partial h\|_\infty
\leq2p(k-\partial f)+2\|\theta_0\|_\infty
<2\eta+14C\eta<1.
$$

Thus the integral-valued field $k-\partial h$ vanishes, proving
$k\in N$. The asserted gap follows. Differences of distinct
classes have the same gap, so every convergent sequence in any
subgroup of these classes is eventually constant; each such
subgroup is therefore closed.
For countable $K$, Theorem 4.3 and Corollary 4.4 of {cite}`LupiniScattered2026`
obtain the same gap by taking a continuous invariant logarithm of $v$ itself, which
exists because the quotient of $K$ by the invariant functions is countable, hence
zero-dimensional.
:::

Write $S_\gamma/L=\mathrm{Ph}^{\gamma}(F_0/L)$ for the canonical phantom
subgroups associated with the lift in
{prf:ref}`lem-dal-scalar-separable-exponential-lift`.

:::{prf:proposition} Successor termination under integral saturation, Proposition 9.26 of {cite}`LupiniDerivationLength2026`
:label: prop-dal-scalar-integral-saturation-termination

For every countable ordinal $\gamma$,

$$
H_{\gamma+1}=N\quad\Longrightarrow\quad S_{\gamma+1}=L.
$$
:::

:::{prf:proof}
Suppose $H_{\gamma+1}=N$. Since $N$ is intrinsically open in $L$,
{prf:ref}`lem-dal-open-denominator-closure` identifies
$H_\gamma$ with $\overline N^{\,S_\gamma}$, with its induced
canonical topology. Hence closures of intrinsic $N$-balls in
$S_\gamma$ are exactly $D_{\gamma,a}$.

Every class in

$$
\mathcal K=(L\cap V_\gamma)/N\subseteq V_\gamma/N
$$

has an integral representative in $\Lambda\cap V_\gamma$: if
$v=n+\lambda$ with $v\in V_\gamma$ and $n\in N$, then
$\lambda=v-n\in V_\gamma$. {prf:ref}`lem-dal-scalar-terminal-integral-gap` makes $\mathcal K$ closed.
If $x\in\bigcap_{a>0}(L+D_{\gamma,a})$, one radius writes
$x=l+v$ with $l\in L$ and $v\in V_\gamma$. For every $a>0$ choose
$l_a\in L$ and $v_a\in D_{\gamma,a}$ with $x=l_a+v_a$.
Then $l_a-l=v-v_a\in L\cap V_\gamma$ and
$p_\gamma(v-(l_a-l))\leq a$. Therefore
$v+N\in\overline{\mathcal K}=\mathcal K$, whence $v\in L$ and
$x\in L$. The canonical successor formula proves
$S_{\gamma+1}=L$.
For countable $K$, Theorem 4.6 of {cite}`LupiniScattered2026` gives the same
conclusion, by the same argument, for every additive subgroup of $C_b(E,\mathbb R)$
that is Polish for the uniform metric and contains a dense subgroup $N+\Lambda$ with
$\Lambda$ a countable group of integer-valued functions.
:::

(sec-dal-equality-of-lengths-and-complexities)=
### Equality of lengths and complexities

:::{prf:proposition} Equality of the first-phantom ranks, Proposition 9.27 of {cite}`LupiniDerivationLength2026`
:label: prop-dal-equal-residual-ranks

Let $A$ be a separable unital
C*-algebra. Then

$$
\mathrm{rk}_{\mathrm{S}}(\mathrm{Ph}^1\mathrm{out}(A))
=\mathrm{rk}_{\mathrm{S}}(\mathrm{Ph}^1\mathrm{Out}(A)).
$$
:::

:::{prf:proof}
Use the scalar presentations $P/N$ and $Q/M$ above, and put
$r=\mathrm{rk}_{\mathrm{S}}(P/N)$ and
$s=\mathrm{rk}_{\mathrm{S}}(Q/M)$. The denominator $N$ is Banach.
By Amended Theorem 10.2 of {cite}`LupiniErratum2026`,
$r$ cannot be a nonzero limit ordinal: such a rank would give the
same limit phantom length and exact multiplicative limit complexity,
which is excluded for a Banach subspace of a Fréchet space.
If $r>0$, write $r=\gamma+1$. {prf:ref}`prop-dal-scalar-integral-saturation-termination` and {prf:ref}`lem-dal-scalar-separable-exponential-lift` give $s\leq r$.
{prf:ref}`prop-dal-preliminary-stage-bounds` gives
$r\leq s$, so $r=s$.
If $r=0$, inner derivations are norm-closed; {prf:ref}`prop-dal-klr` makes inner automorphisms closed in the uniform
topology as well,
and hence $s=0$.
:::

:::{prf:proposition} LogicArtificialis, Section 9 of {cite}`LupiniDerivationLength2026`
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
Let $r$ be the common rank from {prf:ref}`prop-dal-equal-residual-ranks`. Canonical iteration gives the
same rank for both residual covers at stage $\beta$, namely

$$
\rho_\beta=\min\{\eta<\omega_1:\beta+\eta\geq r\}.
$$

Indeed, iteration through $\eta$ additional stages gives the original
stage $\beta+\eta$, and the sequence remains equal to its denominator
after termination; compare {prf:ref}`cor-dal-solecki-ranks`, which
gives the one-sided version of this comparison directly from the local
estimates. In each strict alternative of {prf:ref}`prop-dal-preliminary-stage-bounds`, the least ordinal greater
than or equal to the automorphism phantom length exceeds the corresponding
least ordinal greater than or equal to the
derivation phantom length by one. Since these ordinals are the
respective Solecki ranks, neither alternative is possible. This proves
equality of the phantom lengths.

When $\rho_\beta=0$, both denominators equal their entire stages,
so all stated pointclass memberships agree. Otherwise they are proper
dense subgroups. Their equal phantom lengths, the amended classification
in Amended Theorem 6.1 of {cite}`LupiniErratum2026`, and the
additive equivalence in {prf:ref}`lem-dal-complexity`(1) give the same
exact denominator pointclasses. Consequently all the asserted
additive, multiplicative, and difference-class memberships agree.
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
force equality at every stage.

:::{prf:theorem} LogicArtificialis, Theorem 9.29 of {cite}`LupiniDerivationLength2026`
:label: thm-la-der-equality

Let $A$ be a separable unital C*-algebra. If $\ell_{\operatorname{aut}}(A)>0$,
then $\ell_{\operatorname{Aut}}(A)=\ell_{\operatorname{aut}}(A)$; if
$\ell_{\operatorname{aut}}(A)=0$, then
$\ell_{\operatorname{Aut}}(A)\in\{0,\tfrac12\}$. Thus $(0,\tfrac12)$ is the only
possible unequal pair of lengths, and neither length is a nonzero limit
ordinal (Theorem 9.29 of {cite}`LupiniDerivationLength2026`).
:::

:::{prf:proof}
The zero case is {prf:ref}`thm-la-der-unital`. Suppose the
derivation length is positive, and put

$$
a=\ell_{\mathrm{Ph}}(\mathrm{Ph}^1\mathrm{out}(A)),\qquad
b=\ell_{\mathrm{Ph}}(\mathrm{Ph}^1\mathrm{Out}(A)).
$$

{prf:ref}`def-dal-derivation-length` gives
$\ell_{\mathrm{aut}}(A)=1+a$. {prf:ref}`prop-dal-from-derivations-to-automorphisms` implies
$\ell_{\mathrm{Aut}}(A)\geq1$, so {prf:ref}`lem-dal-automorphism-shift` gives
$\ell_{\mathrm{Aut}}(A)=1+b$. {prf:ref}`prop-la-der-stagewise` gives $a=b$.
{prf:ref}`prop-dal-preliminary-stage-bounds` excludes
nonzero limit values of $a$. If the positive common global length
were a nonzero limit $\lambda$, the exact shift formula would force
$a=\lambda$, a contradiction.
:::

*Proof summary.* The case of length zero is
{prf:ref}`thm-la-der-unital`. A positive derivation length is one plus the
phantom length of the first phantom stage of the derivations, the automorphism
length is then at least one and equal to one plus the corresponding length on
the automorphism side, and these agree by
{prf:ref}`prop-la-der-stagewise`. Nonzero limit values are excluded on
the derivation side by the classification of Banach spaces with a Polish cover,
and transfer through the equality.

:::{prf:corollary} Corollary 9.30 of {cite}`LupiniDerivationLength2026`
:label: cor-dal-relative-complexity-ranks

With the notation of
{prf:ref}`prop-la-der-stagewise`,

$$
\ell_{\boldsymbol{\Delta}}(X_\beta/N_A)
=\ell_{\boldsymbol{\Delta}}(Y_\beta/M_A).
$$

The least additive, multiplicative, and difference-class Borel
indices of the two denominators agree at every stage. In particular,

$$
\min\{2\leq\eta<\omega_1:N_A\in D(\boldsymbol{\Pi}^0_\eta)(X_\beta)\}
=\min\{2\leq\eta<\omega_1:M_A\in D(\boldsymbol{\Pi}^0_\eta)(Y_\beta)\}.
$$
:::

:::{prf:proof}
Apply the pointclass equivalences in {prf:ref}`prop-la-der-stagewise` and the definition
of Borel length.
:::

:::{prf:corollary} Corollary 9.31 of {cite}`LupiniDerivationLength2026`
:label: cor-dal-local-coset-comparison

Let $U\subseteq X_\beta$ and
$V\subseteq Y_\beta$ be nonempty open sets. For
$1\leq\eta<\omega_1$ and
$\Gamma\in\{\boldsymbol{\Sigma}^0_\eta,
\boldsymbol{\Pi}^0_\eta,\boldsymbol{\Pi}^0_\eta\cup\boldsymbol{\Sigma}^0_\eta,
D(\boldsymbol{\Pi}^0_\eta)\}$,
the restricted coset relations
$E_{N_A}^{X_\beta}\mathbin{\upharpoonright}U$ and
$E_{M_A}^{Y_\beta}\mathbin{\upharpoonright}V$ are either both
potentially $\Gamma$ or neither is potentially $\Gamma$.
:::

:::{prf:proof}
The local coset-complexity corollary (Corollary 1 of {cite}`LupiniErratum2026`) identifies each potential bound
with membership of the denominator in the same pointclass. Apply {prf:ref}`prop-la-der-stagewise`.
:::

:::{prf:corollary} LogicArtificialis, Corollary 9.32 of {cite}`LupiniDerivationLength2026`
:label: cor-la-der-thresholds

For a separable unital C*-algebra $A$ and every countable ordinal $\alpha$,
$\ell_{\operatorname{aut}}(A)\leq\alpha+\tfrac12$ if and only if
$\ell_{\operatorname{Aut}}(A)\leq\alpha+\tfrac12$, and
$\ell_{\operatorname{aut}}(A)\in[\alpha,\alpha+1)$ if and only if
$\ell_{\operatorname{Aut}}(A)\in[\alpha,\alpha+1)$
(Corollary 9.32 of {cite}`LupiniDerivationLength2026`).
:::

:::{prf:proof}
The lengths agree when positive on the derivation side. The only
possible unequal pair, $(0,1/2)$, satisfies the same bounds and
belongs to the same interval $[0,1)$. (The first equivalence was already
obtained, without the equality theorem, in {prf:ref}`cor-dal-half-level-equivalence`.)
:::

*Proof summary.* The lengths agree when the derivation length is
positive, and the only unequal pair, $(0,\tfrac12)$, satisfies the same bounds
and lies in $[0,1)$.

:::{prf:remark}
:label: rem-dal-comparison-scope

The integral-separation argument
excludes both strict alternatives in {prf:ref}`prop-dal-preliminary-stage-bounds`, including the jump from
$\alpha+1/2+\varepsilon$ to $\alpha+3/2-\varepsilon$.
Its use of scalar coboundaries is essential to this proof: the
closed exponential chart of {prf:ref}`lem-dal-closed-hull-chart`
by itself does not show that an inner automorphism in the chart
has inner principal logarithm. The argument uses only a small
relative logarithm in the scalar model.
:::
