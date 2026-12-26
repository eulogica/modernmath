(sec-grothendieck-group-of-a-ring)=
# The Grothendieck group $K_0$ of a ring

Finitely generated projective modules over a ring $R$, the direct summands of the modules $R^n$, can be added
by taking direct sums. The group $K_0(R)$ is made from their isomorphism classes with this addition, in
the way in which the group of the integers is made from the natural numbers: one adds formal
differences. For a field $F$ the isomorphism class of a finitely generated module is given by its
dimension, and $K_0(F)$ is the group $\mathbb{Z}$, with the class of $F$ corresponding to $1$. The ring of
the $2\times2$ matrices over $F$ is the direct sum of two copies of a projective module $V$, the module of
the row vectors of length $2$. Its group $K_0$ is again $\mathbb{Z}$, but now the class of $V$ corresponds to $1$
and the class of the ring to $2$ ({prf:ref}`ex-k0-of-matrix-rings-over-a-field`).

This page contains the group completion of a commutative monoid and its universal property
({prf:ref}`def-group-completion` and {prf:ref}`thm-universal-property-of-the-group-completion`);
projective modules, which are the direct summands of free modules and, if they are finitely generated, the
images of idempotent matrices ({prf:ref}`def-projective-module`,
{prf:ref}`prop-projective-modules-are-direct-summands`, and
{prf:ref}`prop-projective-modules-and-idempotent-matrices`); the group $K_0(R)$, in which two modules
have the same class if and only if they are stably isomorphic ({prf:ref}`def-k0-of-a-ring` and
{prf:ref}`thm-stable-isomorphism`); the classes of the free modules
({prf:ref}`prop-classes-of-free-modules`); the reason for the restriction to finitely generated
modules ({prf:ref}`prop-eilenberg-swindle`); the homomorphisms that ring homomorphisms induce, and the
groups of products and direct limits ({prf:ref}`prop-functoriality-of-k0`,
{prf:ref}`prop-k0-of-a-product`, and {prf:ref}`thm-k0-of-a-direct-limit`); the case of local rings
and of principal ideal domains, in which projective modules are free
({prf:ref}`thm-projective-modules-over-local-rings` and
{prf:ref}`thm-projective-modules-over-principal-ideal-domains`); the invariance of $K_0$ under Morita
equivalence, with the groups of matrix rings and semisimple rings
({prf:ref}`thm-morita-invariance-of-k0` and {prf:ref}`cor-k0-of-a-semisimple-ring`); and the
invariance under quotients by nilpotent ideals ({prf:ref}`thm-k0-modulo-a-nilpotent-ideal`).

**Conventions.** On this page rings are associative with an identity element $1$ and need not be
commutative, homomorphisms of rings preserve $1$, and the zero ring is allowed. Modules are unital right
modules unless stated otherwise, and homomorphisms are written on the left of their arguments. The elements
of $R^n$ are columns. An $m\times n$ matrix over $R$ is also regarded as the homomorphism
$R^n\to R^m$ of right $R$-modules given by multiplication on the left, and all homomorphisms $R^n\to R^m$ are of
this form. The ring of the $n\times n$ matrices is denoted by $M_n(R)$, and its identity element by $1_n$. For
matrices $a$ and $b$ let $a\oplus b$ be the block diagonal matrix with the blocks $a$ and $b$. Monoids are
commutative and written additively, with the neutral element $0$, and homomorphisms of monoids preserve $0$.
The set $\mathbb{N}$ of the natural numbers contains $0$.

(sec-group-completion-of-a-monoid)=
## The group completion of a commutative monoid

:::{prf:definition} Group completion
:label: def-group-completion

Let $M$ be a commutative monoid. For $(m,n),(m',n')\in M\times M$ let
$$
(m,n)\sim(m',n')\quad\Longleftrightarrow\quad m+n'+p=m'+n+p\ \text{ for some }p\in M.
$$
The *group completion*, or *Grothendieck group*, $G(M)$ of $M$ is the set of the equivalence classes
of $\sim$, with the addition induced by the addition of $M\times M$. The class of $(m,0)$ is denoted by $[m]$.
For the fact that $\sim$ is an equivalence relation and that $G(M)$ is an abelian group see also
{prf:ref}`thm-universal-property-of-the-group-completion`(1).
:::

:::{prf:theorem} Universal property of the group completion
:label: thm-universal-property-of-the-group-completion

Let $M$ be a commutative monoid.

1. The relation $\sim$ is an equivalence relation, $G(M)$ is an abelian group, and $m\mapsto[m]$ is a
   homomorphism $M\to G(M)$. The class of $(m,n)$ is $[m]-[n]$, so every element of $G(M)$ is of this form. For
   $m,n\in M$, $[m]=[n]$ if and only if $m+p=n+p$ for some $p\in M$.
1. For every abelian group $A$ and every homomorphism $\varphi\colon M\to A$ of monoids there is exactly one
   homomorphism $\overline{\varphi}\colon G(M)\to A$ of groups with $\overline{\varphi}([m])=\varphi(m)$ for all
   $m\in M$.
1. For every homomorphism $\varphi\colon M\to N$ of commutative monoids there is exactly one homomorphism
   $G(\varphi)\colon G(M)\to G(N)$ with $G(\varphi)([m])=[\varphi(m)]$ for all $m\in M$. These homomorphisms
   satisfy $G(\mathrm{id}_M)=\mathrm{id}_{G(M)}$ and $G(\psi\varphi)=G(\psi)G(\varphi)$. The projections of
   $M\times N$ induce an isomorphism $G(M\times N)\to G(M)\times G(N)$.
1. Let $L$ be a submonoid of $M$ that is *cofinal*: for every $m\in M$ there is $m'\in M$ with
   $m+m'\in L$. Then every element of $G(M)$ is of the form $[m]-[l]$ with $m\in M$ and $l\in L$, and $[m]=[n]$ if
   and only if $m+l=n+l$ for some $l\in L$.
:::

:::{prf:proof}
(1) The relation is reflexive and symmetric. Let $(m,n)\sim(m',n')$ and $(m',n')\sim(m'',n'')$, with
$m+n'+p=m'+n+p$ and $m'+n''+q=m''+n'+q$. Then
$$
\begin{aligned}
m+n''+(n'+p+q)&=(m'+n+p)+n''+q\\
&=(m''+n'+q)+n+p=m''+n+(n'+p+q),
\end{aligned}
$$
so $(m,n)\sim(m'',n'')$. If two equations as in the definition are added, the result is again such an
equation, so the addition of $M\times M$ induces an addition of classes, which is associative and commutative. The class of
$(0,0)$ is neutral. As $(m+n,m+n)\sim(0,0)$, the class of $(n,m)$ is the inverse of the class of $(m,n)$. So $G(M)$
is an abelian group, and $m\mapsto[m]$ is a homomorphism. The class of $(m,n)$ is the sum of the classes of
$(m,0)$ and $(0,n)$, which is $[m]-[n]$. By the definition $(m,0)\sim(n,0)$ if and only if $m+p=n+p$ for some $p$.

