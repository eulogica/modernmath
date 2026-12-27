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
finite-dimensional subspace of a normed space is closed.
:::

:::{prf:proof}
If $X=\{0\}$, the assertions are immediate. Otherwise fix a basis
$x_1,\dots,x_n$ of $X$, with $n\geq1$, and let
$T(a_1,\dots,a_n)=\sum_ia_ix_i$, from $\mathbb{F}^n$ with the Euclidean norm
onto $X$. The Cauchy–Schwarz inequality gives $\|Tu\|\leq C\|u\|_2$. The
function $u\mapsto\|Tu\|$ is continuous and does not vanish on the compact
Euclidean unit sphere, so it has a positive minimum $r$ there, and
$\|T^{-1}\|\leq1/r$. Hence every norm on $X$ is equivalent to the Euclidean
norm transported by $T$, and $X$ is complete.
:::

:::{prf:lemma} Riesz's lemma
:label: lem-riesz-lemma

Let $M$ be a closed subspace of a normed space $E$ with $M\neq E$. For every
$\varepsilon>0$ there is $u\in E$ with $\|u\|=1$ and
$\operatorname{dist}(u,M)\geq1-\varepsilon$.
If $M$ is finite-dimensional one may take $\varepsilon=0$, but not in general.
:::

:::{prf:proof}
We may assume $\varepsilon<1$. Pick $v\notin M$. Since $M$ is closed,
$d=\operatorname{dist}(v,M)>0$; choose
$m_0\in M$ with $d\leq\|v-m_0\|\leq d/(1-\varepsilon)$ and put
$u=(v-m_0)/\|v-m_0\|$. For $m\in M$, the vector
$m_0+\|v-m_0\|m$ lies in $M$, so
$\|u-m\|\geq d/\|v-m_0\|\geq1-\varepsilon$.
:::

:::{prf:theorem} Riesz's theorem
:label: thm-riesz-compact-ball

The closed unit ball of a normed space $E$ is compact if and only if $E$ is
finite-dimensional.
:::

:::{prf:proof}
If $E$ is finite-dimensional, its norm is equivalent to a Euclidean norm by
{prf:ref}`thm-finite-dimensional-norms`, and closed bounded sets are
compact. If $E$ is infinite-dimensional, choose finite-dimensional subspaces
$\{0\}=E_0\subsetneq E_1\subsetneq E_2\subsetneq\cdots$; they are closed, so
{prf:ref}`lem-riesz-lemma` gives unit vectors $u_n\in E_n$ with
$\operatorname{dist}(u_n,E_{n-1})\geq1/2$. Then $\|u_n-u_m\|\geq1/2$ for
$m<n$, and $(u_n)$ has no convergent subsequence.
:::

% history

Riesz proved the lemma and the characterisation of finite-dimensional spaces in the paper on
linear functional equations that was printed in 1916 and appeared with the whole volume in 1918
{cite:p}`Riesz1916`. The text deals with the space of continuous functions on an interval, but
uses only the properties of a complete norm, and Riesz remarks that the method applies more
generally. A closed linear subspace is shown there to be of finite dimension if and only if each
of its bounded sequences has a convergent subsequence. Riesz needed this to prove that, for a
compact operator $A$, the solutions of $\varphi=A\varphi$ form a space of finite dimension. For
the general statements see Theorem 1.4.23 and Lemma 3.4.18 of {cite}`Megginson1998`, where both
are credited to Riesz.

The proofs of {prf:ref}`lem-riesz-lemma` and {prf:ref}`thm-riesz-compact-ball` follow the book
of Brezis {cite:p}`Brezis2011`, and that of {prf:ref}`thm-finite-dimensional-norms` the book of
Davidson {cite:p}`Davidson2025`.

% formalisation-note

The formalisation links on this page point to Mathlib, to the files
`Mathlib/Topology/Algebra/Module/FiniteDimension.lean` (by Sébastien Gouëzel and Anatole
Dedecker), and `RieszLemma.lean` (by Jean Lo and Yury Kudryashov) and `FiniteDimension.lean`
(by Sébastien Gouëzel) of the directory `Mathlib/Analysis/Normed/Module`. The other links
point to Tau Ceti, to the file
`TauCeti/Analysis/Normed/Module/FiniteDimension/InfDist.lean`.
