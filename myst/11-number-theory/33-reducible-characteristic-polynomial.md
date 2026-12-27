(sec-reducible-characteristic-polynomial)=
# Integer matrices with reducible characteristic polynomial

How often does the characteristic polynomial of an integer matrix of bounded height factor over the rationals?
Almost every reducible case has an integer eigenvalue. Excluding these matrices reveals a second main term, due to invariant planes.

:::{prf:definition} Reducibility and factor degrees
:label: def-matrix-factor-counts

In the box or ball of {prf:ref}`def-integer-matrix-region` let $R_n(T)$ count matrices with $\chi_A$ reducible over $\mathbb{Q}$ and $E_n(T)$ those with an integer eigenvalue.
For a list $k=(k_1,\ldots,k_r)$ of positive integers summing to $n$, count a matrix in $P_k(T)$ if $\chi_A$ is a product of distinct monic irreducibles of these degrees.
For $C_k(T)$ allow any pairwise coprime monic factors of the specified degrees.
A full product action means that the Galois group of the splitting field acts on the $n$ distinct roots as the entire product $\prod_i S_{k_i}$ on the corresponding sets of roots.
:::

:::{prf:proposition} Invariant flags from coprime factors
:label: prop-coprime-matrix-flag

If $\chi_A=f_1\cdots f_r$ with the $f_i$ pairwise coprime and monic over $\mathbb{Q}$, the spaces
$$
W_i=\ker (f_1\cdots f_i)(A)=\operatorname{im}(f_{i+1}\cdots f_r)(A)
$$
form an invariant flag in $\mathbb{Q}^n$ with $\dim W_i=\sum_{j\leq i}\deg f_j$. The empty product is one.
:::

:::{prf:proof}
By {prf:ref}`thm-rational-canonical-form` and {prf:ref}`thm-primary-decomposition-of-torsion-modules`, group the elementary divisor summands according to which $f_j$ contains their prime.
Each primary component is killed by the corresponding factor, since that factor contains the full power of the prime in $\chi_A$. All other factors act invertibly on it.
Thus the kernel and image are both the sum of the first $i$ groups of summands, of the indicated total dimension.
:::

:::{prf:theorem} Counts with specified factor degrees
:label: thm-matrix-factor-degrees

Fix $k_1+\cdots+k_r=n$ with $r\geq2$ and $k_i\geq1$. For either body and $b=\sum_{i<j}k_i k_j$,
$$
P_k(T)\asymp C_k(T)\asymp T^{n^2-b}(\log T)^{r-1}\qquad(T\to\infty).
$$
In each family the proportion with a full product action for every such factorisation tends to one.
:::

We give the mechanism for the power of $T$, omitting the lattice estimates and the sieve.
An adapted basis for {prf:ref}`prop-coprime-matrix-flag` gives a block upper triangular matrix with $\sum_i k_i^2+b=n^2-b$ free entries.
For diagonal blocks $B_i,B_j$ the shear on the intervening block has linear part $X\mapsto XB_j-B_iX$.
It is invertible. Indeed an intertwiner satisfies $X f_i(B_j)=f_i(B_i)X=0$, with $f_i(B_j)$ invertible by coprimality.
Averaging over the lifts of the adapted basis therefore averages over every direction of that block.
The logarithmic factors arise from the ranges of the covolumes of the $r-1$ proper members of the flag.

:::{prf:theorem} The contribution of a line
:label: thm-matrix-line-asymptotic

For fixed $n\geq3$, put $D=n^2-n+1$ and let $K$ be either unit body.
Write $V_K(W)$ for the Euclidean volume of the section of $K$ by the subspace of matrices preserving a real subspace $W$, measured in that matrix subspace.
Then
$$
R_n(T)=c_K T^D\log T+O_n(T^D),
\qquad c_K=\frac{n-1}{2\zeta(n)}\int_{S^{n-1}}V_K(\mathbb{R}u)\,d\sigma(u)>0 ,
$$
where $\sigma$ is surface area. Apart from $O_n(T^D)$ exceptions the factorisation is linear times irreducible of degree $n-1$, with group $S_{n-1}$ on the latter roots.
:::

