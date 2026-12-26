(sec-hilbert-schmidt-operators)=
# Hilbert--Schmidt operators

A Hilbert–Schmidt operator is an operator $T$ between Hilbert spaces for which the squares of the norms $\|Te_i\|$ have a finite sum over
an orthonormal basis $(e_i)$. These operators are compact, and they form a Hilbert space. On spaces of square-integrable functions they are the
integral operators with a square-integrable kernel. For example, the Volterra operator, which maps $f\in L^2[0,1]$ to the function
$x\mapsto\int_0^xf(y)\,dy$, is a Hilbert–Schmidt operator.

This page contains the following statements.

* {prf:ref}`lem-hilbert-schmidt-sum` and {prf:ref}`def-hilbert-schmidt-operator`: Hilbert–Schmidt operators, their norm, and its
independence of the basis.
* {prf:ref}`prop-hilbert-schmidt-norm`: the norm, adjoints, products, and operators of rank one.
* {prf:ref}`thm-hilbert-schmidt-singular-values`: Hilbert–Schmidt operators in terms of singular values.
* {prf:ref}`thm-hilbert-schmidt-hilbert-space`: the Hilbert space of Hilbert–Schmidt operators.
* {prf:ref}`thm-hilbert-schmidt-integral-operators`: integral operators with square-integrable kernels.
* {prf:ref}`ex-hilbert-schmidt-operators`: diagonal operators and the Volterra operator.

Throughout, the scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $H$, $K$, $H'$, and $K'$ are Hilbert spaces over $\mathbb{F}$, which
need not be separable. A sum of non-negative numbers over an arbitrary index set is the supremum of its finite partial sums, a number in
$[0,\infty]$. The rank-one operator $\theta_{x,y}$ is $z\mapsto\langle z,y\rangle x$ ({prf:ref}`def-rank-one-operator`).

:::{prf:lemma} Sums over orthonormal bases
:label: lem-hilbert-schmidt-sum

Let $T\in B(H,K)$, and let $(e_i)_{i\in I}$ and $(f_j)_{j\in J}$ be orthonormal bases of $H$ and $K$. Then
$$
\sum_{i\in I}\|Te_i\|^2=\sum_{i\in I}\sum_{j\in J}|\langle Te_i,f_j\rangle|^2=\sum_{j\in J}\|T^*f_j\|^2
$$
in $[0,\infty]$. The common value does not depend on the choice of the two bases.
:::

:::{prf:proof}
By Parseval's identity ({prf:ref}`thm-orthonormal-basis-characterisation`(5)),
$\|Te_i\|^2=\sum_j|\langle Te_i,f_j\rangle|^2$ and $\|T^*f_j\|^2=\sum_i|\langle T^*f_j,e_i\rangle|^2=\sum_i|\langle Te_i,f_j\rangle|^2$. The order
of summation does not matter for non-negative terms. The first sum does not depend on $(f_j)$, and the last one does not depend on $(e_i)$. So
the common value depends on neither.
:::

:::{prf:definition} Hilbert–Schmidt operators
:label: def-hilbert-schmidt-operator

An operator $T\in B(H,K)$ is a *Hilbert–Schmidt operator* if $\sum_{i\in I}\|Te_i\|^2<\infty$ for an orthonormal basis $(e_i)_{i\in I}$ of
$H$. By {prf:ref}`lem-hilbert-schmidt-sum` this does not depend on the basis, and neither does the *Hilbert–Schmidt norm*
$$
\|T\|_2=\Bigl(\sum_{i\in I}\|Te_i\|^2\Bigr)^{1/2}.
$$
The set of Hilbert–Schmidt operators from $H$ to $K$ is written $S_2(H,K)$, and $S_2(H)=S_2(H,H)$. For $T\in B(H,K)$ that is not a
Hilbert–Schmidt operator, put $\|T\|_2=\infty$.
:::

This is the definition that is used in passing in {prf:ref}`def-sigma-topologies`.

