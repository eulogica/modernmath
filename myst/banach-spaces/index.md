(sec-about-bs)=
# Banach spaces

This part of [ModernMath](#sec-modernmath) treats the fundamentals of the
theory of Banach spaces and some of the main classes of Banach spaces. Its
permanent tags begin with 5.

Its entries form five strands, which the map on the
[front page](#sec-modernmath) shows. *Normed and Banach spaces* introduces
[normed spaces, bounded operators, quotients and direct sums](#sec-normed-spaces),
[the classical sequence and function spaces](#sec-classical-spaces),
[finite-dimensional spaces and Riesz's lemma](#sec-finite-dimension), and
[Hilbert spaces](#sec-hilbert-spaces). *The three principles and duality*
treats [the Hahn–Banach theorem in its analytic and geometric
forms](#sec-hahn-banach),
[the uniform boundedness principle, the open mapping and closed graph theorems,
and complemented subspaces](#sec-baire-principles), and
[the duals of the classical spaces and adjoint operators](#sec-duality).
*Weak topologies* treats
[the weak and weak\* topologies and the theorems of Banach–Alaoglu, Goldstine
and Krein–Šmulian](#sec-weak-topologies),
[reflexivity and the theorems of Eberlein–Šmulian and James](#sec-reflexivity),
[separable spaces and universal spaces](#sec-separability), and
[the Krein–Milman theorem](#sec-extreme-points). *Bases and the classical
spaces* treats [Schauder bases and basic sequences and Enflo's space without a
basis](#sec-schauder-bases),
[unconditional bases and the James space](#sec-unconditional-bases),
[the subspaces and complemented subspaces of $c_0$ and
$\ell^p$](#sec-sequence-spaces-structure), and
[Rosenthal's $\ell^1$ theorem, Tsirelson's space and the work of Gowers and
Maurey](#sec-subspace-structure). *Classes of Banach spaces* treats
[uniformly convex and uniformly smooth spaces and the Milman–Pettis
theorem](#sec-uniform-convexity),
[superreflexivity and Enflo's renorming theorem](#sec-superreflexivity),
[weakly compactly generated and weakly Lindelöf determined spaces and the
Amir–Lindenstrauss theorem](#sec-wcg-wld),
[Asplund spaces and the Radon–Nikodým property](#sec-asplund-rnp), and
[the standard Borel space of separable Banach spaces](#sec-banach-descriptive).

The part uses the Baire category theorem ({prf:ref}`thm-baire-category`) and
the analytic sets and Borel reductions of the part on
[Borel complexity](#sec-about-bc), and its last section continues the study of
[Fréchet and Banach subspaces](#sec-operator-ranges) there. Separable Banach
spaces are Polish groups under addition, as in the part on
[Polish groups](#sec-about-pg), whose open mapping theorem
({prf:ref}`cor-open-mapping`) contains the open mapping theorem for separable
Banach spaces. The part on [C\*-algebras](#sec-about-cs) builds on this part;
[Banach algebras](#sec-banach-algebras) are treated there.

**Conventions.** The scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$.
Brezis works over $\mathbb{R}$ and explains the changes needed for complex
scalars in a separate section (Section 11.4 of {cite}`Brezis2011`); Albiac and
Kalton assume that all Banach spaces are real unless stated otherwise, and note
that almost all their results hold equally for complex scalars (Preface of
{cite}`AlbiacKalton2006`). When the only source cited for a statement treats
real scalars, the statement is asserted here for real scalars; some
statements, such as those on the James space and on Asplund spaces, are
explicitly real. A *subspace* of a normed space is a linear subspace, and
closed subspaces are said to be closed, except in [](#sec-subspace-structure),
where subspaces are closed and infinite-dimensional. An *operator* is a bounded
linear map, $B(X,Y)$ is the space of operators from $X$ to $Y$ and
$B(X)=B(X,X)$, $X^*=B(X,\mathbb{F})$ is the dual space, $B_X$ is the closed
unit ball of $X$, and $X\cong Y$ means that $X$ and $Y$ are isomorphic, that is,
that there is a bijective operator between them with bounded inverse
({prf:ref}`def-equivalent-norms`). The sources write $E$ or $X$ for Banach
spaces and $\langle f,x\rangle$, $\langle x,f\rangle$ or $f(x)$ for the
duality; these are the same notions.

**Status of the seed entries.** The seed entries were drafted with the help of
an AI assistant from the full texts of the cited books and papers, in the
editor's reference library. Every statement and attribution was checked against
the full text of the work cited for it, with the locator given there, and every
bibliographic record against the publisher's record or the publisher's copy of
the edition read. Attributions to authors whose works are not cited directly
are those of the cited works, and say so. The short proofs follow the cited
sources, except for a few short deductions from cited results, which are marked
as such, for instance after {prf:ref}`thm-amir-lindenstrauss`. Before publication (29
November 2026) the statements, proofs, locators and attributions of this part
were checked again by an independent AI-assisted review against the full texts
of the cited works, and the errors it found were corrected. The entries have
not yet been reviewed by the editor or by experts.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```
