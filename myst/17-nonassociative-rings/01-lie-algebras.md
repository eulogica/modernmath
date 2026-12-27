(sec-lie-algebras)=
# Lie algebras

A Lie algebra is a module over a commutative ring with a bilinear product $[x,y]$, called the bracket, for which $[x,x]=0$ and the
Jacobi identity hold. The model is the commutator $[x,y]=xy-yx$ of two square matrices. The bracket is in general neither associative nor
commutative. Instead, the Jacobi identity says that for every $x$ the map $y\mapsto[x,y]$ satisfies the product rule
$[x,[y,z]]=[[x,y],z]+[y,[x,z]]$, as a derivation does.

This page contains the following statements.

* {prf:ref}`def-lie-algebra` and {prf:ref}`prop-lie-bracket-identities`: Lie rings and Lie algebras, and the two forms of
  the Jacobi identity.
* {prf:ref}`def-lie-homomorphism`, {prf:ref}`prop-lie-quotient`, and {prf:ref}`prop-lie-direct-sum`:
  homomorphisms, subalgebras, ideals, quotients, and direct sums.
* {prf:ref}`prop-commutator-lie-algebra`, {prf:ref}`ex-linear-lie-algebras`, and {prf:ref}`ex-cross-product`: the
  commutator, Lie algebras of matrices, and the vector product.
* {prf:ref}`def-lie-module` and {prf:ref}`prop-lie-representation`: modules and representations.
* {prf:ref}`def-lie-center` and {prf:ref}`prop-adjoint-representation`: the centre and the adjoint representation.
* {prf:ref}`prop-lie-ideal-bracket` and {prf:ref}`prop-lie-base-change`: brackets of ideals, and extension of scalars.
* {prf:ref}`def-lie-derivation` and {prf:ref}`prop-lie-derivations`: derivations.

**Conventions.** Throughout, $R$ is a commutative ring with $1$, which may be the zero ring, and $K$ is a field. Modules over $R$
are unital, and they need not be finitely generated. An associative algebra over $R$ is a ring $A$ with $1$ that is an $R$-module
such that $r(ab)=(ra)b=a(rb)$ for $r\in R$ and $a,b\in A$. For an $R$-module $M$ we write $\operatorname{End}_R(M)$ for the associative
algebra of all $R$-linear maps $M\to M$, with composition as product.

:::{prf:definition} Lie rings and Lie algebras
:label: def-lie-algebra

A *Lie ring* is an abelian group $L$, written additively, with a biadditive map $L\times L\to L$, $(x,y)\mapsto[x,y]$, called the
*bracket*, such that for all $x,y,z\in L$

1. $[x,x]=0$;
1. $[x,[y,z]]+[y,[z,x]]+[z,[x,y]]=0$ (*Jacobi identity*).

A *Lie algebra* over $R$ is an $R$-module $L$ with an $R$-bilinear map $L\times L\to L$, $(x,y)\mapsto[x,y]$, that satisfies (1)
and (2). A Lie ring or Lie algebra is *abelian* if $[x,y]=0$ for all $x$ and $y$. Every $R$-module is an abelian Lie algebra with the
bracket $0$.
:::

:::{prf:proposition} Identities for the bracket
:label: prop-lie-bracket-identities

Let $L$ be an abelian group with a biadditive map $(x,y)\mapsto[x,y]$ such that $[x,x]=0$ for all $x\in L$.

1. $[y,x]=-[x,y]$ for all $x,y\in L$.
1. The Jacobi identity holds in $L$ if and only if
   $$
   [x,[y,z]]=[[x,y],z]+[y,[x,z]]\qquad\text{for all }x,y,z\in L.
   $$
1. If $L$ is a Lie ring, then there is exactly one structure of Lie algebra over $\mathbb{Z}$ on $L$ with this addition and this bracket.
   So Lie rings are the same as Lie algebras over $\mathbb{Z}$.
:::

