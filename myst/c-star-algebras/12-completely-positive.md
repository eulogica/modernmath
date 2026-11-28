(sec-completely-positive)=
# Completely positive maps

Positivity of a linear map between C*-algebras is not preserved by tensoring
with matrix algebras; complete positivity is the property that is. Completely
positive maps into $B(H)$ are exactly the compressions of representations, by
Stinespring's theorem, which contains the GNS construction as the case of
positive functionals, and they extend from operator systems by Arveson's
extension theorem.

:::{prf:definition} Completely positive map
:label: def-completely-positive

For a C*-algebra $A$, the algebra $M_n(A)$ of $n\times n$ matrices with
entries in $A$ is a C*-algebra. A linear map $u\colon A\to B$ between
C*-algebras is *positive* if $u(A_+)\subseteq B_+$, and
*completely positive* if for every $n$ the map
$u_n\colon M_n(A)\to M_n(B)$, $[a_{ij}]\mapsto[u(a_{ij})]$, is positive
(Section 2 of {cite}`Stinespring1955`; Definition 1.20 of {cite}`Pisier2020`).
:::

:::{prf:example}
:label: ex-completely-positive

1. Every $*$-homomorphism is completely positive, and so is every map
   $a\mapsto V^*\pi(a)V$, where $\pi\colon A\to B(K)$ is a $*$-homomorphism and
   $V\colon H\to K$ is a bounded operator (Remark 1.21 of {cite}`Pisier2020`).
1. Every positive linear functional on a C*-algebra is completely positive
   (Theorem 3 of {cite}`Stinespring1955`; Remark 1.24 of {cite}`Pisier2020`).
1. Every positive linear map from a commutative C*-algebra into $B(H)$ is
   completely positive (Theorem 4 of {cite}`Stinespring1955`); more generally, a
   positive map between C*-algebras is completely positive if its domain is
   commutative, or if its range is a commutative unital C*-algebra
   (Remarks 1.28 and 1.32 of {cite}`Pisier2020`).
:::

:::{prf:example}
:label: ex-transpose

Positive maps need not be completely positive: the transposition
$a\mapsto a^{\mathrm{t}}$ on $M_n$, $n>1$, is positive but not completely
positive (Remark 1.29 of {cite}`Pisier2020`). Stinespring gave another positive map
on $M_n$ that is not completely positive (Section 3 of {cite}`Stinespring1955`).
:::

:::{prf:theorem} Stinespring
:label: thm-stinespring

Let $A$ be a C*-algebra and $u\colon A\to B(H)$ a linear map. Then $u$ is
completely positive if and only if there are a Hilbert space $K$, a
$*$-homomorphism $\pi\colon A\to B(K)$ (unital if $A$ is unital) and a bounded
operator $V\colon H\to K$ such that
$$
u(a)=V^*\pi(a)V\quad\text{for all }a\in A.
$$
If $A$ is unital and $u(1)=1$, then $V$ is an isometry, and if $A$ is unital,
$\|u\|=\|u(1)\|$ (Theorem 1 of {cite}`Stinespring1955`; Theorem 1.22 of {cite}`Pisier2020`); Stinespring assumes that $A$ is unital, and
Pisier's proof covers the general case. Replacing $K$ by the closed span of
$\pi(A)VH$ gives a *minimal* dilation, which is unique up to unitary
equivalence (Remark 1.23 of {cite}`Pisier2020`).
:::

:::{prf:proof}
If $u$ is completely positive, $\langle\sum_ia_i\otimes x_i,
\sum_jb_j\otimes y_j\rangle=\sum_{i,j}\langle u(b_j^*a_i)x_i,y_j\rangle$
defines a positive semidefinite form on the algebraic tensor product
$A\otimes H$. Let $K$ be the Hilbert space obtained by dividing out the null
vectors and completing, and let $\pi(a)$ act by left multiplication on the
first factor. When $A$ is unital, $Vx=1\otimes x$ gives
$V^*\pi(a)V=u(a)$. When $A$ has no unit, Pisier first extends $u$, with the
help of an approximate unit, to a completely positive map on
$\widetilde{A}$, and applies the unital case
(proof of Theorem 1.22 of {cite}`Pisier2020`). The converse holds because the maps of the form
$V^*\pi(\cdot)V$ are completely positive
({prf:ref}`ex-completely-positive`).
:::

:::{prf:remark}
:label: rem-stinespring-gns

For a positive functional $u=f$, that is, $H=\mathbb{C}$, Stinespring's
theorem is the GNS construction ({prf:ref}`thm-gns`)
(Remark 1.25 of {cite}`Pisier2020`). Stinespring presented his theorem as a
noncommutative form of Naimark's dilation theorem for positive operator-valued
measures, which is the case of commutative $A$
(Sections 1 and 3 of {cite}`Stinespring1955`).
:::

:::{prf:theorem} Arveson's extension theorem
:label: thm-arveson-extension

Let $E$ be an operator system, that is, a self-adjoint subspace containing the
unit, in a unital C*-subalgebra $A$ of $B(K)$. Every completely positive map
$u\colon E\to B(H)$ satisfies $\|u\|=\|u(1)\|$ and extends to a completely
positive map $\hat u\colon A\to B(H)$ with $\|\hat u\|=\|u(1)\|$
(Theorem 1.39 of {cite}`Pisier2020`).
:::
