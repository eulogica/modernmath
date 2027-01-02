(sec-affine-minorants-of-convex-functions)=
# Affine minorants and conjugates of convex functions

An affine minorant of a function is an affine function that is nowhere larger. In a locally convex space, every lower semicontinuous convex function is the supremum of its continuous affine minorants. For example, the function $x\mapsto e^x$ on $\mathbb{R}$ is the supremum of the functions $x\mapsto e^t+e^t(x-t)$ with $t\in\mathbb{R}$, whose graphs are the
tangents of its graph.

The theorem is the version for functions of the fact that a closed convex set is an intersection of closed half-spaces. It reduces many assertions about convex functions to affine functions, for which they are often obvious. The best constant for each continuous linear form is given by another convex function, the convex conjugate. It is defined on the dual
space, and it determines the function from which it comes if this function is convex and has a closed epigraph.

This page contains the following statements.

* {prf:ref}`prop-epigraphs-of-convex-functions`: convexity and semicontinuity in terms of the epigraph.
* {prf:ref}`thm-affine-minorant-through-a-point`: an affine minorant through a given point below the graph.
* {prf:ref}`thm-suprema-of-affine-minorants`: convex functions as suprema of affine minorants, and when countably many of them are enough.
* {prf:ref}`cor-positively-homogeneous-convex-functions`: positively homogeneous functions and linear minorants.
* {prf:ref}`ex-affine-minorants`: what happens without semicontinuity and for non-separable spaces.
* {prf:ref}`def-convex-conjugate` and {prf:ref}`prop-properties-of-convex-conjugates`: the convex conjugate and its properties.
* {prf:ref}`thm-fenchel-moreau`: the Fenchel–Moreau theorem.
* {prf:ref}`ex-convex-conjugates`: conjugates of some functions.

Throughout, $E$ is a real topological vector space ({prf:ref}`def-topological-vector-space`) with the dual $E^*$ ({prf:ref}`def-topological-dual`), $C$ is a nonempty subset of $E$, and $\varphi\colon C\to\mathbb{R}$ is a function. A *continuous affine minorant* of $\varphi$ is a pair $(f,c)$ of a continuous linear form $f\in E^*$ and a
number $c\in\mathbb{R}$ with $f(y)+c\le\varphi(y)$ for all $y\in C$. We regard it as the function $y\mapsto f(y)+c$.

(sec-suprema-of-affine-functions)=
## Suprema of affine functions

The *epigraph* of $\varphi$ is the set $\operatorname{epi}\varphi=\{(y,t)\in E\times\mathbb{R}:y\in C,\ \varphi(y)\le t\}$. Let $\overline\varphi\colon E\to(-\infty,\infty]$ be the function that is equal to $\varphi$ on $C$ and has the value $\infty$ outside $C$.

:::{prf:proposition} Epigraphs of convex functions
:label: prop-epigraphs-of-convex-functions

1. The function $\varphi$ is convex on $C$ if and only if $\operatorname{epi}\varphi$ is a convex subset of $E\times\mathbb{R}$.
1. The set $\operatorname{epi}\varphi$ is closed in $E\times\mathbb{R}$ if and only if $\overline\varphi$ is lower semicontinuous on $E$.
1. If $C$ is closed in $E$, then $\operatorname{epi}\varphi$ is closed in $E\times\mathbb{R}$ if and only if $\varphi$ is lower semicontinuous on $C$.
:::

:::{prf:proof}
(1) Let $\varphi$ be convex, $(x,s),(y,t)\in\operatorname{epi}\varphi$, and $0\le\lambda\le1$. Then $z=(1-\lambda)x+\lambda y\in C$ and $\varphi(z)\le(1-\lambda)\varphi(x)+\lambda\varphi(y)\le(1-\lambda)s+\lambda t$. So $\operatorname{epi}\varphi$ is convex. Conversely, if the epigraph is convex and $x,y\in C$, then the point
$(1-\lambda)(x,\varphi(x))+\lambda(y,\varphi(y))$ belongs to it. This means that $z\in C$ and $\varphi(z)\le(1-\lambda)\varphi(x)+\lambda\varphi(y)$.