:::{prf:proof}
For (1), expand $0=[x+y,x+y]=[x,x]+[x,y]+[y,x]+[y,y]=[x,y]+[y,x]$. For (2), by (1) we have $[y,[z,x]]=-[y,[x,z]]$ and
$[z,[x,y]]=-[[x,y],z]$. So the left side of the Jacobi identity is $[x,[y,z]]-[y,[x,z]]-[[x,y],z]$. For (3), an abelian group has exactly
one structure of $\mathbb{Z}$-module, and every biadditive map of abelian groups is $\mathbb{Z}$-bilinear.
:::

:::{prf:definition} Homomorphisms, subalgebras, and ideals
:label: def-lie-homomorphism

Let $L$ and $L'$ be Lie algebras over $R$.

1. A *homomorphism* $f\colon L\to L'$ of Lie algebras is an $R$-linear map with $f([x,y])=[f(x),f(y)]$ for all $x,y\in L$. A bijective
   homomorphism is an *isomorphism*, and its inverse is then a homomorphism as well.
1. A submodule $S$ of $L$ is a *subalgebra* if $[x,y]\in S$ for all $x,y\in S$. It is then a Lie algebra with the same bracket. The
   intersection of a family of subalgebras is a subalgebra. The smallest subalgebra that contains a subset $X$ of $L$ is said to be
   *generated* by $X$.
1. A submodule $I$ of $L$ is an *ideal* if $[x,y]\in I$ for all $x\in L$ and $y\in I$. By
   {prf:ref}`prop-lie-bracket-identities`(1) then also $[y,x]\in I$, so $I$ is a subalgebra.
1. The *kernel* $\ker f=\{x\in L:f(x)=0\}$ of a homomorphism $f\colon L\to L'$ is an ideal of $L$, and the image $f(L)$ is a subalgebra
   of $L'$.
:::

:::{prf:proposition} Quotients
:label: prop-lie-quotient

Let $I$ be an ideal of a Lie algebra $L$ over $R$, and let $\pi\colon L\to L/I$ be the quotient map of $R$-modules.

1. There is exactly one bracket on $L/I$ for which $L/I$ is a Lie algebra and $\pi$ is a homomorphism. The kernel of $\pi$ is $I$.
1. Let $f\colon L\to L'$ be a homomorphism of Lie algebras with $f(I)=0$. Then there is exactly one homomorphism $g\colon L/I\to L'$ with
   $g\circ\pi=f$. If $I=\ker f$, then $g$ is an isomorphism of $L/\ker f$ onto the subalgebra $f(L)$.
1. The maps $J\mapsto J/I$ and $J'\mapsto\pi^{-1}(J')$ are mutually inverse bijections between the subalgebras of $L$ that contain $I$ and the
   subalgebras of $L/I$. Under them, ideals correspond to ideals.
:::

:::{prf:proof}
If $\pi$ is a homomorphism, then $[x+I,y+I]=[x,y]+I$, so there is at most one such bracket. It is well defined: if $a,b\in I$,
then $[x+a,y+b]-[x,y]=[a,y+b]+[x,b]\in I$. It is bilinear, and the two identities hold in $L/I$ because they hold in $L$. This proves
(1). In (2) there is exactly one $R$-linear map $g$ with $g\circ\pi=f$, and
$$
g([x+I,y+I])=f([x,y])=[f(x),f(y)]=[g(x+I),g(y+I)].
$$
The image of $g$ is $f(L)$, and $g$ is injective if $I=\ker f$. For (3), the two maps are mutually inverse bijections between the submodules
of $L$ that contain $I$ and the submodules of $L/I$. Since $\pi$ is a surjective homomorphism, $J$ is closed under the bracket, or under the
bracket with $L$, if and only if $J/I$ is closed under the bracket, or under the bracket with $L/I$.
:::

:::{prf:proposition} Commutators
:label: prop-commutator-lie-algebra

Let $A$ and $B$ be associative algebras over $R$, and put $[a,b]=ab-ba$ for $a,b\in A$, and likewise in $B$.

