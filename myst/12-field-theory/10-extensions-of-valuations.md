(sec-extensions-of-valuations)=
# Extensions of valuations

Every valuation of a field $K$ extends to a valuation of every field that contains $K$, but there
can be more than one extension. Their number can reflect a factorisation in the larger field: the
$5$-adic valuation of $\mathbb{Q}$ has two extensions to $\mathbb{Q}(i)$, because $5=(2+i)(2-i)$,
while the $2$-adic and the $3$-adic valuations have only one each. If the larger field $L$ is
algebraic over $K$, then the valuation rings of $L$ that extend a valuation ring $A$ of $K$
correspond to the maximal ideals of the integral closure of $A$ in $L$.

This page contains

* domination of local rings, and its relation to extensions of valuations ({prf:ref}`def-domination`, {prf:ref}`def-extension-of-a-valuation`, and {prf:ref}`prop-extensions-and-domination`);
* the theorem that the maximal local subrings of a field are its valuation rings, and the existence of a valuation ring with a given centre ({prf:ref}`lem-maximal-ideal-in-simple-extension`,
  {prf:ref}`thm-maximal-local-subrings`, and {prf:ref}`cor-valuation-rings-with-given-centre`);
* integral closures as intersections of valuation rings ({prf:ref}`thm-integral-closure-valuation-rings`) and the existence of extensions ({prf:ref}`thm-extension-of-valuations`);
* extensions to a field of rational functions ({prf:ref}`thm-gauss-extension`);
* the ramification index $e$, the residue degree $f$, and the inequality $ef\leq[L:K]$ ({prf:ref}`def-ramification-index-residue-degree` and {prf:ref}`thm-ramification-residue-inequality`);
* value groups, residue fields, and valuation rings in algebraic extensions ({prf:ref}`thm-algebraic-extensions-of-valuations` and {prf:ref}`thm-valuation-rings-in-algebraic-extensions`), and the
  theorem that the extensions to a normal extension are conjugate ({prf:ref}`thm-conjugate-extensions`);
* the extensions of the $p$-adic valuations to $\mathbb{Q}(i)$ and to an algebraic closure of $\mathbb{Q}$ ({prf:ref}`ex-extensions-p-adic-gaussian`).

**Conventions.** The conventions are those of [](#sec-valuation-rings): valuations are written additively and have values in ordered abelian groups. For a valuation $v$ of a field $K$, $\Gamma_v$ is the value group, $\mathcal{O}_v$ the valuation ring, $\mathcal{M}_v$ its maximal ideal, and
$k_v=\mathcal{O}_v/\mathcal{M}_v$ the residue field. All rings are commutative with an identity element. The maximal ideal of a local ring $R$ is written $M_R$. A *local subring* of a field is a subring that is a local ring. An extension of fields $L/K$ is regarded as an inclusion $K\subseteq L$.

:::{prf:definition} Domination
:label: def-domination

Let $R$ be a subring of a ring $S$, and let $R$ and $S$ be local rings. Then $S$ *dominates* $R$ if $M_S\cap R=M_R$. This holds if and only if $M_R\subseteq M_S$, because $M_S\cap R$ is a proper ideal of $R$, and so it is contained in $M_R$.
:::

:::{prf:definition} Extensions of a valuation
:label: def-extension-of-a-valuation

Let $L/K$ be an extension of fields, and let $v$ be a valuation of $K$. A valuation $w$ of $L$ *extends* $v$ if $\Gamma_v$ is a subgroup of $\Gamma_w$, with the order induced by $\Gamma_w$, and $w(x)=v(x)$ for all $x\in K$.
:::

:::{prf:proposition} Extensions of valuations and of valuation rings
:label: prop-extensions-and-domination

Let $L/K$ be an extension of fields, let $B$ be a valuation ring of $L$, and let $v$ be a valuation of $K$ with ring $A$.

1. $B\cap K$ is a valuation ring of $K$, and $B$ dominates it.
1. We have $B\cap K=A$ if and only if $A\subseteq B$ and $B$ dominates $A$.
1. If $B\cap K=A$, then there is a valuation $w$ of $L$ that extends $v$ and has the ring $B$. If $w'$ is another one, then there is a unique isomorphism of ordered groups $\varphi\colon\Gamma_w\to\Gamma_{w'}$ with $w'(x)=\varphi(w(x))$ for all $x\in L^\times$, and $\varphi$ is the identity on $\Gamma_v$. Conversely, if a
   valuation $w$ of $L$ extends $v$, then $\mathcal{O}_w\cap K=A$.
1. If a valuation $w$ of $L$ extends $v$, then the inclusion $A\subseteq\mathcal{O}_w$ induces an injective homomorphism $k_v\to k_w$.

:::

:::{prf:proof}
(1) For $x\in K^\times$ we have $x\in B$ or $x^{-1}\in B$. So $B\cap K$ is a valuation ring of $K$. An element of $B\cap K$ is invertible in $B\cap K$ if and only if it is invertible in $B$. So $M_B\cap K$ is the maximal ideal of $B\cap K$.

(2) If $B\cap K=A$, then $B$ dominates $A$ by (1). Conversely let $B$ dominate $A$, and let $x\in B\cap K$. If $x\notin A$, then $x^{-1}\in M_A\subseteq M_B$ and $1=xx^{-1}\in M_B$, a contradiction. So $B\cap K=A$.

