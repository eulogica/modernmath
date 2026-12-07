(sec-wedderburn-artin)=
# Semisimple rings and the Wedderburn–Artin theorem

A ring is semisimple when it is semisimple as a module over itself; then all
its modules are semisimple. The Wedderburn–Artin theorem classifies these
rings completely: they are the finite products of matrix rings over division
rings. Lam presents this classification as one of the earliest complete
classification theorems of abstract algebra and the cornerstone of
noncommutative ring theory (p. 1 of {cite}`Lam2001`). Simple rings with a
minimal left ideal are matrix rings over division rings, by a short argument
of Rieffel; simple rings in general can be far from artinian.

:::{prf:definition} Semisimple ring
:label: def-semisimple-ring

A ring $R$ is *left semisimple* if the left regular module ${}_RR$ is
semisimple, and *right semisimple* if $R_R$ is
(Theorem 2.5 of {cite}`Lam2001`). A ring is *semisimple* if it is left
semisimple; for the equivalence of the two notions, see also
{prf:ref}`cor-left-right-semisimple`.
:::

:::{prf:theorem}
:label: thm-semisimple-ring

For a ring $R$ the following are equivalent
(Theorems 2.5, 2.8 and 2.9 of {cite}`Lam2001`):

1. $R$ is left semisimple;
1. every left $R$-module is semisimple;
1. every cyclic left $R$-module is semisimple;
1. every short exact sequence of left $R$-modules splits;
1. every left $R$-module is projective;
1. every cyclic left $R$-module is projective;
1. every left $R$-module is injective.
:::

:::{prf:proof}
If ${}_RR$ is semisimple, every cyclic module $Rm$ is a quotient of ${}_RR$ and so
semisimple, and every module is the sum of its cyclic submodules, hence of
simple submodules, hence semisimple by {prf:ref}`prop-semisimple-module`;
so (1), (2) and (3) are equivalent, and (2) and (4) are equivalent by the
definitions. A module is projective if and only if every surjection onto it
splits, and injective if and only if every injection from it splits, which
gives (4)$\Rightarrow$(5), (6), (7). If every cyclic module $R/\mathfrak{A}$
is projective, the sequence $0\to\mathfrak{A}\to R\to R/\mathfrak{A}\to0$ splits
for every left ideal $\mathfrak{A}$, so ${}_RR$ is semisimple; and if every
module is injective, every short exact sequence splits
(Theorems 2.5, 2.8 and 2.9, and Proposition 2.7 of {cite}`Lam2001`).
:::

:::{prf:corollary}
:label: cor-semisimple-chain

A left semisimple ring $R$ is the direct sum of finitely many minimal left
ideals, and it is left noetherian and left artinian (Corollary 2.6 and
p. 27 of {cite}`Lam2001`).
:::

:::{prf:proof}
Write ${}_RR=\bigoplus_{i\in I}\mathfrak{A}_i$ with minimal left ideals
$\mathfrak{A}_i$. The identity $1$ has only finitely many non-zero components,
and every element of $R$ is a multiple of $1$, so $I$ is finite. The chain of
partial sums is then a composition series of ${}_RR$, so ${}_RR$ is noetherian and
artinian by {prf:ref}`prop-chain-conditions`
(p. 27 of {cite}`Lam2001`).
:::

:::{prf:lemma}
:label: lem-matrix-ideals

Let $R$ be a ring. Every ideal of the matrix ring $M_n(R)$ has the form
$M_n(\mathfrak{A})$ for a unique ideal $\mathfrak{A}$ of $R$; in particular
$M_n(R)$ is simple if $R$ is (Theorem 3.1 of {cite}`Lam2001`).
:::

:::{prf:proof}
Let $E_{ij}$ be the matrix units. For a matrix $M=(m_{ij})$ one has
$E_{ij}ME_{kl}=m_{jk}E_{il}$. If $I$ is an ideal of $M_n(R)$ and
$\mathfrak{A}$ is the set of $(1,1)$-entries of its elements, this identity
shows that every entry of every element of $I$ lies in $\mathfrak{A}$, and
that $aE_{il}\in I$ for every $a\in\mathfrak{A}$ and all $i,l$; hence
$I=M_n(\mathfrak{A})$ (Theorem 3.1 of {cite}`Lam2001`).
:::

:::{prf:proposition}
:label: prop-matrix-division-ring

Let $D$ be a division ring and $R=M_n(D)$, and let $V=D^n$ be the column
space, a left $R$-module and a right $D$-vector space
(Theorem 3.3 of {cite}`Lam2001`).

1. $R$ is simple, left semisimple, left artinian and left noetherian.
1. $V$ is, up to isomorphism, the only simple left $R$-module; it is
   faithful, and ${}_RR\cong V^n$.
1. The endomorphism ring $\mathrm{End}({}_RV)$, acting on the right of $V$,
   is isomorphic to $D$, acting by right scalar multiplication.
:::