1. $[a,bc]=[a,b]c+b[a,c]$ for all $a,b,c\in A$.
1. With the bracket $[a,b]=ab-ba$ the $R$-module $A$ is a Lie algebra over $R$. It is abelian if and only if $A$ is commutative.
1. Every homomorphism $A\to B$ of associative algebras is a homomorphism of Lie algebras for these brackets.

An associative algebra is regarded as a Lie algebra in this way.
:::

:::{prf:proof}
Both sides of (1) are equal to $abc-bca$. The bracket is bilinear, and $[a,a]=0$. By (1) used twice,
$$
[a,bc-cb]=[a,b]c+b[a,c]-[a,c]b-c[a,b]=[[a,b],c]+[b,[a,c]].
$$
This is the identity of {prf:ref}`prop-lie-bracket-identities`(2), so the Jacobi identity holds. The rest of (2) is clear. A
homomorphism $f$ of associative algebras satisfies $f(ab-ba)=f(a)f(b)-f(b)f(a)$, which is (3).
:::

:::{prf:example} Lie algebras of endomorphisms and matrices
:label: ex-linear-lie-algebras

For an $R$-module $M$, the algebra $\operatorname{End}_R(M)$ with the commutator as bracket is denoted by $\mathfrak{gl}(M)$. Likewise
$\mathfrak{gl}_n(R)$ is the Lie algebra of all $n\times n$ matrices over $R$. A choice of basis of a free module $M$ of rank $n$ gives an isomorphism
$\mathfrak{gl}(M)\cong\mathfrak{gl}_n(R)$. Let $E_{ij}$ be the matrix with entry $1$ in row $i$ and column $j$, and $0$ elsewhere. Then
$$
[E_{ij},E_{kl}]=\delta_{jk}E_{il}-\delta_{li}E_{kj}.
$$

1. The *special linear* Lie algebra $\mathfrak{sl}_n(R)$ consists of the matrices of trace $0$. Since $\operatorname{tr}(xy)=\operatorname{tr}(yx)$ by
   {prf:ref}`prop-trace-of-a-product`, every bracket of $\mathfrak{gl}_n(R)$ has trace $0$, so $\mathfrak{sl}_n(R)$ is an ideal of $\mathfrak{gl}_n(R)$. If $n\geq2$ and
   $R\neq0$, it is not abelian, because $[E_{12},E_{21}]=E_{11}-E_{22}\neq0$.
1. The module $\mathfrak{sl}_2(R)$ is free with the basis $e=E_{12}$, $h=E_{11}-E_{22}$, $f=E_{21}$, and
   $$
   [h,e]=2e,\qquad[h,f]=-2f,\qquad[e,f]=h.
   $$
1. The upper triangular matrices form a subalgebra $\mathfrak{t}_n(R)$ of $\mathfrak{gl}_n(R)$, and the upper triangular matrices with zero diagonal
   form a subalgebra $\mathfrak{n}_n(R)$, which is an ideal of $\mathfrak{t}_n(R)$ and contains all brackets of elements of $\mathfrak{t}_n(R)$. For the diagonal
   of $xy$ is the product of the diagonals of $x$ and $y$ if $x,y\in\mathfrak{t}_n(R)$.
1. The matrices $x$ whose transpose $x^{\mathsf{T}}$ is $-x$ form a subalgebra $\mathfrak{so}_n(R)$ of $\mathfrak{gl}_n(R)$, because
   $(xy-yx)^{\mathsf{T}}=y^{\mathsf{T}}x^{\mathsf{T}}-x^{\mathsf{T}}y^{\mathsf{T}}=yx-xy$ for such $x$ and $y$.
:::

:::{prf:example} The vector product
:label: ex-cross-product

