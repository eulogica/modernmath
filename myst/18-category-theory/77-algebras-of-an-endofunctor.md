(sec-algebras-of-an-endofunctor)=
# Algebras of an endofunctor

An algebra of an endofunctor is an object together with a morphism to it from its image under the endofunctor. Initial algebras formalise definitions by recursion, and terminal coalgebras formalise definitions by corecursion. For example, the natural numbers with zero and the successor map are an initial algebra.

An algebra of a monad is an algebra of the underlying endofunctor that satisfies two equations. Without a monad there are no equations, and still the initial algebra, if it exists, has a strong property: its structure morphism is an isomorphism.

This page contains the following statements.

* {prf:ref}`def-algebra-of-an-endofunctor` introduces algebras and coalgebras, and {prf:ref}`prop-algebras-of-an-endofunctor-basic` contains the first properties of their categories.
* {prf:ref}`thm-lambek-lemma` is Lambek's lemma on initial algebras and terminal coalgebras.
* {prf:ref}`thm-algebras-of-adjoint-endofunctors` identifies the algebras of a left adjoint with the coalgebras of its right adjoint.
* {prf:ref}`ex-initial-algebras` contains natural numbers, sequences, ordered sets, and an endofunctor without an initial algebra.

:::{prf:definition} Algebras and coalgebras of an endofunctor
:label: def-algebra-of-an-endofunctor

Let $T\colon\mathcal C\to\mathcal C$ be a functor. An *algebra* of $T$, or *$T$-algebra*, is a pair $(A,a)$ of an object $A$ of $\mathcal C$ and a morphism $a\colon TA\to A$, the *structure morphism*. A *morphism* $(A,a)\to(B,b)$ is a morphism $f\colon A\to B$ of $\mathcal C$ with $fa=b\,T(f)$. The $T$-algebras form a category $\mathrm{Alg}(T)$ with a forgetful functor $U\colon\mathrm{Alg}(T)\to\mathcal C$.

A *coalgebra* of $T$ is a pair $(C,c)$ of an object $C$ and a morphism $c\colon C\to TC$, and a morphism $(C,c)\to(D,d)$ is a morphism $f\colon C\to D$ with $T(f)\,c=d\,f$. The category of coalgebras is denoted by $\mathrm{Coalg}(T)$. So $\mathrm{Coalg}(T)$ is the opposite of the category of algebras of $T^{\mathrm{op}}\colon\mathcal C^{\mathrm{op}}\to\mathcal C^{\mathrm{op}}$.
:::

For a monad $T$ the Eilenberg–Moore category of {prf:ref}`def-eilenberg-moore` is a full subcategory of $\mathrm{Alg}(T)$.

:::{prf:proposition} Basic properties of algebras
:label: prop-algebras-of-an-endofunctor-basic

Let $S$ and $T$ be endofunctors of a category $\mathcal C$.

1. The forgetful functor $U\colon\mathrm{Alg}(T)\to\mathcal C$ is faithful and conservative, and it reflects monomorphisms and epimorphisms.
1. A natural transformation $\sigma\colon S\Rightarrow T$ gives a functor $\sigma^*\colon\mathrm{Alg}(T)\to\mathrm{Alg}(S)$ over $\mathcal C$ that sends $(A,a)$ to $(A,a\sigma_A)$. We have $1_T^*=1$ and $(\sigma\tau)^*=\tau^*\sigma^*$ for $\tau\colon R\Rightarrow S$. If $\sigma$ is an isomorphism, then so is $\sigma^*$.

The corresponding statements hold for coalgebras, where $\sigma\colon S\Rightarrow T$ gives a functor $\mathrm{Coalg}(S)\to\mathrm{Coalg}(T)$ that sends $(C,c)$ to $(C,\sigma_Cc)$.
:::

:::{prf:proof}
(1) A morphism of algebras is a morphism of $\mathcal C$, so $U$ is faithful, and it reflects monomorphisms and epimorphisms by {prf:ref}`prop-conservative-basic`(3). Let $f\colon(A,a)\to(B,b)$ be a morphism of algebras that has an inverse $g$ in $\mathcal C$. Then $gb=gb\,T(f)T(g)=gfa\,T(g)=a\,T(g)$, so $g$ is a morphism of algebras.

(2) Let $f\colon(A,a)\to(B,b)$ be a morphism of $T$-algebras. Then $fa\sigma_A=b\,T(f)\sigma_A=b\sigma_B\,S(f)$ by naturality. So $f$ is a morphism of $S$-algebras, and $\sigma^*$ is a functor. The two equations are clear, and they show that $(\sigma^{-1})^*$ is the inverse of $\sigma^*$.

The statements for coalgebras follow by passing to the opposite category.
:::

:::{prf:theorem} Lambek's lemma
:label: thm-lambek-lemma

Let $T$ be an endofunctor of a category $\mathcal C$.

1. If $(A,a)$ is an initial object of $\mathrm{Alg}(T)$, then $a\colon TA\to A$ is an isomorphism.
1. If $(C,c)$ is a terminal object of $\mathrm{Coalg}(T)$, then $c\colon C\to TC$ is an isomorphism.

:::

