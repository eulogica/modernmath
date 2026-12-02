(sec-hilbert-spaces)=
# Hilbert spaces

A Hilbert space is a Banach space whose norm comes from an inner product.
Closed convex sets have nearest points, closed subspaces have orthogonal
complements, every Hilbert space has an orthonormal basis, and every continuous
linear functional is an inner product with a fixed vector. Hilbert spaces are
classified up to isometry by the cardinality of an orthonormal basis; they are
the spaces on which the operators of the entries on C\*-algebras act, from
[](#sec-cstar-algebras) on.

:::{prf:definition} Inner products and Hilbert spaces
:label: def-hilbert-space

An *inner product* on a vector space $V$ over $\mathbb{F}$ is a map
$\langle\cdot,\cdot\rangle\colon V\times V\to\mathbb{F}$, linear in the first
variable, with $\langle y,x\rangle=\overline{\langle x,y\rangle}$ and
$\langle x,x\rangle>0$ for $x\neq0$; so it is conjugate linear in the second
variable. Then $\|x\|=\langle x,x\rangle^{1/2}$ is a norm, the
*Cauchy–Schwarz inequality* $|\langle x,y\rangle|\leq\|x\|\,\|y\|$ holds,
and a *Hilbert space* is an inner product space complete for this norm.
Examples are $\ell^2$, and $L^2(\mu)$ with
$\langle f,g\rangle=\int f\bar g\,d\mu$ (Example 2.1.5 of {cite}`Davidson2025`).
The inner product is recovered from the norm by the polarization identities
$\langle x,y\rangle=\frac14\sum_{\varepsilon\in\{\pm1,\pm i\}}\varepsilon\|x+\varepsilon y\|^2$
(complex case) and $\langle x,y\rangle=\frac12(\|x+y\|^2-\|x\|^2-\|y\|^2)$
(real case) (Section 2.3 of {cite}`Davidson2025`), and the norm satisfies the
*parallelogram law*
$\|\frac{a+b}{2}\|^2+\|\frac{a-b}{2}\|^2=\frac12(\|a\|^2+\|b\|^2)$
(Section 5.1 of {cite}`Brezis2011`).
:::

:::{prf:theorem} Projection onto a closed convex set
:label: thm-closed-convex-projection

Let $K$ be a non-empty closed convex subset of a Hilbert space $H$. For every
$f\in H$ there is a unique $u\in K$ with $\|f-u\|=\operatorname{dist}(f,K)$,
and $u$ is characterized by $u\in K$ and
$\operatorname{Re}\langle f-u,v-u\rangle\leq0$ for all $v\in K$. The map
$P_K\colon f\mapsto u$ satisfies $\|P_Kf_1-P_Kf_2\|\leq\|f_1-f_2\|$. If $K=M$ is
a closed subspace, $u=P_Mf$ is characterized by $u\in M$ and $f-u\perp M$, and
$P_M$ is a linear operator, the *orthogonal projection* onto $M$
(Theorem 5.2, Proposition 5.3, Corollary 5.4 and
Proposition 11.26 of {cite}`Brezis2011`).
:::

:::{prf:proof}
For existence, let $v_n\in K$ with $d_n=\|f-v_n\|\to d=\operatorname{dist}(f,K)$.
The parallelogram law applied to $f-v_n$ and $f-v_m$, together with
$(v_n+v_m)/2\in K$, gives
$\|(v_n-v_m)/2\|^2\leq\frac12(d_n^2+d_m^2)-d^2$, so $(v_n)$ is Cauchy and its
limit is a nearest point. Comparing $u$ with the points $(1-t)u+tw$, $w\in K$,
$t\to0$, gives the variational inequality, and adding the inequalities for two
nearest points shows uniqueness
(proof of Theorem 5.2 of {cite}`Brezis2011`).
:::

:::{prf:definition} Orthonormal sets and bases
:label: def-orthonormal-basis

Vectors $x,y$ of an inner product space are *orthogonal*, $x\perp y$, if
$\langle x,y\rangle=0$, and $S^\perp=\{x:x\perp y\text{ for all }y\in S\}$. A
family $\{e_\alpha:\alpha\in A\}$ is *orthonormal* if
$\langle e_\alpha,e_\beta\rangle=\delta_{\alpha\beta}$, and an
*orthonormal basis* of a Hilbert space $H$ is an orthonormal family whose
closed linear span is $H$ (Definitions 2.3.1 and 2.3.4 of {cite}`Davidson2025`). A
sum $\sum_{\alpha\in A}x_\alpha$ converges *unconditionally* if the net of
finite partial sums, indexed by the finite subsets of $A$, converges
(Definition 2.3.2 of {cite}`Davidson2025`).
:::

:::{prf:theorem}
:label: thm-orthonormal-sets

Let $\{e_\alpha:\alpha\in A\}$ be an orthonormal family in a Hilbert space $H$
and $M$ its closed linear span.

1. (Bessel's inequality) $\sum_\alpha|\langle x,e_\alpha\rangle|^2\leq\|x\|^2$
   for $x\in H$.
1. If $\sum_\alpha|a_\alpha|^2<\infty$, then $\sum_\alpha a_\alpha e_\alpha$
   converges unconditionally to a vector $x$ with
   $\|x\|^2=\sum_\alpha|a_\alpha|^2$ and $\langle x,e_\alpha\rangle=a_\alpha$.
1. $Px=\sum_\alpha\langle x,e_\alpha\rangle e_\alpha$ is the orthogonal
   projection onto $M$, $\ker P=M^\perp$ and $H=M+M^\perp$.
1. (Parseval's identity) $\|y\|^2=\sum_\alpha|\langle y,e_\alpha\rangle|^2$
   for $y\in M$.

(Theorem 2.3.3 of {cite}`Davidson2025`). Every Hilbert space has an orthonormal
basis, by Zorn's lemma (Proposition 2.3.5 of {cite}`Davidson2025`); a separable
one has a countable orthonormal basis, obtained by the Gram–Schmidt process
(Theorem 5.11 of {cite}`Brezis2011`). If $(e_n)$ is an orthonormal basis, then
$u=\sum_n\langle u,e_n\rangle e_n$ for every $u\in H$, and every square
summable sequence of coefficients occurs (Corollary 5.10 of {cite}`Brezis2011`).
:::

:::{prf:theorem} Riesz–Fréchet representation theorem
:label: thm-riesz-frechet

For every $f\in H^*$ there is a unique $y\in H$ with $f(x)=\langle x,y\rangle$
for all $x\in H$, and $\|y\|=\|f\|$. The map $f\mapsto y$ is a conjugate
linear isometry of $H^*$ onto $H$, and $H^*$ is a Hilbert space for the
transported inner product (Theorem 2.3.6 of {cite}`Davidson2025`; Theorem 5.5 and Proposition 11.27 of {cite}`Brezis2011`).
:::

:::{prf:proposition} Dimension
:label: prop-hilbert-dimension

All orthonormal bases of a Hilbert space $H$ have the same cardinality, the
*dimension* of $H$, and two Hilbert spaces are isometrically isomorphic,
that is, *unitarily equivalent*, if and only if they have the same
dimension (Definition 2.3.7, Propositions 2.3.8 and 2.3.9,
Definition 2.3.11 of {cite}`Davidson2025`). In particular every separable
infinite-dimensional Hilbert space is isometric to $\ell^2$
(Section 5.4, Remark 10 of {cite}`Brezis2011`). For Hilbert spaces $H$ and $K$, the
direct sum $H\oplus_2K$ is a Hilbert space in which $H$ and $K$ are orthogonal
complements (Remark 2.3.10 of {cite}`Davidson2025`).
:::

:::{prf:remark} Recognising Hilbert spaces
:label: rem-hilbert-characterisations

A norm that satisfies the parallelogram law comes from an inner product, a
theorem of Fréchet, von Neumann and Jordan as attributed in
(Comments on Chapter 5, item 1, Theorem 5.12 of {cite}`Brezis2011`). Lindenstrauss
and Tzafriri proved that a Banach space in which every closed subspace has a
closed complement ({prf:ref}`def-complemented-subspace`) is isomorphic
to a Hilbert space (Theorem 1 of {cite}`LindenstraussTzafriri1971`; Comments on Chapter 5, item 1, Theorem 5.15 of {cite}`Brezis2011`; Theorem 12.4.4 of {cite}`AlbiacKalton2006`); so every Banach space not isomorphic
to a Hilbert space has uncomplemented closed subspaces.
:::
