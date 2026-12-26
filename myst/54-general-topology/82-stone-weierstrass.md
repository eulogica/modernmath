(sec-stone-weierstrass)=
# The Stone–Weierstrass theorem

An algebra of continuous functions on a compact space is dense in the space of all continuous functions if it separates the
points and does not vanish identically at any point ({prf:ref}`thm-stone-weierstrass`). For complex-valued functions it has
to contain the complex conjugates of its elements too ({prf:ref}`thm-stone-weierstrass-complex`). The proof has two steps.
A closed algebra of bounded real-valued functions contains the maximum and the minimum of two of its elements
({prf:ref}`prop-closed-subalgebra-lattice`), because the function $|t|$ is a uniform limit of polynomials on bounded
intervals ({prf:ref}`lem-square-root-polynomials`). A set of functions with this property is dense if it contains enough
functions for any two points ({prf:ref}`thm-lattice-approximation`). There are versions of the theorem for the
compact-open topology ({prf:ref}`cor-stone-weierstrass-compact-open`) and for functions that vanish at infinity
({prf:ref}`cor-stone-weierstrass-vanishing`). The most important special cases are the approximation by polynomials
({prf:ref}`thm-weierstrass-approximation`) and the approximation of functions on a product by sums of products
({prf:ref}`cor-approximation-products`).

Throughout, $\mathbb{F}$ is one of the fields $\mathbb{R}$ and $\mathbb{C}$. For a topological space $X$ the set $C(X,\mathbb{F})$
is an algebra over $\mathbb{F}$ with the pointwise operations. If $X$ is a compact space, it carries the norm
$\|f\|_\infty=\sup_{x\in X}|f(x)|$ ({prf:ref}`prop-bounded-continuous-normed`). Compact spaces need not be Hausdorff
spaces.

:::{prf:definition} Separating points
:label: def-separating-functions

1. Let $X$ and $Y$ be sets. A set $H$ of maps $X\to Y$ *separates the points of $X$* if for any two distinct points
   $x,y\in X$ there is $f\in H$ with $f(x)\neq f(y)$. For $Y=\mathbb{F}$, the set $H$ *vanishes nowhere* if for every
   $x\in X$ there is $f\in H$ with $f(x)\neq0$.
1. Let $X$ be a topological space. A *subalgebra* of $C(X,\mathbb{F})$ is a linear subspace $A$ with $fg\in A$ for
   all $f,g\in A$. It need not contain the constant functions. A subalgebra $A$ of $C(X,\mathbb{C})$ is *self-adjoint* if
   $\overline{f}\in A$ for all $f\in A$.

:::

A subalgebra that contains the constant function $1$ vanishes nowhere.

:::{prf:lemma} Polynomials that approximate the absolute value
:label: lem-square-root-polynomials

Let $p_0=0$ and $p_{n+1}(t)=p_n(t)+\tfrac12\bigl(t-p_n(t)^2\bigr)$ for $n\ge0$. The $p_n$ are polynomials with real
coefficients and $p_n(0)=0$. For $n\ge1$ and $t\in[0,1]$ we have
$$
0\le\sqrt{t}-p_n(t)\le\frac{2}{n}.
$$
For $c>0$ the polynomials $q_n(t)=c\,p_n(t^2/c^2)$ satisfy $q_n(0)=0$ and $\bigl||t|-q_n(t)\bigr|\le2c/n$ for all
$t\in[-c,c]$ and $n\ge1$.
:::

:::{prf:proof}
Let $t\in[0,1]$ and $s=\sqrt{t}$. We show by induction on $n$ that
$$
0\le s-p_n(t)\le\frac{2s}{2+ns}.
$$
For $n=0$ this is clear. Let it hold for $n$. Then $0\le p_n(t)\le s\le1$, because $2s/(2+ns)\le s$. We have
$s-p_{n+1}(t)=(s-p_n(t))\bigl(1-\tfrac12(s+p_n(t))\bigr)$, and the second factor is at least $1-s\ge0$ and at most
$1-\tfrac12s$. So
$$
0\le s-p_{n+1}(t)\le\frac{2s\,(1-\frac12s)}{2+ns}\le\frac{2s}{2+(n+1)s},
$$
where the last inequality holds because
$(1-\tfrac12s)(2+(n+1)s)=2+ns-\tfrac12(n+1)s^2\le2+ns$. This proves the claim for $n+1$. Since $2s/(2+ns)\le2/n$ for $n\ge1$,
the first estimate follows. For $t\in[-c,c]$ we have $|t|=c\sqrt{t^2/c^2}$, and this gives the second one.
:::

