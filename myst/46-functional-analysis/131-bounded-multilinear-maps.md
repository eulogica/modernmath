(sec-bounded-multilinear-maps)=
# Bounded multilinear maps

A multilinear map between normed spaces is continuous if and only if it is bounded on the product of the unit balls. Its least upper bound
there is its norm. This page treats this norm, estimates for the difference of two values, the completeness of the spaces of bounded
multilinear maps, and their composition with bounded operators. It also shows that multilinear maps which are continuous in each variable
separately are bounded if the spaces are complete, and that continuous multilinear maps between topological vector spaces preserve bounded
sets.

This page contains the following statements.

* {prf:ref}`def-bounded-multilinear-map`: bounded multilinear maps and their norm.
* {prf:ref}`lem-multilinear-differences`: the difference of two values.
* {prf:ref}`prop-bounded-multilinear-maps`: boundedness and continuity.
* {prf:ref}`thm-separately-continuous-multilinear`: separately continuous multilinear maps.
* {prf:ref}`prop-multilinear-map-space`: the normed space of bounded multilinear maps.
* {prf:ref}`prop-multilinear-composition`: composition with operators, and evaluation.
* {prf:ref}`prop-multilinear-maps-into-products`: maps into finite products.
* {prf:ref}`prop-multilinear-examples`: products of scalars, of functionals, and in normed algebras.
* {prf:ref}`prop-multilinear-bounded-sets`: images of bounded sets in topological vector spaces.

Throughout, $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, $n\geq1$ is an integer, and $E_1,\dots,E_n$ and $F$ are normed spaces over
$\mathbb{F}$. A finite product of normed spaces has the norm $\|x\|=\max_i\|x_i\|$. A map $f\colon E_1\times\dots\times E_n\to F$ is
*multilinear*, or *$n$-linear*, if it is linear in each variable when the other variables are fixed. For $n=2$ it is
*bilinear*. An *operator* is a bounded linear map, and $B(E,F)$ is the space of operators from $E$ to $F$. We set $0^0=1$.

:::{prf:definition} Bounded multilinear maps
:label: def-bounded-multilinear-map

The *norm* of a multilinear map $f\colon E_1\times\dots\times E_n\to F$ is

$$
\|f\|=\sup\{\|f(x_1,\dots,x_n)\|:x_i\in E_i\text{ and }\|x_i\|\leq1\text{ for }1\leq i\leq n\}\in[0,\infty].
$$

The map $f$ is *bounded* if $\|f\|<\infty$. The set of all bounded multilinear maps from $E_1\times\dots\times E_n$ to $F$ is denoted
by $L(E_1,\dots,E_n;F)$. If $E_1=\dots=E_n=E$, it is denoted by $L^n(E;F)$, and $L^0(E;F)=F$. The elements of
$L(E_1,\dots,E_n;\mathbb{F})$ are the *bounded multilinear forms* on $E_1\times\dots\times E_n$.
:::

For $n=1$ this is the operator norm, and $L^1(E;F)=B(E,F)$.

:::{prf:lemma} Differences of values
:label: lem-multilinear-differences

Let $f\colon E_1\times\dots\times E_n\to F$ be multilinear, and let $C\geq0$ be such that $\|f(x)\|\leq C\|x_1\|\cdots\|x_n\|$ for all
$x\in E_1\times\dots\times E_n$. Then for all $x,y\in E_1\times\dots\times E_n$

$$
\|f(x)-f(y)\|\leq C\sum_{i=1}^n\Bigl(\prod_{j<i}\|y_j\|\Bigr)\|x_i-y_i\|\Bigl(\prod_{j>i}\|x_j\|\Bigr)
\leq nC\max(\|x\|,\|y\|)^{n-1}\|x-y\|.
$$
:::

:::{prf:proof}
Since $f$ is linear in each variable,

$$
f(x)-f(y)=\sum_{i=1}^nf(y_1,\dots,y_{i-1},x_i-y_i,x_{i+1},\dots,x_n),
$$

because the $i$-th term is $f(y_1,\dots,y_{i-1},x_i,\dots,x_n)-f(y_1,\dots,y_i,x_{i+1},\dots,x_n)$. The first inequality follows from the
assumption on $C$. For the second one, use $\|x_j\|\leq\|x\|$, $\|y_j\|\leq\|y\|$, and $\|x_i-y_i\|\leq\|x-y\|$.
:::

