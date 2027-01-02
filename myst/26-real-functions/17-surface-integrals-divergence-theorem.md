(sec-surface-integrals-divergence-theorem)=
# Surface integrals and the divergence theorem

The flux of a vector field through the boundary of a bounded region is equal to the integral of the divergence of the field over the region. For a surface
in space that is bounded by a curve, the flux of the curl through the surface is equal to the integral of the field along the curve. These theorems extend
the fundamental theorem of calculus to several variables.

This page contains, as its main results, the divergence theorem ({prf:ref}`thm-divergence-theorem`), Green's theorem in the plane
({prf:ref}`thm-green-theorem-in-the-plane`), and Stokes' theorem for surfaces in $\mathbb{R}^3$ ({prf:ref}`thm-stokes-theorem-for-surfaces`).

The first part treats surfaces with boundary ({prf:ref}`def-surface-with-boundary` and {prf:ref}`lem-changes-of-charts`), integrals over surfaces
({prf:ref}`prop-surface-integrals-in-charts` and {prf:ref}`prop-integrals-over-level-surfaces`), and unit normal fields
({prf:ref}`def-unit-normal-field-and-flux` and {prf:ref}`prop-unit-normal-fields`). From the divergence theorem we get Green's identities
({prf:ref}`cor-green-identities`) and Gauss's law ({prf:ref}`cor-gauss-law-for-the-flux`). Stokes' theorem needs an orientation of the boundary
({prf:ref}`prop-orientation-of-the-boundary`). At the end there are the interpretation of divergence and curl as densities
({prf:ref}`prop-divergence-and-curl-as-densities`) and examples ({prf:ref}`ex-surface-integrals`).

**Conventions.** On this page $1\leq k\leq n$ are integers, and $r$ is an integer with $r\geq1$ or $r=\infty$. The norm $|x|$ and the scalar product
$\langle x,y\rangle$ are the Euclidean ones, $B(x,\varrho)$ is the open ball with centre $x$ and radius $\varrho$, and $\omega_n$ is the measure of
$B(0,1)$. We write $dx$ for integration with respect to Lebesgue measure $\lambda_n$, and $\sigma_k$ is the normalised Hausdorff measure of dimension $k$ on
$\mathbb{R}^n$ ({prf:ref}`def-normalised-hausdorff-measure`). The Jacobian $J\varphi$ of a map $\varphi$ is that of
{prf:ref}`def-jacobian-of-a-lipschitz-map`. A *vector field* on a set $A\subseteq\mathbb{R}^n$ is a map $A\to\mathbb{R}^n$. The
*divergence* of a differentiable vector field $F=(F_1,\dots,F_n)$ is $\operatorname{div}F=\partial_1F_1+\dots+\partial_nF_n$, and
$\Delta u=\operatorname{div}\nabla u$ for a function $u$ of class $C^2$. For
$x,y\in\mathbb{R}^3$ the vector $x\times y$ is the vector product of {prf:ref}`ex-cross-product`. For an open set $D\subseteq\mathbb{R}^n$ the
set $\partial D$ is the topological boundary. For a surface $M$ the set $\partial M$ has the different meaning of {prf:ref}`def-surface-with-boundary`.
Lipschitz domains, and open sets with a boundary of class $C^1$, are those of {prf:ref}`def-lipschitz-domain` and {prf:ref}`ex-lipschitz-domains`(3).

(sec-surface-integrals-surfaces)=
## Surfaces and integrals over surfaces

:::{prf:definition} Surface with boundary, chart
:label: def-surface-with-boundary

Let $M$ be a nonempty subset of $\mathbb{R}^n$.

1. A *chart* of $M$ of dimension $k$ and class $C^r$ consists of open sets $W\subseteq\mathbb{R}^k$ and $V\subseteq\mathbb{R}^n$ and an injective map
   $\varphi\colon W\to V$ of class $C^r$ such that $D\varphi(u)$ is injective for every $u\in W$, the inverse map $\varphi^{-1}\colon\varphi(W)\to W$ is continuous, and

   $$
   M\cap V=\varphi(W^+),\qquad\text{where}\quad W^+=W\quad\text{or}\quad W^+=\{u\in W:u_k\geq0\} .
   $$

   In the first case $\varphi$ is an *interior chart*, and in the second case it is a *boundary chart*. The set $W^+$ is the *domain* of the chart.
1. The set $M$ is a *surface* of dimension $k$ and class $C^r$ if every point of $M$ belongs to $\varphi(W^+)$ for a chart $\varphi$ of $M$ of
   dimension $k$ and class $C^r$ with the domain $W^+$. A *boundary point* of $M$ is a point $\varphi(u)$, where $\varphi$ is a boundary chart, $u\in W$, and $u_k=0$. The set of the
   boundary points is denoted by $\partial M$. If it is empty, then $M$ is a surface *without boundary*.
:::

If $\varphi\colon W\to V$ is a chart of $M$ and $W_1\subseteq W$ is open, then the restriction of $\varphi$ to $W_1$ is a chart of $M$ too. For $\varphi(W_1)$ is open in
$\varphi(W)$, so $\varphi(W_1)=\varphi(W)\cap V_1$ for an open set $V_1\subseteq V$, and $M\cap V_1=\varphi(W^+\cap W_1)$.

:::{prf:lemma} Changes of charts
:label: lem-changes-of-charts

Let $M\subseteq\mathbb{R}^n$ be a surface of dimension $k$ and class $C^r$.

1. Let $\varphi\colon W\to V$ be a chart of $M$, and let $u_0\in W$. There are an open neighbourhood $O$ of $\varphi(u_0)$ in $\mathbb{R}^n$ and a map
   $\theta\colon O\to\mathbb{R}^k$ of class $C^r$ with $\theta(\varphi(u))=u$ for all $u\in W$ with $\varphi(u)\in O$.
1. Let $\varphi\colon W\to V$ and $\psi\colon W'\to V'$ be charts of $M$ with the domains $W^+$ and $W'^+$, and let $u_0\in W^+$ and $w_0\in W'^+$ be points with
   $\varphi(u_0)=\psi(w_0)$. There are an open neighbourhood $N\subseteq W$ of $u_0$ and a map $\chi\colon N\to W'$ of class $C^r$ such that $\chi(u_0)=w_0$, the derivative $D\chi(u)$ is invertible for all $u\in N$, and

   $$
   \chi(u)\in W'^+\quad\text{and}\quad\varphi(u)=\psi(\chi(u))\qquad\text{for all }u\in N\cap W^+ .
   $$

   Moreover, $D\varphi(u)=D\psi(\chi(u))\circ D\chi(u)$ for all $u\in N\cap W^+$.
1. In the situation of (2), if $\varphi$ is a boundary chart and the last coordinate of $u_0$ is $0$, then $\psi$ is a boundary chart and the last coordinate of $w_0$ is $0$. In this case
   $\partial_i\chi_k(u_0)=0$ for $i<k$, and $\partial_k\chi_k(u_0)>0$.
1. For a point $p=\varphi(u)$ of $M$, where $\varphi$ is a chart of $M$ and $u\in W^+$, the space $T_pM=D\varphi(u)(\mathbb{R}^k)$ does not depend on the chart. It is the
   *tangent space* of $M$ at $p$. If $k\geq2$ and $\partial M\neq\varnothing$, then $\partial M$ is a surface of dimension $k-1$ and class $C^r$ without boundary. For a boundary chart $\varphi$ of $M$
   that has points with $u_k=0$ in its domain, the map $u'\mapsto\varphi(u',0)$ is a chart of $\partial M$ on the set of all $u'\in\mathbb{R}^{k-1}$ with $(u',0)\in W$.
:::

:::{prf:proof}
(1) Let $v_{k+1},\dots,v_n$ be a basis of the orthogonal complement of the image of $D\varphi(u_0)$. The map

$$
\Phi\colon W\times\mathbb{R}^{n-k}\to\mathbb{R}^n,\qquad\Phi(u,s)=\varphi(u)+s_1v_{k+1}+\dots+s_{n-k}v_n ,
$$