:::{prf:proof}
$R$ is simple by {prf:ref}`lem-matrix-ideals`, and its left ideals are
$D$-subspaces of the $n^2$-dimensional space $R$, so they satisfy both chain
conditions. The left ideal of matrices vanishing outside the $i$-th column is
isomorphic to $V$, and $R$ is the direct sum of these $n$ left ideals; $V$ is
simple since $Rv=V$ for every $v\neq0$. A simple module is a quotient of
${}_RR$, hence isomorphic to $V$ by the Jordan–Hölder theorem. An
endomorphism of ${}_RV$ commutes with all matrices and is the right
multiplication by an element of $D$ (Theorem 3.3 of {cite}`Lam2001`).
:::

:::{prf:theorem} Wedderburn–Artin theorem
:label: thm-wedderburn-artin

Every left semisimple ring $R$ is isomorphic to a finite product
$$
M_{n_1}(D_1)\times\dots\times M_{n_r}(D_r)
$$
of matrix rings over division rings. The number $r$ is unique, and so are the
pairs $(n_1,D_1),\dots,(n_r,D_r)$, up to a permutation and isomorphisms of the
$D_i$; and $R$ has exactly $r$ isomorphism classes of simple left modules
(Theorem 3.5 of {cite}`Lam2001`). Lam attributes the structure theory to
J. H. M. Wedderburn (1907), for finite-dimensional algebras, and to E. Artin
(1927), for rings with the descending chain condition (p. 30 of {cite}`Lam2001`).
:::

:::{prf:proof}
Write ${}_RR\cong n_1V_1\oplus\dots\oplus n_rV_r$ with pairwise non-isomorphic
simple modules $V_i$ ({prf:ref}`cor-semisimple-chain`); every simple
module is a quotient of ${}_RR$ and so isomorphic to some $V_i$. Put
$D_i=\mathrm{End}({}_RV_i)$, a division ring by Schur's lemma. Since there are
no non-zero homomorphisms between $V_i$ and $V_j$ for $i\neq j$,
$$
R\cong\mathrm{End}({}_RR)\cong\mathrm{End}(n_1V_1)\times\dots\times
\mathrm{End}(n_rV_r)\cong M_{n_1}(D_1)\times\dots\times M_{n_r}(D_r).
$$
Uniqueness follows from the Jordan–Hölder theorem applied to ${}_RR$ and from
{prf:ref}`prop-matrix-division-ring`, which recovers $D_i$ as the
endomorphism ring of the simple module of the $i$-th factor
(Theorem 3.5 of {cite}`Lam2001`).
:::

:::{prf:corollary}
:label: cor-left-right-semisimple

A ring is left semisimple if and only if it is right semisimple
(Corollary 3.7 of {cite}`Lam2001`): the products of matrix rings over division
rings are semisimple on both sides.
:::

:::{prf:remark}
:label: rem-simple-components

The factors $M_{n_i}(D_i)$ in the Wedderburn–Artin theorem correspond to
ideals $B_1,\dots,B_r$ of $R$ with $R=B_1\oplus\dots\oplus B_r$, and these
ideals are uniquely determined, not only up to isomorphism: they are the
minimal ideals of $R$, called its *simple components* or
*Wedderburn components*, and $B_i$ is the sum of the minimal left ideals
of $R$ isomorphic to a given one (Lemma 3.8 and pp. 35–36 of {cite}`Lam2001`).
:::

:::{prf:theorem}
:label: thm-simple-artinian

For a simple ring $R$ the following are equivalent
(Theorem 3.10 of {cite}`Lam2001`):

1. $R$ is left artinian;
1. $R$ is semisimple;
1. $R$ has a minimal left ideal;
1. $R\cong M_n(D)$ for a natural number $n$ and a division ring $D$.

Then $n$ and $D$ are unique up to isomorphism, and $R$ is also right artinian
and noetherian on both sides (Corollary 3.13 and p. 37 of {cite}`Lam2001`). Such
rings are called *simple artinian*.
:::

:::{prf:theorem} Rieffel
:label: thm-rieffel

Let $R$ be a simple ring, $\mathfrak{A}$ a non-zero left ideal of $R$ and
$D=\mathrm{End}({}_R\mathfrak{A})$, acting on the right of $\mathfrak{A}$. Then
the map $f$ sending $r\in R$ to the left multiplication by $r$ is an
isomorphism of $R$ onto $\mathrm{End}(\mathfrak{A}_D)$
(Theorem 3.11 of {cite}`Lam2001`). Lam gives the proof of M. Rieffel and notes
that the property is sometimes called the *double centraliser property*
of $\mathfrak{A}$ (pp. 37–38 of {cite}`Lam2001`).
:::

:::{prf:proof}
Since $R$ is simple, $f$ is injective. Put $E=\mathrm{End}(\mathfrak{A}_D)$.
Right multiplication by an element of $\mathfrak{A}$ is in $D$, so
$h(ra)=h(r)a$ for $h\in E$ and $r,a\in\mathfrak{A}$; that is,
$h\cdot f(r)=f(h(r))$, and $Ef(\mathfrak{A})\subseteq f(\mathfrak{A})$. As $R$
is simple, $\mathfrak{A}R=R$, so $f(R)=f(\mathfrak{A})f(R)$ and
$Ef(R)\subseteq f(\mathfrak{A})f(R)=f(R)$. Thus $f(R)$ is a left ideal of $E$
containing the identity, and $f(R)=E$ (Theorem 3.11 of {cite}`Lam2001`).
:::