(2) Let $\operatorname{epi}\varphi$ be closed. For $a\in\mathbb{R}$ the set $\{\overline\varphi\le a\}$ is the inverse image of $\operatorname{epi}\varphi$ under the continuous map $y\mapsto(y,a)$, so it is closed. The set $\{\overline\varphi\le\infty\}=E$ is also closed. So $\overline\varphi$ is lower semicontinuous
({prf:ref}`prop-semicontinuity-criteria`(1)). Conversely, let $\overline\varphi$ be lower semicontinuous and $(x,s)\notin\operatorname{epi}\varphi$. Then $s<\overline\varphi(x)$, and we choose a real number $b$ with $s<b<\overline\varphi(x)$. The open set $\{\overline\varphi>b\}\times(-\infty,b)$ contains $(x,s)$ and does not meet
$\operatorname{epi}\varphi$.

(3) For $a\in\mathbb{R}$ we have $\{\overline\varphi\le a\}=\{y\in C:\varphi(y)\le a\}$. Since $C$ is closed, this set is closed in $E$ if and only if it is closed in $C$. So the assertion follows from (2) and {prf:ref}`prop-semicontinuity-criteria`(1).
:::

:::{prf:theorem} Affine minorants through a point below the graph
:label: thm-affine-minorant-through-a-point

Let $E$ be locally convex, and let $\varphi$ be convex on $C$. Let $x\in C$ be a point at which $\varphi$ is lower semicontinuous, and let $a<\varphi(x)$. There are $f\in E^*$ and $c\in\mathbb{R}$ such that

$$
f(y)+c\le\varphi(y)\quad\text{for all }y\in C,\qquad f(x)+c=a.
$$
:::

:::{prf:proof}
Let $A$ be the closure of $\operatorname{epi}\varphi$ in $E\times\mathbb{R}$. The epigraph is convex by {prf:ref}`prop-epigraphs-of-convex-functions`(1), and the closure of a convex set is convex, because the vector operations are continuous. We show that $(x,a)\notin A$. Let $a<b<\varphi(x)$. There is a neighbourhood $U$ of $x$ in $E$ with
$\varphi>b$ on $U\cap C$. So the neighbourhood $U\times(-\infty,b)$ of $(x,a)$ does not meet $\operatorname{epi}\varphi$.

The space $E\times\mathbb{R}$ is locally convex. By {prf:ref}`thm-locally-convex-separation`(2), applied to the sets $\{(x,a)\}$ and $A$, there are a continuous linear form $g$ on $E\times\mathbb{R}$ and $\beta\in\mathbb{R}$ with $g(x,a)<\beta<g(y,t)$ for all $(y,t)\in A$. Let $h(y)=g(y,0)$ and $s=g(0,1)$. Then $h\in E^*$ and $g(y,t)=h(y)+st$. For
$(y,t)=(x,\varphi(x))$ we obtain $h(x)+sa<h(x)+s\varphi(x)$, and so $s>0$. For $y\in C$ and $t=\varphi(y)$ we obtain $h(x)+sa<h(y)+s\varphi(y)$, that is,

$$
a-\frac1sh(y-x)<\varphi(y).
$$

So $f=-\frac1sh$ and $c=a-f(x)$ have the required properties.
:::

:::{prf:theorem} Convex functions as suprema of affine functions
:label: thm-suprema-of-affine-minorants

Let $E$ be locally convex, and let $C$ be convex. The following are equivalent.

1. [(a)] The function $\varphi$ is convex and lower semicontinuous on $C$.
1. [(b)] For every $x\in C$ the number $\varphi(x)$ is the supremum of $f(x)+c$ over all continuous affine minorants $(f,c)$ of $\varphi$.