(2) By (1) the only possibility is $\overline{\varphi}([m]-[n])=\varphi(m)-\varphi(n)$. This is well defined: if
$m+n'+p=m'+n+p$, then $\varphi(m)+\varphi(n')=\varphi(m')+\varphi(n)$, since $\varphi(p)$ can be cancelled in $A$.
It is a homomorphism because $\varphi$ is one.

(3) The first statement is (2) for the homomorphism $m\mapsto[\varphi(m)]$ from $M$ to $G(N)$, and the two equations follow from the
uniqueness. Let $i\colon M\to M\times N$ and $j\colon N\to M\times N$ be the inclusions $m\mapsto(m,0)$ and
$n\mapsto(0,n)$. The homomorphism $(x,y)\mapsto G(i)(x)+G(j)(y)$ from $G(M)\times G(N)$ to $G(M\times N)$ is inverse
to the homomorphism that the projections induce, because $[(m,0)]+[(0,n)]=[(m,n)]$.

(4) Let $m,n\in M$, and choose $n'$ with $n+n'\in L$. Then $[m]-[n]=[m+n']-[n+n']$. If $[m]=[n]$, there is $p$ with
$m+p=n+p$ by (1). Choose $p'$ with $l=p+p'\in L$. Then $m+l=n+l$. The converse follows from (1).
:::

:::{prf:corollary} Embedding of a cancellative monoid
:label: cor-embedding-of-a-cancellative-monoid

Let $M$ be a commutative monoid.

1. The homomorphism $M\to G(M)$ is injective if and only if $M$ is *cancellative*, that is, $m+p=n+p$ implies
   $m=n$ for all $m,n,p\in M$.
1. If there is an element $e\in M$ with $m+e=e$ for all $m\in M$, then $G(M)=0$.
:::

:::{prf:proof}
Both statements follow from {prf:ref}`thm-universal-property-of-the-group-completion`(1): $[m]=[n]$ if and only if
$m+p=n+p$ for some $p$. In (2) this holds for all $m$ and $n$, with $p=e$.
:::

The group completion of $\mathbb{N}$ is $\mathbb{Z}$. The monoid of the finite subsets of a set $X$ that contain
a given point, with the union as addition, is not cancellative if $X$ has at least two elements. In this monoid $A+A=A$ for every $A$, so its group
completion is zero.

(sec-projective-modules)=
## Projective modules

:::{prf:definition} Projective module
:label: def-projective-module

Let $R$ be a ring. A right $R$-module $P$ is *projective* if for every surjective homomorphism $g\colon M\to N$ of
right $R$-modules and every homomorphism $h\colon P\to N$ there is a homomorphism $f\colon P\to M$ with $gf=h$.
Projective left modules are defined in the same way.
:::

:::{prf:proposition} Projective modules are the direct summands of free modules
:label: prop-projective-modules-are-direct-summands

Let $R$ be a ring.

1. The direct sum of a family of right $R$-modules is projective if and only if every module of the family is projective.
1. For a right $R$-module $P$ the following are equivalent: $P$ is projective; every surjective homomorphism $M\to P$ has a
   right inverse; there is a module $Q$ such that $P\oplus Q$ is free.
1. A right $R$-module $P$ is projective and finitely generated if and only if there are a module $Q$ and $n\in\mathbb{N}$ with
   $P\oplus Q\cong R^n$. In that case $Q$ is projective and finitely generated as well.
:::

:::{prf:proof}
(1) Let $P=\bigoplus_{i\in I}P_i$ and let $g\colon M\to N$ be surjective. A homomorphism on $P$ is given by its restrictions to
the modules $P_i$, which can be chosen arbitrarily. If every $P_i$ is projective and $h\colon P\to N$ is given, choose a lift
$f_i\colon P_i\to M$ of each restriction $h|_{P_i}$. Together the $f_i$ give $f$ with $gf=h$. If $P$ is projective and $h\colon P_i\to N$ is given,
extend $h$ to $P$ by zero on the other summands, and restrict a lift of the extension to $P_i$.

(2) If $P$ is projective and $g\colon M\to P$ is surjective, a homomorphism $f$ with $gf=\mathrm{id}_P$ is a right inverse of $g$.
Assume that all surjective homomorphisms onto $P$ have right inverses. There are a free module $F$ and a surjective homomorphism
$g\colon F\to P$, and if $gf=\mathrm{id}_P$, then $F=f(P)\oplus\ker g\cong P\oplus\ker g$. For the last implication, the module $R$ is projective: given
$g\colon M\to N$ and $h\colon R\to N$ choose $m$ with $g(m)=h(1)$, and let $f(r)=mr$. By (1) free modules and their direct
summands are projective.

(3) If $P$ is generated by $n$ elements, $F=R^n$ is possible in the proof of (2). Conversely, a direct summand of $R^n$ is
projective by (2), and it is an image of $R^n$ and so finitely generated. This applies to $P$ and to $Q$.
:::

:::{prf:proposition} Projective modules and idempotent matrices
:label: prop-projective-modules-and-idempotent-matrices

Let $R$ be a ring.

1. If $e\in M_n(R)$ is idempotent, then $eR^n=\{x\in R^n:ex=x\}$ is a finitely generated projective right $R$-module, and
   $R^n=eR^n\oplus(1_n-e)R^n$. Every finitely generated projective right $R$-module is isomorphic to $eR^n$ for some
   $n\in\mathbb{N}$ and some idempotent matrix $e\in M_n(R)$.
1. For idempotent matrices $e\in M_m(R)$ and $f\in M_n(R)$ the modules $eR^m$ and $fR^n$ are isomorphic if and only if there are an
   $m\times n$ matrix $a$ and an $n\times m$ matrix $b$ over $R$ with $ab=e$ and $ba=f$.
1. For idempotent matrices $e\in M_m(R)$ and $f\in M_n(R)$ the matrix $e\oplus f$ is idempotent, and
   $(e\oplus f)R^{m+n}\cong eR^m\oplus fR^n$.
:::

:::{prf:proof}
(1) If $x=ey$, then $ex=e^2y=x$. Every $x\in R^n$ is $ex+(1_n-e)x$, and an element $x$ of both summands satisfies $x=ex$ and $ex=0$. So
$R^n$ is the direct sum, and $eR^n$ is projective and finitely generated by
{prf:ref}`prop-projective-modules-are-direct-summands`(3). If $P\oplus Q=R^n$, the projection of $R^n$ onto $P$ along $Q$ is an
idempotent homomorphism $R^n\to R^n$ with image $P$, and it is given by a matrix $e$.

