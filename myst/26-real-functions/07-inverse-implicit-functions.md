(sec-inverse-implicit-functions)=
# The inverse and implicit function theorems

The inverse function theorem says that a continuously differentiable map is invertible near every point at which its derivative is invertible. The implicit function
theorem says that, for a continuously differentiable map $f$, the equation $f(x,y)=c$ can be solved for $y$ near a solution if the derivative of $f$ with respect to $y$ is
invertible there. For example, near a point $(a,b)$ of the unit circle with $b\ne0$ the equation $x^2+y^2=1$ determines $y$ as a function of $x$, and the derivative of this
function at $a$ is $-\frac ab$. The proofs use the contraction principle and are valid for maps between Banach spaces.

This page contains the following statements.

* {prf:ref}`prop-inversion-differentiable`: the inversion of operators is of class $C^\infty$.
* {prf:ref}`lem-perturbed-isomorphism`: maps that are close to an invertible linear map.
* {prf:ref}`thm-inverse-function`: the inverse function theorem.
* {prf:ref}`cor-diffeomorphisms`: maps with invertible derivatives are open, and the injective ones have differentiable inverses.
* {prf:ref}`thm-surjective-derivative`: maps with a surjective derivative at a point.
* {prf:ref}`thm-implicit-function`: the implicit function theorem.
* {prf:ref}`thm-lagrange-multipliers`: Lagrange multipliers.
* {prf:ref}`ex-inverse-implicit-functions`: examples and counterexamples.

Throughout, $X$, $Y$, and $Z$ are real Banach spaces ({prf:ref}`def-normed-space`). Derivatives, strict differentiability, and the classes $C^k$ are those of
[](#sec-frechet-derivative). A product of two of these spaces has the maximum of the two norms as its norm, and it is a Banach space ({prf:ref}`prop-direct-sums-banach`). An operator
$T\in B(X,Y)$ is invertible if it is bijective, and then $T^{-1}$ is bounded ({prf:ref}`cor-inverse-mapping`). For $a\in X$ and $r>0$ let $B[a,r]=\{x\in X:\|x-a\|\le r\}$.

:::{prf:proposition} Inversion of operators
:label: prop-inversion-differentiable

The set $\mathcal{I}$ of the invertible operators in $B(X,Y)$ is open, and the map $\iota\colon\mathcal{I}\to B(Y,X)$, $\iota(T)=T^{-1}$, is of class $C^\infty$, with

$$
D\iota(T)H=-T^{-1}HT^{-1}\qquad\text{for }T\in\mathcal{I}\text{ and }H\in B(X,Y).
$$
:::

:::{prf:proof}
The set $\mathcal{I}$ is open by {prf:ref}`prop-invertible-operators-open`. The same proposition says that the inversion is continuous on the group of the invertible elements of $B(X)$. So $\iota$ is continuous, because
$T^{-1}=(T_0^{-1}T)^{-1}T_0^{-1}$ for $T,T_0\in\mathcal{I}$. Let $T\in\mathcal{I}$, and let $H\in B(X,Y)$ with $T+H\in\mathcal{I}$. Then $(T+H)^{-1}-T^{-1}=-(T+H)^{-1}HT^{-1}$, and hence

$$
(T+H)^{-1}-T^{-1}+T^{-1}HT^{-1}=\bigl(T^{-1}-(T+H)^{-1}\bigr)HT^{-1}.
$$

The norm of the right-hand side is at most $\|T^{-1}-(T+H)^{-1}\|\,\|T^{-1}\|\,\|H\|$, and the first factor tends to $0$ as $H$ tends to $0$. So $\iota$ is differentiable, with the given derivative.

For $R,S\in B(Y,X)$ let $\beta(R,S)\in B(B(X,Y),B(Y,X))$ be the operator $H\mapsto-RHS$. The map $\beta$ is bilinear with $\|\beta(R,S)\|\le\|R\|\,\|S\|$, and
$D\iota=\beta\circ(\iota,\iota)$. We have seen that $\iota$ is of class $C^0$. If $\iota$ is of class $C^k$, then so is $D\iota$ by {prf:ref}`prop-ck-maps`, and hence $\iota$ is of class $C^{k+1}$.
:::

:::{prf:lemma} Perturbations of invertible operators
:label: lem-perturbed-isomorphism

Let $T\in B(X,Y)$ be invertible and $m=\|T^{-1}\|$. Let $U\subseteq X$ be a set, $f\colon U\to Y$ a map, and $c\ge0$ a number with $cm<1$ and

$$
\|f(x)-f(x')-T(x-x')\|\le c\,\|x-x'\|\qquad\text{for all }x,x'\in U.
$$

1. We have $\|x-x'\|\le\frac m{1-cm}\|f(x)-f(x')\|$ for all $x,x'\in U$. So $f$ is injective, and the inverse map $f(U)\to U$ is Lipschitz.
1. Let $a\in U$ and $r>0$ with $B[a,r]\subseteq U$, and let $y\in Y$ with $m\,\|y-f(a)\|\le(1-cm)\,r$. Then there is $x\in B[a,r]$ with $f(x)=y$.
1. If $U$ is open, then $f(U)$ is open, and $f$ is a homeomorphism from $U$ onto $f(U)$.
:::

