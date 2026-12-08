(sec-type-classification)=
# The type classification of von Neumann algebras

Finiteness of projections, defined through Murray–von Neumann equivalence as
finiteness of sets is defined through cardinality, divides every von Neumann
algebra canonically into a direct sum of algebras of types I, II$_1$,
II$_\infty$ and III; a factor has exactly one type. Murray and von Neumann
found the types of factors as the possible ranges of a relative dimension
function on projections (Theorems VII and VIII of {cite}`MurrayvonNeumann1936`);
the decomposition of arbitrary von Neumann algebras follows by the comparison
theorem ({prf:ref}`thm-comparison-theorem`).

:::{prf:definition} Finite and abelian projections
:label: def-finite-projection

A projection $p$ in a C*-algebra $A$ is *abelian* if $pAp$ is
commutative; *finite* if $p\sim p'\leq p$ implies $p'=p$;
*infinite* if it is not finite; and *properly infinite* if there
are mutually orthogonal projections $p_1,p_2\leq p$ with $p\sim p_1$ and
$p\sim p_2$. A unital C*-algebra is finite, infinite or properly infinite if its
unit is (III.1.3.1 of {cite}`Blackadar2006`). Abelian projections are finite, and
projections equivalent to, or subordinate to, finite (abelian) projections are
finite (abelian); the finite projections of $B(H)$ are those of finite rank
(III.1.3.1 of {cite}`Blackadar2006`).
:::

:::{prf:proposition}
:label: prop-infinite-projections

Let $p$ be a projection in a von Neumann algebra $M$.

1. $p$ is infinite if and only if it has a sequence of mutually orthogonal,
   equivalent, nonzero subprojections; in a general C*-algebra only the
   forward implication holds (III.1.3.2 of {cite}`Blackadar2006`).
1. If $p$ is infinite, there is a central projection $z$ with $pz$ nonzero
   and properly infinite (III.1.3.4 of {cite}`Blackadar2006`); $p$ is properly
   infinite if and only if $pz$ is $0$ or infinite for every central projection
   $z$, and then $p=p_1+p_2$ with $p_1\perp p_2$ and $p_1\sim p_2\sim p$
  (III.1.3.5 of {cite}`Blackadar2006`).
1. $p$ is finite if and only if, for subprojections $q$, $r$ of $p$,
   $q\sim r$ implies $p-q\sim p-r$ (III.1.3.8 of {cite}`Blackadar2006`).
1. If $p$ and $q$ are finite, so is $p\vee q$ (III.1.3.9 of {cite}`Blackadar2006`).
1. If $p$ is abelian, every subprojection of $p$ has the form $pz$ with
   $z$ central, and $p\precsim q$ for every projection $q$ with $z_p\leq z_q$
  (III.1.3.10 of {cite}`Blackadar2006`).
:::

:::{prf:definition} Types
:label: def-vn-types

A projection $p$ in a von Neumann algebra $M$ is *semifinite* if every
nonzero subprojection of $p$ contains a nonzero finite subprojection,
*purely infinite* if it contains no nonzero finite subprojection,
*continuous* if it contains no nonzero abelian subprojection, and
*discrete* if every nonzero subprojection contains a nonzero abelian
subprojection; $M$ has one of these properties if its unit has it
(III.1.4.2 and III.1.4.4 of {cite}`Blackadar2006`). A von Neumann algebra is of
*type I* if it is discrete, of *type II* if it is continuous and
semifinite, more precisely of *type II$_1$* if it is moreover finite and
of *type II$_\infty$* if it is moreover properly infinite, and of
*type III* if it is purely infinite (III.1.4.7 of {cite}`Blackadar2006`; I.8.4 of {cite}`Dixmier1981`). For a cardinal $n$, finite or infinite, a type I
von Neumann algebra is of *type I$_n$* if its unit is the sum of $n$
equivalent abelian projections (III.1.5.12 of {cite}`Blackadar2006`). A von Neumann algebra and its commutant have the
same type (I.8.4 of {cite}`Dixmier1981`).
:::

:::{prf:theorem} Type decomposition
:label: thm-type-decomposition

Every von Neumann algebra $M$ has a unique decomposition
$$
M=Mz_{\mathrm{I}}\oplus Mz_{\mathrm{II}_1}\oplus Mz_{\mathrm{II}_\infty}\oplus Mz_{\mathrm{III}}
$$
by mutually orthogonal central projections with sum $1$, in which
$Mz_{\mathrm{I}}$ is of type I, $Mz_{\mathrm{II}_1}$ of type II$_1$,
$Mz_{\mathrm{II}_\infty}$ of type II$_\infty$ and $Mz_{\mathrm{III}}$ of
type III; some summands may be zero. Here $z_{\mathrm{I}}$ is the supremum of
the abelian projections of $M$, $z_{\mathrm{I}}+z_{\mathrm{II}_1}+z_{\mathrm{II}_\infty}$
is the supremum of its finite projections, and $M$ is similarly the direct sum
of a finite and a properly infinite part
(III.1.4.1, III.1.4.3, III.1.4.5, III.1.4.6 and III.1.4.7 of {cite}`Blackadar2006`).
In particular a factor is of exactly one of the types I, II$_1$, II$_\infty$
and III (III.1.4.7 of {cite}`Blackadar2006`).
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
- $\{0,\infty\}$ if $M$ is of type III

(III.1.7.2, III.1.7.7 and III.1.7.9 of {cite}`Blackadar2006`). For factors acting on
separable Hilbert spaces, this is the classification of Murray and von
Neumann, who proved the existence and uniqueness of the relative dimension
function and found these five possible ranges
(Theorems VII and VIII of {cite}`MurrayvonNeumann1936`).
:::

:::{prf:proposition}
:label: prop-factor-ideals

A factor of type I$_n$ with $n$ finite or of type II$_1$, and a countably
decomposable factor of
type III, are simple C*-algebras. A countably decomposable factor of
type I$_\infty$ or II$_\infty$ has exactly one nontrivial norm-closed ideal,
the closure of the set of elements of finite trace
(III.1.7.11 of {cite}`Blackadar2006`).
:::