is of class $C^r$, and its derivative at $(u_0,0)$ is invertible. By {prf:ref}`thm-inverse-function` it maps an open neighbourhood $O_1$ of $(u_0,0)$ bijectively onto an open neighbourhood $O$ of
$\varphi(u_0)$, and the inverse map $G$ from $O$ to $O_1$ is of class $C^r$. Since $\varphi^{-1}$ is continuous, we can replace $O$ by a smaller neighbourhood such that $(u,0)\in O_1$ for all $u\in W$ with $\varphi(u)\in O$. For
these $u$ we have $G(\varphi(u))=(u,0)$. So we can take for $\theta(x)$ the first $k$ coordinates of $G(x)$.

(2) Let $O$ and $\theta$ be as in (1) for the chart $\psi$ and the point $w_0$. Let $N$ be the set of all $u\in W$ with $\varphi(u)\in O\cap V'$ and $\theta(\varphi(u))\in W'$, and let
$\chi=\theta\circ\varphi$ on $N$. Then $N$ is an open neighbourhood of $u_0$, and $\chi$ is of class $C^r$ with $\chi(u_0)=w_0$. Let $u\in N\cap W^+$. Then $\varphi(u)\in M\cap V'$, so $\varphi(u)=\psi(w)$ for a point $w\in W'^+$. As $\psi(w)\in O$, we get
$w=\theta(\psi(w))=\chi(u)$. So $\chi(u)\in W'^+$ and $\varphi(u)=\psi(\chi(u))$.

The maps $\varphi$ and $\psi\circ\chi$ are differentiable on $N$, and they agree on $N\cap W^+$. Let $u\in N\cap W^+$, and let $v\in\mathbb{R}^k$ be a vector with $v_k>0$. Then $u+tv\in N\cap W^+$ for all sufficiently small $t\geq0$. So the
derivatives of the two maps at $u$ have the same value at $v$. The vectors $v$ with $v_k>0$ span $\mathbb{R}^k$, so the derivatives are equal. This is the last claim of (2). Since $D\varphi(u_0)$ is injective, $D\chi(u_0)$ is
injective, and hence invertible. We can make $N$ so small that $D\chi(u)$ is invertible for all $u\in N$, because the determinant of $D\chi(u)$ is a continuous function of $u$.

(3) Suppose that the claim about $w_0$ is false. Then $W'^+$ contains a neighbourhood of $w_0$ in $\mathbb{R}^k$. We apply (2) with the charts in the other order. By {prf:ref}`thm-inverse-function` the map that we get takes this neighbourhood to a set that contains a neighbourhood
of $u_0$ in $\mathbb{R}^k$, and by (2) this set is contained in $W^+$ if the neighbourhood is small. This is a contradiction, because $W^+$ contains no point with $u_k<0$. So the first claim is true.

The first claim also holds for every point $u\in N\cap W^+$ with $u_k=0$ and the point $\chi(u)$, so $\chi_k(u)=0$ for these $u$. For the other points $u\in N\cap W^+$ we have $\chi_k(u)\geq0$. So $\partial_i\chi_k(u_0)=0$ for $i<k$, and $\partial_k\chi_k(u_0)\geq0$. The last number is not $0$, since $D\chi(u_0)$ is
invertible.

(4) The first claim follows from the equation $D\varphi(u)=D\psi(\chi(u))\circ D\chi(u)$ in (2). Let $\varphi$ be a boundary chart of $M$ with points $(u',0)$ in its domain. By (3) a point $\varphi(u)$ with $u\in W^+$ belongs to $\partial M$ if and only if $u_k=0$. So $\partial M\cap V$ is
the image of the map $u'\mapsto\varphi(u',0)$. This map is of class $C^r$ and injective, its derivatives are injective, and its inverse map is continuous. So it is a chart of $\partial M$, and every point of $\partial M$ belongs to the image of such a chart. These charts are interior charts of $\partial M$. By (3) for the surface $\partial M$ it follows that $\partial M$ has no boundary points.
:::

The integral of a function $g$ over a surface $M$ of dimension $k$ is its integral over $M$ with respect to the measure $\sigma_k$. It is called a *surface integral*. The definition uses no charts, and the next proposition computes the integral in a chart.

:::{prf:proposition} Surface integrals in charts
:label: prop-surface-integrals-in-charts

Let $M\subseteq\mathbb{R}^n$ be a surface of dimension $k$ and class $C^1$, and let $\varphi\colon W\to V$ be a chart of $M$ with the domain $W^+$.

1. Let $B\subseteq W^+$ be a Borel set, and let $g\colon M\to[0,\infty]$ be a Borel function. Then $\varphi(B)$ is a Borel set, and

   $$
   \begin{aligned}
   \int_{\varphi(B)}g\,d\sigma_k&=\int_Bg(\varphi(u))\,J\varphi(u)\,du ,\\
   J\varphi(u)&=\sqrt{\det\big(\langle\partial_i\varphi(u),\partial_j\varphi(u)\rangle\big)_{1\leq i,j\leq k}}>0 .
   \end{aligned}
   $$

   The same is true for a Borel function $g\colon M\to\mathbb{C}$ if one of the two functions under the integrals is integrable, and then the other one is integrable too. For $k=1$ we have $J\varphi=|\varphi'|$, and for $k=2$ and $n=3$ we have
   $J\varphi=|\partial_1\varphi\times\partial_2\varphi|$.
1. If $\psi$ and $\chi$ are as in {prf:ref}`lem-changes-of-charts`(2), then $J\varphi(u)=J\psi(\chi(u))\,|\det D\chi(u)|$ for all $u\in N\cap W^+$.
1. The set $M$ is a Borel set, and $\sigma_k(K)<\infty$ for every compact set $K\subseteq M$. We have $\sigma_k(\partial M)=0$, and $\sigma_k(M\cap U)>0$ for every open set $U\subseteq\mathbb{R}^n$ that meets $M$.
:::

:::{prf:proof}
(1) The set $W$ is a countable union of compact sets, and so is $\varphi(W)$. So $\varphi(W)$ is a Borel set. The set $\varphi(B)$ is a Borel subset of $\varphi(W)$, because $\varphi^{-1}$ is continuous. A map of class $C^1$ is locally Lipschitz by
{prf:ref}`thm-mean-value-inequality-normed`. The formula for $g\geq0$ is {prf:ref}`thm-change-of-variables-area-formula`(2) for the injective map $\varphi$ and for the function that is $g$ on $\varphi(B)$ and $0$ elsewhere. The formula for functions with complex values follows, if we apply it first to
$|g|$ and then to the positive and negative parts of the real part and of the imaginary part of $g$. The derivative $L=D\varphi(u)$ is injective, so $\langle L^*Lv,v\rangle=|Lv|^2>0$ for $v\neq0$, and $\det(L^*L)>0$. The formulas for $k=1$ and $k=2$ are in {prf:ref}`prop-properties-of-jacobians`(5).

(2) This follows from $D\varphi(u)=D\psi(\chi(u))\circ D\chi(u)$ and {prf:ref}`prop-properties-of-jacobians`(1).

(3) By {prf:ref}`thm-second-countable-lindelof` countably many of the open sets $V$ of the charts $\varphi\colon W\to V$ of $M$ cover $M$. So $M$ is the union of countably many sets $M\cap V=\varphi(W^+)$, which are Borel sets by (1). Every point of $M$ has a neighbourhood in $M$ of the form $\varphi(C)$ with a compact set $C\subseteq W^+$. By (1) the measure of $\varphi(C)$ is the integral of the continuous function $J\varphi$ over $C$, which is finite. A compact subset of $M$ is covered by finitely
many of these neighbourhoods. By {prf:ref}`lem-changes-of-charts`(3) the set $\partial M$ is covered by the countably many sets $\varphi(\{u\in W:u_k=0\})$, where $\varphi$ is one of the boundary charts that we have chosen, and by (1) their measure is $0$. If $U$ meets $M$, then there is a chart $\varphi$ of $M$ such that the set
$\{u\in W^+:\varphi(u)\in U\}$ is not empty. This set is open in $W^+$, so it has positive Lebesgue measure. The measure of its image is positive by (1), because $J\varphi>0$.
:::

:::{prf:proposition} Level surfaces
:label: prop-integrals-over-level-surfaces

Let $n\geq2$, let $V\subseteq\mathbb{R}^n$ be open, and let $f\colon V\to\mathbb{R}$ be a function of class $C^r$. Suppose that $M=\{x\in V:f(x)=0\}$ is not empty and that $\nabla f(x)\neq0$ for all $x\in M$.

