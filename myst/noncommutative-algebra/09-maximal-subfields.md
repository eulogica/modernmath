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
over its centre $Z(D)$, and *centrally infinite* otherwise
(Definition 14.1 of {cite}`Lam2001`). For a subset $S\subseteq D$, the
*centraliser* $C_D(S)=\{d\in D:ds=sd\text{ for all }s\in S\}$ is a
division subring containing $Z(D)$ (p. 203 of {cite}`Lam2001`). A *maximal
subfield* of $D$ is a subfield contained in no larger subfield of $D$
(p. 241 of {cite}`Lam2001`).
:::

:::{prf:example}
:label: ex-twisted-laurent

Let $k$ be a field, $\sigma$ an automorphism of $k$ and $k_0$ its fixed
field. The ring $D=k((x,\sigma))$ of formal Laurent series
$\sum_{i\geq n}a_ix^i$ with $a_i\in k$, multiplied by the rule
$xa=\sigma(a)x$, is a division ring. Its centre is $k_0$ if $\sigma$ has
infinite order, and $k_0((x^s))$ if $\sigma$ has finite order $s$, in which
case $\dim_{Z(D)}D=s^2$; so $D$ is centrally finite if and only if $\sigma$
has finite order (Proposition 14.2 of {cite}`Lam2001`). Lam attributes the
construction to Hilbert (1899), who took $k=\mathbb{Q}(t)$ and $\sigma(t)=2t$;
it gave the first example of a centrally infinite division ring
(pp. 217–218 of {cite}`Lam2001`).
:::

:::{prf:theorem}
:label: thm-tensor-division

Let $D$ and $D'$ be algebras over a field $F$ with $F=Z(D)$, and
$R=D\otimes_FD'$. Then the centraliser of $D=D\otimes1$ in $R$ is
$D'=1\otimes D'$, and $Z(R)=Z(D')$. If $D$ and $D'$ are division algebras,
then $R$ is a simple $F$-algebra, which is artinian if $\dim_FD'<\infty$
(Theorem 15.1 of {cite}`Lam2001`).
:::

:::{prf:proof}
Write an element of $R$ as $\sum_ic_i\otimes d_i'$ with $c_i\in D$ and an
$F$-basis $(d_i')$ of $D'$. If it commutes with $D\otimes1$, then each $c_i$
commutes with $D$, so $c_i\in F$ and the element lies in $1\otimes D'$; this
gives the centraliser and the centre. If $D$ and $D'$ are division algebras
and $z=\sum_{j=1}^md_j\otimes d_j'$, with distinct basis elements $d_j'$, is a
non-zero element of an ideal with $m$ minimal, one may take $d_1=1$; then
$dz-zd$ is shorter for $d\in D$, so it vanishes and all $d_j\in F$, so
$z\in1\otimes D'$ is invertible. If
$\dim_FD'<\infty$, then $R$ is a finite-dimensional left $D$-vector space,
and its left ideals are subspaces (Theorem 15.1 of {cite}`Lam2001`).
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
C_D(L)=K,\qquad \dim_FD=(\dim_FK)(\dim_FL)
$$
(Theorems 15.3 and 15.4 of {cite}`Lam2001`). Lam notes that the last two equations
are often called the double centraliser theorem, and that $C_D(C_D(K))=K$
may fail when $\dim_FK$ is infinite (p. 241 of {cite}`Lam2001`).
:::

:::{prf:proof}
An endomorphism of ${}_RD$ commutes with left multiplications, so it is a right
multiplication by some $c\in D$, and it commutes with right multiplication by
$K$, so $c\in L$; $D$ is simple because it is already simple over $D$, and
faithful because $R$ is simple by {prf:ref}`thm-tensor-division`, which
also shows that $R$ is artinian if $\dim_FK<\infty$; and if $R$ is artinian,
then $\dim D_L<\infty$ by {prf:ref}`thm-primitive-structure`. If
$r=\dim D_L$ is finite, $R\to\mathrm{End}(D_L)\cong M_r(L)$ is onto by
{prf:ref}`cor-density-finite`, so $R\cong M_r(L)$, ${}_RR\cong r\cdot{}_RD$
and $\dim_FK=\dim({}_DR)=r$; and $\dim_FD=\dim(D_L)\dim_FL$. If $b\in C_D(L)$,
right multiplication by $b$ is in
$\mathrm{End}(D_L)$, hence is given by some $y\in R$ commuting with
$D\otimes1$; so $y=1\otimes a^{\mathrm{op}}$ with $a\in K$ by
{prf:ref}`thm-tensor-division`, and $b=a$
(Theorems 15.3 and 15.4 of {cite}`Lam2001`).
:::

:::{prf:corollary}
:label: cor-centrally-finite-tensor

A division ring $D$ with centre $F$ is centrally finite if and only if
$D\otimes_FD^{\mathrm{op}}$ is artinian, and if $n=\dim_FD<\infty$, then
$D\otimes_FD^{\mathrm{op}}\cong\mathrm{End}(D_F)\cong M_n(F)$
(Corollary 15.5 of {cite}`Lam2001`).
:::

:::{prf:theorem}
:label: thm-maximal-subfields

A subfield $K$ of a division ring $D$ is a maximal subfield if and only if
$C_D(K)=K$, and then $K$ contains the centre $F$ of $D$
(Proposition 15.7 of {cite}`Lam2001`). For a maximal subfield $K$, the following
are equivalent: $\dim_FK<\infty$; $D$ is centrally finite; $D\otimes_FK$ is
artinian. In that case $\dim_FD=r^2$ with $r=\dim_FK$, and a subfield
$E\supseteq F$ of $D$ is maximal if and only if $\dim_FE=\sqrt{\dim_FD}$
(Theorem 15.8 of {cite}`Lam2001`). If $D$ is centrally finite, it has a maximal
subfield that is separable over $F$ (Theorem 15.12 of {cite}`Lam2001`), a
consequence of a theorem that Lam attributes to Noether, for centrally
finite division algebras, and to Jacobson, in general
(Theorem 15.11 and p. 243 of {cite}`Lam2001`).
:::

:::{prf:proof}
If $K$ is a maximal subfield and $c\in C_D(K)$, then $K(c)$ is a subfield
containing $K$, so $c\in K$; this applies to the elements $c$ of the centre.
Conversely, every subfield containing $K$ lies in $C_D(K)$, so $K$ is maximal
if $C_D(K)=K$. For a maximal subfield $C_D(K)=K$ and $K^{\mathrm{op}}=K$, so
{prf:ref}`thm-double-centraliser` with $L=K$ gives
$\dim_FD=(\dim_FK)^2$ (Proposition 15.7 and Theorem 15.8 of {cite}`Lam2001`).
:::
