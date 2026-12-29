(sec-localisation-of-modules)=
# Localisation of modules

The localisation of a module $M$ over a commutative ring $A$ with respect to a multiplicative set $S$ is the module $S^{-1}M$ of the
fractions $x/s$ with $x\in M$ and $s\in S$, over the ring $S^{-1}A$. For example, the localisation of the abelian group
$\mathbb{Z}\oplus\mathbb{Z}/6$ at the prime ideal $(2)$ is $\mathbb{Z}_{(2)}\oplus\mathbb{Z}/2$: the elements whose order is $3$ become zero.
Localisation preserves exact sequences, and many statements on modules are true if they are true for the localisations at all maximal ideals.

This page contains the module of fractions ({prf:ref}`def-module-of-fractions`) with its universal property
({prf:ref}`prop-module-of-fractions-universal-property`); the exactness of localisation
({prf:ref}`thm-exactness-of-module-localisation`); its description as a tensor product ({prf:ref}`thm-module-localisation-tensor-product`);
submodules and quotients ({prf:ref}`prop-submodules-of-modules-of-fractions`); finitely presented modules
({prf:ref}`lem-kernels-and-finite-presentation`) and modules of linear maps ({prf:ref}`prop-hom-and-module-localisation`); properties that
can be tested at the maximal ideals ({prf:ref}`thm-local-properties-of-modules` and {prf:ref}`prop-flatness-is-local`) or on a cover by
principal open sets ({prf:ref}`prop-modules-on-a-cover`); and the support of a module ({prf:ref}`def-support-of-a-module`), in exact
sequences ({prf:ref}`prop-support-and-exact-sequences`) and for finitely generated modules
({prf:ref}`prop-support-of-finitely-generated-modules`), with isomorphisms that extend from a prime ideal to a neighbourhood
({prf:ref}`prop-isomorphisms-near-a-prime`) and examples ({prf:ref}`ex-supports-of-modules`).

**Conventions.** On this page $A$ is a commutative ring and $S$ is a multiplicative set in $A$
({prf:ref}`def-multiplicative-set`), with the ring of fractions $S^{-1}A$ ({prf:ref}`def-localisation`). Modules are $A$-modules and
maps between them are linear, if nothing else is said, and $\otimes$ is the tensor product over $A$. We say that $s\in A$ *acts bijectively*
on a module $N$ if $x\mapsto sx$ is a bijection of $N$. The *annihilator* of $x\in M$ is the ideal $\operatorname{Ann}(x)$ of the $a\in A$
with $ax=0$, and $\operatorname{Ann}(M)$ is the intersection of the ideals $\operatorname{Ann}(x)$ for $x\in M$.

(sec-modules-of-fractions)=
## Modules of fractions

:::{prf:definition} Module of fractions
:label: def-module-of-fractions

Let $M$ be a module. For $(x,s)$ and $(y,t)$ in $M\times S$ write $(x,s)\sim(y,t)$ if there is $u\in S$ with $u(tx-sy)=0$. This is an equivalence
relation. The class of $(x,s)$ is the *fraction* $x/s$, and the set of the fractions is the *module of fractions*, or
*localisation*, $S^{-1}M$ of $M$ with respect to $S$. It is an $S^{-1}A$-module with the operations
$$
\frac xs+\frac yt=\frac{tx+sy}{st},\qquad\frac as\cdot\frac xt=\frac{ax}{st}.
$$
The *canonical map* $M\to S^{-1}M$ takes $x$ to $x/1$. If $\mathfrak{p}$ is a prime ideal of $A$, the $A_{\mathfrak{p}}$-module
$M_{\mathfrak{p}}=(A\setminus\mathfrak{p})^{-1}M$ is the *localisation of $M$ at* $\mathfrak{p}$. For $f\in A$ the $A_f$-module $M_f$ is the
localisation with respect to $\{1,f,f^2,\dots\}$.
:::

For $M=A$ this is the ring of fractions, as a module over itself. If $A$ is an integral domain and $S$ is the set of its nonzero elements, then
$S^{-1}M$ is a vector space over the field of fractions $S^{-1}A$. Its dimension is the rank of $M$
({prf:ref}`thm-rank-and-localisation`).

:::{prf:proposition} Universal property
:label: prop-module-of-fractions-universal-property

Let $M$ be a module.

1. The relation in {prf:ref}`def-module-of-fractions` is an equivalence relation, the operations are well defined, and they make
   $S^{-1}M$ an $S^{-1}A$-module. The canonical map is $A$-linear. We have $x/s=0$ if and only if $ux=0$ for some $u\in S$. If $M$ is finitely
   generated, then $S^{-1}M=0$ if and only if $sM=0$ for some $s\in S$.
1. Let $N$ be a module on which all elements of $S$ act bijectively. Then there is exactly one structure of an $S^{-1}A$-module on the
   abelian group $N$ with $(a/1)y=ay$ for all $a\in A$ and $y\in N$. Every $S^{-1}A$-module arises in this way, and the $A$-linear maps between
   such modules are the $S^{-1}A$-linear maps. For every linear map $f\colon M\to N$ there is exactly one linear map $\overline f\colon S^{-1}M\to N$
   with $\overline f(x/1)=f(x)$ for all $x\in M$.
