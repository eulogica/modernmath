(sec-l-groups)=
# Lattice-ordered groups

In a lattice-ordered group the lattice operations and the group operation
determine each other closely: the lattice is distributive, every element is
the quotient of its positive and negative parts, and disjoint elements
commute. Holland's theorem, the analogue of Cayley's theorem, represents every
lattice-ordered group by order-preserving permutations of a chain; in
particular every lattice-ordered group is right-orderable.

Throughout, $G$ is a lattice-ordered group ({prf:ref}`def-po-group`),
and for $g\in G$ we write $g^+=g\vee1$, $g^-=g^{-1}\vee1$, and
$|g|=g\vee g^{-1}$.

:::{prf:example}
:label: ex-l-groups

Every totally ordered group is lattice-ordered, with $g\vee h=\max(g,h)$. The
group of real sequences and the group $A(\Omega)$ of order-preserving
permutations of a totally ordered set, with the orders of
{prf:ref}`ex-po-groups`, are lattice-ordered.
:::

:::{prf:lemma}
:label: lem-l-group-powers

If $g^n\geq1$ for some $n>0$, then $g\geq1$. Hence every lattice-ordered group is
torsion-free.
:::

:::{prf:proof}
By induction, $(g\wedge1)^n=g^n\wedge g^{n-1}\wedge\dots\wedge g\wedge1$. If
$g^n\geq1$, this equals $g^{n-1}\wedge\dots\wedge1=(g\wedge1)^{n-1}$, so
$g\wedge1=1$ and $g\geq1$. If $g^n=1$, the same
applies to $g$ and to $g^{-1}$, so $g=1$.
:::

:::{prf:lemma}
:label: lem-disjoint-commute

If $g\wedge h=1$, then $g$ and $h$ commute and $g\vee h=gh$.
:::

:::{prf:proof}
By {prf:ref}`lem-po-inverse`,
$gh=g(g\wedge h)^{-1}h=g(g^{-1}\vee h^{-1})h=h\vee g$, and similarly
$hg=g\vee h$.
:::

:::{prf:lemma}
:label: lem-l-group-distributive

The lattice of a lattice-ordered group is distributive. More generally, if the supremum of a family
$(g_i)_{i\in I}$ exists, then for every $f$ the supremum of $(fg_i)$ is
$f\bigvee_ig_i$, the supremum of $(f\wedge g_i)$ is $f\wedge\bigvee_ig_i$,
and the infimum of $(g_i^{-1})$ is $(\bigvee_ig_i)^{-1}$; and dually.
:::

:::{prf:proposition} Positive and negative parts
:label: prop-positive-negative-parts

For all $f,g\in G$ and $n>0$:

1. $|g|=g^+g^-\geq1$, and $|g|=1$ if and only if $g=1$;
1. $g^+\wedge g^-=1$ and $g=g^+(g^-)^{-1}$;
1. $(fg)^+\leq f^+g^+$;
1. $(g^+)^n=(g^n)^+$, $(g^-)^n=(g^n)^-$, and $|g|^n=|g^n|$;
1. $|f\vee g|\leq|f|\vee|g|\leq|f||g|$ and $|fg|\leq|f||g||f|$.
:::

:::{prf:lemma} Riesz decomposition
:label: lem-riesz

If $g_1,\dots,g_n\geq1$ and $1\leq f\leq g_1\cdots g_n$, then
$f=f_1\cdots f_n$ for some $f_j$ with $1\leq f_j\leq g_j$.
Compare {prf:ref}`rem-unit-regular-k0`.
:::

:::{prf:lemma}
:label: lem-l-group-conjugate

In a lattice-ordered group, if $g^n=h^n$ for some $n>0$, then $g$ and $h$ are
conjugate. They need not be equal, unlike in a bi-ordered group (compare
{prf:ref}`prop-bi-order-properties`).
:::

:::{prf:theorem} Holland's theorem
:label: thm-holland

Every lattice-ordered group $G$ is isomorphic, as a lattice-ordered group, to
a sublattice subgroup of $A(\Omega)$ for some totally ordered set $\Omega$ of
cardinality at most that of $G$.
:::

:::{prf:corollary}
:label: cor-l-group-right-orderable

Every lattice-ordered group can be embedded, as a partially ordered group, in
a right-ordered group, and so it is right-orderable. By Holland's theorem it suffices to embed
$A(\Omega)$: every well-order of $\Omega$ gives a right order of $A(\Omega)$,
in which two elements are compared at the first point where they differ, and
these right orders embed $A(\Omega)$, as a partially ordered group, in a
cardinal product of right-ordered groups, which embeds in a right-ordered
group. Not every
right-orderable group admits a lattice order.
:::

% history

Dedekind met abelian lattice-ordered groups in 1897, in a study of how numbers are decomposed by
forming greatest common divisors, and carried the results over to the elements of an arbitrary
abelian group in which, beside the multiplication, there is a second operation with the
properties of the greatest common divisor {cite:p}`Dedekind1897`. The next examples came from
functional analysis. In a lecture of 1928 Riesz ordered the bounded linear functionals on a
space of continuous functions, and decomposed them by means of least upper bounds and of
functionals that are disjoint, in the sense that their minimum is zero {cite:p}`Riesz1930`. The
property of {prf:ref}`lem-riesz` bears the name of Riesz, who took up the subject again in 1940
{cite:p}`Riesz1940`. Fuchs attributes it, in the more general form that two factorisations of an
element have a common refinement, to Riesz, Birkhoff, and Lorenzen (Chapter V, Theorem 1 of
{cite}`Fuchs1963`; {cite}`Lorenzen1949`).

The general theory of lattice-ordered groups, without commutativity, is the work of Birkhoff
{cite:p}`Birkhoff1942`, to whose paper of 1942 Fuchs attributes it (Chapter V of
{cite}`Fuchs1963`). The positive and negative parts of an element, which Riesz had used in a
special case, are defined there in general, and the abbreviation $\ell$-group is Birkhoff's too.
Holland proved {prf:ref}`thm-holland` in 1963, in a paper on the groups $A(\Omega)$
{cite:p}`Holland1963`.

The text follows Sections 2.1, 2.3, and 7.1 of the book of Glass {cite:p}`Glass1999`, where the
elements $g^+$, $g^-$, and $|g|$ are defined as here (Section 2.3 of {cite}`Glass1999`). Fuchs
writes $g^-$ for $g\wedge1$, which is the inverse of the element denoted by $g^-$ here (Chapter
V, Section 4 of {cite}`Fuchs1963`). Glass calls the property of {prf:ref}`lem-riesz` the Riesz
interpolation property (Lemma 2.3.10 of {cite}`Glass1999`), and calls {prf:ref}`thm-holland` the
Cayley–Holland theorem.
