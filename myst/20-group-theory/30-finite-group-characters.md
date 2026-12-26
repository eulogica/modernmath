(sec-finite-group-characters)=
# Characters of finite groups

The character of a finite-dimensional complex representation of a finite group records the trace of each group element.
Its values alone determine whether the representation is irreducible.

For example, let $S_3$ permute the three basis vectors of $\mathbb C^3$
({prf:ref}`def-permutation-and-regular-representations`). Each diagonal entry of the matrix of a permutation is $1$ if
it fixes the corresponding letter and $0$ otherwise. The character therefore takes the values $3$, $1$, and $0$ on the identity,
the transpositions, and the three-cycles, respectively.

This page contains the following statements.

* {prf:ref}`def-finite-group-representation-character` defines the character and its degree.
* {prf:ref}`prop-representation-character-basic-properties` shows that characters are constant on conjugacy classes and invariant under isomorphism.
* {prf:ref}`prop-characters-of-representation-operations` computes the characters of tensor products, duals, and spaces of linear maps.
* {prf:ref}`prop-finite-group-character-values-integral` shows that character values are algebraic integers.
* {prf:ref}`lem-average-character-invariants` computes the dimension of the invariant subspace by averaging the character.
* {prf:ref}`prop-character-inner-product-intertwiner-dimension` expresses the dimension of the space of intertwiners as an inner product of characters.
* {prf:ref}`thm-orthogonality-of-irreducible-characters` gives the orthogonality relations for irreducible characters.
* {prf:ref}`lem-irreducible-representation-endomorphism-dimension` tests irreducibility by the dimension of the endomorphism algebra.
* {prf:ref}`cor-irreducibility-character-norm-one` tests irreducibility by the norm of the character.

:::{prf:definition} Character of a representation
:label: def-finite-group-representation-character

Let $V$ be a finite-dimensional complex representation of a finite group $G$. Its *character* is the function

$$
\chi_V\colon G\longrightarrow\mathbb C,\qquad \chi_V(g)=\operatorname{tr}\rho_V(g),
$$
where $\rho_V(g)$ is the operator $v\mapsto gv$. Its *degree* is $\dim_{\mathbb C}V$.
The representation $V$ is *irreducible* if $V\ne0$ and its only subrepresentations are $0$ and $V$.
We call the character of an irreducible representation an *irreducible character*.
:::

For a finite abelian group the characters of {prf:ref}`def-finite-abelian-character` are precisely the characters of
degree one. Indeed, a one-dimensional action is multiplication by a nonzero scalar for each group element, and these scalars
form a homomorphism to $\mathbb C^\times$. Conversely, each such homomorphism acts on $\mathbb C$ by multiplication.

:::{prf:proposition} Invariance and degree of a character
:label: prop-representation-character-basic-properties

Let $V$ and $W$ be finite-dimensional complex representations of a finite group $G$. If $V$ and $W$ are isomorphic,
then $\chi_V=\chi_W$. The character $\chi_V$ is constant on conjugacy classes, and $\chi_V(1)=\dim_{\mathbb C}V$.
:::

:::{prf:proof}

For an isomorphism $T\colon V\to W$ we have $\rho_W(g)=T\rho_V(g)T^{-1}$. Also,
$\rho_V(hgh^{-1})=\rho_V(h)\rho_V(g)\rho_V(h)^{-1}$. In both cases the traces agree by
{prf:ref}`prop-trace-of-a-product`. Finally, $\rho_V(1)$ is the identity, with every diagonal entry equal to $1$.
:::

:::{prf:proposition} Characters of tensor products, duals, and spaces of linear maps
:label: prop-characters-of-representation-operations

Let $V$ and $W$ be finite-dimensional complex representations of a finite group $G$. With the diagonal action on the
tensor product and the action $(gT)(v)=gT(g^{-1}v)$ on the space of linear maps, we have for $g\in G$

$$
\begin{aligned}
\chi_{V\otimes_{\mathbb C}W}(g)&=\chi_V(g)\chi_W(g),\\
\chi_{V^*}(g)&=\chi_V(g^{-1}),\\
\chi_{\operatorname{Hom}_{\mathbb C}(V,W)}(g)&=\chi_V(g^{-1})\chi_W(g).
\end{aligned}
$$
:::

:::{prf:proof}

The trace of $\rho_V(g)\otimes\rho_W(g)$ is the product of the traces by {prf:ref}`prop-kronecker-product`(2).
Let $(a_{ij})$ be the matrix of $\rho_V(g^{-1})$ in a basis $(v_i)$. The basis dual to $(v_i)$ consists of the coordinate
functionals $f_i(\sum_j c_jv_j)=c_i$. Hence
$(gf_i)(v_j)=f_i(g^{-1}v_j)=a_{ij}$. Thus the dual action of $g$ has the transposed matrix and the same trace.
By {prf:ref}`prop-representation-dual-tensor-hom` and {prf:ref}`prop-representation-character-basic-properties`,
the character of the space of linear maps is that of $V^*\otimes_{\mathbb C}W$. The first two formulas now give the third.
:::

:::{prf:proposition} Integrality of character values
:label: prop-finite-group-character-values-integral

