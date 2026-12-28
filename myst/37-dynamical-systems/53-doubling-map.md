(sec-doubling-map)=
# The doubling map

The doubling map sends every point of the circle to the point at twice its angle. If the angle is measured in full turns and written as a
binary number, then the doubling map deletes the first digit after the point. For example, one third of the full turn has the binary
expansion $0.010101\dots$, its double, two thirds, has the expansion $0.101010\dots$, and the double of two thirds is one third again. So,
apart from the ambiguity of some binary expansions, the doubling map is the shift of the sequences of zeros and ones. Questions about its
orbits become questions about the words that occur in a sequence, and the orbit of a random point is described by the tosses of a fair coin.

This page contains, as its main results, the theorem that binary expansion is a continuous map from the space of the sequences of zeros and
ones onto the circle that carries the shift to the doubling map ({prf:ref}`thm-binary-expansion-semiconjugacy`); the description of the
points with two binary expansions ({prf:ref}`thm-points-with-two-binary-expansions`); the periodic points of the doubling map
({prf:ref}`thm-periodic-points-of-the-doubling-map`); the criterion that a forward orbit is dense if and only if every word occurs in the
binary expansion of its first point ({prf:ref}`thm-dense-orbits-of-the-doubling-map`); and the theorem that a point whose binary digits are
the tosses of a fair coin is distributed by the Haar measure of the circle ({prf:ref}`thm-binary-expansion-and-haar-measure`).

It also contains the definition of the doubling map ({prf:ref}`def-doubling-map`); the facts that it doubles small distances and that every
nonempty open set is mapped onto the circle by one of its iterates ({prf:ref}`prop-properties-of-the-doubling-map`); the definition of
binary expansions on the circle, and the arcs that belong to finite words ({prf:ref}`def-binary-expansion-on-the-circle` and
{prf:ref}`prop-cylinders-and-dyadic-arcs`); the description of the binary digits by the orbit of a point
({prf:ref}`prop-binary-digits-as-itineraries`); the points with a finite forward orbit ({prf:ref}`prop-finite-orbits-of-the-doubling-map`);
the isomorphism of the doubling map with the shift for the measure of a fair coin ({prf:ref}`cor-doubling-map-and-bernoulli-shift`); a
family of further invariant measures, which come from biased coins ({prf:ref}`prop-invariant-measures-of-the-doubling-map`); and examples
({prf:ref}`ex-doubling-map`).