:::{prf:proposition} Lattice operations in closed algebras of functions
:label: prop-closed-subalgebra-lattice

Let $X$ be a topological space and $A$ a closed subset of $C_b(X,\mathbb{R})$ that is a subalgebra of $C(X,\mathbb{R})$. If
$f,g\in A$, then the functions $|f|$, $\max(f,g)$, and $\min(f,g)$ belong to $A$.
:::

:::{prf:proof}
Let $f\in A$ and $c=\|f\|_\infty$. If $c=0$, then $|f|=f$. Let $c>0$, and let $q_n$ be the polynomials of
{prf:ref}`lem-square-root-polynomials`. Since $q_n(0)=0$, the function $q_n\circ f$ is a linear combination of the powers $f^k$
with $k\ge1$, so it belongs to $A$. We have $\bigl\||f|-q_n\circ f\bigr\|_\infty\le2c/n$, and $A$ is closed, so $|f|\in A$. The
other claims follow from $\max(f,g)=\tfrac12(f+g+|f-g|)$ and $\min(f,g)=\tfrac12(f+g-|f-g|)$.
:::

:::{prf:theorem} Approximation by lattices of functions
:label: thm-lattice-approximation

Let $X$ be a compact space and $L\subseteq C(X,\mathbb{R})$ a nonempty set with $\max(f,g)\in L$ and $\min(f,g)\in L$ for all
$f,g\in L$.

1. A function $f\in C(X,\mathbb{R})$ belongs to the closure of $L$ if and only if for all $x,y\in X$ and $\varepsilon>0$
   there is $g\in L$ with $|f(x)-g(x)|<\varepsilon$ and $|f(y)-g(y)|<\varepsilon$.
1. If for all $x,y\in X$ and $a,b\in\mathbb{R}$, with $a=b$ if $x=y$, there is $g\in L$ with $g(x)=a$ and $g(y)=b$, then $L$ is
   dense in $C(X,\mathbb{R})$.

:::

:::{prf:proof}
(1) The condition is clearly necessary. Let it hold, and let $\varepsilon>0$. If $X$ is empty, the claim is clear, because $L$ is
not empty. For $x,y\in X$ let $g_{x,y}\in L$ be a function as in the condition. Fix $x$. The open sets
$\{z\in X:g_{x,y}(z)>f(z)-\varepsilon\}$ for $y\in X$ contain $y$, so finitely many of them cover $X$, say for $y_1,\dots,y_m$. Let
$h_x=\max(g_{x,y_1},\dots,g_{x,y_m})$. Then $h_x\in L$, $h_x(z)>f(z)-\varepsilon$ for all $z\in X$, and $h_x(x)<f(x)+\varepsilon$. The open
sets $\{z\in X:h_x(z)<f(z)+\varepsilon\}$ for $x\in X$ contain $x$, so finitely many of them cover $X$, say for $x_1,\dots,x_n$. The
function $h=\min(h_{x_1},\dots,h_{x_n})$ belongs to $L$, and $f(z)-\varepsilon<h(z)<f(z)+\varepsilon$ for all $z\in X$. So
$\|f-h\|_\infty\le\varepsilon$.

(2) This follows from (1) with $a=f(x)$ and $b=f(y)$.
:::

:::{prf:theorem} Stone–Weierstrass theorem, real case
:label: thm-stone-weierstrass

Let $X$ be a compact space and $A$ a subalgebra of $C(X,\mathbb{R})$.

1. If $A$ separates the points of $X$ and vanishes nowhere, then $A$ is dense in $C(X,\mathbb{R})$. In particular this holds
   if $A$ separates the points of $X$ and contains the constant functions.
1. A function $f\in C(X,\mathbb{R})$ belongs to the closure of $A$ if and only if it has the following two properties. If
   $x,y\in X$ are points with $g(x)=g(y)$ for all $g\in A$, then $f(x)=f(y)$. If $x\in X$ is a point with $g(x)=0$ for all
   $g\in A$, then $f(x)=0$.

:::

