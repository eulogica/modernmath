(sec-subspace-structure)=
# Subspaces of general Banach spaces

Does every infinite-dimensional Banach space contain one of the classical spaces $c_0$ or $\ell^p$, an unconditional basic sequence, or a
subspace that splits as a direct sum? Rosenthal's $\ell^1$ theorem gives a sequential test for $\ell^1$, and a space contains a complemented
copy of $\ell^1$ exactly when some bounded operator from it to $\ell^1$ is not compact. The other questions have negative answers, through
Tsirelson's space and the hereditarily indecomposable spaces. Gowers's dichotomy then explains what can be said in general, and it shows
that $\ell^2$ is the only space isomorphic to all its subspaces. On this page a *subspace* is an infinite-dimensional closed subspace.

:::{prf:theorem} Rosenthal's $\ell^1$ theorem
:label: thm-rosenthal-ell1

Every bounded sequence in a Banach space has a subsequence that is either
weakly Cauchy or equivalent to the unit vector basis of $\ell^1$, and the two
alternatives exclude each other. Hence a
Banach space contains no subspace isomorphic to $\ell^1$ if and only if every
bounded sequence in it has a weakly Cauchy subsequence. The theorem holds for real and for complex scalars.
:::

Consequently a weakly sequentially complete space is either reflexive or contains $\ell^1$, and every subspace of a space with the Schur
property contains $\ell^1$. A space with separable dual contains no copy of $\ell^1$; the converse fails for separable spaces, as the James
tree space shows. A separable space contains no copy of $\ell^1$ if and only if every element of its bidual is the weak* limit of a sequence
in the space. The last two statements are given here without proof.

:::{prf:lemma} Non-compact operators into $\ell^1$
:label: lem-noncompact-operators-ell-one

Let $X$ be a Banach space, and let $T\colon X\to\ell^1$ be a bounded operator that is not compact. Then $X$ has a closed subspace that is
isomorphic to $\ell^1$ and complemented in $X$. Conversely, if $X$ has such a subspace, then some bounded operator from $X$ to $\ell^1$ is
not compact.
:::

:::{prf:proof}
Let $B_X$ be the closed unit ball of $X$. The closure of $T(B_X)$ is not compact, so $T(B_X)$ is not totally bounded
({prf:ref}`cor-compact-closure-complete`). Hence there is $\delta>0$ such that finitely many balls of radius $\delta$ never cover $T(B_X)$,
and we can choose $x_1,x_2,\dots$ in $B_X$ one after the other with $\|Tx_n-Tx_m\|\geq\delta$ for $n\neq m$. For each $k$ the $k$-th
coordinates of the vectors $Tx_n$ are bounded by $\|T\|$. By a diagonal argument we may pass to a subsequence and assume that they converge
as $n\to\infty$, for every $k$. Put $z_n=x_{2n}-x_{2n-1}$. Then $\|z_n\|\leq2$, $\|Tz_n\|\geq\delta$, and the $k$-th coordinate of $Tz_n$
tends to $0$ as $n\to\infty$, for every $k$.

The unit vectors form a basis of $\ell^1$ ({prf:ref}`ex-schauder-bases`(1)), and their coordinate functionals are the coordinates. By
{prf:ref}`thm-bessaga-pelczynski-selection` we may pass to a subsequence once more and assume that $Tz_n=Vu_n$ for all $n$, where $V$ is an
invertible operator on $\ell^1$ and $(u_n)$ is a block basic sequence of the unit vectors ({prf:ref}`def-basic-sequence`). Then
$\delta/\|V\|\leq\|u_n\|\leq2\|V^{-1}\|\|T\|$. By {prf:ref}`prop-sequence-space-subspaces`, applied to the normalized block basic sequence
of the vectors $u_n/\|u_n\|$, there is a projection $Q_0$ of norm at most $1$ of $\ell^1$ onto the closed linear span of the $u_n$, and
$\|\sum_na_nu_n\|=\sum_n|a_n|\|u_n\|$ for every $a=(a_n)\in\ell^1$.

Since $\|z_n\|\leq2$, there is a bounded operator $S\colon\ell^1\to X$ with $Sa=\sum_na_nz_n$. It satisfies $TSa=V\bigl(\sum_na_nu_n\bigr)$,
and

$$
\|T\|\,\|Sa\|\geq\|TSa\|\geq\frac{1}{\|V^{-1}\|}\sum_n|a_n|\|u_n\|\geq\frac{\delta}{\|V\|\,\|V^{-1}\|}\,\|a\|
\qquad\text{for }a\in\ell^1.
$$

