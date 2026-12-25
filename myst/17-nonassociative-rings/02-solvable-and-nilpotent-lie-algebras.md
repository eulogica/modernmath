(sec-solvable-lie-algebras)=
# Solvable and nilpotent Lie algebras

A Lie algebra $L$ is solvable if the series $L$, $[L,L]$, $[[L,L],[L,L]]$, … reaches $0$ after finitely many steps, and nilpotent if the
series $L$, $[L,L]$, $[L,[L,L]]$, … does. The upper triangular matrices form a solvable Lie algebra, and the upper triangular matrices with
zero diagonal form a nilpotent one. Engel's theorem and Lie's theorem show that these examples are typical: a Lie algebra of nilpotent matrices
over a field is upper triangular with zero diagonal in a suitable basis, and a solvable Lie algebra of complex matrices is upper triangular in a
suitable basis.

This page contains the following statements.

* {prf:ref}`def-lie-derived-series` and {prf:ref}`prop-lie-solvable-permanence`: solvable Lie algebras.
* {prf:ref}`def-lie-radical` and {prf:ref}`prop-lie-radical`: the radical.
* {prf:ref}`def-lie-lower-central-series` and {prf:ref}`prop-lie-nilpotent`: nilpotent modules and nilpotent Lie algebras.
* {prf:ref}`ex-triangular-lie-algebras`: triangular matrices.
* {prf:ref}`lem-ad-nilpotent`, {prf:ref}`lem-engel-step`, {prf:ref}`thm-engel`, {prf:ref}`cor-engel-ad`, and
  {prf:ref}`cor-engel-flag`: Engel's theorem.
* {prf:ref}`ex-lie-infinite-sum`: a Lie algebra of infinite dimension that is equal to its radical and is not solvable.
* {prf:ref}`lem-lie-weight-invariance`, {prf:ref}`thm-lie`, {prf:ref}`cor-lie-flag`, and
  {prf:ref}`cor-lie-derived-nilpotent`: Lie's theorem.
* {prf:ref}`ex-lie-characteristic-p`: the failure of Lie's theorem in positive characteristic.

