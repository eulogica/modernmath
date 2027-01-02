(sec-poincare-bendixson-theorem)=
# The Poincaré–Bendixson theorem

The Poincaré–Bendixson theorem describes what a bounded solution of an autonomous differential equation in the plane does after a long
time. If it does not come near an equilibrium, then it is periodic or spirals towards a periodic solution.

The reason is that a curve in the plane can separate. When the solution crosses a short segment twice, the piece of the solution between
the two crossings and the piece of the segment between them form a closed curve, which the solution cannot cross again. So the solution
crosses the segment in points that move in one direction. In three dimensions, and on the torus, this is false.

The theorem shows that there are periodic solutions: one only has to find a bounded region without equilibria that no solution leaves. The
van der Pol equation $x''-\mu(1-x^2)x'+x=0$ with $\mu>0$ is a model of an electric circuit that oscillates by itself. It has exactly one
periodic solution other than $0$ up to translations of the time, and all solutions except $0$ approach it.

This page contains the following statements.

* {prf:ref}`def-transversal-segment`, {prf:ref}`lem-crossings-of-a-transversal`, and {prf:ref}`lem-monotone-crossings`: segments that the
  solutions cross in one direction, and the order of the crossings.
* {prf:ref}`prop-limit-sets-and-transversals`: a limit set meets such a segment in at most one point.
* {prf:ref}`thm-poincare-bendixson` and {prf:ref}`thm-limit-sets-in-the-plane`: the Poincaré–Bendixson theorem, and the limit sets with
  finitely many equilibria.
* {prf:ref}`cor-trapping-regions` and {prf:ref}`thm-equilibria-inside-closed-orbits`: closed orbits in regions that no solution leaves, and
  equilibria inside closed orbits.
* {prf:ref}`thm-bendixson-dulac-criterion`: a criterion for the absence of closed orbits.
* {prf:ref}`thm-stability-of-planar-closed-orbits`: the return map of a closed orbit, and its stability.
* {prf:ref}`thm-lienard-equation`: Liénard's equation, and the van der Pol equation.
* {prf:ref}`ex-limit-cycle-in-polar-coordinates` and {prf:ref}`ex-predator-prey-with-limited-growth`: a limit cycle that can be computed,
  and the predator-prey equations with limited growth of the prey.

**Conventions.** On this page $O\subseteq\mathbb{R}^2$ is nonempty and open, and $f\colon O\to\mathbb{R}^2$ is a vector field of class
$C^1$. For $z\in O$ let $t\mapsto\varphi_t(z)$ be the maximal solution of $z'=f(z)$ with the value $z$ at the time $0$, and let $J(z)$ be
its interval ({prf:ref}`cor-flow-of-an-autonomous-equation`). The *orbit* of $z$ is the set of all $\varphi_t(z)$ with $t\in J(z)$, and its
*forward orbit* the set of those with $t\ge0$. An orbit is *closed* if it is the orbit of a periodic solution that is not constant. A set
is *invariant* if it is a union of orbits. If $[0,\infty)\subseteq J(z)$, then $\omega(z)$ is the set of all limits in $O$ of sequences
$\varphi_{t_n}(z)$ with $t_n\to\infty$, and if $(-\infty,0]\subseteq J(z)$, then $\alpha(z)$ is the set of the limits for $t_n\to-\infty$
({prf:ref}`def-limit-set`). For $v,w\in\mathbb{R}^2$ let $\det(v,w)$ be the determinant of the matrix with the columns $v$ and $w$. The
field $-f$ has the solutions $t\mapsto\varphi_{-t}(z)$. So every statement about $\omega(z)$ gives one about $\alpha(z)$.

A closed orbit $\Gamma$ is homeomorphic to a circle. By the Jordan curve theorem ({prf:ref}`thm-jordan-curve-theorem`) its complement in
the plane has one bounded component, the *interior* $\operatorname{int}\Gamma$, and one unbounded component, the *exterior*, and $\Gamma$
is the frontier of both. The set $D(\Gamma)=\Gamma\cup\operatorname{int}\Gamma$ is compact.

(sec-crossings-of-a-segment)=
## Crossings of a segment

:::{prf:definition} Transversal
:label: def-transversal-segment

A *transversal* of the field $f$ is a segment $\Sigma=\{a+s(b-a):0\le s\le1\}\subseteq O$ with $a\ne b$ and

$$
\det(b-a,f(z))\ne0\qquad\text{for all }z\in\Sigma .
$$

Its points other than $a$ and $b$ are its *inner* points. A *crossing time* of $z\in O$ is a time $t\in J(z)$ with $\varphi_t(z)\in\Sigma$.
:::

The determinant has the same sign at all points of $\Sigma$, by the intermediate value theorem. So all solutions cross $\Sigma$ from the
same side to the other one. If $f(z_0)\ne0$, then every short segment with the inner point $z_0$ whose direction is not that of $f(z_0)$ is
a transversal. Every transversal is contained in the set of the inner points of a longer one.

:::{prf:lemma} Crossings near a point
:label: lem-crossings-of-a-transversal

Let $\Sigma$ be a transversal.

1. A compact interval in $J(z)$ contains only finitely many crossing times of $z\in O$.
1. Let $z_0$ be an inner point of $\Sigma$, and let $\varepsilon>0$. There are an open neighbourhood $N\subseteq O$ of $z_0$ and a function
   $\tau\colon N\to(-\varepsilon,\varepsilon)$ of class $C^1$ with $\tau(z_0)=0$ and $\varphi_{\tau(z)}(z)\in\Sigma$ for all $z\in N$.
:::

:::{prf:proof}
Let $a$ and $b$ be the end points of $\Sigma$, and let $g(t,z)=\det(b-a,\varphi_t(z)-a)$. This function is of class $C^1$ on the open set
of all $(t,z)$ with $t\in J(z)$. It is $0$ if and only if $\varphi_t(z)$ lies on the line through $a$ and $b$. If $\varphi_t(z)\in\Sigma$,
then $\frac{\partial g}{\partial t}(t,z)=\det(b-a,f(\varphi_t(z)))\ne0$.

(1) The set of the crossing times in the compact interval is closed. By the last remark every crossing time is an isolated zero of
$g(\cdot,z)$. So the set is compact and discrete, and hence finite.