So $S$ is an isomorphism of $\ell^1$ onto a closed subspace $Y=S(\ell^1)$ of $X$, and $TS$ is an isomorphism of $\ell^1$ onto a closed
subspace $W$ of $\ell^1$. The space $W$ contains all the vectors $Vu_n$, and it is contained in their closed linear span. So it is the image
under $V$ of the closed linear span of the $u_n$, and $Q=VQ_0V^{-1}$ is a bounded projection of $\ell^1$ onto $W$. Let $R\colon W\to\ell^1$
be the inverse of $TS\colon\ell^1\to W$, and put $P=SRQT$. This is a bounded operator on $X$ with values in $Y$. Since $QTS=TS$, we have
$PS=SRTS=S$. So $P$ is the identity on $Y$, and it is a projection of $X$ onto $Y$. By {prf:ref}`prop-complemented-projections` the subspace
$Y$ is complemented in $X$.

Conversely, let $Y$ be a closed subspace of $X$, let $U\colon\ell^1\to Y$ be an isomorphism, and let $P$ be a bounded projection of $X$ onto
$Y$ ({prf:ref}`prop-complemented-projections`). The operator $T=U^{-1}P$ from $X$ to $\ell^1$ maps the bounded sequence of the vectors
$Ue_n$ to the unit vectors $e_n$. Since $\|e_n-e_m\|=2$ for $n\neq m$, no subsequence of $(e_n)$ converges, and $T$ is not compact.
:::

:::{prf:theorem} Tsirelson's space
:label: thm-tsirelson

There is a reflexive Banach space $T$ with an unconditional basis that contains
no subspace isomorphic to $c_0$ or to any $\ell^p$, $1\leq p<\infty$.
There is such a reflexive space in which, moreover, the unit
vectors form an unconditional basis and every infinite-dimensional subspace is
finitely universal: for some $C$, every finite-dimensional normed space is
isomorphic to a subspace of it by an operator $T$ with $\|T\|\|T^{-1}\|\leq C$.
Since a uniformly convex space is not finitely universal, no
infinite-dimensional subspace of this space is isomorphic to a
uniformly convex space. The space $T$ usually called Tsirelson's space is its
dual.
There is also a uniformly convex space with unconditional
basis containing no $\ell^p$.
:::

This answers in the negative the question whether every Banach space contains
a copy of $c_0$ or of some $\ell^p$, as every subspace of $\ell^p$
contains $\ell^p$ ({prf:ref}`prop-sequence-space-subspaces`). By James's $\ell^1$
distortion theorem, a space that contains $\ell^1$ contains almost isometric
copies of it.

:::{prf:definition} Decomposable and homogeneous spaces
:label: def-hereditarily-indecomposable

A Banach space is *decomposable* if it is the direct sum of two
infinite-dimensional closed subspaces with bounded projections, and
*hereditarily indecomposable* if no subspace is decomposable. It is
*homogeneous* if it is isomorphic to all its subspaces.
:::

:::{prf:theorem} Gowers–Maurey theorem
:label: thm-gowers-maurey

There are Banach spaces containing no unconditional basic sequence, and many of them are hereditarily indecomposable. A hereditarily indecomposable space is
not isomorphic to any proper subspace of itself.
:::

:::{prf:theorem} A space not isomorphic to its hyperplanes
:label: thm-gowers-hyperplane

There is an infinite-dimensional Banach space with an unconditional basis that
is not isomorphic to any of its proper subspaces; in particular it is not
isomorphic to its hyperplanes, which answers the hyperplane problem in the
negative. The
companion question, whether every infinite-dimensional space is isomorphic to its
square, is answered in the negative by the James space (see also {prf:ref}`ex-james-space`).
:::

:::{prf:theorem} Gowers's dichotomy
:label: thm-gowers-dichotomy

Every infinite-dimensional Banach space has a subspace that either has an
unconditional basis or is hereditarily indecomposable. A homogeneous space either is isomorphic
to $\ell^2$ or has no unconditional basis. Combined with this
and with {prf:ref}`thm-gowers-maurey`, the dichotomy shows that every homogeneous
Banach space is isomorphic to $\ell^2$.
:::

:::{prf:proof}

*Deduction of the homogeneous space theorem.* Let $X$ be homogeneous and not isomorphic to $\ell^2$. By the statement on homogeneous spaces
in {prf:ref}`thm-gowers-dichotomy`, $X$ and hence each of its subspaces has no unconditional basis, so by the dichotomy some subspace is
hereditarily indecomposable; by homogeneity $X$ is hereditarily indecomposable, and then it is not isomorphic to its proper subspaces
({prf:ref}`thm-gowers-maurey`), contradicting homogeneity.
:::