:::{prf:proposition} The Hilbert–Schmidt norm
:label: prop-hilbert-schmidt-norm

1. $S_2(H,K)$ is a linear subspace of $B(H,K)$, $\|\cdot\|_2$ is a norm on it, and $\|T\|\leq\|T\|_2$ for all $T\in B(H,K)$.
1. $\|T^*\|_2=\|T\|_2$ for $T\in B(H,K)$. So $T^*$ is a Hilbert–Schmidt operator if and only if $T$ is.
1. If $T\in S_2(H,K)$, $R\in B(K,K')$, and $Q\in B(H',H)$, then $RTQ\in S_2(H',K')$ and $\|RTQ\|_2\leq\|R\|\,\|T\|_2\,\|Q\|$. In particular
   $S_2(H)$ is a two-sided ideal of $B(H)$.
1. $\|\theta_{x,y}\|_2=\|x\|\,\|y\|$ for $x\in K$ and $y\in H$. The identity of $H$ is a Hilbert–Schmidt operator if and only if $H$ is
   finite-dimensional, and then $\|I_H\|_2=(\dim H)^{1/2}$.
:::

:::{prf:proof}
(1) Fix an orthonormal basis $(e_i)$ of $H$. The map $T\mapsto(Te_i)_{i\in I}$ is linear, and it maps $S_2(H,K)$ into the Hilbert sum
$\bigoplus_{i\in I}K$, where $\|T\|_2$ is the norm of the image. So the sum of two Hilbert–Schmidt operators is a Hilbert–Schmidt operator, and $\|\cdot\|_2$ is
a seminorm. Let $x\in H$ be a unit vector. By {prf:ref}`thm-orthonormal-basis-existence` there is an orthonormal basis of $H$ that contains
$x$, and so $\|Tx\|\leq\|T\|_2$. Hence $\|T\|\leq\|T\|_2$, and $\|\cdot\|_2$ is a norm.

(2) This is contained in {prf:ref}`lem-hilbert-schmidt-sum`.

(3) Clearly $\|RTe_i\|\leq\|R\|\|Te_i\|$, so $\|RT\|_2\leq\|R\|\|T\|_2$. By (2),
$\|RTQ\|_2=\|Q^*(RT)^*\|_2\leq\|Q^*\|\|(RT)^*\|_2=\|Q\|\|RT\|_2$.

(4) Parseval's identity gives $\sum_i\|\theta_{x,y}e_i\|^2=\sum_i|\langle e_i,y\rangle|^2\|x\|^2=\|y\|^2\|x\|^2$. For the identity the sum is
$\sum_{i\in I}1$.
:::

:::{prf:theorem} Singular values of Hilbert–Schmidt operators
:label: thm-hilbert-schmidt-singular-values

For every $T\in B(H,K)$,
$$
\|T\|_2^2=\sum_{n=1}^\infty s_n(T)^2
$$
in $[0,\infty]$. So $T$ is a Hilbert–Schmidt operator if and only if its singular values are square summable. Every Hilbert–Schmidt operator is
compact.
:::

:::{prf:proof}
Let $T$ be compact, and let $T=\sum_{n\leq N}s_n(T)\theta_{f_n,e_n}$ be its Schmidt decomposition ({prf:ref}`thm-schmidt-decomposition`). Extend
$(e_n)$ to an orthonormal basis of $H$ ({prf:ref}`thm-orthonormal-basis-existence`). Then $\|Te_n\|=s_n(T)$ for $n\leq N$, and $T$ vanishes on the other basis vectors. Since $s_n(T)=0$ for $n>N$, this
proves the formula for compact $T$.

