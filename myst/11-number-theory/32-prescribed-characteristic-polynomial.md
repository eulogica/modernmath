(sec-prescribed-characteristic-polynomial)=
# Integer matrices with prescribed characteristic polynomial

Fixing the characteristic polynomial of an integer matrix cuts down the number of matrices of bounded height.
How much does one save if the polynomial itself may vary with the height?
In a box of radius $T$ in dimension $n$ the exponent $n(n-1)/2$ suffices up to an arbitrarily small loss.
{prf:ref}`ex-integer-matrix-nilpotent` shows why this exponent cannot be reduced.

:::{prf:definition} Counting by type
:label: def-prescribed-matrix-count

For $n\geq1$ let $f=\prod_i p_i^{e_i}\in\mathbb{Z}[X]$ be monic of degree $n$, written as in {prf:ref}`def-primary-columns`.
Write $N_f(T)$ for the number of integer matrices in the box of radius $T$ with $\chi_A=f$, and $N_{f,r}(T)$ for the number with these data and specified primary columns $r=(r_{ij})$.
Choose a root $\theta_i$ of each $p_i$, put $E_i=\mathbb{Q}(\theta_i)$, and let $m_i=[\mathcal{O}_{E_i}:\mathbb{Z}[\theta_i]]$ be the additive index in the ring of integers.
:::

:::{prf:theorem} Uniform estimate by primary columns
:label: thm-prescribed-matrix-columns

For each $n\geq1$ there are constants $C_n>0$ and $b_n\geq0$ such that for every monic $f\in\mathbb{Z}[X]$ of degree $n$, every possible system of columns $r$, and $T\geq2$,
$$
N_{f,r}(T)\leq C_n T^d(\log(2T))^{b_n}\prod_i\tau(m_i)^{b_n},
\qquad 2d=n^2-\sum_{i,j}k_i r_{ij}^2 .
$$
Here $\tau$ counts the positive divisors.
:::

We give the exponent calculation, leaving the orbital integral estimates without proof.
Order the primary summands and filter each by successive kernels. The nonzero layers have dimensions $h_u=k_i r_{ij}$, with $u$ running over the pairs $(i,j)$ for which $r_{ij}>0$.
In a basis adapted to the flag, the blocks above the diagonal have $\sum_{u<v}h_u h_v$ entries.
Averaging over changes of the lifts of the quotient bases gives this contribution to the exponent.
For a layer with $a=r_{ij}$, the diagonal estimate contributes $a^2 k_i(k_i-1)/2$.
The key uniformity comes from cancellation of the finite and real factors
$$
|d_{E_i}|^{a^2/2}m_i^{a^2}|\operatorname{disc}(p_i)|^{-a^2/2}=1
$$
by {prf:ref}`prop-discriminant-index` and {prf:ref}`thm-discriminant-embeddings`, with $d_{E_i}$ the field discriminant.
Since $\sum_u h_u=n$, twice the total exponent is
$n^2-\sum_u h_u^2+\sum_{i,j}r_{ij}^2 k_i(k_i-1)=2d$.

:::{prf:corollary} One class and one polynomial
:label: cor-prescribed-matrix-uniform

Let $n\geq1$, $\varepsilon>0$, and $T\geq2$. Uniformly for monic $f\in\mathbb{Z}[X]$ of degree $n$, each rational conjugacy class with characteristic polynomial $f$ contributes $O_{n,\varepsilon}(T^{d+\varepsilon})$ matrices to the box, with $d$ given by its columns, and
$$
N_f(T)\ll_{n,\varepsilon} T^{n(n-1)/2+\varepsilon}.
$$
:::

