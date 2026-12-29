(sec-projective-and-global-dimension)=
# Projective and global dimension

The projective dimension of a module is the length of its shortest projective resolution, and the global dimension of a ring is the supremum
of the projective dimensions of its modules.

For example, every abelian group is the quotient of a free abelian group by a free subgroup, and the ring $\mathbb{Z}$ has global dimension
$1$. Over the ring $\mathbb{Z}/4$ the exact sequence

$$
\cdots\to\mathbb{Z}/4\xrightarrow{\;2\;}\mathbb{Z}/4\xrightarrow{\;2\;}\mathbb{Z}/4\to\mathbb{Z}/2\to0
$$

is a projective resolution of $\mathbb{Z}/2$ that does not stop, and in fact every projective resolution of this module has infinitely many
nonzero terms. So $\mathbb{Z}/4$ has infinite global dimension ({prf:ref}`ex-algebras-of-given-global-dimension`(3)).

This page contains, as its main results, the description of the projective dimension by syzygies and by Ext groups
({prf:ref}`thm-characterisation-of-projective-dimension`); the theorem that the global dimension of a ring $B$ with a nilpotent ideal $R$
and a semisimple quotient $S=B/R$ is the projective dimension of $S$ ({prf:ref}`prop-global-dimension-and-nilpotent-ideals`), and that it is
the supremum of the degrees $n$ with $\mathrm{Tor}_n^B(S,S)\neq0$ ({prf:ref}`thm-global-dimension-from-tor`); the equality of the left and
the right global dimension of such a ring ({prf:ref}`cor-left-and-right-global-dimension`); and a small complex that computes these groups
if $S$ is also a subring of $B$, the relative bar complex ({prf:ref}`def-relative-bar-resolution` and
{prf:ref}`prop-relative-bar-resolution`).

It also contains the definitions ({prf:ref}`def-projective-dimension` and {prf:ref}`def-global-dimension`); the behaviour of the projective
dimension in exact sequences, filtrations, and direct sums ({prf:ref}`prop-projective-dimension-and-exact-sequences`); the rings of global
dimension zero ({prf:ref}`prop-global-dimension-zero`) and principal ideal domains
({prf:ref}`ex-global-dimension-of-principal-ideal-domains`); the invariance under equivalences of module categories
({prf:ref}`prop-global-dimension-and-equivalences`); a lemma on modules modulo a nilpotent ideal
({prf:ref}`lem-modules-modulo-a-nilpotent-ideal`); a ring whose left and right global dimensions are different
({prf:ref}`rem-left-and-right-global-dimension`); triangular matrix rings ({prf:ref}`ex-global-dimension-of-triangular-matrix-rings`); and
algebras of every global dimension ({prf:ref}`ex-algebras-of-given-global-dimension`).

