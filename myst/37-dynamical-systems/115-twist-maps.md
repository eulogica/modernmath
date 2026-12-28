(sec-twist-maps)=
# Twist maps of the annulus

A twist map is a homeomorphism of an annulus that preserves each of the two ends of the annulus and turns every radial segment to the same
side: the angular coordinate of the image point, followed continuously, is strictly monotone along the segment. For example, let the points
of an annulus have an angular coordinate $x$, which counts modulo $1$, and a radial coordinate $y\in[0,1]$. The map $(x,y)\mapsto(x+y,y)$
rotates every circle on which $y$ is constant, by the fraction $y$ of a full turn. The image of a radial segment is a curve that winds once
around the annulus.

To follow the angle one passes to the strip that covers the annulus. If the angular coordinate counts modulo $\ell$, then a twist map is
given by a homeomorphism $F=(F_1,F_2)$ of a strip that commutes with the translation $(x,y)\mapsto(x+\ell,y)$ and preserves the two ends of
the strip, and for which $F_1(x,y)$ is a strictly increasing function of $y$ for every $x$, or a strictly decreasing one for every $x$. So a
point $(x,y)$ is determined by $x$ and by the first coordinate $X=F_1(x,y)$ of its image. A homeomorphism $F$ of an open strip of class
$C^1$ is called exact if $F_2\,dF_1-y\,dx$ is the differential of a function that has the period $\ell$ in $x$. An exact homeomorphism
preserves the area. If it is a twist map with $\partial F_1/\partial y>0$ at every point, then it is described by a single function of $x$
and $X$, its generating function, and the sequences of the first coordinates of its orbits are the solutions of a difference equation.

This page contains, as its main results, the theorem that the inverse of a twist map twists to the other side
({prf:ref}`thm-inverse-of-a-twist-lift` for closed annuli, {prf:ref}`prop-inverse-of-a-twist-lift-of-an-open-strip` for open ones); the
theorems that exact maps preserve an area ({prf:ref}`thm-exact-maps-preserve-area` and {prf:ref}`thm-exact-maps-preserve-a-measure`); and
the generating function of an exact twist map, together with the description of the orbits by a difference equation
({prf:ref}`thm-generating-function-of-a-twist-map` and {prf:ref}`cor-orbits-and-the-generating-function`).