1. The set $M$ is a surface of dimension $n-1$ and class $C^r$ without boundary. For $p\in M$ the tangent space $T_pM$ is the orthogonal complement of $\nabla f(p)$. So $\pm\nabla f(p)/|\nabla f(p)|$ are the only unit vectors that are orthogonal to $T_pM$.
1. Let $p=(p',p_n)$ be a point of $M$ with $\partial_nf(p)\neq0$. There are an open neighbourhood $U$ of $p'$ in $\mathbb{R}^{n-1}$, an open interval $I$ with $p_n\in I$ and $U\times I\subseteq V$, and a function $g\colon U\to I$ of class $C^r$ such that $M\cap(U\times I)$ is the graph of $g$. For all Borel functions
   $h\colon M\cap(U\times I)\to[0,\infty]$ we have

   $$
   \int_{M\cap(U\times I)}h\,d\sigma_{n-1}=\int_Uh(x',g(x'))\,\frac{|\nabla f(x',g(x'))|}{|\partial_nf(x',g(x'))|}\,dx' .
   $$
:::

:::{prf:proof}
(2) The function $g$ exists by {prf:ref}`thm-implicit-function`. By the continuity of $g$ and $\partial_nf$ we can choose $U$ and $I$ such that $I$ is an interval and $\partial_nf\neq0$ on $U\times I$. The map $\varphi(x')=(x',g(x'))$ from $U$ to $U\times I$ is a chart of $M$ of class $C^r$. By {prf:ref}`prop-properties-of-jacobians`(5) we have
$J\varphi=\sqrt{1+|\nabla g|^2}$. The derivatives of the function $f(x',g(x'))=0$ are $\partial_if+\partial_nf\cdot\partial_ig=0$ for $i<n$, where $f$ is taken at the point $(x',g(x'))$. So