(2) Let $\alpha\colon eR^m\to fR^n$ be an isomorphism with the inverse $\beta$. The homomorphisms $x\mapsto\alpha(ex)$ from $R^m$ to $R^n$ and
$y\mapsto\beta(fy)$ from $R^n$ to $R^m$ are given by matrices $b$ and $a$. As $bx\in fR^n$, $abx=\beta(\alpha(ex))=ex$ for all
$x\in R^m$, so $ab=e$. In the same way $ba=f$. Conversely, let $ab=e$ and $ba=f$. If $x=ex$, then $bx=b(ab)x=f(bx)$, so $x\mapsto bx$ maps $eR^m$ to
$fR^n$, and $a(bx)=ex=x$. If $y=fy$, then $ay=a(ba)y=e(ay)$ and $b(ay)=y$. So $x\mapsto bx$ is an isomorphism from $eR^m$ to $fR^n$ with the
inverse $y\mapsto ay$.

(3) This holds because $e\oplus f$ acts on $R^{m+n}=R^m\oplus R^n$ as $e$ on the first summand and as $f$ on the second.
:::

(sec-k0-of-a-ring)=
## The group $K_0(R)$

:::{prf:definition} Grothendieck group of a ring
:label: def-k0-of-a-ring

Let $R$ be a ring. The isomorphism classes of the finitely generated projective right $R$-modules form a commutative monoid $V(R)$ under
the direct sum, with the class of the zero module as the neutral element. They form a set, since each of these modules is
isomorphic to a direct summand of some $R^n$ ({prf:ref}`prop-projective-modules-are-direct-summands`). The group
$K_0(R)$ is the group completion $G(V(R))$. The element of $K_0(R)$ given by the isomorphism class of $P$ is denoted by $[P]$, so
that $[P\oplus Q]=[P]+[Q]$.

Two finitely generated projective modules $P$ and $Q$ are *stably isomorphic* if $P\oplus R^m\cong Q\oplus R^m$ for some
$m\in\mathbb{N}$. The module $P$ is *stably free* if $P\oplus R^m\cong R^n$ for some $m,n\in\mathbb{N}$.
:::

The monoid $V(R)$ of a von Neumann regular ring is considered in {prf:ref}`rem-unit-regular-k0`. For a C*-algebra one uses projections
instead of idempotent matrices. The group $K_0(A)$ of a unital AF algebra $A$, with the order given by the classes of the modules and with the element $[A]$, is the
invariant of {prf:ref}`thm-elliott-af`. The ordered group alone does not determine $A$: it is the same for all the matrix algebras $M_n(\mathbb{C})$ with $n\geq1$.

:::{prf:theorem} Equality in $K_0$ is stable isomorphism
:label: thm-stable-isomorphism

Let $R$ be a ring, and let $P$, $P'$, $Q$, and $Q'$ be finitely generated projective right $R$-modules.

1. Every element of $K_0(R)$ is of the form $[P]-[R^n]$ with a finitely generated projective module $P$ and $n\in\mathbb{N}$.
1. $[P]=[Q]$ if and only if $P$ and $Q$ are stably isomorphic, and $[P]-[P']=[Q]-[Q']$ if and only if $P\oplus Q'$ and $Q\oplus P'$ are
   stably isomorphic.
1. The homomorphism $V(R)\to K_0(R)$ is injective if and only if stably isomorphic finitely generated projective right $R$-modules are
   isomorphic.
:::

:::{prf:proof}
By {prf:ref}`prop-projective-modules-are-direct-summands`(3) the classes of the modules $R^n$ form a cofinal submonoid of
$V(R)$. So (1) and the first part of (2) follow from {prf:ref}`thm-universal-property-of-the-group-completion`(4). The second
part of (2) follows from the first, because $[P]-[P']=[Q]-[Q']$ means $[P\oplus Q']=[Q\oplus P']$. Statement (3) follows from (2).
:::

The next statement shows that it does not matter for $K_0$ whether one takes right or left modules.

:::{prf:proposition} Left and right modules
:label: prop-k0-of-left-modules

Let $R$ be a ring and $R^{\mathrm{op}}$ the opposite ring, so that right $R^{\mathrm{op}}$-modules are left $R$-modules. There is an isomorphism
$K_0(R)\to K_0(R^{\mathrm{op}})$ that maps $[eR^n]$ to $[e^{\mathsf T}(R^{\mathrm{op}})^n]$ for every idempotent matrix $e\in M_n(R)$, where
$e^{\mathsf T}$ is the transpose of $e$. It maps $[R]$ to $[R^{\mathrm{op}}]$.
:::

:::{prf:proof}
For matrices $a$ and $b$ over $R$ for which $ab$ is defined, $(ab)^{\mathsf T}$ is the product $b^{\mathsf T}a^{\mathsf T}$ computed over
$R^{\mathrm{op}}$. So $e^{\mathsf T}$ is idempotent if $e$ is, and if $ab=e$ and $ba=f$, then $b^{\mathsf T}a^{\mathsf T}=e^{\mathsf T}$ and
$a^{\mathsf T}b^{\mathsf T}=f^{\mathsf T}$ over $R^{\mathrm{op}}$. By
{prf:ref}`prop-projective-modules-and-idempotent-matrices` the class of $eR^n$ determines the class of $e^{\mathsf T}(R^{\mathrm{op}})^n$, and
$e\mapsto e^{\mathsf T}$ induces a homomorphism $V(R)\to V(R^{\mathrm{op}})$. The transposition over $R^{\mathrm{op}}$ induces the inverse. It
remains to apply {prf:ref}`thm-universal-property-of-the-group-completion`(3).
:::

:::{prf:proposition} Classes of free modules
:label: prop-classes-of-free-modules

Let $R$ be a ring. It has *invariant basis number* if $R^m\cong R^n$ implies $m=n$ for all $m,n\in\mathbb{N}$. Let
$\iota\colon\mathbb{Z}\to K_0(R)$ be the homomorphism with $\iota(1)=[R]$.

1. $\iota$ is injective if and only if $R$ has invariant basis number.
1. $\iota$ is surjective if and only if every finitely generated projective right $R$-module is stably free.
1. If there is a homomorphism from $R$ to a ring with invariant basis number, then $R$ has invariant basis number. Division rings and nonzero
   commutative rings have invariant basis number.
1. Let $R$ be a division ring. Then every finitely generated right $R$-module is free, and $\iota$ is an isomorphism.
:::

:::{prf:proof}
(1) If $R^m\cong R^n$ with $m\neq n$, then $\iota(m-n)=0$. Conversely let $\iota(m-n)=0$ with $m,n\in\mathbb{N}$. Then $[R^m]=[R^n]$, and
$R^{m+k}\cong R^{n+k}$ for some $k$ by {prf:ref}`thm-stable-isomorphism`(2). If $R$ has invariant basis number, $m=n$.

