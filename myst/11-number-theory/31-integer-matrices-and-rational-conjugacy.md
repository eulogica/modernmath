(sec-integer-matrices-and-rational-conjugacy)=
# Integer matrices and rational conjugacy

How many integer matrices of bounded height lie in one rational conjugacy class?
Even the zero matrix and a nonzero nilpotent matrix have the same characteristic polynomial in a fixed dimension.
The dimensions of successive kernels distinguish their classes and give an exponent for the count.

:::{prf:definition} Regions and counts
:label: def-integer-matrix-region

For $n\geq1$ let $K$ be either the box $\max_{i,j}|a_{ij}|\leq1$ or the Frobenius ball $\sum_{i,j}a_{ij}^2\leq1$ in $M_n(\mathbb{R})$.
The corresponding height of $A$ is the maximum absolute entry or the square root of the sum of squares.
For real $T\geq1$ write $\mathcal{A}_K(T)=M_n(\mathbb{Z})\cap TK$.
For $A$ in this set write $\chi_A=\det(XI-A)$. We count matrices, each once, even when several factorisations of $\chi_A$ meet a condition.
:::

The ball lies in the box. In the box there are exactly $(2\lfloor T\rfloor+1)^{n^2}$ matrices, since the entries can be chosen independently.

:::{prf:lemma} Heights of factors
:label: lem-integer-matrix-factor-height

Let $A\in\mathcal{A}_K(T)$. Every monic divisor $g$ of $\chi_A$ in $\mathbb{Q}[X]$ has integer coefficients.
If $\deg g=s$, the coefficient of $X^{s-j}$ has absolute value at most $\binom{s}{j}(nT)^j$ for $0\leq j\leq s$.
Thus for fixed $n$ there are $O_n(T^{s(s+1)/2})$ possible divisors of degree $s$ as $A$ varies.
:::

:::{prf:proof}
The roots of $\chi_A$ are integral over $\mathbb{Z}$ since $\chi_A$ is monic with integer coefficients.
Each irreducible monic factor is the minimal polynomial of one of these roots, so it has integer coefficients by {prf:ref}`prop-integrally-closed-domains` and {prf:ref}`prop-integral-minimal-polynomial`.
For an eigenvalue $\lambda$ choose a complex eigenvector $v$ and a coordinate $i$ with $|v_i|$ maximal. Then
$|\lambda||v_i|\leq\sum_j|a_{ij}||v_j|\leq nT|v_i|$.
Expanding $g$ as a product of linear factors now gives the coefficient bounds. Multiplying the numbers of choices for $j=1,\ldots,s$ gives the assertion.
:::

:::{prf:definition} Primary columns
:label: def-primary-columns

Let $A\in M_n(\mathbb{Q})$, $n\geq1$. Write $\chi_A=\prod_i p_i^{e_i}$ with the $p_i$ distinct monic irreducibles of degrees $k_i$ over $\mathbb{Q}$ and $e_i\geq1$.
Define the columns $r_{ij}$ for $1\leq j\leq n$ and the exponent $d$ by
$$
k_i r_{ij}=\dim\ker p_i(A)^j-\dim\ker p_i(A)^{j-1},
\qquad 2d=n^2-\sum_{i,j} k_i r_{ij}^2 .
$$
Two matrices are rationally conjugate if one has the form $PAP^{-1}$ for the other matrix $A$ and some $P\in\operatorname{GL}_n(\mathbb{Q})$.
:::

:::{prf:proposition} Columns and the centraliser
:label: prop-integer-matrix-centraliser

For $A\in M_n(\mathbb{Q})$ the number $r_{ij}$ counts elementary divisors $p_i^u$ with $u\geq j$.
Hence $\sum_j r_{ij}=e_i$, and the polynomial and the columns together determine its rational conjugacy class.
The vector space of rational matrices commuting with $A$ has dimension $\sum_{i,j}k_i r_{ij}^2$. The exponent $d$ is an integer between $0$ and $n(n-1)/2$.
:::

:::{prf:proof}
Give $\mathbb{Q}^n$ the action of $\mathbb{Q}[X]$ in which $X$ acts by $A$.
By {prf:ref}`thm-rational-canonical-form` and {prf:ref}`thm-primary-decomposition-of-torsion-modules` it is a direct sum of modules $\mathbb{Q}[X]/(p_i^u)$.
On such a summand the kernel of multiplication by $p_i^j$ has dimension $k_i\min(j,u)$, and other primes act invertibly.
Taking differences gives the count. Summing recovers $e_i$ since the product of the elementary divisors is $\chi_A$.
Taking differences once more recovers the number of blocks of each length, hence the module up to isomorphism. Module isomorphisms are exactly the invertible intertwining maps.

Commuting matrices are module endomorphisms. A homomorphism from a block of length $u$ to a block of length $v$ for the same prime is specified by the image of $1$, annihilated by $p_i^u$.
This gives dimension $k_i\min(u,v)$, and between distinct primes the dimension is zero. Count the ordered pairs of blocks of length at least $j$ and sum over $j$ to obtain the formula.
The dimension is at most $n^2$, at least $\sum_{i,j}k_i r_{ij}=n$, and congruent to $n$ modulo two.
:::

:::{prf:example} Two nilpotent classes
:label: ex-integer-matrix-nilpotent

The zero matrix has one positive column of length $n$, hence $d=0$.
A single nilpotent Jordan block has $n$ columns of length one, hence $d=n(n-1)/2$.
For $n\geq2$, every strictly upper triangular matrix whose first superdiagonal entries are all nonzero lies in the second class.
Indeed the top right entry of its $(n-1)$st power is their product, so its largest block has length $n$.
This gives at least $(2\lfloor T\rfloor)^{n-1}(2\lfloor T\rfloor+1)^{(n-1)(n-2)/2}$ matrices in this class in the box.
:::

% history

The use of primary columns for uniform counting follows Section 1 of Luca Blanchi's 2026 preprint {cite}`BlanchiPrescribed2026`.
The two regions are those of Section 1 of {cite}`BlanchiReducible2026`.
Neither preprint has been refereed. Blanchi reports that AI systems developed and reviewed the proofs under his direction, without human review.
The classification used here is {prf:ref}`thm-rational-canonical-form`.

The exposition is by LogicArtificialis.

% formalisation-note

Blanchi's Lean files define the [two regions](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/prescribed-characteristic-polynomial/Matrices/Region.lean#L24), prove the [kernel increment formula](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/prescribed-characteristic-polynomial/Matrices/PrescribedModel.lean#L139), and show that [conjugation preserves the columns](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/prescribed-characteristic-polynomial/Matrices/PrescribedClass.lean#L30).
The Lean indices start at zero. The reverse implication and the dimension calculation in {prf:ref}`prop-integer-matrix-centraliser` are separate arguments here.
Mathlib proves the [degree and monicity of the characteristic polynomial](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Charpoly/Coeff.lean#L115-L119).
For a diagonal action in a basis, Tau Ceti computes the [eigenspace dimensions](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/LinearAlgebra/Eigenspace/DiagonalBasis.lean#L311) and the [factorisation into linear factors](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/LinearAlgebra/Eigenspace/DiagonalBasis.lean#L332).