If $\sum_ns_n(T)^2<\infty$, then $s_n(T)\to0$, and $T$ is compact by {prf:ref}`prop-approximation-numbers-compact`(2). It remains to show that a
Hilbert–Schmidt operator $T$ is compact, since then both sides are infinite whenever $T$ is not compact. Let $(e_i)_{i\in I}$ be an orthonormal basis of $H$ and $\varepsilon>0$. There
is a finite set $F\subseteq I$ with $\sum_{i\notin F}\|Te_i\|^2\leq\varepsilon^2$. Let $P$ be the orthogonal projection onto the span of the
$e_i$ with $i\in F$. By {prf:ref}`prop-hilbert-schmidt-norm`(1),
$$
\|T-TP\|^2\leq\|T-TP\|_2^2=\sum_{i\notin F}\|Te_i\|^2\leq\varepsilon^2.
$$
Since $TP$ has finite rank, $T$ is compact by {prf:ref}`prop-compact-operators`.
:::

:::{prf:theorem} The Hilbert space of Hilbert–Schmidt operators
:label: thm-hilbert-schmidt-hilbert-space

Let $(e_i)_{i\in I}$ and $(f_j)_{j\in J}$ be orthonormal bases of $H$ and $K$.

1. The map $T\mapsto(Te_i)_{i\in I}$ is a linear isometry of $S_2(H,K)$ onto the Hilbert sum $\bigoplus_{i\in I}K$.
1. With the inner product
$$
\langle S,T\rangle=\sum_{i\in I}\langle Se_i,Te_i\rangle
$$
   $S_2(H,K)$ is a Hilbert space with norm $\|\cdot\|_2$. The sum converges absolutely, and it does not depend on the orthonormal basis $(e_i)$.
1. The operators $\theta_{f_j,e_i}$ with $i\in I$ and $j\in J$ form an orthonormal basis of $S_2(H,K)$. In particular the operators of finite rank
   are dense in $S_2(H,K)$ for the norm $\|\cdot\|_2$.
:::

:::{prf:proof}
(1) The map is linear and isometric by definition. Let $(y_i)_{i\in I}$ be in the Hilbert sum. For $x\in H$ the Cauchy–Schwarz inequality and Parseval's identity give
$$
\sum_{i\in I}\|\langle x,e_i\rangle y_i\|\leq\Bigl(\sum_{i\in I}|\langle x,e_i\rangle|^2\Bigr)^{1/2}\Bigl(\sum_{i\in I}\|y_i\|^2\Bigr)^{1/2}
=\|x\|\Bigl(\sum_{i\in I}\|y_i\|^2\Bigr)^{1/2}.
$$
So $Tx=\sum_i\langle x,e_i\rangle y_i$ converges ({prf:ref}`lem-unconditional-cauchy`) and defines an operator $T\in B(H,K)$ with $Te_i=y_i$. Hence $T\in S_2(H,K)$.

(2) The formula carries the inner product of the Hilbert sum to $S_2(H,K)$, and the Hilbert sum is complete ({prf:ref}`prop-hilbert-sum`). The sum converges
absolutely since $2|\langle Se_i,Te_i\rangle|\leq\|Se_i\|^2+\|Te_i\|^2$. The inner product is determined by the norm ({prf:ref}`prop-polarization`),
and the norm does not depend on the basis.

(3) Since $\theta_{f_j,e_i}e_k=\delta_{ik}f_j$, the images of the operators $\theta_{f_j,e_i}$ under the map in (1) form an orthonormal family. For
$T\in S_2(H,K)$ we have $\langle T,\theta_{f_j,e_i}\rangle=\langle Te_i,f_j\rangle$. If all these numbers are $0$, then $T=0$. So the family is an orthonormal basis by
{prf:ref}`thm-orthonormal-basis-characterisation`(3). The finite linear combinations of the $\theta_{f_j,e_i}$ have finite rank.
:::

:::{prf:theorem} Integral operators with square-integrable kernels
:label: thm-hilbert-schmidt-integral-operators

Let $(X,\mu)$ and $(Y,\nu)$ be $\sigma$-finite measure spaces, and let the function spaces below have scalars in $\mathbb{F}$.