(2) If $P\oplus R^m\cong R^n$, then $[P]=\iota(n-m)$. So if all finitely generated projective modules are stably free, $\iota$ is surjective.
Conversely let $[P]=\iota(k)$, and choose $j\in\mathbb{N}$ with $j+k\geq0$. Then $[P\oplus R^j]=[R^{j+k}]$, and $P\oplus R^{j+m}\cong R^{j+k+m}$ for some
$m$.

(3) By {prf:ref}`prop-projective-modules-and-idempotent-matrices`(2), applied to identity matrices, $R^m\cong R^n$ if and only if there are an
$m\times n$ matrix $a$ and an $n\times m$ matrix $b$ with $ab=1_m$ and $ba=1_n$. The images of $a$ and $b$ under a homomorphism of rings
satisfy the same equations. Let $D$ be a division ring. The module $D$ is simple, so $D^m$ has a composition series with $m$ factors, and as any two
composition series have the same number of factors ({prf:ref}`def-chain-conditions`), $D^m\cong D^n$ implies $m=n$. A nonzero commutative ring has a maximal ideal
({prf:ref}`cor-maximal-ideals-exist`), and so it has a homomorphism to a field.

(4) Let $M$ be a right module over a division ring $R$ with a finite set of generators, and let $x_1,\dots,x_n$ be a set of generators with as few
elements as possible. If $\sum_ix_ir_i=0$ with $r_j\neq0$, then $x_j$ is a combination of the other generators, a contradiction. So $x_1,\dots,x_n$
is a basis. Now (1), (2), and (3) show that $\iota$ is an isomorphism.
:::

A ring whose free modules do not have a well-defined rank can have a trivial group $K_0$.

:::{prf:example} Endomorphisms of a vector space of infinite dimension
:label: ex-k0-of-an-endomorphism-ring

Let $W$ be a vector space of infinite dimension $\kappa$ over a field, and let $E$ be the ring of its linear maps $W\to W$. Then $K_0(E)=0$, and
$E^m\cong E^n$ for all $m,n\geq1$.

A matrix in $M_n(E)$ is a linear map $W^n\to W^n$, and an $m\times n$ matrix over $E$ is a linear map $W^n\to W^m$. For idempotent matrices $e\in M_m(E)$ and $f\in M_n(E)$,
{prf:ref}`prop-projective-modules-and-idempotent-matrices`(2) and its proof, read for linear maps, show that both $eE^m\cong fE^n$ and
the existence of a linear isomorphism between the subspaces $eW^m$ and $fW^n$ are equivalent to the existence of $a$ and $b$ with $ab=e$ and $ba=f$. So the class of
$eE^m$ in $V(E)$ is determined by the dimension of $eW^m$, which can be any cardinal up to $\kappa$ and is not larger, since $\dim W^m=\kappa$ for $m\geq1$. In particular the modules $E^m=1_mE^m$ with $m\geq1$ all correspond to $\kappa$, so they are isomorphic. The direct sum
corresponds to the sum of cardinals. The module $E$ corresponds to $\kappa$, and $\lambda+\kappa=\kappa$ for all cardinals $\lambda\leq\kappa$
({prf:ref}`thm-cardinal-absorption`). By {prf:ref}`cor-embedding-of-a-cancellative-monoid`(2) the group completion of $V(E)$ is zero.
:::

The same argument shows why modules that are not finitely generated are left out of the definition of $K_0(R)$.

:::{prf:proposition} Eilenberg swindle
:label: prop-eilenberg-swindle

Let $R$ be a ring. For every projective right $R$-module $P$ there is a free module $F$ with $P\oplus F\cong F$. If $P$ is countably generated, one
can take for $F$ the free module $R^{(\mathbb{N})}$ with a countably infinite basis. So the monoid of the isomorphism classes of the countably generated projective right
$R$-modules, with the direct sum as addition, has the group completion $0$.
:::

:::{prf:proof}
By {prf:ref}`prop-projective-modules-are-direct-summands`(2) there is $Q$ such that $E=P\oplus Q$ is free. If $P$ is countably generated, $E$
can be chosen with a countable basis, by the proof of that proposition, and after replacing $Q$ by $Q\oplus R$ this basis is not empty. Let $F$ be the direct sum of countably
infinitely many copies of $E$. This is a free module, and in the second case it is isomorphic to $R^{(\mathbb{N})}$. By grouping the summands in two ways,
$$
P\oplus F\cong P\oplus(Q\oplus P)\oplus(Q\oplus P)\oplus\cdots\cong(P\oplus Q)\oplus(P\oplus Q)\oplus\cdots\cong F.
$$
Every countably generated projective module is isomorphic to a direct summand of $R^{(\mathbb{N})}$, so the isomorphism classes of these modules form a set. The last statement follows from {prf:ref}`cor-embedding-of-a-cancellative-monoid`(2), with the class of $R^{(\mathbb{N})}$ as the element $e$.
:::

(sec-functoriality-of-k0)=
## Homomorphisms, products, and direct limits

Let $f\colon R\to S$ be a homomorphism of rings. Then $S$ is a left $R$-module with $r\cdot s=f(r)s$, and $P\otimes_RS$ is a right $S$-module for every right $R$-module
$P$. For a matrix $a$ over $R$ let $f(a)$ be the matrix over $S$ that is obtained by applying $f$ to the entries of $a$.

:::{prf:proposition} Homomorphisms induced by ring homomorphisms
:label: prop-functoriality-of-k0

Let $f\colon R\to S$ be a homomorphism of rings.

1. If $P$ is a finitely generated projective right $R$-module, then $P\otimes_RS$ is a finitely generated projective right $S$-module, and
   $eR^n\otimes_RS\cong f(e)S^n$ for every idempotent matrix $e\in M_n(R)$. There is exactly one homomorphism $f_*\colon K_0(R)\to K_0(S)$ with
   $f_*([P])=[P\otimes_RS]$ for all $P$. It maps $[R]$ to $[S]$.
1. $(\mathrm{id}_R)_*=\mathrm{id}_{K_0(R)}$, and $(gf)_*=g_*f_*$ for every homomorphism $g\colon S\to T$ of rings. So $K_0$ is a functor from the category
   of rings to the category of abelian groups.
1. If $S$ is a division ring, then $K_0(R)=\mathbb{Z}\cdot[R]\oplus\ker f_*$, and $[R]$ has infinite order.
:::

:::{prf:proof}
(1) The tensor product commutes with direct sums, and $R\otimes_RS\cong S$. So $R^n\otimes_RS\cong S^n$, and under this isomorphism $e\otimes\mathrm{id}_S$ becomes multiplication by $f(e)$. Since
$R^n=eR^n\oplus(1_n-e)R^n$, the module $eR^n\otimes_RS$ is identified with the direct summand $f(e)S^n$ of $S^n$. By
{prf:ref}`prop-projective-modules-and-idempotent-matrices`(1) every finitely generated projective module is isomorphic to some $eR^n$. So
$P\mapsto P\otimes_RS$ induces a homomorphism $V(R)\to V(S)$, and $f_*$ is given by {prf:ref}`thm-universal-property-of-the-group-completion`(3).

