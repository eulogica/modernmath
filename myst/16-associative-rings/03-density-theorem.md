---
description: "The Jacobson density theorem: a ring acting on a semisimple module agrees, on every finite set of vectors, with each endomorphism of the module over its endomorphism ring."
---

(sec-density)=
# The Jacobson density theorem

A ring acting on a semisimple module $V$ can be compared with all the endomorphisms of $V$ as a
module over $k=\mathrm{End}({}_RV)$: by the Jacobson density theorem, it agrees with each of
them on every finite set of vectors. For a faithful simple module this describes the left
primitive rings as dense rings of linear transformations of vector spaces over division rings,
and for artinian rings it recovers the structure of simple artinian rings. Its counterpart for
C*-algebras is Kadison's transitivity theorem ({prf:ref}`thm-kadison-transitivity`).

:::{prf:definition} Dense action
:label: def-dense-action

Let $R$ and $k$ be rings, $V$ an $(R,k)$-bimodule, and $E=\mathrm{End}(V_k)$,
acting on the left of $V$. Then $R$ *acts densely* on $V_k$ if for every
$f\in E$ and all $v_1,\dots,v_n\in V$ there is $r\in R$ with $rv_i=f(v_i)$
for $i=1,\dots,n$. This means that the image of $R$ in $E$ is dense for the
topology on $E$ with basic open sets $\{g\in E:g(v_i)=v_i'\text{ for }
i\leq n\}$. When $k$ is a division ring, a
subset $S$ of $E$ is *$m$-transitive* if for $n\leq m$ linearly
independent vectors $v_1,\dots,v_n$ and arbitrary vectors
$v_1',\dots,v_n'$ there is $s\in S$ with $s(v_i)=v_i'$ for all $i$, and
*dense* if it is $m$-transitive for every $m$; the ring $R$ acts densely on $V_k$ if and only if
its image is a dense ring of linear transformations in this sense.
:::

:::{prf:lemma}
:label: lem-density

Let $V$ be a semisimple left $R$-module, $k=\mathrm{End}({}_RV)$, and
$E=\mathrm{End}(V_k)$. Every $R$-submodule of $V$ is an $E$-submodule.
:::

:::{prf:proof}
If $W$ is an $R$-submodule, write $V=W\oplus W'$ and let $e\in k$ be the
projection onto $W$. For $f\in E$, $f(W)=f(We)=(fW)e\subseteq W$.
:::

:::{prf:theorem} Jacobson density theorem
:label: thm-jacobson-density

Let $R$ be a ring and $V$ a semisimple left $R$-module. Then $R$ acts densely
on $V_k$, where $k=\mathrm{End}({}_RV)$.
:::

:::{prf:proof}
Let $f\in\mathrm{End}(V_k)$ and $v_1,\dots,v_n\in V$. The module $V^n$ is
semisimple, with $\mathrm{End}({}_RV^n)\cong M_n(k)$, and the map
$(w_1,\dots,w_n)\mapsto(f(w_1),\dots,f(w_n))$ commutes with every matrix in
$M_n(k)$ acting on the right. By {prf:ref}`lem-density` applied to the
cyclic submodule $R(v_1,\dots,v_n)$ of $V^n$, this map sends
$(v_1,\dots,v_n)$ into $R(v_1,\dots,v_n)$; that is, there is $r\in R$ with
$rv_i=f(v_i)$ for all $i$.
:::

:::{prf:corollary}
:label: cor-density-finite

In the density theorem, if $V$ is finitely generated as a right $k$-module,
then the natural map $R\to\mathrm{End}(V_k)$ is surjective.
:::

:::{prf:proof}
If $v_1,\dots,v_n$ generate $V_k$ and $rv_i=f(v_i)$ for all $i$, then
$r\sum_iv_ia_i=\sum_if(v_i)a_i=f(\sum_iv_ia_i)$.
:::

:::{prf:theorem} Structure of left primitive rings
:label: thm-primitive-structure

Let $R$ be a left primitive ring, $V$ a faithful simple left $R$-module, and
$k=\mathrm{End}({}_RV)$, a division ring. Then $R$ is isomorphic to a dense ring
of linear transformations of the right $k$-vector space $V$. If $R$ is left
artinian, then $n=\dim V_k$ is finite and $R\cong M_n(k)$. If $R$ is not left
artinian, then $\dim V_k$ is infinite, and for every $n>0$ some subring of $R$
has a ring homomorphism onto $M_n(k)$. The first case recovers the Wedderburn–Artin theorem for simple
artinian rings, which are the left artinian left primitive rings.
:::