:::{prf:proof}
(1) Let $e=f(x)-f(x')-T(x-x')$. Then $x-x'=T^{-1}(f(x)-f(x'))-T^{-1}e$, and so $\|x-x'\|\le m\|f(x)-f(x')\|+mc\|x-x'\|$. This gives the inequality.

(2) Let $A(x)=x+T^{-1}(y-f(x))$ for $x\in B[a,r]$. Then $A(x)=x$ if and only if $f(x)=y$. For $x,x'\in B[a,r]$ we have

$$
A(x)-A(x')=-T^{-1}\bigl(f(x)-f(x')-T(x-x')\bigr),
$$

so $\|A(x)-A(x')\|\le cm\|x-x'\|$. Moreover

$$
\|A(x)-a\|\le\|A(x)-A(a)\|+\|A(a)-a\|\le cmr+m\|y-f(a)\|\le r.
$$

So $A$ is a contraction of the complete metric space $B[a,r]$, and it has a fixed point by {prf:ref}`thm-banach-fixed-point`.

(3) Let $a\in U$. There is $r>0$ with $B[a,r]\subseteq U$. By (2) all $y\in Y$ near $f(a)$ belong to $f(U)$, so $f(U)$ is open. The map $f$ is Lipschitz with the constant $\|T\|+c$, and its inverse is Lipschitz by (1). So both are
continuous by {prf:ref}`prop-lipschitz-maps`(1).
:::

:::{prf:theorem} Inverse function theorem
:label: thm-inverse-function

Let $W\subseteq X$ be open, $a\in W$, and let $f\colon W\to Y$ be a map that is strictly differentiable at $a$, for example a map of class $C^1$. Suppose that $Df(a)$ is invertible.

1. There is an open neighbourhood $U\subseteq W$ of $a$ such that $V=f(U)$ is open and $f$ is a homeomorphism from $U$ onto $V$. The inverse map $g\colon V\to U$ is strictly differentiable at $f(a)$, with $Dg(f(a))=Df(a)^{-1}$.
1. Let $f$ be of class $C^k$ with $1\le k\le\infty$. Then $U$ can be chosen such that moreover $Df(x)$ is invertible for all $x\in U$. For every such $U$ the map $g$ is of class $C^k$, with $Dg(y)=Df(g(y))^{-1}$ for all $y\in V$.
:::

:::{prf:proof}
(1) Let $T=Df(a)$ and $m=\|T^{-1}\|$. Let $c>0$ with $cm<1$. Since $f$ is strictly differentiable at $a$, there is an open ball $U\subseteq W$ with the centre $a$ on which the inequality of {prf:ref}`lem-perturbed-isomorphism` holds. The
lemma gives the first claim, and it shows that $g$ is Lipschitz, with a constant $L$. Let $\varepsilon>0$. For $y,y'\in V$ near $f(a)$ the points $x=g(y)$ and $x'=g(y')$ are near $a$, and

$$
g(y)-g(y')-T^{-1}(y-y')=-T^{-1}\bigl(f(x)-f(x')-T(x-x')\bigr).
$$

So the norm of the left-hand side is at most $m\varepsilon\|x-x'\|\le m\varepsilon L\|y-y'\|$. Since $\varepsilon$ is arbitrary, $g$ is strictly differentiable at $f(a)$ with the derivative $T^{-1}$.

(2) By {prf:ref}`thm-continuous-derivatives`(2) the map $f$ is strictly differentiable at every point of $W$. Since $Df$ is continuous and the invertible operators form an open set ({prf:ref}`prop-inversion-differentiable`),
the ball in (1) can be chosen so small that $Df(x)$ is invertible for all its points $x$. Let $U$ be as in (1) with this property, and let $x\in U$. By (1), applied to $f|_U$ at the point $x$, there is an open neighbourhood $U'\subseteq U$ of $x$ such that the
inverse of $f|_{U'}$ is strictly differentiable at $f(x)$ with the derivative $Df(x)^{-1}$. This inverse is the restriction of $g$ to the open set $f(U')$. So $g$ is differentiable on $V$, and $Dg=\iota\circ Df\circ g$ with the map
$\iota$ of {prf:ref}`prop-inversion-differentiable`. Now $g$ is of class $C^0$. If $g$ is of class $C^j$ for some $j<k$, then $Dg$ is of class $C^j$ by {prf:ref}`prop-ck-maps`, because $Df$ is of class
$C^{k-1}$, and so $g$ is of class $C^{j+1}$. By induction $g$ is of class $C^k$.
:::

:::{prf:corollary} Open maps and diffeomorphisms
:label: cor-diffeomorphisms

Let $1\le k\le\infty$, let $W\subseteq X$ be open, and let $f\colon W\to Y$ be a map of class $C^k$ such that $Df(x)$ is invertible for all $x\in W$.

1. The map $f$ takes open subsets of $W$ to open subsets of $Y$, and every point of $W$ has an open neighbourhood that $f$ maps homeomorphically onto an open subset of $Y$.
1. If $f$ is injective, then the inverse map $f(W)\to W$ is of class $C^k$ on the open set $f(W)$.
:::

:::{prf:proof}
(1) Let $O\subseteq W$ be open and $x\in O$. By {prf:ref}`thm-continuous-derivatives`(2) and {prf:ref}`thm-inverse-function`(1), applied to $f|_O$, there is an open neighbourhood $U\subseteq O$ of $x$ that $f$ maps homeomorphically onto an open set. So $f(O)$ is a
neighbourhood of $f(x)$ for every $x\in O$.

(2) By (1) the injective map $f$ is a homeomorphism from $W$ onto the open set $f(W)$. So {prf:ref}`thm-inverse-function`(2) applies with $U=W$.
:::

:::{prf:theorem} Maps with a surjective derivative
:label: thm-surjective-derivative

Let $W\subseteq X$ be open, $a\in W$, and let $f\colon W\to Y$ be strictly differentiable at $a$ such that $Df(a)\colon X\to Y$ is surjective. Then there are $K,\rho>0$ such that for every $y\in Y$ with
$\|y-f(a)\|\le\rho$ there is $x\in W$ with

$$
f(x)=y\qquad\text{and}\qquad\|x-a\|\le K\,\|y-f(a)\|.
$$

In particular $f$ maps every neighbourhood of $a$ to a neighbourhood of $f(a)$.
:::

:::{prf:proof}
Let $T=Df(a)$. By {prf:ref}`thm-open-mapping` there is $M>0$ such that every $y\in Y$ is of the form $y=Tu$ with $\|u\|\le M\|y\|$. Let $c=\frac1{2M}$. There is $r>0$ with $B[a,r]\subseteq W$ and
$\|f(x)-f(x')-T(x-x')\|\le c\|x-x'\|$ for all $x,x'\in B[a,r]$. In particular $f$ is continuous on $B[a,r]$. Let $K=2M$ and $\rho=\frac rK$, and let $y\in Y$ with $d=\|y-f(a)\|\le\rho$.

We construct a sequence in $B[a,r]$ with $x_0=a$ and

$$
\|y-f(x_n)\|\le2^{-n}d,\qquad\|x_{n+1}-x_n\|\le2^{-n}Md.
$$

If $x_0,\dots,x_n$ have been found, choose $u\in X$ with $Tu=y-f(x_n)$ and $\|u\|\le M\|y-f(x_n)\|\le2^{-n}Md$, and let $x_{n+1}=x_n+u$. Then $\|x_{n+1}-a\|\le\sum_{j\le n}2^{-j}Md\le2Md\le r$. Moreover
$y-f(x_{n+1})=-(f(x_{n+1})-f(x_n)-Tu)$, and so $\|y-f(x_{n+1})\|\le c\|u\|\le2^{-n-1}d$.

The sequence $(x_n)$ is a Cauchy sequence. Its limit $x$ satisfies $\|x-a\|\le2Md=K\|y-f(a)\|$ and $f(x)=y$. The last claim follows, because $\|x-a\|$ is small if $y$ is near $f(a)$.
:::

:::{prf:theorem} Implicit function theorem
:label: thm-implicit-function

Let $W\subseteq X\times Y$ be open, $(a,b)\in W$, and let $f\colon W\to Z$ be a map that is strictly differentiable at $(a,b)$, for example a map of class $C^1$. Suppose that the partial derivative $D_2f(a,b)\in B(Y,Z)$ is
invertible.

1. There are open neighbourhoods $U$ of $a$ in $X$ and $V$ of $b$ in $Y$ with $U\times V\subseteq W$ such that for every $x\in U$ there is exactly one $y\in V$ with $f(x,y)=f(a,b)$. The map
   $g\colon U\to V$ that takes $x$ to this $y$ is continuous and strictly differentiable at $a$, with $g(a)=b$ and

   $$
   Dg(a)=-D_2f(a,b)^{-1}\circ D_1f(a,b).
   $$

1. If $f$ is of class $C^k$ with $1\le k\le\infty$, then $U$ and $V$ can be chosen such that moreover $g$ is of class $C^k$, and $Dg(x)=-D_2f(x,g(x))^{-1}\circ D_1f(x,g(x))$ for all $x\in U$.
:::

:::{prf:proof}
(1) Let $c=f(a,b)$, $A=D_1f(a,b)$, and $B=D_2f(a,b)$. By {prf:ref}`thm-partial-derivatives`(1) we have $Df(a,b)(h,k)=Ah+Bk$. The map $\Phi\colon W\to X\times Z$, $\Phi(x,y)=(x,f(x,y))$, is strictly differentiable at $(a,b)$, with
$D\Phi(a,b)(h,k)=(h,Ah+Bk)$ ({prf:ref}`prop-derivative-linear-bilinear`). This operator is invertible, and its inverse is $(h,l)\mapsto(h,B^{-1}(l-Ah))$. By {prf:ref}`thm-inverse-function`(1) there is an open neighbourhood
$O\subseteq W$ of $(a,b)$ such that $\Phi$ is a homeomorphism from $O$ onto an open set $\Phi(O)$, and its inverse $\Psi$ is strictly differentiable at $(a,c)$. Since $\Phi$ does not change the first coordinate, $\Psi(x,z)=(x,\psi(x,z))$ with a map
$\psi\colon\Phi(O)\to Y$.

Let $U_0$ and $V$ be open neighbourhoods of $a$ and $b$ with $U_0\times V\subseteq O$. Let $U$ be the set of all $x\in U_0$ with $(x,c)\in\Phi(O)$ and $\psi(x,c)\in V$. This set is open, because $\psi$ is continuous, and it contains $a$, because $\psi(a,c)=b$.
Let $g(x)=\psi(x,c)$ for $x\in U$. Then $g(x)\in V$ and $f(x,g(x))=c$. If $y\in V$ satisfies $f(x,y)=c$, then $\Phi(x,y)=(x,c)=\Phi(x,g(x))$ with $(x,y),(x,g(x))\in O$, and so $y=g(x)$. The map $g$ is continuous, and it is strictly differentiable at $a$, with
$Dg(a)h=B^{-1}(0-Ah)$, by the chain rule ({prf:ref}`thm-chain-rule-normed`) and the formula for the inverse of $D\Phi(a,b)$.

(2) By {prf:ref}`prop-ck-maps` the map $\Phi$ is of class $C^k$. By {prf:ref}`thm-inverse-function`(2) we can choose $O$ such that $D\Phi$ is invertible at every point of $O$, and then $\Psi$ is of class $C^k$. So $\psi$ and $g$ are of class $C^k$. By
{prf:ref}`thm-partial-derivatives`(3) and {prf:ref}`prop-inversion-differentiable` we can also choose $O$ such that $D_2f(x,y)$ is invertible for all $(x,y)\in O$. By the chain rule the derivative of the constant map $x\mapsto f(x,g(x))$ on $U$ is
$D_1f(x,g(x))+D_2f(x,g(x))\circ Dg(x)=0$. This is the formula for $Dg(x)$.
:::

For the equation $F(p,x)=x$ the theorem gives the continuation of a fixed point in a family of maps
({prf:ref}`thm-continuation-of-fixed-points`).

:::{prf:theorem} Lagrange multipliers
:label: thm-lagrange-multipliers

Let $W\subseteq X$ be open, $a\in W$, and let $f\colon W\to Y$ and $\varphi\colon W\to\mathbb{R}$ be strictly differentiable at $a$. Suppose that the restriction of $\varphi$ to the set $\{x\in W:f(x)=f(a)\}$ has a local extremum at $a$.

1. If $Df(a)$ is surjective, then there is exactly one bounded linear functional $\Lambda$ on $Y$ with $D\varphi(a)=\Lambda\circ Df(a)$.
1. Let $Y=\mathbb{R}^n$ and $f=(f_1,\dots,f_n)$. Then there are real numbers $\lambda_0,\dots,\lambda_n$, not all $0$, with

   $$
   \lambda_0\,D\varphi(a)+\lambda_1\,Df_1(a)+\dots+\lambda_n\,Df_n(a)=0.
   $$

   If $Df_1(a),\dots,Df_n(a)$ are linearly independent, then $D\varphi(a)$ is a linear combination of them.
:::

:::{prf:proof}
By {prf:ref}`prop-derivative-linear-bilinear`(3) the map $F=(f,\varphi)\colon W\to Y\times\mathbb{R}$ is strictly differentiable at $a$ with the derivative $S=(Df(a),D\varphi(a))$. We claim that $S$ is not surjective. Otherwise
{prf:ref}`thm-surjective-derivative` shows that for every small $s\in\mathbb{R}$ there is $x_s\in W$ with $f(x_s)=f(a)$ and $\varphi(x_s)=\varphi(a)+s$, and $x_s$ tends to $a$ as $s$ tends to $0$. Since $s$ can be positive and negative, this contradicts the hypothesis.

(1) If $h\in X$ satisfies $Df(a)h=0$, then $D\varphi(a)h=0$. Otherwise the range of $S$ contains $\{0\}\times\mathbb{R}$, and since $Df(a)$ is surjective, $S$ is surjective. So there is a linear functional $\Lambda$ on $Y$ with $\Lambda(Df(a)h)=D\varphi(a)h$ for all
$h\in X$, and it is unique. By {prf:ref}`thm-open-mapping` there is $M$ such that every $y\in Y$ is of the form $Df(a)h$ with $\|h\|\le M\|y\|$. Then $|\Lambda(y)|\le\|D\varphi(a)\|M\|y\|$, so $\Lambda$ is bounded.

(2) The range of $S$ is a proper subspace of $\mathbb{R}^{n+1}$. So there is a nonzero linear functional $(y_1,\dots,y_n,s)\mapsto\lambda_1y_1+\dots+\lambda_ny_n+\lambda_0s$ that vanishes on it, by {prf:ref}`thm-bilinear-orthogonal-complement`(3) for the standard inner product. This is the first claim. If the $Df_i(a)$ are linearly
independent, then $\lambda_0\ne0$, and one can solve for $D\varphi(a)$.
:::

:::{prf:example}
:label: ex-inverse-implicit-functions

1. Let $f(x,y)=x^2+y^2$ on $\mathbb{R}^2$, and let $a^2+b^2=1$. If $b\ne0$, then $D_2f(a,b)$ is the multiplication by $2b$, and {prf:ref}`thm-implicit-function` applies. The map $g$ is $x\mapsto\sqrt{1-x^2}$ or $x\mapsto-\sqrt{1-x^2}$ near $a$, and
   $g'(a)=-\frac ab$. At the point $(1,0)$ the theorem does not apply. For $x<1$ near $1$ the equation $x^2+y^2=1$ has two solutions $y$ near $0$, and for $x>1$ it has none.
1. The map $\exp\colon\mathbb{C}\to\mathbb{C}$ has at $z$ the derivative $h\mapsto\exp(z)h$ ({prf:ref}`thm-exponential-derivative`(3)). It is of class $C^1$ for the real normed space $\mathbb{C}$, and its derivatives are invertible. So it is an open map
   by {prf:ref}`cor-diffeomorphisms` (compare {prf:ref}`thm-open-mapping-holomorphic`), and it is injective near every point, but not on $\mathbb{C}$, because $\exp(z+2\pi i)=\exp(z)$ ({prf:ref}`prop-exponential-logarithm-powers`(5)).
1. Let $f(t)=t+2t^2\sin\frac1t$ for $t\ne0$ and $f(0)=0$. By {prf:ref}`ex-derivatives`(2) this function is differentiable on $\mathbb{R}$, with $f'(0)=1$ and $f'(t)=1+4t\sin\frac1t-2\cos\frac1t$ for $t\ne0$. For $n\ge1$ we have
   $f'(\frac1{2\pi n})=-1$ and $f'(\frac1{(2n+1)\pi})=3$. So $f$ is not monotone in any neighbourhood of $0$ ({prf:ref}`thm-derivative-monotone`(1)), and hence it is not injective there ({prf:ref}`thm-injective-continuous-order`). In {prf:ref}`thm-inverse-function` it
   is not enough that $f$ is differentiable.
1. The function $f(t)=t^3$ is a homeomorphism from $\mathbb{R}$ onto $\mathbb{R}$, although $f'(0)=0$. Its inverse is not differentiable at $0$ ({prf:ref}`thm-derivative-inverse-function`).
1. Let $A$ be a real symmetric $n\times n$ matrix with $n\ge1$, and let $\varphi(x)=\langle Ax,x\rangle$ and $f(x)=\langle x,x\rangle$ on $\mathbb{R}^n$. The unit sphere is compact, so $\varphi$ takes its greatest value on it at a point $a$ ({prf:ref}`thm-heine-borel`
   and {prf:ref}`thm-extreme-values`). Here $D\varphi(a)h=2\langle Aa,h\rangle$ and $Df(a)h=2\langle a,h\rangle$, and $Df(a)\neq0$. By {prf:ref}`thm-lagrange-multipliers` there is $\lambda\in\mathbb{R}$ with $Aa=\lambda a$. So every real symmetric matrix has a real
   eigenvalue ({prf:ref}`def-eigenvalue`); compare {prf:ref}`thm-finite-dimensional-spectral-theorem`.
:::

% history

In 1903 Goursat gave a proof by successive approximations of the known theorem on the existence of implicit functions. He refers to the method that Picard had used for differential equations, and he assumes that the functions and their partial derivatives with respect to the unknowns are continuous
and that the functional determinant is not zero (pp. 184–192 of {cite}`Goursat1903`). The contraction principle is an abstract form of this method.

The history of {prf:ref}`thm-surjective-derivative` is reported here according to Dontchev. Lyusternik considered in 1934 a map between Banach spaces that is differentiable near one of its zeros,
with a derivative that is continuous and surjective at this point. He determined the tangent manifold of the set of zeros there, and he obtained from this an abstract form of the rule of
Lagrange multipliers (p. 45 of {cite}`Dontchev1996`). Graves proved in 1950, by an iteration like the one on this page, a theorem on continuous maps whose increments differ little from those of a
surjective operator; it contains {prf:ref}`thm-surjective-derivative`. Strict derivatives were formally introduced by Leach in 1961 (pp. 46–47 of {cite}`Dontchev1996`).

The page follows the lecture notes of Freed, where the inverse function theorem and the implicit function theorem are proved for maps of the classes $C^1$ and $C^k$ between Banach spaces (Theorems 11.22 and 13.20, Corollary 11.35 of {cite}`Freed2019`). The same theorems are in the book of
Benyamini and Lindenstrauss (Theorems 4.4 and 4.5 of {cite}`BenyaminiLindenstrauss2000`), and for maps between the spaces $\mathbb{R}^n$ in the textbook of Rudin (Theorems 9.24, 9.25, and 9.28 of {cite}`Rudin1976`). On Lagrange multipliers Freed proves the part that concerns linear maps:
if $Df(a)$ is surjective, as his proof supposes, then $D\varphi(a)$ vanishes on the kernel of $Df(a)$ if and only if it factors through $Df(a)$ (Theorem 8.21 of {cite}`Freed2019`). The versions in which the map is only strictly
differentiable at the given point are those of Mathlib.

% formalisation-note

The files and folders of Mathlib that are named here are in the folder `Mathlib/Analysis/Calculus`. The inverse function theorem is in the folder `InverseFunctionTheorem`, by Yury Kudryashov and Sébastien Gouëzel and, for maps of class $C^k$, by Heather Macbeth. The maps in {prf:ref}`lem-perturbed-isomorphism` are called `ApproximatesLinearOn` there. The implicit function theorem is in the
file `Implicit.lean` by Yury Kudryashov, for surjective derivatives with a complemented kernel, and in the folder `ImplicitFunction` by A. Tucker, where the case of a map on a product is deduced. For maps of class $C^k$ it is in `ImplicitContDiff.lean` by Winston Yin. The theorem on Lagrange multipliers is in
`LagrangeMultipliers.lean` by Yury Kudryashov. Except for the versions for the classes $C^k$, these theorems are proved for maps that are strictly differentiable at one point.

Two parts of this page were not found in Mathlib, but they are in Tau Ceti, in the folder `TauCeti/Analysis/Calculus`, by the Tau Ceti contributors. The formula for the derivative of the inversion on $B(X,Y)$ ({prf:ref}`prop-inversion-differentiable`) is in
`ContinuousLinearMapInverse.lean`. The statement that the implicit function of a map of class $C^\infty$ is of class $C^\infty$ on a neighbourhood of the point ({prf:ref}`thm-implicit-function`(2)) is in `ImplicitFunction/Basic.lean`.