1. Let $k\in L^2(\mu\otimes\nu)$. For $f\in L^2(\nu)$ the integral
$$
(T_kf)(x)=\int_Yk(x,y)f(y)\,d\nu(y)
$$
   converges absolutely for almost every $x\in X$. It defines a Hilbert–Schmidt operator $T_k\colon L^2(\nu)\to L^2(\mu)$ with
   $\|T_k\|_2=\|k\|_{L^2(\mu\otimes\nu)}$.
1. The map $k\mapsto T_k$ is a linear isometry of $L^2(\mu\otimes\nu)$ onto $S_2(L^2(\nu),L^2(\mu))$. So an operator from $L^2(\nu)$ to $L^2(\mu)$
   is a Hilbert–Schmidt operator if and only if it is the integral operator of a kernel in $L^2(\mu\otimes\nu)$, and this kernel is unique up to equality
   almost everywhere.
:::

:::{prf:proof}
By {prf:ref}`thm-tonelli`, $\int_X\int_Y|k(x,y)|^2\,d\nu(y)\,d\mu(x)=\|k\|^2$. So $k(x,\cdot)\in L^2(\nu)$ for almost every $x$, and by the Cauchy–Schwarz inequality the integral
converges absolutely with
$$
|(T_kf)(x)|^2\leq\|f\|^2\int_Y|k(x,y)|^2\,d\nu(y).
$$
The function $T_kf$ is measurable: on a set $A\times Y$ with $\mu(A)<\infty$ the function $(x,y)\mapsto k(x,y)f(y)$ is integrable, so {prf:ref}`thm-fubini` applies, and $X$ is a
countable union of such sets $A$. Integration over $X$ gives $\|T_kf\|\leq\|k\|\,\|f\|$. So $T_k$ is an operator, and it depends linearly on $k$.

We show that $T_k=0$ implies $k=0$. Let $A\subseteq X$ and $B\subseteq Y$ be measurable sets of finite measure. For measurable $A'\subseteq A$ and $B'\subseteq B$, {prf:ref}`thm-fubini`
gives
$$
\int_{A'\times B'}k\,d(\mu\otimes\nu)=\int_{A'}T_k1_{B'}\,d\mu=0.
$$
The function $k$ is integrable on $A\times B$, and $A\times B$ is itself one of the sets $A'\times B'$. So the measurable sets $E\subseteq A\times B$ with
$\int_Ek\,d(\mu\otimes\nu)=0$ form a Dynkin system on $A\times B$ that contains the $\pi$-system of the sets $A'\times B'$. By {prf:ref}`thm-pi-lambda` it contains all measurable subsets of $A\times B$, and so $k=0$ almost everywhere on $A\times B$. Since
$X\times Y$ is a countable union of such sets, $k=0$.

Now let $(e_i)_{i\in I}$ and $(f_j)_{j\in J}$ be orthonormal bases of $L^2(\nu)$ and $L^2(\mu)$, and let $k_{ij}(x,y)=f_j(x)\overline{e_i(y)}$. By
{prf:ref}`thm-fubini` these functions form an orthonormal family in $L^2(\mu\otimes\nu)$, and
$$
\langle k,k_{ij}\rangle=\int_X\int_Yk(x,y)e_i(y)\overline{f_j(x)}\,d\nu(y)\,d\mu(x)=\langle T_ke_i,f_j\rangle.
$$
If $k$ is orthogonal to all $k_{ij}$, then $T_ke_i=0$ for all $i$, so $T_k=0$ and $k=0$. Hence $(k_{ij})$ is an orthonormal basis of $L^2(\mu\otimes\nu)$ by
{prf:ref}`thm-orthonormal-basis-characterisation`(3). By Parseval's identity
$$
\|k\|^2=\sum_{i,j}|\langle k,k_{ij}\rangle|^2=\sum_{i,j}|\langle T_ke_i,f_j\rangle|^2=\sum_i\|T_ke_i\|^2=\|T_k\|_2^2.
$$
This proves (1). The map in (2) is a linear isometry. Its range is closed, since $L^2(\mu\otimes\nu)$ is complete. It contains $T_{k_{ij}}=\theta_{f_j,e_i}$ for all $i$ and
$j$, and so it is $S_2(L^2(\nu),L^2(\mu))$ by {prf:ref}`thm-hilbert-schmidt-hilbert-space`(3).
:::

