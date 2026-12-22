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

A representation of a group $G$ on a vector space over a field $k$ is the
same thing as a module over the group algebra $kG$ ({prf:ref}`def-group-ring`);
this point of view, Lam recalls, was introduced by Emmy Noether in the 1920s
(p. 79 of {cite}`Lam2001`). Maschke's theorem says that the group ring of a finite
group is semisimple exactly when the coefficient ring is semisimple and the
group order is invertible in it; the Wedderburn–Artin theorem then describes it as a
product of matrix rings. For infinite groups the group ring is never
semisimple, and whether it is J-semisimple in characteristic zero is a
problem with a long history.

:::{prf:remark}
:label: rem-representations-modules

Let $k$ be a field and $G$ a group. An $n$-dimensional representation of $G$
over $k$ is a homomorphism $G\to GL_n(k)$; extending the action of $G$ on
$k^n$ linearly makes $k^n$ a left $kG$-module, and conversely every left
$kG$-module of dimension $n$ over $k$ arises in this way. Equivalent
representations correspond to isomorphic modules, and the irreducible
representations to the simple modules (p. 79 of {cite}`Lam2001`). The
*augmentation map* $\varepsilon\colon kG\to k$ is the ring homomorphism
that is the identity on $k$ and sends every element of $G$ to $1$
(p. 80 of {cite}`Lam2001`).
:::

:::{prf:lemma}
:label: lem-maschke-annihilator

Let $k$ be a ring, $G$ a group and $\sigma\in G$ an element of finite order
$p$. An element $r$ of $R=kG$ satisfies $r(1-\sigma)=0$ if and only if
$r\in R(1+\sigma+\dots+\sigma^{p-1})$ (Lemma 6.2 of {cite}`Lam2001`).
:::

:::{prf:proof}
If $r=\sum_\tau r_\tau\tau$ and $r=r\sigma$, then the elements
$\tau,\tau\sigma,\dots,\tau\sigma^{p-1}$ have the same coefficient in $r$, so
$r-r_\tau\tau(1+\sigma+\dots+\sigma^{p-1})$ again satisfies $r'(1-\sigma)=0$
and has fewer non-zero coefficients; induct on their number
(Lemma 6.2 of {cite}`Lam2001`).
:::

:::{prf:theorem} Maschke's theorem
:label: thm-maschke

Let $k$ be a ring and $G$ a finite group. The group ring $kG$ is semisimple
if and only if $k$ is semisimple and $|G|\cdot1$ is a unit of $k$
(Theorem 6.1 of {cite}`Lam2001`). In particular, the group algebra $kG$ of a
finite group over a field $k$ is semisimple if and only if the
characteristic of $k$ does not divide $|G|$. Lam attributes the theorem to
H. Maschke (1898), and its extension to fields whose characteristic does not
divide $|G|$ to Dickson (p. 79 of {cite}`Lam2001`).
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
$1=\varepsilon(\beta)p$, so $p$ is a unit of $k$ (Theorem 6.1 of {cite}`Lam2001`).
:::

:::{prf:proposition}
:label: prop-infinite-group-ring

If $k\neq0$ is a ring and $G$ is an infinite group, then $kG$ is not
semisimple (Proposition 6.3 of {cite}`Lam2001`).
:::

:::{prf:proof}
If $kG$ were semisimple, the kernel $\mathfrak{A}$ of the augmentation map
would be a direct summand: $kG=\mathfrak{A}\oplus\mathfrak{B}$ with
$\mathfrak{A}=kGe$ and $\mathfrak{B}=kGf$ for idempotents $e+f=1$, both
non-zero. Then $\mathfrak{A}f=0$, so $(\sigma-1)f=0$ and $f=\sigma f$ for all
$\sigma\in G$. A group element occurring in $f$ with a non-zero coefficient
then forces every element of $G$ to occur in $f$ with the same coefficient,
which is impossible for a finite sum (Proposition 6.3 of {cite}`Lam2001`).
:::

:::{prf:theorem}
:label: thm-group-algebra-structure

Let $G$ be a finite group and $k$ a field, let $M_1,\dots,M_r$ be a complete
set of pairwise non-isomorphic simple left $kG$-modules, and put
$D_i=\mathrm{End}({}_{kG}M_i)$ and $n_i=\dim_{D_i}M_i$. Then
(Theorem 8.1 of {cite}`Lam2001`)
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
the statement is {prf:ref}`thm-group-algebra-structure`
(Theorem 8.1 and p. 118 of {cite}`Lam2001`).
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
$8=1+1+1+1+2^2$ (pp. 120–121 of {cite}`Lam2001`).
:::

:::{prf:theorem} Rickart
:label: thm-rickart

For every group $G$, the complex group algebra $\mathbb{C}G$ and the real
group algebra $\mathbb{R}G$ are J-semisimple (Theorem 6.4 of {cite}`Lam2001`).
Lam attributes the theorem to C. Rickart (1950), whose proof used Banach
algebra methods (see also {prf:ref}`def-banach-algebra`), and reports that
Amitsur and Herstein independently extended it to all uncountable fields of
characteristic zero, and that Amitsur extended it to all fields of
characteristic zero that are not algebraic over $\mathbb{Q}$; at the time of
writing of his book (2001), Lam describes the remaining case of algebraic
extensions of $\mathbb{Q}$ as unsolved (pp. 81–82 of {cite}`Lam2001`). Passman,
for whom semisimple means J-semisimple, proves the complex case, attributes
it to Rickart (1950) and recounts the same history up to 1977
(Chapter 7, p. 268 and Theorem 1.1 of {cite}`Passman1977`).
:::

:::{prf:remark}
:label: rem-group-rings-orders

For torsion-free groups the zero divisors of group rings are the subject of
the zero divisor conjecture ({prf:ref}`conj-zero-divisor`), which holds
for left-orderable groups ({prf:ref}`thm-left-orderable-group-rings`); a
group with an element $\sigma\neq1$ of finite order $p$ always gives zero
divisors, $(1-\sigma)(1+\sigma+\dots+\sigma^{p-1})=0$.
:::