(2) By the implicit function theorem there are a neighbourhood $N$ of $z_0$ and a function $\tau$ of class $C^1$ on $N$ with values in
$(-\varepsilon,\varepsilon)$, $\tau(z_0)=0$, and $g(\tau(z),z)=0$. So $\varphi_{\tau(z)}(z)$ is a point of the line, and it depends
continuously on $z$. Since $z_0$ is an inner point, $\varphi_{\tau(z)}(z)\in\Sigma$ if $N$ is small.
:::

:::{prf:lemma} Crossings are monotone
:label: lem-monotone-crossings

Let $\Sigma$ be a transversal and $z\in O$.

1. If the orbit of $z$ is closed, then it meets $\Sigma$ in at most one point.
1. If the orbit of $z$ is not closed, and $t_1<t_2<t_3$ are consecutive crossing times of $z$, then $\varphi_{t_2}(z)$ lies strictly
   between $\varphi_{t_1}(z)$ and $\varphi_{t_3}(z)$ on $\Sigma$.
:::

:::{prf:proof}
Let $t_1<t_2$ be consecutive crossing times of $z$, and let $z_i=\varphi_{t_i}(z)$. Suppose that $z_1\ne z_2$. We show that the solution
does not meet the segment $[z_1,z_2]$ for $t>t_2$.

Let $A=\{\varphi_t(z):t_1\le t\le t_2\}$ and $C=A\cup[z_1,z_2]$. The solution is injective on $[t_1,t_2]$. Otherwise it would have a period
$p\le t_2-t_1$, and $t_1+p$ would be a crossing time in $(t_1,t_2]$ with the point $z_1\ne z_2$. Moreover $A$ meets $\Sigma$ only in $z_1$
and $z_2$. So $C$ is homeomorphic to a circle. Its complement has two components, and $C$ is the frontier of both. Let $S$ be the open
segment between $z_1$ and $z_2$, and let $H_+$ and $H_-$ be the open half-planes on the two sides of the line through $\Sigma$, where $f$
points into $H_+$ at the points of $\Sigma$.

*The two sides of $S$.* Let $y\in S$. A small open disc $B$ about $y$ does not meet $A$, and it meets the line only in points of $S$. So
$B\setminus C$ is the union of the half-discs $B\cap H_+$ and $B\cap H_-$. Each of them is connected and is contained in one component of
the complement of $C$, and since $y$ is in the frontier of both components, these are different. The component that contains the half-disc
in $H_+$ is the same for all points near $y$. Since $S$ is connected, it is the same for all $y\in S$. We call it $G_+$, and the other one
$G_-$. So for every $y\in S$ the points $\varphi_s(y)$ belong to $G_+$ for small $s>0$ and to $G_-$ for small $s<0$.

*The two ends of $A$.* For $t$ near $t_2$ with $t<t_2$ we have $\varphi_t(z)\in H_-$. Since the solution is injective on $[t_1,t_2]$, a
small open disc $B$ about $z_2$ meets $A$ only in points $\varphi_t(z)$ with $t$ near $t_2$. So $B\cap H_+$ does not meet $C$. It is
connected and contains points $\varphi_s(y)$ with $y\in S$ and small $s>0$. Hence $B\cap H_+\subseteq G_+$, and $\varphi_t(z)\in G_+$ for
small $t-t_2>0$. In the same way a small open disc $B$ about $z_1$ satisfies $B\cap H_-\subseteq G_-$, and $\varphi_t(z)\in G_-$ for small
$t_1-t>0$.

*The solution stays in $G_+$.* Suppose that it leaves $G_+$ after $t_2$, and let $s>t_2$ be the first time with $\varphi_s(z)\notin G_+$.
Then $\varphi_s(z)$ is in the frontier $C$ of $G_+$. It is not in $S$, because $\varphi_t(z)\in G_+$ for $t<s$ near $s$. So
$\varphi_s(z)=\varphi_r(z)$ with $t_1\le r\le t_2$, and $\varphi_{s-u}(z)=\varphi_{r-u}(z)$ for small $u>0$. The left-hand side is in
$G_+$. The right-hand side is in $A\subseteq C$ if $r>t_1$, and in $G_-$ if $r=t_1$. This is a contradiction. So $\varphi_t(z)\in G_+$ for
all $t>t_2$ in $J(z)$, and this proves the claim.

(1) Suppose that a closed orbit meets $\Sigma$ in more than one point. By {prf:ref}`lem-crossings-of-a-transversal`(1) there are
consecutive crossing times $t_1<t_2$ with $z_1\ne z_2$. But a periodic solution returns to $z_1$ after $t_2$, in contradiction to the
claim.

(2) If the orbit is not closed, then the solution is injective, because $f\ne0$ on $\Sigma$. So $z_1\ne z_2$. By the claim $z_3\in G_+$ and
$z_3\notin[z_1,z_2]$. The set $\Sigma\setminus[z_1,z_2]$ does not meet $C$. Its part beyond $z_1$ is connected. If it is not empty, then it
contains points near $z_1$, and by the second step small discs about these points contain points of $G_-$. Since the part is contained in
one component, it is contained in $G_-$. So $z_3$ lies beyond $z_2$.
:::

On the torus $\mathbb{R}^2/\mathbb{Z}^2$ the solutions of $x'=1$, $y'=\vartheta$ with an irrational number $\vartheta$ cross the circle
$x=0$ in the points $y_0+k\vartheta$, which are dense in this circle. So the lemma is false there. In $\mathbb{R}^3$ there are vector
fields for which such a torus is invariant.

:::{prf:proposition} Limit sets and transversals
:label: prop-limit-sets-and-transversals

Suppose that the forward orbit of $z\in O$ is contained in a compact subset $K$ of $O$.

1. The set $\omega(z)$ is nonempty, compact, connected, and contained in $K$. If $y\in\omega(z)$, then $J(y)=\mathbb{R}$ and the orbit of
   $y$ is contained in $\omega(z)$. The distance of $\varphi_t(z)$ from $\omega(z)$ tends to $0$ as $t\to\infty$.
