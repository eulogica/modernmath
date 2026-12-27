(sec-maximal-subfields)=
# Tensor products and maximal subfields

A division ring is an algebra over its centre, a field, and tensor products
over the centre behave well: the tensor product of a division ring with a
division algebra over its centre is simple. Applied with the density theorem
to the action of $D\otimes K^{\mathrm{op}}$ on $D$, this gives the double
centraliser theorem for division subrings of finite dimension over the
centre, and the fact that a division ring of finite dimension over its centre
has square dimension, the square of the degree of a maximal subfield.

:::{prf:definition} Centrally finite division ring
:label: def-centrally-finite

A division ring $D$ is *centrally finite* if it is finite-dimensional
over its centre $Z(D)$, and *centrally infinite* otherwise. For a subset $S\subseteq D$, the
*centraliser* $C_D(S)=\{d\in D:ds=sd\text{ for all }s\in S\}$ is a
division subring containing $Z(D)$. A *maximal
subfield* of $D$ is a subfield contained in no larger subfield of $D$.
:::

:::{prf:example}
:label: ex-twisted-laurent

Let $k$ be a field, $\sigma$ an automorphism of $k$, and $k_0$ its fixed
field. The ring $D=k((x,\sigma))$ of formal Laurent series
$\sum_{i\geq n}a_ix^i$ with $a_i\in k$, multiplied by the rule
$xa=\sigma(a)x$, is a division ring. Its centre is $k_0$ if $\sigma$ has
infinite order, and $k_0((x^s))$ if $\sigma$ has finite order $s$, in which
case $\dim_{Z(D)}D=s^2$; so $D$ is centrally finite if and only if $\sigma$
has finite order. With $k=\mathbb{Q}(t)$ and $\sigma(t)=2t$, for instance, $D$ is centrally infinite.
:::

:::{prf:theorem}
:label: thm-tensor-division