:::{prf:proposition} Boundedness and continuity
:label: prop-bounded-multilinear-maps

For a multilinear map $f\colon E_1\times\dots\times E_n\to F$ the following are equivalent:

1. $f$ is bounded;
1. there is $C\geq0$ with $\|f(x_1,\dots,x_n)\|\leq C\|x_1\|\cdots\|x_n\|$ for all $x_i\in E_i$;
1. $f$ is continuous;
1. $f$ is continuous at $0$.

If $f$ is bounded, then $\|f\|$ is the least constant $C$ in (2), and $f$ is Lipschitz on every bounded subset of
$E_1\times\dots\times E_n$.
:::

:::{prf:proof}
Let $f$ be bounded. If $x_i\neq0$ for all $i$, then $\|f(x_1/\|x_1\|,\dots,x_n/\|x_n\|)\|\leq\|f\|$, which is (2) with $C=\|f\|$. If some
$x_i$ is $0$, both sides of (2) are $0$. If (2) holds for some $C$, then clearly $\|f\|\leq C$. So (1) and (2) are equivalent, and $\|f\|$
is the least constant. Assume (2). By {prf:ref}`lem-multilinear-differences` the map $f$ is Lipschitz on every ball with centre $0$, with
the constant $nCr^{n-1}$ if the radius is $r$. So (3) holds. Clearly (3) implies (4). Assume (4). Since $f(0)=0$, there is $\delta>0$ such
that $\|f(x)\|\leq1$ if $\|x\|\leq\delta$. If $\|x_i\|\leq1$ for all $i$, then $\|f(x)\|=\delta^{-n}\|f(\delta x)\|\leq\delta^{-n}$. So
$\|f\|\leq\delta^{-n}$, and (1) holds.
:::

:::{prf:theorem} Separately continuous multilinear maps
:label: thm-separately-continuous-multilinear

Let $f\colon E_1\times\dots\times E_n\to F$ be multilinear, and continuous in each variable when the other variables are fixed. If at
least $n-1$ of the spaces $E_1,\dots,E_n$ are Banach spaces, then $f$ is bounded.
:::

:::{prf:proof}
We use induction on $n$. For $n=1$ this is {prf:ref}`prop-bounded-operators`. Let $n\geq2$. We may assume that $E_1$ is a Banach
space, after a permutation of the variables. For fixed $x_1\in E_1$ the map $(x_2,\dots,x_n)\mapsto f(x_1,x_2,\dots,x_n)$ is multilinear
and continuous in each variable, and at least $n-2$ of the spaces $E_2,\dots,E_n$ are Banach spaces. By the induction hypothesis

$$
\sup\{\|f(x_1,x_2,\dots,x_n)\|:\|x_2\|,\dots,\|x_n\|\leq1\}<\infty.
$$

So the operators $f(\cdot,x_2,\dots,x_n)\in B(E_1,F)$ with $\|x_2\|,\dots,\|x_n\|\leq1$ are bounded at every point $x_1$ of $E_1$. By the
uniform boundedness principle ({prf:ref}`thm-uniform-boundedness`) their norms are bounded by a constant $C$. This means that
$\|f\|\leq C$.
:::

The theorem fails for two spaces that are not complete. Let $E$ be the space of all sequences of scalars with finitely many non-zero
terms, with the norm $\|x\|=\sup_k|x_k|$, and let $f(x,y)=\sum_kx_ky_k$. Then $|f(x,y)|\leq\|x\|\sum_k|y_k|$, so $f$ is continuous in each
variable. If the first $N$ terms of $x$ are $1$ and the others are $0$, then $\|x\|=1$ and $f(x,x)=N$. So $f$ is not bounded.

:::{prf:proposition} The space of bounded multilinear maps
:label: prop-multilinear-map-space

Let $L=L(E_1,\dots,E_n;F)$.

1. With the pointwise operations $L$ is a vector space, and $\|\cdot\|$ is a norm on $L$.
1. Let $f_1,f_2,\dots$ be elements of $L$ with $\|f_k\|\leq C$ for all $k$, and assume that the sequence $(f_k(x))$ converges to a
   point $f(x)$ of $F$ for every $x\in E_1\times\dots\times E_n$. Then $f\in L$ and $\|f\|\leq C$.