1. For every linear map $f\colon M\to N$ there is exactly one $S^{-1}A$-linear map $S^{-1}f\colon S^{-1}M\to S^{-1}N$ with
   $(S^{-1}f)(x/1)=f(x)/1$. It takes $x/s$ to $f(x)/s$. We have $S^{-1}(\mathrm{id})=\mathrm{id}$, $S^{-1}(g\circ f)=S^{-1}g\circ S^{-1}f$, and
   $S^{-1}(f+f')=S^{-1}f+S^{-1}f'$.
:::

:::{prf:proof}
(1) The relation is reflexive and symmetric. If $u(tx-sy)=0$ and $v(ry-tz)=0$ with $u,v\in S$, then
$$
uvt(rx-sz)=vr\cdot u(tx-sy)+us\cdot v(ry-tz)=0,
$$
and $uvt\in S$. So the relation is transitive. Let $u(s'x-sx')=0$, that is, $x/s=x'/s'$. Then
$u\bigl(s't(tx+sy)-st(tx'+s'y)\bigr)=t^2u(s'x-sx')=0$, so the sum of $x/s$ and $y/t$ depends only on the two fractions. For the products let
also $v(r'a-ra')=0$ with $v\in S$, that is, $a/r=a'/r'$. Then
$uv(r's'ax-rsa'x')=vr'a\cdot u(s'x-sx')+us\cdot v(r'a-ra')x'=0$. Finitely many fractions can be written with a common denominator, since
$x/s=(tx)/(ts)$, and for such fractions the axioms of a module are clear. The canonical map is linear. We have $x/s=0/1$ if and only if $ux=0$
for some $u\in S$. If $sM=0$ with $s\in S$, then $S^{-1}M=0$. Conversely, let $M$ be generated by $x_1,\dots,x_n$, and let $S^{-1}M=0$. Then
$s_ix_i=0$ with $s_i\in S$, and $s=s_1\cdots s_n$ has the property $sM=0$.

(2) For $a\in A$ let $a_N$ be the map $y\mapsto ay$ of $N$. These maps commute with each other, and so they commute with the inverses
$s_N^{-1}$ for $s\in S$. In an $S^{-1}A$-module of the required kind $1/s$ acts as $s_N^{-1}$, so $a/s$ acts as $a_Ns_N^{-1}$. Conversely, this
is well defined: if $u(ta-sb)=0$ with $u\in S$, then $t_Na_N=s_Nb_N$, since $u_N$ is bijective, and $a_Ns_N^{-1}=b_Nt_N^{-1}$. It is an action of
$S^{-1}A$, because
$$
a_Ns_N^{-1}+b_Nt_N^{-1}=(ta+sb)_N(st)_N^{-1}\qquad\text{and}\qquad a_Ns_N^{-1}b_Nt_N^{-1}=(ab)_N(st)_N^{-1}.
$$
On an $S^{-1}A$-module $s\in S$ acts bijectively, with the inverse $1/s$. An $A$-linear map between two such modules commutes with $s$, and so also
with the inverse of its action. So it is $S^{-1}A$-linear. Let $f\colon M\to N$ be linear. If $u(tx-sy)=0$, then $tf(x)=sf(y)$, because $u$ acts
bijectively on $N$. So $s_N^{-1}f(x)=t_N^{-1}f(y)$, and $\overline f(x/s)=s_N^{-1}f(x)$ is well defined. This map is linear, and it is the only
one, because $s\overline f(x/s)=\overline f(x/1)=f(x)$.

(3) We apply (2) to the composite $M\to N\to S^{-1}N$ of $f$ and the canonical map. The rules follow from the formula
$(S^{-1}f)(x/s)=f(x)/s$.
:::

We write $f_{\mathfrak{p}}\colon M_{\mathfrak{p}}\to N_{\mathfrak{p}}$ and $f_g\colon M_g\to N_g$ for the maps of item (3) if $S$ is
$A\setminus\mathfrak{p}$ or $\{1,g,g^2,\dots\}$.

:::{prf:theorem} Exactness of localisation
:label: thm-exactness-of-module-localisation

If the sequence $M'\xrightarrow{f}M\xrightarrow{g}M''$ of modules is exact, then so is the sequence
$$
S^{-1}M'\xrightarrow{S^{-1}f}S^{-1}M\xrightarrow{S^{-1}g}S^{-1}M''.
$$
In particular, if $f$ is injective, surjective, or bijective, then so is $S^{-1}f$, and the kernel and the cokernel of $S^{-1}f$ are the localisations
of the kernel and of the cokernel of $f$.
:::

:::{prf:proof}
We have $S^{-1}g\circ S^{-1}f=S^{-1}(g\circ f)=0$. Let $x/s$ be in the kernel of $S^{-1}g$. Then $g(x)/s=0$, so $ug(x)=0$ for some $u\in S$. So
$ux$ is in the kernel of $g$, and $ux=f(y)$ for some $y\in M'$. Then $x/s=ux/(us)=(S^{-1}f)(y/(us))$. The other statements follow if we apply this to
the exact sequences $0\to\ker f\to M\to N$ and $M\to N\to\operatorname{coker}f\to0$ of a map $f\colon M\to N$.
:::

:::{prf:theorem} Localisation as a tensor product
:label: thm-module-localisation-tensor-product

Let $M$ and $N$ be modules.

1. There is an isomorphism of $S^{-1}A$-modules
   $$
   S^{-1}A\otimes M\to S^{-1}M,\qquad\frac as\otimes x\mapsto\frac{ax}s.
   $$
   It is natural in $M$: it takes $\mathrm{id}\otimes f$ to $S^{-1}f$.
1. There are isomorphisms $S^{-1}M\otimes_{S^{-1}A}S^{-1}N\cong S^{-1}(M\otimes N)$ with $(x/s)\otimes(y/t)\mapsto(x\otimes y)/(st)$, and
   $S^{-1}\bigl(\bigoplus_{i\in I}M_i\bigr)\cong\bigoplus_{i\in I}S^{-1}M_i$ for every family $(M_i)_{i\in I}$ of modules.
1. Let $T$ be a multiplicative set with $S\subseteq T$, and let $T'$ be its image in $S^{-1}A$. The canonical maps induce an isomorphism
   $T^{-1}M\to T'^{-1}(S^{-1}M)$. In particular $M_{\mathfrak{p}}\cong(S^{-1}M)_{S^{-1}\mathfrak{p}}$ for every prime ideal $\mathfrak{p}$ that is
   disjoint from $S$, and $M_{fg}\cong(M_f)_{g/1}$ for $f,g\in A$.
:::

:::{prf:proof}
(1) If $a/s=b/t$, then $(a/s)(x/1)=(b/t)(x/1)$, so $(a/s,x)\mapsto ax/s$ is well defined, and it is bilinear. So the linear map exists. It is
$S^{-1}A$-linear. In the other direction, the elements of $S$ act bijectively on $S^{-1}A\otimes M$. So the map $x\mapsto1\otimes x$ of $M$ extends to
$S^{-1}M$ by {prf:ref}`prop-module-of-fractions-universal-property`(2), and the extension takes $x/s$ to $\frac1s\otimes x$. The two maps are
inverse to each other, because $\frac1s\otimes ax=\frac as\otimes x$. The naturality is clear on the elements $\frac as\otimes x$.

(2) By (1) the first isomorphism is the one of {prf:ref}`prop-extension-of-scalars`(3), and the second is that of
{prf:ref}`prop-tensor-product-direct-sums`.

(3) The elements of $T$ act bijectively on $T'^{-1}(S^{-1}M)$. So the composite $M\to S^{-1}M\to T'^{-1}(S^{-1}M)$ extends to a map
$\varphi\colon T^{-1}M\to T'^{-1}(S^{-1}M)$. The elements of $S$ act bijectively on $T^{-1}M$, so the canonical map $M\to T^{-1}M$ extends to a
map $S^{-1}M\to T^{-1}M$, and then, since the elements of $T'$ act bijectively on $T^{-1}M$, to a map $\psi\colon T'^{-1}(S^{-1}M)\to T^{-1}M$.
The composites $\psi\circ\varphi$ and $\varphi\circ\psi$ fix the images of the elements of $M$. By the uniqueness in
{prf:ref}`prop-module-of-fractions-universal-property`(2) they are the identity maps. If $\mathfrak{p}$ is disjoint from $S$, let
$T=A\setminus\mathfrak{p}$. The fractions $t/s$ that are not in $S^{-1}\mathfrak{p}$ are those with $t\in T$
({prf:ref}`thm-primes-of-a-localisation`). Such a fraction acts bijectively on an $S^{-1}A$-module if and only if $t/1$ does. So the
localisations of $S^{-1}M$ with respect to $T'$ and at $S^{-1}\mathfrak{p}$ have the same universal property, and they agree. For the last
statement let $S=\{1,f,f^2,\dots\}$ and let $T$ be the set of the products $f^ig^j$. An element of $T$ acts bijectively if $fg$ does, and $fg$
acts bijectively if and only if $f$ and $g$ do. So $T^{-1}M\cong M_{fg}$ and $T'^{-1}(M_f)\cong(M_f)_{g/1}$ for the same reason.
:::

With item (1), {prf:ref}`thm-exactness-of-module-localisation` says that $S^{-1}A$ is a flat $A$-module. This is
{prf:ref}`prop-localisation-flat`.

:::{prf:proposition} Submodules and quotients
:label: prop-submodules-of-modules-of-fractions

Let $M$ be a module with the canonical map $\varphi\colon M\to S^{-1}M$. For a submodule $L$ of $M$ we identify $S^{-1}L$ with the submodule
of $S^{-1}M$ of the fractions $x/s$ with $x\in L$ and $s\in S$.

1. If $L$ and $L'$ are submodules of $M$ and $(L_i)_{i\in I}$ is a family of submodules, then
   $$
   S^{-1}(L\cap L')=S^{-1}L\cap S^{-1}L',\qquad S^{-1}\Bigl(\sum_{i\in I}L_i\Bigr)=\sum_{i\in I}S^{-1}L_i,
   $$
   and $S^{-1}(M/L)\cong S^{-1}M/S^{-1}L$.
   If $I$ is an ideal of $A$, then $S^{-1}(IM)=(S^{-1}I)(S^{-1}M)$.
1. Every $S^{-1}A$-submodule $P$ of $S^{-1}M$ is of this form: $P=S^{-1}(\varphi^{-1}(P))$. For a submodule $L$ of $M$ the submodule
   $\varphi^{-1}(S^{-1}L)$ consists of the $x\in M$ such that $sx\in L$ for some $s\in S$.
1. If $M$ is finitely generated, Noetherian, or Artinian as an $A$-module, then so is $S^{-1}M$ as an $S^{-1}A$-module.
1. If $M$ is finitely generated, then $\operatorname{Ann}(S^{-1}M)=S^{-1}\operatorname{Ann}(M)$.
:::

:::{prf:proof}
The map $S^{-1}L\to S^{-1}M$ is injective by {prf:ref}`thm-exactness-of-module-localisation`, so the identification is possible.

(1) Let $x/s=y/t$ with $x\in L$ and $y\in L'$. Then $u(tx-sy)=0$ for some $u\in S$, so $z=utx=usy$ is in $L\cap L'$, and $x/s=z/(uts)$. The other
inclusion for the intersection is clear. A sum of finitely many fractions with numerators in the $L_i$ has a common denominator, and this
gives the statement on sums. The statement on quotients follows from the exact sequence $0\to L\to M\to M/L\to0$. The fractions $ax/s$ with
$a\in I$ and $x\in M$ generate both sides of the last equality.

(2) If $x/s\in P$, then $x/1=s(x/s)\in P$, so $x\in\varphi^{-1}(P)$. Conversely, if $\varphi(x)\in P$, then $x/s=\frac1s\varphi(x)\in P$. Let
$\varphi(x)\in S^{-1}L$, that is, $x/1=y/s$ with $y\in L$. Then $u(sx-y)=0$ for some $u\in S$, and $usx=uy\in L$. Conversely, if $sx\in L$ with
$s\in S$, then $x/1=sx/s\in S^{-1}L$.

(3) If $x_1,\dots,x_n$ generate $M$, then the fractions $x_i/1$ generate $S^{-1}M$. By (2) the map $P\mapsto\varphi^{-1}(P)$ is injective, and it
preserves inclusions. So it takes strictly increasing and strictly decreasing sequences of submodules of $S^{-1}M$ to such sequences in $M$.

(4) If $a\in\operatorname{Ann}(M)$, then $a/s$ annihilates $S^{-1}M$. Conversely, let $a/s$ annihilate $S^{-1}M$, and let $x_1,\dots,x_n$
generate $M$. Then $ax_i/1=0$, so $u_iax_i=0$ for some $u_i\in S$. With $u=u_1\cdots u_n$ we have $ua\in\operatorname{Ann}(M)$ and $a/s=ua/(us)$.
:::

Localisation does not commute with infinite intersections. For $A=\mathbb{Z}$ and the set $S$ of the nonzero integers, the intersection of the
ideals $n\mathbb{Z}$ with $n\geq1$ is $0$, and all the localisations $S^{-1}(n\mathbb{Z})$ are $\mathbb{Q}$.

(sec-localisation-of-linear-maps)=
## Modules of linear maps

A module is finitely presented ({prf:ref}`def-finitely-presented-module`) if and only if it is isomorphic to $A^n/K$ with $n\geq0$ and a
finitely generated submodule $K$. Over a Noetherian ring the finitely presented modules are the finitely generated ones.

:::{prf:lemma} Finite presentation in exact sequences
:label: lem-kernels-and-finite-presentation

Let $0\to K\to M\xrightarrow{g}N\to0$ be an exact sequence of modules.

1. If $M$ is finitely generated and $N$ is finitely presented, then $K$ is finitely generated.
1. If $M$ is finitely presented and $K$ is finitely generated, then $N$ is finitely presented.
1. If $K$ and $N$ are finitely presented, then so is $M$.
:::

:::{prf:proof}
We regard $K$ as a submodule of $M$.

(1) Let $p\colon A^n\to N$ be surjective with a finitely generated kernel $E$. Since $g$ is surjective, we can choose preimages of the images of
the standard basis, and so there is a linear map $h\colon A^n\to M$ with $g\circ h=p$. Consider the map $K\to M/h(A^n)$. It is surjective: for
$x\in M$ there is $v\in A^n$ with $p(v)=g(x)$, and $x-h(v)\in K$. If $h(v)\in K$, then $p(v)=0$. So the kernel of the map is $h(E)$. So $K/h(E)$
is isomorphic to a quotient of $M$, and it is finitely generated. As $h(E)$ is finitely generated, so is $K$.

(2) Let $q\colon A^n\to M$ be surjective with a finitely generated kernel. Then $N\cong A^n/q^{-1}(K)$. The module $q^{-1}(K)$ is finitely generated,
because its submodule $\ker q$ and the quotient $q^{-1}(K)/\ker q\cong K$ are.

(3) Let $q\colon A^k\to K$ and $p\colon A^n\to N$ be surjective with finitely generated kernels, and let $h\colon A^n\to M$ be as in (1). The map
$A^k\oplus A^n\to M$, $(v,w)\mapsto q(v)+h(w)$, is surjective, since for $x\in M$ there is $w$ with $x-h(w)\in K$. Let $E$ be its kernel. If
$(v,w)\in E$, then $p(w)=g(q(v)+h(w))=0$. So there is a map $E\to\ker p$, $(v,w)\mapsto w$. It is surjective, because $h(w)\in K$ for
$w\in\ker p$, and its kernel is isomorphic to $\ker q$. So $E$ is finitely generated.
:::

:::{prf:proposition} Modules of linear maps
:label: prop-hom-and-module-localisation

Let $M$ and $N$ be modules, and let $\operatorname{Hom}_A(M,N)$ be the module of the linear maps from $M$ to $N$. There is an $S^{-1}A$-linear map
$$
\theta\colon S^{-1}\operatorname{Hom}_A(M,N)\to\operatorname{Hom}_{S^{-1}A}(S^{-1}M,S^{-1}N),\qquad\frac fs\mapsto\frac1s\,S^{-1}f.
$$
If $M$ is finitely generated, then $\theta$ is injective. If $M$ is finitely presented, then $\theta$ is bijective.
:::

:::{prf:proof}
The map $f\mapsto S^{-1}f$ is $A$-linear, and its values are in an $S^{-1}A$-module. So $\theta$ exists by
{prf:ref}`prop-module-of-fractions-universal-property`(2). Let $x_1,\dots,x_n$ generate $M$. If $\theta(f/s)=0$, then $f(x_i)/1=0$ for all
$i$. So there are $u_i\in S$ with $u_if(x_i)=0$, and $u=u_1\cdots u_n$ satisfies $uf=0$. So $f/s=0$.

Let $M$ be finitely presented, with an exact sequence $A^m\xrightarrow{r}A^n\xrightarrow{p}M\to0$. A linear map from $M$ to $N$ is the same as a
linear map $A^n\to N$ whose composite with $r$ is zero, and a linear map $A^n\to N$ is the same as an element of $N^n$. So we have an exact sequence
$$
0\to\operatorname{Hom}_A(M,N)\to N^n\to N^m,
$$
where the first map takes $f$ to $f\circ p$ and the second takes $e$ to $e\circ r$. It stays exact if we apply $S^{-1}$. Now let
$h\colon S^{-1}M\to S^{-1}N$ be $S^{-1}A$-linear. Then $h\circ S^{-1}p$ is given by an element of $(S^{-1}N)^n\cong S^{-1}(N^n)$ whose image in
$S^{-1}(N^m)$ is zero. By the exactness it comes from an element $f/s$ of $S^{-1}\operatorname{Hom}_A(M,N)$. So
$\theta(f/s)\circ S^{-1}p=h\circ S^{-1}p$. As $S^{-1}p$ is surjective, $\theta(f/s)=h$.
:::

Let $A=\mathbb{Z}$, and let $S$ be the set of the nonzero integers. If $M=\bigoplus_{n\geq1}\mathbb{Z}/n$, then $S^{-1}M=0$, but no nonzero integer
annihilates $\mathrm{id}_M$, so $\theta$ is not injective for $N=M$. If $M=\bigoplus_{n\geq1}\mathbb{Z}$ and $N=\mathbb{Z}$, then $\theta$ is the
inclusion of the set of the sequences of rational numbers that have a common denominator in the set of all sequences of rational numbers. So it
is not surjective.

(sec-local-properties-of-modules)=
## Local properties

:::{prf:theorem} Tests at the maximal ideals
:label: thm-local-properties-of-modules

Let $M$ be a module.

1. Let $x\in M$. If $x/1=0$ in $M_{\mathfrak{m}}$ for every maximal ideal $\mathfrak{m}$ of $A$, then $x=0$. In particular $M=0$ if
   $M_{\mathfrak{m}}=0$ for every maximal ideal $\mathfrak{m}$.
1. Let $f\colon M'\to M$ and $g\colon M\to M''$ be linear. The sequence $M'\to M\to M''$ is exact if and only if the sequence
   $M'_{\mathfrak{m}}\to M_{\mathfrak{m}}\to M''_{\mathfrak{m}}$ is exact for every maximal ideal $\mathfrak{m}$.
1. A linear map $f$ is zero, injective, surjective, or bijective if and only if $f_{\mathfrak{m}}$ has the same property for every maximal
   ideal $\mathfrak{m}$.
1. Let $L$ and $L'$ be submodules of $M$. Then $L\subseteq L'$ if and only if $L_{\mathfrak{m}}\subseteq L'_{\mathfrak{m}}$ for every maximal
   ideal $\mathfrak{m}$.

The same statements are true with all prime ideals instead of the maximal ideals.
:::

:::{prf:proof}
Localisation at any prime ideal preserves exactness and inclusions, by {prf:ref}`thm-exactness-of-module-localisation`. So we have only to prove
the implications from the maximal ideals to $A$.

(1) If $x/1=0$ in $M_{\mathfrak{m}}$, then $ux=0$ for some $u\notin\mathfrak{m}$, so $\operatorname{Ann}(x)$ is not contained in $\mathfrak{m}$.
If this is true for all $\mathfrak{m}$, then $\operatorname{Ann}(x)=A$ by {prf:ref}`cor-maximal-ideals-exist`, and $x=1x=0$.

(2) For $x\in M'$ the element $g(f(x))$ is zero in all $M''_{\mathfrak{m}}$, so it is zero by (1). So $f(M')\subseteq\ker g$. Let
$H=\ker g/f(M')$. By {prf:ref}`thm-exactness-of-module-localisation` $H_{\mathfrak{m}}$ is the quotient of $\ker g_{\mathfrak{m}}$ by the
image of $f_{\mathfrak{m}}$, and it is zero for all $\mathfrak{m}$. So $H=0$ by (1).

(3) That $f$ is zero follows from (1). The other statements are cases of (2), with $0\to M\to N$ and $M\to N\to0$.

(4) The localisations of $(L+L')/L'$ at the maximal ideals are zero, by {prf:ref}`prop-submodules-of-modules-of-fractions`(1). So this module
is zero.
:::

In (2) and (3) the maps must be given. Two modules whose localisations at all prime ideals are isomorphic need not be isomorphic. An example is
the ideal $(2,1+\sqrt{-5})$ of $\mathbb{Z}[\sqrt{-5}\,]$, which is not principal ({prf:ref}`ex-dedekind-domains`). Its localisations at the
prime ideals are nonzero principal ideals ({prf:ref}`thm-dedekind-localisation`), so they are isomorphic to the localisations of the ring.

:::{prf:proposition} Flatness
:label: prop-flatness-is-local

For a module $M$ the following are equivalent.

1. $M$ is flat.
1. $M_{\mathfrak{p}}$ is a flat $A_{\mathfrak{p}}$-module for every prime ideal $\mathfrak{p}$.
1. $M_{\mathfrak{m}}$ is a flat $A_{\mathfrak{m}}$-module for every maximal ideal $\mathfrak{m}$.

If $M$ is flat, then $S^{-1}M$ is a flat $S^{-1}A$-module for every multiplicative set $S$.
:::

:::{prf:proof}
The last statement is {prf:ref}`prop-extension-of-scalars`(4), with {prf:ref}`thm-module-localisation-tensor-product`(1). So (1)
implies (2). It is clear that (2) implies (3). Suppose (3), and let $f\colon L'\to L$ be injective. By
{prf:ref}`thm-module-localisation-tensor-product`(2) the localisation of $f\otimes\mathrm{id}_M$ at a maximal ideal $\mathfrak{m}$ is the map
$f_{\mathfrak{m}}\otimes\mathrm{id}$ from $L'_{\mathfrak{m}}\otimes_{A_{\mathfrak{m}}}M_{\mathfrak{m}}$ to
$L_{\mathfrak{m}}\otimes_{A_{\mathfrak{m}}}M_{\mathfrak{m}}$. It is injective, because $f_{\mathfrak{m}}$ is injective and $M_{\mathfrak{m}}$ is
flat. So $f\otimes\mathrm{id}_M$ is injective by {prf:ref}`thm-local-properties-of-modules`(3).
:::

Let $f_1,\dots,f_r\in A$ generate the ideal $A$. By {prf:ref}`prop-principal-open-sets`(2) this means that the principal open sets
$D(f_1),\dots,D(f_r)$ cover $\operatorname{Spec}A$.

:::{prf:proposition} Tests on a cover
:label: prop-modules-on-a-cover

Let $f_1,\dots,f_r\in A$ generate the ideal $A$, and let $M$ be a module.

1. A sequence $M'\to M\to M''$ of linear maps is exact if and only if the sequences $M'_{f_i}\to M_{f_i}\to M''_{f_i}$ are exact for
   $i=1,\dots,r$. In particular $M=0$ if and only if $M_{f_i}=0$ for all $i$, and a linear map $f$ is injective, surjective, or bijective if and only
   if all $f_{f_i}$ are.
1. $M$ is finitely generated if and only if the $A_{f_i}$-module $M_{f_i}$ is finitely generated for every $i$.
1. $M$ is finitely presented if and only if the $A_{f_i}$-module $M_{f_i}$ is finitely presented for every $i$.
1. $M$ is flat if and only if the $A_{f_i}$-module $M_{f_i}$ is flat for every $i$.
:::

:::{prf:proof}
All properties pass from $M$ to the modules $M_{f_i}$: for (1) and (3) this follows from {prf:ref}`thm-exactness-of-module-localisation`, for (2)
from {prf:ref}`prop-submodules-of-modules-of-fractions`(3), and for (4) from {prf:ref}`prop-flatness-is-local`. We prove the converse
statements.

(1) and (4). Let $\mathfrak{m}$ be a maximal ideal. It does not contain all $f_i$. If $f_i\notin\mathfrak{m}$, then $M_{\mathfrak{m}}$ is a
localisation of $M_{f_i}$ at a prime ideal, by {prf:ref}`thm-module-localisation-tensor-product`(3). So the sequence of the localisations at
$\mathfrak{m}$ is exact in (1), and $M_{\mathfrak{m}}$ is flat over $A_{\mathfrak{m}}$ in (4). So we can apply
{prf:ref}`thm-local-properties-of-modules`(2) and {prf:ref}`prop-flatness-is-local`.

(2) For each $i$ the module $M_{f_i}$ is generated by finitely many fractions, and we may multiply them by powers of $f_i$. So there is a finite set
$E_i\subseteq M$ such that the fractions $x/1$ with $x\in E_i$ generate $M_{f_i}$. Let $L$ be the submodule of $M$ that is generated by
$E_1\cup\dots\cup E_r$. Then $(M/L)_{f_i}=0$ for all $i$, so $M/L=0$ by (1).

(3) By (2) there is a surjective map $A^n\to M$. Let $K$ be its kernel. Then $K_{f_i}$ is the kernel of the surjective map $A_{f_i}^n\to M_{f_i}$, and
it is finitely generated by {prf:ref}`lem-kernels-and-finite-presentation`(1). So $K$ is finitely generated by (2).
:::

(sec-support-of-a-module)=
## The support of a module

:::{prf:definition} Support
:label: def-support-of-a-module

The *support* of a module $M$ is the set
$$
\operatorname{Supp}M=\{\mathfrak{p}\in\operatorname{Spec}A:M_{\mathfrak{p}}\neq0\}.
$$
:::

For an ideal $I$ let $V(I)$ be the set of the prime ideals that contain $I$; these are the closed sets of $\operatorname{Spec}A$.

:::{prf:proposition} Supports in exact sequences
:label: prop-support-and-exact-sequences

Let $M$ be a module.

1. $\operatorname{Supp}M=\bigcup_{x\in M}V(\operatorname{Ann}(x))\subseteq V(\operatorname{Ann}(M))$. So a prime ideal that contains an element of
   $\operatorname{Supp}M$ is in $\operatorname{Supp}M$, and $\operatorname{Supp}M=\varnothing$ if and only if $M=0$.
1. If $0\to M'\to M\to M''\to0$ is exact, then $\operatorname{Supp}M=\operatorname{Supp}M'\cup\operatorname{Supp}M''$.
1. If $M$ is the sum of a family $(M_i)_{i\in I}$ of submodules, or their direct sum, then
   $\operatorname{Supp}M=\bigcup_{i\in I}\operatorname{Supp}M_i$.
1. The bijection $\mathfrak{p}\mapsto S^{-1}\mathfrak{p}$ from the prime ideals of $A$ that are disjoint from $S$ to the prime ideals of $S^{-1}A$
   takes the elements of $\operatorname{Supp}M$ that are disjoint from $S$ to the elements of $\operatorname{Supp}(S^{-1}M)$.
:::

:::{prf:proof}
(1) We have $M_{\mathfrak{p}}\neq0$ if and only if there is $x\in M$ with $x/1\neq0$, that is, with $ux\neq0$ for all $u\notin\mathfrak{p}$. This
means that $\operatorname{Ann}(x)\subseteq\mathfrak{p}$. If $\operatorname{Supp}M=\varnothing$, then $M=0$ by
{prf:ref}`thm-local-properties-of-modules`(1).

(2) The sequence $0\to M'_{\mathfrak{p}}\to M_{\mathfrak{p}}\to M''_{\mathfrak{p}}\to0$ is exact. So $M_{\mathfrak{p}}=0$ if and only if
$M'_{\mathfrak{p}}=0$ and $M''_{\mathfrak{p}}=0$.

(3) By {prf:ref}`prop-submodules-of-modules-of-fractions`(1) $M_{\mathfrak{p}}$ is the sum of the submodules $(M_i)_{\mathfrak{p}}$. It is
zero if and only if they are all zero.

(4) This follows from {prf:ref}`thm-module-localisation-tensor-product`(3).
:::

:::{prf:proposition} Supports of finitely generated modules
:label: prop-support-of-finitely-generated-modules

Let $M$ and $N$ be finitely generated modules, and let $I$ be an ideal of $A$.

1. $\operatorname{Supp}M=V(\operatorname{Ann}(M))$. In particular $\operatorname{Supp}M$ is closed in $\operatorname{Spec}A$, and
   $\operatorname{Supp}(A/I)=V(I)$.
1. $\operatorname{Supp}(M\otimes N)=\operatorname{Supp}M\cap\operatorname{Supp}N$.
1. $\operatorname{Supp}(M/IM)=\operatorname{Supp}M\cap V(I)=V(\operatorname{Ann}(M)+I)$. In particular $IM=M$ if and only if
   $\operatorname{Ann}(M)+I=A$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-module-of-fractions-universal-property`(1) $M_{\mathfrak{p}}=0$ if and only if $sM=0$ for some
$s\notin\mathfrak{p}$, that is, if and only if $\operatorname{Ann}(M)$ is not contained in $\mathfrak{p}$.

(2) By {prf:ref}`thm-module-localisation-tensor-product`(2) $(M\otimes N)_{\mathfrak{p}}$ is isomorphic to
$M_{\mathfrak{p}}\otimes_{A_{\mathfrak{p}}}N_{\mathfrak{p}}$. So it is zero if one of the factors is zero. Suppose that $M_{\mathfrak{p}}\neq0$
and $N_{\mathfrak{p}}\neq0$, and let $k$ be the residue field of the local ring $A_{\mathfrak{p}}$. The vector spaces
$V=k\otimes_{A_{\mathfrak{p}}}M_{\mathfrak{p}}$ and $W=k\otimes_{A_{\mathfrak{p}}}N_{\mathfrak{p}}$ are the quotients of $M_{\mathfrak{p}}$ and
$N_{\mathfrak{p}}$ by their products with the maximal ideal ({prf:ref}`prop-tensor-product-with-quotient-ring`). They are not zero, by
Nakayama's lemma ({prf:ref}`thm-nakayama`). So $V\otimes_kW\neq0$, because it has a basis with $\dim V\cdot\dim W$ elements
({prf:ref}`thm-tensor-product-free-modules`). By {prf:ref}`prop-extension-of-scalars`(3) this vector space is
$k\otimes_{A_{\mathfrak{p}}}(M\otimes N)_{\mathfrak{p}}$. So $(M\otimes N)_{\mathfrak{p}}\neq0$.

(3) By {prf:ref}`prop-tensor-product-with-quotient-ring` $M/IM\cong(A/I)\otimes M$. So the first equality follows from (1) and (2). The second
follows from $V(\operatorname{Ann}(M))\cap V(I)=V(\operatorname{Ann}(M)+I)$ ({prf:ref}`prop-zariski-closed-sets`(3)). By
{prf:ref}`prop-support-and-exact-sequences`(1) $M/IM=0$ if and only if this set is empty, that is, if and only if $\operatorname{Ann}(M)+I=A$.
:::

:::{prf:proposition} Isomorphisms near a prime ideal
:label: prop-isomorphisms-near-a-prime

Let $\mathfrak{p}$ be a prime ideal of $A$, and let $f\colon M\to N$ be linear.

1. If $N$ is finitely generated and $f_{\mathfrak{p}}$ is surjective, then there is $g\in A\setminus\mathfrak{p}$ such that $f_g$ is surjective.
1. If $M$ is finitely generated, $N$ is finitely presented, and $f_{\mathfrak{p}}$ is bijective, then there is $g\in A\setminus\mathfrak{p}$
   such that $f_g$ is bijective.
1. If $M$ and $N$ are finitely presented and the $A_{\mathfrak{p}}$-modules $M_{\mathfrak{p}}$ and $N_{\mathfrak{p}}$ are isomorphic, then there is
   $g\in A\setminus\mathfrak{p}$ such that the $A_g$-modules $M_g$ and $N_g$ are isomorphic.
:::

:::{prf:proof}
(1) The cokernel $C$ of $f$ is finitely generated, and $C_{\mathfrak{p}}=0$. By {prf:ref}`prop-module-of-fractions-universal-property`(1)
there is $g\notin\mathfrak{p}$ with $gC=0$. So $C_g=0$, and $f_g$ is surjective.

(2) By (1) there is $s\notin\mathfrak{p}$ such that $f_s$ is surjective. Let $K$ be the kernel of $f$. By
{prf:ref}`lem-kernels-and-finite-presentation`(1), over the ring $A_s$, the kernel $K_s$ of $f_s$ is a finitely generated $A_s$-module. Its
localisation at the prime ideal of $A_s$ that corresponds to $\mathfrak{p}$ is $K_{\mathfrak{p}}=0$. So there is an element of $A_s$ outside this
prime ideal that annihilates $K_s$. We may multiply it by a power of $s$ and assume that it is $t/1$ with $t\notin\mathfrak{p}$. Then
$K_{st}\cong(K_s)_{t/1}=0$. Let $g=st$. The map $f_g$ is injective, and it is surjective because it is a localisation of $f_s$.

(3) Let $h\colon M_{\mathfrak{p}}\to N_{\mathfrak{p}}$ be an isomorphism. By {prf:ref}`prop-hom-and-module-localisation` there are a linear map
$f\colon M\to N$ and $s\notin\mathfrak{p}$ with $h=\frac1sf_{\mathfrak{p}}$. So $f_{\mathfrak{p}}=sh$ is bijective, and (2) applies.
:::

:::{prf:example} Supports and finiteness conditions
:label: ex-supports-of-modules

1. The support of the abelian group $\mathbb{Q}/\mathbb{Z}$ is the set of the maximal ideals of $\mathbb{Z}$. It is not closed in
   $\operatorname{Spec}\mathbb{Z}$, and $V(\operatorname{Ann}(\mathbb{Q}/\mathbb{Z}))=\operatorname{Spec}\mathbb{Z}$. Moreover
   $\mathbb{Q}/\mathbb{Z}\otimes\mathbb{Q}/\mathbb{Z}=0$. So the items (1) and (2) of {prf:ref}`prop-support-of-finitely-generated-modules`
   fail for some modules that are not finitely generated.
1. Let $A$ be the ring of all sequences with values in the field $\mathbb{F}_2$ with two elements, with the operations at each index, and let
   $\mathfrak{a}$ be the ideal of the sequences that are zero at all but finitely many indices. Let $f\colon A\to A/\mathfrak{a}$ be the quotient
   map, and let $\mathfrak{p}$ be a prime ideal that contains $\mathfrak{a}$. Then $f_{\mathfrak{p}}$ is bijective, and $f_g$ is not injective for
   any $g\in A\setminus\mathfrak{p}$. So in {prf:ref}`prop-isomorphisms-near-a-prime`(2) it is not enough that $N$ is finitely generated.
:::

:::{prf:proof}
(1) The annihilator of the class of $m/n$ in lowest terms, with $n\geq1$, is $(n)$. The prime ideals that contain $(n)$ are generated by the
prime factors of $n$. So by {prf:ref}`prop-support-and-exact-sequences`(1) the support is the set of the ideals $(p)$ for the prime
numbers $p$. This set is infinite and does not contain the zero ideal. A closed set $V(a)$ with $a\neq0$ is finite, and $V(0)$ contains the zero
ideal. So the support is not closed. An integer that annihilates $\mathbb{Q}/\mathbb{Z}$ is divisible by all $n\geq1$, so it is $0$. Let
$x,y\in\mathbb{Q}/\mathbb{Z}$, and let $nx=0$ with $n\geq1$. There is $y'$ with $y=ny'$, and $x\otimes y=nx\otimes y'=0$.

(2) Every $a\in A$ satisfies $a(1-a)=0$. If $a\in\mathfrak{p}$, then $1-a\notin\mathfrak{p}$, so $a/1=0$ in $A_{\mathfrak{p}}$. So
$\mathfrak{a}_{\mathfrak{p}}=0$, and $f_{\mathfrak{p}}$ is bijective. Let $g\notin\mathfrak{p}$. Then $g\notin\mathfrak{a}$, so $g$ has the value
$1$ at infinitely many indices. Let $e$ be the sequence that is $1$ at one of them and $0$ at all others. Then $e\in\mathfrak{a}$, and
$g^ne=e\neq0$ for all $n$. So $e/1$ is a nonzero element of the kernel $\mathfrak{a}_g$ of $f_g$.
:::

% history

The history of rings of fractions is on the page on prime ideals and localisation
([](#sec-prime-ideals-and-localisation)). The modules of fractions, their exactness, their
description as tensor products, and the tests at the maximal ideals are in Chapter 3 of the book
of Atiyah and Macdonald, which leaves the properties of supports to an exercise (pp. 38–41, and
Exercise 3.19, p. 46 of {cite}`AtiyahMacdonald1969`). In the book of Matsumura they are in Section
4, and the results on finitely presented modules are in Sections 2 and 7 (Theorem 2.6, p. 13,
Section 4, pp. 25–28, and Theorem 7.11, p. 52 of {cite}`Matsumura1986`). The page also follows the
book of Altman and Kleiman, for the uniqueness of the structure of an $S^{-1}A$-module, for the
localisation in two steps, for the finiteness conditions on a cover, and for the support of
$\mathbb{Q}/\mathbb{Z}$ ((12.1)–(12.25), pp. 72–76, and (13.26)–(13.50), pp. 80–82 of
{cite}`AltmanKleiman2013`). The Stacks Project has the tests on a cover in one lemma (Tag 00EO of
{cite}`StacksProject`).

% formalisation-note

The formalisation links to Mathlib on this page point to files on modules of fractions, in the directory
`Mathlib/Algebra/Module/LocalizedModule`, `Basic.lean` and `Exact.lean` (by Andrew Yang and Jujian Zhang) and `Submodule.lean` (by Andrew
Yang); to `Mathlib/RingTheory/Localization/Module.lean` (by Junyan Xu and Anne Baanen), on linear maps between modules over a ring of
fractions; to `Mathlib/RingTheory/Localization/BaseChange.lean` (by Andrew Yang and Jujian Zhang), on tensor products; to
`Mathlib/Algebra/Module/FinitePresentation.lean`, `Mathlib/RingTheory/Support.lean`, and `Mathlib/RingTheory/Spectrum/Prime/Module.lean` (by
Andrew Yang); and, on local properties, to `Mathlib/RingTheory/LocalProperties/Submodule.lean` (by Andrew Yang and David Swinarski),
`Exactness.lean` and `FinitePresentation.lean` in the same directory (by Sihan Su, Yongle Hu, and Yi Song),
`Mathlib/RingTheory/Localization/Finiteness.lean` (by Christian Merten), `Mathlib/RingTheory/Flat/Localization.lean` (by Junyan Xu), and
`Mathlib/RingTheory/Flat/Stability.lean` (by Christian Merten). Mathlib has the construction of this page, `LocalizedModule`, and a predicate,
`IsLocalizedModule`: a linear map $f\colon M\to M'$ satisfies it if the elements of $S$ act bijectively on $M'$, if every element of $M'$ has
the form $s^{-1}f(x)$, and if $f(x)=f(y)$ implies $sx=sy$ for some $s\in S$. Most results are stated for this predicate, over commutative
semirings if subtraction is not used. A cover is there a set of elements, finite or not, that generates the unit ideal. Other links point to
Tau Ceti: to files in the directory `TauCeti/Algebra/Module/LocalizedModule`, `BaseChange.lean` and `DirectSum.lean` (by the Tau Ceti
contributors), on tensor products and direct sums, and `Submodule.lean` (by the Tau Ceti contributors, Axel Delaval, Jie Xu, and Shitan Xu);
and to `TauCeti/RingTheory/Localization/Annihilator.lean` (by the Tau Ceti contributors). The formula for the support of a tensor product was
not found in Mathlib or Tau Ceti at these commits.