:::{prf:proof}
The map $R\to\mathrm{End}(V_k)$ is injective because $V$ is faithful, and its
image is dense by the density theorem. If $\dim V_k=n<\infty$, it is
surjective by {prf:ref}`cor-density-finite`. If $V$ has infinitely many
linearly independent vectors $v_1,v_2,\dots$, let $V_n$ be the span of the
first $n$ and $\mathfrak{A}_n=\{r\in R:rV_n=0\}$; density gives $r$ with
$rV_n=0$ and $rv_{n+1}\neq0$, so $\mathfrak{A}_1\supsetneq\mathfrak{A}_2
\supsetneq\cdots$ and $R$ is not left artinian, while the subring
$R_n=\{r\in R:rV_n\subseteq V_n\}$ maps onto $\mathrm{End}((V_n)_k)\cong
M_n(k)$ with kernel $\mathfrak{A}_n$.
:::

:::{prf:theorem}
:label: thm-two-transitive

Let $R$ be a ring of linear transformations of a non-zero right vector space
$V$ over a division ring $k$, and $E=\mathrm{End}(V_k)$. Then $R$ is
$1$-transitive if and only if $V$ is a simple $R$-module, and in that case $R$
is left primitive. Moreover, the following are equivalent: $R$ is
$2$-transitive; $R$ is $1$-transitive and $\mathrm{End}({}_RV)=k$; $R$ is dense
in $E$.
:::

:::{prf:proof}
Suppose $R$ is $2$-transitive and $\lambda\in\mathrm{End}({}_RV)$. For $v\neq0$,
the vectors $v$ and $v\lambda$ are linearly dependent, for otherwise some $r$
would satisfy $rv=0$ and $r(v\lambda)\neq0$, while $r(v\lambda)=(rv)\lambda$.
So $v\lambda=va$ with $a\in k$, and writing any $w$ as $sv$ gives $w\lambda=
s(v\lambda)=wa$; thus $\lambda=a$. The density theorem gives the rest.
:::

:::{prf:corollary}
:label: cor-closed-field-transitive

Let $k$ be an algebraically closed field, $V$ a finite-dimensional vector
space over $k$, and $R$ a $k$-subalgebra of $\mathrm{End}(V_k)$. If $R$ is
$1$-transitive, that is, if $V$ has no $R$-invariant subspaces other than $0$
and $V$, then $R=\mathrm{End}(V_k)$. In general $1$-transitivity is weaker than density: a field $K\supsetneq k$
of finite degree over a field $k$ that is not algebraically closed acts
$1$-transitively, but not $2$-transitively, on itself.
:::

:::{prf:proof}
By Schur's lemma $\mathrm{End}({}_RV)$ is a division algebra; it contains $k$
and is finite-dimensional over it, so it equals $k$ as in the proof of
{prf:ref}`cor-wedderburn-algebras`. Then $R$ is dense by
{prf:ref}`thm-two-transitive`, and $R=\mathrm{End}(V_k)$ by
{prf:ref}`cor-density-finite`.
:::

:::{prf:remark}
:label: rem-kadison-density

For an irreducible representation of a C*-algebra on a Hilbert space $H$,
Kadison's transitivity theorem ({prf:ref}`thm-kadison-transitivity`)
gives more than density: an operator on $H$ can be matched on a
finite-dimensional subspace by an element of norm almost that of the
operator. It follows that topologically irreducible representations are
algebraically irreducible ({prf:ref}`cor-topological-algebraic`), that
is, that $H$ is a simple module, so the density theorem applies to them.
:::

% history

In 1945 Jacobson published two papers that removed the chain conditions from the structure
theory of rings. One of them treats the simple rings {cite:p}`Jacobson1945Simple`; it is there
that the density theorem appeared. The other replaces the nilpotent radical by the intersection
of the maximal left ideals, which makes sense for every ring {cite:p}`Jacobson1945Radical`. The
theorem is therefore named after Jacobson, and Lam calls it the density theorem of Jacobson and
Chevalley. The book presents it as a generalisation of the Wedderburn–Artin theorem to the left
primitive rings, which are described by it as in {prf:ref}`thm-primitive-structure` (p. 171 of
{cite}`Lam2001`).

The proof given here, which applies {prf:ref}`lem-density` to the direct sum of $n$ copies of
the module, is attributed by Lam to Bourbaki (p. 179 of {cite}`Lam2001`), whose *Algèbre* treats
modules and semisimple rings in the chapter of 1958 {cite:p}`BourbakiAlgebre8`. It is because of
this step that the theorem is stated for semisimple modules and not only for simple ones. The
text follows Section 11 of Lam's book {cite:p}`Lam2001`.
