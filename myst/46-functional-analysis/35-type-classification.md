(sec-type-classification)=
# The type classification of von Neumann algebras

Finiteness of projections, defined through Murray–von Neumann equivalence as finiteness of sets
is defined through cardinality, divides every von Neumann algebra canonically into a direct sum
of algebras of types I, II$_1$, II$_\infty$, and III; a factor has exactly one type. The types of
factors correspond to the possible ranges of a relative dimension function on projections; the
decomposition of arbitrary von Neumann algebras follows by the comparison theorem
({prf:ref}`thm-comparison-theorem`).

:::{prf:definition} Finite and abelian projections
:label: def-finite-projection

A projection $p$ in a C*-algebra $A$ is *abelian* if $pAp$ is
commutative; *finite* if $p\sim p'\leq p$ implies $p'=p$;
*infinite* if it is not finite; and *properly infinite* if there
are mutually orthogonal projections $p_1,p_2\leq p$ with $p\sim p_1$ and
$p\sim p_2$. A unital C*-algebra is finite, infinite, or properly infinite if its
unit has this property. Abelian projections are finite, and
projections equivalent to, or subordinate to, finite (abelian) projections are
finite (abelian); the finite projections of $B(H)$ are those of finite rank.
:::

:::{prf:proposition}
:label: prop-infinite-projections

Let $p$ be a projection in a von Neumann algebra $M$.

1. $p$ is infinite if and only if it has a sequence of mutually orthogonal,
   equivalent, nonzero subprojections; in a general C*-algebra only the
   forward implication holds.
1. If $p$ is infinite, there is a central projection $z$ with $pz$ nonzero
   and properly infinite; $p$ is properly
   infinite if and only if $pz$ is $0$ or infinite for every central projection
   $z$, and then $p=p_1+p_2$ with $p_1\perp p_2$ and $p_1\sim p_2\sim p$.
1. $p$ is finite if and only if, for subprojections $q$, $r$ of $p$,
   $q\sim r$ implies $p-q\sim p-r$.
1. If $p$ and $q$ are finite, so is $p\vee q$.
1. If $p$ is abelian, every subprojection of $p$ has the form $pz$ with
   $z$ central, and $p\precsim q$ for every projection $q$ with $z_p\leq z_q$.
:::

:::{prf:definition} Types
:label: def-vn-types

A projection $p$ in a von Neumann algebra $M$ is *semifinite* if every
nonzero subprojection of $p$ contains a nonzero finite subprojection,
*purely infinite* if it contains no nonzero finite subprojection,
*continuous* if it contains no nonzero abelian subprojection, and
*discrete* if every nonzero subprojection contains a nonzero abelian
subprojection; $M$ has one of these properties if its unit has it. A von Neumann algebra is of
*type I* if it is discrete, of *type II* if it is continuous and
semifinite, more precisely of *type II$_1$* if it is moreover finite and
of *type II$_\infty$* if it is moreover properly infinite, and of
*type III* if it is purely infinite. For a cardinal $n$, finite or infinite, a type I
von Neumann algebra is of *type I$_n$* if its unit is the sum of $n$
equivalent abelian projections. A von Neumann algebra is of type I, of type II, or
of type III if and only if its commutant is of the same one of these three types,
but the subscripts of the two algebras need not agree (see also {prf:ref}`ex-commutant-types`).
:::

:::{prf:example} Types of commutants
:label: ex-commutant-types

The subscripts of a von Neumann algebra and of its commutant can differ, in type I and in type II.

1. Let $H$ and $K$ be Hilbert spaces of dimensions $n,k\geq1$, finite or infinite. On
   $H\otimes K$ the factor $B(H)\otimes1$ is of type I$_n$, and its commutant
   $1\otimes B(K)$ is of type I$_k$. For example, $M_2(\mathbb{C})\otimes1_3$, which acts on
   $\mathbb{C}^2\otimes\mathbb{C}^3$, is of type I$_2$, and its commutant
   $1_2\otimes M_3(\mathbb{C})$ is of type I$_3$.
1. Let $N$ be a factor of type II$_1$ with its faithful normal tracial state $\tau$. In the
   *standard representation*, $N$ acts by left multiplication on $L^2(N,\tau)$, the
   completion of $N$ in the norm $\|x\|_2=\tau(x^*x)^{1/2}$, and its commutant $N'$ is also a
   factor of type II$_1$. Let $K$ be a Hilbert space. The amplification $N\otimes1$ on
   $L^2(N,\tau)\otimes K$ is isomorphic to $N$, hence of type II$_1$, and its commutant
   $N'\mathbin{\bar\otimes}B(K)$ is of type II$_1$ if $K$ is finite-dimensional and nonzero, and
   of type II$_\infty$ if $K$ is infinite-dimensional.
:::

:::{prf:proof}
The commutants of the amplifications are given by
{prf:ref}`prop-amplification-commutant`. The unit of $B(H)$ is the sum of $n$ equivalent
projections of rank one, which are abelian, and (1) follows. In (2) the types of
$N'\mathbin{\bar\otimes}B(K)$ follow from the type of $N'$ by {prf:ref}`thm-tensor-types`.

The algebra $N'$ is a factor, since its centre is that of $N$, and it is of type II because
$N$ is ({prf:ref}`def-vn-types`). It remains to show that $N'$ is finite. Let
$\hat1\in L^2(N,\tau)$ be the class of the unit, a cyclic vector for $N$, and let $J$ be the
conjugate-linear isometry of $L^2(N,\tau)$ with $J(y\hat1)=y^*\hat1$ for $y\in N$, so that
$\langle J\xi,\eta\rangle=\langle J\eta,\xi\rangle$. For $a\in N'$ and $y\in N$,