% history

Banach's book of 1932 asks whether every infinite-dimensional Banach space is isomorphic to its square, whether it is isomorphic to its
hyperplanes, and whether a space that is isomorphic to all its infinite-dimensional closed subspaces is isomorphic to a Hilbert space
{cite:p}`Banach1932`. Gowers recalls the three questions (introduction of {cite}`Gowers1994`), (Section 1 of {cite}`Gowers2002`). The space
that James constructed in 1950 answers the first question {cite:p}`James1950`. The other two stayed open for about sixty years.

In the 1960s the spaces $c_0$ and $\ell^p$ were thought of as the possible building blocks of all Banach spaces; see (Chapter 10 of
{cite}`AlbiacKalton2006`). James showed in 1964 that a space that contains $\ell^1$ contains almost isometric copies of it
{cite:p}`James1964NonSquare`. In 1974 Rosenthal proved {prf:ref}`thm-rosenthal-ell1` for real spaces (Main Theorem of
{cite}`Rosenthal1974`), with the consequences for weakly sequentially complete spaces and for spaces with the Schur property (consequences I
and II of the Main Theorem of {cite}`Rosenthal1974`), and Dor extended it to complex scalars {cite:p}`Dor1975`. James found a separable
space with non-separable dual that contains no copy of $\ell^1$, the James tree space {cite:p}`James1974Tree`; see (Remark 10.2.3 of
{cite}`AlbiacKalton2006`). Odell and Rosenthal described the separable spaces without $\ell^1$ by weak* limits in the bidual
{cite:p}`OdellRosenthal1975`, (Theorem 10.2.4 of {cite}`AlbiacKalton2006`).

Complemented copies of $\ell^1$ were found earlier. Bessaga and Pełczyński proved in 1958 that a Banach space has a complemented subspace
isomorphic to $\ell^1$ if its dual contains a subspace isomorphic to $c_0$ (Theorem 4 of {cite}`BessagaPelczynski1958`). In the proof that
Diestel gives, a copy of $c_0$ in the dual defines an operator into $\ell^1$, and the selection principle is applied to the images of a
bounded sequence (Chapter V, Theorem 10, pp. 48–49 of {cite}`Diestel1984`). Oikhberg, Taylor, Tradacete, and Troitsky find the complemented
copy in the same way from an operator into a space $L^1(\mu)$ that is not weakly compact (p. 4468 of {cite}`OikhbergEtAl2026`). The proof of
{prf:ref}`lem-noncompact-operators-ell-one` is a variant of these arguments.

In 1974 Tsirelson constructed the first Banach space that contains neither $c_0$ nor any $\ell^p$ {cite:p}`Tsirelson1974`, so that these
spaces are not the building blocks. Figiel and Johnson then described its dual, which is now called Tsirelson's space, and obtained a
uniformly convex space with the same property {cite:p}`FigielJohnson1974`.

Whether every Banach space contains an unconditional basic sequence is a problem in a paper of Bessaga and Pełczyński of 1958, the earliest
reference that Gowers and Maurey knew {cite:p}`BessagaPelczynski1958Absolute`. In the summer of 1991 Gowers, and shortly afterwards Maurey
independently, found a space that contains none, starting from a construction of Schlumprecht {cite:p}`Schlumprecht1991`, and published it
together {cite:p}`GowersMaurey1993`. W. B. Johnson observed that this space is hereditarily indecomposable, which is a strong negative
answer to a question of Lindenstrauss, whether every infinite-dimensional space is decomposable. Gowers modified the construction to obtain
the space of {prf:ref}`thm-gowers-hyperplane`, with an unconditional basis {cite:p}`Gowers1994`; the original space was then shown to solve
the hyperplane problem as well (introduction of {cite}`GowersMaurey1993`). Gowers announced the dichotomy in 1996 {cite:p}`Gowers1996` and
published the proof, by an infinite Ramsey theorem, in 2002 {cite:p}`Gowers2002`. With the theorem of Komorowski and Tomczak-Jaegermann of
1995 on homogeneous spaces {cite:p}`KomorowskiTomczakJaegermann1995`, (Corollary 1.2 of {cite}`Gowers2002`) it settled the last of Banach's
three questions.

The text follows Chapter 10 of the book of Albiac and Kalton {cite:p}`AlbiacKalton2006`, where the $\ell^1$ distortion theorem is (Theorem
10.3.1 of {cite}`AlbiacKalton2006`), and the introduction of Gowers's paper {cite:p}`Gowers2002`.