**Conventions.** Rings are associative with a unit element. They need not be commutative, and the zero ring is allowed. A subring contains
the unit element of the ring, and an ideal is two-sided unless it is called a left or a right ideal. Modules are *right* modules, as on
[](#sec-grothendieck-group-of-a-ring), unless it is said otherwise. A left module over a ring $B$ is the same as a right module over the
opposite ring $B^{\mathrm{op}}$, so every definition and every result has a version for left modules. If $R$ is an ideal of $B$ and $M$ is a
$B$-module, then $MR$ is the submodule of the finite sums of elements $xr$ with $x\in M$ and $r\in R$. The ring $B/R$ is regarded as a right
and as a left $B$-module.

Projective resolutions are those of {prf:ref}`def-projective-resolution`. The groups $\mathrm{Ext}^n_B(M,N)$ of two $B$-modules are the Ext
groups of the abelian category of right $B$-modules ({prf:ref}`def-ext-groups`). The projective objects of this category are the projective
modules of {prf:ref}`def-projective-module`, since the functor $\mathrm{Hom}_B(P,-)$ is left exact for every module $P$. By
{prf:ref}`thm-ext-by-resolutions`(2) the groups $\mathrm{Ext}^n_B(M,N)$ are the cohomology groups of the complex $\mathrm{Hom}_B(P,N)$ for a
projective resolution $P$ of $M$. The groups $\mathrm{Tor}_n^B(M,N)$ of a right module $M$ and a left module $N$ are those of
{prf:ref}`def-tor-ext`.

Dimensions are elements of the ordered set $\{-\infty\}\cup\mathbb{N}\cup\{\infty\}$, where $\mathbb{N}$ contains $0$. The supremum of the
empty set is $-\infty$, and $\pm\infty+1=\pm\infty=\pm\infty-1$.

(sec-projective-dimension-of-a-module)=
## The projective dimension of a module

:::{prf:definition} Projective dimension
:label: def-projective-dimension

Let $B$ be a ring and let $M\neq0$ be a $B$-module. The *projective dimension* $\operatorname{pd}_B(M)$ of $M$ is the smallest
$n\in\mathbb{N}$ for which $M$ has a projective resolution $P$ with $P_k=0$ for all $k>n$. If there is no such $n$, then
$\operatorname{pd}_B(M)=\infty$. The projective dimension of the zero module is $-\infty$.
:::

So $\operatorname{pd}_B(M)\leq n$ with $n\in\mathbb{N}$ means that $M$ has a projective resolution $P$ with $P_k=0$ for all $k>n$, also for
$M=0$, and $\operatorname{pd}_B(M)\leq0$ means that $M$ is projective. In another common convention the zero module has the projective
dimension $0$.

:::{prf:theorem} Projective dimension, syzygies, and Ext groups
:label: thm-characterisation-of-projective-dimension

Let $B$ be a ring, $M$ a $B$-module, and $n\in\mathbb{N}$. The following conditions are equivalent.

1. $\operatorname{pd}_B(M)\leq n$.
1. For every exact sequence

   $$
     0\to K\to P_{n-1}\to\cdots\to P_0\to M\to0
   $$

   of $B$-modules with projective modules $P_0,\dots,P_{n-1}$ the module $K$ is projective. For $n=0$ the sequence is $0\to K\to M\to0$, and
   the condition says that $M$ is projective.
1. There is an exact sequence as in (2) in which $K$ is projective as well.
1. $\mathrm{Ext}^k_B(M,N)=0$ for all $k>n$ and all $B$-modules $N$.
1. $\mathrm{Ext}^{n+1}_B(M,N)=0$ for all $B$-modules $N$.

So $\operatorname{pd}_B(M)$ is the supremum of the numbers $k\in\mathbb{N}$ for which there is a $B$-module $N$ with
$\mathrm{Ext}^k_B(M,N)\neq0$.
:::

:::{prf:proof}
(1) and (3) are equivalent, since an exact sequence as in (3) is the same as a projective resolution $P$ of $M$ with $P_n=K$ and $P_k=0$ for
all $k>n$.

(1) implies (4), because by {prf:ref}`thm-ext-by-resolutions`(2) the group $\mathrm{Ext}^k_B(M,N)$ is the cohomology in degree $k$ of the
complex $\mathrm{Hom}_B(P,N)$ for a projective resolution $P$ of $M$, and the group in degree $k$ of this complex is zero if $P_k=0$. It is
clear that (4) implies (5).

(5) implies (2). Let $K_0=M$, let $K_i$ be the kernel of $P_{i-1}\to K_{i-1}$ for $1\leq i\leq n$, where $P_{i-1}\to K_{i-1}$ is the
surjective homomorphism given by the sequence, and note that $K_n\cong K$. There are exact sequences $0\to K_{i+1}\to P_i\to K_i\to0$ for
$0\leq i<n$. By {prf:ref}`cor-dimension-shifting`(1),

$$
\mathrm{Ext}^1_B(K_n,N)\cong\mathrm{Ext}^2_B(K_{n-1},N)\cong\cdots\cong\mathrm{Ext}^{n+1}_B(K_0,N)=0
$$

for all $B$-modules $N$. So $K$ is projective by {prf:ref}`thm-projective-objects-and-ext`.

(2) implies (3), since there is an exact sequence as in (2). For $n=0$ take $K=M$. For $n\geq1$ take a free resolution of $M$
({prf:ref}`prop-free-resolutions`), its modules $P_0,\dots,P_{n-1}$, and the kernel $K$ of $P_{n-1}\to P_{n-2}$, or of $P_0\to M$ if $n=1$.

For the last assertion let $s$ be the supremum. By the equivalence of (1) and (4), $\operatorname{pd}_B(M)\leq n$ if and only if $s\leq n$,
for every $n\in\mathbb{N}$. If $M\neq0$, then $\mathrm{Ext}^0_B(M,M)\cong\mathrm{Hom}_B(M,M)\neq0$ by {prf:ref}`prop-ext-in-low-degrees`, so
both numbers are at least $0$, and they are equal. If $M=0$, then all the groups are zero, and both numbers are $-\infty$.
:::

The modules $K$ in (2) are called the $n$-th *syzygies* of $M$. They depend on the sequence, but the theorem shows that either all of them
are projective or none of them is. Projective modules are flat ({prf:ref}`thm-balance-of-tor`(2)), so the flat dimension of a module
({prf:ref}`def-flat-dimension`) is at most its projective dimension.

:::{prf:proposition} Projective dimension in exact sequences and direct sums
:label: prop-projective-dimension-and-exact-sequences

Let $B$ be a ring.

1. Let $0\to M'\to M\to M''\to0$ be an exact sequence of $B$-modules. Then

   $$
     \begin{aligned}
     \operatorname{pd}_B(M)&\leq\max\{\operatorname{pd}_B(M'),\operatorname{pd}_B(M'')\},\\
     \operatorname{pd}_B(M')&\leq\max\{\operatorname{pd}_B(M),\operatorname{pd}_B(M'')-1\},\\
     \operatorname{pd}_B(M'')&\leq\max\{\operatorname{pd}_B(M),\operatorname{pd}_B(M')+1\}.
     \end{aligned}
   $$
1. If in (1) the module $M$ is projective and $M''$ is not projective, then $\operatorname{pd}_B(M'')=\operatorname{pd}_B(M')+1$.
1. Let $0=M_0\subseteq M_1\subseteq\cdots\subseteq M_m=M$ be $B$-modules, with $m\geq1$. Then $\operatorname{pd}_B(M)\leq\max_{1\leq i\leq
   m}\operatorname{pd}_B(M_i/M_{i-1})$.
1. For every family $(M_i)_{i\in I}$ of $B$-modules

   $$
     \operatorname{pd}_B\Bigl(\bigoplus_{i\in I}M_i\Bigr)=\sup_{i\in I}\operatorname{pd}_B(M_i).
   $$

   In particular, the projective dimension of a direct summand of a module is at most that of the module.
:::

:::{prf:proof}
(1) Let $m$ be the maximum on the right-hand side of one of the three inequalities. There is nothing to prove if $m=\infty$. If $m=-\infty$,
then the two modules on the right-hand side are zero, and so is the third module of the sequence. Otherwise $m\in\mathbb{N}$: in the first
inequality this is clear, and in the other two $M\neq0$, since for $M=0$ also $M'$ and $M''$ are zero and $m=-\infty$, so that
$m\geq\operatorname{pd}_B(M)\geq0$. Let $N$ be a $B$-module and $k>m$. By {prf:ref}`thm-long-exact-sequences-of-ext`(2) the sequence

$$
\begin{aligned}
\mathrm{Ext}^{k-1}_B(M',N)&\to\mathrm{Ext}^k_B(M'',N)\to\mathrm{Ext}^k_B(M,N)\\
&\to\mathrm{Ext}^k_B(M',N)\to\mathrm{Ext}^{k+1}_B(M'',N)
\end{aligned}
$$

is exact. We use the equivalence of (1) and (4) in {prf:ref}`thm-characterisation-of-projective-dimension`. In the first inequality the
groups of $M'$ and $M''$ in degree $k$ vanish, and so does the group of $M$. In the second one $\mathrm{Ext}^k_B(M,N)=0$ and
$\mathrm{Ext}^{k+1}_B(M'',N)=0$, since $k+1>m+1\geq\operatorname{pd}_B(M'')$, and so $\mathrm{Ext}^k_B(M',N)=0$. In the third one
$\mathrm{Ext}^k_B(M,N)=0$ and $\mathrm{Ext}^{k-1}_B(M',N)=0$, since $k-1>m-1\geq\operatorname{pd}_B(M')$, and so
$\mathrm{Ext}^k_B(M'',N)=0$. In each case the projective dimension of the module on the left-hand side is at most $m$.

(2) We have $M'\neq0$, since otherwise $M''\cong M$ would be projective. So $\operatorname{pd}_B(M)\leq0\leq\operatorname{pd}_B(M')$, and
$\operatorname{pd}_B(M'')\leq\operatorname{pd}_B(M')+1$ by the third inequality in (1). As $\operatorname{pd}_B(M'')\geq1$, the second one
gives $\operatorname{pd}_B(M')\leq\operatorname{pd}_B(M'')-1$.

(3) This follows from the first inequality in (1) for the sequences $0\to M_{i-1}\to M_i\to M_i/M_{i-1}\to0$, by induction on $m$.

(4) Let $M=\bigoplus_iM_i$ and $n\in\mathbb{N}$. By {prf:ref}`prop-free-resolutions` there is for every $i$ an exact sequence $0\to K_i\to
P_{i,n-1}\to\cdots\to P_{i,0}\to M_i\to0$ with projective modules $P_{i,j}$. The direct sum of these sequences is an exact sequence

$$
0\to\bigoplus_iK_i\to\bigoplus_iP_{i,n-1}\to\cdots\to\bigoplus_iP_{i,0}\to M\to0,
$$

in which the modules $\bigoplus_iP_{i,j}$ are projective by {prf:ref}`prop-projective-modules-are-direct-summands`(1). By the equivalence of
(1), (2), and (3) in {prf:ref}`thm-characterisation-of-projective-dimension`, $\operatorname{pd}_B(M)\leq n$ if and only if $\bigoplus_iK_i$
is projective. By {prf:ref}`prop-projective-modules-are-direct-summands`(1) this holds if and only if every $K_i$ is projective, that is, if
and only if $\operatorname{pd}_B(M_i)\leq n$ for all $i$. So $\operatorname{pd}_B(M)$ and $\sup_i\operatorname{pd}_B(M_i)$ have the same
upper bounds in $\mathbb{N}$. Moreover, one of them is $-\infty$ if and only if all $M_i$ are zero, if and only if the other one is
$-\infty$. So they are equal.
:::

(sec-global-dimension-of-a-ring)=
## The global dimension of a ring

:::{prf:definition} Global dimension
:label: def-global-dimension

Let $B$ be a ring. The *right global dimension* $\operatorname{gldim}B$ of $B$ is the supremum of the projective dimensions
$\operatorname{pd}_B(M)$ of all right $B$-modules $M$. The *left global dimension* of $B$ is the supremum of the projective dimensions of
all left $B$-modules, which is $\operatorname{gldim}B^{\mathrm{op}}$.
:::

On this page *global dimension* without a further word means the right global dimension. By
{prf:ref}`thm-characterisation-of-projective-dimension` it is at most $n\in\mathbb{N}$ if and only if $\mathrm{Ext}^{n+1}_B(M,N)=0$ for all
$B$-modules $M$ and $N$. All modules over the zero ring are zero, so its global dimension is $-\infty$. If $B\neq0$, then
$\operatorname{gldim}B\geq\operatorname{pd}_B(B)=0$.

:::{prf:proposition} Rings of global dimension zero
:label: prop-global-dimension-zero

The global dimension of a ring $B$ is $0$ if and only if $B$ is nonzero and semisimple.
:::

:::{prf:proof}
We have $\operatorname{gldim}B\geq0$ if and only if $B\neq0$. The inequality $\operatorname{gldim}B\leq0$ means that every right $B$-module
is projective. By {prf:ref}`thm-semisimple-ring`, applied to $B^{\mathrm{op}}$, this is equivalent to the condition that $B$ is right
semisimple, and by {prf:ref}`cor-left-right-semisimple` to the condition that $B$ is semisimple.
:::

:::{prf:example} Principal ideal domains
:label: ex-global-dimension-of-principal-ideal-domains

Let $B$ be a principal ideal domain that is not a field, for instance $\mathbb{Z}$ or the polynomial ring $k[x]$ over a field $k$. Then
$\operatorname{gldim}B=1$. Indeed, let $M$ be a $B$-module. By {prf:ref}`prop-free-resolutions` there is an exact sequence $0\to K\to F\to
M\to0$ with a free module $F$. The module $K$ is free by {prf:ref}`thm-submodules-of-free-modules-over-pid`(1), so
$\operatorname{pd}_B(M)\leq1$. On the other hand, let $a\in B$ be neither zero nor invertible. The module $B/aB\neq0$ is annihilated by $a$,
and no nonzero element of a free module is. So $B/aB$ is not isomorphic to a submodule of a free module, it is not projective by
{prf:ref}`prop-projective-modules-are-direct-summands`(2), and $\operatorname{pd}_B(B/aB)=1$. A field has global dimension $0$ by
{prf:ref}`prop-global-dimension-zero`.
:::

:::{prf:proposition} Invariance under equivalences of module categories
:label: prop-global-dimension-and-equivalences

Let $B$ and $C$ be rings, and let $F$ be an equivalence from the category of right $B$-modules to the category of right $C$-modules. Then
$\operatorname{pd}_C(F(M))=\operatorname{pd}_B(M)$ for every $B$-module $M$, and $\operatorname{gldim}B=\operatorname{gldim}C$. In
particular, $\operatorname{gldim}M_n(B)=\operatorname{gldim}B$ for every $n\geq1$.
:::

:::{prf:proof}
Let $G$ be a quasi-inverse of $F$. By {prf:ref}`prop-adjoint-equivalence` each of the functors $F$ and $G$ is a left and a right adjoint of
the other one. So they are additive and exact by {prf:ref}`cor-adjoints-abelian`, and they map zero modules to zero modules. If $P$ is a
projective $B$-module, then the functor

$$
\mathrm{Hom}_C(F(P),-)\cong\mathrm{Hom}_B(P,G(-))
$$

is exact, as a composite of exact functors, and so $F(P)$ is projective. Hence $F$ maps a projective resolution $P$ of $M$ with $P_k=0$ for
all $k>n$ to a projective resolution of $F(M)$ with the same property, and $\operatorname{pd}_C(F(M))\leq\operatorname{pd}_B(M)$. The same
argument for $G$ and the isomorphism $G(F(M))\cong M$ give the opposite inequality. Every $C$-module $N$ is isomorphic to $F(G(N))$, so the
suprema that define $\operatorname{gldim}B$ and $\operatorname{gldim}C$ are equal. By {prf:ref}`thm-morita-invariance-of-k0`(2) the
categories of right modules over $B$ and over $M_n(B)$ are equivalent.
:::

(sec-nilpotent-ideals-and-global-dimension)=
## Nilpotent ideals with a semisimple quotient

In this section $B$ is a ring with a nilpotent ideal $R$ such that the ring $S=B/R$ is semisimple. Such a ring is semiprimary
({prf:ref}`def-semiprimary`), and $R$ is its Jacobson radical. Indeed, $R\subseteq\mathrm{rad}\,B$ by {prf:ref}`lem-nil-radical`. The simple
left $S$-modules are simple $B$-modules, so the image of $\mathrm{rad}\,B$ in $S$ annihilates them and lies in $\mathrm{rad}\,S$, which is
zero by {prf:ref}`thm-semisimple-j-semisimple`. Conversely, every semiprimary ring $B$ has these properties with $R=\mathrm{rad}\,B$. Left
artinian and right artinian rings are semiprimary ({prf:ref}`thm-hopkins-levitzki`).

:::{prf:lemma} Modules modulo a nilpotent ideal
:label: lem-modules-modulo-a-nilpotent-ideal

Let $B$ be a ring, $R$ an ideal of $B$, $S=B/R$, and $M$ a right $B$-module.

1. There is an isomorphism $M\otimes_BS\to M/MR$, $x\otimes(b+R)\mapsto xb+MR$, which is natural in $M$.
1. Suppose that $R$ is nilpotent. If $N$ is a submodule of $M$ with $N+MR=M$, then $N=M$. In particular $M=0$ if $MR=M$.
1. Suppose that $R$ is nilpotent and $S$ is semisimple. There are a projective $B$-module $P$ and a surjective homomorphism $p\colon P\to M$
   with $\ker p\subseteq PR$.
1. Suppose that $R$ is nilpotent and $S$ is semisimple. If $\mathrm{Tor}_1^B(M,S)=0$, then $M$ is projective.
:::

:::{prf:proof}
(1) The formula defines a homomorphism of abelian groups, since $xb+MR$ depends only on $x$ and on $b+R$, is additive in both, and has the
same value for $(xa,b+R)$ and $(x,ab+R)$. If $x\in M$ and $r\in R$, then $xr\otimes(1+R)=x\otimes(r+R)=0$. So there is a homomorphism
$M/MR\to M\otimes_BS$ with $x+MR\mapsto x\otimes(1+R)$. The two homomorphisms are inverse to each other, because
$x\otimes(b+R)=xb\otimes(1+R)$. The naturality is clear from the formula.

(2) From $M=N+MR$ and $NR\subseteq N$ we get $MR^j\subseteq NR^j+MR^{j+1}\subseteq N+MR^{j+1}$ for all $j\geq0$, and hence $M=N+MR^m$ for
all $m\geq1$, by induction. For $R^m=0$ this gives $M=N$. The second assertion is the case $N=0$.

(3) The $S$-module $M/MR$ is semisimple, by {prf:ref}`thm-semisimple-ring` for $S^{\mathrm{op}}$, which is semisimple by
{prf:ref}`cor-left-right-semisimple`. So it is the direct sum of simple submodules $C_i$ with $i\in I$, by
{prf:ref}`prop-semisimple-module`. Let $i\in I$, and let $x_i\in C_i$ be a nonzero element. The homomorphism $S\to C_i$ with $s\mapsto x_is$
is surjective, and its kernel $K_i$ has a complement $L_i\cong C_i$ in the semisimple right $S$-module $S$. We write $1=k_i+f_i$ with
$k_i\in K_i$ and $f_i\in L_i$. For $y\in L_i$ we have $k_iy=y-f_iy\in K_i\cap L_i=0$, so $f_iy=y$. For $y=f_i$ this shows that $f_i$ is
idempotent, and $L_i=f_iS$. By {prf:ref}`lem-lifting-of-idempotents` there is an idempotent $e_i\in B$ whose image in $S$ is $f_i$.

The $B$-module $e_iB$ is a direct summand of $B=e_iB\oplus(1-e_i)B$. So $P=\bigoplus_{i\in I}e_iB$ is projective by
{prf:ref}`prop-projective-modules-are-direct-summands`. We have $(e_iB)R=e_iR=e_iB\cap R$, since an element $r$ of $e_iB\cap R$ satisfies
$r=e_ir$. So $e_iB/(e_iB)R\cong f_iS\cong C_i$, and there is an isomorphism $\varphi\colon P/PR\to M/MR$. As $P$ is projective and $M\to
M/MR$ is surjective, there is a homomorphism $p\colon P\to M$ with $p(x)+MR=\varphi(x+PR)$ for all $x\in P$. Then $p(P)+MR=M$, and $p(P)=M$
by (2). If $p(x)=0$, then $\varphi(x+PR)=0$ and $x\in PR$.

(4) Let $p\colon P\to M$ be as in (3) and $L=\ker p$. By {prf:ref}`thm-balance-of-tor`(4), {prf:ref}`prop-tor-ext`(1), and (1) the sequence

$$
\mathrm{Tor}_1^B(M,S)\to L/LR\to P/PR
$$

is exact, where the second homomorphism is induced by the inclusion of $L$ in $P$. It is zero because $L\subseteq PR$. As
$\mathrm{Tor}_1^B(M,S)=0$, it follows that $L/LR=0$. So $L=0$ by (2), and $M\cong P$ is projective.
:::

:::{prf:proposition} Global dimension and the semisimple quotient
:label: prop-global-dimension-and-nilpotent-ideals

Let $B$ be a ring with a nilpotent ideal $R$ such that $S=B/R$ is semisimple. Then

$$
\operatorname{gldim}B=\operatorname{pd}_B(S),
$$

where $S$ is regarded as a right $B$-module. If $B\neq0$, this is the largest of the projective dimensions of the simple right $B$-modules.
:::

:::{prf:proof}
Let $m\geq1$ with $R^m=0$, let $M$ be a $B$-module, and let $M_i=MR^{m-i}$ for $0\leq i\leq m$, with $R^0=B$. So $0=M_0\subseteq
M_1\subseteq\cdots\subseteq M_m=M$. The modules $N_i=M_i/M_{i-1}$ satisfy $N_iR=0$, so they are $S$-modules. As $S$ is right semisimple
({prf:ref}`cor-left-right-semisimple`), $N_i$ is a projective $S$-module by {prf:ref}`thm-semisimple-ring` for $S^{\mathrm{op}}$. So $N_i$
is isomorphic to a direct summand of a direct sum of copies of $S$, by {prf:ref}`prop-projective-modules-are-direct-summands`(2), as an
$S$-module and hence as a $B$-module. By {prf:ref}`prop-projective-dimension-and-exact-sequences`(4),
$\operatorname{pd}_B(N_i)\leq\operatorname{pd}_B(S)$, and by part (3) of the same proposition
$\operatorname{pd}_B(M)\leq\operatorname{pd}_B(S)$. This proves $\operatorname{gldim}B\leq\operatorname{pd}_B(S)$, and the opposite
inequality follows from the definition.

Let $B\neq0$. Then $S\neq0$, since otherwise $1\in R$ and $1=1^m=0$ in $B$. By {prf:ref}`prop-semisimple-module` the right $S$-module $S$ is
a direct sum of simple submodules, and finitely many of them suffice because $S$ is generated by $1$. These are simple as $B$-modules, and
by {prf:ref}`prop-projective-dimension-and-exact-sequences`(4) the number $\operatorname{pd}_B(S)$ is the largest of their projective
dimensions. No projective dimension of a $B$-module is larger than $\operatorname{gldim}B=\operatorname{pd}_B(S)$.
:::

:::{prf:example} Triangular matrices
:label: ex-global-dimension-of-triangular-matrix-rings

Let $k$ be a division ring, $n\geq2$, and $B$ the ring of the upper triangular $n\times n$ matrices over $k$. Then
$\operatorname{gldim}B=1$. The ideal $R$ of the strictly upper triangular matrices is nilpotent, it is the Jacobson radical of $B$, and
$S=B/R\cong k\times\cdots\times k$ is semisimple ({prf:ref}`ex-radicals`(2)). Let $E_{ij}$ be the matrix with the entry $1$ in the place
$(i,j)$ and $0$ elsewhere. The right $B$-module $E_{ii}B$ consists of the matrices in $B$ whose rows other than the $i$-th one are zero. It
is a direct summand of $B$ and so projective. For $i<n$ the map $E_{i+1,i+1}B\to E_{ii}R$, $y\mapsto E_{i,i+1}y$, is an isomorphism of right
$B$-modules, since it moves the row with the index $i+1$ to the place $i$. As $E_{nn}R=0$, the module $R=\bigoplus_{i<n}E_{ii}R$ is
projective. The sequence $0\to R\to B\to S\to0$ shows that $\operatorname{pd}_B(S)\leq1$, and $\operatorname{gldim}B\leq1$ by
{prf:ref}`prop-global-dimension-and-nilpotent-ideals`. The ring $B$ is not semisimple by {prf:ref}`thm-semisimple-j-semisimple`, because its
radical $R$ is not zero. So $\operatorname{gldim}B=1$ by {prf:ref}`prop-global-dimension-zero`.
:::

:::{prf:theorem} Global dimension and Tor
:label: thm-global-dimension-from-tor

Let $B$ be a ring with a nilpotent ideal $R$ such that $S=B/R$ is semisimple.

1. Let $M$ be a right $B$-module and $n\in\mathbb{N}$. Then $\operatorname{pd}_B(M)\leq n$ if and only if $\mathrm{Tor}_{n+1}^B(M,S)=0$.
   Moreover,

   $$
     \operatorname{pd}_B(M)=\sup\{n\in\mathbb{N}:\mathrm{Tor}_n^B(M,S)\neq0\}.
   $$
1. For $n\in\mathbb{N}$, $\operatorname{gldim}B\leq n$ if and only if $\mathrm{Tor}_{n+1}^B(S,S)=0$. Moreover,

   $$
     \operatorname{gldim}B=\sup\{n\in\mathbb{N}:\mathrm{Tor}_n^B(S,S)\neq0\}.
   $$
:::

:::{prf:proof}
(1) If $\operatorname{pd}_B(M)\leq n$, then $M$ has a projective resolution $P$ with $P_k=0$ for all $k>n$, and
$\mathrm{Tor}_k^B(M,S)=H_k(P\otimes_BS)=0$ for all $k>n$.

Conversely, suppose that $\mathrm{Tor}_{n+1}^B(M,S)=0$. By {prf:ref}`prop-free-resolutions` there is an exact sequence $0\to K\to
P_{n-1}\to\cdots\to P_0\to M\to0$ with projective modules $P_0,\dots,P_{n-1}$, where $K=M$ if $n=0$. As in the proof of
{prf:ref}`thm-characterisation-of-projective-dimension` it consists of exact sequences $0\to K_{i+1}\to P_i\to K_i\to0$ for $0\leq i<n$,
with $K_0=M$ and $K_n\cong K$. Since $\mathrm{Tor}_k^B(P_i,S)=0$ for all $k\geq1$, by {prf:ref}`thm-balance-of-tor`(2), the long exact
sequences of {prf:ref}`thm-balance-of-tor`(4) give

$$
\mathrm{Tor}_1^B(K_n,S)\cong\mathrm{Tor}_2^B(K_{n-1},S)\cong\cdots\cong\mathrm{Tor}_{n+1}^B(K_0,S)=0.
$$

So $K$ is projective by {prf:ref}`lem-modules-modulo-a-nilpotent-ideal`(4), and $\operatorname{pd}_B(M)\leq n$ by
{prf:ref}`thm-characterisation-of-projective-dimension`.

Let $T$ be the set of all $n\in\mathbb{N}$ with $\mathrm{Tor}_n^B(M,S)\neq0$. If $M=0$, then $T$ is empty, and both sides of the formula are
$-\infty$. Let $M\neq0$. By {prf:ref}`prop-tor-ext`(1) and {prf:ref}`lem-modules-modulo-a-nilpotent-ideal`(1), $\mathrm{Tor}_0^B(M,S)\cong
M/MR$, and this group is not zero by {prf:ref}`lem-modules-modulo-a-nilpotent-ideal`(2). So $0\in T$. If $\operatorname{pd}_B(M)=\infty$,
then $n+1\in T$ for every $n\in\mathbb{N}$ by the first assertion, and $\sup T=\infty$. If $\operatorname{pd}_B(M)=d\in\mathbb{N}$, then no
$k>d$ is in $T$, and $d\in T$: this has been shown for $d=0$, and for $d\geq1$ it follows from the first assertion for $n=d-1$. So $\sup
T=d$.

(2) By {prf:ref}`prop-global-dimension-and-nilpotent-ideals`, $\operatorname{gldim}B=\operatorname{pd}_B(S)$. So the assertion is (1) for
the right $B$-module $M=S$.
:::

By the first assertion in (2) the groups $\mathrm{Tor}_n^B(S,S)$ are zero for all $n>m$ as soon as $\mathrm{Tor}_m^B(S,S)=0$ for one
$m\geq1$. The hypothesis that $R$ is nilpotent cannot be omitted. For $B=\mathbb{Z}\times\mathbb{F}_2$ and $R=\mathbb{Z}\times0$ the ring
$S=B/R\cong\mathbb{F}_2$ is semisimple, and it is a direct summand of the $B$-module $B$. So $\mathrm{Tor}_n^B(S,S)=0$ for all $n\geq1$. But
the ideals $2^j\mathbb{Z}\times0$ form a strictly descending sequence, so $B$ is not artinian, it is not semisimple by
{prf:ref}`thm-semisimple-j-semisimple`, and $\operatorname{gldim}B\geq1$ by {prf:ref}`prop-global-dimension-zero`.

:::{prf:corollary} Left and right global dimension of a semiprimary ring
:label: cor-left-and-right-global-dimension

Let $B$ be a semiprimary ring, for instance a left artinian or a right artinian ring. Then the left global dimension of $B$ is equal to its
right global dimension, that is, $\operatorname{gldim}B^{\mathrm{op}}=\operatorname{gldim}B$.
:::

:::{prf:proof}
Let $R=\mathrm{rad}\,B$ and $S=B/R$. Then $R$ is a nilpotent ideal of $B$ and of $B^{\mathrm{op}}$, and the rings $S$ and
$B^{\mathrm{op}}/R=S^{\mathrm{op}}$ are semisimple ({prf:ref}`cor-left-right-semisimple`). So {prf:ref}`thm-global-dimension-from-tor`(2)
applies to $B$ and to $B^{\mathrm{op}}$, and it suffices to show that $\mathrm{Tor}_n^{B^{\mathrm{op}}}(S,S)\cong\mathrm{Tor}_n^B(S,S)$ for
all $n$. Let $Q$ be a projective resolution of the left $B$-module $S$. It is also a projective resolution of $S$ as a right
$B^{\mathrm{op}}$-module. The maps $y\otimes x\mapsto x\otimes y$ are isomorphisms $Q_n\otimes_{B^{\mathrm{op}}}S\cong S\otimes_BQ_n$, which
commute with the differentials. So

$$
\mathrm{Tor}_n^{B^{\mathrm{op}}}(S,S)=H_n(Q\otimes_{B^{\mathrm{op}}}S)\cong H_n(S\otimes_BQ)\cong\mathrm{Tor}_n^B(S,S),
$$

where the last isomorphism is {prf:ref}`thm-balance-of-tor`(1). Left artinian rings are semiprimary by {prf:ref}`thm-hopkins-levitzki`. If
$B$ is right artinian, then $B^{\mathrm{op}}$ is left artinian, and the assertion for $B^{\mathrm{op}}$ is the assertion for $B$.
:::

:::{prf:remark} Rings with different left and right global dimensions
:label: rem-left-and-right-global-dimension

For other rings the two dimensions can be different. The ring $B$ of the matrices

$$
\begin{pmatrix}a&b\\0&c\end{pmatrix}\qquad\text{with }a\in\mathbb{Z}\text{ and }b,c\in\mathbb{Q}
$$

has right global dimension $1$ and left global dimension $2$, which is stated here without proof. The matrices with $a=c=0$ form a nilpotent
ideal, but the quotient $\mathbb{Z}\times\mathbb{Q}$ is not semisimple.
:::

(sec-relative-bar-resolution)=
## The relative bar resolution

:::{prf:definition} Relative bar resolution
:label: def-relative-bar-resolution

Let $B$ be a ring with a subring $S$ and an ideal $R$ such that $B=S\oplus R$ as an abelian group. The projection $\varepsilon\colon B\to S$
with the kernel $R$ is a homomorphism of rings, and we regard $S$ as a right and as a left $B$-module by means of $\varepsilon$. Then
$S\cong B/R$. Let $R^{\otimes0}=S$, and for $n\geq1$ let

$$
R^{\otimes n}=R\otimes_SR\otimes_S\cdots\otimes_SR
$$

with $n$ factors, that is, the abelian group with the generators $x_1\otimes\cdots\otimes x_n$ for $x_1,\dots,x_n\in R$, which are additive
in each $x_i$ and satisfy $\cdots\otimes x_is\otimes x_{i+1}\otimes\cdots=\cdots\otimes x_i\otimes sx_{i+1}\otimes\cdots$ for $s\in S$ and
$1\leq i<n$. It is a right $S$-module by the multiplication of $x_n$ with elements of $S$.

The *relative bar resolution* of $S$ consists of the right $B$-modules $P_n=R^{\otimes n}\otimes_SB$ for $n\geq0$, where
$P_0=S\otimes_SB=B$, the augmentation $\varepsilon\colon P_0\to S$, and the homomorphisms $d_n\colon P_n\to P_{n-1}$ for $n\geq1$ with

$$
\begin{aligned}
d_n(x_1\otimes\cdots\otimes x_n\otimes b)={}&\sum_{i=1}^{n-1}(-1)^{i-1}x_1\otimes\cdots\otimes x_ix_{i+1}\otimes\cdots\otimes x_n\otimes b\\
&+(-1)^{n-1}x_1\otimes\cdots\otimes x_{n-1}\otimes x_nb.
\end{aligned}
$$ (eq-relative-bar-differential)

In particular $d_1(x_1\otimes b)=x_1b$. The *relative bar complex* $C$ consists of the groups $C_n=R^{\otimes n}$ for $n\geq0$ and the
homomorphisms $\partial_n\colon C_n\to C_{n-1}$ for $n\geq1$ with $\partial_1=0$ and

$$
\partial_n(x_1\otimes\cdots\otimes x_n)=\sum_{i=1}^{n-1}(-1)^{i-1}x_1\otimes\cdots\otimes x_ix_{i+1}\otimes\cdots\otimes x_n\qquad(n\geq2).
$$
:::

The homomorphisms $d_n$ and $\partial_n$ are well defined. Every summand is additive in each variable, its factors $x_ix_{i+1}$ are in $R$,
and it does not change if an element of $S$ is moved from one side of a tensor sign to the other, because the multiplication of $B$ is
associative. The following proposition shows that $C$ is a complex and that $P$ is a resolution of $S$.

:::{prf:proposition} Properties of the relative bar resolution
:label: prop-relative-bar-resolution

Let $B$ be a ring with a subring $S$ and an ideal $R$ such that $B=S\oplus R$, and let $P$ and $C$ be as in
{prf:ref}`def-relative-bar-resolution`.

1. The modules $P_n$ with the homomorphisms $d_n$ and the augmentation $\varepsilon$ form a resolution of the right $B$-module $S$. As a
   complex of right $S$-modules, the exact sequence $\cdots\to P_1\to P_0\to S\to0$ is contractible.
1. The groups $C_n$ with the homomorphisms $\partial_n$ form a chain complex, which is isomorphic to $P\otimes_BS$.
1. Suppose that $S$ is semisimple. Then the $B$-modules $P_n$ are projective, and $\mathrm{Tor}_n^B(S,S)\cong H_n(C)$ for all $n\geq0$. In
   particular $\mathrm{Tor}_0^B(S,S)\cong S$ and $\mathrm{Tor}_1^B(S,S)\cong R/R^2$.
1. Suppose that $S$ is semisimple and $R$ is nilpotent. Then

   $$
     \operatorname{gldim}B=\sup\{n\in\mathbb{N}:H_n(C)\neq0\}.
   $$

   If moreover $R^{\otimes n}=0$ for some $n\geq1$, then $\operatorname{gldim}B<n$.
:::

:::{prf:proof}
(1) Let $P_{-1}=S$ and $d_0=\varepsilon$, let $s_{-1}\colon S\to P_0=B$ be the inclusion, and for $n\geq0$ let

$$
s_n\colon P_n\to P_{n+1},\qquad s_n(x_1\otimes\cdots\otimes x_n\otimes b)=(-1)^nx_1\otimes\cdots\otimes x_n\otimes(b-\varepsilon(b))\otimes1.
$$

This is well defined, because $sb-\varepsilon(sb)=s(b-\varepsilon(b))$ for $s\in S$, and it is a homomorphism of right $S$-modules, because
$(bs-\varepsilon(bs))\otimes1=(b-\varepsilon(b))s\otimes1=(b-\varepsilon(b))\otimes s$. We show that

$$
\varepsilon s_{-1}=\mathrm{id}_S\qquad\text{and}\qquad d_{n+1}s_n+s_{n-1}d_n=\mathrm{id}_{P_n}\quad\text{for all }n\geq0.
$$ (eq-relative-bar-contraction)

The first equation is clear, and the second one for $n=0$ is $(b-\varepsilon(b))+\varepsilon(b)=b$. Let $n\geq1$, let $x_1,\dots,x_n\in R$
and $b\in B$, and let $r=b-\varepsilon(b)\in R$. We write $\xi=x_1\otimes\cdots\otimes x_n$ and $\xi'=x_1\otimes\cdots\otimes x_{n-1}$,
where $\xi'=1\in S$ if $n=1$, and

$$
\eta=\sum_{i=1}^{n-1}(-1)^{i-1}x_1\otimes\cdots\otimes x_ix_{i+1}\otimes\cdots\otimes x_n .
$$

Then

$$
\begin{aligned}
d_{n+1}s_n(\xi\otimes b)&=(-1)^nd_{n+1}(\xi\otimes r\otimes1)\\
&=(-1)^n\eta\otimes r\otimes1-\xi'\otimes x_nr\otimes1+\xi\otimes r .
\end{aligned}
$$

Moreover $d_n(\xi\otimes b)=\eta\otimes b+(-1)^{n-1}\xi'\otimes x_nb$, where $\varepsilon(x_nb)=0$ and $x_nb=x_nr+x_n\varepsilon(b)$. So

$$
\begin{aligned}
s_{n-1}d_n(\xi\otimes b)&=(-1)^{n-1}\eta\otimes r\otimes1+\xi'\otimes x_nb\otimes1\\
&=(-1)^{n-1}\eta\otimes r\otimes1+\xi'\otimes x_nr\otimes1+\xi\otimes\varepsilon(b),
\end{aligned}
$$

since $x_n\varepsilon(b)\otimes1=x_n\otimes\varepsilon(b)$. The sum of the two expressions is $\xi\otimes
r+\xi\otimes\varepsilon(b)=\xi\otimes b$. This proves {eq}`eq-relative-bar-contraction`.

We show by induction on $n$ that $d_nd_{n+1}=0$ for all $n\geq0$. We have $\varepsilon d_1(x_1\otimes b)=\varepsilon(x_1b)=0$. Let $n\geq1$
and $d_{n-1}d_n=0$. By {eq}`eq-relative-bar-contraction` for $n$ and for $n-1$,

$$
d_nd_{n+1}s_n=d_n-d_ns_{n-1}d_n=d_n-(\mathrm{id}-s_{n-2}d_{n-1})d_n=s_{n-2}d_{n-1}d_n=0.
$$

The right $B$-module $P_{n+1}$ is generated by the elements $x_1\otimes\cdots\otimes x_{n+1}\otimes1$ with $x_1,\dots,x_{n+1}\in R$. Such an
element is equal to $(-1)^ns_n(x_1\otimes\cdots\otimes x_n\otimes x_{n+1})$, since $\varepsilon(x_{n+1})=0$. So $d_nd_{n+1}$ vanishes on a
set of generators of $P_{n+1}$, and it is zero because it is a homomorphism of $B$-modules. Hence the sequence $\cdots\to P_1\to P_0\to
S\to0$ is a complex of right $B$-modules. By {eq}`eq-relative-bar-contraction` it is contractible as a complex of right $S$-modules, so it
is exact by {prf:ref}`prop-chain-homotopy`(2).

(2) By associativity and because $B\otimes_BS\cong S$, there are isomorphisms

$$
P_n\otimes_BS=(R^{\otimes n}\otimes_SB)\otimes_BS\cong R^{\otimes n}\otimes_SS\cong R^{\otimes n},
$$

under which $x_1\otimes\cdots\otimes x_n\otimes b\otimes s$ corresponds to $x_1\otimes\cdots\otimes x_n\varepsilon(b)s$ for $n\geq1$, and
$b\otimes s$ to $\varepsilon(b)s$ for $n=0$. The last summand in {eq}`eq-relative-bar-differential` is mapped to zero, since
$\varepsilon(x_nb)=0$. The other summands give $\partial_n$. So the isomorphisms carry the complex $P\otimes_BS$ to $C$.

(3) The ring $S$ is right semisimple ({prf:ref}`cor-left-right-semisimple`), so the right $S$-module $R^{\otimes n}$ is projective by
{prf:ref}`thm-semisimple-ring` for $S^{\mathrm{op}}$. By {prf:ref}`prop-projective-modules-are-direct-summands`(2) there is a right
$S$-module $V$ such that $R^{\otimes n}\oplus V$ is a direct sum of copies of $S$. Then $P_n\oplus(V\otimes_SB)$ is a direct sum of copies
of $S\otimes_SB=B$, and $P_n$ is projective. So $P$ is a projective resolution of $S$ by (1), and
$\mathrm{Tor}_n^B(S,S)=H_n(P\otimes_BS)\cong H_n(C)$ by (2). As $\partial_1=0$ and the image of $\partial_2$, with $\partial_2(x_1\otimes
x_2)=x_1x_2$, is $R^2$, we have $H_0(C)=S$ and $H_1(C)=R/R^2$.

(4) Under the isomorphism $S\cong B/R$ the $B$-module structures of $S$ are those of $B/R$. So the formula is
{prf:ref}`thm-global-dimension-from-tor`(2) with (3). If $R^{\otimes n}=0$ with $n\geq1$, then $C_k=R^{\otimes k}=0$ and $H_k(C)=0$ for all
$k\geq n$.
:::

If $R$ is nilpotent, the groups $R^{\otimes n}$ need not be zero for large $n$. The following example contains an algebra with $R^2=0$ and
$R^{\otimes n}\neq0$ for all $n$.

:::{prf:example} Algebras of every global dimension
:label: ex-algebras-of-given-global-dimension

Let $k$ be a field.

1. Let $n\geq1$, and let $B$ be the $k$-algebra with the basis $e_0,\dots,e_n,v_1,\dots,v_n$ in which

   $$
     e_ie_i=e_i\quad(0\leq i\leq n),\qquad e_{i-1}v_i=v_i=v_ie_i\quad(1\leq i\leq n),
   $$

   and all other products of two elements of the basis are zero. It is associative, because it is isomorphic to a subalgebra of the matrix
   algebra $M_{n+1}(k[t]/(t^2))$, where the rows and the columns have the indices $0,\dots,n$. The isomorphism maps $e_i$ to $E_{ii}$ and
   $v_i$ to $tE_{i-1,i}$. The unit element is $e_0+\dots+e_n$. The subalgebra $S=ke_0\oplus\dots\oplus ke_n\cong k^{n+1}$ is semisimple,
   $R=kv_1\oplus\dots\oplus kv_n$ is an ideal with $R^2=0$, and $B=S\oplus R$. For a right $S$-module $V$ and a left $S$-module $W$ the
   group $V\otimes_SW$ is the direct sum of the tensor products of $Ve_i$ and $e_iW$ over $k$ for $0\leq i\leq n$. As $v_i=e_{i-1}v_ie_i$,
   it follows by induction that for $m\geq1$ the vector space $R^{\otimes m}$ has the basis

   $$
     v_{j+1}\otimes v_{j+2}\otimes\cdots\otimes v_{j+m}\qquad(0\leq j\leq n-m).
   $$

   Since $R^2=0$, all differentials of the relative bar complex are zero. So $\mathrm{Tor}_m^B(S,S)$ has the dimension $n+1-m$ for $1\leq
   m\leq n$, it is zero for $m>n$, and $\operatorname{gldim}B=n$. For $n=1$ the algebra $B$ is isomorphic to the algebra of the upper
   triangular $2\times2$ matrices over $k$.
1. Let $B=k[x]/(x^2)$, with $S=k$ and $R=kx$. Every $R^{\otimes m}$ is a tensor product of one-dimensional vector spaces over $k$, and the
   differentials are zero because $R^2=0$. So $\mathrm{Tor}_m^B(k,k)\cong k$ for all $m\geq0$, and $\operatorname{gldim}B=\infty$.
1. Let $B=\mathbb{Z}/4$ and $R=2\mathbb{Z}/4$. The quotient $S=\mathbb{Z}/2$ is a field, and it is not a subring of $B$, so there is no
   relative bar resolution. But the multiplication by $2$ on $\mathbb{Z}/4$ has the kernel and the image $R$, so there is a projective
   resolution $P$ of $S$ with $P_m=\mathbb{Z}/4$ for all $m\geq0$ in which all differentials are the multiplication by $2$. The
   differentials of $P\otimes_BS$ are zero. So $\mathrm{Tor}_m^B(S,S)\cong\mathbb{Z}/2$ for all $m\geq0$, and
   $\operatorname{gldim}\mathbb{Z}/4=\infty$ by {prf:ref}`thm-global-dimension-from-tor`.
:::

% history

Free resolutions of finite length appear in a paper of Hilbert of 1890, whose theorem on syzygies says that the minimal free resolution of a
finitely generated graded module over a polynomial ring in $n$ variables over a field has at most the length $n$ (Section 3.2 of
{cite}`Weibel1999`). Projective modules were defined in the book of Cartan and Eilenberg of 1956 {cite:p}`CartanEilenberg1956`. It defines
the projective dimension of a module as the length of its shortest projective resolution, characterises it by the vanishing of Ext groups,
and introduces the left and the right global dimension of a ring and the weak global dimension, which belongs to Tor in the same way. The
semisimple rings are described there as the rings of global dimension $0$ (Section 3.3 of {cite}`Weibel1999`).

Auslander proved in a paper of 1955 that the left and the right global dimension of a Noetherian ring are equal to the weak one
{cite:p}`Auslander1955`, (Section 4.2, p. 817 of {cite}`Weibel1999`). The theorem that the global dimension is the supremum of the
projective dimensions of the cyclic modules is also due to Auslander (Chapter VII, Corollary 1.5, p. 203 of {cite}`MacLane1995`), and so is,
according to Lam, the formula $\operatorname{gldim}B=\operatorname{pd}_B(B/\mathrm{rad}\,B)$ for a semiprimary ring $B$ of
{prf:ref}`prop-global-dimension-and-nilpotent-ideals` (Theorem 5.72, p. 188 of {cite}`Lam1999`). Lam also attributes to Bass
{cite:p}`Bass1960` the theorem that the flat and the projective dimension of a module over a right perfect ring are equal, and deduces from
it the equality of the left and the right global dimension of a semiprimary ring (Theorem 5.70 and Corollary 5.71, pp. 187–188 of
{cite}`Lam1999`). According to Mochizuki, the criterion of {prf:ref}`thm-global-dimension-from-tor`(1), over the larger class of the perfect
rings, is a theorem of Eilenberg of 1956 {cite:p}`Eilenberg1956`, and so is the statement that the global dimension of a perfect ring $B$ is
at most $n$ if and only if $\operatorname{pd}_B(B/\mathrm{rad}\,B)\leq n$ (Propositions 2.4 and 2.5, p. 251 of {cite}`Mochizuki1965`).
Kaplansky constructed a ring whose left and right global dimensions differ by $1$ (Chapter VII, Section 1, p. 203 of {cite}`MacLane1995`).
The ring in {prf:ref}`rem-left-and-right-global-dimension` is an example of Small (Section 5D, p. 185 of {cite}`Lam1999`).

Relative homological algebra, for a ring and a subring, is the subject of a paper of Hochschild of 1956. It constructs for every module a
standard resolution by relatively projective modules, which begins with the tensor product of the ring and the module over the subring and
continues in the same way with the kernels, and it defines relative Tor and Ext groups with it (Section 2, p. 250 of
{cite}`Hochschild1956`). Mac Lane's book describes a resolution of this kind with explicit differentials and calls it the bar resolution; it
also mentions the normalised form, and for an augmented algebra over a commutative ring it describes the smaller complex that arises by
tensoring with this ring (Chapter IX, Section 8, and Chapter X, Section 2 of {cite}`MacLane1995`). If the subring is semisimple, relatively
projective modules are projective, and the relative bar resolution computes the ordinary Tor groups. Resolutions of this kind over a
semisimple subalgebra are a standard tool for algebras given by quivers; Ames, Cagliero, and Tirao use one for truncated quiver algebras,
and refer for it to Cibils (Section 3.1 of the version on arXiv of {cite}`AmesCaglieroTirao2009`).

Lam's book proves for a commutative Noetherian local ring $B$ with the residue field $k$ that $\operatorname{gldim}B\leq n$ if and only if
$\mathrm{Tor}_{n+1}^B(k,k)=0$ (Corollary 5.83, p. 194 of {cite}`Lam1999`). For semiprimary rings Saorín derives from the theorem on simple
modules that the global dimension is finite if and only if $\mathrm{Ext}^n_B(S,S)=0$ for some $n>0$, where $S=B/\mathrm{rad}\,B$ (p. 2 of
the version on arXiv of {cite}`Saorin2005`). The formula of {prf:ref}`thm-global-dimension-from-tor`(2) with the groups
$\mathrm{Tor}_n^B(S,S)$, which follows from the two theorems of Eilenberg, and the relative bar complex in the form of
{prf:ref}`def-relative-bar-resolution`, are used in a preprint of Lupini on Mackey functors, which has not been refereed (Section 4.1 of
{cite}`LupiniMackeyFunctors2026`). There $B$ is the algebra of a finite category over a field, and $S$ is the subalgebra spanned by the
isomorphisms. The proof in the preprint uses minimal resolutions. The proof given here uses {prf:ref}`lem-modules-modulo-a-nilpotent-ideal`
instead, which does not need that $S$ is a subring of $B$.

The statements on projective and global dimension follow the books of Mac Lane (Chapter VII, Section 1 of {cite}`MacLane1995`) and Lam
(Sections 5A, 5E, and 5F of {cite}`Lam1999`).

% formalisation-note

Mathlib contains the projective dimension of the objects of an abelian category (by Joël Riou and Nailin Guan), in
`Mathlib/CategoryTheory/Abelian/Projective/Dimension.lean`. It is defined there by the vanishing of Ext groups, with the value $-\infty$,
written $\bot$, for zero objects. The global dimension is in Tau Ceti, in the directory `TauCeti`: for abelian categories in the file
`CategoryTheory/Abelian/GlobalDimension.lean`, and for left modules over a ring in `RingTheory/GlobalDimension.lean`. The directory
`RingTheory/GlobalDimension` contains the formula for semiprimary rings and the equality of the left and the right global dimension for
Noetherian rings, and `RingTheory/Morita/GlobalDimension.lean` the invariance under Morita equivalence. In
`CategoryTheory/Preadditive/ModCat` the file `LeftPerfect/GlobalDimension.lean` contains the criterion of
{prf:ref}`thm-global-dimension-from-tor`(1) for modules over left perfect preadditive categories. No declarations were found for the formula
with the groups $\mathrm{Tor}_n^B(S,S)$ alone, for the equality of the left and the right global dimension of semiprimary rings, and for the
relative bar resolution.