$$
\langle Ja\hat1,y\hat1\rangle=\langle y^*\hat1,a\hat1\rangle=\langle a^*y^*\hat1,\hat1\rangle
=\langle y^*a^*\hat1,\hat1\rangle=\langle a^*\hat1,y\hat1\rangle,
$$

so $Ja\hat1=a^*\hat1$. Hence, for $a,b\in N'$,

$$
\langle ab\hat1,\hat1\rangle=\langle b\hat1,Ja\hat1\rangle=\langle a\hat1,Jb\hat1\rangle
=\langle ba\hat1,\hat1\rangle.
$$

So $a\mapsto\langle a\hat1,\hat1\rangle$ is a tracial state on the factor $N'$, that is, a
centre-valued trace, and $N'$ is finite by {prf:ref}`prop-centre-valued-trace-finite`.
:::

:::{prf:theorem} Type decomposition
:label: thm-type-decomposition

Every von Neumann algebra $M$ has a unique decomposition
$$
M=Mz_{\mathrm{I}}\oplus Mz_{\mathrm{II}_1}\oplus Mz_{\mathrm{II}_\infty}\oplus Mz_{\mathrm{III}}
$$
by mutually orthogonal central projections with sum $1$, in which
$Mz_{\mathrm{I}}$ is of type I, $Mz_{\mathrm{II}_1}$ of type II$_1$,
$Mz_{\mathrm{II}_\infty}$ of type II$_\infty$, and $Mz_{\mathrm{III}}$ of
type III; some summands may be zero. Here $z_{\mathrm{I}}$ is the supremum of
the abelian projections of $M$, $z_{\mathrm{I}}+z_{\mathrm{II}_1}+z_{\mathrm{II}_\infty}$
is the supremum of its finite projections, and $M$ is similarly the direct sum
of a finite and a properly infinite part.
In particular a factor is of exactly one of the types I, II$_1$, II$_\infty$,
and III.
:::

:::{prf:theorem} Dimension function of a factor
:label: thm-dimension-function

Let $M$ be a countably decomposable factor. There is a function $d$ on the
projections of $M$, unique up to a positive factor, with values in
$[0,\infty]$, constant on equivalence classes, additive on orthogonal
projections, and such that $p\precsim q$ if and only if $d(p)\leq d(q)$. Its
range is, after normalisation,

- $\{0,1,\dots,n\}$ if $M$ is of type I$_n$ with $n$ finite;
- $\{0,1,2,\dots,\infty\}$ if $M$ is of type I$_\infty$;
- $[0,1]$ if $M$ is of type II$_1$;
- $[0,\infty]$ if $M$ is of type II$_\infty$;
- $\{0,\infty\}$ if $M$ is of type III.
:::

:::{prf:proposition}
:label: prop-factor-ideals

A factor of type I$_n$ with $n$ finite or of type II$_1$, and a countably
decomposable factor of
type III, are simple C*-algebras. A countably decomposable factor of
type I$_\infty$ or II$_\infty$ has exactly one nontrivial norm-closed ideal,
the closure of the set of elements of finite trace.
:::

% history

The classification of factors is due to Murray and von Neumann, in 1936. For a factor on a
separable Hilbert space they defined finite and infinite closed subspaces as one defines finite
and infinite sets, proved that the span of two finite subspaces is finite, and constructed the
relative dimension function. They showed that it is unique up to a factor and that its range is
one of the five sets of {prf:ref}`thm-dimension-function` (Theorems VII and VIII of
{cite}`MurrayvonNeumann1936`). The names I$_n$, I$_\infty$, II$_1$, and II$_\infty$ are theirs.
They also proved that a factor and its commutant are both of type I, both of type II, or both of
type III (Theorem X of {cite}`MurrayvonNeumann1936`). A dimension with a continuous range of
values was a new phenomenon, and they regarded the factors of type II$_1$, more than $B(H)$, as
the natural limit of the matrix algebras. The paper gives examples of all types except III.
Whether factors of type III exist was left open, and von Neumann settled it in 1940
{cite:p}`vonNeumann1940Rings`.

For algebras that are not factors, von Neumann's reduction theory, which was written in 1937 and
1938 and published in 1949, writes an algebra on a separable space as a direct integral of factors
(p. 401, and Theorem VII, p. 460 of {cite}`vonNeumann1949`). The indices of the factors of type
I$_n$ form a measurable set, and so do those of the factors of type II$_1$; whether the types
II$_\infty$ and III can be separated in the same way was left open (Theorem IX, pp. 470–471 of
{cite}`vonNeumann1949`). Dixmier worked without this theory and without separability. The paper of
1949 on rings of finite class introduces the abelian projections, under the name of irreducible
subspaces ({cite}`Dixmier1949`; 5.5.14 of {cite}`Pedersen2018`). Kaplansky defined the types I,
II, and III by abelian and finite projections in 1951, and proved that every AW*-algebra is a
direct sum of algebras of the three types (Theorem 4.6 of {cite}`Kaplansky1951Projections`).

{prf:ref}`prop-factor-ideals` was proved for factors on a separable Hilbert space by Gelfand and
Neumark in 1943 {cite:p}`GelfandNeumark1943`. The case of $B(H)$ is due to Calkin
{cite:p}`Calkin1941`. The text follows the books of Blackadar and Dixmier
{cite:p}`Blackadar2006, Dixmier1981`.

% formalisation-note

Infinite and properly infinite projections are formalised in Tau Ceti by the Tau Ceti contributors,
for ordered $*$-rings, in `TauCeti/Analysis/CStarAlgebra/Projection/Infinite.lean`, and finite von
Neumann algebras are in `TauCeti/Analysis/VonNeumannAlgebra/Finite.lean`. The types of von Neumann
algebras and the theorems on them were not found in Mathlib or in Tau Ceti.