:::{prf:proof}
(1) The pair $(TA,T(a))$ is an algebra, and $a\colon(TA,T(a))\to(A,a)$ is a morphism of algebras. Let $i\colon(A,a)\to(TA,T(a))$ be the unique morphism of algebras. Then $ai$ is an endomorphism of the initial algebra, so $ai=1_A$. Since $i$ is a morphism of algebras, $ia=T(a)\,T(i)=T(ai)=1_{TA}$.

(2) This is (1) for the endofunctor $T^{\mathrm{op}}$ of $\mathcal C^{\mathrm{op}}$.
:::

:::{prf:theorem} Algebras of adjoint endofunctors
:label: thm-algebras-of-adjoint-endofunctors

Let $F$ and $G$ be endofunctors of a category $\mathcal C$ with $F\dashv G$. For an $F$-algebra $(A,a)$ let $\hat a\colon A\to GA$ be the transpose of $a\colon FA\to A$. Then $(A,a)\mapsto(A,\hat a)$, with the identity on morphisms, is an isomorphism of categories

$$
\mathrm{Alg}(F)\cong\mathrm{Coalg}(G).
$$

:::

:::{prf:proof}
Transposition is a bijection $\mathcal C(FA,A)\cong\mathcal C(A,GA)$ for every object $A$. Let $f\colon A\to B$ be a morphism, and let $a\colon FA\to A$ and $b\colon FB\to B$ be structure morphisms. By naturality the transpose of $fa\colon FA\to B$ is $G(f)\hat a$, and the transpose of $b\,F(f)\colon FA\to B$ is $\hat b f$. So $f$ is a morphism of $F$-algebras if and only if it is a morphism of $G$-coalgebras.
:::

For example, for a set $S$ the functor $X\mapsto X\times S$ on sets is left adjoint to $X\mapsto X^S$. An algebra $X\times S\to X$ and the corresponding coalgebra $X\to X^S$ describe the same action of the words in the alphabet $S$ on $X$.

:::{prf:example} Initial algebras and terminal coalgebras
:label: ex-initial-algebras

1. Let $T$ be the endofunctor $X\mapsto X\sqcup\{*\}$ of $\mathbf{Set}$. A $T$-algebra is a set $A$ with a map $s\colon A\to A$ and an element $z$. The natural numbers with the successor map and $0$ are an initial $T$-algebra, because for every algebra $(A,s,z)$ there is exactly one map $f\colon\mathbb N\to A$ with $f(0)=z$ and $f(n+1)=s(f(n))$ for all $n$. The structure map $\mathbb N\sqcup\{*\}\to\mathbb N$ is bijective, as in {prf:ref}`thm-lambek-lemma`.
1. Let $S$ be a set and let $T$ be the endofunctor $X\mapsto S\times X$ of $\mathbf{Set}$. A coalgebra is a set $C$ with maps $h\colon C\to S$ and $t\colon C\to C$. The set $S^{\mathbb N}$ of sequences in $S$ with $h(x)=x_0$ and $t(x)=(x_{n+1})_n$ is a terminal coalgebra: the unique morphism from $(C,h,t)$ sends $c$ to the sequence $(h(t^n(c)))_n$. The initial algebra of $T$ is the empty set.
1. A partially ordered set $P$ is a category in which there is a morphism $x\to y$ if and only if $x\leq y$. An endofunctor of $P$ is a monotone map $f\colon P\to P$, an algebra is an element $x$ with $f(x)\leq x$, and an initial algebra is a least element with this property. By {prf:ref}`thm-lambek-lemma` it is a fixed point of $f$, and hence the least fixed point. If $P$ is a complete lattice, then initial algebras and terminal coalgebras exist by {prf:ref}`def-least-fixed-point` and {prf:ref}`thm-knaster-tarski`.
1. The endofunctor of $\mathbf{Set}$ that sends a set $X$ to the set $\mathcal P(X)$ of its subsets and a map $f$ to $Y\mapsto f(Y)$ has no initial algebra and no terminal coalgebra. For otherwise {prf:ref}`thm-lambek-lemma` would give a set $X$ with a bijection between $X$ and $\mathcal P(X)$. There is no surjective map $g\colon X\to\mathcal P(X)$, since $\{x\in X:x\notin g(x)\}$ is not in its image.

:::

% history

Adámek, Milius, and Moss study the existence of initial algebras without transfinite iteration, and they recall the statement that the structure morphism of an initial algebra is an isomorphism as Lambek's lemma (Section 2 of {cite}`AdamekMiliusMoss2021`). Riehl attributes the dual statement for terminal coalgebras to Lambek too, and explains a theorem of Freyd by which the unit interval is a terminal coalgebra in the category of spaces with two different closed base points (Section E.3 of {cite}`Riehl2016`). The proof of {prf:ref}`thm-lambek-lemma` is the usual one.

% formalisation-note

In Mathlib, algebras and coalgebras of endofunctors are in `Mathlib/CategoryTheory/Endofunctor/Algebra.lean` by Kim Morrison, Bhavik Mehta, Johan Commelin, Reid Barton, Robert Y. Lewis, and Joseph Hua. The links do not cover {prf:ref}`ex-initial-algebras`.