It also contains the homeomorphisms of an annulus that are induced by homeomorphisms of the strip, and their invariant circles
({prf:ref}`prop-homeomorphisms-induced-on-the-annulus` and {prf:ref}`prop-invariant-horizontal-lines`); twist lifts of closed and of open
strips and monotone twist maps ({prf:ref}`def-twist-lift`, {prf:ref}`def-twist-lift-of-an-open-strip`, and
{prf:ref}`def-monotone-twist-map`); their restrictions, their compositions with deck translations, and changes of the height
({prf:ref}`prop-twist-lifts-restrict-to-the-open-strip`, {prf:ref}`prop-deck-translates-of-twist-lifts`,
{prf:ref}`prop-change-of-the-height`, {prf:ref}`prop-conjugation-by-a-reversal-of-the-height`, and
{prf:ref}`prop-decreasing-changes-of-the-height`); exact maps, their flux, their behaviour under changes of the height, and their invariant
measure on the annulus ({prf:ref}`def-exact-map-of-the-strip`, {prf:ref}`prop-flux-of-an-exact-map`,
{prf:ref}`prop-exact-maps-and-changes-of-the-height`, and {prf:ref}`prop-area-preserving-maps-with-zero-flux`, and
{prf:ref}`cor-invariant-measure-on-the-annulus`); the coordinates $x$ and $X$ and the periodicity of the generating function
({prf:ref}`prop-twist-coordinates` and {prf:ref}`prop-periodicity-of-the-generating-function`); and shears and the standard map as examples
({prf:ref}`ex-shears`, {prf:ref}`ex-standard-map`, and {prf:ref}`ex-generating-function-of-the-standard-map`). The curves that are invariant
under a twist map are the subject of [](#sec-invariant-curves-of-twist-maps).

**Conventions.** On this page $\ell>0$ is a real number, the *period*, and
$\pi_\ell\colon\mathbb{R}\to\mathbb{T}_\ell=\mathbb{R}/\ell\mathbb{Z}$ is the projection ({prf:ref}`def-circle-group`). The two coordinates
of a map $F$ into a product $\mathbb{R}\times Y$ are denoted by $F_1$ and $F_2$. If $Y$ is an interval, then the first coordinate of a point
of $\mathbb{R}\times Y$ is drawn horizontally and the second one, the *height*, vertically, and $\partial_xf$ and $\partial_yf$ are the
partial derivatives of a function $f$ on an open subset of $\mathbb{R}^2$. The determinant of the derivative $DF(p)$ of a map $F$ of an open
subset of $\mathbb{R}^2$ to $\mathbb{R}^2$ is $\det DF(p)=\partial_xF_1(p)\,\partial_yF_2(p)-\partial_yF_1(p)\,\partial_xF_2(p)$. An open
interval is a nonempty, open, and connected subset of $\mathbb{R}$. It can be unbounded.

(sec-tw-strip)=
## The strip and the annulus

:::{prf:definition} Strips, annuli, and lifts
:label: def-strip-and-annulus

Let $\ell>0$, and let $Y$ be a topological space.

1. The *strip* over $Y$ is the product $\mathbb{R}\times Y$. The *deck translation* with the period $\ell$ is the homeomorphism $T$ of the
   strip with $T(x,y)=(x+\ell,y)$.
1. The *annulus* over $Y$ with the period $\ell$ is the product $\mathbb{T}_\ell\times Y$, and
   $p\colon\mathbb{R}\times Y\to\mathbb{T}_\ell\times Y$ is the projection $p(x,y)=(\pi_\ell(x),y)$.
1. Let $F$ be a map of the strip to itself with $F\circ T=T\circ F$, and let $f$ be a map of the annulus to itself with $p\circ F=f\circ p$.
   Then we say that $F$ *induces* $f$ and that $F$ is a *lift* of $f$.
:::

We have $T^m(x,y)=(x+m\ell,y)$ for $m\in\mathbb{Z}$, and $p(z)=p(z')$ if and only if $z'=T^m(z)$ for some $m\in\mathbb{Z}$. The condition
$F\circ T=T\circ F$ says that $F_1(x+\ell,y)=F_1(x,y)+\ell$ and $F_2(x+\ell,y)=F_2(x,y)$, and it implies that $F\circ T^m=T^m\circ F$ for
all $m\in\mathbb{Z}$. For an interval $Y$ with more than one point the space $\mathbb{T}_\ell\times Y$ is an annulus in the usual sense, a
disc with a hole. It is closed if $Y$ is a compact interval, and it is open if $Y$ is an open interval.

:::{prf:proposition} Homeomorphisms induced on the annulus
:label: prop-homeomorphisms-induced-on-the-annulus

Let $Y$ be a topological space, and let $F$ and $G$ be homeomorphisms of the strip $\mathbb{R}\times Y$ onto itself that commute with the
deck translation $T$.

1. There is exactly one map $f$ of the annulus $\mathbb{T}_\ell\times Y$ to itself that is induced by $F$, and $f$ is a homeomorphism.
1. The homeomorphism $F^{-1}$ commutes with $T$, and it induces $f^{-1}$. If $G$ induces $g$, then $F\circ G$ commutes with $T$ and induces
   $f\circ g$. The identity of the strip induces the identity of the annulus.
1. For every $m\in\mathbb{Z}$ the homeomorphism $T^m\circ F$ commutes with $T$, and it induces $f$.
:::

:::{prf:proof}
The projection $p$ is an open quotient map ({prf:ref}`thm-circle-topology`(1) and {prf:ref}`prop-open-quotient-maps`(2)). If $p(z)=p(z')$,
then $z'=T^m(z)$ for some $m$, and $p(F(z'))=p(T^m(F(z)))=p(F(z))$. So there is exactly one map $f$ with $f\circ p=p\circ F$, and $f$ is
continuous, because $p\circ F$ is continuous and $p$ is a quotient map.

We have $T\circ F^{-1}=F^{-1}\circ F\circ T\circ F^{-1}=F^{-1}\circ T$. So $F^{-1}$ induces a continuous map $f'$. If $F$ and $G$ induce $f$
and $g$, then $p\circ F\circ G=f\circ p\circ G=f\circ g\circ p$, and $F\circ G$ commutes with $T$. For $G=F^{-1}$ this shows that $f$ and
$f'$ are inverse to each other. This proves (1) and (2). Item (3) holds because $p\circ T^m=p$.
:::

If $Y$ is connected, then the maps $T^m\circ F$ are the only homeomorphisms of the strip that commute with $T$ and induce $f$. For let $G$
be another one. Then $G_2=F_2$, and $G_1-F_1$ is a continuous function on the connected space $\mathbb{R}\times Y$ with values in
$\ell\mathbb{Z}$, so it is constant.

A circle $\mathbb{T}_\ell\times\{y\}$ in the annulus corresponds to a horizontal line in the strip.

:::{prf:proposition} Invariant horizontal lines
:label: prop-invariant-horizontal-lines

Let $Y$ be a topological space, let $F$ be a homeomorphism of the strip $\mathbb{R}\times Y$ onto itself that commutes with the deck
translation, and let $f$ be the homeomorphism of the annulus that it induces. Let $y\in Y$ be a point with $F_2(x,y)=y$ for all
$x\in\mathbb{R}$. Then $x\mapsto F_1(x,y)$ is a strictly increasing homeomorphism of $\mathbb{R}$ onto itself. So $F$ and $F^{-1}$ map the
line $\mathbb{R}\times\{y\}$ onto itself, and $f$ maps the circle $\mathbb{T}_\ell\times\{y\}$ onto itself.
:::

:::{prf:proof}
The map $E(x)=\frac1\ell F_1(\ell x,y)$ is continuous, and $E(x+1)=E(x)+1$. It is injective, because $F$ is injective and $F_2$ is constant
on the line. So $E$ is a strictly increasing homeomorphism of $\mathbb{R}$ onto itself by
{prf:ref}`prop-injective-continuous-maps-of-degree-one`, and so is $x\mapsto F_1(x,y)$. The other claims follow.
:::

(sec-tw-definitions)=
## Twist lifts

:::{prf:definition} Twist lifts of a closed strip
:label: def-twist-lift

Let $\ell>0$, and let $a<b$ be real numbers. A *positive twist lift* of the closed strip $\mathbb{R}\times[a,b]$ with the period $\ell$ is a
homeomorphism $F$ of $\mathbb{R}\times[a,b]$ onto itself with the following properties.

1. The map $F$ commutes with the deck translation $T(x,y)=(x+\ell,y)$.
1. We have $F_2(x,a)=a$ and $F_2(x,b)=b$ for all $x\in\mathbb{R}$.
1. For every $x\in\mathbb{R}$ the function $y\mapsto F_1(x,y)$ is strictly increasing on $[a,b]$.

A *negative twist lift* is a homeomorphism with the same properties, except that the function in (3) is strictly decreasing. A homeomorphism
of the annulus $\mathbb{T}_\ell\times[a,b]$ is a *twist map* if it is induced by a positive or by a negative twist lift.
:::

By (3) the image of a vertical segment under a positive twist lift is a curve that crosses every vertical line at most once, and it crosses
from the left to the right as the height increases. One also says that $F$ deviates, or turns, the verticals to the right. By
{prf:ref}`prop-invariant-horizontal-lines` a twist lift maps each of the two boundary lines onto itself and is strictly increasing along it.

An open strip has no boundary lines. There (2) is replaced by a condition on the points near the two ends of the strip.

:::{prf:definition} Twist lifts of an open strip
:label: def-twist-lift-of-an-open-strip

Let $\ell>0$, and let $J\subseteq\mathbb{R}$ be an open interval. A *positive twist lift* of the open strip $\mathbb{R}\times J$ with the
period $\ell$ is a homeomorphism $F$ of $\mathbb{R}\times J$ onto itself with the following properties.

1. The map $F$ commutes with the deck translation $T(x,y)=(x+\ell,y)$.
1. The map $F$ *preserves the ends*: for every $c\in J$ there are $d,d'\in J$ such that $F_2(x,y)<c$ for all $x\in\mathbb{R}$ and all
   $y\in J$ with $y<d$, and $F_2(x,y)>c$ for all $x\in\mathbb{R}$ and all $y\in J$ with $y>d'$.
1. For every $x\in\mathbb{R}$ the function $y\mapsto F_1(x,y)$ is strictly increasing on $J$.

A *negative twist lift* is a homeomorphism with the same properties, except that the function in (3) is strictly decreasing. A homeomorphism
of the annulus $\mathbb{T}_\ell\times J$ is a *twist map* if it is induced by a positive or by a negative twist lift.
:::

Condition (2) says that $F_2(x,y)$ converges, uniformly in $x$, to the lower end of $J$ as $y$ does, and to the upper end of $J$ as $y$
does. The ends may be infinite. The condition does not follow from the other two: the homeomorphism $(x,y)\mapsto(x+y,-y)$ of
$\mathbb{R}\times\mathbb{R}$ has the properties (1) and (3), but it exchanges the two ends.

The generating function of {prf:ref}`thm-generating-function-of-a-twist-map` rests on the function that is inverse to $y\mapsto F_1(x,y)$.
If $F$ is of class $C^1$, then this inverse function is differentiable if and only if the derivative of $F_1$ with respect to $y$ has no
zero. This is the condition in the next definition.

:::{prf:definition} Monotone twist maps
:label: def-monotone-twist-map

Let $\ell>0$, and let $J$ be an open interval. A *monotone twist map* of the open strip $\mathbb{R}\times J$ with the period $\ell$ is a
positive twist lift $F$ of $\mathbb{R}\times J$ with the period $\ell$ such that $F$ and $F^{-1}$ are of class $C^1$ and
$\partial_yF_1(x,y)>0$ for all $(x,y)\in\mathbb{R}\times J$.
:::

A map of class $C^1$ can be a positive twist lift although $\partial_yF_1$ vanishes at some points, as the example $F(x,y)=(x+y^3,y)$ shows.

:::{prf:example} Shears
:label: ex-shears

1. Let $h\colon[a,b]\to\mathbb{R}$ be continuous and strictly increasing. The *shear* $F(x,y)=(x+h(y),y)$ is a positive twist lift of
   $\mathbb{R}\times[a,b]$ with every period, and its inverse $(x,y)\mapsto(x-h(y),y)$ is a negative one. If $J$ is an open interval and
   $h\colon J\to\mathbb{R}$ is a function of class $C^1$ with $h'(y)>0$ for all $y\in J$, then $(x,y)\mapsto(x+h(y),y)$ is a monotone twist
   map of $\mathbb{R}\times J$ with every period. On each circle where $y$ is constant the shear induces a rotation. The rotation
   $(x,y)\mapsto(x+c,y)$ by the same amount $c$ at every height is not a twist lift.
1. Let $c\in\mathbb{R}$. The map $(x,y)\mapsto(x+y,y+c)$ is a monotone twist map of $\mathbb{R}\times\mathbb{R}$ with every period. Every
   step changes the height by $c$. So for $c\neq0$ every orbit leaves every band $\mathbb{R}\times[a,b]$.
:::

:::{prf:example} The standard map
:label: ex-standard-map

Let $\varepsilon\in\mathbb{R}$. The *standard map*

$$
S_\varepsilon(x,y)=\bigl(x+y+\varepsilon\sin(2\pi x),\ y+\varepsilon\sin(2\pi x)\bigr)
$$

is a monotone twist map of the plane $\mathbb{R}\times\mathbb{R}$ with the period $1$. It commutes with $T$, its inverse is
$(x,y)\mapsto(x-y,\ y-\varepsilon\sin(2\pi(x-y)))$, the second coordinates of $S_\varepsilon(x,y)$ and of $(x,y)$ differ by at most
$|\varepsilon|$, so that $S_\varepsilon$ preserves the ends, and the derivative of the first coordinate with respect to $y$ is $1$.
:::

:::{prf:proposition} Restriction to the open strip
:label: prop-twist-lifts-restrict-to-the-open-strip

Let $F$ be a positive twist lift of the closed strip $\mathbb{R}\times[a,b]$ with the period $\ell$. It maps each of the two boundary lines
onto itself ({prf:ref}`prop-invariant-horizontal-lines`), and so it restricts to a homeomorphism of $\mathbb{R}\times(a,b)$ onto itself.
This restriction is a positive twist lift of the open strip $\mathbb{R}\times(a,b)$ with the period $\ell$.
:::

:::{prf:proof}
The restriction commutes with the deck translation, and its first coordinate is a strictly increasing function of the height. Only the
condition on the ends remains to be proved. Let $c\in(a,b)$. The set of the points $(x,y)$ of the closed strip with $F_2(x,y)<c$ is open,
and it contains $[0,\ell]\times\{a\}$. By the tube lemma ({prf:ref}`thm-tube-lemma`) there is $d\in(a,b)$ such that it contains
$[0,\ell]\times[a,d)$. Since $F_2(x+\ell,y)=F_2(x,y)$, it contains $\mathbb{R}\times[a,d)$. The number $d'$ for the upper end is found in
the same way.
:::

:::{prf:proposition} Deck translates of twist lifts
:label: prop-deck-translates-of-twist-lifts

Let $m\in\mathbb{Z}$. If $F$ is a positive twist lift of a closed strip or of an open strip with the period $\ell$, then so is $T^m\circ F$.
If $F$ is a monotone twist map, then so is $T^m\circ F$.
:::

:::{prf:proof}
The second coordinates of $T^m\circ F$ and $F$ are equal, and the first ones differ by the constant $m\ell$. Moreover
$(T^m\circ F)^{-1}=F^{-1}\circ T^{-m}$.
:::

By {prf:ref}`prop-homeomorphisms-induced-on-the-annulus` the maps $T^m\circ F$ induce the same map of the annulus as $F$. They are the only
homeomorphisms of the strip that commute with $T$ and induce this map, because an interval is connected. So if a homeomorphism of an annulus
over an interval has one positive twist lift, then all these homeomorphisms are positive twist lifts.

The height can be replaced by an increasing function of the height. For example, the squared distance from the centre takes the place of the
distance in a round annulus.

:::{prf:proposition} Increasing changes of the height
:label: prop-change-of-the-height

Let $J$ and $J'$ be open intervals, let $\varphi\colon J\to J'$ be a strictly increasing bijection, and let
$\Phi\colon\mathbb{R}\times J\to\mathbb{R}\times J'$ be the map $\Phi(x,y)=(x,\varphi(y))$.

1. If $F$ is a positive twist lift of $\mathbb{R}\times J$ with the period $\ell$, then $\Phi\circ F\circ\Phi^{-1}$ is a positive twist lift
   of $\mathbb{R}\times J'$ with the period $\ell$.
1. If $F$ is a monotone twist map of $\mathbb{R}\times J$ with the period $\ell$, and if $\varphi$ is of class $C^1$ with $\varphi'(y)>0$
   for all $y\in J$, then $\Phi\circ F\circ\Phi^{-1}$ is a monotone twist map of $\mathbb{R}\times J'$ with the period $\ell$.
:::

:::{prf:proof}
(1) A strictly increasing bijection between open intervals is a homeomorphism ({prf:ref}`prop-monotone-dense-image`(2)), and so is $\Phi$.
Let $G=\Phi\circ F\circ\Phi^{-1}$. Then

$$
G(x,y)=\bigl(F_1(x,\varphi^{-1}(y)),\ \varphi(F_2(x,\varphi^{-1}(y)))\bigr).
$$

The map $\Phi$ commutes with the deck translations, and so does $G$. The function $y\mapsto G_1(x,y)$ is strictly increasing, because
$\varphi^{-1}$ is. Let $c\in J'$, and let $d$ and $d'$ be the numbers that belong to $\varphi^{-1}(c)$ and $F$. Then $\varphi(d)$ and
$\varphi(d')$ have the required property for $c$ and $G$.

(2) By {prf:ref}`thm-derivative-inverse-function` the function $\varphi^{-1}$ is differentiable, and its derivative at $y$ is
$1/\varphi'(\varphi^{-1}(y))$, which is positive and depends continuously on $y$. So $\Phi$, $\Phi^{-1}$, $G$, and
$G^{-1}=\Phi\circ F^{-1}\circ\Phi^{-1}$ are of class $C^1$, by the chain rule ({prf:ref}`thm-chain-rule-normed`), and
$\partial_yG_1(x,y)=\partial_yF_1(x,\varphi^{-1}(y))\,(\varphi^{-1})'(y)>0$.
:::

(sec-tw-inverse)=
## The inverse of a twist map

Let $F$ be a positive twist lift. The image of the vertical line through $x$ is the graph of a function on an interval. This graph cuts the
strip into two parts, which are the images of the points on the left and on the right of the vertical line. The image of the left side lies
above the graph.

:::{prf:lemma} The image of a vertical line
:label: lem-image-of-a-vertical-line

Let $F$ be a positive twist lift of the strip $\mathbb{R}\times I$, where $I$ is a compact interval $[a,b]$ with $a<b$ or an open interval.
Let $x\in\mathbb{R}$ and $I_x=\{F_1(x,y):y\in I\}$. For $X\in I_x$ let $g_x(X)=F_2(x,y)$, where $y$ is the only point of $I$ with
$F_1(x,y)=X$. Let $X\in I_x$ and $w\in I$, and let $(u,v)=F^{-1}(X,w)$. If $w>g_x(X)$, then $u<x$. If $w=g_x(X)$, then $u=x$. If $w<g_x(X)$,
then $u>x$.
:::

:::{prf:proof}
If $w=g_x(X)$, then $(X,w)=F(x,y)$ for some $y$, and so $u=x$. The function $y\mapsto F_1(x,y)$ is continuous and strictly increasing. So
$I_x$ is an interval, the inverse function is continuous ({prf:ref}`thm-derivative-inverse-function`), and $g_x$ is continuous. The image
$\Gamma$ of $\{x\}\times I$ under $F$ is the graph of $g_x$. Let $\alpha=\inf I_x$ and $\beta=\sup I_x$, which can be infinite. Let $A$ be
the set of the points $(X,w)\in\mathbb{R}\times I$ with $X\in I_x$ and $w>g_x(X)$, or with $X\notin I_x$ and $X\leq\alpha$. Let $B$ be the
set of the points $(X,w)\in\mathbb{R}\times I$ with $X\in I_x$ and $w<g_x(X)$, or with $X\notin I_x$ and $X\geq\beta$. These sets are
disjoint, and their union is the complement of $\Gamma$.

The set $A$ is open in the strip. Let $(X,w)\in A$. If $\alpha<X<\beta$, then $A$ is a neighbourhood of $(X,w)$, because $g_x$ is
continuous. If $X<\alpha$, this is clear. The remaining cases are $X=\alpha$ and $X=\beta$. If $I=[a,b]$, then $I_x=[\alpha,\beta]$,
$g_x(\alpha)=a$, and $g_x(\beta)=b$. So $X=\beta$ is impossible. For $X=\alpha$ let $(X',w')$ be a point close to $(X,w)$. It belongs to $A$
if $X'<\alpha$, by the definition of $A$, and also if $X'\geq\alpha$, because $g_x$ is continuous. If $I$ is open, then
$I_x=(\alpha,\beta)$, and so $X=\alpha$. Choose $c\in I$ with $c<w$. Since $F$ preserves the ends, $g_x(X')<c$ for all $X'\in I_x$ that are
close to $\alpha$. So again all points $(X',w')$ close to $(\alpha,w)$ belong to $A$. In the same way $B$ is open.

Let $\Sigma_-$ and $\Sigma_+$ be the sets of the points of $\mathbb{R}\times I$ whose first coordinate is less than $x$ and greater than
$x$, respectively. They are connected, and so are their images under $F$, which are disjoint from $\Gamma$ and have the union $A\cup B$. So
each of the two images is contained in $A$ or in $B$ ({prf:ref}`prop-connected-subsets`(2)). Let $y\in I$ and $(X_0,w_0)=F(x,y)$. For
$n\geq1$ the point $(x-n\ell,y)$ belongs to $\Sigma_-$, and its image is $(X_0-n\ell,w_0)$. If $\alpha>-\infty$, then $X_0-n\ell<\alpha$ for
large $n$, and the image belongs to $A$. If $\alpha=-\infty$, then $I$ is open, and since $F$ preserves the ends, $g_x(X_0-n\ell)<w_0$ for
large $n$. Again the image belongs to $A$. So $F(\Sigma_-)\subseteq A$. In the same way $F(\Sigma_+)\subseteq B$, by means of the points
$(x+n\ell,y)$. Since the union of the two images is $A\cup B$, we have $F(\Sigma_-)=A$ and $F(\Sigma_+)=B$. This is the claim for $w>g_x(X)$
and for $w<g_x(X)$.
:::

:::{prf:theorem} The inverse of a twist lift
:label: thm-inverse-of-a-twist-lift

Let $F$ be a positive twist lift of the closed strip $\mathbb{R}\times[a,b]$ with the period $\ell$. Then $F^{-1}$ is a negative twist lift
with the period $\ell$. In particular, for every $x\in\mathbb{R}$ the first coordinate of $F^{-1}(x,y)$ is a strictly decreasing function of
$y\in[a,b]$.
:::

:::{prf:proof}
The map $F^{-1}$ commutes with $T$ by {prf:ref}`prop-homeomorphisms-induced-on-the-annulus`(2), and it preserves the two boundary lines by
{prf:ref}`prop-invariant-horizontal-lines`. Let $X\in\mathbb{R}$ and $a\leq w<w'\leq b$, and let $(x,y)=F^{-1}(X,w)$. Then $X\in I_x$ and
$g_x(X)=w$ in the notation of {prf:ref}`lem-image-of-a-vertical-line`. Since $w'>g_x(X)$, the first coordinate of $F^{-1}(X,w')$ is less
than $x$.
:::

:::{prf:corollary} Negative twist lifts
:label: cor-negative-twist-lifts

A homeomorphism $F$ of the closed strip $\mathbb{R}\times[a,b]$ onto itself is a negative twist lift with the period $\ell$ if and only if
$F^{-1}$ is a positive twist lift with the period $\ell$.
:::

:::{prf:proof}
If $F^{-1}$ is a positive twist lift, then $F$ is a negative one by {prf:ref}`thm-inverse-of-a-twist-lift`. Let $F$ be a negative twist
lift, and let $R(x,y)=(-x,y)$. The map $G=R\circ F\circ R$ commutes with $T$, because $T\circ R=R\circ T^{-1}$, and it preserves the two
boundary lines. We have $G_1(x,y)=-F_1(-x,y)$, and this is strictly increasing in $y$. So $G$ is a positive twist lift, and
$G^{-1}=R\circ F^{-1}\circ R$ is a negative one. By the same computation $F^{-1}=R\circ G^{-1}\circ R$ is a positive twist lift.
:::

:::{prf:proposition} The inverse of a twist lift of an open strip
:label: prop-inverse-of-a-twist-lift-of-an-open-strip

Let $J$ be an open interval, let $F$ be a homeomorphism of the open strip $\mathbb{R}\times J$ onto itself, and let $R(x,y)=(-x,y)$.

1. If $F$ is a positive twist lift with the period $\ell$, then $F^{-1}$ is a negative twist lift with the period $\ell$, and
   $R\circ F^{-1}\circ R$ is a positive one.
1. Let $F$ be a monotone twist map with the period $\ell$. Then $\det DF(p)>0$ for all $p\in\mathbb{R}\times J$, and the derivative of the
   first coordinate of $F^{-1}(x,y)$ with respect to $y$ is negative at all points. In particular $R\circ F^{-1}\circ R$ is a monotone twist
   map.
1. The map $F$ is a negative twist lift with the period $\ell$ if and only if $F^{-1}$ is a positive twist lift with the period $\ell$.
:::

:::{prf:proof}
(1) The map $F^{-1}$ commutes with $T$ by {prf:ref}`prop-homeomorphisms-induced-on-the-annulus`(2). Let $X\in\mathbb{R}$, let $w<w'$ be
points of $J$, and let $(x,y)=F^{-1}(X,w)$. Then $X\in I_x$ and $g_x(X)=w$ in the notation of {prf:ref}`lem-image-of-a-vertical-line`, and
so the first coordinate of $F^{-1}(X,w')$ is less than $x$. To show that $F^{-1}$ preserves the ends, let $c\in J$. There is $c'\in J$ with
$c'\geq c$ such that $F_2(x,y)>c$ for all $x$ and all $y>c'$. On the compact set $[0,\ell]\times[c,c']$ the function $F_2$ has a least value
$m\in J$, and by periodicity $F_2\geq m$ on $\mathbb{R}\times[c,c']$. So $F_2(x,y)\geq d$ for all $x$ and all $y\geq c$, where
$d=\min(m,c)$. Hence the second coordinate of $F^{-1}(X,w)$ is less than $c$ if $w<d$. The upper end is treated in the same way. So $F^{-1}$
is a negative twist lift. The map $R\circ F^{-1}\circ R$ commutes with $T$, because $T\circ R=R\circ T^{-1}$. Its second coordinate at
$(x,y)$ is that of $F^{-1}(-x,y)$, and its first coordinate is the negative of that of $F^{-1}(-x,y)$. So it is a positive twist lift.

(2) Let $K$ be the first coordinate of $F^{-1}$, let $p\in\mathbb{R}\times J$, and let $q=F(p)$. By the chain rule $D(F^{-1})(q)$ is the
inverse of $DF(p)$, so $\det DF(p)\neq0$, and the formula for the inverse of a matrix with two rows gives
$\partial_yK(q)=-\partial_yF_1(p)/\det DF(p)$. This number is not $0$, and it is not positive, because $K$ is decreasing in $y$ by (1). So
it is negative, and $\det DF(p)>0$. The first coordinate of $R\circ F^{-1}\circ R$ at $(x,y)$ is $-K(-x,y)$, and its derivative with respect
to $y$ is positive.

(3) If $F^{-1}$ is a positive twist lift, then $F$ is a negative one by (1). Let $F$ be a negative twist lift, and let $G=R\circ F\circ R$.
The map $G$ commutes with $T$, because $T\circ R=R\circ T^{-1}$. It preserves the ends, because $G_2(x,y)=F_2(-x,y)$, and
$G_1(x,y)=-F_1(-x,y)$ is strictly increasing in $y$. So $G$ is a positive twist lift, and $F^{-1}=R\circ G^{-1}\circ R$ is a positive one by
(1).
:::

A reversal of the height changes the sign of the twist as well.

:::{prf:proposition} Conjugation by a reversal of the height
:label: prop-conjugation-by-a-reversal-of-the-height

Let $r\colon[a,b]\to[a,b]$ be a strictly decreasing homeomorphism, for example $r(y)=a+b-y$, and let $I_r(x,y)=(x,r(y))$. Let $F$ be a
homeomorphism of $\mathbb{R}\times[a,b]$ onto itself. Then $F$ is a positive twist lift with the period $\ell$ if and only if
$I_r\circ F\circ I_r^{-1}$ is a negative one, and $F$ is a negative twist lift with the period $\ell$ if and only if
$I_r\circ F\circ I_r^{-1}$ is a positive one.
:::

:::{prf:proof}
Let $G=I_r\circ F\circ I_r^{-1}$. Then $G(x,y)=(F_1(x,r^{-1}(y)),\ r(F_2(x,r^{-1}(y))))$. The map $I_r$ commutes with $T$, and $r$ exchanges
$a$ and $b$. So $G$ commutes with $T$ if $F$ does, and $G$ preserves the two boundary lines if $F$ does. The function $G_1(x,\,\cdot\,)$ is
the composition of $F_1(x,\,\cdot\,)$ with a strictly decreasing bijection of $[a,b]$. This proves the implications from $F$ to $G$. The
converse implications follow, because $F=I_{r}^{-1}\circ G\circ I_{r}$, and $I_r^{-1}=I_{r^{-1}}$ with the strictly decreasing homeomorphism
$r^{-1}$.
:::

In an open strip a decreasing change of the height reverses the twist as well, and the inverse map then has a positive twist. For example,
let the height be an angle in $(0,\pi)$ that is replaced by its cosine.

:::{prf:proposition} Decreasing changes of the height
:label: prop-decreasing-changes-of-the-height

Let $J$ and $J'$ be open intervals, let $\varphi\colon J\to J'$ be a strictly decreasing bijection, and let
$\Phi\colon\mathbb{R}\times J\to\mathbb{R}\times J'$ be the map $\Phi(x,y)=(x,\varphi(y))$. Let $F$ be a positive twist lift of
$\mathbb{R}\times J$ with the period $\ell$, and let $G=\Phi\circ F\circ\Phi^{-1}$.

1. The map $G$ is a negative twist lift of $\mathbb{R}\times J'$ with the period $\ell$, and $G^{-1}$ is a positive one.
1. If $F$ is a monotone twist map, and if $\varphi$ is of class $C^1$ with $\varphi'(y)<0$ for all $y\in J$, then $G^{-1}$ is a monotone
   twist map of $\mathbb{R}\times J'$ with the period $\ell$.
:::

:::{prf:proof}
(1) The function $-\varphi$ is a strictly increasing bijection of $J$ onto an open interval. So $-\varphi$ and $\varphi$ are homeomorphisms
({prf:ref}`prop-monotone-dense-image`(2)), and so is $\Phi$. Let $H$ be a homeomorphism of $\mathbb{R}\times J$ onto itself that commutes
with the deck translation and preserves the ends, and let $H'=\Phi\circ H\circ\Phi^{-1}$. Then

$$
H'(x,y)=\bigl(H_1(x,\varphi^{-1}(y)),\ \varphi(H_2(x,\varphi^{-1}(y)))\bigr),
$$

and $H'$ commutes with the deck translation. Let $c\in J'$, and let $d$ and $d'$ be the numbers that belong to $\varphi^{-1}(c)$ and $H$. If
$y\in J'$ and $y<\varphi(d')$, then $\varphi^{-1}(y)>d'$, and so $H_2(x,\varphi^{-1}(y))>\varphi^{-1}(c)$ and $H'_2(x,y)<c$ for all
$x\in\mathbb{R}$. In the same way $H'_2(x,y)>c$ if $y>\varphi(d)$. So $H'$ preserves the ends.

This applies to $H=F$, and also to $H=F^{-1}$, which is a negative twist lift by
{prf:ref}`prop-inverse-of-a-twist-lift-of-an-open-strip`(1). The function $G_1(x,y)=F_1(x,\varphi^{-1}(y))$ is strictly decreasing in $y$.
So $G$ is a negative twist lift. Let $K$ be the first coordinate of $F^{-1}$. The first coordinate of
$G^{-1}=\Phi\circ F^{-1}\circ\Phi^{-1}$ at $(x,y)$ is $K(x,\varphi^{-1}(y))$. It is strictly increasing in $y$, because $K(x,\,\cdot\,)$ and
$\varphi^{-1}$ are strictly decreasing. So $G^{-1}$ is a positive twist lift.

(2) By {prf:ref}`thm-derivative-inverse-function` the function $\varphi^{-1}$ is differentiable, and its derivative at $y$ is
$1/\varphi'(\varphi^{-1}(y))$, which is negative and depends continuously on $y$. So $\Phi$, $\Phi^{-1}$, $G$, and $G^{-1}$ are of class
$C^1$, by the chain rule ({prf:ref}`thm-chain-rule-normed`). The derivative of the first coordinate of $G^{-1}$ with respect to $y$ is
$\partial_yK(x,\varphi^{-1}(y))\,(\varphi^{-1})'(y)$. Both factors are negative, the first one by
{prf:ref}`prop-inverse-of-a-twist-lift-of-an-open-strip`(2), and so the product is positive.
:::

(sec-tw-exact)=
## Exact maps and area

Let $J$ be an open interval, and let $\varrho$ be a positive continuous function on the strip $\mathbb{R}\times J$. If $g$ is a function
with $\partial_yg=\varrho$, then the one-form $g\,dx$ is, up to the sign, a primitive of the area form $\varrho\,dx\,dy$. For $\varrho=1$
one can take $g(x,y)=y$. A map $F$ of class $C^2$ that preserves the area and the orientation changes the form $g\,dx$ by a closed form. On
the annulus a closed form need not have a primitive, and exactness is the condition that this one has.

:::{prf:definition} Exact maps of the strip
:label: def-exact-map-of-the-strip

Let $\ell>0$, let $J$ be an open interval, and let $g\colon\mathbb{R}\times J\to\mathbb{R}$ be a function. A differentiable map $F$ of
$\mathbb{R}\times J$ to itself is *exact* for the form $g\,dx$ with the period $\ell$ if there is a function
$S\colon\mathbb{R}\times J\to\mathbb{R}$ of class $C^1$ with $S(x+\ell,y)=S(x,y)$ for all $(x,y)\in\mathbb{R}\times J$ such that

$$
\partial_xS(p)=g(F(p))\,\partial_xF_1(p)-g(p)\qquad\text{and}\qquad\partial_yS(p)=g(F(p))\,\partial_yF_1(p)
$$

for all $p\in\mathbb{R}\times J$. In the language of differential forms this says that $F^{*}(g\,dx)-g\,dx=dS$.
:::

For $g(x,y)=y$ the condition is $F_2\,dF_1-y\,dx=dS$. If a diffeomorphism that commutes with the deck translation is exact for this form,
then the diffeomorphism of the annulus that it induces is called globally canonical, or exact symplectic. The function $S$ is determined by
$F$ and $g$ up to a constant. The definition does not require that $F$ commute with the deck translation.

:::{prf:proposition} The flux of an exact map
:label: prop-flux-of-an-exact-map

Let $J$ be an open interval, and let $F$ be a map of $\mathbb{R}\times J$ to itself that is exact for $g\,dx$ with the period $\ell$. For
all $y\in J$ and $s\in\mathbb{R}$ we have

$$
\int_s^{s+\ell}\bigl(g(F(x,y))\,\partial_xF_1(x,y)-g(x,y)\bigr)\,dx=0.
$$

In particular, if the integrand is equal to a constant $c$ for some $y\in J$ and all $x\in\mathbb{R}$, then $c=0$.
:::

:::{prf:proof}
Let $S$ be as in {prf:ref}`def-exact-map-of-the-strip`. The integrand is the continuous function $x\mapsto\partial_xS(x,y)$. So the integral
is $S(s+\ell,y)-S(s,y)=0$ ({prf:ref}`thm-second-fundamental-theorem-of-calculus`). If the integrand is $c$, then the integral is $c\,\ell$.
:::

For $g(x,y)=y$ and a map $F$ of class $C^1$ that commutes with the deck translation, the integral is the signed area between the circle at
the height $y$ and its image in the annulus. If $F$ preserves the area and the orientation, then the domain between two circles and its
image have the same area, and so the integral is the same for all heights $y$. It is then called the flux of $F$.

The next proposition treats changes of the height that may depend on $x$.

:::{prf:proposition} Exact maps and changes of the height
:label: prop-exact-maps-and-changes-of-the-height

Let $J$ and $J'$ be open intervals. Let $\varphi\colon\mathbb{R}\times J\to J'$ be differentiable, let $\psi\colon\mathbb{R}\times J'\to J$
be of class $C^1$ with $\psi(x+\ell,y)=\psi(x,y)$, and suppose that $\varphi(x,\psi(x,y))=y$ for all $(x,y)\in\mathbb{R}\times J'$. Let
$\Phi(x,y)=(x,\varphi(x,y))$ and $\Psi(x,y)=(x,\psi(x,y))$. Let $g$ and $g'$ be functions on $\mathbb{R}\times J$ and on
$\mathbb{R}\times J'$ with $g'\circ\Phi=g$. If $F$ is a map of $\mathbb{R}\times J$ to itself that is exact for $g\,dx$ with the period
$\ell$, then $\Phi\circ F\circ\Psi$ is exact for $g'\,dx$ with the period $\ell$.
:::

:::{prf:proof}
Let $S$ be the function for $F$ in {prf:ref}`def-exact-map-of-the-strip`, let $G=\Phi\circ F\circ\Psi$, and let $S'=S\circ\Psi$. By the
chain rule ({prf:ref}`thm-chain-rule-normed`) the map $G$ is differentiable, and $S'$ is of class $C^1$. We have $S'(x+\ell,y)=S'(x,y)$. Let
$q\in\mathbb{R}\times J'$ and $p=\Psi(q)$. Since $\Phi$ and $\Psi$ do not change the first coordinate, $G_1=F_1\circ\Psi$. Moreover
$g'(G(q))=g'(\Phi(F(p)))=g(F(p))$ and $g'(q)=g'(\Phi(p))=g(p)$. The derivatives at $p$ and at $q$, applied to vectors, satisfy

$$
\begin{aligned}
DS'(q)v&=DS(p)\,D\Psi(q)v=g(F(p))\,DF_1(p)\,D\Psi(q)v-g(p)\,(D\Psi(q)v)_1\\
&=g'(G(q))\,DG_1(q)v-g'(q)\,v_1
\end{aligned}
$$

for $v=(v_1,v_2)\in\mathbb{R}^2$. For $v=(1,0)$ and $v=(0,1)$ this is the claim.
:::

:::{prf:theorem} Exact maps preserve area
:label: thm-exact-maps-preserve-area

Let $J$ be an open interval, and let $F$ be a map of $\mathbb{R}\times J$ to itself that is exact for $g\,dx$ with some period. Let
$p\in\mathbb{R}\times J$ be a point such that $F$ is of class $C^1$ in a neighbourhood of $p$ and $g$ is differentiable at $p$ and at
$F(p)$. Then

$$
\partial_yg(F(p))\cdot\det DF(p)=\partial_yg(p).
$$

In particular, if $F$ is of class $C^1$ and exact for $y\,dx$, then $\det DF(p)=1$ for all $p\in\mathbb{R}\times J$.
:::

:::{prf:proof}
Let $S$ be as in {prf:ref}`def-exact-map-of-the-strip`, and let $u=g\circ F$. The function $u$ is differentiable at $p$. In a neighbourhood
of $p$ let

$$
W(q)=S(q)-u(p)\,F_1(q)+g(p)\,q_1\qquad(q=(q_1,q_2)).
$$

This is a differentiable function, and by the formulas for the derivatives of $S$ we have $DW(q)w=(u(q)-u(p))\,DF_1(q)w-(g(q)-g(p))\,w_1$
for $w=(w_1,w_2)\in\mathbb{R}^2$. In particular $DW(p)=0$. As $q$ tends to $p$, we have $u(q)-u(p)=Du(p)(q-p)+o(\|q-p\|)$ and
$g(q)-g(p)=Dg(p)(q-p)+o(\|q-p\|)$, and $DF_1(q)$ converges to $DF_1(p)$. So

$$
DW(q)w=Du(p)(q-p)\,DF_1(p)w-Dg(p)(q-p)\,w_1+o(\|q-p\|)\,\|w\| .
$$

Hence $W$ is twice differentiable at $p$, and its second derivative there is the bilinear form $(v,w)\mapsto Du(p)v\,DF_1(p)w-Dg(p)v\,w_1$.
It is symmetric by {prf:ref}`thm-symmetric-second-derivative`(2). For the vectors $(1,0)$ and $(0,1)$ this gives

$$
\partial_xu(p)\,\partial_yF_1(p)=\partial_yu(p)\,\partial_xF_1(p)-\partial_yg(p).
$$

By the chain rule $\partial_xu(p)=\partial_xg(F(p))\,\partial_xF_1(p)+\partial_yg(F(p))\,\partial_xF_2(p)$, and the same holds for
$\partial_y$. We insert this. The terms with $\partial_xg(F(p))$ cancel, and what remains is
$\partial_yg(F(p))\,\bigl(\partial_xF_1(p)\,\partial_yF_2(p)-\partial_yF_1(p)\,\partial_xF_2(p)\bigr)=\partial_yg(p)$. For $g(x,y)=y$ we
have $\partial_yg=1$.
:::

:::{prf:theorem} Exact homeomorphisms preserve a measure
:label: thm-exact-maps-preserve-a-measure

Let $J$ be an open interval, and let $F$ be a homeomorphism of $\mathbb{R}\times J$ onto itself of class $C^1$ that is exact for $g\,dx$
with some period. Suppose that $g$ is differentiable and that $\varrho=\partial_yg$ is positive on $\mathbb{R}\times J$. Then $F$ preserves
the measure $\varrho\,dx\,dy$, that is, the measure on the Borel sets of $\mathbb{R}\times J$ that has the density $\varrho$ with respect to
Lebesgue measure.
:::

:::{prf:proof}
The function $\varrho$ is measurable, because it is the limit of difference quotients of the continuous function $g$. By
{prf:ref}`thm-exact-maps-preserve-area` we have $\varrho(F(p))\det DF(p)=\varrho(p)$ for all $p$, and so $\det DF(p)>0$. Let $B$ be a Borel
subset of $\mathbb{R}\times J$. By {prf:ref}`cor-change-of-variables-for-diffeomorphisms`, applied to $\varrho\,1_B$,

$$
\int_B\varrho(q)\,dq=\int_{F^{-1}(B)}\varrho(F(p))\,|\det DF(p)|\,dp=\int_{F^{-1}(B)}\varrho(p)\,dp .
$$

This is the claim.
:::

In the situation of the theorem $\det DF$ is positive, and so $F^{-1}$ is of class $C^1$ ({prf:ref}`cor-diffeomorphisms`). Hence a positive
twist lift of class $C^1$ that is exact for such a form $g\,dx$ and satisfies $\partial_yF_1>0$ is a monotone twist map.

If $F$ commutes with the deck translation and $\varrho$ is periodic, then the measure passes to the annulus.

:::{prf:corollary} The invariant measure on the annulus
:label: cor-invariant-measure-on-the-annulus

Let $J$ be an open interval, and let $F$ be a homeomorphism of $\mathbb{R}\times J$ onto itself of class $C^1$ that commutes with the deck
translation $T$ and is exact for $g\,dx$ with the period $\ell$. Suppose that $g$ is of class $C^1$ and that $\varrho=\partial_yg$ is
positive, with $\varrho(x+\ell,y)=\varrho(x,y)$ for all $(x,y)$. Then

$$
\nu(C)=\int_{p^{-1}(C)\cap([0,\ell)\times J)}\varrho(x,y)\,dx\,dy
$$

defines a measure on the Borel sets of the annulus $\mathbb{T}_\ell\times J$ that is finite on compact sets and positive on nonempty open
sets, and the homeomorphism $f$ of the annulus that $F$ induces preserves $\nu$.
:::

:::{prf:proof}
Let $\mu$ be the measure $\varrho\,dx\,dy$ on $\mathbb{R}\times J$, and let $D=[0,\ell)\times J$. Then $\nu(C)=\mu(p^{-1}(C)\cap D)$, and
$\nu$ is a measure. A compact subset of the annulus is contained in $\mathbb{T}_\ell\times[c,c']$ for some $c,c'\in J$, and $\varrho$ is
bounded on the compact set $[0,\ell]\times[c,c']$. So $\nu$ is finite on compact sets. If $C$ is open and not empty, then $p^{-1}(C)$ is
open and invariant under $T$, and so it meets the open set $(0,\ell)\times J$. Hence $\nu(C)>0$, because $\varrho>0$.

The group $\mathbb{Z}$ acts on $\mathbb{R}\times J$ by the maps $T^m$. The measure $\mu$ is invariant, because $\varrho$ is periodic, and
$D$ is a strict fundamental domain ({prf:ref}`def-measurable-fundamental-domain`). So is $F(D)$, because $F$ is a homeomorphism that
commutes with $T$. Both are fundamental domains for $\mu$ ({prf:ref}`prop-fundamental-domain-criteria`(1)). Let $C$ be a Borel subset of the
annulus, and let $A=p^{-1}(C)$. Then $p^{-1}(f^{-1}(C))=F^{-1}(A)$. By {prf:ref}`thm-exact-maps-preserve-a-measure` and by
{prf:ref}`thm-integrals-of-invariant-functions-over-fundamental-domains`(3), applied to the invariant set $A$,

$$
\begin{aligned}
\nu(f^{-1}(C))&=\mu(F^{-1}(A)\cap D)=\mu\bigl(F^{-1}(A\cap F(D))\bigr)\\
&=\mu(A\cap F(D))=\mu(A\cap D)=\nu(C).
\end{aligned}
$$
:::

Exactness is a stronger condition than the preservation of area and orientation, and the difference is the flux.

:::{prf:proposition} Area-preserving maps with zero flux
:label: prop-area-preserving-maps-with-zero-flux

Let $J$ be an open interval, let $g\colon\mathbb{R}\times J\to\mathbb{R}$ be of class $C^1$ with $g(x+\ell,y)=g(x,y)$, and let
$\varrho=\partial_yg$. Let $F$ be a map of $\mathbb{R}\times J$ to itself of class $C^2$ that commutes with the deck translation. Then $F$
is exact for $g\,dx$ with the period $\ell$ if and only if $\varrho(F(p))\,\det DF(p)=\varrho(p)$ for all $p\in\mathbb{R}\times J$ and

$$
\int_0^\ell\bigl(g(F(x,y_0))\,\partial_xF_1(x,y_0)-g(x,y_0)\bigr)\,dx=0
$$

for one $y_0\in J$.
:::

:::{prf:proof}
If $F$ is exact, then the two conditions hold by {prf:ref}`thm-exact-maps-preserve-area` and {prf:ref}`prop-flux-of-an-exact-map`.
Conversely let them hold. The functions $A=(g\circ F)\,\partial_xF_1-g$ and $B=(g\circ F)\,\partial_yF_1$ are of class $C^1$. Since
$\partial_y\partial_xF_1=\partial_x\partial_yF_1$ ({prf:ref}`thm-symmetric-second-derivative`), we have

$$
\partial_yA-\partial_xB=\partial_y(g\circ F)\,\partial_xF_1-\partial_x(g\circ F)\,\partial_yF_1-\varrho .
$$

By the chain rule $\partial_x(g\circ F)=(\partial_xg\circ F)\,\partial_xF_1+(\varrho\circ F)\,\partial_xF_2$ and
$\partial_y(g\circ F)=(\partial_xg\circ F)\,\partial_yF_1+(\varrho\circ F)\,\partial_yF_2$. The terms with $\partial_xg$ cancel, and so
$\partial_yA-\partial_xB=(\varrho\circ F)\,\det DF-\varrho=0$. Let

$$
S(x,y)=\int_0^xA(s,y_0)\,ds+\int_{y_0}^yB(x,t)\,dt .
$$

By the fundamental theorem of calculus ({prf:ref}`thm-first-fundamental-theorem-of-calculus`) $\partial_yS=B$. By differentiation under the
integral sign ({prf:ref}`thm-integrals-with-parameter`(2))

$$
\partial_xS(x,y)=A(x,y_0)+\int_{y_0}^y\partial_xB(x,t)\,dt=A(x,y_0)+\int_{y_0}^y\partial_yA(x,t)\,dt=A(x,y).
$$

So $S$ is of class $C^1$ ({prf:ref}`thm-partial-derivatives`(3)). Since $F$ commutes with the deck translation and $g$ is periodic, $A$ and
$B$ have the period $\ell$ in $x$. Hence $S(x+\ell,y)-S(x,y)=\int_x^{x+\ell}A(s,y_0)\,ds=\int_0^\ell A(s,y_0)\,ds=0$.
:::

:::{prf:example} Exact twist maps
:label: ex-exact-twist-maps

We take $g(x,y)=y$.

1. Let $J$ be an open interval, and let $h\colon J\to\mathbb{R}$ be of class $C^1$. The map $F(x,y)=(x+h(y),y)$ is exact with every period.
   Here $\partial_xF_1=1$ and $\partial_yF_1=h'(y)$, and so $S(x,y)$ is a primitive of the function $y\,h'(y)$ of $y$. For $h(y)=y$ it is
   $\frac12y^2$.
1. Let $c\neq0$. The map $F(x,y)=(x+y,y+c)$ preserves Lebesgue measure, since it is the composition of a linear map with the determinant $1$
   and a translation. But it is not exact with any period, because the integrand in {prf:ref}`prop-flux-of-an-exact-map` is $(y+c)-y=c$.
:::

:::{prf:example} The exactness of the standard map
:label: ex-exactness-of-the-standard-map

The standard map $S_\varepsilon$ of {prf:ref}`ex-standard-map` is exact for $y\,dx$ with the period $1$, and it preserves Lebesgue measure
of the plane. For let $Y=y+\varepsilon\sin(2\pi x)$ be its second coordinate. Its first coordinate is $x+Y$, and

$$
Y\,d(x+Y)-y\,dx=\varepsilon\sin(2\pi x)\,dx+Y\,dY=d\Bigl(\tfrac12Y^2-\tfrac{\varepsilon}{2\pi}\cos(2\pi x)\Bigr).
$$

So the function $S(x,y)=\frac12(y+\varepsilon\sin(2\pi x))^2-\frac{\varepsilon}{2\pi}\cos(2\pi x)$ has the properties in
{prf:ref}`def-exact-map-of-the-strip`, and Lebesgue measure is preserved by {prf:ref}`thm-exact-maps-preserve-a-measure`.
:::

(sec-tw-generating-function)=
## The generating function

A monotone twist map is determined by the positions $x$ of the points and $X$ of their images.

:::{prf:proposition} Twist coordinates
:label: prop-twist-coordinates

Let $J$ be an open interval, let $F$ be a monotone twist map of $\mathbb{R}\times J$, and let $Q\colon\mathbb{R}\times J\to\mathbb{R}^2$ be
the map $Q(x,y)=(x,F_1(x,y))$. Then $Q$ is injective, the set $D=Q(\mathbb{R}\times J)$ is open, and the inverse map
$D\to\mathbb{R}\times J$ is of class $C^1$.
:::

:::{prf:proof}
The map $Q$ is injective, because $F_1(x,y)$ is strictly increasing in $y$. It is of class $C^1$, and $\det DQ(x,y)=\partial_yF_1(x,y)>0$.
So the claim follows from {prf:ref}`cor-diffeomorphisms`.
:::

The set $D$ consists of the pairs $(x,X)$ for which the image of the vertical line through $x$ meets the vertical line through $X$. For
every $x$ the set of the numbers $X$ with $(x,X)\in D$ is an open interval. The set $D$ is invariant under the translation
$(x,X)\mapsto(x+\ell,X+\ell)$, because $F$ commutes with the deck translation.

:::{prf:theorem} The generating function of an exact twist map
:label: thm-generating-function-of-a-twist-map

Let $J$ be an open interval, let $F$ be a monotone twist map of $\mathbb{R}\times J$ with the period $\ell$ that is exact for $g\,dx$ with
the period $\ell$, and let $S$ be a function as in {prf:ref}`def-exact-map-of-the-strip`. Let $Q$ and $D$ be as in
{prf:ref}`prop-twist-coordinates`, and let $h=S\circ Q^{-1}\colon D\to\mathbb{R}$. Then $h$ is differentiable, and for all
$(x,y)\in\mathbb{R}\times J$ and $X=F_1(x,y)$ we have

$$
\partial_1h(x,X)=-g(x,y)\qquad\text{and}\qquad\partial_2h(x,X)=g(F(x,y)).
$$
:::

:::{prf:proof}
By {prf:ref}`prop-twist-coordinates` and the chain rule ({prf:ref}`thm-chain-rule-normed`) the function $h$ is of class $C^1$. We
differentiate the equation $S(x,y)=h(x,F_1(x,y))$. With the formulas for the derivatives of $S$ this gives

$$
\begin{aligned}
g(F(x,y))\,\partial_yF_1(x,y)&=\partial_2h(x,X)\,\partial_yF_1(x,y),\\
g(F(x,y))\,\partial_xF_1(x,y)-g(x,y)&=\partial_1h(x,X)+\partial_2h(x,X)\,\partial_xF_1(x,y).
\end{aligned}
$$

Since $\partial_yF_1(x,y)>0$, the first equation gives the formula for $\partial_2h$, and then the second one gives the formula for
$\partial_1h$.
:::

The function $h$ is called the *generating function* of $F$ for the form $g\,dx$. It is of class $C^1$, because $S$ and $Q^{-1}$ are, and it
is determined by $F$ and $g$ up to a constant. In the case $g(x,y)=y$ the theorem says that $F(x,y)=(X,Y)$ if and only if $(x,X)\in D$,
$y=-\partial_1h(x,X)$, and $Y=\partial_2h(x,X)$. So $F$ is determined by $h$.

:::{prf:proposition} Periodicity of the generating function
:label: prop-periodicity-of-the-generating-function

In the situation of {prf:ref}`thm-generating-function-of-a-twist-map` we have $h(x+\ell,X+\ell)=h(x,X)$ for all $(x,X)\in D$.
:::

:::{prf:proof}
Let $(x,X)=Q(x,y)$. Then $Q(x+\ell,y)=(x+\ell,F_1(x+\ell,y))=(x+\ell,X+\ell)$. So $h(x+\ell,X+\ell)=S(x+\ell,y)=S(x,y)=h(x,X)$.
:::

:::{prf:corollary} Orbits and the generating function
:label: cor-orbits-and-the-generating-function

In the situation of {prf:ref}`thm-generating-function-of-a-twist-map`, suppose that for every $x\in\mathbb{R}$ the function
$y\mapsto g(x,y)$ is injective on $J$. Let $(x_n)_{n\in\mathbb{Z}}$ be a sequence of real numbers with $(x_n,x_{n+1})\in D$ for all
$n\in\mathbb{Z}$. Then there is a point $z\in\mathbb{R}\times J$ such that $x_n$ is the first coordinate of $F^n(z)$ for all
$n\in\mathbb{Z}$ if and only if

$$
\partial_2h(x_{n-1},x_n)+\partial_1h(x_n,x_{n+1})=0\qquad\text{for all }n\in\mathbb{Z}.
$$

In this case $z$ is unique.
:::

:::{prf:proof}
For $n\in\mathbb{Z}$ let $y_n\in J$ be the number with $F_1(x_n,y_n)=x_{n+1}$. It exists and is unique by {prf:ref}`prop-twist-coordinates`.
If $x_n$ is the first coordinate of $F^n(z)$ for all $n$, then $F^n(z)=(x_n,y_n)$ for all $n$. In particular $z=(x_0,y_0)$. So a point $z$
exists if and only if $F(x_{n-1},y_{n-1})=(x_n,y_n)$ for all $n$. Let $Y_n=F_2(x_{n-1},y_{n-1})$. Then $F(x_{n-1},y_{n-1})=(x_n,Y_n)$, and
{prf:ref}`thm-generating-function-of-a-twist-map` gives $\partial_2h(x_{n-1},x_n)=g(x_n,Y_n)$ and $\partial_1h(x_n,x_{n+1})=-g(x_n,y_n)$.
The sum of these numbers is $0$ if and only if $Y_n=y_n$, because $g(x_n,\,\cdot\,)$ is injective.
:::

The equation in the corollary expresses a variational principle. If the numbers $x_k$ and $x_m$ with $k<m$ are fixed, then the sum
$\sum_{n=k}^{m-1}h(x_n,x_{n+1})$ is a function of $x_{k+1},\dots,x_{m-1}$, which is defined if all the pairs $(x_n,x_{n+1})$ belong to $D$.
Its partial derivative with respect to $x_n$ is $\partial_2h(x_{n-1},x_n)+\partial_1h(x_n,x_{n+1})$. So, under the hypotheses of the
corollary, the critical points of this function are the finite pieces of orbits whose first coordinates begin with $x_k$ and end with $x_m$.

:::{prf:example} The generating function of a shear
:label: ex-generating-function-of-a-shear

Let $a\in\mathbb{R}$ and $c>0$. The shear $(x,y)\mapsto(x+a+cy,y)$ of the plane is a monotone twist map with every period
({prf:ref}`ex-shears`(1)), and it is exact for $y\,dx$ with the function $S(x,y)=\frac12cy^2$ ({prf:ref}`ex-exact-twist-maps`(1)). Here
$X=x+a+cy$, so that $D=\mathbb{R}^2$ and $y=\frac1c(X-x-a)$. So the generating function of the shear is

$$
h(x,X)=\frac{(X-x-a)^2}{2c}.
$$
:::

:::{prf:example} The generating function of the standard map
:label: ex-generating-function-of-the-standard-map

Let $g(x,y)=y$, and let $S_\varepsilon$ be the standard map. Then $X=x+y+\varepsilon\sin(2\pi x)$, so that $D=\mathbb{R}^2$ and
$y+\varepsilon\sin(2\pi x)=X-x$. By {prf:ref}`ex-exactness-of-the-standard-map` the generating function is

$$
h(x,X)=\tfrac12(X-x)^2-\tfrac{\varepsilon}{2\pi}\cos(2\pi x).
$$

For $\varepsilon=0$ this is the generating function $\frac12(X-x)^2$ of the shear $(x,y)\mapsto(x+y,y)$
({prf:ref}`ex-generating-function-of-a-shear`). By {prf:ref}`cor-orbits-and-the-generating-function` a sequence $(x_n)_{n\in\mathbb{Z}}$ of
real numbers consists of the first coordinates of the points of an orbit of $S_\varepsilon$ if and only if

$$
x_{n+1}-2x_n+x_{n-1}=\varepsilon\sin(2\pi x_n)\qquad\text{for all }n\in\mathbb{Z}.
$$
:::

% history

In 1912 Poincaré stated a theorem on the one-to-one transformations of the ring between two concentric circles onto itself. If all points of
the outer circle advance in one sense and all points of the inner circle in the other, and if the transformation leaves an integral
$\iint f(x,y)\,dx\,dy$ with a positive function $f$ invariant, then two points inside the ring are fixed. Poincaré had verified this in many
special cases and had no general proof (Sections 1 and 2, Œuvres VI, pp. 499–501 of {cite}`Poincare1912`). Birkhoff published a proof for
continuous transformations that preserve areas in the following year (p. 14 of {cite}`Birkhoff1913`). The hypothesis is on the two circles
only, and not on the images of the radii. In the case $f=1$ Poincaré uses mixed coordinates. Let $x$ be the radial and $y$ the angular
coordinate, and let $(X,Y)$ be the image of $(x,y)$. Then $(X-x)\,dy-(Y-y)\,dX$ is the differential of a function that is periodic in $y$.
If the point is a function of $X$ and $y$, then the greatest and the least value of this function are taken at fixed points (Section 2,
Œuvres VI, p. 501 of {cite}`Poincare1912`). This is a generating function in the old angle and the new radius.

The condition that all radial directions are turned to the same side is in Birkhoff's memoir on the transformations of surfaces, which was
printed in March 1920, in a volume of the *Acta Mathematica* with the date 1922. It considers an analytic transformation of the plane near a
fixed point that has an invariant integral. In one of the cases that are distinguished there, it has in polar coordinates the form
$r_1=r+R$, $\varphi_1=\varphi+\theta+cr^2+S$ with a number $c\neq0$, which is assumed to be positive, and terms $R$ and $S$ of higher order
in $r$ (Sections 1, 2, and 43, pp. 2–4 and 80–81 of {cite}`Birkhoff1920`). For $R=S=0$ this is a shear as in {prf:ref}`ex-shears`(1). Near
the fixed point the transformation turns every radial direction to one side, and the inverse transformation turns it to the other side. A
neighbourhood with this property is called regular (Section 44, p. 85 of {cite}`Birkhoff1920`). Birkhoff's book of 1927 describes the motion
of a ball on a convex table by a transformation of a ring, whose coordinates are the position $\varphi$ of a point of reflection and the
angle $\theta$ between the path and the tangent. The image of a radial segment winds once around the ring. The angles at two successive
points of reflection are written as functions of the two positions, and this leads to the invariant integral
$\iint\sin\theta\,d\theta\,d\varphi$ (Chapter VI, Sections 7 and 8, pp. 171–176 of {cite}`Birkhoff1927`). A paper of 1932 states the
condition for a whole annulus. It considers analytic transformations that preserve the orientation and areas and turn every radial direction
to its left, except possibly on the two circles, such as $r_1=r$, $\theta_1=\theta+\lambda+cr^2$ with $c>0$ (Section 2, pp. 4–5 of
{cite}`Birkhoff1932Curves`).

Twist homeomorphisms are defined, as in {prf:ref}`def-twist-lift`, in a paper of Katok of 1982. They are the homeomorphisms of
$\mathbb{T}\times[0,1]$ that preserve the orientation and each of the two boundary circles and for which the first coordinate of a lift is a
strictly monotone function of the height. The paper says that the inverse of a right twist map is a left twist map, and conversely (Section
1, p. 185 of {cite}`Katok1982`). It gives a new proof of a theorem on quasi-periodic orbits from a paper of Mather {cite:p}`Mather1982`,
which we have not seen. Herman's volume of 1983 treats diffeomorphisms of class $C^1$ of the annuli $\mathbb{T}\times\mathbb{R}$,
$\mathbb{T}\times[0,\infty)$, and $\mathbb{T}\times[0,1]$ that are homotopic to the identity. Such a diffeomorphism deviates the vertical to
the right if its derivative maps the vertical vectors into a cone on the right and the derivative of the inverse maps them into the opposite
cone, both at a positive distance from the vertical direction that does not depend on the point (Chapter I, 1.1 and 1.2, pp. 4–5 of
{cite}`Herman1983`). In an appendix to this chapter Fathi gives a wider definition for homeomorphisms of $\mathbb{T}\times[0,\infty)$, by
the condition that the images of the verticals are transverse to the verticals (§ 2, pp. 40–41 of {cite}`Fathi1983`). In a paper of Mather
of 1984 a diffeomorphism of $\mathbb{T}\times\mathbb{R}$ is tilted to one side if the angle between the vertical direction and the image of
a vertical line, followed continuously along the image, always has the same sign (Section 2, p. 302 of {cite}`Mather1984`). If a
diffeomorphism of class $C^1$ of $\mathbb{T}\times\mathbb{R}$ preserves the two ends and satisfies $\partial F_1/\partial y>0$, then it is
tilted to the right in this sense. The converse is false, because the image of a vertical line can bend back. Herman remarks that the high
iterates of a diffeomorphism that deviates the vertical do not deviate it in general, although the angle between the vertical direction and
the image of a vertical segment, followed continuously, keeps its sign (Chapter I, remark after 2.4.4, p. 12 of {cite}`Herman1983`).

Exact maps come from the theory of canonical transformations. In the book of Arnold and Avez of 1968 a map of the product of a ball and a
torus, with the coordinates $p$ and $q$, is called globally canonical if it is homotopic to the identity and preserves the integral of
$p\,dq$ over every closed curve. Under a condition on its derivatives such a map is locally determined by a generating function $Pq+A(P,q)$
of the new momentum $P$ and the old position $q$, and it is globally canonical if and only if the function $A$ is single-valued (Appendix
33, pp. 243–244 of {cite}`ArnoldAvez1968`). Herman uses the condition in the form of {prf:ref}`def-exact-map-of-the-strip` for the form
$r\,d\theta$ (Chapter I, 4.3, p. 27 of {cite}`Herman1983`). One of Herman's examples is the map
$(\theta,r)\mapsto(\theta+r,\ r+\varphi(\theta+r))$ of $\mathbb{T}\times\mathbb{R}$, which preserves the area, and which is globally
canonical if and only if the integral of $\varphi$ over the circle is $0$ (Chapter I, 1.3, p. 5 of {cite}`Herman1983`). In this case its
generating function in the coordinates $\theta$ and $\Theta=\theta+r$ is $\frac12(\Theta-\theta)^2+\psi(\Theta)$ with a primitive $\psi$ of
$\varphi$ (Chapter I, 4.3, pp. 25–26 of {cite}`Herman1983`). Mather defines the flux of an area-preserving map of
$\mathbb{T}\times\mathbb{R}$ as a difference of two areas and computes that it is the integral of $h$ over the circle for the map
$(x,y)\mapsto(x+y+h(x),\ y+h(x))$ (Section 2, p. 303 of {cite}`Mather1984`).

This map with $h(x)=\frac k{2\pi}\sin(2\pi x)$ is the standard map of this page for $\varepsilon=\frac k{2\pi}$. Mather obtains it from the
difference equation in {prf:ref}`ex-generating-function-of-the-standard-map`, which several authors had studied numerically (Section 1, pp.
301–302 of {cite}`Mather1984`), and gives its generating function, with the opposite sign (Section 5, p. 305 of {cite}`Mather1984`).
Chenciner's report of 1985 has the generating function in the form of {prf:ref}`thm-generating-function-of-a-twist-map` for $g(x,y)=y$, also
with the opposite sign, for the lifts of twist maps that preserve the area, which are called monotone distortions there. Conversely the
function determines the map (pp. 152–153 of {cite}`Chenciner1985`). For Birkhoff's billiard it is the distance between two successive points
of reflection (p. 153 of {cite}`Chenciner1985`). The projections of the orbits to the line are the sequences with
$\partial_2h(x_{n-1},x_n)+\partial_1h(x_n,x_{n+1})=0$, which are called stationary states (p. 155 of {cite}`Chenciner1985`). The word
belongs to the physics of a chain of atoms, which the report describes after Aubry. The numbers $x_n$ are the positions of the atoms, and
the generating function is, up to the sign, the energy of the interaction of two neighbours. In the model of Frenkel and Kontorova this
energy is the sum of a quadratic function of $x_{n+1}-x_n$, a multiple of a cosine of $x_n$, and a constant (p. 153 of
{cite}`Chenciner1985`), as in {prf:ref}`ex-generating-function-of-the-standard-map`.

% formalisation-note

Most statements of this page are formalised in Tau Ceti, by the Tau Ceti contributors. The files that are named here without a folder are in
`TauCeti/Dynamics/TwistMap`. The deck translation, the homeomorphism that is induced on the annulus, and the invariant horizontal lines are
in `TauCeti/Topology/Instances/AddCircle/Annulus.lean`. The twist lifts of a closed strip, their inverses, and the conjugation by a reversal
of the height are in `TwistLift.lean`. The definitions for the open strip are in `OpenStrip/Basic.lean`, the composition with deck
translations in `OpenStrip/Deck.lean`, the restriction of a twist lift of the closed strip in `OpenStrip/OfClosed.lean`, and the change of
the height in `FiberConj.lean`. Exact maps are in `Exact/Basic.lean`, the invariance of the area in `Exact/Area.lean`, and the invariant
measure in `Exact/Measure.lean`. The folder `TauCeti/Geometry/Symplectic/Annulus` has the twist coordinates in the file
`GeneratingFunction.lean` and the definition of the generating function in `TwistBand.lean`. The theorems on the generating function of a
monotone twist map are in the file `GeneratingFunction.lean` of the first folder. Shears and the standard map are treated in the folder
`TauCeti/Examples/Dynamics/TwistMap`. A homeomorphism of an open strip is described there as a homeomorphism between open subsets of the
plane, Mathlib's `OpenPartialHomeomorph`, whose source and target are the strip.

Not formalised are {prf:ref}`lem-image-of-a-vertical-line`, {prf:ref}`prop-inverse-of-a-twist-lift-of-an-open-strip` and
{prf:ref}`prop-decreasing-changes-of-the-height`, and {prf:ref}`cor-invariant-measure-on-the-annulus`. Some statements are formalised in
part. The file `GeneratingFunction.lean` of the folder `TauCeti/Geometry/Symplectic/Annulus` proves that a map of the plane of class $C^2$
that commutes with the deck translation is exact for $y\,dx$ if its derivative has the determinant $1$ and it maps the line $y=0$ into
itself. This is a case of {prf:ref}`prop-area-preserving-maps-with-zero-flux`. {prf:ref}`cor-orbits-and-the-generating-function` is covered
for periodic sequences and the form $y\,dx$, by a theorem on closed chains of maps of a strip in
`TauCeti/Geometry/Symplectic/Annulus/CyclicAction.lean`. The examples treat the standard map for every $\varepsilon$, but its generating
function only for $\varepsilon=0$, and shears only for single functions $h$. The formal proof of {prf:ref}`thm-inverse-of-a-twist-lift` is
different from the one given here: it uses the intermediate value theorem on a horizontal line.
