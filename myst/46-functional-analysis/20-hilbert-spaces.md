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
$\langle f,g\rangle=\int f\bar g\,d\mu$.
The inner product is recovered from the norm by the polarization identities
$\langle x,y\rangle=\frac14\sum_{\varepsilon\in\{\pm1,\pm i\}}\varepsilon\|x+\varepsilon y\|^2$
(complex case) and $\langle x,y\rangle=\frac12(\|x+y\|^2-\|x\|^2-\|y\|^2)$
(real case), and the norm satisfies the
*parallelogram law*
$\|\frac{a+b}{2}\|^2+\|\frac{a-b}{2}\|^2=\frac12(\|a\|^2+\|b\|^2)$.
:::

:::{prf:theorem} Projection onto a closed convex set
:label: thm-closed-convex-projection

Let $K$ be a non-empty closed convex subset of a Hilbert space $H$. For every
$f\in H$ there is a unique $u\in K$ with $\|f-u\|=\operatorname{dist}(f,K)$,
and $u$ is characterized by $u\in K$ and
$\operatorname{Re}\langle f-u,v-u\rangle\leq0$ for all $v\in K$. The map
$P_K\colon f\mapsto u$ satisfies $\|P_Kf_1-P_Kf_2\|\leq\|f_1-f_2\|$. If $K=M$ is
a closed subspace, $u=P_Mf$ is characterized by $u\in M$ and $f-u\perp M$, and
$P_M$ is a linear operator, the *orthogonal projection* onto $M$.
:::

:::{prf:proof}
For existence, let $v_n\in K$ with $d_n=\|f-v_n\|\to d=\operatorname{dist}(f,K)$.
The parallelogram law applied to $f-v_n$ and $f-v_m$, together with
$(v_n+v_m)/2\in K$, gives
$\|(v_n-v_m)/2\|^2\leq\frac12(d_n^2+d_m^2)-d^2$, so $(v_n)$ is Cauchy and its
limit is a nearest point. Comparing $u$ with the points $(1-t)u+tw$, $w\in K$,
$t\to0$, gives the variational inequality, and adding the inequalities for two
nearest points shows uniqueness.
:::

:::{prf:definition} Orthonormal sets and bases
:label: def-orthonormal-basis

Vectors $x,y$ of an inner product space are *orthogonal*, $x\perp y$, if
$\langle x,y\rangle=0$, and $S^\perp=\{x:x\perp y\text{ for all }y\in S\}$. A
family $\{e_\alpha:\alpha\in A\}$ is *orthonormal* if
$\langle e_\alpha,e_\beta\rangle=\delta_{\alpha\beta}$, and an
*orthonormal basis* of a Hilbert space $H$ is an orthonormal family whose
closed linear span is $H$. A
sum $\sum_{\alpha\in A}x_\alpha$ converges *unconditionally* if the net of
finite partial sums, indexed by the finite subsets of $A$, converges.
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
   projection onto $M$, $\ker P=M^\perp$, and $H=M+M^\perp$.