For $x,y\in R^3$ let $x\cdot y=x_1y_1+x_2y_2+x_3y_3$ and
$$
x\times y=(x_2y_3-x_3y_2,\;x_3y_1-x_1y_3,\;x_1y_2-x_2y_1).
$$
Then $R^3$ with the bracket $[x,y]=x\times y$ is a Lie algebra. Indeed the map is bilinear, $x\times x=0$, and by computing
coordinates one finds
$$
x\times(y\times z)=(x\cdot z)y-(x\cdot y)z.
$$
The sum of this expression over the cyclic permutations of $x,y,z$ is $0$, since each of the terms $(x\cdot z)y$, $(y\cdot x)z$, and $(z\cdot y)x$ occurs once
with each sign. For $x\in R^3$ let $\rho(x)$ be the matrix of the linear map $y\mapsto x\times y$, that is
$$
\rho(x)=\begin{pmatrix}0&-x_3&x_2\\x_3&0&-x_1\\-x_2&x_1&0\end{pmatrix}.
$$
The identity of {prf:ref}`prop-lie-bracket-identities`(2) says that $\rho(x\times y)=\rho(x)\rho(y)-\rho(y)\rho(x)$. So $\rho$ is an
injective homomorphism $R^3\to\mathfrak{so}_3(R)$. If $2$ is not a zero divisor in $R$, then all diagonal entries of the matrices in $\mathfrak{so}_3(R)$ are $0$, and
$\rho$ is an isomorphism.
:::

:::{prf:definition} Modules over a Lie algebra
:label: def-lie-module

Let $L$ be a Lie algebra over $R$. An *$L$-module* is an $R$-module $M$ with an $R$-bilinear map $L\times M\to M$, $(x,m)\mapsto xm$, such
that
$$
[x,y]m=x(ym)-y(xm)\qquad\text{for all }x,y\in L\text{ and }m\in M.
$$

1. An *$L$-submodule* of $M$ is an $R$-submodule $N$ with $xn\in N$ for all $x\in L$ and $n\in N$. Then $N$ and the quotient $M/N$, with
   $x(m+N)=xm+N$, are $L$-modules.
1. A *homomorphism* $M\to M'$ of $L$-modules is an $R$-linear map $f$ with $f(xm)=xf(m)$ for all $x\in L$ and $m\in M$.
1. $M$ is *trivial* if $xm=0$ for all $x\in L$ and $m\in M$. The largest trivial submodule of $M$ is
   $M^L=\{m\in M:xm=0\text{ for all }x\in L\}$, and its elements are called *invariant*.
1. $M$ is *irreducible* if $M\neq0$ and if $0$ and $M$ are its only $L$-submodules.
1. $M$ is *faithful* if $0$ is the only element $x$ of $L$ with $xM=0$.
:::

:::{prf:proposition} Modules and representations
:label: prop-lie-representation

Let $L$ be a Lie algebra over $R$, and let $M$ be an $R$-module.

1. The formula $\rho(x)m=xm$ defines a bijection between the structures of $L$-module on the $R$-module $M$ and the homomorphisms
   $\rho\colon L\to\mathfrak{gl}(M)$ of Lie algebras, which are called *representations* of $L$ on $M$. The module $M$ is faithful if and only if $\rho$ is
   injective.
1. Let $M$ be an $L$-module with the representation $\rho$, and let $f\colon L'\to L$ be a homomorphism of Lie algebras. Then $M$ is an $L'$-module
   with $x'm=f(x')m$, and its representation is $\rho\circ f$.
1. $M$ is a faithful $\mathfrak{gl}(M)$-module for the evaluation of endomorphisms.
:::

:::{prf:proof}
An $R$-bilinear map $L\times M\to M$ is the same as an $R$-linear map $\rho\colon L\to\operatorname{End}_R(M)$. The identity in
{prf:ref}`def-lie-module` says that $\rho([x,y])=\rho(x)\rho(y)-\rho(y)\rho(x)$. Moreover $xM=0$ means $\rho(x)=0$. This proves (1). The
composite of two homomorphisms is a homomorphism, which gives (2). For (3) take for $\rho$ the identity of $\mathfrak{gl}(M)$.
:::

