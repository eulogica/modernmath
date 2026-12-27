---
description: "Linear algebra: bases and dimension, determinants, dual spaces, matrices and their rank, Gaussian elimination, Schur complements, eigenvalues, the Jordan–Chevalley decomposition, bilinear, sesquilinear, and quadratic forms, tensor products, linearly disjoint submodules, tensor, symmetric, exterior, and Clifford algebras, pin and spin groups, symmetric powers, orientations, volume forms, Kronecker products, positive definite, stochastic, circulant, and totally unimodular matrices, and Hadamard matrices."
---

(sec-about-linear-algebra)=
# Linear and multilinear algebra; matrix theory

This area of [ModernMath](#sec-modernmath) is the area 15-XX of MSC2020, the Mathematics Subject
Classification. Its pages treat vector spaces over a field, the linear maps between them,
matrices, bilinear and quadratic forms, and tensor products of modules, with the algebras that are
constructed from them. Permanent tags assigned in this area begin with P.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary codes; the
[tree of ModernMath](https://modernmath.com/msc/15-XX/) shows the area with its
sub-areas and subjects.
*15Axx Basic linear algebra* treats [linear independence, bases, the dimension of a vector space,
and the rank–nullity theorem](#sec-bases-and-dimension); [determinants over commutative
rings](#sec-determinants); [dual spaces and transposes](#sec-algebraic-dual-spaces); [matrices of
linear maps and the rank](#sec-matrices-of-linear-maps); [Gaussian elimination and systems of linear
equations](#sec-gaussian-elimination); [block matrices and Schur
complements](#sec-schur-complements); [eigenvalues, the characteristic polynomial, and the minimal
polynomial](#sec-eigenvalues); [Gershgorin's circle theorem and diagonally dominant
matrices](#sec-gershgorin-circle-theorem); [Hessenberg matrices and determinants without
divisions](#sec-hessenberg-matrices-and-division-free-determinants); [diagonalisable and semisimple endomorphisms and the
Jordan–Chevalley decomposition](#sec-diagonalisation); [bilinear forms](#sec-bilinear-forms);
[sesquilinear and reflexive forms, adjoints, and isometries](#sec-sesquilinear-forms);
and [quadratic forms, with Sylvester's law of inertia](#sec-quadratic-forms). Further pages of
this sub-area treat [tensor products of modules over commutative rings](#sec-tensor-products-of-modules); [extension of scalars and tensor
products of algebras](#sec-tensor-products-of-algebras); [quadratic maps over commutative rings and
tensor products of forms](#sec-tensor-products-of-forms); [Kronecker products and Hadamard products
of matrices](#sec-kronecker-products); [direct limits and products of tensor products and
the vanishing of tensors](#sec-vanishing-of-tensors); [linearly disjoint submodules and
fields](#sec-linearly-disjoint-submodules); [tensor products of finite families of modules, with
multilinear maps](#sec-tensor-products-of-families); [tensor algebras and symmetric
algebras](#sec-tensor-and-symmetric-algebras); [symmetric powers, symmetric tensors, and
polarisation](#sec-symmetric-powers-of-modules); [the exterior algebra and its relation with
determinants](#sec-exterior-algebra); [products of alternating
maps](#sec-products-of-alternating-maps); [rays and orientations](#sec-rays-and-orientations);
[volume forms and the Hodge star](#sec-volume-forms-and-the-hodge-star); [the Clifford algebras of quadratic
forms](#sec-clifford-algebras); and [Lipschitz, pin, and spin groups](#sec-lipschitz-pin-and-spin-groups).

*15Bxx Special matrices* treats [Hermitian and positive definite
matrices](#sec-positive-definite-matrices); [permutation matrices, stochastic matrices, and
permanents](#sec-stochastic-matrices); [circulant matrices and Hadamard
matrices](#sec-circulant-and-hadamard-matrices); and [totally unimodular and totally nonnegative
matrices](#sec-totally-unimodular-matrices).

Vector spaces may have infinite dimension, and the area uses Zorn's lemma, on the page on
[ordinals](#sec-ordinals), and the arithmetic of [infinite cardinals](#sec-cardinal-arithmetic).
The linearly independent subsets of a set of vectors are the independent sets of a
[matroid](#sec-matroids). Vector spaces with a norm, and bases with infinite sums, are in the area
[Functional analysis](#sec-about-functional-analysis), with [normed spaces](#sec-normed-spaces)
and [Schauder bases](#sec-schauder-bases). That area also contains [tensor products of
Banach spaces](#sec-projective-tensor-norm). These, the [tensor products of Hilbert
spaces](#sec-tensor-products-operators), and those of [C*-algebras](#sec-tensor-products) are
completions of the tensor products of this area. The [spectral theorem](#sec-hilbert-space-operators) for
symmetric operators on a finite-dimensional inner product space is in the area Operator theory. The
[groups of matrices that preserve a form](#sec-unitary-orthogonal-and-symplectic-groups) are in the area
Group theory and generalizations, and [lattices with a form](#sec-dual-lattices) are in the area Number
theory.

**Conventions.** Vector spaces are over an arbitrary field, usually written $K$, which is
commutative. A basis is a set of vectors, not a sequence, and the dimension of a vector space is a
cardinal. On the pages that use matrices, a finite basis is a sequence $b_1,\dots,b_n$.
Determinants, characteristic polynomials, and bilinear and quadratic forms are defined over a
commutative ring $R$ with unit element; the pages say where a field is needed. An endomorphism is a
linear map from a space or a module to itself, and the columns of the matrix of a linear map consist
of the coordinates of the images of the basis elements. On the pages on tensor products and on the
algebras constructed from them, modules are over a commutative ring $R$, a basis is a family of
elements of a module, and algebras have a unit element.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Dorier's account of the origins of linear algebra finds much of the theory of linear dependence
and dimension in Grassmann's *Ausdehnungslehre* of 1844 and 1862, and the first axiomatic
definition of a vector space in Peano's book of 1888 (pp. 244–248 of {cite}`Dorier1995`). Hamel
used in 1905 a basis of the real numbers over the rational numbers {cite:p}`Hamel1905`, and Löwig
proved in 1934 that all bases of a vector space have the same cardinality when they are infinite
{cite:p}`Loewig1934Dimension`.

Determinants are older than matrices. Leibniz, Cramer, Vandermonde, and Laplace used them for
systems of linear equations (pp. 6–33 of {cite}`Muir1906`). The theorem on products was found by
Binet and by Cauchy in 1812, and Cauchy, in Muir's judgement, gave a satisfactory proof (p. 109 of {cite}`Muir1906`). The
word *matrix* was introduced into this theory by Sylvester in 1850 (pp. 51–52 of {cite}`Muir1911`),
and Cayley gave a theory of matrices in 1858 {cite:p}`Cayley1858`. The law of inertia for quadratic
forms was published by Sylvester in 1852 and 1853 (Section 1.2 of {cite}`GhysRanicki2016`). The
histories of the pages give the details.

The exterior product of vectors is also in Grassmann's book of 1844 (§§ 32 to 37 of
{cite}`Grassmann1844`). Clifford introduced the algebras that are named after him in 1878 (p. 350 of
{cite}`Clifford1878`). The tensor product of modules is more recent. According to Weibel it was
found by Whitney in 1938 (p. 803 of {cite}`Weibel1999`).

The pages follow the books of Lang {cite:p}`Lang2002` and Axler {cite:p}`Axler2015, Axler2024`, and
for bilinear and quadratic forms the book of Elman, Karpenko, and Merkurjev
{cite:p}`ElmanKarpenkoMerkurjev2008`. The pages on tensor products and on the exterior algebra also
follow the books of Atiyah and Macdonald {cite:p}`AtiyahMacdonald1969` and Jacobson
{cite:p}`Jacobson1989`.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**15-XX**](https://modernmath.com/msc/15-XX/) Linear and multilinear algebra; matrix theory: [`Mathlib/LinearAlgebra`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra)
* [**15Axx**](https://modernmath.com/msc/15Axx/) Basic linear algebra: [`Mathlib/Data/Matrix`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Data/Matrix), [`Mathlib/LinearAlgebra/Matrix`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix), [`Mathlib/LinearAlgebra/Dual`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Dual)
  * [**15A03**](https://modernmath.com/msc/15A03/) Vector spaces, linear dependence, rank, lineability: [`Mathlib/LinearAlgebra/Basis`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Basis), [`Mathlib/LinearAlgebra/LinearIndependent`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/LinearIndependent), [`Mathlib/LinearAlgebra/Dimension`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Dimension), [`Mathlib/LinearAlgebra/FiniteDimensional`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/FiniteDimensional), [`Mathlib/LinearAlgebra/Span`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Span), [`Mathlib/LinearAlgebra/Matrix/Rank.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Rank.lean)
  * [**15A04**](https://modernmath.com/msc/15A04/) Linear transformations, semilinear transformations: [`Mathlib/LinearAlgebra/Matrix/ToLin.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/ToLin.lean)
  * [**15A09**](https://modernmath.com/msc/15A09/) Theory of matrix inversion and generalized inverses: [`Mathlib/LinearAlgebra/Matrix/NonsingularInverse.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/NonsingularInverse.lean), [`Mathlib/LinearAlgebra/Matrix/Adjugate.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Adjugate.lean)
  * [**15A15**](https://modernmath.com/msc/15A15/) Determinants, permanents, traces, other special matrix functions: [`Mathlib/LinearAlgebra/Determinant.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Determinant.lean), [`Mathlib/LinearAlgebra/Matrix/Determinant`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Determinant), [`Mathlib/LinearAlgebra/Matrix/Permanent.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Permanent.lean), [`Mathlib/LinearAlgebra/Matrix/Trace.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Trace.lean), [`Mathlib/LinearAlgebra/Trace.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Trace.lean), [`Mathlib/LinearAlgebra/Vandermonde.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Vandermonde.lean), [`Mathlib/LinearAlgebra/Matrix/Block.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Block.lean)
  * [**15A16**](https://modernmath.com/msc/15A16/) Matrix exponential and similar functions of matrices: [`Mathlib/Analysis/Normed/Algebra/MatrixExponential.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Normed/Algebra/MatrixExponential.lean)
  * [**15A18**](https://modernmath.com/msc/15A18/) Eigenvalues, singular values, and eigenvectors: [`Mathlib/LinearAlgebra/Eigenspace`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Eigenspace), [`Mathlib/LinearAlgebra/Charpoly`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Charpoly), [`Mathlib/LinearAlgebra/Matrix/Charpoly`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Charpoly), [`Mathlib/Analysis/Matrix/Spectrum.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Matrix/Spectrum.lean)
  * [**15A20**](https://modernmath.com/msc/15A20/) Diagonalization, Jordan forms: [`Mathlib/LinearAlgebra/JordanChevalley.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/JordanChevalley.lean), [`Mathlib/LinearAlgebra/Semisimple.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Semisimple.lean)
  * [**15A21**](https://modernmath.com/msc/15A21/) Canonical forms, reductions, classification: [`Mathlib/LinearAlgebra/Matrix/Echelon`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Echelon), [`Mathlib/LinearAlgebra/Matrix/Hessenberg`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Hessenberg)
  * [**15A23**](https://modernmath.com/msc/15A23/) Factorization of matrices: [`Mathlib/Analysis/Matrix/LDL.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Matrix/LDL.lean)
  * [**15A42**](https://modernmath.com/msc/15A42/) Inequalities involving eigenvalues and eigenvectors: [`Mathlib/LinearAlgebra/Matrix/Gershgorin.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Gershgorin.lean)
  * [**15A60**](https://modernmath.com/msc/15A60/) Norms of matrices, numerical range, applications of functional analysis to matrix theory: [`Mathlib/Analysis/Matrix/Normed.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Matrix/Normed.lean)
  * [**15A63**](https://modernmath.com/msc/15A63/) Quadratic and bilinear forms, inner products: [`Mathlib/LinearAlgebra/BilinearForm`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/BilinearForm), [`Mathlib/LinearAlgebra/SesquilinearForm`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/SesquilinearForm), [`Mathlib/LinearAlgebra/QuadraticForm`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/QuadraticForm), [`Mathlib/LinearAlgebra/Matrix/BilinearForm.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/BilinearForm.lean), [`Mathlib/LinearAlgebra/Matrix/SesquilinearForm.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/SesquilinearForm.lean)
  * [**15A66**](https://modernmath.com/msc/15A66/) Clifford algebras, spinors: [`Mathlib/LinearAlgebra/CliffordAlgebra`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/CliffordAlgebra)
  * [**15A69**](https://modernmath.com/msc/15A69/) Multilinear algebra, tensor calculus: [`Mathlib/LinearAlgebra/Multilinear`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Multilinear), [`Mathlib/LinearAlgebra/TensorProduct`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/TensorProduct), [`Mathlib/LinearAlgebra/PiTensorProduct`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/PiTensorProduct), [`Mathlib/LinearAlgebra/TensorPower`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/TensorPower), [`Mathlib/LinearAlgebra/Contraction.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Contraction.lean), [`Mathlib/LinearAlgebra/Matrix/Kronecker.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Kronecker.lean)
  * [**15A72**](https://modernmath.com/msc/15A72/) Vector and tensor algebra, theory of invariants: [`Mathlib/LinearAlgebra/CrossProduct.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/CrossProduct.lean)
  * [**15A75**](https://modernmath.com/msc/15A75/) Exterior algebra, Grassmann algebras: [`Mathlib/LinearAlgebra/ExteriorAlgebra`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/ExteriorAlgebra), [`Mathlib/LinearAlgebra/ExteriorPower`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/ExteriorPower), [`Mathlib/LinearAlgebra/Alternating`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Alternating)
  * [**15A78**](https://modernmath.com/msc/15A78/) Other algebras built from modules: [`Mathlib/LinearAlgebra/TensorAlgebra`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/TensorAlgebra), [`Mathlib/LinearAlgebra/SymmetricAlgebra`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/SymmetricAlgebra)
  * [**15A80**](https://modernmath.com/msc/15A80/) Max-plus and related algebras: [`Mathlib/Algebra/Tropical`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Tropical)
* [**15Bxx**](https://modernmath.com/msc/15Bxx/) Special matrices
  * [**15B05**](https://modernmath.com/msc/15B05/) Toeplitz, Cauchy, and related matrices: [`Mathlib/LinearAlgebra/Matrix/Circulant.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Circulant.lean)
  * [**15B10**](https://modernmath.com/msc/15B10/) Orthogonal matrices: [`Mathlib/LinearAlgebra/Matrix/Orthogonal.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Orthogonal.lean)
  * [**15B30**](https://modernmath.com/msc/15B30/) Matrix Lie algebras: [`Mathlib/Algebra/Lie/Matrix.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Matrix.lean)
  * [**15B34**](https://modernmath.com/msc/15B34/) Boolean and Hadamard matrices: [`Mathlib/LinearAlgebra/Matrix/HadamardMatrix.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/HadamardMatrix.lean)
  * [**15B36**](https://modernmath.com/msc/15B36/) Matrices of integers: [`Mathlib/LinearAlgebra/Matrix/Integer.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Integer.lean), [`Mathlib/LinearAlgebra/Matrix/Determinant/TotallyUnimodular.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Determinant/TotallyUnimodular.lean)
  * [**15B48**](https://modernmath.com/msc/15B48/) Positive matrices and their generalizations; cones of matrices: [`Mathlib/LinearAlgebra/Matrix/PosDef.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/PosDef.lean), [`Mathlib/Analysis/Matrix/PosDef.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Matrix/PosDef.lean), [`Mathlib/LinearAlgebra/Matrix/Irreducible`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Irreducible), [`Mathlib/LinearAlgebra/Matrix/Determinant/TotallyNonneg.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Determinant/TotallyNonneg.lean)
  * [**15B51**](https://modernmath.com/msc/15B51/) Stochastic matrices: [`Mathlib/LinearAlgebra/Matrix/Stochastic.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Stochastic.lean), [`Mathlib/Analysis/Convex/DoublyStochasticMatrix.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/DoublyStochasticMatrix.lean)
  * [**15B57**](https://modernmath.com/msc/15B57/) Hermitian, skew-Hermitian, and related matrices: [`Mathlib/LinearAlgebra/Matrix/Hermitian.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Hermitian.lean), [`Mathlib/Analysis/Matrix/Hermitian.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Matrix/Hermitian.lean), [`Mathlib/LinearAlgebra/Matrix/Symmetric.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Symmetric.lean)
% end mathlib