If these conditions hold and $C$ is hereditarily Lindelöf, for example if $E$ is separable and metrisable, then there is a sequence $(f_n,c_n)$ of continuous affine minorants of $\varphi$ with $\varphi(x)=\sup_n(f_n(x)+c_n)$ for all $x\in C$.
:::

:::{prf:proof}
Let (a) hold, and let $x\in C$. Every continuous affine minorant has at $x$ at most the value $\varphi(x)$. By {prf:ref}`thm-affine-minorant-through-a-point` every number $a<\varphi(x)$ is the value at $x$ of a continuous affine minorant. So (b) holds.

Let (b) hold. Then $\varphi$ is lower semicontinuous by {prf:ref}`thm-semicontinuous-suprema`(1). Let $x,y\in C$, $0\le\lambda\le1$, and $z=(1-\lambda)x+\lambda y$. For every continuous affine minorant $(f,c)$ we have

$$
f(z)+c=(1-\lambda)(f(x)+c)+\lambda(f(y)+c)\le(1-\lambda)\varphi(x)+\lambda\varphi(y).
$$

The supremum over all $(f,c)$ gives the inequality of convexity.

If $C$ is hereditarily Lindelöf, we apply {prf:ref}`thm-semicontinuous-countable-subfamily` to the restrictions of the continuous affine minorants to $C$. It gives a countable family of them with the same supremum at every point of $C$. This family is not empty, because $C$ is not empty and the supremum is a real number. So its members can be written as a
sequence. A separable metrisable space has a countable base ({prf:ref}`thm-separable-metric-spaces`), and so has its subspace $C$, which is therefore hereditarily Lindelöf.
:::

With the last assertion one can, for example, prove Jensen's inequality for conditional expectations ({prf:ref}`thm-conditional-jensen`): for an affine function there is equality, and a countable union of sets of measure zero has measure zero.

:::{prf:corollary} Positively homogeneous convex functions
:label: cor-positively-homogeneous-convex-functions

Let $E$ be locally convex, let $C$ be a convex cone, and let $\varphi$ be convex and lower semicontinuous on $C$ with $\varphi(ty)=t\varphi(y)$ for all $y\in C$ and $t\ge0$. Then

$$
\varphi(x)=\sup\{f(x):f\in E^*,\ f(y)\le\varphi(y)\text{ for all }y\in C\}\qquad\text{for all }x\in C.
$$
:::

:::{prf:proof}
Let $(f,c)$ be a continuous affine minorant of $\varphi$. Since $0\in C$ and $\varphi(0)=0$, we have $c\le0$. For $y\in C$ and $t>0$ we have $tf(y)+c\le t\varphi(y)$. We divide by $t$, and for $t\to\infty$ we obtain $f(y)\le\varphi(y)$. So $(f,0)$ is also a continuous affine minorant, and its values are not smaller. The assertion follows from
{prf:ref}`thm-suprema-of-affine-minorants`.
:::

:::{prf:example} Semicontinuity and countability
:label: ex-affine-minorants

1. Let $\varphi(0)=1$ and $\varphi(t)=0$ for $0<t\le1$. This function on $[0,1]$ is convex, but it is not lower semicontinuous at $0$. All its affine minorants have at $0$ at most the value $0$, so $\varphi(0)$ is not the supremum of their values.
1. Let $u$ be a linear form on $E$ that is not continuous. It is a convex function on $C=E$, and it has no continuous affine minorant.
1. Let $H$ be a real Hilbert space that is not separable. The norm is a continuous convex function on $H$, but it is not the supremum of countably many continuous affine minorants.
:::

:::{prf:proof}
(1) The value of $\varphi$ at a convex combination of two different points of $[0,1]$ with positive weights is $0$, and so $\varphi$ is convex. An affine function that is at most $0$ on $(0,1]$ is at most $0$ at $0$, because it is continuous.