(3) Let $w_0$ be a valuation of $L$ with ring $B$, which exists by {prf:ref}`thm-valuation-of-a-valuation-ring`. Its restriction to $K$ is a valuation of $K$ with ring $B\cap K=A$. By {prf:ref}`thm-equivalent-valuations` there is an isomorphism of ordered groups from $\Gamma_v$ to the subgroup $w_0(K^\times)$ of
$\Gamma_{w_0}$ that takes $v(x)$ to $w_0(x)$. We replace the elements of this subgroup by the corresponding elements of $\Gamma_v$ and get a valuation $w$ as required. If $w'$ is another one, then $\varphi$ exists and is unique by {prf:ref}`thm-equivalent-valuations`, and $\varphi(v(x))=\varphi(w(x))=w'(x)=v(x)$ for
$x\in K^\times$. The last statement is clear.

(4) This holds because $\mathcal{M}_w\cap A=\mathcal{M}_v$.
:::

By (4) the residue field $k_v$ is regarded as a subfield of $k_w$.

:::{prf:lemma} A proper ideal in a simple extension
:label: lem-maximal-ideal-in-simple-extension

Let $R$ be a local subring of a field $K$ with maximal ideal $M$, and let $x\in K^\times$. Then $MR[x]\neq R[x]$ or $MR[x^{-1}]\neq R[x^{-1}]$.
:::

:::{prf:proof}
Suppose that both ideals contain $1$. Then there are relations

$$
1=a_0+a_1x+\cdots+a_mx^m\qquad\text{and}\qquad1=b_0+b_1x^{-1}+\cdots+b_nx^{-n}
$$

with $a_i,b_j\in M$, and we choose both with the least possible $m$ and $n$. Since $1\notin M$, we have $m,n\geq1$. By symmetry we may assume that $m\geq n$. The element $1-b_0$ is not in $M$, so it is invertible in $R$ by {prf:ref}`prop-local-ring-criterion`. So $1=c_1x^{-1}+\cdots+c_nx^{-n}$ with $c_j\in M$, and
$x^m=c_1x^{m-1}+\cdots+c_nx^{m-n}$. If we insert this in the first relation, we get a relation of the same kind with a degree smaller than $m$, a contradiction.
:::

:::{prf:theorem} Maximal local subrings of a field
:label: thm-maximal-local-subrings

Let $K$ be a field.

1. Every local subring of $K$ is dominated by a valuation ring of $K$.
1. A local subring $A$ of $K$ is a valuation ring of $K$ if and only if no other local subring of $K$ dominates $A$.

:::

:::{prf:proof}
(2) Let $A$ be a valuation ring of $K$ that is dominated by a local subring $S$. If there were an $x\in S\setminus A$, then $x^{-1}\in M_A\subseteq M_S$ and $1\in M_S$, a contradiction. So $S=A$. Conversely let $A$ be a local subring that is dominated by no other local subring, and let $x\in K^\times$. By
{prf:ref}`lem-maximal-ideal-in-simple-extension` there is $y\in\{x,x^{-1}\}$ such that $M_AA[y]\neq A[y]$. Let $N$ be a maximal ideal of $A[y]$ that contains $M_A$, which exists by {prf:ref}`cor-maximal-ideals-exist`. The localisation $S=A[y]_N$ is a local subring of $K$, and $M_S\cap A[y]=N$, by
{prf:ref}`thm-localisation-at-a-prime` and {prf:ref}`thm-primes-of-a-localisation`. So $M_A\subseteq M_S$, and $S$ dominates $A$. Hence $S=A$ and $y\in A$.

(1) Domination is a partial order on the set of the local subrings of $K$. Let $\mathcal{C}$ be a nonempty chain for this order. Let $U$ be the union of the rings in $\mathcal{C}$ and $N$ the union of their maximal ideals. Then $U$ is a subring of $K$, and $N$ is an ideal of $U$, because finitely many elements of $U$ are in one ring of the
chain. For $S\in\mathcal{C}$ we have $N\cap S=M_S$: if $T\in\mathcal{C}$ dominates $S$, then $M_T\cap S=M_S$, and if $S$ dominates $T$, then $M_T\subseteq M_S$. So $1\notin N$, and an element of $U\setminus N$ is in $S\setminus M_S$ for some $S\in\mathcal{C}$, and it is invertible in $S$. By
{prf:ref}`prop-local-ring-criterion` the ring $U$ is local with maximal ideal $N$, and it dominates all rings in $\mathcal{C}$. By Zorn's lemma ({prf:ref}`thm-zorn-lemma`) every local subring of $K$ is dominated by a local subring that is maximal for this order, and by (2) this is a valuation ring.
:::

:::{prf:corollary} Valuation rings with a given centre
:label: cor-valuation-rings-with-given-centre

Let $R$ be a subring of a field $K$, and let $P$ be a prime ideal of $R$. There is a valuation ring $A$ of $K$ with $R\subseteq A$ and $M_A\cap R=P$. The ideal $P$ is called the *centre* of $A$ in $R$.
:::

:::{prf:proof}
The localisation $R_P$ is a local subring of $K$, and its maximal ideal intersects $R$ in $P$, by {prf:ref}`thm-localisation-at-a-prime` and {prf:ref}`thm-primes-of-a-localisation`. By {prf:ref}`thm-maximal-local-subrings` it is dominated by a valuation ring $A$ of $K$, and
$M_A\cap R=M_A\cap R_P\cap R=P$.
:::