:::{prf:definition} Centre
:label: def-lie-center

The *centre* of a Lie algebra $L$ is
$$
Z(L)=\{x\in L:[x,y]=0\text{ for all }y\in L\}.
$$
It is an abelian ideal of $L$, and $L$ is abelian if and only if $Z(L)=L$.
:::

:::{prf:proposition} Adjoint representation
:label: prop-adjoint-representation

Let $L$ be a Lie algebra over $R$. For $x\in L$ let $\operatorname{ad}x\colon L\to L$ be the map $y\mapsto[x,y]$.

1. $\operatorname{ad}\colon L\to\mathfrak{gl}(L)$ is a representation of $L$ on $L$, called the *adjoint representation*. The submodules of the
   $L$-module $L$ are the ideals of $L$. In particular, every ideal $I$ and every quotient $L/I$ is an $L$-module.
1. The kernel of $\operatorname{ad}$ is $Z(L)$, so $L/Z(L)$ is isomorphic to the subalgebra $\operatorname{ad}L$ of $\mathfrak{gl}(L)$.
:::

:::{prf:proof}
The map $\operatorname{ad}$ is $R$-linear. By {prf:ref}`prop-lie-bracket-identities`(2),
$$
[[x,y],z]=[x,[y,z]]-[y,[x,z]],\qquad\text{that is,}\qquad\operatorname{ad}[x,y]=[\operatorname{ad}x,\operatorname{ad}y].
$$
The statement on submodules is the definition of an ideal, and $\operatorname{ad}x=0$ means that $x\in Z(L)$. The isomorphism is that of
{prf:ref}`prop-lie-quotient`(2).
:::

:::{prf:proposition} Brackets of ideals
:label: prop-lie-ideal-bracket

Let $M$ be a module over a Lie algebra $L$. For an ideal $I$ of $L$ and an $L$-submodule $N$ of $M$ let $IN$ be the $R$-submodule of $M$
spanned by all $xn$ with $x\in I$ and $n\in N$. If $M=L$, then $N$ is an ideal of $L$, and we write $[I,N]$ for $IN$. The ideal $[L,L]$ is called the
*derived ideal* of $L$.