:::{prf:proof}
(2) For $x,y\in X$ let $A_{x,y}=\{(g(x),g(y)):g\in A\}$. This is a linear subspace of $\mathbb{R}^2$ that is closed under the
coordinatewise product. If its dimension is $1$, let $(a,b)$ be a nonzero element. Then $(a^2,b^2)=\lambda(a,b)$ for some
$\lambda\in\mathbb{R}$, so $a,b\in\{0,\lambda\}$. So $A_{x,y}$ is one of the subspaces $\{(0,0)\}$, $\mathbb{R}\times\{0\}$,
$\{0\}\times\mathbb{R}$, $\{(a,a):a\in\mathbb{R}\}$, and $\mathbb{R}^2$. It follows that $f$ has the two properties if and only if
$(f(x),f(y))\in A_{x,y}$ for all $x,y\in X$.

If $f$ belongs to the closure of $A$, then $(f(x),f(y))$ belongs to the closure of the linear subspace $A_{x,y}$ of
$\mathbb{R}^2$, which is closed. So $f$ has the two properties. Conversely, let $f$ have them. The sum, the scalar multiples, and
the product are continuous on $C(X,\mathbb{R})$ ({prf:ref}`prop-bounded-continuous-normed`), so the closure $\overline{A}$ is
a closed subalgebra. By {prf:ref}`prop-closed-subalgebra-lattice` it contains the maximum and the minimum of two of
its elements. For $x,y\in X$ there is $g\in A$ with $g(x)=f(x)$ and $g(y)=f(y)$. So $f$ belongs to the closure of $\overline{A}$, which
is $\overline{A}$, by {prf:ref}`thm-lattice-approximation`.

(1) In this case all $f\in C(X,\mathbb{R})$ have the two properties in (2).
:::

If $A$ contains the constant functions, {prf:ref}`thm-stone-weierstrass`(2) says that the closure of $A$ consists of the
continuous functions that are constant on the classes of the equivalence relation on $X$ for which $x$ and $y$ are equivalent
if $g(x)=g(y)$ for all $g\in A$.

:::{prf:theorem} Stone–Weierstrass theorem, complex case
:label: thm-stone-weierstrass-complex

Let $X$ be a compact space and $A$ a self-adjoint subalgebra of $C(X,\mathbb{C})$ that separates the points of $X$ and vanishes
nowhere. Then $A$ is dense in $C(X,\mathbb{C})$.
:::

:::{prf:proof}
Let $B=A\cap C(X,\mathbb{R})$. This is a subalgebra of $C(X,\mathbb{R})$. For $f\in A$ the functions
$\operatorname{Re}f=\tfrac12(f+\overline{f})$ and $\operatorname{Im}f=\tfrac1{2i}(f-\overline{f})$ belong to $B$. So $B$ separates the points of $X$
and vanishes nowhere, because $A$ does. By {prf:ref}`thm-stone-weierstrass`(1) the set $B$ is dense in $C(X,\mathbb{R})$. So $A$,
which contains $B+iB$, is dense in $C(X,\mathbb{C})$.
:::

:::{prf:corollary} Approximation on compact subsets
:label: cor-stone-weierstrass-compact-open

Let $X$ be a topological space and $A$ a subalgebra of $C(X,\mathbb{F})$ that separates the points of $X$ and vanishes nowhere. For
$\mathbb{F}=\mathbb{C}$ let $A$ also be self-adjoint. Then $A$ is dense in $C(X,\mathbb{F})$ for the compact-open topology. In other
words, for all $f\in C(X,\mathbb{F})$, compact sets $K\subseteq X$, and $\varepsilon>0$ there is $g\in A$ with
$|f(x)-g(x)|<\varepsilon$ for all $x\in K$.
:::

:::{prf:proof}
The restrictions $g|_K$ with $g\in A$ form a subalgebra of $C(K,\mathbb{F})$ that separates the points of $K$ and vanishes nowhere,
and it is self-adjoint for $\mathbb{F}=\mathbb{C}$. By {prf:ref}`thm-stone-weierstrass` and {prf:ref}`thm-stone-weierstrass-complex` there
is $g\in A$ with $|f(x)-g(x)|<\varepsilon$ for all $x\in K$. The compact-open topology is the topology of compact convergence
({prf:ref}`thm-compact-open-compact-convergence`), and finite unions of compact sets are compact
({prf:ref}`prop-compact-sets`). So the sets of the functions $g$ with $|f(x)-g(x)|<\varepsilon$ for all $x\in K$ form a
fundamental system of neighbourhoods of $f$ ({prf:ref}`prop-s-convergence`(1)).
:::