(2) This follows from the isomorphisms $P\otimes_RR\cong P$ and $(P\otimes_RS)\otimes_ST\cong P\otimes_RT$.

(3) By {prf:ref}`prop-classes-of-free-modules`(4) the group $K_0(S)$ is infinite cyclic with the generator $[S]=f_*([R])$. So $[R]$ has infinite order,
and for every $x\in K_0(R)$ there is exactly one $k\in\mathbb{Z}$ with $f_*(x)=k[S]$, that is, with $x-k[R]\in\ker f_*$.
:::

By (3) and the existence of maximal ideals, $K_0(R)$ has a direct summand $\mathbb{Z}\cdot[R]\cong\mathbb{Z}$ for every nonzero commutative ring $R$.

:::{prf:proposition} $K_0$ of a product
:label: prop-k0-of-a-product

Let $R$ and $S$ be rings, with the projections $p\colon R\times S\to R$ and $q\colon R\times S\to S$. The homomorphism
$$
(p_*,q_*)\colon K_0(R\times S)\to K_0(R)\times K_0(S)
$$
is an isomorphism. For a finitely generated projective right $R$-module $P$, the element $([P],0)$ is the image of the class of $P$, regarded as a module over
$R\times S$ through $p$.
:::

:::{prf:proof}
The matrices over $R\times S$ are the pairs $(a,a')$ of matrices of the same size over $R$ and $S$, with componentwise operations. We show that the homomorphism
$V(R\times S)\to V(R)\times V(S)$ is bijective, and apply {prf:ref}`thm-universal-property-of-the-group-completion`(3). It maps the class of $(e,e')(R\times S)^n$ to the pair of the classes of
$eR^n$ and $e'S^n$, by {prf:ref}`prop-functoriality-of-k0`(1). If $e\in M_m(R)$ and $e'\in M_n(S)$ are idempotent, then $eR^m\cong(e\oplus0)R^{m+n}$ and $e'S^n\cong(e'\oplus0)S^{m+n}$ for zero matrices of suitable sizes.
So the homomorphism is surjective. Let $(e,e')$ and $(d,d')$ be idempotent matrices over $R\times S$ of sizes $m$ and $n$ such that the modules
of $e$ and $d$ are isomorphic, and those of $e'$ and $d'$. By {prf:ref}`prop-projective-modules-and-idempotent-matrices`(2) there are matrices with $ab=e$, $ba=d$, $a'b'=e'$, and $b'a'=d'$, and
$a$ and $a'$ have the same size, as have $b$ and $b'$. Then $(a,a')(b,b')=(e,e')$ and $(b,b')(a,a')=(d,d')$. So the homomorphism is injective.

If $P=eR^n$, the module $(e,0)(R\times S)^n$ is $P$ with $R\times S$ acting through $p$, and it is mapped to $([P],0)$.
:::

:::{prf:definition} Direct limit of rings
:label: def-direct-limit-of-rings

Let $I$ be a nonempty directed set. A *directed system* of rings over $I$ consists of rings $R_i$ for $i\in I$ and homomorphisms $f_{ij}\colon R_i\to R_j$ for $i\leq j$ such that
$f_{ii}=\mathrm{id}$ and $f_{jk}f_{ij}=f_{ik}$ for $i\leq j\leq k$. Its *direct limit* is the ring $R=\varinjlim R_i$ with homomorphisms $f_i\colon R_i\to R$ such that $f_jf_{ij}=f_i$ for $i\leq j$, that
$R$ is the union of the images $f_i(R_i)$, and that $f_i(x)=0$ holds for $x\in R_i$ only if $f_{ij}(x)=0$ for some $j\geq i$. These properties determine $R$ and the maps $f_i$ up to isomorphism, and direct limits of abelian groups are described in the
same way.
:::

:::{prf:theorem} $K_0$ of a direct limit
:label: thm-k0-of-a-direct-limit

Let $R$ be the direct limit of a directed system of rings $(R_i,f_{ij})$ over a nonempty directed set $I$, with the homomorphisms $f_i\colon R_i\to R$. Then $K_0(R)$, with the homomorphisms
$(f_i)_*$, is the direct limit of the groups $K_0(R_i)$ with the homomorphisms $(f_{ij})_*$:

1. every element of $K_0(R)$ is $(f_i)_*(x)$ for some $i\in I$ and some $x\in K_0(R_i)$;
1. if $x\in K_0(R_i)$ and $(f_i)_*(x)=0$, then $(f_{ij})_*(x)=0$ for some $j\geq i$.
:::

:::{prf:proof}
A matrix has finitely many entries. So every matrix over $R$ is $f_i(a)$ for some $i\in I$ and some matrix $a$ over $R_i$, and if $a$ and $b$ are matrices over $R_i$ with $f_i(a)=f_i(b)$, then
$f_{ij}(a)=f_{ij}(b)$ for some $j\geq i$. The same holds for finitely many matrices at a time, because $I$ is directed.

(1) By {prf:ref}`thm-stable-isomorphism`(1) and {prf:ref}`prop-projective-modules-and-idempotent-matrices`(1) an element of $K_0(R)$ is of the form $[eR^m]-[R^n]$ with an idempotent matrix
$e\in M_m(R)$. Let $e=f_i(d)$ with $d\in M_m(R_i)$. As $f_i(d^2)=f_i(d)$, there is $j\geq i$ such that $e_j=f_{ij}(d)$ is idempotent. Then $f_j(e_j)=e$, and the element is $(f_j)_*([e_jR_j^m]-[R_j^n])$ by
{prf:ref}`prop-functoriality-of-k0`(1).

(2) Let $x=[eR_i^m]-[R_i^n]$ with an idempotent matrix $e\in M_m(R_i)$. If $(f_i)_*(x)=0$, there is $k$ with $f_i(e)R^m\oplus R^k\cong R^{n+k}$, by {prf:ref}`thm-stable-isomorphism`(2). Let $g=e\oplus1_k$
and $h=1_{n+k}$. By {prf:ref}`prop-projective-modules-and-idempotent-matrices` there are matrices $a$ and $b$ over $R$ with $ab=f_i(g)$ and $ba=f_i(h)$. Choose $j\geq i$ and matrices $a'$ and $b'$ over
$R_j$ with $f_j(a')=a$ and $f_j(b')=b$. After passing to a larger $j$, $a'b'=f_{ij}(g)$ and $b'a'=f_{ij}(h)$. So $f_{ij}(e)R_j^m\oplus R_j^k\cong R_j^{n+k}$, and $(f_{ij})_*(x)=0$.
:::

(sec-k0-of-local-rings)=
## Local rings and principal ideal domains

:::{prf:lemma} Projective modules modulo an ideal in the radical
:label: lem-projective-modules-modulo-the-radical

Let $I$ be an ideal of a ring $R$ that is contained in the Jacobson radical $\mathrm{rad}\,R$, and let $\pi\colon R\to R/I$ be the quotient map. If $P$ and $Q$ are finitely generated projective right $R$-modules with $P/PI\cong Q/QI$, then
$P\cong Q$. So the homomorphisms $V(R)\to V(R/I)$ and $\pi_*\colon K_0(R)\to K_0(R/I)$ are injective.
:::

:::{prf:proof}
By {prf:ref}`lem-jacobson-radical` an element $y$ is in the radical if and only if $1-xyz$ is a unit for all $x$ and $z$. This condition is the same for $R$ and the opposite ring, so
Nakayama's lemma ({prf:ref}`thm-nakayama`) also holds for right modules: if $M$ is a right $R$-module and $N$ a submodule such that $M/N$ is finitely generated and $N+MI=M$, then $N=M$.

Let $\overline{\varphi}\colon P/PI\to Q/QI$ be an isomorphism. As $P$ is projective and $Q\to Q/QI$ is surjective, there is a homomorphism $\varphi\colon P\to Q$ that induces $\overline{\varphi}$. Then $\varphi(P)+QI=Q$, and
$\varphi(P)=Q$ by Nakayama's lemma. As $Q$ is projective, $\varphi$ has a right inverse, and $P=P'\oplus K$, where $K=\ker\varphi$ and $\varphi$ maps $P'$ isomorphically onto $Q$. The
module $K$ is an image of $P$ and so finitely generated. Moreover $P/PI=P'/P'I\oplus K/KI$, and $\overline{\varphi}$ vanishes on $K/KI$. So $K=KI$, and $K=0$ by Nakayama's lemma, with $N=0$. So $\varphi$ is an isomorphism.

As $P\otimes_RR/I\cong P/PI$, this shows that $V(R)\to V(R/I)$ is injective. Let $\pi_*([P]-[Q])=0$. By {prf:ref}`thm-stable-isomorphism`(2) the modules $P\oplus R^m$ and $Q\oplus R^m$ are isomorphic modulo $I$ for some
$m$. So they are isomorphic, and $[P]=[Q]$.
:::

A ring is *local* if it is not the zero ring and its elements that are not invertible form an ideal. For commutative rings this agrees with {prf:ref}`def-local-ring`, by
{prf:ref}`prop-local-ring-criterion`. Division rings are local.

:::{prf:theorem} Projective modules over local rings
:label: thm-projective-modules-over-local-rings

Let $R$ be a local ring, that is, a nonzero ring whose elements that are not invertible form an ideal. Every finitely generated projective right $R$-module is free, $R$ has invariant basis number, and $K_0(R)$ is infinite cyclic with the generator $[R]$.
:::

:::{prf:proof}
Let $\mathfrak{m}$ be the ideal of the elements that are not invertible. If $y\in\mathfrak{m}$ and $x\in R$, then $1-xy\notin\mathfrak{m}$, since $1\notin\mathfrak{m}$, and so $1-xy$ is invertible. So
$\mathfrak{m}\subseteq\mathrm{rad}\,R$ by {prf:ref}`lem-jacobson-radical`. The ring $R/\mathfrak{m}$ is a division ring, as the elements outside $\mathfrak{m}$ are invertible. By
{prf:ref}`prop-classes-of-free-modules`, $R$ has invariant basis number, and for a finitely generated projective module $P$ there is $n$ with
$P/P\mathfrak{m}\cong(R/\mathfrak{m})^n\cong R^n/R^n\mathfrak{m}$. By {prf:ref}`lem-projective-modules-modulo-the-radical`, $P\cong R^n$. The statement on $K_0(R)$ follows from
{prf:ref}`prop-classes-of-free-modules`(1) and (2).
:::

:::{prf:theorem} Projective modules over principal ideal domains
:label: thm-projective-modules-over-principal-ideal-domains

Let $R$ be a *principal ideal domain*, that is, an integral domain in which every ideal is generated by one element. Every submodule of $R^n$ is isomorphic to $R^m$ for some $m\leq n$. Every finitely generated projective $R$-module is free, and $K_0(R)$ is infinite cyclic with the generator $[R]$.
:::

:::{prf:proof}
The first statement is proved by induction on $n$. It is trivial for $n=0$. Let $n\geq1$, let $N$ be a submodule of $R^n$, let $\pi\colon R^n\to R$ be the last coordinate, and let $N'=N\cap\ker\pi$. As
$\ker\pi\cong R^{n-1}$, $N'\cong R^m$ for some $m\leq n-1$. The ideal $\pi(N)$ is generated by an element $d$. If $d=0$, then $N=N'$. If $d\neq0$, then $\pi(N)\cong R$, because $R$ is an integral domain. The
homomorphism $\pi\colon N\to\pi(N)$ has a right inverse by {prf:ref}`prop-projective-modules-are-direct-summands`(2), and $N\cong N'\oplus R\cong R^{m+1}$.

A finitely generated projective module is isomorphic to a submodule of some $R^n$ by {prf:ref}`prop-projective-modules-are-direct-summands`(3), and so it is free. The rest follows from
{prf:ref}`prop-classes-of-free-modules`(1)–(3).
:::

:::{prf:example} Integers modulo $n$
:label: ex-k0-of-the-integers-modulo-n

Let $n\geq2$ have the prime factorisation $n=p_1^{k_1}\cdots p_r^{k_r}$, with different primes $p_i$ and $k_i\geq1$. By the Chinese remainder theorem ({prf:ref}`thm-chinese-remainder`) $\mathbb{Z}/n$ is isomorphic to the product of the
rings $\mathbb{Z}/p_i^{k_i}$. These are local, as the elements that are not invertible are the multiples of $p_i$. So $K_0(\mathbb{Z}/n)\cong\mathbb{Z}^r$, and $[\mathbb{Z}/n]$ corresponds to $(1,\dots,1)$. For $r\geq2$ the direct summands
$\mathbb{Z}/p_i^{k_i}$ of $\mathbb{Z}/n$ are projective modules that are not stably free.
:::

(sec-morita-invariance-of-k0)=
## Matrix rings and nilpotent ideals

Two rings $R$ and $S$ are *Morita equivalent* if the category of right $R$-modules and the category of right $S$-modules are equivalent.

:::{prf:theorem} Morita invariance of $K_0$
:label: thm-morita-invariance-of-k0

Let $R$ and $S$ be rings.

1. Let $F$ be an equivalence from the category of right $R$-modules to the category of right $S$-modules. A right $R$-module $P$ is projective and finitely generated if and only if $F(P)$ is, and $[P]\mapsto[F(P)]$ is an
   isomorphism $K_0(R)\to K_0(S)$.
1. Let $n\geq1$. For a right $R$-module $M$ let $M^{1\times n}$ be the right $M_n(R)$-module of the rows of length $n$ with entries in $M$. The functor $M\mapsto M^{1\times n}$ is an equivalence from the category of right
   $R$-modules to the category of right $M_n(R)$-modules. So $[P]\mapsto[P^{1\times n}]$ is an isomorphism $K_0(R)\to K_0(M_n(R))$, and $[M_n(R)]=n[R^{1\times n}]$ in $K_0(M_n(R))$.
:::

:::{prf:proof}
(1) In a category of modules the epimorphisms ({prf:ref}`def-special-morphisms`) are the surjective homomorphisms. A surjective homomorphism is clearly an epimorphism. Conversely, the quotient map and the zero map from $N$ to $N/g(M)$ have the same composition with a homomorphism $g\colon M\to N$, so if $g$ is an epimorphism, they are equal and $g$ is surjective. An
equivalence and its quasi-inverse are fully faithful ({prf:ref}`thm-equivalence-criterion`), and they map epimorphisms to epimorphisms and direct sums, which are coproducts, to direct sums ({prf:ref}`rem-equivalence-invariance`). The definition of a projective module speaks only of homomorphisms and epimorphisms. So $P$ is projective if and only if $F(P)$ is. A module $M$ is finitely generated if and only if for every
family $(M_i)_{i\in I}$ of modules and every epimorphism $g\colon\bigoplus_{i\in I}M_i\to M$ there is a finite set $J\subseteq I$ such that the restriction of $g$ to $\bigoplus_{i\in J}M_i$ is an epimorphism. Indeed, if $M$ is generated by finitely many
elements, these are the images of elements whose components vanish outside a finite set $J$. Conversely apply the condition to the homomorphism
$\bigoplus_{x\in M}R\to M$ that maps the generator with the index $x$ to $x$. So $M$ is finitely generated if and only if $F(M)$ is. It follows that $F$ induces a homomorphism $V(R)\to V(S)$, and a quasi-inverse of $F$ induces the
inverse homomorphism. Now apply {prf:ref}`thm-universal-property-of-the-group-completion`(3).

(2) Let $e_{ij}\in M_n(R)$ be the matrix with the entry $1$ in the place $(i,j)$ and $0$ elsewhere. For a right $M_n(R)$-module $N$ let $N_1=Ne_{11}$, which is a right $R$-module with $y\cdot r=y(r1_n)$, since the matrices $r1_n$ commute with $e_{11}$. The functors
$M\mapsto M^{1\times n}$ and $N\mapsto N_1$ are quasi-inverse to each other. First, $(M^{1\times n})_1$ consists of the rows $(x,0,\dots,0)$ and is isomorphic to $M$. Second, for a right $M_n(R)$-module $N$ let
$$
\theta\colon N\to(N_1)^{1\times n},\qquad\theta(x)=(xe_{11},xe_{21},\dots,xe_{n1}).
$$
The components are in $N_1$ because $e_{j1}=e_{j1}e_{11}$. The map $\theta$ is $M_n(R)$-linear: for $a=(a_{kl})$ the component of $\theta(xa)$ with the index $j$ is
$xae_{j1}=\sum_kxe_{k1}(a_{kj}1_n)$, which is the component of the product of the row $\theta(x)$ and the matrix $a$. The inverse of $\theta$ is $(y_1,\dots,y_n)\mapsto\sum_jy_je_{1j}$, because $\sum_jxe_{j1}e_{1j}=x$ and
$\sum_jy_je_{1j}e_{k1}=y_ke_{11}=y_k$. Both isomorphisms are natural. The rows of a matrix in $M_n(R)$ show that $M_n(R)$, as a right module over itself, is the direct sum of $n$ copies of $R^{1\times n}$.
:::

:::{prf:corollary} $K_0$ of a semisimple ring
:label: cor-k0-of-a-semisimple-ring

Let $R$ be a semisimple ring, isomorphic to the product $M_{n_1}(D_1)\times\dots\times M_{n_r}(D_r)$ of matrix rings over division rings, with $n_1,\dots,n_r\geq1$, and let $V_i=D_i^{1\times n_i}$, regarded as a right $R$-module through the projection to the factor with the index $i$. Then $V_1,\dots,V_r$
represent the isomorphism classes of the simple right $R$-modules, $K_0(R)$ is a free abelian group with the basis $[V_1],\dots,[V_r]$, and $[R]=n_1[V_1]+\dots+n_r[V_r]$.
:::

:::{prf:proof}
Let $R$ be equal to the product. The group $K_0(D_i)$ is infinite cyclic with the generator $[D_i]$ by {prf:ref}`prop-classes-of-free-modules`(4), so by {prf:ref}`thm-morita-invariance-of-k0`(2) $K_0(M_{n_i}(D_i))$ is infinite cyclic with
the generator $[D_i^{1\times n_i}]$, and $[M_{n_i}(D_i)]$ is $n_i$ times this generator. The statements on $K_0(R)$ follow from {prf:ref}`prop-k0-of-a-product`, applied $r$ times. By the version of
{prf:ref}`prop-matrix-division-ring` for right modules, $V_i$ is a simple module over $M_{n_i}(D_i)$ and so over $R$. The modules $V_i$ and $V_j$ with $i\neq j$ are not isomorphic, since the identity element of the factor with the index $i$ acts on $V_i$ as the
identity and on $V_j$ as zero. The transposition of matrices is an isomorphism from $R^{\mathrm{op}}$ to the product of the rings $M_{n_i}(D_i^{\mathrm{op}})$, which is semisimple ({prf:ref}`cor-left-right-semisimple`). By {prf:ref}`thm-wedderburn-artin`, applied to $R^{\mathrm{op}}$, there are exactly $r$ isomorphism classes of simple right $R$-modules.
:::

:::{prf:example} Matrix rings over a field
:label: ex-k0-of-matrix-rings-over-a-field

Let $F$ be a field, $n\geq1$, and $V=F^{1\times n}$ the right module of the rows over $M_n(F)$. Then $K_0(M_n(F))$ is infinite cyclic with the generator $[V]$, and $[M_n(F)]=n[V]$. For $n\geq2$ the group is isomorphic to $\mathbb{Z}$ although the projective
module $V$ is not stably free, since the class of a stably free module is a multiple of $n[V]$. So the pair consisting of the group $K_0(R)$ and the element $[R]$ contains more information than the group: the pairs for the rings $M_n(F)$ with different numbers $n$ are not
isomorphic.
:::

:::{prf:lemma} Lifting of idempotents
:label: lem-lifting-of-idempotents

Let $I$ be an ideal of a ring $R$ all of whose elements are nilpotent, and let $x\in R$ with $x^2-x\in I$. There is an idempotent $e\in R$ with $e-x\in I$.
:::

:::{prf:proof}
Let $y=1-x$. Then $xy=yx=x-x^2\in I$, and $(xy)^m=0$ for some $m\geq1$. As $x+y=1$, we have
$1=(x+y)^{2m}=e+f$ with
$$
e=\sum_{k=0}^{m}\binom{2m}{k}x^{2m-k}y^k,\qquad f=\sum_{k=m+1}^{2m}\binom{2m}{k}x^{2m-k}y^k.
$$
The element $e$ is a multiple of $x^m$ and $f$ is a multiple of $y^m$, with factors that are polynomials in $x$. So $ef=0$, and $e=e(e+f)=e^2$. The terms of $e$ with $k\geq1$ are multiples of $xy$, so $e-x^{2m}\in I$, and $x^{2m}-x\in I$ because $x^2-x\in I$.
:::

:::{prf:theorem} $K_0$ modulo a nilpotent ideal
:label: thm-k0-modulo-a-nilpotent-ideal

Let $R$ be a ring and $I$ an ideal of $R$. Assume that $I^k=0$ for some $k\geq1$, or that $R$ is commutative and all elements of $I$ are nilpotent. Then the quotient map $\pi\colon R\to R/I$ induces isomorphisms $V(R)\to V(R/I)$ and
$\pi_*\colon K_0(R)\to K_0(R/I)$. In particular $K_0(R)\cong K_0(R/\sqrt{(0)})$ for every commutative ring $R$, where $\sqrt{(0)}$ is the nilradical of $R$.
:::

:::{prf:proof}
If $y\in I$ and $x\in R$, then $xy$ is nilpotent, and $1-xy$ is invertible with the inverse $\sum_{l\geq0}(xy)^l$. So $I\subseteq\mathrm{rad}\,R$ by {prf:ref}`lem-jacobson-radical`, and by {prf:ref}`lem-projective-modules-modulo-the-radical` the homomorphism
$V(R)\to V(R/I)$ is injective.

For $n\in\mathbb{N}$ the matrices with entries in $I$ form the ideal $M_n(I)$ of $M_n(R)$, and all of them are nilpotent. This is clear if $I^k=0$, since then a product of $k$ matrices in $M_n(I)$ is zero. If $R$ is commutative and all elements of $I$ are nilpotent, the
entries of a given matrix in $M_n(I)$ generate an ideal $J$ of $R$ with $J^k=0$ for some $k$, and the power of the matrix with the exponent $k$ is zero. Let $\overline{e}\in M_n(R/I)$ be idempotent, and let $x\in M_n(R)$ with $\pi(x)=\overline{e}$. Then $x^2-x\in M_n(I)$, and by
{prf:ref}`lem-lifting-of-idempotents` there is an idempotent matrix $e\in M_n(R)$ with $\pi(e)=\overline{e}$. By {prf:ref}`prop-projective-modules-and-idempotent-matrices`(1) and {prf:ref}`prop-functoriality-of-k0`(1) the homomorphism $V(R)\to V(R/I)$ is surjective. So
it is an isomorphism, and so is $\pi_*$ by {prf:ref}`thm-universal-property-of-the-group-completion`(3).
:::

For the ring $F[t]/(t^k)$ over a field $F$, with $k\geq1$, the theorem gives $K_0(F[t]/(t^k))\cong K_0(F)\cong\mathbb{Z}$. This also follows from {prf:ref}`thm-projective-modules-over-local-rings`, as the ring is local.

% history

The construction that gives $K_0(R)$ was invented by Grothendieck, who first applied it to the category of sheaves over an algebraic variety (Notes to Chapter 15, p. 225 of {cite}`Goodearl1979`). Weibel writes that the group first arose, for a smooth projective variety, in Grothendieck's
proof of the Riemann–Roch theorem (Chapter II, Section 8 of {cite}`Weibel2013`). Borel and Serre published this proof in 1958, in the notes of a seminar of 1957 on unpublished results of Grothendieck. They define the group for the coherent sheaves on an
algebraic variety, with a generator for each isomorphism class and a relation for each short exact sequence, and in the same way for vector bundles (Section 4 of {cite}`BorelSerre1958`). In 1971 Milnor described
algebraic $K$-theory as the branch of algebra that centres about the functors $K_0$ and $K_1$ on rings, called the work of Bass particularly noteworthy, and named Bass's book of 1968 {cite:p}`Bass1968` as the most important source of information
(p. vii of {cite}`Milnor1971`).

Kaplansky proved in 1958 that all projective modules over a local ring, commutative or not, are free. The proof uses the theorem that every projective module is a direct sum of countably generated modules, and for the case of finitely generated modules Kaplansky refers to Cartan and Eilenberg
(Theorem 2 and Section 4 of {cite}`Kaplansky1958`). The same paper calls it well known that a finitely generated projective module over an integral domain in which all finitely generated ideals are principal is free
(Section 1 of {cite}`Kaplansky1958`). For submodules of finitely generated free modules over a principal ideal domain the proof above is that of Lang's book (Chapter III, Theorem 7.1 of {cite}`Lang2002`).

The argument with an infinite direct sum in {prf:ref}`prop-eilenberg-swindle` was discovered by Eilenberg (Chapter I, Example 2.8 of {cite}`Weibel2013`). The study of equivalences between categories of modules goes back to a paper of Morita of 1958 (Chapter 7, introduction of {cite}`Lam1999`). Morita proved there, for left modules over two rings $A$ and $B$, that every
equivalence of the two categories is naturally isomorphic to a functor $\operatorname{Hom}_A(V,\cdot)$, where $V$ is an $A$-$B$-bimodule. Conversely, this functor is an equivalence if $V$ is finitely generated and projective on both sides, and if each of
the two rings is, by its action on $V$, the ring of all endomorphisms of $V$ over the other (Theorems 3.1 and 3.4 of {cite}`Morita1958`).

The text follows the first two chapters of Weibel's book {cite:p}`Weibel2013` and the first section of Milnor's {cite:p}`Milnor1971`. The theorem on direct limits is in Goodearl's book on von Neumann regular rings (Proposition 15.11 of {cite}`Goodearl1979`), the statements on local rings, the radical, and the lifting of
idempotents are in Lam's *A first course in noncommutative rings* {cite:p}`Lam2001`, and those on projective modules and on the rank of free modules in Lam's *Lectures on modules and rings* {cite:p}`Lam1999`.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. Mathlib has the group completion of a commutative monoid, projective modules, and the lifting of idempotents, but not the group $K_0$ of a ring. Tau Ceti has $K_0$ in the directory
`TauCeti/Algebra/Category/ModuleCat/FiniteProjective`, for right modules in some files and for left modules in others; {prf:ref}`prop-k0-of-left-modules` compares the two.