Let $V$ be a finite-dimensional complex representation of a finite group $G$. For every $g\in G$ the value
$\chi_V(g)$ is an algebraic integer, that is, it is integral over $\mathbb Z$.
:::

:::{prf:proof}

Let $m$ be the order of $g$. Over $\mathbb C$ the characteristic polynomial of $\rho_V(g)$ splits by
{prf:ref}`thm-fundamental-theorem-algebra`. By {prf:ref}`thm-triangularisable-endomorphisms` we can therefore
take an upper triangular matrix $A$ for this operator. In a product of two upper triangular matrices only the
product of their respective $i$th diagonal entries contributes to the $i$th diagonal entry.
Since $A^m=I$, each diagonal entry of $A$ is a root of the monic integer polynomial $t^m-1$.
The sum of the diagonal entries is integral over $\mathbb Z$ by {prf:ref}`cor-integral-closure-is-a-ring`(2).
For $V=0$ the sum is empty and equals zero.
:::

:::{prf:lemma} Character average and invariant dimension
:label: lem-average-character-invariants

For a finite-dimensional complex representation $V$ of a finite group $G$,

$$
\frac{1}{|G|}\sum_{g\in G}\chi_V(g)=\dim_{\mathbb C} V^G.
$$
:::

:::{prf:proof}

By linearity of the sum of the diagonal entries, the left side is the trace of the averaging projection $P_V$ of
{prf:ref}`prop-finite-group-invariant-projection`. Each $v\in V$ is the sum of $P_V(v)\in V^G$ and
$v-P_V(v)\in\ker P_V$. The intersection is zero since $P_V$ fixes every invariant vector. In a basis formed from bases
of these two summands, $P_V$ has an identity block on $V^G$ and a zero block on $\ker P_V$. Its trace is therefore $\dim_{\mathbb C}V^G$.
:::

:::{prf:proposition} Character inner product and intertwiner dimension
:label: prop-character-inner-product-intertwiner-dimension

Let $G$ be a finite group. On the *class functions*, the complex functions on $G$ constant on conjugacy classes,
use the inner product

$$
\langle f,h\rangle_G=\frac{1}{|G|}\sum_{g\in G}f(g)\overline{h(g)}.
$$
For finite-dimensional complex representations $V$ and $W$ of $G$,

$$
\langle\chi_W,\chi_V\rangle_G=\dim_{\mathbb C}\operatorname{Hom}_G(V,W).
$$
:::

:::{prf:proof}

The form is linear in the first variable and conjugate symmetric, and $\langle f,f\rangle_G$ is the average of $|f(g)|^2$,
which is positive for $f\ne0$. Fix $g\in G$ of order $m$. By {prf:ref}`thm-fundamental-theorem-algebra`
and {prf:ref}`thm-triangularisable-endomorphisms`, $\rho_V(g)$ has an upper triangular matrix $A$. Its powers have
the corresponding powers of the diagonal entries on the diagonal. Thus $A^m=I$ makes these entries roots of unity,
and the diagonal entries of $A^{-1}=A^{m-1}$ are their complex conjugates. Taking traces gives
$\chi_V(g^{-1})=\overline{\chi_V(g)}$.
It follows from {prf:ref}`prop-characters-of-representation-operations` that $\langle\chi_W,\chi_V\rangle_G$ is the
average of the character of $\operatorname{Hom}_{\mathbb C}(V,W)$. By {prf:ref}`lem-average-character-invariants`
it is the dimension of the invariant subspace, which is $\operatorname{Hom}_G(V,W)$ by {prf:ref}`prop-invariants-coinvariants`(1).
:::

:::{prf:theorem} Orthogonality of irreducible characters
:label: thm-orthogonality-of-irreducible-characters

Let $V$ and $W$ be irreducible finite-dimensional complex representations of a finite group $G$. Then

$$
\langle\chi_W,\chi_V\rangle_G=
\begin{cases}
1&\text{if }V\cong W,\\
0&\text{otherwise.}
\end{cases}
$$
:::

:::{prf:proof}

By {prf:ref}`prop-character-inner-product-intertwiner-dimension` we need the dimension of the space of intertwiners.
Any nonzero intertwiner $V\to W$ has zero kernel and image $W$ by {prf:ref}`prop-intertwiner-kernel-image` and
irreducibility. Thus it is an isomorphism. If $V$ and $W$ are not isomorphic, the intertwiner space is therefore zero.

If $V$ and $W$ are isomorphic, composition with a fixed isomorphism $W\to V$ identifies the intertwiner space with
$\operatorname{End}_G(V)=\operatorname{Hom}_G(V,V)$. The module $V$ over $\mathbb CG$ is simple by
{prf:ref}`prop-subrepresentations-group-algebra`, so this endomorphism algebra is a division ring by
{prf:ref}`thm-schur`. Every $T\in\operatorname{End}_G(V)$ has a complex eigenvalue $\lambda$, since $V$ is nonzero and
finite-dimensional ({prf:ref}`thm-fundamental-theorem-algebra` and {prf:ref}`thm-eigenvalues-as-zeros`(2)).
The intertwiner $T-\lambda I$ is not invertible, so it is zero. Thus the identity is a basis of $\operatorname{End}_G(V)$.
:::

