---
description: "The Killing form of a finite-dimensional Lie algebra and Cartan's criteria, which recognise solvable and semisimple Lie algebras in characteristic 0."
---

(sec-semisimple-lie-algebras)=
# The Killing form and semisimple Lie algebras

The Killing form of a Lie algebra $L$ of finite dimension over a field is the symmetric bilinear form
$\kappa(x,y)=\operatorname{tr}(\operatorname{ad}x\operatorname{ad}y)$ on $L$, where $\operatorname{ad}x$ is the map $z\mapsto[x,z]$. In characteristic $0$
it recognises the solvable and the semisimple Lie algebras: by Cartan's criteria, $L$ is solvable if and only if $[L,L]$ is orthogonal to $L$ for $\kappa$,
and $L$ is a direct sum of simple Lie algebras if and only if $\kappa$ is non-degenerate. For instance, the Killing form of the Lie algebra
$\mathfrak{sl}_n(\mathbb{C})$ of complex $n\times n$ matrices of trace $0$ is $2n\operatorname{tr}(xy)$. It is non-degenerate, and
$\mathfrak{sl}_n(\mathbb{C})$ is simple for $n\geq2$.

This page contains the following statements.

* {prf:ref}`def-killing-form`, {prf:ref}`prop-trace-form`, and {prf:ref}`prop-killing-form-ideal`: invariant forms, trace
  forms, and the Killing form.
* {prf:ref}`lem-cartan-trace` and {prf:ref}`thm-cartan-solvability`: Cartan's criterion for solvability.
* {prf:ref}`def-semisimple-lie-algebra`, {prf:ref}`prop-trivial-radical`, and {prf:ref}`prop-semisimple-lie-ideals`: simple and
  semisimple Lie algebras, and Lie algebras with radical $0$.
* {prf:ref}`thm-invariant-form-decomposition` and {prf:ref}`cor-killing-nondegenerate`: the decomposition into simple ideals by means of an
  invariant form.
* {prf:ref}`thm-cartan-semisimplicity` and {prf:ref}`cor-semisimple-quotient`: Cartan's criterion for semisimplicity.
* {prf:ref}`thm-derivations-inner`: derivations are inner if the Killing form is non-degenerate.
* {prf:ref}`prop-irreducible-lie-criterion`: Lie algebras with a faithful irreducible module.
* {prf:ref}`ex-special-linear-lie-algebra`, {prf:ref}`ex-lie-semisimple-characteristic-p`, and
  {prf:ref}`ex-lie-semisimple-characteristic-2`: matrices of trace $0$, and two examples in positive characteristic.
* {prf:ref}`rem-lie-semisimple-terminology`: the word semisimple.