:::{prf:proof}
Suppose $N_f(T)>0$. The root bound in the proof of {prf:ref}`lem-integer-matrix-factor-height` gives
$m_i^2\leq|\operatorname{disc}(p_i)|\leq(2nT)^{k_i(k_i-1)}$
by {prf:ref}`prop-discriminant-index` and {prf:ref}`thm-discriminant-embeddings`.
For every $\delta>0$ we have $\tau(m)\ll_\delta m^\delta$ for $m\geq1$.
Indeed, for primes $p\geq2^{1/\delta}$ and exponents $a\geq0$ one has $a+1\leq2^a\leq p^{a\delta}$.
For each of the finitely many smaller primes the ratios $(a+1)p^{-a\delta}$ are bounded. Multiply using {prf:ref}`prop-divisor-functions`.
There are at most $n$ indices, so taking $\delta$ sufficiently small in terms of $n,\varepsilon$ absorbs the divisor factors in {prf:ref}`thm-prescribed-matrix-columns` into $O_{n,\varepsilon}(T^{\varepsilon/2})$.
The logarithmic factor satisfies the same bound. {prf:ref}`prop-integer-matrix-centraliser` gives the assertion for one class.
The possible columns come from partitions of the $e_i$, so their number is bounded in terms of $n$. Sum the estimates and use $d\leq n(n-1)/2$.
:::

:::{prf:corollary} Repeated eigenvalues
:label: cor-prescribed-matrix-multiplicities

For fixed $n\geq2$ the number of integer matrices in the box of radius $T$ with a repeated complex eigenvalue is $T^{n^2-2n+2+o(1)}$ as $T\to\infty$.
The same estimate holds for those which are not diagonalisable over $\mathbb{C}$.
:::

:::{prf:proof}
Distinct eigenvalues give a basis of eigenvectors. A repeated root forces a repeated irreducible factor by separability in characteristic zero.
Write $\chi_A=p^2g$ with $p$ monic irreducible of degree $k$.
By {prf:ref}`lem-integer-matrix-factor-height`, writing $s(j)=j(j+1)/2$, there are $O_n(T^{s(k)+s(n-2k)})$ pairs.
The difference $s(1)+s(n-2)-s(k)-s(n-2k)$ equals $(k-1)(4n-5k-4)/2$, nonnegative for $1\leq k\leq n/2$.
Adding the exponent of {prf:ref}`cor-prescribed-matrix-uniform` gives the required upper bound, since $1+s(n-2)+n(n-1)/2=n^2-2n+2$.

For the lower bound take block upper triangular matrices with an upper triangular first block of size two, both diagonal entries $\lambda$, and upper right entry $u\neq0$. Choose the upper right and lower right blocks of the whole matrix freely.
The restriction to the first coordinate plane has minimal polynomial $(X-\lambda)^2$, which divides the minimal polynomial of the whole matrix. Thus the matrix is not diagonalisable by {prf:ref}`thm-diagonalisable-endomorphisms`.
There are $2+2(n-2)+(n-2)^2=n^2-2n+2$ independent integer parameters, each with order $T$ choices.
:::

% history

{prf:ref}`thm-prescribed-matrix-columns` and the two consequences follow Luca Blanchi's 2026 preprint {cite}`BlanchiPrescribed2026`, Theorem 1, the discussion around it, and Corollary 2.
The preprint has not been refereed. Blanchi reports that AI systems developed and reviewed the proofs under his direction, without human review.

The exposition is by LogicArtificialis.

% formalisation-note

In the namespace $\mathrm{PrescribedCounting}$, Blanchi's Lean development proves the [column bound](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/prescribed-characteristic-polynomial/Solution.lean#L15), the estimates for [one class](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/prescribed-characteristic-polynomial/Solution.lean#L29) and [one polynomial](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/prescribed-characteristic-polynomial/Solution.lean#L9), and the [repeated eigenvalue estimates](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/prescribed-characteristic-polynomial/Solution.lean#L22).
It uses [upper bounds for orbital averages](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/prescribed-characteristic-polynomial/Matrices/PrescribedResults.lean#L19). The [order index](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/prescribed-characteristic-polynomial/Matrices/PrescribedModel.lean#L63) is an additive subgroup index.
Mathlib proves the [nonvanishing of the field discriminant](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/NumberTheory/NumberField/Discriminant/Defs.lean#L45).
