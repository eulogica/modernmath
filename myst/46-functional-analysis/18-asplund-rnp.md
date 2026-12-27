(sec-asplund-rnp)=
# Asplund spaces and the Radon–Nikodým property

Asplund spaces are the Banach spaces on which continuous convex functions are
generically Fréchet differentiable. They are characterized by
a dentability property of their duals, and the duals with
the Radon–Nikodým property are characterized by separability of the duals of separable
subspaces. Together these results tie differentiability, the geometry of dual
balls, and separability.

:::{prf:definition} Asplund space
:label: def-asplund

A real Banach space $E$ is an *Asplund space* if every continuous convex
function on an open convex subset of $E$ is Fréchet differentiable on a dense
$G_\delta$ subset of its domain. Being an
Asplund space is invariant under isomorphisms.
:::

:::{prf:definition} Weak* dentability
:label: def-weak-star-dentable

For $C\subseteq E^*$, a *weak\* slice* of $C$ is a set
$\{f\in C:f(x)>\sup_{g\in C}g(x)-\alpha\}$ with $x\in E$, $\|x\|=1$, and
$\alpha>0$; $C$ is *weak\* dentable* if it has weak\* slices of arbitrarily
small norm diameter.
:::

:::{prf:theorem} Asplund spaces and weak\* dentability of the dual
:label: thm-namioka-phelps

For a real Banach space $E$ the following are equivalent:

1. $E$ is an Asplund space;
1. every weak\* compact convex subset of $E^*$ is weak\* dentable;
1. every non-empty bounded subset of $E^*$ has non-empty relatively weak\*
   open subsets of arbitrarily small diameter;
1. every non-empty weak\* compact subset of $E^*$ has non-empty relatively weak\*
   open subsets of arbitrarily small diameter.
:::

:::{prf:theorem}
:label: thm-asplund-examples

1. A separable Banach space is an Asplund space if and only if its dual is
   separable.
1. Reflexive spaces, and more generally spaces whose dual is WCG, are
   Asplund spaces.
1. For every set $\Gamma$, $c_0(\Gamma)$ is an Asplund space.
1. For a compact Hausdorff space $K$, $C(K)$ is an Asplund space if and only
   if $K$ is dispersed, that is, every non-empty subset of $K$ has a relatively
   isolated point.

In particular $\ell^1$ and $C[0,1]$ are not Asplund spaces, by (1) and (4).
:::

:::{prf:theorem} Permanence
:label: thm-asplund-permanence

Closed subspaces and quotients of Asplund spaces are Asplund spaces; the $c_0$-sum
and the $\ell^p$-sum, $1<p<\infty$, of any family of Asplund spaces is an Asplund
space; and if $F$ is a closed subspace of $E$ such that $F$ and $E/F$ are Asplund
spaces, then $E$ is an Asplund space.
:::

:::{prf:definition} Radon–Nikodým property
:label: def-rnp

A Banach space $X$ has the *Radon–Nikodým property* (RNP) if for every
finite measure space $(S,\Sigma,\mu)$, every vector measure on $\Sigma$ with values in $X$ that has finite
variation ({prf:ref}`def-variation-of-vector-measure`) and is absolutely continuous with respect to $\mu$ is the
indefinite integral of a Bochner integrable function ({prf:ref}`def-bochner-integral`). A Banach space has the RNP if and only if every
bounded subset is dentable, that is, has
slices of arbitrarily small diameter. This equivalence is given
here without proof.
:::

:::{prf:theorem} Dual spaces with the Radon–Nikodým property
:label: thm-stegall

The dual $X^*$ of a Banach space $X$ has the Radon–Nikodým property if and
only if every separable closed subspace of $X$ has a separable dual.
:::

:::{prf:corollary}
:label: cor-asplund-rnp

For a real Banach space $E$ the following are equivalent:

1. $E$ is an Asplund space;
1. every separable closed subspace of $E$ has a separable dual;
1. $E^*$ has the Radon–Nikodým property.

The equivalence of (2) and (3) is
{prf:ref}`thm-stegall`. In particular, for compact
Hausdorff spaces $K$, $C(K)$ is an Asplund space if and only if $C(K)^*$ has the
Radon–Nikodým property.
:::

A Banach space is sometimes called Asplund if every separable subspace has a separable dual; by
{prf:ref}`cor-asplund-rnp` this agrees with {prf:ref}`def-asplund`.

% history

Mazur proved in 1933 that a continuous convex function on a separable Banach space is Gâteaux
differentiable at the points of a dense $G_\delta$ set {cite:p}`Mazur1933`. Lindenstrauss
obtained Fréchet differentiability on separable reflexive spaces in 1963
{cite:p}`Lindenstrauss1963`. Asplund took up the question in general in 1968
{cite:p}`Asplund1968`. Asplund called the spaces of {prf:ref}`def-asplund` strong
differentiability spaces and proved that spaces with separable dual, and the spaces
$c_0(\Gamma)$, are of this kind, that quotients inherit the property, and that condition (1) of
{prf:ref}`thm-namioka-phelps` implies the others.

Namioka and Phelps gave these spaces their present name in 1975 and proved the converse of the
last result, from which they derived the other statements of {prf:ref}`thm-asplund-examples` and
{prf:ref}`thm-asplund-permanence` (introduction and Theorems 6 and 11 of
{cite}`NamiokaPhelps1975`). That a space with weakly compactly generated dual is an Asplund
space was obtained independently by Collier {cite:p}`Collier1976`.

The Radon–Nikodým theorem for measures with values in a Banach space was studied by Dunford and
Pettis in 1940 {cite:p}`DunfordPettis1940` and by Phillips; from their work it follows that
reflexive spaces and separable dual spaces have the Radon–Nikodým property (introduction of
{cite}`Stegall1975`). Rieffel introduced dentable sets and showed that a space in which every
bounded set is dentable has the property {cite:p}`Rieffel1967`. The converse follows from a
result of Maynard {cite:p}`Maynard1973` together with one of Davis and Phelps
{cite:p}`DavisPhelps1974`. In {prf:ref}`thm-stegall` the sufficiency of the separability
condition is due to Uhl {cite:p}`Uhl1972`, and the necessity to Stegall {cite:p}`Stegall1975`;
see introduction, Theorems A and C of {cite}`Stegall1975`.

Namioka and Phelps showed that (1) implies (2) and (3) in {prf:ref}`cor-asplund-rnp`, and that
the converse holds for the spaces $C(K)$. They asked whether every space whose dual has the
Radon–Nikodým property is an Asplund space (p. 745 of {cite}`NamiokaPhelps1975`), and recorded
that Morris had proved this for weakly compactly generated spaces (p. 749 of
{cite}`NamiokaPhelps1975`). Stegall answered the question in the affirmative in 1978
{cite:p}`Stegall1978`.

The text follows the original papers and the lecture notes of Phelps {cite:p}`Phelps1993`, where
the Radon–Nikodým property is defined by dentability (Definition 5.2 of {cite}`Phelps1993`).
Hájek, Montesinos, Vanderwerff, and Zizler define Asplund spaces by the separability of the duals
of separable subspaces (Section 2.2, p. 53 of {cite}`HajekMontesinosVanderwerffZizler2008`), and
note the characterisation by condition (4) of {prf:ref}`thm-namioka-phelps` (Section 2.4, p. 63
of {cite}`HajekMontesinosVanderwerffZizler2008`).

% formalisation-note

The formalisation links on this page point to Tau Ceti, to the files `Basic.lean`,
`Universal.lean`, and `SeparableDual.lean` of the directory
`TauCeti/MeasureTheory/VectorMeasure/RadonNikodymProperty`. Asplund spaces were not found in
either library.