1. If $F$ is a Banach space, then $L$ is a Banach space. Conversely, if $L$ is a Banach space and $E_i\neq0$ for all $i$, then $F$ is a
   Banach space.
:::

:::{prf:proof}
(1) If $f,g\in L$, then $\|f(x)+g(x)\|\leq\|f\|+\|g\|$ if $\|x_i\|\leq1$ for all $i$, and $\|\lambda f\|=|\lambda|\,\|f\|$ for
$\lambda\in\mathbb{F}$. If $\|f\|=0$, then $f=0$ by {prf:ref}`prop-bounded-multilinear-maps`. (2) Limits of the equations that
express linearity in each variable show that $f$ is multilinear, and $\|f(x)\|=\lim_k\|f_k(x)\|\leq C$ if $\|x_i\|\leq1$ for all $i$.

(3) Let $F$ be a Banach space, and let $(f_k)$ be a Cauchy sequence in $L$. For every $x$ we have
$\|f_k(x)-f_l(x)\|\leq\|f_k-f_l\|\,\|x_1\|\cdots\|x_n\|$. So $(f_k(x))$ is a Cauchy sequence, and it has a limit $f(x)$. Let
$\varepsilon>0$, and choose $N$ such that $\|f_k-f_l\|\leq\varepsilon$ for $k,l\geq N$. For $l\geq N$ we apply (2) to the sequence
$(f_k-f_l)_{k\geq N}$. We obtain $f-f_l\in L$ and $\|f-f_l\|\leq\varepsilon$. So $f\in L$ and $f_l\to f$.

Conversely, let $L$ be a Banach space, and let $(z_k)$ be a Cauchy sequence in $F$. By {prf:ref}`cor-norming-functionals` there are
$a_i\in E_i$ and $\varphi_i\in E_i^*$ with $\|\varphi_i\|=1$ and $\varphi_i(a_i)=1$. Let $f_k(x)=\varphi_1(x_1)\cdots\varphi_n(x_n)z_k$.
Then $\|f_k-f_l\|\leq\|z_k-z_l\|$, so $(f_k)$ converges to some $f\in L$. Hence $z_k=f_k(a_1,\dots,a_n)$ converges to $f(a_1,\dots,a_n)$.
:::

:::{prf:proposition} Composition and evaluation
:label: prop-multilinear-composition

Let $f\in L(E_1,\dots,E_n;F)$, let $D_1,\dots,D_n$ and $G$ be normed spaces, and let $u_i\in B(D_i,E_i)$ for $1\leq i\leq n$. Write
$f\circ(u_1,\dots,u_n)$ for the map $(y_1,\dots,y_n)\mapsto f(u_1y_1,\dots,u_ny_n)$.

1. If $T\in B(F,G)$, then $T\circ f\in L(E_1,\dots,E_n;G)$ and $\|T\circ f\|\leq\|T\|\,\|f\|$. If $T$ is an isometry, then
   $\|T\circ f\|=\|f\|$.
1. We have $f\circ(u_1,\dots,u_n)\in L(D_1,\dots,D_n;F)$ and $\|f\circ(u_1,\dots,u_n)\|\leq\|f\|\,\|u_1\|\cdots\|u_n\|$. If every $u_i$
   maps the open unit ball of $D_i$ onto the open unit ball of $E_i$, then $\|f\circ(u_1,\dots,u_n)\|=\|f\|$.
1. For $u=(u_1,\dots,u_n)$ let $\Phi(u)$ be the map $f\mapsto f\circ(u_1,\dots,u_n)$. Then $\Phi$ is a bounded $n$-linear map from
   $B(D_1,E_1)\times\dots\times B(D_n,E_n)$ to $B(L(E_1,\dots,E_n;F),L(D_1,\dots,D_n;F))$, and $\|\Phi\|\leq1$.
1. The evaluation $(f,x_1,\dots,x_n)\mapsto f(x_1,\dots,x_n)$ is a bounded $(n+1)$-linear map from
   $L(E_1,\dots,E_n;F)\times E_1\times\dots\times E_n$ to $F$ of norm at most $1$. In particular it is continuous.
:::

