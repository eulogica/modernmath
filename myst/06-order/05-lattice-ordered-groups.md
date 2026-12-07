(sec-l-groups)=
# Lattice-ordered groups

In a lattice-ordered group the lattice operations and the group operation
determine each other closely: the lattice is distributive, every element is
the quotient of its positive and negative parts, and disjoint elements
commute. Holland's theorem, the analogue of Cayley's theorem, represents every
lattice-ordered group by order-preserving permutations of a chain; in
particular every lattice-ordered group is right-orderable.

Throughout, $G$ is a lattice-ordered group ({prf:ref}`def-po-group`),
and for $g\in G$ we write $g^+=g\vee1$, $g^-=g^{-1}\vee1$ and
$|g|=g\vee g^{-1}$ (Section 2.3 of {cite}`Glass1999`).

:::{prf:example}
:label: ex-l-groups

Every totally ordered group is lattice-ordered, with $g\vee h=\max(g,h)$. The
group of real sequences and the group $A(\Omega)$ of order-preserving
permutations of a totally ordered set, with the orders of
{prf:ref}`ex-po-groups`, are lattice-ordered
(Examples 1.3.13 and 1.3.19 of {cite}`Glass1999`).
:::

:::{prf:lemma}
:label: lem-l-group-powers

If $g^n\geq1$ for some $n>0$, then $g\geq1$
(Lemma 2.1.2 of {cite}`Glass1999`). Hence every lattice-ordered group is
torsion-free (Corollary 2.1.3 of {cite}`Glass1999`).
:::

:::{prf:proof}
By induction, $(g\wedge1)^n=g^n\wedge g^{n-1}\wedge\dots\wedge g\wedge1$. If
$g^n\geq1$, this equals $g^{n-1}\wedge\dots\wedge1=(g\wedge1)^{n-1}$, so
$g\wedge1=1$ and $g\geq1$ (Lemma 2.1.2 of {cite}`Glass1999`). If $g^n=1$, the same
applies to $g$ and to $g^{-1}$, so $g=1$.
:::

:::{prf:lemma}
:label: lem-disjoint-commute

If $g\wedge h=1$, then $g$ and $h$ commute and $g\vee h=gh$
(Lemma 2.3.4 of {cite}`Glass1999`).
:::

:::{prf:proof}
By {prf:ref}`lem-po-inverse`,
$gh=g(g\wedge h)^{-1}h=g(g^{-1}\vee h^{-1})h=h\vee g$, and similarly
$hg=g\vee h$ (Lemma 2.3.4 of {cite}`Glass1999`).
:::

:::{prf:lemma}
:label: lem-l-group-distributive

The lattice of a lattice-ordered group is distributive
(Lemma 2.3.5 of {cite}`Glass1999`). More generally, if the supremum of a family
$(g_i)_{i\in I}$ exists, then for every $f$ the supremum of $(fg_i)$ is
$f\bigvee_ig_i$, the supremum of $(f\wedge g_i)$ is $f\wedge\bigvee_ig_i$,
and the infimum of $(g_i^{-1})$ is $(\bigvee_ig_i)^{-1}$; and dually
(Lemma 2.3.6 of {cite}`Glass1999`).
:::

:::{prf:proposition} Positive and negative parts
:label: prop-positive-negative-parts

For all $f,g\in G$ and $n>0$ (Lemma 2.3.8 of {cite}`Glass1999`):

1. $|g|=g^+g^-\geq1$, and $|g|=1$ if and only if $g=1$
   (Corollary 2.3.9 of {cite}`Glass1999`);
1. $g^+\wedge g^-=1$ and $g=g^+(g^-)^{-1}$;
1. $(fg)^+\leq f^+g^+$;
1. $(g^+)^n=(g^n)^+$, $(g^-)^n=(g^n)^-$ and $|g|^n=|g^n|$;
1. $|f\vee g|\leq|f|\vee|g|\leq|f||g|$ and $|fg|\leq|f||g||f|$.
:::

:::{prf:lemma} Riesz decomposition
:label: lem-riesz

If $g_1,\dots,g_n\geq1$ and $1\leq f\leq g_1\cdots g_n$, then
$f=f_1\cdots f_n$ for some $f_j$ with $1\leq f_j\leq g_j$
(Lemma 2.3.10 of {cite}`Glass1999`), which Glass calls the Riesz interpolation
property.
Compare {prf:ref}`rem-unit-regular-k0`.
:::

:::{prf:lemma}
:label: lem-l-group-conjugate

In a lattice-ordered group, if $g^n=h^n$ for some $n>0$, then $g$ and $h$ are
conjugate (Lemma 2.1.7 of {cite}`Glass1999`). They need not be equal
(Section 2.1 of {cite}`Glass1999`), unlike in a bi-ordered group (compare
{prf:ref}`prop-bi-order-properties`).
:::

:::{prf:theorem} Holland's theorem
:label: thm-holland

Every lattice-ordered group $G$ is isomorphic, as a lattice-ordered group, to
a sublattice subgroup of $A(\Omega)$ for some totally ordered set $\Omega$ of
cardinality at most that of $G$ (Theorem 7.A of {cite}`Glass1999`). Glass
attributes the theorem to Holland (1963).
:::

:::{prf:corollary}
:label: cor-l-group-right-orderable

Every lattice-ordered group can be embedded, as a partially ordered group, in
a right-ordered group, and so it is right-orderable
(Corollary 7.1.7 of {cite}`Glass1999`). By Holland's theorem it suffices to embed
$A(\Omega)$: every well-order of $\Omega$ gives a right order of $A(\Omega)$,
in which two elements are compared at the first point where they differ, and
these right orders embed $A(\Omega)$, as a partially ordered group, in a
cardinal product of right-ordered groups, which embeds in a right-ordered
group (Example 1.3.20 and Section 7.1 of {cite}`Glass1999`). Not every
right-orderable group admits a lattice order (Section 2.4 of {cite}`Glass1999`).
:::