1. The set $\omega(z)$ has at most one point in common with a transversal.
1. If $\omega(z)$ contains a closed orbit $\Gamma$, then $\omega(z)=\Gamma$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-solutions-leave-compact-sets`(3) the solution is defined for all $t\ge0$. The closure $S$ of the forward orbit is a
compact subset of $K$. By the continuity of the solutions in the initial values it is forward invariant, and $\varphi$ is a semiflow on
$S$. So {prf:ref}`thm-limit-set-of-a-trajectory-in-a-compact-set` applies. In particular $\varphi_n(\omega(z))=\omega(z)$ for all
$n\in\mathbb{N}$. If $y\in\omega(z)$, then there is $y_n\in\omega(z)$ with $\varphi_n(y_n)=y$. So the solution through $y$ is defined on
$[-n,\infty)$, and its values are in $\omega(z)$. This holds for all $n$.

(2) Let $\Sigma$ be a transversal, and let $y\in\omega(z)\cap\Sigma$. We may suppose that $y$ is an inner point, since we may replace
$\Sigma$ by a longer transversal. There are times $t_n\to\infty$ with $\varphi_{t_n}(z)\to y$. With the function $\tau$ of
{prf:ref}`lem-crossings-of-a-transversal`(2) the times $t_n+\tau(\varphi_{t_n}(z))$ are crossing times of $z$ for large $n$. They tend to
$\infty$, and the crossing points tend to $y$. By {prf:ref}`lem-crossings-of-a-transversal`(1) the crossing times $t\ge0$ of $z$ form a
sequence. By {prf:ref}`lem-monotone-crossings` the sequence of the crossing points is constant or strictly monotone on $\Sigma$. So it has
only one limit point, and $y$ is this point.

(3) Suppose that $\omega(z)\ne\Gamma$. Since $\omega(z)$ is connected and $\Gamma$ is closed, $\omega(z)\setminus\Gamma$ is not closed. So
there are points $y_n\in\omega(z)\setminus\Gamma$ with a limit $y\in\Gamma$. Let $\Sigma$ be a transversal with the inner point $y$. For
large $n$ the orbit of $y_n$ contains a point of $\Sigma$ by {prf:ref}`lem-crossings-of-a-transversal`(2). This point is in $\omega(z)$ by
(1), and it is not $y$, because $y_n$ does not belong to the orbit $\Gamma$ of $y$. This contradicts (2).
:::

(sec-the-poincare-bendixson-theorem)=
## The theorem

:::{prf:theorem} Poincaré–Bendixson theorem
:label: thm-poincare-bendixson

Suppose that the forward orbit of $z\in O$ is contained in a compact subset of $O$, and that $\omega(z)$ contains no equilibrium. Then
$\omega(z)$ is a closed orbit $\Gamma$, that is, the orbit of a periodic solution that is not constant. Either $\Gamma$ is the orbit of
$z$, or $z$ does not belong to $\Gamma$ and the solution $\varphi_t(z)$ approaches $\Gamma$ in the form of a spiral: the distance of
$\varphi_t(z)$ from $\Gamma$ tends to $0$ as $t\to\infty$, and for every transversal with an inner point $p\in\Gamma$ the solution crosses
it at infinitely many times $t_1<t_2<\cdots$ after the time $0$, and the crossing points are strictly monotone and tend to $p$.
:::

:::{prf:proof}
Let $y\in\omega(z)$. By {prf:ref}`prop-limit-sets-and-transversals`(1) the orbit of $y$ is contained in the compact set $\omega(z)$. So
$\omega(y)$ is not empty, and $\omega(y)\subseteq\omega(z)$. Let $w\in\omega(y)$. It is not an equilibrium. Let $\Sigma$ be a transversal
with the inner point $w$. As in the proof of {prf:ref}`prop-limit-sets-and-transversals`(2) there are crossing times of $y$ that tend to
$\infty$. The crossing points belong to $\omega(z)\cap\Sigma$, and this set has only one point. So the solution through $y$ is not
injective, and it is not constant. By {prf:ref}`prop-autonomous-solutions-ode`(3) it is periodic. So $\omega(z)$ contains a closed orbit
$\Gamma$, and $\omega(z)=\Gamma$ by {prf:ref}`prop-limit-sets-and-transversals`(3).

If $z\in\Gamma$, then $\Gamma$ is the orbit of $z$. Let $z\notin\Gamma$. Then the orbit of $z$ is not closed, because otherwise it would be
$\omega(z)$. The distance from $\Gamma$ tends to $0$ by {prf:ref}`prop-limit-sets-and-transversals`(1). Since $p\in\omega(z)$, there are
crossing times that tend to $\infty$ and whose crossing points tend to $p$. By {prf:ref}`lem-monotone-crossings`(2) the sequence of all
crossing points after the time $0$ is strictly monotone, and so it tends to $p$.
:::

:::{prf:theorem} Limit sets in the plane
:label: thm-limit-sets-in-the-plane

Suppose that the forward orbit of $z\in O$ is contained in a compact subset of $O$, and that $\omega(z)$ contains only finitely many
equilibria. Then exactly one of the following statements holds.

1. The set $\omega(z)$ consists of one equilibrium $e$, and $\varphi_t(z)\to e$ as $t\to\infty$.
1. The set $\omega(z)$ is a closed orbit.
1. The set $\omega(z)$ consists of a finite nonempty set of equilibria and of a nonempty set of homoclinic and heteroclinic orbits that
   connect these equilibria.
:::

:::{prf:proof}
The three statements exclude each other. If all points of $\omega(z)$ are equilibria, then $\omega(z)$ is finite, nonempty, and connected.
So it has one point, and (1) holds by {prf:ref}`prop-limit-sets-and-transversals`(1).

Let $y\in\omega(z)$ be a point that is not an equilibrium. The orbit of $y$ is contained in $\omega(z)$. If $\omega(y)$ contains a point
$w$ that is not an equilibrium, then the orbit of $y$ is closed, as in the proof of {prf:ref}`thm-poincare-bendixson`, and (2) holds by
{prf:ref}`prop-limit-sets-and-transversals`(3). The same is true if $\alpha(y)$ contains such a point, by the same argument with crossing
times that tend to $-\infty$.

So if (1) and (2) do not hold, then for every such $y$ all points of $\omega(y)$ and $\alpha(y)$ are equilibria in $\omega(z)$. By the
first step, applied to $y$ and the fields $f$ and $-f$, the solution $\varphi_t(y)$ tends to an equilibrium in $\omega(z)$ as $t\to\infty$
and as $t\to-\infty$. Its orbit is homoclinic or heteroclinic. This is (3).
:::

All three cases occur. For the third one take the energy $H$ of Duffing's equation in {prf:ref}`ex-duffing-equation`. Its level set
$L=\{H=0\}$ consists of a saddle and two homoclinic orbits. Add to the Hamiltonian field the field $-H\nabla H$. Then $H'=-H|\nabla H|^2$
along the solutions. So $L$ is still invariant, and the solutions that start near $L$, but not on it, approach it without tending to the
saddle.

:::{prf:corollary} Regions that no solution leaves
:label: cor-trapping-regions

Let $K\subseteq O$ be compact, nonempty, and forward invariant.

1. If $K$ contains no equilibrium, then $K$ contains a closed orbit.
1. Let $K$ contain exactly one equilibrium $e$, and let $K\ne\{e\}$. If all eigenvalues of $Df(e)$ have positive real parts, then $K$
   contains a closed orbit.
:::

:::{prf:proof}
(1) For $z\in K$ we have $\omega(z)\subseteq K$, and {prf:ref}`thm-poincare-bendixson` applies.

(2) Let $z\in K$ with $z\ne e$. We show that $e\notin\omega(z)$. Then $\omega(z)$ is a closed orbit by {prf:ref}`thm-poincare-bendixson`.
By {prf:ref}`thm-stability-by-linearisation`(1) $e$ is a stable equilibrium of the field $-f$. So there is a neighbourhood $N$ of $e$ such
that $\varphi_{-t}(y)\ne z$ for all $y\in N$ and $t\ge0$. If $e$ were in $\omega(z)$, then $y=\varphi_t(z)\in N$ for some $t\ge0$, and
$\varphi_{-t}(y)=z$, a contradiction.
:::

To see that a region is forward invariant one looks at the field on its boundary. Let for example $K=\{z\in O:g(z)\le c\}$ be compact for a
function $g$ of class $C^1$. If $\langle\nabla g(z),f(z)\rangle<0$ at all points with $g(z)=c$, then no solution leaves $K$, because $g$
would have to increase at the time at which the solution leaves.

:::{prf:theorem} Equilibria inside closed orbits
:label: thm-equilibria-inside-closed-orbits

Let $\Gamma$ be a closed orbit with $\operatorname{int}\Gamma\subseteq O$. Then $\operatorname{int}\Gamma$ contains an equilibrium.
:::

:::{prf:proof}
A solution that starts in $\operatorname{int}\Gamma$ cannot meet $\Gamma$ and cannot leave $\operatorname{int}\Gamma$. So $D(\Gamma)$ is
invariant. Suppose that it contains no equilibrium.

Let $\Gamma'$ be a closed orbit in $D(\Gamma)$. The exterior of $\Gamma$ is connected and unbounded and does not meet $\Gamma'$. So it is
contained in the exterior of $\Gamma'$, and therefore $D(\Gamma')\subseteq D(\Gamma)$. We order the closed orbits in $D(\Gamma)$ by the
inclusion of the sets $D(\Gamma')$. A closed orbit is determined by this set, because it is its frontier. Let $\mathcal{C}$ be a nonempty
chain of closed orbits in $D(\Gamma)$. The intersection of the compact sets $D(\Gamma')$ with $\Gamma'\in\mathcal{C}$ is not empty,
compact, and invariant. By {prf:ref}`cor-trapping-regions`(1) it contains a closed orbit $\Gamma''$, and by the remark above
$D(\Gamma'')\subseteq D(\Gamma')$ for all $\Gamma'\in\mathcal{C}$. So every chain has a lower bound, and by Zorn's lemma there is a minimal
closed orbit $\Gamma_*$.

Let $z\in\operatorname{int}\Gamma_*$. The sets $\omega(z)$ and $\alpha(z)$ are closed orbits in $D(\Gamma_*)$ by
{prf:ref}`thm-poincare-bendixson`. So both are equal to $\Gamma_*$. Since $z\notin\Gamma_*$, the orbit of $z$ is not closed. Let $\Sigma$
be a transversal with an inner point $p\in\Gamma_*$. By {prf:ref}`thm-poincare-bendixson` for $f$ and for $-f$ there are crossing times of
$z$ that tend to $\infty$ and to $-\infty$, and in both cases the crossing points tend to $p$. This is impossible, because by
{prf:ref}`lem-monotone-crossings`(2) the crossing points, in the order of their times, are strictly monotone on $\Sigma$.
:::

(sec-absence-and-stability-of-closed-orbits)=
## Absence and stability of closed orbits

:::{prf:theorem} Bendixson–Dulac criterion
:label: thm-bendixson-dulac-criterion

Let $\varrho\colon O\to\mathbb{R}$ be of class $C^1$.

1. If $K\subseteq O$ is compact and invariant, then $\int_K\operatorname{div}(\varrho f)\,d\lambda=0$ for the Lebesgue measure $\lambda$.
1. Suppose that $\operatorname{div}(\varrho f)\ge0$ on $O$, and that every nonempty open subset of $O$ contains a point at which it is not
   $0$. Then there is no closed orbit $\Gamma$ with $\operatorname{int}\Gamma\subseteq O$. If all connected components of
   $\mathbb{R}^2\setminus O$ are unbounded, for example if $O$ is convex, then there are no closed orbits.
1. Under the condition of (2) there are no two closed orbits $\Gamma_1\ne\Gamma_2$ with $D(\Gamma_1)\subseteq D(\Gamma_2)$ and
   $D(\Gamma_2)\setminus\operatorname{int}\Gamma_1\subseteq O$.

The same is true if $\operatorname{div}(\varrho f)\le0$.
:::

:::{prf:proof}
(1) Let $z\in K$. Then $J(z)=\mathbb{R}$, and $u\mapsto\varrho(\varphi_u(z))$ is bounded and of class $C^1$. So the scalar equation
$u'=\varrho(\varphi_u(z))$ with $u(0)=0$ has a solution on $\mathbb{R}$. The function $t\mapsto\varphi_{u(t)}(z)$ has the derivative
$\varrho f$ at its values. So it is the solution of the equation $z'=\varrho(z)f(z)$ with the value $z$ at the time $0$, and it stays in
$K$. Hence the maps $\psi_t$ of this equation are defined on $K$ for all $t\in\mathbb{R}$, and $\psi_t(K)\subseteq K$ and
$\psi_{-t}(K)\subseteq K$ give $\psi_t(K)=K$. By {prf:ref}`thm-liouville-formula-flow`(3) the derivative of the constant function
$t\mapsto\lambda(\psi_t(K))$ at $t=0$ is $\int_K\operatorname{div}(\varrho f)\,d\lambda$.

(2) Let $\Gamma$ be a closed orbit with $\operatorname{int}\Gamma\subseteq O$. The set $D(\Gamma)\subseteq O$ is compact and invariant, and
it contains the nonempty open set $\operatorname{int}\Gamma$. The integral of $\operatorname{div}(\varrho f)$ over $D(\Gamma)$ is positive,
because this function is continuous, nonnegative, and positive at a point of $\operatorname{int}\Gamma$. This contradicts (1).

Let all connected components of $\mathbb{R}^2\setminus O$ be unbounded, and let $\Gamma\subseteq O$ be a closed orbit. Suppose that there
is a point $a\in\operatorname{int}\Gamma\setminus O$. The component of $\mathbb{R}^2\setminus O$ that contains $a$ is connected and does
not meet $\Gamma$. So it is contained in $\operatorname{int}\Gamma$, and it is bounded, a contradiction. Hence
$\operatorname{int}\Gamma\subseteq O$. If $O$ is convex, $c\in O$, and $a\notin O$, then the ray of the points $c+s(a-c)$ with $s\ge1$ does
not meet $O$. So the component of $a$ is unbounded.

(3) The set $K=D(\Gamma_2)\setminus\operatorname{int}\Gamma_1$ is compact and invariant. Let $p\in\Gamma_2$. Since $p$ is in the frontier
of $D(\Gamma_2)$, it does not belong to the open set $\operatorname{int}\Gamma_1\subseteq D(\Gamma_2)$, and it does not belong to
$\Gamma_1$. So $p$ has a neighbourhood that does not meet $D(\Gamma_1)$, and it contains points of $\operatorname{int}\Gamma_2$. Hence $K$
contains a nonempty open set, and we obtain a contradiction as in (2). The last claim follows if we replace $\varrho$ by $-\varrho$.
:::

By (1) the condition in (2) also excludes other invariant compact sets with interior points, for example the region inside a homoclinic
orbit together with this orbit and its equilibrium. It does not suffice in (2) that the divergence is nonnegative and not identically $0$.
Let $h(r)=0$ for $0\le r\le1$ and $h(r)=(r-1)^2$ for $r>1$. The field $f(x,y)=(-y,x)+h(r)(x,y)$ with $r=\sqrt{x^2+y^2}$ is of class $C^1$
on $\mathbb{R}^2$. Its divergence $2h(r)+rh'(r)$ is $0$ for $r\le1$ and positive for $r>1$, and the circles with the radius $r\le1$ about
$(0,0)$ are closed orbits.

:::{prf:theorem} Return map and stability
:label: thm-stability-of-planar-closed-orbits

Let $\Gamma$ be the orbit of a periodic solution with the least period $T>0$, let $p\in\Gamma$, and let

$$
\mu=\exp\Bigl(\int_0^T\operatorname{div}f(\varphi_t(p))\,dt\Bigr).
$$

Let $\Sigma$ be a transversal with the inner point $p$, and let $e$ be a unit vector in its direction.

1. There are $\delta>0$ and functions $\tau,P\colon(-\delta,\delta)\to\mathbb{R}$ of class $C^1$ such that for $|s|<\delta$ the smallest
   positive crossing time of $p+se\in\Sigma$ is $\tau(s)$, and the crossing point is $p+P(s)e$. They satisfy $\tau(0)=T$, $P(0)=0$, and

   $$
   P'(0)=\mu .
   $$

1. Let $\mu<1$. Then $\Gamma$ has a neighbourhood $N$ with $\omega(z)=\Gamma$ for all $z\in N$, and every neighbourhood $U$ of $\Gamma$
   contains a neighbourhood $N'$ of $\Gamma$ such that the forward orbits of the points of $N'$ are contained in $U$.
1. Let $\mu>1$. Then $\Gamma$ has a neighbourhood $N$ with $\alpha(z)=\Gamma$ for all $z\in N$.
:::

:::{prf:proof}
(1) Let $g(t,s)=\det(e,\varphi_t(p+se)-p)$. Then $g(T,0)=0$, and $\frac{\partial g}{\partial t}(T,0)=\det(e,f(p))\ne0$. By the implicit
function theorem there is for small $|s|$ a time $\tau(s)$ near $T$ of class $C^1$ with $g(\tau(s),s)=0$ and $\tau(0)=T$. So
$\varphi_{\tau(s)}(p+se)=p+P(s)e$ with a function $P$ of class $C^1$, and $P(0)=0$. This point is in $\Sigma$ for small $|s|$.

We show that $\tau(s)$ is the smallest positive crossing time. Since $\frac{\partial g}{\partial t}$ is not $0$ near $(0,0)$ and near
$(T,0)$, there is $\varepsilon>0$ such that for small $|s|$ the function $g(\cdot,s)$ is injective on $[0,\varepsilon]$ and on
$[T-\varepsilon,T+\varepsilon]$. So its only zeros there are $0$ and $\tau(s)$. By {prf:ref}`lem-monotone-crossings`(1) $\Gamma$ meets
$\Sigma$ only in $p$. Hence the compact set of the points $\varphi_t(p)$ with $\varepsilon\le t\le T-\varepsilon$ does not meet $\Sigma$.
For small $|s|$ the points $\varphi_t(p+se)$ with these $t$ do not belong to $\Sigma$ either.

Let $M=D\varphi_T(p)$. The derivative of $\varphi_{\tau(s)}(p+se)=p+P(s)e$ at $s=0$ is

$$
\tau'(0)f(p)+Me=P'(0)e .
$$

Since $\varphi_T(\varphi_t(p))=\varphi_t(p)$ for all $t$, we have $Mf(p)=f(p)$. So

$$
P'(0)\det(f(p),e)=\det(f(p),Me)=\det(Mf(p),Me)=\det M\,\det(f(p),e) .
$$

Hence $P'(0)=\det M$, and $\det M=\mu$ by {prf:ref}`thm-liouville-formula-flow`(1).

(2) Let $\mu<\kappa<1$. We may take $\delta$ so small that $|P'|\le\kappa$ and $\tau\le2T$ on $(-\delta,\delta)$. Let $|s_0|<\delta$ and
$s_{k+1}=P(s_k)$. Then $|s_k|\le\kappa^k|s_0|$. The solution that starts at $p+s_0e$ is at the points $p+s_ke$ at times that increase by
$\tau(s_k)$, and these numbers tend to $T$. So it is defined for all $t\ge0$. Between two of these times its distance from $\Gamma$ is at
most

$$
\eta(s_k)=\max_{0\le t\le2T}|\varphi_t(p+s_ke)-\varphi_t(p)|,
$$

and $\eta(s)\to0$ as $s\to0$, if $\delta$ is small enough for this maximum to exist for $|s|<\delta$.

Let $y\in\Gamma$. There is $r\in(0,T]$ with $\varphi_r(y)=p$. Points $z$ near $y$ are mapped by $\varphi_r$ to points near $p$, and by
{prf:ref}`lem-crossings-of-a-transversal`(2) their solutions cross $\Sigma$ at a time near $r$ in a point $p+s_0e$ with small $|s_0|$.
Before this time the solution is near $\Gamma$. Since $\Gamma$ is compact, we obtain a neighbourhood $N$ of $\Gamma$ such that the solution
of every $z\in N$ reaches a point $p+s_0e$ with $|s_0|<\delta$. So the forward orbit of $z$ has a compact closure in $O$, and its distance
from $\Gamma$ tends to $0$. Therefore $\omega(z)\subseteq\Gamma$. Since $\omega(z)$ is a nonempty union of orbits, $\omega(z)=\Gamma$. If
$N'$ is small, then $|s_0|$ and the distance from $\Gamma$ before the first crossing are so small that the forward orbit stays in $U$.

(3) For the field $-f$ the number $\mu$ is replaced by $\mu^{-1}$, and the claim is the first one in (2).
:::

A closed orbit $\Gamma$ is called a *limit cycle* if $\Gamma=\omega(z)$ or $\Gamma=\alpha(z)$ for a point $z\notin\Gamma$. So $\Gamma$ is a
limit cycle if $\mu\ne1$. The closed orbits of a planar Hamiltonian system ({prf:ref}`thm-planar-hamiltonian-systems`) have $\mu=1$, since
the divergence of the field is $0$.

(sec-lienards-equation)=
## Liénard's equation

:::{prf:theorem} Liénard's equation
:label: thm-lienard-equation

Let $F\colon\mathbb{R}\to\mathbb{R}$ be an odd function of class $C^1$, and let $a>0$ be such that $F<0$ on $(0,a)$, $F>0$ on $(a,\infty)$,
and $F$ is nondecreasing on $[a,\infty)$. The system

$$
x'=y-F(x),\qquad y'=-x
$$ (eq-lienard-system)

has exactly one closed orbit $\Gamma$. Its interior contains the only equilibrium $(0,0)$, and $\omega(z)=\Gamma$ for every point
$z\ne(0,0)$.

In particular this holds for $F(x)=\mu(\frac13x^3-x)$ with $\mu>0$. In this case $x$ is the first component of a solution of
{eq}`eq-lienard-system` if and only if it solves the van der Pol equation $x''-\mu(1-x^2)x'+x=0$.
:::

:::{prf:proof}
Since $F$ is odd, $F(0)=0$, and $F(a)=0$ by continuity. The only equilibrium is $(0,0)$. If $(x,y)$ is a solution, then so is $(-x,-y)$.

*Step 1: half a turn.* Let $y_0>0$. We show that the solution that starts at $(0,y_0)$ enters the half-plane $x>0$, crosses the graph of
$F$ once, in a point $(m,F(m))$ with $m=m(y_0)>0$, and then returns to the $y$-axis in a point $(0,-P(y_0))$ with $P(y_0)>0$.

At the time $0$ we have $x'=y_0>0$. As long as $x>0$ and $y>F(x)$, $x$ increases and $y$ decreases. Let $-c$ be the minimum of $F$ on
$[0,\infty)$. Then $-c\le y\le y_0$ and $0<x'\le y_0+c$, so that the solution cannot end in a finite time in this region. It cannot stay
there, because $y'=-x$ is at most a negative constant after the beginning, and $y$ is bounded below. So it reaches the graph of $F$ at a
point with $x=m>0$. The function $\Delta=y-F(x)$ satisfies $\Delta'=-x-F'(x)\Delta$. So $\Delta'<0$ whenever $\Delta=0$ and $x>0$. Hence
$\Delta$ becomes negative and stays negative as long as $x>0$. Now $x$ and $y$ decrease, and $0<x\le m$. Since $|y'|\le m$, the solution
cannot end in a finite time as long as $x>0$. Suppose that $x>0$ for all later times, and let $x_\infty\ge0$ be the limit of $x$. If
$x_\infty>0$, then $y\to-\infty$ and $x'\to-\infty$, which is impossible. If $x_\infty=0$, then $y$ has a limit in $[-\infty,\infty)$, and
this is the limit of $x'=y-F(x)$. It can only be $0$, since $x$ has a limit. So $y>0$ at all times, and $F(x)>y>0$ although $0<x<a$ at late
times, a contradiction. So the solution reaches the line $x=0$, in a point with $y=y-F(0)\le0$. It is not the equilibrium, and so $y<0$.

At the points of the $y$-axis other than the origin we have $x'=y\ne0$. So every segment of this axis without the origin is a transversal,
and $P$ is a continuous function on $(0,\infty)$, as in the proof of {prf:ref}`thm-stability-of-planar-closed-orbits`(1).

*Step 2: the arcs are nested.* The arc of the solution from $(0,y_0)$ to $(0,-P(y_0))$ consists of an upper part $y=u(x)>F(x)$ and a lower
part $y=l(x)<F(x)$, $0\le x<m$, which meet in $(m,F(m))$. Each point of the arc determines its initial point, since one can follow the
solution backwards until $x=0$. So arcs with different initial points do not meet. Let $y_0<\tilde y_0$, and let $\tilde u$, $\tilde l$,
and $\tilde m$ belong to $\tilde y_0$. Then $u<\tilde u$ where both functions are defined. If $\tilde m<m$, then
$u(\tilde m)\le F(\tilde m)$ by continuity, which is false, and if $\tilde m=m$, then the two arcs meet. So $m<\tilde m$. We have
$\tilde l(m)<F(m)$, and therefore $\tilde l<l$ on $[0,m)$. In particular $P(y_0)<P(\tilde y_0)$.

*Step 3: the change of $E=\frac12(x^2+y^2)$.* Along the solutions $E'=x(y-F(x))-xy=-xF(x)$. Let

$$
\delta(y_0)=\tfrac12\bigl(P(y_0)^2-y_0^2\bigr)
$$

be the change of $E$ on the arc. If $m(y_0)\le a$, then $\delta(y_0)>0$, because $-xF(x)>0$ for $0<x<a$. Let $m(y_0)>a$. On the parts of
the arc with $0\le x\le a$ we take $x$ as the variable, and on the part with $x\ge a$ we take $y$, which decreases from $u(a)$ to $l(a)$.
Let $x=q(y)$ on this part. Since $dE/dx=-xF(x)/(y-F(x))$ and $dE/dy=F(x)$,

$$
\delta(y_0)=\int_0^a\frac{-xF(x)}{u(x)-F(x)}\,dx-\int_{l(a)}^{u(a)}F(q(y))\,dy+\int_0^a\frac{-xF(x)}{F(x)-l(x)}\,dx .
$$ (eq-change-of-the-energy-on-an-arc)

If $y_0$ is replaced by $\tilde y_0>y_0$, then $u(x)$ increases and $l(x)$ decreases. So the first and the third integral decrease
strictly. The interval $[l(a),u(a)]$ becomes larger, and $q(y)$ increases on it, because the two arcs do not meet and
$q(u(a))=a<\tilde q(u(a))$. Since $F\ge0$ is nondecreasing on $[a,\infty)$, the second integral does not decrease. So $\delta$ is strictly
decreasing on the set of the $y_0$ with $m(y_0)>a$.

*Step 4: $\delta$ has exactly one zero.* We show that there is $y_a>0$ with $m(y_a)=a$. We follow the solution through $(a,0)$ backwards.
For earlier times it is in the region $x>0$, $y>F(x)$, as long as $x>0$, by the remark on $\Delta$ in Step 1. So backwards $x$ decreases,
$y$ increases from $0$, and $E$ decreases, since $E'=-xF(x)>0$ for $0<x<a$. In particular the solution is bounded. If it stayed in this
region for all earlier times, then it would tend to an equilibrium with $y>0$, which does not exist. So it comes from a point $(0,y_a)$
with $y_a>0$.

By Step 2 we have $m(y_0)\le a$ and $\delta(y_0)>0$ for $y_0\le y_a$, and $\delta$ is strictly decreasing for $y_0>y_a$. We show that
$\delta(y_0)<0$ for large $y_0$. Let $b>a$, let $C$ be the maximum of $|F|$ on $[0,b]$, and let $y_0\ge2b+2C$. As long as $x\le b$ and
$y\ge C+b$ on the upper part, $|dy/dx|=x/(y-F(x))\le1$. So $y\ge y_0-b\ge C+b$ there, and the arc reaches $x=b$ with $u(b)\ge y_0-b$. On
the part with $l(b)\le y\le u(b)$ we have $q(y)\ge b$ and $F(q(y))\ge F(b)>0$. So the second integral in
{eq}`eq-change-of-the-energy-on-an-arc` is at least $F(b)(u(b)-l(b))\ge F(b)(y_0-b-C)$, which tends to $\infty$ with $y_0$. The other two
integrals are bounded by their values for one number $y_0>y_a$. So $\delta(y_0)\to-\infty$. Since $\delta$ is continuous, there is exactly
one $y_*>0$ with $\delta(y_*)=0$, and $y_*>y_a$. Moreover $P(y_0)>y_0$ for $y_0<y_*$, and $P(y_0)<y_0$ for $y_0>y_*$.

*Step 5: the closed orbit.* The solution from $(0,y_*)$ reaches $(0,-y_*)$. By the symmetry $(x,y)\mapsto(-x,-y)$ it then returns to
$(0,y_*)$. So its orbit $\Gamma$ is closed. Let $z\ne(0,0)$. By the argument of Step 1 and the symmetry the solution through $z$ reaches
the $y$-axis outside the origin. After one more half-turn, if necessary, it is at a point $(0,y_1)$ with $y_1>0$. Its next crossings of the
$y$-axis are $(0,-y_2)$, $(0,y_3)$, $(0,-y_4)$, and so on, with $y_{k+1}=P(y_k)$. By Step 2 $P$ is increasing. So if $y_1\le y_*$, then the
sequence $(y_k)$ is nondecreasing and at most $y_*$, and if $y_1\ge y_*$, then it is nonincreasing and at least $y_*$. Its limit is a
positive fixed point of $P$, and so it is $y_*$. By Step 2 and the symmetry the solution after the first crossing stays in a bounded
region. So it is defined for all $t\ge0$, and infinitely many half-turns need an infinite time, because a solution in a compact set has a
bounded velocity and each half-turn has a length of at least $2\min(y_1,y_*)$. Hence $(0,y_*)\in\omega(z)$, and $\omega(z)$ contains
$\Gamma$. By {prf:ref}`prop-limit-sets-and-transversals`(3) $\omega(z)=\Gamma$. A closed orbit is the omega-limit set of its points. So
$\Gamma$ is the only one. By {prf:ref}`thm-equilibria-inside-closed-orbits` the equilibrium $(0,0)$ is in its interior.

*The van der Pol equation.* The function $F(x)=\mu(\frac13x^3-x)$ is negative on $(0,\sqrt3)$ and positive and increasing on
$(\sqrt3,\infty)$, since $F'(x)=\mu(x^2-1)$. If $(x,y)$ solves {eq}`eq-lienard-system`, then $x''=y'-F'(x)x'=-x-\mu(x^2-1)x'$. Conversely,
if $x$ solves the van der Pol equation, then $y=x'+F(x)$ satisfies $y'=x''+F'(x)x'=-x$.
:::

(sec-examples-of-planar-limit-sets)=
## Examples

:::{prf:example} A limit cycle in polar coordinates
:label: ex-limit-cycle-in-polar-coordinates

The system

$$
x'=x-y-x(x^2+y^2),\qquad y'=x+y-y(x^2+y^2)
$$

has the equilibrium $(0,0)$ and the closed orbit $\Gamma=\{x^2+y^2=1\}$. All other solutions spiral towards $\Gamma$. In polar coordinates
the solution with $r(0)=r_0>0$ and $\theta(0)=\theta_0$ is

$$
r(t)=\bigl(1+(r_0^{-2}-1)e^{-2t}\bigr)^{-1/2},\qquad\theta(t)=\theta_0+t .
$$
:::

:::{prf:proof}
For $r^2=x^2+y^2$ we have $rr'=xx'+yy'=r^2-r^4$, and $r^2\theta'=xy'-yx'=r^2$. So $r'=r(1-r^2)$ and $\theta'=1$. The function $v=r^{-2}$
satisfies $v'=-2r^{-3}r'=-2(v-1)$, and hence $v(t)=1+(v(0)-1)e^{-2t}$. This is the formula. For $r_0=1$ it gives the closed orbit, and for
other $r_0>0$ we have $r(t)\to1$ as $t\to\infty$.

One can also see this from the theorems. On the circle $r=2$ we have $r'<0$. So the disc $r\le2$ is forward invariant. The derivative of
the field at $(0,0)$ has the eigenvalues $1\pm i$. By {prf:ref}`cor-trapping-regions`(2) the disc contains a closed orbit. The divergence
of the field is $2-4r^2$, and it is $-2$ on $\Gamma$. The period is $2\pi$, and the number in
{prf:ref}`thm-stability-of-planar-closed-orbits` is $\mu=e^{-4\pi}<1$. The return map on the ray $\theta=0$ is

$$
r_0\mapsto\bigl(1+(r_0^{-2}-1)e^{-4\pi}\bigr)^{-1/2},
$$

and its derivative at $r_0=1$ is $-\frac12\cdot(-2)e^{-4\pi}=e^{-4\pi}$, in agreement with the theorem.
:::

:::{prf:example} Predator-prey equations with limited growth
:label: ex-predator-prey-with-limited-growth

Let $\alpha$, $\beta$, $\gamma$, $\delta$, and $\kappa$ be positive numbers. The system

$$
x'=x(\alpha-\kappa x-\beta y),\qquad y'=y(\delta x-\gamma)
$$

has no closed orbits in the quadrant $x,y>0$. For $\kappa=0$ all orbits in the quadrant except the equilibrium are closed
({prf:ref}`ex-predator-prey-equations`).
:::

:::{prf:proof}
Let $\varrho(x,y)=\frac1{xy}$ on the quadrant, which is convex. Then

$$
\operatorname{div}(\varrho f)=\frac{\partial}{\partial x}\,\frac{\alpha-\kappa x-\beta y}y+\frac{\partial}{\partial y}\,\frac{\delta x-\gamma}x
=-\frac\kappa y<0,
$$

and the claim is {prf:ref}`thm-bendixson-dulac-criterion`(2). For $\kappa=0$ the divergence of $\varrho f$ is $0$.
:::

% history

Poincaré studied from 1881 the curves that are defined by an equation $dx/X=dy/Y$ with polynomials $X$ and $Y$. In the second memoir he
divides the half-orbits into classes. Those that do not come to a node or a focus and are not closed cross an arc infinitely often, in
points that move in one direction. Their limit belongs to a closed curve, which he calls a limit cycle (pp. 261–263 of
{cite}`Poincare1882Courbes`). In his general account such a curve may pass through a saddle. He also proves that there is at least one
focus or node inside and outside every limit cycle (Theorem XV of {cite}`Poincare1882Courbes`), and he treats an equation that has the unit
circle as a limit cycle (pp. 278–279 of {cite}`Poincare1882Courbes`).

Bendixson assumed in 1901 only that $X$ and $Y$ have continuous derivatives. He proved that a solution that stays in a bounded region and
does not approach an equilibrium is closed or approaches a closed orbit (Theorem II of {cite}`Bendixson1901`), that there is an equilibrium
inside every closed orbit (Theorem III of {cite}`Bendixson1901`), and he described the limit sets that contain one equilibrium (Theorem IV
of {cite}`Bendixson1901`). At the end of his memoir there is the criterion with the divergence of the field, for polynomials $X$ and $Y$ and
under the condition that the points at which the divergence is $0$ do not form a real curve (no. 53 of {cite}`Bendixson1901`). Gasull and
Giacomini prove the criterion with a function $\varrho$, also for open sets with holes, for which it bounds the number of the closed orbits
(Section 1.1 of {cite}`GasullGiacomini2013`). Their article is cited here in the version on arXiv. Bendixson's proof of the theorem on
equilibria compares the areas inside the closed orbits. The proof above uses Zorn's lemma in the place of the areas.

Textbooks that give the proof with transversals are those of Hirsch, Smale, and Devaney (Chapter 10 of {cite}`HirschSmaleDevaney2004`) and
of Teschl (Section 7.3 of {cite}`Teschl2012`). Teschl has also the theorem on limit sets with finitely many equilibria, the formula for the
derivative of the return map (Lemma 12.6 of {cite}`Teschl2012`), and the theorem on Liénard's equation (Theorem 7.8 of {cite}`Teschl2012`).
His book is cited here in the preliminary version that he has posted. Katok and Hasselblatt prove the theorem for flows on open subsets of
the sphere and of the projective plane (Theorem 14.1.1 of {cite}`KatokHasselblatt1995`). Khalil states the corollary on regions with one
unstable equilibrium and explains it with a closed curve around the equilibrium (Lemma 2.1 of {cite}`Khalil2002`), and proves Bendixson's
criterion for a divergence without zeros (Lemma 2.2 of {cite}`Khalil2002`).

The equation of van der Pol and Liénard's theorem come from the theory of electric circuits. Both books cited for
{prf:ref}`thm-lienard-equation` derive the system {eq}`eq-lienard-system` from a circuit with a nonlinear resistor.

% formalisation-note

The linked results are formalised in Tau Ceti by the Tau Ceti contributors. Those on transversals and closed orbits concern vector fields
on manifolds. The time at which an orbit meets a transverse section is in the file `Geometry/Manifold/Flow/HittingTime.lean`, and the
derivative of the return map of a closed orbit in the files `ReturnDerivative.lean` and `Monodromy.lean` of the same folder. That the limit
set of a bounded half-orbit is nonempty and compact is in the file `Dynamics/OmegaLimit.lean`, and that it is connected in
`Topology/OmegaLimit.lean`. Formal versions of the Poincaré–Bendixson theorem, of the Bendixson–Dulac criterion, and of the theorem on
Liénard's equation were not found.