**Conventions.** As on [](#sec-lie-algebras), $R$ is a commutative ring with $1$, and $K$ is a field. For a module $M$ over a Lie
algebra $L$ and $x_1,\dots,x_k\in L$ we write $x_1x_2\cdots x_km$ for $x_1(x_2(\cdots(x_km)))$, and $x^km$ if all $x_i$ are equal to $x$. An element
$x$ of $L$ *acts nilpotently* on $M$ if $x^kM=0$ for some $k$.

:::{prf:definition} Solvable Lie algebras
:label: def-lie-derived-series

The *derived series* of a Lie algebra $L$ over $R$ is defined by
$$
L^{(0)}=L,\qquad L^{(k+1)}=[L^{(k)},L^{(k)}]\quad(k\geq0).
$$
By {prf:ref}`prop-lie-ideal-bracket`(2) it is a decreasing sequence of ideals of $L$. The Lie algebra $L$ is *solvable* if $L^{(k)}=0$ for some
$k$. For an ideal $I$ of $L$ the terms $I^{(k)}$ are ideals of $L$ as well, by the same proposition. We call $I$ solvable if the Lie algebra $I$
is solvable.
:::

:::{prf:proposition} Permanence of solvability
:label: prop-lie-solvable-permanence

Let $L$ be a Lie algebra over $R$.

1. If $L$ is solvable, then every subalgebra of $L$ and every homomorphic image of $L$ is solvable.
1. If $I$ is an ideal of $L$ such that $I$ and $L/I$ are solvable, then $L$ is solvable.
1. If $I$ and $J$ are solvable ideals of $L$, then the ideal $I+J$ is solvable.
1. Every non-zero solvable ideal $I$ of $L$ satisfies $[I,I]\neq I$, and it contains a non-zero ideal of $L$ that is abelian.
1. Let $S$ be a commutative $R$-algebra. If $L$ is solvable, then $L_S=S\otimes_RL$ is solvable. The converse holds if $S$ is
   *faithfully flat* over $R$, that is, if $S\otimes_R-$ takes injective maps of $R$-modules to injective maps, and $S\otimes_RM=0$ only if $M=0$. For
   example, this is the case if $R$ is a field and $S\neq0$.
:::

:::{prf:proof}
For a subalgebra $H$ of $L$ we have $H^{(k)}\subseteq L^{(k)}$, and for a surjective homomorphism $f\colon L\to L'$ we have
$f(L^{(k)})=L'^{(k)}$ by {prf:ref}`prop-lie-ideal-bracket`(4). This gives (1). In (2), if $(L/I)^{(k)}=0$, then $L^{(k)}\subseteq I$, and if
moreover $I^{(l)}=0$, then $L^{(k+l)}\subseteq I^{(l)}=0$. In (3) the composite $J\to I+J\to(I+J)/I$ is a surjective homomorphism, so $(I+J)/I$ is solvable by (1).
Then $I+J$ is solvable by (2). In (4), if $[I,I]=I$, then $I^{(k)}=I\neq0$ for all $k$. Let $k$ be the largest number with
$I^{(k)}\neq0$. Then $I^{(k)}$ is an ideal of $L$, and $[I^{(k)},I^{(k)}]=0$. For (5), {prf:ref}`prop-lie-base-change`(3) shows by induction that $(L_S)^{(k)}$ is the
image of $S\otimes_RL^{(k)}$ in $L_S$. So it is $0$ if $L^{(k)}=0$. If $S$ is faithfully flat, then the map $S\otimes_RL^{(k)}\to L_S$ is injective,
and $S\otimes_RL^{(k)}=0$ implies that $L^{(k)}=0$.
:::

:::{prf:definition} Radical
:label: def-lie-radical

The *radical* $\operatorname{rad}L$ of a Lie algebra $L$ over $R$ is the sum of all solvable ideals of $L$. It is an ideal of $L$.
:::

:::{prf:proposition} The radical is the largest solvable ideal
:label: prop-lie-radical

Let $L$ be a Lie algebra over $R$ that is noetherian as an $R$-module, for example a Lie algebra of finite dimension over a field.

1. An ideal of $L$ is solvable if and only if it is contained in $\operatorname{rad}L$. In particular $\operatorname{rad}L$ is the largest solvable
   ideal of $L$, and $L$ is solvable if and only if $\operatorname{rad}L=L$.
1. $\operatorname{rad}(L/\operatorname{rad}L)=0$.
:::

:::{prf:proof}
The set of solvable ideals of $L$ contains $0$, so it has a maximal element $J$ because $L$ is noetherian. If $I$ is a solvable ideal, then $I+J$
is solvable by {prf:ref}`prop-lie-solvable-permanence`(3), so $I+J=J$ and $I\subseteq J$. Hence $J=\operatorname{rad}L$. Conversely, an ideal contained in
$J$ is solvable by {prf:ref}`prop-lie-solvable-permanence`(1). This proves (1). By {prf:ref}`prop-lie-quotient`(3) a solvable ideal of $L/J$ has the form
$I/J$ with an ideal $I\supseteq J$ of $L$. By {prf:ref}`prop-lie-solvable-permanence`(2) the ideal $I$ is solvable, so $I=J$.
:::

:::{prf:definition} Nilpotent modules and Lie algebras
:label: def-lie-lower-central-series

Let $M$ be a module over a Lie algebra $L$. The *lower central series* of $M$ is the decreasing sequence of $L$-submodules
$$
L^0M=M,\qquad L^{k+1}M=L(L^kM)\quad(k\geq0),
$$
where $L(L^kM)$ is the submodule spanned by all $xm$ with $x\in L$ and $m\in L^kM$, as in {prf:ref}`prop-lie-ideal-bracket`. The module $M$ is
*nilpotent* if $L^kM=0$ for some $k$. For the adjoint module $M=L$ we write $C^k(L)$ for $L^kM$, so that $C^0(L)=L$ and
$C^{k+1}(L)=[L,C^k(L)]$. The Lie algebra $L$ is *nilpotent* if $C^k(L)=0$ for some $k$.
:::

:::{prf:proposition} Properties of nilpotent modules and Lie algebras
:label: prop-lie-nilpotent

Let $L$ be a Lie algebra over $R$, and let $M$ be an $L$-module.

1. $L^kM$ is spanned by the elements $x_1x_2\cdots x_km$ with $x_1,\dots,x_k\in L$ and $m\in M$. So $M$ is nilpotent if and only if there is
   a number $k$ with $x_1x_2\cdots x_kM=0$ for all $x_1,\dots,x_k\in L$. In this case every element of $L$ acts nilpotently on $M$.
1. If $M$ is nilpotent, then the submodules and the quotients of $M$ are nilpotent.
1. If $N$ is a submodule of $M$ such that $N\subseteq M^L$ and $M/N$ is nilpotent, then $M$ is nilpotent. In particular, if $L/I$ is nilpotent for an ideal
   $I\subseteq Z(L)$, then $L$ is nilpotent.
1. If $M\neq0$ is nilpotent, then $M^L\neq0$. In particular, every non-zero nilpotent Lie algebra has a non-zero centre.
1. If $L$ is nilpotent, then every subalgebra of $L$ and every homomorphic image of $L$ is nilpotent.
1. $L^{(k)}\subseteq C^k(L)$ for all $k$. So every nilpotent Lie algebra is solvable.
:::

:::{prf:proof}
The first claim of (1) follows by induction on $k$, and the others are special cases. For a submodule $N$ of $M$ we have $L^kN\subseteq L^kM$, and
$L^k(M/N)$ is the image of $L^kM$. This gives (2), and it shows that $L^k(M/N)=0$ implies $L^kM\subseteq N$. If moreover $LN=0$, then
$L^{k+1}M=0$, which is (3). In the case $M=L$ the submodule $M^L$ is $Z(L)$, and if $L/I$ is a nilpotent Lie algebra, then it is a nilpotent $L$-module.
For (4), let $k\geq1$ be the smallest number with $L^kM=0$. Then $0\neq L^{k-1}M\subseteq M^L$. For a subalgebra $S$ of $L$ we have
$C^k(S)\subseteq C^k(L)$, and for a surjective homomorphism $f$ of Lie algebras {prf:ref}`prop-lie-ideal-bracket`(4) gives
$f(C^k(L))=C^k(f(L))$. This is (5). Finally $L^{(k)}\subseteq C^k(L)$ implies that $L^{(k+1)}\subseteq[L,C^k(L)]=C^{k+1}(L)$, and (6) follows by induction.
:::

:::{prf:example} Triangular matrices
:label: ex-triangular-lie-algebras

Let $R\neq0$ and $n\geq1$. For $r\geq0$ let $N_r$ be the module of all $n\times n$ matrices over $R$ whose entry in row $i$ and column $j$ is $0$ if $j-i<r$. It has the basis
of all matrices $E_{ij}$ with $j-i\geq r$. Then $N_0=\mathfrak{t}_n(R)$, $N_1=\mathfrak{n}_n(R)$, $N_n=0$, and $N_rN_s\subseteq N_{r+s}$, because
$E_{ij}E_{jl}=E_{il}$ and all other products of matrix units are $0$.

1. $\mathfrak{n}_n(R)$ is nilpotent, since $C^k(\mathfrak{n}_n(R))\subseteq N_{k+1}$ by induction. The module $R^n$ over $\mathfrak{n}_n(R)$ is nilpotent, since
   $N_1^n\subseteq N_n=0$.
1. $\mathfrak{t}_n(R)$ is solvable, since $[\mathfrak{t}_n(R),\mathfrak{t}_n(R)]\subseteq\mathfrak{n}_n(R)$.
1. If $n\geq2$, then $\mathfrak{t}_n(R)$ is not nilpotent, because $[E_{11},E_{12}]=E_{12}$ lies in $C^k(\mathfrak{t}_n(R))$ for all $k$.
1. The elements $x=E_{11}$ and $y=E_{12}$ of $\mathfrak{t}_2(R)$ span a Lie algebra $L$ with $[x,y]=y$. It is not nilpotent, although the ideal
   $Ry$ and the quotient $L/Ry$ are abelian. So the analogue of {prf:ref}`prop-lie-solvable-permanence`(2) for nilpotent Lie algebras is false.
:::

:::{prf:lemma} Commutators with a nilpotent element
:label: lem-ad-nilpotent

1. Let $A$ be an associative algebra over $R$, and let $a\in A$ with $a^n=0$ and $n\geq1$. Then $(\operatorname{ad}a)^{2n-1}=0$ on $A$.
1. Let $M$ be a faithful module over a Lie algebra $L$. If $x\in L$ acts nilpotently on $M$, then $\operatorname{ad}x$ is a nilpotent endomorphism of $L$.
:::

:::{prf:proof}
Let $l$ and $r$ be the maps $b\mapsto ab$ and $b\mapsto ba$ of $A$. They commute, $l^n=r^n=0$, and $\operatorname{ad}a=l-r$. In the binomial expansion of
$(l-r)^{2n-1}$ every term contains $l^i r^j$ with $i+j=2n-1$, so $i\geq n$ or $j\geq n$, and the term is $0$. This is (1). In (2) the representation
$\rho\colon L\to\mathfrak{gl}(M)$ is injective by {prf:ref}`prop-lie-representation`(1), and $\rho((\operatorname{ad}x)^ky)=(\operatorname{ad}\rho(x))^k\rho(y)$. This is
$0$ for all $y\in L$ if $k$ is large, by (1).
:::

:::{prf:lemma} Adding one nilpotent element
:label: lem-engel-step

Let $L$ be a Lie algebra over $R$, let $I$ be an ideal of $L$, and let $x\in L$ with $L=Rx+I$. Let $M$ be an $L$-module that is nilpotent as an $I$-module, and
suppose that $x$ acts nilpotently on $M$. Then $M$ is a nilpotent $L$-module.
:::

:::{prf:proof}
Let $x^nM=0$, and let $M_j=I^jM$ be the terms of the lower central series of the $I$-module $M$. By {prf:ref}`prop-lie-ideal-bracket`(1) they are
$L$-submodules, and $M_k=0$ for some $k$. The ideal $I$ acts as $0$ on $M_j/M_{j+1}$. So if $y_i=r_ix+z_i$ with $r_i\in R$ and $z_i\in I$ for $i=1,\dots,n$, then
$y_1\cdots y_n$ acts on $M_j/M_{j+1}$ as $r_1\cdots r_nx^n=0$. Hence $L^nM_j\subseteq M_{j+1}$, and $L^{nk}M=0$.
:::

:::{prf:theorem} Engel's theorem
:label: thm-engel

Let $L$ be a Lie algebra over $R$, and let $M$ be an $L$-module. Suppose that $L$ or $M$ is noetherian as an $R$-module. Then $M$ is nilpotent if and
only if every element of $L$ acts nilpotently on $M$.
:::

:::{prf:proof}
One direction is {prf:ref}`prop-lie-nilpotent`(1). Suppose that every element of $L$ acts nilpotently on $M$. We may replace $L$ by its image in
$\mathfrak{gl}(M)$, so let $L$ be a subalgebra of $\mathfrak{gl}(M)$. It is a noetherian $R$-module. This is clear if the original $L$ is
noetherian. If $M$ is noetherian, then $M$ is generated by finitely many elements $m_1,\dots,m_s$, and the map
$\operatorname{End}_R(M)\to M^s$, $f\mapsto(f(m_1),\dots,f(m_s))$, is linear and injective, so $\operatorname{End}_R(M)$ is noetherian by
{prf:ref}`prop-chain-conditions`.

Consider the subalgebras $S$ of $L$ for which $M$ is a nilpotent $S$-module. The subalgebra $0$ is one of them. Since $L$ is noetherian, there is
a maximal such $S$. We show that $S=L$. Suppose that $S\neq L$. By {prf:ref}`prop-lie-nilpotent`(1) there is $k\geq1$ such that $s_1\cdots s_k=0$ in
$\operatorname{End}_R(M)$ for all $s_1,\dots,s_k\in S$. The Lie algebra $S$ acts on $L$ by $\operatorname{ad}$. For
$s_1,\dots,s_{2k-1}\in S$ and $y\in L$ the element
$$
[s_1,[s_2,\dots,[s_{2k-1},y]\dots]]
$$
is a sum of terms $\pm ayb$, where $a$ and $b$ are products of elements $s_i$ with $2k-1$ factors in total. So $a$ or $b$ has at least $k$ factors, and the
term is $0$. Hence $L$ is a nilpotent $S$-module. Its submodule $S$ gives the nilpotent $S$-module $L/S$, which is not $0$. By
{prf:ref}`prop-lie-nilpotent`(4) there is $x\in L$ with $x\notin S$ and $[s,x]\in S$ for all $s\in S$. Then $T=Rx+S$ is a subalgebra of $L$, and $S$ is
an ideal of $T$. By {prf:ref}`lem-engel-step` the $T$-module $M$ is nilpotent. This contradicts the choice of $S$.
:::

:::{prf:corollary} Engel's theorem for Lie algebras
:label: cor-engel-ad

Let $L$ be a Lie algebra over $R$ that is noetherian as an $R$-module.

1. $L$ is nilpotent if and only if $\operatorname{ad}x$ is nilpotent for every $x\in L$.
1. If there is a faithful $L$-module on which every element of $L$ acts nilpotently, then $L$ is nilpotent.
:::

:::{prf:proof}
{prf:ref}`thm-engel` for the adjoint module is (1). By {prf:ref}`lem-ad-nilpotent`(2) the hypothesis of (2) implies that
$\operatorname{ad}x$ is nilpotent for all $x\in L$.
:::

:::{prf:example} A Lie algebra that is equal to its radical and is not solvable
:label: ex-lie-infinite-sum

Let $L=\bigoplus_{n\geq1}\mathfrak{n}_n(K)$, a direct sum of nilpotent Lie algebras ({prf:ref}`prop-lie-direct-sum`). An element $x$ of $L$ has
only finitely many non-zero components, so $\operatorname{ad}x$ is nilpotent. Every summand $\mathfrak{n}_n(K)$ is a solvable ideal of $L$, so $\operatorname{rad}L=L$. But $L$
is not solvable. For we have $E_{ij}\in\mathfrak{n}_n(K)^{(k)}$ if $j-i=2^k$. This holds for $k=0$, and if $j-i=2^{k+1}$, then
$E_{ij}=[E_{il},E_{lj}]$ with $l=i+2^k$. So $\mathfrak{n}_n(K)^{(k)}\neq0$ for $n>2^k$, and $L^{(k)}\neq0$ for all $k$. By
{prf:ref}`prop-lie-nilpotent`(6) the Lie algebra $L$ is not nilpotent either. Hence the hypothesis that $L$ is
noetherian cannot be omitted in {prf:ref}`prop-lie-radical`(1) and in {prf:ref}`cor-engel-ad`(1), nor can the hypothesis of
{prf:ref}`thm-engel` that $L$ or $M$ is noetherian.
:::

:::{prf:corollary} Lie algebras of nilpotent matrices
:label: cor-engel-flag

Let $V$ be a vector space of finite dimension $n$ over $K$, and let $L$ be a subalgebra of $\mathfrak{gl}(V)$ whose elements are nilpotent
endomorphisms. Then $V$ has a basis in which all elements of $L$ have upper triangular matrices with zero diagonal. In particular the product of any
$n$ elements of $L$ is $0$. If $V\neq0$, there is $v\neq0$ in $V$ with $xv=0$ for all $x\in L$.
:::

:::{prf:proof}
By {prf:ref}`thm-engel` the $L$-module $V$ is nilpotent. So if $V\neq0$, then $V^L\neq0$ by {prf:ref}`prop-lie-nilpotent`(4), which gives $v$. We
put $v_1=v$. By induction on $n$ the quotient $V/Kv_1$ has a basis of the desired form, consisting of the images of $v_2,\dots,v_n$. Then
$xv_i\in Kv_1+\dots+Kv_{i-1}$ for all $x\in L$ and all $i$. The product of $n$ such matrices is $0$ by {prf:ref}`ex-triangular-lie-algebras`.
:::

:::{prf:lemma} Common eigenvectors of an ideal
:label: lem-lie-weight-invariance

Let $L$ be a Lie algebra over $K$, let $I$ be an ideal of $L$, let $V$ be an $L$-module of finite dimension over $K$, and let $\lambda\colon I\to K$ be a linear
form. Suppose that the characteristic of $K$ is $0$ or larger than $\dim V$, and that the subspace
$$
W=\{v\in V:yv=\lambda(y)v\text{ for all }y\in I\}
$$
is not $0$. Then $\lambda([x,y])=0$ for all $x\in L$ and $y\in I$, and $W$ is an $L$-submodule of $V$.
:::

:::{prf:proof}
Let $x\in L$, and let $w\in W$ with $w\neq0$. Let $n\geq1$ be the largest number such that $w,xw,\dots,x^{n-1}w$ are linearly independent, and let $U$ be the
span of these vectors. Then $xU\subseteq U$. Let $U_i$ be the span of $w,xw,\dots,x^{i-1}w$ for $0\leq i\leq n$. We claim that
$$
y(x^iw)\in\lambda(y)x^iw+U_i\qquad\text{for all }y\in I\text{ and }0\leq i<n.
$$
This is clear for $i=0$. If it holds for $i$, and $i+1<n$, then
$$
y(x^{i+1}w)=x(y(x^iw))+[y,x](x^iw).
$$
The first summand lies in $\lambda(y)x^{i+1}w+xU_i$, and $xU_i\subseteq U_{i+1}$. The second summand lies in $U_{i+1}$, because $[y,x]\in I$. This proves
the claim. So $U$ is stable under $I$, and every $y\in I$ acts on $U$ by an upper triangular matrix with all diagonal entries equal to $\lambda(y)$. Hence it has the
trace $n\lambda(y)$ on $U$. For $y\in I$ the element $[x,y]$ of $I$ acts on $U$ as the commutator of two endomorphisms of $U$, so its trace is $0$ by
{prf:ref}`prop-trace-of-a-product`. Thus $n\lambda([x,y])=0$. Since $1\leq n\leq\dim V$, the number $n$ is invertible in $K$, and $\lambda([x,y])=0$. It follows that
$$
y(xw)=x(yw)+[y,x]w=\lambda(y)xw-\lambda([x,y])w=\lambda(y)xw\qquad\text{for all }y\in I,
$$
that is, $xw\in W$.
:::

:::{prf:theorem} Lie's theorem
:label: thm-lie

Let $K$ be a field of characteristic $0$, let $L$ be a solvable Lie algebra over $K$, and let $V\neq0$ be an $L$-module of finite dimension over $K$. Suppose that for
every $x\in L$ the characteristic polynomial of $x$ on $V$ is a product of linear factors over $K$. This holds if $K$ is algebraically closed. Then there are a vector
$v\neq0$ in $V$ and a linear form $\lambda\colon L\to K$ with
$$
xv=\lambda(x)v\qquad\text{for all }x\in L.
$$
:::

:::{prf:proof}
The image of $L$ in $\mathfrak{gl}(V)$ is solvable by {prf:ref}`prop-lie-solvable-permanence`(1), and a linear form on the image gives one on $L$. So we may
assume that $L\subseteq\mathfrak{gl}(V)$. Then $L$ has finite dimension, and we argue by induction on $\dim L$. The case $L=0$ is clear. If $L\neq0$, then $[L,L]\neq L$ by
{prf:ref}`prop-lie-solvable-permanence`(4). Let $I$ be a subspace of codimension $1$ in $L$ that contains $[L,L]$. It is an ideal of $L$, and it is solvable.
By induction there is a linear form $\lambda$ on $I$ for which the space $W$ of {prf:ref}`lem-lie-weight-invariance` is not $0$, and $W$ is an $L$-submodule by this
lemma. Let $x\in L$ with $x\notin I$. The characteristic polynomial of $x$ on $W$ divides that on $V$ by {prf:ref}`prop-characteristic-polynomial`(4), so it is a product
of linear factors, and $x$ has an eigenvector $v\in W$ by {prf:ref}`thm-eigenvalues-as-zeros`(1).
Since $L=Kx+I$, the vector $v$ is an eigenvector of every element of $L$, and its eigenvalue depends linearly on the element.
:::

:::{prf:corollary} Triangular form of solvable Lie algebras
:label: cor-lie-flag

Let $K$ be an algebraically closed field of characteristic $0$, let $L$ be a solvable Lie algebra over $K$, and let $V$ be an $L$-module of finite dimension $n$ over $K$.

1. There are $L$-submodules $0=V_0\subset V_1\subset\dots\subset V_n=V$ with $\dim V_i=i$. So there is a basis of $V$ in which every element of $L$ acts by an upper
   triangular matrix.
1. If $V$ is irreducible, then $\dim V=1$.
1. $V$ is a nilpotent $[L,L]$-module. In particular every element of $[L,L]$ acts nilpotently on $V$.
:::

:::{prf:proof}
If $V\neq0$, then {prf:ref}`thm-lie` gives a submodule $V_1$ of dimension $1$. By induction on $n$ the module $V/V_1$ has a chain of submodules as in (1), and their
inverse images in $V$ complete the chain. For (2) take $V_1=V$. In a basis as in (1) the elements of $[L,L]$ act by matrices in
$[\mathfrak{t}_n(K),\mathfrak{t}_n(K)]\subseteq\mathfrak{n}_n(K)$, and $K^n$ is a nilpotent $\mathfrak{n}_n(K)$-module by
{prf:ref}`ex-triangular-lie-algebras`(1).
:::

:::{prf:corollary} Solvability and the derived ideal
:label: cor-lie-derived-nilpotent

Let $L$ be a Lie algebra of finite dimension over a field $K$ of characteristic $0$. Then $L$ is solvable if and only if $[L,L]$ is nilpotent.
:::

:::{prf:proof}
Let $[L,L]$ be nilpotent. Then $[L,L]$ is solvable by {prf:ref}`prop-lie-nilpotent`(6), and $L/[L,L]$ is abelian, so $L$ is solvable by
{prf:ref}`prop-lie-solvable-permanence`(2). Conversely let $L$ be solvable, and let $\overline K$ be an algebraic closure of $K$
({prf:ref}`thm-algebraic-closure-existence`). Then $L'=\overline K\otimes_KL$ is solvable by {prf:ref}`prop-lie-solvable-permanence`(5). By {prf:ref}`cor-lie-flag`(3)
for the adjoint module of $L'$, every element of $[L',L']$ acts nilpotently on $L'$. For $x\in[L,L]$ we have $1\otimes x\in[L',L']$, and $\operatorname{ad}(1\otimes x)$
is the linear extension of $\operatorname{ad}x$. So $\operatorname{ad}x$ is nilpotent on $L$, and also on its ideal $[L,L]$. By {prf:ref}`cor-engel-ad`(1) the Lie
algebra $[L,L]$ is nilpotent.
:::

:::{prf:example} Lie's theorem in positive characteristic
:label: ex-lie-characteristic-p

The proofs of {prf:ref}`lem-lie-weight-invariance`, {prf:ref}`thm-lie`, and {prf:ref}`cor-lie-flag` also apply in characteristic $p>\dim V$. This bound cannot be
improved. Let $K$ be a field of characteristic $p>0$, and let $V=K[t]/(t^p)$, a vector space of dimension $p$. The derivative of
$t^pg$ is $t^pg'$, so $g\mapsto g'$ induces an endomorphism $d$ of $V$. Let $m$ be the multiplication by $t$ on $V$. The product rule says that $[d,m]=1$, where $1$ is the
identity of $V$.

1. The subspace $L$ of $\mathfrak{gl}(V)$ spanned by $d$, $m$, and $1$ is a nilpotent Lie algebra, because $[L,L]=K1$ and $[L,K1]=0$.
1. The $L$-module $V$ is irreducible. For let $U\neq0$ be a submodule, and let $u\in U$ be the class of a polynomial of degree $r<p$ with leading coefficient $a\neq0$. Then
   $d^ru=r!\,a$ is a non-zero constant, so $U$ contains $1$ and all $m^i1=t^i$. So $U=V$. Since $\dim V=p>1$, there is no common eigenvector for $L$, and
   {prf:ref}`thm-lie` and {prf:ref}`cor-lie-flag` fail for $L$ and $V$ if $K$ is algebraically closed.
1. Let $G$ be the set of all endomorphisms of $V\oplus K$ of the form $(w,c)\mapsto(xw+cv,0)$ with $x\in L$ and $v\in V$. We denote this endomorphism by $(x,v)$. Then
   $[(x,v),(y,w)]=([x,y],xw-yv)$, so $G$ is a subalgebra of $\mathfrak{gl}(V\oplus K)$, and the elements $(0,v)$ form an abelian ideal, which we
   identify with $V$. The quotient $G/V$ is isomorphic to $L$, so $G$ is solvable. The ideal $[G,G]$ contains $(1,0)=[(d,0),(m,0)]$, and it contains
   $(0,v)=[(1,0),(0,v)]$ for all $v\in V$. Since $\operatorname{ad}(1,0)$ is the identity on $V$, the Lie algebra $[G,G]$ is not nilpotent. So {prf:ref}`cor-lie-derived-nilpotent`
   fails in characteristic $p$.
:::

% history

The notion of a solvable Lie algebra is due to Lie, who proved that solvable Lie algebras of
complex matrices can be reduced to triangular form. Killing observed that a Lie algebra has a
largest solvable ideal, and that the quotient by this ideal has radical zero. He also proved that
$\operatorname{ad}x$ is nilpotent for every element $x$ of the derived ideal of a solvable Lie
algebra. Engel showed almost at once that a Lie algebra is solvable if $\operatorname{ad}x$ is
nilpotent for all its elements $x$, which is in essence the theorem named after him. This is the
account in Bourbaki's historical note (Historical Note to Chapters I to III, part IV of
{cite}`BourbakiLie1`).