1. (Parseval's identity) $\|y\|^2=\sum_\alpha|\langle y,e_\alpha\rangle|^2$
   for $y\in M$.Every Hilbert space has an orthonormal
basis, by Zorn's lemma; a separable
one has a countable orthonormal basis, obtained by the Gram–Schmidt process. If $(e_n)$ is an orthonormal basis, then
$u=\sum_n\langle u,e_n\rangle e_n$ for every $u\in H$, and every square
summable sequence of coefficients occurs.
:::

:::{prf:theorem} Riesz–Fréchet representation theorem
:label: thm-riesz-frechet

For every $f\in H^*$ there is a unique $y\in H$ with $f(x)=\langle x,y\rangle$
for all $x\in H$, and $\|y\|=\|f\|$. The map $f\mapsto y$ is a conjugate
linear isometry of $H^*$ onto $H$, and $H^*$ is a Hilbert space for the
transported inner product.
:::

:::{prf:proposition} Dimension
:label: prop-hilbert-dimension

All orthonormal bases of a Hilbert space $H$ have the same cardinality, the
*dimension* of $H$, and two Hilbert spaces are isometrically isomorphic,
that is, *unitarily equivalent*, if and only if they have the same
dimension. In particular every separable
infinite-dimensional Hilbert space is isometric to $\ell^2$. For Hilbert spaces $H$ and $K$, the
direct sum $H\oplus_2K$ is a Hilbert space in which $H$ and $K$ are orthogonal
complements.
:::

:::{prf:remark} Recognising Hilbert spaces
:label: rem-hilbert-characterisations

A norm that satisfies the parallelogram law comes from an inner product. A Banach space in which every closed subspace has a
closed complement ({prf:ref}`def-complemented-subspace`) is isomorphic
to a Hilbert space; so every Banach space not isomorphic
to a Hilbert space has uncomplemented closed subspaces.
:::

% history

Hilbert spaces come from the theory of integral equations, which Hilbert based in 1906 on
quadratic forms in infinitely many variables whose squares have a convergent sum
{cite:p}`Hilbert1906`. Schmidt studied the space $\ell^2$ of these sequences in 1908 with its
inner product and norm {cite:p}`Schmidt1908`. The orthogonalisation process is in a paper of
Schmidt of 1907 {cite:p}`Schmidt1907`, who regarded it as essentially the same as a procedure
published by Gram in 1883 {cite:p}`Gram1883`; a related algorithm of Laplace is of 1820, see the
survey by Leon, Björck, and Gander {cite:p}`LeonBjorckGander2013`. For $L^2$, Riesz proved in
1907 that every square summable sequence is the sequence of coefficients of a function with
respect to a given orthonormal system {cite:p}`Riesz1907Orthogonal`, and Fischer, independently
and at about the same time, that $L^2$ is complete {cite:p}`Fischer1907`. The representation of
continuous linear functionals on $L^2$ by functions in $L^2$ was stated by Riesz
{cite:p}`Riesz1907Geometry` and by Fréchet {cite:p}`Frechet1907` in two notes that appeared on
the same day of that year.

The abstract definition is due to von Neumann, who introduced it in work on the foundations of
quantum mechanics in 1927 {cite:p}`vonNeumann1927Quantum` and used it for the theory of
unbounded operators in 1929 {cite:p}`vonNeumann1929Operators`. In these papers a Hilbert space
is separable and infinite-dimensional, which is not assumed here. Löwig studied complete inner
product spaces of arbitrary dimension in 1934, proved the representation theorem for them, and
classified them by the cardinality of an orthonormal basis {cite:p}`Loewig1934`; Rellich, in the
same year, carried the spectral theory over to spaces that are not separable
{cite:p}`Rellich1934`. The representation theorem had usually been proved by means of a
countable orthonormal basis. Riesz deduced it in 1934 from the existence of a vector orthogonal
to a given subspace that is not dense, which was proved without separability by an argument that
Levi had used for Dirichlet's principle {cite:p}`Riesz1934, Levi1906`.

Fréchet proved in 1935 that a separable complete normed space can be identified with Hilbert
space if and only if this is so for its three-dimensional subspaces and the three-dimensional
Euclidean space {cite:p}`Frechet1935`. Jordan and von Neumann showed that two-dimensional
subspaces suffice, by means of the parallelogram law {cite:p}`JordanVonNeumann1935`. The first
statement of {prf:ref}`rem-hilbert-characterisations` is therefore attributed to Fréchet, von
Neumann, and Jordan (Comments on Chapter 5, item 1, Theorem 5.12 of {cite}`Brezis2011`). The
second is a theorem of Lindenstrauss and Tzafriri of 1971 (Theorem 1 of
{cite}`LindenstraussTzafriri1971`); there is an account in the book of Albiac and Kalton
(Theorem 12.4.4 of {cite}`AlbiacKalton2006`). The text follows the books of Davidson
{cite:p}`Davidson2025` and Brezis {cite:p}`Brezis2011`.