:::{prf:corollary} Approximation of functions vanishing at infinity
:label: cor-stone-weierstrass-vanishing

Let $X$ be a topological space and $A\subseteq C_0(X,\mathbb{F})$ a subalgebra of $C(X,\mathbb{F})$ that separates the points of $X$ and
vanishes nowhere. For $\mathbb{F}=\mathbb{C}$ let $A$ also be self-adjoint. Then $A$ is dense in $C_0(X,\mathbb{F})$ for the norm
$\|\cdot\|_\infty$.
:::

:::{prf:proof}
For $g\in C_0(X,\mathbb{F})$ let $\tilde{g}\in C(X^{+},\mathbb{F})$ be the extension with $\tilde{g}(\infty)=0$
({prf:ref}`prop-vanishing-one-point`). The functions $\tilde{g}+\lambda$ with $g\in A$ and $\lambda\in\mathbb{F}$ form a subalgebra
$B$ of $C(X^{+},\mathbb{F})$ that contains the constant functions. It separates the points of $X$, because $A$ does. For $x\in X$ there
is $g\in A$ with $g(x)\neq0=\tilde{g}(\infty)$, so $B$ separates the points of $X^{+}$. For $\mathbb{F}=\mathbb{C}$ it is self-adjoint. The space
$X^{+}$ is compact ({prf:ref}`thm-one-point-compactification`), so $B$ is dense in $C(X^{+},\mathbb{F})$ by
{prf:ref}`thm-stone-weierstrass` and {prf:ref}`thm-stone-weierstrass-complex`. Let $f\in C_0(X,\mathbb{F})$ and $\varepsilon>0$. There are
$g\in A$ and $\lambda\in\mathbb{F}$ with $\|\tilde{f}-\tilde{g}-\lambda\|_\infty\le\varepsilon$. The value at $\infty$ gives $|\lambda|\le\varepsilon$, so
$\|f-g\|_\infty\le2\varepsilon$.
:::

:::{prf:theorem} Approximation by polynomials
:label: thm-weierstrass-approximation

1. (Weierstrass approximation theorem) Let $a\le b$ be real numbers and $f\colon[a,b]\to\mathbb{F}$ a continuous function. For
   every $\varepsilon>0$ there is a polynomial $p$ with coefficients in $\mathbb{F}$ such that $|f(t)-p(t)|\le\varepsilon$ for all
   $t\in[a,b]$.
1. Let $K\subseteq\mathbb{R}^n$ be a compact set and $f\colon K\to\mathbb{F}$ a continuous function. For every $\varepsilon>0$ there is
   a polynomial $p$ in $n$ variables with coefficients in $\mathbb{F}$ such that $|f(x)-p(x)|\le\varepsilon$ for all $x\in K$.
1. Let $K\subseteq\mathbb{C}^n$ be a compact set and $f\colon K\to\mathbb{C}$ a continuous function. For every $\varepsilon>0$ there is
   a polynomial $p$ in $2n$ variables with complex coefficients such that
   $|f(z)-p(z_1,\dots,z_n,\overline{z_1},\dots,\overline{z_n})|\le\varepsilon$ for all $z\in K$.

:::

:::{prf:proof}
In (2) and (3) the given polynomials define functions on $K$ that form a subalgebra of $C(K,\mathbb{F})$, with $\mathbb{F}=\mathbb{C}$ in
(3). It contains the constant functions and the coordinate functions, so it separates the points of $K$. If
$\mathbb{F}=\mathbb{C}$, it is self-adjoint. In (2) this holds because the coordinates of the points of $K$ are real. So
{prf:ref}`thm-stone-weierstrass` and {prf:ref}`thm-stone-weierstrass-complex` give the claims. Finally, (1) is a case of (2).
:::

:::{prf:corollary} Approximation on products
:label: cor-approximation-products