:::{prf:theorem} Integral closure and valuation rings
:label: thm-integral-closure-valuation-rings

Let $R$ be a subring of a field $K$, and let $C$ be the integral closure of $R$ in $K$. Then $C$ is the intersection of the valuation rings of $K$ that contain $R$. It is also the intersection of the valuation rings $A$ of $K$ with $R\subseteq A$ for which $M_A\cap R$ is a maximal ideal of $R$.
:::

:::{prf:proof}
An element of $C$ is integral over every valuation ring $A$ of $K$ that contains $R$, and it is in $A$, because $A$ is integrally closed by {prf:ref}`thm-overrings-of-a-valuation-ring`(1). Conversely let $x\in K\setminus C$. We look for a valuation ring $A\supseteq R$ of $K$ such that $x\notin A$ and $M_A\cap R$ is maximal. Let
$y=x^{-1}$ and $D=C[y]$. The element $y$ is not invertible in $D$. Otherwise $x=c_0+c_1y+\cdots+c_ny^n$ with $c_i\in C$, and multiplication by $x^n$ shows that $x$ is integral over $C$, and so $x\in C$ by {prf:ref}`cor-integral-closure-is-a-ring`(3). So there is a maximal ideal $N$ of $D$ with $y\in N$, by {prf:ref}`cor-maximal-ideals-exist`. The
homomorphism $C\to D/N$ is surjective, because $D$ is generated by $C$ and $y$. So $N\cap C$ is a maximal ideal of $C$, and $N\cap R$ is a maximal ideal of $R$ by {prf:ref}`thm-lying-over`(1). By {prf:ref}`cor-valuation-rings-with-given-centre` there is a valuation ring $A$ of $K$ with $D\subseteq A$ and $M_A\cap D=N$. Then $M_A\cap R=N\cap R$
is maximal, and $x\notin A$, since $x^{-1}=y\in M_A$.
:::

:::{prf:theorem} Existence of extensions
:label: thm-extension-of-valuations

Let $L/K$ be an extension of fields, and let $v$ be a valuation of $K$ with ring $A$.

1. There is a valuation of $L$ that extends $v$.
1. The integral closure of $A$ in $L$ is the intersection of the valuation rings $B$ of $L$ with $B\cap K=A$.

:::

:::{prf:proof}
By {prf:ref}`prop-extensions-and-domination`(2) the valuation rings $B$ of $L$ with $B\cap K=A$ are those that dominate $A$. There is one by {prf:ref}`thm-maximal-local-subrings`(1), applied to the local subring $A$ of $L$, and (1) follows from {prf:ref}`prop-extensions-and-domination`(3). Since $\mathcal{M}_v$ is the only maximal ideal of $A$, these are also the valuation rings $B\supseteq A$ of
$L$ for which $M_B\cap A$ is a maximal ideal of $A$. So (2) is a case of {prf:ref}`thm-integral-closure-valuation-rings`.
:::

:::{prf:theorem} Extensions to rational functions
:label: thm-gauss-extension

Let $v$ be a valuation of a field $K$ with ring $A$, let $\Gamma'$ be an ordered abelian group that contains $\Gamma_v$ as a subgroup with the induced order, and let $\gamma\in\Gamma'$. For a polynomial $f=\sum_{i=0}^na_iX^i\in K[X]$ let

$$
w_\gamma(f)=\min_{0\leq i\leq n}\bigl(v(a_i)+i\gamma\bigr).
$$

1. The map $w_\gamma$ extends uniquely to a valuation of $K(X)$ with values in $\Gamma'$. This valuation extends $v$, and its value group is generated by $\Gamma_v$ and $\gamma$.
1. For $\gamma=0$ the value group is $\Gamma_v$, the class $t$ of $X$ in the residue field is transcendental over $k_v$, and the residue field is $k_v(t)$. Moreover $w_0$ is the only valuation $w$ of $K(X)$ with $w(X)=0$ that extends $v$ and for which the class of $X$ is transcendental over $k_v$.
1. Let $f\in A[X]$ be nonzero, and let $f=gh$ with $g,h\in K[X]$. Then there is $c\in K^\times$ such that $cg$ and $c^{-1}h$ are in $A[X]$. If $g$ and $h$ are monic, then $g,h\in A[X]$.

:::

:::{prf:proof}
(1) By {prf:ref}`lem-valuations-and-fractions` it is enough to show that $w=w_\gamma$ satisfies the conditions of {prf:ref}`def-valuation` on $K[X]$. Only $w(fg)=w(f)+w(g)$ for nonzero $f=\sum a_iX^i$ and $g=\sum b_jX^j$ needs a proof. The coefficient of $X^n$ in $fg$ is $c_n=\sum_{i+j=n}a_ib_j$, and
$v(a_ib_j)+n\gamma=(v(a_i)+i\gamma)+(v(b_j)+j\gamma)\geq w(f)+w(g)$. So $w(fg)\geq w(f)+w(g)$. Let $i_0$ and $j_0$ be the least indices with $v(a_{i_0})+i_0\gamma=w(f)$ and $v(b_{j_0})+j_0\gamma=w(g)$, and let $n=i_0+j_0$. If $i+j=n$ and $(i,j)\neq(i_0,j_0)$, then $i<i_0$ or $j<j_0$, and $v(a_ib_j)+n\gamma>w(f)+w(g)$. So
$v(c_n)+n\gamma=w(f)+w(g)$ by {prf:ref}`prop-elementary-valuation-rules`(2), and $w(fg)=w(f)+w(g)$. The value group is clear.