(2) Let $f\in E^*$ and $c\in\mathbb{R}$ with $f+c\le u$. Then the linear form $u-f$ is bounded below by $c$, and so it is $0$. Hence $u=f$ is continuous, which was excluded.

(3) Let $(f_n,c_n)$ be continuous affine minorants of the norm for $n\in\mathbb{N}$. By {prf:ref}`thm-riesz-frechet` there are $v_n\in H$ with $f_n(x)=\langle x,v_n\rangle$ for all $x$. The closed linear subspace generated by all $v_n$ is separable, so it is not $H$, and there is $x\ne0$ that is orthogonal to all $v_n$
({prf:ref}`prop-orthogonal-complement`). The values at $0$ show that $c_n\le0$. Hence $f_n(x)+c_n\le0$ for all $n$, while $\|x\|>0$.
:::

(sec-convex-conjugate)=
## The convex conjugate

For a given $f\in E^*$ the pair $(f,c)$ is a continuous affine minorant of $\varphi$ if and only if $-c\ge f(y)-\varphi(y)$ for all $y\in C$. The least possible value of $-c$ is the conjugate of $\varphi$ at $f$.

:::{prf:definition} Convex conjugate
:label: def-convex-conjugate

The *convex conjugate* of $\varphi$ is the function

$$
\varphi^*\colon E^*\to(-\infty,\infty],\qquad\varphi^*(f)=\sup_{y\in C}\bigl(f(y)-\varphi(y)\bigr).
$$
:::

The value $-\infty$ does not occur, because $C$ is not empty.

:::{prf:proposition} Properties of convex conjugates
:label: prop-properties-of-convex-conjugates

Let $f,g\in E^*$.

1. We have $f(x)\le\varphi(x)+\varphi^*(f)$ for all $x\in C$. This is the *Young–Fenchel inequality*.
1. Equality holds in (1) if and only if $\varphi(y)\ge\varphi(x)+f(y-x)$ for all $y\in C$.
1. A pair $(f,c)$ with $c\in\mathbb{R}$ is a continuous affine minorant of $\varphi$ if and only if $\varphi^*(f)\le-c$. So $\varphi$ has a continuous affine minorant if and only if $\varphi^*$ is not constantly $\infty$.
1. We have $\varphi^*((1-\lambda)f+\lambda g)\le(1-\lambda)\varphi^*(f)+\lambda\varphi^*(g)$ for $0<\lambda<1$, and $\varphi^*$ is lower semicontinuous for the weak* topology of $E^*$.
1. If $\psi\colon C\to\mathbb{R}$ is a function with $\varphi\le\psi$, then $\psi^*\le\varphi^*$.
:::

:::{prf:proof}
Items (1), (3), and (5) follow from the definition. Equality in (1) means that $f(y)-\varphi(y)\le f(x)-\varphi(x)$ for all $y\in C$, and this is (2). For every $y\in C$ the function $f\mapsto f(y)-\varphi(y)$ on $E^*$ is affine, and it is continuous for the weak* topology ({prf:ref}`prop-weak-topology`(1)). So the semicontinuity in (4) is
{prf:ref}`thm-semicontinuous-suprema`(1). The inequality in (4) follows from

$$
((1-\lambda)f+\lambda g)(y)-\varphi(y)=(1-\lambda)(f(y)-\varphi(y))+\lambda(g(y)-\varphi(y))\le(1-\lambda)\varphi^*(f)+\lambda\varphi^*(g).
$$
:::

:::{prf:theorem} Fenchel–Moreau theorem
:label: thm-fenchel-moreau

Let $E$ be locally convex, and let $\varphi$ be convex and lower semicontinuous on $C$.

1. For all $x\in C$ we have

   $$
   \varphi(x)=\sup_{f\in E^*}\bigl(f(x)-\varphi^*(f)\bigr),
   $$

   where $f(x)-\infty=-\infty$.
1. If $\operatorname{epi}\varphi$ is closed in $E\times\mathbb{R}$, for example if $C$ is closed, then the supremum is $\infty$ for all $x\in E\setminus C$.
:::