:::{prf:proof}
(1) The map $T\circ f$ is multilinear, and $\|T(f(x))\|\leq\|T\|\,\|f(x)\|$. If $T$ is an isometry, then $\|T(f(x))\|=\|f(x)\|$. (2) The
first claim follows from
$\|f(u_1y_1,\dots,u_ny_n)\|\leq\|f\|\,\|u_1y_1\|\cdots\|u_ny_n\|\leq\|f\|\,\|u_1\|\cdots\|u_n\|\,\|y_1\|\cdots\|y_n\|$. For the second
claim, note that $\|f\|$ is also the supremum of $\|f(x)\|$ over all $x$ with $\|x_i\|<1$ for all $i$, because $\|f(tx)\|=t^n\|f(x)\|$ for
$0<t<1$. By assumption these $x$ are the points $(u_1y_1,\dots,u_ny_n)$ with $\|y_i\|<1$ for all $i$. (3) The map $\Phi(u)$ is linear, and
$\|\Phi(u)\|\leq\|u_1\|\cdots\|u_n\|$ by (2). Since $f$ is linear in each variable, $\Phi$ is $n$-linear. (4) The evaluation is linear in
$f$ and in every $x_i$, and $\|f(x)\|\leq\|f\|\,\|x_1\|\cdots\|x_n\|$. It is continuous by
{prf:ref}`prop-bounded-multilinear-maps`.
:::

:::{prf:proposition} Maps into finite products
:label: prop-multilinear-maps-into-products

Let $F_1,\dots,F_m$ be normed spaces. A map $f=(f_1,\dots,f_m)\colon E_1\times\dots\times E_n\to F_1\times\dots\times F_m$ is a bounded
multilinear map if and only if $f_1,\dots,f_m$ are bounded multilinear maps, and then $\|f\|=\max_k\|f_k\|$. So $f\mapsto(f_1,\dots,f_m)$
is an isometric isomorphism of $L(E_1,\dots,E_n;F_1\times\dots\times F_m)$ onto $\prod_{k=1}^mL(E_1,\dots,E_n;F_k)$.
:::

:::{prf:proof}
The map $f$ is multilinear if and only if all $f_k$ are multilinear. In this case $\sup_x\max_k\|f_k(x)\|=\max_k\sup_x\|f_k(x)\|$, where
the suprema are over all $x$ with $\|x_i\|\leq1$ for all $i$.
:::

:::{prf:proposition} Examples of multilinear maps
:label: prop-multilinear-examples

The following maps are bounded multilinear maps.

1. For $z\in F$ let $f_z(\lambda_1,\dots,\lambda_n)=\lambda_1\cdots\lambda_nz$. The map $z\mapsto f_z$ is an isometric isomorphism of
   $F$ onto $L^n(\mathbb{F};F)$.
1. Let $g\in L(E_1,\dots,E_n;\mathbb{F})$ and $z\in F$. The map $x\mapsto g(x)z$ belongs to $L(E_1,\dots,E_n;F)$ and has the norm
   $\|g\|\,\|z\|$. If $\varphi_i\in E_i^*$ for $1\leq i\leq n$, the form $x\mapsto\varphi_1(x_1)\cdots\varphi_n(x_n)$ belongs to
   $L(E_1,\dots,E_n;\mathbb{F})$ and has the norm $\|\varphi_1\|\cdots\|\varphi_n\|$.
1. Let $A$ be a normed algebra over $\mathbb{F}$. The map $(a_1,\dots,a_n)\mapsto a_1\cdots a_n$ belongs to $L^n(A;A)$, and its norm is
   at most $1$. If $A$ has a unit of norm $1$, the norm of this map is $1$.
1. If $E_1,\dots,E_n$ have finite dimension, every multilinear map from $E_1\times\dots\times E_n$ to $F$ is bounded.
:::

:::{prf:proof}
(1) Clearly $f_z\in L^n(\mathbb{F};F)$ and $\|f_z\|=\|z\|$. If $f\in L^n(\mathbb{F};F)$ and $z=f(1,\dots,1)$, then $f=f_z$, because $f$ is
linear in each variable. (2) The norm of $x\mapsto g(x)z$ is $\sup_x|g(x)|\,\|z\|$, where the supremum is over all $x$ with $\|x_i\|\leq1$
for all $i$. The supremum of $|\varphi_1(x_1)|\cdots|\varphi_n(x_n)|$ over these $x$ is the product of the suprema of the factors. (3) We
have $\|a_1\cdots a_n\|\leq\|a_1\|\cdots\|a_n\|$, and for a unit $1$ of norm $1$ the value at $(1,\dots,1)$ has the norm $1$. (4) By
{prf:ref}`thm-finite-dimensional-norms` the spaces $E_i$ are complete. Linear maps on them are continuous: if $e_1,\dots,e_d$ is a
basis of $E_i$ and $T\colon E_i\to F$ is linear, then $\|T(\sum_k\lambda_ke_k)\|\leq\max_k\|Te_k\|\sum_k|\lambda_k|$, and
$\sum_k\lambda_ke_k\mapsto\sum_k|\lambda_k|$ is a norm on $E_i$, which is equivalent to the given one. So the claim follows from
{prf:ref}`thm-separately-continuous-multilinear`.
:::