The estimate is given without proof. A fixed line imposes $n-1$ independent linear conditions, as one sees in a basis starting on the line. For the ball this gives $V_K(\mathbb{R}u)=v_D$, where $v_j$ is the Euclidean unit ball volume in dimension $j$.
The sphere has area $nv_n$, so $c_K=n(n-1)v_n v_D/(2\zeta(n))$.

:::{prf:theorem} A quadratic factor
:label: thm-matrix-plane-asymptotic

Let $n=2+\ell$ with $\ell\geq2$, put $d=n^2-2\ell$, and let $\overline V$ be the mean of $V_K(W)$ under orthogonally invariant probability on the real two-dimensional subspaces of $\mathbb{R}^n$.
Put $m=2$ if $\ell=2$ and $m=1$ otherwise. For either body, writing $v_j$ for the volume of the Euclidean unit ball in dimension $j$,
$$
P_{(2,\ell)}(T)\sim c_{K,2}T^d\log T,\qquad
c_{K,2}=\frac{2\ell}{m}\binom{n}{2}
\frac{v_{n-1}v_n\zeta(2)}{v_1v_2\zeta(n-1)\zeta(n)}\overline V>0 .
$$
:::

We omit the incidence estimate. In coordinates adapted to the plane, the lower left $\ell$ by $2$ block vanishes, so the ball gives $\overline V=v_d$.
The divisor $m$ arises because two distinct irreducible quadratics give two invariant rational planes in dimension four.
Indeed polynomial projections onto the two simple summands preserve every invariant subspace, which is therefore a sum of some of these summands.

:::{prf:corollary} Removing the integer eigenvalues
:label: cor-matrix-no-integer-eigenvalue

For fixed $n\geq4$ and either body,
$$
R_n(T)-E_n(T)\sim c_{K,2}T^{n^2-2n+4}\log T .
$$
The proportion in this difference having two distinct irreducible factors of degrees $2,n-2$ with full product action tends to one.
:::

:::{prf:proof}
By {prf:ref}`lem-integer-matrix-factor-height` a rational eigenvalue is integral.
Matrices with repeated roots contribute at most $T^{n^2-2n+2+o(1)}$ by {prf:ref}`cor-prescribed-matrix-multiplicities`, since both bodies lie in the box.
For squarefree reducible polynomials with no linear factor, list all irreducible factor degrees. Each is at least two.
Merging two parts decreases $b$ in {prf:ref}`thm-matrix-factor-degrees` by their product.
Among two-part lists the least product is $2(n-2)$, attained only at $2,n-2$ up to order.
All other lists therefore lose at least one power of $T$, which dominates every fixed power of $\log T$. There are finitely many lists.
Apply {prf:ref}`thm-matrix-plane-asymptotic` and the proportion statement of {prf:ref}`thm-matrix-factor-degrees`.
:::

:::{prf:theorem} Heights of the invariant subspaces
:label: thm-matrix-invariant-height

For a rational subspace $W$ let $H(W)$ be the Euclidean covolume of $W\cap\mathbb{Z}^n$ in its real span. In either body choose matrices uniformly from the indicated family.
For $n\geq3$ a matrix counted by $R_n(T)$ has a unique rational eigenline with probability tending to one.
Conditional on uniqueness, $\log H(W)/\log T$ for that line converges in distribution to the uniform law on $[0,n-1]$.
For $n=2+\ell\geq4$, choose a matrix counted by $P_{(2,\ell)}(T)$ and a quadratic invariant plane $W$, choosing uniformly between the two when $\ell=2$.
Then $\log H(W)/\log T$ converges in distribution to the uniform law on $[0,2\ell]$.
:::