(2) Let $\bar a$ be the class of $a\in A$ in $k_v$. If $a_0,\dots,a_n\in A$ are not all in $\mathcal{M}_v$, then $w_0(\sum a_iX^i)=0$, and so $\sum\bar a_it^i\neq0$. So $t$ is transcendental over $k_v$. Let $x\in K(X)$ with $w_0(x)=0$. We write $x=f/g$ with $f,g\in K[X]$ and multiply $f$ and $g$ by the same element of
$K^\times$, so that $w_0(f)=w_0(g)=0$. Then the coefficients of $f$ and $g$ are in $A$, the class of $g$ is not $0$, and the class of $x$ is in $k_v(t)$. Now let $w$ be a valuation as in the last statement, let $f=\sum a_iX^i\in K[X]$ be nonzero, and let $c$ be a coefficient of $f$ with the least value. The coefficients of $f/c$ are in $A$, and
one of them is $1$. Since the class of $X$ is transcendental, the class of $f/c$ is not $0$, and $w(f/c)=0$. So $w(f)=v(c)=w_0(f)$.

(3) By (1) we have $w_0(f)=w_0(g)+w_0(h)\geq0$. Let $c\in K^\times$ with $v(c)=-w_0(g)$. Then $w_0(cg)=0$ and $w_0(c^{-1}h)=w_0(f)\geq0$. If $g$ and $h$ are monic, then $f$ is monic, so $w_0(f)=0$, $w_0(g)\leq0$, and $w_0(h)\leq0$. So $w_0(g)=w_0(h)=0$.
:::

:::{prf:definition} Ramification index and residue degree
:label: def-ramification-index-residue-degree

Let $L/K$ be an extension of fields, and let $w$ be a valuation of $L$ that extends a valuation $v$ of $K$. The index $e(w/v)=[\Gamma_w:\Gamma_v]$ is the *ramification index*, and the degree $f(w/v)=[k_w:k_v]$ is the *residue degree*. Both are cardinal numbers, which may be infinite.
:::

:::{prf:theorem} The inequality $ef\leq n$
:label: thm-ramification-residue-inequality

Let $L/K$ be an extension of fields, and let $w$ be a valuation of $L$ that extends a valuation $v$ of $K$.

1. Let $x_1,\dots,x_r\in L^\times$ be such that $w(x_1),\dots,w(x_r)$ are in different cosets of $\Gamma_v$ in $\Gamma_w$, and let $y_1,\dots,y_s\in\mathcal{O}_w$ be such that their classes in $k_w$ are linearly independent over $k_v$. Then

   $$
   w\Bigl(\sum_{i=1}^r\sum_{j=1}^sa_{ij}x_iy_j\Bigr)=\min_{i,j}\bigl(v(a_{ij})+w(x_i)\bigr)
   $$

   for all $a_{ij}\in K$. In particular the elements $x_iy_j$ are linearly independent over $K$.