:::{prf:proposition} Images of bounded sets
:label: prop-multilinear-bounded-sets

Let $X_1,\dots,X_n$ and $Y$ be topological vector spaces over $\mathbb{F}$, and let $f\colon X_1\times\dots\times X_n\to Y$ be a
continuous multilinear map. If $B\subseteq X_1\times\dots\times X_n$ is bounded, then $f(B)$ is bounded. In particular
$f(B_1\times\dots\times B_n)$ is bounded for all bounded sets $B_i\subseteq X_i$.
:::

:::{prf:proof}
The projection $B_i$ of a bounded set $B\subseteq X_1\times\dots\times X_n$ to $X_i$ is bounded, by
{prf:ref}`prop-tvs-bounded-sets`(4), and $B\subseteq B_1\times\dots\times B_n$. So it is enough to show the last claim. Let $V$ be
a neighbourhood of $0$ in $Y$. Since $f$ is continuous and $f(0)=0$, there are neighbourhoods $U_i$ of $0$ in $X_i$ with
$f(U_1\times\dots\times U_n)\subseteq V$. There are scalars $c_i$ with $B_i\subseteq c_iU_i$. Hence

$$
f(B_1\times\dots\times B_n)\subseteq f(c_1U_1\times\dots\times c_nU_n)\subseteq c_1\cdots c_nV .
$$

So $f(B_1\times\dots\times B_n)$ is bounded, by {prf:ref}`lem-bounded-scalars`.
:::

For normed spaces $E_i$ and $F$ the bounded sets are the sets on which the norm is bounded, and the proposition is the implication from
(3) to (1) in {prf:ref}`prop-bounded-multilinear-maps`.

% history

Bounded multilinear maps were studied together with polynomials on normed spaces. In a paper of 1938 Taylor summarised this theory. He
attributed the basic definition of a polynomial to Gateaux and the abstract development to the thesis of R. S. Martin of 1932, and he
referred to papers of Fréchet of 1929 and of Mazur and Orlicz of 1934 (p. 302 of {cite}`Taylor1938Polynomials`). The norm of a symmetric
multilinear map is called there its modulus, and it is noted that a multilinear map is continuous if and only if it has a modulus
(p. 307 of {cite}`Taylor1938Polynomials`). Taylor also remarked that a symmetric multilinear map on a complete space is continuous if it is
continuous in each variable, by induction from a theorem of Kerner of 1931 (p. 305, footnote of {cite}`Taylor1938Polynomials`). In the book of
Trèves the corresponding result is proved for bilinear maps on the product of a Fréchet space and a metrizable space (Corollary of
Theorem 34.1, p. 354 of {cite}`Treves1967`).

The basic facts on the norm, on continuity, and on completeness are standard. They can be found in
Section 23.2 of {cite}`VelazquezSandovalDiaz2026` and in Section A.2 of {cite}`Walter2013`.

% formalisation-note

In Mathlib, bounded multilinear maps are in `Mathlib/Analysis/Normed/Module/Multilinear/Basic.lean` by Sébastien Gouëzel, Sophie
Morel, and Yury Kudryashov. The topology on the space of continuous multilinear maps is in
`Mathlib/Topology/Algebra/Module/Multilinear/Topology.lean`, and images of bounded sets are in
`Mathlib/Topology/Algebra/Module/Multilinear/Bounded.lean`, both by Yury Kudryashov. The continuity of separately continuous maps of two variables is linked to
Tau Ceti, to the file `TauCeti/Analysis/LocallyConvex/Barrelled.lean`. The continuity of the
multilinear maps on spaces of finite dimension is linked to the file
`TauCeti/Topology/Algebra/Module/FiniteDimension.lean`.
