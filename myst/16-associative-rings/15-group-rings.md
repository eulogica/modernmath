---
description: "Group rings of ordered groups: the definition of a group ring, zero divisors, units, the zero divisor conjecture and the Mal'cev–Neumann construction."
---

(sec-group-rings)=
# Orders and group rings

Orders control the arithmetic of group rings. For a left-orderable group, the
least and the greatest terms of a product survive every cancellation, so the
group ring over a domain has no zero divisors and only trivial units, which
settles the zero divisor conjecture for these groups. For a bi-ordered group,
formal power series with well-ordered supports form a division ring
containing the group ring, the construction of Mal'cev and Neumann.

:::{prf:definition} Group ring
:label: def-group-ring

Let $R$ be a ring with identity and $G$ a group. The *group ring* $RG$ is
the free left $R$-module with basis $G$, with the multiplication
$\bigl(\sum_ir_ig_i\bigr)\bigl(\sum_js_jh_j\bigr)=\sum_{i,j}r_is_j\,g_ih_j$. A
*trivial unit* of $RG$ is an element $rg$ with $r$ a unit of $R$ and
$g\in G$ (Section 1.8 of {cite}`ClayRolfsen2016`).
For group rings over fields see also {prf:ref}`thm-maschke` and {prf:ref}`prop-infinite-group-ring`, and for real and complex group algebras see also {prf:ref}`thm-rickart`.
:::

:::{prf:example}
:label: ex-group-ring-zero-divisors

In $\mathbb{Z}G$ for $G=\langle x\mid x^5=1\rangle$, the elements
$\alpha=1+x+x^2+x^3+x^4$ and $\beta=1-x$ satisfy $\alpha\beta=0$, and
$\gamma=1-x^2-x^3$ and $\delta=1-x-x^4$ satisfy $\gamma\delta=1$; so group
rings of groups with torsion can have zero divisors and non-trivial units
(Example 1.56 and Problem 1.57 of {cite}`ClayRolfsen2016`).
:::

:::{prf:conjecture} Zero divisor conjecture
:label: conj-zero-divisor

If $R$ is a ring without zero divisors and $G$ is a torsion-free group, then
$RG$ has no zero divisors (Conjecture 1.55 of {cite}`ClayRolfsen2016`). Clay and
Rolfsen note that the conjecture dates back at least to the 1940s, is often
attributed to Kaplansky, and is open even for $R=\mathbb{Z}$
(Section 1.8 of {cite}`ClayRolfsen2016`).
:::

:::{prf:theorem}
:label: thm-left-orderable-group-rings

If $R$ is a ring without zero divisors and $G$ is a left-orderable group,
then $RG$ has no zero divisors and no non-trivial units
(Theorem 1.58 of {cite}`ClayRolfsen2016`). In particular the zero divisor
conjecture holds for left-orderable groups.
:::

:::{prf:proof}
Write a product as $\bigl(\sum_ir_ig_i\bigr)\bigl(\sum_js_jh_j\bigr)$ with
non-zero coefficients, distinct $g_i$ and $h_1<\dots<h_n$. A minimal product
$g_ih_j$ must have $j=1$, since $g_ih_1<g_ih_j$ for $j>1$, and the $g_ih_1$
are distinct; so exactly one product $g_ih_j$ is minimal, and similarly
exactly one is maximal. Their coefficients $r_is_j\neq0$ survive cancellation,
so the product is not $0$, and it is not $1$ unless both factors are
monomials (Theorem 1.58 of {cite}`ClayRolfsen2016`).
:::

:::{prf:theorem} Hahn–Neumann power series
:label: thm-malcev-neumann

Let $G$ be an ordered group and $F$ a division ring. The formal sums
$\sum_{g\in G}\lambda_gg$ with $\lambda_g\in F$ whose support
$\{g : \lambda_g\neq0\}$ is well-ordered form a division ring $F[[G]]$ under
termwise addition and the multiplication extending that of $FG$
(Chapter VIII, Theorem 10 of {cite}`Fuchs1963`). Fuchs attributes the theorem to
Hahn and B. H. Neumann, and works more generally with multiplications twisted
by automorphisms of $F$ (Chapter VIII, Section 5 of {cite}`Fuchs1963`).
:::

:::{prf:corollary} Mal'cev–Neumann
:label: cor-malcev-neumann

The group ring of an ordered group over a division ring embeds in a division
ring (Chapter VIII, Corollary 13 of {cite}`Fuchs1963`). Fuchs attributes this to
Mal'cev and to B. H. Neumann.
Compare {prf:ref}`cor-ore-domain`.
:::