1. We have $e(w/v)f(w/v)\leq[L:K]$. In particular $e(w/v)$ and $f(w/v)$ are finite if $L/K$ is finite.
1. If $L'/L$ is an extension and $w'$ is a valuation of $L'$ that extends $w$, then $e(w'/v)=e(w'/w)e(w/v)$ and $f(w'/v)=f(w'/w)f(w/v)$.

:::

:::{prf:proof}
(1) Let $z_i=\sum_ja_{ij}y_j$. We claim that $w(z_i)=\min_jv(a_{ij})$. This is clear if all $a_{ij}$ are $0$. Otherwise let $c$ be one of the elements $a_{i1},\dots,a_{is}$ with the least value. In $z_i/c=\sum_j(a_{ij}/c)y_j$ all coefficients are in $\mathcal{O}_v$ and one of them is $1$. By assumption the class of $z_i/c$ in $k_w$ is not $0$, so
$w(z_i)=v(c)$. The elements $x_iz_i$ that are not $0$ have values in different cosets of $\Gamma_v$, so these values are different. By {prf:ref}`prop-elementary-valuation-rules`(2) the value of $\sum_ix_iz_i$ is the least of the numbers $w(x_i)+w(z_i)$. If the sum is $0$, then this minimum is $\infty$, and all $a_{ij}$ are $0$.

(2) We choose an element of $L^\times$ for every coset of $\Gamma_v$ in $\Gamma_w$, and elements of $\mathcal{O}_w$ whose classes form a basis of $k_w$ over $k_v$. By (1) the products of an element of the first kind and one of the second kind are different and linearly independent over $K$, and there are $e(w/v)f(w/v)$ of them.

(3) The first equation is the product formula for the index of subgroups, and the second one is {prf:ref}`thm-tower-law`.
:::

:::{prf:theorem} Value groups and residue fields in algebraic extensions
:label: thm-algebraic-extensions-of-valuations

Let $L/K$ be an algebraic extension of fields, and let $w$ be a valuation of $L$ that extends a valuation $v$ of $K$.

1. For every $\gamma\in\Gamma_w$ there is $n\geq1$ with $n\gamma\in\Gamma_v$.
1. The residue field $k_w$ is algebraic over $k_v$.
1. $\Delta\mapsto\Delta\cap\Gamma_v$ is a bijection, which preserves inclusions, from the set of the convex subgroups of $\Gamma_w$ to the set of the convex subgroups of $\Gamma_v$. In particular $w$ is trivial if and only if $v$ is, and $w$ has rank one if and only if $v$ has.
1. If $L$ is algebraically closed, then $k_w$ is algebraically closed, and for every $\gamma\in\Gamma_w$ and $n\geq1$ there is $\delta\in\Gamma_w$ with $n\delta=\gamma$.

:::

:::{prf:proof}
Let $x\in L^\times$. There is a relation $a_0+a_1x+\cdots+a_nx^n=0$ with $n\geq1$ and $a_i\in K$, not all $0$.

(1) By {prf:ref}`prop-elementary-valuation-rules`(3) there are $i<j$ with $a_i,a_j\neq0$ and $w(a_ix^i)=w(a_jx^j)$. So $(j-i)w(x)=v(a_i)-v(a_j)\in\Gamma_v$.

(2) Let $x\in\mathcal{O}_w$. We divide the relation by a coefficient with the least value. Then all coefficients are in $\mathcal{O}_v$ and one of them is $1$, and we get a nontrivial algebraic relation over $k_v$ for the class of $x$.

(3) If $\Delta$ is a convex subgroup of $\Gamma_w$, then $\Delta\cap\Gamma_v$ is a convex subgroup of $\Gamma_v$, and by (1) and {prf:ref}`prop-convex-chain`(3) the group $\Delta$ consists of the $\gamma\in\Gamma_w$ such that $n\gamma\in\Delta\cap\Gamma_v$ for some $n\geq1$. So the map is injective. Let $\Delta_0$ be a convex subgroup of $\Gamma_v$. The
elements $\gamma\in\Gamma_w$ with $-\delta\leq\gamma\leq\delta$ for some $\delta\in\Delta_0$ form a convex subgroup of $\Gamma_w$, whose intersection with $\Gamma_v$ is $\Delta_0$. So the map is surjective. A valuation is trivial if and only if its value group has only one convex subgroup, and it has rank one if and only if there are exactly two, by
{prf:ref}`prop-rank-one-valuations`.

(4) Let $\gamma=w(x)$. There is $y\in L$ with $y^n=x$, and then $nw(y)=\gamma$. Let $\bar f$ be a monic polynomial over $k_w$ of degree $\geq1$. It is the class of a monic polynomial $f\in\mathcal{O}_w[X]$, which has a root $x\in L$. This root is integral over $\mathcal{O}_w$, and so $x\in\mathcal{O}_w$ by
{prf:ref}`thm-overrings-of-a-valuation-ring`(1). The class of $x$ is a root of $\bar f$.
:::

:::{prf:theorem} Valuation rings in algebraic extensions
:label: thm-valuation-rings-in-algebraic-extensions

Let $L/K$ be an algebraic extension of fields, let $A$ be a valuation ring of $K$, and let $C$ be the integral closure of $A$ in $L$.

1. $B\mapsto M_B\cap C$ is a bijection from the set of the valuation rings $B$ of $L$ with $B\cap K=A$ to the set of the maximal ideals of $C$. Its inverse is $N\mapsto C_N$.
1. If $B$ and $B'$ are valuation rings of $L$ with $B\cap K=B'\cap K=A$ and $B\subseteq B'$, then $B=B'$.
1. If $L/K$ is finite, then the number of valuation rings $B$ of $L$ with $B\cap K=A$ is at most the separable degree $[L:K]_s$.
1. There is only one valuation ring $B$ of $L$ with $B\cap K=A$ if and only if $C$ is a local ring, and then $B=C$.

:::

:::{prf:proof}
(1) Let $B$ be a valuation ring of $L$ with $B\cap K=A$. By {prf:ref}`thm-extension-of-valuations`(2) we have $C\subseteq B$. Let $N=M_B\cap C$. This is a prime ideal of $C$, and $N\cap A=M_B\cap A=M_A$ by {prf:ref}`prop-extensions-and-domination`. So $N$ is maximal, by {prf:ref}`thm-lying-over`(1). The elements of $C\setminus N$ are invertible in $B$, and so
$C_N\subseteq B$. We show that $B\subseteq C_N$. Let $x\in B$ be nonzero. Since $x$ is algebraic over $K$, there is a relation $a_0+a_1x+\cdots+a_nx^n=0$ with coefficients in $K$ that are not all $0$. We divide it by a coefficient with the least value for a valuation of $K$ with ring $A$. Then all $a_i$ are in $A$, and not all of them are in $M_A$. Let $j$ be the largest index with
$a_j\notin M_A$, and let

$$
y=\sum_{i=j}^na_ix^{i-j},\qquad z=\sum_{i=0}^{j-1}a_ix^{i-j+1}.
$$

If we divide the relation by $x^{j-1}$, we get $xy+z=0$. The element $y-a_j$ is in $M_B$, because $x\in B$ and $a_i\in M_A$ for $i>j$. So $y$ is invertible in $B$. Let $V$ be any valuation ring of $L$ with $A\subseteq V$. If $x\in V$, then $y\in V$, since $y$ is a polynomial in $x$ over $A$, and $z=-xy\in V$. If $x\notin V$, then $x^{-1}\in V$, so $z\in V$, since $z$ is a polynomial
in $x^{-1}$ over $A$, and $y=-x^{-1}z\in V$. So $y$ and $z$ are in $C$, by {prf:ref}`thm-extension-of-valuations`(2). Since $y$ is invertible in $B$, it is not in $N$, and $x=-z/y\in C_N$. So $B=C_N$.

Conversely let $N$ be a maximal ideal of $C$. Then $N\cap A$ is a maximal ideal of $A$ by {prf:ref}`thm-lying-over`(1), and so $N\cap A=M_A$. By {prf:ref}`cor-valuation-rings-with-given-centre` there is a valuation ring $B$ of $L$ with $C\subseteq B$ and $M_B\cap C=N$. It dominates $A$, so $B\cap K=A$ by {prf:ref}`prop-extensions-and-domination`(2). By what we have proved,
$B=C_N$. So both maps are inverse to each other.

(2) By {prf:ref}`thm-overrings-of-a-valuation-ring`(2) we have $M_{B'}\subseteq M_B$, and so $M_{B'}\cap C\subseteq M_B\cap C$. Both are maximal ideals of $C$. So they are equal, and $B=B'$ by (1).

(3) Let $B_1,\dots,B_m$ be different valuation rings of $L$ with $B_i\cap K=A$, and let $N_i=M_{B_i}\cap C$. By (1) these are different maximal ideals of $C$, so they are pairwise coprime. By {prf:ref}`thm-chinese-remainder` there are $c_1,\dots,c_m\in C$ such that $c_i-1\in N_i$ and $c_i\in N_j$ for $j\neq i$. These conditions also hold for the powers $c_i^q$ with $q\geq1$. Let $L_s$ be the field of the
elements of $L$ that are separable over $K$. The extension $L/L_s$ is purely inseparable, by {prf:ref}`thm-separable-closure`. So by {prf:ref}`thm-purely-inseparable` there is $q\geq1$ such that $c_i^q\in L_s$ for all $i$. The elements $c_1^q,\dots,c_m^q$ are linearly independent over $K$. Otherwise there is a relation $\sum_ia_ic_i^q=0$ with $a_i\in K$ and, after a
division, $a_i\in A$ for all $i$ and $a_j=1$ for some $j$. But this sum is in $1+N_j$, a contradiction. So $m\leq[L_s:K]=[L:K]_s$ by {prf:ref}`thm-separable-closure`(3).

(4) The first statement follows from (1). If $C$ is local with maximal ideal $N$, then $B=C_N=C$, because the elements of $C\setminus N$ are invertible in $C$.
:::

:::{prf:theorem} Conjugate extensions
:label: thm-conjugate-extensions

Let $L/K$ be a normal extension of fields, and let $A$ be a valuation ring of $K$.

1. If $B$ and $B'$ are valuation rings of $L$ with $B\cap K=B'\cap K=A$, then there is $\sigma\in\operatorname{Aut}_K(L)$ with $\sigma(B)=B'$.
1. Let $v$ be a valuation of $K$ with ring $A$, and let $w$ and $w'$ be valuations of $L$ that extend $v$. Then there are $\sigma\in\operatorname{Aut}_K(L)$ and an isomorphism of ordered groups $\varphi\colon\Gamma_w\to\Gamma_{w'}$ that is the identity on $\Gamma_v$ such that $w'(\sigma(x))=\varphi(w(x))$ for all $x\in L^\times$. In particular $e(w/v)=e(w'/v)$ and
   $f(w/v)=f(w'/v)$.
1. If $L/K$ is purely inseparable, then there is exactly one valuation ring $B$ of $L$ with $B\cap K=A$.

:::

:::{prf:proof}
(1) First let $L/K$ be finite. Then $G=\operatorname{Aut}_K(L)$ is a finite group. Let $C$ be the integral closure of $A$ in $L$, and let $N=M_B\cap C$ and $N'=M_{B'}\cap C$. These are maximal ideals of $C$, and $B=C_N$ and $B'=C_{N'}$, by {prf:ref}`thm-valuation-rings-in-algebraic-extensions`(1). For $\sigma\in G$ we have $\sigma(C)=C$ and $\sigma(B)=C_{\sigma(N)}$. Suppose that
$\sigma(N)\neq N'$ for all $\sigma\in G$. By {prf:ref}`thm-chinese-remainder` there is $a\in N'$ with $a-1\in\sigma(N)$ for all $\sigma\in G$. So $\sigma^{-1}(a)\notin N$ for all $\sigma\in G$, and since $N$ is prime, $b=\prod_{\sigma\in G}\sigma(a)$ is not in $N$. We have $b\in N'$, because $a$ is one of the factors, and $\sigma(b)=b$ for all $\sigma\in G$. By {prf:ref}`cor-conjugate-elements` the element $b$ is the
only root of its minimal polynomial over $K$. The same is true for all elements of the fixed field $L^G$, so an element of $L^G$ that is separable over $K$ is in $K$, and $L^G/K$ is purely inseparable. By {prf:ref}`thm-purely-inseparable` there is $q\geq1$ with $b^q\in K$. Since $A$ is integrally closed, $b^q\in C\cap K=A$, and so
$b^q\in N'\cap A=M_A=N\cap A$. As $N$ is prime, $b\in N$, a contradiction.