These distributional estimates are given without proof. Truncating the line count at height $T^x$ keeps a fraction tending to $x/(n-1)$ for $0<x<n-1$. This explains the logarithmic scale.

:::{prf:theorem} Exceptional Galois groups
:label: thm-integer-matrix-galois-exceptions

For fixed $n\geq3$ let $M_n(T)$ count matrices in either body whose characteristic polynomial fails to have $n$ distinct roots with the full symmetric action.
Write $F_n(T)=M_n(T)-R_n(T)$. For every $\varepsilon>0$ we have
$$
\begin{cases}
F_3(T)=O_\varepsilon(T^{6+\varepsilon}) & n=3,\\
F_4(T)\asymp T^{13} & n=4,\\
F_n(T)=O_{n,\varepsilon}(T^{D-1/2+\varepsilon}) & n\geq5,
\end{cases}
\qquad D=n^2-n+1 .
$$
In degree four all but $O_\varepsilon(T^{12+\varepsilon})$ of these irreducible exceptions have dihedral group of order eight and $\chi_A(X+\operatorname{tr}(A)/4)$ even.
:::

We omit the exceptional polynomial estimates. In degrees at least five the reduction uses at most $O_{n,\varepsilon}(T^{n(n-1)/2+1/2+\varepsilon/2})$ exceptional irreducible polynomials in the coefficient ranges of {prf:ref}`lem-integer-matrix-factor-height`.
Multiplication by the bound in {prf:ref}`cor-prescribed-matrix-uniform` with loss $\varepsilon/2$ gives the asserted exponent.

:::{prf:corollary} Main term for exceptional matrices
:label: cor-integer-matrix-exception-main

For fixed $n\geq3$ and either body, $M_n(T)=c_K T^D\log T+O_n(T^D)$ with $D=n^2-n+1$.
:::

:::{prf:proof}
Take $\varepsilon=1/2$ in {prf:ref}`thm-integer-matrix-galois-exceptions`. The difference is $O_n(T^D)$ in every case, including $n=4$ where $D=13$.
Add the estimate of {prf:ref}`thm-matrix-line-asymptotic`.
:::

% history

Luca Blanchi's 2026 preprint {cite}`BlanchiReducible2026` gives the line and plane counts in Theorems 1 and 6, the factor degrees in Theorem 2, the height laws in Sections 6 and 7, and the exceptional counts in Theorem 8.
Its argument for exceptional Galois groups uses the uniform estimate in {cite}`BlanchiPrescribed2026`.
Here the deduction of {prf:ref}`cor-matrix-no-integer-eigenvalue` also uses the repeated-root estimate from that preprint.
Neither preprint has been refereed. Blanchi reports that AI systems developed and reviewed the proofs under his direction, without human review.

The exposition is by LogicArtificialis.

% formalisation-note

Blanchi's Lean proofs cover the [leading term](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/reducible-integer-matrices/Solution.lean#L13), [exclusion of integer roots](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/reducible-integer-matrices/Solution.lean#L26), [factor degrees](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/reducible-integer-matrices/Solution.lean#L35), and [quadratic ball constant](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/reducible-integer-matrices/Solution.lean#L52).
The development also gives the [line constant](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/reducible-integer-matrices/Matrices/MainResults.lean#L43), [plane constant](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/reducible-integer-matrices/Matrices/MainResults.lean#L116), and height laws for [lines](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/reducible-integer-matrices/Matrices/MainResults.lean#L159) and [planes](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/reducible-integer-matrices/Matrices/MainResults.lean#L106).
The [exceptional count](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/reducible-integer-matrices/Solution.lean#L75) has separate estimates for [cubics](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/reducible-integer-matrices/Solution.lean#L88), [quartics](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/reducible-integer-matrices/Matrices/UpdatedResults.lean#L33), and [higher degrees](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/reducible-integer-matrices/Solution.lean#L93).
Mathlib defines the [faithful action on roots](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/FieldTheory/PolynomialGaloisGroup.lean#L204-L212).