$$
1+|\nabla g(x')|^2=\frac{(\partial_nf)^2+\sum_{i<n}(\partial_if)^2}{(\partial_nf)^2}=\frac{|\nabla f(x',g(x'))|^2}{(\partial_nf(x',g(x')))^2} ,
$$

and the formula is {prf:ref}`prop-surface-integrals-in-charts`(1).

(1) At every point of $M$ one of the partial derivatives of $f$ is not $0$. So (2), after a permutation of the coordinates, gives interior charts of $M$ that cover $M$. By {prf:ref}`lem-changes-of-charts`(3) there are no boundary points. If $\varphi$ is a chart of $M$, then $f\circ\varphi=0$, and so $\langle\nabla f(\varphi(u)),D\varphi(u)v\rangle=0$ for all $v\in\mathbb{R}^{n-1}$. So $T_pM$ is
contained in the orthogonal complement of $\nabla f(p)$, and both spaces have the dimension $n-1$.
:::

:::{prf:definition} Unit normal field, flux
:label: def-unit-normal-field-and-flux

Let $n\geq2$, and let $M\subseteq\mathbb{R}^n$ be a surface of dimension $n-1$ and class $C^1$.

1. A *unit normal field* of $M$ is a continuous map $\nu\colon M\to\mathbb{R}^n$ such that for every $p\in M$ the vector $\nu(p)$ has the length $1$ and is orthogonal to $T_pM$. The surface $M$ is *orientable* if it has a unit normal field, and it is *oriented* if one is chosen.
1. Let $\nu$ be a unit normal field of $M$, and let $F$ be a Borel vector field on $M$ such that $\langle F,\nu\rangle$ is integrable with respect to $\sigma_{n-1}$. The *flux* of $F$ through $M$ in the direction $\nu$ is the number

   $$
   \int_M\langle F,\nu\rangle\,d\sigma_{n-1} .
   $$

1. Let $n=3$, and let $\nu$ be a unit normal field of $M$. A chart $\varphi\colon W\to V$ of $M$ with the domain $W^+$ is *positive* for $\nu$ if
   $\partial_1\varphi(u)\times\partial_2\varphi(u)=|\partial_1\varphi(u)\times\partial_2\varphi(u)|\,\nu(\varphi(u))$ for all $u\in W^+$.
:::

:::{prf:proposition} Unit normal fields
:label: prop-unit-normal-fields

In (2) and (3) let $n\geq2$ be an integer.

1. Let $M\subseteq\mathbb{R}^3$ be a surface of dimension $2$ and class $C^1$ with a unit normal field $\nu$. Every point of $M$ belongs to $\varphi(W^+)$ for a chart $\varphi$ of $M$ that is positive for $\nu$, with the domain $W^+$. If $M$ is of class $C^r$, then the chart can be chosen of class $C^r$. If $\varphi$ is a positive chart, $B\subseteq W^+$ is a Borel set, and $F$ is a bounded Borel vector field on $M$ that is $0$ outside a compact subset of $M$, then

   $$
   \int_{\varphi(B)}\langle F,\nu\rangle\,d\sigma_2=\int_B\langle F(\varphi(u)),\,\partial_1\varphi(u)\times\partial_2\varphi(u)\rangle\,du .
   $$

1. Let $D\subseteq\mathbb{R}^n$ and $V\subseteq\mathbb{R}^n$ be open sets, and let $f\colon V\to\mathbb{R}$ be a function of class $C^1$ without zeros of the gradient such that $D\cap V=\{x\in V:f(x)<0\}$. Then $\partial D\cap V=\{x\in V:f(x)=0\}$. For $p\in\partial D\cap V$ let $\nu(p)=\nabla f(p)/|\nabla f(p)|$. This is the only unit vector $e$ that is orthogonal to the tangent space of the surface
   $\partial D\cap V$ at $p$ and has the property that $p-te\in D$ and $p+te\notin\overline D$ for all sufficiently small $t>0$. If $D$ is a Lipschitz domain, then $\nu$ is equal to the outward unit normal of $D$ in {prf:ref}`def-surface-measure` at almost every point of $\partial D\cap V$ with respect to $\sigma_{n-1}$.
1. Let $D\subseteq\mathbb{R}^n$ be an open set with a boundary of class $C^1$ and with $\partial D\neq\varnothing$. Then $\partial D$ is a surface of dimension $n-1$ and class $C^1$ without boundary. Every point of $\partial D$ has a neighbourhood $V$ with a function $f$ as in (2). So the vectors $\nu(p)$ of (2) form a unit normal field of $\partial D$, which is called the *outward unit normal field* of $D$.
:::

:::{prf:proof}
(1) Let $\varphi\colon W\to V$ be a chart of $M$, let $u_0\in W^+$, and suppose that $W$ is a ball with the centre $u_0$. Then $W^+$ is convex. The vector $a(u)=\partial_1\varphi(u)\times\partial_2\varphi(u)$ is not $0$, and it is orthogonal to $T_{\varphi(u)}M$. So $a(u)=c(u)\,\nu(\varphi(u))$ for $u\in W^+$ with $c(u)=\langle a(u),\nu(\varphi(u))\rangle\neq0$. The
function $c$ is continuous on $W^+$, so it has a constant sign. If $c<0$, we take the chart $(u_1,u_2)\mapsto\varphi(-u_1,u_2)$ in the place of $\varphi$. For this chart $a(u)$ is replaced by $-a(-u_1,u_2)$. So one of the two charts is positive. It has the same class as the given chart. The formula follows from {prf:ref}`prop-surface-integrals-in-charts`(1), because
$J\varphi\cdot(\nu\circ\varphi)=\partial_1\varphi\times\partial_2\varphi$ on $W^+$. The function $\langle F,\nu\rangle$ is integrable, since it is bounded and is $0$ outside a compact subset of $M$, which has finite measure.

(2) Let $p\in\partial D\cap V$. Then $p\notin D$, so $f(p)\geq0$, and $p$ is a limit of points of $D$, so $f(p)\leq0$. Conversely, let $p\in V$ and $f(p)=0$. The derivative of $f(p+te)$ at $t=0$ is $|\nabla f(p)|>0$ for $e=\nu(p)$. So $f(p-te)<0$ and $f(p+te)>0$ for all sufficiently small $t>0$. Hence $p\in\partial D$, and $e$ has the property in the statement, because $f\leq0$ on
$\overline D\cap V$. By {prf:ref}`prop-integrals-over-level-surfaces`(1) the vectors $\pm\nu(p)$ are the only unit vectors orthogonal to the tangent space, and $-\nu(p)$ does not have the property.

Let $D$ be a Lipschitz domain, and let $T(x)=Ax+b$, $\gamma$, $r$, and $h$ form a Lipschitz chart of $D$ ({prf:ref}`def-lipschitz-domain`). For $|x'|<r$ let $\tau(x')=T(x',\gamma(x'))$. By {prf:ref}`prop-surface-measure`(1) the outward unit normal of {prf:ref}`def-surface-measure` is

$$
\frac{A(\nabla\gamma(x'),-1)}{\sqrt{1+|\nabla\gamma(x')|^2}}
$$

at the point $\tau(x')$, for almost every $x'$. By {prf:ref}`thm-pointwise-and-weak-gradient` we can take for $\nabla\gamma(x')$ the gradient of $\gamma$ at $x'$, which exists for almost every $x'$. Let $x'$ be such a point with $\tau(x')\in V$, and let $w=A^{-1}\nabla f(\tau(x'))$. We have $f(\tau(y'))=0$ for all $y'$ near $x'$. So
$\langle w,(v,\langle\nabla\gamma(x'),v\rangle)\rangle=0$ for all $v\in\mathbb{R}^{n-1}$, and therefore $w=-w_n\,(\nabla\gamma(x'),-1)$. The points $T(x',\gamma(x')+t)$ belong to $D$ for small $t>0$, so $f$ is negative there, and $w_n\leq0$. Since $w\neq0$, we get $w_n<0$. So the two unit vectors are equal. The set of the exceptional points $\tau(x')$ has the measure $0$ by
{prf:ref}`prop-surface-measure`(1) and {prf:ref}`cor-surface-measure-is-hausdorff-measure`(1), and $\partial D$ is covered by the cylinders of countably many charts ({prf:ref}`thm-second-countable-lindelof`).

(3) Let $T$, $\gamma$, $r$, and $h$ be as in {prf:ref}`ex-lipschitz-domains`(3) for a point of $\partial D$. The function

$$
f(x)=\gamma(y')-y_n,\qquad y=T^{-1}(x),
$$

on the open set $V=\{T(y):|y'|<r,\ |y_n|<h\}$ is of class $C^1$, its gradient is not $0$, and $D\cap V=\{f<0\}$. So (2) and {prf:ref}`prop-integrals-over-level-surfaces`(1) show that $\partial D$ is a surface without boundary. The vector $\nu(p)$ does not depend on $V$ and $f$, since it is determined by the property in (2). It is a continuous function of $p$ by its formula.
:::

(sec-surface-integrals-divergence)=
## The divergence theorem

:::{prf:theorem} Divergence theorem
:label: thm-divergence-theorem

Let $n\geq2$, and let $D\subseteq\mathbb{R}^n$ be a bounded Lipschitz domain, for example a bounded open set with a boundary of class $C^1$, or a bounded convex open set. Let $\nu$ be the outward unit normal of $D$. Let $F\colon\overline D\to\mathbb{R}^n$ be a continuous vector field that is of class $C^1$ in $D$, and suppose that its partial derivatives are integrable on $D$. Then

$$
\int_D\operatorname{div}F\,dx=\int_{\partial D}\langle F,\nu\rangle\,d\sigma_{n-1} .
$$
:::

:::{prf:proof}
The sets that are named as examples are Lipschitz domains by {prf:ref}`ex-lipschitz-domains`. Let $1\leq i\leq n$. The function $F_i$ is bounded on $D$, and its gradient is integrable. By {prf:ref}`prop-weak-derivative-properties`(2) the gradient is the weak gradient, so $F_i\in W^{1,1}(D)$. The trace of $F_i$ is the restriction of $F_i$ to $\partial D$, by {prf:ref}`prop-trace-properties`(1).
By {prf:ref}`lem-smooth-partition-of-unity` there is a test function $\zeta$ on $\mathbb{R}^n$ that is $1$ on a neighbourhood of $\overline D$. {prf:ref}`thm-green-formula-traces` for $u=F_i$ and this test function says that

$$
0=\int_DF_i\,\partial_i\zeta\,dx=-\int_D\partial_iF_i\,dx+\int_{\partial D}F_i\,\nu_i\,d\sigma ,
$$

where $\sigma$ is the surface measure of $\partial D$. By {prf:ref}`cor-surface-measure-is-hausdorff-measure`(1) this measure is the restriction of $\sigma_{n-1}$. The sum over $i$ is the claim.
:::

For boxes there is a theorem with weaker assumptions on the derivative ({prf:ref}`thm-divergence-theorem-on-boxes`). The formula of integration by parts, for two functions, is part of {prf:ref}`thm-green-formula-traces`.

:::{prf:corollary} Green's identities
:label: cor-green-identities

Let $D$ and $\nu$ be as in {prf:ref}`thm-divergence-theorem`. Let $u$ and $v$ be real continuous functions on $\overline D$ that are of class $C^2$ in $D$. Suppose that their first partial derivatives extend to continuous functions on $\overline D$ and that their second partial derivatives are integrable on $D$. We write $\partial_\nu u=\langle\nabla u,\nu\rangle$ on $\partial D$, with the extended gradient. Then the following hold.

1. (First identity) We have

   $$
   \int_D\big(u\,\Delta v+\langle\nabla u,\nabla v\rangle\big)\,dx=\int_{\partial D}u\,\partial_\nu v\,d\sigma_{n-1} .
   $$

   In particular $\int_D\Delta v\,dx=\int_{\partial D}\partial_\nu v\,d\sigma_{n-1}$.
1. (Second identity) We have

   $$
   \int_D(u\,\Delta v-v\,\Delta u)\,dx=\int_{\partial D}(u\,\partial_\nu v-v\,\partial_\nu u)\,d\sigma_{n-1} .
   $$
:::

:::{prf:proof}
(1) The vector field $F=u\nabla v$ is continuous on $\overline D$ and of class $C^1$ in $D$. Its partial derivatives are $\partial_iF_j=\partial_iu\,\partial_jv+u\,\partial_i\partial_jv$. They are integrable, because $u$ and the first derivatives of $u$ and $v$ are bounded. The divergence of $F$ is $\langle\nabla u,\nabla v\rangle+u\,\Delta v$, so the first formula is {prf:ref}`thm-divergence-theorem`. For $u=1$ we get the second formula.

(2) We exchange $u$ and $v$ in (1) and take the difference.
:::

:::{prf:corollary} Gauss's law
:label: cor-gauss-law-for-the-flux

Let $n\geq2$, let $D\subseteq\mathbb{R}^n$ be a bounded Lipschitz domain with the outward unit normal $\nu$, and let $a\in\mathbb{R}^n\setminus\partial D$. Then

$$
\int_{\partial D}\frac{\langle x-a,\nu(x)\rangle}{|x-a|^n}\,d\sigma_{n-1}(x)=
\begin{cases}
n\,\omega_n&\text{if }a\in D,\\
0&\text{if }a\notin D.
\end{cases}
$$
:::

:::{prf:proof}
Let $E(x)=(x-a)/|x-a|^n$ for $x\neq a$. This vector field is of class $C^1$, and

$$
\operatorname{div}E(x)=\frac n{|x-a|^n}-\frac{n\,|x-a|^2}{|x-a|^{n+2}}=0 .
$$

If $a\notin D$, then $a\notin\overline D$, and the claim follows from {prf:ref}`thm-divergence-theorem` for $E$.

Let $a\in D$, and let $\varrho>0$ be such that the closed ball $K$ with centre $a$ and radius $\varrho$ is contained in $D$. Let $D'=D\setminus K$. The boundary of $D'$ is the union of the disjoint compact sets $\partial D$ and $\partial K$. Near the points of $\partial D$ the set $D'$ is equal to $D$, and near the points of $\partial K$ it is equal to the complement of $K$, which is a Lipschitz domain by
{prf:ref}`ex-lipschitz-domains`(2) and {prf:ref}`prop-lipschitz-domain-properties`(2). So $D'$ is a bounded Lipschitz domain. The outward unit normal of $D'$ is equal to $\nu$ almost everywhere on $\partial D$, because it is given by the same charts ({prf:ref}`prop-surface-measure`(1)). By {prf:ref}`prop-unit-normal-fields`(2) for the function $f(x)=\varrho^2-|x-a|^2$ it is equal to
$-(x-a)/\varrho$ almost everywhere on $\partial K$. {prf:ref}`thm-divergence-theorem` for $E$ and $D'$ gives

$$
\begin{aligned}
0&=\int_{\partial D}\langle E,\nu\rangle\,d\sigma_{n-1}-\int_{\partial K}\Big\langle\frac{x-a}{\varrho^n},\frac{x-a}\varrho\Big\rangle\,d\sigma_{n-1}(x)\\
&=\int_{\partial D}\langle E,\nu\rangle\,d\sigma_{n-1}-\varrho^{1-n}\,\sigma_{n-1}(\partial K) .
\end{aligned}
$$

By {prf:ref}`cor-surface-measure-is-hausdorff-measure`(2) we have $\sigma_{n-1}(\partial K)=n\,\omega_n\,\varrho^{n-1}$.
:::

:::{prf:theorem} Green's theorem in the plane
:label: thm-green-theorem-in-the-plane

Let $D\subseteq\mathbb{R}^2$ be a bounded Lipschitz domain with the outward unit normal $\nu=(\nu_1,\nu_2)$, and let $\tau=(-\nu_2,\nu_1)$. Let $P,Q\colon\overline D\to\mathbb{R}$ be continuous functions that are of class $C^1$ in $D$ with integrable partial derivatives.

1. We have

   $$
   \int_D(\partial_1Q-\partial_2P)\,dx=\int_{\partial D}\langle(P,Q),\tau\rangle\,d\sigma_1 .
   $$

1. Let $\gamma_j\colon[a_j,b_j]\to\partial D$ be paths, $1\leq j\leq m$, with the following two properties. For almost every $p\in\partial D$ with respect to $\sigma_1$ there is exactly one pair $(j,t)$ with $a_j\leq t\leq b_j$ and $\gamma_j(t)=p$. For every $j$ we have $\gamma_j'(t)=|\gamma_j'(t)|\,\tau(\gamma_j(t))$ for almost every $t\in[a_j,b_j]$. Then

   $$
   \int_D(\partial_1Q-\partial_2P)\,dx=\sum_{j=1}^m\int_{\gamma_j}(P\,dx_1+Q\,dx_2) .
   $$

1. For $\gamma_1,\dots,\gamma_m$ as in (2), the area of $D$ is

   $$
   \lambda_2(D)=\frac12\sum_{j=1}^m\int_{\gamma_j}(x_1\,dx_2-x_2\,dx_1) .
   $$
:::

The vector $\tau$ arises from $\nu$ by a rotation through a right angle counterclockwise. So a path as in (2) has the set $D$ on its left side.

:::{prf:proof}
(1) This is {prf:ref}`thm-divergence-theorem` for $F=(Q,-P)$, because $\langle F,\nu\rangle=Q\nu_1-P\nu_2=\langle(P,Q),\tau\rangle$.

(2) Let $I_j$ be the set of the points of $(a_j,b_j)$ at which $\gamma_j$ is continuously differentiable. All but finitely many points of $[a_j,b_j]$ belong to $I_j$. For a Borel function $h\colon\mathbb{R}^2\to[0,\infty]$ that is $0$ outside $\partial D$, {prf:ref}`thm-change-of-variables-area-formula`(2) gives

$$
\sum_{j=1}^m\int_{I_j}h(\gamma_j(t))\,|\gamma_j'(t)|\,dt=\int_{\partial D}h(y)\sum_{j=1}^mN(\gamma_j,I_j,y)\,d\sigma_1(y)=\int_{\partial D}h\,d\sigma_1 ,
$$

where $N(\gamma_j,I_j,y)$ is the number of the points $t\in I_j$ with $\gamma_j(t)=y$. By assumption the sum of these numbers is $1$ for almost every $y\in\partial D$, since finitely many points have the measure $0$. The measure $\sigma_1(\partial D)$ is finite, so the same formula holds for bounded real Borel functions $h$. We take $h=\langle(P,Q),\tau\rangle$ on $\partial D$. By
the assumption on $\gamma_j'$ we have $h(\gamma_j(t))\,|\gamma_j'(t)|=\langle(P,Q)(\gamma_j(t)),\gamma_j'(t)\rangle$ for almost every $t$. The integral of this function over $[a_j,b_j]$ is the integral of the one-form $P\,dx_1+Q\,dx_2$ along $\gamma_j$. So the claim follows from (1).

(3) This is (2) for $P(x)=-\frac12x_2$ and $Q(x)=\frac12x_1$.
:::

The functions $\nu$ and $\tau$ are determined almost everywhere on $\partial D$. By the formula in the proof of (2) for the indicator function of a null set, a change of $\tau$ on a null set does not affect the condition on $\gamma_j'$ in (2).

(sec-surface-integrals-stokes)=
## Stokes' theorem

:::{prf:proposition} Orientation of the boundary
:label: prop-orientation-of-the-boundary

Let $M\subseteq\mathbb{R}^3$ be a surface of dimension $2$ and class $C^1$ with $\partial M\neq\varnothing$ and with a unit normal field $\nu$.

1. There is exactly one map $\tau\colon\partial M\to\mathbb{R}^3$ such that

   $$
   \partial_1\varphi(u)=|\partial_1\varphi(u)|\,\tau(\varphi(u))
   $$

   for all boundary charts $\varphi$ of $M$ that are positive for $\nu$ and all points $u$ of their domains with $u_2=0$. The map $\tau$ is continuous, and $\tau(p)$ is a unit vector in $T_p\partial M$ for every $p\in\partial M$. It is called
   the *positive unit tangent field* of $\partial M$ for $\nu$.
1. Let $p\in\partial M$. Among the two unit vectors $e\in T_p\partial M$, only $e=\tau(p)$ has the following property: there are $\varepsilon>0$ and a map $c\colon[0,\varepsilon)\to M$ with $c(0)=p$ that has the derivative $\nu(p)\times e$ at $0$.
1. Let $D\subseteq\mathbb{R}^2$ be a nonempty open set with a boundary of class $C^1$, $\partial D\neq\varnothing$, and let $(\nu_1,\nu_2)$ be its outward unit normal field. Then $M=\overline D\times\{0\}$ is a surface in $\mathbb{R}^3$ of dimension $2$ and class $C^1$ with the unit normal field $(0,0,1)$ and with $\partial M=\partial D\times\{0\}$, and its positive unit tangent field is
   $(-\nu_2,\nu_1,0)$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-unit-normal-fields`(1) every point $p\in\partial M$ belongs to the image of a positive chart $\varphi$, and by {prf:ref}`lem-changes-of-charts`(3) this is a boundary chart, and $p=\varphi(u_0)$ for a point $u_0$ whose second coordinate is $0$. Let $\psi$ be another positive boundary chart with $\psi(w_0)=p$, and let $\chi$ be as in {prf:ref}`lem-changes-of-charts`(2).
From $D\varphi(u_0)=D\psi(w_0)\circ D\chi(u_0)$ we get

$$
\partial_1\varphi(u_0)\times\partial_2\varphi(u_0)=\det D\chi(u_0)\;\partial_1\psi(w_0)\times\partial_2\psi(w_0) .
$$

Both charts are positive, so $\det D\chi(u_0)>0$. By {prf:ref}`lem-changes-of-charts`(3) we have $\partial_1\chi_2(u_0)=0$ and $\partial_2\chi_2(u_0)>0$. Hence $\partial_1\chi_1(u_0)>0$ and

$$
\partial_1\varphi(u_0)=\partial_1\chi_1(u_0)\,\partial_1\psi(w_0) .
$$

So the unit vectors in the directions $\partial_1\varphi(u_0)$ and $\partial_1\psi(w_0)$ are equal, and $\tau(p)$ is well defined. By
{prf:ref}`lem-changes-of-charts`(4) it belongs to $T_p\partial M$. The map $\tau$ is continuous, because $\tau(\varphi(u_1,0))$ is a continuous function of $u_1$ and $\varphi^{-1}$ is continuous.

(2) Let $\varphi$ and $u_0$ be as in (1), $a=\partial_1\varphi(u_0)$, and $b=\partial_2\varphi(u_0)$. By {prf:ref}`ex-cross-product` we have $(a\times b)\times a=|a|^2b-\langle a,b\rangle a$. So

$$
\nu(p)\times\tau(p)=\frac{(a\times b)\times a}{|a\times b|\,|a|}=D\varphi(u_0)v,\qquad v_2=\frac{|a|}{|a\times b|}>0 .
$$

The map $c(t)=\varphi(u_0+tv)$ has the property in (2) for $e=\tau(p)$. Suppose that a map $c$ has the property for $e=-\tau(p)$. Let $\theta$ be as in {prf:ref}`lem-changes-of-charts`(1) for $\varphi$ and $u_0$. For small $t\geq0$ the point $c(t)$ belongs to $M$ and is near $p$, so $c(t)=\varphi(w(t))$ with $w(t)=\theta(c(t))\in W^+$. The map $w$ is differentiable at $0$, and
$D\varphi(u_0)w'(0)=c'(0)=-D\varphi(u_0)v$. So $w'(0)=-v$, and $w_2'(0)<0$. This is a contradiction, since $w_2(t)\geq0=w_2(0)$ for all small $t\geq0$.

(3) The map $u\mapsto(u,0)$ on $D$ is an interior chart of $M$. Let $T$, $\gamma$, $r$, and $h$ be as in {prf:ref}`ex-lipschitz-domains`(3) for a point of $\partial D$. The map

$$
\varphi(u)=\big(T(u_1,\gamma(u_1)+u_2),\,0\big)\qquad\text{on }W=\{u\in\mathbb{R}^2:|u_1|<r,\ |\gamma(u_1)+u_2|<h\}
$$

is a boundary chart of $M$. So $M$ is a surface with $\partial M=\partial D\times\{0\}$, and $(0,0,1)$ is a unit normal field. Let $p\in\partial D$ and $e=(-\nu_2(p),\nu_1(p),0)$. This vector is tangent to $\partial M$, because it is orthogonal to $(\nu_1(p),\nu_2(p),0)$. We have $(0,0,1)\times e=-(\nu_1(p),\nu_2(p),0)$. The points
$p-t(\nu_1(p),\nu_2(p))$ belong to $D$ for small $t>0$ by {prf:ref}`prop-unit-normal-fields`(2). So $e$ has the property in (2), and $e$ is the value of the positive unit tangent field.
:::

A person who walks along $\partial M$ in the direction $\tau$, with the head in the direction $\nu$, has the surface on the left side.

:::{prf:theorem} Stokes' theorem for surfaces in space
:label: thm-stokes-theorem-for-surfaces

Let $M\subseteq\mathbb{R}^3$ be a compact surface of dimension $2$ and class $C^2$ with a unit normal field $\nu$, and let $\tau$ be the positive unit tangent field of $\partial M$. Let $F=(F_1,F_2,F_3)$ be a vector field of class $C^1$ on an open set that contains $M$, and let

$$
\operatorname{curl}F=(\partial_2F_3-\partial_3F_2,\ \partial_3F_1-\partial_1F_3,\ \partial_1F_2-\partial_2F_1) .
$$

Then

$$
\int_M\langle\operatorname{curl}F,\nu\rangle\,d\sigma_2=\int_{\partial M}\langle F,\tau\rangle\,d\sigma_1 .
$$

If $\partial M$ is empty, then the left side is $0$.
:::

:::{prf:proof}
*An identity.* For a point $x$ of the domain of $F$ and for $v,w\in\mathbb{R}^3$ we have

$$
\langle DF(x)v,w\rangle-\langle DF(x)w,v\rangle=\langle\operatorname{curl}F(x),v\times w\rangle .
$$

For both sides are bilinear in $v$ and $w$ and change their sign when $v$ and $w$ are exchanged. So it is enough to check that both sides are equal for the pairs $(e_2,e_3)$, $(e_3,e_1)$, and $(e_1,e_2)$ of vectors of the standard basis. For the first pair both sides are $\partial_2F_3-\partial_3F_2$, and the other two pairs arise by a cyclic permutation.

*Reduction to one chart.* By {prf:ref}`prop-unit-normal-fields`(1) and the compactness of $M$ there are finitely many positive charts $\varphi_j\colon W_j\to V_j$ of class $C^2$ such that $M$ is contained in the union of the sets $V_j$. We can choose them such that $F$ is defined on every $V_j$. Let $\zeta_j$ be the functions of {prf:ref}`lem-smooth-partition-of-unity` for the compact set $M$ and the open sets $V_j$. Then
$F=\sum_j\zeta_jF$ on a neighbourhood of $M$, and so $\operatorname{curl}F=\sum_j\operatorname{curl}(\zeta_jF)$ on $M$. Both sides of the claim are linear in $F$. So we can assume that $F$ is defined on $V$, where $\varphi\colon W\to V$ is a positive chart of $M$ of class $C^2$, and that $F$ is $0$ outside a compact subset $L$ of $V$.

*The computation in the chart.* For $i=1,2$ and $u\in W$ let $P_i(u)=\langle F(\varphi(u)),\partial_i\varphi(u)\rangle$. These are functions of class $C^1$ on $W$, and

$$
\begin{aligned}
\partial_1P_2-\partial_2P_1&=\langle DF(\varphi)\partial_1\varphi,\partial_2\varphi\rangle+\langle F(\varphi),\partial_1\partial_2\varphi\rangle\\
&\quad-\langle DF(\varphi)\partial_2\varphi,\partial_1\varphi\rangle-\langle F(\varphi),\partial_2\partial_1\varphi\rangle\\
&=\langle\operatorname{curl}F(\varphi),\,\partial_1\varphi\times\partial_2\varphi\rangle
\end{aligned}
$$

by the identity above, because $\partial_1\partial_2\varphi=\partial_2\partial_1\varphi$ ({prf:ref}`thm-symmetric-second-derivative`). So {prf:ref}`prop-unit-normal-fields`(1) gives

$$
\int_M\langle\operatorname{curl}F,\nu\rangle\,d\sigma_2=\int_{W^+}(\partial_1P_2-\partial_2P_1)\,du .
$$

The set $C=\varphi^{-1}(M\cap L)$ is a compact subset of $W^+$, because $M\cap L$ is compact and contained in $M\cap V=\varphi(W^+)$. The functions $P_1$ and $P_2$ and their derivatives are $0$ on $W^+\setminus C$.

Let $\varphi$ be an interior chart. We extend $P_1$ and $P_2$ by $0$ to functions of class $C^1$ on $\mathbb{R}^2$ with compact support. By Fubini's theorem and the fundamental theorem of calculus the integrals of $\partial_1P_2$ and $\partial_2P_1$ are $0$. Moreover, $F=0$ on $\partial M$, since $\partial M\cap V=\varnothing$ by {prf:ref}`lem-changes-of-charts`(3). So both sides of the claim are $0$.

Let $\varphi$ be a boundary chart, and let $H=\{u\in\mathbb{R}^2:u_2\geq0\}$. The restrictions of $P_1$ and $P_2$ to $W^+$, extended by $0$, are continuous functions on $H$ with compact support, and their partial derivatives are continuous on $H$, where the derivatives with respect to $u_2$ at the points with $u_2=0$ are one-sided. By Fubini's theorem and the fundamental theorem of calculus the integral of $\partial_1P_2$ over $H$ is $0$, and

$$
\int_H\partial_2P_1\,du=\int_{\mathbb{R}}\int_0^\infty\partial_2P_1(u_1,u_2)\,du_2\,du_1=-\int_{\mathbb{R}}P_1(u_1,0)\,du_1 .
$$

So the left side of the claim is $\int_{\mathbb{R}}P_1(u_1,0)\,du_1$. This is the integral of

$$
\langle F(\varphi(u_1,0)),\partial_1\varphi(u_1,0)\rangle=\langle F,\tau\rangle(\varphi(u_1,0))\;|\partial_1\varphi(u_1,0)|
$$

over all $u_1$ with $(u_1,0)\in W$. The map $u_1\mapsto\varphi(u_1,0)$ is a chart of $\partial M$ with the image $\partial M\cap V$ ({prf:ref}`lem-changes-of-charts`(4)). So by {prf:ref}`prop-surface-integrals-in-charts`(1) the integral is $\int_{\partial M}\langle F,\tau\rangle\,d\sigma_1$. If no point of $W$ has the form $(u_1,0)$, both sides are $0$.
:::

For the plane surface $M=\overline D\times\{0\}$ of {prf:ref}`prop-orientation-of-the-boundary`(3) and the field $(P(x_1,x_2),Q(x_1,x_2),0)$ the formula is the one of {prf:ref}`thm-green-theorem-in-the-plane`(1).

:::{prf:proposition} Divergence and curl as densities
:label: prop-divergence-and-curl-as-densities

1. Let $n\geq2$, let $F$ be a vector field of class $C^1$ on an open set $V\subseteq\mathbb{R}^n$, and let $a\in V$. For $j\geq1$ let $D_j$ be a nonempty bounded Lipschitz domain with $\overline{D_j}\subseteq V$ and with the outward unit normal $\nu_j$, and suppose that $\sup_{x\in D_j}|x-a|\to0$ for $j\to\infty$. Then

   $$
   \frac1{\lambda_n(D_j)}\int_{\partial D_j}\langle F,\nu_j\rangle\,d\sigma_{n-1}\to\operatorname{div}F(a) .
   $$

1. Let $F$ be a vector field of class $C^1$ on an open set $V\subseteq\mathbb{R}^3$, let $a\in V$, and let $e\in\mathbb{R}^3$ be a unit vector. For small $\varrho>0$ let $M_\varrho$ be the disc of the points $x$ with $\langle x-a,e\rangle=0$ and $|x-a|\leq\varrho$, with the unit normal field $e$ and the positive unit tangent field $\tau_\varrho$ of its boundary. Then

   $$
   \frac1{\pi\varrho^2}\int_{\partial M_\varrho}\langle F,\tau_\varrho\rangle\,d\sigma_1\to\langle\operatorname{curl}F(a),e\rangle\qquad\text{for }\varrho\to0 .
   $$
:::

:::{prf:proof}
(1) By {prf:ref}`thm-divergence-theorem` the number on the left is the mean of the continuous function $\operatorname{div}F$ over $D_j$. Its distance from $\operatorname{div}F(a)$ is at most the supremum of $|\operatorname{div}F(x)-\operatorname{div}F(a)|$ for $x\in D_j$, which tends to $0$.

(2) The disc is the image of $\overline D\times\{0\}$ under a rigid motion, where $D\subseteq\mathbb{R}^2$ is an open disc. Its boundary is a circle, so $D$ has a boundary that is locally the graph of a function of class $C^\infty$, and the chart in the proof of {prf:ref}`prop-orientation-of-the-boundary`(3) shows that $M_\varrho$ is a compact surface of class $C^\infty$. Its measure is $\sigma_2(M_\varrho)=\pi\varrho^2$ by
{prf:ref}`thm-normalised-hausdorff-measure-and-lebesgue-measure`. By {prf:ref}`thm-stokes-theorem-for-surfaces` the number on the left is the mean of the function $\langle\operatorname{curl}F,e\rangle$ over $M_\varrho$, and the claim follows as in (1).
:::

(sec-surface-integrals-examples)=
## Examples

:::{prf:example} Cylinder, helicoid, half-sphere, and Möbius strip
:label: ex-surface-integrals

1. For $n\geq2$ and a bounded Lipschitz domain $D\subseteq\mathbb{R}^n$ we have

   $$
   \lambda_n(D)=\frac1n\int_{\partial D}\langle x,\nu(x)\rangle\,d\sigma_{n-1}(x) .
   $$

   For the cylinder $D=\{x\in\mathbb{R}^3:x_1^2+x_2^2<\varrho^2,\ 0<x_3<h\}$ the flux of the vector field $x$ is $2\pi\varrho^2h$ through the curved side, $\pi\varrho^2h$ through the disc with $x_3=h$, and $0$ through the disc with $x_3=0$. The sum is $3\pi\varrho^2h=3\lambda_3(D)$.
1. The *helicoid* is the image of the map $\varphi(u)=(u_1\cos u_2,\,u_1\sin u_2,\,u_2)$ on $\mathbb{R}^2$. It is a surface of class $C^\infty$ without boundary. The part with $0\leq u_1\leq1$ and $0\leq u_2\leq2\pi$ has the area $\pi\big(\sqrt2+\log(1+\sqrt2)\big)$.
1. Let $M=\{x\in\mathbb{R}^3:|x|=1,\ x_3\geq0\}$, $\nu(x)=x$, and $F(x)=(-x_2,x_1,0)$. Then $\partial M$ is the unit circle in the plane $x_3=0$, and its positive unit tangent field is $\tau(x)=(-x_2,x_1,0)$. Both sides in {prf:ref}`thm-stokes-theorem-for-surfaces` are equal to $2\pi$.
1. The vector field $F(x)=(x_1^2+x_2^2)^{-1}(-x_2,x_1,0)$ is defined outside the axis $x_1=x_2=0$, and $\operatorname{curl}F=0$. So every compact orientable surface of dimension $2$ and class $C^2$ in $\mathbb{R}^3$ whose boundary is the unit circle in the plane $x_3=0$ meets the axis.
1. The *Möbius strip* is the image $M$ of $\mathbb{R}\times[-1,1]$ under the map

   $$
   \varphi(u)=\big((2+u_2\cos\tfrac{u_1}2)\cos u_1,\ (2+u_2\cos\tfrac{u_1}2)\sin u_1,\ u_2\sin\tfrac{u_1}2\big) .
   $$

   It is a compact surface of dimension $2$ and class $C^\infty$, and it is not orientable.
:::

:::{prf:proof}
(1) The formula is {prf:ref}`thm-divergence-theorem` for $F(x)=x$, whose divergence is $n$. The cylinder is convex, so it is a Lipschitz domain. The map $\varphi(u)=(\varrho\cos u_1,\varrho\sin u_1,u_2)$ for $0<u_1<2\pi$ and $0<u_2<h$ is a chart of the curved side, and its image is the whole side without a segment, which has the measure $0$ for $\sigma_2$. We have $\partial_1\varphi\times\partial_2\varphi=(\varrho\cos u_1,\varrho\sin u_1,0)$. So the curved side has the area $2\pi\varrho h$. By
{prf:ref}`prop-unit-normal-fields`(2) for the functions $x_1^2+x_2^2-\varrho^2$, $x_3-h$, and $-x_3$ the outward unit normal is $\varrho^{-1}(x_1,x_2,0)$ on the curved side, $(0,0,1)$ on the disc with $x_3=h$, and $(0,0,-1)$ on the disc with $x_3=0$. So $\langle x,\nu\rangle$ has the values $\varrho$, $h$, and $0$ on these sets, and the discs have the area $\pi\varrho^2$.

(2) The vectors $\partial_1\varphi=(\cos u_2,\sin u_2,0)$ and $\partial_2\varphi=(-u_1\sin u_2,u_1\cos u_2,1)$ are linearly independent. The point $u$ is a continuous function of $x=\varphi(u)$, because $u_2=x_3$ and $u_1=x_1\cos x_3+x_2\sin x_3$. So $\varphi$ is an interior chart. We have $\partial_1\varphi\times\partial_2\varphi=(\sin u_2,-\cos u_2,u_1)$, and this vector has the length $\sqrt{1+u_1^2}$. By
{prf:ref}`prop-surface-integrals-in-charts`(1) the area is

$$
2\pi\int_0^1\sqrt{1+t^2}\,dt=\pi\Big[t\sqrt{1+t^2}+\log\big(t+\sqrt{1+t^2}\big)\Big]_0^1=\pi\big(\sqrt2+\log(1+\sqrt2)\big) .
$$

(3) The map $\varphi(u)=(\cos u_1\cos u_2,\,\sin u_1\cos u_2,\,\sin u_2)$, restricted to an open interval of length $2\pi$ for $u_1$ and to $|u_2|<\frac\pi2$, is a boundary chart of $M$. Such charts, and the chart $x'\mapsto(x',\sqrt{1-|x'|^2})$ on the open unit disc, cover $M$. So $M$ is a surface of class $C^\infty$, and $\partial M$ is the unit circle. We have
$\partial_1\varphi\times\partial_2\varphi=\cos u_2\,\varphi(u)$, so $\varphi$ is positive for $\nu$, and $\partial_1\varphi(u_1,0)=(-\sin u_1,\cos u_1,0)$ gives $\tau$. On $\partial M$ we have $\langle F,\tau\rangle=1$, so the right side of Stokes' theorem is the length $2\pi$ of the circle. Moreover, $\operatorname{curl}F=(0,0,2)$ and $\langle\operatorname{curl}F,\nu\rangle=2x_3$. By
{prf:ref}`prop-integrals-over-level-surfaces`(2) for $f(x)=|x|^2-1$ the integral of $2x_3$ over the part of $M$ with $x_3>0$ is the integral of $2x_3\cdot\frac1{x_3}=2$ over the unit disc, which is $2\pi$. The rest of $M$ is $\partial M$, and it has the measure $0$ for $\sigma_2$.

(4) With $s=x_1^2+x_2^2$ the third component of $\operatorname{curl}F$ is $\partial_1(x_1/s)+\partial_2(x_2/s)=\frac2s-\frac{2(x_1^2+x_2^2)}{s^2}=0$, and the other two components are clearly $0$. Suppose that a surface $M$ as in the statement does not meet the axis. For a unit normal field of $M$ let $\tau$ be the positive unit tangent field of $\partial M$. It is continuous, and the circle is connected, so
$\tau(x)=(-x_2,x_1,0)$ for all $x\in\partial M$, or $\tau(x)=(x_2,-x_1,0)$ for all $x\in\partial M$. So the integral of $\langle F,\tau\rangle$ over $\partial M$ is $2\pi$ or $-2\pi$. This contradicts {prf:ref}`thm-stokes-theorem-for-surfaces`.

(5) We have $\varphi(u_1+2\pi,u_2)=\varphi(u_1,-u_2)$. So $M=\varphi([0,2\pi]\times[-1,1])$ is compact. Let $s\in\mathbb{R}$. We consider $\varphi$ on the set $W=(s,s+2\pi)\times(-\frac32,\frac32)$. The number $2+u_2\cos\frac{u_1}2$ is positive there, so it is the distance of $\varphi(u)$ from the axis $x_1=x_2=0$. Hence $u_1$ is determined by $x=\varphi(u)$ as the angle of $(x_1,x_2)$ in
$(s,s+2\pi)$, and

$$
u_2=\Big(\sqrt{x_1^2+x_2^2}-2\Big)\cos\frac{u_1}2+x_3\sin\frac{u_1}2 .
$$

So $\varphi$ is injective on $W$, and its inverse map is continuous. The vector $\partial_2\varphi(u)$ has the length $1$ and is orthogonal to $e=(-\sin u_1,\cos u_1,0)$, and $\langle\partial_1\varphi(u),e\rangle=2+u_2\cos\frac{u_1}2>0$. So the two vectors are linearly independent. Let $V$ be the set of all $x\in\mathbb{R}^3$ outside the axis for which $(x_1,x_2)$ has an angle in $(s,s+2\pi)$. By the
periodicity of $\varphi$ we have $M\cap V=\varphi((s,s+2\pi)\times[-1,1])$. So the restriction of $\varphi$ to $(s,s+2\pi)\times(-1,1)$ is an interior chart of $M$, and the restrictions of the maps $(u_1,u_2)\mapsto\varphi(u_1,\pm(1-u_2))$ to $(s,s+2\pi)\times(-\frac12,1)$ are boundary charts. The images of these charts, for all $s$, cover $M$.

Suppose that $\nu$ is a unit normal field of $M$. For $t\in\mathbb{R}$ let $a(t)=\partial_1\varphi(t,0)\times\partial_2\varphi(t,0)$. The number $\langle a(t),\nu(\varphi(t,0))\rangle$ is a continuous function of $t$ without zeros, so it has a constant sign. The derivatives of the equation $\varphi(u_1+2\pi,u_2)=\varphi(u_1,-u_2)$ show that $\partial_1\varphi(2\pi,0)=\partial_1\varphi(0,0)$ and
$\partial_2\varphi(2\pi,0)=-\partial_2\varphi(0,0)$. So $a(2\pi)=-a(0)$, whereas $\nu(\varphi(2\pi,0))=\nu(\varphi(0,0))$. This is a contradiction.
:::

% history

In his memoir of 1813 on the attraction of ellipsoids Gauss considered integrals over the surface
of a body, in which the angles between the outward normal and other directions occur. In Articles 3
to 6 he proved four theorems. The volume of the body is the integral of $x_1\nu_1$ over its surface. The
attraction of the body on a point is an integral over its surface. For the integral of
{prf:ref}`cor-gauss-law-for-the-flux`, with the opposite sign, he found the values $0$, $-2\pi$,
and $-4\pi$ if the point lies outside the body, on its surface, or in its interior (Articles 3–6,
pp. 5–9 of {cite}`Gauss1813`). Kellogg reports that Lagrange had reduced triple integrals to
double integrals in a paper of 1760–61 on the propagation of sound (p. 38 of {cite}`Kellogg1929`).
Green's essay of 1828 contains the second identity of {prf:ref}`cor-green-identities` for
functions on a solid body. The proof is an integration by parts in the direction of each
coordinate axis, and it goes through the first identity (Article 3, pp. 23–26 of
{cite}`Green1828`). Katz's history of these theorems reports that Ostrogradsky stated and proved
the divergence theorem in a paper that was presented in Paris in 1826 and remained unpublished,
and that a later version appeared in St Petersburg in 1831. By the same history the formulas of
Gauss are special cases, Poisson published the theorem in 1829, and Green did not draw it from the
identity (pp. 147–149 of {cite}`Katz1979`). The theorem in the plane that is named after Green is
not in the essay. Katz finds it in a note of Cauchy of 1846, without a proof, and with a proof in
the dissertation of Riemann of 1851 (p. 149 of {cite}`Katz1979`).

The proof of the theorem on the curl was a question in the examination paper that Stokes set for
the Smith's Prize in February 1854 (p. 320 of {cite}`Stokes1905`). A note of the editor
says that Maxwell traced the theorem to this paper, and that Lord Kelvin had stated it in a letter
of 1850 (pp. 320–321 of {cite}`Stokes1905`). Katz writes that the first published proof seems to
be that of Hankel of 1861, for a surface that is given by a function $x_3=g(x_1,x_2)$ (p. 150 of
{cite}`Katz1979`). Kellogg's book of 1929 contains proofs of the divergence theorem for bodies
whose surface consists of finitely many smooth pieces and of Stokes' theorem for surfaces of this
kind (Chapter IV, pp. 85–121 of {cite}`Kellogg1929`). Rudin deduces the theorems of Green and
Stokes and the divergence theorem from the general theorem of Stokes for differential forms on
chains (Theorems 10.45, 10.50, and 10.51 of {cite}`Rudin1976`), and Lee deduces them from the
theorem of Stokes on manifolds with boundary (Theorems 16.17, 16.32, and 16.34 of
{cite}`Lee2013`).

The proof of the divergence theorem on this page uses the trace theorem for Sobolev functions.
Maggi proves the theorem for boundaries of class $C^1$ with a partition of unity and with
Lipschitz functions that increase from $0$ to $1$ in a thin layer around the boundary, and he
notes that the argument also works for Lipschitz boundaries. Then he extends the theorem to open
sets whose boundary is of class $C^1$ outside a closed set of measure $0$ (Theorem 9.3, Remark
9.5, and Theorem 9.6 of {cite}`Maggi2012`). In the theory of sets of finite perimeter the theorem
holds with a normal that is defined in the sense of measure theory (Theorem 5.16 of
{cite}`EvansGariepy2015`). The formulas for integrals over surfaces that are given by parameters
are in Section 3.3.4 of {cite}`EvansGariepy2015`, as applications of the area formula.

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors), except for the divergence theorem on boxes, which is in Mathlib. The integral over the image of a parametrisation is in `TauCeti/MeasureTheory/Function/AreaFormula/Integral.lean`, the divergence theorem for Lipschitz domains is in
`TauCeti/Analysis/BoundedVariation/LipschitzDomain/OuterNormal.lean`, Green's theorem for a simple closed curve is in the folder `TauCeti/Analysis/Green`, level sets as manifolds are in the folder `TauCeti/Geometry/Manifold/RegularValue/Level`, and Stokes' theorem for differential forms on manifolds with boundary is in the folder `TauCeti/Geometry/Manifold/DifferentialForm/Integration`. Surfaces with boundary in
$\mathbb{R}^n$ and Stokes' theorem for the curl were not found in Mathlib or Tau Ceti at these commits.