Now let $L/K$ be any normal extension. We consider the pairs $(E,\sigma)$ of an intermediate field $E$ such that $E/K$ is normal and $\sigma\in\operatorname{Aut}_K(E)$ with $\sigma(B\cap E)=B'\cap E$. Let $(E,\sigma)\leq(E',\sigma')$ if $E\subseteq E'$ and $\sigma'$ extends $\sigma$. The pair $(K,\mathrm{id})$ is one of them. For a nonempty chain of pairs, the union of the fields is normal over $K$, by
{prf:ref}`prop-normal-towers`(4), and with the common extension of the automorphisms it is an upper bound. By Zorn's lemma ({prf:ref}`thm-zorn-lemma`) there is a maximal pair $(E,\sigma)$. Suppose that $E\neq L$, let $x\in L\setminus E$, and let $F$ be the field generated by $E$ and the roots in $L$ of the minimal polynomial of $x$ over $K$. These roots generate a normal extension of $K$, by {prf:ref}`thm-normal-extensions`(1), so $F/K$ is
normal by {prf:ref}`prop-normal-towers`(4). The extension $F/E$ is finite by {prf:ref}`thm-finite-extensions`, and normal by {prf:ref}`prop-normal-towers`(1). By {prf:ref}`prop-normal-towers`(2) $\sigma$ extends to some $\tau\in\operatorname{Aut}_K(F)$. The valuation rings $\tau(B\cap F)$ and $B'\cap F$ of $F$ have the same intersection $\sigma(B\cap E)=B'\cap E$ with $E$. By the
finite case there is $\rho\in\operatorname{Aut}_E(F)$ with $\rho(\tau(B\cap F))=B'\cap F$. So $(F,\rho\tau)$ is a larger pair, a contradiction. Hence $E=L$ and $\sigma(B)=B'$.

