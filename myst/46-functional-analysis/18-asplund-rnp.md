(sec-asplund-rnp)=
# Asplund spaces and the Radon–Nikodým property

Asplund spaces are the Banach spaces on which continuous convex functions are
generically Fréchet differentiable. Namioka and Phelps characterized them by
a dentability property of their duals, and Stegall characterized the duals with
the Radon–Nikodým property by separability of the duals of separable
subspaces. Together these results tie differentiability, the geometry of dual
balls and separability.

:::{prf:definition} Asplund space
:label: def-asplund

A real Banach space $E$ is an *Asplund space* if every continuous convex
function on an open convex subset of $E$ is Fréchet differentiable on a dense
$G_\delta$ subset of its domain (introduction of {cite}`NamiokaPhelps1975`). Being an
Asplund space is invariant under isomorphisms
(introduction of {cite}`NamiokaPhelps1975`).
:::

:::{prf:definition} Weak* dentability
:label: def-weak-star-dentable

For $C\subseteq E^*$, a *weak\* slice* of $C$ is a set
$\{f\in C:f(x)>\sup_{g\in C}g(x)-\alpha\}$ with $x\in E$, $\|x\|=1$ and
$\alpha>0$; $C$ is *weak\* dentable* if it has weak\* slices of arbitrarily
small norm diameter (p. 736, Definition of {cite}`NamiokaPhelps1975`).
:::

:::{prf:theorem} Namioka–Phelps
:label: thm-namioka-phelps

For a real Banach space $E$ the following are equivalent:

1. $E$ is an Asplund space;
1. every weak\* compact convex subset of $E^*$ is weak\* dentable;
1. every non-empty bounded subset of $E^*$ has non-empty relatively weak\*
   open subsets of arbitrarily small diameter;
1. every non-empty weak\* compact subset of $E^*$ has non-empty relatively weak\*
   open subsets of arbitrarily small diameter.

(Lemma 3 and Theorem 6 of {cite}`NamiokaPhelps1975`). The implication from (1) to the
other conditions is Asplund's theorem that the dual of an Asplund space is a
(DA)-space, as attributed in (introduction of {cite}`NamiokaPhelps1975`).
:::

:::{prf:theorem}
:label: thm-asplund-examples

1. A separable Banach space is an Asplund space if and only if its dual is
   separable (Corollary 10 of {cite}`NamiokaPhelps1975`).
1. Reflexive spaces, and more generally spaces whose dual is WCG, are
   Asplund spaces (introduction and Corollary 7 of {cite}`NamiokaPhelps1975`).
1. For every set $\Gamma$, $c_0(\Gamma)$ is an Asplund space, a theorem of
   Asplund as attributed in (p. 741 of {cite}`NamiokaPhelps1975`).
1. For a compact Hausdorff space $K$, $C(K)$ is an Asplund space if and only
   if $K$ is dispersed, that is, every non-empty subset of $K$ has a relatively
   isolated point (Theorem 18 and p. 746 of {cite}`NamiokaPhelps1975`).

In particular $\ell^1$ and $C[0,1]$ are not Asplund spaces, by (1) and (4).
:::

:::{prf:theorem} Permanence
:label: thm-asplund-permanence

Closed subspaces and quotients of Asplund spaces are Asplund spaces; the $c_0$-sum
and the $\ell^p$-sum, $1<p<\infty$, of any family of Asplund spaces is an Asplund
space; and if $F$ is a closed subspace of $E$ such that $F$ and $E/F$ are Asplund
spaces, then $E$ is an Asplund space (Theorems 11, 12, 13
and 14 of {cite}`NamiokaPhelps1975`). The statement on quotients is due to Asplund, as
attributed in (Theorem 11 of {cite}`NamiokaPhelps1975`).
:::

:::{prf:definition} Radon–Nikodým property
:label: def-rnp

A Banach space $X$ has the *Radon–Nikodým property* (RNP) if for every
finite measure space $(S,\Sigma,\mu)$, every $X$-valued measure on $\Sigma$ of
finite total variation that is absolutely continuous with respect to $\mu$ is the
indefinite integral of a Bochner integrable function
(introduction of {cite}`Stegall1975`). A Banach space has the RNP if and only if every
bounded subset is dentable, a combination of results of Rieffel, Maynard, and
Davis and Phelps as attributed in (introduction,
Theorem C of {cite}`Stegall1975`); Namioka and Phelps use the equivalent formulation by
slices of small diameter (p. 741 of {cite}`NamiokaPhelps1975`).
:::

:::{prf:theorem} Stegall
:label: thm-stegall

The dual $X^*$ of a Banach space $X$ has the Radon–Nikodým property if and
only if every separable closed subspace of $X$ has a separable dual
(abstract of {cite}`Stegall1975`). The implication from the separability condition to
the RNP of $X^*$ is attributed to Uhl in (introduction,
Theorem A of {cite}`Stegall1975`); Stegall proves the converse
(introduction of {cite}`Stegall1975`).
:::

:::{prf:corollary}
:label: cor-asplund-rnp

For a real Banach space $E$ the following are equivalent:

1. $E$ is an Asplund space;
1. every separable closed subspace of $E$ has a separable dual;
1. $E^*$ has the Radon–Nikodým property.

The equivalence of (1) and (2) is proved by Phelps
(Theorem 2.34 of {cite}`Phelps1993`), and that of (2) and (3) is
{prf:ref}`thm-stegall`. Namioka and Phelps proved that (1)
implies (2) and (3) (Proposition 9 of {cite}`NamiokaPhelps1975`), and that for compact
Hausdorff spaces $K$, $C(K)$ is an Asplund space if and only if $C(K)^*$ has the
Radon–Nikodým property (Corollary 19 of {cite}`NamiokaPhelps1975`). Phelps also
proves the equivalence of (1) and (3), with the Radon–Nikodým property
defined by dentability (Definition 5.2 and Theorem 5.7 of {cite}`Phelps1993`), and
attributes the implication from (3) to (1) to Stegall
(Section 5, Remarks, p. 94 of {cite}`Phelps1993`).
:::

Namioka and Phelps asked whether every Banach space whose dual has the
Radon–Nikodým property is an Asplund space (p. 745 of {cite}`NamiokaPhelps1975`),
and recorded that P. D. Morris had proved this for WCG spaces
(p. 749 of {cite}`NamiokaPhelps1975`); {prf:ref}`cor-asplund-rnp` answers the
question in the affirmative. Hájek, Montesinos,
Vanderwerff and Zizler call a Banach space Asplund if every separable subspace
has a separable dual (Section 2.2, p. 53 of {cite}`HajekMontesinosVanderwerffZizler2008`);
by {prf:ref}`cor-asplund-rnp` this agrees with
{prf:ref}`def-asplund`. They also record, citing Deville, Godefroy and
Zizler, that a Banach space is Asplund if and only if condition (4) of
{prf:ref}`thm-namioka-phelps` holds
(Section 2.4, p. 63 of {cite}`HajekMontesinosVanderwerffZizler2008`), in agreement with
that theorem.