:::{prf:corollary} Wedderburn's theorem
:label: cor-wedderburn-algebras

Let $k$ be a field and $R$ a finite-dimensional semisimple $k$-algebra. Then
$R\cong M_{n_1}(D_1)\times\dots\times M_{n_r}(D_r)$ for finite-dimensional
division $k$-algebras $D_i$, and if $k$ is algebraically closed, then
$R\cong M_{n_1}(k)\times\dots\times M_{n_r}(k)$ (pp. 38–39 of {cite}`Lam2001`).
Lam calls the first statement Wedderburn's theorem, the case treated in
Wedderburn's paper of 1907, and notes that for $k=\mathbb{C}$ the second goes
back to T. Molien (p. 39 of {cite}`Lam2001`).
:::

:::{prf:proof}
A finite-dimensional algebra is left artinian, and each $D_i$, the
endomorphism ring of a simple module, is a finite-dimensional $k$-algebra
(p. 38 of {cite}`Lam2001`). If $k$ is algebraically closed and $d\in D_i$, then
$k[d]$ is a commutative finite-dimensional subalgebra without zero divisors,
hence a finite field extension of $k$, so $d\in k$ and $D_i=k$.
:::

:::{prf:remark}
:label: rem-finite-dimensional-cstar

For C*-algebras the analogue is {prf:ref}`thm-finite-dimensional`: every
finite-dimensional C*-algebra is $*$-isomorphic to a direct sum of full matrix
algebras $M_{n_1}\oplus\dots\oplus M_{n_k}$.
:::

:::{prf:example}
:label: ex-semisimple-operator

A commutative ring is semisimple if and only if it is a finite product of
fields (p. 39 of {cite}`Lam2001`). If $T$ is a linear operator on a
finite-dimensional vector space over a field $k$ with minimal polynomial
$m=m_1^{e_1}\cdots m_r^{e_r}$, where the $m_i$ are distinct irreducible
polynomials, then $k[T]\cong\prod_ik[x]/(m_i^{e_i})$, so $k[T]$ is semisimple
if and only if all $e_i=1$ ((3.14) of {cite}`Lam2001`). Lam relates this to the
semisimple operators of linear algebra, those for which every invariant
subspace has an invariant complement (p. 39 of {cite}`Lam2001`).
:::

:::{prf:example}
:label: ex-non-artinian-simple

Simple rings need not be artinian. Let $D$ be a division ring and embed
$M_{2^i}(D)$ in $M_{2^{i+1}}(D)$ by $M\mapsto\begin{pmatrix}M&0\\0&M
\end{pmatrix}$; the union $R$ of the chain $D=M_1(D)\subseteq M_2(D)\subseteq
M_4(D)\subseteq\cdots$ is a simple ring that is not left artinian
(p. 40 of {cite}`Lam2001`). The *Weyl algebra* $A_1(k)$ over a ring $k$ is
the ring generated over $k$ by $x$ and $y$ with the relation $xy-yx=1$
(Example 1.3(c) of {cite}`Lam2001`); if $k$ is a simple ring of characteristic
zero (resp. a domain of characteristic zero), then $A_1(k)$ is a simple ring
(resp. a domain) that is not artinian, while in characteristic $p>0$ the
element $x^p$ commutes with $x$ and $y$, so that $A_1(k)x^p$ is an ideal other
than $0$ and $A_1(k)$ (Corollary 3.17 and p. 43 of {cite}`Lam2001`). For
$D=\mathbb{C}$ the embeddings of the first example are unital
$*$-homomorphisms, hence isometric for the operator norms, and the completion
of the union is a UHF algebra ({prf:ref}`def-af-algebra`); UHF algebras
are simple C*-algebras, without closed ideals other than $0$ and the whole
algebra ({prf:ref}`cor-uhf-simple`).
:::

:::{prf:definition} Von Neumann regular ring
:label: def-von-neumann-regular

A ring $R$ is *von Neumann regular* if for every $a\in R$ there is
$x\in R$ with $a=axa$; equivalently, every principal left ideal of $R$ is
generated by an idempotent (Theorem 4.23 of {cite}`Lam2001`). Lam attributes the
notion to J. von Neumann, around 1935, in connection with continuous
geometry and operator algebras (p. 61 of {cite}`Lam2001`).
:::

:::{prf:proposition}
:label: prop-semisimple-regular

Every semisimple ring is von Neumann regular (Corollary 4.24 of {cite}`Lam2001`).
:::

:::{prf:proof}
In a semisimple ring the principal left ideal $Ra$ is a direct summand of
${}_RR$, so $Ra=Re$ for an idempotent $e$. Write $e=xa$ and $a=ye$; then
$axa=ye\cdot e=ye=a$ (Theorem 4.23 and Corollary 4.24 of {cite}`Lam2001`).
:::
