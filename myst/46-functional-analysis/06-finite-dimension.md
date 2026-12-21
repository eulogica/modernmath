(sec-finite-dimension)=
# Finite-dimensional spaces and Riesz's lemma

On a finite-dimensional space all norms are equivalent, so finite-dimensional
subspaces of normed spaces are complete and closed. Riesz's lemma produces,
for every proper closed subspace, unit vectors almost at distance one from it;
it shows that the closed unit ball of a normed space is compact only when the
space is finite-dimensional.

:::{prf:theorem}
:label: thm-finite-dimensional-norms

Any two norms on a finite-dimensional vector space are equivalent, and a
finite-dimensional normed space is complete for every norm. Consequently every
finite-dimensional subspace of a normed space is closed
(Proposition 2.2.16 of {cite}`Davidson2025`).
:::

:::{prf:proof}
If $X=\{0\}$, the assertions are immediate. Otherwise fix a basis
$x_1,\dots,x_n$ of $X$, with $n\geq1$, and let
$T(a_1,\dots,a_n)=\sum_ia_ix_i$, from $\mathbb{F}^n$ with the Euclidean norm
onto $X$. The Cauchy–Schwarz inequality gives $\|Tu\|\leq C\|u\|_2$. The
function $u\mapsto\|Tu\|$ is continuous and does not vanish on the compact
Euclidean unit sphere, so it has a positive minimum $r$ there, and
$\|T^{-1}\|\leq1/r$. Hence every norm on $X$ is equivalent to the Euclidean
norm transported by $T$, and $X$ is complete
(proof of Proposition 2.2.16 of {cite}`Davidson2025`).
:::

:::{prf:lemma} Riesz's lemma
:label: lem-riesz-lemma

Let $M$ be a closed subspace of a normed space $E$ with $M\neq E$. For every
$\varepsilon>0$ there is $u\in E$ with $\|u\|=1$ and
$\operatorname{dist}(u,M)\geq1-\varepsilon$ (Lemma 6.1 of {cite}`Brezis2011`).
If $M$ is finite-dimensional one may take $\varepsilon=0$, but not in general
(Section 6.2, Remark 3 of {cite}`Brezis2011`).
:::

:::{prf:proof}
We may assume $\varepsilon<1$. Pick $v\notin M$. Since $M$ is closed,
$d=\operatorname{dist}(v,M)>0$; choose
$m_0\in M$ with $d\leq\|v-m_0\|\leq d/(1-\varepsilon)$ and put
$u=(v-m_0)/\|v-m_0\|$. For $m\in M$, the vector
$m_0+\|v-m_0\|m$ lies in $M$, so
$\|u-m\|\geq d/\|v-m_0\|\geq1-\varepsilon$
(proof of Lemma 6.1 of {cite}`Brezis2011`).
:::

:::{prf:theorem} Riesz
:label: thm-riesz-compact-ball

The closed unit ball of a normed space $E$ is compact if and only if $E$ is
finite-dimensional (Theorem 6.5 of {cite}`Brezis2011`; Proposition 2.2.17 of {cite}`Davidson2025`).
:::

:::{prf:proof}
If $E$ is finite-dimensional, its norm is equivalent to a Euclidean norm by
{prf:ref}`thm-finite-dimensional-norms`, and closed bounded sets are
compact. If $E$ is infinite-dimensional, choose finite-dimensional subspaces
$\{0\}=E_0\subsetneq E_1\subsetneq E_2\subsetneq\cdots$; they are closed, so
{prf:ref}`lem-riesz-lemma` gives unit vectors $u_n\in E_n$ with
$\operatorname{dist}(u_n,E_{n-1})\geq1/2$. Then $\|u_n-u_m\|\geq1/2$ for
$m<n$, and $(u_n)$ has no convergent subsequence
(proof of Theorem 6.5 of {cite}`Brezis2011`).
:::