**Conventions.** The notation for the circle $\mathbb{T}=\mathbb{R}/\mathbb{Z}$, the projection $\pi\colon\mathbb{R}\to\mathbb{T}$, and the
metric $d$ is that of [](#sec-circle-group) and [](#sec-circle-rotations). The Haar measure on $\mathbb{T}$ with $\lambda(\mathbb{T})=1$ is
denoted by $\lambda$. It is the image of Lebesgue measure on $[0,1)$ under $\pi$. The space $\{0,1\}^{\mathbb{N}}$ of the sequences
$x=(x_n)_{n\in\mathbb{N}}$ of zeros and ones has the product topology of the discrete spaces $\{0,1\}$. It is compact and metrizable. The
shift $\sigma$ with $(\sigma x)_n=x_{n+1}$, words, their cylinders, and their occurrences in a sequence are as on [](#sec-subshifts). On
this page all words have the letters $0$ and $1$. For a word $w=a_0a_1\cdots a_{n-1}$ of length $n$ let $[w]$ be the set of all $x$ with
$x_0x_1\cdots x_{n-1}=w$, let

$$
k_w=\sum_{i=0}^{n-1}a_i\,2^{n-1-i}
$$

be the number with the binary digits $a_0,\dots,a_{n-1}$, and, for $n\geq1$, let $w^\infty$ be the periodic sequence $www\cdots$. The words
of length $n$ correspond to the numbers $k_w=0,1,\dots,2^n-1$. The sequence that begins with $w$ and goes on with $x$ is written $wx$. A
sequence is eventually constant if it has the form $w0^\infty$ or $w1^\infty$. We have $\mathbb{N}=\{0,1,2,\dots\}$, and $f^n$ is the $n$th
iterate of a map $f$.

(sec-dm-definition)=
## The doubling map

:::{prf:definition} Doubling map and dyadic points
:label: def-doubling-map

The *doubling map* is the map $D\colon\mathbb{T}\to\mathbb{T}$ with $D(u)=2u$. A point $u\in\mathbb{T}$ is *dyadic* if $D^n(u)=0$ for some
$n\in\mathbb{N}$, that is, if $u=\pi(\frac k{2^n})$ with integers $k$ and $n\geq0$.
:::

The bijection $[0,1)\to\mathbb{T}$, $t\mapsto\pi(t)$, carries $D$ to the map $t\mapsto2t-\lfloor2t\rfloor$ of the interval $[0,1)$, which is
also called the doubling map. On the unit circle in the complex plane the doubling map is $z\mapsto z^2$
({prf:ref}`thm-circle-isomorphism`).

The doubling map is far from injective, and it stretches the circle: as long as two different points are close to each other, every step
doubles their distance.

:::{prf:proposition} Preimages, expansion, and images of open sets
:label: prop-properties-of-the-doubling-map

1. For $n\in\mathbb{N}$ we have $D^n(u)=2^nu$ for all $u\in\mathbb{T}$. The map $D^n$ is continuous, and every point of $\mathbb{T}$ has
   exactly $2^n$ preimages under $D^n$.
1. If $d(u,v)\leq\frac14$, then $d(D(u),D(v))=2\,d(u,v)$. If $u\neq v$, then there is $n\in\mathbb{N}$ with $d(D^n(u),D^n(v))>\frac14$.
1. For every nonempty open set $W\subseteq\mathbb{T}$ there is $n\geq1$ with $D^n(W)=\mathbb{T}$.
:::

:::{prf:proof}
(1) The formula is clear, and multiplication by an integer is continuous. The point $\pi(2^{-n}x)$ is a preimage of $\pi(x)$ under $D^n$.
The other preimages arise from one of them by adding the elements $w$ with $2^nw=0$, and there are $2^n$ of these by
{prf:ref}`prop-circle-torsion`(2).

(2) Let $d(u,v)\leq\frac14$, and choose representatives $x$ and $y$ of $u$ and $v$ with $|x-y|=d(u,v)$. Then $|2x-2y|\leq\frac12$, and
$d(2u,2v)=|2x-2y|$ by {prf:ref}`prop-circle-metric`(2). If $d(D^n(u),D^n(v))\leq\frac14$ for all $n\in\mathbb{N}$, then
$2^nd(u,v)=d(D^n(u),D^n(v))\leq\frac14$ for all $n$, and so $u=v$.

(3) The set $\pi^{-1}(W)$ is open and not empty. So it contains an interval $[a,a+2^{-n}]$ for some $n\geq1$, and
$D^n(W)\supseteq\pi([2^na,2^na+1])=\mathbb{T}$.
:::

By {prf:ref}`prop-properties-of-the-doubling-map`(2) the doubling map is positively expansive with the constant $\frac14$
({prf:ref}`def-expansive-action`). By item (3) it is topologically exact ({prf:ref}`def-topologically-exact-map`), and so it is
topologically mixing ({prf:ref}`prop-topologically-exact-maps`). For every integer $q$ with $|q|\geq2$ the map $u\mapsto qu$ is
topologically exact as well ({prf:ref}`ex-topologically-mixing-maps`(1)). In particular the action of the monoid $\mathbb{N}$ by the powers
of $D$ is topologically transitive ({prf:ref}`def-minimal-action`). It is not minimal, because $\{0\}$ is invariant.

(sec-dm-expansions)=
## Binary expansions

A sequence of zeros and ones is the binary expansion of a number between $0$ and $1$, and this number is the angle of a point of the circle
in full turns. In this way every sequence describes a point.

:::{prf:definition} Binary expansion on the circle
:label: def-binary-expansion-on-the-circle

For $x\in\{0,1\}^{\mathbb{N}}$ let

$$
s(x)=\sum_{n\in\mathbb{N}}x_n\,2^{-n-1}\in[0,1]\qquad\text{and}\qquad\gamma(x)=\pi(s(x))\in\mathbb{T}.
$$

The sequence $x$ is a *binary expansion* of the point $\gamma(x)$, and the terms $x_0,x_1,\dots$ are its *digits*.
:::

:::{prf:theorem} The doubling map and the shift
:label: thm-binary-expansion-semiconjugacy

The map $\gamma\colon\{0,1\}^{\mathbb{N}}\to\mathbb{T}$ is continuous and surjective, and $\gamma\circ\sigma=D\circ\gamma$. So
$D^n(\gamma(x))=\gamma(\sigma^nx)$ for all $x\in\{0,1\}^{\mathbb{N}}$ and $n\in\mathbb{N}$.
:::

:::{prf:proof}
The map $s\colon\{0,1\}^{\mathbb{N}}\to[0,1]$ is continuous and surjective by {prf:ref}`lem-binary-expansions`, and $\pi$ maps $[0,1]$
continuously onto $\mathbb{T}$. We have

$$
2s(x)=x_0+\sum_{n\in\mathbb{N}}x_{n+1}\,2^{-n-1}=x_0+s(\sigma x) ,
$$

and $x_0$ is an integer. So $D(\gamma(x))=\gamma(\sigma x)$. The last claim follows by induction.
:::

A finite word prescribes the first digits of an expansion. The points that have an expansion with these first digits form an arc.

:::{prf:proposition} Cylinders and dyadic arcs
:label: prop-cylinders-and-dyadic-arcs

Let $w$ be a word of length $n$.

1. We have $s(wx)=2^{-n}(k_w+s(x))$ for every $x\in\{0,1\}^{\mathbb{N}}$, and
   $\gamma([w])=\pi\bigl(\bigl[\frac{k_w}{2^n},\frac{k_w+1}{2^n}\bigr]\bigr)$.
1. If $x\in\{0,1\}^{\mathbb{N}}$ and $\gamma(x)\in\pi\bigl(\bigl(\frac{k_w}{2^n},\frac{k_w+1}{2^n}\bigr)\bigr)$, then $x\in[w]$.
:::

:::{prf:proof}
(1) The formula follows from the definition of $s$ and $k_w$. If $x$ runs through $\{0,1\}^{\mathbb{N}}$, then $wx$ runs through $[w]$, and
$s(x)$ runs through $[0,1]$ by {prf:ref}`lem-binary-expansions`.

(2) Let $\gamma(x)=\pi(t)$ with $\frac{k_w}{2^n}<t<\frac{k_w+1}{2^n}$. The numbers $s(x)$ and $t$ lie in $[0,1]$, and they differ by an
integer. Since $0<t<1$, they are equal. Let $w'$ be the word $x_0\cdots x_{n-1}$. By (1) the number $s(x)$ lies between $\frac{k_{w'}}{2^n}$
and $\frac{k_{w'}+1}{2^n}$. So $k_{w'}=k_w$, and $w'=w$.
:::

The map $\gamma$ is not injective. For example, $0111\cdots$ and $1000\cdots$ are both binary expansions of the point $\pi(\frac12)$. Up to
common first digits, and apart from the expansions $000\cdots$ and $111\cdots$ of the point $0$, there are no other coincidences.

:::{prf:theorem} Points with two binary expansions
:label: thm-points-with-two-binary-expansions

1. Let $x$ and $y$ be different elements of $\{0,1\}^{\mathbb{N}}$ with $\gamma(x)=\gamma(y)$. Then $x$ and $y$ are the sequences $0^\infty$
   and $1^\infty$, or there is a word $w$ such that $x$ and $y$ are the sequences $w10^\infty$ and $w01^\infty$, in one or the other order.
1. Every dyadic point of $\mathbb{T}$ has exactly two binary expansions, and every other point has exactly one.
1. Let $X$ be the set of the elements of $\{0,1\}^{\mathbb{N}}$ that are not eventually constant, and let $Y$ be the set of the points of
   $\mathbb{T}$ that are not dyadic. The complements of $X$ and $Y$ are countable. We have $\sigma^{-1}(X)=X$, $D^{-1}(Y)=Y$, and
   $\gamma^{-1}(Y)=X$, and $\gamma$ restricts to a homeomorphism of $X$ onto $Y$.
:::

:::{prf:proof}
(1) The numbers $s(x)$ and $s(y)$ lie in $[0,1]$, and their difference is an integer. We have $s(x)=0$ only for $x=0^\infty$, and $s(x)=1$
only for $x=1^\infty$. So if $s(x)\neq s(y)$, then $x$ and $y$ are these two sequences. Let $s(x)=s(y)$. We may assume that $x=w1x'$ and
$y=w0y'$ with a word $w$ and $x',y'\in\{0,1\}^{\mathbb{N}}$. By {prf:ref}`prop-cylinders-and-dyadic-arcs`(1) the equation $s(x)=s(y)$ gives
$s(1x')=s(0y')$, that is, $1+s(x')=s(y')$. So $s(x')=0$ and $s(y')=1$, and hence $x'=0^\infty$ and $y'=1^\infty$.

(2) By {prf:ref}`thm-binary-expansion-semiconjugacy` every point has a binary expansion. If $w$ is a word of length $n$, then
$s(w10^\infty)=2^{-n}(k_w+\frac12)$ by {prf:ref}`prop-cylinders-and-dyadic-arcs`(1). So by (1) every point with two binary expansions is
dyadic. The point $0$ has the expansions $0^\infty$ and $1^\infty$, and by (1) no third one, because $w10^\infty$ and $w01^\infty$ are
different from $0^\infty$. Let $u\neq0$ be dyadic. Then $u=\pi(\frac k{2^n})$ with $n\geq1$ and an odd number $k$ between $0$ and $2^n$. Let
$k=2j+1$, and let $w$ be the word of length $n-1$ with $k_w=j$. Then $s(w10^\infty)=s(w01^\infty)=2^{-(n-1)}(j+\frac12)=\frac k{2^n}$. So
$u$ has the two expansions $w10^\infty$ and $w01^\infty$. An expansion $y$ of $u$ different from $w10^\infty$ is $w01^\infty$ by (1),
because the word $w$ is determined by the sequence $w10^\infty$ as the part before the last digit $1$.

(3) There are only countably many words, and so there are only countably many eventually constant sequences and dyadic points. A sequence
$x$ is eventually constant if and only if $\sigma x$ is, and $u$ is dyadic if and only if $2u$ is. By
{prf:ref}`prop-cylinders-and-dyadic-arcs`(1) the points $\gamma(w0^\infty)$ and $\gamma(w1^\infty)$ are dyadic, and by the proof of (2) all
expansions of a dyadic point are eventually constant. So $\gamma^{-1}(Y)=X$. By (2) the map $\gamma$ restricts to a bijection of $X$ onto
$Y$, which is continuous. The space $\{0,1\}^{\mathbb{N}}$ is compact ({prf:ref}`thm-tychonoff`), and so $\gamma$ is a closed map
({prf:ref}`thm-compact-to-hausdorff`(1)). If $C\subseteq\{0,1\}^{\mathbb{N}}$ is closed, then $\gamma(C\cap X)=\gamma(C)\cap Y$ is closed in
$Y$. So the inverse of the bijection is continuous.
:::

The digits of a point $u$ can be read off from its orbit. They tell on which half of the circle the points $u,D(u),D^2(u),\dots$ lie.

:::{prf:proposition} Binary digits and the orbit
:label: prop-binary-digits-as-itineraries

For $u\in\mathbb{T}$ let $\iota(u)\in\{0,1\}^{\mathbb{N}}$ be the sequence with $\iota(u)_n=0$ if $D^n(u)\in\pi([0,\frac12))$ and
$\iota(u)_n=1$ if $D^n(u)\in\pi([\frac12,1))$.

1. If $u=\pi(t)$ with $0\leq t<1$, then $\iota(u)_n=\lfloor2^{n+1}t\rfloor-2\lfloor2^nt\rfloor$ for all $n\in\mathbb{N}$.
1. We have $\gamma(\iota(u))=u$ for all $u\in\mathbb{T}$, and $\iota\circ D=\sigma\circ\iota$.
1. The sequence $\iota(u)$ is the only binary expansion of $u$ that is not of the form $w1^\infty$ with a word $w$.
1. The map $\iota\colon\mathbb{T}\to\{0,1\}^{\mathbb{N}}$ is continuous at $u$ if and only if $u$ is not dyadic.
:::

:::{prf:proof}
(1) The number $r=2^nt-\lfloor2^nt\rfloor$ is the representative of $D^n(u)$ in $[0,1)$. So $\iota(u)_n=\lfloor2r\rfloor$, and
$\lfloor2^{n+1}t\rfloor=2\lfloor2^nt\rfloor+\lfloor2r\rfloor$.

(2) Let $u=\pi(t)$ with $0\leq t<1$. By (1) we have

$$
\sum_{n=0}^{N-1}\iota(u)_n\,2^{-n-1}
=\sum_{n=0}^{N-1}\bigl(2^{-n-1}\lfloor2^{n+1}t\rfloor-2^{-n}\lfloor2^nt\rfloor\bigr)=2^{-N}\lfloor2^Nt\rfloor .
$$

This converges to $t$ for $N\to\infty$, and so $s(\iota(u))=t$. The second formula holds because $D^n(D(u))=D^{n+1}(u)$.

(3) Suppose that $\iota(u)=w1^\infty$ with a word $w$ of length $n$, and let $v=D^n(u)$. By (2) we have
$\iota(v)=\sigma^n(\iota(u))=1^\infty$ and $v=\gamma(1^\infty)=0$. But $\iota(0)=0^\infty$, a contradiction. So $\iota(u)$ is not of this
form. If $u$ has another binary expansion, then it is of this form by {prf:ref}`thm-points-with-two-binary-expansions`(1).

(4) If $u$ is not dyadic, then every point $D^n(u)$ is different from $0$ and from $\pi(\frac12)$. So $D^n(u)$ lies in one of the open sets
$\pi((0,\frac12))$ and $\pi((\frac12,1))$, and $v\mapsto\iota(v)_n$ is constant on a neighbourhood of $u$. Hence $\iota$ is continuous at
$u$ by {prf:ref}`prop-product-continuity`. Let $u$ be dyadic, and let $D^n(u)=0$. For $0<\varepsilon<2^{-n-1}$ and $v=u-\pi(\varepsilon)$ we
have $D^n(v)=\pi(1-2^n\varepsilon)\in\pi([\frac12,1))$. So $\iota(v)_n=1$, but $\iota(u)_n=0$. Hence $\iota$ is not continuous at $u$.
:::

By {prf:ref}`prop-binary-digits-as-itineraries`(1) the terms of $\iota(\pi(t))$ are the binary digits of $t$ in {prf:ref}`ex-binary-digits`,
which begins the numbering with $1$.

(sec-dm-orbits)=
## Orbits

The orbits of a rotation of the circle are all alike. The doubling map has finite orbits of every length, dense orbits, and orbits that are
neither finite nor dense. All these orbits are described by their sequences of digits.

:::{prf:theorem} Periodic points of the doubling map
:label: thm-periodic-points-of-the-doubling-map

1. For $n\geq1$ the map $D$ has exactly $2^n-1$ periodic points of period $n$. They are the points $\pi(\frac k{2^n-1})$ with
   $0\leq k<2^n-1$. If $w$ is a word of length $n$, then $\gamma(w^\infty)=\pi(\frac{k_w}{2^n-1})$.
1. A point $u\in\mathbb{T}$ is a periodic point of $D$ of some period $n\geq1$ if and only if it has a finite and odd order $m$ in
   $\mathbb{T}$. In this case its minimal period is the least $n\geq1$ for which $m$ divides $2^n-1$. The periodic points are dense in
   $\mathbb{T}$.
:::

:::{prf:proof}
(1) We have $2^nu=u$ if and only if $(2^n-1)u=0$. So the first two claims are {prf:ref}`prop-circle-torsion`(2). By
{prf:ref}`prop-cylinders-and-dyadic-arcs`(1) we have $s(w^\infty)=2^{-n}(k_w+s(w^\infty))$, and so $s(w^\infty)=\frac{k_w}{2^n-1}$.

(2) If $(2^n-1)u=0$ with $n\geq1$, then the order of $u$ divides the odd number $2^n-1$. Conversely let $u$ have the odd order $m$. Then $2$
is invertible modulo $m$, and so $m$ divides $2^n-1$ for some $n\geq1$. We have $D^n(u)=u$ if and only if $m$ divides $2^n-1$. The elements
of odd order form an infinite subgroup of $\mathbb{T}$, which is dense by {prf:ref}`thm-circle-dense-subgroups`(1).
:::

In {prf:ref}`thm-periodic-points-of-the-doubling-map`(1) both words $00\cdots0$ and $11\cdots1$ of length $n$ give the fixed point $0$,
since $k_w=2^n-1$ for the second one. This is the only coincidence. So $D$ has one periodic point of period $n$ less than the shift, which
has $2^n$ of them ({prf:ref}`thm-periodic-sequences`). A point has the period $n$ if and only if its minimal period divides $n$
({prf:ref}`thm-minimal-period`(1)). So $2^n-1$ is the sum of the numbers of the points with the minimal period $m$ for the divisors $m$ of
$n$. For $m=1,2,3,4,5,6$ there are $1$, $2$, $6$, $12$, $30$, and $54$ such points. The growth rate $\log2$ of the number $2^n-1$ is the
topological entropy of the doubling map ({prf:ref}`thm-entropy-of-the-doubling-map`).

The points of even order are not periodic. But an even order is halved in every step of the orbit, until it is odd. So the orbit reaches a
periodic point.

:::{prf:proposition} Finite orbits of the doubling map
:label: prop-finite-orbits-of-the-doubling-map

Let $u\in\mathbb{T}$. The forward orbit $\{D^n(u):n\in\mathbb{N}\}$ is finite if and only if $u$ has finite order in $\mathbb{T}$.
:::

:::{prf:proof}
By {prf:ref}`prop-finite-forward-orbits`(2) the forward orbit is finite if and only if $D^n(u)=2^nu$ is a periodic point for some
$n\in\mathbb{N}$. By {prf:ref}`thm-periodic-points-of-the-doubling-map`(2) this means that $2^nu$ has a finite and odd order. Then $u$ has
finite order as well. Conversely, if $u$ has the order $2^nm$ with an odd number $m$, then $2^nu$ has the order $m$.
:::

By {prf:ref}`prop-circle-torsion`(1) the points of finite order are the points $\pi(t)$ with a rational number $t$. The proposition holds
for the maps $x\mapsto x^d$ with $d\geq2$ of every group ({prf:ref}`thm-preperiodic-points-of-power-maps`).

:::{prf:theorem} Dense orbits of the doubling map
:label: thm-dense-orbits-of-the-doubling-map

1. Let $x\in\{0,1\}^{\mathbb{N}}$. The forward orbit $\{D^n(\gamma(x)):n\in\mathbb{N}\}$ is dense in $\mathbb{T}$ if and only if every word
   occurs in $x$.
1. The points $u\in\mathbb{T}$ with a dense forward orbit form a dense set, which is the intersection of a sequence of open sets. Its
   complement is a null set of $\lambda$.
:::

:::{prf:proof}
For a word $w$ of length $n$ let $A_w=\pi\bigl(\bigl(\frac{k_w}{2^n},\frac{k_w+1}{2^n}\bigr)\bigr)$. This is a nonempty open set. Every
nonempty open subset of $\mathbb{T}$ contains the set $\gamma([w])=\pi\bigl(\bigl[\frac{k_w}{2^n},\frac{k_w+1}{2^n}\bigr]\bigr)$ for some
word $w$, because it contains the image of an interval in $[0,1]$ of positive length.

(1) Let every word occur in $x$, and let $W$ be a nonempty open set. Choose a word $w$ with $\gamma([w])\subseteq W$, and $m\in\mathbb{N}$
with $\sigma^mx\in[w]$. Then $D^m(\gamma(x))=\gamma(\sigma^mx)\in W$. Conversely let the forward orbit be dense, and let $w$ be a word. Then
there is $m\in\mathbb{N}$ with $\gamma(\sigma^mx)=D^m(\gamma(x))\in A_w$, and so $\sigma^mx\in[w]$ by
{prf:ref}`prop-cylinders-and-dyadic-arcs`(2). This means that $w$ occurs in $x$.

(2) A forward orbit is dense if and only if it meets every set $A_w$. So the points with a dense forward orbit form the intersection of the
countably many sets $\bigcup_{n\in\mathbb{N}}D^{-n}(A_w)$, which are open. By {prf:ref}`ex-binary-digits` almost every $t\in[0,1)$ for
Lebesgue measure has the property that every word occurs in the sequence of its binary digits. This sequence is $\iota(\pi(t))$ by
{prf:ref}`prop-binary-digits-as-itineraries`(1), and it is a binary expansion of $\pi(t)$. So the forward orbit of $\pi(t)$ is dense for
almost every $t$ by (1). Since $\lambda$ is the image of Lebesgue measure on $[0,1)$ ({prf:ref}`ex-measure-preserving-maps`), the complement
of the set of these points is a null set. It contains no nonempty open set, because every nonempty open set contains a set $A_w$, and
$\lambda(A_w)=2^{-n}$ for a word $w$ of length $n$. So the points with a dense forward orbit form a dense set.
:::

For almost every point more is true. By Borel's theorem ({prf:ref}`thm-borel-normal-numbers`), for almost every point the relative frequency
with which its orbit visits $\gamma([w])$ is $2^{-n}$ for every word $w$ of length $n$. On the other hand, there are uncountably many points
whose forward orbits are neither finite nor dense ({prf:ref}`ex-doubling-map`(3)). This cannot occur for a rotation of the circle, for which
every forward orbit is finite or dense ({prf:ref}`thm-dense-or-finite-orbits`).

(sec-dm-measures)=
## Invariant measures

For $p\in[0,1]$ let $\beta_p$ be the product measure on $\{0,1\}^{\mathbb{N}}$ of {prf:ref}`ex-infinite-coin-tossing`. Its coordinates are
independent, and each of them is $1$ with the probability $p$. So $\beta_p$ describes the tosses of a coin, which is fair for $p=\frac12$
and biased for all other $p$. The measure $\beta_p$ is defined on the Borel sets of $\{0,1\}^{\mathbb{N}}$
({prf:ref}`prop-borel-sets-of-products`(2)), and so continuous maps on this space are measurable.

:::{prf:theorem} Fair digits give the Haar measure
:label: thm-binary-expansion-and-haar-measure

The image of $\beta_{1/2}$ under $\gamma\colon\{0,1\}^{\mathbb{N}}\to\mathbb{T}$ is $\lambda$. So $\gamma$ is a measure-preserving map from
$(\{0,1\}^{\mathbb{N}},\beta_{1/2})$ to $(\mathbb{T},\lambda)$.
:::

:::{prf:proof}
The image of $\beta_{1/2}$ under $s$ is Lebesgue measure on $[0,1]$ by {prf:ref}`ex-infinite-coin-tossing`(2). Its image under $\pi$ is
$\lambda$ by {prf:ref}`prop-integrals-of-periodic-functions`(3), because the point $0$ is a null set. Since $\gamma=\pi\circ s$, the claim
follows from {prf:ref}`prop-image-measures`(1).
:::

By {prf:ref}`thm-points-with-two-binary-expansions` the map $\gamma$ is a bijection after two countable sets are removed. For the measures
$\beta_{1/2}$ and $\lambda$ these sets are negligible.

:::{prf:corollary} The doubling map and the shift for a fair coin
:label: cor-doubling-map-and-bernoulli-shift

The shift $\sigma$ preserves $\beta_{1/2}$, the doubling map $D$ preserves $\lambda$, and $\gamma$ is a measure-preserving map with
$\gamma\circ\sigma=D\circ\gamma$. There are Borel sets $X\subseteq\{0,1\}^{\mathbb{N}}$ and $Y\subseteq\mathbb{T}$ with $\beta_{1/2}(X)=1$,
$\lambda(Y)=1$, $\sigma^{-1}(X)=X$, and $D^{-1}(Y)=Y$ such that $\gamma$ restricts to a homeomorphism of $X$ onto $Y$.
:::

:::{prf:proof}
The image of $\beta_{1/2}$ under $\sigma$ is $\beta_{1/2}$ by {prf:ref}`prop-rules-for-infinite-products`(2), and $D$ preserves $\lambda$ by
{prf:ref}`ex-measure-preserving-maps`(2). The properties of $\gamma$ are {prf:ref}`thm-binary-expansion-and-haar-measure` and
{prf:ref}`thm-binary-expansion-semiconjugacy`. Let $X$ and $Y$ be the sets of {prf:ref}`thm-points-with-two-binary-expansions`(3). Their
complements are countable. Every point is a null set for $\beta_{1/2}$ and for $\lambda$, by {prf:ref}`ex-infinite-coin-tossing`(1) and
{prf:ref}`thm-lebesgue-measure`(1). So $X$ and $Y$ are Borel sets of measure $1$.
:::

So the doubling map with the Haar measure and the shift with the measure $\beta_{1/2}$ are the same up to null sets. The entropy of both is
$\log2$ ({prf:ref}`ex-generating-partitions`(1) and {prf:ref}`thm-entropy-of-bernoulli-shifts`). In particular the doubling map is mixing of
every order for $\lambda$ ({prf:ref}`cor-bernoulli-shifts-are-mixing-of-every-order` and {prf:ref}`thm-factors-and-higher-order-mixing`(1)).
The Haar measure is not the only invariant probability measure of the doubling map that is strictly positive and has no point masses. Biased
coins give others.

:::{prf:proposition} Invariant measures from biased coins
:label: prop-invariant-measures-of-the-doubling-map

For $p\in[0,1]$ let $\mu_p$ be the image of $\beta_p$ under $\gamma$.

1. The measure $\mu_p$ is a probability measure on $\mathbb{T}$ that is invariant under $D$. We have $\mu_{1/2}=\lambda$, and $\mu_0=\mu_1$
   is the point mass $\delta_0$ at $0$.
1. If $0<p<1$, then $\mu_p$ is strictly positive, and $\mu_p(\{u\})=0$ for every $u\in\mathbb{T}$.
1. If $0<p<q<1$, then $\mu_p$ and $\mu_q$ are mutually singular.
:::

:::{prf:proof}
(1) The shift preserves $\beta_p$ by {prf:ref}`prop-rules-for-infinite-products`(2). So $D$ preserves $\mu_p$ by
{prf:ref}`thm-binary-expansion-semiconjugacy` and {prf:ref}`prop-images-of-invariant-measures`. We have $\mu_{1/2}=\lambda$ by
{prf:ref}`thm-binary-expansion-and-haar-measure`. The measures $\beta_0$ and $\beta_1$ are the point masses at $0^\infty$ and at $1^\infty$,
and $\gamma(0^\infty)=\gamma(1^\infty)=0$. So their images are $\delta_0$ ({prf:ref}`prop-image-measures`(2)).

(2) A point has at most two preimages under $\gamma$ ({prf:ref}`thm-points-with-two-binary-expansions`(2)), and points are null sets of
$\beta_p$ by {prf:ref}`ex-infinite-coin-tossing`(1). A nonempty open set $W\subseteq\mathbb{T}$ contains $\gamma([w])$ for some word $w$, by
{prf:ref}`prop-cylinders-and-dyadic-arcs`(1). If $w$ has $i$ letters $1$ and $j$ letters $0$, then $\mu_p(W)\geq\beta_p([w])=p^i(1-p)^j>0$.

(3) Let $B_p$ be the set of all $x\in\{0,1\}^{\mathbb{N}}$ with $\frac1n\sum_{k<n}x_k\to p$. This is a Borel set. For the measure $\beta_p$
the events $\{x_k=1\}$ are independent and have the probability $p$ ({prf:ref}`thm-independent-variables-and-products`). So $\beta_p(B_p)=1$
by {prf:ref}`cor-relative-frequencies`. Let $X$ and $Y$ be as in {prf:ref}`thm-points-with-two-binary-expansions`(3). Then $\beta_p(X)=1$,
because points are null sets. The set $C=\gamma(B_p\cap X)$ is a Borel set, because $\gamma$ restricts to a homeomorphism of the Borel set
$X$ onto the Borel set $Y$, and $\gamma^{-1}(C)=B_p\cap X$. So $\mu_p(C)=\beta_p(B_p\cap X)=1$. Since $B_p$ and $B_q$ are disjoint and
$\beta_q(B_q)=1$, we have $\mu_q(C)=\beta_q(B_p\cap X)=0$.
:::

(sec-dm-examples)=
## Examples

:::{prf:example} Orbits of the doubling map
:label: ex-doubling-map

We write $\bar t$ for the point $\pi(t)$.

1. The word $w=01$ has $k_w=1$. So $\gamma(w^\infty)=\overline{1/3}$, a periodic point with the minimal period $2$. The words $001$ and
   $0011$ give the orbits

   $$
   \overline{1/7}\mapsto\overline{2/7}\mapsto\overline{4/7}\mapsto\overline{1/7}\qquad\text{and}\qquad
   \overline{1/5}\mapsto\overline{2/5}\mapsto\overline{4/5}\mapsto\overline{3/5}\mapsto\overline{1/5}.
   $$

   The point $\overline{1/6}=\gamma(0(01)^\infty)$ has the even order $6$. It is not periodic, but its image $\overline{1/3}$ is.
1. Let $x$ be the sequence that arises if all words of positive length are written one after the other, first those of length $1$, then
   those of length $2$, and so on, in each length in the order of the numbers $k_w$:

   $$
   x=0\;1\;00\;01\;10\;11\;000\;001\;010\;011\;100\cdots .
   $$

   Every word occurs in $x$. So the forward orbit of $\gamma(x)$ is dense in $\mathbb{T}$.
1. Let $S$ be the set of the sequences in $\{0,1\}^{\mathbb{N}}$ in which the word $11$ does not occur. The set $\gamma(S)$ is closed and
   uncountable, and $D(\gamma(S))\subseteq\gamma(S)$. It is contained in the arc $\pi([0,\frac23])$. So no point of $\gamma(S)$ has a dense
   forward orbit, and all points of $\gamma(S)$ apart from countably many have an infinite forward orbit. An irrational rotation has no
   closed set with these properties by {prf:ref}`thm-closed-invariant-sets-of-irrational-rotations`.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-periodic-points-of-the-doubling-map`(1) the words give the points $\overline{1/3}$, $\overline{1/7}$, and
$\overline{3/15}=\overline{1/5}$. By {prf:ref}`prop-cylinders-and-dyadic-arcs`(1) we have $s(0(01)^\infty)=\frac12\cdot\frac13=\frac16$. The
order of $\overline{1/6}$ is $6$ by {prf:ref}`prop-circle-torsion`(1), and so {prf:ref}`thm-periodic-points-of-the-doubling-map`(2) applies.

(2) This is {prf:ref}`thm-dense-orbits-of-the-doubling-map`(1).

(3) The set $S$ is closed, and $\sigma(S)\subseteq S$ ({prf:ref}`prop-forbidden-patterns-define-subshifts`). So $\gamma(S)$ is closed by
{prf:ref}`thm-compact-to-hausdorff`, and $D(\gamma(S))=\gamma(\sigma(S))\subseteq\gamma(S)$. Every sequence $x$ with $x_{2i}=0$ for all
$i\in\mathbb{N}$ lies in $S$. So $S$ is uncountable, and $\gamma(S)$ is uncountable because no point has more than two binary expansions
({prf:ref}`thm-points-with-two-binary-expansions`(2)). If $x\in S$, then $2x_{2i}+x_{2i+1}\leq2$ for all $i$, and

$$
s(x)=\sum_{i\in\mathbb{N}}(2x_{2i}+x_{2i+1})\,4^{-i-1}\leq\sum_{i\in\mathbb{N}}2\cdot4^{-i-1}=\frac23 .
$$

So $\gamma(S)$ does not meet the open set $\pi((\frac23,1))$. A forward orbit that begins in $\gamma(S)$ stays in $\gamma(S)$. By
{prf:ref}`prop-finite-orbits-of-the-doubling-map` only countably many points of $\mathbb{T}$ have a finite forward orbit, because
$\mathbb{T}$ has only countably many elements of finite order ({prf:ref}`prop-circle-torsion`(2)).
:::

The results of this page have counterparts for the maps $u\mapsto bu$ with an integer $b\geq2$ and for the expansions in the base $b$, and
the proofs are the same. The sequences then have the letters $0,\dots,b-1$, the points with two expansions are the classes of the fractions
$\frac k{b^n}$, and there are $b^n-1$ periodic points of period $n$ for every $n\geq1$.

% history

In 1909 Borel studied the expansions $\sum_{n\geq1}b_nq^{-n}$ of the numbers between $0$ and $1$ in a base $q$ under two hypotheses: the
digits are independent, and each of them takes each of its $q$ values with the probability $\frac1q$. The paper states, without a proof,
that these hypotheses are together equivalent to a single one: for every interval, the probability that the number lies in it is equal to
its length (no. 8, p. 258 of {cite}`Borel1909`). For $q=2$ this is {prf:ref}`thm-binary-expansion-and-haar-measure`. The same paper
introduces the normal numbers, for which all words of the same length have the same relative frequency in the expansion, and states that a
number is normal with the probability $1$ (nos. 10–13, pp. 259–261 of {cite}`Borel1909`).

In two lectures that were published in 1944 Riesz reads Borel's theorem on the decimal digits as a statement on the map that deletes the
first digit after the point. This map is not injective, because every point has ten preimages, and it was the reason for Riesz to state the
ergodic theorem without the hypothesis that the map is bijective (pp. 223–224 of {cite}`Riesz1944Ergodique`). Kuipers and Niederreiter
regard this as the first mention of the connection between normal numbers and ergodic theory (p. 75 of {cite}`KuipersNiederreiter1974`). In
Halmos's survey of 1949 the map $x\mapsto2x$ modulo $1$ is the example of a measure-preserving map that is not injective (p. 1017 of
{cite}`Halmos1949`). Walters's book of 1982 derives Borel's theorem for the single binary digits from the ergodic theorem for this map
(Theorem 1.15, pp. 35–36 of {cite}`Walters1982`). It also uses the map to motivate the definition of an isomorphism of measure-preserving
maps: the shift for a fair coin and the map $x\mapsto2x$ modulo $1$ correspond to each other by a bijection after sets of measure zero are
removed (Section 2.2, pp. 57–58 of {cite}`Walters1982`). This is {prf:ref}`cor-doubling-map-and-bernoulli-shift`, apart from the continuity
of the inverse map.

Rényi considered in 1957 general expansions of real numbers and the maps that delete their first digit. For an integer $q\geq2$ the map
$x\mapsto qx$ modulo $1$ preserves Lebesgue measure, and Rényi obtains Borel's theorem on normal numbers as a special case of an ergodic
theorem for such maps (Section 3, Example 1, p. 487 of {cite}`Renyi1957`). For a number $\beta>1$ that is not an integer the map
$x\mapsto\beta x$ modulo $1$ preserves a measure that is equivalent to Lebesgue measure (Theorem 2, pp. 489–490 of {cite}`Renyi1957`). Parry
determined this measure explicitly in 1960, up to a constant factor (p. 402 and Theorem 2, p. 404 of {cite}`Parry1960`).

Furstenberg pointed out in 1967 that the map $z\mapsto z^2$ of the unit circle has uncountably many minimal closed invariant sets, and that
binary expansions reduce their study to that of the minimal sets of the shift (pp. 1–2 of {cite}`Furstenberg1967`). In the same paper it is
proved that a multiplicative semigroup of positive integers has only dense orbits at the irrational points of the circle if it is not
contained in the set of the powers of one integer. An example is the semigroup of the numbers $2^m3^n$ (Theorem IV.1, p. 48 of
{cite}`Furstenberg1967`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the sum $s(x)$ is `Real.ofDigits`, for digits in any base,
in `Mathlib/Analysis/Real/OfDigits.lean` (by Vasilii Nesterov). This file also shows that the digits of a number in $[0,1)$ give the number
back. Tau Ceti defines the map $\gamma$ in `TauCeti/Dynamics/Circle/BinaryExpansion.lean` and proves there that it is continuous and
surjective and carries the shift to the doubling map. The file `TauCeti/Dynamics/Circle/BinaryExpansion/Haar.lean` contains
{prf:ref}`thm-binary-expansion-and-haar-measure`, with a proof by Fourier coefficients, and the statement that the doubling map with the
Haar measure is a factor of the shift for a fair coin. In the directory `TauCeti/Dynamics/PeriodicPts` the file `ToralEndomorphism.lean`
counts the points of a given period for the endomorphisms of a torus, and `Preperiodic.lean` characterises the finite forward orbits of the
maps $g\mapsto g^d$, which gives {prf:ref}`prop-finite-orbits-of-the-doubling-map`. All these files of Tau Ceti are by the Tau Ceti
contributors. The description of the points with two expansions ({prf:ref}`thm-points-with-two-binary-expansions`), the minimal periods and
the density of the periodic points ({prf:ref}`thm-periodic-points-of-the-doubling-map`(2)), the criterion for dense orbits
({prf:ref}`thm-dense-orbits-of-the-doubling-map`(1)), and the measures from biased coins
({prf:ref}`prop-invariant-measures-of-the-doubling-map`) are not formalised in these libraries.
