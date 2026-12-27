---
description: "Group algebras and representations as modules, Maschke's theorem on semisimplicity of finite group algebras, and group rings of infinite groups."
---

(sec-maschke)=
# Group rings and Maschke's theorem

A group ring $RG$ combines a ring $R$ with identity and a group $G$. Its
elements are finite formal sums of group elements with coefficients in $R$,
and multiplication extends the group operation distributively
({prf:ref}`def-group-ring`). When $R$ is a field, the ring is also called a group
algebra. For ordered groups, see [](#sec-group-rings).

A representation of a group $G$ on a vector space over a field $k$ is the same thing as a module
over the group algebra $kG$ ({prf:ref}`def-group-ring`). Maschke's theorem says that the group
ring of a finite group is semisimple exactly when the coefficient ring is semisimple and the
group order is invertible in it; the Wedderburn–Artin theorem then describes it as a product of
matrix rings. For infinite groups the group ring is never semisimple, but over the real and the
complex numbers it is J-semisimple.

:::{prf:remark}
:label: rem-representations-modules

Let $k$ be a field and $G$ a group. An $n$-dimensional representation of $G$
over $k$ is a homomorphism $G\to GL_n(k)$; extending the action of $G$ on
$k^n$ linearly makes $k^n$ a left $kG$-module, and conversely every left
$kG$-module of dimension $n$ over $k$ arises in this way. Equivalent
representations correspond to isomorphic modules, and the irreducible
representations to the simple modules. The
*augmentation map* $\varepsilon\colon kG\to k$ is the ring homomorphism
that is the identity on $k$ and sends every element of $G$ to $1$.
:::

:::{prf:lemma}
:label: lem-maschke-annihilator

Let $k$ be a ring, $G$ a group, and $\sigma\in G$ an element of finite order
$p$. An element $r$ of $R=kG$ satisfies $r(1-\sigma)=0$ if and only if
$r\in R(1+\sigma+\dots+\sigma^{p-1})$.
:::

:::{prf:proof}
If $r=\sum_\tau r_\tau\tau$ and $r=r\sigma$, then the elements
$\tau,\tau\sigma,\dots,\tau\sigma^{p-1}$ have the same coefficient in $r$, so
$r-r_\tau\tau(1+\sigma+\dots+\sigma^{p-1})$ again satisfies $r'(1-\sigma)=0$
and has fewer non-zero coefficients; induct on their number.
:::

:::{prf:theorem} Maschke's theorem
:label: thm-maschke

Let $k$ be a ring and $G$ a finite group. The group ring $kG$ is semisimple
if and only if $k$ is semisimple and $|G|\cdot1$ is a unit of $k$. In particular, the group algebra $kG$ of a
finite group over a field $k$ is semisimple if and only if the
characteristic of $k$ does not divide $|G|$.
:::

:::{prf:proof}
Suppose $k$ semisimple and $|G|$ invertible in $k$, and let $W$ be a
submodule of a left $kG$-module $V$. Since $W$ is a $k$-direct summand of $V$,
there is a $k$-linear $f\colon V\to W$ that is the identity on $W$. The
average
$$
g(v)=|G|^{-1}\sum_{\sigma\in G}\sigma^{-1}f(\sigma v)
$$
is again the identity on $W$ and satisfies $g(\tau v)=\tau g(v)$ for
$\tau\in G$, so it is $kG$-linear and $V=W\oplus\ker g$. Conversely, if $kG$
is semisimple, so is its quotient $k$ by the augmentation map, since modules
over a quotient ring are modules over the ring with the same submodules. If a
prime $p$
divides $|G|$, take $\sigma\in G$ of order $p$; as $kG$ is von Neumann regular
({prf:ref}`prop-semisimple-regular`),
$(1-\sigma)\alpha(1-\sigma)=1-\sigma$ for some $\alpha$, so
$(1-(1-\sigma)\alpha)(1-\sigma)=0$ and, by
{prf:ref}`lem-maschke-annihilator`,
$1-(1-\sigma)\alpha=\beta(1+\sigma+\dots+\sigma^{p-1})$ for some $\beta$. Applying the augmentation map gives
$1=\varepsilon(\beta)p$, so $p$ is a unit of $k$.
:::

:::{prf:proposition}
:label: prop-infinite-group-ring

If $k\neq0$ is a ring and $G$ is an infinite group, then $kG$ is not
semisimple.
:::

:::{prf:proof}
If $kG$ were semisimple, the kernel $\mathfrak{A}$ of the augmentation map
would be a direct summand: $kG=\mathfrak{A}\oplus\mathfrak{B}$ with
$\mathfrak{A}=kGe$ and $\mathfrak{B}=kGf$ for idempotents $e+f=1$, both
non-zero. Then $\mathfrak{A}f=0$, so $(\sigma-1)f=0$ and $f=\sigma f$ for all
$\sigma\in G$. A group element occurring in $f$ with a non-zero coefficient
then forces every element of $G$ to occur in $f$ with the same coefficient,
which is impossible for a finite sum.
:::

:::{prf:theorem}
:label: thm-group-algebra-structure

Let $G$ be a finite group and $k$ a field, let $M_1,\dots,M_r$ be a complete
set of pairwise non-isomorphic simple left $kG$-modules, and put
$D_i=\mathrm{End}({}_{kG}M_i)$ and $n_i=\dim_{D_i}M_i$. Then
$$
kG/\mathrm{rad}\,kG\cong M_{n_1}(D_1)\times\dots\times M_{n_r}(D_r)
$$
and
$$
|G|=\dim_k\mathrm{rad}\,kG+\sum_{i=1}^rn_i^2\dim_kD_i .
$$
:::

:::{prf:corollary}
:label: cor-group-algebra-closed

If $G$ is a finite group and $k$ is an algebraically closed field whose
characteristic does not divide $|G|$, then $kG\cong M_{n_1}(k)\times\dots
\times M_{n_r}(k)$, where $n_1,\dots,n_r$ are the dimensions of the
irreducible representations of $G$ over $k$, and $|G|=n_1^2+\dots+n_r^2$.
:::

:::{prf:proof}
By Maschke's theorem $\mathrm{rad}\,kG=0$
({prf:ref}`thm-semisimple-j-semisimple`), and each $D_i$ is a
finite-dimensional division algebra over $k$, hence equal to $k$ as in the
proof of {prf:ref}`cor-wedderburn-algebras`; then $n_i=\dim_kM_i$, and
the statement is {prf:ref}`thm-group-algebra-structure`.
:::

:::{prf:example}
:label: ex-quaternion-group-algebra

Let $G=\{\pm1,\pm i,\pm j,\pm k\}$ be the quaternion group of order $8$. Over
$\mathbb{Q}$, its four one-dimensional representations through
$G/\{\pm1\}$ and its action on the rational quaternions $D$ by left
multiplication give
$\mathbb{Q}G\cong\mathbb{Q}\times\mathbb{Q}\times\mathbb{Q}\times\mathbb{Q}
\times D$, and in the same way $\mathbb{R}G\cong\mathbb{R}^4\times\mathbb{H}$
with the real quaternions $\mathbb{H}$. Over $K=\mathbb{Q}(\sqrt{-1})$ the
last factor becomes $M_2(K)$, so $KG\cong K^4\times M_2(K)$ and
$8=1+1+1+1+2^2$.
:::

:::{prf:theorem} Rickart's theorem
:label: thm-rickart

For every group $G$, the complex group algebra $\mathbb{C}G$ and the real
group algebra $\mathbb{R}G$ are J-semisimple. More generally, $kG$ is J-semisimple for
every field $k$ of characteristic zero that is not algebraic over $\mathbb{Q}$.
:::

:::{prf:remark}
:label: rem-group-rings-orders

For torsion-free groups the zero divisors of group rings are the subject of
the zero divisor conjecture ({prf:ref}`conj-zero-divisor`), which holds
for left-orderable groups ({prf:ref}`thm-left-orderable-group-rings`); a
group with an element $\sigma\neq1$ of finite order $p$ always gives zero
divisors, $(1-\sigma)(1+\sigma+\dots+\sigma^{p-1})=0$.
:::

% history

Maschke's theorem arose in the study of finite groups of linear substitutions. In 1898 Maschke
investigated the arithmetical nature of the coefficients of such substitutions
{cite:p}`Maschke1898`, and in 1899 proved that a finite group in which some coefficient outside
the diagonal is always zero can be transformed so that the variables fall into systems which are
only substituted among themselves {cite:p}`Maschke1899`. In present terms, every submodule has a
complement. Lam dates the theorem to 1898, and credits Dickson with the remark that it remains
valid over fields whose characteristic does not divide the order of the group (p. 79 of
{cite}`Lam2001`); Dickson had carried Frobenius's theory of the group determinant over to
arbitrary fields in 1902 {cite:p}`Dickson1902`.

That representations of groups are modules over the group ring is a point of view which Noether
introduced in the 1920s (p. 79 of {cite}`Lam2001`). Noether's paper of 1929 derives the theory
of representations from the structure of rings, and with it many results of Frobenius and Schur
{cite:p}`Noether1929`; {prf:ref}`thm-group-algebra-structure` is of this kind.

For infinite groups semisimplicity had to be replaced by J-semisimplicity, which was available
after Jacobson's work of 1945. {prf:ref}`thm-rickart` was proved by Rickart in 1950 for the
complex group algebra, which is dense in the Banach algebra of the summable functions on the
group (see also {prf:ref}`def-banach-algebra`) {cite:p}`Rickart1950`. Passman tells what
followed (Chapter 7, p. 268 of {cite}`Passman1977`). The question whether $kG$ is J-semisimple
for every field of characteristic zero stood on a list of problems of Kaplansky in 1957. Within
two years Amitsur and Herstein answered it independently for uncountable fields, and then
Amitsur for all fields that are not algebraic over $\mathbb{Q}$ {cite:p}`Amitsur1959`. For
algebraic extensions of $\mathbb{Q}$ the problem was still open when Lam wrote in 2001 (pp.
81–82 of {cite}`Lam2001`).

The text follows Sections 6 and 8 of Lam's book {cite:p}`Lam2001`. In Passman's book
{cite:p}`Passman1977` a semisimple ring is what is called a J-semisimple ring here.