Let $(X_i)_{i\in I}$ be a family of compact spaces and $X=\prod_{i\in I}X_i$. The finite sums of functions of the form
$$
x\mapsto\prod_{i\in J}u_i(x_i),
$$
where $J\subseteq I$ is finite and $u_i\in C(X_i,\mathbb{F})$ for $i\in J$, form a dense subset of $C(X,\mathbb{F})$. In particular, if
$Y$ and $Z$ are compact spaces, then for all $f\in C(Y\times Z,\mathbb{F})$ and $\varepsilon>0$ there are $n\in\mathbb{N}$,
$u_1,\dots,u_n\in C(Y,\mathbb{F})$, and $v_1,\dots,v_n\in C(Z,\mathbb{F})$ with
$\bigl|f(y,z)-\sum_{k=1}^{n}u_k(y)v_k(z)\bigr|\le\varepsilon$ for all $(y,z)\in Y\times Z$.
:::

:::{prf:proof}
The space $X$ is compact ({prf:ref}`thm-tychonoff`). Let $A$ be the set of the given sums. For $\mathbb{F}=\mathbb{C}$ it
contains $u+iv$ if $u$ and $v$ are such sums with real-valued functions $u_i$, so it suffices to treat $\mathbb{F}=\mathbb{R}$. The set
$A$ is a subalgebra of $C(X,\mathbb{R})$ that contains the constant functions. Let $x,y\in X$ be points with $g(x)=g(y)$ for all
$g\in A$, and let $f\in C(X,\mathbb{R})$. By {prf:ref}`thm-stone-weierstrass`(2) we have to show that $f(x)=f(y)$. We have
$u(x_i)=u(y_i)$ for all $i\in I$ and $u\in C(X_i,\mathbb{R})$. For a finite set $J\subseteq I$ let $z^J\in X$ be the point with the
coordinates $y_i$ for $i\in J$ and $x_i$ for $i\in I\setminus J$. If $j\in I\setminus J$, the points $z^J$ and $z^{J\cup\{j\}}$ differ at most
in the coordinate with index $j$, and $f$ is a continuous function of this coordinate if the other ones are fixed. So
$f(z^J)=f(z^{J\cup\{j\}})$. By induction $f(z^J)=f(x)$ for all finite sets $J\subseteq I$. Every neighbourhood of $y$ contains a
set of the form $\{z\in X:z_i\in U_i\text{ for }i\in J\}$ with a finite set $J$ and open sets $U_i$ with $y_i\in U_i$, and this set
contains $z^J$. So $f(y)=f(x)$, because $f$ is continuous.
:::

:::{prf:example}
:label: ex-stone-weierstrass

1. Let $\mathbb{T}=\{z\in\mathbb{C}:|z|=1\}$. The polynomials in $z$ form a subalgebra of $C(\mathbb{T},\mathbb{C})$ that separates the
   points of $\mathbb{T}$ and contains the constant functions, but it is not dense. For every polynomial $p$ we have
   $$
   \frac{1}{2\pi}\int_0^{2\pi}\bigl(e^{-it}-p(e^{it})\bigr)e^{it}\,dt=1,
   $$
   so $\sup_{z\in\mathbb{T}}|\overline{z}-p(z)|\ge1$. So the condition that $A$ is self-adjoint cannot be omitted in
   {prf:ref}`thm-stone-weierstrass-complex`. The linear combinations of the functions $z^n$ with $n\in\mathbb{Z}$ form a self-adjoint
   subalgebra, because $\overline{z}=z^{-1}$ on $\mathbb{T}$. So they are dense in $C(\mathbb{T},\mathbb{C})$. They are the
   *trigonometric polynomials* $\sum_{|n|\le N}c_ne^{int}$ in $t$.
1. The polynomials $p$ with $p(-t)=p(t)$ do not separate the points of $[-1,1]$. They are the polynomials in $t^2$. By
   {prf:ref}`thm-stone-weierstrass`(2) their closure in $C([-1,1],\mathbb{R})$ is the set of the continuous functions $f$ with
   $f(-t)=f(t)$ for all $t$.
1. The functions $f\in C([0,1],\mathbb{R})$ with $f(0)=0$ form a closed subalgebra that separates the points of $[0,1]$ and is not
   equal to $C([0,1],\mathbb{R})$. So the condition that $A$ vanishes nowhere cannot be omitted in {prf:ref}`thm-stone-weierstrass`(1).