Let $D$ and $D'$ be algebras over a field $F$ with $F=Z(D)$, and
$R=D\otimes_FD'$ ({prf:ref}`def-tensor-product-of-algebras`). Then the centraliser of $D=D\otimes1$ in $R$ is
$D'=1\otimes D'$, and $Z(R)=Z(D')$. If $D$ and $D'$ are division algebras,
then $R$ is a simple $F$-algebra, which is artinian if $\dim_FD'<\infty$.
:::

:::{prf:proof}
Write an element of $R$ as $\sum_ic_i\otimes d_i'$ with $c_i\in D$ and an
$F$-basis $(d_i')$ of $D'$ ({prf:ref}`thm-tensor-product-free-modules`(1),
with the factors exchanged). If it commutes with $D\otimes1$, then each $c_i$
commutes with $D$, so $c_i\in F$ and the element lies in $1\otimes D'$; this
gives the centraliser and the centre. If $D$ and $D'$ are division algebras
and $z=\sum_{j=1}^md_j\otimes d_j'$, with distinct basis elements $d_j'$, is a
non-zero element of an ideal with $m$ minimal, one may take $d_1=1$; then
$dz-zd$ is shorter for $d\in D$, so it vanishes and all $d_j\in F$, so
$z\in1\otimes D'$ is invertible. If
$\dim_FD'<\infty$, then $R$ is a finite-dimensional left $D$-vector space,
and its left ideals are subspaces.
:::

:::{prf:theorem} Double centraliser theorem
:label: thm-double-centraliser

Let $D$ be a division ring with centre $F$, $K$ a division subring of $D$
containing $F$, and $L=C_D(K)$. Then $D$ is a faithful simple module over
$R=D\otimes_FK^{\mathrm{op}}$, by $(d\otimes a^{\mathrm{op}})(v)=dva$, with
$\mathrm{End}({}_RD)\cong L$, so $R$ acts densely on $D_L$. The following are
equivalent: $\dim_FK<\infty$; $\dim D_L<\infty$; $R$ is artinian. In that
case, with $r=\dim D_L$,
$$
\dim_FK=r,\qquad D\otimes_FK^{\mathrm{op}}\cong M_r(L),
$$

$$
C_D(L)=K,\qquad \dim_FD=(\dim_FK)(\dim_FL).
$$

The name of the theorem is often given to the last two equations alone. The equation $C_D(C_D(K))=K$
may fail when $\dim_FK$ is infinite.
:::

:::{prf:proof}
An endomorphism of ${}_RD$ commutes with left multiplications, so it is a right
multiplication by some $c\in D$, and it commutes with right multiplication by
$K$, so $c\in L$; $D$ is simple because it is already simple over $D$, and
faithful because $R$ is simple by {prf:ref}`thm-tensor-division`, which
also shows that $R$ is artinian if $\dim_FK<\infty$; and if $R$ is artinian,
then $\dim D_L<\infty$ by {prf:ref}`thm-primitive-structure`. If
$r=\dim D_L$ is finite, $R\to\mathrm{End}(D_L)\cong M_r(L)$ is onto by
{prf:ref}`cor-density-finite`, so $R\cong M_r(L)$, ${}_RR\cong r\cdot{}_RD$,
and $\dim_FK=\dim({}_DR)=r$; and $\dim_FD=\dim(D_L)\dim_FL$. If $b\in C_D(L)$,
right multiplication by $b$ is in
$\mathrm{End}(D_L)$, hence is given by some $y\in R$ commuting with
$D\otimes1$; so $y=1\otimes a^{\mathrm{op}}$ with $a\in K$ by
{prf:ref}`thm-tensor-division`, and $b=a$.
:::

:::{prf:corollary}
:label: cor-centrally-finite-tensor

A division ring $D$ with centre $F$ is centrally finite if and only if
$D\otimes_FD^{\mathrm{op}}$ is artinian, and if $n=\dim_FD<\infty$, then
$D\otimes_FD^{\mathrm{op}}\cong\mathrm{End}(D_F)\cong M_n(F)$.
:::

:::{prf:theorem}
:label: thm-maximal-subfields

A subfield $K$ of a division ring $D$ is a maximal subfield if and only if
$C_D(K)=K$, and then $K$ contains the centre $F$ of $D$. For a maximal subfield $K$, the following
are equivalent: $\dim_FK<\infty$; $D$ is centrally finite; $D\otimes_FK$ is
artinian. In that case $\dim_FD=r^2$ with $r=\dim_FK$, and a subfield
$E\supseteq F$ of $D$ is maximal if and only if $\dim_FE=\sqrt{\dim_FD}$. If $D$ is centrally finite, it has a maximal
subfield that is separable over $F$.
:::

:::{prf:proof}
If $K$ is a maximal subfield and $c\in C_D(K)$, then $K(c)$ is a subfield
containing $K$, so $c\in K$; this applies to the elements $c$ of the centre.
Conversely, every subfield containing $K$ lies in $C_D(K)$, so $K$ is maximal
if $C_D(K)=K$. For a maximal subfield $C_D(K)=K$ and $K^{\mathrm{op}}=K$, so
{prf:ref}`thm-double-centraliser` with $L=K$ gives
$\dim_FD=(\dim_FK)^2$.
:::

% history

The division rings of {prf:ref}`ex-twisted-laurent` go back to Hilbert, who took
$k=\mathbb{Q}(t)$ and $\sigma(t)=2t$ in the Foundations of geometry of 1899, which needed
systems of numbers without the commutative law of multiplication {cite:p}`Hilbert1899`. By Lam's
account this was the first division ring of infinite dimension over its centre (pp. 217–218 of
{cite}`Lam2001`).

The maximal subfields entered the theory through the representations of groups and algebras. In
1929 Brauer studied the algebraic fields in which an irreducible representation of a simple
algebra can be written, and showed that they are isomorphic to maximal subfields of the matrix
algebras over the associated division algebra {cite:p}`Brauer1929`. In 1933 Noether founded the
theory of simple algebras on the representations of a commutative field in a division ring,
instead of those of the algebra over commutative fields {cite:p}`Noether1933`. The modules
studied are those over the product of a field $K$ with the opposite of a division ring $D$; this
is the method by which {prf:ref}`thm-double-centraliser` is proved here, and it needs no
assumption on the characteristic. From it Noether derived a Galois theory of simple algebras, a
correspondence between the simple subalgebras and certain groups of automorphisms, and the
theory of splitting fields. Brauer generalised a theorem of this theory in 1932: in an algebra
of finite dimension that is simple with centre $F$, the centraliser of a simple subalgebra is
simple, and the dimensions multiply as in {prf:ref}`thm-double-centraliser`
{cite:p}`Brauer1932`. That the dimension of a division ring over its centre is a square was
already proved by Skolem in 1927 {cite:p}`Skolem1927`. Köthe studied the division rings of
infinite dimension over their centre in 1931 {cite:p}`Koethe1931`.

That a division algebra of finite dimension over its centre can have maximal subfields that are
inseparable over the centre was shown by an example of Köthe in 1932, together with the
existence of a separable one, the last statement of {prf:ref}`thm-maximal-subfields`
{cite:p}`Koethe1932`. Noether gave a shorter proof in the paper of 1933. The theorem from which
it is derived in Lam's book, that a non-commutative division algebra which is algebraic over a
field contains elements outside that field which are separable over it, is attributed there to
Noether for centrally finite division algebras and to Jacobson in general (Theorem 15.11 and p.
243 of {cite}`Lam2001`); Jacobson studied algebraic algebras in 1945
{cite:p}`Jacobson1945Algebraic`.

The text follows Sections 14 and 15 of Lam's book {cite:p}`Lam2001`.