The theorems of Engel and Lie are stated for Lie algebras of finite dimension by Bourbaki
(Chapter I, §§ 4 and 5 of {cite}`BourbakiLie1`) and Serre (Chapter I of {cite}`Serre1987Lie`).
Kaplansky states Engel's theorem for sets of nilpotent matrices that are closed under commutators
(Theorem I, p. 122 of {cite}`Kaplansky1963Lie`). Engel's theorem also has forms without a field. According to Amayo, Zorn
proved that a Lie ring with the maximal condition for subrings is nilpotent if for every element
$y$ there is a number $n$ with $(\operatorname{ad}y)^n=0$, and Amayo weakened these hypotheses (p.
1 of {cite}`Amayo1974`).

The operators $t$ and $\frac{d}{dt}$ of {prf:ref}`ex-lie-characteristic-p` appear in an exercise
of Bourbaki (Chapter I, § 4, Exercise 17 of {cite}`BourbakiLie1`). The solvable Lie algebra in
part (3) of the example appears in another exercise, for $p=2$, where $L$ is the Lie algebra of
all $2\times2$ matrices of trace $0$ (Chapter I, § 5, Exercise 15 of {cite}`BourbakiLie1`).

% formalisation-note

In Mathlib solvable Lie algebras and the radical are treated in `Mathlib/Algebra/Lie/Solvable.lean`, nilpotent modules in
`Mathlib/Algebra/Lie/Nilpotent.lean`, and Engel's theorem, for noetherian modules as in {prf:ref}`thm-engel`, in `Mathlib/Algebra/Lie/Engel.lean`,
all by Oliver Nash. Lie's theorem is in `Mathlib/Algebra/Lie/LieTheorem.lean` by Lucas Whitfield and Johan Commelin. The triangular forms in
{prf:ref}`cor-engel-flag` and {prf:ref}`cor-lie-flag` were not found there.

Some results that were not found in Mathlib are formalised in Tau Ceti, in the folder `TauCeti/Algebra/Lie`, by the Tau Ceti contributors:
{prf:ref}`prop-lie-radical`(2) in `Solvable/Basic.lean`, the last part of {prf:ref}`cor-lie-flag` and one direction of
{prf:ref}`cor-lie-derived-nilpotent` in `Solvable/Derived.lean`, and the first claims on triangular matrices in
{prf:ref}`ex-triangular-lie-algebras` in `GeneralLinear/Borel.lean`.