**Conventions.** As on [](#sec-lie-algebras), $R$ is a commutative ring with $1$, and $K$ is a field. The hypotheses on the characteristic of $K$ are
stated in each result. We write $\operatorname{tr}$ for the trace of an endomorphism of a free module of finite rank, which is the trace of its matrix in
any basis ({prf:ref}`def-characteristic-polynomial-endomorphism`).

:::{prf:definition} Invariant forms, trace forms, and the Killing form
:label: def-killing-form

Let $L$ be a Lie algebra over $R$. A symmetric bilinear form $B\colon L\times L\to R$ is *invariant* if $B([x,y],z)=B(x,[y,z])$ for all $x,y,z\in L$. For a
submodule $I$ of $L$ let $I^\perp=\{x\in L:B(x,y)=0\text{ for all }y\in I\}$. The form $B$ is *non-degenerate* if $L^\perp=0$.

Let $M$ be an $L$-module that is free of finite rank over $R$, with representation $\rho\colon L\to\mathfrak{gl}(M)$. The
*trace form* of $M$ is the bilinear form
$$
B_M\colon L\times L\to R,\qquad B_M(x,y)=\operatorname{tr}(\rho(x)\rho(y)).
$$
If $L$ is free of finite rank over $R$, then the trace form of the adjoint module is called the *Killing form* of $L$. We denote it by $\kappa$ or $\kappa_L$, so
that $\kappa(x,y)=\operatorname{tr}(\operatorname{ad}x\operatorname{ad}y)$.
:::

If $R$ is a field, then $I^\perp$ is the orthogonal complement of {prf:ref}`def-bilinear-orthogonal-complement`, and $B$ is non-degenerate if and only if it is
nondegenerate in the sense of {prf:ref}`def-nondegenerate-bilinear-form`, because $L^\perp$ is the radical of $B$.

:::{prf:proposition} Properties of trace forms
:label: prop-trace-form

Let $L$ be a Lie algebra over $R$, and let $M$ be an $L$-module that is free of finite rank over $R$.

1. $B_M$ is symmetric and invariant.
1. If $B$ is an invariant symmetric bilinear form on $L$, and $I$ is an ideal of $L$, then $I^\perp$ is an ideal of $L$.
1. Let $S$ be a commutative $R$-algebra. Then $B_{S\otimes_RM}(s\otimes x,t\otimes y)=st\,B_M(x,y)$ for all $s,t\in S$ and $x,y\in L$. In particular, if $L$ has finite
   dimension over $K$, and $F$ is an extension field of $K$, then the Killing form of $F\otimes_KL$ is non-degenerate if and only if the Killing form of $L$ is
   non-degenerate.
1. If $R=K$ is a field and $M$ is nilpotent, then $B_M=0$. In particular, the Killing form of a nilpotent Lie algebra of finite dimension over a field is $0$.
:::

:::{prf:proof}
Let $a,b,c\in\operatorname{End}_R(M)$. Then $\operatorname{tr}(ab)=\operatorname{tr}(ba)$ by {prf:ref}`prop-trace-of-a-product`, so
$\operatorname{tr}(bac)=\operatorname{tr}(acb)$, and
$$
\operatorname{tr}((ab-ba)c)=\operatorname{tr}(abc)-\operatorname{tr}(acb)=\operatorname{tr}(a(bc-cb)).
$$
This gives (1). For (2) let $x\in I^\perp$, $y\in L$, and $z\in I$. Then $[y,z]\in I$, so $B([x,y],z)=B(x,[y,z])=0$. Hence $[x,y]\in I^\perp$. For (3), let
$(m_i)$ be a basis of $M$ over $R$. The elements $s\otimes x$ and $t\otimes y$ act on $S\otimes_RM$ in the basis $(1\otimes m_i)$ by the images of the matrices of $x$ and $y$,
multiplied by $s$ and $t$. The form on $L$ is non-degenerate if and only if its matrix in a basis of $L$ has a non-zero determinant
({prf:ref}`thm-nondegenerate-bilinear-forms`). The form on $F\otimes_KL$ has the same matrix. For (4), if $L^kM=0$, then $(\rho(x)\rho(y))^k=0$ by
{prf:ref}`prop-lie-nilpotent`(1), and a nilpotent endomorphism of a vector space of finite dimension has trace $0$ by {prf:ref}`prop-nilpotent-endomorphisms`.
:::

:::{prf:proposition} Killing form of an ideal
:label: prop-killing-form-ideal

Let $L$ be a Lie algebra of finite dimension over $K$, and let $I$ be an ideal of $L$.

1. $\kappa_I(x,y)=\kappa_L(x,y)$ for all $x,y\in I$.
1. If the Lie algebra $I$ is nilpotent, then $\kappa_L(x,y)=0$ for all $x\in I$ and $y\in L$.
:::

:::{prf:proof}
If an endomorphism $a$ of $L$ maps a subspace $U$ into itself, then $\operatorname{tr}a$ is the sum of the traces of the endomorphisms of $U$ and $L/U$ induced by $a$,
by {prf:ref}`prop-characteristic-polynomial`(4) and (1). In (1) the endomorphism $a=\operatorname{ad}x\operatorname{ad}y$ maps $L$ into $I$. So it induces $0$ on $L/I$,
and its trace is that of its restriction to $I$, which is $\kappa_I(x,y)$. In (2) the terms $C^k(I)$ of the lower central series of $I$ are ideals of $L$ by
{prf:ref}`prop-lie-ideal-bracket`(2). Let $a=\operatorname{ad}x\operatorname{ad}y$ with $x\in I$ and $y\in L$.
Then $a(L)\subseteq I=C^0(I)$, and
$$
a(C^k(I))\subseteq[x,C^k(I)]\subseteq C^{k+1}(I)\qquad\text{for all }k.
$$
So $a$ is nilpotent, and $\operatorname{tr}a=0$ by {prf:ref}`prop-nilpotent-endomorphisms`.
:::

:::{prf:lemma} Nilpotence by traces
:label: lem-cartan-trace

Let $K$ be an algebraically closed field of characteristic $0$, let $V$ be a vector space of finite dimension over $K$, let $A\subseteq B$ be subspaces of $\mathfrak{gl}(V)$, and let
$$
T=\{t\in\mathfrak{gl}(V):[t,B]\subseteq A\}.
$$
If $z\in T$ and $\operatorname{tr}(zu)=0$ for all $u\in T$, then $z$ is nilpotent.
:::

:::{prf:proof}
We may assume that $V\neq0$. Let $\lambda_1,\dots,\lambda_m$ be the distinct eigenvalues of $z$, and let $V=\bigoplus_iV_i$ be the decomposition of $V$ into the
generalised eigenspaces of $z$ ({prf:ref}`thm-triangularisable-endomorphisms`), so that $z-\lambda_i$ is nilpotent on $V_i$. Let $E$ be the subspace of the vector space
$K$ over $\mathbb{Q}$ that is spanned by $\lambda_1,\dots,\lambda_m$. We have to show that $E=0$.
For this let $f\colon E\to\mathbb{Q}$ be a $\mathbb{Q}$-linear map, and let $u$ be the endomorphism of $V$ that acts on $V_i$ as multiplication by $f(\lambda_i)$ for each $i$. We claim that
$u\in T$.

The space $\mathfrak{gl}(V)$ is the direct sum of the subspaces $H_{ij}=\operatorname{Hom}_K(V_j,V_i)$. On $H_{ij}$ the map $\operatorname{ad}z-(\lambda_i-\lambda_j)$ is
$b\mapsto(z-\lambda_i)b-b(z-\lambda_j)$. This is a difference of two commuting nilpotent maps, so it is nilpotent. The map $\operatorname{ad}u$ acts on $H_{ij}$ as multiplication
by $f(\lambda_i)-f(\lambda_j)=f(\lambda_i-\lambda_j)$. Let $\mu_1,\dots,\mu_r$ be the distinct elements among the differences $\lambda_i-\lambda_j$, and let $N$ be so large that
$(\operatorname{ad}z-(\lambda_i-\lambda_j))^N=0$ on $H_{ij}$ for all $i$ and $j$. The polynomials $(X-\mu_k)^N$ are pairwise coprime. By the Chinese remainder theorem
({prf:ref}`thm-chinese-remainder`) there is a polynomial $q\in K[X]$ with
$$
q\equiv f(\mu_k)\pmod{(X-\mu_k)^N}\qquad\text{for }k=1,\dots,r.
$$
Then $\operatorname{ad}u=q(\operatorname{ad}z)$ on each $H_{ij}$, and so on $\mathfrak{gl}(V)$. One of the $\mu_k$ is $0$, and $f(0)=0$, so $X$ divides $q$. Since
$(\operatorname{ad}z)(B)\subseteq A\subseteq B$, it follows that $(\operatorname{ad}u)(B)\subseteq A$. This proves the claim.

On $V_i$ the only eigenvalue of $zu$ is $\lambda_if(\lambda_i)$. So by {prf:ref}`cor-trace-determinant-eigenvalues`
$$
0=\operatorname{tr}(zu)=\sum_i\dim(V_i)f(\lambda_i)\lambda_i.
$$
This is a relation in $E$ with coefficients
in $\mathbb{Q}$. We apply $f$ to it and obtain $\sum_i\dim(V_i)f(\lambda_i)^2=0$ in $\mathbb{Q}$. Hence $f(\lambda_i)=0$ for all $i$, and $f=0$. Since $f$ was arbitrary, $E=0$. So
$0$ is the only eigenvalue of $z$, and $z$ is nilpotent.
:::

:::{prf:theorem} Cartan's criterion for solvability
:label: thm-cartan-solvability

Let $K$ be a field of characteristic $0$, and let $L$ be a Lie algebra over $K$.

1. Let $V$ be an $L$-module of finite dimension over $K$. The image of $L$ in $\mathfrak{gl}(V)$ is solvable if and only if $B_V(x,y)=0$ for all $x\in[L,L]$ and $y\in L$. In
   this case every element of $[L,L]$ acts nilpotently on $V$.
1. Let $L$ have finite dimension. Then $L$ is solvable if and only if $\kappa(x,y)=0$ for all $x\in[L,L]$ and $y\in L$.
:::

:::{prf:proof}
In (1) we may replace $L$ by its image, so let $L\subseteq\mathfrak{gl}(V)$. Let $F$ be an algebraic closure of $K$ ({prf:ref}`thm-algebraic-closure-existence`). The Lie
algebra $L_F=F\otimes_KL$ is a subalgebra of $\mathfrak{gl}(F\otimes_KV)$, its derived ideal is $F\otimes_K[L,L]$ by {prf:ref}`prop-lie-base-change`(3), and it is
solvable if and only if $L$ is solvable by {prf:ref}`prop-lie-solvable-permanence`(5). By {prf:ref}`prop-trace-form`(3) the condition on the trace form holds for $L$ if
and only if it holds for $L_F$. An element of $L$ is nilpotent if and only if its extension to $F\otimes_KV$ is nilpotent. So we may assume that $K$ is algebraically closed.

Suppose that $\operatorname{tr}(xy)=0$ for all $x\in[L,L]$ and $y\in L$. We apply {prf:ref}`lem-cartan-trace` with $A=[L,L]$ and $B=L$. Then $L\subseteq T$. Let $z\in[L,L]$, say
$z=\sum_i[x_i,y_i]$ with $x_i,y_i\in L$. For $u\in T$ we have $[y_i,u]\in[L,L]$, and as in the proof of {prf:ref}`prop-trace-form`(1)
$$
\operatorname{tr}(zu)=\sum_i\operatorname{tr}([x_i,y_i]u)=\sum_i\operatorname{tr}(x_i[y_i,u])=0.
$$
By the lemma $z$ is nilpotent. So all elements of $[L,L]$ are nilpotent. By {prf:ref}`cor-engel-ad`(2) the Lie algebra $[L,L]$ is nilpotent, so it is solvable. Since
$L/[L,L]$ is abelian, $L$ is solvable by {prf:ref}`prop-lie-solvable-permanence`(2). Conversely let $L$ be solvable. By {prf:ref}`cor-lie-flag`(1) there is a basis of
$V$ in which all elements of $L$ have upper triangular matrices. Then the matrices of the elements $x\in[L,L]$ have zero diagonal. So the matrix of $xy$ for $y\in L$ is upper
triangular with zero diagonal, and $\operatorname{tr}(xy)=0$.

For (2) take for $V$ the adjoint module. The image of $L$ in $\mathfrak{gl}(L)$ is isomorphic to $L/Z(L)$. Since $Z(L)$ is abelian, $L$ is solvable if and
only if $L/Z(L)$ is solvable, by {prf:ref}`prop-lie-solvable-permanence`(1) and (2).
:::

:::{prf:definition} Simple and semisimple Lie algebras
:label: def-semisimple-lie-algebra

Let $L$ be a Lie algebra over $R$.

1. $L$ is *simple* if $L$ is not abelian and $0$ and $L$ are the only ideals of $L$.
1. $L$ is *semisimple* if $L$ is the direct sum of a family of ideals, each of which is a simple Lie algebra.

In particular $0$ is semisimple, with the empty family, but it is not simple.
:::

:::{prf:proposition} Lie algebras with radical zero
:label: prop-trivial-radical

For a Lie algebra $L$ over $R$ the following conditions are equivalent:

1. $\operatorname{rad}L=0$;
1. $0$ is the only solvable ideal of $L$;
1. $0$ is the only ideal of $L$ that is abelian.
:::

:::{prf:proof}
The radical is the sum of the solvable ideals, so (1) and (2) are equivalent. An abelian ideal is solvable, so (2) implies (3). By
{prf:ref}`prop-lie-solvable-permanence`(4) a non-zero solvable ideal contains a non-zero ideal of $L$ that is abelian. So (3) implies (2).
:::

:::{prf:proposition} Ideals of a semisimple Lie algebra
:label: prop-semisimple-lie-ideals

Let $L=\bigoplus_{s\in S}I_s$ be a semisimple Lie algebra over $R$, where the ideals $I_s$ are simple Lie algebras.

1. Every ideal $J$ of $L$ is the direct sum of the ideals $I_s$ that are contained in $J$. So the ideals $I_s$ are the minimal non-zero ideals of $L$, and they are uniquely
   determined by $L$.
1. Every ideal and every quotient of $L$ is semisimple, and for every ideal $J$ there is exactly one ideal $J'$ of $L$ with $L=J\oplus J'$.
1. $[L,L]=L$, $Z(L)=0$, and $\operatorname{rad}L=0$.
:::

:::{prf:proof}
Since $I_s$ is not abelian, its ideals $Z(I_s)$ and $[I_s,I_s]$ satisfy $Z(I_s)\neq I_s$ and $[I_s,I_s]\neq0$, so $Z(I_s)=0$ and $[I_s,I_s]=I_s$. Let $J$ be an ideal of
$L$, and let $x=\sum_sx_s\in J$ with $x_s\in I_s$. If $x_s\neq0$, then $x_s\notin Z(I_s)$, so there is $y\in I_s$ with $[y,x_s]\neq0$. By
{prf:ref}`prop-lie-direct-sum`(2) we have $[y,x_s]=[y,x]\in J\cap I_s$. So $J\cap I_s$ is a non-zero ideal of $I_s$, and it is equal to $I_s$. Thus $x$ is a sum of
elements of ideals $I_s\subseteq J$. This proves (1). In (2) the ideal $J$ is semisimple by (1), and the sum $J'$ of the other $I_s$ is an ideal with $L=J\oplus J'$, so
$L/J\cong J'$ is semisimple. By (1) it is the only such ideal. The first two claims of (3) follow from {prf:ref}`prop-lie-direct-sum`(2). An abelian ideal of $L$
contains none of the $I_s$, so it is $0$ by (1), and $\operatorname{rad}L=0$ by {prf:ref}`prop-trivial-radical`.
:::

:::{prf:theorem} Decomposition by an invariant form
:label: thm-invariant-form-decomposition

Let $L$ be a Lie algebra of finite dimension over a field $K$ of any characteristic. Suppose that there is a non-degenerate invariant symmetric bilinear form $B$ on $L$,
and that $0$ is the only ideal of $L$ that is abelian. Then $L=I\oplus I^\perp$ for every ideal $I$ of $L$, and $L$ is semisimple. Different minimal non-zero ideals of $L$ are
orthogonal for $B$.
:::

:::{prf:proof}
Let $I$ be an ideal. Then $I^\perp$ is an ideal by {prf:ref}`prop-trace-form`(2), and so is $J=I\cap I^\perp$. For $x,y\in J$ and $z\in L$ we have $[y,z]\in I$ and
$x\in I^\perp$, so $B([x,y],z)=B(x,[y,z])=0$. Since $B$ is non-degenerate, $[x,y]=0$. So $J$ is abelian, and $J=0$. Since $\dim I+\dim I^\perp=\dim L$ by
{prf:ref}`thm-bilinear-orthogonal-complement`(3), it follows that $L=I\oplus I^\perp$.

We show that $L$ is semisimple by induction on $\dim L$. If $L\neq0$, let $I$ be a minimal non-zero ideal of $L$. By {prf:ref}`prop-lie-direct-sum`(2) every ideal of the
Lie algebra $I$ or of the Lie algebra $I^\perp$ is an ideal of $L$. So $I$ has only the ideals $0$ and $I$, and it is not abelian by hypothesis. Hence $I$ is simple. The Lie
algebra $I^\perp$ has no non-zero abelian ideals. The restriction of $B$ to $I^\perp$ is non-degenerate, because an element of $I^\perp$ that is orthogonal to $I^\perp$ is
orthogonal to $L=I\oplus I^\perp$. By induction $I^\perp$ is semisimple, and so is $L$. If $I$ and $I'$ are different minimal non-zero ideals, then $I'=[I',I']$ and
$[I',I]\subseteq I\cap I'=0$ by {prf:ref}`prop-semisimple-lie-ideals`, so $B([x,y],z)=B(x,[y,z])=0$ for $x,y\in I'$ and $z\in I$.
:::

:::{prf:corollary} Non-degenerate Killing form
:label: cor-killing-nondegenerate

Let $L$ be a Lie algebra of finite dimension over a field $K$ of any characteristic. If the Killing form of $L$ is non-degenerate, then $0$ is the only abelian ideal of $L$, and
$L$ is semisimple. Moreover $L=I\oplus I^\perp$ for every ideal $I$ of $L$, and the Killing form of $I$ is non-degenerate.
:::

:::{prf:proof}
By {prf:ref}`prop-killing-form-ideal`(2) every abelian ideal is contained in $L^\perp=0$. So {prf:ref}`thm-invariant-form-decomposition` applies to $B=\kappa_L$. An element
of $I$ that is orthogonal to $I$ is orthogonal to $L=I\oplus I^\perp$, so it is $0$. By {prf:ref}`prop-killing-form-ideal`(1) the restriction of $\kappa_L$ to $I$ is
$\kappa_I$.
:::

:::{prf:theorem} Cartan's criterion for semisimplicity
:label: thm-cartan-semisimplicity

Let $L$ be a Lie algebra of finite dimension over a field $K$ of characteristic $0$. The following conditions are equivalent:

1. $\operatorname{rad}L=0$;
1. $0$ is the only ideal of $L$ that is abelian;
1. the Killing form of $L$ is non-degenerate;
1. $L$ is semisimple, that is, a direct sum of ideals that are simple Lie algebras.
:::

:::{prf:proof}
By {prf:ref}`prop-trivial-radical`, (1) and (2) are equivalent. {prf:ref}`cor-killing-nondegenerate` says that (3) implies (4), and
{prf:ref}`prop-semisimple-lie-ideals`(3) says that (4) implies (1). These implications hold in every characteristic. Now let $\operatorname{rad}L=0$, and let $N=L^\perp$ with respect to
$\kappa_L$. It is an ideal by {prf:ref}`prop-trace-form`. By {prf:ref}`prop-killing-form-ideal`(1), $\kappa_N(x,y)=\kappa_L(x,y)=0$ for all $x,y\in N$. So
$N$ is solvable by {prf:ref}`thm-cartan-solvability`(2), and $N\subseteq\operatorname{rad}L=0$. Hence (1) implies (3).
:::

:::{prf:corollary} Radical, quotients, and extension of the field
:label: cor-semisimple-quotient

Let $L$ be a Lie algebra of finite dimension over a field $K$ of characteristic $0$, and let $F$ be an extension field of $K$.

1. $L/\operatorname{rad}L$ is semisimple.
1. $L$ is semisimple if and only if $F\otimes_KL$ is semisimple.
1. $\operatorname{rad}(F\otimes_KL)=F\otimes_K\operatorname{rad}L$.
:::

:::{prf:proof}
By {prf:ref}`prop-lie-radical`(2) and {prf:ref}`thm-cartan-semisimplicity` we obtain (1). By the same theorem and {prf:ref}`prop-trace-form`(3) we obtain (2). For
(3), the ideal $F\otimes_K\operatorname{rad}L$ of $F\otimes_KL$ is solvable by {prf:ref}`prop-lie-solvable-permanence`(5). The quotient by it is
$F\otimes_K(L/\operatorname{rad}L)$, which is semisimple by (1) and (2), so its radical is $0$. The image of $\operatorname{rad}(F\otimes_KL)$ in the quotient is a solvable ideal, so it is
$0$.
:::

:::{prf:theorem} Derivations are inner
:label: thm-derivations-inner

Let $L$ be a Lie algebra of finite dimension over a field $K$ of any characteristic, and suppose that the Killing form of $L$ is non-degenerate. Then
$\operatorname{ad}\colon L\to\operatorname{Der}(L)$ is an isomorphism of Lie algebras. In particular, every derivation of $L$ is inner. If $K$ has characteristic $0$, this holds for all
semisimple Lie algebras $L$ of finite dimension over $K$.
:::

:::{prf:proof}
The kernel of $\operatorname{ad}$ is the abelian ideal $Z(L)$, which is $0$ by {prf:ref}`cor-killing-nondegenerate`. Let $D$ be a derivation of $L$. The map
$y\mapsto\operatorname{tr}(D\operatorname{ad}y)$ is a linear form on $L$. Since $\kappa$ is non-degenerate, by {prf:ref}`thm-nondegenerate-bilinear-forms`(5) there is
$x\in L$ with $\operatorname{tr}(D\operatorname{ad}y)=\kappa(x,y)$ for all $y\in L$. Let $E=D-\operatorname{ad}x$. This is a derivation, and
$\operatorname{tr}(E\operatorname{ad}y)=0$ for all $y\in L$. By {prf:ref}`prop-lie-derivations`(2) we have $\operatorname{ad}(Ey)=[E,\operatorname{ad}y]$. So for all
$y,z\in L$
$$
\kappa(Ey,z)=\operatorname{tr}([E,\operatorname{ad}y]\operatorname{ad}z)=\operatorname{tr}(E[\operatorname{ad}y,\operatorname{ad}z])=\operatorname{tr}(E\operatorname{ad}[y,z])=0.
$$
Hence $Ey=0$ for all $y$, and $D=\operatorname{ad}x$. The last claim follows from {prf:ref}`thm-cartan-semisimplicity`.
:::

:::{prf:proposition} Faithful irreducible modules
:label: prop-irreducible-lie-criterion

Let $K$ be an algebraically closed field of characteristic $0$, and let $L$ be a Lie algebra over $K$ that has a faithful irreducible module $V$ of finite dimension over $K$.

1. $\operatorname{rad}L=Z(L)$, and this is the set of all elements of $L$ that act on $V$ as multiplication by a scalar. So its dimension is at most $1$.
1. If every element of $L$ acts on $V$ with trace $0$, then $L$ is semisimple.
:::

:::{prf:proof}
The Lie algebra $L$ is isomorphic to a subalgebra of $\mathfrak{gl}(V)$, so it has finite dimension, and $I=\operatorname{rad}L$ is solvable. By {prf:ref}`thm-lie` there are $v\neq0$ in $V$ and a
linear form $\lambda$ on $I$ with $yv=\lambda(y)v$ for all $y\in I$. By {prf:ref}`lem-lie-weight-invariance` the set $W$ of all such $v$, together with $0$, is a submodule of $V$. Since
$V$ is irreducible, $W=V$. So the elements of $I$ act on $V$ as scalars. An element $x$ of $L$ that acts as a scalar satisfies $[x,y]V=0$ for all $y\in L$, so
$[x,y]=0$ since $V$ is faithful, and $x\in Z(L)$. Finally $Z(L)$ is an abelian ideal, so $Z(L)\subseteq I$. This proves (1). In (2), let $x\in\operatorname{rad}L$ act as the scalar
$\lambda$. Then $0=\dim(V)\lambda$, so $\lambda=0$, and $x=0$. By {prf:ref}`thm-cartan-semisimplicity` the Lie algebra $L$ is semisimple.
:::

:::{prf:example} Matrices of trace zero
:label: ex-special-linear-lie-algebra

Let $K$ be a field of any characteristic, and let $n\geq1$.

1. The Killing form of $\mathfrak{gl}_n(K)$ is $\kappa(x,y)=2n\operatorname{tr}(xy)-2\operatorname{tr}(x)\operatorname{tr}(y)$. For
   $$
   (\operatorname{ad}x\operatorname{ad}y)(z)=xyz-xzy-yzx+zyx,
   $$
   and the map $z\mapsto azb$ on $n\times n$ matrices has the trace $\operatorname{tr}(a)\operatorname{tr}(b)$, because the coefficient of $E_{ij}$ in $aE_{ij}b$ is $a_{ii}b_{jj}$.
1. Hence $\kappa(x,y)=2n\operatorname{tr}(xy)$ on the ideal $\mathfrak{sl}_n(K)$, by {prf:ref}`prop-killing-form-ideal`(1). If $n\geq2$, this form is non-degenerate if and only if
   the characteristic of $K$ does not divide $2n$. If $2n=0$ in $K$, the form is $0$. Now suppose that $2n\neq0$ in $K$, and let $x\in\mathfrak{sl}_n(K)$ with $\operatorname{tr}(xy)=0$ for all $y\in\mathfrak{sl}_n(K)$. With $y=E_{ij}$ for
   $i\neq j$ we see that $x$ is diagonal, and with $y=E_{ii}-E_{jj}$ that $x$ is a scalar matrix $c1$. So $nc=\operatorname{tr}(x)=0$, and $x=0$.
1. For $n=2$ the values on the basis $e,h,f$ are $\kappa(h,h)=8$, $\kappa(e,f)=4$, and $\kappa(e,e)=\kappa(f,f)=\kappa(e,h)=\kappa(f,h)=0$. The determinant of the form in this basis is
   $-128$.
1. Let $n\geq2$, and suppose that the characteristic of $K$ does not divide $2n$. Then $\mathfrak{sl}_n(K)$ is simple. For let $J$ be a non-zero ideal, and let $x\neq0$ in $J$. For
   $i\neq j$ we have
   $$
   [E_{ij},[E_{ij},x]]=-2x_{ji}E_{ij}.
   $$
   So if $x$ is not diagonal, then $E_{ij}\in J$ for some $i\neq j$. If $x$ is diagonal, then it is not a scalar matrix, because $x\neq0$ has trace $0$ and $n\neq0$ in $K$. So $x_{ii}\neq x_{jj}$ for some $i\neq j$,
   and $[x,E_{ij}]=(x_{ii}-x_{jj})E_{ij}$ shows again that $E_{ij}\in J$. Then $J$ contains $E_{ji}$, because $[E_{ji},[E_{ji},E_{ij}]]=-2E_{ji}$, and it contains
   $E_{kj}=[E_{ki},E_{ij}]$ and $E_{ik}=[E_{ij},E_{jk}]$ for all $k$ different from $i$ and $j$. By repeating this step we see that $J$ contains all $E_{kl}$ with $k\neq l$. So it contains
   all $E_{kk}-E_{ll}=[E_{kl},E_{lk}]$, and $J=\mathfrak{sl}_n(K)$. This algebra is not abelian by {prf:ref}`ex-linear-lie-algebras`(1).
:::

:::{prf:example} Matrices modulo scalar matrices in characteristic $p$
:label: ex-lie-semisimple-characteristic-p

Let $K$ be a field of characteristic $p\geq3$. The scalar matrices $K1$ form an ideal of $\mathfrak{gl}_p(K)$, and they are contained in $\mathfrak{sl}_p(K)$, because $\operatorname{tr}(1)=p=0$. Let
$G=\mathfrak{gl}_p(K)/K1$ and $S=\mathfrak{sl}_p(K)/K1$.

1. The ideals of $G$ are $0$, $S$, and $G$, and $S$ is a simple Lie algebra. For by {prf:ref}`prop-lie-quotient`(3) a non-zero ideal of $G$ has the form $J/K1$, where $J$ is
   an ideal of $\mathfrak{gl}_p(K)$ that contains a matrix that is not scalar. The argument of {prf:ref}`ex-special-linear-lie-algebra`(4) uses only brackets with matrices $E_{kl}$ with
   $k\neq l$ and that $2\neq0$ in $K$, so it shows that $\mathfrak{sl}_p(K)\subseteq J$. Since $\mathfrak{sl}_p(K)$ has codimension $1$ in $\mathfrak{gl}_p(K)$, there are only two possibilities for $J$. The same
   argument for ideals of $\mathfrak{sl}_p(K)$ shows that $0$ and $S$ are the only ideals of $S$. The Lie algebra $S$ is not abelian, because $E_{11}-E_{22}$ is not a scalar matrix.
1. The Killing form of $S$ is $0$. For let $x,y\in\mathfrak{sl}_p(K)$. The endomorphism $\operatorname{ad}x\operatorname{ad}y$ of $\mathfrak{gl}_p(K)$ maps $\mathfrak{gl}_p(K)$ into $\mathfrak{sl}_p(K)$, and it is $0$ on $K1$. So its
   trace, which is $2p\operatorname{tr}(xy)-2\operatorname{tr}(x)\operatorname{tr}(y)=0$, is equal to the trace of the endomorphism of $S$ induced by it. So the converse of
   {prf:ref}`cor-killing-nondegenerate` fails: a simple Lie algebra may have the Killing form $0$.
1. $\operatorname{rad}G=0$ by {prf:ref}`prop-trivial-radical`, because $S$ and $G$ are not abelian. But $G$ is not semisimple, because $[G,G]\subseteq S\neq G$, in contrast to
   {prf:ref}`prop-semisimple-lie-ideals`(3).

The case $p=2$ is different. Then $h=1$ in the basis $e,h,f$ of $\mathfrak{sl}_2(K)$ in {prf:ref}`ex-linear-lie-algebras`(2), and $[h,e]=[h,f]=0$ and $[e,f]=1$. So
$\mathfrak{sl}_2(K)/K1$ is abelian, and $\mathfrak{gl}_2(K)/K1$ is solvable.
:::

:::{prf:example} The vector product in characteristic $2$
:label: ex-lie-semisimple-characteristic-2

Let $K$ be a field, let $S=K^3$ with the bracket $[x,y]=x\times y$ of {prf:ref}`ex-cross-product`, and let $e_1,e_2,e_3$ be the standard basis of $K^3$. Then
$e_1\times e_2=e_3$, $e_2\times e_3=e_1$, and $e_3\times e_1=e_2$.

1. $S$ is simple. It is not abelian. Let $J$ be an ideal of $S$, and let $x\neq0$ be an element of $J$. The formula $x\times(y\times z)=(x\cdot z)y-(x\cdot y)z$ of
   {prf:ref}`ex-cross-product` gives
   $$
   e_1\times(e_2\times x)=x_1e_2,\qquad e_2\times(e_3\times x)=x_2e_3,\qquad e_3\times(e_1\times x)=x_3e_1.
   $$
   So $J$ contains one of the vectors $e_i$, and then also the other two, which are up to the sign its products with basis vectors. Hence $J=S$.
1. The Killing form of $S$ is $\kappa(x,y)=-2(x\cdot y)$. For by the same formula $\operatorname{ad}x\operatorname{ad}y$ is the difference of the maps
   $z\mapsto(x\cdot z)y$ and $z\mapsto(x\cdot y)z$, which have the traces $x\cdot y$ and $3(x\cdot y)$. So if $K$ has characteristic $2$, then the Killing form of the simple Lie algebra
   $S$ is $0$.
1. Let $K$ have characteristic $2$. The linear map $D$ with $De_1=0$, $De_2=e_2$, and $De_3=e_3$ is a derivation of $S$. For both sides of the equation
   $D[x,y]=[Dx,y]+[x,Dy]$ are bilinear, and they are $0$ if $x=y$. So it is sufficient to consider the pairs $(e_1,e_2)$, $(e_2,e_3)$, and $(e_3,e_1)$, for which the equation says that
   $e_3=e_3$, $0=2e_1$, and $e_2=e_2$. The derivation $D$ is not inner, because by {prf:ref}`ex-cross-product` the matrix of $\operatorname{ad}x$ has zero diagonal for every
   $x\in S$.
1. Let $K$ have characteristic $2$, and let $L=\operatorname{ad}S+KD$. Since $[D,\operatorname{ad}x]=\operatorname{ad}(Dx)$ by {prf:ref}`prop-lie-derivations`(2),
   this is a subalgebra of $\operatorname{Der}(S)$, and $[L,L]\subseteq\operatorname{ad}S\neq L$. So $L$ is not semisimple, by {prf:ref}`prop-semisimple-lie-ideals`(3). But
   $\operatorname{rad}L=0$. For let $A$ be an ideal of $L$ that is abelian. By (1) we have $Z(S)=0$, so $\operatorname{ad}S\cong S$ is simple, and its abelian ideal
   $A\cap\operatorname{ad}S$ is $0$. For $E\in A$ and $x\in S$ it follows that $\operatorname{ad}(Ex)=[E,\operatorname{ad}x]\in A\cap\operatorname{ad}S=0$, so $Ex\in Z(S)=0$. Hence $A=0$,
   and $\operatorname{rad}L=0$ by {prf:ref}`prop-trivial-radical`.
:::

:::{prf:remark} The word semisimple
:label: rem-lie-semisimple-terminology

A semisimple Lie algebra is often defined as a Lie algebra $L$ of finite dimension over a field with $\operatorname{rad}L=0$. In characteristic $0$ this is the same as in
{prf:ref}`def-semisimple-lie-algebra`, by {prf:ref}`thm-cartan-semisimplicity`. In general, for a Lie algebra $L$ of finite dimension over a field, we have the implications
$$
\kappa_L\text{ is non-degenerate}\quad\Longrightarrow\quad L\text{ is semisimple}\quad\Longrightarrow\quad\operatorname{rad}L=0,
$$
and neither of them can be reversed in characteristic $p>0$. This is shown by {prf:ref}`ex-lie-semisimple-characteristic-p` for $p\geq3$ and by
{prf:ref}`ex-lie-semisimple-characteristic-2` for $p=2$. Over a ring that is not a field the notions may differ also in characteristic $0$. For example, the Killing form of
$L=\mathfrak{sl}_2(\mathbb{Z})$ has the determinant $-128$, so $L^\perp=0$ by {prf:ref}`cor-invertible-matrices`(2). Since $L$ is contained in the simple Lie algebra
$\mathfrak{sl}_2(\mathbb{Q})$, and an abelian ideal of $L$ spans an abelian ideal there, $\operatorname{rad}L=0$. But $L$ is not semisimple, because it has no minimal
non-zero ideals: every non-zero ideal $I$ contains the smaller ideal $2I\neq0$. The situation for rings is
similar. There the ring is called semisimple if it is a direct sum of simple modules, and J-semisimple if its radical is zero ({prf:ref}`rem-semisimple-terminology`).
:::

% history

Killing called a Lie algebra semisimple if its radical is zero, proved that the complex Lie
algebras with this property are products of simple ones, and determined the simple complex Lie
algebras by means of the characteristic polynomial of $\operatorname{ad}x$. The form that is now
named after Killing was introduced by Cartan in his doctoral thesis, together with the two criteria
in {prf:ref}`thm-cartan-solvability` and {prf:ref}`thm-cartan-semisimplicity`. These results date
from the years 1888 to 1894. In 1935 Jacobson showed that the great majority of these results hold
over every field of characteristic zero. This is the account in Bourbaki's historical note
(Historical Note to Chapters I to III, part IV of {cite}`BourbakiLie1`).

Bourbaki and Serre define semisimple Lie algebras by the absence of non-zero abelian ideals, or by
the vanishing of the radical, and obtain the decomposition into simple ideals from the Killing form
(Chapter I, § 6 of {cite}`BourbakiLie1`; Chapter II of {cite}`Serre1987Lie`). Both state this decomposition and the
theorem on derivations for Lie algebras of finite dimension in characteristic $0$.
{prf:ref}`thm-invariant-form-decomposition`, {prf:ref}`cor-killing-nondegenerate`, and
{prf:ref}`thm-derivations-inner` hold in every characteristic, except for the last claim of
{prf:ref}`thm-derivations-inner`, which needs characteristic $0$. Kaplansky describes the same
path for Lie algebras of characteristic $0$, and remarked in 1963 that no direct proof of the
decomposition had been found for those with radical zero (p. 123 of {cite}`Kaplansky1963Lie`).

Kaplansky's survey also discusses characteristic $p$: the Lie algebra of all $p\times p$ matrices
modulo the scalar matrices has radical zero and is not a direct sum of simple Lie algebras,
and there are simple Lie algebras whose Killing form is zero (pp. 129–130 of
{cite}`Kaplansky1963Lie`). The survey does not exclude $p=2$, where the first of these Lie
algebras is solvable. In two exercises Bourbaki treats the ideals of $\mathfrak{gl}_n(K)$ in every
characteristic $p$, except in the case $n=p=2$, and the simple Lie algebras of dimension $3$, which
have derivations that are not inner if $p=2$ (Chapter I, § 6, Exercises 23 and 24 of
{cite}`BourbakiLie1`).

% formalisation-note

Mathlib has separate names for the three properties in the chain of implications of {prf:ref}`rem-lie-semisimple-terminology`, all
over commutative rings. A non-degenerate Killing form is called
`LieAlgebra.IsKilling`, a direct sum of simple ideals `LieAlgebra.IsSemisimple`, and radical zero
`LieAlgebra.HasTrivialRadical`. They are treated in the folder `Mathlib/Algebra/Lie/Semisimple` by Oliver Nash and Johan
Commelin, and in the file `Killing.lean` of `Mathlib/Algebra/Lie` by Oliver Nash. In the same folder the decomposition by an
invariant form, in `InvariantForm.lean`, is by Johan Commelin. The documentation of this file says that it follows a paper of Dieudonné of 1953,
*On semi-simple Lie algebras*. Cartan's criteria are by Janos Wolosz, and the theorem on derivations is by Frédéric Marbach. Of
{prf:ref}`thm-cartan-solvability` only the direction from the Killing form to solvability was found there, and of part (1) only
the case in which the trace form of $V$ is $0$ on all of $L$.

Some results that were not found in Mathlib are formalised in Tau Ceti, in the folder `TauCeti/Algebra/Lie`, by the Tau Ceti contributors:
{prf:ref}`cor-semisimple-quotient` in `Solvable/Basic.lean` and `BaseChange/Radical.lean`, with radical zero in place of semisimple, the
last claim of {prf:ref}`prop-trace-form`(3) in `Killing/BaseChange.lean`, the orthogonality of the ideals in {prf:ref}`thm-invariant-form-decomposition` in
`InvariantForm/Basic.lean`, and the Killing forms of $\mathfrak{gl}_n(K)$, $\mathfrak{sl}_n(K)$, and $\mathfrak{sl}_2(K)$ in the
files `Killing.lean` of the folders `GeneralLinear`, `SpecialLinear`, and `Sl2`. The converse of Cartan's criterion, the
simplicity of $\mathfrak{sl}_n(K)$, and the counterexamples in characteristic $p$ were found in neither of the two libraries.