:::{prf:proof}
For $x\in E$ let $\varphi^{**}(x)$ be the supremum. If $(f,c)$ is a continuous affine minorant of $\varphi$, then $\varphi^*(f)\le-c$ by {prf:ref}`prop-properties-of-convex-conjugates`(3), and so $f(x)+c\le f(x)-\varphi^*(f)\le\varphi^{**}(x)$. Hence $\varphi^{**}(x)$ is at least as large as the value at $x$ of every continuous affine minorant.

(1) For $x\in C$ the supremum of these values is $\varphi(x)$ by {prf:ref}`thm-suprema-of-affine-minorants`. So $\varphi(x)\le\varphi^{**}(x)$. The Young–Fenchel inequality gives $\varphi^{**}(x)\le\varphi(x)$.

(2) Let $x\in E\setminus C$ and $a\in\mathbb{R}$. We show that $\varphi^{**}(x)\ge a$. The set $\operatorname{epi}\varphi$ is closed and convex ({prf:ref}`prop-epigraphs-of-convex-functions`), and it does not contain $(x,a)$. As in the proof of {prf:ref}`thm-affine-minorant-through-a-point`, there are $h\in E^*$ and $s,\beta\in\mathbb{R}$ with

$$
h(x)+sa<\beta<h(y)+st\qquad\text{for all }(y,t)\in\operatorname{epi}\varphi.
$$

Here $t$ can be arbitrarily large, and so $s\ge0$. If $s>0$, then $f=-\frac1sh$ and $c=a-f(x)$ define a continuous affine minorant of $\varphi$ with the value $a$ at $x$, and so $\varphi^{**}(x)\ge a$.

Let $s=0$, so that $h(x)<\beta<h(y)$ for all $y\in C$. By {prf:ref}`thm-suprema-of-affine-minorants` there is a continuous affine minorant $(f,c)$ of $\varphi$. For every $n\in\mathbb{N}$ the pair $(f-nh,c+n\beta)$ is a continuous affine minorant too, because $n(\beta-h)\le0$ on $C$. So
$\varphi^{**}(x)\ge f(x)+c+n(\beta-h(x))$ for all $n$, and $\beta-h(x)>0$. Hence $\varphi^{**}(x)=\infty$.
:::

In other words, if in the situation of the theorem the epigraph is closed, then $\overline\varphi$ is the conjugate of $\varphi^*$, where the conjugate of a function on $E^*$ is formed with the elements of $E$. In particular $C$ and $\varphi$ are determined by $\varphi^*$.

:::{prf:example} Convex conjugates
:label: ex-convex-conjugates

1. Let $\varphi=0$ on $C$. Then $\varphi^*(f)=\sup_{y\in C}f(y)$. If $C$ is closed and convex and $E$ is locally convex, then {prf:ref}`thm-fenchel-moreau` says that $x\in C$ if and only if $f(x)\le\sup_{y\in C}f(y)$ for all $f\in E^*$.
1. Let $E$ be a normed space and $\varphi(y)=\|y\|$ on $C=E$. Then $\varphi^*(f)=0$ if $\|f\|\le1$, and $\varphi^*(f)=\infty$ otherwise. So {prf:ref}`thm-fenchel-moreau` says that $\|x\|=\sup\{f(x):\|f\|\le1\}$.
1. Let $E$ be a normed space and $\varphi(y)=\frac12\|y\|^2$ on $C=E$. Then $\varphi^*(f)=\frac12\|f\|^2$.
1. Let $E=C=\mathbb{R}$ and $\varphi(y)=e^y$. We identify $s\in\mathbb{R}$ with the linear form $y\mapsto sy$. Then $\varphi^*(s)=s\log s-s$ for $s>0$, $\varphi^*(0)=0$, and $\varphi^*(s)=\infty$ for $s<0$.
:::