(2) By (1) there is $\sigma\in\operatorname{Aut}_K(L)$ with $\sigma(\mathcal{O}_w)=\mathcal{O}_{w'}$. The map $w'\circ\sigma$ is a valuation of $L$ that extends $v$ and has the ring $\mathcal{O}_w$, so $\varphi$ exists by {prf:ref}`prop-extensions-and-domination`(3). Moreover $\sigma$ induces an isomorphism $k_w\to k_{w'}$ that is the identity on $k_v$.

(3) There is such a ring $B$, by {prf:ref}`thm-extension-of-valuations`(1). Let $\sigma\in\operatorname{Aut}_K(L)$. If $K$ has characteristic $0$, then $L=K$. If it has characteristic $p$, then for $x\in L$ there is $n\geq0$ with $x^{p^n}\in K$, by {prf:ref}`thm-purely-inseparable`, and $(\sigma(x)-x)^{p^n}=\sigma(x^{p^n})-x^{p^n}=0$. So
$\sigma$ is the identity, and $B$ is unique by (1).
:::

:::{prf:example} Extensions of the $p$-adic valuations
:label: ex-extensions-p-adic-gaussian

Let $p$ be a prime number and $L=\mathbb{Q}(i)$ with $i^2=-1$. By {prf:ref}`ex-integral-extensions` the integral closure of $\mathbb{Z}$ in $L$ is $\mathbb{Z}[i]$. So the integral closure of $\mathbb{Z}_{(p)}$ in $L$ is $C=\mathbb{Z}_{(p)}[i]$, by {prf:ref}`prop-integral-quotients-fractions`(2). Every maximal ideal of $C$ contains $p$, by {prf:ref}`thm-lying-over`(1). So the
extensions of $v_p$ to $L$ correspond to the maximal ideals of $C/pC$, which is isomorphic to $\mathbb{F}_p[X]/(X^2+1)$, and the residue fields of the extensions are the quotients by these ideals. For each extension $w$ we have $e(w/v_p)f(w/v_p)\leq2$.

1. If $p=2$, then $X^2+1=(X+1)^2$ over $\mathbb{F}_2$, and there is one extension $w$. The equation $(1+i)^2=2i$ gives $2w(1+i)=1$. So $e(w/v_2)=2$ and $f(w/v_2)=1$.
1. If $p\equiv3$ modulo $4$, then $-1$ is not a square modulo $p$, by {prf:ref}`prop-legendre-symbol-properties`(4), and $X^2+1$ is irreducible over $\mathbb{F}_p$. So there is one extension $w$. Its residue field has $p^2$ elements, $f(w/v_p)=2$, and $e(w/v_p)=1$.
1. If $p\equiv1$ modulo $4$, then $X^2+1=(X-a)(X+a)$ over $\mathbb{F}_p$ with $a\neq-a$. So there are two extensions. Both have the residue field $\mathbb{F}_p$, and complex conjugation exchanges them. Let $N$ and $N'$ be the two maximal ideals of $C$. By {prf:ref}`thm-chinese-remainder` $NN'=N\cap N'=pC$. Let $w$ be the extension with the ring $C_N$. Since $N'\not\subseteq N$, the maximal ideal
   of $C_N$ is $NC_N=NN'C_N=pC_N$, and so $1=v_p(p)$ is the least positive element of $\Gamma_w$. But $2\Gamma_w\subseteq\mathbb{Z}$, because the index of $\mathbb{Z}$ in $\Gamma_w$ is at most $2$. So $\Gamma_w=\mathbb{Z}$ and $e(w/v_p)=1$. For instance, for $p=5$ the two extensions take the pair $(2+i,2-i)$ to $(1,0)$ and to $(0,1)$.


Let $\overline{\mathbb{Q}}$ be an algebraic closure of $\mathbb{Q}$, and let $w$ be a valuation of $\overline{\mathbb{Q}}$ that extends $v_p$. By {prf:ref}`thm-algebraic-extensions-of-valuations` the group $\Gamma_w$ is divisible, and every element of it has a multiple in $\mathbb{Z}$. So $\Gamma_w$ is isomorphic to $\mathbb{Q}$, and the residue field of $w$ is an algebraic closure of $\mathbb{F}_p$. The ring
$\mathcal{O}_w$ is not Noetherian, although $w$ has rank one, by {prf:ref}`thm-noetherian-valuation-rings`. By {prf:ref}`thm-conjugate-extensions` the extensions of $v_p$ to $\overline{\mathbb{Q}}$ are conjugate.
:::

% history

Krull proved in 1932 that a proper subring of a field is an intersection of valuation rings if and
only if it is integrally closed (Satz 7, p. 169 of {cite}`Krull1932`), and Jacobson names the
first statement of {prf:ref}`thm-integral-closure-valuation-rings` after him (Theorem 10.8, pp.
634–635 of {cite}`Jacobson1989`). Engler and Prestel attribute the theorem on valuation rings with
a given centre, {prf:ref}`cor-valuation-rings-with-given-centre`, to Chevalley (Theorem 3.1.1 of
{cite}`EnglerPrestel2005`). In the book of Atiyah and Macdonald the existence of extensions is
derived by means of homomorphisms into an algebraically closed field (Theorem 5.21, p. 66 of
{cite}`AtiyahMacdonald1969`), and {prf:ref}`thm-maximal-local-subrings` is an exercise (Exercise
5.27 of {cite}`AtiyahMacdonald1969`).

The text follows the books of Matsumura (Section 10 of {cite}`Matsumura1986`) and of Engler and
Prestel (Sections 2.2, 3.1, and 3.2 of {cite}`EnglerPrestel2005`). Engler and Prestel prove the
statements on the valuation rings of an algebraic extension in another order: they first prove an
approximation theorem for finitely many valuation rings of a field none of which contains another
(Lemma 3.2.6 and Theorem 3.2.7, pp. 63–64 of {cite}`EnglerPrestel2005`). Then they show, by
passing to a residue field, that two of the rings in question are not comparable, and apply the
approximation theorem to them. The bound on their number and the relation with the maximal ideals
of the integral closure follow. Here this relation is proved first, by a direct computation, and
the other statements are deduced from it.

For finitely many extensions $w_1,\dots,w_r$ of a valuation $v$ to a finite extension $L/K$ there
is a stronger form of the inequality $ef\leq[L:K]$, in which the left side is the sum of the
products $e(w_i/v)f(w_i/v)$ (Section 3.3, pp. 71–72 of {cite}`EnglerPrestel2005`); it is not
treated here.

% formalisation-note

In Mathlib domination is the order on the local subrings of a ring, in
`Mathlib/RingTheory/LocalRing/LocalSubring.lean` by Andrew Yang, Yaël Dillies, and Javier
López-Contreras. The maximal local subrings and the integral closure are treated in
`Mathlib/RingTheory/Valuation/LocalSubring.lean` by the same authors with Daniel Funck and Junyan Xu, and
the extensions of a valuation in `Mathlib/RingTheory/Valuation/Extension.lean` by Jiedong Jiang, Bichang
Lei, María Inés de Frutos-Fernández, and Filippo A. E. Nuccio, where the value group of the smaller field is
embedded in the other one and need not be a subgroup of it. The Gauss norm of polynomials, for absolute values, is in
`Mathlib/RingTheory/Polynomial/GaussNorm.lean` by Fabrizio Barroero.

Many of the other results were not found in Mathlib, but they are in Tau Ceti, at least in part, in files by the Tau
Ceti contributors. The existence of extensions is in `TauCeti/RingTheory/Valuation/ValuationSubring.lean`,
the ramification index in `TauCeti/RingTheory/Valuation/Ramification/Idx.lean`, the valuation rings in
algebraic extensions in `TauCeti/RingTheory/Valuation/Integral/Prufer.lean` and
`TauCeti/RingTheory/Valuation/AlgebraicExtension.lean`, and the conjugate extensions in
`TauCeti/RingTheory/Valuation/Galois.lean` and `TauCeti/RingTheory/Valuation/InfiniteGalois.lean`.
The valuation in {prf:ref}`thm-gauss-extension` is defined on the polynomials, for valuations of any rank, in
`TauCeti/RingTheory/Polynomial/Gauss/Valuation/Basic.lean` and
`TauCeti/RingTheory/Polynomial/Gauss/Valuation/Additive.lean`. The inequality $ef\leq n$ for valuations of
any rank, the residue field in {prf:ref}`thm-gauss-extension`(2), and the bijection in
{prf:ref}`thm-algebraic-extensions-of-valuations`(3) were found in neither library.