1. The functions $f\in C_b(\mathbb{R},\mathbb{R})$ for which $\lim_{t\to\infty}f(t)$ and $\lim_{t\to-\infty}f(t)$ exist in $\mathbb{R}$ form
   a closed subalgebra of $C_b(\mathbb{R},\mathbb{R})$ that separates the points of $\mathbb{R}$ and contains the constant functions. It does not
   contain the function $\sin$. So {prf:ref}`thm-stone-weierstrass` does not hold for bounded continuous functions on noncompact spaces.
   A polynomial that is bounded on $\mathbb{R}$ is constant. So a bounded continuous function on $\mathbb{R}$ that is not constant is not a
   uniform limit of polynomials on $\mathbb{R}$.

:::

% history

Weierstrass proved in 1885 that a bounded continuous real-valued function on the line is a uniform
limit of polynomials on every bounded interval (Theorem (B), p. 636 of {cite}`Weierstrass1885`;
notes to Section 3.2 of {cite}`Engelking1989`). The second part of the paper has the same result
for continuous periodic functions and finite Fourier series (Theorem (D), p. 801 of
{cite}`Weierstrass1885`). In the French translation of 1886 he first approximates the function by
entire functions, which are integrals with a kernel like $e^{-x^2}$, and then approximates these
by partial sums of their power series (Theorems (A) and (B), pp. 108–109 of
{cite}`Weierstrass1886`). A note of Bernstein of 1912 gives a proof with Bernoulli's law of large
numbers: for a continuous function $f$ on $[0,1]$, the polynomials
$\sum_{m=0}^{n}f(m/n)\binom{n}{m}x^m(1-x)^{n-m}$ converge uniformly to $f$
{cite:p}`Bernstein1912`.

In 1937 Stone proved the general theorem in the case of real-valued functions on compact Hausdorff
spaces, for closed algebras that contain the constant functions (Theorem 82 of {cite}`Stone1937`).
He split Weierstrass's theorem in two parts. By the first one, every continuous function on an
interval is a uniform limit of functions that are obtained from the variable and the real numbers
by algebraic operations and absolute values. The second one is the approximation of $|t|$ by
polynomials (p. 467 of {cite}`Stone1937`). Stone also proved that the closure of an algebra
consists of the functions that factor through the quotient of the space on which the algebra
separates the points (Theorem 84 of {cite}`Stone1937`). He gave a simpler proof in a paper of 1948
(Theorem 5, pp. 177–178 of {cite}`Stone1948Weierstrass`; notes to Section 3.2 of
{cite}`Engelking1989`). The approach through lattices of functions develops an idea that Lebesgue
used in a proof of Weierstrass's theorem (Chapter X, Historical Note of {cite}`Bourbaki1989b`).

In 1947 Hewitt published a version for the bounded continuous functions on a completely regular
space, in which the condition on points is replaced by a condition on the pairs of closed sets
that a continuous function separates completely (Theorem 1, p. 421 of {cite}`Hewitt1947`; Problem
44A and p. 321 of {cite}`Willard1970`). He also showed that the theorem fails in its original
form for every completely regular space that is not compact (Theorem 3, p. 423 of
{cite}`Hewitt1947`; Exercise 3.2.K of {cite}`Engelking1989`). In 1959 de Branges gave a proof
with measures and the Krein–Milman theorem, for the complex-valued functions that vanish at
infinity on a locally compact Hausdorff space (pp. 822–824 of {cite}`deBranges1959`). It is the
one in Conway's book (Theorem V.8.1 of {cite}`Conway1985`).

The page follows Bourbaki (Chapter X, §4 of {cite}`Bourbaki1989b`), Engelking (Section 3.2 of
{cite}`Engelking1989`), and Rudin (Theorems 7.26 to 7.33 of {cite}`Rudin1976`). Kelley calls the
theorem the most useful known result on the algebra $C(X,\mathbb{R})$ (Chapter 7, Problem R of
{cite}`Kelley1975`).

% formalisation-note

The statements are formalised in Mathlib, in files of the folder `Topology/ContinuousMap`:
`StoneWeierstrass.lean` (by Kim Morrison and Heather Macbeth), `Weierstrass.lean` (by Kim Morrison), and
`Algebra.lean` (by Kim Morrison and Nicolò Cavalleri). In Mathlib the approximation by polynomials on an interval is
proved first, with Bernstein polynomials, and the approximation of $|t|$ is deduced from it. The subalgebras there contain the
constant functions.