:::{prf:proof}
(1) The supremum of $f(x)-\varphi^*(f)$ over all $f\in E^*$ is at least $0$, which is the value for $f=0$. So it is $0$ if the condition holds, and the condition holds if the supremum is $0$. By {prf:ref}`thm-fenchel-moreau` the supremum is $0$ for $x\in C$ and $\infty$ for $x\notin C$.

(2) If $\|f\|\le1$, then $f(y)-\|y\|\le0$ for all $y$, with equality for $y=0$. If $f(y)>\|y\|$ for some $y$, then $f(ty)-\|ty\|=t(f(y)-\|y\|)$ is unbounded for $t>0$.

(3) We have $f(y)-\frac12\|y\|^2\le\|f\|\,\|y\|-\frac12\|y\|^2\le\frac12\|f\|^2$. There are $y_n$ with $\|y_n\|=1$ and $f(y_n)\to\|f\|$ if $E\ne\{0\}$. For the points $\|f\|y_n$ the values $\|f\|f(y_n)-\frac12\|f\|^2$ converge to $\frac12\|f\|^2$.

(4) For $s>0$ the derivative $s-e^y$ of $sy-e^y$ is positive for $y<\log s$ and negative for $y>\log s$. So the supremum is the value at $\log s$. For $s\le0$ the function $sy-e^y$ of $y$ is decreasing, and its limit for $y\to-\infty$ is $0$ if $s=0$ and $\infty$ if $s<0$.
:::

% history

Bourbaki proves that a lower semicontinuous convex function on a closed convex subset of a locally convex space is the supremum of continuous affine functions by separating a point from the epigraph, and remarks that on closed convex cones linear forms are enough for positively homogeneous functions (Proposition 5 and Remark 2, pp. TVS II.39–40 of {cite}`Bourbaki1987TVS`).
Mathlib follows this proof. The proof given here is the same, but it uses only the semicontinuity at the given point, and so the set does not have to be closed.

Brøndsted extended the theory of conjugate functions from Euclidean spaces to locally convex spaces in 1964. He writes that Birnbaum and Orlicz and Mandelbrojt began this theory and that Fenchel developed it, that a part of the extension is in the thesis of Jones of 1960, and that Moreau obtained equivalent results by another approach
(p. 3 of {cite}`Brondsted1964`). His proof of the theorem on the biconjugate represents the epigraph as an intersection of closed half-spaces and shows that those with a vertical boundary can be left out (3.8 and Theorems 3.9 and 3.10, pp. 14–15 of {cite}`Brondsted1964`).

Rockafellar deduces the theorem for functions on $\mathbb{R}^n$ from the representation of closed convex sets as intersections of half-spaces, and he obtains the conjugate by describing the set of all affine minorants (Theorems 12.1 and 12.2, pp. 102–104 of {cite}`Rockafellar1970`). He remarks that the conjugate is closely related to the classical Legendre transformation
if the function is differentiable (p. 105 of {cite}`Rockafellar1970`). Zălinescu calls the theorem on the biconjugate fundamental in duality theory. His proof for locally convex spaces also distinguishes the two cases $s>0$ and $s=0$ that occur above (Theorem 2.3.3, pp. 77–78 of {cite}`Zalinescu2002`).

% formalisation-note

The characterisations of convexity and semicontinuity by the epigraph are formalised in Mathlib, in `Mathlib/Analysis/Convex/Function.lean` (by Alexander Bentkamp and François Dupuis) and `Mathlib/Topology/Semicontinuity/Basic.lean` (by Sébastien Gouëzel, Antoine Chambert-Loir, and Anatole Dedecker). The results on suprema of affine functions are formalised in `Mathlib/Analysis/Convex/Approximation.lean` (by Yongxi Lin), for closed convex sets in locally convex spaces over $\mathbb{R}$ or $\mathbb{C}$, where the real parts of continuous linear forms are used. The convex conjugate and the Fenchel–Moreau theorem are not in that file.