For a finite abelian group, taking $V$ to be the trivial one-dimensional representation and $W$ one-dimensional
gives the first sum in {prf:ref}`thm-character-orthogonality` after multiplication by $|G|$.

:::{prf:lemma} Irreducibility and endomorphism dimension
:label: lem-irreducible-representation-endomorphism-dimension

Let $V$ be a finite-dimensional complex representation of a finite group $G$. Then $V$ is irreducible if and only if
$\dim_{\mathbb C}\operatorname{End}_G(V)=1$, where $\operatorname{End}_G(V)=\operatorname{Hom}_G(V,V)$.
:::

:::{prf:proof}

For irreducible $V$ the dimension is $\langle\chi_V,\chi_V\rangle_G=1$ by
{prf:ref}`prop-character-inner-product-intertwiner-dimension` and {prf:ref}`thm-orthogonality-of-irreducible-characters`.
For $V=0$ the dimension is zero. If $V$ is nonzero and reducible, choose a nonzero proper subrepresentation $U$.
By {prf:ref}`thm-maschke` the group algebra $\mathbb CG$ is semisimple, since $\mathbb C$ has characteristic zero.
Thus $V$ is a semisimple module by {prf:ref}`thm-semisimple-ring`. By {prf:ref}`prop-subrepresentations-group-algebra`
and {prf:ref}`def-semisimple-module`, $U$ has a complementary subrepresentation $U'$.
Both projections in $V=U\oplus U'$ commute with the action because each summand is stable. Restricting a linear relation
between the projections first to $U$ and then to $U'$ shows that both coefficients vanish, since both summands are nonzero.
The dimension is therefore at least two.
:::

:::{prf:corollary} The character criterion for irreducibility
:label: cor-irreducibility-character-norm-one

Let $V$ be a finite-dimensional complex representation of a finite group $G$. It is irreducible if and only if its
character has norm one, that is, if and only if

$$
\langle\chi_V,\chi_V\rangle_G=\frac{1}{|G|}\sum_{g\in G}|\chi_V(g)|^2=1.
$$
:::

:::{prf:proof}

By {prf:ref}`prop-character-inner-product-intertwiner-dimension` the squared norm is
$\dim_{\mathbb C}\operatorname{End}_G(V)$. Apply {prf:ref}`lem-irreducible-representation-endomorphism-dimension`.
:::

For example, in the permutation representation of $S_3$ on $\mathbb C^3$ the plane $U$ of vectors with coordinate sum zero
is stable and complementary to the line of constant vectors. Indeed, subtracting the mean of the three coordinates from each
coordinate gives a vector in $U$, and a constant vector in $U$ is zero. In a basis adapted to this decomposition, the trace
is the sum of the traces on the two summands. The line contributes $1$ everywhere, so $\chi_U$ has values $2$, $0$, and $-1$
on the identity, the three transpositions, and the two three-cycles, respectively. Its squared norm is
$(4+3\cdot0+2\cdot1)/6=1$. Thus $U$ is irreducible by {prf:ref}`cor-irreducibility-character-norm-one`.

% history

In 1896 Frobenius extended the notion of a character from abelian groups to arbitrary finite groups.
He wrote that a problem about groups and determinants put to him by Dedekind had led him to this generalisation
(pp. 985–986 of {cite}`Frobenius1896Charaktere`). His examples include the character table of the alternating group on four letters
(Section 8, p. 1011 of {cite}`Frobenius1896Charaktere`).

In 1905 Schur defined the character of a representation by its traces. He expressed its values as sums of roots of
unity and observed that inversion in the group gives complex conjugation of the character values
(Section 5, pp. 423–424 of {cite}`Schur1905`). His formulas (IX) and (XII) give the two cases of
{prf:ref}`thm-orthogonality-of-irreducible-characters` with the sums taken over the group before division by its order
(Section 5, p. 425 of {cite}`Schur1905`).

The proof by averaging on the space of linear maps follows Etingof, Golberg, Hensel, Liu, Schwendner, Vaintrob,
and Yudovina (Sections 4.2, 4.4, and 4.5, pp. 63 and 67–68 of {cite}`EtingofEtAl2011`).
They deduce the norm criterion for irreducibility immediately after Theorem 4.5.1
(p. 68 of {cite}`EtingofEtAl2011`). The argument with complementary projections uses complete reducibility and
Schur's lemma (Corollary 2.3.10 and proof of Theorem 4.1.1 of {cite}`EtingofEtAl2011`).

% formalisation-note

The character formulas and orthogonality relations are formalised in Mathlib in
`Mathlib/RepresentationTheory/Character.lean` by Antoine Labelle. The two criteria for irreducibility are in
`Mathlib/RepresentationTheory/FinGroupCharZero.lean` by Sophie Morel. Both files use the value of the character
at $g^{-1}$ in the character sums. The identification of this value with the complex conjugate of the value at $g$,
the verification of the inner product on class functions, and the example of $S_3$ lie outside these links.