:::{prf:example} Diagonal operators and the Volterra operator
:label: ex-hilbert-schmidt-operators

1. Let $d=(d_n)_{n\geq1}$ be a bounded sequence in $\mathbb{F}$. The diagonal operator $D_d\in B(\ell^2)$, $D_dx=(d_nx_n)$, satisfies
   $\|D_d\|_2^2=\sum_n|d_n|^2$. So it is a Hilbert–Schmidt operator if and only if $d\in\ell^2$. For instance, $d_n=1/n$ gives a Hilbert–Schmidt operator, while
   $d_n=n^{-1/2}$ gives a compact operator that is not a Hilbert–Schmidt operator.
1. The Volterra operator $V\in B(L^2[0,1])$, $(Vf)(x)=\int_0^xf(y)\,dy$, is a Hilbert–Schmidt operator with $\|V\|_2=1/\sqrt2$.
:::

:::{prf:proof}
(1) For the unit vectors $e_n$ of $\ell^2$ we have $\|D_de_n\|=|d_n|$. If $d_n=n^{-1/2}$, then the singular values $s_n(D_d)=n^{-1/2}$ ({prf:ref}`ex-approximation-numbers-diagonal`) tend to $0$, so $D_d$ is
compact by {prf:ref}`prop-approximation-numbers-compact`.

(2) The operator $V$ has the kernel $k(x,y)=1$ for $y<x$ and $k(x,y)=0$ for $y\geq x$. By {prf:ref}`thm-hilbert-schmidt-integral-operators`, $\|V\|_2^2$ is the area $\frac12$ of
the triangle $\{(x,y):0\leq y<x\leq1\}$.
:::

% history

These operators go back to the integral equations with square-integrable kernels. Erhard Schmidt
proved in 1907 for a continuous symmetric kernel that the sum of the squares of its eigenvalues is
at most the integral of the square of the kernel (Section 5 of {cite}`Stewart1993`); with the
convention of that paper the eigenvalues are the reciprocals of ours. The theory of ideals of
operators on a Hilbert space, to which the Hilbert–Schmidt class belongs, goes back to von Neumann
and his students Calkin and Schatten (1.21, p. 447 of {cite}`DiestelJarchowPietsch2001`).

Weidmann defines Hilbert–Schmidt operators between two Hilbert spaces, real or complex, by the sum
over an orthonormal basis, and proves the theorem on integral operators for measurable subsets of
$\mathbb{R}^n$, with a remark on general measure spaces (Section 6.2 of {cite}`Weidmann1980`).
Reed and Simon treat them as the analogue of a space of square-summable sequences and derive their
properties from the trace (Section VI.6 of {cite}`ReedSimon1980`). The proof of
{prf:ref}`thm-hilbert-schmidt-integral-operators` given here does not need separable function
spaces.

% formalisation-note

The links on this page point to Tau Ceti, by the Tau Ceti contributors: to the directory `TauCeti/Analysis/InnerProductSpace/HilbertSchmidt`, to the file
`HilbertSchmidt.lean` of the directory `TauCeti/Analysis/OperatorIdeal/ApproximationNumber`, and, for integral operators, to the directory
`TauCeti/MeasureTheory/Function/Lp/Operator/Integral`. There the sum $\sum_i\|Te_i\|^2$ is called the Hilbert–Schmidt energy and has values in $[0,\infty]$. The norm
`hilbertSchmidtNorm` is a real number, and it is $0$ by convention if the energy is infinite.