1. $IN$ is an $L$-submodule of $M$, and it is contained in $N$.
1. If $I$ and $J$ are ideals of $L$, then $[I,J]=[J,I]$ is an ideal of $L$, and it is contained in $I\cap J$.
1. $(I+I')N=IN+I'N$ and $I(N+N')=IN+IN'$ for ideals $I,I'$ of $L$ and submodules $N,N'$ of $M$.
1. If $f\colon L\to L'$ is a surjective homomorphism of Lie algebras, then $f(I)$ is an ideal of $L'$ for every ideal $I$ of $L$, and
   $f([I,J])=[f(I),f(J)]$ for all ideals $I$ and $J$ of $L$.
1. For an ideal $I$ of $L$, the Lie algebra $L/I$ is abelian if and only if $[L,L]\subseteq I$.
:::

:::{prf:proof}
Let $x\in I$, $n\in N$, and $y\in L$. Then $xn\in N$, and $y(xn)=[y,x]n+x(yn)\in IN$ because $[y,x]\in I$ and $yn\in N$. This proves
(1). Since $[x,y]=-[y,x]$, the submodules $[I,J]$ and $[J,I]$ are equal, and (2) follows from (1). In (3) the right sides are contained in the
left sides, and the converse holds because the product $xn$ is biadditive. For (4), if $y'\in L'$ and $x\in I$, then $y'=f(y)$ for some $y$, and
$[y',f(x)]=f([y,x])\in f(I)$; the second claim holds since $f([x,y])=[f(x),f(y)]$. For (5), the bracket of $x+I$ and $y+I$ is $[x,y]+I$.
:::

:::{prf:proposition} Direct sums
:label: prop-lie-direct-sum

1. Let $(L_s)_{s\in S}$ be a family of Lie algebras over $R$. The direct sum $\bigoplus_{s}L_s$ of $R$-modules is a Lie algebra with the bracket
   $[(x_s),(y_s)]=([x_s,y_s])$. Each $L_s$ is an ideal of it.
1. Let $L$ be a Lie algebra that is, as an $R$-module, the direct sum of a family $(I_s)_{s\in S}$ of ideals. Then $[I_s,I_t]=0$ for $s\neq t$. So $L$ is the
   direct sum of the Lie algebras $I_s$. Every ideal of a Lie algebra $I_s$ is an ideal of $L$. Moreover $Z(L)=\bigoplus_sZ(I_s)$ and
   $[L,L]=\bigoplus_s[I_s,I_s]$.
:::

:::{prf:proof}
The identities of a Lie algebra hold in $\bigoplus_sL_s$ because they hold in every component, and the bracket of an element of $L_s$ with any element lies
in $L_s$. This is (1). In (2) we have $[I_s,I_t]\subseteq I_s\cap I_t=0$ by {prf:ref}`prop-lie-ideal-bracket`(2). So for
$x=\sum_sx_s$ and $y=\sum_sy_s$ with $x_s,y_s\in I_s$ we obtain $[x,y]=\sum_s[x_s,y_s]$, which is the bracket of (1). In particular $[x,y]=[x_s,y]$ if
$y\in I_s$, so an ideal of $I_s$ is an ideal of $L$. The formula also shows that $x\in Z(L)$ if and only if $x_s\in Z(I_s)$ for all $s$, and that
$[L,L]$ is the sum of the submodules $[I_s,I_s]$.
:::

:::{prf:proposition} Extension of scalars
:label: prop-lie-base-change

Let $L$ be a Lie algebra over $R$, let $M$ be an $L$-module, and let $S$ be a commutative $R$-algebra. Write $L_S=S\otimes_RL$ and $M_S=S\otimes_RM$.

1. There is exactly one $S$-bilinear bracket on $L_S$ with $[s\otimes x,t\otimes y]=st\otimes[x,y]$, and $L_S$ is a Lie algebra over $S$ with it.
1. There is exactly one structure of $L_S$-module on $M_S$ with $(s\otimes x)(t\otimes m)=st\otimes xm$.
1. If $I$ is an ideal of $L$, then the image $SI$ of $S\otimes_RI$ in $L_S$ is an ideal, and $[SI,SJ]=S[I,J]$ for all ideals $I$ and $J$ of $L$.
:::

:::{prf:proof}
The map $(s,x,t,m)\mapsto st\otimes xm$ is $R$-linear in each variable, so it induces an $S$-bilinear map $L_S\times M_S\to M_S$, and there is only one because
the elements $s\otimes x$ span $L_S$. With $M=L$ this gives the bracket of $L_S$. For $x_i\in L$ and $s_i\in S$ we have $[s_i\otimes x_i,s_i\otimes x_i]=0$, and
$[s_i\otimes x_i,s_j\otimes x_j]+[s_j\otimes x_j,s_i\otimes x_i]=0$. So $[u,u]=0$ for $u=\sum_is_i\otimes x_i$. By
{prf:ref}`prop-lie-bracket-identities`(1) and (2) the Jacobi identity is equivalent to an identity of the form
$[u,v]w=u(vw)-v(uw)$ in the adjoint module. Both this identity and that of an $L_S$-module are additive in $u$, $v$, and $w$, and they hold on
elements of the form $s\otimes x$ and $t\otimes m$. This proves (1) and (2). The submodule $SI$ is spanned over $S$ by the elements $1\otimes x$ with $x\in I$, and
$[1\otimes x,1\otimes y]=1\otimes[x,y]$. This gives (3).
:::

:::{prf:definition} Derivations
:label: def-lie-derivation

A *derivation* of a Lie algebra $L$ over $R$ is an $R$-linear map $D\colon L\to L$ with
$$
D[x,y]=[Dx,y]+[x,Dy]\qquad\text{for all }x,y\in L.
$$
The set of all derivations of $L$ is denoted by $\operatorname{Der}(L)$. A derivation is *inner* if it is equal to $\operatorname{ad}x$ for some
$x\in L$.
:::

:::{prf:proposition} The Lie algebra of derivations
:label: prop-lie-derivations

Let $L$ be a Lie algebra over $R$.

1. $\operatorname{Der}(L)$ is a subalgebra of $\mathfrak{gl}(L)$.
1. For every $x\in L$ the map $\operatorname{ad}x$ is a derivation, and $[D,\operatorname{ad}x]=\operatorname{ad}(Dx)$ for every $D\in\operatorname{Der}(L)$. So the inner
   derivations form an ideal $\operatorname{ad}L$ of $\operatorname{Der}(L)$.
1. If two derivations of $L$ agree on a subset that generates the Lie algebra $L$, then they are equal.
:::

:::{prf:proof}
Linear combinations of derivations are derivations. For derivations $D$ and $E$,
$$
DE[x,y]=[DEx,y]+[Ex,Dy]+[Dx,Ey]+[x,DEy].
$$
The two terms in the middle are symmetric in $D$ and $E$, so they cancel in $(DE-ED)[x,y]$. This gives (1). By
{prf:ref}`prop-lie-bracket-identities`(2) the map $\operatorname{ad}x$ is a derivation. If $D$ is a derivation, then
$D[x,y]-[x,Dy]=[Dx,y]$ for all $y\in L$, which is the formula of (2). In (3), the set $\{x\in L:Dx=Ex\}$ is a submodule, and it is closed
under the bracket, because $Dx=Ex$ and $Dy=Ey$ imply that $D[x,y]=[Dx,y]+[x,Dy]=[Ex,y]+[x,Ey]=E[x,y]$. So it is a subalgebra that contains a
generating set, and it is equal to $L$.
:::

% history

Lie algebras arose in Lie's study of continuous groups of transformations, in which he worked with
the infinitesimal transformations of such a group. Killing, Engel, and Cartan developed the theory
of complex Lie algebras between 1888 and 1894. The name Lie algebra was introduced in 1934 by
Weyl, who had spoken of infinitesimal groups before. In 1935 Jacobson showed that the great
majority of the classical results on the structure of Lie algebras remain true over every field of
characteristic zero. This is the account in Bourbaki's historical note (Historical Note to
Chapters I to III, part IV of {cite}`BourbakiLie1`).

The statements on this page are the first results of the theory. A systematic account over a
commutative ring is given by Bourbaki (Chapter I, §§ 1 and 3 of {cite}`BourbakiLie1`). Kaplansky's
survey begins with the commutator in an associative algebra, and obtains the centre as the kernel
of the adjoint representation, which it calls the regular representation (pp. 116–117 of
{cite}`Kaplansky1963Lie`).

% formalisation-note

The definitions and results of this page that Mathlib contains are in the folder `Mathlib/Algebra/Lie`. The files on Lie algebras,
modules, ideals, quotients, direct sums, and extension of scalars are by Oliver Nash, and the files on derivations are by Frédéric Marbach.
The vector product is in `Mathlib/LinearAlgebra/CrossProduct.lean` by Martin Dvorak, Kyle Miller, and Eric Wieser. The correspondence of the subalgebras of a quotient with those that contain the kernel was not found there.

Some results that were not found in Mathlib are formalised in Tau Ceti, in the folder `TauCeti/Algebra/Lie`, by the Tau Ceti contributors: the homomorphism
induced on a quotient in `Quotient.lean`, the product rule for commutators in `Derivation/Basic.lean`, the ideal $\mathfrak{sl}_n(R)$ and
the triangular matrices in the folder `GeneralLinear`, the basis of $\mathfrak{sl}_2(R)$ in `Sl2/Basic.lean`, and the isomorphism of $R^3$
with $\mathfrak{so}_3(R)$, for rings without zero divisors in which $2\neq0$, in `Orthogonal/CrossProduct.lean`.
