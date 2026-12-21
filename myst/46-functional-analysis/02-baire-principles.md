(sec-baire-principles)=
# The uniform boundedness principle and the open mapping theorem

Completeness enters the theory of Banach spaces mostly through the Baire
category theorem ({prf:ref}`thm-baire-category`). It yields the uniform
boundedness principle and the open mapping theorem, with its consequences the
inverse mapping and closed graph theorems. These, together with the Hahn–Banach
theorem ([](#sec-hahn-banach)), are the three basic principles of the
theory. The second half of the section concerns complemented subspaces, which
are the closed subspaces that split off as direct summands.

:::{prf:theorem} Uniform boundedness principle
:label: thm-uniform-boundedness

Let $X$ be a Banach space, $Y$ a normed space and $\mathcal{A}\subseteq B(X,Y)$.
If $\sup_{T\in\mathcal{A}}\|Tx\|<\infty$ for every $x\in X$, then
$\sup_{T\in\mathcal{A}}\|T\|<\infty$ (Theorem 2.4.3 of {cite}`Davidson2025`; Theorem 2.2 of {cite}`Brezis2011`). If $\sup_{T\in\mathcal{A}}\|T\|=\infty$, the
set of $x\in X$ with $\sup_{T\in\mathcal{A}}\|Tx\|<\infty$ is meagre
(Corollary 2.4.4 of {cite}`Davidson2025`). Brezis names the theorem after Banach
and Steinhaus (Theorem 2.2 of {cite}`Brezis2011`).
:::

:::{prf:proof}
The sets $X_n=\{x\in X:\sup_{T\in\mathcal{A}}\|Tx\|\leq n\}$ are closed. Under
the hypothesis they cover $X$, so by {prf:ref}`thm-baire-category` one of them contains a ball
$B(x_0,r)$. If $\|x\|<r$, then $\|Tx\|\leq\|T(x_0+x)\|+\|Tx_0\|\leq2n$ for
every $T\in\mathcal{A}$, so $\|T\|\leq2n/r$. If $\mathcal{A}$ is not
bounded, the same argument shows that no $X_n$ has interior, and the set of
points with bounded orbit is the meagre set $\bigcup_nX_n$ (proofs of
Theorem 2.4.3 and Corollary 2.4.4 of {cite}`Davidson2025`).
:::

:::{prf:corollary} Banach–Steinhaus
:label: cor-banach-steinhaus

Let $X$ and $Y$ be Banach spaces and $T_n\in B(X,Y)$. If $Tx=\lim_nT_nx$
exists for every $x\in X$, then $\sup_n\|T_n\|<\infty$, $T\in B(X,Y)$ and
$\|T\|\leq\liminf_n\|T_n\|$ (Corollary 2.3 of {cite}`Brezis2011`; Corollary 2.4.5 of {cite}`Davidson2025`). The convergence $T_n\to T$ need not hold
in norm (Section 2.2, Remark 3 of {cite}`Brezis2011`).
:::

:::{prf:corollary} Weakly bounded sets are bounded
:label: cor-weakly-bounded

Let $X$ be a Banach space. A subset $A\subseteq X$ is bounded if and only if
$f(A)$ is bounded for every $f\in X^*$. A subset $B\subseteq X^*$ is bounded if
and only if $\{f(x):f\in B\}$ is bounded for every $x\in X$
(Corollaries 2.4 and 2.5 of {cite}`Brezis2011`; Proposition 2.6.20 of {cite}`Davidson2025`).
:::

:::{prf:proof}
For $B$ apply {prf:ref}`thm-uniform-boundedness` to $B\subseteq B(X,\mathbb{F})$.
For $A$ apply it to the image of $A$ under the canonical isometry of $X$ into
$B(X^*,\mathbb{F})=X^{**}$ ({prf:ref}`def-bidual`), using that $X^*$ is
complete (proof of Proposition 2.6.20 of {cite}`Davidson2025`).
:::

:::{prf:theorem} Open mapping theorem
:label: thm-open-mapping

Let $X$ and $Y$ be Banach spaces and $T\in B(X,Y)$ surjective. Then there is
$c>0$ such that $T(B_X(0,1))\supseteq B_Y(0,c)$; consequently $T$ maps open
sets to open sets (Theorem 2.6 and Remark 5 of {cite}`Brezis2011`; Theorem 2.4.6 of {cite}`Davidson2025`).
:::

:::{prf:proof}
Since $Y=\bigcup_n\overline{T(B_X(0,n))}$, {prf:ref}`thm-baire-category`
shows that $\overline{T(B_X(0,1))}$ has interior; as it is convex and
symmetric, it contains a ball $B_Y(0,r)$. Given $y$ with $\|y\|<r$ and
$\varepsilon>0$, choose recursively $x_k$ with $\|x_1\|<1$,
$\|x_k\|<2^{1-k}\varepsilon$ for $k\geq2$ and
$\|y-\sum_{k\leq n}Tx_k\|<2^{-n}\varepsilon r$; then $x=\sum_kx_k$ satisfies
$\|x\|<1+\varepsilon$ and $Tx=y$. Rescaling gives
$B_Y(0,r)\subseteq T(B_X(0,1))$ (proof of Theorem 2.4.6 of {cite}`Davidson2025`).
:::

For separable spaces the open mapping theorem is also a case of the open
mapping theorem for Polish groups ({prf:ref}`cor-open-mapping`), since the
additive group of a separable Banach space is a Polish group
({prf:ref}`ex-polish-groups`).

:::{prf:corollary} Inverse mapping theorem
:label: cor-inverse-mapping

Let $X$ and $Y$ be Banach spaces and $T\in B(X,Y)$.

1. If $T$ is bijective, then $T^{-1}$ is bounded, so $T$ is an isomorphism.
1. If $T$ is surjective, then $T$ induces an isomorphism $X/\ker T\cong Y$.
1. If a vector space is complete for two norms
   $\|\cdot\|_1$ and $\|\cdot\|_2$ with $\|x\|_2\leq C\|x\|_1$ for some $C$, the
   two norms are equivalent.

(Theorem 2.4.7 and Corollaries 2.4.8 and 2.4.9 of {cite}`Davidson2025`; Corollaries 2.7 and 2.8 of {cite}`Brezis2011`). Davidson calls (1) the Banach
isomorphism theorem (Theorem 2.4.7 of {cite}`Davidson2025`).
:::

:::{prf:theorem} Closed graph theorem
:label: thm-closed-graph

Let $X$ and $Y$ be Banach spaces and $T\colon X\to Y$ linear. If the graph
$\{(x,Tx):x\in X\}$ is closed in $X\times Y$, then $T$ is bounded
(Definition 2.4.10 and Theorem 2.4.11 of {cite}`Davidson2025`; Theorem 2.9 of {cite}`Brezis2011`). Equivalently, $T$ is bounded as soon as
$x_n\to0$ and $Tx_n\to y$ imply $y=0$ (Corollary 2.4.12 of {cite}`Davidson2025`).
:::

:::{prf:proof}
The graph $G$ is a Banach space, and the projection $G\to X$ is a bounded
bijection, so its inverse is bounded by {prf:ref}`cor-inverse-mapping`;
composing with the projection $G\to Y$ gives $T$ (proof of
Theorem 2.4.11 of {cite}`Davidson2025`).
:::

:::{prf:definition} Complemented subspace
:label: def-complemented-subspace

A closed subspace $Y$ of a Banach space $X$ is *complemented* if there is a
closed subspace $Z$ of $X$, a *complement* of $Y$, with $Y\cap Z=\{0\}$
and $Y+Z=X$ (Definition 2.7.1 of {cite}`Davidson2025`; Section 2.4, Definition of {cite}`Brezis2011`).
:::

:::{prf:proposition}
:label: prop-complemented-projections

A closed subspace $Y$ of a Banach space $X$ is complemented if and only if it is
the range of a bounded idempotent operator $P$ on $X$. In that case $\ker P$ is
a complement of $Y$, the map $Y\oplus\ker P\to X$, $(y,z)\mapsto y+z$, is an
isomorphism, and $\ker P\cong X/Y$ (Definition 2.7.1 and the discussion
following it of {cite}`Davidson2025`; Theorem 2.10 and Section 2.4,
Definition of {cite}`Brezis2011`).
:::

:::{prf:proof}
If $Z$ is a complement, the map $(y,z)\mapsto y+z$ from the direct sum
$Y\oplus_1Z$ onto $X$ is a bounded bijection, hence an isomorphism by
{prf:ref}`cor-inverse-mapping`, and conjugating the projection
$(y,z)\mapsto(y,0)$ by it gives a bounded idempotent with range $Y$ and kernel
$Z$. Conversely, if $P$ is a bounded idempotent with range $Y$, then $\ker
P=\operatorname{ran}(I-P)$ is closed, $x=Px+(I-P)x$, and $Y\cap\ker P=\{0\}$
(discussion following Definition 2.7.1 of {cite}`Davidson2025`).
:::

:::{prf:proposition} Finite-dimensional and finite-codimensional subspaces
:label: prop-finite-complemented

Let $X$ be a Banach space and $V$ a closed subspace of $X$. If $V$ is
finite-dimensional, or if $X/V$ is finite-dimensional, then $V$ is complemented
(Lemma 5.2.1 of {cite}`Davidson2025`; Section 2.4, Examples 1 and 2 of {cite}`Brezis2011`).
:::

:::{prf:proof}
Let $v_1,\dots,v_n$ be a basis of $V$ and $\varphi_1,\dots,\varphi_n$ the coordinate
functionals on $V$, with $\varphi_i(v_j)=1$ for $i=j$ and $0$ otherwise. They are
continuous, since by {prf:ref}`thm-finite-dimensional-norms` the norm of $V$ is
equivalent to the norm $\sum_i|a_i|$ of the coefficients, and by
{prf:ref}`thm-hahn-banach` they extend to $\tilde\varphi_i\in X^*$. Then
$Px=\sum_i\tilde\varphi_i(x)v_i$ is a bounded idempotent with range $V$, so $V$ is
complemented by {prf:ref}`prop-complemented-projections`. If instead $X/V$ has
finite dimension $n$, choose $x_1,\dots,x_n\in X$ whose classes form a basis of $X/V$,
and let $W$ be their span. Every $x\in X$ satisfies $x+V=\sum_ia_i(x_i+V)$ for some
scalars $a_i$, so $x-\sum_ia_ix_i\in V$ and $X=V+W$; and if $\sum_ia_ix_i\in V$, then
$\sum_ia_i(x_i+V)=0$, so all $a_i=0$ and $V\cap W=\{0\}$. The subspace $W$ is
finite-dimensional, hence closed ({prf:ref}`thm-finite-dimensional-norms`), so it is
a complement of $V$ (proof of Lemma 5.2.1 of {cite}`Davidson2025`).
:::

:::{prf:example}
:label: ex-complemented-subspaces

1. Finite-dimensional subspaces and closed subspaces of finite codimension of
   a Banach space are complemented ({prf:ref}`prop-finite-complemented`)
   (Section 2.4, Examples 1 and 2 of {cite}`Brezis2011`).
1. Every closed subspace of a Hilbert space is complemented, by its
   orthogonal complement ({prf:ref}`thm-closed-convex-projection`)
   (Section 2.4, Example 3 of {cite}`Brezis2011`).
1. For every Banach space $X$, the image of $X^*$ in $X^{***}$ under the
   canonical embedding is complemented
   (Example 2.7.2 of {cite}`Davidson2025`).
1. $c_0$ is not complemented in $\ell^\infty$
   (see also {prf:ref}`thm-phillips-sobczyk`).

By a theorem of Lindenstrauss and Tzafriri, a Banach space in which every
closed subspace is complemented is isomorphic to a Hilbert space
(Theorem 1 of {cite}`LindenstraussTzafriri1971`); so every Banach space not
isomorphic to a Hilbert space has a closed subspace that is not complemented
(Section 2.4, Remark 8 of {cite}`Brezis2011`); compare
{prf:ref}`rem-hilbert-characterisations`.
:::
